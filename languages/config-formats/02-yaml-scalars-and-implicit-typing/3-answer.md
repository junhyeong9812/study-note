# config-formats/02 — YAML 의 스칼라와 암묵적 타입 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 이스케이프가 풀리는 것은 큰따옴표뿐이고, 블록의 끝 줄바꿈은 `-` 와 `+` 가 정한다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q1 ---
PyYAML : {str "a": str "x\\ny", str "b": str "x\\ny", str "c": str "x\ny", str "d": str "one\ntwo\n\nthree\n", str "e": str "one two\nthree\n", str "f": str "text\n", str "g": str "text", str "h": str "text\n\n"}
js-yaml, yaml.v3: same values
```

**왜 그런가**

- 다섯 꼴은 플레인 · 작은따옴표 · 큰따옴표 · 리터럴 블록(`|`) · 접힘 블록(`>`)이다.
- `a` 와 `b` 는 글자 넷 `x` `\` `n` `y` 다. `c` 만 `x` · 줄바꿈 · `y` 의 셋이다.
- 이스케이프는 큰따옴표에서만 풀린다. YAML 1.2.2 5.7절: "escape sequences are only interpreted in double-quoted scalars." 작은따옴표 안에서 바꿔 적는 것은 `''` 하나뿐이고 플레인에는 이스케이프가 없다.
- `d` 는 `"one\ntwo\n\nthree\n"` 이다. 리터럴은 줄바꿈을 그대로 둔다.
- `e` 는 `"one two\nthree\n"` 이다. 접힘은 줄바꿈을 빈칸 하나로 잇고, 빈 줄을 만나면 줄바꿈 하나를 남긴다(더 깊이 들여 쓴 줄은 잇지 않는다).
- `f` 는 `"text\n"`, `g` 는 `"text"`, `h` 는 `"text\n\n"` 이다. 표시가 없으면 마지막 줄바꿈 하나만 남기고(clip), `-` 는 다 떼고(strip), `+` 는 뒤의 빈 줄까지 남긴다(keep).
- 끝에 줄바꿈이 붙으면 안 되는 값은 `|-` 로 적는다. 한 줄이면 따옴표로 적는 쪽이 더 짧다.
- 세 파서(PyYAML · js-yaml · `yaml.v3`)가 같은 값을 읽었다. 이 절의 규칙은 타입의 짐작과 달리 파서마다 갈리지 않았다.

### 2. ② · ⑥ · ⑨ 는 거절되고, ③ 과 ⑤ 는 오류 없이 값이 잘린다 — 잘리는 쪽이 더 위험하다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q2 ---
input                   | PyYAML safe_load        | js-yaml load                  | go yaml.v3 (any)        | sigs.k8s.io/yaml -> JSON
v: http://example.com/x | str "http://example.com/x"| str "http://example.com/x"    | str "http://example.com/x"| "http://example.com/x"
v: a: b                 | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
v: pa55 #word           | str "pa55"              | str "pa55"                    | str "pa55"              | "pa55"
v: pa55#word            | str "pa55#word"         | str "pa55#word"               | str "pa55#word"         | "pa55#word"
v: #word                | null                    | null                          | null                    | null
v: *.example.com        | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
v: -x                   | str "-x"                | str "-x"                      | str "-x"                | "-x"
v: {{ name }}           | ERR ConstructorError    | {str "[object Object]": null} | ERR                     | ERR
v: @admin               | ERR ScannerError        | ERR YAMLException             | ERR                     | ERR
```

**왜 그런가**

