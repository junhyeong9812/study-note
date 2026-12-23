# shell/syntax/08 — 시그널 · trap · 뒷정리 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

07번 주제는 `set -e` 가 실패한 줄에서 스크립트를 끝내는 것을 보았고, 그렇게 끝나는 길에 **남는 것**(임시 파일 · 띄워 둔 작업)을 치우는 일은 여기로 넘겼다([07](../07-strict-mode-errexit-pipefail-nounset/2-summary.md)). 06번 주제는 서브셸에서 `trap` 이 처음 값으로 돌아가는 것과 `&` 로 띄운 작업을 기다리는 일을 여기로 넘겼고, 03번 주제는 시그널로 끝난 명령의 종료 상태가 128 보다 큰 값임을 보았다([06](../06-functions-subshells-and-scope/2-summary.md) · [03](../03-exit-status-and-conditionals/2-summary.md)).
이 주제는 그것들을 한 물음으로 받는다 — **스크립트가 어느 길로 끝나든 뒷정리가 한 번 도는가.** `trap` 은 "이 일이 생기면 이 명령을 돌려라"를 걸어 두는 문법이고, `wait` 는 띄운 작업이 끝나기를 기다리는 문법이다.
시그널을 커널이 어떻게 전달하는가는 [`cs/os/06-signals`](../../../../cs/os/06-signals/2-summary.md) 쪽이고, `sh` 와 bash 의 차이를 미리 잡아 주는 정적 검사는 10번 주제로 넘어간다([목록](../README.md)).

세 층의 뜻은 01번 주제와 같다. 이 주제의 사실도 셋 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)의 셸 명령 언어가 정한 것 | 표준 원문 인용 |
| **구현(셸)** | bash · dash 가 그렇게 하는 것. 표준이 정하지 않았거나 "해도 된다"로 둔 자리다 | 그 셸의 매뉴얼 + 실행 출력 |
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
| 끝줄까지 가거나 `exit` · `set -e` 로 끝날 때 EXIT 트랩이 돈다 | 달라지지 않음 | 표준의 규칙이다 |
| 시그널로 끝날 때 EXIT 트랩이 도는가 | **셸에 따라 다르다** | (3)절 — 표준이 "돌 수 있다"로 두었다. bash 는 돌고 dash 는 돌지 않았다 |
| 이미 기다린 PID 를 다시 `wait` 한 결과 | **셸과 모드에 따라 다르다** | (6)절 — bash · dash 3, `bash --posix` 127 |
| 출력의 "몇 초" · `mktemp` 가 지은 이름 | 실행마다 다를 수 있다 | 초 단위로 잰 값이라 1초쯤 다를 수 있다. 이름은 `X` 로 가려 찍었다 |

「이 판」 뒤의 출력은 `LC_ALL=C` 로 돌렸다. 스크립트 안의 `sh` 는 이 PC에서 dash 다. `$SH` 는 그 스크립트를 돌린 셸의 이름(`bash` · `dash` · `bash --posix`)을 담아 건넨 변수다 — 시그널을 받을 셸을 따로 하나 띄울 때 쓴다.

## 한눈에 — 쉽게 말하면

**스크립트가 끝나는 길은 여럿이다 — 끝줄까지 가거나, `exit` 를 만나거나, `set -e` 가 끝내거나, 시그널을 받는다. `trap '명령' EXIT` 는 그 길의 끝에 한 번 도는 명령을 걸어 둔다. 다만 시그널로 끝나는 길은 셸마다 달라서 `exit` 로 바꿔 줘야 하고, SIGKILL 은 아무도 잡지 못한다.**

| 비유 | 실체 |
|---|---|
| 가게를 나설 때 꼭 하는 일을 문에 붙여 둔다 — 어느 문으로 나가든 | `trap '뒷정리' EXIT` |
| 심부름을 보내 놓고, 돌아오기를 기다리며 전화는 바로 받는다 | `작업 & wait` |
| 가게 문을 닫아도 심부름 나간 사람은 계속 일한다 | 스크립트가 끝나도 `&` 로 띄운 작업은 남는다 |

```text
 끝나는 길               EXIT 트랩            고칠 것
 끝줄 · exit · set -e    돈다                 —
 SIGTERM · SIGINT        셸마다 다르다        trap 'exit 143' TERM 처럼 exit 로 바꾼다
 SIGKILL                 돌지 않는다          고칠 수 없다 — 남은 것을 다음 실행이 치우게 한다
```

> **트랩(trap)** — 조건이 생기면 셸이 돌릴 명령을 걸어 두는 것, 또는 그 명령.\
> 예: `trap 'rm -f "$tmp"' EXIT` 는 셸이 끝날 때 `rm` 을 돌린다.

