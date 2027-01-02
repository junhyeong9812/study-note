# config-formats/06 — .env 파일과 치환 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 갈래는 설정 파일에 쓰는 글 형식의 **문법과 함정**을 다룬다. 06번인 이 주제는 `KEY=value` 줄을 모아 둔 **`.env` 파일**(env 파일 · dotenv 파일)과, 그 값 안의 `$이름` 을 다른 값으로 바꿔 넣는 **치환**(interpolation)이다.
앞의 [`05`](../05-regex-dialects-pcre-re2-posix/2-summary.md) 는 같은 패턴을 읽는 방언이 여럿이고 어느 방언인지 패턴에 적혀 있지 않다는 것을 보였다. `.env` 는 한 걸음 더 나간다 — **표준이 아예 없고**, 읽는 프로그램마다 자기 문법을 갖는다. 01 ~ 04번의 JSON · YAML · TOML 에는 견줄 명세라도 있었다.
물음은 셋이다 — **이 파일은 누가 읽는가. 따옴표 · `#` · 백슬래시 · `$` 를 그 독자는 글자로 두는가 기호로 읽는가. 같은 이름이 환경에 이미 있으면 어느 쪽이 남는가.** 이 갈래의 마지막 주제다.

환경 변수가 프로세스에 어떻게 건네지는가는 [`cs/os/41`](../../../cs/os/41-shell-pipes-and-process-environment/2-summary.md) 이, 설정을 왜 환경 변수로 넣는가와 비밀값을 이미지에 넣지 않는 법은 [`cs/software-design/48`](../../../cs/software-design/48-configuration-and-12factor/2-summary.md) 이 다뤘다. 여기는 **파일의 글자가 어떤 값이 되는가**만 본다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준 보장** | POSIX.1-2024 가 정한 것 — 환경 변수(XBD 8장)와 셸(`.` · `set -a` · 인용 · 매개변수 확장). `.env` 라는 파일 형식의 표준은 없다 | 표준 원문 인용 |
| **구현(읽는 프로그램)** | Docker Compose(Compose 명세와 compose-go) · `docker run --env-file`(docker/cli) · systemd · python-dotenv · dotenv(npm) · Node.js 가 문서에 적은 것과 그렇게 하는 것 | 그 프로그램의 문서와 소스 + 실행 출력 |
| **이 PC의 관찰** | 이 판에서 이번에 본 것. 문서에서 근거를 찾지 못한 동작 | 실행 출력 |

## 이 판

```text
===== 명령: bash versions.sh =====
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
compose-go v2.17.0 (dotenv · cli) — the version Docker Compose v5.8.1 pins in its go.mod
docker/cli v29.10.1 (pkg/kvfile)
systemd 255 (255.4-1ubuntu8.19)
python-dotenv 1.2.5 / Python 3.12.3
dotenv (npm) 18.0.10 / Node v18.19.1
go version go1.27.1 linux/amd64
Ubuntu 24.04.5 LTS / LC_ALL=C.UTF-8
```

독자는 여섯이다. `bash` 는 `set -a; . 파일` 로 읽었다. `compose-go dotenv` 는 Docker Compose 가 env 파일을 읽는 데 쓰는 Go 라이브러리를, `docker --env-file` 은 docker/cli 의 `pkg/kvfile` 을 작은 Go 프로그램에서 직접 부른 것이다 — **`docker` 명령은 돌리지 않았다.** `systemd` 는 `systemd-run --user` 에 `EnvironmentFile=` 을 주었고, `python-dotenv` 는 `dotenv_values()`, `node dotenv` 는 `dotenv.parse()` 다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 같은 독자 · 같은 판이 같은 파일에서 읽은 값 | 달라지지 않음 | 파일과 환경이 같으면 같다 |
| 치환이 넣는 값 | **읽기 전의 환경에 따라 다르다** | (6) · (7)절 — 이 글은 환경을 비우고 적은 것만 넣었다 |
| bash 가 읽은 `$$` | 달라진다 | 셸의 프로세스 번호다. 출력에는 `<PID>` 로 적었다 |
| 독자의 판 | **판에 따라 다르다** | 표준이 없어 라이브러리가 판을 올리며 문법을 바꿀 수 있다((3)절) |

출력의 줄은 같은 파일을 여러 독자에게 주고, 저마다 **그 키가 어떤 값이 됐는지**를 파이썬의 `repr` 로 찍은 것이다(`'a\nb'` 의 `\n` 은 줄바꿈 한 글자, `'a\\nb'` 는 백슬래시와 `n` 두 글자다). 키가 생기지 않았으면 `(not set)`, 파일을 거절하면 `ERR` 와 오류의 첫 줄, 경고나 표준 오류의 첫 줄은 괄호 안에 적었다. `FILE` 은 읽은 파일의 경로다.

## 한눈에 — 쉽게 말하면

**`.env` 는 형식이 아니라 관례다. `KEY=value` 라는 겉모습만 같고, 따옴표를 벗기는가 · `#` 뒤를 버리는가 · `\n` 을 줄바꿈으로 바꾸는가 · `$` 를 치환하는가는 읽는 프로그램이 정한다. 그래서 한 파일을 두 프로그램이 읽으면 오류 없이 다른 값이 된다. 셸로 읽으면(`source`) 그 파일은 자료가 아니라 실행되는 프로그램이다.**

| 비유 | 실체 |
|---|---|
| 양식 없이 "이름: 값"만 적은 쪽지. 받는 사람마다 따옴표와 메모를 다르게 읽는다 | `.env` — 표준이 없고 독자마다 문법이 있다 |
| 쪽지의 "○○ 참조"를 찾아 채워 넣는 사람과 글자 그대로 옮기는 사람 | 치환 — `$이름` 을 값으로 바꾸는 독자와 글자로 두는 독자 |
| 쪽지를 읽으라고 줬더니 적힌 대로 행동하는 사람 | 셸의 `source` — 파일을 명령으로 실행한다 |

> **치환**(interpolation · variable expansion) — 값 안의 `$이름` · `${이름}` 을 그 이름의 값으로 바꿔 넣는 일.\
> 예: `BASE=/srv` 뒤의 `DIR=${BASE}/data` 가 `/srv/data` 가 된다.

## 이 주제가 답하려는 질문

