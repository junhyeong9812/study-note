# spring/01 — 빈의 수명과 범위 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 주제는 Spring 갈래의 들머리다. 애너테이션을 읽는 법([`java/syntax/16`](../../java/syntax/16-annotations/2-summary.md))과 리플렉션([`java/syntax/58`](../../java/syntax/58-reflection/2-summary.md))에서 이어진다. 그 둘이 "표시를 달고 실행 중에 읽는다"까지 왔다면, 여기는 **그 표시를 읽은 컨테이너가 내 객체를 언제 만들고 언제 치우는가**다.
왜 컨테이너가 객체를 만드는가(의존성 주입 · 제어의 역전)는 [`cs/software-design/25`](../../../cs/software-design/25-dependency-injection-and-composition-root/2-summary.md) 와 [`32`](../../../cs/software-design/32-inversion-of-control-and-framework-flow/2-summary.md) 가 다뤘다. 여기는 쓰는 법이다. 빈을 무엇으로 등록하고 조건에 따라 고르는가는 02번 주제로, 초기화 뒤에 입히는 프록시는 03번 주제로 넘어간다([목록](../README.md)).

Spring 은 참조 문서와 소스가 따로 있다. 그래서 이 갈래의 사실은 아래 세 층 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **문서의 보장** | Spring Framework 참조 문서와 Javadoc 이 적은 것. 판이 올라가도 지켜지는 약속이다 | 문서 원문 인용 |
| **구현(이 판)** | 문서에는 없고 이 판의 소스가 그렇게 하는 것 | 소스의 자리 + 실행 출력 |
| **이 PC의 관찰** | 이 JDK · 이 설정에서 이번에 본 것 | 실행 출력 |

이 글에는 관찰로만 남은 사실이 없다. 실험에서 본 것은 모두 문서의 문장이나 소스의 자리를 함께 댈 수 있었다.

## 이 판

```text
Spring Framework 7.1.1 (spring-context · spring-beans · spring-core · spring-aop · spring-expression)
jakarta.annotation-api 3.0.0
openjdk version "21.0.5" 2024-10-15 LTS (Temurin-21.0.5+11)
Ubuntu 24.04.5 LTS
```

Spring Boot 없이 `AnnotationConfigApplicationContext` 를 `main` 에서 직접 만들었다. 컨테이너가 하는 일만 보려는 것이다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 초기화 콜백 셋의 차례 · 소멸 콜백 셋의 차례 | 달라지지 않음 | 문서가 차례를 적었다 |
| 싱글턴이 만들어지는 때(컨텍스트가 뜰 때) | 달라지지 않음 | 문서가 기본값으로 적었다 |
| 서로 기대지 않는 빈끼리의 생성 차례 | **설정에 따라 다르다** | 등록한 차례를 따른다. 약속이 아니다 |
| 프록시 클래스의 이름(`$$SpringCGLIB$$0`) | 판마다 다를 수 있다 | 구현이 붙이는 이름이다 |

출력은 표준 출력만 실었다(`2>/dev/null`). 표준 오류에는 Spring 의 경고 로그가 찍힌다.

## 한눈에 — 쉽게 말하면

**컨테이너는 식당의 주방장이다 — 조리법(빈 정의)을 보고 요리를 만들어 내놓고, 문을 닫을 때 제 손으로 치운다. 다만 포장해 내보낸 것(프로토타입)은 치우지 않는다.**

| 비유 | 실체 |
|---|---|
| 조리법 | 빈 정의 — `@Component` · `@Bean` 이 남기는 "이 객체를 이렇게 만들어라" |
| 개점 전에 미리 차려 두는 상 | 싱글턴 — 컨텍스트가 뜰 때 하나 만들어 계속 쓴다 |
| 주문마다 새로 만드는 포장 음식 | 프로토타입 — 달라고 할 때마다 새로 만들어 건네고 잊는다 |
| 상에 올리기 직전의 간 보기 | 초기화 콜백(`@PostConstruct`) |
| 폐점 때의 설거지 | 소멸 콜백(`@PreDestroy`) — `close()` 가 불려야 돈다 |

```text
 컨텍스트가 뜬다(refresh)                                  컨텍스트가 닫힌다(close)
   │                                                          │
   ▼                                                          ▼
 생성자 ─▶ 주입 ─▶ Aware ─▶ @PostConstruct ─▶ afterPropertiesSet ─▶ init 메서드 ─▶ (프록시) ─▶ 쓰임
                                                              @PreDestroy ─▶ destroy() ─▶ destroy 메서드
```

> **빈(bean)** — 컨테이너가 만들고 이어 주고 치우는 객체.\
> 예: `@Component` 를 단 `OrderService` 의 객체 하나.

> **범위(scope)** — 빈 정의 하나에서 객체가 몇 개, 얼마 동안 나오는가.\
> 예: 싱글턴이면 컨테이너에 하나, 프로토타입이면 달라고 할 때마다 하나.

## 이 주제가 답하려는 질문

