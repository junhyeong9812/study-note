# shell/syntax/05 — 변수 · 배열 · 매개변수 확장 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `x` 라는 명령을 찾다 127 — 상태는 `${y+set}` 으로 구분하고, `greeting` 은 없는 변수로 남는다

**출력**

```text
===== 소스: e1-vars.sh =====
# 대입의 꼴 · 없음 / 빈 값 / 값
. ./args.sh
x = 1
echo "x = 1 -> $?"
x=1
y=
unset z
args "$x" "$y" "$z"
echo "x:${x+set} y:${y+set} z:${z+set}"
greeting=hello world
echo "greeting=hello world -> $?  greeting:${greeting+set}"
===== 명령: bash e1-vars.sh  (bash --posix 도 같은 출력 · dash 는 오류 문구만 다르다) =====
e1-vars.sh: line 3: x: command not found
x = 1 -> 127
3: <1> <> <>
x:set y:set z:
e1-vars.sh: line 10: world: command not found
greeting=hello world -> 127  greeting:
(exit 0)
```

**왜 그런가**

- `x = 1` 은 대입이 아니다. 셸은 `이름=값` 이 한 낱말일 때만 대입으로 읽으므로, 이 줄은 `x` 라는 명령에 인자 `=` 와 `1` 을 준 것이다. 명령을 찾지 못해 종료 상태는 127 이다.
- `y=` 는 빈 값이 든 변수를 만들고 `unset z` 는 변수를 없앤다. `"$y"` 와 `"$z"` 는 둘 다 빈 인자라서 값으로는 구분할 수 없다.
- 콜론 없는 꼴이 "없음"만 보므로 `${y+set}` 은 `set`, `${z+set}` 은 빈 글이다. 이것으로 구분한다.
- `greeting=hello world` 는 빈칸에서 낱말이 끝나 "`greeting=hello` 를 환경에 넣고 `world` 를 실행하라"는 줄이 된다. `world` 를 찾지 못해 127 이다.
- `world` 처럼 특수 내장 명령도 함수도 아닌 명령 앞에 붙은 대입은 그 명령에만 건네지고 지금의 셸에는 남지 않는다. 그래서 그 뒤에 `greeting` 은 **없는 변수**다(`${greeting+set}` 이 빈 글).

### 2. 빈 글 뒤에 `.txt` · `report_old.txt` · `report.txt` — 이름은 될 수 있는 데까지 길게 읽힌다

**출력**

```text
===== 소스: e2-braces.sh =====
# 이름이 어디서 끝나는가
file=report
echo "1: $file_old.txt"
echo "2: ${file}_old.txt"
echo "3: $file.txt $file-old"
set -- a b c d e f g h i j
echo "4: $10 ${10}"
===== 명령: bash e2-braces.sh  (dash · bash --posix 도 같은 출력) =====
1: .txt
2: report_old.txt
3: report.txt report-old
4: a0 j
(exit 0)
```

**왜 그런가**

- `"$file_old.txt"` 는 `.txt` 다. 중괄호가 없으면 셸은 이름이 될 수 있는 가장 긴 글자까지를 이름으로 읽는다. 밑줄은 이름에 쓸 수 있는 글자라서 변수는 `file` 이 아니라 `file_old` 다.
- 없는 변수를 꺼내는 것은 오류가 아니다. 빈 글이 되고 스크립트는 계속 돈다(`set -u` 가 없을 때).
- `"${file}_old.txt"` 는 중괄호가 이름의 끝을 밝혀 `report_old.txt` 다.
- `"$file.txt"` 는 `report.txt` 다. 점은 이름에 못 쓰는 글자라 거기서 이름이 끝난다.
- `$10` 은 `a0` 이다 — `$1`(`a`) 뒤에 글자 `0` 이다. 위치 매개변수는 두 자리부터 중괄호가 있어야 해서 `${10}` 이 열째 인자 `j` 다.

### 3. `D D val` · `D (빈 글) val` · `(빈 글) (빈 글) A` — 콜론이 빈 값을 "없음" 쪽에 넣는다

**출력**

