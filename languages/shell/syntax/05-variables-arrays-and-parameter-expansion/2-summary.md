# shell/syntax/05 — 변수 · 배열 · 매개변수 확장 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

02번 주제는 `$var` 가 값으로 바뀐 **뒤에** 그 결과가 어떻게 나뉘는지를 보았고, 값을 고쳐 꺼내는 `${var:-기본}` 꼴과 배열은 여기로 넘겼다([02](../02-quoting-and-expansion-order/2-summary.md)).
이 주제는 그 앞쪽을 채운다 — **변수에 값이 어떻게 들어가고, 꺼낼 때 `${…}` 안에서 무엇을 고칠 수 있으며, 값 여러 개는 어디에 담는가.**
변수가 함수와 자식 프로세스에서 어디까지 보이는가(`local` · `export`)는 06번 주제로, 없는 변수를 오류로 만드는 `set -u` 는 07번 주제로 넘어간다([목록](../README.md)).

세 층의 뜻은 01번 주제와 같다. 이 주제의 사실도 셋 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)의 셸 명령 언어가 정한 것 | 표준 원문 인용 |
| **구현(셸)** | bash · dash 가 그렇게 하는 것. 표준이 정하지 않았거나 표준과 다른 자리다 | 그 셸의 매뉴얼 + 실행 출력 |
| **이 PC의 관찰** | 이 배포판 · 이 설정에서 이번에 본 것 | 실행 출력 |

## 이 판

```text
===== 명령: bash --version | head -1 =====
GNU bash, 버전 5.2.21(1)-release (x86_64-pc-linux-gnu)
===== 명령: dpkg -s dash | grep Version =====
Version: 0.5.12-6ubuntu5
===== 명령: lsb_release -ds ; uname -r =====
Ubuntu 24.04.5 LTS
7.0.0-44-generic
```

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| `${v:-w}` · `${v%pat}` 의 결과 | 같은 값이면 달라지지 않음 | 표준의 규칙이다 |
| `${v:1:3}` · `${v//a/b}` · 배열이 되는가 | **셸마다 다르다** | (5) ~ (7)절 — 표준에 없는 bash 의 문법이다 |
| `${#v}` 가 세는 것 | 로캘과 셸에 따라 다르다 | (4)절 — 한글 두 글자가 2 이기도 6 이기도 했다 |

「이 판」 뒤의 출력은 `LC_ALL=C` 로 돌렸다. `args` 는 받은 인자의 수와 인자 하나하나를 `<>` 로 싸서 찍는 함수다(02번 주제와 같은 것). `<수>: <…>` 꼴의 출력 줄은 모두 이 함수가 찍은 것이다.

```text
===== 소스: args.sh =====
args() { printf '%d:' "$#"; for a in "$@"; do printf ' <%s>' "$a"; done; echo; }
```

## 한눈에 — 쉽게 말하면

**변수는 이름표가 붙은 상자이고, `${…}` 는 상자를 건드리지 않고 "꺼내면서 고쳐 읽는" 문법이다. 상자 하나에는 글 하나만 들어가므로, 여러 개를 담으려면 칸이 나뉜 상자(배열)가 따로 있어야 한다.**

| 비유 | 실체 |
|---|---|
| 상자가 없다 / 빈 상자가 있다 / 든 상자가 있다 | 변수의 세 상태 — 없음(unset) · 빈 값(null) · 값 있음 |
| 꺼내면서 "비었으면 이것으로 읽어라" | `${var:-기본}` — 변수는 그대로다 |
| 칸마다 번호가 붙은 서랍 | bash 의 배열 — `"${arr[@]}"` 는 칸 하나를 낱말 하나로 꺼낸다 |
| 서랍 없는 집의 하나뿐인 선반 | `sh` 의 위치 매개변수 — `set --` 로 채우고 `"$@"` 로 꺼낸다 |

```text
  없음(unset) ──  x=  ──▶ 빈 값(null) ── x=1 ──▶ 값 있음
       ▲                                           │
       └──────────────── unset x ──────────────────┘
```

> **매개변수(parameter)** — 값을 담는 것 전부. 이름이 붙은 것(변수) · 번호가 붙은 것(위치 매개변수 `$1`) · 특별한 글자(`$?` · `$#`)가 있다.\
> 예: `$HOME` 과 `$1` 과 `$?` 는 모두 매개변수이고, 그 가운데 `HOME` 만 변수다.

> **매개변수 확장(parameter expansion)** — `$name` · `${name…}` 을 그 값(이나 값을 고친 것)으로 바꾸는 일.\
> 예: `f=a.txt` 일 때 `${f%.txt}` 는 `a` 다. `f` 의 값은 그대로 `a.txt` 다.

## 이 주제가 답하려는 질문

