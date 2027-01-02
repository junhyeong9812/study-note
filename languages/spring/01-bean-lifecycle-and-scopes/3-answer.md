# spring/01 — 빈의 수명과 범위 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 생성자 → 세터 → `@PostConstruct` → `afterPropertiesSet` → init 메서드 — 생성자에서만 `null` 이다

**출력**

```text
===== 명령: java Q1Order 2>/dev/null =====
Mailer()           clock=null
setClock
check              clock=있음
afterPropertiesSet clock=있음
prepare            clock=있음
컨텍스트가 떴다
```

**왜 그런가**

- 소스에 적힌 차례는 상관없다. 컨테이너가 정한 차례로 부른다 — 객체를 만들고(생성자), 의존을 넣고(세터), 그 뒤에 초기화 콜백을 부른다.
- 생성자가 돌 때는 세터 주입이 아직 일어나지 않았다. 그래서 첫 줄만 `clock=null` 이다. 초기화 콜백은 "필요한 것을 다 받은 직후"에 불리므로 셋 다 `있음` 이다.
- 초기화 콜백 셋의 차례는 문서가 적었다 — `@PostConstruct` 메서드, `InitializingBean` 의 `afterPropertiesSet()`, 따로 적은 init 메서드(`@Bean(initMethod = "prepare")`).
- 문서가 권하는 길은 `@PostConstruct` 다. 남의 클래스면 `initMethod` 를 쓴다. `InitializingBean` 은 내 클래스가 Spring 의 인터페이스를 구현하게 되어 "unnecessarily couples the code to Spring" 이라 권하지 않는다.
- 생성자에서 의존을 써야 하면 세터가 아니라 **생성자 인자**로 받는다. 그러면 `null` 인 틈이 없다.

### 2. `warmUp` 은 `hello`, `getBean` 은 `[감쌈] hello` — 초기화 콜백은 감싸기 전의 객체에서 돈다

**출력**

```text
===== 명령: java Q2Raw 2>/dev/null =====
warmUp: hello
getBean: [감쌈] hello
```

**왜 그런가**

- 차례는 이렇다 — ① `PlainGreeter` 를 만든다 ② `@PostConstruct` 인 `warmUp()` 을 부른다 ③ 후처리기의 `postProcessAfterInitialization` 이 그 객체를 대리 객체로 바꿔 돌려준다 ④ 컨테이너는 돌려받은 대리 객체를 빈으로 내준다.
- `warmUp()` 은 ②에서 돈다. 그때 `this` 는 감싸기 전의 `PlainGreeter` 이고, `greet()` 는 그 객체의 메서드를 곧바로 부른다. `[감쌈]` 이 붙을 자리가 아직 없다.
- `getBean` 이 준 것은 ④의 대리 객체다. 그래서 같은 `greet()` 에 `[감쌈]` 이 붙는다.
- 문서의 문장: "the initialization callback is called on the raw bean reference, which means that AOP interceptors and so forth are not yet applied to the bean."
- 트랜잭션 · 캐시처럼 프록시가 메서드 호출을 가로채 붙이는 기능은 초기화 콜백 안에서 부른 자기 메서드에는 걸리지 않는다. 그런 일은 싱글턴이 모두 만들어진 뒤의 자리(`SmartInitializingSingleton` · `ContextRefreshedEvent`)에서 **빈을 통해** 부른다.

### 3. 기동 때 `eager` · `needed` · `holder` — `lazy` 는 처음 한 번, `proto` 는 부를 때마다

**출력**

```text
===== 명령: java Q3Eager 2>/dev/null =====
생성: eager
생성: needed
생성: holder
-- 컨텍스트가 돌아왔다
생성: lazy
lazy 두 번: 같은 객체인가 true
생성: proto
생성: proto
proto 두 번: 같은 객체인가 false
```

**왜 그런가**

