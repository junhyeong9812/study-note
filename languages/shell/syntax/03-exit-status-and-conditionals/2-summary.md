# shell/syntax/03 — 종료 상태와 조건 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

01번 주제는 이름으로 무엇을 실행할지를, 02번 주제는 낱말이 어떻게 인자가 되는지를 보았다([01](../01-command-lookup-path-and-builtins/2-summary.md) · [02](../02-quoting-and-expansion-order/2-summary.md)).
이 주제는 그렇게 실행된 명령이 **끝나면서 남기는 수 하나**와, 셸이 그 수로 다음에 무엇을 실행할지 고르는 문법(`&&` · `||` · `if` · `[` · `[[`)을 본다.
01번이 두 줄로만 적은 126 · 127 이 이 수의 한 부분이고, 02번이 미뤄 둔 `[[ … ]]` 안의 규칙이 여기에 있다.
이 수가 파이프와 만나는 자리는 04번 주제로, 실패하면 스크립트를 멈추게 하는 `set -e` · `pipefail` 은 07번 주제로 넘어간다([목록](../README.md)).

세 층의 뜻은 01번 주제와 같다. 이 주제의 사실도 셋 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)의 셸 명령 언어와 `test` 유틸리티가 정한 것 | 표준 원문 인용 |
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
| `&&` · `\|\|` · `if` 가 고르는 길 | 같은 종료 상태면 달라지지 않음 | 셸의 규칙이다 |
| 명령이 실패할 때 내는 수(`grep` 0건의 1) | **명령마다 다르다** | 0 이 아닌 값의 뜻은 그 명령의 문서가 정한다 |
| 시그널로 끝난 명령의 수(143) | 셸마다 다를 수 있다 | 표준은 "128 보다 큰 값"까지만 정한다 |
| `[[` · `((` 가 되는가 | **셸마다 다르다** | (7) · (8)절 |

출력은 오류 문구를 영어로 고정하려고 `LC_ALL=C` 로 돌렸고, 스크립트는 빈 폴더 `w/` 를 새로 만든 뒤 시작한다.
`-> 수` 는 바로 앞 명령이 남긴 `$?` 를 찍은 것이다.

## 한눈에 — 쉽게 말하면

**명령은 끝나면서 수 하나를 남기고, 셸의 조건은 전부 그 수가 0 인가만 본다 — `if` 뒤에 오는 것은 식이 아니라 명령이다.**

| 비유 | 실체 |
|---|---|
| 일을 마친 사람이 내는 한 줄 보고 — "문제 없음" 또는 문제의 번호 | 종료 상태 — 0 이 성공, 그 밖은 실패 |
| 책상 위의 보고서 자리는 하나 — 새 보고가 오면 앞의 것은 덮인다 | `$?` — 바로 앞 명령의 것만 남는다 |
| "앞 일이 잘됐으면 이것도" · "안 됐으면 이것을" | `&&` · `\|\|` |
| 자로 재서 "맞다 / 아니다"만 보고하는 검사원 | `[` — 인자를 받아 종료 상태 0 또는 1 을 내는 명령 |

```text
  명령 ──끝──▶ 종료 상태(0 ~ 255) ──▶ $?   (다음 명령이 덮어쓴다)
                    │
                    ├─ 0      ──▶ if 의 then · && 의 오른쪽 · while 의 몸통
                    └─ 0 아님 ──▶ else · || 의 오른쪽 · 반복의 끝

  조건을 만드는 것   [ 인자 … ]     명령(POSIX)      인자가 먼저 나뉘고 바뀐 뒤에 받는다
                     [[ 식 ]]       문법(bash)       셸이 식을 읽는다 — 나누지 않는다
                     (( 산술식 ))   문법(bash)       값이 0 이 아니면 종료 상태 0
```

> **종료 상태(exit status)** — 명령이 끝나면서 셸에 돌려주는 0 ~ 255 의 수. 종료 코드 · 반환 코드(rc)라고도 한다.\
> 예: `grep -q root /etc/passwd` 는 줄을 찾으면 0, 못 찾으면 1 을 남긴다.

## 이 주제가 답하려는 질문

1. `if` 는 무엇을 보고 길을 고르는가 — 참 · 거짓 값이 없는 언어에서 조건은 어떻게 만들어지는가.
2. `A && B || C` 는 왜 `if A; then B; else C; fi` 와 같지 않은가.
3. `[ -n $x ]` 는 `x` 가 비었는데 왜 참인가 — `[` 와 `[[` 는 무엇이 다른가.

## 동작 방식

### (1) 종료 상태 — 명령마다 남는 0 ~ 255 의 수

```text
===== 소스: e1-status.sh =====
# 명령마다 남는 수 — $?
true;  echo "true      -> $?"
false; echo "false     -> $?"
sh -c 'exit 300'; echo "exit 300  -> $?"
echo hello | grep -q zzz; echo "grep 0건  -> $?"
sh -c 'kill -TERM $$'; echo "SIGTERM   -> $?"
kill -l 143
false
echo "첫째 $?"
echo "둘째 $?"
===== 명령: bash e1-status.sh  (dash · bash --posix 도 같은 출력) =====
true      -> 0
false     -> 1
exit 300  -> 44
grep 0건  -> 1
Terminated
SIGTERM   -> 143
TERM
첫째 1
둘째 0
(exit 0)
```

