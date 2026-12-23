# shell/syntax/10 — POSIX sh 와 Bash · shellcheck — 정리 (힌트)

## 이 갈래가 쓰는 세 층

01 ~ 09번 주제는 줄마다 "bash 에서는 되고 `sh` 에서는 안 된다"를 따로따로 보았다 — `[[`(03번) · `&>` 와 `<<<`(04번) · 배열(05번) · `local`(06번) · `pipefail`(07번) · 시그널에 도는 EXIT 트랩(08번) · `sed -i`(09번). 흩어진 그 줄들 뒤에 남은 물음이 둘이다.
이 주제는 그 둘을 맡는다 — **내 스크립트는 어느 셸이 읽는가, 그리고 그 셸에서 돌지 않을 줄을 돌려 보기 전에 어떻게 찾는가.** 앞쪽이 이식성(portability — 다른 셸 · 다른 시스템에서도 같은 뜻으로 도는 것)이고 뒤쪽이 정적 검사다.
기능 하나하나의 규칙은 앞 주제를 가리키고 다시 쓰지 않는다([목록](../README.md)). 찾은 파일을 커널이 실행하는 쪽(`execve` 와 첫 줄의 `#!`)은 [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) 다. 이 갈래의 마지막 주제라 뒤로 넘기는 것은 없다.

세 층의 뜻은 01번 주제와 같다. 이 주제에서는 「구현」 층에 셸(bash · dash · BusyBox 의 `sh`)과 검사 도구(shellcheck)가 함께 선다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)의 셸 명령 언어와 `sh` · `echo` 가 정한 것 | 표준 원문 인용 |
| **구현(셸 · 도구)** | bash · dash · BusyBox · shellcheck 가 그렇게 하는 것. 표준에 없거나 표준이 열어 둔 자리다 | 그 구현의 매뉴얼 + 실행 출력 |
| **이 PC의 관찰** | 이 배포판 · 이 판에서 이번에 본 것 | 실행 출력 |

## 이 판

```text
===== 명령: bash --version | head -1 =====
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
===== 명령: dpkg -s dash | grep Version ; readlink /bin/sh =====
Version: 0.5.12-6ubuntu5
dash
===== 명령: busybox | head -1 =====
BusyBox v1.36.1 (Ubuntu 1:1.36.1-6ubuntu3.1) multi-call binary.
===== 명령: shellcheck --version | sed -n 2p =====
version: 0.12.0
===== 명령: lsb_release -ds =====
Ubuntu 24.04.5 LTS
```

shellcheck 는 배포판의 꾸러미가 아니라 공식 저장소가 내놓은 v0.12.0(2026-12-02)의 리눅스 x86_64 실행 파일을 받아 PATH 앞에 두고 썼다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 종료 상태 · 출력의 글 · shellcheck 의 번호와 등급 | 달라지지 않음 | 같은 셸 · 같은 판이면 같다 |
| `sh` 가 어느 셸인가 | **시스템에 따라 다르다** | (1)절 — 이 PC는 dash 다. 그래서 `sh …` 줄의 결과는 이 PC의 것이다 |
| shellcheck 가 내는 번호의 목록 | **판에 따라 다르다** | (6)절 — 0.12.0 은 `pipefail` 과 `$'…'` 를 `sh` 에서 경고하지 않는다 |

「이 판」 뒤의 출력은 환경 변수를 비우고(`env -i`) `PATH` · `LC_ALL=C` · `HOME` 셋만 준 채 돌렸다. 스크립트는 `w/` 라는 빈 폴더가 있는 곳에서 시작한다.

## 한눈에 — 쉽게 말하면

**`sh` 는 프로그램 하나의 이름이 아니라 "표준의 셸"이라는 자리의 이름이고, 그 자리에 앉은 셸은 시스템마다 다르다. bash 는 그 표준에 기능을 얹은 셸이다. 그래서 bash 에서 쓴 스크립트는 `sh` 가 읽는 날 틀린다. shellcheck 는 스크립트를 돌리지 않고 읽어서, 정해 준 셸에 없는 문법을 줄 번호와 함께 알려 준다.**

| 비유 | 실체 |
|---|---|
| 어디서나 통하게 정해 둔 표준어와, 거기에 그 지방의 말을 더해 쓰는 사람 | POSIX 의 셸 명령 언어와 bash(배열 · `[[` · `<<<` …) |
| 창구에 "표준어 담당"이라 적혀 있지만 앉은 사람은 지점마다 다르다 | `/bin/sh` 가 가리키는 셸(dash · bash · BusyBox) |
| 보내기 전에 글을 읽고 표준어가 아닌 낱말에 밑줄을 긋는 사람 | shellcheck |