```text
===== 소스: e3-defaults.sh =====
# 기본값 네 꼴 — 콜론이 빈 값을 가른다
. ./args.sh
unset u; e=; v=val
args "${u:-D}" "${e:-D}" "${v:-D}"
args "${u-D}" "${e-D}" "${v-D}"
args "${u:+A}" "${e:+A}" "${v:+A}"
args "${u+A}" "${e+A}" "${v+A}"
args "${u:-D}" "$u"
args "${u:=D}" "$u"
: "${v:-$(echo 'word 가 실행됐다' >&2)}"
: "${e:-$(echo 'word 가 실행됐다' >&2)}"
echo "${need:?값을 넣어야 한다}"
echo "여기까지 왔다"
===== 명령: bash e3-defaults.sh =====
3: <D> <D> <val>
3: <D> <> <val>
3: <> <> <A>
3: <> <A> <A>
2: <D> <>
2: <D> <D>
word 가 실행됐다
e3-defaults.sh: line 12: need: 값을 넣어야 한다
(exit 1)
===== 명령: dash e3-defaults.sh  (마지막 두 줄만) =====
e3-defaults.sh: 12: need: 값을 넣어야 한다
(exit 2)
```

**왜 그런가**

- `${…:-D}` 는 차례로 `D` · `D` · `val` 이다. 콜론이 있으면 "없음 또는 빈 값"일 때 기본값을 낸다.
- `${…-D}` 는 `D` · 빈 글 · `val` 이다. 콜론이 없으면 "없음"일 때만 기본값을 내고, 빈 변수 `e` 는 값이 있는 것으로 쳐서 그 빈 값을 낸다.
- `${…:+A}` 는 빈 글 · 빈 글 · `A` 다. 값이 있을 때만 `A` 를 낸다.
- `${u:-D}` 는 읽기만 하므로 그 뒤의 `$u` 는 여전히 빈 글이다. `${u:=D}` 는 변수에 넣으므로 그 뒤의 `$u` 는 `D` 다.
- `:?` 는 없거나 빈 변수에서 글을 표준 오류에 찍고 대화형이 아닌 셸을 끝낸다. 다음 줄 `echo "여기까지 왔다"` 는 실행되지 않았다. 종료 상태는 bash 1, dash 2 였다.
- 출력의 `word 가 실행됐다` 가 한 줄뿐인 것은 기본값 자리의 명령 치환이 **필요할 때만** 실행된다는 뜻이다 — 값이 든 `v` 에서는 돌지 않았다.

### 4. `server.tar.gz` 와 `/var/log/app` — `#` 은 앞, `%` 는 뒤, 한 번은 짧게 두 번은 길게

**출력**

```text
===== 소스: e4-strip.sh =====
# 길이와 앞뒤 떼기
p=/var/log/app/server.tar.gz
echo "1: ${#p}"
echo "2: ${p##*/}"
echo "3: ${p%/*}"
f=${p##*/}
echo "4: ${f%.*} | ${f%%.*} | ${f#*.} | ${f##*.}"
echo "5: ${f%.zip} | ${f%gz}"
g='a*b*c'
echo "6: ${g#a*} | ${g#"a*"}"
===== 명령: bash e4-strip.sh  (dash · bash --posix 도 같은 출력) =====
1: 26
2: server.tar.gz
3: /var/log/app
4: server.tar | server | tar.gz | gz
5: server.tar.gz | server.tar.
6: *b*c | b*c
(exit 0)
```

**왜 그런가**

- `${p##*/}` 는 앞에서 `*/` 에 **가장 길게** 맞는 부분(마지막 `/` 까지)을 떼어 `server.tar.gz` 를 남긴다.
- `${p%/*}` 는 뒤에서 `/*` 에 **가장 짧게** 맞는 부분(마지막 `/` 부터)을 떼어 `/var/log/app` 을 남긴다.
- `${f%.*}` 는 `server.tar`(마지막 점부터 뗌), `${f%%.*}` 는 `server`(첫 점부터 뗌), `${f##*.}` 는 `gz`(마지막 점까지 뗌)다.
- `${f%.zip}` 은 값 그대로 `server.tar.gz` 다. 패턴이 끝에 맞지 않으면 오류 없이 원래 값을 낸다.
- 패턴은 경로 이름 확장과 같은 표기법이다. `.` 은 "아무 글자 하나"가 아니라 글자 점이고, `*` 는 "앞의 것을 되풀이"가 아니라 그 혼자서 "아무 글자 0개 이상"이다.

