# history/spring/framework-1.x — 정답

## 정답

### 1. 무거운 규격 대신 평범한 객체

- 원문이 든 EJB 2.x의 고질적 문제는 셋이다 — Home/Remote 인터페이스 · 디플로이먼트 디스크립터(XML) 등 과도한 보일러플레이트, 컨테이너에 강하게 결합되어 단위 테스트가 사실상 불가능한 것, 무거운 애플리케이션 서버가 반드시 필요한 것.
- Rod Johnson은 2002년 저서 *Expert One-on-One J2EE Design and Development*에서 "EJB 없이 POJO로 엔터프라이즈 애플리케이션을 만들 수 있다"고 주장하며 직접 작성한 인프라 코드를 공개했고, 이 코드가 발전해 Spring Framework가 되었다.
- 핵심 메시지는 프레임워크가 객체의 생성과 의존성 연결을 책임지고(IoC), 개발자는 비즈니스 로직(POJO)에 집중한다는 것이다.
- 근거: 「시대적 배경」

### 2. 만들고 잇는 일은 컨테이너가, 연결은 XML에

- IoC 컨테이너가 빈의 생성 · 초기화 · 의존성 주입 · 소멸 생명주기를 관리한다 — 객체를 만들고 이어 붙이는 것은 컨테이너다.
- 연결은 XML 빈 정의(`applicationContext.xml`)에 적힌다. `JdbcAccountDao`에는 `<property name="dataSource" ref="dataSource"/>`로 setter 주입을, `AccountServiceImpl`에는 `<constructor-arg ref="accountDao"/>`로 생성자 주입을 한다.
- `AccountServiceImpl`은 어떤 Spring 인터페이스도 구현하지 않는 순수 POJO이므로, 컨테이너 없이도 `new`로 만들어 단위 테스트할 수 있다 — 원문은 이것을 EJB와의 결정적 차이라고 부른다.
- 근거: 「IoC / DI 컨테이너 (BeanFactory, ApplicationContext)」

### 3. 어드바이스를 적고, 프록시를 앞에 세운다

- 트랜잭션 · 로깅 · 보안 같은 횡단 관심사를 비즈니스 코드와 분리하는 것이 AOP다.
- 1.x에서는 어노테이션이 아니라 XML + 프록시 기반으로 구성했다 — `ProxyFactoryBean`으로 `accountServiceProxy`를 만들고, `target`에 실제 객체(`accountServiceTarget`)를, `interceptorNames`에 끼울 처리(`loggingAdvice`)를 적는다.
- 프록시는 실제 객체 앞에 서서 호출을 대신 받는 대역 객체이므로, 호출은 실제 객체에 닿기 전에 이 프록시를 거친다.
- 끼울 공통 처리(어드바이스)는 `MethodBeforeAdvice` · `AfterReturningAdvice` · `MethodInterceptor` 등의 어드바이스 인터페이스를 구현해 적었다.
- 근거: 「AOP (관점 지향 프로그래밍)」

### 4. 인터페이스 하나와 설정에 적는 선언

- `PlatformTransactionManager` 인터페이스 하나로 JDBC · JTA · Hibernate 등 백엔드와 무관하게 같은 방식으로 트랜잭션을 다룬다 — EJB의 CMT를 대체한 것이다.
- 1.x에서는 `TransactionProxyFactoryBean`으로 선언적 트랜잭션을 적용했다 — 여닫는 코드를 쓰지 않고, `transactionAttributes`에 `transfer*`는 `PROPAGATION_REQUIRED`, `get*`은 `PROPAGATION_REQUIRED,readOnly`처럼 메서드 이름 패턴으로 선언한다.
- 본문은 "백엔드와 무관하게"가 이 XML에서 가리키는 자리를 `transactionManager` 빈의 `class`(예시에서는 `DataSourceTransactionManager`)로 짚는다 — 백엔드가 바뀔 때 달라지는 자리가 이 클래스이고, 서비스 쪽 선언은 그대로다.
- 근거: 「선언적 트랜잭션 추상화」

### 5. 뼈대는 템플릿이 쥐고, 예외는 런타임 계층으로

- `JdbcTemplate`은 JDBC의 반복 코드(Connection/Statement/ResultSet 열고 닫기, 예외 처리)를 템플릿 메서드 패턴으로 제거했다 — 같은 뼈대는 프레임워크가 쥐고, 달라지는 부분만 넘겨받는다.
- 체크 예외인 `SQLException`을 런타임 예외 계층(`DataAccessException`)으로 변환해 일관성을 높였다.
- 그래서 `getBalance`가 `jdbcTemplate`에 넘기는 것은 SQL 문자열과 파라미터뿐이다.
- 근거: 「JDBC 추상화 (JdbcTemplate)」

### 6. 어노테이션을 쓰지 않던 자바, 그래서 XML

- 이 시대의 주류는 XML 구성이었다 — Java 1.4 기준에서는 어노테이션 · 제네릭을 쓰지 않았다.
- 그래서 대부분의 빈 · 의존성 · AOP · 트랜잭션이 XML에 명시적으로 선언되었고, DTD 기반 검증을 썼다.
- 예외는 1.2부터 JDK 1.5 환경에서 `@Transactional` 어노테이션을 쓸 수 있었던 것이다.
- 이 장황함이 훗날 2.x의 XML 네임스페이스 간소화와 3.x의 Java Config 등장 동기가 된다.
- 근거: 「설정 스타일의 변화」

### 7. 백엔드가 달라도 같은 모양

- 트랜잭션: `PlatformTransactionManager` 인터페이스 하나로 JDBC · JTA · Hibernate 등 백엔드와 무관하게 같은 방식으로 트랜잭션을 다룬다.
- JDBC: `JdbcTemplate`이 반복 코드를 템플릿 메서드 패턴으로 없애고, `SQLException`을 `DataAccessException` 계층으로 변환해 일관성을 높였다.
- ORM: Hibernate · JDO · iBATIS 등을 위한 통합 템플릿(`HibernateTemplate` 등)과 일관된 예외 변환을 제공했다.
- 근거: 「선언적 트랜잭션 추상화」 · 「JDBC 추상화 (JdbcTemplate)」 · 「ORM / 데이터 접근 통합」 · 「영향과 의의」

### 8. EJB 3.0이 받아들인 셋은 1.x에 이미 있었다

- 의존성 주입: 1.x는 컨테이너가 XML 빈 정의를 읽고 `<property>`(setter 주입)와 `<constructor-arg>`(생성자 주입)로 의존성을 넣었다.
- POJO: `AccountServiceImpl`은 어떤 Spring 인터페이스도 구현하지 않는 순수 POJO였다.
- 어노테이션: 1.2부터 JDK 1.5 환경에서 `@Transactional` 어노테이션을 쓸 수 있었다 — 원문은 1.2를 이후 어노테이션 시대로 가는 징검다리라 부른다.
- 「영향과 의의」는 Spring이 IoC/DI를 자바 엔터프라이즈의 표준 설계 원칙으로 정착시켰고, 테스트 가능성(testability)을 1급 관심사로 끌어올렸다고 한다.
- 근거: 「IoC / DI 컨테이너 (BeanFactory, ApplicationContext)」 · 「설정 스타일의 변화」 · 「마이너 버전별 변화」 · 「영향과 의의」
