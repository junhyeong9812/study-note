# go/syntax/53 — `database/sql`: 연결 풀 · 트랜잭션 · `context` — 정리 (힌트)

이 주제는 [34번 `context`](../34-context-cancellation-deadlines-and-values/)와 [47번 `net/http` 클라이언트](../47-net-http-client-reuse-timeouts-and-closing-body/)에서 이어진다. 47번은 「응답 본문을 끝까지 읽어야 연결이 풀로 돌아온다」(닫기만 해서는 판과 본문 크기에 달렸다)를 HTTP 에서 보였다. 같은 구조가 DB 접근에도 있다. `database/sql` 의 `sql.DB` 는 연결 하나가 아니라 연결 풀(connection pool — 열어 둔 연결을 모아 두고 빌려주는 곳)이고, 결과 집합 `Rows` 와 트랜잭션 `Tx` 가 연결을 빌린 채로 남는다. 여기서는 그 풀이 연결을 언제 열고 언제 돌려받는지, 트랜잭션이 연결을 어떻게 쓰는지, 34번의 취소가 DB 호출의 어느 자리에 미치는지를 본다. 풀의 크기를 어떻게 정하는가는 [`cs/database/21`](../../../../cs/database/21-connection-pooling/), 트랜잭션의 경계를 어디에 두는가는 [`cs/database/24`](../../../../cs/database/24-transaction-boundaries-in-app-code/)가 정본이고, 이 편은 Go 의 API 가 그것을 어떤 꼴로 드러내는가로 좁힌다.

핵심 확인 방법은 **가짜 드라이버가 센 연결 수**다. 진짜 DB 없이 `database/sql/driver` 의 인터페이스를 구현한 드라이버를 끼워, 연결을 연 수 · 닫은 수 · 커밋 수 · 롤백 수를 셌다. 그래서 이 글의 수치는 전부 「`database/sql` 패키지가 드라이버를 어떻게 부르는가」의 관찰이고, 특정 DB 의 동작이 아니다.

## 이 갈래가 쓰는 세 층

| 층 | 뜻 | 이 주제에서 |
|---|---|---|
| **명세 보장** | Go 명세가 약속한 것 | 없다 — 이 주제는 표준 라이브러리의 계약이 본체다 |
| ★ **표준 라이브러리 계약** | `go doc` 과 공식 문서가 적은 것 | `DB` 는 「a pool of zero or more underlying connections」 · `Open` 은 연결을 만들지 않을 수 있다 · 열린 연결의 상한은 기본 0(무제한) · `Tx` 는 「bound to a single connection」 · `BeginTx` 의 context 가 취소되면 패키지가 롤백한다 |
| **구현** | 이 판의 소스와 출력 | 유휴 연결의 기본값 2(`defaultMaxIdleConns`) · `ErrBadConn` 재시도 2번(`maxBadConnRetries`) · 취소된 트랜잭션의 연결을 버리는 조건 · 에러 문구 |
| **드라이버** | DB 마다 다른 것 | context 취소를 서버에 전하는가 · 기본 격리 수준 · 자리 표시자의 꼴(`?` · `$1`) — 이 글의 가짜 드라이버는 이 층을 대신하지 못한다 |

드라이버는 이 주제에만 더한 넷째 줄이다. 유휴 연결의 기본값 2 는 문서에도 적혀 있지만 「currently 2. This may change in a future release」라고 적혀 있어 구현 층에 두었다.

## 이 판

```text
===== 명령: go version =====
go version go1.27.1 linux/amd64
===== 명령: go doc database/sql | sed -n "8,9p" =====
Drivers that do not support context cancellation will not return until after the
query is completed.
===== 명령: go doc database/sql.DB | sed -n "6,7p;12,15p" =====
    DB is a database handle representing a pool of zero or more underlying
    connections. It's safe for concurrent use by multiple goroutines.
    transaction (Tx) or connection (Conn). Once DB.Begin is called, the returned
    Tx is bound to a single connection. Once Tx.Commit or Tx.Rollback is called
    on the transaction, that transaction's connection is returned to DB's idle
    connection pool. The pool size can be controlled with DB.SetMaxIdleConns.
===== 명령: go doc database/sql.DB.BeginTx | sed -n "6,9p" =====
    The provided context is used until the transaction is committed or rolled
    back. If the context is canceled, the sql package will roll back the
    transaction. Tx.Commit will return an error if the context provided to
    BeginTx is canceled.
===== 명령: grep -n "const defaultMaxIdleConns\|const maxBadConnRetries" "$(go env GOROOT)/src/database/sql/sql.go" =====
965:const defaultMaxIdleConns = 2
1577:const maxBadConnRetries = 2
```

2026-12-31 에 `go.dev` 가 알리는 최신 판은 `go1.27.5` 다. 이 PC 의 툴체인은 `go1.27.1` 이고, 릴리스 기록은 1.27.2 \~ 1.27.5 의 고친 패키지 목록에 `database/sql` 을 적지 않았다(1.27.1 의 목록에는 있다). 두 판의 `sql.go` · `ctxutil.go` · `convert.go` 와 `driver/` 의 `driver.go` · `types.go` 를 받아 견주니 글자까지 같았다. 이 글의 인용과 줄 번호는 1.27.1 의 것이다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

- **달라지지 않은 것** — 연 연결 수 · 닫은 연결 수 · `DBStats` 의 칸 · 에러 문구. 다섯 프로그램을 스물다섯 번씩 돌려 출력이 글자까지 같았다.
- **실행마다 달랐던 것** — (6)절에서 context 를 보지 않는 드라이버가 늦게 돌려준 `Rows` 를 읽었을 때의 행 수와 `rows.Err()`. 출력 블록에 넣지 않고 센 수만 적었다.
- **달라지는 것 — 칸으로 만들지 않았다** — 경과 시간. 「200 ms 넘게 기다렸나」 · 「600 ms 안에 돌아왔나」의 참 · 거짓으로만 찍었다.
- **틈을 두어 고정한 것** — (6)절에서 context 를 취소한 뒤 100 ms 를 쉬고 나서 셌다. 롤백은 패키지의 다른 고루틴이 하므로, 쉬지 않고 곧바로 `Commit` 을 부르면 `context canceled` 가 돌아올 수도 있다(소스의 `Tx.Commit` 이 그 두 갈래를 갖고 있다).
- **드라이버에 따라 달라지는 것** — (6)의 「context 를 보는 드라이버」 줄과 (7)의 끊긴 연결은 가짜 드라이버의 동작이다. 진짜 드라이버가 취소를 서버에 전하는지는 그 드라이버의 문서로 확인한다.

