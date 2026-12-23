# shell/syntax/10 — POSIX sh 와 Bash · shellcheck — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `./t.sh` 는 첫 줄에 적힌 bash 가, `sh t.sh` 는 dash 가 읽는다 — 그리고 `sh t.sh` 는 할 일을 건너뛴 채 0 으로 끝난다

**출력**

```text
===== 소스: e1-who.sh =====
# 이 파일을 누가 읽는가 — 첫 줄(#!)과 부르는 법
printf '%s\n' '#!/bin/bash' 'if [[ ab == a* ]]; then echo "yes - ${BASH_VERSION:+read by bash}"; fi' > w/t.sh
printf '%s\n' 'echo "read by: ${BASH_VERSION:-not bash}"' > w/n.sh
chmod +x w/t.sh w/n.sh
w/t.sh;      echo "1 w/t.sh     -> $?"
sh w/t.sh;   echo "2 sh w/t.sh  -> $?"
. w/t.sh;    echo "3 . w/t.sh   -> $?"
w/n.sh;      echo "4 w/n.sh (첫 줄이 없다) -> $?"
===== 명령: bash e1-who.sh =====
yes - read by bash
1 w/t.sh     -> 0
w/t.sh: 2: [[: not found
2 sh w/t.sh  -> 0
yes - read by bash
3 . w/t.sh   -> 0
read by: 5.2.21(1)-release
4 w/n.sh (첫 줄이 없다) -> 0
(exit 0)
===== 명령: dash e1-who.sh  (다른 줄만) =====
e1-who.sh: 2: w/t.sh: [[: not found
read by: not bash
```

**왜 그런가**

- `./t.sh` 는 bash 가 읽어 `yes` 를 찍는다. 첫 줄의 `#!` 를 읽고 그 뒤에 적힌 프로그램을 실행하는 것은 셸이 아니라 **커널**이다(execve(2) 의 Interpreter scripts). 표준의 셸 언어는 `#!` 로 시작하는 첫 줄의 결과를 정하지 않았다("unspecified").
- `sh t.sh` 는 `sh`, 곧 이 PC에서는 dash 가 읽는다. 이때 첫 줄 `#!/bin/bash` 는 `#` 으로 시작하는 주석일 뿐이다.
- dash 는 `[[: not found` 를 찍고 **0 으로 끝난다.** dash 에 `[[` 라는 명령이 없어 127 로 실패하지만, 그 자리가 `if` 의 조건이라 "거짓"으로 읽힌다. 가지가 하나도 돌지 않은 `if` 의 종료 상태는 0 이다. 스크립트는 해야 할 일을 하지 않고 성공을 보고한다.
- `. t.sh` 는 **지금의 셸**이 읽는다. bash 에서 부르면 bash 가 읽어 `yes` 가 나오고, dash 에서 부르면 dash 가 읽어 `[[: not found` 가 나온다(dash 의 다른 줄).
- 첫 줄이 없는 파일은 부른 셸에 따라 달랐다. bash 에서 부르면 bash 가 읽었고(`read by: 5.2.21…`), dash 에서 부르면 bash 가 아닌 셸이 읽었다.
- 커널은 이런 파일을 실행하지 못한다(`ENOEXEC`). 표준은 그때 셸이 그 파일을 첫 피연산자로 준 셸을 부른 것과 같은 명령을 실행하게 한다(XCU 2.9.1.4). **어느 셸인가는 정하지 않았다.** bash 는 자기 자신으로 읽는다.
- 그래서 읽을 셸을 정하려면 첫 줄을 적는다.

### 2. `posix` 는 켜져 있고 그 줄은 돈다 — POSIX 모드는 표준과 다른 동작을 맞출 뿐 확장을 끄지 않는다

**출력**

