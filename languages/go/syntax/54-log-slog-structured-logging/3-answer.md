# go/syntax/54 — `log/slog`: 구조 로그 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 같은 호출이 핸들러마다 다른 줄이 된다 — 꼴을 정하는 것은 `Info` 줄이 아니라 핸들러를 만든 줄이다

**출력**

```text
INFO hello count=3
level=INFO msg=hello count=3
{"level":"INFO","msg":"hello","count":3}
level=INFO msg=v took=1.5s u="{Name:kim Age:3}"
{"level":"INFO","msg":"v","took":1500000000,"u":{"Name":"kim","Age":3}}
```

**왜 그런가**

- ★ **`Logger` 의 출력 메서드는 `Record` 를 만들어 `Handler` 에 넘길 뿐이다.** 글자로 바꾸는 일은 핸들러가 한다. 그래서 (가)의 같은 호출이 기본 핸들러에서는 `INFO hello count=3`(앞의 시각은 `log` 패키지가 붙인다), `TextHandler` 에서는 `key=value`, `JSONHandler` 에서는 JSON 객체 한 줄이 됐다.
- ★ **값을 적는 규칙도 핸들러의 것이다.** `time.Duration` 은 `TextHandler` 에서 `1.5s`, `JSONHandler` 에서 나노초 정수 `1500000000` 이다. 구조체는 `TextHandler` 가 `fmt` 의 `%+v` 글자(칸 이름이 붙은 꼴)로, `JSONHandler` 가 `encoding/json` 의 객체로 적는다. 핸들러를 바꾸면 같은 키의 값이 다른 꼴이 된다.
- **바꿀 곳은 핸들러를 고르는 한 곳이다.** `main` 에서 환경에 따라 `NewJSONHandler` 나 `NewTextHandler` 를 골라 `slog.SetDefault` 로 세우거나 그 로거를 넘기면, `Info` 를 부르는 코드는 고칠 것이 없다.

### 2. 두 줄이 되는 것은 기본 핸들러에 메시지로 이어 붙인 (가) 하나뿐이다 — 바깥에서 온 글자는 속성의 값으로 넘긴다

**출력**

```text
INFO login user=kim
ERROR forged
INFO login user="kim\nERROR forged"
level=INFO msg="login user=kim\nERROR forged"
level=INFO msg=login user="kim\nERROR forged"
{"level":"INFO","msg":"login user=kim\nERROR forged"}
{"level":"INFO","msg":"login","user":"kim\nERROR forged"}
```

**왜 그런가**

- ★ **기본 핸들러는 메시지를 그대로 낸다.** 메시지에 든 줄바꿈이 그대로 나가 호출 한 번이 두 줄이 됐고, 둘째 줄 `ERROR forged` 는 기록된 적 없는 에러 줄처럼 보인다.
- **속성의 값은 기본 핸들러도 따옴표로 감쌌다**(셋째 줄). 줄바꿈이 `\n` 두 글자로 적혀 한 줄이 지켜졌다.
- **`TextHandler` 와 `JSONHandler` 는 메시지도 값도 한 줄로 지켰다.** `TextHandler` 는 공백 · `=` · 따옴표 · 찍히지 않는 글자가 든 값을 따옴표로 감싸고, `JSONHandler` 는 JSON 문자열의 규칙으로 적는다.
- **규칙** — 메시지는 바뀌지 않는 문장으로 두고, 바깥에서 온 글자는 메시지에 잇지 않고 속성의 값으로 넘긴다. 그러면 어느 내장 핸들러에서도 줄이 갈라지지 않고, 그 값으로 검색할 수도 있다.

### 3. b · c · d 에 `!BADKEY` 가 붙고 f 는 `user="ms=17"` 이 된다 — `ms=17` 이 없는 줄은 b · d · f, `go vet` 이 알리는 줄은 b · c · d

**출력**

```text
level=INFO msg=a user=42 ms=17
level=INFO msg=b user=42 !BADKEY=ms
level=INFO msg=c !BADKEY=42 ms=17
level=INFO msg=d user=42 !BADKEY=17
level=INFO msg=e user=42 ms=17
level=INFO msg=f user="ms=17"
```

