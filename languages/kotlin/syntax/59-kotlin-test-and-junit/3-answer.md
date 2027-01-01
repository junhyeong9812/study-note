# kotlin/syntax/59 — kotlin-test 와 JUnit: 단언 함수·어댑터·실패 출력 읽기 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. (다)만 컴파일된다 — `kotlin-test.jar` 에는 단언만 있고, `Test` 는 어댑터가 JUnit 의 애너테이션에 붙인 별칭이다

**출력**

```text
(가) GreeterTest.kt:1:20: error: unresolved reference 'Test'.
     GreeterTest.kt:5:6: error: unresolved reference 'Test'.
(나) GreeterTest.kt:1:20: error: unresolved reference 'Test'.
     GreeterTest.kt:5:6: error: cannot access class 'org.junit.jupiter.api.Test'. Check your module classpath for missing or conflicting dependencies.
     GreeterTest.kt:5:6: error: illegal annotation class 'Test'.
(다) (exit 0)
```

**왜 그런가**

- ★ **(가)와 (나)는 둘 다 `Test` 에서 막힌다.** (가)에서는 `kotlin.test.Test` 라는 이름 자체가 없고, (나)에서는 이름은 있는데 그것이 가리키는 JUnit 의 클래스가 없다.
- **(가)에서 `assertEquals` 의 import 는 통과한다.** `kotlin-test.jar` 에는 단언 함수가 들어 있고 JVM 용 `Test` 는 들어 있지 않다. `Test` · `Ignore` · `BeforeTest` · `AfterTest` 를 정의하는 것은 어댑터 `kotlin-test-junit5` 이고, 넷 모두 JUnit 애너테이션의 typealias 다.
- **클래스 파일에 남는 이름은 `org.junit.jupiter.api.Test` 다.** 별칭은 컴파일하면 가리키는 것으로 바뀐다.
- **`greets` 를 찾아 부르는 것은 JUnit 이다.** 런처가 클래스를 고르고 Jupiter 엔진이 `@Test` 가 붙은 메서드를 찾아 부른다. kotlin-test 는 테스트를 찾거나 돌리지 않는다.

### 2. 통과 1 · 실패 2 · 건너뜀 1 · 종료 코드 1 — 단언이 던졌으면 내 줄은 스택의 맨 아래다

**출력**

