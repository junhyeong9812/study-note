# go/syntax/54 — `log/slog`: 구조 로그 — 질문

## 이 파일을 푸는 법

- **예측 문항은 코드만 보고 찍힐 줄을 글자로 적어 본 뒤** 답을 연다. 「대충 이런 내용」이 아니라 **키 이름과 값의 꼴까지** 적는다 — 이 주제의 실수는 대부분 키 하나, 칸 하나에서 난다.
- 문항의 출력은 모두 **시각 칸을 뺀 것**으로 생각한다(핸들러의 옵션으로 `time` 칸을 지웠다).
- **「`Logger` 가 하는 일」 · 「핸들러가 하는 일」 · 「아무도 해 주지 않는 일」을 갈라** 적어라.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 프로그램은 같은 로그 호출 둘을 핸들러 셋에 차례로 넣는다. `slog.Default()` 는 아무것도 설정하지 않은 처음의 기본 로거다. (가)의 호출은 세 로거에서 각각 어떤 줄이 되겠는가(시각 칸은 빼고 적는다)? (나)에서 `took` 과 `u` 의 값은 `text` 와 `json` 에서 각각 어떻게 적히겠는가? 이 프로그램에서 로그의 꼴을 정하는 것은 `Info` 를 부르는 줄인가, 다른 줄인가 — 운영에서는 JSON 으로, 개발자의 터미널에서는 `key=value` 로 내려면 어디를 바꾸면 되는가?

```go
type user struct {
	Name string
	Age  int
}

func main() {
	def := slog.Default()
	text := slog.New(slog.NewTextHandler(os.Stdout, nil))
	json := slog.New(slog.NewJSONHandler(os.Stdout, nil))

	for _, l := range []*slog.Logger{def, text, json} {
		l.Info("hello", "count", 3) // (가)
	}
	for _, l := range []*slog.Logger{text, json} {
		l.Info("v", "took", 1500*time.Millisecond, "u", user{"kim", 3}) // (나)
	}
}
```

2. (경계) 로그인 이름 `name` 은 바깥에서 온 글자이고, 누군가 줄바꿈을 넣어 보냈다. 아래 프로그램은 그 이름을 두 가지로 남긴다 — (가) 메시지에 이어 붙인다 (나) 속성의 값으로 넘긴다. 세 로거(`def` 는 처음의 기본 로거, `text` 는 `TextHandler`, `json` 은 `JSONHandler`)에서 (가)와 (나)는 각각 몇 줄로 찍히겠는가? 로그를 줄 단위로 읽는 사람이나 도구가 「기록된 적 없는 줄」을 보게 되는 조합은 어느 것인가? 이 결과에서 바깥에서 온 글자를 로그에 남길 때의 규칙 하나를 끌어내라.

```go
name := "kim\nERROR forged"

for _, l := range []*slog.Logger{def, text, json} {
	l.Info("login user=" + name)  // (가)
	l.Info("login", "user", name) // (나)
}
```

3. (예측) ★ 아래의 여섯 호출은 모두 컴파일된다. 로거 `l` 은 `TextHandler` 를 쓴다. 호출마다 찍히는 줄을 적어라(시각 칸은 뺀다). 여섯 가운데 `ms` 라는 키로 검색했을 때 값 17 이 나오지 않는 줄은 어느 것인가? `go vet` 은 이 가운데 어느 줄을 알리고 어느 줄을 알리지 않겠는가 — 알리지 않는 줄이 있다면 그 까닭은? 이런 실수를 컴파일 에러로 만들고 싶다면 어떤 메서드로 써야 하는가?

```go
userID, ms := 42, 17
l.Info("a", "user", userID, "ms", ms)
l.Info("b", "user", userID, "ms")
l.Info("c", userID, "ms", ms)
l.Info("d", "user", userID, ms)
l.Info("e", slog.Int("user", userID), "ms", ms)
l.Info("f", "user", slog.Int("ms", ms))
```

