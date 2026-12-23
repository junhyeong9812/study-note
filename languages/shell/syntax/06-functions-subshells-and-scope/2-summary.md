# shell/syntax/06 — 함수 · 서브셸 · 범위 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

05번 주제는 변수에 값을 넣고 고쳐 꺼내는 문법을 보았고, 그 변수가 **어디까지 보이는가**는 여기로 넘겼다([05](../05-variables-arrays-and-parameter-expansion/2-summary.md)). 04번 주제는 파이프 뒤의 `while` 에서 바꾼 변수가 사라지는 것을 보이고 까닭을 여기로 넘겼다([04](../04-pipes-redirection-and-file-descriptors/2-summary.md)).
이 주제는 그 둘을 한 물음으로 받는다 — **이 줄은 지금의 셸에서 도는가, 베낀 셸에서 도는가, 새 프로세스에서 도는가.** 함수 · 서브셸 · `export` 는 그 세 자리의 문법이다.
실패한 명령에서 스크립트를 끝내는 `set -e` 가 함수와 서브셸 안에서 어떻게 도는가는 07번 주제로, 서브셸에서 `trap` 이 처음 값으로 돌아가는 것과 `&` 로 띄운 작업을 기다리는 일은 08번 주제로 넘어간다([목록](../README.md)).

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
| 서브셸에서 바꾼 변수가 바깥에 남지 않는다 | 달라지지 않음 | 표준의 규칙이다 |
| `local` 이 있는가 · `local x` 직후의 값 | **셸마다 다르다** | (3)절 — `local` 은 표준에 없다 |
| 파이프의 마지막 명령이 어디서 도는가 | **셸과 설정에 따라 다르다** | (5)절 — 표준이 둘 다 허락한다 |
| `return 300` 뒤의 `$?` | **셸마다 다르다** | (8)절 — 255 를 넘으면 표준이 정하지 않는다 |

「이 판」 뒤의 출력은 `LC_ALL=C` 로 돌렸다. 스크립트 안의 `sh` 는 이 PC에서 dash 다(`/bin/sh` 가 dash 를 가리킨다).

## 한눈에 — 쉽게 말하면

**셸의 줄이 도는 자리는 셋이다 — 내 책상(지금의 셸), 내 책상을 통째로 복사한 책상(서브셸), 봉투에 넣어 준 것만 들고 나간 다른 사람의 책상(자식 프로세스). 복사한 책상과 남의 책상에서 고친 것은 내 책상으로 돌아오지 않는다.**

| 비유 | 실체 |
|---|---|
| 내 책상에서 하는 일 | 함수 · `{ …; }` · `.` 으로 읽은 파일 — 변수와 자리(`cd`)가 그대로 바뀐다 |
| 통째로 복사한 책상 | 서브셸 — `( … )` · `$( … )` · 파이프라인의 명령 · `&`. 전부 보이지만 고친 것은 버려진다 |
| 봉투에 넣어 준 것만 받는 사람 | 자식 프로세스(`sh script` · `sh -c` · 외부 명령) — `export` 한 변수만 받는다 |
| 봉투에 넣을 것에 붙이는 표시 | `export` 속성 |

```text
                  변수 전부  함수   export 한 변수   고친 것이 지금의 셸에 남는가
 함수 · { } · .      보임    보임        보임                  남는다
 서브셸 ( ) $( )     보임    보임        보임                  남지 않는다
 자식 프로세스        ✗       ✗          보임                  남지 않는다
```

> **서브셸(subshell)** — 지금의 셸 환경을 베껴 만든 환경. 표준의 말은 "서브셸 환경(subshell environment)"이다.\
> 예: `( cd /tmp; ls )` 의 `cd` 는 괄호가 끝나면 없던 일이 된다.

> **환경 변수(environment variable)** — 프로세스가 시작할 때 `이름=값` 문자열의 목록으로 받는 것. 셸에서는 `export` 속성이 붙은 변수가 이 목록에 들어간다.\
> 예: `export TZ=UTC` 뒤에 실행한 `date` 는 `TZ` 를 받는다.

## 이 주제가 답하려는 질문

1. 함수 안에서 바꾼 변수와 `cd` 는 왜 함수가 끝난 뒤에도 남고, 그것을 막는 `local` 은 어디까지 막는가.
2. `( … )` · `$( … )` · 파이프 · `&` 안에서 바꾼 것은 왜 사라지고, 안에서 `exit` 하면 무엇이 끝나는가.
3. 서브셸에는 `export` 하지 않은 변수도 보이는데 `sh -c` 와 `sh script` 에는 왜 보이지 않는가.

## 동작 방식

### (1) 함수 — 새 위치 매개변수와 종료 상태

