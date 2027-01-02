# spring/02 — 설정과 조건부 빈 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 소스는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) 아래 두 파일로 `new AnnotationConfigApplicationContext(ShopConfig.class)` 를 만든다. 컨테이너에 등록되는 빈의 이름을 모두 적어라(Spring 이 스스로 넣는 내부 빈은 뺀다). `Report` 는 빈이 되는가? 이름마다 그 이름이 어디서 왔는지 말하라.

```java
// 파일 q1/Q1Register.java
package q1;

@Component class PaymentService { }
@Component("ledger") class LedgerService { }
class Notifier { }
class Clock { }
class Pool { }

@Configuration
@ComponentScan
@Import(Notifier.class)
class ShopConfig {
    @Bean Clock utcClock() { return new Clock(); }
    @Bean(name = "pool") Pool connectionPool() { return new Pool(); }
}

// 파일 q1other/Report.java
package q1other;

@Component public class Report { }
```

2. (예측) ★ 아래 두 설정 클래스는 첫 줄의 애너테이션만 다르다. 저마다 따로 컨텍스트를 만들면 `Ledger` 의 생성자는 각각 몇 번 불리는가? `billing` 과 `refund` 는 같은 `Ledger` 를 쓰는가? 둘이 다른 까닭을 설명하고, `SecondConfig` 를 애너테이션은 그대로 둔 채 고쳐라.

```java
class Ledger { }
class Billing { final Ledger ledger; Billing(Ledger ledger) { this.ledger = ledger; } }
class Refund { final Ledger ledger; Refund(Ledger ledger) { this.ledger = ledger; } }

@Configuration
class FirstConfig {
    @Bean Ledger ledger() { return new Ledger(); }
    @Bean Billing billing() { return new Billing(ledger()); }
    @Bean Refund refund() { return new Refund(ledger()); }
}

@Configuration(proxyBeanMethods = false)
class SecondConfig {
    @Bean Ledger ledger() { return new Ledger(); }
    @Bean Billing billing() { return new Billing(ledger()); }
    @Bean Refund refund() { return new Refund(ledger()); }
}
```

3. (왜) 아래 두 설정 클래스를 Spring Boot 없이 `AnnotationConfigApplicationContext` 에 등록한다. (가) `register(CommonConfig.class, BatchConfig.class)` (나) `register(BatchConfig.class, CommonConfig.class)` (다) (가)와 같되 그 앞에 `setAllowBeanDefinitionOverriding(false)` 를 부른다. 셋 각각에서 기동은 성공하는가, `Timeout` 빈은 몇 개이고 값은 얼마인가? (가)와 (나)의 결과가 운영에서 왜 위험한지 말하라.

```java
record Timeout(int millis) { }

@Configuration(proxyBeanMethods = false)
class CommonConfig { @Bean Timeout timeout() { return new Timeout(3000); } }

@Configuration(proxyBeanMethods = false)
class BatchConfig { @Bean Timeout timeout() { return new Timeout(60000); } }
```

4. (예측) 아래 네 설정 클래스로 저마다 컨텍스트를 만든다. 넷 각각에서 기동은 성공하는가? 성공하면 `checkout` 이 받은 `Gateway` 는 `card` 인가 `bank` 인가? 넷 가운데 표시를 **주는 쪽**에 단 것과 **받는 쪽**에 단 것을 나눠 말하라.

```java
interface Gateway { }
record Card() implements Gateway { }
record Bank() implements Gateway { }
record Checkout(Gateway gateway) { }

@Configuration(proxyBeanMethods = false)
class ConfigA {
    @Bean Gateway card() { return new Card(); }
    @Bean Gateway bank() { return new Bank(); }
    @Bean Checkout checkout(Gateway gateway) { return new Checkout(gateway); }
}
@Configuration(proxyBeanMethods = false)
class ConfigB {
    @Bean @Primary Gateway card() { return new Card(); }
    @Bean Gateway bank() { return new Bank(); }
    @Bean Checkout checkout(Gateway gateway) { return new Checkout(gateway); }
}
@Configuration(proxyBeanMethods = false)
class ConfigC {
    @Bean @Primary Gateway card() { return new Card(); }
    @Bean Gateway bank() { return new Bank(); }
    @Bean Checkout checkout(@Qualifier("bank") Gateway gateway) { return new Checkout(gateway); }
}
@Configuration(proxyBeanMethods = false)
class ConfigD {
    @Bean Gateway card() { return new Card(); }
    @Bean @Fallback Gateway bank() { return new Bank(); }
    @Bean Checkout checkout(Gateway gateway) { return new Checkout(gateway); }
}
```

5. (예측) ★ 아래 설정을 Spring Boot 없이, 다른 빈을 더하지 않고 띄운다. 클래스패스의 `shop.properties` 에는 두 줄만 있다. 첫 실행은 `java q5.Q5Value`, 둘째 실행은 `java -Dshop.timeout=700 -Dshop.retries=1 q5.Q5Value` 다. 두 실행에서 `Settings` 의 네 칸은 각각 무엇인가? 기동이 실패하는 실행이 있는가? 같은 설정을 Spring Boot 로 띄우면 무엇이 달라지고 그 까닭은 무엇인가?

```java
// q5/shop.properties
//   shop.region=seoul
//   shop.timeout=2000

record Settings(String region, int timeout, int retries, String token) { }

@Configuration(proxyBeanMethods = false)
@PropertySource("classpath:q5/shop.properties")
class ShopConfig {
    @Bean Settings settings(@Value("${shop.region}") String region,
                            @Value("${shop.timeout}") int timeout,
                            @Value("${shop.retries:5}") int retries,
                            @Value("${shop.token}") String token) {
        return new Settings(region, timeout, retries, token);
    }
}
```

