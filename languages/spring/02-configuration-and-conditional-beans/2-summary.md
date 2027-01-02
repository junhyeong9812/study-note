# spring/02 — 설정과 조건부 빈 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

[01번](../01-bean-lifecycle-and-scopes/2-summary.md)은 빈 정의가 이미 있다고 치고 "컨테이너가 그 객체를 언제 만들고 언제 치우는가"를 봤다. 여기는 그 앞 단이다 — **빈 정의는 어디서 오고, 어떤 정의가 빠지고, 같은 자리를 두 정의가 다투면 누가 이기는가**. 애너테이션을 읽는 법은 [`java/syntax/16`](../../java/syntax/16-annotations/2-summary.md) 에서 이어진다.
Spring Boot 의 자동 설정이 조건으로 물러나는 원리와 실험은 [`cs/software-design/36`](../../../cs/software-design/36-extension-points-and-plugins/2-summary.md) 이, 설정 값을 코드 밖에 두는 까닭과 Boot 의 소스 우선순위는 [`48`](../../../cs/software-design/48-configuration-and-12factor/2-summary.md) 이 다뤘다. 여기는 그 밑의 Spring Framework 를 쓰는 법이다. `@Configuration` 클래스를 감싸는 프록시의 만들어지는 법은 03번 주제로 넘어간다([목록](../README.md)).

사실은 01번과 같은 세 층 — 「문서의 보장」(참조 문서와 Javadoc 의 문장) · 「구현(이 판)」(이 판의 소스가 그렇게 할 뿐인 것) · 「이 PC의 관찰」 — 에 넣는다. Spring Boot 의 참조 문서도 문서 층이다.
이 글에는 **문서의 문장과 이 판의 동작이 어긋난 곳이 하나** 있다((3)절의 덮어쓰기 로그). 둘을 나란히 적었다.

## 이 판

```text
Spring Framework 7.1.1 (spring-context · spring-beans · spring-core · spring-aop · spring-expression)
Spring Boot 4.2.1 (spring-boot · spring-boot-autoconfigure — (8)절과 Boot 의 동작을 확인한 두 곳에서만)
openjdk version "21.0.5" 2024-10-15 LTS (Temurin-21.0.5+11)
Ubuntu 24.04.5 LTS
```

`AnnotationConfigApplicationContext` 를 `main` 에서 직접 만들었다. (8)절도 `SpringApplication` 을 띄우지 않고 Boot 의 조건 애너테이션만 같은 컨텍스트에 올렸다. `SpringApplication` 으로 띄운 것은 (3) · (5)절에서 "돌려 확인"이라 적은 Boot 의 동작 둘뿐이다. 소스는 `javac -parameters` 로 엮었다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 켜진 프로필 · 프로퍼티 값에 따라 등록되는 빈 | **실행 인자에 따라 다르다** | `-D` 로 준 값이 조건을 바꾼다. 이 글의 실험이 보려는 것이다 |
| 같은 이름 · 같은 조건을 다투는 설정 클래스 사이의 승패 | **등록한 차례에 따라 다르다** | 설정 클래스를 읽는 차례를 따른다 |
| 프록시 클래스의 이름(`$$SpringCGLIB$$0`) | 판마다 다를 수 있다 | 구현이 붙이는 이름이다 |

출력은 표준 출력만 실었다(`2>/dev/null`). 표준 오류의 로그를 본 곳은 그렇게 적었다.

## 한눈에 — 쉽게 말하면

**설정은 주방장에게 건네는 조리법 묶음이다 — 어떤 조리법을 묶음에 넣을지는 개점 전에, 요리를 하나도 만들기 전에 정해진다.**

| 비유 | 실체 |
|---|---|
| 조리법 한 장 | 빈 정의 — `@Component` 클래스 하나, `@Bean` 메서드 하나 |
| 조리법 묶음 | `@Configuration` 클래스 — `@Bean` · `@Import` · `@ComponentScan` 을 모은 것 |
| "오늘은 여름 메뉴" | 프로필(`@Profile`) — 이름 하나로 조리법 여럿을 넣고 뺀다 |
| "재료가 들어온 날만" | 조건(`@Conditional`) — 넣기 직전에 물어보고 아니면 뺀다 |
| 가게마다 다른 값(화력 · 인분) | 프로퍼티 — 코드 밖에서 오는 글자 값(`${…}`) |

```text
 설정 클래스를 읽는다 ──▶ 조건을 평가한다 ──▶ 빈 정의를 등록한다 ══▶ (여기서부터 01번) 빈을 만든다
   @ComponentScan            @Profile             이름 → 정의              생성자 → 주입 → 콜백
   @Import · @Bean           @Conditional         같은 이름이면 덮어쓴다
```

> **빈 정의(bean definition)** — 객체를 어떻게 만들지 적은 것. 객체가 아니다.\
> 예: `@Bean Clock systemClock()` 은 "이름 `systemClock`, 이 메서드를 불러 만든다"는 정의 하나를 남긴다.

> **조건부 빈** — 어떤 조건이 맞을 때만 정의가 등록되는 빈.\
> 예: `@Profile("prod")` 를 단 `@Bean` 은 `prod` 프로필이 켜졌을 때만 컨테이너에 있다.

## 이 주제가 답하려는 질문

1. 빈 정의는 **어느 길로 들어오고 이름은 무엇이 되며**, 같은 이름 · 같은 타입이 둘이면 어떻게 되는가.
2. `@Configuration` 안에서 `@Bean` 메서드를 직접 부르면 **객체가 몇 개 생기는가**.
3. 프로퍼티 · 프로필 · 조건은 **언제 평가되고**, 그 때가 왜 함정이 되는가.

## 동작 방식

### (1) ★ 빈 정의가 들어오는 세 길 — 스캔 · `@Bean` · `@Import`

```java
package e1;
@Component class OrderService { }
@Component("billing") class BillingService { }
class AuditLog { }                       // 애너테이션이 없다

@Configuration
@ComponentScan                           // 이 클래스의 패키지(e1)부터 훑는다
@Import(AuditLog.class)
class AppConfig {
    @Bean Clock systemClock() { return new Clock(); }
    @Bean(name = "mainPool") Pool pool() { return new Pool(); }
}
// 다른 패키지: package e1other; @Component public class Hidden { }
```

