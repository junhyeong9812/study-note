# java/syntax/61 — JUnit Jupiter 테스트와 단언: `@Test`·`assertEquals`·`assertThrows` 와 실패 출력 읽기 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `empty` 와 `callsOnly` 는 통과, `checks` 와 `readsTooFar` 는 실패 — 통과는 「예외 없이 돌아왔다」일 뿐이다

**출력**

```text
Hello, null
|   +-- checks() [X] expected: <Hello, guest> but was: <Hello, null>
|   +-- callsOnly() [OK]
|   +-- readsTooFar() [X] Index 20 out of bounds for length 10
|   '-- empty() [OK]
[         2 tests successful      ]
[         2 tests failed          ]
```

**왜 그런가**

- ★ **통과의 조건은 하나다 — 테스트 메서드에서 예외가 올라오지 않는 것.** `empty` 는 몸이 비어 있어도 통과한다.
- ★ **`callsOnly` 는 틀린 값을 화면에 찍고도 통과한다.** `Hello, null` 은 맞는 인사말이 아니지만, 그 값을 기대와 견주는 단언이 없어 예외가 나오지 않았다. 같은 호출을 단언으로 견준 `checks` 는 실패했다 — 호출만 하는 테스트는 「예외가 나지 않는다」까지만 확인한다.
- **부르는 것은 Jupiter 엔진이다.** 런처가 클래스를 고르고, 엔진이 실행 중에 `@Test` 표시가 붙은 메서드를 찾아 부른다. `@Test` 는 런타임까지 남는 표시일 뿐 스스로는 아무 일도 하지 않는다.
- **두 실패는 엔진에게 같은 종류다.** `checks` 는 단언이 던진 `AssertionFailedError`, `readsTooFar` 는 `String.charAt` 이 던진 `StringIndexOutOfBoundsException` 인데, Jupiter 는 잡히지 않은 예외를 둘로 가르지 않고 실패로 센다(가정이 맞지 않아 던진 예외만 중단이 된다). 가르는 것은 IDE 나 XML 보고서 같은 도구 쪽이다.
- `readsTooFar` 의 실패 목록은 스택이 열 줄에서 잘려 JDK 의 줄만 보였다. 테스트 줄은 XML 보고서에 있었다.

### 2. 찾은 5 · 건너뜀 1 · 시작 4 · 중단 1 · 통과 1 · 실패 2 · 종료 코드 1

**출력**

```text
|   +-- onlyOnCi() [A] Assumption failed: assumption is not true
|   +-- appliesDiscount() [S] 할인 규칙이 정해진 뒤에 켠다
|   +-- countsItems() [OK]
|   +-- averageOfEmptyCart() [X] / by zero
|   '-- sumsPrices() [X] expected: <3000> but was: <2000>

  JUnit Jupiter:CartTest:averageOfEmptyCart()
    => java.lang.ArithmeticException: / by zero
       Cart.average(Cart.java:20)
       CartTest.averageOfEmptyCart(CartTest.java:27)
  JUnit Jupiter:CartTest:sumsPrices()
    => org.opentest4j.AssertionFailedError: expected: <3000> but was: <2000>
       org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:569)
       CartTest.sumsPrices(CartTest.java:21)
exit 1
```

**왜 그런가**

- **`countsItems` 통과.** 항목 수는 맞다.
- **`sumsPrices` 실패.** `total()` 의 반복이 1 부터 시작해 첫 항목 1000 을 빠뜨린다. 예외는 `AssertionFailedError` 이고, 스택에서 볼 줄은 내 클래스가 처음 나오는 `CartTest.java` 의 단언 줄이다. 메시지의 뒤쪽 값 2000 이 코드가 낸 값이다.
- **`averageOfEmptyCart` 실패.** 단언까지 가지도 못하고 `total() / prices.size()` 가 0 으로 나눠 `ArithmeticException` 을 던졌다. 스택의 첫 줄이 `Cart.java` 다 — 던진 곳부터 본다.
- **`appliesDiscount` 건너뜀.** `@Disabled` 라 몸의 `assertEquals(1, 2)` 는 돌지 않는다. 적어 둔 까닭이 그 줄에 찍힌다.
- **`onlyOnCi` 중단.** `assumeTrue` 가 거짓이라 `TestAbortedException` 이 던져졌고, 엔진은 이 예외를 실패로 세지 않는다. 그 아래의 `assertEquals(1, 2)` 는 돌지 않았다.
- ★ **덧셈으로 확인한다.** 5 = 건너뜀 1 + 시작 4, 시작 4 = 중단 1 + 통과 1 + 실패 2.
- ★ **「실패 2」만 보면 두 개를 모른다.** 건너뜀 하나와 중단 하나는 틀린 단언을 품은 채 실패로 세지지 않았다.
- **종료 코드 1** — 실패한 테스트가 있으면 런처는 1 로 끝난다.

