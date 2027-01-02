# java/syntax/64 — SLF4J 와 Logback 기초: 파사드와 제공자·로거의 이름과 레벨·`{}` 메시지·설정 파일과 어펜더 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스와 설정은 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. ★ 같은 소스를 jar 를 하나씩 더한 세 클래스패스로 돌리면 각각 무엇이 찍히는가 (예측)

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        Logger log = LoggerFactory.getLogger(Main.class);
        log.info("주문 {} 접수", 1042);
        System.out.println("로거 = " + log.getClass().getName() + ", info 켜짐 = " + log.isInfoEnabled());
    }
}
```

```text
(ㄱ) java -cp slf4j-api-2.0.20.jar Main.java
(ㄴ) java -cp slf4j-api-2.0.20.jar:logback-classic-1.6.10.jar:logback-core-1.6.10.jar Main.java
(ㄷ) java -cp slf4j-api-2.0.20.jar:logback-classic-1.6.10.jar:logback-core-1.6.10.jar:slf4j-simple-2.0.20.jar Main.java
```

조건 — `slf4j-api` 는 `org.slf4j.Logger` 와 `LoggerFactory` 가 든 jar 다. `logback-classic`(과 그것이 쓰는 `logback-core`)과 `slf4j-simple` 은 저마다 로그를 실제로 찍는 라이브러리다. 어느 클래스패스에도 설정 파일은 없다.

- (ㄱ)은 예외로 끝나는가, 끝까지 도는가? `주문 1042 접수` 는 어디에 찍히고, `로거 = ` 뒤에는 어떤 종류의 클래스가 오며 `info 켜짐 = ` 뒤에는 무엇이 오는가?
- (ㄴ)에서 `로거 = ` 뒤의 클래스는 어느 jar 의 것인가? 소스에는 그 클래스의 이름이 없는데 `LoggerFactory` 는 그것을 어떻게 찾았는가?
- (ㄷ)에서는 시작할 때 무엇이 찍히는가? 로그는 몇 번 찍히는가? 둘 가운데 어느 라이브러리가 찍을지를 문서는 무엇이라 적는가?
- 이 소스를 라이브러리로 내놓는다면 의존성에 적어야 할 jar 는 넷 가운데 무엇인가? 그 까닭은 무엇인가?

2. 로거 필드를 가진 클래스 넷에서 `a` ~ `i` 는 각각 무엇인가 (예측)

```java
package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        System.out.println("a = " + Pay.log.getName());
        System.out.println("b = " + Refund.log.getName());
        System.out.println("c = " + (Pay.log == Refund.log));
        System.out.println("d = " + new Cart().log.getName());
        System.out.println("e = " + new GiftCart().log.getName());
        System.out.println("f = " + LoggerFactory.getLogger(Cart.Item.class).getName());
        System.out.println("g = " + (LoggerFactory.getLogger("shop.Pay") == Pay.log));
        System.out.println("h = " + (LoggerFactory.getLogger("Shop.Pay") == Pay.log));
        System.out.println("i = " + LoggerFactory.getLogger(Logger.ROOT_LOGGER_NAME).getName());
    }
}

class Pay {
    static final Logger log = LoggerFactory.getLogger(Pay.class);
}

class Refund {
    static final Logger log = LoggerFactory.getLogger(Pay.class);
}

class Cart {
    static class Item {}
    final Logger log = LoggerFactory.getLogger(getClass());
}

