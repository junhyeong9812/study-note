# database/60-stored-procedures-and-triggers — 저장 프로시저와 트리거: 로직을 DB 안에 둘 때 얻는 것과 치르는 것 — 정리 (힌트)

## 해결하는 문제

이체 한 건을 앱이 처리한다. 앱은 문장을 하나씩 보내고 답을 기다린다. 같은 테이블을 고치는 프로그램은 앱만이 아니다.

```text
  웹 앱 ────(문장 6개 = 왕복 6번)────┐
  정산 배치 ──(UPDATE 만 보냄)────────┼──> account · ledger
  운영자 콘솔 ─(손으로 UPDATE)────────┘
       │
       ├ 왕복마다 네트워크를 건너간다          -> 문장 수만큼 지연이 쌓인다
       ├ "잔액을 고치면 원장에 한 줄"은 앱 코드에만 있다
       └ 배치와 콘솔은 그 코드를 지나지 않는다  -> 원장에 없는 잔액 변화가 생긴다
```

- 문제는 둘이다. 여러 문장으로 된 일 하나가 왕복 수만큼 느려진다. 그리고 "이 테이블이 바뀌면 이것도 해야 한다"는 규칙이 쓰는 프로그램마다 따로 있어서 하나가 빠뜨리면 지켜지지 않는다.

쉬운 예: 은행 창구에서 손님이 금고 앞까지 여섯 번 오가는 대신 이체 신청서 한 장을 낸다. 직원이 안에서 여섯 가지 일을 하고 결과만 알려 준다. 금고 문에는 기록 장치가 달려 있어서 누가 어떤 까닭으로 열든 연 기록이 남는다.

똑같은 구조다.\
신청서가 **저장 프로시저**다. 절차를 이름 붙여 DB 서버에 저장해 두고 호출 한 번으로 실행한다. 기록 장치가 **트리거**다. 테이블에 붙여 두면 행이 바뀔 때 DB가 스스로 함수를 부른다.

실무 예:
- 이체 API의 지연이 DB까지의 왕복 수에 비례해 늘어난다. 로직을 DB로 옮기자 줄었다.
- 반대쪽: `INSERT` 한 줄이 3초 걸린다. 코드에는 그 한 줄뿐인데 테이블에 트리거가 다섯 개 붙어 있었다.

이 주제의 자리: [04번](../04-sql-joins-and-aggregation/2-summary.md)과 [05번](../05-window-functions-and-cte/2-summary.md)은 문장 **하나**로 묻는 법을 다뤘다. 이 글은 문장 여럿과 조건 · 반복을 DB 안에 저장해 두는 두 가지 수단을 다룬다. 뒤의 [50번](../50-temporal-and-bitemporal-tables/2-summary.md)(이력 트리거) · [61번](../61-database-roles-privileges-and-encryption/2-summary.md)(정의자 권한 함수) · [domain-modeling/24번](../../domain-modeling/24-double-entry-ledger/2-summary.md)(제약 트리거)은 트리거와 함수를 이미 쓴다. 그 글들이 전제하는 "트리거는 언제, 누구의 권한으로, 어느 트랜잭션에서 실행되나"가 이 글이다.

> 제품 한정: 문법과 동작은 **PostgreSQL 19**(2026-11-19 릴리스)의 것이다. 저장 로직의 언어는 제품마다 다르다. MySQL 문서는 열지 못해 적지 않았다.

## 동작·원리

### 1. 로직을 둘 수 있는 자리

```text
  자리              누가 부르나              건너뛸 수 있나           코드를 읽는 사람에게
  앱 코드           앱                       다른 프로그램은 안 지남   보인다
  저장 루틴         앱이 CALL · SELECT 로     부르지 않으면 안 돈다     호출은 보이고 몸은 DB 에 있다
  트리거            DB 가 스스로             못 건너뛴다(예외는 7절)   문장에 흔적이 없다
  선언 제약         DB 가 스스로             못 건너뛴다(외래 키는 7절)  스키마에 적혀 있다
```

- *루틴(routine)*: 함수와 프로시저를 함께 부르는 말이다(36.4).
- *PL/pgSQL*: PostgreSQL에 기본으로 들어 있는 절차 언어. SQL에 변수 · `IF` · `LOOP` · 예외 처리를 더한다(41.1). 이 글의 루틴은 모두 이 언어로 썼다.
- 아래로 갈수록 "빠뜨릴 수 없음"이 강해지고, 문장만 보고는 무슨 일이 일어나는지 알기 어려워진다. 이 맞바꿈이 글 전체의 줄기다.
- 선언 제약(`CHECK` · 외래 키 · `UNIQUE`)은 [02번](../02-keys-and-constraints/2-summary.md)이 다뤘다. 여기는 가운데 두 줄이다.

### 2. 함수와 프로시저 — 무엇이 다른가

```sql
CREATE PROCEDURE transfer(p_src int, p_dst int, p_amount bigint)
LANGUAGE plpgsql AS $$
DECLARE
  v_balance bigint;
BEGIN
  SELECT balance INTO v_balance FROM account WHERE id = p_src FOR UPDATE;
  IF v_balance < p_amount THEN
    RAISE EXCEPTION 'insufficient balance: % < %', v_balance, p_amount;
  END IF;
  UPDATE account SET balance = balance - p_amount WHERE id = p_src;
  UPDATE account SET balance = balance + p_amount WHERE id = p_dst;
  INSERT INTO ledger (src, dst, amount) VALUES (p_src, p_dst, p_amount);
END;
$$;

CALL transfer(1, 2, 10);
```

- 이 예는 짧게 하려고 검사를 줄였다. 실제로 쓰려면 계좌가 있는지와 금액이 0보다 큰지도 봐야 한다. 없는 계좌에서 보내면 `v_balance`가 null이라 `IF`가 참이 되지 않고, 받는 쪽의 잔액만 늘어난다(실험에서 확인).
- *프로시저*: 함수와 비슷한 객체다. 문서(36.4)가 드는 차이는 셋이다.
  - 함수는 쿼리의 일부로 불린다(`SELECT f(x)`). 프로시저는 `CALL`로 따로 불린다.
  - 프로시저는 함수값을 돌려주지 않는다. 대신 출력 매개변수로 값을 내보낼 수 있다.
  - 프로시저는 실행 도중에 트랜잭션을 커밋하거나 롤백할 수 있다. 함수는 못 한다(3절).
- 몸 안의 `BEGIN … END`는 블록의 경계다. 트랜잭션을 여는 `BEGIN`과 뜻이 다르다(41.8).
- 루틴을 쓰면 무엇이 줄어드는지를 문서(41.1.1)는 셋으로 적는다. 클라이언트와 서버 사이의 추가 왕복, 클라이언트에 필요 없는 중간 결과의 전송, 여러 번의 쿼리 파싱이다.
  - *왕복(round trip)*: 클라이언트가 문장을 보내고 답을 받는 한 번. 문장마다 네트워크 지연이 한 번씩 든다. 왕복을 줄이는 일반적인 방법은 [reliability/40번](../../reliability/40-batching-and-round-trips/2-summary.md).

### 실험: 문장 여섯 번과 CALL 한 번

