# spring/05 — 트랜잭션 관리의 실제 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

[03번](../03-proxy-based-aop-and-self-invocation/2-summary.md)은 "`@Transactional` 도 같은 프록시 위에 선다"는 한 문장으로, [04번](../04-mvc-request-lifecycle/2-summary.md)은 "이 길 위에서 트랜잭션이 열리고 닫히는 자리"라는 말로 이 주제를 남겨 두었다. 여기는 그 둘이 만나는 자리다 — **`@Transactional` 을 적은 메서드가 실제로 트랜잭션 안에서 도는가, 어떤 모양으로 끝나야 커밋이고 롤백인가, 요청의 길 위 어디서 닫히는가**. 뒤의 06번(테스트 슬라이스)이 테스트 안의 트랜잭션을 이어받는다([목록](../README.md)).

선언한 트랜잭션이 프록시로 돌고 스레드에 묶인다는 **원리**, 전파 속성 일곱의 뜻, `REQUIRES_NEW` 의 자기 교착, 트랜잭션 안의 외부 호출이 커넥션 풀을 말리는 까닭은 [`cs/database/24`](../../../cs/database/24-transaction-boundaries-in-app-code/2-summary.md) 가 PostgreSQL 로 돌려 다뤘다. 자기 호출이 프록시를 거치지 않는 까닭은 03번에 있다. 여기서는 그것들을 다시 돌리지 않고 가리킨다. 이 글이 맡는 것은 **쓰는 법**이다 — 켜는 설정과 트랜잭션 매니저, 애너테이션을 다는 자리, 롤백 규칙이 여럿일 때 쓰이는 쪽, 전파마다 남는 행, `timeout` 이 실제로 검사되는 때, 코드로 여는 경계, 커밋 뒤의 리스너, 요청의 길 위의 자리.

사실은 01번과 같은 세 층 — 「문서의 보장」(참조 문서와 Javadoc 의 문장) · 「구현(이 판)」(이 판의 소스가 그렇게 할 뿐인 것) · 「이 PC의 관찰」 — 에 넣는다.
이 글에는 **문서의 문장과 이 PC의 관찰이 어긋난 곳이 하나** 있다((7)절의 커밋 뒤 리스너가 쓴 행). 문서와 관찰을 나란히 적었다.

## 이 판

```text
Spring Framework 7.1.1 (spring-tx · spring-jdbc · spring-aop · spring-context · spring-beans · spring-core · spring-expression)
(8)절만 더 — spring-web · spring-webmvc 7.1.1 · Tomcat 11.0.30 (tomcat-embed-core)
H2 2.6.260 (메모리 DB · jdbc:h2:mem)
openjdk version "21.0.5" 2024-10-15 LTS (Temurin-21.0.5+11)
Ubuntu 24.04.5 LTS
```

Spring Boot 없이 `AnnotationConfigApplicationContext` 를 `main` 에서 직접 만들었다. 트랜잭션 매니저는 `DataSourceTransactionManager`, 데이터 접근은 `JdbcTemplate` 이고 JPA 는 쓰지 않았다. 커넥션 풀 없이 `DriverManagerDataSource` 를 썼다(커넥션을 달라고 할 때마다 새로 연다). 소스는 `javac -parameters` 로 엮었다. Spring Boot 의 기본값은 돌리지 않고 Boot 4.2.1 의 소스로만 확인해 그 자리에 적었다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 프록시 클래스의 이름(`$$SpringCGLIB$$0`) · 걸린 시간(약 1.5초) | 실행 · 판마다 다를 수 있다 | 구현이 붙이는 이름이고, 시간은 잰 값이다 |
| `readOnly = true` 에서 쓰기가 막히는가 · `SET TRANSACTION READ ONLY` 를 알아듣는가 | **DB 와 드라이버마다 다르다** | 이 글은 H2 다. PostgreSQL 의 결과는 `cs/database/24` 에 있다((5)절) |
| 커밋 뒤 리스너가 쓴 행이 남는가 | **트랜잭션 매니저와 드라이버마다 다를 수 있다** | 문서는 커밋되지 않는다고 적는다((7)절) |

출력은 표준 출력만 실었다(`2>/dev/null`). 표준 오류를 본 곳은 그렇게 적었다. 표의 "남은 행"은 메서드가 끝난 뒤 트랜잭션 밖의 새 연결로 읽은, 커밋된 행이다.

## 한눈에 — 쉽게 말하면

**`@Transactional` 은 방문에 붙인 쪽지다 — "들어올 때 장부를 펴고, 나갈 때 덮어라". 쪽지를 읽는 문지기가 있어야 하고, 장부를 확정할지 찢을지는 방을 나가는 모양으로 정해진다.**

| 비유 | 실체 |
|---|---|
| 방문의 쪽지 | `@Transactional` — 표시일 뿐이다 |
| 쪽지를 읽는 문지기 | 프록시와 그 안의 `TransactionInterceptor`. `@EnableTransactionManagement` 가 세운다 |
| 장부를 펴고 덮는 손 | 트랜잭션 매니저(`DataSourceTransactionManager` 등) |
| 멀쩡히 걸어 나온다 / 쓰러져 실려 나온다 | 정상 반환 → 커밋 / 롤백 규칙에 맞는 예외 → 롤백 |
| 이미 장부가 펴져 있는 방에 또 들어간다 | 전파 — 같은 장부에 이어 쓸지, 새 장부를 펼지 |

```text
 호출한 쪽 ──▶ 프록시 ──▶ [트랜잭션을 연다 · 또는 있는 것에 참여한다] ──▶ 내 메서드
                                                                          │ 정상 반환 / 예외
            ◀── [커밋 · 또는 롤백 규칙을 보고 롤백] ◀─────────────────────┘
 커밋과 롤백은 내 메서드의 마지막 줄이 아니라, 메서드가 끝난 뒤 프록시에서 일어난다
```

> **롤백 규칙(rollback rule)** — 메서드가 던진 예외의 타입을 보고 롤백할지 커밋할지 정하는 규칙.\
> 예: 기본 규칙은 "`RuntimeException` 과 `Error` 면 롤백, 나머지(checked 예외)는 커밋"이다.

## 이 주제가 답하려는 질문

1. 무엇이 갖춰져야 `@Transactional` 이 **실제로 트랜잭션을 열고**, 어디에 단 것이 읽히는가.
2. 메서드가 **어떻게 끝나야** 커밋이고 롤백인가. 이미 트랜잭션이 있을 때 안쪽과 바깥쪽의 실패는 서로에게 무엇을 남기는가.
3. 트랜잭션은 요청의 길 위 **어디서 닫히고**, 커밋이 확정된 뒤에 할 일은 어디에 두는가.

## 동작 방식

### (1) ★ `@Transactional` 은 표시다 — 켜는 설정과 트랜잭션 매니저

```java
class TransferService {                    // 설정만 바꿔 띄운다 — ① 매니저만 ② @EnableTransactionManagement + 매니저 ③ 켜기만 하고 매니저 없음
    @Transactional public void transfer() {   // 먼저 isActualTransactionActive() 와 트랜잭션의 이름을 찍는다
        jdbc.update("INSERT INTO ledger VALUES ('withdraw')");
        throw new IllegalStateException("입금 실패");
    }
}
```