```text
===== 명령: java e1.E1Register 2>/dev/null =====
appConfig      ← AppConfig$$SpringCGLIB$$0
billing        ← BillingService
orderService   ← OrderService
e1.AuditLog    ← AuditLog
systemClock    ← Clock
mainPool       ← Pool
e1other.Hidden 이 빈인가: false
```

- **스캔** — `@ComponentScan` 이 패키지를 훑어 `@Component`(와 그것을 단 `@Service` · `@Repository` · `@Controller` · `@Configuration`)가 붙은 클래스를 찾는다. 패키지를 적지 않으면 그 애너테이션을 단 클래스의 패키지부터다(`@ComponentScan` 의 Javadoc). 그래서 `e1other.Hidden` 은 `@Component` 인데도 빈이 아니다.
- 스캔된 빈의 이름은 애너테이션에 적은 값(`billing`)이고, 적지 않으면 "the uncapitalized non-qualified class name"(`orderService`)이다(참조 문서 「Naming Autodetected Components」). 이 판에서는 `URLParser` 처럼 대문자 둘로 시작하는 이름은 그대로 `URLParser` 였다(돌려 확인).
- **`@Bean`** — 메서드 하나가 정의 하나다. 이름은 기본으로 메서드 이름(`systemClock`)이고 `name` 으로 바꾼다(「Using the @Bean Annotation」). 남의 클래스처럼 애너테이션을 달 수 없는 것을 빈으로 만들 때 쓴다.
- **`@Import`** — 다른 설정 클래스를 끌어온다. 보통 클래스도 넣을 수 있다. 문서: "@Import also supports references to regular component classes". 스캔 없이 쓸 빈을 하나하나 적는 길이다.
- `@Import` 로 넣은 클래스의 이름이 `e1.AuditLog`(패키지까지)인 것은 `ConfigurationClassPostProcessor` 의 기본 이름 짓기가 그렇기 때문이다. Javadoc: "using unique fully-qualified class names instead of standard component overriding". 설정 클래스 자신도 빈이다(`appConfig`). 문서: "@Configuration classes are ultimately only another bean in the container". 그 클래스가 `$$SpringCGLIB$$0` 인 까닭이 다음 절이다.

### (2) ★ `@Bean` 메서드끼리 부르면 — `@Configuration` 은 가로채고, 라이트 모드는 그냥 부른다

```java
@Configuration
class FullConfig {
    @Bean Repo repo() { return new Repo(); }
    @Bean ServiceA serviceA() { return new ServiceA(repo()); }
    @Bean ServiceB serviceB() { return new ServiceB(repo()); }
}
// LiteCallConfig : 위와 글자가 같고 @Configuration(proxyBeanMethods = false) 만 다르다
// LiteParamConfig: proxyBeanMethods = false + @Bean ServiceA serviceA(Repo repo) { return new ServiceA(repo); }
```

```text
===== 명령: java e2.E2Proxy 2>/dev/null =====
-- @Configuration — 메서드를 직접 부른다
  설정 빈의 클래스   : FullConfig$$SpringCGLIB$$0
  만들어진 Repo 의 수: 1
  빈 repo#1 · serviceA 의 것 repo#1 · serviceB 의 것 repo#1
-- @Configuration(proxyBeanMethods = false) — 메서드를 직접 부른다
  설정 빈의 클래스   : LiteCallConfig
  만들어진 Repo 의 수: 3
  빈 repo#1 · serviceA 의 것 repo#2 · serviceB 의 것 repo#3
-- @Configuration(proxyBeanMethods = false) — 인자로 받는다
  설정 빈의 클래스   : LiteParamConfig
  만들어진 Repo 의 수: 1
  빈 repo#1 · serviceA 의 것 repo#1 · serviceB 의 것 repo#1
```

- `FullConfig` 에서 `repo()` 는 자바로 보면 세 번 불린다. 그런데 `Repo` 는 하나다. 문서: "All @Configuration classes are subclassed at startup-time with CGLIB. In the subclass, the child method checks the container first for any cached (scoped) beans before it calls the parent method and creates a new instance"(「Using the @Configuration annotation」). 컨테이너가 만든 하위 클래스가 `repo()` 호출을 가로채 이미 있는 빈을 돌려준다.
- `proxyBeanMethods = false` 면 하위 클래스를 만들지 않는다(**라이트 모드**). `repo()` 는 보통의 메서드 호출이 되어 부를 때마다 `new` 가 돈다. 문서: "behaves just like a regular method call, creating a new instance every time"(「Basic Concepts: @Bean and @Configuration」). 오류는 없고, 두 서비스가 컨테이너의 빈이 아닌 저마다의 `Repo` 를 쥔다. `@Component` 클래스 안에 둔 `@Bean` 도 라이트 모드다. 같은 호출에서 객체가 둘 만들어지고 클래스가 프록시가 아닌 것을 확인했다.
- 라이트 모드에서 옳은 길은 **인자로 받는 것**이다(셋째 실행). 문서: "every such call can be expressed through a factory method argument instead". 이 꼴은 어느 모드에서도 맞다. 라이트 모드의 값은 하위 클래스를 만들지 않는 것이다 — "reducing the overhead and the footprint". Spring Boot 의 자동 설정 클래스가 이 꼴이다(`@AutoConfiguration` 의 Javadoc. 돌리지 않음).
- 프록시에는 제약이 있다. `@Configuration` 클래스가 `final` 이면 기동이 실패한다(`@Configuration class 'FinalConfig' may not be final`). `proxyBeanMethods = false` 를 주면 `final` 이어도 떴다(돌려 확인). Javadoc: "Configuration classes must be non-final (allowing for subclasses at runtime), unless the proxyBeanMethods flag is set to false".

### (3) 같은 이름의 정의가 둘이면 — 나중 것이 덮어쓴다

```java
@Configuration(proxyBeanMethods = false) class BaseConfig  { @Bean Limit limit() { return new Limit("BaseConfig"); } }
@Configuration(proxyBeanMethods = false) class ExtraConfig { @Bean Limit limit() { return new Limit("ExtraConfig"); } }
```

```text
===== 명령: java e3.E3Override 2>/dev/null =====
-- 기본값 · register(BaseConfig, ExtraConfig)
  Limit 빈의 수: 1 · limit = Limit[from=ExtraConfig]
-- 기본값 · register(ExtraConfig, BaseConfig)
  Limit 빈의 수: 1 · limit = Limit[from=BaseConfig]
-- setAllowBeanDefinitionOverriding(true)
  Limit 빈의 수: 1 · limit = Limit[from=ExtraConfig]
-- setAllowBeanDefinitionOverriding(false)
  BeanDefinitionOverrideException
```

