# spring/06 — Spring Boot 테스트 슬라이스 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. (가) 일곱 모두 (나) 컨트롤러 · 어드바이스 · 필터와 목으로 채운 서비스 (다) 메인 클래스뿐 (라) 실패 — `BookRepository` 빈이 없다

**출력**

```text
===== 명령: ./run.sh q1.FullTest q1.WebTest q1.JdbcSliceTest q1.RepositoryTest 2>/dev/null =====
(가) 내 빈: [BookAdvice, BookController, BookRepository, BookService, IsbnFormatter, LibraryApplication, TraceFilter] · MockMvc 없다 · DataSource 있다
(나) 내 빈: [BookAdvice, BookController, BookService, LibraryApplication, TraceFilter] · MockMvc 있다 · DataSource 없다
(다) 내 빈: [LibraryApplication] · MockMvc 없다 · DataSource 있다
  [실패] beans() — UnsatisfiedDependencyException: Error creating bean with name 'q1.RepositoryTest': Unsatisfied dependency expressed through field 'repository': No qualifying bean of type 'q1.BookRepository' available: expected at least 1 bean which qualifies as autowire candida…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'q1.BookRepository' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {@org.springframework.beans.factory.annotation.Autowired(required=true)}
(성공한 테스트 3개 · 실패 1건)
```

(질문의 테스트마다 컨텍스트에서 패키지 `q1` 의 빈과 `MockMvc` · `DataSource` 빈이 있는지를 찍는 줄을 더해 돌렸다.)

**왜 그런가**

- 네 테스트 모두 같은 메인 클래스(`LibraryApplication`)에서 출발한다. 테스트의 패키지에서 위로 올라가며 찾기 때문이다. 다른 것은 **스캔에서 건지는 종류와 켜는 자동 설정**이다.
- (가) `@SpringBootTest` 는 전부 띄운다. 일곱이 모두 있고 `DataSource` 가 있다. 서버는 띄우지 않고, `MockMvc` 빈도 없다 — `@AutoConfigureMockMvc` 를 더해야 생긴다.
- (나) `@WebMvcTest` 는 웹 쪽의 종류만 건진다 — 컨트롤러 · 어드바이스 · `Filter`. `@Service` 인 `BookService` 는 스캔되지 않았고, 목록에 있는 것은 `@MockitoBean` 이 만든 목이다. `@Repository` 와 보통의 `@Component`(`IsbnFormatter`)는 없다. 자동 설정도 줄어 `DataSource` 가 없고 `MockMvc` 가 실린다.
- (다) `@JdbcTest` 는 `DataSource` 와 `JdbcTemplate` 쪽만 싣는다. 내 클래스는 메인 클래스뿐이다. **`@Repository` 도 실리지 않는다.**
- (라) 그래서 `BookRepository` 를 주입받으려는 테스트는 실패한다. 컨텍스트는 떴고, 테스트 객체에 주입하다 실패했다 — 뿌리 예외는 `NoSuchBeanDefinitionException` 이고 없는 빈의 타입을 말한다. `@Import(BookRepository.class)` 를 더하면 된다.

### 2. (가) 200 · `{"id":1,"owner":"kim"}` (나) 200 · 본문 없음 (다) 200 · `total 0` (라) 404 · `no cart 7` (마) 404 · 본문 없음

**출력**

```text
===== 명령: ./run.sh q2.CartControllerTest 2>/dev/null =====
(가) GET /carts/1        → 상태 200 · 본문 {"id":1,"owner":"kim"}
(나) GET /carts/1        → 상태 200 · 본문 (없음)
(다) GET /carts/1/total  → 상태 200 · 본문 total 0
(라) GET /carts/7        → 상태 404 · 본문 no cart 7
(마) GET /coupons/1      → 상태 404 · 본문 (없음)
(성공한 테스트 4개 · 실패 0건)
```

(질문의 주석 자리에 요청을 보내고 상태와 본문을 찍는 줄을 더해 돌렸다.)

**왜 그런가**

