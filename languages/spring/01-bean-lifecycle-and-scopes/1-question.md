# spring/01 — 빈의 수명과 범위 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 소스는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 설정으로 컨텍스트를 만든다. "컨텍스트가 떴다" 앞에 찍히는 다섯 줄을 차례대로 적고, `clock=` 이 있는 줄마다 그 뒤가 `null` 인지 `있음` 인지 말하라. 다섯 줄 가운데 Spring 문서가 권하는 길과 권하지 않는 길은 각각 무엇이고 까닭은 무엇인가?

```java
static class Clock { @Override public String toString() { return "있음"; } }

static class Mailer implements InitializingBean {
    private Clock clock;

    void prepare() { System.out.println("prepare            clock=" + clock); }

    @Override public void afterPropertiesSet() { System.out.println("afterPropertiesSet clock=" + clock); }

    @Autowired void setClock(Clock clock) { this.clock = clock; System.out.println("setClock"); }

    @PostConstruct void check() { System.out.println("check              clock=" + clock); }

    Mailer() { System.out.println("Mailer()           clock=" + clock); }
}

@Configuration
static class Config {
    @Bean Clock clock() { return new Clock(); }
    @Bean(initMethod = "prepare") Mailer mailer() { return new Mailer(); }
}
```

2. (왜) 아래에서 `wrapper` 는 모든 빈의 초기화가 끝난 뒤에 불리는 빈 후처리기다. `Greeter` 를 받으면 `greet()` 의 결과 앞에 `[감쌈] ` 을 붙이는 대리 객체로 바꿔 돌려준다. `warmUp()` 이 찍는 `greet()` 의 결과와, 기동 뒤에 `context.getBean(Greeter.class).greet()` 가 돌려주는 값은 각각 무엇인가? 둘이 다르다면 그 까닭을 차례로 설명하고, 이것이 트랜잭션처럼 프록시로 붙는 기능에 뜻하는 바를 말하라.

```java
interface Greeter { String greet(); }

static class PlainGreeter implements Greeter {
    @PostConstruct void warmUp() { System.out.println("warmUp: " + greet()); }
    @Override public String greet() { return "hello"; }
}

@Configuration
static class Config {
    @Bean Greeter greeter() { return new PlainGreeter(); }
    @Bean static BeanPostProcessor wrapper() {
        return new BeanPostProcessor() {
            @Override public Object postProcessAfterInitialization(Object bean, String name) {
                if (!(bean instanceof Greeter target)) return bean;
                return Proxy.newProxyInstance(Greeter.class.getClassLoader(), new Class<?>[] {Greeter.class},
                        (proxy, method, arguments) -> "[감쌈] " + method.invoke(target, arguments));
            }
        };
    }
}
```

3. (예측) 아래 설정에서 `Part` · `NeededPart` · `Holder` 의 생성자는 저마다 "생성: 이름" 한 줄을 찍는다. `new AnnotationConfigApplicationContext(Config.class)` 가 돌아오기까지 어느 빈의 "생성" 줄이 찍히나? 그 뒤 `getBean("lazy")` 를 두 번, `getBean("proto")` 를 두 번 부르면 "생성" 줄은 각각 몇 번 더 찍히고 두 번 받은 것은 같은 객체인가?

```java
@Configuration
static class Config {
    @Bean Part eager() { return new Part("eager"); }
    @Bean @Lazy Part lazy() { return new Part("lazy"); }
    @Bean @Scope("prototype") Part proto() { return new Part("proto"); }
    @Bean @Lazy NeededPart needed() { return new NeededPart(); }
    @Bean Holder holder(NeededPart needed) { return new Holder(needed); }
}
```

4. (왜) 아래 세 빈을 이 차례로 등록하고 컨텍스트를 만든다. 찍히는 줄을 차례대로 적어라. `third` 는 만들어지나? `first` 의 `stop()` 은 불리나? 컨텍스트를 만든 쪽은 무엇을 받나? 이 결과로 "싱글턴을 기동 때 다 만든다"는 기본값이 주는 것과, 모든 빈에 `@Lazy` 를 붙이면 잃는 것을 설명하라.

```java
static class First {
    @PostConstruct void start() { System.out.println("first  start"); }
    @PreDestroy void stop() { System.out.println("first  stop"); }
}
static class Second {
    @PostConstruct void start() {
        System.out.println("second start");
        throw new IllegalStateException("endpoint 가 비어 있다");
    }
    @PreDestroy void stop() { System.out.println("second stop"); }
}
static class Third {
    @PostConstruct void start() { System.out.println("third  start"); }
}

@Configuration
static class Config {
    @Bean First first() { return new First(); }
    @Bean Second second() { return new Second(); }
    @Bean Third third() { return new Third(); }
}
```

5. (예측) ★ 아래 세 클래스는 생성자에서 "생성 이름"을, `@PreDestroy` 메서드에서 "소멸 이름"을 찍는다. 컨텍스트를 만들고 `close()` 를 부르면 여섯 줄이 어떤 차례로 찍히나? 설정에 적은 차례와 다르다면 무엇이 차례를 정하는가? 같은 프로그램에서 `close()` 를 부르지 않고 `main` 이 끝나면 "소멸" 줄은 어떻게 되고, 그것을 고치는 길은 무엇인가?

