# config-formats/03 — YAML 의 앵커 · 병합 · 여러 문서 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 갈래는 설정 파일에 쓰는 글 형식의 **문법과 함정**을 다룬다. 03번인 이 주제는 YAML 에서 값을 **다시 쓰는 법**(앵커 · 별칭 · 병합 키)과 **한 파일에 문서를 여럿 담는 법**이다.
앞의 [`02 — YAML 의 스칼라와 암묵적 타입`](../02-yaml-scalars-and-implicit-typing/2-summary.md) 은 값 하나가 어떤 타입이 되는가를 보였다. 거기서 `*.example.com` 이 거절된 까닭으로 남겨 둔 `*` 가 여기서 풀린다.
물음은 셋이다 — **`*이름` 은 글자를 복사해 붙이는가, 같은 값을 가리키는가. `<<` 는 YAML 의 문법인가. `---` 로 나눈 파일을 읽으면 무엇이 몇 개 나오는가.** 뒤로는 같은 갈래의 04번(TOML 의 표와 날짜 시각)으로 넘어간다.

세 층은 01 · 02번의 것과 같다. 근거가 어느 층의 것인지 밝히지 않은 사실은 쓰지 않는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준 보장** | YAML 1.2.2(2021-10)가 정한 것. 병합 키는 여기에 없고 YAML 1.1 의 유형 문서(Merge Key Language-Independent Type, 2005-01-18 의 작업 초안)에 있다 | 명세 원문 인용 |
| **구현(파서)** | PyYAML · js-yaml · go-yaml(`yaml.v3`) · `sigs.k8s.io/yaml` 이 그렇게 하는 것 | 그 구현의 문서와 소스 + 실행 출력 |
| **이 PC의 관찰** | 이 판에서 이번에 본 것. 문서에서 근거를 찾지 못한 동작 | 실행 출력 |

## 이 판

```text
===== 명령: python3 --version ; node --version ; go version =====
Python 3.12.3
v18.19.1
go version go1.27.1 linux/amd64
===== 명령: bash versions.sh (파서의 판) =====
PyYAML 6.0.1
js-yaml 4.1.0
gopkg.in/yaml.v3 v3.0.1
sigs.k8s.io/yaml v1.6.0
go.yaml.in/yaml/v2 v2.4.2
Ubuntu 24.04.5 LTS
```

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 받은 값 | 달라지지 않음 | 같은 파서 · 같은 판 · 같은 옵션이면 같다 |
| 병합 키를 알아보는가 · 문서가 여럿일 때 무엇을 돌려주는가 | **파서 · 스키마 · 부른 함수에 따라 다르다** | (3) · (6)절 |
| 생성기가 붙이는 앵커의 이름(`&id001` · `&ref_0`) | 생성기마다 다르다 | (8)절 |

출력의 줄은 같은 글을 네 파서에 주고 받은 값을 JSON 꼴로(키는 글자 차례로) 찍은 것이다. 거절하면 `ERR` 와 오류의 첫 줄을 찍는다. 네 줄의 글자가 같으면 `all four` 한 줄로, 문서를 끝까지 읽는 세 함수의 줄이 같으면 `all three` 한 줄로 줄여 찍는다(`lib.sh`). `input:` 줄의 `\n` 은 줄바꿈이다.

## 한눈에 — 쉽게 말하면

**`&이름` 은 값에 이름표를 붙이고 `*이름` 은 그 값을 통째로 다시 가리킨다. 조금 바꿔 쓰려면 병합 키 `<<` 가 필요한데, 이것은 YAML 1.2 의 문법이 아니라 옛 유형 문서의 약속이라 파서와 스키마에 따라 된다. 병합은 맨 위 키만 본다. `---` 는 한 파일을 서로 남남인 문서 여럿으로 나누고, 하나만 읽는 함수는 나머지를 오류로 알리거나 말없이 버린다.**

| 비유 | 실체 |
|---|---|
| 서류 한 장에 "갑"이라고 이름표를 붙여 두고, 다른 칸에는 "갑과 같음"이라고만 적는다 | 앵커(`&`)와 별칭(`*`) — 같은 노드가 한 번 더 나온다 |
| "갑과 같되 이 칸만 다름" — 이 말투는 서식의 규정집에 없고 창구들끼리의 오랜 약속이다 | 병합 키(`<<`) — YAML 1.1 의 유형 문서 |
| 봉투 하나에 서류 여러 부를 간지로 나눠 넣는다. 첫 부만 꺼내 보는 창구가 있다 | 한 스트림의 여러 문서와 `---` |

> **노드(node)** — YAML 의 값 하나. 스칼라 · 시퀀스 · 매핑 가운데 하나다.\
> 예: `web: {image: app}` 에서 `{image: app}` 도 노드이고 `app` 도 노드다.

> **스트림(stream)** — 파서가 읽는 글 전체. 문서가 0개 이상 들어 있다.\
> 예: `kind: A` · `---` · `kind: B` 세 줄은 문서가 둘인 스트림이다.

## 이 주제가 답하려는 질문

1. 별칭은 무엇을 가리키고, 별칭으로는 무엇을 할 수 없는가.
2. 병합 키는 어디에 정해져 있고, 무엇을 합치며 무엇을 합치지 않는가.
3. 문서가 여럿인 파일을 읽는 함수들은 무엇을 돌려주고, 문서 사이에 무엇이 이어지지 않는가.

## 동작 방식

### (1) 앵커와 별칭 — 같은 노드를 다시 가리킨다

```text
===== 명령: bash e1-alias.sh =====
--- a1.yaml ---
base: &b
  image: app
  tag: "1.0"
web: *b
job: *b
port: &p 8080
health: *p
all four         : {"base":{"image":"app","tag":"1.0"},"health":8080,"job":{"image":"app","tag":"1.0"},"port":8080,"web":{"image":"app","tag":"1.0"}}
--- is the alias the same object? change web.tag, then read base.tag ---
PyYAML : web is base = True | base.tag after the change = CHANGED
js-yaml: web === base = true | base.tag after the change = CHANGED
yaml.v3: base.tag after the change = 1.0
(exit 0)
```