1. `.env` 의 문법은 무엇이 정하고, 같은 줄이 독자마다 달라지는 자리(따옴표 · `#` · 빈칸 · 백슬래시 · 여러 줄)는 어디인가.
2. `$` 를 치환하는 독자는 누구이고, 셸의 `${…}` 꼴 가운데 어디까지를 받는가. 받지 않는 꼴은 거절되는가 다른 값이 되는가.
3. 같은 이름이 환경에 이미 있을 때 파일과 환경 가운데 무엇이 남는가. Compose 가 env 파일을 읽는 두 자리는 무엇이 다른가.

## 동작 방식

### (1) `.env` 에는 표준이 없다 — 읽는 프로그램이 문법을 정한다

```text
===== 명령: python3 e1-readers.py =====
file:
  | A=plain
  | B=two words
  | C="x y"
  bash (set -a; .)  : A='plain'  B=(not set)  C='x y'   (FILE: line 2: words: command not found)
  compose-go dotenv : A='plain'  B='two words'  C='x y'
  docker --env-file : A='plain'  B='two words'  C='"x y"'
  systemd           : A='plain'  B='two words'  C='x y'
  python-dotenv     : A='plain'  B='two words'  C='x y'
  node dotenv       : A='plain'  B='two words'  C='x y'
line: A = spaced
  bash (set -a; .)  : (not set)   (FILE: line 1: A: command not found)
  compose-go dotenv : 'spaced'
  docker --env-file : ERR invalid env file (FILE): variable 'A ' contains whitespaces
  systemd           : 'spaced'
  python-dotenv     : 'spaced'
  node dotenv       : 'spaced'
(exit 0)
```

- ★ **`.env` 라는 형식을 정한 표준은 없다.** 독자들의 문서가 그렇게 적는다. python-dotenv: "The format is not formally specified and still improves over time." Node.js: "there is no formal specification for it, therefore Node.js defines its own specification". POSIX 가 정한 것은 환경 변수와 셸뿐이다.
- 그래서 **독자마다 문법이 있다.** 값 안에 빈칸이 있는 `B=two words` 를 다섯 독자는 값 `two words` 로 읽었고, bash 는 "`B=two` 를 환경에 넣고 `words` 라는 명령을 실행하라"로 읽었다(`command not found`). `B` 는 남지 않았다.
- ★ **셸에게 그 파일은 자료가 아니라 프로그램이다.** `.` (`source`)를 표준은 이렇게 적는다 — 파일의 내용을 낱말로 나누고 문법으로 읽어 "execute the resulting commands in the current environment". 인용과 확장의 규칙은 [`shell/02`](../../shell/syntax/02-quoting-and-expansion-order/2-summary.md) 가 다뤘고, 이 꼴에서 난 사고의 카드가 [`issue/shell/quoting-expansion-layers`](../../../issue/shell/quoting-expansion-layers/2-summary.md) 다.
- **`=` 둘레의 빈칸**(`A = spaced`)은 compose-go · systemd · python-dotenv · dotenv 가 받았다. docker/cli 는 **파일 전체를 거절했고**(키에 빈칸), bash 는 `A` 라는 명령을 찾았다. 오류가 나는 독자가 있는 줄은 그나마 낫다 — 아래 절들은 오류 없이 값이 달라지는 자리다.
- 키의 글자도 독자마다 다르다. 표준의 유틸리티가 쓰는 이름은 대문자 · 숫자 · 밑줄이다(XBD 8.1 "consist solely of uppercase letters, digits, and the `<underscore>`"). `a.b-c=1` 을 compose-go · docker/cli · python-dotenv · dotenv 는 받았고 bash 와 systemd 는 받지 않았다(`v-more.py`).

### (2) ★ 따옴표 — 벗기는 독자와 값의 글자로 두는 독자

```text
===== 명령: python3 e2-quotes.py =====
file:
  | A='x y'
  | B=a"b"c
  | C={"k":1}
  bash (set -a; .)  : A='x y'  B='abc'  C='{k:1}'
  compose-go dotenv : A='x y'  B='a"b"c'  C='{"k":1}'
  docker --env-file : A="'x y'"  B='a"b"c'  C='{"k":1}'
  systemd           : A='x y'  B='a"b"c'  C='{"k":1}'
  python-dotenv     : A='x y'  B='a"b"c'  C='{"k":1}'
  node dotenv       : A='x y'  B='a"b"c'  C='{"k":1}'
line: A="x" y
  bash (set -a; .)  : (not set)   (FILE: line 1: y: command not found)
  compose-go dotenv : 'x'
  docker --env-file : '"x" y'
  systemd           : 'xy'
  python-dotenv     : (not set)   (python-dotenv could not parse statement starting at line 1)
  node dotenv       : '"x" y'
(exit 0)
```

- ★ **`docker run --env-file` 은 따옴표를 벗기지 않는다.** 소스의 문서 주석: "no interpolation, substitution or escaping is supported, and quotes are considered part of the key or value." `A='x y'` 의 값이 따옴표까지 다섯 글자(`'x y'`)다. 나머지 다섯은 양 끝의 따옴표를 벗겼다.
- 그래서 **Compose 의 `env_file` 에서 잘 돌던 파일을 `docker run --env-file` 에 주면** 비밀번호와 주소에 따옴표가 붙은 채 컨테이너에 들어간다. 오류는 없고 접속이 실패한 뒤에야 안다.
- **값 가운데의 따옴표**(`B=a"b"c`)는 bash 만 벗겼다(`abc`). 셸에서 따옴표는 값의 어디에 있든 인용이다. docker/cli 는 어디에 있든 글자이고, 나머지 넷은 값의 **맨 앞**에 있을 때만 따옴표로 본다(systemd 설명서: "quotes after the first non-whitespace character are preserved").
- 그래서 따옴표 없이 적은 JSON(`C={"k":1}`)이 bash 에서 `{k:1}` 이 된다. 다섯 독자는 글자 그대로 두었다.
- **닫는 따옴표 뒤에 글자가 남으면**(`A="x" y`) 여섯이 다섯 가지로 갈렸다 — compose-go 는 `x`, systemd 는 `xy`, docker/cli 와 dotenv 는 따옴표까지 `"x" y`, python-dotenv 는 그 줄을 읽지 못한다며 경고하고 건너뛰었고, bash 는 `y` 를 실행하려 했다. docker/cli 와 bash 의 결과는 앞의 규칙 그대로이고, 나머지 넷의 문서에서는 이런 줄을 어떻게 읽는지 적은 문장을 찾지 못했다.

### (3) ★ `#` · 빈칸 · `export` — 어디까지가 값인가

