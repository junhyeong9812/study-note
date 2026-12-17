# history/spring/framework-1.x — 학습

## 절

### 시대적 배경
- 읽기 전 질문: 서버 쪽 컴포넌트 하나를 만들려면 규격이 요구하는 인터페이스 몇 개와 배치용 XML 파일을 함께 써야 하고, 그 컴포넌트는 그 규격을 실행하는 서버 안에서만 돌아간다고 하자. 이런 규격 아래서 개발자는 무엇에 시간을 빼앗기고, 자기가 짠 로직이 맞는지 확인하려 할 때 무엇이 걸림돌이 되겠는가? 개발 PC에서 일할 때는 무엇이 부담이 되겠는가?
- 퀴즈: Q1

### IoC / DI 컨테이너 (BeanFactory, ApplicationContext)
- 읽기 전 질문: 앞 절의 핵심 메시지대로 프레임워크가 객체의 생성과 의존성 연결을 책임진다고 하자. 커넥션 풀을 받아야 일하는 DAO가 있다면, 프레임워크는 그 DAO를 만드는 일, 커넥션 풀을 넣어 주는 일, 초기화를 마치고 "이제 써도 된다"고 내주는 일을 어떤 차례로 해야 하겠는가? 애플리케이션이 끝날 때 커넥션 풀처럼 닫아 주어야 하는 객체는 누가 언제 정리하겠는가?
- 퀴즈: Q2

### AOP (관점 지향 프로그래밍)
- 읽기 전 질문: 앞 절의 컨테이너가 빈을 만들어 건네준다고 하자. 서비스 메서드마다 로깅 코드를 넣지 않고도 모든 호출 앞뒤에 로그가 남게 하고 싶다. 그 끼워 넣을 처리를 프레임워크가 알아보고 불러 줄 수 있게 하려면, 그 처리를 어떤 꼴의 자바 코드로 적게 하겠는가? 그 처리가 메서드 실행의 어느 때에 끼어드는지는 프레임워크에 어떻게 알리겠는가?
- 퀴즈: Q3

### 선언적 트랜잭션 추상화
- 읽기 전 질문: 무거운 서버 없이 트랜잭션을 다루고 싶고, JDBC를 쓰다가 Hibernate로 바꿔도 서비스 코드는 그대로이기를 바란다. 무엇을 하나의 인터페이스 뒤로 숨기겠는가? 어떤 메서드에 트랜잭션을 걸고 어떤 메서드를 읽기 전용으로 둘지는, 서비스 코드에 적지 않는다면 어디에 어떤 꼴로 적겠는가?
- 퀴즈: Q4

### JDBC 추상화 (JdbcTemplate)
- 읽기 전 질문: JDBC로 DAO를 짜면 쿼리 하나마다 연결 열기 → 문장 만들기 → 결과 읽기 → 모두 닫기 → 잡지 않으면 컴파일이 안 되는 예외 처리하기를 되풀이한다. 이 가운데 쿼리마다 달라지는 것은 무엇뿐인가? 나머지를 프레임워크가 쥐게 하려면 DAO는 프레임워크에 무엇을 넘기면 되겠는가? 그 예외를 DAO 메서드마다 다루는 부담은 어떻게 덜겠는가?
- 퀴즈: Q5

### 설정 스타일의 변화
- 읽기 전 질문: 앞 절들의 빈 · 의존성 · AOP · 트랜잭션 설정은 대부분 XML 파일에 적혀 있었다. 설정을 자바 코드 쪽에 두지 못하고 바깥 파일에 몰아 둔 데는 그 시대 자바 언어의 어떤 사정이 있었겠는가? 애플리케이션이 커져 빈이 수백 개가 되면 이 방식은 어떤 부담이 되고, 다음 판들은 그 부담을 어느 쪽에서 덜려 하겠는가?
- 퀴즈: Q6

## 힌트

