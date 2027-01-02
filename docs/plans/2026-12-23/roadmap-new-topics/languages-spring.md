# 로드맵의 새 주제 — languages/spring 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 01-bean-lifecycle-and-scopes — 빈의 수명과 범위 (2026-12-31)

### 범위

- 빈 하나가 쓸 수 있게 되기까지의 차례(생성자 · 주입 · Aware · 초기화 콜백 셋 · 후처리기), 초기화 콜백이 프록시를 입히기 전의 객체에서 도는 것, 싱글턴의 기동 때 생성과 `@Lazy`, 초기화 실패 때의 기동 중단, 소멸 콜백의 차례와 `close` · 셧다운 훅, `@Bean` 의 소멸 메서드 추론, 범위 여섯과 프로토타입의 수명, 싱글턴이 프로토타입을 쓰는 세 길(`ObjectProvider` · `@Lookup` · 범위 프록시).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "컨테이너가 내 객체에 언제 무엇을 하는가"이고, Spring Boot 없이 `AnnotationConfigApplicationContext` 로만 보였다.
- 갈래의 첫 주제라 `languages/spring/README.md` 를 함께 만들었다(주제 목록에는 쓰인 01번 줄만 — 뒤 주제는 쓰는 워커가 줄을 더한다). 뿌리 이름은 작업 목록의 `area_path` 대로 `languages/spring` 으로 두었고, `languages/config-formats` 처럼 `syntax/` 단 없이 주제 폴더를 바로 둔다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(453줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합 · 새 질문 하나) · `metadata.md`.

### 꼴에서 정한 것