1. "변수가 없다"와 "변수가 비었다"는 어떻게 다르고, `${x:-w}` 와 `${x-w}` 는 그 차이를 어떻게 쓰는가.
2. 외부 명령(`basename` · `sed`) 없이 값의 앞뒤를 떼는 문법 가운데 어디까지가 `sh` 에서 도는가.
3. 빈칸이 든 값 여러 개를 문자열 변수 하나에 담으면 왜 깨지고, 배열은 무엇을 지켜 주는가.

## 동작 방식

### (1) 대입과 세 상태 — 없음 · 빈 값 · 값 있음

```text
===== 소스: e1-vars.sh =====
# 대입의 꼴 · 없음 / 빈 값 / 값
. ./args.sh
x = 1
echo "x = 1 -> $?"
x=1
y=
unset z
args "$x" "$y" "$z"
echo "x:${x+set} y:${y+set} z:${z+set}"
greeting=hello world
echo "greeting=hello world -> $?  greeting:${greeting+set}"
===== 명령: bash e1-vars.sh  (bash --posix 도 같은 출력 · dash 는 오류 문구만 다르다) =====
e1-vars.sh: line 3: x: command not found
x = 1 -> 127
3: <1> <> <>
x:set y:set z:
e1-vars.sh: line 10: world: command not found
greeting=hello world -> 127  greeting:
(exit 0)
```

- **`=` 의 양쪽에 빈칸을 두지 못한다.** `x = 1` 은 대입이 아니라 `x` 라는 명령에 인자 `=` 와 `1` 을 준 줄이다(127 은 명령을 찾지 못했다는 종료 상태 — 01번 주제). 셸은 `이름=값` 이 **한 낱말**일 때만 대입으로 읽는다.
- 이름에 쓸 수 있는 글자는 밑줄 · 숫자 · 영문자이고 첫 글자는 숫자가 아니다(XBD 3.216: "a word consisting solely of underscores, digits, and alphabetics … The first character of a name is not a digit").
- **상태는 셋이다.** `y=` 는 빈 값이 든 변수를 만들고, `unset z` 는 변수를 없앤다. 표준: "A parameter is set if it has an assigned value (null is a valid value)"(XCU 2.5). `"$y"` 와 `"$z"` 는 둘 다 빈 인자로 보이지만 `${y+set}` 은 `set`, `${z+set}` 은 빈 글이다 — 값만 꺼내 보아서는 같고, (3)절의 콜론 없는 꼴로 구분한다.
- 대입의 오른쪽은 나누지 않지만(02번 주제 (8)절) **빈칸은 낱말을 끝낸다.** `greeting=hello world` 는 "`greeting=hello` 를 환경에 넣고 `world` 를 실행하라"는 줄이다. 특수 내장 명령(`:` · `export` 류)도 함수도 아닌 명령 앞에 붙은 대입은 그 명령에만 건네지고 지금의 셸에는 남지 않아서(XCU 2.9.1.2: "shall not affect the current execution environment") 뒤에서 `greeting` 은 없는 변수였다. 값에 빈칸이 있으면 인용한다 — `greeting='hello world'`.

값을 못 바꾸게 묶는 `readonly` 는 표준에 있다. 묶인 변수에 대입했을 때 스크립트가 **계속 도는가**는 셸마다 달랐다.

```text
===== 소스: e1b-readonly.sh =====
# readonly — 값을 바꾸지 못한다
readonly limit=10
limit=20
echo "limit=20 -> $?  limit=$limit"
===== 명령: bash e1b-readonly.sh =====
e1b-readonly.sh: line 3: limit: readonly variable
limit=20 -> 1  limit=10
(exit 0)
```

표준은 이것을 변수 대입 오류(variable assignment error)라 부르고 대화형이 아닌 셸은 "shall exit" 라고 적는다(XCU 2.8.1 의 표). 같은 스크립트에 dash 는 `limit: is read only` 를 찍고 2 로, `bash --posix` 는 1 로 끝났다 — 둘 다 `echo` 줄에 닿지 않았다. bash 기본 모드만 종료 상태 1 을 남기고 다음 줄로 갔다.

### (2) `${name}` — 이름이 어디서 끝나는가

```text
===== 소스: e2-braces.sh =====
# 이름이 어디서 끝나는가
file=report
echo "1: $file_old.txt"
echo "2: ${file}_old.txt"
echo "3: $file.txt $file-old"
set -- a b c d e f g h i j
echo "4: $10 ${10}"
===== 명령: bash e2-braces.sh  (dash · bash --posix 도 같은 출력) =====
1: .txt
2: report_old.txt
3: report.txt report-old
4: a0 j
(exit 0)
```

