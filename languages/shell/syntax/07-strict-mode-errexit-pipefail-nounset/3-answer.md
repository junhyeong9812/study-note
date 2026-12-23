# shell/syntax/07 — 엄격 모드(set -euo pipefail) — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 꺼져 있으면 셋 다 지나간다 — `-e` 는 실패한 줄에서, `-u` 는 없는 변수에서 끝내고, `pipefail` 은 수만 바꾼다

**출력**

```text
===== 소스: e1-three.sh =====
# 세 옵션이 하나씩 하는 일 — 줄마다 서브셸에서 켜고 끈다
( cd w/no-such-dir 2>/dev/null; echo "A 꺼짐: cd 실패 뒤에도 돈다" ); echo "   -> $?"
( set -e; cd w/no-such-dir 2>/dev/null; echo "A 켜짐: 여기는 오지 않는다" ); echo "   -> $?"
( echo "B 꺼짐: 지울 곳은 [$taget/]" ); echo "   -> $?"
( set -u; echo "B 켜짐: 지울 곳은 [$taget/]" ); echo "   -> $?"
( false | true; echo "C 꺼짐: false | true 는 $?" )
( set -o pipefail; false | true; echo "C 켜짐: false | true 는 $?" ); echo "   -> $?"
===== 명령: bash e1-three.sh  (bash --posix 도 같은 출력) =====
A 꺼짐: cd 실패 뒤에도 돈다
   -> 0
   -> 1
B 꺼짐: 지울 곳은 [/]
   -> 0
e1-three.sh: line 5: taget: unbound variable
   -> 1
C 꺼짐: false | true 는 0
C 켜짐: false | true 는 1
   -> 0
(exit 0)
```

**왜 그런가**

- 옵션이 꺼져 있으면 `cd` 가 실패해도 다음 줄이 돌고, 없는 변수 `$taget` 은 빈 글이 되어 `[/]` 가 찍히고, `false | true` 의 `$?` 는 0 이다. 셋 다 오류 없이 지나간다.
- `set -e` 를 켜면 `cd` 가 실패한 줄에서 셸이 끝난다. 다음 `echo` 는 돌지 않았고 서브셸의 종료 상태가 1 이다(실패한 명령의 것).
- `set -u` 를 켜면 없는 변수를 꺼내는 줄에서 `unbound variable` 을 찍고 끝난다.
- `set -o pipefail` 을 켜면 `false | true` 의 `$?` 가 1 이 된다.
- `pipefail` 만 켠 셸은 그 줄에서 **끝나지 않는다.** 다음 `echo` 가 돌았고 서브셸은 0 으로 끝났다. 이 옵션은 파이프라인의 종료 상태를 바꿀 뿐이고, 그 수를 보고 끝내는 것은 `-e` 의 몫이다. 그래서 둘을 함께 켠다.
- dash 0.5.12 는 `set -o pipefail` 줄에서 `Illegal option` 으로 그 서브셸을 끝냈다(5번).

### 2. 일곱째 줄 `true && false` 에서 끝난다 — 앞의 다섯은 `-e` 가 무시되는 자리이고 여섯째는 파이프라인 전체가 0 이다

**출력**

```text
===== 소스: e2-ignored.sh =====
# set -e 가 보지 않는 자리
set -e
if false; then :; fi;      echo "1 if 의 조건"
while false; do :; done;   echo "2 while 의 조건"
false || echo "3 || 의 왼쪽"
false && echo "찍히지 않는다"; echo "4 && 의 왼쪽 (\$?=$?)"
! true;                    echo "5 ! 로 뒤집은 것 (\$?=$?)"
false | true;              echo "6 파이프라인의 마지막이 아닌 것"
true && false
echo "7 여기는 오지 않는다"
===== 명령: bash e2-ignored.sh  (dash · bash --posix 도 같은 출력) =====
1 if 의 조건
2 while 의 조건
3 || 의 왼쪽
4 && 의 왼쪽 ($?=1)
5 ! 로 뒤집은 것 ($?=1)
6 파이프라인의 마지막이 아닌 것
(exit 1)
```

**왜 그런가**

