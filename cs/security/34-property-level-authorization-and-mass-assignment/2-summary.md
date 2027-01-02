# security/34-property-level-authorization-and-mass-assignment — 필드 수준 인가와 대량 할당: 과다 노출·대량 할당·요청 모델과 응답 모델 나누기 — 정리 (힌트)

## 해결하는 문제

[15-access-control-models](../15-access-control-models/2-summary.md)는 인가를 두 층에서 물었다. 이 사용자가 이 엔드포인트를 불러도 되는가(기능 수준), 이 객체에 손대도 되는가(객체 수준).\
이 글은 그다음 층을 다룬다. 객체는 봐도 되고 고쳐도 되는 사용자에게, 그 객체의 **어느 필드까지** 보여 주고 고치게 할 것인가.\
[software-design/43-data-across-boundaries](../../software-design/43-data-across-boundaries/2-summary.md)는 요청 모델 · 도메인 모델 · 응답 모델을 나누는 까닭을 설계 쪽에서 다뤘다. 여기서는 그 나눔이 인가의 장치가 되는 까닭과, 나누지 않았을 때 생기는 두 가지 사고를 본다.\
뒤로는 내보내도 되는 값을 고르는 [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md)과 식별자를 다루는 [16-identifiers-and-enumeration](../16-identifiers-and-enumeration/2-summary.md)으로 이어진다.

객체 수준 인가를 통과한 요청에서도 두 방향으로 필드가 샌다.

```text
  GET /users/7            (로그인한 bob이 alice의 프로필을 본다 — 프로필 보기는 허용된 기능이다)
    응답  {"id":7,"displayName":"alice","email":"…","phone":"…","passwordHash":"…","role":"USER"}
                                        └────────── bob이 봐서는 안 되는 필드 ──────────┘   읽기 쪽

  PATCH /users/me         (alice가 자기 프로필을 고친다 — 자기 객체라 객체 수준 인가는 통과한다)
    본문  {"displayName":"al","role":"ADMIN","creditBalance":99999}
                              └──── alice가 고쳐서는 안 되는 필드 ────┘                     쓰기 쪽
```

- *필드 수준 인가*: 객체에 접근해도 되는 사용자에게 그 객체의 속성(필드)마다 읽기와 쓰기를 따로 판정하는 일. OWASP API Security Top 10 2023은 이것이 빠진 것을 API3 "Broken Object Property Level Authorization"으로 부르고, 사용자가 "the specific object properties they are trying to access"에 접근할 수 있는지 검증해야 한다고 적는다.
- *과다 노출(excessive data exposure)*: 읽기 쪽의 실패. 엔드포인트가 사용자가 읽어서는 안 되는 민감한 속성까지 응답에 싣는다.
- *대량 할당(mass assignment)*: 쓰기 쪽의 실패. 요청에 실려 온 이름과 값을 객체의 속성에 한꺼번에 채우면서, 어느 속성을 고쳐도 되는지 통제하지 않는다. CWE-915의 정의는 여러 속성을 초기화하거나 갱신하라는 입력을 받으면서 "it does not properly control which attributes can be modified"다.
  - 흔한 오해: 대량 할당은 Rails의 용어일 뿐이다 → CWE-915에 따르면 "Mass assignment"는 Rails의 기능 이름이고, Spring MVC와 ASP.NET MVC에서는 같은 것을 "Autobinding"이라 부른다. ASP.NET Core 문서는 "over-posting"이라 한다.

쉬운 예: 병원의 접수 창구.\
환자 본인은 자기 차트를 볼 수 있다. 그렇다고 차트에 붙은 의사의 내부 메모까지 복사해 주지는 않는다(읽기).\
환자가 주소 변경 서류를 낸다. 직원이 서류에 적힌 칸을 차트에 그대로 옮겨 적는데, 환자가 서류 맨 아래에 "진료비 미납액: 0원"이라는 줄을 덧붙여 냈다(쓰기).\
차트를 볼 수 있는 사람인가와 차트의 어느 칸까지인가는 다른 질문이다.

똑같은 구조다. 실무 예:

- 댓글 목록 API가 댓글 작성자의 `User` 객체를 통째로 직렬화한다. 화면은 이름만 그리지만 응답에는 이메일과 전화번호가 있다(OWASP API3:2019 시나리오 1의 꼴).
- 프로필 수정 API가 요청 본문을 회원 엔티티에 그대로 바인딩한다. 본문에 `credit_balance`를 더해 보내면 결제 없이 잔액이 늘어난다(OWASP API6:2019 시나리오 1).

## 동작·원리

### 1. 판정의 세 층 — 기능 · 객체 · 필드

```text
  요청 ──> [기능 수준]  이 엔드포인트를 불러도 되나?             아니면 403        (15번, BFLA)
              │
              ▼
           [객체 수준]  이 ID의 객체에 손대도 되나?              아니면 404 · 403  (15번, BOLA)
              │
              ▼
           [필드 수준]  이 객체의 이 필드를 읽어도 · 써도 되나?    읽기: 응답에서 뺀다
                                                              쓰기: 거절하거나 받지 않는다
```

- 앞의 두 층은 요청을 통째로 통과시키거나 막는다. 셋째 층은 통과한 요청의 **안쪽**을 자른다. 그래서 앞의 두 층을 다 갖춘 API에도 셋째 층은 따로 있어야 한다.
- 15번의 권한 행렬로 말하면 열이 "객체"에서 "객체의 필드"로 한 번 더 쪼개진다. 같은 주문이라도 `배송지`는 주인이 읽고 쓰고, `결제 상태`는 주인이 읽기만 하고, `내부 메모`는 직원만 읽는다.
- OWASP API Security Top 10 2023은 2019년판의 API3 Excessive Data Exposure와 API6 Mass Assignment를 하나로 합쳤다. 릴리스 노트가 든 까닭은 둘의 공통된 뿌리가 "object property level authorization validation failures"라는 것이다.
- 같은 문서의 평가는 악용 난이도 Easy · 확산도 Common · 탐지 난이도 Easy · 기술 영향 Moderate다. 영향은 정보 노출에서 그치지 않고, 조건에 따라 권한 상승이나 계정 탈취로 이어질 수 있다고 적는다.
- 다른 분류에서는 둘이 흩어져 있다. OWASP Top 10:2025에서 CWE-200 · CWE-201(민감한 정보의 노출)은 A01 Broken Access Control에, CWE-915는 A08 Software or Data Integrity Failures에 들어 있다.

### 2. 과다 노출 — 직렬화기는 가진 것을 전부 내보낸다

