# go/syntax/53 — `database/sql`: 연결 풀 · 트랜잭션 · `context` — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. (가) 0 · (나) 1 · (다) 1, 쿼리 셋은 모두 연결 1 — 핸들을 만드는 것은 연결을 여는 것이 아니고, 확인은 `Ping` 이 한다

**출력**

```text
OpenDB 직후    연 연결=0 닫은 연결=0 커밋=0 롤백=0
Ping 뒤        연 연결=1 닫은 연결=0 커밋=0 롤백=0 err = <nil>
쿼리 1 이 쓴 연결 = 1 · 쿼리 2 이 쓴 연결 = 1 · 쿼리 3 이 쓴 연결 = 1 · 
차례로 셋 뒤   연 연결=1 닫은 연결=0 커밋=0 롤백=0
```

**왜 그런가**

- ★ **`sql.DB` 는 연결이 아니라 풀이다.** 문서는 `DB` 를 「a pool of zero or more underlying connections」라고 적는다. 만든 직후에는 그 0개다.
- **첫 연결은 필요해질 때 열린다.** `Ping` 이 연결 하나를 열었고, 그 뒤의 쿼리 셋은 풀에 돌아와 있던 그 연결을 차례로 다시 빌렸다.
- **시작할 때의 확인은 `db.Ping`(`PingContext`)이다.** `Open` 의 문서는 「may just validate its arguments without creating a connection to the database」라고 적고 `DB.Ping` 을 부르라고 한다. `Open` 의 에러가 `nil` 이라는 것만으로는 주소와 비밀번호가 맞는지 알 수 없다.

### 2. `InUse` 가 남는 것은 (라)와 (바) — 둘 다 연 연결 5 · `InUse` 5 이고, 나머지 다섯은 연 연결 1 · `InUse` 0 이다

**출력**

```text
Query · 끝까지 읽고 Close                 연 연결=1  InUse=0  Idle=1
Query · 끝까지 읽기만                     연 연결=1  InUse=0  Idle=1
Query · 첫 행에서 멈추고 Close            연 연결=1  InUse=0  Idle=1
Query · 첫 행에서 멈추고 그대로 둠        연 연결=5  InUse=5  Idle=0
QueryRow · Scan                           연 연결=1  InUse=0  Idle=1
QueryRow · Scan 안 함                     연 연결=5  InUse=5  Idle=0
Exec                                      연 연결=1  InUse=0  Idle=1
쓰는 중인 연결이 남은 줄 2 / 7
```

**왜 그런가**

- ★ **연결은 `Rows` 가 닫힐 때 풀로 돌아온다.** (라)는 행이 남았는데 닫지 않아 호출마다 연결 하나를 빌린 채로 남겼다. 풀에 남은 연결이 없으니 다음 호출은 새 연결을 열었다 — 상한이 없으므로 다섯 번 다 열렸다.
- **(나)는 (라)와 다르다.** 끝까지 읽으면 `Next` 가 `false` 를 돌려주며 `Rows` 가 저절로 닫힌다. 문서가 약속한 동작이다. 그래도 `defer rows.Close()` 를 쓰는 것은 도중의 `return` 때문이다.
- ★ **(바)의 `QueryRow` 는 `Scan` 이 불려야 연결을 돌려준다.** `Row.Scan` 이 안에서 `Rows` 를 닫는다. `Scan` 을 부르지 않으면 (라)와 같은 누수다.
- **(사)의 `Exec` 는 받을 행이 없어 끝나는 대로 돌려준다.**
- 어느 것도 컴파일 에러나 `go vet` 의 경고가 아니었다.

### 3. (가)는 200 ms 를 기다린 뒤 `context deadline exceeded` — `OpenConnections` 2 · `InUse` 2 · `WaitCount` 1 이고, (나)는 연결 1 로 곧바로 된다

**출력**

```text
셋째 쿼리: err = context deadline exceeded · 200ms 넘게 기다렸나 = true
Stats: MaxOpenConnections=2 OpenConnections=2 InUse=2 Idle=0 WaitCount=1
r1.Close() 뒤의 쿼리: err = <nil> · 쓴 연결 = 1 · 연 연결=2 닫은 연결=0 커밋=0 롤백=0
```

**왜 그런가**

