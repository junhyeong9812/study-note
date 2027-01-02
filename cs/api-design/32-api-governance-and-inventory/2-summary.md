# api-design/32-api-governance-and-inventory — API 거버넌스와 목록 관리: 스타일 가이드를 lint로 · 파괴적 변경을 CI에서 · 살아 있는 API 목록 — 정리 (힌트)

## 해결하는 문제

[07-versioning-and-compatibility](../07-versioning-and-compatibility/2-summary.md)는 어떤 변경이 파괴적 변경인지와 폐기의 차례를 정했고, [21-api-documentation-openapi](../21-api-documentation-openapi/2-summary.md)는 API 하나의 명세를 구현과 자동으로 대조하는 법을 다뤘다.
둘 다 **API 하나를 맡은 팀 하나**의 이야기다.
이 주제는 그 뒤에 남은 물음을 다룬다. 팀이 열이고 API가 쉰 개일 때, 규칙을 어떻게 모두에게 같게 적용하고, 파괴적 변경을 사람의 눈에 기대지 않고 막고, 지금 어떤 API가 어디서 돌고 있는지를 어떻게 아는가.
여기서 만든 목록과 검사는 [28-api-symptom-index](../28-api-symptom-index/2-summary.md)에서 증상의 원인을 찾을 때 "이 API의 주인과 명세가 어디 있나"의 답이 된다.

물음은 셋이다.

- **규칙을 누가 확인하나.** 글로 쓴 규칙을 리뷰어가 기억해서 지적하는가, 기계가 PR마다 확인하는가.
- **파괴적 변경을 언제 아는가.** 병합하기 전인가, 클라이언트가 실패한 뒤인가.
- **무엇이 돌고 있는지 어떻게 아는가.** 팀이 적어 둔 것만 믿는가, 실제로 들어오는 요청과 견주는가.

- *API 거버넌스(governance)*: 여러 팀의 API가 같은 규칙을 따르게 하는 장치들이다. 이 주제에서는 스타일 가이드 · lint · 파괴적 변경 검사 · API 목록 넷을 가리킨다.
- *스타일 가이드*: API를 어떻게 설계할지를 조직이 글로 정한 규칙의 모음이다. 이름 짓는 법 · 오류의 꼴 · 꼭 적어야 하는 정보가 든다.
- *lint*: 문서나 코드가 규칙을 어겼는지를 실행하지 않고 읽어서 찾는 검사다. 여기서는 OpenAPI 문서와 `.proto` 파일이 대상이다.
- *API 목록(inventory)*: 조직이 가진 API 호스트와 API를 주인 · 환경 · 대상 · 버전과 함께 적은 표다.
  - 흔한 오해: 문서 사이트가 있으면 목록이 있는 것이라는 생각. 문서 사이트는 팀이 올린 것만 보여 준다. 올리지 않은 채 돌고 있는 것은 거기에 없다.

쉬운 예: 건물이 수십 채인 단지를 관리한다.
공사 규정집이 있다. 설계 도면을 내면 규정에 맞는지 검사원이 확인한다.
이미 사람이 사는 건물을 고칠 때는 고치기 전의 도면과 견줘, 입주자가 쓰는 출입구를 없애는 공사인지 본다.
그리고 건물 대장이 있다. 어느 건물이 누구의 것이고 누가 드나들 수 있는지가 적혀 있다. 대장에 없는 건물에 불이 켜져 있으면 가서 확인한다.

똑같은 구조다.
규정집이 스타일 가이드, 도면 검사가 lint, 고치기 전 도면과의 대조가 파괴적 변경 검사, 건물 대장이 API 목록이다. 불 켜진 건물을 찾는 일이 목록과 트래픽을 견주는 일이다.

실무 예:
- 운영 호스트에는 속도 제한이 걸려 있는데, 같은 API를 돌리는 베타 호스트에는 없다. 누구도 그 호스트를 목록에 올리지 않았다(아래 장애 1).
- 응답 필드의 이름을 바꾼 PR이 리뷰를 통과했다. 리뷰어는 그 필드를 쓰는 클라이언트가 있는 줄 몰랐다(아래 실험 E2).

## 동작·원리

### 1. 세 장치가 서는 자리

거버넌스의 장치는 API가 지나가는 세 자리에 하나씩 선다. 명세를 쓸 때, 병합할 때, 운영 중일 때다.

```text
   명세를 쓴다              병합한다                    운영한다
  ┌───────────┐         ┌──────────────┐           ┌──────────────────┐
  │ 명세 한 판 │ ──PR──> │ 옛 판 ↔ 새 판 │ ──배포──> │ 호스트 · 경로 · 호출 │
  └─────┬─────┘         └──────┬───────┘           └────────┬─────────┘
        │                      │                            │
     ① lint                 ② 파괴적 변경 검사           ③ 목록과 견주기
   "이 판이 규칙에            "옛 판을 믿던 클라이언트가      "적어 둔 것과 실제로
    맞는가"                   새 판에서도 되는가"            답하는 것이 같은가"
   입력: 명세 하나            입력: 명세 둘                  입력: 목록 + 트래픽
```

- ①은 명세 하나만 본다. 그 판이 조직의 규칙에 맞는지를 본다.
- ②는 명세 둘을 본다. 규칙에 맞는 두 판 사이에서도 파괴적 변경은 생긴다. 그래서 ①로 대신하지 못한다.
- ③은 명세 밖을 본다. ①과 ②는 저장소에 있는 명세만 검사한다. 명세가 없는 API는 두 검사를 한 번도 지나가지 않는다.

세 장치의 바탕은 21에서 정한 것이다. 명세가 기계가 읽는 형식으로 저장소에 있어야 한다. 명세가 구현과 같은지 대조하는 일은 21의 몫이고 여기서는 다시 다루지 않는다.

### 2. 스타일 가이드 — 글로 쓴 규칙

스타일 가이드는 "이 조직의 API는 이렇게 생겼다"를 적은 글이다. 공개된 예가 둘 있다.

**Google AIP.** AIP(API Improvement Proposal)는 API 설계 지침을 주제마다 한 편씩 적은 문서다.

- AIP-1은 AIP가 API를 만드는 사람에게는 지침이고, **API 리뷰어에게는 리뷰 의견의 근거**라고 적는다.
- AIP에는 상태가 있다. 초안(Draft) · 검토 중(Reviewing) · 승인(Approved) 등이다. 승인으로 가려면 글쓴이가 아닌 승인자 둘이 서명해야 한다(AIP-1).
- 규칙을 바꾸는 일도 저장소의 PR로 한다. AIP는 GitHub 저장소의 마크다운 파일이다(AIP-1).

**Zalando RESTful API Guidelines.** 규칙마다 제목에 `MUST` · `SHOULD` · `MAY`를 붙인다.

