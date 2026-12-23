# shell/syntax/07 — 엄격 모드(set -euo pipefail) — 정리 (힌트)

## 이 갈래가 쓰는 세 층

03번 주제는 명령마다 종료 상태가 남는다는 것을 보았고, 그 수를 아무도 보지 않으면 스크립트가 **실패한 줄을 지나 계속 돈다**는 데서 멈췄다([03](../03-exit-status-and-conditionals/2-summary.md)). 04번 주제는 파이프라인에서 앞 명령의 실패가 사라지는 것을, 05번 주제는 없는 변수가 조용히 빈 글이 되는 것을, 06번 주제는 함수와 서브셸을 여기로 넘겼다([04](../04-pipes-redirection-and-file-descriptors/2-summary.md) · [05](../05-variables-arrays-and-parameter-expansion/2-summary.md) · [06](../06-functions-subshells-and-scope/2-summary.md)).
이 주제는 그 넷을 한 줄 `set -euo pipefail` 로 받는다 — **이 줄은 무엇을 잡고 무엇을 잡지 못하는가.** 흔히 "엄격 모드"라고 부르지만 표준이나 매뉴얼의 낱말은 아니다. 옵션 셋을 한꺼번에 켜는 관례의 이름이다.
스크립트가 끝나는 길에 뒷정리를 거는 `trap … EXIT` 는 08번 주제로, `sh` 와 bash 의 차이를 미리 잡아 주는 정적 검사는 10번 주제로 넘어간다([목록](../README.md)).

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
| `set -e` 가 조건 자리의 실패를 보지 않는다 | 달라지지 않음 | 표준의 규칙이다 |
| 명령 치환 안에서 `set -e` 가 켜져 있는가 | **셸과 모드에 따라 다르다** | (4)절 — bash 는 기본 모드에서 끈다 |
| `set -o pipefail` 을 받는가 | **셸의 판에 따라 다르다** | (5)절 — POSIX.1-2024 에 새로 들어왔고 이 PC의 dash 는 받지 않는다 |
| `set -u` 로 끝날 때의 종료 상태 · 오류 문구 | **셸마다 다르다** | (6)절 — bash 1, dash 2 |

「이 판」 뒤의 출력은 `LC_ALL=C` 로 돌렸다. 스크립트 안의 `sh` 는 이 PC에서 dash 다(`/bin/sh` 가 dash 를 가리킨다).

## 한눈에 — 쉽게 말하면

**셸은 기본으로 "틀려도 다음 줄"이다. 옵션 셋은 그 기본을 세 군데에서 뒤집는다 — 실패한 명령에서 멈추고(`-e`), 없는 변수에서 멈추고(`-u`), 파이프 앞쪽의 실패를 파이프 전체의 실패로 친다(`pipefail`). 다만 `-e` 는 "누가 이미 결과를 묻고 있는 자리"에서는 물러난다.**

| 비유 | 실체 |
|---|---|
| 공정마다 서 있는 검사원 — 불량이 나오면 줄을 세운다 | `set -e` |
| 관리자가 "이 공정은 내가 직접 본다"고 한 곳에서는 검사원이 빠진다 | `if` · `while` 의 조건, `&&` · `\|\|` 의 앞쪽, `!` |
| 관리자가 보는 공정이 부른 하청 작업도 통째로 검사원이 빠진다 | 조건 자리에서 부른 함수의 몸통 |
| 컨베이어의 맨 끝만 보던 검사를 전 구간으로 넓힌다 | `set -o pipefail` |
| 이름표 없는 상자를 "빈 상자"로 넘기지 않고 줄을 세운다 | `set -u` |

```text
            꺼져 있을 때                    켜면
 -e         실패해도 다음 줄로 간다          실패한 줄에서 끝난다(조건 자리는 빼고)
 -u         없는 변수는 빈 글이 된다         없는 변수를 꺼내는 줄에서 끝난다
 pipefail   파이프라인 = 맨 오른쪽의 상태    0 이 아닌 것 가운데 맨 오른쪽의 상태
```

> **엄격 모드(strict mode)** — 스크립트 첫머리에 `set -euo pipefail` 을 적어 세 옵션을 켜는 관례를 부르는 말. 표준과 매뉴얼에는 없는 이름이다.\
> 예: `set -euo pipefail` 은 `set -e; set -u; set -o pipefail` 과 같다. `-o` 가 바로 뒤의 낱말 `pipefail` 을 옵션 이름으로 받는다.

> **errexit · nounset** — `-e` · `-u` 의 긴 이름. `set -o errexit` · `set -o nounset` 으로도 켠다(표준의 `set`: "errexit Equivalent to -e").\
> 예: `set +e` · `set +o errexit` 는 끈다. `+` 가 끄는 쪽이다.

