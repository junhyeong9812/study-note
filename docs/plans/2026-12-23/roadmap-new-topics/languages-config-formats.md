# 로드맵의 새 주제 — languages/config-formats 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 01-json-grammar-numbers-and-duplicates — JSON 의 문법 — 숫자와 중복 키 (2026-12-31)

### 범위

- 어떤 글자가 JSON 인가(값 일곱 가지 · 구조 글자 여섯 · 빈칸 네 글자 · 맨 위의 값), 문법에 없는 것(주석 · 끝 쉼표 · 작은따옴표 · 따옴표 없는 이름)과 그것을 받는 다른 형식(JSON5 · `jsonc`), 문자열의 이스케이프와 짝 없는 서로게이트, 숫자의 문법(앞의 0 · `+` · `NaN`), 같은 숫자 글자가 파서마다 다른 값이 되는 자리, 중복 키(표준의 SHOULD · 파서의 마지막 값 · 잡는 법 셋), 인코딩(UTF-8 · BOM · UTF-8 이 아닌 바이트).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "표준이 정한 것 / 파서가 고른 것"이고, 파서는 Python `json` · node `JSON.parse` · Go `encoding/json`(과 v2) · jq 넷으로 잡았다.
- 갈래의 첫 주제라 `languages/config-formats/README.md` 를 함께 만들었다(주제 목록에는 쓰인 01번 줄만 — 뒤 주제는 쓰는 워커가 줄을 더한다). 이 갈래는 `syntax/` 단 없이 주제 폴더를 바로 둔다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(367줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합) · `metadata.md`.

### 꼴에서 정한 것

- 정리 글 · 정답 글의 절 골격은 `languages/shell/syntax`(그 바탕인 `languages/go/syntax`)를 따랐다. 세 층의 이름은 「표준 보장 / 구현(파서) / 이 PC의 관찰」로 두었다.
- 질문 글은 `## 질문` 아래 번호 줄 하나에 질문 하나이고, 질문이 쓰는 입력은 그 질문의 몸 안에 코드 블록으로 넣었다(다른 질문을 가리키지 않는다).
- 정리 글의 출력 블록에는 실험 스크립트의 전문을 싣지 않았다. 표의 첫 칸이 입력 그대로이고, 입력을 파서에 건네는 도우미(`lib.sh`)만 한 번 실었다 — 분량(300 ~ 450줄)에 맞추려는 것이다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `issue/` 에서 RFC 8259 · I-JSON · 중복 키 · duplicate name · 2^53 · `MAX_SAFE_INTEGER` · `JSON.parse` · `json.loads` 를 찾았다. 판정은 (나) — 일부가 다뤄져 있어 그 부분은 짧게 쓰고 가리켰다.
- `cs/api-design/08-schema-and-serialization` 2절과 `cs/api-design/29-api-incidents` 가 "JSON 숫자와 2^53"과 64비트 ID 의 사례 · 서버 쪽 대처(문자열 필드)를 다룬다. 여기서는 사례와 대처를 다시 쓰지 않고 가리켰고, "문법에 타입과 정밀도가 없다"와 네 파서의 비교만 두었다.
- `cs/language/03-parsing-grammars-ast` 가 두 파서의 불일치(쿼리 문자열의 중복)와 JSON 중복 키를 세 줄로, 파서의 상한을 한 절로 다룬다. 앞단 · 뒷단의 위험과 상한은 가리키기만 했다.
- `languages/js/syntax/31-json` · `languages/python/syntax/47-json` · `languages/go/syntax/45-…` 가 언어의 값과 JSON 글자의 왕복(`toJSON` · `object_hook` · `omitempty` · `UseNumber` …)을 깊게 다룬다. 이 주제는 라이브러리의 쓰는 법을 다루지 않고, 같은 입력을 넷에 주었을 때의 차이만 표로 보였다. `NaN` 을 쓰는 쪽과 Go 의 대소문자 무시는 한 줄씩 두고 그 글들을 가리켰다.
- `cs/architecture/03-floating-point-ieee754`(53비트) · `cs/network/24-application-protocol-framing`(값을 줄마다 잇는 꼴)은 다시 설명하지 않고 가리켰다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- RFC 8259 The JavaScript Object Notation (JSON) Data Interchange Format — 1 ~ 10절 · 12절(문법 · SHOULD be unique · 숫자의 범위 · 이스케이프 · UTF-8 과 BOM · 파서와 생성기). <https://www.rfc-editor.org/rfc/rfc8259.txt>
- ECMA-404 2판(2017-12) — 서문 · 2절 Conformance · 6절 Objects · 8절 Numbers · 9절 String(PDF 를 글로 바꿔 읽었다). <https://ecma-international.org/publications-and-standards/standards/ecma-404/>
- RFC 7493 The I-JSON Message Format — 2절(UTF-8 · 서로게이트 · 숫자 · 중복 이름 금지) · 4.1절. <https://www.rfc-editor.org/rfc/rfc7493.txt>
- RFC 4627 — 2절의 `JSON-text = object / array`. <https://www.rfc-editor.org/rfc/rfc4627.txt>
- Python 3.12 `json` 문서 — 변환 표 · `object_pairs_hook` · `parse_float` · `parse_constant` · 「Standard Compliance and Interoperability」. <https://docs.python.org/3.12/library/json.html>
- Go `encoding/json` 꾸러미 문서(go1.27.5 판의 쪽) — `Unmarshal` 의 기본 타입 · U+FFFD · v1 과 v2 의 차이 목록. <https://pkg.go.dev/encoding/json>
- Go 1.27 Release Notes — `encoding/json/v2` 가 들어온 문단(중복 이름과 깨진 UTF-8 을 거절). <https://go.dev/doc/go1.27>
- ECMA-262(지금의 초안) 25.5.2 `JSON.parse` · 25.5.2.1 ParseJSON 의 Note 2 와 "It is not permitted …" 문장. <https://tc39.es/ecma262/multipage/structured-data.html>
- jq 1.7 Manual — 숫자 글자를 간직하는 규칙. <https://jqlang.org/manual/v1.7/>
- JSON5 명세 — 머리말과 1.1 Summary of Features. <https://spec.json5.org/>
- VS Code 문서 「JSON with Comments」. <https://code.visualstudio.com/docs/languages/json>
- YAML 1.2.2 — 1.2 YAML History 의 한 문장("strict superset of JSON"). <https://yaml.org/spec/1.2.2/>

