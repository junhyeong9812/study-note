#!/usr/bin/env python3
"""cs 노트 검증기 — 인자: 노트 폴더(여러 개) 또는 --all(cs/ 아래 1-question.md가 있는 폴더 전부 + 그 밖의 `practice/` +
  history/ 아래 학습 파일(대소문자 무시)이 있는 편 + 저장소 전체(.git 제외)의 history/ 안을 가리키는 심볼릭 링크).
error(exit 1): 7절 골격 순서 · Q/A 번호 일치(6~10) · 빈 절/빈 불릿 0 · 새 상대 링크 실존 · metadata.md 단계·날짜(확인 칸 포함) ·
  제목 형식 · 제목 아래 머리말 없음 · 코드 펜스 언어 태그 · 리프 md만(예외: 실습 폴더 `practice/<NN-이름>/`) ·
  실습 폴더의 꼴(들어 있는 것 · practice.json 칸(같은 칸 한 번 · title에 제어 문자 없음 ·
  time_limit_seconds는 반드시 적고 정수 1~45) ·
  tests/와 starter/·solution/ 경로 겹침(대소문자만 다른 것 포함) · 한 폴더 안에 대소문자만 다른 이름 없음 ·
  solution/이 starter/ 파일을 다 가짐 · Python이면 test_*.py · 링크 없음 · 경로 조각 이름 · 폴더 깊이 32단 · UTF-8 ·
  파일 200개·하나 256KB·합 2MB) · 주제 폴더 밖의 `practice/`.
  javascript·typescript면 더: tests/에 그 언어의 *.test.{js,mjs,cjs}·*.test.{ts,mts,cts}(node_modules 아래 제외) ·
  starter/·solution/에 러너가 Node 제출에서 거절하는 경로 없음(러너 node.go와 같은 경계) ·
  tests/의 코드 파일 가운데 *.test.<코드 확장자>가 아닌데 Node가 테스트로 줍는 이름 없음 · 테스트 파일 경로가 `-`로 시작하지 않음.
  java·kotlin이면 더: tests/에 JUnit 런처가 줍는 이름의 테스트 파일(java는 .java · kotlin은 .kt — 확장자를 뗀 이름이
  Test로 시작하거나 Test·Tests로 끝남, 대소문자 그대로) · starter/·solution/에 러너가 JVM 제출에서 거절하는 경로 없음
  (module-info.java · junit-platform.properties · 조각 META-INF · 위 무늬의 .java·.kt — 러너 jvm_rejection_test.go와 같은 경계).
  go이면 더: tests/에 go.mod(루트에만)와 `go test ./...`가 줍는 *_test.go · tests/에 go.work·go.work.sum·폴더 vendor 없음 ·
  starter/·solution/에 러너가 Go 제출에서 거절하는 경로 없음(*_test.go · go.work · go.work.sum · 폴더 vendor 아래 ·
  tests/에 같은 경로가 없는 go.mod — 러너 go_rejection_test.go와 같은 경계).
  rust이면 더: starter/·solution/에 src/lib.rs · tests/에 Cargo.toml·Cargo.lock(루트에) · tests/Cargo.toml에 `build = false`가 있고
  의존성·autotests·[[test]] 없음 · Cargo.lock에 그 패키지의 name·version · tests/에 하위 폴더의 Cargo.toml·build.rs·rust-toolchain(.toml) 없음 · cargo가 줍는 테스트 파일
  (tests/tests/<이름>.rs·tests/tests/<이름>/main.rs — 이름은 crate 이름이 되는 것만) · 직접 줍지 않는 자리의 .rs에 #[test] 없음 · starter/·solution/에 러너가 Rust 제출에서 거절하는 경로 없음
  (첫 조각 tests · 루트의 build.rs · rust-toolchain(.toml) · tests/에 같은 경로가 없는 Cargo.toml·Cargo.lock —
  러너 rust_rejection_test.go와 같은 경계).
  실습 폴더의 오류 줄 = `<주제 폴더 기준 경로>: <까닭>`, 틀린 곳은 전부 낸다. 실습 폴더 안의 md는 글 규칙의 대상이 아니다.
  학습 콘텐츠 `4-study.md`(선택 — 있을 때만): 파일별 규칙(제목 끝 조각이 정확히 `학습` · 빈 절 · 빈 불릿 · 링크 · 언어 태그) ·
  제목과 첫 `##` 사이에는 빈 줄만 · 코드 울타리를 두지 않는다(판정은 backend `DocumentSections` 와 같게 — 이 검사만) · 질문 번호는 `## 질문` 절의 ASCII `N. ` ·
  바꾼 질문의 답 구분자 ` — 답: ` · 비어 있음은 유니코드 공백으로 판정 ·
  `##` 는 절 · 새 질문(선택 · `- N<수>. …` 목록) · 힌트 · 정답의 요소 · 바꾼 질문 · 통합만 이 차례로 · 꼴이 아닌 줄 없음 ·
  절 제목이 정리 글의 본문 있는 `##`·`###` 제목(한 번씩) · 절마다 읽기 전 질문 하나 · 질문 이름 `Q<번호>`·`N<수>`의 실재와
  속함(빠짐없이 한 곳에) · 질문마다 힌트 1.~3. · 요소 2~6줄 · 바꾼 질문 1~3줄 · 통합의 연결 쓰기 1~2줄과 퀴즈.
  오류 줄 = `4-study.md: <까닭>`.
  변천사 편(`history/<갈래>/<편>/` — `--all` 은 세 학습 파일 가운데 하나라도 있는 폴더를 훑는다): `post.md` 와
  `1-question.md` · `3-answer.md` · `4-study.md` 가 함께 · 편 폴더 아래 전부(점 파일 · 하위 폴더 포함)의 md 는 이 넷뿐 ·
  심볼릭 링크 없음 · 읽을 수 없는 파일은 오류 줄 · 폴더 이름 NFC · 주제 경로 `history/S/S`(편 이름 `practice` 는 틀림) · 질문 5~10 · H1 의 경로는 저장소 뿌리 기준 · `4-study.md` 의 절 이름은 `post.md` 에서.
  `post.md` 에는 파일 규칙을 걸지 않는다. 저장소 어디서든(.git 제외) `history/` 안을 가리키는 심볼릭 링크는 틀림.
warning(출력만, exit code 불변): 장애 항목 3~6 · 핵심 문장 3~6 · 펜스 밖 '항상·반드시·절대' ·
  typescript 실습의 tests/tsconfig.json · java·kotlin 실습의 tests/ 아래 build.gradle(.kts)·settings.gradle(.kts)·pom.xml(쓰이지 않는다).
  metadata `형식 | 과제 이식`·`원고 이관` 노트는 글의 warning 제외(실습의 warning은 낸다).
(2026-10-08 rules-checker: docs/plans/2026-09-30/network-writing/check_new.py에서 이동)"""
import collections, datetime, json, os, re, stat, sys, tomllib, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))

SK = ['해결하는 문제', '동작·원리', '쓰이는 자료구조·알고리즘', '적용 — 풀어나가는 법',
      '장애 시나리오와 대처', '핵심 문장', '관련 주제·근거']

def strip_fences(text):
    """코드 펜스 안 줄은 빈 줄로(줄 번호 유지) — `# 주석`을 헤딩으로 오인하지 않게."""
    out, fence = [], None   # 2026-10-08: 닫는 펜스는 여는 펜스와 같은 문자·길이 이상, 뒤에 정보 문자열 없음(CommonMark)
    for l in text.split('\n'):
        m = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', l)
        if m and fence is None:
            fence = m.group(1); out.append(l); continue
        if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
            fence = None; out.append(l); continue
        out.append('' if fence else l)
    return '\n'.join(out)

def untagged_fences(text):
    """정보 문자열(언어 태그) 없는 여는 펜스의 줄 번호(1부터). 닫는 펜스 판정은 strip_fences와 같다."""
    bad, fence = [], None
    for i, l in enumerate(text.split('\n'), 1):
        m = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', l)
        if m and fence is None:
            fence = m.group(1)
            if not m.group(2).strip():
                bad.append(i)
            continue
        if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
            fence = None
    return bad

STUDY = '4-study.md'
KIND = {'1-question.md': '질문', '2-summary.md': '정리', '3-answer.md': '정답', STUDY: '학습'}

# 주제의 종류 — 갈래마다 다른 것(정리 글의 이름 · 질문 수 · H1 경로의 기준 폴더 · 파일 규칙을 거는 글)은 여기서만 꺼낸다.
TopicKind = collections.namedtuple('TopicKind', 'summary questions title_base checked')
CS_TOPIC = TopicKind('2-summary.md', (6, 10), 'cs', ('1-question.md', '2-summary.md', '3-answer.md'))
HISTORY_EPISODE = TopicKind('post.md', (5, 10), '', ('1-question.md', '3-answer.md'))   # 정리 글 = 본문 `post.md`(파일 규칙 없음)
HISTORY_STUDY_FILES = ('1-question.md', '3-answer.md', STUDY)   # 학습 파일 셋 — 하나라도 있으면(대소문자 무시) `--all` 이 그 편을 훑는다
EPISODE_FILES = ('post.md',) + HISTORY_STUDY_FILES   # 편 폴더 아래의 md 는 이 넷뿐(점 파일 · 하위 폴더 포함)
HISTORY_SEGMENT = r'[A-Za-z0-9][A-Za-z0-9가-힣._-]{0,99}'   # backend 의 주제 경로 판정과 같은 식
HISTORY_TOPIC_PATH = re.compile(f'history/{HISTORY_SEGMENT}/{HISTORY_SEGMENT}')

