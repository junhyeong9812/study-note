# config-formats/03 — YAML 의 앵커 · 병합 · 여러 문서 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 별칭은 복사가 아니라 같은 노드다 — PyYAML 에서는 같은 객체라 함께 바뀐다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q1 ---
all four         : {"db":{"host":"db.example","port":5432},"replica":{"host":"db.example","port":5432},"retry":30,"timeout":30}
PyYAML : replica is db = True | db.port after the change = CHANGED
js-yaml: replica === db = true | db.port after the change = CHANGED
yaml.v3: db.port after the change = 5432
```

**왜 그런가**

- `&main` 은 `db` 의 값인 매핑에 `main` 이라는 이름을 붙이고, `*main` 은 그 매핑을 다시 가리킨다. `&t` 와 `*t` 는 스칼라 `30` 에 같은 일을 한다.
- JSON 으로 바꾸면 `replica` 자리에 `db` 와 같은 매핑이, `retry` 자리에 30 이 풀려 적힌다. JSON 에는 가리키는 꼴이 없다.
- `main` 과 `t` 라는 이름은 값의 어디에도 남지 않는다. YAML 1.2.2 3.2.2.2절: "anchor names are a serialization detail and are discarded once composing is completed."
- PyYAML 에서 `data["replica"]` 와 `data["db"]` 는 **같은 객체**다(`replica is db = True`). `replica` 의 `port` 를 바꾸면 `db` 의 `port` 도 바뀐다. js-yaml 도 같다.
- `yaml.v3` 로 읽은 맵에서는 `db` 의 `port` 가 5432 그대로다. 별칭을 만날 때마다 가리킨 노드를 다시 풀어 값을 새로 만들기 때문이다.
- 명세의 말로 별칭은 복사가 아니다. "In the representation graph, a node may appear in more than one collection." — 같은 노드가 두 자리에 나오는 것이다. PyYAML 과 js-yaml 은 그것을 같은 객체로 옮겼고, `yaml.v3` 는 값이 같은 따로의 맵으로 옮겼다. 글자로 찍은 값은 넷이 같아서, 차이는 값을 고쳐 쓸 때에야 드러난다.

### 2. 앞에서 정의한 것만, 통째로만 — ② 와 ⑤ 에서 파서가 갈린다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q2 ---
input: x: *v\nv: &v 1\n
PyYAML safe_load : ERR ComposerError: found undefined alias 'v'
js-yaml load     : ERR YAMLException: unidentified alias "v"
yaml.v3 Unmarshal: ERR yaml: unknown anchor 'v' referenced
k8s YAMLToJSON   : ERR yaml: unknown anchor 'v' referenced
input: x: &v 1\nw: &v 2\nz: *v\n
PyYAML safe_load : ERR ComposerError: found duplicate anchor 'v'; first occurrence
js-yaml load     : {"w":2,"x":1,"z":2}
yaml.v3 Unmarshal: {"w":2,"x":1,"z":2}
k8s YAMLToJSON   : {"w":2,"x":1,"z":2}
input: x: &v [a, b]\nw: [*v, c]\n
all four         : {"w":[["a","b"],"c"],"x":["a","b"]}
input: x: &v {k: 1}\nw: *v\n  more: 2\n
PyYAML safe_load : ERR ParserError: while parsing a block mapping
js-yaml load     : ERR YAMLException: bad indentation of a mapping entry
yaml.v3 Unmarshal: ERR yaml: line 2: did not find expected key
k8s YAMLToJSON   : ERR yaml: line 2: did not find expected key
input: x: &v name\n*v: 1\n
PyYAML safe_load : {"name":1,"x":"name"}
js-yaml load     : ERR YAMLException: unidentified alias "v:"
yaml.v3 Unmarshal: {"name":1,"x":"name"}
k8s YAMLToJSON   : {"name":1,"x":"name"}
input: x: &v name\n*v : 1\n
all four         : {"name":1,"x":"name"}
```

**왜 그런가**

