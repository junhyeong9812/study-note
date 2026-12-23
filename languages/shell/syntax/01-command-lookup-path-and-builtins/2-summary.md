# shell/syntax/01 — 명령 찾기 · PATH · 내장 명령 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 주제는 셸 갈래의 들머리다. 앞 주제가 없고, 프롬프트에 `ls` 를 치면 **셸이 그 이름으로 무엇을 실행하는가**에서 시작한다.
여기서는 명령 줄이 이미 낱말로 나뉘어 있다고 두고 첫 낱말(명령 이름)만 본다.
낱말이 어떻게 만들어지는지는 02번 주제(인용과 확장의 차례)로, 찾은 명령이 남기는 종료 상태는 03번 주제로 넘어간다([목록](../README.md)).

셸은 표준(POSIX)과 구현(bash · dash …)이 따로 있다. 그래서 이 갈래의 사실은 아래 세 층 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)의 셸 명령 언어가 정한 것. 표준을 따르는 `sh` 라면 같다 | 표준 원문 인용 |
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
| 찾는 차례(함수 → 내장 명령 → PATH) | 달라지지 않음 | 셸의 규칙이다 |
| 종료 상태 126 · 127 | bash 는 달라지지 않음 · dash 는 (5)절의 한 자리가 다름 | 표준이 정한 값이고, 그 한 자리는 표준의 읽기가 갈린다 |
| 오류 문구(`command not found` · `not found`) | **셸마다 다르다** | 표준은 "오류 문구를 쓴다"까지만 정한다 |
| `ls` 가 놓인 자리(`/usr/bin/ls`) · PATH 의 기본값 | **배포판마다 다르다** | 이 PC의 관찰이다 |
| `strace` 줄의 주소(`0x7ffc…`) · pid | 매번 달라진다 | 읽지 않는 칸이다 |

출력의 작업 폴더 경로는 `/work` 로 바꿔 적었고, 오류 문구를 영어로 고정하려고 `LC_ALL=C` 로 돌렸다.

## 한눈에 — 쉽게 말하면

**셸은 이름을 받으면 가까운 데부터 뒤진다 — 제 수첩(함수), 제 손(내장 명령), 그다음에야 건물 안내판(PATH)을 따라 방을 돈다.**

| 비유 | 실체 |
|---|---|
| 심부름꾼 | 셸(명령 줄을 읽어 명령을 실행하는 프로그램) |
| 수첩에 적어 둔 일 | 함수 — 이 셸 안에서 내가 정의한 이름 |
| 심부름꾼이 제 손으로 하는 일 | 내장 명령 — 셸 프로그램 안에 들어 있는 명령 |
| 안내판에 적힌 방의 차례 | `PATH` — 콜론으로 나눈 폴더의 목록 |
| 한 번 찾은 방 번호를 외워 둔다 | `hash` — 찾은 자리를 기억하는 표 |
| 방 번호를 직접 받으면 안내판을 보지 않는다 | 이름에 `/` 가 있으면 PATH 를 찾지 않는다 |

```text
  명령 이름
     │ 이름에 / 가 있나 ── 예 ──▶ 그 경로의 파일을 실행 (찾지 않는다)
     │ 아니오
     ▼
  ① 함수 ─▶ ② 내장 명령 ─▶ ③ 기억한 자리(hash) ─▶ ④ PATH 를 앞에서부터
                                                      │ 끝까지 없으면
                                                      ▼
                                                  종료 상태 127
```

위 그림은 bash 와 dash 가 매뉴얼에 적은 차례다. 표준의 차례는 ① 앞에 한 단이 더 있다 — (3)절.

> **내장 명령(builtin)** — 따로 파일을 실행하지 않고 셸이 스스로 하는 명령.\
> 예: `cd` · `export` · `echo`(bash · dash 에서).

> **`PATH`** — 명령 이름으로 실행 파일을 찾을 폴더들을 콜론(`:`)으로 이어 적은 환경 변수.\
> 예: `PATH=/usr/local/bin:/usr/bin:/bin` 이면 `/usr/local/bin/ls` → `/usr/bin/ls` → `/bin/ls` 차례로 본다.

