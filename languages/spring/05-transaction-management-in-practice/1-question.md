# spring/05 — 트랜잭션 관리의 실제 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 소스는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 `PointService` 를 설정 셋으로 따로 띄운다(Spring Boot 없이 Spring Framework 7.1 · `ledger` 테이블은 비어 있다). 설정마다 `pointService.use(5000)` 을 한 번 부른다. 설정마다 ① 기동이 성공하는가 ② `use(5000)` 이 던지는 예외의 타입 ③ 호출이 끝난 뒤 `ledger` 에 남은 행을 적어라. `ConfigA` 와 `ConfigB` 의 결과가 다른 까닭은 무엇이고, `ConfigC` 의 문제는 **언제** 드러나는가?

```java
class PointService {
    private final JdbcTemplate jdbc;
    PointService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @Transactional
    public void use(int amount) {
        jdbc.update("INSERT INTO ledger VALUES ('use " + amount + "')");
        if (amount > 1000) throw new IllegalArgumentException("잔액 부족");
        jdbc.update("INSERT INTO ledger VALUES ('balance updated')");
    }
}

@Configuration class Common {
    @Bean DataSource dataSource() { … }                       // H2 메모리 DB
    @Bean JdbcTemplate jdbcTemplate(DataSource dataSource) { return new JdbcTemplate(dataSource); }
    @Bean PointService pointService(JdbcTemplate jdbc) { return new PointService(jdbc); }
}
@Configuration @Import(Common.class)
class ConfigA {
    @Bean PlatformTransactionManager transactionManager(DataSource dataSource) { return new DataSourceTransactionManager(dataSource); }
}
@Configuration @Import(Common.class) @EnableTransactionManagement
class ConfigB {
    @Bean PlatformTransactionManager tm(DataSource dataSource) { return new DataSourceTransactionManager(dataSource); }
}
@Configuration @Import(Common.class) @EnableTransactionManagement
class ConfigC { }
```

2. (예측) 아래 `MemberService` 를 `@EnableTransactionManagement` 와 `DataSourceTransactionManager` 가 있는 설정에 빈으로 등록했다(인터페이스가 없어 하위 클래스 프록시가 된다). 다른 빈이 네 메서드를 하나씩 부른다. 호출마다 돌려받는 글자를 적어라. (나)와 (다)는 둘 다 `join()` 의 본문을 돌리는데 결과가 같은가? (라)는 왜 그런가?

```java
final class Tx {
    static String state() {
        if (!TransactionSynchronizationManager.isActualTransactionActive()) return "없음";
        return "열림(readOnly=" + TransactionSynchronizationManager.isCurrentTransactionReadOnly() + ")";
    }
}

abstract class AbstractService {
    public String count() { return Tx.state(); }
}

@Transactional(readOnly = true)
class MemberService extends AbstractService {
    public String find() { return Tx.state(); }

    @Transactional
    public String join() { return Tx.state(); }

    public String joinAll() { return join(); }
}

// (가) memberService.find()
// (나) memberService.join()
// (다) memberService.joinAll()
// (라) memberService.count()
```

3. (예측) ★ 아래 `CouponService` 의 다섯 메서드를 `a()` 부터 `e()` 까지 차례로 한 번씩 부른다(프록시를 거쳐 부르고, 부르는 쪽은 호출마다 예외를 잡고 다음으로 간다. `ledger` 테이블은 비어 있었다. 기본 설정의 `@EnableTransactionManagement` 다). 다섯 호출 가운데 호출한 쪽이 예외를 받는 것은 어느 것인가? 다 끝난 뒤 `ledger` 에 남은 행을 적어라. `d()` 에는 맞는 규칙이 둘인데 어느 쪽이 쓰이고 그 기준은 무엇인가? `e()` 에 적힌 규칙은 쓰이는가?

```java
class CouponExpiredException extends Exception { }

class CouponService {
    private final JdbcTemplate jdbc;
    CouponService(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    private void insert(String note) { jdbc.update("INSERT INTO ledger VALUES (?)", note); }
    private void validate() { throw new IllegalStateException("한도 초과"); }

    @Transactional
    public void a() throws Exception { insert("a"); throw new CouponExpiredException(); }

    @Transactional(rollbackFor = Exception.class)
    public void b() throws Exception { insert("b"); throw new CouponExpiredException(); }

    @Transactional
    public void c() {
        insert("c");
        try { validate(); }
        catch (IllegalStateException failure) { System.out.println("    c: 검증 실패를 기록하고 넘어간다"); }
    }

    @Transactional(rollbackFor = Exception.class, noRollbackFor = CouponExpiredException.class)
    public void d() throws Exception { insert("d"); throw new CouponExpiredException(); }

    @Transactional(noRollbackFor = CouponExpiredException.class)
    public void e() { insert("e"); validate(); }
}
```

