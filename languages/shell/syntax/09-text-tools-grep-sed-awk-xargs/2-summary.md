# shell/syntax/09 — 글 도구(grep · sed · awk · xargs) — 정리 (힌트)

## 이 갈래가 쓰는 세 층

04번 주제는 `A | B` 가 A 의 표준 출력을 B 의 표준 입력에 잇는 것까지를 보았고, 그 파이프에 꽂는 프로그램은 여기로 남겼다([04](../04-pipes-redirection-and-file-descriptors/2-summary.md)). 03번 · 07번 주제는 `grep` 이 "맞는 줄이 없다"를 종료 상태 1 로 답하는 것을 보았고, 02번 주제는 따옴표 없는 `*` 를 셸이 먼저 펼치는 것을 보았다([03](../03-exit-status-and-conditionals/2-summary.md) · [07](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) · [02](../02-quoting-and-expansion-order/2-summary.md)).
이 주제는 스크립트가 가장 자주 부르는 네 프로그램을 한 물음으로 묶는다 — **글을 줄 단위로 고르고 · 고치고 · 셈한 뒤, 그 결과를 다른 명령의 인자로 넘길 때 무엇이 깨지는가.** 넷은 셸의 문법이 아니라 따로 있는 프로그램이라, 같은 이름이라도 구현(GNU · BusyBox · BSD)마다 받는 옵션이 다르다.
인자를 받아 프로그램을 실행하는 커널 쪽(`execve`)은 [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) 이고, 표준에 없는 옵션을 미리 잡는 정적 검사는 10번 주제로 넘어간다([목록](../README.md)).

세 층의 뜻은 01번 주제와 같다. 이 주제에서는 「구현」 층이 셸이 아니라 도구의 구현이다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **POSIX 보장** | POSIX.1-2024(IEEE Std 1003.1-2024)가 그 유틸리티와 정규식에 정한 것 | 표준 원문 인용 |
| **구현(도구)** | GNU grep · GNU sed · mawk · GNU findutils 가 그렇게 하는 것. 표준에 없거나 표준이 열어 둔 자리다 | 그 도구의 매뉴얼 + 실행 출력 |
| **이 PC의 관찰** | 이 커널 · 이 설정에서 이번에 본 것 | 실행 출력 |

## 이 판

```text
===== 명령: bash --version | head -1 =====
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
===== 명령: dpkg -s dash | grep Version =====
Version: 0.5.12-6ubuntu5
===== 명령: grep --version | head -1 =====
grep (GNU grep) 3.11
===== 명령: sed --version | head -1 =====
sed (GNU sed) 4.9
===== 명령: awk -W version 2>&1 | head -1 =====
mawk 1.3.4 20240123
===== 명령: xargs --version | head -1 =====
xargs (GNU findutils) 4.9.0
===== 명령: lsb_release -ds ; uname -r =====
Ubuntu 24.04.5 LTS
7.0.0-44-generic
```

이 PC의 `awk` 는 mawk 이고(`/usr/bin/awk` 가 mawk 를 가리킨다) `find` 는 GNU findutils 4.9.0 이다. 다른 구현과 견줄 때만 BusyBox 1.36.1 을 썼다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 고른 줄 · 고친 글 · 종료 상태 | 달라지지 않음 | 같은 입력 · 같은 도구면 같다 |
| `getconf ARG_MAX` 의 값 · `/bin/echo` 가 실패하기 시작하는 인자 수 | **시스템과 설정에 따라 다르다** | (7)절 — 리눅스는 스택 한도의 1/4(아래로 128KiB · 위로 6MiB 까지)이고, 환경 변수의 크기도 함께 센다 |
| `xargs` 가 명령을 돌린 횟수(16 · 4) · 마지막 `total` 의 수(114) | **구현과 입력에 따라 다르다** | (7)절 — GNU xargs 의 기본 버퍼(128KiB)와 이름의 길이가 정한다 |
| `find` 가 이름을 내는 차례 · awk 의 `for (c in n)` 차례 | 다를 수 있다 | 정해져 있지 않다. 출력은 `sort` 로 차례를 고정했다 |

「이 판」 뒤의 출력은 환경 변수를 비우고(`env -i`) `PATH=/usr/bin:/bin` · `LC_ALL=C` · `HOME` · `SH` 넷만 준 채 돌렸다. 스크립트는 `w/` 라는 빈 폴더가 있는 곳에서 시작한다.

## 한눈에 — 쉽게 말하면

**`grep` 은 줄을 고르고, `sed` 는 줄을 고치고, `awk` 는 줄을 칸으로 나눠 셈한다. 셋은 표준 입력을 한 줄씩 읽어 표준 출력에 쓴다. `xargs` 는 다르다 — 읽은 것을 잘라 다른 명령의 인자 자리에 붙인다. 그 자리에는 크기의 한계가 있어서 `xargs` 는 명령을 여러 번에 나눠 돌린다.**

| 비유 | 실체 |
|---|---|
| 컨베이어에 선 세 사람 — 골라내는 사람 · 고쳐 쓰는 사람 · 장부에 적는 사람 | `grep` · `sed` · `awk` |
| 컨베이어에서 내려 상자에 담아 다른 방으로 나르는 사람 | `xargs` |
| 상자에는 크기가 있어 짐이 많으면 여러 번 나른다 | 인자의 한계와 나눠 돌리기 |

```text
 표준 입력(줄) ─▶ grep 패턴      고른 줄만                  종료 상태로도 답한다(0 있다 · 1 없다)
               ─▶ sed 명령       모든 줄(고친 것은 고친 채)   -n 이면 p 한 줄만
               ─▶ awk 프로그램   동작이 print 한 것
               ─▶ xargs 명령     "명령 인자 인자 …" 를 한 번 이상 실행한다
```

> **필터(filter)** — 표준 입력을 읽어 표준 출력에 쓰는 프로그램. 파이프의 가운데에 꽂을 수 있다.\
> 예: `sort` · `grep` · `sed` · `awk`. 파일 이름을 주면 그 파일을 읽고, 주지 않으면 표준 입력을 읽는다.

> **정규식(regular expression)** — 글의 꼴을 기호로 적은 패턴. POSIX 에는 기본(BRE)과 확장(ERE) 두 문법이 있다.\
> 예: `^[0-9]+$` 는 확장 정규식으로 "숫자만으로 된 줄"이다. 두 문법의 차이는 (2)절이 다룬다.

## 이 주제가 답하려는 질문

1. 같은 패턴이 `grep` 과 `grep -E` 에서 다르게 읽히는 까닭은 무엇이고, 어디까지가 표준인가.
2. `sed -i` 는 파일을 어떻게 고치고, 그것은 링크에 무슨 일을 하는가.
3. `xargs` 는 입력을 어떻게 자르고 왜 명령을 여러 번 돌리며, 그 때문에 깨지는 것은 무엇인가.

