# shell/syntax/09 — 글 도구(grep · sed · awk · xargs) — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `200` 이 든 두 줄을 고른다 — `-c` 는 줄의 수라 1 이고, 종료 상태는 "골랐다 0 · 없다 1 · 오류는 1 보다 큰 수"다

**출력**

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

**왜 그런가**

- `grep 200` 은 `GET /a 200` 과 `GET /c 200` 을 고른다. 패턴은 줄의 어느 부분에든 맞으면 된다. 줄 전체가 맞아야 하게 하려면 `-x` 를 쓴다.
- `grep -c 500` 은 1 을 찍는다. `-c` 는 맞은 횟수가 아니라 **고른 줄의 수**다. `500` 이 두 번 든 줄도 한 줄이다.
- 횟수를 세려면 `grep -o 500 | wc -l` 로 적는다. `-o` 가 맞은 부분을 한 줄에 하나씩 찍으므로 줄 수가 횟수가 된다(2).
- `grep -q 999` 의 종료 상태는 1 이고, 없는 파일을 준 `grep` 은 2 다.
- 표준은 0 을 "고른 줄이 있다", 1 을 "고른 줄이 없다", 1 보다 큰 수를 "오류"로 나눈다. 1 은 실패가 아니라 답이다.
- `-o` 와 `-r` 은 표준에 없는 GNU grep 의 옵션이다(「구현」 층). 표준의 옵션은 `-E -F -c -l -q -i -n -s -v -x -e -f` 다.
- `grep -r 패턴 폴더` 를 표준으로만 적으면 `find 폴더 -type f -exec grep 패턴 {} +` 꼴이다(찾은 파일이 하나뿐이면 줄 앞에 파일 이름이 붙지 않는다).

### 2. BRE 에서 `+` 와 `?` 는 보통 글자다 — `-E` 를 줘야 기호가 되고, `\+` 는 구현에 달렸다

**출력**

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

**왜 그런가**

- `grep 'a+'` 는 `a+b` 한 줄을, `grep -E 'a+'` 는 `aaa` 와 `a+b` 를 고른다.
- 옵션 없는 `grep` 은 패턴을 기본 정규식(BRE)으로 읽는다. BRE 에서 `+` 는 보통 글자라 "a 다음에 + 가 온다"를 찾는다. `-E` 는 확장 정규식(ERE)으로 읽고, 거기서 `+` 는 "앞의 것이 한 번 이상"이다.
- `grep 'colou?r'` 도 같은 까닭이다. BRE 에서 `?` 는 보통 글자라 `colou?r` 라는 글자 그대로를 찾고, 그런 줄은 없다. `-E` 를 주면 `color` 와 `colour` 를 고른다.
- GNU grep 에서 `grep 'a\+'` 는 `aaa` 와 `a+b` 를 고른다 — `\+` 를 ERE 의 `+` 로 읽었다.
- 표준은 이것을 정해 두지 않았다. BRE 의 `\?` · `\+` · `\|` 가 글자 그대로인가 ERE 의 기호인가는 "implementation-defined" 다. 어디서나 같게 하려면 `-E` 를 쓴다.
- `grep '1.5'` 가 `125` 를 고르는 것은 `.` 이 아무 글자 하나이기 때문이다. `-F` 를 주면 패턴을 글자 그대로 찾아 `1.5` 만 고른다.
- `\d` 는 BRE 에도 ERE 에도 없다. 표준은 보통 글자 앞의 백슬래시를 `\+` 처럼 따로 정한 몇을 빼고 "undefined" 로 둔다. GNU grep 은 `\d` 로 숫자를 고르지 못했고 GNU 만의 `-P` 에서만 됐다. 표준의 숫자는 `[0-9]` 나 `[[:digit:]]` 다.
- 패턴에 따옴표가 없으면 셸이 `*` · `?` · `[ ]` 를 파일 이름으로 먼저 펼친다. 폴더에 맞는 이름이 있으면 `grep` 은 다른 패턴과 다른 파일 목록을 받는다.

### 3. 셋째 줄은 `path=/usr/new/old` 다 — `s` 는 줄마다 첫 번째만 바꾸고, `sed` 는 모든 줄을 찍는다

**출력**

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

**왜 그런가**