## 이 주제가 답하려는 질문

1. `set -e` 를 켰는데도 실패한 명령 뒤의 줄이 도는 자리는 어디이고, 왜 그렇게 정해졌는가.
2. `pipefail` 과 `set -u` 는 각각 무엇을 실패로 만들고, 그 때문에 멀쩡한 줄이 스크립트를 끝내는 것은 언제인가.
3. 세 옵션을 다 켜도 잡히지 않는 실패는 무엇이고, 그 자리는 어떻게 적어야 하는가.

## 동작 방식

### (1) 세 옵션이 하나씩 하는 일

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

- **A — `set -e`**: 꺼져 있으면 `cd` 가 실패해도 다음 줄이 돈다. 옮기지 못한 자리에서 다음 명령이 도는 것이 이 기본값의 위험이다. 켜면 셸은 실패한 줄에서 끝난다. 표준: "when any command fails … the shell immediately shall exit, as if by executing the exit special built-in utility with no arguments"(`set`). 인자 없는 `exit` 이므로 스크립트의 종료 상태는 실패한 명령의 것이다 — `sh -c 'exit 7'` 에서 끝난 셸은 7, 없는 명령에서 끝난 셸은 127 이었다(`v-more.sh`).
- **B — `set -u`**: `target` 을 `taget` 으로 잘못 적었다. 꺼져 있으면 없는 변수는 빈 글이 되어 `[$taget/]` 가 `[/]` 가 됐다. 오류도 경고도 없다. 켜면 그 줄에서 끝난다.
- **C — `pipefail`**: 꺼져 있으면 `false | true` 는 0 이다(03번 주제 (2)절). 켜면 1 이다. 이 옵션은 **종료 상태를 바꿀 뿐 스스로 셸을 끝내지 않는다** — 서브셸은 다음 `echo` 까지 돌았다. 끝내는 것은 `-e` 의 몫이라 둘을 함께 켠다.
- 세 옵션은 따로 켜고 끌 수 있고, 서브셸마다 따로 돈다. 위의 줄마다 괄호 안에서만 켰으므로 바깥 스크립트는 끝까지 갔다(끝날 때 0).
- dash 는 `set -o pipefail` 줄에서 `Illegal option -o pipefail` 을 찍고 그 서브셸을 2 로 끝냈다((5)절). A 의 종료 상태도 dash 는 2 였다 — `cd` 가 실패할 때 내는 수가 셸마다 다르다.

### (2) ★ `set -e` 가 보지 않는 자리 — 조건 · `&&` `||` 의 앞 · `!`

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

- 여섯 줄마다 0 이 아닌 종료 상태가 나왔는데 셸은 끝나지 않았다. 1 ~ 5번 줄은 표준이 `-e` 를 **무시하라고** 정한 자리다: "The -e setting shall be ignored when executing the compound list following the while, until, if, or elif reserved word, a pipeline beginning with the ! reserved word, or any command of an AND-OR list other than the last"(`set`).
- 까닭은 그 자리의 종료 상태를 **이미 누가 쓰고 있기** 때문이다. `if` 는 조건의 실패를 `else` 로 가라는 답으로 읽는다. 거기서 셸이 끝나면 조건문을 쓸 수 없다. dash 의 매뉴얼은 이것을 "exit immediately if any untested command fails" 라고 적는다 — 끝나는 것은 **아무도 묻지 않은** 실패다.
- `&&` · `||` 로 이은 줄에서는 **맨 마지막 명령만** 본다. 4번 줄의 `false && echo …` 는 줄 전체의 종료 상태가 1 인데도 지나갔고, 마지막 줄 `true && false` 는 실패한 것이 맨 뒤의 명령이라 셸이 끝났다.
- `!` 로 뒤집은 파이프라인은 뒤집은 결과가 실패여도 지나간다. 5번 줄의 `! true` 는 `$?` 가 1 이다.
- 6번 줄은 규칙이 다르다. 파이프라인은 명령 하나하나가 아니라 **파이프라인 전체의 종료 상태**로 판정한다("Only the failure of the pipeline itself shall be considered"). `false | true` 는 0 이라 실패가 아니다. 이것을 바꾸는 것이 (5)절의 `pipefail` 이다.
- 무시된 실패 때문에 0 이 아닌 수로 끝난 **복합 명령**도 지나간다. 표준: "If the exit status of a compound command other than a subshell command was the result of a failure while -e was being ignored, then -e shall not apply to this command". `{ false && true; }` 와 `for … do false && true; done` 뒤의 줄은 돌았고, 같은 것을 괄호 `( false && true )` 로 묶자 셸이 끝났다(`v-more.sh`). 함수를 부르는 줄은 복합 명령이 아니다 — (7)절.

