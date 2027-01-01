# kotlin/syntax/59 — kotlin-test 와 JUnit: 단언 함수·어댑터·실패 출력 읽기 — 정리 (힌트)

이 주제는 이 목록의 58편이 비워 둔 자리를 메운다. 앞의 주제들은 예시를 `main` 으로 돌려 출력을 눈으로 봤다. 사이트의 실습은 제출한 Kotlin 코드를 `kotlin.test` 의 단언과 JUnit Jupiter 로 쓴 테스트로 채점하는데([`cs/README.md`](../../../../cs/README.md) 8절), 그 테스트 파일을 읽고 실패했을 때 찍히는 글을 읽는 법을 가르치는 주제가 없었다. 앞에서는 [34번 주제](../34-exceptions-nothing-and-try-expression/)의 「잡히지 않은 예외는 그대로 위로 올라간다」와 [51번 주제](../51-preconditions-require-check-error-todo/)의 `require` · `check` 가 던지는 예외에서 이어진다 — 테스트에서는 올라온 예외가 곧 실패이고, 던져야 할 예외를 던지는지가 검사 대상이다. 뒤로는 실습 문제의 `tests/` 폴더를 읽는 일로 넘어간다. 테스트로 **무엇을 검사해야 좋은가**는 [`cs/testing`](../../../../cs/testing/) 의 몫이고, 여기는 **kotlin-test 라는 도구의 문법과 출력**까지다.

## 한눈에 — 쉽게 말하면

**kotlin-test 는 「다르면 예외를 던지는 함수」의 묶음이고, 테스트를 찾아 부르고 결과를 찍는 것은 JUnit 이다.** 「이 자리에서 이 값은 이래야 한다」를 코드로 적은 것을 단언(assertion)이라 하고, kotlin-test 의 단언을 특정 테스트 프레임워크에 이어 주는 모듈을 어댑터(adapter)라 한다. 이 글의 어댑터는 JUnit Jupiter 용인 `kotlin-test-junit5` 다.

- **`kotlin.test.Test` 는 JUnit 의 `@Test` 에 붙인 다른 이름이다.** → 컴파일하면 클래스 파일에는 JUnit 의 애너테이션이 남는다
- **단언 함수는 실패를 알리는 일을 `Asserter` 에게 맡긴다.** → 같은 `assertEquals` 가 클래스패스에 따라 다른 글과 다른 예외 클래스로 실패한다
- **단언 함수가 Kotlin 의 타입을 쓴다.** → `Long` 과 `Int` 처럼 서로 무관한 타입의 비교는 컴파일에서 막히고, `assertNotNull` 뒤에는 스마트 캐스트가 된다
- **JUnit 은 값을 돌려주는 메서드를 테스트로 돌리지 않는다.** → `fun 이름() = assertFailsWith…` 처럼 쓴 테스트는 실패하지 않고 **빠진다**

```text
 테스트 소스(.kt)                 컴파일한 클래스                    실행
 ─────────────────────           ──────────────────────           ─────────────────────────────
 @kotlin.test.Test        ──▶    @org.junit.jupiter.api.Test ──▶  Jupiter 엔진이 찾아서 부른다
 assertEquals(기대, 실제)  ──▶    AssertionsKt.assertEquals   ──▶  asserter.assertEquals(…)
                                                                     │
                       kotlin-test-junit5 + JUnit 이 있으면          ▼          없으면
                       JUnit5Asserter → JUnit 의 Assertions      DefaultAsserter → AssertionError
```

## 이 주제가 답하려는 질문

1. **kotlin-test 와 JUnit 은 일을 어떻게 나누나** — 무엇이 테스트를 찾고 무엇이 실패의 글을 만드나.
2. **실패 출력은 어떻게 읽나** — 메시지의 두 값은 어느 쪽이 기대이고, 스택의 어느 줄이 내 줄인가.
3. **Kotlin 으로 쓴 테스트에서만 생기는 일은 무엇인가** — 컴파일에서 막히는 비교, 단언 뒤의 스마트 캐스트, 조용히 빠지는 테스트.

## 동작 방식

### (1) kotlin-test 는 단언 함수이고, 테스트를 찾아 돌리는 것은 JUnit 이다

kotlin-test 의 모듈 문서는 이 라이브러리가 테스트 함수를 표시하는 애너테이션과 단언용 함수들을 「independently of the test framework being used」로 준다고 적는다. 테스트 프레임워크 쪽은 `Asserter` 로 가려져 있고, JVM 에서는 어댑터 모듈이 둘을 잇는다. `kotlin-test-junit5` 가 정의하는 애너테이션은 네 줄이 전부다.

```kotlin
// kotlin-test-junit5 의 Annotations.kt (v2.4.20) 에서
public actual typealias Test = org.junit.jupiter.api.Test
public actual typealias Ignore = org.junit.jupiter.api.Disabled
public actual typealias BeforeTest = org.junit.jupiter.api.BeforeEach
public actual typealias AfterTest = org.junit.jupiter.api.AfterEach
```

그래서 테스트 하나를 컴파일하는 데 조각 셋이 다 있어야 한다. `kotlin.test.Test` 와 `kotlin.test.assertEquals` 를 import 하고 `@Test fun greets()` 하나를 둔 `GreeterTest.kt` 를 클래스패스만 바꿔 세 번 컴파일했다.

```text
===== kotlinc -cp kotlin-test.jar GreeterTest.kt =====
GreeterTest.kt:1:20: error: unresolved reference 'Test'.
(exit 1)
===== kotlinc -cp kotlin-test.jar:kotlin-test-junit5.jar GreeterTest.kt =====
GreeterTest.kt:5:6: error: cannot access class 'org.junit.jupiter.api.Test'. Check your module classpath for missing or conflicting dependencies.
(exit 1)
===== kotlinc -cp kotlin-test.jar:kotlin-test-junit5.jar:junit-platform-console-standalone-6.1.3.jar GreeterTest.kt =====
(exit 0)
```