- 셸에서는 **0 이 성공**이고 0 이 아닌 값이 실패다(bash(1) EXIT STATUS: "An exit status of zero indicates success. A non-zero exit status indicates failure"). 성공은 한 가지이고 실패의 까닭은 여럿이라서 0 하나를 성공에 쓴다(Bash Reference Manual 3.7.5).
- `true` 는 늘 0, `false` 는 늘 0 이 아닌 값을 낸다. 표준은 `false` 를 "a value between 1 and 125, inclusive" 로만 정한다(POSIX `false`). 이 PC에서는 1 이었다.
- 0 이 아닌 값의 뜻은 **명령마다 다르다.** `grep` 의 1 은 오류가 아니라 "맞는 줄이 없다"다. 종료 상태로 길을 고르기 전에 그 명령의 문서에서 값의 뜻을 본다. 이 차이에서 난 사고는 [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md)에 있다.
- 값은 8비트에 담긴다. `exit 300` 은 44(300 − 256)로 보였다. 표준은 C 프로그램의 값이 "modulo 256" 이라고 적는다(XCU 2.8.2). 셸의 `exit` 에 255 보다 큰 수를 준 결과는 표준이 대부분 정하지 않으므로(`exit`: "unspecified") 0 ~ 255 만 쓴다. 커널 쪽의 까닭은 [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md)에 있다.
- 명령이 낸 값이 아니라 셸이 붙이는 값으로 표준이 적은 것이 셋이다(XCU 2.8.2). 명령을 못 찾으면 127, 찾았으나 실행할 수 없으면 126(01번 주제), 시그널로 끝났으면 "an exit status greater than 128" 이다. bash 는 그 값을 128 + 시그널 번호로 쓴다(bash(1)). SIGTERM(15)으로 끝난 명령이 143 인 까닭이다. 표준은 시그널로 끝난 명령에 255 보다 큰 값을 붙이는 것도 허락하므로, "0 ~ 255"는 이 글의 두 셸에서 본 범위다.
- `kill -l 143` 은 그 수를 시그널 이름으로 되돌려 `TERM` 을 찍었다. 표준이 정한 쓰임이다(POSIX `kill`).
- **`$?` 는 바로 앞 명령의 것이다.** 마지막 두 줄에서 `false` 뒤의 첫 `echo` 는 1 을 찍었고, 둘째 `echo` 는 첫 `echo` 의 성공인 0 을 찍었다. 뒤에 쓸 값이면 바로 변수에 옮긴다 — `cmd; rc=$?`.

### (2) 누구의 종료 상태가 남는가 — 파이프라인 · `!` · 대입

```text
===== 소스: e2-whose.sh =====
# 누구의 종료 상태가 남는가
false | true;      echo "false | true         -> $?"
! false;           echo "! false              -> $?"
x=$(false);        echo "x=\$(false)           -> $?"
export y=$(false); echo "export y=\$(false)    -> $?"
f() { local z=$(false);    echo "local z=\$(false)     -> $?"; }
g() { local z; z=$(false); echo "local z; z=\$(false)  -> $?"; }
f; g
===== 명령: bash e2-whose.sh  (dash · bash --posix 도 같은 출력) =====
false | true         -> 0
! false              -> 0
x=$(false)           -> 1
export y=$(false)    -> 0
local z=$(false)     -> 0
local z; z=$(false)  -> 1
(exit 0)
```

- **파이프라인의 종료 상태는 맨 오른쪽 명령의 것이다.** `false | true` 는 0 이다. 표준: "The exit status of the last (rightmost) command specified in the pipeline"(XCU 2.9.2). 앞 명령의 실패는 여기서 사라진다. 이것을 바꾸는 `pipefail` 은 07번 주제가 다룬다.
- **`!` 는 파이프라인의 종료 상태를 뒤집는 예약어다.** 0 이 아니던 것은 0 으로, 0 이던 것은 1 로 바꾼다(2.9.2). 명령이 아니라 문법이고, 다음 낱말과 빈칸으로 띄운다.
- **명령 이름이 없는 대입은 명령 치환의 종료 상태를 남긴다.** `x=$(false)` 뒤의 `$?` 는 1 이다. 표준: "the command shall complete with the exit status of the command substitution whose exit status was the last to be obtained"(2.9.1.3). 명령 치환이 없는 대입은 0 이다.
- **`export y=$(…)` · `local z=$(…)` 는 그 실패를 가린다.** 이 줄의 명령은 `export` · `local` 이고 그 명령은 성공했기 때문이다. bash 매뉴얼은 `local` 이 0 이 아닌 경우를 셋만 든다 — 함수 밖에서 쓸 때 · 이름이 틀릴 때 · 읽기 전용 변수일 때.
- 선언과 대입을 두 줄로 나누면 종료 상태가 살아난다(`local z; z=$(false)` → 1). `readonly r=$(false)` 도 0 이었다(`e13-misc.sh`).
- 함수의 종료 상태는 그 안에서 마지막으로 실행된 명령의 것이고(2.9.5), `return 수` 로 직접 정할 수도 있다((3)절의 `ok` · `fail`).

### (3) ★ `&&` 와 `||` — 종료 상태로 다음 명령을 고른다