## 이 주제가 답하려는 질문

1. 같은 이름이 함수 · 내장 명령 · 파일에 다 있으면 **무엇이 실행되는가** — 그 차례는 누가 정하는가.
2. 어떤 명령은 왜 **파일이 될 수 없고** 셸 안에 있어야 하는가.
3. PATH 를 고치거나 파일을 옮겼는데 **옛 것이 실행되는** 까닭은 무엇인가.

## 동작 방식

### (1) 이름 하나는 다섯 가지 가운데 하나다 — `type` 과 `command -v`

**언제 쓰나** — "이 이름을 치면 무엇이 도는가"를 실행하기 전에 물을 때.

```text
===== 소스: e1-kinds.sh (앞 절반) =====
# 이름 다섯의 종류
for name in if cd echo ls nosuch; do
  type "$name"; echo "  (type 의 종료 상태 $?)"
done
===== 명령: bash e1-kinds.sh =====
if is a shell keyword
  (type 의 종료 상태 0)
cd is a shell builtin
  (type 의 종료 상태 0)
echo is a shell builtin
  (type 의 종료 상태 0)
ls is /usr/bin/ls
  (type 의 종료 상태 0)
e1-kinds.sh: line 3: type: nosuch: not found
  (type 의 종료 상태 1)
```

- 이름은 **별칭(alias) · 예약어(keyword) · 함수 · 내장 명령 · 파일** 가운데 하나다. bash 의 `type -t` 는 이 다섯을 `alias` · `keyword` · `function` · `builtin` · `file` 한 낱말로 답한다(bash(1) `type`).
- 같은 스크립트의 뒤 절반은 `command -v` 로 같은 다섯 이름을 묻는다. 출력은 `if` · `cd` · `echo` · `/usr/bin/ls` 이고, `nosuch` 는 **아무것도 쓰지 않고** 종료 상태 1 이다(dash 는 127).
- 스크립트에서 "이 명령이 있나"를 물을 때는 `command -v` 를 쓴다. 표준이 출력 꼴을 정했기 때문이다 — 파일은 절대 경로, 함수 · 특수 내장 명령 · 예약어 · PATH 찾기와 무관한 내장 명령은 이름만, 없으면 출력 없이 0보다 큰 종료 상태(POSIX `command`). 표준은 PATH 찾기에 묶인 보통 내장 명령도 절대 경로로 쓰라고 하지만, bash · dash 는 `echo` 를 이름으로 썼다(「더 들어가면」의 첫 항목과 같은 자리다).
- `type` 은 표준에 있지만 XSI 선택 기능이고 출력은 "unspecified format" 이다(POSIX `type`). `which` 는 POSIX.1-2024 의 유틸리티 목록에 없는 바깥 프로그램이라, 셸 안의 함수와 내장 명령을 알지 못한다.

### (2) ★ 찾는 차례 — 함수가 내장 명령과 파일을 가린다

```text
===== 소스: e2-order.sh =====
# 같은 이름이 함수 · 내장 · 파일에 다 있을 때
echo() { printf 'fn-echo: %s\n' "$*"; }
echo hello
command echo hello
/bin/echo hello
unset -f echo
echo hello
===== 명령: bash e2-order.sh  (dash 도 같은 출력) =====
fn-echo: hello
hello
hello
hello
(exit 0)
```

