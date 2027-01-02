# spring/06 — Spring Boot 테스트 슬라이스 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

[01번](../01-bean-lifecycle-and-scopes/2-summary.md)부터 [05번](../05-transaction-management-in-practice/2-summary.md)까지는 컨테이너가 내 객체에 하는 일을 `main` 에서 컨텍스트를 직접 만들어 보았다. 05번은 "테스트 안의 트랜잭션"을 이 주제에 남겨 두었다. 여기는 그 컨테이너를 **테스트가 띄우는 자리**다 — 테스트 하나가 돌 때 컨텍스트에 무엇이 실리고 무엇이 빠지는가, 빠진 것은 무엇으로 채우는가, 테스트가 여는 트랜잭션이 운영과 무엇이 다른가, 띄운 컨텍스트는 언제 다시 쓰이는가. 이 갈래의 마지막 주제다([목록](../README.md)).

단위 · 슬라이스 · 통합 테스트의 구도와 `MockMvc` · `jsonPath` 로 응답을 검사하는 문법은 [`playground/java/java-spring/15`](../../../playground/java/java-spring/15-spring-test/2-summary.md) 에 있다. 진짜 DB 로 돌리는 통합 테스트와 H2 가 가리는 차이는 [`cs/testing/08`](../../../cs/testing/08-integration-tests-real-dependencies/2-summary.md) 이, 테스트 대역의 종류는 [`cs/testing/03`](../../../cs/testing/03-test-doubles/2-summary.md) 이 다뤘다. 여기서는 그것들을 다시 쓰지 않고 가리킨다. 이 글이 맡는 것은 **컨텍스트 쪽**이다 — 설정을 찾는 법, 슬라이스의 경계, 빈을 채우는 세 길, 테스트의 트랜잭션, 컨텍스트 캐시, 서버 없는 요청이 보지 못하는 것.

사실은 01번과 같은 세 층 — 「문서의 보장」(참조 문서와 Javadoc 의 문장) · 「구현(이 판)」(이 판의 소스가 그렇게 할 뿐인 것) · 「이 PC의 관찰」 — 에 넣는다.

## 이 판

```text
Spring Boot 4.2.1 (spring-boot-starter-webmvc · -jdbc · -test · -webmvc-test · -jdbc-test · spring-boot-resttestclient)
Spring Framework 7.1.1 (spring-test) · Tomcat 11.0.30 (tomcat-embed-core)
JUnit Jupiter 6.1.3 · Mockito 5.24.0 · AssertJ 3.27.7 · H2 2.5.252 (메모리 DB · jdbc:h2:mem)
openjdk version "21.0.5" 2024-10-15 LTS (Temurin-21.0.5+11)
Ubuntu 24.04.5 LTS
```

이 갈래에서 처음으로 Spring Boot 를 띄웠다. 라이브러리의 판은 Boot 4.2.1 이 정해 준 것이다. 빌드 도구로 테스트를 돌리지 않고, `javac -parameters` 로 엮은 뒤 JUnit 의 `Launcher` 를 부르는 작은 `main`(`run.sh`)으로 **테스트 클래스를 적은 차례대로 한 JVM 에서** 돌렸다. 대상은 `shop` 패키지의 작은 애플리케이션이다 — `@SpringBootApplication` 하나, 컨트롤러 셋(`OrderController` · `HealthController` · `BrokenController`), `@RestControllerAdvice` 하나, `@Service` 하나, `@Repository` 둘, `@Component` 인 필터와 이벤트 리스너, `@Configuration` 하나(`WebConfig` — 응답에 `X-Shop` 헤더를 다는 인터셉터를 등록한다).

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 빈 정의의 수(197 · 116 · 57) | 판과 의존성마다 다르다 | 자동 설정이 등록하는 빈의 수다. 크기의 차례만 본다 |
| 슬라이스가 만든 DB 의 이름 · 서버의 포트 | 실행마다 다르다 | 임의로 정해진다. 출력에서는 `<임의의 이름>` 으로 가려 찍었다 |
| 컨텍스트의 번호(`#1` …) | 달라지지 않는다 | 프로그램이 컨텍스트 객체를 처음 본 차례로 붙인 번호다 |
| 오류 응답의 `timestamp` | 실행마다 다르다 | `…` 로 가려 찍었다 |

출력은 프로그램이 찍은 줄만 실었다. 컨텍스트가 뜨기 전의 로그와 Spring Boot 가 찍는 조건 평가 보고서는 `run.sh` 가 걸러 낸다. `[실패]` 줄은 실패한 테스트의 예외를 230자에서 자른 것이다.

## 한눈에 — 쉽게 말하면

**테스트 애너테이션은 "공장을 어디까지 가동할까"를 고르는 스위치다. 전부 켜면 진짜와 같지만 느리고, 한 구역만 켜면 빠르지만 옆 구역의 자리는 내가 채워야 한다.**

| 비유 | 실체 |
|---|---|
| 공장 전체를 가동한다 | `@SpringBootTest` — 메인 클래스의 설정 전부 |
| 한 구역만 가동한다 | 슬라이스(`@WebMvcTest` · `@JdbcTest` …) — 스캔하는 빈의 종류와 자동 설정을 줄인다 |
| 옆 구역 자리에 놓는 모형 | `@MockitoBean` · `@Import` · `@TestConfiguration` |
| 작업이 끝나면 되돌리는 장부 | 테스트가 여는 트랜잭션 — 끝나면 롤백 |
| 한 번 가동한 구역을 켜 둔다 | 컨텍스트 캐시 — 설정이 같으면 다시 쓴다 |

```text
 @SpringBootTest          [ 컨트롤러 | 서비스 | 리포지토리 | DataSource | 내 @Configuration ]   전부
 @WebMvcTest              [ 컨트롤러 · 어드바이스 · 필터 ]  + MockMvc        서비스는 없다 → 채운다
 @JdbcTest                                    [ DataSource · JdbcTemplate ]  리포지토리도 없다 → 채운다
```

> **슬라이스(slice)** — 애플리케이션의 한 층에 필요한 빈만 싣는 테스트용 컨텍스트.\
> 예: `@WebMvcTest` 는 컨트롤러와 웹 쪽의 빈만 싣고 `@Service` 는 싣지 않는다.

## 이 주제가 답하려는 질문

1. 테스트 애너테이션마다 컨텍스트에 **무엇이 실리고 무엇이 빠지며**, 빠진 것은 무엇으로 채우는가.
2. 테스트가 여는 트랜잭션은 **무엇을 되돌리고 무엇을 되돌리지 못하며**, 운영에서 깨질 것을 어떻게 가리는가.
3. 띄운 컨텍스트는 **언제 다시 쓰이고 언제 새로 뜨며**, 서버 없이 보낸 요청은 무엇을 보지 못하는가.

## 동작 방식

### (1) ★ `@SpringBootTest` — 설정을 찾고 전부를 띄운다

```java
@SpringBootTest                                            class E1FullTest        { @Autowired ApplicationContext context; … }   // 패키지 shop
@SpringBootTest(webEnvironment = WebEnvironment.RANDOM_PORT) class E1RandomPortTest { … }
@SpringBootTest                                            class E1SubPackageTest  { … }                                          // 패키지 shop.web
@SpringBootTest                                            class E1NoConfigTest    { … }                                          // 패키지 other
```