```text
t54args/main.go:21:2: call to slog.Logger.Info missing a final value
t54args/main.go:22:14: slog.Logger.Info arg "userID" should be a string or a slog.Attr (possible missing key or value)
t54args/main.go:23:30: slog.Logger.Info arg "ms" should be a string or a slog.Attr (possible missing key or value)
```

**왜 그런가**

- ★ **인자는 앞에서부터 규칙 셋으로 읽힌다.** `Attr` 이면 그대로 쓴다 · 문자열이고 마지막 인자가 아니면 다음 인자와 짝을 짓는다 · 그 밖에는 키가 `!BADKEY` 인 값이다. b 는 마지막 문자열 `"ms"` 가 값이 됐고, c 는 키 자리의 42 가, d 는 짝을 잃은 17 이 `!BADKEY` 의 값이 됐다.
- **c 는 `ms=17` 이 살아 있다.** 42 하나만 `!BADKEY` 로 빠지고 그 뒤의 `"ms", ms` 는 다시 짝이 맞았다. `ms` 로 찾아 17 이 나오지 않는 것은 b · d · f 다.
- ★ **어느 것도 컴파일 에러나 패닉이 아니다.** 인자의 타입이 `...any` 다. 잘못된 줄이 그대로 나간다.
- **`go vet` 은 b · c · d 를 알렸다**(1.22 부터). 분석기가 보는 것은 「키 자리의 인자가 문자열도 `Attr` 도 아니다」와 「마지막 키에 값이 없다」다.
- **f 는 알리지 않았다.** 키 자리는 문자열이고 짝의 수도 맞다. 값 자리에 `Attr` 이 들어간 것은 규칙상 틀린 꼴이 아니어서, `Attr` 이 값으로 적혀 `user="ms=17"` 이 됐다.
- **컴파일 에러로 만들려면 `LogAttrs`** — 인자의 타입이 `...slog.Attr` 이라 맨 문자열이나 수를 넘길 수 없다.

### 4. `calls` 는 (가) 1 · (나) 1 · (다) 1 · (라) 2 — 찍히는 줄은 (라) 하나다

**출력**

```text
직접 넘김 · 꺼진 Debug 뒤 calls = 1
LogValuer · 꺼진 Debug 뒤 calls = 1
Enabled 로 감쌈 뒤 calls = 1
level=INFO msg=x dump=dump
LogValuer · 켜진 Info 뒤 calls = 2
```

**왜 그런가**

- ★ **(가)에서 `expensive()` 는 `Debug` 가 불리기 전에 이미 계산됐다.** Go 는 함수를 부르기 전에 인자를 모두 계산한다. `Debug` 가 「이 레벨은 꺼져 있다」를 아는 것은 그 뒤다. 문서도 인자가 언제나 계산된다고 적는다. 찍는 비용만 없고 값을 만드는 비용은 그대로다.
- **(나)의 인자는 `lazy{}` 라는 빈 값이다.** 줄의 인자로 넘긴 값의 `LogValue` 는 핸들러가 그 속성을 실제로 적을 때 불린다. 꺼진 줄은 핸들러의 `Handle` 까지 가지 않으므로 불리지 않았다.
- **(다)는 `Enabled` 가 거짓이라 `if` 안으로 들어가지 않았다.** `LevelVar` 의 처음 값은 `Info` 다.
- **(라)는 켜진 줄이라 `LogValue` 가 한 번 불려 `calls` 가 2 가 됐다.**
- **`lv.Set(slog.LevelDebug)` 뒤에는 같은 로거의 (가)가 찍힌다.** 핸들러가 레코드마다 `Level` 칸의 값을 다시 읽으므로 로거도 핸들러도 새로 만들 필요가 없다. `Level` 칸에 `LevelVar` 가 아니라 고정된 `slog.LevelInfo` 를 주었다면 바꿀 길이 없다.

