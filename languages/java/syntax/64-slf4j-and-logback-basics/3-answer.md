# java/syntax/64 — SLF4J 와 Logback 기초: 파사드와 제공자·로거의 이름과 레벨·`{}` 메시지·설정 파일과 어펜더 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. (ㄱ)은 경고 세 줄 뒤 끝까지 돌고 로그는 버려진다, (ㄴ)은 Logback 이 찍는다, (ㄷ)은 경고와 함께 하나만 찍는다 — 찍는 쪽은 클래스패스에서 찾는다

**출력**

```text
(ㄱ)
SLF4J(W): No SLF4J providers were found.
SLF4J(W): Defaulting to no-operation (NOP) logger implementation
SLF4J(W): See https://www.slf4j.org/codes.html#noProviders for further details.
로거 = org.slf4j.helpers.NOPLogger, info 켜짐 = false

(ㄴ)
02:45:53.001 [main] INFO Main -- 주문 1042 접수
로거 = ch.qos.logback.classic.Logger, info 켜짐 = true

(ㄷ)
SLF4J(W): Class path contains multiple SLF4J providers.
SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3c72f59f]
SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@60dcc9fe]
SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3c72f59f]
02:45:53.565 [main] INFO Main -- 주문 1042 접수
로거 = ch.qos.logback.classic.Logger, info 켜짐 = true
```

**왜 그런가**

- ★ **(ㄱ)은 예외 없이 끝까지 돈다.** 제공자가 없으면 SLF4J 는 경고를 찍고 아무 일도 하지 않는 구현(`NOPLogger`)을 준다. `주문 1042 접수` 는 어디에도 찍히지 않았고 `isInfoEnabled()` 는 `false` 다.
- ★ **(ㄴ)의 로거는 `logback-classic` jar 의 클래스다.** `LoggerFactory` 가 `ServiceLoader` 로 클래스패스에서 제공자를 찾는다. 그 jar 의 `META-INF/services/org.slf4j.spi.SLF4JServiceProvider` 에 제공자의 클래스 이름이 적혀 있다. 그래서 소스에 Logback 의 이름이 없어도 된다.
- **(ㄴ)의 줄 모양은 Logback 의 기본 설정이다.** 설정 파일이 없어 시각 · 스레드 · 레벨 · 로거의 이름 · 메시지를 찍는 기본 패턴이 쓰였다.
- ★ **(ㄷ)은 제공자가 둘이라는 경고 뒤에 하나만 쓴다.** 로그는 한 번 찍힌다. 어느 쪽이 뽑히는지를 문서는 JVM 이 정하고 사실상 무작위로 봐야 한다고 적는다. 이 실행에서는 클래스패스에서 앞에 적은 Logback 이 뽑혔다(이 실행의 관찰). 경고의 마지막 줄 `Actual provider is of type […]` 이 뽑힌 쪽을 알려 준다.
- **라이브러리라면 `slf4j-api` 하나만 적는다.** 제공자까지 의존성에 적으면 그 라이브러리를 쓰는 애플리케이션에 제공자를 떠안긴다. (ㄷ)의 경고가 바로 그렇게 끌려 들어온 제공자가 내는 것이다.

### 2. `a` 와 `b` 가 둘 다 `shop.Pay` 이고 `c=true` 다 — 로거는 넘긴 클래스의 이름으로 정해지고, 같은 이름이면 같은 객체다

**출력**

```text
a = shop.Pay
b = shop.Pay
c = true
d = shop.Cart
e = shop.GiftCart
f = shop.Cart$Item
g = true
h = false
i = ROOT
```

**왜 그런가**

- ★ **`b` 가 `shop.Pay` 다.** `Refund` 의 필드가 `getLogger(Pay.class)` 로 만들어졌다. 로거의 이름은 필드가 든 클래스가 아니라 **넘긴 클래스**의 이름이다.
- ★ **`c=true` 다.** 같은 이름으로 부르면 같은 로거 객체가 온다. `Pay.log` 와 `Refund.log` 는 한 객체다.
- **`d` 와 `e` 가 다르다.** `getClass()` 는 실행할 때의 실제 클래스를 준다. `GiftCart` 의 객체에서는 `shop.GiftCart` 다. 안에 든 클래스의 이름에는 `$` 가 들어간다(`f`).
- **`g=true`, `h=false` 다.** 문자열로 부른 `shop.Pay` 는 클래스로 부른 것과 같은 로거다. 이름은 대소문자를 가리므로 `Shop.Pay` 는 다른 로거다.
- **`i` 는 `ROOT` 다.** 모든 로거의 조상인 루트 로거의 이름이다.
- ★ **`Refund` 의 `debug` 줄은 `shop.Refund` 의 설정을 받지 않는다.** 그 줄을 내는 로거는 `shop.Pay` 다. `shop.Refund` 는 `shop.Pay` 의 조상도 아니다. 줄은 `shop.Pay` 의 이름으로 찍히고 `shop.Pay` 의 유효 레벨을 따른다. 고치는 곳은 설정이 아니라 `getLogger(Refund.class)` 다.

