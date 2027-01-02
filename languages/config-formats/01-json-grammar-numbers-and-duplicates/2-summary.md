# config-formats/01 — JSON 의 문법 — 숫자와 중복 키 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 갈래는 설정 파일과 응답 본문에 쓰는 글 형식의 **문법과 함정**을 다룬다. 01번인 이 주제는 가장 작은 형식인 JSON 이다.
JSON 을 언어마다의 라이브러리로 다루는 법은 이미 있다 — [`js/syntax/31-json`](../../js/syntax/31-json/2-summary.md) · [`python/syntax/47-json`](../../python/syntax/47-json/2-summary.md) · [`go/syntax/45`](../../go/syntax/45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/2-summary.md). 그 글들은 "내 언어의 값이 어떤 글자가 되는가"를 묻는다.
이 주제는 그 앞의 물음을 맡는다 — **어떤 글자가 JSON 이고, 표준은 어디까지 정했으며, 같은 글자를 파서마다 다르게 읽는 자리는 어디인가.** 가장 자주 밟는 자리가 숫자와 중복 키다.
뒤로는 YAML 로 넘어간다(이 갈래의 02 · 03번). YAML 1.2 는 JSON 을 품도록 고쳐 쓴 형식이라("Its primary focus was making YAML a strict superset of JSON" — YAML 1.2.2 1.2절) 여기서 본 값의 종류가 그대로 바탕이 된다.

세 층은 언어 갈래([`go/syntax`](../../go/syntax/))의 것을 형식에 맞게 옮긴 것이다. 근거가 어느 층의 것인지 밝히지 않은 사실은 쓰지 않는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준 보장** | RFC 8259(2017-12)와 ECMA-404 2판이 정한 것. 두 문서는 문법이 같고, RFC 쪽이 권고를 더 적는다 | 표준 원문 인용 |
| **구현(파서)** | Python `json` · JavaScript `JSON.parse` · Go `encoding/json` · jq 가 그렇게 하는 것. 표준에 없거나 표준이 열어 둔 자리다 | 그 구현의 문서 + 실행 출력 |
| **이 PC의 관찰** | 이 판에서 이번에 본 것. 문서에서 근거를 찾지 못한 동작 | 실행 출력 |

## 이 판

```text
===== 명령: python3 --version ; node --version ; go version ; jq --version =====
Python 3.12.3
v18.19.1
go version go1.27.1 linux/amd64
jq-1.7
===== 명령: dpkg -s jq | grep Version ; lsb_release -ds =====
Version: 1.7.1-3ubuntu0.24.04.4
Ubuntu 24.04.5 LTS
```

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 받는가 · 거절하는가, 받은 값과 그 타입 | 달라지지 않음 | 같은 파서 · 같은 판이면 같다 |
| 표준 밖의 글자를 받는가(jq 의 `01` · Python 의 `NaN`) | **파서와 판에 따라 다르다** | (4)절 — 표준이 파서에게 열어 둔 자리다 |
| 객체를 다시 썼을 때 키의 차례 | **파서에 따라 다르다** | 「더 들어가면」 — 표준은 객체를 차례 없는 모음으로 본다 |

아래 출력의 칸은 같은 바이트를 네 파서에 주고 받은 값을 다시 쓴 것이다. 숫자는 받은 타입을 앞에, 문자열은 길이를 뒤에 붙였고, 거절하면 `ERR` 와 예외의 이름을 찍는다.

```text
===== 소스: lib.sh (도우미 p-py.py · p-node.js · p-go 는 표준 입력을 json.loads · JSON.parse · json.Unmarshal 에 준다) =====
# 같은 바이트를 네 파서에 준다. 칸은 파서가 받은 값을 다시 쓴 글이고(숫자는 타입을 앞에) 거절하면 ERR 이다.
F=${F:-'%-26s| %-22s| %-22s| %-22s| %s\n'}
py()  { python3 p-py.py "$@"; }
nd()  { node p-node.js; }
gj()  { ./p-go "$@"; }
jqc() { out=$(jq -c . 2>/dev/null) && printf '%s\n' "$(printf '%s' "$out" | tr '\n' ';')" || echo ERR; }
row() { # $1 = 입력 글(그대로 건넨다)
  printf "$F" "$1" "$(printf '%s' "$1" | py)" "$(printf '%s' "$1" | nd)" "$(printf '%s' "$1" | gj)" "$(printf '%s' "$1" | jqc)"
}
head4() { printf "$F" 'input' 'python json' 'node JSON.parse' 'go encoding/json' 'jq'; }
```

## 한눈에 — 쉽게 말하면

**JSON 의 표준은 "어떤 글자가 JSON 인가"만 정한다. 그 글자가 프로그램 안에서 어떤 값이 되는가는 파서가 정한다. 그래서 문법이 맞는 같은 파일을 두 프로그램이 다르게 읽을 수 있고, 그 자리가 큰 숫자와 두 번 나온 키다.**

| 비유 | 실체 |
|---|---|
| 서식은 "금액 칸에는 숫자만"이라고 정했지만, 그 숫자를 몇 자리까지 받아 적는지는 창구마다 다르다 | 숫자의 문법(자릿수 제한 없음)과 파서의 숫자 타입(배정밀도 · 64비트 정수 · 임의 정밀도) |
| 같은 칸 이름이 두 번 적힌 서식을 받은 창구가 저마다 "뒤의 것을 본다 · 돌려보낸다" | 중복 키 — 표준은 "고유해야 한다(SHOULD)"까지만 적었다 |
| 서식에 메모 칸이 없다 | 주석이 문법에 없다 |