def topic_kind(folder):
    """저장소 뿌리 기준 첫 마디가 `history` 이면 변천사 편, 아니면 cs 주제."""
    relative = os.path.relpath(os.path.abspath(folder), ROOT).split(os.sep)
    return HISTORY_EPISODE if relative[0] == 'history' else CS_TOPIC

def title_path(folder, kind):
    """H1 이 담는 폴더 경로 — cs 는 `cs/` 기준, 변천사 편은 저장소 뿌리 기준."""
    return os.path.relpath(os.path.abspath(folder), os.path.join(ROOT, kind.title_base)).replace(os.sep, '/')

def title_error(f, title, rel):
    """제목 = `# <폴더 경로(title_path)> — …`, 마지막 ` — ` 조각이 질문/정리/정답(파일별)으로 시작 · `4-study.md` 는 정확히 `학습`."""
    pre = f'# {rel} — '
    if not title.startswith(pre):
        return f'{f}: 제목이 `{pre}…` 형식이 아님 ({title.strip()[:60]})'
    last = title[len(pre):].split(' — ')[-1]
    if f == STUDY and last.rstrip() != KIND[f]:
        return f'{f}: 제목 끝 조각이 정확히 `{KIND[f]}`가 아님 ({title.strip()[:60]})'
    if not last.startswith(KIND[f]):
        return f'{f}: 제목 끝 조각이 `{KIND[f]}`로 시작하지 않음 ({title.strip()[:60]})'
    return None

STAGES = ('원고', '초안', '검수', '학습')
CHECKED = '확인'   # 내용을 마지막으로 확인한 날 — 없어도 되고, 단계의 차례에 들지 않는다
KOREA_TIME_ZONE = datetime.timezone(datetime.timedelta(hours=9))

def metadata_errors(mt):
    """단계 칸 정확히 하나 · 초안·검수·학습 칸은 각 하나, 값은 `—` 또는 `YYYY-MM-DD`(뒤에 ` (…)` 허용) ·
    현재 단계의 날짜 칸은 채워져 있고, 그 뒤 단계의 날짜 칸은 `—` ·
    확인 칸의 오류(checked_errors)는 그 뒤에 덧붙인다 — 단계 칸이 틀려도 함께 낸다."""
    return stage_errors(mt) + checked_errors(mt)

def stage_errors(mt):
    errs = []
    rows = re.findall(r'^\| 단계 \| (\S+) \|', mt, flags=re.M)   # 생성기와 같은 파서
    if len(rows) != 1 or rows[0] not in STAGES:
        return [f'metadata.md: 단계 칸은 원고·초안·검수·학습 중 정확히 하나 ({rows})']
    st = rows[0]
    dated = {}
    for k in STAGES[1:]:
        v = re.findall(r'^\| ' + k + r' \| (.*?) \|\s*$', mt, flags=re.M)
        if len(v) != 1:
            errs.append(f'metadata.md: {k} 칸이 정확히 하나가 아님 ({len(v)})'); continue
        v = v[0].strip()
        if v == '—':
            dated[k] = False; continue
        m = re.match(r'^(\d{4}-\d{2}-\d{2})( \(.+\))?$', v)
        try:
            ok = bool(m) and datetime.date.fromisoformat(m.group(1))
        except ValueError:
            ok = False
        if not ok:
            errs.append(f'metadata.md: {k} 칸은 `—` 또는 `YYYY-MM-DD` ({v})')
        dated[k] = True
    if errs:
        return errs
    i = STAGES.index(st)
    if st != '원고' and not dated[st]:
        errs.append(f'metadata.md: 단계가 {st}인데 {st} 날짜 칸이 `—`')
    for k in STAGES[i + 1:]:
        if dated[k]:
            errs.append(f'metadata.md: 단계가 {st}인데 뒤 단계 {k} 날짜가 있음')
    return errs

def checked_errors(mt):
    """확인 칸은 없거나 하나 · 줄의 꼴은 다른 칸과 같다(`| 확인 | 값 |` — 확인 칸으로 읽히는 줄이 모두 이 꼴) ·
    값은 날짜 칸과 같은 꼴 · 한국 시각의 오늘보다 뒤면 미래로 틀림. 단계의 차례와는 무관하다."""
    lines = re.findall(r'^\s*\|\s*' + CHECKED + r'(?:\s|\|)', mt, flags=re.M)   # 둘째 `|` 가 빠진 줄도 확인 칸으로 읽는다
    values = re.findall(r'^\| ' + CHECKED + r' \| (.*?) \|\s*$', mt, flags=re.M)
    if len(lines) != len(values):
        return [f'metadata.md: {CHECKED} 칸의 줄 꼴은 `| {CHECKED} | 값 |` '
                f'({len(lines)}줄 가운데 {len(lines) - len(values)}줄이 그 꼴이 아님)']
    if not values:
        return []
    if len(values) != 1:
        return [f'metadata.md: {CHECKED} 칸이 정확히 하나가 아님 ({len(values)})']
    value = values[0].strip()
    if value == '—':
        return []
    match = re.match(r'^(\d{4}-\d{2}-\d{2})( \(.+\))?$', value)
    try:
        checked_date = datetime.date.fromisoformat(match.group(1)) if match else None
    except ValueError:
        checked_date = None
    if checked_date is None:
        return [f'metadata.md: {CHECKED} 칸은 `—` 또는 `YYYY-MM-DD` ({value})']
    # 글의 날짜는 한국 시각으로 적는다 — 검사가 UTC 인 CI 에서 돌아도 같은 날을 본다.
    if checked_date > datetime.datetime.now(KOREA_TIME_ZONE).date():
        return [f'metadata.md: {CHECKED} 칸의 날짜가 미래 ({value})']
    return []

def section(text, name):
    m = re.search(r'^## ' + re.escape(name) + r'\s*$(.*?)(?=^## |\Z)', text, flags=re.M | re.S)
    return m.group(1) if m else ''

def warnings(files):
    """warning 후보 — 출력만. 장애 항목 = `###` 헤딩 수, 없으면 `**1.`·`**1)`·`**①` 굵은 번호 줄 수.
    핵심 문장 = 그 절의 최상위 목록 항목(`- `·`1. `) 수. 금지어 = 세 파일 펜스 밖 '항상·반드시·절대'."""
    w = []
    s = strip_fences(files['2-summary.md'])
    j = section(s, '장애 시나리오와 대처')
    n = len(re.findall(r'^### ', j, flags=re.M)) or len(re.findall(r'^\*\*(\d+[.)]|[①-⑳])', j, flags=re.M))
    if not 3 <= n <= 6:
        w.append(f'장애 항목 {n}개 (3~6)')
    k = len(re.findall(r'^(- |\d+\. )', section(s, '핵심 문장'), flags=re.M))
    if not 3 <= k <= 6:
        w.append(f'핵심 문장 {k}개 (3~6)')
    for f, t in files.items():
        hits = re.findall(r'항상|반드시|절대', strip_fences(t))
        if hits:
            w.append(f'{f}: 단정어 {len(hits)}회 (' + ' · '.join(f'{x} {hits.count(x)}' for x in ('항상', '반드시', '절대') if x in hits) + ')')
    return w

def empty_sections(text):
    text = strip_fences(text)
    L = text.split('\n')
    hs = [(i, len(m.group(1)), l) for i, l in enumerate(L) for m in [re.match(r'^(#{1,6}) ', l)] if m]
    bad = []
    for k, (i, lv, h) in enumerate(hs):
        j = len(L)
        for i2, lv2, _ in hs[k + 1:]:
            if lv2 <= lv:
                j = i2; break
        b = '\n'.join(L[i + 1:j])
        b = re.sub(r'<!--.*?-->', '', b, flags=re.S)
        b = re.sub(r'^#{1,6} .*$', '', b, flags=re.M)
        b = re.sub(r'^\s*-\s*$', '', b, flags=re.M)
        b = re.sub(r'^\|[\s|:-]*\|$', '', b, flags=re.M)
        if not b.strip() and '복습 기록' not in h:
            bad.append(h.strip())
    return bad

def links(folder, text):
    bad = []
    for t in re.findall(r'\]\(\s*<?([^)\s>]+)', re.sub(r'`[^`\n]*`', '', text)):
        if re.match(r'^[a-z]+:', t) or t.startswith(('#', '/')):
            continue
        p = t.split('#')[0].split('?')[0]
        if p and not os.path.exists(os.path.normpath(os.path.join(folder, p))):
            bad.append(t)
    return bad

PRACTICE_NAME = re.compile(r'[0-9]{2}-[a-z0-9]+(?:-[a-z0-9]+)*')
PATH_PIECE = re.compile(r'[A-Za-z0-9_-][A-Za-z0-9._-]*')
PRACTICE_ENTRIES = {'problem.md': 'file', 'practice.json': 'file',
                    'starter': 'directory', 'tests': 'directory', 'solution': 'directory'}