```text
===== 명령: java e1.E1Enable 2>/dev/null (앞의 세 경우) =====
-- @EnableTransactionManagement 가 없다
  기동했다 · 빈의 클래스: TransferService · 프록시인가 false
    트랜잭션이 열려 있나: false · 이름: null
  호출한 쪽이 받은 예외: IllegalStateException — 입금 실패
  남은 행: [withdraw]
-- @EnableTransactionManagement 가 있다
  기동했다 · 빈의 클래스: TransferService$$SpringCGLIB$$0 · 프록시인가 true
    트랜잭션이 열려 있나: true · 이름: e1.TransferService.transfer
  호출한 쪽이 받은 예외: IllegalStateException — 입금 실패
  남은 행: []
-- 켰는데 트랜잭션 매니저 빈이 없다
  기동했다 · 빈의 클래스: TransferService$$SpringCGLIB$$0 · 프록시인가 true
  호출한 쪽이 받은 예외: NoSuchBeanDefinitionException — No qualifying bean of type 'org.springframework.transaction.TransactionManager' available
  남은 행: []
```

- `@Transactional` 만으로는 아무 일도 없다. 문서: "the mere presence of the @Transactional annotation is not enough to activate the transactional behavior. The @Transactional annotation is merely metadata"(「Using @Transactional」). 켜는 것은 `@EnableTransactionManagement` 다. 없으면 **오류 없이** 빈은 프록시가 되지 않고, 예외가 났는데 앞의 `INSERT` 가 남는다(첫 경우). 문장마다 자동 커밋으로 확정됐기 때문이다.
- 켜면 빈이 프록시로 바뀌고, 프록시가 메서드를 부르기 전에 트랜잭션을 연다. 트랜잭션의 이름은 `클래스의 전체 이름.메서드 이름` 이다. 문서: "the transaction name is always the fully-qualified class name of the transactionally advised class + . + the method name". 로그에서 이 이름으로 찾는다.
- 트랜잭션을 실제로 열고 닫는 것은 **트랜잭션 매니저** 빈이다. 이름은 아무것이나 된다 — "the @EnableTransactionManagement annotation uses any TransactionManager bean in the context". 없으면 **기동은 성공하고 첫 호출에서** 터진다(셋째 경우). 둘일 때도 같았고 예외만 `NoUniqueBeanDefinitionException` 이었다(같은 실행의 넷째 경우). 매니저를 처음 부를 때 찾기 때문이다(`TransactionAspectSupport.determineTransactionManager` — 7.1.1 의 소스). 본문은 돌지 않았다.
- 매니저가 둘이면 고른다. `@Transactional("orderTx")` 처럼 빈 이름이나 한정자를 적거나, 하나에 `@Primary` 를 단다. 둘 다 트랜잭션이 열렸다(돌려 확인). 문서는 `TransactionManagementConfigurer` 를 구현해 기본 매니저를 정하는 길도 적는다(`@EnableTransactionManagement` 의 Javadoc).
- **Spring Boot 는 둘 다 스스로 한다.** `DataSource` 가 하나로 정해지고 트랜잭션 매니저 빈이 없으면 JDBC 용 매니저를 등록하고(`DataSourceTransactionManagerAutoConfiguration`), 매니저 빈이 있으면 `@EnableTransactionManagement(proxyTargetClass = true)` 를 건다(`TransactionAutoConfiguration` — Boot 4.2.1 의 소스. 돌리지 않음). 그래서 Boot 에서는 이 절의 실패를 만나기 어렵고, Boot 없는 테스트 설정에서 만난다.
- 같은 호출에 트랜잭션이 걸렸는지는 메서드 안에서 `TransactionSynchronizationManager.isActualTransactionActive()` 로 본다. 자기 호출로 빠지는 경우는 03번 (5)절이고, `@Transactional` 에서도 같았다 — 같은 클래스 안에서 부르자 예외 뒤에 행이 남았다(돌려 확인).

### (2) 어디에 다나 — 클래스 · 메서드 · 인터페이스 · 가시성

```java
@Transactional(readOnly = true) class CatalogService {          // 메서드마다 상태(열림/없음 · readOnly)를 돌려준다
    public String find() { … }               @Transactional public String rename() { … }
    protected String protectedFind() { … }   String packageFind() { … }   public final String finalFind() { … }
}
class BaseService { public String inherited() { … }  public String overridden() { … } }
@Transactional class OrderService extends BaseService {
    public String own() { … }                @Override public String overridden() { return super.overridden(); }
}
interface Billing { @Transactional String charge();  String refund(); }     // 구현 클래스 BillingService 에는 애너테이션이 없다
class PlainService { @Transactional private String hidden() { … }  public String callHidden() { return hidden(); } }
```

```text
===== 명령: java e2.E2Where 2>/dev/null =====
-- 클래스에 @Transactional(readOnly = true)
  find()           열림(readOnly=true)
  rename()         열림(readOnly=false)
  protectedFind()  열림(readOnly=true)
  packageFind()    열림(readOnly=true)
  finalFind()      없음
-- 하위 클래스에만 @Transactional
  own()            열림(readOnly=false)
  inherited()      없음
  overridden()     열림(readOnly=false)
-- 인터페이스의 메서드에만 @Transactional · 프록시: JDK
  charge()         열림(readOnly=false)
  refund()         없음
-- private 메서드에만 @Transactional
  프록시인가 true · callHidden() 없음
```

- 클래스에 달면 그 클래스와 하위 클래스가 선언한 모든 메서드의 기본값이 된다(`@Transactional` 의 Javadoc). 메서드에 다시 달면 **메서드의 것만 쓰인다** — 합쳐지지 않는다. `rename()` 은 `@Transactional` 만 적었으므로 클래스의 `readOnly = true` 를 물려받지 않고 기본값(`false`)이 됐다. 문서: "The most derived location takes precedence when evaluating the transactional settings for a method".
- 클래스의 애너테이션은 **부모가 선언한 메서드에 닿지 않는다**. `inherited()` 는 트랜잭션 없이 돌았고, 하위 클래스에서 다시 선언한 `overridden()` 은 걸렸다. 문서: "a class-level annotation does not apply to ancestor classes up the class hierarchy; in such a scenario, inherited methods need to be locally redeclared". 공통 부모 클래스에 저장 메서드를 두고 하위 서비스에만 애너테이션을 다는 꼴이 이 자리다.
- 하위 클래스 프록시에서는 `protected` 와 패키지 전용 메서드에도 걸린다. 문서: "As of 6.0, protected or package-visible methods can also be made transactional for class-based proxies by default". 예전처럼 `public` 만 보게 하려면 `AnnotationTransactionAttributeSource(true)` 를 빈으로 등록한다(같은 문서). 그렇게 하자 `protected` 메서드는 트랜잭션 없이 돌았다(돌려 확인).
- 하위 클래스 프록시에서 `final` 메서드와 `private` 메서드에는 **오류 없이 걸리지 않는다**. `final` 은 표준 오류에 "cannot get proxied via CGLIB" 경고 한 줄이 찍혔고, `private` 은 아무것도 찍히지 않았다(빈은 프록시가 됐는데도). 인터페이스로 만든 JDK 프록시에서는 구현 메서드가 `final` 이어도 걸렸다(돌려 확인). 덮어쓸 수 없는 메서드와 프록시의 관계는 [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) 에 있다.
- 인터페이스의 메서드에 단 것도 읽힌다(`charge()`). 그래도 문서는 구현 클래스에 달라고 한다: "The Spring team recommends that you annotate methods of concrete classes with the @Transactional annotation, rather than relying on annotated methods in interfaces". AspectJ 방식에서는 인터페이스의 애너테이션이 읽히지 않기 때문이다(같은 문서).

### (3) ★ 커밋이냐 롤백이냐 — 메서드가 끝나는 모양이 정한다

메서드 열 개가 저마다 행 하나를 넣고 아래처럼 끝난다(`OutOfStockException` 은 checked, `MinorStockException` 은 그 하위 클래스, `WarningLimitExceededException` 은 unchecked 다).

