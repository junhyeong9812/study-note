# java/syntax/61 — JUnit Jupiter 테스트와 단언: `@Test`·`assertEquals`·`assertThrows` 와 실패 출력 읽기 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. ★ 이 네 테스트 가운데 통과하는 것은 무엇이고, 「통과」는 무엇을 뜻하는가 (예측)

```java
class Greeter {
    static String greet(String name) {
        return "Hello, " + name;
    }
}
```

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class GreeterTest {
    @Test
    void empty() {
    }

    @Test
    void callsOnly() {
        String greeting = Greeter.greet(null);
        System.out.println(greeting);
    }

    @Test
    void checks() {
        assertEquals("Hello, guest", Greeter.greet(null));
    }

    @Test
    void readsTooFar() {
        Greeter.greet("Kim").charAt(20);
    }
}
```

조건 — 이름이 `null` 이면 `Hello, guest` 를 돌려주는 것이 맞는 동작이라고 하자.

- 네 테스트는 각각 통과인가 실패인가?
- `callsOnly` 가 화면에 찍는 글은 맞는 인사말인가? 그 테스트의 결과와 나란히 놓으면 무엇을 알 수 있는가?
- 이 파일에는 `main` 이 없다. 네 메서드를 부르는 것은 누구이고 무엇을 보고 찾는가?
- `checks` 와 `readsTooFar` 가 끝나는 방식은 엔진에게 서로 다른 종류인가?

2. ★ 이 실행의 요약 여섯 줄과 종료 코드는 무엇인가 (예측)

```java
import java.util.ArrayList;
import java.util.List;

class Cart {
    private final List<Integer> prices = new ArrayList<>();

    void add(int price) {
        if (price < 0) throw new IllegalArgumentException("price must not be negative: " + price);
        prices.add(price);
    }

    int count() { return prices.size(); }

    int total() {
        int sum = 0;
        for (int i = 1; i < prices.size(); i++) sum += prices.get(i);
        return sum;
    }

    int average() { return total() / prices.size(); }
}
```

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

class CartTest {
    @Test
    void countsItems() {
        Cart cart = new Cart();
        cart.add(1000);
        cart.add(2000);
        assertEquals(2, cart.count());
    }

    @Test
    void sumsPrices() {
        Cart cart = new Cart();
        cart.add(1000);
        cart.add(2000);
        assertEquals(3000, cart.total());
    }

    @Test
    void averageOfEmptyCart() {
        Cart cart = new Cart();
        assertEquals(0, cart.average());
    }

    @Test
    @Disabled("할인 규칙이 정해진 뒤에 켠다")
    void appliesDiscount() {
        assertEquals(1, 2);
    }

    @Test
    void onlyOnCi() {
        assumeTrue("CI".equals(System.getenv("E1_ENV")));
        assertEquals(1, 2);
    }
}
```

조건 — 환경 변수 `E1_ENV` 는 없다. 콘솔 런처로 이 클래스 하나를 돌린다.

- 다섯 테스트의 상태는 각각 무엇인가?
- 요약의 찾은 수 · 건너뜀 · 시작 · 중단 · 통과 · 실패는 각각 몇이고 런처의 종료 코드는 몇인가?
- 실패한 테스트마다 올라온 예외의 타입은 무엇이고, 스택에서 어느 파일의 줄부터 보는가?
- 요약에서 「실패한 수」만 보는 사람이 모르고 지나가는 테스트는 몇 개인가?

3. ★ 세 단언의 실패 메시지는 각각 무엇이고, 메시지를 만드는 메서드는 몇 번 불리는가 (예측)

```java
static int total() { return 2000; }   // 맞는 값은 3000 이다

@Test void a() { assertEquals(3000, total(), "두 항목의 합"); }
@Test void b() { assertEquals(total(), 3000); }
@Test void c() { assertTrue(total() == 3000); }
```

```java
static int eager = 0;
static int lazy = 0;
static String describeEager() { eager++; return "eager message"; }
static String describeLazy()  { lazy++;  return "lazy message"; }

@Test void passesThreeTimes() {
    for (int i = 0; i < 3; i++) {
        assertEquals(1, 1, describeEager());
        assertEquals(1, 1, () -> describeLazy());
    }
}

@Test void failsOnce() {
    assertEquals(1, 2, () -> describeLazy());
}
```

