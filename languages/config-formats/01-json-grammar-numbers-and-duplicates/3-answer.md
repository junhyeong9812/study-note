# config-formats/01 — JSON 의 문법 — 숫자와 중복 키 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. ① · ② 는 JSON 이고 ③ · ④ · ⑤ 는 아니다 — 값은 일곱 가지뿐이고, 맨 위에는 값 하나가 온다

**출력**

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

**왜 그런가**

- ① 은 JSON 이다. 객체 안에 배열이 있고 그 안에 숫자 · 문자열 · `true` · `null` 이 있다. 값의 종류 일곱 가지(객체 · 배열 · 숫자 · 문자열 · `true` · `false` · `null`) 안에 다 든다.
- ② 도 JSON 이다. RFC 8259 의 맨 위 규칙은 `JSON-text = ws value ws` 라서 어떤 값이든 혼자 올 수 있다.
- 2006년의 RFC 4627 에서는 아니었다. 그때의 규칙은 `JSON-text = object / array` 였다. 그래서 RFC 8259 는 객체나 배열만 내보내면 어느 구현이나 받는다고 덧붙인다.
- ③ 은 아니다. 이름 셋은 소문자만이다("The literal names MUST be lowercase"). `True` 는 Python 의 글자다.
- ④ 는 아니다. JSON 글은 값 **하나**다. Python · node · Go 는 거절했다.
- jq 만 `[1]` 과 `[2]` 두 값으로 읽었다. jq 는 입력을 값이 이어진 흐름으로 읽는 도구이기 때문이다(빈 입력에도 0 으로 끝났다). 표준은 파서가 JSON 이 아닌 꼴을 더 받는 것을 막지 않는다.
- ⑤ 도 아니다. 빈칸으로 치는 글자는 빈칸 · 탭 · LF · CR 넷뿐이고 폼 피드는 없다. 네 파서가 다 거절했다.

### 2. 주석 · 작은따옴표 · 끝 쉼표 둘, 네 자리다 — 파서는 더 받아도 되지만 생성기는 문법대로만 써야 한다

**출력**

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

**왜 그런가**

- JSON 이 아니게 만드는 자리는 넷이다 — `// 재시도 횟수`, `'timeout'`, `"b",]` 의 쉼표, 마지막 `],` 의 쉼표.
- **주석** — 문법에 주석의 규칙이 없다. 구조 글자 사이에 올 수 있는 것은 빈칸 · 탭 · LF · CR 뿐이다.
- **작은따옴표** — 이름은 문자열이고 문자열은 큰따옴표로만 연다.
- **끝 쉼표** — 쉼표는 값과 다음 값 사이에만 온다(`member *( value-separator member )`). 쉼표 뒤에는 배열이면 다음 값, 객체면 다음 이름이 꼭 와야 한다.
- 이 글을 받는 형식은 JSON5(따옴표 없는 이름 · 끝 쉼표 · 작은따옴표 · 주석 …)다. VS Code 의 `jsonc` 모드는 주석과 끝 쉼표를 받지만 작은따옴표는 그 문서가 받는다고 적은 것에 없다. 둘 다 **JSON 이 아닌 다른 형식**이다 — JSON5 는 스스로 "a proposed extension to JSON" 이라 적는다. 동료의 편집기가 조용했던 것은 파일을 그런 모드로 읽었기 때문일 수 있다.
- 표준은 두 쪽에 다른 것을 요구한다. 파서: "MUST accept all texts that conform to the JSON grammar" 이고 "MAY accept non-JSON forms or extensions" 다. 생성기: "The resulting text MUST strictly conform to the JSON grammar."
- 그래서 어떤 프로그램이 읽었다는 것은 그 프로그램이 확장을 받는다는 뜻일 수 있고, 그 글이 JSON 이라는 증명이 아니다. 다른 파서(`jq` · `json.load`)는 위 표처럼 거절한다.

### 3. ② · ④ · ⑤ · ⑥ · ⑦ 이 JSON 이다 — 짝 없는 서로게이트는 문법이 받고 파서가 갈린다

**출력**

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

**왜 그런가**