```text
===== 소스: e2-posix-mode.sh =====
# bash 를 sh 라는 이름으로 부르면 — POSIX 모드는 확장을 끄는가
ln -s "$(command -v bash)" w/sh
p='echo "posix=$(set -o | grep -c "^posix.*on") POSIXLY_CORRECT=${POSIXLY_CORRECT-unset}"; a=(x y); [[ ${a[1]} == y ]] && echo "array and [[ work: ${a[*]^^}"'
bash -c "$p";         echo "1 bash                  -> $?"
bash --posix -c "$p"; echo "2 bash --posix          -> $?"
w/sh -c "$p";         echo "3 w/sh (bash 로 가는 링크) -> $?"
dash -c "$p";         echo "4 dash                  -> $?"
===== 명령: bash e2-posix-mode.sh  (dash 도 같은 출력) =====
posix=0 POSIXLY_CORRECT=unset
array and [[ work: X Y
1 bash                  -> 0
posix=1 POSIXLY_CORRECT=y
array and [[ work: X Y
2 bash --posix          -> 0
posix=1 POSIXLY_CORRECT=y
array and [[ work: X Y
3 w/sh (bash 로 가는 링크) -> 0
dash: 1: Syntax error: "(" unexpected
4 dash                  -> 2
(exit 0)
```

**왜 그런가**

- `sh` 라는 이름으로 불린 bash 는 POSIX 모드로 들어간다(3번 줄 — `posix=1`). 매뉴얼: "When invoked as sh, bash enters posix mode after the startup files are read."
- 그 모드에서도 배열 · `[[` · `${a[*]^^}` 는 그대로 돈다(2 · 3번 줄).
- 둘이 함께 성립하는 것은 POSIX 모드가 하는 일이 좁기 때문이다. bash 의 기본 동작이 표준과 **다른 자리**를 표준 쪽으로 바꿀 뿐이다(웹의 설명서: "in areas where the Bash default differs"). 표준에 없는 문법을 거절하는 일은 하지 않는다.
- 같은 줄을 dash 는 `Syntax error: "(" unexpected` 로 거절하고 2 로 끝났다(4번 줄).
- 그래서 `bash --posix` 로 돌려 본 것은 "bash 가 표준과 다르게 하던 몇 자리에서 표준대로 했다"는 뜻일 뿐, 그 스크립트에 bash 의 문법이 없다는 근거가 아니다.
- `#!/bin/sh` 에 bash 의 문법을 쓴 스크립트는 `sh` 가 bash 인 시스템에서는 조용히 돈다. 문제는 `sh` 가 dash 같은 다른 셸인 시스템으로 옮긴 날 드러난다.

### 3. ① 그 줄만 실패(127) ② · ③ 거기서 끝남(2) ④ · ⑤ 0 으로 다른 답 ⑥ 그대로 돈다 — 가장 늦게 드러나는 것은 0 으로 다른 답을 내는 꼴이다

**출력**

```text
===== 소스: e3-three-shells.sh =====
# 같은 줄을 세 셸에 준다 — 칸은 "종료 상태:출력"(실패하면 출력 대신 오류 문구의 끝)
cd w; echo 'echo sourced' > lib
show() { if [ "$1" -eq 0 ]; then printf '%s' "$2" | tr '\n\t' ';>'; else printf '%s' "$2" | sed 's/.*: //' | tail -n 1; fi; }
printf '%-39s| %-11s| %-30s| %s\n' '줄' bash dash 'busybox sh'
while IFS= read -r line; do
  b=$(bash -c "$line" 2>&1); br=$?; d=$(dash -c "$line" 2>&1); dr=$?; y=$(busybox sh -c "$line" 2>&1); yr=$?
  printf '%-39s| %-11s| %-30s| %s\n' "$line" "$br:$(show $br "$b")" "$dr:$(show $dr "$d")" "$yr:$(show $yr "$y")"
done <<'LIST'
[[ ab == a* ]] && echo yes
a=(x y); echo "${a[1]}"
x=abc; echo "${x/b/-}"
source ./lib
cat <<< hi
set -o pipefail; echo ok
f() { local v=1; echo "$v"; }; f
echo {1..3}
echo $'a\tb'
echo hi &> /dev/null; wait; echo after
echo "[$RANDOM]" | tr -s 0-9 N
LIST
===== 명령: bash e3-three-shells.sh  (dash 도 같은 출력) =====
줄                                    | bash       | dash                          | busybox sh
[[ ab == a* ]] && echo yes             | 0:yes      | 127:not found                 | 0:yes
a=(x y); echo "${a[1]}"                | 0:y        | 2:"(" unexpected              | 2:unexpected "("
x=abc; echo "${x/b/-}"                 | 0:a-c      | 2:Bad substitution            | 0:a-c
source ./lib                           | 0:sourced  | 127:not found                 | 0:sourced
cat <<< hi                             | 0:hi       | 2:redirection unexpected      | 2:unexpected redirection
set -o pipefail; echo ok               | 0:ok       | 2:Illegal option -o pipefail  | 0:ok
f() { local v=1; echo "$v"; }; f       | 0:1        | 0:1                           | 0:1
echo {1..3}                            | 0:1 2 3    | 0:{1..3}                      | 0:{1..3}
echo $'a\tb'                           | 0:a>b      | 0:$a>b                        | 0:a>b
echo hi &> /dev/null; wait; echo after | 0:after    | 0:hi;after                    | 0:after
echo "[$RANDOM]" | tr -s 0-9 N         | 0:[N]      | 0:[]                          | 0:[N]
(exit 0)
```

