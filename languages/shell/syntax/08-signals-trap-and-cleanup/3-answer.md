# shell/syntax/08 — 시그널 · trap · 뒷정리 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. USR1 은 트랩을 돌리고 이어 가고 USR2 는 무시된다 — 푼 뒤의 USR1 은 셸을 138 로 끝낸다

**출력**

```text
===== 소스: e1-trap.sh =====
# trap 을 걸고 · 보고 · 푼다
trap 'echo "  USR1 을 받았다"' USR1
trap '' USR2
trap
kill -USR1 $$; echo "1 USR1 뒤에도 돈다"
kill -USR2 $$; echo "2 USR2 는 무시했다"
trap - USR1 USR2
echo "3 푼 뒤의 목록: [$(trap)]"
kill -USR1 $$; echo "4 여기는 오지 않는다"
===== 명령: bash e1-trap.sh =====
trap -- 'echo "  USR1 을 받았다"' SIGUSR1
trap -- '' SIGUSR2
  USR1 을 받았다
1 USR1 뒤에도 돈다
2 USR2 는 무시했다
3 푼 뒤의 목록: []
(exit 138)
```

**왜 그런가**

- USR1 을 받으면 걸어 둔 명령이 돌아 `받음` 이 찍히고, 스크립트는 하던 자리에서 다음 줄로 간다. 트랩은 스크립트를 끝내지 않는다.
- USR2 에는 빈 글 `''` 을 걸었다. 빈 글은 "무시하라"는 뜻이라 아무 일도 생기지 않고 다음 줄이 돈다.
- `trap - USR1 USR2` 는 두 조건을 처음 동작으로 되돌린다. USR1 의 처음 동작은 프로세스를 끝내는 것이라 셸이 그 줄에서 끝나고, 종료 상태는 138(128 + 10)이다.
- 따옴표 질문: 큰따옴표로 건 트랩은 `first` 를, 작은따옴표로 건 트랩은 `second` 를 찍는다(`v-more.sh`).
- 큰따옴표 안의 `$who` 는 `trap` 줄을 읽을 때 펼쳐져 `echo first` 가 걸린다. 작은따옴표 안의 `$who` 는 글자 그대로 걸렸다가, 트랩이 돌 때 `eval` 하듯 읽히면서 그때의 값으로 펼쳐진다.
- 인자 없는 `trap` 이 찍는 조건의 이름은 bash 가 `SIGUSR1`, dash 와 `bash --posix` 가 `USR1` 이다. 나머지 출력은 세 셸이 같다.

### 2. 찍는 수와 종료 상태는 0 · 3 · 1 로 같다 — 트랩에서 돈 명령의 수는 셸의 것이 되지 않고, `exec` 뒤에는 돌 셸이 없다

**출력**

```text
===== 소스: e2-exit.sh =====
# EXIT 트랩 — 어느 길로 끝나도 돈다 (줄마다 서브셸 하나)
( trap 'echo "  뒷정리 (\$?=$?)"' EXIT; : );                      echo "1 끝까지 간다               -> $?"
( trap 'echo "  뒷정리 (\$?=$?)"' EXIT; exit 3; echo "안 온다" );  echo "2 exit 3                    -> $?"
( trap 'echo "  뒷정리 (\$?=$?)"' EXIT; set -e; false; echo "안 온다" ); echo "3 set -e 와 false           -> $?"
( trap 'echo "  뒷정리 안의 exit 9"; exit 9' EXIT; exit 3 );        echo "4 exit 3 인데 트랩이 exit 9 -> $?"
( trap 'echo "  첫째"' EXIT; trap 'echo "  둘째"' EXIT; : );        echo "5 두 번 걸었다              -> $?"
( trap 'echo "  뒷정리"' EXIT; exec true );                        echo "6 exec true                 -> $?"
===== 명령: bash e2-exit.sh  (dash · bash --posix 도 같은 출력) =====
  뒷정리 ($?=0)
1 끝까지 간다               -> 0
  뒷정리 ($?=3)
2 exit 3                    -> 3
  뒷정리 ($?=1)
3 set -e 와 false           -> 1
  뒷정리 안의 exit 9
4 exit 3 인데 트랩이 exit 9 -> 9
  둘째
5 두 번 걸었다              -> 0
6 exec true                 -> 0
(exit 0)
```