- 중괄호 없는 `$name` 은 **이름이 될 수 있는 가장 긴 글자**까지를 이름으로 읽는다("the expansion shall use the longest valid name … whether or not the variable denoted by that name exists", XCU 2.6.2). `$file_old` 는 `file` 이 아니라 없는 변수 `file_old` 이고, 오류 없이 빈 글이 됐다.
- `.` · `-` · `/` 는 이름에 못 쓰는 글자라 거기서 이름이 끝난다(셋째 줄). 밑줄 · 숫자 · 영문자가 바로 이어질 때만 `${file}_old` 처럼 중괄호가 필요하다.
- 위치 매개변수는 두 자리부터 중괄호가 있어야 한다. `$10` 은 `$1` 뒤에 글자 `0` 이다(XCU 2.5.1).

### (3) ★ 기본값 네 꼴 — 콜론이 빈 값을 가른다

```text
===== 소스: e3-defaults.sh =====
# 기본값 네 꼴 — 콜론이 빈 값을 가른다
. ./args.sh
unset u; e=; v=val
args "${u:-D}" "${e:-D}" "${v:-D}"
args "${u-D}" "${e-D}" "${v-D}"
args "${u:+A}" "${e:+A}" "${v:+A}"
args "${u+A}" "${e+A}" "${v+A}"
args "${u:-D}" "$u"
args "${u:=D}" "$u"
: "${v:-$(echo 'word 가 실행됐다' >&2)}"
: "${e:-$(echo 'word 가 실행됐다' >&2)}"
echo "${need:?값을 넣어야 한다}"
echo "여기까지 왔다"
===== 명령: bash e3-defaults.sh =====
3: <D> <D> <val>
3: <D> <> <val>
3: <> <> <A>
3: <> <A> <A>
2: <D> <>
2: <D> <D>
word 가 실행됐다
e3-defaults.sh: line 12: need: 값을 넣어야 한다
(exit 1)
```

출력의 세 칸은 차례로 없는 변수 `u` · 빈 변수 `e` · 값이 든 `v` 다.

| 꼴 | 없음 | 빈 값 | 값 있음 | 하는 일 |
|---|---|---|---|---|
| `${x:-w}` | `w` | `w` | 값 | 기본값으로 **읽기만** 한다 |
| `${x-w}` | `w` | 빈 글 | 값 | 〃 — 빈 값은 "정한 값"으로 친다 |
| `${x:=w}` | `w` 를 넣고 `w` | `w` 를 넣고 `w` | 값 | 기본값을 **변수에 넣는다** |
| `${x:?w}` | 오류 · 끝남 | 오류 · 끝남 | 값 | 없으면 `w` 를 표준 오류에 찍고 셸이 끝난다 |
| `${x:+w}` | 빈 글 | 빈 글 | `w` | 값이 **있을 때만** `w` |

- **콜론이 있으면 "없음 또는 빈 값"을, 없으면 "없음"만 본다**(XCU 2.6.2: "use of the `<colon>` in the format shall result in a test for a parameter that is unset or null; omission of the `<colon>` shall result in a test for a parameter that is only unset"). 둘째 줄의 가운데 칸이 `<D>` 가 아니라 `<>` 인 까닭이다.
- `:-` 는 변수를 바꾸지 않는다. 다섯째 출력 줄에서 `${u:-D}` 뒤의 `$u` 는 여전히 비어 있고, 여섯째 줄의 `${u:=D}` 뒤에는 `D` 가 들어 있다. `:=` 는 변수에만 쓸 수 있고 `$1` 같은 위치 매개변수에는 쓰지 못한다.
- **`w` 는 필요할 때만 확장된다**("If word is not needed, it shall not be expanded"). `v` 에는 값이 있어서 `$(echo …)` 가 실행되지 않았고, 빈 `e` 에서만 한 번 실행됐다.
- `:?` 는 스크립트를 끝낸다. 마지막 `echo` 는 돌지 않았다. 종료 상태는 표준이 0 이 아닌 값이라고만 정해서 bash 는 1, dash 는 2 였다.
- 01번 주제의 `PATH="${X:+$X:}$PATH"` 는 `:+` 다 — `X` 에 값이 있을 때만 `값:` 을 붙여서, 빈 값일 때 PATH 맨 앞에 빈 항목이 생기지 않게 한다.

### (4) 길이와 앞뒤 떼기 — `${#x}` · `%` · `#`

```text
===== 소스: e4-strip.sh =====
# 길이와 앞뒤 떼기
p=/var/log/app/server.tar.gz
echo "1: ${#p}"
echo "2: ${p##*/}"
echo "3: ${p%/*}"
f=${p##*/}
echo "4: ${f%.*} | ${f%%.*} | ${f#*.} | ${f##*.}"
echo "5: ${f%.zip} | ${f%gz}"
g='a*b*c'
echo "6: ${g#a*} | ${g#"a*"}"
===== 명령: bash e4-strip.sh  (dash · bash --posix 도 같은 출력) =====
1: 26
2: server.tar.gz
3: /var/log/app
4: server.tar | server | tar.gz | gz
5: server.tar.gz | server.tar.
6: *b*c | b*c
(exit 0)
```