> **조건(condition)** — 트랩이 도는 계기. `EXIT`(셸이 끝남)이거나 `SIG` 를 뗀 시그널 이름이다.\
> 예: `TERM` · `INT` · `HUP`. 시그널(signal)은 프로세스에 밖에서 보내는 알림이고, 전달되는 과정은 `cs/os/06` 이 다룬다.

## 이 주제가 답하려는 질문

1. 스크립트가 끝나는 길마다 EXIT 트랩은 도는가, 돌지 않는 길은 어떻게 메우는가.
2. 트랩은 시그널이 온 바로 그때 도는가, 돌지 않는다면 무엇을 기다리는가.
3. `&` 로 띄운 작업의 성공 · 실패는 어떻게 받고, 스크립트가 끝날 때 그 작업은 어떻게 되는가.

## 동작 방식

### (1) `trap` — 걸고 · 보고 · 푼다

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

- **건다** — `trap '명령' 조건…`. 표준: "the argument action shall be read and executed by the shell when one of the corresponding conditions arises". 트랩이 돌고 나면 스크립트는 하던 자리에서 이어 간다(1번 줄).
- **무시한다 · 푼다** — 명령 자리에 빈 글 `''` 을 주면 그 시그널을 무시하고(2번 줄), `-` 를 주면 처음 동작으로 되돌린다. 푼 뒤의 USR1 은 처음 동작대로 셸을 끝냈다 — 4번 줄은 찍히지 않았고 종료 상태는 138(128 + 10)이다.
- **본다** — 인자 없는 `trap` 은 걸린 것을 다시 입력할 수 있는 꼴(`trap -- 명령 조건`)로 찍는다. 조건의 이름은 셸마다 달랐다. bash 는 `SIGUSR1`, dash 와 `bash --posix` 는 `USR1` 로 찍었다(나머지 출력은 같다).
- **조건의 이름은 `SIG` 없이 적는다.** 표준은 "without the SIG prefix" 로 적고 `SIG` 를 붙인 이름과 소문자는 "Implementations may permit" 로 둔다. dash 는 `trap … SIGTERM` 을 `bad trap` 으로 거절했고 `term` 과 `15` 는 받았다. bash 는 셋 다 받았다(`v-more.sh`).
- **따옴표가 "언제 펼치는가"를 정한다.** `who=first` 뒤에 큰따옴표와 작은따옴표로 `echo … $who` 를 하나씩 걸고 `who=second` 로 바꾼 다음 시그널을 보냈다. 큰따옴표로 건 트랩은 `trap` 줄을 읽을 때의 `first` 를, 작은따옴표로 건 트랩은 도는 때의 `second` 를 찍었다(`v-more.sh`). 표준은 트랩이 돌 때마다 `eval action` 과 같게 돈다고 적는다 — 작은따옴표 안의 `$who` 는 그때 펼쳐진다(02번 주제의 인용 규칙).

### (2) ★ EXIT 트랩 — 끝나는 길마다 한 번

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

- 표준: "The EXIT condition shall occur when the shell terminates normally (exits)". 끝줄까지 간 것(1) · `exit` 를 만난 것(2) · `set -e` 가 끝낸 것(3) 모두 여기에 든다. `set -u` 로 끝날 때도, 함수 안에서 건 트랩도 셸이 끝날 때 돌았다(`v-more.sh`) — 트랩은 함수가 아니라 셸에 걸린다.
- **트랩 안의 `$?` 는 끝나려던 종료 상태다.** 2번은 3, 3번은 1 을 찍었다. 뒷정리가 성공과 실패를 가려 할 일이 다르면 트랩 첫머리에서 `rc=$?` 로 받아 둔다.
- **트랩에서 돈 명령의 종료 상태는 셸의 종료 상태가 되지 않는다.** 2번은 트랩 안의 `echo` 가 0 으로 끝났어도 셸이 3 으로 끝났다. 트랩이 셸을 스스로 끝내면 달라진다 — `exit 9` 를 부른 4번은 9 가 됐다. 표준: EXIT 트랩 안에서 `exit` 를 부르면 "the shell shall exit immediately"(`exit`). `set -e` 를 켠 셸에서는 트랩 안의 실패도 그렇게 끝낸다. `set -e` 와 `trap 'false' EXIT` 뒤의 `exit 3` 은 bash · dash 모두 1 로 끝났고, 트랩을 `false || true` 로 적자 3 이 남았다.
- **두 번 걸면 뒤의 것만 돈다**(5번 줄 — 표준: "shall override a previous action"). 뒷정리가 늘면 트랩을 또 거는 것이 아니라 함수 하나에 모으고 그 함수를 한 번 건다.
- **`exec 명령` 으로 바뀐 셸은 EXIT 트랩을 돌리지 않는다**(6번 줄). `exec` 는 새 프로세스를 만들지 않고 셸 자신을 그 프로그램으로 바꾼다(커널 쪽은 [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md)). 트랩을 돌릴 셸이 남아 있지 않다.