- **닫지 않은 `Rows` 둘이 상한 2 를 다 썼다.** 셋째 호출은 새 연결을 열 수 없어 누군가 돌려주기를 풀에서 기다렸다.
- ★ **그 기다림을 끊은 것은 context 다.** 풀 대기는 패키지 안의 일이라 드라이버와 상관없이 context 가 끝나면 끝난다. context 없는 `db.Query` 는 안에서 `context.Background()` 를 쓰므로 돌아오지 않는다.
- **`r1.Close()` 가 연결 1 을 돌려주자 (나)는 그 연결로 됐다.** 새 연결은 열리지 않았다(연 연결 2).
- **에러 문구에는 풀 이야기가 없다.** 느린 쿼리의 타임아웃과 같은 문구다. 풀 고갈은 `DBStats` 의 `InUse` 가 상한에 붙어 있고 `WaitCount` 가 오르는 것으로 알아본다.

### 4. 연 연결은 (가) 32 · (나) 8 · (다) 12 · (라) 4 이고, `WaitCount` 는 (다)와 (라)에서 20 이다

**출력**

```text
기본값                                    연 연결=32  닫은 연결=30  Open=2  Idle=2  WaitCount=0   MaxIdleClosed=30
SetMaxIdleConns(8)                        연 연결=8   닫은 연결=0   Open=8  Idle=8  WaitCount=0   MaxIdleClosed=0
SetMaxOpenConns(4)                        연 연결=12  닫은 연결=10  Open=2  Idle=2  WaitCount=20  MaxIdleClosed=10
SetMaxOpenConns(4) · SetMaxIdleConns(4)   연 연결=4   닫은 연결=0   Open=4  Idle=4  WaitCount=20  MaxIdleClosed=0
```

**왜 그런가**

- ★ **열린 연결의 상한은 기본이 없음이고, 유휴 연결의 상한은 기본이 2 다.** (가)는 첫 판에 여덟을 열고, 판이 끝나면 둘만 남기고 여섯을 닫는다. 다음 판마다 여섯을 다시 연다 — 8 + 6 × 4 = 32(직접 계산).
- **(나)는 돌아온 여덟을 다 남겨 두므로 다시 열 일이 없다.** (가)와의 차이는 유휴 상한 하나다.
- **(다)와 (라)는 넷까지만 열고 나머지 넷은 기다린다.** 판마다 넷이 기다려 `WaitCount` 는 4 × 5 = 20(직접 계산)이다.
- **(다)는 상한만 주고 유휴를 기본 2 로 둬서, 넷 가운데 둘을 판마다 닫고 다시 열었다** — 4 + 2 × 4 = 12(직접 계산). (라)는 유휴를 상한과 같게 맞춰 넷으로 끝냈다.
- 유휴 2 라는 값은 문서가 「currently 2. This may change in a future release」라고 적은 값이다.

### 5. (가) `1 1 1 2` · (나) `9` 와 `(없음)` — `tx` 의 문장은 한 연결로, `db` 의 문장은 다른 연결로 트랜잭션 밖에서 나간다. 상한 1 이면 넷째 호출은 돌아오지 않는다

**출력**

```text
tx 의 문장 셋이 쓴 연결: 1 1 1 · 그 사이 db 의 문장이 쓴 연결: 2
커밋 전  tx 로 읽은 stock = 9 · db 로 읽은 stock = (ErrNoRows)
Commit: <nil>
커밋 뒤  db 로 읽은 stock = 9
```

```text
상한 1 · tx 를 연 채 db.QueryRowContext(200ms): context deadline exceeded
같은 읽기를 tx 로: 1 <nil>
```

**왜 그런가**

- ★ **`Tx` 는 연결 하나만 쓴다.** 문서의 「bound to a single connection」이다. 그 연결은 `Commit` 이나 `Rollback` 까지 풀에 돌아오지 않는다.
- ★ **`db` 의 메서드는 풀에서 다른 연결을 빌린다.** 그 문장은 이 트랜잭션에 속하지 않으므로 커밋 전의 쓰기를 보지 못했다. 커밋 뒤에는 보인다.
- **상한 1 이면 하나뿐인 연결을 `tx` 가 빌리고 있어 `db` 의 호출은 풀에서 기다린다.** 연결을 돌려줄 `Commit` 은 그 호출 뒤에 있으므로, context 가 없는 이 코드에서는 풀리지 않는다. 둘째 출력은 같은 상황에 200 ms 의 context 를 주었을 때다 — 에러로 끝났고, 같은 읽기를 `tx` 로 하면 곧바로 됐다.
- 두 메서드의 이름이 같아 컴파일러는 이 실수를 알리지 않는다.

