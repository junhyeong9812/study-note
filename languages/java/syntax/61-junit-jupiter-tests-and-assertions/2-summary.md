# java/syntax/61 — JUnit Jupiter 테스트와 단언: `@Test`·`assertEquals`·`assertThrows` 와 실패 출력 읽기 — 정리 (힌트)

이 주제는 이 목록의 60편이 비워 둔 자리를 메운다. 앞의 주제들은 예시를 `main` 으로 돌려 출력을 눈으로 봤다. 사이트의 실습은 제출한 코드를 JUnit Jupiter 로 쓴 테스트로 채점하는데([`cs/README.md`](../../../../cs/README.md) 8절), 그 테스트를 읽고 쓰는 법과 실패했을 때 찍히는 글을 읽는 법을 가르치는 주제가 없었다. 애너테이션은 읽어서 행동하는 쪽이 있어야 일이 일어난다는 것([16번](../16-annotations/))과 잡히지 않은 예외는 호출자에게 그대로 넘어간다는 것([25번](../25-exceptions/))이 여기서 만난다 — 테스트 엔진이 `@Test` 를 읽어 메서드를 부르고, 그 메서드에서 올라온 예외가 곧 실패다. 테스트를 **무엇을 어떻게 검사해야 좋은가**는 [`cs/testing`](../../../../cs/testing/) 의 몫이고, 여기는 **이 도구의 문법과 출력**까지다.

## 한눈에 — 쉽게 말하면

**테스트 메서드는 「예외 없이 끝나면 통과」인 작은 프로그램이고, 단언은 「다르면 예외를 던지는」 메서드다.**

- **엔진은 `@Test` 가 붙은 메서드를 찾아 하나씩 부른다.** → `main` 이 없다. 찾지 못한 테스트는 실패하지 않고 **없는 것**이 된다
- **메서드가 그냥 돌아오면 통과, 예외가 올라오면 실패다.** → 단언의 실패도 검사 대상이 던진 예외도 같은 실패다
- **`assertEquals(기대, 실제)` 는 두 값이 다르면 두 값을 글로 적어 던진다.** → 실패 메시지는 「기대가 앞, 실제가 뒤」로 읽는다
- **테스트 메서드마다 테스트 클래스의 객체를 새로 만든다.** → 앞 테스트가 필드에 남긴 값은 다음 테스트에 없다

```text
런처(ConsoleLauncher)가 클래스를 고른다 ──> Jupiter 엔진이 @Test 메서드를 찾는다
                                                 │  메서드마다
                                                 ▼
        new CartTest() ──> @BeforeEach ──> 테스트 메서드 ──> @AfterEach
                                                 │
                 그냥 돌아옴 ─────────────────────┼──────────── 예외가 올라옴
                     ▼                           ▼                    ▼
                 통과 [OK]        TestAbortedException 이면     그 밖의 예외면
                                       중단 [A]                   실패 [X]
```

> **단언(assertion)** — 「이 자리에서 이 값은 이래야 한다」를 코드로 적은 것. 어긋나면 예외를 던진다.\
> 예: `assertEquals(3000, cart.total())`.

> **런처(launcher)** — 테스트를 찾아 엔진에 넘기고 결과를 모아 찍는 프로그램. 이 글은 명령줄용 런처인 ConsoleLauncher 를 쓴다.

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 세 질문을 둔다.

1. **테스트 하나는 어떤 꼴이고, 무엇이 통과와 실패를 정하나.**
2. ★ **실패 출력은 어떻게 읽나** — 메시지의 두 값은 어느 쪽이 기대이고, 스택의 어느 줄을 보나.
3. ★ **초록불이 말해 주지 않는 것은 무엇인가** — 돌지 않은 테스트와, 틀린 까닭으로 통과한 테스트.

## 동작 방식

### (1) 테스트 하나의 꼴 — `@Test` 메서드가 예외 없이 끝나면 통과다

**언제 쓰나** — 테스트 파일을 처음 열었을 때. 무엇이 테스트이고 무엇이 아닌지 가를 때.

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class CartTest {
    @Test
    void sumsPrices() {
        Cart cart = new Cart();          // 준비
        cart.add(1000);
        cart.add(2000);
        assertEquals(3000, cart.total());   // 실행하고 단언한다
    }
}
```

- **테스트는 `@Test` 가 붙은 인스턴스 메서드다.** `@Test` 의 문서는 이 메서드가 「must not be `private` or `static` and must not return a value」라고 적는다. 클래스와 메서드는 `public` 일 필요가 없고(User Guide — 「not required to be `public`, but they must not be `private`」) 붙이지 않는 쪽을 권한다.
- **`@Test` 는 표시일 뿐이다.** 소스의 선언은 `@Retention(RetentionPolicy.RUNTIME)` 이고 원소가 하나도 없다. Jupiter 엔진이 실행 중에 이 표시를 읽어 메서드를 부른다([16번](../16-annotations/) · [58번](../58-reflection/)).
- ★ **통과의 뜻은 「예외 없이 돌아왔다」다.** User Guide 는 테스트 메서드에서 던져져 잡히지 않은 예외가 있으면 그 테스트를 실패로 표시한다고 적는다. 단언이 하나도 없는 빈 테스트는 통과한다.
- **단언은 `Assertions` 클래스의 `static` 메서드다.** 그래서 `import static` 으로 들여와 이름만 쓴다([34번](../34-imports/)). 실패하면 `AssertionError` 의 하위 타입을 던진다.
- **JUnit 은 세 덩어리다.** User Guide 의 말로 「JUnit Platform + JUnit Jupiter + JUnit Vintage」다 — Platform 이 테스트를 찾아 돌리는 바탕, Jupiter 가 `@Test` 와 단언을 주는 쪽, Vintage 는 JUnit 3 · 4 로 쓴 옛 테스트를 돌리는 엔진이다. 이 글이 돌린 6.1.3 은 실행에 Java 17 이상이 필요하다.

### (2) 런처의 출력 읽기 — 네 상태와 요약과 종료 코드

**언제 쓰나** — 테스트를 돌린 뒤. 「몇 개가 어떻게 끝났나」와 「어느 줄인가」를 찾을 때.

`Cart.total()` 은 반복을 1 부터 시작해 첫 항목을 빠뜨리고, `average()` 는 `total() / prices.size()` 다. 테스트 다섯을 돌렸다(전체 소스는 질문 글 2번).

```text
| '-- CartTest [OK]
|   +-- onlyOnCi() [A] Assumption failed: assumption is not true
|   +-- appliesDiscount() [S] 할인 규칙이 정해진 뒤에 켠다
|   +-- countsItems() [OK]
|   +-- averageOfEmptyCart() [X] / by zero
|   '-- sumsPrices() [X] expected: <3000> but was: <2000>