같은 이체를 두 가지로 보냈다. (가)는 `BEGIN` · 잔액 조회(`FOR UPDATE`) · `UPDATE` 둘 · `INSERT` · `END`의 여섯 문장이고, (나)는 위 `transfer`의 `CALL` 한 문장이다. `pgbench`로 클라이언트 하나가 8초 동안 되풀이했다.

(실험, PostgreSQL 19.0 PGDG 꾸러미 · Ubuntu 24.04 x86_64 · pgbench 클라이언트 1 · 조건마다 3회의 범위, 2026-12-31)

```text
조건                                       (가) 문장 6개          (나) CALL 1개
유닉스 소켓 · 커밋마다 디스크 flush(기본)    2.99 ~ 3.31 ms        2.86 ~ 2.89 ms
유닉스 소켓 · synchronous_commit = off      0.162 ~ 0.165 ms      0.049 ~ 0.052 ms
왕복을 늦추는 중계기 · 커밋 flush(기본)      18.6 ~ 19.2 ms        5.39 ~ 5.70 ms
```

- 첫 줄에서 둘은 거의 같다. 이 기기에서는 커밋의 디스크 flush가 약 2.8 ms(둘째 줄과의 차)여서 왕복 다섯 번을 아낀 0.1 ms가 묻혔다.
- 둘째 줄처럼 flush를 빼면 (나)가 3배쯤 빠르다. 줄어든 왕복 하나에 약 0.02 ms씩이다(두 값의 차를 다섯으로 나눈 값). 이 값이 모두 왕복은 아니다. `pgbench -M prepared`로 준비된 문장을 쓰게 하자 (가)가 0.109 ~ 0.115 ms로 줄어, 차이의 절반쯤은 문장마다의 파싱과 계획이었다.
- 셋째 줄은 루프백 TCP 사이에 바이트를 늦게 넘기는 중계기(Python 3.12)를 두었다. 왕복 하나에 약 2.6 ms가 더해졌고((가)와 (나) 각각의 늘어난 시간을 왕복 수로 나눈 값), 지연은 왕복 수를 따라 늘었다. (가)가 3.4배쯤 느리다.
- 그래서 프로시저의 값은 "왕복 지연 × 줄어든 왕복 수"가 나머지 비용에 견주어 클 때 크다. 앱과 DB가 같은 기기에 있거나 문장이 하나뿐이면 얻는 것이 적다.

### 3. 프로시저 안의 트랜잭션 — COMMIT을 할 수 있는 조건

- `CALL`로 부른 프로시저와 `DO` 블록은 `COMMIT` · `ROLLBACK`으로 트랜잭션을 끝낼 수 있다. 끝내면 새 트랜잭션이 자동으로 시작된다(41.8). 큰 일을 묶음마다 커밋하며 진행할 때 쓴다.
- 조건이 붙는다.
  - `CALL`이 명시적 트랜잭션 블록 안에 있으면 안 된다(CALL 문서의 Notes).
  - 호출 사슬이 `CALL` → `CALL`로만 이어져야 한다. 가운데 `SELECT 함수()`가 끼면 그 아래에서는 못 한다(41.8).
  - `SECURITY DEFINER`이거나 `SET` 절이 붙은 프로시저는 못 한다(CREATE PROCEDURE 문서).
- *예외 블록*: `BEGIN … EXCEPTION WHEN … END`. 블록 안에서 오류가 나면 그 블록이 DB에 한 변화만 되돌리고 계속 간다. 안에서는 서브트랜잭션으로 구현되므로 그 블록 안에서는 트랜잭션을 끝낼 수 없다(41.8). 문서는 예외 블록이 드나드는 비용이 훨씬 크니 필요 없이 쓰지 말라고 적는다(41.6.8).

(실험, 위와 같은 환경, 2026-12-31 — `job` 10행. `mark_done(3)`은 행을 차례로 `done`으로 바꾸며 3행마다 `COMMIT`하고, 8번 행에서 예외를 던지게 했다. 원출력에서 줄을 골라 실었다)

```text
CALL mark_done(3);
ERROR:  job 8 is broken
SELECT … FROM job;                         -- done 6 · not_done 4
BEGIN; CALL mark_done(3);
ERROR:  invalid transaction termination
SELECT f_commit();                         -- 몸이 COMMIT 한 줄인 함수
ERROR:  invalid transaction termination
CALL p_commit_definer();                   -- SECURITY DEFINER 프로시저
ERROR:  invalid transaction termination
```

- 오류가 났는데 6행은 바뀐 채로 남았다. 앞의 두 묶음은 이미 커밋됐고 7번 행만 되돌려졌다. 중간 커밋을 쓰는 프로시저는 **절반만 끝난 상태에서 다시 불러도 되게** 써야 한다(위 프로시저는 `WHERE NOT done`으로 남은 행만 집는다).
- 앱의 트랜잭션 안에서 부르면 중간 커밋은 실패한다. 드라이버나 프레임워크가 트랜잭션을 자동으로 여는 설정이면 이 오류를 만난다. 트랜잭션 경계는 [24번](../24-transaction-boundaries-in-app-code/2-summary.md).

### 4. 트리거 — 언제, 몇 번 실행되나

```text
  UPDATE item SET … WHERE id <= 2          (두 행이 바뀐다)

  ① BEFORE STATEMENT   한 번                문장이 한 변화가 아직 보이지 않는다
  ② 행 1: BEFORE ROW → 제약 검사 · 행 쓰기   NEW 를 고치거나 그 행을 건너뛰게 할 수 있다
     행 2: BEFORE ROW → 제약 검사 · 행 쓰기
  ③ AFTER ROW  행 1, 행 2                   문장의 끝에 모아서. 문장이 한 변화가 다 보인다
  ④ AFTER STATEMENT    한 번                바뀐 행 전체를 전이 테이블로 볼 수 있다
```

- *트리거*: 어떤 종류의 조작이 일어날 때마다 DB가 정해진 함수를 스스로 실행하라는 지정이다(37.1). 함수를 먼저 만들고(`RETURNS trigger`, 인자 없음) `CREATE TRIGGER`로 테이블에 붙인다.
- *행 수준(`FOR EACH ROW`)*: 바뀌는 행마다 한 번. *문장 수준(`FOR EACH STATEMENT`)*: 문장마다 한 번. 문장 수준은 바뀐 행이 0개여도 실행된다(37.1). 둘 다 적지 않으면 문장 수준이다(CREATE TRIGGER).
- `BEFORE` 행 트리거는 그 행을 쓰기 직전에, `AFTER` 행 트리거는 문장의 끝에 실행된다(37.1).
- *`NEW` · `OLD`*: 행 트리거 함수가 받는 새 행과 옛 행. `INSERT`에서는 `OLD`가, `DELETE`에서는 `NEW`가 null이다(41.10.1).
- `BEFORE` 행 트리거의 **반환값이 그 행의 운명을 정한다**(37.1).
  - `NEW`를 돌려주면 그 값이 저장된다. 그래서 `NEW`를 고쳐 돌려주면 저장될 값이 바뀐다.
  - `NULL`을 돌려주면 그 행의 조작을 건너뛴다. 오류가 아니다.
  - `AFTER` 행 트리거의 반환값은 무시된다.
