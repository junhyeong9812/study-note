# shell/syntax/04 — 파이프 · 리디렉션 · 파일 기술자 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

03번 주제는 명령이 끝나면서 남기는 수 하나를 보았고, 그 수가 파이프와 만나는 자리를 이 주제로 넘겼다([03](../03-exit-status-and-conditionals/2-summary.md)).
이 주제는 명령이 **도는 동안 글을 주고받는 통로**를 본다 — 통로에 붙은 번호(파일 기술자), 통로를 파일로 돌리는 문법(리디렉션), 한 명령의 출력을 다음 명령의 입력에 잇는 문법(파이프)이다.
`2>&1` 을 어디에 적느냐로 결과가 갈리는 까닭이 이 주제의 가운데에 있다.
파이프로 이은 명령이 서브셸에서 돈다는 것은 06번 주제로, 앞 명령의 실패를 살리는 `pipefail` 은 07번 주제로 넘어간다([목록](../README.md)).
셸이 이 문법을 커널에 시키는 방법(`open` · `dup2` · `pipe`)은 [`cs/os/21`](../../../../cs/os/21-files-and-descriptors/2-summary.md) · [`cs/os/30`](../../../../cs/os/30-ipc/2-summary.md)의 몫이고 여기서는 문법만 다룬다.

세 층의 뜻은 01번 주제와 같다. 이 주제의 사실도 셋 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)의 셸 명령 언어가 정한 것 | 표준 원문 인용 |
| **구현(셸)** | bash · dash 가 그렇게 하는 것. 표준이 정하지 않았거나 표준에 없는 문법이다 | 그 셸의 매뉴얼 + 실행 출력 |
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
| 리디렉션이 처리되는 차례 · 파일에 남는 글 | 달라지지 않음 | 셸의 규칙이다 |
| 리디렉션이 실패한 명령의 종료 상태 | **셸마다 다르다** | bash 는 1, dash 는 2 였다 |
| `&>` · `\|&` · `<<<` · `<(…)` 가 되는가 | **셸마다 다르다** | (4) · (5) · (6) · (8)절 |
| `/dev/fd/63` 의 번호 | 달라질 수 있다 | 한 줄에 둘을 쓰면 63 과 62 였다(`v-bash.sh`) |

출력은 오류 문구를 영어로 고정하려고 `LC_ALL=C` 로 돌렸고, 스크립트는 빈 폴더 `w/` 를 새로 만든 뒤 시작한다.
표준 출력과 표준 오류를 함께 받아 실었으므로 **파일로 돌리지 않은 글은 전부 출력 칸에 보인다.** 스크립트의 표준 입력은 `/dev/null` 이다.

## 한눈에 — 쉽게 말하면

**명령은 번호 붙은 통로로 읽고 쓰고, 셸은 명령을 실행하기 전에 그 번호가 가리키는 곳을 바꿔 놓는다 — 적힌 차례대로, 하나씩.**

| 비유 | 실체 |
|---|---|
| 방마다 달린 번호 붙은 관 — 0번으로 받고, 1번으로 내보내고, 2번으로 경고를 내보낸다 | 파일 기술자 0(표준 입력) · 1(표준 출력) · 2(표준 오류) |
| 일꾼이 들어오기 전에 관의 끝을 다른 통에 꽂아 두는 일 | 리디렉션 — `> 파일` · `< 파일` |
| "2번 관을 **지금** 1번이 꽂힌 그 통에 같이 꽂아라" | `2>&1` — 이름이 아니라 그때 가리키던 곳을 베낀다 |
| 한 방의 1번 관을 옆방의 0번 관에 잇는 일 | 파이프 `\|` |

```text
  both > a.txt 2>&1              both 2>&1 > b.txt
  ① > a.txt   1 ─▶ a.txt         ① 2>&1      2 ─▶ 화면   (1 이 가리키던 곳)
              2 ─▶ 화면          ② > b.txt   1 ─▶ b.txt
  ② 2>&1      2 ─▶ a.txt                     2 ─▶ 화면   (그대로 남는다)

  both 2>&1 | sed …              ⓪ 파이프가 먼저   1 ─▶ 파이프
                                 ① 2>&1            2 ─▶ 파이프
```

> **파일 기술자(file descriptor · fd)** — 프로세스가 연 파일 · 파이프 · 터미널에 붙는 0 이상의 작은 수. `cs/os/21` 은 "파일 디스크립터"라고 쓴다.\
> 예: `ls /nonexistent 2> err.txt` 는 `ls` 의 2번(표준 오류)을 `err.txt` 로 돌린다.

## 이 주제가 답하려는 질문

1. `cmd > f 2>&1` 과 `cmd 2>&1 > f` 는 왜 다른가 — `2>&1` 은 무엇을 베끼는가.
2. `sort f > f` 는 왜 파일을 비우는가 — 리디렉션과 명령 가운데 무엇이 먼저인가.
3. `cmd 2>&1 | less` 에서는 `2>&1` 이 앞에 있는데 왜 오류까지 파이프로 가는가.

