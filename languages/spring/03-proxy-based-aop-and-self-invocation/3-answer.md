# spring/03 — 프록시 기반 AOP 와 자기 호출 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. (가) 본문만 찍히고 빈은 그대로다 (나) `join` 에만 `[log]` 가 돌고 `MemberService` 는 프록시다 — `@Aspect` 만으로는 빈이 아니다

**출력**

```text
===== 명령: java q1.Q1Basic 2>/dev/null — (가) =====
LogAspect 빈의 수: 0
MemberService
Greeter
join 본문
leave 본문
===== 명령: java q1b.Q1Basic 2>/dev/null — (나) =====
LogAspect 빈의 수: 1
MemberService$$SpringCGLIB$$0
Greeter
[log] 시작
join 본문
[log] 끝
leave 본문
```

(질문의 소스에 빈의 수와 클래스 이름을 찍는 줄을 더해 돌렸다. (나)는 패키지 이름만 `q1b` 로 바꾼 같은 소스다.)

**왜 그런가**

- (가) — 기동은 성공한다. `@ComponentScan` 은 `@Component`(와 그것을 단 애너테이션)가 붙은 클래스만 찾는다. `@Aspect` 는 거기에 들지 않으므로 `LogAspect` 는 **빈이 아니다**. 컨테이너가 모르는 애스펙트는 없는 것과 같다. 어떤 빈도 프록시가 되지 않고 본문만 돈다. 오류도 경고도 없다.
- (나) — `@Component` 를 더하자 `LogAspect` 가 빈이 됐고, `@EnableAspectJAutoProxy` 가 그 애스펙트의 포인트컷에 맞는 메서드를 가진 빈을 프록시로 바꿨다. `MemberService` 에는 `@Logged` 가 붙은 `join` 이 있으므로 프록시다. `Greeter` 에는 맞는 메서드가 없으므로 그대로다.
- `join` 을 부르면 `[log] 시작` → `join 본문` → `[log] 끝` 이다. `@Around` 가 `proceed()` 의 앞뒤를 감싼다.
- `leave` 는 **같은 프록시의 메서드인데도** 본문만 찍힌다. 프록시를 거친다고 다 걸리는 것이 아니라, 포인트컷(`@annotation(Logged)`)에 맞는 메서드 실행에만 어드바이스가 돈다.
- 애스펙트가 꺼지는 길은 이것 말고도 있다 — `@EnableAspectJAutoProxy` 를 빼도 같은 모습이다. 어느 쪽도 기동을 막지 않으므로, 애스펙트가 실제로 도는지는 테스트로 본다.

### 2. `open("kim")` ① ② ④ ⑤ · `close(7L)` ① ③ · `lookup("kim")` ① ⑤ · `mailService.open` ② ⑥ · `purge()` ③ ⑥ — `execution` 은 선언을, `args` 는 넘어온 값을 본다

**출력**

```text
===== 명령: java q2.Q2Pointcut 2>/dev/null =====
accountService.open("kim")     → ① ② ④ ⑤
accountService.close(7L)       → ① ③
accountService.lookup("kim")   → ① ⑤
mailService.open("inbox")      → ② ⑥
mailService.purge()            → ③ ⑥
```

(어드바이스마다 제 번호를 목록에 넣는 줄을 더하고, 호출마다 목록을 찍어 돌렸다.)

**왜 그런가**

- ① `execution(* q2.AccountService.*(..))` — `AccountService` 의 모든 메서드다. `(..)` 는 인자가 몇 개든 맞는다. 그래서 `AccountService` 의 세 호출 모두에 남는다.
- ② `execution(* open(..))` — 클래스를 적지 않았으므로 **어느 빈이든** 이름이 `open` 인 메서드다. 두 서비스의 `open` 에 남는다.
- ③ `@annotation(q2.Secured)` — 그 애너테이션이 붙은 메서드다. `close` 와 `purge` 다.
- ⑥ `bean(mailService)` — 그 이름의 빈의 모든 메서드다.
- ④ 와 ⑤ 가 갈리는 호출은 **`lookup("kim")`** 이다. ④ 의 `(String)` 은 메서드가 **선언한** 인자 타입을 본다. `lookup` 은 `Object` 로 선언했으므로 맞지 않는다. ⑤ 의 `args(String)` 은 **실행 때 넘어온 값**을 본다. 넘어온 것이 글자이므로 맞는다.
- `close(7L)` 에는 ④ 도 ⑤ 도 남지 않는다. 선언도 넘어온 값도 `Long` 이다.
- 포인트컷을 적을 때 "이 타입으로 선언된 메서드"와 "이 타입의 값이 넘어온 호출" 가운데 어느 쪽을 뜻하는지 먼저 정한다.