> **파서(parser)** — 글자를 읽어 프로그램의 값(사전 · 목록 · 숫자 …)으로 바꾸는 쪽. 반대로 값을 글자로 쓰는 쪽은 생성기(generator)다.\
> 예: `json.loads('{"a":1}')` 은 파서, `json.dumps({"a": 1})` 은 생성기다.

> **상호운용(interoperability)** — 서로 다른 구현이 같은 글자를 같은 값으로 읽는 것. RFC 8259 가 권고를 적는 기준이다.\
> 예: `{"a":1,"a":2}` 는 문법이 맞지만 구현마다 달리 읽을 수 있어 상호운용되지 않는다.

## 이 주제가 답하려는 질문

1. JSON 의 문법에 있는 것은 무엇이고, 사람들이 있다고 여기지만 없는 것은 무엇인가.
2. 숫자의 글자가 같은데 파서마다 값이 달라지는 까닭은 무엇이고, 표준은 어디까지를 안전하다고 적었는가.
3. 같은 키가 두 번 나온 객체를 표준은 어떻게 다루고, 파서는 어떻게 다루는가.

## 동작 방식

### (1) 문법 전체 — 값 일곱 가지와 구조 글자 여섯

```text
===== 명령: bash e1-grammar.sh =====
input                     | python json           | node JSON.parse       | go encoding/json      | jq
{"a":[1,"x",true,null]}   | {"a": [1, "x", true, null]}| {"a":[1,"x",true,null]}| {"a":[1,"x",true,null]}| {"a":[1,"x",true,null]}
 [ 1 , 2 ]                | [1, 2]                | [1,2]                 | [1,2]                 | [1,2]
42                        | int 42                | number 42             | float64 42            | 42
"hi"                      | "hi" len=2            | "hi" len=2            | "hi" len=2            | "hi"
null                      | null                  | null                  | null                  | null
{}                        | {}                    | {}                    | {}                    | {}
True                      | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
NULL                      | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
[1] [2]                   | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | [1];[2]
(empty input)             | ERR JSONDecodeError / ERR SyntaxError / ERR SyntaxError / jq exit 0
tab and newline between   | [1, 2, 3] / [1,2,3]
form feed between         | ERR JSONDecodeError / ERR SyntaxError / ERR SyntaxError / ERR
(exit 0)
```

- 문법은 이것이 전부다. RFC 8259 2절: "A JSON text is a sequence of tokens. The set of tokens includes six structural characters, strings, numbers, and three literal names." 구조 글자 여섯은 `[` `]` `{` `}` `:` `,` 이고 이름 셋은 `true` · `false` · `null` 이다. 값은 객체 · 배열 · 숫자 · 문자열과 이름 셋, 모두 일곱 가지다(3절).
- **이름 셋은 소문자만이다.** "The literal names MUST be lowercase. No other literal names are allowed." 그래서 `True` 와 `NULL` 은 네 파서가 다 거절했다. Python 의 값을 `print` 로 찍은 글(`{'a': True}`)이 JSON 이 아닌 까닭이 이것과 작은따옴표((2)절)다.
- 빈칸으로 치는 글자는 넷뿐이다 — 빈칸 · 탭 · 줄바꿈(LF) · 캐리지 리턴(CR). 구조 글자 앞뒤에 얼마든지 둘 수 있다. 폼 피드 같은 다른 공백 글자는 문법에 없어 네 파서가 다 거절했다.
- **맨 위에는 어떤 값이든 올 수 있다**(`JSON-text = ws value ws`). 처음부터 그랬던 것은 아니다. 2006년의 RFC 4627 은 `JSON-text = object / array` 로 적어 `42` 나 `"hi"` 만 있는 글은 JSON 이 아니었다. RFC 8259 는 옛 규칙만 아는 구현이 있으니 객체나 배열만 내보내면 어디서나 받는다고 덧붙인다.
- 값은 **하나**다. `[1] [2]` 는 세 파서가 거절했고 jq 만 값 둘로 읽었다. jq 는 입력을 값이 이어진 흐름으로 읽는 도구라서 빈 입력에도 0 으로 끝났다. 값을 줄마다 하나씩 잇는 꼴(JSON Lines)의 경계는 [`cs/network/24`](../../../cs/network/24-application-protocol-framing/2-summary.md) 가 다룬다.

### (2) ★ JSON 에 없는 것 — 주석 · 끝 쉼표 · 작은따옴표

```text
===== 명령: bash e2-not-json.sh =====
input                     | python json           | node JSON.parse       | go encoding/json      | jq
{"a":1,}                  | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
[1,2,]                    | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
{'a':1}                   | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
{a:1}                     | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
{"a":1} // note           | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
/* note */ {"a":1}        | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
{"a":1 # note             | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
(exit 0)
```