### 3. `a` 는 메시지 뒤에 두 값, `b` 는 두 값이 뒤바뀌고, `c` 는 `true`/`false` 뿐이다 — `eager` 3 · `lazy` 1

**출력**

```text
a  두 항목의 합 ==> expected: <3000> but was: <2000>
b  expected: <2000> but was: <3000>
c  expected: <true> but was: <false>
eager=3 lazy=1
```

**왜 그런가**

- **`assertEquals` 는 첫 인자를 기대, 둘째를 실제로 적는다.** `a` 는 바르게 읽힌다. 직접 준 메시지는 ` ==> ` 앞에 붙는다.
- ★ **`b` 가 읽는 사람을 틀린 쪽으로 이끈다.** 「2000 이어야 하는데 3000 이 나왔다」로 읽히지만 실제로 코드가 낸 값은 2000 이다. 통과와 실패는 같아서 실패하기 전에는 드러나지 않는다.
- ★ **`c` 는 값을 알려 주지 못한다.** `total() == 3000` 이 호출 전에 `false` 로 계산돼 단언이 받은 것은 `false` 하나다.
- **`eager` 는 3, `lazy` 는 1 이다.** `describeEager()` 는 인자라서 단언이 통과하든 말든 호출 전에 평가된다(세 번). 람다로 준 쪽은 실패했을 때만 불린다(`failsOnce` 의 한 번).
- **차이는 Java 의 규칙에서 온다.** 메서드의 인자는 호출 전에 평가되고, 람다의 몸은 누가 불러야 돈다. JUnit 은 `Supplier` 를 받는 형태를 하나 더 열어 뒀을 뿐이다.

### 4. (가) · (라)만 통과 — 타입 이름과 해시가 붙는 것은 (나)와 (마)이고 「글자로는 같다」는 신호다

**출력**

```text
(가) 통과
(나) expected: java.lang.Long@312ab28e<1> but was: java.lang.Integer@55342f40<1>
(다) expected: <0.3> but was: <0.30000000000000004>
(라) 통과
(마) expected: [I@1e7aa82b<[1, 2, 3]> but was: [I@3b2c0e88<[1, 2, 3]>
(바) array contents differ at index [1], expected: <2> but was: <9>
```

**왜 그런가**

- **(가)** — 두 인자가 `long` 끼리의 비교로 풀려 1 과 1 이 같다.
- **(나)** — 객체로 넘기면 `Long.equals(Integer)` 이고 타입이 달라 거짓이다.
- ★ **(나)와 (마)의 꼴** — 두 값을 글자로 바꾼 것이 같으면 메시지가 타입 이름과 식별 해시를 앞에 붙인다. 이 꼴을 보면 값이 아니라 타입((나))이나 같음의 종류((마))를 의심한다. `@` 뒤의 수는 실행마다 다르다.
- **(다)와 (라)** — `0.1 + 0.2` 는 `0.30000000000000004` 다. 오차 없는 비교는 `Double.doubleToLongBits` 의 값이 같아야 통과하고, 셋째 인자로 허용 오차를 주면 차이가 그 안일 때 통과한다.
- **(마)** — 배열은 `equals` 를 재정의하지 않아 내용이 같아도 다른 객체면 다르다.
- **(바)와 견주면** — (마)를 `assertArrayEquals` 로 바꾸면 통과한다. (바)는 원소를 하나씩 견줘 처음 다른 자리의 번호(1)와 그 자리의 두 값을 알려 준다.

### 5. `first` · `fifth` 는 실패, `second` · `third` · `fourth` 는 통과 — `third` 와 `fourth` 가 검사하지 못하고 통과한다

**출력**

```text
|   +-- fourth() [OK]
|   +-- second() [OK]
|   +-- fifth() [X] insufficient balance: 100
|   +-- first() [X] Expected java.lang.IllegalStateException to be thrown, but nothing was thrown.
|   '-- third() [OK]
```