- `s/old/new/` 는 줄마다 **첫 번째** `old` 만 바꾼다. 그래서 셋째 줄은 `path=/usr/new/old` 다.
- 그 줄의 전부를 바꾸되 다른 줄을 두려면 주소와 `g` 를 함께 적는다 — `sed '/^path/s/old/new/g'`. 주소 `/^path/` 가 명령을 걸 줄을 고르고 `g` 가 줄 안의 전부를 바꾼다.
- `sed '/^name/p'` 는 네 줄을 찍는다. `sed` 는 줄마다 스크립트를 건 뒤 그 줄을 찍는데, `p` 가 `name` 줄을 한 번 더 찍었다.
- `name` 줄만 찍으려면 `-n` 을 더한다(`sed -n '/^name/p'`). `-n` 이 "줄마다 찍기"를 끄고 `p` 만 남긴다.
- `sed "s/old/$v/"` 는 오류로 끝나고 종료 상태는 1 이다. 값이 펼쳐진 스크립트는 `s/old//opt/new/` 이고, 셋째 `/` 뒤의 `opt/new/` 가 `s` 의 옵션 자리에 놓였다.
- 구분자를 값에 없는 글자로 바꾼다 — `sed "s|old|$v|"`. `s` 의 구분자는 백슬래시와 줄바꿈이 아닌 어떤 글자든 된다.
- `v='R&D'` 를 넣으면 `name=RoldD` 가 된다(`v-more.sh`). 바꿀 글의 `&` 는 "맞은 글 전체"라서 `old` 가 그 자리에 들어갔다.
- 맞는 줄이 없어도 `sed` 는 0 으로 끝난다. "있는가"를 종료 상태로 물으려면 `grep -q` 를 쓴다.

### 4. inode 가 바뀌고 `hard` 는 옛 내용이다 — GNU 의 `-i` 는 임시 파일에 쓰고 그 이름으로 바꿔 놓는다

**출력**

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

**왜 그런가**

- `f` 의 inode 는 바뀌고, `hard` 의 내용은 `old` 그대로다.
- GNU sed 의 `-i` 는 결과를 임시 파일에 쓴 뒤 그 파일의 이름을 `f` 로 바꾼다. 이름 `f` 는 이제 새 파일을 가리킨다.
- `hard` 는 이름이 아니라 **옛 파일**에 걸린 링크였다. 옛 파일은 그대로 있고 `hard` 만 그것을 가리킨다. 그래서 `f` 의 링크 수는 1 이 됐다.
- `sed -i … sym` 은 `sym` 을 보통 파일로 만든다. 임시 파일의 이름을 `sym` 으로 바꿨기 때문이다. 원본 `f` 는 `old` 그대로다.
- 링크를 따라가 원본을 고치게 하는 것은 GNU 의 `--follow-symlinks` 다.
- `-i` 는 표준에 없다. 표준의 `sed` 는 `sed [-En] script [file...]` 이고 결과를 표준 출력에 쓴다.
- `sed -i '' 's/old/new/' f` 를 GNU sed 에 주면 `can't read s/old/new/` 오류가 나고 종료 상태는 2 다.
- GNU sed 는 뒷글을 `-i` 에 붙여 받는다(`-i.bak`). 떨어져 있는 `''` 는 뒷글이 아니라 다음 인자, 곧 스크립트로 읽히고, `s/old/new/` 는 파일 이름이 된다. FreeBSD 의 `sed` 는 `-i` 다음 인자를 뒷글로 받는다.
- 어느 구현에서나 도는 꼴은 `sed '…' f > f.tmp && mv f.tmp f` 다. `-i` 처럼 새 파일이 그 이름을 차지한다. 다만 GNU 의 `-i` 와 달리 옛 파일의 권한은 이어지지 않는다.

### 5. `alice` 와 `carol` 의 줄을 찍는다 — 동작이 없으면 `{ print }` 이고, 없던 변수는 0 이며, 끼운 값은 코드가 된다

**출력**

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

**왜 그런가**