- `&b` 는 그 자리의 노드에 이름을 붙이고 `*b` 는 그 노드를 다시 가리킨다. YAML 1.2.2 6.9.2절: "An anchor is denoted by the “&” indicator. It marks a node for future reference." 7.1절: "An alias node is denoted by the “*” indicator."
- ★ **별칭은 글자를 복사해 붙이는 것이 아니다.** 같은 노드가 한 번 더 나오는 것이다. 3.2.2.2절: "In the representation graph, a node may appear in more than one collection."
- **앵커의 이름은 값에 들어가지 않는다.** "anchor names are a serialization detail and are discarded once composing is completed." 네 파서가 낸 값 어디에도 `b` 와 `p` 가 없다.
- 스칼라에도 붙는다(`&p 8080`). PyYAML 과 js-yaml 에서 별칭이 받는 것은 **이미 타입이 정해진 값**이다 — `a: &x 010` 과 `b: *x` 는 PyYAML 에서 둘 다 8, js-yaml 에서 둘 다 10 이었다(`v-more.sh`). 02번의 짐작이 앵커가 붙은 자리에서 한 번 일어난 것이다. `yaml.v3` 는 별칭마다 다시 풀어서, `b` 를 받는 구조체의 칸이 `string` 이면 `b` 만 `"010"` 이었다.
- ★ **PyYAML 과 js-yaml 에서 별칭은 같은 객체다.** `web` 의 `tag` 를 바꾸니 `base` 의 `tag` 도 바뀌었다. PyYAML 의 문서가 앵커의 쓸모를 그렇게 적는다: "If you want to refer to the same object from different parts of a document, you need to use anchors and aliases." 읽은 설정을 프로그램이 고쳐 쓰면 별칭으로 이어진 자리가 함께 바뀐다.
- `yaml.v3` 에서는 따로였다(`1.0` 그대로). 별칭을 만날 때마다 가리킨 노드를 다시 풀어 값을 새로 만든다(`decode.go` 의 `alias` — `d.unmarshal(n.Alias, out)`). JSON 에는 가리키는 꼴이 없어서 `sigs.k8s.io/yaml` 이 낸 JSON 도 같은 값을 세 번 풀어 적은 것이다.

### (2) ★ 별칭의 규칙 — 앞에서 정의하고, 통째로만 쓴다

```text
===== 명령: bash e2-rules.sh =====
input: a: *x\nx: &x 1\n
PyYAML safe_load : ERR ComposerError: found undefined alias 'x'
js-yaml load     : ERR YAMLException: unidentified alias "x"
yaml.v3 Unmarshal: ERR yaml: unknown anchor 'x' referenced
k8s YAMLToJSON   : ERR yaml: unknown anchor 'x' referenced
input: a: &x 1\nb: &x 2\nc: *x\n
PyYAML safe_load : ERR ComposerError: found duplicate anchor 'x'; first occurrence
js-yaml load     : {"a":1,"b":2,"c":2}
yaml.v3 Unmarshal: {"a":1,"b":2,"c":2}
k8s YAMLToJSON   : {"a":1,"b":2,"c":2}
input: a: &x [1, 2]\nb: [*x, 3]\n
all four         : {"a":[1,2],"b":[[1,2],3]}
input: a: &x {k: 1}\nb: *x\n  extra: 2\n
PyYAML safe_load : ERR ParserError: while parsing a block mapping
js-yaml load     : ERR YAMLException: bad indentation of a mapping entry
yaml.v3 Unmarshal: ERR yaml: line 2: did not find expected key
k8s YAMLToJSON   : ERR yaml: line 2: did not find expected key
input: a: &k name\n*k: v\n
PyYAML safe_load : {"a":"name","name":"v"}
js-yaml load     : ERR YAMLException: unidentified alias "k:"
yaml.v3 Unmarshal: {"a":"name","name":"v"}
k8s YAMLToJSON   : {"a":"name","name":"v"}
input: a: &x.1 v\nb: *x.1\n
PyYAML safe_load : ERR ScannerError: while scanning an anchor
js-yaml load     : {"a":"v","b":"v"}
yaml.v3 Unmarshal: ERR yaml: did not find expected alphabetic or numeric character
k8s YAMLToJSON   : ERR yaml: did not find expected alphabetic or numeric character
(exit 0)
```

- **앵커는 별칭보다 앞에 있어야 한다.** 7.1절: "It is an error for an alias node to use an anchor that does not previously occur in the document." 파일의 아래쪽에 공통 값을 모아 두고 위에서 가리킬 수는 없다.
- **같은 이름을 다시 붙이는 것을 명세는 허락한다.** "The alias refers to the most recent preceding node having the same anchor."(7.1절) "anchors need not be unique within a serialization."(3.2.2.2절) js-yaml 과 Go 쪽 둘은 가장 가까운 앞의 것(`2`)을 골랐다. **PyYAML 은 거절했다** — `found duplicate anchor`(`composer.py`). 명세가 허락한 글을 구현이 받지 않는 자리다.
- ★ **별칭은 통째로만 들어간다.** 목록 안에 `*x` 를 두면 목록이 펼쳐지지 않고 **목록 속의 목록**이 된다(`[[1,2],3]`). 목록을 이어 붙이는 문법은 YAML 에 없다.
- ★ **별칭에 무엇을 더할 수 없다.** "an alias node must not specify any properties or content"(7.1절). `b: *x` 아래에 키를 하나 더 적은 글을 네 파서가 거절했고, 태그를 붙인 `!!str *x` 도 거절됐다(`v-more.sh`). "같되 조금 다르게"를 하려고 나온 것이 (3)절의 병합 키다.
- **이름에 쓸 수 있는 글자가 파서마다 다르다.** 1.2.2 는 빈칸이 아닌 글자에서 `[` `]` `{` `}` `,` 만 뺀다(6.9.2절 — `ns-char - c-flow-indicator`). 그래서 글자대로면 쌍점도 이름의 글자다. js-yaml 은 `*k:` 를 `k:` 라는 이름으로 읽어 거절했고 PyYAML 과 Go 쪽은 `k` 로 읽었다. 점이 든 이름 `x.1` 은 js-yaml 만 받았다 — PyYAML 과 Go 쪽의 스캐너는 이름을 영문자 · 숫자 · `-` · `_` 로 좁혔다(`scanner.py` · `yamlprivateh.go` 의 `is_alpha`).
- 그러니 이름은 영문자 · 숫자 · `-` · `_` 로만 짓고, 별칭을 키로 쓸 때는 쌍점 앞에 빈칸을 둔다(`*k : v` 는 넷이 같았다 — `v-more.sh`). 02번의 `v: *.example.com` 이 거절된 까닭도 여기 있다 — 값이 `*` 로 시작하면 별칭이다.