class GiftCart extends Cart {}
```

- `a` 와 `b` 는 각각 무엇인가? `c` 는 `true` 인가 `false` 인가?
- `d` · `e` · `f` 는 각각 무엇인가? `Cart` 의 필드 하나가 두 클래스에서 다른 이름을 갖는 까닭은 무엇인가?
- `g` 와 `h` 는 각각 무엇인가? `i` 는 무엇인가?
- 설정 파일에서 `shop.Refund` 라는 이름의 로거만 레벨을 DEBUG 로 올렸다. `Refund` 가 `log.debug(…)` 로 내는 줄은 이 설정을 받는가? 그 까닭은 무엇인가?

3. ★ 이 설정에서 로거 여섯이 내는 줄 열여덟 가운데 찍히는 것은 무엇인가 (예측)

```xml
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %logger - %msg%n</pattern>
    </encoder>
  </appender>
  <logger name="shop.order" level="DEBUG" />
  <logger name="shop.order.audit" level="OFF" />
  <root level="WARN">
    <appender-ref ref="STDOUT" />
  </root>
</configuration>
```

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        String[] names = { "shop", "shop.order", "shop.order.Pay", "shop.orders", "shop.user.Join", "shop.order.audit.Trail" };
        for (String name : names) {
            Logger log = LoggerFactory.getLogger(name);
            log.debug("debug 줄");
            log.info("info 줄");
            log.error("error 줄");
        }
        System.out.println("isDebugEnabled = " + LoggerFactory.getLogger("shop.order.Pay").isDebugEnabled()
                + " / " + LoggerFactory.getLogger("shop.orders").isDebugEnabled());
    }
}
```

조건 — 위의 `logback.xml` 이 클래스패스에 있고 SLF4J 와 Logback 으로 돌린다. 패턴은 레벨 · 로거의 이름 · 메시지를 한 줄로 찍는다.

- 이름 여섯마다 `debug` · `info` · `error` 가운데 찍히는 줄을 적어라.
- `shop.order.Pay` 에는 `<logger>` 가 없다. 이 로거의 줄이 찍히는지는 무엇으로 정해지는가?
- `shop.orders` 는 `shop.order` 로 시작한다. 두 로거는 같은 설정을 받는가?
- `shop.order.audit.Trail` 의 `error` 줄은 찍히는가?
- 마지막 줄의 `isDebugEnabled = ` 뒤에는 무엇이 찍히는가?

4. ★ `{}` 와 인자의 수가 다른 줄은 어떻게 찍히고, (마) ~ (아)의 호출마다 그 뒤의 `calls` 는 몇인가 (예측)

```xml
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %msg%n</pattern>
    </encoder>
  </appender>
  <root level="INFO">
    <appender-ref ref="STDOUT" />
  </root>
</configuration>
```

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    static int calls = 0;

    static class Cart {
        @Override public String toString() { calls++; return "Cart[3개]"; }
    }

    static String summarize(Cart cart) { calls += 100; return "요약"; }

    public static void main(String[] args) {
        Logger log = LoggerFactory.getLogger("shop.Msg");
        log.info("(가) {} 이 {} 개", "pen", 3);
        log.info("(나) {} 과 {}", "하나");
        log.info("(다) {} 뿐", "하나", "둘");
        log.info("(라) 집합 \\{} 과 {}", "값");

        Cart cart = new Cart();
        log.debug("(마) cart={}", cart);
        System.out.println("(마) 뒤 calls = " + calls);
        log.debug("(바) cart=" + cart);
        System.out.println("(바) 뒤 calls = " + calls);
        log.debug("(사) {}", summarize(cart));
        System.out.println("(사) 뒤 calls = " + calls);
        log.info("(아) cart={}", cart);
        System.out.println("(아) 뒤 calls = " + calls);
    }
}
```

- (가) ~ (라)는 각각 어떻게 찍히는가? 수가 맞지 않는 (나)와 (다)는 예외를 던지는가?
- (마) ~ (사)의 `debug` 줄은 찍히는가? 그 뒤의 `calls` 는 각각 몇인가?
- (마)와 (바)는 같은 글자를 찍으려는 줄이다. `calls` 가 달라지는 까닭은 무엇인가?
- (사)에서 `summarize` 가 불리는가? 그것을 정하는 것은 SLF4J 의 규칙인가, Java 의 규칙인가?
- (아) 뒤의 `calls` 는 몇인가? (사)의 호출을 꺼진 레벨에서 없애려면 어떻게 적는가?

5. `catch` 안의 여섯 줄 가운데 스택 트레이스가 찍히는 것은 무엇인가 (예측)

```xml
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %msg%n%ex{1}</pattern>
    </encoder>
  </appender>
  <root level="INFO">
    <appender-ref ref="STDOUT" />
  </root>
