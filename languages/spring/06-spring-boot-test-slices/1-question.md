# spring/06 — Spring Boot 테스트 슬라이스 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 소스는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 애플리케이션(패키지 `q1` · Spring Boot 4.2 · 클래스패스에 H2 가 있다)에 테스트 클래스 넷이 같은 패키지에 있다. 테스트마다 ① 컨텍스트가 뜨는가 ② 내 클래스 일곱(`LibraryApplication` · `BookController` · `BookAdvice` · `BookService` · `BookRepository` · `IsbnFormatter` · `TraceFilter`) 가운데 빈으로 있는 것 ③ `MockMvc` 빈과 `DataSource` 빈이 있는가를 적어라. 실패하는 테스트는 어느 것이고 뿌리 예외는 무엇을 말하는가?

```java
@SpringBootApplication
class LibraryApplication { }

@RestController
class BookController {
    private final BookService service;
    BookController(BookService service) { this.service = service; }
    @GetMapping("/books/{id}") String title(@PathVariable long id) { return service.title(id); }
}

@RestControllerAdvice
class BookAdvice {
    @ExceptionHandler(IllegalArgumentException.class) String badRequest(IllegalArgumentException exception) { return "bad"; }
}

@Service
class BookService {
    private final BookRepository repository;
    BookService(BookRepository repository) { this.repository = repository; }
    String title(long id) { return repository.title(id); }
}

@Repository
class BookRepository {
    private final JdbcTemplate jdbc;
    BookRepository(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    String title(long id) { return jdbc.queryForObject("SELECT note FROM ledger WHERE id = ?", String.class, id); }
}

@Component
class IsbnFormatter { }

@Component
class TraceFilter implements jakarta.servlet.Filter {
    @Override public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException { chain.doFilter(request, response); }
}

// (가)
@SpringBootTest
class FullTest { @Autowired ApplicationContext context; @Test void beans() { … } }

// (나)
@WebMvcTest
class WebTest { @Autowired ApplicationContext context; @MockitoBean BookService service; @Test void beans() { … } }

// (다)
@JdbcTest
class JdbcSliceTest { @Autowired ApplicationContext context; @Test void beans() { … } }

// (라)
@JdbcTest
class RepositoryTest { @Autowired ApplicationContext context; @Autowired BookRepository repository; @Test void beans() { … } }
```

2. (예측) 아래 테스트의 네 메서드가 `@Order` 의 차례로 돈다. (가) ~ (마)의 요청마다 상태 코드와 본문을 적어라. (나)와 (다)에서 `service` 에는 무엇이 정해져 있는가? 이 테스트가 (나)에서 상태 코드만 확인한다면 무엇을 놓치는가?

```java
record CartView(long id, String owner) { }

class CartNotFoundException extends RuntimeException {
    CartNotFoundException(long id) { super("no cart " + id); }
}

@Service
class CartService {
    CartView find(long id) { … }     // DB 를 읽는다
    int total(long id) { … }         // DB 를 읽는다
}

@RestController
class CartController {
    private final CartService service;
    CartController(CartService service) { this.service = service; }
    @GetMapping("/carts/{id}") CartView find(@PathVariable long id) { return service.find(id); }
    @GetMapping("/carts/{id}/total") String total(@PathVariable long id) { return "total " + service.total(id); }
}

@RestController
class CouponController {
    @GetMapping("/coupons/{id}") String coupon(@PathVariable long id) { return "coupon " + id; }
}

@RestControllerAdvice
class CartAdvice {
    @ExceptionHandler(CartNotFoundException.class)
    @ResponseStatus(HttpStatus.NOT_FOUND)
    String notFound(CartNotFoundException exception) { return exception.getMessage(); }
}

@WebMvcTest(CartController.class)
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class CartControllerTest {
    @Autowired MockMvcTester mvc;
    @MockitoBean CartService service;

    @Test @Order(1) void found() {
        given(service.find(1L)).willReturn(new CartView(1L, "kim"));
        // (가) GET /carts/1
    }
    @Test @Order(2) void again() {
        // (나) GET /carts/1
        // (다) GET /carts/1/total
    }
    @Test @Order(3) void missing() {
        given(service.find(7L)).willThrow(new CartNotFoundException(7L));
        // (라) GET /carts/7
    }
    @Test @Order(4) void coupon() {
        // (마) GET /coupons/1
    }
}
```

3. (예측) 같은 컨트롤러를 검사하는 테스트 클래스 넷이 있다. 테스트마다 컨텍스트가 뜨는가, 뜬다면 `GET /prices/2` 의 상태 코드와 본문은 무엇인가? (다)와 (라)는 애너테이션 하나만 다르다 — 결과가 갈리는 까닭은 무엇인가?

