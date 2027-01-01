# java/syntax/64 — SLF4J 와 Logback 기초: 파사드와 제공자·로거의 이름과 레벨·`{}` 메시지·설정 파일과 어펜더 — 정리 (힌트)

이 주제는 [25번](../25-exceptions/)의 정답이 「실무 형태」로 한 줄만 보인 `log.error("… id={}", id, e)` 를 정면으로 다룬다. 로그를 **왜, 무엇을** 남기는가는 `cs/` 의 글들이 정본이다. 구조화 로그 · 상관 ID 와 MDC · 비동기 어펜더는 [`cs/reliability/15`](../../../../cs/reliability/15-logging/)가, 어느 일을 어느 레벨로 적을지는 [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/)이 다룬다. 그 글들은 `Logger` · `logback.xml` · `AsyncAppender` 를 **이미 아는 것으로** 쓴다. 그런데 「내 `debug` 줄이 왜 안 찍히나」 · 「왜 같은 줄이 두 번 찍히나」 · 「왜 스택 트레이스가 없나」에 답하는 데 필요한 규칙 — 줄 하나가 어느 로거에서 나와 어느 레벨로 걸러지고 어느 어펜더로 가는가 — 을 인출하는 주제는 이 목록에 없었다. 여기는 그 규칙까지다. [63번](../63-jdbc-statements-and-transactions/)이 「인터페이스는 JDK 에, 구현은 클래스패스의 드라이버에」를 보였다면, 이 글은 같은 꼴을 로그에서 본다. 이 글을 읽고 나면 설정 파일과 로그 호출 한 줄을 나란히 놓고 그 줄이 찍힐지, 어디에 몇 번 찍힐지를 말할 수 있다.

## 한눈에 — 쉽게 말하면

**코드는 SLF4J 의 `Logger` 에 줄을 건네기만 한다. 그 줄을 찍을지는 로거의 이름과 레벨이 정하고, 어디에 어떤 모양으로 찍을지는 Logback 의 설정 파일이 정한다.**

- **코드가 부르는 것과 찍는 것이 다른 jar 다.** → 찍는 쪽 jar 가 없으면 예외 없이 아무것도 찍히지 않는다
- **로거는 이름으로 찾고, 이름의 점이 나무를 만든다.** → 같은 이름이면 같은 객체다
- **레벨을 주지 않은 로거는 가장 가까운 조상의 레벨을 쓴다.** → 패키지 하나의 레벨만 올리면 그 아래가 모두 따라온다
- **`{}` 의 인자는 찍기로 정한 뒤에 글자가 된다.** → 꺼진 레벨에서는 `toString()` 이 불리지 않는다
- **마지막 인자가 예외면 스택 트레이스가 된다.** → 예외를 글자로 이어 붙이면 한 줄만 남는다
- **어펜더는 쌓인다.** → 같은 어펜더를 로거와 그 조상에 함께 달면 줄이 두 번 찍힌다

```text
 내 코드 ── log.info("주문 {} 접수", id) ──▶ org.slf4j.Logger            (slf4j-api.jar — 인터페이스)
                                                 │ 실행할 때 클래스패스에서 찾은 제공자
                                                 ▼
                                        ch.qos.logback.classic.Logger    (logback-classic.jar — 구현)
                                                 │ ① 유효 레벨보다 낮으면 여기서 끝
                                                 ▼
                                   자기와 조상 로거에 달린 어펜더 모두     ② 어펜더는 쌓인다
                                                 │ ③ 인코더의 패턴으로 글자를 만든다
                                                 ▼
                                           콘솔 · 파일 · …
```

> **파사드(facade)** — 뒤에 무엇이 있든 앞에서는 한 가지 모양으로만 쓰게 해 주는 껍데기. SLF4J(Simple Logging Facade for Java)는 로그를 찍는 라이브러리가 아니라 그 앞에 세운 인터페이스다.

> **어펜더(appender)** — 로그 줄을 실제 목적지(콘솔 · 파일)에 쓰는 부품. Logback 의 용어다.

## 이 주제가 답하려는 질문

원고가 없는 API 주제라 「문제」 대신 이 세 질문을 둔다.

1. **`log.info(…)` 한 줄은 어느 jar 의 어느 클래스가 받아 어디에 찍나 — 그 jar 가 없으면 무슨 일이 나나.**
2. ★ **설정 파일과 로거의 이름을 보고 그 줄이 찍힐지, 몇 번 찍힐지를 어떻게 정하나.**
3. ★ **`{}` 로 넘긴 인자와 예외는 언제 글자가 되고, 어떻게 적으면 스택 트레이스가 사라지나.**

## 동작 방식

### (1) 파사드와 제공자 — 코드는 `slf4j-api` 만 부르고, 찍는 쪽은 클래스패스에서 찾는다

**언제 쓰나** — 로그가 한 줄도 안 나올 때. 시작할 때 `SLF4J(W):` 로 시작하는 줄을 읽을 때.

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

Logger log = LoggerFactory.getLogger(E1.class);
log.info("주문 {} 접수", 1042);
System.out.println("로거   = " + log.getClass().getName());
```

```text
$ java -cp slf4j-api-2.0.20.jar E1.java
SLF4J(W): No SLF4J providers were found.
SLF4J(W): Defaulting to no-operation (NOP) logger implementation
SLF4J(W): See https://www.slf4j.org/codes.html#noProviders for further details.
로거   = org.slf4j.helpers.NOPLogger