- 응답을 만드는 가장 짧은 코드는 객체를 직렬화기에 넘기는 것이다. 직렬화기는 그 객체가 **가진** 속성을 내보낸다. 이 요청을 보낸 사람이 무엇을 봐도 되는지는 모른다.
- OWASP API3:2019는 이 실패를 이렇게 적는다. "The API returns sensitive data to the client by design. This data is usually filtered on the client side before being presented to the user."
- 화면에 그리지 않았다는 것은 통제가 아니다. 응답은 사용자의 기기에 도착했고, 브라우저의 개발자 도구나 프록시로 그대로 읽힌다. 같은 문서의 예방 첫 줄이 "Never rely on the client side to filter sensitive data"다.
- 민감한지는 **보는 사람에 따라** 달라진다. 전화번호는 본인에게는 정상 응답이고 남에게는 유출이다. 그래서 "이 필드는 민감하다"는 표시 하나로는 모자라고, 필드마다 "누구부터 읽는가"가 있어야 한다.
- CWE-213은 이 차이를 정책의 충돌로 정의한다. 개발자의 정책으로는 의도된 기능인데, 그 정보가 사용자나 관리자 같은 다른 이해관계자의 정책으로는 민감한 정보인 경우다.
- 자동 도구로 잡기 어렵다. API3:2019는 정상 데이터와 내보내면 안 되는 데이터를 가르려면 애플리케이션을 깊이 알아야 해서 도구가 보통 이것을 찾지 못한다고 적는다. 2023년판은 탐지 난이도를 Easy로 적고, 응답을 들여다보는 것만으로 민감한 정보를 알아볼 수 있다고 적는다. 두 말은 보는 쪽이 다르다 — 무엇이 민감한지 모르는 도구에게는 어렵고, 응답을 읽는 사람(공격자)에게는 쉽다.
- 엔티티를 그대로 직렬화했을 때의 다른 문제(지연 로딩 예외 · 무한 재귀)와 비밀번호 해시가 나가는 실험은 [software-design/43](../../software-design/43-data-across-boundaries/2-summary.md)에 있다. 이 글은 "누가 보느냐에 따라 달라지는 필드"를 본다.

### 3. 대량 할당 — 바인더는 이름이 맞는 것을 전부 채운다

- 요청을 객체로 바꾸는 가장 짧은 코드는 프레임워크의 바인더에 대상 객체를 넘기는 것이다. 바인더는 요청에 실려 온 **이름**을 객체의 속성 이름과 맞춰 값을 채운다. 폼에 그 칸이 있었는지는 보지 않는다.
  - *바인딩(data binding)*: 요청의 파라미터나 본문을 프로그램의 객체로 옮겨 채우는 일. Spring에서는 폼 · 쿼리 파라미터를 `DataBinder`가, JSON 본문을 Jackson이 맡는다.
- 화면의 폼은 서버가 받는 것의 목록이 아니다. 요청은 사용자가 직접 만들 수 있고, 폼에 없던 파라미터를 더해 보내는 데에 도구가 필요하지도 않다.
- 속성 이름은 비밀이 아니다. OWASP Mass Assignment Cheat Sheet는 "Field names may be guessed or discovered; source-code access is not required"라고 적는다. 읽기 응답에 그 이름이 실려 나오는 일이 흔하고(과다 노출이 대량 할당의 길잡이가 된다), API3:2023은 숨은 속성을 찾는 데 퍼징이 쓰인다고 적는다.
- OWASP API6:2019는 고쳐지면 안 되는 속성을 세 갈래로 든다.

| 갈래 | 예 | 누가 정하는 값인가 |
|---|---|---|
| 권한에 관한 속성 | `user.is_admin` · `user.is_vip` | 관리자 |
| 절차에 달린 속성 | `user.cash` | 결제 확인이 끝난 뒤의 내부 코드 |
| 내부 속성 | `article.created_time` | 애플리케이션 |

- 대상이 꼭 권한 필드일 필요도 없다. API3:2023의 시나리오 3은 차단된 영상의 설명을 고치는 요청에 `"blocked": false`를 더해 차단을 푸는 예다. 시나리오 2는 예약 승인 요청에 `total_stay_price`를 더해 손님에게 청구되는 금액을 바꾼다.
- 고친 값이 응답에 돌아오지 않아도 성립한다. API3:2023은 그럴 때 "Side-effect analysis"가 필요할 수 있다고 적는다 — 값을 보낸 뒤 동작이 달라졌는지로 확인한다.
- 오래된 문제다. 2012년 3월 GitHub에서 한 사용자가 공개 키를 갱신하는 폼의 취약점으로 자기 공개 키를 `rails` 조직에 더했다. GitHub의 공지는 근본 원인을 "a failure to properly check incoming form parameters, a problem known as the mass-assignment vulnerability"라고 적었다.
- Rails는 4.0에서 기본을 뒤집었다. 릴리스 노트는 Rails 3의 대량 할당 보호가 폐기됐고 strong parameters를 쓰라고 적는다. 지금의 가이드에 따르면 파라미터는 명시적으로 허용하기 전에는 대량 할당에 쓸 수 없고, 허용하지 않은 채 넘기면 `ActiveModel::ForbiddenAttributesError`가 난다.

### 4. 공통된 뿌리 — 주고받는 모양을 객체가 정한다

```text
  읽기   객체 ──직렬화기──> 응답        객체가 가진 필드가 전부 나간다
  쓰기   요청 ──바인더────> 객체        객체가 가진 필드가 전부 받는다

  두 경우 모두 "어떤 필드가 경계를 넘는가"를 정한 것은 코드가 아니라 객체의 모양이다.
  객체에 필드를 하나 더하면 응답과 입력이 함께 넓어진다. 아무도 그렇게 정하지 않았는데도.
```