- ① 은 읽힌다. `:` 뒤에 빈칸이 없어서 값의 글자다. 플레인이 담지 못하는 것은 `: `(쌍점과 빈칸)다.
- ② 는 거절된다. "Plain scalars must never contain the “: ” and “ #” character combinations."(7.3.3절)
- ③ 은 읽히고 값은 `"pa55"` 다. ` #`(빈칸과 샵)부터 주석이다. 오류가 없다.
- ④ 는 `"pa55#word"` 그대로다. 샵 앞에 빈칸이 없다.
- ⑤ 는 `null` 이다. 값 자리가 주석뿐이라 비어 있다.
- ⑥ 은 거절된다. `*` 는 별칭의 표시라 플레인의 첫 글자가 될 수 없다.
- ⑦ 은 `"-x"` 다. `-` 는 뒤에 빈칸이 없으면 첫 글자가 될 수 있다.
- ⑧ 은 플로 매핑으로 읽힌다(`{` 로 시작한다). PyYAML 은 `ConstructorError`(found unhashable key)로 멈췄고, js-yaml 은 **받아서** 키가 `"[object Object]"` 인 객체를 만들었다. Go 쪽 둘은 거절했다.
- ⑨ 는 거절된다. `@` 는 뒷날을 위해 비워 둔 글자다.
- **더 위험한 것은 ③ 과 ⑤, 그리고 js-yaml 에서의 ⑧ 이다.** 거절되는 줄은 그 자리에서 드러난다. 잘린 비밀번호와 `null` 이 된 값은 파서가 성공했다고 하므로 한참 뒤에 "인증이 안 된다"로 나타난다.
- 고치는 법은 따옴표다. `'a: b'` · `"pa55 #word"` · `"*.example.com"` · `"{{ name }}"` · `"@admin"` 은 문자열이다.

### 3. 따옴표 없는 칸만 규칙에 대어 보고, 그 규칙은 파서가 고른다 — PyYAML 은 1.1, js-yaml 은 1.2

**출력**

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

**왜 그런가**

- PyYAML: `false` · 정수 8 · 문자열 `"0o10"` · 문자열 `"1e3"` · 날짜 · `None` · `True` · 문자열 `"true"`.
- js-yaml: 문자열 `"NO"` · 숫자 10 · 숫자 8 · 숫자 1000 · `Date` · `null` · `true` · 문자열 `"true"`.
- 일곱째와 여덟째가 갈리는 까닭은 꼴이다. 파서는 태그를 적지 않은 값에 표시를 붙인다 — 플레인 스칼라에는 `?`, 따옴표나 블록 꼴의 스칼라에는 `!`(3.3.2절). `!` 는 문자열로 정하고, `?` 만 규칙에 대어 본다.
- **스키마**는 태그의 집합과, `?` 를 푸는 규칙의 묶음이다.
- 페일세이프 스키마에는 타입을 짐작하는 규칙이 없다. 명세의 글로는 `?` 를 풀지 않은 채 두고, PyYAML 의 `BaseLoader` 와 js-yaml 의 `FAILSAFE_SCHEMA` 는 그것을 문자열로 내준다. JSON 스키마는 `null` · `true` · `false` 와 JSON 꼴의 숫자만 알아본다. 코어 스키마는 거기에 `Null` · `~` · `True` · `0o7` · `0x3A` · `.inf` 같은 꼴을 더하고, 맞는 것이 없으면 문자열로 한다.
- 명세는 코어를 "the recommended default schema that YAML processor **should** use unless instructed otherwise" 라고 적었다. 권고다. 그래서 기본 규칙이 파서마다 다를 수 있고, PyYAML 은 YAML 1.1 의 규칙(유형 문서)으로, js-yaml 은 1.2 에 가까운 규칙으로 읽는다.
- `%YAML 1.2` 를 적어도 PyYAML 의 결과는 그대로였다(`NO` 가 여전히 거짓). Go 쪽 둘은 그 문서를 거절했다. 판을 적는다고 규칙이 바뀌지 않는다.
- 다 문자열로 읽으려면 PyYAML 은 `yaml.load(s, Loader=yaml.BaseLoader)`, js-yaml 은 `load(s, {schema: FAILSAFE_SCHEMA})` 다. `~` 와 `true` 까지 문자열이 된다.
- 쓰는 쪽에서 할 수 있는 일은 따옴표나 `!!str` 이다. 그 칸은 어느 파서에서나 문자열이다.

### 4. `NO` 는 1.1 에서 거짓이다 — 코어 스키마의 참거짓은 `true` 와 `false` 뿐이다

**출력**