## 한눈에 — 쉽게 말하면

**`sql.DB` 는 자전거 한 대가 아니라 공유 자전거 대여소다.**

- **대여소를 연다고 자전거가 생기지는 않는다.** 첫 손님이 와야 한 대를 들여온다. → **`sql.Open` 은 연결을 열지 않는다**
- **손님은 타고 나서 반납해야 한다.** 반납하지 않은 자전거는 대여소가 다시 빌려줄 수 없다. → **`Rows` 를 닫지 않으면 연결이 풀로 돌아오지 않는다**
- **대여소는 기본으로 자전거를 얼마든지 들여오고, 돌아온 것은 두 대만 세워 둔다.** → **열린 연결의 상한은 기본 무제한, 유휴 연결은 기본 2**
- **여러 곳을 들르는 하루 대여는 같은 자전거로 끝까지 간다.** → **트랜잭션은 연결 하나만 쓴다**
- **대여소에 「5초 안에 없으면 그냥 가겠다」고 말해 둘 수 있다.** → **`context` 는 풀에서 기다리는 시간에도 미친다**

## 이 주제가 답하려는 질문

원고가 없는 API 주제라 「문제」 대신 이 세 질문을 둔다.

1. ★ **`sql.DB` 는 연결을 언제 열고 언제 돌려받나 — 돌려받지 못하면 무엇이 보이나.**
2. **트랜잭션은 풀의 연결을 어떻게 쓰고, `Commit` 과 `Rollback` 은 어떤 꼴로 불러야 하나.**
3. ★ **`context` 의 취소는 DB 호출의 어느 자리에 미치고 어느 자리에는 미치지 않나.**

## 동작 방식

이 절의 프로그램은 모두 같은 가짜 드라이버를 쓴다. 드라이버는 연결을 열 때마다 1부터 번호를 매기고, 문장 다섯을 안다 — `id`(그 연결의 번호 한 행) · `rows N`(N 행) · `sleep N`(N 밀리초 뒤 한 행) · `put K V`(쓰기) · `get K`(읽기, 없으면 0 행). 트랜잭션 안의 `put` 은 커밋 전까지 그 연결에서만 보인다.

### (1) `sql.DB` 는 연결이 아니라 풀이다 — `Open` 은 연결을 열지 않는다

**언제 쓰나** — 프로그램이 시작할 때 DB 가 살아 있는지 확인하려 할 때. `sql.Open` 을 요청마다 부르는 코드를 볼 때.

```text
OpenDB 직후    연 연결=0 닫은 연결=0 커밋=0 롤백=0
Ping 뒤        연 연결=1 닫은 연결=0 커밋=0 롤백=0 err = <nil>
쿼리 1 이 쓴 연결 = 1 · 쿼리 2 이 쓴 연결 = 1 · 쿼리 3 이 쓴 연결 = 1 · 
차례로 셋 뒤   연 연결=1 닫은 연결=0 커밋=0 롤백=0
```

- ★ **핸들을 만든 직후에 열린 연결은 0개다.** 문서는 `Open` 이 「may just validate its arguments without creating a connection to the database」라고 적고, 확인하려면 `DB.Ping` 을 부르라고 한다. 주소나 비밀번호가 틀려도 `Open` 은 에러 없이 돌아올 수 있고, 에러는 첫 쿼리에서 나온다.
- **차례로 보낸 쿼리 셋은 같은 연결 1 을 썼다.** 쓰고 돌려준 연결을 다음 쿼리가 다시 빌린다.
- **`DB` 는 한 번 만들어 프로그램이 끝날 때까지 쓴다.** 문서는 「the Open function should be called just once. It is rarely necessary to close a DB」라고 적고, `DB` 가 여러 고루틴에서 함께 써도 안전하다고 적는다. 요청마다 `Open` 하면 요청마다 풀이 새로 생긴다 — 47번에서 `Transport` 를 요청마다 만든 것과 같은 실수다.
- 이 실험은 `sql.Open(이름, DSN)` 대신 `sql.OpenDB(커넥터)` 로 핸들을 만들었다(1.10 부터). 드라이버를 이름으로 등록하지 않아도 되어 가짜 드라이버를 끼우기 쉽다. 연결을 미루는 성질은 같다.

### (2) 연결이 풀로 돌아오는 때 — 닫지 않은 `Rows` 와 `Scan` 하지 않은 `Row`

**언제 쓰나** — 서비스가 한참 돈 뒤에 DB 호출이 모두 멈출 때. 쿼리 결과를 읽다가 중간에 `return` 하는 코드를 쓸 때.

같은 쿼리(`rows 3`)를 다섯 번씩, 결과를 다루는 법 일곱 가지로 돌렸다.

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

- ★ **연결은 `Rows` 가 닫힐 때 풀로 돌아온다.** `Rows` 는 아직 읽지 않은 행을 그 연결에서 받아 와야 하므로 연결을 빌린 채로 있다. 행이 하나도 없는 결과는 첫 `Next` 가 `false` 를 돌려주며 닫힌다. 넷째 줄은 다섯 쿼리가 연결 다섯을 열었고 다섯 모두 쓰는 중(`InUse`)으로 남았다.
- **끝까지 읽으면 닫지 않아도 돌아온다.** `Rows.Close` 의 문서는 `Next` 가 `false` 를 돌려주고 남은 결과 집합이 없으면 「the Rows are closed automatically」라고 적는다. 그래도 `defer rows.Close()` 를 쓰는 까닭은 읽는 도중의 `return` 과 패닉 때문이다 — 공식 문서도 「it is better to use defer to make sure rows is closed no matter what」이라고 적는다. `Close` 는 여러 번 불러도 된다.
- ★ **`QueryRow` 는 `Scan` 을 불러야 연결을 돌려준다.** `Row.Scan` 이 안에서 `Rows` 를 닫는다(소스의 `defer r.rows.Close()`). 「있는지만 보려고」 `QueryRow` 만 부르고 `Scan` 을 빼면 여섯째 줄이 된다. 컴파일러도 `go vet` 도 이 줄을 알리지 않았다.
- **`Exec` 는 돌려받을 행이 없어 끝나자마자 연결을 돌려준다.**

