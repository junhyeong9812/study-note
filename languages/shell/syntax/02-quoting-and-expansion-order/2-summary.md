# shell/syntax/02 — 인용과 확장의 차례 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

01번 주제는 명령 줄이 이미 낱말로 나뉘어 있다고 두고 첫 낱말(명령 이름)만 보았다([01](../01-command-lookup-path-and-builtins/2-summary.md)).
이 주제는 그 앞 단계다 — 내가 친 글자가 **어떤 차례로 바뀌어 몇 개의 낱말이 되는가**를 본다.
여기서 만들어진 낱말 가운데 첫째가 01번의 명령 이름이 되고, 나머지가 인자가 된다.
변수 값을 고쳐 꺼내는 `${var:-기본}` 꼴과 배열은 05번 주제로, 명령이 남기는 종료 상태는 03번 주제로 넘어간다([목록](../README.md)).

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
| 확장의 차례 · 낱말 나누기까지의 낱말 수 | 같은 셸 · 같은 값 · 같은 `IFS` 면 달라지지 않음 | 셸의 규칙이다 |
| `*.txt` 가 바뀐 결과 | **폴더의 파일에 따라 다르다** | 경로 이름 확장은 지금 있는 파일 이름에 맞춘다 |
| 맞은 파일 이름의 차례 | 로캘에 따라 다르다 | 표준은 그 로캘의 정렬 차례로 늘어놓게 한다 |
| `{1..3}` · `$'…'` 이 되는가 | **셸마다 다르다** | (1) · (2)절 |

「이 판」 뒤의 출력은 `LC_ALL=C` 로 돌렸고, 스크립트는 빈 폴더 `w/` 를 새로 만든 뒤 시작한다.
`args` 는 받은 인자의 수와 인자 하나하나를 `<>` 로 싸서 찍는 함수다. `<수>: <…>` 꼴의 출력 줄은 모두 이 함수가 찍은 것이다.

```text
===== 소스: args.sh =====
args() { printf '%d:' "$#"; for a in "$@"; do printf ' <%s>' "$a"; done; echo; }
```

## 한눈에 — 쉽게 말하면

**셸은 내가 친 줄을 그대로 넘기지 않는다 — 낱말마다 정해진 차례로 한 번씩 고쳐 쓴 뒤에 넘기고, 인용은 "여기는 고치지 마라"는 표시다.**

| 비유 | 실체 |
|---|---|
| 원고를 받아 고쳐 쓰는 편집자 | 셸 — 낱말을 확장한 뒤에 명령을 실행한다 |
| 편집자가 원고를 보는 정해진 차례 | 확장의 차례 — 중괄호 → 물결표 · 변수 · 명령 치환 · 산술 → 낱말 나누기 → 경로 이름 확장 → 인용 지우기 |
| "이 글자는 그대로" 라고 친 밑줄 | 인용 — 백슬래시 · 작은따옴표 · 큰따옴표 |
| 한 번 본 단계로는 돌아가지 않는다 | 확장의 결과에 든 `$` · `~` · 따옴표는 글자로 남는다 |
| 끼워 넣은 글에 빈칸이 있으면 거기서 자른다 | 낱말 나누기 — 인용하지 않은 확장의 결과만 나눈다 |

```text
  친 낱말 ─▶ ① 중괄호 확장(bash)        a{1,2}  → a1 a2
            ─▶ ② 물결표 · 변수 · 명령 치환 · 산술   (왼쪽에서 오른쪽으로 한 번)
            ─▶ ③ 낱말 나누기             인용 없는 ②의 결과만, IFS 의 글자에서
            ─▶ ④ 경로 이름 확장          * ? [ 를 지금 있는 파일 이름으로
            ─▶ ⑤ 인용 지우기             처음부터 있던 \ ' " 만
            ─▶ 명령 이름과 인자
```

> **확장(expansion)** — 셸이 낱말 안의 표시(`$var` · `$(cmd)` · `*` · `~`)를 그것이 뜻하는 글자로 바꾸는 일.\
> 예: `echo $HOME` 에서 `echo` 가 받는 인자는 `$HOME` 이 아니라 `/home/user` 다.