```text
===== 소스: e3-andor.sh =====
# && 와 || — 우선순위가 같고 왼쪽부터
false && echo foo || echo bar
true || echo foo && echo bar
false && echo "안 돈다"; echo "건너뛴 && 목록 -> $?"
ok()   { echo "  $1 실행(성공)"; return 0; }
fail() { echo "  $1 실행(실패)"; return 1; }
echo "[A && B || C 에서 B 가 실패하면]"
ok A && fail B || ok C
echo "[if A; then B; else C; fi 로 쓰면]"
if ok A; then fail B; else ok C; fi
echo "if 의 종료 상태 -> $?"
===== 명령: bash e3-andor.sh  (dash · bash --posix 도 같은 출력) =====
bar
bar
건너뛴 && 목록 -> 1
[A && B || C 에서 B 가 실패하면]
  A 실행(성공)
  B 실행(실패)
  C 실행(성공)
[if A; then B; else C; fi 로 쓰면]
  A 실행(성공)
  B 실행(실패)
if 의 종료 상태 -> 1
(exit 0)
```

- `A && B` 는 A 의 종료 상태가 0 일 때만 B 를 실행하고, `A || B` 는 0 이 아닐 때만 B 를 실행한다(XCU 2.9.3.3 · 2.9.3.4).
- **둘은 우선순위가 같고 왼쪽부터 묶인다.** 표준: "The operators "&&" and "||" shall have equal precedence and shall be evaluated with left associativity"(2.9.3). C 나 Java 의 `&&` 가 `||` 보다 먼저 묶이는 것과 다르다.
- 첫 두 줄이 표준의 예다. `true || echo foo && echo bar` 는 `(true || echo foo) && echo bar` 로 읽혀 `bar` 를 찍는다. `&&` 가 먼저 묶였다면 아무것도 찍지 않았을 것이다.
- 목록의 종료 상태는 **마지막으로 실행된 명령의 것**이다. `false && echo …` 는 `echo` 를 건너뛰었으므로 `false` 의 1 이 남는다.
- **`A && B || C` 는 `if` 가 아니다.** `||` 가 보는 것은 A 가 아니라 왼쪽 전체 `A && B` 의 종료 상태다. A 가 성공하고 B 가 실패하면 **C 도 실행된다**(B 와 C 가 둘 다 돌았다). `if A; then B; else C; fi` 는 같은 경우에 C 를 실행하지 않았다.

### (4) `if` · `while` — 조건 자리에는 명령이 온다

```text
===== 소스: e4-if.sh =====
# 조건 자리에는 명령이 온다
if grep -q root /etc/passwd; then echo "then: grep 이 0 을 냈다"; fi
if false; then echo "안 돈다"; fi
echo "조건이 거짓이고 else 가 없는 if -> $?"
if sh -c 'exit 3'; then :; else echo "else 안에서 본 \$? -> $?"; fi
if ! grep -q nosuchuser /etc/passwd; then echo "! 로 뒤집었다"; fi
sh -c 'exit 3'
if [ $? -ne 0 ]; then echo "실패했다 — 그런데 \$? 는 이제 $?"; fi
===== 명령: bash e4-if.sh  (dash · bash --posix 도 같은 출력) =====
then: grep 이 0 을 냈다
조건이 거짓이고 else 가 없는 if -> 0
else 안에서 본 $? -> 3
! 로 뒤집었다
실패했다 — 그런데 $? 는 이제 0
(exit 0)
```

- `if` 뒤에 오는 것은 참 · 거짓의 식이 아니라 **명령 목록**이다. 셸은 그것을 실행하고 종료 상태가 0 이면 `then` 쪽을 실행한다(XCU 2.9.4.4: "if its exit status is zero, the then compound-list shall be executed"). 그래서 `if grep -q …; then` 처럼 명령을 바로 쓴다.
- `while` 은 조건 명령이 0 인 동안, `until` 은 0 이 아닌 동안 몸통을 되풀이한다(2.9.4.5 · 2.9.4.6).
- **조건이 거짓이고 실행된 가지가 없으면 `if` 의 종료 상태는 0 이다.** 표준: "or zero, if none was executed". 조건 명령의 실패는 `if` 의 실패가 아니다. 몸통이 한 번도 돌지 않은 `while` · `until` 도 0 이다(2.9.4.5 · 2.9.4.6).
- 조건 명령의 종료 상태는 `then` · `else` 안의 첫 명령에서 `$?` 로 볼 수 있다(셋째 출력 줄의 3).
- `cmd` 를 돌린 뒤 `if [ $? -ne 0 ]` 로 묻는 꼴은 한 단계가 더 있다. `[` 도 명령이라서 `then` 안에서 본 `$?` 는 `[` 의 0 이다(마지막 줄). `if ! cmd; then` 이 같은 뜻이고, 값이 필요하면 `cmd; rc=$?` 로 먼저 옮긴다.

### (5) ★ `[` 는 명령이다 — 인자의 수로 뜻이 정해진다

