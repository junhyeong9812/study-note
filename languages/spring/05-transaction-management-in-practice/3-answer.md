# spring/05 — 트랜잭션 관리의 실제 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 셋 다 기동은 성공한다 — `ConfigA` 는 행이 남고, `ConfigB` 는 롤백, `ConfigC` 는 첫 호출에서 `NoSuchBeanDefinitionException`

**출력**

```text
===== 명령: java q1.Q1Enable 2>/dev/null =====
-- ConfigA
  기동 성공
  use(5000) 이 던진 것: IllegalArgumentException
  남은 행: [use 5000]
-- ConfigB
  기동 성공
  use(5000) 이 던진 것: IllegalArgumentException
  남은 행: []
-- ConfigC
  기동 성공
  use(5000) 이 던진 것: NoSuchBeanDefinitionException
  남은 행: []
```

(질문의 소스에 설정마다 컨텍스트를 띄워 `use(5000)` 을 부르고 남은 행을 찍는 `main` 을 더해 돌렸다.)

**왜 그런가**

- `@Transactional` 은 표시일 뿐이다. 그것을 읽어 빈을 프록시로 바꾸는 것은 `@EnableTransactionManagement` 다.
- `ConfigA` — 트랜잭션 매니저 빈은 있지만 켜는 설정이 없다. `pointService` 는 프록시가 아니고 `use` 는 트랜잭션 없이 돈다. 첫 `INSERT` 는 실행되는 순간 자동 커밋으로 확정됐고, 그 뒤의 예외는 아무것도 되돌리지 못한다. **오류도 경고도 없다** — 예외는 업무 예외(`IllegalArgumentException`)뿐이다.
- `ConfigB` — 켜져 있고 매니저가 있다. 매니저의 빈 이름이 `tm` 이어도 된다. 타입으로 찾기 때문이다. `IllegalArgumentException` 은 unchecked 라 기본 규칙으로 롤백됐다.
- `ConfigC` — 켰는데 매니저가 없다. **기동은 성공한다.** 매니저는 `@Transactional` 메서드가 처음 불릴 때 찾으므로 그때 `NoSuchBeanDefinitionException` 이 난다. `use` 의 본문은 돌지 않았다. 이 설정은 그 메서드를 부르는 테스트가 없으면 배포될 때까지 드러나지 않는다.
- Spring Boot 는 매니저를 등록하고 켜는 것까지 스스로 하므로 Boot 에서는 이 셋을 만나기 어렵다. Boot 없이 설정을 손으로 조립한 테스트에서 만난다.

### 2. (가) `열림(readOnly=true)` (나) `열림(readOnly=false)` (다) `열림(readOnly=true)` (라) `없음` — 메서드에 단 것이 클래스의 것을 대신하지만, 프록시를 거쳐야 한다

**출력**

```text
===== 명령: java q2.Q2Where 2>/dev/null =====
(가) find()     열림(readOnly=true)
(나) join()     열림(readOnly=false)
(다) joinAll()  열림(readOnly=true)
(라) count()    없음
```

(질문의 소스에 설정과 네 메서드를 부르는 `main` 을 더해 돌렸다.)

**왜 그런가**

- (가) `find()` 에는 애너테이션이 없어 클래스의 `@Transactional(readOnly = true)` 를 받는다.
- (나) `join()` 은 메서드에 `@Transactional` 을 다시 적었다. 메서드의 것이 클래스의 것을 **통째로** 대신한다. 합쳐지지 않으므로 `readOnly` 는 적지 않은 기본값 `false` 가 된다.
- (다) **같지 않다.** 밖에서 부른 것은 `joinAll()` 이고, 프록시는 `joinAll` 의 설정(클래스의 `readOnly = true`)으로 트랜잭션을 열었다. 그 안에서 부른 `join()` 은 `this.join()` — 자기 호출이라 프록시를 거치지 않는다. `join` 의 애너테이션은 읽히지 않고, 본문은 이미 열린 읽기 전용 트랜잭션 안에서 돈다. 쓰기를 하려던 `join` 이 읽기 전용 트랜잭션에서 도는 셈이다.
- (라) `count()` 는 부모 `AbstractService` 가 선언한 메서드다. 클래스에 단 애너테이션은 그 클래스가 선언한 메서드의 기본값이고, 부모가 선언한 메서드에는 닿지 않는다. 트랜잭션 없이 돈다. 걸리게 하려면 `MemberService` 에서 다시 선언하거나 부모 쪽에 단다.