### (3) ★ 시그널로 끝날 때 — EXIT 트랩이 도는가는 셸마다 다르다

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

- **1 — EXIT 만 걸었을 때 두 셸이 갈린다.** bash 는 SIGTERM 으로 끝나면서 EXIT 트랩을 돌렸고 dash 는 돌리지 않았다. 표준이 이 자리를 열어 두었다: EXIT 조건은 셸이 시그널로 끝날 때 "may occur" 다(`trap`). 이 문장은 POSIX.1-2024 에서 들어왔다(변경 기록: "Austin Group Defect 621 is applied, clarifying when the EXIT condition occurs").
- **2 — 시그널에 `exit` 를 걸면 두 셸이 같아진다.** `trap 'exit 143' TERM` 은 "시그널로 끝남"을 "`exit` 로 끝남"으로 바꾼다. 그러면 (2)절의 보장된 길이 되어 EXIT 트랩이 돈다. 143 은 SIGTERM 으로 끝난 명령에 셸이 붙이는 수(128 + 15)와 맞춘 것이다(03번 주제 (1)절).
- **3 — `exit` 없는 트랩은 스크립트를 끝내지 않는다.** 트랩이 돌고 나면 하던 자리에서 이어 간다((1)절). "끝내라"는 시그널을 받고도 `죽지 않았다` 가 찍혔다. `trap cleanup EXIT INT TERM` 처럼 같은 함수를 셋에 걸면 SIGTERM 에 뒷정리가 한 번 돌고, 스크립트가 계속 돈 뒤, 끝날 때 한 번 더 돌았다(`v-more.sh`). 그래서 꼴은 둘로 나눈다 — **뒷정리는 EXIT 에만, 시그널에는 `exit` 만.**
- **SIGKILL 은 걸 수 없다.** 표준: "Setting a trap for SIGKILL or SIGSTOP produces undefined results". 리눅스 signal(7): "The signals SIGKILL and SIGSTOP cannot be caught, blocked, or ignored". 그렇게 끝난 실행이 남긴 것은 다음 실행이 치워야 한다. EXIT 와 TERM 에 트랩을 건 셸에 SIGKILL 을 보내자 아무것도 돌지 않고 137(128 + 9)로 끝났다. `trap … KILL` 줄은 두 셸 모두 오류 없이 받았다 — 받아 주고 아무 일도 하지 않는다(`v-more.sh`).

### (4) 임시 파일 — `mktemp` 로 만들고 EXIT 트랩으로 지운다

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

- `none` 은 끝줄의 `rm -rf` 에 기댄다. 끝줄까지 간 `ok` 만 폴더를 치웠고, 중간에 `exit 3` 으로 나간 `fail` 과 SIGTERM 으로 끝난 `term` 은 폴더를 남겼다. **끝줄은 한 길에서만 돈다.**
- `trap` 은 만든 직후에 `trap 'rm -rf "$tmp"' EXIT` 를 걸고 SIGTERM 을 `exit 143` 으로 바꿨다((3)절). 세 길 모두 남은 폴더가 0 이다.
- **순서는 "만들고 → 건다"다.** `tmp=$(mktemp -d) || exit 1` 로 만들기의 실패를 먼저 잡는다. `mktemp` 가 실패하면 `tmp` 는 빈 값이다 — 쓸 수 없는 `TMPDIR` 에서 `mktemp` 는 1 로 끝났다(`v-more.sh`).
- **트랩의 명령은 작은따옴표로 적는다**((1)절). `"$tmp"` 가 도는 때에 펼쳐지고, 큰따옴표 안에 있어 이름에 빈칸이 있어도 인자 하나다(02번 주제). 임시 파일이 여럿이면 `mktemp -d` 로 폴더 하나를 만들어 그 안에 둔다 — 지울 것이 하나라 트랩도 한 줄이다.
- **`mktemp` 는 POSIX 의 유틸리티가 아니다.** POSIX.1-2024 의 유틸리티 목록에 이 이름이 없다. 이 PC의 것은 GNU coreutils 다. 매뉴얼: "Create a temporary file or directory, safely, and print its name". 이름을 주지 않으면 `tmp.XXXXXXXXXX` 꼴로 `$TMPDIR`(없으면 `/tmp`)에 만든다. 권한은 파일 600, 폴더 700 이었다(매뉴얼: "Files are created u+rw, and directories u+rwx, minus umask restrictions"). 이름만 짓고 만들지는 않는 `-u` 를 매뉴얼은 "(unsafe)" 라고 적는다 — 이름을 지은 때와 만드는 때 사이에 다른 프로세스가 같은 이름을 만들 수 있기 때문이다(coreutils 설명서).