```text
===== 소스: e5-test-args.sh =====
# [ 는 명령이다 — 인자의 수로 뜻이 정해진다
type [
[a = a ];       echo "[a = a ]       -> $?"
[ a = b ];      echo "[ a = b ]      -> $?"
[ a=b ];        echo "[ a=b ]        -> $?"
[ "" ];         echo "[ \"\" ]         -> $?"
[ -n ];         echo "[ -n ]         -> $?"
[ -f ];         echo "[ -f ]         -> $?"
x=''
[ -n $x ];      echo "[ -n \$x ]      -> $?   (x 는 빈 값)"
[ -n "$x" ];    echo "[ -n \"\$x\" ]    -> $?"
[ -z $x ];      echo "[ -z \$x ]      -> $?"
===== 명령: bash e5-test-args.sh  (bash --posix 도 같은 출력 · dash 는 오류 문구만 `[a: not found`) =====
[ is a shell builtin
e5-test-args.sh: line 3: [a: command not found
[a = a ]       -> 127
[ a = b ]      -> 1
[ a=b ]        -> 0
[ "" ]         -> 1
[ -n ]         -> 0
[ -f ]         -> 0
[ -n $x ]      -> 0   (x 는 빈 값)
[ -n "$x" ]    -> 1
[ -z $x ]      -> 0
(exit 0)
```

- **`[` 는 이름이 `[` 인 명령이다.** `test` 와 같은 일을 하고 닫는 `]` 를 따로 떨어진 마지막 인자로 요구한다는 것만 다르다(POSIX `test`). bash · dash 에는 내장 명령으로 들어 있고 이 PC에는 `/usr/bin/[` 파일도 있다(`e6-command.sh`).
- 명령이므로 **빈칸이 문법이다.** `[a` 는 `[a` 라는 명령을 찾다가 127 이 됐다. `[ a=b ]` 는 인자가 `a=b` 하나라서 "빈 글자가 아닌가"만 보고 0 이다 — 비교가 아니다. 표준은 "all operators and elements of primaries are presented as separate arguments" 를 요구한다.
- `[` 는 받은 인자의 **수**로 뜻을 정한다. 표준: "The algorithm for determining the precedence of the operators and the return value that shall be generated is based on the number of arguments presented to test"(`]` 는 세지 않는다).

| 인자 수 | 뜻(POSIX `test`) |
|---|---|
| 0 | 거짓(1) |
| 1 | 그 인자가 빈 글자가 아니면 참 |
| 2 | 첫째가 `!` 면 둘째가 비었을 때 참 · 첫째가 `-n` 같은 한 인자 연산자면 그 검사 · 그 밖은 정하지 않음 |
| 3 | 둘째가 `=` 같은 두 인자 연산자면 그 비교 · 첫째가 `!` 면 두 인자 검사를 뒤집는다 · 그 밖은 정하지 않음 |
| 4 | 첫째가 `!` 면 세 인자 검사를 뒤집는다 · 그 밖은 정하지 않음 |
| 5 이상 | 정하지 않음 |

- **`[ -n $x ]` 는 `x` 가 비었는데 참이다.** 인용 없는 빈 변수는 인자 0개가 된다(02번 주제 (3)절). 남는 것은 `[ -n ]` — 인자 **하나**이고, 한 인자 규칙은 "`-n` 이라는 글자가 비어 있지 않은가"다. `[ -f ]` 가 0 인 것도 같은 까닭이다.
- `[ -n "$x" ]` 는 빈 인자가 자리를 지켜 인자 둘이 되고, 그제야 `-n` 이 연산자로 읽힌다.
- `[ -z $x ]` 는 답이 맞게 나오지만 같은 사고다. `[ -z ]` 가 "`-z` 는 빈 글자가 아니다"로 0 이 됐을 뿐이다.
- 종료 상태는 참 0 · 거짓 1 · 오류는 1 보다 큰 값이다(표준의 종료 상태 표: "`>1` An error occurred"). 인자 셋이어야 할 자리가 둘이 되면 표준이 정하지 않은 꼴이 되기도 한다 — `x` 가 빈 `[ $x = yes ]` 가 bash 와 dash 에서 오류(2)로 끝나는 것은 02번 주제의 「어디서 틀리나」 2번에 있다.

### (6) 글자 비교와 수 비교 — `=` 와 `-eq`, 그리고 `<`

```text
===== 소스: e7-compare.sh =====
# 글자 비교와 수 비교
cd w
[ 010 -eq 10 ];  echo "[ 010 -eq 10 ]  -> $?"
[ 010 = 10 ];    echo "[ 010 = 10 ]    -> $?"
[ abc -eq 1 ];   echo "[ abc -eq 1 ]   -> $?"
[ 9 -lt 10 ];    echo "[ 9 -lt 10 ]    -> $?"
[ 9 \< 10 ];     echo "[ 9 \\< 10 ]     -> $?"
[ 9 < 10 ];      echo "[ 9 < 10 ]      -> $?"
[ 10 > 9 ];      echo "[ 10 > 9 ]      -> $?"
ls
===== 명령: bash e7-compare.sh =====
[ 010 -eq 10 ]  -> 0
[ 010 = 10 ]    -> 1
e7-compare.sh: line 5: [: abc: integer expression expected
[ abc -eq 1 ]   -> 2
[ 9 -lt 10 ]    -> 0
[ 9 \< 10 ]     -> 1
e7-compare.sh: line 8: 10: No such file or directory
[ 9 < 10 ]      -> 1
[ 10 > 9 ]      -> 0
9
(exit 0)
```

- **`=` · `!=` 는 글자를 견주고 `-eq` · `-ne` · `-lt` · `-le` · `-gt` · `-ge` 는 정수를 견준다.** `010` 과 `10` 은 수로는 같고(`-eq` → 0) 글자로는 다르다(`=` → 1).
- `-eq` 에 수가 아닌 글자를 주면 거짓이 아니라 **오류**다(종료 상태 2). `if` 는 1 과 2 를 가리지 않고 `else` 로 가므로 오류가 "거짓"으로 보인다.
- **`[` 안의 인용 없는 `<` · `>` 는 리디렉션이다.** `[ 10 > 9 ]` 는 `9` 라는 **파일을 만들고**(`ls` 의 출력) `[ 10 ]` 으로 실행돼 참이 됐다. `[ 9 < 10 ]` 은 `10` 이라는 파일을 읽으려다 실패했다. 표준도 "applications need to quote them" 이라고 적는다.
- `\<` 로 인용하면 연산자가 되지만 **글자의 차례**를 견준다. `[ 9 \< 10 ]` 은 1 이다 — 글자 `9` 가 글자 `1` 보다 뒤다. 수의 크기는 `-lt` 로 묻는다.
- dash 로 돌리면 `[ 9 < 10 ]` 줄이 다르다. 파일을 못 연 뒤의 종료 상태가 bash 는 1, dash 는 2 였다. 오류 문구도 달랐다(`Illegal number: abc`).

### (7) ★ `[[ … ]]` — 셸 문법이 된 조건(bash)

```text
===== 소스: e8-dbracket.sh =====
# [[ ... ]] — 셸 문법이 된 조건(bash)
type [[
f='my report.txt'; e=''
[[ $e = yes ]];    echo "[[ \$e = yes ]]     -> $?   (e 는 빈 값)"
[[ $f = my* ]];    echo "[[ \$f = my* ]]     -> $?"
[[ $f = "my*" ]];  echo "[[ \$f = \"my*\" ]]   -> $?"
[[ 9 < 10 ]];      echo "[[ 9 < 10 ]]       -> $?"
[[ -n $f && $f != *.log ]]; echo "[[ -n \$f && \$f != *.log ]] -> $?"
[[ v1.24 =~ ^v([0-9]+)\.([0-9]+)$ ]]; echo "[[ v1.24 =~ 정규식 ]] -> $?   (${BASH_REMATCH[1]} 과 ${BASH_REMATCH[2]})"
n=abc
[[ $n -eq 0 ]];    echo "[[ \$n -eq 0 ]]     -> $?   (n 은 abc)"
[ -f $f ];         echo "[ -f \$f ]          -> $?"
===== 명령: bash e8-dbracket.sh =====
[[ is a shell keyword
[[ $e = yes ]]     -> 1   (e 는 빈 값)
[[ $f = my* ]]     -> 0
[[ $f = "my*" ]]   -> 1
[[ 9 < 10 ]]       -> 1
[[ -n $f && $f != *.log ]] -> 0
[[ v1.24 =~ 정규식 ]] -> 0   (1 과 24)
[[ $n -eq 0 ]]     -> 0   (n 은 abc)
e8-dbracket.sh: line 12: [: my: binary operator expected
[ -f $f ]          -> 2
(exit 0)
```

- **`[[` 는 명령이 아니라 예약어다**(`type` 의 `shell keyword`). 셸이 `]]` 까지를 식으로 직접 읽으므로 안의 규칙이 보통의 명령 줄과 다르다.
- **안의 낱말은 나누지 않는다.** bash(1): "The words between the [[ and ]] do not undergo word splitting and pathname expansion". 빈 `$e` 도, 빈칸이 든 `$f` 도 인용 없이 한 낱말이다(앞의 세 줄). 같은 `$f` 를 `[` 에 주면 값이 둘로 나뉘어 인자가 셋이 되고 오류였다(마지막 줄).
- **`=` · `==` · `!=` 의 오른쪽은 패턴이다.** `[[ $f = my* ]]` 는 `my` 로 시작하는지를 묻는다. 오른쪽을 인용하면 그 부분은 글자 그대로 견준다("Any part of the pattern may be quoted to force the quoted portion to be matched as a string"). 그래서 변수와 글자로 견줄 때는 오른쪽에 큰따옴표를 친다 — `[[ $a = "$b" ]]`.
- `<` · `>` 는 리디렉션이 아니지만 **여기서도 글자의 차례**다(`[[ 9 < 10 ]]` → 1). 수는 `-lt`(`[[ 9 -lt 10 ]]` 은 0 이었다 — `v-bash.sh`)나 (8)절의 `(( ))` 로 견준다.
- 안에서 `&&` · `||` · `!` · 괄호를 쓸 수 있고, `=~` 는 오른쪽을 확장 정규식(POSIX extended regular expression)으로 맞춘다. 괄호로 묶은 부분은 `BASH_REMATCH` 배열에 남는다.
- **`-eq` 의 양쪽은 산술식으로 읽힌다.** `n=abc` 일 때 `[[ $n -eq 0 ]]` 는 오류가 아니라 **참**이다. `abc` 가 변수 이름으로 읽히고, 없는 변수는 0 이기 때문이다(bash(1): "When used with the [[ command, Arg1 and Arg2 are evaluated as arithmetic expressions"). `[ "$n" -eq 0 ]` 는 같은 값에 오류(2)를 낸다.

- **`[[` 는 표준에 없다.** POSIX.1-2024 는 `[[` 를 "may be recognized as reserved words, in which case the results are unspecified" 인 낱말로만 적는다(XCU 2.4). `test` 의 근거 절은 Issue 8 에 넣자는 제안이 "too much variation in behavior between shells that support it" 때문에 거절됐다고 적는다. 이미 있는 구현들이 옛 `test` 와 비슷하게 틀리기 쉽다는 것이 함께 적힌 다른 까닭이다.
- 이 PC의 dash 는 `[[` 를 명령으로 찾다가 `[[: not found` 와 함께 127 을 냈다. `f=abc` 뒤의 `if [[ $f = a* ]]; then … else … fi` 는 bash 에서 `then` 으로, dash 에서는 **멈추지 않고 `else` 로 갔고** 스크립트는 0 으로 끝났다(`e8b-dbracket-sh.sh`). 127 도 0 이 아닌 값일 뿐이라서다.

### (8) `(( … ))` — 식의 값이 0 이 아니면 종료 상태 0

```text
===== 소스: e9-arith.sh =====
# (( ... )) — 식의 값이 0 이 아니면 종료 상태 0
(( 0 ));      echo "(( 0 ))      -> $?"
(( 3 > 2 ));  echo "(( 3 > 2 ))  -> $?"
i=0
(( i++ ));    echo "(( i++ ))    -> $?   (i 는 0 에서 $i)"
j=0
j=$(( j + 1 )); echo "j=\$(( j + 1 )) -> $?   (j=$j)"
===== 명령: bash e9-arith.sh =====
(( 0 ))      -> 1
(( 3 > 2 ))  -> 0
(( i++ ))    -> 1   (i 는 0 에서 1)
j=$(( j + 1 )) -> 0   (j=1)
(exit 0)
```

- `(( 식 ))` 은 산술식을 계산하고 **값이 0 이 아니면 종료 상태 0, 값이 0 이면 종료 상태 1** 을 낸다(bash(1): "If the value of the expression is non-zero, the return status is 0; otherwise the return status is 1"). C 의 참 · 거짓을 셸의 성공 · 실패로 뒤집어 옮긴 것이다.
- 그래서 `(( 3 > 2 ))` 를 `if` 의 조건으로 쓸 수 있다. 안에서는 `<` · `>` 가 수의 비교다.
- **`(( i++ ))` 는 `i` 가 0 일 때 종료 상태 1 이다.** 식의 값이 더하기 전의 0 이기 때문이다. 더하기는 됐는데 명령은 "실패"로 보고된다. `set -e` 를 켠 스크립트는 이 줄에서 끝났다(`e12-errexit.sh` — 07번 주제).
- 값만 필요하면 `$(( ))` 로 대입한다. `j=$(( j + 1 ))` 는 식의 값과 무관하게 0 이고 표준에 있다.
- `(( ))` 는 bash 의 확장이다. 표준은 그런 확장을 두는 셸이 `((` 를 산술 계산으로 읽어도 된다고만 적는다(XCU 2.9.4.1). 이 PC의 dash 는 `(( 0 ))` 을 괄호 두 겹의 서브셸로 읽어 `0` 이라는 명령을 찾다가 127 을 냈다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `$?` | 바로 앞 파이프라인의 종료 상태 | POSIX |
| `exit 수` · `return 수` | 셸 · 함수를 그 종료 상태로 끝낸다(0 ~ 255) | POSIX |
| `! 명령` | 종료 상태를 뒤집는다 | POSIX |
| `A && B` · `A \|\| B` | A 가 0 이면 B · A 가 0 이 아니면 B. 우선순위가 같다 | POSIX |
| `if 목록; then …; elif …; else …; fi` | 목록의 종료 상태가 0 이면 `then` | POSIX |
| `[ 식 ]` · `test 식` | 인자로 받은 식을 검사하는 명령 | POSIX |
| `-n s` · `-z s` · `s1 = s2` · `s1 != s2` | 글자 검사 | POSIX |
| `n1 -eq n2` · `-ne` · `-lt` · `-le` · `-gt` · `-ge` | 정수 비교 | POSIX |
| `-e 경로` · `-f 경로` · `-d 경로` · `-r` · `-w` · `-x` · `-s` | 파일 검사 | POSIX |
| `[[ 식 ]]` | 나누지 않는 조건 · 패턴 · `=~` · 안에서 쓰는 `&&` | bash — 표준은 결과를 정하지 않음 |
| `(( 산술식 ))` | 값이 0 이 아니면 종료 상태 0 | bash |

## 어디서 틀리나

### 1. ★ `A && B || C` 를 `if` · `else` 로 쓴다

- (3)절 그대로다. B 가 실패하면 C 도 돈다. 들어갈 권한이 없는 폴더 `d` 에서 `[ -d d ] && cd d || echo "없다"` 는 폴더가 있는데도 `cd` 의 오류 뒤에 "없다"를 찍었다(`e13-misc.sh`).
- 고치는 법 — 가지가 둘이면 `if` 를 쓴다. `A && B` 나 `A || B` 처럼 하나만 잇는 꼴은 괜찮다.

### 2. ★ `[` 안의 변수를 인용하지 않는다

- (5)절 그대로다. 빈 값이면 인자 수가 줄어 `[ -n $x ]` 는 참이 되고 `[ $x = yes ]` 는 오류가 된다. 빈칸이 든 값이면 인자 수가 늘어 오류가 되거나 다른 검사로 읽힌다 — `x='a b'` 면 `[ -n $x ]` 는 오류(2)이고, `x='= b'` 면 `-n` 과 `b` 를 견주는 비교가 되어 오류 없이 1 이다(bash · dash).
- 고치는 법 — `[ -n "$x" ]`. `[` 는 명령이고 인자는 02번 주제의 규칙을 다 거친 뒤에 간다.

### 3. 수를 `=` · `<` 로 견준다

- (6)절 그대로다. `[ "$n" = 10 ]` 은 `010` 을 다르다고 하고, `[ "$a" > "$b" ]` 는 파일을 만든다. `[[ $a > $b ]]` 는 파일은 안 만들지만 글자의 차례다.
- 고치는 법 — 수는 `-eq` · `-lt` 로, bash 면 `(( a > b ))` 로 견준다.

### 4. `#!/bin/sh` 스크립트에 `[[` · `((` · `==` 를 쓴다

- (7) · (8)절 그대로다. 두 절의 예에서 dash 는 127 을 내고 `if` 는 `else` 로 흘러갔다. 안에 든 글자에 따라서는 다르게 끝난다 — `[[ v1 =~ ^v([0-9]+)$ ]]` 는 괄호 때문에 문법 오류로 스크립트가 2 로 끝났다. `[ abc == abc ]` 도 dash 에서는 `unexpected operator` 와 함께 2 였다(`e11-eqeq.sh`) — 표준의 `test` 에는 `=` 만 있다.
- 고치는 법 — 첫 줄을 `#!/bin/bash` 로 하거나 `[ … ]` 와 `=` 만 쓴다(10번 주제).

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 못 찾으면 127 · 실행할 수 없으면 126 · 시그널이면 128 보다 큰 값 | **POSIX 보장** | XCU 2.8.2 |
| 시그널 N 으로 끝나면 128 + N | **구현(bash)** — 이 PC의 dash 도 143 | bash(1) EXIT STATUS · (1)절 실측 |
| 파이프라인의 종료 상태는 맨 오른쪽 명령의 것(`pipefail` 이 꺼져 있을 때) | **POSIX 보장** | XCU 2.9.2 |
| `&&` 와 `\|\|` 는 우선순위가 같고 왼쪽부터 묶인다 | **POSIX 보장** | XCU 2.9.3 |
| `[` 의 뜻은 인자 수로 정해지고 5개 이상은 정하지 않는다 | **POSIX 보장** | POSIX `test` |
| `[ a == a ]` 가 된다 | **구현(bash)** — dash 0.5.12 는 오류 | 「어디서 틀리나」 4번 실측 |
| `[[ … ]]` · `(( … ))` | **구현(bash)** — 표준은 `[[` 의 결과를 정하지 않고, `((` 는 산술로 읽어도 된다고 허락만 한다 | XCU 2.4 · 2.9.4.1 · (7) · (8)절 실측 |
| `local x=$(false)` 가 0 | **구현(bash · dash)** — `local` 은 표준의 유틸리티가 아니다 | bash(1) `local` · (2)절 실측 |
| `false` 의 종료 상태가 1 이다 | **이 PC의 관찰** — 표준은 1 ~ 125 | POSIX `false` · (1)절 실측 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 명령의 성공 여부로 갈릴 때 | `if cmd; then` · `if ! cmd; then` | 조건 자리가 곧 명령이다 |
| 실패하면 한 가지를 할 때 | `cmd \|\| { echo "실패" >&2; exit 1; }` | 가지가 하나라 이것으로 충분하다 |
| 성공 · 실패에 다른 일을 할 때 | `if … then … else … fi` | `A && B \|\| C` 는 B 의 실패에 C 도 돈다 |
| `sh` 로도 돌 스크립트의 조건 | `[ "$a" = "$b" ]` · `[ "$n" -gt 0 ]` | 표준에 있는 꼴이다 |
| bash 스크립트에서 패턴 · 정규식 | `[[ $f = *.log ]]` · `[[ $v =~ ^v[0-9]+$ ]]` | 나누지 않고 패턴을 직접 쓴다 |

## 핵심 문장

- 명령은 끝나면서 0 ~ 255 의 수를 남긴다. **0 이 성공**이고 0 이 아닌 값의 뜻은 명령마다 다르다.
- `$?` 는 바로 앞 명령의 것이다. 파이프라인은 맨 오른쪽, 목록은 마지막으로 실행된 명령, `local x=$(…)` 는 `local` 의 것이 남는다.
- `if` · `while` · `&&` · `||` 는 전부 **명령을 실행하고 종료 상태가 0 인가**만 본다.
- `&&` 와 `||` 는 우선순위가 같고 왼쪽부터 묶인다. `A && B || C` 는 B 가 실패해도 C 를 돈다.
- `[` 는 명령이다. 인자가 나뉘고 바뀐 뒤에 받고 **인자의 수**로 뜻을 정하므로 안의 변수는 큰따옴표로 싼다.
- `[[` 와 `((` 는 bash 의 문법이다. 나누지 않아 편하지만 오른쪽이 패턴이 되고 `sh` 에서는 돌지 않는다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 03번)
- [`../01-command-lookup-path-and-builtins`](../01-command-lookup-path-and-builtins/2-summary.md) — 127 과 126 이 나오는 자리(명령 찾기)
- [`../02-quoting-and-expansion-order`](../02-quoting-and-expansion-order/2-summary.md) — `[` 의 인자 수가 바뀌는 까닭(낱말 나누기 · 빈 결과)
- [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md) — 종료 상태가 사라지거나 다른 뜻으로 읽힌 사고의 카드(`| tail` · `grep` 0건 · 훅의 계약)
- [`issue/shell/errexit-ignored-in-condition`](../../../../issue/shell/errexit-ignored-in-condition/2-summary.md) — 조건 자리에서 부른 함수 안에서는 `set -e` 가 꺼지는 사고의 카드
- [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) · [`cs/os/06-signals`](../../../../cs/os/06-signals/2-summary.md) — 종료 상태가 8비트인 까닭 · 128 + N 은 커널이 아니라 셸의 관례
- POSIX.1-2024 XCU [2.4 Reserved Words · 2.5.2 Special Parameters · 2.8.2 Exit Status for Commands · 2.9.1.3 · 2.9.2 Pipelines · 2.9.3 Lists · 2.9.4 Compound Commands · `exit`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)
- POSIX.1-2024 [`test`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/test.html) · [`false`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/false.html) · [`kill`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/kill.html) — 인자 수의 규칙 · `-a` · `-o` 가 빠진 것 · `[[` 를 넣지 않은 까닭. 앞 판은 POSIX.1-2017(Issue 7)의 [`test`](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/test.html)
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 3.2.5.2 Conditional Constructs · 3.7.5 Exit Status · 6.4 Bash Conditional Expressions(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)

