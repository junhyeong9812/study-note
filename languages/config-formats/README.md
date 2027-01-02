# 설정 형식 — 문법 주제 목록

## 이 갈래에서 무엇을 자르는 축

설정 파일과 응답 본문에 쓰는 글 형식(JSON · YAML · TOML · 정규식 · `.env`)은 프로그래밍 언어보다 문법이 작다. 작아서 다 안다고 여기기 쉽고, **문법에 맞는 같은 글을 프로그램마다 다르게 읽는 자리**에서 사고가 난다.
그래서 이 목록은 세 축으로 자른다.

1. **어떤 글자가 그 형식인가** — 문법에 있는 것과, 있다고 여기지만 없는 것.
2. **그 글자가 어떤 값이 되는가** — 숫자 · 문자열 · 참거짓의 종류를 형식이 정하는가, 읽는 쪽이 정하는가.
3. **표준과 구현의 틈** — 표준이 정한 것과 파서가 하는 것. 층을 밝히지 않은 사실은 쓰지 않는다.

여기는 **문법과 함정**만 다룬다. 형식이 왜 그렇게 생겼는가(변천)는 [`history/`](../../history/) 쪽이고,
언어의 값과 글자 사이를 오가는 라이브러리는 그 언어의 갈래에 있다([`js/syntax/31-json`](../js/syntax/31-json/) · [`python/syntax/47-json`](../python/syntax/47-json/) · [`go/syntax/45`](../go/syntax/45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/)).

## 주제 목록

주제는 쓰인 차례로 줄이 더해진다.