### 5. `request_id` 와 `seq=1` 은 (가)와 (나)에만 붙는다 — (라)에서 `svc` 는 맨 위, `pool` 과 `ms` 는 `db` 안이다

**출력**

```text
{"level":"INFO","msg":"start","request_id":"r-7","seq":1}
{"level":"INFO","msg":"done","request_id":"r-7","seq":1,"status":200}
{"level":"INFO","msg":"other"}
next() 를 부른 수 = 1
{"level":"INFO","msg":"m","svc":"api","db":{"pool":4,"ms":17}}
```

**왜 그런가**

- ★ **`With` 는 속성이 붙은 새 `Logger` 를 돌려준다.** 원래의 `js` 는 바뀌지 않아 (다)에는 아무것도 붙지 않았다.
- **`With` 의 인자는 그때 한 번 계산된다.** `next()` 는 한 번 불렸고 (가)와 (나) 모두 `seq` 가 1 이다. 줄마다 달라야 하는 값은 그 줄의 인자로 넘긴다.
- ★ **`WithGroup("db")` 뒤에 붙는 속성은 전부 `db` 안으로 들어간다.** 그 뒤의 `With("pool", 4)` 도, 줄의 인자 `"ms", 17` 도. 먼저 붙인 `svc` 만 맨 위에 남았다. 그룹을 닫는 호출은 없다.
- **그래서 차례는 `With` 먼저, `WithGroup` 나중이다.** 맨 위 칸에 나와야 하는 `request_id` 는 `WithGroup` 을 부르기 전에 `With` 로 붙인다.

### 6. `id` 가 두 번 든 JSON 한 줄이 그대로 나간다 — `encoding/json` 으로 읽으면 뒤의 2 가 남고, 다른 판은 에러를 냈다

**출력**

```text
{"level":"INFO","msg":"m","id":1,"id":2}
v1: <nil> map[id:2 level:INFO msg:m]
v2: jsontext: duplicate object member name "id" map[id:1 level:INFO msg:m]
{"level":"INFO","msg":"m","id":1,"parser":{"id":2}}
```

**왜 그런가**

- ★ **내장 핸들러는 겹친 키를 지우지 않는다.** `With` 의 `id` 와 줄의 `id` 를 차례로 적었다. `slog` 는 에러도 경고도 내지 않는다. 내장 칸의 이름(`msg` · `level` · `time` · `source`)과 같은 키를 넘겨도 마찬가지다.
- **읽는 쪽에 따라 답이 달라진다.** 이 판의 `encoding/json` 은 에러 없이 뒤의 값 2 를 남겼다(질문의 프로그램은 `<nil> 2` 를 찍는다). 같은 줄을 `encoding/json/v2` 로 읽으니 `duplicate object member name "id"` 에러였다. 로그 수집기가 앞의 것을 남기는지, 뒤의 것을 남기는지, 줄을 버리는지는 그 수집기에 달렸다.
- **피하는 길은 그룹이다.** 부분마다 `WithGroup("parser")` 같은 이름을 준 로거를 넘기면 그 부분이 쓰는 `id` 가 `parser.id` 로 나뉜다(출력의 넷째 줄). 부분 안의 호출은 고칠 것이 없다 — 문서가 큰 시스템의 겹친 키를 막는 법으로 드는 것이 이것이다.
- 다른 핸들러는 겹친 키를 지워도 된다. 핸들러 안내서는 핸들러가 속성을 「reorder or de-duplicate」해도 된다고 적는다.

### 7. 요청 번호가 붙는 줄은 (가) 하나다 — (나)는 context 가 없고, (다)와 (라)는 `With` · `WithGroup` 이 래퍼를 벗겨 냈다

**출력**

```text
--- Handle 만 다시 쓴 래퍼
level=INFO msg=m k=1 request_id=r-7
level=INFO msg=m k=1
level=INFO msg=m svc=api k=1
level=INFO msg=m g.k=1
With 뒤의 핸들러 타입: *slog.TextHandler
--- 네 메서드를 쓴 래퍼
level=INFO msg=m svc=api k=1 request_id=r-7
level=INFO msg=m g.k=1 g.request_id=r-7
With 뒤의 핸들러 타입: main.full
```

