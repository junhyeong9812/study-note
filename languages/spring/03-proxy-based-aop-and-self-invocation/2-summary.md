# spring/03 — 프록시 기반 AOP 와 자기 호출 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

[01번](../01-bean-lifecycle-and-scopes/2-summary.md)은 빈이 쓸 수 있게 되는 차례의 끝에 "(프록시)"라는 칸을 두고 넘어갔다. 초기화 콜백이 끝난 객체를 컨테이너가 **다른 객체로 바꿔 내놓을 수 있다**는 것까지였다. 여기는 그 칸이다 — **무엇을 적으면 빈이 프록시로 바뀌고, 그 프록시는 어느 호출을 보고 어느 호출을 보지 못하는가**. 뒤의 05번(트랜잭션 관리의 실제)이 다루는 `@Transactional` 도 같은 프록시 위에 선다([목록](../README.md)).

프록시가 무엇이고 왜 두 종류이며 왜 자기 호출을 놓치는가 하는 **원리**는 [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) 이 실험과 함께 다뤘다(JDK 동적 프록시와 CGLIB 의 구조 · `final` 메서드와 `final` 클래스 · 애스펙트 사이의 차례). 여기서는 그것들을 다시 돌리지 않고 가리킨다. 이 글이 맡는 것은 **쓰는 법**이다 — 애스펙트를 적는 법, 포인트컷과 어드바이스의 규칙, 자기 호출을 고치는 세 길을 실제로 돌린 결과, 프록시가 놓치는 나머지 자리.

사실은 01번과 같은 세 층 — 「문서의 보장」(참조 문서와 Javadoc 의 문장) · 「구현(이 판)」(이 판의 소스가 그렇게 할 뿐인 것) · 「이 PC의 관찰」 — 에 넣는다.
이 글에는 **문서의 문장과 이 판의 동작이 어긋난 곳이 둘** 있다((2)절의 받지 않는 포인트컷 지시자 · (8)절의 콜백만 있는 인터페이스). 문서와 동작을 나란히 적었다.

## 이 판

```text
Spring Framework 7.1.1 (spring-aop · spring-context · spring-beans · spring-core · spring-expression)
AspectJ weaver 1.9.27 (aspectjweaver — 포인트컷 식을 읽는 데 쓰인다)
openjdk version "21.0.5" 2024-10-15 LTS (Temurin-21.0.5+11)
Ubuntu 24.04.5 LTS
```

Spring Boot 없이 `AnnotationConfigApplicationContext` 를 `main` 에서 직접 만들었다. 소스는 `javac -parameters` 로 엮었다. Spring Boot 의 기본값은 Boot 4.2.1 로 따로 띄워 확인하고 그 자리에 적었다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 프록시 클래스의 이름(`$Proxy21` · `$$SpringCGLIB$$0`) | 실행 · 판마다 다를 수 있다 | JDK 와 구현이 붙이는 이름이다. 번호에 뜻이 없다 |
| 같은 빈이 JDK 프록시인가 CGLIB 인가 | **설정에 따라 다르다** | `proxyTargetClass` · `@Proxyable` · Spring Boot 의 기본값이 바꾼다((8)절) |

출력은 표준 출력만 실었다(`2>/dev/null`). 표준 오류를 본 곳은 그렇게 적었다.

## 한눈에 — 쉽게 말하면

**프록시는 주방 앞의 주문 창구다 — 창구를 거친 주문에만 창구의 일이 붙고, 주방 안에서 요리사가 스스로 이어 하는 일은 창구가 모른다.**

| 비유 | 실체 |
|---|---|
| 주방의 요리사 | 대상 객체(target) — 내가 쓴 클래스의 진짜 객체 |
| 주문 창구 | 프록시 — 같은 메서드를 가진 대리 객체. 다른 빈이 주입받는 것은 이것이다 |
| 창구가 주문마다 하는 일(시간 재기 · 기록) | 어드바이스(advice) |
| "어떤 주문에 그 일을 하나"의 규칙 | 포인트컷(pointcut) |
| 요리사가 주방 안에서 스스로 다음 요리를 시작한다 | 자기 호출 — `this.메서드()` |

```text
 다른 빈 ──▶ 프록시.render() ──▶ [어드바이스] ──▶ 대상.render()          밖에서 온 호출: 어드바이스가 돈다

 다른 빈 ──▶ 프록시.build()  ──▶ (build 에는 어드바이스 없음) ──▶ 대상.build()
                                                                    │ this.render()
                                                                    ▼
                                                                  대상.render()   안에서 부른 호출: 프록시를 거치지 않는다
```

> **AOP(관점 지향 프로그래밍, Aspect-Oriented Programming)** — 여러 메서드에 똑같이 들어가는 일(시간 재기 · 트랜잭션 · 캐시)을 메서드 밖에 한 번만 적고, 어디에 끼울지는 규칙으로 정하는 방식.\
> 예: `@Around("@annotation(Timed)")` 는 "`@Timed` 가 붙은 메서드의 앞뒤에 이 코드를 돌려라"다.

## 이 주제가 답하려는 질문

1. 애스펙트를 적으면 **빈에 무슨 일이 생기고**, 포인트컷과 어드바이스는 어떤 규칙으로 맞고 도는가.
2. 같은 클래스 안에서 부른 메서드에는 **왜 아무것도 걸리지 않고**, 어떻게 고치는가.
3. 프록시가 보지 못하는 자리는 자기 호출 말고 **어디가 더 있는가**.

## 동작 방식

### (1) ★ 애스펙트를 쓰면 빈이 프록시로 바뀐다

```java
// @interface Timed — 메서드에 다는 내 애너테이션(RUNTIME)
@Component class StockService {
    @Timed public int count(String item) { System.out.println("    count 본문"); return 7; }
    public String name() { System.out.println("    name 본문"); return "stock"; }
}
@Component class PlainService { public String hello() { return "hello"; } }
@Component class Cashier { final StockService stockService; Cashier(StockService stockService) { this.stockService = stockService; } }
@Aspect @Component class TimingAspect {
    @Around("@annotation(e1.Timed)")
    public Object time(ProceedingJoinPoint joinPoint) throws Throwable {
        System.out.println("  [timing] 앞 — " + joinPoint.getSignature().toShortString());
        try { return joinPoint.proceed(); }
        finally { System.out.println("  [timing] 뒤"); }
    }
}
@Configuration @ComponentScan @EnableAspectJAutoProxy class AppConfig { }
```