### 5. `24.3` 과 `release-1.24.3` — 빈칸 없는 `:-` 는 기본값 꼴이다. dash 는 그 꼴이 든 줄에서 끝난다

**출력**

```text
===== 소스: e5-bash-only.sh =====
# bash 가 더한 꼴 — 부분 문자열 · 바꾸기 · 대소문자
s=release-1.24.3
echo "1: ${s:8} | ${s:0:7} | ${s: -4}"
echo "2: ${s:-4}"
echo "3: ${s/./_} | ${s//./_} | ${s/#release/v} | ${s//[0-9]/N}"
echo "4: ${s^^} | ${s^}"
u=HELLO
echo "5: ${u,,}"
===== 명령: bash e5-bash-only.sh  (bash --posix 도 같은 출력) =====
1: 1.24.3 | release | 24.3
2: release-1.24.3
3: release-1_24.3 | release-1_24_3 | v-1.24.3 | release-N.NN.N
4: RELEASE-1.24.3 | Release-1.24.3
5: hello
(exit 0)
===== 명령: dash e5-bash-only.sh =====
e5-bash-only.sh: 3: Bad substitution
(exit 2)
```

**왜 그런가**

- `${s: -4}` 는 끝의 네 글자 `24.3` 이다. 음수 시작 자리는 뒤에서 센다.
- `${s:-4}` 는 `release-1.24.3` 이다. 빈칸이 없으면 `:-` 가 기본값 꼴로 읽히고, `s` 에 값이 있으므로 그 값이 나온다. 그래서 음수는 콜론에서 빈칸으로 떼어 적는다.
- `${s/./_}` 는 처음 맞은 점 하나만 바꿔 `release-1_24.3`, `${s//./_}` 는 모든 점을 바꿔 `release-1_24_3` 이다.
- dash 에서는 첫 줄만 돈다. 둘째 줄에서 `Bad substitution` 을 찍고 종료 상태 2 로 끝나서 셋째 줄에는 닿지 않는다. 위의 출력에 `echo` 가 하나도 없는 것은 첫 `echo` 부터 bash 의 꼴이 들었기 때문이다. 부분 문자열 · 바꾸기 · 대소문자는 표준의 매개변수 확장에 없는 bash 의 문법이다.

### 6. 3 · 3 · 1 · 1 — 배열은 따옴표를 만드는 줄에서 읽고, 값에는 넣지 않는다

**출력**

```text
===== 소스: e6-array.sh =====
# 배열 — 값 하나에 낱말 하나
. ./args.sh
files=('my report.txt' b.txt '')
args "${files[@]}"
args ${files[@]}
args "${files[*]}"
args "$files" "${files[1]}"
echo "원소 ${#files[@]} 개, 0번의 길이 ${#files[0]}"
files+=('c d.txt')
args "${files[@]}"
opt=(-m 'first commit')
args "${opt[@]}"
empty=()
args "${empty[@]}"
===== 명령: bash e6-array.sh  (bash --posix 도 같은 출력) =====
3: <my report.txt> <b.txt> <>
3: <my> <report.txt> <b.txt>
1: <my report.txt b.txt >
2: <my report.txt> <b.txt>
원소 3 개, 0번의 길이 13
4: <my report.txt> <b.txt> <> <c d.txt>
2: <-m> <first commit>
0:
(exit 0)
```

**왜 그런가**

- `"${files[@]}"` 는 인자 **셋**이다. 원소 하나가 낱말 하나가 되어 빈칸이 든 원소도 빈 원소도 그대로 간다.
- `${files[@]}` 도 셋이지만 내용이 다르다 — `my` · `report.txt` · `b.txt`. 인용이 없어 빈칸에서 다시 나뉘고 빈 원소는 사라졌다.
- `"${files[*]}"` 는 전부를 `IFS` 의 첫 글자(빈칸)로 이은 **하나**다.
- `"$files"` 는 0번 원소 **하나**다. 번호 없이 쓴 배열 이름은 0번을 가리킨다.
- 문자열 `opt` 의 따옴표는 **값 속의 글자**다. 인용은 셸이 줄을 읽을 때 한 번 알아보므로, 확장의 결과로 나온 따옴표는 낱말을 묶지 못하고 빈칸에서 셋으로 잘린다(02번 주제).
- 배열 `opt=(-m 'first commit')` 의 따옴표는 그 대입 줄을 읽을 때 셸이 알아보고 지웠다. 원소 둘이 따로 담겼고 `"${opt[@]}"` 는 그것을 그대로 인자 둘로 낸다.