**왜 그런가**

- ① `[[ ab == a* ]] && echo yes` — **그 줄만 실패하고 다음 줄로 간다**(127). dash 에게 `[[` 는 찾지 못한 명령이다. `source` 도 같다.
- ② `a=(x y)…` — **거기서 스크립트가 끝난다**(2). 구문 오류다.
- ③ `${x/b/-}` — **거기서 끝난다**(2). `Bad substitution` 이다.
- ④ `echo {1..3}` — **0 으로 다른 답을 낸다.** `{1..3}` 이 글자 그대로 나온다.
- ⑤ `echo hi &> /dev/null; wait; echo after` — **0 으로 다른 답을 낸다.** dash 는 `&` 에서 명령을 끊어 `echo hi` 를 백그라운드로 보내고, 남은 `> /dev/null` 을 명령 없는 리디렉션으로 읽는다. `hi` 가 화면에 나온다.
- ⑥ `local` — **그대로 돈다.** `local` 은 표준에 없지만 bash · dash · BusyBox 가 다 받았다.
- 가장 늦게 드러나는 것은 ④ · ⑤ 의 꼴이다. 오류 문구도 0 이 아닌 종료 상태도 없어서 `set -e` 가 잡지 못한다. `$'a\tb'` 와 `$RANDOM` 도 이 꼴이었다.
- 구문 오류가 셋째 줄에 있으면 첫 두 줄은 이미 돈 뒤다. dash 는 명령을 하나씩 읽어 돌리다가 깨진 줄에서 멈춘다. 스크립트는 반쯤 돈 채 끝난다.
- BusyBox 의 `sh` 는 ① 을 받고(`yes`) ② 를 거절했다(2). 같은 `sh` 라는 이름이라도 받는 문법이 다르므로, "`sh` 에서 돌았다"에는 **어느 `sh` 인지**가 붙어야 한다.
- 표준에서의 자리는 줄마다 다르다. `[[` 와 `local` 은 결과를 정하지 않은 자리("the results are unspecified")라 셸마다 달라도 표준을 어긴 것이 아니다. 배열 대입은 표준의 문법으로는 구문 오류다. ④ · ⑤ 는 dash 가 표준대로 읽은 것이고 bash 의 답이 확장이다.

### 4. `echo -e` 는 dash 에서 `-e` 를 글자로 찍고, 옵션 없는 `echo` 의 백슬래시는 반대로 갈린다 — 값은 `printf '%s\n'` 으로 찍는다

**출력**

```text
===== 소스: e4-echo.sh =====
# echo 와 printf — 같은 줄을 세 셸에 주고 나온 바이트를 본다
bytes() { od -An -c | tr -s ' ' | sed 's/^ //'; }
printf '%-26s| %-12s| %-15s| %s\n' '줄' bash dash 'busybox sh'
while IFS= read -r line; do
  printf '%-26s| %-12s| %-15s| %s\n' "$line" "$(bash -c "$line" | bytes)" "$(dash -c "$line" | bytes)" "$(busybox sh -c "$line" | bytes)"
done <<'LIST'
echo -n hi
echo -e 'a\tb'
echo 'a\tb'
v=-n; echo "$v"
v=-n; printf '%s\n' "$v"
printf '%b\n' 'a\tb'
LIST
===== 명령: bash e4-echo.sh  (dash 도 같은 출력) =====
줄                       | bash        | dash           | busybox sh
echo -n hi                | h i         | h i            | h i
echo -e 'a\tb'            | a \t b \n   | - e a \t b \n  | a \t b \n
echo 'a\tb'               | a \ t b \n  | a \t b \n      | a \ t b \n
v=-n; echo "$v"           |             |                | 
v=-n; printf '%s\n' "$v"  | - n \n      | - n \n         | - n \n
printf '%b\n' 'a\tb'      | a \t b \n   | a \t b \n      | a \t b \n
(exit 0)
```

