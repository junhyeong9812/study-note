# config-formats/02 — YAML 의 스칼라와 암묵적 타입 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 갈래는 설정 파일에 쓰는 글 형식의 **문법과 함정**을 다룬다. 02번인 이 주제는 YAML 의 가장 작은 값인 스칼라다.
앞의 [`01 — JSON 의 문법`](../01-json-grammar-numbers-and-duplicates/2-summary.md) 은 "표준은 글자의 꼴만 정하고 값은 파서가 정한다"를 숫자와 중복 키로 보였다. JSON 에서는 그래도 문자열과 숫자가 글자로 갈렸다 — 따옴표가 있으면 문자열이다.
YAML 은 따옴표를 빼도 되게 했다. 그래서 물음이 하나 더 생긴다 — **따옴표 없는 `NO` · `010` · `1.10` · `22:22` 는 문자열인가, 다른 값인가, 그것은 누가 정하는가.** 이 주제가 그 자리를 맡는다.
뒤로는 같은 갈래의 03번(앵커 · 병합 키 · 한 파일의 여러 문서)으로 넘어간다. 들여쓰기로 짜는 매핑과 시퀀스의 구조는 여기서 다루지 않는다.

세 층은 01번의 것과 같다. 근거가 어느 층의 것인지 밝히지 않은 사실은 쓰지 않는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준 보장** | YAML 1.2.2(2021-10)가 정한 것. 옛 판의 규칙은 YAML 1.1(2005)과 그 유형 문서(Language-Independent Types, 2005년 1 ~ 2월의 작업 초안)의 것이다 | 명세 원문 인용 |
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
| 받은 값과 그 타입 | 달라지지 않음 | 같은 파서 · 같은 판 · 같은 옵션이면 같다 |
| 따옴표 없는 글자가 어떤 타입이 되는가 | **파서 · 판 · 옵션(스키마)에 따라 다르다** | (3)절 — 짐작의 규칙을 파서가 고른다 |
| 날짜로 읽은 값을 찍은 글 | 시간대에 따라 다를 수 있다 | 출력은 `TZ=UTC` 로 돌렸다 |

아래 표의 칸은 같은 글자를 네 파서에 주고 받은 값이다. 타입을 앞에 붙였고 거절하면 `ERR` 와 예외의 이름을 찍는다. 넷째 파서의 칸은 YAML 을 바꿔 낸 JSON 글자다.

```text
===== 소스: lib.sh (도우미 p-py.py · p-node.js · p-go · p-k8s 는 표준 입력을 safe_load · load · Unmarshal · YAMLToJSON 에 준다) =====
# 같은 글자를 네 파서에 준다. 칸은 파서가 받은 값(타입을 앞에)이고 거절하면 ERR 이다. p-k8s 의 칸은 바꿔 낸 JSON 글자다.
F=${F:-'%-22s| %-26s| %-24s| %-24s| %s\n'}
py()  { python3 p-py.py "$@"; }
nd()  { node p-node.js "$@"; }
gy()  { ./p-go "$@"; }
k8()  { ./p-k8s "$@"; }
row() { # $1 = 입력 글(그대로 건넨다)  $2 = 첫 칸에 찍을 글(없으면 입력)
  printf "$F" "${2:-$1}" "$(printf '%s\n' "$1" | py)" "$(printf '%s\n' "$1" | nd)" "$(printf '%s\n' "$1" | gy)" "$(printf '%s\n' "$1" | k8)"
}
head4() { printf "$F" 'input' 'PyYAML safe_load' 'js-yaml load' 'go yaml.v3 (any)' 'sigs.k8s.io/yaml -> JSON'; }
```

## 한눈에 — 쉽게 말하면

**YAML 에서 따옴표 없이 적은 글자는 "문자열"이 아니라 "파서가 타입을 짐작할 글자"다. 짐작의 규칙은 YAML 의 판과 파서마다 다르다. 그래서 같은 `NO` 가 한 프로그램에서는 거짓이고 다른 프로그램에서는 나라 이름이다. 따옴표를 붙이면(태그를 따로 적지 않는 한) 어디서나 문자열이다.**

| 비유 | 실체 |
|---|---|
| 서식의 칸에 `NO` 라고만 적어 내면 창구마다 "아니요"로도 "노르웨이"로도 읽는다. 따옴표로 묶어 내면 적힌 그대로 받는다 | 플레인 스칼라의 태그 해소 — 따옴표 없는 글자만 규칙에 대어 본다 |
| 창구마다 갖고 있는 "이렇게 생긴 글자는 숫자로 친다"는 목록 | 스키마 — 정규식과 타입의 짝 |
| 옛 목록에는 `yes` · `on` · `010`(8진) · `22:22`(60진)가 있고 새 목록에는 없다 | YAML 1.1 의 유형 문서와 YAML 1.2 의 코어 스키마 |

> **스칼라(scalar)** — 더 쪼개지지 않는 값 하나. 매핑(이름과 값의 쌍)과 시퀀스(목록)의 잎이 되는 글자다.\
> 예: `port: 8080` 에서 `port` 와 `8080` 이 둘 다 스칼라다.

> **태그(tag)** — 값의 종류를 가리키는 이름. `!!str` · `!!int` · `!!bool` 같은 것이고 적지 않으면 파서가 정한다.\
> 예: `!!str 010` 은 문자열 `"010"` 이다.

## 이 주제가 답하려는 질문

1. 스칼라를 적는 꼴 다섯 가지는 무엇이 다르고, 따옴표 없는 꼴이 담지 못하는 글자는 무엇인가.
2. 따옴표 없는 글자의 타입은 어떤 규칙으로 정해지고, 그 규칙은 YAML 1.1 과 1.2 에서 어떻게 다른가.
3. 같은 글자를 파서마다 다르게 읽는 자리는 어디이고, 어떻게 적어야 어디서나 같은 값이 되는가.

## 동작 방식

### (1) 스칼라의 다섯 꼴 — 플레인 · 작은따옴표 · 큰따옴표 · `|` · `>`

```text
===== 명령: bash e1-styles.sh =====
--- s1.yaml ---
plain: it's a "word" \n end
single: 'it''s a "word" \n end'
double: "it's a \"word\" \n end"
PyYAML : {str "plain": str "it's a \"word\" \\n end", str "single": str "it's a \"word\" \\n end", str "double": str "it's a \"word\" \n end"}
js-yaml, yaml.v3: same values
--- s2.yaml ---
literal: |
  one
  two

  three
folded: >
  one
  two

  three
PyYAML : {str "literal": str "one\ntwo\n\nthree\n", str "folded": str "one two\nthree\n"}
js-yaml, yaml.v3: same values
--- s3.yaml ---
clip: |
  text

strip: |-
  text

keep: |+
  text

PyYAML : {str "clip": str "text\n", str "strip": str "text", str "keep": str "text\n\n"}
js-yaml, yaml.v3: same values
(exit 0)
```