$ java -cp slf4j-api-2.0.20.jar:logback-classic-1.6.10.jar:logback-core-1.6.10.jar E1.java
02:43:14.483 [main] INFO E1 -- 주문 1042 접수
로거   = ch.qos.logback.classic.Logger
```

- **소스가 부르는 것은 `org.slf4j` 의 두 타입뿐이다.** `Logger` 는 인터페이스이고 `slf4j-api` jar 에 들어 있다. 두 실행에서 소스는 한 글자도 다르지 않다. 달라진 것은 클래스패스다.
- ★ **찍는 쪽은 「제공자」이고, 실행할 때 찾는다.** SLF4J 의 매뉴얼은 「SLF4J API version 2.0.0 relies on the ServiceLoader mechanism to find its logging backend」라고 적는다. `logback-classic` jar 에는 `META-INF/services/org.slf4j.spi.SLF4JServiceProvider` 파일이 있고 그 내용이 `ch.qos.logback.classic.spi.LogbackServiceProvider` 한 줄이다. [63번](../63-jdbc-statements-and-transactions/) (1)의 JDBC 드라이버가 등록되는 것과 같은 방식이다.
- ★ **제공자가 없으면 예외가 아니라 경고 세 줄이고, 로그는 모두 버려진다.** 경고 문서는 이것이 「a warning and not an error」라고 적는다. 로거의 클래스는 `NOPLogger`(no-operation — 아무 일도 하지 않는 구현)였고 `isInfoEnabled()` 는 `false` 였다. 프로그램은 끝까지 돌았다. 「로그가 안 나온다」의 첫 확인은 시작할 때의 이 세 줄이다.
- **라이브러리는 `slf4j-api` 에만 기댄다.** 매뉴얼의 「Basic rule」은 라이브러리가 제공자에 의존을 선언하면 「that binding is imposed on the end-user」라고 적는다. 제공자를 고르는 것은 마지막에 실행하는 애플리케이션이다. Gradle 로는 `slf4j-api` 를 `implementation` 에, `logback-classic` 을 `runtimeOnly` 에 둔다([62번](../62-gradle-build-and-dependency-resolution/) (6)의 통).
- ★ **제공자가 둘이면 경고와 함께 하나만 쓰인다.** `slf4j-simple` jar 를 더하자 `Class path contains multiple SLF4J providers.` 와 찾은 제공자 둘, 그리고 `Actual provider is of type […]` 이 찍혔다. 경고 문서는 어느 것이 뽑히는지를 「determined by the JVM and for all practical purposes should be considered random」이라고 적는다. 돌려 보니 클래스패스에서 앞에 적은 jar 의 것이 뽑혔다(이 실행의 관찰). 쓰지 않을 제공자를 의존성에서 뺀다.
- **API 와 제공자의 큰 버전을 맞춘다.** `ServiceLoader` 로 찾는 것은 SLF4J 2.0 부터다. 1.7 까지는 `org.slf4j.impl.StaticLoggerBinder` 라는 클래스를 찾았고, 2.0 은 그 방식을 「no longer honored」로 적는다. Logback 의 소식 쪽은 1.6.x 가 SLF4J 2.0.x 와 JDK 11 이상을 쓴다고 적는다.
- 위 경고의 머리가 매뉴얼의 예에서는 `SLF4J:` 이고 2.0.20 의 실행에서는 `SLF4J(W):` 였다. 이 실행에서 경고 줄에는 `(W)`, 고른 제공자를 알리는 줄에는 `(I)` 가 붙었다.

### (2) 로거 얻기 — 이름은 클래스의 이름이고, 같은 이름이면 같은 객체다

**언제 쓰나** — 클래스에 로거 필드를 둘 때. 로그 줄에 찍힌 이름으로 코드를 찾을 때.

```java
package shop.order;

public class E2 {
    static class Pay {}
    Logger a = LoggerFactory.getLogger(E2.class);
    Logger b = LoggerFactory.getLogger("shop.order.E2");
    Logger c = LoggerFactory.getLogger(Pay.class);
}
```

```text
a = shop.order.E2
a == b : true
c = shop.order.E2$Pay
root = ROOT
Shop.Order.E2 와 같은가 : false
```

- **로거는 이름이 붙은 객체다.** `getLogger(String)` 은 이름을 받고, `getLogger(Class)` 는 그 클래스의 이름(`getName()` — 패키지까지)을 이름으로 쓴다. 안에 든 클래스는 `$` 가 든 이름이 됐다.
- ★ **같은 이름으로 부르면 같은 객체가 온다.** Logback 의 매뉴얼 — 「Calling the `LoggerFactory.getLogger` method with the same name will always return a reference to the exact same logger object」. 그래서 로거를 매개변수로 넘기지 않고 클래스마다 필드로 둔다. 흔한 꼴은 `private static final Logger log = LoggerFactory.getLogger(Pay.class);` 다.
- ★ **이름의 점이 부모와 자식을 만든다.** 매뉴얼의 규칙 — 「A logger is said to be an ancestor of another logger if its name followed by a dot is a prefix of the descendant logger name」. `shop.order` 는 `shop.order.Pay` 의 부모다. **점까지 붙인 것**이 앞머리여야 하므로 `shop.order` 는 `shop.orders` 의 조상이 아니다.
- **`getLogger(getClass())` 로 만든 필드는 실행할 때의 클래스를 따른다.** `Cart` 에 이렇게 적은 필드는 하위 클래스 `GiftCart` 의 객체에서 `shop.GiftCart` 라는 이름의 로거였다.
- **맨 위에는 루트 로거가 있다.** 이름은 `Logger.ROOT_LOGGER_NAME`(`"ROOT"`)이다. 모든 로거의 조상이다.
- **이름은 대소문자를 가린다.** 매뉴얼이 「Their names are case-sensitive」라고 적는다. `Shop.Order.E2` 는 다른 로거였다.
- **클래스의 이름을 쓰는 것은 규칙이 아니라 관례다.** 매뉴얼은 아무 이름이나 붙일 수 있다고 적고, 클래스의 이름을 따르는 것이 「the best general strategy known so far」라고 적는다. 찍힌 이름이 곧 줄을 낸 클래스이고, 패키지가 곧 레벨을 묶어 줄 단위가 된다.
- ★ **그래서 남의 클래스를 적으면 남의 이름으로 찍힌다.** 로거 필드를 옆 클래스에서 복사해 `getLogger(Pay.class)` 를 그대로 둔 `Refund` 의 줄은 `shop.Pay` 의 이름으로 나가고, `shop.Pay` 의 레벨을 따른다.

### (3) 레벨 — 로거에 준 레벨이 없으면 가장 가까운 조상의 것을 쓴다

**언제 쓰나** — 「`debug` 줄이 왜 안 찍히나」를 따질 때. 패키지 하나만 자세히 보고 싶을 때.

```xml
<logger name="shop.order" level="DEBUG" />
<logger name="shop.order.audit" level="OFF" />
<root level="WARN">
  <appender-ref ref="STDOUT" />