- `awk '$2 > 28'` 은 `alice 30 seoul` 과 `carol 41 seoul` 을 찍는다. awk 프로그램은 `패턴 { 동작 }` 이고, 동작을 빼면 `{ print }` 와 같다.
- `sum` 을 0 으로 두지 않아도 된다. awk 에서 없던 변수는 수로 읽으면 0, 글로 읽으면 빈 글이다. `sum += $2` 의 첫 번째는 `0 + 30` 이다.
- 줄 `'  a   b '` 에서 awk 의 `$2` 는 `b` 이고 `cut -d' ' -f2` 는 빈 글이다.
- awk 의 기본 구분자는 "빈칸의 덩어리"다. 앞뒤의 빈칸은 버리고, 이어진 빈칸 여럿을 구분자 하나로 본다. 그래서 필드는 `a` · `b` 둘이다.
- `cut -d' '` 는 빈칸 **하나하나**를 구분자로 센다. 줄이 빈칸 둘로 시작하므로 첫째 · 둘째 필드가 빈 글이다.
- `awk "\$1 == $name"` 은 셸이 값을 끼워 `$1 == bob` 이라는 프로그램이 된다. 따옴표 없는 `bob` 은 awk 의 **변수 이름**이고, 없던 변수라 빈 글이다. 첫 필드가 빈 글인 줄은 없다.
- 값은 `-v` 로 건넨다 — `awk -v name="$name" '$1 == name'`. 값이 프로그램의 글이 아니라 변수에 들어간다. 끼운 값에 `{ … }` 가 들어 있으면 그것이 awk 의 코드로 실행된다.
- `1 0` 을 찍는다. `$1 > $2` 는 입력에서 온 수 꼴의 글끼리라 수로 비교해 10 이 9 보다 크다. `"10" > "9"` 는 글 상수끼리라 글로 비교하고, 글의 차례에서는 `1` 이 `9` 보다 앞이다.

### 6. 인자는 셋이다 — `xargs` 는 빈칸과 줄바꿈에서 자르고 따옴표를 읽으며, 빈 입력에도 한 번 돈다

**출력**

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

**왜 그런가**

- `printf '1 2\n3\n'` 을 받은 명령은 인자 셋(`1` · `2` · `3`)을 받는다. `xargs` 는 기본으로 빈칸과 줄바꿈에서 자른다.
- `a b.txt` · `c.txt` 두 줄은 인자 셋(`a` · `b.txt` · `c.txt`)이 된다. 종료 상태는 0 이다 — `xargs` 는 명령을 돌렸고 그 명령이 0 으로 끝났다. 인자가 틀렸다는 것을 `xargs` 는 모른다.
- `it's.txt` 는 오류로 거절되고 종료 상태는 1 이다. `xargs` 는 따옴표와 백슬래시를 읽는데, 닫히지 않은 작은따옴표를 만났다.
- 이름을 그대로 넘기려면 보내는 쪽은 `find … -print0`, 받는 쪽은 `xargs -0` 을 쓴다. 이름 사이를 NUL 바이트로 끊고, `-0` 은 다른 바이트를 특별하게 보지 않는다.
- NUL 인 까닭은 파일 이름에 들 수 없는 바이트가 NUL 과 `/` 뿐이기 때문이다. 빈칸 · 줄바꿈 · 따옴표는 이름에 들 수 있다.
- `-I{}` 는 한 줄을 인자 하나로 본다. 줄 안의 빈칸에서 자르지 않고, 줄마다 명령을 한 번 돌린다. 줄 앞의 빈칸은 버리고 따옴표는 여전히 읽는다.
- 빈 입력에 `xargs echo 돌았다` 는 `돌았다` 를 찍는다 — 표준이 `-r` 없이는 "정확히 한 번" 돌리게 했다. `-r` 을 주면 아무것도 찍지 않는다.
- 한 번이 1 로 끝나면 GNU xargs 는 123 으로 끝난다. 나머지 두 번은 그대로 돈다(`v-more.sh`). 남은 입력을 버리고 멈추는 것은 명령이 255 로 끝났거나, 시그널로 죽었거나, 명령을 실행하지 못했을 때다(표준의 CONSEQUENCES OF ERRORS).

### 7. 한계는 exec 에 있고 내장 `echo` 는 exec 를 거치지 않는다 — `xargs` 는 명령을 나눠 돌려 한계를 피하지만 `total` 도 나뉜다

**출력**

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

**왜 그런가**