- **`kotlin-test.jar` 에는 단언 함수만 있고 `Test` 가 없다.** `assertEquals` 의 import 는 통과했고 `Test` 만 찾지 못했다(실행마다 `Test` 에 걸린 오류가 둘 · 셋 나왔고, 위에는 하나씩만 옮겼다). JVM 에서 `Test` 를 정의하는 것은 어댑터이고, 어댑터만 있고 JUnit 이 없으면 별칭이 가리키는 클래스를 찾지 못한다(둘째 실행).
- **클래스 파일에 남는 것은 JUnit 의 애너테이션이다.** 컴파일한 클래스에 `javap -v` 를 돌리면 `greets` 메서드의 `RuntimeVisibleAnnotations` 에 `org.junit.jupiter.api.Test` 가 찍히고 `kotlin.test.Test` 라는 이름은 남지 않는다. Jupiter 엔진에게 이 클래스는 Java 로 쓴 테스트 클래스와 다르지 않다.
- 빌드 도구를 쓰면 이 조각 맞추기를 도구가 한다. Kotlin 문서는 Gradle 에서 `kotlin("test")` 하나만 적으면 기본으로 JUnit 4 용 어댑터(`kotlin-test-junit`)가 골라지고, 테스트 작업에서 `useJUnitPlatform()` 을 부르면 JUnit 5 용이 골라진다고 적는다. 이 글은 Gradle 로 돌리지 않았다.

### (2) 실패 출력 읽기 — 상태 표시와 스택의 맨 아래 줄

테스트가 빨갛게 끝났을 때 볼 것은 셋이다 — 어느 테스트인가, 메시지가 무엇인가, 스택의 어느 줄이 내 줄인가. 검사 대상 `Cart` 는 가격을 더하는 `total()` 과 합을 개수로 나누는 `average()` 를 가지고, `cartOf(…)` 는 가격들을 담은 `Cart` 를 만든다.

```kotlin
import kotlin.test.Ignore
import kotlin.test.Test
import kotlin.test.assertEquals

class CartTest {
    @Test
    fun `sums prices`() { assertEquals(3000, cartOf(1000, 2000).total()) }

    @Test
    fun `total of two items`() { assertEquals(3000, cartOf(1000, 1000).total(), "두 물건의 합") }

    @Test
    fun `average of empty cart`() { assertEquals(0, Cart().average()) }

    @Ignore
    @Test
    fun `not yet`() { assertEquals(1, 2) }
}
```

```text
===== java -jar junit-platform-console-standalone-6.1.3.jar execute --scan-classpath out … =====
| '-- CartTest [OK]
|   +-- sums prices() [OK]
|   +-- average of empty cart() [X] / by zero
|   +-- total of two items() [X] 두 물건의 합 ==> expected: <3000> but was: <2000>
|   '-- not yet() [S] public final void CartTest.not yet() is @Disabled
Failures (2):
  JUnit Jupiter:CartTest:average of empty cart()
    => java.lang.ArithmeticException: / by zero
       Cart.average(Cart.kt:5)
       CartTest.average of empty cart(CartTest.kt:13)
  JUnit Jupiter:CartTest:total of two items()
    => org.opentest4j.AssertionFailedError: 두 물건의 합 ==> expected: <3000> but was: <2000>
       org.junit.jupiter.api.Assertions.assertEquals(Assertions.java:1210)
       kotlin.test.junit5.JUnit5Asserter.assertEquals(JUnitSupport.kt:32)
       kotlin.test.AssertionsKt__AssertionsKt.assertEquals(Assertions.kt:83)
       kotlin.test.AssertionsKt.assertEquals(Unknown Source)
       CartTest.total of two items(CartTest.kt:10)
[         4 tests found           ]
[         1 tests skipped         ]
[         1 tests successful      ]
[         2 tests failed          ]
(exit 1)
```

- **표시는 셋이 나왔다 — `[OK]` 통과 · `[X]` 실패 · `[S]` 건너뜀.** `@Ignore` 는 JUnit 의 `@Disabled` 라서 출력도 `is @Disabled` 라고 말한다. 건너뛴 테스트는 실패로 세지 않는다.
- **실패는 두 종류다.** `total of two items` 는 단언이 던진 `AssertionFailedError` 이고, `average of empty cart` 는 검사 대상이 던진 `ArithmeticException` 이다. 엔진에게는 둘 다 「테스트에서 예외가 올라왔다」이다.
- **스택은 위에서 아래로 「던진 곳 → 부른 곳」이고, 내 테스트의 줄은 맨 아래다.** 단언의 실패에서는 위 네 줄이 JUnit 과 kotlin-test 의 프레임이고 다섯째 줄 `CartTest.kt:10` 이 그 단언을 적은 줄이다. 검사 대상이 던졌으면 맨 위가 검사 대상의 줄(`Cart.kt:5`)이고 그 아래가 테스트의 줄이다. 다만 런처의 실패 목록은 스택을 예외마다 열 줄까지만 찍고 나머지를 `[...]` 로 줄인다 — 단언의 프레임이 열 줄을 채우면 내 줄이 잘려 보이지 않는다((4)의 `assertContentEquals` 실패가 그랬다).
- **그 아래에 있던 리플렉션과 엔진의 프레임은 런처가 지운다.** User Guide 의 Stack Trace Pruning 절은 `org.junit` 등의 호출을 스택에서 지우되 `org.junit.jupiter.api.Assertions` 의 호출은 남긴다고 적는다. `kotlin.test` 의 프레임은 지우는 목록에 없어서 남는다.
- **백틱 이름은 그대로 메서드 이름이 된다.** 출력의 `sums prices()` 가 그것이다. Kotlin 의 코딩 규약은 빈칸이 든 이름을 「In tests (and only in tests)」 쓸 수 있다고 적는다. 요약의 줄들(위에는 넷만 옮겼다)과 종료 코드(실패가 있으면 1)는 콘솔 런처의 것이다. Java 갈래의 61번 주제(`languages/java/syntax/61-junit-jupiter-tests-and-assertions`)가 상태와 요약을 자세히 다룬다.

