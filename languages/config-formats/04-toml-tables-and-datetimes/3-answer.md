# config-formats/04 — TOML 의 표와 날짜 시각 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 머리 뒤의 키는 다음 머리까지 그 표의 것이다 — `enabled` 는 `http.cache` 에 들어간다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q1 ---
input: name = "blog"\n\n[http]\nport = 8080\n\n  [http.cache]\n  ttl = 60\n\nenabled = true\n\n[log]\nlevel = "info"\n
all four        : {"http":{"cache":{"enabled":true,"ttl":60},"port":8080},"log":{"level":"info"},"name":"blog"}
```

**왜 그런가**

- 값은 `{"name": "blog", "http": {"port": 8080, "cache": {"ttl": 60, "enabled": true}}, "log": {"level": "info"}}` 다.
- `ttl` 도 `enabled` 도 `http.cache` 에 들어간다. 머리 아래의 키는 다음 머리가 나올 때까지 그 표의 것이다: "Under that, and until the next header or EOF, are the key/values of that table." 빈 줄은 표를 끝내지 않는다.
- `enabled` 를 파일 전체의 설정(뿌리 표의 키)으로 하려면 그 줄을 **첫 머리 `[http]` 보다 앞**으로 옮긴다. 뿌리 표는 문서의 처음부터 첫 머리 앞까지이고 이름이 없어 다시 열 수 없다("it is nameless and cannot be relocated").
- 들여쓰기는 아무 일도 하지 않는다. "Indentation is treated as whitespace and ignored." `[http.cache]` 가 `http` 의 아랫 표인 것은 들여 썼기 때문이 아니라 머리에 점이 있기 때문이다.
- `[http]` 머리와 `port` 줄을 지워도 오류가 아니다. 윗 표의 머리는 없어도 된다 — `[http.cache]` 가 `http` 를 함께 만든다.

### 2. 키도 표도 한 번만 — ① ② ④ 는 넷이 모두 거절하고 ③ ⑤ 는 읽힌다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q2 ---
input: port = 80\n"port" = 8080\n
tomllib         : ERR TOMLDecodeError: Cannot overwrite a value (at line 2, column 14)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 2 (last key "port"): Key 'port' has already been defined.
go-toml/v2      : ERR toml: key port is already defined
input: [db]\nhost = "a"\n[cache]\nttl = 1\n[db]\nport = 5432\n
tomllib         : ERR TOMLDecodeError: Cannot declare ('db',) twice (at line 5, column 4)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 5: Key 'db' has already been defined.
go-toml/v2      : ERR toml: table db already exists
input: [db.pool]\nmax = 5\n[db]\nhost = "a"\n
all four        : {"db":{"host":"a","pool":{"max":5}}}
input: [db]\npool = 5\n[db.pool]\nmax = 5\n
tomllib         : ERR TOMLDecodeError: Cannot overwrite a value (at line 3, column 9)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 3 (last key "db"): Key 'db.pool' has already been defined.
go-toml/v2      : ERR toml: key pool should be a table, not a value
input: [db]\n[db.pool]\n[db.pool.idle]\nmax = 1\n
all four        : {"db":{"pool":{"idle":{"max":1}}}}
```

**왜 그런가**

- ① 거절. 맨 키 `port` 와 따옴표 키 `"port"` 는 같은 키다("bare keys and quoted keys are equivalent"). 같은 키를 두 번 정의했다: "Defining a key multiple times is invalid."
- ② 거절. 표는 한 번만 정의한다: "Like keys, you cannot define a table more than once. Doing so is invalid." 사이에 `[cache]` 가 끼어 있어도 달라지지 않는다 — 머리가 나오는 순간 그 표를 정의하는 것이고 `[db]` 는 이미 정의됐다.
- ③ 읽힌다 — `{"db": {"host": "a", "pool": {"max": 5}}}`. `[db.pool]` 이 `db` 를 머리 없이 만들었고, 그런 윗 표는 나중에 한 번 정의할 수 있다("defining a super-table afterward is ok").
- ④ 거절. `db.pool` 이라는 이름에 이미 값 `5` 가 있다. 값을 표로 바꿀 수 없다.
- ⑤ 읽힌다 — `{"db": {"pool": {"idle": {"max": 1}}}}`. 머리 셋이 서로 다른 표를 하나씩 정의한다. 빈 표도 된다.
- ③ 과 ④ 의 차이: ③ 의 `db` 는 **아직 정의되지 않은** 윗 표였고, ④ 의 `db.pool` 은 **이미 값으로 정의된** 이름이다.
- 네 파서가 갈린 글은 없다. JSON 의 흔한 파서와 YAML 의 몇몇 파서는 같은 키의 마지막 값을 말없이 골랐다(01번). TOML 은 **명세가** 중복을 틀린 문서로 정했고(표준 보장) 이 글들에서는 네 구현이 그대로 거절했다 — 구현의 너그러움에 기대는 자리가 아니다. 점 찍은 키가 끼면 검사에 빈틈이 있는 구현이 있다(정리 글 (3)절).