### 3. 첫 호출 A D `fetch 본문` E G C · 값 `rate:usd` / 둘째 호출 A D `fetch 본문` F G B C · 값 `rate:none` — `@Around` 가 가장 바깥이라 안쪽은 예외를 본다

**출력**

```text
===== 명령: java q3.Q3Advice 2>/dev/null =====
A
D
fetch 본문
E
G
C
받은 값: rate:usd
----
A
D
fetch 본문
F
G
B
C
받은 값: rate:none
```

**왜 그런가**

- 한 애스펙트 안의 어드바이스는 종류에 따라 겹쳐진다. 우선순위가 높은 것부터 `@Around` · `@Before` · `@After` · `@AfterReturning` · `@AfterThrowing` 이고, 우선순위가 높은 것이 들어갈 때 먼저 · 나올 때 나중이다. 그래서 `@Around` 가 **가장 바깥**이다.
- 들어갈 때 — A(`@Around` 의 앞) → D(`@Before`) → 본문.
- 첫 호출은 정상 반환이다. 나올 때 — E(`@AfterReturning`) → G(`@After`) → C(`@Around` 의 `finally`). `@After` 는 `finally` 와 같은 뜻이라 `@AfterReturning` 보다 나중에 돈다.
- 둘째 호출은 본문이 예외를 던진다. 나올 때 — **F**(`@AfterThrowing`) → G(`@After`) → 그 예외가 `proceed()` 밖으로 나와 `@Around` 의 `catch` 에 잡힌다(B) → C.
- 호출한 쪽은 예외를 보지 못하고 `rate:none` 을 받는다. 그런데도 F 가 찍힌 것은 `@AfterThrowing` 이 `@Around` 의 **안쪽**에 있기 때문이다. 안쪽에서 보면 메서드는 예외로 끝났다. 그 예외를 삼킨 것은 그 바깥의 `@Around` 다. E 는 찍히지 않는다.
- `@AfterThrowing` 은 예외를 삼키지 못한다. 예외를 다른 값으로 바꿔 돌려주는 일은 `@Around` 만 할 수 있다. 어드바이스가 "실패했다"고 기록하는 것과 호출한 쪽이 실패를 보는 것은 다른 일이다.

### 4. `restock` 은 멀쩡하고, `name` 은 `null` 을 받고, `quantity` 는 부를 때 예외다 — `@Around` 가 돌려준 값이 호출한 쪽의 값이다

**출력**

```text
===== 명령: java q4.Q4Around 2>/dev/null =====
떴다
restock 본문
[metrics] restock
restock 끝
[metrics] name
name = null
[metrics] quantity
quantity → AopInvocationException: Null return value from advice does not match primitive return type for: public int q4.Inventory.quantity(long)
```

**왜 그런가**

- `@Around` 에서는 어드바이스 메서드가 돌려준 값이 곧 호출한 쪽이 받는 값이다. `measure` 는 반환 타입이 `void` 라서 `proceed()` 가 돌려준 값을 버린다. 호출한 쪽에는 늘 `null` 이 간다.
- 세 메서드 모두 **본문은 돈다**(`proceed()` 를 불렀다). 다른 것은 돌려받는 자리다.
- `restock` — 반환 타입이 `void` 라 돌려줄 값이 없다. 아무 일도 없다.
- `name` — `String` 을 받는 자리에 `null` 이 들어간다. 오류 없이 값만 사라진다. 뒤에서 `NullPointerException` 으로 드러나거나, 드러나지 않고 빈 이름이 저장된다.
- `quantity` — `int` 에는 `null` 을 넣을 수 없다. 프록시가 `AopInvocationException` 을 던진다. **부르는 순간**이고, 기동 때는 아무 검사도 없다.
- 그래서 `void` 메서드만 부르는 테스트는 통과하고, 값을 돌려주는 메서드에서만 깨진다.
- 고침 — `Object` 를 돌려주게 적고 `proceed()` 의 값을 그대로 넘긴다.

```java
@Around("execution(* q4.Inventory.*(..))")
public Object measure(ProceedingJoinPoint joinPoint) throws Throwable {
    long started = System.nanoTime();
    try { return joinPoint.proceed(); }
    finally { System.out.println("[metrics] " + joinPoint.getSignature().getName()); }
}
```