```java
@Transactional public void unchecked() { insert(…); throw new IllegalStateException("실패"); }
@Transactional public void checked() throws Exception { insert(…); throw new IOException("파일 없음"); }
// checkedWithRollbackFor() = checked() + rollbackFor = Exception.class · uncheckedWithNoRollbackFor() = unchecked() + noRollbackFor = IllegalStateException.class
@Transactional public void swallowed() { insert(…); try { throw new IllegalStateException("실패"); } catch (IllegalStateException ignored) { } }
@Transactional public void markedRollbackOnly() { insert(…); TransactionAspectSupport.currentTransactionStatus().setRollbackOnly(); }
@Transactional(rollbackFor = Exception.class, noRollbackFor = MinorStockException.class)
public void bothRules(boolean minor) throws Exception { … throw minor ? new MinorStockException() : new OutOfStockException(); }
@Transactional(noRollbackForClassName = "Warning") public void patternRule() { … throw new WarningLimitExceededException(); }
@Transactional public CompletableFuture<String> failedFuture() { insert(…); return CompletableFuture.failedFuture(new IllegalStateException("실패")); }
```

```text
===== 명령: java e3.E3Rollback 2>/dev/null =====
-- 기본 규칙
  메서드                                          호출한 쪽이 받은 것                      행
  unchecked()                                  IllegalStateException            롤백
  checked()                                    IOException                      커밋
  checkedWithRollbackFor()                     IOException                      롤백
  uncheckedWithNoRollbackFor()                 IllegalStateException            커밋
  swallowed()                                  정상 반환                            커밋
  markedRollbackOnly()                         정상 반환                            롤백
  bothRules(minor = false)                     OutOfStockException              롤백
  bothRules(minor = true)                      MinorStockException              커밋
  patternRule()                                WarningLimitExceededException    커밋
  failedFuture()                               정상 반환                            롤백
-- @EnableTransactionManagement(rollbackOn = ALL_EXCEPTIONS)
  checked()                                    IOException                      롤백
  uncheckedWithNoRollbackFor()                 IllegalStateException            커밋
  bothRules(minor = true)                      MinorStockException              커밋
```

- 기본 규칙은 문서가 정한다: "Any RuntimeException or Error triggers rollback, and any checked Exception does not". checked 예외는 **호출한 쪽이 예외를 받았는데도 커밋된다**(`checked()`). 원리와 사례는 [`cs/database/24`](../../../cs/database/24-transaction-boundaries-in-app-code/2-summary.md) 5절에 있다.
- **예외가 커밋을 막는 것이 아니다 — 규칙이 막는다.** `noRollbackFor` 에 걸린 예외는 호출한 쪽으로 그대로 나가면서 트랜잭션은 커밋된다(`uncheckedWithNoRollbackFor()`). 거꾸로 예외 없이 돌아와도 롤백될 수 있다(`markedRollbackOnly()` · `failedFuture()`).
- 메서드 안에서 잡은 예외를 프록시는 모른다. `swallowed()` 는 정상 반환이고 커밋이다. 잡고도 되돌리려면 `setRollbackOnly()` 를 부른다. 문서는 이 길을 권하지 않는다: "You are strongly encouraged to use the declarative approach to rollback, if at all possible".
- 규칙이 여럿 맞으면 **던져진 예외의 타입에 더 가까운 규칙이 쓰인다**. `bothRules` 에서 `MinorStockException` 은 `rollbackFor = Exception.class` 에도 맞지만 `noRollbackFor = MinorStockException.class` 가 더 가까워 커밋됐다. 문서: "the strongest matching rule wins". 가깝다는 것은 상속 단계의 수다 — "the closest in the inheritance hierarchy to the exception"(`RuleBasedTransactionAttribute.rollbackOn` 의 Javadoc).
- 이름으로 적는 규칙(`rollbackForClassName` · `noRollbackForClassName`)은 **이름에 그 글자가 들어 있기만 하면** 맞는다. `"Warning"` 은 `WarningLimitExceededException` 에 맞아 커밋됐다. 문서: "a thrown exception is considered to be a match for a given pattern-based rollback rule if the name of the thrown exception contains the exception pattern". 타입으로 적는다(`rollbackFor`).
- 돌려준 `Future` 가 이미 예외로 끝나 있으면 그 예외에도 롤백 규칙을 댄다. unchecked 면 롤백이고(`failedFuture()`), `IOException` 으로 끝난 것을 돌려주자 기본 규칙에서 커밋됐다(돌려 확인 · `TransactionAspectSupport` 의 소스). 돌려준 뒤에 실패하는 것은 보지 않는다. 문서: "As of Spring Framework 6.1 … triggering a rollback for such a handle if it was exceptionally completed at the time of being returned".
- 기본 규칙 자체를 바꿀 수 있다(6.2). `@EnableTransactionManagement(rollbackOn = ALL_EXCEPTIONS)` 면 checked 예외도 롤백이다. 메서드에 적은 규칙은 여전히 먼저 쓰인다(둘째 실행의 아래 두 줄). 문서: "transaction-specific rollback rules override the default behavior but retain the chosen default for unspecified exceptions". 문서는 이쪽을 권한다 — "it is advisable to switch to ALL_EXCEPTIONS for consistent rollback semantics".

### (4) ★ 이미 트랜잭션이 있을 때 — 전파마다 남는 행

```java
// 바깥 OrderService 의 두 메서드는 @Transactional(기본 REQUIRED)이다. 안쪽 AuditService 의 메서드는 'audit' 을 넣고, 전파만 다르다
@Transactional public void innerFailsOuterCatches(…) {
    insert("order");  try { audit.…(true); } catch (IllegalStateException caught) { }  insert("shipment");   // 안쪽이 예외를 던진다
}
@Transactional public void innerOkOuterFails(…) {
    insert("order");  audit.…(false);  throw new IllegalStateException("주문 실패");                          // 안쪽은 돌아온다
}
```

```text
===== 명령: java e4.E4Propagation 2>/dev/null (① ~ ③) =====
-- ① 안쪽(audit)이 실패하고 바깥(order)이 잡는다
  안쪽의 전파         호출한 쪽이 받은 것                    연결 수   남은 행
  REQUIRED       UnexpectedRollbackException    1      []
  REQUIRES_NEW   정상 반환                          2      [order, shipment]
  NESTED         정상 반환                          1      [order, shipment]
-- ② 안쪽(audit)은 성공하고 바깥(order)이 그 뒤에 실패한다
  REQUIRED       IllegalStateException          1      []
  REQUIRES_NEW   IllegalStateException          2      [audit]
  NESTED         IllegalStateException          1      []
-- ③ 나머지 전파 — 트랜잭션 없이 부를 때 / 트랜잭션 안에서 부를 때
  MANDATORY      IllegalTransactionStateException   트랜잭션 안
  NEVER          트랜잭션 없음                            IllegalTransactionStateException
  SUPPORTS       트랜잭션 없음                            트랜잭션 안
  NOT_SUPPORTED  트랜잭션 없음                            트랜잭션 없음
```