- **일곱 줄을 네 파서가 다 거절했다.** 자바스크립트의 객체 리터럴에서 왔지만(RFC 8259 1절: "a subset of JavaScript") 자바스크립트가 받는 것을 다 받지 않는다. 같은 글자를 node 의 소스에 적으면 돈다 — `[1,2,3,].length` 는 3 이고 `{a:1, /* c */ b:0x10}` 은 객체가 됐다(`v-more.sh`).
- **주석이 없다.** RFC 8259 와 ECMA-404 어디에도 주석의 규칙이 없다. 문법의 빈칸은 (1)절의 네 글자뿐이라 `//` 와 `/* */` 가 들어갈 자리가 없다. 설정 파일에 "이 값은 왜 이런가"를 적을 수 없다는 것이 JSON 을 설정에 쓸 때 가장 먼저 부딪히는 자리다.
- **끝 쉼표가 없다.** 쉼표는 값과 **다음** 값 사이에만 온다(`member *( value-separator member )`). 목록의 마지막 줄을 지우거나 옮기면 그 윗줄의 쉼표까지 고쳐야 한다.
- 이름은 문자열이고 문자열은 큰따옴표로만 연다. `{a:1}` 과 `{'a':1}` 이 다 틀린 까닭이다.
- 이 셋을 받는 형식은 **JSON 이 아닌 다른 형식**이다. JSON5 는 스스로를 "a proposed extension to JSON" 이라 적고 따옴표 없는 이름 · 끝 쉼표 · 작은따옴표 · 16진수 · 주석을 더한다. VS Code 의 설정 파일이 쓰는 `jsonc` 모드는 `//` 와 `/* */` 주석을 받고, 끝 쉼표도 받지만 경고를 띄운다(VS Code 문서 "JSON with Comments"). 이런 파일은 그 형식을 아는 프로그램만 읽는다 — `jq` 나 `json.load` 에 주면 위 표처럼 거절된다.
- 표준은 파서가 더 받는 것을 막지 않는다. RFC 8259 9절: "A JSON parser MUST accept all texts that conform to the JSON grammar. A JSON parser MAY accept non-JSON forms or extensions." 쓰는 쪽은 다르다. 10절: "The resulting text MUST strictly conform to the JSON grammar." **받을 때는 너그러워도 되고 쓸 때는 안 된다** — "내 프로그램이 읽었다"가 "JSON 이다"의 근거가 못 되는 까닭이다.

### (3) 문자열 — 꼭 이스케이프해야 하는 글자와 서로게이트

```text
===== 명령: bash e3-strings.sh =====
input                     | python json           | node JSON.parse       | go encoding/json      | jq
"a\tb"                    | "a\tb" len=3          | "a\tb" len=3          | "a\tb" len=3          | "a\tb"
"\u0041"                  | "A" len=1             | "A" len=1             | "A" len=1             | "A"
"\/"                      | "/" len=1             | "/" len=1             | "/" len=1             | "/"
"\x41"                    | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
"\a"                      | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
'a'                       | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
"\uD834\uDD1E"            | "𝄞" len=1          | "𝄞" len=2          | "𝄞" len=4          | "𝄞"
"\uDEAD"                  | "\udead" len=1        | "\udead" len=1        | "�" len=3           | "�"
{"a\\b":1,"a\u005Cb":2}   | {"a\\b": 2}           | {"a\\b":2}            | {"a\\b":2}            | {"a\\b":2}
"a<TAB>b" (raw tab)       | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
"a<LF>b" (raw newline)    | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
(exit 0)
```