- 빈의 이름은 컨테이너 안에서 하나뿐이어야 한다. 같은 이름으로 또 등록하면 **덮어쓰기**가 된다. 문서: "Bean overriding occurs when a bean is registered using an identifier that is already allocated. While bean overriding is possible, it makes the configuration harder to read"(「Overriding Beans」).
- 남는 것은 **나중에 읽힌 설정 클래스의 것**이다. Javadoc: "In case of multiple @Configuration classes, @Bean methods defined in later classes will override those defined in earlier classes"(`AnnotationConfigApplicationContext`). 등록 차례를 바꾸자 남는 빈이 바뀌었다. 기동은 성공하고 빈은 하나다. `setAllowBeanDefinitionOverriding(false)` 로 끄면 같은 상황이 기동 실패가 된다. 문서는 덮어쓰기가 "will be deprecated in a future release" 라고 적는다.
- **문서와 이 판이 어긋난 곳** — 문서는 "By default, the container logs every attempt to override a bean at INFO level" 이라 적고 그 로그를 끄려면 플래그를 `true` 로 두라고 한다. 이 판에서는 거꾸로였다. 기본값의 두 실행은 표준 오류에 아무것도 찍지 않았고, `true` 를 준 실행만 `정보: Overriding bean definition for bean 'limit' with a different definition` 을 찍었다. `DefaultListableBeanFactory.logBeanDefinitionOverriding` 이 이런 덮어쓰기를 플래그를 뚜렷이 준 경우에만 INFO 로, 아니면 DEBUG 로 적는다(프레임워크의 정의가 내 정의를 덮을 때는 플래그와 무관하게 INFO 다).
- Spring Boot 는 덮어쓰기를 꺼 두고 띄운다. `SpringApplication` 이 `ApplicationProperties` 의 `allowBeanDefinitionOverriding`(기본 `false`)을 빈 팩토리에 넘긴다(Boot 4.2.1 의 소스). `SpringApplication` 으로 이름이 같은 `@Bean` 둘을 띄우자 `BeanDefinitionOverrideException` 이었다(돌려 확인). 그때의 오류 글은 [`cs/software-design/36`](../../../cs/software-design/36-extension-points-and-plugins/2-summary.md) 의 실험 B 에 있다.
- 덮어쓰기를 꺼도 통하는 경우가 있다. 스캔된 클래스와 이름이 같은 `@Bean` 은 돌려주는 타입이 그 클래스면 그 빈을 대신한다. 문서: "a corresponding @Bean method always silently overrides a scanned bean class with the same component name as long as the return type of the @Bean method matches that bean class". 꺼 둔 채 돌리자 빈은 하나였고 `@Bean` 이 만든 것이었다.

### (4) 같은 타입의 빈이 둘이면 — `@Primary` · `@Qualifier` · `@Fallback`

`Notifier` 타입의 빈 `mail` · `sms` 가 있고, `@Bean Alarm alarm(Notifier notifier)` 가 그 가운데 하나를 받는다. 표시를 바꿔 가며 여섯 번 띄웠다.

```text
===== 명령: java e4.E4Candidates 2>/dev/null =====
표시 없음                              → NoUniqueBeanDefinitionException
sms 에 @Primary                     → sms
@Primary + 받는 쪽 @Qualifier(mail)   → mail
mail 에 @Fallback                   → sms
@Fallback 인 mail 하나뿐               → mail
표시 없음 · 인자 이름이 sms                 → sms
```

- 이름이 다르면 같은 타입의 빈이 여럿 있어도 된다. 문제는 **하나만 받는 자리**다. 고를 근거가 없으면 기동이 실패한다(`expected single matching bean but found 2: mail,sms`).
- `@Primary` 는 주는 쪽에 단다 — "a particular bean should be given preference when multiple beans are candidates to be autowired to a single-valued dependency"(「Fine-tuning Annotation-based Autowiring with @Primary or @Fallback」). `@Qualifier` 는 받는 쪽에 단다. 그 자리에서는 `@Primary` 보다 앞선다(셋째 줄). 주는 쪽의 `@Bean` 에도 `@Qualifier("fast")` 처럼 달아 두면 빈 이름이 아닌 그 값으로 맞출 수 있다(돌려 확인).
- `@Fallback`(6.2부터)은 거꾸로 "다른 것이 있으면 물러나는 빈"이다. Javadoc: "If all beans but one among multiple matching candidates are marked as a fallback, the remaining bean will be selected". 혼자뿐이면 그것이 쓰인다(다섯째 줄).
- 아무 표시가 없으면 **받는 자리의 이름**을 빈 이름과 맞춰 본다(여섯째 줄). 문서는 6.1부터 이것에 `-parameters` 컴파일 옵션이 있어야 한다고 적는다(「Fine-tuning Annotation-based Autowiring with Qualifiers」). 그 옵션 없이 엮자 같은 꼴의 설정이 `NoUniqueBeanDefinitionException` 으로 실패했다(돌려 확인). 인자 이름 하나에 기대는 것이라 이름을 바꾸면 깨진다.
- 목록 · 맵으로 받는 자리에는 `@Primary` · `@Fallback` 이 듣지 않는다. 타입이 맞는 빈이 모두 들어간다(`@Fallback` 의 Javadoc). `@Qualifier` 는 목록에도 듣는다. 그 값에 맞는 빈만 담긴다(「… with Qualifiers」. 돌려 확인).

### (5) ★ 프로퍼티 — `Environment` 가 소스를 차례로 찾는다

```java
// e5/app.properties:   app.name=orders   app.timeout=3000
@Configuration(proxyBeanMethods = false)
@PropertySource("classpath:e5/app.properties")
class AppConfig {
    @Bean Client client(@Value("${app.name}") String name,
                        @Value("${app.timeout}") int timeout,
                        @Value("${app.retries:3}") int retries) { return new Client(name, timeout, retries); }
}
```

```text
===== 명령: java e5.E5Environment 2>/dev/null (앞 절반) =====
Client[name=orders, timeout=3000, retries=3]
getProperty("app.none")      : null
getProperty("app.none", "x") : x
프로퍼티 소스의 차례         : systemProperties systemEnvironment [e5/app.properties]
파일 둘 · app.timeout        : 9000
===== 명령: java -Dapp.timeout=500 e5.E5Environment 2>/dev/null (앞 절반) =====
Client[name=orders, timeout=500, retries=3]
파일 둘 · app.timeout        : 500
```

