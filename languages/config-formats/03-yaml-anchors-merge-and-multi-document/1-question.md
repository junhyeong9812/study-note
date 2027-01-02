# config-formats/03 — YAML 의 앵커 · 병합 · 여러 문서 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 글자는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) 아래 YAML 파일을 읽는다. `&main` · `*main` · `&t` · `*t` 는 각각 무엇을 하는가? 이 파일을 JSON 으로 바꾸면 어떤 값이 되고, `main` 과 `t` 라는 이름은 그 값의 어디에 남는가? 파이썬에서 PyYAML 의 `safe_load` 로 읽은 뒤 `data["replica"]["port"]` 를 다른 값으로 바꾸면 `data["db"]["port"]` 는 어떻게 되는가? 같은 일을 Go 의 `gopkg.in/yaml.v3` 로 읽은 맵에 하면 어떻게 되는가? 두 결과가 다른 까닭을 "별칭은 무엇인가"에 대한 명세의 말과 각 파서가 값을 만드는 법으로 설명하라.

```text
db: &main
  host: db.example
  port: 5432
replica: *main
timeout: &t 30
retry: *t
```

2. (경계) ★ 아래 여섯 글을 하나씩 파일에 담아 PyYAML(`safe_load`) · js-yaml(`load`) · go-yaml v3(`Unmarshal`) · `sigs.k8s.io/yaml`(JSON 으로 바꾸기)에 준다. 글마다 「읽힌다 — 값은 무엇이다」 또는 「거절된다」로 가리고, 네 파서가 갈리는 글이 있으면 어느 파서가 어떻게 다른지 말하라. 명세의 글대로라면 ② 는 받아야 하는가, 거절해야 하는가? ③ 에서 `w` 는 항목이 몇 개인 목록인가? ④ 처럼 "가리킨 것에 키 하나를 더하기"를 하려면 무엇을 써야 하는가? ⑤ 와 ⑥ 은 글자 하나가 다르다 — 그 차이가 결과를 가르는 까닭은 무엇인가?

```text
# ① (이런 줄은 번호표다 — 글에 들지 않는다)
x: *v
v: &v 1
# ②
x: &v 1
w: &v 2
z: *v
# ③
x: &v [a, b]
w: [*v, c]
# ④
x: &v {k: 1}
w: *v
  more: 2
# ⑤
x: &v name
*v: 1
# ⑥
x: &v name
*v : 1
```

3. (왜) ★ 아래 파일을 PyYAML 의 `safe_load` 로 읽는다. `api` 와 `worker` 는 각각 어떤 매핑이 되는가? `api` 의 `user` 가 그 값인 까닭과 `worker` 의 `restart` 가 그 값인 까닭을 병합 키를 정한 문서의 문장으로 설명하라. `<<` 는 YAML 1.2.2 명세의 어느 절에 정해져 있는가 — 없다면 어디에 있고, 그 문서는 이것을 쓰는 일을 의무라고 하는가? 같은 파일을 js-yaml 에 `CORE_SCHEMA` 를 주고 읽으면 `api` 는 무엇이 되는가, 오류가 나는가? `api` 의 키를 `"<<": *common` 처럼 따옴표로 적으면 어떻게 되는가? 읽은 값에 `common` 과 `fast` 라는 키는 남는가, 그것이 문제가 되는 도구는 어떤 도구이고 Compose 명세는 그 자리를 어떻게 마련했는가?

```text
common: &common
  restart: always
  user: app
fast: &fast
  restart: never
  nice: 5
api:
  <<: *common
  user: root
worker:
  <<: [*fast, *common]
```