- `a` · `b` · `c` 의 실패 메시지는 각각 무엇인가?
- 셋 가운데 읽는 사람을 틀린 쪽으로 이끄는 것은 어느 것이고, 값을 알려 주지 못하는 것은 어느 것인가?
- 두 테스트가 다 돈 뒤 `eager` 와 `lazy` 는 각각 얼마인가?
- 그 차이는 JUnit 의 규칙에서 오는가, Java 의 규칙에서 오는가?

4. 눈으로는 같아 보이는 여섯 줄 — 통과하는 줄은 어느 것인가 (예측)

```java
assertEquals(1L, 1);                                           // (가)
Object a = 1L, b = 1; assertEquals(a, b);                      // (나)
assertEquals(0.3, 0.1 + 0.2);                                  // (다)
assertEquals(0.3, 0.1 + 0.2, 1e-9);                            // (라)
assertEquals(new int[] {1, 2, 3}, new int[] {1, 2, 3});        // (마)
assertArrayEquals(new int[] {1, 2, 3}, new int[] {1, 9, 3});   // (바)
```

- 여섯 줄은 각각 통과인가 실패인가?
- 실패하는 줄 가운데, 메시지의 값 앞에 타입 이름과 `@` 뒤의 16진수가 붙어 나오는 것은 어느 줄인가? 그 꼴은 읽는 사람에게 무엇을 알려 주는가?
- (다)와 (라)는 무엇이 다른가?
- (바)의 메시지는 (마)를 `assertArrayEquals` 로 바꿨을 때와 어떻게 다를 것인가?

5. ★ 다섯 테스트 가운데 검사하려던 것을 검사하지 못하고 통과하는 것은 어느 것인가 (예측)

```java
class Account {
    private int balance;

    Account(int opening) {
        if (opening < 0) throw new IllegalArgumentException("opening balance must not be negative");
        this.balance = opening;
    }

    void withdraw(int amount) {
        if (amount <= 0) throw new IllegalArgumentException("amount must be positive: " + amount);
        if (amount > balance) throw new IllegalStateException("insufficient balance: " + balance);
        balance -= amount;
    }

    void withdrawUnchecked(int amount) { balance -= amount; }

    int balance() { return balance; }
}
```

```java
@Test void first() {
    Account account = new Account(100);
    assertThrows(IllegalStateException.class, () -> account.withdrawUnchecked(500));
}

@Test void second() {
    Account account = new Account(100);
    assertThrows(RuntimeException.class, () -> account.withdraw(-1));
}

@Test void third() {
    Account account = new Account(100);
    try {
        account.withdrawUnchecked(500);
    } catch (IllegalStateException expected) {
        assertEquals("insufficient balance: 100", expected.getMessage());
    }
}

@Test void fourth() {
    assertThrows(IllegalArgumentException.class, () -> {
        Account account = new Account(-100);
        account.withdrawUnchecked(-1);
    });
}

@Test void fifth() throws Exception {
    new Account(100).withdraw(500);
}
```

조건 — 다섯 테스트는 모두 「잘못된 출금은 예외로 막힌다」를 확인하려고 쓴 것이다.

- 다섯 테스트는 각각 통과인가 실패인가?
- 통과하는 것 가운데 막혀야 할 출금이 막히지 않았는데도 통과하는 것은 어느 것이고, 각각 왜 통과하는가?
- `second` 를 쓴 사람이 「금액이 음수면 `IllegalStateException` 이 나온다」고 잘못 알고 있었다면 이 테스트는 그것을 알려 주는가?
- `third` 를 같은 뜻으로 바르게 고쳐 쓰면 어떤 꼴인가?

6. 틀린 칸이 둘인 영수증 — 세 테스트는 각각 몇 칸을 알려 주는가 (예측)

```java
record Receipt(int itemCount, int total, String currency) {}

static Receipt issue() { return new Receipt(2, 2000, "USD"); }

@Test void oneByOne() {
    Receipt receipt = issue();
    assertEquals(2, receipt.itemCount());
    assertEquals(3000, receipt.total());
    assertEquals("KRW", receipt.currency());
}

@Test void grouped() {
    Receipt receipt = issue();
    assertAll("영수증",
            () -> assertEquals(2, receipt.itemCount()),
            () -> assertEquals(3000, receipt.total()),
            () -> assertEquals("KRW", receipt.currency()));
}

@Test void whole() {
    assertEquals(new Receipt(2, 3000, "KRW"), issue());
}
```