- 뿌리는 일반 기능에 맡긴 것이다. API3:2023의 예방 항목은 `to_json()` · `to_string()` 같은 "generic methods"를 피하고 내보낼 속성을 골라 담으라고 적고, 입력을 내부 객체에 자동으로 바인딩하는 기능도 될 수 있으면 피하라고 적는다.
- 고치는 방향은 둘이다. 넘어가면 안 되는 것을 적는 *차단 목록*(denylist · blocklist)과 넘어가도 되는 것을 적는 *허용 목록*(allowlist)이다.
- 차단 목록은 **새 필드에 열려 있다**. 필드를 더한 사람이 목록도 고쳐야 하는데, 잊어도 컴파일은 되고 응답의 필드 전체를 견주는 테스트(적용 4)가 없으면 테스트도 통과한다. Cheat Sheet는 "a new or overlooked sensitive field remains bindable"이라고 적고, CWE-915의 완화책은 "If possible, prefer allowlists over denylists"다.
- 허용 목록은 새 필드에 닫혀 있다. 잊으면 그 필드가 응답에 나오지 않거나 입력을 받지 않는다. 기능이 안 되는 쪽으로 틀리므로 곧 드러난다. [01-security-principles](../01-security-principles/2-summary.md)의 fail-safe 기본값을 필드에 적용한 것이다.
- Spring Framework는 이 판단을 API에 반영했다. `DataBinder`의 `setDisallowedFields`는 7.1에서 폐기 예정이 됐고, 문서는 까닭을 "it is fragile and easy to get out of sync with the actual properties over time"이라고 적는다.
- 프레임워크의 기본값도 믿을 근거가 못 된다. 기본값은 판이 바뀌면 달라진다(아래 실험의 Jackson 2와 3). OWASP Authorization Cheat Sheet는 프레임워크의 기본값에 기대기보다 명시적으로 설정하라고 권하고, 까닭으로 서드파티 코드의 기본값이 개발자가 모르는 사이에 바뀔 수 있다는 것을 든다.

### 실험: 같은 계정을 세 방법으로 내보낸다

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · JDK 21.0.5 temurin · jackson-databind 3.1.9와 2.21.9, 2027-01-01 — 계정 객체에 `@JsonView`로 `Public` · `Owner` · `Admin` 세 단계를 붙이고, 나중에 더한 필드 `internalNote`에는 표시를 붙이지 않았다. 마지막 줄은 같은 클래스를 Jackson 2.21.9의 기본 `ObjectMapper`로 내보낸 것이다)

```text
--- (1) 엔티티를 그대로
{"creditBalance":10,"displayName":"alice","email":"alice@example.com","id":7,"internalNote":"chargeback 2 times","passwordHash":"$2a$10$abcdefgh","phone":"010-0000-0000","role":"USER"}
--- (2) @JsonView 로 보는 사람마다
Public : {"displayName":"alice","id":7}
Owner  : {"creditBalance":10,"displayName":"alice","email":"alice@example.com","id":7,"phone":"010-0000-0000"}
Admin  : {"creditBalance":10,"displayName":"alice","email":"alice@example.com","id":7,"passwordHash":"$2a$10$abcdefgh","phone":"010-0000-0000","role":"USER"}
--- (3) 보는 사람마다의 응답 모델
남     : {"id":7,"displayName":"alice"}
본인   : {"id":7,"displayName":"alice","email":"alice@example.com","phone":"010-0000-0000","creditBalance":10}
--- Jackson 2.21.9 기본값
Public : {"id":7,"displayName":"alice","internalNote":"chargeback 2 times"}
```

- 관찰 1: 엔티티를 그대로 내보내면 여덟 필드가 전부 나갔다. 누가 요청했는지는 결과에 영향을 주지 못한다.
- 관찰 2: 뷰는 한 객체에서 보는 사람마다 다른 부분집합을 냈다. 다만 관리자 뷰에는 `passwordHash`까지 실렸다 — 뷰 단계를 "더 높은 단계는 아래 단계를 전부 포함한다"로 짜면 누구에게도 내보내면 안 되는 필드가 맨 위 단계로 쓸려 들어간다.
- 관찰 3: 표시를 잊은 `internalNote`는 Jackson 3.1.9에서는 어느 뷰에도 나오지 않았고, Jackson 2.21.9에서는 가장 낮은 `Public` 뷰에 나왔다. `MapperFeature.DEFAULT_VIEW_INCLUSION`의 기본값이 2.x에서는 켜짐(표시 없는 속성을 포함 — 문서의 말로 "opt-out")이고 3.0부터 꺼짐("opt-in")이기 때문이다. 같은 코드가 라이브러리의 판에 따라 차단 목록도 되고 허용 목록도 된다.
- 관찰 4: 응답 모델은 생성자에 적은 필드만 냈다. 엔티티에 필드를 더해도 이 출력은 바뀌지 않는다.

### 실험: 같은 본문을 세 방법으로 받는다

(실험, 같은 환경, 2027-01-01 — 프로필 수정 요청의 본문에 `role`과 `creditBalance`를 더해 보냈다. 요청 모델은 `record UpdateProfileRequest(String displayName, String phone)`이다. 마지막 줄은 같은 요청 모델을 Jackson 2.21.9의 기본 `ObjectMapper`로 읽은 것이다)

```text
요청 본문: {"displayName":"mallory","role":"ADMIN","creditBalance":99999}
--- (1) 본문을 엔티티에 바로 덮어씀
전: displayName=alice phone=010-0000-0000 role=USER creditBalance=10
후: displayName=mallory phone=010-0000-0000 role=ADMIN creditBalance=99999
--- (2) 요청 모델(displayName · phone)로 받아 손으로 옮김
읽힌 것: UpdateProfileRequest[displayName=mallory, phone=null]
후: displayName=mallory phone=010-0000-0000 role=USER creditBalance=10
--- (3) 같은 요청 모델 + FAIL_ON_UNKNOWN_PROPERTIES
UnrecognizedPropertyException: Unrecognized property "role" (class UpdateProfileRequest), not marked as ignorable (2 known properties: "displayName", "phone")
--- Jackson 2.21.9 기본값
UnrecognizedPropertyException: Unrecognized field "role" (class UpdateProfileRequest), not marked as ignorable (2 known properties: "displayName", "phone")
```

- 관찰 1: 엔티티에 바로 덮어쓰면(`readerForUpdating`) 본문의 세 필드가 전부 들어갔다. 일반 사용자의 요청 한 번으로 역할과 잔액이 바뀌었다.
- 관찰 2: 요청 모델은 자기가 가진 두 필드만 읽었다. `role`과 `creditBalance`가 들어갈 자리가 없다.
- 관찰 3: Jackson 3.1.9의 기본값은 모르는 필드를 **조용히 버린다**. 공격 시도는 실패하지만 서버에는 흔적이 남지 않는다. `FAIL_ON_UNKNOWN_PROPERTIES`를 켜면 예외가 나고 메시지에 필드 이름이 실린다. 이 기능의 기본값도 2.x에서는 켜짐이고 3.0부터 꺼짐이다.
- 같은 환경에서 엔티티의 필드에 `@JsonProperty(access = READ_ONLY)`를 붙여 덮어쓰는 것도 돌려 봤다. 표시를 붙인 `role`은 그대로였고 표시를 잊은 `creditBalance`는 99999가 됐다. 막을 필드에만 붙이는 표시는 차단 목록이다.