PRACTICE_FIELDS = ('language', 'kind', 'title', 'time_limit_seconds')
LANGUAGES = ('python', 'javascript', 'typescript', 'java', 'kotlin', 'go', 'rust')
KINDS = ('code', 'design')
TITLE_LIMIT = 80
TIME_LIMIT_RANGE = (1, 45)   # backend 가 한 요청으로 기다릴 수 있는 상한(ProblemShape.MAX_TIME_LIMIT_SECONDS)
NODE_CODE_EXTENSIONS = ('js', 'mjs', 'cjs', 'ts', 'mts', 'cts')
NODE_TEST_EXTENSIONS = {'javascript': ('js', 'mjs', 'cjs'), 'typescript': ('ts', 'mts', 'cts')}
JVM_TEST_EXTENSIONS = {'java': 'java', 'kotlin': 'kt'}   # 러너는 java 문제에서 *.java 만, kotlin 문제에서 *.kt 만 컴파일한다
JVM_BUILD_FILES = ('build.gradle', 'build.gradle.kts', 'settings.gradle', 'settings.gradle.kts', 'pom.xml')
FILE_COUNT_LIMIT = 200
FILE_SIZE_LIMIT = 256 * 1024
TOTAL_SIZE_LIMIT = 2 * 1024 * 1024
DEPTH_LIMIT = 32   # starter/·tests/·solution/ 아래의 폴더 조각 수(`starter/a/b/file.py` = 2)

def practice_tree(practice_folder, relative):
    """실습 폴더 안을 링크를 따라가지 않고 훑는다 — ({경로: 'file'|'directory'|'link'|'other'}, {파일 경로: 크기}, 오류).
    경로는 실습 폴더 기준. 읽을 수 없는 폴더·항목은 건너뛰지 않고 오류로 올린다(os.walk는 조용히 건너뛴다)."""
    kinds, sizes, errors = {}, {}, []
    def visit(current):
        try:
            names = sorted(os.listdir(os.path.join(practice_folder, current)))
        except OSError as error:
            errors.append(f'{relative}/{current}'.rstrip('/') + f': 폴더를 읽을 수 없음 ({error.strerror})')
            return
        for name in names:
            path = f'{current}/{name}' if current else name
            try:
                information = os.lstat(os.path.join(practice_folder, path))
            except OSError as error:
                errors.append(f'{relative}/{path}: 읽을 수 없음 ({error.strerror})'); continue
            if not PATH_PIECE.fullmatch(name):
                errors.append(f'{relative}/{path}: 이름은 `.`으로 시작하지 않고 영문·숫자·`._-`만 쓴다')
            if stat.S_ISLNK(information.st_mode):
                kinds[path] = 'link'
                errors.append(f'{relative}/{path}: 심볼릭 링크 — 실습 폴더에는 둘 수 없다')
            elif stat.S_ISDIR(information.st_mode):
                kinds[path] = 'directory'
                if path.count('/') > DEPTH_LIMIT:   # 넘으면 내려가지 않는다 — 재귀가 이 깊이에서 멈춘다
                    errors.append(f'{relative}/{path}: 폴더 깊이 {path.count("/")}단 — starter/·tests/·solution/ 아래 {DEPTH_LIMIT}단까지')
                else:
                    visit(path)
            elif stat.S_ISREG(information.st_mode):
                kinds[path] = 'file'
                sizes[path] = information.st_size
            else:
                kinds[path] = 'other'
                errors.append(f'{relative}/{path}: 일반 파일·폴더가 아님')
    visit('')
    return kinds, sizes, errors

def practice_json_errors(text, path):
    """practice.json의 칸 검사 — (오류, 값 객체 또는 None)."""
    repeated_per_object = []   # 객체마다 두 번 이상 나온 칸 — 안쪽 객체가 먼저 끝나므로 마지막 것이 맨 위 객체다
    def keep_repeated(pairs):
        names = [name for name, _ in pairs]
        repeated_per_object.append(sorted({name for name in names if names.count(name) > 1}))
        return dict(pairs)
    try:
        values = json.loads(text, object_pairs_hook=keep_repeated)
    except ValueError as error:
        return [f'{path}: JSON이 아님 ({error})'], None
    if not isinstance(values, dict):
        return [f'{path}: 맨 위가 JSON 객체가 아님'], None
    errors = [f'{path}: {name} 칸이 두 번 이상 나옴 — 칸은 한 번만' for name in repeated_per_object[-1]]
    unknown = sorted(set(values) - set(PRACTICE_FIELDS))
    if unknown:
        errors.append(f'{path}: 모르는 칸 {unknown}')
    for field, allowed in (('language', LANGUAGES), ('kind', KINDS)):
        if field not in values:
            errors.append(f'{path}: {field} 칸이 없음')
        elif not isinstance(values[field], str) or values[field] not in allowed:
            errors.append(f'{path}: {field} 가 목록 밖 ({values[field]!r} — {" · ".join(allowed)})')
    title = values.get('title')
    if 'title' not in values:
        errors.append(f'{path}: title 칸이 없음')
    elif not isinstance(title, str):
        errors.append(f'{path}: title 이 문자열이 아님 ({title!r})')
    elif not title.strip():
        errors.append(f'{path}: title 이 비어 있음')
    elif title.splitlines() != [title]:
        errors.append(f'{path}: title 에 줄바꿈이 있음')
    elif any(unicodedata.category(character) == 'Cc' for character in title):
        errors.append(f'{path}: title 에 제어 문자가 있음 (탭·NUL 등)')
    elif len(title) > TITLE_LIMIT:
        errors.append(f'{path}: title 이 {len(title)}자 — {TITLE_LIMIT}자까지')
    if 'time_limit_seconds' not in values:   # 생략하면 backend 가 60으로 읽어 상한을 넘는다
        errors.append(f'{path}: time_limit_seconds 칸이 없음 — 정수 {TIME_LIMIT_RANGE[0]}~{TIME_LIMIT_RANGE[1]} 로 적는다')
    else:
        seconds = values['time_limit_seconds']
        if type(seconds) is not int or not TIME_LIMIT_RANGE[0] <= seconds <= TIME_LIMIT_RANGE[1]:   # bool은 int의 하위형이라 isinstance로는 통과한다
            errors.append(f'{path}: time_limit_seconds 는 정수 {TIME_LIMIT_RANGE[0]}~{TIME_LIMIT_RANGE[1]} ({seconds!r})')
    return errors, values

def rejected_by_node_runner(path):
    """러너가 Node 제출에서 거절하는 경로인가 — 러너 internal/language/node.go 의 isRejectedByNode 와 같은 경계
    (path = starter/·solution/ 기준, 확장자를 보지 않는다, 대소문자 그대로)."""
    segments = path.split('/')
    last = segments[-1]
    if 'node_modules' in segments or 'test' in segments[:-1] or last in ('package.json', 'tsconfig.json'):
        return True
    if any(infix in last for infix in ('.test.', '-test.', '_test.')):
        return True
    return (last.startswith('test-') and '.' in last[len('test-'):]) or last.startswith('test.')

def picked_by_node_test(path):
    """`node --test` 가 실행 폴더에서 테스트로 줍는 파일인가 — node 26 의 기본 무늬(`*.test.*` · `*-test.*` · `*_test.*` ·
    `test-*.*` · `test.*` · 폴더 `test` 아래)이고 확장자가 코드(js·mjs·cjs·ts·mts·cts)인 것. node_modules 아래는 줍지 않는다."""
    segments = path.split('/')
    stem, dot, extension = segments[-1].rpartition('.')
    if not dot or extension not in NODE_CODE_EXTENSIONS or 'node_modules' in segments:
        return False
    return ('test' in segments[:-1] or stem.endswith(('.test', '-test', '_test'))
            or stem.startswith('test-') or stem == 'test')

def picked_by_junit_launcher(path, extensions):
    """JUnit 런처가 테스트 클래스로 줍는 이름의 소스인가 — 마지막 조각의 확장자가 extensions 에 들고, 확장자를 뗀 이름이
    `Test` 로 시작하거나 `Test` · `Tests` 로 끝나는 것(런처의 기본 클래스 이름 무늬를 파일 이름에 댄 것 · 대소문자 그대로)."""
    stem, dot, extension = path.rsplit('/', 1)[-1].rpartition('.')
    return bool(dot) and extension in extensions and (stem.startswith('Test') or stem.endswith(('Test', 'Tests')))

def rejected_by_jvm_runner(path):
    """러너가 JVM(java · kotlin 같은 규칙) 제출에서 거절하는 경로인가 — 러너 internal/submission/jvm_rejection_test.go 의 표와
    같은 경계(path = starter/·solution/ 기준, 대소문자 그대로)."""
    segments = path.split('/')
    return (segments[-1] in ('module-info.java', 'junit-platform.properties') or 'META-INF' in segments
            or picked_by_junit_launcher(path, ('java', 'kt')))

def rejected_by_go_runner(path, test_paths):
    """러너가 Go 제출에서 거절하는 경로인가 — 러너 internal/language/go.go 의 goRejectedPaths 와 같은 경계
    (path = starter/·solution/ 기준, test_paths = tests/ 기준 파일 경로들, 대소문자 그대로). `go.mod` 는 tests/ 에 같은 경로가
    있으면 거절하지 않고 덮는다. `vendor` 라는 이름의 파일은 거절하지 않는다."""
    segments = path.split('/')
    last = segments[-1]
    if last.endswith('_test.go') or last in ('go.work', 'go.work.sum') or 'vendor' in segments[:-1]:
        return True
    return last == 'go.mod' and path not in test_paths

def picked_by_go_test(path):
    """`go test ./...` 가 테스트로 줍는 파일인가 — 마지막 조각이 `_test.go` 로 끝나고, 어느 조각도 `_` · `.` 으로 시작하지 않으며,
    폴더 조각에 `testdata` · `vendor` 가 없는 것(Go 가 건너뛰는 자리)."""
    segments = path.split('/')
    return (segments[-1].endswith('_test.go') and not any(segment.startswith(('_', '.')) for segment in segments)
            and not any(segment in ('testdata', 'vendor') for segment in segments[:-1]))

