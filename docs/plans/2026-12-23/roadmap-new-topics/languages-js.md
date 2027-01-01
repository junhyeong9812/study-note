# 로드맵의 새 주제 — languages/js 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 53-node-test-runner-and-assert — `node:test` 와 `assert` (2026-12-31)

### 범위

- 테스트를 쓰고 실패 출력을 읽는 법: 통과와 실패를 정하는 규칙(예외 · 돌려준 프라미스) · TAP 실패 블록의 `name` · `code` · `expected` · `actual` · 스택의 첫 줄 · `node:assert` 와 `node:assert/strict` 의 비교 차이 · `deepEqual` 이 보는 것과 diff 읽기 · `assert.throws` 의 둘째 인자와 놓치는 통과 · 기다리지 않은 프라미스와 `assert.rejects` · `describe` 와 훅 넷이 도는 차례 · 하위 테스트의 `await` · 돌지 않는 테스트(파일 이름 무늬 · `skip` · `todo` · `only` · 깨진 import) · 실습의 테스트 파일이 쓰는 꼴(반복문이 만든 테스트 · 메시지 인자).
- 도구의 문법과 출력까지만 맡았다. 무엇을 검사할 것인가 · 테스트 대역 · 픽스처는 `cs/testing` 을 가리켰다. mock · 커버리지 · 스냅샷 · 워치 모드는 이름만 적었고, `t.plan` 은 「더 들어가면」 에 무엇을 세는지만 적었다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`. 영역 목록(`languages/js/syntax/README.md`)에 53번 줄 하나를 더했다.

### 꼴에서 정한 것

- 정리 글의 절 골격은 이 갈래의 기존 주제(39 · 52번)를 따랐다(한눈에 · 답하려는 질문 · 동작 방식 `(N)` · 문법 · 어디서 틀리나 · 구현 세부사항 대 언어 보장 · 언제 쓰고 언제 안 쓰나 · 핵심 문장 · 관련 자료 · 용어 풀이 · 더 들어가면 · 실행 환경). 분량을 이 작업의 기준(300 ~ 450줄)에 맞추느라 기존 주제가 머리에 두는 판 표시 블록과 「실행 환경」 의 층 · 창 표는 두지 않고 글로 줄였다. 이 갈래의 기존 글이 쓰는 별표(★)는 쓰지 않았다.
- 목록의 분류 칸에 `도구`를 새로 썼다. `node:test` 와 `node:assert` 는 ECMAScript 가 아니라 Node 의 내장 모듈이고, 목록의 「뺀 것」 이 Node 런타임 API 를 이 갈래 밖으로 적고 있어 그 줄에 까닭(실습의 채점 도구)을 함께 적었다. 목록의 05번 뒤 줄들은 링크가 없는 꼴이지만 새 줄은 01 ~ 04번처럼 폴더 링크를 달았다.
- 질문 글은 질문이 쓰는 소스를 질문마다 그 몸 안에 넣었다. 테스트 이름이 답을 말하지 않도록 예측 문항의 테스트 이름은 `a` · `b` … 로 두었다. 2번은 출력을 읽는 문항이라 출력 블록을 함께 넣었다.
- 출력은 TAP 꼴로 실었다. 이 판(20.19.6)에서 표준 출력이 터미널이 아닐 때의 기본 리포터다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `node:test` · `node --test` · `assert.` 을 찾았다. `node:test` 의 문법과 출력 읽기를 맡은 글은 없었다. `cs/README.md` 8절이 실습의 규칙(테스트 도구 · 파일 이름 무늬)을 적고, `cs/testing/18` · `21` 이 실험의 도구로 이름만 쓴다.
- `languages/js/syntax/32`(예외와 `Error`) · `33`(동등성 세 종류) · `37`(처리되지 않은 거부) · `39`(async 함수는 프라미스를 돌려준다)가 정의한 것은 다시 설명하지 않고 가리켰다.
- `cs/testing/02`(좋은 단위 테스트) · `03`(테스트 대역) · `11`(픽스처)은 다시 쓰지 않고 가리켰다.
- Go 49 · Rust 58(다른 언어의 같은 자리)은 「관련 자료」 에서 링크만 했다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다). Node 저장소의 태그 아래 문서 원문이다.

- `doc/api/test.md`(태그 `v20.19.6`) — 들머리의 세 규칙과 종료 코드 · Subtests · Skipping tests · TODO tests · `describe()` and `it()` aliases · `only` tests · Filtering tests by name · Extraneous asynchronous activity · Running tests from the command line · Test runner execution model · Test reporters · `suite()` · `test()` 의 옵션 · 훅 넷. <https://github.com/nodejs/node/blob/v20.19.6/doc/api/test.md>
- `doc/api/assert.md`(태그 `v20.19.6`) — Strict assertion mode · Legacy assertion mode · Class: assert.AssertionError · `deepEqual()` · `deepStrictEqual()` 의 Comparison details · `equal()` · `ok()` · `rejects()` · `strictEqual()` · `throws()`. <https://github.com/nodejs/node/blob/v20.19.6/doc/api/assert.md>
- `doc/api/errors.md` · `doc/api/cli.md`(태그 `v20.19.6`) — `ERR_ASSERTION` · `ERR_TEST_FAILURE` · `--test` · `--test-only`.
- `doc/api/test.md`(태그 `v18.19.1`) — 안정성 표시(Experimental) · 기본 리포터.
- `doc/api/test.md` · `doc/api/assert.md`(태그 `v26.15.1`) — 기본 리포터의 변경 기록(v23.0.0) · 파일 무늬의 글롭 표기와 TypeScript 확장자 · 프로세스 격리 · `partialDeepStrictEqual` 이 있다는 것(글에는 쓰지 않았다).
- Node 의 배포 목록 <https://nodejs.org/dist/index.json> — 줄마다의 최신 판과 LTS 표시.

### 돌린 실험과 돌리지 못한 것

- 환경: Node 20.19.6(출력을 실은 판) · Node 18.19.1(대조) · 리눅스 x86-64. `node --test` 와 `node 파일` 로 돌렸다.
- 돌린 것: 통과와 실패의 다섯 테스트와 TAP · spec 출력(`e1`) · 두 모드의 호출 열 개(`e2`) · `deepEqual` 의 diff 여섯 가지(`e3`) · `assert.throws` 열세 가지(`e4`) · 비동기 테스트 일곱(`e5`) · 훅의 차례와 하위 테스트(`e6`) · `skip` · `todo` · `only` 와 `--test-only`(`e7` · `e7b`) · 파일 이름 무늬 열다섯 파일(`e7/find`) · 깨진 import 와 테스트 없는 파일(`e7/broken`) · 실습 꼴의 테스트 파일과 `assert.ok` 의 글(`e8`) · 거짓 통과가 종료 코드에 닿는지 · `todo` 실패와 `t.skip()` 뒤의 예외(`e9`) · 질문 열 개의 소스(`q1` ~ `q10`) · 단계 학습의 바꾼 질문(`v1` ~ `v9`).
- 질문 글의 소스 블록은 돌린 파일에서 기계로 조립했다. 정리 글과 정답 글의 출력 블록은 받은 출력과 줄 단위로 대조했다(모아 적거나 줄인 블록은 글에 그렇게 밝혔다).
- 출력에서 뺀 것: `duration_ms` 줄 · `---` · `...` 줄 · `node:internal` · `node:async_hooks` 의 스택 줄 · 요약의 일부 줄. 실행 폴더의 경로는 `<dir>` 로 바꿨다.
- 돌리지 않은 것: Node 22 이상(이 PC 에 없다 — 문서로만 적었다) · mock · 커버리지 · 스냅샷 · 워치 모드 · 콜백 꼴의 테스트 · `--test-name-pattern` · CommonJS(`require`) 꼴 · TypeScript 테스트 파일.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/js/syntax/32-error-handling-and-error/2-summary.md` 의 「관련 자료」 — "예외가 나와야 하는 경우를 테스트로 쓰는 법(`assert.throws`): `../53-node-test-runner-and-assert/`".
- `languages/js/syntax/39-async-await/2-summary.md` 의 「관련 자료」 — "`await` 를 빠뜨린 테스트가 통과로 적히는 예: `../53-node-test-runner-and-assert/`".
- `languages/js/syntax/33-equality-three-kinds/2-summary.md` 의 「관련 자료」 — "`assert.equal` 이 모드에 따라 `==` 와 `Object.is` 로 갈리는 것: `../53-node-test-runner-and-assert/`".
- `cs/README.md` 8절의 「JavaScript · TypeScript의 기본」 줄 — "`node:test` 로 쓴 테스트와 채점 출력을 읽는 법: `languages/js/syntax/53-node-test-runner-and-assert`".
- `cs/testing/12-test-smells-and-xunit-patterns/2-summary.md` 의 「관련 주제·근거」 — "`node:assert` 의 단언 문법과 실패 메시지 읽기: `languages/js/syntax/53-node-test-runner-and-assert`".

