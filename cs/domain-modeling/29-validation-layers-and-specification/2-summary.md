# domain-modeling/29-validation-layers-and-specification — 검증의 층과 Specification: 형식·불변식·상태 규칙·정책을 어디서 검사하나 — 정리 (힌트)

## 해결하는 문제

"검증"이라는 한 낱말에 성격이 다른 검사가 섞여 있다. 섞인 채로 한곳에 두면 어떤 검사는 너무 일찍 돌아 판단할 재료가 없고, 어떤 검사는 한 진입점에만 있어 다른 길로 들어온 값이 그대로 지나간다.

이 글은 [08-domain-services-and-policies](../08-domain-services-and-policies/2-summary.md) 뒤에 읽는다. 08은 "규칙을 엔티티·도메인 서비스·정책 가운데 어디에 두나"를 다뤘고 참/거짓 판정 규칙은 SPECIFICATION으로 꺼낼 수 있다고 한 줄로 넘겼다. 여기서는 그 앞 단계인 "들어온 값을 어느 층에서 무엇까지 검사하나"를 정하고, 판정 규칙을 객체로 꺼내는 Specification 패턴을 끝까지 본다. 조회 조건으로 쓰는 쪽은 [10-repositories-and-factories](../10-repositories-and-factories/2-summary.md)가 이어받는다.

```text
  공연 예매 요청 { date: "2027-13-40", seats: "0", email: "kim-at-example.com" }

  "date 가 날짜 꼴인가"            → 글자만 보면 안다
  "seats 가 1 ~ 8 인가"            → 값 하나만 보면 안다
  "그날 남은 좌석이 충분한가"       → 저장된 공연의 상태를 읽어야 안다
  "이 회원 등급은 몇 석까지인가"    → 규칙 자체가 등급 · 시기마다 다르다
```

- 전부 컨트롤러에 두면: 메시지 소비자 · 배치로 들어온 요청은 같은 규칙을 지나지 않는다([01](../01-domain-vs-application-logic/2-summary.md) 장애 2).
- 전부 엔티티의 `isValid()`에 두면: 글자가 날짜인지조차 모르는 값으로 엔티티를 만들어야 하고, "임시 저장은 되지만 접수는 안 되는" 상태를 표현할 수 없다.
- *검증의 층*: 검사를 "판단하는 데 무엇을 알아야 하나"로 나눈 것. 이 글은 넷으로 나눈다 — 형식 · 불변식 · 상태에 기대는 규칙 · 정책.
- *명세(Specification)*: 후보 객체가 조건을 채우는지 참/거짓으로 답하는 규칙을 독립된 객체로 꺼낸 것. 메서드는 `isSatisfiedBy(후보)` 하나가 중심이다.
  - 흔한 오해: OpenAPI 명세 · 요구사항 명세서의 "명세"와 다르다. 여기서는 디자인 패턴의 이름이다.

쉬운 예: 공항의 출국 절차.
- 체크인 창구는 여권이 여권처럼 생겼는지, 이름 철자가 예약과 같은지 본다(형식).
- 여권 자체의 규칙 — 발급일이 만료일보다 앞이다 — 은 여권만 보면 안다(불변식).
- 출국 심사는 전산을 조회해 출국 금지 여부를 본다(상태에 기대는 규칙).
- 입국할 나라가 요구하는 조건(여권의 남은 유효 기간 같은)은 나라마다 다르고 바뀐다(정책). 조건표 한 장을 들고 승객마다 대 보는 것이 명세다.

똑같은 구조다.\
실무 예: 주문 접수(요청 본문 형식 → 수량 범위 → 재고 → 회원 등급별 한도), 화물 배정(컨테이너가 화물의 보관 조건을 채우나), 쿠폰 적용 자격, 대출 심사 조건.

## 동작·원리

### 1. 검증의 네 층 — 무엇을 알아야 판단할 수 있나

```text
  층             판단에 필요한 것              검사하는 자리                          실패의 뜻
  ① 형식         요청의 글자뿐                 경계(컨트롤러 · 메시지 소비자 입구)    요청을 해석할 수 없다
  ② 불변식       그 값 · 그 객체의 상태뿐       값 객체 생성자 · 엔티티 메서드          도메인에 있을 수 없는 값이다
  ③ 상태 규칙    저장된 다른 상태(조회)         애플리케이션 서비스 · 도메인 서비스     지금은 이 동작을 할 수 없다
                                               + 마지막 방어선(애그리거트 · DB 제약)
  ④ 정책         유형 · 시기마다 갈리는 규칙    정책 객체 · 명세                        이 조건에서는 허용되지 않는다
```

- 앞의 셋은 원고 [domain-vs-application-logic](../domain-vs-application-logic/2-summary.md) 「회색지대 1」의 3분법(입력 형식 검증 · 도메인 불변식 · 컨텍스트 의존 규칙)과 같다. 넷째 줄은 [08](../08-domain-services-and-policies/2-summary.md)의 정책을 같은 표에 올린 것이다. 넷으로 묶은 것은 이 노트의 정리다.
- 가르는 물음은 "어디에 두면 편한가"가 아니라 **"이 판단에 무엇이 필요한가"**다. 글자만 있으면 되는 검사를 도메인까지 끌고 가면 도메인이 요청의 꼴을 알게 되고, 조회가 필요한 검사를 값 객체에 넣으면 값 객체가 저장소를 알게 된다.
- OWASP "Input Validation Cheat Sheet"는 같은 갈림을 둘로 적는다. *syntax*(기대한 타입과 형식)와 *semantics*(그 값이 그 동작에 말이 되는가)를 둘 다 검사하라고 하고, 예로 "예약에는 유효한 날짜들과, 시작일보다 뒤인 종료일이 필요하다"를 든다.
  - 같은 문서: 글을 정수로 바꾸는 것은 타입만 세운다. 받아들일 수 있는 수량인지는 세우지 못한다.
  - 같은 문서: 권한은 따로 확인한다 — 유효한 계정 식별자라고 해서 호출자가 그 계정에 접근해도 된다는 뜻은 아니다. 권한은 이 글의 네 층에 넣지 않았다.