- `${x#패턴}` 은 **앞**에서, `${x%패턴}` 은 **뒤**에서 패턴에 맞는 부분을 뗀다. 글자를 한 번 쓰면 가장 짧게, 두 번 쓰면(`##` · `%%`) 가장 길게 맞춘다(XCU 2.6.2 의 Remove Smallest / Largest Prefix · Suffix Pattern).
- `${p##*/}` 는 마지막 `/` 까지를 떼어 파일 이름을, `${p%/*}` 는 마지막 `/` 부터를 떼어 폴더를 남긴다. 넷째 줄은 같은 `server.tar.gz` 에서 `%.*`(마지막 점부터) · `%%.*`(첫 점부터) · `#*.`(첫 점까지) · `##*.`(마지막 점까지)를 뗀 것이다.
- **패턴은 경로 이름 확장과 같은 표기법이지 정규식이 아니다**("pattern matching notation" · "rather than regular expression notation"). `*` 는 "아무 글자 0개 이상"이고 `.` 은 글자 점이다. 다만 파일 이름을 찾을 때와 달리 여기서는 `*` 가 `/` 에도 맞는다 — `${p##*/}` 의 `*` 가 `/var/log/app` 을 통째로 삼킨다.
- **맞지 않으면 값을 그대로 낸다.** 다섯째 줄의 `${f%.zip}` 은 오류가 아니라 원래 값이다. 맞는 자리도 정해져 있다 — `%` 는 값의 **끝**, `#` 은 **처음**에 붙은 것만 뗀다.
- 패턴 글자를 글자로 쓰려면 **중괄호 안에서** 인용한다. 여섯째 줄에서 `${g#a*}` 는 `a` 만 뗐고(가장 짧게 맞추면 `*` 가 0글자다), `${g#"a*"}` 는 글자 `a*` 를 뗐다. 전체를 큰따옴표로 싸는 것은 패턴을 인용하지 않는다.

`${#x}` 는 표준이 "length in characters" 라고 적은 글자 수다. 무엇을 한 글자로 세는가는 로캘과 셸에 달렸다. `k=한글` 에 `${#k}` 는 `LC_ALL=C` 의 bash 에서 6 이었고, 스크립트 안에서 `LC_ALL=C.UTF-8` 로 바꾼 뒤에는 2 였다. dash 는 두 번 다 6 이었다(`e4b-len.sh`). 6 은 바이트 수와 같다 — UTF-8 로 적은 한글 두 글자는 6바이트다(`printf 한글 | wc -c`).

### (5) bash 가 더한 꼴 — 부분 문자열 · 바꾸기 · 대소문자

```text
===== 소스: e5-bash-only.sh =====
# bash 가 더한 꼴 — 부분 문자열 · 바꾸기 · 대소문자
s=release-1.24.3
echo "1: ${s:8} | ${s:0:7} | ${s: -4}"
echo "2: ${s:-4}"
echo "3: ${s/./_} | ${s//./_} | ${s/#release/v} | ${s//[0-9]/N}"
echo "4: ${s^^} | ${s^}"
u=HELLO
echo "5: ${u,,}"
===== 명령: bash e5-bash-only.sh  (bash --posix 도 같은 출력) =====
1: 1.24.3 | release | 24.3
2: release-1.24.3
3: release-1_24.3 | release-1_24_3 | v-1.24.3 | release-N.NN.N
4: RELEASE-1.24.3 | Release-1.24.3
5: hello
(exit 0)
===== 명령: dash e5-bash-only.sh =====
e5-bash-only.sh: 3: Bad substitution
(exit 2)
```

- `${s:시작:길이}` 는 0 부터 센 자리에서 길이만큼을 낸다. 길이를 빼면 끝까지다.
- **뒤에서 세려면 콜론 뒤에 빈칸을 둔다.** `${s: -4}` 는 끝의 네 글자이고, 빈칸 없는 `${s:-4}` 는 (3)절의 기본값 꼴이라 값이 있는 `s` 를 그대로 냈다(둘째 줄). bash 매뉴얼: "a negative offset must be separated from the colon by at least one space to avoid being confused with the :- expansion".
- `${s/패턴/글}` 은 처음 맞은 한 곳을, `${s//패턴/글}` 은 전부를 바꾼다. `/#` 은 값의 처음에, `/%` 는 끝에 붙은 것만 바꾼다. 패턴은 여기서도 정규식이 아니다. 맞는 것 가운데 가장 긴 것을 바꾼다("the longest match of pattern against its value is replaced").
- `${s^^}` 는 전부 대문자로, `${s,,}` 는 전부 소문자로, `^` · `,` 하나는 첫 글자만 바꾼다.
- **이 셋은 표준에 없다.** POSIX 의 매개변수 확장은 (3) · (4)절의 꼴이 전부이고, dash 는 그 꼴이 든 첫 줄(3번 줄)에서 `Bad substitution` 을 찍고 끝났다. 그 앞줄의 명령은 이미 돈 뒤다 — 앞에 `echo` 한 줄을 더 둔 스크립트에서는 그 줄이 찍히고 나서 끝났다. 스크립트가 반쯤 돌고 멈춘다는 뜻이다. bash 를 `sh` 라는 이름으로 둔 곳에서는 돌기 때문에 내 PC에서는 드러나지 않을 수 있다. `#!/bin/sh` 에서 같은 일은 (4)절의 떼기를 겹쳐 쓰거나 `cut` · `sed` · `tr` 로 하고, bash 의 꼴을 쓰려면 첫 줄을 `#!/bin/bash` 로 밝힌다(10번 주제).