```text
===== 명령: java e1.E1Basic 2>/dev/null (첫 실행) =====
  stockService  StockService$$SpringCGLIB$$0         AOP 프록시인가 true  대상 클래스 StockService
  plainService  PlainService                         AOP 프록시인가 false 대상 클래스 PlainService
  timingAspect  TimingAspect                         AOP 프록시인가 false 대상 클래스 TimingAspect
  cashier 가 주입받은 것과 getBean 이 준 것이 같은가: true
  Advised 인가: true
  count("pen") 를 부른다
  [timing] 앞 — StockService.count(..)
    count 본문
  [timing] 뒤
  = 7
  name() 을 부른다
    name 본문
  = stock
```

- 애스펙트는 `@Aspect` 를 단 보통 클래스다. 그 안의 메서드 하나가 어드바이스 하나이고, 애너테이션의 글자(`@annotation(e1.Timed)`)가 포인트컷이다. `@EnableAspectJAutoProxy` 가 **자동 프록시**를 켠다. 문서: "if Spring determines that a bean is advised by one or more aspects, it automatically generates a proxy for that bean to intercept method invocations"(「Enabling @AspectJ Support」). 포인트컷에 맞는 메서드가 하나라도 있는 빈(`stockService`)만 프록시가 되고, 맞는 것이 없는 빈(`plainService`)은 그대로다.
- 컨테이너에 등록되는 것은 **프록시**다. `getBean` 이 준 것과 다른 빈(`cashier`)이 주입받은 것이 같은 객체이고, 둘 다 프록시다. 진짜 객체는 프록시 안에 있다. 보통의 주입과 `getBean` 으로는 나오지 않고, 프록시를 `Advised` 로 바꿔 `getTargetSource().getTarget()` 을 불러야 꺼낼 수 있다(돌려 확인).
- 프록시를 거친 호출이라도 **포인트컷에 맞는 메서드에만** 어드바이스가 돈다. `name()` 은 같은 프록시의 메서드인데 아무것도 찍히지 않았다.
- `@EnableAspectJAutoProxy` 를 빼면 오류 없이 모든 것이 꺼진다. 같은 빈들로 그것만 뺀 둘째 실행에서 `stockService` 는 프록시가 아니었고 `count` 는 본문만 돌았다. `@Aspect` 클래스는 그저 빈 하나로 남는다. 이 기능은 클래스패스에 `aspectjweaver` 가 있어야 한다 — "required for @EnableAspectJAutoProxy and its underlying facilities"(Javadoc). Spring 은 AspectJ 의 애너테이션과 포인트컷 문법만 빌려 쓰고, 끼우는 일은 실행 때 프록시로 한다.
- `@Aspect` 만으로는 스캔되지 않는다. 문서: "the @Aspect annotation is not sufficient for autodetection in the classpath. For that purpose, you need to add a separate @Component annotation". `@Component` 를 빼고 돌리자 애스펙트 빈이 0개였고 기동은 성공했으며 어드바이스는 돌지 않았다(돌려 확인).
- 애스펙트 자신은 프록시가 되지 않는다(`timingAspect`). 문서: "aspects themselves cannot be the targets of advice from other aspects". 빈이 프록시인지는 `AopUtils.isAopProxy(bean)` 로, 진짜 클래스는 `AopUtils.getTargetClass(bean)` 로 본다. 이 프록시가 언제 입혀지는가(초기화 콜백 뒤)는 [01번 (2)절](../01-bean-lifecycle-and-scopes/2-summary.md)에 있다.

### (2) 포인트컷 — 어느 메서드 실행에 끼울지 고르는 식

패키지 `e2.order` 의 `OrderService` 와 `e2.report` 의 `ReportService` 에 포인트컷 여덟을 걸고, 호출마다 맞은 것의 글자를 모았다.

```java
// OrderService : place(String) · place(String, int) · @Audited cancel(Long) · find(Object)
// ReportService: place(String) · @Audited export()
@Pointcut("within(e2.order..*)") void inOrderPackage() { }

@Before("execution(* e2.order.OrderService.place(String))")  void a() { … }   // A
@Before("execution(* place(..))")                            void b() { … }   // B
@Before("inOrderPackage()")                                  void c() { … }   // C
@Before("@annotation(e2.Audited)")                           void d() { … }   // D
@Before("bean(reportService)")                               void e() { … }   // E
@Before("inOrderPackage() && args(String)")                  void f() { … }   // F
@Before("execution(* e2.order.*.*(String))")                 void g() { … }   // G
@Before("inOrderPackage() && args(id)")                      void h(JoinPoint joinPoint, Long id) { … }   // H
```

```text
===== 명령: java e2.E2Pointcut 2>/dev/null =====
  orderService.place("pen")          → A B C F G
  orderService.place("pen", 2)       → B C
  orderService.cancel(42L)           → C D H(id=42)
  orderService.find("key")           → C F
  orderService.find(42L)             → C H(id=42)
  reportService.place("A3")          → B E
  reportService.export()             → D E
```

- Spring AOP 가 끼울 수 있는 자리는 **빈의 메서드 실행**뿐이다. 문서: "Spring AOP only supports method execution join points for Spring beans". 필드 읽기 · 생성자 · 빈이 아닌 객체에는 끼우지 못한다.
- `execution(반환타입 패키지.클래스.메서드(인자))` 가 으뜸 지시자다. `*` 는 아무 것 하나에 맞고, 인자 자리의 `(..)` 는 "any number (zero or more) of parameters" 다. 패키지 뒤의 `..` 는 하위 패키지까지다(`within(com.xyz.service..*)` 를 문서는 "within the service package or one of its sub-packages" 로 푼다). A 는 인자가 `String` 하나인 `place` 만, B 는 어느 클래스든 이름이 `place` 인 메서드를 고른다.
- `within(타입)` 은 그 타입 안에 선언된 메서드 전부(C), `@annotation(애너테이션)` 은 그 애너테이션이 붙은 메서드(D), `bean(이름)` 은 그 이름의 빈(E)이다. `bean` 은 Spring AOP 에만 있는 지시자다(문서 「Supported Pointcut Designators」). `&&` · `||` · `!` 로 잇고, `@Pointcut` 으로 이름을 붙여 다시 쓴다(`inOrderPackage()`).
- **`execution` 의 인자는 선언을, `args` 는 실행 때 넘어온 값을 본다.** `find(Object)` 에 글자를 넘긴 넷째 줄에서 F(`args(String)`)는 맞았고 G(`execution(… (String))`)는 맞지 않았다. 문서: "The args version matches if the argument passed at runtime is Serializable, and the execution version matches if the method signature declares a single parameter of type Serializable".
- `args(id)` 처럼 이름을 적으면 그 값이 어드바이스 메서드의 인자로 들어온다(H). 인자의 타입(`Long`)이 곧 조건이다.