## 동작 방식

### (1) grep — 줄을 고르고, 골랐는지를 종료 상태로 답한다

```text
===== 소스: e1-grep.sh =====
# grep — 줄을 고르고, 골랐는지를 종료 상태로 답한다
printf '%s\n' 'GET /a 200' 'GET /b 404' 'POST /a 500 500' 'GET /c 200' > w/log
grep 200 w/log;                 echo "1 grep 200             -> $?"
grep -c 500 w/log;              echo "2 grep -c 500          -> $?"
grep -o 500 w/log | wc -l;      echo "3 grep -o 500 | wc -l"
grep -q 999 w/log;              echo "4 grep -q 999          -> $?"
grep 200 w/nofile;              echo "5 없는 파일            -> $?"
===== 명령: bash e1-grep.sh  (dash 도 같은 출력) =====
GET /a 200
GET /c 200
1 grep 200             -> 0
1
2 grep -c 500          -> 0
2
3 grep -o 500 | wc -l
4 grep -q 999          -> 1
grep: w/nofile: No such file or directory
5 없는 파일            -> 2
(exit 0)
```

- 표준: `grep` 은 "selecting lines matching one or more patterns" 한다. 패턴은 줄의 **어느 부분에든** 맞으면 된다("matches any part of the line"). `200` 은 줄 끝의 `200` 에 맞았다(1번 줄). 줄 전체가 맞아야 하게 하려면 `-x` 를 쓴다.
- **`-c` 는 맞은 횟수가 아니라 고른 줄의 수다.** 표준: "Write only a count of selected lines". `500` 이 두 번 든 줄 하나에 `-c` 는 1 을 냈다(2번 줄). 횟수를 세려면 맞은 부분만 한 줄씩 찍는 `-o` 를 `wc -l` 에 잇는다(3번 줄 — 2).
- 종료 상태는 셋이다. 표준: 0 은 "One or more lines were selected", 1 은 "No lines were selected", 1 보다 큰 수는 "An error occurred". 맞는 줄이 없을 때 1 이었고(4번 줄) 없는 파일에 GNU grep 은 2 를 냈다(5번 줄). 1 을 실패로 읽지 않는 법은 [07번 주제](../07-strict-mode-errexit-pipefail-nounset/2-summary.md)의 (7)절이다.
- `-v` 는 맞지 않는 줄을 고르고, `-l` 은 줄 대신 **맞는 줄이 든 파일의 이름**을 낸다. `-l` 의 출력이 (8)절에서 `xargs` 의 입력이 된다.
- **표준의 옵션은 `-E -F -c -l -q -i -n -s -v -x -e -f` 가 전부다**(POSIX.1-2024 `grep` 의 SYNOPSIS). `-o` · `-r` · `-w` · `-Z` · `-P` 는 표준에 없고 GNU grep 의 것이다. 폴더를 내려가며 찾는 `grep -r` 을 표준으로만 적으면 `find … -exec grep … {} +` 다(찾은 파일이 하나뿐이면 줄 앞에 파일 이름이 붙지 않는다 — `/dev/null` 을 함께 주면 붙는다).

### (2) ★ 정규식의 두 문법 — 기본(BRE)과 확장(ERE)

```text
===== 소스: e2-regex.sh =====
# 정규식의 두 문법 — 기본(BRE) · 확장(ERE) · 고정 문자열(-F)
printf '%s\n' 'aaa' 'a+b' 'color' 'colour' '1.5' '125' > w/in
show() { printf '%s -> %s\n' "$1" "$(tr '\n' ' ')"; }
grep    'a+'       w/in | show "1 grep 'a+'"
grep -E 'a+'       w/in | show "2 grep -E 'a+'"
grep    'a\+'      w/in | show "3 grep 'a\\+'"
grep -E 'colou?r'  w/in | show "4 grep -E 'colou?r'"
grep    'colou?r'  w/in | show "5 grep 'colou?r'"
grep    'a\{3\}'   w/in | show "6 grep 'a\\{3\\}'"
grep    '1.5'      w/in | show "7 grep '1.5'"
grep -F '1.5'      w/in | show "8 grep -F '1.5'"
===== 명령: bash e2-regex.sh  (dash 도 같은 출력) =====
1 grep 'a+' -> a+b 
2 grep -E 'a+' -> aaa a+b 
3 grep 'a\+' -> aaa a+b 
4 grep -E 'colou?r' -> color colour 
5 grep 'colou?r' -> 
6 grep 'a\{3\}' -> aaa 
7 grep '1.5' -> 1.5 125 
8 grep -F '1.5' -> 1.5 
(exit 0)
```

- **옵션 없는 `grep` 은 패턴을 기본 정규식(BRE)으로 읽고, `-E` 는 확장 정규식(ERE)으로 읽는다.** BRE 에서 `+` 와 `?` 는 보통 글자다. `grep 'a+'` 는 글자 `a+` 가 든 줄만 골랐고(1번 줄), `grep 'colou?r'` 는 아무것도 고르지 못했다(5번 줄). ERE 에서 `+` 는 "one or more consecutive occurrences", `?` 는 "zero or one consecutive occurrences" 다(XBD 9.4.6).
- **BRE 에서 `\+` 가 되는가는 구현에 달렸다**(3번 줄). 표준: "it is implementation-defined whether "\?", "\+", and "\|" each match the literal character '?', '+', or '|', respectively, or behave as described for the ERE special characters"(XBD 9.3.2). GNU grep 은 뒤쪽이고(매뉴얼: "instead use the backslashed versions \?, \+, \{, \|, \(, and \)") BusyBox 의 grep 도 같은 줄을 골랐다(`v-more.sh`). 어디서나 같게 하려면 `-E` 를 쓴다.
- 횟수를 적는 꼴은 두 문법에 다 있고 적는 법만 다르다. BRE 는 `a\{3\}`, ERE 는 `a{3}` 이다(6번 줄). 묶음도 BRE 는 `\( \)`, ERE 는 `( )` 다.
- **`.` 은 아무 글자 하나다.** `grep '1.5'` 는 `125` 도 골랐다(7번 줄). 글자 그대로 찾으려면 `-F`(표준: "Match using fixed strings")를 쓴다(8번 줄). 사용자가 준 글을 패턴 자리에 넣을 때는 `-F` 가 기본이다.
- `\d` 는 두 문법 어디에도 없다. 표준: BRE 에서 보통 글자 앞의 백슬래시는 위의 `\+` 처럼 따로 정한 몇을 빼고 "undefined" 다(XBD 9.3.2 — ERE 도 9.4.2 에 같은 문장이 있다). GNU grep 은 `grep '\d'` · `grep -E '\d'` 로 `a1` 을 고르지 못했고 GNU 의 `-P`(Perl 꼴)만 골랐다(`v-more.sh`). 표준의 숫자는 `[0-9]` 나 `[[:digit:]]` 다.
- **패턴은 작은따옴표로 싼다.** 따옴표가 없으면 셸이 `*` · `?` · `[ ]` 를 파일 이름으로 먼저 펼친다(02번 주제). `a1` · `a2` 가 있는 폴더에서 `grep a* in` 은 `grep a1 a2 in` 이 됐다(`v-more.sh`).

