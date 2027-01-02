# config-formats/04 — TOML 의 표와 날짜 시각 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 갈래는 설정 파일에 쓰는 글 형식의 **문법과 함정**을 다룬다. 04번인 이 주제는 TOML(Tom's Obvious, Minimal Language)에서 값이 **어느 표에 들어가는가**와 **날짜 시각이 어떤 타입이 되는가**다.
앞의 [`02`](../02-yaml-scalars-and-implicit-typing/2-summary.md) · [`03`](../03-yaml-anchors-merge-and-multi-document/2-summary.md) 은 YAML 이 들여쓰기로 구조를 짜고 값의 타입을 짐작하는 것을 보였다. TOML 은 들여쓰기를 보지 않고 **머리 줄**로 구조를 짜며, 날짜 시각을 문법에 넣었다.
물음은 셋이다 — **이 줄의 키는 어느 표의 것인가. 같은 표를 두 군데서 채울 수 있는가. 오프셋을 적지 않은 시각은 언제를 가리키는가.** 뒤로는 같은 갈래의 05번(정규식의 방언)으로 넘어간다.

세 층은 01 ~ 03번의 것과 같다. 근거가 어느 층의 것인지 밝히지 않은 사실은 쓰지 않는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준 보장** | TOML 1.0.0(2021-01)과 1.1.0(2025-12)의 명세가 정한 것. 두 판이 다른 자리는 판을 밝힌다. 날짜 시각의 글자 꼴은 RFC 3339 에서 왔다 | 명세 원문 인용 |
| **구현(파서)** | 파이썬의 `tomllib` · `smol-toml` · `BurntSushi/toml` · `pelletier/go-toml/v2` 가 그렇게 하는 것 | 그 구현의 문서와 소스 + 실행 출력 |
| **이 PC의 관찰** | 이 판에서 이번에 본 것. 문서에서 근거를 찾지 못한 동작 | 실행 출력 |

## 이 판

```text
===== 명령: python3 --version ; node --version ; go version =====
Python 3.12.3
v18.19.1
go version go1.27.1 linux/amd64
===== 명령: bash versions.sh (파서의 판) =====
tomllib (Python 3.12.3 standard library)
smol-toml 1.9.1
github.com/BurntSushi/toml v1.6.0
github.com/pelletier/go-toml/v2 v2.4.3
Ubuntu 24.04.5 LTS
```

`tomllib` 3.12 는 TOML 1.0.0 을 읽는다(파이썬 문서: 3.11 에 1.0.0 지원으로 들어왔고 1.1.0 은 3.15 에서 더해졌다). 나머지 셋의 README 는 1.1.0 을 지원한다고 적는다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 표와 키의 구조 | 달라지지 않음 | 같은 파서 · 같은 판이면 같다 |
| 1.1.0 에서 더해진 꼴(여러 줄 인라인 표 · 초 없는 시각)을 받는가 | **파서가 따르는 명세의 판에 따라 다르다** | (4) · (6)절 |
| 오프셋 없는 날짜 시각이 가리키는 순간 | **파서와, 돌린 컴퓨터의 시간대에 따라 다르다** | (7)절 |

출력의 줄은 같은 글을 네 파서에 주고 받은 값을 JSON 꼴로(키는 글자 차례로) 찍은 것이다. 날짜 시각은 그 파서가 돌려준 타입의 이름과 글자 꼴을 `<…>` 안에 찍었다(Go 의 `loc=` 는 위치의 이름이고, 비어 있으면 이름 없는 고정 오프셋이다). 거절하면 `ERR` 와 오류의 첫 줄을 찍는다. 네 줄의 글자가 같으면 `all four` 한 줄로 줄여 찍는다(`lib.sh`). `input:` 줄의 `\n` 은 줄바꿈이다. 따로 적지 않으면 시간대는 UTC 로 두고 돌렸다.

## 한눈에 — 쉽게 말하면

**`[이름]` 줄은 "여기부터 이 표"라는 머리이고, 다음 머리가 나올 때까지의 키는 모두 그 표에 들어간다. 들여쓰기는 뜻이 없다. 키도 표도 한 번만 정의한다 — 같은 것을 두 번 적으면 오류다. `[[이름]]` 은 나올 때마다 배열에 표 하나를 더한다. 날짜 시각은 따옴표 없이 적는 값이고 글자의 꼴이 네 타입 가운데 하나를 정한다. 오프셋을 적지 않은 시각은 순간이 아니라서, 순간으로 바꾸는 법은 파서마다 다르다.**

| 비유 | 실체 |
|---|---|
| 서류철의 간지. 간지 뒤에 끼운 종이는 다음 간지가 나올 때까지 그 칸의 것이다 | 표 머리 `[이름]` |
| 같은 이름의 간지를 두 장 끼우면 접수 창구가 서류철을 돌려보낸다 | 키와 표는 한 번만 정의한다 |
| "아침 9시"라고만 적힌 쪽지. 어느 도시의 9시인지는 읽는 사람이 정한다 | 오프셋 없는 날짜 시각 |

> **표(table)** — 키와 값의 쌍을 모은 것. JSON 의 객체, YAML 의 매핑에 해당한다.\
> 예: `[server]` 아래의 `port = 8080` 은 `{"server": {"port": 8080}}` 이 된다.

> **오프셋(offset)** — 그 시각이 UTC 에서 몇 시간 몇 분 떨어졌는가(`+09:00` · `Z`).\
> 예: `09:00:00+09:00` 과 `00:00:00Z` 는 같은 순간이다.

## 이 주제가 답하려는 질문

1. 어떤 줄의 키가 어느 표에 들어가는가는 무엇이 정하고, 같은 표를 다시 열 수 없는 규칙은 어디까지 미치는가.
2. 점 찍은 키 · 인라인 표 · 표의 배열은 각각 표를 어떻게 만들고, 만든 뒤에 무엇을 더할 수 없는가.
3. 날짜 시각의 네 타입은 무엇이 가르고, 오프셋 없는 값은 파서마다 무엇이 되는가.

## 동작 방식