- 앞의 여섯 줄은 모두 지나가고 일곱째 줄 `true && false` 에서 끝난다(끝날 때 1).
- 표준은 `-e` 를 `if` · `elif` · `while` · `until` 의 조건, `!` 로 시작하는 파이프라인, `&&` · `||` 목록의 **마지막이 아닌** 명령에서 무시하라고 정한다.
- `false && echo B` 에서 실패한 `false` 는 목록의 마지막 명령이 아니다. 줄 전체의 종료 상태가 1 이어도 `-e` 가 보는 것은 "마지막 명령이 실패했는가"다.
- `true && false` 는 실패한 `false` 가 목록의 마지막 명령이라 끝난다.
- `false | true` 는 규칙이 다르다. 파이프라인은 전체의 종료 상태(맨 오른쪽 — 0)로만 판정한다. 실패가 아니라서 지나간 것이다.
- 까닭은 그 자리의 종료 상태를 **이미 누가 쓰고 있기** 때문이다. `if` 는 조건의 실패를 `else` 로 가라는 답으로 읽고, `||` 는 왼쪽의 실패를 오른쪽을 돌리라는 신호로 읽는다. 거기서 셸이 끝나면 조건문을 쓸 수 없다. `-e` 가 끝내는 것은 아무도 묻지 않은 실패다.

### 3. `돈다` 가 찍히고 `실패` 는 찍히지 않는다 — 조건 자리에서 부른 함수는 몸통 전체에서 `-e` 가 꺼진다

**출력**

```text
===== 소스: e3-func.sh =====
# 조건 자리에서 부른 함수 — 몸통 전체에서 꺼진다
set -e
start() { false; echo "  start: false 뒤에도 돈다"; }
start || echo "start 가 실패했다"
if start; then echo "if: 성공으로 읽혔다"; fi
again() { set -e; false; echo "  again: 안에서 다시 켜도 돈다"; }
again && echo "again 은 성공"
( false; echo "  서브셸: 괄호로 묶어도 돈다" ) || echo "서브셸이 실패했다"
start
echo "여기는 오지 않는다"
===== 명령: bash e3-func.sh  (dash · bash --posix 도 같은 출력) =====
  start: false 뒤에도 돈다
  start: false 뒤에도 돈다
if: 성공으로 읽혔다
  again: 안에서 다시 켜도 돈다
again 은 성공
  서브셸: 괄호로 묶어도 돈다
(exit 1)
```

**왜 그런가**

- `start || echo "실패"` 의 `start` 는 `||` 의 왼쪽, 곧 `-e` 가 무시되는 자리다. 그 무시는 함수의 몸통 전체에 미친다. 몸통의 `false` 뒤에 `echo` 가 돌았다.
- 함수의 종료 상태는 마지막 명령 `echo` 의 0 이다. 그래서 `||` 의 오른쪽 `실패` 는 찍히지 않는다. 실패를 잡으려던 줄이 실패를 성공으로 바꿨다.
- `if start` 도 같다. 몸통이 끝까지 돌고 0 을 돌려줘 `then` 으로 간다.
- 몸통 첫 줄에 `set -e` 를 다시 적은 `again` 도 `false` 를 지나가고 `again 은 성공` 이 찍힌다. bash 매뉴얼은 그런 설정이 함수 호출을 담은 명령이 끝날 때까지 효과가 없다고 적는다. 괄호 서브셸도 `||` 의 왼쪽이면 같다.
- 같은 `start` 를 조건 없이 한 줄로 부르면 몸통의 `false` 에서 스크립트가 끝난다(끝날 때 1). 함수는 그대로이고 부르는 꼴만 달라졌다.
- 표준은 `set` 의 APPLICATION USAGE 에 "Application writers should avoid relying on set -e within functions" 라고 적는다. 실패가 중요한 함수는 단계마다 `|| return 1` 로 직접 잡는다.

### 4. bash 는 넷째 줄, dash 는 셋째 줄에서 끝난다 — bash 기본 모드는 명령 치환 안에서 `-e` 를 끈다

**출력**

```text
===== 소스: e4-subst.sh =====
# 명령 치환 — 실패가 묻히는 자리와 드러나는 자리
set -e
echo "1 인자 속의 치환: [$(false)]"
f() { local v=$(false); echo "2 local v=\$(false) 뒤: \$?=$?"; }
f
out=$(false; echo "치환 안의 false 뒤")
echo "3 out=[$out]"
y=$(false)
echo "4 여기는 오지 않는다"
===== 명령: bash e4-subst.sh =====
1 인자 속의 치환: []
2 local v=$(false) 뒤: $?=0
3 out=[치환 안의 false 뒤]
(exit 1)
===== 명령: dash e4-subst.sh  (bash --posix 도 같은 출력) =====
1 인자 속의 치환: []
2 local v=$(false) 뒤: $?=0
(exit 1)
```