- 큰따옴표 안에는 거의 모든 유니코드 글자를 그대로 둘 수 있다. 꼭 이스케이프해야 하는 것은 셋이다. RFC 8259 7절: "the characters that MUST be escaped: quotation mark, reverse solidus, and the control characters (U+0000 through U+001F)". 그래서 **탭과 줄바꿈을 문자열 안에 그대로 넣은 글은 JSON 이 아니다**(아래 두 줄). `\t` · `\n` 으로 적어야 한다. 여러 줄짜리 값(인증서 · 스크립트)을 JSON 에 넣기 불편한 까닭이다.
- 백슬래시 뒤에 올 수 있는 글자는 `"` `\` `/` `b` `f` `n` `r` `t` 와 `u` + 16진수 네 자리뿐이다. C 나 자바스크립트의 `\x41` · `\a` 는 없다.
- 같은 문자열을 적는 법이 여럿이다. `"A"` 와 `"\u0041"`, `"/"` 와 `"\/"` 가 같은 값이다. `"a\\b"` 와 `"a\u005Cb"` 도 같은 이름이라(아홉째 줄 — 키 하나만 남았다), 글자로는 달라 보이는 두 키가 (6)절의 중복 키가 된다. RFC 8259 8.3절은 이스케이프를 풀지 않고 견주는 구현이 둘을 다르다고 잘못 볼 수 있다고 적는다.
- `\u` 는 네 자리뿐이라 U+FFFF 를 넘는 글자는 서로게이트 두 개로 적는다(`"\uD834\uDD1E"` = 𝄞). 네 파서가 같은 글자로 읽었다. 길이가 1 · 2 · 4 로 다른 것은 언어가 길이를 세는 단위(코드 포인트 · UTF-16 코드 유닛 · UTF-8 바이트)가 달라서다.
- ★ **짝 없는 서로게이트는 문법이 받는다.** `"\uDEAD"` 는 유니코드 글자가 아닌데 ABNF 에는 맞는다. RFC 8259 8.2절: "The behavior of software that receives JSON texts containing such values is unpredictable". 실제로 결과가 달랐다 — Python 과 node 는 그대로 두었고, Go 와 jq 는 U+FFFD(대체 문자)로 바꿨다. Go 의 문서: "invalid UTF-16 surrogate pairs are not treated as an error. Instead, they are replaced by the Unicode replacement character U+FFFD." Python 에 남은 그 값은 UTF-8 로 쓰려는 자리에서 `UnicodeEncodeError` 가 났다(`v-more.sh`) — 읽을 때가 아니라 한참 뒤에 터진다.

### (4) ★ 숫자의 문법 — 글자의 꼴만 정한다

```text
===== 명령: bash e4-number-grammar.sh =====
input                     | python json           | node JSON.parse       | go encoding/json      | jq
0                         | int 0                 | number 0              | float64 0             | 0
-0                        | int 0                 | number -0             | float64 -0            | -0
1.0                       | float 1.0             | number 1              | float64 1             | 1.0
1e2                       | float 100.0           | number 100            | float64 100           | 1E+2
01                        | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | 1
+1                        | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | 1
.5                        | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | 0.5
1.                        | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | 1
0x10                      | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
1_000                     | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
1e                        | ERR JSONDecodeError   | ERR SyntaxError       | ERR SyntaxError       | ERR
NaN                       | float NaN             | ERR SyntaxError       | ERR SyntaxError       | null
Infinity                  | float Infinity        | ERR SyntaxError       | ERR SyntaxError       | 1.7976931348623157e+308
-Infinity                 | float -Infinity       | ERR SyntaxError       | ERR SyntaxError       | -1.7976931348623157e+308
--- writers: NaN out ---
python json.dumps(nan)        -> NaN
python allow_nan=False        -> ValueError: Out of range float values are not JSON compliant: nan
node JSON.stringify(NaN)      -> null {"a":null,"b":null}
jq [nan, infinite]            -> [null,1.7976931348623157e+308]
(exit 0)
```

- 숫자의 꼴은 `[ minus ] int [ frac ] [ exp ]` 하나다(RFC 8259 6절). 빼기 부호 · 정수부 · 소수부 · 지수부의 차례이고 10진수만 쓴다.
- **앞의 0 이 없다.** "Leading zeros are not allowed." 정수부는 `0` 이거나 1 ~ 9 로 시작한다. `01` 이 틀린 까닭이고, 우편번호나 전화번호를 숫자로 적으면 안 되는 까닭이다.
- `+1` · `.5` · `1.` · `0x10` · `1_000` 도 없다. 더하기 부호는 지수에만 오고(`1E+2`), 소수점의 앞과 뒤에는 숫자가 하나 이상 있어야 한다.
- **`NaN` 과 `Infinity` 가 없다.** "Numeric values that cannot be represented in the grammar below (such as Infinity and NaN) are not permitted."
- ★ **그런데 받는 파서가 있다.** Python 의 `json` 은 셋을 받는다. 문서: "It also understands NaN, Infinity, and -Infinity as their corresponding float values, which is outside the JSON spec." jq 1.7.1 은 `01` · `+1` · `.5` · `1.` 까지 받았고 `NaN` 을 `null` 로 읽었다(jq 의 설명서에서 근거를 찾지 못했다 — 이 PC의 관찰). (2)절의 "MAY accept" 가 허락한 자리다. node 가 하나도 받지 않은 것은 ECMA-262 가 따로 막아서다: "It is not permitted for a conforming implementation of JSON.parse to extend the JSON grammars." **`jq .` 이나 `json.loads` 가 조용하다는 것은 그 글이 JSON 이라는 증명이 아니다.**
- 쓰는 쪽에서도 갈린다. Python 은 기본값으로 `NaN` 을 그대로 써서 **JSON 이 아닌 글을 만든다**(`allow_nan=False` 를 주면 `ValueError`). node 는 `null` 로 바꿔 쓴다. 앞의 것은 받는 쪽 파서가 거절하고, 뒤의 것은 "값이 없었다"와 "계산이 깨졌다"가 구분되지 않는다. 언어마다의 세부는 [`python/syntax/47-json`](../../python/syntax/47-json/2-summary.md) · [`js/syntax/31-json`](../../js/syntax/31-json/2-summary.md) 에 있다.
- `-0` 은 문법에 맞는 숫자다. node 와 Go 는 음의 0 으로, Python 은 정수 0 으로 읽었다 — 까닭은 (5)절이다.

### (5) ★ 같은 숫자 글자를 네 파서에 — 값의 종류는 파서가 정한다

```text
===== 명령: bash e5-number-values.sh =====
input                            | python json                 | node JSON.parse              | go encoding/json             | jq
1.0                              | float 1.0                   | number 1                     | float64 1                    | 1.0
-0                               | int 0                       | number -0                    | float64 -0                   | -0
-0.0                             | float -0.0                  | number -0                    | float64 -0                   | -0.0
9007199254740993                 | int 9007199254740993        | number 9007199254740992      | float64 9007199254740992     | 9007199254740993
100000000000000000001            | int 100000000000000000001   | number 100000000000000000000 | float64 100000000000000000000| 100000000000000000001
3.141592653589793238462643383279 | float 3.141592653589793     | number 3.141592653589793     | float64 3.141592653589793    | 3.141592653589793238462643383279
1E400                            | float Infinity              | number Infinity              | ERR UnmarshalTypeError       | 1E+400
1e-400                           | float 0.0                   | number 0                     | float64 0                    | 1E-400
--- go: other targets ---
9007199254740993      | UseNumber: json.Number 9007199254740993        | int64: int64 9007199254740993
1.0                   | UseNumber: json.Number 1.0                     | int64: ERR UnmarshalTypeError
9223372036854775808   | UseNumber: json.Number 9223372036854775808     | int64: ERR UnmarshalTypeError
--- jq: pass through vs arithmetic ---
[9007199254740993,100000000000000000001,1.0,1E+2]
[9007199254740992,1e+20,1,100]
--- python: other number parsers ---
[Decimal('3.141592653589793238462643383279'), Decimal('1.10')]
(exit 0)
```

- **문법에는 정수와 실수의 구분이 없고 자릿수의 한계도 없다.** ECMA-404: "JSON is agnostic about the semantics of numbers." 사람이 쓰는 꼴인 "a sequence of digits" 만 주고 안의 표현은 언어에 맡겼다. RFC 8259 6절도 같다: "This specification allows implementations to set limits on the range and precision of numbers accepted."
- 그래서 같은 글자가 파서마다 다른 값이 된다.
  - **Python** 은 글자의 꼴로 가른다 — 소수점도 지수도 없으면 `int`(크기의 한도는 없지만 3.11 부터 글자를 정수로 바꾸는 자릿수에 상한이 있다 — 기본 4300자리이고, 4301자리 정수에는 `ValueError` 가 났다), 있으면 `float`. 문서의 표가 `number (int)` → `int`, `number (real)` → `float` 다. `1.0` 이 `float`, `-0` 이 정수 `0`, `-0.0` 이 음의 0 인 것이 다 이 규칙이다.
  - **node** 는 전부 배정밀도(IEEE 754 binary64) 하나로 읽는다. `1.0` 은 `1` 이 되고 `9007199254740993` 은 끝자리가 바뀐다.
  - **Go** 는 받는 그릇이 정한다. `any` 에는 "float64, for JSON numbers" 라서 node 와 같고, `int64` 에 받으면 그 범위 안의 큰 정수가 그대로이며 범위 밖의 정수와 `1.0` 은 거절한다. `UseNumber` 는 글자를 그대로 든다.
  - **jq** 1.7 은 글자를 간직했다가 손대지 않은 값은 그대로 내보낸다. 설명서: "when parsing a literal jq will store the original literal string. If no mutation is applied to this value then it will make to the output in its original form". `. + 0` 만 해도 배정밀도로 바뀐다(아래 두 줄). 간직되는 것은 십진 자릿수이고 지수의 꼴까지 늘 같지는 않다 — `1e2` 는 `1E+2` 로 나온다. 지수가 너무 크면(설명서의 예 `1E1234567890`) 자릿수도 잃는다.
- ★ **오류 없이 값이 바뀐다.** `9007199254740993` 을 node 와 Go(`any`)는 `…992` 로 읽고 아무 말도 하지 않는다. 가수가 53비트라 2^53 과 2^54 사이의 정수는 하나 건너 하나만 표현되고, 그 위로는 간격이 더 벌어진다. 표현되는 정수(`9007199254740994`)는 바뀌지 않으니 시험 값 하나로는 놓칠 수 있다([`cs/architecture/03`](../../../cs/architecture/03-floating-point-ieee754/2-summary.md)).
- 표준이 안전하다고 적은 범위는 `[-(2**53)+1, (2**53)-1]` 이다 — 배정밀도를 쓰는 구현끼리 "will agree exactly on their numeric values". 2^53 자체가 빠진 것은 2^53 과 2^53 + 1 이 같은 값으로 읽히기 때문이다(`v-more.sh`: 두 글자의 `===` 가 `true`).
- 그 밖의 숫자는 **문자열로 보낸다.** I-JSON(RFC 7493) 2.2절: "it is RECOMMENDED to encode them in JSON string values". 64비트 ID 가 2^53 을 넘어 클라이언트가 깨진 사례와 서버 쪽 대처는 [`cs/api-design/08`](../../../cs/api-design/08-schema-and-serialization/2-summary.md) 과 [`29`](../../../cs/api-design/29-api-incidents/2-summary.md) 가 다룬다 — 여기서 다시 쓰지 않는다.
- 크기도 같다. `1E400` 은 Python 과 node 에서 무한대가 됐고 Go 는 거절했다. RFC 는 이 숫자와 `3.141592653589793238462643383279` 를 "may indicate potential interoperability problems" 의 예로 든다.
- 소수의 자리도 값이다. 금액 `1.10` 을 `float` 로 읽으면 이진 근삿값이 된다. Python 은 `parse_float=decimal.Decimal` 로 글자 그대로 받을 수 있다(마지막 줄 — `1.10` 의 끝자리 0 까지 남았다).

### (6) ★ 중복 키 — 표준은 SHOULD, 파서는 마지막 값

```text
===== 명령: bash e6-duplicates.sh =====
input                          | python json        | node JSON.parse    | go encoding/json   | jq
{"role":"user","role":"admin"} | {"role": "admin"}  | {"role":"admin"}   | {"role":"admin"}   | {"role":"admin"}
{"a":1,"b":2,"a":3}            | {"a": 3, "b": 2}   | {"a":3,"b":2}      | {"a":3,"b":2}      | {"a":3,"b":2}
{"a":{"x":1},"a":{"y":2}}      | {"a": {"y": 2}}    | {"a":{"y":2}}      | {"a":{"y":2}}      | {"a":{"y":2}}
{"ab":1,"a\u0062":2}           | {"ab": 2}          | {"ab":2}           | {"ab":2}           | {"ab":2}
--- ways to see or refuse the duplicate ---
jq --stream        : [["role"],"user"] [["role"],"admin"] [["role"]] 
python pairs hook  : ERR ValueError
go encoding/json/v2: ERR jsontext: duplicate object member name "role"
go struct {Role}   : {"Role":"admin"}
node (same input)  : {"role":"user","ROLE":"admin"}
--- a formatter drops it silently ---
{"role":"admin"}
python -m json.tool -> 0
{"role":"admin"}
jq .                -> 0
(exit 0)
```

- **같은 이름이 두 번 나온 객체는 문법에 맞는다.** ABNF 는 이름이 겹치는지를 보지 않는다. RFC 8259 4절이 덧붙인 것은 권고다: "The names within an object SHOULD be unique." ECMA-404 는 그것도 하지 않는다 — "does not require that name strings be unique".
- 어기면 어떻게 되는가도 표준은 정하지 않았다. "When the names within an object are not unique, the behavior of software that receives such an object is unpredictable. Many implementations report the last name/value pair only." 오류를 내는 구현과 전부 돌려주는 구현도 있다고 이어 적는다.
- **네 파서는 다 마지막 값을 골랐고, 아무 말도 하지 않았다.** Python 의 문서: "Repeated names within an object are accepted, and only the value of the last name-value pair is used." ECMA-262 도 `JSON.parse` 에 같은 규칙을 적는다(25.5.2.1절의 Note 2). 값이 객체여도 합쳐지지 않고 통째로 바뀐다(셋째 줄 — `x` 가 사라졌다).
- 넷이 같다고 어디서나 같은 것은 아니다. 표준이 "unpredictable" 이라 적은 자리이고, **Go 의 새 꾸러미 `encoding/json/v2` 는 같은 글을 거절한다.** Go 1.27 의 릴리스 노트: "it rejects invalid UTF-8 in JSON strings and rejects duplicate names within a JSON object". 옛 꾸러미의 동작은 그대로 두었다("In v1, a JSON object with duplicate names is permitted").
- ★ **앞단이 검사한 값과 뒷단이 쓰는 값이 달라진다.** 앞의 프로그램이 첫 `role` 을 보고 뒤의 프로그램이 마지막 `role` 을 쓰면, 검사를 통과한 요청이 다른 권한으로 돈다. 이 원리와 "한 메시지는 한 파서로 한 번만"은 [`cs/language/03`](../../../cs/language/03-parsing-grammars-ast/2-summary.md) 이 쿼리 문자열의 예로 다룬다.
- **"같은 이름"은 파서가 정한다.** 표준의 뜻은 이스케이프를 푼 뒤의 글자가 같은 것이다(`"ab"` 와 `"a\u0062"` — 넷째 줄). Go 는 구조체에 받을 때 대소문자를 가리지 않고 맞춰서 `role` 과 `ROLE` 이 한 칸에 들어가 뒤의 것이 남았다. node 에게는 둘이 다른 키다([`go/syntax/45`](../../go/syntax/45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/2-summary.md) (5)절).
- **설정 파일에서는 조용히 사라진다.** 손으로 고친 파일에 같은 키가 두 번 있으면 앞의 값은 없던 것이 되고, `jq .` 이나 `python3 -m json.tool` 로 다시 쓴 파일에서는 흔적도 없어진다(아래 네 줄 — 둘 다 0 으로 끝났다).
- 잡는 법은 셋이다. **보기** — `jq --stream` 은 이름과 값을 나온 차례대로 다 찍는다. **거절하기** — Python 은 `object_pairs_hook` 으로 쌍의 목록을 받아 겹치면 예외를 던지고(문서: "The object_pairs_hook parameter can be used to alter this behavior"), Go 는 v2 를 쓴다. **약속하기** — 프로토콜이 I-JSON 을 쓰기로 한다. RFC 7493 2.3절: "Objects in I-JSON messages MUST NOT have members with duplicate names."

### (7) 인코딩 — UTF-8 과 바이트 순서 표시

```text
===== 명령: bash e7-encoding.sh =====
file          | first bytes | python loads(bytes) | python loads(str)   | node JSON.parse | go encoding/json| jq
w-utf8.json   | 7b 22 61 22 | {"a": "é"}         | {"a": "é"}         | {"a":"é"}      | {"a":"é"}      | {"a":"é"}
w-bom.json    | ef bb bf 7b | {"a": 1}            | ERR JSONDecodeError | ERR SyntaxError | ERR SyntaxError | {"a":1}
w-latin1.json | 7b 22 61 22 | ERR UnicodeDecodeError| ERR UnicodeDecodeError| {"a":"�"}     | {"a":"�"}     | {"a":"�"}
w-utf16.json  | ff fe 7b 00 | {"a": 1}            | ERR UnicodeDecodeError| ERR SyntaxError | ERR SyntaxError | ERR
go encoding/json/v2 on w-latin1.json: ERR jsontext: invalid UTF-8 within "/a" after offset 6
node on w-latin1.json, code point of the value: fffd
(exit 0)
```

- JSON 의 문법은 글자로 적혀 있고, 파일과 전송은 바이트다. 그 사이를 RFC 8259 8.1절이 정한다: "JSON text exchanged between systems that are not part of a closed ecosystem MUST be encoded using UTF-8".
- **바이트 순서 표시(BOM — 파일 맨 앞의 U+FEFF, UTF-8 로는 바이트 `EF BB BF`)를 붙이지 않는다.** "Implementations MUST NOT add a byte order mark (U+FEFF) to the beginning of a networked-transmitted JSON text." 받는 쪽은 넘어가도 된다("MAY ignore").
- "MAY" 라서 파서마다 결과가 달랐다(`w-bom.json`). node 와 Go 는 거절했고 jq 는 받았다. Python 은 **바이트로 주면 받고 글로 주면 거절했다** — 문서는 "This module’s deserializer raises a ValueError when an initial BOM is present" 라고만 적는다(바이트 쪽은 이 PC의 관찰). 윈도우의 편집기로 저장한 설정 파일이 "첫 글자가 이상하다"는 오류를 내면 이 세 바이트부터 본다. node 에서도 `require("./w-bom.json")` 은 받았다(`v-more.sh`) — 같은 파일이 읽는 길에 따라 갈린다.
- **UTF-8 이 아닌 바이트는 더 조용하다**(`w-latin1.json`). Python 은 거절했고, Go 와 jq 는 깨진 바이트를 U+FFFD 로 바꿔 읽고 성공했다. node 쪽은 파일을 글로 읽는 단계(`readFileSync(…, "utf8")`)에서 이미 바뀐다. 값이 바뀌었다는 신호가 없다. Go 의 v2 는 이것도 거절한다.
- UTF-16 파일은 Python 만 바이트로 줄 때 받았다(문서: "The input encoding should be UTF-8, UTF-16 or UTF-32"). RFC 8259 는 앞선 명세가 UTF-8 을 요구하지 않았다고 적는다("Previous specifications of JSON have not required the use of UTF-8"). RFC 4627 은 유니코드이면 되고 기본이 UTF-8 이라고만 적었다(3절).

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `{ "이름": 값, … }` · `[ 값, … ]` | 객체 · 배열. 쉼표는 사이에만 | 표준(RFC 8259 4 · 5절) |
| `true` · `false` · `null` | 이름 셋. 소문자만 | 표준(3절) |
| `-?(0\|[1-9][0-9]*)(\.[0-9]+)?([eE][+-]?[0-9]+)?` | 숫자의 꼴 전체. 값의 종류와 정밀도는 없다 | 표준(6절) — 타입은 구현 |
| `"…"` 와 `\" \\ \/ \b \f \n \r \t \uXXXX` | 문자열과 이스케이프. U+0000 ~ U+001F 는 꼭 이스케이프 | 표준(7절) |
| 빈칸 · 탭 · LF · CR | 구조 글자 앞뒤의 빈칸 | 표준(2절) |
| `//` · `/* */` · 끝 쉼표 · `'…'` · `NaN` | 문법에 없다. 받는 파서는 확장이다 | 구현(JSON5 · jsonc · Python 의 `NaN`) |
| `json.loads(s, object_pairs_hook=…, parse_float=…, parse_constant=…)` | 중복 키 · 소수 · `NaN` 을 받는 법을 바꾼다 | 구현(Python) |
| `Decoder.UseNumber()` · `encoding/json/v2` | 숫자를 글자로 든다 · 중복 키와 깨진 UTF-8 을 거절한다 | 구현(Go) |
| `jq --stream .` | 이름과 값을 나온 차례대로 다 찍는다 | 구현(jq) |