- `/bin/echo` 는 파일이라 셸이 exec 로 실행하고, 내장 `echo` 는 셸 안에서 돈다. 인자의 한계(`ARG_MAX`)는 exec 에 있다. 넘으면 exec 가 실패하고 셸은 `Argument list too long` 과 126 을 남긴다.
- 글자의 합이 한계보다 작은데 실패한 것은 리눅스가 **인자마다의 포인터**(8바이트)도 함께 세기 때문이다. 30만 개면 포인터만 240만 바이트다. 표준은 무엇을 세는가를 구현에 맡겼다.
- `xargs` 는 인자를 한계 안에 드는 묶음으로 나눠 `/bin/echo` 를 여러 번 돌린다. 16번 돌렸고 건넨 인자의 합은 300000 이다 — 빠진 것은 없다.
- `-n 100000` 은 "많아야 10만 개"라는 위쪽 끝이다. GNU xargs 의 기본 버퍼(128KiB)가 10만 개보다 먼저 차서 횟수가 같다. `-n 1000` 은 300번이었다.
- `wc -l` 은 **돌 때마다** `total` 을 찍는다. `xargs` 가 `wc` 를 네 번 돌렸으므로 `total` 도 넷이고, `tail -1` 은 마지막 묶음의 것(114)이다.
- `find -exec wc -l {} +` 로 바꿔도 고쳐지지 않는다. `find` 도 이름을 묶음으로 모아 묶음마다 한 번 돌린다 — `total` 이 넷이었다.
- 전부를 한 번에 받아야 하는 셈은 표준 입력으로 받게 한다 — `find . -type f | xargs cat | wc -l` 은 12000 이다. `cat` 은 여러 번 돌아도 출력이 이어지고, `wc` 는 한 번만 돈다.
- 20만 바이트짜리 인자 하나는 넘길 수 없다. 리눅스는 인자 하나를 131072 바이트(32쪽)로 막고, 인자 하나는 `xargs` 가 나눌 수 없다. 그런 값은 파일이나 표준 입력으로 넘긴다.

### 8. `a.txt` 와 `z.txt` 만 고쳐지고 123 으로 끝난다 — 이름은 NUL 로 끊고, 빈 입력은 `-r` 로 거른다

**출력**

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

**왜 그런가**

- `a.txt` 와 `z.txt` 는 고쳐지고 `my notes.txt` 는 그대로다. 종료 상태는 123 이다.
- `xargs` 가 `src/my notes.txt` 를 빈칸에서 잘라 `src/my` 와 `notes.txt` 를 `sed` 에 건넸다. `sed` 는 그 둘을 읽지 못해 0 이 아닌 수로 끝났고, 읽을 수 있던 두 파일은 고쳤다.
- 전부 고치려면 `grep -lZ … | xargs -0 sed -i …` 로 적는다. `-Z` 가 이름 뒤에 NUL 을 찍고 `-0` 이 NUL 에서만 자른다.
- `grep -Z` 와 `sed -i` 는 GNU 의 옵션이고(「구현」 층), `xargs -0` 은 POSIX.1-2024 부터 표준이다.
- 맞는 파일이 없는 날에는 `sed: no input files` 와 123 으로 끝난다. `grep -l` 이 아무것도 찍지 않아도 `xargs` 는 명령을 한 번 돌리고, 파일 이름 없이 불린 `sed -i` 가 실패한다.
- `xargs -r` 을 더하면 빈 입력에 명령을 돌리지 않아 0 으로 끝난다.
- 표준의 `find` 로는 `find src -name '*.txt' -exec sed … {} +` 꼴이다(`sed -i` 자체는 여전히 GNU 의 것이고, 맞는 줄이 없는 파일도 `sed` 를 거친다).
- 그 꼴에서는 `find` 가 찾은 이름을 **인자로 곧바로** 건넨다. 이름이 글이 되어 표준 입력을 지나는 일이 없으므로 다시 자를 자리가 없다. 찾은 것이 없으면 명령을 돌리지 않는다.

### 9. ① POSIX 보장 ② 구현(GNU grep) ③ 구현(GNU sed) ④ POSIX 보장 ⑤ 이 PC의 관찰