- (가) 목에 정해 준 대로 `CartView` 가 돌아오고 JSON 이 된다.
- (나) (다) **목은 테스트 메서드가 끝날 때마다 비워진다.** 앞 테스트가 정해 둔 `find(1)` 의 답은 남아 있지 않다. 아무것도 정해 주지 않은 목은 돌려줄 타입의 빈 값을 돌려준다 — `CartView` 에는 `null`, `int` 에는 `0` 이다. 컨트롤러는 `null` 을 그대로 돌려줘 **200 에 빈 본문**이 되고, `"total " + 0` 은 `total 0` 이 된다.
- (나)에서 상태 코드만 보면 통과한다. 놓치는 것은 "본문이 비었다"는 것이고, 그것은 이 테스트가 서비스의 답을 정해 주지 않았다는 뜻이다. 본문까지 확인해야 목을 빠뜨린 것이 드러난다.
- (라) 목이 던진 예외를 `CartAdvice` 가 받아 404 로 바꿨다. `@WebMvcTest(CartController.class)` 로 컨트롤러를 골라도 **어드바이스는 실린다**.
- (마) 고른 컨트롤러만 실리므로 `CouponController` 는 없다. 경로가 없으니 404 다. `MockMvc` 에서는 이 404 의 본문이 비어 있다.

### 3. (가) 뜨지 못한다 — `RateClient` 가 없다 (나) 200 · `2600 won` (다) 200 · `2000 won` (라) 뜨지만 404 — 안쪽의 `@Configuration` 이 메인 설정을 대신한다

**출력**

```text
===== 명령: ./run.sh q3.ImportOneTest q3.ImportBothTest q3.TestConfigurationTest q3.ConfigurationTest 2>/dev/null =====
  [실패] price() — IllegalStateException: Failed to load ApplicationContext for [WebMergedContextConfiguration@21263314 testClass = q3.ImportOneTest, locations = [], classes = [q3.PriceApplication], contextInitializerClasses = [], activeProfiles = [], propertySourceDescri…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'q3.RateClient' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
(나) 내 빈: [PriceApplication, PriceController, PriceService, RateClient]
     GET /prices/2 → 상태 200 · 본문 2600 won
(다) 내 빈: [PriceApplication, PriceController, TestConfigurationTest$Fakes, TestConfigurationTest$Fakes$1]
     GET /prices/2 → 상태 200 · 본문 2000 won
(라) 내 빈: [ConfigurationTest$Fakes, ConfigurationTest$Fakes$1]
     GET /prices/2 → 상태 404 · 본문 (없음)
(성공한 테스트 3개 · 실패 1건)
```

(질문의 테스트마다 패키지 `q3` 의 빈과 요청의 결과를 찍는 줄을 더해 돌렸다. `Fakes$1` 은 `PriceService` 를 이어받은 이름 없는 클래스다.)

**왜 그런가**

- (가) `@Import` 는 진짜 빈을 싣는다. 진짜 `PriceService` 는 `RateClient` 를 받아야 하는데 슬라이스에는 없다. **진짜를 넣으면 그것이 기대는 것까지 따라 넣어야 한다.**
- (나) 둘 다 넣으면 뜬다. 진짜 계산이 돌아 `2 × 1300` 이다. 기대는 것이 적을 때만 쓸 만한 길이다.
- (다) 안쪽의 `@TestConfiguration` 은 메인 설정에 **더해진다**. 컨트롤러가 그대로 있고 내가 만든 가짜가 서비스 자리에 들어갔다.
- (라) 안쪽의 `@Configuration` 은 메인 설정을 **대신한다**. Boot 는 테스트가 설정 클래스를 스스로 대면 메인 클래스를 찾지 않는다. 컨텍스트에 내 빈은 가짜 서비스뿐이고 **컨트롤러가 없다**. 컨텍스트는 오류 없이 뜨고, 요청은 맡을 핸들러가 없어 404 가 된다.
- (라)가 위험한 것은 실패의 모양이다. "빈이 없다"가 아니라 "404 가 왔다"여서 경로를 잘못 적은 것처럼 보인다.

### 4. (가) `[seed, a]` (나) `[seed, b]` (다) `[seed, b, seed]` (라) `[seed, b, seed, c]` (마) `[seed, b, seed, c, seed]` — 확정돼 남은 것은 넷

**출력**