**왜 그런가**

- 첫째 줄 `echo "[$(false)]"` 는 두 셸 모두 지나간다. 인자 속에서 돌린 명령 치환의 실패는 셸을 끝내지 않는다고 표준이 적는다. 이 줄의 종료 상태는 `echo` 의 것이다.
- 둘째 줄 `local v=$(false)` 도 두 셸 모두 지나간다. 이 줄의 종료 상태는 `local` 의 0 이다.
- 넷째 줄 `y=$(false)` 는 대입만 있는 줄이라 종료 상태가 치환의 것이다. bash 는 여기서 끝난다.
- 셋째 줄 `out=$(false; echo 뒤)` 에서 갈린다. bash 기본 모드는 명령 치환의 서브셸에서 `-e` 를 꺼서, `false` 뒤의 `echo` 가 돌고 치환이 0 으로 끝난다. 스크립트는 계속 간다.
- dash 와 `bash --posix` 는 치환 안에서도 `-e` 가 켜져 있어 `false` 에서 서브셸이 끝난다. 대입이 실패하고 스크립트가 셋째 줄에서 끝난다.
- bash 를 dash 처럼 돌게 하는 옵션은 `shopt -s inherit_errexit` 다.
- `local v=$(cmd)` 는 선언과 대입을 나눠 `local v; v=$(cmd)` 로 적는다. 둘째 줄이 대입만 있는 줄이 되어 실패가 드러난다.

### 5. 1 · 5 · 3 · 0, `grep` 줄은 `0` 을 찍고 1, `yes | head -n 1` 은 141 — dash 0.5.12 는 옵션을 거절한다

**출력**

```text
===== 소스: e5-pipefail.sh =====
# pipefail — 파이프라인의 종료 상태가 어디서 오는가
false | true;                        echo "꺼짐  false | true          -> $?"
set -o pipefail
false | true;                        echo "켜짐  false | true          -> $?"
( exit 3 ) | ( exit 5 ) | true;      echo "켜짐  3 | 5 | true          -> $?"
( exit 3 ) | true | true;            echo "켜짐  3 | true | true       -> $?"
true | true;                         echo "켜짐  true | true           -> $?"
printf 'ok\n' | grep ERROR | wc -l;  echo "켜짐  … | grep ERROR | wc -l -> $?"
yes | head -n 1;                     echo "켜짐  yes | head -n 1       -> $?"
===== 명령: bash e5-pipefail.sh  (bash --posix 도 같은 출력) =====
꺼짐  false | true          -> 0
켜짐  false | true          -> 1
켜짐  3 | 5 | true          -> 5
켜짐  3 | true | true       -> 3
켜짐  true | true           -> 0
0
켜짐  … | grep ERROR | wc -l -> 1
y
켜짐  yes | head -n 1       -> 141
(exit 0)
===== 명령: dash e5-pipefail.sh =====
꺼짐  false | true          -> 0
e5-pipefail.sh: 3: set: Illegal option -o pipefail
(exit 2)
```

**왜 그런가**

- `pipefail` 을 켜면 파이프라인의 종료 상태는 0 이 아닌 것 가운데 맨 오른쪽 명령의 것이고, 전부 0 일 때만 0 이다.
- 그래서 `false | true` 는 1, `3 | 5 | true` 는 5(0 이 아닌 둘 가운데 오른쪽), `3 | true | true` 는 3, `true | true` 는 0 이다.
- `printf 'ok\n' | grep ERROR | wc -l` 은 `0` 을 찍고 `$?` 는 1 이다. `grep` 이 "못 찾음"을 1 로 답했기 때문이다. 출력은 맞는데 파이프라인은 실패가 된다.
- `yes | head -n 1` 은 141 이다. `head` 가 한 줄을 읽고 끝나자, 계속 쓰던 `yes` 가 SIGPIPE 로 끝났다(128 + 13).
- dash 0.5.12 는 `set -o pipefail` 줄에서 `Illegal option -o pipefail` 을 찍고 스크립트를 2 로 끝낸다.
- `pipefail` 은 POSIX.1-2024 에서 표준에 들어왔고 앞 판에는 없었다. 그래서 `sh` 가 이 옵션을 받는지는 셸의 판에 달렸다. dash 는 저장소의 `v0.5.13` 매뉴얼부터 이 옵션을 적는다.