1. 빈 하나가 만들어져 쓰이기까지 **어떤 차례로 무엇이 불리는가** — 내 코드는 어느 단에 넣어야 하는가.
2. 컨텍스트가 닫힐 때 **무엇이 어떤 차례로 치워지고**, 치워지지 않는 것은 무엇인가.
3. 범위가 다른 빈을 서로 주입하면 **객체가 몇 개 생기는가**.

## 동작 방식

### (1) ★ 빈 하나가 쓸 수 있게 되기까지 — 생성자 · 주입 · 초기화 콜백

```java
static class Mailer implements BeanNameAware, InitializingBean, DisposableBean, SmartInitializingSingleton {
    private Clock clock;
    Mailer() { System.out.println(" 1 생성자                      clock=" + clock); }
    @Autowired void setClock(Clock clock) { this.clock = clock; System.out.println(" 2 세터 주입"); }
    @Override public void setBeanName(String name) { System.out.println(" 3 setBeanName(" + name + ")"); }
    @PostConstruct void postConstruct() { System.out.println(" 5 @PostConstruct              clock=" + (clock != null ? "있음" : "null")); }
    @Override public void afterPropertiesSet() { System.out.println(" 6 afterPropertiesSet"); }
    void customInit() { System.out.println(" 7 initMethod"); }
    // … 9 ~ 13 은 (5)절
}
// 설정: @Bean(initMethod = "customInit", destroyMethod = "customDestroy") Mailer mailer()
// 4 와 8 은 따로 등록한 BeanPostProcessor 가 찍는다
```

```text
===== 명령: java E1Order 2>/dev/null (앞 절반) =====
 1 생성자                      clock=null
 2 세터 주입
 3 setBeanName(mailer)
 4 BeanPostProcessor — before
 5 @PostConstruct              clock=있음
 6 afterPropertiesSet
 7 initMethod
 8 BeanPostProcessor — after
 9 afterSingletonsInstantiated
10 ContextRefreshedEvent
-- refresh 끝, close 부름
```

- 생성자가 돌 때 세터 · 필드로 받는 의존은 **아직 없다**(1번 줄의 `null`). 주입은 객체가 만들어진 뒤의 일이다. 생성자 인자로 받으면 이 틈이 없다.
- 초기화 콜백은 "필요한 것을 다 받은 직후"에 불린다. 문서의 문장: "a configured initialization callback is called immediately after a bean is supplied with all dependencies"(참조 문서 「Customizing the Nature of a Bean」).
- 콜백을 거는 길이 셋이고 차례가 정해져 있다 — `@PostConstruct` → `InitializingBean.afterPropertiesSet()` → `initMethod`(같은 문서 「Combining Lifecycle Mechanisms」). 같은 메서드를 두 길로 걸면 한 번만 불린다.
- 문서가 권하는 것은 `@PostConstruct` 다. `InitializingBean` 은 "unnecessarily couples the code to Spring" 이라 권하지 않는다고 적는다. 남의 클래스라 애너테이션을 달 수 없으면 `@Bean(initMethod = …)` 을 쓴다.
- `BeanPostProcessor`(빈 후처리기)는 **모든 빈의 초기화 앞뒤에 끼어드는 확장점**이다. `@PostConstruct` 를 부르는 것도 Spring 이 등록해 둔 후처리기다(그 호출 스택은 [`cs/software-design/32`](../../../cs/software-design/32-inversion-of-control-and-framework-flow/2-summary.md) 의 실험). 차례의 전체 목록은 `BeanFactory` 의 Javadoc 에 있다.
- 9 · 10 은 이 빈 하나가 아니라 **싱글턴 전부가 만들어진 뒤**에 온다. 「어디서 틀리나」 2번에서 쓴다.

### (2) 초기화 콜백은 프록시를 입히기 전의 객체에서 돈다

```java
static class PlainGreeter implements Greeter {
    @PostConstruct void warmUp() {
        System.out.println("@PostConstruct 안의 this     : " + getClass().getSimpleName());
        System.out.println("@PostConstruct 안에서 greet(): " + greet());
    }
    @Override public String greet() { return "hello"; }
}
// 후처리기: postProcessAfterInitialization 에서 Greeter 를 "[감쌈] " 을 붙이는 대리 객체로 바꿔 돌려준다
```

```text
===== 명령: java E2Raw 2>/dev/null =====
@PostConstruct 안의 this     : PlainGreeter
@PostConstruct 안에서 greet(): hello
getBean 이 준 것이 PlainGreeter 인가: false
getBean 이 준 것의 greet()   : [감쌈] hello
```

- 후처리기는 초기화가 끝난 빈을 **다른 객체로 바꿔 돌려줄 수 있다**. 문서: "A bean post-processor typically checks for callback interfaces, or it may wrap a bean with a proxy"(「Container Extension Points」). 컨테이너는 돌려받은 것을 빈으로 내준다.
- 그래서 `@PostConstruct` 안의 `greet()` 에는 `[감쌈]` 이 붙지 않았다. 그때는 감싸기 전이다. 문서: "the initialization callback is called on the raw bean reference, which means that AOP interceptors and so forth are not yet applied to the bean".
- 트랜잭션 · 캐시처럼 프록시로 붙는 기능을 초기화 콜백 안에서 기대하면 안 되는 까닭이 이것이다. 프록시가 어떻게 만들어지는가는 03번 주제다.