- `Environment` 는 프로퍼티 소스 여럿을 **차례로 찾아 처음 값을 가진 소스의 것**을 돌려준다. 값은 합쳐지지 않는다 — "property values are not merged but rather completely overridden by a preceding entry"(「PropertySource Abstraction」).
- 웹이 아닌 기본 환경(`StandardEnvironment`)의 소스는 둘이다. 문서: "By default, system properties have precedence over environment variables". JVM 의 `-D` 가 운영체제의 환경 변수보다 앞선다.
- `@PropertySource` 는 파일을 소스로 더한다. 이 판에서는 **기본 소스 둘의 뒤**에 놓인다(출력의 차례. `PropertySourceProcessor` 가 `addLast` 로 넣는다). 그래서 `-Dapp.timeout=500` 이 파일의 3000 을 이겼다. 파일은 기본값이고 실행 때 준 값이 덮는다.
- `${키:기본값}` 은 키가 없을 때의 값이다(`retries=3`). 글자 값은 받는 타입(`int`)으로 바뀐다. `@PropertySource` 가 둘이고 같은 키가 있으면 나중에 처리된 것이 이긴다(`override.properties` 의 9000). Javadoc: "the last @PropertySource annotation processed will 'win'". 스캔으로 찾은 설정 클래스들 사이에서는 이 차례가 "difficult to predict" 라고 같은 곳이 적는다.
- `@Value` 를 흩어 두지 않고 값 여럿을 타입 하나로 묶는 Boot 의 `@ConfigurationProperties` 와, Boot 가 더하는 소스들의 차례(`application.properties` · 환경 변수의 이름 규칙)는 [`cs/software-design/48`](../../../cs/software-design/48-configuration-and-12factor/2-summary.md) 에 있다.

기본값이 없는 키가 **없을 때**가 함정이다.

```java
@Bean String endpoint(@Value("${app.endpoint}") String endpoint) { return endpoint; }   // app.endpoint 는 어디에도 없다
// StrictConfig: 위에 @Bean static PropertySourcesPlaceholderConfigurer placeholders() 를 더한 것
```

```text
===== 명령: java e5.E5Environment 2>/dev/null (뒤 절반) =====
기본값 없는 ${app.endpoint}  : 떴다 — 주입된 값 = ${app.endpoint}
설정기를 등록한 뒤           : BeanCreationException ← PlaceholderResolutionException
  Could not resolve placeholder 'app.endpoint' in value "${app.endpoint}"
```

- Spring Framework 만 쓰면 풀리지 않은 `${…}` 가 **글자 그대로 주입되고 기동은 성공한다**. 문서: "A default lenient embedded value resolver is provided by Spring. It will try to resolve the property value and if it cannot be resolved, the property name (for example ${catalog.name}) will be injected as the value"(「Using @Value」). 엄격하게 하려면 `PropertySourcesPlaceholderConfigurer` 를 빈으로 등록한다. 그러면 "Spring initialization failure if any ${} placeholder could not be resolved" 다. `@Bean` 메서드는 `static` 이어야 한다((7)절 끝).
- Spring Boot 는 이 설정기를 기본으로 등록한다 — "Spring Boot configures by default a PropertySourcesPlaceholderConfigurer bean"(같은 문서). Boot 에서 빠진 키가 기동 실패로 보이는 까닭이다. 4.2.1 에서 이것을 등록하는 것은 자동 설정(`PropertyPlaceholderAutoConfiguration`)이라서, `SpringApplication` 으로 띄워도 자동 설정을 켜지 않으면 글자 그대로 들어갔고 켜면 기동이 실패했다(돌려 확인).
- 받는 타입이 `int` 면 느슨한 쪽에서도 기동이 실패한다. 다만 오류가 `NumberFormatException: For input string: "${server.port}"` 라서 "키가 없다"가 아니라 "숫자가 아니다"로 읽힌다(돌려 확인).

### (6) `@Profile` — 이름 하나로 정의 여럿을 넣고 뺀다

```java
@Bean @Profile("default") Store fallbackStore() { return new Store("fallback"); }
@Bean @Profile("dev")     Store memoryStore()   { return new Store("memory"); }
@Bean @Profile("prod")    Store databaseStore() { return new Store("database"); }
@Bean @Profile("!prod")   DebugPanel debugPanel() { return new DebugPanel(); }
```

```text
===== 명령: java [-Dspring.profiles.active=…] e6.E6Profile 2>/dev/null  (다섯 번 돌려 한 줄씩 줄였다) =====
(없음)       active=[]           Store 빈: {fallbackStore}               DebugPanel: 있음
dev          active=[dev]        Store 빈: {memoryStore}                 DebugPanel: 있음
prod         active=[prod]       Store 빈: {databaseStore}               DebugPanel: 없음
dev,prod     active=[dev, prod]  Store 빈: {memoryStore, databaseStore}  DebugPanel: 없음
stage        active=[stage]      Store 빈: {}                            DebugPanel: 있음
```

- 프로필은 "a named, logical group of bean definitions to be registered with the container only if the given profile is active" 다(「Environment Abstraction」). 켜지지 않은 프로필의 정의는 **등록되지 않는다**. 만들어졌다가 버려지는 것이 아니다. 켜는 법은 `spring.profiles.active` 프로퍼티(시스템 프로퍼티 · 환경 변수)나 `setActiveProfiles()` 다. 쉼표로 여럿을 켤 수 있다.
- 아무것도 켜지 않으면 이름이 `default` 인 프로필이 켜진 것으로 친다. **하나라도 켜면 `default` 는 빠진다** — "If any profile is enabled, the default profile does not apply". 다섯째 줄이 그 결과다. `stage` 를 켰더니 `default` 의 빈이 빠지고 `stage` 용 빈은 없어서 `Store` 가 하나도 없다. 이 실행은 오류 없이 떴다(`Store` 를 받는 빈이 없어서다. 있었다면 기동이 실패한다).
- 넷째 줄은 둘을 함께 켠 경우다. `Store` 가 둘이 되어 (4)절의 문제가 된다.
- `!prod` 는 "prod 가 켜지지 않았을 때"다. 식으로 `&` · `|` 도 쓴다(`"live & seoul"`). 배열로 여럿을 적으면 **하나만 맞아도** 등록된다 — `@Profile({"p1", "!p2"})` 는 "if profile 'p1' is active or if profile 'p2' is not active" 다.
- 클래스에 붙이면 그 클래스의 `@Bean` 과 `@Import` 가 함께 빠진다(`@Profile` 의 Javadoc).