- ① 은 넷 다 거절한다. 앵커는 별칭보다 앞에 있어야 한다. 7.1절: "It is an error for an alias node to use an anchor that does not previously occur in the document."
- ② 는 **PyYAML 만 거절한다**(`found duplicate anchor`). 나머지 셋은 받고 `z` 는 2 다. 명세의 글대로라면 받아야 한다 — "The alias refers to the most recent preceding node having the same anchor.", "anchors need not be unique within a serialization."
- ③ 은 넷 다 읽는다. `w` 는 항목이 **둘**인 목록이다 — `[["a","b"],"c"]`. 별칭은 통째로 들어가고 목록을 펼치지 않는다.
- ④ 는 넷 다 거절한다. 별칭에는 내용을 더할 수 없다("an alias node must not specify any properties or content"). 가리킨 매핑에 키를 더하려면 병합 키를 쓴다 — `w:` 아래에 `<<: *v` 와 `more: 2` 를 적는다.
- ⑤ 는 **js-yaml 만 거절한다**(`unidentified alias "v:"`). 나머지 셋은 `{"name":1,"x":"name"}` 으로 읽는다.
- ⑥ 은 넷 다 `{"name":1,"x":"name"}` 이다.
- ⑤ 와 ⑥ 의 차이는 쌍점 앞의 빈칸이다. 1.2.2 의 문법에서 앵커 이름의 글자는 빈칸이 아닌 글자에서 `[` `]` `{` `}` `,` 만 뺀 것이라 쌍점도 이름의 글자다. js-yaml 은 `*v:` 를 `v:` 라는 이름의 별칭으로 읽었고, 그런 앵커가 없어 거절했다. 빈칸을 두면 이름이 `v` 에서 끝난다.

### 3. `<<` 는 유형 문서의 약속이다 — 직접 적은 키가 남고, 목록에서는 앞의 것이 우선한다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q3 ---
all four         : {"api":{"restart":"always","user":"root"},"common":{"restart":"always","user":"app"},"fast":{"nice":5,"restart":"never"},"worker":{"nice":5,"restart":"never","user":"app"}}
js-yaml CORE_SCHEMA : {"api":{"<<":{"restart":"always","user":"app"},"user":"root"},"common":{"restart":"always","user":"app"},"fast":{"nice":5,"restart":"never"},"worker":{"<<":[{"nice":5,"restart":"never"},{"restart":"always","user":"app"}]}}
```

**왜 그런가**

- `api` 는 `{restart: always, user: root}`, `worker` 는 `{restart: never, nice: 5, user: app}` 이다.
- `api` 의 `user` 가 `root` 인 것은 이미 있는 키를 병합이 건드리지 않기 때문이다. 유형 문서: "each of its key/value pairs is inserted into the current mapping, unless the key already exists in it."
- `worker` 의 `restart` 가 `never` 인 것은 목록에서 앞의 매핑이 우선하기 때문이다. "Keys in mapping nodes earlier in the sequence override keys specified in later mapping nodes." `*fast` 가 `*common` 보다 앞이다.
- `<<` 는 YAML 1.2.2 명세에 없다. YAML 1.1 때의 유형 문서(Merge Key Language-Independent Type, 2005년의 작업 초안)에 있는 태그 `!!merge` 다. 그 목록은 "The use of these tags is not mandatory." 라고 적는다 — 의무가 아니다(바로 뒤에서 쓰기를 강하게 권하기는 한다).
- js-yaml 에 `CORE_SCHEMA` 를 주면 오류 없이 읽히고, `api` 는 `{"<<": {restart: always, user: app}, "user": "root"}` 가 된다. `<<` 가 그런 이름의 보통 키가 된 것이다. js-yaml 은 병합을 기본 스키마(`DEFAULT_SCHEMA`)에만 넣었다.
- `"<<": *common` 처럼 따옴표로 적으면 병합이 아니다. 따옴표로 적은 스칼라는 문자열이라 `<<` 라는 키가 생긴다.
- `common` 과 `fast` 는 읽은 값에 그대로 남는다. 앵커를 다는 것은 값을 숨기지 않는다. 모르는 키를 거절하는 도구에서는 이 키들이 오류가 된다. Compose 명세는 `x-` 로 시작하는 키를 그런 자리로 두었다: "Compose ignores any fields that start with `x-`, this is the sole exception where Compose silently ignores unrecognized fields."

### 4. 병합은 맨 위의 키만 본다 — 뒤에 적은 `<<` 는 go-yaml v2 에서 앞의 키를 덮는다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q4 ---
PyYAML safe_load : {"base":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-a"},"one":{"args":["--port=80"],"limits":{"mem":1024},"owner":"team-a"},"three":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":null},"two":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-b"}}
js-yaml load     : {"base":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-a"},"one":{"args":["--port=80"],"limits":{"mem":1024},"owner":"team-a"},"three":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":null},"two":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-b"}}
yaml.v3 Unmarshal: {"base":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-a"},"one":{"args":["--port=80"],"limits":{"mem":1024},"owner":"team-a"},"three":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":null},"two":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-b"}}
k8s YAMLToJSON   : {"base":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-a"},"one":{"args":["--port=80"],"limits":{"mem":1024},"owner":"team-a"},"three":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":null},"two":{"args":["--verbose"],"limits":{"cpu":1,"mem":512},"owner":"team-a"}}
```

