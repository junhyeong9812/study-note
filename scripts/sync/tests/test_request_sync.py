#!/usr/bin/env python3
"""동기화 요청 스크립트(scripts/sync/request_sync.py)의 테스트.

실행: python3 -m unittest discover -s scripts/sync/tests -v   (저장소 루트에서)

명세 `docs/cross-cutting/plans/2026-12-11/sync-workflow-fail-loud/requirement-spec.md`(deploy-study-note) 2절의
불변식 표에서 출발한다 — 표의 테스트 이름을 그대로 쓴다. 함수 · 인자 · 상수의 이름은 계약(스크립트의 표면)대로:
- `request_sync(*, url, secret, run_sha, request_id, post, latest_sha, sleep, now, log) -> int` (0 성공 · 1 실패)
- `post(url, headers, body, timeout) -> (상태 코드, 본문)` · 연결 실패 · 시간 초과는 `OSError` 를 던진다.
- 판정: 200 · 202 성공 / 409 기다림 / 5xx · OSError 다시 / 그 밖 바로 실패.
- `log` 줄: 시도마다 한 줄(상태 코드 또는 오류의 종류 · 판정 낱말 `성공` / `기다림` / `다시` / `실패`) + 끝에 `결과:` 한 줄.
- `main(argv=None, environ=None)` — `SYNC_URL` · `SYNC_SECRET` · `GITHUB_SHA` · `GITHUB_RUN_ID` · `GITHUB_STEP_SUMMARY`.

기다림은 실제로 자지 않는다 — 가짜 시계(`sleep` 이 `now` 를 민다)를 주입한다. 실제 HTTP 를 타는 테스트는
127.0.0.1 의 임시 포트에 띄운 가짜 서버로만 요청한다(`SYNC_URL` 없이 `main` 을 부르지 않는다 — 운영 주소로 가지 않게).
"""
import contextlib
import http.server
import io
import json
import os
import re
import socket
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock

SYNC_DIRECTORY = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SYNC_DIRECTORY))

import request_sync  # noqa: E402

FAKE_SECRET = 'fake-secret-7f3a9c'
SPECIAL_SECRET = 'sp"ec\\ial/&=+%?#-9d2e'  # JSON 이스케이프 꼴 · URL 인코딩 꼴이 원문과 다르다
RUN_SHA = 'run0000000000000000000000000000000000000'
URL = 'http://sync.invalid/api/sync'
REQUEST_ID = 'gh-4242'
JUDGMENT_WORDS = ('성공', '기다림', '다시', '실패')
CALL_LIMIT = 5000  # 가짜 post 가 이보다 많이 불리면 끝없는 재시도로 본다


class FakeClock:
    """`now` 는 지금의 가짜 시각, `sleep` 은 그만큼 시각을 민다(실제로 자지 않는다)."""

    def __init__(self):
        self.current = 1000.0  # 0 이 아닌 곳에서 시작 — 첫 요청부터 재는지 보려고
        self.start = self.current
        self.sleeps = []

    def now(self):
        return self.current

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.current += seconds

    def elapsed(self):
        return self.current - self.start


class FakePost:
    """미리 정한 응답의 순서를 돌려준다. 원소는 `(상태, 본문)` · 예외 · `Advance(초, 응답)`(응답 전에 시계를 민다).

    다 쓰면 `default` 를 계속 돌려주고, `default` 가 없으면 418 을 돌려주며 `overflow` 를 세운다.
    """

    def __init__(self, responses, clock=None, default=None):
        self.responses = list(responses)
        self.clock = clock
        self.default = default
        self.calls = []
        self.overflow = False

    def __call__(self, url, headers, body, timeout):
        self.calls.append({'url': url, 'headers': dict(headers), 'body': body, 'timeout': timeout})
        if len(self.calls) > CALL_LIMIT:
            self.overflow = True
            return (418, '')
        if self.responses:
            response = self.responses.pop(0)
        elif self.default is not None:
            response = self.default
        else:
            self.overflow = True
            return (418, '')
        if isinstance(response, Advance):
            if self.clock is not None:
                self.clock.current += response.seconds
            response = response.response
        if isinstance(response, BaseException):
            raise response
        if callable(response):
            return response()
        return response

    def sent_shas(self):
        return [json.loads(call['body'])['commit_sha'] for call in self.calls]