### 7. 원소 3 개 · 번호 `0 2 10` — 지우면 구멍이 남는다. `declare -A` 없는 `m` 은 0번 하나다

**출력**

```text
===== 소스: e7-sparse-assoc.sh =====
# 구멍 난 배열과 연관 배열
. ./args.sh
arr=(x y z)
unset 'arr[1]'
arr[10]=w
echo "원소 ${#arr[@]} 개, 번호: ${!arr[@]}"
args "${arr[@]}"
for i in "${!arr[@]}"; do printf '%s=%s ' "$i" "${arr[$i]}"; done; echo
declare -A port
port[http]=80; port[https]=443
echo "${port[https]} / ${#port[@]} 개"
for k in "${!port[@]}"; do echo "$k -> ${port[$k]}"; done | sort
m[http]=80; m[https]=443
echo "declare -A 없이: ${#m[@]} 개, 번호: ${!m[@]}, 값: ${m[0]}"
===== 명령: bash e7-sparse-assoc.sh  (bash --posix 도 같은 출력) =====
원소 3 개, 번호: 0 2 10
3: <x> <z> <w>
0=x 2=z 10=w 
443 / 2 개
http -> 80
https -> 443
declare -A 없이: 1 개, 번호: 0, 값: 443
(exit 0)
```

**왜 그런가**

- `${#arr[@]}` 는 3, `${!arr[@]}` 는 `0 2 10` 이다. 번호는 이어져 있지 않아도 되고, 원소를 지워도 뒤의 것이 당겨지지 않는다.
- 0 부터 2 까지 세며 돌면 1번은 없는 원소라 빈 글이 나오고, 10번의 `w` 에는 닿지 못한다. 번호가 필요하면 `"${!arr[@]}"` 로, 값만 필요하면 `"${arr[@]}"` 로 돈다.
- `declare -A` 없는 `m` 은 번호 배열이다. `${#m[@]}` 는 1, `${m[0]}` 은 `443` 이다.
- 번호 배열의 첨자는 산술식으로 읽히고, 산술식에서 없는 변수 `http` · `https` 는 둘 다 0 이다. 두 대입이 같은 0번에 들어가 나중 것이 남았다. 오류는 나지 않는다.

### 8. `set -- 'my report.txt' b.txt` · `set -- "$@" 'c d.txt'` · `for f do` — 목록은 위치 매개변수 하나뿐이다

**출력**

```text
===== 소스: e8-sh-list.sh =====
# 배열이 없는 sh — 위치 매개변수가 하나뿐인 목록
. ./args.sh
set -- 'my report.txt' b.txt
set -- "$@" 'c d.txt'
echo "$# 개"
args "$@"
for f do printf '[%s] ' "$f"; done; echo
shift
args "$@"
set --
args "$@"
===== 명령: dash e8-sh-list.sh  (bash · bash --posix 도 같은 출력) =====
3 개
3: <my report.txt> <b.txt> <c d.txt>
[my report.txt] [b.txt] [c d.txt] 
2: <b.txt> <c d.txt>
0:
(exit 0)
===== 소스: e8b-dash-array.sh =====
# 배열 문법을 sh 에 주면
echo "시작"
a=(1 2 3)
echo "${a[1]}"
===== 명령: dash e8b-dash-array.sh =====
시작
e8b-dash-array.sh: 3: Syntax error: "(" unexpected
(exit 2)
```

**왜 그런가**

- `set -- 값 …` 으로 위치 매개변수를 채우고, `set -- "$@" 'c d.txt'` 로 뒤에 붙이고, `for f do … done` 이나 `for f in "$@"` 로 돈다. `"$@"` 가 인자 하나를 낱말 하나로 내므로 빈칸이 든 값이 깨지지 않는다.
- dash 에 `a=(1 2 3)` 을 주면 그 줄에서 `Syntax error: "(" unexpected` 를 찍고 종료 상태 2 로 끝난다. 배열은 표준에 없는 확장이다.
- 못한 점은 **목록이 하나뿐**이라는 것이다. `set --` 은 스크립트가 받은 인자를 덮어쓰고, 목록 둘을 한꺼번에 들 수 없다. 번호로 원소 하나를 고치거나 문자열 열쇠로 찾는 일도 못 한다.
- 함수 안에서는 그 함수의 위치 매개변수가 따로 놓여서, 함수마다 목록 하나를 가질 수는 있다.