**왜 그런가**

- `echo -e 'a\tb'` — bash 는 `a`, 탭, `b` 를 찍는다. dash 는 `-e a`, 탭, `b` 를 찍는다. dash 의 `echo` 는 `-n` 만 옵션으로 읽어서 `-e` 가 찍을 글이 된다(2번 줄).
- 옵션 없는 `echo 'a\tb'` — bash 는 백슬래시와 `t` 를 글자 그대로 찍고, dash 는 탭으로 바꿔 찍는다(3번 줄). dash 의 `echo` 는 백슬래시 꼴을 늘 푼다.
- `v=-n; echo "$v"` — 세 셸 다 아무것도 찍지 않는다(4번 줄). 값이 옵션으로 읽혀 사라졌다.
- 표준은 첫 인자가 `-` 뒤에 `e` · `E` · `n` 만 이어진 꼴이거나 인자에 백슬래시가 들어 있으면 "the results are implementation-defined" 라고 적는다. 세 줄이 다 그 자리다.
- 어디서나 같은 꼴은 `printf '%s\n' "$v"` 다. 세 셸이 같은 바이트(`-n` 과 줄바꿈)를 냈다(5번 줄). 표준도 "New applications are encouraged to use printf instead of echo." 라고 적는다.
- `%b` 는 값 속의 백슬래시 꼴을 **풀어서** 찍고 싶을 때만 쓴다(6번 줄 — 탭이 됐다). 값을 그대로 찍을 때는 `%s` 다.

### 5. 실행하지 않는다 — 3 · 4 · 5번째 줄에 넷이 붙고, `[[` 와 `echo -e` 의 둘이 `#!/bin/sh` 때문이다

**출력**

```text
===== 소스: e5-shellcheck.sh =====
# shellcheck — 스크립트를 돌리지 않고 읽는다
cd w
printf '%s\n' '#!/bin/sh' 'dir=$1' 'if [[ -d $dir ]]; then' '  cd $dir' '  echo -e "in:\t$(pwd)"' 'fi' > deploy.sh
shellcheck deploy.sh; echo "shellcheck deploy.sh -> $?"
===== 명령: bash e5-shellcheck.sh  (dash 도 같은 출력) =====

In deploy.sh line 3:
if [[ -d $dir ]]; then
   ^-----------^ SC3010 (warning): In POSIX sh, [[ ]] is undefined.


In deploy.sh line 4:
  cd $dir
  ^-----^ SC2164 (warning): Use 'cd ... || exit' or 'cd ... || return' in case cd fails.
     ^--^ SC2086 (info): Double quote to prevent globbing and word splitting.

Did you mean:
  cd "$dir" || exit


In deploy.sh line 5:
  echo -e "in:\t$(pwd)"
       ^-- SC3037 (warning): In POSIX sh, echo flags are undefined.

For more information:
  https://www.shellcheck.net/wiki/SC2164 -- Use 'cd ... || exit' or 'cd ... |...
  https://www.shellcheck.net/wiki/SC3010 -- In POSIX sh, [[ ]] is undefined.
  https://www.shellcheck.net/wiki/SC3037 -- In POSIX sh, echo flags are undef...
shellcheck deploy.sh -> 1
(exit 0)
```

**왜 그런가**

- shellcheck 는 스크립트를 **실행하지 않고 읽는다**(정적 검사). `deploy.sh` 는 인자가 있어야 도는 파일인데 검사는 인자 없이 끝났다.
- 경고는 3번째 줄(`[[`) · 4번째 줄(`cd $dir` 에 둘) · 5번째 줄(`echo -e`)에 붙었다.
- **첫 줄이 `#!/bin/sh` 라서 나온 것** — `SC3010`(In POSIX sh, [[ ]] is undefined)과 `SC3037`(In POSIX sh, echo flags are undefined). 3000번대의 이식성 경고다.
- **bash 스크립트였어도 나올 것** — `SC2164`(`cd` 가 실패할 때를 받지 않았다)와 `SC2086`(따옴표 없는 변수). 셸과 무관한 함정이다.
- 등급은 무거운 차례로 `error` · `warning` · `info` · `style` 이다. 이 출력에는 `warning` 셋과 `info` 하나가 있다.
- 종료 상태는 1 이다. 0 은 "문제없이 다 읽었다", 1 은 "다 읽었고 문제가 있다", 2 는 "읽지 못한 파일이 있다"다. 가장 낮은 등급 하나만 있어도 1 이다.