> **정적 검사(static analysis)** — 프로그램을 돌리지 않고 글만 읽어서 틀린 자리를 찾는 것.\
> 예: shellcheck 는 `cd $dir` 를 읽고 "따옴표가 없다"를 알려 준다. `$dir` 에 실제로 무엇이 들었는지는 모른다.

> **배시즘(bashism)** — bash 에는 있고 POSIX 의 `sh` 에는 없는 문법을 `#!/bin/sh` 스크립트에 쓴 것.\
> 예: `[[ … ]]` · 배열 · `<<<` · `${x^^}`. 데비안 정책 문서는 이것을 찾는 도구로 `checkbashisms` 를 든다.

## 이 주제가 답하려는 질문

1. 같은 파일을 `./f` 와 `sh f` 로 부르면 읽는 셸이 어떻게 달라지고, bash 를 `sh` 로 부르면 bash 의 확장이 꺼지는가.
2. `sh` 에 없는 문법은 어떤 꼴로 틀리는가 — 멈추는 것과 조용히 다른 답을 내는 것은 어떻게 다른가.
3. shellcheck 는 무엇을 기준으로 경고하고, 통과한 스크립트에 남는 위험은 무엇인가.

## 동작 방식

### (1) 이 파일을 누가 읽는가 — 첫 줄(#!)과 부르는 법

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

- **파일을 직접 실행하면 첫 줄의 `#!` 뒤에 적힌 프로그램이 읽는다**(1번 줄). 이 일은 셸이 아니라 커널이 한다. execve(2): 첫 줄이 `#!interpreter [optional-arg]` 이면 커널이 `interpreter [optional-arg] pathname arg...` 를 실행한다. 표준의 셸 언어는 이 줄을 정하지 않는다 — 첫 줄이 `#!` 로 시작하면 "the results are unspecified"(XCU 2.1).
- ★ **`sh 파일` 로 부르면 첫 줄은 주석일 뿐이다**(2번 줄). `#!/bin/bash` 라고 적힌 파일을 dash 가 읽었다. 그리고 **종료 상태가 0 이다.** dash 에 `[[` 라는 명령은 없어서 127 로 실패했지만, 그 자리가 `if` 의 조건이라 "거짓"으로 읽히고 스크립트는 할 일을 건너뛴 채 성공으로 끝났다(조건 자리의 실패는 [03번 주제](../03-exit-status-and-conditionals/2-summary.md)).
- `. 파일` 은 **지금의 셸**이 읽는다(3번 줄 — 06번 주제). bash 에서 부르면 bash 가, dash 에서 부르면 dash 가 읽는다(dash 의 다른 줄).
- 첫 줄이 없는 파일은 부른 셸에 따라 갈렸다(4번 줄 — bash 는 bash 로, dash 는 bash 가 아닌 셸로). 커널은 이런 파일을 실행하지 못하고(`ENOEXEC`), 표준은 그때 셸이 "a command equivalent to having a shell invoked with the pathname resulting from the search as its first operand" 를 실행하게 한다(XCU 2.9.1.4). 어느 셸인가는 적지 않았다. bash 는 자기 자신으로 읽는다(매뉴얼: "the shell creates a new instance of itself to execute it"). 같은 파일을 `env` 로 부르면 bash 안에서도 bash 가 아닌 셸이 읽었다(`v-more.sh`). **읽을 셸을 정하려면 첫 줄을 적는다.**
- `sh` 가 어디에 있고 무엇인가도 정해져 있지 않다. 표준: "the standard PATH to the shell cannot be assumed to be either /bin/sh or /usr/bin/sh". 이 PC에서는 `/bin/sh` 가 dash 로 가는 링크다. 데비안 정책 문서(4.7.4.1)는 스크립트가 `/bin/sh` 에 기대도 되는 것을 "implements the POSIX.1-2017 Shell Command Language" 에 몇 가지(`echo -n` · `local` · `test` 의 `-a` · `-o` 등)를 더한 데까지로 적는다.

### (2) ★ bash 를 sh 로 부르면 — POSIX 모드는 확장을 끄지 않는다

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