def rejected_by_rust_runner(path, test_paths):
    """러너가 Rust 제출에서 거절하는 경로인가 — 러너 internal/language/rust.go 의 rustRejectedPaths 와 같은 경계
    (path = starter/·solution/ 기준, test_paths = tests/ 기준 파일 경로들, 대소문자 그대로). `Cargo.toml` · `Cargo.lock` 은 tests/ 에
    같은 경로가 있으면 거절하지 않고 덮는다. `build.rs` 는 루트만이다 — `src/build.rs` 는 평범한 모듈이다."""
    segments = path.split('/')
    if segments[0] == 'tests' or path == 'build.rs' or segments[-1] in ('rust-toolchain', 'rust-toolchain.toml'):
        return True
    return segments[-1] in ('Cargo.toml', 'Cargo.lock') and path not in test_paths

def picked_by_cargo_test(path):
    """cargo 가 통합 테스트로 줍는 파일인가(path = 실습 폴더의 tests/ 기준) — `tests/<이름>.rs` 와 `tests/<이름>/main.rs` 만이다.
    더 깊은 파일은 모듈로 부르지 않으면 조용히 빠지고, 점으로 시작하는 이름은 cargo 가 건너뛴다."""
    return re.fullmatch(r'tests/[^./][^/]*(\.rs|/main\.rs)', path) is not None

def has_rust_test(text):
    """Rust 소스에 `#[test]` 가 있는가 — 주석 안의 것은 세지 않는다.
    단순화: 문법을 읽지 않고 `//` 뒤와 `/* … */` 를 지운 글에서 찾는다. 글자열 안의 `//` 도 주석으로 본다(같은 줄의 그 뒤에 있는
    `#[test]` 만 놓친다)."""
    return re.search(r'#\s*\[\s*test\s*\]', re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S)) is not None

def cargo_lock_errors(manifest_text, lock_text):
    """`tests/Cargo.lock` 의 내용 가운데 틀린 것(까닭만) — 문제의 패키지가 `Cargo.toml` 과 같은 name · version 으로 들어 있어야 한다."""
    try:
        packages = tomllib.loads(lock_text).get('package')
    except tomllib.TOMLDecodeError as error:
        return [f'TOML 로 읽을 수 없음 ({error})']
    try:
        package = tomllib.loads(manifest_text).get('package')
    except tomllib.TOMLDecodeError:
        return []   # Cargo.toml 의 오류 줄이 이미 난다
    if not isinstance(package, dict):
        return []   # 〃
    expected = (package.get('name'), package.get('version', '0.0.0'))   # version 을 적지 않으면 cargo 는 0.0.0 으로 본다
    if any(isinstance(entry, dict) and (entry.get('name'), entry.get('version')) == expected
           for entry in (packages if isinstance(packages, list) else ())):
        return []
    return [f'`Cargo.toml` 의 패키지(name {expected[0]} · version {expected[1]})가 없음 — 러너는 잠근 채(`--locked`) 빌드해서 '
            '둘이 다르면 늘 빌드 실패다']

def cargo_manifest_errors(text):
    """`tests/Cargo.toml` 의 내용 가운데 틀린 것(까닭만). `build = false` 가 없으면 제출의 build.rs 를 막는 것이 러너의 거절
    한 겹만 남는다. `autotests` · `[[test]]` 는 cargo 가 줍는 테스트를 바꿔, 빠진 테스트가 기대 목록에도 없는 채로 굳는다."""
    try:
        manifest = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        return [f'TOML 로 읽을 수 없음 ({error})']
    reasons = []
    package = manifest.get('package')
    if not isinstance(package, dict) or package.get('build') is not False:
        reasons.append('`[package]` 에 `build = false` 가 없음 — 빌드 단계에서 제출한 코드가 돌 수 있다')
    platforms = manifest.get('target')
    tables = [manifest, *(platforms.values() if isinstance(platforms, dict) else ())]
    kinds = ('dependencies', 'dev-dependencies', 'build-dependencies')
    if any(kind in table for table in tables if isinstance(table, dict) for kind in kinds):
        reasons.append('의존성의 표(`[dependencies]` · `[dev-dependencies]` · `[build-dependencies]`)를 두지 않는다 — 표준 라이브러리만 쓴다. '
                       '빈 표는 빌드되지만, 바깥 크레이트를 하나라도 적으면 네트워크가 없어 늘 빌드 실패다')
    if 'test' in manifest or (isinstance(package, dict) and 'autotests' in package):
        reasons.append('`autotests` · `[[test]]` 를 두지 않는다 — cargo 가 저절로 줍는 테스트가 달라져 일부가 조용히 빠질 수 있다')
    return reasons

