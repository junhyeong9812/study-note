# history/spring/framework-2.x — 정답

## 정답

### 1. 어노테이션의 보급과 장황한 XML

- 바깥의 흐름: 2006년은 Java 5(2004)가 보급되며 어노테이션 · 제네릭이 본격적으로 쓰이기 시작한 시점이고, 같은 해 EJB 3.0이 어노테이션과 DI를 받아들였다 — 원문은 이것이 역설적으로 Spring이 옳았음을 증명했다고 적는다.
- 안쪽의 흐름: Spring 1.x의 가장 큰 불만은 장황한 XML이었다.
- 첫째 갈래는 XML을 더 읽기 쉽고 짧게 만드는 것이다 — XML 네임스페이스(스키마 기반 커스텀 태그) 도입.
- 둘째 갈래는 어노테이션으로 XML 자체를 줄이는 것이다 — 2.5의 컴포넌트 스캔과 `@Autowired`.
- 근거: 「시대적 배경」

### 2. 전용 태그와 포인트컷 한 줄

- 2.0은 DTD 대신 XSD 스키마를 채택하고 도메인별 전용 네임스페이스(`<context:>` · `<aop:>` · `<tx:>` · `<jee:>` · `<util:>`)를 도입했다 — 장황한 `ProxyFactoryBean`/`TransactionProxyFactoryBean` 선언이 한 줄로 줄었다.
- 트랜잭션 속성은 `<tx:advice>` 안의 `<tx:method>`에 적는다 — `get*`은 `read-only="true"`, 나머지 `*`는 `propagation="REQUIRED"`.
- 대상은 `<aop:pointcut>`의 표현식 `execution(* com.example.service.*.*(..))`으로 고른다 — 빈을 하나하나 적지 않는다.
- `<aop:advisor>`가 그 어드바이스(`txAdvice`)와 포인트컷(`serviceOps`)을 짝지어 준다.
- 근거: 「XML 네임스페이스 (구성 간소화)」

### 3. 호출은 프록시를 거쳐 타깃에 닿는다

- 2.x는 Spring 자체 AOP(프록시 기반)를 그대로 유지하면서, AspectJ의 포인트컷 표현식과 `@Aspect`(@AspectJ) 어노테이션 스타일을 추가로 채택했다.
- 호출자는 타깃 빈을 직접 부르지 않고 프록시를 거치며, 프록시가 before/around/after 어드바이스를 적용한 뒤 실제 타깃 메서드를 호출한다 — 결과도 타깃 빈 → 프록시 → 호출자로 되돌아온다.
- around 어드바이스에서 `pjp.proceed()`가 가로챈 호출을 실제로 진행시키는 호출이므로, 그 앞뒤로 시각을 재면 타깃 메서드의 실행 시간이 잡힌다 — "적용한 뒤 실제 타깃 메서드를 호출한다"의 코드 모양이다.
- 근거: 「AspectJ 통합 (@AspectJ 스타일 AOP)」

### 4. 이름표를 붙이고, 패키지를 훑는다

- 클래스에는 스테레오타입 어노테이션을 붙인다 — `@Component` · `@Service` · `@Controller`(2.5에서 추가)와 `@Repository`(2.0부터).
- XML에는 `<context:component-scan base-package="com.example"/>` 한 줄, 즉 스캔 지시만 남는다.
- 컨테이너는 classpath를 훑어(base-package) 스테레오타입이 붙은 클래스를 탐지하고, 각각을 `BeanDefinition`으로 만들어 컨테이너(`ApplicationContext`)에 등록한다.
- 주입은 `@Autowired`가 타입 기반으로 하고, 같은 타입의 빈이 여럿이면 `@Qualifier`로 구분한다.
- 근거: 「어노테이션 기반 설정의 시작 (2.5)」

### 5. 인터페이스 구현 대신 어노테이션 몇 개

- 2.5는 1.x의 `Controller` 인터페이스 구현 방식을 대체하는 `@Controller` / `@RequestMapping` 모델을 도입했다.
- URL과 메서드의 짝은 메서드 위의 `@RequestMapping("/account/view")`에 적힌다.
- 요청 파라미터는 메서드 인자의 `@RequestParam("id") long id`로 받는다.
- 화면은 메서드가 돌려주는 뷰 이름(`return "accountView";`)으로 고른다 — 화면에 넘길 데이터는 `ModelMap`에 담는다.
- 원문은 이 모델을 오늘날 우리가 쓰는 Spring MVC의 원형이라 부른다.
- 근거: 「어노테이션 기반 Spring MVC 컨트롤러 (2.5)」

### 6. 하나뿐이거나 매번 새것이거나

- 원문이 "기존" 스코프로 든 것은 `singleton`과 `prototype`이다.
- `singleton`은 컨테이너가 그 빈을 하나만 두고 돌려 쓰는 범위라, 사용자마다 하나씩이라는 바람과 어긋난다.
- `prototype`은 달라고 할 때마다 새로 만들어 주는 범위라, 그 사용자의 세션 동안 같은 객체를 이어 쓴다는 바람과 어긋난다.
- 2.x는 웹 환경용 `request` · `session` · `globalSession` 스코프와 커스텀 스코프 등록 기능을 더했다.
- 근거: 「빈 스코프 확장」

### 7. 짧아진 XML에서 스캔 지시만 남은 XML로

- 2.0: 여전히 XML 중심이지만 네임스페이스로 훨씬 간결해졌다.
- 2.5: 컴포넌트 스캔 + `@Autowired`로 빈 정의가 코드로 이동했고, XML에는 인프라성 설정과 `<context:component-scan>`만 남기는 스타일이 유행하기 시작했다.
- XML을 0줄로 만들 수 없었던 까닭은, 빈을 100% 자바 코드로 정의하는 `@Configuration`/`@Bean`이 아직 없었기 때문이다(3.0에서 등장).
- 근거: 「설정 스타일의 변화」

### 8. 같은 표현식, 다른 자리

- 공유하는 것: 두 예시 모두 AspectJ의 포인트컷 표현식 `execution(* com.example.service.*.*(..))`으로 대상을 고른다. 그리고 `@Aspect` 스타일은 Spring 자체 AOP(프록시 기반)를 그대로 유지한 채 추가로 채택한 것이다.
- XML 쪽: `<aop:pointcut>`에 표현식을 적고 `<aop:advisor>`가 그것을 어드바이스(`txAdvice`)와 짝짓는다.
- `@Aspect` 쪽: 어드바이스와 포인트컷을 XML이 아니라 클래스에 어노테이션으로 적는다 — `@Around(…)`의 괄호 안이 포인트컷 표현식이고, 메서드 몸통이 어드바이스다.
- 원문은 AspectJ 통합으로 AOP가 훨씬 강력하고 표현력 있게 바뀌었고, 실무에서 본격적으로 쓰일 만큼 강력해졌다고 본다.
- 근거: 「XML 네임스페이스 (구성 간소화)」 · 「AspectJ 통합 (@AspectJ 스타일 AOP)」 · 「영향과 의의」