```text
===== 명령: ./run.sh shop.E1FullTest shop.E1RandomPortTest shop.E1WebSliceTest shop.E1JdbcSliceTest shop.web.E1SubPackageTest other.E1NoConfigTest 2>/dev/null (슬라이스 둘의 줄은 (2) · (4)절에) =====
-- @SpringBootTest
  컨텍스트: GenericWebApplicationContext · 빈 정의 197개
  내 빈: [AuditRepository, BrokenController, HealthController, MailListener, OrderAdvice, OrderController, OrderRepository, OrderService, RequestIdFilter, ShopApplication, WebConfig, WebConfig$1]
  서버: 없다 · MockMvc 빈: 없다 · DataSource: jdbc:h2:mem:shopdb
-- @SpringBootTest(webEnvironment = RANDOM_PORT)
  컨텍스트: AnnotationConfigServletWebServerApplicationContext · 빈 정의 201개
  내 빈: [AuditRepository, BrokenController, HealthController, MailListener, OrderAdvice, OrderController, OrderRepository, OrderService, RequestIdFilter, ShopApplication, WebConfig, WebConfig$1]
  서버: 떠 있다 · MockMvc 빈: 없다 · DataSource: jdbc:h2:mem:shopdb
-- 패키지 shop.web 의 테스트: 컨텍스트가 떴다 · 내 빈 12개
  [실패] E1NoConfigTest — IllegalStateException: Unable to find a @SpringBootConfiguration by searching packages upwards from the test. You can use @ContextConfiguration, @SpringBootTest(classes=...) or other Spring Test supported mechanisms to explicitly declare the configurati…
(성공한 테스트 5개 · 실패 1건)
```

- 테스트에는 설정 클래스를 적지 않았다. Boot 가 찾는다. 문서: "The search algorithm works up from the package that contains the test until it finds a class annotated with @SpringBootApplication or @SpringBootConfiguration". 테스트의 패키지에서 **위로** 올라가며 찾으므로 하위 패키지(`shop.web`)의 테스트는 되고, 메인 클래스의 패키지 밖(`other`)의 테스트는 컨텍스트를 만들기 전에 실패한다. 이때는 `@SpringBootTest(classes = …)` 로 적어 준다.
- `@SpringBootTest` 는 찾은 메인 클래스로 **애플리케이션 전체**를 띄운다. 내 빈 열둘이 모두 있고, `application.properties` 에 적은 `DataSource` 를 그대로 쓴다.
- **기본으로는 서버를 띄우지 않는다.** 문서: "By default, @SpringBootTest will not start a server". 기본값은 `webEnvironment = MOCK` 이다 — 웹 컨텍스트이지만 Tomcat 은 없다. 그런데 `MockMvc` 빈도 없다. 요청을 보내려면 `@AutoConfigureMockMvc` 를 더하거나((8)절) `RANDOM_PORT` 로 서버를 띄운다.
- `RANDOM_PORT` 는 빈 포트에 내장 서버를 띄운다. 컨텍스트의 클래스가 다르고, 이 둘은 서로 다른 컨텍스트로 캐시된다((6)절).
- 설정이 하나도 빠지지 않으므로 운영과 가장 가깝다. 값은 시간이다 — 테스트 하나가 컨트롤러의 경로 하나만 보려 해도 DB 까지 뜬다.

### (2) ★ 슬라이스가 싣는 것과 빼는 것 — `@WebMvcTest`

```java
@WebMvcTest class E1WebSliceTest { @MockitoBean OrderService service; … }       // 컨트롤러를 고르지 않았다

@WebMvcTest(OrderController.class) class E2MissingBeanTest { @Test void find() { … } }
@WebMvcTest(OrderController.class) class E2MockedTest {
    @Autowired MockMvcTester mvc;   @MockitoBean OrderService service;
    @Test @Order(2) void stubbed()    { given(service.find(1L)).willReturn(new OrderView(1L, "pen")); /* GET /orders/1 */ }
    @Test @Order(3) void notStubbed() { /* GET /orders/1 */ }
    @Test @Order(4) void throwing()   { given(service.find(9L)).willThrow(new OrderNotFoundException(9L)); /* GET /orders/9 */ }
    @Test @Order(5) void otherController() { /* GET /ping */ }
}
```

```text
(위 (1)절과 같은 실행)
-- @WebMvcTest + @MockitoBean OrderService
  컨텍스트: GenericWebApplicationContext · 빈 정의 116개
  내 빈: [BrokenController, HealthController, OrderAdvice, OrderController, OrderService, RequestIdFilter, ShopApplication]
  서버: 없다 · MockMvc 빈: 있다 · DataSource: 없다
===== 명령: ./run.sh shop.E2MissingBeanTest shop.E2MockedTest 2>/dev/null =====
  [실패] find() — IllegalStateException: Failed to load ApplicationContext for [WebMergedContextConfiguration@27443560 testClass = shop.E2MissingBeanTest, locations = [], classes = [shop.ShopApplication], contextInitializerClasses = [], activeProfiles = [], propertySourc…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'shop.OrderService' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
-- @WebMvcTest(OrderController.class) + @MockitoBean OrderService
  내 빈: [OrderAdvice, OrderController, OrderService, RequestIdFilter, ShopApplication]
  service 는 Mockito 의 목인가: true
  GET /orders/1 (find(1) 을 정해 줬다)      → 상태 200 · 본문 {"id":1,"item":"pen"} · X-Request-Id r-1 · X-Shop null
  GET /orders/1 (다음 테스트 · 정해 주지 않았다) → 상태 200 · 본문 (없음) · X-Request-Id r-1 · X-Shop null
  GET /orders/9 (find(9) 가 예외를 던진다)   → 상태 404 · 본문 order 9 not found · X-Request-Id r-1 · X-Shop null
  GET /ping   (HealthController 의 경로)     → 상태 404 · 본문 (없음) · X-Request-Id r-1 · X-Shop null
(성공한 테스트 5개 · 실패 1건)
```

- 슬라이스는 두 가지를 줄인다. 문서: "Each slice restricts component scan to appropriate components and loads a very restricted set of auto-configuration classes". **같은 메인 클래스**에서 출발하되 스캔에서 건지는 빈의 종류와 켜는 자동 설정이 적다.
- `@WebMvcTest` 가 건지는 것은 웹 쪽의 종류다 — `@Controller` · `@ControllerAdvice` · `Filter` · `HandlerInterceptor` · `WebMvcConfigurer` · `Converter` 들이다(문서 「Auto-configured Spring MVC Tests」의 목록). 그래서 컨트롤러 · 어드바이스 · `@Component` 인 필터가 실렸다. `@Service` · `@Repository` · 이벤트 리스너는 빠졌다. 문서: "Regular @Component and @ConfigurationProperties beans are not scanned when the @WebMvcTest annotation is used".
- 자동 설정도 줄어 `DataSource` 가 없다. 대신 `MockMvc` 가 스스로 실린다.
- **빠진 빈을 쓰는 빈이 있으면 컨텍스트가 뜨지 못한다**(`E2MissingBeanTest`). 테스트 메서드는 시작도 못 하고, 뿌리 예외가 빠진 빈의 타입을 말해 준다. 채우는 길은 (3)절이다.
- `@WebMvcTest(OrderController.class)` 처럼 컨트롤러를 적으면 **그 컨트롤러만** 싣는다. 다른 컨트롤러의 경로(`/ping`)는 404 다. 어드바이스와 필터는 그대로 실린다 — `find(9)` 가 던진 예외를 `OrderAdvice` 가 404 로 바꿨고 필터의 `X-Request-Id` 가 붙었다.
- **보통의 `@Configuration` 클래스는 스캔에서 빠진다.** `WebConfig` 가 등록하는 인터셉터의 `X-Shop` 헤더는 어느 응답에도 없다. 문서: "Test slices exclude @Configuration classes from scanning". 같은 `WebMvcConfigurer` 를 `@Component` 클래스로 적으면 실린다(같은 문서). 가르는 것은 애너테이션이 아니라 **클래스의 타입**이다 — `@Configuration` 이라도 클래스가 `WebMvcConfigurer` 를 직접 구현하면 위의 종류에 들어 실리고, 그 안의 `@Bean` 까지 따라온다(돌려 확인). 그래서 인터셉터 · 메시지 변환기 · CORS 를 보통의 `@Configuration` 의 `@Bean` 으로 등록했다면 슬라이스 테스트는 **그 설정이 없는 MVC** 를 검사하고 있다. 넣으려면 `@Import(WebConfig.class)` 를 단다((3)절).
- 정해 주지 않은 목은 돌려줄 타입의 빈 값을 돌려준다 — `OrderView` 같은 객체와 `String` 은 `null`, `int` 는 0, `List` 는 빈 목록, `Optional` 은 `Optional.empty()` 다(돌려 확인). 컨트롤러가 `null` 을 그대로 돌려주자 **200 에 빈 본문**이 됐다. 상태 코드만 보는 테스트는 이것을 통과시킨다.