상한이 없으면 새는 연결은 조용히 쌓인다. 상한을 2 로 두면 드러난다.

```text
셋째 쿼리: err = context deadline exceeded · 200ms 넘게 기다렸나 = true
Stats: MaxOpenConnections=2 OpenConnections=2 InUse=2 Idle=0 WaitCount=1
r1.Close() 뒤의 쿼리: err = <nil> · 쓴 연결 = 1 · 연 연결=2 닫은 연결=0 커밋=0 롤백=0
```

- **닫지 않은 `Rows` 둘이 연결 둘을 다 빌린 상태에서 셋째 쿼리는 풀에서 기다렸다.** 200 ms 의 context 가 끝나 `context deadline exceeded` 로 돌아왔고 `WaitCount` 가 1 이 됐다. context 없이 `db.Query` 로 불렀다면 돌아오지 않는다.
- **`Rows` 하나를 닫자 다음 쿼리는 그 연결 1 을 받아 곧바로 됐다.** 에러 문구에는 「풀이 비었다」는 말이 없다 — 풀 고갈은 `DBStats` 의 `InUse` 와 `WaitCount` 로 본다.

### (3) 풀의 설정 넷과 `DBStats` — 상한은 없고 유휴 연결은 둘

**언제 쓰나** — 부하가 몰릴 때 DB 쪽에서 연결이 너무 많다는 에러가 날 때. 연결을 맺고 끊는 일이 잦아 보일 때.

풀의 설정은 넷이다. 모두 `DB` 의 메서드이고 실행 중에 바꿀 수 있다.

| 메서드 | 정하는 것 | 기본값 | 들어온 판 |
|---|---|---|---|
| `SetMaxOpenConns(n)` | 열린 연결(쓰는 중 + 유휴)의 상한 | 0 — 상한 없음 | 1.2 |
| `SetMaxIdleConns(n)` | 풀에 남겨 두는 유휴 연결의 상한 | 2 | 1.1 |
| `SetConnMaxLifetime(d)` | 연결을 다시 쓸 수 있는 가장 긴 나이 | 0 — 나이로 닫지 않음 | 1.6 |
| `SetConnMaxIdleTime(d)` | 연결이 유휴로 있을 수 있는 가장 긴 시간 | 0 — 유휴 시간으로 닫지 않음 | 1.15 |

고루틴 여덟이 동시에 20 ms 짜리 쿼리를 하나씩 보내는 일을 다섯 판 되풀이했다(쿼리 40번).

```text
기본값                                    연 연결=32  닫은 연결=30  Open=2  Idle=2  WaitCount=0   MaxIdleClosed=30
SetMaxIdleConns(8)                        연 연결=8   닫은 연결=0   Open=8  Idle=8  WaitCount=0   MaxIdleClosed=0
SetMaxOpenConns(4)                        연 연결=12  닫은 연결=10  Open=2  Idle=2  WaitCount=20  MaxIdleClosed=10
SetMaxOpenConns(4) · SetMaxIdleConns(4)   연 연결=4   닫은 연결=0   Open=4  Idle=4  WaitCount=20  MaxIdleClosed=0
SetMaxIdleConns(8) · SetMaxOpenConns(4)   연 연결=4   닫은 연결=0   Open=4  Idle=4  WaitCount=20  MaxIdleClosed=0
```

- ★ **기본값은 동시에 온 만큼 연결을 열고, 돌아온 것 가운데 둘만 남기고 닫는다.** 쿼리 40번에 연결을 32번 열었다. 판마다 여섯을 닫고 다음 판에 여섯을 다시 연다. 공식 문서는 유휴 상한을 올리면 「can avoid frequent reconnects in programs with significant parallelism」이라고 적는다.
- **유휴 상한을 8 로 올리면 여덟 연결로 40번을 다 했다.** 그 대신 조용할 때도 여덟이 열려 있다. 그것을 줄이는 것이 `SetConnMaxIdleTime` 이다.
- ★ **상한 4 는 DB 가 보는 연결을 넷으로 막고, 넘는 요청은 기다리게 한다.** `WaitCount=20` 은 판마다 넷이 기다렸다는 뜻이다. 공식 문서는 이 상한이 DB 사용을 「similar to acquiring a lock or semaphore」로 만들어 교착이 생길 수 있다고 적는다((4)절에서 본다).
- **유휴 상한은 열린 연결의 상한을 넘지 못한다.** 마지막 줄은 유휴 8 을 먼저 주었지만 상한 4 를 주자 4 로 줄었다. 셋째 줄처럼 상한만 주고 유휴를 기본 2 로 두면 넷 가운데 둘을 판마다 닫고 다시 연다.
- `DBStats` 는 `db.Stats()` 가 돌려주는 값이다. `OpenConnections` · `InUse` · `Idle` 은 지금의 상태이고 `WaitCount` · `WaitDuration` · `MaxIdleClosed` · `MaxIdleTimeClosed` · `MaxLifetimeClosed` 는 쌓이는 수다(`OpenConnections` 는 1.5, `MaxIdleTimeClosed` 는 1.15, 나머지는 1.11 부터).

상한을 몇으로 둘지는 이 글이 답하지 않는다. DB 의 연결 한도와 인스턴스 수로 계산하는 법은 [`cs/database/21`](../../../../cs/database/21-connection-pooling/)에 있다.