```text
===== 소스: e1-func.sh =====
# 함수 — 새 위치 매개변수와 종료 상태
greet() { echo "안녕 $1 — 인자 $# 개, \$0=$0"; }
set -- outer1 outer2
greet 'my name' x y
echo "함수 뒤: \$1=$1 \$#=$#"
is_even() { [ $(( $1 % 2 )) -eq 0 ]; }
is_even 4; echo "is_even 4 -> $?"
is_even 3; echo "is_even 3 -> $?"
early() { echo 앞; return 3; echo 뒤; }
early; echo "early -> $?"
===== 명령: bash e1-func.sh  (dash · bash --posix 도 같은 출력) =====
안녕 my name — 인자 3 개, $0=e1-func.sh
함수 뒤: $1=outer1 $#=2
is_even 4 -> 0
is_even 3 -> 1
앞
early -> 3
(exit 0)
```

- 정의의 꼴은 `이름() 복합명령` 이다(XCU 2.9.5: "fname ( ) compound-command [io-redirect ...]"). 몸통은 보통 `{ …; }` 이고, 닫는 `}` 앞에는 `;` 나 줄바꿈이 있어야 한다.
- **함수가 인자를 받는 자리는 위치 매개변수뿐이다.** 괄호 안에 매개변수 이름을 적는 문법이 없다. 부를 때 준 인자가 함수가 도는 동안 `$1` · `$#` · `"$@"` 가 되고("The operands to the command temporarily shall become the positional parameters"), 끝나면 부른 쪽의 것이 돌아온다(둘째 줄의 `outer1` · 2).
- `$0` 은 함수 이름이 되지 않는다("The special parameter 0 shall be unchanged"). 첫 줄에서 스크립트 이름 그대로였다.
- 함수의 종료 상태는 안에서 마지막으로 실행된 명령의 것이다. `is_even` 은 `[` 의 결과를 그대로 내보내므로 `if is_even "$n"` 처럼 조건 자리에 쓸 수 있다(03번 주제).
- `return 수` 는 함수를 거기서 끝내고 그 수를 종료 상태로 남긴다. `early` 의 `echo 뒤` 는 돌지 않았다. `return` 은 값을 돌려주는 문법이 아니다 — (8)절.
- 정의도 실행되는 명령이다. 정의 줄이 실행되기 전에 부르면 그 이름은 아직 없어서 `command not found`(127)였다(`v-more2.sh`). 함수 몸통 안에서 뒤에 정의될 함수를 부르는 것은 괜찮다 — 이름은 부를 때 찾는다.
- bash 는 `function 이름 { …; }` 꼴도 받는다. 표준에 없고 dash 는 문법 오류로 끝났다(종료 상태 2 · `v-more.sh`).

### (2) ★ 함수는 지금의 셸에서 돈다 — 변수는 기본이 전역이다

```text
===== 소스: e2-global.sh =====
# 함수는 지금의 셸에서 돈다 — 변수는 기본이 전역
count=0
bump() { count=$((count + 1)); note=scratch; cd /; }
bump; bump
echo "count=$count note=$note pwd=$(pwd)"
sum() { total=0; for i in "$@"; do total=$((total + i)); done; }
for i in 1 2 3; do
  sum 10 20
  echo "i=$i total=$total"
done
===== 명령: bash e2-global.sh  (dash · bash --posix 도 같은 출력) =====
count=2 note=scratch pwd=/
i=20 total=30
i=20 total=30
i=20 total=30
(exit 0)
```

- **함수는 새 프로세스도 새 환경도 만들지 않는다.** bash 매뉴얼: "Functions are executed in the context of the current shell; no new process is created to interpret them". 표준도 서브셸에서 도는 것을 넷으로 꼽고, 따로 적은 것(외부 명령은 제 환경에서 돈다)을 뺀 나머지는 "shall be executed in the current shell environment" 라고 적는다(XCU 2.13).
- 그래서 `bump` 안의 대입은 바깥의 `count` 를 바꿨고, 함수 안에서 처음 만든 `note` 도 함수가 끝난 뒤에 남았으며, `cd /` 는 스크립트의 자리를 옮겼다.
- **함수 안에서 그냥 쓴 이름은 함수의 것이 되지 않는다.** 따로 막지 않으면((3)절의 `local`) 전역이다. `sum` 이 반복 변수로 쓴 `i` 는 부른 쪽 반복문의 `i` 와 같은 변수다. 부른 쪽의 `echo` 가 본 `i` 는 1 · 2 · 3 이 아니라 세 번 다 `20` 이었다. 반복은 세 번 돌았다 — `for` 의 목록 `1 2 3` 은 시작할 때 이미 정해졌고, 바퀴마다 `i` 에 다시 넣기 때문이다. 오류도 경고도 없다.
- 표준이 이렇게 정한 까닭은 근거 설명(Rationale)에 있다. 함수는 "a convenient mechanism for grouping common commands that were to be executed in the current execution environment" 로 받아들여졌고, 따로의 환경이 필요하면 스크립트로 떼어 실행하면 된다는 것이다(XRAT C.2.9.5).

### (3) `local` — 부른 쪽의 변수를 불린 쪽이 본다