4. (예측) ★ 아래 세 서비스는 저마다 빈이고 서로 프록시를 거쳐 부른다(`DataSourceTransactionManager` · JDBC). `OrderService` 의 네 메서드를 하나씩, 매번 `ledger` 를 비우고 부른다. 호출마다 ① 호출한 쪽이 받는 것(정상 반환인가, 어떤 예외인가) ② `ledger` 에 남은 행을 적어라. (가)에서 `'done'` 을 넣는 줄은 실행되는가? (가)와 (나)는 둘 다 안쪽의 예외를 잡는데 왜 결과가 다른가?

```java
class AuditService {
    private final JdbcTemplate jdbc;
    AuditService(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    @Transactional public void required() { jdbc.update("INSERT INTO ledger VALUES ('audit')"); }
    @Transactional(propagation = Propagation.REQUIRES_NEW) public void requiresNew() { jdbc.update("INSERT INTO ledger VALUES ('audit')"); }
    @Transactional(propagation = Propagation.NESTED) public void nested() { jdbc.update("INSERT INTO ledger VALUES ('audit')"); }
}

class StockService {
    private final JdbcTemplate jdbc;
    StockService(JdbcTemplate jdbc) { this.jdbc = jdbc; }
    @Transactional public void required() { jdbc.update("INSERT INTO ledger VALUES ('stock')"); throw new IllegalStateException("재고 없음"); }
    @Transactional(propagation = Propagation.NESTED) public void nested() { jdbc.update("INSERT INTO ledger VALUES ('stock')"); throw new IllegalStateException("재고 없음"); }
}

class OrderService {
    private final JdbcTemplate jdbc;
    private final AuditService audit;
    private final StockService stock;
    OrderService(JdbcTemplate jdbc, AuditService audit, StockService stock) { this.jdbc = jdbc; this.audit = audit; this.stock = stock; }

    @Transactional public void caseA() {                       // (가)
        jdbc.update("INSERT INTO ledger VALUES ('order')");
        audit.requiresNew();
        try { stock.required(); } catch (IllegalStateException ignored) { }
        jdbc.update("INSERT INTO ledger VALUES ('done')");
    }

    @Transactional public void caseB() {                       // (나)
        jdbc.update("INSERT INTO ledger VALUES ('order')");
        try { stock.nested(); } catch (IllegalStateException ignored) { }
        audit.required();
    }

    @Transactional public void caseC() {                       // (다)
        jdbc.update("INSERT INTO ledger VALUES ('order')");
        audit.nested();
        throw new IllegalStateException("주문 취소");
    }

    public void caseD() {                                      // (라)
        try { stock.required(); } catch (IllegalStateException ignored) { }
        audit.required();
    }
}
```

5. (예측) 아래 두 서비스는 저마다 빈이다(`DataSourceTransactionManager` · `JdbcTemplate` · Spring Framework 7.1). `PartnerApi.call()` 은 1.5초 뒤에 돌아온다. 네 호출을 하나씩, 매번 `ledger` 를 비우고 부른다. 호출마다 ① 호출한 쪽이 받는 것 ② 남은 행을 적어라. (가)와 (나)는 둘 다 `timeout = 1` 인 트랜잭션 안에서 1.5초를 쓰는데 왜 결과가 다른가? (다)와 (라)는 같은 `summarize()` 가 도는데 왜 다른가?

```java
class PartnerApi {
    void call() {
        try { Thread.sleep(1500); } catch (InterruptedException e) { throw new IllegalStateException(e); }
    }
}

class ReportService {
    private final JdbcTemplate jdbc;
    private final PartnerApi partner;
    ReportService(JdbcTemplate jdbc, PartnerApi partner) { this.jdbc = jdbc; this.partner = partner; }

    @Transactional(timeout = 1)
    public void summarize() {
        partner.call();
        jdbc.update("INSERT INTO ledger VALUES ('summary')");
    }
}

class SettlementService {
    private final JdbcTemplate jdbc;
    private final PartnerApi partner;
    private final ReportService report;
    SettlementService(JdbcTemplate jdbc, PartnerApi partner, ReportService report) { this.jdbc = jdbc; this.partner = partner; this.report = report; }

    @Transactional(timeout = 1)
    public void settleA() {
        jdbc.update("INSERT INTO ledger VALUES ('a')");
        partner.call();
    }

    @Transactional(timeout = 1)
    public void settleB() {
        partner.call();
        jdbc.update("INSERT INTO ledger VALUES ('b')");
    }

    @Transactional
    public void settleC() {
        jdbc.update("INSERT INTO ledger VALUES ('c')");
        report.summarize();
    }
}

// (가) settlementService.settleA()
// (나) settlementService.settleB()
// (다) settlementService.settleC()
// (라) reportService.summarize()
```