| # | 주제 | 분류 | 무엇을 인출하게 되나 | 선행 | 기존 주제 | 우선 |
|---|------|------|----------------------|------|-----------|------|
| 01 | [JSON 의 문법 — 숫자와 중복 키](01-json-grammar-numbers-and-duplicates/) | 문법 | JSON 의 값 일곱 가지와 문법에 없는 것(주석 · 끝 쉼표 · 작은따옴표 · 앞의 0 · `NaN`)을 가리고, 파서는 더 받아도 되지만 생성기는 문법대로만 써야 한다는 것으로 "내 도구가 읽었다"가 근거가 못 됨을 설명하며, 숫자의 문법에 타입과 정밀도가 없어 같은 글자가 파서마다 다른 값이 되는 것(2^53 위의 정수가 오류 없이 바뀔 수 있다)과 표준이 적은 안전한 범위를 말하고, 같은 이름이 두 번 나온 객체가 문법에 맞으며 표준은 SHOULD 와 "예측할 수 없다"까지만 적었고 흔한 파서가 마지막 값을 말없이 고르는 것 · 잡는 법 셋을 대며, 짝 없는 서로게이트 · BOM · UTF-8 이 아닌 바이트에서 파서가 갈리는 자리를 구분할 수 있다 | — | [`../../cs/api-design/08-schema-and-serialization/`](../../cs/api-design/08-schema-and-serialization/) — 2^53 을 넘은 ID 의 사례와 서버 쪽 대처는 거기, 여기는 문법과 파서의 차이. 두 파서가 다르게 읽을 때의 위험은 [`../../cs/language/03-parsing-grammars-ast/`](../../cs/language/03-parsing-grammars-ast/), 언어의 값과 JSON 글자의 왕복은 [`../js/syntax/31-json/`](../js/syntax/31-json/) · [`../python/syntax/47-json/`](../python/syntax/47-json/) · [`../go/syntax/45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/`](../go/syntax/45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/) | B |
| 02 | [YAML 의 스칼라와 암묵적 타입](02-yaml-scalars-and-implicit-typing/) | 문법 | 스칼라를 적는 다섯 꼴(플레인 · 작은따옴표 · 큰따옴표 · `\|` · `>`)에서 이스케이프가 풀리는 꼴과 블록 끝의 줄바꿈(`-` · `+`)을 가리고, 플레인 스칼라가 담지 못하는 글자(`: ` · ` #` · 첫 글자의 지시 글자)와 오류 없이 값이 잘리는 자리를 대며, 따옴표 없는 글자만 스키마의 규칙으로 타입을 짐작하고 그 규칙을 파서가 고른다는 것(명세의 코어 스키마는 should)으로 같은 `NO` · `010` · `22:22` · 날짜를 PyYAML · js-yaml · go-yaml 이 다르게 읽는 까닭을 YAML 1.1 과 1.2 의 차이로 설명하고, `3.10` 처럼 어느 규칙으로도 바뀌는 값과 키가 짐작되는 자리를 구분하며, 받는 그릇의 타입이 끼어드는 길과 생성기가 자기 규칙으로만 따옴표를 붙이는 것까지 이어 "문자열은 따옴표로"의 근거를 댈 수 있다 | 01 | [`../../cs/security/23-deserialization-and-parser-attacks/`](../../cs/security/23-deserialization-and-parser-attacks/) — 태그로 객체를 만드는 로더의 위험은 거기, 여기는 안전한 로더 안에서 값이 달라지는 자리. 설정을 바꿀 때의 검사와 단계 적용은 [`../../cs/reliability/56-configuration-change-safety/`](../../cs/reliability/56-configuration-change-safety/) | B |
| 03 | [YAML 의 앵커 · 병합 · 여러 문서](03-yaml-anchors-merge-and-multi-document/) | 문법 | 앵커(`&`)와 별칭(`*`)이 글자의 복사가 아니라 같은 노드라는 것과 이름이 값에 남지 않는 것을 말하고(PyYAML · js-yaml 에서는 같은 객체라 함께 바뀐다), 별칭의 규칙(앞에서 정의 · 통째로만 · 키를 더하지 못함 · 같은 이름과 이름 글자에서 파서가 갈리는 자리)을 가리며, 병합 키 `<<` 가 YAML 1.2 의 문법이 아니라 1.1 유형 문서의 약속이라 스키마가 모르면 보통 키가 되는 것과 "이미 있는 키는 두고 목록에서는 앞이 우선한다"를 대고, 병합이 맨 위의 키만 보아 안쪽 매핑과 목록이 통째로 바뀌는 것 · `<<` 를 다른 키 뒤에 적으면 go-yaml v2 가 앞의 키를 덮는 것을 설명하며, `---` · `...` 로 나눈 문서가 서로 남남이고 빈 문서가 null 이라는 것과 하나만 읽는 함수가 오류를 내거나(PyYAML · js-yaml) 첫 문서만 주는 것(Go)을 구분하고, 별칭을 겹쳐 작은 파일이 큰 값이 되는 꼴과 생성기가 앵커를 만들고 병합 키를 잃는 것까지 이어 "공통 덩이를 어떻게 적어야 파서를 가리지 않는가"의 근거를 댈 수 있다 | 02 | [`../../cs/security/23-deserialization-and-parser-attacks/`](../../cs/security/23-deserialization-and-parser-attacks/) — XML 의 엔티티 폭탄은 거기, 여기는 같은 꼴의 YAML 별칭. 중복 키를 파서가 다루는 법은 [`01`](01-json-grammar-numbers-and-duplicates/), 설정을 바꿀 때의 검사와 단계 적용은 [`../../cs/reliability/56-configuration-change-safety/`](../../cs/reliability/56-configuration-change-safety/) | B |
| 04 | [TOML 의 표와 날짜 시각](04-toml-tables-and-datetimes/) | 문법 | 표 머리 `[이름]` 뒤의 키가 다음 머리까지 그 표의 것이고 들여쓰기는 뜻이 없다는 것으로 "이 줄의 키는 어느 표의 것인가"를 가리며(뿌리의 키는 첫 머리 앞에만 적을 수 있다), 키와 표를 한 번만 정의한다는 것을 명세가 정해 같은 키 · 같은 머리를 되풀이한 글을 네 파서가 모두 거절하는 것을 JSON · YAML 과 견주어 말하고, 점 찍은 키와 인라인 표가 만든 표를 다른 자리에서 다시 열 수 없는 규칙과 그 검사를 `BurntSushi/toml` 이 다 하지 않는 자리를 대며, 여러 줄 인라인 표 · 끝 쉼표 · 초 없는 시각이 1.1.0 의 꼴이라 1.0.0 을 읽는 파서(`tomllib` 3.12)가 거절하는 것을 설명하고, `[[이름]]` 이 요소를 더하며 그 이름을 지나는 머리가 가장 최근 요소를 가리키는 것으로 아랫 표의 머리 뒤에 적은 키가 어디에 들어가는지를 예측하며, 날짜 시각의 네 타입을 글자의 꼴이 정하는 것과 오프셋 없는 값이 순간이 아니라서 파서와 컴퓨터의 시간대에 따라 다른 순간이 되는 것(비교가 뒤집히고, 다시 쓰면 시각이 옮겨진다) · 다시 쓰면 주석과 적은 꼴이 사라지는 것까지 이어 "파서와 컴퓨터를 가리지 않는 TOML 은 어떻게 적는가"의 근거를 댈 수 있다 | 01 | [`../rust/syntax/46-crates-cargo-toml-features-and-workspaces/`](../rust/syntax/46-crates-cargo-toml-features-and-workspaces/) — `Cargo.toml` 의 표에 무엇을 적는가는 거기, 여기는 그 글자의 문법. 중복 키를 JSON 의 파서가 다루는 법은 [`01`](01-json-grammar-numbers-and-duplicates/), 따옴표 없는 날짜를 YAML 의 파서가 짐작하는 자리는 [`02`](02-yaml-scalars-and-implicit-typing/), 읽었다가 다시 쓰면 구조가 사라지는 같은 꼴은 [`03`](03-yaml-anchors-merge-and-multi-document/) | B |

## 이 갈래의 파일 꼴

- 주제 폴더는 `NN-<주제>/` 이고 `1-question.md` · `2-summary.md` · `3-answer.md` · `4-study.md` · `metadata.md` 를 둔다. 다른 언어 갈래와 달리 `syntax/` 단을 두지 않는다. 정리 글의 절 골격은 [`../go/syntax/`](../go/syntax/) 와 [`../shell/syntax/`](../shell/syntax/) 의 것을 따른다(세 층 · 이 판 · 동작 방식 · 문법 · 어디서 틀리나 · 구현 대 보장 …). 세 층의 이름은 「표준 보장 / 구현(파서) / 이 PC의 관찰」이다.
- 질문 글은 `## 질문` 아래 **번호 줄 하나에 질문 하나**(`1. (유형) …`)로 적고, 그 질문이 쓰는 글자(입력 · 파일의 내용)는 그 질문의 몸 안에 코드 블록으로 둔다. 사이트의 퀴즈가 질문을 하나씩 보여 주기 때문이다. 정답 글은 `### N. …` 머리로 번호를 맞춘다.
- 출력은 실제로 돌려 받은 것만 싣고, 파서의 이름과 판을 「이 판」 절에 적는다.