Failures (2):
  JUnit Jupiter:CartTest:averageOfEmptyCart()
    => java.lang.ArithmeticException: / by zero
       Cart.average(Cart.java:20)
       CartTest.averageOfEmptyCart(CartTest.java:27)
  JUnit Jupiter:CartTest:sumsPrices()
    => org.opentest4j.AssertionFailedError: expected: <3000> but was: <2000>
       org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:569)
       CartTest.sumsPrices(CartTest.java:21)

[         5 tests found           ]
[         1 tests skipped         ]
[         4 tests started         ]
[         1 tests aborted         ]
[         1 tests successful      ]
[         2 tests failed          ]
exit 1
```

- **상태는 넷이다.** 통과(`[OK]`) · 실패(`[X]`) · 건너뜀(`[S]` — `@Disabled`) · 중단(`[A]` — 가정이 맞지 않음). 유니코드 테마에서는 `✔` · `✘` · `↷` · `■` 로 찍힌다(소스 `Theme`).
- ★ **요약은 덧셈으로 확인한다.** 찾은 5 = 건너뜀 1 + 시작 4, 시작 4 = 중단 1 + 통과 1 + 실패 2 다. 「실패 0」만 보면 건너뜀과 중단이 가려진다.
- ★ **실패 블록은 예외의 타입 · 메시지 · 스택 순서다.** 스택에서 볼 줄은 **내 클래스가 처음 나오는 줄**이다 — 단언 실패면 그 단언이 있는 테스트 줄(`CartTest.java:21`), 검사 대상이 던진 예외면 던진 줄(`Cart.java:20`)과 그것을 부른 테스트 줄이다.
- **목록의 스택은 열 줄에서 잘렸다.** `String.charAt` 처럼 JDK 안쪽 깊은 곳에서 던진 예외는 앞의 열 줄이 모두 JDK 의 줄이어서 내 테스트 줄이 `[...]` 뒤로 밀렸다. XML 보고서에는 스택 전체가 있었다(이 판의 관찰).
- **Jupiter 는 두 실패를 가르지 않는다.** User Guide 는 「JUnit Jupiter itself does not differentiate between failed assertions (`AssertionError`) and other types of exceptions」라고 적고, 도구가 `AssertionError` 인지를 보고 가를 수 있다고 덧붙인다. 같은 실행의 XML 보고서(`--reports-dir`)는 단언 실패를 `<failure>`, `ArithmeticException` 을 `<error>` 로 적었고 머리에는 `tests="5" skipped="2" failures="1" errors="1"` 이 찍혔다 — 중단이 XML 에서는 건너뜀에 들어갔다.
- **가정(assumption)은 실패가 아니라 중단을 만든다.** `assumeTrue(조건)` 은 조건이 거짓이면 `TestAbortedException` 을 던지고, 엔진은 이 예외를 실패가 아니라 중단으로 적는다(JUnit 4 의 `AssumptionViolatedException` 도 같다). 「이 환경에서는 뜻이 없는 테스트」에 쓴다.
- **찍힌 차례는 소스의 차례가 아니었다.** User Guide 는 기본 순서가 「deterministic but intentionally nonobvious」라고 적는다. 순서에 기대는 테스트의 문제는 [`cs/testing/11`](../../../../cs/testing/11-test-data-and-fixtures/)이 정본이다.
- **종료 코드는 문서가 정한다.** 성공은 0, 실패한 테스트가 있으면 1, 테스트를 하나도 못 찾았고 `--fail-if-no-tests` 를 줬으면 2, 잘못된 입력은 3 이다.

### (3) `assertEquals` 의 실패 메시지 — 기대가 앞, 실제가 뒤

**언제 쓰나** — 실패 메시지의 두 값 가운데 어느 쪽이 코드가 낸 값인지 읽을 때. 메시지를 직접 붙일 때.

검사 대상이 2000 을 돌려주고 맞는 값은 3000 이다.

```text
assertEquals(3000, total())                      expected: <3000> but was: <2000>
assertEquals(3000, total(), "두 항목의 합")        두 항목의 합 ==> expected: <3000> but was: <2000>
assertEquals(total(), 3000)                      expected: <2000> but was: <3000>
assertTrue(total() == 3000)                      expected: <true> but was: <false>
assertTrue(total() == 3000, "합이 3000 이어야 한다")  합이 3000 이어야 한다 ==> expected: <true> but was: <false>
```

- ★ **첫 인자가 기대값, 둘째가 실제 값이다.** 메시지는 그 자리를 그대로 옮겨 `expected: <첫 인자> but was: <둘째 인자>` 로 만든다(소스 `AssertionFailureBuilder.formatValues`). 인자를 뒤바꿔도 통과와 실패는 같지만, 실패했을 때 「2000 이 나와야 하는데 3000 이 나왔다」로 읽혀 고칠 쪽을 거꾸로 짚게 된다.
- **메시지는 마지막 인자이고 앞에 붙는다.** User Guide 의 예제가 「The optional failure message is now the last parameter」라고 적고, 타입은 `String` 이나 `Supplier<String>` 이다. 찍힐 때는 `메시지 ==> 이유` 꼴이다.
- ★ **`assertTrue(a == b)` 는 두 값을 잃는다.** 단언이 받은 것은 이미 계산된 `false` 하나라서 찍을 수 있는 것이 `expected: <true> but was: <false>` 뿐이다. 값을 견줄 때는 `assertEquals` 를 쓴다.
- **`Supplier` 메시지는 실패할 때만 만든다.** 통과하는 단언을 세 번 돌리고 실패하는 단언을 한 번 돌리자 문자열로 준 쪽의 메시지 만들기는 3번, 람다로 준 쪽은 1번 불렸다. 문자열 인자는 호출 전에 평가되기 때문이다([60번](../60-null-handling/) (5)절의 같은 규칙).

### (4) 같음의 종류 — `equals` · 배열 · 실수 · 같은 객체

**언제 쓰나** — 눈으로는 같은 두 값이 실패할 때. 배열 · 컬렉션 · `double` 을 견줄 때.

```text
assertEquals(1L, 1)                               통과 — long 끼리의 비교로 풀린다
Object a = 1L, b = 1; assertEquals(a, b)          expected: java.lang.Long@312ab28e<1> but was: java.lang.Integer@55342f40<1>
assertEquals(0.3, 0.1 + 0.2)                      expected: <0.3> but was: <0.30000000000000004>
assertEquals(0.3, 0.1 + 0.2, 1e-9)                통과
assertEquals(new int[]{1,2,3}, new int[]{1,2,3})  expected: [I@1e7aa82b<[1, 2, 3]> but was: [I@3b2c0e88<[1, 2, 3]>
assertArrayEquals(new int[]{1,2,3}, new int[]{1,9,3})   array contents differ at index [1], expected: <2> but was: <9>
assertArrayEquals(new int[]{1,2,3}, new int[]{1,2})     array lengths differ, expected: <3> but was: <2>
assertEquals(List.of(1,2,3), 다른 List [1,9,3])    expected: <[1, 2, 3]> but was: <[1, 9, 3]>
assertSame(new String("a"), new String("a"))      expected: java.lang.String@39ad977d<a> but was: java.lang.String@6da00fb9<a>
```

- **객체의 `assertEquals` 는 `expected.equals(actual)` 이다**(둘 다 `null` 이면 같다). 그래서 `Long` 1 과 `Integer` 1 은 다르고, 배열은 `equals` 를 재정의하지 않아 내용이 같아도 다르다([27번](../27-equals-hashcode-contract/) · [05번](../05-arrays/)).
- ★ **`클래스@해시<값>` 꼴은 「글자로는 같은데 같지 않다」는 신호다.** 두 값의 문자열이 같으면 메시지가 타입 이름과 식별 해시를 앞에 붙인다(소스 `formatValues`). 이 꼴을 보면 값이 아니라 **타입**이나 **같음의 종류**가 다른 것이다.
- **배열은 `assertArrayEquals`, 순서 있는 묶음은 `assertIterableEquals` 다.** 둘은 처음 다른 자리의 번호를 알려 준다. `List` 끼리의 `assertEquals` 도 되지만(`List.equals` 가 내용을 본다) 메시지는 전체를 찍을 뿐이다.
- **`double` 은 허용 오차(delta)를 준다.** 셋째 인자가 `double` 이면 오차이고 `|기대 − 실제| <= delta` 면 통과다. 오차 없는 쪽은 `Double.doubleToLongBits` 의 값이 같아야 한다(`NaN` 은 모두 한 값으로 본다) — `assertEquals(Double.NaN, 0.0 / 0.0)` 은 통과하고 `assertEquals(0.0, -0.0)` 은 실패했다. 돈은 `double` 로 견주지 않는다([53번](../53-bigdecimal/)).
- **`assertSame` 은 `==` 이다.** 같은 객체여야 통과한다.
- **`assertEquals` 는 `equals` 구현을 검사하는 도구가 아니다.** `Assertions` 의 문서가 그렇게 적는다 — 같은 객체를 주면 `equals` 를 부르지 않고 바로 통과할 수도 있다. `equals` 자체를 검사하려면 `assertTrue(a.equals(b))` 로 직접 부른다.

### (5) 예외를 기대한다 — `assertThrows` 가 돌려주는 것과 놓치는 것

**언제 쓰나** — 「이 입력에서는 예외가 나와야 한다」를 검사할 때.

`Account.withdraw(amount)` 는 금액이 0 이하면 `IllegalArgumentException`, 잔액보다 크면 `IllegalStateException` 을 던진다. `withdrawUnchecked` 는 검사를 빠뜨린 판이다. 잔액은 100 이다.

```text
IllegalStateException e = assertThrows(IllegalStateException.class, () -> account.withdraw(500));
                                                 통과 — 던져진 예외를 돌려준다
assertThrows(IllegalStateException.class, () -> account.withdrawUnchecked(500))
    Expected java.lang.IllegalStateException to be thrown, but nothing was thrown.
assertThrows(IllegalStateException.class, () -> account.withdraw(-1))
    Unexpected exception type thrown, expected: <java.lang.IllegalStateException> but was: <java.lang.IllegalArgumentException>
assertThrows(RuntimeException.class, () -> account.withdraw(-1))          통과
assertThrowsExactly(RuntimeException.class, () -> account.withdraw(-1))   실패 (위와 같은 메시지 꼴)
try { account.withdrawUnchecked(500); } catch (IllegalStateException e) { 단언 }    통과
void test() throws Exception { account.withdraw(500); }                   실패 — insufficient balance: 100
```

- **`assertThrows` 는 람다를 돌려 보고 세 갈래로 끝난다.** 기대한 타입이 던져지면 그 예외 객체를 돌려주고, 아무것도 던져지지 않거나 다른 타입이 던져지면 실패한다. 람다로 받는 까닭은 「예외를 던질 코드」를 값으로 넘겨야 단언이 그 안에서 잡을 수 있기 때문이다([29번](../29-lambda-expressions/)).
- **돌려받은 예외로 단언을 잇는다.** 메시지를 확인하고, 실패한 뒤에 상태가 바뀌지 않았는지(`account.balance()` 가 그대로 100 인지)를 본다.
- ★ **`assertThrows` 는 하위 타입도 받는다.** User Guide 는 타입뿐 아니라 「also its subclasses」를 확인한다고 적는다. `RuntimeException.class` 나 `Exception.class` 로 기대하면 엉뚱한 예외(`NullPointerException` 등)로도 통과한다. 정확한 타입만 받으려면 `assertThrowsExactly` 다.
- ★ **`try`/`catch` 만 쓴 옛 꼴은 아무것도 던져지지 않아도 통과한다.** `catch` 블록이 돌지 않으면 그 안의 단언도 돌지 않기 때문이다. `try` 끝에 `fail("…")` 을 넣어야 막힌다.
- **`throws` 절은 기대가 아니다.** User Guide — 「specifying a `throws` clause in the test method has no effect on the outcome of the test」. 검사 예외를 던지는 코드를 부르려고 컴파일러에게 적어 주는 것일 뿐이다([25번](../25-exceptions/)).
- **람다가 넓으면 틀린 까닭으로 통과한다.** 람다 안에 준비 코드까지 넣었더니 준비(`new Account(-100)`)가 같은 타입의 예외를 던져, 검사하려던 호출에 닿지도 않고 통과했다. 람다에는 예외를 기대하는 호출 하나만 넣는다.

### (6) 단언 여럿 — 첫 실패에서 멈춘다, `assertAll` 은 다 돈다

**언제 쓰나** — 한 결과의 여러 칸을 확인할 때.

영수증의 합계와 통화 두 칸이 틀렸다(항목 수는 맞다).

```text
단언 셋을 차례로        expected: <3000> but was: <2000>
assertAll("영수증", …)  영수증 (2 failures)
                          org.opentest4j.AssertionFailedError: expected: <3000> but was: <2000>
                          org.opentest4j.AssertionFailedError: expected: <KRW> but was: <USD>
assertEquals(record)    expected: <Receipt[itemCount=2, total=3000, currency=KRW]> but was: <Receipt[itemCount=2, total=2000, currency=USD]>
```

- ★ **단언의 실패는 예외라서 그 뒤의 줄은 돌지 않는다.** 차례로 쓴 셋은 합계에서 멈췄고 통화가 틀렸다는 것은 합계를 고친 다음 실행에서야 보인다.
- **`assertAll` 은 람다를 모두 돌리고 실패를 모아 한 번에 던진다.** 소스는 람다마다 `try` 로 감싸 예외를 모은 뒤 `MultipleFailuresError` 하나로 던진다(`OutOfMemoryError` 만은 모으지 않고 바로 다시 던진다). User Guide 의 말로 「all assertions are executed, and all failures will be reported together」다.
- **`record` 는 통째로 견줄 수 있다.** `equals` 와 `toString` 이 자동으로 생겨([14번](../14-records/)) 단언 하나로 모든 칸이 보인다.
- 테스트 하나에 단언을 몇 개 둘 것인가의 판단은 [`cs/testing/12`](../../../../cs/testing/12-test-smells-and-xunit-patterns/)가 정본이다.

### (7) 테스트마다 새 인스턴스 — `@BeforeEach` 와 준비의 실패

**언제 쓰나** — 여러 테스트가 같은 준비를 쓸 때. 필드에 둔 값이 테스트 사이에 남는지 궁금할 때.

생성자와 메서드마다 한 줄씩 찍고, 인스턴스 필드 `counter` 를 `@BeforeEach` 와 테스트에서 하나씩 올렸다.

```text
@BeforeAll
constructor  -> instance #1
  @BeforeEach #1
    second  counter = 2
  @AfterEach  #1
constructor  -> instance #2
  @BeforeEach #2
    first   counter = 2
  @AfterEach  #2
constructor  -> instance #3
  …
@AfterAll   instances created = 3
```

- ★ **테스트 메서드마다 객체를 새로 만든다.** 셋 모두 `counter = 2` 였다 — 앞 테스트가 올린 값이 남지 않았다. User Guide 는 테스트 메서드를 서로 떼어 놓으려고 「creates a new instance of each test class before executing each test method」라고 적고 이것이 기본값이라고 한다.
- **`@BeforeEach` · `@AfterEach` 는 테스트마다, `@BeforeAll` · `@AfterAll` 은 클래스에 한 번이다.** 기본값에서 뒤의 둘은 `static` 이어야 한다 — 객체가 테스트마다 바뀌니 「한 번」을 붙일 객체가 없다.
- **새로 만들어지는 것은 인스턴스 필드뿐이다.** `static` 필드 `created` 는 3 까지 올라갔다. `static` 과 파일 · DB 에 둔 상태는 테스트 사이에 남는다([`cs/testing/11`](../../../../cs/testing/11-test-data-and-fixtures/)).
- **`@BeforeEach` 가 던지면 그 테스트는 실패이고 몸은 돌지 않는다.** 준비에서 예외를 던지게 하자 두 테스트가 모두 `[X] fixture not ready` 였고, 테스트의 몸은 찍히지 않았으며 `@AfterEach` 는 돌았다(이 판의 관찰). 스택의 맨 위가 테스트 메서드가 아니라 준비 메서드였다 — 여러 테스트가 같은 메시지로 한꺼번에 실패하면 준비를 먼저 본다.
- 중첩 클래스(`@Nested`)에서 준비가 쌓이는 차례는 [`playground/java/java-testing/04`](../../../../playground/java/java-testing/04-junit5-nested/)가 다룬다.

### (8) 같은 검사를 여러 값으로 — `@ParameterizedTest`

**언제 쓰나** — 입력과 기대값만 다른 테스트가 여럿일 때. 경계값을 표로 늘어놓을 때.

`Shipping.fee` 는 「5만 원 이상 무료」여야 하는데 `> 50000` 으로 쓰여 있다. 같은 다섯 행을 반복문 하나와 매개변수 테스트로 돌렸다(다섯째 행은 기대값을 일부러 틀리게 적었다).

```java
@ParameterizedTest
@CsvSource({ "0, 3000", "49999, 3000", "50000, 0", "50001, 0", "90000, 1" })
void feeByTotal(int orderTotal, int expectedFee) {
    assertEquals(expectedFee, Shipping.fee(orderTotal));
}
```

```text
|   +-- feeByTotal(int, int) [OK]
|   | +-- [1] orderTotal = "0", expectedFee = "3000" [OK]
|   | +-- [2] orderTotal = "49999", expectedFee = "3000" [OK]
|   | +-- [3] orderTotal = "50000", expectedFee = "0" [X] expected: <0> but was: <3000>
|   | +-- [4] orderTotal = "50001", expectedFee = "0" [OK]
|   | '-- [5] orderTotal = "90000", expectedFee = "1" [X] expected: <1> but was: <0>
|   '-- loopInOneTest() [X] expected: <0> but was: <3000>
```

- ★ **행마다 따로 돌고 따로 보고된다.** User Guide — 「each invocation will be reported separately」. 반복문은 셋째 행에서 멈춰 다섯째 행을 보지 못했고, 어느 행인지도 메시지에 없다. 매개변수 테스트는 실패한 행 둘을 입력과 함께 찍었다.
- **인자의 출처를 애너테이션으로 준다.** `@ValueSource` 는 인자가 하나일 때(리터럴 배열), `@CsvSource` 는 쉼표로 나눈 여러 인자, `@MethodSource` 는 메서드(기본값에서 `static`)가 돌려주는 묶음 — 보통 `Stream<Arguments>` — 이다. 글자로 적은 값은 매개변수 타입으로 바뀐다.
- **행은 테스트로 세고, 메서드는 묶음으로 센다.** 요약의 「tests」는 행의 수다. 메서드 줄의 `[OK]` 는 「행들을 돌리는 일이 끝났다」일 뿐이라 그 아래에 `[X]` 가 있을 수 있다.
- **남는 인자는 기본값에서 조용히 버려진다.** 열이 셋인 행을 매개변수 둘인 메서드에 주자 그대로 통과했다. User Guide 는 이것이 인자가 메서드에 전달되지 않는 버그로 이어질 수 있다며 `argumentCountValidation` 을 `STRICT` 로 두는 길을 적는다.
- **따로 된 모듈이다.** `org.junit.jupiter.params` 패키지이고 `junit-jupiter-params` 의존성이 있어야 한다.

### (9) 돌지 않은 테스트 — 런처가 줍지 않는 클래스와 메서드

**언제 쓰나** — 테스트를 더했는데 수가 늘지 않을 때. 「0 failed」를 믿기 전에.

`Calc.twice` 는 틀린 구현이다. 같은 단언을 여섯 가지 메서드에 넣었다.

```text
@Test void annotated()              [X] expected: <4> but was: <5>
void notAnnotated()                 (출력에 없다)
void testTwice()                    (출력에 없다)
@Test private void privateMethod()  [WARNING] … must not be private. It will not be executed.
@Test static void staticMethod()    [WARNING] … must not be static. It will not be executed.
@Test int returnsValue()            [WARNING] … must not return a value. It will not be executed.
                                    [         1 tests found           ]
```

```text
테스트 클래스의 이름이 CalcCheck 일 때
--scan-classpath                          0 tests found · exit 0
--scan-classpath --fail-if-no-tests       0 tests found · exit 2
--select-class=CalcCheck                  1 tests found · 1 tests failed · exit 1
```

- ★ **`@Test` 가 없는 메서드는 테스트가 아니다.** 경고도 없다. 이름이 `test` 로 시작하는 `testTwice` 도 같았다 — 이름은 보지 않는다.
- **규칙을 어긴 `@Test` 메서드는 경고를 남기고 빠진다.** 이 판(6.1.3)은 찾는 단계에서 「It will not be executed」라고 알렸다. 실패로 세지는 않는다.
- ★ **클래스패스를 스캔하는 런처는 이름으로 클래스를 고른다.** ConsoleLauncher 의 `--include-classname` 기본값은 `^(Test.*|.+[.$]Test.*|.*Tests?)$` 다 — 이름이 `Test` 로 시작하거나 `Test` · `Tests` 로 끝나는 클래스만 연다. `CalcCheck` 는 틀린 구현을 검사하는 테스트를 갖고도 「0 tests found · exit 0」이었다.
- ★ **찾은 수를 본다.** 「실패 0」은 찾은 것이 0 일 때도 참이다. 요약의 `tests found` 가 기대한 수인지 확인하고, 자동으로 도는 곳에서는 `--fail-if-no-tests` 를 준다.
- 사이트의 실습 러너도 클래스 이름으로 테스트를 줍는다고 [`cs/README.md`](../../../../cs/README.md) 8절이 적는다 — 테스트 파일과 클래스의 이름을 `…Test` 로 맞추는 까닭이다.

## 문법 — 형태와 규칙

테스트 클래스에서 만나는 애너테이션과 단언을 한 표로 모은다. 애너테이션은 `org.junit.jupiter.api` 패키지, 단언은 그 패키지의 `Assertions` 클래스에 있다.

| 이름 | 하는 일 | 자리 |
|---|---|---|
| `@Test` | 테스트 메서드의 표시. `private` · `static` · 반환값이 있으면 안 된다 | (1) · (9) |
| `@BeforeEach` · `@AfterEach` | 테스트마다 앞뒤로 돈다 | (7) |
| `@BeforeAll` · `@AfterAll` | 클래스에 한 번. 기본값에서 `static` | (7) |
| `@DisplayName("…")` | 출력에 찍힐 이름을 바꾼다 | 아래 |
| `@Disabled("까닭")` | 돌리지 않고 건너뜀으로 센다 | (2) |
| `@ParameterizedTest` + 출처 | 행마다 한 번씩 돈다 | (8) |
| `assertEquals(기대, 실제[, 메시지])` | `equals` 로 같은가 | (3) · (4) |
| `assertTrue` · `assertFalse` · `assertNull` · `assertNotNull` | 조건 하나 | (3) |
| `assertArrayEquals` · `assertIterableEquals` | 원소끼리 같은가 | (4) |
| `assertThrows(타입, 람다)` · `assertThrowsExactly` | 예외가 던져지는가 — 던져진 예외를 돌려준다 | (5) |
| `assertAll(람다…)` | 모두 돌리고 실패를 모은다 | (6) |
| `fail("…")` | 무조건 실패 | (5) |

- **`@DisplayName` 은 화면의 이름만 바꾼다.** 클래스에 `장바구니`, 메서드에 `항목 둘의 합은 두 값의 합이다` 를 붙이자 트리와 실패 목록은 그 이름을 찍었고, XML 보고서의 `<testcase name="sumsTwoItems()" classname="NamedTest">` 는 메서드 이름 그대로였다.
- **`@Disabled` 에는 까닭을 적는다.** User Guide 가 권하는 꼴이고, 적은 까닭이 건너뜀 줄에 찍힌다.

## 어디서 틀리나

### 1. ★ 기대와 실제를 뒤바꿔 적는다

통과할 때는 티가 나지 않는다. 실패했을 때 메시지가 거꾸로 읽혀 멀쩡한 쪽을 고치게 된다((3)). 상수나 손으로 계산한 값이 **앞**이다.

### 2. `assertTrue(a.equals(b))` · `assertTrue(a == b)` 로 값을 견준다

실패 메시지가 `expected: <true> but was: <false>` 뿐이라 무슨 값이 나왔는지 다시 돌려 봐야 안다((3)).

### 3. ★ 예외 검사를 `try`/`catch` 로만 쓴다

예외가 나오지 않는 버그에서 조용히 통과한다((5)). `assertThrows` 로 쓴다.

### 4. `assertThrows(Exception.class, …)` 로 넓게 기대한다

하위 타입을 모두 받으므로 오타가 낸 `NullPointerException` 으로도 통과한다((5)). 기대하는 바로 그 타입을 적고, 돌려받은 예외의 메시지까지 본다.

### 5. 배열을 `assertEquals` 로 견준다

내용이 같아도 실패한다. 메시지의 `[I@…<[1, 2, 3]>` 꼴이 신호다((4)).

### 6. ★ 「실패 0」을 통과로 읽는다

`@Test` 를 빠뜨렸거나 클래스 이름이 무늬에 맞지 않으면 테스트가 돌지 않은 채 초록불이다((9)). 찾은 수 · 건너뜀 · 중단을 함께 본다((2)).

## 구현 세부사항 대 언어 보장

이 주제의 규칙은 Java 언어가 아니라 **라이브러리와 도구**의 것이다. 어디에 적힌 규칙인지를 갈라 둔다.

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| **Java 언어** | 애너테이션은 그 자체로 아무 일도 하지 않는다 · 잡히지 않은 예외는 호출한 쪽으로 올라간다 · 인자는 호출 전에 평가된다 | [16번](../16-annotations/) · [25번](../25-exceptions/) |
| ★ **JUnit 의 문서가 약속한 것** | `@Test` 메서드의 조건 · 잡히지 않은 예외는 실패 · 가정의 실패는 중단 · `assertThrows` 는 하위 타입도 받는다 · `throws` 절은 기대가 아니다 · 테스트마다 새 인스턴스 · 기본 순서는 일부러 뻔하지 않다 · 런처의 종료 코드와 클래스 이름의 기본 무늬 | User Guide 6.1.3 · javadoc |
| **소스에서 읽은 것** | `expected: <…> but was: <…>` 와 ` ==> ` 의 글자 · `클래스@해시<값>` 꼴 · `assertAll` 이 예외를 모으는 방식 · 오차 없는 `double` 비교가 `doubleToLongBits` 를 견주는 것 | 태그 `r6.1.3` 의 소스 |
| **이 판의 관찰** | 찍힌 차례 · 스택이 줄여지고 열 줄에서 잘린 모양 · `@BeforeEach` 가 던진 뒤에도 `@AfterEach` 가 돈 것 · 규칙을 어긴 `@Test` 메서드의 경고 문구 · XML 에서 중단이 건너뜀으로 적힌 것 | (2) · (7) · (9) |

실패 메시지의 글자는 문서가 약속한 것이 아니다. 테스트나 스크립트가 그 문자열을 잘라 읽으면 판이 바뀔 때 깨진다.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 값 둘을 견준다 | `assertEquals(기대, 실제)` | `assertTrue(a == b)` |
| 배열 · 순서 있는 묶음 | `assertArrayEquals` · `assertIterableEquals` | 배열에 `assertEquals` |
| `double` | 오차를 준 `assertEquals` | 오차 없는 비교 · 돈 계산 |
| 예외가 나와야 한다 | 호출 하나만 넣은 `assertThrows` + 돌려받은 예외의 단언 | `try`/`catch` 만 · `Exception.class` |
| 한 결과의 여러 칸 | `assertAll` 또는 `record` 통째 비교 | 첫 실패가 나머지를 가리는 줄줄이 단언 |
| 입력만 다른 검사 여럿 | `@ParameterizedTest` | 테스트 하나 안의 반복문 |
| 이 환경에서 뜻이 없는 테스트 | `assumeTrue` · 까닭을 적은 `@Disabled` | 주석으로 지워 두기 |
| 결과를 읽는다 | 찾은 수 · 건너뜀 · 중단 · 실패를 모두 | 「실패 0」만 |

## 핵심 문장

1. ★ **테스트는 `@Test` 가 붙은 메서드이고, 예외 없이 돌아오면 통과다. 단언은 어긋나면 예외를 던지는 메서드다.**
2. ★ **`assertEquals` 는 기대가 앞, 실제가 뒤다. 메시지 `expected: <A> but was: <B>` 의 B 가 코드가 낸 값이다.**
3. **실패 블록에서는 예외의 타입과 메시지를 읽고, 스택에서 내 클래스가 처음 나오는 줄로 간다.**
4. ★ **`클래스@해시<값>` 꼴의 메시지는 글자는 같은데 타입이나 같음의 종류가 다르다는 뜻이다.**
5. ★ **`assertThrows` 는 하위 타입도 받고, 람다가 넓으면 틀린 까닭으로 통과한다. `try`/`catch` 만 쓴 검사는 예외가 없어도 통과한다.**
6. **단언은 첫 실패에서 멈춘다. `assertAll` 과 매개변수 테스트는 나머지를 마저 돌려 함께 보고한다.**
7. **테스트 메서드마다 테스트 클래스의 객체가 새로 만들어진다.**
8. ★ **찾지 못한 테스트는 실패가 아니라 없는 것이다. 찾은 수를 먼저 본다.**

## 관련 자료

- [16번 — 애너테이션](../16-annotations/) · [58번 — 리플렉션](../58-reflection/) — `@Test` 같은 표시를 누가 어떻게 읽는가.
- [25번 — 예외](../25-exceptions/) — 단언의 실패가 올라가는 길과 `throws` 절의 뜻.
- [27번 — `equals`/`hashCode`](../27-equals-hashcode-contract/) · [05번 — 배열](../05-arrays/) · [14번 — `record`](../14-records/) — `assertEquals` 가 기대는 `equals`.
- [29번 — 람다](../29-lambda-expressions/) · [34번 — `import static`](../34-imports/) — `assertThrows` 의 인자와 단언을 들여오는 문법.
- [`cs/testing/02` — 좋은 단위 테스트](../../../../cs/testing/02-good-unit-tests/) — 무엇을 검사할 것인가.
- [`cs/testing/11` — 테스트 데이터와 픽스처](../../../../cs/testing/11-test-data-and-fixtures/) · [`cs/testing/12` — 테스트 스멜](../../../../cs/testing/12-test-smells-and-xunit-patterns/) — 새 인스턴스와 순서의 실험, 단언 스타일의 비교.
- [`playground/java/java-testing/04` — `@Nested`](../../../../playground/java/java-testing/04-junit5-nested/) — 상황별로 테스트를 묶기.
- [`languages/go/syntax/49`](../../../go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/) · [`languages/rust/syntax/58`](../../../rust/syntax/58-testing-unit-integration-and-doc-tests/) — 같은 자리의 Go · Rust 편.

## 용어 풀이

> **테스트 엔진(test engine)** — 어떤 꼴로 쓴 테스트를 찾아 돌릴 줄 아는 부품. Jupiter 엔진은 `@Test` 메서드를 돌린다.

> **가정(assumption)** — 「이 조건이 아니면 이 테스트는 뜻이 없다」는 선언. 어긋나면 실패가 아니라 중단이 된다.

> **픽스처(fixture)** — 테스트가 돌기 전에 갖춰 놓는 상태. `@BeforeEach` 가 만드는 객체가 그 예다.

> **매개변수 테스트(parameterized test)** — 테스트 메서드 하나를 인자만 바꿔 여러 번 돌리는 것.

## 더 들어가면

- **시간 제한** — `assertTimeout` 은 코드가 끝난 뒤 걸린 시간을 보고, `assertTimeoutPreemptively` 는 다른 스레드에서 돌려 제한을 넘으면 인터럽트로 끊으려 한다. 뒤쪽은 `ThreadLocal` 에 기대는 코드(트랜잭션 등)와 어긋날 수 있다고 User Guide 가 경고한다. 돌리지 않았다.
- **`@TestInstance(Lifecycle.PER_CLASS)`** — 클래스에 객체 하나만 만들게 바꾼다. `@BeforeAll` 이 `static` 이 아니어도 된다. 돌리지 않았다.
- **AssertJ · Hamcrest** — User Guide 는 Jupiter 의 단언으로 모자랄 때 이런 라이브러리를 쓰라고 권한다. 사이트의 실습은 JUnit Jupiter 만 쓸 수 있다([`cs/README.md`](../../../../cs/README.md) 8절).
- **Gradle · Maven 에서 돌리기** — 빌드 도구가 런처의 자리를 맡는다. 테스트를 고르는 무늬와 보고서의 자리는 그 도구의 문서가 정한다. 여기서는 다루지 않았다.
- **`@RepeatedTest` · `@TestFactory` · `@Tag` · 확장(`@ExtendWith`)** — 이 글의 범위 밖이다.

## 실행 환경

**기준 소스** — [JUnit User Guide 6.1.3](https://docs.junit.org/6.1.3/overview.html) 의 [Test Classes and Methods](https://docs.junit.org/6.1.3/writing-tests/test-classes-and-methods.html) · [Assertions](https://docs.junit.org/6.1.3/writing-tests/assertions.html) · [Assumptions](https://docs.junit.org/6.1.3/writing-tests/assumptions.html) · [Exception Handling](https://docs.junit.org/6.1.3/writing-tests/exception-handling.html) · [Disabling Tests](https://docs.junit.org/6.1.3/writing-tests/disabling-tests.html) · [Test Execution Order](https://docs.junit.org/6.1.3/writing-tests/test-execution-order.html) · [Test Instance Lifecycle](https://docs.junit.org/6.1.3/writing-tests/test-instance-lifecycle.html) · [Parameterized Classes and Tests](https://docs.junit.org/6.1.3/writing-tests/parameterized-classes-and-tests.html) · [Console Launcher](https://docs.junit.org/6.1.3/running-tests/console-launcher.html) 를 받아 읽었다. 메시지의 글자와 비교 방식은 저장소 [`junit-team/junit-framework`](https://github.com/junit-team/junit-framework/tree/r6.1.3/junit-jupiter-api/src/main/java/org/junit/jupiter/api) 의 태그 `r6.1.3` 에서 `Test.java` · `Assertions.java` · `AssertionFailureBuilder.java` · `AssertionUtils.java` · `AssertThrows.java` · `AssertAll.java` · `AssertSame.java` 를, 콘솔 모듈에서 `Theme.java` 를 읽었다.
**실행 검증** — 이 글의 출력은 Temurin **JDK 21.0.5** 에서 `junit-platform-console-standalone-6.1.3.jar` 로 실제로 돌려 받은 것이다. `javac -cp <jar> -d out *.java` 로 컴파일하고 `java -jar <jar> execute --disable-ansi-colors --details-theme=ascii -cp out --scan-classpath` 로 돌렸다((9)의 뒤쪽 표만 옵션을 바꿨다). 출력에서는 엔진 셋의 줄 · `MethodSource […]` 줄 · 컨테이너의 수 · 걸린 시간을 뺐고, 객체의 식별 해시(`@312ab28e` 등)는 실행마다 달라진다.
**버전** — 2026-12-31 에 Maven Central 과 저장소의 릴리스 목록으로 확인한 가장 새 정식 판이 6.1.3(2026-08-07)이다. 6.2.0 은 M1 단계였고 5.x 쪽의 가장 새 판은 5.14.5(2026-11-27)였다. 사이트의 러너가 쓰는 판은 확인하지 않았다.
**경계** — 무엇을 검사할 것인가 · 테스트 대역 · 픽스처 전략 · 단언 스타일의 비교는 [`cs/testing`](../../../../cs/testing/) 이 정본이고, `@Nested` 는 [`playground/java/java-testing/04`](../../../../playground/java/java-testing/04-junit5-nested/)가 다룬다. 여기는 **Jupiter 로 쓴 테스트를 읽고 쓰는 문법과, 런처가 찍은 결과를 읽는 법**만 다룬다.
선행 — [16번](../16-annotations/) · [25번](../25-exceptions/).