### 3. 점 찍은 키가 만든 표는 그 자리에서만 채운다 — 머리로 다시 열 수 없고, 아랫 표는 달 수 있다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q3 ---
input: [tool]\nlint.select = ["E"]\nlint.ignore = []\n\n[tool.lint]\nline = 100\n
tomllib         : ERR TOMLDecodeError: Cannot declare ('tool', 'lint') twice (at line 5, column 11)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 5 (last key "tool"): Key 'tool.lint' has already been defined.
go-toml/v2      : ERR toml: table lint already exists as defined by a dotted key
input: [tool]\nlint.select = ["E"]\nlint.ignore = []\nlint.line = 100\n
all four        : {"tool":{"lint":{"ignore":[],"line":100,"select":["E"]}}}
input: [tool]\nlint.select = ["E"]\n\n[tool.lint.extra]\nline = 100\n
all four        : {"tool":{"lint":{"extra":{"line":100},"select":["E"]}}}
input: 1.5 = "x"\n
all four        : {"1":{"5":"x"}}
```

**왜 그런가**

- (가)는 `tomllib` 이 거절한다 — `Cannot declare ('tool', 'lint') twice`. 나머지 셋도 거절했다.
- `lint.select` 는 지금 표 `tool` 아래에 표 `tool.lint` 를 **만들고 정의한다**(1.1.0): "Dotted keys create and define a table for each key part before the last one." 그런 표의 쌍은 한 자리에서 다 적어야 한다(1.1.0): "Any such table must have all its key/value pairs defined under the current `[table]` header, or in the root table if defined before all headers, or in one inline table." 뒤의 `[tool.lint]` 는 이미 정의된 표를 또 정의한다.
- 넣는 길: `[tool]` 아래에 `lint.line = 100` 을 점 찍은 키로 이어 적는다(출력의 둘째 글 — 넷이 같은 값). 또는 점 찍은 키 둘을 지우고 `[tool.lint]` 아래에 셋을 다 적는다.
- (나)는 읽힌다 — `{"tool": {"lint": {"select": ["E"], "extra": {"line": 100}}}}`. `[tool.lint.extra]` 는 `tool.lint` 를 다시 정의하는 것이 아니라 그 아래에 **새 표**를 만든다. "The `[table]` form can, however, be used to define sub-tables within tables defined via dotted keys."
- 점 찍은 키가 하나만 남으면 `BurntSushi/toml` 은 `[tool.lint]` 를 **받아** 두 자리의 키를 합친다(정리 글 (3)절의 `fruit.apple`). 명세대로가 아니다 — 다른 세 파서는 거절한다. 이 파서로만 돌려 본 파일은 다른 파서에서 읽히지 않는다.
- (다)의 키는 소수가 아니다. 맨 키는 숫자로만 지을 수 있고 늘 문자열이며, 점은 키를 나눈다. 값은 `{"1": {"5": "x"}}` 다.

### 4. (가) · (나)는 명세의 판이 가르고, (다)는 검사의 빈틈이 가른다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q4 ---
input: dep = { version = "1.0", features = ["a"], }\n
tomllib         : ERR TOMLDecodeError: Invalid initial character for a key part (at line 1, column 44)
smol-toml       : {"dep":{"features":["a"],"version":"1.0"}}
BurntSushi/toml : {"dep":{"features":["a"],"version":"1.0"}}
go-toml/v2      : {"dep":{"features":["a"],"version":"1.0"}}
input: dep = {\n  version = "1.0",\n  features = ["a"]\n}\n
tomllib         : ERR TOMLDecodeError: Invalid initial character for a key part (at line 1, column 8)
smol-toml       : {"dep":{"features":["a"],"version":"1.0"}}
BurntSushi/toml : {"dep":{"features":["a"],"version":"1.0"}}
go-toml/v2      : {"dep":{"features":["a"],"version":"1.0"}}
input: dep = { version = "1.0" }\ndep.optional = true\n
tomllib         : ERR TOMLDecodeError: Cannot mutate immutable namespace ('dep',) (at line 2, column 20)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : {"dep":{"optional":true,"version":"1.0"}}
go-toml/v2      : ERR toml: key dep is already defined
input: dep = { version = "1.0", optional = true }\n
all four        : {"dep":{"optional":true,"version":"1.0"}}
```