```text
===== 명령: ./run.sh q4.StockRepositoryTest 2>/dev/null =====
(가) [seed, a]
(나) [seed, b]
(다) [seed, b, seed]
(라) [seed, b, seed, c]
(마) [seed, b, seed, c, seed]
(성공한 테스트 5개 · 실패 0건)
```

(질문의 소스 그대로 돌렸다.)

**왜 그런가**

- `@JdbcTest` 는 테스트 메서드마다 트랜잭션을 열고 끝나면 롤백한다. `@BeforeEach` 는 **그 트랜잭션 안에서** 돈다. 그래서 `seed` 는 그 테스트의 운명을 따른다.
- (가) `seed` 와 `a` 가 보인다. 끝나면 둘 다 롤백된다.
- (나) 앞의 것은 없다. `seed` 와 `b` 가 보이고, `@Commit` 이라 **둘 다 확정된다** — `seed` 도 함께다.
- (다) 확정된 `seed` · `b` 에 이번 테스트의 `seed` 가 더해져 보인다. 이번 `seed` 는 롤백된다.
- (라) `NOT_SUPPORTED` 라 트랜잭션이 없다. `@BeforeEach` 의 `seed` 도 `c` 도 실행되는 순간 확정된다.
- (마) 확정된 넷(`seed` · `b` · `seed` · `c`)에 이번 `seed` 가 더해져 다섯이 보이고, 이번 것은 롤백된다.
- 끝난 뒤 남은 것은 **넷**이다. 남은 `seed` 는 둘째(커밋)와 넷째(트랜잭션 없음) 테스트의 것이고, 첫째 · 셋째 · 다섯째의 것은 사라졌다. `@Commit` 이나 `NOT_SUPPORTED` 를 하나라도 쓰면 그 뒤의 테스트는 깨끗한 DB 에서 시작하지 못한다.

### 5. (가) `[tea]` · `[paid tea]` · `[]` (나) `[]` · `[paid tea]` · `[]` (다) 정상 반환 (라) `[milk]` · `[paid milk, paid tea]` · `[milk]` (마) `IllegalTransactionStateException`

**출력**

```text
===== 명령: ./run.sh q5.RolledBackTest q5.CommittedTest 2>/dev/null =====
(가) 결제 [tea] · 이력 [paid tea] · 보낸 영수증 []
(나) 결제 [] · 이력 [paid tea] · 보낸 영수증 []
(다) refund → 정상 반환 · 결제 [] · 이력 [paid tea] · 보낸 영수증 []
(라) 결제 [milk] · 이력 [paid milk, paid tea] · 보낸 영수증 [milk]
(마) refund → IllegalTransactionStateException · 결제 [milk] · 이력 [paid milk, paid tea] · 보낸 영수증 [milk]
(성공한 테스트 5개 · 실패 0건)
```

(질문의 주석 자리에 세 목록을 찍는 줄을 더하고 `refund` 를 `try` 로 감싸 돌렸다.)

**왜 그런가**

- `RolledBackTest` 는 테스트가 트랜잭션을 열고 끝나면 롤백한다. 서비스의 `@Transactional`(`REQUIRED`)은 그 트랜잭션에 **참여**할 뿐이다.
- (가) `pay` 가 돌아와도 커밋은 없다. 결제 행은 같은 트랜잭션 안이라 보인다. 이력은 `REQUIRES_NEW` 라 **제 트랜잭션으로 이미 커밋됐다**. 영수증은 가지 않았다 — `AFTER_COMMIT` 리스너는 커밋이 있어야 돈다.
- (나) 결제는 롤백돼 없다. **이력은 남았다.** 테스트의 롤백은 테스트의 트랜잭션에만 미친다. 영수증은 끝내 가지 않았다.
- (다) `refund` 에는 `@Transactional` 이 없는데 `MANDATORY` 인 `cancel` 을 부른다. 테스트의 트랜잭션이 열려 있으므로 `cancel` 은 그것에 참여해 **정상으로 돈다**.
- (라) `CommittedTest` 에는 테스트의 트랜잭션이 없다. `pay` 는 운영처럼 제 트랜잭션을 열고 커밋한다. 결제가 남고, 커밋 뒤에 영수증이 갔다. 이력에는 앞 클래스가 남긴 `paid tea` 가 보인다 — 같은 컨텍스트와 DB 를 다시 쓰기 때문이다.
- (마) 같은 `refund` 가 여기서는 `IllegalTransactionStateException` 이다. 트랜잭션이 없기 때문이다. **운영의 모습은 이쪽이다.**
- 그래서 `RolledBackTest` 만 믿으면 — 깨지는 것은 `refund` 다(빠뜨린 `@Transactional` 이 테스트의 트랜잭션에 가려졌다). 확인하지 못한 것은 영수증이 실제로 가는가(커밋 뒤의 동작)다. 덤으로 이 클래스는 롤백되지 않는 이력 행을 DB 에 남겨 뒤의 테스트에 보인다.