### (6) ★ 배열(bash) — 값 하나에 낱말 하나

```text
===== 소스: e6-array.sh =====
# 배열 — 값 하나에 낱말 하나
. ./args.sh
files=('my report.txt' b.txt '')
args "${files[@]}"
args ${files[@]}
args "${files[*]}"
args "$files" "${files[1]}"
echo "원소 ${#files[@]} 개, 0번의 길이 ${#files[0]}"
files+=('c d.txt')
args "${files[@]}"
opt=(-m 'first commit')
args "${opt[@]}"
empty=()
args "${empty[@]}"
===== 명령: bash e6-array.sh  (bash --posix 도 같은 출력) =====
3: <my report.txt> <b.txt> <>
3: <my> <report.txt> <b.txt>
1: <my report.txt b.txt >
2: <my report.txt> <b.txt>
원소 3 개, 0번의 길이 13
4: <my report.txt> <b.txt> <> <c d.txt>
2: <-m> <first commit>
0:
(exit 0)
```

- `이름=(값 값 …)` 이 배열을 만든다. 괄호 안은 보통의 낱말처럼 읽혀서, 인용한 `'my report.txt'` 는 원소 하나다.
- **`"${files[@]}"` 는 원소 하나를 낱말 하나로 낸다.** 빈칸이 든 원소도 빈 원소도 그대로 셋이다(첫 줄). `"$@"` 와 같은 규칙이다(02번 주제 (7)절). bash 매뉴얼: "`${name[@]}` expands each element of name to a separate word".
- 인용을 빼면 보통의 확장처럼 다시 나뉘고 빈 원소가 사라진다(둘째 줄). `"${files[*]}"` 는 전부를 `IFS` 의 첫 글자로 이은 한 낱말이다(셋째 줄).
- **번호 없이 쓰면 0번 원소다.** `"$files"` 는 `my report.txt` 하나였다("Referencing an array variable without a subscript is equivalent to referencing the array with a subscript of 0").
- 원소를 꺼낼 때 중괄호는 빼지 못한다. `$files[1]` 은 `$files` 뒤에 글자 `[1]` 이다(`v-pitfalls.sh` 에서 `my report.txt[1]` 이 찍혔다).
- `${#files[@]}` 는 원소의 수, `${#files[0]}` 은 0번 원소의 길이다. `+=( … )` 는 뒤에 붙인다.
- **02번 주제 (6)절의 문제가 여기서 풀린다.** 문자열 `opt="-m 'first commit'"` 는 인자 셋으로 깨졌지만 배열 `opt=(-m 'first commit')` 는 `"${opt[@]}"` 로 인자 둘을 그대로 넘긴다. 따옴표는 배열을 **만드는 줄**에서 셸이 한 번 읽었고, 값에는 들어 있지 않다.
- 빈 배열의 `"${empty[@]}"` 는 빈 인자 하나가 아니라 인자 0개다(마지막 줄).

### (7) 배열의 구멍과 연관 배열 — 번호는 자리가 아니다

```text
===== 소스: e7-sparse-assoc.sh =====
# 구멍 난 배열과 연관 배열
. ./args.sh
arr=(x y z)
unset 'arr[1]'
arr[10]=w
echo "원소 ${#arr[@]} 개, 번호: ${!arr[@]}"
args "${arr[@]}"
for i in "${!arr[@]}"; do printf '%s=%s ' "$i" "${arr[$i]}"; done; echo
declare -A port
port[http]=80; port[https]=443
echo "${port[https]} / ${#port[@]} 개"
for k in "${!port[@]}"; do echo "$k -> ${port[$k]}"; done | sort
m[http]=80; m[https]=443
echo "declare -A 없이: ${#m[@]} 개, 번호: ${!m[@]}, 값: ${m[0]}"
===== 명령: bash e7-sparse-assoc.sh  (bash --posix 도 같은 출력) =====
원소 3 개, 번호: 0 2 10
3: <x> <z> <w>
0=x 2=z 10=w 
443 / 2 개
http -> 80
https -> 443
declare -A 없이: 1 개, 번호: 0, 값: 443
(exit 0)
```