### 6. 끝난 트랜잭션의 `Rollback` 은 `ErrTxDone` 만 돌려주고 드라이버까지 가지 않는다 — `defer` 를 빼면 실패한 트랜잭션 셋이 `InUse` 3 으로 남는다

**출력**

```text
커밋 뒤  tx.Exec: sql: transaction has already been committed or rolled back · Is(ErrTxDone) = true
커밋 뒤  tx.Rollback: sql: transaction has already been committed or rolled back · Is(ErrTxDone) = true
연 연결=2 닫은 연결=0 커밋=1 롤백=0

끝내지 않은 트랜잭션 셋 뒤: InUse=3 Idle=0 · 연 연결=3 닫은 연결=0 커밋=0 롤백=0 · db 로 읽은 a = (ErrNoRows)
```

**왜 그런가**

- ★ **커밋 뒤의 `Rollback` 은 빈 호출이다.** `ErrTxDone` 을 돌려줄 뿐이고 드라이버가 센 롤백은 0 이었다. 그래서 `defer tx.Rollback()` 한 줄이 모든 에러 갈래의 롤백을 맡고, 성공한 갈래에서는 아무 일도 하지 않는다.
- ★ **`defer` 를 빼면 에러로 떠난 트랜잭션은 끝나지 않은 채 남는다.** 패키지는 버려진 `Tx` 를 대신 롤백해 주지 않는다. 출력의 둘째 덩이처럼 셋이 연결 셋을 쓰는 중으로 남겼고, 쓴 값은 커밋되지 않아 다른 연결에서 보이지 않았다. 넘긴 context 가 취소되는 것이었다면 그것이 끝날 때 패키지가 롤백한다 — 질문의 `context.Background()` 는 끝나지 않는다.
- **`Commit` 의 에러를 버리면 안 된다.** 공식 문서는 `Commit` 이 실패하면 그 `Tx` 의 결과를 모두 버리라고 적는다. `tx.Commit(); return nil` 은 확정되지 않은 것을 성공으로 알린다.

### 7. (가)는 200 ms 쯤에 `context deadline exceeded` 로 돌아오고, (나)는 1초를 다 쓴 뒤 `nil` 로 돌아온다 — 그 `rows` 를 읽은 결과는 실행마다 달랐다

**출력**

```text
context 를 보는 드라이버        600ms 안에 돌아왔나=true   QueryContext err=context deadline exceeded  Is(DeadlineExceeded)=true
context 를 보지 않는 드라이버   600ms 안에 돌아왔나=false  QueryContext err=<nil>                      Is(DeadlineExceeded)=false
```

**왜 그런가**

- ★ **실행 중인 문장을 끊는 것은 드라이버의 일이다.** 패키지 문서는 「Drivers that do not support context cancellation will not return until after the query is completed」라고 적는다. (나)가 그 경우다.
- **(나)의 `rows` 는 60번 가운데 59번이 행 하나에 `rows.Err()` 가 `nil`, 1번이 행 0 에 `context deadline exceeded` 였다.** 다시 돌린 60번에서는 58번과 1번에, 행 하나를 읽고도 `rows.Err()` 가 `context deadline exceeded` 인 것이 1번 더해졌다. 패키지는 끝난 context 를 보고 `Rows` 를 닫지만 그 일을 다른 고루틴이 하므로 읽는 쪽보다 늦을 수 있다. 타임아웃을 넘긴 쿼리가 에러 없이 성공한 것처럼 보일 수 있다.
- **타임아웃이 보장하는 것은 「풀에서 기다리는 시간이 끊긴다」까지다.** 그것은 패키지가 한다. 문장이 실행되는 동안의 취소는 드라이버가 context 를 받는 인터페이스를 구현했을 때만 된다.
- **(가)에서 호출이 돌아온 것은 클라이언트 쪽의 일이다.** 서버가 그 문장을 멈췄는지는 드라이버가 취소를 서버에 전하는지, 서버가 그것을 받아들이는지에 달렸다. 이 글의 가짜 드라이버로는 알 수 없다.