### (3) ★ 조건 자리에서 부른 함수 — 몸통 전체에서 꺼진다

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

- (2)절의 "무시"는 조건 자리에 **적힌 명령 한 줄**에서 끝나지 않는다. 그 자리에서 부른 함수의 몸통 **전체**가 무시된 채로 돈다. `start || …` 의 `start` 는 `||` 의 왼쪽이므로, 몸통의 `false` 뒤에 `echo` 가 돌았다.
- 그 결과가 더 나쁘다. 함수의 종료 상태는 마지막 명령 `echo` 의 0 이다. `start || echo "start 가 실패했다"` 는 실패를 잡으려고 적은 줄인데 **실패를 성공으로 바꿨다** — 오른쪽의 `echo` 는 돌지 않았고 `if start` 는 `then` 으로 갔다.
- bash 매뉴얼의 문장: "If a compound command or shell function executes in a context where -e is being ignored, none of the commands executed within the compound command or function body will be affected by the -e setting, even if -e is set and a command returns a failure status".
- **안에서 다시 켜도 소용없다.** `again` 은 몸통 첫머리에서 `set -e` 를 했는데도 `false` 를 지나갔다. 매뉴얼: "that setting will not have any effect until the compound command or the command containing the function call completes". 괄호로 묶은 서브셸도 `||` 의 왼쪽에 놓이면 같다(여섯째 줄).
- 같은 함수 `start` 를 조건 없이 맨 줄에 부르자 몸통의 `false` 에서 스크립트가 끝났다(끝날 때 1). **함수는 그대로인데 부르는 꼴이 동작을 바꾼다.**
- 표준도 이것을 경고로 적어 두었다: "Application writers should avoid relying on set -e within functions"(`set` 의 APPLICATION USAGE). 실패가 중요한 함수는 단계마다 `|| return 1` 로 직접 잡는다. 이 규칙에서 난 사고와 고친 꼴은 [`issue/shell/errexit-ignored-in-condition`](../../../../issue/shell/errexit-ignored-in-condition/2-summary.md) 카드에 있다.

### (4) 명령 치환 — 실패가 묻히는 자리와 드러나는 자리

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

- **1 — 인자 속의 치환은 묻힌다.** `echo "…$(false)…"` 의 종료 상태는 `echo` 의 것이다. 표준은 낱말 확장 중에 돌린 명령 치환의 실패가 셸을 끝내지 않는다고 적는다("or of any subshell environments in which command substitution was performed during word expansion, shall not cause the shell to exit").
- **2 — `local v=$(…)` 도 묻힌다.** 이 줄의 종료 상태는 `local` 의 0 이다(03번 주제 (2)절). `export v=$(…)` · `readonly v=$(…)` 도 같았다(`v-more.sh`). 선언과 대입을 나눠 `local v; v=$(…)` 로 적으면 드러난다.
- **4 — 대입만 있는 줄은 드러난다.** `y=$(false)` 의 종료 상태는 치환의 것이라(03번 주제) 셸이 여기서 끝났다. bash 에서 넷째 `echo` 는 돌지 않았다.
- **3 — 치환 안에서 `-e` 가 켜져 있는가는 셸마다 다르다.** `out=$(false; echo …)` 에서 bash 는 `false` 를 지나 `echo` 까지 돌았고 치환의 종료 상태가 0 이라 스크립트도 계속 갔다. dash 와 `bash --posix` 는 치환 안의 `false` 에서 서브셸이 끝나 대입이 실패했고, 스크립트는 3번 줄에서 끝났다.
- bash 매뉴얼이 그 까닭을 적는다: "Subshells spawned to execute command substitutions inherit the value of the -e option from the parent shell. When not in posix mode, bash clears the -e option in such subshells". `shopt -s inherit_errexit` 를 켜면 기본 모드의 bash 도 dash 처럼 3번 줄에서 끝났다(`v-bash.sh`).
- 그래서 `$( )` 안에 명령을 여럿 적고 "하나라도 실패하면 멈춘다"에 기대면 bash 에서 틀린다. 치환 안은 명령 하나(또는 `&&` 로 이은 것)로 두는 쪽이 셸을 가리지 않는다.

