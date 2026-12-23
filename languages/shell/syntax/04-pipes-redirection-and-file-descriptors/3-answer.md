# shell/syntax/04 — 파이프 · 리디렉션 · 파일 기술자 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `인자 2 개: a b` — 리디렉션은 인자에서 빠지고, 번호는 연산자에 붙어야 번호다

**출력**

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

**왜 그런가**

- `out.txt` 에는 `인자 2 개: a b` 가 들어간다. 셸이 `> out.txt` 를 떼어 낸 뒤 명령을 실행하므로 `args` 가 받는 인자는 `a` 와 `b` 뿐이다. 리디렉션이 가운데 있어도, 맨 앞에 있어도 같다.
- `echo hello 2> two.txt` 뒤의 `two.txt` 는 **빈 파일**이다. `2>` 는 2번(표준 오류)을 돌리는데 `echo` 는 2번에 쓴 것이 없다. `hello` 는 1번으로 화면에 나왔다.
- `echo hello 2 > two.txt` 뒤에는 `hello 2` 가 들어 있다. 번호와 연산자 사이에 빈칸이 있으면 `2` 는 번호가 아니라 보통의 인자이고, `>` 는 번호가 없으므로 1번을 돌린다.
- 표준이 번호를 연산자 바로 앞에 빈칸 없이 붙이라고 정했기 때문이다.

### 2. `made.txt` 가 생겨 있고 `f.txt` 는 비워진다 — 파일은 명령보다 먼저 열린다

**출력**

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

**왜 그런가**

- 폴더에는 빈 `made.txt` 가 있다. 셸은 명령을 실행하기 **전에** 리디렉션을 처리한다. 파일을 만든 뒤에 명령을 찾았고, 못 찾아서 127 로 끝났다.
- `sort f.txt > f.txt` 뒤의 `f.txt` 는 크기 0 이다. `>` 는 이미 있는 파일을 비우고 연다. 셸이 파일을 먼저 비웠고, 그 뒤에 실행된 `sort` 가 읽은 것은 빈 파일이다.
- 고치는 법은 읽는 파일과 쓰는 파일을 나누는 것이다 — `sort f.txt > f.tmp && mv f.tmp f.txt`. `sort` 라면 `sort -o f.txt f.txt` 도 된다. `-o` 는 셸이 아니라 `sort` 가 스스로 여는 파일이라 다 읽은 뒤에 쓴다.

### 3. `a.txt` 에 두 줄, `b.txt` 에 한 줄 — `2>&1` 은 그때 1번이 가리키던 곳을 베낀다

**출력**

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

**왜 그런가**

- `both > a.txt 2>&1` — `a.txt` 에 두 줄이 다 있고 화면에는 아무것도 없다.
- `both 2>&1 > b.txt` — `b.txt` 에는 `표준 출력` 만 있고 `표준 오류` 는 화면에 나온다.
- 리디렉션은 **왼쪽부터 하나씩** 처리된다. 그리고 `2>&1` 은 "2번을 1번에 묶어 둔다"가 아니라 "2번을 **지금 1번이 가리키는 곳**의 복사로 만든다"다.
- 첫 줄은 1번을 먼저 `a.txt` 로 돌렸으므로 2번이 베낀 것이 `a.txt` 다.
- 둘째 줄은 2번이 먼저 베꼈다. 그때 1번은 화면이었으므로 2번은 화면이 됐다. 뒤에 1번을 `b.txt` 로 돌려도 2번은 따라가지 않는다.

### 4. `BBB` · `AAAAAA` · `CC` — 두 번 열면 위치를 따로 가져 서로 덮는다

**출력**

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

**왜 그런가**

- `two.txt` 에는 `BBB` · `AAAAAA` · `CC` 세 줄이 남는다. `A` 열 개 가운데 앞의 넷이 사라졌다.
- `> two.txt 2> two.txt` 는 같은 파일을 **두 번** 연다. 1번과 2번이 "어디까지 썼나"를 따로 가진다. 1번이 `AAAAAAAAAA` 와 줄바꿈을 쓴 뒤, 2번은 자기 위치인 맨 앞에 `BBB` 와 줄바꿈 네 바이트를 덮어 썼다. `CC` 는 1번의 위치(11바이트 뒤)에 이어졌다.
- `> one.txt 2>&1` 은 파일을 **한 번** 열고 2번이 그것을 베낀다. 복사한 번호는 위치를 함께 쓰므로 쓴 차례대로 이어진다.
- dash 에서 `both &> all.txt` 는 `both &`(뒤에서 실행)와 `> all.txt`(명령 없는 리디렉션) 둘로 읽힌다. 두 줄은 화면에 나오고 `all.txt` 는 빈 파일이 된다. 오류 문구가 없다. `&>` 는 bash 의 줄임이고 표준에는 없다.