```text
===== 명령: bash q-checks.sh =====
--- Q4 ---
PyYAML : {str "countries": [str "DE", str "FR", bool false, str "SE"], str "a": bool true, str "b": bool true, str "c": str "tRuE", str "d": bool true, str "e": str "y", str "f": null, str "g": str ""}
js-yaml: {str "countries": [str "DE", str "FR", str "NO", str "SE"], str "a": bool true, str "b": bool true, str "c": str "tRuE", str "d": str "yes", str "e": str "y", str "f": null, str "g": str ""}
yaml.v3: {str "a": bool true, str "b": bool true, str "c": str "tRuE", str "countries": [str "DE", str "FR", str "NO", str "SE"], str "d": str "yes", str "e": str "y", str "f": null, str "g": str ""}
k8s    : {"a":true,"b":true,"c":"tRuE","countries":["DE","FR",false,"SE"],"d":true,"e":true,"f":null,"g":""}
```

**왜 그런가**

- `countries` 의 셋째 칸이 PyYAML 과 `sigs.k8s.io/yaml` 에서 `false` 가 됐다. js-yaml 과 `yaml.v3` 에서는 문자열 `"NO"` 다. 나머지 세 칸은 어디서나 문자열이다.
- 어느 파서에서나 참거짓: `a`(`true`) · `b`(`True`).
- 파서에 따라 갈린다: `d`(`yes`) — PyYAML 과 `sigs.k8s.io/yaml` 에서 참, 나머지 둘에서 문자열. `e`(`y`) — `sigs.k8s.io/yaml` 에서만 참.
- 어느 파서에서도 참거짓이 아니다: `c`(`tRuE`). 어느 판의 꼴에도 없다.
- 코어 스키마(1.2)의 참거짓은 `true | True | TRUE | false | False | FALSE` 여섯 낱말이다. 1.1 의 유형 문서는 여기에 `y` · `n` · `yes` · `no` · `on` · `off` 와 그 대소문자 꼴을 더해 스물두 낱말이다.
- `e` 가 갈리는 까닭: `y` 는 유형 문서의 정규식에 있지만 PyYAML 의 정규식(`resolver.py`)에는 없고 go-yaml v2 의 표(`resolve.go`)에는 있다. 1.1 을 따른다는 파서끼리도 목록이 같지 않다.
- `f` 와 `g` 는 다르다. `f` 는 null, `g` 는 빈 문자열이다. 빈 값은 코어 스키마의 null 꼴 가운데 하나다.
- PyYAML 에서 셋째 값은 `False` 라서 `.lower()` 가 `AttributeError` 를 낸다. 오류가 **읽을 때가 아니라 쓸 때** 나는 것이고, 값을 저장하거나 견주기만 하는 코드에서는 끝까지 나지 않는다.
- 쿠버네티스의 문서가 권하는 것: `true` 와 `false` 만 쓰고, 참거짓처럼 보이는 글자는 따옴표로 묶는다.

### 5. 앞의 0 · 지수 · 쌍점의 뜻이 1.1 과 1.2 에서 다르다 — `3.10` 만은 어디서나 `3.1` 이다

**출력**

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

```text
===== 명령: bash v-more.sh =====
--- 1. 08 and 09 ---
input                     | PyYAML safe_load          | js-yaml load          | go yaml.v3 (any)        | sigs.k8s.io/yaml -> JSON
v: 07                     | int 7                     | number 7              | int 7                   | 7
v: 08                     | str "08"                  | number 8              | float64 8               | 8
v: 09                     | str "09"                  | number 9              | float64 9               | 9
v: 0777                   | int 511                   | number 777            | int 511                 | 511
--- 2. port pairs ---
input                     | PyYAML safe_load          | js-yaml load          | go yaml.v3 (any)        | sigs.k8s.io/yaml -> JSON
v: [22:22, 80:80, 8080:80, "22:22"]| [int 1342, str "80:80", str "8080:80", str "22:22"]| [str "22:22", str "80:80", str "8080:80", str "22:22"]| [str "22:22", str "80:80", str "8080:80", str "22:22"]| ["22:22","80:80","8080:80","22:22"]
```

**왜 그런가**