### (5) `pipefail` — 파이프라인의 종료 상태가 어디서 오는가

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
```

- 켜면 파이프라인의 종료 상태는 **0 이 아닌 것 가운데 맨 오른쪽 명령의 것**이고, 전부 0 일 때만 0 이다. 표준의 표: "Zero, if all commands in the pipeline returned an exit status of 0; otherwise, the exit status of the last (rightmost) command specified in the pipeline that returned a non-zero exit status"(XCU 2.9.2). `3 | 5 | true` 는 5, `3 | true | true` 는 3 이었다.
- 어느 명령이 실패했는지는 이 수 하나로 알 수 없다. bash 에서는 명령마다의 값이 `PIPESTATUS` 에 남는다(04번 주제 (5)절).
- **`pipefail` 은 표준에 늦게 들어왔다.** POSIX.1-2024 의 `set` 변경 기록에 "Austin Group Defect 789 is applied, adding -o pipefail" 이 있고, 앞 판(Issue 7 · 2018 Edition)의 같은 장에는 이 낱말이 없다. 이 PC의 dash 0.5.12 는 `set: Illegal option -o pipefail` 을 찍고 스크립트를 2 로 끝냈다. dash 의 공식 저장소에서 `v0.5.13` 태그의 매뉴얼에는 `pipefail` 이 있고 `v0.5.12` 의 것에는 없다(0.5.13 은 돌려 보지 않았다).
- 그래서 `#!/bin/sh` 로 시작하는 스크립트의 `set -euo pipefail` 은 `sh` 가 무엇이냐에 따라 첫 줄에서 끝난다. 이 줄을 쓰려면 `#!/bin/bash` 로 적거나, `sh` 가 받는지부터 확인한다.
- **켜면 멀쩡한 줄이 실패가 되기도 한다.** 여기서는 둘을 본다. 하나는 "못 찾음"을 1 로 답하는 `grep` 이다 — `… | grep ERROR | wc -l` 은 `0` 을 제대로 찍고도 파이프라인이 1 이다((7)절).
- 또 하나는 **읽는 쪽이 먼저 끝났는데 쓰는 쪽이 계속 쓰는 파이프**다. `yes | head -n 1` 은 `head` 가 한 줄을 읽고 끝나자 `yes` 가 SIGPIPE 로 끝났고 파이프라인은 141 이 됐다. `-e` 와 함께 켠 스크립트는 이 줄에서 141 로 끝났다(`v-bash.sh`). 141 이 128 + 13 인 까닭과 커널 쪽은 [`cs/os/30-ipc`](../../../../cs/os/30-ipc/2-summary.md), 이 일의 사고는 [`issue/shell/closed-pipe-sigpipe`](../../../../issue/shell/closed-pipe-sigpipe/2-summary.md)다.

### (6) `set -u` — 없는 변수를 꺼내면 오류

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

- 걸리는 것은 **없는(unset) 변수**뿐이다. 빈 값을 가진 `empty` 는 지나갔다(1번 줄). 05번 주제 (1)절의 세 상태 가운데 "없음" 하나만 오류가 된다. 그래서 `-u` 는 "값이 비었다"를 막지 못한다 — `dir=` 뒤의 `"$dir/"` 는 여전히 `/` 다.
- **`$@` 와 `$*` 는 빠진다.** 표준: "an unset parameter other than the '@' and '*' special parameters". 인자 없이 불린 스크립트의 `for a in "$@"` 가 오류면 쓸 수 없기 때문이다. 표준의 근거 설명은 이 옵션의 쓸모를 "finding spelling mistakes in variable names and uses of unset positional parameters" 라고 적는다.
- 위치 매개변수 `$1` 은 빠지지 않는다. 인자 없이 `$1` 을 꺼낸 서브셸이 끝났다(4번 줄). 인자가 있는지 보려면 `$#` 을 보거나 `${1-}` 로 꺼낸다 — `[ -z "$1" ]` 은 검사하려던 바로 그 경우에 스크립트를 끝냈다(`v-more.sh`).
- **기본값 확장은 "없어도 된다"는 표시다.** `${missing:-기본}` 과 `${missing-}` 는 지나갔다(3번 줄). `-u` 를 켠 스크립트에서 없을 수 있는 변수는 이 꼴로 꺼낸다(05번 주제 (3)절).
- 끝나는 방식은 `-e` 와 다르다. 표준은 이것을 확장 오류로 다룬다 — 비대화형 셸은 "shall exit"(XCU 2.8.1 의 표). `-e` 가 꺼져 있어도 끝나고, (2)절의 조건 자리 예외도 없다. 서브셸 안이면 서브셸만 끝난다(4번 줄 — 바깥은 다음 줄로 갔다).
- 끝날 때의 수와 문구는 셸마다 다르다. 스크립트 파일에서 bash 는 `unbound variable` 과 1, dash 는 `parameter not set` 과 2 였다. 같은 bash 가 `bash -c '…'` 로 받은 명령에서는 127 로 끝났다(`v-bash.sh`).
- 산술 확장 안의 없는 변수는 POSIX.1-2024 가 `-u` 의 대상에 넣었다("in a parameter expansion or an arithmetic expansion"). bash 는 `$((nosuch + 1))` 에서 끝났고, 이 PC의 dash 는 0 으로 읽어 `1` 을 찍고 지나갔다(`v-more.sh`).

