# shell/syntax/01 — 명령 찾기 · PATH · 내장 명령 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 함수 · 내장 명령 · 파일이 차례로 받는다 — 찍는 글자는 뒤의 둘이 같다

**출력**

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

**왜 그런가**

- `echo hello` — 이름에 슬래시가 없으므로 셸이 찾는다. bash 와 dash 의 차례는 **함수 → 내장 명령 → PATH** 이고, 함수가 먼저 맞았다. 내장 `echo` 와 `/bin/echo` 는 그대로 있지만 가려졌다.
- `command echo hello` — `command` 는 함수 찾기만 건너뛴다. 다음 단인 **내장 `echo`** 가 받았다. 파일 `/bin/echo` 가 아니다.
- `/bin/echo hello` — 이름에 슬래시가 있으면 찾지 않는다. 함수도 내장 명령도 보지 않고 **그 파일**을 새 프로세스로 실행한다.
- 둘째와 셋째 줄은 같은 `hello` 를 찍지만 실행한 것이 다르다. 둘째는 프로세스를 만들지 않았고 셋째는 만들었다.
- 넷째 `echo hello` 는 `unset -f` 로 함수를 지운 뒤라 내장 명령이 받는다.

### 2. 자식의 작업 폴더만 바뀌고 셸은 제자리다 — `cd` 는 "해야 해서", `echo` 는 "빨라서" 내장이다

**출력**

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

**왜 그런가**

- 파일을 실행하면 자식 프로세스가 생긴다. 작업 폴더는 프로세스마다 따로 갖는 상태라서, 자식이 `chdir` 를 해도 **부모인 셸의 작업 폴더는 그대로**다. 둘째 · 셋째 줄이 그것을 보인다 — 자식 `sh` 는 `/etc` 로 갔지만 셸은 `/usr` 에 남았다.
- 그래서 `cd` 가 파일뿐이라면 `cd /usr` 는 아무 효과 없이 성공한다. 셸 자신의 상태를 바꾸는 명령은 셸 안에서 돌아야 한다. 표준은 `hash` 에 같은 까닭을 적는다 — "Since hash affects the current shell execution environment, it is always provided as a shell regular built-in."
- `echo` · `test` · `pwd` 는 셸 상태를 바꾸지 않으므로 파일이어도 된다(실제로 `/usr/bin/test` 가 있다). 내장인 까닭은 프로세스를 만들지 않아 **빠르기** 때문이다(XCU 1.6 "to increase the performance of frequently used utilities").
- 가르는 법 — "자식 프로세스가 해도 결과가 같은가". 같으면 속도 때문의 내장이고, 다르면 없어서는 안 되는 내장이다.

### 3. 앞에 적힌 폴더의 것 · 뒤바꾸면 다른 것 · 빼면 127 · 슬래시가 있으면 PATH 와 무관 · 권한 없는 것은 건너뛴다

**출력**

```text
===== 명령: bash e4-path-order.sh  (소스는 정리 글 (5)절) =====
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

**왜 그런가**

- `d1` → `d2` 면 `d1` 의 것, `d2` → `d1` 이면 `d2` 의 것이다. PATH 는 앞에서부터 찾아 **실행 권한이 있는 첫 파일**에서 멈춘다(XBD 8.3).
- 둘 다 빼면 127 이다. 파일이 바로 아래 폴더에 있어도 **지금 폴더와 그 아래는 찾지 않는다.**
- `./d1/hello` 는 된다(넷째 줄). 슬래시가 있는 이름은 PATH 를 쓰지 않고 그 경로로 실행된다. `d1/hello` 도 같다(다섯째 줄).
- 실행 권한을 뗀 뒤에는 `d1` 이 앞이어도 `d2` 의 것이 돈다(여섯째 줄). 권한 없는 파일은 "찾은 것"이 아니라서 건너뛴다.

### 4. `d2` 의 것이 그대로 돈다 → `hash -r` 뒤에는 `d1` 의 것 — PATH 에 값을 넣어도 같다

**출력**

```text
===== 명령: bash e5-hash.sh  (소스는 정리 글 (6)절 · 앞부분의 출력) =====
d2 의 tool
--- d1 에 새로 놓은 뒤
d2 의 tool
--- hash -r 뒤
d1 의 tool
===== 소스: e5b-path-assign.sh =====
rm -f d1/tool d2/tool
W=$PWD
PATH="$W/d1:$W/d2:/usr/bin:/bin"
mk() { printf '#!/bin/sh\necho "%s 의 tool"\n' "$1" > "$1/tool"; chmod +x "$1/tool"; }
mk d2
tool
mk d1
tool
PATH=$PATH
tool
===== 명령: bash e5b-path-assign.sh  (dash 도 같은 출력) =====
d2 의 tool
d2 의 tool
d1 의 tool
(exit 0)
```

**왜 그런가**

- 셸은 한 번 찾은 자리를 기억하고 다음에는 PATH 를 다시 찾지 않는다. 그래서 PATH 에서 더 앞인 `d1` 에 새 파일을 놓아도 **기억한 `d2` 의 것**이 돈다. 표준이 허락한 동작이다("may remember its location").
- `hash -r` 은 기억을 모두 지운다. 다음 `tool` 은 PATH 를 처음부터 찾아 `d1` 에서 멈춘다.
- 같은 일을 하는 것은 **PATH 에 값을 넣는 것**이다. 표준의 문장이 "unless the PATH variable has been the subject of an assignment" 이고, 값이 같아도(`PATH=$PATH`) 대입이면 기억을 버렸다. 셸을 새로 여는 것도 기억이 없는 상태에서 시작한다.

### 5. bash 는 함수가 돌고 · `bash --posix` 와 dash 는 정의에서 막는다 — 표준에서는 특수 내장 명령이 먼저다

**출력**

```text
===== 명령: bash e3-special.sh  (소스는 정리 글 (3)절) =====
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