**왜 그런가**

- `one` 의 `limits` 는 `{mem: 1024}` 다. `cpu` 는 없다. 병합은 맨 위의 키 `limits` 가 이미 있는지만 보고, 있으면 `base` 의 `limits` 를 통째로 넣지 않는다. 값의 안쪽으로 들어가 합치지 않는다.
- `args` 도 통째로 바뀌어 `[--port=80]` 이다. 목록을 이어 붙이지 않는다.
- `three` 의 `owner` 는 null 이다. 빈 값은 "키가 없다"가 아니라 "값이 null 이다"라서, 병합으로 온 키를 없앨 수는 없다.
- `two` 의 `owner` 는 **같지 않다.** PyYAML · js-yaml · `yaml.v3` 는 `team-b`, `sigs.k8s.io/yaml` 은 `team-a` 다. 오류는 없다.
- `sigs.k8s.io/yaml` 이 쓰는 go-yaml v2 는 매핑의 쌍을 적힌 차례로 넣다가 `<<` 를 만난 그 자리에서 합친다. 앞에 적은 `owner: team-b` 가 먼저 들어가고, 뒤의 병합이 그것을 `team-a` 로 덮는다.
- `yaml.v3` 는 `<<` 를 기억해 두었다가 다른 쌍을 다 넣은 뒤에 합치고, PyYAML 은 병합으로 온 쌍을 맨 앞으로 옮긴다. 그래서 적은 자리와 상관없이 직접 적은 키가 남는다. 유형 문서에는 자리에 대한 말이 없다.
- 규칙: **`<<` 는 매핑의 맨 위에 한 번만 적고, 안쪽 매핑이나 목록을 조금만 바꾸려 할 때는 병합에 기대지 않는다.**