### (3) 싱글턴은 컨텍스트가 뜰 때 만들어진다 — `@Lazy` 와 프로토타입

```java
@Bean Part eager() { return new Part("eager (싱글턴)"); }
@Bean @Lazy Part lazy() { return new Part("lazy (싱글턴 + @Lazy)"); }
@Bean @Scope("prototype") Part proto() { return new Part("proto (프로토타입)"); }
@Bean @Lazy NeededPart needed() { return new NeededPart(); }
@Bean Holder holder(NeededPart needed) { return new Holder(needed); }
```

```text
===== 명령: java E3Eager 2>/dev/null =====
-- 컨텍스트를 만든다
  생성: eager (싱글턴)
  생성: needed (싱글턴 + @Lazy, holder 가 받는다)
  생성: holder (싱글턴)
-- 만들기 끝. getBean("lazy") 두 번
  생성: lazy (싱글턴 + @Lazy)
  같은 객체인가: true
-- getBean("proto") 두 번
  생성: proto (프로토타입)
  생성: proto (프로토타입)
  같은 객체인가: false
-- getBean("eager") 두 번
  같은 객체인가: true
```

- 싱글턴은 아무도 달라고 하지 않아도 컨텍스트가 뜰 때 만들어진다. 문서는 까닭을 적는다 — "errors in the configuration or surrounding environment are discovered immediately, as opposed to hours or even days later"(「Lazy-initialized Beans」). 잘못된 설정을 기동 때 잡으려는 것이다.
- `@Lazy` 는 처음 달라고 할 때까지 미룬다. 하지만 `@Lazy` 가 아닌 싱글턴이 그것을 받으면 **기동 때 만들어진다**(`needed`). 받는 쪽을 만들려면 있어야 하기 때문이다. 받는 자리(생성자 인자 · 필드)에도 `@Lazy` 를 붙이면 진짜 객체 대신 처음 쓸 때 찾는 프록시가 들어가 미뤄진다(`@Lazy` 의 Javadoc).
- 프로토타입은 기동 때 만들지 않고, 달라고 할 때마다 새로 만든다.

### (4) 초기화가 실패하면 컨텍스트가 뜨지 않는다

```text
===== 명령: java E6Fail 2>/dev/null =====
  first  @PostConstruct
  second @PostConstruct — 설정 검사에서 던진다
  first  @PreDestroy
예외: BeanCreationException
뿌리: IllegalStateException: endpoint 가 비어 있다
```

- 빈 셋(`first` · `second` · `third`) 가운데 둘째의 `@PostConstruct` 가 예외를 던졌다. 컨텍스트의 생성자가 `BeanCreationException` 을 던지고, `third` 는 만들어지지 않았다.
- 이미 만들어진 `first` 는 **소멸 콜백을 받았다**. 문서의 약속이다 — `ConfigurableApplicationContext.refresh()` 의 Javadoc 이 "it should destroy already created singletons if it fails, to avoid dangling resources" 라고 적는다. 이 판의 `AbstractApplicationContext.refresh()` 는 실패하면 `destroyBeans()` 를 불러 그렇게 한다. 초기화를 마치지 못한 `second` 의 소멸 콜백은 불리지 않았다.
- 그래서 초기화 콜백은 **설정을 검사해 일찍 실패하는 자리**로 쓰기 좋다. 문서도 이 메서드의 쓰임을 "validating the configuration state and possibly preparing some data structures" 로 좁힌다.

### (5) ★ 소멸 콜백 — 쓰는 쪽부터 치우고, `close` 가 불려야 돈다

```text
===== 명령: java E1Order 2>/dev/null (뒤 절반) =====
-- refresh 끝, close 부름
11 @PreDestroy
12 DisposableBean.destroy
13 destroyMethod
-- close 끝
```

소멸도 길이 셋이고 차례가 같다 — `@PreDestroy` → `DisposableBean.destroy()` → `destroyMethod`(「Combining Lifecycle Mechanisms」).

```java
// 일부러 쓰는 쪽을 먼저 적었다
@Bean Service service(Repository repository) { return new Service(repository); }
@Bean Repository repository(Pool pool) { return new Repository(pool); }
@Bean Pool pool() { return new Pool(); }
```

```text
===== 명령: java E5Destroy 2>/dev/null =====
  생성 pool
  생성 repository (pool 을 받는다)
  생성 service (repository 를 받는다)
-- close 부름
  소멸 service
  소멸 repository
  소멸 pool
```

- 만드는 차례는 적은 차례가 아니라 **기대는 차례**다. `service` 를 만들려면 `repository` 가, 그것을 만들려면 `pool` 이 먼저 있어야 한다.
- 치우는 차례는 그 거꾸로다 — 쓰는 쪽(`service`)이 먼저, 쓰이는 쪽(`pool`)이 나중이다. `service` 의 `@PreDestroy` 안에서 `repository` 를 아직 쓸 수 있다는 뜻이다.
- 주입으로 이어지지 않은 둘의 차례를 정해야 하면 `@DependsOn` 을 쓴다. 문서: "Dependent beans that define a depends-on relationship with a given bean are destroyed first"(「Using depends-on」). 이 판의 소스는 소멸 콜백이 있는 싱글턴을 만들어진 차례의 거꾸로 돈다(`DefaultSingletonBeanRegistry.destroySingletons`). 서로 기대지 않는 빈 셋을 `a` · `b` · `c` 차례로 만들게 하고 닫자 `c` · `b` · `a` 로 치워졌다. 이 차례는 문서에 없는 구현 층이다.