### 3. 예외를 받는 것은 `a` `b` `d` `e`, 남은 행은 `[a, c, d]` — 규칙이 여럿이면 예외의 타입에 가까운 쪽이 쓰인다

**출력**

```text
===== 명령: java q3.Q3Rollback 2>/dev/null =====
  a() 예외: CouponExpiredException
  b() 예외: CouponExpiredException
    c: 검증 실패를 기록하고 넘어간다
  c() 정상 반환
  d() 예외: CouponExpiredException
  e() 예외: IllegalStateException
남은 행: [a, c, d]
```

(질문의 소스에 다섯 메서드를 차례로 부르고 남은 행을 찍는 `main` 을 더해 돌렸다.)

**왜 그런가**

- 예외가 호출한 쪽으로 나가는가와 트랜잭션이 커밋되는가는 **따로** 정해진다. 커밋인가 롤백인가는 던져진 예외의 타입에 맞는 롤백 규칙이 정한다.
- `a` — `CouponExpiredException` 은 checked 다. 기본 규칙은 `RuntimeException` 과 `Error` 만 롤백하므로 **커밋**된다. 호출한 쪽은 예외를 받았는데 행은 남았다.
- `b` — `rollbackFor = Exception.class` 가 맞아 롤백.
- `c` — 예외를 메서드 안에서 잡았다. 프록시는 정상 반환만 보므로 커밋이다.
- `d` — 두 규칙이 모두 맞는다. **던져진 예외의 타입에 더 가까운 규칙**이 쓰인다. `CouponExpiredException` 은 `noRollbackFor` 가 적은 바로 그 타입이고 `Exception` 은 그 부모다. `noRollbackFor` 가 쓰여 커밋된다.
- `e` — 적힌 규칙은 쓰이지 않는다. 던져진 것은 `IllegalStateException` 이고 `noRollbackFor = CouponExpiredException.class` 에 맞지 않는다. 맞는 규칙이 없으면 기본 규칙으로 가고, unchecked 이므로 롤백이다.
- `a` 같은 자리를 없애려면 `rollbackFor` 를 메서드마다 적거나, `@EnableTransactionManagement(rollbackOn = RollbackOn.ALL_EXCEPTIONS)` 로 기본 규칙을 바꾼다.

### 4. (가) `UnexpectedRollbackException` · `[audit]` (나) 정상 반환 · `[audit, order]` (다) `IllegalStateException` · `[]` (라) 정상 반환 · `[audit]`

**출력**

```text
===== 명령: java q4.Q4Propagation 2>/dev/null =====
  (가) caseA()  UnexpectedRollbackException    남은 행: [audit]
  (나) caseB()  정상 반환                          남은 행: [audit, order]
  (다) caseC()  IllegalStateException          남은 행: []
  (라) caseD()  정상 반환                          남은 행: [audit]
```

(질문의 소스에 설정과 네 메서드를 부르는 `main` 을 더해 돌렸다.)

**왜 그런가**

- 호출마다 **트랜잭션이 몇 개인가**부터 센다.
- (가) 트랜잭션은 둘이다 — `caseA` 가 연 것과 `audit.requiresNew()` 가 따로 연 것. `audit` 은 제 트랜잭션에서 바로 커밋됐다. `stock.required()` 는 `caseA` 의 트랜잭션에 참여했고, 예외로 끝나면서 그 트랜잭션에 "롤백만 된다"는 표시를 남겼다. `caseA` 가 예외를 잡았으므로 `'done'` 을 넣는 줄은 **실행된다**. 그러나 메서드가 돌아온 뒤 커밋하려는 프록시가 표시를 보고 롤백하고 `UnexpectedRollbackException` 을 던진다. `order` · `stock` · `done` 은 사라지고 따로 커밋된 `audit` 만 남는다.
- (나) 트랜잭션은 하나다. `stock.nested()` 는 세이브포인트를 찍고 돌았고, 실패하자 **세이브포인트까지만** 되돌렸다. 바깥의 트랜잭션에는 표시가 남지 않는다. 그 뒤의 `audit.required()` 는 같은 트랜잭션에 참여했고 모두 함께 커밋됐다.
- (가)와 (나)가 다른 까닭이 이것이다. `REQUIRED` 로 참여한 안쪽의 실패는 트랜잭션 전체를 롤백으로 묶고, `NESTED` 의 실패는 제 몫만 되돌린다. 예외를 잡았는가는 같았다.
- (다) 트랜잭션은 하나다. `audit.nested()` 는 성공했지만 세이브포인트는 같은 트랜잭션 안에 있다. 바깥이 예외로 롤백되면 함께 사라진다. 바깥이 실패해도 남아야 하는 기록이면 `REQUIRES_NEW` 여야 한다.
- (라) `caseD` 에는 `@Transactional` 이 없다. 두 호출은 **저마다 새 트랜잭션**을 열고 닫는다. `stock.required()` 의 트랜잭션은 제 예외로 롤백됐고, `audit.required()` 의 트랜잭션은 커밋됐다. 참여한 것이 없으니 `UnexpectedRollbackException` 도 없다.

