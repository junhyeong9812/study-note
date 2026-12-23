# shell/syntax/03 — 종료 상태와 조건 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `첫째 1` · `둘째 0` — 44 는 300 을 256 으로 나눈 나머지, 143 은 128 + 15

**출력**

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

**왜 그런가**

- `$?` 는 바로 앞 명령의 종료 상태다. 첫 `echo` 는 `false` 의 1 을 찍는다.
- 둘째 `echo` 가 보는 "바로 앞 명령"은 첫 `echo` 다. 그 명령은 성공했으므로 0 을 찍는다. 뒤에 쓸 값은 `cmd; rc=$?` 로 바로 옮긴다.
- `exit 300` 뒤에는 44 다. 종료 상태는 8비트에 담겨 300 − 256 = 44 가 보였다. 셸의 `exit` 에 300 을 준 결과는 표준이 정하지 않으므로 0 ~ 255 만 쓴다.
- SIGTERM 으로 끝난 명령 뒤에는 143 이다. 이 수는 명령이 낸 것이 아니라 **셸이 만든** 것이다. 표준은 "128 보다 큰 값"까지만 정하고, bash 는 128 + 시그널 번호(15)로 쓴다. `kill -l 143` 이 `TERM` 으로 되돌린다.

### 2. 0 · 1 · 0 — `local` 이 명령이라서 그 성공이 남는다

**출력**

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

**왜 그런가**

- `false | true` 뒤는 **0** 이다. 파이프라인의 종료 상태는 맨 오른쪽 명령의 것이고 앞 명령의 실패는 사라진다.
- `x=$(false)` 뒤는 **1** 이다. 명령 이름이 없는 대입은 마지막 명령 치환의 종료 상태를 남긴다.
- `local z=$(false)` 뒤는 **0** 이다. 이 줄에서 실행된 명령은 `local` 이고, `local` 은 변수를 만드는 데 성공했다. 명령 치환의 1 은 `local` 의 0 에 덮였다. `export` 도 같다.
- 고치는 법은 선언과 대입을 나누는 것이다 — `local z; z=$(cmd)`. 둘째 줄은 명령 이름이 없는 대입이라 명령 치환의 종료 상태가 남는다(출력의 마지막 줄 1).

### 3. `bar` — `||` 는 A 가 아니라 `A && B` 전체의 종료 상태를 본다

**출력**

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

**왜 그런가**

- `&&` 와 `||` 는 우선순위가 같고 왼쪽부터 묶인다. `true || echo foo && echo bar` 는 `(true || echo foo) && echo bar` 다. 왼쪽 묶음이 0 이므로 `echo bar` 가 실행된다.
- `A && B || C` 도 `(A && B) || C` 로 읽힌다. A 가 성공해 B 가 실행되고, B 가 실패하면 왼쪽 묶음의 종료 상태가 0 이 아니게 되어 **C 도 실행된다.**
- `if A; then B; else C; fi` 는 A 의 종료 상태만으로 가지를 고른다. A 가 성공했으면 B 의 결과와 상관없이 C 는 실행되지 않는다. `if` 의 종료 상태는 실행된 가지(B)의 1 이다.
- 그래서 가지가 둘이면 `if` 를 쓴다. `A && B || C` 가 `if` 와 같아지는 것은 B 가 실패할 수 없을 때뿐이다.

### 4. 0 · `0` 이 찍힌다 — 조건의 실패는 `if` 의 실패가 아니고, `[` 도 `$?` 를 덮는다

**출력**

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

**왜 그런가**

- `if false; then echo x; fi` 뒤의 `$?` 는 **0** 이다. 표준은 실행된 가지가 없는 `if` 의 종료 상태를 0 으로 정한다. 조건 명령의 1 은 길을 고르는 데 쓰이고 끝난다.
- `if [ $? -ne 0 ]; then echo "$?"; fi` 는 **0** 을 찍는다. `[ $? -ne 0 ]` 이 실행될 때 `$?` 는 3 이라서 조건은 참이다. 그런데 `[` 도 명령이고 그 종료 상태가 0 이므로 `then` 안의 `$?` 는 이미 0 이다.
- 3 을 얻으려면 다른 명령이 끼기 전에 옮긴다 — `sh -c 'exit 3'; rc=$?` 뒤에 `if [ "$rc" -ne 0 ]; then echo "$rc"; fi`.
- 조건 명령을 `if` 자리에 바로 쓰면 `else` 안의 첫 명령에서 그 종료 상태를 볼 수 있다(출력의 셋째 줄). 실패만 가리면 되면 `if ! cmd; then` 으로 충분하다.

### 5. 0 과 1 — 빈 변수가 사라지면 `[ -n ]` 은 인자 하나짜리 검사가 된다