```text
===== 명령: java E7Hook 2>/dev/null =====
main 끝 (close 를 부르지 않는다)
===== 명령: java E7Hook hook 2>/dev/null =====
registerShutdownHook 을 불렀다
main 끝 (close 를 부르지 않는다)
  @PreDestroy — 버퍼를 비운다
```

- 소멸 콜백은 **컨텍스트가 닫힐 때** 돈다. `close()` 를 부르지 않고 `main` 이 끝나면 돌지 않는다(첫 실행).
- 웹이 아닌 프로그램에서는 `registerShutdownHook()` 으로 JVM 이 끝날 때 닫히게 건다(문서 「Shutting Down the Spring IoC Container Gracefully in Non-Web Applications」). Spring Boot 는 이것을 대신 한다 — "Each SpringApplication registers a shutdown hook with the JVM"(Spring Boot 참조 문서 「Application Exit」. 돌리지 않음).
- 셧다운 훅은 JVM 의 종료 절차가 시작될 때 돈다 — 마지막 스레드가 끝나거나 `System.exit` 이 불리거나 운영체제의 시그널을 받았을 때다. `Runtime.halt` 는 그 절차를 거치지 않는다(JDK 21 `Runtime` 의 Javadoc). 어떤 시그널이 프로세스에 잡힐 틈을 주지 않는가는 [`cs/os/06`](../../../cs/os/06-signals/2-summary.md) 에 있다.

### (6) `@Bean` 은 `close()` 를 찾아 부른다 — 소멸 메서드 추론

```java
static class PlainClient {                      // AutoCloseable 이 아니다
    public void close() { System.out.println("  close() 불림: " + label); }
}
@Component static class ScannedClient { public void close() { … } }                          // close() 만
@Component static class ScannedCloseable implements AutoCloseable { public void close() { … } }

@Bean PlainClient inferred() { return new PlainClient("@Bean + close()"); }
@Bean(destroyMethod = "") PlainClient optedOut() { return new PlainClient("@Bean(destroyMethod = \"\") + close()"); }
```

```text
===== 명령: java E9Infer 2>/dev/null =====
-- 빈 넷을 만들었다. close 부름
  close() 불림: @Bean + close()
  close() 불림: @Component + AutoCloseable
-- close 끝
```

- `@Bean` 메서드가 돌려준 객체에 `public` 인 `close()` 나 `shutdown()` 이 있으면 **아무것도 적지 않아도** 소멸 때 불린다. 문서: "beans defined with Java configuration that have a public close or shutdown method are automatically enlisted with a destruction callback"(「Using the @Bean Annotation」). 커넥션 풀 같은 남의 클래스가 알아서 닫히는 까닭이다.
- 끄려면 `@Bean(destroyMethod = "")` 이다. 문서는 JNDI 로 얻은 자원처럼 **수명을 밖에서 관리하는 것**에 끄기를 권하고, `DataSource` 라면 꼭 끄라고 적는다.
- `@Component` 로 등록한 클래스는 다르다. `close()` 라는 이름만으로는 불리지 않았고(`ScannedClient`), `AutoCloseable` 을 구현하면 불렸다. 이 판의 `DisposableBeanAdapter` 는 소멸 메서드 이름이 적혀 있지 않으면 메서드 이름이 아니라 타입(`AutoCloseable` · `ExecutorService`)을 본다. 문서에도 소멸 메서드 추론이 "automatically matches java.lang.AutoCloseable or java.io.Closeable implementations" 라는 문장이 있다(「Customizing the Nature of a Bean」). 다만 `@Component` 를 집어 말하지는 않아서, `@Component` 에서의 동작은 구현 층에 넣는다.

### (7) 범위 — 정의 하나에서 객체가 몇 개 나오나

| 범위 | 객체 하나가 사는 기간 | 쓰는 법 |
|---|---|---|
| `singleton`(기본값) | 컨테이너 하나에 하나 | 아무것도 적지 않는다 |
| `prototype` | 달라고 할 때마다 새로 | `@Scope("prototype")` |
| `request` | HTTP 요청 하나 | `@RequestScope` |
| `session` | HTTP 세션 하나 | `@SessionScope` |
| `application` | `ServletContext` 하나 | `@ApplicationScope` |
| `websocket` | WebSocket 세션 하나 | `@Scope("websocket")` |