### Q1
1. 원문이 그 시대의 표준이 가진 고질적 문제로 몇 가지를 들었는지, 그것들이 각각 코드의 양 · 시험 · 실행 환경 가운데 어디에 걸리는지 보라.
2. 셋은 판박이 코드, 컨테이너와의 결합, 서버의 무게다. 한 사람이 책에서 이 규격 없이도 된다고 주장하며 코드를 내놓았고, 그 코드가 자랐다.
3. EJB 2.x는 Home/Remote 인터페이스 · 디플로이먼트 디스크립터 같은 보일러플레이트, 컨테이너 결합으로 사실상 불가능한 단위 테스트, 반드시 필요한 무거운 애플리케이션 서버가 문제였고, Rod Johnson은 EJB 없이 POJO로 엔터프라이즈 애플리케이션을 만들 수 있다고 주장했다. 남은 한 걸음: Spring의 핵심 메시지는 생성 · 연결의 책임과 개발자의 몫을 어떻게 나누나.

### Q2
1. 객체를 만들고 잇는 일을 맡은 쪽과, 그 일을 하려고 읽는 문서가 무엇인지 생각하라.
2. 컨테이너가 XML 빈 정의를 읽고 주입한다. 예시 XML에는 값을 넣는 태그가 두 종류 있다.
3. 컨테이너가 빈의 생성 · 초기화 · 의존성 주입 · 소멸을 관리하고, 연결은 `applicationContext.xml`에 `<property>`(setter 주입)와 `<constructor-arg>`(생성자 주입)로 적힌다. 남은 한 걸음: `AccountServiceImpl`이 어떤 클래스이기에 컨테이너 없이도 시험할 수 있나.

### Q3
1. 여러 메서드에 똑같이 끼어드는 일을 비즈니스 코드 밖으로 빼려면, 호출하는 쪽과 실제 객체 사이에 무엇이 서야 하는지 생각하라.
2. 1.x는 이것을 어노테이션이 아니라 설정 파일과 대역 객체로 했다. 예시 XML에서 대역을 만드는 빈은 실제 객체와 끼울 처리를 각각 하나의 속성으로 받는다.
3. `ProxyFactoryBean`으로 만든 `accountServiceProxy`가 `target`(`accountServiceTarget`)과 `interceptorNames`(`loggingAdvice`)를 받고, 호출은 실제 객체 앞의 이 프록시를 먼저 거친다. 남은 한 걸음: 끼울 공통 처리 자체는 무엇을 구현해 적었나.

### Q4
1. "백엔드가 바뀌어도 같은 방식"과 "코드를 쓰지 않고 거는 트랜잭션"을 두 가지 따로 된 장치로 나눠 생각하라.
2. 하나는 백엔드를 가리는 인터페이스이고, 다른 하나는 설정에서 메서드 이름의 무늬마다 속성을 붙이는 방식이다.
3. `PlatformTransactionManager` 하나로 JDBC · JTA · Hibernate를 같은 방식으로 다루고, `TransactionProxyFactoryBean`의 `transactionAttributes`에 `transfer*`는 `PROPAGATION_REQUIRED`, `get*`은 `PROPAGATION_REQUIRED,readOnly`로 선언한다. 남은 한 걸음: 백엔드를 바꿀 때 예시 XML에서 달라지는 자리는 어느 빈의 어느 칸인가.

### Q5
1. 두 부담 가운데 하나는 코드의 뼈대에서, 다른 하나는 예외의 종류에서 나온다.
2. 뼈대는 프레임워크가 쥐고 달라지는 부분만 받는 디자인 패턴으로 없앴다. 예외는 다른 종류의 예외 계층으로 바꿨다.
3. `JdbcTemplate`은 Connection/Statement/ResultSet 열고 닫기와 예외 처리를 템플릿 메서드 패턴으로 제거하고, 체크 예외 `SQLException`을 런타임 예외 계층 `DataAccessException`으로 변환했다. 남은 한 걸음: 그래서 `getBalance`가 넘기는 것은 무엇 둘뿐인가.