- 정리 글 · 정답 글의 절 골격은 `languages/shell/syntax`(그 바탕인 `languages/go/syntax`)를 따랐다. 세 층의 이름은 「문서의 보장 / 구현(이 판) / 이 PC의 관찰」로 두었다 — Spring 에는 표준이 없고 참조 문서와 Javadoc 이 약속의 자리이기 때문이다.
- 질문 글은 번호 줄 하나에 질문 하나이고, 질문이 쓰는 소스는 그 질문의 몸 안에 코드 블록으로 넣었다. 질문의 소스는 정리 글의 실험과 글자가 조금 달라(찍는 글자가 답을 미리 말하지 않게) 질문마다 따로 돌렸다.
- `languages/` 는 `check_notes.py --all` 이 보지 않는다. 그래서 질문과 정답의 번호(1 ~ 9) · 단계 학습의 절 이름과 꼴(검사기의 `study_errors` 를 불러 오류 0) · 코드 블록의 언어 이름 · 상대 링크의 실존 · 정답 글로 가는 링크가 없는 것을 따로 대조했다. `check_question_form.py` 는 이 폴더를 본다(PASS).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 `PostConstruct` · `BeanPostProcessor` · `@Scope` · `ObjectProvider` · `DisposableBean` · prototype 을 찾았다. 판정은 (나) — 일부가 다뤄져 있어 그 부분은 짧게 쓰고 가리켰다.
- `cs/software-design/25-dependency-injection-and-composition-root` 4절과 실험 B 가 Captive Dependency 의 원리와 "싱글턴이 스레드 범위 빈을 붙잡는" 실험(직접 주입 · `ObjectProvider` · 범위 프록시)을 다룬다. 여기서는 그 원리와 스레드 범위 실험을 다시 쓰지 않고 가리켰다. 대신 거기에 없는 것 — 프로토타입을 싱글턴에 주입한 경우 · `@Lookup` · 프로토타입에 건 범위 프록시 · 프로토타입의 소멸 콜백 — 을 돌렸다.
- `cs/software-design/32-inversion-of-control-and-framework-flow` 가 `@PostConstruct` 를 후처리기가 부르는 호출 스택을 싣는다. 스택은 다시 싣지 않고 가리켰다.
- `opensource/spring-framework/architecture/bean-creation` · `container-refresh` 가 같은 차례를 소스로 따라간다. 소스의 길은 가리키기만 하고, 근거로 쓴 자리만 이름을 적었다.
- `issue/java/spring/framework-default-contracts` 의 "`@PostConstruct` 는 바깥 시스템의 준비를 보장하지 않는다"는 사례는 한 문장으로 가리켰다.
- 순환 참조 · 생성자 주입과 필드 주입의 비교는 `cs/software-design/25` 가 다루므로 쓰지 않았다. 빈을 등록하는 법과 조건부 빈은 02번, 프록시가 만들어지는 법과 자기 호출은 03번의 몫이라 한 줄씩만 두었다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — Customizing the Nature of a Bean(콜백의 차례 · 날 객체에서의 호출 · 싱글턴 생성 잠금 · `Lifecycle` · 셧다운 훅) · Bean Scopes(범위 여섯 · 프로토타입의 수명 · 범위 프록시) · Container Extension Points(`BeanPostProcessor`) · Lazy-initialized Beans · Using depends-on · Method Injection(`@Lookup`) · Using the @Bean Annotation(소멸 메서드 추론 · `proxyMode`) · Using @PostConstruct and @PreDestroy · Classpath Scanning(`@SessionScope` 의 정의). <https://docs.spring.io/spring-framework/reference/core/beans/factory-nature.html> 과 같은 자리의 쪽들.
- Javadoc `BeanFactory` — 초기화 · 소멸 메서드의 전체 차례. <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/beans/factory/BeanFactory.html>
- 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `DisposableBeanAdapter`(소멸 메서드 추론) · `DefaultSingletonBeanRegistry.destroySingletons`(등록의 거꾸로) · `AbstractApplicationContext.refresh`(실패 때 `destroyBeans`) · `AbstractAutowireCapableBeanFactory.initializeBean` · `RequestScope`(기본 `proxyMode`) · `SimpleThreadScope`.
- Spring Boot 참조 문서 원본(`spring-projects/spring-boot` 태그 `v4.2.1` 의 `spring-application.adoc`) — Application Exit 의 셧다운 훅 문장.
- JDK 21 `Runtime` 의 Javadoc — 종료 절차가 시작되는 경우와 `halt`. <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Runtime.html>
- Maven Central 의 `spring-context` 메타데이터 — 지금의 최신 판이 7.1.1 임을 확인.

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Framework 7.1.1 · jakarta.annotation-api 3.0.0 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. `javac` 로 엮고 `java -cp` 로 돌렸다(빌드 도구 없음).
- 돌린 것: 콜백의 차례(`E1Order`) · 날 객체와 대리 객체(`E2Raw`) · 기동 때 생성과 `@Lazy`(`E3Eager`) · 프로토타입과 세 길(`E4Prototype`) · 생성과 소멸의 차례(`E5Destroy`) · 초기화 실패(`E6Fail`) · 셧다운 훅(`E7Hook`) · 프로토타입의 범위 프록시와 등록되지 않은 범위(`E8Scope`) · 소멸 메서드 추론(`E9Infer`) · 질문의 소스 일곱(`Q1` ~ `Q8`) · 단계 학습의 바꾼 질문에 적은 답의 확인(`VMore`).
- 출력은 표준 출력만 실었고 글자를 고치지 않았다.
- 돌리지 않은 것: Spring Boot(셧다운 훅을 스스로 건다는 문장) · 웹 범위 넷(`request` · `session` · `application` · `websocket`)의 실제 동작 · `SmartLifecycle` 의 단계와 30초 · XML 설정. 문서의 문장만 옮기고 글에 "돌리지 않음"을 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/software-design/25-dependency-injection-and-composition-root/2-summary.md` 의 「4. 객체 수명(lifestyle)과 Captive Dependency」 끝 또는 관련 자료 — "Spring 에서 범위와 콜백을 쓰는 법 · 프로토타입의 수명은 `languages/spring/01-bean-lifecycle-and-scopes`".
- `cs/software-design/32-inversion-of-control-and-framework-flow/2-summary.md` 의 수명 주기 상태 기계 줄 아래 — 같은 주제로 가는 링크(콜백의 차례와 소멸).
- `opensource/spring-framework/architecture/bean-creation/README.md` 의 「다루지 않는 것」 — "쓰는 쪽에서 본 차례는 `languages/spring/01-…`".
- `languages/java/syntax/16-annotations` · `58-reflection` 의 「관련 자료」 — "애너테이션을 읽어 객체를 만들고 치우는 컨테이너는 `languages/spring/01-…`".
- `languages/README.md` 의 「축 ② 문법·API」 — Spring 갈래(`spring/`)를 더한다(지금은 "대상 언어 11개"로 적혀 있고 이 갈래는 언어가 아니며 `syntax/` 단이 없다).

### 확인하지 못한 것

- `@Component` 로 등록한 빈의 `close()` 가 `AutoCloseable` 일 때만 불린다는 것은 7.1.1 의 소스와 출력에서 본 것이다. 참조 문서에는 소멸 메서드 추론이 `AutoCloseable` 구현을 알아서 맞춘다는 문장까지만 있고 `@Component` 를 집어 말하지 않아 구현 층에 넣었다.
- "잡을 수 없는 시그널로 죽으면 셧다운 훅이 돌지 않는다"는 JDK 문서에서 그 문장을 찾지 못해 글에 쓰지 않았다. `halt` 가 종료 절차를 거치지 않는다는 데까지만 적고 시그널은 `cs/os/06-signals` 를 가리켰다.
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었고, 글에는 실험을 돌린 날짜를 적지 않았다.

### 출처 대조

사실 문장 약 130개를 새로 받은 원문(참조 문서 아홉 쪽 · Javadoc 셋 · 태그 `v7.1.1` 의 소스 · Spring Boot `v4.2.1` 의 문서 원본 · JDK 21 `Runtime`)과 견주고, 실험 열일곱을 새로 받은 jar 로 다시 돌렸다. 영문 인용과 출력은 글자까지 같았다. 정리 글 여덟 곳을 고치고 그에 맞춰 질문 둘(6 · 9번)과 정답 셋(4 · 6 · 9번) · 단계 학습의 6 · 9번을 고쳤다.

- 기동이 실패하면 이미 만든 싱글턴을 치우는 것은 구현이 아니라 문서의 보장이었다(`ConfigurableApplicationContext.refresh` 의 Javadoc). 9번의 답이 달라져 ⑤ 를 "서로 기대지 않는 싱글턴의 소멸 차례"로 바꿨다.
- 후처리기의 before 가 `@PostConstruct` 보다 먼저인 것은 관찰이 아니라 구현이다(`PostProcessorRegistrationDelegate`). 내 후처리기가 `MergedBeanDefinitionPostProcessor` 를 구현하면 뒤집히는 것을 돌려 보았다.
- `AutoCloseable` 을 맞추는 추론은 참조 문서에도 한 문장이 있었다. 6번이 층을 나누게 하던 것을 "무엇을 보고 부르는가"로 바꿨다.
- 더 말한 것을 줄였다 — `@Lazy` 가 통하지 않는 경우의 예외(받는 자리에도 붙이면 미뤄진다. 돌려 확인) · 범위 프록시가 늘 CGLIB 인 것처럼 적은 것 · 일찍 만들어진 빈이 후처리를 전혀 받지 못한다는 것 · JNDI 자원을 꼭 끄라는 것(문서의 "always" 는 `DataSource` 에 붙어 있다).
- 더 돌린 것: 기대지 않는 세 빈의 소멸 차례(`c` · `b` · `a`) · `@Bean` 으로 만든 빈의 `@Lookup` 이 채워지지 않는 것.

남은 약한 곳: 웹 범위 넷과 Spring Boot 의 셧다운 훅은 돌리지 않아 문서의 문장에만 기댄다. `@Component` 인 `AutoCloseable` 의 층은 문서의 한 문장을 어떻게 읽는가에 달렸다.

## 02-configuration-and-conditional-beans — 설정과 조건부 빈 (2026-12-31)

### 범위

- 빈 정의가 들어오는 세 길(스캔 · `@Bean` · `@Import`)과 이름 규칙, `@Configuration` 의 프록시와 라이트 모드(`proxyBeanMethods = false`), 같은 이름의 덮어쓰기, 같은 타입에서 고르기(`@Primary` · `@Qualifier` · `@Fallback`), `Environment` 의 프로퍼티 소스와 `@PropertySource` · `@Value`(기본값 · 풀리지 않는 플레이스홀더), `@Profile` 과 `default` 프로필, `@Conditional` 과 `Condition` 이 평가되는 때, Spring Boot 의 `@ConditionalOnMissingBean` 이 읽히는 차례를 타는 것과 자동 설정이 나중에 읽히는 것.
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "빈 정의가 등록되느냐를 무엇이 언제 정하는가"다. 01번이 정의가 있다고 치고 객체의 수명을 봤으므로 그 앞 단을 맡았다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(451줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`languages/spring/README.md`)에 02번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 `@Conditional` · `ConditionalOnMissingBean` · `proxyBeanMethods` · `@Profile` · `ConfigurationProperties` · `@PropertySource` · `@Primary` · `AutoConfiguration.imports` · `ImportSelector` 를 찾았다. 판정은 (나) — 일부가 다뤄져 있어 그 부분은 짧게 쓰고 가리켰다.
- `cs/software-design/36-extension-points-and-plugins` 3절과 실험 B 가 Spring Boot 자동 설정의 조건(`@ConditionalOnMissingBean` 이 물러나는 경우 · 반환 타입을 좁게 적었을 때 · 같은 이름의 충돌 · `--debug` 보고서)을 `SpringApplication` 으로 돌려 다룬다. 여기서는 그것들을 다시 돌리지 않고 가리켰다. 대신 거기에 없는 것 — Framework 의 `@Conditional` 자체, 조건이 평가되는 때, 보통의 설정 클래스에서 등록 차례에 따라 결과가 갈리는 것, 자동 설정이 차례와 무관한 것 — 을 `SpringApplication` 없이 돌렸다.
- `cs/software-design/48-configuration-and-12factor` 가 Spring Boot 의 소스 우선순위 · 환경 변수의 이름 규칙 · `@ConfigurationProperties` 와 기동 때 검증을 다룬다. 여기서는 Framework 의 기본 소스 둘과 `@PropertySource` 의 자리, 느슨한 해석기만 쓰고 나머지는 가리켰다.
- `opensource/spring-framework/architecture/container-refresh` · `resource-environment` 가 설정 클래스를 읽는 길과 `Environment` 를 소스로 따라간다. 소스의 길은 가리키기만 하고 근거로 쓴 자리만 이름을 적었다.
- `issue/java/spring/framework-default-contracts` 의 "같은 타입의 빈을 더했다가 깨진" 사례는 관련 자료에서 가리켰다. `history/spring` 의 3.x · 4.x 편이 `@Profile` · `@Conditional` 이 들어온 때를 다루므로 연혁은 쓰지 않았다.
- XML 설정 · `ImportSelector` 를 직접 쓰는 법 · `@ConfigurationProperties` 의 바인딩 규칙 · AOT 에서의 조건 평가는 쓰지 않았다. `@Configuration` 을 감싸는 프록시가 만들어지는 법은 03번의 몫이라 결과만 적었다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — Basic Concepts: @Bean and @Configuration(라이트 모드) · Using the @Configuration annotation(CGLIB 하위 클래스 · `final` 제약) · Using the @Bean Annotation(이름) · Composing Java-based Configurations(`@Import` · `@Conditional` · `static @Bean`) · Classpath Scanning(이름 규칙) · Bean Overview(Overriding Beans) · Environment Abstraction(프로필 · 프로퍼티 소스) · @Primary or @Fallback · Qualifiers(이름 맞추기와 `-parameters`) · Using @Value(느슨한 해석기). <https://docs.spring.io/spring-framework/reference/core/beans/java/basic-concepts.html> 과 같은 자리의 쪽들.
- Javadoc(7.1.1) — `@Conditional` · `Condition` · `ConfigurationCondition` · `@Configuration` · `@Profile` · `@PropertySource` · `@Fallback` · `@ComponentScan` · `@Import` · `@Bean` · `DeferredImportSelector`. <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Conditional.html> 과 같은 패키지.
- 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `ConditionEvaluator.shouldSkip`(단계와 두 번 평가) · `ConfigurationClassPostProcessor`(`IMPORT_BEAN_NAME_GENERATOR`) · `ConfigurationClassBeanDefinitionReader`(`isOverriddenByExistingDefinition`) · `ConfigurationClassUtils`(full · lite) · `DefaultListableBeanFactory.logBeanDefinitionOverriding` · `PropertySourceProcessor.addPropertySource` · `ProfileCondition`.
- Spring Boot(`spring-projects/spring-boot` 태그 `v4.2.1`) — 참조 문서 원본 `developing-auto-configuration.adoc`(Condition Annotations · 스캔 대상이 아니어야 한다는 문장) · `using/auto-configuration.adoc` · 소스 `SpringApplication` · `ApplicationProperties`(덮어쓰기의 기본값) · `AutoConfiguration`(`proxyBeanMethods = false`) · `AutoConfigurationImportSelector`(`DeferredImportSelector`) · `OnBeanCondition`(`REGISTER_BEAN`).

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Framework 7.1.1 · Spring Boot 4.2.1(`spring-boot` · `spring-boot-autoconfigure` — 조건 애너테이션과 자동 설정 실험에서만) · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. `javac -parameters` 로 엮고 `java -cp` 로 돌렸다(빌드 도구 없음 · `SpringApplication` 은 출처 대조에서 Boot 의 동작 둘을 볼 때만 띄웠다).
- 돌린 것: 세 길과 이름(`E1Register`) · 프록시와 라이트 모드(`E2Proxy`) · `final` 설정 클래스(`E2Final`) · 덮어쓰기와 로그(`E3Override`) · 후보 고르기(`E4Candidates`) · 프로퍼티와 플레이스홀더(`E5Environment`) · 프로필(`E6Profile`) · 클래스에 붙은 조건(`E7Conditional`) · 정의를 보는 조건의 차례(`E7Order`) · Boot 의 조건(`E8Boot`) · 자동 설정(`E9Auto`) · 질문의 소스 여덟(`Q1` ~ `Q8`) · 글에 "돌려 확인"이라 적은 것과 단계 학습의 바꾼 질문의 답(`VMore` · `VScan` · `VNoStore` · `VFallback`).
- 출력은 표준 출력만 실었다. 정리 글 (6)절은 다섯 번의 실행을 한 줄씩으로 줄여 모았다(그렇게 적었다).
- 돌리지 않은 것: `--debug` 보고서 · 안쪽 설정 클래스가 따로 스캔될 때의 조건 · 겹친 `@Bean` 메서드의 프로필 · XML. 문서나 소스의 문장만 옮기고 글에 "돌리지 않음"을 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/software-design/36-extension-points-and-plugins/2-summary.md` 의 「3. Spring Boot 자동 설정 — 조건부 빈」 끝 — "조건이 평가되는 때와 Framework 의 `@Conditional` · `@Profile` 을 쓰는 법은 `languages/spring/02-configuration-and-conditional-beans`".
- `cs/software-design/48-configuration-and-12factor/2-summary.md` 의 「3. Spring Boot의 우선순위」 끝 — "Boot 없이 Framework 만 쓸 때의 소스 차례와 풀리지 않는 `${…}` 의 동작은 `languages/spring/02-…`".
- `languages/spring/01-bean-lifecycle-and-scopes/2-summary.md` 의 들머리("빈을 무엇으로 등록하고 조건에 따라 고르는가는 02번 주제로")의 "02번 주제" 글자에 이 주제로 가는 링크.
- `opensource/spring-framework/architecture/container-refresh/README.md` 의 「다루지 않는 것」 또는 관련 자료 — "쓰는 쪽에서 본 설정 클래스와 조건은 `languages/spring/02-…`".
- `issue/java/spring/framework-default-contracts/2-summary.md` 의 관련 자료 — 같은 주제(`@Primary` · `@Fallback` · `@ConditionalOnMissingBean` 의 차례).