- 같은 사건에 트리거가 여럿이면 **이름의 알파벳 차례**로 실행되고, `BEFORE`에서는 앞 트리거가 돌려준 행이 다음 트리거의 입력이 된다(37.1). SQL 표준은 만든 차례인데 PostgreSQL은 이름 차례다(CREATE TRIGGER의 Compatibility).
- 문서(37.1)는 쓰임을 이렇게 나눈다. `BEFORE` 행 트리거는 들어갈 값을 검사하거나 고치는 데, `AFTER` 행 트리거는 다른 테이블로 변화를 퍼뜨리거나 다른 테이블과 맞는지 검사하는 데 쓴다. `AFTER`는 행의 최종 값을 보는 것이 확실하고 `BEFORE`는 뒤에 다른 `BEFORE` 트리거가 더 있을 수 있기 때문이다.

### 실험: 실행 차례와 반환값

`item`에 네 종류의 트리거를 붙여 이름 · 시점 · 수준을 `RAISE NOTICE`로 찍었다. 그 뒤 `member`의 `BEFORE` 트리거 함수의 마지막 줄만 바꿔 가며 같은 `INSERT`를 보냈다.

(실험, 위와 같은 환경, 2026-12-31 — 원출력에서 줄을 골라 실었다)

```text
UPDATE item SET price = price + 1 WHERE id <= 2;
NOTICE:  t1_before_stmt BEFORE STATEMENT (id=-)
NOTICE:  t2_before_row BEFORE ROW (id=1)
NOTICE:  t2_before_row BEFORE ROW (id=2)
NOTICE:  t3_after_row AFTER ROW (id=1)
NOTICE:  t3_after_row AFTER ROW (id=2)
NOTICE:  t4_after_stmt AFTER STATEMENT (id=-)
UPDATE item SET price = price + 1 WHERE id = 999;       -- 맞는 행이 없다
NOTICE:  t1_before_stmt BEFORE STATEMENT (id=-)
NOTICE:  t4_after_stmt AFTER STATEMENT (id=-)
UPDATE 0

INSERT INTO member (id, email) VALUES (1, 'kim@example.com');
INSERT 0 0                                              -- 함수의 끝이 RETURN NULL
ERROR:  control reached end of trigger procedure without RETURN     -- RETURN 이 없음
INSERT 0 1                                              -- 함수의 끝이 RETURN NEW
```

- `BEFORE` 행 트리거가 두 행 모두에 실행된 뒤에 `AFTER` 행 트리거가 실행됐다. 행마다 번갈아 실행되지 않는다.
- `RETURN NULL`인 `BEFORE` 트리거는 **오류 없이** 행을 버렸다. 클라이언트가 받는 것은 `INSERT 0 0`뿐이다.
- 값을 10 더하는 트리거와 2배 하는 트리거를 같은 `INSERT`에 붙이면, 100을 넣었을 때 이름이 `a_add10` · `b_double`이면 220, `b_double` · `c_add10`이면 210이 저장됐다. 이름을 바꾸는 것만으로 결과가 달라진다.

### 5. 트리거는 문장과 같은 트랜잭션에서, 문장을 보낸 역할로 실행된다

- 트리거는 자신을 일으킨 문장과 같은 트랜잭션의 일부로 실행된다. 문장이나 트리거 가운데 하나가 오류를 내면 둘의 효과가 함께 되돌려진다(37.1). 이것이 트리거의 값이다. 트리거가 실행되는 한(7절) "잔액이 바뀌었는데 원장 줄이 없다"가 생기지 않는다.
- 같은 까닭으로 트리거가 느리면 문장이 느리고, 트리거가 잡은 잠금은 그 트랜잭션이 끝날 때까지 간다. 잠금은 [15번](../15-two-phase-locking-and-deadlock/2-summary.md).
- 트리거 함수는 그 사건을 일으킨 역할의 권한으로 실행된다. 함수가 `SECURITY DEFINER`이면 함수 소유자의 권한이다(37.1). 정의자 권한 함수에서 챙길 것은 [61번](../61-database-roles-privileges-and-encryption/2-summary.md) 5절.
- 테이블에 트리거를 만들려면 그 테이블의 `TRIGGER` 권한과 함수의 `EXECUTE` 권한이 있어야 한다(CREATE TRIGGER의 Notes).

(실험, 위와 같은 환경, 2026-12-31 — `product`의 가격이 바뀌면 `price_audit`에 한 줄을 넣는 `AFTER UPDATE OF price … WHEN (OLD.price IS DISTINCT FROM NEW.price)` 트리거. 원출력에서 줄을 골라 실었다)

```text
UPDATE product SET price = 110 WHERE id = 1;       -- 감사 1줄
UPDATE product SET price = price WHERE id = 2;     -- UPDATE 1, 감사는 그대로 1줄
BEGIN; UPDATE product SET price = 120 WHERE id = 1;
SELECT count(*) FROM price_audit;                  -- 2
ROLLBACK;
SELECT count(*) FROM price_audit;                  -- 1
UPDATE product SET price = 5000 WHERE id = 1;      -- 감사 테이블의 CHECK 에 걸리게 했다
ERROR:  new row for relation "price_audit" violates check constraint "no_big"
CONTEXT:  SQL statement "INSERT INTO price_audit (product_id, old_price, new_price, by_role)
  VALUES (OLD.id, OLD.price, NEW.price, current_user)"
PL/pgSQL function audit_price() line 3 at SQL statement
SELECT price FROM product WHERE id = 1;            -- 110 (바뀌지 않았다)

UPDATE product SET price = 140 WHERE id = 1;       -- 감사 테이블 권한이 없는 app_rw 가 실행
ERROR:  permission denied for table price_audit
```

- 롤백하자 감사 줄도 사라졌고, 감사 줄을 못 넣자 가격도 바뀌지 않았다. 에러의 `CONTEXT`에 트리거 함수의 이름과 줄 번호가 나온다. 문장에는 없는 테이블 이름이 에러에 보이면 트리거를 의심한다.
- 마지막 줄: 앱 역할에 감사 테이블의 권한이 없으면 원래 문장이 실패한다. 함수를 `SECURITY DEFINER`로 바꾸자 앱 역할은 감사 테이블을 읽지 못하면서도 줄은 남았다. 이때 함수 안의 `current_user`는 함수 소유자다(9.28). 실험에서 `current_user`는 `postgres`, `session_user`는 `app_rw`였다. "누가"를 남길 때는 `session_user`를 쓴다.
- 트리거가 할 일은 **같은 트랜잭션으로 되돌릴 수 있는 것**에 한한다. 메일이나 다른 서비스의 호출은 롤백으로 되돌릴 수 없다. 그런 일은 트리거나 앱이 같은 트랜잭션에서 "보낼 것" 테이블에 행을 넣고 커밋 뒤에 따로 보낸다 — [distributed/16번](../../distributed/16-outbox-and-dual-write/2-summary.md).

### 6. 행마다와 문장마다 — 트리거의 비용