## 동작 방식

### (1) 리디렉션은 인자가 아니다 — 번호 붙은 통로 0 · 1 · 2

```text
===== 소스: e1-fd.sh =====
# 리디렉션은 인자가 아니다 — 셸이 떼어 내고 명령을 실행한다
cd w
args() { echo "인자 $# 개: $*"; }
args a > out.txt b
cat out.txt
> first.txt args c d
cat first.txt
both() { echo "표준 출력"; echo "표준 오류" >&2; }
both 2> e.txt
echo "--- e.txt: $(cat e.txt)"
echo hello 2> two.txt
echo "--- two.txt 의 크기: $(wc -c < two.txt)"
echo hello 2 > two.txt
echo "--- two.txt: $(cat two.txt)"
===== 명령: bash e1-fd.sh  (dash · bash --posix 도 같은 출력) =====
인자 2 개: a b
인자 2 개: c d
표준 출력
--- e.txt: 표준 오류
hello
--- two.txt 의 크기: 0
--- two.txt: hello 2
(exit 0)
```

- 리디렉션의 꼴은 `[n]연산자 낱말` 이다. 셸은 이것을 **떼어 낸 뒤** 명령을 실행한다. 표준: "The optional number, redirection operator, and word shall not appear in the arguments provided to the command to be executed"(XCU 2.7). `args a > out.txt b` 가 받은 인자는 `a` · `b` 둘이다.
- 자리는 어디든 된다. 명령 이름 앞(`> first.txt args c d`)에 적어도 같은 뜻이었다. bash(1) REDIRECTION: "may precede or appear anywhere within a simple command or may follow a command".
- 번호를 안 적으면 `<` 는 0번(표준 입력), `>` 는 1번(표준 출력)이다(XCU 2.7.1 · 2.7.2). 표준 오류는 2번이고(bash(1): "the standard error output (file descriptor 2)") 번호를 적어 `2>` 로 돌린다(번호 없이 둘을 함께 돌리는 `&>` 는 bash 의 문법이다 — (4)절).
- `both 2> e.txt` 는 2번만 파일로 돌렸다. 1번으로 나간 `표준 출력` 은 화면에 남았다. 오류 문구와 결과를 다른 통로로 내보내는 까닭이 이것이다 — 결과를 파일로 받아도 오류는 화면에 보인다.
- **번호는 연산자에 붙여 쓴다.** 표준: "with no intervening <blank> characters allowed". `echo hello 2> two.txt` 는 2번을 돌려 파일이 비었고, `echo hello 2 > two.txt` 는 `2` 가 인자가 되어 파일에 `hello 2` 가 들어갔다.
- 번호는 0 ~ 9 까지를 모든 셸이 받는다(XCU 2.7: "shall support at least 0 to 9, inclusive"). 3번부터는 스크립트가 직접 열어 쓰는 통로다((7)절).

### (2) 여는 꼴 `>` · `>>` · `<` — 파일은 명령보다 먼저 열린다

```text
===== 소스: e2-open.sh =====
# 여는 꼴 — 파일은 명령이 실행되기 전에 열린다
cd w
echo one > log.txt; echo two >> log.txt
echo three > log.txt; echo four >> log.txt
cat log.txt
nosuchcmd > made.txt
echo "nosuchcmd -> $?"
ls
printf 'b\na\n' > f.txt
sort f.txt > f.txt
echo "sort 뒤 f.txt 의 크기: $(wc -c < f.txt)"
===== 명령: bash e2-open.sh  (dash · bash --posix 도 같은 출력 — 오류 문구만 dash 가 `nosuchcmd: not found`) =====
three
four
e2-open.sh: line 6: nosuchcmd: command not found
nosuchcmd -> 127
log.txt
made.txt
sort 뒤 f.txt 의 크기: 0
(exit 0)
```

- `> 파일` 은 파일이 없으면 만들고 **있으면 비운 뒤** 쓰기로 연다(XCU 2.7.2: "as if the open() function was called with the O_TRUNC flag set"). `>> 파일` 은 비우지 않고 끝에 붙인다(2.7.3 — `O_APPEND`). `< 파일` 은 읽기로 연다(2.7.1). `echo three > log.txt` 가 앞의 두 줄을 지웠다.
- **리디렉션은 명령이 실행되기 전에 처리된다.** bash(1): "Before a command is executed, its input and output may be redirected". 없는 명령 `nosuchcmd` 는 127 로 끝났는데 `made.txt` 는 이미 만들어져 있었다.
- **`sort f.txt > f.txt` 는 파일을 비운다.** 셸이 `> f.txt` 로 파일을 먼저 비우고, 그 뒤에 실행된 `sort` 는 빈 파일을 읽는다. 명령이 "다 읽은 뒤에 쓰는" 것이 아니다.
- 고치는 법 — 다른 파일에 쓴 뒤 이름을 바꾼다(`sort f.txt > f.tmp && mv f.tmp f.txt`). `sort` 는 스스로 여는 `-o` 가 있다(POSIX `sort`: "This file can be the same as one of the input files").
- 파일을 못 열면 리디렉션이 실패하고(XCU 2.7: "A failure to open or create a file shall cause a redirection to fail") 명령은 실행되지 않았다 — 없는 파일을 `<` 로 준 명령이 만들었어야 할 파일이 생기지 않았다. 그때의 종료 상태는 bash 1 · dash 2 였다(`e2b-fail.sh`).

