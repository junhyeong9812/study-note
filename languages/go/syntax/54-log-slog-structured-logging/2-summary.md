# go/syntax/54 — `log/slog`: 구조 로그 — 정리 (힌트)

이 주제는 [34번 `context`](../34-context-cancellation-deadlines-and-values/)와 [49번 `testing`](../49-testing-table-driven-t-run-cleanup-and-parallel/)에서 이어진다. 34번은 요청에 딸린 값을 `context` 로 나르는 법을 보였고, 이 편은 그 값이 로그 한 줄에 어떻게 실리는지(그리고 저절로는 실리지 않는다는 것)를 본다. 49번은 함수의 결과를 시험하는 법을 보였고, 이 편은 로그 출력을 그 시험에 넣는 법으로 잇는다. `log/slog` 는 1.21 에 표준 라이브러리에 들어온 구조 로그(structured logging — 로그 한 줄을 문장이 아니라 키와 값의 짝으로 남기는 것) 패키지다. 왜 구조 로그인가 · 상관 ID · 샘플링은 [`cs/reliability/15`](../../../../cs/reliability/15-logging/), 어느 사건을 어느 레벨로 남기는가는 [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/)이 정본이고, 이 편은 Go 의 API 가 그것을 어떤 꼴로 내놓고 어디서 조용히 틀리는가로 좁힌다.

핵심 확인 방법은 **시각을 뺀 출력 줄**이다. 핸들러의 `ReplaceAttr` 로 시각 칸을 지워 출력이 실행마다 같게 만들고, 같은 호출을 내장 핸들러 셋(기본 · `TextHandler` · `JSONHandler`)에 넣어 나온 줄을 견줬다.

## 이 갈래가 쓰는 세 층

| 층 | 뜻 | 이 주제에서 |
|---|---|---|
| **명세 보장** | Go 명세가 약속한 것 | 없다 — 이 주제는 표준 라이브러리의 계약이 핵심이다. 「함수의 인자는 부르기 전에 계산된다」만 명세의 일이다 |
| ★ **표준 라이브러리 계약** | `go doc` 과 공식 문서가 적은 것 | `Logger` 는 `Record` 를 만들어 `Handler` 에 넘긴다 · 짝이 안 맞는 인자의 키는 `!BADKEY` · 옵션의 `Level` 이 `nil` 이면 `LevelInfo` · 인자는 꺼진 줄에서도 계산된다 · 취소된 context 는 기록을 막지 않는다 · `Logger` 는 `Handle` 의 에러를 버린다 · `SetDefault` 는 `log` 패키지의 출력도 그 핸들러로 보낸다 |
| **구현** | 이 판의 소스와 출력 | 겹친 키를 그대로 내는 것 · 기본 핸들러가 메시지의 줄바꿈을 그대로 내는 것 · `SetLogLoggerLevel` 이 핸들러의 최소 레벨보다 낮을 때 `log.Printf` 의 줄이 사라지는 것 · 에러 문구 |
| **핸들러** | 핸들러마다 다른 것 | 그룹을 어떻게 적는가 · 값을 어떻게 글자로 바꾸는가 · context 에서 무엇을 꺼내는가 — 남이 쓴 핸들러는 그 문서로 확인한다 |

핸들러는 이 주제에만 더한 넷째 줄이다. 53번의 「드라이버」 줄과 같은 자리다.

## 이 판

```text
===== 명령: go version =====
go version go1.27.1 linux/amd64
===== 명령: go doc log/slog | sed -n "253,254p;292,293p" =====
The arguments to a log call are always evaluated, even if the log event is
discarded. If possible, defer computation so that it happens only if the value
The built-in handlers acquire a lock before calling io.Writer.Write to ensure
that exactly one Record is written at a time in its entirety. Although each log
===== 명령: cd "$(go env GOROOT)/api" && grep "SetLogLoggerLevel\|DiscardHandler\|func NewMultiHandler" go1.2[2-6].txt =====
go1.22.txt:pkg log/slog, func SetLogLoggerLevel(Level) Level #62418
go1.24.txt:pkg log/slog, var DiscardHandler Handler #62005
go1.26.txt:pkg log/slog, func NewMultiHandler(...Handler) *MultiHandler #65954
```

2026-12-31 에 `go.dev` 가 알리는 최신 판은 `go1.27.5` 다. 이 PC 의 툴체인은 `go1.27.1` 이고, 릴리스 기록은 1.27.1 \~ 1.27.5 의 고친 패키지 목록에 `log/slog` 를 적지 않았다. 두 판의 `log/slog` 소스 열 파일(`doc.go` · `logger.go` · `handler.go` · `record.go` · `json_handler.go` · `text_handler.go` · `level.go` · `value.go` · `multi_handler.go` · `attr.go`)을 받아 견주니 글자까지 같았다. 이 글의 인용과 줄 번호는 1.27.1 의 것이다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

- **달라지지 않은 것** — 시각을 뺀 출력 줄 전부 · `go vet` 의 진단 · 시험의 통과와 실패. 프로그램 아홉을 스물다섯 번씩 돌려 출력이 글자까지 같았고(`t54path` 는 시각이 든 세 줄을 빼고 견줬다), 시험 패키지는 여섯 번 돌려 결과가 같았다.
- **달라지는 것 — 출력에서 뺐다** — 시각. `ReplaceAttr` 로 `time` 칸을 지웠고, 기본 핸들러는 `log` 패키지의 플래그로 시각을 껐다. 시각이 든 줄의 꼴은 패키지 문서의 예로만 보였다. `AddSource` 의 경로는 파일 이름만 남겼다.
- **핸들러에 따라 달라지는 것** — 이 글의 출력은 내장 핸들러 셋의 것이다. 다른 핸들러는 겹친 키를 지우거나 속성의 차례를 바꿔도 된다(핸들러 안내서: 「Handlers are free to reorder or de-duplicate the attributes」).

## 한눈에 — 쉽게 말하면

**`slog` 는 접수 창구와 인쇄소가 나뉜 신고 접수대다.**

- **창구는 신고서를 받아 적기만 하고, 어떤 꼴로 찍을지는 인쇄소가 정한다.** → **`Logger` 는 `Record` 를 만들고 출력의 꼴은 `Handler` 가 정한다**
- **신고서의 칸은 이름과 값이 한 짝이다.** 이름 없이 값만 적으면 그 칸의 이름은 「잘못된 이름」이 된다. → **짝이 안 맞는 인자는 `!BADKEY`**
- **인쇄소는 급이 낮은 신고서를 버린다. 그래도 신고서를 쓰는 수고는 이미 들었다.** → **꺼진 레벨에서도 인자는 계산된다**
- **창구마다 도장을 미리 파 둘 수 있다.** → **`With` 는 공통 속성을 붙인 새 `Logger` 를 돌려준다**
- **신고서에 딸려 온 쪽지는 인쇄소까지 가지만, 기본 인쇄소는 그것을 읽지 않는다.** → **내장 핸들러는 context 의 값을 꺼내지 않는다**