### 확인하지 못한 것

- **문서와 이 판이 어긋난 곳**: 참조 문서 「Overriding Beans」는 덮어쓰기를 기본값에서 INFO 로 적고 플래그를 `true` 로 두면 그 로그가 꺼진다고 적는다. 7.1.1 에서는 기본 상태에서 표준 오류에 아무것도 찍히지 않았고 `setAllowBeanDefinitionOverriding(true)` 를 준 실행에서 INFO 가 찍혔다(`logBeanDefinitionOverriding` 이 플래그를 뚜렷이 준 경우에만 INFO). 글에는 둘을 나란히 적고 구현 층에 넣었다. 다른 판에서 어떤지는 보지 않았다.
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었다.

### 출처 대조

사실 문장 약 120개를 새로 받은 원문(참조 문서 열 쪽 · Javadoc · 태그 `v7.1.1` 과 Spring Boot `v4.2.1` 의 소스와 문서 원본)과 견주고, 실험을 새로 받은 jar 로 모두 다시 돌렸다. 영문 인용과 출력은 글자까지 같았다. 정리 글의 사실 열 곳을 고치고 그에 맞춰 질문 하나(9번)와 정답 여섯(1 · 4 · 5 · 7 · 8 · 9번) · 단계 학습 한 곳을 고쳤다.