### 6. 끝내는 것은 ④ `$1` 과 ⑤ `$nmae` — 빈 값 · `$@` · 기본값 확장은 지나간다

**출력**

```text
===== 소스: e6-nounset.sh =====
# set -u — 없는 변수를 꺼내면 오류
set -u
name=world; empty=
echo "1 값 있음 [$name] · 빈 값 [$empty]"
echo "2 인자 $# 개 — \$@ 와 \$* 는 통과 [$*]"
for a in "$@"; do echo "돌지 않는다"; done
echo "3 기본값 [${missing:-기본}] · 빈 기본값 [${missing-}]"
( echo "4 인자 없는 \$1: [$1]" ); echo "   -> 서브셸 $?"
echo "5 hello $nmae"
echo "6 여기는 오지 않는다"
===== 명령: bash e6-nounset.sh  (bash --posix 도 같은 출력) =====
1 값 있음 [world] · 빈 값 []
2 인자 0 개 — $@ 와 $* 는 통과 []
3 기본값 [기본] · 빈 기본값 []
e6-nounset.sh: line 8: $1: unbound variable
   -> 서브셸 1
e6-nounset.sh: line 9: nmae: unbound variable
(exit 1)
```

**왜 그런가**

- ① 빈 값을 가진 변수는 지나간다. `-u` 가 잡는 것은 없는 변수뿐이다.
- ② `"$@"` 와 `$*` 는 인자가 없어도 지나간다. 표준이 이 둘을 대상에서 뺐다. 인자 없이 불린 스크립트의 `for a in "$@"` 는 흔하고 정상인 꼴이라, 이것까지 오류면 옵션의 쓸모(오타와 빠진 인자 찾기)가 줄기 때문이다.
- ③ `${missing:-기본}` 과 `${missing-}` 는 지나간다. 기본값 확장은 "없어도 된다"는 표시다.
- ④ 인자 없는 `$1` 은 끝낸다. 여기서는 괄호 안이라 서브셸만 끝났다(bash 1 · dash 2).
- ⑤ 오타 `$nmae` 는 스크립트를 끝낸다(bash 1 · dash 2).
- `-u` 로 끝나는 것은 `-e` 와 무관하다. 이 스크립트는 `-e` 를 켜지 않았다. 표준은 이것을 확장 오류로 다루고 비대화형 셸은 끝나야 한다고 적는다.
- `[ -z "$1" ]` 은 인자가 없을 때 `$1` 을 꺼내다가 끝난다. 검사하려던 바로 그 경우다. `[ -z "${1-}" ]` 나 `[ "$#" -eq 0 ]` 으로 고친다.

### 7. `grep -c` 가 `0` 을 찍고 1 을 돌려줘 끝난다 — `|| true` 나 `if` 로 "내가 본다"고 적는다

**출력**

```text
===== 소스: e7-nonzero.sh =====
# 0 이 아닌 종료 상태가 실패가 아닌 명령 — 줄마다 set -e 를 켠 서브셸
printf 'ok\nok\n' > w/log
( set -e; echo "1 n=\$(grep -c ERROR log)"; n=$(grep -c ERROR w/log); echo "  n=$n" ); echo "  -> $?"
( set -e; echo "2 n=\$(grep -c ERROR log) || true"; n=$(grep -c ERROR w/log) || true; echo "  n=$n" ); echo "  -> $?"
( set -e; echo "3 if grep -q ERROR log"; if grep -q ERROR w/log; then echo "  있다"; else echo "  없다"; fi ); echo "  -> $?"
( set -e; echo "4 [ ] && echo 로 끝난 함수"; note() { [ -n "${V-}" ] && echo "  자세히"; }; note; echo "  함수 뒤" ); echo "  -> $?"
( set -e; echo "5 같은 함수를 if 로"; note() { if [ -n "${V-}" ]; then echo "  자세히"; fi; }; note; echo "  함수 뒤" ); echo "  -> $?"
( set -e; echo "6 같은 줄을 함수 밖에"; [ -n "${V-}" ] && echo "  자세히"; echo "  줄 뒤" ); echo "  -> $?"
===== 명령: bash e7-nonzero.sh  (dash · bash --posix 도 같은 출력) =====
1 n=$(grep -c ERROR log)
  -> 1
2 n=$(grep -c ERROR log) || true
  n=0
  -> 0
3 if grep -q ERROR log
  없다
  -> 0
4 [ ] && echo 로 끝난 함수
  -> 1
5 같은 함수를 if 로
  함수 뒤
  -> 0
6 같은 줄을 함수 밖에
  줄 뒤
  -> 0
(exit 0)
```