### (7) ★ 0 이 아닌 종료 상태가 실패가 아닌 명령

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

- `-e` 는 **0 이 아닌 수를 전부 실패로 읽는다.** 그런데 0 이 아닌 수로 "아니오"를 답하는 명령이 있다. `grep` 의 1 은 표준의 종료 상태 표에서 "No lines were selected" 이고 오류는 `>1` 이다. `grep -c` 는 `0` 을 찍고 1 을 돌려줘서, 개수를 세려던 1번 줄에서 셸이 끝났다. `diff`(표준의 표에서 1 은 "Differences were found")와 `test` 도 같은 부류다.
- **고치는 길은 "이 종료 상태는 내가 본다"고 적는 것이다.** 2번처럼 `|| true` 를 붙이거나 3번처럼 `if` 의 조건에 둔다 — 둘 다 (2)절의 무시되는 자리다. `|| true` 는 진짜 오류(파일 없음 — 2)도 함께 삼키므로, 구분이 필요하면 `cmd || rc=$?` 로 받아 수를 직접 본다(`v-more.sh`).
- **4 — `[ … ] && 명령` 으로 끝나는 함수.** 조건이 거짓이면 이 줄의 종료 상태는 1 이고, 그것이 함수의 종료 상태가 된다. 함수 **안**에서는 `&&` 의 앞이라 무시됐지만, 함수를 **부른 줄**은 0 이 아닌 수를 돌려준 단순 명령일 뿐이라 셸이 끝났다. (2)절 끝의 "복합 명령은 지나간다"는 예외에 함수 호출은 들지 않는다.
- 같은 줄이 함수 밖에 있으면 지나간다(6번). 5번처럼 `if` 로 적으면 조건이 거짓일 때 `if` 의 종료 상태가 0 이라 어디에 두어도 안전하다.
- bash 의 `(( i++ ))` 는 `i` 가 0 일 때 종료 상태가 1 이라 같은 자리에서 끝난다(03번 주제 (8)절). `(( ++i ))` 나 `i=$((i + 1))` 은 지나갔다(`v-bash.sh`).
- `cmd; rc=$?` 는 `-e` 아래에서 쓸 수 없는 꼴이다. `cmd` 가 실패하면 `rc=$?` 에 닿기 전에 끝난다. `rc=0; cmd || rc=$?` 로 적는다 — `sh -c 'exit 7'` 로 해 보면 앞의 꼴은 7 로 끝났고 뒤의 꼴은 `rc=7` 을 찍었다(`v-more.sh`).

### (8) 옵션이 닿는 곳 — 서브셸은 물려받고 새 프로세스는 받지 않는다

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

- `$-` 는 켜져 있는 옵션의 글자를 담는다. `e` 와 `u` 가 들어 있다(나머지 `h` · `B` 는 bash 가 기본으로 켜 두는 것이다. dash 는 `[ue]` 였다).
- **서브셸은 옵션을 물려받는다.** 셸 옵션은 서브셸이 베끼는 환경에 든다(06번 주제 (4)절). 표준도 `-e` 를 두고 "This requirement applies to the shell environment and each subshell environment separately" 라고 적는다 — 서브셸 안의 실패는 그 서브셸을 끝내고, 바깥은 서브셸의 종료 상태를 보고 다시 판정한다.
- **새 프로세스는 받지 않는다.** `sh child.sh` 로 돌린 스크립트의 옵션은 비어 있었고 `false` 를 지나갔다. 옵션은 `export` 되는 변수가 아니다. 부르는 스크립트마다 제 첫머리에서 켜야 한다(bash 끼리는 `SHELLOPTS` 를 `export` 해 건네는 예외가 있다 — 「더 들어가면」).
- 불린 스크립트에서 켜려면 스크립트 안에 `set -eu` 를 적거나, 셸을 부를 때 `sh -e 파일` 로 준다. 마지막 줄의 `sh -e child.sh` 는 `false` 에서 1 로 끝났고, 그 실패를 본 부모도 `-e` 로 끝났다.
- `#!/bin/bash -e` 처럼 첫 줄에 적은 옵션은 파일을 직접 실행할 때만 쓰인다. `./sb.sh` 는 `false` 에서 끝났고 같은 파일을 `bash sb.sh` 로 돌리자 끝까지 갔다(`v-shebang.sh`). 그래서 옵션은 첫 줄이 아니라 `set` 줄로 적는다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `set -e` · `set -o errexit` | 묻지 않은 실패에서 셸을 끝낸다 | POSIX |
| `set -u` · `set -o nounset` | 없는 변수(`$@` · `$*` 빼고)를 꺼내면 끝낸다 | POSIX |
| `set -o pipefail` | 파이프라인의 종료 상태를 0 이 아닌 맨 오른쪽 것으로 | POSIX.1-2024(앞 판에는 없다) · bash · dash 0.5.13 의 매뉴얼 |
| `set +e` · `set +u` · `set +o pipefail` | 끈다 | 위와 같다 |
| `set -euo pipefail` | 셋을 한 줄로 | 위 셋의 합 |
| `cmd \|\| true` · `if cmd` · `cmd \|\| rc=$?` | 이 명령의 실패는 내가 본다 | POSIX |
| `${x-}` · `${x:-기본}` · `$#` | 없어도 되는 변수 · 인자 수 | POSIX |
| `shopt -s inherit_errexit` | 명령 치환 안에서도 `-e` 를 켜 둔다 | bash |
| `trap '…' ERR` · `set -E` | `-e` 가 끝낼 자리에서 먼저 도는 명령 · 함수와 서브셸에도 건다 | bash |
| `$-` · `set -o` | 켜진 옵션의 글자 · 옵션 목록 | POSIX(목록의 꼴은 정해지지 않음) |