- ① 은 아니다. 꼭 이스케이프해야 하는 글자는 큰따옴표 · 백슬래시 · 제어 글자(U+0000 ~ U+001F)이고 탭(U+0009)이 거기에 든다. ② 처럼 `\t` 로 적어야 한다.
- ③ 은 아니다. 백슬래시 뒤에는 `"` `\` `/` `b` `f` `n` `r` `t` 와 `u` + 16진수 네 자리만 온다. `\x` 는 없다.
- ④ 는 `"A"` 와 같은 값이다.
- ⑤ 는 U+FFFF 를 넘는 글자 𝄞 를 서로게이트 두 개로 적은 것이다. 네 파서가 같은 글자로 읽었다. 길이가 1 · 2 · 4 인 것은 Python 이 코드 포인트를, node 가 UTF-16 코드 유닛을, Go 가 UTF-8 바이트를 세기 때문이다.
- ⑥ 은 **문법에 맞는다.** ABNF 는 `\u` 뒤의 네 자리가 글자인지를 보지 않는다. 표준은 받는 쪽의 동작이 "unpredictable" 이라고 적는다(8.2절).
- 실제로 결과가 달랐다. Python 과 node 는 짝 없는 서로게이트를 그대로 두었고, Go 와 jq 는 U+FFFD 로 바꿨다.
- 드러나는 때는 읽을 때가 아니다. Python 에 남은 값은 UTF-8 로 쓰려는 자리에서 `UnicodeEncodeError` 가 났다 — 파일에 쓰거나 다른 곳으로 보낼 때다.
- ⑦ 의 키는 **하나**다. `"a\\b"` 와 `"a\u005Cb"` 는 이스케이프를 풀면 같은 글자 `a\b` 다. 같은 이름이 두 번 나온 객체가 되어 마지막 값 2 가 남았다.

### 4. ① · ② · ③ 만 숫자다 — 꼴은 빼기 부호 · 정수부 · 소수부 · 지수부이고, 더 받아 주는 파서는 표준을 어긴 것이 아니다

**출력**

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

**왜 그런가**

- 숫자의 꼴은 `[ minus ] int [ frac ] [ exp ]` 다 — 빼기 부호, 정수부, 소수부, 지수부의 차례다.
- ① `-0` · ② `1.0` · ③ `1e2` 가 이 꼴에 맞는다.
- ④ `01` — 정수부는 `0` 이거나 1 ~ 9 로 시작한다("Leading zeros are not allowed").
- ⑤ `+1` — 맨 앞에 올 수 있는 부호는 빼기뿐이다. 더하기는 지수부에만 온다.
- ⑥ `.5` 는 정수부가 없고, ⑦ `1.` 은 소수점 뒤에 숫자가 없다. 소수부는 점과 숫자 하나 이상이다.
- ⑧ `0x10` — 10진수만 쓴다.
- ⑨ `NaN` — "Numeric values that cannot be represented in the grammar below (such as Infinity and NaN) are not permitted."
- 받아 주는 파서가 있어도 표준을 어긴 것이 아니다. 파서는 "MAY accept non-JSON forms or extensions" 다. Python 은 `NaN` · `Infinity` 를 받고(문서가 "outside the JSON spec" 이라 밝힌다), jq 1.7.1 은 `01` · `+1` · `.5` · `1.` 도 받았다.
- node 가 하나도 받지 않는 까닭은 ECMA-262 에 있다: "It is not permitted for a conforming implementation of JSON.parse to extend the JSON grammars."
- `json.dumps(float("nan"))` 은 `NaN` 을 내놓는다. **JSON 이 아닌 글**이라서 받는 쪽 파서(node · Go)가 거절한다. 생성기는 문법대로만 써야 하므로 이쪽은 표준을 어긴 것이다. `allow_nan=False` 를 주면 `ValueError` 로 막는다.
- `JSON.stringify(NaN)` 은 `null` 을 내놓는다. 문법에는 맞지만 받는 쪽은 "값이 없었다"와 "계산이 깨졌다"를 구분하지 못한다.

### 5. 표준은 숫자의 글자만 정했다 — 값의 종류와 정밀도는 파서가 정하고, 바뀔 때 오류는 없다

**출력**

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

**왜 그런가**

- `id`(9007199254740993) — Python 은 `int` 로 그대로, jq 는 글자 그대로다. node 와 Go(`any`)는 `9007199254740992` 로 읽었다.
- `ratio`(1.0) — Python 은 `float` 1.0, node 와 Go 는 1, jq 는 `1.0` 그대로다.
- `price`(1.10) — Python · node · Go 는 배정밀도의 근삿값(1.1)으로 읽는다. Python 은 `parse_float=decimal.Decimal` 을 주면 `Decimal('1.10')` 으로 글자 그대로 받는다.
- `big`(1E400) — Python 과 node 는 무한대가 되고, jq 는 손대지 않으면 자릿수를 간직해 `1E+400` 으로 내보낸다. Go 는 이 값을 `float64` 에 담지 못해 거절한다(`UnmarshalTypeError`) — 그래서 이 한 줄을 통째로 주면 Go 는 오류를 돌려준다(`v-more.sh`). `big` 이 없는 줄이라면 위에 적은 대로 읽는다.
- 까닭은 **표준이 글자의 꼴만 정했기 때문이다.** 문법에는 정수와 실수의 구분도 자릿수의 한계도 없다. ECMA-404: "JSON is agnostic about the semantics of numbers." RFC 8259 는 구현이 범위와 정밀도에 한계를 둘 수 있다고 적는다.
- 파서마다의 규칙은 이렇다. Python 은 소수점도 지수도 없으면 `int`, 하나라도 있으면 `float` 다. node 는 전부 배정밀도다. Go 는 `any` 에 `float64` 로 넣는다. jq 1.7 은 글자를 간직했다가 손대지 않은 값은 자릿수를 잃지 않고 내보낸다(지수의 꼴은 `1E400` → `1E+400` 처럼 바뀔 수 있다).
- **`id` 를 읽으면서 오류를 낸 파서는 없다.** node 와 Go 는 끝자리를 바꾸고 아무 말도 하지 않았다. 오류가 난 것은 `big` 을 받은 Go 하나이고, 그것도 `id` 때문이 아니다.
- 표준이 값이 정확히 같다고 적은 범위는 `[-(2**53)+1, (2**53)-1]` 이다. 배정밀도의 가수가 53비트라 2^53 과 2^54 사이의 정수는 하나 건너 하나만 표현되고, 그 위로는 간격이 더 벌어진다. 2^53 이 빠진 것은 2^53 과 2^53 + 1 이 같은 값으로 읽혀서, 2^53 을 받은 쪽이 원래 어느 글자였는지 알 수 없기 때문이다.
- `id` 는 **문자열**로 보낸다(I-JSON 의 권고 — "encode them in JSON string values"). `price` 는 문자열이나 가장 작은 단위의 정수로 보내고, 읽는 쪽의 타입을 약속한다.

### 6. 문법에는 맞는다 — 표준은 SHOULD 까지만 적었고, 네 파서는 말없이 마지막 값을 골랐다

**출력**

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

**왜 그런가**

- 문법에 맞는다. ABNF 의 `object` 는 이름이 겹치는지를 보지 않는다.
- RFC 8259 가 적은 세기는 **SHOULD** 다: "The names within an object SHOULD be unique." 금지(MUST NOT)가 아니다.
- 겹쳤을 때 받는 쪽이 어떻게 해야 하는지는 **정하지 않았다.** "the behavior of software that receives such an object is unpredictable" 라고 적고, 마지막 값만 돌려주는 구현이 많다 · 오류를 내는 구현도 있다 · 전부 돌려주는 구현도 있다고 늘어놓을 뿐이다.
- 네 파서는 모두 `{"role":"admin"}` 을 돌려주었고 오류도 경고도 없었다.
- 둘째 줄의 `a` 는 `{"y":2}` 다. 두 객체가 합쳐지지 않고 뒤의 것이 앞의 것을 통째로 바꾼다.
- Go 의 `encoding/json/v2` 는 거절한다(`duplicate object member name "role"`). Go 1.27 의 릴리스 노트가 v2 의 기본값으로 적은 것이다. 옛 꾸러미는 그대로 받는다.
- 위험한 까닭 — 앞단이 첫 `role`(`user`)을 보고 통과시키고 뒷단이 마지막 `role`(`admin`)을 쓰면, 검사한 값과 쓰는 값이 다르다. 표준이 "unpredictable" 이라 적은 자리라 두 파서가 같은 값을 고른다는 보장이 없다.
- 잡는 법 셋 — **보기**: `jq --stream` 이 이름과 값을 나온 차례대로 다 찍는다. **거절하기**: Python 의 `object_pairs_hook` 으로 쌍의 목록을 받아 겹치면 예외를 던지거나 Go 의 v2 를 쓴다. **약속하기**: 프로토콜이 I-JSON 을 쓴다("MUST NOT have members with duplicate names").

### 7. 맨 앞 세 바이트는 UTF-8 의 바이트 순서 표시다 — 쓰는 쪽은 붙이지 말아야 하고 받는 쪽은 넘어가도 된다

**출력**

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

**왜 그런가**

- `EF BB BF` 는 U+FEFF(바이트 순서 표시 — BOM)를 UTF-8 로 적은 것이다.
- 쓰는 쪽: "Implementations MUST NOT add a byte order mark (U+FEFF) to the beginning of a networked-transmitted JSON text." 받는 쪽: 오류로 다루지 않고 넘어가도 된다("MAY ignore").
- "MAY" 라서 파서마다 결과가 달랐다. node 와 Go 는 거절했고 jq 는 받았다.
- Python 은 바이트로 주면 받았고, 먼저 UTF-8 글로 바꿔서 주면 거절했다.
- UTF-8 이 아닌 바이트(`E9`)가 든 파일을 Go 와 jq 는 **받았다.** 깨진 바이트를 U+FFFD 로 바꿔 읽고 성공으로 끝났다.
- 뒤의 경우가 더 늦게 드러난다. BOM 은 파서가 그 자리에서 거절하니 바로 보인다. 깨진 바이트는 오류 없이 값만 바뀌어서, 그 값을 쓰는 곳(이름이 깨져 보이거나 비교가 어긋나는 곳)에 가서야 보인다. Python 은 이 파일을 거절했고 Go 의 v2 도 거절한다.
- 인코딩은 UTF-8 이다. RFC 8259 8.1절: "JSON text exchanged between systems that are not part of a closed ecosystem MUST be encoded using UTF-8".

### 8. `jq` 는 0 으로 끝나고 `max_conn` 은 500 한 번만 남는다 — `owner_id` 는 node 에서 오류 없이 다른 수가 된다

**출력**

```text
===== 명령: bash e8-config.sh =====
jq . w-conf.json > w-new.json -> 0
{
  "max_conn": 500,
  "owner_id": 12345678901234567890
}
python : {"max_conn": 500, "owner_id": 12345678901234567890}
node   : {"max_conn":500,"owner_id":12345678901234567000}
go any : {"max_conn":500,"owner_id":12345678901234567000}
go v2  : ERR jsontext: duplicate object member name "max_conn"
python, refusing duplicates: ERR ValueError
[["max_conn"],100] [["owner_id"],12345678901234567890] [["max_conn"],500] 
(exit 0)
```

**왜 그런가**

- `jq` 는 오류를 내지 않고 0 으로 끝났다. 같은 이름이 두 번 나온 객체는 문법에 맞고, jq 는 마지막 값을 고른다.
- `new.json` 에는 `max_conn` 이 **한 번**, 값 500 으로 남는다. 100 이 있었다는 흔적은 사라진다.
- 줄의 차례가 반대였다면 100 이 남는다. 고르는 기준이 "나중에 나온 것"이기 때문이다. 운영자는 500 으로 고쳤다고 여기지만 서비스는 100 으로 돈다 — 그리고 다듬은 파일에는 500 이 아예 없다.
- node 서비스는 `owner_id` 를 `12345678901234567000` 으로 읽는다. 2^53 을 넘는 정수라 배정밀도로 표현되는 가까운 값이 되고, **오류는 없다.**
- `jq` 가 글자를 그대로 내보낸 것은 근거가 못 된다. jq 1.7 은 손대지 않은 숫자의 자릿수를 간직했다가 쓸 뿐이고, 숫자를 어떤 값으로 읽는가는 **그 파일을 읽는 파서**가 정한다. Python 으로 확인해도 같다(`int` 라 그대로다).
- 검사 둘을 둔다. **중복 키** — 거절하는 파서(Python 의 `object_pairs_hook` · Go 의 `encoding/json/v2`)로 설정 파일을 읽어 본다. 마지막 줄처럼 `jq --stream` 으로 이름을 차례대로 뽑아 겹치는 것을 찾아도 된다. **큰 정수** — 2^53 - 1 을 넘는 값은 문자열로 적게 하고, 서비스가 쓰는 파서로 읽은 값을 원래 글자와 견준다.
- 두 문제의 뿌리는 같다. 문법에 맞는 글이라도 값은 읽는 쪽이 정하고, 다듬는 도구가 조용하다는 것은 아무것도 보증하지 않는다.

### 9. ① 표준 보장 ② 표준 보장(정하지 않았다는 것까지) ③ 구현(Python) ④ 구현(Go) ⑤ 이 PC의 관찰

- ① **표준 보장** — RFC 8259 6절의 `int = zero / ( digit1-9 *DIGIT )` 와 "Leading zeros are not allowed" 다.
- ② **표준 보장** — RFC 8259 4절이 "unpredictable" 이라고 적는다. 어떻게 해야 하는지를 정하지 않았다는 것까지가 표준이 말한 것이다.
- ③ **구현(Python)** — `json` 문서가 적는 이 모듈의 동작이다("only the value of the last name-value pair is used"). 표준이 열어 둔 자리에서 Python 이 고른 것이다.
- ④ **구현(Go)** — `encoding/json` 문서의 "float64, for JSON numbers" 다. 표준은 숫자를 어떤 타입으로 읽을지 정하지 않는다.
- ⑤ **이 PC의 관찰** — jq 1.7.1 에서 돌려 본 결과다. jq 의 설명서에서 이 동작을 적은 문장을 찾지 못했고, 표준은 파서가 더 받는 것을 허락할 뿐이다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `python3 --version` · `node --version` · `go version` · `jq --version` · `dpkg -s jq` | Python 3.12.3 · Node v18.19.1 · Go 1.27.1 · jq 1.7.1 | 「실행 환경」 |
| 문법 전체(`e1-grammar.sh`) | `bash` | 위 출력 | 1 |
| 없는 것(`e2-not-json.sh`) | 〃 | 위 출력 | 2 |
| 문자열(`e3-strings.sh`) | 〃 | 위 출력 | 3 |
| 숫자의 문법(`e4-number-grammar.sh`) | 〃 | 위 출력 | 4 |
| 숫자의 값(`e5-number-values.sh`) | 〃 | 위 출력 | 5 |
| 중복 키(`e6-duplicates.sh`) | 〃 | 위 출력 | 6 |
| 인코딩(`e7-encoding.sh`) | 〃 | 위 출력 | 7 |
| 설정 파일(`e8-config.sh`) | 〃 | 위 출력 | 8 |
| 키의 차례 / 끝의 줄바꿈 / 자바스크립트 리터럴과 `JSON.parse` / 이스케이프한 이름과 그대로 적은 이름 / 숫자의 다른 꼴 / 2^53 과 이웃 / 같은 이름 · 같은 값 / 숫자 필드 넷의 한 줄 / 차례를 바꾼 중복 키 / `require` 와 BOM / `parse_constant` · `strict=False` / 검사 도구의 종료 상태 / 짝 없는 서로게이트를 다시 쓰기(`v-more.sh`) | `bash` | 정리 글에 적은 대로 | 정리 글 (2) ~ (7)절 · 「어디서 틀리나」 · 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 표준 밖의 글자(`01` · `NaN` · 값 여럿)를 받는가 | **파서와 판**(jq 1.7.1 · Python 3.12 는 일부를 받는다) |
| 숫자가 어떤 타입이 되는가 | **파서**(Python 은 꼴로 가르고, node 는 배정밀도, Go 는 받는 그릇) |
| 겹친 이름에서 무엇을 고르는가 | **파서**(넷은 마지막 값 · Go 의 v2 는 거절) |
| 짝 없는 서로게이트 · 깨진 UTF-8 | **파서**(Python 은 그대로 두거나 거절 · Go v1 과 jq 는 U+FFFD) |
| 맨 앞의 BOM | **파서와 읽는 길**(jq · Python 의 바이트 입력 · node 의 `require` 는 받았다) |

## 실행 환경

이 파일의 출력은 **Python 3.12.3 · Node v18.19.1 · Go 1.27.1 · jq 1.7.1 · Ubuntu 24.04.5 LTS** 에서 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `LC_ALL=C.UTF-8` 만 준 채 2027-01-02 에 실제로 돌려 받은 것이고 고친 글자가 없다. 칸은 같은 바이트를 네 파서에 주고 받은 값을 다시 쓴 것이다(숫자는 타입을 앞에, 문자열은 길이를 뒤에).\
★ **근거로 읽을 항목** — 받는가 거절하는가 · 받은 값과 타입 · 종료 상태. **근거로 읽지 않을 항목** — 예외의 이름과 오류 문구의 글자 · 다른 판의 파서가 낼 답.