- 전파 일곱의 뜻과 표는 [`cs/database/24`](../../../cs/database/24-transaction-boundaries-in-app-code/2-summary.md) 4절에 있다. 여기서는 **두 가지 실패에서 무엇이 남는가**만 본다.
- **`REQUIRED`(기본)** — 안쪽은 바깥과 같은 트랜잭션에 참여한다. 안쪽이 롤백 규칙에 맞는 예외로 끝나면 그 트랜잭션에 "롤백만 된다"는 표시가 남는다. 바깥이 예외를 잡고 정상 반환해도 커밋은 되지 않고, 호출한 쪽은 **`UnexpectedRollbackException`** 을 받는다(①). 문서: "The outer caller needs to receive an UnexpectedRollbackException to indicate clearly that a rollback was performed instead". 잡아서 없던 일로 할 수 없다.
- **`REQUIRES_NEW`** — 안쪽이 따로의 트랜잭션이다. 안쪽의 실패가 바깥을 막지 않고(①), **바깥이 실패해도 안쪽은 이미 커밋돼 남는다**(② 의 `[audit]`). 연결을 하나 더 쓴다. 문서: "the inner transaction acquires its own resources such as a new database connection". 풀이 마르는 위험은 `cs/database/24` 에 있다.
- **`NESTED`** — 같은 트랜잭션 안의 세이브포인트다. 안쪽의 실패는 세이브포인트까지만 되돌리고 바깥은 이어 간다(① 은 `REQUIRES_NEW` 와 같다). 그러나 **바깥이 실패하면 안쪽도 함께 사라진다**(② 는 `REQUIRED` 와 같다). 연결은 하나다. 문서: "PROPAGATION_NESTED uses a single physical transaction with multiple savepoints that it can roll back to". `Propagation.NESTED` 의 Javadoc 은 기본으로는 JDBC 의 `DataSourceTransactionManager` 에서만 된다고 적는다 — "Out of the box, this only applies to the JDBC DataSourceTransactionManager".
- 그래서 고르는 물음은 하나다 — **바깥이 실패해도 안쪽의 기록이 남아야 하는가.** 남아야 하면(실패 기록 · 감사 로그) `REQUIRES_NEW`, 안쪽만 포기하고 이어 가면 되면 `NESTED`, 함께 성공하거나 함께 실패해야 하면 `REQUIRED` 로 두고 예외를 잡지 않는다.
- `MANDATORY` 는 트랜잭션이 없으면, `NEVER` 는 있으면 `IllegalTransactionStateException` 이다(③). "이 메서드는 서비스의 트랜잭션 안에서만 불려야 한다"를 코드로 적는 데 쓴다.
- 참여하는 쪽의 `readOnly` · `timeout` · `isolation` 은 **조용히 무시된다**. 읽기-쓰기인 바깥에 참여한 `@Transactional(readOnly = true, timeout = 1)` 메서드 안에서 읽기 전용인가를 묻자 `false` 였다(같은 실행의 ④). 문서: "a participating transaction joins the characteristics of the outer scope, silently ignoring the local isolation level, timeout value, or read-only flag (if any)". 매니저의 `validateExistingTransaction` 을 켜면 격리 수준과 읽기 전용이 맞지 않는 참여를 거절한다. 읽기 전용인 바깥에 읽기-쓰기인 안쪽이 참여하자 `IllegalTransactionStateException` 이었다(돌려 확인).

### (5) `readOnly` · `timeout` · `isolation` — 새로 여는 트랜잭션의 속성

```java
@Transactional(readOnly = true) public String writeInReadOnly() { jdbc.update("INSERT …"); … }
@Transactional(timeout = 1) public void sleepThenQuery() { insert(…); sleep(1500); jdbc.queryForObject("SELECT COUNT(*) FROM ledger", …); }
@Transactional(timeout = 1) public void queryThenSleep() { insert(…); sleep(1500); }
@Transactional(timeout = 1) public void slowQuery()      { insert(…); jdbc.queryForObject(/* 1초를 넘기는 큰 조인 */, …); }
```

```text
===== 명령: java e5.E5Attributes 2>/dev/null (앞의 두 묶음) =====
-- readOnly = true 인 메서드에서 INSERT · enforceReadOnly = false
  writeInReadOnly()  약 0.0초 · 정상 반환 · readOnly=true
    남은 행: [readOnly]
-- timeout = 1 (초)
  sleepThenQuery()   약 1.5초 · TransactionTimedOutException — Transaction timed out: deadline was …
    남은 행: []
  queryThenSleep()   약 1.5초 · 정상 반환
    남은 행: [queryThenSleep]
  slowQuery()        약 1.0초 · QueryTimeoutException — StatementCallback; SQL [SELECT COUNT(*) FROM SYSTEM_RANGE(1,…
    뿌리 예외: JdbcSQLTimeoutException — Statement was canceled or the session timed out; SQL statement: SELECT…
    남은 행: []
```

- `timeout` 과 `isolation` 은 **트랜잭션을 새로 열 때만** 뜻이 있다. 이미 있는 것에 참여하면 `readOnly` 까지 셋 다 무시된다((4)절). Javadoc: "Exclusively designed for use with Propagation.REQUIRED or Propagation.REQUIRES_NEW since it only applies to newly started transactions"(`timeout`). 트랜잭션이 없을 때의 `NESTED` 도 새로 여는 쪽이라 `timeout` 이 걸렸다(돌려 확인).
- **`readOnly` 는 힌트다.** Javadoc: "This just serves as a hint for the actual transaction subsystem; it will not necessarily cause failure of write access attempts". H2 에서는 `INSERT` 가 성공했고 커밋됐다. H2 의 `setReadOnly` 문서가 그렇게 적는다: "it does not cause writes to be prohibited". PostgreSQL 에서는 같은 코드가 거절된다(`cs/database/24` 6절). 막힌다고 믿고 쓰지 않는다.
- `DataSourceTransactionManager.setEnforceReadOnly(true)` 는 `SET TRANSACTION READ ONLY` 문을 보낸다. Javadoc 은 이 문을 "as understood by Oracle, MySQL and Postgres" 라고 적는다. H2 는 이 문을 알아듣지 못해 **트랜잭션을 여는 것부터 실패했다** — `CannotCreateTransactionException` 이고 뿌리 예외는 그 문의 문법 오류였다(같은 실행의 마지막 묶음). 테스트는 H2, 운영은 다른 DB 인 구성에서 갈린다.
- **`timeout` 은 기한이고, 검사는 다음 SQL 을 만들 때 한다.** `TransactionTimedOutException` 의 Javadoc 은 이 예외가 "when an operation is attempted" 에 난다고 적는다. 기한이 지난 뒤 SQL 을 실행하려 하자 `TransactionTimedOutException` 이 났고 롤백됐다(`sleepThenQuery`). 기한이 지났어도 **그 뒤에 SQL 이 없으면 그대로 커밋됐다**(`queryThenSleep`). `JdbcTemplate` 이 문장을 만들 때마다 남은 시간을 그 문장의 질의 제한 시간으로 걸고, 남은 시간이 없으면 예외를 던진다(`DataSourceUtils.applyTimeout` · `ResourceHolderSupport.checkTransactionTimeout` — 7.1.1 의 소스). 돌고 있는 문장은 그 제한 시간으로 끊겼다(`slowQuery`).
- 그래서 `timeout` 은 메서드를 멈추는 장치가 아니다. 트랜잭션 안에서 외부 API 를 기다리는 시간은 이것으로 막히지 않는다. 그 호출을 트랜잭션 밖으로 빼는 것이 먼저다(`cs/database/24` 8절).
- `isolation` 은 트랜잭션을 열 때 연결에 건다. `isolation = Isolation.SERIALIZABLE` 인 메서드 안에서 연결의 격리 수준을 읽자 8(`TRANSACTION_SERIALIZABLE`)이었다(같은 실행). 격리 수준의 뜻은 `cs/database` 가 맡는다.

### (6) 코드로 여는 경계 — `TransactionTemplate`

```java
// @Transactional 도 @EnableTransactionManagement 도 없다. transaction = new TransactionTemplate(manager) 에 setName("import-batch")
public int importFile(boolean fail) {                  // 콜백의 앞 · 안 · 뒤에서 상태를 찍는다
    Integer count = transaction.execute(status -> {
        jdbc.update("INSERT INTO ledger VALUES ('row-1')");
        jdbc.update("INSERT INTO ledger VALUES ('row-2')");
        if (fail) { throw new IllegalStateException("셋째 줄이 깨졌다"); }
        return 2;
    });
    return count;
}
```