- 행 트리거는 바뀐 행 수만큼 함수를 부른다. `AFTER` 행 트리거는 행마다 사건을 문장의 끝까지 쌓아 둔다. 문서는 까닭이 없으면 `BEFORE` 쪽이 그 정보를 문장의 끝까지 간직하지 않아 더 효율적이라고 적는다(37.1).
- *`WHEN` 조건*: 트리거를 실행할지 정하는 식. `AFTER` 트리거에서는 조건이 거짓이면 사건을 쌓지도 않는다. 많은 행을 고치는데 일부에만 트리거가 필요하면 크게 빨라질 수 있다(37.1).
- `UPDATE OF 열`은 그 열이 `SET`에 **적혀 있으면** 실행된다. `SET x = x`처럼 값이 그대로여도 실행된다(CREATE TRIGGER의 Notes). 값이 바뀐 때만 고르려면 `WHEN (OLD.x IS DISTINCT FROM NEW.x)`를 붙인다(5절의 실험).
  - 거꾸로 값이 바뀌었는데 실행되지 않을 수도 있다. `BEFORE UPDATE` 트리거가 바꾼 열은 `SET`에 적힌 것으로 치지 않는다(CREATE TRIGGER의 Notes). 실험에서 `BEFORE` 트리거가 할인 열로 가격을 계산하는 테이블에 `SET discount = 30`을 보내자 가격은 100에서 70이 됐는데 `AFTER UPDATE OF price` 감사는 0줄이었다. `OF price`를 빼고 `WHEN`만 두자 남았다.
- *전이 테이블(transition table)*: 문장이 바꾼 행 전체를 읽기 전용 임시 테이블처럼 보여 주는 것. `REFERENCING OLD TABLE AS … NEW TABLE AS …`로 이름을 준다. `AFTER` 트리거에만 쓸 수 있다(CREATE TRIGGER). 문장 수준 트리거가 "무엇이 바뀌었나"를 한 번의 집합 연산으로 처리하게 해 준다.

(실험, 위와 같은 환경, 2026-12-31 — `stock` 20만 행 전체를 `UPDATE`. 감사 트리거는 바뀐 행마다 `stock_audit`에 한 줄을 넣는다. 잴 때마다 테이블을 새로 만들었다. 조건마다 3회의 범위)

```text
트리거 없음                                   0.55 s
AFTER … FOR EACH ROW (행마다 INSERT)          1.10 ~ 1.15 s      함수 호출 3회 합 600000 번
AFTER … FOR EACH STATEMENT + 전이 테이블       0.78 ~ 0.80 s      함수 호출 3회 합 3 번

EXPLAIN (ANALYZE, COSTS OFF, BUFFERS OFF) UPDATE stock SET qty = qty + 1 WHERE id <= 50000;   -- 행 트리거를 붙인 채
 Update on stock (actual time=129.621..129.622 rows=0.00 loops=1)
 Trigger stock_audit_r: time=144.539 calls=50000
 Execution Time: 274.797 ms
```

- 행 트리거는 두 배쯤, 문장 수준은 1.4배쯤 걸렸다. 감사 줄 20만 개를 쓰는 일 자체는 둘 다에 있다. 함수 호출 수는 문장마다 20만 대 1이다.
- `EXPLAIN ANALYZE`는 트리거마다 걸린 시간과 호출 수를 따로 적는다. `AFTER` 트리거의 시간은 `Update` 노드의 시간에 들지 않는다(14.1.2). 위에서도 노드는 130 ms인데 실행 시간은 275 ms였다. 실행 계획은 [12번](../12-query-optimizer-and-explain/2-summary.md).

### 7. 트리거가 실행되지 않는 길

"못 건너뛴다"에는 예외가 있다.

- `TRUNCATE`는 `DELETE` 트리거를 일으키지 않는다. `TRUNCATE` 트리거만 일으킨다(TRUNCATE 문서).
- *`session_replication_role`*: 세션의 설정값. 기본은 `origin`이다. `replica`이면 보통의 트리거가 실행되지 않는다. 외래 키도 트리거로 구현되어 있어 **외래 키 검사까지 꺼진다**(19.11.1). 실험에서 부모가 없는 자식 행이 들어갔고, `CHECK`와 기본 키는 그대로 막았다. 논리 복제의 적용 프로세스는 이 값이 `replica`여서 **구독자 쪽에서는 트리거가 기본으로 실행되지 않는다**(29.10). 원본에서 트리거가 만든 변화도 복제되므로 구독자에서 한 번 더 실행되면 두 번이 되기 때문이다(ALTER TABLE). 구독자에서도 실행해야 하면 `ALTER TABLE … ENABLE ALWAYS TRIGGER`로 바꾼다. 그래도 적용 프로세스는 행 트리거만 실행하고 문장 트리거는 실행하지 않는다. 처음의 테이블 복사는 `COPY`처럼 다뤄져 둘 다 실행한다(29.10. 두 클러스터 사이의 실제 발행 · 구독으로 확인). 복제는 [32번](../32-replication-leader-follower/2-summary.md).
- `ALTER TABLE … DISABLE TRIGGER`로 끈 동안에는 실행되지 않는다. 테이블의 소유자가 할 수 있다.
- `COPY FROM`은 대상 테이블의 트리거와 제약 검사를 실행한다(COPY 문서).

(실험, 위와 같은 환경, 2026-12-31 — `post`에 `INSERT` · `UPDATE` · `DELETE`를 `post_log`에 적는 행 트리거. 원출력에서 줄을 골라 실었다)

```text
INSERT 2행 + COPY 2행                       -- post_log: INSERT 4
DELETE FROM post WHERE id = 4;              -- post_log: DELETE 1
TRUNCATE post;                              -- post_log: 그대로(남은 3행이 기록 없이 사라졌다)
SET session_replication_role = replica;     -- 슈퍼유저
INSERT INTO post VALUES (10, …);            -- post_log: 그대로
ALTER TABLE post DISABLE TRIGGER post_log_t;
INSERT INTO post VALUES (11, …);            -- post_log: 그대로
SET session_replication_role = replica;     -- 앱 역할 app_rw
ERROR:  permission denied to set parameter "session_replication_role"
ALTER TABLE post DISABLE TRIGGER post_log_t;  -- app_rw
ERROR:  must be owner of table post
```

- 끄는 두 길은 소유자와 슈퍼유저에게 열려 있고 보통의 앱 역할에는 닫혀 있다. 앱이 소유자로 접속하거나, 앱 역할이 그 설정의 `SET` 권한(19.11.1)이나 테이블의 `TRUNCATE` 권한을 받으면 이 구분이 없어진다([61번](../61-database-roles-privileges-and-encryption/2-summary.md)).

### 8. 연쇄와 늦게 드러나는 오류