### (3) ★ `2>&1` 의 차례 — 왼쪽부터 하나씩, 그때 가리키던 곳을 베낀다

```text
===== 소스: e3-order.sh =====
# 2>&1 의 차례 — 왼쪽부터 하나씩
cd w
both() { echo "표준 출력"; echo "표준 오류" >&2; }
echo "[both > a.txt 2>&1]"
both > a.txt 2>&1
echo "[both 2>&1 > b.txt]"
both 2>&1 > b.txt
echo "--- a.txt"; cat a.txt
echo "--- b.txt"; cat b.txt
===== 명령: bash e3-order.sh  (dash · bash --posix 도 같은 출력) =====
[both > a.txt 2>&1]
[both 2>&1 > b.txt]
표준 오류
--- a.txt
표준 출력
표준 오류
--- b.txt
표준 출력
(exit 0)
```

- `n>&m` 은 **n번을 m번의 복사로 만든다.** 표준: "shall be made to be a copy of the file descriptor denoted by word"(XCU 2.7.6). 베끼는 것은 "m번이라는 이름"이 아니라 **그 순간 m번이 가리키던 곳**이다. 뒤에 m번을 다른 데로 돌려도 n번은 따라가지 않는다.
- 리디렉션이 여럿이면 **적힌 차례대로** 처리된다. 표준: "the order of evaluation is from beginning to end"(XCU 2.7).
- 이 둘을 합치면 두 줄의 차이가 나온다. 출력의 `표준 오류` 한 줄은 둘째 명령이 화면에 낸 것이다.

| 줄 | ①을 처리한 뒤 | ②를 처리한 뒤 | 결과 |
|---|---|---|---|
| `both > a.txt 2>&1` | 1 → `a.txt` · 2 → 화면 | 1 → `a.txt` · 2 → `a.txt` | 둘 다 파일로 |
| `both 2>&1 > b.txt` | 1 → 화면 · 2 → 화면(1 을 베꼈다) | 1 → `b.txt` · 2 → 화면 | 오류는 화면에 남는다 |

- bash 매뉴얼도 같은 두 줄(`ls > dirlist 2>&1` · `ls 2>&1 > dirlist`)을 들고 까닭을 적는다: "because the standard error was duplicated from the standard output before the standard output was redirected to dirlist".
- `&` 를 빠뜨린 `2>1` 은 복제가 아니라 **이름이 `1` 인 파일**로 2번을 돌린다. 폴더에 `1` 이라는 파일이 생겼다(`e10-misc.sh`).

### (4) 한 번 열어 베끼기와 두 번 열기 — `> f 2>&1` 과 `> f 2> f`

```text
===== 소스: e4-share.sh =====
# 한 번 열어 베끼는 것과 같은 파일을 두 번 여는 것
cd w
three() { echo "AAAAAAAAAA"; echo "BBB" >&2; echo "CC"; }
three > one.txt 2>&1
three > two.txt 2> two.txt
echo "--- one.txt  (> one.txt 2>&1)";       cat one.txt
echo "--- two.txt  (> two.txt 2> two.txt)"; cat two.txt
===== 명령: bash e4-share.sh  (dash · bash --posix 도 같은 출력) =====
--- one.txt  (> one.txt 2>&1)
AAAAAAAAAA
BBB
CC
--- two.txt  (> two.txt 2> two.txt)
BBB
AAAAAA
CC
(exit 0)
```

- `> one.txt 2>&1` 은 파일을 **한 번** 열고 2번이 그것을 베낀다. 두 번호가 "어디까지 썼나"를 함께 쓰므로 글이 쓴 차례대로 이어진다. 복제한 번호가 위치를 함께 쓰는 까닭은 [`cs/os/21`](../../../../cs/os/21-files-and-descriptors/2-summary.md)의 「열린 파일 기록」에 있다.
- `> two.txt 2> two.txt` 는 같은 파일을 **두 번** 연다. 번호마다 위치를 따로 가져서 둘 다 파일의 맨 앞부터 쓴다. `BBB` 가 먼저 쓰인 `AAAAAAAAAA` 의 앞 네 바이트(`BBB` 와 줄바꿈)를 덮었고 `AAAAAA` 만 남았다.
- 두 번 열더라도 둘 다 `>>` 면 깨지지 않았다(`e4b-append.sh`). 붙여 쓰기로 연 파일은 쓸 때마다 끝으로 가서 쓰기 때문이다(`cs/os/21` 의 `O_APPEND`). 그래도 한 파일에 둘을 모을 때는 `>> f 2>&1` 로 한 번만 연다.
- **`&> 파일` 은 bash 의 줄임이다.** bash(1)는 이 꼴이 `>word 2>&1` 과 "semantically equivalent" 라고 적는다. 붙여 쓰는 꼴은 `&>>` 다.
- 표준의 리디렉션에는 `&>` 가 없다. 이 PC의 dash 는 `both &> all.txt` 를 **`both &` 와 `> all.txt`** 로 읽었다. `both` 는 뒤에서 돌며 화면에 두 줄을 찍었고 `all.txt` 는 빈 파일로 남았다. 오류 문구도 없었다(`e5-amp.sh`).