### (4) 트랜잭션은 연결 하나만 쓴다 — `tx` 를 연 채 부르는 `db`

**언제 쓰나** — 트랜잭션 안에서 쓴 값이 같은 함수의 다음 읽기에 보이지 않을 때. 트랜잭션을 쓰는 핸들러가 부하에서 함께 멈출 때.

```text
tx 의 문장 셋이 쓴 연결: 1 1 1 · 그 사이 db 의 문장이 쓴 연결: 2
커밋 전  tx 로 읽은 stock = 9 · db 로 읽은 stock = (ErrNoRows)
Commit: <nil>
커밋 뒤  db 로 읽은 stock = 9
```

- ★ **`db.Begin` 이 돌려준 `Tx` 의 문장은 모두 같은 연결로 나간다.** 문서의 「bound to a single connection」이다. 트랜잭션은 DB 쪽에서 연결(세션)에 딸린 상태라, 문장이 다른 연결로 나가면 같은 트랜잭션이 아니다.
- ★ **`tx` 를 연 채 `db.Query` 를 부르면 그 문장은 다른 연결로, 트랜잭션 밖에서 나간다.** 위에서 `db` 로 읽은 `stock` 은 커밋 전의 쓰기를 보지 못했다. 공식 문서는 이것이 「an inconsistent view of the state of the database or even causing deadlocks」를 부른다고 적는다. 컴파일러는 이 실수를 막지 못한다 — `*sql.DB` 와 `*sql.Tx` 는 같은 이름의 메서드를 갖고 있어서, 변수 이름 하나만 바꿔 쓰면 된다.
- **`BEGIN` · `COMMIT` 을 `db.Exec` 로 직접 보내지 않는다.** `db.Exec` 는 부를 때마다 풀의 아무 연결이나 쓰므로 `BEGIN` 과 그 뒤의 문장이 같은 연결로 간다는 보장이 없다. 공식 문서가 이것을 금한다.

같은 실수를 상한 1 에서 하면 교착이 된다.

```text
상한 1 · tx 를 연 채 db.QueryRowContext(200ms): context deadline exceeded
같은 읽기를 tx 로: 1 <nil>
```

- **하나뿐인 연결은 `tx` 가 빌렸고, `db` 의 쿼리는 그 연결이 돌아오기를 기다린다.** 그런데 연결을 돌려줄 `Commit` 은 이 쿼리가 끝나야 불린다. context 가 없었다면 영원히 기다린다. 상한이 1 이 아니어도, 동시 요청 수가 상한과 같아지면 모든 고루틴이 트랜잭션 하나씩을 연 채 두 번째 연결을 기다리게 된다 — [`cs/database/21`](../../../../cs/database/21-connection-pooling/) 5절의 풀 교착이다.
- 트랜잭션이 아니면서 같은 연결이어야 하는 일(세션 변수 · 임시 테이블 · 잠금 함수)에는 `db.Conn(ctx)` 가 연결 하나를 따로 빌려준다(1.9 부터). 쓰고 나면 `Conn.Close` 로 돌려준다.

### (5) `Commit` 과 `Rollback` 의 꼴 — `defer tx.Rollback()` 과 `ErrTxDone`

**언제 쓰나** — 트랜잭션을 쓰는 함수를 새로 쓸 때. 에러 갈래마다 `Rollback` 을 적은 코드를 고칠 때.

```text
커밋 뒤  tx.Exec: sql: transaction has already been committed or rolled back · Is(ErrTxDone) = true
커밋 뒤  tx.Rollback: sql: transaction has already been committed or rolled back · Is(ErrTxDone) = true
연 연결=2 닫은 연결=0 커밋=1 롤백=0

끝내지 않은 트랜잭션 셋 뒤: InUse=3 Idle=0 · 연 연결=3 닫은 연결=0 커밋=0 롤백=0 · db 로 읽은 a = (ErrNoRows)
```

- ★ **끝난 트랜잭션에 부른 `Rollback` 은 드라이버까지 가지 않고 `ErrTxDone` 만 돌려준다.** 드라이버가 센 롤백은 0 이다. 그래서 `BeginTx` 바로 아래에 `defer tx.Rollback()` 을 한 줄 두고 마지막에 `Commit` 을 부르는 꼴이 성립한다 — 커밋까지 갔으면 미뤄 둔 롤백은 아무 일도 하지 않고, 도중에 `return` 했으면 롤백한다. 공식 문서의 예가 이 꼴이고 「making the deferred rollback call a no-op」이라고 적는다. `defer` 가 함수가 끝날 때 도는 것은 [26번](../26-defer-evaluation-lifo-named-results-and-loops/)이다.
- **`Commit` 의 에러는 꼭 본다.** 공식 문서는 `Commit` 이 실패하면 그 `Tx` 의 `Query` · `Exec` 결과를 모두 「should be discarded as invalid」라고 적는다. `Commit` 이 `nil` 을 돌려주기 전에는 쓴 것이 확정되지 않았다.
- ★ **끝내지 않은 트랜잭션은 연결을 돌려주지 않는다.** `Commit` 도 `Rollback` 도 부르지 않고 떠난 트랜잭션 셋이 연결 셋을 쓰는 중으로 남겼고, 쓴 값은 밖에서 보이지 않았다. 함수가 `tx` 변수를 버리고 떠난 것만으로는 패키지가 롤백해 주지 않는다. 이 실험의 트랜잭션은 취소되지 않는 context(`db.Begin`)로 열었다 — 취소되는 context 로 `BeginTx` 했다면 그 context 가 끝날 때 패키지가 롤백한다((6)절). (2)의 닫지 않은 `Rows` 와 같은 누수이고, 진짜 DB 에서는 그 트랜잭션이 잡은 잠금도 함께 남는다.
- 격리 수준과 읽기 전용은 `BeginTx` 의 둘째 인자 `*sql.TxOptions` 로 준다. `nil` 이면 드라이버의 기본값이다. 드라이버가 그 수준을 받지 못하면 `BeginTx` 가 에러를 돌려준다. 수준마다의 뜻은 [`cs/database/14`](../../../../cs/database/14-isolation-levels-and-anomalies/)다.