4. (예측) 아래 프로그램에서 `expensive` 는 불릴 때마다 `calls` 를 1 올린다. `lazy` 타입은 `LogValue` 메서드에서 `expensive` 를 부른다. 핸들러의 `Level` 칸에는 `*slog.LevelVar` 를 주었고 처음 값 그대로 두었다. (가) \~ (라)의 각 줄이 끝난 뒤 `calls` 는 몇이겠는가? 네 줄 가운데 실제로 로그가 찍히는 줄은 어느 것인가? (가)에서 아무것도 찍히지 않는데도 `calls` 가 그렇게 되는 까닭을 Go 가 함수를 부르는 차례로 설명하라. 그 뒤에 `lv.Set(slog.LevelDebug)` 를 부르고 (가)를 다시 실행하면 무엇이 달라지겠는가 — 로거나 핸들러를 새로 만들어야 하는가?

```go
var calls int

func expensive() string { calls++; return "dump" }

type lazy struct{}

func (lazy) LogValue() slog.Value { return slog.StringValue(expensive()) }

func main() {
	lv := new(slog.LevelVar)
	l := slog.New(slog.NewTextHandler(os.Stdout, &slog.HandlerOptions{Level: lv}))
	ctx := context.Background()

	l.Debug("x", "dump", expensive()) // (가)
	l.Debug("x", "dump", lazy{})      // (나)
	if l.Enabled(ctx, slog.LevelDebug) {
		l.Debug("x", "dump", expensive()) // (다)
	}
	l.Info("x", "dump", lazy{}) // (라)
}
```

5. (예측) ★ 아래 프로그램에서 `next` 는 불릴 때마다 1, 2, 3 … 을 돌려준다. `js` 는 `JSONHandler` 를 쓰는 로거다. (가) \~ (다)의 세 줄은 각각 어떻게 찍히겠는가 — `request_id` 와 `seq` 가 붙는 줄은 어느 것이고 `seq` 의 값은 몇인가? (라)의 줄에서 `svc` · `pool` · `ms` 는 각각 JSON 의 어느 자리(맨 위 칸인가, `db` 안인가)에 놓이겠는가? 모든 줄의 맨 위 칸에 `request_id` 가 나와야 한다면 `With` 와 `WithGroup` 을 어떤 차례로 불러야 하는가?

```go
var n int

func next() int { n++; return n }

func main() {
	req := js.With("request_id", "r-7", "seq", next())
	req.Info("start")               // (가)
	req.Info("done", "status", 200) // (나)
	js.Info("other")                // (다)

	js.With("svc", "api").WithGroup("db").With("pool", 4).Info("m", "ms", 17) // (라)
}
```

6. (경계) 아래 프로그램은 `JSONHandler` 의 출력을 버퍼에 받아, 그 한 줄을 다시 JSON 으로 읽는다. `buf` 에 쓰인 줄은 어떻게 생겼겠는가 — `id` 라는 키는 몇 번 나오는가? `slog` 는 이 호출에서 에러를 내거나 한쪽을 지우는가? 그 줄을 읽은 `m["id"]` 는 무엇이겠는가 — 그리고 그 답은 JSON 을 읽는 쪽이 무엇이냐에 따라 달라질 수 있는가? 큰 프로그램의 두 부분(이를테면 서버와 그 안의 파서)이 저마다 `id` 라는 키를 쓸 때, 호출하는 코드를 일일이 고치지 않고 이 겹침을 피하는 방법은 무엇인가?

```go
var buf bytes.Buffer
l := slog.New(slog.NewJSONHandler(&buf, nil)).With("id", 1)
l.Info("m", "id", 2)

var m map[string]any
err := json.Unmarshal(buf.Bytes(), &m)
fmt.Println(err, m["id"])
```