## 어디서 틀리나

### 1. ★ 실패를 잡으려고 적은 `f || …` 가 함수 안의 `-e` 를 끈다

- `deploy || rollback` · `if build; then` · `check && publish` 는 모두 함수를 조건 자리에서 부른다. 함수 몸통의 `-e` 가 꺼져서 중간 단계가 실패해도 마지막 명령의 0 으로 끝난다((3)절).
- 함수가 실패를 스스로 돌려주게 적는다 — 단계마다 `step || return 1`. 이 꼴은 어떻게 불려도 같다.

### 2. ★ `local v=$(cmd)` 와 인자 속의 `$(cmd)` 에 기댄다

- 둘 다 치환의 실패를 가린다((4)절). `curl "$(make_url)"` 에서 `make_url` 이 실패하면 빈 인자로 `curl` 이 돈다.
- 값을 먼저 변수에 받는다 — `url=$(make_url)` 은 대입만 있는 줄이라 실패가 드러난다. 함수 안에서는 `local url; url=$(make_url)`.

### 3. `grep` · `diff` · `(( i++ ))` 가 스크립트를 끝낸다

- "없다" · "다르다" · "값이 0 이다"를 1 로 답하는 명령은 `-e` 에게 실패다((7)절). `pipefail` 까지 켜면 파이프라인 한가운데의 `grep` 도 같다((5)절).
- 그 명령을 `if` 의 조건에 두거나 `|| true` 를 붙인다. 붙일 때는 진짜 오류도 함께 삼킨다는 것을 안다.

### 4. `#!/bin/sh` 에 `set -euo pipefail` 을 적는다

- 이 PC의 `sh`(dash 0.5.12)는 첫 줄에서 `Illegal option` 으로 끝났다((5)절). 다른 기계의 `sh` 는 받을 수도 있어서, 한 곳에서 돌았다는 것이 근거가 되지 않는다.
- `pipefail` 이 필요하면 `#!/bin/bash` 로 적는다. `sh` 로 남기려면 `set -eu` 까지만 쓰고 파이프의 앞쪽 실패는 따로 잡는다.

### 5. `-u` 아래에서 `[ -z "$1" ]` · `"$OPTIONAL"` 을 적는다