## 이 주제가 답하려는 질문

원고가 없는 API 주제라 「문제」 대신 이 세 질문을 둔다.

1. ★ **`slog.Info("msg", "k", v)` 한 줄은 어떤 길을 지나 어떤 글자가 되나 — 그 꼴은 누가 정하나.**
2. ★ **컴파일도 되고 에러도 없는데 로그가 틀리게 남는 자리는 어디인가(짝 · 겹친 키 · 가리지 못한 비밀 · 사라진 줄).**
3. **요청에 딸린 값(context)과 옛 `log` 패키지의 출력은 어떻게 같은 줄 꼴로 모으나, 그것을 어떻게 시험하나.**

## 동작 방식

이 절의 출력은 모두 시각을 뺀 것이다. 핸들러를 만들 때 `HandlerOptions.ReplaceAttr` 에 「맨 위의 `time` 칸이면 빈 `Attr` 을 돌려준다」는 함수를 주었다((6)절에서 이 옵션을 다룬다).

### (1) 레코드 하나가 가는 길 — `Logger` · `Record` · `Handler`

**언제 쓰나** — 로그를 사람이 읽는 꼴에서 수집기가 읽는 꼴로 바꿀 때. 같은 로그 호출이 환경마다 다른 꼴로 나와야 할 때.

같은 호출 `Info("hello", "count", 3)` 을 핸들러 셋에 넣었다.

```text
INFO hello count=3
level=INFO msg=hello count=3
{"level":"INFO","msg":"hello","count":3}
```

- ★ **출력 메서드는 `Record`(시각 · 레벨 · 메시지 · 속성들)를 만들어 `Handler` 에 넘기고, 글자로 바꾸는 일은 `Handler` 가 한다.** 문서의 말로는 「A Logger output method creates a Record from the method arguments and passes it to the Handler, which decides how to handle it」다. 로그를 남기는 코드는 그대로 두고 `main` 에서 핸들러만 갈아 끼우면 출력의 꼴이 바뀐다.
- **첫 줄은 기본 핸들러다.** 아무것도 설정하지 않은 `slog.Info` 가 쓰는 핸들러이고, 레벨 · 메시지 · 속성을 한 문자열로 만들어 옛 `log` 패키지에 넘긴다. 시각은 `log` 패키지가 붙인다 — 문서의 예는 `2022/11/08 15:28:26 INFO hello count=3` 이다.
- **둘째는 `TextHandler`(`key=value`), 셋째는 `JSONHandler`(한 줄에 JSON 객체 하나)다.** 시각을 두면 맨 앞에 `time` 칸이 온다 — 문서의 예는 `time=2022-11-08T15:28:26.000-05:00` 과 `"time":"2022-11-08T15:28:26.000000000-05:00"` 이다.

값의 종류마다 두 핸들러가 다르게 적는다. 같은 속성 일곱을 넣었다.

```text
level=INFO msg=v s="two words" d=1.5s err="disk full" u="{Name:kim Age:3}" p="&{Name:lee Age:4}" nil=<nil> bytes="ab"
{"level":"INFO","msg":"v","s":"two words","d":1500000000,"err":"disk full","u":{"Name":"kim","Age":3},"p":{"Name":"lee","Age":4},"nil":null,"bytes":"YWI="}
```

- ★ **`time.Duration` 은 `TextHandler` 에서 `1.5s`, `JSONHandler` 에서 나노초 정수 `1500000000` 이다.** 핸들러를 바꾸면 같은 키의 값이 단위 없는 수가 된다. 구조체는 `TextHandler` 가 `fmt` 의 `%+v` 글자로(칸 이름이 붙는다 — 문서는 「the result of fmt.Sprint is written」이라고 적지만 이 판의 소스 `text_handler.go` 는 `fmt.Sprintf("%+v", …)` 를 부른다), `JSONHandler` 가 `encoding/json` 의 객체로 적는다(`[]byte` 가 `"YWI="` 로 나온 것도 `encoding/json` 이 바이트 슬라이스를 base64 로 적어서다).
- **`error` 값은 `JSONHandler` 가 따로 다룬다.** 문서는 값이 `error` 인 속성을 「formatted as a string, by calling its Error method」라고 적는다. 구조체 안에 든 `error` 에는 이 규칙이 미치지 않는다. `TextHandler` 는 공백 · `=` · 따옴표가 든 키와 값을 따옴표로 감싼다(문서: 「quoted with strconv.Quote」).

줄바꿈이 든 메시지를 셋에 넣었다.

```text
INFO user=kim
ERROR forged
level=INFO msg="user=kim\nERROR forged"
{"level":"INFO","msg":"user=kim\nERROR forged"}
```

- ★ **기본 핸들러는 메시지의 줄바꿈을 그대로 냈다.** 한 번의 호출이 두 줄이 됐고 둘째 줄은 기록된 적 없는 `ERROR` 줄처럼 보인다. `TextHandler` 와 `JSONHandler` 는 `\n` 으로 바꿔 한 줄을 지켰다. 속성의 **값**은 기본 핸들러도 따옴표로 감쌌다(`q="ok\nlevel=ERROR …"`) — 바깥에서 온 글자는 메시지에 잇지 말고 속성의 값으로 넘긴다. 로그 주입이라는 문제 자체는 [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/)의 실험 C 다.

### (2) 키-값 인자의 짝 — `!BADKEY` 와 `go vet`

**언제 쓰나** — 로그 검색에서 있어야 할 키가 나오지 않을 때. 로그 호출에 인자를 하나 더하거나 뺄 때.

```go
userID, ms := 42, 17
l.Info("a", "user", userID, "ms", ms)
l.Info("b", "user", userID, "ms")
l.Info("c", userID, "ms", ms)
l.Info("d", "user", userID, ms)
l.Info("e", slog.Int("user", userID), "ms", ms)
l.Info("f", "user", slog.Int("ms", ms))
l.LogAttrs(ctx, slog.LevelInfo, "g", slog.Int("user", userID), slog.Int("ms", ms))
```

```text
level=INFO msg=a user=42 ms=17
level=INFO msg=b user=42 !BADKEY=ms
level=INFO msg=c !BADKEY=42 ms=17
level=INFO msg=d user=42 !BADKEY=17
level=INFO msg=e user=42 ms=17
level=INFO msg=f user="ms=17"
level=INFO msg=g user=42 ms=17
```