### 5. (가) 정상 반환 · `[a]` (나) `TransactionTimedOutException` · `[]` (다) 정상 반환 · `[c, summary]` (라) `TransactionTimedOutException` · `[]`

**출력**

```text
===== 명령: java q5.Q5Timeout 2>/dev/null =====
  (가) settleA()    정상 반환                          남은 행: [a]
  (나) settleB()    TransactionTimedOutException   남은 행: []
  (다) settleC()    정상 반환                          남은 행: [c, summary]
  (라) summarize()  TransactionTimedOutException   남은 행: []
```

(질문의 소스에 설정과 네 호출을 하는 `main` 을 더해 돌렸다.)

**왜 그런가**

- `timeout` 은 메서드를 끊는 장치가 아니라 **기한**이다. 이 구성(`JdbcTemplate` 과 `DataSourceTransactionManager`)에서 기한은 **다음 SQL 을 만들 때** 검사된다.
- (가) `INSERT` 는 기한 안에 끝났다. 그 뒤 1.5초를 기다려 기한을 넘겼지만 **실행할 SQL 이 더 없다**. 검사할 자리가 없어 그대로 커밋됐다.
- (나) 1.5초를 먼저 쓰고 `INSERT` 를 하려 했다. 문장을 만들 때 남은 시간이 없어 `TransactionTimedOutException` 이 났고 롤백됐다. (가)와 다른 것은 기다린 시간이 아니라 **기한 뒤에 SQL 이 있는가**다.
- (다) `settleC` 에는 `timeout` 이 없다. `report.summarize()` 는 `REQUIRED` 로 그 트랜잭션에 **참여**한다. 참여하는 쪽의 `timeout` 은 조용히 무시된다. 기한이 없으니 1.5초 뒤의 `INSERT` 도 통과하고 둘 다 커밋됐다.
- (라) 같은 `summarize()` 를 트랜잭션 없이 불렀다. 이번에는 **새 트랜잭션을 여는 쪽**이라 `timeout = 1` 이 걸리고, (나)와 같은 꼴로 실패한다. 이미 있는 트랜잭션에 참여하면 `timeout` · `readOnly` · `isolation` 은 모두 무시된다.
- 외부 호출을 기다리는 시간은 이 속성으로 막히지 않는다. 호출을 트랜잭션 밖으로 빼고 그쪽에 제한 시간을 건다.

### 6. (가) `IllegalStateException` · `[d1, d2]` (나) `IllegalStateException` · `[]` (다) 정상 반환 · `[]` — 템플릿에는 프록시가 없다

**출력**

```text
===== 명령: java q6.Q6Template 2>/dev/null =====
  (가) runDeclared()      IllegalStateException    남은 행: [d1, d2]
  (나) runTemplate()      IllegalStateException    남은 행: []
  (다) runMarked()        정상 반환                    남은 행: []
       saveAll() 을 밖에서   IllegalStateException    남은 행: []
```

(질문의 소스에 설정과 세 메서드를 부르는 `main` 을 더해 돌렸다. 넷째 줄은 견주려고 `saveAll()` 을 다른 빈에서 직접 부른 것이다.)

**왜 그런가**