class Advance:
    def __init__(self, seconds, response):
        self.seconds = seconds
        self.response = response


class LatestSequence:
    """`latest_sha` 의 가짜 — 정한 값(또는 예외)을 차례로, 다 쓰면 마지막 것을 계속."""

    def __init__(self, values):
        self.values = list(values)
        self.count = 0

    def __call__(self):
        index = min(self.count, len(self.values) - 1)
        self.count += 1
        value = self.values[index]
        if isinstance(value, BaseException):
            raise value
        return value


def run(responses, *, secret=FAKE_SECRET, run_sha=RUN_SHA, latest=None, default=None, clock=None):
    clock = clock or FakeClock()
    post = FakePost(responses, clock=clock, default=default)
    if latest is None:
        latest = LatestSequence(['latest1111111111111111111111111111111111'])
    lines = []
    code = request_sync.request_sync(
        url=URL, secret=secret, run_sha=run_sha, request_id=REQUEST_ID,
        post=post, latest_sha=latest, sleep=clock.sleep, now=clock.now, log=lines.append)
    return code, post, clock, lines


def result_lines(lines):
    return [line for line in lines if line.startswith('결과:')]


def attempt_lines(lines):
    return [line for line in lines
            if not line.startswith('결과:') and any(word in line for word in JUDGMENT_WORDS)]


class ConstantsTest(unittest.TestCase):
    def test_정한_간격과_상한의_값(self):
        self.assertEqual(request_sync.BUSY_INTERVAL_SECONDS, 60)
        self.assertEqual(request_sync.BUSY_DEADLINE_SECONDS, 19800)  # 5시간 반
        self.assertEqual(request_sync.TRANSIENT_INTERVAL_SECONDS, 60)
        self.assertEqual(request_sync.TRANSIENT_MAX_CONSECUTIVE, 10)
        self.assertEqual(request_sync.REQUEST_TIMEOUT_SECONDS, 30)
        self.assertEqual(request_sync.USER_AGENT, 'study-note-sync/1.0')


class SuccessTest(unittest.TestCase):
    def test_받아들여지면_성공으로_끝난다(self):
        code, post, clock, lines = run([(202, '{"status":"accepted"}')])
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 1)
        self.assertEqual(clock.sleeps, [])
        self.assertIn('성공', result_lines(lines)[-1])

    def test_보내는_요청의_내용(self):
        latest = LatestSequence(['abc123'])
        code, post, _, _ = run([(202, '')], latest=latest)
        self.assertEqual(code, 0)
        self.assertEqual(latest.count, 0)
        call = post.calls[0]
        self.assertEqual(call['url'], URL)
        self.assertEqual(call['headers'].get('X-Sync-Secret'), FAKE_SECRET)
        self.assertEqual(call['headers'].get('User-Agent'), request_sync.USER_AGENT)
        self.assertEqual(call['headers'].get('Content-Type'), 'application/json')
        self.assertEqual(call['timeout'], request_sync.REQUEST_TIMEOUT_SECONDS)
        self.assertIsInstance(call['body'], bytes)
        self.assertEqual(json.loads(call['body']), {'commit_sha': RUN_SHA, 'request_id': REQUEST_ID})

    def test_건너뜀_응답도_성공이다(self):
        code, post, clock, lines = run([(200, '{"status":"skipped","reason":"already_synced"}')])
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 1)
        self.assertEqual(clock.sleeps, [])
        self.assertIn('성공', result_lines(lines)[-1])


