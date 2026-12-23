# shell/syntax/02 — 인용과 확장의 차례 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 둘 · 하나 · 둘 — 잘리는 것은 `$f` 에서 나온 빈칸뿐이다

**출력**

```text
===== 소스: e3-split.sh =====
# 낱말 나누기 — 인용 없는 확장의 결과만
. ./args.sh
f='my report.txt'
args $f
args "$f"
args pre$f'x y'
e=''
args $e
args "$e"
args a $e b
args a "$e" b
s='  a   b  '
args $s
===== 명령: bash e3-split.sh  (dash · bash --posix 도 같은 출력) =====
2: <my> <report.txt>
1: <my report.txt>
2: <premy> <report.txtx y>
0:
1: <>
2: <a> <b>
3: <a> <> <b>
2: <a> <b>
(exit 0)
```

**왜 그런가**

- `args $f` 는 인자 둘 `<my>` `<report.txt>` 다. 인용하지 않은 확장의 결과는 낱말 나누기를 거치고, 값의 빈칸이 `IFS` 의 글자라서 거기서 잘린다.
- `args "$f"` 는 인자 하나다. 큰따옴표 안에서 일어난 확장의 결과는 나누지 않는다.
- `args pre$f'x y'` 는 인자 둘 `<premy>` `<report.txtx y>` 다. 한 낱말 안에서 `$f` 의 결과에 든 빈칸 하나만 잘렸다.
- `'x y'` 의 빈칸은 내가 직접 친 글자이고 확장의 결과가 아니다. 나누기는 확장의 결과에만 한다 — 게다가 작은따옴표 안이다.

### 2. 인용이 없으면 둘 다 바뀌고 · 작은따옴표는 둘 다 막고 · 큰따옴표는 변수만 바꾼다

**출력**

```text
===== 소스: e1-quotes.sh =====
# 같은 글자 $HOME 과 *.txt 를 네 가지로
. ./args.sh
HOME=/home/user; cd w; touch a.txt b.txt
args $HOME *.txt
args \$HOME \*.txt
args '$HOME' '*.txt'
args "$HOME" "*.txt"
args "a\$b" "a\qb" 'a\$b'
args 'it'\''s' "it's"
===== 명령: bash e1-quotes.sh  (dash · bash --posix 도 같은 출력) =====
3: </home/user> <a.txt> <b.txt>
2: <$HOME> <*.txt>
2: <$HOME> <*.txt>
2: </home/user> <*.txt>
3: <a$b> <a\qb> <a\$b>
2: <it's> <it's>
(exit 0)
```

**왜 그런가**

- `args $HOME *.txt` — 변수는 값으로, 패턴은 있는 파일 이름 둘로 바뀌어 인자 셋이다.
- `args '$HOME' '*.txt'` — 작은따옴표는 안의 모든 글자를 그대로 둔다. 인자는 글자 `$HOME` 과 `*.txt` 다.
- `args "$HOME" "*.txt"` — 큰따옴표 안에서 `$` 는 뜻을 유지하므로 `/home/user` 가 되고, `*` 는 글자로 남는다.
- 큰따옴표가 **막는 것**은 낱말 나누기와 경로 이름 확장이다. **막지 않는 것**은 `$` 로 시작하는 확장(변수 · 명령 치환 · 산술)과 백틱이다.

### 3. 앞의 셋은 그 단계가 이미 지났고, `*` 만 뒤에 오는 단계가 본다

**출력**

```text
===== 소스: e2-order.sh =====
# 확장은 정해진 차례로 한 번씩
. ./args.sh
HOME=/home/user; cd w; touch a.txt b.txt
n=3
args {1..3}
args {1..$n}
p='~/data'
args ~/data $p "~/data"
inner='$HOME'
args $inner
q='*.txt'
args $q "$q"
===== 명령: bash e2-order.sh =====
3: <1> <2> <3>
1: <{1..3}>
3: </home/user/data> <~/data> <~/data>
1: <$HOME>
3: <a.txt> <b.txt> <*.txt>
(exit 0)
```

**왜 그런가**

- bash 의 차례는 중괄호 → 물결표 · 변수 · 명령 치환 · 산술 → 낱말 나누기 → 경로 이름 확장 → 인용 지우기이고, 단계마다 한 번만 한다.
- `{1..$n}` — 중괄호 확장이 맨 먼저다. 그때 `$n` 은 아직 글자라서 숫자 범위가 아니다. 뒤에 3 으로 바뀌어도 중괄호 단계는 다시 오지 않는다.
- `$p` 의 `~` — 물결표 확장은 친 낱말의 맨 앞에 있는 인용 없는 `~` 에만 한다. 변수 값에서 나온 `~` 는 대상이 아니다.
- `$inner` 의 `$HOME` — 확장의 결과는 같은 단계의 확장을 다시 받지 않는다.
- `$q` 의 `*.txt` — 경로 이름 확장은 변수 확장보다 뒤 단계라서 그 결과에 든 `*` 를 본다. 그래서 파일 이름으로 바뀐다. `"$q"` 는 큰따옴표가 막는다.