**왜 그런가**

- `grep` 은 고른 줄이 없으면 1 을 돌려준다(표준의 표에서 오류는 1 보다 큰 수다). `grep -c` 는 `0` 을 찍고도 1 이다. 대입만 있는 줄의 종료 상태는 치환의 것이라 `-e` 가 셸을 끝낸다. "0 개"는 실패가 아닌데 `-e` 는 0 이 아닌 수를 전부 실패로 읽는다.
- 고치는 꼴은 `n=$(grep -c ERROR log) || true` 와 `if grep -q ERROR log; then …` 이다.
- 둘 다 그 명령을 `-e` 가 무시하는 자리(`||` 의 왼쪽 · `if` 의 조건)에 놓는다. "이 종료 상태는 내가 본다"고 적는 것이다. `|| true` 는 진짜 오류도 함께 삼킨다.
- `note` 안의 `[ … ] && echo` 는 조건이 거짓이면 줄의 종료 상태가 1 이고, 마지막 줄이라 그것이 함수의 종료 상태가 된다. 함수 안에서는 `&&` 의 앞이라 무시됐지만 **함수를 부른 줄**은 1 을 돌려준 명령이라 셸이 끝난다.
- 같은 줄을 함수 밖에 적으면 실패한 `[` 가 `&&` 목록의 마지막이 아니라서 지나간다. 함수를 `if … fi` 로 적으면 조건이 거짓일 때 종료 상태가 0 이라 어디서나 안전하다.
- `cmd; rc=$?` 는 `cmd` 가 실패하면 `rc=$?` 에 닿기 전에 셸이 끝난다. `rc=0; cmd || rc=$?` 로 적는다.

### 8. 서브셸에는 `e` 와 `u` 가 있고 `sh child.sh` 는 끝까지 돈다 — 옵션은 서브셸이 베끼고 새 프로세스는 받지 않는다

**출력**

```text
===== 소스: e8-scope.sh =====
# 옵션이 닿는 곳 — 서브셸은 물려받고 새 프로세스는 받지 않는다
cat > w/child.sh <<'CHILD'
false
echo "  child: false 뒤에도 돈다 (옵션 [$-])"
CHILD
set -eu
echo "부모의 옵션 [$-]"
( echo "  서브셸의 옵션 [$-]" )
sh w/child.sh
echo "sh child.sh 뒤 -> $?"
sh -e w/child.sh
echo "여기는 오지 않는다"
===== 명령: bash e8-scope.sh  (bash --posix 도 같은 출력) =====
부모의 옵션 [ehuB]
  서브셸의 옵션 [ehuB]
  child: false 뒤에도 돈다 (옵션 [])
sh child.sh 뒤 -> 0
(exit 1)
```

**왜 그런가**

- 괄호 서브셸의 `$-` 에는 `e` 와 `u` 가 들어 있다. 셸 옵션은 서브셸이 베끼는 환경에 든다.
- `sh child.sh` 는 새 프로세스다. 옵션은 `export` 되는 변수가 아니어서 건너가지 않는다. `child.sh` 의 `$-` 는 비어 있었고 `false` 뒤의 `echo` 가 돌았다. 마지막 명령이 성공해 종료 상태는 0 이다.
- `sh -e child.sh` 는 셸을 부를 때 옵션을 준 것이다. `child.sh` 는 `false` 에서 1 로 끝난다.
- 부른 스크립트는 `-e` 가 켜져 있으므로 1 을 돌려준 `sh -e child.sh` 줄에서 끝난다. 마지막 `echo` 는 돌지 않았다.
- `#!/bin/bash -e` 의 옵션은 커널이 그 줄을 읽어 `bash -e 파일` 로 실행할 때만 쓰인다. `bash 파일` 로 돌리면 첫 줄은 주석일 뿐이라 `-e` 가 켜지지 않는다. `./sb.sh` 는 1 로 끝났고 `bash sb.sh` 는 끝까지 돌았다(`v-shebang.sh`). 그래서 옵션은 `set` 줄로 적는다.