```text
===== 소스: e5-amp.sh =====
# &> 는 bash 의 줄임이다
cd w
both() { echo "표준 출력"; echo "표준 오류" >&2; }
both &> all.txt
wait
echo "--- all.txt 의 줄 수: $(wc -l < all.txt)"
cat all.txt
===== 명령: bash e5-amp.sh =====
--- all.txt 의 줄 수: 2
표준 출력
표준 오류
(exit 0)
===== 명령: dash e5-amp.sh =====
표준 출력
표준 오류
--- all.txt 의 줄 수: 0
(exit 0)
```

### 5. 출력만 · 둘 다 · 오류만 — 파이프가 리디렉션보다 먼저 놓인다. `n` 은 0

**출력**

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

**왜 그런가**

- `both | sed` — `sed` 는 `표준 출력` 만 받는다. 파이프는 1번만 잇는다. `표준 오류` 는 `sed> ` 없이 화면에 나왔다.
- `both 2>&1 | sed` — 둘 다 받는다. 셸은 **파이프를 먼저 놓고** 그 뒤에 그 명령의 리디렉션을 왼쪽부터 처리한다. `2>&1` 이 처리될 때 1번은 이미 파이프이므로 2번도 파이프가 된다. `|` 는 리디렉션의 차례에 끼지 않는다.
- `both 2>&1 > only.txt | sed` — `표준 오류` 만 받는다. 2번이 파이프를 베낀 뒤에 1번이 `only.txt` 로 떠났다.
- `n` 은 **0** 이다. 파이프라인의 명령은 저마다 서브셸에서 돌고, 서브셸에서 바꾼 변수는 바깥에 남지 않는다. 같은 반복문을 `done < in.txt` 로 받으면 지금의 셸에서 돌아 2 가 남는다.

### 6. `hello world` 와 `hello $name` — 끝 낱말을 인용하면 안의 줄은 확장되지 않는다

**출력**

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

**왜 그런가**

- `<<EOF` 아래의 `hello $name` 은 `hello world` 로 나온다. 낱말을 인용하지 않은 here-document 의 줄은 매개변수 확장 · 명령 치환 · 산술 확장을 거친다.
- `<<'EOF'` 아래에서는 `hello $name` 이 글자 그대로 나온다. 낱말의 어느 부분이든 인용하면 안의 줄은 확장되지 않는다.
- 첫째의 본문에서 `"$name"` 은 `"world"` 가 된다. here-document 안에서 큰따옴표는 특별한 글자가 아니라서 그대로 남는다. `\$name` 은 `$name` 이 된다 — 백슬래시는 큰따옴표 안에서처럼 `$` 를 글자로 만든다.
- `<<-` 는 줄 앞의 **탭**을 지운다(끝 낱말의 줄도). 빈칸은 지우지 않는다. `if` 안에서 들여 쓴 문서의 줄이 탭 없이 나왔다.

### 7. `x 1` · `x 1` 과 `x 1` · `y 2` — 한 번 연 통로는 읽은 자리를 기억한다. 파일은 한 번 열린다

**출력**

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

**왜 그런가**

- `read -r a < in.txt; read -r b < in.txt` — 둘 다 `x 1` 이다. 명령마다 달린 `<` 가 파일을 새로 열고, 새로 연 파일은 맨 앞부터 읽힌다.
- `exec 3< in.txt` 뒤의 두 `read … <&3` — `x 1` 과 `y 2` 다. `exec` 에 명령 없이 리디렉션만 주면 지금의 셸에 걸려 3번이 열린 채 남는다. 두 `read` 가 **같은 3번**을 베껴 읽으므로 둘째는 첫째가 읽고 난 자리에서 이어 읽는다.
- `{ …; } > group.txt 2>&1` 은 파일을 **한 번** 연다. 복합 명령의 리디렉션은 안의 모든 명령에 걸린다. 세 명령의 글이 차례로 이어졌고, `ls` 의 오류도 2번이 같은 파일을 베껴서 사이에 들어갔다.

### 8. `/dev/fd/63` — 리디렉션이 아니라 파일 이름으로 바뀌는 확장이다

