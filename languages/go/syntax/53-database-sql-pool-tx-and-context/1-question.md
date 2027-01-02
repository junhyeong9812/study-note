# go/syntax/53 — `database/sql`: 연결 풀 · 트랜잭션 · `context` — 질문

## 이 파일을 푸는 법

- **예측 문항은 코드만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 호출은 풀에서 연결을 빌렸나, 돌려줬나, 아직 빌린 채인가」** 를 먼저 적는다.
- 문항마다 나오는 **가짜 드라이버**는 진짜 DB 가 아니다. `database/sql` 패키지가 드라이버를 어떻게 부르는지만 센다. 답에 「DB 가 이렇게 한다」를 적고 싶어지면 그것이 패키지의 일인지 드라이버의 일인지부터 가른다.
- **「문서가 약속한 것」 · 「이 판의 구현」 · 「드라이버마다 다른 것」을 갈라** 적어라.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 프로그램의 `fake.Driver` 는 진짜 DB 없이 `database/sql` 밑에 끼우는 가짜 드라이버다. 연결을 열 때마다 1부터 번호를 매기고, `Counts()` 는 그때까지 연 연결 수와 닫은 연결 수를 글자로 돌려준다. 문장 `id` 는 그 문장을 실행한 연결의 번호 한 행을 돌려준다. `Counts()` 가 찍는 「연 연결」은 세 자리 (가) · (나) · (다)에서 각각 몇이겠는가? 쿼리 셋이 찍는 연결 번호는 무엇이겠는가? 이 결과로 보면, 프로그램이 시작할 때 「DB 에 붙을 수 있는가」를 확인하려면 무엇을 불러야 하는가?

```go
d := &fake.Driver{}
db := sql.OpenDB(d)
fmt.Println(d.Counts()) // (가)
err := db.Ping()
fmt.Println(d.Counts(), err) // (나)
var id int
for i := 0; i < 3; i++ {
	db.QueryRow("id").Scan(&id)
	fmt.Println(id)
}
fmt.Println(d.Counts()) // (다)
```

2. (예측) ★ 가짜 드라이버 `fake.Driver` 는 연결을 열 때마다 수를 센다(`d.Opened()`). 문장 `rows 3` 은 세 행을, `put k v` 는 쓰기 하나를 실행한다. 아래의 일곱 함수마다 **새 `sql.DB` 를 만들어 그 함수를 다섯 번** 부른 뒤 `d.Opened()` 와 `db.Stats().InUse`(쓰는 중인 연결 수)를 찍는다. 풀의 설정은 건드리지 않았다. 일곱 가운데 `InUse` 가 0 이 아닌 것은 어느 것이고, 그때 연 연결은 몇이겠는가? 나머지는 연 연결이 몇이겠는가? (나)는 `Close` 를 부르지 않는데 (라)와 결과가 같겠는가, 다르겠는가?

```go
func a(db *sql.DB) { // (가)
	rows, _ := db.Query("rows 3")
	for rows.Next() {
	}
	rows.Close()
}
func b(db *sql.DB) { // (나)
	rows, _ := db.Query("rows 3")
	for rows.Next() {
	}
}
func c(db *sql.DB) { // (다)
	rows, _ := db.Query("rows 3")
	rows.Next()
	rows.Close()
}
func d(db *sql.DB) { // (라)
	rows, _ := db.Query("rows 3")
	rows.Next()
}
func e(db *sql.DB) { // (마)
	var v int
	db.QueryRow("rows 3").Scan(&v)
}
func f(db *sql.DB) { // (바)
	_ = db.QueryRow("rows 3")
}
func g(db *sql.DB) { // (사)
	db.Exec("put k v")
}
```

3. (경계) 아래 프로그램은 가짜 드라이버(연결을 열 때마다 1부터 번호를 매기고, 문장 `rows 3` 은 세 행을, `id` 는 그 연결의 번호 한 행을 돌려준다)로 풀의 상한을 2 로 두고 돈다. (가)의 `QueryContext` 는 어떻게 끝나겠는가 — 곧바로인가 200 ms 뒤인가, 에러는 무엇인가? 그 직후 `db.Stats()` 의 `OpenConnections` · `InUse` · `WaitCount` 는 각각 몇이겠는가? (가)를 context 없는 `db.Query("id")` 로 썼다면 어떻게 되겠는가? (나)의 쿼리는 되겠는가 — 된다면 몇 번 연결을 쓰겠는가? 운영 중에 이 상황을 알아보려면 에러 문구와 `DBStats` 가운데 무엇을 봐야 하는가?

