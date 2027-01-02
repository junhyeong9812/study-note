# config-formats/04 — TOML 의 표와 날짜 시각 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 글자는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) 아래 TOML 파일을 읽어 JSON 으로 바꾸면 어떤 값이 되는가? `ttl` 과 `enabled` 는 각각 어느 표에 들어가는가 — 글쓴이는 `enabled` 를 파일 전체의 설정으로 적으려 했다. 그 뜻대로 되게 하려면 그 줄을 어디로 옮겨야 하고, 다른 길이 없는 까닭은 무엇인가? `[http.cache]` 와 그 아래 줄의 들여쓰기는 결과에 무슨 일을 하는가? `[http]` 머리를 지우고 `port` 줄도 지우면 `[http.cache]` 는 오류가 되는가?

```text
name = "blog"

[http]
port = 8080

  [http.cache]
  ttl = 60

enabled = true

[log]
level = "info"
```

2. (경계) ★ 아래 다섯 글을 하나씩 파일에 담아 `tomllib` · `smol-toml` · `BurntSushi/toml` · `go-toml/v2` 에 준다. 글마다 「읽힌다 — 값은 무엇이다」 또는 「거절된다」로 가려라. 네 파서가 갈리는 글이 있는가? ② 에서 `[db]` 사이에 다른 표가 끼어 있다는 것은 결과를 바꾸는가? ③ 과 ④ 는 둘 다 `db` 와 `db.pool` 을 적는데 결과가 다르다 — 무엇이 다른가? 같은 키가 두 번 나온 글을 JSON 과 YAML 의 흔한 파서가 다루는 법과 견주면, TOML 에서 달라지는 것은 무엇이고 그 근거는 어느 층에 있는가?

```text
# ① (이런 줄은 번호표다 — 글에 들지 않는다)
port = 80
"port" = 8080
# ②
[db]
host = "a"
[cache]
ttl = 1
[db]
port = 5432
# ③
[db.pool]
max = 5
[db]
host = "a"
# ④
[db]
pool = 5
[db.pool]
max = 5
# ⑤
[db]
[db.pool]
[db.pool.idle]
max = 1
```

3. (왜) ★ 아래 (가)를 `tomllib` 으로 읽으면 어떻게 되는가? 그 결과를 명세의 문장으로 설명하라 — 점 찍은 키 `lint.select` 는 무엇을 만들고, 그렇게 만든 것에 대해 명세는 무엇을 요구하는가? `line = 100` 을 같은 표에 넣는 길 하나를 적어라. (나)는 (가)와 머리가 조금 다르다 — 읽히는가, 읽힌다면 값은 무엇인가? (가)에서 `lint.ignore` 줄을 지워 점 찍은 키가 하나만 남으면 `BurntSushi/toml` 은 어떻게 하는가, 그것은 명세대로인가? (다)의 키는 무엇인가 — 소수 1.5 인가?

(가)

```text
[tool]
lint.select = ["E"]
lint.ignore = []

[tool.lint]
line = 100
```

(나)

```text
[tool]
lint.select = ["E"]

[tool.lint.extra]
line = 100
```

(다)

```text
1.5 = "x"
```

4. (경계) ★ 아래 (가) · (나) · (다)를 하나씩 `tomllib`(파이썬 3.12) · `smol-toml` · `BurntSushi/toml` · `go-toml/v2` 에 준다. 글마다 어느 파서가 받고 어느 파서가 거절하는가? (가)와 (나)에서 파서가 갈리는 까닭은 무엇인가 — 어느 쪽이 틀린 것인가? (다)에서 갈리는 까닭은 (가) · (나)의 까닭과 같은가, 다른가? 명세가 인라인 표를 두고 쓰는 말로 (다)를 설명하고, 네 파서가 모두 같은 값을 읽게 (다)를 고쳐 써라. 어떤 파서가 읽을지 모르는 설정 파일에는 인라인 표를 어떤 꼴로 적어야 하는가?

(가)

```text
dep = { version = "1.0", features = ["a"], }
```

(나)

```text
dep = {
  version = "1.0",
  features = ["a"]
}
```

(다)

```text
dep = { version = "1.0" }
dep.optional = true
```

5. (예측) ★ 아래 (가)를 읽어 JSON 으로 바꾸면 어떤 값이 되는가? `job` 은 요소가 몇 개인 배열인가? `[job.env]` 가 두 번 나오는데 오류가 아닌 까닭은 무엇인가? `timeout = 30` 과 `retries = 2` 는 각각 어디에 들어가는가 — 글쓴이는 둘 다 그 작업(`job` 의 요소)의 설정으로 적으려 했다. 뜻대로 되게 하려면 두 줄을 어디에 적어야 하는가? (나)와 (다)는 읽히는가 — 명세는 각각에 대해 무엇이라 하는가?

(가)

```text
[[job]]
name = "build"
[job.env]
CI = "1"
[[job.step]]
run = "make"
timeout = 30
[[job]]
name = "test"
[[job.step]]
run = "make test"
[job.env]
CI = "2"
retries = 2
```

(나)

```text
[job.env]
CI = "1"
[[job]]
name = "build"
```

(다)

```text
job = []
[[job]]
name = "build"
```