- ★ **메시지 뒤의 인자는 앞에서부터 「키 문자열, 값」의 짝으로 읽힌다.** `Logger.Log` 의 문서가 규칙 셋을 적는다 — 인자가 `Attr` 이면 그대로 쓴다 · 문자열이고 마지막 인자가 아니면 다음 인자와 짝을 짓는다 · 그 밖에는 키가 `"!BADKEY"` 인 값으로 다룬다. b 는 값이 빠졌고 c 와 d 는 키 자리에 수가 왔다.
- ★ **짝이 틀려도 컴파일되고, 패닉도 에러도 없이 그 줄이 그대로 나간다.** 인자의 타입이 `...any` 라 컴파일러가 볼 것이 없다. `ms` 로 검색하면 b 와 d 는 나오지 않는다.
- **`go vet` 이 b · c · d 를 알렸다**(1.22 부터 — 릴리스 노트의 「New warnings for mismatched key-value pairs in log/slog calls」).

```text
t54args/main.go:21:2: call to slog.Logger.Info missing a final value
t54args/main.go:22:14: slog.Logger.Info arg "userID" should be a string or a slog.Attr (possible missing key or value)
t54args/main.go:23:30: slog.Logger.Info arg "ms" should be a string or a slog.Attr (possible missing key or value)
```

- **f 는 `vet` 도 알리지 않았다.** 키 `"user"` 뒤에 `Attr` 이 값으로 들어가 `user="ms=17"` 이 됐다. 키 자리가 문자열이고 짝의 수가 맞으면 분석기는 볼 것이 없다.
- **`Attr` 만 받는 `LogAttrs` 는 이 실수가 컴파일 에러가 된다.** g 의 인자 타입은 `...slog.Attr` 이다. 문서는 `LogAttrs` 를 「a more efficient version of Logger.Log that accepts only Attrs」라고 적는다. 얼마나 빠른지는 이 글이 재지 않았다.

### (3) 레벨은 정수다 — 최소 레벨 · `LevelVar` · 꺼진 줄의 인자

**언제 쓰나** — 운영 중에 다시 띄우지 않고 디버그 로그를 켜야 할 때. 꺼 둔 디버그 로그가 그래도 느리게 할 때.

- **이름 붙은 레벨 넷은 `LevelDebug` −4 · `LevelInfo` 0 · `LevelWarn` 4 · `LevelError` 8 이다**(정수로 바꿔 찍으니 `-4 0 4 8`). `Level` 은 정수 타입이라 사이의 수도 쓸 수 있고, 이름 없는 수는 이름에 차이를 붙여 찍힌다 — `slog.Level(2)` · `(-8)` · `(12)` · `(5)` 를 찍으니 `INFO+2 DEBUG-4 ERROR+4 WARN+1` 이었다. 다른 이름(`TRACE` · `FATAL`)으로 찍으려면 `ReplaceAttr` 에서 `level` 칸을 바꾼다((6)절).

```text
--- 옵션 nil
level=INFO msg=i
level=WARN msg=w
level=ERROR msg=e
--- LevelVar
처음: INFO false
Set 뒤: DEBUG true
level=DEBUG msg=after
```

- ★ **내장 핸들러의 최소 레벨은 `HandlerOptions.Level` 이고, `nil` 이면 `LevelInfo` 다.** `Debug` 줄은 나오지 않았다. 레벨은 `Logger` 가 아니라 핸들러가 거른다 — `Logger` 는 `Handler.Enabled` 에 묻기만 한다.
- **`Level` 칸에 `*slog.LevelVar` 를 주면 실행 중에 바꿀 수 있다.** `lv.Set(slog.LevelDebug)` 한 줄 뒤에 같은 `Logger` 의 `Debug` 가 나왔다. 문서는 `LevelVar` 가 여러 고루틴에서 읽고 써도 안전하다고 적는다. 고정된 `Level` 값을 주면 그 핸들러의 최소 레벨은 끝까지 그 값이다.

```text
직접 넘김 · 꺼진 Debug 뒤 calls = 1
LogValuer · 꺼진 Debug 뒤 calls = 1
Enabled 로 감쌈 뒤 calls = 1
level=INFO msg=x dump=dump
LogValuer · 켜진 Info 뒤 calls = 2
```

- ★ **꺼진 레벨의 줄에서도 인자는 계산된다.** `l.Debug("x", "dump", expensive())` 는 아무것도 찍지 않았는데 `expensive` 가 한 번 불렸다. Go 는 함수를 부르기 전에 인자를 계산하고, `Debug` 가 레벨을 보는 것은 그 뒤다. 문서도 「The arguments to a log call are always evaluated, even if the log event is discarded」라고 적는다.
- **미루는 길은 둘이다.** 값의 타입에 `LogValue() slog.Value` 메서드를 두면(`LogValuer` 인터페이스) 줄의 인자로 넘긴 값은 핸들러가 그 줄을 실제로 적을 때만 메서드가 불린다 — 꺼진 `Debug` 에서는 불리지 않았고 켜진 `Info` 에서 한 번 불렸다. 또는 `if l.Enabled(ctx, slog.LevelDebug) { … }` 로 호출을 감싼다. 다만 `With` 에 넘긴 값은 미뤄지지 않는다 — 내장 핸들러 셋 모두 `With` 를 부른 자리에서 `LogValue` 를 불렀고(줄을 하나도 찍기 전에 한 번), 그 뒤의 줄에서는 다시 부르지 않았다((4)절).

### (4) `With` 와 `WithGroup` — 공통 속성 · 그룹 · 겹친 키

**언제 쓰나** — 요청 하나의 모든 로그 줄에 같은 값을 붙일 때. 여러 부분이 같은 키 이름을 쓸 때.

```text
{"level":"INFO","msg":"start","request_id":"r-7","seq":1}
{"level":"INFO","msg":"done","request_id":"r-7","seq":1,"status":200}
{"level":"INFO","msg":"other"}
next() 를 부른 수 = 1
```

- ★ **`With` 는 속성이 붙은 새 `Logger` 를 돌려주고 원래 `Logger` 는 그대로다.** `req := base.With("request_id", "r-7", "seq", next())` 뒤에 `req` 의 두 줄에만 속성이 붙었고 `base` 의 줄에는 없다. `base.With(...)` 의 결과를 받지 않고 버리면 아무 일도 일어나지 않는다.
- **`With` 의 인자는 `With` 를 부를 때 한 번 계산된다.** `next()` 는 한 번 불렸고 두 줄 모두 `seq=1` 이다. 줄마다 달라져야 하는 값은 `With` 가 아니라 그 줄의 인자로 넘긴다. 문서는 내장 핸들러가 `With` 의 속성을 그때 한 번만 글자로 만든다고 적는다.