### 8. (가) 롤백 1 — 패키지가 했다. (나) `ErrTxDone` 이고 `Is(Canceled)` 는 거짓, `paid` 는 남지 않는다

**출력**

```text
Resetter = false
  취소 전 tx.ExecContext: <nil>
  취소 뒤 연 연결=1 닫은 연결=1 커밋=0 롤백=1
  취소 뒤 tx.ExecContext: sql: transaction has already been committed or rolled back
  취소 뒤 tx.Commit: sql: transaction has already been committed or rolled back · Is(ErrTxDone) = true · Is(Canceled) = false
  db 로 읽은 paid: "" sql: no rows in result set · InUse=0 Idle=1 · 연 연결=2 닫은 연결=1 커밋=0 롤백=1
```

**왜 그런가**

- ★ **`BeginTx` 에 넘긴 context 는 트랜잭션 전체의 수명이다.** 문서는 「If the context is canceled, the sql package will roll back the transaction」이라고 적는다. 코드가 `Rollback` 을 부르지 않았는데 드라이버의 롤백이 1 이 됐다.
- **`Commit` 은 에러를 돌려주지만 그 에러는 `context.Canceled` 가 아니었다.** 롤백이 먼저 끝나 「이미 끝난 트랜잭션」으로 왔다. 취소 때문인지 알려면 `ctx.Err()` 를 따로 본다. 취소 직후에 곧바로 부르면 `context canceled` 가 올 수도 있다 — 어느 쪽이든 에러다.
- **이 판은 그 연결도 닫았다**(닫은 연결 1). 다음 읽기는 새 연결 2 로 나갔다.
- **커밋 뒤에 꼭 남겨야 하는 기록에 이 `ctx` 를 넘기면 안 된다.** 이미 취소됐을 수 있고, 그러면 그 호출은 에러로 끝난다. 취소를 끊은 context 에 따로 타임아웃을 주어 쓴다(34번의 `WithoutCancel`).

### 9. (가)는 에러 없이 연결 2 의 답을 받는다. (나)와 (다)는 `driver: bad connection` 이고 `x` 는 남지 않는다

**출력**

```text
끊긴 연결 1 뒤의 db 쿼리: 쓴 연결 = 2 err = <nil> · 연 연결=2 닫은 연결=1 커밋=0 롤백=0
트랜잭션의 연결 2 이 끊긴 뒤 tx.Exec: driver: bad connection
tx.Commit: driver: bad connection
db 로 읽은 x: "" sql: no rows in result set · 연 연결=3 닫은 연결=2 커밋=0 롤백=0
```

**왜 그런가**

- ★ **트랜잭션 밖의 호출은 패키지가 다시 한다.** 드라이버가 `driver.ErrBadConn` 을 돌려주면 패키지는 그 연결을 버리고 다시 한다(풀의 연결로 — 쉬는 연결이 없으면 새로 열어 — 두 번까지, 그다음은 새 연결로 한 번). 호출한 쪽은 에러를 보지 못했다.
- ★ **트랜잭션 안의 호출은 다시 하지 않는다.** 앞의 `put x 1` 이 끊긴 연결에 딸려 있었다. 다른 연결로 `put y 2` 만 보내면 같은 트랜잭션이 아니다. 그래서 에러가 그대로 올라오고, 커밋도 실패해 `x` 는 남지 않았다.
- **(가)가 쓰기에서도 안전하려면 드라이버가 「서버가 실행했을 수도 있으면 `ErrBadConn` 을 돌려주지 않는다」를 지켜야 한다.** `ErrBadConn` 의 문서가 「To prevent duplicate operations」라며 요구하는 것이다. 이것을 어긴 드라이버에서는 패키지의 재시도가 같은 쓰기를 두 번 실행할 수 있다.

### 10. 새는 자리 둘 · 트랜잭션 밖의 문장 하나 · context 없는 호출 전부 · 버린 에러 셋 — 고친 뒤에도 「서버가 멈췄는가」와 「다시 해도 되는가」는 남는다