6. (왜) ★ 아래 파일의 `a` ~ `g` 는 TOML 의 어떤 타입인가? 그 타입은 무엇이 정하는가 — 키의 이름인가, 읽는 프로그램인가? `a` ~ `d` 가운데 "어느 한 순간"을 가리키는 것은 어느 것인가? `tomllib` 은 `a` ~ `e` 를 파이썬의 어떤 타입으로 돌려주고, `go-toml/v2` 와 `BurntSushi/toml` 은 `b` 를 각각 무엇에 담는가? `f` 를 파이썬 3.12 의 `tomllib` 에 주면 어떻게 되고 나머지 세 파서에서는 어떻게 되는가 — 까닭은 무엇인가? `g` 의 소수점 아래 아홉 자리는 네 파서에서 각각 몇 자리가 남는가, 명세는 이것에 대해 무엇을 요구하는가?

```text
a = 2026-06-01T12:00:00Z
b = 2026-06-01T12:00:00
c = 2026-06-01
d = 12:00:00
e = "2026-06-01"
f = 2026-06-01 12:00
g = 2026-06-01T12:00:00.987654321+09:00
```

7. (예측) ★ Go 로 쓴 서비스가 아래 파일을 `BurntSushi/toml` 로 읽어 두 값을 `time.Time` 에 담고 `local.Before(offset)` 를 본다. 이 서비스를 시간대가 UTC 인 서버와 시간대가 `Asia/Seoul` 인 노트북에서 돌리면 결과는 각각 무엇인가? 다르다면 까닭을 이 파서가 `local` 에 하는 일로 설명하라. 명세는 `local` 같은 값을 순간으로 바꾸는 일에 대해 무엇이라 하는가? 같은 파일을 `tomllib` 으로 읽어 `local < offset` 을 셈하면 어떻게 되는가? `go-toml/v2` 는 `local` 을 받는 칸의 타입에 따라 어떻게 다르게 하는가? 아래 둘째 글의 `day` 는 네 파서에서 각각 무엇이 되는가? 이 모든 것을 피하려면 첫째 파일을 어떻게 적어야 하는가?

```text
local = 2026-06-01T09:00:00
offset = 2026-06-01T03:00:00Z
```

```text
day = 2026-04-31
```

8. (왜) 프로그램이 아래 파일을 `smol-toml` 의 `parse` 로 읽어 곧바로 `stringify` 로 다시 쓴다. 다시 쓴 글에서 사라지는 것과 꼴이 바뀌는 것을 모두 찾아라 — 주석 둘, `app.name`, `pool`, `opened` 는 각각 어떻게 되는가? 사라지는 까닭은 무엇인가? 같은 파일을 `BurntSushi/toml` 로 읽어 다시 쓰는 프로그램을 시간대가 `Asia/Seoul` 인 컴퓨터에서 돌리면 `opened` 는 무엇으로 적히는가 — 그렇게 되는 까닭을 읽을 때와 쓸 때에 이 파서가 하는 일로 설명하라. 파이썬의 `tomllib` 으로는 이 파일을 다시 쓸 수 있는가? 이 일은 사람이 손으로 쓴 설정 파일을 프로그램이 고쳐 쓰는 것에 대해 무엇을 말해 주는가?

```text
# do not edit by hand
app.name = "shop"   # shown in the title
opened = 2026-06-01T09:00:00
[db]
pool = { min = 1, max = 5 }
```

9. (연결) ★ 운영자가 아래 `release.toml` 을 손으로 썼다. 이 파일을 읽는 프로그램은 셋이다 — (가) 파이썬 3.12 의 검사 스크립트(`tomllib`), (나) Go 로 쓴 배포 서비스(`BurntSushi/toml`. 두 시각을 `time.Time` 으로 받아 "지금이 `start` 와 `end` 사이인가"를 본다), (다) Node 로 쓴 알림 도구(`smol-toml`). 운영자의 뜻은 "서울 시각 6월 1일 새벽 2시부터 4시까지 배포하고, `b.example` 에는 가중치 2 를 준다"였다. 프로그램마다 무엇을 읽거나 어떤 오류를 내는가? (가)가 맨 먼저 걸리는 줄은 어디이고, 그 줄을 고친 뒤에는 어디에서 걸리는가? 오류 없이 읽는 프로그램이 있다면 그 값에서 운영자의 뜻과 다른 자리를 모두 찾아라(`weight` 는 어디에 들어갔는가, `start` 는 UTC 인 서버에서 어느 순간이 되는가, 그때 `start` 는 `end` 보다 앞인가). 세 프로그램이 같은 값을 뜻대로 읽게 이 파일을 고쳐 써라.

```text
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
```

## 실행 환경

★ **이 주제의 예측은 「이 키는 어느 표의 것인가, 이 표는 이미 정의됐는가, 이 시각은 순간인가」다.** 글마다 "가장 가까운 위쪽 머리가 무엇인가 · 그 표를 이미 다른 꼴로 만들었는가 · 그 꼴이 명세의 어느 판의 것인가 · 날짜 시각에 오프셋이 있는가 · 읽는 파서가 오프셋 없는 값을 무엇에 담는가"를 먼저 정하고 답한다.

정리 글의 출력은 파이썬 3.12.3 의 `tomllib` · `smol-toml` 1.9.1 · `BurntSushi/toml` v1.6.0 · `pelletier/go-toml/v2` v2.4.3(Node v18.19.1 · Go 1.27.1 · Ubuntu 24.04)에서 기본 옵션으로 돌린 것이다. 파서를 밝히지 않은 질문은 이 넷에서의 답이다. 파서가 따르는 명세의 판과, 오프셋 없는 날짜 시각을 다루는 법은 파서마다 다르다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
