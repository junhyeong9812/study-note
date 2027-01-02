# kotlin/syntax/59 — kotlin-test 와 JUnit: 단언 함수·어댑터·실패 출력 읽기 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. ★ 같은 테스트 파일을 세 가지 클래스패스로 컴파일하면 (예측)

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals

class GreeterTest {
    @Test
    fun greets() {
        assertEquals("Hello, Kim", "Hello, " + "Kim")
    }
}
```

```text
(가) kotlinc -cp kotlin-test.jar GreeterTest.kt
(나) kotlinc -cp kotlin-test.jar:kotlin-test-junit5.jar GreeterTest.kt
(다) kotlinc -cp kotlin-test.jar:kotlin-test-junit5.jar:junit-platform-console-standalone-6.1.3.jar GreeterTest.kt
```

- 세 명령 가운데 컴파일되는 것은 어느 것인가? 컴파일되지 않는 명령은 소스의 어느 이름에서 막히는가?
- (가)에서 `assertEquals` 의 import 는 통과하는가? 그 차이는 `kotlin-test.jar` 에 무엇이 들어 있고 무엇이 없다는 뜻인가?
- 컴파일된 클래스 파일에서 `greets` 메서드에 붙어 있는 애너테이션의 이름은 무엇인가?
- 이 파일에는 `main` 이 없다. `greets` 를 찾아 부르는 것은 kotlin-test 인가 JUnit 인가?

2. ★ 이 실행에서 네 테스트의 상태와 종료 코드는 무엇이고, 실패마다 스택의 어느 줄을 보나 (예측)

```kotlin
class Cart {
    private val prices = mutableListOf<Int>()
    fun add(price: Int) { prices += price }
    fun total(): Int = prices.sum()
    fun average(): Int = prices.sum() / prices.size
}

fun cartOf(vararg prices: Int): Cart = Cart().apply { prices.forEach(::add) }
```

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

조건 — kotlin-test · kotlin-test-junit5 · JUnit 6.1.3 을 클래스패스에 두고 콘솔 런처로 돌린다.

- 네 테스트는 각각 통과 · 실패 · 건너뜀 가운데 무엇인가? 요약의 「tests found」 · 「tests skipped」 · 「tests successful」 · 「tests failed」는 각각 몇이고 종료 코드는 무엇인가?
- 실패한 테스트마다 올라온 예외는 어떤 종류인가? 엔진에게 그 둘은 다른 종류의 실패인가?
- `total of two items` 의 실패 메시지에서 3000 과 2000 은 각각 어느 자리에 찍히는가?
- 실패마다 스택의 맨 위 줄과 맨 아래 줄은 어느 파일의 줄인가? 고칠 곳을 찾으려면 어느 줄부터 보겠는가?

3. ★ 같은 프로그램을 두 클래스패스로 돌리면 메시지와 예외 클래스는 어떻게 다른가 (예측)

```kotlin
import kotlin.test.assertEquals
import kotlin.test.assertNotNull

var built = 0
fun describe(): String { built++; return "두 물건의 합" }

fun show(label: String, block: () -> Unit) {
    try {
        block()
        println("$label -> passed")
    } catch (e: AssertionError) {
        println("$label -> ${e.javaClass.name}: ${e.message}")
    }
}

fun main() {
    show("a") { assertEquals(3000, 2000, describe()) }
    show("b") { assertEquals(2000, 3000) }
    show("c") { assertNotNull(null as String?) }
    repeat(3) { assertEquals(1, 1, describe()) }
    println("built = $built")
}
```

```text
(가) java -cp out:kotlin-stdlib.jar:kotlin-test.jar MessagesKt
(나) java -cp out:kotlin-stdlib.jar:kotlin-test.jar:kotlin-test-junit5.jar:junit-platform-console-standalone-6.1.3.jar MessagesKt
```

- (가)와 (나)에서 `a` 줄에 찍히는 예외 클래스는 각각 무엇인가? 두 값과 직접 준 메시지는 어떤 차례로 놓이는가?
- 두 실행에서 달라지는 것은 무엇이고, 그것을 정하는 것은 소스의 어느 줄도 아니라면 무엇인가?
- `b` 의 메시지는 「기대」 자리에 무엇을 찍는가? 코드가 낸 값이 2000 이고 바란 값이 3000 이었다면 이 메시지는 어떻게 읽히는가?
- 마지막 줄의 `built` 는 몇인가? 통과한 세 번의 단언에서 `describe` 가 불리는가?

4. 어느 줄이 컴파일되지 않고, 어느 테스트가 통과하는가 (예측)

```kotlin
import kotlin.test.assertEquals