```text
===== 소스: e3-local.sh =====
# local — 부른 쪽의 변수를 불린 쪽이 본다(동적 범위)
x=global
show() { echo "  show 가 본 x=$x"; }
outer() { local x=outer; show; x=changed; show; }
outer
show
sum() { local total=0 i; for i in "$@"; do total=$((total + i)); done; echo "  sum=$total"; }
for i in 1 2; do sum 10 20; echo "i=$i"; done
inherit() { local x; echo "  local x 직후: [${x-없음}]"; }
inherit
local y=1
echo "함수 밖의 local -> $?"
===== 명령: bash e3-local.sh  (bash --posix 도 같은 출력) =====
  show 가 본 x=outer
  show 가 본 x=changed
  show 가 본 x=global
  sum=30
i=1
  sum=30
i=2
  local x 직후: [없음]
e3-local.sh: line 11: local: can only be used in a function
함수 밖의 local -> 1
(exit 0)
```

- `local 이름` 은 그 변수를 함수가 끝날 때까지만 있는 것으로 만든다. `outer` 가 끝난 뒤 `x` 는 다시 `global` 이었다(셋째 줄). (2)절의 `sum` 도 `local total=0 i` 한 줄을 넣자 부른 쪽의 `i` 가 1 · 2 로 그대로 찍혔다.
- **범위는 "적힌 자리"가 아니라 "부른 차례"로 정해진다**(동적 범위). `show` 는 `outer` 밖에 적혀 있는데도 `outer` 가 불렀을 때는 `outer` 의 `x` 를 보았다. bash 매뉴얼: "The shell uses dynamic scoping to control a variable's visibility within functions". `local` 은 "이 함수만 본다"가 아니라 "이 함수와 이 함수가 부른 함수들이 본다"다("restricted to that function and its children"). 불린 함수가 `x` 에 대입하면 부른 함수의 `x` 가 바뀌고 전역의 `x` 는 그대로다(`v-more2.sh`).
- **`local` 은 표준에 없다.** POSIX.1-2024 는 `local` 을 "the results are unspecified" 인 이름의 표에 넣어 두었고(XCU 2.9.1.4 의 1b), 근거 설명은 지역 변수가 초안에 들어갔다가 빠졌다고 적는다(XRAT C.2.9.5). bash 와 dash 는 둘 다 `local` 을 내장 명령으로 둔다.
- 표준에 없으니 세부가 다르다. 값 없이 `local x` 만 적으면 bash 에서는 **없는 변수**였고(`[없음]`), dash 에서는 바깥의 값 `global` 을 물려받았다. dash 매뉴얼: "When a variable is made local, it inherits the initial value and exported and readonly flags from the variable with the same name in the surrounding scope, if there is one". 두 셸에서 같게 돌게 하려면 `local x=` 나 `local x=값` 으로 값을 준다.
- 함수 밖에서 쓰면 오류다. bash 는 종료 상태 1 을 남기고 다음 줄로 갔고, dash 는 `local: not in a function` 을 찍고 스크립트를 끝냈다(종료 상태 2).
- `local x=$(cmd)` 는 `cmd` 의 종료 상태를 가린다(03번 주제 (2)절). 선언과 대입을 나눠 `local x; x=$(cmd)` 로 적는다.

### (4) ★ `( )` 와 `{ }` — 베낀 환경과 지금의 환경

```text
===== 소스: e4-subshell.sh =====
# ( ) 와 { } — 베낀 환경과 지금의 환경
x=1
f() { echo "  f 가 보인다, x=$x"; }
( x=2; cd /; f; echo "  안: pwd=$(pwd)"; exit 7; echo "  여기는 오지 않는다" )
echo "( ) 뒤: \$?=$? x=$x"
[ "$(pwd)" = / ] && echo "셸이 / 로 옮겨졌다" || echo "셸의 자리는 그대로다"
{ x=3; echo "  중괄호 안: x=$x"; }
echo "{ } 뒤: x=$x"
===== 명령: bash e4-subshell.sh  (dash · bash --posix 도 같은 출력) =====
  f 가 보인다, x=2
  안: pwd=/
( ) 뒤: $?=7 x=1
셸의 자리는 그대로다
  중괄호 안: x=3
{ } 뒤: x=3
(exit 0)
```