7. (예측) ★ 아래 `withID` 는 context 에 든 요청 번호를 로그 줄에 붙이려고 쓴 핸들러다. `slog.Handler` 를 구조체에 끼워 넣고 `Handle` 하나만 다시 썼다. `inner` 는 `TextHandler` 이고 `ctx` 에는 요청 번호 `r-7` 이 들어 있다. (가) \~ (라)의 네 줄 가운데 `request_id=r-7` 이 붙는 줄은 어느 것인가? 붙지 않는 줄마다 까닭을 적어라 — 까닭은 한 가지가 아니다. `inner` 를 감싸지 않고 곧바로 쓴 로거에 `InfoContext(ctx, …)` 를 불렀다면 요청 번호가 찍혔겠는가? 이 핸들러를 어떻게 고쳐야 하는가? 핸들러가 `Handler` 의 규칙을 지키는지 보는 `testing/slogtest` 를 이 핸들러에 돌리면 이 문제를 잡아 주겠는가?

```go
type ctxKey struct{}

type withID struct{ slog.Handler }

func (h withID) Handle(ctx context.Context, r slog.Record) error {
	if id, ok := ctx.Value(ctxKey{}).(string); ok {
		r.AddAttrs(slog.String("request_id", id))
	}
	return h.Handler.Handle(ctx, r)
}

func main() {
	l := slog.New(withID{inner})
	ctx := context.WithValue(context.Background(), ctxKey{}, "r-7")

	l.InfoContext(ctx, "m", "k", 1)                   // (가)
	l.Info("m", "k", 1)                               // (나)
	l.With("svc", "api").InfoContext(ctx, "m", "k", 1) // (다)
	l.WithGroup("g").InfoContext(ctx, "m", "k", 1)     // (라)
}
```

8. (경계) ★ 토큰이 로그에 남지 않게 하려고 `Token` 타입에 `LogValue` 메서드를 두었다. 아래 여섯 호출에서 `tok` 의 값은 `s3cr3t` 이고 로거 `l` 은 `TextHandler` 를 쓴다. 여섯 가운데 `s3cr3t` 이 로그에 그대로 나오는 줄은 어느 것인가? 나오는 줄마다 `LogValue` 가 불리지 않는 까닭을 적어라. (마)는 (라)와 무엇이 달라서 결과가 다른가? 핸들러의 `ReplaceAttr` 옵션으로 「키가 `token` 인 속성은 가린다」를 더하면 새는 줄이 모두 막히겠는가?

```go
type Token string

func (Token) LogValue() slog.Value { return slog.StringValue("REDACTED") }

type Login struct {
	Name  string
	Token Token
}

type Safe struct {
	Name  string
	Token Token
}

func (s Safe) LogValue() slog.Value {
	return slog.GroupValue(slog.String("name", s.Name), slog.Any("token", s.Token))
}

func main() {
	l.Info("a", "token", tok)                 // (가)
	l.Info("b token=" + string(tok))          // (나)
	l.Info(fmt.Sprintf("c token=%v", tok))    // (다)
	l.Info("d", "login", Login{"kim", tok})   // (라)
	l.Info("e", "login", Safe{"kim", tok})    // (마)
	l.Info("f", "tokens", []Token{tok})       // (바)
}
```

9. (예측) 아래 프로그램은 옛 `log` 패키지를 쓰는 코드와 `slog` 를 쓰는 코드가 섞인 서비스를 줄인 것이다. `early` 는 패키지 변수라 `main` 보다 먼저 만들어진다. `main` 은 JSON 핸들러(최소 레벨은 옵션을 주지 않은 기본값)를 기본 로거로 세운다. (가) \~ (마)의 다섯 호출은 각각 어떤 줄로 찍히겠는가, 또는 찍히지 않겠는가(시각 칸은 뺀다)? (가)에서 `user=kim` 은 JSON 의 칸이 되는가? (나)와 (다)는 똑같이 `Warn` 을 부르는데 줄의 `level` 칸이 같겠는가? (마)가 그렇게 되는 까닭을 「그 줄에 매겨지는 레벨」과 「핸들러의 최소 레벨」로 설명하라.