**왜 그런가**

- **`first` 실패** — `withdrawUnchecked` 는 아무것도 던지지 않는다. `assertThrows` 는 이것을 실패로 알린다. 검사가 제 일을 한 경우다.
- **`second` 통과** — 던져진 `IllegalArgumentException` 은 `RuntimeException` 의 하위 타입이고 `assertThrows` 는 하위 타입도 받는다. 「`IllegalStateException` 이 나온다」고 잘못 알고 있어도 이 테스트는 알려 주지 않는다 — 기대를 넓게 적을수록 테스트가 말해 주는 것이 줄어든다.
- ★ **`third` 통과** — 잔액 100 에서 500 이 빠져나갔는데도 통과한다. 예외가 없으니 `catch` 블록이 돌지 않았고, 그 안의 단언도 돌지 않았다.
- ★ **`fourth` 통과** — 람다의 첫 줄 `new Account(-100)` 이 `IllegalArgumentException` 을 던져 `withdrawUnchecked(-1)` 에는 닿지도 않았다. 기대한 타입이 같아 통과했을 뿐이다.
- **`fifth` 실패** — `throws Exception` 은 기대가 아니다. 올라온 `IllegalStateException` 이 그대로 실패가 됐다.
- **`third` 를 바르게 쓰면**

```java
@Test void third() {
    Account account = new Account(100);
    IllegalStateException thrown =
            assertThrows(IllegalStateException.class, () -> account.withdrawUnchecked(500));
    assertEquals("insufficient balance: 100", thrown.getMessage());
    assertEquals(100, account.balance());
}
```

  이 꼴은 `first` 와 같은 까닭으로 실패해 버그를 알린다. 옛 꼴을 살리려면 `try` 블록의 끝에 `fail("…")` 을 넣는다.

### 6. `oneByOne` 은 한 칸, `grouped` 와 `whole` 은 두 칸 다

**출력**

```text
oneByOne  expected: <3000> but was: <2000>
grouped   영수증 (2 failures)
            org.opentest4j.AssertionFailedError: expected: <3000> but was: <2000>
            org.opentest4j.AssertionFailedError: expected: <KRW> but was: <USD>
whole     expected: <Receipt[itemCount=2, total=3000, currency=KRW]> but was: <Receipt[itemCount=2, total=2000, currency=USD]>
```

**왜 그런가**

- ★ **단언의 실패는 예외다.** `oneByOne` 은 둘째 단언이 던진 순간 메서드를 빠져나가 셋째 줄이 돌지 않는다. 통화가 틀렸다는 것은 합계를 고친 다음 실행에서야 보인다.
- **`assertAll` 은 람다마다 따로 돌리고 예외를 모은다.** 하나가 던져도 나머지를 마저 돌린 뒤, 모은 실패를 `MultipleFailuresError` 하나로 던진다. 제목으로 준 `영수증` 과 실패의 수가 첫 줄에 찍힌다.
- **`whole` 은 `record` 가 만들어 준 `equals` 와 `toString` 에 기댄다.** `equals` 가 모든 칸을 견주고, 실패 메시지는 `toString` 으로 두 객체의 모든 칸을 찍는다. 다만 어느 칸이 다른지는 두 글을 눈으로 견줘 찾아야 한다.

### 7. 셋 다 `counter = 2`, `created = 3` — 준비가 던지면 몸은 돌지 않고 `close` 는 돈다

**출력**

```text
second  counter = 2
first   counter = 2
third   counter = 2
created = 3
open
close
open
close
|   +-- one() [X] fixture not ready
|   '-- two() [X] fixture not ready
```

**왜 그런가**

- ★ **테스트 메서드마다 `LifecycleTest` 객체를 새로 만든다.** 새 객체의 `counter` 는 0 이고, `@BeforeEach` 가 1 로, 테스트가 2 로 올린다. 앞 테스트가 올린 값은 그 객체와 함께 버려진다.
- **차례와 상관없다.** 이 실행은 `second` 가 먼저 돌았지만 값은 모두 같다. 인스턴스 필드만 쓰는 테스트는 도는 차례에 기대지 않는다.
- **`created` 는 `static` 이라 남는다.** 생성자가 세 번 불려 3 이다.
- **`afterAll` 이 `static` 인 까닭** — 객체가 테스트마다 바뀌므로 「클래스에 한 번」 도는 메서드를 붙일 객체가 없다. 기본값에서 `@BeforeAll` · `@AfterAll` 은 `static` 이다.
- ★ **`BrokenSetupTest`** — `open` 이 던지면 그 테스트는 실패이고 `one body` · `two body` 는 찍히지 않는다. `close` 는 두 번 다 찍혔다(이 판의 관찰). 실패의 스택은 테스트 메서드가 아니라 `BrokenSetupTest.open` 을 가리킨다 — 여러 테스트가 같은 메시지로 함께 실패하면 준비 메서드를 먼저 본다.