### (1) 표 머리 — 다음 머리까지의 키는 그 표의 것이다

```text
===== 명령: bash e1-headers.sh =====
--- t1.toml ---
title = "app"

[server]
host = "a.example"
port = 8080

[server.tls]
cert = "c.pem"

[client]
retries = 3
all four        : {"client":{"retries":3},"server":{"host":"a.example","port":8080,"tls":{"cert":"c.pem"}},"title":"app"}
--- a key written after a header ---
input: title = "app"\n[server]\nport = 8080\n\ndebug = true\n
all four        : {"server":{"debug":true,"port":8080},"title":"app"}
(exit 0)
```

- 대괄호만 있는 줄이 **표 머리**다. 명세: "Under that, and until the next header or EOF, are the key/values of that table." 머리의 점은 표 안의 표를 뜻한다(`[server.tls]`).
- 첫 머리보다 앞에 적은 키는 이름 없는 **뿌리 표**의 것이다. "The top-level table, also called the root table, starts at the beginning of the document and ends just before the first table header (or EOF)."
- ★ **머리 뒤에 적은 키는 빈 줄을 두어도 그 표의 것이다.** `debug = true` 는 뿌리가 아니라 `server` 에 들어갔다. 뿌리 표는 다시 열 수 없다("it is nameless and cannot be relocated") — 뿌리의 키는 첫 머리 앞에 적는 수밖에 없다.
- **들여쓰기는 뜻이 없다.** "Indentation is treated as whitespace and ignored." 머리와 키를 들여 써도 네 파서가 같은 값을 읽었다(`v-more.sh`). YAML 과 반대다.
- 윗 표의 머리는 적지 않아도 된다. "You don't need to specify all the super-tables if you don't want to." `[a.b.c]` 한 줄이 `a` 와 `a.b` 를 함께 만들었다(`v-more.sh`). 표 안의 키의 차례는 보장되지 않는다("not guaranteed to be in any specific order").

### (2) ★ 한 번만 정의한다 — 같은 키 · 같은 표

```text
===== 명령: bash e2-once.sh =====
input: name = "a"\nname = "b"\n
tomllib         : ERR TOMLDecodeError: Cannot overwrite a value (at line 2, column 11)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 2 (last key "name"): Key 'name' has already been defined.
go-toml/v2      : ERR toml: key name is already defined
input: [a]\nk = 1\n[b]\nk = 2\n[a]\nm = 3\n
tomllib         : ERR TOMLDecodeError: Cannot declare ('a',) twice (at line 5, column 3)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 5: Key 'a' has already been defined.
go-toml/v2      : ERR toml: table a already exists
input: [a.b]\nc = 1\n[a]\nd = 2\n[a.e]\nf = 3\n
all four        : {"a":{"b":{"c":1},"d":2,"e":{"f":3}}}
(exit 0)
```

- **같은 키를 두 번 적으면 문서가 틀린 것이다.** "Defining a key multiple times is invalid." 네 파서가 모두 거절했다. JSON 의 흔한 파서와 YAML 의 몇몇 파서는 마지막 값을 말없이 골랐다([`01`](../01-json-grammar-numbers-and-duplicates/2-summary.md) · [`03`](../03-yaml-anchors-merge-and-multi-document/2-summary.md)) — TOML 은 명세가 막는다.
- 따옴표로 적은 키와 맨 키는 같은 키다("bare keys and quoted keys are equivalent"). `name` 과 `"name"` 도 중복으로 거절됐다(`v-more.sh`).
- ★ **표도 한 번만.** "Like keys, you cannot define a table more than once. Doing so is invalid." 사이에 다른 표가 끼어 있어도 `[a]` 를 다시 열 수 없다. 같은 머리가 든 설정 파일 둘을 이어 붙이면 통째로 거절된다.
- 값이 이미 있는 이름으로 표를 만들 수도 없다(`b = 1` 뒤의 `[a.b]` — `v-more.sh`). 거꾸로 이미 표인 이름에 값을 줄 수도 없는데, 이것은 한 파서가 놓치는 꼴이 있다((3)절).
- **허락되는 것**: 머리 없이 생긴 윗 표를 **나중에 한 번** 정의하기(`[a.b]` 뒤의 `[a]` — "defining a super-table afterward is ok"), 그리고 이미 있는 표 아래에 새 아랫 표를 만들기(`[a.e]`).

### (3) ★ 점 찍은 키 — 표를 만들되, 그 자리에서만 채운다

```text
===== 명령: bash e3-dotted.sh =====
input: db.host = "h"\ndb.pool.max = 5\ndb.pool.min = 1\n
all four        : {"db":{"host":"h","pool":{"max":5,"min":1}}}
input: [b]\na.y = 2\n
all four        : {"b":{"a":{"y":2}}}
input: 3.14 = "pi"\nsite."a.example" = true\n
all four        : {"3":{"14":"pi"},"site":{"a.example":true}}
--- a table made by a dotted key, then a header for it ---
input: [fruit]\napple.color = "red"\n[fruit.apple]\ntaste = 1\n
tomllib         : ERR TOMLDecodeError: Cannot declare ('fruit', 'apple') twice (at line 3, column 13)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : {"fruit":{"apple":{"color":"red","taste":1}}}
go-toml/v2      : ERR toml: table apple already exists as defined by a dotted key
input: [fruit]\napple.color = "red"\napple.size = 3\n[fruit.apple]\ntaste = 1\n
tomllib         : ERR TOMLDecodeError: Cannot declare ('fruit', 'apple') twice (at line 4, column 13)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 4 (last key "fruit"): Key 'fruit.apple' has already been defined.
go-toml/v2      : ERR toml: table apple already exists as defined by a dotted key
input: [fruit]\napple.color = "red"\n[fruit.apple.texture]\nsmooth = true\n
all four        : {"fruit":{"apple":{"color":"red","texture":{"smooth":true}}}}
input: [a.b]\nc = 1\n[a]\nb.d = 2\n
tomllib         : ERR TOMLDecodeError: Cannot redefine namespace ('a', 'b') (at line 4, column 8)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : {"a":{"b":{"c":1,"d":2}}}
go-toml/v2      : ERR toml: key b is already defined
(exit 0)
```