- 첫 규칙이 "MUST follow API first principle"이다. 구현을 짜기 전에 OpenAPI로 API를 먼저 정의하고, 동료와 클라이언트 개발자에게 일찍 리뷰를 받으라는 것이다.
- 같은 규칙이 lint 도구로 규칙을 자동 검사하라고 적는다. Zalando의 도구 이름은 Zally다.
- 명세에 꼭 적어야 하는 정보를 정한다(MUST contain API meta information). 제목 · 버전 · 설명 · 맡은 팀의 연락처와, 확장 필드 둘이다.
  - `x-api-id`: 변하지 않는 API 식별자다. 명세의 판들을 한 API의 이력으로 잇는 데 쓴다. 가이드는 호환성 검사의 자동화를 까닭으로 든다.
  - `x-audience`: 이 API를 누가 부르는가다. 값은 `component-internal` · `business-unit-internal` · `company-internal` · `external-partner` · `external-public` 다섯이고, 한 명세에 하나만 적는다.

스타일 가이드의 규칙은 두 가지로 나뉜다.

- **기계가 확인할 수 있는 규칙**: 경로는 kebab-case다 · 연산마다 `operationId`가 있다 · `info`에 대상과 식별자가 있다. lint로 옮긴다.
- **사람이 봐야 하는 규칙**: 이 자원의 경계가 도메인에 맞는가 · 이 필드의 이름이 뜻을 전하는가 · 이 API가 정말 새로 필요한가. API 리뷰에 남긴다.

앞의 것을 lint로 옮기면 리뷰어는 뒤의 것만 보면 된다. 포매터와 정적 분석이 코드 리뷰에서 하는 일과 같다([engineering-practice/14-quality-standards](../../engineering-practice/14-quality-standards/2-summary.md)).

**예외는 적어서 남긴다.** 규칙이 생기기 전에 나온 API나 바깥 표준을 따라야 하는 API는 규칙을 어길 수밖에 없다.
AIP-200은 그런 자리에 `aip.dev/not-precedent` 링크를 단 주석을 남기라고 한다(must). 무엇이 규칙과 다르고 왜 그런지도 함께 적는다.
까닭은 새 API가 기존 API의 설계를 따라 하기 때문이다. 적어 두지 않으면 예외 하나가 "이미 승인된 API도 그렇게 했다"는 선례가 되어 다른 API로 퍼진다.

### 3. lint — 규칙을 기계가 읽게 옮긴다

lint 도구는 명세를 트리로 읽고, 규칙마다 "트리의 어느 자리를 볼지"와 "그 자리가 무엇을 만족해야 하는지"를 적용한다.

```text
 규칙 하나 = given(어디를) + then(무엇을) + severity(얼마나 급한가)

 명세 트리                         규칙: paths-kebab-case
  └ paths                           given: $.paths[*]~        ← 경로의 이름들
     ├ /orders                      then:  pattern  ^(\/|[a-z0-9-.]+|{…})+$
     ├ /orders/{orderId}/lineItems  ───────────────────────────> 어김
     └ /legacy/getOrderList         ───────────────────────────> 어김
```

**Spectral.** JSON · YAML 문서를 위한 lint 도구다. OpenAPI · AsyncAPI · Arazzo의 규칙 묶음이 들어 있다.

- 규칙 묶음(ruleset) 파일의 이름은 보통 `.spectral.yaml`이다. `extends`로 다른 묶음을 가져와 고쳐 쓴다.
- 규칙의 `given`은 JSONPath 식이고 `then`은 적용할 함수다. `truthy` · `pattern` 같은 내장 함수가 있다.
- `severity`는 `error` · `warn` · `info` · `hint` · `off` 가운데 하나이고 **기본값은 `warn`** 이다.
- CLI는 기본으로 `error`가 있을 때만 실패 코드를 낸다. `--fail-severity=warn`으로 기준을 낮출 수 있다.
- `overrides`는 특정 파일이나 파일 안의 한 자리(JSON Pointer)에만 규칙을 끄거나 바꾼다.
- 규칙에 `recommended: false`를 붙이면 묶음을 그냥 `extends`한 쪽에는 적용되지 않는다. 문서는 이것을 옛 API가 많은 곳에 규칙을 천천히 넓히는 데 쓰라고 적는다.

**Protobuf 쪽.** `.proto`에는 도구가 둘 있다.

- `buf lint`는 설정이 없으면 `STANDARD` 묶음을 쓴다. 묶음은 `MINIMAL` ⊂ `BASIC` ⊂ `STANDARD`로 엄격해지고, `COMMENTS` · `UNARY_RPC`는 따로 고른다.
- Google의 api-linter는 AIP의 규칙을 `.proto`에 검사한다. 규칙은 설정 파일이나 `.proto`의 주석(`(-- api-linter: core::0140::lower-snake=disabled --)`)으로 끈다.
- api-linter의 README는 이 도구가 시맨틱 버저닝을 따르지 않는다고 적는다. 규칙 하나를 더하거나 고치면 어제 통과하던 파일이 오늘 실패하므로, 거의 어떤 규칙 변경이든 "파괴적"이기 때문이다. **규칙을 더하는 일 자체가 모든 팀의 빌드를 바꾼다**는 뜻이다.

### 실험 E1: 스타일 가이드의 규칙 셋을 lint로 옮긴다

경로 셋이 있는 OpenAPI 3.1 문서 `orders.yaml`을 두 묶음으로 검사했다.
문서에는 `/orders`, `operationId`가 없는 `/orders/{orderId}/lineItems`, 옛 경로 `/legacy/getOrderList`가 있고 `info`에는 제목 · 버전 · 설명만 있다.
`base`는 내장 묶음만 쓴다. `team`은 거기에 조직의 규칙 셋을 더하고 내장 규칙 하나의 심각도를 올렸다.

```yaml
# team.spectral.yaml
extends: ["spectral:oas"]
rules:
  operation-operationId: error          # 내장 규칙의 심각도를 올린다
  paths-kebab-case:
    description: 경로는 kebab-case 로 쓴다.
    message: "{{property}} 는 kebab-case 가 아니다"
    severity: error
    given: $.paths[*]~
    then:
      function: pattern
      functionOptions:
        match: "^(\/|[a-z0-9-.]+|{[a-zA-Z0-9_]+})+$"
  # info-api-id 는 줄였다: given $.info · field x-api-id · function truthy · severity error
  info-audience:
    description: 누가 부르는 API 인지 적어야 한다.
    severity: error
    given: $.info
    then:
      field: x-audience
      function: enumeration
      functionOptions:
        values: [component-internal, company-internal, external-partner, external-public]
```

(실험, Spectral CLI 6.15.0 · Node v18.19.1 · Linux, 2027-01-01 — 파일의 전체 경로 줄과 빈 줄은 뺐다)

