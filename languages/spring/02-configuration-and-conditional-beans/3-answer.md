# spring/02 — 설정과 조건부 빈 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `shopConfig` · `ledger` · `paymentService` · `q1.Notifier` · `utcClock` · `pool` — `Report` 는 빈이 아니다

**출력**

```text
===== 명령: java q1.Q1Register 2>/dev/null =====
shopConfig
ledger
paymentService
q1.Notifier
utcClock
pool
Report 빈의 수: 0
```

**왜 그런가**

- `shopConfig` — 설정 클래스 자신도 빈이다. 내가 컨텍스트에 넘긴 클래스이고, 이름은 클래스 이름의 첫 글자를 소문자로 한 것이다.
- `ledger` · `paymentService` — `@ComponentScan` 이 찾았다. 애너테이션에 이름을 적었으면 그 이름(`ledger`), 적지 않았으면 클래스 이름의 첫 글자를 소문자로 한 것이다.
- `q1.Notifier` — 애너테이션이 없는 보통 클래스지만 `@Import` 로 넣었다. `@Import` 로 넣은 클래스의 이름은 기본으로 패키지까지 붙는다.
- `utcClock` · `pool` — `@Bean` 메서드다. 기본 이름은 메서드 이름이고(`utcClock`), `name` 을 적으면 그것이다(`connectionPool` 이 아니라 `pool`).
- `Report` 는 `@Component` 가 붙어 있어도 빈이 아니다. `@ComponentScan` 에 패키지를 적지 않으면 그 애너테이션을 단 클래스의 패키지(`q1`)부터 훑는다. `q1other` 는 그 아래가 아니다.
- `Clock` 과 `Pool` 은 클래스에 아무 표시가 없어도 빈이 됐다. 빈이 되는 것은 클래스의 성질이 아니라 **정의를 등록했는가**다.

### 2. `FirstConfig` 는 1번 · 같은 객체, `SecondConfig` 는 3번 · 다른 객체 — 프록시가 호출을 가로채는가의 차이다

**출력**

```text
===== 명령: java q2.Q2Proxy 2>/dev/null =====
FirstConfig: Ledger 1개 · billing 과 refund 가 같은 Ledger 를 쓰나 true
SecondConfig: Ledger 3개 · billing 과 refund 가 같은 Ledger 를 쓰나 false
```

(질문의 소스에 `Ledger` 의 생성 수를 세는 줄을 더해 돌렸다.)

**왜 그런가**

- `FirstConfig` — `@Configuration` 클래스는 기동 때 컨테이너가 만든 하위 클래스로 바뀐다. 그 하위 클래스의 `ledger()` 는 컨테이너에 이미 그 빈이 있으면 그것을 돌려준다. 자바로는 `ledger()` 가 세 번 불리지만 `new Ledger()` 는 한 번 돈다.
- `SecondConfig` — `proxyBeanMethods = false` 는 그 하위 클래스를 만들지 않는다(라이트 모드). `ledger()` 는 보통의 메서드 호출이다. 컨테이너가 빈을 만들 때 한 번, `billing()` 안에서 한 번, `refund()` 안에서 한 번 — 세 번 `new` 가 돈다.
- 오류는 없다. `billing` 과 `refund` 가 저마다 다른 `Ledger` 를 쥐고, 그 둘은 컨테이너가 모르는 객체다. 컨테이너의 `ledger` 빈과도 다르다.
- 고침 — 부르지 말고 인자로 받는다. 컨테이너가 인자를 빈으로 채운다.

```java
@Configuration(proxyBeanMethods = false)
class SecondConfig {
    @Bean Ledger ledger() { return new Ledger(); }
    @Bean Billing billing(Ledger ledger) { return new Billing(ledger); }
    @Bean Refund refund(Ledger ledger) { return new Refund(ledger); }
}
```

- 이 꼴은 `@Configuration` 에서도 그대로 맞다. 그래서 습관으로는 늘 인자로 받는 쪽이 안전하다.

### 3. (가) 60000 하나 (나) 3000 하나 (다) 기동 실패 — 덮어쓰기는 조용히 하나를 없앤다

**출력**

```text
===== 명령: java q3.Q3Override 2>/dev/null =====
(가) register(CommonConfig, BatchConfig): Timeout 빈 1개 · Timeout[millis=60000]
(나) register(BatchConfig, CommonConfig): Timeout 빈 1개 · Timeout[millis=3000]
(다) 덮어쓰기를 끄고 (가): BeanDefinitionOverrideException
```

**왜 그런가**