포인트컷이 **틀렸을 때** 무슨 일이 생기는가.

```text
===== 명령: java e2b.E2Wrong 2>/dev/null =====
-- 포인트컷의 클래스 이름에 오타(OrderServce)
  떴다 · 프록시인가 false
  placed pen
-- Spring AOP 가 받지 않는 지시자 call(…)
  떴다 · 프록시인가 false
  placed pen
-- 괄호가 하나 빠진 식
  떴다 · 프록시인가 false
  placed pen
```

- 세 경우 모두 **기동은 성공하고 어드바이스만 돌지 않는다**. 표준 오류에도 아무것도 없었다. 없는 `@Pointcut` 이름 · 없는 애너테이션 타입 · 인자 이름이 맞지 않는 `args(…)` 도 기동에 성공하고 프록시가 되지 않았다(돌려 확인). 맞는 것이 없으니 빈은 프록시조차 되지 않는다.
- **문서와 이 판이 어긋난 곳** — 문서는 `call` · `get` · `set` 같은 지시자를 쓰면 "results in an IllegalArgumentException being thrown" 이라고 적는다. 이 판에서는 그 예외가 밖으로 나오지 않았다. `AspectJExpressionPointcut.matches` 가 식을 읽다 난 `IllegalArgumentException` · `IllegalStateException` · `UnsupportedPointcutPrimitiveException` 을 잡아 DEBUG 로만 적고 "맞지 않음"으로 돌려준다(7.1.1 의 소스). 괄호가 빠진 식도 같은 길로 조용히 지나갔다.
- 그래서 포인트컷은 **돌았는지를 테스트로 본다**. 애스펙트가 찍는 것을 보거나 `AopUtils.isAopProxy` 로 빈이 프록시인지 확인한다.
- 같은 실행의 넷째 · 다섯째 경우 — `@Audited` 가 인터페이스의 메서드에만 있고 구현 클래스의 메서드에는 없으면 `@annotation(Audited)` 는 맞지 않았고 빈은 프록시가 되지 않았다. `proxyTargetClass = true` 로 바꿔도 같았다. 애너테이션은 구현 클래스의 메서드에 단다.

### (3) 어드바이스 다섯 가지와 한 애스펙트 안의 차례

```java
@Aspect class TraceAspect {                                 // 다섯 모두 execution(* e3.Transfer.send(..)) 에 건다
    @Around("send()") public Object around(ProceedingJoinPoint joinPoint) throws Throwable { … proceed() … }
    @Before("send()") public void before() { … }
    @AfterReturning(pointcut = "send()", returning = "result") public void afterReturning(Object result) { … }
    @AfterThrowing(pointcut = "send()", throwing = "failure")  public void afterThrowing(Exception failure) { … }
    @After("send()") public void after() { … }
}
```

```text
===== 명령: java e3.E3Advice 2>/dev/null (둘째 호출) =====
-- send(-1) — 예외
  @Around 앞
    @Before
      send 본문 · amount=-1
    @AfterThrowing · IllegalArgumentException
    @After
  @Around 뒤
  호출한 쪽이 받은 예외: IllegalArgumentException
```

- 같은 실행의 첫 호출 `send(100)` 은 정상 반환이고, `@AfterThrowing` 줄의 자리에 `@AfterReturning · 결과=sent 100` 이 찍힌 것만 달랐다.
- 다섯의 뜻 — `@Before` 는 앞(예외를 던지지 않는 한 본문으로 가는 것을 막지 못한다), `@AfterReturning` 은 정상 반환 뒤(반환값을 본다), `@AfterThrowing` 은 예외로 끝난 뒤(예외를 삼키지 못한다. 어드바이스가 다른 예외를 던지면 호출한 쪽은 그것을 받는다 — 돌려 확인), `@After` 는 어느 쪽이든 끝난 뒤(`finally` 와 같다), `@Around` 는 메서드를 감싼다(부를지 말지와 돌려줄 값까지 정한다).
- 한 애스펙트 안의 차례는 문서가 정한다. 우선순위가 높은 것부터 "@Around, @Before, @After, @AfterReturning, @AfterThrowing" 이고, 우선순위가 높은 것이 들어갈 때 먼저 · 나올 때 나중에 돈다(「Advice Ordering」). 그래서 `@Around` 가 가장 바깥이다.
- 목록에서는 `@After` 가 `@AfterThrowing` 보다 앞인데 출력에서는 뒤에 찍혔다(첫 호출의 `@AfterReturning` 과도 같았다). 나올 때는 우선순위가 높은 쪽이 나중이기 때문이다. 문서: "an @After advice method will effectively be invoked after any @AfterReturning or @AfterThrowing advice methods in the same aspect".
- 같은 종류의 어드바이스 둘(`@Before` 둘)을 한 애스펙트에 두면 차례는 정해지지 않는다 — "the ordering is undefined". 하나로 합치거나 애스펙트를 나눠 `@Order` 를 준다.
- **서로 다른 애스펙트** 사이의 차례와 그것이 재시도 · 트랜잭션의 뜻을 바꾸는 실험은 [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) 의 「여러 어드바이스의 순서」에 있다. 여기서는 다시 돌리지 않는다.
- 문서는 가장 약한 것을 쓰라고 권한다 — "use the least powerful advice type that can implement the required behavior". 까닭이 다음 절이다.

### (4) `@Around` 는 돌려줄 값까지 맡는다

`Counter` 의 `String label()` 과 `int total()` 에 `@Around` 를 걸되, 어드바이스 메서드의 반환 타입을 `void` 로 적고 안에서 `joinPoint.proceed()` 만 불렀다.

```text
===== 명령: java e3.E3Around 2>/dev/null (첫 실행 — @Around 의 반환 타입이 void) =====
  [void around] label
    label 본문
  label() = null
  [void around] total
    total 본문
  total() → AopInvocationException
    Null return value from advice does not match primitive return type for: public int e3.Counter.total()
```