### (5) ★ 파이프 — 표준 출력만 잇고, 리디렉션보다 먼저 놓인다

```text
===== 소스: e6-pipe.sh =====
# 파이프는 표준 출력만 잇는다 — 그리고 리디렉션보다 먼저 놓인다
cd w
both() { echo "표준 출력"; echo "표준 오류" >&2; }
echo "[both | sed]"
both | sed 's/^/  sed> /'
echo "[both 2>&1 | sed]"
both 2>&1 | sed 's/^/  sed> /'
echo "[both 2>&1 > only.txt | sed]"
both 2>&1 > only.txt | sed 's/^/  sed> /'
echo "--- only.txt: $(cat only.txt)"
n=0
printf 'a\nb\n' | while read -r line; do n=$((n+1)); done
echo "파이프로 받은 while 뒤 n=$n"
n=0
printf 'a\nb\n' > in.txt
while read -r line; do n=$((n+1)); done < in.txt
echo "파일에서 받은 while 뒤 n=$n"
===== 명령: bash e6-pipe.sh  (dash · bash --posix 도 같은 출력) =====
[both | sed]
표준 오류
  sed> 표준 출력
[both 2>&1 | sed]
  sed> 표준 출력
  sed> 표준 오류
[both 2>&1 > only.txt | sed]
  sed> 표준 오류
--- only.txt: 표준 출력
파이프로 받은 while 뒤 n=0
파일에서 받은 while 뒤 n=2
(exit 0)
```

- `A | B` 는 A 의 **표준 출력**을 B 의 표준 입력에 잇는다(XCU 2.9.2). 2번은 잇지 않는다. `both | sed` 에서 `표준 오류` 는 `sed` 를 거치지 않고 화면에 나왔다.
- **파이프가 먼저 놓이고 그 명령의 리디렉션이 그 뒤에 처리된다.** 표준: "shall be considered to be assigned by the pipeline before any redirection specified by redirection operators that are part of the command". `both 2>&1 | sed` 에서 `2>&1` 이 처리될 때 1번은 이미 파이프다. 그래서 2번도 파이프로 간다 — (3)절의 "왼쪽부터"와 어긋나지 않는다. `|` 는 리디렉션이 아니다.
- 같은 규칙으로 `both 2>&1 > only.txt | sed` 는 **오류만** 파이프로 보낸다. 2번이 파이프를 베낀 뒤에 1번이 파일로 떠났다.
- bash 의 `|&` 는 `2>&1 |` 의 줄임이다(bash(1): "it is shorthand for 2>&1 |"). 표준에 없고 dash 는 문법 오류로 끝났다(`e6b-pipe-bash.sh`).
- **파이프라인의 명령은 저마다 서브셸에서 돈다.** 표준: "each command of a multi-command pipeline is in a subshell environment; as an extension, however, any or all commands in a pipeline may be executed in the current environment"(XCU 2.13). 그래서 파이프 뒤의 `while` 안에서 바꾼 `n` 은 반복문이 끝나면 0 이다. 파일에서 받은 `while` 은 지금의 셸에서 돌아 2 가 남았다. 서브셸은 06번 주제가 다룬다.
- 파이프라인의 종료 상태는 맨 오른쪽 명령의 것이다(03번 주제 (2)절). bash 는 명령마다의 값을 `PIPESTATUS` 배열에 남긴다 — `false | true` 뒤에 `1 0` 이었다(`e6b-pipe-bash.sh`).
- 읽는 쪽이 끝난 뒤에도 쓰는 쪽이 계속 쓰면, 그 시그널을 무시하지 않는 한 SIGPIPE 로 끝난다. `yes | head -1` 뒤의 `PIPESTATUS` 는 `141 0` 이었다(같은 스크립트). 이 일의 사고 카드가 [`issue/shell/closed-pipe-sigpipe`](../../../../issue/shell/closed-pipe-sigpipe/2-summary.md)이고 커널 쪽은 `cs/os/30` 이다.

### (6) here-document — 뒤따르는 줄들이 표준 입력이 된다

```text
===== 소스: e7-heredoc.sh =====
# here-document — 뒤따르는 줄들이 표준 입력이 된다
name=world
cat <<EOF
hello $name / $(echo sub) / $((1 + 2)) / \$name / "$name"
EOF
cat <<'EOF'
hello $name / $(echo sub)
EOF
if true; then
	cat <<-EOF
	탭으로 들여 쓴 줄
	EOF
fi
===== 명령: bash e7-heredoc.sh  (dash · bash --posix 도 같은 출력) =====
hello world / sub / 3 / $name / "world"
hello $name / $(echo sub)
탭으로 들여 쓴 줄
(exit 0)
```