- `( 목록 )` 은 목록을 **서브셸**에서 돌린다. 서브셸은 지금의 환경을 베낀 것이다("A subshell environment shall be created as a duplicate of the shell environment", XCU 2.13). 그래서 `export` 하지 않은 `x` 도, 함수 `f` 도 안에서 그대로 보였다.
- **안에서 바꾼 것은 밖에 남지 않는다**("Changes made to the subshell environment shall not affect the shell environment"). `x=2` 와 `cd /` 뒤에도 바깥의 `x` 는 1 이고 자리는 그대로였다. 표준이 꼽는 환경에는 변수 · 작업 폴더 · 열린 파일 · `umask` · 함수 · 셸 옵션 · 별칭이 든다. `trap` 은 그대로 베끼지 않는다 — 무시하도록 둔 것이 아니면 처음 동작으로 돌아간다(08번 주제).
- **서브셸 안의 `exit` 는 서브셸만 끝낸다**("the shell shall exit from the subshell environment and continue in the environment from which that subshell environment was invoked", `exit`). 스크립트는 다음 줄로 갔고 `exit 7` 의 7 은 괄호 전체의 종료 상태로 `$?` 에 남았다.
- `{ 목록; }` 은 묶기만 한다("Execute compound-list in the current process environment", XCU 2.9.4.1). `x=3` 이 밖에 남았다. 여러 명령에 리디렉션을 한 번에 걸 때 쓰는 꼴이다(04번 주제 (7)절).
- 서브셸의 쓸모는 "되돌릴 필요가 없다"는 데 있다. `( cd build && make )` 뒤에는 `cd -` 가 필요 없고, 중간에 실패해도 자리가 바뀐 채 남지 않는다.
- 함수의 몸통도 복합 명령이면 되므로 괄호로 적을 수 있다. `in_root() ( cd / && pwd )` 는 부를 때마다 서브셸에서 돌아, 부른 쪽의 자리가 그대로였다(`v-more2.sh`).

### (5) 서브셸이 생기는 자리 — 치환 · 파이프 · `&`

```text
===== 소스: e5-where.sh =====
# 서브셸이 생기는 자리
n=0
( n=1 );              echo "괄호 뒤       n=$n"
v=$(n=2; echo out);   echo "명령 치환 뒤  n=$n v=$v"
echo 3 | read n;      echo "파이프 뒤     n=$n"
n=4 & wait;           echo "& 뒤          n=$n"
{ n=5; };             echo "중괄호 뒤     n=$n"
next_id() { id=$((id + 1)); echo "$id"; }
id=0
a=$(next_id); b=$(next_id)
echo "a=$a b=$b id=$id"
===== 명령: bash e5-where.sh  (dash · bash --posix 도 같은 출력) =====
괄호 뒤       n=0
명령 치환 뒤  n=0 v=out
파이프 뒤     n=0
& 뒤          n=0
중괄호 뒤     n=5
a=1 b=1 id=0
(exit 0)
```

- 표준이 서브셸로 정한 자리는 넷이다: "Command substitution, commands that are grouped with parentheses, and asynchronous AND-OR lists shall be executed in a subshell environment" 에 파이프라인의 명령이 더해진다(XCU 2.13). 괄호만 눈에 보이고 나머지 셋은 보이지 않는다.
- 다섯 줄 가운데 `n` 이 바뀐 것은 중괄호뿐이다. `$(n=2; …)` · `… | read n` · `n=4 &` 는 모두 베낀 환경의 `n` 을 바꾸고 사라졌다.
- **파이프는 허락이 붙은 자리다.** 표준은 파이프라인의 명령을 "지금의 환경에서 돌려도 된다"고 적는다(04번 주제 (5)절). bash 는 `shopt -s lastpipe` 를 켜면 **마지막** 명령을 지금의 셸에서 돌린다 — 같은 `echo 3 | read n` 뒤에 `n` 이 3 이었다(`e5b-bashpid.sh`. 매뉴얼은 작업 제어가 꺼져 있을 때라고 적는다 — 스크립트가 그렇다). 그래서 "파이프 뒤의 `read` 가 값을 남긴다"에 기댄 스크립트는 셸을 옮기면 깨진다.
- **`$(함수)` 는 함수를 서브셸에서 돌린다.** `next_id` 는 `id` 를 하나 올리고 찍는 함수인데, 두 번 불러도 `a` 와 `b` 가 둘 다 1 이고 바깥의 `id` 는 0 이다. 출력은 돌아오지만 함수가 바꾼 변수는 돌아오지 않는다.
- 같은 까닭으로 `v=$(die …)` 안의 `exit` 는 스크립트를 끝내지 못한다. `die() { echo … >&2; exit 1; }` 을 치환 안에서 부른 뒤 다음 줄이 돌았고 `$?` 만 1 이었다. 바로 부른 `die` 는 스크립트를 끝냈다(`e5c-die.sh`).
- **서브셸의 `$$` 는 바뀌지 않는다.** 표준: "In a subshell … '$' shall expand to the same value as that of the current shell"(XCU 2.5.2). 괄호 안의 `$$` 는 바깥과 같았고 `sh -c 'echo $$'` 는 달랐다. bash 에는 서브셸에서 달라지는 `BASHPID` 와 서브셸의 겹 수를 세는 `BASH_SUBSHELL` 이 있다 — 밖에서 0, 괄호 안에서 1, 두 겹 안에서 2 였다(`e5b-bashpid.sh`).

### (6) ★ `export` — 자식 프로세스가 받는 것