```java
@SpringBootApplication
class PriceApplication { }

@Component
class RateClient {
    int rate() { return 1300; }
}

@Service
class PriceService {
    private final RateClient rates;
    PriceService(RateClient rates) { this.rates = rates; }
    int won(int dollars) { return dollars * rates.rate(); }
}

@RestController
class PriceController {
    private final PriceService service;
    PriceController(PriceService service) { this.service = service; }
    @GetMapping("/prices/{dollars}") String won(@PathVariable int dollars) { return service.won(dollars) + " won"; }
}

// (가)
@WebMvcTest(PriceController.class)
@Import(PriceService.class)
class ImportOneTest { @Autowired MockMvcTester mvc; … }

// (나)
@WebMvcTest(PriceController.class)
@Import({ PriceService.class, RateClient.class })
class ImportBothTest { @Autowired MockMvcTester mvc; … }

// (다)
@WebMvcTest(PriceController.class)
class TestConfigurationTest {
    @TestConfiguration
    static class Fakes {
        @Bean PriceService priceService() { return new PriceService(null) { @Override int won(int dollars) { return dollars * 1000; } }; }
    }
    @Autowired MockMvcTester mvc; …
}

// (라)
@WebMvcTest(PriceController.class)
class ConfigurationTest {
    @Configuration
    static class Fakes {
        @Bean PriceService priceService() { return new PriceService(null) { @Override int won(int dollars) { return dollars * 1000; } }; }
    }
    @Autowired MockMvcTester mvc; …
}
```

4. (예측) ★ 아래 테스트의 다섯 메서드가 `@Order` 의 차례로 돈다(`ledger` 테이블은 비어 있었다. `notes()` 는 넣은 차례로 읽는다). (가) ~ (마)가 찍는 목록을 적어라. 다섯이 모두 끝난 뒤 DB 에 확정돼 남은 행은 몇 개인가? `seed()` 가 넣은 행은 어느 테스트의 것이 남고 어느 것이 사라지는가?

```java
@Repository
class StockRepository {
    private final JdbcTemplate jdbc;
    StockRepository(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    void add(String note) { jdbc.update("INSERT INTO ledger (note) VALUES (?)", note); }
    List<String> notes() { return jdbc.queryForList("SELECT note FROM ledger ORDER BY id", String.class); }
}

@JdbcTest
@Import(StockRepository.class)
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class StockRepositoryTest {
    @Autowired StockRepository stock;

    @BeforeEach void seed() { stock.add("seed"); }

    @Test @Order(1) void first() {
        stock.add("a");
        System.out.println("(가) " + stock.notes());
    }
    @Test @Order(2) @Commit void second() {
        stock.add("b");
        System.out.println("(나) " + stock.notes());
    }
    @Test @Order(3) void third() {
        System.out.println("(다) " + stock.notes());
    }
    @Test @Order(4) @Transactional(propagation = Propagation.NOT_SUPPORTED) void fourth() {
        stock.add("c");
        System.out.println("(라) " + stock.notes());
    }
    @Test @Order(5) void fifth() {
        System.out.println("(마) " + stock.notes());
    }
}
```

5. (예측) ★ 아래 서비스를 테스트 클래스 둘로 검사한다. `RolledBackTest` 를 먼저, `CommittedTest` 를 이어서 한 JVM 에서 돌린다(두 클래스는 같은 컨텍스트와 같은 DB 를 쓴다. 테이블은 비어 있었다). (가) ~ (마)마다 결제(`ledger`) · 이력(`history`) · 보낸 영수증(`SENT`)을 적고, (다)와 (마)에서 `refund` 가 정상 반환하는지 예외를 던지는지 적어라. `RolledBackTest` 의 세 테스트는 모두 통과한다 — 이 클래스만 믿고 배포하면 운영에서 무엇이 깨지고, 이 클래스가 확인하지 못한 동작은 무엇인가?