fun count(): Int = 1

fun a() = assertEquals(1L, 1)
fun b() = assertEquals(1L, count())
fun c() = assertEquals("1", count())
fun d() = assertEquals(1L, count().toLong())
fun e() = assertEquals<Any>(1L, count())
```

```kotlin
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals

class Point(val x: Int, val y: Int)
data class Money(val amount: Int, val currency: String)

class EqualityTest {
    @Test fun a_dataClass() = assertEquals(Money(1000, "KRW"), Money(1000, "KRW"))
    @Test fun b_plainClass() = assertEquals(Point(1, 2), Point(1, 2))
    @Test fun c_list() = assertEquals(listOf(1, 2, 3), mutableListOf(1, 2, 3))
    @Test fun d_array() = assertEquals(intArrayOf(1, 2, 3), intArrayOf(1, 2, 3))
    @Test fun e_arrayContent() = assertContentEquals(intArrayOf(1, 2, 3), intArrayOf(1, 2, 4))
    @Test fun f_double() = assertEquals(0.3, 0.1 + 0.2)
    @Test fun g_doubleTolerance() = assertEquals(0.3, 0.1 + 0.2, 1e-9)
}
```

- 첫 파일의 다섯 함수 가운데 컴파일되지 않는 것은 어느 것인가? `a` 와 `b` 는 왜 갈리는가?
- `e` 는 컴파일되는가? 실행하면 단언은 통과하는가?
- 둘째 파일의 일곱 테스트 가운데 통과하는 것은 어느 것인가?
- `b_plainClass` 와 `d_array` 의 실패 메시지에서 두 값은 서로 다른 글자로 찍히는가? 그것은 무엇을 뜻하는가?
- 일곱 테스트는 모두 식 본문(`= …`)으로 적혀 있다. 그래도 테스트로 도는 까닭은 무엇인가?

5. ★ 여섯 테스트 가운데 검사하려던 것을 검사하지 못한 채 넘어가는 것은 어느 것인가 (예측)

```kotlin
class Account(initial: Int) {
    var balance: Int = initial
        private set

    init {
        require(initial >= 0) { "initial must not be negative: $initial" }
    }

    fun withdraw(amount: Int) {
        require(amount > 0) { "amount must be positive: $amount" }
        check(amount <= balance) { "insufficient balance: $balance < $amount" }
        balance -= amount
    }

    fun withdrawUnchecked(amount: Int) {
        balance -= amount
    }
}
```

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith

class AccountTest {
    @Test
    fun first() {
        val error = assertFailsWith<IllegalArgumentException> { Account(100).withdraw(0) }
        assertEquals("amount must be positive: 0", error.message)
    }

    @Test
    fun second() { assertFailsWith<IllegalStateException> { Account(100).withdrawUnchecked(500) } }

    @Test
    fun third() { assertFailsWith<IllegalArgumentException>("잔액보다 큰 출금") { Account(100).withdraw(500) } }

    @Test
    fun fourth() { assertFailsWith<RuntimeException> { Account(100).withdraw(500) } }

    @Test
    fun fifth() = assertFailsWith<IllegalStateException> { Account(100).withdrawUnchecked(500) }

    @Test
    fun sixth() {
        assertFailsWith<IllegalArgumentException> { val account = Account(-100); account.withdraw(0) }
    }
}
```

- 여섯 테스트는 각각 통과 · 실패 · 돌지 않음 가운데 무엇인가? 요약의 「tests found」는 몇인가?
- `second` 와 `fifth` 는 블록이 같다. 두 테스트의 결과가 같은가? 다르다면 무엇이 그 차이를 만드는가?
- `third` 의 실패 메시지에는 직접 준 글과 던져진 예외가 어떻게 놓이는가?
- 통과한 테스트 가운데 「막혀야 할 출금이 막힌다」를 실제로 확인한 것은 어느 것이고, 확인하지 못한 것은 어느 것인가?