**왜 그런가**

- (가)(끝 쉼표)와 (나)(여러 줄)는 `tomllib` 3.12 만 거절하고 나머지 셋은 받는다.
- 어느 쪽도 틀리지 않았다. **따르는 명세의 판이 다르다.** 1.0.0: "Inline tables are intended to appear on a single line. A terminating comma (also called trailing comma) is not permitted after the last key/value pair in an inline table." 1.1.0 이 이것을 풀었다(변경 기록: "Allow newlines and trailing commas in inline tables"). `tomllib` 3.12 는 1.0.0 을, 나머지 셋은 1.1.0 을 읽는다.
- (다)는 `BurntSushi/toml` 만 받고 나머지 셋이 거절한다. 까닭이 다르다 — 이것은 **두 판 모두에서 틀린 글**이다. "Inline tables are fully self-contained and define all keys and sub-tables within them. Keys and sub-tables cannot be added outside the braces." `BurntSushi/toml` 이 이 검사를 하지 않은 것이다.
- 고쳐 쓰기: 보탤 키를 중괄호 안에 넣는다 — `dep = { version = "1.0", optional = true }`(출력의 넷째 글 — 넷이 같은 값).
- 읽을 파서를 모르면 인라인 표는 **한 줄에, 끝 쉼표 없이, 안에서 다 채워** 적는다. 길어지면 머리 달린 표로 바꾼다.