### 실험: 폼 파라미터를 Spring `DataBinder`로 받는다

(실험, 같은 환경 · spring-context 7.1.1, 2027-01-01 — 파라미터 넷을 도메인 객체 `Member`(속성 `displayName` · `phone` · `role` · `creditBalance` · `plan.tier`)에 바인딩했다. 웹 요청 없이 `DataBinder`를 직접 불렀고, 줄 끝은 `BindingResult.getSuppressedFields()`다)

```text
파라미터: {displayName=mallory, role=ADMIN, creditBalance=99999, plan.tier=ENTERPRISE}
--- (1) 도메인 객체에 그대로 바인딩
  displayName=mallory role=ADMIN creditBalance=99999 plan.tier=ENTERPRISE   막힌 필드=
--- (2) setDisallowedFields("role")
  displayName=mallory role=USER creditBalance=99999 plan.tier=ENTERPRISE   막힌 필드=role
--- (3) setAllowedFields("displayName", "phone")
  displayName=mallory role=USER creditBalance=10 plan.tier=FREE   막힌 필드=role,plan.tier,creditBalance
--- (4) setDeclarativeBinding(true) · allowedFields 없음
  displayName=alice role=USER creditBalance=10 plan.tier=FREE   막힌 필드=
--- (5) 생성자 바인딩 — record ProfileForm(displayName, phone)
  ProfileForm[displayName=mallory, phone=null]
```

- 관찰 1: 기본 설정은 세터가 있는 속성을 전부 채웠다. `plan.tier`처럼 점으로 이은 **중첩 경로**도 따라 들어가 안쪽 객체의 속성을 바꿨다. `setAllowedFields`의 문서가 적는 기본값이 "Default is all fields"다.
- 관찰 2: 차단 목록에 `role` 하나를 적으면 `role`만 막혔다. 적지 않은 `creditBalance`와 `plan.tier`는 그대로 바뀌었다.
- 관찰 3: 허용 목록은 적은 둘만 통과시키고 나머지 셋을 막았다. 막힌 필드의 이름은 `getSuppressedFields()`로 읽을 수 있다 — 로그와 경보의 재료다.
- 관찰 4: `declarativeBinding`을 켜고 허용 목록을 주지 않으면 세터 바인딩이 아예 일어나지 않았다(Spring Framework 6.1부터, 기본값은 꺼짐). 생성자 바인딩은 생성자의 인자 둘만 가져갔다.

### 5. 요청 모델과 응답 모델 나누기 — 모델이 허용 목록이 된다

- 허용 목록을 가장 단단하게 만드는 방법은 목록을 **타입으로** 쓰는 것이다. 이 요청이 받는 필드만 가진 요청 모델, 이 응답이 내보내는 필드만 가진 응답 모델을 따로 둔다. 필드가 모델에 없으면 넘어갈 자리가 없다.
  - *요청 모델 · 응답 모델*: 경계를 넘는 데이터의 모양만 담은 객체(DTO). 정의와 도메인 모델 · 영속 모델과의 관계는 [software-design/43](../../software-design/43-data-across-boundaries/2-summary.md)의 1절.
- Spring Framework의 "Model Design" 절이 권하는 차례가 이것이다. 첫째는 생성자로 묶이는 불변 객체(레코드)이고 — "a constructor naturally constrains binding to expected inputs" — 둘째는 기대한 입력만 담도록 따로 설계한 객체다. JPA 엔티티 같은 도메인 객체는 기대한 입력보다 속성이 많을 수 있어 "generally not safe for web binding"이고, 꼭 써야 하면 `allowedFields`를 선언하라고 적는다.
- ASP.NET Core 문서도 같은 처방이다. 입력과 출력을 모델의 부분집합(DTO)으로 제한하는 까닭으로 over-posting을 막는 것과 클라이언트가 보면 안 되는 속성을 숨기는 것을 든다.
- 모델은 **용도마다** 따로 둔다. 가입 요청과 프로필 수정 요청이 받는 필드가 다르고, 본인에게 주는 응답과 남에게 주는 응답이 다르다. 하나를 여러 곳에 돌려 쓰기 시작하면 가장 넓은 쓰임에 맞춰 필드가 늘고, 좁은 쓰임에서는 다시 과다 노출과 대량 할당이 된다.
- 값을 치르는 곳은 매핑 코드다. 모델이 늘면 옮겨 담는 코드도 는다. 필드를 더할 때 한 곳을 빠뜨리는 문제와 그것을 컴파일 오류로 드러내는 방법(생성자식 매핑)은 [software-design/43](../../software-design/43-data-across-boundaries/2-summary.md)의 5절에 있다.
- 모델을 나눠도 대신하지 못하는 것이 둘 있다.
  - 객체 수준 인가. Cheat Sheet는 DTO와 허용 목록이 쓸 수 있는 속성을 제한할 뿐 "they do not replace authorization for the requested object and operation"이라고 적는다. `UpdateProfileRequest`가 아무리 좁아도 남의 프로필에 적용하면 15번의 IDOR다.
  - 값의 검증. 요청 모델에 있는 필드라도 값의 범위와 상태 전이는 따로 본다. `status`를 고칠 수 있는 사용자라도 `PAID`로는 바꿀 수 없어야 한다.

### 6. 필드마다 다른 규칙 — 누가 읽고 누가 쓰나

- 모델을 나누는 것만으로 끝나지 않는 경우가 있다. 같은 엔드포인트가 **호출한 사람에 따라** 다른 필드를 다뤄야 할 때다. 본인은 전화번호를 읽고, 남은 못 읽고, 관리자는 역할까지 고친다.
- 방법은 둘이고 맞바꿈이 있다.

| 방법 | 얻는 것 | 치르는 것 |
|---|---|---|
| 보는 사람마다 모델을 따로 둔다(`PublicProfile` · `OwnerProfile`) | 타입이 목록이다. 어떤 필드가 나가는지 한눈에 보인다 | 조합이 늘면 모델과 매핑이 는다 |
| 필드마다 규칙을 표로 두고 실행할 때 거른다 | 조합이 많아도 표 하나다. 규칙을 한곳에서 읽는다 | 표에 없는 필드를 어떻게 다룰지가 코드에 달린다(기본 거부로 짜야 한다) |