```java
record Paid(String item) { }

@Repository
class PaymentRepository {
    private final JdbcTemplate jdbc;
    PaymentRepository(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    void insert(String item) { jdbc.update("INSERT INTO ledger (note) VALUES (?)", item); }

    @Transactional(propagation = Propagation.MANDATORY)
    void cancel(String item) { jdbc.update("DELETE FROM ledger WHERE note = ?", item); }

    List<String> items() { return jdbc.queryForList("SELECT note FROM ledger ORDER BY id", String.class); }
}

@Repository
class HistoryRepository {
    private final JdbcTemplate jdbc;
    HistoryRepository(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @Transactional(propagation = Propagation.REQUIRES_NEW)
    void log(String note) { jdbc.update("INSERT INTO history VALUES (?)", note); }

    List<String> notes() { return jdbc.queryForList("SELECT note FROM history ORDER BY note", String.class); }
}

@Component
class ReceiptListener {
    static final List<String> SENT = new CopyOnWriteArrayList<>();

    @TransactionalEventListener
    void send(Paid event) { SENT.add(event.item()); }
}

@Service
class PaymentService {
    // 생성자로 payments · history · publisher 를 받는다

    @Transactional
    public void pay(String item) {
        payments.insert(item);
        history.log("paid " + item);
        publisher.publishEvent(new Paid(item));
    }

    public void refund(String item) {
        payments.cancel(item);
    }
}

@SpringBootTest
@Transactional
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class RolledBackTest {
    @Autowired PaymentService service;
    @Autowired PaymentRepository payments;
    @Autowired HistoryRepository history;

    @Test @Order(1) void pay() {
        service.pay("tea");
        // (가) 결제 · 이력 · 보낸 영수증을 찍는다
    }
    @Test @Order(2) void afterPay() {
        // (나) 결제 · 이력 · 보낸 영수증을 찍는다
    }
    @Test @Order(3) void refund() {
        payments.insert("tea");
        service.refund("tea");   // 예외가 나면 잡아서 타입을 찍는다
        // (다) 결제 · 이력 · 보낸 영수증을 찍는다
    }
}

@SpringBootTest
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class CommittedTest {
    @Autowired PaymentService service;
    @Autowired PaymentRepository payments;
    @Autowired HistoryRepository history;

    @Test @Order(1) void pay() {
        service.pay("milk");
        // (라) 결제 · 이력 · 보낸 영수증을 찍는다
    }
    @Test @Order(2) void refund() {
        service.refund("milk");  // 예외가 나면 잡아서 타입을 찍는다
        // (마) 결제 · 이력 · 보낸 영수증을 찍는다
    }
}
```

6. (예측) ★ 아래 테스트 클래스 일곱을 `T1` 부터 `T7` 까지 차례로 한 JVM 에서 돌린다(컨텍스트 캐시의 설정은 기본값이다). `NoticeApplication` 의 생성자는 컨텍스트가 하나 뜰 때마다 한 번 불린다. 테스트마다 찍히는 수를 적어라. 앞의 것을 다시 쓰는 테스트는 어느 것이고 누구의 것을 쓰는가? `T2` 와 `T3` 는 같은 빈을 목으로 바꾸는데 컨텍스트를 함께 쓰는가?

```java
@SpringBootApplication
class NoticeApplication {
    static final AtomicInteger STARTED = new AtomicInteger();
    NoticeApplication() { STARTED.incrementAndGet(); }
}

@Component
class MailClient {
    String send(String to) { return "sent to " + to; }
}

@Service
class NoticeService {
    private final MailClient mail;
    NoticeService(MailClient mail) { this.mail = mail; }
    String notifyUser(String to) { return mail.send(to); }
}

@SpringBootTest
class T1PlainTest { @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }

@SpringBootTest
class T2MockTest { @MockitoBean MailClient mail; @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }

@SpringBootTest
class T3MockTest { @MockitoBean MailClient mailClient; @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }

@SpringBootTest
class T4MockTest { @MockitoBean MailClient mail; @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }

@SpringBootTest(properties = "notice.retry=3")
class T5PropertyTest { @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }

@SpringBootTest
@DirtiesContext
class T6DirtyTest { @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }

@SpringBootTest
class T7PlainTest { @Test void run() { System.out.println(NoticeApplication.STARTED.get()); } }
```

7. (경계) 아래 웹 슬라이스 테스트는 컨텍스트를 띄우지 못하고 실패한다. 뿌리 예외는 어떤 타입의 빈이 없다고 말하는가? 메인 클래스의 `@ComponentScan("q7")` 줄을 지우면 뿌리 예외가 말하는 빈이 달라진다 — 무엇으로 바뀌고, 왜 달라지는가? `@ComponentScan` 이 있는 채로 테스트에 `@MockitoBean ReportService service;` 를 더하면 통과하는가? `@ComponentScan` 이 꼭 있어야 한다면 슬라이스를 되살리는 길 둘은 무엇인가?

```java
@SpringBootApplication
@ComponentScan("q7")
class ReportApplication { }

@Repository
class ReportRepository {
    private final JdbcTemplate jdbc;
    ReportRepository(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    int count() { return jdbc.queryForObject("SELECT COUNT(*) FROM ledger", Integer.class); }
}

@Service
class ReportService {
    private final ReportRepository repository;
    ReportService(ReportRepository repository) { this.repository = repository; }
    int count() { return repository.count(); }
}

@RestController
class ReportController {
    private final ReportService service;
    ReportController(ReportService service) { this.service = service; }
    @GetMapping("/reports/count") int count() { return service.count(); }
}

@WebMvcTest(ReportController.class)
class ReportControllerTest {
    @Autowired MockMvcTester mvc;
    @Test void count() { … }
}
```