- 두 `@Bean` 메서드의 이름이 같으므로 빈의 이름도 `timeout` 으로 같다. 이름은 컨테이너 안에서 하나뿐이어야 하므로 둘째 등록은 **덮어쓰기**가 된다.
- (가) · (나) — 기동은 성공하고 빈은 하나다. 남는 것은 나중에 읽힌 설정 클래스의 것이다. 차례를 바꾸면 값이 바뀐다.
- (다) — 덮어쓰기를 끄면 같은 상황이 `BeanDefinitionOverrideException` 으로 기동을 막는다.
- 위험한 까닭 — (가) · (나)에는 오류도 없고, 이 판에서는 기본 상태에서 로그도 보이지 않는다. 설정 클래스가 읽히는 차례(등록한 차례 · 스캔의 차례)가 바뀌면 타임아웃이 3초에서 60초로 바뀌는데 아무도 알지 못한다. 문서도 덮어쓰기가 설정을 읽기 어렵게 한다고 적고 앞으로 없앨 것이라 한다.
- 그래서 덮어쓰기는 끈다(Spring Boot 는 꺼 둔 채 띄운다). 둘 다 필요하면 이름을 달리하고 4번의 표시로 고른다.

### 4. A 는 기동 실패, B 는 `card`, C 는 `bank`, D 는 `card`

**출력**

```text
===== 명령: java q4.Q4Candidates 2>/dev/null =====
ConfigA: 기동 실패 — NoUniqueBeanDefinitionException
ConfigB: card
ConfigC: bank
ConfigD: card
```

(질문의 소스에 이름을 돌려주는 메서드를 더해 돌렸다.)

**왜 그런가**

- A — 같은 타입의 빈이 둘 있는 것은 괜찮다(이름이 다르다). 문제는 `checkout` 이 **하나만** 받는다는 것이다. 고를 근거가 없어 기동이 실패한다. 인자 이름 `gateway` 는 어느 빈의 이름과도 맞지 않는다.
- B — `@Primary` 는 **주는 쪽**의 표시다. 하나만 받는 자리에서 그 빈이 앞선다.
- C — `@Qualifier("bank")` 는 **받는 쪽**의 표시다. 그 자리에서만 듣고, `@Primary` 보다 앞선다.
- D — `@Fallback` 도 주는 쪽의 표시이고 `@Primary` 의 거꾸로다. "다른 것이 있으면 물러난다". `bank` 가 물러나 남은 `card` 가 골라진다.
- 네 설정은 모두 `Gateway` 를 **하나만 받는 자리**다. `List<Gateway>` 로 받으면 `@Primary` · `@Fallback` 과 무관하게 둘 다 들어간다(`@Qualifier` 는 목록에서도 맞는 것만 남긴다).

### 5. 첫 실행 `seoul, 2000, 5, ${shop.token}` · 둘째 `seoul, 700, 1, ${shop.token}` — 둘 다 뜬다

**출력**

```text
===== 명령: java q5.Q5Value 2>/dev/null =====
Settings[region=seoul, timeout=2000, retries=5, token=${shop.token}]
===== 명령: java -Dshop.timeout=700 -Dshop.retries=1 q5.Q5Value 2>/dev/null =====
Settings[region=seoul, timeout=700, retries=1, token=${shop.token}]
```

**왜 그런가**

- `region` — 파일에만 있다. 두 실행 모두 `seoul`.
- `timeout` — 파일에 2000 이 있고 둘째 실행은 시스템 프로퍼티로 700 을 줬다. `Environment` 는 소스를 차례로 찾아 처음 값을 가진 것을 쓰고, `@PropertySource` 의 파일은 시스템 프로퍼티 · 환경 변수보다 뒤다. 실행 때 준 값이 이긴다.
- `retries` — 파일에 없다. 첫 실행은 `:5` 의 기본값, 둘째 실행은 시스템 프로퍼티의 1.
- `token` — 어디에도 없고 기본값도 없다. **기동은 실패하지 않는다.** Spring Framework 의 기본 값 해석기는 느슨해서, 풀지 못한 `${shop.token}` 을 글자 그대로 주입한다. 이 값은 첫 호출에서 "토큰이 틀렸다" 같은 엉뚱한 오류로 드러난다.
- Spring Boot 로 띄우면 **기동이 실패한다**. Boot 가 자동 설정으로 `PropertySourcesPlaceholderConfigurer` 를 기본으로 등록하고, 이 설정기는 풀리지 않는 `${…}` 가 있으면 초기화를 실패시킨다. Framework 만 쓸 때도 이 빈을 `static @Bean` 으로 등록하면 같아진다.
- 받는 타입이 `int` 였다면 느슨한 쪽에서도 실패한다. 다만 오류가 "숫자가 아니다"(`NumberFormatException`)로 나와 원인을 잘못 짚기 쉽다.