### 6. 지시문 → 첫 줄 → 확장자의 차례다 — 그리고 shellcheck 의 `sh` 는 이 시스템의 `sh` 가 아니라 표준의 `sh` 다

**출력**

```text
===== 소스: e6-dialect.sh =====
# 어느 셸의 규칙으로 읽는가 — 첫 줄 · 지시문 · -s (찍는 것은 "등급:번호")
cd w
printf '%s\n' 'f() { local x=$1; if [[ $x == a* ]]; then echo "${x^^}"; fi; }' > lib
{ echo '#!/bin/sh'; cat lib; } > a.sh
{ echo '#!/usr/bin/env bash'; cat lib; } > b.sh
{ echo '# shellcheck shell=sh'; cat lib; } > c.sh
printf '%s\n' '#!/bin/sh' 'set -o pipefail' 'true | true' > p.sh
codes() { shellcheck -f gcc "$@" | sed -E 's/^[^ ]+ ([a-z]+): .*\[(SC[0-9]+)\]$/\1:\2/' | tr '\n' ' '; }
echo "1 lib (첫 줄이 없다)        -> $(codes lib)"
echo "2 a.sh (#!/bin/sh)          -> $(codes a.sh)"
echo "3 b.sh (#!/usr/bin/env bash) -> $(codes b.sh)"
echo "4 c.sh (shell=sh 지시문)    -> $(codes c.sh)"
echo "5 -s bash a.sh              -> $(codes -s bash a.sh)"
echo "6 -s dash a.sh              -> $(codes -s dash a.sh)"
shellcheck p.sh;         echo "7 shellcheck p.sh          -> $?"
shellcheck -s dash p.sh; echo "8 shellcheck -s dash p.sh  -> $?"
sh p.sh;                 echo "9 sh p.sh                  -> $?"
===== 명령: bash e6-dialect.sh  (dash 도 같은 출력) =====
1 lib (첫 줄이 없다)        -> error:SC2148 
2 a.sh (#!/bin/sh)          -> warning:SC3043 note:SC2086 warning:SC3010 warning:SC3014 warning:SC3059 
3 b.sh (#!/usr/bin/env bash) -> 
4 c.sh (shell=sh 지시문)    -> warning:SC3043 note:SC2086 warning:SC3010 warning:SC3014 warning:SC3059 
5 -s bash a.sh              -> 
6 -s dash a.sh              -> error:SC3010 error:SC3014 error:SC3059 
7 shellcheck p.sh          -> 0
8 shellcheck -s dash p.sh  -> 0
p.sh: 2: set: Illegal option -o pipefail
9 sh p.sh                  -> 2
(exit 0)
```

**왜 그런가**

- shellcheck 는 셸을 파일의 `shell` 지시문 · 첫 줄(`#!`) · 확장자(`.bash` · `.bats` · `.dash` · `.ksh`)의 차례로 정한다. `-s 셸` 을 주면 그것이 앞선다.
- 첫 줄도 지시문도 없는 파일에는 `SC2148`(error)을 낸다. 어느 셸인지 몰라 조언이 맞지 않을 수 있다는 뜻이다(1번 줄 — 파일 이름이 `.bash` 처럼 셸을 알려 주면 나오지 않는다).
- `#!/bin/sh` 인 `a.sh` 를 `-s bash` 로 검사하면 한 줄도 나오지 않는다(5번 줄). bash 의 규칙으로 읽으면 `[[` · `==` · `${x^^}` · `local` 은 틀린 것이 아니기 때문이다. 이 옵션을 늘 붙여 쓰면 `#!/bin/sh` 스크립트의 **배시즘이 통째로 가려진다.**
- `-s sh` 의 `sh` 는 표준의 `sh` 다. `local` 은 표준에 없으므로 경고한다(`SC3043`). `-s dash` 는 dash 라는 구현을 기준으로 삼고, dash 는 `local` 을 받으므로 경고하지 않는다(6번 줄 — 나머지는 error 로 올라간다).
- `set -o pipefail` 은 POSIX.1-2024 에 들어왔고, shellcheck 0.12.0 은 그에 맞춰 `sh` 에서 이 줄을 경고하지 않는다(7번 줄 — 0).
- 이 PC의 `sh` 는 dash 0.5.12 이고 이 옵션을 모른다. `Illegal option -o pipefail` 을 찍고 2 로 끝났다(9번 줄).
- 둘이 어긋나는 것은 shellcheck 가 말하는 `sh` 가 "POSIX sh (not the system's)" 이기 때문이다. **표준에 있는가**와 **내 `sh` 가 받는가**는 다른 물음이고, shellcheck 는 앞의 것만 답한다. `-s dash` 로도 경고가 없었다(8번 줄) — dash 는 0.5.13 의 소스부터 이 옵션이 있고, 검사는 내 dash 의 판을 묻지 않는다.

