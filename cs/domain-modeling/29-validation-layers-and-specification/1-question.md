# domain-modeling/29-validation-layers-and-specification — 질문

## 질문

1. (왜) 아래는 공연 예매 요청 하나와 그 요청에 거는 검사 넷이다. 검사마다 "판단하는 데 무엇을 알아야 하나"를 적고, 그에 따라 어느 자리에서 검사할지 정하라. 넷을 전부 컨트롤러에 두면, 또는 전부 엔티티의 `isValid()`에 두면 각각 무엇이 깨지나?
   ```text
   요청 { date: "2027-13-40", seats: "0", email: "kim-at-example.com" }

   가. date 가 날짜 꼴인가
   나. seats 가 1 ~ 8 인가
   다. 그날 남은 좌석이 요청한 수 이상인가
   라. 이 회원 등급이 한 번에 예매할 수 있는 좌석 수 안인가 (등급 · 시기마다 다르다)
   ```
2. (경계) 요청의 `seats` 문자열을 `Integer.parseInt`로 정수로 바꾸는 데 성공했다. 이 시점에 확인된 것과 아직 확인되지 않은 것은 무엇인가? OWASP "Input Validation Cheat Sheet"가 나누는 두 종류의 검사로 설명하라. 같은 문서가 입력 검증과 따로 확인하라고 한 것은 무엇이고 왜 따로인가?
3. (예측) 아래 검사 일곱 개를 위에서부터 차례로 돈다. (가) 방식은 처음 실패한 검사에서 예외를 던진다. (나) 방식은 오류를 모으되, ① ~ ⑤ 가운데 오류가 하나라도 있으면 ⑥ · ⑦은 돌리지 않는다(④는 ②를, ⑤는 ①을 지난 칸에만 돈다). 고객은 돌아온 오류에 해당하는 칸만 고쳐 다시 보낸다 — `date`는 `2027-01-15`로, `email`은 `kim@example.com`으로, 범위 오류가 난 `seats`는 `6`으로, 좌석이 모자란다는 오류가 난 `seats`는 `4`로. 그날 남은 좌석은 4다. 두 방식에서 통과할 때까지 요청을 각각 몇 번 보내나? (나)가 두 번에 끝나지 않는 까닭은?
   ```text
   처음 요청 { date: "2027-13-40", seats: "0", email: "kim-at-example.com" }

   ① date 가 날짜 꼴인가
   ② seats 가 정수인가
   ③ email 에 @ 가 있는가
   ④ seats 가 1 ~ 8 인가
   ⑤ date 가 오늘(2026-12-31)보다 앞이 아닌가
   ⑥ 그날 공연이 있는가
   ⑦ 그날 남은 좌석 >= seats 인가
   ```
4. (왜) 아래처럼 바깥에서 들어온 요청을 검사하면서 실패마다 예외를 던지는 코드에 대해, Fowler "Replacing Throwing Exceptions with Notification in Validations"가 드는 문제 둘은 무엇인가? 대신 쓰라는 Notification은 어떤 객체인가? 같은 글이 검증 실패에 예외를 써도 된다고 한 경우는 언제이고, 이 주제의 네 층 가운데 어디가 그 경우에 해당하나?
   ```java
   public void check() {
       if (date == null) throw new IllegalArgumentException("date is missing");
       if (numberOfSeats == null) throw new IllegalArgumentException("number of seats cannot be null");
       if (numberOfSeats < 1) throw new IllegalArgumentException("number of seats must be positive");
   }
   ```