### (3) ★ 병합 키 `<<` — 명세가 아니라 유형 문서의 약속

```text
===== 명령: bash e3-merge.sh =====
--- m1.yaml ---
defaults: &d
  image: app
  replicas: 1
web:
  <<: *d
  replicas: 3
job:
  <<: *d
all four         : {"defaults":{"image":"app","replicas":1},"job":{"image":"app","replicas":1},"web":{"image":"app","replicas":3}}
--- the same file with other schemas ---
js-yaml CORE_SCHEMA : {"defaults":{"image":"app","replicas":1},"job":{"<<":{"image":"app","replicas":1}},"web":{"<<":{"image":"app","replicas":1},"replicas":3}}
PyYAML BaseLoader   : {"defaults":{"image":"app","replicas":"1"},"job":{"<<":{"image":"app","replicas":"1"}},"web":{"<<":{"image":"app","replicas":"1"},"replicas":"3"}}
--- a sequence of mappings, and a quoted key ---
input: a: &a {p: 1, q: 1}\nb: &b {q: 2, r: 2}\nc:\n  <<: [*a, *b]\nd:\n  <<: [*b, *a]\n
all four         : {"a":{"p":1,"q":1},"b":{"q":2,"r":2},"c":{"p":1,"q":1,"r":2},"d":{"p":1,"q":2,"r":2}}
input: a: &a {p: 1}\nc:\n  "<<": *a\n
PyYAML safe_load : {"a":{"p":1},"c":{"<<":{"p":1}}}
js-yaml load     : {"a":{"p":1},"c":{"<<":{"p":1}}}
yaml.v3 Unmarshal: {"a":{"p":1},"c":{"<<":{"p":1}}}
k8s YAMLToJSON   : {"a":{"p":1},"c":{"\u003c\u003c":{"p":1}}}
(exit 0)
```

- 매핑 안에 `<<` 라는 키를 적고 값으로 매핑(흔히 별칭)을 주면, 그 매핑의 쌍들이 이 매핑에 들어온다. 유형 문서: "all the keys of one or more specified maps should be inserted into the current map."
- **이미 있는 키는 넣지 않는다.** "each of its key/value pairs is inserted into the current mapping, unless the key already exists in it." `web` 이 직접 적은 `replicas: 3` 이 남았다.
- ★ **이것은 YAML 1.2 의 문법이 아니다.** 1.2.2 의 본문에는 merge 라는 낱말이 없다. `<<` 는 YAML 1.1 때의 유형 문서(2005년의 작업 초안)에 있는 태그 `!!merge` 이고, 그 목록은 스스로 이렇게 적는다: "The use of these tags is not mandatory." 의무는 아니고, 바로 뒤에서 쓰기를 강하게 권한다.
- 그래서 **되는가가 스키마에 달렸다.** js-yaml 은 기본 스키마에 병합을 넣었고(`schema/default.js` — `require('../type/merge')`) `CORE_SCHEMA` 로 읽으면 `<<` 는 **그런 이름의 보통 키**가 된다. PyYAML 의 `BaseLoader` 도 같았다. 오류는 없고 값의 꼴이 달라진다.
- 값이 매핑의 목록이면 차례로 합치되 **앞의 것이 우선한다.** "Keys in mapping nodes earlier in the sequence override keys specified in later mapping nodes." `[*a, *b]` 에서 `q` 는 1, `[*b, *a]` 에서는 2 였다.
- 따옴표로 적은 `"<<"` 는 병합이 아니다. 02번의 규칙 그대로 따옴표로 적은 스칼라는 문자열이다(`\u003c` 는 JSON 에서 `<` 를 적는 다른 꼴이다).
- **앵커를 달아 둔 매핑도 값에 남는다**(`defaults`). 모르는 키를 거절하는 도구라면 둘 자리가 따로 필요하다. Compose 명세가 `x-` 로 시작하는 키를 둔 까닭이다: "Compose ignores any fields that start with `x-`, this is the sole exception where Compose silently ignores unrecognized fields."

### (4) ★ 병합의 가장자리 — 얕게 합치고, 적은 자리에 따라 갈린다