6. (예측) 아래 `BatchService` 는 `@EnableTransactionManagement` 가 켜진 설정의 빈이다. 다른 빈이 세 메서드를 하나씩, 매번 `ledger` 를 비우고 부른다. 호출마다 ① 호출한 쪽이 받는 것 ② 남은 행을 적어라. (가)와 (나)는 같은 일을 하려던 코드인데 왜 결과가 다른가? (가)를 고치는 길을 둘 말하라. (다)에서 `'m2'` 는 남는가?

```java
class BatchService {
    private final JdbcTemplate jdbc;
    private final TransactionTemplate transaction;
    BatchService(JdbcTemplate jdbc, PlatformTransactionManager manager) {
        this.jdbc = jdbc;
        this.transaction = new TransactionTemplate(manager);
    }
    private void insert(String note) { jdbc.update("INSERT INTO ledger VALUES (?)", note); }

    public void runDeclared() { saveAll(); }                   // (가)

    @Transactional
    public void saveAll() {
        insert("d1");
        insert("d2");
        throw new IllegalStateException("셋째 줄이 깨졌다");
    }

    public void runTemplate() {                                // (나)
        transaction.executeWithoutResult(status -> {
            insert("t1");
            insert("t2");
            throw new IllegalStateException("셋째 줄이 깨졌다");
        });
    }

    public void runMarked() {                                  // (다)
        transaction.executeWithoutResult(status -> {
            insert("m1");
            status.setRollbackOnly();
            insert("m2");
        });
    }
}
```

7. (예측) ★ 아래 `SignupService` 와 `SignupListeners` 는 빈이다(`DataSourceTransactionManager` · `@EnableTransactionManagement`). 세 호출을 하나씩, 매번 `ledger` 를 비우고 부른다. 호출마다 ① 찍히는 글자(A ~ E)를 차례대로 ② 호출한 쪽이 받는 것 ③ 남은 행을 적어라. (가)에서 `sendMail` 이 던진 예외는 어디로 가는가? (다)에서 찍히지 않는 글자는 무엇이고 왜인가?

```java
record SignedUp(String email) { }

class SignupService {
    private final JdbcTemplate jdbc;
    private final ApplicationEventPublisher publisher;
    SignupService(JdbcTemplate jdbc, ApplicationEventPublisher publisher) { this.jdbc = jdbc; this.publisher = publisher; }

    @Transactional
    public void signup(String email) {
        jdbc.update("INSERT INTO ledger VALUES ('member')");
        System.out.println("A");
        publisher.publishEvent(new SignedUp(email));
        System.out.println("B");
        if (email.isBlank()) throw new IllegalArgumentException("이메일이 비었다");
    }

    public void resend(String email) {
        System.out.println("A");
        publisher.publishEvent(new SignedUp(email));
        System.out.println("B");
    }
}

class SignupListeners {
    @EventListener
    void count(SignedUp event) { System.out.println("C"); }

    @TransactionalEventListener
    void sendMail(SignedUp event) {
        System.out.println("D");
        throw new IllegalStateException("메일 서버가 응답하지 않는다");
    }

    @TransactionalEventListener(phase = TransactionPhase.AFTER_ROLLBACK)
    void alert(SignedUp event) { System.out.println("E"); }
}

// (가) signupService.signup("kim@example.com")
// (나) signupService.signup("")
// (다) signupService.resend("kim@example.com")
```

8. (연결) 아래 컨트롤러와 서비스를 `@EnableWebMvc` 와 `@EnableTransactionManagement` 가 있는 설정 하나로 띄웠다(Spring Boot 없이 · 클래스패스에 JSON 라이브러리가 없어 `Ticket` 을 본문으로 쓸 메시지 변환기가 없다). `POST /reservations` 와 `POST /tickets` 를 하나씩, 매번 `ledger` 를 비우고 보낸다. 요청마다 ① 찍히는 글자(S1 · S2 · C1 · C2 · X1 · X2) ② 상태 코드 ③ 남은 행을 적어라. `POST /reservations` 에서 예외는 **어느 줄에서** 나오는가? `POST /tickets` 의 응답을 받은 클라이언트가 같은 요청을 다시 보내면 무슨 일이 생기는가?