### (3) 메시지를 만드는 것은 `Asserter` 다 — 같은 단언, 두 가지 글

단언 함수는 실패 알림을 직접 하지 않고 `asserter` 에게 넘긴다. 소스에서 `assertEquals` 의 몸은 `asserter.assertEquals(message, expected, actual)` 한 줄이라 비교까지 맡긴다(`assertFailsWith` 처럼 판정은 스스로 하고 실패만 넘기는 것도 있다). JVM 에서 `asserter` 는 `ServiceLoader` 로 어댑터가 내놓은 것을 찾고, 없으면 `DefaultAsserter` 를 쓴다. 아래 두 줄을 `main` 에서 돌리되 실행 클래스패스만 바꿨다(`show` 는 블록을 돌려 `AssertionError` 를 잡고 그 클래스 이름과 메시지를 찍는 도우미다).

```kotlin
show("equals+message") { assertEquals(3000, 2000, "두 물건의 합") }
show("notNull") { assertNotNull(null as String?) }
```

```text
===== java -cp out:kotlin-stdlib.jar:kotlin-test.jar AsserterKt =====
asserter = kotlin.test.DefaultAsserter
equals+message -> java.lang.AssertionError: 두 물건의 합. Expected <3000>, actual <2000>.
notNull -> java.lang.AssertionError: Expected value to be not null.
===== java -cp out:kotlin-stdlib.jar:kotlin-test.jar:kotlin-test-junit5.jar:junit-…-6.1.3.jar AsserterKt =====
asserter = kotlin.test.junit5.JUnit5Asserter
equals+message -> org.opentest4j.AssertionFailedError: 두 물건의 합 ==> expected: <3000> but was: <2000>
notNull -> org.opentest4j.AssertionFailedError: actual value is null ==> expected: not <null>
```

- **어느 쪽이든 「기대가 앞, 실제가 뒤」다.** `assertEquals(expected, actual, message)` 의 첫 인자가 기대값이다. 자리를 바꿔 적어도 통과와 실패는 그대로이고 메시지만 거꾸로 읽힌다. 직접 준 메시지는 셋째 인자이고 앞에 붙는다 — JUnit 쪽은 `메시지 ==> `, kotlin-test 쪽은 `메시지. ` 로 잇는다.
- **`expected: <…> but was: <…>` 는 JUnit 이 만든 글이고, `Expected <…>, actual <…>.` 는 kotlin-test 가 만든 글이다.** `JUnit5Asserter` 는 `assertEquals` 를 JUnit 의 `Assertions.assertEquals` 로 넘기고, `DefaultAsserter` 는 `Asserter` 인터페이스의 기본 구현을 쓴다.
- **`assertTrue(1 > 2)` 의 글은 두 쪽에서 같았다(`Expected value to be true.`).** `JUnit5Asserter` 가 `assertTrue` 를 따로 넘기지 않아서 kotlin-test 가 글을 만들고 `fail` 만 JUnit 으로 간다. 예외 클래스는 달라진다.
- **메시지는 단언이 통과해도 만들어진다.** 셋째 인자는 `String?` 이라 호출 전에 평가된다. 통과하는 `assertEquals(1, 1, describe())` 를 세 번 돌리면 `describe` 가 세 번 불렸다. 실패할 때만 만드는 `lazyMessage: () -> String` 오버로드는 소스에 `@SinceKotlin("2.4")` 와 `@ExperimentalKotlinTestApi` 로 들어 있고, 옵트인 없이 쓰면 컴파일 오류(「this declaration needs opt-in」)다.

### (4) `assertEquals` 의 타입 검사와 같음의 종류

`assertEquals` 의 선언은 `fun <@OnlyInputTypes T> assertEquals(expected: T, actual: T, message: String? = null)` 이다. `T` 는 두 인자의 타입 가운데 하나로 정해져야 하고, 둘을 함께 덮는 `Any` 로 넓혀지지 않는다. 한쪽이 다른 쪽의 상위 타입이면(`Int?` 와 `Int`, `List` 와 `MutableList`) 상위 타입이 `T` 가 되어 컴파일된다.

```kotlin
import kotlin.test.assertEquals

fun count(): Int = 1

fun a() = assertEquals(1L, 1)
fun b() = assertEquals(1L, count())
fun c() = assertEquals("1", count())
fun d() = assertEquals(1L, count().toLong())
fun e() = assertEquals<Any>(1L, count())
```

```text
===== kotlinc Types.kt =====
Types.kt:6:11: error: type inference failed. The value of the type parameter 'T' must be mentioned in input types (argument types, receiver type, or expected type). Try to specify it explicitly.
Types.kt:7:11: error: (같은 글)
(exit 1)
```

- **`Long` 과 `Int`, `String` 과 `Int` 의 비교는 컴파일에서 막혔다**(`b` · `c`). `a` 는 통과했다 — 정수 리터럴 `1` 은 `Long` 으로 읽힐 수 있어서다(돌려 보면 단언도 통과한다).
- **`assertEquals<Any>` 로 타입을 직접 적으면 컴파일되고 실행에서 실패한다.** 메시지는 `expected: java.lang.Long@556d0826<1> but was: java.lang.Integer@66ce957f<1>` 였다. 두 값의 글자가 같으면 JUnit 이 클래스 이름과 해시를 붙인다(해시는 실행마다 다를 수 있다). JUnit 의 `Assertions.assertEquals(100L, account.balance)` 를 Kotlin 에서 직접 부르면 컴파일되고 같은 꼴로 실패했다 — 컴파일에서 막아 주는 것은 kotlin-test 의 선언이다.