### 3. `shop.order` 와 그 아래 `Pay` 만 셋 다 찍고, 나머지는 `error` 만, `audit.Trail` 은 아무것도 찍지 않는다 — 레벨은 가장 가까운 조상에서 온다

**출력**

```text
ERROR shop - error 줄
DEBUG shop.order - debug 줄
INFO  shop.order - info 줄
ERROR shop.order - error 줄
DEBUG shop.order.Pay - debug 줄
INFO  shop.order.Pay - info 줄
ERROR shop.order.Pay - error 줄
ERROR shop.orders - error 줄
ERROR shop.user.Join - error 줄
isDebugEnabled = true / false
```

**왜 그런가**

- ★ **줄은 그 레벨이 로거의 유효 레벨 이상일 때만 찍힌다.** 차례는 `TRACE < DEBUG < INFO < WARN < ERROR` 다.
- ★ **`shop.order.Pay` 는 부모 `shop.order` 의 DEBUG 를 쓴다.** 자기에게 준 레벨이 없으면 위로 올라가며 처음 만나는 레벨이 유효 레벨이다. 그래서 셋 다 찍힌다.
- **`shop` 과 `shop.user.Join` 은 루트의 WARN 이다.** 위로 올라가도 루트밖에 없다. `error` 만 찍힌다.
- ★ **`shop.orders` 는 `shop.order` 의 자손이 아니다.** 조상은 「이름 뒤에 점을 붙인 것」이 앞머리여야 한다. `shop.order.` 는 `shop.orders` 의 앞머리가 아니다. 루트의 WARN 을 쓴다.
- **`shop.order.audit.Trail` 은 `error` 도 찍지 않는다.** 가장 가까운 조상 `shop.order.audit` 의 레벨이 `OFF` 다. 더 위의 `shop.order` 가 DEBUG 여도 가까운 쪽이 먼저다.
- **`isDebugEnabled` 는 유효 레벨로 답한다.** `shop.order.Pay` 는 `true`, `shop.orders` 는 `false` 다.

### 4. 모자란 자리는 `{}` 그대로, 남는 인자는 버려지고 예외는 없다. `calls` 는 0 · 1 · 101 · 102 — 미뤄지는 것은 글자로 만드는 일뿐이다

**출력**

```text
INFO  (가) pen 이 3 개
INFO  (나) 하나 과 {}
INFO  (다) 하나 뿐
INFO  (라) 집합 {} 과 값
(마) 뒤 calls = 0
(바) 뒤 calls = 1
(사) 뒤 calls = 101
INFO  (아) cart=Cart[3개]
(아) 뒤 calls = 102
```

**왜 그런가**

- **(나)와 (다)는 예외를 던지지 않는다.** 인자가 모자라면 남은 `{}` 가 글자 그대로 찍히고, 인자가 남으면 버려진다. 컴파일러도 알려 주지 않는다.
- **(라)의 `\\{}` 는 글자 `{}` 다.** `{` 앞의 역슬래시가 자리표의 뜻을 없앤다. 인자 `값` 은 뒤의 `{}` 에 들어갔다.
- ★ **(마) ~ (사)의 `debug` 줄은 하나도 찍히지 않는다.** 루트가 INFO 다.
- ★ **(마) 뒤의 `calls` 는 0 이다.** `{}` 에 넘긴 객체는 찍기로 정한 뒤에야 글자가 된다. 꺼진 레벨에서는 `toString()` 이 불리지 않는다.
- ★ **(바) 뒤는 1 이다.** `"…" + cart` 는 `debug` 를 부르기 전에 문자열을 만든다. 그때 `toString()` 이 불린다. 꺼져 있어도 비용을 치른다.
- ★ **(사)에서 `summarize` 는 불린다(101).** 인자 자리의 식을 메서드 호출 전에 계산하는 것은 Java 의 규칙이다. SLF4J 가 미루는 것은 받은 객체를 글자로 만드는 일뿐이다. `summarize` 가 돌려준 `String` 은 찍히지 않고 버려졌다.
- **(아) 뒤는 102 다.** 켜진 레벨이라 `cart` 의 `toString()` 이 한 번 불렸다.
- **(사)를 없애려면** `if (log.isDebugEnabled()) { … }` 로 감싸거나, 값을 만드는 람다를 받는 흐름식 API(`log.atDebug().setMessage("(사) {}").addArgument(() -> summarize(cart)).log()`)로 적는다.