### 7. 경고는 둘째 `ls` 에 남는다 — 지시문은 다음 명령 하나에 걸리고, 첫 명령 앞에 두면 파일 전체에 걸린다

**출력**

```text
===== 소스: e7-suppress.sh =====
# 경고를 끄는 법과 그 범위 — 지시문 · -S · .shellcheckrc
cd w
printf '%s\n' '#!/bin/sh' 'opts="-l -d"' '# shellcheck disable=SC2086' 'ls $opts /' 'ls $opts /tmp' 'cd /tmp' > s.sh
shellcheck -f gcc s.sh;             echo "1 shellcheck s.sh       -> $?"
shellcheck -f gcc -S warning s.sh;  echo "2 -S warning            -> $?"
shellcheck -f gcc -S error s.sh;    echo "3 -S error              -> $?"
echo 'disable=SC2086,SC2164' > .shellcheckrc
shellcheck -f gcc s.sh;             echo "4 .shellcheckrc 를 둔 뒤 -> $?"
===== 명령: bash e7-suppress.sh  (dash 도 같은 출력) =====
s.sh:5:4: note: Double quote to prevent globbing and word splitting. [SC2086]
s.sh:6:1: warning: Use 'cd ... || exit' or 'cd ... || return' in case cd fails. [SC2164]
1 shellcheck s.sh       -> 1
s.sh:6:1: warning: Use 'cd ... || exit' or 'cd ... || return' in case cd fails. [SC2164]
2 -S warning            -> 1
3 -S error              -> 0
4 .shellcheckrc 를 둔 뒤 -> 0
(exit 0)
```

**왜 그런가**

- 지시문은 **바로 다음 명령 하나**에만 걸린다. 4번째 줄의 `ls $opts /` 는 조용하고, 5번째 줄의 `ls $opts /tmp` 에는 `SC2086` 이 그대로 나왔다(1번 줄).
- 같은 지시문을 `#!` 바로 아래, 첫 명령 앞으로 옮기면 **파일 전체**에 걸린다. 두 `ls` 가 다 조용해진다. 한 줄을 끄려다 파일을 끄게 된다.
- `-S warning` 은 `warning` 이상만 본다. `info` 인 `SC2086` 이 빠지고 `SC2164` 만 보이며 종료 상태는 1 이다(2번 줄).
- `-S error` 는 아무것도 보이지 않고 종료 상태는 **0** 이다(3번 줄). 경고가 남아 있는데도 통과다.
- 종료 상태는 "문제가 있는가"가 아니라 "**보이는 문제가 있는가**"를 따른다. 병합 전 검사에 `-S error` 를 걸면 따옴표 없는 변수도 받지 않은 `cd` 도 초록불로 지나간다.
- `.shellcheckrc` 는 검사할 스크립트의 폴더와 그 위의 폴더들에서 찾고, 없으면 홈의 `~/.shellcheckrc` 와 `$XDG_CONFIG_HOME/shellcheckrc` 를 본다. 그 안의 `키=값` 은 파일 전체의 지시문으로 읽힌다(4번 줄 — `disable=SC2086,SC2164` 로 0 이 됐다).

### 8. dash 에서는 `sh -c` 속의 `[[` 와 `sed -i ''` 가, BusyBox 에서는 `grep -P` 와 `sed -i ''` 가 실패한다 — 검사는 문자열 속의 코드와 이 도구의 옵션들을 보지 못한다

**출력**