def practice_folder_errors(practice_folder, relative):
    """실습 폴더 하나(`practice/<번호-이름>/`)의 꼴 — (틀린 곳 전부, 경고 전부)를 돌려준다(줄 = 주제 폴더 기준 경로: 까닭)."""
    kinds, sizes, errors = practice_tree(practice_folder, relative)
    warning_lines = []
    for name, kind in kinds.items():
        if '/' in name or kind == 'link':
            continue
        if name not in PRACTICE_ENTRIES:
            errors.append(f'{relative}/{name}: 실습 폴더에 둘 수 없음 (problem.md · practice.json · starter/ · tests/ · solution/ 만)')
        elif kind != PRACTICE_ENTRIES[name]:
            errors.append(f'{relative}/{name}: ' + ('폴더가 아님' if PRACTICE_ENTRIES[name] == 'directory' else '파일이 아님'))
    siblings = {}
    for path in kinds:
        parent, _, name = path.rpartition('/')
        siblings.setdefault((parent, name.lower()), []).append(name)
    for (parent, _), names in sorted(siblings.items()):
        if len(names) > 1:
            errors.append(f'{relative}/' + (f'{parent}/' if parent else '') + f': 대소문자만 다른 이름 {sorted(names)}'
                          ' — 대소문자를 가리지 않는 파일 시스템에서 부딪힌다')
    texts = {}
    for path, size in sizes.items():
        if size > FILE_SIZE_LIMIT:
            errors.append(f'{relative}/{path}: 크기 {size}바이트 — 파일 하나에 256KB까지'); continue
        try:
            with open(os.path.join(practice_folder, path), 'rb') as handle:
                texts[path] = handle.read().decode('utf-8')
        except OSError as error:
            errors.append(f'{relative}/{path}: 읽을 수 없음 ({error.strerror})')
        except UnicodeDecodeError:
            errors.append(f'{relative}/{path}: UTF-8이 아님')
    if len(sizes) > FILE_COUNT_LIMIT:
        errors.append(f'{relative}: 파일 {len(sizes)}개 — 실습 폴더 하나에 {FILE_COUNT_LIMIT}개까지')
    if sum(sizes.values()) > TOTAL_SIZE_LIMIT:
        errors.append(f'{relative}: 파일 크기의 합 {sum(sizes.values())}바이트 — 실습 폴더 하나에 2MB까지')

    for name in ('problem.md', 'practice.json', 'starter', 'tests'):
        if name not in kinds:
            errors.append(f'{relative}/{name}: 없음')
    if 'problem.md' in texts and not texts['problem.md'].strip():
        errors.append(f'{relative}/problem.md: 비어 있음')
    values = None
    if 'practice.json' in texts:
        json_errors, values = practice_json_errors(texts['practice.json'], f'{relative}/practice.json')
        errors += json_errors

    def contents(top):
        """top/ 아래의 (파일 경로 집합, 폴더 경로 집합) — top 기준 경로."""
        prefix = top + '/'
        return ({path[len(prefix):] for path, kind in kinds.items() if path.startswith(prefix) and kind != 'directory'},
                {path[len(prefix):] for path, kind in kinds.items() if path.startswith(prefix) and kind == 'directory'})
    trees = {top: contents(top) for top in ('starter', 'tests', 'solution') if kinds.get(top) == 'directory'}
    for top in ('starter', 'tests'):
        if top in trees and not trees[top][0]:
            errors.append(f'{relative}/{top}: 비어 있음 (파일이 하나 이상 있어야 한다)')
    if isinstance(values, dict) and values.get('kind') == 'design' and 'solution' not in kinds:
        errors.append(f'{relative}/solution: 없음 — kind 가 design 이면 모범 답안이 있어야 한다')
    if 'tests' in trees:
        test_files, test_directories = trees['tests']
        for other in ('starter', 'solution'):
            if other not in trees:
                continue
            other_files, other_directories = trees[other]
            other_by_lower = {}
            for other_path in other_files | other_directories:
                other_by_lower.setdefault(other_path.lower(), []).append(other_path)
            for path in sorted(test_files | test_directories):
                if path in other_files or (path in test_files and path in other_directories):
                    errors.append(f'{relative}/tests/{path}: {other}/{path} 와 경로가 겹침 — tests/ 는 그 위에 덮어쓴다')
                for other_path in sorted(other_by_lower.get(path.lower(), [])):
                    # 마지막 조각만 다를 때 한 번 — 위 폴더 조각이 다르면 그 폴더에서 이미 냈다
                    if other_path != path and other_path.rpartition('/')[0] == path.rpartition('/')[0]:
                        errors.append(f'{relative}/tests/{path}: {other}/{other_path} 와 대소문자만 다른 경로가 겹침'
                                      ' — 대소문자를 가리지 않는 파일 시스템에서 부딪힌다')
        if isinstance(values, dict) and values.get('language') == 'python' and not any(
                re.fullmatch(r'test_.*\.py', path.rsplit('/', 1)[-1]) for path in test_files):
            errors.append(f'{relative}/tests: Python 테스트 파일(`test_*.py`)이 없음')
    if 'starter' in trees and 'solution' in trees:
        for path in sorted(trees['starter'][0] - trees['solution'][0]):
            errors.append(f'{relative}/solution/{path}: 없음 — starter/{path} 가 있으면 solution 에도 둔다')
    language = values.get('language') if isinstance(values, dict) else None
    if language in NODE_TEST_EXTENSIONS:
        for top in ('starter', 'solution'):
            for path in sorted(trees[top][0]) if top in trees else ():
                if rejected_by_node_runner(path):
                    errors.append(f'{relative}/{top}/{path}: 러너가 Node 제출에서 거절하는 이름 — 테스트 파일 무늬'
                                  '(`*.test.*` · `*-test.*` · `*_test.*` · `test-*.*` · `test.*`) · 폴더 `test` · '
                                  '`package.json` · `tsconfig.json` · `node_modules` 는 starter/ · solution/ 에 두지 않는다')
    if language in NODE_TEST_EXTENSIONS and 'tests' in trees:   # tests/ 기준 경로 = Node 가 받는 테스트 파일의 인자
        extensions = NODE_TEST_EXTENSIONS[language]
        shown = ' · '.join(f'`*.test.{extension}`' for extension in extensions)
        if not any(picked_by_node_test(path) and re.fullmatch(r'.+\.test\.(' + '|'.join(extensions) + ')', path.rsplit('/', 1)[-1])
                   for path in trees['tests'][0]):
            errors.append(f'{relative}/tests: {language} 테스트 파일({shown})이 없음 — node_modules 아래의 것은 세지 않는다')
        for path in sorted(trees['tests'][0]):
            name = path.rsplit('/', 1)[-1]
            if language == 'typescript' and name == 'tsconfig.json':
                warning_lines.append(f'{relative}/tests/{path}: 쓰이지 않는다 — 러너는 이미지의 고정 tsconfig 로 타입 검사를 한다')
            if not picked_by_node_test(path):
                continue
            if not re.fullmatch(r'.+\.test\.(' + '|'.join(NODE_CODE_EXTENSIONS) + ')', name):
                errors.append(f'{relative}/tests/{path}: Node 가 테스트로 줍는 이름 — 늘 통과하는 테스트 하나가 결과에 더해진다. '
                              '보조 파일은 `*-test.*` · `*_test.*` · `test-*.*` · `test.*` · 폴더 `test` 를 피해 이름 짓는다')
            elif path.startswith('-'):
                errors.append(f'{relative}/tests/{path}: 경로가 `-` 로 시작 — Node 가 옵션으로 읽어 정직한 풀이도 실패한다. 이름을 바꾼다')
    if language in JVM_TEST_EXTENSIONS:
        for top in ('starter', 'solution'):
            for path in sorted(trees[top][0]) if top in trees else ():
                if rejected_by_jvm_runner(path):
                    errors.append(f'{relative}/{top}/{path}: 러너가 JVM 제출에서 거절하는 이름 — `module-info.java` · '
                                  '`junit-platform.properties` · 폴더 `META-INF` · 테스트 클래스 무늬(`Test*` · `*Test` · `*Tests`)의 '
                                  '`.java` · `.kt` 는 starter/ · solution/ 에 두지 않는다')
    if language in JVM_TEST_EXTENSIONS and 'tests' in trees:
        extension = JVM_TEST_EXTENSIONS[language]
        if not any(picked_by_junit_launcher(path, (extension,)) for path in trees['tests'][0]):
            errors.append(f'{relative}/tests: {language} 테스트 파일(`Test*.{extension}` · `*Test.{extension}` · `*Tests.{extension}`)이 없음'
                          ' — 다른 확장자의 소스는 러너가 컴파일하지 않아 세지 않는다')
        for path in sorted(trees['tests'][0]):
            if path.rsplit('/', 1)[-1] in JVM_BUILD_FILES:
                warning_lines.append(f'{relative}/tests/{path}: 쓰이지 않는다 — 러너는 이미지의 고정 명령으로 컴파일 · 실행한다')
    if language == 'go':
        test_paths = trees['tests'][0] if 'tests' in trees else set()
        for top in ('starter', 'solution'):
            for path in sorted(trees[top][0]) if top in trees else ():
                if rejected_by_go_runner(path, test_paths):
                    errors.append(f'{relative}/{top}/{path}: 러너가 Go 제출에서 거절하는 이름 — `*_test.go` · `go.work` · `go.work.sum` · '
                                  '폴더 `vendor` · tests/ 에 같은 경로가 없는 `go.mod` 는 starter/ · solution/ 에 두지 않는다')
    if language == 'go' and 'tests' in trees:
        if 'go.mod' not in test_paths:
            errors.append(f'{relative}/tests/go.mod: 없음 — Go 문제의 모듈 설정은 tests/ 의 루트에 둔다')
        for path in sorted(test_paths):
            segments = path.split('/')
            if segments[-1] == 'go.mod' and len(segments) > 1:
                errors.append(f'{relative}/tests/{path}: 하위 폴더의 go.mod — 따로 된 모듈이 되어 그 아래의 테스트가 조용히 빠진다')
            elif segments[-1] in ('go.work', 'go.work.sum') or 'vendor' in segments[:-1]:
                errors.append(f'{relative}/tests/{path}: Go 문제의 tests/ 에 `go.work` · `go.work.sum` · 폴더 `vendor` 는 두지 않는다')
        if not any(picked_by_go_test(path) for path in test_paths):
            errors.append(f'{relative}/tests: go 테스트 파일(`*_test.go`)이 없음 — `_` · `.` 으로 시작하는 이름과 '
                          '`testdata` · `vendor` 아래의 것은 Go 가 건너뛰어 세지 않는다')
    if language == 'rust':
        test_paths = trees['tests'][0] if 'tests' in trees else set()
        for top in ('starter', 'solution'):
            for path in sorted(trees[top][0]) if top in trees else ():
                if rejected_by_rust_runner(path, test_paths):
                    errors.append(f'{relative}/{top}/{path}: 러너가 Rust 제출에서 거절하는 이름 — 폴더 `tests` 아래 · 루트의 `build.rs` · '
                                  '`rust-toolchain` · `rust-toolchain.toml` · tests/ 에 같은 경로가 없는 `Cargo.toml` · `Cargo.lock` 은 '
                                  'starter/ · solution/ 에 두지 않는다')
            if top in trees and 'src/lib.rs' not in trees[top][0]:
                errors.append(f'{relative}/{top}/src/lib.rs: 없음 — 테스트가 가져다 쓰는 라이브러리의 뿌리다')
    if language == 'rust' and 'tests' in trees:
        for name in ('Cargo.toml', 'Cargo.lock'):
            if name not in test_paths:
                errors.append(f'{relative}/tests/{name}: 없음 — Rust 문제의 빌드 설정은 tests/ 의 루트에 둔다')
        if 'tests/Cargo.toml' in texts:
            errors += [f'{relative}/tests/Cargo.toml: {reason}' for reason in cargo_manifest_errors(texts['tests/Cargo.toml'])]
            if 'tests/Cargo.lock' in texts:
                errors += [f'{relative}/tests/Cargo.lock: {reason}'
                           for reason in cargo_lock_errors(texts['tests/Cargo.toml'], texts['tests/Cargo.lock'])]
        for path in sorted(test_paths):
            last = path.rsplit('/', 1)[-1]
            if last == 'Cargo.toml' and path != last:
                errors.append(f'{relative}/tests/{path}: 하위 폴더의 Cargo.toml — 따로 된 패키지가 되어 그 아래의 테스트가 조용히 빠진다')
            elif path == 'build.rs' or last in ('rust-toolchain', 'rust-toolchain.toml'):
                errors.append(f'{relative}/tests/{path}: Rust 문제의 tests/ 에 루트의 `build.rs` · `rust-toolchain` · '
                              '`rust-toolchain.toml` 은 두지 않는다')
            if picked_by_cargo_test(path):
                name = path.split('/')[1] if last == 'main.rs' and path.count('/') == 2 else last.removesuffix('.rs')
                if not re.fullmatch(r'[\w-]+', name):
                    errors.append(f'{relative}/tests/{path}: crate 이름이 될 수 없는 이름 `{name}` — 글자 · 숫자 · `_` · `-` 만 쓴다'
                                  '(점이나 빈칸이 들면 빌드 실패다)')
            elif path.endswith('.rs') and has_rust_test(texts.get(f'tests/{path}', '')):
                errors.append(f'{relative}/tests/{path}: cargo 가 직접 줍지 않는 자리에 `#[test]` 가 있음 — 모듈로 부르면 돌지만, 부르는 줄을 '
                              '빠뜨리면 조용히 빠지므로 여기에는 두지 않는다. cargo 가 직접 줍는 자리(`tests/tests/<이름>.rs` · '
                              '`tests/tests/<이름>/main.rs`)에 둔다')
        if not any(picked_by_cargo_test(path) for path in test_paths):
            errors.append(f'{relative}/tests: rust 테스트 파일(`tests/tests/<이름>.rs` · `tests/tests/<이름>/main.rs`)이 없음'
                          ' — cargo 는 더 깊은 파일을 테스트로 줍지 않는다')
    return errors, warning_lines