### 돌린 실험과 돌리지 못한 것

- 환경: Python 3.12.3 · Node v18.19.1 · Go 1.27.1 · jq 1.7.1(꾸러미 1.7.1-3ubuntu0.24.04.4 — `jq --version` 은 `jq-1.7` 로 찍는다) · Ubuntu 24.04.5 LTS. `env -i` 에 `PATH` · `HOME` · `LC_ALL=C.UTF-8`.
- 돌린 것: 문법 전체(`e1`) · 없는 것(`e2`) · 문자열(`e3`) · 숫자의 문법과 `NaN` 을 쓰는 쪽(`e4`) · 숫자의 값(`e5`) · 중복 키(`e6`) · 인코딩(`e7`) · 손으로 고친 설정 파일(`e8` — 질문 8) · 작은 확인 13가지(`v-more` — 키의 차례 · 자바스크립트 리터럴 · 2^53 의 이웃 · `require` 와 BOM · 검사 도구의 종료 상태 · 단계 학습의 바꾼 질문에 적은 답 등).
- 출력은 고친 글자가 없다. 정리 글과 정답 글의 블록은 실행 결과 파일을 그대로 끼워 넣었다.
- 돌리지 않은 것: 자바의 Jackson · Gson, 루비, PHP, 브라우저의 엔진, Node 18 보다 새 판, jq 1.8, JSON5 · `jsonc` 를 읽는 파서(명세와 문서의 문장만 인용했다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/api-design/08-schema-and-serialization/2-summary.md` 의 「2. JSON 숫자와 2^53」 끝 또는 관련 자료 — "숫자의 문법과 파서마다의 차이 · 중복 키는 `languages/config-formats/01-json-grammar-numbers-and-duplicates`".
- `cs/language/03-parsing-grammars-ast/2-summary.md` 의 "JSON의 중복 키도 같은 종류다" 줄 아래 — 같은 주제로 가는 링크(네 파서의 실측과 잡는 법 셋).
- `languages/js/syntax/31-json` · `languages/python/syntax/47-json` · `languages/go/syntax/45-…` 의 「관련 자료」 — "JSON 의 문법 자체와 표준이 정하지 않은 자리는 `languages/config-formats/01-…`".
- `languages/README.md` 의 「축 ② 문법·API」 — 설정 형식 갈래(`config-formats/`)를 더한다(지금은 "대상 언어 11개"로 적혀 있고 이 갈래는 `syntax/` 단이 없다).

### 확인하지 못한 것

- jq 1.7.1 이 `01` · `+1` · `.5` · `1.` 을 받고 `NaN` 을 `null` 로, `Infinity` 를 가장 큰 배정밀도 값으로 읽는 것은 실행 결과다. jq 의 설명서에서 이 동작을 적은 문장을 찾지 못해 글에는 「이 PC의 관찰」로 적었다. 소스는 읽지 않았다.
- Python 의 `json.loads` 가 BOM 이 붙은 **바이트**를 받는 것, node 의 `require` 가 BOM 이 붙은 JSON 파일을 받는 것도 실행 결과다. Python 문서는 "초기 BOM 이 있으면 `ValueError`"라고만 적는다(글 입력에서는 그대로였다).
- node 의 `JSON.stringify(NaN)` 이 `null` 인 것은 돌려 본 결과이고 ECMA-262 의 해당 알고리즘 문장을 인용하지 않았다(`languages/js/syntax/31-json` 을 가리켰다).
- ECMA-262 는 해마다의 판이 아니라 받은 날의 초안을 읽었다. 절 번호(25.5.2.1)는 판에 따라 달라질 수 있다.
- RFC 7159 는 열지 않았다. "앞선 명세는 UTF-8 을 요구하지 않았다"는 RFC 8259 8.1절의 문장과 Python 문서의 문장으로만 적었다.
- `languages/` 는 검사기의 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용과 받은 원문의 글자 대조는 따로 했다. 질문 글의 꼴 검사(`check_question_form.py`)는 이 폴더를 본다.
- 초안 날짜는 작업의 기준일(2026-12-31)로 적었고, 실험을 돌리고 출처를 받은 날의 시계는 2027-01-02 였다. 글의 「실행 환경」에는 시계의 날짜를 적었다.

### 출처 대조

- 쓴 쪽과 따로 원문 열둘을 새로 받아 정리 글의 사실 문장 약 130개(동작 방식 · 문법 · 어디서 틀리나 · 구현 대 보장 · 더 들어가면)와 정답 글의 인용을 대조했다. 영문 인용은 글자가 모두 같았고, 여덟 실험과 `v-more.sh` 를 다시 돌려 글에 실은 출력 블록이 모두 글자까지 같았다.
- 고친 곳: 정리 글 10 · 정답 글 6 · 단계 학습의 힌트 3 · 갈래 목록 1. 큰 것은 넷이다 — Python 의 `int` 가 "자릿수 제한 없음"이라 적은 것(3.11 부터 기본 4300자리 상한), 2^53 위의 정수가 모두 "하나 건너 하나"이고 늘 바뀐다고 읽히던 것(2^54 위로는 간격이 더 벌어지고, 표현되는 정수는 그대로다), jq 가 숫자의 글자를 그대로 내보낸다고 적은 것(`1e2` 는 `1E+2` 가 된다), Python 이 UTF-16 을 받는 까닭을 근거 없이 단정한 것(지우고 RFC 4627 3절의 문장으로 바꿨다). 힌트 셋은 답을 미리 말하고 있었다.
- 남은 약한 곳: jq 1.7.1 이 `01` · `NaN` 을 받는 것과 Python 이 바이트의 BOM 을 받는 것은 여전히 실행 결과뿐이다. 글의 "네 파서"는 적어 둔 판에서만 본 것이다.