```text
===== 소스: e6-export.sh =====
# export — 자식 프로세스가 받는 것
a=1
export b=2
( echo "서브셸        a=${a-없음} b=${b-없음}" )
sh -c 'echo "sh -c         a=${a-없음} b=${b-없음}"'
b=22
sh -c 'echo "다시 대입     b=$b"'
c=3 sh -c 'echo "c=3 sh -c     c=${c-없음}"'
echo "그 뒤         c=${c-없음}"
sh -c 'b=changed; d=new; export d'
echo "자식이 바꾼 뒤 b=$b d=${d-없음}"
===== 명령: bash e6-export.sh  (dash · bash --posix 도 같은 출력) =====
서브셸        a=1 b=2
sh -c         a=없음 b=2
다시 대입     b=22
c=3 sh -c     c=3
그 뒤         c=없음
자식이 바꾼 뒤 b=22 d=없음
(exit 0)
```

- **서브셸과 자식 프로세스는 다르다.** 서브셸은 베낀 것이라 `a` 와 `b` 가 다 보였다. `sh -c` 는 새로 시작한 프로그램이라 `export` 한 `b` 만 받았다. 표준: "Variables with the export attribute, along with those explicitly exported for the duration of the command, shall be passed to the utility environment variables"(XCU 2.13).
- `export` 는 값을 보내는 명령이 아니라 변수에 **속성을 붙이는** 명령이다("which shall cause them to be in the environment of subsequently executed commands"). 붙인 뒤에 값을 바꾸면 다음 자식은 새 값 `22` 를 받았다 — 다시 `export` 하지 않아도 된다. 값을 준 뒤에 `export 이름` 으로 나중에 붙여도 된다(`v-more2.sh`).
- 셸이 시작할 때 받은 환경 변수는 처음부터 `export` 속성을 갖고 있다("If a variable is initialized from the environment, it shall be marked for export immediately", XCU 2.5.3). `PATH` · `HOME` 이 `export` 없이도 자식에게 가는 까닭이다.
- **외부 명령 앞에 붙인 대입은 그 명령 하나에만 간다.** `c=3 sh -c …` 의 자식은 `c` 를 받았고 그 뒤 지금의 셸에 `c` 는 없었다(05번 주제 (1)절). 함수 앞에 붙였을 때는 함수가 도는 동안 보이는 것까지만 표준이 정하고, 함수가 끝난 뒤에도 남는지는 "It is unspecified" 다(XCU 2.9.1.2). bash 와 dash 에서는 남지 않았다(`v-prefix.sh`). bash 매뉴얼은 이런 대입이 "affect only the environment seen by that command" 라고, dash 매뉴얼은 그 변수가 "made local to the function" 이라고 적는다.
- **방향은 부모에서 자식으로 하나뿐이다.** 자식이 `b` 를 바꾸고 `d` 를 `export` 해도 부모의 `b` 는 22 이고 `d` 는 없다. 환경은 프로세스가 시작할 때 건네받는 `이름=값` 문자열의 배열이고(XBD 8.1), 자식은 제 사본을 고칠 뿐이다. 프로세스를 만드는 쪽은 [`cs/os/05`](../../../../cs/os/05-fork-exec-wait/2-summary.md)다.
- 함수는 변수가 아니어서 `export` 가 보내지 않는다. `f` 를 정의한 뒤의 `sh -c 'f'` 는 127 이었다(`v-more2.sh`). 표준에는 함수를 내보내는 문법이 없다.

### (7) 실행과 `.` — 새 프로세스인가 지금의 셸인가

```text
===== 소스: e7-source.sh =====
# 실행과 . — 새 프로세스인가 지금의 셸인가
cat > w/conf.sh <<'CONF'
APP_PORT=8080
hello() { echo "conf 의 함수"; }
CONF
sh w/conf.sh
echo "실행한 뒤: APP_PORT=${APP_PORT-없음}"
. ./w/conf.sh
echo ". 한 뒤:   APP_PORT=${APP_PORT-없음}"
hello
echo 'exit 9' > w/quit.sh
. ./w/quit.sh
echo "여기는 오지 않는다"
===== 명령: bash e7-source.sh  (dash · bash --posix 도 같은 출력) =====
실행한 뒤: APP_PORT=없음
. 한 뒤:   APP_PORT=8080
conf 의 함수
(exit 9)
```