### (6) context 가 미치는 세 자리 — 풀 대기 · 실행 중인 문장 · 트랜잭션

**언제 쓰나** — 느린 쿼리가 요청의 타임아웃을 넘겨도 돌아오지 않을 때. 요청의 context 를 `BeginTx` 에 넘길지 정할 때.

`database/sql` 의 메서드는 대부분 둘씩 있다 — `Query` 와 `QueryContext`, `Exec` 와 `ExecContext`, `Begin` 과 `BeginTx`(context 를 받는 쪽은 1.8 부터). context 를 받지 않는 쪽은 안에서 `context.Background()` 를 쓴다. 취소가 미치는 자리는 셋이다.

**첫째, 풀에서 연결을 기다리는 동안.** (2)와 (4)에서 본 `context deadline exceeded` 가 이것이다. 이 대기는 패키지 안의 일이라 드라이버와 상관없이 끊긴다.

**둘째, 문장이 실행되는 동안 — 드라이버가 해 주어야 한다.** 1초 걸리는 문장에 200 ms 타임아웃을 걸고 드라이버 둘로 돌렸다.

```text
context 를 보는 드라이버        600ms 안에 돌아왔나=true   QueryContext err=context deadline exceeded  Is(DeadlineExceeded)=true
context 를 보지 않는 드라이버   600ms 안에 돌아왔나=false  QueryContext err=<nil>                      Is(DeadlineExceeded)=false
```

- ★ **context 를 받는 인터페이스를 구현하지 않은 드라이버에서는 타임아웃이 지나도 호출이 돌아오지 않았다.** 패키지 문서의 「Drivers that do not support context cancellation will not return until after the query is completed」 그대로다. 1초를 다 기다린 뒤 돌아왔고, 그때 `QueryContext` 가 돌려준 에러는 `nil` 이었다.
- **늦게 돌아온 그 `Rows` 를 읽으면 실행마다 달랐다.** 스무 번씩 세 차례(60번) 돌려, 59번은 행 하나를 읽고 `rows.Err()` 도 `nil` 이었고 1번은 행을 읽지 못한 채 `rows.Err()` 가 `context deadline exceeded` 였다. 60번을 다시 돌리니 58번 · 1번에 더해, 행 하나를 읽고도 `rows.Err()` 가 `context deadline exceeded` 인 것이 1번 있었다. 패키지가 끝난 context 를 보고 `Rows` 를 닫는 일을 다른 고루틴에서 하므로 읽는 쪽과 앞뒤가 정해져 있지 않다. 타임아웃을 다섯 배 넘긴 쿼리가 에러 없이 성공한 것처럼 보일 수 있다는 뜻이다.
- **돌아왔다는 것과 DB 가 그 문장을 멈췄다는 것은 다른 일이다.** 드라이버가 취소를 서버에 어떻게 전하는지, 전해도 서버가 멈추는지는 [`cs/ops-patterns/deadline-propagation`](../../../../cs/ops-patterns/deadline-propagation/) 3절이 정본이다. 서버 쪽 제한을 함께 거는 까닭도 거기에 있다.
- **`Rows` 를 읽는 동안에도 그 context 가 살아 있어야 한다.** 패키지는 쿼리의 context 가 끝나면 `Rows` 를 닫는다. `QueryContext` 를 부른 함수가 `defer cancel()` 을 하고 `Rows` 를 밖으로 돌려주면, 받는 쪽이 행을 읽을 수 있는지는 닫는 고루틴과의 앞뒤에 달린다. 가짜 드라이버로 돌리니 받고 50 ms 뒤에 읽으면 스무 번 모두 0 행에 `context canceled` 였고, 받자마자 읽으면 2000번 가운데 1999번은 세 행이 다 읽혔다. 시험에서는 되다가 운영에서 가끔 비는 꼴이다.

**셋째, 트랜잭션 전체 — `BeginTx` 에 넘긴 context.** 트랜잭션에서 문장 하나를 실행한 뒤 그 context 를 취소했다.

```text
Resetter = false
  취소 전 tx.ExecContext: <nil>
  취소 뒤 연 연결=1 닫은 연결=1 커밋=0 롤백=1
  취소 뒤 tx.ExecContext: sql: transaction has already been committed or rolled back
  취소 뒤 tx.Commit: sql: transaction has already been committed or rolled back · Is(ErrTxDone) = true · Is(Canceled) = false
  db 로 읽은 paid: "" sql: no rows in result set · InUse=0 Idle=1 · 연 연결=2 닫은 연결=1 커밋=0 롤백=1
Resetter = true
  취소 뒤 연 연결=1 닫은 연결=0 커밋=0 롤백=1
```

- ★ **`BeginTx` 의 context 가 취소되면 코드가 아무것도 부르지 않아도 패키지가 롤백한다.** 드라이버가 센 롤백이 1 이 됐고 쓴 값은 남지 않았다. 그 뒤의 `tx.Exec` 와 `tx.Commit` 은 `ErrTxDone` 을 받는다. HTTP 요청의 context 를 넘겼다면, 클라이언트가 끊는 순간 트랜잭션이 롤백된다는 뜻이다.
- **에러는 「취소됐다」가 아니라 「이미 끝난 트랜잭션」으로 왔다.** `errors.Is(err, context.Canceled)` 는 거짓이었다. 까닭을 알려면 `ctx.Err()` 를 따로 본다.
- **이 판은 그 연결을 닫아 버렸다.** 드라이버의 연결이 `SessionResetter` 와 `Validator` 를 둘 다 구현했을 때(`Resetter = true`)만 풀로 돌려보냈다. 취소가 잦으면 연결을 다시 맺는 일이 늘 수 있다.
- **문장에만 짧은 context 를 주고 트랜잭션은 `Background` 로 열면, 그 문장의 타임아웃은 트랜잭션을 끝내지 않았다.** 가짜 드라이버에서는 그 뒤의 `Exec` 와 `Commit` 이 됐다(커밋 1). 진짜 DB 에서 문장이 실패한 트랜잭션을 이어 쓸 수 있는지는 DB 마다 다르다 — 실패했으면 롤백하는 쪽이 안전하다.

