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

## 02-yaml-scalars-and-implicit-typing — YAML 의 스칼라와 암묵적 타입 (2026-12-31)

### 범위

- 스칼라를 적는 다섯 꼴(플레인 · 작은따옴표 · 큰따옴표 · `|` · `>`)과 블록 끝의 줄바꿈, 플레인 스칼라가 담지 못하는 글자, 태그 해소와 스키마(페일세이프 · JSON · 코어), 참거짓과 null, 숫자(8진 · 60진 · 지수 · 버전 번호), 날짜와 키, 타입이 정해진 그릇에 받을 때, 쓰는 쪽의 따옴표.
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 01번과 같이 "명세가 정한 것 / 파서가 고른 것"이고, 파서는 PyYAML · js-yaml · go-yaml v3 · `sigs.k8s.io/yaml` 넷으로 잡았다(YAML 1.1 쪽 · 1.2 쪽 · 그 사이 · JSON 으로 바꾸는 길).
- 들여쓰기로 짜는 매핑과 시퀀스의 구조, 앵커 · 병합 키 · 여러 문서는 뺐다(뒤의 것은 03번의 범위다).
- 파일: `1-question.md`(9문항) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`README.md`)에 02번 줄을 더했다.

### 꼴에서 정한 것

- 절 골격 · 세 층의 이름 · 질문 글의 꼴은 01번을 그대로 따랐다.
- 정리 글의 출력은 실험 스크립트의 실행 결과를 그대로 끼워 넣었다. 분량(450줄 아래)에 맞추려고 스크립트의 줄 수를 줄여 다시 돌렸고, 본문에서 스크립트 이름만 적은 확인은 `v-more.sh` 에 모았다.
- 질문 1 · 2 · 4 는 정리 글의 표와 글자가 조금 다른 입력을 쓴다. 그 입력을 그대로 돌린 출력(`q-checks.sh`)을 정답 글에 실었다. 질문 9 의 파일은 `e9-config.sh` 로 돌렸다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `issue/` 에서 노르웨이 · Norway · 암묵적 타입 · implicit typing · Core Schema · `safe_load` · YAML 1.1 을 찾았다. 판정은 (나)에 가깝다 — YAML 의 문법을 다룬 글은 없고, 닿는 글이 둘 있어 가리켰다.
- `cs/security/23-deserialization-and-parser-attacks` 가 태그로 임의의 객체를 만드는 로더의 위험(SnakeYAML · `pickle` · Jackson — PyYAML 의 `yaml.load` 는 없다)을 다룬다. 여기서는 다시 쓰지 않고 「더 들어가면」에서 한 줄로 가리켰다.
- `01-json-grammar-numbers-and-duplicates` 가 숫자의 정밀도 · 중복 키 · "파서가 읽었으니 맞다"를 다룬다. 20자리 정수와 `.inf` 는 한 줄로 두고 가리켰다.
- `cs/language/03-parsing-grammars-ast`(두 파서의 불일치) · `cs/reliability/56-configuration-change-safety`(설정 변경의 검사)는 「관련 자료」에서 가리켰다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- YAML 1.2.2 — 1.2절(YAML History) · 3.3.2 Resolved Tags · 5.3 · 5.7 Escaped Characters · 6.1 · 6.5 Line Folding · 6.8.1 · 6.8.2.1 · 7.3.1 ~ 7.3.3 · 8.1.1.2 · 8.1.2 · 8.1.3 · 10장(세 스키마와 정규식의 표). <https://yaml.org/spec/1.2.2/>
- YAML 1.1 의 유형 문서(Language-Independent Types, 2005-01-18 · int 만 2005-02-11) — 목록과 bool · int · float · null · timestamp 의 정규식. <https://yaml.org/type/>
- YAML 1.1 명세 — 받아 두었고 인용하지는 않았다. <https://yaml.org/spec/1.1/>
- PyYAML 의 첫 쪽("a complete YAML 1.1 parser")과 문서(태그와 파이썬 타입의 표 · `yaml.load` 의 경고). <https://pyyaml.org/wiki/PyYAML> · <https://pyyaml.org/wiki/PyYAMLDocumentation>
- PyYAML 6.0.1 의 `lib/yaml/resolver.py`(참거짓 · 실수 · 정수 · null · 날짜의 정규식) · `constructor.py`. 공식 저장소의 태그에서 받았다.
- js-yaml 4.1.0 의 README(스키마 네 가지 · "does not support schema-specific tag resolution restrictions" · `noCompatMode`).
- go-yaml v3.0.1 의 README(Compatibility)와 `resolve.go`. go-yaml v2.4.2 의 `resolve.go`(참거짓의 표).
- `sigs.k8s.io/yaml` 의 README 와 v1.6.0 의 `yaml.go`(문자열 칸으로 바꿔 넣는 주석).
- 쿠버네티스 문서 Configuration Best Practices 의 "Write configs in YAML not JSON". <https://kubernetes.io/docs/concepts/configuration/overview/>
- Compose 명세 `spec.md` 의 ports(60진 실수와 따옴표). 공식 저장소에서 받았다.
- yamllint 문서의 `truthy` · `octal-values`. <https://yamllint.readthedocs.io/en/stable/rules.html>

### 돌린 실험과 돌리지 못한 것

- 환경: Python 3.12.3 · Node v18.19.1 · Go 1.27.1 · PyYAML 6.0.1(순수 파이썬 `SafeLoader`) · js-yaml 4.1.0 · `gopkg.in/yaml.v3` v3.0.1 · `sigs.k8s.io/yaml` v1.6.0(`go.yaml.in/yaml/v2` v2.4.2) · Ubuntu 24.04.5 LTS. `env -i` 에 `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ=UTC`.
- 돌린 것: 다섯 꼴과 청핑(`e1`) · 플레인의 한계(`e2`) · 스키마와 지시문과 태그(`e3`) · 참거짓과 null(`e4`) · 숫자(`e5`) · 날짜와 키(`e6`) · 구조체에 받는 세 길(`e7`) · 세 생성기가 쓴 글의 왕복(`e8`) · 손으로 쓴 설정 파일(`e9` — 질문 9) · 질문 1 · 2 · 4 의 입력(`q-checks`) · 작은 확인 스무 가지(`v-more`).
- 출력은 고친 글자가 없다.
- 돌리지 않은 것: 루비의 Psych, 자바의 SnakeYAML, PyYAML 의 C 로더, ruamel.yaml, js-yaml 3, npm 의 `yaml`, go-yaml v4, `kubectl` · `docker compose` · yamllint(문서의 문장만 인용했다). Docker 는 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/security/23-deserialization-and-parser-attacks/2-summary.md` 의 SnakeYAML 줄이 든 표 아래 또는 관련 자료 — "안전한 로더 안에서도 따옴표 없는 글자의 타입이 파서마다 달라지는 자리는 `languages/config-formats/02-yaml-scalars-and-implicit-typing`".
- `cs/reliability/56-configuration-change-safety/2-summary.md` 의 관련 자료 — 설정 파일의 검사에 "문자열은 따옴표로 · 참거짓은 `true` / `false` 만"을 두는 근거로 같은 주제.
- `cs/reliability/54-container-orchestration-and-reconciliation/2-summary.md` 의 관련 자료 — 매니페스트의 YAML 에서 값이 바뀌는 자리로 같은 주제.
- `languages/config-formats/01-json-grammar-numbers-and-duplicates/2-summary.md` 의 들머리("뒤로는 YAML 로 넘어간다")에 02번으로 가는 링크.

### 확인하지 못한 것

- 아래는 실행 결과뿐이고 문서에서 근거를 찾지 못해 글에 「이 PC의 관찰」로 적었다 — go-yaml v3 와 `sigs.k8s.io/yaml` 이 `%YAML 1.2` 지시문이 붙은 문서를 거절하는 것(소스에 `found incompatible YAML document` 문자열이 있는 것까지만 봤다), js-yaml 이 `{{ name }}` 을 키가 `"[object Object]"` 인 객체로 받는 것, `yaml.v3` 가 `0888` · `08` 을 `float64` 로 읽는 것, js-yaml 과 `yaml.v3` 가 `1_000` 을 1000 으로 읽는 것, `2001-13-45` 를 세 파서가 다르게 다루는 것, `yaml.v3` 가 `string` 칸에 `1.10` 을 글자 그대로 넣는 것.
- `sigs.k8s.io/yaml` 의 결과는 그 라이브러리를 직접 부른 것이다. `kubectl` 이나 API 서버가 매니페스트를 읽는 전체 경로는 돌리지 않았고, 글에도 그렇게 적었다.
- `yaml.go` 의 주석 인용("If yamlObj is a number or a boolean, check if jsonTarget is a string - if so, coerce")은 원문에서 두 줄에 걸쳐 있고 줄머리의 `//` 를 빼고 이었다.
- 쿠버네티스 문서와 Compose 명세는 판이 없는 살아 있는 문서라 받은 날의 글이다.
- PyYAML 은 순수 파이썬 로더만 돌렸다. libyaml 을 쓰는 `CSafeLoader` 가 같은 값을 내는지는 보지 않았다.
- `languages/` 는 검사기의 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용과 받은 원문의 글자 대조(서른 남짓)는 따로 했다. 질문 글의 꼴 검사(`check_question_form.py`)는 이 폴더를 본다.
- 초안 날짜는 작업의 기준일(2026-12-31)로 적었고, 실험을 돌리고 출처를 받은 날의 시계는 2027-01-02 였다.