### 6. 1 · 2 · 3 · 3 · 4 · 4 · 5 — `T4` 는 `T2` 의 것을, `T6` 는 `T1` 의 것을 다시 쓰고, `T2` 와 `T3` 는 따로 뜬다

**출력**

```text
===== 명령: ./run.sh q6.T1PlainTest q6.T2MockTest q6.T3MockTest q6.T4MockTest q6.T5PropertyTest q6.T6DirtyTest q6.T7PlainTest 2>/dev/null =====
  T1PlainTest · 지금까지 뜬 컨텍스트 1
  T2MockTest · 지금까지 뜬 컨텍스트 2
  T3MockTest · 지금까지 뜬 컨텍스트 3
  T4MockTest · 지금까지 뜬 컨텍스트 3
  T5PropertyTest · 지금까지 뜬 컨텍스트 4
  T6DirtyTest · 지금까지 뜬 컨텍스트 4
  T7PlainTest · 지금까지 뜬 컨텍스트 5
(성공한 테스트 7개 · 실패 0건)
```

(질문의 찍는 줄에 클래스 이름을 덧붙여 돌렸다.)

**왜 그런가**

- 컨텍스트는 설정을 키로 캐시에 담긴다. 키가 같으면 다시 쓰고 다르면 새로 띄운다.
- `T1` 이 첫 컨텍스트를 띄운다. `T2` 는 목 하나가 더해져 키가 달라 둘째를 띄운다.
- `T3` 는 `T2` 와 **같은 타입을 목으로 바꾸지만 필드의 이름이 다르다**(`mail` · `mailClient`). 필드 이름도 키에 들므로 셋째가 뜬다. 함께 쓰지 않는다.
- `T4` 는 타입도 이름도 `T2` 와 같다. `T2` 의 컨텍스트를 다시 쓴다(3 그대로).
- `T5` 는 테스트 프로퍼티가 달라 넷째를 띄운다.
- `T6` 는 설정이 `T1` 과 같아 그것을 다시 쓴다(4 그대로). 그런데 `@DirtiesContext` 라 끝난 뒤 그 컨텍스트를 캐시에서 빼고 닫는다.
- 그래서 `T7` 은 설정이 `T1` 과 같은데도 **다섯째를 새로 띄운다**.
- 일곱 클래스에 컨텍스트 다섯이다. `T3` 의 필드 이름을 `mail` 로 맞추고 `T6` 의 `@DirtiesContext` 를 빼면 셋으로 줄어든다.

### 7. 없는 것은 `JdbcTemplate` 이다 — `@ComponentScan` 이 슬라이스의 필터를 꺼서 `@Service` 와 `@Repository` 가 실렸다

**출력**

```text
===== 명령: ./run.sh q7.ReportControllerTest q7b.ReportControllerTest q7.ReportControllerMockedTest q7b.ReportControllerMockedTest 2>/dev/null =====
  [실패] count() — IllegalStateException: Failed to load ApplicationContext for [WebMergedContextConfiguration@7e351d7 testClass = q7.ReportControllerTest, locations = [], classes = [q7.ReportApplication], contextInitializerClasses = [], activeProfiles = [], propertySourc…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'org.springframework.jdbc.core.JdbcTemplate' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
  [실패] count() — IllegalStateException: Failed to load ApplicationContext for [WebMergedContextConfiguration@6707a4bf testClass = q7b.ReportControllerTest, locations = [], classes = [q7b.ReportApplication], contextInitializerClasses = [], activeProfiles = [], propertySo…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'q7b.ReportService' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
  [실패] count() — IllegalStateException: Failed to load ApplicationContext for [WebMergedContextConfiguration@16e195cf testClass = q7.ReportControllerMockedTest, locations = [], classes = [q7.ReportApplication], contextInitializerClasses = [], activeProfiles = [], proper…
    뿌리 예외: NoSuchBeanDefinitionException: No qualifying bean of type 'org.springframework.jdbc.core.JdbcTemplate' available: expected at least 1 bean which qualifies as autowire candidate. Dependency annotations: {}
(q7b) @MockitoBean ReportService 를 더했다 · 내 빈: [ReportApplication, ReportController, ReportService] · GET /reports/count → 상태 200 · 본문 3
(성공한 테스트 1개 · 실패 3건)
```