- 없는 것을 검사하려던 줄이 없는 것 때문에 끝난다((6)절). `${1-}` · `${OPTIONAL:-}` 로 꺼내거나 `$#` 을 본다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| `-e` 는 `if` · `while` · `until` · `elif` 의 조건, `&&` · `\|\|` 의 마지막이 아닌 명령, `!` 파이프라인에서 무시된다 | **POSIX 보장** | `set` |
| 조건 자리에서 부른 함수의 몸통 전체에서 무시된다 | **POSIX 보장**(APPLICATION USAGE 가 예로 든다) · bash 매뉴얼이 문장으로 적는다 | `set` · bash(1) · (3)절 실측 |
| 파이프라인은 전체의 종료 상태로만 판정한다 · 인자 속 명령 치환의 실패는 셸을 끝내지 않는다 | **POSIX 보장** | `set` |
| `pipefail` 의 뜻(0 이 아닌 맨 오른쪽) | **POSIX 보장**(POSIX.1-2024 부터) | XCU 2.9.2 · `set` 변경 기록 |
| dash 0.5.12 는 `pipefail` 을 받지 않는다 | **구현(판마다 다름)** | (5)절 실측 · dash 저장소의 매뉴얼 |
| `-u` 는 `$@` · `$*` 를 빼고, 비대화형 셸을 끝낸다 | **POSIX 보장** | `set` · XCU 2.8.1 |
| `-u` 로 끝날 때 bash 는 1, dash 는 2 | **구현(셸마다 다름)** | (6)절 실측 |
| 산술 확장 안의 없는 변수에 dash 0.5.12 는 `-u` 를 적용하지 않는다 | **구현** — 표준(2024)은 적용하라고 적는다 | `set` · (6)절 실측 |
| 명령 치환 안에서 bash 기본 모드는 `-e` 를 끈다 | **구현(bash)** — posix 모드와 dash 는 켜 둔다. 표준의 예 `set -e; echo $(false; echo one) two` 도 치환의 서브셸이 `false` 에서 끝난다고 적는다 | bash(1) · `set` · (4)절 실측 |
| `ERR` 트랩 · `inherit_errexit` · `PIPESTATUS` | **구현(bash)** | bash(1) |
| `/usr/bin/env bash -e` 를 첫 줄에 적으면 `'bash -e'` 라는 파일을 찾는다 | **이 PC의 관찰** | `v-shebang.sh` |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 위에서 아래로 한 번 도는 배포 · 빌드 스크립트(bash) | 첫머리에 `set -euo pipefail` | 묻지 않은 실패 · 오타 난 변수 · 파이프 앞쪽의 실패에서 멈춘다 |
| `#!/bin/sh` 스크립트 | `set -eu` | `pipefail` 은 `sh` 에 따라 첫 줄에서 끝난다 |
| 실패가 중요한 함수 | 단계마다 `\|\| return 1` | 부르는 꼴에 따라 `-e` 가 꺼진다 |
| "없다"가 답인 명령(`grep` · `diff`) | `if cmd` 또는 `cmd \|\| true` | 1 이 실패가 아니다 |
| 종료 상태의 수를 직접 써야 할 때 | `rc=0; cmd \|\| rc=$?` | `cmd; rc=$?` 는 닿지 않는다 |
| 종료 상태가 약속된 프로그램(훅 · 검사기) | `-e` 에 기대지 않고 경로마다 `exit 수` | `-e` 는 실패한 명령의 수로 끝나서 약속 밖의 수가 나간다 — [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md) |

## 핵심 문장

