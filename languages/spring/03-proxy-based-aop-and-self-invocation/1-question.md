# spring/03 — 프록시 기반 AOP 와 자기 호출 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 소스는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 소스로 `new AnnotationConfigApplicationContext(AppConfig.class)` 를 만들고 `MemberService` 빈을 꺼내 `join("kim")` 과 `leave("kim")` 을 차례로 부른다. (가) 소스 그대로일 때 (나) `LogAspect` 의 첫 줄을 `@Aspect @Component class LogAspect {` 로 바꿨을 때 — 각각 기동은 성공하는가, 무엇이 어떤 차례로 찍히는가, 꺼낸 `MemberService` 빈과 `Greeter` 빈은 내가 쓴 클래스의 객체 그대로인가? (가)와 (나)가 다른 까닭을 말하라.

```java
@Retention(RetentionPolicy.RUNTIME) @Target(ElementType.METHOD) @interface Logged { }

@Component class MemberService {
    @Logged public String join(String name) { System.out.println("join 본문"); return "joined " + name; }
    public String leave(String name) { System.out.println("leave 본문"); return "left " + name; }
}
@Component class Greeter {
    public String greet() { return "hi"; }
}

@Aspect class LogAspect {
    @Around("@annotation(q1.Logged)")
    public Object log(ProceedingJoinPoint joinPoint) throws Throwable {
        System.out.println("[log] 시작");
        Object result = joinPoint.proceed();
        System.out.println("[log] 끝");
        return result;
    }
}

@Configuration @ComponentScan @EnableAspectJAutoProxy class AppConfig { }
```

2. (예측) 아래 애스펙트의 어드바이스 여섯은 불리면 제 번호(① ~ ⑥)를 남긴다. 다섯 호출 — `accountService.open("kim")` · `accountService.close(7L)` · `accountService.lookup("kim")` · `mailService.open("inbox")` · `mailService.purge()` — 마다 어느 번호들이 남는지 적어라. ④ 와 ⑤ 는 둘 다 "인자가 `String` 하나"를 말하는 것처럼 보인다. 둘이 갈리는 호출은 어느 것이고 왜 갈리는가?

```java
package q2;

@Retention(RetentionPolicy.RUNTIME) @Target(ElementType.METHOD) @interface Secured { }

class AccountService {
    public String open(String owner) { return "opened"; }
    @Secured public String close(Long accountId) { return "closed"; }
    public Object lookup(Object key) { return key; }
}
class MailService {
    public String open(String mailbox) { return "opened"; }
    @Secured public String purge() { return "purged"; }
}

@Aspect class ProbeAspect {
    @Before("execution(* q2.AccountService.*(..))")          void one()   { /* ① */ }
    @Before("execution(* open(..))")                         void two()   { /* ② */ }
    @Before("@annotation(q2.Secured)")                       void three() { /* ③ */ }
    @Before("execution(* q2.AccountService.*(String))")      void four()  { /* ④ */ }
    @Before("within(q2.AccountService) && args(String)")     void five()  { /* ⑤ */ }
    @Before("bean(mailService)")                             void six()   { /* ⑥ */ }
}
// 두 서비스와 애스펙트는 @Bean 으로 등록했고 빈 이름은 accountService · mailService 다
```

3. (예측) 아래 애스펙트를 건 `RateClient` 빈에 `fetch("usd")` 를, 이어서 `fetch("")` 를 부른다. 호출마다 찍히는 글자(A ~ G 와 `fetch 본문`)를 차례대로 적고, 호출한 쪽이 받는 것(값인가 예외인가, 값이면 무엇인가)을 말하라. 둘째 호출에서 E 와 F 가운데 어느 것이 찍히는가? 호출한 쪽은 예외를 보지 못하는데도 그것이 찍히는 까닭을 어드바이스들이 겹쳐지는 차례로 설명하라.

```java
class RateClient {
    public String fetch(String currency) {
        System.out.println("fetch 본문");
        if (currency.isEmpty()) throw new IllegalStateException("빈 통화");
        return "rate:" + currency;
    }
}

@Aspect class GuardAspect {
    @Around("execution(* q3.RateClient.fetch(..))")
    public Object guard(ProceedingJoinPoint joinPoint) {
        System.out.println("A");
        try { return joinPoint.proceed(); }
        catch (Throwable failure) { System.out.println("B"); return "rate:none"; }
        finally { System.out.println("C"); }
    }
    @Before("execution(* q3.RateClient.fetch(..))") public void before() { System.out.println("D"); }
    @AfterReturning("execution(* q3.RateClient.fetch(..))") public void afterReturning() { System.out.println("E"); }
    @AfterThrowing("execution(* q3.RateClient.fetch(..))") public void afterThrowing() { System.out.println("F"); }
    @After("execution(* q3.RateClient.fetch(..))") public void after() { System.out.println("G"); }
}
```