</configuration>
```

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        Logger log = LoggerFactory.getLogger("shop.Parse");
        String input = "12a";
        try {
            Integer.parseInt(input);
        } catch (NumberFormatException e) {
            log.error("(가) 수가 아님: {}", input, e);
            log.error("(나) 수가 아님: {} / {}", input, e);
            log.error("(다) 수가 아님: " + e);
            log.error("(라) {} 때문에 {} 를 못 읽음", e, input);
            log.error("(마) 수가 아님: {}", e.getMessage());
            log.error("(바) 수가 아님", e);
        }
    }
}
```

조건 — 패턴의 `%ex{1}` 은 그 로그 호출에 예외가 딸려 있으면 스택 트레이스를 예외의 줄과 프레임 하나까지만 찍는다.

- (가) ~ (바)의 메시지 줄은 각각 어떻게 찍히는가?
- 여섯 가운데 스택 트레이스가 따라 찍히는 것은 무엇인가?
- (나)에는 `{}` 가 둘이고 인자도 둘이다. 둘째 `{}` 자리에는 무엇이 찍히는가?
- (가)와 (라)는 같은 두 인자를 차례만 바꿔 넘겼다. 결과가 갈리는 까닭은 무엇인가?
- 운영에서 (마)처럼 남긴 로그로는 무엇을 알 수 없는가?

6. ★ 같은 프로그램을 설정 파일의 자리만 바꿔 네 번 돌리면 각각 어느 줄이 어떤 머리로 찍히는가 (예측)

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        Logger log = LoggerFactory.getLogger("shop.order.Pay");
        log.debug("debug 줄");
        log.info("info 줄");
        log.warn("warn 줄");
    }
}
```

```text
main/logback.xml        — 패턴 [main] %-5level %logger{0} - %msg%n   · <root level="INFO">  · 콘솔 어펜더
test/logback-test.xml   — 패턴 [test] %-5level %logger{0} - %msg%n   · <root level="DEBUG"> · 콘솔 어펜더
other.xml               — 패턴 [other] %-5level %logger{0} - %msg%n  · <root level="WARN">  · 콘솔 어펜더

(ㄱ) java -cp "libs/*" Main.java
(ㄴ) java -cp "libs/*:main" Main.java
(ㄷ) java -cp "libs/*:main:test" Main.java
(ㄹ) java -Dlogback.configurationFile=other.xml -cp "libs/*:main:test" Main.java
```

조건 — `libs` 에는 `slf4j-api` · `logback-classic` · `logback-core` 의 jar 셋이 있다. 세 설정 파일은 패턴의 머리와 루트의 레벨만 다르다.

- (ㄱ)에는 설정 파일이 없다. 세 줄 가운데 무엇이 찍히는가? 줄의 모양은 누가 정했는가?
- (ㄴ)은 어느 줄을 어떤 머리로 찍는가?
- (ㄷ)의 클래스패스에는 `main` 이 `test` 보다 앞에 있다. 어느 파일이 쓰이는가?
- (ㄹ)은 어느 줄을 찍는가?
- `logback-test.xml` 을 두는 자리로 알맞은 곳은 어디이고, 이 파일이 운영에 나가는 jar 에 섞여 들어가면 무슨 일이 생기는가?

7. 틀린 설정 파일 둘로 돌리면 로그 줄은 찍히는가, 프로그램은 어떻게 끝나는가 (경계)

```xml
<!-- a/logback.xml -->
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %logger{0} - %msg%n</pattern>
    </encoder>
  </appender>
  <root level="INFO">
    <appender-ref ref="CONSOLE" />
  </root>