- 키에 점을 찍으면 앞 조각들이 표가 된다. 1.1.0: "Dotted keys create and define a table for each key part before the last one." `db.pool.max = 5` 는 `db` 와 `db.pool` 을 만든다.
- 점 찍은 키는 **지금 머리의 표에서 시작한다.** `[b]` 아래의 `a.y` 는 `b.a.y` 다. 뿌리의 `a` 가 아니다.
- 맨 키는 숫자로만 지을 수 있고 늘 문자열이다("are always interpreted as strings"). 그래서 `3.14 = "pi"` 는 키 `3` 아래의 키 `14` 다. 점이 든 이름은 따옴표로 적는다(`site."a.example"`).
- ★ **점 찍은 키로 만든 표를 머리로 다시 열 수 없다.** 1.1.0: "Any such table must have all its key/value pairs defined under the current `[table]` header, or in the root table if defined before all headers, or in one inline table." `apple.color` 를 적은 뒤의 `[fruit.apple]` 은 같은 표를 두 번 정의한 것이다.
- **그 아래에 새 표를 다는 것은 된다**(`[fruit.apple.texture]`). "The `[table]` form can, however, be used to define sub-tables within tables defined via dotted keys."
- 거꾸로도 막힌다 — 머리로 정의한 표에 다른 머리 아래에서 점 찍은 키로 보태기(`[a.b]` 뒤의 `[a]` 아래 `b.d`).
- ★ **`BurntSushi/toml` 은 이 규칙을 다 검사하지 않는다.** 점 찍은 키가 **하나**일 때는 `[fruit.apple]` 을 받아 두 자리의 키를 합쳤고, 둘이면 거절했다. 머리로 정의한 표에 점 찍은 키로 보탠 글도 받았다. 까닭은 `parse.go` 에 있다. 점 찍은 키를 읽을 때마다 앞 조각을 (2)절의 "머리 없이 생긴 윗 표"와 같은 목록에 적고(`addImplicitContext`), 목록에 있는 이름이 다시 정의되면 **한 번 받아 주고 목록에서 지운다**(`setValue`). 키가 하나면 그 한 번을 뒤의 머리가 쓰고, 둘이면 둘째 키가 먼저 써 버려 머리가 거절된다.
- ★ **같은 틈에서 값이 말없이 사라지기도 한다.** `a.b = 1` 다음 줄에 `a = 2` 를 적은 글을 세 파서는 거절했고 `BurntSushi/toml` 은 `{"a":{"b":1}}` 로 읽었다 — `2` 는 오류 없이 버려졌다(이 PC 에서 따로 돌렸다). `setValue` 가 받아 주기만 하고 새 값을 넣지 않는다.
- 그러니 **한 표는 한 군데에서만 채운다** — 점 찍은 키로 시작했으면 끝까지 점 찍은 키로, 머리로 시작했으면 그 머리 아래에서.

### (4) ★ 인라인 표 — 닫힌 표, 그리고 1.0 과 1.1 의 차이

```text
===== 명령: bash e4-inline.sh =====
input: p = { x = 1, q.r = 2 }\n
all four        : {"p":{"q":{"r":2},"x":1}}
--- TOML 1.1.0 forms: a trailing comma, newlines ---
input: p = { x = 1, y = 2, }\n
tomllib         : ERR TOMLDecodeError: Invalid initial character for a key part (at line 1, column 21)
smol-toml       : {"p":{"x":1,"y":2}}
BurntSushi/toml : {"p":{"x":1,"y":2}}
go-toml/v2      : {"p":{"x":1,"y":2}}
input: p = {\n  x = 1,\n  y = 2\n}\n
tomllib         : ERR TOMLDecodeError: Invalid initial character for a key part (at line 1, column 6)
smol-toml       : {"p":{"x":1,"y":2}}
BurntSushi/toml : {"p":{"x":1,"y":2}}
go-toml/v2      : {"p":{"x":1,"y":2}}
--- adding to an inline table from outside ---
input: p = { x = 1 }\np.y = 2\n
tomllib         : ERR TOMLDecodeError: Cannot mutate immutable namespace ('p',) (at line 2, column 8)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : {"p":{"x":1,"y":2}}
go-toml/v2      : ERR toml: key p is already defined
(exit 0)
```

- 중괄호 안에 쌍을 쉼표로 이어 적으면 그 자리의 값이 표가 된다. 안에서 점 찍은 키도 쓴다(`q.r = 2`).
- ★ **1.0.0 의 인라인 표는 한 줄이고 끝 쉼표가 없다.** "Inline tables are intended to appear on a single line. A terminating comma (also called trailing comma) is not permitted after the last key/value pair in an inline table."
- **1.1.0 이 둘을 풀었다.** 변경 기록: "Allow newlines and trailing commas in inline tables". 1.1.0 의 본문: "A terminating comma (also called trailing comma) is permitted after the last key/value pair."
- 그래서 **같은 글이 파서가 따르는 판에 따라 갈린다.** 1.0.0 을 읽는 `tomllib` 3.12 는 끝 쉼표와 여러 줄을 거절했고 나머지 셋은 받았다. 1.1.0 꼴로 쓴 파일은 옛 파서에서 통째로 읽히지 않는다.
- ★ **인라인 표는 닫힌 표다.** "Inline tables are fully self-contained and define all keys and sub-tables within them. Keys and sub-tables cannot be added outside the braces." 바깥에서 `p.y` 를 보태는 글을 세 파서가 거절했다. 머리 `[p.q]` 를 다는 글도 같았다(`v-more.sh`).
- **`BurntSushi/toml` 은 둘 다 받았다** — 중괄호 밖에서 적은 키가 표에 들어갔다. (3)절과 같은 틈이다 — `p.y` 의 앞 조각 `p` 를 목록에 적고 한 번 받아 주며, 머리 `[p.q]` 에서는 윗 이름 `p` 가 표이기만 하면 지나간다(`parse.go` — `addContext`). 점 찍은 키로 만든 표를 인라인 표로 다시 적는 것은 네 파서가 모두 거절했다(`v-more.sh`).