6. 다섯 함수 가운데 컴파일되지 않는 것은 어느 것인가 (예측)

```kotlin
import kotlin.test.assertIs
import kotlin.test.assertNotNull
import kotlin.test.assertTrue
import org.junit.jupiter.api.Assertions

sealed interface Shape
class Circle(val radius: Int) : Shape
class Square(val side: Int) : Shape

fun find(id: String): String? = if (id == "u1") "kim" else null
fun shape(): Shape = Circle(3)

fun a(): Int { val name = find("u1"); assertNotNull(name); return name.length }
fun b(): Int { val name = find("u1"); Assertions.assertNotNull(name); return name.length }
fun c(): Int { val s = shape(); assertIs<Circle>(s); return s.radius }
fun d(): Int { val s = shape(); assertTrue(s is Circle); return s.radius }
fun e(): Int { val s = shape(); Assertions.assertTrue(s is Circle); return s.radius }
```

- 다섯 함수 가운데 컴파일 오류가 나는 것은 어느 것이고, 오류는 어느 식에서 나는가?
- `a` 와 `b` 는 하는 일이 같아 보인다. 컴파일러가 둘을 다르게 다루는 까닭은 무엇인가?
- `assertNotNull(find("u1")).length` 라고 한 줄로 쓸 수 있는가? 그 까닭은 무엇인가?

7. ★ 찍히는 네 줄은 무엇이고, 둘째 클래스의 테스트는 왜 실패하는가 (예측)

```kotlin
import kotlin.test.AfterTest
import kotlin.test.BeforeTest
import kotlin.test.Test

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

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals

class LateinitTest {
    private lateinit var items: MutableList<String>

    fun prepare() {
        items = mutableListOf("a")
    }

    @Test
    fun usesItems() {
        assertEquals(1, items.size)
    }
}
```

- `LifecycleTest` 가 찍는 `after` 두 줄에서 `counter` 는 각각 얼마이고 `items` 에는 무엇이 들어 있는가? `init` 은 몇 번 찍히는가?
- `first` 와 `second` 가운데 어느 것이 먼저 도는지 소스만 보고 말할 수 있는가? 찍히는 값은 그 차례에 기대는가?
- `created` 는 끝에 얼마인가? `counter` 와 무엇이 다른가?
- `LateinitTest.usesItems` 는 어떤 예외로 실패하는가? 그 실패는 검사 대상의 잘못을 알리는가?

8. ★ 이 파일에서 도는 테스트는 몇 개이고, 돌지 않는 것 가운데 경고가 나오는 것은 어느 것인가 (경계)

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals
import org.junit.jupiter.api.Nested

fun price(quantity: Int): Int = quantity * 100

@Test
fun standalone() { assertEquals(0, price(1)) }

class PriceTest {
    @Test
    fun basic() { assertEquals(0, price(1)) }

    @Test
    fun shortForm() = price(1)

    fun helperCheck() { assertEquals(0, price(1)) }

    @Nested
    class Small { @Test fun small() { assertEquals(0, price(1)) } }

    @Nested
    inner class Large { @Test fun large() { assertEquals(0, price(1)) } }
}

class PriceSpec {
    @Test
    fun spec() { assertEquals(0, price(1)) }
}
```

조건 — 파일 이름은 `PriceTest.kt` 이고, 콘솔 런처를 `--scan-classpath` 로 돌린다. 단언이 든 함수는 돌기만 하면 실패한다.

- 요약의 「tests found」와 「tests failed」는 각각 몇인가? 도는 것은 어느 함수인가?
- 돌지 않는 함수 가운데 런처가 경고로 알려 주는 것은 어느 것이고, 아무 말 없이 빠지는 것은 어느 것인가?
- `standalone` 은 컴파일하면 어느 클래스의 어떤 메서드가 되는가? 그 클래스는 런처의 기본 이름 무늬에 맞는가?
- `Small` 과 `Large` 는 한 낱말만 다르다. 그 낱말이 클래스의 무엇을 바꾸는가?

9. 이 실행에서 찾은 테스트는 몇 개이고, 실패하는 행은 무엇을 가리키는가 (예측)

```kotlin
package shop