- 세 테스트는 모두 실패한다. 실패 출력에서 틀린 칸을 각각 몇 개 알 수 있는가?
- `oneByOne` 이 그 수인 까닭은 단언의 실패가 무엇이기 때문인가?
- `grouped` 는 어떻게 나머지 람다까지 돌릴 수 있는가?
- `whole` 이 한 줄로 되는 것은 `record` 의 무엇 덕분인가?

7. ★ `counter` 는 세 번 각각 얼마로 찍히고, 준비가 예외를 던지면 무엇이 도는가 (예측)

```java
class LifecycleTest {
    static int created = 0;
    private int counter = 0;

    LifecycleTest() { created++; }

    @BeforeEach void beforeEach() { counter++; }

    @Test void first()  { counter++; System.out.println("first   counter = " + counter); }
    @Test void second() { counter++; System.out.println("second  counter = " + counter); }
    @Test void third()  { counter++; System.out.println("third   counter = " + counter); }

    @AfterAll static void afterAll() { System.out.println("created = " + created); }
}
```

```java
class BrokenSetupTest {
    @BeforeEach void open()  { System.out.println("open"); throw new IllegalStateException("fixture not ready"); }
    @AfterEach  void close() { System.out.println("close"); }
    @Test void one() { System.out.println("one body"); }
    @Test void two() { System.out.println("two body"); }
}
```

- `LifecycleTest` 의 세 테스트가 찍는 `counter` 는 각각 얼마이고 `created` 는 얼마인가?
- 그 값은 테스트가 도는 차례에 따라 달라지는가?
- `afterAll` 이 `static` 인 까닭은 무엇인가?
- `BrokenSetupTest` 에서 찍히는 줄은 무엇이고 두 테스트의 상태는 무엇인가? 실패의 스택은 어느 메서드를 가리키는가?

8. ★ 같은 다섯 행 — 반복문 테스트와 매개변수 테스트는 실패를 각각 몇 건 알려 주는가 (예측)

```java
class Shipping {
    static int fee(int orderTotal) {
        if (orderTotal < 0) throw new IllegalArgumentException("negative total");
        if (orderTotal > 50000) return 0;
        return 3000;
    }
}
```

```java
@Test void loopInOneTest() {
    int[][] rows = { {0, 3000}, {49999, 3000}, {50000, 0}, {50001, 0}, {90000, 1} };
    for (int[] row : rows) assertEquals(row[1], Shipping.fee(row[0]));
}

@ParameterizedTest
@CsvSource({ "0, 3000", "49999, 3000", "50000, 0", "50001, 0", "90000, 1" })
void feeByTotal(int orderTotal, int expectedFee) {
    assertEquals(expectedFee, Shipping.fee(orderTotal));
}
```

조건 — 배송비의 규칙은 「주문 합계가 5만 원 이상이면 무료, 아니면 3000원」이다.

- 두 테스트는 실패를 각각 몇 건 알려 주고, 알려 준 글에서 어느 행인지를 알 수 있는가?
- 실패한 행들 가운데 `Shipping` 이 틀린 것과 테스트의 기대값이 틀린 것을 가려라.
- 이 두 메서드만 돌리면 요약의 「tests found」는 몇인가?
- 트리에서 `feeByTotal(int, int)` 줄 자체에는 통과 표시가 붙는다. 그 표시는 무엇을 뜻하는가?

9. ★ 이 두 실행의 「tests found」와 종료 코드는 각각 무엇인가 (경계)

```java
class Calc { static int twice(int n) { return n + n + 1; } }
```

```java
class CalcTest {
    @Test void annotated() { assertEquals(4, Calc.twice(2)); }

    void notAnnotated() { assertEquals(4, Calc.twice(2)); }

    void testTwice() { assertEquals(4, Calc.twice(2)); }

    @Test private void privateMethod() { assertEquals(4, Calc.twice(2)); }

    @Test static void staticMethod() { assertEquals(4, Calc.twice(2)); }

    @Test int returnsValue() { assertEquals(4, Calc.twice(2)); return 0; }
}
```