### (5) ★ 표의 배열 `[[이름]]` — 머리가 나올 때마다 요소 하나

```text
===== 명령: bash e5-arrays.sh =====
--- a1.toml ---
[[srv]]
name = "a"
[srv.tls]
on = true
[[srv.port]]
n = 80
[[srv.port]]
n = 443
[[srv]]
[[srv]]
name = "c"
all four        : {"srv":[{"name":"a","port":[{"n":80},{"n":443}],"tls":{"on":true}},{},{"name":"c"}]}
--- a key written after a sub-table ---
input: [[srv]]\nname = "a"\n[srv.tls]\non = true\nweight = 5\n
all four        : {"srv":[{"name":"a","tls":{"on":true,"weight":5}}]}
--- order and kind ---
input: [srv.tls]\non = true\n[[srv]]\nname = "a"\n
tomllib         : ERR TOMLDecodeError: Cannot overwrite a value (at line 3, column 6)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 3: Key 'srv' was already created and cannot be used as an array.
go-toml/v2      : ERR toml: key srv already exists as a table, but should be an array table
(exit 0)
```

- 대괄호 두 겹의 머리는 **배열에 표 하나를 더한다.** "The first instance of that header defines the array and its first table element, and each subsequent instance creates and defines a new table element in that array." 키가 없으면 빈 표가 들어간다(둘째 요소 `{}`).
- ★ **그 이름을 지나는 머리는 가장 최근의 요소를 가리킨다.** "Any reference to an array of tables points to the most recently defined table element of the array." `[srv.tls]` 와 `[[srv.port]]` 는 첫 `[[srv]]` 의 요소에 들어갔다. 어느 요소의 것인가는 **파일에서의 자리**가 정한다.
- ★ **아랫 표의 머리 뒤에 적은 키는 요소가 아니라 그 아랫 표의 것이다.** `weight = 5` 는 `srv[0]` 이 아니라 `srv[0].tls` 에 들어갔다((1)절의 규칙 그대로). 요소의 키는 `[[srv]]` 바로 아래, 아랫 표의 머리보다 앞에 적는다.
- 차례가 거꾸로면 오류다. 요소가 생기기 전에 `[srv.tls]` 를 적으면 `srv` 가 보통 표로 생기고, 뒤의 `[[srv]]` 가 거절된다.
- **값으로 적은 배열에는 더할 수 없다.** "Attempting to append to a statically defined array, even if that array is empty, must produce an error at parse time." 보통 표와 표의 배열이 같은 이름을 쓰는 것도 오류다. 같은 값을 인라인 표의 배열(`srv = [ { … }, { … } ]`)로 적을 수 있지만, 그 배열에는 머리로 요소를 더하거나 아랫 표를 달 수 없다(셋 다 `v-more.sh`).

### (6) ★ 날짜 시각의 네 타입 — 글자의 꼴이 타입을 정한다

```text
===== 명령: bash e6-datetimes.sh =====
--- d1.toml ---
odt = 2026-03-01T09:00:00+09:00
ldt = 2026-03-01T09:00:00
ld = 2026-03-01
lt = 09:00:00
str = "2026-03-01T09:00:00+09:00"
tomllib         : {"ld":"<date 2026-03-01>","ldt":"<datetime 2026-03-01T09:00:00 naive>","lt":"<time 09:00:00>","odt":"<datetime 2026-03-01T09:00:00+09:00 aware>","str":"2026-03-01T09:00:00+09:00"}
smol-toml       : {"ld":"<TomlDate 2026-03-01 local date>","ldt":"<TomlDate 2026-03-01T09:00:00.000 local date-time>","lt":"<TomlDate 09:00:00.000 local time>","odt":"<TomlDate 2026-03-01T09:00:00.000+09:00 offset date-time>","str":"2026-03-01T09:00:00+09:00"}
BurntSushi/toml : {"ld":"<time.Time 2026-03-01T00:00:00Z loc=date-local>","ldt":"<time.Time 2026-03-01T09:00:00Z loc=datetime-local>","lt":"<time.Time 0000-01-01T09:00:00Z loc=time-local>","odt":"<time.Time 2026-03-01T09:00:00+09:00 loc=>","str":"2026-03-01T09:00:00+09:00"}
go-toml/v2      : {"ld":"<LocalDate 2026-03-01>","ldt":"<LocalDateTime 2026-03-01T09:00:00>","lt":"<LocalTime 09:00:00>","odt":"<time.Time 2026-03-01T09:00:00+09:00 loc=>","str":"2026-03-01T09:00:00+09:00"}
--- TOML 1.1.0 form: no seconds ---
input: a = 2026-03-01T09:00\n
tomllib         : ERR TOMLDecodeError: Expected newline or end of document after a statement (at line 1, column 15)
smol-toml       : {"a":"<TomlDate 2026-03-01T09:00:00.000 local date-time>"}
BurntSushi/toml : {"a":"<time.Time 2026-03-01T09:00:00Z loc=datetime-local>"}
go-toml/v2      : {"a":"<LocalDateTime 2026-03-01T09:00:00>"}
--- digits after the decimal point ---
input: a = 2026-03-01T09:00:00.123456789Z\n
tomllib         : {"a":"<datetime 2026-03-01T09:00:00.123456+00:00 aware>"}
smol-toml       : {"a":"<TomlDate 2026-03-01T09:00:00.123Z offset date-time>"}
BurntSushi/toml : {"a":"<time.Time 2026-03-01T09:00:00.123456789Z loc=UTC>"}
go-toml/v2      : {"a":"<time.Time 2026-03-01T09:00:00.123456789Z loc=UTC>"}
(exit 0)
```

- TOML 은 날짜 시각을 **값의 타입**으로 둔다. 따옴표 없이 적고, 글자의 꼴이 넷 가운데 하나를 정한다.