## 어디서 틀리나

### 1. ★ "파서가 읽었으니 JSON 이다"

- 표준은 파서가 JSON 이 아닌 것을 받아도 된다고 적는다((2)절). jq 는 `{"n":01}` 을 받아 `{"n":1}` 로 다시 썼고 0 으로 끝났다(`v-more.sh`). 같은 글을 `python3 -m json.tool` 은 1 로 거절했다.
- 다른 프로그램이 읽을 파일이면 **그 프로그램의 파서**로 확인한다. 내 손의 도구가 조용한 것은 근거가 아니다.

### 2. ★ 큰 정수와 금액을 숫자로 적는다

- 2^53 을 넘는 ID 는 읽는 쪽이 배정밀도면 끝자리가 바뀔 수 있고 오류가 없다((5)절). 소수 금액은 이진 근삿값이 된다.
- ID 는 문자열로 적는다. 금액은 가장 작은 단위의 정수(범위 안)나 문자열로 적고, 읽는 쪽의 타입을 약속한다.

### 3. ★ 손으로 고친 설정에 같은 키가 두 번 있다

- 여기서 돌린 네 파서는 앞의 값을 버리고 말이 없다((6)절). "분명히 고쳤는데 적용이 안 된다"의 한 꼴이다 — 아래쪽에 같은 키가 또 있다.
- 병합 전 검사에 중복 키를 거절하는 파서를 하나 둔다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 값은 일곱 가지 · 이름 셋은 소문자 · 빈칸은 네 글자 · 맨 위에 어떤 값이든 | **표준 보장** | RFC 8259 2 · 3절 |
| 앞의 0 · `+` · `NaN` · 주석 · 끝 쉼표 · 작은따옴표는 문법에 없다 | **표준 보장** | RFC 8259 2 · 6 · 7절 |
| 파서는 문법에 맞는 글을 다 받아야 하고 더 받아도 된다 · 생성기는 문법대로만 쓴다 | **표준 보장** | RFC 8259 9 · 10절 |
| 이름은 고유해야 한다(SHOULD) · 겹치면 받는 쪽의 동작은 예측할 수 없다 | **표준 보장**(정하지 않았다는 것까지) | RFC 8259 4절 |
| 배정밀도를 쓰는 구현끼리는 `[-(2**53)+1, (2**53)-1]` 의 정수에서 값이 같다 | **표준 보장** | RFC 8259 6절 |
| 겹친 이름에서 마지막 값을 쓴다 | **구현**(Python · ECMA-262 · Go v1 · jq) | 각 문서 · (6)절 실측 |
| 숫자를 `int` / `float` 로 가른다 · `NaN` 을 받는다 | **구현(Python 3.12)** | `json` 문서 |
| `any` 에 `float64` 로 받는다 · 짝 없는 서로게이트와 깨진 UTF-8 을 U+FFFD 로 바꾼다 | **구현(Go `encoding/json`)** | 꾸러미 문서 |
| jq 가 `01` · `.5` 를 받고 `NaN` 을 `null` 로 읽는다 · Python 이 바이트의 BOM 을 받는다 | **이 PC의 관찰** | (4) · (7)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 프로그램이 쓰고 프로그램이 읽는다(응답 본문 · 상태 파일) | JSON | 문법이 작고, 여러 언어의 표준 라이브러리에 파서가 들어 있다(Python · 자바스크립트 · Go) |
| 사람이 손으로 고치고 까닭을 적어야 한다 | 주석이 있는 형식(YAML · TOML — 이 갈래의 뒤 주제) | JSON 에는 주석과 끝 쉼표가 없다 |
| 2^53 을 넘는 정수 · 소수 금액 | 문자열 필드 | 숫자의 정밀도는 읽는 쪽이 정한다 |
| 서명하거나 검사한 뒤 다른 프로그램이 다시 읽는다 | 중복 키를 거절하는 파서 · I-JSON | 두 파서가 다른 값을 고를 수 있다 |