- ① `010`: PyYAML 정수 8, js-yaml 숫자 10. ② `0o10`: PyYAML 문자열, js-yaml 숫자 8.
- 1.1 의 8진 꼴은 앞의 0 이다(`[-+]?0[0-7_]+`). 1.2 의 코어 스키마에서 8진은 `0o [0-7]+` 이고, 앞에 0 이 붙은 글자는 10진 꼴 `[-+]? [0-9]+` 에 맞는다. PyYAML 은 1.1 을, js-yaml 은 1.2 를 따른다.
- ③ `07`: 둘 다 7. ④ `08`: PyYAML **문자열** `"08"`, js-yaml 숫자 8.
- `08` 은 8진 꼴이 아니고(8 이 들었다), 1.1 의 10진 꼴(`0|[1-9][0-9_]*`)은 앞의 0 을 받지 않는다. 맞는 꼴이 없어 문자열이 된다. 값에 따라 타입이 바뀐다.
- ⑤ `1e3`: PyYAML 문자열, js-yaml 1000. ⑥ `1.5e+3`: 둘 다 1500.
- PyYAML 의 실수 꼴은 **소수점**과 **지수의 부호**를 요구한다. `1e3` 에는 둘 다 없다.
- ⑦ `3.10`: 둘 다 `3.1`. 판의 차이가 아니다. 소수점이 하나 든 숫자는 어느 규칙으로도 실수다. 버전 번호는 따옴표로 묶어야 한다.
- ⑧ `1.2.3`: 둘 다 문자열. PyYAML 의 실수 꼴과 코어 스키마의 실수 꼴은 점을 하나만 받는다.
- ⑨ `22:22`: PyYAML 정수 1342, js-yaml 문자열. ⑩ `8080:80`: 둘 다 문자열.
- 1.1 은 쌍점으로 60진수를 적게 했다(22 × 60 + 22 = 1342). 꼴이 `[1-9][0-9_]*(:[0-5]?[0-9])+` 라서 쌍점 뒤는 0 ~ 59 여야 한다. 80 은 맞지 않아 문자열로 남는다.
- Compose 명세가 포트 쌍을 따옴표로 묶으라고 적는 까닭이다. 어떤 포트는 걸리고 어떤 포트는 안 걸리므로 늘 묶는다.

### 6. 날짜는 1.1 의 타입이고, 키도 같은 규칙으로 짐작된다

**출력**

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

**왜 그런가**

- ① PyYAML 은 `datetime.date`, js-yaml 은 `Date`, `yaml.v3` 는 `time.Time`, `sigs.k8s.io/yaml` 은 문자열 `"2001-12-14"` 로 냈다.
- 코어 스키마의 표에는 날짜의 꼴이 없다. 1.2 의 코어만 따르면 문자열이어야 한다. 날짜는 1.1 의 유형 문서(`!!timestamp`)에 있고, 세 파서가 기본으로 그것을 더해 읽는다.
- ② 는 셋이 다 달랐다. PyYAML 은 `ValueError` 로 파일 읽기 전체가 실패했다. js-yaml 은 오류 없이 2002-02-14 로 읽었다. `yaml.v3` 는 문자열로 두었다.
- ③ 은 PyYAML 에서 정수 45045 다(12 × 3600 + 30 × 60 + 45). 시각이 아니라 60진 정수의 꼴에 맞는다. 나머지에서는 문자열이다.
- ④ PyYAML 에서 키는 `True` 다. `d["on"]` 은 `KeyError` 이고 `d[True]` 로 찾아야 한다. `sigs.k8s.io/yaml` 이 낸 JSON 의 이름은 `"true"` 다(JSON 의 이름은 문자열뿐이다).
- ⑤ PyYAML 은 키 하나(`True: 4`)만 남기고 오류가 없다 — 네 키가 다 참으로 읽혀 마지막 값이 남았다. js-yaml 은 거절했다(`true` 와 `True` 가 같은 키다). `yaml.v3` 는 키 셋(`true` · `"on"` · `"yes"`)을 남겼다.
- 키는 매핑 안의 스칼라일 뿐이라 값과 같은 규칙을 탄다. 문자열이어야 하는 키도 따옴표로 묶는다(`"on": push`).