### (7) 끊긴 연결 — 수명과 `ErrBadConn` 재시도

**언제 쓰나** — 한동안 조용하던 서비스의 첫 요청이 가끔 실패할 때. DB 앞의 장비가 오래된 연결을 끊을 때.

```text
첫 쿼리가 쓴 연결 = 1 · 150ms 뒤의 쿼리가 쓴 연결 = 2 err = <nil>
연 연결=2 닫은 연결=1 커밋=0 롤백=0 · MaxLifetimeClosed=1

끊긴 연결 1 뒤의 db 쿼리: 쓴 연결 = 2 err = <nil> · 연 연결=2 닫은 연결=1 커밋=0 롤백=0
트랜잭션의 연결 2 이 끊긴 뒤 tx.Exec: driver: bad connection
tx.Commit: driver: bad connection
db 로 읽은 x: "" sql: no rows in result set · 연 연결=3 닫은 연결=2 커밋=0 롤백=0
```

- **`SetConnMaxLifetime(50ms)` 에서 150 ms 뒤의 쿼리는 나이 든 연결 1 을 닫고 새 연결 2 를 썼다.** 호출한 쪽에는 에러가 보이지 않는다. 문서는 「Expired connections may be closed lazily before reuse」라고 적는다 — 정한 시각에 딱 닫는다는 약속이 아니다. 이 값은 DB 나 중간 장비가 연결을 끊는 시간보다 짧게 둔다([`cs/database/21`](../../../../cs/database/21-connection-pooling/) 4절).
- ★ **풀에서 꺼낸 연결이 이미 끊겨 있으면 `db` 의 메서드는 스스로 다시 한다.** 드라이버가 `driver.ErrBadConn` 을 돌려주면 패키지는 풀의 연결로(쉬는 연결이 없으면 새로 열어) 두 번까지 해 보고(`maxBadConnRetries = 2`), 둘 다 `ErrBadConn` 이면 새 연결을 열어 한 번 더 한다. 위에서는 쉬는 연결이 끊긴 1 하나뿐이라 둘째 시도가 새 연결 2 를 열었고, 호출한 쪽은 에러 없이 그 답을 받았다.
- **그래서 드라이버는 「서버가 이 문장을 실행했을 수도 있다」면 `ErrBadConn` 을 돌려주면 안 된다.** `ErrBadConn` 의 문서가 「To prevent duplicate operations」라며 이것을 요구한다. 패키지의 재시도가 쓰기를 두 번 실행하지 않는 것은 드라이버가 이 약속을 지킬 때다.
- ★ **트랜잭션 안에서는 다시 하지 않는다.** 트랜잭션이 쓰던 연결이 끊기자 `tx.Exec` 와 `tx.Commit` 이 `driver: bad connection` 을 그대로 돌려줬고 쓴 값은 남지 않았다. 앞의 문장들이 그 연결에 딸려 있었으므로 다른 연결로 이어 갈 수 없다. 트랜잭션을 처음부터 다시 할지는 호출한 코드가 정한다 — 다시 해도 되는 조건은 [`cs/ops-patterns/01`](../../../../cs/ops-patterns/01-retry-backoff/)이다.

## 문법 — 형태와 규칙

### 형태

```go
db, err := sql.Open("드라이버 이름", dsn) // 프로그램에서 한 번
if err != nil { return err }
db.SetMaxOpenConns(10)
db.SetMaxIdleConns(10)
db.SetConnMaxLifetime(30 * time.Minute)
if err := db.PingContext(ctx); err != nil { return err }

rows, err := db.QueryContext(ctx, "SELECT id, name FROM album WHERE artist = ?", artist)
if err != nil { return err }
defer rows.Close()
for rows.Next() {
	if err := rows.Scan(&id, &name); err != nil { return err }
}
if err := rows.Err(); err != nil { return err }

tx, err := db.BeginTx(ctx, nil)
if err != nil { return err }
defer tx.Rollback()
if _, err := tx.ExecContext(ctx, "UPDATE album SET quantity = quantity - ? WHERE id = ?", n, id); err != nil {
	return err
}
return tx.Commit()
```

위 조각은 형태만 보이는 글이고 돌리지 않았다(진짜 드라이버가 없다). 설정의 수 10 과 30분은 자리를 채운 값이다. 동작은 (1) \~ (7)에서 가짜 드라이버로 확인했다. 값은 문자열로 이어 붙이지 않고 자리 표시자(`?` · `$1` — 드라이버마다 다르다)의 인자로 넘긴다([`cs/security/18`](../../../../cs/security/18-injection/)).

### 금지 사례 — 누가 잡나

| 쓴 꼴 | 이 판에서 본 것 | 누가 잡나 | 절 |
|---|---|---|---|
| `Open` 의 에러만 보고 DB 가 살아 있다고 믿기 | 연 연결 0 | 아무도 — `Ping` 을 부른다 | (1) |
| `rows.Next()` 도중에 `Close` 없이 `return` | 쿼리 5번에 `InUse=5` | 아무도 — `DBStats` 로 본다 | (2) |
| `db.QueryRow(...)` 만 부르고 `Scan` 안 함 | 쿼리 5번에 `InUse=5` | 아무도 | (2) |
| `tx` 를 연 채 `db.Query` | 커밋 전의 쓰기가 안 보임 · 상한 1 에서 멈춤 | 아무도 | (4) |
| `Commit` 도 `Rollback` 도 없이 `return` | 트랜잭션 셋에 `InUse=3` | 아무도 | (5) |
| `tx.Commit()` 의 에러를 버리기 | 취소 · 끊긴 연결에서 에러가 났고 값은 남지 않았다 | 아무도 | (6) · (7) |

`go vet ./...` 는 위 꼴이 들어 있는 프로그램 전부에서 아무것도 알리지 않았다.

## 어디서 틀리나

### 1. 「`sql.Open` 이 성공했으니 DB 에 붙었다」