**왜 그런가**

- ★ **연결이 돌아오지 않는 자리.** ① 첫 `rows` 를 닫지 않는다 — 앨범이 있으면 `Next` 를 한 번만 불러 끝까지 읽지도 않았으므로, 그 뒤 어느 갈래로 떠나든 요청마다 연결 하나가 샌다. 404 갈래는 새지 않는다 — `Next` 가 `false` 를 돌려주며 저절로 닫혔다(그래도 `defer rows.Close()` 한 줄이 모든 갈래를 맡게 한다). ② `UPDATE` 가 실패한 갈래가 `Rollback` 없이 `return` 해 트랜잭션이 끝나지 않은 채 남는다. 상한이 없을 때는 이것들이 DB 쪽의 연결 수를 끝없이 늘렸고(「연결이 너무 많다」), 상한 20 을 두자 새는 연결이 스물을 다 채워 모든 요청이 풀에서 기다리게 됐다.
- ★ **트랜잭션 밖에서 나가는 문장.** 재고를 다시 읽는 `db.QueryRow` 다. 다른 연결로 나가 트랜잭션 밖에서 읽으므로 방금 `tx` 가 줄인 값을 본다는 보장이 없다 — 커밋된 값을 보면 품절 판정이 틀린다. 그리고 `rows` 의 누수를 고친 뒤에도 요청마다 연결을 둘(`tx` 의 것과 이 읽기의 것) 쓰므로, 동시 요청이 상한만큼 오면 모두가 둘째 연결을 기다리며 멈춘다. `tx.QueryRow` 로 바꾼다.
- **취소가 미치지 않는 자리.** 모든 호출이 context 없는 메서드다. 풀에서 기다리는 요청은 클라이언트가 끊어도 돌아오지 않는다. `r.Context()` 를 `QueryContext` · `BeginTx` · `ExecContext` 에 넘긴다.
- ★ **확정되지 않은 것을 확정으로 다루는 자리.** `INSERT` 의 에러 · `Commit` 의 에러 · `Scan` 의 에러를 버린다. `INSERT` 가 실패해도 `Commit` 이 불린다. 문장 하나가 실패한 트랜잭션의 커밋을 받아 주는 DB 라면(DB 마다 다르다) 재고만 줄어든다 — 「재고는 줄었는데 주문이 없다」가 여기서 나온다. `Commit` 이 `nil` 을 돌려준 뒤에만 `ok` 를 쓴다.
- **고친 꼴** — 첫 조회는 `QueryRowContext(...).Scan` 과 `sql.ErrNoRows` 로 바꾸거나 트랜잭션 안으로 옮긴다. `BeginTx(r.Context(), nil)` 바로 아래에 `defer tx.Rollback()` 을 둔다. 트랜잭션 안의 읽기와 쓰기는 모두 `tx` 의 메서드로 하고 에러마다 `return` 한다. 풀에는 `SetMaxOpenConns` 와 같은 값의 `SetMaxIdleConns` 를 준다.
- **남는 것.** 요청이 취소됐을 때 DB 서버가 실행 중인 문장을 실제로 멈추는지는 드라이버와 서버의 일이다. 그리고 `Commit` 이 에러를 냈을 때(연결이 끊긴 경우처럼) 그 주문을 다시 시도해도 되는지는 패키지가 정해 주지 않는다 — 같은 요청을 두 번 처리해도 되게 만드는 것은 앱의 설계다.

**안 돌려 본 것** — 10번의 조각과 고친 꼴 · 진짜 DB 와 진짜 드라이버 · 6번의 `transfer` 함수 그대로(같은 동작을 정리 글 (5)절의 프로그램으로 확인했다).

## 실행 환경

이 파일의 출력은 `go1.27.1 linux/amd64` 에서 가짜 드라이버(`fake` 패키지)와 프로그램 여섯(`t53pool` · `t53idle` · `t53tx` · `t53ctx` · `t53bad` · `t53late`)을 실제로 돌려 얻은 것이다. 표 꼴의 블록은 탭을 공백으로 바꿔 열을 맞췄다.\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(`go doc database/sql` · 같은 판의 `sql.go` · Go 공식 문서의 Accessing relational databases 묶음)다.