```text
$ spectral lint orders.yaml --ruleset base.spectral.yaml
  2:6  warning  info-contact           Info object must have "contact" object.  info
 22:9  warning  operation-operationId  Operation must have "operationId".       paths./orders/{orderId}/lineItems.get
✖ 2 problems (0 errors, 2 warnings, 0 infos, 0 hints)
exit=0

$ spectral lint orders.yaml --ruleset team.spectral.yaml
  2:6     error  info-api-id            목록에서 이 API 를 가리킬 변하지 않는 ID 가 있어야 한다.            info
  2:6   warning  info-contact           Info object must have "contact" object.         info
 21:31    error  paths-kebab-case       /orders/{orderId}/lineItems 는 kebab-case 가 아니다  paths./orders/{orderId}/lineItems
  22:9    error  operation-operationId  Operation must have "operationId".              paths./orders/{orderId}/lineItems.get
 35:24    error  paths-kebab-case       /legacy/getOrderList 는 kebab-case 가 아니다         paths./legacy/getOrderList
✖ 5 problems (4 errors, 1 warning, 0 infos, 0 hints)
exit=1

$ spectral lint orders.yaml --ruleset base.spectral.yaml --fail-severity=warn
exit=1
```

- 같은 문서가 `base`에서는 통과(exit 0)하고 `team`에서는 실패(exit 1)한다. 달라진 것은 문서가 아니라 **규칙과 그 심각도**다. `operationId`가 없다는 같은 위반이 `base`에서는 경고이고 `team`에서는 오류다. 경고는 화면에만 나오고 빌드를 막지 않는다.
- `info-audience`는 한 줄도 나오지 않았다. `x-audience`가 **아예 없어서** `enumeration`이 견줄 값이 없었다. "있어야 한다"(`truthy`)와 "값이 이 가운데 하나여야 한다"(`enumeration`)는 다른 규칙이다.

`info`에 `x-api-id`와 `x-audience: public`을 넣고 다시 돌리면 `info-api-id`의 줄이 사라지고 그제야 `6:15  error  info-audience … info.x-audience` 줄이 나온다.

옛 경로는 이름을 바꾸면 파괴적 변경이라 고칠 수 없다. 그 자리에만 규칙을 끈 묶음을 `team` 위에 얹었다.

```yaml
# team-with-override.spectral.yaml
extends: ["./team.spectral.yaml"]
overrides:
  - files:
      - "orders.yaml#/paths/~1legacy~1getOrderList"
    rules:
      paths-kebab-case: "off"
```

- 이 묶음으로 돌리면 5건이 4건(오류 3 · 경고 1)이 된다. `/legacy/getOrderList`의 줄만 사라졌다. 새로 더한 `/orders/{orderId}/lineItems`는 그대로 걸린다. 예외가 **그 자리 하나**에만 걸려 있어서 새 경로로 번지지 않는다.
- 이 묶음을 다시 `extends`한 파일로 돌리면 도로 5건이 된다. `overrides`는 `extends`로 이어지지 않는다(Spectral 문서의 "Overrides"도 그렇게 적는다). 예외는 검사에 직접 넘기는 묶음 파일에 적어야 한다.

### 4. 파괴적 변경 검사 — 두 판의 명세를 견준다

lint는 새 판이 규칙에 맞는지만 본다. 파괴적 변경 검사는 **옛 판과 새 판**을 견줘, 옛 판을 믿고 짠 클라이언트가 새 판에서 멈출 수 있는 변경을 찾는다. 07의 변경 분류표를 기계가 PR마다 적용하는 셈이다. 다만 판정이 표와 꼭 같지는 않다. 표가 "조건부"라고 한 응답 enum의 값 추가를 아래의 oasdiff는 오류로 보고, 표가 "파괴"라고 한 의미 변경은 도구가 보지 못한다. PR의 base 브랜치의 명세와 PR의 명세를 견줘 변경마다 등급을 매기고, 등급이 기준 이상이면 빌드를 실패시킨다.

**oasdiff(OpenAPI).** `oasdiff breaking <base> <revision>`이 파괴적 변경을, `oasdiff changelog`가 파괴적이지 않은 것까지 보여 준다.

- 변경마다 등급이 있다. `ERR`은 확실한 파괴적 변경, `WARN`은 명세만으로는 확정할 수 없는 변경, `INFO`는 파괴적이지 않은 변경이다. `--fail-on ERR`이면 `ERR`이 있을 때 종료 코드가 1이다.
- 인자는 파일 · URL · **git 참조와 경로**(`origin/main:openapi.yaml`)를 받는다. CI에서는 base 브랜치의 명세와 PR의 명세를 넣는다.
- 판정의 기준은 "서버가 실제로 받아 주는가"가 아니라 **명세가 선언한 계약**이다. 문서는 서버가 계약 밖의 요청을 조용히 받아 주더라도, 같은 계약을 쓰는 게이트웨이 · 검증기 · 생성된 SDK는 계약을 그대로 적용한다는 것을 까닭으로 든다.
- 폐기를 거친 삭제는 오류가 아니다. `deprecated: true`를 먼저 달고, 확장 필드 `x-sunset`에 날짜를 적었으면 그 날짜부터의 삭제는 보고되지 않는다. 날짜 전에 지우면 오류다.
- `x-stability-level`이 `draft` · `alpha`인 엔드포인트는 기본 설정에서 검사에서 빠진다. 표시가 없는 엔드포인트는 `stable`로 본다.
- 일부러 받아들인 파괴적 변경은 무시 파일(`--err-ignore`)에 한 줄씩 적는다. 문서는 이 파일을 파괴적 변경의 기록으로도 쓸 수 있다고 적는다.

**buf breaking(Protobuf).** `buf breaking --against '.git#branch=main'`처럼 지난 판을 가리켜 돌린다. 규칙을 네 묶음으로 나눈다.

- 엄격한 쪽부터 `FILE`(생성된 코드, 파일 단위) · `PACKAGE`(생성된 코드, 패키지 단위) · `WIRE_JSON`(바이너리 인코딩과 JSON 인코딩) · `WIRE`(바이너리 인코딩만)다.
- 엄격한 묶음을 통과하면 느슨한 묶음도 통과한다. 설정이 없으면 `FILE`이다.
- 문서는 **소비자가 실제로 기대는 것**에 맞춰 고르라고 한다. 선 위로만 쓰이는 스키마는 `WIRE`로 충분하고, 생성된 Go 코드를 밖에서 가져다 쓰면 `PACKAGE`가 필요하다.
- 선 위에서 무엇이 호환되는지는 [08-schema-and-serialization](../08-schema-and-serialization/2-summary.md)에 있다.

**도구가 보지 못하는 것.** AIP-180은 호환성을 셋으로 나눈다. 소스 호환(옛 코드가 새 판으로 컴파일된다) · 와이어 호환(옛 코드가 새 서버와 통신한다) · 의미 호환(옛 코드가 예상하던 결과를 계속 받는다)이다.
두 판의 명세를 견주는 도구가 주로 보는 것은 앞의 둘이다. 셋째는 이름 · 타입 · 필수 여부에 드러나지 않는 것이 많다(아래 실험 E2의 둘째 실행). 드러나는 것도 오류로 보지 않을 수 있다. oasdiff 1.47.0은 요청 필드의 기본값이 바뀐 것을 `INFO`로 둔다(07에 옮긴 AIP-180의 분류에서는 금지된 변경이다).
타입만 견주는 검사는 의미의 변경을 보지 못한다. 계약 테스트도 타입만 맞춰 보면 같고, 값이나 범위의 규칙을 적어야 잡힌다([testing/13-contract-testing](../../testing/13-contract-testing/2-summary.md)의 장애 3). 나머지는 명세의 diff를 읽는 리뷰어의 몫이다.