- *연쇄 트리거(cascading trigger)*: 트리거 함수가 실행한 문장이 다시 트리거를 일으키는 것. 단계 수에 직접적인 제한이 없고, 같은 트리거가 자신을 다시 부르는 무한 재귀를 피하는 것은 작성자의 책임이다(37.1). 실험에서 "행이 고쳐지면 그 행을 다시 고치는" 트리거는 `ERROR:  stack depth limit exceeded`로 끝났고, `WHEN (pg_trigger_depth() = 0)`을 붙이자 한 번만 실행됐다. `pg_trigger_depth()`는 지금 트리거가 몇 겹 안인지를 돌려준다(9.28). 이 조건은 재귀만 막지 않는다. **다른** 트리거가 그 테이블을 고칠 때에도 실행되지 않는다(실험에서 확인).
- PL/pgSQL은 루틴 안의 SQL을 **그 줄이 처음 실행될 때** 분석한다. 문서는 이것의 단점으로 "그 부분에 실행이 닿기 전에는 오류를 찾지 못한다"를 든다. 사소한 문법 오류만 처음에 잡힌다(41.11.2).
- 몸을 문자열로 준 루틴에 대해 DB는 인자와 반환 타입의 의존만 추적하고, 몸 안에서 쓰는 테이블과 열은 추적하지 않는다(5.16). 그래서 루틴이 쓰는 열의 이름을 바꾸거나 테이블을 지워도 DDL은 막히지 않는다. SQL 언어의 함수를 표준 꼴(`BEGIN ATOMIC … END`)로 쓰면 몸 안의 의존도 추적한다(5.16).

(실험, 위와 같은 환경, 2026-12-31 — `discount`는 할인율이 50 이상일 때만 없는 테이블 `big_discount_log`에 `INSERT`하는 함수다. 원출력에서 줄을 골라 실었다)

```text
CREATE FUNCTION discount(…)                        -- 성공
SELECT discount('NONE', 1000), discount('TEN', 1000);     -- 1000 | 900
SELECT discount('HALF', 1000);
ERROR:  relation "big_discount_log" does not exist
ALTER TABLE coupon RENAME COLUMN percent TO pct;   -- 성공
SELECT discount('TEN', 1000);
ERROR:  column "percent" does not exist
DROP TABLE price_audit;                            -- 성공(트리거 함수가 쓰는 테이블)
UPDATE product SET price = 130 WHERE id = 1;
ERROR:  relation "price_audit" does not exist
```

- 없는 테이블을 쓰는 함수가 만들어졌고, 그 갈래에 닿는 입력이 올 때까지 멀쩡했다. 감사 테이블을 지우자 **그 테이블과 상관없어 보이는** 가격 `UPDATE`가 실패하기 시작했다.
- 앱 코드라면 컴파일이나 테스트가 잡을 것을 운영의 드문 경로가 잡게 된다. 저장 로직에 테스트가 더 필요한 까닭이다.

## 쓰이는 자료구조·알고리즘