```java
static class Pool { /* 생성자 · @PreDestroy */ }
static class Repository { Repository(Pool pool) { /* … */ } /* @PreDestroy */ }
static class Service { Service(Repository repository) { /* … */ } /* @PreDestroy */ }

@Configuration
static class Config {
    @Bean Service service(Repository repository) { return new Service(repository); }
    @Bean Repository repository(Pool pool) { return new Repository(pool); }
    @Bean Pool pool() { return new Pool(); }
}
```

6. (경계) 아래 네 빈은 모두 `public void close()` 를 갖고 있고, 그 안에서 자기 이름을 찍는다. 컨텍스트를 닫을 때 `close()` 가 불리는 빈은 어느 것인가? 불리는 것마다 컨테이너가 무엇을 보고 부르는지 말하라. 수명을 애플리케이션 밖에서 관리하는 자원을 `@Bean` 으로 등록할 때는 어떻게 적어야 하나?

```java
static class PlainClient {                       // AutoCloseable 이 아니다
    public void close() { /* 이름을 찍는다 */ }
}
@Component static class ScannedClient {          // AutoCloseable 이 아니다
    public void close() { /* 이름을 찍는다 */ }
}
@Component static class ScannedCloseable implements AutoCloseable {
    @Override public void close() { /* 이름을 찍는다 */ }
}

@Configuration
@Import({ScannedClient.class, ScannedCloseable.class})
static class Config {
    @Bean PlainClient first() { return new PlainClient("first"); }
    @Bean(destroyMethod = "") PlainClient second() { return new PlainClient("second"); }
}
```

7. (예측) ★ `Cart` 는 만들어질 때마다 1부터 번호를 받는다. 아래 다섯 클래스를 등록해 컨텍스트를 만든 뒤 `DirectShop` · `ProviderShop` · `LookupShop` 의 `order()` 를 이 차례로 두 번씩 부른다. 여섯 번의 `order()` 가 돌려주는 번호를 적어라. 그 뒤 컨텍스트를 닫으면 `closed` 로 시작하는 줄은 무엇무엇이 찍히나? `LookupShop` 이 `abstract` 인데도 빈이 되는 까닭은 무엇인가?

```java
@Component @Scope("prototype")
static class Cart {
    final int number = SEQUENCE.incrementAndGet();
    @PreDestroy void closed() { System.out.println("closed cart#" + number); }
}
@Component static class DirectShop {
    private final Cart cart;
    DirectShop(Cart cart) { this.cart = cart; }
    int order() { return cart.number; }
}
@Component static class ProviderShop {
    private final ObjectProvider<Cart> carts;
    ProviderShop(ObjectProvider<Cart> carts) { this.carts = carts; }
    int order() { return carts.getObject().number; }
}
@Component static abstract class LookupShop {
    @Lookup abstract Cart newCart();
    int order() { return newCart().number; }
}
@Component static class Audit {
    @PreDestroy void closed() { System.out.println("closed audit"); }
}
```

8. (예측) 아래에서 `shop.order()` 가 돌려주는 글자의 `items=` 뒤는 몇인가? `order()` 한 번에 `Cart` 는 몇 개 만들어지나? 같은 `proxyMode` 를 `@RequestScope` 인 빈에 걸었을 때는 한 요청 안에서 이런 일이 생기지 않는 까닭을 두 범위의 차이로 설명하라.

```java
public static class Cart {
    private int items;
    public void add() { items++; }
    public String show() { return "items=" + items; }
}
static class Shop {
    private final Cart cart;
    Shop(Cart cart) { this.cart = cart; }
    String order() { cart.add(); cart.add(); return cart.show(); }
}

@Configuration
static class Config {
    @Bean @Scope(value = "prototype", proxyMode = ScopedProxyMode.TARGET_CLASS) Cart cart() { return new Cart(); }
    @Bean Shop shop(Cart cart) { return new Shop(cart); }
}
```

9. (경계) 다음 다섯을 「문서의 보장」(참조 문서나 Javadoc 의 문장이 있다)과 「구현(이 판)」(소스가 그렇게 할 뿐이다)으로 나눠라 — ① `@PostConstruct` 메서드는 `afterPropertiesSet()` 보다 먼저 불린다 ② 기동이 도중에 실패하면 이미 만들어진 싱글턴의 소멸 콜백이 불린다 ③ 프로토타입 빈에는 소멸 콜백이 불리지 않는다 ④ 내가 등록한 빈 후처리기의 before 단계가 `@PostConstruct` 보다 먼저 불린다 ⑤ 서로 기대지 않는 싱글턴은 만들어진 차례의 거꾸로 치워진다.

## 실행 환경

★ **이 주제의 예측은 「무엇이 찍히나」보다 「누가 언제 부르나」다.** 줄마다 "이 메서드를 부르는 것은 컨테이너의 어느 단인가, 그때 이 객체는 무엇을 받은 상태인가"를 먼저 정하고 답한다.

정리 글의 출력은 Spring Framework 7.1.1 을 JDK 21(Temurin 21.0.5)에서 Spring Boot 없이 `AnnotationConfigApplicationContext` 로 돌린 것이다. 프록시 클래스의 이름이나 오류 문구는 판마다 다를 수 있으므로 외우지 말고, 만들어진 객체의 수와 불린 차례를 답한다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