### 5. 스택 트레이스는 예외가 마지막 인자인 (가) · (나) · (바)에만 찍힌다 — 글자로 만든 예외는 한 줄뿐이다

**출력**

```text
ERROR (가) 수가 아님: 12a
java.lang.NumberFormatException: For input string: "12a"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
ERROR (나) 수가 아님: 12a / {}
java.lang.NumberFormatException: For input string: "12a"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
ERROR (다) 수가 아님: java.lang.NumberFormatException: For input string: "12a"
ERROR (라) java.lang.NumberFormatException: For input string: "12a" 때문에 12a 를 못 읽음
ERROR (마) 수가 아님: For input string: "12a"
ERROR (바) 수가 아님
java.lang.NumberFormatException: For input string: "12a"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
```

**왜 그런가**

- ★ **마지막 인자가 예외면 자리표에 넣지 않고 예외로 다룬다.** (가)는 `{}` 하나에 `input` 이 들어가고 `e` 는 스택 트레이스가 됐다. (바)는 `error(String, Throwable)` 이다.
- **(나)의 둘째 `{}` 는 글자 그대로 찍힌다.** 마지막의 `e` 가 예외로 빠져서 자리에 넣을 인자가 하나뿐이다. 스택 트레이스는 찍혔다.
- ★ **(다)와 (마)는 예외가 아니라 `String` 을 넘겼다.** `+ e` 는 `e.toString()` 이고 `e.getMessage()` 는 메시지의 글자다. 로거는 예외 객체를 받지 못했다.
- ★ **(라)는 예외가 마지막 자리가 아니다.** 그러면 보통의 객체로 다뤄 `toString()` 의 글자만 자리에 들어간다. (가)와 인자는 같고 차례만 다르다.
- **(마)의 로그로는 어디서 났는지를 알 수 없다.** 예외의 클래스 이름도, 난 줄도, 원인(`Caused by`)도 남지 않는다. `For input string: "12a"` 만으로는 어느 코드가 무엇을 읽다가 실패했는지 찾을 수 없다.

### 6. 설정이 없으면 기본 모양으로 셋 다, `main` 만이면 `[main]` 으로 둘, 둘 다면 `[test]` 로 셋, 시스템 속성이면 `[other]` 로 하나 — 찾는 차례가 정해져 있다

**출력**

```text
(ㄱ)
02:46:25.985 [main] DEBUG shop.order.Pay -- debug 줄
02:46:25.987 [main] INFO shop.order.Pay -- info 줄
02:46:25.987 [main] WARN shop.order.Pay -- warn 줄

(ㄴ)
[main] INFO  Pay - info 줄
[main] WARN  Pay - warn 줄

(ㄷ)
[test] DEBUG Pay - debug 줄
[test] INFO  Pay - info 줄
[test] WARN  Pay - warn 줄

(ㄹ)
[other] WARN  Pay - warn 줄
```

**왜 그런가**

- ★ **(ㄱ)은 셋 다 찍는다.** 설정 파일을 하나도 찾지 못하면 Logback 은 `BasicConfigurator` 로 스스로를 설정한다. 루트에 콘솔 어펜더를 달고, 루트의 레벨은 기본인 DEBUG 다. 줄의 모양도 그 기본 패턴이다. (ㄱ)의 `[main]` 은 스레드의 이름이다.
- **(ㄴ)은 `logback.xml` 을 읽었다.** 루트가 INFO 라 `debug` 줄이 빠졌다. `%logger{0}` 이라 이름의 마지막 조각 `Pay` 만 찍혔다.
- ★ **(ㄷ)은 `logback-test.xml` 이 쓰인다.** Logback 은 클래스패스에서 `logback-test.xml` 을 먼저 찾고, 없을 때만 `logback.xml` 을 찾는다. 클래스패스에 적은 폴더의 차례와는 상관이 없다.
- ★ **(ㄹ)은 시스템 속성이 가리킨 파일이 쓰인다.** `logback.configurationFile` 이 차례의 맨 앞이다. 루트가 WARN 이라 한 줄이다.
- **`logback-test.xml` 의 자리는 테스트에서만 클래스패스에 오르는 곳(`src/test/resources`)이다.** 그러면 만들어진 jar 에 들어가지 않는다. 운영에 나가는 jar 에 섞이면 (ㄷ)처럼 `logback.xml` 이 조용히 무시되고 테스트의 설정으로 돈다.