### (3) sed — 줄마다 주소를 보고 명령을 건다

```text
===== 소스: e3-sed.sh =====
# sed — 줄마다 주소를 보고 명령을 건다 (결과의 줄바꿈은 ; 로 바꿔 한 줄에 찍는다)
printf '%s\n' '# old settings' 'name=old' 'path=/usr/old/old' > w/conf
show() { printf '%s -> %s\n' "$1" "$(tr '\n' ';')"; }
sed 's/old/new/' w/conf                           | show "1 s/old/new/"
sed '/^path/s/old/new/g' w/conf                   | show "2 /^path/s/old/new/g"
sed -n '/^name/p' w/conf                          | show "3 -n '/^name/p'"
sed '/^name/p' w/conf                             | show "4 -n 없이 p"
sed -n -E 's/^([a-z]+)=(.*)$/\2 <- \1 (&)/p' w/conf | show "5 -E 와 묶음 · &"
v=/opt/new
sed "s/old/$v/" w/conf;                           echo "6 값에 / 가 있다       -> $?"
sed -n "s|/usr/old|$v|p" w/conf                   | show "7 구분자를 | 로"
===== 명령: bash e3-sed.sh  (dash 도 같은 출력) =====
1 s/old/new/ -> # new settings;name=new;path=/usr/new/old;
2 /^path/s/old/new/g -> # old settings;name=old;path=/usr/new/new;
3 -n '/^name/p' -> name=old;
4 -n 없이 p -> # old settings;name=old;name=old;path=/usr/old/old;
5 -E 와 묶음 · & -> old <- name (name=old);/usr/old/old <- path (path=/usr/old/old);
sed: -e expression #1, char 8: unknown option to `s'
6 값에 / 가 있다       -> 1
7 구분자를 | 로 -> path=/opt/new/old;
(exit 0)
```

- `sed` 는 줄을 하나씩 읽어 명령을 걸고 **모든 줄을 찍는다.** 표준: "sed cyclically shall append a line of input, less its terminating <newline> character, into the pattern space", 그리고 스크립트의 끝에서 "the pattern space shall be copied to standard output (except when -n is specified)". 그래서 `-n` 없이 `p` 를 쓰면 그 줄이 두 번 나온다(4번 줄). 고른 줄만 내려면 `-n` 과 `p` 를 함께 쓴다(3번 줄). 맞는 줄이 없어도 `sed` 는 0 으로 끝난다(`v-more.sh`) — "있는가"는 `grep -q` 로 묻는다.
- **`s/A/B/` 는 줄마다 첫 번째 것만 바꾼다**(1번 줄의 `path=/usr/new/old`). 줄 안의 전부를 바꾸려면 `g` 를 붙인다. 표준: "Globally substitute for all non-overlapping instances".
- 명령 앞의 **주소**가 그 명령을 걸 줄을 고른다. 주소가 없으면 모든 줄, `/^path/` 는 그 정규식에 맞는 줄, `1` 은 첫 줄이다(2번 줄). 주소 둘을 쉼표로 이으면 첫 주소에 맞은 줄부터 둘째 주소에 맞은 줄까지다 — `/start/,/end/p` 는 그 사이의 줄까지 찍었다(`v-more.sh`).
- `sed` 의 정규식도 기본이 BRE 이고 `-E` 가 ERE 다. `-E` 는 POSIX.1-2024 에서 들어왔다("Austin Group Defect 528 is applied, adding support for selecting the use of EREs instead of BREs"). GNU sed 의 `-r` 은 같은 뜻의 옛 이름이다(매뉴얼: "for portability use POSIX -E").
- 바꿀 글에서 `&` 는 맞은 글 전체, `\1` 은 첫 묶음이다(5번 줄). 표준: "An <ampersand> ('&') appearing in the replacement shall be replaced by the string matching the RE". 그래서 변수의 값을 바꿀 글에 넣으면 값 속의 `&` 가 글자로 남지 않는다 — `v='R&D'` 를 넣은 `s/old/$v/` 는 `RoldD` 를 냈다(`v-more.sh`).
- **값 속의 `/` 는 명령을 깨뜨린다**(6번 줄 — 종료 상태 1). 구분자는 바꿀 수 있다. 표준: "Any character other than <backslash> or <newline> can be used instead of a <slash>". 경로를 다룰 때는 `s|A|B|` 로 적는다(7번 줄).

### (4) ★ `sed -i` — 파일을 고치지 않고 새 파일로 바꿔 놓는다

```text
===== 소스: e4-sed-i.sh =====
# sed -i 는 그 파일을 고치는가 — 새 파일을 만들어 그 이름으로 바꿔 놓는다
echo old > w/f; ln w/f w/hard; ln -s f w/sym
before=$(stat -c %i w/f)
sed -i 's/old/new/' w/f
if [ "$before" = "$(stat -c %i w/f)" ]; then echo "1 inode 가 그대로다"; else echo "1 inode 가 바뀌었다"; fi
echo "2 f=$(cat w/f) · 하드 링크였던 hard=$(cat w/hard) · f 의 링크 수 $(stat -c %h w/f)"
echo old > w/f
sed -i 's/old/new/' w/sym
echo "3 심볼릭 링크에 -i 를 한 뒤: sym 은 $(stat -c %F w/sym) · sym=$(cat w/sym) · f=$(cat w/f)"
sed -i '' 's/old/new/' w/hard; echo "4 sed -i '' 's/old/new/' hard -> $?"
===== 명령: bash e4-sed-i.sh  (dash 도 같은 출력) =====
1 inode 가 바뀌었다
2 f=new · 하드 링크였던 hard=old · f 의 링크 수 1
3 심볼릭 링크에 -i 를 한 뒤: sym 은 regular file · sym=new · f=old
sed: can't read s/old/new/: No such file or directory
4 sed -i '' 's/old/new/' hard -> 2
(exit 0)
```

- **`-i` 는 표준에 없다.** POSIX.1-2024 의 SYNOPSIS 는 `sed [-En] script [file...]` 이고 `sed` 는 결과를 표준 출력에 쓴다. `sed … f > f` 로 흉내 내면 셸이 `f` 를 먼저 비운다([04번 주제](../04-pipes-redirection-and-file-descriptors/2-summary.md) (2)절).
- GNU sed 의 `-i` 는 임시 파일에 쓰고 이름을 바꾼다. 설명서: "GNU sed does this by creating a temporary file and sending output to this file rather than to the standard output" · "the temporary file is renamed to the output file’s original name". 그래서 **고친 뒤의 `f` 는 다른 파일이다** — inode 가 바뀌었다(1번 줄).
- 그 결과가 둘이다. 같은 파일을 가리키던 하드 링크는 옛 내용에 남는다(2번 줄 — `hard=old`, 링크 수 1). 심볼릭 링크에 `-i` 를 하면 링크가 보통 파일로 바뀌고 링크가 가리키던 원본은 그대로다(3번 줄). 링크를 따라가 원본을 고치게 하는 것은 GNU 의 `--follow-symlinks` 다(`v-more.sh`).
- **`-i` 뒤에 무엇이 오는가는 구현마다 다르다.** GNU 는 뒷글을 붙여 쓴다(`-i.bak` — 옛 내용이 `.bak` 파일로 남았다. `v-more.sh`). FreeBSD 의 `sed` 는 SYNOPSIS 가 `[-i extension]` 이라 뒷글을 따로 받고, 빈 글을 주면 "no backup will be saved" 다(FreeBSD sed(1)). 그 꼴(`sed -i '' 's/…/…/' f`)을 GNU sed 에 주면 빈 글이 스크립트가 되고 `s/…/…/` 이 파일 이름이 된다(4번 줄 — 종료 상태 2).
- 어디서나 도는 꼴은 `sed '…' f > f.tmp && mv f.tmp f` 다. `-i` 처럼 새 파일이 그 이름을 차지한다. 다만 권한은 이어지지 않는다 — 755 이던 파일이 GNU 의 `-i` 뒤에는 755, 이 꼴 뒤에는 새로 만든 파일의 권한 644 였다(umask 022).

### (5) awk — 줄을 필드로 나누고 패턴에 동작을 건다

```text
===== 소스: e5-awk.sh =====
# awk — 줄을 필드로 나누고 "패턴 { 동작 }" 을 건다 (결과의 줄바꿈은 ; 로 바꿔 한 줄에 찍는다)
printf '%s\n' 'alice 30 seoul' 'bob 9 busan' 'carol 41 seoul' > w/people
show() { printf '%s -> %s\n' "$1" "$(tr '\n' ';')"; }
awk '{ print $1, $NF, NF }' w/people                          | show "1 필드"
awk '$2 > 28' w/people                                        | show "2 패턴만"
awk '{ sum += $2 } END { print NR, sum, sum / NR }' w/people  | show "3 END 와 합"
awk '{ n[$3]++ } END { for (c in n) print c, n[c] }' w/people | sort | show "4 배열로 세기"
name=bob
awk "\$1 == $name" w/people                                   | show "5 프로그램에 끼운 값"
awk -v name="$name" '$1 == name' w/people                     | show "6 -v 로 건넨 값"
echo '  a   b ' | awk '{ print NF, "[" $2 "]" }'              | show "7 빈칸이 여럿(awk)"
echo '  a   b ' | cut -d' ' -f2 | sed 's/.*/[&]/'             | show "8 같은 줄에 cut -f2"
echo '10 9' | awk '{ print ($1 > $2), ("10" > "9") }'         | show "9 수인가 글인가"
===== 명령: bash e5-awk.sh  (dash 도 같은 출력) =====
1 필드 -> alice seoul 3;bob busan 3;carol seoul 3;
2 패턴만 -> alice 30 seoul;carol 41 seoul;
3 END 와 합 -> 3 80 26.6667;
4 배열로 세기 -> busan 1;seoul 2;
5 프로그램에 끼운 값 -> 
6 -v 로 건넨 값 -> bob 9 busan;
7 빈칸이 여럿(awk) -> 2 [b];
8 같은 줄에 cut -f2 -> [];
9 수인가 글인가 -> 1 0;
(exit 0)
```

- awk 프로그램은 `패턴 { 동작 }` 의 나열이다. 표준: "Either the pattern or the action (including the enclosing brace characters) can be omitted" — 패턴이 없으면 모든 줄이고, 동작이 없으면 `{ print }` 다(2번 줄). `END` 는 입력이 끝난 뒤에 한 번 도는 패턴이다(3번 줄).
- 줄은 읽을 때 필드로 나뉜다. `$1` 은 첫 필드, `$NF` 는 마지막 필드, `$0` 은 줄 전체, `NR` 은 지금까지 읽은 줄 수다(1 · 3번 줄).
- **기본 구분자는 "빈칸 한 개"가 아니라 "빈칸의 덩어리"다.** 표준: FS 가 빈칸이면 "skip leading and trailing <blank> and <newline> characters; fields shall be delimited by sets of one or more <blank> or <newline> characters". 앞뒤와 사이에 빈칸이 여럿인 줄에서 awk 의 `$2` 는 `b` 였고, 빈칸 하나하나를 구분자로 세는 `cut -d' ' -f2` 는 빈 글을 냈다(7 · 8번 줄). `-F:` 처럼 다른 글자를 주면 그 글자 하나하나가 구분자다(표준: "delimited by each single occurrence of c").
- **없던 변수는 0 이자 빈 글이다.** 표준: "An uninitialized value shall have both a numeric value of zero and a string value of the empty string". 그래서 `sum += $2` 와 `n[$3]++` 를 미리 0 으로 두지 않고 쓴다(3 · 4번 줄). 배열의 색인은 글이고, `for (c in n)` 의 차례는 "in an unspecified order" 라 `sort` 로 맞췄다.
- ★ **셸의 값은 `-v` 로 건넨다.** 값을 프로그램 글에 끼우면 그 값이 awk 의 코드로 읽힌다. `awk "\$1 == $name"` 은 `$1 == bob` 이 되고, `bob` 은 없던 변수라 빈 글이다 — 아무 줄도 맞지 않았다(5번 줄). `-v name="$name"` 은 값을 변수에 넣는다(6번 줄 — 표준: 대입은 "shall occur prior to executing the awk program"). 끼운 값에 `{ print … }` 가 들어 있으면 그것이 실행됐다(`v-more.sh`).
- **수 꼴의 필드끼리는 수로, 글 상수끼리는 글로 비교한다**(9번 줄 — `$1 > $2` 는 1, `"10" > "9"` 는 0). 표준은 입력에서 온 수 꼴의 글(numeric string)끼리는 "shall be made numerically" 하고, 한쪽이라도 수 꼴이 아니면 글로 비교하게 한다 — `10 9x` 에 `$1 > $2` 는 0 이었다. 글의 차례에서는 `1` 이 `9` 보다 앞이라 `"10"` 이 `"9"` 보다 작다.

### (6) ★ xargs — 표준 입력을 잘라 명령의 인자로 붙인다

```text
===== 소스: e6-xargs.sh =====
# xargs — 표준 입력을 잘라 명령의 인자로 붙인다 (./args 는 받은 인자를 하나씩 < > 로 싸서 한 줄에 찍는다)
cd w; touch 'a b.txt' c.txt "it's.txt"
printf '%s\n' '#!/bin/sh' 'printf "<%s>" "$@"; echo' > args; chmod +x args
printf '1 2\n3\n' | xargs ./args;                    echo "1 빈칸 · 줄바꿈으로 자른다 -> $?"
printf '%s\n' 'a b.txt' c.txt | xargs ./args;        echo "2 빈칸 든 이름            -> $?"
printf '%s\n' "it's.txt" | xargs ./args;             echo "3 따옴표 든 이름          -> $?"
find . -name '*.txt' -print0 | sort -z | xargs -0 ./args; echo "4 find -print0 | xargs -0 -> $?"
printf '%s\n' 'a b.txt' c.txt | xargs -I{} echo "<{}>";     echo "5 -I{}                    -> $?"
printf '' | xargs echo "돌았다";                            echo "6 빈 입력                 -> $?"
printf '' | xargs -r echo "돌았다";                         echo "7 빈 입력과 -r            -> $?"
printf '0\n1\n0\n' | xargs -n 1 sh -c 'exit "$1"' sh;       echo "8 세 번 가운데 한 번이 1  -> $?"
===== 명령: bash e6-xargs.sh  (dash 도 같은 출력) =====
<1><2><3>
1 빈칸 · 줄바꿈으로 자른다 -> 0
<a><b.txt><c.txt>
2 빈칸 든 이름            -> 0
xargs: unmatched single quote; by default quotes are special to xargs unless you use the -0 option
3 따옴표 든 이름          -> 1
<./a b.txt><./c.txt><./it's.txt>
4 find -print0 | xargs -0 -> 0
<a b.txt>
<c.txt>
5 -I{}                    -> 0
돌았다
6 빈 입력                 -> 0
7 빈 입력과 -r            -> 0
8 세 번 가운데 한 번이 1  -> 123
(exit 0)
```

- 표준: `xargs` 는 "construct a command line consisting of the utility and argument operands specified followed by as many arguments read in sequence from standard input as fit in length and number constraints" 한다. 파이프는 글을 **표준 입력**으로 넘기고, `rm` · `sed -i` 같은 명령은 대상을 **인자**로 받는다 — `xargs` 가 그 둘을 잇는다.
- **기본으로는 빈칸과 줄바꿈에서 자른다**(1번 줄). 표준: 인자는 "delimited by unquoted <blank> characters, unescaped <blank> characters, or <newline> characters". 그래서 `a b.txt` 는 두 인자가 됐다(2번 줄 — 종료 상태는 0 이다. 틀린 인자로 명령을 돌렸을 뿐 `xargs` 는 실패를 모른다). 따옴표와 백슬래시도 `xargs` 가 읽는다. `it's.txt` 는 닫히지 않은 따옴표라 거절됐다(3번 줄). 표준: "the quoting rules used by xargs are not the same as in the shell".
- **이름을 그대로 넘기려면 NUL 로 끊는다**(4번 줄). `-0` 은 "Use a null byte as the input argument delimiter and do not treat any other input bytes as special". 파일 이름에 들 수 없는 바이트는 NUL 과 `/` 뿐이다(XBD 3.146: "shall not contain the <NUL> or <slash> characters"). `xargs -0` 과 `find -print0` 은 POSIX.1-2024 에서 표준이 됐다("Austin Group Defect 243 is applied, adding the -r and -0 options").
- `-n 수` 는 한 번에 붙일 인자 수의 **위쪽 끝**이다 — 다섯 낱말에 `-n 2` 는 명령을 세 번 돌렸다(`v-more.sh`). `-I{}` 는 입력 한 줄을 인자 하나로 보고 줄마다 명령을 한 번 돌린다(5번 줄 — 줄 안의 빈칸에서 자르지 않았다). 다만 줄 앞의 빈칸은 버리고 따옴표와 백슬래시는 여전히 읽어서, `it's.txt` 같은 이름은 `-I{}` 로도 거절된다. 표준에서 `-I` 는 XSI 확장이다.
- ★ **입력이 비어도 명령은 한 번 돈다**(6번 줄). 표준: "shall be executed exactly once if the -r option is not specified". `-r` 을 주면 돌지 않는다(7번 줄). BusyBox 의 `xargs` 도 빈 입력에 한 번 돌렸다(`v-more.sh`).
- 돌린 명령 가운데 하나가 1 ~ 125 로 끝나면 GNU xargs 는 **123** 으로 끝난다(8번 줄 — 나머지 두 번은 그대로 돌았다). 표준은 이 경우를 "1-125" 로만 적는다. 255 로 끝나면 남은 입력을 버리고 멈췄고(124), 없는 명령은 127 이었다(`v-more.sh`).