5. (예측) 아래 주문을 (1) 규칙 넷을 전부 검사하는 `isValid()` 하나와 (2) 동작마다 고른 규칙 묶음에 각각 대 본다. (1)의 답과, (2)에서 세 동작 각각의 결과(되는가, 안 되면 무엇 때문인가)를 예측하라. `isValid()`가 "저장해도 되는가"의 자리에 놓여 있으면 어떤 요구를 들어줄 수 없게 되나? Fowler "ContextualValidation"과 Bogard "Validation in a DDD world"는 이 질문을 어떻게 바꿔 물으라고 하나?
   ```text
   주문 { customer: "kim", lines: ["sku-1"], phone: 없음, address: 없음 }

   규칙 넷: 고객이 있다 / 주문 줄이 하나 이상 / 연락처가 있다 / 배송지가 있다

   임시 저장 = 고객이 있다
   주문 접수 = 고객이 있다 + 주문 줄이 하나 이상 + 연락처가 있다
   출고 지시 = 고객이 있다 + 주문 줄이 하나 이상 + 배송지가 있다
   ```
6. (왜) Evans · Fowler "Specifications" 논문이 말하는 명세의 핵심 생각은 무엇을 무엇에서 떼어 내는 것인가? 명세가 가지는 중심 메서드는? 논문이 드는 쓰임 셋을 예 하나씩과 함께 적고, 한 명세를 여러 쓰임에 같이 쓸 때 얻는 것을 설명하라. 논문이 "패턴을 다시 생각하라"고 한 신호는 무엇인가?
7. (비교) 명세의 구현 셋 — Hard Coded · Parameterized · Composite — 의 좋은 점과 대가를 견줘라. 아래 두 줄은 같은 규칙을 Java의 `Predicate` 람다와 조합 명세로 각각 쓴 것이다. 조합(and · or · not)만 보면 `Predicate`에도 있는데, 람다 쪽에서 할 수 없는 일은 무엇인가?
   ```java
   Predicate<Container> a = c -> c.minTemp() <= -18 && c.sanitary() && c.sealed();
   Spec<Container>      b = new MaxTemp(-18).and(new Sanitary()).and(new Sealed());
   ```
8. (예측) 컨테이너 넷과 명세 둘이 아래와 같다. `minTemp`는 그 컨테이너가 유지할 수 있는 가장 낮은 온도다. (1) 각 명세를 채우는 컨테이너를 골라라. (2) C2가 냉동식품 명세에서 못 채운 잎은 무엇인가? (3) 컨테이너를 하나도 보지 않고 답하라 — "냉동식품 명세는 냉장육 명세의 특수한 경우인가"와 그 반대는 각각 참인가 거짓인가? `and`로 만든 명세와 그 항 사이에는 어떤 관계가 성립하나?
   ```text
   C1  minTemp = -20  위생 통과  봉인됨
   C2  minTemp = -5   위생 통과  봉인 안 됨
   C3  minTemp = -20  위생 미통과 봉인됨
   C4  minTemp = 5    위생 미통과 봉인 안 됨

   냉장육   = MaxTemp(-4)  and Sanitary                  (MaxTemp(n): minTemp <= n 이면 참)
   냉동식품 = MaxTemp(-18) and Sanitary and Sealed
   ```
9. (장애 진단) 화면의 "배정할 수 있는 컨테이너" 목록에서 고른 컨테이너가 배정 단계에서 "보관 조건을 채우지 못함"으로 거절된다. 오류 로그는 없다. 코드를 보니 아래 둘이 따로 있다. 원인은 무엇이고, 구조를 어떻게 바꾸나? 질의 표현을 따로 둘 수밖에 없다면 어떤 테스트로 지키나?
   ```text
   목록 질의:   SELECT * FROM container WHERE min_temp <= -4
   배정 메서드: if (container.minTemp() > -4 || !container.sanitary()) throw new IllegalStateException("보관 조건을 채우지 못함");
   ```
10. (연결) 남은 좌석이 4인 공연에 3석 요청 둘이 거의 동시에 들어왔다. 두 요청 모두 "남은 좌석 ≥ 요청 수" 명세를 통과했고 좌석은 6석이 팔렸다. 명세는 참이라고 답했는데 왜 규칙이 깨졌나? 네 층 가운데 이 검사가 속한 층의 검사는 어떤 지위로 봐야 하고, 규칙을 끝에서 지키는 것은 무엇인가? 같은 까닭으로, 명세가 엔티티의 불변식 자리를 대신할 수 없는 이유를 설명하라.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