```text
===== 명령: bash e4-merge-edges.sh =====
--- m2.yaml ---
base: &b
  resources: {cpu: 1, mem: 512}
  ports: [80, 443]
  labels: {team: a}
svc:
  <<: *b
  resources: {cpu: 2}
  ports: [8080]
all four         : {"base":{"labels":{"team":"a"},"ports":[80,443],"resources":{"cpu":1,"mem":512}},"svc":{"labels":{"team":"a"},"ports":[8080],"resources":{"cpu":2}}}
--- the merge key after an explicit key ---
input: a: &a {p: 1, q: 1}\nc:\n  p: 9\n  <<: *a\n
PyYAML safe_load : {"a":{"p":1,"q":1},"c":{"p":9,"q":1}}
js-yaml load     : {"a":{"p":1,"q":1},"c":{"p":9,"q":1}}
yaml.v3 Unmarshal: {"a":{"p":1,"q":1},"c":{"p":9,"q":1}}
k8s YAMLToJSON   : {"a":{"p":1,"q":1},"c":{"p":1,"q":1}}
--- two merge keys in one mapping ---
input: a: &a {p: 1}\nb: &b {q: 2}\nc:\n  <<: *a\n  <<: *b\n
PyYAML safe_load : {"a":{"p":1},"b":{"q":2},"c":{"p":1,"q":2}}
js-yaml load     : {"a":{"p":1},"b":{"q":2},"c":{"p":1,"q":2}}
yaml.v3 Unmarshal: ERR yaml: unmarshal errors: line 5: mapping key "<<" already defined at line 4
k8s YAMLToJSON   : {"a":{"p":1},"b":{"q":2},"c":{"p":1,"q":2}}
(exit 0)
```

- ★ **병합은 맨 위의 키만 본다.** `svc` 가 `resources: {cpu: 2}` 를 적자 `base` 의 `resources` 는 통째로 밀려났다 — `mem: 512` 가 사라졌다. 유형 문서의 규칙은 "키가 이미 있으면 넣지 않는다"뿐이고 값의 안쪽으로 들어가지 않는다.
- **목록도 통째로 바뀐다**(`ports` 가 `[8080]`). Compose 명세: "YAML merge only applies to mappings, and can't be used with sequences."
- **키를 뺄 수는 없다.** 온 키를 빈 값으로 적으면 없어지지 않고 null 이 된다(`v-more.sh`).
- 밀려나지 않은 `labels` 는 PyYAML 과 js-yaml 에서 `base` 의 것과 **같은 객체**다. `svc` 쪽을 바꾸니 `base` 쪽도 바뀌었다(`v-more.sh`).
- ★ **`<<` 를 다른 키보다 뒤에 적으면 파서가 갈린다.** `p: 9` 다음에 `<<` 를 둔 글에서 세 파서는 직접 적은 9 를 지켰고 `sigs.k8s.io/yaml` 은 **오류 없이 1 을 냈다.** 이 라이브러리가 쓰는 go-yaml v2 는 쌍을 차례로 넣다가 `<<` 를 만난 그 자리에서 합친다(`decode.go` — 쌍을 도는 반복문 안의 `d.merge(n.children[i+1], out)`). 앞에 적은 키는 덮이고 뒤에 적은 키만 다시 덮는다.
- `yaml.v3` 는 `<<` 를 기억해 두었다가 다른 쌍을 다 넣은 뒤에 합치고, PyYAML 은 병합으로 온 쌍을 맨 앞으로 옮긴다(`constructor.py` — `node.value = merge + node.value`). 유형 문서에는 자리에 대한 말이 없다. **`<<` 는 매핑의 맨 위에 적는다.**
- **`<<` 를 두 번 적은 매핑**은 `yaml.v3` 가 중복 키로 거절했고 나머지 셋은 받았다. 여럿을 합칠 때는 목록 꼴(`<<: [*a, *b]`)로 적는다.

### (5) ★ 한 파일의 여러 문서 — `---` 와 `...`

```text
===== 명령: bash e5-documents.sh =====
--- d1.yaml ---
kind: A
---
kind: B
---
kind: C
all three (safe_load_all, loadAll, Decoder): [{"kind":"A"}, {"kind":"B"}, {"kind":"C"}]
--- d2.yaml ---
---
kind: A
---
---
# only a comment
---
kind: B
...
all three (safe_load_all, loadAll, Decoder): [{"kind":"A"}, null, null, {"kind":"B"}]
--- marker lines in other places ---
input: kind: A\n---\n
all three (safe_load_all, loadAll, Decoder): [{"kind":"A"}, null]
input: text: |\n  one\n  ---\n  two\n
all three (safe_load_all, loadAll, Decoder): [{"text":"one\n---\ntwo\n"}]
input: text: |\n  one\n---\n  two\n
all three (safe_load_all, loadAll, Decoder): [{"text":"one\n"}, "two"]
input: kind: A\n...\nkind: B\n
PyYAML safe_load_all: ERR ParserError: expected '<document start>', but found '<block mapping start>'
js-yaml loadAll     : [{"kind":"A"}, {"kind":"B"}]
yaml.v3 Decoder loop: ERR yaml: line 2: did not find expected <document start>
(exit 0)
```

- 글 하나(스트림)에 문서가 여럿 들어갈 수 있다. 9.1절: "A YAML character stream may contain several documents. Each document is completely independent from the rest."
- `---` 는 문서의 시작을, `...` 는 문서의 끝을 알리는 줄이다. 9.2절: "If a document is not terminated by a document end marker line, then the following document must begin with a directives end marker line." 첫 문서 앞의 `---` 는 없어도 되고(`d1.yaml`), 문서 앞의 주석 줄은 문서가 아니다(9.1.1절).
- 쿠버네티스의 문서가 이 꼴을 쓴다: "combine related resources in one (YAML) manifest, separated by ---."
- ★ **`---` 만 있고 내용이 없으면 빈 문서이고 값은 null 이다.** "Since the existence of the document is indicated by this marker, the document itself may be completely empty."(9.1.4절) `d2.yaml` 은 문서가 넷이다 — 둘이 null 이다. 파일 끝의 `---` 한 줄도 문서 하나를 더 만든다. 파일들을 `---` 로 이어 붙이다 보면 이런 문서가 생길 수 있고, 읽는 쪽은 null 을 걸러야 한다.
- ★ **줄의 첫 칸에서 시작하고 뒤에 빈칸 · 탭 · 줄 끝이 오는 `---` 는 값의 글자가 될 수 없다.** "the actual content lines are therefore forbidden to begin with either of these markers."(9.1.2절) `|` 블록 안에서 들여 쓴 `---` 는 글자였지만, 들여쓰기를 잃은 `---` 는 오류 없이 문서를 둘로 갈랐다 — 뒷부분은 `"two"` 라는 스칼라 문서가 됐다. 따옴표나 `[` 를 닫기 전에 이런 줄이 오면 세 파서가 오류를 냈다.
- `...` 뒤에는 `---` 없이 다음 문서가 올 수 있다(9.2절의 문장 · 명세의 예 9.3). js-yaml 은 그렇게 읽었고 PyYAML 과 `yaml.v3` 는 거절했다. 문서를 나눌 때는 `---` 를 쓴다.