- `sh 파일` · `./파일` 은 **새 프로세스**에서 그 파일을 돌린다. 안에서 정한 `APP_PORT` 는 그 프로세스와 함께 사라졌다. 파일 안에 `export` 를 적어도 같다 — 방향이 부모에서 자식뿐이다((6)절).
- `. 파일` 은 파일의 명령을 **지금의 셸에서** 돌린다("execute the resulting commands in the current environment", `dot`). 변수와 함수가 남았다. 설정 파일과 함수 모음을 읽어 들일 때 쓰는 꼴이다.
- 그래서 **`.` 으로 읽은 파일의 `exit` 는 읽어 들인 스크립트를 끝낸다.** 마지막 `echo` 는 돌지 않았고 스크립트의 종료 상태가 9 였다. 읽히는 파일을 중간에서 끝내려면 `return` 을 쓴다 — 표준의 `return` 은 "current function or dot script" 를 끝낸다. `return 5` 뒤에 `$?` 는 5 였고 부른 스크립트는 계속 돌았다(`v-more2.sh`).
- 이름에 슬래시가 없으면 `.` 은 파일을 PATH 에서 찾는다("shall use the search path specified by PATH", `dot`). 지금 폴더의 파일을 읽을 때 `./conf.sh` 라고 적는 까닭이다. bash 는 posix 모드가 아니면 PATH 에 없을 때 지금 폴더도 찾아서(`man bash` 의 `.`) `. conf.sh` 가 돌지만, 같은 줄이 dash 와 `bash --posix` 에서는 파일을 찾지 못했다.
- `source` 는 bash 의 다른 이름이다. 표준의 이름은 `.` 뿐이고, `source` 는 (3)절의 `local` 과 같은 "결과가 정해지지 않은 이름"의 표에 있다. dash 는 `source: not found`(127)였다(`v-source.sh`).

### (8) 함수가 값을 돌려주는 길 — 종료 상태 · 출력 · 변수

```text
===== 소스: e8-return.sh =====
# 함수가 값을 돌려주는 세 길
by_status() { return 300; }
by_status; echo "return 300 -> $?"
by_output() { echo "계산 중..."; echo 42; }
v=$(by_output); echo "출력으로: [$v]"
by_output2() { echo "계산 중..." >&2; echo 42; }
v=$(by_output2); echo "알림을 2번으로: [$v]"
by_var() { result=$(( $1 * 2 )); calls=$((calls + 1)); }
calls=0
by_var 21; by_var 4
echo "변수로: result=$result calls=$calls"
===== 명령: bash e8-return.sh  (bash --posix 도 같은 출력) =====
return 300 -> 44
출력으로: [계산 중...
42]
계산 중...
알림을 2번으로: [42]
변수로: result=8 calls=2
(exit 0)
```

- **`return` 은 종료 상태를 정할 뿐이다.** 0 ~ 255 의 수 하나이고 뜻은 성공 · 실패다. 255 를 넘으면 표준은 "the behavior is unspecified if n is not an unsigned decimal integer or is greater than 255" 라고 적는다. `return 300` 뒤의 `$?` 는 bash 에서 44, dash 에서 300 이었다. 계산한 값을 `return` 으로 내보내지 않는다.
- **글을 돌려주려면 표준 출력에 찍고 `$(함수)` 로 받는다.** 받는 쪽은 함수가 1번에 쓴 것을 **전부** 받는다. `by_output` 의 알림 글 `계산 중...` 이 값에 섞여 두 줄이 됐다. 알림과 오류는 2번으로 보내야 값이 깨끗하다(셋째 · 넷째 줄 — 알림은 화면에, 값은 `42`).
- 이 길의 값은 치환의 규칙을 따른다 — 끝의 줄바꿈이 빠지고, 인용하지 않으면 나뉜다(02번 주제).
- 치환은 서브셸이다((5)절). 함수가 바꾼 변수(호출 횟수 · 캐시)가 필요하면 **변수로 돌려준다.** `by_var` 는 약속한 이름 `result` 에 값을 넣고 `calls` 를 올렸고, 서브셸이 없어서 둘 다 남았다. 대가는 그 이름이 전역이라는 것이다((2)절).

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `name() { 목록; }` | 함수 정의. 몸통은 지금의 셸에서 돈다 | POSIX |
| `name() ( 목록 )` | 부를 때마다 서브셸에서 도는 함수 | POSIX |
| `function name { 목록; }` | 같은 정의의 다른 꼴 | bash |
| `return [수]` | 함수나 `.` 으로 읽힌 파일을 끝낸다 | POSIX(255 를 넘는 수는 정해지지 않음) |
| `local name[=값]` | 함수가 끝날 때까지만 있는 변수 | bash · dash(표준에 없다) |
| `( 목록 )` | 서브셸에서 돌린다 | POSIX |
| `{ 목록; }` | 지금의 셸에서 묶기만 한다 | POSIX |
| `export name[=값]` | 변수에 `export` 속성을 붙인다 | POSIX |
| `name=값 명령` | 그 명령의 환경에만 넣는다 | POSIX |
| `. 파일` | 파일을 지금의 셸에서 돌린다 | POSIX(`source` 는 bash) |
| `$BASHPID` · `$BASH_SUBSHELL` · `shopt -s lastpipe` | 서브셸의 프로세스 번호 · 겹 수 · 파이프의 마지막을 지금의 셸에서 | bash |

## 어디서 틀리나

### 1. ★ 서브셸에서 바꾼 값을 밖에서 쓴다

- `printf 'a\nb\n' | while read -r l; do last=$l; done` 뒤에 `last` 는 없는 변수였다. 같은 반복문에 입력을 리디렉션으로 주면(`done < 파일` · here-document) `last` 는 `b` 였다(`v-pitfalls.sh`).
- `count=$(증가시키는_함수)` 도, `( export SUB=1 )` 도 같다. 괄호 · `$( )` · 파이프 · `&` 가 보이면 "여기서 바꾼 것은 버려진다"로 읽는다.