| 타입 | 꼴 | 명세의 뜻 |
|---|---|---|
| 오프셋 날짜 시각(offset date-time) | `2026-03-01T09:00:00+09:00` · `…Z` | "To unambiguously represent a specific instant in time" |
| 오프셋 없는 날짜 시각(local date-time) | `2026-03-01T09:00:00` | "without any relation to an offset or timezone" |
| 날짜(local date) | `2026-03-01` | "that entire day" |
| 시각(local time) | `09:00:00` | "that time of day without any relation to a specific day" |

- ★ **따옴표를 치면 문자열이다**(`str`). YAML 1.1 의 파서가 따옴표 없는 날짜를 짐작으로 바꾸던 것([`02`](../02-yaml-scalars-and-implicit-typing/2-summary.md))과 달리, TOML 에서는 글쓴이가 따옴표로 고른다. 구분선 없는 `20260301` 은 정수다(`v-more.sh`).
- **네 타입을 담는 그릇은 파서마다 다르다.** `tomllib` 은 `datetime`(오프셋이 있으면 `tzinfo` 가 있고 없으면 `None`) · `date` · `time` 으로 나눈다. `go-toml/v2` 는 오프셋이 있으면 `time.Time`, 없으면 `LocalDateTime` · `LocalDate` · `LocalTime` 이라는 따로의 타입을 준다. `BurntSushi/toml` 은 넷을 모두 `time.Time` 에 담고 위치의 이름(`datetime-local` 따위)으로만 구분한다. `smol-toml` 은 `Date` 를 이어받은 `TomlDate` 하나다.
- `T` 자리에 빈칸 하나를 써도 되고(RFC 3339 5.6절이 허락한 꼴) 소문자 `t` · `z` 도 네 파서가 받았다(`v-more.sh`).
- ★ **초를 빼는 꼴은 1.1.0 에서 생겼다.** "seconds may be omitted, in which case `:00` will be assumed." `tomllib` 3.12 는 거절했다 — 시각의 정규식이 초를 꼭 요구한다(`_re.py`). 나머지 셋은 받았다.
- **소수점 아래 자릿수**: 1.0.0 은 "Millisecond precision is required.", 1.1.0 은 "Implementations are required to support at least millisecond precision." 이라 적는다. 넘치는 자리는 두 판 모두 "must be truncated, not rounded". `smol-toml` 은 밀리초(3자리), `tomllib` 은 마이크로초(6자리), Go 쪽 둘은 나노초(9자리)까지 남겼다. 같은 글에서 읽은 값이 파서마다 다르다.

### (7) ★ 날짜 시각의 가장자리 — 오프셋 없는 시각이 순간이 되는 자리

```text
===== 명령: bash e7-edges.sh =====
--- i1.toml ---
local = 2026-03-01T09:00:00
offset = 2026-03-01T05:00:00Z
--- the machine's time zone is UTC: seconds since 1970 ---
tomllib    : local.tzinfo = None | local.timestamp() = 1772355600 | offset.timestamp() = 1772341200
tomllib    : local < offset -> TypeError: can't compare offset-naive and offset-aware datetimes
smol-toml  : local.getTime()/1000 = 1772355600 | offset.getTime()/1000 = 1772341200 | local < offset -> false
BurntSushi : local.Unix() = 1772355600 | offset.Unix() = 1772341200 | local.Before(offset) -> false
--- the machine's time zone is Asia/Seoul: seconds since 1970 ---
tomllib    : local.tzinfo = None | local.timestamp() = 1772323200 | offset.timestamp() = 1772341200
tomllib    : local < offset -> TypeError: can't compare offset-naive and offset-aware datetimes
smol-toml  : local.getTime()/1000 = 1772355600 | offset.getTime()/1000 = 1772341200 | local < offset -> false
BurntSushi : local.Unix() = 1772323200 | offset.Unix() = 1772341200 | local.Before(offset) -> true
--- dates and times that do not exist ---
input: a = 2026-02-30\n
tomllib         : ERR TOMLDecodeError: Invalid date or datetime (at line 1, column 5)
smol-toml       : {"a":"<TomlDate 2026-03-02 local date>"}
BurntSushi/toml : ERR toml: line 1 (last key "a"): invalid datetime: "2026-02-30"
go-toml/v2      : ERR toml: impossible date
input: a = 2016-12-31T23:59:60Z\n
tomllib         : ERR TOMLDecodeError: Expected newline or end of document after a statement (at line 1, column 15)
smol-toml       : ERR Error: Invalid TOML document: invalid date
BurntSushi/toml : ERR toml: line 1 (last key "a"): invalid datetime: "2016-12-31T23:59:60Z"
go-toml/v2      : ERR toml: seconds cannot be greater than 59
(exit 0)
```

- 오프셋 없는 날짜 시각은 순간이 아니다. 명세: "It cannot be converted to an instant in time without additional information. Conversion to an instant, if required, is implementation-specific." — 바꾸는 법을 구현에 맡겼다.
- ★ **`BurntSushi/toml` 은 읽는 그 자리에서 컴퓨터의 시간대를 붙인다.** `decode.go`: "Local datetimes are parsed in the local timezone." 같은 파일의 `local` 이 UTC 인 컴퓨터에서는 `offset` 보다 뒤였고 서울 시간대의 컴퓨터에서는 **앞**이었다. 비교의 참 · 거짓이 돌린 곳에 따라 뒤집혔고 오류는 없다.
- 붙이는 것은 **프로그램이 뜬 때의 오프셋**이다(`internal/tz.go` — "These defaults to current local timezone offset of the computer"). 뉴욕 시간대에서 1월에 돌리니 7월의 시각에도 `-05:00` 이 붙었다(`v-more.sh`) — 서머타임을 따지지 않는다.
- `go-toml/v2` 는 받는 칸의 타입으로 가른다. `LocalDateTime` 칸이면 순간으로 바꾸지 않고, `time.Time` 칸이면 컴퓨터의 시간대를 붙인다("its value is represented in time.Local timezone" — 돌린 것은 `v-more.sh`).
- `tomllib` 의 값은 `tzinfo` 가 없는 `datetime` 이다. 오프셋 있는 값과 **견주면 `TypeError`** 이고, `timestamp()` 를 부르면 파이썬이 컴퓨터의 시간대로 셈한다. `smol-toml` 의 `TomlDate` 는 컴퓨터의 시간대와 상관없이 **UTC 로 본 것과 같은 수**를 냈다 — 오프셋이 없으면 글자 뒤에 `Z` 를 붙여 `Date` 를 만든다(`date.ts`).
- ★ **없는 날짜.** `2026-02-30` 을 세 파서는 거절했고 `smol-toml` 은 **3월 2일로 읽었다.** README 가 적어 둔 동작이다: "It gracefully accepts certain invalid inputs, such as "the 30th of February", converting it to the 2nd (or 1st) of March."
- 윤초 `23:59:60` 은 명세의 문법(ABNF 의 `time-second` 주석 "00-58, 00-59, 00-60 based on leap second rules")에 들지만 네 파서가 모두 거절했다(이 PC의 관찰). 쌍점 없는 오프셋 `+0900` 도 넷이 거절했다(`v-more.sh`).
- 그러니 **순간을 뜻하는 값에는 오프셋을 적는다.** 오프셋 없는 꼴은 "매일 이 시각" · "이 날"처럼 순간이 아닌 것에만 쓴다.