### 7. 둘 다 로그 줄이 하나도 찍히지 않고 프로그램은 끝까지 돈다 — 틀린 설정은 「설정 없음」으로 돌아가지 않는다

**출력**

```text
(ㄱ)
… |-INFO in ch.qos.logback.classic.LoggerContext[default] - Found resource [logback.xml] at […]
… |-WARN in ch.qos.logback.core.model.processor.AppenderModelHandler - Appender named [STDOUT] not referenced. Skipping further processing.
… |-INFO in ch.qos.logback.classic.model.processor.RootLoggerModelHandler - Setting level of ROOT logger to INFO
… |-WARN in ch.qos.logback.core.model.processor.AppenderRefModelHandler - Appender named [CONSOLE] could not be found. Skipping attachment to Logger[ROOT].

끝, error 켜짐 = true

(ㄴ)
ch.qos.logback.core.joran.spi.JoranException: Problem parsing XML document. See previously reported errors.
…
… |-ERROR in ch.qos.logback.core.joran.event.SaxEventRecorder@36bc55de - XML_PARSING - Parsing fatal error on line 10 and column 1

끝, error 켜짐 = true
```

**왜 그런가**

- ★ **(ㄱ)은 루트에 어펜더가 하나도 없다.** `<appender-ref ref="CONSOLE" />` 가 가리키는 이름의 어펜더가 없어 붙이기를 건너뛰었다. 정의한 `STDOUT` 은 아무 로거에도 달리지 않았다. 줄이 갈 곳이 없다.
- ★ **두 프로그램 모두 예외로 끝나지 않는다.** (ㄴ)의 `JoranException` 은 Logback 이 잡아 찍은 것이고 프로그램으로 던져지지 않았다. 로그 호출은 조용히 돌아온다. `isErrorEnabled()` 는 레벨만 보므로 `true` 다 — 「켜져 있다」가 「어딘가에 찍힌다」를 뜻하지 않는다.
- ★ **(ㄴ)은 설정 파일이 없을 때와 같지 않다.** 닫는 태그가 없어 XML 을 읽다가 실패했다. Logback 은 파일을 **찾았으므로** 기본 설정으로 넘어가지 않았다. 로그 줄은 하나도 찍히지 않았다(이 판의 관찰). 파일이 아예 없었다면 콘솔에 찍혔을 것이다.
- ★ **틀린 곳은 시작할 때 콘솔에 찍히는 상태 메시지가 알려 준다.** 설정을 읽다가 경고나 오류가 나면 Logback 이 자기 상태를 저절로 찍는다. `|-WARN in …` · `|-ERROR in …` 줄이다.
- **경고가 없는 설정에서도 보려면 `<configuration debug="true">` 로 적는다.** 어느 파일을 읽었고 어느 어펜더를 어느 로거에 달았는지가 나온다.

### 8. (ㄱ)은 결제의 두 줄이 두 번씩, (ㄴ)은 한 번씩, (ㄷ)은 결제가 파일로만 간다 — 줄은 자기와 조상의 어펜더 모두로 간다

**출력**

```text
(ㄱ)
DEBUG shop.order.Pay - 결제 시작
DEBUG shop.order.Pay - 결제 시작
INFO  shop.order.Pay - 결제 끝
INFO  shop.order.Pay - 결제 끝
INFO  shop.user.Join - 가입 끝

(ㄴ)
DEBUG shop.order.Pay - 결제 시작
INFO  shop.order.Pay - 결제 끝
INFO  shop.user.Join - 가입 끝

(ㄷ)
콘솔:       INFO  shop.user.Join - 가입 끝
audit.log:  DEBUG shop.order.Pay - 결제 시작
            INFO  shop.order.Pay - 결제 끝
한 번 더 돌린 뒤 audit.log 는 4줄
```

**왜 그런가**