- 싱글턴은 아무도 달라고 하지 않아도 컨텍스트가 뜰 때 만들어진다. `eager` 와 `holder` 가 그렇다.
- `needed` 는 `@Lazy` 인데도 기동 때 만들어졌다. `@Lazy` 가 아닌 싱글턴 `holder` 가 그것을 받기 때문이다. `holder` 를 만들려면 `needed` 가 있어야 한다. `needed` 가 `holder` 보다 먼저 찍힌 것도 그래서다.
- `lazy` 는 처음 달라고 할 때 한 번 만들어지고, 그 뒤로는 같은 객체다. `@Lazy` 는 만드는 때만 미룰 뿐 범위는 그대로 싱글턴이다.
- `proto` 는 기동 때 만들어지지 않고 `getBean` 마다 새로 만들어진다. 두 번 받은 것은 서로 다른 객체다.

### 4. `first start` → `second start` → `first stop` — 컨텍스트는 뜨지 않고 예외가 온다

**출력**

```text
===== 명령: java Q4Fail 2>/dev/null =====
first  start
second start
first  stop
받은 예외: BeanCreationException ← IllegalStateException: endpoint 가 비어 있다
```

**왜 그런가**

- `second` 의 초기화 콜백이 예외를 던지자 컨텍스트 만들기가 거기서 멈췄다. `third` 는 만들어지지 않았다(`third  start` 가 없다).
- 컨텍스트를 만든 쪽은 `BeanCreationException` 을 받는다. 뿌리는 내가 던진 `IllegalStateException` 이다. 반쯤 뜬 컨텍스트는 남지 않는다.
- 이미 만들어진 `first` 는 소멸 콜백을 받았다. `refresh()` 는 실패하면 이미 만든 싱글턴을 치우기로 되어 있다(`ConfigurableApplicationContext.refresh` 의 Javadoc — 문서의 보장). `second` 는 초기화를 마치지 못했으므로 `second stop` 은 없다.
- 기본값이 주는 것 — 설정이 틀렸으면 **기동이 실패한다**. 문서의 말로 오류가 "discovered immediately, as opposed to hours or even days later" 다. 배포 직후에 알 수 있다.
- 모든 빈에 `@Lazy` 를 붙이면 이 검사가 그 빈을 처음 쓰는 요청까지 미뤄진다. 기동은 빨라지지만 틀린 설정이 사용자의 요청에서 드러난다.

### 5. 만들 때는 `pool` → `repository` → `service`, 치울 때는 그 거꾸로 — `close` 가 없으면 소멸은 돌지 않는다

**출력**

```text
===== 명령: java E5Destroy 2>/dev/null  (소스는 정리 글 (5)절) =====
  생성 pool
  생성 repository (pool 을 받는다)
  생성 service (repository 를 받는다)
-- close 부름
  소멸 service
  소멸 repository
  소멸 pool
```

**왜 그런가**

- 설정에는 `service` 를 먼저 적었지만 먼저 만들어진 것은 `pool` 이다. 차례를 정하는 것은 **기대는 관계**다. `service` 를 만들려면 `repository` 가, `repository` 를 만들려면 `pool` 이 먼저 있어야 한다.
- 치울 때는 쓰는 쪽이 먼저다. `service` 가 소멸 콜백 안에서 `repository` 를 쓸 수 있어야 하기 때문이다. 쓰이는 쪽을 먼저 치우면 쓰는 쪽의 뒷정리가 깨진다.
- `close()` 를 부르지 않고 `main` 이 끝나면 "소멸" 줄은 하나도 찍히지 않는다. 소멸 콜백은 컨텍스트가 닫힐 때 도는 것이지 JVM 이 끝날 때 저절로 도는 것이 아니다.
- 고치는 길 — `context.registerShutdownHook()` 으로 JVM 이 끝날 때 닫히게 걸거나, try-with-resources 로 컨텍스트를 연다. Spring Boot 는 셧다운 훅을 스스로 건다.