- `sh` 가 bash 로 가는 링크인 시스템에서 `sh` 는 bash 다. bash 는 이름을 보고 모드를 바꾼다. 매뉴얼: "When invoked as sh, bash enters posix mode after the startup files are read." 3번 줄에서 `posix` 옵션이 켜져 있다.
- **그런데 배열과 `[[` 와 `${a[*]^^}` 가 그대로 돈다**(2 · 3번 줄). POSIX 모드는 bash 가 표준과 **다르게 하는 자리**를 표준 쪽으로 맞출 뿐이다. 웹의 설명서(5.3): "changing the behavior to match that specified by POSIX in areas where the Bash default differs". 표준에 없는 문법을 거절하는 모드가 아니다. 바뀌는 자리의 예는 01번 주제 (3)절(특수 내장 명령과 함수의 차례) · 07번 주제 (4)절(치환 안의 `-e`) · 08번 주제 (6)절(`wait` 의 127)에 있다.
- 같은 줄을 dash 는 구문 오류로 거절했다(4번 줄).
- 그래서 **"`bash --posix` 로 돌려 보았다"와 "`sh` 가 bash 인 시스템에서 잘 돌았다"는 `sh` 에서 돈다는 근거가 못 된다.** `#!/bin/sh` 에 bash 의 문법을 쓴 스크립트는 `sh` 가 bash 인 곳에서는 조용히 돌다가 `sh` 가 dash 인 곳으로 옮긴 날 틀린다.

### (3) ★ 같은 줄을 세 셸에 — 멈추거나, 조용히 다른 답을 낸다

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

- 표준에서 이 줄들의 자리는 하나가 아니다. `[[` 는 예약어로 읽힐 수 있고 그때 "the results are unspecified" 다(XCU 2.4). `local` · `source` 는 그 이름의 명령을 부르면 결과가 정해지지 않은 이름의 표에 있다(XCU 2.9.1.4). 이 셋은 셸마다 달라도 표준을 어긴 것이 아니다. 배열 대입과 `<<<` 는 표준의 문법(XCU 2.10)에 없는 구문 오류이고, 비대화형 셸은 구문 오류에서 끝나야 한다(2.8.1). `&>` 는 표준의 문법으로는 `&` 와 `>` 이고 `{1..3}` 은 보통 글자다 — **여기서는 0 으로 다른 답을 낸 dash 가 표준대로다.** dash 에서 틀리는 꼴은 셋으로 갈린다.
- **① 그 줄만 실패하고 다음 줄로 간다(127).** dash 에게 `[[` 와 `source` 는 찾지 못한 명령일 뿐이다. `set -e` 가 없으면 스크립트는 계속 돌고, 조건 자리에서는 "거짓"으로 읽힌다((1)절의 2번 줄).
- **② 거기서 스크립트가 끝난다(2).** 배열 · `<<<` 는 구문 오류이고 `${x/b/-}` 는 `Bad substitution` 이다. 그 앞의 줄은 이미 돈 뒤다 — `echo before` 다음 줄에 배열 대입을 둔 파일은 `before` 를 찍고 2 로 끝났다(`v-more.sh`). 반쯤 돈 채 멈춘다.
- ★ **③ 종료 상태는 0 인데 답이 다르다.** `{1..3}` 과 `$'a\tb'` 는 글자 그대로 나왔고, `&>` 는 `echo hi` 를 백그라운드로 보낸 뒤 빈 명령의 출력을 `/dev/null` 로 돌려 `hi` 가 화면에 나왔으며([04번 주제](../04-pipes-redirection-and-file-descriptors/2-summary.md)), `$RANDOM` 은 빈 글이었다. 오류 문구도 0 이 아닌 종료 상태도 없어서 `set -e` 로도 잡히지 않는다. 세 꼴 가운데 가장 늦게 드러난다.
- **`sh` 가 무엇이냐에 따라 틀리는 줄이 다르다.** BusyBox 의 `sh` 는 `[[` · `source` · `${x/b/-}` · `$'…'` · `&>` 를 받았고 배열과 `<<<` 는 거절했다. "`sh` 에서 돌았다"는 말에는 어느 `sh` 인지가 붙어야 한다.
- `local` 은 표준에 없지만 세 셸에서 다 돌았다. 표준 밖이라고 다 깨지는 것은 아니다 — 어디까지 기댈지는 대상 시스템이 정한다(데비안의 `/bin/sh` 는 `local` 을 받아야 한다 — (1)절).

### (4) echo 와 printf — 표준이 정하지 않은 자리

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