### 출처 대조

- 쓴 쪽과 따로 원문 스물하나를 새로 받아(명세 1.2.2 · 유형 문서 다섯과 목록 · 네 구현의 문서와 소스 · 쿠버네티스 · Compose · yamllint) 정리 글의 사실 문장 약 120개와 정답 글의 인용을 대조했다. 영문 인용은 글자가 모두 같았다. 파서 넷을 새로 받아 아홉 실험과 `q-checks.sh` · `v-more.sh` · `versions.sh` 를 다시 돌렸고, 글에 실은 출력 블록이 모두 글자까지 같았다.
- 고친 곳: 정리 글 14 · 정답 글 5 · 단계 학습의 힌트 2 · 이 절 3. 큰 것은 넷이다 — 페일세이프 스키마가 "스칼라를 다 문자열로" 둔다고 적은 것(명세는 `?` 를 풀지 않은 채 둔다 — 문자열로 내주는 것은 구현이다), 플레인과 따옴표 꼴을 "한 줄에 적는 꼴"이라 한 것(여러 줄에 걸칠 수 있고 줄바꿈이 접힌다), `1.2.3` 이 어느 규칙으로도 숫자의 꼴이 아니라고 읽히던 것(1.1 유형 문서의 정규식에는 맞는다), `cs/security/23` 이 `yaml.load` 를 다룬다고 가리킨 것(그 글에는 SnakeYAML 만 있다). "따옴표를 붙이면 어디서나 문자열"에는 태그를 따로 적은 경우와 `yaml.v3` 의 `bool` 칸이라는 예외를 적었다. 힌트 둘은 답을 미리 말하고 있었다.
- 남은 약한 곳: 「이 PC의 관찰」로 적은 동작(지시문의 거절 · `{{ name }}` · `0888` · `1_000` · `2001-13-45`)은 여전히 실행 결과뿐이다. 네 파서의 결과는 적어 둔 판과 기본 옵션의 것이다.

## 03-yaml-anchors-merge-and-multi-document — YAML 의 앵커 · 병합 · 여러 문서 (2026-12-31)

### 범위

- 앵커와 별칭(같은 노드 · 이름은 값에 남지 않는다 · 같은 객체인가), 별칭의 규칙(앞에서 정의 · 같은 이름 · 통째로만 · 내용을 더하지 못함 · 이름의 글자), 병합 키 `<<`(어디에 정해졌나 · 이미 있는 키 · 목록의 차례 · 스키마), 병합의 가장자리(얕은 병합 · `<<` 를 적은 자리 · `<<` 둘), 한 스트림의 여러 문서(`---` · `...` · 빈 문서 · 블록 안의 `---`), 하나만 읽는 함수와 끝까지 읽는 함수, 별칭을 겹쳐 값이 부푸는 꼴, 쓰는 쪽(생성기가 만드는 앵커 · 다시 쓰면 사라지는 병합 키).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축과 파서 넷(PyYAML · js-yaml · go-yaml v3 · `sigs.k8s.io/yaml`)은 02번과 같다.
- 들여쓰기로 짜는 매핑과 시퀀스의 구조, 태그(`!!` · `%TAG`)와 지시문의 자세한 문법, 플로 꼴의 문법은 뺐다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(448줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`README.md`)에 03번 줄을 더했다.

### 꼴에서 정한 것

- 절 골격 · 세 층의 이름 · 질문 글의 꼴은 01 · 02번을 그대로 따랐다.
- 출력의 줄은 파서가 받은 값을 JSON 꼴로(키는 글자 차례로) 찍은 것이다. 02번은 값마다 타입을 앞에 붙였지만 이 주제는 구조가 요점이라 붙이지 않았다. 네 줄이 글자까지 같으면 스크립트가 `all four` 한 줄로 줄여 찍는다(분량을 450줄 아래로 맞추려는 것이다). 도우미 `lib.sh` 의 전문은 싣지 않고 이 규칙을 글로 적었다.
- 정리 글과 정답 글의 출력 블록은 틀에 실행 결과 파일을 끼워 넣어 만들었다(손으로 옮긴 글자가 없다).
- 질문 2 · 3 · 4 · 5 · 6 · 8 은 정리 글의 표와 글자가 다른 입력을 쓴다. 그 입력을 그대로 돌린 출력(`q-checks.sh`)을 정답 글에 실었다. 질문 9 의 파일은 `e9-config.sh` 로 돌렸다. 질문 5 · 6 · 8 은 입력이 둘 ~ 셋이라 질문의 몸 안에 코드 블록을 따로 두고 (가) · (나) · (다)로 불렀다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `issue/` 에서 앵커 · 별칭 · 병합 키 · merge key · billion laughs · `safe_load_all` · `loadAll` · 여러 문서를 찾았다. 판정은 (나)에 가깝다 — YAML 의 앵커 · 병합 · 여러 문서를 다룬 글은 없고, 닿는 글이 셋 있어 가리켰다.
- `cs/security/23-deserialization-and-parser-attacks` 가 XML 의 엔티티 폭탄(billion laughs)을 다룬다. 같은 꼴이라는 것만 적고 가리켰다. YAML 별칭의 실측은 여기에만 있다.
- `01-json-grammar-numbers-and-duplicates` 가 중복 키를 다룬다. 표시 줄 없이 이어 붙인 파일이 중복 키가 되는 자리에서 가리켰다.
- `02-yaml-scalars-and-implicit-typing` 이 플레인 스칼라의 첫 글자(`*`)와 따옴표로 적은 키를 다룬다. 다시 설명하지 않고 가리켰다.
- `issue/cross-cutting/security/verify-what-you-use` 의 정답 글에 "앵커 · 별칭 · 병합 키 · 중복 키 거절"이 한 줄 있다(Go 의 노드를 직접 도는 검사 코드의 주석). 설명은 없어 겹치지 않는다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- YAML 1.2.2 — 3.2.2.2 Anchors and Aliases · 3.3.1 · 6.9.2 Node Anchors · 7.1 Alias Nodes · 9.1(9.1.1 ~ 9.1.5) · 9.2 Streams. 본문에 merge 라는 낱말이 없는 것도 확인했다. <https://yaml.org/spec/1.2.2/>
- YAML 1.1 의 Merge Key 유형 문서(Working Draft 2005-01-18)와 유형 목록("The use of these tags is not mandatory."). <https://yaml.org/type/merge.html> · <https://yaml.org/type/>
- YAML 1.1 명세 — 받아 두었고 인용하지는 않았다. <https://yaml.org/spec/1.1/>
- PyYAML 문서(`load_all` · Aliases · recursive objects)와 6.0.1 의 `composer.py`(같은 이름의 앵커를 거절) · `constructor.py`(`flatten_mapping`) · `resolver.py`(`<<` 의 정규식) · `representer.py`(`alias_key` · `ignore_aliases`). 공식 저장소의 태그에서 받았다. <https://pyyaml.org/wiki/PyYAMLDocumentation>
- js-yaml 4.1.0 의 README(`load` 의 NOTE · `loadAll` · `noRefs`) · `lib/schema/default.js` · `lib/type/merge.js` · `lib/loader.js`(`mergeMappings`).
- go-yaml v3.0.1 의 `decode.go`(별칭의 비율 · `alias` · 병합을 마지막에 돌리는 자리) · `yaml.go`(`Unmarshal` 의 주석). go-yaml v2.4.2 의 `decode.go`(반복문 안의 병합).
- `sigs.k8s.io/yaml` 의 README 와 v1.6.0 의 `yaml.go`.
- Compose 명세 `10-fragments.md` · `11-extension.md`. 공식 저장소에서 받았다.
- 쿠버네티스 문서 Managing Workloads 의 "separated by ---". <https://kubernetes.io/docs/concepts/workloads/management/>
- GitHub 문서 Reusing workflow configurations 의 "YAML anchors and aliases". <https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations>
- yamllint 문서의 `anchors` · `key-duplicates`. <https://yamllint.readthedocs.io/en/stable/rules.html>

### 돌린 실험과 돌리지 못한 것