### 실험 E2: 옛 명세와 새 명세를 견줘 빌드를 실패시킨다

`base.yaml`(1.4.0)과 `revision.yaml`(1.5.0)의 차이는 다섯이다.

- `POST /orders`: 요청에 필수 필드 `currency`를 더했다.
- `GET /orders/{orderId}`: 응답 필드 `total`을 `amount`로 이름을 바꿨다 · `status`의 enum에 `REFUNDED`를 더했다 · 선택 필드 `note`를 더했다.
- `DELETE /orders/{orderId}`: 지웠다.

(실험, oasdiff 1.47.0 · Linux, 2027-01-01 — `--format singleline`, 빈 줄은 뺐다)

```text
$ oasdiff breaking base.yaml revision.yaml --fail-on ERR --format singleline
4 changes: 4 error, 0 warning, 0 info
error at revision.yaml, in API POST /orders added the new required request property `currency` [new-required-request-property].
error at base.yaml, in API DELETE /orders/{orderId} API removed without deprecation [api-removed-without-deprecation].
error at revision.yaml, in API GET /orders/{orderId} added the new `REFUNDED` enum value to the `status` response property for the response status `200` [response-property-enum-value-added]. The server may now return a value the previous contract excluded, so a client written against it may not handle the response. If the value set is meant to grow, declare it with x-extensible-enum.
error at base.yaml, in API GET /orders/{orderId} removed the required property `total` from the response with the `200` status [response-required-property-removed].
exit=1
```

- 이름을 바꾼 것은 도구에게 "필수 응답 필드 `total`의 삭제"다. 새 이름 `amount`와 `note`는 `changelog`에서 `response-optional-property-added`(info)로만 나온다.
- 응답 enum에 값을 더한 것도 오류다. 07의 장애 1(엄격하게 역직렬화하는 클라이언트의 실패)을 막는 판정이다. 규칙마다 같은 것은 아니다. AIP-180은 응답 enum의 값 추가를 주의를 달아 허용한다. oasdiff에서는 값이 늘어날 enum을 `x-extensible-enum`으로 선언하라고 보고 문장이 알려 준다.
- 종료 코드가 1이라 CI의 그 단계가 실패한다.

같은 명세에서 `total`의 설명만 "단위는 원이다"에서 "단위는 전(원의 100분의 1)이다"로 바꿨다.

```text
$ oasdiff breaking base.yaml meaning-only.yaml --fail-on WARN --format singleline
No breaking changes to report, but the specs are different. Run 'oasdiff diff' to see structural differences.
exit=0
```

- 클라이언트가 받는 숫자의 뜻이 100배 달라졌는데 통과한다. 타입도 이름도 그대로이고 바뀐 것은 설명의 글뿐이라, `breaking`도 `changelog`도 보고할 변경으로 세지 않는다. 명세의 차이를 그대로 보여 주는 `oasdiff diff`에는 설명이 바뀐 줄이 나온다. 그것이 단위의 변경인지는 사람이 읽어야 안다.

`DELETE`만 지운 판을 두 가지 base와 견줬다. `DELETE`에 `deprecated: true`와 `x-sunset: "2026-06-30"`(지난 날짜)을 단 것과 `x-sunset: "2027-06-30"`(남은 날짜)을 단 것이다. 표시가 없는 base에서는 위의 첫 실행처럼 `api-removed-without-deprecation`이었다.

```text
$ oasdiff breaking base-sunset-past.yaml delete-only.yaml --fail-on ERR --format singleline
No breaking changes to report, but the specs are different. Run 'oasdiff diff' to see structural differences.
exit=0

$ oasdiff breaking base-sunset-future.yaml delete-only.yaml --fail-on ERR --format singleline
1 changes: 1 error, 0 warning, 0 info
error at base-sunset-future.yaml, in API DELETE /orders/{orderId} API removed before the sunset date `2027-06-30` [api-removed-before-sunset].
exit=1
```

- 같은 삭제가 폐기의 차례를 밟았는지에 따라 통과하거나 실패한다. 07의 "폐기 공지 → Sunset → 제거"를 도구가 명세의 표시로 확인한다.
- 도구가 확인하는 것은 **날짜가 지났는지**까지다. 그 날짜에 호출자가 남아 있는지는 명세에 없다(아래 실험 E4의 넷째 묶음).

### 실험 E3: 같은 변경이 묶음에 따라 통과하거나 실패한다

`.proto`의 메시지 하나에서 필드 2번의 이름을 `total`에서 `total_amount`로 바꾸고, 필드 3번의 타입을 `string`에서 `int64`로 바꿨다.

(실험, buf 1.76.0 · Linux, 2027-01-01)

```text
$ buf breaking --against ../old        # breaking.use = FILE
orders/v1/order.proto:7:3:Field "2" with name "total_amount" on message "Order" changed option "json_name" from "total" to "totalAmount".
orders/v1/order.proto:7:9:Field "2" on message "Order" changed name from "total" to "total_amount".
orders/v1/order.proto:8:3:Field "3" with name "memo" on message "Order" changed type from "string" to "int64".
exit=100

$ buf breaking --against ../old        # breaking.use = WIRE
orders/v1/order.proto:8:3:Field "3" with name "memo" on message "Order" changed type from "string" to "int64". See https://developers.google.com/protocol-buffers/docs/proto3#updating for wire compatibility rules.
exit=100
```

- 이름을 바꾼 것은 `FILE`에서 걸리고 `WIRE`에서는 걸리지 않는다. 바이너리 인코딩은 필드 번호로 값을 찾으므로 이름이 바뀌어도 그대로 읽힌다. 생성된 코드의 접근자 이름과 JSON의 키는 바뀐다. `WIRE_JSON`으로 돌려도 `FILE`과 같은 세 변경이 나왔다.
- `string`을 `int64`로 바꾼 것은 `WIRE`에서도 걸린다. 선 위에서 호환되지 않는 타입이기 때문이다. 타입의 변경이 다 그런 것은 아니다. 필드 2번을 `int32`에서 `int64`로만 바꿔 돌리면 `FILE` · `PACKAGE` · `WIRE_JSON`에서는 걸리고 `WIRE`는 통과한다(exit 0). 두 타입은 바이너리 인코딩이 호환된다.
- "파괴적인가"의 답은 **소비자가 무엇에 기대는가**에 따라 달라진다. 묶음을 고르는 일이 그 답을 설정에 적는 일이다.

### 5. 살아 있는 API 목록 — 적어 둔 것과 관측한 것을 견준다

OWASP API Security Top 10(2023)의 아홉째 항목이 API9 "Improper Inventory Management"다. 공격자가 옛 버전의 API나 패치되지 않은 채 돌고 있는 엔드포인트로 들어온다는 위험이다.
OWASP는 API에 "문서의 사각지대(documentation blindspot)"가 있다고 보는 조건을 적는다.