### (3) 빠진 빈을 채우는 길 — `@MockitoBean` · `@Import` · `@TestConfiguration`

```java
@WebMvcTest(OrderController.class) @Import(OrderService.class)        class E3ImportTest { … }
@WebMvcTest(OrderController.class) class E3TestConfigurationTest {
    @TestConfiguration static class Fakes { @Bean OrderService orderService() { return new FakeOrderService(); } }   … }
@WebMvcTest(OrderController.class) class E3NestedConfigurationTest {
    @Configuration     static class Fakes { @Bean OrderService orderService() { return new FakeOrderService(); } }   … }
@WebMvcTest(OrderController.class) @Import(WebConfig.class)           class E3ImportWebConfigTest { @MockitoBean OrderService service; … }
```

```text
===== 명령: ./run.sh shop.E3ImportTest shop.E3TestConfigurationTest shop.E3NestedConfigurationTest shop.E3ImportWebConfigTest 2>/dev/null =====
  [실패] find() — IllegalStateException: Failed to load ApplicationContext for [WebMergedContextConfiguration@5649d11a testClass = shop.E3ImportTest, locations = [], classes = [shop.ShopApplication], contextInitializerClasses = [], activeProfiles = [], propertySourceDesc…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'shop.OrderRepository' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
-- 안쪽 클래스에 @TestConfiguration
  내 빈: [FakeOrderService, OrderAdvice, OrderController, RequestIdFilter, ShopApplication]
  GET /orders/1 → 상태 200 · 본문 {"id":1,"item":"fake"} · X-Request-Id r-1 · X-Shop null
-- 안쪽 클래스에 @Configuration
  내 빈: [FakeOrderService]
  GET /orders/1 → 상태 404 · 본문 (없음) · X-Request-Id null · X-Shop null
-- @Import(WebConfig.class) 를 더했다
  내 빈: [OrderAdvice, OrderController, OrderService, RequestIdFilter, ShopApplication, WebConfig, WebConfig$1]
  GET /orders/1 → 상태 200 · 본문 {"id":1,"item":"pen"} · X-Request-Id r-1 · X-Shop 1
(성공한 테스트 3개 · 실패 1건)
```

- **`@MockitoBean`** — 그 타입의 빈을 Mockito 의 목으로 바꾸거나, 없으면 새로 만든다. 문서: "If a corresponding bean does not exist, a new bean will be created". Spring Framework 의 것이다(`org.springframework.test.context.bean.override.mockito`). 예전의 `@MockBean` 은 Boot 4.2.1 의 jar 에 클래스가 없다(이 PC의 관찰).
- 목은 **테스트 메서드가 끝날 때마다 비워진다**. (2)절의 둘째 요청에서 앞 테스트가 정해 둔 답이 남아 있지 않았다. Javadoc: "The default is MockReset.AFTER meaning that mocks are automatically reset after each test method is invoked". 컨텍스트는 다시 쓰여도 정해 둔 답은 다시 쓰이지 않는다.
- 목은 **프록시가 아니다**. 문서: "the resulting mock is a bare object: it is never wrapped in a Spring AOP proxy". 진짜 `OrderService` 는 `@Transactional` 때문에 프록시였고 `@MockitoBean` 으로 바꾼 것은 아니었다(돌려 확인). 목을 부르는 테스트는 트랜잭션 · 캐시 · 재시도의 동작을 검사하지 못한다. 진짜 빈을 감싸 부르는 `@MockitoSpyBean` 은 프록시가 남았다(돌려 확인).
- **`@Import(진짜 클래스)`** — 진짜 빈을 하나 더 싣는다. 그 빈이 기대는 빈도 있어야 하므로 **의존의 사슬을 따라 올라간다**. `OrderService` 를 넣자 `OrderRepository` 가 없다고 실패했다. 기대는 것이 적은 빈이나 설정 클래스(`WebConfig`)를 넣을 때 쓴다 — 넷째 테스트에서 `X-Shop` 이 붙었다.
- **안쪽의 `@TestConfiguration`** — 찾은 메인 설정에 **더한다**. 손으로 만든 가짜(`FakeOrderService`)를 빈으로 넣을 때 쓴다.
- **안쪽의 `@Configuration` 은 메인 설정을 대신한다.** 컨텍스트에 내 빈은 `FakeOrderService` 하나뿐이었고 컨트롤러가 없어 같은 요청이 404 였다. 오류는 없다. 문서: "Unlike a nested @Configuration class, which would be used instead of your application’s primary configuration, a nested @TestConfiguration class is used in addition to your application’s primary configuration". 애너테이션 하나 차이로 테스트가 다른 애플리케이션을 검사한다.
- 위에 따로 둔 `@TestConfiguration` 클래스는 스캔에 걸리지 않는다. 쓰는 테스트에서 `@Import` 한다(문서 「Excluding Test Configuration」).

### (4) 데이터 슬라이스 — `@JdbcTest` 의 DB 와 롤백

```java
@JdbcTest @Import(OrderRepository.class) @TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class E4JdbcTest {
    @Test @Order(1) void insert()                  { orders.insert("pen"); … }
    @Test @Order(3) @Commit void insertAndCommit() { orders.insert("ink"); … }
    @Test @Order(5) @Transactional(propagation = Propagation.NOT_SUPPORTED) void notSupported() { orders.insert("cup"); … }
    // ② ④ ⑥ 은 읽기만 한다
}
```

```text
(위 (1)절과 같은 실행)
-- @JdbcTest
  컨텍스트: AnnotationConfigApplicationContext · 빈 정의 57개
  내 빈: [ShopApplication]
  서버: 없다 · MockMvc 빈: 없다 · DataSource: jdbc:h2:mem:<임의의 이름>
===== 명령: ./run.sh shop.E4JdbcTest shop.E4ReplaceNoneTest 2>/dev/null =====
-- @JdbcTest + @Import(OrderRepository.class)
  내 빈: [OrderRepository, ShopApplication] · DataSource: jdbc:h2:mem:<임의의 이름>
  ① insert("pen")        트랜잭션 열림 · 이 테스트 안에서 읽은 행: [pen]
  ② 다음 테스트            트랜잭션 열림 · 읽은 행: []
  ③ @Commit insert("ink") 트랜잭션 열림 · 읽은 행: [ink]
  ④ 다음 테스트            트랜잭션 열림 · 읽은 행: [ink]
  ⑤ NOT_SUPPORTED insert("cup") 트랜잭션 없음 · 읽은 행: [ink, cup]
  ⑥ 다음 테스트            트랜잭션 열림 · 읽은 행: [ink, cup]
-- @JdbcTest + @AutoConfigureTestDatabase(replace = NONE) · DataSource: jdbc:h2:mem:shopdb
(성공한 테스트 7개 · 실패 0건)
```