</configuration>
```

```xml
<!-- b/logback.xml -->
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %logger{0} - %msg%n</pattern>
    </encoder>
  </appender>
  <root level="INFO">
    <appender-ref ref="STDOUT" />
  </root>
```

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        Logger log = LoggerFactory.getLogger("shop.order.Pay");
        log.info("결제 시작");
        log.error("결제 실패");
        System.out.println("끝, error 켜짐 = " + log.isErrorEnabled());
    }
}
```

```text
(ㄱ) java -cp "libs/*:a" Main.java
(ㄴ) java -cp "libs/*:b" Main.java
```

- (ㄱ)에서 `결제 시작` 과 `결제 실패` 는 찍히는가? 그 까닭을 루트 로거에 달린 것으로 설명하라.
- (ㄱ)과 (ㄴ)에서 프로그램은 예외로 끝나는가? 마지막 줄의 `error 켜짐 = ` 뒤에는 무엇이 오는가?
- (ㄴ)의 결과는 설정 파일이 아예 없는 실행의 결과와 같은가?
- 두 실행에서 무엇이 틀렸는지를 알려 주는 것은 어디에 찍히는가? 틀린 곳이 없는 설정에서도 그것을 보려면 무엇을 적는가?

8. ★ 같은 프로그램을 설정 셋으로 돌리면 네 줄은 각각 어디에 몇 번 찍히는가 (예측)

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        Logger pay = LoggerFactory.getLogger("shop.order.Pay");
        Logger join = LoggerFactory.getLogger("shop.user.Join");
        pay.debug("결제 시작");
        pay.info("결제 끝");
        join.debug("가입 시작");
        join.info("가입 끝");
    }
}
```

```xml
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %logger - %msg%n</pattern>
    </encoder>
  </appender>
  <logger name="shop.order" level="DEBUG">
    <appender-ref ref="STDOUT" />
  </logger>
  <root level="INFO">
    <appender-ref ref="STDOUT" />
  </root>
</configuration>
```

```text
(ㄱ) 위의 설정 그대로
(ㄴ) 위의 설정에서 <logger name="shop.order" level="DEBUG"> 를
     <logger name="shop.order" level="DEBUG" additivity="false"> 로 바꾼 것
(ㄷ) (ㄴ)에서 그 로거의 <appender-ref ref="STDOUT" /> 를 <appender-ref ref="AUDIT" /> 로 바꾸고,
     파일 audit.log 에 같은 패턴으로 쓰는 FileAppender 를 AUDIT 이라는 이름으로 더한 것
```

- (ㄱ)에서 네 줄은 각각 몇 번 찍히는가?
- `결제 시작` 은 DEBUG 의 줄이고 루트의 레벨은 INFO 다. (ㄱ)에서 이 줄은 루트에 달린 어펜더로도 가는가? 그 까닭은 무엇인가?
- (ㄴ)에서는 각각 몇 번 찍히는가?
- (ㄷ)에서 콘솔에 찍히는 줄과 `audit.log` 에 들어가는 줄은 각각 무엇인가?
- (ㄷ)을 한 번 더 돌리면 `audit.log` 는 몇 줄이 되는가?
- 처음의 뜻이 「`shop.order` 만 DEBUG 까지 보자」였다면 (ㄱ)의 설정에서 무엇을 지우면 되는가?

9. 어펜더 둘의 패턴을 보고 세 로그 호출이 찍는 줄을 적어라 (예측)

```xml
<configuration>
  <appender name="A" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>A %-5level|%logger{0}|%logger{20}|%X{requestId}| %msg%n</pattern>
    </encoder>
  </appender>
  <appender name="B" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>B %level %msg%nopex%n</pattern>
    </encoder>
  </appender>
  <root level="INFO">
    <appender-ref ref="A" />
    <appender-ref ref="B" />
  </root>