```go
d := &fake.Driver{}
db := sql.OpenDB(d)
db.SetMaxOpenConns(2)

r1, _ := db.Query("rows 3")
r1.Next()
r2, _ := db.Query("rows 3")
r2.Next()

ctx, cancel := context.WithTimeout(context.Background(), 200*time.Millisecond)
_, err := db.QueryContext(ctx, "id") // (가)
cancel()
fmt.Println(err, db.Stats())

r1.Close()
var id int
err = db.QueryRow("id").Scan(&id) // (나)
fmt.Println(err, id)
```

4. (예측) 가짜 드라이버는 연 연결 수(`d.Opened()`)를 세고, 문장 `sleep 20` 은 연결 하나를 20 ms 쓴 뒤 한 행을 돌려준다. 아래 `run` 은 고루틴 여덟이 동시에 쿼리 하나씩을 보내고 다 끝나기를 기다리는 일을 다섯 판 되풀이한다(쿼리는 모두 40번). `run` 을 부르기 전에 풀을 네 가지로 설정한다 — (가) 아무것도 설정하지 않음 (나) `db.SetMaxIdleConns(8)` (다) `db.SetMaxOpenConns(4)` (라) `db.SetMaxOpenConns(4)` 와 `db.SetMaxIdleConns(4)`. 설정마다 `d.Opened()` 는 몇이겠는가? `db.Stats().WaitCount` 가 0 이 아닌 설정은 어느 것이고 몇이겠는가? (가)와 (나)의 차이는 어디서 오고, (다)와 (라)의 차이는 어디서 오는가?

```go
func run(db *sql.DB) {
	for round := 0; round < 5; round++ {
		var wg sync.WaitGroup
		for g := 0; g < 8; g++ {
			wg.Add(1)
			go func() {
				defer wg.Done()
				var v string
				db.QueryRow("sleep 20").Scan(&v)
			}()
		}
		wg.Wait()
	}
}
```

5. (예측) ★ 가짜 드라이버는 연결을 열 때마다 1부터 번호를 매긴다. 문장 `id` 는 그 문장을 실행한 연결의 번호를, `put K V` 는 쓰기를, `get K` 는 값 한 행(없으면 0 행)을 실행한다. 트랜잭션 안의 `put` 은 커밋 전까지 그 트랜잭션에서만 보인다. 아래 `id(x)` 와 `get(x, key)` 는 `x.QueryRow(...)` 로 한 행을 읽어 돌려주는 도우미이고, `get` 은 행이 없으면 글자 `(없음)` 을 돌려준다. 풀의 설정은 건드리지 않았다. (가)의 네 수는 무엇이 찍히겠는가? (나)의 두 값은 각각 무엇이겠는가? 이 프로그램 맨 위에 `db.SetMaxOpenConns(1)` 한 줄을 더하면 (가)의 넷째 호출은 어떻게 되겠는가 — 그리고 그것은 언제 풀리겠는가?

```go
d := &fake.Driver{}
db := sql.OpenDB(d)
tx, _ := db.Begin()
fmt.Println(id(tx), id(tx), id(tx), id(db)) // (가)
tx.Exec("put stock 9")
fmt.Println(get(tx, "stock"), get(db, "stock")) // (나)
fmt.Println(tx.Commit())
fmt.Println(get(db, "stock"))
```