### 5. `[[job]]` 은 요소를 더하고, 머리 뒤의 키는 그 머리의 표에 들어간다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q5 ---
input: [[job]]\nname = "build"\n[job.env]\nCI = "1"\n[[job.step]]\nrun = "make"\ntimeout = 30\n[[job]]\nname = "test"\n[[job.step]]\nrun = "make test"\n[job.env]\nCI = "2"\nretries = 2\n
all four        : {"job":[{"env":{"CI":"1"},"name":"build","step":[{"run":"make","timeout":30}]},{"env":{"CI":"2","retries":2},"name":"test","step":[{"run":"make test"}]}]}
input: [job.env]\nCI = "1"\n[[job]]\nname = "build"\n
tomllib         : ERR TOMLDecodeError: Cannot overwrite a value (at line 3, column 6)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 3: Key 'job' was already created and cannot be used as an array.
go-toml/v2      : ERR toml: key job already exists as a table, but should be an array table
input: job = []\n[[job]]\nname = "build"\n
tomllib         : ERR TOMLDecodeError: Cannot mutate immutable namespace ('job',) (at line 2, column 6)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : ERR toml: line 2: Key 'job' was already created and cannot be used as an array.
go-toml/v2      : ERR toml: key job already exists as a value, but should be an array table
```

**왜 그런가**

- `job` 은 요소가 둘인 배열이다. `[[job]]` 이 나올 때마다 표 하나가 더해진다: "each subsequent instance creates and defines a new table element in that array."
- `[job.env]` 가 두 번 나와도 같은 표가 아니다. "Any reference to an array of tables points to the most recently defined table element of the array." 첫째는 `job[0].env`, 둘째는 `job[1].env` 다.
- `timeout = 30` 은 `job[0].step[0]` 에 들어갔다. 가장 가까운 위쪽 머리가 `[[job.step]]` 이다.
- `retries = 2` 는 `job[1].env` 에 들어갔다. 가장 가까운 위쪽 머리가 `[job.env]` 다. 환경 변수의 표에 `retries` 라는 키가 생겼고 오류는 없다.
- 뜻대로 하려면 두 줄을 저마다의 `[[job]]` **바로 아래**, `name` 옆에 적는다 — 아랫 표의 머리(`[job.env]` · `[[job.step]]`)보다 앞이다.
- (나) 거절. `[job.env]` 가 먼저 나와 `job` 을 보통 표로 만들었다. 요소가 생기기 전에 그 아랫 표를 적을 수 없다: "If the parent of a table or array of tables is an array element, that element must already have been defined before the child can be defined."
- (다) 거절. "Attempting to append to a statically defined array, even if that array is empty, must produce an error at parse time."

### 6. 글자의 꼴이 타입을 정한다 — 넷 가운데 순간은 오프셋이 있는 것 하나다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q6 ---
input: a = 2026-06-01T12:00:00Z\nb = 2026-06-01T12:00:00\nc = 2026-06-01\nd = 12:00:00\ne = "2026-06-01"\n
tomllib         : {"a":"<datetime 2026-06-01T12:00:00+00:00 aware>","b":"<datetime 2026-06-01T12:00:00 naive>","c":"<date 2026-06-01>","d":"<time 12:00:00>","e":"2026-06-01"}
smol-toml       : {"a":"<TomlDate 2026-06-01T12:00:00.000Z offset date-time>","b":"<TomlDate 2026-06-01T12:00:00.000 local date-time>","c":"<TomlDate 2026-06-01 local date>","d":"<TomlDate 12:00:00.000 local time>","e":"2026-06-01"}
BurntSushi/toml : {"a":"<time.Time 2026-06-01T12:00:00Z loc=UTC>","b":"<time.Time 2026-06-01T12:00:00Z loc=datetime-local>","c":"<time.Time 2026-06-01T00:00:00Z loc=date-local>","d":"<time.Time 0000-01-01T12:00:00Z loc=time-local>","e":"2026-06-01"}
go-toml/v2      : {"a":"<time.Time 2026-06-01T12:00:00Z loc=UTC>","b":"<LocalDateTime 2026-06-01T12:00:00>","c":"<LocalDate 2026-06-01>","d":"<LocalTime 12:00:00>","e":"2026-06-01"}
input: f = 2026-06-01 12:00\n
tomllib         : ERR TOMLDecodeError: Expected newline or end of document after a statement (at line 1, column 16)
smol-toml       : {"f":"<TomlDate 2026-06-01T12:00:00.000 local date-time>"}
BurntSushi/toml : {"f":"<time.Time 2026-06-01T12:00:00Z loc=datetime-local>"}
go-toml/v2      : {"f":"<LocalDateTime 2026-06-01T12:00:00>"}
input: g = 2026-06-01T12:00:00.987654321+09:00\n
tomllib         : {"g":"<datetime 2026-06-01T12:00:00.987654+09:00 aware>"}
smol-toml       : {"g":"<TomlDate 2026-06-01T12:00:00.987+09:00 offset date-time>"}
BurntSushi/toml : {"g":"<time.Time 2026-06-01T12:00:00.987654321+09:00 loc=>"}
go-toml/v2      : {"g":"<time.Time 2026-06-01T12:00:00.987654321+09:00 loc=>"}
```

**왜 그런가**

- `a` 오프셋 날짜 시각 · `b` 오프셋 없는 날짜 시각 · `c` 날짜 · `d` 시각 · `e` 문자열 · `f` 오프셋 없는 날짜 시각(초 없이, `T` 자리에 빈칸) · `g` 오프셋 날짜 시각.
- 타입은 **값의 글자 꼴**이 정한다. 키의 이름도 읽는 프로그램도 아니다. 따옴표가 있으면 문자열이고(`e`), 없으면 꼴에 따라 넷 가운데 하나다.
- 순간을 가리키는 것은 `a` 뿐이다("To unambiguously represent a specific instant in time"). `b` 는 어느 곳의 12시인지 모르고, `c` 는 하루 전체, `d` 는 날이 없는 시각이다.
- `tomllib`: `a` 는 `tzinfo` 가 있는 `datetime`, `b` 는 `tzinfo` 가 `None` 인 `datetime`, `c` 는 `date`, `d` 는 `time`, `e` 는 `str`.
- `b` 를 `go-toml/v2` 는 `LocalDateTime` 이라는 따로의 타입에, `BurntSushi/toml` 은 `time.Time` 에 담는다(위치의 이름이 `datetime-local`).
- `f` 는 `tomllib` 3.12 가 거절하고 나머지 셋이 `12:00:00` 으로 읽는다. 초를 빼는 꼴은 1.1.0 에서 생겼다: "seconds may be omitted, in which case `:00` will be assumed." `tomllib` 3.12 의 정규식은 초를 꼭 요구한다. `T` 자리의 빈칸은 1.0.0 에도 있는 꼴이라 까닭이 아니다.
- `g`: `tomllib` 은 6자리(`.987654`), `smol-toml` 은 3자리(`.987`), Go 쪽 둘은 9자리를 남겼다. 명세는 밀리초까지를 요구하고(1.1.0: "Implementations are required to support at least millisecond precision.") 넘치는 자리는 반올림이 아니라 버리라고 한다("must be truncated, not rounded"). 셋 다 명세 안이다 — `.9876…` 이 `.988` 이 아니라 `.987` 이 됐다.