### (5) ★ 트랩은 언제 도는가 — 앞에서 도는 명령이 끝난 뒤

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

- 두 번 모두 1초 뒤에 USR1 을 보냈다. 셸이 `sleep 3` 을 **앞에서 돌리며 기다릴 때**(1번)는 트랩이 3초에 돌았다 — `sleep` 이 끝난 뒤다. 표준: "the trap associated with that signal shall not be executed until after the foreground command has completed"(XCU 2.12).
- 셸이 **`wait` 로 기다릴 때**(2번)는 트랩이 1초에 돌았다. 표준: 트랩이 걸린 시그널이 오면 `wait` 는 "return immediately with an exit status >128" 하고 곧바로 트랩이 돈다. `wait` 의 종료 상태는 138 이었다.
- **이 138 은 띄운 작업이 끝났다는 뜻이 아니다.** `sleep 3` 은 아직 돌고 있었다. 다시 `wait` 하자 3초에 돌아와 0 을 냈다(3번 줄). `wait` 의 128 보다 큰 수는 "기다리다 시그널을 받았다"일 수도, "띄운 작업이 시그널로 끝났다"일 수도 있다.
- 그래서 한 시간 걸리는 명령을 앞에서 돌리는 스크립트는 SIGTERM 에 걸어 둔 트랩을 **한 시간 뒤에** 돌린다. `sleep 3` 을 앞에서 돌리던 스크립트에 1초 뒤 SIGTERM 을 보내자 트랩은 3초에 돌았다(`v-more.sh`).
- 트랩을 걸지 않은 스크립트는 SIGTERM 에 그 자리에서 끝난다. 그런데 앞에서 돌던 명령은 남았다 — SIGTERM 은 셸 하나에만 갔기 때문이다. 스크립트가 143 으로 끝난 뒤에도 `sleep 31` 은 살아 있었다(`v-more.sh`).
- 터미널의 Ctrl+C 는 다르게 간다. bash 매뉴얼: "^C sends SIGINT to all processes in that process group" — 셸과 앞에서 도는 명령이 함께 받는다. 터미널이 있어야 해서 돌려 보지 않았다.

### (6) `&` 와 `wait` — 띄운 작업의 종료 상태를 받는 길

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

- **`&` 로 끝난 줄은 기다리지 않고 0 을 남긴다.** 표준: "The exit status of an asynchronous AND-OR list shall be zero"(XCU 2.9.3.1). 띄운 것은 서브셸에서 돌고(06번 주제 (5)절) 그 PID 가 `$!` 에 남는다. 뒤에 다른 것을 띄우면 `$!` 가 바뀌므로 바로 변수에 받는다.
- **`wait PID` 가 그 작업의 종료 상태를 돌려준다**(2번 줄). 시그널로 끝난 작업은 128 보다 큰 수다 — SIGTERM 을 보낸 `sleep 30` 은 143 이었다(`v-more.sh`).
- **인자 없는 `wait` 는 전부 끝나면 0 이다.** 5 와 7 로 끝난 두 작업을 기다렸는데 0 이었다(4번 줄). 표준: "wait until all process IDs known to the invoking shell have terminated and exit with a zero exit status". 전부 끝났다는 것만 알려 주고 성공했는지는 버린다. 기다리는 중에 트랩이 걸린 시그널이 오면 이 `wait` 도 (5)절처럼 돌아온다(USR1 을 보내자 138).
- 여러 작업의 실패를 모으려면 PID 를 모아 두고 **하나씩** `wait` 한다(5번 줄). `wait "$p" || fail=1` 의 `||` 는 `set -e` 아래에서도 이 줄을 살린다(07번 주제 (2)절).
- **같은 PID 는 한 번만 기다린다.** 표준은 기다린 PID 를 아는 목록에서 지우고, 모르는 PID 는 127 로 답하게 한다. `bash --posix` 는 127 이었고 bash 기본 모드와 dash 는 3 을 다시 냈다(3번 줄). 띄운 적 없는 PID 는 세 셸 모두 127 이었다(`v-more.sh`).
- bash 의 `wait -n` 은 띄운 것 가운데 **먼저 끝난 하나**의 종료 상태를 돌려준다. 0.1초 뒤 2 로 끝나는 것과 0.3초 뒤 1 로 끝나는 것을 띄우자 2 · 1 의 차례였다(`v-bash.sh`). dash 는 `Illegal option -n` 으로 거절했다.