### 9. ① 보장 ② 구현 ③ 구현 ④ 보장 ⑤ 관찰

**왜 그런가**

- ① **POSIX 보장** — `set` 의 `-e` 가 "The -e setting shall be ignored when executing the compound list following the while, until, if, or elif reserved word" 라고 적는다.
- ② **구현(bash 기본 모드)** — bash 가 명령 치환의 서브셸에서 `-e` 를 끄기 때문이다. dash 와 `bash --posix` 에서는 그 줄에서 끝났다.
- ③ **구현(dash 0.5.12)** — 표준(POSIX.1-2024)에는 `pipefail` 이 있다. 거절한 것은 이 판의 dash 이고, 저장소의 0.5.13 매뉴얼에는 옵션이 있다.
- ④ **POSIX 보장** — `set` 의 `-u` 가 "an unset parameter other than the '@' and '*' special parameters" 라고 적는다.
- ⑤ **이 PC의 관찰** — 첫 줄을 어떻게 나눠 넘기는가는 셸의 문법이 아니라 이 PC의 커널과 `env` 가 한 일이다. 다른 시스템에서는 다시 확인해야 한다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 세 옵션(`e1-three.sh`) | `bash` · `dash` · `bash --posix` | bash 둘은 같은 출력 · dash 는 `pipefail` 거절과 종료 상태 2 | 1 |
| `-e` 가 보지 않는 자리(`e2-ignored.sh`) | 〃 | 셋 다 같은 출력(끝날 때 1) | 2 |
| 조건 자리의 함수(`e3-func.sh`) | 〃 | 셋 다 같은 출력(끝날 때 1) | 3 |
| 명령 치환(`e4-subst.sh`) | 〃 | bash 는 넷째 줄 · dash 와 `bash --posix` 는 셋째 줄에서 끝남 | 4 |
| `pipefail`(`e5-pipefail.sh`) | 〃 | bash 둘은 같은 출력 · dash 는 셋째 줄에서 2 | 5 |
| `-u`(`e6-nounset.sh`) | 〃 | 지나가는 줄은 같음 · 문구와 종료 상태(bash 1 · dash 2)가 다름 | 6 |
| 실패가 아닌 0 아닌 수(`e7-nonzero.sh`) | 〃 | 셋 다 같은 출력 | 7 |
| 옵션이 닿는 곳(`e8-scope.sh`) | 〃 | `$-` 의 글자만 다름(bash `ehuB` · dash `ue`) | 8 |
| 복합 명령 · `rc=$?` · `export` · `-u` 의 인자 검사 · `set +e`(`v-more.sh`) | 〃 | 산술 확장 안의 없는 변수를 dash 는 지나감 · `-u` 로 끝난 수(bash 1 · dash 2)가 다름 · 나머지는 같음 | 정리 글 (2) · (4) · (6) · (7)절 |
| `ERR` 트랩 · `inherit_errexit` · `pipefail` 과 `-e` · 배열 · `(( ))`(`v-bash.sh`) | `bash` | 정리 글에 적은 대로 | 정리 글 (4) · (5) · (7)절 · 「더 들어가면」 |
| 첫 줄의 옵션 · `SHELLOPTS`(`v-shebang.sh`) | `bash` | `./sb.sh` 1 · `bash sb.sh` 0 · `env bash -e` 127 | 8 · 9 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 명령 치환 안에서 `-e` 가 켜져 있는가 | **셸과 모드**(bash 기본 모드는 끔 · posix 모드와 dash 는 켬) |
| `set -o pipefail` 을 받는가 | **셸의 판**(bash 는 받음 · dash 0.5.12 는 거절) |
| `-u` 로 끝날 때의 종료 상태와 문구 | **셸**(bash 1 · dash 2) |
| 산술 확장 안의 없는 변수 | **셸**(bash 는 끝남 · dash 0.5.12 는 0 으로 읽음) |
| `cd` 가 실패할 때의 종료 상태 | **셸**(bash 1 · dash 2) |
| 첫 줄 `#!/usr/bin/env bash -e` 의 결과 | **커널과 `env`**(이 PC는 127) |
| 스크립트 안의 `sh` 가 어느 셸인가 | **배포판**(이 PC는 dash) |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다.\
★ **근거로 읽을 항목** — 어느 줄까지 돌았는가 · 종료 상태의 수. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다).