- `<<낱말` 은 다음 줄부터 **그 낱말만 있는 줄**이 나올 때까지를 명령의 표준 입력으로 준다. 표준: "continues until there is a line containing only the delimiter and a <newline>, with no <blank> characters in between"(XCU 2.7.4).
- 낱말을 인용하지 않으면 안의 줄은 매개변수 확장 · 명령 치환 · 산술 확장을 거친다. 첫 문서에서 `$name` 은 `world`, `$(echo sub)` 는 `sub`, `$((1 + 2))` 는 `3` 이 됐다. 백슬래시는 큰따옴표 안에서처럼 읽혀 `\$name` 은 글자로 남았다.
- 큰따옴표는 here-document 안에서 특별한 글자가 아니다(2.7.4: "shall not be treated specially within a here-document"). `"$name"` 은 따옴표째로 `"world"` 가 됐다. 예외는 `$(…)` · `` `…` `` · `${…}` 의 안이다 — 거기서는 큰따옴표가 보통 때처럼 읽힌다.
- **낱말의 어느 부분이든 인용하면 안의 줄은 확장되지 않는다**("the here-document lines shall not be expanded"). `<<'EOF'` 의 `$name` 은 글자 그대로 나왔다. 다른 프로그램이 읽을 스크립트나 설정을 그대로 넣을 때 이 꼴을 쓴다.
- `<<-` 는 줄 앞의 **탭**을 지운다. 끝 낱말의 줄도 그렇다. 빈칸은 지우지 않는다("all leading <tab> characters shall be stripped").
- 끝 낱말과 같은 줄이 본문에 있으면 거기서 끝나 버린다. 그 사고는 [`issue/shell/quoting-expansion-layers`](../../../../issue/shell/quoting-expansion-layers/2-summary.md)에 있다.
- bash 의 `<<< 낱말`(here-string)은 낱말 하나에 줄바꿈을 붙여 표준 입력으로 준다. 낱말은 확장하되 나누지 않는다(bash(1): "Pathname expansion and word splitting are not performed"). 표준에 없고 dash 는 문법 오류였다(`e7b-herestring.sh`).

### (7) 복합 명령의 리디렉션과 `exec` — 여러 명령에 한 번에 건다

```text
===== 소스: e8-exec.sh =====
# 복합 명령의 리디렉션과 exec
cd w
{ echo one; ls /nonexistent; echo two; } > group.txt 2>&1
echo "--- group.txt"; cat group.txt
printf 'x 1\ny 2\n' > in.txt
while read -r k v; do echo "$k=$v"; done < in.txt
read -r a < in.txt; read -r b < in.txt
echo "줄마다 따로 열면: $a / $b"
exec 3< in.txt
read -r a <&3; read -r b <&3
exec 3<&-
echo "3번으로 한 번 열면: $a / $b"
===== 명령: bash e8-exec.sh  (dash · bash --posix 도 같은 출력) =====
--- group.txt
one
ls: cannot access '/nonexistent': No such file or directory
two
x=1
y=2
줄마다 따로 열면: x 1 / x 1
3번으로 한 번 열면: x 1 / y 2
(exit 0)
```

- `{ …; }` · `while … done` · `if … fi` 같은 복합 명령은 끝 낱말 뒤에 리디렉션을 달 수 있고, 그것은 **안의 모든 명령**에 걸린다. 표준: "Each redirection shall apply to all the commands within the compound command that do not explicitly override that redirection"(XCU 2.9.4).
- 파일은 **한 번** 열린다. `{ …; } > group.txt 2>&1` 안의 세 명령이 쓴 글이 차례로 이어졌다. 명령마다 `> group.txt` 를 달았다면 마지막 것만 남는다.
- `while read … done < in.txt` 도 같다. 반복문 전체가 파일을 한 번 열고 `read` 가 돌 때마다 다음 줄을 읽는다.
- **한 번 연 통로는 읽은 자리를 기억한다.** `read … < in.txt` 를 두 번 쓰면 번번이 새로 열어 둘 다 첫 줄을 읽었다. 3번으로 한 번 열고 `<&3` 로 두 번 읽으면 첫 줄과 둘째 줄이 나왔다.
- **`exec` 에 명령 없이 리디렉션만 주면 지금의 셸에 걸린다.** 표준: "any redirections associated with the exec command shall be made in the current shell execution environment". `exec 3< in.txt` 뒤로는 3번이 열린 채 남고 `exec 3<&-` 로 닫는다.
- `exec > log.txt 2>&1` 은 그 뒤 스크립트의 표준 출력과 표준 오류를 파일로 보낸다. 되돌리려면 먼저 **둘 다** 베껴 둔다 — `exec 4>&1 5>&2` 로 남겨 두고, 뒤에 `exec 1>&4 2>&5 4>&- 5>&-` 로 되돌린다. 1번만 되돌리면 표준 오류는 계속 파일로 간다. 닫은 번호에 쓰면 리디렉션 오류다 — bash 는 `3: Bad file descriptor` 와 함께 1 을, dash 는 2 를 냈다(`e8b-exec-log.sh`).