- ★ **(ㄱ)에서 결제의 두 줄은 두 번씩 찍힌다.** `shop.order.Pay` 의 줄은 조상 `shop.order` 에 달린 `STDOUT` 으로 한 번, 그 위 루트에 달린 `STDOUT` 으로 한 번 간다. `가입 시작` 은 유효 레벨이 INFO 라 찍히지 않고 `가입 끝` 은 루트의 어펜더로 한 번 간다.
- ★ **`결제 시작` 은 루트의 어펜더로도 간다.** 레벨은 줄을 낸 로거의 유효 레벨(DEBUG)로 한 번만 본다. 통과한 줄이 조상의 어펜더로 올라갈 때 조상의 레벨은 다시 보지 않는다. 루트의 INFO 는 이 줄을 막지 못한다.
- **(ㄴ)은 한 번씩이다.** `additivity="false"` 인 `shop.order` 에서 위로 올라가기가 끊긴다. 그 아래의 줄은 `shop.order` 의 어펜더까지만 간다.
- **(ㄷ)은 결제의 줄이 `audit.log` 로만 간다.** `shop.order` 에는 파일 어펜더만 달려 있고 위로는 올라가지 않는다. 콘솔에는 `가입 끝` 한 줄이다.
- **한 번 더 돌리면 네 줄이다.** `FileAppender` 는 기본으로 있던 파일의 끝에 이어 쓴다.
- ★ **레벨만 올리려던 것이면 `<logger>` 안의 `<appender-ref>` 를 지운다.** `<logger name="shop.order" level="DEBUG" />` 만으로 그 아래의 DEBUG 줄이 루트의 어펜더로 한 번 나온다.

### 9. A 는 `INFO |CardGateway|s.o.p.CardGateway|req-7f3a| 승인 요청`, 스택 트레이스는 A 에만 붙는다 — 패턴에 없어도 붙고 `%nopex` 가 뗀다

**출력**

```text
A INFO |CardGateway|s.o.p.CardGateway|req-7f3a| 승인 요청
B INFO 승인 요청
A WARN |CardGateway|s.o.p.CardGateway|req-7f3a| 승인 지연
B WARN 승인 지연
A ERROR|CardGateway|s.o.p.CardGateway|| 승인 실패
java.lang.IllegalStateException: 한도 초과
	at Main.main(Main.java:12)
	…
B ERROR 승인 실패
```

**왜 그런가**

- **`%-5level` 은 왼쪽으로 붙인 다섯 칸이다.** `INFO` 뒤에 빈칸 하나가 붙어 `INFO |` 가 되고, 다섯 글자인 `ERROR` 는 그대로다. B 의 `%level` 은 칸을 맞추지 않는다.
- **`%logger{0}` 은 이름의 마지막 조각이다.** `CardGateway`.
- ★ **`%logger{20}` 은 앞 조각부터 한 글자로 줄인다.** 전체 이름이 20자를 넘어 `shop` · `order` · `payment` 가 `s` · `o` · `p` 가 됐다. 마지막 조각 `CardGateway` 는 줄이지 않는다.
- **`%X{requestId}` 는 MDC 의 값이다.** `MDC.put` 뒤의 두 줄에는 `req-7f3a` 가 찍혔다. `MDC.clear()` 뒤의 `승인 실패` 줄에서는 비어 `||` 가 됐다.
- ★ **스택 트레이스는 A 에만 찍힌다.** 패턴에 예외를 찍는 낱말이 없으면 Logback 이 패턴의 끝에 저절로 붙인다. B 는 `%nopex` 를 적어 그것을 막았다.
- ★ **B 에서 `%n` 을 지우면 줄이 붙는다.** B 의 줄 끝에 줄바꿈이 없어 다음에 찍히는 A 의 줄이 같은 줄에 이어진다 — `B INFO 승인 요청A WARN |CardGateway|…`.

### 10. 결제 완료와 환불 실패가 `shop.Pay` 의 이름으로 두 번씩 찍히고 `describe` 는 한 번 불린다 — 로거의 이름 · 겹친 어펜더 · 이어 붙임 · 글자로 넘긴 예외, 넷이 따로 틀렸다

**출력**

```text
INFO  shop.Pay - 결제 완료 A-1 3000원
INFO  shop.Pay - 결제 완료 A-1 3000원
ERROR shop.Pay - 환불 실패 A-1: 이미 환불된 주문
ERROR shop.Pay - 환불 실패 A-1: 이미 환불된 주문
describe 호출 수 = 1
```

**왜 그런가**