- 배시즘이 아닌데도 갈리는 자리다. `echo` 는 표준에 있는 명령이지만, 표준이 그 동작의 일부를 정하지 않았다: 첫 인자가 `-` 뒤에 `e` · `E` · `n` 만 이어진 꼴이거나 인자에 백슬래시가 들어 있으면 "the results are implementation-defined". (표준의 XSI 확장을 따르는 시스템에는 정해 두었다 — `-n` · `-e` 도 글로 찍고 백슬래시 꼴은 푼다. 세 셸 다 `-n` 을 옵션으로 읽으므로 그대로는 아니다.)
- **`echo -e` 는 dash 에서 `-e` 라는 글자를 찍는다**(2번 줄). dash 의 `echo` 는 `-n` 만 옵션으로 읽는다(매뉴얼의 꼴이 `echo [-n] args...` 다).
- **백슬래시는 반대로 갈린다**(3번 줄). dash 의 `echo` 는 옵션 없이도 `\t` 를 탭으로 바꾸고, bash 와 BusyBox 는 글자 그대로 둔다. 경로나 정규식처럼 백슬래시가 든 값을 `echo "$v"` 로 찍으면 셸에 따라 값이 바뀐다.
- **값이 `-n` 이면 세 셸 다 아무것도 찍지 않는다**(4번 줄). `echo "$v"` 는 값이 옵션처럼 생긴 날 값을 잃는다.
- 표준의 답은 `printf` 다. "New applications are encouraged to use printf instead of echo." `printf '%s\n' "$v"` 는 세 셸에서 같은 바이트를 냈다(5번 줄). 백슬래시 꼴을 풀고 싶을 때만 `%b` 를 쓴다(6번 줄).

### (5) ★ shellcheck — 돌리지 않고 읽어서 찾는다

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

- shellcheck 는 "a static analysis and linting tool for sh/bash scripts" 다(shellcheck(1)). **스크립트를 실행하지 않는다** — `deploy.sh` 는 인자 없이는 돌 수 없는 파일인데 검사는 끝났다.
- 줄마다 **줄 번호 · 가리키는 자리(`^--^`) · 번호(`SC` 와 네 자리 수) · 등급 · 한 줄 설명**이 나온다. 번호마다 까닭과 고친 꼴을 적은 위키 쪽이 있고, 고칠 꼴을 아는 것은 `Did you mean:` 으로 보여 준다(`-f diff` 는 그것을 `patch` 에 넣을 수 있는 꼴로 낸다 — `v-more.sh`).
- 경고는 두 갈래다. **이식성** — `SC3010`(`[[`) · `SC3037`(`echo -e`)처럼 "In POSIX sh, … undefined" 로 시작하는 3000번대는 첫 줄이 `#!/bin/sh` 라서 나왔다. **셸과 무관한 함정** — `SC2086`(따옴표 없는 변수 — [02번 주제](../02-quoting-and-expansion-order/2-summary.md)) · `SC2164`(`cd` 가 실패하면 엉뚱한 폴더에서 다음 줄이 돈다)는 bash 스크립트에서도 나온다.
- 등급은 넷이다. "Valid values in order of severity are error, warning, info and style." `-f gcc` 형식은 `info` 와 `style` 을 둘 다 `note` 로 찍는다(`v-more.sh`).
- **종료 상태가 검사의 답이다.** 0 은 "All files successfully scanned with no issues", 1 은 "with some issues" 다. 읽지 못한 파일은 2, 없는 옵션은 3, 없는 출력 형식은 4 였다(`v-more.sh`). 가장 낮은 등급 하나만 있어도 1 이라서, 병합 전 검사에 그대로 걸면 `info` 한 줄이 빨간불이 된다((7)절).

### (6) ★ 어느 셸의 규칙으로 읽는가 — shellcheck 의 sh 는 표준이다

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