- 문서: "The Spring Framework supports six scopes, four of which are available only if you use a web-aware ApplicationContext"(「Bean Scopes」). 아래 넷이 웹에서만 된다. 스레드마다 하나인 `SimpleThreadScope` 도 들어 있지만 기본으로 등록돼 있지 않아 `registerScope` 로 등록해야 쓴다.
- Spring 의 싱글턴은 디자인 패턴의 싱글턴과 다르다. 패턴은 클래스 로더에 하나이고, Spring 은 **컨테이너 하나 · 빈 정의 하나에 하나**다("per-container and per-bean"). 같은 클래스로 빈 정의를 둘 적으면 객체도 둘이다.
- 문서의 어림: "use the prototype scope for all stateful beans and the singleton scope for stateless beans". 싱글턴은 여러 스레드가 함께 쓰므로 요청마다 다른 값을 필드에 두면 섞인다.

- 웹 컨텍스트가 아닌 곳에서 `@Scope("request")` 인 빈을 싱글턴에 주입하자 기동이 실패했다(`E8Scope` 의 뒤 절반). 범위의 이름은 컨텍스트에 등록돼 있어야 한다.

```text
  BeanCreationException ← IllegalStateException: No Scope registered for scope name 'request'
```

### (8) ★ 프로토타입은 만들어 주고 잊는다 — 싱글턴에 주입하면 하나뿐이다

```java
@Component @Scope("prototype")
static class Cart {
    final int number = SEQUENCE.incrementAndGet();
    @PostConstruct void opened() { System.out.println("  @PostConstruct cart#" + number); }
    @PreDestroy void closed() { System.out.println("  @PreDestroy   cart#" + number); }
}
@Component static class DirectShop {                       // 생성자로 Cart 를 받아 필드에 둔다
    int order() { return cart.number; }
}
@Component static class ProviderShop {                     // ObjectProvider<Cart> 를 받는다
    int order() { return carts.getObject().number; }
}
@Component static abstract class LookupShop {
    @Lookup abstract Cart newCart();
    int order() { return newCart().number; }
}
```

```text
===== 명령: java E4Prototype 2>/dev/null =====
  @PostConstruct cart#1
-- refresh 끝
직접 주입     : cart#1, cart#1
  @PostConstruct cart#2
  @PostConstruct cart#3
ObjectProvider: cart#2, cart#3
  @PostConstruct cart#4
  @PostConstruct cart#5
@Lookup       : cart#4, cart#5
LookupShop 의 실제 클래스: E4Prototype$LookupShop$$SpringCGLIB$$0
-- close 부름
  @PreDestroy   audit (싱글턴)
-- close 끝
```

- **주입은 한 번이다.** `DirectShop` 은 싱글턴이라 한 번 만들어지고, 그때 받은 `cart#1` 을 끝까지 쓴다. 문서: "The prototype instance is the sole instance that is ever supplied to the singleton-scoped bean"(「Singleton Beans with Prototype-bean Dependencies」). 오류는 없다.
- 부를 때마다 새 것이 필요하면 **객체가 아니라 꺼내는 수단을 주입받는다**. `ObjectProvider<Cart>` 의 `getObject()` 는 부를 때마다 컨테이너에 달라고 한다. `@Lookup` 은 컨테이너가 그 메서드를 채운 하위 클래스를 만든다(출력의 `$$SpringCGLIB$$0`). 그래서 클래스와 메서드가 `final` 이면 안 되고 `@Bean` 메서드로 만든 빈에는 통하지 않는다(문서 「Method Injection」).
- **소멸 콜백은 불리지 않는다.** `close` 뒤에 `@PreDestroy` 를 받은 것은 싱글턴 `audit` 뿐이고 `cart#1` ~ `cart#5` 는 하나도 없다. 문서: "configured destruction lifecycle callbacks are not called. The client code must clean up prototype-scoped objects". 초기화 콜백은 범위와 무관하게 불린다. 프로토타입에서 컨테이너의 몫은 문서의 말로 "a replacement for the Java new operator" 까지다.
- 오래 사는 객체가 짧게 살아야 할 객체를 붙잡는 이 문제의 이름(Captive Dependency)과 원리는 [`cs/software-design/25`](../../../cs/software-design/25-dependency-injection-and-composition-root/2-summary.md) 4절에 있다.

### (9) 범위 프록시 — 호출마다 지금 범위의 객체를 찾는다

`request` · `session` 범위의 빈을 싱글턴에 주입하는 보통의 길은 **범위 프록시**다. 진짜 객체 대신 같은 메서드를 가진 프록시를 주입하고, 프록시가 호출마다 지금 요청 · 세션의 진짜 객체를 찾아 넘긴다(문서 「Scoped Beans as Dependencies」).

- `@Scope` 의 `proxyMode` 로 켠다. 기본값(`DEFAULT`)은 보통 프록시를 만들지 않는다. `@RequestScope` · `@SessionScope` 는 기본값이 `ScopedProxyMode.TARGET_CLASS` 라 **적기만 하면 프록시가 주입된다**(`@RequestScope` 의 Javadoc).
- 스레드 범위로 요청을 흉내 내 프록시가 있을 때와 없을 때를 견준 실험은 [`cs/software-design/25`](../../../cs/software-design/25-dependency-injection-and-composition-root/2-summary.md) 의 실험 B 에 있다. 여기서는 다시 돌리지 않는다.
- `TARGET_CLASS` 의 프록시는 클래스를 상속해 만든다(CGLIB). `INTERFACES` 를 고르면 인터페이스로 만드는 JDK 프록시다. CGLIB 쪽의 제약으로 문서는 이것을 적는다: "CGLIB proxies do not intercept private methods".

