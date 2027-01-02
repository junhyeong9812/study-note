# Spring — 쓰는 법 주제 목록

## 이 갈래에서 무엇을 자르는 축

Spring 은 언어가 아니라 Java 위의 프레임워크다. 내 코드를 내가 부르지 않고 컨테이너가 부르므로, **소스에 보이지 않는 차례**를 알아야 쓸 수 있다.
그래서 이 목록은 세 축으로 자른다.

1. **컨테이너가 내 객체에 하는 일** — 언제 만들고, 무엇을 넣고, 무엇으로 감싸고, 언제 치우는가.
2. **요청 하나가 지나는 길** — 어느 단에서 내 메서드가 불리고 트랜잭션은 어디서 열리고 닫히는가.
3. **문서의 약속과 이 판의 구현** — 참조 문서가 적은 것과 소스가 그렇게 하는 것. 층을 밝히지 않은 사실은 쓰지 않는다.

여기는 **쓰는 법**만 다룬다. 왜 그렇게 설계하는가(의존성 주입 · 제어의 역전 · 프록시)는 [`cs/software-design`](../../cs/software-design/) 쪽이고,
기능이 언제 들어왔는가는 [`history/spring`](../../history/spring/), 소스를 따라가는 글은 [`opensource/spring-framework`](../../opensource/spring-framework/) 에 있다.
Java 의 문법(애너테이션 · 리플렉션)은 [`java/syntax`](../java/syntax/) 가 맡는다.

## 주제 목록

주제는 쓰인 차례로 줄이 더해진다.