- shellcheck 는 먼저 **이 파일이 어느 셸의 것인지**를 정한다. shellcheck(1): "The default is to deduce the shell from the file's shell directive, shebang, or .bash/.bats/.dash/.ksh extension, in that order." 셋 다 없으면 `SC2148`(error — 어느 셸인지 몰라 조언이 맞지 않을 수 있다)을 낸다(1번 줄). 검사를 그만두는 것은 아니다 — `lib` 의 `[[` 와 `${x^^}` 에 이식성 경고가 없었듯 이번 판은 bash 의 문법을 받는 쪽으로 읽었다. `.sh` 확장자로는 정하지 않는다(`v-more.sh`).
- **같은 몸통에 첫 줄에 따라 다섯 줄이 나오고 한 줄도 나오지 않는다**(2 · 3번 줄). `[[` · `==` · `${x^^}` · `local` 은 bash 스크립트에서는 틀린 것이 아니다. 첫 줄 없이 `.` 으로 읽히는 파일은 지시문 `# shellcheck shell=sh` 로 알린다(4번 줄). `-s` 는 첫 줄보다 앞선다(5번 줄) — 그래서 `-s bash` 를 늘 붙여 돌리면 `#!/bin/sh` 스크립트의 배시즘이 가려진다.
- ★ **`sh` 는 이 시스템의 `sh` 가 아니다.** shellcheck(1): "sh refers to POSIX sh (not the system's), and will warn of portability issues." `-s dash` 는 dash 가 받는 `local` 을 경고하지 않고, 나머지를 warning 이 아니라 error 로 올린다(6번 줄 — "In dash, … is not supported").
- ★ **표준에 있다고 내 `sh` 가 받는 것은 아니다**(7 ~ 9번 줄). `set -o pipefail` 은 POSIX.1-2024 에 들어왔고([07번 주제](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) (5)절) shellcheck 0.12.0 은 그에 맞춰 경고를 뺐다(변경 기록: "SC3040: Support `pipefail` as specified in POSIX.1-2024"). 그런데 이 PC의 `sh`(dash 0.5.12)는 그 줄에서 끝났다. `-s dash` 로도 경고가 없었다. `$'…'` 도 같다(`v-more.sh` — 검사는 통과하고 dash 는 `$` 를 글자로 찍었다). dash 의 소스에는 둘 다 0.5.13 에 있고 0.5.12 에 없다 — 검사는 내 dash 의 판을 묻지 않는다.

### (7) 경고를 끄는 법과 그 범위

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

- 일부러 그렇게 쓴 줄은 **그 줄 위의 지시문**으로 끈다. `$opts` 는 옵션 둘로 나뉘어야 해서 따옴표를 뺀 것이다. 지시문은 바로 다음 명령 하나에만 걸린다 — 4번째 줄의 `ls` 는 조용하고 5번째 줄의 `ls` 는 그대로 걸렸다(1번 줄). shellcheck(1): "they apply to the immediately following command or block".
- **첫 명령보다 앞에 적은 지시문은 파일 전체에 걸린다.** "If they appear before the first command, they are considered file-wide." `#!` 바로 아래에 `disable=SC2086` 을 둔 파일은 두 `ls` 가 다 조용했다(`v-more.sh`). 한 줄을 끄려다 파일을 끄게 되는 자리다.
- `-S 등급` 은 그 등급 아래를 보지 않고, **종료 상태도 보이는 것만 따른다.** `-S warning` 은 `info` 인 `SC2086` 을 뺐고, `-S error` 는 경고가 남아 있는데 0 으로 끝났다(2 · 3번 줄).
- 저장소의 규칙은 `.shellcheckrc` 에 둔다. shellcheck 는 이 파일을 "in the script's directory and each parent directory" 에서 찾아 그 안의 `키=값` 을 파일 전체의 지시문으로 읽는다(4번 줄). 거기 없으면 `~/.shellcheckrc` 와 `$XDG_CONFIG_HOME/shellcheckrc` 를 본다 — 내 홈의 설정이 경고를 가릴 수 있다. `--norc` 를 주면 읽지 않는다(`v-more.sh`).
- 기본으로 꺼져 있는 검사가 있다(`--list-optional` — 0.12.0 에서 12개). `-o check-set-e-suppressed` 를 켜면 `if` 의 조건에서 부른 함수에 `SC2310`("set -e will be disabled")이 나온다(`v-more.sh`) — [07번 주제](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) (3)절의 그 자리다.

### (8) ★ shellcheck 가 보지 못하는 것 — 그 셸에서 돌려 본다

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