### 7. 오프셋 없는 시각에 컴퓨터의 시간대가 끼어든다 — 같은 파일의 비교가 뒤집힌다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q7 ---
local = 2026-06-01T09:00:00
offset = 2026-06-01T03:00:00Z
the machine's time zone is UTC
tomllib    : local.tzinfo = None | local.timestamp() = 1780304400 | offset.timestamp() = 1780282800
tomllib    : local < offset -> TypeError: can't compare offset-naive and offset-aware datetimes
smol-toml  : local.getTime()/1000 = 1780304400 | offset.getTime()/1000 = 1780282800 | local < offset -> false
BurntSushi : local.Unix() = 1780304400 | offset.Unix() = 1780282800 | local.Before(offset) -> false
go-toml/v2 : into time.Time fields: local.Unix() = 1780304400 loc = UTC | offset.Unix() = 1780282800
go-toml/v2 : into LocalDateTime field: 2026-06-01T09:00:00 | AsTime(time.UTC).Unix() = 1780304400
the machine's time zone is Asia/Seoul
tomllib    : local.tzinfo = None | local.timestamp() = 1780272000 | offset.timestamp() = 1780282800
tomllib    : local < offset -> TypeError: can't compare offset-naive and offset-aware datetimes
smol-toml  : local.getTime()/1000 = 1780304400 | offset.getTime()/1000 = 1780282800 | local < offset -> false
BurntSushi : local.Unix() = 1780272000 | offset.Unix() = 1780282800 | local.Before(offset) -> true
go-toml/v2 : into time.Time fields: local.Unix() = 1780272000 loc = Asia/Seoul | offset.Unix() = 1780282800
go-toml/v2 : into LocalDateTime field: 2026-06-01T09:00:00 | AsTime(time.UTC).Unix() = 1780304400
input: day = 2026-04-31\n
tomllib         : ERR TOMLDecodeError: Invalid date or datetime (at line 1, column 7)
smol-toml       : {"day":"<TomlDate 2026-05-01 local date>"}
BurntSushi/toml : ERR toml: line 1 (last key "day"): invalid datetime: "2026-04-31"
go-toml/v2      : ERR toml: impossible date
```

**왜 그런가**

- UTC 인 서버: `local.Before(offset)` 는 **false**. 서울 시간대의 노트북: **true**. 오류는 없다.
- `BurntSushi/toml` 은 오프셋 없는 값을 읽는 자리에서 컴퓨터의 시간대(프로그램이 뜬 때의 오프셋)를 붙여 `time.Time` 으로 만든다("Local datetimes are parsed in the local timezone."). 서버에서 `local` 은 09:00 UTC 라서 03:00 UTC 인 `offset` 보다 뒤이고, 노트북에서는 09:00+09:00 = 00:00 UTC 라서 앞이다.
- 명세는 이 변환을 정하지 않았다: "It cannot be converted to an instant in time without additional information. Conversion to an instant, if required, is implementation-specific."
- `tomllib`: `local` 은 `tzinfo` 없는 `datetime`, `offset` 은 있는 `datetime` 이라 `local < offset` 은 `TypeError` 다(`can't compare offset-naive and offset-aware datetimes`). 조용히 틀리지 않고 멈춘다.
- `go-toml/v2`: 받는 칸이 `LocalDateTime` 이면 순간으로 바꾸지 않는다(쓰는 쪽이 `AsTime` 에 위치를 주어야 한다). 칸이 `time.Time` 이면 컴퓨터의 시간대를 붙인다 — `BurntSushi/toml` 과 같은 수가 나왔다.
- `day = 2026-04-31`: 4월은 30일까지다. `tomllib` · `BurntSushi/toml` · `go-toml/v2` 는 거절했고 `smol-toml` 은 **5월 1일**로 읽었다(README 가 적어 둔 동작).
- 피하는 법: 순간을 뜻하는 값에는 오프셋을 적는다 — `local = 2026-06-01T09:00:00+09:00`. 그러면 네 파서가 어느 컴퓨터에서든 같은 순간을 읽는다.