- ①을 지난 값을 타입으로 남기는 법(parse, don't validate)은 [software-design/24](../../software-design/24-types-as-invariants/2-summary.md), ②를 생성자의 사전조건 · 클래스 불변식으로 적는 법은 [software-design/23](../../software-design/23-design-by-contract/2-summary.md)이 다룬다. 여기서 다시 풀지 않는다.
- ③은 검사한 뒤 저장하기까지 사이에 다른 요청이 끼어들 수 있다. 검사는 안내이고, 지키는 것은 애그리거트의 메서드와 DB 제약이다([05](../05-aggregates-and-invariants/2-summary.md) 실험 B · [06](../06-anemic-vs-rich-model/2-summary.md) 「적용」 4절).

### 2. 층의 차례와 오류를 모으는 법

```text
  요청 ──▶ ① 형식 ──▶ ② 불변식 ──▶ ③ 상태 규칙 · ④ 정책 ──▶ 실행
            │            │              │
            └── 칸마다 따로 판단할 수 있다 ──┘              뒤 층은 앞 층이 지난 값이 있어야 돈다
               → 한 번에 모아 돌려줄 수 있다                → 앞이 실패하면 돌리지 않는다
```

- 뒤 층은 앞 층의 결과에 기댄다. 날짜가 날짜 꼴이 아니면 "그날 남은 좌석"을 조회할 날이 없다.
- 실패를 알리는 법은 둘이다.
  - **첫 오류에서 예외**: 검사 하나가 실패하면 던진다. 쓰기 쉽지만 호출자는 오류를 하나씩만 안다.
  - **모아서 돌려주기(Notification)**: 오류를 객체에 쌓고 끝에서 한꺼번에 돌려준다.
- *Notification*: 검증하는 동안 생긴 오류를 모으는 객체. Fowler "Notification"(2004-08-09)은 "도메인 계층의 오류 정보와 그 밖의 정보를 모아 프레젠테이션에 전하는 객체"로 적고, 가장 단순한 꼴은 오류 문자열의 모음이라고 한다.
- Fowler "Replacing Throwing Exceptions with Notification in Validations"(2014-12-09)가 예외 방식에 드는 문제는 둘이다.
  - 바깥 입력을 검사하는 것은 일부가 실패하리라고 **기대하기** 때문이다. 실패가 기대된 동작이면 예외로 알릴 일이 아니다.
  - 처음 만난 오류에서 멈춘다. 보통은 오류 전부를 알려 주는 편이 낫다 — 사용자가 컴퓨터와 두더지 잡기를 하는 느낌을 받지 않게.
  - 같은 글의 단서: 앞에서 이미 검증됐으리라 기대하는 데이터를 **프로그래밍 오류에 대비해** 다시 검사하는 자리라면 예외가 맞을 수 있다. ②의 생성자 검사가 이 자리다.
- Jakarta Validation 3.1(Final, 2024-03-28)은 모으는 쪽의 표준이다. `Validator.validate(객체, 그룹…)`은 `Set<ConstraintViolation<T>>`를 돌려주고 위반이 없으면 빈 집합이다.
  - 명세 1.2절: 이 API는 "어느 한 계층이나 프로그래밍 모델을 위한 것이 아니며" 웹 계층에도 영속 계층에도 묶여 있지 않다고 적는다. 애노테이션을 어느 층의 객체에 붙이느냐는 쓰는 쪽의 결정이다.
  - 5.4.2절: 기본으로는 제약을 평가하는 차례가 정해져 있지 않다. 차례가 필요하면 그룹 시퀀스(`@GroupSequence`)를 쓴다. 시퀀스의 한 그룹이 위반을 하나라도 내면 뒤 그룹은 처리하지 않는다. 명세가 드는 까닭 둘: 뒤 그룹이 앞 그룹이 확인한 안정된 상태에 기대거나, 뒤 그룹이 시간 · CPU · 메모리를 많이 쓴다.
- 여러 오류를 HTTP 응답에 담는 꼴(`errors` 배열과 JSON Pointer)은 [api-design/04](../../api-design/04-error-format-problem-details/2-summary.md) 3절이 다룬다.

### 실험 A: 첫 오류에서 멈추기 vs 층마다 모으기

같은 검사 일곱 개를 두 방식으로 돌렸다. 고객은 돌아온 오류만 고쳐 다시 보낸다고 두고, 통과할 때까지의 요청 횟수를 셌다. 모으는 쪽의 검사 함수다(돌린 소스에서 옮김).

```java
static Notification checkCollect(Raw r) {
    Notification note = new Notification();
    LocalDate d = null; Integer n = null;
    try { d = LocalDate.parse(r.date()); } catch (DateTimeParseException e) { note.add("[형식] date: 날짜 꼴이 아니다"); }
    try { n = Integer.parseInt(r.seats()); } catch (NumberFormatException e) { note.add("[형식] seats: 정수가 아니다"); }
    if (!r.email().contains("@")) note.add("[형식] email: @ 가 없다");
    if (n != null && (n < 1 || n > MAX_PER_BOOKING)) note.add("[불변식] seats: 1 ~ 8 이어야 한다");   // 형식을 지난 칸만
    if (d != null && d.isBefore(TODAY)) note.add("[시각] date: 지난 날짜다");
    if (note.hasErrors()) return note;                       // 상태 검사는 값이 다 갖춰진 뒤에만 뜻이 있다
    Integer left = REMAINING.get(d);
    if (left == null) note.add("[상태] date: 그날 공연이 없다");
    else if (left < n) note.add("[상태] seats: 남은 좌석 " + left + " < 요청 " + n);
    return note;
}
```

(실험, JDK 21.0.5 temurin · Linux 7.0, 2026-12-31, 3회 같은 결과)

```text
처음 요청: Raw[date=2027-13-40, seats=0, email=kim-at-example.com]
== (가) 첫 오류에서 예외
  1번째 요청 → 오류 1건: [형식] date: 날짜 꼴이 아니다
  2번째 요청 → 오류 1건: [형식] email: @ 가 없다
  3번째 요청 → 오류 1건: [불변식] seats: 1 ~ 8 이어야 한다
  4번째 요청 → 오류 1건: [상태] seats: 남은 좌석 4 < 요청 6
  5번째 요청 → 통과 Booking[date=2027-01-15, seats=4, email=kim@example.com]
  요청 횟수 = 5
== (나) 층마다 모아서
  1번째 요청 → 오류 3건: [[형식] date: 날짜 꼴이 아니다, [형식] email: @ 가 없다, [불변식] seats: 1 ~ 8 이어야 한다]
  2번째 요청 → 오류 1건: [[상태] seats: 남은 좌석 4 < 요청 6]
  3번째 요청 → 통과
  요청 횟수 = 3
```

- 관찰: 예외 방식은 오류 넷을 네 번에 나눠 알렸다(요청 5번). 모으는 방식은 형식 둘과 불변식 하나를 한 번에 알렸지만 상태 오류는 다음 번에야 알렸다(요청 3번).
- 해석: 모으기가 줄여 주는 것은 **서로 기대지 않는 검사**의 왕복이다. `seats`는 형식을 지났으므로 `date`가 깨져 있어도 범위를 볼 수 있었다. 남은 좌석은 날짜가 있어야 조회하므로 같은 번에 알릴 수 없다. 2번이 아니라 3번인 까닭이 층 사이의 의존이다.
- 횟수는 이 입력의 값이다. 오류가 하나뿐인 요청이면 두 방식의 횟수는 같다.
- "지난 날짜인가"는 네 층에 딱 맞지 않는다. 날짜 값 말고도 오늘이 며칠인지를 알아야 하고, 이미 만든 예매의 날짜는 시간이 가면 지난 날짜가 되므로 늘 참이어야 하는 불변식이 아니다. 예매를 **받을 때**의 조건이다. 저장된 상태를 조회하지 않아도 되어 이 실험에서는 앞의 검사들과 함께 모았다.

### 3. 유효함은 동작에 묶인다

- Fowler "ContextualValidation"(2005-12-07): 사람들이 자주 걸려 넘어지는 곳은 `isValid` 같은 메서드가 뜻하는, **맥락과 무관한** 객체의 유효함을 생각할 때다. 검증은 맥락 — 보통은 하려는 동작 — 에 묶인 것으로 보는 편이 쓸모 있다. "이 주문은 이행하기에 유효한가", "이 고객은 호텔에 체크인하기에 유효한가". 그래서 `isValid` 대신 `isValidForCheckIn` 같은 메서드를 둔다.
  - 같은 글: DB에 저장하는 것도 하나의 동작이다. 맥락 없는 유효함을 말할 때 사람들은 흔히 "저장해도 되는가"를 뜻한다. 그 검사 하나하나에 "이 검사가 실패하면 저장을 막아야 하나"를 물어야 한다.
- Jimmy Bogard "Validation in a DDD world"(2009-02-15): "이 객체는 유효한가"에 답하려 하지 말고 **"이 동작을 할 수 있는가"**에 답하라. 엔티티에 `IsValid` 속성이나 `Validate` 메서드를 두는 것을 최악의 경우로 꼽는다 — 엔티티가 무효 상태가 되도록 두면 어떤 동작을 하던 중이었는지를 잃었기 쉽다.
  - 같은 글이 든 검증의 자리 셋: 메시지 · 커맨드 객체 · (제어할 수 없는 데이터를 적재할 때의) 엔티티.
- ②의 불변식은 이 말과 부딪치지 않는다. 불변식은 **어느 동작에서든** 깨지면 안 되는 조건이라 생성자와 메서드가 지킨다. 동작마다 달라지는 조건("접수하려면 연락처가 있어야 한다")이 맥락에 묶인 검증이고, ③ · ④에 든다.
- Jakarta Validation은 같은 생각을 그룹으로 표현한다. 5.4절: 그룹은 제약의 부분집합을 정의하고, 객체 그래프의 제약 전부가 아니라 대상으로 삼은 그룹의 것만 검증한다. 그룹을 적지 않은 제약은 `Default` 그룹에 든다.

### 실험 B: 같은 주문을 세 동작에 대 보기

고객과 주문 줄은 있고 연락처 · 배송지가 없는 주문 하나를, 규칙 넷을 전부 묶은 `isValid()` 하나와 동작마다 고른 규칙 묶음에 각각 대 봤다.

(실험, JDK 21.0.5 temurin · Linux 7.0, 2026-12-31, 3회 같은 결과)

```text
주문: Order[customer=kim, lines=[sku-1], phone=null, address=null]
== isValid() 하나 (규칙 전부)
  → false · 못 채운 것 [연락처가 있다, 배송지가 있다]
== 동작마다
  임시 저장 → 할 수 있다
  주문 접수 → 못 한다 [연락처가 있다]
  출고 지시 → 못 한다 [배송지가 있다]
```

- 관찰: `isValid()` 하나는 이 주문을 무효라고만 답했다. 동작마다 물으니 임시 저장은 됐고, 접수와 출고는 서로 다른 까닭으로 막혔다.
- 해석: `isValid()`가 저장을 막는 자리에 놓이면 이 주문은 임시 저장도 못 한다. 규칙을 지우면 접수 때 연락처 없는 주문이 지나간다. 동작마다 규칙을 고르면 둘 다 피한다. 규칙 묶음에 이름을 붙여 객체로 둔 것이 다음 절의 명세다.

### 4. Specification — 판정 규칙을 객체로

```text
        Cargo ───────────▶ StorageSpecification            Container
   (무엇이 필요한지 안다)      isSatisfiedBy(Container)   (자기 상태만 안다)
                                 │
            ┌────────────────────┼─────────────────────┐
         검증                  선택                  주문 제작
   이 컨테이너에 실어도 되나   창고에서 맞는 것을 골라라   이 조건을 채우는 경로를 만들어라
```

- Evans · Fowler "Specifications" 논문(연도는 PDF에 적혀 있지 않다): 핵심 생각은 **후보를 어떻게 맞춰 보는지의 진술을, 맞춰 보는 대상인 후보 객체에서 떼어 내는 것**이다. 명세는 후보가 기준을 모두 채우면 참을 돌려주는 `isSatisfiedBy(anObject) : Boolean`을 가진다. 본질은 후보에 적용하는 불리언 함수다.
- 같은 논문이 드는 쓰임 셋.
  - *검증(validation)*: 어떤 목적에 알맞은 객체만 쓰이는지 확인한다. 예: 고기 화물을 컨테이너에 배정할 때 그 컨테이너가 −4°C 아래를 유지하고 식품 위생 조건을 채우는지.
  - *선택(selection)*: 기준으로 객체의 부분집합을 고른다. 예: 트레이더가 지켜볼 계약의 조건을 정해 두고 포트폴리오가 그것을 채우는 계약을 모은다.
  - *주문 제작(construction-to-order)*: 만들 것이 채워야 할 요구를 적는다. 예: 고객의 경로 명세를 채우는 경로를 경로 찾기가 만든다.
- 논문이 적는 결과 둘: 요구 · 이행 · 검증의 설계가 서로 떨어진다. 시스템의 정의가 명료하고 선언적이 된다. 같은 제약을 여러 곳에서 비슷하게 다시 짜는 일을 피한다는 설명이 붙는다.
- 같은 내용이 Evans 『DDD』(2003) 9장의 SPECIFICATION 절이고, 10장에 "Extending SPECIFICATIONS in a Declarative Style" 절이 있다(InformIT 목차로 절 이름 확인, 본문 미열람).
- 쓰지 말 때도 논문에 있다. 가장 흔한 과용은 속성을 자유롭게 붙이는 객체를 만드는 데 쓰는 것이다. 초기화 밖의 프로토콜을 덧붙이고 있거나, `isSatisfiedBy`나 `isGeneralizationOf`(5절의 포섭)를 쓰지 않거나, 그 객체가 다른 것에 제약을 거는 것이 아니라 도메인의 실제 엔티티를 나타내고 있으면 패턴을 다시 생각하라고 한다. 경로(Route)와 경로 명세(RouteSpecification)는 속성이 비슷해도 다른 것이다.

### 5. 구현 셋과 조합

```text
  Hard Coded            Parameterized                 Composite
  MeatStorageSpec       CargoStorageSpec              And ─┬─ MaxTemp(-4)
    isSatisfiedBy:        maxTemp = -4                     └─ Sanitary
      temp<-4 && 위생      sanitary = true             and · or · not 노드 + 잎 명세
  규칙마다 클래스 하나    값만 바꿔 재사용             잎을 실행 중에 조합
```

| 구현 | 논문이 적은 좋은 점 | 논문이 적은 대가 |
|---|---|---|
| Hard Coded | 쉽다 · 표현력이 크다(언어로 쓸 수 있는 것은 다) | 유연하지 않다 — 규칙마다 클래스, 실행 중에 새로 만들기 어렵다 |
| Parameterized | 값을 바꿔 여러 명세를 만든다(대화 상자로 채울 수 있다) | 여전히 특수 목적 클래스가 필요하다 — 준비된 인자만 바꿀 수 있고, 인자가 많아지면 짜기도 쓰기도 어렵다 |
| Composite | 특수 클래스를 많이 만들지 않고 유연하다 · 논리 연산 지원 | 복잡한 틀에 투자해야 한다 |

- Hard Coded는 논문의 말로 본질적으로 Strategy의 적용이다. Composite는 GoF의 Composite로 엮고 `and` · `or` · `not`을 더하면 명세를 위한 인터프리터가 된다. 핵심은 `and:` · `or:`가 **새 명세를 돌려주는** 것이다.
- 논문은 셋을 갈아타거나 섞어 쓸 수 있다고 적는다. 하드코딩한 명세를 인자화하고, 나중에 인자화한 명세를 조합 명세의 잎으로 쓴다.
- 명세에 덧붙는 두 패턴.
  - *포섭(Subsumption)*: 후보 없이 **명세끼리** 견준다. "홍콩 → 시카고, 롱비치 경유"를 채우는 경로는 "홍콩 → 시카고"도 채운다. 앞의 것이 뒤의 것의 특수한 경우다(`isSpecialCaseOf`). `and`의 결과는 두 항 각각의 특수한 경우이고, `or`의 결과는 두 항 각각의 일반화다.
    - 논문의 정의 문장은 A와 B가 이 예와 반대로 적혀 있다. 이 글은 예와 `and` 규칙이 가리키는 방향을 따랐다.
  - *부분 충족(Partially Satisfied Specification)*: `remainderUnsatisfiedBy(후보)`가 후보가 못 채운 요구만 담은 명세를 돌려준다. 쓰임은 왜 못 채웠는지를 사용자에게 설명하는 것과, 남은 요구를 다른 객체로 채우는 것이다. 조합 명세면 구현이 쉽다 — 부품마다 `isSatisfiedBy`를 돌려 못 채운 것을 모은다.
- Java에는 조합의 절반이 이미 있다. `java.util.function.Predicate`의 `and` · `or` · `negate`는 조합한 술어를 돌려주고 `and` · `or`는 단락 평가한다(JDK 21 API 문서). 없는 것은 이름과 구조다. 람다는 참/거짓만 답하므로 무엇을 못 채웠는지, 다른 규칙보다 좁은지는 물을 수 없다.

### 실험 C: 명세 하나로 검증 · 선택 · 설명 · 비교

논문의 컨테이너 예를 Java 21로 옮겼다. 잎 명세 셋(`MaxTemp` · `Sanitary` · `Sealed`)과 `And` 노드를 두고, 냉장육 명세(−4℃ 이하 그리고 위생)와 냉동식품 명세(−18℃ 이하 그리고 위생 그리고 봉인)를 컨테이너 넷에 썼다(돌린 소스에서 옮김 — 잎 둘과 `main`은 줄였다).

```java
interface Spec<T> {
    boolean isSatisfiedBy(T candidate);
    String name();
    default Spec<T> and(Spec<T> other) { return new And<>(List.of(this, other)); }
    default List<Spec<T>> leaves() { return List.of(this); }
    // 못 채운 잎만 모은다(논문의 remainderUnsatisfiedBy)
    default List<Spec<T>> remainderUnsatisfiedBy(T candidate) {
        return leaves().stream().filter(s -> !s.isSatisfiedBy(candidate)).toList();
    }
    // 이 명세를 채우면 other 도 채우나(논문의 isSpecialCaseOf). 잎은 모르면 false.
    default boolean isSpecialCaseOf(Spec<T> other) {
        if (other instanceof And<T> a) return a.parts().stream().allMatch(this::isSpecialCaseOf);
        return this.equals(other);
    }
}
record MaxTemp(int celsius) implements Spec<Container> {
    public boolean isSatisfiedBy(Container c) { return c.minTemp() <= celsius; }
    public String name() { return celsius + "℃ 이하 유지"; }
    public boolean isSpecialCaseOf(Spec<Container> other) {
        if (other instanceof MaxTemp m) return celsius <= m.celsius();      // 더 낮은 온도를 요구하면 더 좁다
        return Spec.super.isSpecialCaseOf(other);
    }
}
```

(실험, JDK 21.0.5 temurin · Linux 7.0, 2026-12-31, 3회 같은 결과. 컨테이너: C1 = −20℃ · 위생 · 봉인, C2 = −5℃ · 위생, C3 = −20℃ · 봉인, C4 = 5℃)

```text
== 1) 검증: 화물을 컨테이너에 싣기 전에
  C1 에 냉장육 → 실을 수 있다
  C2 에 냉장육 → 실을 수 있다
  C3 에 냉장육 → 거절
  C4 에 냉장육 → 거절
== 2) 선택: 같은 명세로 후보를 고른다
  냉장육 = [C1, C2]
  냉동식품 = [C1]
== 3) 설명: 무엇을 못 채웠나
  C1 에 냉동식품 → 통과
  C2 에 냉동식품 → 못 채운 것 [-18℃ 이하 유지, 봉인됨]
  C3 에 냉동식품 → 못 채운 것 [식품 위생 통과]
  C4 에 냉동식품 → 못 채운 것 [-18℃ 이하 유지, 식품 위생 통과, 봉인됨]
  같은 규칙을 람다 하나로: C2 → false (까닭을 물을 곳이 없다)
== 4) 명세끼리 비교: 후보 없이
  냉동식품 명세는 냉장육 명세의 특수한 경우인가 → true
  냉장육 명세는 냉동식품 명세의 특수한 경우인가 → false
  확인: 냉동식품 명세를 채우고 냉장육 명세를 못 채우는 컨테이너 수 = 0
```

- 관찰: 같은 객체 `meat`가 배정 전 검사(1)와 목록 거르기(2)에 쓰였다. 잎으로 쪼갠 명세는 컨테이너마다 못 채운 조건의 이름을 돌려줬고, 람다 하나로 쓴 같은 규칙은 `false`만 돌려줬다(3). 컨테이너를 하나도 보지 않고 "냉동식품 명세를 채우면 냉장육 명세도 채운다"를 답했다(4).
- 해석: 검증과 선택이 한 객체를 쓰므로 "실을 수 있는 컨테이너 목록"과 "실을 때의 검사"가 어긋날 자리가 없다. 규칙이 두 벌이면 한쪽만 바뀐다([10](../10-repositories-and-factories/2-summary.md) 실험 A가 엔티티 메서드와 SQL이 갈라진 모양을 보인다).
- 한계: 포섭은 잎마다 견주는 법을 따로 짜야 한다. 이 실험은 `MaxTemp`끼리만 크기로 견주고 나머지 잎은 같은 것끼리만 참이다. 논문도 잎마다 이중 디스패치를 써서 구현하며, 조합 명세의 대가로 "복잡한 틀에 투자"를 적는다.
- 한계: 못 채운 잎을 모으는 `remainderUnsatisfiedBy`는 잎을 `and`로만 엮었을 때 맞다. `or` 노드를 더해 "위생 통과 또는 봉인됨"을 C2(위생 통과 · 봉인 안 됨)에 대 보니, 명세는 `true`인데 이 메서드는 `[봉인됨]`을 못 채운 것으로 돌려줬다. `or` · `not`을 쓰면 노드마다 설명을 만드는 법을 따로 짜야 한다.

### 6. 명세 · 정책 · 엔티티 메서드 — 무엇을 어디에

```text
  규칙의 꼴                                  두는 자리
  어느 동작에서든 깨지면 안 된다(불변식)       엔티티 · 값 객체의 생성자와 메서드
  참/거짓 판정 + 검증 · 선택에 같이 쓰인다     명세
  계산 결과(수수료 · 할인액)가 유형마다 다르다  정책 객체(Strategy) — 08
  한 곳에서만 쓰는 조건 한 줄                  그 자리의 if
```

- 명세는 참/거짓을 답하고 정책은 값을 계산한다. 둘 다 규칙을 객체로 꺼낸다는 점은 같다. 논문도 Hard Coded 명세를 Strategy의 적용이라고 적는다.
- 명세는 불변식의 자리를 대신하지 않는다. 명세를 부르지 않고도 엔티티를 바꿀 수 있으면 규칙은 지켜지지 않는다. 엔티티 메서드가 명세를 **받아서** 검사하게 하거나(`cargo.assignTo(container)` 안에서 `storageSpec.isSatisfiedBy(container)`), 명세는 안내(목록 · 미리 보기)에만 쓰고 지키는 것은 메서드에 둔다.
- 조건이 한 곳에서만 쓰이고 조합도 설명도 필요 없으면 if 한 줄이 싸다. 08 실험 B가 정책 객체에서 본 맞바꿈(줄 수는 늘고 누락에는 강하다)이 명세에도 같다(해석).

## 쓰이는 자료구조·알고리즘

- **트리(식 트리)**: 조합 명세는 `and` · `or` · `not`이 안쪽 노드이고 잎 명세가 잎인 트리다. `isSatisfiedBy`는 이 트리를 한 번 훑는 평가다. 패턴으로는 Composite와 Interpreter — [software-design/27](../../software-design/27-design-patterns-gof/2-summary.md).
- **불리언 대수와 함의**: 포섭은 "A를 채우면 B도 채운다"(A → B)를 묻는다. `and`는 좁히고 `or`는 넓힌다 — [math/01](../../math/01-propositional-logic/2-summary.md).
- **단락 평가**: `and`는 거짓인 부품을 만나면 멈춘다. `and`로 엮은 명세의 설명(부분 충족)을 만들 때는 멈추지 않고 잎 전부를 평가해야 한다. 실험 C의 `remainderUnsatisfiedBy`가 `leaves()`를 다 도는 까닭이다.
- **오류 목록(리스트 · 집합)**: Notification은 오류의 모음이다. 칸 이름과 규칙 이름을 함께 담으면 응답의 `errors[]`로 그대로 옮길 수 있다.

## 적용 — 풀어나가는 법

### 1. 실무 순서

```text
  1) 검사를 한 줄씩 적고 "판단에 무엇이 필요한가"를 옆에 쓴다 — 글자 / 이 객체 / 조회 / 유형 · 시기
  2) ① 형식: 경계에서 모아서 돌려준다. 지난 값은 타입으로 바꾼다(문자열을 안으로 들이지 않는다)
  3) ② 불변식: 값 객체 생성자 · 엔티티 메서드가 던진다. 모든 진입점이 이 메서드를 지난다
  4) ③ 상태 규칙: 동작(유스케이스)마다 이름을 붙인다 — isValid 가 아니라 "접수할 수 있는가"
  5) 같은 판정이 검증과 목록 조회에 같이 쓰이거나, 못 채운 까닭을 보여 줘야 하면 명세로 꺼낸다
  6) 조회 전의 검사는 안내다. 동시 요청에 대해서는 애그리거트의 버전 · DB 제약이 지킨다
```

### 2. 코드 (Java 21 + Jakarta Validation — 이 절의 코드는 돌려 보지 않았다)

```java
// ① 형식 — 경계의 요청 객체. 그룹을 적지 않았으므로 Default 그룹이다
// @Min · @Max 는 ②의 범위를 미리 봐서 오류를 함께 모으려는 것이고, 지키는 것은 아래 SeatCount 다
// date 가 날짜 꼴인지는 @NotNull 이 보지 않는다 — LocalDate.parse 로 바꾸면서 본다(실험 A)
public record BookingRequest(@NotNull String date, @NotNull @Min(1) @Max(8) Integer seats, @NotBlank @Email String email) {}

// ② 불변식 — 값 객체. 앞에서 걸러졌어야 하는 값이 왔다면 프로그래밍 오류이므로 던진다
public record SeatCount(int value) {
    public SeatCount { if (value < 1 || value > 8) throw new IllegalArgumentException("좌석 수는 1 ~ 8"); }
}

// ③ · ④ 동작에 묶인 규칙 — 명세로. 이름이 유비쿼터스 언어다
Spec<Booking> bookable = new ShowExists(shows).and(new SeatsAvailable(shows)).and(new WithinTierLimit(member));

public Result book(BookingCommand c) {
    Booking candidate = Booking.of(c);                         // ②는 여기서 이미 지켜졌다
    List<Spec<Booking>> rest = bookable.remainderUnsatisfiedBy(candidate);
    if (!rest.isEmpty()) return Result.rejected(rest.stream().map(Spec::name).toList());
    shows.of(candidate).reserve(candidate.seats());            // 마지막 방어선: 남은 좌석을 넘으면 메서드가 던진다
    return Result.ok();
}
```

- 조회 조건으로도 쓰려면 명세를 저장소의 질의로 옮겨야 한다. Spring Data JPA 문서(4.2.1)는 자기의 `Specification`을 "Eric Evans의 책 『Domain Driven Design』의 명세 개념에 바탕을 두고 같은 의미를 따르며, JPA로 기준을 정의하는 API"라고 적는다. 4.0부터는 질의 종류에 묶이지 않는 `PredicateSpecification`도 있다. 다만 이것은 Criteria 술어를 만드는 객체라 메모리의 후보에 `isSatisfiedBy`로 물을 수는 없다. 검증과 조회에 한 규칙을 쓰려면 두 표현을 한 자리에서 만들고 테스트로 맞춘다([10](../10-repositories-and-factories/2-summary.md) 「적용」).
- 회원 등급별 한도처럼 시기마다 바뀌는 인자는 명세의 인자로 넘기고, 어느 판을 썼는지를 남긴다 — [23-versioned-rules-and-effective-dating](../23-versioned-rules-and-effective-dating/2-summary.md).

### 3. 진단

```bash
# 맥락 없는 유효성 메서드(동작 이름이 없는 것)
grep -rn --include=*.java -E 'boolean isValid\(\)|void validate\(\)' src | wc -l
# 같은 조건식이 검증 코드와 질의에 따로 있는가 (예: 연체 판정)
grep -rn --include=*.java -E 'dueDate\.isBefore|due_date <' src | cut -d: -f1 | sort | uniq -c
# 업무 규칙이 요청 객체의 애노테이션에만 있는가 (다른 진입점이 우회)
grep -rn --include=*Request.java -E '@(Min|Max|Future|Past)' src | wc -l
```

```java
// 명세의 두 표현이 같은 답을 내는지: 같은 표본에 isSatisfiedBy 로 거른 것과 저장소 질의 결과를 견준다
assertEquals(sample.stream().filter(spec::isSatisfiedBy).map(Order::id).collect(toSet()),
             orders.satisfying(spec).stream().map(Order::id).collect(toSet()));
```

## 장애 시나리오와 대처

### 1. `isValid()` 하나가 저장을 막는다 → 임시 저장이 안 되고 규칙을 끄는 플래그가 늘어난다

- **현상**: 장바구니를 중간에 저장하려는데 "배송지를 입력하세요"로 막힌다. 고치려고 `validate(boolean skipAddress)` 같은 인자가 붙는다.
- **보이는 형태**: 400류 응답이 미완성 입력에 난다. 검증 메서드의 불리언 인자 · `if (mode == DRAFT)` 분기가 늘어난다.
- **원인**: 동작마다 다른 조건을 맥락 없는 `isValid()` 하나에 모았다(실험 B: 규칙 전부면 `false`, 임시 저장 규칙만이면 통과).
- **대처**: 검사를 동작 이름으로 나눈다(`접수할 수 있는가` · `출고할 수 있는가`). 검사마다 "이것이 실패하면 저장을 막아야 하나"를 묻는다(Fowler). 어느 동작에서든 깨지면 안 되는 것만 불변식으로 남긴다.

### 2. 첫 오류에서 예외 → 사용자가 같은 폼을 여러 번 고쳐 보낸다

- **현상**: 가입 폼에서 오류 하나를 고치면 다음 오류가 나온다.
- **보이는 형태**: 같은 사용자의 같은 요청이 400으로 연달아 실패하고 매번 오류 글이 다르다(실험 A: 5번 만에 통과).
- **원인**: 형식 검사가 첫 실패에서 던진다. 서로 기대지 않는 칸의 오류를 한 번에 알릴 수 있는데 알리지 않는다.
- **대처**: ①과, 형식을 지난 칸의 ②는 모아서 돌려준다(실험 A: 3번). 응답 꼴은 [api-design/04](../../api-design/04-error-format-problem-details/2-summary.md). 생성자 안의 불변식 검사는 그대로 던지게 둔다 — 거기까지 온 무효 값은 프로그래밍 오류다.

### 3. 모으기를 뒤 층까지 밀어붙인다 → NPE나 말이 안 되는 오류

- **현상**: 날짜를 잘못 넣었을 뿐인데 "그날 공연이 없습니다"까지 같이 나오거나 500이 난다.
- **보이는 형태**: `NullPointerException`이 상태 검사에서 난다. 또는 원인 하나에 오류 글 둘.
- **원인**: 앞 층이 실패해 값이 없는데 뒤 층을 돌렸다. 뒤 층은 앞 층이 확인한 상태에 기댄다(Jakarta Validation 5.4.2가 그룹 시퀀스의 까닭으로 드는 것).
- **대처**: 칸 안에서는 형식 → 불변식 차례로, 층 사이에서는 앞 층에 오류가 있으면 멈춘다(실험 A의 `if (note.hasErrors()) return note;`). Jakarta Validation이면 그룹 시퀀스로 차례를 적는다.

### 4. 규칙이 검증 코드와 조회 조건에 따로 있다 → 목록에는 보이는데 실행하면 거절된다

- **현상**: "배정할 수 있는 컨테이너" 목록에서 고른 컨테이너가 배정 단계에서 거절된다. 또는 그 반대로 목록에 안 나오는 것이 직접 요청하면 된다.
- **보이는 형태**: 오류 없음. 목록 질의의 `WHERE`와 도메인 메서드의 조건식이 다르다.
- **원인**: 같은 판정이 두 벌이고 한쪽만 바뀌었다.
- **대처**: 판정을 명세 하나로 두고 검증과 선택이 같은 객체를 쓴다(실험 C의 1 · 2). 질의로 옮긴 표현이 따로 있으면 같은 표본으로 두 결과를 견주는 테스트를 둔다(「적용」 3절).

### 5. 상태 검사만 믿는다 → 동시 요청에 초과 예매 · 중복 가입

- **현상**: 남은 좌석 4인데 6석이 팔렸다. 같은 이메일로 두 계정이 생겼다.
- **보이는 형태**: 요청 각각은 검증을 통과했다. 오류 없음.
- **원인**: ③의 검사와 저장 사이에 다른 요청이 끼어들었다. 검사는 그 순간의 조회 결과일 뿐이다.
- **대처**: 명세 · 서비스의 검사는 안내로 두고, 애그리거트 메서드와 버전 · DB 유니크/체크 제약이 마지막에 지킨다 — [05](../05-aggregates-and-invariants/2-summary.md) 실험 B, 원고 [domain-vs-application-logic](../domain-vs-application-logic/2-summary.md) 「회색지대 2」.

### 6. 명세 과용 → 조건 한 줄마다 클래스, 엔티티 노릇을 하는 명세

- **현상**: if 한 줄이던 조건마다 `XxxSpecification` 클래스가 생기고, 명세에 저장 · 계산 메서드가 붙는다.
- **보이는 형태**: 한 곳에서만 쓰이는 명세 클래스가 다수다. `isSatisfiedBy`를 부르는 곳이 없는 명세가 있다.
- **원인**: 조합 · 재사용 · 설명 가운데 어느 것도 필요 없는 자리에 패턴을 썼다(해석). 이 가운데 `isSatisfiedBy`를 쓰지 않는 명세와 엔티티 노릇을 하는 명세는 논문이 패턴을 다시 생각하라고 한 신호다.
- **대처**: 두 곳 이상(검증과 선택)에서 쓰이거나 못 채운 까닭을 보여 줘야 할 때 꺼낸다. 명세의 책임은 판정과 조합까지다. 나머지는 엔티티 · 정책으로 돌려보낸다.

## 핵심 문장

- 검증은 "판단에 무엇이 필요한가"로 나눈다. 글자만이면 경계, 그 객체만이면 생성자 · 메서드, 조회가 필요하면 애플리케이션 · 도메인 서비스, 유형 · 시기마다 갈리면 정책 · 명세다.
- 서로 기대지 않는 검사의 오류는 모아서 돌려주고, 앞 층에 기대는 검사는 앞 층이 통과한 뒤에만 돌린다(실험: 요청 5번 vs 3번 — 2번이 아닌 까닭이 층 사이의 의존).
- "이 객체는 유효한가"가 아니라 "이 동작을 할 수 있는가"를 묻는다. 어느 동작에서든 깨지면 안 되는 것만 불변식이다.
- 명세는 후보가 조건을 채우는지 답하는 규칙을 후보에서 떼어 낸 객체다. 한 명세를 검증 · 선택 · 주문 제작에 같이 쓰는 것이 이득이다.
- 조합 명세는 잎을 `and` · `or` · `not`으로 엮는다. 구조가 보이므로 못 채운 까닭과 명세끼리의 포함 관계까지 답하게 만들 수 있지만 틀을 짓는 비용이 든다. 한 곳에서만 쓰는 조건은 if로 둔다.
- 명세 · 서비스의 상태 검사는 안내이고, 동시 요청 앞에서 규칙을 지키는 것은 애그리거트 메서드와 DB 제약이다.

## 관련 주제·근거

- 선행
  - [05-aggregates-and-invariants](../05-aggregates-and-invariants/2-summary.md) · [software-design/24-types-as-invariants](../../software-design/24-types-as-invariants/2-summary.md)
  - [08-domain-services-and-policies](../08-domain-services-and-policies/2-summary.md)(읽는 자리 — 이 글은 08 뒤)
  - [01-domain-vs-application-logic](../01-domain-vs-application-logic/2-summary.md) · 원고 [domain-vs-application-logic](../domain-vs-application-logic/2-summary.md)(검증 3분법 · 중복 검사의 해법)
- 후속·연결
  - [10-repositories-and-factories](../10-repositories-and-factories/2-summary.md)(명세를 조회 조건으로 · 규칙이 SQL에 복제됐을 때) · [11-state-machines-in-domain](../11-state-machines-in-domain/2-summary.md)(전이의 가드)
  - [06-anemic-vs-rich-model](../06-anemic-vs-rich-model/2-summary.md)(DB 제약을 마지막 방어선으로) · [23-versioned-rules-and-effective-dating](../23-versioned-rules-and-effective-dating/2-summary.md)
  - [software-design/23-design-by-contract](../../software-design/23-design-by-contract/2-summary.md) · [software-design/27-design-patterns-gof](../../software-design/27-design-patterns-gof/2-summary.md) · [software-design/28-taming-conditionals](../../software-design/28-taming-conditionals/2-summary.md)
  - [api-design/04-error-format-problem-details](../../api-design/04-error-format-problem-details/2-summary.md)(여러 검증 오류의 응답 꼴) · [security/18-injection](../../security/18-injection/2-summary.md)(입력을 질의 · 명령에 넣을 때)
- 글·문서 (모두 2026-12-31에 원문을 열어 확인)
  - Eric Evans · Martin Fowler, "Specifications" — 쓰임 셋, 구현 셋, Subsumption, Partially Satisfied Specification, When Not to Use <https://martinfowler.com/apsupp/spec.pdf>
  - Eric Evans, 『Domain-Driven Design』(2003) 9장 SPECIFICATION · 10장 "Extending SPECIFICATIONS in a Declarative Style" — InformIT 목차로 절 이름만 확인, 본문 미열람 <https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217>
  - Martin Fowler, "ContextualValidation"(2005-12-07) <https://martinfowler.com/bliki/ContextualValidation.html>
  - Martin Fowler, "Replacing Throwing Exceptions with Notification in Validations"(2014-12-09) <https://martinfowler.com/articles/replaceThrowWithNotification.html> · "Notification"(2004-08-09, 저자가 초안 상태라고 밝힌 글) <https://martinfowler.com/eaaDev/Notification.html>
  - Jimmy Bogard, "Validation in a DDD world"(2009-02-15) <https://lostechies.com/jimmybogard/2009/02/15/validation-in-a-ddd-world/>
  - Jakarta Validation 3.1(Final, 2024-03-28) 1.2 Specification goals · 5.4 Group and group sequence · 5.4.2 Group sequence · 6.1 Validator API <https://jakarta.ee/specifications/bean-validation/3.1/jakarta-validation-spec-3.1.html>
  - OWASP Cheat Sheet Series, "Input Validation Cheat Sheet" — syntax와 semantics, 권한은 따로, 정수 변환은 타입만(저장소의 마크다운 원문으로 확인) <https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html>
  - Spring Data JPA 4.2.1 문서 "Specifications" — Evans의 명세 개념에 바탕, `PredicateSpecification`(4.0부터) <https://docs.spring.io/spring-data/jpa/reference/jpa/specifications.html>
  - Java SE 21 API `java.util.function.Predicate` — `and` · `or` · `negate`, 단락 평가 <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/Predicate.html>
- 실험 목록 (JDK 21.0.5 temurin · Linux 7.0 · 단일 파일 실행 `java <파일>.java`, 2026-12-31, 각 3회 같은 출력)
  - A 첫 오류에서 예외 vs 층마다 모으기 — `Layers.java`: 요청 5번 vs 3번
  - B 같은 주문을 세 동작에 — `Context.java`: `isValid()` 하나는 false, 임시 저장은 통과 · 접수와 출고는 서로 다른 까닭으로 거절
  - C 조합 명세 — `Specs.java`: 검증 · 선택 · 못 채운 잎 · 명세끼리의 포섭(true / false) · `or`로 엮으면 못 채운 잎의 목록이 틀리는 것
  - 돌리지 않음: 「적용」 2절의 Jakarta Validation · Spring Data JPA 코드(의존성을 받지 않았다)