### Q6
1. 이 시대 자바 기준 버전에서 쓰지 않던 언어 기능이 무엇인지 떠올려라.
2. 그 기능이 없으니 설정은 한 종류의 파일로 몰렸고, 문서 검증 방식도 옛것이었다. 예외는 한 마이너 버전에서 특정 JDK와 함께 열렸다.
3. Java 1.4 기준에서는 어노테이션 · 제네릭을 쓰지 않아 대부분의 빈 · 의존성 · AOP · 트랜잭션이 XML에 선언되었고(DTD 기반 검증), 1.2부터 JDK 1.5 환경에서는 `@Transactional`을 쓸 수 있었다. 남은 한 걸음: 원문은 이 장황함이 훗날 2.x와 3.x의 무엇의 등장 동기가 된다고 하나.

### Q7
1. 세 절에서 "백엔드가 무엇이든 같은 방식"과 "반복은 템플릿이 쥔다"가 각각 어떤 이름의 클래스나 인터페이스로 나타나는지 찾아라.
2. 트랜잭션 절에는 인터페이스 하나가, JDBC 절에는 템플릿 하나와 예외 변환이, ORM 절에는 제품마다의 템플릿과 예외 변환이 나온다.
3. 트랜잭션은 `PlatformTransactionManager`로 백엔드와 무관하게 다루고, JDBC는 `JdbcTemplate`이 반복 코드를 없애며 `SQLException`을 `DataAccessException`으로 변환한다. 남은 한 걸음: ORM 절은 Hibernate · JDO · iBATIS에 무엇을 제공했나.

### Q8
1. 셋을 하나씩 떼어, 1.x 본문에서 그것이 설정 파일 · 클래스의 모양 · 마이너 버전 가운데 어디에 나왔는지 찾아라.
2. 하나는 XML의 두 태그로, 하나는 예시 서비스 클래스의 성질로, 하나는 1.2가 JDK 1.5 위에서 연 예외로 나왔다. 「영향과 의의」의 둘째 불릿이 남은 물음에 답한다.
3. 의존성 주입은 XML의 `<property>` · `<constructor-arg>`로, POJO는 어떤 Spring 인터페이스도 구현하지 않는 `AccountServiceImpl`로, 어노테이션은 1.2부터 JDK 1.5 환경의 `@Transactional`로 나왔다. 남은 한 걸음: Spring이 표준 설계 원칙으로 정착시킨 것과 1급 관심사로 끌어올린 것은 각각 무엇인가.

## 정답의 요소

### Q1
- EJB 2.x는 Home/Remote 인터페이스 · 디플로이먼트 디스크립터(XML) 등 과도한 보일러플레이트를 요구했다.
- 컨테이너에 강하게 결합되어 단위 테스트가 사실상 불가능했고, 무거운 애플리케이션 서버가 반드시 필요했다.
- Rod Johnson은 2002년 저서에서 EJB 없이 POJO로 엔터프라이즈 애플리케이션을 만들 수 있다고 주장하며 인프라 코드를 공개했고, 그것이 Spring이 되었다.
- 핵심 메시지는 프레임워크가 객체의 생성과 의존성 연결을 책임지고(IoC), 개발자는 비즈니스 로직(POJO)에 집중한다는 것이다.

### Q2
- IoC 컨테이너가 빈의 생성 · 초기화 · 의존성 주입 · 소멸 생명주기를 관리한다.
- 연결은 XML 빈 정의에 `<property>`(setter 주입)와 `<constructor-arg>`(생성자 주입)로 적힌다.
- `AccountServiceImpl`은 어떤 Spring 인터페이스도 구현하지 않는 순수 POJO라, 컨테이너 없이도 `new`로 만들어 단위 테스트할 수 있다.

### Q3
- 로깅 같은 횡단 관심사를 비즈니스 코드와 분리하는 것이 AOP이고, 1.x에서는 어노테이션이 아니라 XML + 프록시 기반으로 구성했다.
- `ProxyFactoryBean`이 만든 프록시가 `target`(실제 객체)과 `interceptorNames`(끼울 처리)를 받고, 호출은 실제 객체 앞의 이 프록시를 거친다.
- 공통 처리(어드바이스)는 `MethodBeforeAdvice` · `AfterReturningAdvice` · `MethodInterceptor` 등의 인터페이스를 구현해 적었다.