**왜 그런가**

- ① 끝까지 간 서브셸은 트랩이 0 을 찍고 0 으로 끝난다. ② `exit 3` 은 3 을 찍고 3 으로, ③ `set -e` 뒤의 `false` 는 1 을 찍고 1 로 끝난다.
- 세 길 모두 표준의 "셸이 정상으로 끝난다(exits)"에 든다. EXIT 조건은 그때 생긴다.
- 트랩 안의 `$?` 는 셸이 끝나려던 종료 상태다. 트랩의 명령이 0 으로 끝나도 셸의 종료 상태는 그 수 그대로다 — 트랩은 끝나는 길에 끼어 도는 것이지 종료 상태를 정하는 마지막 명령이 아니다.
- 트랩이 셸을 스스로 끝내면 달라진다. `exit 9` 를 부른 트랩은 셸을 9 로 끝낸다(4번 줄). `set -e` 를 켠 셸에서는 트랩 안의 실패도 셸을 끝내 종료 상태를 바꾼다.
- 같은 조건에 두 번 걸면 뒤의 것만 돈다. `둘째` 만 찍혔다. 한 조건에 걸리는 명령은 하나이고 새로 걸면 앞의 것을 덮는다.
- `exec true` 로 끝난 서브셸은 트랩을 돌리지 않는다(6번 줄). `exec` 는 셸 자신을 `true` 로 바꾼다. 끝난 것은 `true` 이고, 트랩을 기억하던 셸은 이미 없다.

### 3. bash 는 `뒷정리` 를 찍고 dash 는 찍지 않는다(둘 다 143) — 표준은 시그널로 끝날 때의 EXIT 를 "돌 수 있다"로 두었다

**출력**

```text
===== 소스: e3-signal.sh =====
# 시그널로 끝날 때 EXIT 트랩은 도는가 — 자식 셸 하나씩에 SIGTERM 을 보낸다 ($SH = 이 스크립트를 돌린 셸)
exec 2>/dev/null   # 셸이 찍는 Terminated 줄은 버린다
$SH -c 'trap "echo \"  EXIT 트랩\"" EXIT; kill -TERM $$; echo "  죽지 않았다"'
echo "1 EXIT 만 걸었다               -> $?"
$SH -c 'trap "echo \"  EXIT 트랩\"" EXIT; trap "exit 143" TERM; kill -TERM $$; echo "  죽지 않았다"'
echo "2 TERM 에 exit 143 을 걸었다   -> $?"
$SH -c 'trap "echo \"  EXIT 트랩\"" EXIT; trap "echo \"  TERM 트랩\"" TERM; kill -TERM $$; echo "  죽지 않았다"'
echo "3 TERM 에 exit 없는 명령       -> $?"
===== 명령: SH=bash bash e3-signal.sh  (bash --posix 도 같은 출력) =====
  EXIT 트랩
1 EXIT 만 걸었다               -> 143
  EXIT 트랩
2 TERM 에 exit 143 을 걸었다   -> 143
  TERM 트랩
  죽지 않았다
  EXIT 트랩
3 TERM 에 exit 없는 명령       -> 0
(exit 0)
===== 명령: SH=dash dash e3-signal.sh =====
1 EXIT 만 걸었다               -> 143
  EXIT 트랩
2 TERM 에 exit 143 을 걸었다   -> 143
  TERM 트랩
  죽지 않았다
  EXIT 트랩
3 TERM 에 exit 없는 명령       -> 0
(exit 0)
```

**왜 그런가**