### (8) 쓰는 쪽 — 다시 쓰면 주석과 꼴이 사라진다

```text
===== 명령: bash e8-writers.sh =====
--- w1.toml ---
# service settings
title = "app"
started = 2026-03-01T09:00:00   # local time of the site
owner.name = "kim"
[server]
port = 8080
limits = { cpu = 2, mem = 512 }

--- read and written back: smol-toml parse -> stringify ---
title = "app"
started = 2026-03-01T09:00:00.000
[owner]
name = "kim"
[server]
port = 8080
[server.limits]
cpu = 2
mem = 512
--- read and written back: BurntSushi/toml Decode -> Encode, first line only ---
TZ=UTC : started = 2026-03-01T09:00:00
TZ=Asia/Seoul : started = 2026-03-01T00:00:00
(exit 0)
```

- ★ **읽었다가 다시 쓰면 주석이 사라진다.** 주석은 값이 아니다. 파서가 돌려준 값에 없으니 쓴 글에도 없다.
- **적은 꼴도 남지 않는다.** 점 찍은 키 `owner.name` 과 인라인 표 `limits` 가 머리 달린 표(`[owner]` · `[server.limits]`)로 바뀌었고, 시각에는 `.000` 이 붙었다. 어떤 꼴로 적었는가를 값은 기억하지 않는다.
- ★ **`BurntSushi/toml` 1.6.0 은 오프셋 없는 날짜 시각을 다시 쓸 때 시각을 옮겼다.** 서울 시간대에서 `09:00:00` 을 읽어 그대로 쓰니 `00:00:00` 이 됐다. 읽을 때 컴퓨터의 오프셋을 붙이고((7)절) 쓸 때 UTC 로 바꿔 찍는다(`encode.go` — `v.In(time.UTC).Format(format)`). UTC 인 컴퓨터에서는 같았다.
- `tomllib` 은 쓰지 않는다. 문서: "This module does not support writing TOML." 꼴을 지키며 고쳐 쓰려면 그런 라이브러리를 쓰라고 같은 문서가 가리킨다(TOML Kit — "a style-preserving TOML library with both read and write capability").
- **JSON 에는 날짜 시각 타입이 없다.** `tomllib` 이 준 값을 `json.dumps` 에 그대로 주면 `TypeError` 다(`v-more.sh`). 문자열로 바꿔 넘기면 네 타입의 구분이 사라진다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `[a.b]` | 표 `a.b` 를 정의한다. 다음 머리까지의 키가 이 표의 것이다. 한 번만 | 표준(Table 절) |
| `a.b.c = 1` | 지금 표 아래에 `a` 와 `a.b` 를 만들고 `c` 를 넣는다. 그 표들은 이 자리에서만 채운다 | 표준(Keys · Table 절) |
| `k = { x = 1, y = 2 }` | 닫힌 표. 바깥에서 더하지 못한다. 여러 줄과 끝 쉼표는 1.1.0 부터 | 표준(Inline Table 절) |
| `[[a]]` | 배열 `a` 에 표 하나를 더한다. `[a.b]` 는 가장 최근 요소의 아랫 표다 | 표준(Array of Tables 절) |
| `2026-03-01T09:00:00+09:00` · `…Z` | 오프셋 날짜 시각 — 순간 | 표준(RFC 3339 의 꼴) |
| `2026-03-01T09:00:00` · `2026-03-01` · `09:00:00` | 오프셋 없는 날짜 시각 · 날짜 · 시각 — 순간이 아니다 | 표준. 순간으로 바꾸는 법은 구현 |
| `2026-03-01 09:00` · `"2026-03-01"` | `T` 자리의 빈칸은 1.0.0 에도 있고(0.5.0 에서 들어왔다), 초 없는 꼴은 1.1.0 부터 · 따옴표를 치면 문자열 | 표준 |

## 어디서 틀리나

### 1. ★ 머리 뒤에 적은 키를 위쪽 표의 것으로 여긴다

- 머리 뒤의 키는 다음 머리까지 그 표의 것이다((1)절). 뿌리의 키를 파일 끝에 보태면 마지막 표에 들어가고, 배열 요소의 키를 아랫 표의 머리 뒤에 적으면 아랫 표에 들어간다((5)절). 오류가 없다.
- 뿌리의 키는 첫 머리 앞에, 요소의 키는 `[[이름]]` 바로 아래에 적는다.

### 2. ★ 오프셋 없는 시각을 순간처럼 쓴다

- `2026-03-01T09:00:00` 은 어느 곳의 9시인지 말하지 않는다. `BurntSushi/toml` 은 컴퓨터의 시간대를 붙여 순간으로 만들고((7)절) 다시 쓸 때 시각을 옮긴다((8)절). 서버와 노트북에서 다른 값이 된다.
- 배포 시각 · 만료 시각처럼 순간을 뜻하면 오프셋을 적는다.

### 3. 한 표를 두 군데서 채운다 · 새 판의 꼴을 옛 파서에 준다