같음을 정하는 것은 `==`, 곧 `equals` 다. 아래 일곱 줄을 돌렸다(`Point` 는 보통 클래스, `Money` 는 `data class`).

```kotlin
@Test fun a_dataClass() = assertEquals(Money(1000, "KRW"), Money(1000, "KRW"))
@Test fun b_plainClass() = assertEquals(Point(1, 2), Point(1, 2))
@Test fun c_list() = assertEquals(listOf(1, 2, 3), mutableListOf(1, 2, 3))
@Test fun d_array() = assertEquals(intArrayOf(1, 2, 3), intArrayOf(1, 2, 3))
@Test fun e_arrayContent() = assertContentEquals(intArrayOf(1, 2, 3), intArrayOf(1, 2, 4))
@Test fun f_double() = assertEquals(0.3, 0.1 + 0.2)
@Test fun g_doubleTolerance() = assertEquals(0.3, 0.1 + 0.2, 1e-9)
```

```text
|   +-- a_dataClass() [OK]
|   +-- b_plainClass() [X] expected: <Point@16ecee1> but was: <Point@3b220bcb>
|   +-- c_list() [OK]
|   +-- d_array() [X] expected: [I@5bfa8cc5<[1, 2, 3]> but was: [I@666b83a4<[1, 2, 3]>
|   +-- e_arrayContent() [X] Array elements differ at index 2. Expected element <3>, actual element <4>.
|   |     Expected <[1, 2, 3]>, actual <[1, 2, 4]>.
|   +-- f_double() [X] expected: <0.3> but was: <0.30000000000000004>
|   +-- g_doubleTolerance() [OK]
```

- **`data class` 는 통과하고 보통 클래스는 실패한다.** `equals` 를 만들어 주는 것이 `data` 이기 때문이다([22번 주제](../22-data-class-generated-members/)). 실패 메시지의 `Point@16ecee1` 은 `toString` 도 없다는 뜻이다.
- **배열은 `assertEquals` 로 견주면 원소가 같아도 실패한다.** 배열의 `equals` 는 같은 객체인지만 본다. 배열에는 `assertContentEquals` 를 쓰고, 실패하면 처음 다른 자리의 번호와 두 원소를 알려 준다. `List` 는 `equals` 가 원소를 차례로 견주므로 `assertEquals` 로 된다.
- **실수는 허용 오차를 셋째 인자로 준다.** `assertEquals(expected: Double, actual: Double, absoluteTolerance: Double)` 은 차이의 절댓값이 오차 이하이면 통과한다. 위 일곱 테스트는 식 본문(`= assertEquals(…)`)인데도 돌았다 — `assertEquals` 가 `Unit` 을 돌려주기 때문이다. 값을 돌려주는 단언이면 달라진다((5)).

### (5) 예외를 기대한다 — `assertFailsWith` 가 돌려주는 것과 놓치는 것

`assertFailsWith<T> { … }` 는 블록을 돌려 `T` 가 던져지면 **그 예외를 돌려주고**, 아니면 실패한다. 소스는 블록을 `runCatching` 으로 감싼 뒤 `exceptionClass.java.isInstance(e)` 로 본다 — 하위 타입도 맞는 것으로 친다. 아래의 검사 대상 `Account` 에서 `withdraw` 는 `require(amount > 0)` 과 `check(amount <= balance)` 를 두고, `withdrawUnchecked` 는 아무것도 확인하지 않으며, 생성자는 `require(initial >= 0)` 을 둔다.

```kotlin
class AccountTest {
    @Test
    fun a_rejectsZero() {
        val error = assertFailsWith<IllegalArgumentException> { Account(100).withdraw(0) }
        assertEquals("amount must be positive: 0", error.message)
    }
    @Test
    fun b_nothingThrown() { assertFailsWith<IllegalStateException> { Account(100).withdrawUnchecked(500) } }
    @Test
    fun c_wrongType() { assertFailsWith<IllegalArgumentException>("잔액보다 큰 출금") { Account(100).withdraw(500) } }
    @Test
    fun d_superType() { assertFailsWith<RuntimeException> { Account(100).withdraw(500) } }
    @Test
    fun e_expressionBody() = assertFailsWith<IllegalStateException> { Account(100).withdrawUnchecked(500) }
    @Test
    fun g_setupThrows() {
        assertFailsWith<IllegalArgumentException> { val account = Account(-100); account.withdraw(0) }
    }
}
```

```text
경고: TestEngine with ID 'junit-jupiter' encountered a non-critical issue during test discovery:
(1) [WARNING] @Test method 'public final java.lang.IllegalStateException AccountTest.e_expressionBody()' must not return a value. It will not be executed.
| '-- AccountTest [OK]
|   +-- a_rejectsZero() [OK]
|   +-- d_superType() [OK]
|   +-- b_nothingThrown() [X] Expected an exception of class java.lang.IllegalStateException to be thrown, but was completed successfully.
|   +-- c_wrongType() [X] 잔액보다 큰 출금. Expected an exception of class java.lang.IllegalArgumentException to be thrown, but was java.lang.IllegalStateException: insufficient balance: 100 < 500
|   '-- g_setupThrows() [OK]
[         5 tests found           ]
```