4. (예측) ★ 아래 파일을 PyYAML(`safe_load`) · js-yaml(`load`) · go-yaml v3(`Unmarshal`) · `sigs.k8s.io/yaml`(JSON 으로 바꾸기)에 준다. `one` 의 `limits` 와 `args` 는 무엇이 되는가 — `cpu` 와 `--verbose` 는 남는가? `three` 의 `owner` 는 무엇이 되는가, 이렇게 적어 키를 없앨 수 있는가? `two` 의 `owner` 는 네 파서에서 같은 값인가? 다르다면 어느 파서가 무엇을 내고, 그 파서는 `<<` 를 언제 합치기에 그런가? 이 파일을 쓴 사람이 지켰어야 할 규칙을 한 문장으로 말하라.

```text
base: &base
  limits: {cpu: 1, mem: 512}
  args: [--verbose]
  owner: team-a
one:
  <<: *base
  limits: {mem: 1024}
  args: [--port=80]
two:
  owner: team-b
  <<: *base
three:
  <<: *base
  owner:
```

5. (경계) ★ 아래 (가)를 문서를 끝까지 읽는 함수(PyYAML `safe_load_all` · js-yaml `loadAll` · go-yaml v3 의 `Decoder`)로 읽는다. 문서는 몇 개이고 각각의 값은 무엇인가? 첫 줄의 주석은 문서인가? 내용 없이 표시 줄만 있는 자리는 문서인가 — 명세의 문장으로 설명하고, 그런 자리가 실제로 어떻게 생기며 읽는 프로그램은 무엇을 해야 하는지 말하라. (나)와 (다)는 셸 스크립트를 `|` 블록에 담은 것이다 — 각각 문서가 몇 개이고 값은 무엇인가? (다)를 읽을 때 오류가 나는가?

(가)

```text
# tools
---
name: a
---
---
name: b
...
---
```

(나)

```text
script: |
  echo a
  ---
  echo b
```

(다)

```text
script: |
  echo a
---
  echo b
```

6. (왜) ★ 아래 (가)를 값 하나를 돌려주는 네 함수 — PyYAML `safe_load` · js-yaml `load` · go-yaml v3 `Unmarshal` · `sigs.k8s.io/yaml` 의 `YAMLToJSON` — 에 준다. 함수마다 무엇을 돌려주거나 어떤 오류를 내는가? 오류를 내는 쪽과 내지 않는 쪽 가운데 어느 쪽이 운영에서 더 위험하고 왜 그런가? (나)는 두 파일을 표시 줄 없이 이어 붙인 것이다 — 문서는 몇 개이고 네 함수는 각각 어떻게 다루는가? (다)를 문서를 끝까지 읽는 세 함수(`safe_load_all` · `loadAll` · go-yaml v3 의 `Decoder`)로 읽으면 어떻게 되는가 — 명세대로라면 어떻게 되어야 하는가? `safe_load_all` 로 문서를 하나씩 받아 그때그때 적용하는 프로그램에 셋째 문서가 깨진 글을 주면 무슨 일이 생기는가?

(가)

```text
name: a
---
name: b
```

(나)

```text
name: a
size: 1
name: b
size: 2
```

(다)

```text
first: &f {k: 1}
---
second: *f
```

7. (예측) 아래는 세 층짜리 파일이고 크기는 130바이트다. 맨 아래 층은 `x` 열 개의 목록이고 층마다 아래 층을 열 번 가리킨다. 이 파일의 값을 JSON 으로 풀어 쓰면 크기가 대략 어떻게 되는가? 같은 꼴로 여섯 층(280바이트)을 쌓으면 어떻게 되는가? PyYAML 의 `safe_load` 는 여섯 층짜리를 읽다가 메모리가 부푸는가 — 읽은 뒤 목록 객체는 몇 개쯤 있는가? 그렇다면 부푸는 때는 언제인가? go-yaml v3 와 `sigs.k8s.io/yaml` 은 세 층 · 네 층 · 여섯 층을 각각 어떻게 다루고, 무엇을 세어 그렇게 하는가? 남이 올린 YAML 을 받는 서비스가 "파일은 1MB 까지"라는 상한만 두면 왜 모자란가?