### (7) ★ `@Conditional` — 정의를 등록하기 직전에 묻고, 빈은 아직 하나도 없다

```java
class OnCacheEnabled implements Condition {
    @Override public boolean matches(ConditionContext context, AnnotatedTypeMetadata metadata) {
        boolean enabled = "true".equals(context.getEnvironment().getProperty("feature.cache"));
        System.out.println("  조건 평가: feature.cache=true 인가 → " + enabled);
        return enabled;
    }
}
@Configuration(proxyBeanMethods = false) @Conditional(OnCacheEnabled.class) @Import(Warmer.class)
class CacheConfig { @Bean Cache cache() { return new Cache("redis"); } }

@Configuration(proxyBeanMethods = false) @Import(CacheConfig.class)
class AppConfig { @Bean Mailer mailer() { return new Mailer(); } }
```

```text
===== 명령: java e7.E7Conditional 2>/dev/null =====
-- 컨텍스트를 만든다
  조건 평가: feature.cache=true 인가 → false
  생성: Mailer
-- 떴다
  CacheConfig 빈 정의: 없음
  Cache       빈 정의: 없음
  Warmer      빈 정의: 없음
  Mailer      빈 정의: 있음
```

- `@Profile` 은 `@Conditional` 로 만든 것이다. 문서: "The @Profile annotation is actually implemented by using a much more flexible annotation called @Conditional". `Condition` 의 `matches` 가 `false` 를 돌려주면 그 정의는 등록되지 않는다.
- 클래스에 붙이면 **그 클래스에 딸린 것이 통째로 빠진다**. Javadoc: "all of the @Bean methods, @Import annotations, and @ComponentScan annotations associated with that class will be subject to the conditions". 첫 실행에서 `CacheConfig` · `Cache` · `Warmer` 가 모두 없다.
- 조건은 **어떤 빈도 만들어지기 전에** 평가된다. 출력에서 "조건 평가"가 모든 "생성"보다 앞이다. Javadoc: "Conditions are checked immediately before the bean definition is due to be registered".
- 그래서 조건 안에서는 빈을 꺼내 쓸 수 없다 — "Conditions must … take care to never interact with bean instances". 볼 수 있는 것은 `ConditionContext` 가 주는 `Environment`(프로퍼티 · 프로필) · 클래스 로더 · **지금까지 등록된 정의**다.
- `-Dfeature.cache=true` 를 주면 넷이 모두 등록되고 "조건 평가" 줄이 두 번 찍혔다(돌려 확인). 두 번인 것은 이 판의 구현이다. 단계를 가리지 않는 조건은 `@Import` 로 들어온 설정 클래스를 읽을 때와 그 정의를 등록할 때 한 번씩 불린다. 들어온 길에 따라 횟수도 다르다 — 조건을 단 설정 클래스를 컨텍스트에 직접 넘기면 세 번, `@Bean` 메서드에 단 조건은 한 번이었다(돌려 확인). `matches` 에 부작용을 두지 않는다.

"지금까지 등록된 정의"를 보는 조건은 **차례를 탄다**.

```java
class OnNoCodecYet implements Condition {      // customCodec 이라는 정의가 아직 없으면 맞는다
    public boolean matches(ConditionContext context, AnnotatedTypeMetadata metadata) {
        return !context.getRegistry().containsBeanDefinition("customCodec");
    }
}
@Configuration(proxyBeanMethods = false) class DefaultsConfig { @Bean @Conditional(OnNoCodecYet.class) Codec defaultCodec() { … } }
@Configuration(proxyBeanMethods = false) class CustomConfig   { @Bean Codec customCodec() { … } }
```

```text
===== 명령: java e7.E7Order 2>/dev/null =====
-- register(CustomConfig, DefaultsConfig)
  조건 평가: customCodec 정의가 이미 있나 → true
  Codec 빈: [customCodec]
-- register(DefaultsConfig, CustomConfig)
  조건 평가: customCodec 정의가 이미 있나 → false
  Codec 빈: [defaultCodec, customCodec]
```

- 둘째 실행에서 `DefaultsConfig` 가 먼저 읽혔다. 그때 `customCodec` 은 아직 등록되지 않았으므로 조건이 맞았고, 뒤이어 `customCodec` 도 등록됐다. "없으면 기본값"이 "둘 다 있음"이 됐다.
- 프로필이나 시스템 프로퍼티 · 환경 변수를 보는 조건에는 이 문제가 없다. 설정 클래스를 읽기 전에 이미 정해져 있다. **`@PropertySource` 로 더한 파일의 값은 다르다.** 그 파일은 설정 클래스를 읽는 도중에 더해지므로, 클래스에 붙은 조건이 그 값을 보면 다시 차례를 탄다. 파일을 더하는 설정 클래스를 먼저 `@Import` 하면 조건이 맞았고, 나중에 `@Import` 하면 맞지 않았다(돌려 확인).
- 빈 후처리기 · 빈 팩토리 후처리기를 `@Bean` 으로 내놓을 때 `static` 으로 적는 것도 같은 "때"의 문제다. 설정 클래스의 객체를 만들지 않고 부를 수 있어야 그 클래스가 너무 일찍 만들어지지 않는다. 문서: "Those should usually be declared as static @Bean methods, not triggering the instantiation of their containing configuration class"(「Composing Java-based Configurations」).

### (8) Spring Boot 의 조건 — `@ConditionalOnMissingBean` 은 자동 설정에서만 믿는다

```java
@Configuration(proxyBeanMethods = false)
class DefaultsConfig {
    @Bean @ConditionalOnMissingBean Codec defaultCodec() { return new JsonCodec(); }
    @Bean @ConditionalOnProperty(name = "metrics.enabled") Metrics metrics() { return new Metrics(); }
}
@Configuration(proxyBeanMethods = false) class CustomConfig { @Bean Codec customCodec() { return new MyCodec(); } }
```

