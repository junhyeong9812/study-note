# shell/syntax/06 — 함수 · 서브셸 · 범위 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 함수 안은 `my name` · 3 · 스크립트 이름, 끝나면 `outer1` · 2 — `early` 는 `앞` 만 찍고 3

**출력**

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

**왜 그런가**

- 함수를 부를 때 준 인자가 함수가 도는 동안의 위치 매개변수가 된다. 그래서 함수 안에서 `$1` 은 `my name`, `$#` 은 3 이다.
- `$0` 은 바뀌지 않는다. 함수 이름이 아니라 스크립트 이름 `e1-func.sh` 그대로다.
- 함수가 끝나면 부른 쪽의 위치 매개변수가 돌아온다. `$1` 은 `outer1`, `$#` 은 2 다. 바뀌는 것은 "잠시"뿐이다.
- `early` 는 `앞` 만 찍는다. `return 3` 이 함수를 거기서 끝내므로 `echo 뒤` 는 돌지 않고, `$?` 는 3 이다.
- `return` 이 없으면 종료 상태는 마지막으로 실행된 명령의 것이다. `is_even` 이 `[` 의 결과를 그대로 내는 것이 그 꼴이다.

### 2. `count=2` · `note=scratch` · 자리는 `/` — `i` 는 세 번 다 `20`, 반복은 세 번

**출력**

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

**왜 그런가**

- 함수는 새 프로세스도 서브셸도 아닌 **지금의 셸**에서 돈다. 함수 안의 대입은 스크립트의 변수에 하는 대입이다.
- 그래서 `count` 는 2 가 됐고, 함수 안에서 처음 만든 `note` 도 함수가 끝난 뒤에 `scratch` 로 남았다.
- `cd /` 도 지금의 셸의 자리를 바꾼다. 함수가 끝난 뒤 스크립트의 자리는 `/` 다.
- `sum` 의 `for i` 는 부른 쪽 반복문의 `i` 와 **같은 변수**다. `sum` 이 끝났을 때 `i` 에는 마지막 값 `20` 이 들어 있어서 `echo` 는 세 번 다 `i=20` 을 찍는다.
- 반복은 세 번 돈다. 목록 `1 2 3` 은 반복을 시작할 때 이미 정해졌고 바퀴마다 `i` 에 다음 값이 다시 들어가기 때문이다. 오류도 경고도 없다.
- 고치는 법은 `sum` 안에서 `local total=0 i` 로 두 이름을 함수의 것으로 만드는 것이다(정리 글 (3)절).

### 3. `outer` · `changed` · `global` — 범위는 부른 차례로 정해지고, `local x` 직후는 bash 없음 · dash 바깥 값

**출력**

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
===== 명령: dash e3-local.sh =====
  show 가 본 x=outer
  show 가 본 x=changed
  show 가 본 x=global
  sum=30
i=1
  sum=30
i=2
  local x 직후: [global]
