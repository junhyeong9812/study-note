# security/34-property-level-authorization-and-mass-assignment — 질문

## 질문

1. (왜) 아래 두 요청은 기능 수준 인가(이 엔드포인트를 불러도 되는가)와 객체 수준 인가(이 객체에 손대도 되는가)를 모두 통과한다. 그런데도 둘 다 사고다. 각각 무엇이 잘못됐는지 이름을 붙여 설명하고, 앞의 두 층이 이것을 막지 못하는 까닭을 적어라. OWASP API Security Top 10이 2019년판에서 따로 있던 두 항목을 2023년판에서 하나로 합친 까닭도 적어라.

```text
(가) bob이 alice의 프로필을 본다. 프로필 보기는 로그인한 사용자 누구에게나 허용된 기능이다.
     GET /users/7
     200 {"id":7,"displayName":"alice","email":"alice@example.com","phone":"010-0000-0000","passwordHash":"$2a$10$…","role":"USER"}

(나) alice가 자기 프로필을 고친다.
     PATCH /users/me
     {"displayName":"al","role":"ADMIN","creditBalance":99999}
     200
```

2. (예측) 아래 클래스의 객체 하나를 세 가지로 내보낸다. ㉠ Jackson 3.1.9의 기본 매퍼로 그대로 ㉡ Jackson 3.1.9에서 `writerWithView(Account.Public.class)`로 ㉢ Jackson 2.21.9의 기본 `ObjectMapper`에서 `writerWithView(Account.Public.class)`로. 세 출력에 각각 어떤 필드가 실리는가? ㉡과 ㉢이 다르다면 무엇 때문인가? `writerWithView(Account.Admin.class)`의 출력에서 문제가 되는 필드도 하나 짚고 까닭을 적어라.

```java
public class Account {
    public interface Public {}
    public interface Owner extends Public {}
    public interface Admin extends Owner {}

    @JsonView(Public.class) public long id;
    @JsonView(Public.class) public String displayName;
    @JsonView(Owner.class)  public String email;
    @JsonView(Owner.class)  public String phone;
    @JsonView(Owner.class)  public long creditBalance;
    @JsonView(Admin.class)  public String role;
    @JsonView(Admin.class)  public String passwordHash;
    public String internalNote;
}
```

3. (예측) 일반 회원이 프로필 수정 요청에 아래 본문을 실어 보냈다. 서버가 이 본문을 세 가지로 받는다. 받은 뒤 회원 객체의 `displayName` · `role` · `creditBalance`는 각각 어떻게 되는가? ㉡과 ㉢은 서버를 운영하는 쪽에서 보면 무엇이 다른가? 라이브러리는 Jackson 3.1.9다.

```text
본문        {"displayName":"mallory","role":"ADMIN","creditBalance":99999}
받기 전     displayName=alice  role=USER  creditBalance=10
```

```java
// ㉠ 회원 엔티티에 바로 덮어쓴다
mapper.readerForUpdating(account).readValue(body);

// ㉡ 요청 모델로 읽어 손으로 옮긴다 — 매퍼는 기본 설정
record UpdateProfileRequest(String displayName, String phone) {}
UpdateProfileRequest r = mapper.readValue(body, UpdateProfileRequest.class);
if (r.displayName() != null) account.displayName = r.displayName();
if (r.phone() != null) account.phone = r.phone();

// ㉢ ㉡과 같되 매퍼에 FAIL_ON_UNKNOWN_PROPERTIES 를 켰다
```

4. (예측) 폼으로 아래 파라미터 넷이 왔고, Spring Framework 7.1.1의 `DataBinder`로 도메인 객체 `Member`에 바인딩한다. `Member`에는 `displayName` · `phone` · `role` · `creditBalance`의 세터와, 안쪽 객체 `plan`(속성 `tier`)의 게터 · 세터가 있다. 설정 다섯 가지마다 바인딩 뒤에 `role` · `creditBalance` · `plan.tier`가 바뀌는지 적어라. ㉡과 ㉢의 차이가 말해 주는 것은 무엇인가?