- **돌려받은 예외로 단언을 잇는다**(`a`). 타입만 보면 다른 줄이 던진 같은 타입의 예외와 구별되지 않으므로 메시지까지 본다.
- **아무것도 던지지 않으면 `but was completed successfully.`(블록의 마지막 식이 값을 내면 뒤에 `with the result: <값>.` 이 붙는다), 다른 타입이면 `but was <그 예외>` 다**(`b` · `c`). 다른 타입일 때는 그 예외가 원인(`Caused by`)으로 붙어 스택에 검사 대상의 줄이 함께 나온다.
- **넓게 기대하면 넓게 통과한다**(`d`). `RuntimeException` 을 기대하면 `IllegalStateException` 도 `IllegalArgumentException` 도 통과한다.
- **블록 안의 어느 줄이 던졌는지는 가리지 않는다**(`g`). 준비 줄 `Account(-100)` 이 같은 타입을 던져서, 검사하려던 `withdraw(0)` 은 불리지도 않은 채 통과했다. 준비는 블록 밖에 둔다.
- **`e` 는 돌지 않았다.** 식 본문으로 쓰면 함수의 반환 타입이 `assertFailsWith` 가 돌려주는 예외 타입이 된다. Jupiter 는 값을 돌려주는 `@Test` 메서드를 실행하지 않고 경고만 낸다. `@Test` 는 여섯인데 찾은 테스트는 5 다. 같은 블록을 가진 `b` 가 실패했으니 `e` 도 돌았다면 실패했을 테스트다.

### (6) 단언 뒤의 스마트 캐스트 — `assertNotNull`·`assertIs`·`assertTrue`

kotlin-test 의 세 단언은 [51번 주제](../51-preconditions-require-check-error-todo/)의 `requireNotNull` 과 같은 종류의 계약(contract — 함수가 돌아왔을 때 무엇이 참인지를 컴파일러에게 알리는 선언)을 가진다. 소스에 `assertNotNull` 은 `returns() implies (actual != null)`, `assertIs<T>` 는 `returns() implies (value is T)`, `assertTrue` 는 `returns() implies actual` 로 적혀 있다. 아래에서 `find` 는 `String?` 을, `shape` 는 `Shape` 을 돌려주고 `Circle` 만 `radius` 를 가진다. `Assertions` 는 JUnit 의 것이다.

```kotlin
fun a(): Int { val name = find("u1"); assertNotNull(name); return name.length }
fun b(): Int { val name = find("u1"); Assertions.assertNotNull(name); return name.length }
fun c(): Int { val s = shape(); assertIs<Circle>(s); return s.radius }
fun d(): Int { val s = shape(); assertTrue(s is Circle); return s.radius }
fun e(): Int { val s = shape(); Assertions.assertTrue(s is Circle); return s.radius }
```

```text
===== kotlinc Smart.kt =====
Smart.kt:14:82: error: only safe (?.) or non-null asserted (!!.) calls are allowed on a nullable receiver of type 'String?'.
Smart.kt:17:78: error: unresolved reference 'radius' on receiver of type 'Shape'.
(exit 1)
```

- **막힌 것은 JUnit 의 단언을 쓴 `b` 와 `e` 뿐이다**(오류의 줄 14 · 17 이 실제 파일에서 두 함수의 줄이다). Java 로 쓴 메서드에는 계약이 없어서 컴파일러가 단언 뒤의 타입을 좁히지 못한다. kotlin-test 의 단언을 쓴 `a` · `c` · `d` 는 통과했다.
- **`assertNotNull` 과 `assertIs` 는 값도 돌려준다.** `assertNotNull(find("u1")).length` 처럼 이어 쓸 수 있다. 값을 돌려주므로 테스트 함수의 식 본문에 두면 (5)의 `e` 와 같은 일이 난다. 스마트 캐스트가 되는 조건 자체는 [04번 주제](../04-smart-casts/)가 맡는다. 단언이 지역 `val` 에 걸렸을 때 좁혀진다는 것만 여기서 본다.

### (7) 테스트마다 새 객체 — `@BeforeTest` 와 `lateinit`

테스트 클래스의 프로퍼티는 테스트 사이에 이어지지 않는다. 아래 클래스를 돌려 `init` 과 `@AfterTest` 가 찍는 줄을 봤다.

```kotlin
class LifecycleTest {
    private lateinit var items: MutableList<String>
    private var counter = 0

    init { println("init  #${++created}") }
    @BeforeTest
    fun prepare() { items = mutableListOf("a"); counter++ }
    @AfterTest
    fun cleanUp() { println("after  counter=$counter items=$items") }
    @Test
    fun first() { items += "b"; counter++ }
    @Test
    fun second() { items += "c"; counter++ }

    companion object { var created = 0 }
}
```

```text
init  #1
after  counter=2 items=[a, c]
init  #2
after  counter=2 items=[a, b]
```

- **테스트 함수마다 클래스의 객체를 새로 만든다.** `init` 이 두 번 돌았고 `counter` 는 두 번 다 2 다. JUnit 의 기본 생명 주기(User Guide 의 「per-method」)이고 kotlin-test 가 바꾸지 않는다. `@BeforeTest` 는 테스트마다 그 앞에, `@AfterTest` 는 그 뒤에 돈다. 둘은 `@BeforeEach` · `@AfterEach` 의 별칭이다((1)).
- **객체 밖에 있는 것은 이어진다.** `companion object` 의 `created` 는 2 까지 올랐다.
- **도는 차례는 적은 차례가 아니다.** 이 실행에서는 `second` 가 먼저 돌았다. User Guide 는 기본 차례를 「deterministic but intentionally nonobvious」라고 적는다.
- **`lateinit` 은 준비 함수에서 채우려고 쓴다**([16번 주제](../16-properties-backing-field-lateinit-const/)). 준비 함수에 `@BeforeTest` 가 빠지면 테스트는 `kotlin.UninitializedPropertyAccessException: lateinit property items has not been initialized` 로 실패한다(돌려 봤다). 단언의 실패가 아니라 준비가 안 됐다는 뜻이다.

### (8) 돌지 않는 테스트 — 값을 돌려주는 함수·최상위 함수·`inner` 없는 `@Nested`·클래스 이름

kotlin-test 의 `Test` 문서는 이 표시를 클래스의 멤버 함수에만 붙이고, 인자가 없고 반환 타입이 `Unit` 이어야 한다고 적는다. 그 밖의 자리(최상위 · 확장 · `object` 의 멤버 · 인자가 있거나 `Unit` 이 아닌 반환)에 붙이면 「may lead to compilation or runtime errors, and behavior may vary on different targets」라고 한다. JVM 에서 실제로 무엇이 일어나는지 한 파일에 모아 돌렸다. `price(1)` 은 100 이라, 단언이 든 함수는 **돌기만 하면 실패한다**(`returnsValue` 만 단언 없이 값을 돌려준다).