4. (왜) ★ 걸린 시간을 재려고 아래 애스펙트를 붙였다. 기동은 성공한다. `inventory.restock(1)` · `inventory.name(1)` · `inventory.quantity(1)` 을 차례로 부르면 각각 어떻게 되는가(본문이 도는가, 호출한 쪽이 무엇을 받는가)? 셋의 결과가 서로 다른 까닭을 말하고, 애스펙트를 고쳐라. 이 일에 더 약한 어드바이스를 쓸 수 있었는지도 말하라.

```java
class Inventory {
    public String name(long itemId) { return "pen"; }
    public int quantity(long itemId) { return 12; }
    public void restock(long itemId) { System.out.println("restock 본문"); }
}

@Aspect class MetricsAspect {
    @Around("execution(* q4.Inventory.*(..))")
    public void measure(ProceedingJoinPoint joinPoint) throws Throwable {
        long started = System.nanoTime();
        joinPoint.proceed();
        System.out.println("[metrics] " + joinPoint.getSignature().getName());
    }
}
```

5. (예측) ★ 아래 `SignupService` 는 `@EnableAsync` · `@EnableCaching` 을 켠 설정에 빈으로 등록돼 있다. 캐시 `domains` 는 비어 있고, `@Async` 의 실행기는 스레드 이름이 `worker-` 로 시작한다. `main` 스레드에서 차례로 — (가) `signup("kim@example.com")` 을 부른다. 돌려받는 스레드 이름은 `main` 인가 `worker-1` 인가, 이때까지 `lookups()` 는 얼마인가? (나) 이어서 `domainOf("lee@example.com")` 을 밖에서 두 번 부른다. `lookups()` 는 얼마가 되는가? (다) `sendWelcome("lee@example.com").join()` 을 밖에서 부르면 어느 스레드 이름이 오는가? 같은 메서드가 (가)와 (나) · (다)에서 다르게 도는 까닭을 말하라.

```java
class SignupService {
    private int lookups = 0;

    public String signup(String email) {
        String domain = domainOf(email);
        domainOf(email);
        return sendWelcome(email).join();
    }

    @Cacheable("domains")
    public String domainOf(String email) {
        lookups++;
        return email.substring(email.indexOf('@') + 1);
    }

    @Async
    public CompletableFuture<String> sendWelcome(String email) {
        return CompletableFuture.completedFuture(Thread.currentThread().getName());
    }

    public int lookups() { return lookups; }
}
```

6. (경계) 같은 클래스 안에서 부른 `write` 에 `@Audited` 의 어드바이스(`[audit]` 을 찍는다)가 걸리게 하려고 네 가지로 적었다. Spring Boot 없이 띄우고, 설정은 `@EnableAspectJAutoProxy` 에 아무 속성도 주지 않았고 네 클래스 모두 빈이다. 저마다 `pay()` 를 밖에서 부르면 `[audit]` 이 찍히는가, 찍히지 않는가, 예외인가? 찍히는 것들 가운데 문서가 으뜸으로 권하는 것은 무엇이고 왜인가? C 를 통하게 하려면 무엇을 더 적어야 하고, 그래도 남는 제약은 무엇인가?

```java
class Ledger { @Audited public void write(String line) { } }

class PaymentA {
    private final Ledger ledger;
    PaymentA(Ledger ledger) { this.ledger = ledger; }
    public void pay() { ledger.write("pay"); }
}
class PaymentB {
    @Autowired private PaymentB self;
    public void pay() { self.write("pay"); }
    @Audited public void write(String line) { }
}
class PaymentC {
    public void pay() { ((PaymentC) AopContext.currentProxy()).write("pay"); }
    @Audited public void write(String line) { }
}
class PaymentD {
    private final PaymentD self = this;
    public void pay() { self.write("pay"); }
    @Audited public void write(String line) { }
}
```

7. (예측) `@Counted` 가 붙은 메서드가 불리면 `[count]` 를 찍는 애스펙트가 켜져 있다. 아래 두 빈으로 컨텍스트를 만들고 `main` 을 돌린다. 찍히는 줄을 차례대로 모두 적어라. `[count]` 는 몇 번 찍히는가? `reload()` 는 모두 몇 번 불렸고 마지막 줄의 두 수는 각각 얼마인가? `[count]` 가 찍히지 않은 호출마다 까닭을 말하라.