- EXIT 만 건 셸이 SIGTERM 을 받으면 bash 는 EXIT 트랩을 돌린 뒤 끝나고, dash 는 트랩 없이 끝난다. 종료 상태는 둘 다 143 이다(1번 줄).
- 표준은 EXIT 조건이 셸이 정상으로 끝날 때 "shall occur", 시그널로 끝날 때 "may occur" 라고 적는다. "may" 는 해도 되고 안 해도 되는 자리다. 그래서 두 셸 모두 표준을 따른 것이다.
- 더할 한 줄은 `trap 'exit 143' TERM` 이다(SIGINT 에는 `trap 'exit 130' INT`). 시그널을 받은 셸이 `exit` 를 부르게 되어 "시그널로 끝남"이 "`exit` 로 끝남"으로 바뀐다. `exit` 로 끝나는 길은 EXIT 트랩이 보장된 길이다(2번 줄 — 두 셸이 같다).
- TERM 에 `exit` 없는 명령을 걸면 그 명령이 돌고 **스크립트는 계속 돈다**(3번 줄의 `죽지 않았다`). 트랩이 돌면 처음 동작(끝내기)은 일어나지 않는다.
- `trap cleanup EXIT INT TERM` 은 SIGTERM 에 `cleanup` 을 두 번 돌린다 — 시그널을 받았을 때 한 번, 계속 돌다 끝날 때 한 번(`v-more.sh`). 뒷정리는 EXIT 에만, 시그널에는 `exit` 만 건다.
- SIGKILL 은 걸 수도 무시할 수도 없는 시그널이다. 셸이 명령을 돌릴 틈 없이 끝난다. EXIT 와 TERM 에 트랩을 건 셸에 SIGKILL 을 보내자 아무것도 돌지 않고 137 로 끝났다(`v-more.sh`).

### 4. 끝줄의 `rm` 은 `exit 3` 과 SIGTERM 에서 폴더를 남기고, EXIT 트랩은 세 길 모두 치운다

**출력**

```text
===== 소스: e4-tmp.sh =====
# 임시 폴더 — 끝줄의 rm 과 EXIT 트랩 ($SH = 이 스크립트를 돌린 셸)
exec 2>/dev/null   # 셸이 찍는 Terminated 줄은 버린다
export TMPDIR="$PWD/w/tmp"; mkdir "$TMPDIR"
cat > w/job.sh <<'JOB'
tmp=$(mktemp -d) || exit 1
if [ "$1" = trap ]; then trap 'rm -rf "$tmp"' EXIT; trap 'exit 143' TERM; fi
echo data > "$tmp/part"
if [ "$2" = fail ]; then exit 3; fi
if [ "$2" = term ]; then kill -TERM $$; fi
rm -rf "$tmp"
JOB
for mode in none trap; do for how in ok fail term; do
  $SH w/job.sh "$mode" "$how"; rc=$?
  echo "$mode · $how -> $rc · 남은 폴더 $(ls "$TMPDIR" | wc -l)"; rm -rf "$TMPDIR"/tmp.*
done; done
f=$(mktemp)
echo "권한: mktemp -d $(stat -c %a "$(mktemp -d)") · mktemp $(stat -c %a "$f") · 이름: $(basename "$f" | sed 's/[A-Za-z0-9]/X/g; s/^XXX/tmp/')"
===== 명령: SH=bash bash e4-tmp.sh  (dash · bash --posix 도 같은 출력) =====
none · ok -> 0 · 남은 폴더 0
none · fail -> 3 · 남은 폴더 1
none · term -> 143 · 남은 폴더 1
trap · ok -> 0 · 남은 폴더 0
trap · fail -> 3 · 남은 폴더 0
trap · term -> 143 · 남은 폴더 0
권한: mktemp -d 700 · mktemp 600 · 이름: tmp.XXXXXXXXXX
(exit 0)
```

**왜 그런가**