fun shippingFee(total: Int): Int {
    require(total >= 0) { "total must not be negative: $total" }
    return if (total > 50000) 0 else 3000
}
```

```kotlin
package shop

import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import org.junit.jupiter.api.Nested
import org.junit.jupiter.params.ParameterizedTest
import org.junit.jupiter.params.provider.CsvSource
import org.junit.jupiter.params.provider.ValueSource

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

조건 — 배송비의 규칙은 「합계가 5만 원 이상이면 0, 아니면 3000」이다.

- 테스트 함수는 둘이다. 요약의 「tests found」는 몇이고, 통과와 실패는 각각 몇인가?
- 실패하는 행은 어느 것이고 메시지의 세 부분(직접 준 글 · 기대 · 실제)은 각각 무엇인가?
- 그 실패는 테스트의 기대가 틀린 것인가, 구현이 규칙과 다른 것인가? 어느 글자를 고치면 되는가?
- 이 파일에서 `kotlin.test` 의 것과 JUnit 의 것은 각각 무엇인가? JUnit 의 것을 직접 쓰는 까닭은 무엇인가?

10. ★ 「0 tests failed · exit 0」인 이 테스트 파일이 말해 주지 않는 것은 무엇인가 (연결)

```kotlin
class Coupon(val percent: Int) {
    init {
        require(percent in 1..100) { "percent out of range: $percent" }
    }

    fun apply(price: Int): Int {
        return price - price * percent / 100
    }
}
```

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith

class CouponTest {
    @Test
    fun `ten percent off`() {
        assertEquals(900, Coupon(10).apply(1000))
    }

    @Test
    fun `negative price is rejected`() =
        assertFailsWith<IllegalArgumentException> { Coupon(10).apply(-1000) }

    @Test
    fun `negative price is rejected with message`() {
        val error = assertFailsWith<IllegalArgumentException> {
            val coupon = Coupon(0)
            coupon.apply(-1000)
        }
        assertEquals(true, error.message != null)
    }
}

class CouponSpec {
    @Test
    fun `negative price throws`() {
        assertFailsWith<IllegalArgumentException> { Coupon(10).apply(-1000) }
    }
}
```

조건 — `Coupon` 의 규칙은 셋이다: 할인율은 1 이상 100 이하여야 한다 · `apply` 는 할인한 값을 돌려준다 · 음수 가격을 넘기면 `IllegalArgumentException` 을 던진다. 팀은 콘솔 런처의 출력에서 「0 tests failed」와 종료 코드 0 만 보고 넘어갔다.

- 이 실행의 「tests found」와 「tests successful」은 몇인가? `@Test` 가 붙은 함수는 넷인데 나머지는 어떻게 됐는가?
- 세 규칙 가운데 `Coupon` 이 지키지 않는 것은 어느 것인가? 그 규칙을 검사하려고 쓴 테스트는 몇 개이고, 그 가운데 그것을 알린 테스트가 있는가?
- 그 테스트들은 각각 어떤 까닭으로 버그를 놓쳤는가?
- 테스트 파일과 런처의 옵션을 어떻게 고치겠는가? 고친 뒤 실패하는 테스트는 몇 개가 되는가?

## 실행 환경

**환경** — kotlinc 2.4.20 · Temurin JDK 21.0.5 · JUnit 6.1.3(`junit-platform-console-standalone-6.1.3.jar`) · kotlinc 배포본의 `kotlin-test.jar` 와 `kotlin-test-junit5.jar`.

테스트 클래스를 돌리는 문항은 세 jar 를 모두 클래스패스에 두고 콘솔 런처의 `execute --scan-classpath` 로 돌린다고 본다(1번과 3번은 문항이 적은 클래스패스를 따른다).
예측 문항은 **소스만 보고 상태와 수를 적은 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 테스트는 무엇을 확인했고 무엇을 확인하지 못했나」** 를 먼저 적는다.
실패 메시지의 글자 하나하나를 외우는 것은 묻지 않는다 — 어느 값이 어느 자리에 오는지를 묻는다.
선행 — [34번 주제](../34-exceptions-nothing-and-try-expression/) · [51번 주제](../51-preconditions-require-check-error-todo/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