(패키지 `q7` 은 질문의 소스이고 `q7b` 는 `@ComponentScan` 줄만 지운 것이다. 저마다 질문의 테스트와, `@MockitoBean ReportService` 를 더한 테스트를 돌렸다.)

**왜 그런가**

- `@WebMvcTest` 라면 `@Service` 는 실리지 않아야 한다. 그러면 컨트롤러가 받을 `ReportService` 가 없다고 실패한다 — `@ComponentScan` 줄을 지운 `q7b` 의 결과가 그것이다(둘째 줄).
- 질문의 소스는 다르게 실패한다. 없는 것이 `JdbcTemplate` 이다. `ReportService` 도 `ReportRepository` 도 **실렸고**, 리포지토리가 받을 `JdbcTemplate` 에서 막혔다. 웹 슬라이스에는 JDBC 의 자동 설정이 없다.
- 까닭은 메인 클래스의 `@ComponentScan` 이다. `@SpringBootApplication` 이 품은 스캔에는 슬라이스가 빈을 걸러 내는 데 쓰는 제외 필터가 붙어 있는데, 직접 적은 `@ComponentScan` 이 그것을 덮는다. 필터가 꺼지면 패키지의 모든 컴포넌트가 실린다.
- `@MockitoBean ReportService` 를 더해도 **통과하지 못한다**(셋째 줄). 서비스는 목으로 바뀌지만 `ReportRepository` 는 여전히 스캔돼 `JdbcTemplate` 을 찾는다. 스캔이 풀린 슬라이스는 목 하나로 막을 수 없다.
- 되살리는 길 둘 — ① `@ComponentScan` 을 메인 클래스에서 떼어 **다른 `@Configuration` 클래스로 옮긴다**. 슬라이스는 보통의 `@Configuration` 을 스캔하지 않으므로 따라오지 않는다. ② 메인 클래스의 `@ComponentScan` 에 `@SpringBootApplication` 이 달던 제외 필터 둘(`TypeExcludeFilter` · `AutoConfigurationExcludeFilter`)을 다시 적는다.

### 8. (가) 201 · `[kim]` (나) `[]` (다) 응답 없이 예외가 테스트로 (라) 404 · 본문 없음 (마) 201 · `[lee]` (바) `[lee]` (사) 500 · JSON (아) 404 · JSON

**출력**

```text
===== 명령: ./run.sh q8.MockEnvironmentTest q8.RunningServerTest 2>/dev/null =====
(가) POST /tickets?name=kim → 상태 201 · 본문 issued kim · 읽은 행 [kim]
(나) 다음 테스트 · 읽은 행 []
(다) GET /tickets/0 → 응답 없음 — 풀리지 않은 예외(뿌리 IllegalStateException)
(라) GET /seats     → 상태 404 · 본문 (없음)
(마) POST /tickets?name=lee → 상태 201 · 본문 issued lee · 읽은 행 [lee]
(바) 다음 테스트 · 읽은 행 [lee]
(사) GET /tickets/0 → 상태 500 · 본문 {"timestamp":"…","status":500,"error":"Internal Server Error","path":"/tickets/0"}
(아) GET /seats     → 상태 404 · 본문 {"timestamp":"…","status":404,"error":"Not Found","path":"/seats"}
(성공한 테스트 4개 · 실패 0건)
```

(질문의 주석 자리에 요청을 보내고 결과를 찍는 줄을 더해 돌렸다. `timestamp` 의 값은 `…` 로 가려 찍었다.)

**왜 그런가**