- API 호스트의 목적이 분명하지 않고 다음 물음에 답이 없다. 어느 환경에서 도는가(운영 · 스테이징 · 테스트 · 개발). 누가 네트워크로 접근할 수 있어야 하는가(공개 · 내부 · 파트너). 어느 버전이 돌고 있는가.
- 문서가 없거나 있는 문서가 갱신되지 않는다.
- API 버전마다의 폐기 계획이 없다.
- 호스트의 목록이 없거나 낡았다.

민감한 데이터를 제3자와 나누는데 그 흐름의 근거나 승인이 없거나, 흐름의 목록이 없거나, 어떤 데이터가 가는지 모르는 것은 "데이터 흐름의 사각지대"로 따로 적는다.
예방책의 첫 줄은 **모든 API 호스트를 목록에 올리고** 환경 · 접근 대상 · 버전을 적으라는 것이다. 연동한 서비스도 목록에 올려 역할과 주고받는 데이터를 적는다. 문서는 공개 표준으로 자동 생성하고 문서 빌드를 CI/CD에 넣으라고 한다.

목록의 한 줄에 무엇을 적을지는 세 출처의 답이 많이 겹친다.

| 적을 것 | OWASP API9 | Zalando 가이드 | Backstage의 `kind: API` |
|---|---|---|---|
| 주인 | 해당 없음 | `info.contact` | `spec.owner`(필수) |
| 누가 부르나 | 접근 대상(공개 · 내부 · 파트너) | `x-audience` | 해당 없음 |
| 수명 단계 | 버전마다의 폐기 계획 | `deprecated`와 sunset 날짜 | `spec.lifecycle`(필수) |
| 어디서 도나 | 호스트와 환경 | 배포와 함께 명세를 공개 | `spec.definition` 안의 서버 주소 |
| 명세 | 문서를 자동 생성 | OpenAPI 한 파일 | `spec.definition`(필수) |

- Backstage의 `spec.lifecycle`에 흔히 쓰는 값은 `experimental` · `production` · `deprecated`다. `spec.owner`는 그 API를 끝까지 책임지는 하나(보통 팀)이고, 문제가 생기면 연락할 곳이다.
- Zalando는 명세를 **서비스 배포와 함께** 공개하게 한다(`component-internal` API는 선택이다). 돌고 있는 모든 애플리케이션의 명세를 한곳에서 볼 수 있게 하려는 것이라고 까닭을 적는다.

팀이 적어서 올리는 목록에는 한계가 하나 있다. **적지 않은 것은 목록에 없다.** 그래서 목록의 출처를 둘로 두고 견준다.

```text
        적어 둔 것 (declared)                 관측한 것 (observed)
   저장소의 명세 · 카탈로그의 항목          게이트웨이의 경로 표 · 접근 로그
              │                                      │
              └───────────────┬──────────────────────┘
                              ▼
   적어 둔 것 − 관측한 것 = 문서에는 있는데 호출이 없다   → 지울 후보, 또는 문서가 낡았다
   관측한 것 − 적어 둔 것 = 답하고 있는데 문서에 없다     → 누구의 것인지부터 찾는다
   둘 다에 있다           = 폐기 날짜 · 주인 · 대상을 확인한다
```

"살아 있는 목록"은 이 견주기를 주기적으로 돌려 차이가 0인지 보는 목록이다. 한 번 만든 표는 다음 배포부터 낡기 시작한다.

**목록을 바깥에 알리는 표준.** RFC 9727(2025-06, 표준 트랙)은 `/.well-known/api-catalog`라는 잘 알려진 URI를 정한다.

- 이 URI에 GET을 보내면 그 발행자의 API 목록 문서가 온다. 형식은 Linkset(`application/linkset+json`)이어야 한다(MUST).
- 목록은 API 엔드포인트로 가는 링크를 담아야 하고(MUST), 버전 정보와 OpenAPI 정의의 링크 같은 메타데이터를 함께 담기를 권한다. 부록 A.1의 예는 RFC 8631의 링크 관계 `service-desc`(기계가 읽는 설명) · `service-doc`(사람이 읽는 문서) · `service-meta` · `status`를 쓴다.
- 운영 고려사항(§5.4)은 낡은 항목을 지우는 일을 API 출시 수명주기에 넣으라고 한다.
- 보안 고려사항(§8)에서 목록의 관리에 닿는 것은 두 가지다. 공개 목록에 내부용 API가 잘못 들어가지 않았는지 감사하라는 것과, 주기적으로 감사하는 목록이 "좀비" API(더는 있어서는 안 되는 옛 API)를 걷어 내는 데 도움이 된다는 것이다.

### 실험 E4: 목록과 접근 로그를 견준다

목록에는 API 셋(`orders` · 폐기한 `orders-v0` · 주인이 빈 `coupons`)의 연산 여섯을 적었다. 접근 로그는 30일치를 호스트 · 메서드 · 경로 · 상태 · 호출자로 묶어 센 열 줄이다(값은 예시).
경로 템플릿(`/v1/orders/{orderId}`)은 `{…}`를 "`/`가 없는 한 조각"으로 바꾼 정규식으로 맞췄고, 서버가 404로 답한 줄은 뺐다.

(실험, Node v18.19.1 · Linux · 표준 라이브러리만, 2027-01-01 — 2회 같은 출력)

```text
[목록에 없는 호스트가 답한다] 1건
  beta.api.example.com  POST /v1/password-reset  5300건
[목록에 있는 호스트가, 문서에 없는 경로에 답한다] 2건
  GET /v1/orders/1001/debug  17건  호출자=-
  GET /internal/export  30건  호출자=batch-2
[문서에는 있는데 30일 동안 호출이 없다] 1건
  POST /v1/coupons/{code}/redeem  (coupons)
[폐기 날짜가 지났는데 호출이 있다] 1건
  GET /v0/orders  sunset=2026-09-30  412건  호출자=partner-7
[주인이 비어 있다] 1건
  coupons
```

- 앞의 두 묶음이 "관측한 것 − 적어 둔 것"이다. 이 셋은 lint도 파괴적 변경 검사도 본 적이 없다. 명세가 없기 때문이다.
- 셋째 묶음이 "적어 둔 것 − 관측한 것"이다. 지워도 되는지는 이 표만으로는 모른다. 분기에 한 번 도는 배치일 수 있어서 관측 기간을 호출 주기보다 길게 잡아야 한다.
- 넷째 묶음은 명세의 표시(실험 E2)로는 알 수 없던 것이다. 날짜는 지났지만 `partner-7`이 아직 부른다.
- 404를 빼지 않으면 스캐너가 두드린 `/wp-login.php` 960건이 "문서에 없는 경로"에 섞인다.

## 쓰이는 자료구조·알고리즘