**출력**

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

**왜 그런가**

- `[` 는 명령이고, 받은 인자의 수로 뜻을 정한다(닫는 `]` 는 세지 않는다).
- `[ -n $x ]` — 인용 없는 빈 변수는 인자 0개가 되어 `[` 가 받는 것은 `-n` **하나**다. 인자 하나의 규칙은 "그 인자가 빈 글자가 아니면 참"이다. `-n` 이라는 글자는 비어 있지 않으므로 **0(참)** 이다.
- `[ -n "$x" ]` — 빈 인자가 남아 인자 **둘**이다. 인자 둘의 규칙에서 `-n` 은 연산자로 읽히고, 길이가 0 이므로 **1(거짓)** 이다.
- `[a = a ]` 는 `[a` 라는 이름의 명령을 찾는다. 그런 명령이 없어 127 이다. `[` 뒤의 빈칸이 명령 이름과 인자를 가른다.
- `[ a=b ]` 는 인자가 `a=b` 하나다. 비어 있지 않으므로 0 이다. 비교가 되려면 `[ a = b ]` 처럼 연산자가 따로 떨어진 인자여야 한다.

### 6. 0 · 1 · 1 · 0 — 넷째는 `9` 라는 파일을 만든다

**출력**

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

**왜 그런가**

- `[ 010 -eq 10 ]` 은 **0** 이다. `-eq` 는 정수로 견주고 두 수는 같다.
- `[ 010 = 10 ]` 은 **1** 이다. `=` 는 글자로 견주고 글자 셋과 글자 둘은 다르다.
- `[ 9 \< 10 ]` 은 **1** 이다. `\<` 는 글자의 차례를 견준다. 첫 글자 `9` 가 `1` 보다 뒤라서 "9 가 앞"은 거짓이다. 수의 크기는 `-lt` 로 묻는다(0 이었다).
- `[ 10 > 9 ]` 는 **0** 이다. 인용 없는 `>` 는 리디렉션이라서 셸이 `9` 라는 파일을 만들고 `[ 10 ]` 을 실행한다. 인자 하나가 비어 있지 않으니 참이다. 폴더에는 빈 파일 `9` 가 생긴다.
- `[ abc -eq 1 ]` 은 거짓(1)이 아니라 **오류(2)** 다. `[` 는 식을 검사하지 못했다는 뜻으로 1 보다 큰 값을 낸다. `if` 는 둘 다 `else` 로 보내므로 종료 상태를 직접 봐야 구별된다.

### 7. 0 · 1 · 2 — 그리고 `[[ $n -eq 0 ]]` 는 참, dash 에서는 `else`