### 확인하지 못한 것

- 사이트의 실습 러너가 쓰는 Node 의 판과 리포터 · 옵션. 글에는 `cs/README.md` 8절(`node:test` · `node:assert` · 표준 라이브러리만)과 JavaScript 실습의 문제 글(`node --test`)이 적은 것만 옮겼다. 판이 다르면 출력의 글자(기본 리포터 · 메시지의 꼴 · 진단 줄)가 이 글과 다를 수 있다.
- Node 22 · 24 · 26 에서의 실행 결과. 기본 리포터가 23.0.0 부터 `spec` 이라는 것과 파일 무늬의 글롭 표기는 26.15.1 의 문서에서 읽은 것이다.
- 문서에 없고 실행에서만 본 것 넷: 테스트가 모두 통과했는데 처리되지 않은 거부로 자식 프로세스가 1 로 끝나면 파일 이름의 `not ok` 줄이 더해지는 것 · `t.skip()` 뒤에 예외가 올라온 테스트가 `fail 0` 인데 종료 코드 1 인 것 · 메시지를 준 `equal` 의 글에 값이 붙는지가 18 과 20 에서 다른 것 · 묶음이 요약의 `tests` 에 세지지 않는 것. 글에 관찰로 적었다.
- 문서의 예 `assert.deepEqual(/a/gi, new Date())` 는 레거시 모드에서 던지지 않는다고 적혀 있으나 두 판에서 던졌다. 글에 어긋남을 적고 그 줄에 기대지 않았다. 어느 판에서 바뀌었는지는 찾지 않았다.
- `languages/` 는 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 아홉이 정리 글의 제목과 같은 것 · 검사기의 `study_errors` 를 이 폴더에 직접 불러 오류 0 · 상대 링크의 실재 · 울타리의 짝 · 정답 글로 가는 링크가 없는 것은 따로 대조했다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조 (2026-12-31)