### 4. 둘과 셋 — 빈 결과는 낱말 0개가 되어 `[` 의 인자가 모자란다

**출력**

```text
===== 명령: bash e3-split.sh  (소스는 1번 · 넷째 ~ 일곱째 줄) =====
0:
1: <>
2: <a> <b>
3: <a> <> <b>
===== 소스: e9-test-empty.sh =====
# 빈 변수가 사라지면
x=''
[ $x = yes ]; echo "종료 상태 $?"
[ "$x" = yes ]; echo "종료 상태 $?"
===== 명령: bash e9-test-empty.sh =====
e9-test-empty.sh: line 3: [: =: unary operator expected
종료 상태 2
종료 상태 1
(exit 0)
===== 명령: dash e9-test-empty.sh =====
e9-test-empty.sh: 3: [: =: unexpected operator
종료 상태 2
종료 상태 1
(exit 0)
```

**왜 그런가**

- `args a $e b` 는 인자 **둘**이다. 낱말이 인용하지 않은 확장 하나뿐이고 그 결과가 비면 빈 낱말이 아니라 낱말 0개가 된다(표준: "zero fields (rather than an empty field)").
- `args a "$e" b` 는 인자 **셋**이다. 큰따옴표 안의 빈 결과는 빈 낱말 하나로 남는다.
- `[ $x = yes ]` 는 `[ = yes ]` 가 된다. 비교할 왼쪽이 사라져 `[` 가 오류를 내고 종료 상태 2 로 끝난다. 문구는 셸마다 다르다.
- 고치는 법은 `[ "$x" = yes ]` 다. 빈 인자가 자리를 지켜 비교가 되고, 같지 않으므로 1 이다.

### 5. 넷(빈 인자 하나 포함) · 하나 · 하나 · 둘

**출력**

```text
===== 소스: e3b-ifs.sh =====
# IFS 를 바꾸면
. ./args.sh
line='root:x::0'
args $line
IFS=:
args $line
sp='a b'
args $sp
IFS=
t='a b:c'
args $t
unset IFS
args $t
===== 명령: bash e3b-ifs.sh  (dash · bash --posix 도 같은 출력) =====
1: <root:x::0>
4: <root> <x> <> <0>
1: <a b>
1: <a b:c>
2: <a> <b:c>
(exit 0)
```

**왜 그런가**

- 첫 줄은 `IFS` 가 기본값일 때다. 값에 빈칸이 없으니 인자 하나다.
- `IFS=:` 뒤에는 넷 `<root>` `<x>` `<>` `<0>` 이다. 빈칸류가 아닌 구분 글자는 하나하나가 낱말을 끝내므로 `::` 사이에 빈 인자가 생긴다.
- 같은 상태에서 `a b` 는 인자 하나다. `IFS` 에 빈칸이 없으니 빈칸에서는 자르지 않는다.
- `IFS=` (빈 값)이면 나누기를 하지 않아 `a b:c` 가 통째로 하나다.
- `unset IFS` 는 빈 값과 다르다. 기본 셋(빈칸 · 탭 · 줄바꿈)으로 나누어 `<a>` `<b:c>` 둘이다.

### 6. 한 번 돌아 `*.log` 를 찍는다 — `nullglob` 이면 0번 · `*.txt` 는 점 파일을 뺀 둘

**출력**

```text
===== 소스: e4-glob.sh =====
# 경로 이름 확장 — 나눈 뒤에, 맞는 것이 없으면 그대로
. ./args.sh
cd w
touch a.txt 'b c.txt' .hidden.txt
args *.txt
args *.log
m='TODO: * 표는 곱셈'
args $m
args "$m"
for f in *.log; do echo "돌았다: $f"; done
set -f
args *.txt
===== 명령: bash e4-glob.sh  (dash · bash --posix 도 같은 출력) =====
2: <a.txt> <b c.txt>
1: <*.log>
5: <TODO:> <a.txt> <b c.txt> <표는> <곱셈>
1: <TODO: * 표는 곱셈>
돌았다: *.log
1: <*.txt>
(exit 0)
===== 소스: e10-nullglob.sh =====
# bash 의 nullglob · failglob
. ./args.sh
cd w
args *.log
shopt -s nullglob
args *.log
for f in *.log; do echo "돌았다: $f"; done
echo "for 뒤"
shopt -u nullglob; shopt -s failglob
args *.log
echo "종료 상태 $?"
===== 명령: bash e10-nullglob.sh =====
1: <*.log>
0:
for 뒤
e10-nullglob.sh: line 10: no match: *.log
종료 상태 1
(exit 0)
```