- 끝줄에 `rm` 을 둔 쪽(`none`)은 끝까지 간 실행만 폴더를 치운다. `exit 3` 으로 나간 실행과 SIGTERM 을 받은 실행은 끝줄에 닿지 못해 폴더가 하나씩 남았다.
- 트랩을 건 쪽(`trap`)은 세 실행 모두 남은 폴더가 0 이다. `exit 3` 은 EXIT 트랩이 보장된 길이고, SIGTERM 은 `trap 'exit 143' TERM` 이 그 길로 바꿔 준다.
- 트랩을 `mktemp` 뒤에 거는 것은 지울 이름이 생긴 다음에 걸기 위해서다. `|| exit 1` 은 만들기가 실패했을 때 빈 `tmp` 로 다음 줄을 돌리지 않으려는 것이다 — 쓸 수 없는 `TMPDIR` 에서 `mktemp` 는 1 로 끝났다.
- 작은따옴표로 적으면 `"$tmp"` 가 트랩이 도는 때에 펼쳐진다. 그 안의 큰따옴표가 살아 있어 이름에 빈칸이 있어도 `rm` 의 인자 하나다.
- `mktemp` 는 「구현」 층이다. POSIX.1-2024 의 유틸리티 목록에 없고, 이 PC의 것은 GNU coreutils 9.4 다.
- 이 PC에서 `mktemp` 가 만든 파일은 600, `mktemp -d` 가 만든 폴더는 700 이었다. 이름은 `tmp.` 뒤에 임의의 글자 열 개가 붙는 꼴이다.

### 5. 앞에서 돌릴 때는 3초, `wait` 로 기다릴 때는 1초 — `wait` 의 138 은 `sleep` 이 끝났다는 뜻이 아니다

**출력**

```text
===== 소스: e5-when.sh =====
# 트랩은 언제 도는가 — 앞에서 도는 명령이 끝난 뒤
now() { echo $(( $(date +%s) - t0 )); }
trap 'echo "  트랩이 돈 때: $(now)초"' USR1
t0=$(date +%s)
( sleep 1; kill -USR1 $$ ) &
sleep 3
echo "1 sleep 3 이 끝난 때: $(now)초"
t0=$(date +%s)
( sleep 1; kill -USR1 $$ ) &
sleep 3 & pid=$!
wait "$pid"; rc=$?
echo "2 sleep 3 & wait 가 돌아온 때: $(now)초 · wait 의 종료 상태 $rc"
wait "$pid"; rc=$?
echo "3 다시 wait 가 돌아온 때: $(now)초 · wait 의 종료 상태 $rc"
===== 명령: bash e5-when.sh  (dash · bash --posix 도 같은 출력) =====
  트랩이 돈 때: 3초
1 sleep 3 이 끝난 때: 3초
  트랩이 돈 때: 1초
2 sleep 3 & wait 가 돌아온 때: 1초 · wait 의 종료 상태 138
3 다시 wait 가 돌아온 때: 3초 · wait 의 종료 상태 0
(exit 0)
```

**왜 그런가**

- `sleep 3` 을 앞에서 돌리고 있으면 `받음` 은 3초에 찍힌다. 표준은 셸이 앞에서 도는 명령을 기다리는 동안 온 시그널의 트랩을 그 명령이 끝난 뒤에 돌리라고 정한다.
- `sleep 3 & wait $!` 로 기다리고 있으면 1초에 찍힌다. 표준은 `wait` 중에 트랩이 걸린 시그널이 오면 `wait` 가 곧바로 128 보다 큰 수로 돌아오고 바로 이어 트랩이 돈다고 정한다. `wait` 는 1초에 138 로 돌아왔다.
- 138 은 "기다리다 USR1(10)을 받았다"는 뜻이다. `sleep 3` 은 그때 아직 돌고 있었다.
- 같은 PID 를 다시 `wait` 하자 3초에 0 으로 돌아왔다. 이것이 `sleep 3` 의 종료 상태다.
- 그래서 한 시간 걸리는 명령을 앞에서 돌리는 스크립트의 SIGTERM 트랩은 그 명령이 끝난 뒤, 곧 한 시간 뒤에 돈다. 멈추라는 요청에 바로 답하려면 `명령 & wait` 로 돌린다.

