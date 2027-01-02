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

## 04-mvc-request-lifecycle — MVC 요청의 수명 (2026-12-31)

### 범위

- 요청 하나가 지나는 단의 차례(필터 → 핸들러 찾기 → `preHandle` → 인자 풀기 → 컨트롤러 메서드 → 반환값 쓰기 → `postHandle` → `afterCompletion`), 핸들러를 찾다 떨어진 조건마다의 상태 코드와 겹치는 매핑, 인자를 푸는 규칙(`@RequestParam` 의 필수 · 애너테이션 없는 인자 · `@RequestBody`), 메시지 변환기가 골라지는 법과 글자 변환기의 함정, 예외 해석기의 줄(컨트롤러 안 › 어드바이스 › `@ResponseStatus` › Spring MVC 의 예외 › 컨테이너), 컨트롤러 메서드 밖에서 난 예외가 가는 길(필터 · 인터셉터 · 핸들러 찾기 · 반환값 쓰기)과 오류 본문을 만드는 쪽(컨테이너 · Spring Boot 의 `/error`), 인터셉터의 세 자리와 이미 나간 응답, 싱글턴 컨트롤러와 요청 스레드.
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "이 요청이 어느 단까지 갔고, 떨어진 단에서 내 코드는 불리는가"다. 목록의 둘째 축(요청 하나가 지나는 길)의 첫 글이고, 이 길 위의 트랜잭션은 05번의 몫으로 남겼다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`languages/spring/README.md`)에 04번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 `DispatcherServlet` · `HandlerInterceptor` · `HandlerMapping` · `ControllerAdvice` · `ExceptionHandler` · `HttpMessageConverter` · `afterCompletion` 을 찾았다. 판정은 (나) — 인터셉터의 차례와 소스의 길이 이미 있어 그 부분을 가리키고, 쓰는 쪽에 보이는 것(단마다의 상태 코드 · 예외가 가는 길)으로 좁혔다.
- `cs/software-design/34-middleware-filter-interceptor-chains` 가 필터 둘과 인터셉터 둘의 차례(`preHandle` 은 등록한 차례 · 나머지는 거꾸로), `preHandle` 이 `false` 일 때 통과한 것만 `afterCompletion` 이 불리는 것, 인터셉터를 보안 단으로 쓰지 말라는 경고를 실험과 함께 다룬다. 여기서는 인터셉터를 하나만 두고 그 글을 가리켰다.
- `cs/software-design/15-error-handling-design` 이 예외를 경계에서 응답으로 바꾸는 설계와 `@ExceptionHandler` 의 고르는 규칙을 문장으로 적는다. 여기서는 설계를 다시 쓰지 않고, 컨트롤러 안의 것과 어드바이스의 차례 · 감싸인 예외 · 풀리지 않은 예외를 돌린 결과를 두었다.
- `opensource/spring-framework/architecture/webmvc-request-processing` 이 `doDispatch` 부터 반환값 쓰기까지를 소스로 따라간다. 소스의 길은 가리키기만 하고 근거로 쓴 자리만 이름을 적었다.
- `playground/java/java-project-structures/02` · `12` 가 컨트롤러 · 서비스의 계층과 글로벌 예외 처리를 Spring 없이 손으로 만든다(Spring 은 한 절의 소개). 겹치지 않아 관련 자료로만 가리켰다. 상태 코드의 뜻은 `cs/network/33-http-semantics` 를 가리켰다.
- 여기에만 있는 것: 단마다 떨어질 때의 상태 코드와 내 메서드가 불리는가, 겹치는 매핑이 기동 때와 요청 때 터지는 차이, 애너테이션 없는 기본형 인자의 500, 글자 변환기의 ISO-8859-1 과 따옴표 없는 JSON, Jackson 이 없을 때의 406, 필터의 예외가 어드바이스에 닿지 않는 것, `afterCompletion` 의 예외 인자가 `null` 인 경우, `postHandle` 의 헤더가 본문 크기에 따라 갈리는 것, Framework 와 Boot 의 오류 본문.
- 뷰(템플릿)로 그리는 길 · 멀티파트 · 비동기 요청 · 함수형 엔드포인트 · API 판 매핑(7.0) · 검증(`@Valid`) · XML 설정은 쓰지 않았다(검증은 「더 들어가면」에 한 줄).

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — DispatcherServlet · Special Bean Types · Processing · Interception · Exceptions(해석기의 줄 · Container Error Page) · Context Hierarchy · Mapping Requests(Pattern Comparison · consumes / produces · HTTP HEAD, OPTIONS) · Method Arguments · Return Values · @RequestParam · @RequestBody · @ResponseBody · ResponseEntity · Type Conversion · Exceptions(@ExceptionHandler) · Controller Advice · Declaration · Error Responses · Enable MVC Configuration · Message Converters · Interceptors · Path Matching · Filters(끝의 `/` 맞추기가 없어진 문장) · Validation. <https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/sequence.html> 과 같은 자리의 쪽들.
- 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `DispatcherServlet`(`doDispatch` · `noHandlerFound` · `processHandlerException`) · `HandlerExecutionChain` · `HandlerInterceptor`(Javadoc) · `WebMvcConfigurationSupport`(해석기를 더하는 차례) · `DefaultHandlerExceptionResolver`(예외와 상태 코드의 표) · `ExceptionHandlerExceptionResolver`(예외 처리 메서드가 실패했을 때) · `AbstractHandlerMethodMapping`(겹치는 매핑의 두 오류) · `StringHttpMessageConverter`(기본 문자 집합) · `ServletServerHttpResponse`(`flush` 를 무시하는 기본값) · `AbstractJacksonHttpMessageConverter` · `RequestParamMethodArgumentResolver` · `ControllerAdvice`.
- Spring Boot(`spring-projects/spring-boot` 태그 `v4.2.1`) — 참조 문서 원본 `web/servlet.adoc`(자동 설정과 `@EnableWebMvc` · 글자의 UTF-8 · Error Handling) · 소스 `DispatcherServletAutoConfiguration` · `ErrorMvcAutoConfiguration` · `BasicErrorController` · `WebMvcAutoConfiguration`.
- Maven Central 의 메타데이터 — `spring-webmvc` 7.1.1 · `tomcat-embed-core` 11.0.30 · `jackson-databind` 3.3.1 · `spring-boot` 4.2.1 이 최신 판임을 확인.

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Framework 7.1.1 · Tomcat 11.0.30(`tomcat-embed-core` · `tomcat-annotations-api`) · Jackson 3.3.1(`jackson-databind` · `jackson-core`) 와 `jackson-annotations` 2.23 · jspecify 1.0.0 · commons-logging 1.3.5 · micrometer-observation 1.18.1 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. `javac -parameters` 로 엮고 `java -cp` 로 돌렸다(빌드 도구 없음 · Spring Boot 없음). 내장 Tomcat 에 `DispatcherServlet` 하나를 `/` 로 올리고 같은 프로세스에서 JDK 의 `HttpClient` 로 루프백의 빈 포트에 요청을 보냈다. jspecify 의 jar 가 없으면 `requestMappingHandlerMapping` 빈을 만들다 `NoClassDefFoundError` 로 기동이 실패했다.
- Spring Boot 의 실행은 Boot 4.2.1 의 `spring-boot-starter-webmvc` 가 끌어오는 jar 로 따로 돌렸다(Maven 으로 받았다 — Jackson 3.1.9 · Tomcat 11.0.30).
- 돌린 것: 요청이 지나는 단(`E1Trace`) · 핸들러 찾기의 열다섯 요청(`E2Mapping`) · 겹치는 매핑 둘(`E2Ambiguous`) · 인자 풀기(`E3Arguments` — `-parameters` 없이 엮은 것도) · 변환기(`E4Converters` — Jackson 의 jar 를 뺀 것도) · 예외가 가는 길(`E5Exceptions`) · 인터셉터와 나간 응답(`E6PostHandle`) · 싱글턴 컨트롤러와 요청 스레드(`E7Singleton`) · Boot 의 기본값과 `spring.mvc.problemdetails.enabled`(`E8Boot`) · 질문의 소스 여덟(`Q1` ~ `Q8` — `Q4` 는 Jackson 을 뺀 것도).
- 출력은 표준 출력만 실었다. Tomcat 의 HTML 오류 쪽은 `<h1>` 의 글자만 남겨 찍게 했다. 정리 글은 한 실행의 일부만 실은 곳이 다섯이고(명령 줄과 「실행 환경」에 적었다), 싣지 않은 부분의 결과는 글로 적었다. Boot 출력의 `timestamp` 값은 `…` 로 가려 찍게 했다. `E7Singleton` 은 스레드 이름의 끝(`exec-N`)만 찍게 했다.
- 돌리지 않은 것: 검증(`@Valid` — 검증 구현체의 jar 가 더 든다) · 비동기 요청 · 뷰로 그리는 길. 글에 "돌리지 않음"을 적거나 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/software-design/34-middleware-filter-interceptor-chains/2-summary.md` 의 「3. 자바 웹의 두 층 — 필터와 인터셉터」 끝 — "인터셉터의 안쪽에서 일어나는 일(인자 풀기 · 반환값 쓰기 · 예외 해석)과 단마다의 상태 코드는 `languages/spring/04-mvc-request-lifecycle`".
- `cs/software-design/15-error-handling-design/2-summary.md` 의 관련 주제 — "Spring MVC 에서 예외가 응답이 되는 차례와 `@ExceptionHandler` 가 받지 못하는 예외(필터)는 `languages/spring/04-…`".
- `opensource/spring-framework/architecture/webmvc-request-processing/README.md` 의 관련 자료 — "쓰는 쪽에서 본 요청의 길은 `languages/spring/04-…`".
- `playground/java/java-project-structures/12-error-handling-global/2-summary.md` 의 「(6) Spring 에서는」 끝 — "`@ControllerAdvice` 가 실제로 받는 예외와 받지 못하는 예외는 `languages/spring/04-…`".
- `languages/spring/01-bean-lifecycle-and-scopes/2-summary.md` 의 (7)절(범위) 끝 — "싱글턴인 컨트롤러의 필드에 요청의 값을 두면 생기는 일은 04번".

### 확인하지 못한 것

- **문서와 이 판이 어긋난 곳**: 참조 문서 「Interception」은 `@ResponseBody` 메서드에서 응답이 `postHandle` 전에 "written and committed" 된다고 적는다. 7.1.1 과 Tomcat 11.0.30 에서는 작은 본문(28자)일 때 `postHandle` 에서 `isCommitted()` 가 `false` 였고 거기서 단 헤더가 클라이언트에 닿았다. `ServletServerHttpResponse.getBody` 가 `flush` 를 무시하는 스트림을 돌려준다(7.0.6 부터 · `spring.http.response.flush.enabled`). 글에는 둘을 나란히 적고 구현 층에 넣었다. 다른 컨테이너와 다른 버퍼 크기에서는 보지 않았다.
- 핸들러 찾기에서 조건마다 갈리는 상태 코드(405 · 415 · 406 · 400)와 필터의 예외가 `@ExceptionHandler` 에 닿지 않는 것은 그대로의 문장을 참조 문서에서 찾지 못해 관찰 층에 넣었다(예외와 상태 코드의 짝은 `DefaultHandlerExceptionResolver` 의 Javadoc 표에 있다).
- 모르는 JSON 필드가 버려지고 빠진 `int` 가 `0` 이 되는 것은 Jackson 3.3.1 에서 본 것이다. Jackson 의 문서는 열지 않았다.
- Boot 문서는 `/error` 의 JSON 에 "the exception message" 가 든다고 적는데, 4.2.1 의 기본값으로 받은 본문에는 `timestamp` · `status` · `error` · `path` 뿐이었다. 글에는 받은 본문만 실었다.
- `GET /books?page=`(빈 값)이 `MissingServletRequestParameterException` 이 아니라 `MethodArgumentTypeMismatchException` 으로 400 이 된 까닭은 따지지 않았다(글에 싣지 않았다).
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었다.

### 출처 대조

사실 문장 약 120개를 새로 받은 원문(참조 문서 열아홉 쪽 · 태그 `v7.1.1` 의 소스와 Javadoc · Spring Boot `v4.2.1` 의 문서 원본 · Maven Central 의 메타데이터)과 견주고, 정리 글과 정답의 실험을 새로 받은 jar 로 모두 다시 돌렸다(Jackson 을 뺀 것 · `-parameters` 없이 엮은 것 · Boot 포함). 영문 인용과 실은 출력은 글자까지 같았다. 정리 글 열한 곳을 고치고 그에 맞춰 질문 둘(6 · 9번)과 정답 둘(6 · 9번), 단계 학습(9번의 힌트와 요소 · 1번의 바꾼 질문)을 고쳤다.

- "인터셉터는 404 에 걸리지 않는다"는 Boot 의 기본값에서 반례가 나왔다 — 정적 파일을 찾는 핸들러가 없는 경로를 맡아 인터셉터가 돈다(`spring.web.resources.add-mappings=false` 면 돌지 않는다. 둘 다 돌려 확인).
- 글자 변환기의 기본 문자 집합(ISO-8859-1)과 예외 해석기의 차례는 구현이 아니라 문서의 보장이었다(`StringHttpMessageConverter` · `WebMvcConfigurationSupport` 의 Javadoc). 9번의 ④ 를 다시 쓰고 답을 바꿨다.
- 매핑의 조건을 여섯이라고 단정한 것을 줄였다(7.0 부터 `version` 이 있다). `headers` 가 맞지 않으면 404 라는 것을 더했다(소스 · 돌려 확인).
- `DispatcherServlet` 안의 예외가 모두 해석기로 간다는 말에 `afterCompletion` 의 예외를 뺐다(소스). `ResponseBodyAdvice` 가 "본문을 쓸 때만" 불린다는 말을 고쳤다(`null` 을 돌려줘도, 예외 처리 메서드의 반환값에도 불렸다).
- 6번은 어떻게 띄웠는지가 질문 안에 없어 (마)의 본문을 누가 만드는지 정해지지 않았다. Boot 없이 띄운다고 적었다.
- 더 돌린 것: Boot 의 `/error` 둘째 요청에서 인터셉터는 다시 돌고 평범한 `Filter` 빈은 돌지 않는 것 · 필터가 던진 예외가 Boot 에서 `/error` 의 JSON 이 되는 것.

남은 약한 곳: `afterCompletion` 이 던진 예외는 소스만 읽고 돌리지 않았다. `postHandle` 의 헤더가 본문 크기에 따라 갈리는 것은 Tomcat 11.0.30 의 기본 버퍼에서만 보았다. 검증(`@Valid`)은 문서의 문장에만 기댄다.

## 05-transaction-management-in-practice — 트랜잭션 관리의 실제 (2026-12-31)

### 범위

- `@Transactional` 이 실제로 트랜잭션을 열려면 갖춰져야 하는 것(`@EnableTransactionManagement` · 트랜잭션 매니저 빈 · 매니저가 없거나 둘일 때), 애너테이션을 다는 자리(클래스와 메서드 · 부모가 선언한 메서드 · 인터페이스 · `protected` · `private` · `final`), 롤백 규칙(기본 규칙 · `rollbackFor` · `noRollbackFor` · 규칙이 여럿일 때 · 이름 규칙 · 잡은 예외 · `setRollbackOnly` · 예외로 끝난 `Future` · 6.2 의 `rollbackOn`), 전파마다 남는 행(안쪽이 실패하고 바깥이 잡을 때 · 바깥이 나중에 실패할 때의 `REQUIRED` · `REQUIRES_NEW` · `NESTED`, `MANDATORY` · `NEVER` · `SUPPORTS` · `NOT_SUPPORTED`, 참여하는 쪽의 속성이 무시되는 것), `readOnly` · `timeout` · `isolation` 이 실제로 하는 일, `TransactionTemplate`, `@TransactionalEventListener` 의 단계와 커밋 뒤 리스너의 쓰기 · 예외, 요청의 길 위에서 트랜잭션이 닫히는 자리.
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "이 호출에서 트랜잭션이 몇 개이고 누가 열었으며 어떤 모양으로 끝나는가"다. 03번이 남긴 "`@Transactional` 도 같은 프록시 위에 선다"와 04번이 남긴 "이 길 위에서 트랜잭션이 열리고 닫히는 자리"를 맡았다. 테스트 안의 트랜잭션은 06번의 몫으로 남겼다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(462줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`languages/spring/README.md`)에 05번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 `@Transactional` · `REQUIRES_NEW` · `rollbackFor` · `TransactionTemplate` · `TransactionSynchronization` · `UnexpectedRollbackException` · `readOnly` 를 찾았다. 판정은 (나) — 원리 쪽이 깊게 다뤄져 있어 범위를 쓰는 법으로 좁혔다.
- `cs/database/24-transaction-boundaries-in-app-code` 가 트랜잭션 경계의 원리를 PostgreSQL 로 돌려 다룬다 — 프록시가 경계를 여는 것, 자기 호출, 스레드에 묶인 자원, 전파 일곱의 표, `REQUIRED` 의 `UnexpectedRollbackException`, `REQUIRES_NEW` 의 자기 교착과 풀 교착, 기본 롤백 규칙 셋(checked · `rollbackFor` · unchecked), PostgreSQL 에서 막히는 `readOnly`, `afterCommit` 콜백, 트랜잭션 안의 외부 호출. 여기서는 이것들을 다시 돌리지 않고 절마다 가리켰다. 겹치는 곳은 짧게만 적었다 — 전파의 표는 싣지 않고 "두 가지 실패에서 남는 행"만, 롤백 규칙은 그 글에 없는 것(규칙이 여럿일 때 · 이름 규칙 · `noRollbackFor` · `setRollbackOnly` · `Future` · `rollbackOn`)을 중심으로, `readOnly` 는 H2 의 결과와 `enforceReadOnly` 만.
- 여기에만 있는 것: 켜는 설정이 없을 때와 매니저가 없거나 둘일 때의 동작, 클래스와 메서드의 애너테이션이 합쳐지지 않는 것 · 부모가 선언한 메서드, 롤백 규칙의 우선순위, `REQUIRES_NEW` 와 `NESTED` 가 갈리는 경우(바깥이 나중에 실패), `timeout` 이 검사되는 때, `TransactionTemplate`, `@TransactionalEventListener` 의 단계 · 제약 · 예외, MVC 요청의 길 위의 자리.
- 자기 호출은 `languages/spring/03` (5)절이 내 애스펙트 · `@Async` · `@Cacheable` 로 돌렸고 그 글의 기록이 `@Transactional` 쪽을 돌리지 않은 것으로 남겼다. 여기서 같은 클래스 안의 호출로 행이 남는 것을 돌려 한 줄로 적고 03번을 가리켰다. 프록시의 종류와 `final` 은 `cs/software-design/33` 과 03번 (8)절을 가리켰다.
- `opensource/spring-framework/architecture/transaction` 이 인터셉터에서 커밋 · 롤백까지를 소스로 따라간다. 소스의 길은 가리키기만 하고 근거로 쓴 자리만 이름을 적었다. `issue/cross-cutting/database/transaction-boundary-scope` 는 사례로 가리켰다. 커밋과 발행을 묶는 법은 `cs/distributed/16-outbox-and-dual-write` 를 가리켰다.
- JPA(`JpaTransactionManager` · 영속성 컨텍스트 · OSIV) · 반응형 트랜잭션(`TransactionalOperator`) · JTA · XML 설정 · AspectJ 방식 · `@Retryable` 과의 차례 · 테스트의 트랜잭션은 쓰지 않았다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — Understanding the Declarative Transaction Implementation · Using @Transactional(켜는 설정 · 가시성 · 클래스와 메서드 · 설정 표 · `rollbackOn` · 트랜잭션의 이름 · 매니저 여럿 · 같은 컨텍스트의 빈만 본다는 문장) · Rolling Back a Declarative Transaction(기본 규칙 · 타입 규칙과 이름 규칙 · 가장 센 규칙 · `Future` · `setRollbackOnly`) · Transaction Propagation · Programmatic Transaction Management · Choosing Between Programmatic and Declarative · Transaction-bound Events. <https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html> 과 같은 자리의 쪽들.
- Javadoc — `@Transactional`(`readOnly` · `timeout` · `isolation`) · `@EnableTransactionManagement` · `RollbackOn` · `Propagation` · `TransactionTemplate` · `TransactionSynchronization`(`afterCommit` · `afterCompletion`) · `@TransactionalEventListener` · `DataSourceTransactionManager`(`setEnforceReadOnly` · 세이브포인트) · `AbstractPlatformTransactionManager`(`setValidateExistingTransaction` · `setGlobalRollbackOnParticipationFailure`) · `TransactionDefinition`. <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/annotation/Transactional.html> 과 같은 자리.
- 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `TransactionAspectSupport.determineTransactionManager`(매니저를 호출 때 찾는다) · `RuleBasedTransactionAttribute.rollbackOn`(상속 단계가 가까운 규칙) · `AbstractFallbackTransactionAttributeSource.computeTransactionAttribute`(메서드 먼저, 다음에 선언한 클래스) · `ResourceHolderSupport` 와 `DataSourceUtils.applyTimeout` · `JdbcTemplate.applyStatementSettings`(기한을 검사하는 자리) · `DataSourceTransactionManager.doCleanupAfterCompletion`(`setAutoCommit(true)`) · `TransactionalApplicationListenerSynchronization`(리스너가 도는 콜백) · `RestrictedTransactionalEventListenerFactory` · `TransactionTemplate`.
- Spring Boot(`spring-projects/spring-boot` 태그 `v4.2.1`) — 소스 `TransactionAutoConfiguration` · `DataSourceTransactionManagerAutoConfiguration` · `TransactionProperties`.
- JDK 21 의 `java.sql.Connection` Javadoc(`setAutoCommit` 이 진행 중인 트랜잭션을 커밋한다는 문장) · H2 의 `JdbcConnection` Javadoc(`setReadOnly` 가 쓰기를 막지 않는다는 문장).
- Maven Central 의 메타데이터 — `spring-tx` · `spring-jdbc` · `spring-webmvc` 7.1.1, `h2` 2.6.260, `spring-boot` 4.2.1 이 최신 판임을 확인.

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Framework 7.1.1 · H2 2.6.260 · commons-logging 1.3.5 · micrometer-observation 1.18.1 · jspecify 1.0.0 · jakarta.annotation-api 3.0.0 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. `javac -parameters` 로 엮고 `java -cp` 로 돌렸다(빌드 도구 없음 · Spring Boot 없음 · 커넥션 풀 없음). 트랜잭션 매니저는 `DataSourceTransactionManager`, 데이터 접근은 `JdbcTemplate` 이다. 요청의 길은 Tomcat 11.0.30 에 `DispatcherServlet` 하나를 올리고 같은 프로세스에서 JDK 의 `HttpClient` 로 루프백의 빈 포트에 요청을 보냈다.
- 돌린 것: 켜는 설정과 매니저(`E1Enable`) · 애너테이션을 다는 자리(`E2Where`) · 롤백 규칙 열 가지와 `rollbackOn`(`E3Rollback`) · 전파(`E4Propagation`) · `readOnly` · `timeout` · `isolation` · `enforceReadOnly`(`E5Attributes`) · `TransactionTemplate`(`E6Template`) · 이벤트 리스너의 단계(`E7Events`) · 커밋 뒤 리스너의 쓰기와 예외(`E7AfterCommit`) · 요청의 길(`E8Request`) · 질문의 소스 여덟(`Q1` ~ `Q8`) · 글에 "돌려 확인"이라 적은 것(`VMore` — 매니저 둘을 고르는 두 길 · `publicMethodsOnly` · `validateExistingTransaction` · `@Transactional` 의 자기 호출과 템플릿 · 새 스레드) · 바꾼 질문 둘(`Q4Variant` · `Q6Variant`).
- 출력은 표준 출력만 실었다. 정리 글은 한 실행의 일부만 실은 곳이 여섯이고(명령 줄과 「실행 환경」에 적었다), 싣지 않은 부분의 결과는 글로 적었다. `E5Attributes` 는 예외의 문구를 60 ~ 70자에서 자르고 기한의 날짜를 `…` 로 가려 찍게 했다. `E8Request` 는 필터와 인터셉터의 줄을 첫 요청에서만 찍게 했고 Tomcat 의 HTML 오류 쪽은 글자로 바꿔 찍게 했다. `E2Where` · `E7AfterCommit` 은 표준 오류도 보았다(`final` 메서드의 경고 · 커밋 뒤 리스너의 예외 로그).
- 돌리지 않은 것: Spring Boot 의 자동 설정(소스만 읽었다) · JPA · PostgreSQL 같은 다른 DB · 커넥션 풀 · `globalRollbackOnParticipationFailure` 를 끈 경우 · AspectJ 방식. 글에 "돌리지 않음"을 적거나 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/database/24-transaction-boundaries-in-app-code/2-summary.md` 의 「4. 전파 속성」 끝 — "`REQUIRES_NEW` 와 `NESTED` 가 갈리는 경우(바깥이 나중에 실패)와 롤백 규칙이 여럿일 때 · `timeout` 이 검사되는 때는 `languages/spring/05-transaction-management-in-practice`". 같은 글 「7. 커밋 후 훅」 끝 — "`@TransactionalEventListener` 의 제약과 리스너의 예외가 가는 곳은 `languages/spring/05-…`".
- `languages/spring/03-proxy-based-aop-and-self-invocation/2-summary.md` 의 들머리 "뒤의 05번(트랜잭션 관리의 실제)"과 (5)절의 "05번이 다룬다"의 "05번" 글자에 이 주제로 가는 링크. `languages/spring/04-mvc-request-lifecycle/2-summary.md` 에서 05번을 가리키는 자리도 같다.
- `opensource/spring-framework/architecture/transaction/README.md` 의 관련 자료 — "쓰는 쪽에서 본 트랜잭션(설정 · 롤백 규칙 · 전파마다 남는 행)은 `languages/spring/05-…`".
- `issue/cross-cutting/database/transaction-boundary-scope/2-summary.md` 의 관련 자료 — "부수효과를 커밋 뒤로 옮기는 `@TransactionalEventListener` 를 쓰는 법은 `languages/spring/05-…`".
- `cs/software-design/33-aop-and-proxies/2-summary.md` 의 애스펙트 사이의 차례(재시도와 트랜잭션) 절 끝 — "`@Transactional` 을 쓰는 법은 `languages/spring/05-…`".