> **인용(quoting)** — 글자가 셸에게 갖는 특별한 뜻을 없애는 표시.\
> 예: `'$HOME'` 은 글자 다섯 개 `$HOME` 그대로다.

## 이 주제가 답하려는 질문

1. `$f` 와 `"$f"` 는 왜 인자의 수가 다른가 — 셸은 **무엇을** 나누고 무엇을 나누지 않는가.
2. 변수에 든 `*` 는 파일 이름으로 바뀌는데 변수에 든 `~` · `$x` · 따옴표는 왜 글자로 남는가.
3. 빈 변수는 왜 인자 하나가 아니라 **인자 0개**가 되는가.

## 동작 방식

### (1) 인용 세 가지 — 백슬래시 · 작은따옴표 · 큰따옴표

```text
===== 소스: e1-quotes.sh =====
# 같은 글자 $HOME 과 *.txt 를 네 가지로
. ./args.sh
HOME=/home/user; cd w; touch a.txt b.txt
args $HOME *.txt
args \$HOME \*.txt
args '$HOME' '*.txt'
args "$HOME" "*.txt"
args "a\$b" "a\qb" 'a\$b'
args 'it'\''s' "it's"
===== 명령: bash e1-quotes.sh  (dash · bash --posix 도 같은 출력) =====
3: </home/user> <a.txt> <b.txt>
2: <$HOME> <*.txt>
2: <$HOME> <*.txt>
2: </home/user> <*.txt>
3: <a$b> <a\qb> <a\$b>
2: <it's> <it's>
(exit 0)
```

- **백슬래시**는 바로 다음 글자 하나를 그대로 둔다(POSIX XCU 2.2.1: "shall preserve the literal value of the following character"). 예외는 줄바꿈이다 — 줄 끝의 백슬래시는 줄바꿈과 함께 지워져 다음 줄과 이어진다.
- **작은따옴표**는 안의 모든 글자를 그대로 둔다. 예외가 없어서 작은따옴표 자신도 넣을 수 없다("A single-quote cannot occur within single-quotes", 2.2.2). 그래서 마지막 줄의 `'it'\''s'` 는 따옴표를 닫고 → `\'` 한 글자 → 다시 여는 세 조각이다.
- **큰따옴표**는 `$` · 백틱 · 백슬래시 셋만 빼고 그대로 둔다(2.2.3). 넷째 줄에서 `"$HOME"` 은 값으로 바뀌었고 `"*.txt"` 는 글자로 남았다 — 큰따옴표는 **변수는 바꾸게 두고 나누기와 경로 이름 확장만 막는다.**
- 큰따옴표 안의 백슬래시는 `$` · 백틱 · `\` · 줄바꿈 앞에서, 그리고 큰따옴표 앞에서만 인용이다(2.2.3 · bash(1) QUOTING). 다섯째 줄의 `"a\qb"` 에 백슬래시가 그대로 남은 까닭이다.
- 인용은 낱말을 자르지 않는다. `'it'\''s'` 처럼 붙여 쓴 조각은 한 낱말이다.

네 번째 꼴 `$'…'` 은 `\t` · `\n` 같은 표기를 그 글자로 바꾼다. POSIX.1-2024 는 이것을 네 번째 인용으로 적는다("the escape character, single-quotes, double-quotes, and dollar-single-quotes", 2.2). 앞 판(Issue 7 · 2018)의 같은 문장에는 셋만 있다.

```text
===== 소스: e1b-dollar-quote.sh =====
# $'...' — 백슬래시 표기를 글자로
. ./args.sh
args $'a\tb' 'a\tb' "a\tb"
===== 명령: bash e1b-dollar-quote.sh =====
3: <a	b> <a\tb> <a\tb>
(exit 0)
===== 명령: dash e1b-dollar-quote.sh =====
3: <$a\tb> <a\tb> <a\tb>
(exit 0)
```

bash 는 탭 글자를 넣었고, 이 PC의 dash 0.5.12 는 `$` 를 글자로 두고 뒤를 보통의 작은따옴표로 읽었다. `#!/bin/sh` 스크립트에서는 이 꼴에 기대지 않는다.

### (2) ★ 확장의 차례 — 한 낱말에 정해진 차례로 한 번씩