### Q4
- `PlatformTransactionManager` 인터페이스 하나로 JDBC · JTA · Hibernate 등 백엔드와 무관하게 같은 방식으로 트랜잭션을 다룬다(EJB의 CMT 대체).
- `TransactionProxyFactoryBean`으로 선언적 트랜잭션을 적용해, 메서드 이름 패턴마다 속성(`transfer*` → `PROPAGATION_REQUIRED`, `get*` → `PROPAGATION_REQUIRED,readOnly`)을 설정에 선언한다.
- 본문이 "백엔드와 무관하게"가 이 XML에서 가리키는 자리로 짚는 곳은 `transactionManager` 빈의 `class`다 — 백엔드가 바뀌면 이 자리의 클래스가 달라진다.

### Q5
- `JdbcTemplate`은 Connection/Statement/ResultSet 열고 닫기와 예외 처리 같은 반복 코드를 템플릿 메서드 패턴으로 제거했다.
- 체크 예외 `SQLException`을 런타임 예외 계층 `DataAccessException`으로 변환해 일관성을 높였다.
- 그래서 DAO 메서드가 템플릿에 넘기는 것은 SQL 문자열과 파라미터뿐이다.

### Q6
- Java 1.4 기준에서는 어노테이션 · 제네릭을 쓰지 않아, 대부분의 빈 · 의존성 · AOP · 트랜잭션이 XML에 명시적으로 선언되었다(DTD 기반 검증).
- 1.2부터 JDK 1.5 환경에서는 `@Transactional` 어노테이션을 쓸 수 있었다.
- 이 장황함이 훗날 2.x의 XML 네임스페이스 간소화와 3.x의 Java Config 등장 동기가 된다.

### Q7
- 트랜잭션: `PlatformTransactionManager` 하나로 백엔드와 무관하게 같은 방식으로 트랜잭션을 다룬다.
- JDBC: `JdbcTemplate`이 반복 코드를 템플릿으로 없애고, `SQLException`을 `DataAccessException` 계층으로 변환한다.
- ORM: Hibernate · JDO · iBATIS 등을 위한 통합 템플릿(`HibernateTemplate` 등)과 일관된 예외 변환을 제공했다.

### Q8
- 의존성 주입은 1.x에서 XML의 `<property>`(setter 주입)와 `<constructor-arg>`(생성자 주입)로 나왔다.
- POJO는 어떤 Spring 인터페이스도 구현하지 않는 `AccountServiceImpl`로 나왔다.
- 어노테이션은 1.2부터 JDK 1.5 환경에서 쓸 수 있던 `@Transactional`로 나왔다.
- 「영향과 의의」는 Spring이 IoC/DI를 자바 엔터프라이즈의 표준 설계 원칙으로 정착시키고, 테스트 가능성을 1급 관심사로 끌어올렸다고 한다.

## 바꾼 질문

### Q1
- 한 팀이 EJB 2.x 컴포넌트의 로직을 서버 없이 테스트 코드만으로 확인하려 한다. 원문으로 무엇이 막나? — 답: 컨테이너에 강하게 결합되어 단위 테스트가 사실상 불가능하고, 무거운 애플리케이션 서버가 반드시 필요하다.
- Spring의 핵심 메시지에서 프레임워크가 맡는 것과 개발자가 집중하는 것을 하나씩 대라. — 답: 프레임워크는 객체의 생성과 의존성 연결(IoC)을, 개발자는 비즈니스 로직(POJO)을 맡는다.