### 확인하지 못한 것

- **문서와 이 PC의 관찰이 어긋난 곳**: `@TransactionalEventListener` 와 `TransactionSynchronization` 의 Javadoc 은 커밋 뒤의 콜백에서 한 데이터 접근이 커밋되지 않는다고 적는다. 7.1.1 의 `DataSourceTransactionManager` 와 H2 2.6.260 에서는 `AFTER_COMMIT` 리스너가 `JdbcTemplate` 으로 쓴 행이 남았다. 매니저가 정리하며 부르는 `setAutoCommit(true)` 가 진행 중인 트랜잭션을 커밋한다(JDBC 의 문장)는 것으로 풀이했다. 글에는 둘을 나란히 적고 기대지 말라고 적었다. 다른 매니저(JPA) · 다른 드라이버 · 커넥션 풀에서 어떤지는 보지 않았다.
- `timeout` 이 다음 SQL 을 만들 때만 검사되고 기한 뒤에 SQL 이 없으면 커밋된다는 것은 소스(`DataSourceUtils.applyTimeout`)와 실행으로 본 것이다. `TransactionTimedOutException` 의 Javadoc 은 연산을 하려 할 때 기한을 본다고만 적고, 연산이 더 없을 때 커밋된다는 문장은 찾지 못해 그 부분을 구현 층에 넣었다.
- `private` 메서드에만 `@Transactional` 을 단 빈이 프록시가 되는 것은 까닭을 따지지 않고 관찰 층에 넣었다.
- Javadoc 쪽들은 머리에 "Spring Framework 7.1.0 API" 라고 적혀 있었다(참조 문서는 7.1.1). 내용의 차이는 보지 못했다.
- Spring Boot 의 자동 설정은 소스만 읽었다. Boot 에서 띄운 결과는 없다.
- 정리 글이 462줄로, 정한 길이(300 ~ 450줄)를 조금 넘는다. 출력 여섯을 부분만 싣는 데까지 줄였다.
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었다.