## 핵심 문장

- 표준은 **글자의 꼴**만 정한다. 그 글자가 어떤 값이 되는가는 파서가 정한다.
- 주석 · 끝 쉼표 · 작은따옴표 · 앞의 0 · `NaN` 은 JSON 에 없다. 받는 파서는 확장을 한 것이고, 표준은 그것을 막지 않는다.
- 숫자에는 정수와 실수의 구분도 자릿수의 한계도 없다. 읽는 쪽이 배정밀도면 2^53 위의 정수는 **오류 없이** 바뀔 수 있다.
- 중복 키는 문법에 맞는다. 표준은 "고유해야 한다(SHOULD)"와 "예측할 수 없다"까지만 적었고, 흔한 파서는 마지막 값을 조용히 고른다.
- 문자열 안의 탭과 줄바꿈은 꼭 이스케이프한다. 짝 없는 서로게이트는 문법이 받고 파서가 갈린다.
- 인코딩은 UTF-8 이고 BOM 을 붙이지 않는다.

## 관련 자료

- [`../README.md`](../README.md) — 설정 형식 주제 목록(이 주제는 01번)
- [`js/syntax/31-json`](../../js/syntax/31-json/2-summary.md) · [`python/syntax/47-json`](../../python/syntax/47-json/2-summary.md) · [`go/syntax/45`](../../go/syntax/45-encoding-json-tags-omitempty-pointers-numbers-and-streaming/2-summary.md) — 언어의 값과 JSON 글자 사이의 왕복
- [`cs/api-design/08-schema-and-serialization`](../../../cs/api-design/08-schema-and-serialization/2-summary.md) · [`cs/api-design/29-api-incidents`](../../../cs/api-design/29-api-incidents/2-summary.md) — 2^53 을 넘은 ID 의 사례와 대처
- [`cs/language/03-parsing-grammars-ast`](../../../cs/language/03-parsing-grammars-ast/2-summary.md) — 두 파서가 다르게 읽을 때의 위험 · 파서의 상한
- [`cs/architecture/03-floating-point-ieee754`](../../../cs/architecture/03-floating-point-ieee754/2-summary.md) — 배정밀도의 53비트
- [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.txt) The JavaScript Object Notation (JSON) Data Interchange Format(2 ~ 10절) · [ECMA-404](https://ecma-international.org/publications-and-standards/standards/ecma-404/) 2판(2017-12)
- [RFC 7493](https://www.rfc-editor.org/rfc/rfc7493.txt) The I-JSON Message Format(2절) · [RFC 4627](https://www.rfc-editor.org/rfc/rfc4627.txt)(2절 — 옛 `JSON-text`)
- Python 3.12 [`json`](https://docs.python.org/3.12/library/json.html)(Standard Compliance and Interoperability) · Go [`encoding/json`](https://pkg.go.dev/encoding/json) · [Go 1.27 Release Notes](https://go.dev/doc/go1.27) · ECMA-262 [25.5 The JSON Object](https://tc39.es/ecma262/multipage/structured-data.html#sec-json-object) · [jq 1.7 Manual](https://jqlang.org/manual/v1.7/)
- [JSON5](https://spec.json5.org/) · VS Code 문서 [JSON with Comments](https://code.visualstudio.com/docs/languages/json#_json-with-comments) · [YAML 1.2.2](https://yaml.org/spec/1.2.2/)(1.2절)

## 용어 풀이

- **구조 글자(structural character)** — 값의 테두리와 사이를 나타내는 여섯 글자 `[ ] { } : ,`.
- **서로게이트(surrogate)** — U+D800 ~ U+DFFF. UTF-16 이 U+FFFF 를 넘는 글자를 둘로 나눠 적을 때 쓰는 자리이고, 혼자서는 글자가 아니다.
- **I-JSON** — RFC 7493 이 정한 JSON 의 좁힌 꼴. 중복 키와 짝 없는 서로게이트를 금지하고 UTF-8 만 쓴다.

## 더 들어가면

- **키의 차례에 기대지 않는다.** RFC 8259 1절은 객체를 "an unordered collection" 으로 적는다. `{"b":1,"a":2,"10":3,"2":4}` 를 읽어 다시 쓰면 Python 과 jq 는 적힌 차례, node 는 `2` · `10` · `b` · `a`, Go(`map`)는 `10` · `2` · `a` · `b` 였다(`v-more.sh`). 설정 파일을 도구로 다시 쓰면 차이(diff)가 뒤섞이는 까닭이다.
- 두 표준은 파서의 확장을 두고 말이 다르다. RFC 8259 는 파서가 확장을 받아도 된다고 적고, ECMA-404 는 "A conforming processor of JSON texts should not accept any inputs that are not conforming JSON texts" 라고 적는다. 문법 자체는 같다(RFC 8259 1.2절).
- 파서는 크기 · 중첩 깊이 · 문자열 길이에 상한을 둘 수 있다(RFC 8259 9절). 신뢰할 수 없는 입력에서의 상한은 [`cs/language/03`](../../../cs/language/03-parsing-grammars-ast/2-summary.md) 에 있다.

## 실행 환경

**기준 소스** — RFC 8259 · ECMA-404 2판 · RFC 7493 · RFC 4627. 구현은 Python 3.12 의 `json` 문서 · Go 의 `encoding/json` 문서(go1.27.5 판의 쪽)와 Go 1.27 릴리스 노트 · ECMA-262 의 `JSON.parse` · jq 1.7 설명서. 확장 형식은 JSON5 명세와 VS Code 문서.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2027-01-02 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 확인(`v-more.sh`)도 같은 날 돌렸다. 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `LC_ALL=C.UTF-8` 만 주었다.\
**판** — 자바의 Jackson · Gson, 루비, PHP, 브라우저의 엔진, Node 18 보다 새 판, jq 1.8 은 돌리지 않았다. JSON5 와 `jsonc` 를 읽는 파서도 돌리지 않았다(명세와 문서의 문장만 인용했다). "마지막 값을 고른다"와 "받는다 · 거절한다"는 여기 적은 판의 것이다.