### (6) ★ 문서가 여럿인 글을 하나만 읽는 함수에 주면

```text
===== 명령: bash e6-single.sh =====
--- d1.yaml (three documents) given to the functions that read one value ---
PyYAML safe_load : ERR ComposerError: expected a single document in the stream
js-yaml load     : ERR YAMLException: expected a single document in the stream, but found more
yaml.v3 Unmarshal: {"kind":"A"}
k8s YAMLToJSON   : {"kind":"A"}
--- two files joined without a marker line ---
input: kind: A\nname: one\nkind: B\nname: two\n
PyYAML safe_load : {"kind":"B","name":"two"}
js-yaml load     : ERR YAMLException: duplicated mapping key
yaml.v3 Unmarshal: ERR yaml: unmarshal errors: line 3: mapping key "kind" already defined at line 1 line 4: mapping key "name" already defined at line 2
k8s YAMLToJSON   : {"kind":"B","name":"two"}
--- an anchor in the first document, an alias in the second ---
input: base: &b {p: 1}\n---\nuse: *b\n
PyYAML safe_load_all: ERR ComposerError: found undefined alias 'b'
js-yaml loadAll     : ERR YAMLException: unidentified alias "b"
yaml.v3 Decoder loop: [{"base":{"p":1}}, {"use":{"p":1}}]
(exit 0)
```

- ★ **하나만 읽는 함수가 둘로 나뉜다.** PyYAML 의 `safe_load` 와 js-yaml 의 `load` 는 오류를 냈다. js-yaml 의 README: "This function **does not** understand multi-document sources, it throws exception on those."
- `yaml.v3` 의 `Unmarshal` 과 `sigs.k8s.io/yaml` 의 `YAMLToJSON` 은 **첫 문서만 돌려주고 오류가 없었다.** `yaml.go` 의 주석 그대로다: "Unmarshal decodes the first document found within the in byte slice". 둘째 문서부터는 읽히지 않은 채 사라진다.
- 끝까지 읽는 함수는 따로 있다 — PyYAML `safe_load_all`("If a string or a file contains several documents, you may load them all with the yaml.load_all function."), js-yaml `loadAll`, `yaml.v3` 의 `Decoder` 를 `io.EOF` 까지 돌리기.
- `safe_load_all` 은 문서를 하나씩 건넨다. 셋째 문서가 깨진 글에서 앞의 둘을 건넨 **뒤에** 오류가 났다(`v-more.sh`). 건네받는 대로 적용하는 프로그램은 반만 적용하고 멈춘다. js-yaml 의 `loadAll` 은 하나도 건네지 않고 오류를 냈다.
- **표시 줄 없이 두 파일을 이어 붙이면 문서 하나다.** 같은 키가 두 번 나온 매핑이 되어 PyYAML 과 `sigs.k8s.io/yaml` 은 뒤의 값만 남겼고 js-yaml 과 `yaml.v3` 는 거절했다([`01`](../01-json-grammar-numbers-and-duplicates/2-summary.md) 의 중복 키).
- **앵커는 문서를 넘지 못한다.** (2)절의 문장이 "in the document" 이고 문서는 서로 남남이다. PyYAML 과 js-yaml 은 둘째 문서의 `*b` 를 거절했다. `yaml.v3` 의 `Decoder` 는 **받았다** — 앵커의 표를 스트림에 한 번만 만들고 문서마다 비우지 않는다(`decode.go` 의 `init`. PyYAML 은 문서가 끝날 때 비운다 — `composer.py`). 이것에 기대어 쓴 파일은 PyYAML 과 js-yaml 에서 읽히지 않는다.

### (7) 별칭을 겹겹이 쌓은 글 — 작은 파일이 큰 값이 된다

```text
===== 명령: bash e7-laughs.sh =====
l1: &l1 [x,x,x,x,x,x,x,x,x,x]
l2: &l2 [*l1,*l1,*l1,*l1,*l1,*l1,*l1,*l1,*l1,*l1]
l3: &l3 [*l2,*l2,*l2,*l2,*l2,*l2,*l2,*l2,*l2,*l2]
--- 3 levels: the file is 130 bytes ---
PyYAML safe_load : ok | the value printed as JSON is 4702 bytes
js-yaml load     : ok | the value printed as JSON is 4702 bytes
yaml.v3 Unmarshal: ok | the value printed as JSON is 4702 bytes
k8s YAMLToJSON   : ok | the value printed as JSON is 4702 bytes
--- 4 levels: the file is 180 bytes ---
PyYAML safe_load : ok | the value printed as JSON is 46929 bytes
js-yaml load     : ok | the value printed as JSON is 46929 bytes
yaml.v3 Unmarshal: ERR yaml: document contains excessive aliasing
k8s YAMLToJSON   : ERR yaml: document contains excessive aliasing
--- 6 levels: the file is 280 bytes ---
PyYAML safe_load : ok | the value printed as JSON is 4691383 bytes
js-yaml load     : ok | the value printed as JSON is 4691383 bytes
yaml.v3 Unmarshal: ERR yaml: document contains excessive aliasing
k8s YAMLToJSON   : ERR yaml: document contains excessive aliasing
--- 6 levels in PyYAML: how many list objects exist after loading ---
the 10 items of l6 are one object = True | distinct list objects in the whole value = 6
(exit 0)
```