- **`clean.sh` 는 검사를 통과했고(0), 두 `sh` 에서 서로 다른 줄이 틀렸다.** 스크립트의 종료 상태는 둘 다 0 이다.
- **문자열 속의 코드는 문자열이다**(2번). `sh -c '…'` 에 건넨 글 안의 `[[` 는 검사하지 않는다. `eval` 에 넘기는 글 · `ssh 호스트 '명령'` 의 명령 · 변수에 담아 둔 명령이 다 같다. dash 는 127 을 냈고 BusyBox 는 통과시켰다.
- **외부 도구의 옵션은 셸의 문법이 아니다**(1 · 3번). shellcheck 0.12.0 은 `grep -P` 와 `sed -i ''` 에 아무 말도 하지 않았다. `grep -P` 는 GNU grep 의 확장이고 이 BusyBox 의 `grep` 에는 없어 2 였고, `sed -i ''` 는 FreeBSD 의 꼴이라 GNU sed 와 BusyBox 의 sed 가 다 실패했다([09번 주제](../09-text-tools-grep-sed-awk-xargs/2-summary.md) (1) · (4)절). 도구의 옵션을 보는 검사가 없지는 않다(`cp -r` 에 `SC2336`). 그래도 이 두 줄처럼 놓치는 것이 있어, 배시즘을 다 걷어내도 도구의 차이는 남는다.
- 값도 보지 못한다. `$f` 가 빈칸을 품을지 · `-n` 일지는 돌 때 정해진다. 그래서 shellcheck 는 값을 모르는 `y=$1` 뒤의 `echo $y` 에 `SC2086` 을 낸다(`x=1` 처럼 파일 안에서 안전함이 보이는 값의 `echo $x` 에는 내지 않았다).
- **`sh -n` 은 구문만 본다.** 표준: "sh -n can be used to check for many syntax errors". `[[` 와 `${x^^}` 가 든 `b.sh` 는 `dash -n` 을 통과하고(0) 돌리면 2 로 끝났다 — dash 에게 `[[` 는 명령의 이름이고, 그 이름이 있는지는 돌 때 찾는다. 배열 대입처럼 구문이 깨지는 줄은 `dash -n` 이 잡았고, 같은 파일을 `bash -n` 은 통과시켰다(`v-more.sh`). 구문 검사에도 **대상 셸**을 써야 한다.
- 남는 길은 **그 셸에서 돌려 보는 것**이다. 데비안 정책 문서도 같은 차례를 적는다: "Checking your script with checkbashisms from the devscripts package or running your script with an alternate shell such as posh may help uncover violations". 그리고 물러설 자리도 적는다: "If in doubt whether a script complies with these requirements, use /bin/bash."

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `#!/bin/sh` · `#!/bin/bash` · `#!/usr/bin/env bash` | 파일을 직접 실행할 때 읽을 프로그램 | 구현(커널) — 표준은 "unspecified" |
| `sh 파일` · `bash 파일` · `. 파일` | 적은 셸이 · 지금의 셸이 읽는다(첫 줄은 주석) | POSIX(`sh` · `.`) — `#!` 로 시작하는 첫 줄을 주석으로 넘기는 것은 구현 |
| `bash --posix` · `set -o posix` · `sh` 라는 이름의 bash | 표준과 다른 동작을 표준 쪽으로(확장은 그대로) | 구현(bash) |
| `sh -n 파일` | 실행하지 않고 구문만 읽는다 | POSIX |
| `printf '%s\n' "$v"` | `echo "$v"` 의 어디서나 같은 꼴 | POSIX |
| `shellcheck 파일` · `-s 셸` · `-S 등급` · `-e 번호` · `-f 형식` · `-o 검사` · `-x` | 정적 검사 · 셸 · 볼 등급 · 뺄 번호 · 출력 형식 · 선택 검사 · `.` 으로 읽는 파일까지 | 구현(shellcheck) |
| `# shellcheck disable=SC2086` · `shell=sh` · `source=경로` | 다음 명령(첫 명령 앞이면 파일 전체)에 거는 지시문 | 구현(shellcheck) |
| `.shellcheckrc` | 폴더와 그 위 폴더에서 찾는 `키=값` 설정 | 구현(shellcheck) |

## 어디서 틀리나

### 1. ★ `#!/bin/sh` 로 시작하고 bash 에서만 돌려 본다

- 내 PC의 `sh` 가 bash 이거나 늘 `bash 파일` 로 불렀다면 배시즘은 드러나지 않는다((1) · (2)절). `sh` 가 dash 인 곳에서 멈추거나 조용히 다른 답을 낸다((3)절).
- 고치는 법 — bash 의 문법을 쓸 것이면 첫 줄을 `#!/bin/bash` 로 적는다. `sh` 로 둘 것이면 shellcheck 를 걸고 dash 로 돌려 본다.

### 2. ★ shellcheck 가 조용하니 어디서나 돈다고 여긴다