### 8. 반복문은 1건(어느 행인지 모른다), 매개변수 테스트는 2건(행과 입력까지) — 찾은 테스트는 6

**출력**

```text
|   +-- feeByTotal(int, int) [OK]
|   | +-- [1] orderTotal = "0", expectedFee = "3000" [OK]
|   | +-- [2] orderTotal = "49999", expectedFee = "3000" [OK]
|   | +-- [3] orderTotal = "50000", expectedFee = "0" [X] expected: <0> but was: <3000>
|   | +-- [4] orderTotal = "50001", expectedFee = "0" [OK]
|   | '-- [5] orderTotal = "90000", expectedFee = "1" [X] expected: <1> but was: <0>
|   '-- loopInOneTest() [X] expected: <0> but was: <3000>
[         6 tests found           ]
```

**왜 그런가**

- ★ **반복문은 첫 실패에서 멈춘다.** 셋째 행의 단언이 던져 넷째 · 다섯째 행은 돌지 않았다. 메시지 `expected: <0> but was: <3000>` 에는 행의 번호도 입력도 없다.
- ★ **매개변수 테스트는 행마다 따로 돈다.** 다섯 행이 모두 돌았고 실패한 둘이 입력과 함께 찍혔다.
- **셋째 행은 `Shipping` 이 틀렸다.** 규칙은 「5만 원 이상 무료」인데 코드는 `> 50000` 이라 정확히 50000 일 때 3000 을 낸다.
- **다섯째 행은 테스트가 틀렸다.** 90000 원의 배송비는 0 이 맞고 기대값 1 이 잘못 적혔다. 실패가 언제나 검사 대상의 잘못은 아니다 — 메시지의 두 값 가운데 어느 쪽이 규칙에 맞는지를 본다.
- **찾은 테스트는 6 이다.** 반복문 테스트 1 + 행 5. 매개변수 테스트의 메서드 자체는 테스트가 아니라 행들의 묶음으로 센다.
- **메서드 줄의 통과 표시** — 「행들을 돌리는 일이 끝났다」는 뜻이다. 그 아래 행에 실패가 있어도 붙는다. 행의 줄을 본다.

### 9. 첫 실행은 1개를 찾아 실패 · 종료 코드 1, 둘째 실행은 0개를 찾고 종료 코드 0

**출력**

```text
(첫 실행)
(1) [WARNING] @Test method 'private void CalcTest.privateMethod()' must not be private. It will not be executed.
(2) [WARNING] @Test method 'static void CalcTest.staticMethod()' must not be static. It will not be executed.
(3) [WARNING] @Test method 'int CalcTest.returnsValue()' must not return a value. It will not be executed.
|   '-- annotated() [X] expected: <4> but was: <5>
[         1 tests found           ]
exit 1

(둘째 실행)
[         0 tests found           ]
[         0 tests failed          ]
exit 0
```

**왜 그런가**

- **첫 실행에서 테스트는 `annotated` 하나다.** `notAnnotated` 와 `testTwice` 는 `@Test` 가 없어 테스트가 아니다 — 이름은 보지 않고, 아무 글도 나오지 않는다. `private` · `static` · 값을 돌려주는 `@Test` 메서드는 규칙을 어겨 빠지고, 이 셋에는 경고가 나온다.
- ★ **둘째 실행은 클래스를 열어 보지도 않았다.** `--scan-classpath` 로 클래스패스를 스캔하는 런처는 이름이 `Test` 로 시작하거나 `Test` · `Tests` 로 끝나는 클래스만 고른다(기본 무늬 `^(Test.*|.+[.$]Test.*|.*Tests?)$`). `CalcCheck` 는 그 무늬에 맞지 않는다.
- ★ **찾은 것이 0 이면 실패도 0 이고 종료 코드는 0 이다.** 런처는 테스트를 못 찾은 것을 기본으로는 오류로 보지 않는다.
- **빨간불로 만드는 길 둘** — 클래스 이름을 무늬에 맞게 바꾸거나(`CalcCheckTest` 등) `--select-class=CalcCheck` 로 직접 고르면 테스트가 돌아 실패한다(종료 코드 1). `--fail-if-no-tests` 를 주면 테스트가 돌지는 않지만 종료 코드가 2 가 된다.
- **틀린 구현을 알려 준 것은 첫 실행뿐이다.** 둘째 실행에도 같은 단언이 있었지만 돌지 않았다.