같은 프록시를 **프로토타입**에 걸면 뜻이 달라진다.

```java
@Bean @Scope(value = "prototype", proxyMode = ScopedProxyMode.TARGET_CLASS) Cart cart() { return new Cart(); }
@Bean Shop shop(Cart cart) { return new Shop(cart); }
// Shop.order(): cart.add(); cart.add(); return cart.show();   — show() 는 "cart#번호 items=개수"
```

```text
===== 명령: java E8Scope 2>/dev/null (앞 절반) =====
-- 프로토타입 + proxyMode = TARGET_CLASS
  Shop 이 받은 것이 Cart 그 클래스인가: false
  add() 두 번 뒤 show(): cart#3 items=0
  만들어진 Cart 의 수: 3
```

- `add()` 를 두 번 했는데 `items=0` 이다. 메서드를 부를 때마다 새 `Cart` 가 만들어져 세 호출이 세 객체로 갔다. 문서: "every method call on the shared proxy leads to the creation of a new target instance".
- 프로토타입에는 "지금의 객체"가 없기 때문이다. 요청 범위는 요청이 이어지는 동안 같은 객체를 돌려주지만 프로토타입은 달라고 할 때마다 새로 만든다.

## 문법 — 형태와 규칙

| 하려는 일 | 쓰는 것 | 규칙 |
|---|---|---|
| 초기화 뒤에 할 일 | `@PostConstruct void init()` | 의존을 다 받은 뒤 · 프록시를 입히기 전에 불린다 |
| 닫힐 때 할 일 | `@PreDestroy void stop()` | 컨텍스트가 닫힐 때 · 프로토타입에는 불리지 않는다 |
| 남의 클래스의 콜백 | `@Bean(initMethod = "…", destroyMethod = "…")` | `destroyMethod` 를 적지 않으면 `close` · `shutdown` 을 찾는다. 끄려면 `destroyMethod = ""` |
| 처음 쓸 때 만들기 | `@Lazy` | `@Lazy` 가 아닌 싱글턴이 받으면 기동 때 만들어진다(받는 자리에도 `@Lazy` 를 붙이면 미뤄진다) |
| 범위 정하기 | `@Scope("prototype")` · `@RequestScope` · `@SessionScope` | 웹 범위는 웹 컨텍스트에서만 |
| 부를 때마다 새 빈 | `ObjectProvider<T>.getObject()` · `@Lookup` | 객체가 아니라 꺼내는 수단을 받는다 |
| 생성 · 소멸 차례 강제 | `@DependsOn("이름")` | 먼저 만들어지고 나중에 치워진다 |
| 웹이 아닌 프로그램의 종료 | `context.registerShutdownHook()` · try-with-resources | `close` 가 불려야 소멸 콜백이 돈다 |

## 어디서 틀리나

### 1. ★ 생성자에서 필드로 주입받는 의존을 쓴다

- 보이는 것: 생성자 안에서 `NullPointerException`. (1)절의 `clock=null` 이 그 순간이다.
- 고치는 법: 생성자 인자로 받거나, 그 일을 `@PostConstruct` 로 옮긴다.

### 2. `@PostConstruct` 에서 오래 걸리는 일 · 다른 빈을 부르는 일을 한다

- 문서는 이 메서드가 컨테이너의 "singleton creation lock" 안에서 돌고, 다른 빈을 건드리면 "a risk for an initialization deadlock" 이 있다고 적는다.
- 고치는 법: 문서가 드는 자리는 `SmartInitializingSingleton.afterSingletonsInstantiated()` 와 `ContextRefreshedEvent` 다((1)절의 9 · 10). 둘 다 싱글턴이 모두 만들어진 뒤에 온다. 그때도 바깥 시스템(DB · 캐시)이 준비됐다는 보장은 없다 — 그 사례는 [`issue/java/spring/framework-default-contracts`](../../../issue/java/spring/framework-default-contracts/2-summary.md).

### 3. ★ 싱글턴에 프로토타입을 주입하고 매번 새 것이라 여긴다

- 보이는 것: 오류는 없다. 사용자마다 달라야 할 상태가 한 객체에 쌓인다((8)절의 `cart#1, cart#1`).
- 고치는 법: `ObjectProvider` · `@Lookup`. 더 단순하게는 그 상태를 메서드 인자로 넘긴다.

### 4. 프로토타입 빈의 `@PreDestroy` 에 자원 해제를 건다

- 보이는 것: 그 메서드가 한 번도 불리지 않는다. 파일 · 커넥션이 샌다.
- 고치는 법: 꺼낸 쪽이 직접 닫는다(try-with-resources). 문서의 말로 그 뒤의 수명은 "must be handled by the client" 다.

### 5. 상태를 쌓는 프로토타입에 범위 프록시를 건다

- 보이는 것: 방금 넣은 값이 없다((9)절의 `items=0`). 메서드마다 다른 객체다.
- 고치는 법: 프록시를 빼고 `ObjectProvider` 로 한 번 꺼내 그 객체를 끝까지 쓴다.