### (7) 걸어 둔 트랩은 어디까지 가는가 — 서브셸 · 자식 프로세스 · `&`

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

- **서브셸에서 트랩은 처음 동작으로 돌아간다.** 표준: "When a subshell is entered, traps that are not being ignored shall be set to the default actions". SIGTERM 을 받은 서브셸은 부모의 트랩을 돌리지 않고 143 으로 끝났다(2번 줄 — 서브셸 안의 `$$` 는 부모의 PID 라서(06번 주제 (5)절) `sh -c 'kill … $PPID'` 로 보냈다). EXIT 트랩도 같다 — 서브셸이 끝날 때마다 돌지 않고 맨 끝에 한 번 돌았다.
- **무시(`''`)는 돌아가지 않는다.** 위 문장의 "that are not being ignored" 가 이것이다. USR1 을 무시하게 둔 채 들어간 서브셸은 USR1 을 받고도 살아 있었다(3번 줄).
- **자식 프로세스에는 명령을 건 트랩이 가지 않고, 무시만 간다.** 새로 띄운 셸은 SIGTERM 에 143 으로 끝났고(4번 줄) USR1 에는 살아 있었다(5번 줄). bash 매뉴얼은 빈 글을 건 시그널이 "is ignored by the shell and by the commands it invokes" 라고 적는다. 무시가 `exec` 를 건너 남는 까닭은 `cs/os/06` 의 「fork·exec 때 무엇이 남나」다.
- **무시된 채 시작한 셸은 그 시그널에 트랩을 걸 수 없다**(5번 줄 아래 — 트랩이 돌지 않았다). 표준: "Signals that were ignored on entry to a non-interactive shell cannot be trapped or reset". 그래서 바깥 스크립트가 `trap '' TERM` 을 걸면 그 뒤에 띄운 셸 스크립트는 SIGTERM 에 트랩을 걸지 못한다. 무시를 건 그 셸의 서브셸은 다르다 — 시작할 때 받은 무시가 아니라서, 괄호 안에서 다시 건 트랩이 bash · dash 모두 돌았다. 무시는 필요한 서브셸 안에만 건다 — [`issue/shell/closed-pipe-sigpipe`](../../../../issue/shell/closed-pipe-sigpipe/2-summary.md) 카드가 그 꼴이다.
- **스크립트에서 `&` 로 띄운 명령은 SIGINT 를 무시한다**(6번 줄 — `sleep 1` 이 SIGINT 를 받고도 끝까지 돌아 0). 표준: 작업 제어가 꺼져 있으면 비동기 목록의 명령은 "a signal action of ignored (SIG_IGN) for the SIGINT and SIGQUIT signals" 를 물려받는다(XCU 2.12). 작업 제어는 대화형 셸에서만 기본으로 켜지므로(`set` 의 `-m`: "enabled by default for interactive shells") 스크립트가 이 경우다. 띄운 것을 끝내려면 SIGTERM 을 보낸다((6)절).

### (8) 스크립트가 끝나도 `&` 로 띄운 작업은 남는다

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

- **셸은 끝날 때 띄운 작업을 기다리지도 끝내지도 않는다.** 표준: "if there are no further commands to execute, the shell shall not wait for the subshell to terminate before exiting"(XCU 2.9.3.1). `sleep 30 &` 한 줄을 돌리고 끝난 셸 뒤에도 그 `sleep` 은 살아 있었다(1번 줄).
- 띄운 것까지 치우려면 **EXIT 트랩에서 `kill` 한다**(2번 줄). `$!` 를 변수에 받아 두어야 트랩이 누구를 끝낼지 안다.
- **오래 도는 일은 `작업 & wait` 로 돌린다**(3번 줄). (5)절의 규칙 때문이다 — 앞에서 돌리면 트랩이 그 일이 끝날 때까지 밀린다. `wait` 로 기다리던 `serve.sh` 는 SIGTERM 을 받자 곧바로(1초) 트랩을 돌렸고, 트랩이 띄운 `sleep` 을 끝내고 `exit 143` 을 했다.
- 이때 트랩에 `exit` 가 없으면 스크립트는 `wait` 다음 줄로 간다. `wait` 가 128 보다 큰 수로 돌아왔을 뿐 띄운 작업은 살아 있기 때문이다((5)절).

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `trap '명령' EXIT` | 셸이 끝날 때 명령을 돌린다 | POSIX(시그널로 끝날 때는 "돌 수 있다") |
| `trap '명령' TERM INT` | 그 시그널을 받으면 명령을 돌리고 이어 간다 | POSIX(`SIGTERM` · `term` 꼴은 구현 — bash 는 둘 다, dash 는 소문자만) |
| `trap '' 조건` · `trap - 조건` | 무시한다 · 처음 동작으로 되돌린다 | POSIX |
| `trap` · `trap -p` | 걸린 트랩을 다시 입력할 수 있는 꼴로 찍는다 | POSIX(`-p` 는 POSIX.1-2024 부터 — dash 0.5.12 는 거절) |
| `명령 &` · `$!` | 기다리지 않고 띄운다 · 띄운 것의 PID | POSIX |
| `wait PID` · `wait` | 그 작업의 종료 상태 · 전부 기다리고 0 | POSIX |
| `wait -n` | 먼저 끝난 하나의 종료 상태 | bash |
| `kill -s TERM PID` · `kill -TERM PID` | 시그널을 보낸다. 이름 자리의 `0` 은 보내지 않고 보낼 수 있는지만 본다 | POSIX(`-TERM` · `-0` 꼴은 XSI 확장 — bash · dash 모두 받았다) |
| `mktemp` · `mktemp -d` | 임시 파일 · 폴더를 만들고 이름을 찍는다 | 구현(GNU coreutils — POSIX 에 없다) |