6. (예측) 아래 설정으로 컨텍스트를 네 번 만든다 — ① 프로필을 주지 않는다 ② `-Dspring.profiles.active=test` ③ `-Dspring.profiles.active=live` ④ `-Dspring.profiles.active=qa`. 실행마다 `Mailer` 타입의 빈은 어느 것이 등록되고 `Seeder` 는 등록되는가? ④ 의 결과가 그렇게 되는 규칙을 말하고, 그 함정을 피하게 `consoleMailer` 의 조건을 고쳐라.

```java
record Mailer(String kind) { }
record Seeder() { }

@Configuration(proxyBeanMethods = false)
class MailConfig {
    @Bean @Profile("default") Mailer consoleMailer() { return new Mailer("console"); }
    @Bean @Profile("test") Mailer fakeMailer() { return new Mailer("fake"); }
    @Bean @Profile("live") Mailer smtpMailer() { return new Mailer("smtp"); }
    @Bean @Profile("!live") Seeder seeder() { return new Seeder(); }
}
```

7. (왜) ★ 아래 설정으로 `new AnnotationConfigApplicationContext(MainConfig.class)` 를 만든다. `search.url` 프로퍼티를 주지 않았을 때 찍히는 줄을 차례대로 적고, `SearchConfig` · `Index` · `Crawler` · `Api` 가운데 빈으로 등록되는 것을 말하라. `matches` 줄은 `new …` 줄들보다 앞인가 뒤인가? 그 차례 때문에 `Condition` 안에서 하면 안 되는 일은 무엇인가?

```java
class Index { Index() { System.out.println("new Index"); } }
class Crawler { Crawler() { System.out.println("new Crawler"); } }
class Api { Api() { System.out.println("new Api"); } }

class OnSearch implements Condition {
    @Override public boolean matches(ConditionContext context, AnnotatedTypeMetadata metadata) {
        System.out.println("matches");
        return context.getEnvironment().containsProperty("search.url");
    }
}

@Configuration(proxyBeanMethods = false)
@Conditional(OnSearch.class)
@Import(Crawler.class)
class SearchConfig {
    @Bean Index index() { return new Index(); }
}

@Configuration(proxyBeanMethods = false)
@Import(SearchConfig.class)
class MainConfig {
    @Bean Api api() { return new Api(); }
}
```

8. (경계) 아래 두 설정 클래스는 자동 설정이 아니라 내가 쓴 보통의 설정 클래스다. `@ConditionalOnMissingBean` 은 Spring Boot 의 것이다. (가) `register(TeamConfig.class, LibraryConfig.class)` (나) `register(LibraryConfig.class, TeamConfig.class)` 로 저마다 컨텍스트를 만들면 `Serializer` 타입의 빈은 각각 무엇무엇인가? 둘이 다른 까닭을 조건이 평가되는 때로 설명하라. 같은 애너테이션이 Spring Boot 의 자동 설정 클래스에서는 믿을 만한 까닭은 무엇인가?

```java
interface Serializer { }
record JsonSerializer() implements Serializer { }
record XmlSerializer() implements Serializer { }

@Configuration(proxyBeanMethods = false)
class LibraryConfig {
    @Bean @ConditionalOnMissingBean Serializer jsonSerializer() { return new JsonSerializer(); }
}

@Configuration(proxyBeanMethods = false)
class TeamConfig {
    @Bean Serializer xmlSerializer() { return new XmlSerializer(); }
}
```

9. (경계) 다음 다섯을 「문서의 보장」(참조 문서나 Javadoc 의 문장이 있다)과 「구현(이 판)」(소스가 그렇게 할 뿐이거나 문서와 다르다)으로 나눠라 — ① `@Configuration` 클래스 안에서 `@Bean` 메서드를 직접 불러도 싱글턴 빈은 하나다 ② `@Import` 로 끌어온 설정 클래스에 붙인 조건이 맞으면 `matches` 가 두 번 불린다 ③ 프로필을 하나라도 켜면 `default` 프로필은 적용되지 않는다 ④ 덮어쓰기 플래그를 건드리지 않은 컨텍스트에서 같은 이름의 빈 정의가 덮어써져도 로그가 보이지 않는다 ⑤ Spring Framework 만 쓸 때 풀리지 않은 `${…}` 는 글자 그대로 주입된다.

## 실행 환경

★ **이 주제의 예측은 「무엇이 만들어지나」보다 「무엇이 등록되나」다.** 줄마다 "이 정의는 어느 길로 들어오는가, 등록되기 전에 무엇이 그것을 막을 수 있는가, 그때 컨테이너가 이미 알고 있는 것은 무엇인가"를 먼저 정하고 답한다.

정리 글의 출력은 Spring Framework 7.1.1 을 JDK 21(Temurin 21.0.5)에서 Spring Boot 를 띄우지 않고 `AnnotationConfigApplicationContext` 로 돌린 것이다(8번만 Spring Boot 4.2.1 의 조건 애너테이션을 같은 컨텍스트에 올렸다). 소스의 `import` 줄은 줄였다. 프록시 클래스의 이름이나 오류 문구는 판마다 다를 수 있으므로 외우지 말고, 등록되는 빈의 이름과 수를 답한다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