- 스칼라를 적는 꼴은 다섯이다. 흐름(flow) 꼴 셋(플레인 · 작은따옴표 · 큰따옴표)과 머리 글자 아래에 들여 써 적는 블록 꼴 둘(`|` 리터럴 · `>` 접힘)이다. 흐름 꼴도 여러 줄에 걸칠 수 있지만 줄바꿈은 늘 접힌다(2.3절: "All flow scalars can span multiple lines; line breaks are always folded.").
- **이스케이프가 되는 것은 큰따옴표뿐이다.** YAML 1.2.2 7.3.1절: "This is the only style capable of expressing arbitrary strings, by using “\” escape sequences." 5.7절: "escape sequences are only interpreted in double-quoted scalars." 그래서 `s1.yaml` 의 `\n` 은 플레인과 작은따옴표에서 글자 둘(`\` 와 `n`)로 남았고 큰따옴표에서만 줄바꿈이 됐다.
- 작은따옴표 안에서 바꿔 적는 것은 작은따옴표 하나뿐이다(`''`). "the “\” and “"” characters may be freely used"(7.3.2절) — 윈도우 경로나 정규식처럼 백슬래시가 많은 글에 맞는다.
- 큰따옴표의 이스케이프는 JSON 보다 많다. `"\x41"` 은 `A` 가 됐다(`v-more.sh`) — JSON 에는 없는 꼴이다.
- `|` 는 줄바꿈을 그대로 둔다. `>` 는 줄바꿈을 빈칸 하나로 잇고, 빈 줄을 만나면 줄바꿈 하나를 남긴다(6.5절: "the line break is converted to a single space"). 더 깊이 들여 쓴 줄의 줄바꿈은 잇지 않는다. `s2.yaml` 의 같은 다섯 줄이 `"one\ntwo\n\nthree\n"` 과 `"one two\nthree\n"` 이 됐다.
- ★ **끝의 줄바꿈은 머리 글자 뒤의 표시가 정한다**(8.1.1.2절). 표시가 없으면 마지막 줄바꿈 하나만 남기고(clip), `-` 는 다 떼고(strip), `+` 는 뒤의 빈 줄까지 다 남긴다(keep). `s3.yaml` 의 `text` 가 `"text\n"` · `"text"` · `"text\n\n"` 이 됐다. 비밀번호나 토큰을 `|` 로 적으면 끝에 줄바꿈이 붙는다 — 떼려면 `|-` 다.
- 블록 꼴 안에서는 `#` 도 `: ` 도 그냥 글자다(`v-more.sh`). 스크립트나 인증서처럼 여러 줄인 값을 JSON 보다 편하게 담는 까닭이다.

### (2) ★ 플레인 스칼라가 담지 못하는 글자

```text
===== 명령: bash e2-plain.sh =====
input                   | PyYAML safe_load        | js-yaml load                  | go yaml.v3 (any)        | sigs.k8s.io/yaml -> JSON
v: http://example.com/x | str "http://example.com/x"| str "http://example.com/x"    | str "http://example.com/x"| "http://example.com/x"
v: a: b                 | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
v: a #b                 | str "a"                 | str "a"                       | str "a"                 | "a"
v: a#b                  | str "a#b"               | str "a#b"                     | str "a#b"               | "a#b"
v: #b                   | null                    | null                          | null                    | null
v: - x                  | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
v: -x                   | str "-x"                | str "-x"                      | str "-x"                | "-x"
v: *.example.com        | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
v: @x                   | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
v: {{ name }}           | ERR ConstructorError    | {str "[object Object]": null} | ERR                     | ERR
v: "{{ name }}"         | str "{{ name }}"        | str "{{ name }}"              | str "{{ name }}"        | "{{ name }}"
v: 'a: b #c'            | str "a: b #c"           | str "a: b #c"                 | str "a: b #c"           | "a: b #c"
(exit 0)
```

- 플레인은 가장 읽기 좋고 가장 좁다. 7.3.3절: "the most readable, most limited and most context sensitive style".
- **`: `(쌍점과 빈칸)와 ` #`(빈칸과 샵)을 담지 못한다.** "Plain scalars must never contain the “: ” and “ #” character combinations." 빈칸이 없으면 된다 — `http://example.com/x` 와 `a#b` 는 그대로였다.
- ★ **` #` 뒤는 오류 없이 사라진다.** `v: a #b` 는 네 파서에서 `"a"` 였다. 빈칸 뒤에 `#` 이 든 비밀번호를 따옴표 없이 적으면 앞부분만 남는다. `v: #b` 는 값이 아예 없어 `null` 이 됐다.
- `: ` 가 든 글(`v: a: b`)은 네 파서가 거절했다. 이쪽은 곧바로 드러난다.
- **첫 글자로 올 수 없는 글자가 있다.** "Plain scalars must not begin with most indicators". `*` 는 별칭의 표시(이 갈래 03번)라서 `*.example.com` 이 거절됐고, `@` 는 뒷날을 위해 비워 둔 글자라("reserved for future use" — 5.3절) 거절됐다. `-` · `?` · `:` 은 뒤에 빈칸이 없으면 된다(`-x`).
- ★ **`{` 로 시작하면 플로 매핑이다.** 템플릿의 `{{ name }}` 을 따옴표 없이 값 자리에 두면 "매핑을 키로 가진 매핑"이 된다. PyYAML 은 `ConstructorError`(found unhashable key)로, Go 쪽 둘도 오류로 멈췄다. js-yaml 은 **받았다** — 키가 `"[object Object]"` 인 객체가 됐다(이 PC의 관찰). 따옴표로 묶으면 넷 다 문자열이다.
- 막히면 따옴표로 묶는다. 작은따옴표 안에서는 `: ` 도 ` #` 도 글자다(마지막 줄).

### (3) ★ 태그 해소 — 따옴표 없는 글자만 타입을 짐작한다

```text
===== 명령: bash e3-schema.sh =====
input: v: [NO, 010, 0o10, 1e3, 2001-12-14, ~, true, "true"]
--- default loaders ---
PyYAML safe_load          : [bool false, int 8, str "0o10", str "1e3", date 2001-12-14, null, bool true, str "true"]
js-yaml load              : [str "NO", number 10, number 8, number 1000, Date 2001-12-14T00:00:00.000Z, null, bool true, str "true"]
go yaml.v3 (any)          : [str "NO", int 8, int 8, float64 1000, time 2001-12-14T00:00:00Z, null, bool true, str "true"]
sigs.k8s.io/yaml -> JSON  : [false,8,8,1000,"2001-12-14",null,true,"true"]
--- other schemas ---
PyYAML BaseLoader         : ['NO', '010', '0o10', '1e3', '2001-12-14', '~', 'true', 'true']
js-yaml FAILSAFE_SCHEMA   : ["NO","010","0o10","1e3","2001-12-14","~","true","true"]
js-yaml JSON_SCHEMA       : ["NO",10,8,1000,"2001-12-14",null,true,"true"]
js-yaml CORE_SCHEMA       : ["NO",10,8,1000,"2001-12-14",null,true,"true"]
--- a %YAML 1.2 directive in front ---
PyYAML safe_load          : [bool false, int 8, str "0o10", str "1e3", date 2001-12-14, null, bool true, str "true"]
js-yaml load              : [str "NO", number 10, number 8, number 1000, Date 2001-12-14T00:00:00.000Z, null, bool true, str "true"]
go yaml.v3 (any)          : ERR
sigs.k8s.io/yaml -> JSON  : ERR
--- explicit tags ---
input         | PyYAML safe_load  | js-yaml load    | go yaml.v3 (any)  | sigs.k8s.io/yaml -> JSON
v: !!str 010  | str "010"         | str "010"       | str "010"         | "010"
v: !!int "10" | int 10            | number 10       | int 10            | 10
v: !!float 1  | float 1.0         | number 1        | float64 1         | 1
(exit 0)
```

- 파서는 태그를 적지 않은 값에 임시 표시를 붙인다. 3.3.2절: "nodes lacking an explicit tag are given a non-specific tag: “!” for non-plain scalars and “?” for all other nodes." **따옴표나 블록 꼴로 적은 스칼라는 `!` — 문자열이다. 플레인 스칼라는 `?` — 규칙에 대어 보고 정한다.** 목록의 마지막 두 칸(`true` 와 `"true"`)이 이 차이다.
- `?` 를 푸는 규칙의 묶음이 **스키마**다. 10장: "A YAML schema is a combination of a set of tags and a mechanism for resolving non-specific tags." 명세는 셋을 권한다.
  - **페일세이프** — 타입을 짐작하는 규칙이 없다. 명세의 글로는 `!` 만 문자열로 정하고 `?` 는 풀지 않은 채 둔다("All nodes with the “?” non-specific tag are left unresolved." — 10.1.2절). 구현은 그것을 문자열로 내준다 — PyYAML 의 `BaseLoader` 와 js-yaml 의 `FAILSAFE_SCHEMA` 에서 여덟 칸이 다 문자열로 나왔다(`~` 와 `true` 까지).
  - **JSON** — `null` · `true` · `false` 와 JSON 꼴의 숫자만 알아본다.
  - **코어** — JSON 스키마에 사람이 쓰기 좋은 꼴을 더한 것. "This is the recommended default schema that YAML processor should use unless instructed otherwise."(10.3절) 맞는 정규식이 없으면 문자열이다.
- 코어 스키마의 정규식은 10.3.2절의 표에 있다 — null 은 `null | Null | NULL | ~` 와 빈 값, 참거짓은 `true | True | TRUE | false | False | FALSE`, 정수는 `[-+]? [0-9]+` · `0o [0-7]+` · `0x [0-9a-fA-F]+`, 실수는 소수점이나 지수가 붙은 꼴과 `.inf` · `.nan` 이다.
- ★ **"should" 라서 파서마다 기본 규칙이 다르다.** 같은 한 줄을 기본 설정의 네 파서가 넷으로 읽었다. PyYAML 은 스스로를 "a complete YAML 1.1 parser" 라 적고 1.1 의 규칙으로 읽는다. js-yaml 은 "YAML 1.2 parser" 다. go-yaml v3 는 그 사이다: "supports most of YAML 1.2, but preserves some behavior from 1.1 for backwards compatibility". `sigs.k8s.io/yaml` 은 옛 go-yaml(v2)로 읽어 JSON 으로 바꾼다.
- js-yaml 의 `JSON_SCHEMA` 가 `010` 과 `0o10` 을 숫자로 읽은 것은 명세의 JSON 스키마보다 너그러운 것이다. README 가 그렇게 적는다: "JS-YAML **does not** support schema-specific tag resolution restrictions."
- **파일 머리에 판을 적어도 규칙은 바뀌지 않았다.** `%YAML 1.2` 를 붙여도 PyYAML 은 여전히 `NO` 를 거짓으로 읽었다. Go 쪽 둘은 문서를 거절했다(`yaml: found incompatible YAML document` — `v-more.sh`). 명세는 1.2 처리기가 이 지시문을 받아야 한다고 적는다(6.8.1절) — 거절과 무시는 이 PC의 관찰이다.
- 태그를 직접 적으면 짐작이 없다. `!!` 는 `tag:yaml.org,2002:` 의 줄임이고(6.8.2.1절) `!!str 010` 은 넷 다 문자열 `"010"` 이었다. 손으로 쓰는 설정에서는 따옴표가 같은 일을 더 짧게 한다.

### (4) ★ 참거짓과 null — `NO` 는 거짓인가 나라 이름인가

```text
===== 명령: bash e4-bool-null.sh =====
input       | PyYAML safe_load  | js-yaml load    | go yaml.v3 (any)  | sigs.k8s.io/yaml -> JSON
v: true     | bool true         | bool true       | bool true         | true
v: True     | bool true         | bool true       | bool true         | true
v: tRuE     | str "tRuE"        | str "tRuE"      | str "tRuE"        | "tRuE"
v: yes      | bool true         | str "yes"       | str "yes"         | true
v: NO       | bool false        | str "NO"        | str "NO"          | false
v: on       | bool true         | str "on"        | str "on"          | true
v: y        | str "y"           | str "y"         | str "y"           | true
v: ~        | null              | null            | null              | null
v: null     | null              | null            | null              | null
v: Null     | null              | null            | null              | null
v:          | null              | null            | null              | null
v: ""       | str ""            | str ""          | str ""            | ""
v: 'yes'    | str "yes"         | str "yes"       | str "yes"         | "yes"
--- a list of country codes ---
PyYAML : [str "DE", str "FR", bool false, str "SE"]
js-yaml: [str "DE", str "FR", str "NO", str "SE"]
yaml.v3: [str "DE", str "FR", str "NO", str "SE"]
k8s    : ["DE","FR",false,"SE"]
(exit 0)
```

- **YAML 1.2 의 코어 스키마에서 참거짓은 `true` 와 `false` 뿐이다**(대소문자 세 꼴씩). `tRuE` 는 어느 파서에서도 문자열이었다.
- **YAML 1.1 의 유형 문서에서는 스물두 낱말이다.** 정규식이 `y|Y|yes|Yes|YES|n|N|no|No|NO|true|…|on|On|ON|off|Off|OFF` 다. 1.2.2 의 1.2절(YAML History)은 1.2 가 한 일을 이렇게 적는다: "It also removed many of the problematic implicit typing recommendations."
- 그래서 `yes` · `NO` · `on` 은 PyYAML 과 `sigs.k8s.io/yaml` 에서 참거짓이고 js-yaml 과 `yaml.v3`(`any` 에 받을 때)에서 문자열이었다. 나라 코드의 목록에서 노르웨이만 `false` 가 된 아래 네 줄이 그 결과다.
- **1.1 을 따르는 파서끼리도 같지 않다.** `y` 와 `n` 은 유형 문서의 정규식에 있지만 PyYAML 의 정규식에는 없고(`resolver.py` — `yes|Yes|YES|no|No|NO|true|…`), go-yaml v2 의 표에는 있다(`resolve.go` — `"y", "Y", "yes", "Yes", "YES"`). `v: y` 가 PyYAML 에서 문자열, `sigs.k8s.io/yaml` 에서 `true` 인 까닭이다.
- 쿠버네티스의 문서는 이 자리를 이렇게 적는다: "Use only true or false. Don't write yes, no, on or off. They might work in one version of YAML but break in another. To be safe, quote anything that looks like a Boolean (for example "yes")."
- ★ **오류는 읽을 때 나지 않는다.** `country: NO` 를 PyYAML 로 읽으면 `False` 가 조용히 들어오고, 그 값에 문자열의 메서드를 부르는 자리에서야 `AttributeError` 가 났다(`v-more.sh`). 값을 그대로 저장하거나 견주기만 하는 코드라면 끝까지 오류가 없다.
- **null 은 네 파서가 같았다.** `~` · `null` · `Null` 과 **빈 값**이 null 이다. `v:` 와 `v: ""` 는 다르다 — 앞은 null, 뒤는 빈 문자열. 키가 아예 없는 것과도 다르다: PyYAML 에서 `d.get("a", "default")` 는 값이 비어 있는 키 `a` 에 기본값이 아니라 `None` 을 돌려줬다(`v-more.sh`).

### (5) ★ 숫자 — 8진 · 60진 · 지수 · 버전 번호

```text
===== 명령: bash e5-numbers.sh =====
input                   | PyYAML safe_load          | js-yaml load               | go yaml.v3 (any)           | sigs.k8s.io/yaml -> JSON
v: 010                  | int 8                     | number 10                  | int 8                      | 8
v: 0o10                 | str "0o10"                | number 8                   | int 8                      | 8
v: 0888                 | str "0888"                | number 888                 | float64 888                | 888
v: 0x1F                 | int 31                    | number 31                  | int 31                     | 31
v: 1_000                | int 1000                  | number 1000                | int 1000                   | 1000
v: 1.0                  | float 1.0                 | number 1                   | float64 1                  | 1
v: 1e3                  | str "1e3"                 | number 1000                | float64 1000               | 1000
v: 1.5e+3               | float 1500.0              | number 1500                | float64 1500               | 1500
v: 3.10                 | float 3.1                 | number 3.1                 | float64 3.1                | 3.1
v: 1.2.3                | str "1.2.3"               | str "1.2.3"                | str "1.2.3"                | "1.2.3"
v: 22:22                | int 1342                  | str "22:22"                | str "22:22"                | "22:22"
v: 190:20:30.15         | float 685230.15           | str "190:20:30.15"         | str "190:20:30.15"         | "190:20:30.15"
v: .inf                 | float inf                 | number Infinity            | float64 +Inf               | ERR
v: 12345678901234567890 | int 12345678901234567890  | number 12345678901234567000| uint64 12345678901234567890| 12345678901234567890
v: 1e400                | str "1e400"               | number Infinity            | str "1e400"                | "1e400"
(exit 0)
```

- **앞의 0 은 판에 따라 뜻이 다르다.** 1.1 의 유형 문서에서 정수의 8진 꼴은 `[-+]?0[0-7_]+` 다 — `010` 은 8 이다. 1.2 의 코어 스키마에서 8진은 `0o [0-7]+` 이고, `010` 은 10진 꼴 `[-+]? [0-9]+` 에 맞아 10 이다. 표의 첫 두 줄이 그대로 갈렸다: PyYAML 은 `010` 을 8 로 읽고 `0o10` 을 문자열로 두었으며, js-yaml 은 10 과 8 로 읽었다.
- go-yaml v3 는 둘 다 8 로 읽었다. README: "Octals encode and decode as _0777_ per YAML 1.1, rather than _0o777_ as specified in YAML 1.2, because most parsers still use the old format. Octals in the _0o777_ format are supported though".
- ★ **8 이나 9 가 들면 또 달라진다.** `0888` 은 8진 꼴이 아니라서 PyYAML 에서 **문자열**이 됐다(1.1 의 10진 꼴은 `0|[1-9][0-9_]*` 라 앞의 0 을 받지 않는다). 같은 까닭으로 `07` 은 정수 7, `08` 과 `09` 는 문자열이었다(`v-more.sh`). 달이나 우편번호를 따옴표 없이 적으면 값에 따라 타입이 바뀐다.
- **지수 꼴도 갈린다.** PyYAML 은 `1e3` 을 문자열로 읽었다. 그 정규식이 소수점과 지수의 부호를 요구하기 때문이다(`[-+]?(?:[0-9][0-9_]*)\.[0-9_]*(?:[eE][-+][0-9]+)?`) — `1.5e+3` 은 실수가 됐다. 코어 스키마의 실수 꼴은 둘 다 요구하지 않는다.
- ★ **버전 번호는 실수가 된다.** `3.10` 은 네 파서에서 다 `3.1` 이었다. 이것은 판의 차이가 아니다 — 1.1 과 1.2 어느 규칙으로도 실수의 꼴이다. `[3.9, 3.10, 3.11]` 은 `3.9, 3.1, 3.11` 이 됐다(`v-more.sh`). 점이 둘인 `1.2.3` 은 네 파서에서 문자열이었다 — 코어 스키마와 PyYAML 의 실수 꼴은 점을 하나만 받는다(1.1 유형 문서의 정규식은 `\.[0-9.]*` 라 글자대로면 `1.2.3` 도 맞는다).
- **`22:22` 는 1.1 에서 60진수다.** 유형 문서: "Using “:” allows expressing integers in base 60". PyYAML 은 `22:22` 를 1342(22 × 60 + 22)로, `190:20:30.15` 를 `685230.15` 로 읽었다. 1.2 에는 없다 — go-yaml 의 README 는 "Does not support base-60 floats. These are gone from YAML 1.2" 라 적는다.
- Compose 명세가 포트를 따옴표로 묶으라고 하는 까닭이 이것이다: "`HOST:CONTAINER` should always be specified as a (quoted) string, to avoid conflicts with yaml base-60 float." 쌍점 뒤가 60 이상이면 꼴에 맞지 않아 `80:80` 과 `8080:80` 은 PyYAML 에서도 문자열이었다(`v-more.sh`) — **값에 따라 걸리기도 하고 안 걸리기도 한다.**
- 숫자가 된 뒤의 일은 01번과 같다. 20자리 정수는 js-yaml 에서 끝자리가 바뀌었고(배정밀도), `.inf` 는 JSON 에 적을 꼴이 없어 `sigs.k8s.io/yaml` 이 거절했다([`01`](../01-json-grammar-numbers-and-duplicates/2-summary.md) (4) · (5)절).
- 밑줄(`1_000`)은 1.1 의 꼴이다("Any “_” characters in the number are ignored"). 코어 스키마에는 없는데 js-yaml 과 `yaml.v3` 도 1000 으로 읽었다(이 PC의 관찰).

### (6) 날짜와 키 — 키도 스칼라다

```text
===== 명령: bash e6-dates-keys.sh =====
input                  | PyYAML safe_load            | js-yaml load                   | go yaml.v3 (any)           | sigs.k8s.io/yaml -> JSON
v: 2001-12-14          | date 2001-12-14             | Date 2001-12-14T00:00:00.000Z  | time 2001-12-14T00:00:00Z  | "2001-12-14"
v: 2001-12-14 21:59:43 | datetime 2001-12-14T21:59:43| Date 2001-12-14T21:59:43.000Z  | time 2001-12-14T21:59:43Z  | "2001-12-14 21:59:43"
v: 2001-2-3            | str "2001-2-3"              | str "2001-2-3"                 | time 2001-02-03T00:00:00Z  | "2001-2-3"
v: 12:30:45            | int 45045                   | str "12:30:45"                 | str "12:30:45"             | "12:30:45"
v: 2001-13-45          | ERR ValueError              | Date 2002-02-14T00:00:00.000Z  | str "2001-13-45"           | "2001-13-45"
--- keys ---
input                             | PyYAML safe_load        | js-yaml load           | go yaml.v3 (any)                      | sigs.k8s.io/yaml -> JSON
on: push                          | {bool true: str "push"} | {str "on": str "push"} | {str "on": str "push"}                | {"true":"push"}
NO: 1                             | {bool false: int 1}     | {str "NO": number 1}   | {str "NO": int 1}                     | {"false":1}
1: a                              | {int 1: str "a"}        | {str "1": str "a"}     | {int 1: str "a"}                      | {"1":"a"}
null: a                           | {null: str "a"}         | {str "null": str "a"}  | {null: str "a"}                       | ERR
"on": push                        | {str "on": str "push"}  | {str "on": str "push"} | {str "on": str "push"}                | {"on":"push"}
{yes: 1, on: 2, true: 3, True: 4} | {bool true: int 4}      | ERR YAMLException      | {bool true: int 4, str "on": int 2, str "yes": int 1}| {"true":4}
(exit 0)
```

- **코어 스키마에는 날짜가 없다.** 10.3.2절의 표에 날짜의 정규식이 없으니 1.2 의 규칙으로는 `2001-12-14` 가 문자열이다. 날짜는 1.1 의 유형 문서(`!!timestamp`)에 있다.
- 그런데 기본 설정의 세 파서가 날짜로 읽었다. PyYAML 은 `datetime.date` 로(문서의 표: `!!timestamp` → `datetime.datetime`), js-yaml 은 `Date` 로(기본인 `DEFAULT_SCHEMA` 는 "all supported YAML types" 이고 `CORE_SCHEMA` 로 바꾸면 문자열이다 — (3)절의 출력), `yaml.v3` 는 `time.Time` 으로 읽었다. `sigs.k8s.io/yaml` 만 문자열로 냈다.
- 날짜처럼 생겼지만 날짜가 아닌 글에서 셋이 다 달랐다(`2001-13-45`). PyYAML 은 `ValueError` 로 **파일 전체의 읽기가 실패했고**, js-yaml 은 오류 없이 2002-02-14 로 넘겨 읽었으며, `yaml.v3` 는 문자열로 두었다(이 PC의 관찰).
- `12:30:45` 는 시각이 아니다. PyYAML 에서는 (5)절의 60진 정수 45045 이고 나머지에서는 문자열이다.
- ★ **키도 스칼라라서 같은 규칙을 탄다.** `on: push` 의 키는 PyYAML 에서 `True` 였다 — `d["on"]` 으로는 찾을 수 없다. `sigs.k8s.io/yaml` 은 JSON 의 이름이 문자열뿐이라 `"true"` 로 바꿔 냈다. js-yaml 은 자바스크립트의 객체에 담으면서 숫자 키 `1` 을 `"1"` 로 만들었다.
- **글자가 다른 키들이 한 키로 합쳐진다.** `{yes: 1, on: 2, true: 3, True: 4}` 는 PyYAML 에서 키 하나(`True: 4`)만 남았고 오류가 없었다. js-yaml 은 `true` 와 `True` 가 겹친다고 거절했고, `yaml.v3` 는 키 셋을 남겼다. 01번의 중복 키가 여기서는 **타입을 짐작한 뒤에** 생긴다.

### (7) ★ 받는 그릇이 정해져 있을 때 — 그릇이 짐작을 고치기도, 값을 바꾸기도 한다

```text
===== 명령: bash e7-typed.sh =====
struct: Enabled bool / Name string / Version string / Mode int
--- enabled: yes ---
yaml.v3 Unmarshal      : "{Enabled:true Name: Version: Mode:0}"
k8s yaml.Unmarshal     : "{Enabled:true Name: Version: Mode:0}"
k8s YAMLToJSON -> json : {"enabled":true}  "{Enabled:true Name: Version: Mode:0}"
--- name: NO ---
yaml.v3 Unmarshal      : "{Enabled:false Name:NO Version: Mode:0}"
k8s yaml.Unmarshal     : "{Enabled:false Name:false Version: Mode:0}"
k8s YAMLToJSON -> json : {"name":false}  ERR json: cannot unmarshal bool into Go struct field Conf.name of type string
--- version: 1.10 ---
yaml.v3 Unmarshal      : "{Enabled:false Name: Version:1.10 Mode:0}"
k8s yaml.Unmarshal     : "{Enabled:false Name: Version:1.1 Mode:0}"
k8s YAMLToJSON -> json : {"version":1.1}  ERR json: cannot unmarshal number into Go struct field Conf.version of type string
--- version: "1.10" ---
yaml.v3 Unmarshal      : "{Enabled:false Name: Version:1.10 Mode:0}"
k8s yaml.Unmarshal     : "{Enabled:false Name: Version:1.10 Mode:0}"
k8s YAMLToJSON -> json : {"version":"1.10"}  "{Enabled:false Name: Version:1.10 Mode:0}"
(exit 0)
```

- 위 절들의 `yaml.v3` 칸은 `any` 에 받은 것이다. 타입이 정해진 구조체에 받으면 **그릇의 타입이 짐작에 끼어든다.**
- go-yaml v3 의 README: "YAML 1.1 bools (_yes/no, on/off_) are supported as long as they are being decoded into a typed bool value. Otherwise they behave as a string." `enabled: yes` 는 `bool` 칸에 `true` 로, `name: NO` 는 `string` 칸에 `"NO"` 로 들어갔다.
- `string` 칸에 받은 `version: 1.10` 은 `yaml.v3` 에서 글자 그대로 `"1.10"` 이었다(이 PC의 관찰).
- ★ **`sigs.k8s.io/yaml` 의 `Unmarshal` 은 오류 없이 바뀐 값을 넣었다.** `name: NO` 가 `"false"` 로, `version: 1.10` 이 `"1.1"` 로 들어갔다. 이 라이브러리는 YAML 을 먼저 값으로 읽고(거기서 `NO` 는 이미 거짓이고 `1.10` 은 이미 1.1 이다) JSON 으로 바꾼 뒤 구조체에 넣는다. README: "this library first converts YAML to JSON using go-yaml and then uses `json.Marshal` and `json.Unmarshal`". 그릇이 `string` 이면 참거짓과 숫자를 글자로 바꿔 넣는다(`yaml.go` 의 주석: "If yamlObj is a number or a boolean, check if jsonTarget is a string - if so, coerce").
- 같은 라이브러리의 `YAMLToJSON` 으로 JSON 글자만 만들어 `encoding/json` 에 주면 **오류가 난다** — `cannot unmarshal bool into Go struct field Conf.name of type string`. JSON 에서는 `false` 와 `"false"` 가 글자로 갈리기 때문이다. 같은 YAML 이 받는 길에 따라 "바뀐 값" 또는 "타입 오류"가 된다.
- **`string` 칸에서는 어느 길이든 따옴표를 붙인 줄이 같았다**(마지막 묶음). 문자열이어야 하는 값은 쓰는 쪽에서 따옴표로 정한다. 거꾸로 `bool` 칸에 `enabled: "yes"` 를 주면 `yaml.v3` 는 따옴표가 있어도 참으로 받았고 나머지 두 길은 오류를 냈다(`v-more.sh` — 이 PC의 관찰).

### (8) ★ 쓰는 쪽 — 생성기는 어느 파서의 규칙으로 따옴표를 붙이는가

```text
===== 명령: bash e8-writers.sh =====
the nine strings: NO y 010 0o10 1e3 1.10 22:22 2001-12-14 null
PyYAML safe_dump  | js-yaml dump      | go yaml.v3 Marshal
a: 'NO'           | a: 'NO'           | a: "NO"
b: y              | b: 'y'            | b: "y"
c: '010'          | c: '010'          | c: "010"
d: 0o10           | d: '0o10'         | d: "0o10"
e: 1e3            | e: '1e3'          | e: "1e3"
f: '1.10'         | f: '1.10'         | f: "1.10"
g: '22:22'        | g: '22:22'        | g: "22:22"
h: '2001-12-14'   | h: '2001-12-14'   | h: "2001-12-14"
i: 'null'         | i: 'null'         | i: "null"
--- the three lines PyYAML wrote without quotes, read back ---
input     | PyYAML safe_load  | js-yaml load    | go yaml.v3 (any)  | sigs.k8s.io/yaml -> JSON
v: y      | str "y"           | str "y"         | str "y"           | true
v: 0o10   | str "0o10"        | number 8        | int 8             | 8
v: 1e3    | str "1e3"         | number 1000     | float64 1000      | 1000
--- files written by js-yaml and yaml.v3, read back by the four ---
out-node.yaml: parsers that read a non-string value = 0 of 4
out-go.yaml: parsers that read a non-string value = 0 of 4
(exit 0)
```

- 프로그램이 문자열을 YAML 로 쓸 때도 같은 물음이 돈다. 문자열 `"NO"` 를 따옴표 없이 쓰면 읽는 쪽이 참거짓으로 읽을 수 있으니, 생성기는 "다른 타입으로 읽힐 글자"에 따옴표를 붙인다.
- ★ **PyYAML 은 자기 규칙(1.1)으로만 가린다.** `NO` · `010` · `22:22` 에는 따옴표를 붙였고 `y` · `0o10` · `1e3` 은 그대로 썼다 — PyYAML 에게는 셋이 문자열이기 때문이다. 그 글을 js-yaml 과 `yaml.v3` 는 8 과 1000 으로, `sigs.k8s.io/yaml` 은 `true` 로 읽었다. **PyYAML 로 쓰고 PyYAML 로 다시 읽으면 같다는 것은 다른 파서에 대한 근거가 못 된다.**
- js-yaml 은 옛 규칙까지 헤아려 붙인다. `y` 와 `NO` 에도 따옴표가 붙었다. README 의 `noCompatMode`: "if `true` don't try to be compatible with older yaml versions. Currently: don't quote "yes", "no" and so on, as required for YAML 1.1". 이 옵션을 켜니 `NO` · `y` · `on` 이 따옴표 없이 나왔다(`v-more.sh`).
- `yaml.v3` 의 `Marshal` 은 아홉 개를 다 큰따옴표로 썼다. js-yaml 과 `yaml.v3` 가 쓴 글은 네 파서가 다 문자열로 읽었다(아래 두 줄 — 문자열이 아닌 값을 읽은 파서가 0).
- 01번의 문장이 여기서도 선다 — 받을 때는 너그러워도 쓸 때는 좁게 쓴다. 쓰는 쪽이 알아야 하는 것은 자기 규칙이 아니라 **읽을 파서들의 규칙**이다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `글자` (플레인) | 이스케이프 없음. `: ` 와 ` #` 을 담지 못하고 지시 글자로 시작하지 못한다. **타입을 짐작한다** | 표준(7.3.3 · 3.3.2절) |
| `'글자'` | 바꿔 적는 것은 `''` 뿐. 태그를 따로 적지 않으면 문자열 | 표준(7.3.2절) |
| `"글자"` | `\n` · `\t` · `\x41` · `\u00e9` 같은 이스케이프. 태그를 따로 적지 않으면 문자열 | 표준(7.3.1 · 5.7절) |
| `\|` · `\|-` · `\|+` | 리터럴 블록. 줄바꿈 그대로. 끝 줄바꿈은 하나 · 없음 · 다 | 표준(8.1.2 · 8.1.1.2절) |
| `>` · `>-` · `>+` | 접힘 블록. 줄바꿈을 빈칸으로 잇는다 | 표준(8.1.3 · 6.5절) |
| `!!str` · `!!int` · `!!float` · `!!bool` · `!!null` | 태그를 직접 적는다. 짐작을 하지 않는다 | 표준(6.8.2.1절의 `!!` · 10장) |
| `true` · `false` / `null` · `~` · 빈 값 | 1.2 코어 스키마의 참거짓과 null | 표준(10.3.2절) |
| `yes` · `no` · `on` · `off` · `y` · `n` / `010` / `22:22` / `1_000` | 1.1 유형 문서의 참거짓 · 8진 · 60진 · 밑줄 | 옛 판(1.1) — 받는가는 구현 |
| `yaml.load(s, Loader=yaml.BaseLoader)` · `load(s, {schema: FAILSAFE_SCHEMA})` | 스칼라를 다 문자열로 읽는다 | 구현(PyYAML · js-yaml) |

## 어디서 틀리나

### 1. ★ 문자열이어야 하는 값을 따옴표 없이 적는다

- `NO` · `yes` · `on` · `010` · `1.10` · `22:22` · `2001-12-14` · `1e3` 은 파서에 따라 참거짓 · 숫자 · 날짜가 된다((4) ~ (6)절). 읽을 때 오류가 없고 값만 바뀐다.
- 나라 코드 · 버전 · 포트 쌍 · 우편번호 · 해시처럼 **계산하지 않을 값은 따옴표로 묶는다.** 참거짓은 `true` 와 `false` 만 쓴다.

### 2. ★ "내 도구로 읽어 보니 맞다"

- 짐작의 규칙은 파서마다 다르다((3)절). PyYAML 로 확인한 파일을 Go 로 쓴 서비스가 읽고, js-yaml 로 만든 파일을 PyYAML 이 읽는다.
- 확인은 **그 파일을 읽을 프로그램의 파서**로 한다. 손으로 쓴 글이 따옴표에 기대고 있으면 파서가 달라도 같다.

### 3. ` #` 과 `: ` 이 든 값 · 블록 끝의 줄바꿈

- 빈칸 뒤의 `#` 은 주석의 시작이라 값이 잘린다((2)절). `|` 로 적은 값에는 끝에 줄바꿈이 붙는다((1)절).
- 비밀값 · 주소 · 문장은 따옴표로 묶고, 한 줄짜리 값에 블록 꼴을 쓸 때는 `|-` 로 적는다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 이스케이프는 큰따옴표에서만 풀린다 · 플레인은 `: ` 와 ` #` 을 담지 못한다 | **표준 보장** | YAML 1.2.2 5.7 · 7.3.3절 |
| 따옴표로 적은 스칼라는 문자열로, 플레인 스칼라는 스키마의 규칙으로 정한다 | **표준 보장** | 3.3.2 · 10장 |
| 코어 스키마의 참거짓은 `true` · `false` 뿐이고 8진은 `0o`, 날짜와 60진은 없다 | **표준 보장** | 10.3.2절 |
| 코어 스키마를 기본으로 쓴다 | **표준의 권고**(should) | 10.3절 |
| `yes` · `on` · `010` · `22:22` · 날짜를 참거짓 · 8 · 1342 · 날짜로 읽는다 | **구현(PyYAML 6.0.1 — YAML 1.1)** | `resolver.py` · (4) ~ (6)절 |
| `yes` 는 `bool` 칸에 받을 때만 참이다 · `0777` 은 8진이다 | **구현(go-yaml v3)** | README 의 Compatibility |
| `string` 칸에 참거짓과 숫자를 글자로 바꿔 넣는다 | **구현(`sigs.k8s.io/yaml` 1.6.0)** | `yaml.go` 의 주석 · (7)절 |
| `y` 가 PyYAML 에서 문자열이고 go-yaml v2 에서 참이다 | **구현**(두 소스의 표가 다르다) | `resolver.py` · `resolve.go` |
| Go 쪽 둘이 `%YAML 1.2` 를 거절한다 · js-yaml 이 `{{ name }}` 을 받는다 · `yaml.v3` 가 `0888` 을 `float64` 로 읽는다 | **이 PC의 관찰** | (2) · (3) · (5)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 참거짓 · 개수 · 시간(초) 같은 진짜 숫자와 참거짓 | 플레인(`true` · `30`) | 어느 규칙으로도 같은 값이다 |
| 나라 코드 · 버전 · 포트 쌍 · 날짜 글자 · 앞에 0 이 붙는 번호 | 따옴표 | 플레인은 파서에 따라 다른 타입이 된다 |
| 백슬래시가 많은 글(경로 · 정규식) | 작은따옴표 | 이스케이프가 없다 |
| 줄바꿈 · 탭 같은 글자를 값에 넣어야 한다 | 큰따옴표 | 이스케이프가 되는 것은 이것뿐이다 |
| 여러 줄의 스크립트 · 인증서 | `\|`(끝 줄바꿈이 싫으면 `\|-`) | 줄바꿈과 `#` · `: ` 가 그대로 남는다 |
| 프로그램이 쓰고 프로그램이 읽는다 | JSON([`01`](../01-json-grammar-numbers-and-duplicates/2-summary.md)) | 문자열과 다른 값이 글자로 갈린다 |

## 핵심 문장

- 따옴표 없는 스칼라는 문자열이 아니라 **타입을 짐작할 글자**다. 따옴표를 붙이면(태그를 따로 적지 않는 한) 어디서나 문자열이다.
- 짐작의 규칙(스키마)은 파서가 고른다. 명세는 코어 스키마를 권할 뿐이고, 흔한 파서들의 기본은 서로 다르다.
- YAML 1.1 의 규칙에는 `yes` · `no` · `on` · `off`, 앞의 0 으로 적는 8진, 쌍점으로 적는 60진, 날짜가 있다. 1.2 의 코어 스키마에는 없다.
- `3.10` 은 어느 규칙으로도 `3.1` 이다.
- 키도 스칼라다. `on` · `NO` · `1` 같은 키는 문자열이 아닐 수 있다.
- ` #` 뒤는 사라지고, `|` 뒤에는 줄바꿈이 붙는다.
- 생성기는 자기 규칙으로 따옴표를 붙인다. 한 라이브러리로 쓰고 읽어 같았다는 것은 다른 파서에 대한 근거가 아니다.

## 관련 자료

- [`../README.md`](../README.md) — 설정 형식 주제 목록(이 주제는 02번)
- [`01-json-grammar-numbers-and-duplicates`](../01-json-grammar-numbers-and-duplicates/2-summary.md) — 숫자의 정밀도 · 중복 키 · "파서가 읽었으니 맞다"
- [`cs/security/23-deserialization-and-parser-attacks`](../../../cs/security/23-deserialization-and-parser-attacks/2-summary.md) — 태그로 임의의 객체를 만드는 로더의 위험(SnakeYAML 의 `Constructor()`). 이 주제는 `safe_load` 의 범위만 본다
- [`cs/language/03-parsing-grammars-ast`](../../../cs/language/03-parsing-grammars-ast/2-summary.md) — 두 파서가 같은 글을 다르게 읽을 때
- [`cs/reliability/56-configuration-change-safety`](../../../cs/reliability/56-configuration-change-safety/2-summary.md) — 설정을 바꿀 때의 검사와 단계 적용
- [YAML 1.2.2](https://yaml.org/spec/1.2.2/)(1.2 · 2.3 · 3.3.2 · 5.3 · 5.7 · 6.1 · 6.5 · 6.8 · 7.3 · 8.1 · 10장) · [YAML 1.1 의 유형 문서](https://yaml.org/type/)([bool](https://yaml.org/type/bool.html) · [int](https://yaml.org/type/int.html) · [float](https://yaml.org/type/float.html) · [null](https://yaml.org/type/null.html) · [timestamp](https://yaml.org/type/timestamp.html))
- [PyYAML](https://pyyaml.org/wiki/PyYAML) · [PyYAML Documentation](https://pyyaml.org/wiki/PyYAMLDocumentation) · 소스 [`resolver.py`](https://github.com/yaml/pyyaml/blob/6.0.1/lib/yaml/resolver.py)(6.0.1)
- [js-yaml 4.1.0 README](https://github.com/nodeca/js-yaml/blob/4.1.0/README.md) · [go-yaml v3.0.1 README](https://github.com/go-yaml/yaml/blob/v3.0.1/README.md) · [`sigs.k8s.io/yaml` README](https://github.com/kubernetes-sigs/yaml/blob/master/README.md)
- 쿠버네티스 문서 [Configuration Best Practices](https://kubernetes.io/docs/concepts/configuration/overview/) · [Compose 명세](https://github.com/compose-spec/compose-spec/blob/main/spec.md)(ports) · [yamllint 의 규칙](https://yamllint.readthedocs.io/en/stable/rules.html)(`truthy` · `octal-values`)

## 용어 풀이

- **플레인 스칼라(plain scalar)** — 따옴표도 블록 표시도 없이 적은 스칼라.
- **스키마(schema)** — 태그의 집합과, 태그를 적지 않은 값의 태그를 정하는 규칙의 묶음. 데이터의 꼴을 검사하는 JSON Schema 와는 다른 말이다.
- **태그 해소(tag resolution)** — 태그를 적지 않은 값에 태그를 정해 주는 일.
- **코어 스키마(core schema)** — YAML 1.2 가 기본으로 권하는 스키마.
- **청핑(chomping)** — 블록 스칼라의 끝 줄바꿈을 어떻게 할지 정하는 것(`-` · 없음 · `+`).

## 더 들어가면

- **검사 도구로 막는다.** yamllint 에는 이 주제의 두 자리를 잡는 규칙이 있다. `truthy` 는 "to forbid non-explicitly typed truthy values other than allowed ones (by default: true and false)", `octal-values` 는 `0` 이나 `0o` 로 시작하는 8진수를 막는다 — 문서의 예가 "010 is the city code of Beijing, and should not be converted to 8" 이다(돌리지 않음 — 문서의 문장만 인용했다).
- **들여쓰기에 탭을 쓰지 못한다.** "tab characters must not be used in indentation"(6.1절). 세 파서가 거절했다(`v-more.sh`).
- 태그로 언어의 객체를 만드는 로더(`yaml.load` 의 옛 기본)는 신뢰할 수 없는 입력에서 위험하다. PyYAML 의 문서: "It is not safe to call yaml.load with any data received from an untrusted source!" 같은 위험을 SnakeYAML · `pickle` · Jackson 에서 본 글은 [`cs/security/23`](../../../cs/security/23-deserialization-and-parser-attacks/2-summary.md) 이다.

## 실행 환경

**기준 소스** — YAML 1.2.2 · YAML 1.1 의 유형 문서(bool · int · float · null · timestamp). 구현은 PyYAML 의 문서와 6.0.1 의 `resolver.py` · js-yaml 4.1.0 의 README · go-yaml v3.0.1 의 README · `sigs.k8s.io/yaml` 의 README 와 1.6.0 의 `yaml.go` · go-yaml v2.4.2 의 `resolve.go`. 쓰는 쪽의 권고는 쿠버네티스 문서 · Compose 명세 · yamllint 문서.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2027-01-02 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 확인(`v-more.sh`)도 같은 날 돌렸다. 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ=UTC` 만 주었다.\
**판** — 루비의 Psych, 자바의 SnakeYAML, libyaml 을 쓰는 PyYAML 의 C 로더, ruamel.yaml, js-yaml 3 과 `yaml`(npm), go-yaml v4, `kubectl` · `docker compose` · yamllint 는 돌리지 않았다. "읽는다 · 거절한다"는 여기 적은 판과 기본 옵션의 것이다. `sigs.k8s.io/yaml` 의 결과는 그 라이브러리의 것이고, 쿠버네티스의 도구가 매니페스트를 읽는 전체 경로를 돌려 본 것이 아니다.