</root>
```

```text
로거                     준 레벨   유효 레벨   찍힌 줄
shop                     null     WARN      WARN · ERROR
shop.order               DEBUG    DEBUG     DEBUG · INFO · WARN · ERROR
shop.order.Pay           null     DEBUG     DEBUG · INFO · WARN · ERROR
shop.orders              null     WARN      WARN · ERROR
shop.user.Join           null     WARN      WARN · ERROR
shop.order.audit.Trail   null     OFF       (없음)
```

- **레벨은 다섯이고 차례가 있다.** `TRACE < DEBUG < INFO < WARN < ERROR`. 줄의 레벨은 부른 메서드가 정한다 — `log.info(…)` 는 INFO 의 줄이다.
- ★ **줄이 찍히는 조건은 하나다.** 매뉴얼의 「Basic Selection Rule」 — 레벨 p 의 요청은 로거의 유효 레벨 q 에 대해 「enabled if p >= q」다. 유효 레벨이 WARN 인 로거의 `info` 는 버려진다.
- ★ **유효 레벨은 위로 올라가며 찾는다.** 매뉴얼 — 「The effective level for a given logger L, is equal to the first non-null level in its hierarchy, starting at L itself and proceeding upwards in the hierarchy towards the root logger」. `shop.order.Pay` 는 자기 레벨이 없어 부모 `shop.order` 의 DEBUG 를 썼다. 설정 한 줄로 패키지 전체가 바뀐다.
- **루트는 늘 레벨을 갖는다.** 그래서 찾기는 늘 끝난다. 설정으로 정하지 않았을 때 루트의 레벨은 매뉴얼의 말로 「By default, this level is DEBUG」다.
- ★ **`shop.orders` 는 `shop.order` 의 설정을 받지 않는다.** (2)의 규칙대로 조상이 아니기 때문이다. 글자가 앞에서부터 같다는 것으로는 모자란다.
- **설정 파일의 레벨 값에는 둘이 더 있다.** `<logger>` 의 `level` 은 다섯 레벨과 `ALL` · `OFF` 를 받는다. `OFF` 를 준 로거의 자손은 `error` 도 찍지 않았다. `INHERITED`(또는 `NULL`)는 「조상의 것을 쓰라」는 값이다.
- **켜져 있는지는 물어볼 수 있다.** `log.isDebugEnabled()` 는 유효 레벨로 답한다. `shop.order.Pay` 는 `true`, `shop.orders` 는 `false` 였다.
- **코드에서 레벨을 바꾸려면 Logback 의 타입이 필요하다.** `setLevel` 은 `org.slf4j.Logger` 에 없다. `(ch.qos.logback.classic.Logger)` 로 바꿔 불러야 하고, 그러면 그 코드는 제공자에 묶인다. 매뉴얼은 설정하는 코드 말고는 Logback 에 기대지 않는다고 적는다. 어느 일을 어느 레벨로 적을지는 [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/)이 정본이다.

### (4) `{}` 메시지 — 인자는 찍기로 정한 뒤에 글자가 된다

**언제 쓰나** — 값이 든 로그 줄을 쓸 때. 꺼져 있는 `debug` 줄의 비용을 따질 때.

```java
log.info("1) {} 이 {} 개", "pen", 3);
log.info("3) {} 과 {}", "하나");
log.info("4) {} 뿐", "하나", "둘");
log.info("5) 집합 \\{} 과 {}", "값");
log.debug("9) cart={}", cart);          // 이 로거의 유효 레벨은 INFO 다
log.debug("10) cart=" + cart);
log.debug("11) {}", expensive());
```

```text
INFO  1) pen 이 3 개
INFO  3) 하나 과 {}
INFO  4) 하나 뿐
INFO  5) 집합 {} 과 값
9) 뒤 toString 호출 수 = 0            10) 뒤 = 1            11) 뒤 expensive() 는 불렸다
```

- **`{}` 자리에 인자가 차례로 들어간다.** SLF4J 의 문서는 `{}` 를 「formatting anchor」라고 부른다. 인자가 하나 · 둘인 메서드와 `Object...` 를 받는 메서드가 따로 있어 셋 이상도 그대로 적는다.
- ★ **수가 맞지 않아도 예외는 없다.** 자리가 남으면 `{}` 가 글자 그대로 찍혔고(3), 인자가 남으면 버려졌다(4). 컴파일러도 실행도 알려 주지 않는다. 찍힌 줄에 `{}` 가 보이면 인자를 빠뜨린 것이다.
- **`{}` 를 글자로 찍으려면 `{` 앞에 역슬래시를 둔다.** 문서 — 「Only the '{' character should be escaped」. Java 문자열에서는 `"\\{}"` 다(5).
- ★ **인자는 찍기로 정한 뒤에야 글자가 된다.** Logback 의 매뉴얼 — 「Only after evaluating whether to log or not, and only if the decision is positive, will the logger implementation format the message」. 꺼진 `debug` 에 넘긴 `cart` 의 `toString()` 은 불리지 않았다(9). 이어 붙인 쪽은 메서드를 부르기 **전에** 문자열을 만들어야 하므로 꺼져 있어도 `toString()` 이 불렸다(10). 매뉴얼은 꺼진 줄에서 `{}` 쪽이 이어 붙임보다 「by a factor of at least 30」 빠르다고 적는다(매뉴얼의 수이고 재 보지 않았다).
- ★ **미뤄지는 것은 글자로 만드는 일뿐이다.** 인자 자리에 적은 메서드 호출은 Java 의 규칙대로 `debug` 를 부르기 전에 실행된다(11). 값을 만드는 것 자체가 비싸면 `if (log.isDebugEnabled())` 로 감싼다. SLF4J 2.0 의 흐름식 API(`log.atDebug().addArgument(() -> …)`)는 값을 만드는 람다를 받는다 — 꺼진 `debug` 에서 그 람다는 불리지 않았다.
- **`null` 과 배열도 넣을 수 있다.** `null` 은 `null` 로, `int[]` 는 `[1, 2, 3]` 으로 찍혔다.

### (5) 예외 넘기기 — 마지막 인자가 `Throwable` 이면 스택 트레이스가 된다

**언제 쓰나** — `catch` 안에서 로그를 남길 때. 로그에 예외의 이름만 있고 어디서 났는지가 없을 때.

```java
try {
    Integer.parseInt("12a");
} catch (NumberFormatException e) {
    log.error("13) 수가 아님: {}", "12a", e);
    log.error("14) 수가 아님: {} / {}", "12a", e);
    log.error("15) 수가 아님: " + e);
    log.error("16) 예외 {} 가 앞: {}", e, "12a");
}
```

```text
ERROR 13) 수가 아님: 12a
java.lang.NumberFormatException: For input string: "12a"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:662)
ERROR 14) 수가 아님: 12a / {}
java.lang.NumberFormatException: For input string: "12a"
	at …