### 8. 다시 쓰면 주석과 적은 꼴이 사라진다 — `BurntSushi/toml` 은 시각까지 옮긴다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q8 ---
# do not edit by hand
app.name = "shop"   # shown in the title
opened = 2026-06-01T09:00:00
[db]
pool = { min = 1, max = 5 }
smol-toml parse -> stringify:
opened = 2026-06-01T09:00:00.000
[app]
name = "shop"
[db.pool]
min = 1
max = 5
BurntSushi/toml Decode -> Encode:
TZ=UTC : opened = 2026-06-01T09:00:00
TZ=Asia/Seoul : opened = 2026-06-01T00:00:00
```

**왜 그런가**

- 주석 둘(첫 줄과 `app.name` 뒤)이 모두 사라진다. 주석은 값이 아니라서 `parse` 가 돌려준 값에 없고, `stringify` 는 그 값만 보고 쓴다.
- `app.name` 은 점 찍은 키가 아니라 머리 `[app]` 아래의 `name` 으로, 인라인 표 `pool` 은 머리 `[db.pool]` 아래의 두 줄로 바뀐다. `opened` 에는 `.000` 이 붙는다. 키의 차례도 바뀐다(`opened` 가 맨 앞). 값은 같고 꼴이 다르다 — 어떤 꼴로 적었는가를 값은 기억하지 않는다.
- `BurntSushi/toml` 로 서울 시간대에서 다시 쓰면 `opened = 2026-06-01T00:00:00` 이다 — **9시간 앞당겨졌다.** 읽을 때 컴퓨터의 오프셋(+09:00)을 붙여 09:00+09:00 으로 만들고, 쓸 때 그 값을 UTC 로 바꿔 오프셋 없이 찍는다(`encode.go` — `v.In(time.UTC).Format(format)`). UTC 인 컴퓨터에서는 `09:00:00` 그대로였다.
- `tomllib` 으로는 쓸 수 없다. "This module does not support writing TOML."
- 손으로 쓴 설정 파일을 프로그램이 고쳐 쓰면 주석과 꼴을 잃고, 파서에 따라서는 값까지 달라진다. 고쳐 써야 하면 꼴을 지키는 라이브러리를 쓰거나, 사람이 쓰는 파일과 프로그램이 쓰는 파일을 나눈다.

### 9. 세 프로그램이 세 가지로 읽는다 — 거절 둘, 오류 없이 뜻과 다른 값 하나

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q9 ---
name = "shop"

[release]
window.start = 2026-06-01T02:00

[[release.target]]
host = "a.example"

[release.target.health]
path = "/ok"

[[release.target]]
host = "b.example"

[release.target.health]
path = "/ready"
weight = 2

[release.window]
end = 2026-06-01T04:00:00+09:00
tomllib         : ERR TOMLDecodeError: Expected newline or end of document after a statement (at line 4, column 26)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : {"name":"shop","release":{"target":[{"health":{"path":"/ok"},"host":"a.example"},{"health":{"path":"/ready","weight":2},"host":"b.example"}],"window":{"end":"<time.Time 2026-06-01T04:00:00+09:00 loc=>","start":"<time.Time 2026-06-01T02:00:00Z loc=datetime-local>"}}}
go-toml/v2      : ERR toml: table window already exists as defined by a dotted key
with seconds written (02:00:00):
tomllib         : ERR TOMLDecodeError: Cannot declare ('release', 'window') twice (at line 19, column 16)
smol-toml       : ERR Error: Invalid TOML document: trying to redefine an already defined table or value
BurntSushi/toml : {"name":"shop","release":{"target":[{"health":{"path":"/ok"},"host":"a.example"},{"health":{"path":"/ready","weight":2},"host":"b.example"}],"window":{"end":"<time.Time 2026-06-01T04:00:00+09:00 loc=>","start":"<time.Time 2026-06-01T02:00:00Z loc=datetime-local>"}}}
go-toml/v2      : ERR toml: table window already exists as defined by a dotted key
BurntSushi/toml, start and end of the window as seconds since 1970:
TZ=UTC : BurntSushi : local.Unix() = 1780279200 | offset.Unix() = 1780254000 | local.Before(offset) -> false
TZ=Asia/Seoul : BurntSushi : local.Unix() = 1780246800 | offset.Unix() = 1780254000 | local.Before(offset) -> true
rewritten: seconds and an offset on start, both keys under [release.window], weight above the sub-table:
tomllib         : {"name":"shop","release":{"target":[{"health":{"path":"/ok"},"host":"a.example"},{"health":{"path":"/ready"},"host":"b.example","weight":2}],"window":{"end":"<datetime 2026-06-01T04:00:00+09:00 aware>","start":"<datetime 2026-06-01T02:00:00+09:00 aware>"}}}
smol-toml       : {"name":"shop","release":{"target":[{"health":{"path":"/ok"},"host":"a.example"},{"health":{"path":"/ready"},"host":"b.example","weight":2}],"window":{"end":"<TomlDate 2026-06-01T04:00:00.000+09:00 offset date-time>","start":"<TomlDate 2026-06-01T02:00:00.000+09:00 offset date-time>"}}}
BurntSushi/toml : {"name":"shop","release":{"target":[{"health":{"path":"/ok"},"host":"a.example"},{"health":{"path":"/ready"},"host":"b.example","weight":2}],"window":{"end":"<time.Time 2026-06-01T04:00:00+09:00 loc=>","start":"<time.Time 2026-06-01T02:00:00+09:00 loc=>"}}}
go-toml/v2      : {"name":"shop","release":{"target":[{"health":{"path":"/ok"},"host":"a.example"},{"health":{"path":"/ready"},"host":"b.example","weight":2}],"window":{"end":"<time.Time 2026-06-01T04:00:00+09:00 loc=>","start":"<time.Time 2026-06-01T02:00:00+09:00 loc=>"}}}
```