- **트리 순회와 경로 식**: lint는 명세를 트리로 읽고 JSONPath 식에 맞는 노드를 모아 함수를 적용한다. 트리를 깊이 우선으로 도는 순회는 [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md)에 있다.
- **두 트리의 구조 비교**: 파괴적 변경 검사는 옛 판과 새 판의 같은 자리(같은 경로 · 메서드 · 필드)를 짝지은 뒤, 사라진 것 · 필수가 된 것 · 타입이 바뀐 것을 규칙 표로 등급 매긴다. 짝을 찾는 데 이름을 키로 한 해시 표를 쓴다([data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)).
- **집합의 차**: 목록과 트래픽의 견주기는 두 집합의 차 둘이다. 원소는 (호스트, 메서드, 경로 템플릿)이다.
- **경로 템플릿 맞추기**: 관측한 경로 `/v1/orders/1001`을 템플릿 `/v1/orders/{orderId}`에 맞춰야 집합의 원소가 같아진다. 실험은 템플릿마다 정규식을 차례로 대 봤다. 경로가 많으면 조각 단위의 트라이로 찾는다([data-structure/09-trie](../../data-structure/09-trie/2-summary.md)). 게이트웨이의 라우팅 표를 트라이로 만드는 것과 같은 생각이다([19-api-gateway-and-bff](../19-api-gateway-and-bff/2-summary.md)의 같은 절).

## 적용 — 풀어나가는 법

### 1. 들이는 차례

쉬운 예: 팀 하나가 API 셋을 가진 곳이라면 규정집보다 대장이 먼저다. 셋의 주인 · 대상 · 명세의 위치를 표 하나에 적는다.
같은 구조를 팀이 여럿인 조직에 옮기면 차례는 아래와 같다.

1. **목록부터 만든다.** 호스트마다 환경 · 접근 대상 · 버전 · 주인을 적는다(OWASP API9의 첫 예방책). 규칙을 적용할 대상을 모르면 규칙을 적용할 수 없다.
2. **명세를 저장소에 둔다.** 명세 우선이든 코드 우선이든 명세 파일이 PR의 diff에 보이게 한다(21의 적용 1 · 2절).
3. **파괴적 변경 검사를 먼저 건다.** 규칙이 이미 정해져 있고(07의 분류표), 이미 공개된 명세가 아니라 앞으로의 변경에만 걸려서 첫날부터 쌓인 위반을 고칠 일이 없다.
4. **lint는 경고로 시작한다.** 내장 묶음부터 켜고, 조직의 규칙은 하나씩 더한다(아래 3절).
5. **목록과 트래픽을 견주는 일을 주기 작업으로 돌린다.** 차이가 생기면 그 API의 주인에게 알린다.
6. **사람이 봐야 하는 규칙은 API 리뷰에 남긴다.** 리뷰는 구현 전에, 명세의 PR에서 한다.

### 2. CI에 넣는 꼴

아래는 명세가 바뀐 PR에서 두 검사를 돌리는 명령의 꼴이다. CI 작업으로는 돌리지 않았다. git 참조를 인자로 주는 꼴만 로컬 저장소에서 확인했다(`main`에 `base.yaml`, 작업 브랜치에 `revision.yaml`을 두고 `oasdiff breaking "main:openapi/orders.yaml" openapi/orders.yaml --fail-on ERR` — 실험 E2와 같은 4건, exit 1).

```bash
# PR 의 작업 안에서 (저장소를 이력까지 받아 온 뒤)
spectral lint openapi/orders.yaml --ruleset .spectral.yaml
oasdiff breaking "origin/${BASE_BRANCH}:openapi/orders.yaml" openapi/orders.yaml --fail-on ERR
```

- 견줄 대상은 **PR의 base 브랜치의 명세**다. 바로 앞 커밋과 견주면 PR 안에서 두 커밋으로 나눈 변경이 빠져나간다.
- 조직의 규칙 묶음은 저장소 하나에 두고 각 저장소가 `extends`로 가져온다. 복사해 두면 저장소마다 규칙이 달라진다. 옛 경로의 예외(`overrides`)는 `extends`로 이어지지 않으므로 각 저장소의 묶음 파일에 적는다(실험 E1).
- 일부러 하는 파괴적 변경은 검사를 끄지 않고 무시 파일에 한 줄을 더한다. 그 줄이 PR의 diff에 보이므로 리뷰어가 승인한 기록이 남는다.
- 파이프라인에 단계를 넣는 법과 병합을 막는 설정은 [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md)에 있다.

### 3. 규칙을 늘리는 법

규칙을 더하는 일은 모든 팀의 빌드를 바꾼다(동작·원리 3절의 api-linter). 그래서 규칙에도 배포의 차례가 있다.

1. 새 규칙은 `warn`으로 넣는다. 빌드를 막지 않고 화면에만 나온다(실험 E1의 `base`).
2. 경고가 몇 건 나오는지 저장소마다 센다. 이미 공개돼 고칠 수 없는 자리는 `overrides`로 그 자리만 끈다(실험 E1의 셋째 묶음).
3. 남은 경고가 0이 된 뒤에 `error`로 올린다.
4. 규칙마다 까닭을 적은 문서를 잇는다. Spectral에서는 묶음에 `documentationUrl`을 적으면 규칙 이름을 앵커로 붙인 링크가 생긴다. 6.15.0에서 돌려 보면 `github-actions` · `sarif` · `markdown` 형식의 출력에는 링크가 나오고 기본 출력(`stylish`)에는 나오지 않는다. 기본 출력에서도 보이게 하려면 규칙의 `message`에 적는다.

- 예외에는 까닭과 날짜를 적는다. AIP-200의 주석과 같은 일이다.
- "값이 있어야 한다"와 "값이 옳아야 한다"를 따로 규칙으로 둔다(실험 E1의 `info-audience`). 규칙을 넣은 뒤에는 일부러 어긴 문서로 규칙이 실제로 걸리는지 한 번 확인한다.

### 4. 목록을 살려 두는 법

- **목록의 원본을 명세 옆에 둔다.** 주인 · 대상 · 수명 단계를 명세의 `info`(확장 필드)나 같은 저장소의 카탈로그 파일에 적고 lint로 강제한다. 따로 관리하는 표는 명세와 다른 속도로 낡는다.
- **관측한 쪽은 요청이 지나가는 자리에서 얻는다.** 게이트웨이의 경로 표와 접근 로그다. 게이트웨이를 거치지 않고 열려 있는 호스트는 여기에도 없으므로, DNS 레코드와 로드 밸런서의 목록도 호스트의 출처로 쓴다. OWASP는 공격자가 DNS 열거와 검색 엔진만으로 대상을 찾는다고 적는다.
- **운영이 아닌 환경도 올린다.** OWASP API9는 비운영 배포에 운영 데이터를 쓰지 말라고 하고, 피할 수 없으면 운영과 같은 보안 처리를 하라고 한다.
- **폐기는 목록의 상태로 관리한다.** `deprecated` 표시 · sunset 날짜 · 남은 호출자를 한 줄에서 본다. Zalando 가이드는 sunset이 잡힌 API의 사용량을 주인이 지켜보라고 한다(MUST).
- **목록을 공개할 때는 대상을 가린다.** 공개 목록에 내부 API의 주소가 들어가지 않게 한다(RFC 9727 §8). OWASP도 API 문서를 그 API를 쓸 권한이 있는 사람에게만 보이라고 한다.