```text
===== 명령: python3 e3-comments.py =====
file:
  | A=abc#def
  | B=abc #def
  | C="abc #def"
  bash (set -a; .)  : A='abc#def'  B='abc'  C='abc #def'
  compose-go dotenv : A='abc#def'  B='abc'  C='abc #def'
  docker --env-file : A='abc#def'  B='abc #def'  C='"abc #def"'
  systemd           : A='abc#def'  B='abc #def'  C='abc #def'
  python-dotenv     : A='abc#def'  B='abc'  C='abc #def'
  node dotenv       : A='abc'  B='abc'  C='abc #def'
line: export A=1
  bash (set -a; .)  : '1'
  compose-go dotenv : '1'
  docker --env-file : ERR invalid env file (FILE): variable 'export A' contains whitespaces
  systemd           : (not set)
  python-dotenv     : '1'
  node dotenv       : '1'
(exit 0)
```

- ★ **값 안의 `#` 가 주석이 되는 조건이 독자마다 다르다.** dotenv(npm)는 따옴표 밖의 `#` 부터 버린다(README: "`#` marks the beginning of a comment (unless when the value is wrapped in quotes)") — `abc#def` 가 `abc` 가 됐다. compose-go · python-dotenv · bash 는 **빈칸 뒤의** `#` 만 주석으로 본다(Compose 문서: "Inline comments for unquoted values must be preceded with a space."). docker/cli 와 systemd 는 줄 가운데의 `#` 를 주석으로 보지 않는다 — `abc #def` 가 통째로 값이다.
- compose-go 의 "빈칸 뒤"는 스페이스 한 글자에 바로 이어진 `#` 다. 탭 뒤의 `#` 는 값에 남았고, 값 없이 메모만 적은 `A= #def` 는 `#def` 라는 값이 됐다. bash · python-dotenv · dotenv 는 두 줄에서 모두 `#` 부터 버렸다.
- **비밀번호에 `#` 가 들면** 독자에 따라 뒤가 잘린다. 오류가 없다. 따옴표로 감싸면 여섯 가운데 다섯이 같은 값을 읽고(`C`), docker/cli 에서는 따옴표가 값에 든다((2)절) — 여섯이 모두 같게 읽는 꼴은 `#` 를 값에 넣지 않는 것뿐이다.
- dotenv 의 이 규칙은 **판에 따라 다르다.** README 는 "This is a breaking change from `>= v15.0.0` and on"이라 적는다. 표준이 없으니 라이브러리의 판을 올리면 같은 파일의 값이 바뀔 수 있다.
- **줄 앞의 `export`** 는 셸로도 읽을 수 있게 하는 관례다. python-dotenv("Lines can start with the `export` directive, which does not affect their interpretation") · compose-go · dotenv 는 그 낱말을 건너뛴다. docker/cli 는 `export A` 를 키로 보아 **파일을 거절했고**, systemd 는 `A` 를 만들지 않은 채 유닛을 띄웠다(저널에 `Ignoring invalid environment assignment` 한 줄이 남는다).
- 값 뒤의 빈칸은 docker/cli 만 값에 넣는다("Whitespace in values (including leading and trailing) is preserved"). 눈에 보이지 않는 글자가 값의 끝에 붙는다(`v-more.py`).

### (4) 백슬래시와 여러 줄 — 큰따옴표 안에서만, 그것도 독자마다

```text
===== 명령: python3 e4-escapes.py =====
file:
  | A="a\nb"
  | B='a\nb'
  | C=a\nb
  | D="C:\temp\new"
  bash (set -a; .)  : A='a\\nb'  B='a\\nb'  C='anb'  D='C:\\temp\\new'
  compose-go dotenv : A='a\nb'  B='a\\nb'  C='a\\nb'  D='C:\temp\new'
  docker --env-file : A='"a\\nb"'  B="'a\\nb'"  C='a\\nb'  D='"C:\\temp\\new"'
  systemd           : A='a\\nb'  B='a\\nb'  C='anb'  D='C:\\temp\\new'
  python-dotenv     : A='a\nb'  B='a\\nb'  C='a\\nb'  D='C:\temp\new'
  node dotenv       : A='a\nb'  B='a\\nb'  C='a\\nb'  D='C:\\temp\new'
file:
  | A="l1
  | l2"
  | B=after
  bash (set -a; .)  : A='l1\nl2'  B='after'
  compose-go dotenv : A='l1\nl2'  B='after'
  docker --env-file : A='"l1'  B='after'
  systemd           : A='l1\nl2'  B='after'
  python-dotenv     : A='l1\nl2'  B='after'
  node dotenv       : A='l1\nl2'  B='after'
(exit 0)
```

- ★ **큰따옴표 안의 `\n` 을 줄바꿈으로 바꾸는 독자는 compose-go · python-dotenv · dotenv 다.** bash 와 systemd 는 백슬래시와 `n` 두 글자로 둔다 — 셸의 큰따옴표 안에서 백슬래시는 `$` · `` ` `` · `"` · `\` · 줄바꿈 앞에서만 뜻이 있다(XCU 2.2.3). systemd 설명서도 같게 적는다("A backslash followed by any other character is ignored; both the backslash and the following character are preserved verbatim").
- 그래서 **여러 줄짜리 값(인증서 · 키)을 `"…\n…"` 로 적으면** Compose 와 파이썬에서는 줄바꿈이고, systemd 와 셸에서는 글자 `\n` 이다.
- ★ **바꾸는 독자끼리도 폭이 다르다.** 윈도 경로 `"C:\temp\new"` 에서 compose-go 와 python-dotenv 는 `\t` 를 탭으로, `\n` 을 줄바꿈으로 바꿨다(`\r` 도 바꾼다). dotenv 는 `\n` 과 `\r` 만 바꾼다("double quoted values expand new lines") — `\t` 는 남았다. 경로가 오류 없이 깨진다.
- **작은따옴표 안의 `\n` 은 여섯 모두 글자로 두었다**(`B`). 백슬래시가 든 값은 작은따옴표로 적는다. 다만 작은따옴표 안에서도 `\\` 와 `\'` 는 푸는 독자가 있다(python-dotenv 의 README: "in single-quoted values: `\\`, `\'`").
- **따옴표 없는 값의 백슬래시**(`C=a\nb`)는 bash 와 systemd 가 백슬래시를 지우고 `anb` 로, 나머지 넷이 글자 그대로 읽었다.
- ★ **따옴표 안의 진짜 줄바꿈**은 다섯 독자가 한 값으로 읽었다. docker/cli 는 줄 단위다("neither key, nor value, can contain newlines") — `A` 는 따옴표 하나가 붙은 첫 줄(`"l1`)이 됐고, 둘째 줄 `l2"` 은 `=` 없는 키로 읽혀 **오류 없이 사라졌다.** 뒤의 줄에 빈칸이 있으면(`-----END CERTIFICATE-----`) 키에 빈칸이 있는 것이 되어 파일을 거절한다.