```text
===== 명령: java e8.E8Boot 2>/dev/null =====
register(CustomConfig, DefaultsConfig)   Codec 빈: [customCodec] · Metrics: 없음
register(DefaultsConfig, CustomConfig)   Codec 빈: [defaultCodec, customCodec] · Metrics: 없음
register(DefaultsConfig)                 Codec 빈: [defaultCodec] · Metrics: 없음
```

- Boot 는 자주 쓰는 조건을 애너테이션으로 내놓는다 — 클래스가 있나(`@ConditionalOnClass`) · 빈이 있나(`@ConditionalOnBean` · `@ConditionalOnMissingBean`) · 프로퍼티가 맞나(`@ConditionalOnProperty`) 등(Boot 참조 문서 「Condition Annotations」). 내 설정 클래스에도 쓸 수 있다. `@ConditionalOnMissingBean` 을 `@Bean` 메서드에 달면 찾는 타입은 기본으로 그 메서드의 반환 타입이다. (7)절의 손으로 쓴 조건과 같은 것을 보므로 **같은 차례 문제**가 있다(둘째 줄).
- Boot 문서의 말: "these conditions are evaluated based on what has been processed so far. For this reason, we recommend using only @ConditionalOnBean and @ConditionalOnMissingBean annotations on auto-configuration classes (since these are guaranteed to load after any user-defined bean definitions have been added)".
- `@ConditionalOnProperty` 는 기본으로 "any property that exists and is not equal to `false`" 에 맞는다. `-Dmetrics.enabled=true` 로는 `Metrics` 가 생겼고 `=false` 로는 생기지 않았다(돌려 확인). 키가 없으면 맞지 않는다. 없을 때도 맞게 하려면 `matchIfMissing` 을 쓴다.

자동 설정은 그 "나중"을 어떻게 지키는가.

```java
@AutoConfiguration                                     // 이름을 META-INF/spring/…AutoConfiguration.imports 에 적어 둔다
class CodecAutoConfiguration { @Bean @ConditionalOnMissingBean Codec defaultCodec() { return new JsonCodec(); } }

@Configuration(proxyBeanMethods = false) @EnableAutoConfiguration class Starter { }
```

```text
===== 명령: java e9.E9Auto 2>/dev/null =====
register(Starter, CustomConfig)    Codec 빈: [customCodec]
register(CustomConfig, Starter)    Codec 빈: [customCodec]
register(Starter)                  Codec 빈: [defaultCodec]
```

- 이번에는 **차례를 바꿔도 결과가 같다**. 자동 설정을 끌어오는 `AutoConfigurationImportSelector` 가 `DeferredImportSelector` 이기 때문이다. Javadoc: "A variation of ImportSelector that runs after all @Configuration beans have been processed. This type of selector can be particularly useful when the selected imports are @Conditional".
- 자동 설정 클래스는 스캔되는 패키지에 두지 않는다. Boot 문서: "never the target of component scanning". 스캔되면 보통의 설정 클래스로 먼저 읽힌다. 그 경우와 반환 타입을 좁게 적었을 때의 함정, 어떤 조건이 왜 맞았는지 보는 `--debug` 보고서는 [`cs/software-design/36`](../../../cs/software-design/36-extension-points-and-plugins/2-summary.md) 3절과 실험 B 에 있다. 여기서는 다시 돌리지 않는다.

## 문법 — 형태와 규칙

| 하려는 일 | 쓰는 것 | 규칙 |
|---|---|---|
| 내 클래스를 빈으로 | `@Component` + `@ComponentScan` | 스캔하는 패키지 아래에 있어야 한다. 이름은 클래스 이름의 첫 글자를 소문자로 |
| 남의 클래스를 빈으로 | `@Configuration` 안의 `@Bean` 메서드 | 이름은 메서드 이름. 다른 빈은 **인자로** 받는다 |
| 프록시 없는 설정 클래스 | `@Configuration(proxyBeanMethods = false)` | `@Bean` 메서드끼리 부르지 않는다. `final` 이어도 된다 |
| 같은 타입에서 고르기 | `@Primary`(주는 쪽) · `@Qualifier("이름")`(받는 쪽) · `@Fallback` | `@Primary` · `@Fallback` 은 하나만 받는 자리에만 듣는다. `@Qualifier` 는 목록으로 받을 때도 거른다 |
| 값을 밖에서 받기 | `@Value("${키:기본값}")` · `Environment.getProperty` | 기본값이 없고 키도 없으면 Framework 만으로는 글자 그대로 들어간다 |
| 환경에 따라 넣고 빼기 | `@Profile("dev")` · `"!prod"` · `"a & b"` | 하나라도 켜면 `default` 는 빠진다 |
| 조건에 따라 넣고 빼기 | `@Conditional(내Condition.class)` | `matches` 는 빈을 만들기 전에 불린다. 빈을 건드리지 않는다 |
| "없으면 기본값" | `@ConditionalOnMissingBean`(Boot) | 자동 설정 클래스에서만 |

## 어디서 틀리나

### 1. ★ `proxyBeanMethods = false` 인 설정에서 `@Bean` 메서드를 직접 부른다

- 보이는 것: 오류는 없다. 하나여야 할 객체가 부른 수만큼 생긴다((2)절의 `repo#2` · `repo#3`). 커넥션 풀이라면 풀이 여럿이고, 그 객체들은 컨테이너가 모르므로 01번의 콜백도 받지 못한다.
- 고치는 법: 인자로 받는다.

### 2. ★ 내 설정 클래스에 `@ConditionalOnMissingBean` 을 달고 "없으면 기본값"이라 여긴다

- 보이는 것: 설정 클래스가 읽히는 차례에 따라 빈이 하나이기도 둘이기도 하다((8)절). 스캔으로 읽히면 차례를 내가 정하지 못한다.
- 고치는 법: 자동 설정으로 옮기거나, 조건을 프로필이나 실행 때 준 프로퍼티로 바꾸거나, 기본 쪽에 `@Fallback` 을 달아 고르는 때를 주입 때로 미룬다.

### 3. 같은 이름의 `@Bean` 이 두 설정 클래스에 있다

- Framework 만으로는 오류 없이 하나가 사라지고 어느 쪽이 남는지는 등록 차례다((3)절). 덮어쓰기를 끄고(Boot 는 꺼 둔다) 이름을 달리해 (4)절의 표시로 고른다.

### 4. ★ 기본값 없는 `${…}` 가 빠졌는데 기동이 성공한다