e3-local.sh: 11: local: not in a function
(exit 2)
```

**왜 그런가**

- 세 줄은 `outer` · `changed` · `global` 이다. 앞의 둘은 `outer` 가 부른 `show` 가, 셋째는 맨 바깥에서 부른 `show` 가 찍었다.
- 셸의 범위는 동적 범위다. 변수를 "적힌 자리"가 아니라 "어느 함수가 불러서 여기까지 왔는가"로 찾는다. `outer` 가 `show` 를 불렀으므로 `show` 는 `outer` 의 `local x` 를 본다.
- `local` 은 "이 함수만"이 아니라 "이 함수와 이 함수가 부른 함수들"까지다. `outer` 가 끝나면 그 `x` 는 사라지고 전역의 `global` 이 다시 보인다.
- 값 없는 `local x` 직후에 bash 는 **없는 변수**(`[없음]`), dash 는 바깥의 값을 물려받은 `[global]` 이다. `local` 이 표준에 없어서 셸마다 정한 것이다.
- 두 셸에서 같게 하려면 `local x=` 나 `local x=값` 처럼 값을 준다.
- 함수 밖의 `local` 은 둘 다 오류인데, bash 는 종료 상태 1 을 남기고 다음 줄로 갔고 dash 는 거기서 끝났다(종료 상태 2).

### 4. `f` 는 불린다 — 괄호 뒤 `$?` 는 7, `x` 는 1, 자리는 그대로이고 다음 줄은 돈다

**출력**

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

**왜 그런가**

- 서브셸은 지금의 환경을 **베낀** 것이다. `export` 하지 않은 변수도 함수도 그대로 들어 있어서 `f` 가 불리고, `f` 는 서브셸 안에서 바뀐 `x=2` 를 본다.
- 서브셸에서 바꾼 것은 밖에 남지 않는다. 괄호 뒤에 `x` 는 1 이고 스크립트의 자리도 옮겨지지 않았다.
- 서브셸 안의 `exit 7` 은 **서브셸만** 끝낸다. `echo 뒤` 는 돌지 않지만 괄호 다음 줄은 돈다.
- 7 은 괄호 전체의 종료 상태가 되어 `$?` 에 남는다.
- `{ x=3; }` 은 지금의 셸에서 묶기만 하므로 `x=3` 이 밖에 남는다. 중괄호 안에 `exit` 를 적으면 스크립트가 끝난다.

### 5. `0` · `0` · `0` · `0` · `5` — `a=1 b=1 id=0`, `$( )` 가 서브셸이기 때문이다

**출력**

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

**왜 그런가**

- 괄호 · 명령 치환 · 파이프라인의 명령 · `&` 는 모두 서브셸에서 돈다. 넷 다 베낀 환경의 `n` 을 바꾸고 사라져서 바깥의 `n` 은 0 그대로다.
- 중괄호만 지금의 셸이라 `n=5` 가 남는다.
- 파이프는 표준이 "지금의 환경에서 돌려도 된다"고 허락한 자리다. bash 기본 설정과 dash 는 서브셸에서 돌렸다. bash 에서 `shopt -s lastpipe` 를 켜고 같은 줄을 돌리면 `n` 은 3 이었다.
- `a=$(next_id)` 는 `next_id` 를 서브셸에서 돌린다. 함수는 베낀 `id`(0)를 1 로 올리고 `1` 을 찍은 뒤 사라진다. 찍힌 글만 돌아와 `a` 는 1 이다.
- 두 번째 호출도 바깥의 `id`(여전히 0)를 베껴 시작하므로 `b` 도 1 이고, 바깥의 `id` 는 끝까지 0 이다.
- 출력은 돌아오지만 함수가 바꾼 변수는 돌아오지 않는다.

### 6. 서브셸은 `1 2`, `sh -c` 는 `없음 2` — 베낀 것과 `export` 한 것만 받는 것의 차이

**출력**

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

**왜 그런가**

- 서브셸은 지금의 환경을 통째로 베낀 것이라 `export` 와 상관없이 `a` 와 `b` 가 다 보인다.
- `sh -c` 는 새로 시작한 프로그램이다. 새 프로그램은 `export` 속성이 붙은 변수만 환경으로 받으므로 `b` 만 보이고 `a` 는 없다.
- `export` 는 값을 한 번 보내는 것이 아니라 변수에 속성을 붙이는 것이다. `b=22` 로 다시 대입한 뒤 다음 자식은 `22` 를 받았다. `export` 를 다시 할 필요가 없다.
- `c=3 sh -c …` 의 대입은 그 명령의 환경에만 들어간다. 자식은 `c=3` 을 보았고 지금의 셸에서 `c` 는 **없는 변수**다.
- 자식이 한 `b=changed` 와 `export d` 는 자식의 사본을 고친 것이다. 부모의 `b` 는 22 그대로이고 `d` 는 없다. 방향은 부모에서 자식으로 하나뿐이다.

### 7. 실행하면 아무것도 남지 않고 `.` 은 둘 다 남는다 — `.` 안의 `exit` 는 읽어 들인 스크립트를 끝낸다

**출력**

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

**왜 그런가**

- `sh conf.sh` 는 새 프로세스에서 파일을 돌린다. 그 안의 대입과 함수 정의는 그 프로세스의 것이고 프로세스와 함께 사라진다. 그 뒤 `APP_PORT` 는 없는 변수이고 `hello` 도 없다.
- `. ./conf.sh` 는 파일의 명령을 지금의 셸에서 돌린다. `APP_PORT` 는 8080 이고 `hello` 를 부를 수 있다.
- 같은 까닭으로 `.` 으로 읽은 파일의 `exit 9` 는 **읽어 들인 스크립트**를 끝낸다. 마지막 `echo` 는 돌지 않았고 스크립트의 종료 상태가 9 다.
- 읽히는 파일만 끝내려면 `return` 을 쓴다. 표준의 `return` 은 함수와 dot 스크립트를 끝낸다. `return 5` 가 든 파일을 읽은 뒤 `$?` 는 5 였고 스크립트는 계속 돌았다(`v-more2.sh`).
- 파일 안에 `export` 를 적어도 실행한 쪽에는 남지 않는다. 자식이 바꾼 환경은 부모로 돌아오지 않는다(6번).

### 8. bash 44 · dash 300, 표준은 정하지 않는다 — 글은 출력으로, 바꾼 변수가 필요하면 변수로

**출력**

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

**왜 그런가**

- `return 300` 뒤의 `$?` 는 bash 에서 44, dash 에서 300 이었다. 표준은 255 를 넘는 수에 대해 동작을 정하지 않는다("unspecified").
- `return` 은 종료 상태(0 ~ 255, 성공 · 실패)를 정하는 명령이지 값을 돌려주는 문법이 아니다.
- `v=$(by_output)` 은 함수가 표준 출력에 쓴 것을 전부 받는다. `v` 는 `계산 중...` 과 `42` 두 줄이다.
- 고치는 법은 알림을 2번으로 보내는 것이다(`echo "계산 중..." >&2`). 그러면 알림은 화면에 나오고 `v` 는 `42` 다.
- `$( )` 는 서브셸이다. 호출 횟수를 세는 변수는 베낀 환경에서 오르고 사라져서 밖에서는 늘 그대로다(5번).
- 그때는 약속한 이름의 변수에 값을 넣게 하고(`result=…`) 함수를 치환 없이 부른다. `by_var` 를 두 번 부른 뒤 `calls` 는 2 였다. 대가는 그 이름이 전역이라는 것이다.

### 9. ① 보장 ② 구현 ③ 구현 ④ 보장 ⑤ 관찰

**왜 그런가**

- ① **POSIX 보장** — XCU 2.13 이 "Changes made to the subshell environment shall not affect the shell environment" 라고 적고, 괄호로 묶은 명령을 서브셸에서 돌리라고 정한다.
- ② **구현(bash · dash)** — `local` 은 표준에 없다. 표준은 그 이름을 "결과가 정해지지 않은" 이름의 표에 넣어 두었을 뿐이다. 동적 범위는 bash 와 dash 의 매뉴얼이 적은 것이다.
- ③ **구현(bash 기본 설정 · dash)** — 표준은 파이프라인의 명령을 서브셸에서 돌린다고 적으면서 지금의 환경에서 돌려도 된다는 허락을 붙였다. bash 는 `lastpipe` 를 켜면 `n` 이 3 이 된다.
- ④ **POSIX 보장** — XCU 2.13 이 `export` 속성이 붙은 변수(와 그 명령 앞에 붙인 대입)를 유틸리티의 환경으로 넘긴다고 적는다.
- ⑤ **이 PC의 관찰** — 이 PC의 `/bin/sh` 가 dash 를 가리켜서 그렇다. `sh` 라는 이름이 어느 셸로 이어지는가는 배포판과 설정에 달렸고, 다른 기계에서는 다시 확인해야 한다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 함수의 인자와 종료 상태(`e1-func.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 출력 | 1 |
| 지금의 셸에서 도는 함수(`e2-global.sh`) | 〃 | 셋 다 같은 출력 | 2 |
| `local`(`e3-local.sh`) | 〃 | `local x` 직후와 함수 밖의 `local` 만 dash 가 다름 | 3 |
| `( )` 와 `{ }`(`e4-subshell.sh`) | 〃 | 셋 다 같은 출력 | 4 |
| 서브셸이 생기는 자리(`e5-where.sh`) | 〃 | 셋 다 같은 출력 | 5 |
| `$$` · `BASHPID` · `lastpipe`(`e5b-bashpid.sh`) | 〃 | `$$` 는 셋 다 같음 · 나머지는 bash 만 | 5 · 9 |
| 치환 안의 `exit`(`e5c-die.sh`) | 〃 | 셋 다 같은 출력(끝날 때 1) | 정리 글 (5)절 |
| `export`(`e6-export.sh`) | 〃 | 셋 다 같은 출력 | 6 |
| 실행과 `.`(`e7-source.sh`) | 〃 | 셋 다 같은 출력(끝날 때 9) | 7 |
| 값을 돌려주는 길(`e8-return.sh`) | 〃 | `return 300` 만 dash 가 300 | 8 |
| 함수 앞의 대입(`v-prefix.sh`) | 〃 | 셋 다 함수 뒤에 없음 | 정리 글 (6)절 |
| 틀리는 자리(`v-pitfalls.sh`) · `sh` 에서도 도는 것(`v-more2.sh`) | 〃 | 셋 다 같은 출력(오류 문구만 다름) | 정리 글 「어디서 틀리나」 · 7 |
| bash 의 꼴(`v-more.sh`) | `bash` · `bash --posix` · `dash` | bash 둘은 같은 출력 · dash 는 `function` 줄에서 문법 오류(2) | 정리 글 (1)절 · 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| `local` 이 있는가 · 값 없는 `local x` 직후의 상태 | **셸**(bash 는 없음 · dash 는 바깥의 값) |
| 함수 밖의 `local` 뒤에 계속 도는가 | **셸**(bash 는 계속 · dash 는 끝남) |
| 파이프의 마지막 명령이 도는 자리 | **셸과 설정**(bash 의 `lastpipe`) |
| `return` 에 255 를 넘는 수를 준 뒤의 `$?` | **셸**(bash 44 · dash 300) |
| 함수 앞의 대입이 함수 뒤에 남는가 | **셸**(표준이 정하지 않음 — 본 셋은 남지 않음) |
| 스크립트 안의 `sh` 가 어느 셸인가 | **배포판**(이 PC는 dash) |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다.\
★ **근거로 읽을 항목** — 변수의 값과 상태 · 종료 상태의 수 · 어느 줄까지 돌았는가. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다).