```text
===== 소스: e2-order.sh =====
# 확장은 정해진 차례로 한 번씩
. ./args.sh
HOME=/home/user; cd w; touch a.txt b.txt
n=3
args {1..3}
args {1..$n}
p='~/data'
args ~/data $p "~/data"
inner='$HOME'
args $inner
q='*.txt'
args $q "$q"
===== 명령: bash e2-order.sh =====
3: <1> <2> <3>
1: <{1..3}>
3: </home/user/data> <~/data> <~/data>
1: <$HOME>
3: <a.txt> <b.txt> <*.txt>
(exit 0)
```

- **`{1..$n}` 은 안 된다.** bash 는 중괄호 확장을 맨 먼저 한다. 그때 `$n` 은 아직 글자 `$n` 이라 숫자 범위가 아니고, 뒤에 `$n` 이 3 으로 바뀌어도 중괄호 단계는 이미 지나갔다.
- **변수에 든 `~` 는 안 바뀐다.** 물결표 확장은 변수 확장과 같은 단계에서 **친 낱말의 맨 앞**에 있는 인용 없는 `~` 에만 한다(XCU 2.6.1). `$p` 의 값에서 나온 `~` 는 그 조건에 들지 않는다. `"~/data"` 는 인용이라 역시 안 바뀐다.
- **변수에 든 `$HOME` 은 다시 확장되지 않는다.** 표준은 명령 치환에 대해 "The results of command substitution shall not be processed for further tilde expansion, parameter expansion, command substitution, or arithmetic expansion" 이라고 적는다(2.6.3). 변수의 값도 이 PC의 세 셸에서 같았다.
- **변수에 든 `*.txt` 는 바뀐다.** 경로 이름 확장은 변수 확장보다 **뒤**에 오는 단계라서 그 결과를 본다. 큰따옴표로 싸면 막힌다(마지막 줄의 셋째 인자).

표준의 차례는 넷이다(XCU 2.6): ① 물결표 · 매개변수 · 명령 치환 · 산술을 "beginning to end" 로 → ② 낱말 나누기(field splitting) → ③ 경로 이름 확장(pathname expansion) → ④ 인용 지우기(quote removal — "shall always be performed last").
bash 는 그 앞에 중괄호 확장을 두고 일곱 가지를 센다 — "There are seven kinds of expansion performed: brace expansion, tilde expansion, parameter and variable expansion, command substitution, arithmetic expansion, word splitting, and pathname expansion"(bash(1) EXPANSION). 인용 지우기는 그 일곱 뒤에 한다.

같은 스크립트를 dash 로 돌리면 첫 줄만 다르다 — `1: <{1..3}>`. 중괄호 확장은 표준이 요구하지 않는다. POSIX.1-2024 는 그런 낱말이 "may be subject to an additional implementation-defined form of expansion" 이라고만 적고, 한다면 "before all the other word expansions" 에 하라고 한다(2.6).

### (3) ★ 낱말 나누기 — 인용하지 않은 확장의 결과만 나눈다

```text
===== 소스: e3-split.sh =====
# 낱말 나누기 — 인용 없는 확장의 결과만
. ./args.sh
f='my report.txt'
args $f
args "$f"
args pre$f'x y'
e=''
args $e
args "$e"
args a $e b
args a "$e" b
s='  a   b  '
args $s
===== 명령: bash e3-split.sh  (dash · bash --posix 도 같은 출력) =====
2: <my> <report.txt>
1: <my report.txt>
2: <premy> <report.txtx y>
0:
1: <>
2: <a> <b>
3: <a> <> <b>
2: <a> <b>
(exit 0)
```

- `$f` 는 인자 **둘**이 됐다. 값 `my report.txt` 의 빈칸에서 잘렸다. `"$f"` 는 하나다.
- 나누는 것은 **인용하지 않은 확장의 결과뿐**이다. 셋째 줄에서 내가 직접 친 `'x y'` 의 빈칸은 잘리지 않았고, `$f` 에서 나온 빈칸만 잘렸다. 표준: "the shell shall scan each field containing results of expansions and substitutions that did not occur in double-quotes for field splitting"(2.6.5).
- **낱말에 빈 값밖에 없으면 인자 0개다.** `$e` 는 빈 인자가 아니라 **없는 것**이 됐고(`0:`), `a $e b` 는 인자 둘이다. 표준: "the result shall be zero fields (rather than an empty field)". `"$e"` 는 빈 인자 하나로 남는다. `x$e` 처럼 다른 글자가 붙은 낱말은 `x` 로 남는다.
- 앞뒤와 가운데의 빈칸 여러 개는 하나처럼 다뤄진다(마지막 줄 — 인자 둘).