### 6. `&` 줄은 0, 인자 없는 `wait` 도 0 — 종료 상태는 `wait PID` 로 하나씩 받는다

**출력**

```text
===== 소스: e6-wait.sh =====
# & 와 wait — 띄운 작업의 종료 상태를 받는 길
( sleep 0.2; exit 3 ) & p1=$!
echo "1 & 줄의 종료 상태 -> $?"
wait "$p1";             echo "2 wait p1          -> $?"
wait "$p1";             echo "3 다시 wait p1     -> $?"
( exit 5 ) & ( exit 7 ) &
wait;                   echo "4 인자 없는 wait   -> $?"
fail=0; pids=
for n in 0 4 0; do ( exit "$n" ) & pids="$pids $!"; done
for p in $pids; do wait "$p" || fail=1; done
echo "5 하나씩 wait 해 모은 결과 fail=$fail"
===== 명령: bash e6-wait.sh  (dash 도 같은 출력 · bash --posix 는 3번 줄이 127) =====
1 & 줄의 종료 상태 -> 0
2 wait p1          -> 3
3 다시 wait p1     -> 3
4 인자 없는 wait   -> 0
5 하나씩 wait 해 모은 결과 fail=1
(exit 0)
```

**왜 그런가**

- `&` 로 끝난 줄의 `$?` 는 0 이다. 셸은 띄우기만 하고 기다리지 않으므로 그 줄에는 띄운 것의 결과가 없다. 표준이 0 으로 정했다.
- 띄운 것의 종료 상태 3 은 `$!` 로 PID 를 받아 `wait "$p1"` 으로 받는다(2번 줄).
- 인자 없는 `wait` 의 `$?` 는 0 이다(4번 줄). 표준은 인자 없는 `wait` 가 아는 PID 가 전부 끝날 때까지 기다리고 0 으로 끝난다고 정한다. 5 와 7 은 버려진다.
- 하나라도 실패했는지 알려면 PID 를 모아 두고 `for p in $pids; do wait "$p" || fail=1; done` 으로 하나씩 기다린다(5번 줄 — `fail=1`).
- 이 줄은 `set -e` 아래에서도 안전하다. 실패한 `wait` 가 `||` 의 왼쪽이라 `-e` 가 무시하는 자리다.
- 이미 기다린 PID 를 다시 `wait` 하면 bash 기본 모드와 dash 는 3 을 다시 냈고 `bash --posix` 는 127 을 냈다.
- 표준대로라면 127 이다. 표준은 기다린 PID 를 아는 목록에서 지우고, 모르는 PID 는 127 로 끝난 것처럼 다루라고 정한다. 같은 PID 는 한 번만 기다린다.

### 7. 서브셸과 자식 프로세스에는 `부모` 트랩이 가지 않는다 — 무시한 USR1 만 따라가고, 무시된 채 시작한 셸은 되돌리지 못한다

**출력**

