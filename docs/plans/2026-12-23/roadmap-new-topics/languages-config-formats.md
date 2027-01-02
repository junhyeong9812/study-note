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