### 5. 진단 — 이 호스트 · 이 경로는 누구의 것인가

- 낯선 호스트나 경로를 보면 먼저 목록에서 찾는다. 없으면 배포 기록에서 그 호스트를 만든 파이프라인과 팀을 찾는다.
- 목록에 있으면 주인 · 대상 · 수명 단계를 읽는다. 대상이 내부인데 바깥 주소에서 호출이 오면 네트워크 설정을 본다.
- 문서에 없는 경로가 200을 돌려주면 그 경로가 인증을 요구하는지부터 확인한다.

## 장애 시나리오와 대처

### 1. 목록에 없는 호스트에 보호 장치가 빠져 있다

- **현상**: 운영 API에는 비밀번호 재설정 토큰을 추측하지 못하게 속도 제한이 걸려 있다. 그런데 계정이 탈취된다.
- **보이는 형태**: 운영 호스트의 로그에는 이상이 없다. 같은 API를 돌리는 베타 호스트로 재설정 요청이 몰려 있다(실험 E4의 첫 묶음과 같은 모습).
- **원인**: OWASP API9의 시나리오 1이다. 속도 제한이 API 코드가 아니라 클라이언트와 공식 API 사이의 별도 구성요소에 있었고, 베타 호스트는 그 구성요소를 거치지 않았다. 연구자는 6자리 토큰을 무차별 대입으로 맞혔다.
- **대처**: 모든 호스트를 목록에 올리고 환경과 접근 대상을 적는다. 보호 장치를 현재 운영 버전만이 아니라 열려 있는 모든 버전에 건다. 목록에 없는 호스트가 답하는지를 주기적으로 견준다. 속도 제한 자체는 [14-rate-limit-and-quota-contracts](../14-rate-limit-and-quota-contracts/2-summary.md)에 있다.

### 2. lint 규칙을 한꺼번에 오류로 켜자 팀이 검사를 끈다

- **현상**: 스타일 가이드의 규칙 수십 개를 한 번에 `error`로 넣었다. 다음 날부터 PR이 모두 빨갛다.
- **보이는 형태**: 한 저장소에 위반이 수백 건이다. 며칠 뒤 저장소마다 묶음 전체를 끄는 설정이나 lint 단계를 건너뛰는 커밋이 생긴다.
- **원인**: 규칙을 더하면 어제 통과하던 문서가 오늘 실패한다. 이미 공개된 경로와 필드는 이름을 바꿀 수 없어서 고칠 방법이 없는 위반이 섞여 있다.
- **대처**: 경고로 넣고 건수를 본 뒤 올린다. 고칠 수 없는 자리는 그 자리에만 예외를 적는다(실험 E1). 새 규칙은 `recommended: false`로 내어 원하는 팀부터 쓰게 한다.

### 3. 검사는 통과했는데 클라이언트의 계산이 틀린다

- **현상**: 파괴적 변경 검사를 통과한 배포 뒤에 파트너의 정산 금액이 100배 다르다.
- **보이는 형태**: 요청은 모두 200이고 스키마 검증도 통과한다. 명세의 diff에는 설명 한 줄만 바뀌어 있다.
- **원인**: 필드의 타입과 이름은 그대로이고 뜻(단위)만 바뀌었다. 두 판의 구조를 견주는 도구에는 보이지 않는다(실험 E2의 둘째 실행). AIP-180이 말한 의미 호환이 깨진 것이다.
- **대처**: 뜻이 바뀌면 새 이름의 필드를 더한다(07의 장애 2). 단위는 필드 이름이나 타입에 드러나게 한다. 소비자의 계약 테스트에는 타입만이 아니라 값의 규칙을 적는다([testing/13](../../testing/13-contract-testing/2-summary.md)의 장애 3).

### 4. 예외 하나가 선례가 되어 퍼진다

- **현상**: 새 API 여럿이 같은 방식으로 규칙을 어긴다. 리뷰에서 지적하면 "기존 API도 이렇게 돼 있다"는 답이 온다.
- **보이는 형태**: lint의 예외 목록이 달마다 길어진다. 예외마다 까닭이 적혀 있지 않다.
- **원인**: 새 API는 기존 API의 설계를 따라 한다. 처음의 예외에 "이것은 따라 하지 말 것"이라는 표시가 없었다(AIP-200이 막으려는 것).
- **대처**: 예외에 까닭과 날짜를 적고, 예외는 파일 전체가 아니라 그 자리에만 건다. 예외의 수를 지표로 보고 늘어나면 규칙이 틀렸는지 예외를 쉽게 내주는지 본다.

### 5. 사고가 났는데 그 API의 주인을 찾지 못한다

- **현상**: 취약점 공지가 나왔고 해당 라이브러리를 쓰는 API를 찾아 패치해야 한다. 어느 팀의 것인지 모르는 API가 남는다.
- **보이는 형태**: 목록의 주인 칸이 비어 있거나 없어진 팀의 이름이다(실험 E4의 마지막 묶음). 명세의 연락처는 퇴사한 사람이다.
- **원인**: 주인을 적는 칸이 선택이었거나, 조직이 바뀔 때 목록을 고치지 않았다.
- **대처**: 주인을 필수로 두고 lint로 강제한다. 주인의 값은 사람이 아니라 팀으로 적는다. 조직 개편의 차례에 목록의 주인 바꾸기를 넣는다. 패치 알림을 받을 사람의 목록이 낡아 패치할 대상을 놓친 사례는 [security/30-security-incidents](../../security/30-security-incidents/2-summary.md)의 Equifax 2017에 있다.

## 핵심 문장

- 거버넌스의 장치는 세 자리에 선다. 명세 하나를 보는 lint, 명세 둘을 보는 파괴적 변경 검사, 명세 밖을 보는 목록과 트래픽의 견주기다. 앞의 것이 뒤의 것을 대신하지 못한다.
- 스타일 가이드의 규칙 가운데 기계가 볼 수 있는 것은 lint로 옮기고, 사람의 리뷰에는 설계 판단만 남긴다. 예외는 까닭과 함께 그 자리에만 적는다.
- lint의 경고는 빌드를 막지 않는다. 규칙은 경고로 넣어 건수를 본 뒤 오류로 올린다. 규칙을 더하는 일도 모든 팀에게는 파괴적 변경이다.
- 파괴적 변경 검사는 옛 명세를 믿던 클라이언트가 멈출 변경을 병합 전에 잡는다. 구조가 그대로인 뜻의 변경과, 폐기 날짜에 남은 호출자는 보지 못한다.
- API 목록은 호스트마다 주인 · 환경 · 대상 · 버전 · 폐기 계획을 적은 것이다(OWASP API9). 팀이 적은 목록만으로는 적지 않은 API를 알 수 없어서 관측한 트래픽과 견준다.
- 명세가 없는 API는 어떤 검사도 지나가지 않는다. 그래서 차례는 목록이 먼저다.