| # | 주제 | 분류 | 무엇을 인출하게 되나 | 선행 | 기존 주제 | 우선 |
|---|------|------|----------------------|------|-----------|------|
| 01 | [빈의 수명과 범위](01-bean-lifecycle-and-scopes/) | 컨테이너 | 빈 하나가 쓸 수 있게 되기까지의 차례(생성자 → 주입 → `@PostConstruct` → `afterPropertiesSet` → init 메서드 → 프록시)를 적어 생성자 안에서 필드 주입이 `null` 인 까닭과 초기화 콜백에 프록시의 기능이 걸리지 않는 까닭을 설명하고, 싱글턴을 기동 때 만드는 기본값이 설정 오류를 언제 드러내는지와 `@Lazy` 가 통하지 않는 자리를 말하며, 소멸 콜백이 쓰는 쪽부터 돌고 `close` 가 불려야 돈다는 것 · `@Bean` 이 `close()` 를 찾아 부르는 것과 끄는 법을 대고, 프로토타입에는 소멸 콜백이 없고 싱글턴에 주입하면 하나뿐이라는 것을 `ObjectProvider` · `@Lookup` · 범위 프록시로 고치며 프로토타입에 건 범위 프록시가 호출마다 새 객체를 만드는 것을 예측할 수 있다 | Java 16 · Java 58 | [`../../cs/software-design/25-dependency-injection-and-composition-root/`](../../cs/software-design/25-dependency-injection-and-composition-root/) — 수명이 다른 객체를 붙잡는 문제의 원리(Captive Dependency)와 스레드 범위 실험은 거기, 여기는 콜백과 범위를 쓰는 법. `@PostConstruct` 를 누가 부르는가는 [`../../cs/software-design/32-inversion-of-control-and-framework-flow/`](../../cs/software-design/32-inversion-of-control-and-framework-flow/), 소스의 차례는 [`../../opensource/spring-framework/architecture/bean-creation/`](../../opensource/spring-framework/architecture/bean-creation/). 초기화 뒤에 입히는 프록시는 03번 | B |
| 02 | [설정과 조건부 빈](02-configuration-and-conditional-beans/) | 컨테이너 | 빈 정의가 들어오는 세 길(스캔 · `@Bean` · `@Import`)과 길마다의 이름 규칙을 적어 스캔 범위 밖의 `@Component` 가 빈이 아닌 까닭을 설명하고, `@Configuration` 이 `@Bean` 메서드 호출을 가로채 싱글턴을 지키는 것과 `proxyBeanMethods = false` 에서 같은 호출이 객체를 여럿 만드는 것을 예측해 인자로 받게 고치며, 같은 이름은 덮어쓰기(나중 것이 남는다) · 같은 타입은 모호함이라는 것을 나눠 `@Primary` · `@Qualifier` · `@Fallback` 으로 고르고, 프로퍼티 소스의 차례와 풀리지 않은 `${…}` 가 Framework 만으로는 글자 그대로 주입되는 것 · 프로필을 하나라도 켜면 `default` 가 빠지는 것을 대며, 조건이 빈을 만들기 전에 평가되고 "다른 빈이 없으면"이라는 조건이 읽히는 차례를 타는 까닭과 자동 설정에서만 믿을 수 있는 까닭을 말할 수 있다 | Spring 01 · Java 16 | [`../../cs/software-design/36-extension-points-and-plugins/`](../../cs/software-design/36-extension-points-and-plugins/) — 자동 설정이 조건으로 물러나는 원리와 반환 타입의 함정 · `--debug` 보고서는 거기, 여기는 그 밑의 `@Conditional` 과 평가되는 때. 설정을 코드 밖에 두는 까닭과 Boot 의 소스 우선순위 · `@ConfigurationProperties` 는 [`../../cs/software-design/48-configuration-and-12factor/`](../../cs/software-design/48-configuration-and-12factor/), 소스의 길은 [`../../opensource/spring-framework/architecture/container-refresh/`](../../opensource/spring-framework/architecture/container-refresh/). 설정 클래스를 감싸는 프록시가 만들어지는 법은 03번 | B |
| 03 | [프록시 기반 AOP 와 자기 호출](03-proxy-based-aop-and-self-invocation/) | 컨테이너 | `@Aspect` 만으로는 빈이 아니고 `@EnableAspectJAutoProxy` 가 포인트컷에 맞는 메서드를 가진 빈만 프록시로 바꾼다는 것을 적어 같은 프록시의 메서드라도 맞는 것에만 어드바이스가 도는 까닭을 설명하고, `execution` 이 선언을 · `args` 가 넘어온 값을 본다는 것으로 포인트컷이 맞는 호출을 예측하며 잘못 적은 식이 오류 없이 "맞지 않음"이 되는 것을 대고, 한 애스펙트 안에서 `@Around` 가 가장 바깥이고 `@After` 가 `@AfterReturning` · `@AfterThrowing` 보다 나중인 차례와 `void` 로 적은 `@Around` 가 돌려줄 값을 잃는 것을 말하며, 같은 객체 안에서 부른 호출에는 `@Async` · `@Cacheable` 도 걸리지 않는다는 것을 예측해 빈을 나누기 · 자기 주입 · `AopContext.currentProxy()` 차례로 고치고, 자기 초기화 콜백 · 안에서 만든 메서드 참조 · 필드가 프록시 밖이라는 것과 JDK 프록시가 구현 클래스 타입이 아니라서 주입이 깨지는 경우(Framework 와 Boot 의 기본값 차이 · `@Proxyable`)를 댈 수 있다 | Spring 01 · Java 58 | [`../../cs/software-design/33-aop-and-proxies/`](../../cs/software-design/33-aop-and-proxies/) — 프록시가 자기 호출을 놓치는 원리와 두 종류의 구조 · `final` 의 한계 · 애스펙트 사이의 차례는 거기, 여기는 애스펙트를 적는 법과 고치는 길을 돌린 결과. 자기 호출로 트랜잭션이 빠지는 경우는 [`../../cs/database/24-transaction-boundaries-in-app-code/`](../../cs/database/24-transaction-boundaries-in-app-code/), 소스의 길은 [`../../opensource/spring-framework/architecture/aop-proxy/`](../../opensource/spring-framework/architecture/aop-proxy/). `@Transactional` 을 쓰는 법은 05번 | B |

## 이 갈래의 파일 꼴

- 주제 폴더는 `NN-<주제>/` 이고 `1-question.md` · `2-summary.md` · `3-answer.md` · `4-study.md` · `metadata.md` 를 둔다. 다른 언어 갈래와 달리 `syntax/` 단을 두지 않는다. 정리 글의 절 골격은 [`../go/syntax/`](../go/syntax/) 와 [`../shell/syntax/`](../shell/syntax/) 의 것을 따른다(세 층 · 이 판 · 동작 방식 · 문법 · 어디서 틀리나 · 구현 대 보장 …). 세 층의 이름은 「문서의 보장 / 구현(이 판) / 이 PC의 관찰」이다.
- 질문 글은 `## 질문` 아래 **번호 줄 하나에 질문 하나**(`1. (유형) …`)로 적고, 그 질문이 쓰는 소스는 그 질문의 몸 안에 코드 블록으로 둔다. 사이트의 퀴즈가 질문을 하나씩 보여 주기 때문이다. 정답 글은 `### N. …` 머리로 번호를 맞춘다.
- 출력은 실제로 돌려 받은 것만 싣고, Spring 과 JDK 의 판을 「이 판」 절에 적는다.