### (7) ★ 인자의 한계 — 명령 하나에 붙는 인자에는 끝이 있다

```text
===== 소스: e7-argmax.sh =====
# 인자의 한계 — 명령 하나에 붙일 수 있는 인자에는 끝이 있다
report() { echo "$1 -> $rc · 출력 $(wc -c < w/out) 바이트 · 오류: [$(sed 's/.*: //' w/err)]"; }
echo "1 getconf ARG_MAX = $(getconf ARG_MAX) · seq 1 300000 의 출력 = $(seq 1 300000 | wc -c) 바이트"
/bin/echo $(seq 1 300000) > w/out 2> w/err; rc=$?;      report "2 /bin/echo \$(seq 1 300000)"
echo $(seq 1 300000) > w/out 2> w/err; rc=$?;           report "3 내장 echo \$(seq 1 300000)"
seq 1 300000 | xargs /bin/echo > w/out 2> w/err; rc=$?; report "4 seq 1 300000 | xargs /bin/echo"
echo "5 xargs 가 /bin/echo 를 돌린 횟수 = $(wc -l < w/out) · 건넨 인자의 합 = $(awk '{ n += NF } END { print n }' w/out)"
echo "6 xargs -n 100000 이면 $(seq 1 300000 | xargs -n 100000 /bin/echo | wc -l) 번 · -n 1000 이면 $(seq 1 300000 | xargs -n 1000 /bin/echo | wc -l) 번"
big=$(head -c 200000 /dev/zero | tr '\0' x)
/bin/echo "$big" > w/out 2> w/err; rc=$?;               report "7 20만 바이트 인자 하나"
mkdir w/many; seq 1 12000 | while read -r n; do echo x > "w/many/file-with-a-long-name-$n.txt"; done
cd w/many
echo "8 한 줄짜리 파일 $(ls | wc -l) 개 · find . -type f | sort | xargs wc -l | tail -1 = $(find . -type f | sort | xargs wc -l | tail -1 | tr -s ' ')"
echo "9 그 출력의 total 줄 수 = $(find . -type f | xargs wc -l | grep -c ' total$') · find . -type f -exec wc -l {} + 는 $(find . -type f -exec wc -l {} + | grep -c ' total$')"
echo "10 find . -type f | xargs cat | wc -l = $(find . -type f | xargs cat | wc -l)"
===== 명령: bash e7-argmax.sh  (dash 도 같은 출력) =====
1 getconf ARG_MAX = 2097152 · seq 1 300000 의 출력 = 1988895 바이트
2 /bin/echo $(seq 1 300000) -> 126 · 출력 0 바이트 · 오류: [Argument list too long]
3 내장 echo $(seq 1 300000) -> 0 · 출력 1988895 바이트 · 오류: []
4 seq 1 300000 | xargs /bin/echo -> 0 · 출력 1988895 바이트 · 오류: []
5 xargs 가 /bin/echo 를 돌린 횟수 = 16 · 건넨 인자의 합 = 300000
6 xargs -n 100000 이면 16 번 · -n 1000 이면 300 번
7 20만 바이트 인자 하나 -> 126 · 출력 0 바이트 · 오류: [Argument list too long]
8 한 줄짜리 파일 12000 개 · find . -type f | sort | xargs wc -l | tail -1 = 114 total
9 그 출력의 total 줄 수 = 4 · find . -type f -exec wc -l {} + 는 4
10 find . -type f | xargs cat | wc -l = 12000
(exit 0)
```