- `set -e` 는 **아무도 묻지 않은 실패**에서 셸을 끝낸다. `if` · `while` 의 조건, `&&` · `||` 의 마지막이 아닌 명령, `!` 뒤에서는 물러난다.
- 조건 자리에서 부른 **함수의 몸통 전체**에서 `-e` 가 꺼진다. 안에서 다시 켜도 소용없고, 표준도 함수 안의 `-e` 에 기대지 말라고 적는다.
- `local v=$(cmd)` 와 인자 속의 `$(cmd)` 는 실패를 가린다. bash 기본 모드는 명령 치환 안에서 `-e` 를 끈다.
- `pipefail` 은 파이프라인의 종료 상태를 **0 이 아닌 맨 오른쪽 것**으로 바꾼다. POSIX.1-2024 에 새로 들어와 `sh` 마다 받는지가 다르다.
- `set -u` 는 **없는** 변수만 잡고 빈 값은 잡지 못한다. `$@` · `$*` 는 빠지고, 없어도 되는 것은 `${x-}` 로 꺼낸다.
- 0 이 아닌 수로 "아니오"를 답하는 명령(`grep` · `diff` · `(( 0 ))`)은 `if` 나 `|| true` 로 "내가 본다"고 적어야 한다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 07번)
- [`../03-exit-status-and-conditionals`](../03-exit-status-and-conditionals/2-summary.md) — 종료 상태 · `&&` `||` · 대입과 `local` 뒤의 `$?` · `(( ))`
- [`../04-pipes-redirection-and-file-descriptors`](../04-pipes-redirection-and-file-descriptors/2-summary.md) — 파이프라인 · `PIPESTATUS` · 닫힌 파이프
- [`../05-variables-arrays-and-parameter-expansion`](../05-variables-arrays-and-parameter-expansion/2-summary.md) — 변수의 세 상태 · `${x-}` 와 `${x:-}`
- [`../06-functions-subshells-and-scope`](../06-functions-subshells-and-scope/2-summary.md) — 서브셸이 베끼는 것 · 새 프로세스가 받는 것
- [`issue/shell/errexit-ignored-in-condition`](../../../../issue/shell/errexit-ignored-in-condition/2-summary.md) · [`issue/shell/exit-status-semantics`](../../../../issue/shell/exit-status-semantics/2-summary.md) · [`issue/shell/closed-pipe-sigpipe`](../../../../issue/shell/closed-pipe-sigpipe/2-summary.md) — 이 규칙들에서 난 사고의 카드
- POSIX.1-2024 XCU [2.8.1 Consequences of Shell Errors · 2.9.2 Pipelines · 2.15 의 `set`(DESCRIPTION · APPLICATION USAGE · RATIONALE · CHANGE HISTORY)](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) · [`grep`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/grep.html) · [`diff`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/diff.html) 의 EXIT STATUS
- POSIX.1-2017(Issue 7 · 2018 Edition) XCU [2장](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html) — `pipefail` 이 없던 앞 판
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 4.3.1 The Set Builtin · 4.3.2 The Shopt Builtin · 3.7.3 Command Execution Environment(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)
- [dash 저장소의 `src/dash.1`(v0.5.13)](https://git.kernel.org/pub/scm/utils/dash/dash.git/tree/src/dash.1?h=v0.5.13) — `pipefail` 이 든 매뉴얼

## 용어 풀이

- **errexit** — `set -e` 의 긴 이름. 묻지 않은 실패에서 셸을 끝내는 옵션.
- **nounset** — `set -u` 의 긴 이름. 없는 변수를 꺼내면 오류로 만드는 옵션.
- **pipefail** — 파이프라인의 종료 상태를 모든 명령에서 얻게 하는 옵션. 한 글자 이름이 없어 `-o` 뒤에 이름으로 적는다.
- **조건 자리** — 이 글에서 `-e` 가 무시되는 자리를 묶어 부른 말. `if` · `elif` · `while` · `until` 의 조건, `&&` · `||` 의 마지막이 아닌 명령, `!` 뒤의 파이프라인이다.
- **ERR 트랩** — bash 에서 `-e` 가 셸을 끝낼 조건과 같은 조건에서 도는 명령. 표준에는 없다.

## 더 들어가면

- bash 의 `trap '…' ERR` 은 `-e` 가 끝낼 자리에서 먼저 돈다("These are the same conditions obeyed by the errexit (-e) option"). `trap 'echo "줄 $LINENO 종료 상태 $?"' ERR` 은 끝나기 전에 줄 번호와 1 을 찍었다. `-e` 없이 걸면 `-e` 가 끝냈을 실패마다 돌고 스크립트는 계속 간다(`if false` · `false || true` 에서는 돌지 않았다). 함수 안의 실패에서는 돌지 않았고 `set -E` 를 켜자 돌았다(`v-bash.sh`). dash 에는 없다.
- bash 에서 `set -u` 는 빈 배열의 `"${arr[@]}"` 를 지나가고(매뉴얼: "or array variables subscripted with "@" or "*"") 없는 원소 `${arr[0]}` 에서 끝났다(`v-bash.sh`).
- 잠깐 끄려면 `set +e` 뒤에 다시 `set -e` 를 한다. 끈 동안 `false` 뒤의 `$?` 는 1 이었고 다시 켠 뒤의 `false` 에서 끝났다(`v-more.sh`). 명령 하나라면 `cmd || rc=$?` 쪽이 켜고 끄는 줄을 잊을 일이 없다.
- 첫 줄에 `#!/usr/bin/env bash -e` 를 적은 파일은 이 PC에서 `/usr/bin/env: 'bash -e': No such file or directory`(127)였다. `env -S` 를 쓴 `#!/usr/bin/env -S bash -e` 는 돌았다(`v-shebang.sh`). 첫 줄에서 해석기 뒤에 오는 것은 인자 하나(`[optional-arg]`)로 건네진다(리눅스 execve(2)의 Interpreter scripts).
- bash 는 켜진 옵션을 `SHELLOPTS` 변수에도 담는다. `export SHELLOPTS` 뒤에 부른 `bash child.sh` 는 `-e` 가 켜진 채 시작해 `false` 에서 끝났다(`v-shebang.sh`). 부르는 모든 bash 스크립트의 동작이 바뀌므로 알고만 둔다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.8.1 · 2.9.2 · 2.15 의 `set`, 유틸리티 `grep` · `diff`. 앞 판은 POSIX.1-2017(Issue 7 · 2018 Edition)의 XCU 2장. bash 는 이 PC의 `man bash`(GNU Bash 5.2)와 웹의 Bash Reference Manual(5.3), dash 는 이 PC의 `man dash`(0.5.12)와 공식 저장소의 `src/dash.1`(`v0.5.12` · `v0.5.13` 태그).\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`v-more` · `v-bash` · `v-shebang`)도 같은 날 돌렸다.\
**판** — 셸마다 다르다고 적은 자리(명령 치환 안의 `-e` · `pipefail` 을 받는가 · `-u` 의 종료 상태와 산술 확장)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. bash 5.3 과 dash 0.5.13 은 돌리지 않았다.