**왜 그런가**

- 표준의 차례는 **특수 내장 명령(1a) → 함수(1c) → intrinsic(1d) → PATH(1e)** 다. `set` 은 특수 내장 명령이라 함수보다 먼저 잡혀야 한다.
- bash 의 기본 모드는 함수를 먼저 본다. 함수 `set` 이 돌았고 진짜 `set` 이 돌지 않아 위치 매개변수가 0개(`args=0`)다. **표준과 다른 자리**다.
- `bash --posix` 는 "Special builtins are found before shell functions" 와 "Function names may not be the same as one of the POSIX special builtins" 를 적용해 정의를 거부했다. dash 는 문법 오류로 막았다.
- `echo` 로는 세 셸이 같았는데(1번) `set` 으로는 갈린 까닭 — `echo` 는 보통 내장 명령이라 표준에서도 함수가 먼저다.

### 6. 127 은 "못 찾았다", 126 은 "찾았지만 실행할 수 없다" — 권한 없는 파일만 있을 때 bash 는 126, dash 는 127

**출력**

```text
===== 명령: bash e4-path-order.sh 의 12번째 줄 (PATH="$W/d1:/usr/bin:/bin"; hello) =====
e4-path-order.sh: line 12: /work/d1/hello: Permission denied
종료 상태 126
===== 명령: dash e4-path-order.sh 의 같은 줄 =====
e4-path-order.sh: 12: hello: Permission denied
종료 상태 127
```

**왜 그런가**

- 표준(XCU 2.8.2): 명령을 찾지 못하면 127, 이름은 찾았지만 실행할 수 있는 유틸리티가 아니면 126 이다.
- PATH 에 권한 없는 파일 하나뿐일 때는 읽기가 둘로 갈린다. PATH 찾기는 "실행 권한이 있는 파일"을 찾는 것이므로 **못 찾았다(127)** 고 볼 수도 있고, 그 이름의 파일은 있었으므로 **찾았지만 실행 못 한다(126)** 고 볼 수도 있다. bash 는 뒤쪽, dash 는 앞쪽이었다.
- 슬래시가 든 이름(`./d1/hello`)은 찾기가 없으므로 두 셸 모두 126 이다.
- 그래서 스크립트가 126 과 127 을 갈라 처리할 때 이 한 자리는 셸에 기대지 않는다.

### 7. 지금 폴더의 `ls` 가 돈다 · 맨 뒤의 빈 항목이면 `/usr/bin/ls` — 빈 변수를 PATH 앞에 붙일 때 저절로 생긴다

**출력**

```text
===== 명령: bash e7-empty-entry.sh  (소스는 정리 글 (7)절) =====
/usr/bin/ls
./ls
지금 폴더의 ls 가 돌았다
/usr/bin/ls
(exit 0)
```

**왜 그런가**

- PATH 의 **길이 0인 항목은 지금 폴더**다. 맨 앞의 콜론 · 맨 뒤의 콜론 · 잇따른 콜론 둘(`::`)이 그런 항목을 만든다(XBD 8.3 — 표준은 이것을 "legacy feature" 라고 부른다).
- `:/usr/bin:/bin` 은 지금 폴더가 첫 항목이라 `./ls` 가 먼저 잡힌다. `/usr/bin:/bin:` 은 지금 폴더가 마지막이라 `/usr/bin/ls` 가 먼저 잡힌다 — 다만 `/usr/bin` · `/bin` 에 없는 이름이면 지금 폴더의 것이 돈다.
- 저절로 생기는 경우 — `PATH="$EXTRA:$PATH"` 에서 `EXTRA` 가 비어 있거나 정의되지 않았을 때다. 오류 없이 맨 앞에 빈 항목이 선다.
- 막는 법 — 비어 있지 않을 때만 붙이고(`${EXTRA:+$EXTRA:}`), 지금 폴더의 프로그램은 `./name` 으로 부른다.

### 8. `command -v jq >/dev/null` — 표준이 출력과 종료 상태를 정했다. cron 은 받은 `PATH` 가 다르다