- 주소 자리에 `${app.endpoint}` 라는 글자가 들어가 첫 호출에서 엉뚱한 오류가 난다((5)절). `PropertySourcesPlaceholderConfigurer` 를 등록한다. Boot 에서는 이미 엄격하다.

### 5. 프로필을 하나 켰더니 `default` 의 빈이 사라진다

- 새 프로필 이름으로 띄우자 "빈이 없다"로 기동이 실패하거나 조용히 기능이 빠진다((6)절의 `stage`). 기본 정의를 `@Profile("default")` 가 아니라 `@Profile("!prod")` 처럼 "무엇이 아닐 때"로 적거나, 프로필 없이 두고 특별한 쪽에만 조건을 단다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| `@Configuration` 의 `@Bean` 메서드를 직접 불러도 싱글턴은 하나다. `proxyBeanMethods = false` 면 부를 때마다 새로 만든다 | 문서의 보장 | 「Using the @Configuration annotation」 · 「Basic Concepts」 |
| `@Import` 로 넣은 보통 클래스의 이름은 기본으로 패키지까지 붙는다 | 문서의 보장 | `ConfigurationClassPostProcessor` 의 Javadoc(`IMPORT_BEAN_NAME_GENERATOR` · `setBeanNameGenerator`) |
| 같은 이름이면 나중에 읽힌 설정 클래스의 정의가 남는다 | 문서의 보장 | `AnnotationConfigApplicationContext` 의 Javadoc |
| 덮어쓸 때의 로그 | **문서와 구현이 다르다** | 문서는 기본값에서 INFO. 이 판은 플래그를 뚜렷이 줬을 때만 INFO(`DefaultListableBeanFactory.logBeanDefinitionOverriding`) |
| 시스템 프로퍼티가 환경 변수보다 앞선다 · 풀리지 않은 `${…}` 는 글자 그대로 주입된다 | 문서의 보장 | 「PropertySource Abstraction」 · 「Using @Value」 |
| `@PropertySource` 의 파일은 기본 소스 둘의 뒤에 놓인다 | 구현(이 판) | `PropertySourceProcessor.addPropertySource` + (5)절의 차례 |
| 프로필을 하나라도 켜면 `default` 는 적용되지 않는다 · 조건은 정의를 등록하기 직전에 평가되고 빈을 건드리지 않는다 | 문서의 보장 | 「Default Profile」 · `Condition` 의 Javadoc |
| `@Import` 로 들어온 설정 클래스에 붙은 조건이 맞으면 두 번 평가된다 | 구현(이 판) | `ConditionEvaluator.shouldSkip` 과 그것을 부르는 자리 + (7)절 |
| 자동 설정은 내 정의가 모두 등록된 뒤에 읽힌다 | 문서의 보장 | Boot 「Bean Conditions」 · `DeferredImportSelector` 의 Javadoc |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 쓰지 않는다 |
|---|---|---|
| 남의 클래스 · 만드는 데 값이 필요한 객체 | `@Bean` | 상속해서 `@Component` 달기 |
| 개발 · 운영의 값 차이 | 프로퍼티(같은 빈, 다른 값) | 값마다 프로필을 나눈 빈 |
| 개발 · 운영에서 구현 자체가 다름 | `@Profile` | 코드 안의 `if (운영)` |
| 기능을 켜고 끄기 | 실행 때 준 프로퍼티를 보는 조건 | "다른 빈이 있나"를 보는 조건(자동 설정이 아니라면) |
| 라이브러리가 내놓는 기본 빈 | 자동 설정 + `@ConditionalOnMissingBean` | 스캔되는 패키지의 설정 클래스 |

## 핵심 문장

- 빈 정의는 스캔 · `@Bean` · `@Import` 로 들어오고, 조건과 프로필은 **정의를 등록할지**를 정한다. 그때 빈은 아직 하나도 없다. `@Configuration` 은 `@Bean` 메서드 호출을 가로채 싱글턴을 지킨다. `proxyBeanMethods = false` 에서는 그냥 호출이므로 다른 빈은 인자로 받는다.
- 같은 이름은 덮어쓰기(나중 것이 남는다), 같은 타입은 모호함(하나만 받는 자리에서 기동 실패)이다. 앞은 끄고, 뒤는 `@Primary` · `@Qualifier` · `@Fallback` 으로 고른다.
- 프로퍼티는 소스를 차례로 찾아 처음 것을 쓴다. 실행 때 준 값이 파일을 이긴다. Framework 만으로는 풀리지 않은 `${…}` 가 글자 그대로 들어간다.
- 프로필을 하나라도 켜면 `default` 는 빠진다.
- "다른 빈이 없으면"이라는 조건은 읽히는 차례를 탄다. 자동 설정은 맨 나중에 읽히므로 거기서만 믿는다.

## 관련 자료