(1)에서 핸들을 만든 직후에 열린 연결은 0개였다. 첫 연결은 `Ping` 이나 첫 쿼리에서 열린다.

### 2. 「`Rows` 는 GC 가 치워 주니 닫지 않아도 된다」

(2)에서 닫지 않은 `Rows` 다섯이 연결 다섯을 쓰는 중으로 남겼고, 상한 2 에서는 셋째 쿼리가 풀에서 기다리다 끝났다.

### 3. 「풀에는 적당한 기본 상한이 있다」

(3)에서 기본값은 동시 요청 여덟에 연결 여덟을 열었다. 상한의 기본값은 0, 곧 무제한이다. 기본값이 작은 쪽은 유휴 연결(2)이다.

### 4. 「트랜잭션을 열었으니 그 함수의 DB 호출은 다 트랜잭션 안이다」

(4)에서 `db` 로 부른 읽기는 다른 연결로 나가 커밋 전의 쓰기를 보지 못했다. 트랜잭션 안인 것은 `tx` 의 메서드로 부른 문장뿐이다.

### 5. 「`defer tx.Rollback()` 은 커밋한 것을 되돌린다」

(5)에서 커밋 뒤의 `Rollback` 은 `ErrTxDone` 만 돌려줬고 드라이버의 롤백 수는 0 이었다.

### 6. 「`QueryContext` 에 타임아웃을 주면 그 시간 안에 돌아온다」

(6)에서 context 를 보지 않는 드라이버는 1초를 다 쓰고 에러 없이 돌아왔다. 풀 대기는 패키지가 끊지만 실행 중인 문장은 드라이버가 끊어야 한다.

### 7. 「끊긴 연결은 패키지가 알아서 다시 한다」

(7)에서 다시 한 것은 트랜잭션 밖의 호출뿐이다. 트랜잭션 안에서는 에러가 그대로 올라왔다.

## 구현 세부사항 대 언어 보장

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| ★ **표준 라이브러리 계약** | `DB` 는 풀이고 여러 고루틴에서 안전하다 · `Open` 은 연결을 만들지 않을 수 있다 · 상한의 기본값 0 · 끝까지 읽은 `Rows` 는 저절로 닫힌다 · `Tx` 는 연결 하나를 쓴다 · 끝난 `Tx` 의 연산은 `ErrTxDone` · `BeginTx` 의 context 가 취소되면 롤백 | `go doc database/sql` |
| **문서가 「바뀔 수 있다」고 적은 것** | 유휴 연결의 기본값 2 | `SetMaxIdleConns` 의 문서 |
| **이 판의 구현** | `ErrBadConn` 재시도 횟수 · 취소된 트랜잭션의 연결을 닫는 조건 · 취소 뒤 `Commit` 이 `ErrTxDone` 으로 오는 것 · `Scan` 하지 않은 `Row` 가 연결을 돌려주지 않는 것 · 에러 문구 | `sql.go`(1.27.1) · (2) · (6) · (7) |
| **드라이버** | context 취소를 서버에 전하는가 · 기본 격리 수준 · 자리 표시자 · 문장이 실패한 트랜잭션을 이어 쓸 수 있는가 | 그 드라이버와 DB 의 문서 |

`go.mod` 의 `go` 줄이 이 패키지의 동작을 바꾸는 자리는 이 글의 범위에서 찾지 못했다.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 핸들 만들기 | 시작할 때 한 번 `Open` 하고 `PingContext` | 요청마다 `Open` · `Close` |
| 요청을 처리하는 코드 | `QueryContext` · `ExecContext` · `BeginTx` 에 요청의 context | context 없는 `Query` · `Exec` |
| 결과 읽기 | `defer rows.Close()` 와 끝의 `rows.Err()` | 도중의 `return` 에 `Close` 없이 |
| 한 행 | `QueryRowContext(...).Scan(...)` 과 `sql.ErrNoRows` 가르기 | `Scan` 없는 `QueryRow` |
| 여러 문장이 함께 되거나 함께 안 돼야 할 때 | `BeginTx` → `defer tx.Rollback()` → `tx` 의 메서드 → `Commit` | `db.Exec("BEGIN")` · `tx` 안의 `db` 호출 |
| 커밋한 뒤에 꼭 해야 하는 일 | 요청의 취소와 끊은 context(34번의 `WithoutCancel`)에 자기 타임아웃 | 이미 취소됐을 수 있는 요청의 context |
| DB 의 연결 한도가 있는 운영 | `SetMaxOpenConns` 와 같은 값의 `SetMaxIdleConns` · `SetConnMaxLifetime` | 기본값(무제한)으로 두기 |

## 핵심 문장

1. ★ **`sql.DB` 는 연결이 아니라 풀이다. `Open` 은 연결을 열지 않고, 핸들은 한 번 만들어 끝까지 쓴다.**
2. ★ **연결은 `Rows` 가 닫히거나 끝까지 읽히거나 `Row.Scan` 이 불릴 때, 그리고 `Tx` 가 `Commit` · `Rollback` 될 때 풀로 돌아온다. 그 전에는, 넘긴 context 가 끝나 패키지가 닫거나 롤백하지 않는 한 쓰는 중이다.**
3. **기본값은 열린 연결이 무제한이고 유휴 연결이 2 다. 상한을 두면 넘는 호출은 기다리고, 기다림은 context 로만 끊긴다.**
4. ★ **트랜잭션 안인 것은 `tx` 의 메서드로 부른 문장뿐이다. 같은 함수의 `db` 호출은 다른 연결로, 트랜잭션 밖에서 나간다.**
5. **`defer tx.Rollback()` 은 커밋 뒤에는 `ErrTxDone` 만 돌려주는 빈 호출이다. `Commit` 의 에러가 `nil` 이어야 확정이다.**
6. ★ **context 는 풀 대기 · 실행 중인 문장 · 트랜잭션 전체에 미친다. 가운데 것은 드라이버가 해 주어야 하고, `BeginTx` 의 context 가 취소되면 패키지가 롤백한다.**
7. **끊긴 연결의 재시도는 트랜잭션 밖에서만 일어난다.**