- 어느 쪽이든 판정은 15번의 결정 지점(PDP)에 묻는 것과 같은 질문이다. 인자에 필드 이름이 하나 더 붙을 뿐이다 — (주체, 동작, 객체, **필드**).
- 쓰기 쪽에서는 하나를 더 정해야 한다. 고치면 안 되는 필드가 본문에 있을 때 **무시할 것인가 거절할 것인가**.
  - 무시하면 옛 클라이언트와 관대한 클라이언트가 깨지지 않는다. 읽은 객체를 고쳐서 통째로 되돌려 보내는 클라이언트는 읽기 전용 필드도 함께 보내기 때문이다. 대신 시도가 조용히 묻히고, 클라이언트는 고쳐진 줄 안다.
  - 거절하면 시도가 드러나고 클라이언트의 버그도 일찍 잡힌다. 대신 위와 같은 클라이언트가 400이나 403을 받는다.
  - JSON Schema는 둘 다 허용한다. `readOnly`가 붙은 속성을 고치려는 시도는 소유한 쪽에서 "expected to be ignored or rejected"다. OpenAPI 3.1.1은 `readOnly`와 `writeOnly`가 주석(annotation)이라고 적는다 — 스키마에 적었다고 서버가 막아 주지는 않는다.
  - 서버가 받는 요청에서 모르는 필드를 거절하는 것은 [api-design/07-versioning-and-compatibility](../../api-design/07-versioning-and-compatibility/2-summary.md)의 관대한 읽기와 어긋나 보이지만 방향이 다르다. 그쪽은 응답을 받는 클라이언트의 이야기이고, 여기는 믿지 못하는 입력을 받는 서버의 이야기다.
- GraphQL에서는 클라이언트가 필드를 고르므로 이 층이 더 눈에 띈다. graphql.org의 Authorization 글은 인증이 끝난 뒤에도 요청에 든 필드마다 볼 수 있는 사용자인지 정해야 한다고 적고, 그 판정을 리졸버가 아니라 비즈니스 로직 계층에 두라고 권한다. 진입점마다 판정을 복사하면 어긋나기 때문이다. GraphQL의 실행 모델은 [api-design/17-graphql](../../api-design/17-graphql/2-summary.md).
- 바인딩이 닿는 속성은 개발자가 "필드"라고 생각한 것보다 넓을 수 있다. CVE-2022-22965(Spring4Shell, 2022-03-31 공지)는 요청 파라미터를 객체에 채우는 데이터 바인딩을 거쳐 원격 코드 실행에 이른 취약점이다. NVD의 CVSS 3.1 점수는 9.8이고 CISA의 악용 확인 목록에 2022-04-04에 올랐다. 공지가 준 임시 조치 가운데 하나가 `class.*` 같은 패턴을 `disallowedFields`에 넣는 것이었는데, 약 두 주 뒤(2022-04-13) 그 차단 목록의 패턴이 대소문자를 가린다는 CVE-2022-22968이 이어서 나왔다. 차단 목록으로 막기가 얼마나 어려운지를 프레임워크가 스스로 보여 준 예다.

## 쓰이는 자료구조·알고리즘

- **권한 행렬에 축 하나를 더한다**: [15-access-control-models](../15-access-control-models/2-summary.md)의 행렬은 (주체, 객체) → 동작이었다. 필드 수준에서는 (주체의 등급, 필드) → 읽기 · 쓰기가 된다. 필드 이름을 키로 한 해시 맵 조회 한 번이다([data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)).
- **허용 목록 = 집합**: 본문의 키 집합에서 허용 집합을 뺀 차집합이 비어 있는지 본다. 비어 있지 않으면 그 원소가 거절할 필드다.
- **속성 경로 = 트리의 경로**: `plan.tier` · `addresses[0].city`는 객체 그래프를 뿌리에서 내려가는 경로다. Spring의 허용 목록은 이 경로에 `*` 와일드카드를 쓴 단순 패턴 매칭을 한다(`"xxx*"` · `"*xxx"` · `"*xxx*"` · `"xxx*yyy"`). 웹 바인딩에서 세터 바인딩의 경로 깊이는 기본 5로 제한된다.
- **뷰의 포함 관계 = 반순서**: `Admin ⊇ Owner ⊇ Public`처럼 단계를 상속으로 잇는 것은 사슬 모양의 순서다. 첫 실험의 관찰 2처럼 "위 단계가 아래를 전부 포함한다"가 성립하지 않는 필드가 생기면 사슬로는 표현되지 않는다.

## 적용 — 풀어나가는 법

### 1. 순서

1. **필드를 분류한다.** 객체마다 필드를 적고 칸 둘을 채운다 — 누구부터 읽는가, 누가 쓰는가. "요청으로는 아무도 못 쓴다"(잔액 · 생성 시각 · 소유자)도 값이다. 무엇이 민감한지의 기준은 [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md)의 분류를 쓴다.
2. **엔티티를 경계에 내놓지 않는다.** 컨트롤러의 인자와 반환 타입에서 엔티티를 없애고 요청 모델 · 응답 모델로 바꾼다. 응답 모델은 엔티티에서 필드를 골라 담는 생성자로 만든다.
3. **보는 사람에 따라 달라지는 필드를 정한다.** 조합이 적으면 모델을 따로 두고, 많으면 필드 규칙표로 거른다(아래 2).
4. **고칠 수 없는 필드가 왔을 때의 동작을 정한다.** 무시와 거절 가운데 하나를 고르고 문서에 적는다. 무시를 골랐으면 버린 필드의 이름을 로그에 남긴다.
5. **테스트로 고정한다.** 응답의 키 목록과, 고치면 안 되는 필드를 실어 보낸 요청의 결과를 테스트에 적는다(아래 4).

### 2. 필드 규칙표와 판정 코드

보는 사람의 등급이 셋(남 · 본인 · 관리자)이고 필드마다 읽기와 쓰기의 최소 등급을 적은 표다. 표에 없는 필드는 아무도 읽지 못하고 쓰지 못한다.

```java
enum Who { OTHER, OWNER, ADMIN }
record Rule(Who read, Who write) {}          // write == null: 요청으로는 아무도 못 쓴다

static final Map<String, Rule> RULES = Map.of(
    "id",            new Rule(Who.OTHER, null),
    "displayName",   new Rule(Who.OTHER, Who.OWNER),
    "email",         new Rule(Who.OWNER, null),
    "phone",         new Rule(Who.OWNER, Who.OWNER),
    "creditBalance", new Rule(Who.OWNER, null),
    "role",          new Rule(Who.ADMIN, Who.ADMIN));

static boolean atLeast(Who who, Who need) { return need != null && who.compareTo(need) >= 0; }

static Map<String, Object> view(Who who, Map<String, Object> all) {            // 읽기: 걸러서 낸다
    Map<String, Object> out = new TreeMap<>();
    all.forEach((k, v) -> { Rule r = RULES.get(k); if (r != null && atLeast(who, r.read())) out.put(k, v); });
    return out;
}

static List<String> deniedWrites(Who who, Collection<String> fields) {         // 쓰기: 못 쓰는 필드를 모은다
    return fields.stream().filter(f -> { Rule r = RULES.get(f); return r == null || !atLeast(who, r.write()); }).sorted().toList();
}
```