- **번호는 이어져 있지 않아도 된다**("nor any requirement that members be indexed or assigned contiguously"). 1번을 지우고 10번에 넣은 뒤 원소는 **셋**이고 번호는 `0 2 10` 이다. 지운 뒤에 뒤의 원소가 당겨지지 않는다.
- 그래서 `0` 부터 `${#arr[@]} - 1` 까지 세는 반복은 구멍 난 배열에서 틀린다 — 1번은 없고 10번은 닿지 않는다. 번호가 필요하면 `"${!arr[@]}"`(있는 번호들)로 돌고, 값만 필요하면 `"${arr[@]}"` 로 돈다.
- **연관 배열은 `declare -A` 로 먼저 밝혀야 한다**("Associative arrays are created using declare -A name" — `local` 과 `readonly` 도 `-A` 를 받는다). 열쇠는 비어 있지 않은 문자열이고(빈 글을 열쇠로 주면 5.2.21 은 `bad array subscript` 오류를 냈다) `"${!port[@]}"` 가 열쇠들을 낸다. 매뉴얼에 열쇠가 나오는 차례를 정한 문장이 없어서 출력은 `sort` 를 거쳤다.
- 밝히지 않은 `m[http]=80` 은 오류 없이 **번호 배열**이 된다. 번호 배열의 첨자는 산술식으로 읽히고("The subscript is treated as an arithmetic expression"), 산술식에서 없는 변수 `http` · `https` 는 0 이다. 두 대입이 모두 0번에 들어가 원소는 하나, 값은 나중 것 `443` 이었다.

### (8) 배열이 없는 `sh` — 위치 매개변수가 하나뿐인 목록

```text
===== 소스: e8-sh-list.sh =====
# 배열이 없는 sh — 위치 매개변수가 하나뿐인 목록
. ./args.sh
set -- 'my report.txt' b.txt
set -- "$@" 'c d.txt'
echo "$# 개"
args "$@"
for f do printf '[%s] ' "$f"; done; echo
shift
args "$@"
set --
args "$@"
===== 명령: dash e8-sh-list.sh  (bash · bash --posix 도 같은 출력) =====
3 개
3: <my report.txt> <b.txt> <c d.txt>
[my report.txt] [b.txt] [c d.txt] 
2: <b.txt> <c d.txt>
0:
(exit 0)
```

- POSIX 의 셸에는 배열이 없다. 표준은 배열을 "Shells that support array assignment as an extension" 이라고 확장으로만 말한다(XCU 2.15 `export` 의 APPLICATION USAGE). dash 에 `a=(1 2 3)` 을 주면 그 줄에서 `Syntax error: "(" unexpected` 로 끝났다(종료 상태 2 · `e8b-dash-array.sh`).
- 낱말 하나에 값 하나를 지키는 목록은 `sh` 에 **하나** 있다 — 위치 매개변수다. `set -- 값 …` 으로 통째로 바꾸고, `set -- "$@" 새값` 으로 뒤에 붙이고, `shift` 로 앞에서 뺀다. `for f do … done`(`in` 없는 꼴)은 `"$@"` 를 돈다.
- 한계는 그것이 하나뿐이라는 것이다. `set --` 은 스크립트가 받은 인자를 덮어쓴다. 함수 안에서는 그 함수의 위치 매개변수가 따로 놓이므로(XCU 2.5.1: "temporarily replaced when a shell function is invoked") 함수 하나가 목록 하나를 가질 수 있다 — 06번 주제.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `name=값` · `name=` · `unset name` | 넣기 · 빈 값 넣기 · 없애기 | POSIX |
| `readonly name=값` | 바꾸지도 없애지도 못하게 묶는다 | POSIX |
| `${name}` · `${10}` | 이름 · 번호의 끝을 밝혀 꺼낸다 | POSIX |
| `${x:-w}` · `${x:=w}` · `${x:?w}` · `${x:+w}` | 기본값 읽기 · 넣기 · 없으면 끝내기 · 있을 때만 | POSIX(콜론 없는 꼴도) |
| `${#x}` | 값의 길이 | POSIX |
| `${x#p}` · `${x##p}` · `${x%p}` · `${x%%p}` | 앞 · 뒤에서 패턴 떼기(짧게 · 길게) | POSIX |
| `${x:o:n}` · `${x/p/s}` · `${x//p/s}` · `${x^^}` · `${x,,}` | 부분 문자열 · 바꾸기 · 대소문자 | bash |
| `a=(…)` · `a+=(…)` · `a[i]=값` | 배열 만들기 · 붙이기 · 원소 넣기 | bash |
| `"${a[@]}"` · `${#a[@]}` · `"${!a[@]}"` | 원소마다 낱말 하나 · 원소 수 · 번호(열쇠)들 | bash |
| `declare -A m` · `m[열쇠]=값` | 연관 배열 | bash |
| `set -- 값 …` · `"$@"` · `shift` | 위치 매개변수를 목록으로 | POSIX |

