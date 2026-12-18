# history/spring/boot-1.x — 정답

## 정답

### 1. 코드보다 먼저 치르던 시작 비용

- Boot 이전의 전형적인 Spring MVC 프로젝트는 `web.xml`에 `DispatcherServlet` · 리스너 · 필터를 등록해야 했다.
- `applicationContext.xml` / `dispatcher-servlet.xml`에 데이터소스 · 트랜잭션 매니저 · 뷰 리졸버 · JPA 팩토리 같은 빈 정의를 수십~수백 줄 써야 했다.
- Spring · Hibernate · Jackson · 로깅의 호환되는 버전 조합을 손으로 맞추고, WAR로 패키징해 외부 Tomcat에 배포해야 했다.
- 애너테이션 기반 설정이 도입되며 XML은 줄었지만, "무엇을 어떻게 설정해야 하는가"라는 본질적 부담은 그대로였다 — 적는 형식이 바뀌었을 뿐 설정해야 할 것 자체는 남았다. 같은 시기 Ruby on Rails · Node.js 등은 "최소 설정으로 바로 실행"을 무기로 빠르게 성장하고 있었다.
- Spring 진영의 답은 두 철학이다 — 관례 우선(합리적인 기본값을 제공하고, 필요할 때만 덮어쓴다)과 독립 실행형(서버를 애플리케이션 안에 내장해 `java -jar`로 실행한다).
- 근거: 「시대적 배경 (왜 Boot가 등장했나 — Spring의 설정 복잡성 문제)」

### 2. 클래스패스를 보고, 조건이 맞을 때만

- H2와 Spring JDBC가 클래스패스에 있으면 Boot는 인메모리 `DataSource`를 자동 구성한다 — 사용자가 빈을 정의하지 않아도 된다.
- 순서는 `@SpringBootApplication` → `@EnableAutoConfiguration` → `spring.factories`에서 자동 설정 후보 목록을 읽고 → 후보마다 `@Conditional` 조건을 평가하는 것이다.
- 평가하는 조건은 클래스패스에 필요한 클래스가 있는지와 같은 빈이 이미 등록돼 있지 않은지이고, 충족될 때만 빈을 등록한다.
- JDBC 라이브러리를 빼면 조건이 충족되지 않으므로 그 자동 설정은 건너뛴다 — 자동 설정은 무조건 실행되는 것이 아니다.
- 근거: 「자동 설정 (Auto-configuration)」

### 3. 묶음을 가리키는 좌표 하나

- 스타터는 서로 호환되는 의존성 묶음을 하나의 좌표로 제공한다 — 원문은 이것을 버전 충돌 지옥에서 해방시킨 핵심 장치라고 부른다.
- `spring-boot-starter-web` 하나를 적으면 Spring MVC · Jackson · 내장 Tomcat · 검증(validation)이 호환 버전으로 한꺼번에 들어온다.
- 그것들은 내가 직접 적지 않았는데 스타터가 필요로 해서 딸려 오는 전이 의존성이다.
- 그래서 스타터는 기능 코드가 들어 있는 라이브러리가 아니라 의존성 묶음이다 — 오른쪽에 딸려 오는 라이브러리들이 스타터 파일 안에 담긴 기능 코드라는 뜻이 아니다.
- 근거: 「스타터 POM (Starter Dependencies)」

### 4. WAR와 외부 Tomcat에서, fat jar와 `java -jar`로

- Boot 1.x는 서블릿 컨테이너를 애플리케이션에 내장하므로 별도 WAS 설치 · 배포가 필요 없다.
- 결과물의 형태는 WAR에서 모든 의존성을 담은 실행 가능한 fat jar로 바뀐다.
- 돌리는 방법은 외부 Tomcat에 배포하는 것에서 `java -jar` 한 줄로 바뀐다 — 톰캣이 내장된 채 8080 포트로 기동한다.
- 기본 컨테이너는 Tomcat이고, 스타터 의존성을 교체해 Jetty나 Undertow로 바꿀 수 있다.
- 근거: 「내장 서블릿 컨테이너 (Embedded Tomcat/Jetty/Undertow)」 · 「시대적 배경 (왜 Boot가 등장했나 — Spring의 설정 복잡성 문제)」