**왜 그런가**

- 맞는 파일이 없는 패턴은 글자 그대로 남는다(XCU 2.14.3). `for` 는 낱말 `*.log` 하나를 받아 **한 번** 돌고 `돌았다: *.log` 를 찍는다.
- `shopt -s nullglob` 뒤에는 맞는 것이 없는 패턴이 없어진다. 인자가 0개라 `for` 는 한 번도 돌지 않고 `for 뒤` 만 찍힌다. bash 의 선택이고 dash 에는 없다.
- `failglob` 은 같은 경우를 오류로 만든다. `args` 는 실행되지 않았고 종료 상태는 1 이다.
- `args *.txt` 는 `<a.txt>` `<b c.txt>` 둘이다. 이름 맨 앞의 점은 패턴에 점을 적어야 맞으므로 `.hidden.txt` 는 빠진다.
- `b c.txt` 는 빈칸이 있어도 인자 하나다. 경로 이름 확장은 낱말 나누기 뒤에 하므로 그 결과는 다시 나뉘지 않는다.

### 7. 셋이고 따옴표는 글자로 남는다 — 인용은 처음 친 낱말에서만 읽힌다

**출력**

```text
===== 소스: e5-quote-removal.sh =====
# 값 속의 따옴표는 글자다
. ./args.sh
opt="-m 'first commit'"
args $opt
args "$opt"
args -m 'first commit'
===== 명령: bash e5-quote-removal.sh  (dash · bash --posix 도 같은 출력) =====
3: <-m> <'first> <commit'>
1: <-m 'first commit'>
2: <-m> <first commit>
(exit 0)
```

**왜 그런가**

- `args $opt` 는 인자 셋 `<-m>` `<'first>` `<commit'>` 이다. 값이 빈칸 둘에서 잘렸고 작은따옴표는 글자로 남았다.
- 직접 친 `args -m 'first commit'` 은 인자 둘이고 따옴표가 없다. 셸이 줄을 읽을 때 따옴표를 인용으로 알아보고, 마지막 단계에서 지웠다.
- 인용 지우기가 지우는 것은 처음 친 낱말에 있던 인용 글자뿐이다. `$opt` 의 따옴표는 확장의 결과로 생긴 글자라서 낱말을 묶지도 않고 지워지지도 않는다.
- 인자 여럿을 넘기려면 직접 적거나, `set -- -m 'first commit'` 뒤에 `"$@"` 로 넘긴다.

### 8. 셋으로 다시 나뉨 · 셋 그대로 · 하나로 이어짐 — 인자가 없으면 0개와 빈 낱말 하나

**출력**

```text
===== 소스: e6-at-star.sh =====
# "$@" 와 "$*"
. ./args.sh
set -- 'a b' '' c
args $@
args $*
args "$@"
args "$*"
IFS=,
args "$*"
set --
args "$@"
args "$*"
===== 명령: bash e6-at-star.sh  (dash · bash --posix 도 같은 출력) =====
3: <a> <b> <c>
3: <a> <b> <c>
3: <a b> <> <c>
1: <a b  c>
1: <a b,,c>
0:
1: <>
(exit 0)
```

**왜 그런가**

- `args $@` 는 `<a>` `<b>` `<c>` 다. 인용이 없으니 `a b` 가 다시 나뉘고 빈 값은 사라진다. 원래의 셋과 수는 같지만 내용이 다르다.
- `args "$@"` 는 `<a b>` `<>` `<c>` 다. 위치 매개변수 하나가 낱말 하나로 간다. 큰따옴표 안의 확장이 여러 낱말이 되는 예외다.
- `args "$*"` 는 한 낱말 `<a b  c>` 다. 사이에 넣는 글자는 `IFS` 의 첫 글자라서 `IFS=,` 뒤에는 `<a b,,c>` 가 된다.
- 위치 매개변수가 없으면 `"$@"` 는 낱말 0개, `"$*"` 는 빈 낱말 하나다.

### 9. ① · ③ 은 보장, ② 는 구현, ④ 는 2024 판의 보장이지만 dash 는 하지 않고, ⑤ 는 관찰이다

**출력**

```text
===== 명령: dash e2-order.sh  (소스는 3번 · 첫 줄) =====
1: <{1..3}>
===== 소스: e1b-dollar-quote.sh =====
# $'...' — 백슬래시 표기를 글자로
. ./args.sh
args $'a\tb' 'a\tb' "a\tb"
===== 명령: bash e1b-dollar-quote.sh =====
3: <a	b> <a\tb> <a\tb>
(exit 0)
===== 명령: dash e1b-dollar-quote.sh =====
3: <$a\tb> <a\tb> <a\tb>
(exit 0)
```