```text
level=INFO msg=m http.method=GET http.status=200 ms=17
{"level":"INFO","msg":"m","http":{"method":"GET","status":200},"ms":17}
level=INFO msg=m svc=api db.pool=4 db.ms=17
{"level":"INFO","msg":"m","svc":"api","db":{"pool":4,"ms":17}}
```

- **`slog.Group("http", …)` 은 속성 여럿을 한 이름 아래 묶는다.** `TextHandler` 는 이름을 점으로 잇고 `JSONHandler` 는 안쪽 객체로 적는다.
- ★ **`WithGroup("db")` 뒤에 붙는 속성은 전부 그 그룹 안으로 들어간다 — 그 뒤의 `With` 도, 줄의 인자도.** 앞서 붙인 `svc` 만 밖에 남았다. 그룹을 「닫는」 호출은 없다. 모든 줄에 맨 위 칸으로 나와야 하는 속성(`request_id` 따위)은 `WithGroup` 보다 먼저 `With` 로 붙인다. 속성이 하나도 없는 그룹은 나오지 않았다(`WithGroup("db").Info("no attrs")` 는 `db` 칸 없이 찍혔다 — `Handler` 의 규칙이 빈 그룹을 무시하라고 적는다).

```text
{"level":"INFO","msg":"m","id":1,"id":2,"msg":"mine","level":"low"}
v1: <nil> map[id:2 level:INFO msg:m]
v2: jsontext: duplicate object member name "id" map[id:1 level:INFO msg:m]
{"level":"INFO","msg":"m","id":1,"parser":{"id":2}}
```

- ★ **내장 핸들러는 겹친 키를 지우지 않는다.** `With("id", 1)` 로 만든 로거에 `Info("m", "id", 2, "msg", "mine", "level", "low")` 를 부르니 `id` 가 둘, `msg` 가 둘, `level` 이 둘인 JSON 한 줄이 나왔다. 내장 칸의 이름(`time` · `level` · `msg` · `source`)과 같은 키를 속성으로 넘겨도 막지 않는다.
- **그 줄을 읽는 쪽에 따라 결과가 달라진다.** `id` 만 겹친 줄을 `encoding/json` 으로 읽으니 뒤의 값 2 가 남았고, `encoding/json/v2` 는 `duplicate object member name "id"` 에러를 냈다(둘째 · 셋째 줄 — [45번](../45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/)이 본 차이다). 로그 수집기가 어느 쪽인지는 그 수집기의 문서로 확인한다.
- **문서가 내놓는 길은 그룹이다.** 부분마다 `WithGroup` 으로 이름을 준 로거를 넘기면 같은 `id` 가 `parser.id` 로 나뉜다(넷째 줄). 문서: 「This can help prevent duplicate attribute keys in large systems」.

### (5) context 는 핸들러까지만 간다 — 요청 번호를 붙이는 래퍼

**언제 쓰나** — 로그 줄마다 요청 번호나 트레이스 ID 를 붙이려 할 때. `InfoContext` 로 바꿨는데 출력이 그대로일 때.

`ctx` 에 요청 번호 `r-7` 을 넣고(값을 넣는 법과 키의 타입은 34번 (4)절) 세 가지 핸들러로 찍었다.

```text
--- 내장 핸들러
level=INFO msg=m k=1
--- Handle 만 다시 쓴 래퍼
level=INFO msg=m k=1 request_id=r-7
level=INFO msg=m k=1
level=INFO msg=m svc=api k=1
level=INFO msg=m g.k=1
--- 네 메서드를 쓴 래퍼
level=INFO msg=m svc=api k=1 request_id=r-7
level=INFO msg=m g.k=1 g.request_id=r-7
```

- ★ **`InfoContext(ctx, …)` 는 `ctx` 를 `Handler.Enabled` 와 `Handler.Handle` 에 넘기기만 한다.** 내장 핸들러는 그 안의 값을 하나도 꺼내지 않았다. `Info` 를 `InfoContext` 로 바꾸는 것만으로는 출력이 달라지지 않는다. 문서는 context 가 있으면 넘기라고 권하고(「It is recommended to pass a context to an output method if one is available」), 꺼내 쓰는 것은 핸들러의 일로 둔다.
- **값을 꺼내 붙이는 것은 감싸는 핸들러다.** `Handle` 에서 `ctx.Value` 로 요청 번호를 꺼내 `r.AddAttrs` 로 레코드에 더하고 안쪽 핸들러에 넘긴다. 둘째 덩이의 첫 줄에 `request_id=r-7` 이 붙었다. context 없는 `Info` 는 안에서 `context.Background()` 를 쓰므로 붙지 않는다(둘째 줄).
- ★ **`slog.Handler` 를 구조체에 끼워 넣고 `Handle` 만 다시 쓰면, `With` 나 `WithGroup` 을 거친 로거에서 래퍼가 사라진다.** 끼워 넣은 `WithAttrs` 는 안쪽 핸들러의 것이라 안쪽 타입을 돌려준다 — `With` 뒤의 핸들러를 `%T` 로 찍으니 `*slog.TextHandler` 였다([18번](../18-embedding-and-field-method-promotion/)의 승격). 셋째 · 넷째 줄에는 요청 번호가 없다. 네 메서드를 다 쓰고 `WithAttrs` · `WithGroup` 이 자기 타입으로 다시 감싸 돌려줘야 남는다(셋째 덩이).
- **`WithGroup` 뒤에는 래퍼가 더한 속성도 그룹 안으로 들어갔다**(`g.request_id`). 래퍼가 레코드에 더한 속성은 줄의 인자와 같은 자리다. 맨 위 칸에 두려면 핸들러를 더 써야 한다 — 핸들러 안내서가 그 방법을 다룬다.

- **취소된 context 를 넘겨도 줄은 남는다.** 이미 취소한 `ctx` 로 부른 `InfoContext` 가 `level=INFO msg="after cancel" err="context canceled" request_id=r-7` 을 찍었다. `Handler` 의 문서가 「Canceling the context should not affect record processing」이라고 적는다 — 취소 때문에 생긴 문제를 캐려면 그 로그가 있어야 한다. 53번에서 context 가 끝나면 DB 호출이 끊기던 것과 반대다.

### (6) 출력을 바꾸는 자리 — `LogValuer` · `ReplaceAttr` · `AddSource`

