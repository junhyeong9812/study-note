# history/spring/framework-3.x — 정답

## 정답

### 1. 어노테이션을 새길 수 없는 빈

- 2.5의 컴포넌트 스캔과 스테레오타입으로 내가 작성한 빈은 XML 없이 등록할 수 있게 됐지만, 서드파티 객체처럼 어노테이션을 붙일 수 없는 빈을 자바 코드만으로 "정의"하는 수단(`@Configuration`/`@Bean`)은 아직 없었다 — 그래서 이런 빈은 여전히 XML `<bean>`의 몫이었다.
- 자극: 자바 진영에 Guice(Google) 같은 순수 코드 기반 DI 컨테이너가 등장해 "타입 안전한 자바 설정"의 매력을 보여줬다.
- 바탕: Java 5가 충분히 보급된 2009년, Spring 3.0은 코드베이스를 Java 5 기준으로 재정비하고 JavaConfig를 코어에 정식 편입했다.
- 그 결과 "XML이냐 어노테이션이냐 자바냐"라는 세 가지 설정 스타일이 모두 갖춰졌다.
- 근거: 「시대적 배경」

### 2. 빈은 메서드로, 연결은 메서드 호출로

- 별도 프로젝트였던 JavaConfig가 코어로 들어오며, XML 한 줄 없이 자바 클래스(`@Configuration`)로 컨테이너를 구성할 수 있게 됐다.
- `<bean id="dataSource" …>`였던 것이 `@Bean`이 붙은 `dataSource()` 메서드가 되고, 메서드 몸통에서 `BasicDataSource`를 만들어 반환한다.
- `<constructor-arg ref="accountDao"/>`였던 것이 `new AccountServiceImpl(accountDao())`라는 자바 호출이 된다.
- 부트스트랩은 XML이 아니라 클래스를 넘긴다 — `new AnnotationConfigApplicationContext(AppConfig.class)`.
- 원문이 코드 주석에 적은 장점은 "타입 안전, 리팩토링 친화적"이다.
- 근거: 「Java 기반 설정 (@Configuration / @Bean) — 3.x의 핵심」

### 3. 뷰를 건너뛰고 컨버터가 본문을 만든다

- 경로의 `{id}` 토막은 `@PathVariable("id") long id`로 메서드 인자에 받는다.
- `@ResponseBody`가 붙은 메서드의 반환 객체는 `HttpMessageConverter`가 JSON(또는 XML)으로 자동 변환해 응답 본문으로 보낸다 — 원문 주석대로 "JSON으로 직렬화되어 응답".
- 두 갈래 모두 `DispatcherServlet`이 `HandlerMapping`으로 핸들러를 찾고 `HandlerAdapter`를 통해 컨트롤러를 호출하는 데까지는 같다.
- 뷰 기반 갈래는 `ModelAndView`를 받아 `ViewResolver`로 뷰 이름을 해석하고 `View`로 렌더링하지만, REST 갈래는 `ViewResolver`를 거치지 않고 `HttpMessageConverter`가 본문을 직렬화한다.
- 근거: 「Spring MVC의 REST 지원」

### 4. 어노테이션 두 개와 켜는 한 줄

- 오래 걸리는 메서드에는 `@Async`를 붙여 비동기 실행한다 — 원문 주석대로 "별도 스레드 실행"이고, 예시의 반환 타입은 `Future<Report>`다.
- 주기 작업에는 `@Scheduled(cron = "0 0 * * * *")`를 붙인다 — 원문 주석대로 "매시 정각"이다.
- 원문 예시의 설정 클래스 `TaskConfig`에는 `@EnableAsync` · `@EnableScheduling`이 함께 붙어 있다.
- 원문은 이 `@Enable*` 스타일을 "모듈 활성화 어노테이션"이라 부른다.
- 근거: 「선언적 비동기 / 스케줄링 (@Async, @Scheduled)」

### 5. 3.1의 `@Profile`은 클래스에만 붙는다

- 원문의 코드 주석대로 3.1의 `@Profile`은 `@Target(TYPE)`이라 클래스(설정) 단위로만 붙일 수 있다 — `@Bean` 메서드 단위 `@Profile`은 Spring 4.0부터 가능하다.
- 그래서 원문 예시는 설정 클래스를 둘로 나눴다 — `@Profile("dev")`가 붙은 `DevDataSourceConfig`와 `@Profile("prod")`가 붙은 `ProdDataSourceConfig`가 각각 `dataSource` 빈을 정의한다.
- dev는 `EmbeddedDatabaseBuilder`로 만든 임베디드 DB(H2 등), prod는 `jndiDataSource()`로 얻는 운영 DB다.
- 근거: 「환경 추상화 / 프로파일 (@Profile) — 3.1」

### 6. 선언은 메서드에, 제품은 뒤로

- 서비스 메서드에는 `@Cacheable("books")` 한 줄로 캐싱을 선언한다.
- 캐시 추상화는 백엔드(EhCache · ConcurrentMap 등)와 무관한 선언적 캐싱이라, 캐싱을 선언하는 코드에 캐시 제품의 이름이 나오지 않는다.
- 이 기능은 `@EnableCaching`으로 활성화한다.
- 근거: 「캐시 추상화 (@Cacheable) — 3.1」

### 7. 셋이 모두 완성되어 함께 남았다

- 원문은 이 시대에 세 가지 설정 스타일이 모두 완성되어 공존하게 됐다고 적는다.
- XML은 전통 방식으로, `c:`/`p:` 네임스페이스로 더 간결해졌다.
- 어노테이션 + 컴포넌트 스캔은 2.5에서 도입되어 계속 발전했다.
- Java Config(`@Configuration`/`@Bean`)는 3.0의 핵심으로, 타입 안전하고 IDE 리팩토링 · 디버깅에 강하다.
- 근거: 「설정 스타일의 변화」

### 8. 자바로 하는 부트스트랩, 그리고 Boot

- `@Profile`은 `Environment` 추상화와 함께 개발/운영 등 환경별 빈 구성을 분리한다.
- `@PropertySource`는 프로퍼티 소스를 통합 관리한다.
- `@Enable*`은 모듈을 설정 클래스의 한 줄로 활성화한다 — `@EnableAsync` · `@EnableScheduling` · `@EnableCaching`, 그리고 Java 기반 MVC 설정 `@EnableWebMvc`.
- `WebApplicationInitializer`는 서블릿 3.0 기반으로 web.xml 없는 부트스트랩을 맡는다.
- 원문은 이 기능들로 "XML 0줄" 구성이 현실적으로 가능해진 것이 Spring Boot(2014)의 토대가 되며, 3.1/3.2의 자바 기반 부트스트랩 기능이 Spring Boot의 자동 구성 철학으로 직접 이어진다고 한다.
- 근거: 「선언적 비동기 / 스케줄링 (@Async, @Scheduled)」 · 「환경 추상화 / 프로파일 (@Profile) — 3.1」 · 「c: 네임스페이스, @EnableXxx 모듈 활성화」 · 「설정 스타일의 변화」 · 「마이너 버전별 변화」 · 「영향과 의의」