정리 글의 사실 문장 약 170개를 새로 받은 원문(`test.md` · `assert.md` · `errors.md` · `cli.md` 의 v20.19.6 · v18.19.1 · v26.15.1, 배포 목록)과 다시 돌린 출력(Node 20.19.6 · 18.19.1)에 맞춰 보았다. 영문 인용은 모두 원문과 글자가 같았고, 실은 출력은 다시 돌린 것과 같았다(줄인 자리를 밝히지 않은 곳 하나를 고쳤다). 정리 글에서 고친 것은 열다섯 곳이다. 출처나 실행보다 넓게 말한 문장(기다리지 않은 프라미스의 실패가 적히는 자리 · `AssertionError` 가 아닌 이름의 뜻 · 스택의 첫 줄 · 문자열을 둘째 인자로 준 `throws` · 등록과 실행의 차례 · `--test-only` 가 건너뛰는 범위), 종료 코드가 1 이 되는 까닭(러너가 직접 둔다 — `lib/internal/test_runner/harness.js` v20.19.6 을 새로 열었다), `t.plan` 이 세는 단언, 판이 다른 문서로 가던 링크 둘, `node --test` 로 채점한다는 말의 근거(문제 글로 바꿨다) 들이다. 질문 · 정답에서는 5번의 물음(옳은 답이 둘로 읽혔다)과 10번의 소스(`rate` 가 `NaN` 일 때 규칙 (1)도 어겨 정답과 어긋났다), 6번의 종료 코드 설명을 고쳤고, 단계 학습에서는 통과와 실패의 수를 말하던 힌트 둘을 고쳤다. 질문 열의 소스는 질문 글에서 뽑아 두 판에서 돌려 정답과 견줬고, 「바꾼 질문」 의 답도 돌려 확인했다. 남은 약한 곳은 Node 22 이상에서 돌려 보지 못한 것과 사이트 러너의 Node 판을 모르는 것이다.