### (5) ★ `$` — 누가 치환하는가

```text
===== 명령: python3 e5-dollar.py =====
file:
  | BASE=/srv
  | A=$BASE/data
  | B=${BASE}/data
  | C='${BASE}/data'
  bash (set -a; .)  : A='/srv/data'  B='/srv/data'  C='${BASE}/data'
  compose-go dotenv : A='/srv/data'  B='/srv/data'  C='${BASE}/data'
  docker --env-file : A='$BASE/data'  B='${BASE}/data'  C="'${BASE}/data'"
  systemd           : A='$BASE/data'  B='${BASE}/data'  C='${BASE}/data'
  python-dotenv     : A='$BASE/data'  B='/srv/data'  C='/srv/data'
  node dotenv       : A='$BASE/data'  B='${BASE}/data'  C='${BASE}/data'
file:
  | P1=pa$$word
  | P2=a$b
  | P3='a$b'
  | P4=$(echo ran)
  bash (set -a; .)  : P1='pa<PID>word'  P2='a'  P3='a$b'  P4='ran'
  compose-go dotenv : P1='pa$word'  P2='a'  P3='a$b'  P4='$(echo ran)'   (warning: The "b" variable is not set. Defaulting to a blank string.)
  docker --env-file : P1='pa$$word'  P2='a$b'  P3="'a$b'"  P4='$(echo ran)'
  systemd           : P1='pa$$word'  P2='a$b'  P3='a$b'  P4='$(echo ran)'
  python-dotenv     : P1='pa$$word'  P2='a$b'  P3='a$b'  P4='$(echo ran)'
  node dotenv       : P1='pa$$word'  P2='a$b'  P3='a$b'  P4='$(echo ran)'
(exit 0)
```

- ★ **치환하는 독자는 셋이다 — bash, compose-go, python-dotenv.** docker/cli · systemd · dotenv(npm)는 `$` 를 글자로 둔다. dotenv 의 README 는 치환이 필요하면 다른 도구(dotenvx · dotenv-expand)를 쓰라고 적는다.
- ★ **셋이 받는 꼴이 다르다.** 중괄호 없는 `$BASE` 를 bash 와 compose-go 는 바꿨고 python-dotenv 는 글자로 두었다 — python-dotenv 는 `${…}` 만 본다(소스: "Split a value into literals and `${name}` or `${name:-default}` variables").
- ★ **작은따옴표가 치환을 막는가도 다르다.** bash 와 compose-go 는 막는다(Compose 문서: "Single-quoted (`'`) values are used literally."). **python-dotenv 는 작은따옴표 안의 `${BASE}` 도 바꿨다**(`C`). README 는 이 자리를 적지 않는다 — 이 PC의 관찰이다.
- ★★ **비밀번호의 `$` 가 말없이 사라진다.** `P2=a$b` 는 bash 와 compose-go 에서 `a` 가 됐다 — `b` 라는 변수가 없어 빈 글이 들어갔다. compose-go 는 경고를 남겼고 bash 는 아무 말이 없다. `P1=pa$$word` 의 `$$` 는 bash 에서 셸의 프로세스 번호, compose-go 에서 `$` 한 글자다(Compose 명세: "You can use a `$$` (double-dollar sign) when your configuration needs a literal dollar sign").
- **`$` 뒤가 숫자일 때도 갈린다.** bash 는 `$1` 을 첫째 위치 매개변수로 읽는다 — 숫자 한 글자만 이름이고(`$12` 는 `$1` 뒤에 글자 `2`) 인자가 없으면 빈 글이다. `p@ss$1x` 가 `p@ssx` 가 됐다. compose-go 는 변수 이름이 숫자로 시작할 수 없어(Compose 명세: `[_a-z][_a-z0-9]*`) 글자로 둔다.
- ★★ **bash 는 명령도 실행한다.** `P4=$(echo ran)` 이 bash 에서 `ran` 이 됐다 — 파일에 적힌 명령이 읽는 사람의 권한으로 돈다. 나머지 다섯은 글자 그대로 두었다. 남이 준 `.env` 를 `source` 하는 것은 남이 준 스크립트를 실행하는 것이다.
- **`$` 가 든 값은 작은따옴표로 적는다**(`P3` 는 다섯 독자에서 `a$b` 다). docker/cli 에는 따옴표 없이 적는다 — 그 독자는 치환도 하지 않고 따옴표도 벗기지 않는다. **여섯이 모두 같게 읽는 한 가지 꼴은 없다.**

### (6) `${…}` 의 꼴 — 셸의 것 가운데 어디까지 있는가

```text
===== 명령: python3 e6-forms.py =====
--- X is not set ---
file:
  | A=${X:-d}
  | B=${X-d}
  | C=${X:+alt}
  bash (set -a; .)  : A='d'  B='d'  C=''
  compose-go dotenv : A='d'  B='d'  C=''
  python-dotenv     : A='d'  B=''  C='${X:+alt}'
--- X is set to the empty string ---
  environment before reading: X=
  bash (set -a; .)  : A='d'  B=''  C=''
  compose-go dotenv : A='d'  B=''  C=''
  python-dotenv     : A=''  B=''  C='${X:+alt}'
--- X is set to v ---
  environment before reading: X=v
  bash (set -a; .)  : A='v'  B='v'  C='alt'
  compose-go dotenv : A='v'  B='v'  C='alt'
  python-dotenv     : A='v'  B=''  C='${X:+alt}'
--- a required value, X is not set ---
line: A=${X:?need X}
  bash (set -a; .)  : ERR FILE: line 1: X: need X
  compose-go dotenv : ERR failed to read FILE: required variable X is missing a value: need X
  python-dotenv     : '${X:?need X}'
(exit 0)
```