6. (왜) 트랜잭션을 쓰는 Go 함수는 흔히 아래 꼴로 쓴다. `Commit` 이 성공한 뒤에도 함수가 끝날 때 미뤄 둔 `tx.Rollback()` 이 불린다 — 커밋한 것이 되돌려지지 않는 까닭을, 그 `Rollback` 호출이 무엇을 돌려주고 드라이버까지 가는지로 설명하라. 이 꼴에서 `defer tx.Rollback()` 줄을 빼고, 가운데 `ExecContext` 가 에러를 내 `return err` 로 떠나는 일이 세 번 일어났다면(넘긴 `ctx` 는 셋 다 `context.Background()` 다) `db.Stats().InUse` 는 어떻게 되겠는가? 그 세 트랜잭션이 쓴 값은 다른 연결에서 보이겠는가? `return tx.Commit()` 대신 `tx.Commit(); return nil` 로 써도 되겠는가?

```go
func transfer(ctx context.Context, db *sql.DB) error {
	tx, err := db.BeginTx(ctx, nil)
	if err != nil {
		return err
	}
	defer tx.Rollback()
	if _, err := tx.ExecContext(ctx, "put from 90"); err != nil {
		return err
	}
	if _, err := tx.ExecContext(ctx, "put to 110"); err != nil {
		return err
	}
	return tx.Commit()
}
```

7. (예측) 가짜 드라이버의 문장 `sleep 1000` 은 1초 뒤에 한 행을 돌려준다. 드라이버는 두 가지로 만들 수 있다 — (가) 연결이 `driver.QueryerContext` 를 구현해, 넘겨받은 context 가 끝나면 쉬는 것을 그만두고 그 에러를 돌려준다 (나) 연결이 context 를 받는 인터페이스를 하나도 구현하지 않는다(`Prepare` 와 옛 `Stmt.Query` 만 있다). 아래 코드를 두 드라이버로 돌린다. 각각 `QueryContext` 는 200 ms 쯤에 돌아오겠는가, 1초 뒤에 돌아오겠는가? 그때 `QueryContext` 가 돌려주는 `err` 는 각각 무엇이겠는가? (나)에서 돌아온 `rows` 를 읽으면 언제나 같은 결과가 나오겠는가? 이 결과에서 「`QueryContext` 에 타임아웃을 주었다」가 보장하는 것과 보장하지 않는 것을 갈라라. (가)에서 호출이 돌아왔다면 DB 서버가 그 문장을 멈췄다고 말할 수 있는가?

```go
ctx, cancel := context.WithTimeout(context.Background(), 200*time.Millisecond)
defer cancel()
start := time.Now()
rows, err := db.QueryContext(ctx, "sleep 1000")
fmt.Println(time.Since(start) < 600*time.Millisecond, err)
if err == nil {
	n := 0
	for rows.Next() {
		n++
	}
	fmt.Println(n, rows.Err())
	rows.Close()
}
```

8. (경계) ★ 가짜 드라이버는 연 연결 수 · 닫은 연결 수 · 커밋 수 · 롤백 수를 센다(`d.Counts()`). 문장 `put K V` 는 쓰기이고 트랜잭션 안에서는 커밋 전까지 밖에서 보이지 않는다. 아래 코드는 트랜잭션을 열 때 넘긴 context 를 도중에 취소한다(HTTP 요청의 context 를 넘겼는데 클라이언트가 끊은 경우와 같다). 코드는 `Rollback` 을 부르지 않는다. (가)에서 드라이버가 센 롤백은 몇이겠는가? (나)의 `tx.Commit()` 은 무엇을 돌려주겠는가 — `nil` 인가, 에러라면 `errors.Is(err, context.Canceled)` 는 참이겠는가? `paid` 는 다른 연결에서 보이겠는가? 커밋한 뒤에 「결제 완료 기록」을 꼭 남겨야 하는 코드라면 그 기록을 쓰는 호출에 이 `ctx` 를 넘겨도 되겠는가?

```go
ctx, cancel := context.WithCancel(context.Background())
tx, _ := db.BeginTx(ctx, nil)
_, err := tx.ExecContext(ctx, "put paid yes")
fmt.Println(err)
cancel()
time.Sleep(100 * time.Millisecond)
fmt.Println(d.Counts()) // (가)
err = tx.Commit()       // (나)
fmt.Println(err, errors.Is(err, context.Canceled))
```