### 10. 돌아간 테스트는 0개다 — 이름을 고쳐도 넷 가운데 실패로 알려지는 것은 하나뿐이다

**출력**

```text
(OrderChecks)
[         0 tests found           ]
[         0 tests failed          ]
exit 0

(OrderTest 로 바꾼 뒤)
|   +-- totalIsSum() [X] expected: <true> but was: <false>
|   +-- rejectsNegativePrice() [OK]
|   '-- rejectsCheckoutOfEmptyOrder() [OK]
[         3 tests found           ]
[         2 tests successful      ]
[         1 tests failed          ]
exit 1
```

**왜 그런가**

- ★ **`tests found` 가 0 이었다.** `OrderChecks` 는 런처의 기본 이름 무늬에 맞지 않아 열리지 않았다. 「실패 0」과 종료 코드 0 은 찾은 것이 0 일 때도 참이다.
- **이름을 바꾼 뒤** — `totalIsSum` 실패 · `rejectsNegativePrice` 통과 · `rejectsCheckoutOfEmptyOrder` 통과 · `discountIsTenPercent` 는 `@Test` 가 없어 돌지 않는다.
- **`rejectsNegativePrice`** 는 음수 가격이 막히지 않는 것을 놓친다. `add(-1)` 이 아무것도 던지지 않아 `catch` 블록의 단언이 돌지 않았다.
- **`rejectsCheckoutOfEmptyOrder`** 는 빈 주문의 결제가 막히지 않는 것을 놓친다. `Order.load` 가 `null` 을 돌려줘 `order.checkout()` 이 `NullPointerException` 을 던졌고, `Exception.class` 는 그것도 받는다. 람다가 준비까지 품은 것과 기대를 넓게 적은 것이 겹쳤다.
- **`discountIsTenPercent`** 는 할인이 적용되지 않는 것을 놓친다. 경고도 없이 빠진다.
- **`totalIsSum`** 은 합계가 틀린 것을 잡지만, `assertTrue` 라서 나온 값이 2000 이라는 것을 알려 주지 못한다.
- **고쳐 쓰면** — 클래스 이름을 `OrderTest` 로 하고 런처에 `--fail-if-no-tests` 를 더한다. `totalIsSum` 은 `assertEquals(3000, twoItems().total())`, `rejectsNegativePrice` 는 `assertThrows(IllegalArgumentException.class, () -> order.add(-1))`, `discountIsTenPercent` 에는 `@Test` 를 붙이고, `rejectsCheckoutOfEmptyOrder` 는 람다 밖에서 `new Order()` 로 빈 주문을 만든 뒤 `assertThrows(IllegalStateException.class, () -> order.checkout())` 으로 쓴다. 그렇게 고친 넷은 모두 실패해 `Order` 의 네 버그를 하나씩 알린다.
- ★ **초록불은 「찾은 테스트가, 그 단언이 확인한 것에 한해, 어긋나지 않았다」까지만 말한다.** 찾은 수와 건너뜀 · 중단을 함께 보고, 통과한 테스트가 검사하려던 호출에 실제로 닿았는지를 읽어야 한다.

## 실행 환경

이 파일의 출력은 모두 Temurin **JDK 21.0.5** 에서 **JUnit 6.1.3** 의 콘솔 런처(`--disable-ansi-colors --details-theme=ascii`)로 실제로 돌려 받은 것이다.
출력에서는 엔진 셋의 줄 · `MethodSource […]` 줄 · 컨테이너의 수 · 걸린 시간을 뺐다. 객체의 식별 해시와 테스트가 찍히는 차례는 **관찰이지 보장이 아니다**.
10번의 「고친 넷은 모두 실패한다」도 고친 파일을 돌려 확인했다(찾은 4 · 실패 4 · 종료 코드 1).