### 5. `---` 만 있는 자리는 null 문서다 — 첫 칸의 `---` 줄은 블록 안에서도 문서를 끊는다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q5 ---
all three (safe_load_all, loadAll, Decoder): [{"name":"a"}, null, {"name":"b"}, null]
input: script: |\n  echo a\n  ---\n  echo b\n
all three (safe_load_all, loadAll, Decoder): [{"script":"echo a\n---\necho b\n"}]
input: script: |\n  echo a\n---\n  echo b\n
all three (safe_load_all, loadAll, Decoder): [{"script":"echo a\n"}, "echo b"]
```

**왜 그런가**

- (가)는 문서가 **넷**이다 — `{name: a}`, null, `{name: b}`, null.
- 첫 줄의 주석은 문서가 아니다. 문서 앞의 머리말이다.
- 둘째 문서는 `---` 다음에 곧바로 `---` 가 와서 비어 있고, 넷째는 `...` 뒤의 `---` 다음에 아무것도 없어 비어 있다. 9.1.4절: "Since the existence of the document is indicated by this marker, the document itself may be completely empty." 표시 줄이 문서의 존재를 알리므로 내용이 없어도 문서다.
- 이런 문서는 파일들을 `---` 로 이어 붙이면서 표시 줄이 겹칠 때, 또는 파일 끝에 `---` 를 남길 때 생긴다. 읽는 프로그램은 null 인 문서를 건너뛰어야 한다. 건너뛰지 않으면 null 을 매핑처럼 쓰는 자리에서 오류가 난다.
- (나)는 문서가 하나이고 `script` 의 값은 `"echo a\n---\necho b\n"` 이다. 들여 쓴 `---` 는 블록 스칼라의 글자다.
- (다)는 문서가 **둘**이다 — `{script: "echo a\n"}` 과 스칼라 `"echo b"`. 오류는 없다. 줄의 첫 칸에서 시작하고 뒤에 빈칸이나 줄 끝이 오는 `---` 는 내용이 될 수 없다(9.1.2절: "the actual content lines are therefore forbidden to begin with either of these markers"). 들여쓰기를 잃은 한 줄이 스크립트를 반으로 자르고 나머지를 다른 문서로 만들었다.

### 6. 하나만 읽는 함수는 오류를 내거나 첫 문서만 준다 — 말없이 첫 문서만 주는 쪽이 더 위험하다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q6 ---
input: name: a\n---\nname: b\n
PyYAML safe_load : ERR ComposerError: expected a single document in the stream
js-yaml load     : ERR YAMLException: expected a single document in the stream, but found more
yaml.v3 Unmarshal: {"name":"a"}
k8s YAMLToJSON   : {"name":"a"}
input: name: a\nsize: 1\nname: b\nsize: 2\n
PyYAML safe_load : {"name":"b","size":2}
js-yaml load     : ERR YAMLException: duplicated mapping key
yaml.v3 Unmarshal: ERR yaml: unmarshal errors: line 3: mapping key "name" already defined at line 1 line 4: mapping key "size" already defined at line 2
k8s YAMLToJSON   : {"name":"b","size":2}
input: first: &f {k: 1}\n---\nsecond: *f\n
PyYAML safe_load_all: ERR ComposerError: found undefined alias 'f'
js-yaml loadAll     : ERR YAMLException: unidentified alias "f"
yaml.v3 Decoder loop: [{"first":{"k":1}}, {"second":{"k":1}}]
```

**왜 그런가**

- (가): PyYAML `safe_load` 와 js-yaml `load` 는 오류를 낸다(`expected a single document in the stream`). `yaml.v3` 의 `Unmarshal` 과 `YAMLToJSON` 은 `{"name":"a"}` 만 돌려주고 오류가 없다.
- 더 위험한 것은 오류를 내지 않는 쪽이다. 둘째 문서에 적은 설정이 읽히지 않았다는 것을 아무도 알리지 않는다. `yaml.go` 의 주석이 그 동작을 적어 두었다: "Unmarshal decodes the first document found within the in byte slice".
- (나)는 문서가 **하나**다. 표시 줄이 없으니 네 줄이 한 매핑이고, `name` 과 `size` 가 두 번씩 나온 중복 키다. PyYAML 과 `sigs.k8s.io/yaml` 은 뒤의 값(`b` · 2)만 남기고 오류가 없다. js-yaml 과 `yaml.v3` 는 거절한다.
- (다): `safe_load_all` 과 `loadAll` 은 둘째 문서의 `*f` 를 거절한다. `yaml.v3` 의 `Decoder` 는 받아서 `{"second":{"k":1}}` 을 낸다.
- 명세대로라면 거절이 맞다. 문서는 서로 남남이고("Each document is completely independent from the rest."), 별칭은 **그 문서 안에서** 앞에 나온 앵커만 가리킬 수 있다. `yaml.v3` 는 앵커의 표를 문서마다 비우지 않아서 받는다(`decode.go`). 거기에 기대어 쓴 파일은 PyYAML 과 js-yaml 에서 읽히지 않는다.
- `safe_load_all` 은 문서를 하나씩 건넨다. 셋째 문서가 깨진 글이면 앞의 둘을 건넨 뒤에 오류가 난다. 받는 대로 적용하는 프로그램은 둘만 적용하고 멈춘다 — 반만 적용된 상태가 남는다. 먼저 끝까지 읽어 목록으로 만든 뒤에 적용하면 피할 수 있다.