## 관련 주제·근거

- 선행
  - [07-versioning-and-compatibility](../07-versioning-and-compatibility/2-summary.md) — 변경 분류표 · 폐기 수명주기(`Deprecation` · `Sunset`).
  - [21-api-documentation-openapi](../21-api-documentation-openapi/2-summary.md) — 명세 우선 · 명세와 구현의 대조.
- 후속·연결
  - [28-api-symptom-index](../28-api-symptom-index/2-summary.md) · [29-api-incidents](../29-api-incidents/2-summary.md) — 증상에서 원인으로 · 사례.
  - [08-schema-and-serialization](../08-schema-and-serialization/2-summary.md) — Protobuf의 와이어 호환 규칙.
  - [19-api-gateway-and-bff](../19-api-gateway-and-bff/2-summary.md) — 요청이 지나가는 자리 · 경로 맞추기.
  - [14-rate-limit-and-quota-contracts](../14-rate-limit-and-quota-contracts/2-summary.md) — 장애 1의 속도 제한.
  - [testing/13-contract-testing](../../testing/13-contract-testing/2-summary.md) — 소비자의 기대를 적는 계약 · 의미 변경의 한계.
  - [data-engineering/09-data-contracts-and-schema-registry](../../data-engineering/09-data-contracts-and-schema-registry/2-summary.md) — 이벤트 스키마의 호환성 검사.
  - [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) · [engineering-practice/14-quality-standards](../../engineering-practice/14-quality-standards/2-summary.md) · [engineering-practice/05-code-review](../../engineering-practice/05-code-review/2-summary.md) — 파이프라인 · 품질 게이트 · 리뷰.
  - [security/30-security-incidents](../../security/30-security-incidents/2-summary.md) — 낡은 목록 때문에 패치를 놓친 사고.
  - [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md) · [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md) · [data-structure/09-trie](../../data-structure/09-trie/2-summary.md) — 트리 순회 · 해시 표 · 경로 맞추기.
- 근거 — OWASP · IETF · OpenAPI
  - OWASP API Security Top 10 2023, API9:2023 Improper Inventory Management — 사각지대의 조건 · 시나리오 1 · 예방책 <https://owasp.org/API-Security/editions/2023/en/0xa9-improper-inventory-management/>(저장소의 원문으로 읽음. 2027-01-01 기준 저장소의 판은 2019와 2023 둘이다)
  - RFC 9727 "api-catalog: A Well-Known URI and Link Relation to Help Discovery of APIs"(2025-06) §2 · §4.1 · §4.2 · §5.4 · §8 · 부록 A.1 <https://www.rfc-editor.org/rfc/rfc9727>
  - RFC 8631 "Link Relation Types for Web Services" §4 — `service-doc` · `service-desc` · `service-meta` <https://www.rfc-editor.org/rfc/rfc8631#section-4>
  - OpenAPI Specification 3.1.1 — Operation Object의 `deprecated`("Consumers SHOULD refrain from usage of the declared operation") · Specification Extensions(`x-`) <https://spec.openapis.org/oas/v3.1.1.html>(21과 같은 판으로 읽었다. 2027-01-01 기준 최신 판은 3.2.1이다)
- 근거 — 스타일 가이드
  - Google AIP-1 "AIP Purpose and Guidelines" — 지침과 리뷰의 근거 · 상태 · 승인자 둘 <https://google.aip.dev/1>
  - Google AIP-180 "Backwards compatibility" — 소스 · 와이어 · 의미 호환 <https://google.aip.dev/180>
  - Google AIP-200 "Precedent" — `aip.dev/not-precedent` 주석 <https://google.aip.dev/200>
  - Zalando RESTful API Guidelines — "MUST follow API first principle" · "MUST contain API meta information" · "MUST provide API identifiers" · "MUST provide API audience" · "MUST publish OpenAPI specification for APIs" · "MUST monitor usage of deprecated API scheduled for sunset" <https://opensource.zalando.com/restful-api-guidelines/>
- 근거 — 도구의 문서(2027-01-01에 받은 판)
  - Spectral — "Create a Ruleset" · "Rules"(`given` · `then` · `severity`의 기본값 · `recommended`) · "Overrides" · "Recommended or All" · CLI(`--fail-severity`) <https://github.com/stoplightio/spectral/tree/develop/docs>. 최신 판은 6.17.1(2026-11-06)이고 Node 22 이상이 필요해, 실험은 Node 18에서 도는 6.15.0으로 했다.
  - oasdiff — "Breaking Changes and Changelog"(등급 · `--fail-on` · 입력) · "How oasdiff Decides What Is Breaking" · "Deprecating APIs, Parameters and Properties"(`x-sunset`) · "API Stability Levels" · "Ignoring Specific Breaking Changes" <https://github.com/oasdiff/oasdiff/tree/main/docs>
  - Buf — "Detecting breaking changes"(네 묶음 · 기본값 `FILE`) <https://buf.build/docs/breaking/> · "Linting Protobuf files"(다섯 묶음 · 기본값 `STANDARD`) <https://buf.build/docs/lint/>
  - Google api-linter — README(버저닝) · "Configuration"(규칙 끄기) <https://github.com/googleapis/api-linter>
  - Backstage "Descriptor Format of Catalog Entities" — Kind: API의 `spec.type` · `spec.lifecycle` · `spec.owner` · `spec.definition` <https://backstage.io/docs/features/software-catalog/descriptor-format#kind-api>(저장소의 원문으로 읽음)
- 실험 목록
  - E1: OpenAPI 3.1 문서 하나를 내장 묶음 · 조직 묶음 · 한 자리에 예외를 건 묶음 · 그것을 다시 `extends`한 묶음으로 lint — Spectral CLI 6.15.0, Node v18.19.1, Linux(2027-01-01).
  - E2: 옛 명세와 새 명세의 파괴적 변경 넷 · 뜻만 바꾼 판 · 폐기 표시에 따른 삭제 셋 — oasdiff 1.47.0(공식 배포 바이너리), Linux(2027-01-01).
  - E3: `.proto`의 이름 변경과 타입 변경(`string` → `int64`, 따로 `int32` → `int64`)을 `FILE` · `PACKAGE` · `WIRE_JSON` · `WIRE`로 — buf 1.76.0(공식 배포 바이너리), Linux(2027-01-01).
  - E4: 목록의 연산 여섯과 접근 로그 열 줄의 견주기 — `inventory.mjs`, Node v18.19.1, 표준 라이브러리만, 2회 같은 출력(2027-01-01). 목록과 로그의 값은 예시다.
  - 돌리지 않은 것: 적용 2절의 명령을 넣은 CI 작업(git 참조를 준 `oasdiff`만 로컬 저장소에서 확인), Zally · api-linter · Backstage, RFC 9727의 목록을 내놓는 서버. 문서의 서술만 옮겼다.