- 셸의 기본값 꼴 넷과 콜론의 뜻(콜론이 있으면 "없음 또는 빈 값", 없으면 "없음"만 본다)은 [`shell/05`](../../shell/syntax/05-variables-arrays-and-parameter-expansion/2-summary.md) (3)절이 다뤘다. 여기서 볼 것은 **다른 독자가 그 가운데 어디까지 흉내 내는가**다.
- **compose-go 는 `:-` · `-` · `:?` · `?` · `:+` · `+` 를 받고** 이 세 꼴에서 bash 와 값이 같았다. 그 밖의 셸 꼴은 받지 않는다(Compose 명세: "Other extended shell-style features, such as `${VARIABLE/foo/bar}`, are not supported by Compose") — `${X:=d}` 와 `${X/a/b}` 는 `Invalid template` 로 **거절했다**(`v-more.py`).
- ★ **python-dotenv 는 `${이름}` 과 `${이름:-기본값}` 뿐이다.** 그리고 그 `:-` 는 셸의 것과 다르다 — `X` 가 **빈 값**일 때 셸과 compose-go 는 기본값 `d` 를, python-dotenv 는 빈 글을 넣었다. 콜론이 있어도 "없음"만 본다.
- ★★ **python-dotenv 는 모르는 꼴을 거절하지 않는다.** `${X-d}` 는 `X-d` 라는 이름의 변수로 읽혀, `X` 에 `v` 가 들어 있어도 **빈 글**이 됐다. `${X:+alt}` 와 `${X:?need X}` 는 글자 그대로 남았다. 어느 쪽도 오류나 경고가 없다. 05번의 갈림과 같다 — 없는 꼴을 거절하는 독자와 다른 뜻으로 읽는 독자가 있다.
- `${X:?…}` 는 bash 와 compose-go 에서 **읽기를 멈춘다.** 꼭 있어야 하는 값을 빠뜨린 것을 띄우기 전에 알 수 있는 꼴이다.
- **치환은 위에서 아래로 한 번 읽는다.** `A=${B}` 를 `B=1` 보다 앞에 적으면 세 독자 모두 `A` 가 빈 글이었다(`v-more.py`). 없는 변수는 오류가 아니라 빈 글이다(Compose 명세: "it displays a warning and substitutes the variable with an empty string").

### (7) ★ 이미 환경에 있는 값 — 파일이 이기는가, 환경이 이기는가

```text
===== 명령: python3 e7-precedence.py =====
file:
  | TAG=from-file
  | IMG=app:${TAG}
  environment before reading: TAG=from-env
  bash (set -a; .)                    : TAG='from-file'  IMG='app:from-file'
  compose-go dotenv (the file's map)  : TAG='from-file'  IMG='app:from-env'
  python-dotenv load_dotenv()         : TAG='from-env'  IMG='app:from-env'
  python-dotenv override=True         : TAG='from-file'  IMG='app:from-file'
  node dotenv config()                : TAG='from-env'  IMG='app:${TAG}'
  node dotenv override: true          : TAG='from-file'  IMG='app:${TAG}'
  systemd (Environment=TAG=from-unit) : TAG='from-file'  IMG='app:${TAG}'
--- a key with no '=' and a key with an empty value ---
file:
  | A
  | B=
  environment before reading: A=from-env B=from-env
  bash (set -a; .)  : A='from-env'  B=''   (FILE: line 1: A: command not found)
  compose-go dotenv : A='from-env'  B=''
  docker --env-file : A='from-env'  B=''
  python-dotenv     : A=None  B=''
  node dotenv       : A=(not set)  B=''
(exit 0)
```

- ★ **라이브러리는 기본으로 환경을 이기지 않는다.** python-dotenv 의 `load_dotenv()` 는 이미 있는 변수를 덮지 않고(`override=False` 가 기본), dotenv 도 같다("By default, we will never modify any environment variables that have already been set"). Node.js 의 `--env-file` 도 같다고 문서가 적는다("the value from the environment takes precedence" — 이 PC 의 Node 18 에는 그 옵션이 없어 **돌리지 않음**). `.env` 를 고쳤는데 값이 안 바뀌는 흔한 까닭이다 — 파이썬 쪽의 쓰는 법은 [`playground/python/…/11-config-management`](../../../playground/python/python-patterns/11-config-management/2-summary.md) 가 다뤘다.
- ★ **셸의 `source` 와 systemd 는 파일이 이긴다.** 셸에서 `TAG=from-file` 은 대입이라 앞의 값을 덮는다. systemd 는 설명서가 그렇게 정한다("Settings from these files override settings made with Environment=").
- ★ **치환이 보는 값도 같은 차례를 따른다.** `IMG=app:${TAG}` 가 `load_dotenv()` 에서는 환경의 값으로, `override=True` 에서는 파일의 값으로 채워졌다(README 의 두 목록이 그 차례다). compose-go 는 파일의 `TAG` 를 제 지도에 담으면서도 **치환에는 환경의 값을 썼다**(`app:from-env`) — Compose 는 치환에서 셸의 환경을 env 파일보다 앞에 둔다((8)절).
- **`=` 없는 키**(`A`)는 독자마다 뜻이 다르다. compose-go 와 docker/cli 는 **환경에서 가져온다**(docker 문서: 그런 줄은 "takes the value from the local environment") — 환경에도 없으면 만들지 않는다(`v-more.py`). python-dotenv 의 `dotenv_values` 는 `None` 을 주고, dotenv 는 그 줄을 건너뛰며, systemd 는 무시한다("lines without an = separator … will be ignored"). bash 는 `A` 라는 명령을 실행하려 했다 — 출력의 `from-env` 는 파일이 아니라 물려받은 환경의 값이다.
- **`B=` 은 여섯 모두 빈 값**이다. "없음"과 "빈 값"은 (6)절의 기본값 꼴에서 갈린다.
- `set -a` 없이 `. 파일` 만 하면 값은 셸 변수일 뿐 자식 프로세스에 가지 않는다(`v-more.py`). `set -a` 가 대입마다 내보내기 속성을 붙인다("the export attribute shall be set for the variable").

### (8) ★ Compose 는 두 자리에서 읽는다 — `.env` 와 `env_file`