**언제 쓰나** — 토큰이나 비밀번호가 로그에 남지 않게 할 때. 칸의 이름을 수집기가 바라는 이름으로 바꿀 때. 로그 줄이 어느 파일의 어느 줄에서 나왔는지 남길 때.

`type Token string` 에 `LogValue()` 가 `"REDACTED"` 를 돌려주게 하고 값 `s3cr3t` 을 여러 꼴로 넘겼다.

```text
level=INFO msg=a token=REDACTED
level=INFO msg="b token=s3cr3t"
level=INFO msg="c token=s3cr3t"
level=INFO msg=d login="{Name:kim Token:s3cr3t}"
level=INFO msg=f tokens=[s3cr3t]
level=INFO msg=g login.name=kim login.token=REDACTED
```

- **속성의 값으로 곧바로 넘기면 가려진다**(a). 핸들러가 값을 적기 전에 `LogValue` 를 부른다.
- ★ **가려지는 것은 「속성의 값」이 그 타입일 때뿐이다.** 메시지에 이어 붙이거나 `fmt.Sprintf` 에 넣으면(b · c) `slog` 가 볼 틈이 없다. 그 타입을 칸으로 가진 구조체(d)나 그 타입의 슬라이스(f)를 넘기면 핸들러는 `fmt` 로(`JSONHandler` 는 `encoding/json` 으로 — `"Token":"s3cr3t"`) 통째로 적고, 안쪽 칸의 `LogValue` 는 불리지 않았다. 비밀이 그대로 나왔다.
- **구조체째 넘기려면 구조체에도 `LogValue` 를 둔다.** g 는 `Safe` 타입이 `slog.GroupValue(…)` 를 돌려주게 한 것이다 — 그룹 안의 속성은 다시 「속성의 값」이므로 `Token` 의 `LogValue` 가 불린다. 그 자리에서 `slog.Group("login", "name", …, "token", tok)` 으로 묶어도 같은 줄이 나왔다.

`ReplaceAttr` 는 핸들러가 속성 하나를 적기 직전마다 부르는 함수다.

```text
  호출 groups=[] key=time kind=Time
  호출 groups=[] key=level kind=Any
  호출 groups=[] key=password kind=String
  호출 groups=[form] key=password kind=String
{"severity":"INFO","msg":"m","password":"***","form":{"password":"***","n":1}}
ReplaceAttr 를 부른 수 = 6
꺼진 Debug 에서 부른 수 = 0
```

- **내장 칸(`time` · `level` · `msg`)도 이 함수를 거친다.** 빈 `Attr` 을 돌려주면 그 칸이 빠지고(이 글이 시각을 뺀 방법), 키를 바꿔 돌려주면 이름이 바뀐다(`level` → `severity`). 그룹 자체로는 불리지 않고 그 안의 속성마다 불리며, 첫 인자 `groups` 가 열린 그룹의 이름들이다.
- **키 이름으로 가리는 것은 그 이름을 쓴 줄만 막는다.** `password` 는 두 자리 모두 가려졌지만 다른 키(`pw` · `secret`)로 넘긴 값은 그대로 나간다. 타입에 거는 `LogValuer` 와 키에 거는 `ReplaceAttr` 는 막는 범위가 다르다.
- ★ **적히는 줄마다 내장 칸과 그 줄의 속성마다 불린다.** 한 줄에 여섯 번 불렸다(블록은 그 가운데 넷만 실었다. 꺼진 줄에서는 0 번). `With` 로 붙인 속성은 줄마다가 아니라 `With` 를 부를 때 한 번 거친다 — 속성 둘을 붙이니 그때 두 번, 그 뒤 인자가 하나인 줄에서는 네 번(`time` · `level` · `msg` · 그 인자)이었다. 로그가 많은 서비스에서는 이 함수의 비용이 줄 수 × 줄마다 새로 적는 칸의 수로 든다.

`AddSource: true` 는 로그를 부른 자리를 `source` 칸에 적는다. 세 호출을 차례로 108 · 109 · 110 번 줄에 두었다.

```text
level=INFO source=main.go:108 msg=direct
level=INFO source=main.go:40 msg="via infof"
level=INFO source=main.go:110 msg="via infofPC"
```

- ★ **`slog` 를 감싼 도우미 함수를 거치면 `source` 는 도우미 안의 줄이 된다.** 109 번 줄에서 부른 `infof` 는 40 번 줄(그 안의 `l.Info`)로 찍혔다. 모든 로그가 같은 줄을 가리키게 된다. 문서의 「Wrapping output methods」가 이것이고, 고친 꼴(`infofPC`)은 `runtime.Callers` 로 부른 쪽의 자리를 얻어 `slog.NewRecord` 에 넘기고 핸들러의 `Handle` 을 직접 부른다.

### (7) 기본 로거와 `log` 패키지의 다리 — 그리고 시험에서의 로그

**언제 쓰나** — 옛 `log.Printf` 를 쓰는 코드와 의존 패키지의 로그까지 한 꼴로 모을 때. 로그를 남기는 함수를 시험할 때.

```text
--- SetDefault(JSON 핸들러) 뒤
log.Flags() = 0
{"level":"INFO","msg":"old 2"}
{"level":"INFO","msg":"user=kim status=500"}
{"level":"INFO","msg":"new","n":2}
--- SetLogLoggerLevel(Warn) 뒤
{"level":"WARN","msg":"old 3"}
{"level":"INFO","msg":"new","n":3}
--- SetLogLoggerLevel(Debug) 뒤
{"level":"INFO","msg":"new","n":4}
```

- ★ **`slog.SetDefault(logger)` 는 `slog.Info` 류의 맨 위 함수뿐 아니라 `log` 패키지의 기본 로거도 그 핸들러로 돌린다.** `log.Printf("old %d", 2)` 가 JSON 한 줄이 됐다. 다시 쓰지 않은 옛 코드와 의존 패키지의 `log.Print` 도 같은 꼴로 나온다. 이때 `log` 의 플래그도 0 으로 바뀐다(첫 줄 — 그 전에는 64 로 두었다).
- **`log` 에서 온 줄은 통째로 `msg` 다.** `user=kim status=500` 은 속성이 되지 않았다. 구조가 생기지는 않고 꼴만 맞는다.
- ★ **그 줄의 레벨은 `SetLogLoggerLevel` 이 정하고(1.22 부터, 기본 `Info`), 그 레벨이 핸들러의 최소 레벨보다 낮으면 줄이 사라진다.** `Warn` 으로 두니 `WARN` 으로 나왔고, `Debug` 로 두니 `log.Printf("old 4")` 의 줄이 나오지 않았다 — 핸들러의 최소 레벨이 `Info` 라서다. 에러도 경고도 없다. 소스의 `handlerWriter.Write` 가 `Enabled` 가 거짓이면 쓰지 않고 돌아온다.
- **`SetDefault` 를 부르기 전에는 같은 함수가 기본 핸들러의 최소 레벨을 정한다** — `SetLogLoggerLevel(slog.LevelDebug)` 뒤에 `slog.Debug` 가 `DEBUG new debug 2` 로 나왔다.
- **`*log.Logger` 를 달라는 API 에는 `slog.NewLogLogger(핸들러, 레벨)` 을 준다.** `http.Server` 의 `ErrorLog` 가 그런 자리다. `NewLogLogger(h, slog.LevelError)` 로 만든 로거의 `Printf` 가 `{"level":"ERROR","msg":"http: panic serving client"}` 로 나왔다.