- 틀린 것: "프로퍼티를 보는 조건은 차례를 타지 않는다"는 `@PropertySource` 로 더한 파일에서 깨진다(`@Import` 의 차례를 바꿔 돌려 확인). "클래스에 붙은 조건은 두 번 평가된다"는 `@Import` 로 들어온 클래스의 경우이고, 직접 넘기면 세 번 · `@Bean` 메서드에 달면 한 번이다. `@Qualifier` 는 목록으로 받는 자리에서도 거른다.
- 층을 옮긴 것: 나중에 읽힌 설정 클래스의 정의가 남는 것은 `AnnotationConfigApplicationContext` 의 Javadoc 에, `@Import` 로 넣은 클래스의 이름에 패키지가 붙는 것은 `ConfigurationClassPostProcessor` 의 Javadoc 에 문장이 있어 둘 다 문서의 보장으로 옮겼다.
- 더 말한 것을 줄였다 — 이름 맞추기가 "마지막"이라는 것(소스에는 그 뒤의 단이 더 있다) · 덮어쓰기 로그의 INFO 조건 · 덮어쓰기를 꺼도 통하는 예외가 "하나"라는 것 · 클래스 이름의 첫 글자가 늘 소문자가 된다는 것(`URLParser`).
- 더 돌린 것: `SpringApplication` 으로 띄운 Boot 의 덮어쓰기 거절과 플레이스홀더 실패(설정기는 자동 설정이 등록하므로 자동 설정을 켰을 때만) · `-parameters` 없이 엮었을 때의 이름 맞추기 실패 · 주는 쪽의 `@Qualifier`.