```text
===== 명령: python3 e8-compose.py =====
--- .env ---
TAG=1.5
TOKEN=from-dotenv
--- app.env ---
MODE=from-env-file
LEVEL=info
PW=a$b
--- compose.yaml ---
services:
  web:
    image: "app:${TAG}"
    env_file:
      - app.env
    environment:
      MODE: from-compose
      URL: "http://${SITE:-localhost}/"
    command: ["sh", "-c", "echo $$HOME ${LEVEL}"]
--- load the project; environment before: (none of these names) ---
level=warning msg="The \"LEVEL\" variable is not set. Defaulting to a blank string."
level=warning msg="The \"b\" variable is not set. Defaulting to a blank string."
level=warning msg="The \"b\" variable is not set. Defaulting to a blank string."
service web
  image   : app:1.5
  command : ["sh" "-c" "echo $HOME "]
  env     : LEVEL="info"
  env     : MODE="from-compose"
  env     : PW="a"
  env     : URL="http://localhost/"
--- load the project; environment before: TAG=2.0 (image line only) ---
  image   : app:2.0
(exit 0)
```

- ★ **프로젝트 폴더의 `.env` 는 `compose.yaml` 의 `${…}` 를 채우는 데 쓴다.** `image: "app:${TAG}"` 가 `app:1.5` 가 됐다. 그 값은 **컨테이너에 들어가지 않는다** — `TOKEN` 이 서비스의 환경에 없다. Compose 문서도 셸의 환경과 `.env` 를 두고 "they don't result in a variable in the container by itself"라 적는다.
- ★ **서비스의 `env_file:` 은 컨테이너의 환경을 채운다.** `app.env` 의 `LEVEL` 이 컨테이너에 들어갔다. 그 값은 **`compose.yaml` 의 치환에는 쓰이지 않는다** — `command` 의 `${LEVEL}` 은 경고와 함께 빈 글이 됐다. 이름이 비슷한 두 파일이 서로 다른 일을 한다.
- **같은 이름이면 `environment` 가 `env_file` 을 이긴다**(`MODE` 는 `from-compose`. 명세: "values set by `environment` have precedence").
- ★ **치환에서는 셸의 환경이 `.env` 를 이긴다.** `TAG=2.0` 을 환경에 두고 읽으니 `app:2.0` 이 됐다. 문서가 적은 차례의 첫째가 "Variables from your shell environment"다. 터미널에 남아 있던 `export` 하나가 배포하는 이미지의 판을 바꾼다.
- **`env_file` 의 값도 치환된다.** `PW=a$b` 가 컨테이너에 `a` 로 들어갔다((5)절). 글자 그대로 넣으려면 작은따옴표로 감싸거나 그 파일에 `format: raw` 를 적는다(명세: "This let you pass values as-is including quotes and `$` signs"). Compose 소스의 주석은 그것을 "the same parser used by docker run --env-file"이라 적는다 — 따옴표도 벗기지 않는다는 뜻이다. `format: raw` 는 **돌리지 않음**(compose-go 만으로는 그 꼴이 등록되지 않는다).
- **`environment` 에 이름만 적은 변수**(`- NAME`)는 Compose 를 띄운 쪽에서 값을 가져온다 — 셸의 환경이 먼저이고("Host OS value takes precedence and is replicated into the container's environment") 없으면 `.env` 의 값이다(문서의 표 10 · 11줄).
- `compose.yaml` 안에서 글자 `$` 는 `$$` 로 적는다. `$$HOME` 이 `$HOME` 으로 컨테이너의 셸에 건네졌다.

## 문법 — 형태와 규칙

| 형태 | bash `.` | compose-go | docker/cli | systemd | python-dotenv | dotenv(npm) |
|---|---|---|---|---|---|---|
| 양 끝의 따옴표 | 벗긴다(가운데 것도) | 벗긴다 | **값에 든다** | 벗긴다 | 벗긴다 | 벗긴다 |
| `a #b` | `a` | `a` | `a #b` | `a #b` | `a` | `a` |
| `a#b` | `a#b` | `a#b` | `a#b` | `a#b` | `a#b` | **`a`** |
| `"…\n…"` | 글자 | 줄바꿈 | 글자 | 글자 | 줄바꿈 | 줄바꿈 |
| `$X` · `${X}` | 치환 | 치환 | 글자 | 글자 | `${X}` 만 | 글자 |
| `'${X}'` | 글자 | 글자 | 글자 | 글자 | **치환** | 글자 |
| `$(…)` | **실행** | 글자 | 글자 | 글자 | 글자 | 글자 |
| `export K=v` | 받는다 | 받는다 | 거절 | 키가 안 생긴다 | 받는다 | 받는다 |
| 환경에 이미 있는 이름 | 파일이 이긴다 | 치환은 환경이 먼저 | 해당 없음 | 파일이 이긴다 | 환경(기본) | 환경(기본) |

## 어디서 틀리나

### 1. ★ 한 독자에서 돌던 `.env` 를 다른 독자에게 준다

- Compose 의 `env_file` 에서 돌던 `DB_URL="…"` 을 `docker run --env-file` 에 주면 따옴표가 값에 든다((2)절). systemd 의 `EnvironmentFile=` 에 주면 `\n` 이 글자로 남고 `export` 줄이 사라진다((3) · (4)절). 어느 쪽도 오류가 없다.
- 옮기기 전에 읽을 프로그램의 문서에서 따옴표 · 주석 · 치환을 찾고, 그 프로그램으로 읽은 값을 찍어 본다(`docker compose config` · `systemd-run --user --pipe -p EnvironmentFile=파일 env` · `dotenv_values()`). `systemctl show -p Environment` 는 `Environment=` 의 값만 보이고 파일에서 읽은 값은 보이지 않는다.

### 2. ★★ 비밀번호를 따옴표 없이 적는다 · `.env` 를 `source` 한다

- `#` 뒤가 잘리고((3)절) `$` 뒤가 빈 글이 된다((5)절). 오류가 없어 "비밀번호가 틀렸다"로만 드러난다. 작은따옴표로 감싼다.
- `source` 는 파일을 실행한다. 빈칸이 든 값은 명령이 되고 `$(…)` 는 돈다((1) · (5)절). 자료로 읽으려면 그 형식의 파서로 읽는다.

### 3. `.env` 를 고쳤는데 값이 그대로다 · 컨테이너에 값이 없다