def practice_errors(folder):
    """주제 폴더의 `practice/` — 실습 폴더만 담는다. 이름이 틀린 실습 폴더도 안을 계속 검사한다. (오류, 경고)를 돌려준다."""
    practice = os.path.join(folder, 'practice')
    if os.path.islink(practice):
        return ['practice: 심볼릭 링크 — 실습 자리는 실제 폴더여야 한다'], []
    if not os.path.isdir(practice):
        return ['practice: 폴더가 아님 — 실습 자리는 `practice/<번호-이름>/` 폴더'], []
    try:
        names = sorted(os.listdir(practice))
    except OSError as error:
        return [f'practice: 폴더를 읽을 수 없음 ({error.strerror})'], []
    errors, warning_lines = [], []
    for name in names:
        relative = f'practice/{name}'
        full = os.path.join(practice, name)
        if os.path.islink(full):
            errors.append(f'{relative}: 심볼릭 링크 — 실습 폴더는 실제 폴더여야 한다'); continue
        if not os.path.isdir(full):
            errors.append(f'{relative}: practice/ 아래에는 실습 폴더만 둔다'); continue
        if not PRACTICE_NAME.fullmatch(name):
            errors.append(f'{relative}: 폴더 이름은 `<두 자리 번호>-<소문자·숫자·하이픈>` (예: 01-two-sum)')
        folder_errors, folder_warnings = practice_folder_errors(full, relative)
        errors += folder_errors
        warning_lines += folder_warnings
    return errors, warning_lines

STUDY_PARTS = ('절', '새 질문', '힌트', '정답의 요소', '바꾼 질문', '통합')   # `4-study.md` 의 `##` — 이것만, 이 차례로
STUDY_OPTIONAL_PARTS = ('새 질문',)
STUDY_PARTS_WITHOUT_ITEMS = ('새 질문', '통합')   # `###` 를 두지 않고 줄만 두는 `##`
STUDY_LABEL = re.compile(r'[QN][1-9][0-9]*')   # 기존 질문 `Q<수>` · 새 질문 `N<수>` — ASCII 숫자, 0 으로 시작하지 않는다
STUDY_FENCE_OPENING = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
STUDY_MATERIALS = (   # (`##` 이름, 줄의 머리, 최소, 최대, 세는 말)
    ('힌트', r'[0-9]+\. ', 3, 3, '칸'),
    ('정답의 요소', r'- ', 2, 6, '줄'),
    ('바꾼 질문', r'- ', 1, 3, '줄'),
)
STUDY_ANSWER = ' — 답: '   # 바꾼 질문의 줄 끝에 붙이는 답의 구분자(선택)
STUDY_LINKS = (1, 2)   # `## 통합` 의 연결 쓰기 줄 수

def study_fence_lines(text):
    """[(줄, 울타리 줄이거나 그 안인가)] — 학습 콘텐츠 검사의 울타리 판정. backend `DocumentSections` 의
    openingFenceOf · closesFence 와 같다(0 ~ 3칸 들여쓰기 · 백틱 울타리의 info 에 백틱이 있으면 울타리가 아님 ·
    닫는 줄은 같은 글자로 여는 것 이상의 길이이고 뒤에 빈칸만). 기존 검사의 `strip_fences` 와는 따로다."""
    out, fence = [], None
    for line in text.split('\n'):
        if fence:
            content = line.lstrip(' ')
            marker = content.rstrip()
            if len(line) - len(content) <= 3 and len(marker) >= len(fence) and set(marker) == {fence[0]}:
                fence = None
            out.append((line, True))
            continue
        opening = STUDY_FENCE_OPENING.match(line)
        if opening and not (opening.group(1)[0] == '`' and '`' in opening.group(2)):
            fence = opening.group(1)
            out.append((line, True))
        else:
            out.append((line, False))
    return out

def filled(line, head):
    """줄이 head 로 시작하고 그 뒤에 공백(유니코드 공백 포함)이 아닌 글이 있는가."""
    match = re.match(head + r'(.*)$', line)
    return bool(match and match.group(1).strip())

def study_question_names(question_text):
    """`1-question.md` 의 `## 질문` 절 안의 ASCII `N. ` 줄 → `Q<N>` 들(backend `QuizSplitter` 와 같은 규칙 —
    `#` · `##` 머리가 절을 끝낸다 · 울타리 안은 보지 않는다)."""
    names, inside = [], False
    for line, fenced in study_fence_lines(question_text):
        if fenced:
            continue
        heading = re.match(r'^(#{1,6})(?:[ \t]|$)', line)
        if heading:
            if len(heading.group(1)) <= 2:
                inside = len(heading.group(1)) == 2 and line[2:].strip() == '질문'
            continue
        number = re.match(r'^([0-9]{1,9})\. ', line)
        if inside and number:
            names.append(f'Q{int(number.group(1))}')
    return names

def summary_section_names(summary):
    """정리 글의 울타리 밖 `## ` · `### ` 머리 → [(부모 `##` 제목 또는 None, 제목, 본문이 있는가)] (차례대로).
    본문 = 그 머리 줄 다음부터 다음 `##` · `###` 앞까지의 비어 있지 않은 줄. 울타리 판정은 study_fence_lines."""
    names, parent = [], None
    for line, fenced in study_fence_lines(summary):
        heading = None if fenced else re.match(r'^(#{2,3}) (.*)$', line)
        if heading:
            title = heading.group(2).strip()
            if heading.group(1) == '##':
                parent = title
                names.append([None, title, False])
            else:
                names.append([parent, title, False])
        elif names and line.strip():
            names[-1][2] = True
    return [tuple(name) for name in names]

def study_section_key(name, names, summary_name):
    """`## 절` 의 `###` 제목 → (정리 글의 절, 까닭). 부모 없이 쓴 제목은 그 제목의 `##` 하나 또는 하나뿐인 `###`,
    `<부모> > <제목>` 은 그 부모 아래 하나뿐인 `###`(또는 `##`)."""
    parent, separator, title = name.partition(' > ')
    if separator:
        matches = [entry for entry in names if entry[:2] == (parent, title)]
        if len(matches) > 1:
            return None, f'{summary_name} 에서 같은 부모 아래 같은 제목이 둘 이상 — 적을 수 없다'
    else:
        candidates = [entry for entry in names if entry[1] == name]
        tops = [entry for entry in candidates if entry[0] is None]
        matches = tops if len(tops) == 1 else candidates
        if len(matches) > 1:
            if len({entry[0] for entry in matches}) < len(matches):
                return None, f'{summary_name} 에서 같은 부모 아래 같은 제목이 둘 이상 — 적을 수 없다'
            return None, f'{summary_name} 에 같은 제목이 둘 이상 — `<부모 ## 제목> > {name}` 으로 부모를 적는다'
    if not matches:
        return None, f'{summary_name} 의 `##` · `###` 제목에 없음'
    return matches[0], None