- 점 찍은 키로 만든 표를 머리로 다시 열거나 인라인 표에 바깥에서 보태면 명세로는 오류인데 `BurntSushi/toml` 은 받는 꼴이 있고, 값 하나를 말없이 버리는 꼴도 있다((3) · (4)절). 그 파서로만 돌려 본 파일은 다른 파서에서 거절된다.
- 여러 줄 인라인 표 · 끝 쉼표 · 초 없는 시각은 1.1.0 의 꼴이다. `tomllib` 3.12 처럼 1.0.0 을 읽는 파서는 거절한다((4) · (6)절).

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 머리 뒤의 키는 다음 머리까지 그 표의 것이다 · 들여쓰기는 뜻이 없다 · 윗 표의 머리는 없어도 된다 | **표준 보장** | TOML 1.0.0 · 1.1.0 Table 절 |
| 키와 표는 한 번만 정의한다 · 맨 키와 따옴표 키는 같다 | **표준 보장** | Keys · Table 절 |
| 점 찍은 키로 만든 표는 그 자리에서만 채운다 · 인라인 표는 닫혀 있다 · 값으로 적은 배열에 `[[ ]]` 로 더하지 못한다 | **표준 보장** | Table · Inline Table · Array of Tables 절 |
| 인라인 표의 여러 줄과 끝 쉼표 · 초 없는 시각 | **표준 보장(1.1.0 부터)** | 1.1.0 의 본문과 변경 기록 |
| 오프셋 없는 날짜 시각을 순간으로 바꾸는 법은 구현이 정한다 · 밀리초까지는 지켜야 하고 넘치면 버린다 | **표준 보장** | Local Date-Time · Offset Date-Time 절 |
| 1.0.0 을 읽는다 · 초를 꼭 요구한다 · 마이크로초까지 남긴다 · 쓰지 않는다 | **구현(`tomllib` 3.12.3)** | 파이썬 문서 · `_re.py` |
| 오프셋 없는 값에 뜬 때의 컴퓨터 오프셋을 붙인다 · 쓸 때 UTC 로 바꿔 찍는다 · 점 찍은 키의 앞 조각을 머리 없는 윗 표처럼 다뤄 다시 정의하는 것을 한 번 받아 준다(점 찍은 키 하나 뒤의 머리 · 인라인 표 바깥의 키) | **구현(`BurntSushi/toml` 1.6.0)** | `decode.go` 의 주석 · `internal/tz.go` · `encode.go` · `parse.go` |
| 오프셋 없는 값을 따로의 타입으로 준다 · `time.Time` 칸에는 컴퓨터의 시간대를 붙인다 | **구현(`go-toml/v2` 2.4.3)** | README · `unmarshaler.go` 의 주석 |
| 없는 날짜를 다음 달로 넘겨 받는다 · 밀리초까지 남긴다 · 오프셋 없는 값을 UTC 처럼 센다 | **구현(`smol-toml` 1.9.1)** | README · `date.ts` |
| 네 파서가 윤초를 거절한다 | **이 PC의 관찰** | (7)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 키가 여럿인 표 | 머리 `[이름]` | 한 번만 열고 그 아래에서 다 채운다 |
| 키 한둘짜리 작은 표 | 점 찍은 키나 한 줄 인라인 표 | 그 표를 다른 곳에서 다시 열지 않는다 |
| 같은 꼴의 항목 여럿 | `[[이름]]` | 요소의 키를 아랫 표의 머리보다 앞에 적는다 |
| 읽을 파서의 판을 모른다 | 1.0.0 의 꼴만(한 줄 인라인 표 · 초까지 적은 시각) | 1.1.0 의 꼴은 옛 파서가 거절한다 |
| 순간을 뜻하는 값 | 오프셋을 적은 날짜 시각 | 오프셋 없는 값은 파서와 컴퓨터에 따라 다른 순간이 된다 |
| "매일 9시" · "이 날" | 시각 · 날짜 | 순간이 아님을 타입이 말해 준다 |
| 프로그램이 파일을 고쳐 쓴다 | 꼴을 지키는 라이브러리, 또는 주석을 잃어도 되는 파일만 | 다시 쓰면 주석과 적은 꼴이 사라진다 |

## 핵심 문장

- 머리 뒤의 키는 다음 머리까지 그 표의 것이고, 들여쓰기는 뜻이 없다.
- 키도 표도 한 번만 정의한다. 중복은 명세가 정한 오류이고, 같은 키 · 같은 머리를 되풀이한 글은 네 파서가 모두 거절했다.
- 점 찍은 키로 만든 표와 인라인 표는 그 자리에서만 채운다. `BurntSushi/toml` 은 이것을 다 검사하지 않고, 값을 말없이 버리는 꼴도 있다.
- `[[이름]]` 은 요소를 더하고, 그 이름을 지나는 머리는 가장 최근 요소를 가리킨다.
- 여러 줄 인라인 표 · 끝 쉼표 · 초 없는 시각은 1.1.0 의 꼴이라 1.0.0 파서가 거절한다.
- 날짜 시각은 따옴표 없이 적는 타입이고 글자의 꼴이 넷 가운데 하나를 정한다. 따옴표를 치면 문자열이다.
- 오프셋 없는 날짜 시각은 순간이 아니다. 순간으로 바꾸는 법은 구현마다 다르고 컴퓨터의 시간대가 끼어든다.
- 다시 쓰면 주석과 적은 꼴이 사라진다.

## 관련 자료