### 6. `first` 와 `scannedCloseable` — 앞은 `@Bean` 이 찾은 메서드 이름, 뒤는 `AutoCloseable` 이라는 타입

**출력**

```text
===== 명령: java Q6Infer 2>/dev/null =====
-- 닫는다
close: first
close: scannedCloseable
-- 닫았다
```

**왜 그런가**

- `first` — `@Bean` 메서드가 돌려준 객체에 `public` 인 `close()` 나 `shutdown()` 이 있으면 소멸 콜백으로 자동 등록된다. `AutoCloseable` 이 아니어도 된다. **문서의 보장**이다(「Using the @Bean Annotation」).
- `second` — `@Bean(destroyMethod = "")` 이 그 추론을 껐다. 불리지 않는다. 이것도 문서가 적은 길이다.
- `scannedClient` — `@Component` 로 등록한 빈은 `close()` 라는 이름만으로는 불리지 않았다.
- `scannedCloseable` — `AutoCloseable` 을 구현했더니 불렸다. 이 판의 `DisposableBeanAdapter` 는 소멸 메서드 이름이 정해지지 않은 빈에서 메서드 이름이 아니라 타입을 본다. 참조 문서도 소멸 메서드 추론이 `AutoCloseable` 구현을 알아서 맞춘다고 적지만 `@Component` 를 집어 말하지는 않는다. 내 클래스라면 `@PreDestroy` 를 달아 뚜렷한 약속에 기댄다.
- 밖에서 수명을 관리하는 자원(JNDI 로 얻은 `DataSource` 따위)은 `@Bean(destroyMethod = "")` 으로 적는다. 적지 않으면 컨텍스트가 닫힐 때 남의 자원을 닫는다.

### 7. `1, 1` · `2, 3` · `4, 5` — 닫을 때 찍히는 것은 `closed audit` 하나다

**출력**

```text
===== 명령: java Q7Prototype 2>/dev/null =====
DirectShop  : 1, 1
ProviderShop: 2, 3
LookupShop  : 4, 5
-- 닫는다
closed audit
-- 닫았다
```

**왜 그런가**

- `DirectShop` 은 싱글턴이라 한 번 만들어지고, 그때 `Cart` 를 한 번 주입받는다. 그 `cart#1` 을 끝까지 쓴다. 프로토타입이라도 **주입은 한 번**이다. 오류는 없다.
- `ProviderShop` 은 `Cart` 가 아니라 `ObjectProvider<Cart>` 를 받았다. `getObject()` 를 부를 때마다 컨테이너에 달라고 하므로 `cart#2` · `cart#3` 이 새로 만들어진다.
- `LookupShop` 의 `newCart()` 는 컨테이너가 채운다. 컨테이너는 이 클래스를 상속한 하위 클래스를 실행 중에 만들어 `@Lookup` 메서드를 "컨테이너에서 꺼내 돌려주는" 몸으로 덮어쓴다. 빈이 되는 것은 그 하위 클래스의 객체라서 `abstract` 여도 된다. 그래서 클래스와 그 메서드는 `final` 이면 안 된다.
- 닫을 때 `closed cart#…` 는 하나도 없다. 프로토타입은 컨테이너가 만들어 건넨 뒤 기록을 남기지 않으므로 소멸 콜백을 부를 대상을 모른다. 문서: "configured destruction lifecycle callbacks are not called."
- 싱글턴인 `Audit` 만 `closed audit` 을 찍는다. 프로토타입이 가진 자원은 꺼낸 쪽이 닫아야 한다.

### 8. `items=0` 이고 `Cart` 는 셋 — 프로토타입에는 "지금의 객체"가 없다

**출력**

```text
===== 명령: java Q8Proxy 2>/dev/null =====
order(): items=0
order() 한 번에 만들어진 Cart: 3
```

**왜 그런가**