```text
|   +-- sums prices() [OK]
|   +-- average of empty cart() [X] / by zero
|   +-- total of two items() [X] 두 물건의 합 ==> expected: <3000> but was: <2000>
|   '-- not yet() [S] public final void CartTest.not yet() is @Disabled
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

**왜 그런가**

- **`sums prices` 통과 · `total of two items` 와 `average of empty cart` 실패 · `not yet` 건너뜀.** 찾은 4 · 건너뜀 1 · 통과 1 · 실패 2 이고 종료 코드는 1 이다. `@Ignore` 는 JUnit 의 `@Disabled` 의 별칭이라 그 테스트는 돌지 않고 실패로도 세지 않는다.
- ★ **두 실패의 예외는 종류가 다르다.** `total of two items` 는 단언이 던진 `AssertionFailedError`, `average of empty cart` 는 검사 대상의 나눗셈이 던진 `ArithmeticException` 이다. 엔진에게는 둘 다 「테스트에서 예외가 올라왔다」로 같은 실패다.
- **3000 이 `expected` 자리, 2000 이 `but was` 자리다.** 첫 인자가 기대값이고 직접 준 글은 맨 앞에 `==>` 로 이어진다.
- ★ **단언의 실패에서는 맨 위가 JUnit 의 줄이고 맨 아래가 내 테스트의 줄(`CartTest.kt:10`)이다.** 그 사이는 kotlin-test 의 프레임이다. 검사 대상이 던진 실패에서는 맨 위가 검사 대상의 줄(`Cart.kt:5`)이고 그 아래가 테스트의 줄이다. 그래서 단언의 실패는 맨 아래 줄에서 어떤 기대였는지를 읽고, 다른 예외는 맨 위 줄에서 던진 곳을 읽는다.

### 3. (가)는 `AssertionError` 와 kotlin-test 의 글, (나)는 `AssertionFailedError` 와 JUnit 의 글 — `built` 는 두 번 다 4

**출력**

```text
(가)
a -> java.lang.AssertionError: 두 물건의 합. Expected <3000>, actual <2000>.
b -> java.lang.AssertionError: Expected <2000>, actual <3000>.
c -> java.lang.AssertionError: Expected value to be not null.
built = 4
(나)
a -> org.opentest4j.AssertionFailedError: 두 물건의 합 ==> expected: <3000> but was: <2000>
b -> org.opentest4j.AssertionFailedError: expected: <2000> but was: <3000>
c -> org.opentest4j.AssertionFailedError: actual value is null ==> expected: not <null>
built = 4
```

**왜 그런가**

- ★ **달라지는 것은 예외 클래스와 메시지의 꼴이고, 정하는 것은 실행 클래스패스다.** 단언 함수는 실패 알림을 `asserter` 에게 넘기는데, JVM 에서는 `ServiceLoader` 로 어댑터가 내놓은 `Asserter` 를 찾고 없으면 `DefaultAsserter` 를 쓴다. 소스는 한 글자도 같다.
- **두 쪽 모두 직접 준 글이 맨 앞, 기대가 그다음, 실제가 마지막이다.** 잇는 글자만 다르다(`. ` 대 ` ==> `).
- **`b` 는 기대 자리에 2000 을 찍는다.** 인자를 거꾸로 적은 것이다. 바란 값이 3000 이었다면 이 메시지는 「2000 을 바랐는데 3000 이 나왔다」로 거꾸로 읽힌다. 통과와 실패는 바뀌지 않는다.
- **`built` 는 4 다.** `a` 에서 한 번, 통과한 세 단언에서 세 번 불렸다. 메시지 인자는 `String?` 이라 단언을 부르기 전에 평가된다.

### 4. `b` · `c` 는 컴파일되지 않고 `e` 는 실행에서 실패한다 — 테스트는 `a_dataClass` · `c_list` · `g_doubleTolerance` 만 통과

**출력**

```text
===== kotlinc Types.kt =====
Types.kt:6:11: error: type inference failed. The value of the type parameter 'T' must be mentioned in input types (argument types, receiver type, or expected type). Try to specify it explicitly.
Types.kt:7:11: error: (같은 글)
===== EqualityTest =====
|   +-- a_dataClass() [OK]
|   +-- b_plainClass() [X] expected: <Point@61884cb1> but was: <Point@75ed9710>
|   +-- c_list() [OK]
|   +-- d_array() [X] expected: [I@1fdfafd2<[1, 2, 3]> but was: [I@14c01636<[1, 2, 3]>
|   +-- e_arrayContent() [X] Array elements differ at index 2. Expected element <3>, actual element <4>.
|   |     Expected <[1, 2, 3]>, actual <[1, 2, 4]>.
|   +-- f_double() [X] expected: <0.3> but was: <0.30000000000000004>
|   +-- g_doubleTolerance() [OK]
```

**왜 그런가**

- ★ **`assertEquals` 의 타입 인자 `T` 는 두 인자의 타입 가운데 하나여야 한다**(`@OnlyInputTypes`). `b` 는 `Long` 과 `Int`, `c` 는 `String` 과 `Int` 라 둘을 함께 받을 타입이 인자에 없다. `a` 의 `1` 은 리터럴이라 `Long` 으로 읽혀 통과한다.
- **`e` 는 컴파일되고 실행에서 실패한다.** `Any` 라고 직접 적어 타입 검사를 넘겼지만 `Long` 1 과 `Int` 1 은 `equals` 가 거짓이다.
- **같음은 `equals` 가 정한다.** `data class` 와 `List` 는 내용을 견주는 `equals` 가 있어 통과하고, 보통 클래스와 배열은 같은 객체인지만 봐서 실패한다. `0.1 + 0.2` 는 `0.3` 과 같은 `Double` 이 아니고, 오차를 주면 통과한다.
- **`b_plainClass` 의 두 값은 해시만 다르고, `d_array` 는 내용의 글자가 같아 타입과 해시가 앞에 붙었다.** 둘 다 「내용은 같아 보이는데 `equals` 가 거짓」이라는 신호다. 보통 클래스는 `data` 로 만들거나 필드를 따로 견주고, 배열은 `assertContentEquals` 로 견준다(`e_arrayContent` 처럼 다른 자리를 알려 준다).
- **식 본문이어도 도는 것은 `assertEquals` 와 `assertContentEquals` 가 `Unit` 을 돌려주기 때문이다.** 함수의 반환 타입이 `Unit` 이면 JVM 에서 `void` 메서드가 된다.

### 5. `first` · `fourth` · `sixth` 통과, `second` · `third` 실패, `fifth` 는 돌지 않는다 — 찾은 테스트는 5

**출력**

```text
경고: TestEngine with ID 'junit-jupiter' encountered a non-critical issue during test discovery:
(1) [WARNING] @Test method 'public final java.lang.IllegalStateException AccountTest.fifth()' must not return a value. It will not be executed.
|   +-- fourth() [OK]
|   +-- second() [X] Expected an exception of class java.lang.IllegalStateException to be thrown, but was completed successfully.
|   +-- first() [OK]
|   +-- sixth() [OK]
|   '-- third() [X] 잔액보다 큰 출금. Expected an exception of class java.lang.IllegalArgumentException to be thrown, but was java.lang.IllegalStateException: insufficient balance: 100 < 500
[         5 tests found           ]
[         3 tests successful      ]
[         2 tests failed          ]
```

**왜 그런가**

- ★ **`second` 는 실패하고 `fifth` 는 돌지 않는다.** 블록은 같지만 `fifth` 는 식 본문이라 함수의 반환 타입이 `assertFailsWith` 가 돌려주는 `IllegalStateException` 이 된다. Jupiter 는 값을 돌려주는 `@Test` 메서드를 실행하지 않고 경고만 낸다. `withdrawUnchecked` 가 아무것도 던지지 않는다는 같은 버그를 `second` 는 알리고 `fifth` 는 알리지 못한다.
- **`third` 의 메시지는 직접 준 글 · 기대한 타입 · 실제로 던져진 예외의 차례다.** 잔액보다 큰 출금은 `check` 가 막으므로 `IllegalStateException` 이 나온다. 기대한 타입이 틀린 테스트다.
- **`first` 는 확인했다.** 돌려받은 예외의 메시지까지 견줘, `withdraw(0)` 의 `require` 가 던진 것임을 본다.
- **`fourth` 는 막힌다는 것까지만 확인했다.** `withdraw(500)` 에 닿았고 그것이 던졌으니 `check` 를 지우면 실패한다. 그러나 `RuntimeException` 을 기대해 어떤 하위 타입이 나와도 통과하므로, 잔액 때문에 막혔는지는 말해 주지 않는다.
- ★ **`sixth` 는 통과했지만 확인하지 못했다.** 준비 줄 `Account(-100)` 이 `IllegalArgumentException` 을 던져 통과했고 `withdraw(0)` 은 불리지도 않았다 — `withdraw` 의 `require` 를 지워도 통과한다.

### 6. `b` 와 `e` 가 컴파일되지 않는다 — 스마트 캐스트를 만드는 것은 kotlin-test 단언의 계약이다

**출력**

```text
Smart.kt:14:82: error: only safe (?.) or non-null asserted (!!.) calls are allowed on a nullable receiver of type 'String?'.
Smart.kt:17:78: error: unresolved reference 'radius' on receiver of type 'Shape'.
```

**왜 그런가**

- **오류는 `b` 의 `name.length` 와 `e` 의 `s.radius` 에서 난다.** 둘 다 JUnit 의 `Assertions` 를 쓴 함수다.
- ★ **kotlin-test 의 `assertNotNull` · `assertIs` · `assertTrue` 에는 계약이 적혀 있다.** 「이 함수가 돌아왔으면 인자는 `null` 이 아니다(그 타입이다 · 참이다)」를 컴파일러가 읽어 그 뒤에서 타입을 좁힌다. Java 로 쓴 JUnit 의 메서드에는 계약이 없어서 좁혀지지 않는다.
- **한 줄로 쓸 수 있다.** `assertNotNull` 은 `null` 이 아닌 타입의 값을 돌려준다(`assertIs` 도 그 타입의 값을 돌려준다).

### 7. `counter` 는 두 번 다 2, `items` 는 `[a, b]` 와 `[a, c]`, `init` 은 두 번 — `LateinitTest` 는 준비가 돌지 않아 실패한다

**출력**

```text
init  #1
after  counter=2 items=[a, c]
init  #2
after  counter=2 items=[a, b]
|   '-- usesItems() [X] lateinit property items has not been initialized
    => kotlin.UninitializedPropertyAccessException: lateinit property items has not been initialized
       LateinitTest.usesItems(LateinitTest.kt:13)
```

**왜 그런가**

- ★ **테스트 함수마다 클래스의 객체를 새로 만든다.** 그래서 `init` 이 두 번 돌고, `counter` 는 매번 0 에서 시작해 준비에서 한 번 · 테스트에서 한 번 올라 2 가 된다. `items` 도 준비가 매번 새로 만든다.
- **어느 것이 먼저 도는지는 소스만 보고 말할 수 없다.** 이 실행에서는 `second` 가 먼저였다. 찍히는 값은 차례에 기대지 않는다 — 객체가 따로이기 때문이다(`init` 의 번호만 차례를 따른다).
- **`created` 는 2 다.** `companion object` 의 프로퍼티는 객체마다 있지 않고 하나뿐이라 테스트 사이에 이어진다.
- ★ **`usesItems` 는 `UninitializedPropertyAccessException` 으로 실패한다.** `prepare` 에 `@BeforeTest` 가 없어 아무도 부르지 않았다. 이 실패는 검사 대상이 아니라 테스트의 준비가 잘못됐다는 것을 알린다.

### 8. 찾은 2 · 실패 2 — 경고는 `shortForm` 과 `Small`, 아무 말 없이 빠지는 것은 `standalone` · `helperCheck` · `spec`

**출력**

```text
경고: TestEngine with ID 'junit-jupiter' encountered 2 non-critical issues during test discovery:
(1) [WARNING] @Test method 'public final int PriceTest.shortForm()' must not return a value. It will not be executed.
(2) [WARNING] @Nested class 'PriceTest$Small' must not be static. It will only be executed if discovered as a standalone test class. You should remove the annotation or make it non-static to resolve this warning.
| '-- PriceTest [OK]
|   +-- basic() [X] expected: <0> but was: <100>
|   '-- Large [OK]
|     '-- large() [X] expected: <0> but was: <100>
[         2 tests found           ]
[         2 tests failed          ]
```

**왜 그런가**

- **도는 것은 `basic` 과 `large` 다.** 나머지 다섯은 실패하지 않고 수에서 빠진다.
- ★ **경고가 나오는 것은 엔진이 「테스트로 표시됐지만 규칙을 어겼다」고 알아본 것뿐이다.** `shortForm` 은 `Int` 를 돌려주고, `Small` 은 `inner` 가 없어 정적 중첩 클래스다(그 안의 `small` 이 함께 빠진다 — 이름이 `SmallTest` 였다면 경고는 그대로이고 따로 선 테스트 클래스로 찾아져 돌았을 것이다).
- ★ **아무 말 없이 빠지는 셋은 엔진이 보지도 못한 것이다.** `helperCheck` 에는 표시가 없다. `spec` 은 클래스 이름 `PriceSpec` 이 런처의 기본 무늬(`Test` 로 시작하거나 `Test` · `Tests` 로 끝남)에 맞지 않아 클래스가 열리지 않는다. `standalone` 은 `PriceTestKt` 클래스의 정적 메서드가 되는데 그 이름도 무늬에 맞지 않는다(직접 골라 돌려도 정적 메서드라 경고와 함께 빠진다).
- **`inner` 는 중첩 클래스가 바깥 객체를 갖게 한다.** JUnit 은 `inner` 클래스만 `@Nested` 묶음으로 받는다.

### 9. 찾은 6 · 통과 5 · 실패 1 — 실패한 행 `50000, 0` 은 구현의 `>` 가 규칙의 「이상」과 다르다는 것을 가리킨다

**출력**

```text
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

**왜 그런가**

- **행 하나가 테스트 하나로 세진다.** 네 행과 두 값이라 6 이다. 한 행이 실패해도 나머지 행은 돈다.
- **메시지는 직접 준 글 `total=50000`, 기대 0, 실제 3000 이다.**
- ★ **구현이 규칙과 다르다.** 규칙은 5만 원 「이상」인데 구현은 `total > 50000` 이다. `>` 를 `>=` 로 고친다. 경계값을 행으로 둔 테스트가 그것을 잡았다.
- **`kotlin.test` 의 것은 `assertEquals` 와 `assertFailsWith`, JUnit 의 것은 `@Nested` · `@ParameterizedTest` · `@CsvSource` · `@ValueSource` 다.** 묶음과 매개변수 테스트는 kotlin-test 에 없어서 JUnit 의 것을 직접 쓴다.

### 10. 돈 테스트는 둘뿐이고, 음수 가격의 규칙을 검사하려던 테스트 셋은 모두 버그를 놓쳤다

**출력**

```text
경고: TestEngine with ID 'junit-jupiter' encountered a non-critical issue during test discovery:
(1) [WARNING] @Test method 'public final java.lang.IllegalArgumentException CouponTest.negative price is rejected()' must not return a value. It will not be executed.
| '-- CouponTest [OK]
|   +-- negative price is rejected with message() [OK]
|   '-- ten percent off() [OK]
[         2 tests found           ]
[         2 tests successful      ]
[         0 tests failed          ]
(exit 0)
```

**왜 그런가**

- ★ **찾은 2 · 통과 2 다.** `negative price is rejected` 는 식 본문이라 예외를 돌려주는 메서드가 되어 실행되지 않았고(경고 한 줄), `CouponSpec` 은 이름이 무늬에 맞지 않아 열리지도 않았다(아무 말 없음).
- **지키지 않는 규칙은 셋째다.** `apply` 는 음수 가격을 막지 않고 `-900` 같은 값을 돌려준다. 그 규칙을 검사하려던 테스트는 셋인데 하나도 알리지 못했다.
- **놓친 까닭은 셋이 다 다르다.** 하나는 돌지 않았고(식 본문), 하나는 찾지 못했고(클래스 이름), `negative price is rejected with message` 는 블록 안의 준비 줄 `Coupon(0)` 이 같은 타입의 예외를 던져 통과했다 — `apply(-1000)` 은 불리지도 않았다. 뒤의 단언도 메시지가 있기만 하면 통과한다.
- **고쳐 쓰면** — 식 본문을 블록 본문으로 바꾸고, 준비(`Coupon(10)`)를 블록 밖으로 빼고, 클래스 이름을 `CouponSpecTest` 처럼 무늬에 맞게 바꾼다. 그렇게 고쳐 돌리면 찾은 4 · 통과 1 · 실패 3 이고 세 실패의 메시지는 모두 `… but was completed successfully with the result: <-900>.` 다. 런처에는 `--fail-if-no-tests` 를 더하고, 찾은 수가 기대한 수와 같은지를 함께 본다.
- ★ **초록불은 「찾아서 돌린 테스트에서 예외가 올라오지 않았다」까지만 말한다.** 찾은 수 · 경고 · 통과한 테스트가 검사하려던 호출에 닿았는지를 따로 읽어야 한다.

## 실행 환경

이 파일의 출력은 모두 **kotlinc 2.4.20 · Temurin JDK 21.0.5 · JUnit 6.1.3** 의 콘솔 런처(`--disable-ansi-colors --details-theme=ascii`)에서 질문 글의 소스를 그대로 돌려 받은 것이다.
출력에서는 엔진 셋의 줄 · `MethodSource […]` 줄 · 경고의 시각 줄과 `Source:` 줄 · 실패 목록의 일부 · 컨테이너의 수와 요약의 일부 줄 · 걸린 시간 · 컴파일 오류의 소스 인용 줄을 뺐고, 4번의 일곱 줄은 이름 차례로 다시 늘어놓았다. 객체의 해시와 테스트가 찍히는 차례는 **관찰이지 보장이 아니다**.
10번의 「고친 뒤 찾은 4 · 통과 1 · 실패 3」도 고친 파일을 돌려 확인했다.