- 같은 이름이 환경에 이미 있으면 라이브러리는 파일의 값을 쓰지 않는다((7)절). Compose 의 치환도 셸의 환경이 먼저다((8)절).
- Compose 의 `.env` 에 적은 값은 컨테이너에 들어가지 않는다. `environment` 나 `env_file` 로 건네야 한다((8)절).

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| `.` 은 파일을 명령으로 읽어 지금의 환경에서 실행한다 · `set -a` 는 대입마다 내보내기 속성을 붙인다 | **표준 보장(POSIX)** | XCU 2장의 `dot` · `set` |
| 큰따옴표 안의 백슬래시는 `$` · `` ` `` · `"` · `\` · 줄바꿈 앞에서만 뜻이 있다 · 작은따옴표 안은 모두 글자다 | **표준 보장(POSIX)** | XCU 2.2.2 · 2.2.3 |
| 표준의 유틸리티가 쓰는 환경 변수 이름은 대문자 · 숫자 · 밑줄이다 | **표준 보장(POSIX)** | XBD 8.1 |
| `.env` 형식의 표준은 없다 | **구현(문서가 그렇게 적는다)** | python-dotenv README · Node.js 문서 |
| 따옴표 없는 값과 큰따옴표 값을 치환한다 · 작은따옴표는 글자 그대로 · 빈칸 뒤의 `#` 가 주석 · `$$` 는 `$` · 셸의 다른 꼴은 없다 | **구현(Compose 명세 · compose-go v2.17.0)** | 명세의 `env_file` · Interpolation 절 |
| 치환의 차례는 셸의 환경 → `--env-file` 의 파일(주지 않았을 때만 `.env`) · `environment` 가 `env_file` 을 이긴다 | **구현(Docker Compose)** | Compose 문서 · 명세 |
| 따옴표를 벗기지 않는다 · 치환과 이스케이프가 없다 · 값의 빈칸을 둔다 · 값은 한 줄이다 | **구현(docker/cli v29.10.1)** | `pkg/kvfile/kvfile.go` 의 문서 주석 |
| `;` · `#` 로 시작하는 줄과 `=` 없는 줄은 무시 · 파일이 `Environment=` 를 이긴다 · 큰따옴표 안의 백슬래시는 셸의 규칙 | **구현(systemd 255)** | `systemd.exec` 의 `EnvironmentFile=` |
| `${이름}` 과 `${이름:-기본값}` 만 치환한다 · 기본은 환경을 덮지 않는다 | **구현(python-dotenv 1.2.5)** | README · `variables.py` |
| 따옴표 밖의 `#` 부터 주석 · 큰따옴표의 `\n` · `\r` 만 바꾼다 · 치환이 없다 · 기본은 환경을 덮지 않는다 | **구현(dotenv 18.0.10)** | README · `lib/main.js` |
| python-dotenv 가 작은따옴표 안의 `${…}` 를 치환한다 · `:-` 가 빈 값을 기본값으로 바꾸지 않는다 · `${X-d}` 를 이름 `X-d` 로 읽는다 | **이 PC의 관찰** | (5) · (6)절 |
| 닫는 따옴표 뒤에 글자가 남은 줄을 여섯이 다섯 가지로 읽는다 | **이 PC의 관찰** | (2)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 한 파일을 여러 독자가 읽는다 | 값에 빈칸 · `#` · `$` · 백슬래시 · 따옴표와 셸이 기호로 읽는 글자(`&` · `;` · `<` · `>` · `(` · `)` · 세로줄 · 백틱 · 맨 앞이나 `:` 뒤의 `~`)가 없는 줄만 적는다(`KEY=value`, `export` 없이) | 그 밖의 글자는 갈리는 독자가 있다. 주소의 `?a=1&b=2` 도 셸에서는 `&` 에서 끊긴다 |
| 값에 `#` · `$` · 백슬래시 · 빈칸이 든다 | 작은따옴표. `docker run --env-file` 에는 따옴표 없이 | 작은따옴표는 그 독자만 벗기지 않고, python-dotenv 는 그 안의 `${…}` 를 치환한다 |
| 여러 줄짜리 값(인증서) | 작은따옴표 안에 진짜 줄바꿈, 또는 파일로 건넨다 | `\n` 은 독자마다 다르고 docker/cli 는 한 줄만 읽는다 |
| 꼭 있어야 하는 값 | Compose · 셸에서는 `${X:?…}` | 읽기가 오류로 멈춘다 |
| 셸 스크립트가 값을 써야 한다 | 내가 쓴 파일이고 셸 문법으로 적었을 때만 `set -a; . 파일; set +a` | `source` 는 실행이다 |
| 컨테이너에 값을 넣는다 | `env_file` 이나 `environment`. `.env` 는 `compose.yaml` 의 치환에만 | 두 자리가 다른 일을 한다 |

## 핵심 문장

- `.env` 에는 표준이 없다. `KEY=value` 라는 겉모습만 같고 문법은 읽는 프로그램이 정한다.
- `docker run --env-file` 은 따옴표를 벗기지 않는다. Compose · systemd · 라이브러리는 벗긴다.
- `#` 는 dotenv(npm)에서 어디서나, Compose · python-dotenv · 셸에서 빈칸 뒤에서만 주석이고, docker/cli 와 systemd 에서는 값이다.
- `$` 를 치환하는 것은 셸 · Compose · python-dotenv 다. 없는 변수는 오류가 아니라 빈 글이다.
- python-dotenv 는 `${…}` 만 보고, 작은따옴표 안에서도 치환하며, 모르는 꼴을 거절하지 않는다.
- 셸의 `source` 는 파일을 실행한다. 빈칸은 명령이 되고 `$(…)` 는 돈다.
- 라이브러리는 환경을 이기지 않고, 셸과 systemd 는 파일이 이긴다. Compose 의 `.env` 는 치환용이고 `env_file` 이 컨테이너용이다.

## 관련 자료