- 검사는 셸의 문법을 본다. 도구의 옵션에는 놓치는 것이 있고, 문자열 속의 코드와 돌 때의 값은 보지 못한다((8)절). `sh` 는 표준의 `sh` 라서, 표준에 새로 든 문법을 옛 `sh` 가 받는지도 보지 못한다((6)절).
- 대상 셸에서 실제로 돌리는 검사를 따로 둔다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| `echo` 의 첫 인자가 `-n` · `-e` 꼴이거나 인자에 백슬래시가 있으면 결과가 구현에 달렸다 | **POSIX 보장**(달렸다는 것까지) | `echo` |
| `[[` · `function` 이 예약어로 읽히면 결과가 정해지지 않는다 · 첫 줄의 `#!` 도 정해지지 않는다 | **POSIX 보장**(정하지 않았다는 것까지) | XCU 2.4 · 2.1 |
| 실행 파일의 꼴이 아닌 파일은 셸이 셸 스크립트로 읽는다 | **POSIX 보장** — 어느 셸인가는 구현 | XCU 2.9.1.4 · (1)절 실측 |
| `sh` 로 불린 bash 가 POSIX 모드로 들어가고, 그 모드에서도 배열 · `[[` 가 돈다 | **구현(bash 5.2)** | bash(1) · (2)절 실측 |
| dash 의 `echo` 가 `-n` 만 읽고 백슬래시 꼴을 늘 푼다 | **구현(dash 0.5.12)** | dash(1) · (4)절 실측 |
| `sh` 를 고르면 표준의 `sh` 로 검사한다 · 셸은 지시문 → 첫 줄 → 확장자의 차례로 정한다 · 종료 상태 0 ~ 4 | **구현(shellcheck 0.12.0)** | shellcheck(1) |
| `/bin/sh` 가 dash 다 · `set -o pipefail` 을 검사는 통과시키고 `sh` 는 거절했다 | **이 PC의 관찰** | (6)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 배열 · `[[` · `pipefail` 이 필요하고 bash 가 있는 곳에서만 돈다 | `#!/bin/bash`(또는 `#!/usr/bin/env bash`) | 읽는 셸을 못 박으면 이식성 물음이 사라진다 |
| 어느 `sh` 가 읽을지 모른다(설치 스크립트 · 작은 컨테이너 이미지) | `#!/bin/sh` + shellcheck + 대상 셸에서 돌려 보기 | 검사와 실행이 서로 못 보는 것을 메운다 |
| 값을 찍는다 | `printf '%s\n' "$v"` | `echo` 는 값과 셸에 따라 달라진다 |
| 병합 전 검사에 건다 | `shellcheck` 를 등급을 낮추지 않고, 끄는 것은 줄마다 | `-S error` 는 경고를 통과시킨다 |

## 핵심 문장