class BusyTest(unittest.TestCase):
    def test_색인_중이면_기다렸다_다시_요청해_성공한다(self):
        busy = (409, '{"error":"sync_in_progress","retry_after":30}')
        code, post, clock, lines = run([busy, busy, (202, '')])
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 3)
        self.assertEqual(clock.sleeps, [60, 60])
        self.assertIn('성공', result_lines(lines)[-1])

    def test_대기_상한을_넘기면_실패한다(self):
        code, post, clock, lines = run([], default=(409, ''))
        self.assertEqual(code, 1)
        self.assertFalse(post.overflow, '409 가 끝없이 이어질 때 멈추지 않았다')
        # 5시간 반을 다 기다렸다(일찍 포기하지 않았다) · 그보다 한 간격 넘게 기다리지 않았다
        self.assertGreaterEqual(sum(clock.sleeps), 19800 - 60)
        self.assertLessEqual(sum(clock.sleeps), 19800 + 60)
        self.assertGreaterEqual(len(post.calls), 19800 // 60)
        self.assertIn('실패', result_lines(lines)[-1])

    def test_대기_상한의_바로_앞이면_다시_요청해_성공한다(self):
        # 첫 409 가 상한 61초 전에 온다 → 60초 뒤(상한 1초 전) 다시 요청 → 202
        code, post, clock, _ = run([Advance(19800 - 61, (409, '')), (202, '')])
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 2)
        self.assertLess(clock.elapsed(), 19800)

    def test_대기_상한의_바로_뒤에_온_409_는_실패다(self):
        # 첫 요청의 409 가 상한을 1초 넘겨서 온다 → 다시 요청하지 않고 실패
        code, post, _, lines = run([Advance(19800 + 1, (409, ''))], default=(202, ''))
        self.assertEqual(code, 1)
        self.assertEqual(len(post.calls), 1)
        self.assertIn('실패', result_lines(lines)[-1])

    def test_대기_상한은_일시_실패의_기다림에도_걸린다(self):
        # 일시 실패(503 · 연결 실패)가 상한을 1초 넘겨서 온다 — 일시 실패는 잇달아 한 번뿐이지만 다시 요청하지 않고 실패
        for label, response in (('503', (503, '')), ('연결 실패', ConnectionRefusedError(111, 'refused'))):
            with self.subTest(label):
                code, post, _, lines = run([Advance(19800 + 1, response)], default=(202, ''))
                self.assertEqual(code, 1)
                self.assertEqual(len(post.calls), 1)
                self.assertIn('실패', result_lines(lines)[-1])

    def test_일시_실패와_색인_중이_번갈아_이어져도_대기_상한에서_끝난다(self):
        # 503 과 409 가 번갈아 와 일시 실패는 잇달아 10번이 되지 않는다 — 상한이 끊어야 한다
        responses = [(503, ''), (409, '')] * 400
        code, post, clock, _ = run(responses)
        self.assertEqual(code, 1)
        self.assertFalse(post.overflow)
        self.assertGreaterEqual(sum(clock.sleeps), 19800 - 60)
        self.assertLessEqual(sum(clock.sleeps), 19800 + 60)


class TransientTest(unittest.TestCase):
    def test_일시_실패는_다시_요청한다(self):
        responses = [
            (503, 'Service Unavailable'),
            urllib.error.URLError(ConnectionRefusedError(111, 'Connection refused')),
            TimeoutError('timed out'),
            (504, 'Gateway Timeout'),
            (202, ''),
        ]
        code, post, clock, lines = run(responses)
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 5)
        self.assertEqual(clock.sleeps, [60, 60, 60, 60])
        self.assertIn('성공', result_lines(lines)[-1])

    def test_일시_실패_아홉_번_뒤에_받아들여지면_성공이다(self):
        code, post, _, _ = run([(502, '')] * 9 + [(202, '')])
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 10)

    def test_일시_실패가_열_번_이어지면_실패한다(self):
        responses = [(500, ''), ConnectionResetError(104, 'reset'), (503, ''), OSError('network down'),
                     (502, ''), (504, ''), socket.timeout('timed out'), (599, ''), (500, ''), (503, '')]
        code, post, clock, lines = run(responses, default=(202, ''))
        self.assertEqual(code, 1)
        self.assertEqual(len(post.calls), 10)  # 열한 번째를 보내지 않는다
        self.assertEqual(sum(clock.sleeps), 9 * 60)
        self.assertIn('실패', result_lines(lines)[-1])

    def test_색인_중_응답이_끼면_일시_실패를_다시_센다(self):
        responses = [(503, '')] * 9 + [(409, '')] + [(503, '')] * 9 + [(202, '')]
        code, post, _, _ = run(responses)
        self.assertEqual(code, 0)
        self.assertEqual(len(post.calls), 20)

    def test_색인_중_응답이_낀_뒤에도_열_번_이어지면_실패한다(self):
        responses = [(503, '')] * 9 + [(409, '')] + [(503, '')] * 10
        code, post, _, _ = run(responses, default=(202, ''))
        self.assertEqual(code, 1)
        self.assertEqual(len(post.calls), 20)