ERROR 15) 수가 아님: java.lang.NumberFormatException: For input string: "12a"
ERROR 16) 예외 java.lang.NumberFormatException: For input string: "12a" 가 앞: 12a
```

- ★ **마지막 인자가 예외면 자리표에 넣지 않고 예외로 다룬다.** SLF4J 의 문서 — 「If the last parameter to a logger printing method is an exception, then it will be interpreted as an exception instead of an additional unused object parameter」. `{}` 하나에 인자 둘(값과 예외)을 주는 13 의 꼴이 관용구다. 메시지 줄 아래에 스택 트레이스가 찍혔다.
- ★ **예외를 글자로 만들면 한 줄만 남는다.** 15 는 `e.toString()` 을 이어 붙였고 16 은 예외가 마지막 자리가 아니다. 문서는 뒤의 경우를 「it will be treated as a plain object and its stack trace will NOT be printed」라고 적는다. `e.getMessage()` 를 넘긴 것도 같다 — 어느 줄에서 났는지와 원인(`Caused by`)이 로그에 남지 않는다.
- **마지막의 예외는 자리가 남아 있어도 예외로 빠진다.** 14 에서 둘째 `{}` 는 글자 그대로 남고 스택 트레이스가 찍혔다. 예외를 글자로도 찍고 싶다고 자리를 하나 더 두면 `{}` 가 보인다.
- **예외만 넘기는 메서드도 있다.** `log.error("수가 아님", e)` — `error(String, Throwable)` 이다.
- **스택 트레이스를 몇 줄 찍을지는 패턴이 정한다.** 위 출력은 패턴에 `%ex{2}` 를 적어 예외의 줄 아래의 프레임을 둘로 줄인 것이다((8)).
- 로그만 남기고 예외를 삼키는 것 · 층마다 잡아서 찍고 다시 던지는 것이 왜 나쁜가는 [25번](../25-exceptions/)과 [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/) 장애 2 가 다룬다.

### (6) 설정 파일 찾기 — `logback-test.xml` · `logback.xml` · 없으면 콘솔에 DEBUG

**언제 쓰나** — 설정 파일을 어디에 둘지 정할 때. 고친 설정이 듣지 않을 때.

```xml
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>[main] %-5level %logger{0} - %msg%n</pattern>
    </encoder>
  </appender>
  <root level="INFO">
    <appender-ref ref="STDOUT" />
  </root>
</configuration>
```

```text
설정 파일 없음                         02:43:48.449 [main] DEBUG shop.order.Pay -- debug 줄
                                       02:43:48.452 [main] INFO shop.order.Pay -- info 줄
클래스패스에 logback.xml               [main] INFO  Pay - info 줄
logback.xml 과 logback-test.xml 둘 다  [test] INFO  Pay - info 줄
-Dlogback.configurationFile=other.xml  [other] INFO  Pay - info 줄
```

- **파일의 뼈대는 셋이다.** 매뉴얼은 `<configuration>` 안에 `<appender>` 가 0개 이상, `<logger>` 가 0개 이상, `<root>` 가 하나까지 온다고 적는다. `<appender>` 는 `name` 과 `class` 가 꼭 있어야 하고, `<logger>` 는 `name` 이 꼭 있고 `level` 과 `additivity` 를 고를 수 있다. `<root>` 는 `level` 만 받는다.
- ★ **찾는 차례가 정해져 있다.** 매뉴얼의 차례 — 시스템 속성 `logback.configurationFile` 이 가리키는 파일, 클래스패스의 `logback-test.xml`, 클래스패스의 `logback.xml`, 아무것도 없으면 `BasicConfigurator`. 셋을 함께 두자 위의 것이 쓰였다. 이 차례보다 앞에 하나가 더 있다 — `Configurator` 인터페이스를 직접 구현해 `META-INF/services` 에 등록해 두면 매뉴얼의 말로 그것이 Logback 자신의 것보다 먼저다. 등록해 돌리자 시스템 속성이 가리킨 파일도 쓰이지 않았다. 이 글의 나머지는 그런 것이 없는 경우다.
- ★ **`logback-test.xml` 이 `logback.xml` 을 덮는다.** 테스트의 클래스패스에만 오르는 자리(`src/test/resources`)에 두면 테스트에서만 다른 설정이 된다. 매뉴얼이 이 쓰임을 적는다. 거꾸로, 이 파일이 실행 jar 에 섞여 들어가면 운영의 `logback.xml` 이 조용히 무시된다.
- ★ **파일이 없으면 콘솔에 DEBUG 부터 다 찍힌다.** 매뉴얼은 `BasicConfigurator` 가 루트에 `ConsoleAppender` 를 달고 패턴을 `%d{HH:mm:ss.SSS} [%thread] %-5level %logger{36} -%kvp- %msg%n` 으로 둔다고 적는다. 루트의 레벨은 DEBUG 다((3)). 설정 파일을 빠뜨리면 조용해지는 것이 아니라 시끄러워진다. 라이브러리들의 `debug` 줄이 쏟아지면 설정 파일이 읽혔는지부터 본다.
- ★ **틀린 설정은 「설정 없음」으로 돌아가지 않는다.** `<appender-ref ref="CONSOLE" />` 로 없는 이름을 가리키자 로그가 한 줄도 찍히지 않았다. 루트에 어펜더가 하나도 없게 됐기 때문이다. 닫는 태그를 빠뜨린 파일도 같았다 — `BasicConfigurator` 가 대신 돌지 않았다. 둘째 파일에서는 `JoranException` 의 스택 트레이스가 콘솔에 찍혔지만 프로그램으로 던져지지는 않았다. 두 실행 모두 프로그램은 끝까지 돌았고 `isErrorEnabled()` 는 `true` 였다.
- ★ **그때 남는 단서가 상태 메시지다.** 매뉴얼 — 「If warnings or errors occur during the parsing of the configuration file, logback will automatically print its internal status data on the console」. 위 실행에서는 `|-WARN in … - Appender named [CONSOLE] could not be found. Skipping attachment to Logger[ROOT].` 줄이 시작할 때 찍혔다. 경고가 없을 때도 보려면 `<configuration debug="true">` 로 켠다. 어느 파일을 읽었는지(`Found resource [logback.xml] at […]`)가 거기에 나온다.
- **시스템 속성이 가리킨 파일이 없자 다음 차례로 넘어갔다.** 매뉴얼의 차례도 그 파일을 찾지 못하면 클래스패스로 넘어간다고 적는다. `-Dlogback.configurationFile=nope.xml` 은 경고 없이 클래스패스의 `logback.xml` 로 돌았다(경고가 없는 것은 이 판의 관찰). 경로를 잘못 적어도 로그는 나오므로 눈에 띄지 않는다.
- **태그 이름의 대소문자** — `<logger>` · `<root>` 같은 정해진 태그는 가리지 않고, 부품의 속성을 적는 태그(`<pattern>` · `<file>`)는 첫 글자 말고는 가린다고 매뉴얼이 적는다. 매뉴얼의 권고는 낙타 표기(camelCase)를 따르는 것이다.

### (7) 어펜더는 쌓인다 — 줄은 자기와 조상의 어펜더 모두로 간다

**언제 쓰나** — 같은 줄이 두 번 찍힐 때. 어떤 패키지의 로그만 다른 파일로 보내고 싶을 때.

```xml
<logger name="shop.order" level="DEBUG">
  <appender-ref ref="STDOUT" />