### 5. 운영에 필요한 주소를 자동으로 연다

- `spring-boot-starter-actuator`를 넣으면 Actuator가 프로덕션 운영에 필요한 모니터링/관리 엔드포인트를 자동 제공한다.
- `/beans`로 등록된 빈을, `/mappings`로 매핑을, `/env`로 환경 값을 볼 수 있고, 그 밖에 `/health` · `/metrics` · `/info` 등이 있다.
- 원문이 덧붙인 단서: 1.x의 Actuator는 자체 메트릭 모델을 사용했고, 이는 2.0에서 Micrometer로 전면 교체된다.
- 근거: 「Actuator (운영 엔드포인트)」

### 6. 위에 적힌 쪽이 이긴다

- Boot 1.x는 `application.properties` / `application.yml`로 환경별 설정을 코드 밖으로 분리하고, 같은 항목이 여러 곳에 있을 때의 우선순위를 정해 두었다 — 명령행 인자 > 환경변수 > 프로파일별 파일 > 기본 파일.
- 그래서 명령행 인자로 띄운 그때는 명령행 인자의 값으로 뜬다. 명령행 인자가 없으면 환경변수의 값이 기본 파일의 8081을 이긴다.
- `@ConfigurationProperties`로 설정 값들을 한 객체의 필드에 묶어 받을 수 있다 — 원문은 이것을 타입 안전한 바인딩이라 부른다.
- 근거: 「외부 설정 (Externalized Configuration)」

### 7. 세 장치가 걷어낸 세 짐

- 데이터소스 · 트랜잭션 매니저 같은 빈 정의는 자동 설정이 덜어 냈다 — 클래스패스와 기존 빈을 감지해 필요한 빈을 조건부로 자동 등록한다.
- 라이브러리의 호환되는 버전 조합 맞추기는 스타터가 덜어 냈다 — 호환되는 의존성 묶음을 하나의 좌표로 제공한다.
- WAR로 묶어 외부 Tomcat에 배포하던 것은 내장 서블릿 컨테이너가 덜어 냈다 — 모든 의존성을 담은 fat jar를 `java -jar`로 실행한다.
- 원문은 그 결과 `web.xml`과 거대한 XML 설정, 외부 WAS 배포라는 무거운 관행이 걷히고 마이크로서비스 시대에 맞는 독립 실행형 jar 패러다임이 정착했다고 적는다.
- 근거: 「시대적 배경 (왜 Boot가 등장했나 — Spring의 설정 복잡성 문제)」 · 「자동 설정 (Auto-configuration)」 · 「스타터 POM (Starter Dependencies)」 · 「내장 서블릿 컨테이너 (Embedded Tomcat/Jetty/Undertow)」 · 「영향과 의의」

### 8. 값을 덮어쓰는 길과 빈을 갈아 끼우는 길

- 포트 번호만 바꾸려면 코드 밖의 설정에 값을 적는다 — 예컨대 `application.yml`의 `server.port`이고, 환경마다 다르면 우선순위가 더 높은 환경변수나 명령행 인자로 준다.
- `DataSource`를 통째로 바꾸려면 내가 그 빈을 직접 정의한다 — 자동 설정은 사용자가 직접 정의한 빈이 있으면 물러난다(`@ConditionalOnMissingBean`).
- 자동 설정 절의 "기본값을 주되 강제하지 않는다"는 빈을 갈아 끼우는 길을 두고 한 말이다 — 바로 앞 문장이 "자동 설정은 사용자가 직접 정의한 빈이 있으면 물러난다(`@ConditionalOnMissingBean`)"이고, 그것을 "즉"으로 받는다. 외부 설정으로 값을 덮는 길에 원문이 이 문장을 잇지는 않는다.
- 근거: 「자동 설정 (Auto-configuration)」 · 「외부 설정 (Externalized Configuration)」 · 「시대적 배경 (왜 Boot가 등장했나 — Spring의 설정 복잡성 문제)」