- `@Around` 에서는 **어드바이스가 돌려준 값이 호출한 쪽이 받는 값**이다. 문서: "The value returned by the around advice is the return value seen by the caller of the method".
- 반환 타입을 `void` 로 적으면 본문이 돌았어도 값이 버려진다. 문서: "If you declare the return type of your around advice method as void, null will always be returned to the caller". `String` 을 돌려주는 메서드는 조용히 `null` 이 되고, `int` 를 돌려주는 메서드는 **부르는 순간** `AopInvocationException` 이다. 기동 때는 아무 일도 없다.
- `proceed()` 를 부르지 않고 `null` 을 돌려주게 하자 본문은 돌지 않았고 결과는 위와 같았다. 두 번 부르게 하자 본문이 두 번 돌았다(같은 실행의 둘째 · 셋째). 문서: "proceed may be invoked once, many times, or not at all within the body of the around advice. All of these are legal". 캐시는 부르지 않는 것으로, 재시도는 여러 번 부르는 것으로 만든다.
- 그래서 `@Around` 는 `Object` 를 돌려주게 적고 `proceed()` 의 값을 그대로 돌려준다. 문서는 타이머를 켜고 끄는 일처럼 앞과 뒤가 상태를 나눠 가져야 하는 일을 `@Around` 의 쓰임으로 든다. 앞뒤에 찍기만 하려면 `@Before` · `@After` 로 충분하고, 그쪽에는 이 실수가 없다.

### (5) ★ 자기 호출 — 프록시를 거치지 않는 호출에는 아무것도 걸리지 않는다

```java
class ReportService {
    @Timed public String render() { return "rendered"; }
    public String build() { return render(); }                       // 같은 객체의 메서드를 부른다
    @Async public CompletableFuture<String> send() {
        return CompletableFuture.completedFuture(Thread.currentThread().getName());
    }
    public String sendAll() { return send().join(); }
    @Cacheable("prices") public int price(String item) { priceLookups++; return 100; }
    public int priceTwice(String item) { return price(item) + price(item); }
}
```

```text
===== 명령: java e4.E4Self 2>/dev/null =====
빈의 클래스: ReportService$$SpringCGLIB$$0
-- ① 내 애스펙트(@Timed)
  밖에서 render()
    [timing] render
  밖에서 build() → 안에서 render()
-- ② @Async  (부른 쪽의 스레드: main)
  밖에서 send()                   → 본문이 돈 스레드: async-1
  밖에서 sendAll() → 안에서 send() → 본문이 돈 스레드: main
-- ③ @Cacheable
  밖에서 price("pen") 두 번             → 본문이 돈 횟수: 1
  밖에서 priceTwice("ink") → 안에서 두 번 → 본문이 돈 횟수: 2
```

- 세 쌍 모두 같은 메서드다. **밖에서 부르면 걸리고 안에서 부르면 걸리지 않는다.** `build()` 안의 `render()` 는 `this.render()` 이고, 그 `this` 는 프록시가 아니라 진짜 객체다. 문서: "self invocation via an explicit or implicit this reference will bypass the advice"(「Understanding AOP Proxies」). 까닭을 그림과 함께 푼 것은 [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) 3절이다.
- **오류도 경고도 없다.** `@Async` 는 부른 스레드(`main`)에서 그냥 돌았고 — 비동기가 아니다 — `@Cacheable` 은 같은 인자로 본문을 두 번 돌렸다.
- 내가 쓴 애스펙트만의 일이 아니다. Spring 이 내놓는 애너테이션도 같은 프록시로 돌기 때문이다. `@Async` 의 문서: "Local calls within the same class cannot get intercepted that way". `@Cacheable` 의 문서: "self-invocation … does not lead to actual caching at runtime even if the invoked method is marked with @Cacheable". `@Transactional` 도 같은 문장을 갖고 있고, 그쪽의 결과(롤백되지 않는 쓰기)는 [`cs/database/24`](../../../cs/database/24-transaction-boundaries-in-app-code/2-summary.md) 와 05번이 다룬다.
- 프록시가 CGLIB(하위 클래스)여도 같다. 하위 클래스가 메서드를 덮어쓰지만, 덮어쓴 메서드는 어드바이스를 돌린 뒤 **따로 있는 진짜 객체**에 일을 넘긴다. 진짜 객체 안의 `this` 는 그 하위 클래스의 객체가 아니다.

### (6) ★ 자기 호출을 고치는 세 길

문서가 적는 차례 그대로다 — 자기 호출을 없앤다 · 자기 자신을 주입받는다 · `AopContext.currentProxy()`.

```java
class SplitBuilder {                                    // 길 1 — @Timed render() 를 다른 빈 Renderer 로 옮겼다
    SplitBuilder(Renderer renderer) { this.renderer = renderer; }       // 주입된 것은 Renderer 의 프록시다
    public String build() { return renderer.render(); }
}
class SelfInjected {                                    // 길 2 — 자기 자신을 주입받는다
    @Autowired private SelfInjected self;
    public String build() { return self.render(); }
    @Timed public String render() { return "rendered"; }
}
class ViaContext {                                      // 길 3
    public String build() { return ((ViaContext) AopContext.currentProxy()).render(); }
    @Timed public String render() { return "rendered"; }
}
```

```text
===== 명령: java e5.E5Fix 2>/dev/null (길 1 ~ 길 3 의 부분) =====
-- 길 1 · 빈을 나눈다
  splitBuilder.build()
    [timing] render
-- 길 2 · 자기 자신을 주입받는다
  주입된 self 의 클래스: SelfInjected$$SpringCGLIB$$0
  selfInjected.build()
    [timing] render
-- 길 3 · AopContext.currentProxy() — exposeProxy 를 켜지 않았다
  viaContext.build()
    → IllegalStateException: Cannot find current proxy: Set 'exposeProxy' property on Advised to 'true' to make it available, and ensure that AopContext.currentProxy() is invoked in the same thread as the AOP invocation context.
-- 길 3 · AopContext.currentProxy() — exposeProxy = true
  viaContext.build()
    [timing] render
```