```text
===== 명령: java e6.E6Template 2>/dev/null (앞의 두 경우) =====
빈의 클래스: ImportService
-- importFile(fail = false)
    파일을 읽는 동안: 트랜잭션 없음
    콜백 안: 트랜잭션 안 · 이름 import-batch
    콜백 뒤: 트랜잭션 없음
  돌려준 값: 2 · 남은 행: [row-1, row-2]
-- importFile(fail = true)
    파일을 읽는 동안: 트랜잭션 없음
    콜백 안: 트랜잭션 안 · 이름 import-batch
  호출한 쪽이 받은 예외: IllegalStateException · 남은 행: []
```

- `TransactionTemplate` 은 **콜백 하나가 트랜잭션 하나**다. 프록시가 없다 — 빈의 클래스가 그대로이고 `@EnableTransactionManagement` 도 필요 없다. 그래서 자기 호출의 문제도 없다. 같은 클래스 안에서 부르는 메서드를 이것으로 감싸자 예외 뒤에 행이 남지 않았다(돌려 확인).
- 경계가 **메서드보다 좁아진다**. 파일을 읽는 동안에는 트랜잭션이 없고 쓰는 줄들만 감싸였다. 느린 일과 DB 쓰기가 한 메서드에 섞여 있을 때 쓴다.
- 콜백이 예외를 던지면 롤백하고 그 예외를 그대로 내보낸다. 콜백은 checked 예외를 던질 수 없으므로 `@Transactional` 의 "checked 예외는 커밋" 규칙이 끼어들 자리가 없다. 예외 없이 되돌리려면 콜백이 받은 `status` 에 `setRollbackOnly()` 를 부른다 — 정상 반환이었고 행은 남지 않았다(같은 실행의 셋째 경우). 돌려줄 값이 없으면 `executeWithoutResult` 를 쓴다.
- 전파 · 격리 수준 · 제한 시간 · 이름은 템플릿 객체에 적는다. 문서: "Being able to set the transaction name explicitly is also something that can be done only by using the programmatic approach". 템플릿은 설정을 들고 있으므로 설정이 다르면 객체를 따로 만든다 — "you need to create two distinct TransactionTemplate instances". 전파를 `REQUIRES_NEW` 로 둔 둘째 템플릿으로 쓴 행은 바깥 콜백이 실패해도 남았다(같은 실행의 넷째 경우).
- 어느 쪽을 쓰는가. 문서: "Programmatic transaction management is usually a good idea only if you have a small number of transactional operations". 트랜잭션이 걸리는 메서드가 많으면 선언하는 쪽이 낫고, 경계가 메서드와 맞지 않는 몇 곳만 템플릿으로 연다. Spring Boot 는 트랜잭션 매니저가 하나면 `TransactionTemplate` 빈을 등록해 둔다(`TransactionAutoConfiguration` — Boot 4.2.1 의 소스).

### (7) ★ 커밋 뒤에 할 일 — `@TransactionalEventListener`

`OrderService.place` 가 행을 넣고 `publisher.publishEvent(new OrderPlaced(…))` 로 이벤트를 낸다. 리스너는 `@EventListener` 하나와 `@TransactionalEventListener` 의 단계(phase)마다 하나씩이다.

```text
===== 명령: java e7.E7Events 2>/dev/null (첫 경우 — fallbackExecution 리스너의 줄은 뺐다) =====
-- place(fail = false) — 커밋
    place: 이벤트를 낸다
      [@EventListener]
    place: 이벤트를 낸 다음 줄
      [BEFORE_COMMIT]
      [AFTER_COMMIT]
      [AFTER_COMPLETION]
  place 가 돌아왔다
```

- `@EventListener` 는 **이벤트를 낸 그 줄에서** 돈다 — 트랜잭션 안이고, 아직 커밋될지 모른다. 여기서 메일을 보내면 롤백된 주문의 메일이 나간다. 이 리스너가 던진 예외는 `place` 안으로 들어와 트랜잭션을 롤백시켰다(돌려 확인).
- `@TransactionalEventListener` 는 이벤트를 **붙잡아 두었다가 트랜잭션이 끝나는 단계에** 돌린다. 기본은 `AFTER_COMMIT` 이다. 문서: "The valid phases are BEFORE_COMMIT, AFTER_COMMIT (default), AFTER_ROLLBACK, as well as AFTER_COMPLETION". `place` 가 예외로 끝나 롤백된 둘째 경우에는 `BEFORE_COMMIT` 과 `AFTER_COMMIT` 이 빠지고 `AFTER_ROLLBACK` 과 `AFTER_COMPLETION` 이 돌았다. 리스너는 `place` 가 호출한 쪽으로 돌아오기 전에 돈다.
- **트랜잭션 없이 낸 이벤트는 버려진다.** 같은 실행의 셋째 경우(트랜잭션 없는 메서드에서 냈다)에서 `@EventListener` 만 돌았다. 문서: "If no transaction is running, the listener is not invoked at all, since we cannot honor the required semantics". `fallbackExecution = true` 를 준 리스너는 그 자리에서 바로 돌았다. `@Transactional` 이 조용히 빠진 메서드((1) · (2)절)에서는 리스너도 조용히 빠진다.

커밋 뒤의 리스너가 하는 일과 실패를 따로 돌렸다. 경우마다 `place()` 는 `order` 행을 넣고 이벤트를 낸다.

```text
===== 명령: java e7b.E7AfterCommit 2>/dev/null (여섯 경우 가운데 셋) =====
-- AFTER_COMMIT 리스너가 JdbcTemplate 으로 그냥 쓴다
    리스너 안: 트랜잭션이 열려 있나 true
  place() 정상 반환
  남은 행: [mail-log, order]
-- AFTER_COMMIT 리스너에 @Transactional (기본 REQUIRED)
  기동 실패: IllegalStateException — @TransactionalEventListener method must not be annotated with @Transactional unless when declared as REQUIRES_NEW or NOT_SUPPORTED: public void e7b.RequiredListener.afterCommit(e7b.OrderPlaced)
-- AFTER_COMMIT 리스너가 예외를 던진다
  place() 정상 반환
  남은 행: [order]
```

- **문서와 이 PC의 관찰이 어긋난 곳** — 커밋 뒤의 리스너 안에서는 트랜잭션이 아직 "열려 있다"고 나온다. 커밋은 끝났지만 연결이 스레드에 묶여 있기 때문이다. Javadoc 은 여기서 쓴 것이 확정되지 않는다고 경고한다: "any data access code triggered at this point will still "participate" in the original transaction, but changes will not be committed to the transactional resource". 그런데 이 판과 H2 에서는 그 행(`mail-log`)이 **남았다**. `DataSourceTransactionManager` 가 정리하면서 연결의 자동 커밋을 되돌리는데(`doCleanupAfterCompletion` 의 `setAutoCommit(true)`), JDBC 는 그때 진행 중인 트랜잭션을 커밋하게 돼 있다 — "If this method is called during a transaction and the auto-commit mode is changed, the transaction is committed"(`java.sql.Connection`). 매니저와 드라이버에 달린 결과라 기대지 않는다.
- 커밋 뒤에 DB 에 써야 하면 리스너에 `@Transactional(propagation = Propagation.REQUIRES_NEW)` 를 단다. Javadoc: "Use PROPAGATION_REQUIRES_NEW for any transactional operation that is called from here". 그렇게 하자 행이 남았다(같은 실행의 다른 경우). 그냥 `@Transactional` 만 달면 **기동이 실패한다**(둘째 경우 — `RestrictedTransactionalEventListenerFactory`, 7.1.1 의 소스).
- **커밋 뒤 리스너의 예외는 호출한 쪽에 가지 않는다.** `place()` 는 정상 반환했고 주문은 남았으며 예외는 표준 오류의 로그로만 남았다(셋째 경우). 커밋 뒤 · 롤백 뒤 · 완료 뒤 리스너는 `afterCompletion` 콜백에서 돌고(`TransactionalApplicationListenerSynchronization` 의 소스), 그 콜백의 예외는 Javadoc 대로 "will be logged but not propagated" 다. `TransactionSynchronization` 을 손으로 등록해 `afterCommit` 에서 던진 예외는 다르다 — 커밋은 그대로인데 호출한 쪽으로 나갔다(돌려 확인 · Javadoc 도 "will be propagated to the caller"). 메일이 실패해도 주문은 성공으로 답한다.
- `BEFORE_COMMIT` 리스너의 예외는 반대다. 커밋을 막고 호출한 쪽으로 나간다 — `place()` 가 그 예외를 던졌고 행은 남지 않았다(같은 실행의 다른 경우).
- 커밋 뒤의 리스너는 메모리 안의 약속이다. 커밋 직후 프로세스가 죽으면 돌지 않는다. "커밋되면 꼭 보낸다"가 필요하면 보낼 것을 같은 트랜잭션에 행으로 적는다([`cs/distributed/16`](../../../cs/distributed/16-outbox-and-dual-write/2-summary.md)).