- 목록 하나에 앵커를 달고, 그것을 열 번 가리키는 목록에 다시 앵커를 다는 일을 되풀이하면 층마다 값이 열 배가 된다. 130바이트가 4702바이트로, 280바이트가 약 4.7MB 로 풀렸다. 층을 셋 더 쌓으면 기가바이트다.
- **PyYAML 과 js-yaml 은 읽을 때 부풀지 않는다.** 별칭이 같은 객체를 가리키기 때문이다((1)절) — 여섯 층을 읽은 뒤 목록 객체는 여섯 개뿐이었다. 부푸는 것은 **풀어 쓸 때**다: JSON 으로 쓰기, 같은 객체를 기억하지 않고 끝까지 도는 복사나 검사. 파이썬의 `copy.deepcopy` 와 Node 의 `structuredClone` 은 같은 객체를 같은 객체로 옮겨서 부풀지 않았다.
- **Go 쪽 둘은 읽다가 멈췄다** — `document contains excessive aliasing`. 별칭을 풀며 한 해석이 전체 해석에서 차지하는 몫을 센다(`decode.go` — 해석이 40만 번 이하면 99% 까지, 400만 번 이상이면 10% 까지, 그 사이는 차츰 줄인다). 세 층은 받았고 네 층부터 거절했다.
- 꼴은 XML 의 엔티티 폭탄과 같다([`cs/security/23`](../../../cs/security/23-deserialization-and-parser-attacks/2-summary.md)). 남이 준 YAML 을 받는 자리에서는 파일 크기의 상한만으로 막지 못한다.

### (8) 쓰는 쪽 — 생성기는 별칭을 만들고 병합을 잃는다

```text
===== 명령: bash e8-writers.sh =====
--- one dict used twice: common = {"image": "app"}; data = {"web": common, "job": common} ---
PyYAML safe_dump:
web: &id001
  image: app
job: *id001
PyYAML dump with a SafeDumper whose ignore_aliases returns True:
web:
  image: app
job:
  image: app
js-yaml dump:
web: &ref_0
  image: app
job: *ref_0
yaml.v3 Marshal:
job:
    image: app
web:
    image: app
--- m2.yaml read and written back (PyYAML safe_load -> safe_dump) ---
base:
  resources: {cpu: 1, mem: 512}
  ports: [80, 443]
  labels: &id001 {team: a}
svc:
  resources: {cpu: 2}
  ports: [8080]
  labels: *id001
(exit 0)
```

- ★ **같은 객체를 두 자리에 넣은 값을 쓰면 PyYAML 과 js-yaml 이 앵커를 만든다**(`&id001` · `&ref_0`). 적지 않은 이름이 파일에 나타난다. 값이 같아도 객체가 따로면 만들지 않았다(`v-more.sh`) — 보는 것은 객체의 정체다(`representer.py` — `self.alias_key = id(data)`). 문자열 · 숫자 · 참거짓 · `None` 은 빼고 본다(`SafeRepresenter.ignore_aliases`).
- 끄는 법: PyYAML 은 `ignore_aliases` 가 늘 참을 돌려주는 `Dumper` 를 주고, js-yaml 은 `noRefs` 를 준다("if `true`, don't convert duplicate objects into references"). `yaml.v3` 의 `Marshal` 은 같은 맵을 두 번 풀어 썼다(이 PC의 관찰).
- ★ **읽었다가 다시 쓰면 병합 키는 남지 않는다.** `m2.yaml` 을 읽어 그대로 쓴 글에 `<<` 와 `&b` 가 없다. 합쳐진 값이 풀려 있고, 같은 객체로 남은 `labels` 에만 `&id001` 이 새로 붙었다. 어디가 공통이었는지를 값은 기억하지 않는다 — 손으로 쓴 파일을 프로그램으로 고쳐 쓰면 구조가 바뀐다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `&이름 값` | 그 노드에 이름을 붙인다. 이름은 값에 들어가지 않는다 | 표준(6.9.2 · 3.2.2.2절) |
| `*이름` | 앞에서 그 이름이 붙은 가장 가까운 노드를 다시 가리킨다. 태그도 내용도 더하지 못한다 | 표준(7.1절) |
| `<<: *이름` | 그 매핑의 쌍을 넣는다. 이미 있는 키는 그대로 둔다 | 옛 판의 유형 문서 — 받는가는 구현과 스키마 |
| `<<: [*a, *b]` | 차례로 넣는다. 앞의 것이 우선한다 | 같음 |
| `---` | 문서의 시작(지시문의 끝). 내용이 없으면 빈 문서 | 표준(9.1.2 · 9.1.4절) |
| `...` | 문서의 끝 | 표준(9.1.2절) |
| `yaml.safe_load_all(s)` · `loadAll(s)` · `yaml.NewDecoder(r).Decode(&v)` 를 `io.EOF` 까지 | 문서를 끝까지 읽는다 | 구현(PyYAML · js-yaml · go-yaml v3) |
| `Dumper.ignore_aliases` · `dump(v, {noRefs: true})` | 쓸 때 앵커를 만들지 않는다 | 구현(PyYAML · js-yaml) |

## 어디서 틀리나

### 1. ★ 병합이 안쪽까지 합쳐 준다고 여긴다

- 병합은 맨 위의 키만 본다((4)절). 안쪽 매핑의 키 하나를 바꾸려고 그 키를 적으면 나머지가 사라지고, 목록은 통째로 바뀐다. 오류가 없다.
- 안쪽까지 바꾸려면 안쪽 매핑에도 앵커를 달아 그 자리에서 다시 병합하거나, 그 덩이를 풀어 적는다.

### 2. ★ 문서가 여럿인 파일을 하나만 읽는 함수로 읽는다