## 어디서 틀리나

### 1. ★ 뒷정리를 끝줄의 `rm` 에 둔다

- 끝줄은 끝줄까지 간 실행에서만 돈다. `exit` · `set -e` · 시그널로 끝난 실행은 임시 파일을 남긴다((4)절).
- 만든 바로 다음 줄에 `trap 'rm -rf "$tmp"' EXIT` 를 건다.

### 2. ★ `#!/bin/sh` 에서 EXIT 트랩 하나로 시그널까지 막았다고 여긴다

- bash 에서 돌던 뒷정리가 dash 에서는 SIGTERM · SIGINT 에 돌지 않는다((3)절). 표준이 "돌 수 있다"로 둔 자리라 어느 쪽도 틀리지 않았다.
- `trap 'exit 130' INT; trap 'exit 143' TERM` 을 함께 적는다. 두 셸에서 같아진다.

### 3. ★ `trap cleanup EXIT INT TERM` — 시그널에 `exit` 없는 뒷정리를 건다

- SIGTERM 에 뒷정리가 돌고 스크립트는 **계속 돈다.** 치운 임시 폴더를 쓰는 다음 줄이 돌고, 끝날 때 뒷정리가 한 번 더 돈다((3)절).
- 뒷정리는 EXIT 에만 걸고 시그널에는 `exit` 만 건다.

### 4. 앞에서 오래 도는 명령을 두고 SIGTERM 트랩이 바로 돌기를 기대한다

- 트랩은 그 명령이 끝난 뒤에 돈다((5)절). 멈추라는 요청에 답하지 않는 스크립트가 된다. `명령 & wait "$!"` 로 돌리고, 트랩에서 띄운 것을 `kill` 한다((8)절).

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 셸이 정상으로 끝날 때(끝줄 · `exit` · `set -e`) EXIT 트랩이 돈다 | **POSIX 보장** | `trap` · `exit` |
| 시그널로 끝날 때 EXIT 트랩이 돈다 | **구현** — 표준은 "may occur". bash 는 돌고 dash 0.5.12 는 돌지 않았다 | `trap` · (3)절 실측 |
| 트랩은 앞에서 도는 명령이 끝난 뒤에 돌고, `wait` 는 곧바로 128 보다 큰 수로 돌아온다 | **POSIX 보장** | XCU 2.12 |
| 서브셸에서 무시 아닌 트랩은 처음 동작으로 돌아간다 · 무시된 채 시작한 시그널은 걸 수 없다 | **POSIX 보장** | `trap` |
| 스크립트에서 `&` 로 띄운 명령은 SIGINT · SIGQUIT 를 무시한다 | **POSIX 보장**(작업 제어가 꺼져 있을 때) | XCU 2.12 |
| `&` 줄의 종료 상태는 0 · 인자 없는 `wait` 는 전부 끝나면 0 · 모르는 PID 는 127 | **POSIX 보장** | XCU 2.9.3.1 · `wait` |
| 이미 기다린 PID 를 다시 `wait` 하면 앞의 종료 상태가 나온다 | **구현(bash 기본 모드 · dash)** — 표준대로면 127 이고 `bash --posix` 가 그랬다 | `wait` · (6)절 실측 |
| `trap` 목록의 이름이 `SIGUSR1` 인가 `USR1` 인가 · `SIG` 붙인 이름을 받는가 · `wait -n` | **구현(셸마다 다름)** | (1) · (6)절 실측 |
| `mktemp` 가 있다 · 기본 이름과 권한 600 / 700 | **구현(GNU coreutils 9.4)** — POSIX 에 없다 | mktemp(1) · (4)절 실측 |
| 트랩 없는 스크립트가 SIGTERM 으로 끝난 뒤 앞에서 돌던 `sleep` 이 남았다 | **이 PC의 관찰** | `v-more.sh` |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 임시 파일 · 폴더를 만드는 스크립트 | `mktemp` 바로 뒤에 `trap 'rm -rf "$tmp"' EXIT` | 끝나는 길마다 한 번 돈다 |
| `sh` 에서도 돌아야 하는 뒷정리 | 위에 더해 `trap 'exit 130' INT; trap 'exit 143' TERM` | 시그널의 길을 `exit` 의 길로 바꾼다 |
| 멈추라는 요청에 바로 답해야 하는 오래 도는 일 | `일 & pid=$!; wait "$pid"` + 트랩에서 `kill "$pid"` | 앞에서 돌리면 트랩이 밀린다 |
| 여러 작업을 함께 띄우고 하나라도 실패하면 실패 | PID 를 모아 하나씩 `wait "$p" \|\| fail=1` | 인자 없는 `wait` 는 작업이 실패해도 0 |
| 한 구간에서만 시그널을 막기 | 그 구간을 서브셸로 묶고 그 안에서 `trap '' 조건` | 무시는 자식 프로세스까지 간다 |