패키지 변수 `var early = slog.Default().With("svc", "order")` 를 두고, `main` 에서 JSON 핸들러로 `SetDefault` 한 뒤 `early.Warn("c", "n", 3)` 과 `slog.Default().With("svc", "order").Warn("d", "n", 4)` 를 불렀다.

```text
{"level":"INFO","msg":"WARN c svc=order n=3"}
{"level":"WARN","msg":"d","svc":"order","n":4}
```

- ★ **`SetDefault` 보다 먼저 꺼내 둔 로거는 새 핸들러를 모른다.** 패키지 변수는 `main` 보다 먼저 만들어져 처음의 기본 핸들러를 갖고 있다. 그 핸들러는 줄을 `log` 패키지에 넘기므로 `SetDefault` 뒤에는 `log.Printf` 의 줄과 같은 길로 간다 — 레벨과 속성이 모두 `msg` 안의 글자가 됐고, 바깥의 `level` 은 다리의 값(`INFO`)이다. 경고로 찾으면 이 줄은 나오지 않는다. `SetDefault` 뒤에 `slog.Default()` 를 다시 부른 둘째 줄은 제대로다.

로그를 남기는 함수의 시험은 로거를 인자나 구조체의 칸으로 받게 쓰는 데서 시작한다. `Shop.Order` 가 `s.Log` 로 찍게 하고 49번의 꼴로 시험 다섯을 썼다(앞의 둘 `TestOrderLogs` · `TestOrderQuiet` 는 통과했다).

- **출력을 보는 시험은 `bytes.Buffer` 에 쓰는 `JSONHandler` 를 넣고, 시각은 `ReplaceAttr` 로 뺀다.** 줄을 `json.Unmarshal` 로 읽어 칸을 견주면 속성의 차례에 매이지 않는다(수는 `float64` 로 읽힌다 — 45번). 기본 로거를 `SetDefault` 로 바꿔 끼우는 시험은 병렬 시험(49번의 `t.Parallel`)과 함께 쓸 수 없다 — 기본 로거는 프로그램에 하나다.
- **출력을 보지 않는 시험은 `slog.New(slog.DiscardHandler)` 를 넣는다**(1.24 부터). 문서는 이 핸들러의 `Enabled` 가 모든 레벨에서 거짓이라고 적는다.
- ★ **직접 쓴 핸들러는 `testing/slogtest` 로 시험하되, 그것이 보는 범위를 안다.** `slogtest.Run` 은 핸들러가 `Handler` 의 규칙(빈 그룹 무시 · 값의 `Resolve` · `WithGroup` 의 한정 따위) 열일곱 가지를 지키는지 하위 시험으로 본다. (5)절의 두 래퍼를 넣으니 **둘 다 열일곱을 통과했다** — `Handle` 만 다시 쓴 쪽도. 「`With` 뒤에도 요청 번호가 붙는가」는 규칙이 아니라 그 핸들러가 하려는 일이므로 따로 쓴 시험이 잡았다.

```text
--- PASS: TestRequestIDHandler (0.00s)
--- PASS: TestEmbeddedHandler (0.00s)
    app_test.go:103: request_id 가 없다: {"time":"…","level":"INFO","msg":"m","svc":"api"}
--- FAIL: TestRequestIDSurvivesWith (0.00s)
    --- PASS: TestRequestIDSurvivesWith/RequestID (0.00s)
    --- FAIL: TestRequestIDSurvivesWith/Embedded (0.00s)
```

위 블록은 하위 시험 서른넷의 `PASS` 줄을 빼고 시각을 `…` 로 줄인 것이다.

## 문법 — 형태와 규칙

### 형태

```go
var level = new(slog.LevelVar) // 기본 Info
h := slog.NewJSONHandler(os.Stderr, &slog.HandlerOptions{Level: level})
slog.SetDefault(slog.New(h)) // main 에서 한 번

logger := slog.Default().With("request_id", id) // 요청마다
logger.InfoContext(ctx, "order placed", "item", item, "qty", qty)
logger.LogAttrs(ctx, slog.LevelWarn, "order rejected",
	slog.String("item", item), slog.Int("want", qty))
logger.ErrorContext(ctx, "payment failed", "err", err)

level.Set(slog.LevelDebug) // 실행 중에
```

위 조각은 형태만 보이는 글이고 돌리지 않았다. 동작은 (1) \~ (7)에서 확인했다. 메시지는 바뀌지 않는 문장으로 두고 바뀌는 값은 속성으로 넘긴다([`cs/reliability/15`](../../../../cs/reliability/15-logging/) 2절).

### 금지 사례 — 누가 잡나

| 쓴 꼴 | 이 판에서 본 것 | 누가 잡나 | 절 |
|---|---|---|---|
| `l.Info("m", "user", id, "ms")` · `l.Info("m", id, "ms", ms)` | `!BADKEY=ms` · `!BADKEY=42` | `go vet`(1.22 부터) | (2) |
| `l.Info("m", "user", slog.Int("ms", ms))` | `user="ms=17"` | 아무도 | (2) |
| `slog.Info("user=" + name)` 을 기본 핸들러로 | 줄바꿈이 든 이름에서 두 줄 | 아무도 — 속성으로 넘긴다 | (1) |
| `l.With("id", 1)` 뒤에 `"id", 2` | JSON 한 줄에 `id` 가 둘 | 아무도 — 읽는 쪽에 따라 다르다 | (4) |
| `Handler` 를 끼워 넣고 `Handle` 만 다시 쓰기 | `With` 뒤에 래퍼가 사라짐 | 아무도 — `slogtest` 도 통과 | (5) · (7) |
| `LogValuer` 타입을 구조체의 칸으로 넘기기 | 비밀이 그대로 나옴 | 아무도 | (6) |
| `SetLogLoggerLevel` 을 핸들러의 최소 레벨보다 낮게 | `log.Printf` 의 줄이 사라짐 | 아무도 | (7) |
| `var logger = slog.Default().With(…)` 를 패키지 변수로 | `SetDefault` 뒤에 레벨과 속성이 `msg` 안의 글자가 됨 | 아무도 | (7) |