```kotlin
// PriceTest.kt
@Test
fun topLevel() { assertEquals(0, price(1)) }

class PriceTest {
    @Test
    fun inClass() { assertEquals(0, price(1)) }
    @Test
    fun returnsValue() = price(1)
    fun noAnnotation() { assertEquals(0, price(1)) }
    @Nested
    class NotInner { @Test fun inNested() { assertEquals(0, price(1)) } }
    @Nested
    inner class Inner { @Test fun inInner() { assertEquals(0, price(1)) } }
}

class PriceSpec {
    @Test
    fun inSpec() { assertEquals(0, price(1)) }
}
```

```text
경고: TestEngine with ID 'junit-jupiter' encountered 2 non-critical issues during test discovery:
(1) [WARNING] @Test method 'public final int PriceTest.returnsValue()' must not return a value. It will not be executed.
(2) [WARNING] @Nested class 'PriceTest$NotInner' must not be static. It will only be executed if discovered as a standalone test class. You should remove the annotation or make it non-static to resolve this warning.
| '-- PriceTest [OK]
|   +-- inClass() [X] expected: <0> but was: <100>
|   '-- Inner [OK]
|     '-- inInner() [X] expected: <0> but was: <100>
[         2 tests found           ]
[         2 tests failed          ]
```

- **테스트로 적은 함수 일곱 가운데 둘만 돌았다.** 나머지 다섯은 실패로 보고되지 않고 수에서 빠졌다. 경고가 나온 것은 둘이다 — 값을 돌려주는 함수와 `inner` 가 없는 `@Nested` 클래스. Kotlin 의 중첩 클래스는 `inner` 를 붙이지 않으면 바깥 객체를 갖지 않는 정적 클래스이고([27번 주제](../27-nested-and-inner-classes/)), User Guide 는 「Only non-static nested classes (i.e. inner classes) can serve as `@Nested` test classes」라고 적는다. 다만 그 클래스의 이름이 아래의 무늬에 맞으면(`SmallTest` 처럼) 경고는 그대로 나오고, 묶음이 아니라 따로 선 테스트 클래스로 찾아져 돈다(돌려 봤다).
- **아무 말 없이 빠진 것은 셋이다** — 표시가 없는 `noAnnotation`, 최상위 함수 `topLevel`, 클래스 `PriceSpec` 의 테스트. 런처는 클래스패스를 뒤질 때 이름이 기본 무늬 `^(Test.*|.+[.$]Test.*|.*Tests?)$` 에 맞는 클래스만 연다. 최상위 함수는 `PriceTestKt` 라는 클래스의 정적 메서드가 되므로 이름도 맞지 않고, 그 클래스를 직접 골라 돌려도 「must not be static」 경고와 함께 빠졌다(찾은 테스트 0 · 종료 코드 0). 파일 이름이 `TestTop.kt` 처럼 `Test` 로 시작하면 클래스가 열려 `--scan-classpath` 에서도 이 경고가 나온다.
- 찾은 테스트가 하나도 없어도 종료 코드는 0 이다. `--fail-if-no-tests` 를 주면 2 가 된다(돌려 봤다). `private` 을 붙인 테스트 함수는 「must not be private」 경고와 함께 빠졌고, `object` 안의 테스트는 이 판에서 돌았다 — 문서가 하지 말라고 한 자리이므로 기대지 않는다(둘 다 따로 돌려 봤다).

### (9) 실습의 테스트 파일 읽기 — `@Nested inner class`·백틱 이름·매개변수 테스트

kotlin-test 에 없는 것은 JUnit 의 것을 그대로 쓴다. 묶음(`@Nested`)과 매개변수 테스트(`@ParameterizedTest`)가 그렇다. 그래서 실습의 테스트 파일에는 `kotlin.test` 의 import 와 `org.junit.jupiter` 의 import 가 섞여 있다. 아래 검사 대상의 규칙은 「합계가 5만 원 **이상**이면 배송비 0, 아니면 3000, 음수 합계는 `IllegalArgumentException`」이고, 구현은 `if (total > 50000) 0 else 3000` 으로 적혀 있다.

```kotlin
class ShippingTest {
    @Nested
    inner class Fee {
        @ParameterizedTest
        @CsvSource("0, 3000", "49999, 3000", "50000, 0", "50001, 0")
        fun `fee by total`(total: Int, expected: Int) { assertEquals(expected, shippingFee(total), "total=$total") }
    }
    @Nested
    inner class Rejection {
        @ParameterizedTest
        @ValueSource(ints = [-1, Int.MIN_VALUE])
        fun `negative total is rejected`(total: Int) { assertFailsWith<IllegalArgumentException> { shippingFee(total) } }
    }
}
```

```text
| '-- ShippingTest [OK]
|   +-- Rejection [OK]
|   | '-- negative total is rejected(int) [OK]
|   |   +-- [1] -1 [OK]
|   |   '-- [2] -2147483648 [OK]
|   '-- Fee [OK]
|     '-- fee by total(int, int) [OK]
|       +-- [1] "0", "3000" [OK]
|       +-- [2] "49999", "3000" [OK]
|       +-- [3] "50000", "0" [X] total=50000 ==> expected: <0> but was: <3000>
|       '-- [4] "50001", "0" [OK]
[         6 tests found           ]
[         5 tests successful      ]
[         1 tests failed          ]
```