- 앞뒤의 시간을 한 변수로 이어야 하므로 이 일에는 `@Around` 가 맞다. 문서도 타이머를 `@Around` 의 쓰임으로 든다. 찍기만 하는 일이었다면 `@Before` · `@After` 로 충분하고, 그쪽에는 돌려줄 값을 잃는 실수가 없다. 문서가 "필요한 일을 할 수 있는 가장 약한 어드바이스"를 쓰라고 하는 까닭이다.

### 5. (가) `main` · `lookups` 2 (나) `lookups` 3 (다) `worker-1` — 안에서 부른 호출은 프록시를 거치지 않는다

**출력**

```text
===== 명령: java q5.Q5Self 2>/dev/null =====
(가) main · lookups=2
(나) lookups=3
(다) worker-1
```

**왜 그런가**

- `@Cacheable` 과 `@Async` 는 1 ~ 4번의 애스펙트와 같은 프록시로 돈다. 컨테이너에 등록된 `SignupService` 는 프록시이고, 캐시를 찾는 일과 다른 스레드에 넘기는 일은 **프록시가** 한다.
- (가) — 밖에서 `signup` 을 부르면 프록시를 거쳐 진짜 객체의 `signup` 이 돈다. 그 안의 `domainOf(email)` 과 `sendWelcome(email)` 은 `this.domainOf` · `this.sendWelcome` 이다. `this` 는 진짜 객체이므로 프록시를 거치지 않는다.
- 그래서 `domainOf` 는 캐시를 보지 않고 본문을 두 번 돌린다(`lookups` 2). `sendWelcome` 은 실행기에 넘겨지지 않고 부른 스레드 `main` 에서 그냥 돈다. 비동기가 아니다.
- (나) — 밖에서 부르면 프록시를 거친다. 첫 호출은 캐시에 없어 본문이 돌고(`lookups` 3) 결과가 캐시에 들어간다. 둘째 호출은 캐시에서 온다. (가)의 두 호출은 캐시를 거치지 않았으므로 캐시에 남긴 것도 없다.
- (다) — 밖에서 부르면 프록시가 실행기에 넘기고, 본문은 `worker-1` 에서 돈다.
- 어느 경우에도 오류나 경고가 없다. 결과는 맞게 나오고 **느리기만 하다** — 캐시가 듣지 않고, 가입 요청이 메일 보내기를 기다린다. 그래서 결과의 값만 보는 테스트로는 잡히지 않는다.
- 고치는 길은 6번이다. 이 경우라면 `domainOf` 와 `sendWelcome` 을 저마다의 빈으로 옮기는 것이 으뜸이다.

### 6. A 찍힌다 · B 찍힌다 · C 예외(`IllegalStateException`) · D 찍히지 않는다 — 으뜸은 A(빈을 나눈다)

**출력**

```text
===== 명령: java q6.Q6Fix 2>/dev/null =====
A
[audit]
B
[audit]
C
IllegalStateException
D
```

**왜 그런가**

- **A — 빈을 나눈다.** `write` 가 다른 빈 `Ledger` 에 있다. `PaymentA` 가 주입받은 것은 `Ledger` 의 프록시이므로 호출이 저절로 프록시를 거친다.
- **B — 자기 주입.** `@Autowired` 는 자기 자신도 후보로 보고, 주입되는 것은 컨테이너에 등록된 것 — 곧 프록시다. `self.write` 는 프록시를 거친다.
- **C — `AopContext.currentProxy()`.** 지금 호출을 받은 프록시를 돌려주는 메서드지만, 기본으로는 프록시를 내놓지 않는다. 설정에 아무 속성도 주지 않았으므로 `IllegalStateException` 이다.
- **D — `self = this`.** 이름만 `self` 일 뿐 진짜 객체 자신이다. 필드 초기화는 객체를 만들 때 돌고, 그때 `this` 는 프록시가 아니다(프록시는 초기화가 끝난 뒤에 입혀진다). `self.write` 는 `this.write` 와 같다. 오류 없이 어드바이스만 빠진다.
- 으뜸은 **A** 다. 문서가 "가장 덜 끼어드는" 길로 꼽는다. 클래스가 Spring 을 모르는 채로 남고, 테스트에서 `new` 로 만들어도 뜻이 같다. B 는 문서가 "마지막 수단"이라 부르는 길이다. 자기 자신에게 기대는 모양이 읽는 이에게 낯설고, 생성자로 바로 받으면 기동이 실패한다(만들어지는 중인 빈을 다시 달라는 것이 된다). 필드로 받는 이 꼴도 Spring Boot 에서는 기동이 실패한다 — Boot 는 기본으로 순환 참조를 허용하지 않는다. `ObjectProvider` 나 `@Lazy` 로 미뤄 받으면 어느 쪽에서도 뜬다.
- C 를 통하게 하려면 `@EnableAspectJAutoProxy(exposeProxy = true)` 를 적는다. 그래도 제약이 남는다 — 프록시를 스레드마다의 저장소에 두므로 **프록시를 거쳐 들어온 그 스레드 안에서만** 통한다. 다른 스레드로 넘긴 일에서는 같은 예외다. 클래스가 Spring AOP 밑에서 돈다는 것을 알게 되고, 프록시 없이 만든 객체에서는 `pay()` 가 예외로 끝난다. 문서는 이 길을 권하지 않는다.