명령 치환의 결과도 같은 규칙으로 나뉜다. `args $(printf 'a b\nc\n')` 는 인자 셋 `<a> <b> <c>` 이었고, 큰따옴표로 싸면 줄바꿈이 든 인자 하나였다(`e8-cmdsub.sh`). `echo $(cmd)` 가 여러 줄을 한 줄로 찍는 까닭이다.

### (4) `IFS` — 무엇에서 나눌지를 정하는 변수

```text
===== 소스: e3b-ifs.sh =====
# IFS 를 바꾸면
. ./args.sh
line='root:x::0'
args $line
IFS=:
args $line
sp='a b'
args $sp
IFS=
t='a b:c'
args $t
unset IFS
args $t
===== 명령: bash e3b-ifs.sh  (dash · bash --posix 도 같은 출력) =====
1: <root:x::0>
4: <root> <x> <> <0>
1: <a b>
1: <a b:c>
2: <a> <b:c>
(exit 0)
```

- 낱말 나누기는 `IFS` 변수에 든 글자에서 자른다. 셸은 시작할 때 `IFS` 를 빈칸 · 탭 · 줄바꿈으로 둔다("The shell shall set IFS to `<space><tab><newline>` when it is invoked", XCU 2.5.3).
- `IFS=:` 로 바꾸자 `root:x::0` 이 넷으로 잘렸고 **빈칸은 더 자르지 않았다**(`a b` 가 하나).
- 빈칸 · 탭 · 줄바꿈이 아닌 구분 글자는 하나하나가 낱말을 끝낸다. 그래서 `::` 사이에 **빈 인자**가 하나 생겼다. 빈칸류가 여러 개 이어져도 하나로 치는 것과 다르다.
- `IFS=` (빈 값)이면 나누기를 하지 않는다("If the IFS variable is set and has an empty string as its value, no field splitting shall occur", 2.6.5).
- `unset IFS` 는 빈 값과 다르다. 기본 셋(빈칸 · 탭 · 줄바꿈)으로 나눈다.

### (5) 경로 이름 확장 — 나눈 뒤에 하고, 맞는 것이 없으면 글자로 남는다

```text
===== 소스: e4-glob.sh =====
# 경로 이름 확장 — 나눈 뒤에, 맞는 것이 없으면 그대로
. ./args.sh
cd w
touch a.txt 'b c.txt' .hidden.txt
args *.txt
args *.log
m='TODO: * 표는 곱셈'
args $m
args "$m"
for f in *.log; do echo "돌았다: $f"; done
set -f
args *.txt
===== 명령: bash e4-glob.sh  (dash · bash --posix 도 같은 출력) =====
2: <a.txt> <b c.txt>
1: <*.log>
5: <TODO:> <a.txt> <b c.txt> <표는> <곱셈>
1: <TODO: * 표는 곱셈>
돌았다: *.log
1: <*.txt>
(exit 0)
```

- `*.txt` 는 둘로 바뀌었다. `b c.txt` 는 이름에 빈칸이 있어도 인자 **하나**다 — 경로 이름 확장은 나누기 **뒤**에 하므로 그 결과는 다시 나뉘지 않는다.
- `.hidden.txt` 는 빠졌다. 이름 맨 앞의 점은 패턴에 점을 직접 적어야 맞는다(XCU 2.14.3).
- **맞는 파일이 없으면 패턴이 글자 그대로 남는다.** `*.log` 는 인자 `*.log` 한 개가 됐다. 표준: "If the pattern does not match any existing filenames or pathnames, the pattern string shall be left unchanged"(2.14.3). 그래서 `for f in *.log` 는 파일이 없어도 **한 번 돈다**.
- 인용 없는 `$m` 은 값 속의 `*` 가 파일 이름 둘로 바뀌어 인자 다섯이 됐다. 값을 나눈 조각 하나가 `*` 였기 때문이다.
- `set -f` 는 경로 이름 확장을 끈다(2.6: "unless set -f is in effect").