- **행 하나가 테스트 하나로 세진다.** 함수는 둘인데 찾은 테스트는 6 이다(4 + 2). 실패는 셋째 행 하나이고 나머지 행은 끝까지 돌았다.
- **애너테이션의 배열은 `[ … ]` 로 적는다.** `@ValueSource(ints = [-1, Int.MIN_VALUE])` 가 그 꼴이다. `@CsvSource` 의 행은 문자열이고 JUnit 이 함수의 인자 타입(`Int`)으로 바꿔 넘긴다. 실패한 행이 가리키는 것은 경계다 — 기대 0 · 실제 3000 은 규칙의 「이상」과 구현의 `>` 가 다르다는 것이다.
- 실패 스택의 맨 아래 줄은 `shop.ShippingTest$Fee.fee by total(ShippingTest.kt:15)` 였다. `$Fee` 가 묶음의 클래스다. `@Nested` 의 준비 함수가 쌓이는 차례는 [`playground/java/java-testing/04`](../../../../playground/java/java-testing/04-junit5-nested/)가, 매개변수 테스트의 공급원 종류는 Java 갈래의 61번 주제가 다룬다.

## 문법 — 형태와 규칙

**형태** — (9)의 `ShippingTest` 가 실습의 테스트 파일이 쓰는 꼴이다. 테스트는 클래스의 멤버 함수이고 인자가 없으며 `Unit` 을 돌려준다(이 글에서 인자를 받는 것은 매개변수 테스트뿐이다).

**주의할 꼴** — 컴파일은 되지만 뜻이 다른 꼴이 다섯 있고 모두 위에서 돌렸다: 식 본문으로 쓴 `@Test fun f() = assertFailsWith<E> { … }`((5)) · `inner` 없는 `@Nested class`((8)) · 파일의 최상위에 둔 `@Test fun`((8)) · 준비와 호출을 함께 넣은 `assertFailsWith<RuntimeException> { … }`((5)) · `assertEquals(배열, 배열)`((4)).

## 어디서 틀리나

1. **식 본문으로 쓴 예외 테스트가 통과한 줄 안다.** 돌지 않은 것이다. 경고 한 줄과 찾은 테스트의 수로만 드러난다((5)).
2. **`expected` 와 `but was` 를 거꾸로 읽는다.** 앞이 테스트가 바란 값이고 뒤가 코드가 낸 값이다. 인자를 바꿔 적은 테스트에서는 메시지가 거꾸로다((3)).
3. **스택의 맨 위 줄을 고칠 줄로 본다.** 단언이 던졌으면 맨 위는 JUnit 의 줄이고 내 줄은 맨 아래다. 맨 아래가 `[...]` 이면 내 줄은 잘린 것이다((2)).
4. **「실패 0」을 통과로 읽는다.** 이름이 무늬에 맞지 않는 클래스의 테스트는 경고도 없이 빠진다 — `PriceTest.kt` 의 최상위 함수도 `PriceTestKt` 에 들어가 그렇게 된다((8)).
5. **`lateinit … has not been initialized` 를 검사 대상의 버그로 읽는다.** 테스트의 준비 함수가 돌지 않았다는 뜻이다((7)).
6. **타입 오류를 `assertEquals<Any>` 로 넘긴다.** 컴파일은 되지만 `Long` 과 `Int` 는 `equals` 가 거짓이라 실행에서 실패한다((4)).

## 구현 세부사항 대 언어 보장

이 표는 글의 사실이 문서와 소스가 약속한 것인지, 이 판에서 본 것인지를 나눠 적는다.

| 항목 | 어느 쪽인가 | 근거 |
|---|---|---|
| `kotlin.test.Test` 등 넷이 JUnit 애너테이션의 typealias | kotlin-test-junit5 의 소스(v2.4.20) | (1) |
| 단언 함수의 시그니처 · 계약 · `@OnlyInputTypes` | kotlin-test 의 소스 | (4) · (6) |
| `Asserter` 를 `ServiceLoader` 로 찾고 없으면 `DefaultAsserter` | kotlin-test 의 소스(`AsserterLookup.kt`) | (3) |
| 테스트 함수는 멤버 · 인자 없음 · `Unit` | kotlin-test 의 KDoc | (8) |
| 테스트 메서드는 값을 돌려주지 않는다 · `@Nested` 는 `inner` 만 · 클래스 이름의 기본 무늬 · 종료 코드 | JUnit User Guide 6.1.3 | (8) |
| 실패 메시지의 글자 · 경고 문구 · 스택에 남는 프레임 · `object` 안의 테스트가 도는 것 | 이 판의 관찰 | (2) \~ (5) · (8) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고르는 것 | 왜 |
|---|---|---|
| 예외를 기대한다 | `assertFailsWith<정확한 타입> { 호출 하나 }` + 메시지 단언 | 넓은 타입과 준비 줄이 만드는 거짓 통과를 줄인다((5)) |
| `null` 이 아님을 확인하고 이어 쓴다 | `assertNotNull(x)` | 스마트 캐스트가 된다((6)) |
| 묶음 · 매개변수 테스트 · 실패 모으기 | JUnit 의 `@Nested inner class` · `@ParameterizedTest` · `assertAll` | kotlin-test 에 없다((9) — `assertAll` 은 이 글에서 돌리지 않았다) |

## 핵심 문장

1. **kotlin-test 는 단언 함수와 별칭이고, 테스트를 찾아 부르는 것은 JUnit 이다** — 클래스 파일에는 JUnit 의 애너테이션이 남는다.
2. 실패 메시지는 **기대가 앞, 실제가 뒤**이고, 스택에서 **내 테스트의 줄은 맨 아래**다(열 줄에서 잘리지 않았을 때).
3. `assertEquals` 는 **`Long` 과 `Int` 처럼 무관한 타입의 비교를 컴파일에서 막고**, 같음은 `equals` 가 정한다 — 배열은 `assertContentEquals`.
4. `assertFailsWith` 는 **예외를 돌려주고 하위 타입도 받으며 블록의 어느 줄이 던졌는지 가리지 않는다.**
5. **값을 돌려주는 테스트 함수 · 최상위 함수 · `inner` 없는 `@Nested` · 이름이 무늬에 맞지 않는 클래스의 테스트는 실패하지 않고 빠진다**(`inner` 없는 `@Nested` 는 이름이 무늬에 맞으면 따로 돈다).