- `@JdbcTest` 는 `DataSource` · `JdbcTemplate` · 트랜잭션 매니저 쪽의 자동 설정만 켠다(부록 「Test Slices」의 목록). **내 `@Repository` 도 실리지 않는다.** 검사할 리포지토리는 `@Import` 로 넣는다. Spring Data 의 리포지토리를 싣는 슬라이스는 따로 있다(`@DataJdbcTest` · `@DataJpaTest` — 돌리지 않음).
- **DB 가 바뀐다.** `application.properties` 에 적은 `shopdb` 가 아니라 이름이 임의인 메모리 DB 다. Javadoc: "They also use an embedded in-memory database (replacing any explicit or usually auto-configured DataSource)". 설정한 DB 그대로 쓰려면 `@AutoConfigureTestDatabase(replace = Replace.NONE)` 이다(둘째 실행). `replace` 의 기본값과 진짜 DB 로 돌리는 법은 [`cs/testing/08`](../../../cs/testing/08-integration-tests-real-dependencies/2-summary.md) 에 있다.
- **테스트 메서드마다 트랜잭션이 열리고 끝나면 롤백된다.** `@JdbcTest` 에 `@Transactional` 이 붙어 있기 때문이다(4.2.1 의 소스). 문서: "By default, JDBC tests are transactional and roll back at the end of each test". ① 에서 넣은 행은 그 테스트 안에서는 보이고 ② 에는 없다. 그래서 테스트끼리 데이터를 치우지 않아도 된다.
- 남겨야 하면 `@Commit` 이다(③ → ④). 트랜잭션을 아예 열지 않으려면 `@Transactional(propagation = Propagation.NOT_SUPPORTED)` 다(⑤). 둘 다 **그 뒤의 테스트에 행이 남는다**(⑥) — 롤백이 해 주던 청소를 내가 해야 한다.
- `@BeforeEach` 는 테스트의 트랜잭션 안에서 돌고 `@BeforeAll` 은 밖에서 돈다(돌려 확인). 문서: "Method-level lifecycle methods — for example, methods annotated with JUnit Jupiter’s @BeforeEach or @AfterEach — are run within a test-managed transaction". `@BeforeAll` 에서 넣은 데이터는 롤백되지 않는다.

### (5) ★ 테스트가 여는 트랜잭션 — 롤백이 가리는 것

테스트 클래스에 `@Transactional` 을 달면 `@SpringBootTest` 에서도 (4)절처럼 메서드마다 트랜잭션이 열리고 롤백된다. 서비스는 [05번](../05-transaction-management-in-practice/2-summary.md)의 꼴이다.

```java
@Transactional public void place(String item)          { orders.insert(item); publisher.publishEvent(new OrderPlaced(item)); }  // MailListener 가 AFTER_COMMIT 에 받는다
@Transactional public void placeWithAudit(String item) { orders.insert(item); audit.record("tried " + item); }                  // record 는 REQUIRES_NEW
               public void placeAndNote(String item)   { orders.insert(item); audit.recordInCallerTransaction("noted " + item); } // @Transactional 을 빠뜨렸다 · 안쪽은 MANDATORY
```

```text
===== 명령: ./run.sh shop.E5TransactionalTest shop.E5PlainTest 2>/dev/null =====
-- @SpringBootTest + @Transactional (테스트 클래스에)
  ① place("pen") 뒤           트랜잭션 열림 · orders [pen] · audit [] · 보낸 메일 []
  ② 다음 테스트              트랜잭션 열림 · orders [] · audit [] · 보낸 메일 []
  ③ placeWithAudit("cup") 뒤  트랜잭션 열림 · orders [cup] · audit [tried cup] · 보낸 메일 []
  ④ 다음 테스트              트랜잭션 열림 · orders [] · audit [tried cup] · 보낸 메일 []
  ⑤ placeAndNote("bag") 뒤    트랜잭션 열림 · orders [bag] · audit [noted bag, tried cup] · 보낸 메일 []
  ⑥ @Commit place("ink") 뒤   트랜잭션 열림 · orders [ink] · audit [tried cup] · 보낸 메일 []
  ⑦ 다음 테스트              트랜잭션 열림 · orders [ink] · audit [tried cup] · 보낸 메일 [ink]
-- @SpringBootTest (테스트에 @Transactional 이 없다) · 같은 JVM 에서 이어 돌렸다
  ⑧ 시작할 때                트랜잭션 없음 · orders [ink] · audit [tried cup] · 보낸 메일 [ink]
  ⑨ placeAndNote("bag")      IllegalTransactionStateException
  ⑨ 그 뒤                    트랜잭션 없음 · orders [ink, bag] · audit [tried cup] · 보낸 메일 [ink]
  ⑩ place("box") 뒤          트랜잭션 없음 · orders [ink, bag, box] · audit [tried cup] · 보낸 메일 [ink, box]
(성공한 테스트 9개 · 실패 0건)
```

- 테스트가 연 트랜잭션은 **서비스의 `@Transactional` 보다 바깥**이다. 서비스의 `REQUIRED` 는 거기에 참여할 뿐이라, 서비스 메서드가 돌아와도 커밋되지 않는다. 문서: "Spring-managed and application-managed transactions typically participate in test-managed transactions". 그래서 운영과 달라지는 것이 셋이다.
- **첫째 — 커밋 뒤의 일이 일어나지 않는다.** `place` 가 낸 이벤트의 `AFTER_COMMIT` 리스너는 돌지 않았다(① ②의 "보낸 메일 []"). 커밋이 없었기 때문이다. `@Commit` 을 단 ⑥ 도 메서드 안에서는 아직이고, 메서드가 끝난 뒤에야 돌았다(⑦). 커밋 뒤의 동작은 롤백되는 테스트로는 검사할 수 없다. 테스트 안에서 커밋시키려면 `TestTransaction.flagForCommit()` 뒤에 `TestTransaction.end()` 를 부른다 — 그 자리에서 리스너가 돌았다(돌려 확인).
- **둘째 — `REQUIRES_NEW` 는 롤백되지 않는다.** `audit.record` 는 제 트랜잭션으로 커밋되므로 테스트가 롤백돼도 남는다(④ 의 `tried cup`). 이 행은 같은 DB 를 쓰는 뒤의 테스트에 보인다. 문서가 조심하라는 것이 이것이다: "you should use caution if Spring-managed or application-managed transactions are configured with any propagation type other than REQUIRED or SUPPORTS".
- **셋째 — 빠뜨린 `@Transactional` 이 가려진다.** `placeAndNote` 는 트랜잭션 없이 `MANDATORY` 인 메서드를 부른다. 운영에서는 `IllegalTransactionStateException` 이고 첫 `INSERT` 는 이미 확정돼 남는다(⑨). 그런데 `@Transactional` 테스트에서는 **테스트의 트랜잭션이 그 자리를 채워** 통과한다(⑤). 테스트가 초록인데 운영에서 깨진다.
- 테스트에 `@Transactional` 이 없으면 서비스의 트랜잭션이 운영처럼 제대로 커밋되고 리스너도 돈다(⑩). 대신 **행이 남는다** — ⑧ 은 앞 클래스가 커밋한 행을 보고 시작했다. 같은 컨텍스트 · 같은 DB 를 다시 쓰기 때문이다((6)절). 치우는 일은 테스트의 몫이다([`cs/testing/11`](../../../cs/testing/11-test-data-and-fixtures/2-summary.md)).
- 롤백은 **테스트의 스레드**에서 한 일에만 미친다. `assertTimeoutPreemptively` 는 다른 스레드에서 돌리므로 그 안에서 넣은 행은 테스트가 롤백돼도 남았다(돌려 확인). 문서: "any actions performed within the current test method will not be invoked within the test-managed transaction". 서버를 띄운 테스트도 같은 까닭으로 롤백되지 않는다((8)절).