- **길 1 — 빈을 나눈다.** 어드바이스가 필요한 메서드를 다른 빈으로 옮기면 호출이 저절로 프록시를 거친다. 문서가 으뜸으로 꼽는다: "the best, least-invasive approach". 클래스가 Spring 을 모르는 채로 남고, 테스트에서 `new` 로 만들어도 뜻이 같다.
- **길 2 — 자기 주입.** `@Autowired` 는 자기 자신도 후보로 본다. 주입된 `self` 는 프록시였다. 문서는 이것을 "a fallback mechanism" 이라 부르고 "you should use self references as a last resort only" 라고 적는다(「Self Injection」). 같은 타입의 다른 빈이 있으면 그쪽이 먼저 골라진다.
- 자기 주입은 **`ObjectProvider` 나 `@Lazy` 로 미뤄** 받는 것이 안전하다. 생성자로 자기 자신을 직접 받으면 만들어지는 중인 빈을 다시 달라는 것이 되어 기동이 `BeanCurrentlyInCreationException` 으로 실패했다. `ObjectProvider<자기타입>` 은 쓸 때 꺼내므로 생성자로 받아도 됐고 어드바이스가 돌았다(같은 실행의 다른 경우). 생성자 인자에 `@Lazy` 를 달아도 됐다(돌려 확인).
- 위의 코드처럼 **필드로 바로 받는 꼴은 순환 참조가 허용될 때만 뜬다**. Framework 는 기본으로 허용하고 Spring Boot 는 기본으로 허용하지 않는다. Boot 4.2.1 로 띄우자 같은 예외로 기동이 실패했고, `spring.main.allow-circular-references=true` 를 주거나 `ObjectProvider` 로 바꾸자 떴다(돌려 확인).
- **길 3 — `AopContext.currentProxy()`.** 지금 이 호출을 받은 프록시를 돌려준다. 기본으로는 꺼져 있다. Javadoc: "Spring's AOP framework does not expose proxies by default, as there is a performance cost in doing so". `@EnableAspectJAutoProxy(exposeProxy = true)` 로 켜야 하고, 켜지 않으면 `IllegalStateException` 이다.
- 켜도 **프록시를 거쳐 들어온 그 스레드 안에서만** 통한다. `CompletableFuture.supplyAsync` 로 다른 스레드에 넘긴 일에서 부르자 켠 상태에서도 위와 같은 예외였다(같은 실행의 다른 경우). 프록시를 스레드마다의 저장소에 두기 때문이다(`exposeProxy` 의 Javadoc: "exposed by the AOP framework as a ThreadLocal"). 문서는 길 3 을 "highly discouraged" 라고 적는다. 클래스가 "AOP 밑에서 돈다"는 사실을 알게 되고, 프록시 없이 `new` 로 만들면 그 메서드가 예외로 끝난다.
- 넷째 길은 프록시를 쓰지 않는 것이다. AspectJ 로 바이트코드에 직접 끼우면(컴파일 때 · 클래스를 올릴 때) 자기 호출에도 걸린다. 문서: "they apply advice within the bytecode instead of via a proxy". 빌드나 실행 옵션이 바뀌는 다른 방식이라 여기서는 돌리지 않았다(돌리지 않음).

### (7) 프록시가 보지 못하는 나머지 — 초기화 콜백 · 안에서 만든 메서드 참조 · 필드

```java
class Catalog {
    public int version = 1;                                    // 밖에서 직접 읽는 필드
    @PostConstruct void warmUp() { load(); }                   // 자기 초기화 콜백에서 부른다
    @Timed public String load() { version = 2; return "loaded from " + source; }
    public int version() { return version; }
    public Supplier<String> loaderFromInside() { return this::load; }       // 안에서 만든 메서드 참조
}
// Warmer: Catalog 을 주입받아 자기 @PostConstruct 에서 catalog.load() 를 부르는 다른 빈
```

```text
===== 명령: java e6.E6Outside 2>/dev/null =====
-- 기동
  Catalog.@PostConstruct 가 load() 를 부른다
  Warmer.@PostConstruct 가 catalog.load() 를 부른다
    [timing] load
-- 메서드 참조
  밖에서 만든 catalog::load 를 부른다
    [timing] load
  안에서 만든 this::load 를 부른다
-- 필드
  catalog.version()  = 2
  catalog.version    = 0
```

- **자기 초기화 콜백** — `Catalog` 의 `@PostConstruct` 가 부른 `load()` 에는 어드바이스가 돌지 않았다. 까닭이 둘 겹친다. 콜백은 프록시를 입히기 전의 객체에서 돌고(01번), 그 안의 호출은 자기 호출이다. 문서는 캐시와 트랜잭션에 같은 경고를 둔다: "the proxy must be fully initialized to provide the expected behavior, so you should not rely on this feature in your initialization code". `@Async` 쪽은 이렇게 적는다: "You can not use @Async in conjunction with lifecycle callbacks such as @PostConstruct".
- **다른 빈의 초기화 콜백** — `Warmer` 가 부른 `catalog.load()` 에는 돌았다. `Warmer` 가 주입받은 것은 이미 다 만들어진 프록시다. 문서가 `@Async` 에서 권하는 꼴이 이것이다 — "use a separate initializing Spring bean that then invokes the @Async annotated method on the target".
- **메서드 참조 · 람다** — 무엇을 붙잡았는가가 가른다. 밖에서 만든 `catalog::load` 는 프록시를 붙잡았고, 클래스 안에서 만든 `this::load` 는 진짜 객체를 붙잡았다. 안에서 만든 것은 누가 언제 부르든 프록시를 거치지 않는다. 자기 자신을 콜백이나 리스너로 **넘기는** 코드(`executor.submit(this::work)`)가 이 꼴이다.
- **필드** — 프록시의 필드를 밖에서 직접 읽으면 진짜 객체의 값이 아니다. `version()` 은 2 인데 `catalog.version` 은 0 이었다. CGLIB 프록시는 하위 클래스의 객체라서 같은 이름의 필드를 제 몫으로 갖고 있고, 그 객체는 생성자를 거치지 않고 만들어져(Objenesis — 문서 「Proxying Mechanisms」) 초기값 `1` 조차 들어 있지 않다. Spring AOP 는 필드에 끼어들지 않는다 — "Field interception is not implemented". 빈의 상태는 메서드로만 읽는다.
- `final` 메서드의 본문이 이 텅 빈 프록시 객체에서 돌아 `NullPointerException` 이 나는 경우와 `final` 클래스의 기동 실패는 [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) 의 실험 C3 · D 에 있다.

### (8) 프록시의 종류 — 인터페이스로 만드느냐 하위 클래스로 만드느냐

```java
interface Pricing { int quote(String item); }
class PricingService implements Pricing { @Audited public int quote(String item) { … } }
class StockService { @Audited public int count(String item) { … } }         // 인터페이스가 없다
class AsyncMailer implements Mailer { @Async public CompletableFuture<String> send() { … } }   // @Async 만 걸린다
@Bean @Proxyable(ProxyType.TARGET_CLASS) TaxService taxService() { … }      // TaxService implements Pricing
@Bean @Proxyable(ProxyType.INTERFACES)   FeeService feeService() { … }      // FeeService implements Pricing
```