class ClientErrorTest(unittest.TestCase):
    def test_비밀값이_틀리면_바로_실패한다(self):
        code, post, clock, lines = run([(401, '{"error":"unauthorized"}')], default=(202, ''))
        self.assertEqual(code, 1)
        self.assertEqual(len(post.calls), 1)
        self.assertEqual(clock.sleeps, [])
        self.assertIn('실패', result_lines(lines)[-1])

    def test_다른_4xx_와_3xx_1xx_도_바로_실패한다(self):
        for status in (400, 403, 404, 405, 422, 429, 301, 302, 304, 100):
            with self.subTest(status=status):
                code, post, clock, _ = run([(status, '')], default=(202, ''))
                self.assertEqual(code, 1)
                self.assertEqual(len(post.calls), 1)
                self.assertEqual(clock.sleeps, [])

    def test_비밀값이_비어_있으면_요청하지_않고_실패한다(self):
        code, post, _, lines = run([(202, '')], secret='')
        self.assertEqual(code, 1)
        self.assertEqual(post.calls, [])
        self.assertTrue(lines, '까닭을 한 줄 남겨야 한다')

    def test_뜻밖의_예외도_밖으로_내지_않고_실패로_끝난다(self):
        code, _, _, lines = run([ValueError('unexpected')], default=(202, ''))
        self.assertEqual(code, 1)
        self.assertIn('실패', result_lines(lines)[-1])


class LatestShaTest(unittest.TestCase):
    def test_첫_요청은_이_실행의_커밋을_보낸다(self):
        latest = LatestSequence(['other00000000000000000000000000000000000'])
        code, post, _, _ = run([(202, '')], latest=latest)
        self.assertEqual(code, 0)
        self.assertEqual(post.sent_shas(), [RUN_SHA])
        self.assertEqual(latest.count, 0)

    def test_이_실행의_커밋이_비어_있으면_첫_요청도_최신_커밋을_보낸다(self):
        latest = LatestSequence(['eee5', 'fff6'])
        code, post, _, _ = run([(409, ''), (202, '')], run_sha='', latest=latest)
        self.assertEqual(code, 0)
        self.assertEqual(post.sent_shas(), ['eee5', 'fff6'])
        self.assertEqual(latest.count, 2)

    def test_다시_요청할_때_최신_커밋을_보낸다(self):
        latest = LatestSequence(['aaa1', 'bbb2', 'ccc3'])
        code, post, _, _ = run([(409, ''), (503, ''), (202, '')], latest=latest)
        self.assertEqual(code, 0)
        self.assertEqual(post.sent_shas(), [RUN_SHA, 'aaa1', 'bbb2'])
        self.assertEqual(latest.count, 2)

    def test_최신_커밋을_못_알아내면_이_실행의_커밋을_보낸다(self):
        for label, value in (('None', None), ('빈 문자열', ''), ('예외', RuntimeError('git ls-remote failed'))):
            with self.subTest(label):
                latest = LatestSequence([value])
                code, post, _, _ = run([(409, ''), (202, '')], latest=latest)
                self.assertEqual(code, 0)
                self.assertEqual(post.sent_shas(), [RUN_SHA, RUN_SHA])
                self.assertEqual(latest.count, 1)

    def test_최신_커밋을_못_알아내다가_알게_되면_그것을_보낸다(self):
        latest = LatestSequence([None, OSError('git missing'), 'ddd4'])
        code, post, _, _ = run([(409, ''), (409, ''), (409, ''), (202, '')], latest=latest)
        self.assertEqual(code, 0)
        self.assertEqual(post.sent_shas(), [RUN_SHA, RUN_SHA, RUN_SHA, 'ddd4'])
        self.assertEqual(latest.count, 3)