### 출처 대조

사실 문장 약 130개를 새로 받은 원문(참조 문서 일곱 쪽 · Javadoc 열두 쪽 · 태그 `v7.1.1` 의 소스 열여덟 · Spring Boot `v4.2.1` 의 소스 둘 · Maven Central 의 메타데이터)과 견주고, 정리 글과 정답의 실험을 새로 받은 jar 로 모두 다시 돌렸다(스무 프로그램). 영문 인용과 실은 출력은 글자까지 같았다. 정리 글 여덟 곳을 고치고 그에 맞춰 정답 둘(5 · 9번), 단계 학습(4번의 힌트 · 9번의 요소 · 3 · 9번의 바꾼 질문), 갈래 목록의 05번 줄을 고쳤다.

- 예외로 끝난 `Future` 를 돌려주면 늘 롤백된다는 말에 반례가 나왔다 — `IOException` 으로 끝난 것은 기본 규칙에서 커밋됐다. 그 예외에도 롤백 규칙을 댄다(소스 · 돌려 확인).
- `readOnly` · `timeout` · `isolation` 셋 다 새로 여는 전파에서만 뜻이 있다는 말을 `timeout` 과 `isolation` 으로 줄였다(`TransactionDefinition.isReadOnly` 의 Javadoc 은 `SUPPORTS` 에서도 쓰인다고 적는다). 바깥이 없는 `NESTED` 도 새로 여는 쪽이라 `timeout` 이 걸렸다(돌려 확인).
- `final` 메서드에 걸리지 않는 것은 하위 클래스 프록시의 일이다. JDK 프록시에서는 걸렸다(돌려 확인).
- 클래스에 단 것은 하위 클래스가 선언한 메서드에도 기본값이 된다(Javadoc · 돌려 확인).
- 층을 옮긴 것 둘: "가장 센 규칙"이 상속 단계가 가까운 것이라는 뜻과, 커밋 뒤 리스너의 `@Transactional` 제약은 Javadoc 에 문장이 있어 문서의 보장이다. `timeout` 은 문서가 적는 부분과 소스에만 있는 부분을 나눴다.
- `cs/database/24` 는 커밋 뒤 훅(`afterCommit`)의 예외가 호출한 쪽에 전파된다고 적고 이 글은 리스너의 예외가 가지 않는다고 적어 어긋나 보였다. 콜백이 달라서다(`afterCommit` 대 `afterCompletion`). 그 한 문장을 더했다(돌려 확인).