```text
===== 소스: e7-inherit.sh =====
# 걸어 둔 트랩은 어디까지 가는가 — 서브셸 · 자식 프로세스 · & ($SH = 이 스크립트를 돌린 셸)
exec 2>/dev/null   # 셸이 찍는 Terminated 줄은 버린다
trap 'echo "  부모의 TERM 트랩"' TERM
trap '' USR1
trap 'echo "  부모의 EXIT 트랩"' EXIT
kill -TERM $$;                                             echo "1 부모: TERM 트랩이 돌고 계속 간다"
( sh -c 'kill -TERM $PPID'; echo "  서브셸이 살아 있다" );  echo "2 서브셸에 TERM            -> $?"
( sh -c 'kill -USR1 $PPID'; echo "  서브셸이 살아 있다" );  echo "3 서브셸에 USR1(무시)      -> $?"
$SH -c 'kill -TERM $$; echo "  자식이 살아 있다"';          echo "4 자식 프로세스에 TERM     -> $?"
$SH -c 'kill -USR1 $$; echo "  자식이 살아 있다"';          echo "5 자식 프로세스에 USR1     -> $?"
$SH -c 'trap "echo \"  자식의 USR1 트랩\"" USR1; kill -USR1 $$; echo "  트랩을 걸었는데 돌지 않았다"'
sleep 1 & pid=$!
sleep 0.2; kill -INT "$pid"; wait "$pid";                  echo "6 & 로 띄운 sleep 1 에 INT -> $?"
===== 명령: SH=bash bash e7-inherit.sh  (dash · bash --posix 도 같은 출력) =====
  부모의 TERM 트랩
1 부모: TERM 트랩이 돌고 계속 간다
2 서브셸에 TERM            -> 143
  서브셸이 살아 있다
3 서브셸에 USR1(무시)      -> 0
4 자식 프로세스에 TERM     -> 143
  자식이 살아 있다
5 자식 프로세스에 USR1     -> 0
  트랩을 걸었는데 돌지 않았다
6 & 로 띄운 sleep 1 에 INT -> 0
  부모의 EXIT 트랩
(exit 0)
```

**왜 그런가**

- ① 서브셸이 SIGTERM 을 받으면 `부모` 는 찍히지 않고 서브셸이 143 으로 끝난다. 서브셸에 들어갈 때 무시 아닌 트랩은 처음 동작으로 돌아간다.
- ② 서브셸이 USR1 을 받으면 아무 일도 없고 서브셸이 살아 있다. 무시는 처음 동작으로 돌아가지 않는다.
- ③ 새로 띄운 셸은 SIGTERM 에 143 으로 끝나고 USR1 에는 살아 있다. 명령을 건 트랩은 그 셸 안에서만 뜻이 있어 새 프로그램으로 건너가지 않고, 무시는 건너간다.
- ④ `자식` 은 찍히지 않는다. 무시된 채 시작한 비대화형 셸은 그 시그널에 트랩을 걸거나 풀 수 없다고 표준이 정한다. `trap` 줄은 오류 없이 지나가고 효과만 없다.
- ⑤ `wait` 의 종료 상태는 0 이다. 스크립트에서 `&` 로 띄운 명령은 SIGINT 와 SIGQUIT 를 무시한 채 시작한다(작업 제어가 꺼져 있을 때). `sleep 1` 은 SIGINT 를 받고도 끝까지 돌았다.
- 묶으면 — 명령을 건 트랩은 그것을 건 셸 하나에만 있다. 서브셸에서도 자식에서도 처음 동작으로 돌아간다. 무시는 서브셸 · 자식 · `&` 로 띄운 것까지 따라가고(①②③⑤), 무시된 채 **시작한** 비대화형 셸은 되돌릴 수 없다(④). 무시를 건 그 셸의 서브셸은 새로 시작한 셸이 아니라서 다시 걸 수 있었다.
- 부모의 EXIT 트랩은 서브셸이 끝날 때마다 돌지 않고 맨 끝에 한 번 돌았다.

### 8. 띄운 `sleep` 은 남는다 — EXIT 트랩에서 `kill` 하고, 오래 도는 일은 `& wait` 로 돌려야 SIGTERM 에 곧바로 답한다

**출력**