- **한계는 프로그램을 실행하는 자리(exec)에 있다.** 표준의 `ARG_MAX` 는 "Maximum length of argument to the exec functions including environment data" 이고, 넘으면 exec 가 `E2BIG` 로 실패한다. 셸은 그것을 `Argument list too long` 으로 찍고 126 을 남겼다(2번 줄). 표준이 보장하는 최소는 4096 바이트(`_POSIX_ARG_MAX`)다.
- 내장 명령은 exec 를 거치지 않아 한계가 없다(3번 줄 — 01번 주제의 내장 명령). `for x in $(seq 1 300000)` 도 30만 번을 다 돌았다(`v-more.sh`). `*` 가 수십만 개로 펼쳐져도 그 줄이 외부 명령을 부를 때만 실패한다.
- 이 PC의 2097152 는 리눅스가 스택 한도에서 셈한 값이다. execve(2): "the total size is limited to 1/4 of the allowed stack size"(`ulimit -s` 가 8192KB 였다). 1/4 은 늘 맞지는 않는다 — 스택 한도가 커도 6MiB("3/4 of the value of the kernel constant _STK_LIM")에서 멈추고 작아도 128KiB(32쪽)는 남긴다. 글자의 합(1988895)이 그보다 작은데 실패한 것은 리눅스가 **인자마다의 포인터도 세기** 때문이다(커널 `fs/exec.c` 의 주석: "We must account for the size of all the argv and envp pointers"). 표준도 이것을 구현에 맡긴다("implementation-defined whether null terminators, pointers, and/or any alignment bytes are included").
- **`xargs` 는 한계 안에 들도록 명령을 나눠 돌린다**(4 ~ 6번 줄 — 16번, 빠진 인자는 없다). 표준은 `ARG_MAX` 에서 2048 을 뺀 값을 넘지 않게 하고, GNU xargs 는 기본을 더 작게 잡는다(매뉴얼: "If this value is more than 128KiB, 128Kib is used as the default value"). `-n 100000` 을 줘도 16번이었다 — `-n` 은 위쪽 끝이고 크기가 먼저 찼다.
- ★ **나눠 돈다는 것이 답을 바꾸는 명령이 있다.** 한 줄짜리 파일 12000개의 줄 수를 `xargs wc -l` 로 세면 `total` 이 네 번 찍히고 마지막 것은 114 였다(8 · 9번 줄). `find -exec … {} +` 도 이름을 "aggregated into sets" 로 모아 묶음마다 한 번 돌리므로 같았다. 전부를 한 번에 받아야 하는 셈은 인자가 아니라 표준 입력으로 받게 한다 — `xargs cat | wc -l` 은 12000 이었다(10번 줄).
- 인자 **하나**에도 한계가 있다. execve(2): "the limit per string is 32 pages (the kernel constant MAX_ARG_STRLEN)". 131071 바이트의 인자는 되고 131072 바이트는 실패했다(`v-more.sh`). 20만 바이트의 값 하나는 `xargs` 로도 나눌 수 없다(7번 줄). 자라는 데이터를 인자로 넘기다 난 사고는 [`issue/shell/argument-size-limit`](../../../../issue/shell/argument-size-limit/2-summary.md) 카드다.