남은 약한 곳: Spring Boot 의 자동 설정은 소스만 읽고 띄우지 않았다. 커밋 뒤 리스너가 쓴 행이 남는 것은 `DataSourceTransactionManager` 와 H2 에서만 보았다(풀 · JPA 는 보지 않음). `globalRollbackOnParticipationFailure` 를 끈 경우는 Javadoc 의 문장에만 기댄다.

## 06-spring-boot-test-slices — Spring Boot 테스트 슬라이스 (2026-12-31)

### 범위

- 테스트가 띄우는 컨텍스트에 실리는 것: `@SpringBootTest` 가 메인 설정을 찾는 법과 웹 환경(`MOCK` · `RANDOM_PORT`), 슬라이스(`@WebMvcTest` · `@JdbcTest`)가 스캔하는 종류와 자동 설정을 줄이는 것, 빠진 빈을 채우는 길(`@MockitoBean` · `@Import` · 안쪽의 `@TestConfiguration` 과 `@Configuration` 의 차이), 데이터 슬라이스의 DB 바꿔치기와 메서드마다의 롤백(`@Commit` · `NOT_SUPPORTED` · `@BeforeEach`), 테스트가 여는 트랜잭션이 가리는 것(커밋 뒤의 리스너 · `REQUIRES_NEW` · 빠뜨린 `@Transactional` · 다른 스레드), 컨텍스트 캐시의 키 · `@DirtiesContext` · 상한, 메인 클래스의 `@ComponentScan` 이 슬라이스를 깨는 것, `MockMvc` 와 띄운 서버의 차이(오류 쪽 · 트랜잭션).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "이 테스트의 컨텍스트에 무엇이 실렸고, 트랜잭션은 누가 어느 스레드에서 열었으며, 이 컨텍스트는 앞의 것과 같은가"다. 05번이 남긴 "테스트 안의 트랜잭션"을 맡았다. 이 갈래에서 처음으로 Spring Boot 를 띄웠다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(423줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 목록(`languages/spring/README.md`)에 06번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 `WebMvcTest` · `DataJpaTest` · `SpringBootTest` · `MockBean` · `MockitoBean` · `TestContext` · "테스트 슬라이스"를 찾았다. 판정은 (나) — 구도와 문법 쪽이 다뤄져 있어 범위를 컨텍스트 쪽으로 좁혔다.
- `playground/java/java-spring/15-spring-test` 가 단위 · 슬라이스 · 통합의 구도, `MockMvc` · `jsonPath` · `given` 의 문법, `TestRestTemplate`, `@DataJpaTest` 와 `TestEntityManager` 를 다룬다(돌리지 않은 초안이고 "확인 필요"가 여럿 달려 있다). 여기서는 그 구도와 문법을 다시 쓰지 않고 가리켰다. 그 글이 "확인 필요"로 남긴 것 가운데 셋 — `@MockBean` 을 `@MockitoBean` 이 대신하는가, 목의 조합이 다르면 컨텍스트가 새로 뜨는가, `RANDOM_PORT` 에서 서버 쪽 트랜잭션이 롤백되지 않는가 — 은 이 글이 문서와 실행으로 확인했다(넣을 링크에 적었다).
- `cs/testing/08-integration-tests-real-dependencies` 가 진짜 DB 로 하는 통합 테스트, H2 가 가리는 차이, `@AutoConfigureTestDatabase` 의 `replace` 기본값(3.4 부터 `NON_TEST`)과 `@ServiceConnection` 을 다룬다. 여기서는 "슬라이스가 DB 를 바꾼다"와 `Replace.NONE` 한 줄만 적고 가리켰다. Testcontainers 는 쓰지 않았다.
- `opensource/spring-framework/architecture/test-context` 가 컨텍스트 캐시와 `TestExecutionListener` 를 소스로 따라간다. 소스의 길은 가리키기만 했다. `cs/testing/03`(테스트 대역) · `cs/testing/11`(테스트 데이터)은 해당 자리에서 가리켰다. `history/spring/boot-1.x`(슬라이스가 들어온 1.4) · `boot-4.x`(테스트 모듈이 갈린 것)도 가리켰다.
- 여기에만 있는 것: 슬라이스에 실리는 빈의 목록을 돌려 본 것, 보통의 `@Configuration` 이 슬라이스에서 빠지는 것, 안쪽 `@Configuration` 과 `@TestConfiguration` 의 차이, 테스트의 트랜잭션이 가리는 세 가지, 캐시의 키(목의 필드 이름 포함)와 컨텍스트가 뜨는 횟수, 메인 클래스의 `@ComponentScan`, `MockMvc` 가 보지 못하는 오류 쪽.
- JPA 슬라이스(`@DataJpaTest` · `TestEntityManager` · `flush`) · `@DataJdbcTest` · `@JsonTest` · `@RestClientTest` · WebFlux · Spring Security 의 테스트 지원 · Testcontainers · `@Sql` · `@DynamicPropertySource` · `@ContextHierarchy` · AOT 테스트는 쓰지 않았다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Boot 참조 문서(쪽의 `version` 이 4.2.1) — Testing Spring Boot Applications(웹 환경 · Detecting Test Configuration · Excluding Test Configuration · Testing With a Mock Environment · Testing With a Running Server · Mocking and Spying Beans · Auto-configured Tests · Spring MVC Tests · JDBC Tests · Data JPA Tests 의 `replace` · Additional Auto-configuration and Slicing · User Configuration and Slicing) <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html>, 부록 Test Slices(슬라이스마다 켜는 자동 설정의 목록) <https://docs.spring.io/spring-boot/appendix/test-auto-configuration/slices.html>. 같은 자리의 Test Scope Dependencies · Test Utilities · Testcontainers 쪽도 받았다(글에는 쓰지 않았다).
- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — Context Caching(키에 드는 것 · 상한 32 · 프로세스 · 통계 로그) · Context Pausing · Transaction Management(테스트가 관리하는 트랜잭션 · 지원하는 속성 · `@BeforeEach` · 미리 끊는 제한 시간 · `TestTransaction`) · @MockitoBean and @MockitoSpyBean(없으면 만든다 · 필드 이름 · 프록시가 아니다) · Bean Overriding in Tests · @DirtiesContext · @Commit · @Rollback · MockMvc Overview. <https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/ctx-management/caching.html> 과 같은 자리의 쪽들.
- Javadoc — `@MockitoBean`(`reset` 의 기본값) · `MockReset` · `TestTransaction` · `@DirtiesContext` · `ContextCache`(머리는 `@MockitoBean` 이 "Spring Framework 7.1.0 API", 나머지는 7.1.1). <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/test/context/bean/override/mockito/MockitoBean.html> 과 같은 자리.
- 소스(`spring-projects/spring-boot` 태그 `v4.2.1`) — `SpringBootApplication`(`@ComponentScan` 의 제외 필터 둘) · `SpringBootTest`(`webEnvironment` 의 기본값) · `SpringBootTestContextBootstrapper`(메인 설정을 찾는 자리와 오류 문구) · `TestConfiguration` · `WebMvcTest` · `WebMvcTypeExcludeFilter`(건지는 종류) · `JdbcTest`(`@Transactional` · `@AutoConfigureTestDatabase`) · `AutoConfigureTestDatabase`(`Replace` 의 기본값) · `TestSliceTestContextBootstrapper`. 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `RestTestClient`(`@since 7.0`).
- Maven Central 의 메타데이터 — `spring-boot` · `spring-boot-starter-test` · `spring-boot-webmvc-test` 4.2.1, `spring-test` 7.1.1 이 최신 판임을 확인. `h2` 의 최신은 2.6.260 · `junit-jupiter` 는 6.2.0-M1 · `mockito-core` 는 5.25.0 이었으나 실험은 Boot 4.2.1 이 정해 준 판(2.5.252 · 6.1.3 · 5.24.0)으로 했다.

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Boot 4.2.1 · Spring Framework 7.1.1 · Tomcat 11.0.30 · JUnit Jupiter 6.1.3 · Mockito 5.24.0 · AssertJ 3.27.7 · H2 2.5.252 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. jar 는 Gradle 8.14 로 Boot 의 BOM 에 맞춰 한 번 받았고(86개), 테스트는 빌드 도구로 돌리지 않았다 — `javac -parameters` 로 엮고 JUnit 의 `Launcher` 를 부르는 작은 `main`(`runner.Run`)으로 테스트 클래스를 적은 차례대로 한 JVM 에서 돌렸다. 대상은 `shop` 패키지의 작은 애플리케이션이고, 메인 클래스의 `@ComponentScan` 은 `depot` · `depotfixed` 패키지로 따로 돌렸다.
- 돌린 것: 컨텍스트에 실리는 것(`E1…` — 전체 · `RANDOM_PORT` · 웹 슬라이스 · JDBC 슬라이스 · 하위 패키지 · 패키지 밖) · 빠진 빈과 목(`E2…`) · 채우는 길 넷(`E3…`) · `@JdbcTest` 의 롤백과 DB(`E4…`) · 테스트의 트랜잭션(`E5TransactionalTest` · `E5PlainTest` · `E5RandomPortTest`) · 컨텍스트 캐시 열셋(`E6…`)과 `maxSize=1` · 캐시 통계 로그 · 메인 클래스의 `@ComponentScan`(`E7ScanTest` 둘) · `MockMvc` 와 띄운 서버(`E8…`) · 글에 "돌려 확인"이라 적은 것(`VMoreTest` · `VMoreMockTest` — `@BeforeAll` 과 `@BeforeEach` 의 트랜잭션 · 프록시인가 · `TestTransaction` · `assertTimeoutPreemptively`) · 질문의 소스 여덟(`q1` ~ `q8`) · 바꾼 질문 둘(`q2.CartAllControllersTest` · `q8.MockEnvironmentNoTxTest`).
- 출력은 프로그램이 찍은 줄만 실었다. `run.sh` 가 컨텍스트가 뜨기 전 logback 의 INFO 줄과, 컨텍스트가 뜨지 못했을 때 Boot 가 찍는 조건 평가 보고서를 걸러 낸다. 실패한 테스트는 `runner.Run` 이 예외의 타입과 문구(230자에서 자른다) · 뿌리 예외를 찍는다. 슬라이스의 DB 이름은 `<임의의 이름>` 으로, 오류 응답의 `timestamp` 는 `…` 로 가려 찍게 했다. 정리 글의 (1) · (2) · (4)절은 한 실행(`E1…` 여섯 클래스)의 줄을 절마다 나눠 실었다.
- 돌리지 않은 것: `@DataJdbcTest` · `@DataJpaTest` 와 JPA 의 `flush` · 메인 클래스에 단 `@Enable…` · 컨텍스트 멈춤(7.0) · 빌드 도구가 프로세스를 나눌 때의 캐시 · Spring Security · Testcontainers. 글에 "돌리지 않음"을 적거나 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `playground/java/java-spring/15-spring-test/2-summary.md` 의 「더 들어가면」 끝 — "`@MockitoBean` · 컨텍스트 캐시 · `RANDOM_PORT` 의 트랜잭션을 돌려 확인한 글은 `languages/spring/06-spring-boot-test-slices`". 같은 글 「어디서 틀리나」 1번 끝 — "슬라이스에 실리는 빈과 빠진 빈을 채우는 길은 `languages/spring/06-…`".
- `cs/testing/08-integration-tests-real-dependencies/2-summary.md` 의 「3. Spring Boot에서 (문서 기준)」 끝 — "슬라이스가 싣는 빈 · 테스트의 트랜잭션 · 컨텍스트 캐시의 키는 `languages/spring/06-…`".
- `languages/spring/05-transaction-management-in-practice/2-summary.md` 의 들머리 "뒤의 06번(테스트 슬라이스)"의 "06번" 글자에 이 주제로 가는 링크. `languages/spring/README.md` 의 05번 줄 끝 "테스트 안의 트랜잭션은 06번"도 같다.
- `opensource/spring-framework/architecture/test-context/README.md` 의 관련 자료 — "쓰는 쪽에서 본 컨텍스트 캐시(무엇이 키를 가르는가 · 컨텍스트가 뜨는 횟수)는 `languages/spring/06-…`".
- `cs/testing/09-flaky-tests/2-summary.md` 의 테스트 사이에 상태가 새는 절 끝 — "다시 쓰이는 Spring 컨텍스트와 롤백되지 않는 `REQUIRES_NEW` 행은 `languages/spring/06-…`".

### 확인하지 못한 것

- 롤백되는 `@Transactional` 테스트에서 `AFTER_COMMIT` 리스너가 돌지 않는다는 것과 빠뜨린 `@Transactional` 이 가려진다는 것은 돌려 본 것이다. 문서의 두 문장(서비스의 트랜잭션은 테스트의 것에 참여한다 · 기본으로 롤백된다)에서 따라 나오지만 그렇게 적은 문장은 찾지 못해 관찰 층에 넣었다.
- `@SpringBootTest` 만으로는 `MockMvc` 빈이 없다는 것도 관찰이다(문서는 함께 쓸 수 있다고만 적는다).
- `@MockBean` 이 Boot 4 에서 없어졌다는 것은 4.2.1 의 jar 세 개(`spring-boot-test` · `spring-boot-test-autoconfigure` · `spring-boot-resttestclient`)에 그 클래스가 없는 것으로만 보았다. 없앤 판을 적은 릴리스 노트는 열지 않았고 글에도 판을 적지 않았다.
- 정답 6번의 끝 문장("필드 이름을 맞추고 `@DirtiesContext` 를 빼면 셋")은 돌린 규칙에서 센 것이고 그 꼴로 돌리지는 않았다.
- 컨텍스트가 뜨는 시간은 싣지 않았다(이 PC에서 2 ~ 3초였고 실행마다 달랐다). 크기의 차례는 빈 정의의 수(197 · 116 · 57)로만 보였다.
- `@MockitoBean` 의 Javadoc 만 머리에 "Spring Framework 7.1.0 API" 라고 적혀 있었다(참조 문서와 나머지 Javadoc 은 7.1.1). 내용의 차이는 보지 못했다.
- 질문 글이 471줄로 이웃 주제(363줄)보다 길다. 질문마다 소스를 그 몸 안에 다 넣었기 때문이다.
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었다.

### 출처 대조

사실 문장 약 120개를 새로 받은 원문(Boot 참조 문서 두 쪽 · Framework 참조 문서 일곱 쪽 · Javadoc 두 쪽 · 태그 `v4.2.1` 의 소스 여섯과 `v7.1.1` 의 소스 둘 · Maven Central 의 메타데이터)과 견주고, 정리 글과 정답의 실험과 "돌려 확인"이라 적은 것을 새로 받은 jar 로 다시 돌렸다. 영문 인용과 실은 출력은 같았다(실행마다 달라지는 해시 값은 빼고 견주었다). 정리 글 열 가지를 고치고 그에 맞춰 정답 둘(2 · 7번) · 단계 학습의 바꾼 질문 하나(Q3) · 갈래 목록의 06번 줄을 고쳤다.

- 가장 큰 것: "`@Configuration` 클래스는 슬라이스의 스캔에서 빠진다"에 반례가 나왔다 — 클래스가 `WebMvcConfigurer` 를 직접 구현하면 `@Configuration` 이라도 `@WebMvcTest` 에 실리고 그 안의 `@Bean` 까지 따라온다(`WebMvcTypeExcludeFilter` 의 소스 · 돌려 확인). "보통의 `@Configuration`"으로 줄이고 반례를 적었다. `@Component` 로 적은 `WebMvcConfigurer` 가 실리는 것도 돌려 보았다.
- 정해 주지 않은 목이 `null` 을 돌려준다는 말을 타입의 빈 값으로 고쳤다(`List` 는 빈 목록 · `Optional` 은 `Optional.empty()` — 돌려 확인).
- 테스트의 롤백이 "`REQUIRED` 만" 되돌린다는 말을 "참여한 것만"으로 고쳤다. 같은 글의 `MANDATORY` 행도 되돌려졌다.
- 목의 필드 이름은 `@MockitoBean(name = …)` 으로 빈의 이름을 적으면 키에 들지 않는다(`BeanOverrideHandler.equals` · 돌려 확인).
- 근거가 없는 "느려지는 가장 흔한 까닭"을 지웠다. `REQUIRES_NEW` 의 행이 보이는 범위는 같은 DB 를 쓰는 테스트로, 메인 클래스에서 따라오는 것은 내가 더 붙인 설정으로 줄였고, 서버를 띄운 테스트의 클라이언트가 `RestTestClient` 하나가 아님을 적었다. Javadoc 의 머리가 모두 7.1.0 이라는 말은 `@MockitoBean` 하나로 고쳤다.

남은 약한 곳: 컨텍스트 멈춤 · `@Enable…` · JPA 의 `flush` 는 문서의 문장에만 기댄다. 데이터 슬라이스는 H2 와 `@JdbcTest` 로만 보았다. `playground/java/java-spring/15-spring-test` 는 아직 `@MockBean` 으로 적혀 있어 이 글과 어긋나 보인다(넣을 링크에 적은 자리).