### (8) 프로세스 치환 `<(…)` — 명령의 출력을 파일 이름으로(bash)

```text
===== 소스: e9-procsub.sh =====
# 프로세스 치환 — 명령의 출력을 파일 이름으로 건넨다 (bash)
cd w
echo <(true)
printf 'b\na\n' > x.txt; printf 'a\nc\n' > y.txt
diff <(sort x.txt) <(sort y.txt)
echo "diff -> $?"
n=0
while read -r line; do n=$((n+1)); done < <(printf 'a\nb\n')
echo "프로세스 치환에서 받은 while 뒤 n=$n"
===== 명령: bash e9-procsub.sh  (bash --posix 도 같은 출력) =====
/dev/fd/63
2c2
< b
---
> c
diff -> 1
프로세스 치환에서 받은 while 뒤 n=2
(exit 0)
```

- `<(목록)` 은 리디렉션이 아니라 **확장**이다. 목록을 뒤에서 돌리고 그 출력을 읽을 수 있는 **파일 이름**으로 바뀐다. bash(1): "The process list is run asynchronously, and its input or output appears as a filename. This filename is passed as an argument to the current command".
- 이 PC에서 그 이름은 `/dev/fd/63` 이었다. `echo` 가 받은 인자가 그것이다. `>(목록)` 은 반대로, 그 이름에 쓴 글이 목록의 입력이 된다.
- 파이프는 입력 하나만 잇는다. 프로세스 치환은 **파일 이름을 받는 명령에 명령의 출력을 여럿** 줄 수 있다 — `diff <(sort x.txt) <(sort y.txt)` 는 임시 파일 없이 정렬한 둘을 견줬다.
- `while … done < <(명령)` 은 (5)절의 문제를 푼다. 반복문이 파이프라인의 한 칸이 아니라서 지금의 셸에서 돌고 `n` 이 2 로 남았다. 앞의 `<` 는 리디렉션, 뒤의 `<(…)` 는 파일 이름이고 **둘 사이를 띄운다**. `<` 와 `(` 사이는 띄우지 않는다 — 띄우면 리디렉션으로 읽혀 문법 오류였다(`v2-bash.sh`).
- 안에서 돈 명령의 종료 상태는 바깥 명령의 것에 들어가지 않는다. `cat <(false)` 뒤의 `$?` 는 0 이었다.
- 표준에 없다. 이 PC의 dash 는 `Syntax error: "(" unexpected` 와 함께 2 로 끝났다.

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `[n]> 파일` · `[n]>> 파일` | n번(없으면 1)을 파일로 — 비우고 쓰기 · 끝에 붙이기 | POSIX |
| `[n]< 파일` | n번(없으면 0)을 파일에서 읽기로 | POSIX |
| `[n]>\| 파일` · `[n]<> 파일` | `set -C`(이미 있는 파일을 `>` 로 덮어쓰지 못하게 하는 옵션)여도 덮어쓴다 · 읽기와 쓰기로 연다 | POSIX |
| `[n]>&m` · `[n]<&m` · `[n]>&-` · `[n]<&-` | n번을 m번의 복사로 · n번을 닫는다 | POSIX |
| `<<낱말` · `<<-낱말` | here-document · 줄 앞의 탭을 지우는 꼴 | POSIX |
| `A \| B` | A 의 1번을 B 의 0번에 | POSIX |
| `exec 리디렉션…` | 지금의 셸에 건다 | POSIX |
| `&> 파일` · `&>> 파일` · `A \|& B` | `> 파일 2>&1` · `>> 파일 2>&1` · `A 2>&1 \| B` | bash |
| `<<< 낱말` | 낱말 하나를 표준 입력으로 | bash |
| `<(목록)` · `>(목록)` | 명령의 출력 · 입력을 파일 이름으로 | bash |

## 어디서 틀리나

### 1. ★ `2>&1` 을 `>` 앞에 적는다

- (3)절 그대로다. `cmd 2>&1 > out.log` 는 오류를 화면에 남긴다. cron 처럼 화면이 없는 곳에서 돌면 오류가 파일에 없다.
- 고치는 법 — 파일을 먼저, 복제를 뒤에: `cmd > out.log 2>&1`. 파이프 앞에서는 `cmd 2>&1 | …` 가 맞다((5)절).

### 2. ★ 읽는 파일에 `>` 로 쓴다

- (2)절 그대로다. `sort f > f` · `grep -v x f > f` 는 명령이 돌기 전에 파일이 비워진다.
- 고치는 법 — 다른 파일에 쓰고 성공하면 이름을 바꾼다. 리디렉션이 만든 빈 파일이 실패를 가린 사고는 [`issue/shell/argument-size-limit`](../../../../issue/shell/argument-size-limit/2-summary.md)에 있다.

### 3. 반복문 안의 명령이 반복문의 표준 입력을 먹는다