</logger>
<root level="INFO">
  <appender-ref ref="STDOUT" />
</root>
```

```text
[1] 위의 설정                          [2] <logger … additivity="false">
DEBUG shop.order.Pay - 결제 시작        DEBUG shop.order.Pay - 결제 시작
DEBUG shop.order.Pay - 결제 시작        INFO  shop.order.Pay - 결제 끝
INFO  shop.order.Pay - 결제 끝          INFO  shop.user.Join - 가입 끝
INFO  shop.order.Pay - 결제 끝
INFO  shop.user.Join - 가입 끝

[3] shop.order 에 파일 어펜더만 달고 additivity="false"
콘솔:      콘솔 | INFO  shop.user.Join - 가입 끝
audit.log: DEBUG shop.order.Pay - 결제 시작
           INFO  shop.order.Pay - 결제 끝
```

- **어펜더는 로거에 단다.** `<appender-ref ref="이름" />` 이 `<appender name="이름">` 을 그 로거에 붙인다. 콘솔 · 파일 어펜더는 저마다 자기 인코더를 갖고, 인코더가 줄의 모양을 만든다((8)).
- ★ **줄은 자기와 조상의 어펜더 모두로 간다.** 매뉴얼의 규칙 — 「The output of a log statement of logger L will go to all the appenders in L and its ancestors」. 루트에만 달아도 모든 로거의 줄이 나오는 까닭이다.
- ★ **그래서 같은 어펜더를 두 군데 달면 두 번 찍힌다.** [1]에서 `shop.order.Pay` 의 줄은 `shop.order` 의 `STDOUT` 으로 한 번, 루트의 `STDOUT` 으로 한 번 갔다. 매뉴얼이 이 꼴을 「Duplicate appender」라는 예로 싣는다. 레벨만 바꾸려던 `<logger>` 에 `<appender-ref>` 까지 적으면 이렇게 된다 — 레벨만 바꿀 때는 어펜더를 적지 않는다.
- ★ **위의 어펜더를 막는 것은 레벨이 아니라 `additivity` 다.** `shop.order.Pay` 의 `debug` 줄은 레벨이 INFO 인 루트의 어펜더로도 갔다. 레벨은 줄을 낸 로거의 유효 레벨로 **한 번** 본다((3)). 조상의 레벨은 어펜더로 올라가는 길에서 다시 보지 않는다.
- **`additivity="false"` 는 거기서 위로 올라가지 않게 한다.** 매뉴얼 — 그 로거의 자손이 낸 줄은 그 로거까지의 어펜더로만 가고 그 위로는 가지 않는다. 기본은 `true` 다. [2]는 한 번씩만 찍혔다.
- **한 묶음만 다른 곳으로 보낼 때 쓴다.** [3]은 `shop.order` 아래의 줄을 파일로만 보냈다. 콘솔에는 나머지 로거의 줄만 나왔다.
- **`FileAppender` 는 이어 쓴다.** 매뉴얼 — 「The append option is set to true by default」. 같은 프로그램을 두 번 돌리자 `audit.log` 가 네 줄이 됐다. 파일이 끝없이 자라므로 운영에서는 크기나 날짜로 파일을 넘기는 `RollingFileAppender` 를 쓴다(「더 들어가면」).
- **`ConsoleAppender` 는 표준 출력에 쓴다.** 매뉴얼 — 「The default target is System.out」. `<target>System.err</target>` 로 바꾼다.

### (8) 패턴 — `%-5level` · `%logger{36}` · `%msg%n` 과 저절로 붙는 스택 트레이스

**언제 쓰나** — 로그 줄의 칸을 읽을 때. 패턴을 고칠 때.

```xml
<pattern>B| %level|%5level|%-5level| %logger{0} / %logger{15} : %msg [%X{requestId}] [%X{user:-없음}]%n</pattern>
```

```text
B| INFO| INFO|INFO | CardGateway / s.o.p.CardGateway : 승인 요청 [req-7f3a] [없음]
B| ERROR|ERROR|ERROR| CardGateway / s.o.p.CardGateway : 승인 실패 [] [없음]
java.lang.IllegalStateException: 한도 초과
	at E7.main(E7.java:14)
	…