def study_errors(text, summary, question_text, summary_name):
    """`4-study.md` 의 꼴(빈 절 · 빈 불릿 · 언어 태그 · 제목의 경로는 파일별 규칙이 본다). 절 이름의 재료는 정리 글 summary,
    오류 문구는 그 파일 이름 summary_name(cs `2-summary.md` · 변천사 편 `post.md`)으로 말한다.
    오류 줄 = `4-study.md: <까닭>`. 울타리(study_fence_lines)는 두지 않는다 — 여는 줄마다 오류 한 줄, 그 안은 보지 않는다."""
    errors = []
    def error(reason):
        errors.append(f'{STUDY}: {reason}')
    def unknown_lines(where, lines, pattern):
        for line in lines:   # 빈 불릿은 파일별 규칙이 낸다
            if line.strip() and not re.match(r'^\s*-\s*$', line) and not re.match(pattern, line):
                error(f'{where}: 꼴이 아닌 줄 `{line.strip()[:40]}`')

    parts, current, last, title_seen = {}, None, -1, False   # parts = {`##` 이름: {'lines': 첫 `###` 앞 줄, 'items': [(`###` 제목, 줄)]}}
    previous_fenced = False
    for line, fenced in study_fence_lines(text):
        if fenced:   # 학습 글에는 울타리를 두지 않는다 — 여는 줄에서 한 번 내고, 울타리 안은 보지 않는다
            if not previous_fenced:
                where = f'`## {current}`' if current else '첫 `##` 앞' if last < 0 else '모르는 절'
                error(f'{where}: 코드 울타리를 두지 않는다 (`{line.strip()[:20]}`)')
            previous_fenced = True
            continue
        previous_fenced = False
        heading = re.match(r'^(#{2,3}) (.*)$', line)
        if heading and heading.group(1) == '##':
            current = heading.group(2).strip()
            if current not in STUDY_PARTS:
                error(f'모르는 절 `## {current}` — ' + ' · '.join(STUDY_PARTS) + ' 만 둔다')
                current = None
                continue
            index = STUDY_PARTS.index(current)
            if index == last:
                error(f'`## {current}` 을 두 번 적음')
            elif index < last:
                error(f'`## {current}` 의 차례가 틀림 — ' + ' · '.join(STUDY_PARTS) + ' 차례로 한 번씩')
            last = max(last, index)
            parts.setdefault(current, {'lines': [], 'items': []})
        elif last < 0:   # 첫 `##` 앞 — 제목(H1) 한 줄과 빈 줄만
            if line.strip() and title_seen:
                error(f'제목과 첫 `##` 사이에는 빈 줄만 둔다 (`{line.strip()[:40]}`)')
            title_seen = title_seen or bool(line.strip())
        elif current is None:   # 모르는 절의 몸
            continue
        elif heading and current not in STUDY_PARTS_WITHOUT_ITEMS:
            parts[current]['items'].append((heading.group(2).strip(), []))
        elif parts[current]['items']:
            parts[current]['items'][-1][1].append(line)
        else:
            parts[current]['lines'].append(line)
    for name in STUDY_PARTS:
        if name not in parts and name not in STUDY_OPTIONAL_PARTS:
            error(f'`## {name}` 절이 없음')
    empty = {'lines': [], 'items': []}
    for name in STUDY_PARTS:   # `###` 를 두는 절 — 첫 `###` 앞에는 글을 두지 않는다
        if name not in STUDY_PARTS_WITHOUT_ITEMS:
            unknown_lines(f'`## {name}`', parts.get(name, empty)['lines'], r'(?!)')

    belong = {}   # 질문 → 속한 곳들
    def take(place, value):
        taken = []
        for label in value.strip().split(', '):
            if not STUDY_LABEL.fullmatch(label):
                error(f'{place}: 퀴즈 칸 `{label}` 의 이름이 `Q<수>` · `N<수>` 꼴이 아님')
            elif label in taken:
                error(f'{place}: 퀴즈 줄에 `{label}` 을 두 번 적음')
            else:
                taken.append(label)
                belong.setdefault(label, []).append(place)
    def quiz_lines(lines):
        return [quiz.group(1) for line in lines for quiz in [re.match(r'^- 퀴즈: (.*)$', line)] if quiz]

    # 절 제목과 읽기 전 질문
    names = summary_section_names(summary)
    seen = set()
    if '절' in parts and not parts['절']['items']:
        error('`## 절` 에 적은 `###` 가 하나도 없음')
    for name, lines in parts.get('절', empty)['items']:
        place = f'절 `{name}`'
        key, reason = study_section_key(name, names, summary_name)
        if reason:
            error(f'{place}: {reason}')
        elif not key[2]:
            error(f'{place}: {summary_name} 에서 제목만 있고 본문이 없는 절 — 적을 수 없다')
        if key in seen:
            error(f'{place}: 같은 절을 두 번 적음')
        elif key:
            seen.add(key)
        pre_questions = [line for line in lines if line.startswith('- 읽기 전 질문:')]
        if any(not filled(line, '- 읽기 전 질문: ') for line in pre_questions):
            error(f'{place}: 읽기 전 질문의 글이 비어 있음 (`- 읽기 전 질문: <글>`)')
        if len(pre_questions) != 1:
            error(f'{place}: 읽기 전 질문이 {len(pre_questions)}개 (절마다 하나)')
        quizzes = quiz_lines(lines)
        if len(quizzes) > 1:
            error(f'{place}: 퀴즈 줄이 {len(quizzes)}개 (하나까지)')
        for value in quizzes:
            take(place, value)
        unknown_lines(place, lines, r'^- (읽기 전 질문:|퀴즈: )')

    # 통합
    lines = parts.get('통합', empty)['lines']
    if '통합' in parts:
        links = [line for line in lines if line.startswith('- 연결 쓰기:')]
        if any(not filled(line, '- 연결 쓰기: ') for line in links):
            error('`## 통합` 의 연결 쓰기의 글이 비어 있음 (`- 연결 쓰기: <글>`)')
        if not STUDY_LINKS[0] <= len(links) <= STUDY_LINKS[1]:
            error(f'`## 통합` 의 연결 쓰기가 {len(links)}줄 (한 줄 또는 두 줄)')
        quizzes = quiz_lines(lines)
        if not quizzes:
            error('`## 통합` 에 퀴즈가 없음 (질문 하나 이상)')
        elif len(quizzes) > 1:
            error(f'`## 통합` 의 퀴즈 줄이 {len(quizzes)}개 (하나)')
        for value in quizzes:
            take('통합', value)
        unknown_lines('`## 통합`', lines, r'^- (연결 쓰기:|퀴즈: )')

    # 새 질문의 목록 · 질문마다의 재료
    defined = set()
    listed = [line for line in parts.get('새 질문', empty)['lines'] if line.strip() and not re.match(r'^\s*-\s*$', line)]
    if '새 질문' in parts and not listed:
        error('`## 새 질문` 에 목록이 없음 — 새 질문이 없으면 이 절을 쓰지 않는다')
    for line in listed:
        label = re.match(r'^- (N[1-9][0-9]*)\. \(([^()]*)\) (.*)$', line)
        if not label or not label.group(2).strip() or not label.group(3).strip():
            error(f'`## 새 질문`: 꼴이 아닌 줄 `{line.strip()[:40]}` — `- N<수>. (<유형>) <질문 한 줄>` 만 둔다')
        elif label.group(1) in defined:
            error(f'`## 새 질문` 에 `{label.group(1)}` 을 두 번 적음')
        else:
            defined.add(label.group(1))
    materials = {}
    for name, head, _, _, _ in STUDY_MATERIALS:
        entries = materials[name] = {}
        for label, lines in parts.get(name, empty)['items']:
            if not STUDY_LABEL.fullmatch(label):
                error(f'`## {name}` 의 `### {label[:40]}` 이 질문의 이름(`Q<수>` · `N<수>`)이 아님')
            elif label in entries:
                error(f'`## {name}` 에 `### {label}` 을 두 번 적음')
            else:
                entries[label] = [line for line in lines if filled(line, head)]
                for line in lines:
                    if line.strip() and not re.match(r'^\s*-\s*$', line) and not filled(line, head):
                        error(f'`{label}` 의 {name}: 꼴이 아닌 줄 `{line.strip()[:40]}`')
    for label, lines in materials['바꾼 질문'].items():
        for line in lines:
            question, separator, answer = line.partition(STUDY_ANSWER)
            near_separators = len(re.findall(r'[—–\-(]\s*답\s*:', line))
            if separator and not answer.strip():
                error(f'`{label}` 의 바꾼 질문: ` — 답:` 뒤가 비어 있음')
            elif near_separators > line.count(STUDY_ANSWER) or line.count(STUDY_ANSWER) > 1:
                error(f'`{label}` 의 바꾼 질문: 답의 구분자는 정확히 ` — 답: <한 줄>` 하나 (`{line.strip()[:40]}`)')

    # 질문의 실재 · 속함 · 재료의 수
    questions = study_question_names(question_text)
    order = lambda label: (label[0] == 'N', int(label[1:]))
    for label in sorted(belong, key=order):
        if label.startswith('N') and label not in defined:
            error(f'`{label}` 의 정의가 `## 새 질문` 에 없음')
        elif label.startswith('Q') and label not in questions:
            error(f'`{label}` 은 1-question.md 의 `## 질문` 절에 없는 번호')
        if len(belong[label]) > 1:
            error(f'`{label}` 이 여러 곳에 속함 (' + ' · '.join(belong[label]) + ')')
        for name, _, low, high, unit in STUDY_MATERIALS:
            count = len(materials[name].get(label, []))
            if not low <= count <= high:
                error(f'`{label}` 의 {name} {count}{unit} ({low}{unit}' + (f' ~ {high}{unit}' if high != low else '') + ')')
        hint_numbers = [line.split('.')[0] for line in materials['힌트'].get(label, [])]
        if len(hint_numbers) == 3 and hint_numbers != ['1', '2', '3']:
            error(f'`{label}` 의 힌트 번호가 {hint_numbers} (`1.` ~ `3.` 차례로)')
    stray = set(questions) | defined | {label for entries in materials.values() for label in entries}
    for label in sorted(stray - set(belong), key=order):
        error(f'`{label}` 이 어느 절에도 통합에도 속하지 않음')
    return errors

def file_errors(folder, f, t, rel):
    """파일별 규칙(정리 글 · 질문 · 정답 · `4-study.md`) — H1 · 제목 아래 머리말 · 빈 절 · 빈 불릿 · 링크 · 언어 태그."""
    errs = []
    L = t.split('\n')
    s = 0
    h = next((i for i in range(s, len(L)) if L[i].strip()), None)   # 첫 비어 있지 않은 줄 = H1이어야 한다
    if h is None or not L[h].startswith('# '):
        errs.append(f'{f}: 첫 줄이 H1이 아님')
    else:
        te = title_error(f, L[h], rel)
        if te:
            errs.append(te)
        j = h + 1
        while j < len(L) and L[j].strip() == '':
            j += 1
        if j < len(L) and (L[j].startswith('>') or re.search(r'Claude 초안|✅ 검수 완료', L[j])):
            errs.append(f'{f}: 제목 아래 머리말·표식')
    e = empty_sections(t)
    if e:
        errs.append(f'{f}: 빈 절 {e[:3]}')
    if re.search(r'^\s*-\s*$', t, flags=re.M):
        errs.append(f'{f}: 빈 불릿')
    bl = links(folder, strip_fences(t))   # 2026-10-08: 코드 펜스 안 `[a..b]` 오탐 제외
    if bl:
        errs.append(f'{f}: 깨진 링크 {bl[:3]}')
    uf = untagged_fences(t)
    if uf:
        errs.append(f'{f}: 언어 태그 없는 코드 펜스 {len(uf)}개 (줄 {uf[:5]})')
    return errs