- (가) (나) `MockMvc` 의 요청은 **테스트의 스레드**에서 돈다. 컨트롤러가 부른 `issue` 의 `@Transactional` 은 테스트가 연 트랜잭션에 참여한다. 테스트가 끝나며 롤백되므로 다음 테스트에는 행이 없다.
- (마) (바) 서버를 띄우면 요청은 **서버의 스레드**에서 돈다. 거기에는 테스트의 트랜잭션이 없다. `issue` 는 제 트랜잭션을 열고 커밋한다. 테스트의 `@Transactional` 은 그것을 되돌리지 못하고 행이 남는다.
- (나)와 (바)가 다른 까닭은 그래서 **스레드**다. 트랜잭션은 스레드에 묶인다.
- (다) (사) 컨트롤러가 던진 예외를 받는 `@ExceptionHandler` 가 없다. MVC 는 이것을 풀지 못하고 밖으로 내보낸다. 서버가 있으면 컨테이너가 받아 오류 쪽으로 다시 보내고 Boot 가 500 의 JSON 을 만든다. `MockMvc` 에는 컨테이너가 없어 예외가 **응답이 되지 않고 테스트로 나온다**.
- (라) (아) 없는 경로도 같다. 상태는 둘 다 404 인데 본문을 만드는 것은 컨테이너의 오류 쪽이라 `MockMvc` 에서는 비어 있다.
- (다)와 (사)가 다른 까닭은 **컨테이너**다. 클라이언트가 실제로 받는 오류 응답의 꼴은 서버를 띄운 테스트만 보여 준다.

### 9. ① ③ 은 문서의 보장, ④ 는 구현(이 판), ② ⑤ 는 이 PC의 관찰이다

**왜 그런가**

- ① **문서의 보장** — Boot 참조 문서가 `@WebMvcTest` 에서 보통의 `@Component` 빈은 스캔되지 않는다고 적고, 건지는 종류를 꼽는다.
- ② **이 PC의 관찰** — 문서는 `@SpringBootTest` 를 `@AutoConfigureMockMvc` 와 함께 쓸 수 있다고 적을 뿐, 없으면 빈이 없다고 적지 않는다. 컨텍스트를 띄워 빈이 없는 것을 보았다.
- ③ **문서의 보장** — Framework 참조 문서가 필드의 이름을 포함한 한정자가 컨텍스트를 따로 만들지를 정한다고 적고, 이름을 맞추라고 권한다.
- ④ **구현(이 판)** — 테스트마다 롤백한다는 것은 문서에 있다. 그 까닭이 애너테이션에 `@Transactional` 이 붙어 있어서라는 것은 4.2.1 의 소스에서 본 것이다.
- ⑤ **이 PC의 관찰** — 그렇게 적은 문장은 찾지 못했다. 따라 나오는 문장은 Framework 참조 문서의 "서비스의 트랜잭션은 보통 테스트가 관리하는 트랜잭션에 참여한다"와 "테스트의 트랜잭션은 기본으로 롤백된다"다. 참여한 트랜잭션은 커밋되지 않고, 커밋이 없으면 커밋 뒤의 리스너는 돌지 않는다.
- 문서에 문장이 없는 사실에 기대는 테스트에는 **본 판과 본 방법**을 함께 적는다. 판이 오르면 다시 돌려 볼 자리이기 때문이다. ⑤ 라면 기대지 않는 쪽이 낫다 — 커밋 뒤의 동작은 롤백되지 않는 테스트로 따로 확인한다.

## 실행 환경

출력은 Spring Boot 4.2.1 · Spring Framework 7.1.1 · JUnit Jupiter 6.1.3 · Mockito 5.24.0 · H2 2.5.252 · Tomcat 11.0.30 · JDK 21(Temurin 21.0.5) · Ubuntu 24.04.5 LTS 에서 실제로 돌려 받은 것이다. 테스트 클래스를 적은 차례대로 한 JVM 에서 돌렸고, 프로그램이 찍은 줄만 실었으며 글자는 고치지 않았다. `[실패]` 줄은 실패한 테스트의 예외를 230자에서 자른 것이다. 질문의 소스에 찍는 줄을 더해 돌린 곳은 그 자리에 적었다. 9번은 돌린 것이 아니라 정리 글의 「구현 세부사항 대 언어 보장」 표에서 온다.