```

| 변환 낱말 | 찍는 것 |
|---|---|
| `%d{HH:mm:ss.SSS}` | 시각. 중괄호 안이 날짜 형식이다 |
| `%thread` | 줄을 낸 스레드의 이름 |
| `%level` · `%-5level` | 레벨. `-5` 는 왼쪽으로 붙여 다섯 칸 |
| `%logger` · `%logger{36}` · `%logger{0}` | 로거의 이름. 수는 줄여서 맞출 길이, 0 은 마지막 조각만 |
| `%msg` | `{}` 를 채운 메시지 |
| `%n` | 줄바꿈 |
| `%ex` · `%ex{short}` · `%ex{3}` · `%nopex` | 스택 트레이스 전부 · 예외의 줄과 프레임 하나 · 예외의 줄과 프레임 셋 · 찍지 않음 |
| `%X{키}` · `%X{키:-기본값}` | MDC 에 넣어 둔 값 |
| `%kvp` | 흐름식 API 의 `addKeyValue` 로 붙인 키와 값 |

- **패턴은 글자와 `%` 로 시작하는 변환 낱말을 섞은 것이다.** 매뉴얼의 예 `%-5level [%thread]: %message%n` 에서 대괄호와 쌍점은 글자 그대로 찍힌다. 소괄호는 묶음의 뜻이 있어, 매뉴얼은 글자로 찍으려면 따로 막아야(escape) 한다고 적는다.
- **`%-5level` 의 `-5`** — 매뉴얼의 말로 「left justified to a width of five characters」다. `INFO` 와 `WARN` 뒤에 빈칸이 하나 붙어 다음 칸의 자리가 맞는다. `%5level` 은 오른쪽으로 붙인다.
- ★ **`%logger{길이}` 는 앞 조각부터 한 글자로 줄인다.** 마지막 조각은 줄이지 않는다 — 매뉴얼: 「the rightmost segment in a logger name is never abbreviated」. `shop.order.payment.CardGateway` 는 `{15}` 에서 `s.o.p.CardGateway` 가 됐다. 줄인 이름에서 패키지를 찾을 때는 첫 글자들로 찾는다.
- ★ **`%n` 을 빠뜨리면 줄이 붙는다.** 패턴이 `%msg` 로 끝나는 어펜더의 줄은 다음 줄과 한 줄로 이어졌다.
- ★ **스택 트레이스는 패턴에 적지 않아도 붙는다.** 매뉴얼 — 패턴에 예외를 찍는 낱말이 없으면 `PatternLayout` 이 「will automatically add it as the last conversion word」. 위의 패턴에는 `%ex` 가 없는데 찍혔다. 찍지 않으려면 `%nopex` 를 적어야 한다. `%ex{short}` 는 예외의 줄과 첫 프레임, 두 줄을 찍었다.
- **`%X{requestId}` 는 MDC 의 값이다.** `MDC.put("requestId", …)` 로 넣은 동안의 줄에 찍히고, `MDC.clear()` 뒤에는 빈칸이 됐다. MDC 가 스레드에 붙어 있어 스레드풀을 건너가지 않는 문제는 [`cs/reliability/15`](../../../../cs/reliability/15-logging/) 3절이 정본이다.
- **`%kvp`** — `log.atWarn().setMessage("승인 지연").addKeyValue("orderId", 1042).log()` 의 줄이 기본 패턴에서 `-orderId="1042"- 승인 지연` 으로 찍혔다. 키와 값을 JSON 의 필드로 내는 것은 [`cs/reliability/15`](../../../../cs/reliability/15-logging/) 2절이 다룬다.
- **`<encoder>` 에 `class` 를 적지 않으면 `PatternLayoutEncoder` 다.** 상태 메시지에 `Assuming default type [ch.qos.logback.classic.encoder.PatternLayoutEncoder] for [encoder] property` 가 찍혔다.

## 문법 — 형태와 규칙

이 글에 나온 타입 · 메서드 · 설정 요소를 한 표로 모은다. 위의 넷은 `slf4j-api`, 아래는 Logback 의 것이다.

| 이름 | 하는 일 | 자리 |
|---|---|---|
| `LoggerFactory.getLogger(클래스)` · `(이름)` | 그 이름의 로거를 준다. 같은 이름이면 같은 객체 | (2) |
| `log.trace` · `debug` · `info` · `warn` · `error` | 그 레벨의 줄을 낸다. `(메시지)` · `(메시지, 인자…)` · `(메시지, 예외)` | (3) · (4) · (5) |
| `log.isDebugEnabled()` 들 | 그 레벨이 켜져 있는지 유효 레벨로 답한다 | (3) · (4) |
| `log.atInfo().setMessage(…).addArgument(…).addKeyValue(…).log()` | 흐름식 API(SLF4J 2.0). 인자를 람다로 줄 수 있다 | (4) · (8) |
| `<configuration>` · `debug="true"` | 설정 파일의 뿌리 · 상태 메시지를 늘 찍는다 | (6) |
| `<appender name="…" class="…">` · `<encoder><pattern>` | 목적지 하나와 줄의 모양 | (6) · (8) |
| `<logger name="…" level="…" additivity="…">` | 이름이 붙은 로거의 레벨과 위로 올라갈지 | (3) · (7) |
| `<root level="…">` · `<appender-ref ref="…" />` | 루트 로거의 레벨 · 어펜더를 로거에 단다 | (6) · (7) |
| `ConsoleAppender` · `FileAppender`(`<file>` · `<append>`) | 표준 출력 · 파일 | (7) |

- **찾는 차례** — `-Dlogback.configurationFile` → 클래스패스의 `logback-test.xml` → `logback.xml` → `BasicConfigurator`(콘솔 · DEBUG). 직접 등록한 `Configurator` 가 있으면 그것이 맨 앞이다.
- **레벨의 차례** — `TRACE < DEBUG < INFO < WARN < ERROR`. 설정 파일에서는 `ALL` · `OFF` 도 적고, `INHERITED` 는 `<logger>` 에만 적는다(`<root>` 에는 안 된다). 값은 대소문자를 가리지 않는다.
- **import 는 `org.slf4j` 에서만** — 애플리케이션의 코드에 `ch.qos.logback` 이 나오면 제공자를 바꿀 수 없게 된다.

## 어디서 틀리나

### 1. ★ 로그가 안 나오는데 코드만 들여다본다

제공자가 없으면 예외 없이 모두 버려지고, 설정이 틀리면 어펜더가 없는 채로 돈다. 둘 다 시작할 때의 줄(`SLF4J(W):` · `|-WARN in …`)에만 단서가 있다((1) · (6)).

### 2. ★ 레벨을 올리려던 `<logger>` 에 `<appender-ref>` 를 함께 적는다

같은 어펜더가 조상에도 달려 있어 줄이 두 번 찍힌다. 어펜더를 지우거나 `additivity="false"` 를 준다((7)).

### 3. ★ 예외를 `+ e` 나 `e.getMessage()` 로 넘긴다

메시지 한 줄만 남고 스택 트레이스와 원인이 사라진다. 예외는 마지막 인자로 넘긴다((5)).

### 4. 꺼져 있을 `debug` 줄에 값을 이어 붙이거나 비싼 호출을 적는다

이어 붙임은 꺼져 있어도 글자를 만들고, 인자 자리의 메서드 호출은 꺼져 있어도 실행된다((4)).

### 5. ★ 로거 필드를 복사하고 클래스의 이름을 고치지 않는다

줄이 남의 이름으로 찍히고 남의 레벨을 따른다. 자기 패키지의 레벨을 올려도 듣지 않는다((2)).

### 6. `{}` 의 수와 인자의 수를 맞추지 않는다

예외도 컴파일 오류도 없이 `{}` 가 그대로 찍히거나 값이 빠진다((4)).

## 구현 세부사항 대 언어 보장

이 주제의 규칙은 Java 언어가 아니라 **두 라이브러리의 문서**의 것이다. 어디에 적힌 규칙인지를 갈라 둔다.

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| **Java 언어와 JDK** | 인자 자리의 식은 메서드를 부르기 전에 계산된다 · 문자열의 `+` 는 그 자리에서 `toString()` 을 부른다 · `META-INF/services` 의 등록 파일로 구현을 찾는 `ServiceLoader` | [JLS 21 §15.12.4](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.12.4) · §15.18.1 · (4)의 실험 · [`cs/software-design/36`](../../../../cs/software-design/36-extension-points-and-plugins/) 2절 |
| ★ **SLF4J 가 약속한 것** | 제공자는 실행할 때 찾는다 · 없으면 경고와 NOP · `{}` 는 차례로 채운다 · `\{` 로 막는다 · 마지막 인자가 예외면 예외로 다룬다 · 그 밖의 자리의 예외는 글자로만 찍는다 | SLF4J 의 매뉴얼 · FAQ · 경고 문서 |
| ★ **Logback 이 약속한 것** | 같은 이름이면 같은 로거 · 이름의 점으로 조상이 정해진다 · 유효 레벨은 가장 가까운 조상의 것 · 루트의 기본은 DEBUG · `p >= q` 면 찍는다 · 어펜더는 쌓이고 `additivity="false"` 가 끊는다 · 설정 파일을 찾는 차례 · 파일이 없으면 콘솔 · 패턴에 없어도 스택 트레이스를 붙인다 · `FileAppender` 는 이어 쓴다 | Logback 의 매뉴얼 |
| **문서가 「정해지지 않았다」고 적은 것** | 제공자가 둘일 때 어느 것이 뽑히는가 | SLF4J 의 경고 문서 |
| **이 판의 관찰** | 제공자 둘 가운데 클래스패스의 앞의 것이 뽑힌 것 · 경고의 머리가 `SLF4J(W):` 인 것 · 틀린 설정 파일이 `BasicConfigurator` 로 돌아가지 않은 것 · 시스템 속성이 가리킨 파일이 없는데도 경고가 없던 것 · 자리가 남아도 마지막의 예외가 빠진 것 · `%ex{short}` 가 두 줄인 것 · 상태 메시지의 글자 | SLF4J 2.0.20 · Logback 1.6.10 |

다른 제공자(`slf4j-simple` · Log4j 2 의 것)를 쓰면 위 표의 Logback 줄은 그 제공자의 규칙으로 바뀐다. 코드가 기대도 되는 것은 SLF4J 줄까지다.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 클래스에서 로그를 남긴다 | `private static final Logger log = LoggerFactory.getLogger(이 클래스.class)` | `System.out.println` · 복사해 온 남의 클래스 이름 |
| 줄에 값을 넣는다 | `{}` 와 인자 | 문자열 이어 붙이기 |
| `catch` 에서 남긴다 | 예외를 마지막 인자로 | `+ e` · `e.getMessage()` |
| 값을 만드는 것이 비싸다 | `isDebugEnabled()` 로 감싸기 · 람다를 받는 흐름식 API | 인자 자리에 그대로 |
| 라이브러리를 만든다 | `slf4j-api` 에만 의존 | 제공자와 설정 파일을 함께 넣기 |
| 패키지 하나만 자세히 | `<logger name="패키지" level="DEBUG" />` (어펜더 없이) | 루트를 DEBUG 로 · 어펜더를 또 달기 |
| 한 묶음만 다른 파일로 | 그 로거에 어펜더 + `additivity="false"` | 어펜더만 달기(콘솔에도 나온다) |
| 테스트에서만 다른 설정 | `src/test/resources/logback-test.xml` | `logback.xml` 을 고쳤다 되돌리기 |
| 설정이 듣지 않는다 | 시작할 때의 상태 메시지 · `debug="true"` | 코드에 `println` 을 넣어 보기 |
| 실행 중에 레벨을 바꾼다 | 설정을 다루는 한 곳에서만 Logback 의 타입으로 | 서비스 코드마다 `ch.qos.logback` 을 import |

## 핵심 문장

1. **코드는 `org.slf4j.Logger` 만 부르고, 찍는 구현은 실행할 때 클래스패스에서 찾은 제공자의 것이다.**
2. ★ **제공자가 없으면 예외가 아니라 경고 세 줄이고, 그 뒤의 로그는 모두 버려진다.**
3. **로거는 이름으로 찾는다. 같은 이름이면 같은 객체이고, 이름 뒤에 점을 붙인 것이 앞머리인 로거가 자손이다.**
4. ★ **레벨을 주지 않은 로거는 가장 가까운 조상의 레벨을 쓰고, 줄의 레벨이 그보다 낮으면 버린다.**
5. ★ **`{}` 의 인자는 찍기로 정한 뒤에 글자가 된다. 인자 자리의 메서드 호출은 그 전에 실행된다.**
6. ★ **마지막 인자가 예외면 스택 트레이스가 찍힌다. 글자로 이어 붙인 예외는 한 줄뿐이다.**
7. **설정 파일은 `logback-test.xml` 을 `logback.xml` 보다 먼저 찾고, 하나도 없으면 콘솔에 DEBUG 부터 찍는다.**
8. ★ **줄은 자기와 조상의 어펜더 모두로 간다. 같은 어펜더를 두 군데 달면 두 번 찍히고, 끊는 것은 `additivity="false"` 다.**
9. **틀린 설정은 조용히 어펜더 없는 로거를 남긴다. 단서는 시작할 때 찍히는 상태 메시지다.**

## 관련 자료

- [25번 — 예외](../25-exceptions/) — 잡은 예외를 로그로만 남기고 삼키는 것이 왜 문제인가.
- [62번 — Gradle 빌드와 의존성 해소](../62-gradle-build-and-dependency-resolution/) — `implementation` 과 `runtimeOnly`, 끌려 들어온 제공자를 의존성 나무에서 찾는 법.
- [63번 — JDBC 문장과 트랜잭션](../63-jdbc-statements-and-transactions/) — 인터페이스와 클래스패스의 구현이 나뉜 또 하나의 API.
- [`cs/reliability/15` — 로깅](../../../../cs/reliability/15-logging/) — 구조화 로그, MDC 와 스레드 경계, 비동기 어펜더의 유실과 멈춤.
- [`cs/software-design/17` — 에러 메시지와 로그 레벨 정책](../../../../cs/software-design/17-error-messages-and-log-level-policy/) — 어느 일을 어느 레벨로 적는가, 한 번만 남기기.
- [`cs/software-design/36` — 확장 지점과 플러그인](../../../../cs/software-design/36-extension-points-and-plugins/) — `ServiceLoader` 가 등록 파일로 구현을 찾는 방식.
- [`cs/security/26` — 보안 로깅과 감사](../../../../cs/security/26-security-logging-and-audit/) — 로그에 남기면 안 되는 것, 로그 주입.

## 용어 풀이

> **제공자(provider)** — SLF4J 의 인터페이스를 한 로깅 라이브러리에 이어 주는 jar. 1.7 까지는 바인딩(binding)이라고 불렀다.

> **유효 레벨(effective level)** — 로거가 실제로 쓰는 레벨. 자기에게 준 레벨이 없으면 가장 가까운 조상의 것이다.

> **인코더(encoder)** — 어펜더 안에서 로그 줄을 바이트로 바꾸는 부품. 패턴을 받는 것이 `PatternLayoutEncoder` 다.

> **MDC(Mapped Diagnostic Context)** — 지금의 스레드에 붙여 두는 키와 값의 묶음. 그 스레드가 내는 줄마다 함께 실린다.

## 더 들어가면

- **`RollingFileAppender`** — 크기나 날짜로 로그 파일을 넘기고 오래된 것을 지운다. 돌리지 않았다.
- **`AsyncAppender` 와 JSON 인코더** — 비동기로 쓰는 어펜더의 큐 · 유실과 구조화 로그다. [`cs/reliability/15`](../../../../cs/reliability/15-logging/) 2절 · 6절이 실험으로 다룬다.
- **필터 · 마커 · 설정의 변수와 조건** — 줄을 어펜더마다 거르는 `<filter>`, 줄에 붙이는 `Marker`, `${변수}` 와 `<condition>` 이다. 다루지 않았다.
- **설정 파일을 다시 읽기(`scan="true"`)** — 매뉴얼은 기본 주기가 1분이라고 적는다. 돌리지 않았다.
- **다른 로깅 API 를 SLF4J 로 모으기** — 라이브러리가 Commons Logging 이나 옛 Log4j 를 직접 부를 때 그 API 를 SLF4J 로 돌려 주는 `jcl-over-slf4j` · `log4j-over-slf4j` 같은 jar 다([SLF4J 의 legacy 쪽](https://www.slf4j.org/legacy.html)). 돌리지 않았다.
- **Spring Boot 에서의 설정** — Spring Boot 의 스타터를 쓰면 Logback 이 기본이고, 설정 파일은 `logback.xml` 보다 `logback-spring.xml` 을 권한다([Spring Boot 의 로깅 문서](https://docs.spring.io/spring-boot/reference/features/logging.html)). 돌리지 않았다.

## 실행 환경

**기준 소스** — SLF4J 의 [매뉴얼](https://www.slf4j.org/manual.html) · [FAQ](https://www.slf4j.org/faq.html)(2.0 에서 바뀐 것 · `{}` 와 예외 · 빠르게 찍는 법) · [경고 문서](https://www.slf4j.org/codes.html) · [`Logger` 의 API 문서](https://www.slf4j.org/api/org/slf4j/Logger.html), Logback 매뉴얼의 [Architecture](https://logback.qos.ch/manual/architecture.html)(이름의 나무 · 유효 레벨 · 어펜더의 쌓임 · `{}`) · [Configuration](https://logback.qos.ch/manual/configuration.html)(찾는 차례 · `BasicConfigurator` · 상태 메시지) · [XML syntax](https://logback.qos.ch/manual/configuration-xml.html)(`<logger>` · `<root>` · `<appender>` · 겹쳐 찍히는 예) · [Layouts](https://logback.qos.ch/manual/layouts.html)(변환 낱말) · [Console and File](https://logback.qos.ch/manual/appenders-console-file.html), Logback 의 [소식 쪽](https://logback.qos.ch/news.html)(1.6.x 의 SLF4J · JDK 버전)을 받아 읽었다.
**실행 검증** — 이 글의 출력은 Temurin **JDK 21.0.5** · **SLF4J 2.0.20** · **Logback 1.6.10**(Maven Central 의 `slf4j-api` · `logback-classic` · `logback-core` jar 셋, (1)의 셋째 실행에만 `slf4j-simple` 2.0.20) · 리눅스 x86-64 에서 `java -cp "jar들:설정 폴더" 파일.java` 로 실제로 돌려 받은 것이다. (1)은 찍힌 줄의 일부만 실었고, (3)의 표와 (6)의 왼쪽 칸은 출력을 옮겨 적은 것이고, (4)는 찍힌 줄 가운데 일부와 호출 수를 한 줄로 모았고, (5)는 둘째 스택 트레이스를 줄였고, (6)은 실행마다의 줄 일부만, (7)은 세 실행을 옆으로 나란히 놓았고, (8)은 `승인 지연` 의 줄을 빼고 스택 트레이스의 앞부분만 실었다. 시각은 실행한 때의 것이다.
**버전** — 2026-12-31 에 Maven Central 의 `maven-metadata.xml` 로 확인한 최신은 Logback 1.6.10(2026-12-17), SLF4J 는 안정판 2.0.20(2026-09-22)과 그 위의 2.1.0-alpha1 이다. 안정판을 썼다. Logback 1.6.10 의 POM 은 SLF4J 2.0.19 를 적고 있고, 2.0.20 과 함께 돌렸다.
**경계** — 무엇을 어느 레벨로 남길지 · 구조화 로그 · MDC 의 전파 · 비동기 어펜더 · 로그에 남기면 안 되는 것은 위 「관련 자료」의 글들이 정본이다. 여기는 **줄 하나가 어느 로거에서 나와 어떻게 걸러지고 어느 어펜더로 가는가**만 다룬다. 실험의 제공자가 Logback 하나라서 Log4j 2 · `slf4j-simple` 에서 달라지는 것은 돌려 보지 않았다.
선행 — [25번](../25-exceptions/).