</configuration>
```

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.slf4j.MDC;

public class Main {
    public static void main(String[] args) {
        Logger log = LoggerFactory.getLogger("shop.order.payment.CardGateway");
        MDC.put("requestId", "req-7f3a");
        log.info("승인 요청");
        log.warn("승인 지연");
        MDC.clear();
        log.error("승인 실패", new IllegalStateException("한도 초과"));
    }
}
```

- `승인 요청` 은 어펜더 A 와 B 에서 각각 어떻게 찍히는가? `%-5level` · `%logger{0}` · `%logger{20}` · `%X{requestId}` 자리에 무엇이 오는지 하나씩 적어라.
- `승인 실패` 의 A 줄에서 `%X{requestId}` 자리에는 무엇이 오는가?
- 두 패턴 어디에도 예외를 찍는 낱말(`%ex`)이 없다. `승인 실패` 의 스택 트레이스는 A 와 B 가운데 어디에 찍히는가?
- B 의 패턴에서 끝의 `%n` 을 지우면 B 의 세 줄은 어떻게 보이는가?

10. ★ 결제와 환불의 로그가 이상하다 — 이 프로그램은 무엇을 찍고, 고칠 곳은 어디인가 (연결)

```xml
<configuration>
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%-5level %logger - %msg%n</pattern>
    </encoder>
  </appender>
  <logger name="shop.Pay" level="INFO">
    <appender-ref ref="STDOUT" />
  </logger>
  <logger name="shop.Refund" level="DEBUG" />
  <root level="WARN">
    <appender-ref ref="STDOUT" />
  </root>
</configuration>
```

```java
package shop;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Main {
    public static void main(String[] args) {
        new Pay().pay("A-1", 3000);
        new Refund().refund("A-1", 3000);
        System.out.println("describe 호출 수 = " + Refund.describeCalls);
    }
}

class Pay {
    private static final Logger log = LoggerFactory.getLogger(Pay.class);

    void pay(String orderId, int amount) {
        log.info("결제 완료 {} {}원", orderId, amount);
    }
}

class Refund {
    private static final Logger log = LoggerFactory.getLogger(Pay.class);
    static int describeCalls = 0;

    static String describe(int amount) {
        describeCalls++;
        return amount + "원";
    }

    void refund(String orderId, int amount) {
        log.debug("환불 시작 " + orderId + " " + describe(amount));
        try {
            throw new IllegalStateException("이미 환불된 주문");
        } catch (IllegalStateException e) {
            log.error("환불 실패 {}: {}", orderId, e.getMessage());
        }
    }
}
```

운영자가 적어 온 것은 넷이다. 「결제 완료가 두 번씩 찍힌다」 · 「`shop.Refund` 를 DEBUG 로 올렸는데 환불 시작이 안 나온다」 · 「환불 실패가 어디서 났는지 로그에 없다」 · 「환불의 줄이 `shop.Refund` 로 찾아지지 않는다」.

- 이 프로그램이 찍는 줄을 차례대로 적어라. 마지막 줄의 `describe 호출 수 = ` 뒤에는 무엇이 오는가?
- 넷마다 그렇게 되는 까닭을 소스나 설정의 어느 줄인지 짚어 설명하라.
- `환불 시작` 줄은 찍히지 않는데 `describe` 는 불리는가? 그 까닭은 무엇인가?
- 소스와 설정을 고쳐라. 고친 뒤에는 어떤 줄이 찍히는가?

## 실행 환경

모든 소스는 Temurin **JDK 21.0.5** · **SLF4J 2.0.20** · **Logback 1.6.10** 에서 `java -cp "jar들:설정 폴더" Main.java` 로 돌린 것이다(1번의 (ㄷ)에만 `slf4j-simple` 2.0.20 을 더했다). 설정 파일을 실은 질문은 그 `logback.xml` 이 클래스패스에 있다. 3번 · 8번의 로거 이름은 클래스 없이 문자열로 만든 것이다.