**왜 그런가**

- **(나)는 `Info` 다.** context 를 받지 않는 메서드는 안에서 `context.Background()` 를 쓴다. 꺼낼 값이 없다.
- ★ **(다)와 (라)는 래퍼가 사라졌다.** `Logger.With` 는 핸들러의 `WithAttrs` 를 불러 그 결과를 새 로거의 핸들러로 삼는다. `withID` 는 `WithAttrs` 를 다시 쓰지 않았으므로 끼워 넣은 안쪽 핸들러의 것이 불리고, 그것은 안쪽 타입(`*slog.TextHandler`)을 돌려준다. 새 로거는 `withID` 를 거치지 않는다. `WithGroup` 도 같다.
- **내장 핸들러만 썼다면 어느 줄에도 찍히지 않는다.** `InfoContext` 는 `ctx` 를 핸들러에 넘길 뿐이고, 내장 핸들러는 그 안의 값을 꺼내지 않는다.
- ★ **고친 꼴은 네 메서드를 다 쓰는 것이다.** `Enabled` 는 안쪽에 넘기고, `WithAttrs` 와 `WithGroup` 은 안쪽의 결과를 다시 자기 타입으로 감싸 돌려준다(출력의 둘째 덩이). `WithGroup` 뒤에는 더한 속성도 그룹 안(`g.request_id`)에 놓인다.
- ★ **`slogtest` 는 이 문제를 잡지 못했다.** `Handle` 만 다시 쓴 래퍼도 열일곱 하위 시험을 모두 통과했다. `slogtest` 가 보는 것은 `Handler` 의 규칙이고, 「`With` 뒤에도 요청 번호가 붙는다」는 이 핸들러가 하려는 일이다. 그것은 따로 쓴 시험이 잡았다.

```text
--- PASS: TestEmbeddedHandler (0.00s)
    app_test.go:103: request_id 가 없다: {"time":"…","level":"INFO","msg":"m","svc":"api"}
    --- FAIL: TestRequestIDSurvivesWith/Embedded (0.00s)
```

### 8. 그대로 나오는 줄은 (나) · (다) · (라) · (바) — `LogValue` 는 값이 속성으로 곧바로 넘어갈 때만 불린다

**출력**

```text
level=INFO msg=a token=REDACTED
level=INFO msg="b token=s3cr3t"
level=INFO msg="c token=s3cr3t"
level=INFO msg=d login="{Name:kim Token:s3cr3t}"
level=INFO msg=e login.name=kim login.token=REDACTED
level=INFO msg=f tokens=[s3cr3t]
```

**왜 그런가**

- **(나)와 (다)는 `slog` 에 닿기 전에 이미 글자가 됐다.** 문자열 이어 붙이기와 `fmt.Sprintf` 는 `LogValue` 를 모른다. 메시지는 그냥 문자열이다.
- ★ **(라)와 (바)는 속성의 값이 `Token` 이 아니라 `Login` 과 `[]Token` 이다.** 핸들러는 속성의 값에만 `LogValue` 가 있는지 보고, 없으면 값을 통째로 `fmt`(`JSONHandler` 는 `encoding/json`)에 넘긴다. 그 안쪽 칸의 `LogValue` 는 아무도 부르지 않는다.
- **(마)는 `Safe` 자신이 `LogValue` 를 갖고 있다.** 그것이 그룹을 돌려주고, 그룹 안의 속성은 다시 「속성의 값」이므로 `Token` 의 `LogValue` 가 불렸다.
- **키 이름으로 가리는 `ReplaceAttr` 는 (나) · (다) · (라) · (바)를 막지 못한다.** 그 옵션을 더해 다시 돌리니 (가)와 (마)만 `***` 로 바뀌고 넷은 그대로였다. (나)와 (다)는 키가 `msg` 이고, (라)와 (바)는 키가 `login` 과 `tokens` 다. `ReplaceAttr` 는 그룹 안의 속성까지는 보지만 구조체 안의 칸은 보지 못한다.