```text
파라미터    displayName=mallory  role=ADMIN  creditBalance=99999  plan.tier=ENTERPRISE
바인딩 전   displayName=alice  role=USER  creditBalance=10  plan.tier=FREE
```

```java
// ㉠ 아무 설정 없이
new DataBinder(member).bind(params);
// ㉡
binder.setDisallowedFields("role");
// ㉢
binder.setAllowedFields("displayName", "phone");
// ㉣ allowedFields 는 주지 않고
binder.setDeclarativeBinding(true);
// ㉤ Member 대신 record ProfileForm(String displayName, String phone) 에 생성자 바인딩
```

5. (왜) 팀이 회원 엔티티를 그대로 응답으로 내보내면서, 숨길 필드에 아래처럼 표시를 붙여 왔다. 석 달 뒤 누군가 `internalNote`를 더했다. 이 방식이 무엇이라 불리는지, 새 필드가 더해졌을 때 어느 쪽으로 틀리는지, 반대 방식은 어느 쪽으로 틀리는지를 적고, 보안에서 한쪽을 고르는 까닭을 설명하라. Spring Framework가 입력 바인딩에서 같은 판단을 API에 어떻게 반영했는지도 적어라.

```java
@Entity
public class Member {
    public Long id;
    public String displayName;
    public String email;
    @JsonIgnore public String passwordHash;
    @JsonIgnore public String role;
    public String internalNote;        // 석 달 뒤에 더해진 줄
}
```

6. (경계) 대량 할당 사고가 난 뒤 팀이 수정 API를 아래처럼 고쳤다. 리뷰에서 "요청 모델이 두 필드뿐이니 이제 이 API는 안전하다"는 말이 나왔다. 이 말이 놓친 것을 둘 들고 각각 어떻게 고치는지 적어라. 또 다른 팀원이 "관리자 화면의 주문 수정에서도 이 요청 모델을 같이 쓰게 `discountRate`(할인율) 필드를 하나만 더하자"고 한다. 무엇이 문제인가?

```java
public record UpdateOrderRequest(String shippingAddress, String status) {}

@PatchMapping("/orders/{id}")
OrderView update(@PathVariable long id, @RequestBody UpdateOrderRequest req) {
    Order order = orders.findById(id).orElseThrow();
    if (req.shippingAddress() != null) order.setShippingAddress(req.shippingAddress());
    if (req.status() != null) order.setStatus(OrderStatus.valueOf(req.status()));
    return OrderView.of(order);
}
```

7. (경계) 모바일 앱의 한 버전은 프로필을 읽어 온 객체에서 이름만 고친 뒤 객체를 통째로 되돌려 보낸다. 그래서 수정 요청의 본문이 아래와 같다. 서버는 `id` · `createdAt` · `role`을 클라이언트가 고칠 수 없는 필드로 정해 두었다. 고칠 수 없는 필드가 본문에 있을 때 서버가 고를 수 있는 동작 둘을 들고, 이 앱과 공격 시도 각각에 대해 두 동작이 어떤 결과를 내는지 견줘라. JSON Schema와 OpenAPI는 이 선택에 대해 무엇이라고 적는가? "받는 쪽은 모르는 것을 너그럽게 무시하라"는 원칙과 서버가 모르는 필드를 거절하는 것은 왜 서로 부딪치지 않는가?

```text
PUT /users/me
{"id":7,"displayName":"al","email":"alice@example.com","role":"USER","createdAt":"2026-03-01T09:00:00Z"}
```

8. (연결) 아래는 필드마다 읽기와 쓰기의 최소 등급을 적은 표와 판정 코드다. 요청 다섯에 대해 `deniedWrites`가 돌려주는 목록을 적어라. 관리자가 넷째 요청에서 막히는 까닭과, 다섯째 요청의 `isVip`가 막히는 까닭은 서로 어떻게 다른가? `passwordHash`는 이 표에 없다 — `view(Who.ADMIN, …)`의 결과에 나오는가? 마지막으로, `Who` 값을 요청 헤더 `X-Role`에서 읽도록 짜면 무슨 일이 생기는가?