- [`../README.md`](../README.md) — Spring 주제 목록(이 주제는 02번) · [01번 빈의 수명과 범위](../01-bean-lifecycle-and-scopes/2-summary.md)
- [`cs/software-design/36`](../../../cs/software-design/36-extension-points-and-plugins/2-summary.md) — 자동 설정이 물러나는 경우와 충돌하는 경우 · [`48`](../../../cs/software-design/48-configuration-and-12factor/2-summary.md) — 설정을 코드 밖에 두는 까닭, Boot 의 소스 우선순위, `@ConfigurationProperties`
- [`opensource/spring-framework` 의 컨테이너 refresh](../../../opensource/spring-framework/architecture/container-refresh/README.md) — 설정 클래스를 읽고 정의를 등록하는 길을 소스로 · [Environment 와 프로퍼티](../../../opensource/spring-framework/architecture/resource-environment/README.md) · [`history/spring`](../../../history/spring/README.md) — Java Config · `@Profile`(3.x) · `@Conditional`(4.0)이 들어온 때 · [`issue/java/spring/framework-default-contracts`](../../../issue/java/spring/framework-default-contracts/2-summary.md) — 같은 타입의 빈을 더했다가 깨진 사례
- Spring Framework 참조 문서(7.1.1) — [Basic Concepts: @Bean and @Configuration](https://docs.spring.io/spring-framework/reference/core/beans/java/basic-concepts.html) · [Using the @Configuration annotation](https://docs.spring.io/spring-framework/reference/core/beans/java/configuration-annotation.html) · [Using the @Bean Annotation](https://docs.spring.io/spring-framework/reference/core/beans/java/bean-annotation.html) · [Composing Java-based Configurations](https://docs.spring.io/spring-framework/reference/core/beans/java/composing-configuration-classes.html) · [Classpath Scanning](https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html) · [Bean Overview(Overriding Beans)](https://docs.spring.io/spring-framework/reference/core/beans/definition.html) · [Environment Abstraction](https://docs.spring.io/spring-framework/reference/core/beans/environment.html) · [@Primary or @Fallback](https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/autowired-primary.html) · [Qualifiers](https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/autowired-qualifiers.html) · [Using @Value](https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/value-annotations.html)
- Javadoc — [`AnnotationConfigApplicationContext`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/AnnotationConfigApplicationContext.html) · [`ConfigurationClassPostProcessor`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/ConfigurationClassPostProcessor.html) · [`@Conditional`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Conditional.html) · [`Condition`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Condition.html) · [`@Configuration`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Configuration.html) · [`@Profile`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Profile.html) · [`@PropertySource`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/PropertySource.html) · [`@Fallback`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Fallback.html) · [`DeferredImportSelector`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/DeferredImportSelector.html)
- 소스(태그 `v7.1.1`) — [`ConditionEvaluator`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-context/src/main/java/org/springframework/context/annotation/ConditionEvaluator.java) · [`ConfigurationClassPostProcessor`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-context/src/main/java/org/springframework/context/annotation/ConfigurationClassPostProcessor.java) · [`DefaultListableBeanFactory`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-beans/src/main/java/org/springframework/beans/factory/support/DefaultListableBeanFactory.java) · [`PropertySourceProcessor`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-core/src/main/java/org/springframework/core/io/support/PropertySourceProcessor.java)
- Spring Boot(태그 `v4.2.1`) — 참조 문서 원본 [`developing-auto-configuration.adoc`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/src/docs/antora/modules/reference/pages/features/developing-auto-configuration.adoc)(Condition Annotations) · [`AutoConfigurationImportSelector`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/core/spring-boot-autoconfigure/src/main/java/org/springframework/boot/autoconfigure/AutoConfigurationImportSelector.java)

## 용어 풀이

- **설정 클래스** — `@Configuration` 을 단 클래스. 빈 정의의 출처이고 그 자신도 빈이다.
- **라이트 모드(lite mode)** — `@Bean` 메서드가 프록시 없이 보통의 공장 메서드로만 쓰이는 방식. `proxyBeanMethods = false` 이거나 `@Configuration` 이 아닌 클래스에 둔 경우다.
- **`Environment`** — 켜진 프로필과 프로퍼티를 알려 주는 컨테이너의 창구.
- **프로퍼티 소스(property source)** — 키와 값의 묶음 하나(시스템 프로퍼티 · 환경 변수 · 파일). `Environment` 가 여럿을 차례로 찾는다.
- **플레이스홀더** — `${키}` 꼴의 자리 표시. 프로퍼티 값으로 바뀐다.
- **자동 설정(auto-configuration)** — Spring Boot 가 클래스패스와 조건을 보고 기본 빈을 등록하는 설정 클래스. 내 설정이 다 읽힌 뒤에 읽힌다.

## 더 들어가면

- 단계를 골라 평가받으려는 조건은 `ConfigurationCondition` 을 구현한다. Javadoc 은 "a condition that checks if a bean has already been registered might choose to only be evaluated during the REGISTER_BEAN" 이라고 쓰임을 든다. Boot 의 `OnBeanCondition` 이 그렇게 한다(4.2.1 의 소스).
- 바깥 클래스에 붙은 `@Conditional` 은 안쪽 `@Configuration` 클래스가 스캔으로 따로 발견되면 적용되지 않는다. 문서는 그 경우 안쪽 클래스에 조건을 다시 적으라고 한다(「Composing Java-based Configurations」. 돌리지 않음).
- 이름이 같은 `@Bean` 메서드를 한 클래스 안에 인자만 달리해 둘 두면 `@Profile` 로 그 가운데 하나를 고를 수 없다. 문서는 메서드 이름을 달리하고 `@Bean("같은이름")` 으로 맞추라고 적는다(「Environment Abstraction」. 돌리지 않음).

## 실행 환경

**기준 소스** — Spring Framework 참조 문서 7.1.1(쪽의 `version` 이 7.1.1 인 것을 확인했다)의 위 「관련 자료」 열 쪽, Javadoc 7.1.1 의 `@Conditional` · `Condition` · `ConfigurationCondition` · `@Configuration` · `@Profile` · `@PropertySource` · `@Fallback` · `@ComponentScan` · `DeferredImportSelector` · `AnnotationConfigApplicationContext` · `ConfigurationClassPostProcessor`, 태그 `v7.1.1` 의 소스 파일 다섯(`ConditionEvaluator` · `ConfigurationClassPostProcessor` · `ConfigurationClassBeanDefinitionReader` · `DefaultListableBeanFactory` · `PropertySourceProcessor`), Spring Boot 태그 `v4.2.1` 의 참조 문서 원본 `developing-auto-configuration.adoc` 와 소스 다섯(`SpringApplication` · `ApplicationProperties` · `AutoConfigurationImportSelector` · `OnBeanCondition` · `PropertyPlaceholderAutoConfiguration`).\
**실행 검증** — 출력은 전부 「이 판」에서 실제로 돌려 받은 것이다. Boot 문서의 인용은 원본의 `javadoc:…[format=annotation]` 매크로를 `@이름` 으로 풀어 적었다. 출력의 글자는 고치지 않았다. 다만 (6)절은 다섯 번의 실행을 한 줄씩으로 줄여 표로 모았고(빈의 값 표기 `=Store[kind=…]` 와 `default=[default]` 칸을 뺐다), (3)절의 셋째 · 넷째 실행은 표준 오류의 로그를 따로 보고 글로 적었다. 소스는 그 절이 쓰는 줄만 옮겼다. "돌려 확인"이라 적은 것은 출력을 싣지 않고 결과만 적은 실행이다. "돌리지 않음"이라 적은 것(`@AutoConfiguration` 의 라이트 모드 · 안쪽 설정 클래스의 조건 · 겹친 `@Bean` 메서드의 프로필)은 문서나 소스의 문장만 옮겼다.\
**판** — 구현 층에 넣은 것(「구현 세부사항 대 언어 보장」의 표)은 7.1.1 에서 본 것이다. 다른 판에서는 다시 확인한다.