**출력** — 없음(연결 문항). 정리 글 (1)절의 `command -v` 결과가 근거다 — 있는 이름은 한 줄을 쓰고 0, 없는 이름은 아무것도 쓰지 않고 0보다 큰 값(bash 1 · dash 127).

**왜 그런가**

- `command -v` 는 표준이 꼴을 정했다. 파일이면 절대 경로, 함수 · 특수 내장 명령 · 예약어 · PATH 찾기와 무관한 내장 명령이면 이름, 없으면 출력 없이 0보다 큰 종료 상태다. 그래서 `if command -v jq >/dev/null; then` 이 어느 `sh` 에서도 같은 뜻이다.
- `type` 은 XSI 선택 기능이고 출력 꼴이 정해지지 않았다. 사람이 볼 때 쓴다.
- `which` 는 POSIX 유틸리티 목록에 없는 바깥 프로그램이다. 그 셸의 함수 · 내장 명령 · 기억한 자리를 모르고, 종료 상태와 출력을 표준이 정하지 않았다.
- cron 에서 죽는 까닭 — 찾기의 재료는 **그 프로세스가 받은 PATH** 다. 터미널의 셸은 시작 파일이 덧붙인 폴더를 갖지만 cron 이 시작한 프로세스는 갖지 않는다. `jq` 가 그 덧붙인 폴더에 있었다면 127 이다.
- 고치는 법 — 스크립트 머리에서 PATH 를 직접 정하거나 절대 경로로 부른다.

### 9. ① · ④ 는 POSIX 보장 · ② 는 구현(bash 기본 모드) · ③ 은 POSIX 가 허락한 구현 · ⑤ 는 이 PC의 관찰

**출력** — 없음(경계 문항).

**왜 그런가**

- ① 슬래시가 있으면 찾지 않는다 — **POSIX 보장**(XCU 2.9.1.4).
- ② 함수가 특수 내장 명령을 가린다 — **구현**이고 표준과 반대다. bash 의 기본 모드에서만 그렇다(5번).
- ③ 찾은 자리를 기억한다 — 표준은 "may remember" 로 **허락만** 한다. 기억하는 것은 구현의 선택이다. 다만 PATH 에 대입하면 버려야 한다는 것은 보장이다.
- ④ 기억한 자리가 실패하면 다시 찾는다 — **POSIX 보장**("shall repeat the search"). bash 의 기본 모드는 이것을 하지 않아 127 로 실패했고, `bash --posix` 와 dash 는 다시 찾았다.
- ⑤ `ls` 가 `/usr/bin/ls` 다 — **이 PC의 관찰**이다. 배포판과 설치에 달렸다.

---

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 이름의 종류(`e1-kinds.sh`) | `bash` · `dash` | 예약어 · 내장 · 파일 · 없음(bash 1 · dash 127) | 8 |
| 함수 · 내장 · 파일(`e2-order.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 네 줄 | 1 |
| 특수 내장 명령의 이름으로 함수(`e3-special.sh`) | 〃 | bash 는 함수 실행 · 둘은 정의 거부(exit 2) | 5 · 9 |
| PATH 의 차례 · 권한(`e4-path-order.sh`) | `bash` · `dash` | 12번째 줄만 126 / 127 로 갈림 | 3 · 6 |
| 기억한 자리(`e5-hash.sh`) | `bash` · `dash` · `bash --posix` | 옛 자리 실행 → `hash -r` 뒤 새 자리 · 지워진 자리는 bash 만 127 | 4 · 9 |
| PATH 대입(`e5b-path-assign.sh`) | `bash` · `dash` | 대입 뒤 새 자리 | 4 |
| `cd` 와 자식(`e6-cd.sh`) | `bash` · `dash` | 셸의 폴더는 그대로 · `env cd` 는 127 | 2 |
| 빈 항목(`e7-empty-entry.sh`) | `bash` · `dash` | 맨 앞이면 지금 폴더의 것 | 7 |
| 내장과 PATH(`e10-builtin-no-path.sh`) | `bash` · `dash` | PATH 가 틀려도 `echo` 는 돈다 | 「더 들어가면」 |
| 찾는 시스템 콜 | `strace -f -e trace=execve,newfstatat bash -c …` | 항목마다 `newfstatat` 한 번 | 정리 글 (5)절 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 함수가 특수 내장 명령을 가리는가 | **bash 의 모드**(기본 / POSIX) |
| 기억한 자리가 없어졌을 때 다시 찾는가 | **bash 의 모드** · `checkhash` |
| 권한 없는 파일만 있을 때의 126 / 127 | **셸**(bash / dash) |
| 오류 문구 | **셸과 로캘** |
| 유틸리티의 자리 · 기본 PATH | **배포판** |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이다. 바꾼 것은 작업 폴더의 절대 경로를 `/work` 로 적은 것 하나다.\
★ **근거로 읽을 항목** — 무엇이 실행됐는가 · 종료 상태. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다) · 유틸리티가 놓인 폴더(배포판마다 다르다).