- (가) `runDeclared()` 에는 `@Transactional` 이 없고, 그 안의 `saveAll()` 은 자기 호출이다. 프록시를 거치지 않으므로 `saveAll` 의 `@Transactional` 은 읽히지 않는다. 두 `INSERT` 는 저마다 자동 커밋으로 확정됐고 예외는 아무것도 되돌리지 못했다. 같은 `saveAll()` 을 밖에서 부르면 롤백된다(넷째 줄).
- (나) `TransactionTemplate` 은 콜백을 직접 감싼다. 프록시가 없으니 누가 불렀는가와 상관없다. 콜백이 예외를 던지자 롤백하고 그 예외를 그대로 내보냈다.
- (가)를 고치는 길 — ① `saveAll()` 을 다른 빈으로 옮겨 호출이 프록시를 거치게 한다 ② (나)처럼 `TransactionTemplate` 으로 감싼다. `runDeclared()` 에 `@Transactional` 을 다는 것도 이 경우에는 통하지만, 트랜잭션이 `runDeclared` 전체로 넓어진다.
- (다) `'m2'` 는 남지 않는다. `setRollbackOnly()` 는 그 자리에서 멈추게 하지 않는다 — 표시만 한다. 콜백은 끝까지 돌아 `m2` 를 넣지만, 콜백이 끝난 뒤 템플릿이 표시를 보고 트랜잭션 전체를 롤백한다. 예외는 없다.

### 7. (가) A C B D · 정상 반환 · `[member]` (나) A C B E · `IllegalArgumentException` · `[]` (다) A C B · 정상 반환 · `[]`

**출력**

```text
===== 명령: java q7.Q7Events 2>/dev/null =====
-- (가) signup("kim@example.com")
A
C
B
D
  호출한 쪽: 정상 반환 · 남은 행: [member]
-- (나) signup("")
A
C
B
E
  호출한 쪽: IllegalArgumentException · 남은 행: []
-- (다) resend("kim@example.com")
A
C
B
  호출한 쪽: 정상 반환 · 남은 행: []
```

(질문의 소스에 설정과 세 호출을 하는 `main` 을 더해 돌렸다.)

**왜 그런가**

- `@EventListener`(C)는 이벤트를 낸 **그 줄에서** 돈다. 그래서 언제나 A 와 B 사이다. 이때는 트랜잭션이 커밋될지 아직 모른다.
- `@TransactionalEventListener` 는 이벤트를 붙잡아 두었다가 트랜잭션이 끝나는 단계에 돌린다. 기본 단계는 커밋 뒤다. 그래서 D 는 `signup` 의 마지막 줄(B)보다 뒤, 호출한 쪽으로 돌아오기 전이다.
- (가) 커밋됐으므로 D 가 돌았고 `AFTER_ROLLBACK` 인 E 는 돌지 않았다. `sendMail` 이 던진 예외는 **호출한 쪽에 가지 않는다**. 커밋 뒤의 리스너가 던진 예외는 로그로만 남는다. `signup` 은 정상 반환이고 회원 행은 남았다 — 메일은 나가지 않았는데 가입은 성공으로 답한다.
- (나) `signup` 이 unchecked 예외로 끝나 롤백됐다. D 는 돌지 않고 E 가 돌았다. C 는 이미 돌았다 — 롤백될 가입을 세었다.
- (다) `resend` 에는 트랜잭션이 없다. **D 와 E 가 찍히지 않는다.** 트랜잭션 없이 낸 이벤트는 트랜잭션에 묶인 리스너에 가지 않고 버려진다. C 만 돈다. 오류는 없다. 트랜잭션이 없을 때도 돌게 하려면 리스너에 `fallbackExecution = true` 를 준다.

### 8. `POST /reservations` 는 S1 S2 X1 · 409 · `[]`, `POST /tickets` 는 C2 · 406 · `[reservation]` — 커밋은 서비스가 돌아올 때 끝난다

**출력**

```text
===== 명령: java q8.Q8Request 2>/dev/null =====
-- POST /reservations
S1
S2
X1
  → 상태 409 · 본문 rolled back · 남은 행: []
-- POST /tickets
C2
  → 상태 406 · 본문 (컨테이너의 오류 쪽) · 남은 행: [reservation]
```

(질문의 소스에 설정과 내장 Tomcat 을 띄워 두 요청을 보내는 `main` 을 더해 돌렸다. HTML 오류 쪽의 본문은 글자로 바꿔 찍게 했다.)

**왜 그런가**