```java
record Ticket(String id) { }

class HostNotifier {
    private final JdbcTemplate jdbc;
    HostNotifier(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @Transactional
    public void notifyHost() {
        jdbc.update("INSERT INTO ledger VALUES ('notice')");
        throw new IllegalStateException("호스트에 닿지 않는다");
    }
}

class ReservationService {
    private final JdbcTemplate jdbc;
    private final HostNotifier notifier;
    ReservationService(JdbcTemplate jdbc, HostNotifier notifier) { this.jdbc = jdbc; this.notifier = notifier; }

    @Transactional
    public String reserve() {
        jdbc.update("INSERT INTO ledger VALUES ('reservation')");
        return "R-1";
    }

    @Transactional
    public String reserveAndNotify() {
        jdbc.update("INSERT INTO ledger VALUES ('reservation')");
        try { notifier.notifyHost(); }
        catch (IllegalStateException failure) { System.out.println("S1"); }
        System.out.println("S2");
        return "R-1";
    }
}

@RestController
class ReservationController {
    private final ReservationService reservations;
    ReservationController(ReservationService reservations) { this.reservations = reservations; }

    @PostMapping("/reservations")
    String reserve() {
        String id = reservations.reserveAndNotify();
        System.out.println("C1");
        return id;
    }

    @PostMapping("/tickets")
    Ticket ticket() {
        reservations.reserve();
        System.out.println("C2");
        return new Ticket("T-1");
    }

    @ExceptionHandler @ResponseStatus(HttpStatus.CONFLICT)
    String onRollback(UnexpectedRollbackException failure) { System.out.println("X1"); return "rolled back"; }

    @ExceptionHandler @ResponseStatus(HttpStatus.UNPROCESSABLE_ENTITY)
    String onState(IllegalStateException failure) { System.out.println("X2"); return "host unreachable"; }
}
```

9. (경계) 다음 다섯을 「문서의 보장」(참조 문서나 Javadoc 의 문장이 있다)과 그렇지 않은 것(「구현(이 판)」이거나 「이 PC의 관찰」 — 소스가 그렇게 할 뿐이거나, 돌려서 본 것이거나, 문서와 다르다)으로 나눠라 — ① 롤백 규칙을 따로 적지 않으면 checked 예외로 끝난 트랜잭션은 롤백되지 않는다 ② `@EnableTransactionManagement` 를 켜고 트랜잭션 매니저 빈을 빠뜨리면 기동이 아니라 `@Transactional` 메서드의 첫 호출에서 실패한다 ③ `timeout` 의 기한이 지났어도 그 뒤에 실행할 SQL 이 없으면 트랜잭션은 커밋된다 ④ `AFTER_COMMIT` 리스너 안에서 `JdbcTemplate` 으로 쓴 행은 커밋되지 않는다 ⑤ `readOnly = true` 는 쓰기가 실패한다고 약속하지 않는다. 문서의 문장과 돌린 결과가 달랐던 것은 어느 것이고, 그런 자리에서는 코드를 어떻게 적어야 하는가?

## 실행 환경

★ **이 주제의 예측은 「이 메서드에 무엇이 붙어 있나」보다 「이 호출에서 트랜잭션이 몇 개이고 누가 열었나」다.** 호출마다 "프록시를 거쳤는가 → 새로 여는가 참여하는가 → 메서드가 어떤 모양으로 끝나는가 → 그 모양에 맞는 규칙은 무엇인가"를 차례로 짚고, 트랜잭션마다 커밋인지 롤백인지를 정한 뒤 남은 행을 답한다.

정리 글의 출력은 Spring Framework 7.1.1 · H2 2.6.260 을 JDK 21(Temurin 21.0.5)에서 Spring Boot 없이 `DataSourceTransactionManager` 와 `JdbcTemplate` 으로 돌린 것이다(8번은 내장 Tomcat 11.0.30 에 `DispatcherServlet` 하나를 올렸다). 소스의 `import` 줄과 설정 클래스는 줄였다. "남은 행"은 호출이 끝난 뒤 다른 연결로 읽은, 커밋된 행이다. 예외의 문구는 판마다 다를 수 있으므로 외우지 말고, 예외의 타입과 남은 행을 답한다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