### (8) 요청의 길 위에서 — 트랜잭션은 서비스 메서드와 함께 닫힌다

04번의 길(필터 → 인터셉터 → 컨트롤러 → 반환값 쓰기)에 `@Transactional` 서비스를 얹고 자리마다 트랜잭션이 열려 있는지 찍었다(필터와 인터셉터의 줄은 첫 요청에서만 찍게 했다). `/orders/audit` 의 서비스는 (4)절 ① 의 `REQUIRED` 꼴(안쪽의 실패를 잡는다)이고, `/orders/receipt` 의 컨트롤러는 이 설정에 쓸 변환기가 없는 타입을 돌려준다.

```text
===== 명령: java e8.E8Request 2>/dev/null =====
-- GET /orders/place
  [트랜잭션 없음] 필터 — 들어갈 때
  [트랜잭션 없음]   인터셉터 preHandle
  [트랜잭션 없음]     컨트롤러 — 서비스를 부르기 전
  [트랜잭션 열림]       서비스 place() 안
  [트랜잭션 없음]     컨트롤러 — 서비스가 돌아온 뒤
  [트랜잭션 없음]   인터셉터 postHandle
  [트랜잭션 없음]   인터셉터 afterCompletion
  [트랜잭션 없음] 필터 — 나올 때
  → 상태 200 · 본문 placed · 남은 행: [order]
-- GET /orders/audit
  [트랜잭션 없음]     컨트롤러 — 서비스를 부르기 전
  [트랜잭션 열림]       서비스 placeWithAudit() 의 끝
  [트랜잭션 없음]     @ExceptionHandler(UnexpectedRollbackException)
  → 상태 409 · 본문 rolled back · 남은 행: []
-- GET /orders/receipt
  [트랜잭션 없음]     컨트롤러 — 서비스를 부르기 전
  [트랜잭션 열림]       서비스 place() 안
  [트랜잭션 없음]     컨트롤러 — 서비스가 돌아온 뒤
  → 상태 406 · 본문 (컨테이너의 오류 쪽) · 남은 행: [order]
-- GET /orders/receipt-in-controller-tx
  [트랜잭션 열림]     컨트롤러 — 서비스를 부르기 전
  [트랜잭션 열림]       서비스 place() 안
  [트랜잭션 열림]     컨트롤러 — 서비스가 돌아온 뒤
  → 상태 406 · 본문 (컨테이너의 오류 쪽) · 남은 행: [order]
```

- 트랜잭션은 **`@Transactional` 메서드의 프록시 호출과 수명이 같다**. 서비스에 달았으면 컨트롤러가 서비스를 부르는 줄에서 열리고, 그 줄이 돌아올 때는 이미 커밋돼 있다. 필터 · 인터셉터 · 컨트롤러의 나머지 줄 · 반환값 쓰기는 모두 트랜잭션 밖이다.
- **커밋이 실패하면 예외는 서비스를 부른 줄에서 나온다.** `/orders/audit` 에서 서비스 메서드는 끝 줄까지 갔고 값을 돌려주려 했다. 그런데 컨트롤러의 "돌아온 뒤" 줄은 찍히지 않았다 — 그 자리에 `UnexpectedRollbackException` 이 왔다. 서비스의 코드를 읽어서는 보이지 않는 예외다. 컨트롤러 쪽에서 04번의 예외 해석기 줄을 타고 `@ExceptionHandler` 가 받았다.
- **응답을 쓰다 실패해도 커밋은 되돌아가지 않는다.** `/orders/receipt` 는 406 으로 끝났는데 행은 남았다. 반환값을 쓰는 일이 서비스가 돌아온 뒤이기 때문이다. 클라이언트는 실패로 보고 다시 보낼 수 있다 — 같은 주문이 두 번 들어간다. 다시 보내도 되게 만드는 쪽(멱등 키)의 이야기다.
- `@Transactional` 을 컨트롤러 메서드에 달아도 이 점은 같다. 넷째 요청(`receipt` 와 같은 일을 하는 컨트롤러 메서드에 `@Transactional` 을 달았다)에서 컨트롤러의 줄들은 트랜잭션 안으로 들어왔지만, 반환값 쓰기는 여전히 그 밖이어서 406 이었고 행은 남았다. 컨트롤러에 달면 트랜잭션이 넓어질 뿐이다.
- 설정이 놓인 자리도 본다. 문서: "@EnableTransactionManagement and <tx:annotation-driven/> look for @Transactional only on beans in the same application context in which they are defined". 서블릿의 컨텍스트와 뿌리 컨텍스트를 나눈 구성(04번)에서 켜는 설정을 한쪽에만 두면 다른 쪽의 빈은 (1)절의 첫 경우처럼 조용히 빠진다.

## 문법 — 형태와 규칙

| 하려는 일 | 쓰는 것 | 규칙 |
|---|---|---|
| 선언한 트랜잭션을 켠다 | `@EnableTransactionManagement` + 트랜잭션 매니저 빈 | 없으면 오류 없이 꺼진다. Boot 는 스스로 켠다 |
| 메서드를 트랜잭션으로 감싼다 | `@Transactional`(메서드 · 클래스) | 메서드에 달면 클래스의 것은 쓰이지 않는다. 부모가 선언한 메서드 · `private` · (하위 클래스 프록시의) `final` 에는 걸리지 않는다 |
| checked 예외에도 되돌린다 | `rollbackFor = …` 또는 `rollbackOn = ALL_EXCEPTIONS` | 규칙이 여럿이면 예외의 타입에 가까운 것이 쓰인다. 이름 규칙은 글자가 들어 있으면 맞는다 |
| 예외 없이 되돌린다 | `TransactionAspectSupport.currentTransactionStatus().setRollbackOnly()` | 문서는 권하지 않는다 |
| 이미 있는 트랜잭션과의 관계를 정한다 | `propagation = REQUIRED` · `REQUIRES_NEW` · `NESTED` · `MANDATORY` … | 참여하면 `readOnly` · `timeout` · `isolation` 은 무시된다 |
| 메서드보다 좁은 경계를 연다 | `TransactionTemplate.execute` · `executeWithoutResult` | 프록시가 필요 없다. 설정은 템플릿 객체마다 |
| 커밋된 뒤에 한다 | `@TransactionalEventListener` | 트랜잭션 없이 낸 이벤트는 버려진다. DB 에 쓰려면 `REQUIRES_NEW` |

## 어디서 틀리나

### 1. ★ 안쪽의 예외를 잡았으니 나머지는 커밋될 것이라 믿는다