def material_errors(folder, kind, files, study, summary, legacy=False):
    """주제의 종류(kind)가 같게 거는 것 — files(kind.checked)와 `4-study.md` 의 파일별 규칙 · 질문과 정답의 번호 ·
    질문 수(kind.questions) · `4-study.md` 의 꼴(절 이름의 재료 = 정리 글 summary)."""
    errs = []
    rel = title_path(folder, kind)
    for f, t in list(files.items()) + ([(STUDY, study)] if study is not None else []):
        errs += file_errors(folder, f, t, rel)
    q = [int(m) for m in re.findall(r'^(\d+)\. ', files['1-question.md'].split('## 복습 기록')[0], flags=re.M)]
    a = [int(m) for m in re.findall(r'^### (\d+)\. ', files['3-answer.md'], flags=re.M)]
    low, high = kind.questions
    if q != a:
        errs.append(f'Q/A 번호 불일치 q={q} a={a}')
    elif not (low <= len(q) and (len(q) <= high or legacy)):   # 2026-10-08: metadata `형식 | 과제 이식`·`원고 이관`(질문 무손실 이관)은 상한만 면제
        errs.append(f'질문 수 {len(q)} ({low}~{high})')
    if study is not None:
        errs += study_errors(study, summary, files['1-question.md'], kind.summary)
    return errs

def episode_errors(folder):
    """변천사 편 하나(`history/<갈래>/<편>/`)의 오류 — 폴더 이름 · 든 것 · 네 파일, 그리고 material_errors."""
    errs = []
    rel = title_path(folder, HISTORY_EPISODE)
    if unicodedata.normalize('NFC', rel) != rel:
        errs.append('폴더 이름이 NFC 가 아님 — 한글은 완성형(NFC)으로 쓴다')
    if not HISTORY_TOPIC_PATH.fullmatch(rel):
        errs.append(f'주제 경로 `{rel}` 가 `history/<갈래>/<편>` 꼴이 아님 — 두 마디, 마디마다 첫 글자는 영문·숫자,'
                    ' 그 뒤는 영문·숫자·한글 음절·`._-` 로 100자까지')
    elif rel.rsplit('/', 1)[-1] == 'practice':   # 사이트는 `practice` 를 실습 자리로 보아 주제에서 뺀다
        errs.append(f'주제 경로 `{rel}` 의 편 이름이 `practice` — 실습 자리의 이름이라 편으로 쓸 수 없다')
    names = sorted(os.listdir(folder))
    texts = {}
    def unreadable(error):
        errs.append(f'{os.path.relpath(error.filename, folder)}: 폴더를 읽을 수 없음 ({error.strerror})')
    for current, directories, file_names in os.walk(folder, onerror=unreadable):   # 링크는 따라가지 않는다
        for name in sorted(directories + file_names):
            full = os.path.join(current, name)
            path = os.path.relpath(full, folder).replace(os.sep, '/')
            if os.path.islink(full):
                errs.append(f'{path}: 심볼릭 링크 — 편 폴더 아래에는 둘 수 없다')
            elif path in EPISODE_FILES:
                if not os.path.isfile(full):
                    errs.append(f'{path}: 파일이 아님'); continue
                try:
                    with open(full, encoding='utf-8') as handle:
                        texts[path] = handle.read()
                except UnicodeDecodeError:
                    errs.append(f'{path}: UTF-8이 아님 — 읽을 수 없음')
                except OSError as error:
                    errs.append(f'{path}: 읽을 수 없음 ({error.strerror})')
            elif name.lower().endswith('.md') and name in file_names:
                errs.append(f'{path}: 편 폴더 아래에 둘 수 없는 글 — md 는 ' + ' · '.join(EPISODE_FILES) + ' 뿐(점 파일 · 하위 폴더 포함)')
    errs += [f'{name} 없음' for name in EPISODE_FILES if name not in names]
    if len(texts) < len(EPISODE_FILES):
        return errs
    files = {name: texts[name] for name in HISTORY_EPISODE.checked}   # `post.md` 에는 파일 규칙을 걸지 않는다
    return errs + material_errors(folder, HISTORY_EPISODE, files, texts[STUDY], texts['post.md'])

def check(folder):
    """(errors, warnings)를 돌려준다."""
    folder = folder.rstrip('/')
    if topic_kind(folder) is HISTORY_EPISODE:   # 변천사 편에는 정리 글의 경고가 없다
        return episode_errors(folder), []
    errs, warns = [], []
    files = {}
    for f in CS_TOPIC.checked:
        p = os.path.join(folder, f)
        if not os.path.exists(p):
            errs.append(f'{f} 없음'); continue
        files[f] = open(p, encoding='utf-8').read()
    for x in os.listdir(folder):
        if x == 'practice':   # 실습의 경고는 글의 경고와 따로 — legacy 노트에서도 낸다
            practice_errs, warns = practice_errors(folder)
            errs += practice_errs
        elif not x.endswith('.md'):
            errs.append(f'비-md 파일 {x}')
    if len(files) < 3:
        return errs, warns
    s = files['2-summary.md']
    top = [re.sub(r'^## ', '', l).strip() for l in strip_fences(s).split('\n') if l.startswith('## ')]
    if top != SK:
        errs.append(f'2-summary 최상위 헤딩 {top} != {SK}')
    # 2026-10-01 header-cleanup: 상태는 metadata.md, 제목 아래 인용문 머리말 금지
    mp = os.path.join(folder, 'metadata.md')
    legacy = False
    if not os.path.exists(mp):
        errs.append('metadata.md 없음')
    else:
        mt = open(mp, encoding='utf-8').read()
        legacy = bool(re.search(r'^\| 형식 \| (과제 이식|원고 이관) \|', mt, flags=re.M))
        errs += metadata_errors(mt)
    study_path = os.path.join(folder, STUDY)
    study = open(study_path, encoding='utf-8').read() if os.path.exists(study_path) else None
    errs += material_errors(folder, CS_TOPIC, files, study, files['2-summary.md'], legacy)
    if not legacy:
        warns = warnings(files) + warns
    return errs, warns

def all_leaves():
    """cs/ 아래 1-question.md가 있는 폴더 전부와, 그런 폴더 밖의 `practice/` 전부(저장소 루트 기준 상대 경로, 정렬).
    `practice/` 안으로는 내려가지 않는다 — 실습 폴더 안의 `1-question.md`는 글이 아니다."""
    out, orphans = [], []
    for dp, dn, fn in os.walk(os.path.join(ROOT, 'cs')):
        if 'practice' in dn:
            dn.remove('practice')
            if '1-question.md' not in fn:
                orphans.append(os.path.relpath(os.path.join(dp, 'practice'), ROOT))
        if '1-question.md' in fn:
            out.append(os.path.relpath(dp, ROOT))
    return sorted(out), sorted(orphans)

def history_episodes():
    """history/ 아래에서 세 학습 파일 가운데 하나라도 있는 폴더 전부(이름은 대소문자 무시 · 깊이 · 숨은 폴더를 가리지 않는다 —
    틀린 자리와 틀린 이름도 잡는다)."""
    return sorted(os.path.relpath(dp, ROOT) for dp, dn, fn in os.walk(os.path.join(ROOT, 'history'))
                  if {name.lower() for name in fn} & set(HISTORY_STUDY_FILES))

def links_into_history(episodes):
    """저장소 전체(`.git` 제외)에서 `history/` 안(뿌리 포함)을 가리키는 심볼릭 링크 전부 — 숨긴 학습 파일을 다른 경로로
    내보이는 우회. 훑는 편(episodes) 아래의 링크는 편의 검사가 낸다. 깨진 링크도 가리키는 곳으로 판정한다."""
    history = os.path.realpath(os.path.join(ROOT, 'history'))
    found = []
    for dp, dn, fn in os.walk(ROOT):
        if '.git' in dn:
            dn.remove('.git')
        relative = os.path.relpath(dp, ROOT)
        if any(relative == episode or relative.startswith(episode + os.sep) for episode in episodes):
            dn.clear()
            continue
        for name in dn + fn:
            full = os.path.join(dp, name)
            if not os.path.islink(full):
                continue
            target = os.path.realpath(full)
            if target == history or target.startswith(history + os.sep):
                found.append(os.path.relpath(full, ROOT))
    return sorted(found)

if __name__ == '__main__':
    args = sys.argv[1:]
    stray = []   # (경로, 까닭) — 주제 폴더가 아닌 곳의 틀림
    if args == ['--all']:
        os.chdir(ROOT)
        args, orphans = all_leaves()
        episodes = history_episodes()
        args += episodes
        stray = [(d, 'practice: 주제 폴더(`1-question.md`가 있는 폴더) 밖의 실습 자리 — 실습 폴더는 주제 폴더 안에만 둔다')
                 for d in orphans]
        stray += [(d, '심볼릭 링크 — `history/` 안을 가리키는 링크는 두지 않는다(변천사 편의 숨긴 글이 다른 경로로 보인다)')
                  for d in links_into_history(set(episodes))]
    elif not args or '--all' in args:
        sys.exit('사용법: check_notes.py <노트 폴더>... | --all')
    bad = nw = 0
    for d in args:
        e, w = check(d)
        print(('FAIL ' if e else 'PASS ') + d)
        for x in e:
            print('    ', x)
        for x in w:
            print('     WARN', x)
        bad += bool(e)
        nw += len(w)
    for d, reason in stray:
        print('FAIL ' + d)
        print('    ', reason)
    bad += len(stray)
    print(f'== {len(args) + len(stray) - bad} PASS / {bad} FAIL · WARN {nw}건(exit code 무관)')
    sys.exit(1 if bad else 0)