```text
l1: &l1 [x,x,x,x,x,x,x,x,x,x]
l2: &l2 [*l1,*l1,*l1,*l1,*l1,*l1,*l1,*l1,*l1,*l1]
l3: &l3 [*l2,*l2,*l2,*l2,*l2,*l2,*l2,*l2,*l2,*l2]
```

8. (왜) 파이썬 프로그램이 아래 (가)의 `data` 를 `yaml.safe_dump(data, sort_keys=False)` 로 파일에 쓴다. 나온 글에는 `data` 에 없던 글자가 들어 있다 — 어느 키에 무엇이 붙는가? `a` · `b` · `c` 는 모두 같게 적히는가 — PyYAML 은 무엇을 보고 그것을 정하는가? 이것을 끄려면 PyYAML 과 js-yaml 에서 각각 무엇을 하는가? (나)의 파일을 `safe_load` 로 읽어 곧바로 `safe_dump` 로 다시 쓰면 `<<` 와 `&b` 는 남는가? 다시 쓴 글에 새로 붙는 앵커가 있다면 어느 키이고 왜 그 키인가? 이 일은 손으로 쓴 설정 파일을 프로그램으로 고쳐 쓰는 것에 대해 무엇을 말해 주는가?

(가)

```text
limits = {"cpu": 1}
data = {"a": {"limits": limits}, "b": {"limits": limits}, "c": {"limits": {"cpu": 1}}}
```

(나)

```text
base: &b
  resources: {cpu: 1, mem: 512}
  ports: [80, 443]
  labels: {team: a}
svc:
  <<: *b
  resources: {cpu: 2}
  ports: [8080]
```

9. (연결) ★ 운영자가 아래 `conf.yaml` 을 손으로 썼다. 이 파일을 읽는 프로그램은 셋이다 — (가) 파이썬 검사 스크립트(PyYAML `safe_load`), (나) Go 로 쓴 서비스(`gopkg.in/yaml.v3` 의 `Unmarshal`), (다) Go 로 쓴 다른 도구(`sigs.k8s.io/yaml` 의 `YAMLToJSON`). 프로그램마다 무엇을 읽거나 어떤 오류를 내는가? `web` 의 `resources` 와 `env` 는 운영자의 뜻대로 읽히는가 — 아니라면 무엇이 되고 왜 그런가? `job` 의 `image` 는 (나)와 (다)에서 같은가? `cron` 은 어느 프로그램에서 보이는가? 오류 없이 뜻과 다르게 읽히는 자리를 모두 찾아라. 세 프로그램이 같은 값을 읽게 이 파일을 고쳐 쓰려면 무엇을 바꾸는가?

```text
x-defaults: &defaults
  image: app:1.0
  resources: {cpu: 1, mem: 512}
  env: &env [LOG=info]
services:
  web:
    <<: *defaults
    resources: {cpu: 2}
    env: [*env, PORT=8080]
  job:
    image: job:2.0
    <<: *defaults
---
services:
  cron:
    image: cron:1.0
```

## 실행 환경

★ **이 주제의 예측은 「이 글자는 명세의 문법인가 옛 약속인가, 이 파서는 그것을 언제 어떻게 푸는가」다.** 글마다 "별칭이 가리키는 것이 앞에 있는가 · 통째로 들어가는가 · `<<` 가 맨 위의 키만 보는가 · `<<` 가 어느 자리에 적혔는가 · 문서가 몇 개이고 부른 함수가 몇 개를 읽는가"를 먼저 정하고 답한다.

정리 글의 출력은 PyYAML 6.0.1 · js-yaml 4.1.0 · `gopkg.in/yaml.v3` v3.0.1 · `sigs.k8s.io/yaml` v1.6.0(Python 3.12.3 · Node v18.19.1 · Go 1.27.1 · Ubuntu 24.04)에서 기본 옵션으로 돌린 것이다. 파서를 밝히지 않은 질문은 이 넷에서의 답이다. 병합 키를 알아보는가와 문서가 여럿일 때 무엇을 돌려주는가는 파서 · 스키마 · 부른 함수에 따라 다르다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