### 9. (가) `msg` 하나짜리 `INFO` 줄 · (나) 레벨과 속성이 `msg` 안에 든 `INFO` 줄 · (다) 제대로 된 `WARN` 줄 · (라) `WARN` 줄 · (마) 찍히지 않는다

**출력**

```text
{"level":"INFO","msg":"old user=kim"}
{"level":"INFO","msg":"WARN c svc=order n=3"}
{"level":"WARN","msg":"d","svc":"order","n":4}
{"level":"WARN","msg":"old 3"}
```

**왜 그런가**

- ★ **`SetDefault` 는 `log` 패키지의 기본 로거도 그 핸들러로 돌린다.** (가)의 `log.Printf` 가 JSON 한 줄이 됐다. 다만 통째로 `msg` 다 — `user=kim` 은 칸이 되지 않는다.
- ★ **(나)의 `early` 는 `SetDefault` 보다 먼저 만들어져 처음의 기본 핸들러를 갖고 있다.** 그 핸들러는 「레벨 메시지 속성」을 한 문자열로 만들어 `log` 패키지에 넘기고, 그것이 (가)와 같은 길로 새 핸들러에 간다. 그래서 `WARN` 과 `svc=order n=3` 이 `msg` 안의 글자가 됐고 바깥의 `level` 은 `INFO` 다. (다)는 `SetDefault` 뒤에 `slog.Default()` 를 다시 불러 새 핸들러를 쓰므로 `level` 이 `WARN` 이고 속성이 칸이다.
- **`log` 에서 온 줄의 레벨은 `SetLogLoggerLevel` 의 값 하나로 매겨진다.** 기본은 `Info`, (라)에서는 `Warn` 이다.
- ★ **(마)는 매겨진 레벨 `Debug` 가 핸들러의 최소 레벨 `Info` 보다 낮아 버려졌다.** 에러도 경고도 없다. 「옛 `log` 의 줄은 디버그 급이다」라는 뜻으로 이 값을 낮추면 그 줄들이 조용히 사라진다.

### 10. 패키지 변수의 로거 · 낮춘 다리 레벨 · 틀린 짝 · 구조체 안의 비밀 · 벗겨지는 래퍼와 넘기지 않은 context · 꺼진 줄의 인자 — 고친 뒤에도 「무엇을 어느 레벨로 남기나」와 「읽는 쪽이 어떻게 읽나」는 남는다

**출력**

`order` 의 로그 줄을 그대로 두고 HTTP 만 뺀 꼴을 돌렸다. 첫 덩이는 질문의 꼴 그대로, 둘째는 `SetLogLoggerLevel` 줄을 뺀 것이다.

```text
--- 질문의 꼴 그대로
dumpCart 를 부른 수 = 1
--- SetLogLoggerLevel 줄을 뺐을 때
{"level":"INFO","msg":"INFO order start user=kim svc=order user=kim"}
{"level":"INFO","msg":"INFO paying svc=order user=kim card=\"{Owner:kim Number:4111-1111}\" !BADKEY=amount"}
{"level":"INFO","msg":"ERROR payment failed svc=order user=kim user=kim !BADKEY=declined"}
```

**왜 그런가**