## 용어 풀이

- **파이프라인(pipeline)** — `|` 로 이은 명령 한 줄. 명령 하나도 파이프라인이다.
- **예약어(reserved word)** — `if` · `then` · `!` 처럼 셸이 명령 이름으로 찾지 않고 문법으로 읽는 낱말. bash 의 `type` 은 `shell keyword` 라고 찍는다.
- **primary** — 표준이 `test` 의 검사 하나를 부르는 말. `-f 경로` 처럼 인자 둘인 것(unary)과 `a = b` 처럼 셋인 것(binary)이 있다.
- **확장 정규식(extended regular expression)** — `+` · `?` · `|` · `( )` 를 백슬래시 없이 쓰는 POSIX 정규식. `grep -E` 가 쓰는 꼴이다.

## 더 들어가면

- `test` 의 `-a`(그리고) · `-o`(또는) · 괄호는 POSIX.1-2024 에서 빠졌다. 표준: "The -a and -o binary primaries and the '(' and ')' operators have been removed"(`test` APPLICATION USAGE). 앞 판(Issue 7)에서는 폐기 예정(`OB XSI`) 표시로 남아 있었다. 까닭은 값에 따라 식의 읽기가 갈리기 때문이다("ambiguously defined by the grammar depending on the specific expressions being evaluated"). `a='!'` · `b=''` 일 때 `[ "$a" -a "$b" ]` 는 bash 에서 1, dash 에서 `-a: unexpected operator` 와 함께 2 였다. `a='='` 일 때 `[ -d "$a" -o -d /tmp ]` 는 두 셸 모두 오류(2)였다. `[ … ] && [ … ]` · `[ … ] || [ … ]` 로 나누면 두 경우 모두 두 셸이 같은 답을 냈다(`e10-ao.sh`).
- `[[ … ]]` 안의 `-eq` 는 산술식이라서 `08` 을 8진수로 읽으려다 실패한다. `[[ 08 -eq 8 ]]` 은 `value too great for base` 오류와 함께 1 이었고, `[ 08 -eq 8 ]` 은 0 이었다(`v-bash.sh` · `v-variants.sh`). 같은 8진수 사고가 [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md)에 있다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.4 · 2.5.2 · 2.8.2 · 2.9.1.3 · 2.9.2 · 2.9.3 · 2.9.4.1 · 2.9.4.4 ~ 2.9.4.6 · 2.9.5 · `exit` 와 유틸리티 `test` · `false` · `true` · `kill`, 앞 판(Issue 7 · 2018)의 `test`. bash 는 이 PC의 `man bash`(GNU Bash 5.2 · 2022 September 19)와 웹의 Bash Reference Manual(Edition 5.3), dash 는 이 PC의 `man dash`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`e6` · `e8b` · `e10` ~ `e13` · `v-bash` · `v-variants`)도 같은 날 돌렸다. `e8` · `e9` · `v-bash` 는 bash 문법이라 dash 의 출력은 본문에 적은 한 줄씩만 확인했다.\
**판** — 셸마다 다르다고 적은 자리(`[[` · `((` · `==` · `-a` · 리디렉션 실패의 종료 상태)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. 다른 판에서는 다시 확인한다.