### 7. 그릇이 `bool` 이면 `yes` 를 참으로 읽어 주지만, 값을 먼저 읽고 글자로 되돌리는 길은 `NO` 를 `"false"` 로 만든다

**출력**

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

**왜 그런가**

- `enabled: yes` 는 세 길에서 다 `Enabled:true` 다.
- `name: NO` — (가) `"NO"`, (나) `"false"`, (다) 오류(`cannot unmarshal bool into Go struct field Conf.name of type string`).
- `version: 1.10` — (가) `"1.10"`, (나) `"1.1"`, (다) 오류(`cannot unmarshal number into … of type string`).
- (가) go-yaml v3 는 그릇의 타입을 보고 정한다. README: "YAML 1.1 bools (_yes/no, on/off_) are supported as long as they are being decoded into a typed bool value. Otherwise they behave as a string." `bool` 칸이라서 `yes` 가 참이고, `string` 칸이라서 `NO` 가 글자 그대로다.
- (나)와 (다)는 둘 다 YAML 을 먼저 **값으로** 읽는다(옛 go-yaml 로 — `NO` 는 거짓, `1.10` 은 1.1). 그 뒤가 다르다.
- (나) `Unmarshal` 은 그릇이 `string` 이면 참거짓과 숫자를 글자로 바꿔 넣는다. 이미 바뀐 값의 글자이므로 `"false"` 와 `"1.1"` 이 된다.
- (다) `YAMLToJSON` 은 그릇을 모른 채 `{"name":false}` 를 만들고, `encoding/json` 은 `false` 를 `string` 에 넣기를 거절한다.
- **더 알아채기 어려운 것은 (나)다.** (다)는 오류로 멈추고 (나)는 틀린 값을 갖고 계속 간다.
- 세 길에서 다 맞게 하려면 문자열 칸의 값에 따옴표를 붙인다 — `name: "NO"` · `version: "1.10"`. 참거짓은 `true` 로 적는다(`enabled: "yes"` 는 (가)에서만 참이고 (나) · (다)에서 오류다).

### 8. PyYAML 은 자기 규칙으로만 따옴표를 붙인다 — 왕복이 같다는 것은 같은 파서에 대해서만 참이다

**출력**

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

**왜 그런가**

- 따옴표를 붙인 값: `NO` · `010` · `1.10` · `22:22` · `2001-12-14` · `null`. 붙이지 않은 값: `y` · `0o10` · `1e3`.
- 기준은 **PyYAML 자신이 그 글자를 다시 읽을 때 문자열이 아닌 것이 되는가**다. PyYAML 의 규칙(1.1)에서 `y` · `0o10` · `1e3` 은 문자열이라 그대로 쓴다.
- 따옴표 없이 나간 셋을 js-yaml 은 `"y"` · 8 · 1000 으로, `yaml.v3` 는 `"y"` · 8 · 1000 으로, `sigs.k8s.io/yaml` 은 `true` · 8 · 1000 으로 읽었다.
- "PyYAML 로 다시 읽어 같았다"는 PyYAML 로 읽는 쪽에 대해서만 보장한다. 규칙이 다른 파서가 같은 값을 읽는다는 보장은 아니다.
- js-yaml 의 `dump` 는 `a` 와 `b` 를 `'NO'` · `'y'` 로 쓴다. 옛 규칙(1.1)으로 읽는 쪽까지 헤아린 것이다. `noCompatMode: true` 를 주면 따옴표 없이 쓴다.
- `yaml.v3` 의 `Marshal` 은 아홉 개를 다 큰따옴표로 썼다. 이 두 생성기가 쓴 글은 네 파서가 다 문자열로 읽었다.
- 다른 프로그램이 읽을 YAML 을 쓸 때는 읽는 쪽의 파서로 확인하거나, 문자열을 늘 따옴표로 쓰게 하거나, JSON 으로 쓴다.

### 9. 두 프로그램이 다르게 읽는 키가 넷이고, 똑같이 틀리게 읽는 키가 둘이다

**출력**