- Go 의 `Unmarshal` 은 첫 문서만 주고 오류가 없다((6)절). 둘째 문서에 적은 설정은 적용되지 않은 채 지나간다.
- 파일에 `---` 가 있을 수 있으면 끝까지 읽는 함수를 쓰고, 빈 문서(null)를 거른다.

### 3. `<<` 를 어디서나 되는 문법으로 여긴다 · 자리를 가리지 않는다

- 병합 키는 스키마의 일이다((3)절). 코어 스키마로 읽는 파서에서는 `<<` 라는 키가 생긴다.
- 되는 파서에서도 `<<` 를 다른 키 뒤에 적으면 값이 갈린다((4)절). 맨 위에 한 번만 적는다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 별칭은 앞의 가장 가까운 같은 이름의 노드를 가리키고, 없으면 오류다 · 별칭에 태그나 내용을 더하지 못한다 | **표준 보장** | YAML 1.2.2 7.1절 |
| 앵커의 이름은 값에 남지 않는다 · 같은 이름을 다시 써도 된다 | **표준 보장** | 3.2.2.2 · 6.9.2절 |
| 문서는 서로 남남이다 · `---` 만 있는 문서는 비어 있다 · 0열의 `---`(뒤에 빈칸이나 줄 끝)는 내용이 될 수 없다 | **표준 보장** | 9.1 · 9.1.2 · 9.1.4절 |
| `<<` 가 다른 매핑의 쌍을 넣고, 이미 있는 키는 두며, 목록에서는 앞의 것이 우선한다 | **옛 판의 유형 문서**(쓰는 것은 의무가 아니다) | Merge Key 유형 문서 · 유형 목록 |
| 같은 이름의 앵커를 거절한다 · 이름의 글자를 영문자 · 숫자 · `-` · `_` 로 좁힌다 · 병합으로 온 쌍을 맨 앞에 둔다 · 같은 객체를 쓸 때 앵커를 만든다 | **구현(PyYAML 6.0.1)** | `composer.py` · `scanner.py` · `constructor.py` · `representer.py` |
| 병합은 기본 스키마에만 있다 · `load` 는 여러 문서를 거절한다 | **구현(js-yaml 4.1.0)** | `schema/default.js` · README |
| `Unmarshal` 은 첫 문서만 읽는다 · 별칭이 지나치면 거절한다 · 별칭마다 값을 다시 푼다 · `Decoder` 가 앞 문서의 앵커를 뒤 문서에서 푼다 | **구현(go-yaml v3.0.1)** | `yaml.go` 의 주석 · `decode.go` |
| `<<` 를 만난 자리에서 합쳐, 앞에 적은 키를 덮는다 | **구현(go-yaml v2.4.2 — `sigs.k8s.io/yaml` 1.6.0 이 쓴다)** | `decode.go` · (4)절 |
| PyYAML 과 `yaml.v3` 가 `...` 뒤의 `---` 없는 문서를 거절한다 · `yaml.v3` 의 `Marshal` 이 같은 맵을 두 번 풀어 쓴다 | **이 PC의 관찰** | (5) · (8)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 같은 덩이를 그대로 여러 번 쓴다 | 앵커와 별칭 | 명세의 문법이다. 이름을 겹치지 않고 영문자 · 숫자로 지으면 네 파서가 같은 값을 읽었다 |
| 같은 덩이에서 맨 위의 키 몇 개만 바꾼다 | `<<` 를 맨 위에 한 번 | 읽을 파서가 병합을 아는지 먼저 확인한다 |
| 안쪽 매핑의 키 하나 · 목록의 항목 하나만 바꾼다 | 풀어 적는다(또는 도구의 덮어쓰기 기능) | 병합은 얕고 목록을 합치지 못한다 |
| 읽는 파서를 모른다 · 프로그램이 읽었다가 다시 쓴다 | 별칭도 병합도 쓰지 않는다 | 다시 쓰면 구조가 사라지고 이름이 바뀐다 |
| 종류가 다른 설정 여럿을 한 파일에 둔다 | `---` 로 나눈 문서 | 읽는 쪽이 끝까지 읽는 함수를 쓰는지 확인한다 |
| 남이 준 YAML 을 받는다 | 별칭의 양을 막는 파서나 상한 | 작은 파일이 큰 값으로 풀린다 |

## 핵심 문장

- 별칭은 복사가 아니라 같은 노드다. PyYAML 과 js-yaml 에서는 같은 객체라서 하나를 바꾸면 다 바뀐다.
- 별칭은 앞에서 정의한 것만, 통째로만 쓴다. 목록을 펼치지 못하고 키를 더하지 못한다.
- `<<` 는 YAML 1.2 의 문법이 아니라 옛 유형 문서의 약속이다. 스키마가 모르면 `<<` 라는 키가 된다.
- 병합은 맨 위의 키만 본다. 안쪽 매핑과 목록은 통째로 바뀐다.
- `<<` 를 다른 키 뒤에 적으면 go-yaml v2 는 앞의 키를 덮는다. 맨 위에 적는다.
- 문서는 서로 남남이고, `---` 만 있는 자리는 null 문서다.
- 하나만 읽는 함수는 여러 문서를 오류로 알리거나(PyYAML · js-yaml) 첫 문서만 준다(Go).
- 읽었다가 다시 쓰면 병합 키는 사라지고, 같은 객체에는 생성기가 지은 앵커가 붙는다.

## 관련 자료