class SecretTest(unittest.TestCase):
    def test_비밀값은_어디에도_찍히지_않는다(self):
        echoed = f'{{"error":"bad","got":"{FAKE_SECRET}"}}'
        cases = {
            '401 본문에 섞여 옴': [(401, echoed)],
            '5xx 본문에 섞여 옴': [(503, echoed)] * 10,
            '오류 메시지에 섞여 옴': [OSError(f'connect failed secret={FAKE_SECRET}')] * 10,
            '409 본문에 섞여 온 뒤 성공': [(409, echoed), (202, echoed)],
            '200 본문에 섞여 옴': [(200, echoed)],
            '3xx 본문에 섞여 옴': [(302, echoed)],
            '뜻밖의 예외 메시지': [ValueError(FAKE_SECRET)],
        }
        for label, responses in cases.items():
            with self.subTest(label):
                _, post, _, lines = run(responses, default=(202, ''))
                self.assertTrue(lines)
                for line in lines:
                    self.assertNotIn(FAKE_SECRET, line)
                self.assertEqual(post.calls[0]['headers'].get('X-Sync-Secret'), FAKE_SECRET)

    def assertNoSecretForm(self, lines, secret):
        forms = (secret, json.dumps(secret)[1:-1], urllib.parse.quote(secret, safe=''))
        self.assertEqual(len(set(forms)), 3, '세 꼴이 서로 달라야 이 테스트가 뜻이 있다')
        self.assertTrue(lines)
        for line in lines:
            for form in forms:
                self.assertNotIn(form, line)

    def test_JSON_본문으로_되돌아온_비밀값도_찍히지_않는다(self):
        echoed = json.dumps({'got': SPECIAL_SECRET})
        for label, responses in (('401', [(401, echoed)]), ('503 뒤 202', [(503, echoed), (202, echoed)])):
            with self.subTest(label):
                _, _, _, lines = run(responses, secret=SPECIAL_SECRET, default=(202, ''))
                self.assertNoSecretForm(lines, SPECIAL_SECRET)

    def test_URL_인코딩으로_되돌아온_비밀값도_찍히지_않는다(self):
        echoed = 'bad request: secret=' + urllib.parse.quote(SPECIAL_SECRET, safe='')
        for label, responses in (('401', [(401, echoed)]),
                                 ('오류 메시지', [OSError(echoed)] * 10)):
            with self.subTest(label):
                _, _, _, lines = run(responses, secret=SPECIAL_SECRET, default=(202, ''))
                self.assertNoSecretForm(lines, SPECIAL_SECRET)

    def test_자르는_경계에_걸친_비밀값도_반쪽이_남지_않는다(self):
        body = 'x' * 190 + FAKE_SECRET  # 자르는 길이(200)가 비밀값의 한가운데를 지난다
        for label, responses in (('401', [(401, body)]), ('오류 메시지', [OSError(body)] * 10)):
            with self.subTest(label):
                _, _, _, lines = run(responses, default=(202, ''))
                self.assertTrue(lines)
                for line in lines:
                    self.assertNotIn(FAKE_SECRET[:8], line)