## 어디서 틀리나

### 1. ★ `${x:-w}` 가 "0 이면 기본값"이라고 읽는다

- 콜론이 보는 것은 없음과 **빈 값**뿐이다. `port=0` 일 때 `${port:-8080}` 은 `0` 이었다(`v-pitfalls.sh`). 0 · `false` · 빈칸 한 글자는 모두 값이다.
- 거꾸로, 사용자가 일부러 비워 둔 값(`PREFIX=`)을 존중해야 하면 콜론 없는 `${PREFIX-/usr/local}` 을 쓴다.

### 2. ★ 여러 값을 문자열 하나에 담았다가 나눠 쓴다

- `files="my report.txt b.txt"` 를 `$files` 로 꺼내면 빈칸에서 셋으로 잘린다. 값 속에 따옴표를 넣어도 묶이지 않는다(02번 주제 (6)절).
- 문자열을 배열로 바꾸는 `words=($line)` 도 같은 확장이다. `line='TODO * done'` 은 폴더의 파일 둘이 끼어 원소 넷 `<TODO> <a.txt> <b.txt> <done>` 이 됐다 — 나누기 뒤에 경로 이름 확장이 돌았다.
- 고치는 법 — 처음부터 배열로 만들고 `"${files[@]}"` 로 꺼낸다. `sh` 에서는 `set --` 과 `"$@"`.

### 3. 배열을 인용 없이 돌거나, 번호 없이 베낀다

- `for f in ${files[@]}` 는 원소 둘(`my report.txt` · `b.txt`)에 **세 번** 돌았다. 인용이 없으면 배열을 쓴 보람이 없다.
- `copy=$files` 는 0번 원소 하나만 옮겼다. 베끼는 꼴은 `copy=("${files[@]}")` 다.
- `files+=x` 는 원소를 붙이지 않고 0번 원소의 **글 뒤에** `x` 를 이었다(`my report.txtx`). 붙이는 꼴은 괄호가 있는 `files+=(x)` 다.

### 4. 중괄호를 빼서 다른 변수를 읽는다

- (2)절 그대로다. `"$dir_backup"` 은 `dir` 이 아니라 `dir_backup` 이고, 없는 변수는 오류 없이 빈 글이 된다. `rm -rf "$dir_backup/"` 가 `rm -rf "/"` 로 바뀌는 꼴이다.
- 고치는 법 — 이름 뒤에 밑줄 · 숫자 · 영문자가 오면 `${dir}_backup`. 값이 꼭 있어야 하는 자리에는 `"${dir:?}/"` 로 없을 때 끝나게 한다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 빈 값도 "있는" 값이고, 없애는 것은 `unset` 뿐이다 | **POSIX 보장** | XCU 2.5 |
| 콜론은 없음 또는 빈 값을, 콜론 없는 꼴은 없음만 본다 | **POSIX 보장** | XCU 2.6.2 |
| `#` · `%` 의 패턴은 정규식이 아니라 셸의 패턴 표기법이다 | **POSIX 보장** | XCU 2.6.2 · 2.14 |
| `:?` 가 스크립트를 끝낸다 | **POSIX 보장** — 종료 상태의 수는 구현(bash 1 · dash 2) | XCU 2.6.2 · (3)절 실측 |
| `readonly` 변수에 대입하면 대화형이 아닌 셸이 끝난다 | **POSIX 보장** — bash 기본 모드는 계속 돈다 | XCU 2.8.1 · (1)절 실측 |
| `${x:o:n}` · `${x/p/s}` · `${x^^}` | **구현(bash)** — dash 는 `Bad substitution` | bash(1) Parameter Expansion · (5)절 실측 |
| 배열 · 연관 배열 | **구현(bash)** — dash 는 문법 오류 | bash(1) Arrays · (8)절 실측 |
| `${#k}` 가 한글 두 글자에 6 이다 | **이 PC의 관찰**(`LC_ALL=C` 의 bash · dash) | (4)절 실측 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 환경 변수가 없을 때의 기본값 | `"${PORT:-8080}"` | 변수를 바꾸지 않고 읽기만 한다 |
| 꼭 있어야 하는 값 | `"${TOKEN:?TOKEN 이 필요하다}"` | 없으면 그 자리에서 끝난다 |
| 파일 이름 · 확장자 떼기 | `${p##*/}` · `${f%.*}` | 외부 명령 없이 `sh` 에서 돈다 |
| 빈칸이 든 인자 여러 개 | bash 의 배열 + `"${a[@]}"` | 원소 하나가 낱말 하나로 간다 |
| `#!/bin/sh` 에서의 목록 | `set --` · `"$@"` | 배열은 표준에 없다 |