**왜 그런가**

- ① **POSIX 보장** — XCU 2.6.5 가 큰따옴표 밖에서 일어난 확장의 결과만 나누게 한다.
- ② **구현(bash)** — 중괄호 확장은 표준이 허락만 한 확장이다("may be subject to an additional implementation-defined form of expansion"). dash 는 하지 않았다.
- ③ **POSIX 보장** — XCU 2.14.3 "the pattern string shall be left unchanged". bash 의 `nullglob` · `failglob` 은 이 기본을 바꾸는 선택이다.
- ④ **POSIX 보장(2024 판)** — XCU 2.2.4 에 들어 있지만 이 PC의 dash 0.5.12 는 `$` 를 글자로 두었다. 표준에 있어도 구현이 따라오지 않은 자리다.
- ⑤ **이 PC의 관찰** — 그 폴더에 그 파일이 있어서 나온 결과다.

## 실행 검증

| 실험 | 던진 명령 | 결과 | 문항 |
|---|---|---|---|
| 판 확인 | `bash --version` · `dpkg -s dash` | bash 5.2.21 · dash 0.5.12-6ubuntu5 | 「실행 환경」 |
| 인용 세 가지(`e1-quotes.sh`) | `bash` · `dash` · `bash --posix` | 셋 다 같은 여섯 줄 | 2 |
| `$'…'`(`e1b-dollar-quote.sh`) | `bash` · `dash` · `bash --posix` | bash 는 탭 · dash 는 글자 `$a\tb` | 9 |
| 확장의 차례(`e2-order.sh`) | 〃 | 첫 줄(중괄호)만 dash 가 다름 | 3 · 9 |
| 낱말 나누기(`e3-split.sh`) | 〃 | 셋 다 같은 여덟 줄 | 1 · 4 |
| `IFS`(`e3b-ifs.sh`) | 〃 | 셋 다 같은 다섯 줄 | 5 |
| 경로 이름 확장(`e4-glob.sh`) | 〃 | 셋 다 같은 여섯 줄 | 6 |
| 값 속의 따옴표(`e5-quote-removal.sh`) | 〃 | 셋 다 같은 세 줄 | 7 |
| `"$@"` · `"$*"`(`e6-at-star.sh`) | 〃 | 셋 다 같은 일곱 줄 | 8 |
| 대입 · `case`(`e7-no-split.sh`) | 〃 | 셋 다 같은 네 줄 | 정리 글 (8)절 |
| 명령 치환(`e8-cmdsub.sh`) | 〃 | 인용 없으면 셋 · 인용하면 하나 | 정리 글 (3)절 |
| 빈 변수와 `[`(`e9-test-empty.sh`) | `bash` · `dash` | 문구만 다르고 종료 상태 2 · 1 | 4 |
| `nullglob` · `failglob`(`e10-nullglob.sh`) | `bash` | 0개 · 오류와 종료 상태 1 | 6 |
| 대입의 물결표(`e11-tilde-assign.sh`) | `bash` · `dash` · `bash --posix` | 인자 자리의 `x=~/bin` 만 bash 기본 모드가 바꿈 | 「더 들어가면」 |
| 셸을 두 번 지나는 글(`e12-layers.sh` · `e13-eval.sh`) | 〃 | `inner` / `outer` · `eval` 이 값 속 명령을 실행 | 정리 글 「어디서 틀리나」 5 |

**구현 · 환경에 달린 항목**(다시 찍을 자리)

| 항목 | 무엇에 달렸나 |
|---|---|
| 중괄호 확장을 하는가 | **셸**(bash 는 함 · dash 는 안 함) |
| `$'…'` 을 읽는가 | **셸과 판**(dash 0.5.12 는 안 읽음) |
| 인자 자리의 `x=~/bin` | **bash 의 모드**(기본 / POSIX) |
| 맞는 것이 없는 패턴 | **bash 의 선택**(`nullglob` · `failglob`) |
| 패턴이 바뀐 결과와 그 차례 | **폴더의 파일과 로캘** |
| 오류 문구 | **셸과 로캘** |

## 실행 환경

이 파일의 출력은 **bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS** 에서 `LC_ALL=C` 로 2026-12-23 에 실제로 돌려 받은 것이고 고친 글자가 없다. 스크립트마다 빈 폴더 `w/` 를 새로 만든 뒤 돌렸다.\
★ **근거로 읽을 항목** — 인자의 수와 인자의 글자 · 종료 상태. **근거로 읽지 않을 항목** — 오류 문구의 글자(셸마다 다르다) · 패턴이 바뀐 파일 이름(폴더마다 다르다).