### (8) 고르고 · 넘기고 · 고친다 — `grep -l | xargs sed -i`

```text
===== 소스: e8-pipeline.sh =====
# 고르고 → 넘기고 → 고친다 — grep -l | xargs sed -i
mkdir w/src; cd w
for f in a.txt 'my notes.txt' z.txt; do echo 'call oldapi()' > "src/$f"; done; echo 'nothing' > src/n.txt
left() { grep -c oldapi src/*.txt | tr '\n' ' '; }
grep -l oldapi src/*.txt | xargs sed -i 's/oldapi/newapi/';     echo "1 grep -l | xargs sed -i     -> $?"
echo "  남은 oldapi: $(left)"
grep -lZ oldapi src/*.txt | xargs -0 sed -i 's/oldapi/newapi/'; echo "2 grep -lZ | xargs -0 sed -i -> $?"
echo "  남은 oldapi: $(left)"
grep -l oldapi src/*.txt | xargs sed -i 's/oldapi/newapi/';     echo "3 맞는 파일이 없을 때        -> $?"
grep -l oldapi src/*.txt | xargs -r sed -i 's/oldapi/newapi/';  echo "4 같은 줄에 -r               -> $?"
===== 명령: bash e8-pipeline.sh  (dash 도 같은 출력) =====
sed: can't read src/my: No such file or directory
sed: can't read notes.txt: No such file or directory
1 grep -l | xargs sed -i     -> 123
  남은 oldapi: src/a.txt:0 src/my notes.txt:1 src/n.txt:0 src/z.txt:0 
2 grep -lZ | xargs -0 sed -i -> 0
  남은 oldapi: src/a.txt:0 src/my notes.txt:0 src/n.txt:0 src/z.txt:0 
sed: no input files
3 맞는 파일이 없을 때        -> 123
4 같은 줄에 -r               -> 0
(exit 0)
```