## 관련 자료

- [34번 — `context`](../34-context-cancellation-deadlines-and-values/) — 취소의 전파와 `DeadlineExceeded` · `WithoutCancel`. 이 편은 그 취소가 DB 호출에 미치는 자리만 본다.
- [47번 — `net/http` 클라이언트](../47-net-http-client-reuse-timeouts-and-closing-body/) — 본문을 읽고 닫아야 연결이 풀로 돌아오는 같은 구조.
- [26번 — `defer`](../26-defer-evaluation-lifo-named-results-and-loops/) · [24번 — `errors.Is`](../24-error-wrapping-and-errors-is-as-join/) — `defer tx.Rollback()` 과 `sql.ErrNoRows` · `sql.ErrTxDone` 을 가르는 법.
- [31번 — 고루틴 누수](../31-goroutine-leaks/) — 풀에서 끝없이 기다리는 고루틴이 그 한 꼴이다.
- [45번 — `encoding/json`](../45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/) — `sql.NullInt64` 가 JSON 에서 어떻게 읽히는가.
- [`cs/database/21` — 커넥션 풀](../../../../cs/database/21-connection-pooling/) — 풀의 크기 · 수명 규칙 · 풀 교착.
- [`cs/database/24` — 앱 코드의 트랜잭션 경계](../../../../cs/database/24-transaction-boundaries-in-app-code/) · [`cs/database/13`](../../../../cs/database/13-transactions-acid/) · [`cs/database/14`](../../../../cs/database/14-isolation-levels-and-anomalies/) — 경계를 어디에 두나, 트랜잭션과 격리 수준의 뜻.
- [`cs/ops-patterns/deadline-propagation`](../../../../cs/ops-patterns/deadline-propagation/) · [`cs/database/22`](../../../../cs/database/22-database-side-timeouts/) — 취소가 DB 서버에 전해지는 길과 서버 쪽 제한.

## 용어 풀이

> **연결 풀(connection pool)** — 열어 둔 DB 연결을 모아 두고 호출마다 빌려줬다 돌려받는 곳. `sql.DB` 가 곧 풀이다.

> **유휴 연결(idle connection)** — 열려 있지만 지금 아무 호출도 쓰지 않는 연결. `DBStats.Idle` 이 그 수이고 `InUse` 가 쓰는 중인 수다.

> **드라이버(driver)** — `database/sql/driver` 의 인터페이스를 구현해 특정 DB 와 실제로 말을 주고받는 패키지. 표준 라이브러리에는 들어 있지 않다.

> **DSN(data source name)** — 드라이버에 넘기는 접속 문자열. 꼴은 드라이버마다 다르다.

## 더 들어가면

- **준비된 문장(`db.Prepare` · `sql.Stmt`)** — `Stmt` 는 연결마다 따로 준비되고 패키지가 그것을 대신 관리한다. 트랜잭션 안에서는 `tx.Stmt` 를 쓴다. 이 글에서는 돌리지 않았다.
- **`NULL` 과 `Scan`** — `sql.NullString` 류와 제네릭 `sql.Null[T]`, `Scanner` · `Valuer` 인터페이스. 열의 값이 Go 값으로 바뀌는 규칙은 `Rows.Scan` 의 문서에 있다.
- **진짜 드라이버의 취소** — 드라이버가 취소를 서버에 보내는 방식과 그때 연결을 어떻게 하는지는 드라이버마다 다르다. 이 글은 어느 드라이버도 돌리지 않았다.
- **`connectionCleaner`** — 수명이 지난 유휴 연결을 뒤에서 닫는 고루틴. 이 글은 닫힌 수만 셌고 언제 도는지는 캐지 않았다.

## 실행 환경

**기준 소스** — 이 툴체인의 `go doc database/sql` 과 `go doc database/sql/driver`(1.27.1), 같은 판의 `src/database/sql/sql.go` · `ctxutil.go`, Go 공식 문서 [Accessing relational databases](https://go.dev/doc/database/) 묶음의 [Opening a database handle](https://go.dev/doc/database/open-handle) · [Managing connections](https://go.dev/doc/database/manage-connections) · [Executing transactions](https://go.dev/doc/database/execute-transactions) · [Canceling in-progress operations](https://go.dev/doc/database/cancel-operations) · [Querying for data](https://go.dev/doc/database/querying), 그리고 [릴리스 기록](https://go.dev/doc/devel/release). 메서드가 들어온 판은 툴체인의 `api/go1.N.txt` 에서 확인했다. 웹 문서는 2026-12-31 기준일에 받은 판이다.
**실행 검증** — 출력 블록은 모두 `go1.27.1 linux/amd64` 에서 가짜 드라이버(`fake` 패키지)와 프로그램 여섯(`t53pool` · `t53idle` · `t53tx` · `t53ctx` · `t53bad` · `t53late`)을 실제로 돌려 받은 것이다. 표 꼴의 블록은 탭을 공백으로 바꿔 열을 맞췄고 (6)의 둘째 `Resetter` 덩이는 달라진 한 줄만 실었다. 「문법 — 형태」의 조각은 돌리지 않았다.
**돌리지 않은 것** — 진짜 DB 와 진짜 드라이버(Docker 를 쓰지 않는 환경이다) · `SetConnMaxIdleTime` · `db.Conn` · 준비된 문장 · 격리 수준을 준 `BeginTx`.
**경계** — 풀의 크기와 수명 값의 계산은 [`cs/database/21`](../../../../cs/database/21-connection-pooling/), 트랜잭션의 경계와 격리 수준은 [`cs/database/24`](../../../../cs/database/24-transaction-boundaries-in-app-code/) · [`14`](../../../../cs/database/14-isolation-levels-and-anomalies/), 취소가 서버에 전해지는 길은 [`cs/ops-patterns/deadline-propagation`](../../../../cs/ops-patterns/deadline-propagation/), SQL 주입은 [`cs/security/18`](../../../../cs/security/18-injection/)이 정본이다.
선행 — [34번](../34-context-cancellation-deadlines-and-values/) · [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/).