### 7. 층마다 열 배다 — 읽을 때가 아니라 풀어 쓸 때 부풀고, Go 쪽은 읽다가 멈춘다

**출력**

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

**왜 그런가**

- 세 층은 `x` 가 1000 개다. JSON 으로 풀어 쓰면 4702바이트로, 파일(130바이트)의 서른여섯 배쯤이다.
- 여섯 층은 `x` 가 백만 개이고 약 4.7MB 다. 파일은 280바이트다. 층 하나에 50바이트를 더 쓸 때마다 값이 열 배가 된다.
- PyYAML 은 읽다가 부풀지 않는다. 별칭이 같은 객체를 가리키므로 여섯 층을 읽은 뒤 목록 객체는 여섯 개뿐이다. js-yaml 도 같다.
- 부푸는 때는 값을 **풀어 쓸 때**다 — JSON 으로 쓰기, 같은 객체를 기억하지 않고 모든 항목을 도는 복사나 검사. `copy.deepcopy` 처럼 같은 객체를 기억하는 복사는 부풀지 않는다.
- go-yaml v3 와 `sigs.k8s.io/yaml` 은 세 층은 받고 네 층과 여섯 층은 거절했다(`document contains excessive aliasing`). 별칭을 풀며 한 해석이 전체 해석에서 차지하는 몫을 센다 — 해석이 40만 번 이하면 99% 까지, 400만 번 이상이면 10% 까지만 받고 그 사이는 차츰 줄인다.
- 파일 크기의 상한은 모자라다. 280바이트가 4.7MB 가 되고 층을 셋 더 쌓으면 기가바이트다. 상한은 풀린 뒤의 크기나 별칭의 양에 걸어야 한다. XML 의 엔티티 폭탄과 같은 꼴이다.

### 8. 생성기는 같은 객체에 앵커를 붙인다 — 읽었다 쓰면 병합 키는 사라진다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q8 ---
a:
  limits: &id001
    cpu: 1
b:
  limits: *id001
c:
  limits:
    cpu: 1