### 6. `main` 이 끝나면 소멸 콜백이 돈다고 여긴다

- 버퍼가 비워지지 않은 채 프로세스가 끝난다((5)절의 첫 실행). `registerShutdownHook()` 이나 try-with-resources 로 고친다. Spring Boot 는 훅을 스스로 건다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 초기화 콜백의 차례(`@PostConstruct` → `afterPropertiesSet` → init 메서드), 소멸도 같은 차례 | 문서의 보장 | 「Combining Lifecycle Mechanisms」 |
| 초기화 콜백은 프록시를 입히기 전의 객체에서 돈다 | 문서의 보장 | 「Customizing the Nature of a Bean」 |
| 싱글턴은 기동 때 만들어진다 · 프로토타입에는 소멸 콜백이 없다 | 문서의 보장 | 「Lazy-initialized Beans」 · 「The Prototype Scope」 |
| `@Bean` 의 `close` · `shutdown` 추론 | 문서의 보장 | 「Using the @Bean Annotation」 |
| `@Component` 는 `AutoCloseable` 일 때만 `close()` 가 불린다 | 구현(이 판) | `DisposableBeanAdapter.inferDestroyMethodsIfNecessary` + (6)절의 출력 |
| 기동이 실패하면 이미 만든 싱글턴을 치운다 | 문서의 보장 | `ConfigurableApplicationContext.refresh` 의 Javadoc + (4)절의 출력 |
| 서로 기대지 않는 싱글턴은 만들어진 차례의 거꾸로 치워진다 | 구현(이 판) | `DefaultSingletonBeanRegistry.destroySingletons` + (5)절 |
| 내가 등록한 후처리기의 before 가 `@PostConstruct` 보다 먼저 불린다((1)절의 4 · 5) | 구현(이 판) | `@PostConstruct` 를 부르는 것도 후처리기다. `PostProcessorRegistrationDelegate` 가 `MergedBeanDefinitionPostProcessor` 인 것들(이것도 그렇다)을 맨 뒤로 다시 등록한다. 내 후처리기도 그 인터페이스를 구현하게 하자 차례가 뒤집혔다. 기대지 않는다 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 쓰지 않는다 |
|---|---|---|
| 요청마다 다른 값을 담는 객체 | `@RequestScope`, 또는 메서드 인자 | 싱글턴의 필드 |
| 설정 값 검사 · 작은 준비 | `@PostConstruct` | 생성자에서 필드 주입을 기다리기 |
| 기동 뒤의 무거운 적재 | `SmartInitializingSingleton` · 컨텍스트 이벤트 | `@PostConstruct` |
| 기동을 빠르게 하려고 | 무거운 빈 몇 개에 `@Lazy` | 전부 `@Lazy` — 설정 오류가 첫 요청 때 드러난다 |

## 핵심 문장

- 빈은 **생성자 → 주입 → 초기화 콜백 → (프록시)** 차례로 쓸 수 있게 되고, 생성자 안에서는 필드 · 세터로 받는 의존이 아직 없다.
- 초기화 콜백은 `@PostConstruct` → `afterPropertiesSet` → init 메서드 차례이고, 프록시를 입히기 전의 객체에서 돈다.
- 싱글턴은 컨텍스트가 뜰 때 만들어져 설정 오류를 기동 때 드러낸다. 초기화가 실패하면 컨텍스트가 뜨지 않는다.
- 소멸 콜백은 컨텍스트가 닫힐 때, 쓰는 쪽부터 돈다. `close` 가 불리지 않으면 돌지 않는다.
- 프로토타입은 컨테이너가 만들어 주고 잊는다 — 소멸 콜백이 없고, 싱글턴에 주입하면 하나뿐이다.
- 짧게 사는 빈을 오래 사는 빈이 쓰려면 객체가 아니라 꺼내는 수단(`ObjectProvider` · `@Lookup` · 범위 프록시)을 받는다.

## 관련 자료