- `Shop` 이 받은 것은 `Cart` 가 아니라 범위 프록시다. 프록시는 메서드가 불릴 때마다 그 범위에서 진짜 객체를 찾아 호출을 넘긴다.
- 범위가 프로토타입이면 "찾는다"가 곧 "새로 만든다"다. `add()` · `add()` · `show()` 세 호출이 세 객체로 갔다. `show()` 를 받은 셋째 객체는 `add()` 를 받은 적이 없어 `items=0` 이다.
- 문서: "every method call on the shared proxy leads to the creation of a new target instance to which the call is then being forwarded."
- 요청 범위는 다르다. 한 요청이 이어지는 동안 그 범위에는 객체가 하나 있고, 프록시는 호출마다 **같은 객체**를 찾는다. 그래서 `add()` 두 번 뒤의 `show()` 가 2 를 본다. 다른 요청에서는 그 요청의 객체를 찾는다.
- 상태를 쌓는 프로토타입을 싱글턴이 써야 하면 프록시가 아니라 `ObjectProvider` 로 한 번 꺼내 지역 변수에 두고 쓴다.

### 9. ① ② ③ 은 문서의 보장, ④ ⑤ 는 구현(이 판)

- ① **문서의 보장** — 참조 문서 「Combining Lifecycle Mechanisms」가 초기화 콜백의 차례를 적었다.
- ② **문서의 보장** — `ConfigurableApplicationContext.refresh()` 의 Javadoc 이 "it should destroy already created singletons if it fails" 라고 적었다. 정리 글 (4)절의 출력은 그 약속대로 된 것이다.
- ③ **문서의 보장** — 「The Prototype Scope」가 프로토타입의 소멸 콜백은 불리지 않는다고 적었다.
- ④ **구현(이 판)** — `@PostConstruct` 를 부르는 것도 후처리기이고, 이 판의 소스가 그것을 맨 뒤쪽에 다시 등록해서 내 것이 먼저 불린다. 후처리기가 무엇을 구현하는가에 따라 뒤집히므로 코드가 기대면 안 된다.
- ⑤ **구현(이 판)** — `DefaultSingletonBeanRegistry.destroySingletons` 가 거꾸로 도는 것을 소스와 출력에서 보았다. 문서가 적은 것은 기대는 쪽이 먼저 치워진다는 것까지다. 차례가 중요하면 `@DependsOn` 으로 적는다.

나누는 기준은 하나다. 참조 문서나 Javadoc 의 문장을 댈 수 있으면 보장, 소스의 자리만 댈 수 있으면 구현이다. 출력은 어느 쪽인지 가려 주지 않는다 — ② 와 ⑤ 는 둘 다 출력에서 보이지만 층이 다르다.

## 실행 검증

| 질문 | 돌린 것 | 결과 |
|---|---|---|
| 1 | `Q1Order` | 위 출력 그대로 |
| 2 | `Q2Raw` | 위 출력 그대로 |
| 3 | `Q3Eager` | 위 출력 그대로 |
| 4 | `Q4Fail` | 위 출력 그대로. 표준 오류의 경고 로그는 싣지 않았다 |
| 5 | `E5Destroy` · `E7Hook` | `close` 없는 실행은 정리 글 (5)절의 `E7Hook` 출력 |
| 6 | `Q6Infer` | 위 출력 그대로 |
| 7 | `Q7Prototype` | 위 출력 그대로 |
| 8 | `Q8Proxy` | 위 출력 그대로. 요청 범위 쪽은 돌리지 않았다(문서의 설명) |
| 9 | — | 정리 글 「구현 세부사항 대 언어 보장」의 표 |

## 실행 환경

Spring Framework 7.1.1 · jakarta.annotation-api 3.0.0 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. Spring Boot 없이 `AnnotationConfigApplicationContext` 를 `main` 에서 만들었고, 표준 출력만 실었다(`2>/dev/null`).
질문의 소스는 돌린 파일에서 그 질문이 쓰는 클래스와 설정만 옮긴 것이다. 5번과 6번의 질문은 생성자와 콜백의 몸을 주석으로 줄였다.