**왜 그런가**

- **(가) `tomllib` 3.12**: 4번 줄에서 거절한다. `2026-06-01T02:00` 은 초가 없다 — 1.1.0 의 꼴이다. 초를 적어 고치면 이번에는 `[release.window]` 에서 거절한다(`Cannot declare ('release', 'window') twice`). `window.start` 가 이미 `release.window` 를 정의했다.
- **(다) `smol-toml`**: 초 없는 시각은 받지만 `[release.window]` 에서 거절한다. 같은 까닭이다.
- **(나) `BurntSushi/toml`**: 오류 없이 읽는다. 점 찍은 키가 하나일 때 이 파서는 같은 표의 머리를 받는다. 읽은 값에서 뜻과 다른 자리는 셋이다.
- 첫째, `weight = 2` 가 `b.example` 의 요소가 아니라 그 요소의 `health` 표에 들어갔다. 가장 가까운 위쪽 머리가 `[release.target.health]` 다.
- 둘째, `start` 에 오프셋이 없다. UTC 인 서버에서 이 파서는 02:00 UTC 로 만든다 — 서울 시각으로는 오전 11시다. 운영자가 뜻한 순간(서울 02:00 = 전날 17:00 UTC)보다 9시간 늦다.
- 셋째, 그래서 서버에서는 `start`(1780279200)가 `end`(1780254000 — 04:00+09:00 = 전날 19:00 UTC)보다 **뒤**다. "`start` 와 `end` 사이"인 때가 없어 배포 창이 열리지 않는다. 서울 시간대의 노트북에서 돌리면 `start` 가 앞이라 뜻대로 보인다 — 노트북에서 시험한 것이 서버에서 다르게 돈다.
- 고쳐 쓰기(출력의 마지막 글 — 넷이 같은 값): `start` 에 초와 오프셋을 적고(`2026-06-01T02:00:00+09:00`), `start` 와 `end` 를 한 머리 `[release.window]` 아래에 모으고, `weight = 2` 를 `[[release.target]]` 바로 아래(`[release.target.health]` 보다 앞)로 옮긴다.
- 쓴 규칙은 넷이다 — 머리 뒤의 키는 그 머리의 표에 들어간다 · 한 표는 한 군데에서만 채운다 · 1.1.0 의 꼴은 1.0.0 파서가 거절한다 · 순간에는 오프셋을 적는다.