남은 약한 곳: 안쪽 설정 클래스의 조건과 겹친 `@Bean` 메서드의 프로필은 돌리지 않아 문서의 문장에만 기댄다. 덮어쓰기 로그가 문서와 다른 것은 7.1.1 에서만 보았다.

## 03-proxy-based-aop-and-self-invocation — 프록시 기반 AOP 와 자기 호출 (2026-12-31)

### 범위

- 애스펙트를 적으면 빈이 프록시로 바뀌는 것(`@EnableAspectJAutoProxy` · `@Aspect` 는 따로 빈이어야 한다 · 맞는 메서드가 있는 빈만), 포인트컷의 지시자(`execution` · `within` · `@annotation` · `bean` · `args`)와 잘못 적은 식의 동작, 어드바이스 다섯과 한 애스펙트 안의 차례, `@Around` 가 돌려줄 값을 맡는 것, 자기 호출이 내 애스펙트 · `@Async` · `@Cacheable` 에 똑같이 걸리지 않는 것, 고치는 세 길(빈 나누기 · 자기 주입 · `AopContext.currentProxy()`)을 돌린 결과, 프록시 밖의 나머지(자기 초기화 콜백 · 안에서 만든 메서드 참조 · 필드), 프록시의 종류가 쓰는 쪽에 보이는 자리(Framework 와 Boot 의 기본값 · 하나로 합쳐지는 설정 · 7.0 의 `@Proxyable`).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "이 호출이 프록시를 거쳤는가"다. 01번이 "(프록시)"라는 칸으로 남긴 자리를 맡았고, `@Transactional` 을 쓰는 법은 05번의 몫으로 남겼다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(459줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`languages/spring/README.md`)에 03번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 자기 호출 · self-invocation · `AopContext` · `exposeProxy` · `proxyTargetClass` · `JdkDynamicAopProxy` · `@Aspect` 를 찾았다. 판정은 (나) — 원리 쪽이 깊게 다뤄져 있어 범위를 쓰는 법으로 좁혔다.
- `cs/software-design/33-aop-and-proxies` 가 프록시의 원리를 실험과 함께 다룬다 — JDK 동적 프록시와 CGLIB 의 구조와 고르는 규칙, 구현 타입으로 찾을 때의 실패, 내 애스펙트의 자기 호출, `final` 메서드의 `NullPointerException` 과 `final` 클래스의 기동 실패, 애스펙트 사이의 차례(재시도와 트랜잭션), TypeScript 데코레이터와의 견줌. 여기서는 이것들을 다시 돌리지 않고 절마다 가리켰다. 자기 호출의 해법은 그 글이 코드 하나(빈 나누기)와 문장으로만 적으므로, 세 길을 모두 돌린 결과를 이쪽에 두었다.
- 여기에만 있는 것: 애스펙트를 적는 법과 꺼지는 경우(`@Component` 없음 · 자동 프록시 없음), 포인트컷 지시자와 틀린 식의 조용한 통과, 한 애스펙트 안의 어드바이스 차례, `void` 인 `@Around`, `@Async` · `@Cacheable` 의 자기 호출, 자기 주입과 `AopContext` 의 제약, 초기화 콜백 · 메서드 참조 · 필드, `@Proxyable` 과 하나로 합쳐지는 프록시 설정.
- `cs/database/24-transaction-boundaries-in-app-code` 가 자기 호출로 트랜잭션이 빠지는 경우를 다루고 이 갈래의 05번도 트랜잭션을 맡으므로, `@Transactional` 은 한 문장으로 가리키기만 했다.
- `opensource/spring-framework/architecture/aop-proxy` 가 프록시를 만들고 호출을 넘기는 길을 소스로 따라간다. 소스의 길은 가리키기만 하고 근거로 쓴 자리만 이름을 적었다.
- `languages/spring/01` (2)절이 "초기화 콜백은 프록시를 입히기 전의 객체에서 돈다"를 실험으로 보였다. 여기서는 그것을 가리키고, 다른 빈의 초기화 콜백에서 부르면 걸린다는 쪽을 돌렸다. 범위 프록시(01번 (9)절)와 `@Configuration` 의 하위 클래스(02번 (2)절)는 다시 쓰지 않았다.
- XML 설정(`<aop:config>`) · 인트로덕션(`@DeclareParents`) · `ProxyFactory` 를 직접 쓰는 법 · AspectJ 로 바이트코드에 끼우는 법은 쓰지 않았다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — AOP Concepts · Spring AOP Capabilities and Goals · AOP Proxies · Enabling @AspectJ Support · Declaring an Aspect · Declaring a Pointcut(지시자 · `execution` 의 꼴 · `args` 와의 차이 · 프록시 종류마다 걸리는 메서드) · Declaring Advice(다섯 어드바이스 · `void` 인 `@Around` · Advice Ordering) · Proxying Mechanisms(기본값 · 합쳐지는 설정 · `@Proxyable` · Understanding AOP Proxies 의 세 길) · Using @Autowired(Self Injection) · Task Execution and Scheduling(`@Async` 의 프록시 모드와 초기화 콜백) · Declarative Annotation-based Caching · Using @Transactional(프록시 모드의 같은 문장). <https://docs.spring.io/spring-framework/reference/core/aop/proxying.html> 과 같은 자리의 쪽들.
- Javadoc — `@EnableAspectJAutoProxy`(`proxyTargetClass` · `exposeProxy` · `aspectjweaver` 가 있어야 한다는 문장) · `AopContext` · `@Proxyable` · `AopUtils` · `@EnableAsync` · `@Async`. <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/EnableAspectJAutoProxy.html> 과 같은 자리.
- 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `AspectJExpressionPointcut.matches`(식을 읽다 난 예외를 DEBUG 로 적고 넘기는 자리) · `DefaultAopProxyFactory.createAopProxy` · `AopContext` · `JdkDynamicAopProxy`(`setCurrentProxy`) · `CglibAopProxy` · `AbstractAutoProxyCreator` · `AutoProxyUtils`.
- Spring Boot(`spring-projects/spring-boot` 태그 `v4.2.1`) — 참조 문서 원본 `features/aop.adoc`(기본이 CGLIB · `spring.aop.proxy-target-class`) · 소스 `AopAutoConfiguration`.
- Maven Central 의 메타데이터 — `spring-aop` 의 최신 판이 7.1.1, `aspectjweaver` 의 최신 판이 1.9.27 임을 확인.

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Framework 7.1.1 · AspectJ weaver 1.9.27 · commons-logging 1.3.5 · micrometer-observation 1.18.1 · jakarta.annotation-api 3.0.0 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. `javac -parameters` 로 엮고 `java -cp` 로 돌렸다(빌드 도구 없음 · Spring Boot 없음).
- 돌린 것: 애스펙트와 프록시(`E1Basic` — 자동 프록시를 켠 것과 뺀 것) · 포인트컷 여덟(`E2Pointcut`) · 틀린 포인트컷 셋과 인터페이스에만 단 애너테이션(`E2Wrong`) · 어드바이스 다섯의 차례(`E3Advice`) · `void` 인 `@Around` 와 `proceed` 를 부르지 않는 것 · 두 번 부르는 것(`E3Around`) · 자기 호출 셋(`E4Self`) · 고치는 길(`E5Fix`) · 초기화 콜백 · 메서드 참조 · 필드(`E6Outside`) · 프록시의 종류(`E7Kind`) · 질문의 소스 여덟(`Q1` 의 둘 · `Q2` ~ `Q8`) · 글에 "돌려 확인"이라 적은 것(`VMore` — `public` 이 아닌 메서드 · `@Proxyable` 을 클래스에 단 경우, `VThis` — `this` 와 `target` 지시자).
- 출력은 표준 출력만 실었다. 정리 글은 한 실행의 일부만 실은 곳이 다섯이고(명령 줄과 「실행 환경」에 적었다), 싣지 않은 부분의 결과는 글로 적었다. `E2Wrong` 은 표준 오류도 보았다(비어 있었다).
- 돌리지 않은 것: AspectJ 로 바이트코드에 끼우기 · `@Transactional` 의 자기 호출 · XML. 문서나 소스의 문장만 옮기고 글에 "돌리지 않음"을 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/software-design/33-aop-and-proxies/2-summary.md` 의 「적용 — 풀어나가는 법」 2 "코드 — 자기 호출을 빈 분리로 푼다" 끝 — "세 길(빈 나누기 · 자기 주입 · `AopContext.currentProxy()`)을 돌린 결과와 애스펙트를 적는 법은 `languages/spring/03-proxy-based-aop-and-self-invocation`".
- `cs/database/24-transaction-boundaries-in-app-code/2-summary.md` 의 자기 호출 장애 절 끝 — "같은 구멍이 `@Async` · `@Cacheable` 에도 있다 — `languages/spring/03-…`".
- `languages/spring/01-bean-lifecycle-and-scopes/2-summary.md` 의 (2)절 끝("프록시가 어떻게 만들어지는가는 03번 주제다")의 "03번 주제" 글자에 이 주제로 가는 링크. `languages/spring/02-…/2-summary.md` 의 들머리 "03번 주제로 넘어간다"도 같다.
- `opensource/spring-framework/architecture/aop-proxy/README.md` 의 관련 자료 — "쓰는 쪽에서 본 프록시와 자기 호출은 `languages/spring/03-…`".
- `issue/java/spring/framework-default-contracts/2-summary.md` 의 관련 자료 — 같은 주제(자기 호출을 고치는 길).

### 확인하지 못한 것

- **문서와 이 판이 어긋난 곳**: 참조 문서 「Supported Pointcut Designators」는 받지 않는 지시자(`call` 등)를 쓰면 `IllegalArgumentException` 이 던져진다고 적는다. 7.1.1 에서는 기동이 성공했고 어드바이스만 돌지 않았다(괄호가 빠진 식도 같았다). `AspectJExpressionPointcut.matches` 가 그 예외들을 잡아 DEBUG 로 적고 `false` 를 돌려준다. 글에는 둘을 나란히 적고 구현 층에 넣었다. 다른 판에서 어떤지는 보지 않았다.
- 인터페이스의 메서드에만 단 애너테이션이 `@annotation` 에 맞지 않는 것과 하위 클래스 프록시의 필드가 `0` 으로 읽히는 것은 문서의 문장을 찾지 못해 관찰 층에 넣었다.
- `@Proxyable` 의 Javadoc 쪽은 머리에 "Spring Framework 7.1.0 API" 라고 적혀 있었다(다른 쪽은 7.1.1). 내용의 차이는 보지 못했다.
- 정리 글이 459줄로, 정한 길이(300 ~ 450줄)를 조금 넘는다. 출력 다섯을 부분만 싣는 데까지 줄였다.
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었다.

### 출처 대조

사실 문장 약 120개를 새로 받은 원문(참조 문서 열네 쪽 · Javadoc 여섯 · 태그 `v7.1.1` 과 Spring Boot `v4.2.1` 의 소스와 문서 원본)과 견주고, 실험 스물하나를 새로 받은 jar 로 모두 다시 돌렸다. 영문 인용과 출력은 글자까지 같았다. 정리 글의 사실 아홉 곳을 고치고 질문 하나(6번)와 정답 셋(3 · 6 · 8번) · 갈래 목록의 한 구절을 맞췄다.

- 틀린 것: 자기 주입을 "필드로 받는다"고만 적은 것 — Boot 는 기본으로 순환 참조를 허용하지 않아 필드로 바로 받으면 기동이 실패한다(Boot 4.2.1 로 띄워 확인). 생성자로는 받을 수 없다는 것도 `ObjectProvider` · `@Lazy` 로 미루면 된다. 캐시 · 트랜잭션의 경고 문장이 `@Async` 에도 똑같이 있다는 것 — 그쪽은 문장이 다르다. `@After` 가 "맨 나중"이라는 것 — `@Around` 의 뒤쪽이 더 나중이다.
- 문서와 이 판이 어긋난 곳이 하나 더 있었다. 문서는 인터페이스가 하나라도 있으면 JDK 프록시라고 적지만, `InitializingBean` · `AutoCloseable` · `Serializable` 만 구현한 빈은 하위 클래스 프록시가 됐다(`ProxyProcessorSupport`).
- 더 말한 것을 줄였다 — 진짜 객체가 컨테이너 밖에서 잡히지 않는다는 것(`Advised` 로 꺼내진다) · `@Before` 가 실행을 바꾸지 못한다는 것(인자로 받은 목록의 내용은 바꿀 수 있다) · `@AfterThrowing` 뒤에 늘 원래의 예외가 나간다는 것(다른 예외로 바뀔 수 있다).
- 더 돌린 것: Boot 4.2.1 에서의 기본 프록시 종류와 `spring.aop.proxy-target-class=false` · 틀린 포인트컷 여섯(모두 조용히 지나갔다).

남은 약한 곳: AspectJ 로 바이트코드에 끼우는 길과 AspectJ 가 없을 때의 Boot 설정은 돌리지 않아 문서와 소스의 문장에만 기댄다. 문서와 다른 두 동작은 7.1.1 에서만 보았다.