```text
===== 명령: java e7.E7Kind 2>/dev/null =====
-- @EnableAspectJAutoProxy (기본값)
  pricingService  JDK 동적 프록시         $Proxy21
  stockService    CGLIB 하위 클래스       StockService$$SpringCGLIB$$0
  taxService      CGLIB 하위 클래스       TaxService$$SpringCGLIB$$0
  feeService      JDK 동적 프록시         $Proxy21
  asyncMailer     JDK 동적 프록시         $Proxy24
  pricingService instanceof Pricing: true · instanceof PricingService: false
  getBean(PricingService.class) → NoSuchBeanDefinitionException
-- @EnableAspectJAutoProxy(proxyTargetClass = true)
  pricingService  CGLIB 하위 클래스       PricingService$$SpringCGLIB$$0
  stockService    CGLIB 하위 클래스       StockService$$SpringCGLIB$$0
  taxService      CGLIB 하위 클래스       TaxService$$SpringCGLIB$$0
  feeService      JDK 동적 프록시         $Proxy21
  asyncMailer     CGLIB 하위 클래스       AsyncMailer$$SpringCGLIB$$0
  pricingService instanceof Pricing: true · instanceof PricingService: true
  getBean(PricingService.class) → 찾았다
```

- 두 종류의 구조와 한계는 [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) 2절이 다뤘다. 여기서는 **쓰는 쪽에 보이는 차이**만 본다. Spring Framework 의 기본값은 문서대로다. "If the target object to be proxied implements at least one interface, a JDK dynamic proxy is used … If the target object does not implement any interfaces, a CGLIB proxy is created"(「Proxying Mechanisms」).
- **문서와 이 판이 어긋난 곳** — 자동 프록시는 인터페이스가 있다고 다 JDK 프록시로 만들지 않는다. `InitializingBean` · `AutoCloseable` · `Serializable` 가운데 하나만 구현한 빈은 저마다 하위 클래스 프록시가 됐고, `Runnable` 을 구현한 빈은 JDK 프록시가 됐다(돌려 확인). 컨테이너의 콜백 인터페이스와 메서드가 없는 인터페이스는 세지 않기 때문이다(`ProxyProcessorSupport.evaluateProxyInterfaces` 의 소스).
- JDK 프록시는 인터페이스만 구현한다. 그래서 `pricingService` 는 `Pricing` 이지만 **`PricingService` 가 아니다**. 구현 클래스 타입으로 찾으면 그런 빈이 없다고 하고, 다른 `@Bean` 메서드가 인자로 구현 클래스 타입을 받게 하자 기동이 `BeanNotOfRequiredTypeException` 으로 실패했다(돌려 확인). 인터페이스에 없는 메서드는 그 프록시로 부를 길이 없다.
- `proxyTargetClass = true` 는 모두 하위 클래스로 만든다. 구현 클래스 타입으로도 찾아지고, `public` 이 아닌 메서드도 걸린다. 문서: "With CGLIB, public and protected method calls on the proxy are intercepted (and even package-visible methods, if necessary)". `protected` 와 패키지 전용 메서드에 어드바이스가 돌았다(돌려 확인). `private` 은 덮어쓸 수 없어 걸리지 않는다.
- 이 설정은 **애플리케이션 하나에 하나**다. `@EnableAspectJAutoProxy` 에만 `true` 를 줬는데 `@Async` 만 걸린 `asyncMailer` 도 하위 클래스가 됐다. 문서: "These are collapsed into a single unified auto-proxy creator too, effectively applying the strongest proxy settings at runtime. As of 7.0, this applies to individual proxy processors as well, for example @EnableAsync".
- 빈 하나만 바꾸려면 7.0 에 들어온 `@Proxyable` 을 쓴다. `@Bean` 메서드나 `@Component` 클래스에 달고, 전체 기본값을 이긴다(`taxService` · `feeService`). `@Bean` 으로 등록한 빈의 **클래스**에 달아 둔 것은 읽히지 않았고, 스캔된 `@Component` 클래스에 단 것은 읽혔다(돌려 확인).
- **Spring Boot 는 기본값이 거꾸로다.** Boot 문서: "By default, Spring Boot's auto-configuration configures Spring AOP to use CGLib proxies. To use JDK proxies instead, set spring.aop.proxy-target-class to false". 클래스패스에 AspectJ 가 있으면 `@EnableAspectJAutoProxy` 를 적지 않아도 켜진다(같은 문서). Boot 4.2.1 로 띄워 둘 다 확인했고, `@EnableAspectJAutoProxy` 를 속성 없이 함께 적어도 하위 클래스 프록시였다(돌려 확인). Framework 문서도 이 차이를 적는다: "The global default proxy type may differ between setups". 그래서 같은 코드가 Boot 에서는 뜨고 Boot 없는 테스트 설정에서는 "그런 빈이 없다"로 깨질 수 있다. 어느 쪽에서도 맞으려면 **인터페이스 타입으로 받는다**.

## 문법 — 형태와 규칙

| 하려는 일 | 쓰는 것 | 규칙 |
|---|---|---|
| 자동 프록시를 켠다 | `@EnableAspectJAutoProxy` | `aspectjweaver` 가 클래스패스에 있어야 한다. Boot 는 스스로 켠다 |
| 애스펙트를 적는다 | `@Aspect` + `@Component`(또는 `@Bean`) | `@Aspect` 만으로는 빈이 아니다 |
| 메서드를 고른다 | `execution(…)` · `within(…)` · `@annotation(…)` · `bean(…)` · `args(…)` | `&&` `\|\|` `!` 로 잇는다. `execution` 의 인자는 선언, `args` 는 실행 때의 값 |
| 앞뒤에 찍기만 한다 | `@Before` · `@AfterReturning` · `@AfterThrowing` · `@After` | 돌려줄 값에 손대지 않는다 |
| 감싼다 | `@Around` + `ProceedingJoinPoint` | `Object` 를 돌려주고 `proceed()` 의 값을 돌려준다 |
| 같은 클래스 안에서 걸리게 한다 | 빈을 나눈다 › 자기 주입(`ObjectProvider` · `@Lazy` · 필드) › `AopContext.currentProxy()` | 필드로 바로 받는 자기 주입은 Boot 의 기본값에서 뜨지 않는다. 셋째는 `exposeProxy = true` 가 있어야 하고 같은 스레드에서만 |
| 프록시의 종류를 고른다 | `proxyTargetClass = true`(전체) · `@Proxyable`(빈 하나) | 전체 설정은 애플리케이션에 하나로 합쳐진다 |

## 어디서 틀리나

### 1. ★ 같은 클래스의 메서드에 애너테이션을 달고 안에서 부른다

- 오류가 없다. `@Async` 는 부른 스레드에서 돌고, `@Cacheable` 은 매번 본문을 돌리고, 내 애스펙트는 찍히지 않는다((5)절). 그 메서드를 다른 빈으로 옮긴다. 안 되면 자기 주입((6)절).

### 2. 포인트컷을 잘못 적었는데 기동이 성공한다

- 클래스 이름의 오타 · 빠진 괄호 · 받지 않는 지시자 모두 조용히 "맞는 것이 없음"이 된다((2)절). 애스펙트가 꺼진 채로 배포된다. 어드바이스가 실제로 돌았는지 보는 테스트를 둔다.