### Q2
- 예시 XML에서 `accountService` 빈이 `accountDao`를 받는 방식과, `accountDao` 빈이 `dataSource`를 받는 방식은 각각 무엇인가? — 답: `accountService`는 `<constructor-arg>`로 받는 생성자 주입, `accountDao`는 `<property>`로 받는 setter 주입이다.
- 원문이 EJB와의 "결정적 차이"로 든 것은? — 답: `AccountServiceImpl`이 어떤 Spring 인터페이스도 구현하지 않는 순수 POJO라 컨테이너 없이도 `new`로 만들어 단위 테스트할 수 있다는 것이다.

### Q3
- 예시 XML에서 실제 서비스 객체를 가리키는 속성과 끼울 처리를 가리키는 속성은 각각 무엇인가? — 답: `target`(`accountServiceTarget`)과 `interceptorNames`(`loggingAdvice`)다.
- 1.x의 AOP는 무엇으로 구성했다고 원문은 적나? — 답: 어노테이션이 아니라 XML + 프록시 기반으로 구성했다.

### Q4
- 1.x 예시 XML에서 `transferMoney`라는 메서드와 `getBalance`라는 메서드는 각각 어떤 트랜잭션 속성을 받나? — 답: `transferMoney`는 `transfer*`에 걸려 `PROPAGATION_REQUIRED`, `getBalance`는 `get*`에 걸려 `PROPAGATION_REQUIRED,readOnly`를 받는다.
- 원문이 이 절의 기능을 EJB의 무엇의 "대체"라고 적나? — 답: CMT(Container-Managed Transaction)다.

### Q5
- 계좌 수를 세는 DAO 메서드를 `JdbcTemplate`으로 새로 짠다면, 연결을 열고 닫는 코드를 그 메서드에 적어야 하나? — 답: 아니다 — 그 반복 코드는 템플릿 메서드 패턴으로 템플릿이 쥐고, 메서드는 SQL 문자열과 파라미터만 넘긴다.
- 원문은 `SQLException`을 어느 계층으로 변환했고, 그 목적을 무엇이라 적나? — 답: 런타임 예외 계층 `DataAccessException`으로 변환했고, 일관성을 높이려는 것이다.

### Q6
- JDK 1.5 환경에서 Spring 1.2를 쓰는 팀이라면, 트랜잭션 설정을 XML 말고 어디에 둘 길이 있었나? — 답: `@Transactional` 어노테이션으로 코드 쪽에 둘 길이 있었다.
- 1.x의 장황한 XML은 3.x의 어떤 설정 방식이 등장하는 동기가 되나? — 답: Java Config다.

### Q7
- 1.x에서 Hibernate를 쓰는 DAO는 「ORM / 데이터 접근 통합」에서 무엇을 받았나? — 답: `HibernateTemplate` 같은 통합 템플릿과 일관된 예외 변환이다.
- DAO를 JDBC에서 Hibernate로 바꿔도 서비스의 트랜잭션 처리 방식이 그대로일 수 있는 것은 무엇 덕인가? — 답: JDBC · JTA · Hibernate 등 백엔드와 무관하게 같은 방식으로 트랜잭션을 다루게 하는 `PlatformTransactionManager` 덕이다.

### Q8
- EJB 3.0(2006)이 받아들인 셋 가운데, 1.x에서는 마이너 버전 하나를 거쳐서야 나온 것은 무엇이고 어떤 모습이었나? — 답: 어노테이션이다 — 1.2부터 JDK 1.5 환경에서 `@Transactional`을 쓸 수 있었다.
- 「영향과 의의」가 Spring이 1급 관심사로 끌어올렸다고 하는 것은? — 답: 테스트 가능성(testability)이다.

## 통합
- 연결 쓰기: 「AOP (관점 지향 프로그래밍)」의 `ProxyFactoryBean` 예시와 「선언적 트랜잭션 추상화」의 `TransactionProxyFactoryBean` 예시가 모두 `target`으로 `accountServiceTarget`을 가리킨다는 점을, 두 예시가 각각 실제 객체 앞에 무엇을 끼우는지(로깅 어드바이스 · 트랜잭션 속성)로 견주어 써라.
- 퀴즈: Q7, Q8