- 안쪽이 `REQUIRED` 면 바깥은 정상 반환하고도 `UnexpectedRollbackException` 으로 끝나고 전부 사라진다((4)절 ①). 안쪽만 포기할 일이면 `NESTED` 나 `REQUIRES_NEW` 로 떼거나, 안쪽이 예외 대신 결과 값으로 실패를 알리게 한다.

### 2. ★ 실패 기록을 `NESTED` 로 남긴다

- 바깥이 롤백되면 세이브포인트 안의 것도 함께 사라진다((4)절 ②). "실패했다는 기록"이 실패와 함께 없어진다. 바깥의 결과와 상관없이 남아야 하는 것은 `REQUIRES_NEW` 다.

### 3. `timeout` 을 걸었으니 오래 걸리면 끊길 것이라 믿는다

- 기한은 다음 SQL 을 만들 때와 도는 SQL 에만 걸린다((5)절). 마지막 SQL 뒤에 외부 호출을 기다리는 메서드는 기한을 넘기고도 커밋된다. 외부 호출에는 그쪽의 제한 시간을 따로 건다.

### 4. ★ 커밋 뒤 리스너에서 DB 에 쓰거나, 리스너의 실패로 요청이 실패하길 기대한다

- 쓴 것이 남는지는 매니저와 드라이버에 달렸고 문서는 남지 않는다고 적는다. 리스너의 예외는 로그로만 간다((7)절). 쓰려면 `REQUIRES_NEW`, 실패가 요청을 실패시켜야 하면 커밋 전에 한다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| `@Transactional` 은 표시이고 켜는 설정이 있어야 한다 · 아무 이름의 매니저 빈이나 쓴다 | 문서의 보장 | 「Using @Transactional」 |
| 매니저가 없거나 둘이면 기동이 아니라 첫 호출에서 실패한다 | 구현(이 판) | `TransactionAspectSupport.determineTransactionManager` 가 호출 때 찾는다 |
| 메서드의 설정이 클래스의 것을 대신한다 · 부모가 선언한 메서드에는 닿지 않는다 · 6.0 부터 `protected` · 패키지 전용에도 걸린다 | 문서의 보장 | 「Using @Transactional」 · `@Transactional` 의 Javadoc |
| `private` 메서드에만 단 빈도 프록시가 되고 트랜잭션은 걸리지 않는다 | 이 PC의 관찰 | (2)절 |
| 기본 롤백 규칙 · 가장 센 규칙이 쓰인다 · "세다"는 상속 단계가 가깝다는 뜻이다 · 이름 규칙은 포함으로 맞는다 · `rollbackOn` | 문서의 보장 | 「Rolling Back a Declarative Transaction」 · 「@Transactional Settings」 · `RuleBasedTransactionAttribute` 의 Javadoc |
| 예외로 끝난 `Future` 를 돌려주면 그 예외에 롤백 규칙을 댄다(checked 면 기본 규칙에서 커밋) | 구현(이 판) | `TransactionAspectSupport.invokeWithinTransaction`. 문서는 롤백한다고만 적는다 |
| `REQUIRED` 의 안쪽 실패는 `UnexpectedRollbackException` · `REQUIRES_NEW` 는 따로의 연결 · `NESTED` 는 세이브포인트 · 참여하는 쪽의 속성은 무시된다 | 문서의 보장 | 「Transaction Propagation」 |
| `readOnly` 는 힌트다 | 문서의 보장 | `@Transactional.readOnly` 의 Javadoc |
| H2 는 읽기 전용 트랜잭션의 쓰기를 막지 않고 `SET TRANSACTION READ ONLY` 를 알아듣지 못한다 | 이 PC의 관찰 | (5)절. 앞의 것은 H2 의 `setReadOnly` 문서에도 있다 |
| `timeout` 의 기한 뒤에 SQL 이 없으면 커밋된다 | 구현(이 판) | 문서는 연산을 하려 할 때 검사한다고만 적는다(`TransactionTimedOutException` 의 Javadoc). 커밋하는 길에는 검사가 없다 — `DataSourceUtils.applyTimeout` · `ResourceHolderSupport`. `JdbcTemplate` 과 `DataSourceTransactionManager` 에서 본 것이다 |
| 트랜잭션 없이 낸 이벤트는 트랜잭션 리스너에 가지 않는다 · 단계는 넷이다 | 문서의 보장 | 「Transaction-bound Events」 |
| 커밋 뒤 리스너가 쓴 것은 커밋되지 않는다 | **문서와 관찰이 다르다** | Javadoc 은 커밋되지 않는다고 적는다. 이 판과 H2 에서는 남았다(`setAutoCommit(true)`) |
| 커밋 뒤 리스너의 `@Transactional` 은 `REQUIRES_NEW` · `NOT_SUPPORTED` 만 된다 | 문서의 보장 | `RestrictedTransactionalEventListenerFactory` 의 Javadoc(6.1 부터). 기동 때 실패한다는 것은 이 PC의 관찰이다 |
| 커밋 뒤 리스너의 예외는 로그로만 간다 | 문서의 보장 | `TransactionSynchronization.afterCompletion` 의 Javadoc. 리스너가 그 콜백에서 돈다는 것은 소스다 |
| 응답을 쓰다 실패해도 서비스의 커밋은 남는다 | 이 PC의 관찰 | (8)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 쓰지 않는다 |
|---|---|---|
| 함께 성공하거나 함께 실패해야 하는 쓰기 여럿 | 서비스의 메서드 하나에 `@Transactional`(기본 `REQUIRED`) | 저장소 메서드마다 따로 |
| 바깥이 실패해도 남아야 하는 기록 | `REQUIRES_NEW` | `NESTED` · `REQUIRED` |
| 실패해도 되는 곁가지 쓰기 | `NESTED`(JDBC) 또는 결과 값으로 실패를 알린다 | `REQUIRED` 로 참여시키고 예외를 잡는다 |
| 느린 일과 쓰기가 한 메서드에 섞였다 | 쓰기만 `TransactionTemplate` 으로 감싼다 | 메서드 전체에 `@Transactional` |
| 커밋된 뒤에만 해야 하는 일(알림) | `@TransactionalEventListener` | `@EventListener` · 메서드의 마지막 줄 |
| 읽기만 하는 메서드 | `readOnly = true`(힌트로) | 쓰기를 막는 장치로 믿기 |

## 핵심 문장

- `@Transactional` 은 표시다. `@EnableTransactionManagement` 와 트랜잭션 매니저 빈이 있어야 돌고, 없으면 오류 없이 트랜잭션 없이 돈다. 클래스에 단 것은 부모가 선언한 메서드에 닿지 않고, 메서드에 단 것은 클래스의 것을 통째로 대신한다.
- 커밋과 롤백은 메서드가 끝난 뒤 프록시에서 일어나고, 던져진 예외의 타입에 가장 가까운 롤백 규칙이 정한다. 기본은 unchecked 만 롤백이다. 잡은 예외는 프록시가 모른다.
- `REQUIRED` 로 참여한 안쪽의 실패는 잡아도 바깥의 커밋을 막는다(`UnexpectedRollbackException`). 바깥이 실패해도 남아야 하면 `REQUIRES_NEW`, 안쪽만 되돌리면 되면 `NESTED` 다.
- `readOnly` 는 힌트이고 `timeout` 은 SQL 을 만들 때 검사되는 기한이다. 둘 다 이미 있는 트랜잭션에 참여할 때는 무시된다.
- 트랜잭션은 서비스 메서드가 돌아올 때 닫힌다. 커밋의 실패는 그 호출 줄에서 나오고, 그 뒤 응답을 쓰다 난 실패는 커밋을 되돌리지 못한다. 커밋 뒤의 일은 `@TransactionalEventListener` 에 두되 그 실패는 호출한 쪽에 가지 않는다.

## 관련 자료