### 7. `init` · `scheduler init` · `[count]` · `떴다` · `[count]` · `--` · `--` · `5 0` — `[count]` 는 두 번, `reload` 는 네 번

**출력**

```text
===== 명령: java q7.Q7Outside 2>/dev/null =====
init
scheduler init
[count]
떴다
[count]
--
--
5 0
```

**왜 그런가**

`reload()` 는 네 번 불렸다. 프록시를 거친 것은 둘뿐이다.

| 부른 자리 | `[count]` | 까닭 |
|---|---|---|
| `RuleBook` 의 `@PostConstruct` | 없음 | 초기화 콜백은 프록시를 입히기 전의 진짜 객체에서 돌고, 그 안의 `reload()` 는 자기 호출이다 |
| `Scheduler` 의 `@PostConstruct` | 있음 | `Scheduler` 가 주입받은 `ruleBook` 은 이미 다 만들어진 프록시다 |
| 밖에서 만든 `ruleBook::reload` | 있음 | 메서드 참조가 붙잡은 것이 프록시다 |
| 안에서 만든 `() -> reload()` | 없음 | 람다가 붙잡은 `this` 는 진짜 객체다. 누가 언제 돌리든 프록시를 거치지 않는다 |

- 마지막 줄의 첫 수는 **5** 다. `revision()` 은 프록시를 거쳐 진짜 객체의 메서드를 부르고, 진짜 객체의 `revision` 은 1 에서 네 번 늘었다. 어드바이스가 빠진 호출도 본문은 돌았다.
- 둘째 수는 **0** 이다. `ruleBook.revision` 은 메서드 호출이 아니라 **프록시 객체의 필드**를 읽는다. 하위 클래스로 만든 프록시는 같은 이름의 필드를 제 몫으로 갖고 있고, 그 객체는 생성자를 거치지 않고 만들어져 초기값 `1` 조차 들어 있지 않다. Spring AOP 는 메서드 실행에만 끼어들고 필드에는 끼어들지 않는다.
- 기동 때 자기의 `@Cacheable` · `@Async` · `@Transactional` 메서드를 부르려면 `Scheduler` 처럼 **다른 빈**의 초기화 콜백에서 부른다. 자기 자신을 콜백으로 넘길 때는 안에서 `this::메서드` 를 만들지 말고 밖에서 프록시로 만든다. 빈의 상태는 메서드로 읽는다.

### 8. `FirstConfig` 는 뜨고 `Shipping` 일 뿐이다 · `SecondConfig` 는 기동 실패 · `ThirdConfig` 는 뜨고 둘 다다 — JDK 프록시는 구현 클래스가 아니다

**출력**

```text
===== 명령: java q8.Q8Kind 2>/dev/null =====
-- FirstConfig
expressShipping: Shipping 인가 true · ExpressShipping 인가 false
-- SecondConfig
기동 실패: UnsatisfiedDependencyException ← BeanNotOfRequiredTypeException
Bean named 'expressShipping' is expected to be of type 'q8.ExpressShipping' but was actually of type 'q8.$Proxy17'
-- ThirdConfig
expressShipping: Shipping 인가 true · ExpressShipping 인가 true
```

**왜 그런가**