(실험, 같은 환경 · jackson-databind 3.1.9, 2027-01-01 — 위 코드에 첫 실험의 계정과 본문 다섯을 넣었다. 판정이 비어 있지 않으면 403으로 답하는 것으로 했다)

```text
--- 읽기: 같은 객체를 보는 사람마다
OTHER {"displayName":"alice","id":7}
OWNER {"creditBalance":10,"displayName":"alice","email":"alice@example.com","id":7,"phone":"010-0000-0000"}
ADMIN {"creditBalance":10,"displayName":"alice","email":"alice@example.com","id":7,"phone":"010-0000-0000","role":"USER"}
--- 쓰기: 본문의 필드마다 판정
OWNER {"displayName":"al","phone":"010-1111-1111"}     -> 200
OWNER {"displayName":"al","role":"ADMIN"}              -> 403 고칠 수 없는 필드 [role]
ADMIN {"role":"ADMIN"}                                 -> 200
ADMIN {"creditBalance":99999}                          -> 403 고칠 수 없는 필드 [creditBalance]
OWNER {"displayName":"al","isVip":true}                -> 403 고칠 수 없는 필드 [isVip]
```

- 표에 없는 `passwordHash` · `internalNote`는 관리자에게도 나가지 않았다. 표가 허용 목록이기 때문이다.
- `creditBalance`는 관리자도 못 고친다. 등급이 높다고 모든 필드를 쓰는 것이 아니다 — 잔액은 결제 흐름의 코드만 바꾼다.
- `Who`를 정하는 것(이 요청자가 이 객체의 본인인가)은 이 코드 밖의 객체 수준 인가다. 등급을 요청의 헤더나 본문에서 읽으면 요청자가 자기 등급을 스스로 정하게 되어 이 표 전체가 쓸모없어진다.

### 3. Spring에서 받는 쪽을 좁힌다

```java
// JSON 본문: 요청 모델(레코드)로 받고 손으로 옮긴다
public record UpdateProfileRequest(String displayName, String phone) {}

@PatchMapping("/users/me")
ProfileView update(Principal me, @RequestBody UpdateProfileRequest req) {
    Member member = members.findByLogin(me.getName());           // 대상은 요청이 아니라 인증에서 온다
    if (req.displayName() != null) member.rename(req.displayName());
    if (req.phone() != null) member.changePhone(req.phone());
    return ProfileView.forOwner(member);
}

// 폼 · 쿼리 파라미터: 도메인 객체에 묶어야 한다면 허용 목록을 선언하고, 선언 없는 세터 바인딩을 끈다
@ControllerAdvice
class BindingConfig {
    @InitBinder
    void initBinder(WebDataBinder binder) { binder.setDeclarativeBinding(true); }
}
```

- 위 컨트롤러 코드는 개념 예시이고 돌리지 않았다. `DataBinder`의 다섯 설정과 Jackson의 요청 모델은 앞의 실험에서 직접 돌렸다.
- 본문에 값이 없는 필드(`null`)를 "보내지 않았다"로 읽을지 "지워 달라"로 읽을지는 따로 정해야 한다. JSON Merge Patch(RFC 7396)는 `null`을 그 멤버를 지우라는 뜻으로 쓴다. 어느 쪽이든 요청 모델에 있는 필드 안에서의 일이다.
- 모르는 필드를 거절하려면 `FAIL_ON_UNKNOWN_PROPERTIES`를 켠다. Spring Boot 4.2.1은 Jackson 3이 기본이므로 켜지 않으면 조용히 버린다. 전체에 켜기 부담스러우면 요청 모델을 읽는 쪽에만 켠다.

### 4. 응답의 필드를 테스트로 고정한다

```java
// 남이 보는 프로필의 응답에는 이 두 키만 있어야 한다
Set<String> expected = Set.of("id", "displayName");
Set<String> actual = new TreeSet<>(mapper.readTree(responseBody).propertyNames());
assertEquals(expected, actual);
```

(실험, 같은 환경, 2027-01-01 — 엔티티를 그대로 내보낸 응답과 응답 모델의 응답에 위 비교를 돌렸다)

```text
기대에 없는 키: [creditBalance, email, internalNote, passwordHash, phone, role]
응답 모델의 키: [displayName, id] — 통과
```

- 키 집합을 **같음**으로 견준다. "이 키가 있다"만 확인하는 테스트는 필드가 더해져도 통과한다.
- 쓰기 쪽 테스트는 15번의 음성 테스트에 필드 축을 더한 것이다. 엔드포인트 × 역할마다 고치면 안 되는 필드를 실어 보내고, 응답 코드와 **저장된 값이 그대로인지**를 본다.
- API3:2023은 스키마에 기대 응답을 검증하는 장치를 "an extra layer of security"로 두라고 권한다. OpenAPI 문서와 응답을 맞춰 보는 계약 테스트가 그 자리다([api-design/21-api-documentation-openapi](../../api-design/21-api-documentation-openapi/2-summary.md)).

### 5. 진단 — 노출과 할당을 찾는 법

```sh
# 컨트롤러가 엔티티를 그대로 받는 자리(Spring · JPA 기준의 거친 검색 — 돌려주는 자리는 메서드의 반환 타입을 따로 본다)
grep -rn --include='*.java' -E '@(RequestBody|ModelAttribute) +[A-Z][A-Za-z]*Entity' src/main
# 차단 목록 방식이 남아 있는 자리
grep -rn --include='*.java' -E 'setDisallowedFields|@JsonIgnore|Access\.READ_ONLY' src/main
```

- 위 명령은 이 글의 실험 폴더가 아닌 일반 프로젝트를 가정한 예이고 돌리지 않았다. 타입 이름의 관례가 다르면 무늬를 바꾼다.
- 응답 쪽은 화면이 쓰는 필드와 응답에 실린 필드를 견준다. 브라우저의 네트워크 탭에서 응답 본문의 키를 뽑아, 화면에 그려지지 않는 키가 무엇인지 본다.
- 쓰기 쪽은 읽기 응답에 나온 키를 수정 요청에 그대로 실어 보내 본다. 값이 바뀌는 키는 클라이언트가 실제로 고칠 수 있는 필드다. 응답에 나오지 않는 속성은 이 방법으로 드러나지 않으므로 받는 타입의 속성도 함께 본다.
- 운영에서는 거절하거나 버린 필드의 이름을 요청자와 함께 로그에 남긴다([26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md)). 한 주체가 `role` · `isAdmin` · `balance` 같은 이름을 바꿔 가며 보내면 탐색이다.