- [`../README.md`](../README.md) — 설정 형식 주제 목록(이 주제는 04번)
- [`01-json-grammar-numbers-and-duplicates`](../01-json-grammar-numbers-and-duplicates/2-summary.md) — 중복 키를 JSON 의 파서가 다루는 법
- [`02-yaml-scalars-and-implicit-typing`](../02-yaml-scalars-and-implicit-typing/2-summary.md) — 따옴표 없는 날짜를 YAML 의 파서가 짐작하는 자리
- [`03-yaml-anchors-merge-and-multi-document`](../03-yaml-anchors-merge-and-multi-document/2-summary.md) — 읽었다가 다시 쓰면 구조가 사라지는 같은 꼴
- [`rust/syntax/46-crates-cargo-toml-features-and-workspaces`](../../rust/syntax/46-crates-cargo-toml-features-and-workspaces/2-summary.md) — `Cargo.toml` 의 표에 무엇을 적는가(여기는 그 글자의 문법)
- [`domain-modeling/13-instant-vs-local-time-and-tz-rules`](../../../cs/domain-modeling/13-instant-vs-local-time-and-tz-rules/2-summary.md) — 순간과 현지 시각(local date-time — 여기서 「오프셋 없는 날짜 시각」) 가운데 무엇을 원본으로 둘지. 미래의 현지 일정은 오프셋만으로 모자라 시간대 ID 가 더 든다
- [TOML 1.0.0](https://toml.io/en/v1.0.0) · [TOML 1.1.0](https://toml.io/en/v1.1.0) · [변경 기록](https://github.com/toml-lang/toml/blob/main/CHANGELOG.md) · [1.1.0 의 ABNF](https://github.com/toml-lang/toml/blob/1.1.0/toml.abnf) · [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339)(4.3 · 5.6절) · [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557)(2절 — RFC 3339 4.3절을 고쳤다)
- 파이썬 [`tomllib` 문서(3.12)](https://docs.python.org/3.12/library/tomllib.html) · [개발 갈래의 문서](https://docs.python.org/3.15/library/tomllib.html) · 소스 [`_re.py`](https://github.com/python/cpython/blob/v3.12.3/Lib/tomllib/_re.py) · [`_parser.py`](https://github.com/python/cpython/blob/v3.12.3/Lib/tomllib/_parser.py) · [PEP 680](https://peps.python.org/pep-0680/)
- `BurntSushi/toml` 1.6.0 [README](https://github.com/BurntSushi/toml/blob/v1.6.0/README.md) · [`decode.go`](https://github.com/BurntSushi/toml/blob/v1.6.0/decode.go) · [`parse.go`](https://github.com/BurntSushi/toml/blob/v1.6.0/parse.go) · [`encode.go`](https://github.com/BurntSushi/toml/blob/v1.6.0/encode.go) · [`internal/tz.go`](https://github.com/BurntSushi/toml/blob/v1.6.0/internal/tz.go)
- `go-toml/v2` 2.4.3 [README](https://github.com/pelletier/go-toml/blob/v2.4.3/README.md) · [`unmarshaler.go`](https://github.com/pelletier/go-toml/blob/v2.4.3/unmarshaler.go) · `smol-toml` 1.9.1 [README](https://github.com/squirrelchat/smol-toml/blob/v1.9.1/README.md) · [`date.ts`](https://github.com/squirrelchat/smol-toml/blob/v1.9.1/src/date.ts)

## 용어 풀이

- **표 머리(table header)** — 대괄호 안에 표의 이름만 적은 줄(`[server]`). 다음 머리까지가 그 표다.
- **뿌리 표(root table)** — 첫 머리 앞의 키들이 들어가는 이름 없는 표.
- **점 찍은 키(dotted key)** — 조각을 점으로 이은 키(`a.b.c`). 앞 조각들이 표가 된다.
- **인라인 표(inline table)** — 중괄호 안에 적어 값의 자리에 두는 표.
- **표의 배열(array of tables)** — `[[이름]]` 머리로 요소를 하나씩 더하는, 표를 담은 배열.

## 더 들어가면

- **RFC 3339 의 `-00:00`.** RFC 3339(2002)는 이것을 "UTC 로는 알지만 현지 오프셋을 모른다"는 뜻으로 두고 `Z` · `+00:00` 과 갈랐다(4.3절). RFC 9557(2024)이 그 절을 고쳐 지금은 `Z` 가 그 뜻이고, `+00:00` 만 다른 뜻으로 남았다(2.2절). `smol-toml` 은 `-00:00` 을 글자 그대로 지녔고 나머지 셋은 UTC 로 읽었다(`v-more.sh`). TOML 의 명세에는 이 구분에 대한 말이 없다.
- **null 이 없다.** TOML 의 값 타입 목록에 null 이 없다. `smol-toml` 의 `stringify` 는 값이 null 인 키를 빼고 썼고 배열 안의 null 은 거절했다(`v-more.sh`).
- **표의 배열은 붙어 있지 않아도 된다.** `[[srv]]` 사이에 다른 머리가 끼어도 네 파서가 한 배열로 읽었다(`v-more.sh`). 명세의 다음 판을 위한 변경 기록에 이것을 밝히는 줄이 들어가 있다("arrays of tables do not need to be grouped together").

## 실행 환경

**기준 소스** — TOML 1.0.0 · 1.1.0 의 명세와 ABNF · 변경 기록, RFC 3339 · 9557. 구현은 파이썬 3.12.3 의 `tomllib` 문서와 `_re.py` · `_parser.py`(개발 갈래의 문서와 PEP 680 도 보았다), `BurntSushi/toml` 1.6.0 의 README · `decode.go` · `parse.go` · `encode.go` · `internal/tz.go`, `go-toml/v2` 2.4.3 의 README · `unmarshaler.go` · `localtime.go`, `smol-toml` 1.9.1 의 README · `date.ts`.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2027-01-02 에 실제로 돌려 받은 것이고 고친 글자가 없다(e8 의 다시 쓴 글에서는 빈 줄만 뺐다). 출력을 싣지 않은 확인(`v-more.sh`)도 같은 날 돌렸다. 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ` 만 주었다. `TZ` 는 (7) · (8)절에 적은 자리만 `Asia/Seoul` 이고 나머지는 `UTC` 다.\
**판** — Rust 의 `toml` 크레이트(Cargo 가 쓴다), 파이썬의 `tomli` · `tomlkit` · 3.15 의 `tomllib`, npm 의 `@iarna/toml`, 자바 · 루비의 파서, `smol-toml` 의 Temporal 모드는 돌리지 않았다. "받는다 · 거절한다"는 여기 적은 판과 기본 옵션의 것이다.