## 관련 자료

- [34번 주제](../34-exceptions-nothing-and-try-expression/) — 선행. 예외가 위로 올라가는 규칙. `kotlin.test.fail` 의 반환 타입이 `Nothing` 이라는 것도 거기서 봤다.
- [51번 주제](../51-preconditions-require-check-error-todo/) — `require` · `check` 가 던지는 예외와 계약. 여기의 `assertFailsWith` 가 검사하는 쪽이다. [04번](../04-smart-casts/) · [16번](../16-properties-backing-field-lateinit-const/) · [22번](../22-data-class-generated-members/) · [27번](../27-nested-and-inner-classes/) — 스마트 캐스트 · `lateinit` · `data class` 의 `equals` · `inner`.
- [`cs/testing`](../../../../cs/testing/) — 무엇을 어떻게 검사할 것인가. [11편](../../../../cs/testing/11-test-data-and-fixtures/)은 픽스처, [12편](../../../../cs/testing/12-test-smells-and-xunit-patterns/)은 단언 스타일을 다룬다. 다른 언어의 테스트 도구는 [Go 49번](../../../go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/) · [Rust 58번](../../../rust/syntax/58-testing-unit-integration-and-doc-tests/).
- 출처 — [kotlin-test 의 소스(v2.4.20)](https://github.com/JetBrains/kotlin/tree/v2.4.20/libraries/kotlin.test) · [kotlin.test API](https://kotlinlang.org/api/core/kotlin-test/) · [Gradle 설정의 테스트 라이브러리 절](https://kotlinlang.org/docs/gradle-configure-project.html) · [코딩 규약](https://kotlinlang.org/docs/coding-conventions.html) · [JUnit User Guide 6.1.3](https://docs.junit.org/6.1.3/overview.html).

## 용어 풀이

> **`Asserter`** — kotlin-test 의 단언 함수가 실패 알림을 맡기는 인터페이스. 어댑터가 자기 구현을 내놓는다.

> **런처(launcher)** — 테스트를 찾아 엔진에 넘기고 결과를 모아 찍는 프로그램. 이 글은 명령줄용인 ConsoleLauncher 를 쓴다.

## 더 들어가면

- **코루틴을 쓰는 테스트** — User Guide 는 `suspend` 테스트 함수와 `runTest` 를 쓰는 꼴을 보인다. 이 글은 돌리지 않았다.
- **클래스마다 한 번 도는 준비** — kotlin-test 에는 별칭이 없어 JUnit 의 `@BeforeAll` 을 직접 쓴다. User Guide 는 Kotlin 에서는 「per-class」 생명 주기로 바꾸면 쓰기 쉽다고 적는다. 이 글은 돌리지 않았다.

## 실행 환경

**기준 소스** — kotlinc 2.4.20 배포본에 든 `kotlin-test-sources.jar` · `kotlin-test-junit5-sources.jar` 를 풀어 읽었고, 같은 파일이 저장소 `JetBrains/kotlin` 의 태그 `v2.4.20` 아래 `libraries/kotlin.test/` 에 있는 것을 확인했다. JUnit 은 User Guide 6.1.3 의 쪽들(Test Classes and Methods · Nested Tests · Test Instance Lifecycle · Test Execution Order · Console Launcher · Stack Trace Pruning · Discovery Issues)을 받아 읽었다.
**실행 검증** — 이 글의 출력 · 오류 · 경고는 모두 **kotlinc 2.4.20**(`kotlinc -version` 이 `kotlinc-jvm 2.4.20 (JRE 21.0.5+11-LTS)`) **· Temurin JDK 21.0.5 · junit-platform-console-standalone 6.1.3**(리눅스 x86-64)에서 실제로 얻었다. `kotlin-test.jar` 와 `kotlin-test-junit5.jar` 는 kotlinc 배포본의 `lib/` 에 든 것이고 JUnit 은 Maven Central 에서 받았다. 런처는 `execute --disable-ansi-colors --disable-banner --details-theme=ascii --scan-classpath out` 으로 돌렸다.
**출력에서 뺀 것** — 엔진의 줄(`JUnit Platform Suite` · `JUnit Jupiter` · `JUnit Vintage`) · `MethodSource […]` 줄 · 경고의 시각 줄과 `Source:` 줄 · 실패 목록의 일부 · 컨테이너의 수와 요약의 일부 줄 · 걸린 시간 · 컴파일 오류의 소스 인용 줄과 (1)에서 같은 이름에 걸린 나머지 오류. (4)의 일곱 줄은 이름 차례로 다시 늘어놓았다(런처가 찍은 차례는 다르다). 소스는 import 와 검사 대상을 줄여 보인 곳이 있다((2)는 파일 전체라 스택의 줄 번호와 맞는다). 객체의 해시(`@16ecee1` 등)는 실행마다 다를 수 있다.
**버전** — 2026-12-31 기준 Kotlin 의 최신 정식 판은 2.5.0(2026-12-02)이고 JUnit 의 최신 정식 판은 6.1.3 이다. 이 갈래의 기준 판인 2.4.20 으로 돌렸고 2.5.0 에서는 돌리지 않았다. 사이트의 실습 러너가 쓰는 판은 확인하지 못했다 — 판이 다르면 메시지의 글자와 경고 문구가 다를 수 있다.
**경계** — 테스트 설계 · 테스트 대역 · 픽스처 전략은 `cs/testing` 이, 콘솔 런처의 상태와 요약 · `assertThrows` · `assertAll` · 매개변수 테스트의 공급원은 Java 갈래의 61번 주제가 맡는다. 멀티플랫폼(JS · Native)에서의 kotlin-test 와 JUnit 4 · TestNG 어댑터는 다루지 않았다.