- [`../README.md`](../README.md) — 설정 형식 주제 목록(이 주제는 06번)
- [`05-regex-dialects-pcre-re2-posix`](../05-regex-dialects-pcre-re2-posix/2-summary.md) — 없는 꼴을 거절하는 독자와 다른 뜻으로 읽는 독자 · [`02-yaml-scalars-and-implicit-typing`](../02-yaml-scalars-and-implicit-typing/2-summary.md) — `compose.yaml` 의 따옴표
- [`shell/syntax/05-variables-arrays-and-parameter-expansion`](../../shell/syntax/05-variables-arrays-and-parameter-expansion/2-summary.md) — 기본값 네 꼴과 콜론 · [`shell/syntax/02-quoting-and-expansion-order`](../../shell/syntax/02-quoting-and-expansion-order/2-summary.md) — 인용과 확장의 차례
- [`cs/os/41-shell-pipes-and-process-environment`](../../../cs/os/41-shell-pipes-and-process-environment/2-summary.md) — 환경은 자식에게 건네는 사본 · [`cs/software-design/48-configuration-and-12factor`](../../../cs/software-design/48-configuration-and-12factor/2-summary.md) — 설정을 환경으로 넣는 까닭과 비밀값
- [`playground/python/python-patterns/11-config-management`](../../../playground/python/python-patterns/11-config-management/2-summary.md) — `load_dotenv` 를 쓰는 법 · [`issue/shell/quoting-expansion-layers`](../../../issue/shell/quoting-expansion-layers/2-summary.md) — dotenv 를 `source` 해서 난 사고 · [`issue/cross-cutting/infra/compose-variable-resolution-timing`](../../../issue/cross-cutting/infra/compose-variable-resolution-timing/2-summary.md) — `env_file` 의 값으로 `compose.yaml` 을 채우려다 난 사고((8)절)
- POSIX.1-2024 [XCU 2장](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)(인용 · 매개변수 확장 · `dot` · `set`) · [XBD 8장](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html)(환경 변수)
- Compose 명세 [`env_file`](https://github.com/compose-spec/compose-spec/blob/main/container_spec.md#env_file) · [Interpolation](https://github.com/compose-spec/compose-spec/blob/main/12-interpolation.md) · Compose 문서 [Interpolation](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) · [Environment variables precedence](https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/) · compose-go v2.17.0 [`dotenv/parser.go`](https://github.com/compose-spec/compose-go/blob/v2.17.0/dotenv/parser.go)
- docker/cli v29.10.1 [`pkg/kvfile/kvfile.go`](https://github.com/docker/cli/blob/v29.10.1/pkg/kvfile/kvfile.go) · [`docker container run`](https://github.com/docker/cli/blob/v29.10.1/docs/reference/commandline/container_run.md) · Docker Compose v5.8.1 [`cmd/compose/compose.go`](https://github.com/docker/compose/blob/v5.8.1/cmd/compose/compose.go)
- systemd 255 [`systemd.exec`](https://github.com/systemd/systemd/blob/v255/man/systemd.exec.xml)(`EnvironmentFile=`) · python-dotenv 1.2.5 [README](https://github.com/theskumar/python-dotenv/blob/v1.2.5/README.md) · [`variables.py`](https://github.com/theskumar/python-dotenv/blob/v1.2.5/src/dotenv/variables.py) · dotenv 18.0.10 [README](https://github.com/motdotla/dotenv/blob/v18.0.10/README.md) · [`lib/main.js`](https://github.com/motdotla/dotenv/blob/v18.0.10/lib/main.js)
- Node.js [Environment Variables](https://github.com/nodejs/node/blob/main/doc/api/environment_variables.md) · [`--env-file`](https://github.com/nodejs/node/blob/main/doc/api/cli.md)

## 용어 풀이

- **`.env` 파일**(env 파일 · dotenv 파일) — `KEY=value` 줄로 환경 변수를 적어 둔 글 파일. 이름은 관례이고 형식의 표준은 없다.
- **치환**(interpolation · variable expansion) — 값 안의 `$이름` 을 그 이름의 값으로 바꿔 넣는 일.
- **내보내기**(export) — 셸 변수를 자식 프로세스의 환경에 넣도록 표시하는 일.
- **`env_file`** — Compose 에서 서비스의 컨테이너에 넣을 환경 변수를 파일로 적는 속성. 프로젝트 폴더의 `.env` 와 다른 자리다.

## 더 들어가면

- **줄 끝이 CRLF 인 파일.** 윈도에서 저장한 파일을 bash 로 읽으면 값의 끝에 `\r` 이 붙는다(`A='abc\r'`). 나머지 다섯은 줄 끝의 것을 떼고 읽었다(`v-more.py`). 작은따옴표 안에 진짜 줄바꿈이 든 값에서는 bash 와 함께 compose-go 와 systemd 도 가운데의 `\r` 을 값에 남겼다.
- **BOM 과 `;`.** 파일 맨 앞에 BOM 이 있으면 bash 와 systemd 에서 첫 키가 생기지 않았고 나머지 넷은 읽었다. `;` 로 시작하는 줄은 systemd 에서 주석이고 compose-go 와 docker/cli 는 파일을 거절했다(`v-more.py`).
- **같은 키를 두 번 적으면** 여섯 모두 뒤의 값이 남았다(`v-more.py`). 환경 자체는 같은 이름이 둘이면 "the consequences are undefined"다(XBD 8.1).
- **Compose 의 env 파일은 `:` 도 구분 글자로 받는다**(문서: "Delimiter separating key and value can be either `=` or `:`"). `A: yaml` 을 compose-go 와 dotenv 는 읽었고 docker/cli 는 파일을 거절했다(`v-more.py`).

## 실행 환경

**기준 소스** — POSIX.1-2024 XCU 2장(2.2 · 2.6.2 · `dot` · `set`)과 XBD 8장. Compose 명세의 `env_file` · Interpolation 절과 Docker 의 Compose 문서(Interpolation · Environment variables precedence), compose-go v2.17.0 의 `dotenv/parser.go` · `dotenv/env.go` · `cli/options.go`, Docker Compose v5.8.1 의 `cmd/compose/compose.go`. docker/cli v29.10.1 의 `pkg/kvfile/kvfile.go` 와 `container_run.md`. systemd 255 의 `systemd.exec`. python-dotenv 1.2.5 의 README · `main.py` · `variables.py`. dotenv 18.0.10 의 README · `lib/main.js`. Node.js 의 Environment Variables 문서와 `--env-file`.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2027-01-02 에 실제로 돌려 받은 것이고, bash 의 `$$` 를 `<PID>` 로 적은 것 말고는 고친 글자가 없다. 출력을 싣지 않은 확인(`v-more.py` 와 출처 대조 때 더한 입력)도 같은 날 돌렸다. 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `XDG_RUNTIME_DIR` · `LC_ALL=C.UTF-8` · `TZ=UTC` 와 실험이 적은 이름만 주었다. systemd 에는 같은 이름을 유닛의 `Environment=` 로 주었다.\
**판** — `docker` 와 `docker compose` 명령, Node.js 의 `--env-file`(20.6 부터), Compose 의 `format: raw`, dotenv-expand · dotenvx, Go 의 godotenv, 루비의 dotenv, Spring Boot, `dash` 같은 다른 셸은 돌리지 않았다. Compose 에 대해 적은 것은 그 문서의 문장과, Compose 가 쓰는 라이브러리(compose-go)를 직접 부른 결과다. "받는다 · 거절한다 · 바꾼다"는 여기 적은 판의 것이다.