## 핵심 문장

- 변수의 상태는 **없음 · 빈 값 · 값 있음** 셋이고, `${x:-w}` 의 콜론은 앞의 둘을 묶어 본다. 콜론을 빼면 "없음"만 본다.
- `${…}` 는 꺼내면서 고쳐 읽는다. 기본값 · 떼기 꼴 가운데 변수를 바꾸는 것은 `:=` (와 콜론 없는 `=`)뿐이다.
- `#` 은 앞, `%` 는 뒤에서 뗀다. 한 번은 짧게 두 번은 길게, 패턴은 정규식이 아니다.
- 기본값 · 길이 · 떼기까지가 POSIX 이고, 부분 문자열 · 바꾸기 · 대소문자 · 배열은 bash 다.
- `"${arr[@]}"` 는 원소 하나를 낱말 하나로 낸다. 인용을 빼거나 번호를 빼면(`$arr`) 그 보장이 사라지고, 원소를 지우면 번호에 구멍이 남는다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 05번)
- [`../02-quoting-and-expansion-order`](../02-quoting-and-expansion-order/2-summary.md) — 꺼낸 값이 나뉘는 규칙 · `"$@"` · 값 속의 따옴표가 글자로 남는 까닭
- [`../01-command-lookup-path-and-builtins`](../01-command-lookup-path-and-builtins/2-summary.md) — `${X:+$X:}` 를 쓴 PATH 의 빈 항목
- POSIX.1-2024 XCU [2.5 Parameters and Variables · 2.5.1 Positional Parameters · 2.6.2 Parameter Expansion · 2.8.1 Consequences of Shell Errors · 2.9.1.2 Variable Assignments · 2.15 의 `export` · `readonly` · `unset`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)
- POSIX.1-2024 XBD [3.216 Name](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) — 이름에 쓸 수 있는 글자
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 3.5.3 Shell Parameter Expansion · 6.7 Arrays · Bash POSIX Mode(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)

## 용어 풀이

- **없음(unset)과 빈 값(null)** — 변수가 아예 없는 상태와, 있지만 길이 0인 글이 든 상태.
- **번호 배열(indexed array)** — 0 이상의 정수로 원소를 가리키는 bash 의 배열.
- **연관 배열(associative array)** — 문자열 열쇠로 원소를 가리키는 bash 의 배열. `declare -A` 로 만든다.
- **첨자(subscript)** — `arr[…]` 의 대괄호 안. 번호 배열에서는 산술식으로 읽힌다.

## 더 들어가면

- 줄을 배열로 읽는 `mapfile -t lines` 는 한 줄을 원소 하나로 넣는다. `'a b'` · 빈 줄 · `c` 세 줄이 원소 셋 `<a b> <> <c>` 이 됐다. `"${arr[@]:1}"` 은 1번부터의 원소를, `"${@:2:2}"` 는 둘째부터 인자 둘을 낸다(`v-more.sh`).
- `${!name}` 은 `name` 의 값을 이름으로 삼아 한 번 더 꺼낸다(간접 확장). `${v@Q}` 는 값을 다시 입력으로 쓸 수 있게 인용한 글로 낸다 — `it's a b` 가 `'it'\''s a b'` 로 나왔다. 둘 다 bash 의 것이다.
- 배열은 자식 프로세스로 넘어가지 않는다. `export arr` 뒤의 `bash -c` 에서 `arr` 은 없는 변수였다. `man bash` 의 BUGS 절: "Array variables may not (yet) be exported."
- 대입은 계산하지 않는다. `n=5; m=$n+1` 의 값은 글자 `5+1` 이고 계산은 `$((n + 1))` 이 한다. `x=5; x+=1` 도 글을 이어 `51` 이고, `declare -i` 로 정수 속성을 준 변수에서는 `6` 이었다(`v-more.sh`). `+=` 도 `declare` 도 bash 의 것이다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.5 · 2.5.1 · 2.6.2 · 2.8.1 · 2.9.1.2 · 2.15(`export` · `readonly` · `unset`), XBD 3.216. bash 는 이 PC의 `man bash`(GNU Bash 5.2 · 2022 September 19)와 웹의 Bash Reference Manual(Edition 5.3), dash 는 이 PC의 `man dash`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`e4b` · `e8b` · `v-pitfalls` · `v-more`)도 같은 날 돌렸다. 배열과 bash 의 꼴을 쓴 것은 dash 에서 오류로 끝나는 것까지 확인했다.\
**판** — 셸마다 다르다고 적은 자리(`readonly` 대입 뒤의 진행 · `:?` 의 종료 상태 · `${#x}` · bash 의 꼴)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. 다른 판에서는 다시 확인한다.