```java
class RuleBook {
    public int revision = 1;

    @PostConstruct void init() { System.out.println("init"); reload(); }

    @Counted public void reload() { revision++; }
    public int revision() { return revision; }
    public Runnable reloadTask() { return () -> reload(); }
}

class Scheduler {
    private final RuleBook ruleBook;
    Scheduler(RuleBook ruleBook) { this.ruleBook = ruleBook; }
    @PostConstruct void init() { System.out.println("scheduler init"); ruleBook.reload(); }
}

// main — 컨텍스트를 만든 뒤
RuleBook ruleBook = context.getBean(RuleBook.class);
System.out.println("떴다");
Runnable outside = ruleBook::reload;
outside.run();
System.out.println("--");
ruleBook.reloadTask().run();
System.out.println("--");
System.out.println(ruleBook.revision() + " " + ruleBook.revision);
```

8. (예측) Spring Boot 없이 아래 세 설정으로 저마다 컨텍스트를 만든다. 셋 각각에서 기동은 성공하는가? 성공하면 `expressShipping` 빈은 `Shipping` 의 객체인가, `ExpressShipping` 의 객체인가? 실패하면 까닭은 무엇인가? `SecondConfig` 를 `@EnableAspectJAutoProxy` 의 속성을 건드리지 않고 고치는 법을 둘 말하라. 같은 `SecondConfig` 가 Spring Boot 애플리케이션 안에서는 어떻게 되겠는가?

```java
@Aspect class TraceAspect {
    @Before("@annotation(q8.Traced)") public void trace() { System.out.println("[trace]"); }
}

interface Shipping { String ship(String orderId); }
class ExpressShipping implements Shipping {
    @Traced public String ship(String orderId) { return "express " + orderId; }
}
class Checkout {
    final ExpressShipping shipping;
    Checkout(ExpressShipping shipping) { this.shipping = shipping; }
}

class Beans {
    @Bean TraceAspect traceAspect() { return new TraceAspect(); }
    @Bean ExpressShipping expressShipping() { return new ExpressShipping(); }
}
@Configuration(proxyBeanMethods = false) @EnableAspectJAutoProxy
class FirstConfig extends Beans { }

@Configuration(proxyBeanMethods = false) @EnableAspectJAutoProxy
class SecondConfig extends Beans {
    @Bean Checkout checkout(ExpressShipping shipping) { return new Checkout(shipping); }
}

@Configuration(proxyBeanMethods = false) @EnableAspectJAutoProxy(proxyTargetClass = true)
class ThirdConfig extends Beans {
    @Bean Checkout checkout(ExpressShipping shipping) { return new Checkout(shipping); }
}
```

9. (경계) 다음 다섯을 「문서의 보장」(참조 문서나 Javadoc 의 문장이 있다)과 그렇지 않은 것(「구현(이 판)」이거나 「이 PC의 관찰」 — 소스가 그렇게 할 뿐이거나, 돌려서 본 것이거나, 문서와 다르다)으로 나눠라 — ① 같은 객체 안에서 부른 메서드에는 어드바이스가 돌지 않는다 ② 한 애스펙트 안에서 `@After` 는 `@AfterReturning` · `@AfterThrowing` 보다 나중에 돈다 ③ Spring AOP 가 받지 않는 지시자 `call(…)` 을 포인트컷에 적어도 기동이 성공하고 어드바이스만 돌지 않는다 ④ 반환 타입이 `void` 인 `@Around` 는 호출한 쪽에 `null` 을 돌려준다 ⑤ 하위 클래스로 만든 프록시의 `public` 필드를 밖에서 직접 읽으면 진짜 객체의 값이 아니라 `0` 이 나온다.

## 실행 환경

★ **이 주제의 예측은 「이 메서드에 무엇이 붙어 있나」보다 「이 호출이 프록시를 거쳤나」다.** 줄마다 "부르는 쪽이 쥔 것은 프록시인가 진짜 객체인가, 이 메서드 실행은 포인트컷에 맞는가, 프록시는 그때 이미 만들어져 있는가"를 먼저 정하고 답한다.

정리 글의 출력은 Spring Framework 7.1.1 과 AspectJ weaver 1.9.27 을 JDK 21(Temurin 21.0.5)에서 Spring Boot 를 띄우지 않고 `AnnotationConfigApplicationContext` 로 돌린 것이다. 소스의 `import` 줄과 설정 클래스는 줄였다. 프록시 클래스의 이름이나 오류 문구는 판마다 다를 수 있으므로 외우지 말고, 어드바이스가 도는가와 호출한 쪽이 무엇을 받는가를 답한다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