- **`AFTER` 트리거의 사건 = 문장 끝까지 쌓아 두는 큐** — 행이 바뀔 때 넣고 문장의 끝(미룬 제약 트리거는 커밋 직전)에 차례로 꺼내 실행한다. 행이 아주 많으면 이 큐가 메모리를 넘칠 수 있다(14.4.4). [data-structure/04번](../../data-structure/04-queue-deque/2-summary.md).
- **연쇄 트리거 = 호출 스택** — 트리거가 문장을, 문장이 트리거를 부르며 깊어진다. 끝나는 조건이 없으면 스택 한도에서 멈춘다. [data-structure/03번](../../data-structure/03-stack/2-summary.md).
- **예외 블록 = 서브트랜잭션(세이브포인트)** — 블록에 들어갈 때 표시를 하고 오류가 나면 그 표시까지만 되돌린다. [13번](../13-transactions-acid/2-summary.md).
- **전이 테이블 = 바뀐 행의 집합에 대한 조인** — 옛 행 집합과 새 행 집합을 키로 맞춰 한 문장으로 처리한다. [04번](../04-sql-joins-and-aggregation/2-summary.md).
- **루틴 안의 SQL = 세션마다의 준비된 문장 캐시** — 처음 실행될 때 분석해 두고 다시 쓴다(41.11.2). 캐시된 계획이 낳는 문제는 [12번](../12-query-optimizer-and-explain/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 어디에 둘지 고르는 차례

쉬운 예: 도서관에서 "한 사람이 다섯 권까지"라는 규칙을 지키게 하는 길은 여럿이다. 대출대의 직원이 세거나(앱), 대출 기계가 세거나(프로시저), 문의 감지기가 세거나(트리거), 회원증에 칸이 다섯 개뿐이다(제약). 뒤로 갈수록 빠뜨리기 어렵고, 규칙을 바꾸기도 어렵다.

같은 구조로, 규칙 하나를 놓고 위에서부터 묻는다.

1. **선언 제약으로 되나.** 한 행 안의 조건은 `CHECK`, 다른 행 · 다른 테이블과의 관계는 `UNIQUE` · `EXCLUDE` · 외래 키다. 문서는 다른 행을 보는 `CHECK`를 지원하지 않는다고 적고, 행을 넣을 때 한 번만 다른 행과 견주는 검사라면 트리거를 쓸 수 있다고 적는다(5.5.1). 다만 그런 트리거는 동시에 쓰는 다른 트랜잭션의 아직 커밋되지 않은 행을 보지 못한다. 실험에서 "방마다 한 사람"을 세어 막는 트리거가 붙은 테이블에 두 세션이 겹쳐 넣자 둘 다 들어갔다. 잠금이나 격리 수준을 함께 정해야 한다([14번](../14-isolation-levels-and-anomalies/2-summary.md)).
2. **문장 하나로 되나.** 여러 문장을 하나로 합칠 수 있으면 저장 로직 없이 왕복이 준다([05번](../05-window-functions-and-cte/2-summary.md)의 CTE, [languages/sql 54번](../../../languages/sql/syntax/54-returning-and-data-modifying-cte/2-summary.md)의 데이터를 고치는 CTE).
3. **쓰는 프로그램이 여럿이고 누구도 빠뜨리면 안 되는 규칙인가.** 그러면 트리거다. 감사 줄, 이력 행, 덧붙이기만 되는 테이블 지키기가 여기에 든다.
4. **여러 문장 사이에 조건 · 반복이 있고 왕복이 비용의 큰 몫인가.** 그러면 프로시저다(2절의 실험).
5. **그 밖은 앱에 둔다.** 형식 바꾸기, 문자열 다듬기, 외부 호출, 자주 바뀌는 업무 규칙이다.

값과 비용을 한 표로 놓으면 이렇다.

| | 얻는 것 | 치르는 것 |
|---|---|---|
| 프로시저 | 왕복 수 감소 · 중간 결과를 보내지 않음 | 배포가 둘로 갈림(앱과 DB) · 오류가 늦게 드러남 · DB의 CPU를 씀 |
| 트리거 | 쓰는 쪽이 누구든 실행됨 · 문장과 한 트랜잭션 | 문장에 흔적이 없음 · 숨은 잠금과 지연 · 대량 작업이 느려짐 |

- "DB의 CPU를 씀"은 Microsoft의 안티패턴 목록이 **Busy Database**라 부르는 것이다. 그 글은 데이터 가까이에서 처리하는 편이 흔히 더 효율적이라고 먼저 적고, 지나치면 DB가 새 요청을 받고 데이터를 꺼내는 대신 처리에 시간을 쓴다고 적는다. DB는 여러 쪽이 함께 쓰는 자원이고 수평으로 늘리기가 쉽지 않다는 것이 까닭이다. 같은 글은 큰 데이터의 집계처럼 DB가 잘하는 처리는 밖으로 옮기지 말라고도 적는다. 이 안티패턴의 자리는 [reliability/48번](../../reliability/48-performance-and-stability-antipatterns-in-code/2-summary.md).
- 저장 로직도 코드다. 이관 스크립트로 버전을 올리고([26번](../26-schema-migration/2-summary.md)), 앱의 새 버전과 옛 버전이 함께 도는 동안 둘 다와 맞아야 한다.

### 2. 트리거를 쓴다면 — 감사 트리거의 꼴

```sql
CREATE FUNCTION audit_price() RETURNS trigger LANGUAGE plpgsql
SECURITY DEFINER SET search_path = public, pg_temp AS $$
BEGIN
  INSERT INTO price_audit (product_id, old_price, new_price, by_role)
  VALUES (OLD.id, OLD.price, NEW.price, current_user || ' / ' || session_user);
  RETURN NULL;
END;
$$;

CREATE TRIGGER product_audit AFTER UPDATE OF price ON product
  FOR EACH ROW WHEN (OLD.price IS DISTINCT FROM NEW.price)
  EXECUTE FUNCTION audit_price();
```

- 다른 테이블에 쓰는 일이므로 `AFTER`다. 값이 실제로 바뀐 행만 `WHEN`으로 고른다. `BEFORE` 트리거가 가격을 계산해 넣는 테이블이면 `OF price`를 뺀다(6절).
- 앱 역할에 감사 테이블의 권한을 주지 않으려고 `SECURITY DEFINER`로 하고 `search_path`를 고정했다. 같은 까닭으로 [domain-modeling/24번](../../domain-modeling/24-double-entry-ledger/2-summary.md)은 `search_path`를 빠뜨린 트리거 함수가 다른 세션의 커밋을 실패시킨 일을 싣는다.
- 지킬 것을 모으면 넷이다. `BEFORE` 행 트리거는 끝에서 `NEW`(삭제면 `OLD`)를 돌려준다. 트리거 안에서 다른 테이블의 **같은 행 하나**를 여러 세션이 고치게 만들지 않는다(장애 2). 이름의 차례에 기대는 트리거 둘을 한 사건에 붙이지 않는다. 대량 작업 때 어떻게 할지를 미리 정해 둔다(장애 3).

### 3. 숨은 로직을 찾는다 — 진단 조회

증상(문장 하나가 까닭 없이 느리다 · 에러에 문장에 없는 테이블이 나온다)에서 시작해 아래로 확인한다.

```sql
-- 테이블마다 붙은 트리거와 그 함수, 켜짐 상태
SELECT c.relname, t.tgname, t.tgenabled, p.proname
  FROM pg_trigger t JOIN pg_class c ON c.oid = t.tgrelid JOIN pg_proc p ON p.oid = t.tgfoid
 WHERE NOT t.tgisinternal ORDER BY 1, 2;
-- 어떤 테이블을 몸 안에서 쓰는 루틴(DB 는 이 의존을 추적하지 않으므로 글자로 찾는다)
SELECT p.proname, p.prokind, p.prosecdef FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
 WHERE n.nspname = 'public' AND p.prosrc ILIKE '%price_audit%';
-- 루틴마다의 호출 수와 걸린 시간(track_functions 가 pl 이나 all 일 때만 모인다. 기본값은 none)
SELECT funcname, calls, round(total_time::numeric) AS total_ms
  FROM pg_stat_user_functions ORDER BY calls DESC LIMIT 4;
```

- `psql`의 `\d 테이블`도 끝에 `Triggers:` 목록을 보인다. `tgenabled`는 `O`가 보통(원본에서 실행), `D`가 꺼짐, `R`이 복제 적용 때만, `A`가 늘 실행이다(`pg_trigger` 카탈로그 문서). 실험에서 `DISABLE TRIGGER` 뒤 `D`였다.
- 문장 하나에서 트리거가 쓴 시간은 `EXPLAIN (ANALYZE)`의 `Trigger …: time=… calls=…` 줄로 본다(6절). `ANALYZE`는 문장을 실제로 실행하므로 `BEGIN` · `ROLLBACK`으로 감싼다.
- 실험에서 셋째 조회는 `stock_audit_row | 650000 | 1623`과 `transfer | 495799 | 17488`을 보였다. 호출 수가 문장 수보다 훨씬 많은 함수가 행 트리거다.

## 장애 시나리오와 대처

### 1. BEFORE 트리거가 행을 조용히 버린다

- **현상**: 가입은 성공했다고 나오는데 회원이 없다. 일부 `UPDATE`가 반영되지 않는다.
- **보이는 형태**: 에러가 없다. 실험에서 클라이언트가 받은 것은 `INSERT 0 0`이었다. 드라이버가 돌려주는 "바뀐 행 수"가 0이다.
- **원인**: `BEFORE` 행 트리거 함수가 `NULL`을 돌려줬다. `AFTER` 트리거에서 쓰던 `RETURN NULL`을 그대로 옮겼거나, 조건 갈래 하나가 `NEW`를 돌려주지 않는다. `NULL`은 "이 행을 건너뛴다"는 뜻이지 오류가 아니다(37.1).
- **대처**
  - 긴급: 진단 조회로 그 테이블의 `BEFORE` 트리거를 찾아 함수의 모든 갈래가 `NEW`를 돌려주는지 본다.
  - 근본: 앱에서 바뀐 행 수가 기대와 다르면 실패로 다룬다. 거절하려는 뜻이면 `NULL` 대신 `RAISE EXCEPTION`으로 드러낸다.

### 2. 집계 트리거가 만든 숨은 잠금 — 대기와 교착

- **현상**: 댓글 등록이 인기 글에서만 느리다. 가끔 교착으로 실패한다. 앱 코드는 `INSERT` 한 줄이다.
- **보이는 형태**: 실험에서 같은 글에 댓글을 넣는 두 세션 가운데 뒤의 것이 `ERROR:  canceling statement due to lock timeout`으로 끝났고 `CONTEXT`에 `while updating tuple (0,1) in relation "thread"`와 `PL/pgSQL function bump_count() line 3 at SQL statement`가 있었다. 다른 글의 댓글은 바로 들어갔다. 두 트랜잭션이 두 글에 서로 반대 차례로 댓글을 넣자 하나가 `ERROR:  deadlock detected`였다.
- **원인**: 댓글이 들어올 때마다 글의 `comment_count`를 올리는 트리거가 **글의 행 하나**를 고친다. 같은 글의 댓글은 모두 그 행의 잠금을 기다리고, 잠금은 트랜잭션이 끝날 때까지 간다. 트리거를 끄고 같은 실험을 하면 대기가 없었다.
- **대처**
  - 긴급: 댓글을 넣는 트랜잭션을 짧게 한다. 여러 글을 한 트랜잭션에서 건드리면 글의 번호 차례로 처리한다.
  - 근본: 정확한 수가 그 순간에 필요한지부터 묻는다. 아니면 트리거를 없애고 주기적으로 세어 채우거나 조회할 때 센다. 잠금 대기의 상한은 [22번](../22-database-side-timeouts/2-summary.md).

### 3. 대량 작업이 트리거 때문에 느리고, 끄면 값이 틀려진다

- **현상**: 백필이나 파일 적재가 예상보다 몇 배 걸린다. 트리거를 끄고 넣었더니 그 뒤로 집계 열이 실제와 다르다.
- **보이는 형태**: 실험에서 20만 행 `UPDATE`가 행 트리거 하나로 0.55초에서 1.10 ~ 1.15초가 됐다. 트리거를 끈 채 댓글 둘을 넣자 댓글은 3개인데 `comment_count`는 1이었다. 에러는 없다.
- **원인**: 행 트리거는 행 수만큼 실행된다. 끄는 동안 들어온 변화는 트리거가 만들던 파생 값에 반영되지 않고, 다시 켜도 거슬러 채워지지 않는다.
- **대처**
  - 끄기 전에 "그 트리거가 하던 일을 누가 대신하나"를 정한다. 끈 구간이 끝나면 파생 값을 원본에서 다시 계산해 맞춘다.
  - 감사처럼 빠지면 안 되는 트리거는 끄지 않고 문장 수준 + 전이 테이블로 바꿔 호출 수를 줄인다. 큰 작업을 나누는 법은 [34번](../34-large-backfill-and-batch-dml/2-summary.md) · [35번](../35-bulk-file-import-export/2-summary.md).

### 4. 구독자와 TRUNCATE에서 트리거가 실행되지 않는다

- **현상**: 논리 복제로 옮긴 새 DB에서 감사 테이블이나 검색용 테이블이 비어 있다. 또는 테이블을 비웠는데 삭제 기록이 없다.
- **보이는 형태**: 에러가 없다. 실험에서 `session_replication_role = replica`인 세션의 `INSERT`도, 보통 세션의 `TRUNCATE`도 로그 테이블에 한 줄도 남기지 않았다.
- **원인**: 복제 적용은 `replica` 역할로 실행되어 보통의 트리거를 건너뛴다(29.10). `TRUNCATE`는 `DELETE` 트리거를 일으키지 않는다.
- **대처**
  - 구독자: 트리거가 만든 테이블도 복제 대상에 넣었는지 확인한다(그러면 실행되지 않는 것이 맞다). 구독자에서만 필요한 트리거는 `ENABLE ALWAYS`나 `ENABLE REPLICA`로 바꾼다. 행 트리거여야 한다. 문장 트리거는 복제 적용에서 실행되지 않는다(29.10).
  - `TRUNCATE`: 지킬 테이블에는 `BEFORE TRUNCATE` 문장 트리거를 따로 붙이거나 앱 역할에 `TRUNCATE` 권한을 주지 않는다.

### 5. 열 이름을 바꾼 뒤 드문 경로에서만 실패한다

- **현상**: 이관 배포 뒤 대부분의 요청은 멀쩡한데 특정 쿠폰을 쓴 주문만 500이다. 며칠 뒤에야 처음 난다.
- **보이는 형태**: `ERROR:  column "percent" does not exist`와 `CONTEXT:  PL/pgSQL function discount(text,integer) line 5 at SQL statement`. 앱의 SQL에는 그 열이 없다.
- **원인**: 루틴의 몸 안의 의존은 추적되지 않아 `ALTER TABLE`이 막히지 않았다(5.16). 그 줄이 실행될 때에야 분석된다(41.11.2).
- **대처**
  - 긴급: 루틴을 새 이름에 맞게 `CREATE OR REPLACE`한다.
  - 근본: 이관 전에 진단 조회의 둘째 것으로 그 테이블 · 열을 쓰는 루틴을 찾는다. 루틴마다 모든 갈래를 지나는 테스트를 두고 이관 뒤에 돌린다.

### 6. 중간 커밋하는 프로시저가 절반에서 멈춘다

- **현상**: 정리 작업이 오류로 끝났는데 일부 행은 이미 바뀌어 있다. 다시 실행하니 같은 행을 두 번 처리한다.
- **보이는 형태**: 실험에서 `CALL mark_done(3)`은 `ERROR:  job 8 is broken`이었고 10행 가운데 6행이 바뀌어 있었다. 앱의 트랜잭션 안에서 부르면 `ERROR:  invalid transaction termination`이다.
- **원인**: `COMMIT`한 묶음은 뒤의 오류로 되돌려지지 않는다. 호출 전체가 한 트랜잭션이라는 기대와 다르다.
- **대처**: 처리한 행을 표시해 다시 불러도 남은 것만 집게 쓴다. 호출하는 쪽은 자동 커밋 상태에서 부른다. 전부 아니면 전무여야 하는 일에는 중간 커밋을 쓰지 않는다.

## 핵심 문장

- 프로시저는 여러 문장을 호출 한 번으로 바꿔 왕복을 줄인다. 그 값은 왕복 지연이 나머지 비용보다 클 때 크다.
- 트리거는 문장과 같은 트랜잭션에서, 문장을 보낸 역할의 권한으로 실행된다. 그래서 빠뜨릴 수 없고, 그래서 느림과 잠금과 실패도 문장에 그대로 얹힌다.
- `BEFORE` 행 트리거는 반환값으로 행을 고치거나 버린다. `NULL`은 오류 없이 그 행을 건너뛴다.
- 행 트리거의 비용은 행 수에 비례한다. `WHEN`으로 고르고, 많은 행은 문장 수준과 전이 테이블로 처리한다.
- 트리거는 `TRUNCATE` · 복제 적용 · `DISABLE TRIGGER`에서 실행되지 않는다. "못 건너뛴다"는 앱 역할에 한한 말이다.
- PL/pgSQL 루틴의 몸은 실행될 때 분석되고 DB는 그 안의 의존을 추적하지 않는다. 저장 로직은 문장에 보이지 않는 코드이므로 찾는 법과 테스트를 함께 둔다.

## 관련 주제·근거

- 선행
  - [04-sql-joins-and-aggregation](../04-sql-joins-and-aggregation/2-summary.md) · [05-window-functions-and-cte](../05-window-functions-and-cte/2-summary.md) — 문장 하나로 묻는 법
  - [02-keys-and-constraints](../02-keys-and-constraints/2-summary.md) — 선언 제약(트리거보다 먼저 볼 것)
- 후속
  - [50-temporal-and-bitemporal-tables](../50-temporal-and-bitemporal-tables/2-summary.md) — 이력 행을 만드는 트리거
  - [61-database-roles-privileges-and-encryption](../61-database-roles-privileges-and-encryption/2-summary.md) — 정의자 권한 함수 · 소유자와 앱 역할
  - [domain-modeling/24-double-entry-ledger](../../domain-modeling/24-double-entry-ledger/2-summary.md) — 미룬 제약 트리거로 지키는 불변식
- 연결
  - [13-transactions-acid](../13-transactions-acid/2-summary.md) · [15-two-phase-locking-and-deadlock](../15-two-phase-locking-and-deadlock/2-summary.md) · [22-database-side-timeouts](../22-database-side-timeouts/2-summary.md) · [24-transaction-boundaries-in-app-code](../24-transaction-boundaries-in-app-code/2-summary.md)
  - [12-query-optimizer-and-explain](../12-query-optimizer-and-explain/2-summary.md) · [26-schema-migration](../26-schema-migration/2-summary.md) · [32-replication-leader-follower](../32-replication-leader-follower/2-summary.md) · [34-large-backfill-and-batch-dml](../34-large-backfill-and-batch-dml/2-summary.md) · [35-bulk-file-import-export](../35-bulk-file-import-export/2-summary.md)
  - [reliability/40-batching-and-round-trips](../../reliability/40-batching-and-round-trips/2-summary.md) · [reliability/48-performance-and-stability-antipatterns-in-code](../../reliability/48-performance-and-stability-antipatterns-in-code/2-summary.md) · [reliability/18-logs-traces-audit-roles](../../reliability/18-logs-traces-audit-roles/2-summary.md) · [distributed/16-outbox-and-dual-write](../../distributed/16-outbox-and-dual-write/2-summary.md)
  - [languages/sql 48-views-and-materialized-views](../../../languages/sql/syntax/48-views-and-materialized-views/2-summary.md) — 뷰와 구체화 뷰(이 글의 범위 밖) · [languages/sql 54-returning-and-data-modifying-cte](../../../languages/sql/syntax/54-returning-and-data-modifying-cte/2-summary.md)
- PostgreSQL 19 문서(2026-12-31에 열어 확인)
  - 37.1 Overview of Trigger Behavior(행 · 문장 수준, 시점, 반환값, 이름 차례, `WHEN`, 같은 트랜잭션, 실행하는 역할, 연쇄, 전이 테이블) <https://www.postgresql.org/docs/19/trigger-definition.html> · 37.2 Visibility of Data Changes <https://www.postgresql.org/docs/19/trigger-datachanges.html>
  - CREATE TRIGGER(기본 수준, `UPDATE OF`, `REFERENCING`, 권한, Compatibility) <https://www.postgresql.org/docs/19/sql-createtrigger.html> · 41.10 Trigger Functions(`NEW` · `OLD` · `TG_*`) <https://www.postgresql.org/docs/19/plpgsql-trigger.html> · `pg_trigger`(`tgenabled`) <https://www.postgresql.org/docs/19/catalog-pg-trigger.html>
  - 36.4 User-Defined Procedures <https://www.postgresql.org/docs/19/xproc.html> · CREATE PROCEDURE(`SECURITY DEFINER` · `SET` 절과 트랜잭션 제어) <https://www.postgresql.org/docs/19/sql-createprocedure.html> · CALL <https://www.postgresql.org/docs/19/sql-call.html>
  - 41.1 PL/pgSQL Overview(41.1.1 Advantages) <https://www.postgresql.org/docs/19/plpgsql-overview.html> · 41.8 Transaction Management <https://www.postgresql.org/docs/19/plpgsql-transactions.html> · 41.6.8 Trapping Errors <https://www.postgresql.org/docs/19/plpgsql-control-structures.html> · 41.11.2 Plan Caching <https://www.postgresql.org/docs/19/plpgsql-implementation.html>
  - 5.5.1 Check Constraints(다른 행을 보는 검사와 트리거) <https://www.postgresql.org/docs/19/ddl-constraints.html> · 5.16 Dependency Tracking <https://www.postgresql.org/docs/19/ddl-depend.html>
  - 19.11.1(`session_replication_role`) <https://www.postgresql.org/docs/19/runtime-config-client.html> · ALTER TABLE(`DISABLE` · `ENABLE REPLICA` · `ALWAYS TRIGGER`) <https://www.postgresql.org/docs/19/sql-altertable.html> · 29.10 논리 복제의 Architecture <https://www.postgresql.org/docs/19/logical-replication-architecture.html> · TRUNCATE <https://www.postgresql.org/docs/19/sql-truncate.html> · COPY <https://www.postgresql.org/docs/19/sql-copy.html>
  - 14.1.2 EXPLAIN ANALYZE(트리거 시간) <https://www.postgresql.org/docs/19/using-explain.html> · 14.4.4(트리거 사건의 큐와 메모리) <https://www.postgresql.org/docs/19/populate.html> · 9.28(`pg_trigger_depth` · `current_user` · `session_user`) <https://www.postgresql.org/docs/19/functions-info.html> · 19.9(`track_functions`) <https://www.postgresql.org/docs/19/runtime-config-statistics.html> · 27.2.27 `pg_stat_user_functions` <https://www.postgresql.org/docs/19/monitoring-stats.html>
- 그 밖의 1차 출처(2026-12-31에 열어 확인)
  - Microsoft Learn, Azure Architecture Center "Busy Database antipattern"(페이지 갱신 2026-05-07) — Problem description · Considerations <https://learn.microsoft.com/en-us/azure/architecture/antipatterns/busy-database/>
- 실험(PostgreSQL 19.0 PGDG 꾸러미 `19.0-2.pgdg24.04+1` · pgbench 19.0 · Python 3.12 · Ubuntu 24.04 x86_64 · 사용자 권한으로 띄운 임시 클러스터 · 유닉스 소켓과 루프백, 2026-12-31. 출력 블록은 원출력에서 줄을 골라 실었고 `--` 뒤의 풀이는 글에서 붙였다)
  - 왕복: 이체를 문장 여섯과 `CALL` 하나로, 세 조건(기본 · `synchronous_commit = off` · 지연 중계기)에서 3회씩. `synchronous_commit = off`는 준비된 문장(`-M prepared`)으로도. 없는 계좌로 부른 `transfer`
  - 프로시저: 중간 커밋 뒤의 오류, 트랜잭션 블록 안의 `CALL`, 함수 · `SECURITY DEFINER` · `SET` 절 프로시저의 `COMMIT`, 예외 블록이 되돌리는 범위
  - 트리거의 차례: 네 종류의 실행 차례, 0행 문장, 이름 차례, `BEFORE`의 `RETURN NULL` · `RETURN` 없음 · `RETURN NEW`, `AFTER`의 `RETURN NULL`
  - 트랜잭션과 권한: 롤백 · 문장의 실패 · 트리거의 실패, 감사 테이블 권한이 없는 역할, `SECURITY DEFINER` 안의 `current_user`와 `session_user`, `TRIGGER` 권한 없는 역할의 `CREATE TRIGGER`
  - 비용과 진단: 20만 행 `UPDATE`의 세 경우, `BEFORE` 트리거가 바꾼 열과 `UPDATE OF`, `EXPLAIN ANALYZE`의 트리거 줄, `pg_stat_user_functions`, `pg_trigger`, `prosrc` 검색
  - 실행되지 않는 길: `COPY` · `TRUNCATE` · `session_replication_role = replica` · `DISABLE TRIGGER` · 앱 역할의 거절 · `replica`에서의 외래 키 · 임시 클러스터 둘 사이의 논리 복제에서 구독자의 행 · 문장 트리거(기본과 `ENABLE ALWAYS`)
  - 연쇄와 잠금: 자신을 다시 부르는 트리거와 `pg_trigger_depth()`, 세어서 막는 트리거의 동시 삽입, 집계 트리거의 잠금 대기 · 교착 · 트리거를 끈 경우, 없는 테이블을 쓰는 함수 · 열 이름 바꾸기 · 트리거가 쓰는 테이블 지우기
  - 돌리지 않은 것: 다른 기기 사이의 실제 네트워크 지연(루프백의 중계기로 대신했다). 다른 DB 제품