8. (예측) 같은 애플리케이션을 서버 없이(`MockEnvironmentTest`) 검사하는 테스트와 서버를 띄워(`RunningServerTest`) 검사하는 테스트다. 두 클래스 모두 `@Transactional` 이 붙어 있고, `MockEnvironmentTest` 를 먼저 `RunningServerTest` 를 이어서 돌린다(`ledger` 는 비어 있었다). (가) ~ (아)마다 결과를 적어라 — 요청은 상태 코드와 본문이 있는지, 읽은 행은 목록으로. (나)와 (바)가 다른 까닭은 무엇이고, (다)와 (사)가 다른 까닭은 무엇인가?

```java
@Service
class TicketService {
    private final JdbcTemplate jdbc;
    TicketService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @Transactional
    public void issue(String name) { jdbc.update("INSERT INTO ledger (note) VALUES (?)", name); }

    public List<String> names() { return jdbc.queryForList("SELECT note FROM ledger ORDER BY id", String.class); }
}

@RestController
class TicketController {
    private final TicketService service;
    TicketController(TicketService service) { this.service = service; }

    @PostMapping("/tickets")
    @ResponseStatus(HttpStatus.CREATED)
    String issue(@RequestParam String name) { service.issue(name); return "issued " + name; }

    @GetMapping("/tickets/{id}")
    String find(@PathVariable long id) {
        if (id == 0) throw new IllegalStateException("좌석 서버가 답하지 않는다");   // 받는 @ExceptionHandler 가 없다
        return "ticket " + id;
    }
}

@SpringBootTest
@AutoConfigureMockMvc
@Transactional
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class MockEnvironmentTest {
    @Autowired MockMvcTester mvc;
    @Autowired TicketService service;

    @Test @Order(1) void issue() {
        // (가) POST /tickets?name=kim 을 보내고 service.names() 를 읽는다
    }
    @Test @Order(2) void after() {
        // (나) service.names() 를 읽는다
        // (다) GET /tickets/0
        // (라) GET /seats        — 그런 경로는 없다
    }
}

@SpringBootTest(webEnvironment = WebEnvironment.RANDOM_PORT)
@AutoConfigureRestTestClient
@Transactional
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
class RunningServerTest {
    @Autowired RestTestClient client;
    @Autowired TicketService service;

    @Test @Order(1) void issue() {
        // (마) POST /tickets?name=lee 를 보내고 service.names() 를 읽는다
    }
    @Test @Order(2) void after() {
        // (바) service.names() 를 읽는다
        // (사) GET /tickets/0
        // (아) GET /seats        — 그런 경로는 없다
    }
}
```

9. (경계) 다음 다섯을 「문서의 보장」(참조 문서나 Javadoc 의 문장이 있다)과 그렇지 않은 것(「구현(이 판)」이거나 「이 PC의 관찰」 — 소스가 그렇게 할 뿐이거나, 돌려서 본 것)으로 나눠라 — ① `@WebMvcTest` 의 컨텍스트에는 `@Service` 로 적은 빈이 스캔되지 않는다 ② `@SpringBootTest` 만 단 테스트의 컨텍스트에는 `MockMvc` 빈이 없다 ③ 같은 타입을 `@MockitoBean` 으로 바꿔도 필드의 이름이 다르면 컨텍스트가 따로 뜬다 ④ `@JdbcTest` 가 테스트마다 롤백하는 것은 그 애너테이션에 `@Transactional` 이 붙어 있기 때문이다 ⑤ 롤백되는 `@Transactional` 테스트 안에서는 서비스가 낸 이벤트의 `AFTER_COMMIT` 리스너가 돌지 않는다. ⑤ 는 문서의 어떤 문장에서 따라 나오는가? 문서에 그 문장이 없는 사실에 기대는 테스트를 둘 때 무엇을 함께 적어 두어야 하는가?

## 실행 환경

★ **이 주제의 예측은 「이 테스트에 무엇이 붙어 있나」보다 「이 컨텍스트에 무엇이 실렸나」다.** 테스트마다 "어느 설정에서 출발하는가 → 어떤 종류의 빈이 스캔되는가 → 빠진 빈은 누가 채웠는가 → 트랜잭션은 누가 열었고 어느 스레드의 것인가 → 이 컨텍스트는 앞의 것과 설정이 같은가"를 차례로 짚는다.

정리 글의 출력은 Spring Boot 4.2.1 · Spring Framework 7.1.1 · JUnit Jupiter 6.1.3 · Mockito 5.24.0 · H2 2.5.252 를 JDK 21(Temurin 21.0.5)에서 돌린 것이다. 소스의 `import` 줄과 패키지 줄은 줄였고 `…` 는 줄인 자리다. 테이블은 `schema.sql` 이 만든다(`ledger(id, note)` · `history(note)`). 예외의 문구와 빈 정의의 수는 판마다 다를 수 있으므로 외우지 말고, 어떤 빈이 있고 없는지와 남은 행을 답한다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