- **1 — 반만 고쳐졌다.** `my notes.txt` 가 두 인자로 잘려 `sed` 가 두 이름을 읽지 못했다. `a.txt` 와 `z.txt` 는 고쳐졌고 `my notes.txt` 에만 `oldapi` 가 남았다. 종료 상태 123 을 보지 않으면 끝난 줄로 안다.
- **2 — 이름을 NUL 로 끊으면 전부 고쳐진다.** `grep -Z` 는 GNU 의 옵션이다(매뉴얼: "Output a zero byte (the ASCII NUL character) instead of the character that normally follows a file name").
- **3 — 고를 것이 없는 날에 실패한다.** 입력이 비어도 `xargs` 는 `sed -i` 를 인자 없이 한 번 돌리고((6)절), `sed` 는 `no input files` 로 끝났다. `-r` 을 주면 0 이다(4번 줄). 빈 입력에 `xargs wc -l` 은 `0` 을 찍었다(`v-more.sh`) — 오류가 아니라 그럴듯한 답이 나오는 쪽이 더 위험하다.
- 고르고 넘기는 자리를 표준으로만 적으면 `find … -exec sed … {} +` 로 `find` 가 직접 모아 돌린다(`sed -i` 는 여전히 GNU 의 것이다). `xargs` 의 APPLICATION USAGE: "in most cases it is preferable just to have find do the argument aggregation itself by using -exec with a '+' terminator". 이름이 표준 입력을 거치지 않으므로 자를 일이 없다. `find … -exec grep -l … {} +` 는 빈칸 든 이름을 그대로 냈고, 찾은 것이 없을 때는 명령을 돌리지 않았다(`v-more.sh`).

## 문법 — 형태와 규칙

| 형태 | 뜻 | 층 |
|---|---|---|
| `grep 패턴` · `grep -E` · `grep -F` | BRE · ERE · 글자 그대로 고른다 | POSIX |
| `grep -c` · `-l` · `-q` · `-v` · `-n` · `-x` | 줄 수 · 파일 이름 · 출력 없이 · 뒤집어 · 줄 번호 · 줄 전체 | POSIX |
| `grep -o` · `-r` · `-w` · `-Z` · `-P` | 맞은 부분만 · 폴더 아래 · 낱말로 · NUL 로 끊어 · Perl 꼴 | 구현(GNU) |
| `sed 's/A/B/g'` · `sed -n '/A/p'` · `sed '/A/d'` · `sed -E` | 바꾼다 · 고른 줄만 찍는다 · 지운다 · 정규식을 ERE 로 읽는다 | POSIX(`-E` 는 2024 부터) |
| `sed -i` · `sed -i.bak` | 결과로 파일을 바꿔 놓는다 | 구현(GNU — FreeBSD 는 `-i ''`) |
| `awk '패턴 { 동작 }'` · `-F 구분자` · `-v 이름=값` | 필드로 나눠 셈한다 | POSIX |
| `xargs 명령` · `-n 수` · `-0` · `-r` | 입력을 인자로 붙여 돌린다 | POSIX(`-0` · `-r` 은 2024 부터) |
| `xargs -I{}` · `xargs -P 수` | 한 줄을 인자 하나로 줄마다 한 번 · 동시에 여럿 | `-I` 는 POSIX 의 XSI 확장 · `-P` 는 구현(GNU) |
| `find … -exec 명령 {} +` · `-print0` | 찾은 이름을 모아 돌린다 · NUL 로 끊어 찍는다 | POSIX(`-print0` 은 2024 부터) |

## 어디서 틀리나

### 1. ★ `find … | xargs rm` — 이름을 빈칸에서 자른다

- 빈칸 든 이름은 두 인자가 되고 따옴표 든 이름은 거절된다((6)절). 고친 것과 못 고친 것이 섞인 채 끝난다((8)절).
- `find … -exec rm {} +` 로 적거나 `-print0 | xargs -0` 로 잇는다.

### 2. ★ `xargs` 로 넘긴 명령의 출력을 "한 번 돈 결과"로 읽는다

- 인자가 많으면 명령은 여러 번 돈다. `wc -l` 의 `total` 처럼 전부를 한 번에 받아야 하는 명령은 묶음마다 답을 낸다((7)절).
- 그런 셈은 `xargs cat | 명령` 처럼 표준 입력으로 받게 한다.

### 3. ★ `sed -i` 를 링크가 걸린 파일에 쓴다

- `-i` 는 새 파일로 바꿔 놓는다. 하드 링크는 옛 내용에 남고 심볼릭 링크는 보통 파일이 된다((4)절).
- 링크가 걸린 설정 파일은 `--follow-symlinks`(GNU)를 쓰거나 원본의 경로를 직접 준다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| `grep` · `sed` 는 기본이 BRE 이고 `-E` 가 ERE 다 · awk 의 기본 구분자는 빈칸의 덩어리다 | **POSIX 보장** | `grep` · `sed` · `awk` |
| BRE 의 `\+` · `\?` · `\|` 가 ERE 의 뜻으로 읽힌다 | **구현** — 표준은 "implementation-defined". GNU grep 3.11 · BusyBox 1.36 은 그렇게 읽었다 | XBD 9.3.2 · (2)절 실측 |
| `sed -i` 가 있다 · 임시 파일을 만들어 이름을 바꾼다 | **구현(GNU sed 4.9)** — POSIX 에 없다. BusyBox 의 `sed -i` 도 하드 링크를 옛 내용에 남겼다 | GNU sed 설명서 · (4)절 실측 |
| `xargs` 는 빈칸 · 줄바꿈에서 자르고 따옴표를 읽는다 · 빈 입력에 한 번 돈다 | **POSIX 보장** | `xargs` |
| 명령이 1 ~ 125 로 끝나면 `xargs` 가 123 이다 · 기본 버퍼가 128KiB 다 | **구현(GNU findutils 4.9.0)** — 표준은 "1-125" 로만 적는다 | xargs(1) · (6) · (7)절 실측 |
| 인자와 환경의 합이 `ARG_MAX` 를 넘으면 exec 가 실패한다 | **POSIX 보장** | `<limits.h>` · `exec` |
| `ARG_MAX` 가 스택 한도의 1/4(128KiB ~ 6MiB 안에서)이다 · 포인터도 센다 · 인자 하나는 32쪽(131072바이트)까지다 | **구현(리눅스)** | execve(2) · `fs/exec.c` · (7)절 실측 |
| 12000개의 이름에 `xargs` 와 `find -exec +` 가 명령을 4번 돌렸다 | **이 PC의 관찰** | (7)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 사용자가 준 글을 찾는다 | `grep -F -- "$글"` | `.` · `*` 가 기호로 읽히지 않는다 |
| 찾은 파일마다 명령을 돌린다 | `find … -exec 명령 {} +` | 이름을 자르지 않고, 없으면 돌지 않는다 |
| 파이프로 받은 이름을 명령에 넘긴다 | `… -print0 \| xargs -0 -r 명령` | NUL 로 끊고 빈 입력을 거른다 |
| 크기가 자라는 값을 명령에 넘긴다 | 인자가 아니라 파일 · 표준 입력 | 인자 하나의 한계는 나눌 수 없다 |

## 핵심 문장