- `while read -r line; do …; done < in.txt` 안의 명령도 같은 0번을 물려받는다((7)절). 안에 표준 입력을 끝까지 읽는 명령(`cat` 같은 것)이 하나 있으면 남은 줄을 다 가져가 반복이 한 번으로 끝난다. 세 줄짜리 파일에서 `줄: a` 만 찍혔다(`e10-misc.sh`).
- 고치는 법 — 안의 명령에 `< /dev/null` 을 달거나, 목록을 다른 번호로 연다: `while read -r line <&3; do …; done 3< in.txt`. 두 꼴 모두 세 줄이 다 나왔다. `ssh` 에는 같은 일을 하는 `-n` 이 있다(ssh(1): "Redirects stdin from /dev/null").

### 4. `#!/bin/sh` 스크립트에 `&>` · `|&` · `<<<` · `<(…)` 를 쓴다

- (4) · (5) · (6) · (8)절 그대로다. 셋은 dash 에서 문법 오류로 멈추지만 **`&>` 는 조용히 다른 뜻으로 돈다** — 명령이 뒤에서 돌고 파일은 비어 있다.
- 고치는 법 — 첫 줄을 `#!/bin/bash` 로 하거나 `> f 2>&1` · `2>&1 |` 로 쓴다(10번 주제).

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 리디렉션은 인자에서 빠지고 적힌 차례대로 처리된다 | **POSIX 보장** | XCU 2.7 |
| `n>&m` 은 n번을 m번의 복사로 만든다 | **POSIX 보장** | XCU 2.7.6 |
| 파이프가 그 명령의 리디렉션보다 먼저 놓인다 | **POSIX 보장** | XCU 2.9.2 |
| 파이프라인의 명령은 서브셸에서 돈다(셸이 지금의 환경에서 돌려도 된다) | **POSIX 보장**(허락이 붙은) | XCU 2.13 |
| 파이프 뒤의 `while` 에서 바꾼 변수가 사라진다 | **구현(bash · dash)** — bash 는 `lastpipe` 로 바꿀 수 있다 | (5)절 실측 · bash(1) `lastpipe` |
| `&>` · `\|&` · `<<<` · `<(…)` | **구현(bash)** — 표준에 없다 | bash(1) · dash 실측 |
| 리디렉션이 실패한 명령의 종료 상태가 1 | **구현(bash)** — dash 는 2 | (2) · (7)절 실측 |
| `<(…)` 가 `/dev/fd/63` 으로 바뀐다 | **이 PC의 관찰** | (8)절 실측 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 출력과 오류를 한 파일에 | `cmd > f 2>&1` | 한 번 열어 베낀다 — 차례가 지켜진다 |
| 오류 문구를 내보낼 때 | `echo "실패" >&2` | 결과를 받는 파이프 · 파일에 섞이지 않는다 |
| 여러 명령의 출력을 한 파일에 | `{ a; b; } > f` | 한 번 연다 — 명령마다 `>>` 를 달지 않는다 |
| 반복문에서 바꾼 변수를 뒤에 쓸 때 | `while … done < 파일` · bash 면 `done < <(cmd)` | 파이프 뒤의 반복문은 서브셸이다 |
| 여러 줄을 명령의 입력으로 | `cmd <<'EOF' … EOF` | 확장이 필요 없으면 낱말을 인용한다 |

## 핵심 문장

- 리디렉션은 인자가 아니다. 셸이 떼어 내어 **명령을 실행하기 전에** 처리한다 — 그래서 `sort f > f` 는 파일을 비운다.
- 번호를 안 적으면 `<` 는 0번, `>` 는 1번이다. 표준 오류는 `2>` 로 따로 돌린다.
- 리디렉션은 **왼쪽부터 하나씩** 처리되고, `2>&1` 은 **그때 1번이 가리키던 곳**을 베낀다. `> f 2>&1` 과 `2>&1 > f` 가 다른 까닭이다.
- `> f 2>&1` 은 한 번 열어 베끼고 `> f 2> f` 는 두 번 연다. 두 번 열면 서로의 글을 덮는다.
- 파이프는 표준 출력만 잇고 **리디렉션보다 먼저** 놓인다. `cmd 2>&1 | …` 가 오류까지 보내는 까닭이다.
- 복합 명령의 리디렉션과 `exec` 는 통로를 한 번 열어 여러 명령이 이어 쓰게 한다.
- `&>` · `|&` · `<<<` · `<(…)` 는 bash 의 문법이다. `sh` 에서 `&>` 는 오류 없이 다른 뜻이 된다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 04번)
- [`../02-quoting-and-expansion-order`](../02-quoting-and-expansion-order/2-summary.md) — 파일 이름 자리의 낱말이 거치는 확장 · 낱말 나누기
- [`../03-exit-status-and-conditionals`](../03-exit-status-and-conditionals/2-summary.md) — 파이프라인의 종료 상태 · `[ 10 > 9 ]` 가 파일을 만드는 까닭
- [`cs/os/21-files-and-descriptors`](../../../../cs/os/21-files-and-descriptors/2-summary.md) — 파일 기술자 표와 열린 파일 기록 · 복제한 번호가 위치를 함께 쓰는 까닭 · `O_APPEND`
- [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) · [`cs/os/30-ipc`](../../../../cs/os/30-ipc/2-summary.md) — 셸이 리디렉션과 파이프를 만드는 시스템 호출(`dup2` · `pipe`) · 파이프의 용량과 SIGPIPE
- [`issue/shell/closed-pipe-sigpipe`](../../../../issue/shell/closed-pipe-sigpipe/2-summary.md) — 읽는 쪽이 끝난 파이프에 쓰다 죽는 사고의 카드
- POSIX.1-2024 XCU [2.7 Redirection(2.7.1 ~ 2.7.7) · 2.8.1 Consequences of Shell Errors · 2.9.2 Pipelines · 2.9.4 Compound Commands · 2.13 Shell Execution Environment · `exec`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) · [`sort`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sort.html)
- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — 3.2.3 Pipelines · 3.5.6 Process Substitution · 3.6 Redirections(웹의 판은 5.3 이다. 돌린 판 5.2 의 문장은 `man bash` 에서 확인했다)