```text
===== 소스: e8-children.sh =====
# 스크립트가 끝나도 & 로 띄운 작업은 남는다 ($SH = 이 스크립트를 돌린 셸)
exec 2>/dev/null
cat > w/reap.sh <<'A'
sleep 30 & pid=$!; echo $pid > w/pid
trap 'kill "$pid"' EXIT
A
cat > w/serve.sh <<'B'
trap 'echo "  TERM 트랩: 띄운 것을 끝내고 나간다"; kill "$pid"; exit 143' TERM
sleep 30 & pid=$!; echo $pid > w/pid
wait "$pid"
echo "  wait 다음 줄 — 여기는 오지 않는다"
B
alive() { sleep 0.2; if kill -0 "$(cat w/pid)"; then echo "살아 있다"; else echo "없다"; fi; }
$SH -c 'sleep 30 & echo $! > w/pid'
echo "1 그냥 끝난 스크립트        -> $? · 띄운 sleep 은 $(alive)"; kill "$(cat w/pid)"
$SH w/reap.sh
echo "2 EXIT 트랩에서 kill        -> $? · 띄운 sleep 은 $(alive)"
t0=$(date +%s); $SH w/serve.sh & s=$!
sleep 1; kill -TERM "$s"; wait "$s"; rc=$?; t1=$(date +%s)
echo "3 wait 하던 스크립트에 TERM -> $rc · $((t1 - t0))초 뒤 · 띄운 sleep 은 $(alive)"
===== 명령: SH=bash bash e8-children.sh  (dash · bash --posix 도 같은 출력) =====
1 그냥 끝난 스크립트        -> 0 · 띄운 sleep 은 살아 있다
2 EXIT 트랩에서 kill        -> 0 · 띄운 sleep 은 없다
  TERM 트랩: 띄운 것을 끝내고 나간다
3 wait 하던 스크립트에 TERM -> 143 · 1초 뒤 · 띄운 sleep 은 없다
(exit 0)
```

**왜 그런가**

- 스크립트가 끝난 뒤에도 띄운 `sleep` 은 살아 있다(1번 줄). 표준은 더 돌릴 명령이 없으면 셸이 띄운 서브셸을 기다리지 않고 끝난다고 적는다. 끝내 준다는 말도 없다.
- 띄운 것도 끝나게 하려면 `$!` 를 변수에 받아 두고 EXIT 트랩에서 `kill "$pid"` 한다(2번 줄 — `없다`).
- `wait "$pid"` 로 기다리던 스크립트는 곧바로 끝난다. 시작 1초 뒤에 SIGTERM 을 보냈고 스크립트는 그 1초에 143 으로 끝났다(3번 줄). `wait` 가 곧바로 돌아오고 트랩이 돌아, 띄운 `sleep` 을 끝내고(`없다`) `exit 143` 을 했다.
- 같은 일을 `&` 없이 앞에서 돌렸다면 트랩은 `sleep 30` 이 끝난 뒤에야 돈다. 30초 동안 SIGTERM 에 답하지 않는 스크립트가 된다.
- 트랩에서 `exit` 를 빼면 `wait` 다음 줄이 돈다. `wait` 는 128 보다 큰 수로 돌아왔을 뿐이고, 트랩이 끝나면 스크립트는 하던 자리에서 이어 가기 때문이다.

### 9. ① POSIX 보장 ② 구현(bash) ③ POSIX 보장 ④ 구현(dash 0.5.12) ⑤ 이 PC의 관찰