```java
enum Who { OTHER, OWNER, ADMIN }
record Rule(Who read, Who write) {}

static final Map<String, Rule> RULES = Map.of(
    "id",            new Rule(Who.OTHER, null),
    "displayName",   new Rule(Who.OTHER, Who.OWNER),
    "email",         new Rule(Who.OWNER, null),
    "phone",         new Rule(Who.OWNER, Who.OWNER),
    "creditBalance", new Rule(Who.OWNER, null),
    "role",          new Rule(Who.ADMIN, Who.ADMIN));

static boolean atLeast(Who who, Who need) { return need != null && who.compareTo(need) >= 0; }

static Map<String, Object> view(Who who, Map<String, Object> all) {
    Map<String, Object> out = new TreeMap<>();
    all.forEach((k, v) -> { Rule r = RULES.get(k); if (r != null && atLeast(who, r.read())) out.put(k, v); });
    return out;
}

static List<String> deniedWrites(Who who, Collection<String> fields) {
    return fields.stream().filter(f -> { Rule r = RULES.get(f); return r == null || !atLeast(who, r.write()); }).sorted().toList();
}
```

```text
첫째    OWNER   {"displayName":"al","phone":"010-1111-1111"}
둘째    OWNER   {"displayName":"al","role":"ADMIN"}
셋째    ADMIN   {"role":"ADMIN"}
넷째    ADMIN   {"creditBalance":99999}
다섯째  OWNER   {"displayName":"al","isVip":true}
```

9. (장애 진단) 일반 회원 계정 하나가 관리자 메뉴를 쓰고 있는 것이 발견됐다. 감사 로그와 접근 로그는 아래와 같다. 프런트엔드 팀은 "프로필 수정 화면에는 역할을 고르는 칸이 없다"고 말한다. 무슨 일이 일어났는가? 공격자는 그 필드의 이름을 어떻게 알았겠는가(길 둘)? "화면에 칸이 없다"가 통제가 되지 못하는 까닭과, 코드 · 데이터 · 운영에서 각각 무엇을 해야 하는지 적어라.

```text
감사 로그   14:02:11  member=4821  role: USER -> ADMIN   (바꾼 주체: member=4821)
접근 로그   14:02:11  member=4821  PATCH /users/me  200
접근 로그   14:02:40  member=4821  GET /admin/users  200
그 시각 앞뒤로 /admin/users/4821/role 같은 관리자 API의 호출은 없다
```

```java
@PatchMapping("/users/me")
MemberView update(Principal me, @RequestBody Member body) {
    Member member = members.findByLogin(me.getName());
    BeanUtils.copyProperties(body, member, "id");
    return MemberView.of(members.save(member));
}
```

10. (장애 진단) 댓글 목록 API에서 두 번의 제보가 있었다. 첫 제보 뒤 팀은 `User` 엔티티의 `email`과 `phone`에 `@JsonIgnore`를 붙이고 아래 테스트를 더했다. 넉 달 뒤 둘째 제보가 왔다. 첫 제보의 원인은 무엇이고, 팀의 조치는 왜 둘째 제보를 막지 못했는가? 테스트는 왜 통과했는가? 응답을 만드는 방식과 테스트를 각각 어떻게 바꿔야 하는가?

```text
첫 제보   화면에는 작성자 이름만 보이는데 응답의 author 에 email · phone 이 들어 있다
둘째 제보  응답의 author 에 internalNote("chargeback 2 times")가 들어 있다
          — 고객 지원팀이 쓰려고 User 에 더한 필드다. 댓글 API의 코드는 그동안 바뀌지 않았다
```

```java
// 응답: 댓글이 작성자 엔티티를 그대로 품는다
public record CommentView(long id, String body, User author) {}

// 첫 제보 뒤에 더한 테스트
JsonNode author = mapper.readTree(responseBody).get(0).get("author");
assertTrue(author.has("displayName"));
assertFalse(author.has("email"));
assertFalse(author.has("phone"));
```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
