#!/usr/bin/env python3
"""글 동기화 요청 — main 의 글을 위키 · 검색 색인에 반영하라고 backend 에 요청하고, 받아들여졌을 때만 성공으로 끝낸다.
- 202(시작) · 200(이미 반영됨 · 같은 커밋이 도는 중) → 성공(exit 0).
- 409(다른 커밋의 색인이 도는 중) → BUSY_INTERVAL_SECONDS 뒤 다시 요청 · 첫 요청부터 BUSY_DEADLINE_SECONDS 를 넘기게 되면 실패.
- 5xx · 연결 실패 · 시간 초과 → TRANSIENT_INTERVAL_SECONDS 뒤 다시 요청 · 잇달아 TRANSIENT_MAX_CONSECUTIVE 번이면 실패.
- 그 밖(409 말고 4xx · 3xx) → 바로 실패.
첫 요청은 이 실행의 커밋(GITHUB_SHA)을, 다시 요청할 때마다 그 시점의 main 최신 커밋을 보낸다 — 앞서 기다리던 실행이 최신까지 반영시켰으면 backend 가 200(skipped)을 준다.
환경 변수: SYNC_URL · SYNC_SECRET · GITHUB_SHA · GITHUB_RUN_ID · GITHUB_STEP_SUMMARY (2026-12-11 sync-workflow-fail-loud)"""
import json, os, re, subprocess, sys, time
import http.client, urllib.error, urllib.parse, urllib.request

BUSY_INTERVAL_SECONDS = 60
BUSY_DEADLINE_SECONDS = 19800        # 5시간 반 — 워크플로의 timeout-minutes(350)보다 짧게
TRANSIENT_INTERVAL_SECONDS = 60
TRANSIENT_MAX_CONSECUTIVE = 10
REQUEST_TIMEOUT_SECONDS = 30
USER_AGENT = "study-note-sync/1.0"   # 엣지의 봇 차단을 넘는 값 — 바꾸지 않는다(커밋 943e7584)

DEFAULT_URL = "https://www.junproject.xyz/api/sync"
BODY_EXCERPT_CHARS = 200
SHA_PATTERN = re.compile(r'^[0-9a-f]{40}$')


def excerpt(text, secret):
    """로그로 옮길 글 — 비밀값을 가린 뒤 한 줄로 만들고 길이를 자른다(자르기 전에 가려야 반쪽이 남지 않는다)."""
    text = str(text)
    if secret:
        # 원문 · JSON 문자열로 이스케이프된 꼴 · URL 인코딩된 꼴 — 긴 꼴부터 가린다
        forms = {secret, json.dumps(secret)[1:-1], urllib.parse.quote(secret, safe='')}
        for form in sorted(forms, key=len, reverse=True):
            text = text.replace(form, '***')
    text = ' '.join(text.split())
    return text if len(text) <= BODY_EXCERPT_CHARS else text[:BODY_EXCERPT_CHARS] + '…'


def commit_to_send(attempt, latest_sha, run_sha):
    """첫 요청은 이 실행의 커밋(비어 있으면 아래로) — 다시 요청할 때는 그 시점의 main 최신 커밋,
    알아내지 못하면(None · 빈 값 · 예외) 이 실행의 커밋. 첫 요청에 ls-remote 를 믿으면 이 push 보다 오래된 값으로 skipped 가 날 수 있다."""
    if attempt == 1 and run_sha:
        return run_sha
    try:
        sha = latest_sha()
    except Exception:
        sha = None
    return sha if sha else run_sha


def request_sync(*, url, secret, run_sha, request_id,
                 post, latest_sha, sleep, now, log) -> int:
    """0 = 성공(202 또는 200), 1 = 실패. 예외를 밖으로 내지 않는다."""
    try:
        return _request_sync(url=url, secret=secret, run_sha=run_sha, request_id=request_id,
                             post=post, latest_sha=latest_sha, sleep=sleep, now=now, log=log)
    except Exception as error:   # 조용히 삼키지 않는다 — 종류를 찍고 실패로 끝낸다
        try:
            log(f'결과: 실패 — 예상하지 못한 오류 {type(error).__name__}: {excerpt(error, secret)}')
        except Exception:
            pass
        return 1