### 2. ★ 함수에 `local` 을 빼먹는다

- 자기 자신을 부르는 `walk` 가 `depth=$1` 을 `local` 없이 적으면, 안쪽 호출이 같은 변수를 덮어써서 돌아온 뒤의 바깥 호출들이 전부 `depth=2` 를 보았다. `local depth=$1` 로 바꾸자 2 · 1 · 0 이었다(`v-pitfalls.sh`).
- 흔한 이름(`i` · `tmp` · `result` · `line`)일수록 부른 쪽과 겹친다. `#!/bin/sh` 에서 `local` 을 쓰지 않으려면 이름에 함수 이름을 붙이거나(`sum_i`) 몸통을 괄호로 적는다((4)절 — 그 대신 아무것도 밖에 남기지 못한다).

### 3. 설정 파일을 실행해 놓고 변수가 남기를 기대한다

- `export DB_HOST=…` 한 줄이 든 `env.sh` 를 `sh env.sh` 로 돌린 뒤 `DB_HOST` 는 없는 변수였고, `. ./env.sh` 뒤에는 값이 있었다(`v-pitfalls.sh`).
- 거꾸로 `.` 으로 읽히는 파일에 `exit` 나 `cd` 를 적으면 읽어 들인 쪽이 끝나거나 옮겨진다((7)절).

### 4. `export` 를 빼먹거나, 서브셸에서 보였다고 자식에게도 보인다고 여긴다

- `( echo "$a" )` 에서 보인 변수가 `sh -c 'echo "$a"'` · `./script.sh` · `python3` 에서는 보이지 않는다((6)절). 앞은 베낀 것이고 뒤는 `export` 한 것만 받는다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 함수는 지금의 셸 환경에서 돌고 위치 매개변수만 잠시 바뀐다 | **POSIX 보장** | XCU 2.9.5 · 2.13 |
| `( )` · `$( )` · `&` 는 서브셸이고 바꾼 것이 밖에 남지 않는다 | **POSIX 보장** | XCU 2.13 · 2.9.4.1 |
| 서브셸 안의 `exit` 는 서브셸만 끝낸다 · 서브셸의 `$$` 는 그대로다 | **POSIX 보장** | `exit` · XCU 2.5.2 |
| 자식 프로세스는 `export` 속성이 붙은 변수만 받는다 | **POSIX 보장** | XCU 2.13 · `export` |
| 파이프라인의 명령이 서브셸에서 돈다 | **POSIX 보장**(허락이 붙은) — bash 는 `lastpipe` 로 마지막을 바꾼다 | XCU 2.13 · (5)절 실측 |
| `local` 과 동적 범위 | **구현(bash · dash)** — 표준에 없다 | bash(1) FUNCTIONS · dash(1) · (3)절 실측 |
| `local x` 직후에 bash 는 없음, dash 는 바깥의 값 | **구현(셸마다 다름)** | dash(1) · (3)절 실측 |
| `return 300` 이 44(bash) · 300(dash) | **구현(셸마다 다름)** — 표준은 정하지 않는다 | `return` · (8)절 실측 |
| 함수 앞의 대입이 함수 뒤에 남지 않는다 | **구현(bash · dash)** — 표준은 정하지 않는다 | XCU 2.9.1.2 · bash(1) ENVIRONMENT · dash(1) Functions · (6)절 실측 |
| 스크립트 안의 `sh` 가 dash 다 | **이 PC의 관찰** — 배포판이 `/bin/sh` 를 무엇에 이었는가에 달렸다 | `ls -l /bin/sh` |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 함수 안에서만 쓰는 변수 | `local x=값`(bash · dash) | 부른 쪽의 같은 이름을 덮어쓰지 않는다 |
| 잠깐 폴더를 옮기거나 설정을 바꿔 한 가지 일을 할 때 | `( cd dir && cmd )` | 되돌릴 것이 없다 |
| 여러 명령을 묶어 리디렉션만 걸 때 | `{ …; } > 파일` | 변수가 밖에 남아야 한다 |
| 자식 프로세스에 값을 줄 때 | 한 번이면 `VAR=값 cmd`, 계속이면 `export VAR` | 지금의 셸에 남기지 않거나 남긴다 |
| 설정 · 함수 모음을 불러올 때 | `. ./파일` | 실행하면 아무것도 남지 않는다 |
| 함수가 글을 돌려줄 때 | `v=$(f)` + 알림은 `>&2` | 종료 상태는 성공 · 실패에 쓴다 |

## 핵심 문장