- [`../README.md`](../README.md) — Spring 주제 목록(이 주제는 05번) · [03번 프록시 기반 AOP 와 자기 호출](../03-proxy-based-aop-and-self-invocation/2-summary.md)(자기 호출 · 프록시의 종류) · [04번 MVC 요청의 수명](../04-mvc-request-lifecycle/2-summary.md)(요청이 지나는 단 · 예외 해석기)
- [`cs/database/24`](../../../cs/database/24-transaction-boundaries-in-app-code/2-summary.md) — 트랜잭션 경계의 원리, 전파의 표, `REQUIRES_NEW` 의 교착, 트랜잭션 안의 외부 호출, PostgreSQL 에서의 `readOnly` · [`cs/distributed/16`](../../../cs/distributed/16-outbox-and-dual-write/2-summary.md) — 커밋과 발행을 함께 묶는 법 · [`cs/software-design/33`](../../../cs/software-design/33-aop-and-proxies/2-summary.md) — 프록시의 원리
- [`opensource/spring-framework` 의 트랜잭션](../../../opensource/spring-framework/architecture/transaction/README.md) — 인터셉터에서 커밋 · 롤백까지를 소스로 · [`issue/cross-cutting/database/transaction-boundary-scope`](../../../issue/cross-cutting/database/transaction-boundary-scope/2-summary.md) — 경계가 너무 넓거나 밖에 있던 사례
- Spring Framework 참조 문서(7.1.1) — [Understanding the Declarative Transaction Implementation](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-decl-explained.html) · [Using @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) · [Rolling Back a Declarative Transaction](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html) · [Transaction Propagation](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/tx-propagation.html) · [Programmatic Transaction Management](https://docs.spring.io/spring-framework/reference/data-access/transaction/programmatic.html) · [Choosing Between Programmatic and Declarative](https://docs.spring.io/spring-framework/reference/data-access/transaction/tx-decl-vs-prog.html) · [Transaction-bound Events](https://docs.spring.io/spring-framework/reference/data-access/transaction/event.html)
- Javadoc — [`@Transactional`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/annotation/Transactional.html) · [`@EnableTransactionManagement`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/annotation/EnableTransactionManagement.html) · [`Propagation`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/annotation/Propagation.html) · [`DataSourceTransactionManager`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/jdbc/datasource/DataSourceTransactionManager.html) · [`TransactionSynchronization`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/support/TransactionSynchronization.html) · [`@TransactionalEventListener`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/event/TransactionalEventListener.html) · [`java.sql.Connection`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Connection.html) · H2 의 [`JdbcConnection`](https://h2database.com/javadoc/org/h2/jdbc/JdbcConnection.html)
- 소스(태그 `v7.1.1`) — [`TransactionAspectSupport`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-tx/src/main/java/org/springframework/transaction/interceptor/TransactionAspectSupport.java) · [`RuleBasedTransactionAttribute`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-tx/src/main/java/org/springframework/transaction/interceptor/RuleBasedTransactionAttribute.java) · [`ResourceHolderSupport`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-tx/src/main/java/org/springframework/transaction/support/ResourceHolderSupport.java) · [`DataSourceUtils`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-jdbc/src/main/java/org/springframework/jdbc/datasource/DataSourceUtils.java) · [`DataSourceTransactionManager`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-jdbc/src/main/java/org/springframework/jdbc/datasource/DataSourceTransactionManager.java) · [`RestrictedTransactionalEventListenerFactory`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-tx/src/main/java/org/springframework/transaction/annotation/RestrictedTransactionalEventListenerFactory.java) · [`TransactionalApplicationListenerSynchronization`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-tx/src/main/java/org/springframework/transaction/event/TransactionalApplicationListenerSynchronization.java) · [`TransactionTimedOutException`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-tx/src/main/java/org/springframework/transaction/TransactionTimedOutException.java)
- Spring Boot(태그 `v4.2.1`) — [`TransactionAutoConfiguration`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/module/spring-boot-transaction/src/main/java/org/springframework/boot/transaction/autoconfigure/TransactionAutoConfiguration.java) · [`DataSourceTransactionManagerAutoConfiguration`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/module/spring-boot-jdbc/src/main/java/org/springframework/boot/jdbc/autoconfigure/DataSourceTransactionManagerAutoConfiguration.java)

## 용어 풀이

- **트랜잭션 매니저(transaction manager)** — 트랜잭션을 실제로 열고 커밋 · 롤백하는 빈. JDBC 면 `DataSourceTransactionManager` 다.
- **전파(propagation)** — 트랜잭션이 이미 있는 채로 `@Transactional` 메서드가 불렸을 때 참여할지 새로 열지를 정하는 속성.
- **세이브포인트(savepoint)** — 트랜잭션 안에 찍어 두는 되돌림 지점. 거기까지만 롤백할 수 있다.

## 더 들어가면

- `REQUIRED` 로 참여한 안쪽이 실패하면 트랜잭션 전체를 롤백으로 표시하는 것은 매니저의 기본값이다(`globalRollbackOnParticipationFailure`). 끄면 롤백할지를 트랜잭션을 연 쪽이 정하게 된다(`AbstractPlatformTransactionManager` 의 Javadoc. 돌리지 않음).
- `@Transactional` 메서드 안에서 새로 만든 스레드는 그 트랜잭션 밖이다. 부른 스레드에서는 열림, 새 스레드에서는 없음이었다(돌려 확인). Javadoc: "This does NOT propagate to newly started threads within the method". 까닭은 `cs/database/24` 3절에 있다.

## 실행 환경

**기준 소스** — Spring Framework 참조 문서 7.1.1(쪽의 `version` 이 7.1.1 인 것을 확인했다)의 위 「관련 자료」 일곱 쪽, Javadoc 의 `@Transactional` · `@EnableTransactionManagement` · `Propagation` · `DataSourceTransactionManager` · `AbstractPlatformTransactionManager` · `TransactionSynchronization` · `@TransactionalEventListener`(이 Javadoc 쪽들의 머리는 "Spring Framework 7.1.0 API" 였다), 태그 `v7.1.1` 의 소스 파일 여덟(소스에 적힌 Javadoc 포함), Spring Boot 태그 `v4.2.1` 의 소스 둘, JDK 21 의 `java.sql.Connection` 과 H2 의 `JdbcConnection` Javadoc. 같은 날 Maven Central 의 최신 판은 `spring-tx` 7.1.1 · `h2` 2.6.260 이었다.\
**실행 검증** — 출력은 전부 「이 판」에서 실제로 돌려 받은 것이다. 출력의 글자는 고치지 않았다. 다만 한 실행의 일부만 실은 곳이 있고 명령 줄에 그렇게 적었다 — (1)절은 넷째 경우를, (4)절은 ④ 를, (5)절은 `isolation` 과 `enforceReadOnly` 의 묶음을, (6)절은 셋째 · 넷째 경우를, (7)절의 첫 출력은 `fallbackExecution` 리스너의 줄과 둘째 · 셋째 경우를, 둘째 출력은 여섯 경우 가운데 셋을 뺐다. 실지 않은 부분의 결과는 그 절의 글에 적었다. (5)절의 예외 문구는 프로그램이 60 ~ 70자에서 자르고 기한의 날짜를 `…` 로 가려 찍었다. 소스는 그 절이 쓰는 줄만 옮겼다(`…` 는 줄인 자리다). "돌려 확인"이라 적은 것은 출력을 싣지 않고 결과만 적은 실행이다. "돌리지 않음"이라 적은 것(Spring Boot 의 자동 설정 · `globalRollbackOnParticipationFailure`)은 문서나 소스의 문장만 옮겼다.\
**판** — 구현 층과 관찰 층에 넣은 것(「구현 세부사항 대 언어 보장」의 표)은 7.1.1 과 H2 2.6.260 에서 본 것이다. 다른 판과 다른 DB 에서는 다시 확인한다.