```go
var early = slog.Default().With("svc", "order")

func main() {
	slog.SetDefault(slog.New(slog.NewJSONHandler(os.Stdout, nil)))

	log.Printf("old user=%s", "kim")                        // (가)
	early.Warn("c", "n", 3)                                 // (나)
	slog.Default().With("svc", "order").Warn("d", "n", 4)   // (다)

	slog.SetLogLoggerLevel(slog.LevelWarn)
	log.Printf("old %d", 3) // (라)

	slog.SetLogLoggerLevel(slog.LevelDebug)
	log.Printf("old %d", 4) // (마)
}
```

10. (연결) ★ 한 주문 서비스의 로그 코드가 아래와 같다(이 꼴 그대로는 돌려 보지 않은 조각이다 — `traceID` · `dumpCart` · `pay` 는 다른 곳에 있고, `traceID(ctx)` 는 요청의 context 에 든 트레이스 ID 를, 없으면 빈 문자열을 돌려준다). `CardNumber` 에는 번호를 가리는 `LogValue` 가 있다. 운영에서 이런 일이 있었다. ① 처음 띄웠을 때 이 서비스의 로그가 **한 줄도** 나오지 않았다. ② `SetLogLoggerLevel` 줄을 지우자 로그가 나오기 시작했는데, 「`level` 이 `ERROR` 인 줄」로 거는 알림에 결제 실패가 한 번도 잡히지 않는다. ③ 수집기에서 `amount` 나 `err` 칸으로 검색하면 아무것도 나오지 않는다. ④ 로그에서 카드 번호가 그대로 보인다. ⑤ 어느 줄에도 `trace_id` 가 없다. ⑥ 디버그 로그를 꺼 두었는데 `dumpCart` 가 프로파일에 보인다. 여섯 증상마다 **코드의 어느 줄이 까닭인지** 짚고 어떻게 고칠지 적어라(한 증상에 까닭이 둘 이상일 수 있다). 증상으로 적히지 않았지만 이 코드에 남아 있는 문제도 찾아라. 다 고친 뒤에도 `log/slog` 만으로는 보장되지 않고 남는 것은 무엇인가?

```go
type CardNumber string

func (CardNumber) LogValue() slog.Value { return slog.StringValue("****") }

type Card struct {
	Owner  string
	Number CardNumber
}

type traceHandler struct{ slog.Handler }

func (h traceHandler) Handle(ctx context.Context, r slog.Record) error {
	if id := traceID(ctx); id != "" {
		r.AddAttrs(slog.String("trace_id", id))
	}
	return h.Handler.Handle(ctx, r)
}

var logger = slog.Default().With("svc", "order")

func main() {
	h := slog.NewJSONHandler(os.Stderr, &slog.HandlerOptions{Level: slog.LevelInfo})
	slog.SetDefault(slog.New(traceHandler{h}))
	slog.SetLogLoggerLevel(slog.LevelDebug)
	http.HandleFunc("/order", order)
	http.ListenAndServe(":8080", nil)
}

func order(w http.ResponseWriter, r *http.Request) {
	user := r.FormValue("user")
	l := logger.With("user", user)
	l.Info("order start user=" + user)
	l.Debug("cart", "dump", dumpCart(r))

	card := Card{Owner: user, Number: CardNumber(r.FormValue("card"))}
	amount := 39000
	l.Info("paying", "card", card, "amount")
	if err := pay(r.Context(), card, amount); err != nil {
		l.Error("payment failed", "user", user, err)
		http.Error(w, "payment failed", 502)
		return
	}
	fmt.Fprintln(w, "ok")
}
```

## 실행 환경

`go1.27.1 linux/amd64`. 1 \~ 9번의 프로그램은 실제로 돌렸다. 10번의 조각은 그 꼴 그대로는 돌리지 않았고, HTTP 를 뺀 줄인 꼴로 증상을 확인했다.
구조 로그를 왜 쓰는가, 어느 사건을 어느 레벨로 남기는가, 로그를 어디에 모으는가는 묻지 않는다 — [`cs/reliability/15`](../../../../cs/reliability/15-logging/) · [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/) · [`cs/reliability/55`](../../../../cs/reliability/55-telemetry-pipeline-and-log-storage/)가 정본이다.
선행 — [34번](../34-context-cancellation-deadlines-and-values/) · [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