```text
===== 명령: bash e9-config.sh =====
--- conf.yaml ---
PyYAML : {str "name": str "api", str "version": float 1.1, str "region": bool false, str "debug": bool true, str "mode": int 420, str "ports": [int 1342, str "8080:80"], str "password": str "pa55", str "released": date 2026-12-31, str "motd": str "hello\n"}
js-yaml: {str "name": str "api", str "version": number 1.1, str "region": str "NO", str "debug": str "yes", str "mode": number 644, str "ports": [str "22:22", str "8080:80"], str "password": str "pa55", str "released": Date 2026-12-31T00:00:00.000Z, str "motd": str "hello\n"}
yaml.v3: {str "debug": str "yes", str "mode": int 420, str "motd": str "hello\n", str "name": str "api", str "password": str "pa55", str "ports": [str "22:22", str "8080:80"], str "region": str "NO", str "released": time 2026-12-31T00:00:00Z, str "version": float64 1.1}
k8s    : {"debug":true,"mode":420,"motd":"hello\n","name":"api","password":"pa55","ports":["22:22","8080:80"],"region":false,"released":"2026-12-31","version":1.1}
--- conf-fixed.yaml ---
PyYAML : {str "name": str "api", str "version": str "1.10", str "region": str "NO", str "debug": bool true, str "mode": str "0644", str "ports": [str "22:22", str "8080:80"], str "password": str "pa55 #word", str "released": str "2026-12-31", str "motd": str "hello"}
js-yaml: {str "name": str "api", str "version": str "1.10", str "region": str "NO", str "debug": bool true, str "mode": str "0644", str "ports": [str "22:22", str "8080:80"], str "password": str "pa55 #word", str "released": str "2026-12-31", str "motd": str "hello"}
yaml.v3: {str "debug": bool true, str "mode": str "0644", str "motd": str "hello", str "name": str "api", str "password": str "pa55 #word", str "ports": [str "22:22", str "8080:80"], str "region": str "NO", str "released": str "2026-12-31", str "version": str "1.10"}
k8s    : {"debug":true,"mode":"0644","motd":"hello","name":"api","password":"pa55 #word","ports":["22:22","8080:80"],"region":"NO","released":"2026-12-31","version":"1.10"}
(exit 0)
```

**왜 그런가**

- 다르게 읽는 키는 넷이다.
  - `region`: PyYAML `False`, js-yaml `"NO"`.
  - `debug`: PyYAML `True`, js-yaml `"yes"` — 서비스가 `=== true` 로 견주면 꺼진 것으로 본다.
  - `mode`: PyYAML 420(8진 `0644`), js-yaml 644.
  - `ports` 의 첫 칸: PyYAML 1342, js-yaml `"22:22"`.
- `released` 는 둘 다 날짜 타입으로 읽었고(언어의 타입은 다르다), 문자열을 기대한 코드라면 양쪽에서 다 어긋난다.
- **똑같이 틀리게 읽는 키는 `version` 과 `password` 다.**
  - `version` 은 둘 다 `1.1` 이다. `1.10` 은 1.1 과 1.2 어느 규칙으로도 실수의 꼴이라 파서를 바꿔도 같다.
  - `password` 는 둘 다 `"pa55"` 다. ` #` 부터 주석인 것은 타입의 짐작이 아니라 플레인 스칼라의 문법이다.
- `motd` 는 글자 여섯 개다 — `hello` 와 줄바꿈. `|` 는 마지막 줄바꿈 하나를 남긴다.
- 고친 파일(`conf-fixed.yaml`)은 문자열이어야 하는 값을 다 따옴표로 묶고 `debug` 를 `true` 로 적은 것이다. 네 파서가 같은 값을 읽었다.
- 따옴표 없이 둘 수 있는 것은 `api` 처럼 어느 규칙의 꼴에도 맞지 않는 글자와 `true` 다. `true` 는 1.1 과 1.2 에서 다 참이다.
- 출력의 `yaml.v3` 와 `k8s` 줄까지 보면, 읽는 프로그램이 늘면 다르게 읽는 자리도 늘 수 있다(`released` 는 `k8s` 에서만 문자열이다). 문자열을 따옴표로 묶은 아래 파일은 넷이 같았다.