### (6) ★ 컨텍스트 캐시 — 설정이 같으면 다시 쓴다

테스트 클래스 열셋을 한 JVM 에서 차례로 돌리며, 주입받은 컨텍스트가 같은 객체인지와 `ShopApplication` 이 만들어진 횟수를 찍었다.

```text
===== 명령: ./run.sh shop.E6SameA shop.E6SameB shop.E6Property shop.E6Profile shop.E6MockA shop.E6MockSame shop.E6MockB shop.E6MockOther shop.E6WebA shop.E6WebB shop.E6RandomPort shop.E6SameB shop.E6Dirty shop.E6SameC 2>/dev/null =====
  A  @SpringBootTest                                           컨텍스트 #1 (새로 떴다) · 지금까지 뜬 수 1
  B  @SpringBootTest                                           컨텍스트 #1             · 지금까지 뜬 수 1
  C  @SpringBootTest(properties = "shop.mode=fast")            컨텍스트 #2 (새로 떴다) · 지금까지 뜬 수 2
  D  @SpringBootTest + @ActiveProfiles("test")                 컨텍스트 #3 (새로 떴다) · 지금까지 뜬 수 3
  E  @SpringBootTest + @MockitoBean OrderService service       컨텍스트 #4 (새로 떴다) · 지금까지 뜬 수 4
  F  @SpringBootTest + @MockitoBean OrderService service       컨텍스트 #4             · 지금까지 뜬 수 4
    E 가 정해 둔 find(1) 의 답이 남아 있나: false
  G  @SpringBootTest + @MockitoBean OrderService orderService  컨텍스트 #5 (새로 떴다) · 지금까지 뜬 수 5
  H  @SpringBootTest + @MockitoBean OrderRepository orders     컨텍스트 #6 (새로 떴다) · 지금까지 뜬 수 6
  I  @WebMvcTest(OrderController.class) + @MockitoBean …       컨텍스트 #7 (새로 떴다) · 지금까지 뜬 수 7
  J  @WebMvcTest(HealthController.class)                       컨텍스트 #8 (새로 떴다) · 지금까지 뜬 수 8
  K  @SpringBootTest(webEnvironment = RANDOM_PORT)             컨텍스트 #9 (새로 떴다) · 지금까지 뜬 수 9
  B  @SpringBootTest                                           컨텍스트 #1             · 지금까지 뜬 수 9
  L  @SpringBootTest + @DirtiesContext                         컨텍스트 #1             · 지금까지 뜬 수 9
  M  @SpringBootTest                                           컨텍스트 #10 (새로 떴다) · 지금까지 뜬 수 10
(성공한 테스트 14개 · 실패 0건)
```

- 컨텍스트는 테스트 클래스마다 새로 뜨지 않는다. 문서: "that context is cached and reused for all subsequent tests that declare the same unique context configuration within the same test suite". 설정이 같은 A 와 B 는 같은 객체를 받았다. **빈도 그 안의 상태도 DB 도 함께 쓴다.**
- 무엇이 "같은 설정"인가가 전부다. 문서가 캐시의 키로 꼽는 것은 설정 클래스 · 활성 프로필 · 테스트 프로퍼티 · 컨텍스트 커스터마이저 들이고, 커스터마이저에는 `@MockitoBean` 같은 빈 덮어쓰기와 Boot 의 테스트 기능이 든다. 그래서 프로퍼티 하나(C) · 프로필(D) · 목 하나(E) · 다른 컨트롤러를 고른 슬라이스(I 와 J) · 웹 환경(K)이 저마다 **새 컨텍스트**를 띄웠다.
- **목의 필드 이름까지 키에 든다.** (`@MockitoBean(name = "…")` 으로 빈의 이름을 적으면 필드 이름은 보지 않는다 — 돌려 확인.) 같은 타입을 목으로 바꾼 E 와 G 는 필드 이름(`service` · `orderService`)만 다른데 따로 떴다. 이름까지 같은 F 는 E 의 것을 다시 썼다. 문서: "Qualifiers, including the name of a field, are used to determine if a separate ApplicationContext needs to be created". 테스트마다 목의 조합이 다르면 그 수만큼 컨텍스트가 뜨고 테스트 묶음이 느려진다. 공통 목을 부모 클래스나 합성 애너테이션 하나로 모으면 줄어든다.
- `@DirtiesContext` 는 쓰던 컨텍스트를 캐시에서 빼고 닫는다. L 은 #1 을 다시 썼지만 끝난 뒤 닫았으므로, 같은 설정의 M 이 새로 띄웠다. 문서: "it is removed from the testing framework’s cache and closed". 상태를 더럽힌 테스트 뒤에 쓰지만 값은 컨텍스트를 한 번 더 띄우는 시간이다.
- 캐시에는 상한이 있다. 문서: "The size of the context cache is bounded with a default maximum size of 32", 넘치면 가장 오래 안 쓴 것부터 닫는다. `-Dspring.test.context.cache.maxSize=1` 로 A → C → B 를 돌리자 B 가 A 의 것을 다시 쓰지 못하고 셋째 컨텍스트를 띄웠다(돌려 확인).
- 캐시는 **JVM 하나 안의 정적 변수**다. 빌드 도구가 테스트 클래스마다 프로세스를 새로 띄우면 캐시는 없는 것과 같다(문서 「Test suites and forked processes」). 지금 몇 개가 떴는지는 `org.springframework.test.context.cache` 의 로그 수준을 `DEBUG` 로 올리면 찍힌다 — `size = 2, maxSize = 32, … hitCount = 38, missCount = 2` 꼴이다(돌려 확인). 캐시를 찾고 넣는 소스는 [`opensource/spring-framework` 의 테스트 컨텍스트](../../../opensource/spring-framework/architecture/test-context/README.md)에 있다.

### (7) 메인 클래스에 적은 설정은 슬라이스에도 실린다

```java
@SpringBootApplication @ComponentScan("depot") public class DepotApplication { }          // 패키지 depot — 스캔할 패키지를 직접 적었다
@Service class StockService { … }     @RestController class StockController { … }     @Configuration class DepotSchedulingConfig { }
@WebMvcTest class E7ScanTest { … }                                                        // 목을 하나도 넣지 않았다
```

```text
===== 명령: ./run.sh depot.E7ScanTest depotfixed.E7ScanTest 2>/dev/null =====
-- 패키지 depot 의 @WebMvcTest
  내 빈: [DepotApplication, DepotSchedulingConfig, StockController, StockService]
-- 패키지 depotfixed 의 @WebMvcTest
  내 빈: [DepotApplication, StockController, StockService] · StockService 는 목인가: true
(성공한 테스트 2개 · 실패 0건)
```