- ★ **① 한 줄도 나오지 않은 것 — `var logger = slog.Default()…` 와 `SetLogLoggerLevel(slog.LevelDebug)` 가 겹쳤다.** 패키지 변수 `logger` 는 처음의 기본 핸들러를 갖고 있어, 그 줄들은 `log` 패키지를 거쳐 새 핸들러로 간다. 그 길의 레벨을 `Debug` 로 낮췄는데 JSON 핸들러의 최소 레벨은 `Info` 다. 모든 줄이 버려졌다. 같은 까닭으로 의존 패키지의 `log.Printf` 도 사라진다.
- ★ **② 결제 실패가 `ERROR` 로 잡히지 않는 것 — 같은 패키지 변수다.** 그 줄은 `log` 의 다리를 지나며 바깥 `level` 이 `INFO` 가 되고 `ERROR` 는 `msg` 안의 글자가 된다. 로거를 `SetDefault` 뒤에 꺼내야 한다 — 요청을 처리하는 자리에서 `slog.Default()` 를 부르거나, `main` 에서 만든 로거를 넘긴다.
- **③ `amount` 와 `err` 칸이 없는 것 — 짝이 틀렸다.** `"amount"` 는 값이 빠져 `!BADKEY=amount` 가 됐고, 키 없이 넘긴 `err` 도 `!BADKEY` 의 값이 됐다. `"amount", amount` · `"err", err` 로 고친다. `go vet` 이 두 줄을 알린다.
- ★ **④ 카드 번호 — `LogValue` 는 `CardNumber` 에 있는데 넘긴 값은 `Card` 다.** 구조체째 넘기면 안쪽 칸의 `LogValue` 는 불리지 않는다. `Card` 에도 `LogValue` 를 두어 그룹을 돌려주게 한다.
- ★ **⑤ `trace_id` 가 없는 까닭은 셋이다.** 패키지 변수의 로거는 애초에 `traceHandler` 를 쓰지 않는다. 로거를 고쳐도 `l.Info` · `l.Error` 는 context 를 넘기지 않는다 — `InfoContext(r.Context(), …)` 로 바꾼다. 그래도 `traceHandler` 가 `Handle` 만 다시 쓴 꼴이라 `With("user", user)` 를 거친 로거에서는 벗겨진다 — 네 메서드를 다 쓴다.
- **⑥ `dumpCart` — 인자는 꺼진 줄에서도 계산된다.** `LogValuer` 타입으로 감싸거나 `Enabled` 로 호출을 감싼다.
- **증상에 없던 것.** `"order start user=" + user` 는 바깥에서 온 글자를 메시지에 잇는다 — 줄인 꼴에 줄바꿈이 든 이름을 넣으니 JSON 핸들러가 `\n` 으로 적어 줄이 갈라지지는 않았지만, 메시지가 요청마다 달라져 같은 사건을 세기 어렵다(기본 핸들러를 그대로 쓰는 프로그램이었다면 줄이 갈라진다). `user` 는 `With` 로 이미 붙였는데 `l.Error` 에서 다시 넘겨 키가 겹친다. 로그 밖에서는 `http.ListenAndServe` 가 돌려주는 에러를 버린다 — 포트를 이미 쓰고 있으면 아무 줄도 남기지 않고 종료 코드 0 으로 끝난다.
- **남는 것.** 어느 사건을 어느 레벨로 남길지, 무엇을 로그에 남기면 안 되는지는 패키지가 정해 주지 않는다. 겹친 키나 나노초 정수를 수집기가 어떻게 읽는지도 그쪽의 일이다. 그리고 `Logger` 는 핸들러의 `Handle` 이 돌려준 에러를 버리므로, 로그를 쓰지 못한 것을 이 코드가 알 길은 없다.

**안 돌려 본 것** — 10번의 조각 그대로(HTTP 서버 · `traceID` · `pay`)와 고친 꼴 전체. 줄인 꼴에서 로거를 요청 안에서 꺼내고 `…Context` 메서드로 바꾼 데까지는 돌렸다 — `level` 은 바로 잡혔고 `trace_id` 는 여전히 없었다(래퍼가 `With` 에서 벗겨졌다).

## 실행 환경

이 파일의 출력은 `go1.27.1 linux/amd64` 에서 정리 글의 프로그램 아홉 · 시험 패키지 하나와, 질문의 꼴대로 쓴 프로그램 셋(`t54q` — 1 · 2 · 9번, `t54q8` — 8번, `t54q10` — 10번을 줄인 꼴)을 실제로 돌려 얻은 것이다. 시각 칸은 `ReplaceAttr` 로 뺐고 `log` 패키지의 시각은 플래그로 껐다.\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(`go doc log/slog` · 같은 판의 소스 · `go tool vet help slog` · 핸들러 안내서)다.