### 3. ★ `@Around` 를 `void` 로 적는다

- 객체를 돌려주는 메서드는 `null` 을 돌려주고, `int` 같은 기본형을 돌려주는 메서드는 부를 때 `AopInvocationException` 이다((4)절). 기동과 `void` 메서드의 테스트는 통과한다. `Object` 를 돌려주고 `return joinPoint.proceed();` 로 끝낸다.

### 4. 구현 클래스 타입으로 주입받는다

- Spring Boot 에서는 뜨던 것이 Framework 의 기본값에서는 `NoSuchBeanDefinitionException` 이나 `BeanNotOfRequiredTypeException` 으로 기동이 실패한다((8)절). 애스펙트를 하나 더했을 뿐인데 다른 빈의 주입이 깨진다. 인터페이스 타입으로 받는다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 애스펙트가 걸리는 빈은 프록시로 바뀌고, 애스펙트 자신은 프록시가 되지 않는다 · `@Aspect` 만으로는 스캔되지 않는다 | 문서의 보장 | 「Enabling @AspectJ Support」 · 「Declaring an Aspect」 |
| 끼울 수 있는 자리는 빈의 메서드 실행뿐이다 | 문서의 보장 | 「Declaring a Pointcut」 |
| 받지 않는 지시자 · 읽지 못한 식 | **문서와 구현이 다르다** | 문서는 `IllegalArgumentException`. 이 판은 DEBUG 로 적고 맞지 않음으로 넘긴다(`AspectJExpressionPointcut.matches`) |
| 인터페이스의 메서드에만 단 애너테이션은 `@annotation` 에 맞지 않는다 | 이 PC의 관찰 | (2)절의 넷째 · 다섯째 경우 |
| 콜백 인터페이스만 구현한 빈은 하위 클래스 프록시가 된다 | **문서와 구현이 다르다** | 문서는 인터페이스가 하나라도 있으면 JDK 프록시. 이 판은 `ProxyProcessorSupport` 가 콜백 · 메서드 없는 인터페이스를 세지 않는다 |
| 한 애스펙트 안의 차례는 `@Around` · `@Before` · `@After` · `@AfterReturning` · `@AfterThrowing` 이고 `@After` 는 `@AfterReturning` · `@AfterThrowing` 보다 나중에 돈다 | 문서의 보장 | 「Advice Ordering」 |
| `void` 인 `@Around` 는 호출한 쪽에 `null` 을 돌려준다(기본형을 돌려주는 메서드가 그때 `AopInvocationException` 으로 끝나는 것은 이 PC의 관찰) | 문서의 보장 | 「Around Advice」 |
| 자기 호출에는 어드바이스가 걸리지 않는다(`@Async` · `@Cacheable` · `@Transactional` 포함) | 문서의 보장 | 「Understanding AOP Proxies」 와 각 애너테이션의 문서 |
| `AopContext.currentProxy()` 는 `exposeProxy` 를 켜야 하고 스레드마다의 저장소에 있다 | 문서의 보장 | `AopContext` · `@EnableAspectJAutoProxy` 의 Javadoc |
| 인터페이스가 있으면 JDK 프록시, 없으면 CGLIB · 전체 설정은 하나로 합쳐진다 · `@Proxyable` 이 빈 하나를 바꾼다 | 문서의 보장 | 「Proxying Mechanisms」 |
| CGLIB 프록시의 필드를 밖에서 읽으면 `0` 이다 | 이 PC의 관찰 | (7)절. 문서는 프록시 객체가 Objenesis 로 만들어진다는 것까지 적는다 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 쓰지 않는다 |
|---|---|---|
| 여러 서비스에 똑같이 들어가는 일(시간 재기 · 감사 기록) | 애스펙트 + 내 애너테이션을 보는 포인트컷 | 메서드마다 같은 줄을 적기 |
| 한 메서드에만 있는 일 | 그 메서드 안에 적는다 | 애스펙트 |
| 업무 규칙(할인 · 검증) | 코드에 보이게 적는다 | 애스펙트 — 읽는 이가 그 규칙을 찾지 못한다 |
| 같은 클래스 안의 호출에도 걸려야 한다 | 빈을 나눈다 | `AopContext.currentProxy()` |
| 빈이 아닌 객체(도메인 객체 · `new` 로 만든 것)에 끼우기 | AspectJ 로 바이트코드에 끼우기 | Spring AOP — 빈의 메서드만 본다 |

## 핵심 문장

- 애스펙트를 켜면 포인트컷에 맞는 메서드를 가진 빈이 **프록시로 바뀌어** 등록된다. 다른 빈이 주입받는 것은 프록시이고, 어드바이스는 프록시를 거친 호출 가운데 포인트컷에 맞는 것에만 돈다.
- 포인트컷은 빈의 메서드 실행만 고른다. 잘못 적은 식은 오류가 아니라 **조용한 "맞지 않음"**이다.
- 한 애스펙트 안에서는 `@Around` 가 가장 바깥이고, 그 안에서 `@After` 가 `finally` 처럼 `@AfterReturning` · `@AfterThrowing` 보다 나중이다. `@Around` 는 돌려줄 값을 책임지므로 `Object` 를 돌려주고 `proceed()` 의 값을 넘긴다.
- 같은 객체 안에서 부른 호출은 프록시를 거치지 않는다. `@Async` · `@Cacheable` · `@Transactional` 도 그렇고, 오류는 없다. 고치는 차례는 빈을 나눈다 › 자기 주입 › `AopContext.currentProxy()` 다. 초기화 콜백 · 안에서 만든 메서드 참조 · 필드도 프록시 밖이다.
- Framework 의 기본값은 인터페이스가 있으면 JDK 프록시, Spring Boot 의 기본값은 하위 클래스다. 인터페이스 타입으로 받으면 어느 쪽에서도 맞다.

## 관련 자료