- ★ **두 번씩 찍힌다 — `<logger name="shop.Pay">` 안의 `<appender-ref ref="STDOUT" />`.** 같은 어펜더가 루트에도 달려 있다. 줄은 자기와 조상의 어펜더 모두로 가므로 `STDOUT` 에 두 번 쓰인다.
- ★ **환불의 줄이 `shop.Refund` 로 찾아지지 않는다 — `Refund` 의 `getLogger(Pay.class)`.** 로거의 이름은 넘긴 클래스의 이름이다. 환불의 줄도 `shop.Pay` 로 찍힌다.
- ★ **환불 시작이 안 나온다 — 같은 줄 때문이다.** `shop.Refund` 라는 로거는 DEBUG 가 됐지만 그 로거로 줄을 내는 코드가 없다. 환불의 `debug` 줄은 유효 레벨이 INFO 인 `shop.Pay` 로 나가서 버려진다.
- ★ **어디서 났는지가 없다 — `e.getMessage()`.** 로거가 받은 것은 `String` 이다. 예외 객체를 받지 못했으니 스택 트레이스를 찍을 수 없다.
- ★ **`describe` 는 불린다(1).** 메시지를 `+` 로 이어 붙였다. 문자열은 `debug` 를 부르기 전에 만들어지고, 그 안의 `describe(amount)` 도 그때 실행된다. 줄이 버려지는 것은 그 뒤의 일이다.

**고친 것**

```xml
  <logger name="shop.Pay" level="INFO" />
  <logger name="shop.Refund" level="DEBUG" />
```

```java
class Refund {
    private static final Logger log = LoggerFactory.getLogger(Refund.class);
    static int describeCalls = 0;

    static String describe(int amount) {
        describeCalls++;
        return amount + "원";
    }

    void refund(String orderId, int amount) {
        if (log.isDebugEnabled()) {
            log.debug("환불 시작 {} {}", orderId, describe(amount));
        }
        try {
            throw new IllegalStateException("이미 환불된 주문");
        } catch (IllegalStateException e) {
            log.error("환불 실패 {}", orderId, e);
        }
    }
}
```

```text
INFO  shop.Pay - 결제 완료 A-1 3000원
DEBUG shop.Refund - 환불 시작 A-1 3000원
ERROR shop.Refund - 환불 실패 A-1
java.lang.IllegalStateException: 이미 환불된 주문
	at shop.Refund.refund(Main.java:36)
	at shop.Main.main(Main.java:9)
	…
describe 호출 수 = 1
```

- **어펜더는 루트에만 둔다.** `shop.Pay` 의 `<logger>` 에서 `<appender-ref>` 를 지웠다. 줄이 한 번씩 찍힌다.
- **로거는 자기 클래스의 이름으로 만든다.** 환불의 줄이 `shop.Refund` 로 찍히고, `shop.Refund` 에 준 DEBUG 가 듣는다.
- **예외는 마지막 인자로 넘긴다.** 난 자리(`Refund.refund`)가 스택 트레이스에 남는다.
- **`describe` 는 여전히 한 번 불린다.** 이번에는 DEBUG 가 켜져 있어 그 값이 실제로 찍혔다. `isDebugEnabled()` 로 감쌌으므로 레벨을 다시 INFO 로 내리면 불리지 않는다.

## 실행 환경

이 파일의 출력은 모두 Temurin **JDK 21.0.5** · **SLF4J 2.0.20** · **Logback 1.6.10** 으로 질문 글의 소스와 설정을 그대로 돌려 받은 것이다(1번의 (ㄷ)에만 `slf4j-simple` 2.0.20).
1번과 6번의 시각은 실행한 때의 것이다. 7번은 상태 메시지 가운데 네 줄과 한 줄만 싣고 시각 · 나머지 줄 · 예외의 스택 트레이스를 줄였다. 9번과 10번의 스택 트레이스는 소스를 곧바로 실행하는 런처의 프레임 줄을 뺐다. 8번의 (ㄷ)은 콘솔과 파일의 내용을 나란히 적은 것이다.
9번의 「`%n` 을 지우면」과 10번의 고친 소스 · 설정은 따로 돌려 본 것이다.
1번의 (ㄷ)에서 뽑힌 제공자 · 경고의 머리 글자 · 7번에서 틀린 설정이 기본 설정으로 넘어가지 않은 것 · 상태 메시지의 글자 · 5번의 (나)에서 자리가 남아도 예외가 빠진 것은 **이 판의 관찰**이다.