- 함수 · `{ }` · `.` 은 **지금의 셸**에서 돈다. 변수는 기본이 전역이고 `cd` 도 남는다.
- `local` 은 "이 함수와 이 함수가 부른 함수"까지 보이는 동적 범위이고, 표준에 없는 bash · dash 의 내장 명령이다.
- `( )` · `$( )` · 파이프라인의 명령 · `&` 는 **서브셸**이다. 전부 보이지만 바꾼 것은 버려지고, 안의 `exit` 는 서브셸만 끝낸다.
- **자식 프로세스**는 `export` 속성이 붙은 변수만 받고, 자식이 바꾼 것은 부모로 돌아오지 않는다.
- 함수는 종료 상태로 성공 · 실패를, 표준 출력으로 글을 돌려준다. `$(함수)` 로 받으면 함수가 바꾼 변수는 사라진다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 06번)
- [`../05-variables-arrays-and-parameter-expansion`](../05-variables-arrays-and-parameter-expansion/2-summary.md) — 변수의 세 상태 · 명령 앞의 대입 · 함수마다의 위치 매개변수
- [`../04-pipes-redirection-and-file-descriptors`](../04-pipes-redirection-and-file-descriptors/2-summary.md) — 파이프 뒤의 `while` · `{ …; } > 파일`
- [`../03-exit-status-and-conditionals`](../03-exit-status-and-conditionals/2-summary.md) — `local x=$(cmd)` 가 종료 상태를 가리는 까닭
- [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) — 자식 프로세스를 만들고 프로그램을 바꾸는 커널 쪽
- POSIX.1-2024 XCU [2.5.2 Special Parameters · 2.5.3 Shell Variables · 2.9.1.2 Variable Assignments · 2.9.1.4 Command Search and Execution · 2.9.4.1 Grouping Commands · 2.9.5 Function Definition Command · 2.13 Shell Execution Environment · 2.15 의 `dot` · `exit` · `export` · `return`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)
- POSIX.1-2024 XBD [8.1 Environment Variable Definition](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html) · XRAT [C.2.9.5 Function Definition Command](https://pubs.opengroup.org/onlinepubs/9799919799/xrat/V4_xcu_chap01.html) — 함수가 지금의 환경에서 돌게 된 까닭과 `local` 이 빠진 까닭
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 3.3 Shell Functions · 3.7.3 Command Execution Environment · 3.7.4 Environment(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)

## 용어 풀이

- **실행 환경(execution environment)** — 셸이 들고 있는 상태의 묶음. 변수 · 작업 폴더 · 열린 파일 · 함수 · 옵션 · `trap` 등이다.
- **동적 범위(dynamic scope)** — 변수를 "어느 함수가 불러서 여기까지 왔는가"로 찾는 규칙. 적힌 자리로 찾는 정적 범위(lexical scope)와 맞선다.
- **`export` 속성** — 변수에 붙는 표시. 붙은 변수는 그 뒤에 실행하는 명령의 환경에 들어간다.
- **dot 스크립트** — `.` 으로 읽혀 지금의 셸에서 도는 파일.

## 더 들어가면

- bash 는 함수도 내보낸다. `export -f ef` 뒤의 `bash -c ef` 는 함수를 실행했고, 같은 환경을 받은 `sh -c ef`(dash)는 127 이었다. `export -n 이름` 은 속성을 뗀다(`v-more.sh`).
- `set -a` 를 켠 동안 대입한 변수는 전부 `export` 속성을 얻는다(표준의 `set`). `set -a; . ./conf.sh; set +a` 는 `이름=값` 줄만 있는 설정 파일을 통째로 환경에 올린다. 값이 셸 문법으로 읽힌다는 점은 그대로다([`issue/shell/quoting-expansion-layers`](../../../../issue/shell/quoting-expansion-layers/2-summary.md)). `env -i 명령` 은 거꾸로 빈 환경에서 명령을 돌린다 — `HOME` 도 없었다(`v-more.sh`).
- bash 의 `declare` 는 함수 안에서 `local` 처럼 돈다. 함수 안에서 전역 변수를 만들려면 `declare -g` 다. `local x=l; unset x` 뒤에 그 함수에서 `x` 는 없는 변수였고 바깥의 `x` 는 그대로였다(`v-more.sh`).
- 함수와 변수는 이름 칸이 따로다("The implementation shall maintain separate name spaces for functions and variables", XCU 2.9.5). 변수 `x` 와 함수 `x` 가 함께 있었다(`v-more2.sh`).

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.5.2 · 2.5.3 · 2.9.1.2 · 2.9.1.4 · 2.9.4.1 · 2.9.5 · 2.13 · 2.15(`dot` · `exit` · `export` · `return`), XBD 8.1, XRAT C.2.9.5. bash 는 이 PC의 `man bash`(GNU Bash 5.2)와 웹의 Bash Reference Manual, dash 는 이 PC의 `man dash`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`e5b` · `e5c` · `v-more` · `v-more2` · `v-pitfalls` · `v-prefix` · `v-source`)도 같은 날 돌렸다.\
**판** — 셸마다 다르다고 적은 자리(`local x` 직후의 값 · 함수 밖의 `local` · `return 300` · `lastpipe` · 함수 앞의 대입)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. 다른 판에서는 다시 확인한다.