- 트랜잭션은 `@Transactional` 메서드의 프록시 호출과 수명이 같다. 컨트롤러가 서비스를 부르는 줄에서 열리고, 그 줄이 돌아올 때 커밋되거나 롤백된다.
- `POST /reservations` — `notifyHost()` 는 `REQUIRED` 로 참여했고 예외로 끝나 트랜잭션에 롤백 표시를 남겼다. `reserveAndNotify` 는 예외를 잡고(S1) 끝까지 갔다(S2). 그런데 메서드가 돌아온 뒤 프록시가 커밋하려다 표시를 보고 롤백하고 `UnexpectedRollbackException` 을 던진다.
- 그래서 예외는 **컨트롤러의 `reservations.reserveAndNotify()` 줄에서** 나온다. 서비스의 어느 줄도 아니다. C1 은 찍히지 않는다. 컨트롤러 안의 `@ExceptionHandler` 가운데 타입이 맞는 `onRollback` 이 받는다(X1). 서비스 안에서 잡힌 `IllegalStateException` 은 컨트롤러까지 오지 않았으므로 X2 는 찍히지 않는다. 행은 하나도 남지 않는다.
- `POST /tickets` — `reserve()` 가 돌아왔을 때 행은 이미 커밋돼 있다(C2). 그 뒤 `Ticket` 을 본문으로 쓰려는데 쓸 변환기가 없어 406 이 됐다. **반환값을 쓰는 일은 커밋 뒤**이므로 이 실패는 커밋을 되돌리지 못한다.
- 클라이언트는 406 을 실패로 보고 같은 요청을 다시 보낼 수 있다. 그러면 예약 행이 **하나 더** 들어간다. 응답이 실패로 보여도 쓰기는 끝났을 수 있으므로, 다시 보내도 한 번만 반영되게 만드는 장치가 따로 있어야 한다.

### 9. ① ⑤ 는 문서의 보장, ② ③ 은 구현(이 판), ④ 는 문서의 문장과 이 PC의 관찰이 다르다

**왜 그런가**

- ① **문서의 보장** — 참조 문서 「Using @Transactional」과 `@Transactional` 의 Javadoc 이 기본 규칙(`RuntimeException` 과 `Error` 만 롤백)을 적는다.
- ② **구현(이 판)** — 문서는 매니저 빈이 있어야 한다고 적을 뿐 없을 때 언제 실패하는지는 적지 않는다. 이 판의 `TransactionAspectSupport` 가 매니저를 호출 때 찾기 때문에 그렇게 된다.
- ③ **구현(이 판)** — `TransactionTimedOutException` 의 Javadoc 은 연산을 하려 할 때 기한을 본다고만 적는다. 연산이 더 없으면 커밋된다는 말은 없다. 그것은 `JdbcTemplate` 과 `DataSourceUtils` 만 기한을 보고 커밋하는 길은 보지 않는 소스에서 온다. 다른 데이터 접근 기술이나 다른 매니저에서는 다시 본다.
- ④ **문서와 관찰이 다르다** — `@TransactionalEventListener` 와 `TransactionSynchronization` 의 Javadoc 은 그렇게 적는다. 그런데 이 판의 `DataSourceTransactionManager` 와 H2 에서는 그 행이 **남았다**. 매니저가 정리하며 연결의 자동 커밋을 되돌릴 때 JDBC 가 진행 중인 것을 커밋하기 때문이다.
- ⑤ **문서의 보장** — `@Transactional.readOnly` 의 Javadoc 이 힌트일 뿐이라고 적는다. H2 에서 쓰기가 성공한 것은 그 문장 안의 일이다.
- 달랐던 것은 ④ 다. 이런 자리에서는 **어느 쪽에도 기대지 않는 코드**를 적는다 — 커밋 뒤에 DB 에 쓸 일이면 리스너에 `@Transactional(propagation = Propagation.REQUIRES_NEW)` 를 달아 제 트랜잭션에서 쓴다. 그러면 문서의 말대로인 구성에서도, 이 PC 같은 구성에서도 결과가 같다.

## 실행 환경

출력은 Spring Framework 7.1.1 · H2 2.6.260 · JDK 21(Temurin 21.0.5) · Ubuntu 24.04.5 LTS 에서 Spring Boot 없이 `DataSourceTransactionManager` 와 `JdbcTemplate` 으로 실제로 돌려 받은 것이다(8번은 Tomcat 11.0.30). 표준 출력만 실었고 글자는 고치지 않았다. 질문의 소스에 찍는 줄을 더해 돌린 곳은 그 자리에 적었다. "남은 행"은 호출이 끝난 뒤 트랜잭션 밖의 다른 연결로 읽은 것이다. 9번은 돌린 것이 아니라 정리 글의 「구현 세부사항 대 언어 보장」 표에서 온다.