- `echo` 라는 함수를 정의하자 첫 줄은 **함수**가 받았다. 내장 `echo` 도 `/bin/echo` 도 그대로 있는데 가려졌다.
- bash 매뉴얼의 차례: 이름에 슬래시가 없으면 함수를 먼저 보고, 없으면 내장 명령의 목록을 보고, 그것도 아니면 PATH 의 폴더를 차례로 본다(bash(1) COMMAND EXECUTION). dash 도 "shell functions, builtin commands, and normal programs … in that order" 라고 적는다(dash(1)).
- `command echo` 는 **함수 찾기만 건너뛴다**(POSIX `command`: "suppressing the shell function lookup"). 그래서 내장 `echo` 가 돈다.
- `/bin/echo` 처럼 **슬래시가 든 이름은 찾기 자체를 하지 않는다.** 함수도 내장 명령도 보지 않고 그 파일을 실행한다.
- 함수가 가릴 수 있다는 것은 감싸기에 쓰인다. 함수 `cd` 안에서 진짜 `cd` 를 부르려면 `command cd` (bash 는 `builtin cd` 도)로 불러야 자기 자신을 다시 부르지 않는다.

비용 — 함수와 내장 명령은 새 프로세스를 만들지 않는다. 파일은 프로세스를 하나 만든다([`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md)).

### (3) 특수 내장 명령은 함수로 가릴 수 없다 — 셸마다 다른 자리

표준의 차례는 (2)절보다 한 단이 많다. 슬래시가 없는 이름은 아래에서 **처음 맞는 단**이 쓰인다(POSIX XCU 2.9.1.4).

| 단 | 무엇 | 예 |
|---|---|---|
| 1a | 특수 내장 명령(special built-in) | `set` · `export` · `exec` · `exit` · `.` · `:` · `eval` · `trap` 등 15개 |
| 1c | 함수 | 내가 정의한 이름 |
| 1d | intrinsic 유틸리티 — PATH 로 찾지 않는 16개 | `cd` · `command` · `hash` · `type` · `read` · `alias` · `kill` · `wait` 등 |
| 1e | PATH 로 찾기 | 그 밖의 전부 |

(1b 는 `local` · `declare` · `source` 같은 이름을 "결과가 정해지지 않은 이름"으로 묶어 둔 단이다.)

```text
===== 소스: e3-special.sh =====
# 특수 내장 명령과 같은 이름의 함수
set() { printf 'fn-set: %s\n' "$*"; }
set a b
printf 'args=%s\n' "$#"
===== 명령: bash e3-special.sh =====
fn-set: a b
args=0
(exit 0)
===== 명령: bash --posix e3-special.sh =====
e3-special.sh: line 2: `set': is a special builtin
(exit 2)
===== 명령: dash e3-special.sh =====
e3-special.sh: 2: Syntax error: Bad function name
(exit 2)
```

- 표준대로면 `set` 은 1a 에서 먼저 잡혀 함수가 가릴 수 없다. **bash 의 기본 모드는 여기서 표준과 다르다** — 함수 `set` 이 돌았고, 진짜 `set` 이 안 돌아 위치 매개변수가 0개다.
- bash 매뉴얼은 POSIX 모드에서 바뀌는 것으로 둘을 적는다: "Special builtins are found before shell functions during command lookup." · "Function names may not be the same as one of the POSIX special builtins."
- dash 는 그런 이름의 함수 정의를 문법 오류로 막는다.
- 특수 내장 명령이 보통 내장 명령과 다른 점은 표준이 둘로 적는다(XCU 2.15): 오류가 나면 **셸이 끝날 수 있고**, 앞에 붙인 변수 대입(`A=1 export B`)이 **명령이 끝난 뒤에도 남는다.**

### (4) `cd` 는 왜 파일이 될 수 없나

```text
===== 소스: e6-cd.sh =====
cd /usr; pwd
sh -c 'cd /etc; pwd'
pwd
env cd /etc; echo "종료 상태 $?"
pwd
===== 명령: bash e6-cd.sh =====
/usr
/etc
/usr
env: 'cd': No such file or directory
종료 상태 127
/usr
(exit 0)
```

- 둘째 줄의 `sh -c` 는 자식 프로세스다. 자식은 `/etc` 로 갔지만 셋째 줄의 `pwd` 는 여전히 `/usr` 다. **작업 폴더는 프로세스마다 따로 갖는 상태**라서 자식이 바꾼 것은 부모에 닿지 않는다.
- 그래서 `cd` 가 파일이라면 셸은 자식을 만들어 그 자식의 폴더만 바꾸고 끝난다. 셸 자신의 상태를 바꾸는 명령은 **셸 안에서 돌아야** 한다.
- 표준도 같은 까닭을 적는다. `hash` 의 설명: "Since hash affects the current shell execution environment, it is always provided as a shell regular built-in."
- `env cd` 는 `env` 가 `cd` 라는 **파일**을 찾는다. 이 PC에는 `/usr/bin/cd` 가 없어서 127 이다.
- 반대로 `echo` · `test` · `pwd` · `printf` · `true` 는 셸 상태와 무관한데도 bash 에 내장돼 있다. 까닭은 속도다 — 표준은 내장을 "to increase the performance of frequently used utilities" 로 설명한다(XCU 1.6). 이들은 파일로도 있다.

```text
===== 명령: bash -c 'type -a test; enable -n test; type test' =====
test is a shell builtin
test is /usr/bin/test
test is /bin/test
test is /usr/bin/test
```

`type -a` 는 그 이름으로 닿을 수 있는 것을 전부 적는다. bash 의 `enable -n` 은 내장 명령을 꺼서 같은 이름의 파일이 쓰이게 한다(bash(1) `enable`).

### (5) PATH — 앞에서부터 찾고, 슬래시가 있으면 찾지 않는다

```text
===== 소스: e4-path-order.sh =====
printf '#!/bin/sh\necho "d1 의 hello"\n' > d1/hello
printf '#!/bin/sh\necho "d2 의 hello"\n' > d2/hello
chmod +x d1/hello d2/hello
W=$PWD
PATH="$W/d1:$W/d2:/usr/bin:/bin"; hello
PATH="$W/d2:$W/d1:/usr/bin:/bin"; hello
PATH="/usr/bin:/bin"; hello; echo "종료 상태 $?"
./d1/hello
d1/hello
chmod -x d1/hello
PATH="$W/d1:$W/d2:/usr/bin:/bin"; hello
PATH="$W/d1:/usr/bin:/bin"; hello; echo "종료 상태 $?"
./d1/hello; echo "종료 상태 $?"
===== 명령: bash e4-path-order.sh =====
d1 의 hello
d2 의 hello
e4-path-order.sh: line 7: hello: command not found
종료 상태 127
d1 의 hello
d1 의 hello
d2 의 hello
e4-path-order.sh: line 12: /work/d1/hello: Permission denied
종료 상태 126
e4-path-order.sh: line 13: ./d1/hello: Permission denied
종료 상태 126
(exit 0)
```

- **앞에 적힌 폴더가 먼저다.** 같은 `hello` 가 두 폴더에 있을 때 PATH 의 차례만 바꾸자 실행되는 파일이 바뀌었다. 표준: "the list shall be searched from beginning to end … until an executable file with appropriate execution permissions is found"(POSIX XBD 8.3 `PATH`).
- **지금 폴더는 찾지 않는다.** `hello` 는 바로 아래 `d1/` 에 있어도 PATH 에 없으면 127 이다. `./d1/hello` 와 `d1/hello` 는 슬래시가 있으므로 PATH 와 무관하게 그 경로로 실행된다.
- **실행 권한이 없는 파일은 건너뛴다.** `chmod -x` 뒤에는 `d1` 이 앞인데도 `d2` 의 것이 돌았다.
- **127 과 126.** 못 찾으면 127, 찾았지만 실행할 수 없으면 126 이다(XCU 2.8.2). 12번째 줄처럼 "PATH 에 권한 없는 파일만 있을 때"는 셸이 갈린다 — bash 는 126, 같은 스크립트를 dash 로 돌리면 `hello: Permission denied` 와 함께 **127** 이다. 종료 상태 전체는 03번 주제가 다루고, 명령을 여럿 이은 줄에서 누구의 종료 상태가 남는지는 [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md)에 있다.

찾기는 셸이 스스로 한다. 폴더마다 파일이 있는지 물어본 뒤 찾은 절대 경로로 `execve` 를 한 번 부른다.

```text
===== 명령: PATH=/usr/local/bin:/usr/bin:/bin strace -f -e trace=execve,newfstatat bash -c 'nosuchcmd-x; true' 2>&1 | grep nosuchcmd =====
execve("/usr/bin/bash", ["bash", "-c", "nosuchcmd-x; true"], 0x7ffc346e9fe8 /* 126 vars */) = 0
newfstatat(AT_FDCWD, "/usr/local/bin/nosuchcmd-x", 0x7ffc92f4c200, 0) = -1 ENOENT (No such file or directory)
newfstatat(AT_FDCWD, "/usr/bin/nosuchcmd-x", 0x7ffc92f4c200, 0) = -1 ENOENT (No such file or directory)
newfstatat(AT_FDCWD, "/bin/nosuchcmd-x", 0x7ffc92f4c200, 0) = -1 ENOENT (No such file or directory)
bash: line 1: nosuchcmd-x: command not found
```

첫 줄은 bash 자신이 시작된 줄이다. PATH 의 항목이 셋이라 파일이 있는지 물어본 것도 셋이고, 없어서 `execve` 는 더 부르지 않았다(`execve` · `newfstatat` 두 시스템 콜만 본 결과다). C 라이브러리의 `execvp` 가 폴더마다 `execve` 를 해 보는 것과는 다른 길이다 — 그쪽은 [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md)에 있다.

### (6) ★ 셸은 찾은 자리를 기억한다 — `hash`

```text
===== 소스: e5-hash.sh (앞부분) =====
rm -f d1/tool d2/tool
W=$PWD
PATH="$W/d1:$W/d2:/usr/bin:/bin"
mk() { printf '#!/bin/sh\necho "%s 의 tool"\n' "$1" > "$1/tool"; chmod +x "$1/tool"; }
mk d2
tool
mk d1
echo "--- d1 에 새로 놓은 뒤"
tool
hash -r
echo "--- hash -r 뒤"
tool
echo "--- 기억한 자리(d1)의 파일을 지운 뒤"
rm d1/tool
tool; echo "종료 상태 $?"
===== 명령: bash e5-hash.sh (앞부분의 출력) =====
d2 의 tool
--- d1 에 새로 놓은 뒤
d2 의 tool
--- hash -r 뒤
d1 의 tool
--- 기억한 자리(d1)의 파일을 지운 뒤
e5-hash.sh: line 15: /work/d1/tool: No such file or directory
종료 상태 127
```

- 처음 `tool` 을 찾은 자리는 `d2` 다. 그 뒤 **PATH 에서 더 앞인 `d1` 에 같은 이름을 놓아도 셸은 `d2` 의 것을 돌린다.** PATH 를 다시 찾지 않고 기억한 자리를 쓰기 때문이다.
- 표준이 이것을 허락한다: "an implementation may remember its location and need not search for the utility again unless the PATH variable has been the subject of an assignment"(XCU 2.9.1.4).
- `hash -r` 은 기억을 모두 지운다(POSIX `hash`). 그 뒤에는 `d1` 의 것이 돈다. **PATH 에 값을 넣는 것**도 기억을 지운다 — 같은 상황에서 `PATH=$PATH` 한 줄 뒤에 bash 와 dash 모두 `d1` 의 것을 돌렸다(`e5b-path-assign.sh`).
- 기억한 자리의 파일이 사라졌을 때는 셸이 갈린다. 표준은 "the shell shall repeat the search" 다. **bash 의 기본 모드는 다시 찾지 않고** `d2` 에 `tool` 이 있는데도 127 로 실패했다. dash 와 `bash --posix` 는 같은 줄에서 `d2 의 tool` 을 돌렸다. bash 매뉴얼은 이 다시 찾기를 POSIX 모드의 동작으로 적고 `shopt -s checkhash` 로도 켤 수 있다고 한다.
- `hash` 를 인자 없이 치면 기억한 것을 보여 준다. bash 는 쓴 횟수(`hits`)와 경로를 적는다. 함수와 내장 명령은 이 표에 들지 않는다(POSIX `hash`).

### (7) 빈 항목은 지금 폴더다

```text
===== 소스: e7-empty-entry.sh =====
printf '#!/bin/sh\necho "지금 폴더의 ls 가 돌았다"\n' > sub/ls; chmod +x sub/ls
cd sub
PATH="/usr/bin:/bin"; command -v ls
PATH=":/usr/bin:/bin"; command -v ls; ls
PATH="/usr/bin:/bin:"; command -v ls
===== 명령: bash e7-empty-entry.sh =====
/usr/bin/ls
./ls
지금 폴더의 ls 가 돌았다
/usr/bin/ls
(exit 0)
```

- PATH 맨 앞의 콜론 하나가 **길이 0인 항목**을 만들고, 그것은 지금 폴더다. 표준: "A zero-length prefix is a legacy feature that indicates the current working directory. It appears as two adjacent `<colon>` characters (`"::"`), as an initial `<colon>` preceding the rest of the list, or as a trailing `<colon>` following the rest of the list."(XBD 8.3).
- 맨 뒤의 빈 항목도 지금 폴더지만 차례가 마지막이라 `/usr/bin/ls` 가 먼저 잡혔다.
- 이 빈 항목은 `PATH="$EXTRA:$PATH"` 에서 `EXTRA` 가 비어 있을 때 **저절로** 생긴다. 그러면 지금 폴더에 누가 놓아 둔 `ls` 가 진짜보다 먼저 돈다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `name args` | 차례대로 찾아 실행 | POSIX |
| `dir/name` · `./name` · `/abs/name` | 찾지 않고 그 경로를 실행 | POSIX |
| `command name args` | 함수 찾기를 건너뛰고 실행 | POSIX |
| `command -v name` | 무엇이 실행될지 한 줄로(없으면 출력 없음 · 0보다 큰 상태) | POSIX |
| `command -p name` | 표준 유틸리티를 다 찾을 수 있는 기본 PATH 로 찾기 | POSIX |
| `hash` · `hash -r` · `hash name` | 기억한 자리 보기 · 모두 지우기 · 찾아서 기억 | POSIX |
| `type name` | 사람이 읽는 설명(꼴은 정해지지 않음) | POSIX(XSI) |
| `type -a` · `type -t` · `builtin name` · `enable -n name` | 전부 적기 · 종류 한 낱말 · 내장만 실행 · 내장 끄기 | bash |
| `VAR=값 name` | 그 명령의 환경에만 `VAR` 를 넣는다(`PATH=… name` 도 된다) | POSIX |

## 어디서 틀리나

### 1. ★ 새로 설치했는데 옛 것이 돈다

- (6)절 그대로다. 같은 이름을 PATH 의 더 앞에 설치해도 그 셸은 기억한 옛 자리를 쓴다.
- 고치는 법 — `hash -r`, 또는 셸을 새로 연다. 확인은 `type name` — bash 는 기억한 이름을 `ls is hashed (/usr/bin/ls)` 꼴로 알려 준다.

### 2. ★ `PATH="$X:$PATH"` 의 `X` 가 비어 있다

- (7)절 그대로다. 오류 없이 지금 폴더가 PATH 맨 앞에 선다.
- 고치는 법 — `PATH="${X:+$X:}$PATH"` 처럼 비어 있지 않을 때만 붙인다(이 꼴은 05번 주제의 매개변수 확장).

### 3. 스크립트에서 `which` 로 있는지 묻는다

- `which` 는 셸 밖의 프로그램이라 함수 · 내장 명령 · 그 셸이 기억한 자리를 모른다. 종료 상태와 출력도 표준이 정하지 않았다.
- 고치는 법 — `if command -v name >/dev/null; then …`.

### 4. 손으로는 되는데 cron · CI 에서는 `command not found`

- 찾기의 재료는 그 프로세스가 받은 `PATH` 다. 로그인 셸의 시작 파일이 덧붙인 폴더는 다른 길로 시작한 프로세스에 없다.
- 이 PC에서 `env -i bash -c 'echo $PATH'` 는 `/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin` 이었다. 환경에 PATH 가 없으면 셸이 제 기본값을 쓴다(bash(1): "The default path is system-dependent").
- 고치는 법 — 스크립트 머리에서 PATH 를 직접 정하거나 절대 경로를 쓴다.

### 5. 함수로 감싸다 자기 자신을 부른다

- `cd() { cd "$@" && ls; }` 는 함수가 함수를 부른다. 안쪽은 `command cd "$@"` 여야 한다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 슬래시가 있는 이름은 찾지 않는다 | **POSIX 보장** | XCU 2.9.1.4 "If the command name contains at least one `<slash>`" |
| 특수 내장 명령 → 함수 → intrinsic → PATH | **POSIX 보장** | XCU 2.9.1.4 의 1a · 1c · 1d · 1e |
| 함수가 특수 내장 명령을 가린다 | **구현(bash 기본 모드)** — 표준과 다름 | (3)절 실측 · bash 매뉴얼의 POSIX 모드 목록 |
| PATH 는 앞에서부터, 실행 권한이 있는 첫 파일 | **POSIX 보장** | XBD 8.3 |
| 찾은 자리를 기억한다 | **POSIX 가 허락** — 하라고 하지는 않는다 | "may remember" |
| PATH 에 대입하면 기억을 버린다 | **POSIX 보장** | "unless the PATH variable has been the subject of an assignment" |
| 기억한 자리가 실패하면 다시 찾는다 | **POSIX 보장** — bash 기본 모드는 하지 않음 | (6)절 실측 |
| 못 찾으면 127 · 실행할 수 없으면 126 | **POSIX 보장** | XCU 2.8.2 |
| PATH 에 권한 없는 파일만 있을 때 126 인가 127 인가 | **구현** — bash 126 · dash 127 | (5)절 실측 |
| 없을 때 `command_not_found_handle` 함수를 부른다 | **구현(bash)** | bash(1) COMMAND EXECUTION — 돌리지 않음 |
| `ls` 가 `/usr/bin/ls` 다 · 기본 PATH 의 값 | **이 PC의 관찰** | 실행 출력 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 스크립트에서 명령이 있는지 확인 | `command -v name >/dev/null` | 출력과 종료 상태가 표준에 있다 |
| 무엇이 도는지 사람이 볼 때 | `type name`(bash 는 `type -a`) | 가려진 것까지 보인다 |
| 함수 · 별칭을 건너뛰고 진짜를 부를 때 | `command name` | 함수 찾기를 끈다 |
| PATH 를 믿을 수 없는 자리(cron · 권한이 높은 스크립트) | PATH 를 머리에서 정하기 · 절대 경로 | 받은 PATH 가 찾기의 전부다 |
| 설치 · 삭제 직후 | `hash -r` | 기억한 자리가 옛 것이다 |
| 지금 폴더의 프로그램 실행 | `./name` | PATH 에 `.` 을 넣지 않는다 |

## 핵심 문장

- 이름에 슬래시가 없으면 셸은 **함수 → 내장 명령 → PATH** 차례로 찾고, 슬래시가 있으면 찾지 않는다.
- 표준의 차례는 특수 내장 명령이 함수보다 앞이다. bash 의 기본 모드는 여기서 표준과 다르다.
- 셸 자신의 상태를 바꾸는 명령(`cd` · `export` · `hash`)은 자식 프로세스가 할 수 없어서 내장이다.
- PATH 는 앞에서부터 찾고 지금 폴더는 찾지 않는다 — 빈 항목이 생기면 그것이 지금 폴더가 된다.
- 셸은 찾은 자리를 기억한다. PATH 에 값을 넣거나 `hash -r` 을 해야 버린다.
- "있는가"는 `command -v`, "못 찾음"은 127, "찾았으나 실행 못 함"은 126 이다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 01번)
- [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) — 찾은 파일을 실행하는 쪽(fork · exec · wait). 여기는 **무엇을 실행할지 고르는 데까지**다
- [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md) — 명령을 여럿 이은 줄에서 누구의 종료 상태가 남는가
- POSIX.1-2024 XCU [2.9.1.4 Command Search and Execution · 2.15 Special Built-In Utilities](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) · [1.6 · 1.7 Intrinsic Utilities](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap01.html)
- POSIX.1-2024 XBD [8.3 `PATH`](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html) · 유틸리티 [`command`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/command.html) · [`hash`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/hash.html) · [`type`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/type.html)
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — Command Search and Execution · Bash POSIX Mode(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)

## 용어 풀이

- **셸(shell)** — 명령 줄을 읽어 명령을 실행하는 프로그램. `sh` · bash · dash 가 그 구현이다.
- **단순 명령(simple command)** — 명령 이름 하나와 인자들. 이 주제의 찾기는 단순 명령의 이름에 걸린다.
- **내장 명령(builtin)** — 셸 프로그램 안에 구현된 명령. 따로 파일을 실행하지 않는다.
- **특수 내장 명령(special built-in)** — 표준이 따로 묶은 15개. 함수보다 먼저 찾고, 오류가 셸을 끝낼 수 있다.
- **intrinsic 유틸리티** — PATH 로 찾지 않는다고 표준이 정한 16개(`cd` · `command` · `hash` …). `hash` 의 변경 기록은 Issue 8(POSIX.1-2024)에서 "required to be intrinsic" 이라는 말이 더해졌다고 적는다.
- **`PATH`** — 실행 파일을 찾을 폴더를 콜론으로 이은 환경 변수.
- **`hash`** — 셸이 찾은 자리를 기억하는 표, 그리고 그 표를 다루는 명령.
- **POSIX 모드** — bash 가 표준과 다른 기본 동작을 표준 쪽으로 맞추는 모드(`bash --posix` · `set -o posix`).

## 더 들어가면

- 표준의 글대로면 `echo` 같은 보통 내장 명령은 1e 단, 곧 **PATH 찾기가 성공한 뒤에** 쓰인다. bash 와 dash 는 PATH 와 무관하게 내장을 쓴다 — `PATH=/nonexistent` 로 두어도 `echo` 는 돌았고 `ls` 만 127 이었다(`e10-builtin-no-path.sh`).
- 별칭은 이 차례의 어느 단도 아니다. 명령을 찾기 전, 줄을 낱말로 나누는 단계에서 글자가 바뀐다(XCU 2.3.1). `command name` 이 별칭도 건너뛰는 까닭은 `name` 이 명령 이름 자리에 있지 않기 때문이다.
- 찾은 파일이 실행 형식이 아니면(`ENOEXEC`) 셸은 그 파일을 셸 스크립트로 보고 실행한다(XCU 2.9.1.6). `#!` 줄과 함께 뒤 주제에서 다룬다.
- `command -p -v ls` 는 이 PC의 bash 에서 `/bin/ls` 였다. `getconf PATH` 가 `/bin:/usr/bin` 이기 때문이다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 1.6 · 1.7 · 2.3.1 · 2.8.2 · 2.9.1.4 · 2.9.1.6 · 2.15, XBD 8.3, 유틸리티 `command` · `hash` · `type`. bash 는 이 PC의 `man bash`(GNU Bash 5.2 · 2022 September 19)와 웹의 Bash Reference Manual(Edition 5.3 · 2025-05-18), dash 는 이 PC의 `man dash`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이다. 바꾼 것은 작업 폴더의 절대 경로를 `/work` 로 적은 것 하나다. "돌리지 않음"이라고 적은 하나(`command_not_found_handle`)는 매뉴얼의 문장만 옮겼다.\
**판** — bash 의 기본 모드가 표준과 다른 두 자리((3) · (6)절)는 5.2.21 에서 본 것이다. 다른 판에서는 다시 확인한다.