## 장애 시나리오와 대처

### 1. 프로필 수정 요청으로 관리자가 됐다

- **현상**: 일반 회원 계정이 관리자 메뉴를 쓰고 있다. 역할을 바꾼 관리자 작업 기록은 없다.
- **보이는 형태**: 감사 로그에서 그 계정의 `role`이 바뀐 시각에 관리자 API 호출이 없고, 같은 시각에 `PATCH /users/me` 200이 있다. 본문을 남겨 두었다면 거기에 `"role":"ADMIN"`이 들어 있다.
- **원인**: 요청 본문을 회원 엔티티에 그대로 바인딩했다. 화면의 폼에 역할 칸이 없으니 들어올 수 없다고 여겼다.
- **대처**: 요청 모델로 받도록 바꾼다(적용 3). 감사 로그에서 관리자 API 호출 없이 역할이 바뀐 계정을 찾아 되돌린다 — 접근 로그에는 보통 본문이 없으므로 그 엔드포인트의 호출 시각과 맞춰 본다. 역할을 바꾸는 길을 관리자 기능 하나로 좁히고 감사 로그를 남긴다.

### 2. 화면에는 없는데 응답에는 있다

- **현상**: 외부 제보로 "댓글 API 응답에 작성자의 전화번호가 들어 있다"가 들어온다.
- **보이는 형태**: 화면에는 이름과 댓글 본문만 보인다. 응답 본문에는 작성자 객체가 통째로 있고 `email` · `phone`이 채워져 있다.
- **원인**: 댓글 응답이 작성자 엔티티를 그대로 품었다. 걸러 내는 일을 화면 코드에 맡겼다.
- **대처**: 남이 보는 작성자 모델(`id` · `displayName`)을 따로 두고 댓글 응답이 그것을 품게 한다. 접근 로그로 그 응답이 나간 기간과 호출한 주체를 확인해 노출 범위를 정한다. 응답의 키를 고정하는 테스트를 더한다(적용 4).

### 3. 엔티티에 필드를 더했더니 응답에 실려 나갔다

- **현상**: 내부용으로 더한 메모 칸이 공개 API 응답에 보인다. 그 API의 코드는 아무도 고치지 않았다.
- **보이는 형태**: 배포 전후의 응답을 견주면 키가 하나 늘었다. 그 엔티티에는 `@JsonIgnore`나 뷰 표시가 붙은 필드가 여럿 있고 새 필드에만 없다.
- **원인**: 숨길 필드에 표시를 붙이는 차단 목록 방식이었다. 새 필드에 표시를 붙이는 것을 잊었고, 잊어도 깨지는 것이 없었다. Jackson 2의 `ObjectMapper`를 직접 만들어 `@JsonView`를 쓰면서 기본값(`DEFAULT_VIEW_INCLUSION` 켜짐)을 그대로 둔 경우도 같은 꼴이다.
- **대처**: 응답 모델로 바꿔 허용 목록으로 뒤집는다. 당장은 그 필드를 막고, 응답의 키를 같음으로 견주는 테스트를 넣어 다음 필드가 더해질 때 실패하게 한다.

### 4. 차단 목록에 적은 필드가 다른 길로 고쳐졌다

- **현상**: `role`을 막아 두었는데 요금제 등급이 무료에서 최상위로 바뀐 계정이 있다.
- **보이는 형태**: 요청 파라미터에 `plan.tier=ENTERPRISE`가 있다. 바인더의 차단 목록에는 `role`만 있다.
- **원인**: 차단 목록은 적은 이름만 막는다. 안쪽 객체로 들어가는 중첩 경로와 나중에 더해진 속성은 열려 있었다(`DataBinder` 실험의 (2)).
- **대처**: 허용 목록이나 생성자 바인딩으로 바꾼다. Spring Framework 7.1부터 `setDisallowedFields`는 폐기 예정이다. 5.3.18 · 5.2.20 이하에서는 차단 목록의 패턴이 대소문자를 가려, 첫 글자를 대문자와 소문자로 둘 다 적지 않은 필드는 제대로 막히지 않았다(CVE-2022-22968).

### 5. 모르는 필드를 거절하게 바꿨더니 옛 클라이언트가 400을 받는다

- **현상**: 보안 조치를 배포한 뒤 일부 앱 버전에서 프로필 저장이 실패한다.
- **보이는 형태**: 그 버전의 요청만 400이고 오류 메시지에 `Unrecognized property "id"` 같은 줄이 있다. 그 클라이언트는 읽어 온 객체를 고쳐서 통째로 되돌려 보낸다.
- **원인**: 읽기 전용 필드까지 실어 보내는 클라이언트가 있다는 것을 확인하지 않고 거절로 바꿨다.
- **대처**: 먼저 거절하지 않고 기록만 하는 단계로 돌려 어떤 클라이언트가 어떤 필드를 보내는지 모은다([26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md)의 audit → enforce). 값이 지금 값과 같은 읽기 전용 필드는 받아 주고 다른 값일 때만 거절하는 절충도 있다. 클라이언트를 고친 뒤 거절로 올린다.

## 핵심 문장

- 인가는 세 층이다. 기능과 객체를 통과한 요청에서도 필드마다 읽기와 쓰기를 따로 판정한다.
- 과다 노출과 대량 할당의 뿌리는 하나다. 경계를 넘는 필드를 코드가 고르지 않고 객체의 모양이 정하게 둔 것이다.
- 화면이 그리지 않는 것과 폼에 없는 것은 통제가 아니다. 응답은 통째로 읽히고 요청은 손으로 만들어진다.
- 차단 목록은 새 필드에 열려 있고 허용 목록은 닫혀 있다. 요청 모델과 응답 모델은 타입으로 쓴 허용 목록이다.
- 모델을 나눠도 객체 수준 인가와 값의 검증은 따로 한다. 좁은 요청 모델을 남의 객체에 적용하면 그대로 IDOR다.
- 프레임워크의 기본값은 판에 따라 바뀐다. 무엇을 내보내고 무엇을 받는지는 명시적으로 적고 테스트로 고정한다.

## 관련 주제·근거

- 선행
  - [15-access-control-models](../15-access-control-models/2-summary.md) — 기능 수준 · 객체 수준 인가, 권한 행렬, 결정 지점
  - [software-design/43-data-across-boundaries](../../software-design/43-data-across-boundaries/2-summary.md) — 요청 · 도메인 · 영속 · 응답 모델과 매핑