def _request_sync(*, url, secret, run_sha, request_id, post, latest_sha, sleep, now, log):
    if not secret:
        log('SYNC_SECRET 이 비어 있다 — 요청하지 않는다(저장소의 Actions secrets 를 확인)')
        log('결과: 실패 — 비밀값이 없다')
        return 1
    headers = {'X-Sync-Secret': secret, 'Content-Type': 'application/json', 'User-Agent': USER_AGENT}
    started = now()
    attempt = 0
    transient_streak = 0
    while True:
        attempt += 1
        sha = commit_to_send(attempt, latest_sha, run_sha)
        body = json.dumps({'commit_sha': sha, 'request_id': request_id}).encode('utf-8')
        try:
            status, text = post(url, headers, body, REQUEST_TIMEOUT_SECONDS)
            outcome = f'{status} {excerpt(text, secret)}'.rstrip()
        except OSError as error:   # 연결 실패 · 시간 초과(URLError · TimeoutError 포함)
            status = None
            outcome = f'{type(error).__name__} {excerpt(error, secret)}'.rstrip()
        elapsed = now() - started
        head = f'시도 {attempt} (경과 {elapsed:.0f}초 · commit {sha[:12] if sha else "-"}): {outcome}'

        if status in (200, 202):
            log(f'{head} → 성공')
            log(f'결과: 성공 — {status} (시도 {attempt}번 · 경과 {elapsed:.0f}초)')
            return 0
        if status == 409:
            transient_streak = 0
            interval, kind = BUSY_INTERVAL_SECONDS, '기다림'
        elif status is None or 500 <= status <= 599:
            transient_streak += 1
            if transient_streak >= TRANSIENT_MAX_CONSECUTIVE:
                log(f'{head} → 실패')
                log(f'결과: 실패 — 일시 실패가 잇달아 {transient_streak}번 (시도 {attempt}번 · 경과 {elapsed:.0f}초)')
                return 1
            interval, kind = TRANSIENT_INTERVAL_SECONDS, '다시'
        else:
            log(f'{head} → 실패')
            log(f'결과: 실패 — 다시 요청해도 받아들여지지 않을 응답 {status} (시도 {attempt}번)')
            return 1

        # 대기 상한은 첫 요청부터 잰다 — 다음 요청이 상한을 넘기게 되면 기다리지 않고 끝낸다
        if elapsed + interval > BUSY_DEADLINE_SECONDS:
            log(f'{head} → 실패')
            log(f'결과: 실패 — 대기 상한 {BUSY_DEADLINE_SECONDS}초 안에 받아들여지지 않았다 (시도 {attempt}번 · 경과 {elapsed:.0f}초)')
            return 1
        log(f'{head} → {kind} ({interval}초 뒤 다시 요청)')
        sleep(interval)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """리다이렉트를 따라가지 않는다 — 3xx 는 코드로 돌아와 바로 실패가 된다(POST 가 GET 으로 바뀌어 가는 것을 막는다)."""
    def redirect_request(self, *args, **kwargs):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def http_post(url, headers, body, timeout):
    """(상태 코드, 응답 본문). HTTP 오류 상태는 코드로 돌려주고, 연결 실패 · 시간 초과는 OSError 로 던진다."""
    request = urllib.request.Request(url, data=body, headers=headers, method='POST')
    try:
        with _opener.open(request, timeout=timeout) as response:
            return response.status, response.read().decode('utf-8', errors='replace')
    except urllib.error.HTTPError as error:
        try:
            text = error.read().decode('utf-8', errors='replace')
        except Exception:
            text = ''
        return error.code, text
    except http.client.HTTPException as error:   # 응답이 중간에 끊긴 것 — 일시 실패로 다룬다
        raise OSError(f'{type(error).__name__}: {error}') from error


def git_latest_main_sha():
    """git ls-remote origin refs/heads/main 의 커밋 — 실패 · 시간 초과 · 모양이 다르면 None."""
    try:
        result = subprocess.run(['git', 'ls-remote', 'origin', 'refs/heads/main'],
                                capture_output=True, text=True, timeout=REQUEST_TIMEOUT_SECONDS)
    except (OSError, subprocess.SubprocessError):
        return None
    if result.returncode != 0 or not result.stdout.strip():
        return None
    sha = result.stdout.split()[0]
    return sha if SHA_PATTERN.match(sha) else None


def main(argv=None, environ=None) -> int:
    environ = os.environ if environ is None else environ
    run_id = environ.get('GITHUB_RUN_ID')
    result_lines = []

    def log(line):
        if line.startswith('결과:'):
            result_lines.append(line)
        stamp = time.strftime('%H:%M:%S', time.gmtime())
        print(f'[{stamp}Z] {line}', flush=True)

    code = request_sync(
        url=environ.get('SYNC_URL') or DEFAULT_URL,
        secret=environ.get('SYNC_SECRET', ''),
        run_sha=environ.get('GITHUB_SHA', ''),
        request_id=f'gh-{run_id}' if run_id else 'gh-local',
        post=http_post, latest_sha=git_latest_main_sha,
        sleep=time.sleep, now=time.monotonic, log=log)

    summary = environ.get('GITHUB_STEP_SUMMARY')
    if summary and result_lines:
        try:
            with open(summary, 'a', encoding='utf-8') as out:
                out.write(f'sync-wiki {result_lines[-1]}\n')
        except OSError as error:   # 요약을 못 써도 결과(exit 코드)는 그대로 — 못 쓴 것은 드러낸다
            print(f'실행 요약에 쓰지 못했다: {type(error).__name__}', file=sys.stderr, flush=True)
    return code


if __name__ == '__main__':
    sys.exit(main())