- 환경: Python 3.12.3 · Node v18.19.1 · Go 1.27.1 · PyYAML 6.0.1(순수 파이썬 `SafeLoader`) · js-yaml 4.1.0 · `gopkg.in/yaml.v3` v3.0.1 · `sigs.k8s.io/yaml` v1.6.0(`go.yaml.in/yaml/v2` v2.4.2) · Ubuntu 24.04.5 LTS. `env -i` 에 `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ=UTC`.
- 돌린 것: 별칭과 같은 객체인가(`e1`) · 별칭의 규칙(`e2`) · 병합 키와 스키마(`e3`) · 병합의 가장자리(`e4`) · 문서의 표시 줄(`e5`) · 하나만 읽는 함수(`e6`) · 겹친 별칭(`e7` — 세 · 네 · 여섯 층, 가장 큰 값이 약 4.7MB) · 생성기(`e8`) · 손으로 쓴 설정 파일(`e9` — 질문 9) · 질문의 입력(`q-checks`) · 작은 확인 열네 가지(`v-more` — 자기를 가리키는 값 · 잇달아 병합 · 빈 값으로 덮기 · 깨진 셋째 문서 · 다섯 층 · 단계 학습의 바꾼 질문에 적은 답 등).
- 출력은 고친 글자가 없다.
- 돌리지 않은 것: 루비의 Psych, 자바의 SnakeYAML, PyYAML 의 C 로더, ruamel.yaml, npm 의 `yaml`, go-yaml v4, `kubectl` · `docker compose` · GitHub Actions · yamllint(문서의 문장만 인용했다). Docker 는 쓰지 않았다. 겹친 별칭은 여섯 층까지만 돌렸다("층을 셋 더 쌓으면 기가바이트"는 열 배씩의 셈이다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/config-formats/02-yaml-scalars-and-implicit-typing/2-summary.md` 의 들머리("뒤로는 같은 갈래의 03번")와 (2)절의 "`*` 는 별칭의 표시(이 갈래 03번)" — 03번으로 가는 링크.
- `cs/security/23-deserialization-and-parser-attacks/2-summary.md` 의 엔티티 폭탄 줄 아래 — "YAML 의 별칭으로도 같은 꼴이 된다. 파서마다의 실측은 `languages/config-formats/03-yaml-anchors-merge-and-multi-document`".
- `cs/reliability/54-container-orchestration-and-reconciliation/2-summary.md` 의 관련 자료 — 매니페스트를 `---` 로 나눈 파일을 읽는 함수와 빈 문서로 같은 주제.
- `cs/reliability/56-configuration-change-safety/2-summary.md` 의 관련 자료 — 공통 덩이를 병합 키로 쓸 때 오류 없이 값이 달라지는 자리로 같은 주제.

### 확인하지 못한 것

- 아래는 실행 결과뿐이고 문서에서 근거를 찾지 못해 글에 「이 PC의 관찰」로 적었다 — `yaml.v3` 의 `Marshal` 이 같은 맵을 두 번 풀어 쓰는 것, PyYAML 과 `yaml.v3` 가 `...` 뒤의 `---` 없는 문서를 거절하는 것.
- `yaml.v3` 가 별칭마다 값을 새로 만든다는 것은 실행 결과와 `decode.go` 의 `alias` 함수(가리킨 노드를 다시 `unmarshal`)로 적었다. 구조체의 포인터 칸에서도 두 포인터가 달랐다(출처 대조 때 확인).
- `sigs.k8s.io/yaml` 이 `<<` 를 만난 자리에서 합친다는 것은 그 라이브러리가 부르는 go-yaml v2.4.2 의 `decode.go` 로 적었다. `kubectl` 이나 API 서버가 매니페스트를 읽는 전체 경로는 돌리지 않았다.
- Compose 명세의 두 인용("YAML merge only applies to mappings …" · "Anchor resolution takes place before variables interpolation …")은 원문에서 링크가 걸린 낱말(`[YAML merge](…)` · `[variables interpolation](…)`)의 링크 표기를 빼고 적었다. js-yaml 의 README 인용은 원문의 굵은 글씨 표시를 그대로 두었다.
- GitHub 문서의 그 쪽에 병합 키가 나오지 않는다는 것은 받은 글에서 merge 를 찾아 없음을 본 것이다. GitHub Actions 가 병합 키를 받는지는 확인하지 않았고 글에도 적지 않았다.
- 쿠버네티스 · GitHub · Compose 의 글은 판이 없는 살아 있는 문서라 받은 날의 글이다.
- PyYAML 의 `safe_load_all` 이 문서를 하나씩 건넨다는 것은 실행 결과(깨진 셋째 문서 앞의 둘이 건네졌다)로 적었다. 문서에서 "게으르게 읽는다"는 문장은 찾지 않았다.
- `languages/` 는 검사기의 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용 서른 개와 받은 원문의 글자 대조는 따로 했다. 질문 글의 꼴 검사(`check_question_form.py`)는 이 폴더를 본다.
- 초안 날짜는 작업의 기준일(2026-12-31)로 적었고, 실험을 돌리고 출처를 받은 날의 시계는 2027-01-02 였다. 글의 「실행 환경」에는 시계의 날짜를 적었다.

### 출처 대조

- 쓴 쪽과 따로 원문 스물다섯을 새로 받아(명세 1.2.2 · 병합 키의 유형 문서와 목록 · 네 구현의 문서와 소스 · Compose · 쿠버네티스 · GitHub · yamllint) 정리 글의 사실 문장 약 110개와 정답 글의 인용을 대조했다. 영문 인용은 글자가 모두 같았다. 파서를 새로 받아 아홉 실험과 `q-checks.sh` · `v-more.sh` · `versions.sh` 를 다시 돌렸고, 글에 실은 출력 블록이 모두 글자까지 같았다.
- 고친 곳: 정리 글 14 · 정답 글 7 · 질문 3 · 단계 학습 2 · 이 절 2. 큰 것은 넷이다 — 겹친 별칭이 "깊은 복사"에서 부푼다고 적은 것(`copy.deepcopy` 와 `structuredClone` 은 같은 객체를 기억해 여섯 층에서도 부풀지 않았다), 첫 칸의 `---` 가 "어디서든 문서를 끊는다"고 적은 것(뒤에 빈칸이나 줄 끝이 와야 표시 줄이고, 따옴표나 `[` 안에서는 오류다), 별칭이 늘 이미 타입이 정해진 값을 받는다고 읽히던 것(`yaml.v3` 는 받는 칸에 맞춰 다시 푼다 — `string` 칸에서 `"010"`), 앵커와 별칭이 "파서를 가리지 않는다"고 적은 것(같은 이름 · 이름의 글자에서 갈린다). 관찰로만 적혀 있던 `Decoder` 의 앵커와 이름의 글자는 소스(`decode.go` · `scanner.py` · `yamlprivateh.go`)에서 근거를 찾아 구현의 층으로 옮겼다. 질문 셋과 힌트 하나는 답을 미리 말하고 있어 말을 바꿨다.
- 남은 약한 곳: `...` 뒤의 `---` 없는 문서를 PyYAML 과 `yaml.v3` 가 거절하는 것과 `yaml.v3` 의 `Marshal` 이 같은 맵을 풀어 쓰는 것은 여전히 실행 결과뿐이다. 네 파서의 결과는 적어 둔 판과 기본 옵션의 것이다.

## 04-toml-tables-and-datetimes — TOML 의 표와 날짜 시각 (2026-12-31)

### 범위

- 표 머리(다음 머리까지의 키 · 뿌리 표 · 들여쓰기 · 윗 표의 생략), 한 번만 정의하는 규칙(같은 키 · 같은 표 · 나중에 정의해도 되는 윗 표), 점 찍은 키(만드는 표 · 숫자 키 · 머리로 다시 열 수 없음 · 아랫 표는 됨), 인라인 표(닫힌 표 · 1.0.0 과 1.1.0 의 차이), 표의 배열(요소 더하기 · 가장 최근 요소 · 차례와 종류의 오류), 날짜 시각의 네 타입(글자 꼴 · 따옴표 · 초 없는 꼴 · 자릿수), 오프셋 없는 값이 순간이 되는 자리(컴퓨터의 시간대 · 없는 날짜 · 윤초), 쓰는 쪽(주석과 꼴 · 다시 쓸 때 옮겨지는 시각).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 01 ~ 03번과 같고 파서는 넷이다 — 파이썬의 `tomllib` · `smol-toml` · `BurntSushi/toml` · `pelletier/go-toml/v2`.
- 문자열의 네 꼴과 이스케이프, 정수 · 실수의 꼴(밑줄 · 진법 · `inf` · `nan` · 64비트 범위), 배열의 문법, 주석의 글자 규칙은 뺐다(표와 날짜 시각이 주제다).
- 파일: `1-question.md`(9문항) · `2-summary.md`(448줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`README.md`)에 04번 줄을 더했다.

### 꼴에서 정한 것

- 절 골격 · 세 층의 이름 · 질문 글의 꼴은 01 ~ 03번을 그대로 따랐다.
- 출력의 줄은 파서가 받은 값을 JSON 꼴로(키는 글자 차례로) 찍은 것이다. 날짜 시각은 그 파서가 돌려준 타입의 이름과 글자 꼴을 `<…>` 안에 찍었다(타입이 요점이라서다). 네 줄이 글자까지 같으면 `all four` 한 줄로 줄여 찍는다.
- 정리 글과 정답 글의 출력 블록은 틀에 실행 결과 파일을 끼워 넣어 만들었다(손으로 옮긴 글자가 없다). `e8` 의 다시 쓴 글에서는 분량 때문에 빈 줄만 뺐다(스크립트가 뺀다).
- 질문의 입력은 정리 글의 것과 글자가 다르다. 그 입력을 그대로 돌린 출력(`q-checks.sh`)을 정답 글에 실었다. 질문 3 · 4 · 5 · 7 은 입력이 둘 ~ 셋이라 질문의 몸 안에 코드 블록을 따로 두었다.
- 낱말: table 은 「표」, header 는 「표 머리」, dotted key 는 「점 찍은 키」, inline table 은 「인라인 표」, array of tables 는 「표의 배열」, root table 은 「뿌리 표」, super-table 은 「윗 표」로 적었다. local date-time 은 "그 곳의 시각"으로 읽히지 않게 「오프셋 없는 날짜 시각」으로 적고 처음에 영어를 붙였다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `issue/` 에서 TOML · `tomllib` · 인라인 표 · 표의 배열 · dotted key · offset date-time 을 찾았다. 판정은 (나)에 가깝다 — TOML 의 문법을 다룬 글은 없다. `Cargo.toml` 을 쓰는 글은 많고(Rust 갈래 · playground) 모두 표에 무엇을 적는가를 다룬다.
- `languages/rust/syntax/46-crates-cargo-toml-features-and-workspaces` 를 관련 자료에서 가리켰다(무엇을 적는가는 거기, 글자의 문법은 여기).
- `01-json-grammar-numbers-and-duplicates` 의 중복 키, `02-yaml-scalars-and-implicit-typing` 의 따옴표 없는 날짜, `03-yaml-anchors-merge-and-multi-document` 의 "다시 쓰면 구조가 사라진다"를 다시 설명하지 않고 견주는 자리에서 가리켰다.
- `history/python/03-현대-Python` 에 `tomllib` 이 표준에 들어왔다는 한 줄이 있다. 설명은 없어 겹치지 않는다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- TOML 1.0.0 과 1.1.0 의 명세(`toml.md` — 공식 저장소의 태그 `1.0.0` · `1.1.0`) — Keys · Offset Date-Time · Local Date-Time · Local Date · Local Time · Table · Inline Table · Array of Tables. 두 판의 날짜 시각 절과 인라인 표 절을 나란히 견주었다. <https://toml.io/en/v1.0.0> · <https://toml.io/en/v1.1.0>
- 두 판의 ABNF(`toml.abnf`) — `time-second` 의 주석, `partial-time` 의 초, `inline-table` 의 줄바꿈.
- 변경 기록(`CHANGELOG.md`) — 1.1.0(2025-12-18)의 줄들과 아직 나오지 않은 판의 줄. 공식 저장소의 릴리스 목록에서 1.0.0(2021-01-12)과 1.1.0(2025-12-24 게시)을 보았다.
- RFC 3339 — 4.3절(`-00:00`) · 5.6절(날짜 시각의 꼴 · `T` 대신 빈칸 · 소문자). <https://www.rfc-editor.org/rfc/rfc3339> 4.3절은 RFC 9557(2024) 2절이 고쳤다. <https://www.rfc-editor.org/rfc/rfc9557>
- 파이썬 3.12.3 의 `tomllib` 문서(`Doc/library/tomllib.rst` — 쓰지 않는다 · 변환 표 · TOML Kit)와 소스 `Lib/tomllib/_re.py`(시각의 정규식 · 자릿수) · `_parser.py`(오류 문구). 개발 갈래의 같은 문서(3.11 에 1.0.0 지원으로 추가 · 3.15 에서 1.1.0 지원)와 PEP 680.
- `BurntSushi/toml` v1.6.0 의 README(1.1.0 호환) · `decode.go`(주석 "Local datetimes are parsed in the local timezone.") · `internal/tz.go` · `parse.go`(`dtTypes` · `addImplicitContext` · `setValue`) · `encode.go`(`time.Time` 을 쓰는 자리). Go 의 모듈 캐시에 받은 그 판의 파일이다.
- `pelletier/go-toml/v2` v2.4.3 의 README(1.1.0 지원 · Local date and time support) · `unmarshaler.go`(`Unmarshal` 의 주석) · `localtime.go`(`AsTime`).
- `smol-toml` 1.9.1 의 README(1.1.0 · 없는 날짜를 받는다는 NOTE · `TomlDate` · Temporal)와 `src/date.ts`(오프셋 없는 값에 `Z` 를 붙이는 자리).

### 돌린 실험과 돌리지 못한 것

- 환경: Python 3.12.3(`tomllib`) · Node v18.19.1 · Go 1.27.1 · `smol-toml` 1.9.1 · `BurntSushi/toml` v1.6.0 · `pelletier/go-toml/v2` v2.4.3 · Ubuntu 24.04.5 LTS. `env -i` 에 `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ`(적은 자리만 `Asia/Seoul` · `America/New_York`, 나머지 `UTC`).
- 돌린 것: 표 머리(`e1`) · 한 번만 정의(`e2`) · 점 찍은 키(`e3`) · 인라인 표(`e4`) · 표의 배열(`e5`) · 날짜 시각의 네 타입(`e6`) · 오프셋 없는 값과 없는 날짜(`e7` — 시간대 둘) · 다시 쓰기(`e8`) · 질문의 입력(`q-checks`) · 작은 확인 마흔여덟 가지(`v-more` — 정리 글이 출력 없이 적은 사실과 단계 학습의 바꾼 질문에 적은 답).
- 출력은 고친 글자가 없다.
- 돌리지 않은 것: Rust 의 `toml` 크레이트(Cargo), 파이썬의 `tomli` · `tomlkit` · 3.15 의 `tomllib`, npm 의 `@iarna/toml`, 자바 · 루비의 파서, `smol-toml` 의 Temporal 모드(Node 18 에 `Temporal` 이 없다). Docker 는 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/config-formats/03-yaml-anchors-merge-and-multi-document/2-summary.md` 의 들머리("뒤로는 같은 갈래의 04번(TOML 의 표와 날짜 시각)으로 넘어간다") — 04번으로 가는 링크.
- `languages/rust/syntax/46-crates-cargo-toml-features-and-workspaces/2-summary.md` 의 관련 자료 — "`Cargo.toml` 의 글자 문법(표 머리 · 점 찍은 키 · 인라인 표 · 표의 배열)은 `languages/config-formats/04-toml-tables-and-datetimes`".
- `languages/rust/syntax/01-cargo-crates-and-modules/2-summary.md` 의 관련 자료 — 같은 줄.
- `languages/config-formats/02-yaml-scalars-and-implicit-typing/2-summary.md` 의 날짜를 짐작하는 절 — "날짜 시각을 문법의 타입으로 둔 형식과의 견줌은 04번".
- `cs/reliability/56-configuration-change-safety/2-summary.md` 의 관련 자료 — 같은 설정 파일이 파서와 컴퓨터의 시간대에 따라 다른 값이 되는 자리로 같은 주제.

### 확인하지 못한 것

- `BurntSushi/toml` 이 점 찍은 키 뒤의 머리와 인라인 표 바깥의 키를 받고 `a.b = 1` 뒤의 `a = 2` 를 말없이 버리는 것은 `parse.go` 의 경로와 실행 결과로 적었다. 그 저장소가 이것을 알려진 결함으로 두는지는 이슈에서 확인하지 않았다.
- `BurntSushi/toml` 이 오프셋 없는 날짜 시각을 다시 쓸 때 UTC 로 바꿔 찍는 것은 `encode.go` 의 그 줄과 실행 결과(서울 시간대에서 9시간 앞당겨짐)로 적었다. 이것이 의도한 동작인지 결함인지는 그 저장소의 이슈에서 확인하지 않았고 글에도 어느 쪽이라고 적지 않았다. v1.6.0 의 것이다.
- 네 파서가 윤초(`23:59:60`)를 거절하는 것은 실행 결과다. `tomllib` 은 정규식이 초를 59 까지만 받는 것을 `_re.py` 에서 보았고, 나머지 셋의 근거는 소스에서 찾지 않았다.
- `tomllib` 3.12 가 TOML 1.0.0 을 읽는다는 것은 개발 갈래 문서의 문장("The module was added with support for TOML 1.0.0." · 3.15 에서 1.1.0)과 PEP 680, 그리고 1.1.0 의 꼴 셋을 거절한 실행 결과로 적었다. 3.12 의 문서 자체에는 판 번호가 없다. 파이썬 3.15 는 돌리지 않았다.
- 인용 가운데 줄이 나뉜 것은 이어 붙여 적었다(명세의 문단 · Go 소스의 `//` 주석 · README 의 `>` 인용). `smol-toml` 의 README 인용은 안쪽의 큰따옴표를 그대로 두었다. 1.1.0 의 "seconds may be omitted, in which case `:00` will be assumed" 는 문장의 앞부분("One exception to RFC 3339 is permitted:")을 빼고 적었다.
- `languages/` 는 검사기의 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 바깥 링크 열여덟 개의 응답(200) · 영문 인용 예순 개와 받은 원문의 글자 대조는 따로 했다. 질문 글의 꼴 검사(`check_question_form.py`)는 이 폴더를 본다.
- 초안 날짜는 작업의 기준일(2026-12-31)로 적었고, 실험을 돌리고 출처를 받은 날의 시계는 2027-01-02 였다. 글의 「실행 환경」에는 시계의 날짜를 적었다. "뉴욕 시간대에서 1월에 돌리니 7월의 시각에도 `-05:00`" 은 이 날짜에 돌린 결과다.

### 출처 대조

- 쓴 쪽과 따로 원문 스물넷을 새로 받아(명세 두 판과 ABNF · 변경 기록 · RFC 3339 · 9557 · 네 구현의 문서와 소스 · PEP 680) 정리 글의 사실 문장 약 120개와 정답 글의 인용을 대조했다. 영문 인용은 글자가 모두 같았다. 파서를 새로 받아 여덟 실험과 `q-checks.sh` · `v-more.sh` · `versions.sh` 를 다시 돌렸고, 글에 실은 출력 블록이 모두 글자까지 같았다. 중복과 인라인 표의 반례를 찾는 글 스물두 가지를 더 돌렸다.
- 고친 곳: 정리 글 19 · 정답 글 4 · 단계 학습의 힌트 1 · 갈래 목록 1 · 이 절 5. 큰 것은 넷이다 — "중복은 네 파서가 모두 거절한다"고 적은 것(`a.b = 1` 뒤의 `a = 2` 를 `BurntSushi/toml` 은 오류 없이 버린다), RFC 3339 의 `-00:00` 이 `Z` 와 다른 뜻이라고 지금의 일로 적은 것(RFC 9557 이 고쳐 `Z` 가 같은 뜻이 됐다), `T` 자리의 빈칸이 "1.0.0 부터"라고 적은 것(0.5.0 에서 들어왔다), 1.1.0 에만 있는 글자의 인용 둘에 판을 밝히지 않은 것. 관찰로만 적혀 있던 점 찍은 키 하나와 둘의 차이, 인라인 표 바깥의 키, `TomlDate` 가 UTC 처럼 세는 것은 소스(`parse.go` · `date.ts`)에서 근거를 찾아 구현의 층으로 옮겼다. 순간과 현지 시각을 다룬 `cs/domain-modeling/13` 을 관련 자료에 더했다.
- 남은 약한 곳: 네 파서가 윤초를 거절하는 것은 `tomllib` 밖에서는 여전히 실행 결과뿐이다. 네 파서의 결과는 적어 둔 판과 기본 옵션의 것이다.

## 05-regex-dialects-pcre-re2-posix — 정규식의 방언 — PCRE · RE2 · POSIX (2026-12-31)

### 범위

- 방언은 읽는 프로그램이 정한다(도구와 방언의 짝), 백슬래시 뒤의 글자가 없는 방언에서 다른 뜻이 되는 자리(`\d` · `[[:digit:]]` · `\<`), 글자 묶음과 낱말 경계의 폭(ASCII · 유니코드 · PCRE2 의 옵션), 교대에서 고르는 규칙(가장 긴 것 · 먼저 적힌 쪽 · 묶음의 값), `^` · `$` · `.` 과 줄바꿈 · 진짜 끝을 적는 글자 · 프로그램이 패턴을 감싸는 것, RE2 와 POSIX 에 없는 꼴(거절인가 다른 뜻인가), 끝나지 않는 패턴이 방언마다 끝나는 법(한도 · 오류 · 선형), 설정 파일의 따옴표가 백슬래시를 먼저 읽는 자리(YAML · JSON · TOML).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 01 ~ 04번과 같고 독자는 다섯이다 — GNU grep 의 BRE · ERE, PCRE2(라이브러리를 직접 부른 것과 `grep -P`), 파이썬의 `re`, Go 의 `regexp`(RE2 문법).
- 범위를 좁혔다(아래 "이미 있어 뺀 것"). 엔진이 패턴을 돌리는 방법과 끝나지 않는 까닭, BRE 와 ERE 의 글자 차이, 파이썬 `re` 의 끝과 폭의 세부, 자바스크립트의 정규식은 이미 있는 글을 가리키고 다시 설명하지 않았다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(446줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`README.md`)에 05번 줄을 더했다.

### 꼴에서 정한 것

- 절 골격 · 세 층의 이름 · 질문 글의 꼴은 01 ~ 04번을 그대로 따랐다. 「표준 보장」은 POSIX 만이다 — PCRE2 · RE2 · 파이썬 `re` 에는 표준이 없어 그 문서의 문장을 「구현(엔진)」 층에 두었다.
- 출력의 줄은 같은 패턴과 대상 글을 여러 독자에게 주고 저마다 찾은 글자를 찍은 것이다(모두 "맞는 곳을 찾기"). 거절은 `ERR`, 경고는 괄호 안에 적었다.
- PCRE2 는 `libpcre2-8` 을 파이썬의 `ctypes` 로 직접 불렀다(`PCRE2_UTF` 만). 같은 라이브러리를 자기 옵션으로 부르는 `grep -P` 와 갈라 보이기 위해서다. RE2 의 C++ 라이브러리는 이 PC 에 없어 그 문법을 따르는 Go 의 `regexp` 로 돌렸고 글에 그렇게 적었다.
- 정리 글과 정답 글의 출력 블록은 틀에 실행 결과 파일을 끼워 넣어 만들었다(손으로 옮긴 글자가 없다).
- 끝나지 않는 패턴의 실험은 시간을 찍지 않고 「5초 안에 끝났나」만 적었다.
- 질문의 입력은 정리 글의 것과 글자가 다르다. 그 입력을 그대로 돌린 출력(`q-checks.py`)을 정답 글에 실었다.
- 낱말: dialect 는 「방언」, alternation 은 「교대」, anchor 는 「닻」, backreference 는 「역참조」, lookaround 는 「둘러보기」, possessive quantifier 는 「소유 수량자」, bracket expression 의 `[[:digit:]]` 은 「POSIX 의 글자 묶음」, leftmost-longest 는 「가장 왼쪽에서 가장 긴 것」, leftmost-first 는 「먼저 적힌 쪽」으로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `issue/` 에서 RE2 · PCRE · ReDoS · 역추적 · 백트래킹 · BRE · ERE · leftmost 를 찾았다. 판정은 (나)다 — 정규식을 다룬 글이 여럿 있고, 방언 사이의 뜻의 차이를 축으로 삼은 글은 없다.
- `cs/language/02-lexing-and-regular-languages` — 되돌아가기와 상태 집합, ReDoS 의 까닭과 실험, 선형 엔진. (7)절은 이것을 다시 설명하지 않고 "방언마다 다르게 끝난다"(한도 · 종료 상태)만 보였다.
- `cs/security/28-dos-and-abuse` — 비싼 입력의 공격. 가리키기만 했다.
- `languages/shell/syntax/09-text-tools-grep-sed-awk-xargs` (2)절 — BRE 와 ERE 의 글자 차이, `\+` 가 구현에 달린 것, `\d` 가 두 문법에 없는 것. (1)절은 격자 하나로 줄이고 가리켰다. 그 글은 `grep -E '\d'` 가 숫자를 고르지 못한다는 데까지이고, 여기는 그것이 글자 `d` 로 읽힌다는 것과 패키지가 경고를 꺼 둔 것을 더했다.
- `languages/python/syntax/46-re` (1) · (5) · (8)절 — `$` 와 `\Z` · `fullmatch`, 문자열 리터럴의 백슬래시, `\d` 의 유니코드. 파이썬 안의 세부는 가리키고 엔진 사이의 견줌만 적었다.
- `languages/js/syntax/30-regexp-advanced` (9)절 — 같은 패턴 열두 개를 V8 · RE2 · 파이썬이 받는가. (6)절은 다섯 패턴으로 줄이고 PCRE2 와 `grep -E`(거절하지 않고 다른 뜻으로 읽는 쪽)를 더했다.
- `languages/java/syntax/37-regex` — 관련 자료에 올렸다. 자바의 엔진은 돌리지 않았다.
- `02-yaml-scalars-and-implicit-typing` — YAML 의 다섯 꼴과 이스케이프. (8)절은 그 위에 "패턴의 백슬래시"만 얹었다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- POSIX.1-2024 XBD 9장 Regular Expressions — 9.1(가장 왼쪽 · 가장 긴 것 · 묶음의 규칙) · 9.3.2(BRE 의 백슬래시) · 9.3.6(역참조) · 9.4.2(ERE 의 백슬래시) · 9.4.6(횟수 · 게으른 수량자 · 잇댄 수량자) · 9.4.7(교대). <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap09.html> · 7장의 7.3.1(`digit` 는 어느 로캘에서나 `0` ~ `9`) <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap07.html>
- PCRE2 10.42 의 `pcre2pattern.3`(Perl 과의 관계 · `\d` `\w` 와 `PCRE2_UCP` · `$` 와 `\Z` `\z` · 교대) · `pcre2api.3`(한도와 기본값) · `pcre2matching.3`(표준 알고리즘) · `pcre2syntax.3` · `pcre2unicode.3`. 공식 저장소의 태그 `pcre2-10.42`.
- RE2 의 `doc/syntax.txt`(문법 글의 원본 — `NOT SUPPORTED` 줄들 · 횟수 1000 · `$`)와 `re2/re2.h`(머리말 · `longest_match` · `posix_syntax`). 공식 저장소의 `main`.
- Go 1.27.1 의 `regexp/regexp.go`(패키지 문서 주석 · `Compile` · `CompilePOSIX` · `Longest`) · `regexp/syntax/doc.go` · `regexp/syntax/parse.go`(오류 문구 · 이름 붙인 묶음). 이 PC 에 깔린 Go 의 소스다.
- Russ Cox 의 글 셋 — "Regular Expression Matching Can Be Simple And Fast" · "…: the Virtual Machine Approach"(POSIX 의 묶음 규칙) · "… in the Wild"(RE2 가 뺀 것). <https://swtch.com/~rsc/regexp/>
- 파이썬 3.12.3 의 `Doc/library/re.rst` — `|` · `$` · `\Z` · `\d` · `\w` · `\b` · 묶음의 `FutureWarning`.
- GNU grep 3.11 의 배포 묶음에서 `doc/grep.texi`(`-G` · `-P` 의 주의 · 특수 백슬래시 · 역참조의 비용) · `NEWS`(3.8 의 경고 · 3.10 의 `\d`) · `src/pcresearch.c`(PCRE2 에 주는 옵션 · 한도 오류) · `src/dfasearch.c`. 웹의 설명서도 받았다. 우분투 패키지의 `NEWS.Debian`(경고를 꺼 둔 것과 켜는 환경 변수)은 이 PC 에 깔린 패키지에 딸린 문서에서 읽었다.
- Prometheus v3.17.0(받은 날의 최신 릴리스)의 `docs/querying/basics.md` · `docs/configuration/configuration.md` · `model/labels/regexp.go`.
- nginx 의 Server names 문서(PCRE · 중괄호가 든 패턴의 따옴표)와 `ngx_http_core_module` 문서(`location`).
- YAML 1.2.2(5.7절) · RFC 8259(7절) · TOML 1.0.0(String 절) — 앞 주제들이 받아 둔 원문을 다시 읽었다.

### 돌린 실험과 돌리지 못한 것

- 환경: GNU grep 3.11 · GNU sed 4.9 · `libpcre2-8` 10.42 · Python 3.12.3(`re` · `json` · `tomllib`) · PyYAML 6.0.1 · Go 1.27.1 · Ubuntu 24.04.5 LTS. `env -i` 에 `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ=UTC`.
- 돌린 것: 다섯 독자의 격자(`e1`) · 백슬래시 뒤의 글자와 패키지의 경고 스위치(`e2`) · 폭과 옵션(`e3`) · 교대와 묶음(`e4`) · 닻과 줄바꿈(`e5`) · 없는 꼴(`e6`) · 끝나지 않는 패턴(`e7`) · 설정 파일의 따옴표(`e8`) · 질문의 입력(`q-checks`) · 작은 확인 스물네 가지(`v-more` — 정리 글이 출력 없이 적은 사실과 단계 학습의 바꾼 질문에 적은 답).
- 출력은 고친 글자가 없다.
- 돌리지 않은 것: Perl, RE2 의 C++ 라이브러리, nginx, Prometheus, Rust 의 `regex`, 자바 · 자바스크립트의 엔진, BSD · BusyBox 의 `grep`, PCRE2 10.43 이후와 묶인 `grep -P`, 파이썬 3.13 이후의 `re`, go-yaml 같은 다른 YAML 파서. Docker 는 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/config-formats/04-toml-tables-and-datetimes/2-summary.md` 의 들머리("뒤로는 같은 갈래의 05번(정규식의 방언)으로 넘어간다") — 05번으로 가는 링크.
- `cs/language/02-lexing-and-regular-languages/2-summary.md` 의 관련 주제 — "같은 패턴 글자가 방언(POSIX · PCRE · RE2 · 파이썬)마다 다른 뜻이 되는 자리는 `languages/config-formats/05-regex-dialects-pcre-re2-posix`".
- `languages/shell/syntax/09-text-tools-grep-sed-awk-xargs/2-summary.md` 의 (2)절 끝이나 관련 자료 — "`grep -E` 가 `\d` 를 글자 `d` 로 읽는 것과 `-P` · 다른 엔진과의 차이는 config-formats/05".
- `languages/python/syntax/46-re/2-summary.md` 의 관련 자료 — "`$` · `\Z` · `\d` 가 PCRE2 · RE2 에서 다른 자리는 config-formats/05".
- `languages/js/syntax/30-regexp-advanced/2-summary.md` 의 (9)절이나 관련 자료 — 같은 줄.
- `languages/config-formats/02-yaml-scalars-and-implicit-typing/2-summary.md` 의 큰따옴표 절 — "큰따옴표 안에 정규식을 적으면 `\d` 는 오류가 되고 `\b` 는 백스페이스가 된다 — config-formats/05 (8)절".
- `cs/security/28-dos-and-abuse/2-summary.md` 의 ReDoS 줄 — "PCRE2 의 한도 오류가 '맞지 않음'이 아닌 것은 config-formats/05 (7)절".

### 확인하지 못한 것

- nginx 와 Prometheus 는 돌리지 않았다. nginx 가 PCRE 에 어떤 옵션을 주는지(폭 · `$`)는 소스에서 확인하지 않았고 글에도 적지 않았다 — 문서의 문장(PCRE 와 호환 · 중괄호는 따옴표로)만 옮겼다. Prometheus 가 패턴을 `^(?s:…)$` 로 감싸는 것은 v3.17.0 의 `model/labels/regexp.go` 한 줄과 문서의 문장으로 적었고, Go 의 `regexp` 에 그 꼴을 직접 주어 본 것이 실험의 전부다(같은 파일에는 글자만으로 된 교대를 정규식 없이 맞추는 지름길도 있다 — 결과가 같은지는 확인하지 않았다).
- RE2 는 Go 의 `regexp` 로 돌렸다. Go 의 문서는 RE2 의 문법을 따른다고 적지만(`\C` 는 뺀다) 두 구현의 결과가 모든 자리에서 같은지는 확인하지 않았다. `longest_match` 옵션은 `re2.h` 의 주석으로만 적었다.
- nginx 가 따옴표 없는 정규식의 `{` 를 블록의 시작으로 읽는다는 설명은 문서에서 근거를 찾지 못해 글에서 뺐다.
- GNU sed 4.9 가 `(a|ab)(c|bcd)(d*)` 의 묶음을 표준의 문장과 다르게 준 것은 실행 결과다(이 PC의 관찰로 적었다). glibc 의 문서나 알려진 결함 목록에서 근거를 찾지 않았다. "표준의 문장대로면 `ab` · `c` · `d`"는 9.1절의 문장을 내가 이 패턴에 대어 읽은 것이다.
- GNU `grep -E` 가 `a++b` 로 `aab` 를 찾은 것, `(?=b)` 에 경고를 내고 못 찾은 것, `a.*?c` 로 가장 긴 것을 찾은 것은 실행 결과다. 소스에서 까닭을 찾지 않았다.
- `grep -P` 가 이 판에서 `\w` 를 ASCII 로 읽는 것은 실행 결과와 `pcresearch.c` 의 주석("with PCRE2 10.42 and earlier")으로 적었다. 더 새 PCRE2 와 묶인 grep 은 돌리지 않았다.
- 파이썬의 `re` 가 (7)절의 글에서 "끝나지 않는다"는 것은 5초 안에 끝나지 않았다는 실측이다. 파이썬 문서에서 한도가 없다는 문장을 찾은 것은 아니다(한도를 두는 인자가 문서에 없다는 것을 보았다).
- 데비안 패키지가 경고를 꺼 둔 것은 패키지의 `NEWS.Debian` 과 실행 결과로 적었다. 그 안내문은 "temporarily"라 적는다 — 뒤의 판에서 되돌렸는지는 확인하지 않았다(이 PC 의 3.11-4build1 에서는 꺼져 있다).
- 인용 가운데 줄이 나뉜 것은 이어 붙여 적었다(표준의 문단 · man 원본의 줄 · Go 소스의 `//` 주석). man 원본의 글꼴 표시(`\fB…\fP`)와 `\e` 는 풀어 적었고, RE2 문법 글의 `«x»` 는 `x` 로 적었다. Prometheus 의 "All regular expressions in Prometheus use RE2 syntax." 는 원문에서 `RE2 syntax` 가 링크다.
- `languages/` 는 검사기의 `check_notes.py --all` 이 보지 않는다(PASS 수가 늘지 않는다). 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 바깥 링크 스물한 개의 응답(200) · 영문 인용 마흔세 개와 받은 원문의 글자 대조는 따로 했다. 질문 글의 꼴 검사(`check_question_form.py`)는 이 폴더를 본다. GNU 의 cgit 이 받은 날 502 를 내어 grep 의 `NEWS` 와 `pcresearch.c` 는 배포 묶음의 주소로 가리켰다.
- 초안 날짜는 작업의 기준일(2026-12-31)로 적었고, 실험을 돌리고 출처를 받은 날의 시계는 2027-01-02 였다. 글의 「실행 환경」에는 시계의 날짜를 적었다.

### 출처 대조

- 쓴 쪽과 따로 원문 스물셋을 새로 받아(POSIX 두 장 · PCRE2 10.42 의 문서 · RE2 의 문법 글과 머리말 · Go 1.27.1 의 소스 · Cox 의 글 둘 · 파이썬 3.12.3 의 `re` 문서 · GNU grep 3.11 의 배포 묶음과 설명서 · Prometheus v3.17.0 · nginx · YAML · RFC 8259 · TOML) 정리 글의 사실 문장 약 120개와 정답 글의 인용을 대조했다. 영문 인용은 글자가 모두 같았다. 여덟 실험과 `q-checks` · `v-more` 를 다시 돌려 글에 실은 출력 블록이 글자까지 같은 것을 보았고, 반례를 찾는 패턴 열다섯 가지를 더 돌렸다.
- 고친 곳: 정리 글 17 · 질문 글 1 · 정답 글 2 · 단계 학습 1 · 이 절 2. 큰 것은 넷이다 — `[[:digit:]]` 이 로캘을 따른다고 적은 것(표준은 어느 로캘에서나 `0` ~ `9` 만 넣는다), `[0-9]` 를 직접 적으면 어느 엔진에서나 같다고 적은 것(POSIX 는 `C` 로캘 밖에서 범위의 뜻을 정하지 않는다), nginx 가 감싸지 않은 `{` 를 블록의 시작으로 읽는다고 적은 것(문서에는 뜨지 못하고 내는 오류 문구만 있다), 모르는 영문자를 거절하는 쪽에서 PCRE2 를 빠뜨린 것.
- 남은 약한 곳: 묶음의 값(GNU sed)과 GNU `grep -E` 가 `a++b` · `(?=b)` 를 읽는 법은 실행 결과뿐이고, nginx 와 Prometheus 는 문서와 소스의 문장만으로 적었다.

## 06-env-files-and-interpolation — .env 파일과 치환 (2026-12-31)

### 범위

- `.env` 에 표준이 없고 문법을 읽는 프로그램이 정한다는 것(독자 여섯), 따옴표를 벗기는 독자와 값에 넣는 독자, 값 안의 `#` · `=` 둘레의 빈칸 · `export`, 큰따옴표 안의 백슬래시와 여러 줄짜리 값, `$` 를 치환하는 독자와 받는 꼴, 셸의 `${…}` 꼴 가운데 다른 독자가 받는 것과 모르는 꼴을 다루는 법(거절 · 글자 그대로 · 다른 이름), 같은 이름이 환경에 이미 있을 때 남는 쪽과 `=` 없는 키, Compose 가 env 파일을 읽는 두 자리(`.env` 와 `env_file`).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 01 ~ 05번과 같고 독자는 여섯이다 — bash 의 `set -a; . 파일`, compose-go(Docker Compose 가 쓰는 라이브러리), docker/cli 의 `pkg/kvfile`(`docker run --env-file`), systemd 의 `EnvironmentFile=`, python-dotenv, dotenv(npm).
- 범위를 좁혔다(아래 "이미 있어 뺀 것"). 셸의 기본값 네 꼴의 뜻, 인용과 확장의 차례, 환경이 자식에게 건네지는 법, 설정을 환경 변수로 넣는 까닭과 비밀값을 이미지에 넣지 않는 법, `load_dotenv` 를 쓰는 법은 이미 있는 글을 가리키고 다시 설명하지 않았다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(445줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`README.md`)에 06번 줄을 더했다.

### 꼴에서 정한 것

- 절 골격 · 세 층의 이름 · 질문 글의 꼴은 01 ~ 05번을 그대로 따랐다. 「표준 보장」은 POSIX 의 환경 변수와 셸뿐이다 — `.env` 형식에는 표준이 없어 Compose 명세 · 각 프로그램의 문서와 소스의 문장을 「구현(읽는 프로그램)」 층에 두었다.
- 출력의 줄은 같은 파일을 여러 독자에게 주고 저마다 그 키가 어떤 값이 됐는지를 파이썬의 `repr` 로 찍은 것이다. 키가 없으면 `(not set)`, 거절은 `ERR`, 경고와 표준 오류의 첫 줄은 괄호 안에 적었다. 읽은 파일의 경로는 `FILE` 로, bash 가 읽은 `$$`(프로세스 번호)는 `<PID>` 로 바꿔 찍었다.
- Compose 와 `docker run --env-file` 은 그 프로그램이 쓰는 라이브러리(compose-go 의 `dotenv` · `cli`, docker/cli 의 `pkg/kvfile`)를 작은 Go 프로그램에서 직접 불렀다. `docker` 명령은 돌리지 않았고 글에 그렇게 적었다. compose-go 의 판은 받은 날의 최신 Docker Compose(v5.8.1)가 `go.mod` 에 고정한 v2.17.0 이다.
- 정리 글과 정답 글의 출력 블록은 틀에 실행 결과 파일을 끼워 넣어 만들었다(손으로 옮긴 글자가 없다).
- 질문의 입력은 정리 글의 것과 글자가 다르다. 그 입력을 그대로 돌린 출력(`q-checks.py`)을 정답 글에 실었다.
- 낱말: interpolation · variable expansion 은 「치환」, 읽는 프로그램은 05번을 따라 「독자」, export 는 「내보내기」로 적었다. 제품 이름과 옵션(`env_file` · `--env-file` · `EnvironmentFile=`)은 원문 그대로다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `issue/` 에서 dotenv · `.env` · `env_file` · `--env-file` · `EnvironmentFile` 을 찾았다. 판정은 (나)다 — `.env` 를 쓰는 글은 여럿 있고, 독자마다 문법이 다른 것을 축으로 삼은 글은 없다.
- `languages/shell/syntax/05-variables-arrays-and-parameter-expansion` (3)절 — 기본값 네 꼴과 콜론의 뜻. (6)절은 그것을 다시 설명하지 않고 Compose · python-dotenv 가 그 가운데 어디까지 받는가만 보였다.
- `languages/shell/syntax/02-quoting-and-expansion-order` — 인용과 확장의 차례. 셸이 `.env` 의 줄을 명령으로 읽는 까닭은 가리키기만 했다.
- `issue/shell/quoting-expansion-layers` — dotenv 를 `source` 해서 난 사고의 카드. 가리켰다.
- `issue/cross-cutting/infra/compose-variable-resolution-timing` — `env_file` 이 `compose.yaml` 의 치환에 쓰이지 않는 것을 겪은 사고의 카드. (8)절과 결론이 같다. 그 카드에는 값의 문법 · 차례의 견줌이 없어 (8)절을 남기고 관련 자료에서 가리켰다.
- `cs/os/41-shell-pipes-and-process-environment` — 환경 변수가 `execve` 로 건네지는 사본이라는 것. 가리켰다.
- `cs/software-design/48-configuration-and-12factor` — 설정을 환경으로 넣는 까닭, 비밀이 이미지 레이어에 남는 것. 비밀값을 어디에 두는가는 쓰지 않았다.
- `cs/engineering-practice/08-container-image-optimization` — `.dockerignore` 없이 `.env` 가 이미지에 드는 것. 겹치지 않아 가리키지 않았다.
- `playground/python/python-patterns/11-config-management` — `load_dotenv()` 가 기본으로 덮지 않는 것(8번 함정)과 `.env.example`. (7)절은 그 위에 다른 독자와의 견줌과 치환이 보는 차례만 얹었다. 그 글은 `override` 의 동작을 "버전별 차이는 확인 필요"로 남겼다 — 여기서 1.2.5 로 돌렸다.
- `playground/rust/rust-practical/11-config` — `dotenv` 크레이트를 한 줄로 말한다. 러스트의 독자는 돌리지 않았다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- POSIX.1-2024 XCU 2장 Shell Command Language — 2.2.2 · 2.2.3(인용) · 2.6.2(매개변수 확장) · `dot`(파일을 명령으로 읽어 지금의 환경에서 실행) · `set` 의 `-a`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html> · XBD 8장 Environment Variables(이름의 글자 · 같은 이름이 둘일 때) <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html>
- Compose 명세(공식 저장소 `compose-spec/compose-spec` 의 `main`, 2026-12-14 의 커밋) — `12-interpolation.md`(받는 꼴 · `$$` · 없는 변수의 경고)와 `container_spec.md` 의 `env_file`(형식의 규칙 · `format: raw` · `environment` 와의 차례).
- Docker 의 Compose 문서(공식 저장소 `docker/docs` 의 `main`) — `variable-interpolation.md`(`.env` 의 문법 · 치환의 차례) · `envvars-precedence.md`(컨테이너 환경의 차례와 표) · `set-environment-variables.md` · `best-practices.md` · `envvars.md`.
- compose-go v2.17.0 — `dotenv/parser.go`(키 · 따옴표 · 주석 · 이스케이프) · `dotenv/godotenv.go` · `dotenv/env.go`(치환이 지금의 환경을 먼저 보는 것) · `dotenv/format.go` · `template/template.go` · `cli/options.go`(`WithEnvFiles` · `WithDotEnv`).
- Docker Compose v5.8.1 — `go.mod`(compose-go 와 docker/cli 의 판) · `cmd/compose/compose.go`(`raw` 꼴을 등록하는 자리의 주석 · 옵션을 거는 차례).
- docker/cli v29.10.1 — `pkg/kvfile/kvfile.go`(문서 주석과 파서) · `docs/reference/commandline/container_run.md`(`--env-file`).
- systemd 255 — `man/systemd.exec.xml` 의 `Environment=` · `EnvironmentFile=`.
- python-dotenv 1.2.5(받은 날의 최신 릴리스) — `README.md`(File format · Variable expansion) · `src/dotenv/parser.py` · `main.py`(`resolve_variables`) · `variables.py`.
- dotenv(npm) 18.0.10(받은 날의 최신) — `README.md`(파싱 규칙 · 주석 · `override`) · `lib/main.js`.
- Node.js 의 문서(공식 저장소의 `main`) — `doc/api/environment_variables.md`(자체 명세라는 문장 · 문법) · `doc/api/cli.md` 의 `--env-file`.

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21 · compose-go v2.17.0 · docker/cli v29.10.1 의 `pkg/kvfile` · systemd 255(`systemd-run --user` 의 `EnvironmentFile=`) · python-dotenv 1.2.5 / Python 3.12.3 · dotenv(npm) 18.0.10 / Node 18.19.1 · Go 1.27.1 · Ubuntu 24.04.5 LTS. `env -i` 에 `PATH` · `HOME` · `XDG_RUNTIME_DIR` · `LC_ALL=C.UTF-8` · `TZ=UTC`.
- 돌린 것: 여섯 독자의 격자(`e1`) · 따옴표(`e2`) · `#` 와 `export`(`e3`) · 백슬래시와 여러 줄(`e4`) · `$`(`e5`) · `${…}` 의 꼴(`e6`) · 환경과 파일의 차례(`e7`) · Compose 의 두 자리(`e8` — compose-go 로 프로젝트를 읽어 서비스의 이미지 · 명령 · 환경을 찍었다) · 질문의 입력(`q-checks`) · 작은 확인(`v-more` — 정리 글이 출력 없이 적은 사실과 단계 학습의 바꾼 질문에 적은 답). systemd 가 `export` 줄에 남기는 저널의 한 줄은 따로 한 번 보았다.
- 출력은 `FILE` · `<PID>` 로 바꿔 찍은 것 말고는 고친 글자가 없다.
- 돌리지 않은 것: `docker` 와 `docker compose` 명령(Docker 는 쓰지 않았다), Compose 의 `format: raw`(compose-go 만으로는 그 꼴이 등록되지 않아 오류가 난다 — 명세와 소스 주석의 문장으로만 적었다), Node.js 의 `--env-file`(이 PC 의 Node 18 에 없다 — 문서의 문장으로만 적었다), dotenv-expand · dotenvx, Go 의 godotenv, 루비의 dotenv, 러스트의 dotenvy, Spring Boot, `dash` 같은 다른 셸, 우분투 패키지의 python-dotenv 1.0.1.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/config-formats/05-regex-dialects-pcre-re2-posix/2-summary.md` 의 들머리("뒤로는 같은 갈래의 06번(`.env` 파일과 치환)으로 넘어간다") — 06번으로 가는 링크.
- `languages/shell/syntax/05-variables-arrays-and-parameter-expansion/2-summary.md` 의 (3)절 끝이나 관련 자료 — "같은 `${x:-w}` 꼴을 Compose 와 python-dotenv 가 어디까지 받는가는 `languages/config-formats/06-env-files-and-interpolation` (6)절".
- `languages/shell/syntax/02-quoting-and-expansion-order/2-summary.md` 의 관련 자료(`issue/shell/quoting-expansion-layers` 를 가리키는 줄 옆) — "`.env` 를 `source` 하면 줄이 명령으로 읽히는 것과 다른 독자와의 차이는 config-formats/06".
- `cs/software-design/48-configuration-and-12factor/2-summary.md` 의 관련 주제 — "env 파일의 글자가 독자마다 다른 값이 되는 자리는 config-formats/06".
- `cs/os/41-shell-pipes-and-process-environment/2-summary.md` 의 장애 3("셸에서는 되는데 서비스로 띄우면 환경 변수가 없다") — "systemd 의 `EnvironmentFile=` 이 셸과 다르게 읽는 줄(`export` · `\n` · 줄 가운데의 `#`)은 config-formats/06".
- `playground/python/python-patterns/11-config-management/2-summary.md` 의 8번 함정이나 관련 자료 — "`load_dotenv` 의 치환이 받는 꼴과 다른 독자와의 차이는 config-formats/06 (5) ~ (7)절".
- `languages/config-formats/README.md` 에는 줄을 이미 더했다.

### 확인하지 못한 것

- `docker` 명령을 돌리지 않았다. Compose 와 `docker run --env-file` 에 대해 적은 것은 문서 · 명세의 문장과, 그 프로그램이 쓰는 라이브러리를 직접 부른 결과다. `docker compose` 가 compose-go 를 부르기 전후에 더 하는 일(옵션을 두 번 거는 것 · `COMPOSE_*` 변수)이 값을 바꾸는 자리가 있는지는 확인하지 않았다. `docker run` 이 `-e` 와 `--env-file` 이 겹칠 때 무엇을 남기는가는 확인하지 않았고 글에도 적지 않았다(표의 그 칸은 「해당 없음」).
- (8)절의 서비스 환경은 compose-go 의 `WithServicesEnvironmentResolved(true)` 로 풀어 찍은 것이다. Docker Compose v5.8.1 도 `cmd/compose/compose.go` 의 `WithServices` 에서 같은 함수를 같은 인자로 부른다. 그 뒤 컨테이너를 만드는 길은 따라가 보지 않았다. `environment` 에 이름만 적은 변수의 차례(셸 → `.env`)는 문서의 표 10 · 11줄과 이 실험이 같았다.
- python-dotenv 가 작은따옴표 안의 `${…}` 를 치환하는 것, `:-` 가 빈 값을 기본값으로 바꾸지 않는 것, `${X-d}` 를 이름 `X-d` 로 읽는 것은 1.2.5 의 실행 결과이고 `variables.py` · `main.py` 의 코드와 맞는다. README 에는 이 자리의 문장이 없어 「이 PC의 관찰」로 적었다. 다른 판(우분투 패키지의 1.0.1)은 돌리지 않았다.
- 닫는 따옴표 뒤에 글자가 남은 줄(`A="x" y`)을 compose-go · systemd · python-dotenv · dotenv 가 읽은 법은 실행 결과뿐이다(문서에서 문장을 찾지 못했다).
- systemd 는 `systemd-run --user` 의 임시 유닛으로 돌렸다. 유닛 파일에 적은 `EnvironmentFile=` 과 다르게 읽는 자리가 있는지는 확인하지 않았다(같은 설정이다). 환경에 미리 넣는 값은 유닛의 `Environment=` 로 주었다 — (7)절의 "환경에 이미 있는 값"이 systemd 에서는 그것이다.
- dotenv(npm)의 주석 규칙이 v15 에서 바뀌었다는 것은 README 의 문장이고 옛 판을 돌려 보지 않았다. dotenv 18 에는 파서가 둘 있다(`parseRegex` · `parseFast`) — `parse()` 가 어느 쪽을 쓰는지는 가르지 않고 `parse()` 의 결과만 적었다.
- Node.js 의 문서는 `main` 의 것이다. `--env-file` 이 20.6 에 들어왔다는 것은 그 문서의 이력 칸(`added: v20.6.0`)이다.
- Compose 의 env 파일이 `:` 를 구분 글자로 받는다는 문장은 Docker 문서에 있고 명세의 `env_file` 절에는 없다. compose-go 는 받았다.
- 인용 가운데 줄이 나뉜 것은 이어 붙여 적었다(Go 소스의 `//` 주석 · 문서의 문단). systemd 설명서는 XML 원본의 표시를 떼고 적었다. 영문 인용 마흔네 개는 받은 원문과 글자를 대조했다(`quote-check.py` — 못 찾은 것 0).
- `languages/` 는 검사기의 `check_notes.py --all` 이 보지 않는다(PASS 수가 늘지 않는다). 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 바깥 링크 열일곱 개의 응답(200)은 따로 했다. 질문 글의 꼴 검사(`check_question_form.py`)는 이 폴더를 본다.
- 초안 날짜는 작업의 기준일(2026-12-31)로 적었고, 실험을 돌리고 출처를 받은 날의 시계는 2027-01-02 였다. 글의 「실행 환경」에는 시계의 날짜를 적었다.

### 출처 대조

- 쓴 쪽과 따로 원문 스물일곱을 새로 받아(POSIX 두 장 · Compose 명세와 Docker 문서 · compose-go v2.17.0 · Docker Compose v5.8.1 · docker/cli v29.10.1 · systemd 255 의 설명서와 `env-file.c` · python-dotenv 1.2.5 · dotenv 18.0.10 · Node.js 문서) 정리 글의 사실 문장 약 110개와 정답 글의 인용을 대조했다. 영문 인용 마흔네 개는 글자가 모두 같았다. 여덟 실험과 `q-checks` · `v-more` 를 다시 돌려 출력이 글자까지 같은 것을 보았고, 반례를 찾는 입력 스물여섯 가지를 더 돌렸다.
- 고친 곳: 정리 글 14 · 정답 글 3 · 단계 학습 4 · 이 절 4. 큰 것은 넷이다 — 파일에서 읽은 값을 `systemctl show -p Environment` 로 본다고 적은 것(`Environment=` 의 값만 보인다), 여섯이 같게 읽는 줄의 조건에서 셸의 기호(`&` · `;` · `(` 따위)를 빠뜨린 것, CRLF 파일을 compose-go 와 systemd 가 떼고 읽는다고만 적은 것(여러 줄짜리 값의 가운데 `\r` 은 남는다), docker/cli 도 맨 앞의 따옴표는 따옴표로 본다고 읽히게 적은 것. 질문 5가 묻는 `$` 뒤의 숫자는 정리 글에 없어 (5)절에 더했다.
- 남은 약한 곳: Compose 와 `docker run --env-file` 은 라이브러리를 직접 부른 결과이고 `docker` 명령으로 본 것이 아니다. `format: raw` 와 Node.js 의 `--env-file` 은 문서의 문장뿐이다. 닫는 따옴표 뒤에 글자가 남은 줄과 python-dotenv 의 작은따옴표 안 치환은 실행 결과와 소스로만 적었다.