```text
===== 소스: e8-limits.sh =====
# shellcheck 가 보지 못하는 것 — 도구의 옵션 · 글 속의 코드
cd w; echo a1 > data
cat > clean.sh <<'SCRIPT'
#!/bin/sh
f=$1
if grep -q -P '\d' "$f"; then echo "1 has a digit"; else echo "1 grep -P -> $?"; fi
if sh -c '[[ -s $1 ]]' sh "$f"; then echo "2 not empty"; else echo "2 [[ in a string -> $?"; fi
if sed -i '' 's/1/2/' "$f"; then echo "3 edited"; else echo "3 sed -i '' -> $?"; fi
SCRIPT
shellcheck clean.sh;                  echo "shellcheck clean.sh -> $?"
sh clean.sh data 2>/dev/null;         echo "sh clean.sh         -> $?"
busybox sh clean.sh data 2>/dev/null; echo "busybox sh clean.sh -> $?"
printf '%s\n' '#!/bin/sh' 'if [[ -d / ]]; then echo yes; fi' 'x=abc; echo "${x^^}"' > b.sh
dash -n b.sh;  echo "dash -n b.sh -> $?"
dash b.sh;     echo "dash b.sh    -> $?"
===== 명령: bash e8-limits.sh  (dash 도 같은 출력) =====
shellcheck clean.sh -> 0
1 has a digit
2 [[ in a string -> 127
3 sed -i '' -> 2
sh clean.sh         -> 0
1 grep -P -> 2
2 not empty
3 sed -i '' -> 1
busybox sh clean.sh -> 0
dash -n b.sh -> 0
b.sh: 2: [[: not found
b.sh: 3: Bad substitution
dash b.sh    -> 2
(exit 0)
```

**왜 그런가**

- `sh` 가 dash 이고 도구가 GNU 인 곳 — 둘째 줄(`[[` — 127)과 셋째 줄(`sed -i ''` — 2)이 실패했다. `grep -P` 는 GNU grep 의 확장이라 됐다.
- BusyBox 의 `sh` — 첫째 줄(`grep -P` — 2)과 셋째 줄(`sed -i ''` — 1)이 실패했다. BusyBox 의 `sh` 는 `[[` 를 받아서 둘째 줄은 됐다.
- 두 곳 다 스크립트의 종료 상태는 0 이다. 실패가 `if` 의 조건 자리에 있었다.
- **`[[` 를 보지 못한 까닭** — 그것은 `sh -c` 에 건넨 **문자열 안**에 있다. shellcheck 는 문자열을 문자열로만 본다. `eval` 에 넘기는 글 · 원격 셸에 건네는 명령 · 변수에 담아 둔 명령이 다 같다.
- **`grep -P` 와 `sed -i ''` 를 보지 못한 까닭** — 그것은 셸의 문법이 아니라 **외부 도구의 옵션**이다. shellcheck 0.12.0 은 이 두 줄에 아무 말도 하지 않았다. `-P` 는 GNU grep 의 확장이고, `-i ''` 는 FreeBSD 의 꼴이다.
- `dash -n` 은 **구문만** 본다. `[[` 는 dash 에게 명령의 이름이고, 그 이름의 명령이 있는지는 돌 때 찾는다. `${x^^}` 도 펼칠 때 틀린다. 그래서 `-n` 은 0 이고 돌리면 `Bad substitution` 에서 2 로 끝난다.
- 배열 대입은 dash 에서 구문 오류라 `dash -n` 이 잡는다. 그러나 `bash -n` 은 bash 의 구문으로 읽으므로 통과시킨다. 구문 검사는 **대상 셸**로 해야 뜻이 있다.
- 검사가 조용한 스크립트에는 **대상 셸에서 실제로 돌려 보는 일**을 더한다. `sh` 가 dash 인 곳과 BusyBox 인 곳이 대상이면 둘 다에서 돌린다. 데비안 정책 문서도 `checkbashisms` 로 검사하거나 다른 셸로 돌려 보라고 적고, 확신이 없으면 `/bin/bash` 를 쓰라고 적는다.

### 9. ① POSIX 보장 ② 구현(bash) ③ 구현(dash) ④ 구현(shellcheck) ⑤ 이 PC의 관찰