```java
class CalcCheck {
    @Test void annotated() { assertEquals(4, Calc.twice(2)); }
}
```

조건 — 첫 실행은 `Calc` 와 `CalcTest` 만, 둘째 실행은 `Calc` 와 `CalcCheck` 만 컴파일해 콘솔 런처에 `--scan-classpath` 하나만 주고 돌린다.

- 첫 실행에서 찾은 테스트는 몇 개이고, 나머지 메서드는 각각 왜 빠지는가? 빠졌다는 것을 알려 주는 글이 나오는 것은 어느 것인가?
- 둘째 실행의 찾은 수와 종료 코드는 무엇이고 왜 그런가?
- 둘째 실행이 빨간불이 되게 하는 방법 둘은 무엇인가?
- `Calc.twice` 는 틀린 구현이다. 두 실행 가운데 그것을 알려 준 것은 어느 쪽인가?

10. ★ 「0 tests failed · exit 0」인 이 테스트 파일이 말해 주지 않는 것은 무엇인가 (연결)

```java
import java.util.ArrayList;
import java.util.List;

class Order {
    private final List<Integer> prices = new ArrayList<>();

    static Order load(String id) { return null; }

    void add(int price) { prices.add(price); }

    int total() {
        int sum = 0;
        for (int i = 1; i < prices.size(); i++) sum += prices.get(i);
        return sum;
    }

    int discounted() { return total(); }

    void checkout() { }
}
```

```java
class OrderChecks {
    private Order twoItems() {
        Order order = new Order();
        order.add(1000);
        order.add(2000);
        return order;
    }

    @Test
    void totalIsSum() {
        assertTrue(twoItems().total() == 3000);
    }

    @Test
    void rejectsNegativePrice() {
        Order order = new Order();
        try {
            order.add(-1);
        } catch (IllegalArgumentException expected) {
            assertEquals("price must not be negative", expected.getMessage());
        }
    }

    void discountIsTenPercent() {
        assertEquals(2700, twoItems().discounted());
    }

    @Test
    void rejectsCheckoutOfEmptyOrder() {
        assertThrows(Exception.class, () -> {
            Order order = Order.load("empty-order");
            order.checkout();
        });
    }
}
```

조건 — 팀은 콘솔 런처를 `--scan-classpath` 로 돌리고 출력의 마지막 두 줄 `[ 0 tests failed ]` 와 `exit 0` 만 본다. `Order` 가 지켜야 할 규칙은 넷이다 — 합계는 모든 항목의 합, 음수 가격은 `IllegalArgumentException`, 할인가는 합계의 90%, 빈 주문의 결제는 `IllegalStateException`.

- 이 실행에서 돌아간 테스트는 몇 개인가? 팀이 보지 않은 어느 줄이 그것을 알려 주는가?
- 클래스 이름을 `OrderTest` 로 바꿔 다시 돌리면 네 메서드는 각각 어떻게 되는가(돌지 않음 · 통과 · 실패)?
- 그때 통과하는 테스트와 돌지 않는 메서드는 `Order` 의 네 규칙 가운데 어느 것이 깨진 것을 놓치는가? 실패하는 테스트의 메시지는 무엇을 알려 주지 못하는가?
- 네 메서드를 어떻게 고쳐 쓰고, 런처에는 어떤 옵션을 더하겠는가?

## 실행 환경

**환경** — Temurin JDK 21.0.5 · JUnit 6.1.3(`junit-platform-console-standalone-6.1.3.jar`) · 콘솔 런처의 `execute` 명령.

코드 조각의 테스트 메서드는 `org.junit.jupiter.api.Test` 와 `org.junit.jupiter.api.Assertions` 의 단언을 들여온 테스트 클래스 안에 있다고 본다(8번은 `org.junit.jupiter.params` 의 `ParameterizedTest` · `CsvSource` 도).
예측 문항은 **소스만 보고 상태와 수를 적은 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 테스트는 무엇을 확인했고 무엇을 확인하지 못했나」** 를 먼저 적는다.
실패 메시지의 글자 하나하나를 외우는 것은 묻지 않는다 — 어느 값이 어느 자리에 오는지를 묻는다.
선행 — [16번](../16-annotations/) · [25번](../25-exceptions/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