- `grep` 은 기본 정규식(BRE)으로 읽는다. `+ ? | ( ) { }` 를 기호로 쓰려면 `-E`, 글자 그대로 찾으려면 `-F` 다. `-c` 는 줄의 수다.
- `sed` 는 모든 줄을 찍고 `s` 는 줄마다 첫 번째만 바꾼다. 고른 줄만 내려면 `-n` 과 `p`, 전부 바꾸려면 `g` 다.
- `sed -i` 는 표준에 없고, 파일을 고치는 것이 아니라 **새 파일로 바꿔 놓는다.** 링크가 끊긴다.
- awk 의 기본 구분자는 빈칸의 덩어리이고, 셸의 값은 프로그램에 끼우지 않고 `-v` 로 건넨다.
- `xargs` 는 입력을 **빈칸과 줄바꿈에서 자르고 따옴표를 읽는다.** 이름은 `-0` 으로 넘기고, 빈 입력은 `-r` 로 거른다.
- 인자의 한계는 exec 에 있다. `xargs` 는 그 안에 들도록 명령을 **여러 번** 돌리므로, 전부를 한 번에 받아야 하는 셈은 표준 입력으로 받게 한다.

## 관련 자료

- [`../README.md`](../README.md) — 셸 문법 주제 목록(이 주제는 09번)
- [`../02-quoting-and-expansion-order`](../02-quoting-and-expansion-order/2-summary.md) · [`../04-pipes-redirection-and-file-descriptors`](../04-pipes-redirection-and-file-descriptors/2-summary.md) · [`../07-strict-mode-errexit-pipefail-nounset`](../07-strict-mode-errexit-pipefail-nounset/2-summary.md) — 따옴표 없는 패턴이 펼쳐지는 까닭 · 파이프와 `f > f` · `grep` 의 1 을 받는 법
- [`cs/os/05-fork-exec-wait`](../../../../cs/os/05-fork-exec-wait/2-summary.md) · [`issue/shell/argument-size-limit`](../../../../issue/shell/argument-size-limit/2-summary.md) — 인자를 받아 프로그램을 실행하는 커널 쪽(exec) · 자라는 데이터를 인자 하나로 넘기다 난 사고와 고친 꼴
- POSIX.1-2024 XCU [`grep`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/grep.html) · [`sed`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sed.html) · [`awk`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/awk.html) · [`xargs`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/xargs.html) · [`find`](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/find.html)
- POSIX.1-2024 XBD [9장 Regular Expressions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap09.html) · [3.146 Filename](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) · [`<limits.h>`](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/limits.h.html), XSH [`exec`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/exec.html)
- POSIX.1-2017(Issue 7 · 2018 Edition) [`xargs`](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/xargs.html) · [`sed`](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/sed.html) · [`find`](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/find.html) — `-0` · `-r` · `-E` · `-print0` 이 없던 앞 판
- [GNU sed 설명서](https://www.gnu.org/software/sed/manual/sed.html)의 `-i`(웹의 판은 4.10 이다) · [GNU grep 설명서](https://www.gnu.org/software/grep/manual/grep.html)(웹의 판은 3.12 다) · [FreeBSD sed(1)](https://man.freebsd.org/cgi/man.cgi?query=sed&sektion=1) — `-i extension`
- 이 PC의 `man grep`(3.11) · `man sed`(4.9) · `man xargs`(findutils 4.9.0) · `man 2 execve`, 리눅스 커널 v7.0 의 [`fs/exec.c`](https://github.com/torvalds/linux/blob/v7.0/fs/exec.c) — `bprm_stack_limits()` 의 주석

## 용어 풀이

- **기본 정규식(BRE) · 확장 정규식(ERE)** — POSIX 의 두 정규식 문법. `+ ? | ( ) { }` 가 BRE 에서는 보통 글자이고 ERE 에서는 기호다.
- **패턴 공간(pattern space)** — `sed` 가 지금 읽은 줄을 올려 두고 명령을 거는 자리.
- **주소(address)** — `sed` 명령 앞에 적어 그 명령을 걸 줄을 고르는 것. 줄 번호이거나 `/정규식/` 이다.

## 더 들어가면

- `-v` 로 건넨 값도 그대로는 아니다. 표준은 그 값을 awk 의 문자열 상수처럼 읽게 해서 백슬래시 꼴이 풀린다 — `-v s='a\tb'` 는 탭이 됐다. 값을 글자 그대로 받으려면 환경 변수로 넘겨 `ENVIRON["s"]` 로 읽는다(표준: "all environment variables shall be visible via the awk variable ENVIRON"). 그렇게 넘긴 값은 `a\tb` 그대로였다(`v-more.sh`).
- 로캘이 "글자 하나"를 바꾼다. `echo 한 | grep -c '^.$'` 는 `LC_ALL=C` 에서 0, `LC_ALL=C.UTF-8` 에서 1 이었다(`v-more.sh`) — C 로캘에서 `한` 은 세 바이트다. 범위도 로캘을 탄다. 표준은 POSIX 로캘 밖의 `[a-z]` 같은 범위를 "unspecified behavior" 로 둔다(XBD 9.3.5).
- GNU xargs 의 `-P 수` 는 명령을 동시에 여럿 돌린다. `sleep 1` 셋이 차례로는 3초, `-P 3` 으로는 1초였다(`v-more.sh`). 표준에는 없고, 매뉴얼은 동시에 도는 명령이 출력을 섞을 수 있음을 적는다("it is up to the called processes to properly manage parallel access to shared resources").

## 실행 환경

**기준 소스** — POSIX.1-2024(The Open Group Base Specifications Issue 8)의 XCU `grep` · `sed` · `awk` · `xargs` · `find`, XBD 9장 · 3.146 · `<limits.h>`, XSH `exec`. 앞 판은 POSIX.1-2017(Issue 7 · 2018 Edition)의 `xargs` · `sed` · `find`. 구현은 이 PC의 `man grep`(GNU grep 3.11) · `man sed`(GNU sed 4.9) · `man xargs`(GNU findutils 4.9.0) · `man 2 execve` 와 웹의 GNU sed 설명서(4.10) · GNU grep 설명서(3.12) · FreeBSD sed(1)(15.2), 리눅스 커널 v7.0 의 `fs/exec.c`.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트 이름만 적은 실험(`v-more`)도 같은 날 돌렸다. 스크립트는 bash 와 dash 로 돌려 출력이 같음을 보았다.\
**판** — 구현마다 다르다고 적은 자리는 위의 판에서 본 것이다. awk 는 mawk 1.3.4 로만 돌렸고(매뉴얼은 인용하지 않았다) gawk · BSD 의 `sed` 와 `xargs` · macOS 는 돌리지 않았으며, FreeBSD 의 `sed -i` 는 매뉴얼만 읽었다. BusyBox 1.36.1 은 `v-more.sh` 에 적은 여섯 가지만 돌렸다.