- 슬라이스도 **메인 클래스를 설정으로 삼는다**((2)절). 메인 클래스에 내가 더 붙인 설정은 어느 슬라이스에나 따라온다.
- 메인 클래스에 `@ComponentScan` 을 직접 적으면 **슬라이스의 경계가 사라진다**. `@WebMvcTest` 인데 `@Service` 와 `@Configuration` 이 실렸다. `@SpringBootApplication` 안의 `@ComponentScan` 에 제외 필터 둘(`TypeExcludeFilter` · `AutoConfigurationExcludeFilter`)이 붙어 있고(4.2.1 의 소스) 슬라이스는 그 필터로 빈을 걸러 내는데, 내가 적은 `@ComponentScan` 이 그것을 덮기 때문이다. 문서: "If you are using an explicit @ComponentScan directive on your @SpringBootApplication-annotated class, be aware that those filters will be disabled".
- 이때 실패는 엉뚱한 자리에서 난다. `@Service` 가 실리면 그것이 기대는 리포지토리와 `JdbcTemplate` 까지 요구해, "웹 테스트인데 DB 의 빈이 없다"는 오류가 된다. 서비스를 `@MockitoBean` 으로 바꿔도 리포지토리는 여전히 스캔돼 같은 오류였다(돌려 확인).
- 고치는 길은 둘이다. `@ComponentScan` 을 **다른 `@Configuration` 클래스로 옮기거나**(문서가 권한다 — 슬라이스는 보통의 `@Configuration` 을 스캔하지 않으므로 따라오지 않는다), 같은 필터 둘을 내 `@ComponentScan` 에 다시 적는다. 뒤의 길로 고친 `depotfixed` 에서는 `@Service` 가 다시 빠져 목으로 채워야 했다.
- `@EnableScheduling` · `@EnableJdbcAuditing` 같은 `@Enable…` 도 같다. 메인 클래스에 달면 모든 슬라이스가 그것을 켜려 한다. 문서의 예: "any slice test actually tries to enable Mongo auditing, which is definitely not what you want to do". 메인 클래스에는 `@SpringBootApplication` 만 두고 나머지는 영역마다의 `@Configuration` 에 둔다(돌리지 않음 — 문서의 문장만 옮겼다).

### (8) 서버 없는 요청과 서버 있는 요청 — MockMvc 가 보지 못하는 것

```java
@SpringBootTest @AutoConfigureMockMvc                                   class E8MockTest   { @Autowired MockMvcTester mvc; … }
@SpringBootTest(webEnvironment = RANDOM_PORT) @AutoConfigureRestTestClient class E8ServerTest { @Autowired RestTestClient client; … }
// GET /orders/99 — 서비스가 OrderNotFoundException 을 던지고 OrderAdvice 가 받는다 · GET /nothing — 그런 경로가 없다
// GET /boom — BrokenController 가 IllegalStateException 을 던지고 받는 @ExceptionHandler 가 없다
```

```text
===== 명령: ./run.sh shop.E8MockTest shop.E8ServerTest 2>/dev/null =====
-- @SpringBootTest + @AutoConfigureMockMvc (서버 없음)
  GET /orders/99 → 상태 404 · 본문 order 99 not found · X-Request-Id r-1 · X-Shop 1
  GET /nothing   → 상태 404 · 본문 (없음) · X-Request-Id r-1 · X-Shop 1
  GET /boom      → 풀리지 않은 예외 ServletException
  GET /boom (MockMvc.perform) → perform 이 던졌다: ServletException · 뿌리 예외 IllegalStateException — 재고 서버가 답하지 않는다
-- @SpringBootTest(webEnvironment = RANDOM_PORT) + RestTestClient (서버가 떠 있다)
  GET /orders/99 → 상태 404 · 본문 order 99 not found · X-Request-Id r-1 · X-Shop 1
  GET /nothing   → 상태 404 · 본문 {"timestamp":"…","status":404,"error":"Not Found","path":"/nothing"} · X-Request-Id r-1 · X-Shop 1
  GET /boom      → 상태 500 · 본문 {"timestamp":"…","status":500,"error":"Internal Server Error","path":"/boom"} · X-Request-Id r-1 · X-Shop 1
(성공한 테스트 2개 · 실패 0건)
```

- `MockMvc` 는 서버 없이 `DispatcherServlet` 을 직접 부른다. 문서: "It does that by invoking the DispatcherServlet and passing "mock" implementations of the Servlet API". 필터 · 인터셉터 · 어드바이스는 진짜다. `@ExceptionHandler` 가 받은 예외(`/orders/99`)는 두 쪽의 결과가 같다.
- 갈리는 것은 **MVC 가 풀지 못하고 컨테이너로 넘긴 것**이다([04번](../04-mvc-request-lifecycle/2-summary.md) (6)절의 마지막 오류 쪽). 서버가 있으면 Tomcat 이 `/error` 로 다시 보내 Boot 의 오류 응답(JSON)이 나온다. `MockMvc` 에는 그 "다시 보내기"가 없어 404 의 본문이 비었고, 풀리지 않은 예외는 **응답이 되지 않고 테스트로 던져졌다**. 문서: "since mocking occurs at the Spring MVC layer, code that relies on lower-level servlet container behavior cannot be directly tested with MockMvc". 클라이언트가 실제로 받는 500 의 꼴은 서버를 띄워야 보인다.
- 트랜잭션도 갈린다. `MockMvc` 의 요청은 **테스트의 스레드**에서 돈다. 테스트에 `@Transactional` 이 있으면 컨트롤러가 부른 서비스도 그 트랜잭션에 참여해 함께 롤백된다((5)절의 세 가지가 그대로 따라온다).
- 서버를 띄우면 요청은 **서버의 스레드**에서 돈다. `RANDOM_PORT` 테스트에 `@Transactional` 을 달고 테스트가 직접 넣은 행과 HTTP 로 넣은 행을 견주자, 다음 테스트에는 HTTP 로 넣은 것만 남았다(`E5RandomPortTest` — 돌려 확인). 문서: "Any transaction initiated on the server does not roll back in this case". 서버를 띄운 테스트에서 `@Transactional` 은 테스트가 직접 한 일만 되돌린다.
- 서버를 띄운 테스트의 클라이언트로 여기서는 `RestTestClient` 를 썼다(Spring Framework 7.0 부터 · `@AutoConfigureRestTestClient`). `spring-webflux` 가 있으면 `WebTestClient` 도 쓸 수 있다(문서). 상대 경로를 띄운 서버의 포트로 보낸다. Boot 4 에서 테스트 지원이 모듈로 갈린 것은 [`history/spring/boot-4.x`](../../../history/spring/boot-4.x/post.md) 에 있다.

## 문법 — 형태와 규칙

| 하려는 일 | 쓰는 것 | 규칙 |
|---|---|---|
| 애플리케이션 전체를 띄운다 | `@SpringBootTest` | 메인 클래스를 테스트의 패키지에서 위로 찾는다. 기본은 서버 없음(`MOCK`) |
| 웹 층만 띄운다 | `@WebMvcTest(컨트롤러.class)` | 컨트롤러 · 어드바이스 · 필터 들만. `@Service` · 보통의 `@Configuration` 은 없다. `MockMvc` 가 실린다 |
| JDBC 층만 띄운다 | `@JdbcTest` | 메모리 DB 로 바뀐다. `@Repository` 도 없다. 메서드마다 롤백 |
| 빠진 빈을 목으로 채운다 | `@MockitoBean` | 메서드마다 비워진다. 프록시가 아니다. 필드 이름이 캐시 키에 든다 |
| 진짜 빈 · 설정을 더 싣는다 | `@Import(X.class)` · 안쪽 `@TestConfiguration` | 안쪽 `@Configuration` 은 메인 설정을 대신한다 |
| 테스트가 쓴 것을 되돌린다 | 테스트에 `@Transactional` | 같은 스레드에서 테스트의 트랜잭션에 참여한 것만(`REQUIRES_NEW` 는 남는다). 남기려면 `@Commit` |
| 서버 없이 요청한다 | `MockMvc` · `MockMvcTester`(`@AutoConfigureMockMvc`) | 컨테이너의 오류 쪽은 없다 |
| 서버를 띄워 요청한다 | `webEnvironment = RANDOM_PORT` + `RestTestClient` | 서버의 트랜잭션은 롤백되지 않는다 |
| 컨텍스트를 버린다 | `@DirtiesContext` | 다음 테스트가 새로 띄운다 |