9. (경계) 가짜 드라이버는 연결을 열 때마다 1부터 번호를 매기고 연 연결 수를 센다. `d.Break(n)` 은 n 번 연결을 「서버가 이미 끊은 연결」로 만든다 — 그 연결로 가는 다음 문장과 커밋에 드라이버가 `driver.ErrBadConn` 을 돌려준다. 문장 `id` 는 연결의 번호를, `put K V` 는 쓰기를 실행한다. (가)의 쿼리는 에러가 나겠는가 — 나지 않는다면 몇 번 연결의 답을 받겠는가? (나)의 `tx.Exec` 와 (다)의 `tx.Commit` 은 각각 무엇을 돌려주겠는가? `x` 는 남겠는가? (가)와 (나)가 다르게 다뤄지는 까닭은 무엇인가? (가)의 동작이 쓰기 문장에서도 안전하려면 드라이버가 무엇을 지켜야 하는가?

```go
d := &fake.Driver{}
db := sql.OpenDB(d)
var id int
db.QueryRow("id").Scan(&id)
d.Break(1)
err := db.QueryRow("id").Scan(&id) // (가)
fmt.Println(id, err)

tx, _ := db.Begin()
tx.QueryRow("id").Scan(&id)
tx.Exec("put x 1")
d.Break(id)
_, err = tx.Exec("put y 2") // (나)
fmt.Println(err)
fmt.Println(tx.Commit()) // (다)
```

10. (연결) ★ 한 서비스의 주문 핸들러가 아래와 같다(돌려 보지 않은 조각이다). 평소에는 잘 돌다가, 트래픽이 몰린 날 「DB 쪽에 연결이 너무 많다」는 에러가 나고, 상한을 두려고 `db.SetMaxOpenConns(20)` 을 넣자 이번에는 모든 요청이 응답 없이 멈췄다. 가끔은 재고가 줄었는데 주문이 없다는 신고도 온다. 이 코드에서 **연결이 풀로 돌아오지 않는 자리** · **트랜잭션 밖에서 나가는 문장** · **취소가 미치지 않는 자리** · **확정되지 않은 것을 확정된 것처럼 다루는 자리**를 모두 찾고, 각각 어떻게 고칠지 적어라. 다 고친 뒤에도 `database/sql` 만으로는 보장되지 않고 남는 것은 무엇인가?

```go
var db *sql.DB // main 에서 sql.Open 으로 한 번 만든다. 풀의 설정은 하지 않았다.

func order(w http.ResponseWriter, r *http.Request) {
	albumID, qty := r.FormValue("album"), r.FormValue("qty")

	rows, err := db.Query("SELECT id FROM album WHERE id = ?", albumID)
	if err != nil {
		http.Error(w, "db", 500)
		return
	}
	if !rows.Next() {
		http.Error(w, "no such album", 404)
		return
	}

	tx, err := db.Begin()
	if err != nil {
		http.Error(w, "db", 500)
		return
	}
	if _, err := tx.Exec("UPDATE album SET quantity = quantity - ? WHERE id = ?", qty, albumID); err != nil {
		http.Error(w, "db", 500)
		return
	}
	var left int
	db.QueryRow("SELECT quantity FROM album WHERE id = ?", albumID).Scan(&left)
	if left < 0 {
		tx.Rollback()
		http.Error(w, "sold out", 409)
		return
	}
	tx.Exec("INSERT INTO album_order (album_id, quantity) VALUES (?, ?)", albumID, qty)
	tx.Commit()
	fmt.Fprintln(w, "ok")
}
```

## 실행 환경

`go1.27.1 linux/amd64`. 1 \~ 9번의 프로그램은 가짜 드라이버로 실제로 돌렸고, 10번의 조각은 돌리지 않았다.
풀의 크기를 몇으로 둘지, 격리 수준마다의 이상 현상, 드라이버가 취소를 서버에 보내는 방식은 묻지 않는다 — [`cs/database/21`](../../../../cs/database/21-connection-pooling/) · [`cs/database/14`](../../../../cs/database/14-isolation-levels-and-anomalies/) · [`cs/ops-patterns/deadline-propagation`](../../../../cs/ops-patterns/deadline-propagation/)이 정본이다.
선행 — [34번](../34-context-cancellation-deadlines-and-values/) · [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