- ① **POSIX 보장** — `grep` 의 DESCRIPTION 이 옵션 없는 패턴을 "treated as an entire basic regular expression (BRE)" 로 적는다.
- ② **구현(GNU grep)** — 표준은 BRE 의 `\+` 를 "implementation-defined" 로 두었다. GNU grep 3.11 과 BusyBox 1.36 은 ERE 의 `+` 로 읽었다.
- ③ **구현(GNU sed)** — `-i` 는 POSIX 의 `sed` 에 없다. 임시 파일을 만들어 이름을 바꾸는 것은 GNU sed 설명서가 적는 방식이다.
- ④ **POSIX 보장** — `xargs` 가 "shall be executed exactly once if the -r option is not specified" 라고 적는다.
- ⑤ **이 PC의 관찰** — 횟수는 GNU xargs 의 기본 버퍼(128KiB)와 이름의 길이가 정한다. 다른 구현 · 다른 이름이면 다른 수가 나온다. "여러 번 돌 수 있다"까지가 표준이다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `grep --version` · `sed --version` · `awk -W version` · `xargs --version` | GNU grep 3.11 · GNU sed 4.9 · mawk 1.3.4 · GNU findutils 4.9.0 | 「실행 환경」 |
| 고르기(`e1-grep.sh`) | `bash` · `dash` | 둘 다 같은 출력 | 1 |
| 두 문법(`e2-regex.sh`) | 〃 | 둘 다 같은 출력 | 2 |
| `sed`(`e3-sed.sh`) | 〃 | 둘 다 같은 출력 | 3 |
| `sed -i`(`e4-sed-i.sh`) | 〃 | 둘 다 같은 출력 | 4 |
| `awk`(`e5-awk.sh`) | 〃 | 둘 다 같은 출력 | 5 |
| `xargs`(`e6-xargs.sh`) | 〃 | 둘 다 같은 출력 | 6 |
| 인자의 한계(`e7-argmax.sh`) | 〃 | 둘 다 같은 출력(16번 · 4번 · 114) | 7 |
| 파이프라인(`e8-pipeline.sh`) | 〃 | 둘 다 같은 출력 | 8 |
| BusyBox 의 `grep 'a\+'` · `xargs` 빈 입력 · `sed -i` · `awk` / `\d` 와 `-P` / 따옴표 없는 패턴 / 로캘 / 주소 범위 · `&` · 여러 파일 / 끼운 값 · `-v` 의 백슬래시 · `ENVIRON` / `-n 2` · `-P` · 255 · 127 / 인자 하나의 한계 · `for` / `--follow-symlinks` · `-i.bak` / 빈 입력의 `wc -l` · `find -exec`(`v-more.sh`) | `bash` | 정리 글에 적은 대로 | 정리 글 (1) ~ (8)절 · 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| BRE 의 `\+` · `\?` · `\|` | **구현**(GNU grep · BusyBox 는 ERE 의 뜻으로 읽음) |
| `-o` · `-r` · `-Z` · `-P` 가 있는가 | **구현**(GNU grep) |
| `sed -i` 의 유무와 뒷글을 받는 꼴 | **구현**(GNU 는 붙여서 · FreeBSD 는 다음 인자로) |
| `awk` 가 어느 구현인가 | **배포판**(이 PC는 mawk) |
| `xargs` 의 종료 상태 123 · 124 · 기본 버퍼 128KiB · `-P` | **구현**(GNU findutils 4.9.0) |
| `ARG_MAX` 의 값 · 포인터를 세는가 · 인자 하나의 한계 | **커널과 설정**(리눅스 · 스택 한도 8192KB) |
| `xargs` 가 돌린 횟수(16 · 4)와 마지막 `total`(114) | **구현과 입력**(버퍼의 크기 · 이름의 길이) |

## 실행 환경

이 파일의 출력은 **GNU grep 3.11 · GNU sed 4.9 · mawk 1.3.4 · GNU findutils 4.9.0 · bash 5.2.21 · dash 0.5.12 · Ubuntu 24.04.5 LTS** 에서 환경 변수를 비우고(`env -i`) `PATH=/usr/bin:/bin` · `LC_ALL=C` · `HOME` · `SH` 넷만 준 채 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다.\
★ **근거로 읽을 항목** — 고른 줄 · 고친 글 · 인자가 잘린 자리 · 종료 상태의 수. **근거로 읽지 않을 항목** — `xargs` 가 돌린 횟수와 `total` 의 정확한 값(구현과 이름의 길이에 달렸다) · 오류 문구의 글자.