### 6. ① `consoleMailer` + `Seeder` ② `fakeMailer` + `Seeder` ③ `smtpMailer` ④ `Mailer` 없음 + `Seeder`

**출력**

```text
===== 명령: java q6.Q6Profile 2>/dev/null =====
Mailer: [consoleMailer] · Seeder: 1개
===== 명령: java -Dspring.profiles.active=test q6.Q6Profile 2>/dev/null =====
Mailer: [fakeMailer] · Seeder: 1개
===== 명령: java -Dspring.profiles.active=live q6.Q6Profile 2>/dev/null =====
Mailer: [smtpMailer] · Seeder: 0개
===== 명령: java -Dspring.profiles.active=qa q6.Q6Profile 2>/dev/null =====
Mailer: [] · Seeder: 1개
```

**왜 그런가**

- ① 아무 프로필도 켜지 않으면 이름이 `default` 인 프로필이 켜진 것으로 친다. `consoleMailer` 가 등록된다. `!live` 는 "live 가 켜지지 않았을 때"이므로 `Seeder` 도 등록된다.
- ② `test` 가 켜졌다. `fakeMailer` 가 등록되고 `default` 의 `consoleMailer` 는 빠진다.
- ③ `live` 가 켜졌다. `smtpMailer` 만 등록되고 `!live` 인 `Seeder` 는 빠진다.
- ④ `qa` 를 켰다. 규칙은 "**프로필을 하나라도 켜면 `default` 는 적용되지 않는다**"다. `consoleMailer` 가 빠지고, `qa` 용 `Mailer` 는 없으므로 `Mailer` 가 하나도 없다. `Mailer` 를 받는 빈이 있으면 기동이 실패하고, 없으면 조용히 기능이 빠진다.
- 켜지지 않은 프로필의 정의는 등록 자체가 되지 않는다. 만들어졌다가 버려지는 것이 아니다.
- 고침 — 기본 쪽을 "무엇이 아닐 때"로 적는다. 새 프로필 이름이 생겨도 빠지지 않는다.

```java
@Bean @Profile("!test & !live") Mailer consoleMailer() { return new Mailer("console"); }
```

### 7. `matches` → `new Api` — `Api` 만 등록된다. 조건은 어떤 빈보다도 먼저 평가된다

**출력**

```text
===== 명령: java q7.Q7Conditional 2>/dev/null =====
matches
new Api
-- 떴다
SearchConfig 빈: 0개
Index 빈: 0개
Crawler 빈: 0개
Api 빈: 1개
```

**왜 그런가**

- `search.url` 이 없으므로 `OnSearch.matches` 가 `false` 를 돌려준다. `SearchConfig` 는 등록되지 않는다.
- 클래스에 붙은 조건은 **그 클래스에 딸린 것 전부**에 걸린다. `@Bean` 인 `index` 도, `@Import` 한 `Crawler` 도 함께 빠진다. `Crawler` 에는 조건이 붙어 있지 않지만 그것을 끌어오는 `@Import` 가 `SearchConfig` 의 것이다.
- `MainConfig` 와 `Api` 는 조건과 무관하다. `MainConfig` 가 `SearchConfig` 를 `@Import` 했다는 것은 "읽어 보라"는 뜻이지 "반드시 등록하라"가 아니다.
- `matches` 는 `new Api` 보다 **앞**이다. 컨테이너는 먼저 설정 클래스를 읽어 정의를 모두 등록하고(조건은 이 단에서 평가된다), 그 뒤에 싱글턴을 만든다.
- 그래서 `Condition` 안에서는 **빈을 꺼내 쓰면 안 된다**. 그때는 빈이 하나도 없다. 억지로 꺼내면 그 빈이 너무 일찍 만들어진다. 조건이 볼 수 있는 것은 `Environment`(프로퍼티 · 프로필), 클래스패스, 그리고 지금까지 등록된 정의다.
- `-Dsearch.url=x` 를 주면 `matches` 가 두 번 찍히고 `new Crawler` · `new Index` · `new Api` 가 이어진다. 두 번인 것은 이 판의 구현이고 클래스가 들어온 길에 따라 달라지므로 `matches` 에 부작용을 두지 않는다.

### 8. (가) `xmlSerializer` 하나 (나) `jsonSerializer` 와 `xmlSerializer` 둘 — 조건은 그때까지 등록된 것만 본다

**출력**