bash 는 맞는 것이 없을 때의 동작을 바꾸는 선택을 둔다. `shopt -s nullglob` 뒤에 `args *.log` 는 `0:` 이었고 `for` 는 한 번도 돌지 않았다. `shopt -s failglob` 뒤에는 `no match: *.log` 오류와 함께 명령이 실행되지 않고 종료 상태 1 이었다(`e10-nullglob.sh` · bash(1) Pathname Expansion). dash 에는 `shopt` 가 없다.

### (6) 인용 지우기 — 값 속의 따옴표는 글자다

```text
===== 소스: e5-quote-removal.sh =====
# 값 속의 따옴표는 글자다
. ./args.sh
opt="-m 'first commit'"
args $opt
args "$opt"
args -m 'first commit'
===== 명령: bash e5-quote-removal.sh  (dash · bash --posix 도 같은 출력) =====
3: <-m> <'first> <commit'>
1: <-m 'first commit'>
2: <-m> <first commit>
(exit 0)
```

- 셋째 줄처럼 직접 치면 인자가 둘이고 따옴표는 사라진다. 같은 글자를 변수에 넣어 `$opt` 로 꺼내면 인자가 **셋**이고 따옴표가 글자로 남는다.
- 마지막 단계가 지우는 것은 **처음 친 낱말에 있던** 인용 글자뿐이다. 표준: "The … quote characters (`<backslash>`, single-quote, and double-quote) that were present in the original word shall be removed"(2.6.7). bash 매뉴얼은 "that did not result from one of the above expansions" 라고 적는다.
- 인용은 셸이 줄을 읽을 때 한 번 알아본다. 확장의 결과에 든 따옴표는 그 뒤에 생긴 글자라서 낱말을 묶지 못한다.
- 그래서 빈칸이 든 인자를 따옴표로 묶어 문자열 변수에 담아 넘길 수 없다(빈칸 없는 인자뿐인 `ls -l` 은 나누기만으로 맞게 갈린다). 길은 직접 적기, 위치 매개변수(`set --` 와 `"$@"` — (7)절), bash 의 배열(05번 주제)이다. 이 사고의 실제 사례는 [`issue/shell/quoting-expansion-layers`](../../../../issue/shell/quoting-expansion-layers/2-summary.md)의 변형 C 에 있다.

### (7) `"$@"` 와 `"$*"` — 한 낱말이 여러 낱말이 되는 예외

```text
===== 소스: e6-at-star.sh =====
# "$@" 와 "$*"
. ./args.sh
set -- 'a b' '' c
args $@
args $*
args "$@"
args "$*"
IFS=,
args "$*"
set --
args "$@"
args "$*"
===== 명령: bash e6-at-star.sh  (dash · bash --posix 도 같은 출력) =====
3: <a> <b> <c>
3: <a> <b> <c>
3: <a b> <> <c>
1: <a b  c>
1: <a b,,c>
0:
1: <>
(exit 0)
```

- 큰따옴표 안의 확장은 한 낱말이라는 규칙에 예외가 하나 있다(bash 는 배열의 `"${name[@]}"` 도 같다 — 05번 주제). `"$@"` 는 위치 매개변수 **하나에 낱말 하나**를 만든다 — 빈칸이 든 `a b` 도, 빈 값도 그대로 셋이다(XCU 2.5.2: "the initial fields shall be retained as separate fields").
- 인용 없는 `$@` 와 `$*` 는 다시 나뉘고 빈 값이 사라져 셋이 `<a> <b> <c>` 로 바뀐다.
- `"$*"` 는 전부를 **한 낱말**로 잇는다. 사이에 넣는 글자는 `IFS` 의 첫 글자다(기본은 빈칸 · `IFS=,` 뒤에는 쉼표).
- 위치 매개변수가 없으면 `"$@"` 는 **0개**, `"$*"` 는 빈 낱말 하나다. 받은 인자를 그대로 다른 명령에 넘길 때 `"$@"` 를 쓰는 까닭이다.