**출력**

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
===== 명령: bash e9-procsub.sh =====
/dev/fd/63
2c2
< b
---
> c
diff -> 1
프로세스 치환에서 받은 while 뒤 n=2
(exit 0)
===== 명령: dash e9-procsub.sh =====
e9-procsub.sh: 3: Syntax error: "(" unexpected
(exit 2)
```

**왜 그런가**

- `echo <(true)` 는 `/dev/fd/63` 을 찍는다(번호는 이 PC에서 본 것이다). `echo` 가 인자로 받은 것이 그 글자다.
- 즉 `<(…)` 는 통로를 돌리는 리디렉션이 아니라 **낱말이 파일 이름으로 바뀌는 확장**이다. 안의 명령은 뒤에서 돌고, 그 이름을 읽으면 명령의 출력이 나온다. 그래서 `diff` 처럼 파일 이름을 받는 명령에 명령의 출력을 줄 수 있다.
- `done < <(printf …)` 에서 앞의 `<` 는 보통의 리디렉션이고 뒤의 `<(…)` 가 파일 이름이다. `while` 은 파이프라인의 한 칸이 아니라 리디렉션이 달린 복합 명령이므로 **지금의 셸에서** 돈다. 그래서 `n` 이 2 로 남는다. 5번의 파이프 꼴에서는 `while` 이 서브셸에서 돌았다.
- dash 에서는 문법 오류로 스크립트가 2 로 끝난다. 프로세스 치환은 bash 의 문법이고 표준에 없다.

### 9. ① 보장 ② 보장 ③ 구현 ④ 구현 ⑤ 관찰

**왜 그런가**

- ① **POSIX 보장** — XCU 2.7 "the order of evaluation is from beginning to end".
- ② **POSIX 보장** — XCU 2.9.2 가 파이프라인이 표준 입력 · 표준 출력을 정하는 것이 그 명령의 리디렉션보다 먼저라고 적는다.
- ③ **구현(bash)** — `&>` 는 bash 매뉴얼의 문법이다. 표준의 리디렉션에는 없고 이 PC의 dash 는 `&` 와 `>` 로 나눠 읽었다.
- ④ **구현(bash)** — 표준은 리디렉션이 실패한다고 정하지만 그 수를 하나로 정하지 않는다(명령 이름 없는 명령에 "greater than zero", `exec` 에 1 ~ 125 까지만 적는다). 같은 줄에 bash 는 1, dash 는 2 를 냈다.
- ⑤ **이 PC의 관찰** — bash 매뉴얼은 "파일 이름으로 보인다"까지만 적는다. `/dev/fd/63` 은 이 PC에서 본 이름이다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 인자와 번호(`e1-fd.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 출력 | 1 |
| 여는 꼴(`e2-open.sh`) | 〃 | 오류 문구만 dash 가 다름 | 2 |
| 못 여는 리디렉션 · `set -C` · 인용 없는 이름(`e2b-fail.sh`) | 〃 | 종료 상태 bash 1 · dash 2. `> $f` 는 bash 만 오류 | 9 · 정리 글 (2)절 · 「더 들어가면」 |
| `2>&1` 의 차례(`e3-order.sh`) | 〃 | 셋 다 같은 출력 | 3 |
| 두 번 열기(`e4-share.sh` · `e4b-append.sh`) | 〃 | 셋 다 같은 출력 | 4 |
| `&>`(`e5-amp.sh`) | `bash` · `dash` · `bash --posix` | dash 만 화면에 두 줄 · 빈 파일 | 4 |
| 파이프(`e6-pipe.sh`) | 〃 | 셋 다 같은 출력(여덟 번 되풀이해도 같았다) | 5 |
| `\|&` · `PIPESTATUS` · `lastpipe`(`e6b-pipe-bash.sh`) | `bash` · `dash` | dash 는 문법 오류(2) | 정리 글 (5)절 |
| here-document(`e7-heredoc.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 출력 | 6 |
| here-string(`e7b-herestring.sh`) | `bash` · `dash` | dash 는 문법 오류(2) | 정리 글 (6)절 |
| 복합 명령 · `exec`(`e8-exec.sh` · `e8b-exec-log.sh`) | `bash` · `dash` · `bash --posix` | 닫은 번호에 쓴 종료 상태만 dash 가 2 | 7 |
| 프로세스 치환(`e9-procsub.sh` · `v2-bash.sh`) | `bash` · `dash` · `bash --posix` | dash 는 문법 오류(2) | 8 |
| `2>1` · 표준 입력을 먹는 반복문(`e10-misc.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 출력 | 정리 글 (3)절 · 「어디서 틀리나」 3 |
| 맞바꾸기 · 특수 내장 명령의 리디렉션 오류(`v-variants.sh`) | 〃 | `: > 못 여는 파일` 에서 dash · `bash --posix` 만 끝남 | 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| `&>` · `\|&` · `<<<` · `<(…)` 를 읽는가 | **셸**(bash 는 읽음 · dash 는 문법 오류이거나 다른 뜻) |
| 리디렉션이 실패한 명령의 종료 상태 | **셸**(bash 1 · dash 2) |
| 인용 없는 `> $f` | **셸과 모드**(bash 기본 모드만 오류) |
| 파이프 뒤 명령이 서브셸인가 | **셸과 옵션**(bash 의 `lastpipe`) |
| `/dev/fd/63` 의 번호 | **셸과 그때 열린 번호** |
| 오류 문구 | **셸과 로캘** |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다.\
★ **근거로 읽을 항목** — 파일에 남은 글 · 화면에 나온 줄이 어느 통로의 것인가 · 종료 상태의 수. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다) · `/dev/fd/` 뒤의 번호.