- ① **POSIX 보장** — `echo` 의 OPERANDS 가 "the results are implementation-defined" 라고 적는다. "달렸다"는 것까지가 표준이 보장하는 것이다.
- ② **구현(bash)** — bash 의 매뉴얼이 적는 bash 의 동작이다("When invoked as sh, bash enters posix mode"). 표준은 `sh` 가 어느 프로그램인지를 정하지 않는다.
- ③ **구현(dash)** — 표준이 구현에 맡긴 자리에서 dash 가 고른 동작이다. dash 의 매뉴얼은 `echo [-n] args...` 만 적는다. bash 와 BusyBox 는 `-e` 를 옵션으로 읽었다.
- ④ **구현(shellcheck)** — shellcheck(1) 이 적는 이 도구의 규칙이다("in that order").
- ⑤ **이 PC의 관찰** — 배포판이 `/bin/sh` 를 무엇에 이었는가에 달렸다. 표준은 `sh` 가 `/bin/sh` 에 있다는 것조차 기대지 말라고 적는다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` · `readlink /bin/sh` · `busybox` · `shellcheck --version` | bash 5.2.21 · dash 0.5.12 · `sh` 는 dash · BusyBox 1.36.1 · shellcheck 0.12.0 | 「실행 환경」 |
| 누가 읽는가(`e1-who.sh`) | `bash` · `dash` | 3 · 4번 줄이 다르다(`. 파일` 과 첫 줄 없는 파일은 부른 셸을 따른다) | 1 |
| POSIX 모드(`e2-posix-mode.sh`) | 〃 | 둘 다 같은 출력 | 2 |
| 세 셸(`e3-three-shells.sh`) | 〃 | 둘 다 같은 출력 | 3 |
| `echo`(`e4-echo.sh`) | 〃 | 둘 다 같은 출력 | 4 |
| 첫 검사(`e5-shellcheck.sh`) | 〃 | 둘 다 같은 출력 | 5 |
| 셸 정하기(`e6-dialect.sh`) | 〃 | 둘 다 같은 출력 | 6 |
| 끄기(`e7-suppress.sh`) | 〃 | 둘 다 같은 출력 | 7 |
| 한계(`e8-limits.sh`) | 〃 | 둘 다 같은 출력 | 8 |
| BusyBox 의 `[[` 패턴 · `-s busybox` 의 SC2330 / 구문 오류 앞의 줄 / 선택 검사의 수와 SC2310 / 종료 상태 2 · 3 · 4 / `-f diff` · `json1` · `gcc` 의 등급 이름 / `-x` 와 SC1091 / `sh` 로 불린 bash 의 `echo` 와 `xpg_echo` / `-s dash` 와 `local` / `.sh` · `.bash` 확장자 / `$'…'` / `env` 로 부른 첫 줄 없는 파일 / `dash -n` 과 배열 / 첫 명령 앞의 지시문 / SC2155 / `--norc`(`v-more.sh`) | `bash` | 정리 글에 적은 대로 | 정리 글 (1) ~ (8)절 · 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| `sh` 가 어느 셸인가 | **배포판**(이 PC는 dash) |
| 첫 줄 없는 파일을 읽는 셸 | **부른 쪽**(bash 는 자기 자신 · dash 와 `env` 는 bash 가 아닌 셸) |
| `[[` · `source` · `${x/…}` · `$'…'` · `&>` 를 받는가 | **셸**(bash · BusyBox 는 받고 dash 0.5.12 는 받지 않는다) |
| `echo` 의 `-e` · 백슬래시 | **셸**(dash 는 `-n` 만 읽고 백슬래시 꼴을 늘 푼다) |
| `set -o pipefail` 을 `sh` 가 받는가 | **셸의 판**(dash 0.5.12 는 거절) |
| shellcheck 가 내는 번호와 등급 | **판**(0.12.0) |
| `grep -P` · `sed -i ''` | **도구의 구현**(GNU · BusyBox · FreeBSD) |

## 실행 환경

이 파일의 출력은 **bash 5.2.21 · dash 0.5.12 · BusyBox 1.36.1 · shellcheck 0.12.0 · Ubuntu 24.04.5 LTS** 에서 환경 변수를 비우고(`env -i`) `PATH` · `LC_ALL=C` · `HOME` 셋만 준 채 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다.\
★ **근거로 읽을 항목** — 읽은 셸 · 종료 상태의 수 · 나온 바이트 · shellcheck 의 번호와 등급. **근거로 읽지 않을 항목** — 오류 문구의 글자 · 다른 판의 shellcheck 가 낼 번호의 목록.