`go vet` 이 알린 것은 짝이 틀린 호출(표의 첫 줄)뿐이고, 나머지 꼴이 든 프로그램에는 아무것도 알리지 않았다.

## 어디서 틀리나

### 1. 「`JSONHandler` 로 바꾸면 값만 같고 꼴만 달라진다」

(1)에서 같은 `time.Duration` 이 `1.5s` 에서 `1500000000` 이 됐고 구조체는 글자에서 객체가 됐다. 값을 적는 규칙도 핸들러의 것이다.

### 2. 「인자의 짝이 틀리면 컴파일이 안 되거나 패닉이 난다」

(2)에서 짝이 틀린 세 줄은 `!BADKEY` 를 단 채 조용히 나갔다. 잡은 것은 `go vet` 이고, `Attr` 이 값 자리에 들어간 줄은 그것도 잡지 못했다.

### 3. 「레벨을 꺼 두면 그 줄은 비용이 없다」

(3)에서 꺼진 `Debug` 의 인자 `expensive()` 는 불렸다. 찍는 비용만 없고 인자를 만드는 비용은 그대로다.

### 4. 「`InfoContext` 에 `ctx` 를 넘기면 요청 번호가 찍힌다」

(5)에서 내장 핸들러는 context 의 값을 하나도 찍지 않았다. 꺼내 붙이는 핸들러를 따로 써야 하고, `Handle` 만 다시 쓴 래퍼는 `With` 뒤에 사라졌다.

### 5. 「`LogValue` 를 둔 타입은 어디에 넣어도 가려진다」

(6)에서 메시지에 이어 붙인 것 · 구조체의 칸 · 슬라이스의 원소는 그대로 나왔다.

### 6. 「`SetDefault` 를 하면 옛 `log.Printf` 도 구조 로그가 된다」

(7)에서 `log` 의 줄은 통째로 `msg` 하나였고, 레벨은 `SetLogLoggerLevel` 의 값 하나로 매겨졌으며, 그 값이 낮으면 줄이 사라졌다.

## 구현 세부사항 대 언어 보장

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| **명세** | 함수의 인자는 부르기 전에 계산된다 | Go 명세 「Calls」 · (3) |
| ★ **표준 라이브러리 계약** | `Logger` → `Record` → `Handler` · 인자의 짝 규칙 셋과 `!BADKEY` · 레벨의 수(−4 · 0 · 4 · 8)와 `nil` 이면 `Info` · `With` 와 `WithGroup` 이 새 `Logger` 를 돌려준다 · 빈 그룹은 무시 · 취소된 context 는 기록을 막지 않는다 · `Handle` 의 에러는 `Logger` 가 버린다 · `ReplaceAttr` 는 그룹 자체로는 불리지 않는다 · `SetDefault` 가 `log` 의 출력을 돌린다 · 내장 핸들러는 레코드 하나를 잠금 안에서 한 번에 쓴다 | `go doc log/slog` |
| **이 판의 구현** | 내장 핸들러가 겹친 키를 그대로 내는 것 · 기본 핸들러가 메시지의 줄바꿈을 그대로 내는 것 · `SetLogLoggerLevel` 이 낮을 때 `log` 의 줄이 사라지는 것 · 먼저 꺼내 둔 기본 로거가 `log` 의 다리로 가는 것 · `slogtest` 의 시험 수 열일곱 · `vet` 의 문구 | `logger.go` · `handler.go`(1.27.1) · (1) · (4) · (7) |
| **핸들러** | 그룹과 값의 표기 · 겹친 키를 지우는가 · context 에서 무엇을 꺼내는가 | 그 핸들러의 문서 · 핸들러 안내서 |

`go.mod` 의 `go` 줄이 이 패키지의 동작을 바꾸는 자리는 이 글의 범위에서 찾지 못했다. 들어온 판만 다르다 — 패키지 1.21, `SetLogLoggerLevel` 과 `vet` 의 검사 1.22, `DiscardHandler` 1.24, `MultiHandler` 1.26.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 핸들러 고르기 | `main` 에서 한 번 — 수집기로 가면 `JSONHandler`, 터미널에서 읽으면 `TextHandler` | 패키지마다 자기 핸들러를 만들기 |
| 라이브러리 코드 | `*slog.Logger` 를 인자로 받거나 `slog.Default()` 를 부르는 그 자리에서 쓴다 | `slog.SetDefault` 를 부르기 · 패키지 변수에 `slog.Default()` 담아 두기 |
| 바뀌는 값 | 속성으로(`"user", name`) | 메시지에 이어 붙이기(`"user=" + name`) |
| 같은 키를 여러 부분이 쓸 때 | 부분마다 `WithGroup` | 겹친 키를 그대로 내기 |
| 비싼 값의 디버그 로그 | `LogValuer` 타입 · `Enabled` 로 감싸기 | `l.Debug("m", "dump", expensive())` |
| 비밀 값 | 타입에 `LogValue` — 그리고 그 타입을 담는 구조체에도 | `ReplaceAttr` 의 키 이름 목록에만 기대기 |
| 요청 번호 · 트레이스 ID | 네 메서드를 다 쓴 래퍼 핸들러와 `…Context` 메서드 | `Handle` 만 다시 쓴 래퍼 |
| 로그를 남기는 함수의 시험 | 로거를 주입받고 `bytes.Buffer` 나 `DiscardHandler` | 시험에서 `SetDefault` 를 바꿔 끼우고 병렬로 돌리기 |

## 핵심 문장

1. ★ **`Logger` 는 `Record` 를 만들 뿐이고 출력의 꼴 · 값의 표기 · 최소 레벨은 `Handler` 가 정한다. 핸들러는 `main` 에서 한 번 고른다.**
2. ★ **메시지 뒤의 인자는 「키 문자열, 값」의 짝이고, 틀린 짝은 `!BADKEY` 를 단 채 조용히 나간다. `go vet` 이 잡는 것은 그 가운데 일부다.**
3. **레벨은 정수이고 거르는 것은 핸들러다. 꺼진 줄에서도 인자는 계산되므로 비싼 값은 `LogValuer` 나 `Enabled` 로 미룬다.**
4. ★ **`With` 와 `WithGroup` 은 새 `Logger` 를 돌려준다. `WithGroup` 뒤의 속성은 전부 그 그룹 안이고, 내장 핸들러는 겹친 키를 지우지 않는다.**
5. ★ **context 는 핸들러까지 전해질 뿐이다. 값을 꺼내 붙이려면 네 메서드를 다 쓴 래퍼 핸들러가 있어야 한다.**
6. **`LogValuer` 는 값이 속성으로 곧바로 넘어갈 때만 불린다. 메시지에 이은 글자와 구조체 안의 칸은 가려지지 않는다.**
7. **`SetDefault` 는 옛 `log` 의 줄을 같은 핸들러로 보내지만 통째로 `msg` 하나이고, 그 레벨이 핸들러의 최소 레벨보다 낮으면 사라진다.**