## 용어 풀이

- **리디렉션(redirection)** — 명령을 실행하기 전에 파일 기술자가 가리키는 곳을 바꾸는 셸의 문법. "방향 바꾸기".
- **표준 입력 · 표준 출력 · 표준 오류** — 0번 · 1번 · 2번 파일 기술자. 영어로 stdin · stdout · stderr.
- **복합 명령(compound command)** — `{ …; }` · `( … )` · `if` · `while` · `for` · `case` 처럼 다른 명령을 안에 담는 명령.
- **서브셸(subshell)** — 지금의 셸을 베껴 만든 환경. 안에서 바꾼 변수는 바깥에 남지 않는다(06번 주제).

## 더 들어가면

- 번호 셋으로 1번과 2번을 맞바꿀 수 있다. `both 3>&1 1>&2 2>&3 3>&- | sed …` 에서 `sed` 는 `표준 오류` 를 받았고 `표준 출력` 은 화면에 나왔다(`v-variants.sh`). 왼쪽부터 읽으면 된다 — 3번에 파이프를 남겨 두고, 1번을 화면으로, 2번을 남겨 둔 파이프로 보낸 뒤 3번을 닫는다.
- **특수 내장 명령의 리디렉션 오류는 스크립트를 끝낸다.** 표준의 표(XCU 2.8.1)는 "Redirection error with special built-in utilities" 에 비대화형 셸이 "shall exit" 라고 적는다. `: > /nonexistent-dir/x` 에서 dash 와 `bash --posix` 는 그 줄에서 끝났고(2 · 1), 기본 모드의 bash 는 다음 줄로 넘어갔다(`v-variants.sh`). 보통의 명령(`echo`)에서는 세 셸 모두 이어 갔다.
- 파일 이름 자리의 변수도 인용한다. `f='my report.txt'` 일 때 `echo x > $f` 는 bash 에서 `ambiguous redirect` 오류(1)였고, dash 와 `bash --posix` 는 이름에 빈칸이 든 파일을 만들었다(`e2b-fail.sh`). 표준은 이 낱말이 거치는 확장에 낱말 나누기를 넣지 않고(XCU 2.7), bash 는 나눈 뒤 낱말이 여럿이면 오류를 낸다(bash(1): "If it expands to more than one word, bash reports an error").
- `set -o pipefail` 은 POSIX.1-2024 에 들어갔다(XCU 2.9.2 의 종료 상태 표). 앞 판(Issue 7)의 같은 장에는 이 낱말이 없다. 이 PC의 dash 0.5.12 는 `Illegal option -o pipefail` 로 거절했다. 07번 주제가 다룬다.

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2.7(2.7.1 ~ 2.7.7) · 2.8.1 · 2.9.2 · 2.9.4 · 2.13 · `exec` 와 유틸리티 `sort`, 앞 판(Issue 7 · 2018)의 XCU 2장. bash 는 이 PC의 `man bash`(GNU Bash 5.2 · 2022 September 19)와 웹의 Bash Reference Manual(Edition 5.3), dash 는 이 PC의 `man dash`, `ssh -n` 은 이 PC의 `man ssh`.\
**실행 검증** — 출력은 전부 「이 판」의 셸에서 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`e2b` · `e5` · `e6b` · `e7b` · `e8b` · `e10` · `v-variants` · `v-bash` · `v2-bash`)도 같은 날 돌렸다. `e9` 는 bash 문법이라 dash 의 출력은 본문에 적은 한 줄만 확인했다.\
**판** — 셸마다 다르다고 적은 자리(`&>` · `|&` · `<<<` · `<(…)` · 리디렉션 실패의 종료 상태 · 인용 없는 파일 이름 · 특수 내장 명령의 리디렉션 오류)는 bash 5.2.21 과 dash 0.5.12 에서 본 것이다. 다른 판에서는 다시 확인한다.