```text
===== 명령: java q8.Q8Missing 2>/dev/null =====
(가) register(TeamConfig, LibraryConfig): [xmlSerializer]
(나) register(LibraryConfig, TeamConfig): [jsonSerializer, xmlSerializer]
```

**왜 그런가**

- `@ConditionalOnMissingBean` 을 `@Bean` 메서드에 달면 "반환 타입(`Serializer`)의 빈 정의가 아직 없으면 등록한다"는 조건이 된다. 조건은 그 정의를 등록하기 직전에 평가된다.
- (가) — `TeamConfig` 가 먼저 읽혀 `xmlSerializer` 가 등록돼 있다. `LibraryConfig` 의 조건이 그것을 보고 물러난다.
- (나) — `LibraryConfig` 가 먼저 읽힌다. 그때 `Serializer` 는 아직 없으므로 조건이 맞아 `jsonSerializer` 가 등록된다. 그 뒤에 `xmlSerializer` 도 등록된다. "없으면 기본값"이 "둘 다"가 됐고, `Serializer` 를 하나만 받는 자리가 있으면 기동이 실패한다.
- 조건이 보는 것은 "끝까지 다 읽었을 때 있는가"가 아니라 "**지금까지** 있는가"다. 스캔으로 읽히는 설정 클래스라면 이 차례를 내가 정하지도 못한다.
- 자동 설정 클래스는 **내 정의가 모두 등록된 뒤에** 읽힌다. Spring Boot 문서가 이것을 보장으로 적고, 그래서 이 애너테이션을 자동 설정 클래스에서만 쓰라고 권한다. 자동 설정을 끌어오는 것이 다른 설정 클래스를 다 처리한 뒤에 도는 `DeferredImportSelector` 이기 때문이다.
- 내 설정 클래스에서 같은 뜻을 내려면 조건을 프로필이나 실행 때 준 프로퍼티로 바꾸거나(`@PropertySource` 로 더한 값은 읽히는 차례를 탄다), 기본 쪽에 `@Fallback` 을 단다. `@Fallback` 은 등록이 아니라 주입 때 고르므로 읽히는 차례를 타지 않는다.

### 9. ① ③ ⑤ 는 문서의 보장, ② ④ 는 구현(이 판)

**왜 그런가**

- ① **문서의 보장** — 참조 문서가 `@Configuration` 클래스는 기동 때 CGLIB 하위 클래스로 바뀌고 그 메서드가 컨테이너의 빈을 먼저 찾는다고 적는다.
- ② **구현(이 판)** — Javadoc 은 조건이 "정의를 등록하기 직전에" 평가된다고만 적는다. 두 번 불리는 것은 이 판이 단계를 가리지 않는 조건을 설정 클래스를 읽을 때와 정의를 등록할 때 모두 부르기 때문이다. 같은 클래스를 컨텍스트에 직접 넘기면 세 번이다. 횟수에 기대면 안 된다.
- ③ **문서의 보장** — 참조 문서의 문장이다: "If any profile is enabled, the default profile does not apply".
- ④ **구현(이 판)** — 문서는 거꾸로 "기본값에서 INFO 로 적는다"고 한다. 이 판의 `DefaultListableBeanFactory` 는 플래그를 뚜렷이 준 경우에만 INFO 로 적고, 기본 상태에서는 DEBUG 라 보이지 않았다. 문서와 구현이 어긋난 곳이므로 어느 쪽에도 기대지 않고 덮어쓰기를 끈다.
- ⑤ **문서의 보장** — 참조 문서가 기본 값 해석기는 느슨하고, 풀지 못하면 `${…}` 가 값으로 주입된다고 적는다. 엄격하게 하는 길(`PropertySourcesPlaceholderConfigurer`)도 같은 곳에 있다.
- 나누는 기준은 01번과 같다 — 문서의 문장을 댈 수 있는가, 소스의 자리와 출력만 댈 수 있는가. ④ 처럼 둘이 다르면 그 사실 자체를 적어 둔다.

## 실행 환경

출력은 Spring Framework 7.1.1 · JDK 21(Temurin 21.0.5) · Ubuntu 24.04.5 LTS 에서 실제로 돌려 받은 것이다(8번은 Spring Boot 4.2.1 의 `spring-boot` · `spring-boot-autoconfigure` 를 클래스패스에 더했다). 표준 출력만 실었고 글자는 고치지 않았다. 질문의 소스에 찍는 줄을 더해 돌린 곳은 그 자리에 적었다. 9번은 돌린 것이 아니라 정리 글의 「구현 세부사항 대 언어 보장」 표에서 온다.