- [`../README.md`](../README.md) — 설정 형식 주제 목록(이 주제는 03번)
- [`02-yaml-scalars-and-implicit-typing`](../02-yaml-scalars-and-implicit-typing/2-summary.md) — 플레인 스칼라가 `*` 로 시작하지 못하는 것 · 따옴표로 적은 키
- [`01-json-grammar-numbers-and-duplicates`](../01-json-grammar-numbers-and-duplicates/2-summary.md) — 중복 키를 파서가 다루는 법
- [`cs/security/23-deserialization-and-parser-attacks`](../../../cs/security/23-deserialization-and-parser-attacks/2-summary.md) — XML 의 엔티티 폭탄. 작은 글이 큰 값으로 풀리는 같은 꼴
- [`cs/reliability/56-configuration-change-safety`](../../../cs/reliability/56-configuration-change-safety/2-summary.md) — 설정을 바꿀 때의 검사와 단계 적용
- [YAML 1.2.2](https://yaml.org/spec/1.2.2/)(3.2.2.2 · 3.3.1 · 6.9.2 · 7.1 · 9.1 · 9.2절) · [Merge Key 유형 문서](https://yaml.org/type/merge.html) · [유형 목록](https://yaml.org/type/)
- [PyYAML Documentation](https://pyyaml.org/wiki/PyYAMLDocumentation) · 소스 [`composer.py`](https://github.com/yaml/pyyaml/blob/6.0.1/lib/yaml/composer.py) · [`scanner.py`](https://github.com/yaml/pyyaml/blob/6.0.1/lib/yaml/scanner.py) · [`constructor.py`](https://github.com/yaml/pyyaml/blob/6.0.1/lib/yaml/constructor.py) · [`representer.py`](https://github.com/yaml/pyyaml/blob/6.0.1/lib/yaml/representer.py)(6.0.1)
- [js-yaml 4.1.0 README](https://github.com/nodeca/js-yaml/blob/4.1.0/README.md) · [`schema/default.js`](https://github.com/nodeca/js-yaml/blob/4.1.0/lib/schema/default.js) · go-yaml [`v3.0.1 decode.go`](https://github.com/go-yaml/yaml/blob/v3.0.1/decode.go) · [`yaml.go`](https://github.com/go-yaml/yaml/blob/v3.0.1/yaml.go) · [`yamlprivateh.go`](https://github.com/go-yaml/yaml/blob/v3.0.1/yamlprivateh.go) · [`v2.4.2 decode.go`](https://github.com/yaml/go-yaml/blob/v2.4.2/decode.go)
- Compose 명세 [Fragments](https://github.com/compose-spec/compose-spec/blob/main/10-fragments.md) · [Extension](https://github.com/compose-spec/compose-spec/blob/main/11-extension.md) · 쿠버네티스 문서 [Managing Workloads](https://kubernetes.io/docs/concepts/workloads/management/) · [yamllint 의 규칙](https://yamllint.readthedocs.io/en/stable/rules.html)(`anchors` · `key-duplicates`)

## 용어 풀이

- **앵커(anchor)** — 노드에 붙이는 이름(`&이름`). 뒤에서 그 노드를 다시 가리키려고 붙인다.
- **별칭(alias)** — 앵커가 붙은 노드를 다시 가리키는 노드(`*이름`).
- **병합 키(merge key)** — 다른 매핑의 쌍을 이 매핑에 넣으라는 뜻의 키 `<<`.
- **문서(document)** — 스트림 안에서 `---` 와 `...` 로 나뉘는 한 덩이. 값 하나를 담는다.
- **지시문(directive)** — 문서 앞에 `%` 로 시작해 적는 줄(`%YAML 1.2`). `---` 가 그 끝을 알린다.

## 더 들어가면

- **GitHub Actions 의 워크플로도 앵커와 별칭을 받는다.** 문서: "You can use YAML anchors and aliases to reduce repetition in your workflows." 그 쪽의 글에 병합 키는 나오지 않는다(돌리지 않음 — 문서의 문장만 인용했다).
- **Compose 는 별칭을 변수보다 먼저 푼다.** "Anchor resolution takes place before variables interpolation, so variables can't be used to set anchors or aliases." 앵커의 이름을 변수로 지을 수 없다(돌리지 않음).
- **검사 도구로 막는다.** yamllint 의 `anchors` 규칙은 정의되지 않은 별칭 · 같은 이름의 앵커 · 쓰이지 않는 앵커를 잡고, `key-duplicates` 의 `forbid-duplicated-merge-keys` 는 한 매핑의 `<<` 둘을 막는다(돌리지 않음).
- **자기를 가리키는 값.** `a: &x [1, *x]` 를 PyYAML 과 js-yaml 은 자기를 품은 목록으로 읽었고 Go 쪽 둘은 거절했다(`anchor 'x' value contains itself` — `v-more.sh`). PyYAML 의 문서는 이것을 받는다고 적는다: "PyYAML now fully supports recursive objects."

## 실행 환경

**기준 소스** — YAML 1.2.2 · YAML 1.1 의 Merge Key 유형 문서와 유형 목록. 구현은 PyYAML 의 문서와 6.0.1 의 `composer.py` · `scanner.py` · `constructor.py` · `representer.py`, js-yaml 4.1.0 의 README 와 `schema/default.js`, go-yaml v3.0.1 의 `decode.go` · `yaml.go` · `yamlprivateh.go`, go-yaml v2.4.2 의 `decode.go`. 쓰는 쪽의 글은 Compose 명세(Fragments · Extension) · 쿠버네티스 문서 · GitHub 문서 · yamllint 문서.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2027-01-02 에 실제로 돌려 받은 것이고 고친 글자가 없다. 출력을 싣지 않은 확인(`v-more.sh` 와, 구조체의 칸 · 깊은 복사 · 따옴표 안의 `---`)도 같은 날 돌렸다. 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ=UTC` 만 주었다.\
**판** — 루비의 Psych, 자바의 SnakeYAML, libyaml 을 쓰는 PyYAML 의 C 로더, ruamel.yaml, npm 의 `yaml`, go-yaml v4, `kubectl` · `docker compose` · GitHub Actions · yamllint 는 돌리지 않았다. "받는다 · 거절한다"는 여기 적은 판과 기본 옵션의 것이다. `sigs.k8s.io/yaml` 의 결과는 그 라이브러리의 것이고, 쿠버네티스의 도구가 매니페스트를 읽는 전체 경로를 돌려 본 것이 아니다.