class LogTest(unittest.TestCase):
    def test_시도마다_한_줄씩_남긴다(self):
        responses = [(409, ''), (503, ''), ConnectionRefusedError(111, 'refused'), (202, '')]
        code, _, _, lines = run(responses)
        self.assertEqual(code, 0)
        attempts = attempt_lines(lines)
        self.assertEqual(len(attempts), 4, lines)
        self.assertIn('409', attempts[0])
        self.assertIn('기다림', attempts[0])
        self.assertIn('503', attempts[1])
        self.assertIn('다시', attempts[1])
        self.assertIn('다시', attempts[2])
        self.assertIn('202', attempts[3])
        self.assertIn('성공', attempts[3])
        results = result_lines(lines)
        self.assertEqual(len(results), 1)
        self.assertEqual(lines[-1], results[0])
        self.assertIn('성공', results[0])
        self.assertNotIn('실패', results[0])

    def test_실패한_시도와_결과도_한_줄씩_남긴다(self):
        code, _, _, lines = run([(503, ''), (401, '')], default=(202, ''))
        self.assertEqual(code, 1)
        attempts = attempt_lines(lines)
        self.assertEqual(len(attempts), 2, lines)
        self.assertIn('503', attempts[0])
        self.assertIn('다시', attempts[0])
        self.assertIn('401', attempts[1])
        self.assertIn('실패', attempts[1])
        self.assertTrue(lines[-1].startswith('결과:'))
        self.assertIn('실패', lines[-1])
        self.assertNotIn('성공', lines[-1])


# ── 실제 HTTP 를 타는 테스트(가짜 서버 · 127.0.0.1 · 임시 포트) ──

class FakeSyncServer:
    """정한 (상태, 본문) 을 차례로 돌려주고 받은 요청을 기록한다. 본문의 `{secret}` 자리에 받은 헤더 값을 되돌려 준다."""

    def __init__(self, responses):
        self.responses = list(responses)
        self.requests = []
        owner = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get('Content-Length') or 0)
                body = self.rfile.read(length)
                owner.requests.append({'method': 'POST', 'path': self.path, 'headers': dict(self.headers),
                                       'body': body, 'version': self.request_version})
                status, text, *extra = owner.responses.pop(0) if owner.responses else (418, '')
                payload = text.replace('{secret}', self.headers.get('X-Sync-Secret', '')).encode()
                self.send_response(status)
                for name, value in (extra[0] if extra else {}).items():
                    self.send_header(name, value)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def do_GET(self):  # 리다이렉트를 따라오면 여기에 닿는다 — 받아들여진 것처럼 200 을 준다
                owner.requests.append({'method': 'GET', 'path': self.path, 'headers': dict(self.headers),
                                       'body': b'', 'version': self.request_version})
                payload = b'{"status":"accepted"}'
                self.send_response(200)
                self.send_header('Content-Length', str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, *args):
                pass

        self.server = http.server.HTTPServer(('127.0.0.1', 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True)

    @property
    def url(self):
        return f'http://127.0.0.1:{self.server.server_address[1]}/api/sync'

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)


class MainOverHttpTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.summary = Path(self.temporary.name) / 'summary.md'
        self.summary.write_text('', encoding='utf-8')
        # git ls-remote 가 실패하게 — 저장소 밖 폴더 · 없는 GIT_DIR (그래서 run_sha = GITHUB_SHA 로 떨어진다)
        previous = os.getcwd()
        os.chdir(self.temporary.name)
        self.addCleanup(os.chdir, previous)
        patcher = mock.patch.dict(os.environ, {'GIT_DIR': str(Path(self.temporary.name) / 'no-git'),
                                               'GIT_TERMINAL_PROMPT': '0'})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.sleeps = []
        sleep_patcher = mock.patch('time.sleep', side_effect=self.sleeps.append)
        sleep_patcher.start()
        self.addCleanup(sleep_patcher.stop)

    def call_main(self, environ):
        self.assertIn('SYNC_URL', environ)  # 운영 주소로 가지 않게
        output = io.StringIO()
        errors = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            code = request_sync.main([], environ)
        return code, output.getvalue() + errors.getvalue()

    def test_실제_요청_색인_중_뒤에_받아들여지면_성공한다(self):
        with FakeSyncServer([(409, '{"error":"sync_in_progress","retry_after":30}'),
                             (202, '{"status":"accepted"}')]) as server:
            code, printed = self.call_main({
                'SYNC_URL': server.url, 'SYNC_SECRET': FAKE_SECRET, 'GITHUB_SHA': RUN_SHA,
                'GITHUB_RUN_ID': '12345', 'GITHUB_STEP_SUMMARY': str(self.summary)})
        self.assertEqual(code, 0)
        self.assertEqual(len(server.requests), 2)
        self.assertEqual(self.sleeps, [60])
        for request in server.requests:
            self.assertEqual(request['path'], '/api/sync')
            self.assertEqual(request['headers'].get('X-Sync-Secret'), FAKE_SECRET)
            self.assertEqual(request['headers'].get('User-Agent'), request_sync.USER_AGENT)
            self.assertEqual(request['version'], 'HTTP/1.1')
            self.assertEqual(json.loads(request['body']), {'commit_sha': RUN_SHA, 'request_id': 'gh-12345'})
        summary = self.summary.read_text(encoding='utf-8')
        self.assertIn('결과:', summary)
        self.assertIn('성공', summary)
        self.assertIn('409', printed)
        # 시도 줄은 시각(UTC)으로 시작한다
        self.assertEqual(len(re.findall(r'^\[\d{2}:\d{2}:\d{2}Z\] 시도 ', printed, re.MULTILINE)), 2, printed)
        self.assertNotIn(FAKE_SECRET, printed)
        self.assertNotIn(FAKE_SECRET, summary)

    def test_실제_요청_비밀값이_틀리면_바로_실패하고_되돌아온_비밀값도_찍지_않는다(self):
        with FakeSyncServer([(401, '{"error":"unauthorized","got":"{secret}"}')]) as server:
            code, printed = self.call_main({
                'SYNC_URL': server.url, 'SYNC_SECRET': FAKE_SECRET, 'GITHUB_SHA': RUN_SHA,
                'GITHUB_STEP_SUMMARY': str(self.summary)})
        self.assertEqual(code, 1)
        self.assertEqual(len(server.requests), 1)
        self.assertEqual(self.sleeps, [])
        self.assertEqual(json.loads(server.requests[0]['body'])['request_id'], 'gh-local')
        summary = self.summary.read_text(encoding='utf-8')
        self.assertIn('결과:', summary)
        self.assertIn('실패', summary)
        self.assertIn('401', printed)
        self.assertNotIn(FAKE_SECRET, printed)
        self.assertNotIn(FAKE_SECRET, summary)

    def test_실제_요청_리다이렉트를_따라가지_않고_실패한다(self):
        with FakeSyncServer([(302, '', {'Location': '/landing'})]) as server:
            code, printed = self.call_main({
                'SYNC_URL': server.url, 'SYNC_SECRET': FAKE_SECRET, 'GITHUB_SHA': RUN_SHA,
                'GITHUB_STEP_SUMMARY': str(self.summary)})
        self.assertEqual(code, 1, printed)
        self.assertEqual([request['method'] for request in server.requests], ['POST'])
        self.assertEqual(self.sleeps, [])
        self.assertIn('302', printed)

    def test_실제_요청_연결이_안_되면_열_번_뒤_실패한다(self):
        probe = socket.socket()
        probe.bind(('127.0.0.1', 0))
        port = probe.getsockname()[1]
        probe.close()  # 아무도 듣지 않는 포트
        code, printed = self.call_main({
            'SYNC_URL': f'http://127.0.0.1:{port}/api/sync', 'SYNC_SECRET': FAKE_SECRET, 'GITHUB_SHA': RUN_SHA,
            'GITHUB_RUN_ID': '7', 'GITHUB_STEP_SUMMARY': str(self.summary)})
        self.assertEqual(code, 1)
        self.assertEqual(self.sleeps, [60] * 9)
        self.assertIn('실패', self.summary.read_text(encoding='utf-8'))
        self.assertNotIn(FAKE_SECRET, printed)

    def test_실제_실행_비밀값이_없으면_요청하지_않고_실패한다(self):
        with FakeSyncServer([(202, '')]) as server:
            code, _ = self.call_main({'SYNC_URL': server.url, 'GITHUB_SHA': RUN_SHA,
                                      'GITHUB_STEP_SUMMARY': str(self.summary)})
        self.assertEqual(code, 1)
        self.assertEqual(server.requests, [])


if __name__ == '__main__':
    unittest.main()