### 9. ① 보장 ② 보장 ③ 구현 ④ 구현 ⑤ 관찰

**왜 그런가**

- ① **POSIX 보장** — XCU 2.6.2 가 콜론이 있으면 "unset or null" 을, 없으면 "only unset" 을 본다고 적는다.
- ② **POSIX 보장** — `${parameter%word}` 는 표준의 Remove Smallest Suffix Pattern 이다. `.*` 에 가장 짧게 맞는 끝부분은 마지막 점부터다.
- ③ **구현(bash)** — 바꾸기 `${x//p/s}` 는 bash 매뉴얼의 문법이다. 표준에 없고 이 PC의 dash 는 `Bad substitution` 으로 끝났다.
- ④ **구현(bash 기본 모드)** — 표준은 변수 대입 오류에서 대화형이 아닌 셸이 끝나야 한다고 적는다. dash 와 `bash --posix` 는 끝났고, bash 기본 모드만 종료 상태 1 을 남기고 다음 줄로 갔다.
- ⑤ **이 PC의 관찰** — 표준은 "글자 수"라고만 적는다. 6 은 `LC_ALL=C` 로 돌린 bash 와 dash 에서 본 값으로 UTF-8 한글 두 글자의 바이트 수와 같고, bash 는 `LC_ALL=C.UTF-8` 뒤에 2 를 냈다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 대입과 세 상태(`e1-vars.sh`) | `bash` · `dash` · `bash --posix` | 오류 문구만 dash 가 다름 | 1 |
| `readonly`(`e1b-readonly.sh`) | 〃 | bash 는 계속(1) · dash 는 끝남(2) · `bash --posix` 는 끝남(1) | 9 · 정리 글 (1)절 |
| 명령 앞의 대입(`v-prefix.sh`) | 〃 | 셋 다 자식에는 보이고 뒤에는 없음 | 1 |
| 이름의 끝(`e2-braces.sh`) | 〃 | 셋 다 같은 출력 | 2 |
| 기본값 네 꼴(`e3-defaults.sh`) | 〃 | 마지막 종료 상태만 dash 가 2 | 3 |
| 앞뒤 떼기(`e4-strip.sh`) | 〃 | 셋 다 같은 출력 | 4 |
| 길이(`e4b-len.sh`) | 〃 | bash 6 → 2 · dash 6 → 6 | 9 |
| bash 의 꼴(`e5-bash-only.sh`) | 〃 | dash 는 `Bad substitution`(2) | 5 |
| 배열(`e6-array.sh`) | 〃 | dash 는 문법 오류(2) | 6 |
| 구멍 · 연관 배열(`e7-sparse-assoc.sh`) | 〃 | dash 는 문법 오류(2) | 7 |
| 위치 매개변수 목록(`e8-sh-list.sh` · `e8b-dash-array.sh`) | 〃 | 앞은 셋 다 같음 · 뒤는 dash 만 문법 오류(2) | 8 |
| 틀리는 자리(`v-pitfalls.sh`) · 그 밖의 꼴(`v-more.sh`) | `bash` · `bash --posix` | 둘 다 같은 출력 | 정리 글 「어디서 틀리나」 · 「더 들어가면」 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 부분 문자열 · 바꾸기 · 대소문자 · 배열을 읽는가 | **셸**(bash 는 읽음 · dash 는 오류) |
| `readonly` 변수에 대입한 뒤 계속 도는가 | **셸과 모드**(bash 기본 모드만 계속) |
| `:?` 로 끝날 때의 종료 상태 | **셸**(bash 1 · dash 2) |
| `${#x}` 가 세는 단위 | **셸과 로캘** |
| 오류 문구 | **셸과 로캘** |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 3번의 dash 출력은 마지막 두 줄만 옮겼다(앞의 일곱 줄은 bash 와 같다). 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸고, 표준 출력과 표준 오류를 함께 받았으며 표준 입력은 `/dev/null` 이었다.\
★ **근거로 읽을 항목** — 확장된 글 · 인자의 수 · 종료 상태의 수. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다).