## 어디서 틀리나

### 1. ★ 슬라이스 테스트가 초록이니 그 설정으로 운영도 돈다고 믿는다

- 슬라이스에는 보통의 `@Configuration` 이 `@Bean` 으로 등록한 인터셉터 · 변환기가 없다((2)절). 정해 주지 않은 목은 빈 값을 돌려주고 200 이 된다. 슬라이스는 "이 컨트롤러가 이 입력을 이렇게 바꾸는가"까지만 말한다. 조립이 맞는지는 전체를 띄운 테스트 몇 개가 본다.

### 2. ★ 테스트에 `@Transactional` 을 달아 두고 트랜잭션의 동작을 검사한다

- 빠뜨린 `@Transactional` 이 가려지고, 커밋 뒤의 리스너는 돌지 않고, `REQUIRES_NEW` 의 행은 남는다((5)절). 트랜잭션의 경계 자체를 보는 테스트에는 달지 않고 데이터를 직접 치운다.

### 3. 테스트마다 목의 조합을 다르게 적는다

- 조합마다, 필드 이름마다 컨텍스트가 새로 뜬다((6)절). 느려진 묶음은 캐시 통계의 `missCount` 부터 본다.

### 4. 안쪽 클래스에 `@Configuration` 을 적는다

- 메인 설정이 통째로 빠지고 오류 없이 404 가 된다((3)절). 더하려는 것이면 `@TestConfiguration` 이다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 메인 설정을 테스트의 패키지에서 위로 찾는다 · 기본으로 서버를 띄우지 않는다 | 문서의 보장 | Boot 참조 문서 「Detecting Test Configuration」 · 「Testing Spring Boot Applications」 |
| `@SpringBootTest` 만으로는 `MockMvc` 빈이 없다 | 이 PC의 관찰 | (1)절. 문서는 `@AutoConfigureMockMvc` 와 함께 쓸 수 있다고만 적는다 |
| 슬라이스는 스캔하는 종류와 자동 설정을 줄인다 · `@WebMvcTest` 가 건지는 종류 · `@Configuration` 은 빠진다 | 문서의 보장 | 「Auto-configured Tests」 · 「Auto-configured Spring MVC Tests」 · 「User Configuration and Slicing」 |
| `WebMvcConfigurer` 를 구현한 `@Configuration` 클래스는 `@WebMvcTest` 에 실린다 | 구현(이 판) | 4.2.1 의 소스 `WebMvcTypeExcludeFilter`(건지는 타입의 목록) · 돌려 확인 |
| 빠진 빈을 쓰면 컨텍스트가 뜨지 못하고 뿌리 예외가 `NoSuchBeanDefinitionException` 이다 | 이 PC의 관찰 | (2)절 |
| `@MockitoBean` 은 없으면 만든다 · 메서드마다 비운다 · 프록시가 아니다 · 필드 이름이 컨텍스트를 가른다 | 문서의 보장 | Framework 참조 문서 「@MockitoBean and @MockitoSpyBean」 · `@MockitoBean` 의 Javadoc |
| Boot 4.2.1 에 `@MockBean` 클래스가 없다 | 이 PC의 관찰 | jar 의 목록을 보았다 |
| 안쪽 `@Configuration` 은 메인 설정을 대신하고 `@TestConfiguration` 은 더한다 | 문서의 보장 | 「Detecting Test Configuration」 |
| 안쪽 `@Configuration` 으로 컨트롤러가 빠져도 오류 없이 404 다 | 이 PC의 관찰 | (3)절 |
| `@JdbcTest` 는 메모리 DB 로 바꾸고 메서드마다 롤백한다 · `@BeforeEach` 는 그 트랜잭션 안이다 | 문서의 보장 | `@JdbcTest` 의 Javadoc · Framework 참조 문서 「Transaction Management」 |
| `@JdbcTest` 가 롤백하는 것은 애너테이션에 `@Transactional` 이 붙어 있어서다 · `@SpringBootApplication` 의 `@ComponentScan` 에 제외 필터 둘이 있다 · 테스트가 설정 클래스를 스스로 대면 메인 설정을 찾지 않는다 | 구현(이 판) | 4.2.1 의 소스 `JdbcTest` · `SpringBootApplication` · `SpringBootTestContextBootstrapper.getOrFindConfigurationClasses` |
| 테스트의 트랜잭션에 서비스의 것이 참여한다 · `REQUIRED` · `SUPPORTS` 밖의 전파는 조심하라 | 문서의 보장 | 「Transaction Management」 |
| 롤백되는 테스트에서 `AFTER_COMMIT` 리스너가 돌지 않는다 · 빠뜨린 `@Transactional` 이 가려진다 | 이 PC의 관찰 | (5)절. 문서의 문장(참여한다)에서 따라 나오지만 이렇게 적은 문장은 찾지 못했다 |
| 설정이 같으면 컨텍스트를 다시 쓴다 · 키에 드는 것 · 상한 32 · `@DirtiesContext` | 문서의 보장 | 「Context Caching」 · 「@DirtiesContext」 |
| 메인 클래스의 `@ComponentScan` 이 슬라이스의 필터를 끈다 | 문서의 보장 | 「Detecting Test Configuration」 · 「User Configuration and Slicing」 |
| `MockMvc` 는 컨테이너의 오류 쪽을 타지 않는다 · 서버의 트랜잭션은 롤백되지 않는다 | 문서의 보장 | 「Testing With a Mock Environment」 · 「Testing Spring Boot Applications」 |
| `MockMvc` 에서 404 의 본문이 비고 풀리지 않은 예외가 테스트로 던져진다 | 이 PC의 관찰 | (8)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 쓰지 않는다 |
|---|---|---|
| 경로 · 인자 풀기 · 상태 코드 · 본문의 꼴 | `@WebMvcTest(컨트롤러.class)` + `@MockitoBean` | `@SpringBootTest` |
| SQL 이 맞는가 | `@JdbcTest` + `@Import(리포지토리)`(DB 의 차이가 걸리면 진짜 DB) | 리포지토리를 목으로 |
| 서비스의 분기 | Spring 없이 `new` 와 가짜 | 컨텍스트를 띄우는 테스트 |
| 조립 · 설정 · 트랜잭션의 경계 | `@SpringBootTest` 몇 개(테스트에 `@Transactional` 없이) | 슬라이스 · `@Transactional` 테스트 |
| 오류 응답의 실제 꼴 · 서블릿 필터와 컨테이너 | `RANDOM_PORT` | `MockMvc` |

## 핵심 문장

- `@SpringBootTest` 는 테스트의 패키지에서 위로 메인 클래스를 찾아 전부 띄운다. 슬라이스는 같은 메인 클래스에서 스캔하는 종류와 자동 설정만 줄인다 — `@WebMvcTest` 에 `@Service` 와 보통의 `@Configuration` 은 없다.
- 빠진 빈은 `@MockitoBean`(목) · `@Import`(진짜) · `@TestConfiguration`(내가 만든 것)으로 채운다. 안쪽의 `@Configuration` 은 더하지 않고 메인 설정을 대신한다.
- 테스트의 `@Transactional` 은 서비스의 트랜잭션을 제 안에 넣고 롤백한다. 그래서 커밋 뒤의 일은 일어나지 않고, `REQUIRES_NEW` 와 다른 스레드의 일은 되돌려지지 않으며, 빠뜨린 `@Transactional` 이 가려진다.
- 컨텍스트는 설정이 같으면 다시 쓰인다. 프로퍼티 · 프로필 · 목의 조합과 필드 이름 · 웹 환경이 다르면 새로 뜬다. 다시 쓰이는 컨텍스트는 상태와 DB 도 함께 쓴다.
- `MockMvc` 는 MVC 까지만 돈다. 컨테이너가 만드는 오류 응답과 서버 스레드의 트랜잭션은 서버를 띄워야 보인다.