- `ExpressShipping` 에는 `@Traced` 가 붙은 메서드가 있으므로 프록시가 된다. 어떤 프록시인가가 셋을 가른다.
- `FirstConfig` — Spring Framework 의 기본값은 "인터페이스를 하나라도 구현하면 JDK 동적 프록시"다. JDK 프록시는 인터페이스(`Shipping`)만 구현한 다른 클래스의 객체다. `ExpressShipping` 을 상속하지 않으므로 그 타입이 아니다. 아무도 그 타입을 달라고 하지 않았으므로 기동은 성공한다.
- `SecondConfig` — `checkout` 이 `ExpressShipping` 타입을 달라고 한다. 이름이 `expressShipping` 인 빈은 있는데 그 객체가 `ExpressShipping` 이 아니다. 기동이 실패한다. 애스펙트를 붙이기 전에는 뜨던 설정이다 — 프록시가 되는 순간 빈의 타입이 좁아졌다.
- `ThirdConfig` — `proxyTargetClass = true` 는 하위 클래스로 만든다. 하위 클래스의 객체는 `ExpressShipping` 이기도 하므로 주입이 된다.
- `SecondConfig` 를 속성 없이 고치는 법 둘 — ① `Checkout` 이 **인터페이스 `Shipping`** 으로 받는다(으뜸). ② `expressShipping` 의 `@Bean` 메서드에 `@Proxyable(ProxyType.TARGET_CLASS)` 를 달아 그 빈만 하위 클래스로 만든다(7.0부터).
- Spring Boot 안에서는 `SecondConfig` 가 **뜬다**. Boot 의 자동 설정은 기본으로 하위 클래스 프록시를 쓰게 한다(`spring.aop.proxy-target-class` 를 `false` 로 주면 JDK 프록시다). 이 차이 때문에 Boot 에서 뜨던 코드가 Boot 없는 설정에서 깨질 수 있다. 인터페이스로 받으면 어느 쪽에서도 맞다. (Boot 문서의 문장이고, 같은 꼴의 설정을 Boot 4.2.1 로 띄워 확인했다.)

### 9. ① ② ④ 는 문서의 보장, ③ 은 구현(이 판), ⑤ 는 이 PC의 관찰

**왜 그런가**

- ① **문서의 보장** — 참조 문서 「Understanding AOP Proxies」가 `this` 를 거친 자기 호출은 어드바이스를 건너뛴다고 적는다. `@Async` · `@Cacheable` · `@Transactional` 의 문서에도 저마다 같은 문장이 있다.
- ② **문서의 보장** — 「Advice Ordering」이 한 애스펙트 안의 우선순위를 적고, `@After` 가 `@AfterReturning` · `@AfterThrowing` 뒤에 불린다고 따로 적는다.
- ③ **구현(이 판)** — 문서는 거꾸로 그런 지시자를 쓰면 `IllegalArgumentException` 이 던져진다고 적는다. 이 판의 `AspectJExpressionPointcut` 은 식을 읽다 난 예외를 잡아 DEBUG 로만 적고 "맞지 않음"으로 넘긴다. 문서와 구현이 어긋난 곳이므로 어느 쪽에도 기대지 않고, 어드바이스가 도는지를 테스트로 본다.
- ④ **문서의 보장** — 「Around Advice」가 `void` 로 적으면 호출한 쪽에 늘 `null` 이 간다고 적는다. (그때 기본형을 돌려주는 메서드가 `AopInvocationException` 으로 끝나는 것은 돌려서 본 것이다.)
- ⑤ **이 PC의 관찰** — 문서는 프록시 객체가 생성자를 거치지 않고 만들어진다는 것과 필드에는 끼어들지 않는다는 것까지 적는다. "그래서 읽으면 `0` 이다"는 문장은 문서에 없고, 돌려서 본 것이다.
- 나누는 기준은 01번과 같다 — 문서의 문장을 댈 수 있는가, 소스의 자리와 출력만 댈 수 있는가. ③ 처럼 둘이 다르면 그 사실 자체를 적어 둔다.

## 실행 환경

출력은 Spring Framework 7.1.1 · AspectJ weaver 1.9.27 · JDK 21(Temurin 21.0.5) · Ubuntu 24.04.5 LTS 에서 Spring Boot 없이 실제로 돌려 받은 것이다. 표준 출력만 실었고 글자는 고치지 않았다. 질문의 소스에 찍는 줄을 더해 돌린 곳은 그 자리에 적었다. 9번은 돌린 것이 아니라 정리 글의 「구현 세부사항 대 언어 보장」 표에서 온다.