### (8) 나누지 않는 자리 — 대입과 `case`

```text
===== 소스: e7-no-split.sh =====
# 나누지 않는 자리 — 대입 · case
. ./args.sh
cd w; touch a.txt 'b c.txt'
f='b c.txt'
g=$f
args "$g"
h=*.txt
args "$h"
args $h
case $f in 'b c.txt') echo "case: 한 낱말로 맞았다" ;; *) echo "case: 안 맞았다" ;; esac
===== 명령: bash e7-no-split.sh  (dash · bash --posix 도 같은 출력) =====
1: <b c.txt>
1: <*.txt>
2: <a.txt> <b c.txt>
case: 한 낱말로 맞았다
(exit 0)
```

- 대입의 오른쪽은 낱말 나누기와 경로 이름 확장을 **하지 않는다.** 표준이 대입에 적은 확장은 "tilde expansion, parameter expansion, command substitution, arithmetic expansion, and quote removal" 다섯이다(XCU 2.9.1.1). 그래서 `g=$f` 는 인용 없이도 값을 통째로 옮기고, `h=*.txt` 는 글자 `*.txt` 를 넣는다.
- 넣어 둔 `*.txt` 는 나중에 인용 없이 꺼낼 때 파일 이름으로 바뀐다(셋째 출력 줄). 확장은 **꺼내는 자리**의 규칙을 따른다.
- `case` 의 낱말도 같은 다섯만 한다(2.9.4.3). 빈칸이 든 값이 한 낱말로 패턴과 비교됐다(마지막 줄).
- 이 두 자리 밖에서는 인용하지 않은 확장이 나뉜다고 보고 큰따옴표를 친다. `[[ … ]]` 안의 규칙은 03번 주제가 다룬다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `\c` | 다음 글자 하나를 그대로 | POSIX |
| `'…'` | 안의 모든 글자를 그대로(작은따옴표는 못 넣는다) | POSIX |
| `"…"` | `$` · 백틱 · `\` 만 뜻을 갖는다. 결과는 나누지 않는다 | POSIX |
| `$'…'` | `\n` · `\t` 같은 표기를 글자로 | POSIX.1-2024 — 이 PC의 dash 는 하지 않음 |
| `$var` · `${var}` · `$(cmd)` · `$((식))` | 변수 · 명령 치환 · 산술 확장 | POSIX |
| `~` · `~/dir` | 낱말 맨 앞에서 `HOME` 의 값으로 | POSIX |
| `*` · `?` · `[…]` | 있는 파일 이름에 맞춰 바꾼다 | POSIX |
| `{a,b}` · `{1..3}` | 글자 조합을 만든다(파일이 없어도) | bash — 표준은 허락만 |
| `"$@"` · `"$*"` | 위치 매개변수를 하나씩 / 한 낱말로 이어서 | POSIX |
| `IFS=…` · `set -f` | 나눌 글자를 정한다 · 경로 이름 확장을 끈다 | POSIX |

## 어디서 틀리나

### 1. ★ 빈칸이 든 값을 인용 없이 쓴다

- (3)절 그대로다. `rm $f` 에서 `f` 가 `my report.txt` 면 `rm` 은 `my` 와 `report.txt` 두 이름을 받는다.
- 고치는 법 — 확장은 큰따옴표로 싼다: `rm -- "$f"`.

### 2. ★ 빈 변수가 사라져 명령의 꼴이 바뀐다

- `x` 가 비면 `[ $x = yes ]` 는 `[ = yes ]` 가 된다. `[` 는 인자 셋이 아니라 둘을 받는다.
- bash 는 `[: =: unary operator expected`, dash 는 `[: =: unexpected operator` 를 찍었고 종료 상태는 둘 다 2 였다. `[ "$x" = yes ]` 는 오류 없이 1 이었다(`e9-test-empty.sh`).
- 고치는 법 — `[ "$x" = yes ]`. 빈 인자 하나가 자리를 지킨다.

### 3. 변수에 범위나 물결표를 넣어 두고 확장되기를 기대한다

- (2)절 그대로다. `{1..$n}` · `p='~/data'` 는 그 단계가 이미 지나서 글자로 남는다.
- 고치는 법 — 범위는 `seq 1 "$n"`(coreutils 의 프로그램)이나 `while` 반복으로, 홈 폴더는 `"$HOME/data"` 로 적는다.

### 4. 맞는 파일이 없는데 반복문이 돈다

- (5)절 그대로다. `for f in *.log; do rm "$f"; done` 은 파일이 없으면 `*.log` 라는 이름으로 한 번 돈다.
- 고치는 법 — 몸통 첫 줄에 `[ -e "$f" ] || continue` 를 두거나, bash 에서 `shopt -s nullglob`.

### 5. 따옴표를 넣은 문자열로 인자를 조립한다

- (6)절 그대로다. 값 속의 따옴표는 인용이 아니다.
- `eval "args $opt"` 처럼 줄을 한 번 더 읽히면 인자가 둘이 되지만(`e13-eval.sh`), 값의 모든 글자가 셸 문법으로 읽힌다 — 값에 `; echo 끼어든 명령` 이 들어 있자 그 명령이 실행됐다. 같은 글이 셸을 두 번 지날 때 생기는 사고는 [`issue/shell/quoting-expansion-layers`](../../../../issue/shell/quoting-expansion-layers/2-summary.md)에 모여 있다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 물결표 · 매개변수 · 명령 치환 · 산술 → 나누기 → 경로 이름 → 인용 지우기 | **POSIX 보장** | XCU 2.6 의 네 단계 |
| 나누는 것은 인용하지 않은 확장의 결과뿐이다 | **POSIX 보장** | XCU 2.6.5 |
| 빈 결과뿐인 낱말은 0개가 된다 | **POSIX 보장** | "zero fields (rather than an empty field)" |
| 맞는 것이 없는 패턴은 그대로 남는다 | **POSIX 보장** | XCU 2.14.3 |
| 지우는 인용 글자는 처음 친 낱말의 것뿐이다 | **POSIX 보장** | XCU 2.6.7 |
| 대입과 `case` 낱말은 나누지 않는다 | **POSIX 보장** | XCU 2.9.1.1 · 2.9.4.3 |
| 중괄호 확장을 맨 먼저 한다 | **구현(bash)** — 표준은 허락만 · dash 는 하지 않음 | bash(1) EXPANSION · (2)절 실측 |
| `$'…'` | **POSIX 보장(2024)** — dash 0.5.12 는 하지 않음 | XCU 2.2.4 · (1)절 실측 |
| 인자 자리의 `x=~/bin` 에서 물결표를 바꾼다 | **구현(bash 기본 모드)** | 「더 들어가면」 실측 |
| `*.txt` 가 `a.txt` · `b c.txt` 다 | **이 PC의 관찰** | 실행 출력 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 변수 · 명령 치환을 인자로 넘길 때 | `"$var"` · `"$(cmd)"` | 나누기와 경로 이름 확장을 막는다 |
| 받은 인자를 그대로 넘길 때 | `"$@"` | 인자 하나가 낱말 하나로 간다 |
| 값을 일부러 낱말로 나눌 때 | 인용 없는 `$var` + 정한 `IFS` + `set -f` | 나누기만 쓰고 경로 이름 확장은 끈다 |
| 파일 이름 패턴 | 인용 없는 `*.txt` (변수 부분은 인용: `"$dir"/*.txt`) | 패턴 글자만 인용 밖에 둔다 |
| `#!/bin/sh` 스크립트 | `{…}` · `$'…'` 를 쓰지 않는다 | dash 는 둘 다 하지 않았다 |

## 핵심 문장

- 셸은 낱말마다 **중괄호(bash) → 물결표 · 변수 · 명령 치환 · 산술 → 낱말 나누기 → 경로 이름 확장 → 인용 지우기** 차례로 한 번씩 고쳐 쓴다.
- 지나간 단계로는 돌아가지 않는다. 그래서 값 속의 `~` · `$x` · 따옴표는 글자로 남고, 뒤 단계가 보는 빈칸과 `*` 만 뜻을 갖는다.
- 나누는 것은 **인용하지 않은 확장의 결과**뿐이고, 빈 결과뿐인 낱말은 빈 낱말이 아니라 낱말 0개가 된다.
- 큰따옴표는 변수는 바꾸게 두고 나누기와 경로 이름 확장을 막는다. 작은따옴표는 전부 막는다.
- 맞는 파일이 없는 패턴은 글자 그대로 남는다.
- `"$@"` 는 인자 하나에 낱말 하나를 만드는 예외다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 02번)
- [`../01-command-lookup-path-and-builtins`](../01-command-lookup-path-and-builtins/2-summary.md) — 여기서 만들어진 첫 낱말로 무엇을 실행할지 찾는 차례
- [`issue/shell/quoting-expansion-layers`](../../../../issue/shell/quoting-expansion-layers/2-summary.md) — 이 규칙에서 난 사고의 카드(중첩 인용과 `bash -c` · dotenv 를 `source` · heredoc · 명령 치환의 끝 줄바꿈)
- POSIX.1-2024 XCU [2.2 Quoting · 2.5.2 Special Parameters · 2.5.3 Shell Variables(`IFS`) · 2.6 Word Expansions · 2.9.1.1 · 2.9.4.3 · 2.14 Pattern Matching Notation](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)
- POSIX.1-2017(Issue 7) XCU [2.2 Quoting](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html) — 인용이 셋이던 앞 판
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 3.1.2 Quoting · 3.5 Shell Expansions · Bash POSIX Mode(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)

## 용어 풀이

- **낱말(word)** — 셸이 줄을 읽어 자른 조각. 확장은 낱말마다 한다.
- **필드(field)** — 확장이 끝난 뒤의 조각. 명령 이름과 인자가 된다. 표준은 나누기를 field splitting, bash 는 word splitting 이라 부른다.
- **명령 치환(command substitution)** — `$(cmd)` 를 그 명령의 표준 출력으로 바꾸는 일. 끝의 줄바꿈은 뺀다.
- **경로 이름 확장(pathname expansion)** — `*` · `?` · `[…]` 가 든 낱말을 맞는 파일 이름들로 바꾸는 일. 글로브(glob)라고도 한다.
- **`IFS`** — 낱말 나누기에서 구분 글자로 쓰는 글자들을 담은 변수.
- **위치 매개변수(positional parameter)** — 스크립트나 함수가 받은 인자 `$1` · `$2` …. `set --` 으로 다시 정한다.

## 더 들어가면

- 물결표는 대입에서 `=` 뒤와 `:` 뒤에서도 바뀐다(XCU 2.6.1). `p=~/bin:~/lib` 의 값은 `/home/user/bin:/home/user/lib` 이었다. 인자 자리의 `x=~/bin` 은 bash 기본 모드만 `x=/home/user/bin` 으로 바꿨고, dash 와 `bash --posix` 는 그대로 두었다. `--dir=~/bin` 은 세 셸 모두 그대로였다(`e11-tilde-assign.sh`). bash 매뉴얼은 POSIX 모드에서 "Tilde expansion is only performed on assignments preceding a command name" 이라고 적는다.
- 같은 글이 셸을 두 번 지나면 인용도 두 번 읽힌다. `x=outer` 인 셸에서 `bash -c 'x=inner; echo "$x"'` 는 `inner`, `bash -c "x=inner; echo $x"` 는 `outer` 를 찍었다(`e12-layers.sh`) — 뒤쪽은 바깥 셸이 `$x` 를 먼저 바꿨다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.2 · 2.5.2 · 2.5.3 · 2.6 · 2.6.1 · 2.6.3 · 2.6.5 · 2.6.6 · 2.6.7 · 2.9.1.1 · 2.9.4.3 · 2.14.3, 앞 판(Issue 7 · 2018)의 2.2. bash 는 이 PC의 `man bash`(GNU Bash 5.2 · 2022 September 19)와 웹의 Bash Reference Manual(Edition 5.3), dash 는 이 PC의 `man dash`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`e8` ~ `e13`)도 같은 날 세 셸로 돌렸다. 다만 `e9` 는 bash · dash, `e10` 은 bash 에서만 돌렸다.\
**판** — 셸마다 다르다고 적은 자리(중괄호 확장 · `$'…'` · 인자 자리의 물결표)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. 다른 판에서는 다시 확인한다.