## 관련 자료

- [34번 — `context`](../34-context-cancellation-deadlines-and-values/) — 값을 나르는 키의 타입과 취소. 이 편은 그 값이 로그에 실리는 자리만 본다.
- [49번 — `testing`](../49-testing-table-driven-t-run-cleanup-and-parallel/) — 하위 시험과 병렬 시험. `slogtest.Run` 이 하위 시험으로 돈다.
- [18번 — 임베딩](../18-embedding-and-field-method-promotion/) · [42번 — `fmt`](../42-fmt-verbs-stringer-and-errorf/) · [45번 — `encoding/json`](../45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/) — 끼워 넣은 `Handler` 의 `WithAttrs` 가 안쪽 타입을 돌려주는 까닭, 두 핸들러가 값을 적을 때 기대는 규칙, 겹친 키를 읽는 두 판의 차이.
- [46번 — `net/http` 서버](../46-net-http-server-servemux-patterns-handler-and-middleware/) — 미들웨어(요청마다의 로거를 만드는 자리)와 `Server.ErrorLog`.
- [`cs/reliability/15` — 로깅](../../../../cs/reliability/15-logging/) — 구조 로그를 쓰는 까닭 · 상관 ID · 레벨 · 샘플링 · 비동기 쓰기.
- [`cs/software-design/17` — 에러 메시지와 로그 레벨 정책](../../../../cs/software-design/17-error-messages-and-log-level-policy/) — 어느 사건을 어느 레벨로, 로그 주입.
- [`cs/reliability/17` — 분산 추적](../../../../cs/reliability/17-distributed-tracing/) · [`cs/security/26`](../../../../cs/security/26-security-logging-and-audit/) — 트레이스 ID, 보안 로그와 감사.

## 용어 풀이

> **구조 로그(structured logging)** — 로그 한 줄을 문장이 아니라 키와 값의 짝들로 남기는 것. 기계가 칸으로 고르고 셀 수 있다.

> **레코드(`slog.Record`)** — 로그 호출 하나가 만든 것. 시각 · 레벨 · 메시지 · 속성들과 호출한 자리를 담는다.

> **핸들러(`slog.Handler`)** — 레코드를 받아 어딘가에 적는 것. 메서드 넷(`Enabled` · `Handle` · `WithAttrs` · `WithGroup`)의 인터페이스다.

## 더 들어가면

- **핸들러를 처음부터 쓰기** — 공식 안내서 「A Guide to Writing slog Handlers」가 `WithAttrs` · `WithGroup` 의 상태를 다루는 법과 속도를 다룬다. 이 글은 내장 핸들러를 감싸는 데까지만 갔다.
- **여러 곳에 함께 쓰기** — `slog.NewMultiHandler`(1.26)가 핸들러 여럿에 같은 레코드를 넘긴다. 이 글에서는 돌리지 않았다.
- **`Record` 를 고칠 때** — 핸들러가 받은 `Record` 를 다른 곳에 넘기기 전에 고치려면 `Record.Clone` 을 쓴다(문서의 「Working with Records」). (5)절의 래퍼는 받은 값에 곧바로 `AddAttrs` 를 했다 — 레코드를 한 곳에만 넘기는 꼴이다.

## 실행 환경

**기준 소스** — 이 툴체인의 `go doc log/slog` 와 `go doc testing/slogtest`(1.27.1), 같은 판의 `src/log/slog/` 의 `doc.go` · `logger.go` · `handler.go` · `record.go` · `level.go` · `value.go` · `json_handler.go` · `text_handler.go`, `go tool vet help slog`, Go 블로그 [Structured Logging with slog](https://go.dev/blog/slog)(2023-08-22), 공식 [핸들러 안내서](https://github.com/golang/example/blob/master/slog-handler-guide/README.md), 릴리스 노트 [1.21](https://go.dev/doc/go1.21) · [1.22](https://go.dev/doc/go1.22) · [1.24](https://go.dev/doc/go1.24) · [1.25](https://go.dev/doc/go1.25) · [1.26](https://go.dev/doc/go1.26), 그리고 [릴리스 기록](https://go.dev/doc/devel/release). 들어온 판은 툴체인의 `api/go1.N.txt` 에서 확인했다. 웹 문서는 2026-12-31 기준일에 받은 판이다.
**실행 검증** — 출력 블록은 모두 `go1.27.1 linux/amd64` 에서 프로그램 아홉(`t54path` · `t54args` · `t54level` · `t54with` · `t54dup` · `t54ctx` · `t54redact` · `t54bridge` · `t54early`)과 시험 패키지 하나(`t54test`)를 실제로 돌려 받은 것이다. 출력은 그 절에 필요한 줄만 골라 실었고, (4)절의 겹친 키 블록은 두 프로그램의 줄을 모은 것이며, (6)절의 `LogValuer` 블록은 JSON 줄 셋 · 포인터 줄 · `slog.Group` 줄을 뺐다. `With` 에 넘긴 `LogValuer`((3)절)와 `With` 로 붙인 속성의 `ReplaceAttr` 횟수((6)절)는 따로 쓴 프로그램 하나로 재고 문장으로만 적었다. 「문법 — 형태」의 조각은 돌리지 않았다.
**돌리지 않은 것** — 여러 고루틴이 함께 쓰는 로거의 줄 섞임 · 할당 수와 속도 · `MultiHandler` · `GroupAttrs` · 남이 쓴 핸들러(zap · zerolog 의 다리 따위) · 로그 수집기가 겹친 키를 읽는 법 · 최신 판 1.27.5.
**경계** — 구조 로그를 쓰는 까닭과 상관 ID · 샘플링은 [`cs/reliability/15`](../../../../cs/reliability/15-logging/), 레벨의 정책과 로그 주입은 [`cs/software-design/17`](../../../../cs/software-design/17-error-messages-and-log-level-policy/), 로그를 모으고 쌓는 쪽은 [`cs/reliability/55`](../../../../cs/reliability/55-telemetry-pipeline-and-log-storage/)가 정본이다.
선행 — [34번](../34-context-cancellation-deadlines-and-values/) · [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/).