- ① **POSIX 보장** — `trap` 이 "The EXIT condition shall occur when the shell terminates normally (exits)" 라고 적는다.
- ② **구현(bash)** — 표준은 시그널로 끝날 때의 EXIT 조건을 "may occur" 로 두었다. bash 는 돌렸고 dash 0.5.12 는 돌리지 않았다.
- ③ **POSIX 보장** — XCU 2.12 가 `wait` 는 "return immediately with an exit status >128" 한다고 적는다.
- ④ **구현(dash 0.5.12)** — 표준은 조건을 `SIG` 없는 이름으로 적게 하고, `SIG` 를 붙인 이름은 "Implementations may permit" 이다. bash 는 받았다.
- ⑤ **이 PC의 관찰** — SIGTERM 을 셸의 PID 하나에만 보냈을 때 이번에 본 것이다. 시그널을 누구에게 보냈는가에 달린 일이라, 다른 방법으로 보내면(터미널의 Ctrl+C 등) 다시 확인해야 한다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` · `mktemp --version` | bash 5.2.21 · dash 0.5.12-6ubuntu5 · GNU coreutils 9.4 | 「실행 환경」 |
| 걸고 · 보고 · 푼다(`e1-trap.sh`) | `bash` · `dash` · `bash --posix` | 목록의 이름만 다름(bash `SIGUSR1` · 나머지 `USR1`) · 셋 다 138 로 끝남 | 1 |
| EXIT 트랩(`e2-exit.sh`) | 〃 | 셋 다 같은 출력 | 2 |
| 시그널과 EXIT(`e3-signal.sh`) | 〃 | bash 둘은 1번에서 트랩이 돎 · dash 는 돌지 않음 · 나머지는 같음 | 3 |
| 임시 폴더(`e4-tmp.sh`) | 〃 | 셋 다 같은 출력 | 4 |
| 트랩이 도는 때(`e5-when.sh`) | 〃 | 셋 다 같은 출력(3초 · 1초 · 138 · 3초) | 5 |
| `&` 와 `wait`(`e6-wait.sh`) | 〃 | 다시 `wait` 한 3번 줄만 다름(bash · dash 3 · `bash --posix` 127) | 6 |
| 트랩이 가는 곳(`e7-inherit.sh`) | 〃 | 셋 다 같은 출력 | 7 |
| 띄운 작업(`e8-children.sh`) | 〃 | 셋 다 같은 출력 | 8 |
| 따옴표 · 조건의 이름 · `KILL` · `trap -p` · `$(trap)` · `set -u` 와 함수의 EXIT · 다시 보내기 · 같은 함수를 셋에 걺 · `nohup` · 없는 PID · 앞에서 돌던 명령(`v-more.sh`) | 〃 | 시그널로 끝날 때의 EXIT · `SIGTERM` 이름 · `trap -p` · `$(trap)` 에서 bash 와 dash 가 다름 · 나머지는 같음 | 정리 글 (1) ~ (6)절 · 「더 들어가면」 |
| `set -e` 와 트랩 안의 실패 · 시그널에 끊긴 인자 없는 `wait` · 무시한 셸의 서브셸에서 다시 걸기 | 〃 | 셋 다 같음(1 · 138 · 다시 건 트랩이 돎) | 정리 글 (2) · (6) · (7)절 |
| `wait -n` · `disown`(`v-bash.sh`) | `bash` | 정리 글에 적은 대로 | 정리 글 (6)절 · 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 시그널로 끝날 때 EXIT 트랩이 도는가 | **셸**(bash 는 돎 · dash 0.5.12 는 돌지 않음) |
| 이미 기다린 PID 를 다시 `wait` 한 결과 | **셸과 모드**(bash 기본 · dash 는 앞의 수 · `bash --posix` 는 127) |
| `trap` 목록의 이름 · `SIG` 붙인 이름 · `trap -p` · `wait -n` | **셸**(dash 0.5.12 는 `SIGTERM` · `-p` · `-n` 을 거절) |
| 시그널의 번호(USR1 = 10)와 128 + N | **플랫폼과 셸**(이 PC는 x86-64 리눅스) |
| `mktemp` 의 유무 · 기본 이름 · 권한 | **설치된 도구**(GNU coreutils 9.4) |
| 출력의 "몇 초" | **실행**(초 단위라 1초쯤 다를 수 있다) |
| 스크립트 안의 `sh` 가 어느 셸인가 | **배포판**(이 PC는 dash) |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다. `$SH` 에는 그 스크립트를 돌린 셸의 이름을 담아 건넸다.\
★ **근거로 읽을 항목** — 트랩이 돌았는가 · 어느 줄까지 갔는가 · 종료 상태의 수. **근거로 읽지 않을 항목** — "몇 초"의 정확한 값(실행마다 1초쯤 다를 수 있다) · `trap` 목록의 이름 꼴 · 오류 문구의 글자.