## 관련 자료

- [`../README.md`](../README.md) — Spring 주제 목록(이 주제는 06번) · [04번 MVC 요청의 수명](../04-mvc-request-lifecycle/2-summary.md)(컨테이너로 넘어가는 예외 · 오류 쪽) · [05번 트랜잭션 관리의 실제](../05-transaction-management-in-practice/2-summary.md)(전파 · 커밋 뒤의 리스너)
- [`playground/java/java-spring/15`](../../../playground/java/java-spring/15-spring-test/2-summary.md) — 단위 · 슬라이스 · 통합의 구도와 `MockMvc` 의 문법 · [`cs/testing/08`](../../../cs/testing/08-integration-tests-real-dependencies/2-summary.md) — 진짜 DB 로 하는 통합 테스트와 `replace` 의 기본값 · [`cs/testing/03`](../../../cs/testing/03-test-doubles/2-summary.md) — 테스트 대역 · [`cs/testing/11`](../../../cs/testing/11-test-data-and-fixtures/2-summary.md) — 테스트 데이터를 치우는 법
- [`opensource/spring-framework` 의 테스트 컨텍스트](../../../opensource/spring-framework/architecture/test-context/README.md) — 컨텍스트 캐시와 `TestExecutionListener` 를 소스로 · [`history/spring/boot-1.x`](../../../history/spring/boot-1.x/post.md) — 슬라이스가 들어온 1.4 · [`history/spring/boot-4.x`](../../../history/spring/boot-4.x/post.md) — 테스트 모듈이 갈린 4.0
- Spring Boot 참조 문서(4.2.1) — [Testing Spring Boot Applications](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html) · [Test Slices](https://docs.spring.io/spring-boot/appendix/test-auto-configuration/slices.html)
- Spring Framework 참조 문서(7.1.1) — [Context Caching](https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/ctx-management/caching.html) · [Transaction Management](https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/tx.html) · [@MockitoBean and @MockitoSpyBean](https://docs.spring.io/spring-framework/reference/testing/annotations/integration-spring/annotation-mockitobean.html) · [Bean Overriding in Tests](https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/bean-overriding.html) · [@DirtiesContext](https://docs.spring.io/spring-framework/reference/testing/annotations/integration-spring/annotation-dirtiescontext.html) · [Context Pausing](https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/ctx-management/context-pausing.html) · [MockMvc Overview](https://docs.spring.io/spring-framework/reference/testing/mockmvc/overview.html)
- Javadoc — [`@MockitoBean`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/test/context/bean/override/mockito/MockitoBean.html) · [`TestTransaction`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/test/context/transaction/TestTransaction.html)
- Spring Boot 소스(태그 `v4.2.1`) — [`SpringBootApplication`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/core/spring-boot-autoconfigure/src/main/java/org/springframework/boot/autoconfigure/SpringBootApplication.java) · [`SpringBootTestContextBootstrapper`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/core/spring-boot-test/src/main/java/org/springframework/boot/test/context/SpringBootTestContextBootstrapper.java) · [`WebMvcTest`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/module/spring-boot-webmvc-test/src/main/java/org/springframework/boot/webmvc/test/autoconfigure/WebMvcTest.java) · [`WebMvcTypeExcludeFilter`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/module/spring-boot-webmvc-test/src/main/java/org/springframework/boot/webmvc/test/autoconfigure/WebMvcTypeExcludeFilter.java) · [`JdbcTest`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/module/spring-boot-jdbc-test/src/main/java/org/springframework/boot/jdbc/test/autoconfigure/JdbcTest.java) · [`TestConfiguration`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/core/spring-boot-test/src/main/java/org/springframework/boot/test/context/TestConfiguration.java)

## 용어 풀이

- **슬라이스(slice)** — 한 층에 필요한 빈만 싣는 테스트용 컨텍스트. `@WebMvcTest` · `@JdbcTest` 들이 만든다.
- **목(mock)** — 정해 준 대로만 답하는 가짜 객체. `@MockitoBean` 이 컨텍스트 안의 빈을 이것으로 바꾼다.
- **컨텍스트 캐시(context cache)** — 테스트 프레임워크가 띄운 컨텍스트를 설정을 키로 담아 두고 다시 쓰는 저장소.
- **테스트가 관리하는 트랜잭션(test-managed transaction)** — 테스트 메서드의 앞에서 열고 끝에서 롤백하는 트랜잭션.

## 더 들어가면

- Spring Framework 7.0 부터 캐시에 있는 컨텍스트는 쓰이지 않는 동안 **멈춰 둘** 수 있다. 문서: "may be paused when it is no longer actively in use and automatically restarted the next time the context is retrieved from the cache". 기본값은 다음에 꺼낼 컨텍스트가 다른 것일 때만 멈추는 `ON_CONTEXT_SWITCH` 다. 스케줄된 작업이나 메시지 리스너가 다른 테스트 도중에 도는 일을 막는다(돌리지 않음).
- JPA 에서는 롤백되는 테스트가 하나 더 가린다 — 쓰기가 DB 에 나가기 전에 롤백되면 제약 위반이 드러나지 않는다. 문서의 예는 손으로 `flush()` 를 부른다: "Manual flush is required to avoid false positive in test"(돌리지 않음 — 이 글은 JDBC 다).

## 실행 환경

**기준 소스** — Spring Boot 참조 문서 4.2.1(쪽의 `version` 이 4.2.1 인 것을 확인했다)의 「Testing Spring Boot Applications」와 부록 「Test Slices」, Spring Framework 참조 문서 7.1.1 의 위 「관련 자료」 일곱 쪽과 `@Commit` · `@Rollback` 의 쪽, Javadoc 의 `@MockitoBean` · `MockReset` · `TestTransaction`(머리는 `@MockitoBean` 이 "Spring Framework 7.1.0 API", 나머지가 7.1.1 이었다), Spring Boot 태그 `v4.2.1` 의 소스 아홉(소스에 적힌 Javadoc 포함)과 Spring Framework 태그 `v7.1.1` 의 `RestTestClient`. 같은 날 Maven Central 의 최신 판은 `spring-boot` 4.2.1 · `spring-test` 7.1.1 이었다. H2 · JUnit · Mockito 는 최신 판이 아니라 Boot 4.2.1 이 정해 준 판이다.\
**실행 검증** — 출력은 전부 「이 판」에서 실제로 돌려 받은 것이고 글자는 고치지 않았다. 다만 (1) · (2) · (4)절은 한 실행의 줄을 절마다 나눠 실었고 명령 줄에 그렇게 적었다. 소스는 그 절이 쓰는 줄만 옮겼다(`…` 는 줄인 자리다). "돌려 확인"이라 적은 것은 출력을 싣지 않고 결과만 적은 실행이다. "돌리지 않음"이라 적은 것(`@DataJdbcTest` · `@DataJpaTest` · 메인 클래스의 `@Enable…` · 컨텍스트 멈춤 · JPA 의 `flush`)은 문서의 문장만 옮겼다.\
**판** — 구현 층과 관찰 층에 넣은 것(「구현 세부사항 대 언어 보장」의 표)은 Boot 4.2.1 에서 본 것이다. 빈의 수와 오류 문구는 판마다 다르다.