```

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

**왜 그런가**

- `a` 의 `limits` 에 `&id001` 이 붙고 `b` 의 `limits` 는 `*id001` 이 된다. `c` 의 `limits` 는 풀어 적힌다.
- PyYAML 이 보는 것은 값이 같은가가 아니라 **같은 객체인가**다(`id(data)`). `a` 와 `b` 는 `limits` 라는 한 객체를 함께 가리키고, `c` 의 것은 값만 같은 다른 객체다. 문자열 · 숫자 · 참거짓 · `None` 은 이 셈에서 뺀다.
- 끄는 법: PyYAML 은 `ignore_aliases` 가 늘 참을 돌려주는 `Dumper` 를 만들어 준다(둘째 출력의 둘째 묶음). js-yaml 은 `dump` 에 `noRefs: true` 를 준다.
- (나)를 읽어 다시 쓴 글에는 `<<` 도 `&b` 도 없다. 병합은 읽을 때 풀려 보통 키가 됐고, 앵커의 이름은 읽을 때 버려졌다.
- 새로 붙는 앵커는 `labels` 의 `&id001` 이다. `svc` 가 덮어쓰지 않은 `labels` 는 병합으로 온 것이라 `base` 의 것과 같은 객체이고, 생성기는 같은 객체에 앵커를 붙인다. `resources` 와 `ports` 는 `svc` 가 따로 적었으니 다른 객체다.
- 손으로 쓴 파일을 프로그램으로 읽어 고쳐 쓰면 값은 같아도 **구조가 바뀐다.** 어디가 공통이었는가는 값에 없다. 공통을 한 곳에서 고치려던 파일이 곳곳에 풀린 파일이 된다.

### 9. 오류 없이 뜻과 다른 자리가 넷이다 — 얕은 병합 · 목록 속 목록 · 뒤에 적은 `<<` · 읽히지 않은 둘째 문서

**출력**

```text
===== 명령: bash e9-config.sh =====
--- conf.yaml ---
PyYAML safe_load : ERR ComposerError: expected a single document in the stream
js-yaml load     : ERR YAMLException: expected a single document in the stream, but found more
yaml.v3 Unmarshal: {"services":{"job":{"env":["LOG=info"],"image":"job:2.0","resources":{"cpu":1,"mem":512}},"web":{"env":[["LOG=info"],"PORT=8080"],"image":"app:1.0","resources":{"cpu":2}}},"x-defaults":{"env":["LOG=info"],"image":"app:1.0","resources":{"cpu":1,"mem":512}}}
k8s YAMLToJSON   : {"services":{"job":{"env":["LOG=info"],"image":"app:1.0","resources":{"cpu":1,"mem":512}},"web":{"env":[["LOG=info"],"PORT=8080"],"image":"app:1.0","resources":{"cpu":2}}},"x-defaults":{"env":["LOG=info"],"image":"app:1.0","resources":{"cpu":1,"mem":512}}}
all three (safe_load_all, loadAll, Decoder): [{"services":{"job":{"env":["LOG=info"],"image":"job:2.0","resources":{"cpu":1,"mem":512}},"web":{"env":[["LOG=info"],"PORT=8080"],"image":"app:1.0","resources":{"cpu":2}}},"x-defaults":{"env":["LOG=info"],"image":"app:1.0","resources":{"cpu":1,"mem":512}}}, {"services":{"cron":{"image":"cron:1.0"}}}]
--- conf-fixed.yaml ---
all four         : {"services":{"cron":{"image":"cron:1.0"},"job":{"env":["LOG=info"],"image":"job:2.0","resources":{"cpu":1,"mem":512}},"web":{"env":["LOG=info","PORT=8080"],"image":"app:1.0","resources":{"cpu":2,"mem":512}}},"x-defaults":{"env":["LOG=info"],"image":"app:1.0","resources":{"cpu":1,"mem":512}}}
(exit 0)
```

**왜 그런가**

- (가) PyYAML `safe_load` 는 오류를 낸다. 문서가 둘인데 하나만 읽는 함수다. 검사 스크립트는 이 파일을 통과시키지 못한다.
- (나) `yaml.v3` 의 `Unmarshal` 과 (다) `YAMLToJSON` 은 **첫 문서만** 읽고 오류가 없다. `cron` 은 두 프로그램 어디에도 없다.
- `web` 의 `resources` 는 `{cpu: 2}` 다. 운영자는 `cpu` 만 2 로 올리려 했겠지만 병합은 맨 위의 키만 보므로 `mem: 512` 가 사라졌다.
- `web` 의 `env` 는 `[["LOG=info"], "PORT=8080"]` 이다. 별칭은 통째로 들어가서 목록 속의 목록이 됐다. 공통 변수에 하나를 보태려던 뜻과 다르다.
- `job` 의 `image` 는 (나)에서 `job:2.0`, (다)에서 `app:1.0` 이다. `<<` 를 `image` 뒤에 적었고, (다)가 쓰는 go-yaml v2 는 `<<` 를 만난 자리에서 합쳐 앞의 키를 덮는다.
- 오류 없이 뜻과 다른 자리는 넷이다 — `web.resources`(양쪽), `web.env`(양쪽), `job.image`((다)만), 읽히지 않은 `cron`(양쪽).
- `safe_load_all` 같은 끝까지 읽는 함수로는 문서 둘이 다 읽힌다(`all three` 줄). 그래도 앞의 세 자리는 그대로다.
- 고친 파일(`conf-fixed.yaml`)은 이렇게 바꾼 것이다 — `web` 의 `resources` 와 `env` 를 풀어 적고, `job` 의 `<<` 를 맨 위로 올리고, `cron` 을 같은 문서의 `services` 안으로 옮겼다. 네 파서가 같은 값을 읽었다.
- `x-defaults` 는 읽은 값에 남는다. 이 키를 모르는 키로 거절하는 도구라면 그것도 맞춰야 한다.