- 후속 · 연결
  - [16-identifiers-and-enumeration](../16-identifiers-and-enumeration/2-summary.md) — 응답에 싣는 식별자 · [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md) — 어떤 필드가 민감한가
  - [01-security-principles](../01-security-principles/2-summary.md) — fail-safe 기본값 · 완전한 중재 · [26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md) — 막은 필드의 기록과 단계적 강제
  - [18-injection](../18-injection/2-summary.md) — 허용 목록으로 입력을 좁히는 같은 원칙 · [23-deserialization-and-parser-attacks](../23-deserialization-and-parser-attacks/2-summary.md) — 입력이 객체가 되는 다른 길
  - [api-design/07-versioning-and-compatibility](../../api-design/07-versioning-and-compatibility/2-summary.md) — 관대한 읽기 · [api-design/08-schema-and-serialization](../../api-design/08-schema-and-serialization/2-summary.md) · [api-design/21-api-documentation-openapi](../../api-design/21-api-documentation-openapi/2-summary.md) — 스키마와 계약 테스트 · [api-design/17-graphql](../../api-design/17-graphql/2-summary.md)
  - [database/43-row-level-security](../../database/43-row-level-security/2-summary.md) — DB 쪽의 행 단위 통제 · [domain-modeling 28-authorization](../../domain-modeling/advanced/28-authorization/2-summary.md)
  - [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)
- OWASP · CWE(2027-01-01에 받음)
  - OWASP API Security Top 10 2023 API3 Broken Object Property Level Authorization(정의 · 평가 · 시나리오 셋 · 예방) <https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/> · 2023 릴리스 노트(두 항목을 합친 까닭) <https://owasp.org/API-Security/editions/2023/en/0x04-release-notes/>
  - OWASP API Security Top 10 2019 API3 Excessive Data Exposure <https://owasp.org/API-Security/editions/2019/en/0xa3-excessive-data-exposure/> · API6 Mass Assignment(속성의 세 갈래 · 시나리오 1) <https://owasp.org/API-Security/editions/2019/en/0xa6-mass-assignment/>
  - OWASP Mass Assignment Cheat Sheet <https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html> · Authorization Cheat Sheet "Deny by Default" <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>
  - CWE-915 <https://cwe.mitre.org/data/definitions/915.html> · CWE-213 <https://cwe.mitre.org/data/definitions/213.html> · OWASP Top 10:2025 A01의 CWE 목록 <https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/> · A08의 CWE 목록 <https://owasp.org/Top10/2025/A08_2025-Software_or_Data_Integrity_Failures/>
- 프레임워크 문서와 소스
  - Spring Framework `v7.1.1` — "Model Design"(불변 객체 · 전용 객체 · `allowedFields` · `declarativeBinding` · 깊이 5) <https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-data-binding.html> · `DataBinder.java`의 `setAllowedFields` · `setDisallowedFields`(7.1 폐기 예정) · `setDeclarativeBinding`(6.1) <https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-context/src/main/java/org/springframework/validation/DataBinder.java>
  - jackson-databind `3.1` 가지 — `DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES` · `MapperFeature.DEFAULT_VIEW_INCLUSION`의 주석(3.0에서 꺼짐, 2.x에서 켜짐) <https://github.com/FasterXML/jackson-databind/tree/3.1> · Jackson 3 옮겨 가기 안내 <https://github.com/FasterXML/jackson/blob/main/jackson3/MIGRATING_TO_JACKSON_3.md> · `JsonProperty.Access` <https://github.com/FasterXML/jackson-annotations>
  - Spring Boot `v4.2.1` JSON 문서("Jackson 3 is the preferred and default library") <https://github.com/spring-projects/spring-boot/tree/v4.2.1>
  - Rails 가이드 "Securing Submitted Parameters"(strong parameters · `ForbiddenAttributesError`) <https://guides.rubyonrails.org/action_controller_overview.html> · Rails 4.0 릴리스 노트 <https://guides.rubyonrails.org/4_0_release_notes.html>
  - ASP.NET Core 웹 API 튜토리얼 "Prevent over-posting" <https://learn.microsoft.com/en-us/aspnet/core/tutorials/first-web-api> · graphql.org "Authorization" <https://graphql.org/learn/authorization/>
- 표준
  - JSON Schema Validation 2020-12 9.4절(`readOnly` · `writeOnly`) <https://json-schema.org/draft/2020-12/json-schema-validation> · OpenAPI Specification 3.1.1 "Validating `readOnly` and `writeOnly`" <https://spec.openapis.org/oas/v3.1.1.html> · RFC 7396 JSON Merge Patch 1절 <https://www.rfc-editor.org/rfc/rfc7396>
- 공지 · 사건
  - GitHub "Public Key Security Vulnerability and Mitigation"(2012-03-04, 태평양 시각) <https://github.blog/news-insights/the-library/public-key-security-vulnerability-and-mitigation/>
  - Spring "Spring Framework RCE, Early Announcement"(2022-03-31 — 데이터 바인딩 · 고친 판 5.3.18 · 5.2.20 · `disallowedFields` 임시 조치) <https://spring.io/blog/2022/03/31/spring-framework-rce-early-announcement> · NVD CVE-2022-22965 <https://nvd.nist.gov/vuln/detail/CVE-2022-22965> · CVE-2022-22968 <https://nvd.nist.gov/vuln/detail/CVE-2022-22968>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · jackson-databind 3.1.9 · 2.21.9 · jackson-annotations 2.21 · spring-context 7.1.1, 2027-01-01)
  - 응답: 엔티티 그대로 · `@JsonView` 세 단계 · 보는 사람마다의 응답 모델, 표시 없는 필드가 Jackson 2.21.9와 3.1.9에서 달리 나가는 것
  - 본문: `readerForUpdating`으로 엔티티에 덮어쓰기 · 요청 모델 · `FAIL_ON_UNKNOWN_PROPERTIES` · Jackson 2.21.9의 기본값 · `@JsonProperty(access = READ_ONLY)`를 붙인 필드와 잊은 필드
  - 폼: `DataBinder`의 기본 · `setDisallowedFields` · `setAllowedFields` · `setDeclarativeBinding` · 생성자 바인딩
  - 적용: 필드 규칙표의 읽기 · 쓰기 판정, 응답 키를 같음으로 견주는 비교
  - 돌리지 않은 것: Spring MVC 컨트롤러(웹 요청을 거친 바인딩) · Rails · ASP.NET Core · GraphQL 서버 · 진단의 `grep` 명령 · CVE-2022-22965의 재현