- [`../README.md`](../README.md) — Spring 주제 목록(이 주제는 01번)
- [`cs/software-design/25`](../../../cs/software-design/25-dependency-injection-and-composition-root/2-summary.md) — 의존성 주입의 원리와 Captive Dependency · [`32`](../../../cs/software-design/32-inversion-of-control-and-framework-flow/2-summary.md) — 제어의 역전과 `@PostConstruct` 를 부르는 스택
- [`opensource/spring-framework` 의 빈 생성](../../../opensource/spring-framework/architecture/bean-creation/README.md) · [컨테이너 refresh](../../../opensource/spring-framework/architecture/container-refresh/README.md) — 같은 차례를 소스로 따라간 글
- [`history/spring`](../../../history/spring/README.md) — 이 기능들이 언제 들어왔나
- Spring Framework 참조 문서(7.1.1) — [Customizing the Nature of a Bean](https://docs.spring.io/spring-framework/reference/core/beans/factory-nature.html) · [Bean Scopes](https://docs.spring.io/spring-framework/reference/core/beans/factory-scopes.html) · [Container Extension Points](https://docs.spring.io/spring-framework/reference/core/beans/factory-extension.html) · [Lazy-initialized Beans](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-lazy-init.html) · [Using depends-on](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-dependson.html) · [Method Injection](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-method-injection.html) · [Using the @Bean Annotation](https://docs.spring.io/spring-framework/reference/core/beans/java/bean-annotation.html)
- Javadoc [`BeanFactory`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/beans/factory/BeanFactory.html) — 초기화 · 소멸 메서드의 전체 차례 · [`ConfigurableApplicationContext`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/ConfigurableApplicationContext.html) — `refresh` 가 실패했을 때의 약속 · [`@Lazy`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Lazy.html) — 받는 자리에 붙였을 때
- 소스(태그 `v7.1.1`) — [`DisposableBeanAdapter`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-beans/src/main/java/org/springframework/beans/factory/support/DisposableBeanAdapter.java) · [`DefaultSingletonBeanRegistry`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-beans/src/main/java/org/springframework/beans/factory/support/DefaultSingletonBeanRegistry.java) · [`AbstractApplicationContext`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-context/src/main/java/org/springframework/context/support/AbstractApplicationContext.java) · [`PostProcessorRegistrationDelegate`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-context/src/main/java/org/springframework/context/support/PostProcessorRegistrationDelegate.java)

## 용어 풀이

- **컨테이너(`ApplicationContext`)** — 빈 정의를 읽어 객체를 만들고 이어 주고 치우는 것. 이 글의 "컨텍스트"도 같은 것이다.
- **빈 정의(bean definition)** — 객체를 어떻게 만들지 적은 것. 문서는 "recipe" 라 부른다.
- **refresh** — 컨텍스트가 빈 정의를 읽고 싱글턴을 만드는 기동 단계. `close` 는 그 반대로 싱글턴을 치우는 단계다.
- **초기화 콜백 · 소멸 콜백** — 컨테이너가 빈을 쓸 수 있게 한 직후 · 치우기 직전에 부르는 내 메서드.
- **빈 후처리기(`BeanPostProcessor`)** — 모든 빈의 초기화 앞뒤에 불리는 확장점. 빈을 다른 객체로 바꿔 돌려줄 수 있다.
- **범위 프록시(scoped proxy)** — 진짜 객체 대신 주입되고, 호출마다 지금 범위의 진짜 객체를 찾아 넘기는 객체.
- **셧다운 훅(shutdown hook)** — JVM 이 끝날 때 돌리도록 걸어 둔 스레드.

## 더 들어가면

- `Lifecycle` · `SmartLifecycle` 은 콜백과 다른 층이다 — 백그라운드 작업을 가진 빈이 컨텍스트의 시작 · 정지에 맞춰 `start()` · `stop()` 을 받는다. 정상 종료에서는 정지 알림이 소멸 콜백보다 먼저 오고, 단계(`getPhase()`)마다 기다리는 시간의 기본값은 30초다(「Startup and Shutdown Callbacks」. 돌리지 않음).
- `BeanFactory` 의 Javadoc 은 `setBeanName` 에서 `setApplicationContext` 까지 Aware 인터페이스의 차례도 적는다. 이 판의 소스에서는 `AbstractAutowireCapableBeanFactory.initializeBean` 한 메서드가 Aware → before → 초기화 메서드 → after 를 차례로 부른다.
- 후처리기와 그것이 직접 참조하는 빈은 다른 빈보다 먼저 만들어져 **모든 후처리기를 다 거치지는 못한다**(자동 프록시가 빠진다). 그때 찍히는 로그가 "not eligible for getting processed by all BeanPostProcessors" 다(「Container Extension Points」). 실험의 후처리기를 `static @Bean` 으로 둔 까닭이다.

## 실행 환경

**기준 소스** — Spring Framework 참조 문서 7.1.1(쪽의 `version` 이 7.1.1 인 것을 확인했다)의 Core Technologies 가운데 위 「관련 자료」의 일곱 쪽, `BeanFactory` · `ConfigurableApplicationContext` · `@Lazy` 의 Javadoc, 태그 `v7.1.1` 의 소스 파일 여섯(`DisposableBeanAdapter` · `DefaultSingletonBeanRegistry` · `AbstractAutowireCapableBeanFactory` · `AbstractApplicationContext` · `PostProcessorRegistrationDelegate` · `RequestScope`), Spring Boot 태그 `v4.2.1` 의 참조 문서 원본 `spring-application.adoc`, JDK 21 의 `Runtime` Javadoc.\
**실행 검증** — 출력은 전부 「이 판」에서 실제로 돌려 받은 것이다. 출력의 글자는 고치지 않았고, 긴 출력은 절에 맞춰 앞 · 뒤로 나눠 실었다. 소스는 그 절이 쓰는 줄만 옮기고 나머지는 주석 한 줄로 줄였다. "돌리지 않음"이라 적은 것(Spring Boot 의 셧다운 훅 · `SmartLifecycle` · 웹 범위 넷)은 문서의 문장만 옮겼다.\
**판** — 구현 층에 넣은 것(「구현 세부사항 대 언어 보장」의 표)은 7.1.1 에서 본 것이다. 다른 판에서는 다시 확인한다.