- `./f` 는 첫 줄의 `#!` 가, `sh f` 는 `sh` 가 읽는다. `sh` 가 어느 셸인지는 시스템마다 다르다.
- bash 의 POSIX 모드는 표준과 다른 동작을 맞출 뿐 **확장을 끄지 않는다.** bash 로 돌려 본 것은 `sh` 에서 돈다는 근거가 아니다.
- `sh` 에 없는 문법은 **그 줄만 실패하거나(127) · 거기서 끝나거나(2) · 0 으로 다른 답을 낸다.** 셋째가 가장 늦게 드러난다.
- `echo` 는 `-n` · `-e` · 백슬래시에서 셸마다 다르다. 값은 `printf '%s\n'` 으로 찍는다.
- shellcheck 는 돌리지 않고 읽는다. **어느 셸로 읽을지**를 지시문 → 첫 줄 → 확장자로 정하고, `sh` 는 이 시스템의 `sh` 가 아니라 표준의 `sh` 다.
- 검사가 조용해도 **도구의 옵션 · 문자열 속의 코드 · 값 · 내 `sh` 의 판**은 남는다. 그 셸에서 돌려 본다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 10번)
- [`../03-exit-status-and-conditionals`](../03-exit-status-and-conditionals/2-summary.md) · [`../04-pipes-redirection-and-file-descriptors`](../04-pipes-redirection-and-file-descriptors/2-summary.md) · [`../05-variables-arrays-and-parameter-expansion`](../05-variables-arrays-and-parameter-expansion/2-summary.md) · [`../06-functions-subshells-and-scope`](../06-functions-subshells-and-scope/2-summary.md) · [`../07-strict-mode-errexit-pipefail-nounset`](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) · [`../09-text-tools-grep-sed-awk-xargs`](../09-text-tools-grep-sed-awk-xargs/2-summary.md) — `[[` · `&>` 와 `<<<` · 배열과 `${x/…}` · `local` 과 `.` · `pipefail` · `sed -i` 와 `grep` 의 옵션 하나하나의 규칙
- [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) — 파일을 실행하는 커널 쪽(exec)
- POSIX.1-2024 XCU [2장 Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)(2.1 · 2.4 · 2.9.1.4) · [`sh`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sh.html) · [`echo`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/echo.html)
- 이 PC의 `man bash`(5.2 — INVOCATION · COMMAND EXECUTION · `echo`) · `man dash`(0.5.12 — `echo`) · `man 2 execve`(Interpreter scripts), 웹의 [Bash 설명서](https://www.gnu.org/software/bash/manual/bash.html) 6.11.2 Bash POSIX Mode(웹의 판은 5.3 이다)
- [Debian Policy Manual](https://www.debian.org/doc/debian-policy/ch-files.html) 4.7.4.1 의 10.4 Scripts — `/bin/sh` 에 기대도 되는 것
- dash 의 소스 [`options.c`](https://git.kernel.org/pub/scm/utils/dash/dash.git/tree/src/options.c?h=v0.5.13) · [`parser.c`](https://git.kernel.org/pub/scm/utils/dash/dash.git/tree/src/parser.c?h=v0.5.13)(0.5.13 — `pipefail` · `$'…'`)
- shellcheck v0.12.0 의 [`shellcheck.1.md`](https://github.com/koalaman/shellcheck/blob/v0.12.0/shellcheck.1.md)(옵션 · 지시문 · 종료 상태) · [`CHANGELOG.md`](https://github.com/koalaman/shellcheck/blob/master/CHANGELOG.md) · 위키의 [SC2148](https://www.shellcheck.net/wiki/SC2148) · [SC3037](https://www.shellcheck.net/wiki/SC3037) · [SC3040](https://www.shellcheck.net/wiki/SC3040) · [SC3043](https://www.shellcheck.net/wiki/SC3043)

## 용어 풀이

- **POSIX 모드** — bash 가 표준과 다른 기본 동작을 표준 쪽으로 맞추는 모드(01번 주제). 확장 문법은 그대로 돈다.
- **지시문(directive)** — 스크립트 안에 `# shellcheck 키=값` 꼴의 주석으로 적어 shellcheck 에 건네는 설정.
- **등급(severity)** — shellcheck 가 경고에 붙이는 무게. `error` · `warning` · `info` · `style` 의 넷이다.

## 더 들어가면

- shellcheck 는 `.` 으로 읽는 파일을 기본으로는 따라가지 않는다. shellcheck(1): "By default, shellcheck will only follow files specified on the command line (plus /dev/null)." `. ./inc.sh` 뒤에 `$v` 를 쓴 파일은 `SC1091`(따라가지 않았다)과 `SC2154`(대입 없이 썼다)가 나왔고 `-x` 를 주면 0 이었다(`v-more.sh`).
- `local n=$(cmd)` 에는 `SC2155`("Declare and assign separately to avoid masking return values")가 나온다 — [07번 주제](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) (4)절의 가려진 실패다. `#!/bin/sh` 에서는 `local x=$1` 에 `SC2086` 도 함께 나왔다((6)절의 2번 줄 — `-s bash` 에서는 없다).
- shellcheck 가 아는 셸의 모습도 판에 묶여 있다. `-s busybox` 는 `[[ $x == a* ]]` 에 `SC2330` 을 냈지만 이 PC의 BusyBox 1.36.1 은 그 줄을 패턴으로 맞췄다(`v-more.sh`). 검사의 말과 셸의 동작이 어긋나면 셸에서 돌린 쪽이 그 시스템의 답이다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8)의 XCU 2장 · `sh` · `echo`. 구현은 이 PC의 `man bash`(5.2) · `man dash`(0.5.12) · `man 2 execve` 와 웹의 Bash 설명서(5.3) · Debian Policy Manual 4.7.4.1 · shellcheck v0.12.0 의 `shellcheck.1.md` 와 변경 기록 · 위키.\
**실행 검증** — 출력은 전부 「이 판」의 셸과 도구로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`v-more`)도 같은 날 돌렸다. 스크립트는 bash 와 dash 로 돌려 출력을 견주었다.\
**판** — `sh` 는 이 PC의 dash 0.5.12 와 BusyBox 1.36.1 로만 돌렸다. ksh · zsh · posh · macOS 와 BSD 의 `sh` · 더 새 판의 dash 는 돌리지 않았고(0.5.13 은 소스만 읽었다), `checkbashisms` 는 이 PC에 없어 돌리지 않았다(데비안 정책 문서의 문장만 인용했다). shellcheck 의 번호와 등급은 0.12.0 의 것이다.