## 핵심 문장

- `trap '명령' EXIT` 는 셸이 끝줄 · `exit` · `set -e` 로 끝날 때 한 번 돈다. 트랩 안에서 셸을 끝내지 않으면(`exit` · `set -e` 아래의 실패) 종료 상태는 그대로이고, 한 조건에 명령은 하나다.
- 시그널로 끝날 때 EXIT 트랩이 도는가는 **셸마다 다르다**(bash 는 돈다 · dash 는 돌지 않는다). `trap 'exit 143' TERM` 으로 시그널의 길을 `exit` 의 길로 바꾸면 같아진다.
- `exit` 없는 시그널 트랩은 스크립트를 끝내지 않는다. 뒷정리는 EXIT 에만, 시그널에는 `exit` 만 건다. SIGKILL 은 걸 수 없다.
- 트랩은 **앞에서 도는 명령이 끝난 뒤**에 돈다. `wait` 로 기다리고 있으면 곧바로 돈다.
- `&` 줄은 0 을 남기고, 인자 없는 `wait` 도 0 이다. 띄운 작업의 종료 상태는 `wait PID` 로만 받는다.
- 서브셸에서 트랩은 처음 동작으로 돌아가고, 무시(`''`)만 서브셸과 자식 프로세스까지 간다. 스크립트가 끝나도 `&` 로 띄운 작업은 남는다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 08번)
- [`../03-exit-status-and-conditionals`](../03-exit-status-and-conditionals/2-summary.md) — 시그널로 끝난 명령의 종료 상태 · `kill -l 143`
- [`../06-functions-subshells-and-scope`](../06-functions-subshells-and-scope/2-summary.md) — 서브셸이 생기는 자리 · 서브셸의 `$$`
- [`../07-strict-mode-errexit-pipefail-nounset`](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) — `set -e` 가 끝내는 자리 · `||` 로 받는 실패 · bash 의 `ERR` 트랩
- [`cs/os/06-signals`](../../../../cs/os/06-signals/2-summary.md) — 시그널의 전달 · 처리 방식 셋 · fork · exec 때 남는 것 · 128 + N
- [`issue/shell/closed-pipe-sigpipe`](../../../../issue/shell/closed-pipe-sigpipe/2-summary.md) · [`issue/shell/script-modified-while-running`](../../../../issue/shell/script-modified-while-running/2-summary.md) — `trap '' PIPE` 를 서브셸 안에만 건 사고 · `mktemp -d` 사본과 그것을 지우는 뒷정리의 경로 가드
- POSIX.1-2024 XCU [2.9.3.1 Asynchronous AND-OR Lists · 2.12 Signals and Error Handling · 2.15 의 `trap`(DESCRIPTION · RATIONALE · CHANGE HISTORY) · `exit`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) · [`wait`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/wait.html) · [`nohup`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/nohup.html) · [유틸리티 목록](https://pubs.opengroup.org/onlinepubs/9799919799/idx/utilities.html)
- POSIX.1-2017(Issue 7 · 2018 Edition) XCU [2장](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html) — EXIT 조건이 언제 생기는지의 문장과 `trap -p` 가 없던 앞 판
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 3.7.6 Signals · 4.1 Bourne Shell Builtins 의 `trap` · 7.2 Job Control Builtins 의 `wait` · `disown`(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)
- 이 PC의 `man dash`(0.5.12)의 `trap` · `wait`, `man mktemp`(GNU coreutils 9.4), `man 7 signal` · GNU Coreutils 설명서의 [mktemp](https://www.gnu.org/software/coreutils/manual/html_node/mktemp-invocation.html) — `-u` 가 안전하지 않은 까닭

## 용어 풀이

- **트랩(trap)** — 조건이 생기면 돌리라고 셸에 걸어 둔 명령. 거는 내장 명령의 이름도 `trap` 이다.
- **조건(condition)** — 트랩의 계기. `EXIT` 이거나 `SIG` 를 뗀 시그널 이름이다. `EXIT` 에 건 트랩을 EXIT 트랩이라고 부른다.
- **앞에서 도는 명령(foreground command)** — 셸이 끝나기를 기다리며 돌리는 명령. `&` 없이 적은 보통의 줄이다.
- **비동기 목록(asynchronous list)** — `&` 로 끝낸 줄. 셸이 기다리지 않고 서브셸에서 돌린다. 이 글에서는 "`&` 로 띄운 작업"이라고 불렀다.
- **작업 제어(job control)** — 대화형 셸이 작업을 멈추고 앞 · 뒤로 옮기는 기능. 스크립트에서는 꺼져 있다.

## 더 들어가면

- `trap 'exit 143' TERM` 으로 끝난 셸은 부모가 보기에 "`exit` 로 143" 이고 "시그널로 끝남"이 아니다. 부모가 그 둘을 가려야 하면 뒷정리 뒤에 트랩을 풀고 같은 시그널을 스스로에게 다시 보낸다 — `trap 'trap - TERM; kill -TERM $$' TERM`. 두 꼴을 파이썬의 `subprocess` 로 띄워 보니 앞의 것은 `exit 143`, 뒤의 것은 "시그널 15 로 끝남"이었다. EXIT 만 건 bash 도 트랩을 돌린 뒤 시그널 15 로 끝났다(`v-more.sh`).
- `nohup 명령` 은 SIGHUP 을 무시하게 해 놓고 명령을 실행한다(표준: "the SIGHUP signal shall be set to be ignored"). (7)절의 "무시는 자식 프로세스까지 간다"를 쓰는 도구다. `nohup` 으로 띄운 셸은 스스로에게 SIGHUP 을 보내고도 살아 있었고, 없이 띄운 셸은 129 로 끝났다(`v-more.sh`). bash 의 `disown` 은 작업을 셸의 작업 표에서 지운다(`v-bash.sh` 에서 `jobs` 가 비었다). SIGHUP 은 signal(7)의 표에서 "Hangup detected on controlling terminal or death of controlling process" 다 — 그것이 누구에게 가는가는 `cs/os` 쪽이다.
- `trap -p` 는 POSIX.1-2024 에서 들어왔다("Austin Group Defects 1211 and 1212 are applied, adding the -p option"). bash 5.2 는 받았고 dash 0.5.12 는 `Illegal option -p` 로 거절했다. 걸린 트랩을 `saved=$(trap)` 으로 받아 두었다가 `eval` 로 되돌리는 표준의 예는 bash 에서 목록을 받았고 dash 에서는 빈 글을 받았다(`v-more.sh`).

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.9.3.1 · 2.12 · 2.15 의 `trap` · `exit`, 유틸리티 `wait` · `nohup` · 유틸리티 목록. 앞 판은 POSIX.1-2017(Issue 7 · 2018 Edition)의 XCU 2장. bash 는 이 PC의 `man bash`(GNU Bash 5.2)와 웹의 Bash Reference Manual(5.3), dash 는 이 PC의 `man dash`(0.5.12), `mktemp` 는 `man mktemp`(GNU coreutils 9.4), 시그널 번호는 `man 7 signal`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`v-more` · `v-bash`)도 같은 날 돌렸다. 셸이 표준 오류에 찍는 `Terminated` 줄은 PID 가 들어 있어 버린 스크립트가 있다(소스의 `exec 2>/dev/null`).\
**판** — 셸마다 다르다고 적은 자리(시그널로 끝날 때의 EXIT 트랩 · 다시 `wait` 한 결과 · 조건의 이름)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. bash 5.3 과 dash 0.5.13 은 돌리지 않았다. 터미널의 Ctrl+C 와 터미널이 닫힐 때의 SIGHUP 은 돌려 보지 않았다.