- [`../README.md`](../README.md) — Spring 주제 목록(이 주제는 03번) · [01번 빈의 수명과 범위](../01-bean-lifecycle-and-scopes/2-summary.md)(프록시가 입혀지는 때) · [02번 설정과 조건부 빈](../02-configuration-and-conditional-beans/2-summary.md)(`@Configuration` 을 감싸는 하위 클래스)
- [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) — 프록시의 원리, 두 종류의 구조, `final` 의 한계, 애스펙트 사이의 차례 · [`cs/database/24`](../../../cs/database/24-transaction-boundaries-in-app-code/2-summary.md) — 자기 호출로 트랜잭션이 빠지는 경우
- [`opensource/spring-framework` 의 AOP 프록시](../../../opensource/spring-framework/architecture/aop-proxy/README.md) — 프록시를 만들고 호출을 넘기는 길을 소스로 · [`issue/java/spring/framework-default-contracts`](../../../issue/java/spring/framework-default-contracts/2-summary.md) — 자기 호출로 캐시와 트랜잭션이 빠진 사례 · [`java/syntax/58`](../../java/syntax/58-reflection/2-summary.md) — 리플렉션
- Spring Framework 참조 문서(7.1.1) — [AOP Concepts](https://docs.spring.io/spring-framework/reference/core/aop/introduction-defn.html) · [Spring AOP Capabilities and Goals](https://docs.spring.io/spring-framework/reference/core/aop/introduction-spring-defn.html) · [Enabling @AspectJ Support](https://docs.spring.io/spring-framework/reference/core/aop/ataspectj/aspectj-support.html) · [Declaring an Aspect](https://docs.spring.io/spring-framework/reference/core/aop/ataspectj/at-aspectj.html) · [Declaring a Pointcut](https://docs.spring.io/spring-framework/reference/core/aop/ataspectj/pointcuts.html) · [Declaring Advice](https://docs.spring.io/spring-framework/reference/core/aop/ataspectj/advice.html) · [Proxying Mechanisms](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html) · [Using @Autowired(Self Injection)](https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/autowired.html) · [Task Execution and Scheduling](https://docs.spring.io/spring-framework/reference/integration/scheduling.html) · [Declarative Annotation-based Caching](https://docs.spring.io/spring-framework/reference/integration/cache/annotations.html) · [Using @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html)
- Javadoc — [`@EnableAspectJAutoProxy`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/EnableAspectJAutoProxy.html) · [`AopContext`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/aop/framework/AopContext.html) · [`@Proxyable`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Proxyable.html) · [`AopUtils`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/aop/support/AopUtils.html) · 소스(태그 `v7.1.1`) — [`AspectJExpressionPointcut`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-aop/src/main/java/org/springframework/aop/aspectj/AspectJExpressionPointcut.java) · [`DefaultAopProxyFactory`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-aop/src/main/java/org/springframework/aop/framework/DefaultAopProxyFactory.java) · [`AopContext`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-aop/src/main/java/org/springframework/aop/framework/AopContext.java) · [`ProxyProcessorSupport`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-aop/src/main/java/org/springframework/aop/framework/ProxyProcessorSupport.java)
- Spring Boot(태그 `v4.2.1`) — 참조 문서 원본 [`aop.adoc`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/src/docs/antora/modules/reference/pages/features/aop.adoc) · [`AopAutoConfiguration`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/core/spring-boot-autoconfigure/src/main/java/org/springframework/boot/autoconfigure/aop/AopAutoConfiguration.java) · [`ApplicationProperties`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/core/spring-boot/src/main/java/org/springframework/boot/ApplicationProperties.java)

## 용어 풀이

- **애스펙트(aspect)** — 여러 클래스에 걸친 일을 한곳에 모은 단위. Spring 에서는 `@Aspect` 를 단 클래스다.
- **어드바이스(advice)** — 끼워 넣는 동작. `@Before` · `@Around` 같은 애너테이션이 붙은 메서드다.
- **포인트컷(pointcut)** — 어드바이스를 어느 메서드 실행에 끼울지 고르는 식.
- **자동 프록시(auto-proxying)** — 컨테이너가 애스펙트에 걸리는 빈을 찾아 스스로 프록시로 바꾸는 것.

## 더 들어가면

- 포인트컷의 `this(타입)` 은 프록시가, `target(타입)` 은 진짜 객체가 그 타입인가를 본다. 문서: "Spring AOP is a proxy-based system and differentiates between the proxy object itself (which is bound to this) and the target object behind the proxy (which is bound to target)". 구현 클래스를 적은 `this(PricingService)` 는 JDK 프록시에서는 맞지 않았고 하위 클래스 프록시에서는 맞았다. `target(PricingService)` 는 둘 다에서 맞았다(돌려 확인).
- Spring Boot 4.2.1 의 `AopAutoConfiguration` 은 `spring.aop.proxy-target-class` 가 없을 때도 하위 클래스 쪽 설정을 고른다(`matchIfMissing = true`). AspectJ 가 클래스패스에 없어도 자동 프록시를 하위 클래스로 만들게 하는 설정이 따로 있다(소스. 이 경우는 돌리지 않음).

## 실행 환경

**기준 소스** — Spring Framework 참조 문서 7.1.1(쪽의 `version` 이 7.1.1 인 것을 확인했다)의 위 「관련 자료」 열한 쪽, Javadoc 의 `@EnableAspectJAutoProxy` · `AopContext` · `@Proxyable` · `AopUtils`, 태그 `v7.1.1` 의 소스 파일 넷(`AspectJExpressionPointcut` · `DefaultAopProxyFactory` · `AopContext` · `ProxyProcessorSupport`), Spring Boot 태그 `v4.2.1` 의 참조 문서 원본 `aop.adoc` 와 소스 `AopAutoConfiguration` · `ApplicationProperties`(순환 참조를 허용하는가의 기본값). 같은 날 Maven Central 의 최신 판은 `spring-aop` 7.1.1 · `aspectjweaver` 1.9.27 이었다.\
**실행 검증** — 출력은 전부 「이 판」에서 실제로 돌려 받은 것이다. 출력의 글자는 고치지 않았다. 다만 한 실행의 일부만 실은 곳이 있고 명령 줄에 그렇게 적었다 — (1)절은 첫 실행만(머리 줄 `-- @EnableAspectJAutoProxy 가 있다` 를 뺐다), (2)절의 둘째 출력은 앞의 세 경우만, (3)절은 둘째 호출만, (4)절은 첫 실행만(머리 줄을 명령 줄로 옮겼다), (6)절은 길 1 ~ 길 3 의 줄만 실었다. 실지 않은 부분의 결과는 그 절의 글에 적었다. 소스는 그 절이 쓰는 줄만 옮겼다(`…` 는 줄인 자리다). "돌려 확인"이라 적은 것은 출력을 싣지 않고 결과만 적은 실행이다. "돌리지 않음"이라 적은 것(AspectJ 로 바이트코드에 끼우기 · AspectJ 가 없을 때의 Boot 설정)은 문서나 소스의 문장만 옮겼다.\
**판** — 구현 층과 관찰 층에 넣은 것(「구현 세부사항 대 언어 보장」의 표)은 7.1.1 에서 본 것이다. 다른 판에서는 다시 확인한다.