**출력**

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
===== 소스: e8b-dbracket-sh.sh =====
# sh 스크립트에서 [[ 를 쓰면
f=abc
if [[ $f = a* ]]; then echo "맞았다"; else echo "else 로 갔다"; fi
echo "종료 상태 -> $?"
===== 명령: bash e8b-dbracket-sh.sh =====
맞았다
종료 상태 -> 0
(exit 0)
===== 명령: dash e8b-dbracket-sh.sh =====
e8b-dbracket-sh.sh: 3: [[: not found
else 로 갔다
종료 상태 -> 0
(exit 0)
```

**왜 그런가**

- `[[ $f = my* ]]` 는 **0** 이다. `[[ … ]]` 안의 낱말은 나누지 않아 `$f` 가 한 낱말이고, `=` 의 오른쪽은 패턴이라 `my` 로 시작하는지를 묻는다.
- `[[ $f = "my*" ]]` 는 **1** 이다. 인용한 부분은 글자 그대로 견준다. 값은 글자 `my*` 와 같지 않다.
- `[ -f $f ]` 는 **2** 다. `[` 는 명령이라 `$f` 가 먼저 둘로 나뉘어 `-f` · `my` · `report.txt` 셋을 받고, 가운데가 연산자가 아니라서 오류다.
- `[[ $n -eq 0 ]]` 는 **0(참)** 이다. `[[` 안의 `-eq` 는 양쪽을 산술식으로 읽는다. `abc` 는 변수 이름으로 읽히고 없는 변수는 0 이다.
- dash 에서는 `else` 가 실행된다. dash 에는 `[[` 가 없어 그 이름의 명령을 찾다가 127 이 된다. `if` 는 0 이 아닌 값을 모두 거짓으로 다루므로 멈추지 않고 `else` 로 가고, 스크립트는 0 으로 끝난다.

### 8. 1 · 0 · 1 — `(( i++ ))` 는 더하고도 "실패"를 남긴다

**출력**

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

**왜 그런가**

- `(( 식 ))` 은 식의 값이 0 이 아니면 종료 상태 0, 값이 0 이면 종료 상태 1 을 낸다. `(( 0 ))` 은 **1**, 참인 비교 `(( 3 > 2 ))` 는 값이 0 이 아니라서 **0** 이다.
- `i=0` 뒤의 `(( i++ ))` 는 종료 상태 **1** 이고 `i` 는 **1** 이 된다. `i++` 의 값은 더하기 전의 0 이기 때문이다. 일은 됐는데 종료 상태는 실패다.
- `j=$(( j + 1 ))` 은 산술 **확장**을 대입하는 줄이다. 명령 치환이 없는 대입이므로 식의 값과 상관없이 종료 상태가 0 이다. 표준에 있는 꼴이라 dash 에서도 돈다.
- `(( ))` 는 bash 의 문법이다. 이 PC의 dash 는 괄호 두 겹의 서브셸로 읽어 127 을 냈다.

### 9. ① 보장 ② 구현 ③ 보장 ④ 구현 ⑤ 관찰

**왜 그런가**

- ① **POSIX 보장** — XCU 2.9.2 가 `pipefail` 이 꺼져 있을 때 맨 오른쪽 명령의 종료 상태로 정한다.
- ② **구현(bash)** — 표준은 시그널로 끝난 명령에 "128 보다 큰 값"만 요구한다. 128 + 15 = 143 은 bash 의 매뉴얼이 적은 값이고 이 PC의 dash 도 같았다.
- ③ **POSIX 보장** — XCU 2.9.3 "shall have equal precedence and shall be evaluated with left associativity".
- ④ **구현(bash)** — `[[` 는 표준이 결과를 정하지 않은 낱말이다. 패턴으로 읽는 것은 bash 매뉴얼의 규칙이고 dash 에는 `[[` 가 없다.
- ⑤ **이 PC의 관찰** — 표준은 `false` 를 1 ~ 125 의 어느 값으로만 정한다. 1 은 이 PC에서 본 값이다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 종료 상태(`e1-status.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 출력 | 1 · 9 |
| 누구의 것이 남나(`e2-whose.sh`) | 〃 | 셋 다 같은 여섯 줄 | 2 |
| `&&` · `\|\|`(`e3-andor.sh`) | 〃 | 셋 다 같은 출력 | 3 |
| `if`(`e4-if.sh`) | 〃 | 셋 다 같은 다섯 줄 | 4 |
| `[` 의 인자 수(`e5-test-args.sh`) | 〃 | 종료 상태는 같고 dash 는 오류 문구만 다름 | 5 |
| `/usr/bin/[`(`e6-command.sh`) | `bash` · `dash` | 파일이 있고 `/usr/bin/[ a = a ]` 는 0 | 정리 글 (5)절 |
| 비교(`e7-compare.sh`) | `bash` · `dash` · `bash --posix` | `[ 9 < 10 ]` 의 종료 상태만 dash 가 2 | 6 |
| `[[`(`e8-dbracket.sh` · `e8b-dbracket-sh.sh`) | `bash` · `dash` | dash 는 `[[: not found` · 127 | 7 |
| `((`(`e9-arith.sh`) | `bash` · `dash` | dash 는 `0: not found` · 127 | 8 |
| `-a` · `-o`(`e10-ao.sh`) | `bash` · `dash` · `bash --posix` | `[ "!" -a "" ]` 가 bash 1 · dash 2 | 「더 들어가면」 |
| `==`(`e11-eqeq.sh`) | `bash` · `dash` | bash 0 · dash 2 | 정리 글 「어디서 틀리나」 4 |
| `set -e` 와 `(( i++ ))`(`e12-errexit.sh`) | `bash` | 그 줄에서 끝나고 종료 상태 1 | 정리 글 (8)절 |
| `readonly` · 권한 없는 폴더(`e13-misc.sh`) | `bash` · `dash` | 0 · `cd` 의 오류 뒤에 "없다" | 정리 글 (2)절 · 「어디서 틀리나」 1 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 시그널로 끝난 명령의 종료 상태 | **셸**(표준은 128 보다 큰 값까지만) |
| `[[` · `((` 를 읽는가 | **셸**(bash 는 읽음 · dash 는 127) |
| `[ a == a ]` · `-a` · `-o` | **셸**(dash 0.5.12 는 `==` 에 오류) |
| 리디렉션이 실패한 `[` 의 종료 상태 | **셸**(bash 1 · dash 2) |
| `false` · `grep` 이 내는 값 | **그 명령**(문서를 본다) |
| 오류 문구 | **셸과 로캘** |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸다.\
★ **근거로 읽을 항목** — 종료 상태의 수 · 어느 가지가 실행됐는가. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다) · `Terminated` 같은 셸의 알림 줄.
