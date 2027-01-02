# config-formats/06 — .env 파일과 치환 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 다섯 독자는 값으로 읽고, bash 는 명령으로 읽고, docker/cli 는 파일을 거절한다 — 문법은 독자가 정한다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q1 ---
file:
  | NAME=web app
  | PORT = 8080
  | MODE="prod"
  bash (set -a; .)  : NAME=(not set)  PORT=(not set)  MODE='prod'   (FILE: line 1: app: command not found)
  compose-go dotenv : NAME='web app'  PORT='8080'  MODE='prod'
  docker --env-file : ERR invalid env file (FILE): variable 'PORT ' contains whitespaces
  systemd           : NAME='web app'  PORT='8080'  MODE='prod'
  python-dotenv     : NAME='web app'  PORT='8080'  MODE='prod'
  node dotenv       : NAME='web app'  PORT='8080'  MODE='prod'
```

**왜 그런가**

- compose-go · systemd · python-dotenv · dotenv(npm)는 `NAME` 을 `web app`, `PORT` 를 `8080`, `MODE` 를 `prod` 로 읽는다.
- docker/cli 는 **파일을 통째로 거절한다.** 둘째 줄 `PORT = 8080` 에서 `=` 앞의 `PORT ` 를 키로 보고 키에 빈칸이 있다고 한다. 그 줄이 없었다면 `NAME` 은 `web app`, `MODE` 는 따옴표까지 `"prod"` 였을 것이다(정리 글 (1)절의 같은 꼴).
- bash 는 첫째 줄을 "`NAME=web` 을 환경에 넣고 `app` 이라는 명령을 실행하라"로 읽는다(`app: command not found`). `NAME` 은 남지 않는다. 둘째 줄은 `PORT` 라는 명령에 인자 `=` 와 `8080` 을 준 것이다. 셋째 줄만 대입이라 `MODE` 는 `prod` 다. 셸은 한 줄이 실패해도 다음 줄로 간다.
- 셸의 `.` 은 파일을 자료로 읽는 명령이 아니다. 표준은 파일의 내용을 낱말로 나누고 문법으로 읽어 "execute the resulting commands in the current environment"라 적는다.
- 판정할 표준은 없다. python-dotenv: "The format is not formally specified and still improves over time." Node.js: "there is no formal specification for it, therefore Node.js defines its own specification". 이 파일이 맞는가는 "누가 읽는가"가 정해져야 답할 수 있다.

### 2. `docker run --env-file` 은 따옴표를 벗기지 않는다 — 값에 따옴표가 든다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q2 ---
file:
  | DB_URL="postgres://db/app"
  | GREETING='hi there'
  | JSON={"a":"b"}
  bash (set -a; .)  : DB_URL='postgres://db/app'  GREETING='hi there'  JSON='{a:b}'
  compose-go dotenv : DB_URL='postgres://db/app'  GREETING='hi there'  JSON='{"a":"b"}'
  docker --env-file : DB_URL='"postgres://db/app"'  GREETING="'hi there'"  JSON='{"a":"b"}'
  systemd           : DB_URL='postgres://db/app'  GREETING='hi there'  JSON='{"a":"b"}'
  python-dotenv     : DB_URL='postgres://db/app'  GREETING='hi there'  JSON='{"a":"b"}'
  node dotenv       : DB_URL='postgres://db/app'  GREETING='hi there'  JSON='{"a":"b"}'
```

**왜 그런가**

- 컨테이너 안의 `DB_URL` 은 `"postgres://db/app"` — 큰따옴표 둘까지 열아홉 글자다. `GREETING` 은 `'hi there'` — 작은따옴표 둘까지다. 애플리케이션은 `"postgres` 로 시작하는 주소를 받는다.
- 오류는 없다. 파일은 읽히고 컨테이너는 뜬다. 접속이 실패한 뒤에야 안다.
- docker/cli 의 소스는 이렇게 적는다 — "no interpolation, substitution or escaping is supported, and quotes are considered part of the key or value." 이 독자에게 줄 파일에는 따옴표를 적지 않는다.
- Compose 의 `env_file` 에서는 compose-go 가 양 끝의 따옴표를 벗겨서 잘 돌았다. 두 프로그램은 이름이 비슷한 옵션을 서로 다른 파서로 읽는다.
- bash 에서 `JSON` 은 `{a:b}` 가 된다. 셸에서 따옴표는 값의 **어디에 있든** 인용이라 가운데의 큰따옴표 넷이 벗겨진다.
- 나머지 다섯은 `{"a":"b"}` 그대로다. docker/cli 는 따옴표가 어디에 있든 글자로 두고, 다른 넷은 값의 **맨 앞**에 있는 따옴표만 따옴표로 본다(systemd 설명서: "quotes after the first non-whitespace character are preserved"). `{` 로 시작하는 값에서 뒤의 따옴표는 글자다.

### 3. `#` 가 주석이 되는 조건이 셋이다 — 어디서나 · 빈칸 뒤에서만 · 줄 가운데서는 아님

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q3 ---
file:
  | PASSWORD=s3cret#1
  | COLOR=#ff0000
  | NOTE=on # off
  | KEY="a # b"
  bash (set -a; .)  : PASSWORD='s3cret#1'  COLOR='#ff0000'  NOTE='on'  KEY='a # b'
  compose-go dotenv : PASSWORD='s3cret#1'  COLOR='#ff0000'  NOTE='on'  KEY='a # b'
  docker --env-file : PASSWORD='s3cret#1'  COLOR='#ff0000'  NOTE='on # off'  KEY='"a # b"'
  systemd           : PASSWORD='s3cret#1'  COLOR='#ff0000'  NOTE='on # off'  KEY='a # b'
  python-dotenv     : PASSWORD='s3cret#1'  COLOR='#ff0000'  NOTE='on'  KEY='a # b'
  node dotenv       : PASSWORD='s3cret'  COLOR=''  NOTE='on'  KEY='a # b'
```

**왜 그런가**

- **따옴표 밖이면 어디서나 주석** — dotenv(npm). `PASSWORD` 가 `s3cret` 으로 잘리고 `COLOR` 가 빈 값이 된다. README: "`#` marks the beginning of a comment (unless when the value is wrapped in quotes)".
- **빈칸 뒤의 `#` 만 주석** — bash · compose-go · python-dotenv. `PASSWORD` 와 `COLOR` 는 그대로이고 `NOTE` 가 `on` 이 된다. Compose 문서: "Inline comments for unquoted values must be preceded with a space."
- **줄 가운데의 `#` 는 주석이 아니다** — docker/cli · systemd. `NOTE` 가 `on # off` 다. 이 둘에서 `#` 는 줄의 맨 앞에 있을 때만 주석이다.
- 비밀번호에 가장 위험한 것은 dotenv(npm)다. `s3cret#1` 이 `s3cret` 이 되는데 오류도 경고도 없다. "비밀번호가 틀렸다"로만 드러난다.
- `KEY` 는 다섯 독자에서 `a # b` 이고 docker/cli 에서는 따옴표까지 `"a # b"` 다. 큰따옴표로 감싸도 여섯이 같게 읽지는 않는다. 여섯이 같게 읽으려면 값에 `#` 를 넣지 않아야 한다.
- README 는 이 규칙을 두고 "This is a breaking change from `>= v15.0.0` and on"이라 적는다. 표준이 없으니 라이브러리가 판을 올리며 문법을 바꿀 수 있고, 같은 파일의 값이 판에 따라 달라진다.

### 4. `\n` 을 줄바꿈으로 바꾸는 것은 compose-go · python-dotenv · dotenv 다 — 진짜 줄바꿈은 docker/cli 만 읽지 못한다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q4 ---
file:
  | PEM="-----BEGIN-----\nabc\n-----END-----"
  | WIN="C:\tools\run"
  | MSG='a\tb'
  bash (set -a; .)  : PEM='-----BEGIN-----\\nabc\\n-----END-----'  WIN='C:\\tools\\run'  MSG='a\\tb'
  compose-go dotenv : PEM='-----BEGIN-----\nabc\n-----END-----'  WIN='C:\tools\run'  MSG='a\\tb'
  docker --env-file : PEM='"-----BEGIN-----\\nabc\\n-----END-----"'  WIN='"C:\\tools\\run"'  MSG="'a\\tb'"
  systemd           : PEM='-----BEGIN-----\\nabc\\n-----END-----'  WIN='C:\\tools\\run'  MSG='a\\tb'
  python-dotenv     : PEM='-----BEGIN-----\nabc\n-----END-----'  WIN='C:\tools\run'  MSG='a\\tb'
  node dotenv       : PEM='-----BEGIN-----\nabc\n-----END-----'  WIN='C:\\tools\run'  MSG='a\\tb'
file:
  | PEM='-----BEGIN-----
  | abc
  | -----END-----'
  | NEXT=1
  bash (set -a; .)  : PEM='-----BEGIN-----\nabc\n-----END-----'  NEXT='1'
  compose-go dotenv : PEM='-----BEGIN-----\nabc\n-----END-----'  NEXT='1'
  docker --env-file : PEM="'-----BEGIN-----"  NEXT='1'
  systemd           : PEM='-----BEGIN-----\nabc\n-----END-----'  NEXT='1'
  python-dotenv     : PEM='-----BEGIN-----\nabc\n-----END-----'  NEXT='1'
  node dotenv       : PEM='-----BEGIN-----\nabc\n-----END-----'  NEXT='1'
```

**왜 그런가**

- (가)의 `PEM` 은 compose-go · python-dotenv · dotenv(npm)에서 줄바꿈이 든 세 줄짜리 값이다. bash 와 systemd 에서는 백슬래시와 `n` 이 글자로 남은 한 줄이고, docker/cli 에서는 거기에 따옴표까지 붙는다.
- 셸의 큰따옴표 안에서 백슬래시는 `$` · `` ` `` · `"` · `\` · 줄바꿈 앞에서만 뜻이 있다(XCU 2.2.3). `\n` 의 `n` 은 거기에 들지 않아 두 글자가 그대로 남는다. systemd 는 설명서가 같은 규칙을 적는다("both the backslash and the following character are preserved verbatim").
- `WIN` 은 바꾸는 독자끼리도 다르다. compose-go 와 python-dotenv 는 `\t` 를 탭으로, `\r` 을 캐리지 리턴으로 바꾼다. dotenv(npm)는 `\n` 과 `\r` 만 바꿔서 `\t` 는 글자로 남고 `\r` 만 바뀐다. 어느 쪽에서도 경로가 오류 없이 깨진다.
- `MSG` 는 갈리지 않는다. 작은따옴표 안의 `\t` 는 여섯 모두 글자로 둔다(docker/cli 는 따옴표가 값에 들 뿐이다). 백슬래시가 든 값은 작은따옴표로 적는다.
- (나)는 다섯 독자가 세 줄짜리 값으로 같게 읽는다. 다르게 읽는 것은 docker/cli 다 — 줄 단위로 읽는 형식이라("neither key, nor value, can contain newlines") `PEM` 이 작은따옴표 하나가 붙은 첫 줄 `'-----BEGIN-----` 이 된다.
- 둘째 줄 `abc` 와 셋째 줄 `-----END-----'` 은 `=` 없는 키로 읽힌다. 그런 이름이 환경에 없어서 만들어지지 않는다. 오류가 없다 — 값의 뒤 두 줄이 말없이 사라진다. 진짜 인증서처럼 마지막 줄에 빈칸이 있으면(`-----END CERTIFICATE-----`) 키에 빈칸이 있다며 파일을 거절한다.

### 5. 따옴표 없는 `$` 는 셸과 Compose 에서 치환된다 — 없는 변수는 빈 글이다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q5 ---
file:
  | HASH=$2b$12$abcdef
  | QUOTED='$2b$12$abcdef'
  bash (set -a; .)  : HASH='b2'  QUOTED='$2b$12$abcdef'
  compose-go dotenv : HASH='$2b$12'  QUOTED='$2b$12$abcdef'   (warning: The "abcdef" variable is not set. Defaulting to a blank string.)
  docker --env-file : HASH='$2b$12$abcdef'  QUOTED="'$2b$12$abcdef'"
  systemd           : HASH='$2b$12$abcdef'  QUOTED='$2b$12$abcdef'
  python-dotenv     : HASH='$2b$12$abcdef'  QUOTED='$2b$12$abcdef'
  node dotenv       : HASH='$2b$12$abcdef'  QUOTED='$2b$12$abcdef'
```

**왜 그런가**

- bash 에서 `HASH` 는 `b2` 다. `$2` 는 둘째 위치 매개변수라 빈 글이고 `b` 가 남는다. `$12` 는 `$1`(빈 글) 뒤의 글자 `2` 다. `$abcdef` 는 없는 변수라 빈 글이다. 오류도 경고도 없다.
- compose-go 에서는 `$2b$12` 다. 숫자로 시작하는 `$2b` 와 `$12` 는 변수 이름이 될 수 없어 글자로 남고, `$abcdef` 만 빈 글이 됐다. 경고를 남긴다(`The "abcdef" variable is not set. Defaulting to a blank string.` — 명세가 적은 "displays a warning and substitutes the variable with an empty string"이다).
- docker/cli · systemd · dotenv(npm)는 치환하지 않는다. `HASH` 가 글자 그대로다.
- python-dotenv 도 그대로 둔다. 이 독자는 치환을 하지만 `${…}` 꼴만 보고 중괄호 없는 `$이름` 은 글자로 둔다.
- `QUOTED` 는 다섯 독자에서 `$2b$12$abcdef` 다. docker/cli 에서만 작은따옴표가 값에 든다. 여섯이 모두 같게 읽는 꼴은 없다 — `$` 가 든 값은 작은따옴표로 감싸고, `docker run --env-file` 에 줄 파일에는 따옴표 없이 적는다.
- `$(…)` 는 bash 만 실행한다. 정리 글의 `$(echo ran)` 이 bash 에서 `ran` 이 됐듯, 그 줄이 있었다면 `source` 하는 순간 그 명령이 읽는 사람의 권한으로 돈다. 나머지 다섯은 글자로 둔다. 남이 준 `.env` 를 `source` 하는 것은 남이 준 스크립트를 실행하는 것이다.

### 6. python-dotenv 의 `:-` 는 빈 값을 기본값으로 바꾸지 않고, `${이름-기본값}` 은 다른 이름으로 읽는다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q6 ---
file:
  | LOG=${LOG_LEVEL:-info}
  | DEBUG=${DEBUG_ON-off}
  | URL=http://${HOST}:${PORT:-80}
  environment before reading: LOG_LEVEL= DEBUG_ON=
  bash (set -a; .)  : LOG='info'  DEBUG=''  URL='http://:80'
  compose-go dotenv : LOG='info'  DEBUG=''  URL='http://:80'   (warning: The "HOST" variable is not set. Defaulting to a blank string.)
  python-dotenv     : LOG=''  DEBUG=''  URL='http://:80'
```

**왜 그런가**

- bash 와 compose-go 는 `LOG` 가 `info`, `DEBUG` 가 빈 글, `URL` 이 `http://:80` 이다. python-dotenv 는 `LOG` 가 **빈 글**, `DEBUG` 가 빈 글, `URL` 이 `http://:80` 이다.
- 셸에서 콜론이 있는 `:-` 는 "없음 또는 빈 값"일 때 기본값을 쓰고, 콜론이 없는 `-` 는 "없음"일 때만 쓴다. `LOG_LEVEL` 이 빈 값이라 `:-` 는 `info` 를, `DEBUG_ON` 이 빈 값이라 `-` 는 그 빈 값을 넣는다. compose-go 는 두 꼴을 셸과 같게 읽는다.
- python-dotenv 의 `:-` 는 "없음"만 본다. `LOG_LEVEL` 이 빈 값으로 있으니 빈 글을 넣는다. 콜론을 적어도 셸의 콜론 없는 꼴처럼 돈다.
- python-dotenv 는 `${DEBUG_ON-off}` 를 기본값 꼴로 읽지 않는다. `DEBUG_ON-off` 라는 **이름**의 변수로 읽고, 그런 변수가 없어 빈 글을 넣는다. 이 질문에서는 우연히 셸과 값이 같지만 `DEBUG_ON` 에 값이 있어도 빈 글이다. 오류나 경고가 없다.
- 없는 `HOST` 를 세 독자 모두 오류로 다루지 않는다. 빈 글을 넣어 `http://:80` 이 된다. compose-go 만 경고를 남긴다.
- 읽기를 멈추게 하려면 `${HOST:?HOST 를 넣어야 한다}` 로 적는다. bash 와 compose-go 는 오류로 멈춘다. python-dotenv 에 주면 그 글자가 **그대로 값에 남는다** — 거절도 치환도 하지 않는다.
- Compose 는 받지 않는 셸의 꼴을 **거절한다**(`Invalid template`). 명세: "Other extended shell-style features, such as `${VARIABLE/foo/bar}`, are not supported by Compose". 거절하는 쪽이 옮겨 적은 사람에게 낫다.

### 7. 라이브러리는 환경을 이기지 않는다 — 셸과 systemd 는 파일이 이긴다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q7 ---
file:
  | PORT=3000
  | URL=http://localhost:${PORT}
  environment before reading: PORT=9000
  bash (set -a; .)              : PORT='3000'  URL='http://localhost:3000'
  python-dotenv load_dotenv()   : PORT='9000'  URL='http://localhost:9000'
  python-dotenv override=True   : PORT='3000'  URL='http://localhost:3000'
  node dotenv config()          : PORT='9000'  URL='http://localhost:${PORT}'
  node dotenv override: true    : PORT='3000'  URL='http://localhost:${PORT}'
file:
  | TOKEN
  | EMPTY=
  environment before reading: TOKEN=t-123
  compose-go dotenv : TOKEN='t-123'  EMPTY=''
  docker --env-file : TOKEN='t-123'  EMPTY=''
  python-dotenv     : TOKEN=None  EMPTY=''
  node dotenv       : TOKEN=(not set)  EMPTY=''
```

**왜 그런가**

- (1) `load_dotenv()` — `PORT` 는 `9000`, `URL` 은 `http://localhost:9000`. 기본이 `override=False` 라 이미 있는 변수를 덮지 않는다.
- (2) `override=True` — `PORT` 는 `3000`, `URL` 은 `http://localhost:3000`.
- (3) dotenv 의 `config()` — `PORT` 는 `9000`. README: "By default, we will never modify any environment variables that have already been set." `URL` 은 `http://localhost:${PORT}` 글자 그대로다 — 이 독자는 치환하지 않는다.
- (4) 셸 — `PORT` 는 `3000`, `URL` 은 `http://localhost:3000`. 셸에서 `PORT=3000` 은 대입이라 앞의 값을 덮는다.
- "`.env` 를 고쳤는데 값이 안 바뀐다"는 (1)과 (3)이다. 터미널에 남은 `export` 가 파일을 가린다. `unset PORT` 를 하거나 새 터미널을 연다.
- 치환이 쓰는 값은 같은 차례를 따른다. python-dotenv 의 README 는 `override=False` 에서 환경의 값을 먼저, `override=True` 에서 파일의 값을 먼저 찾는다고 적는다. 그래서 (1)의 `URL` 에 `9000` 이 들어갔다.
- systemd 는 파일이 남는다. 설명서: "Settings from these files override settings made with Environment=."
- (나)의 `TOKEN` — compose-go 와 docker/cli 는 환경에서 가져와 `t-123` 이다(docker 문서: "takes the value from the local environment"). python-dotenv 의 `dotenv_values` 는 `None` 을 주고, dotenv(npm)는 그 줄을 건너뛰어 키가 없다. `EMPTY=` 은 넷 모두 빈 값이다.

### 8. `.env` 는 `compose.yaml` 의 치환에만 쓰이고, 컨테이너에는 `env_file` 과 `environment` 가 넣는다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q8 ---
--- .env ---
VERSION=3
DB_PASSWORD=from-dotenv
--- api.env ---
VERSION=9
LOG=debug
--- compose.yaml ---
services:
  db:
    image: "db:${VERSION}"
    env_file:
      - api.env
    environment:
      - DB_PASSWORD
      - LOG=warn
    command: ["sh", "-c", "echo ${LOG:-none} $$VERSION"]
--- load the project; environment before: (none of these names) ---
service db
  image   : db:3
  command : ["sh" "-c" "echo none $VERSION"]
  env     : DB_PASSWORD="from-dotenv"
  env     : LOG="warn"
  env     : VERSION="9"
--- load the project; environment before: DB_PASSWORD=from-shell ---
service db
  image   : db:3
  command : ["sh" "-c" "echo none $VERSION"]
  env     : DB_PASSWORD="from-shell"
  env     : LOG="warn"
  env     : VERSION="9"
```

**왜 그런가**

- 이미지는 `db:3` 이다. `compose.yaml` 의 `${VERSION}` 은 프로젝트 폴더의 `.env` 에서 채운다.
- 컨테이너 안의 `VERSION` 은 `9` 다. `env_file` 인 `api.env` 가 컨테이너의 환경을 채운다. **같은 이름이 두 자리에서 다른 값으로 쓰였다** — `.env` 의 `3` 은 치환에, `api.env` 의 `9` 는 컨테이너에.
- `LOG` 는 `warn` 이다. `environment` 가 `env_file` 을 이긴다(명세: "values set by `environment` have precedence").
- `DB_PASSWORD` 는 `from-dotenv` 다. `environment` 에 이름만 올린 변수는 Compose 를 띄운 쪽의 환경에서 값을 가져오고, 셸에 없으면 `.env` 의 값을 쓴다.
- `command` 는 `echo none $VERSION` 으로 건네진다. `${LOG:-none}` 은 `compose.yaml` 의 치환이라 셸의 환경과 `.env` 만 본다 — `api.env` 의 `LOG=debug` 는 쓰이지 않아 기본값 `none` 이 들어갔다. `$$VERSION` 은 글자 `$VERSION` 이 되어 컨테이너의 셸이 그 안의 `VERSION`(`9`)으로 읽는다.
- `export DB_PASSWORD=from-shell` 뒤에는 `DB_PASSWORD` 만 `from-shell` 로 바뀐다. 셸의 환경이 `.env` 보다 앞이다(문서의 차례 첫째가 "Variables from your shell environment").
- `.env` 에만 적은 변수는 컨테이너에 들어가지 않는다. Compose 문서: "they don't result in a variable in the container by itself". `environment` 나 `env_file` 에 올려야 들어간다.

### 9. 세 독자가 같게 읽게 하려면 작은따옴표와 진짜 줄바꿈으로 적는다 — `docker run --env-file` 까지 같게 하는 꼴은 없다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q9 ---
file:
  | APP_NAME=my app
  | DB_PASS=p#ss$word
  | API_URL="https://api.example/v1"   # prod
  | export REGION=kr
  | CERT="l1\nl2"
  bash (set -a; .)  : APP_NAME=(not set)  DB_PASS='p#ss'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\\nl2'   (FILE: line 1: app: command not found)
  compose-go dotenv : APP_NAME='my app'  DB_PASS='p#ss'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\nl2'   (warning: The "word" variable is not set. Defaulting to a blank string.)
  systemd           : APP_NAME='my app'  DB_PASS='p#ss$word'  API_URL='https://api.example/v1# prod'  REGION=(not set)  CERT='l1\\nl2'
--- Q9, rewritten ---
file:
  | APP_NAME='my app'
  | DB_PASS='p#ss$word'
  | API_URL='https://api.example/v1'
  | REGION=kr
  | CERT='l1
  | l2'
  bash (set -a; .)  : APP_NAME='my app'  DB_PASS='p#ss$word'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\nl2'
  compose-go dotenv : APP_NAME='my app'  DB_PASS='p#ss$word'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\nl2'
  docker --env-file : APP_NAME="'my app'"  DB_PASS="'p#ss$word'"  API_URL="'https://api.example/v1'"  REGION='kr'  CERT="'l1"
  systemd           : APP_NAME='my app'  DB_PASS='p#ss$word'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\nl2'
  python-dotenv     : APP_NAME='my app'  DB_PASS='p#ss$word'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\nl2'
  node dotenv       : APP_NAME='my app'  DB_PASS='p#ss$word'  API_URL='https://api.example/v1'  REGION='kr'  CERT='l1\nl2'
```

**왜 그런가**

- `APP_NAME` — Compose 와 systemd 는 `my app` 이다. 셸은 `APP_NAME=my` 를 붙여 `app` 을 실행하려다 실패하고(`command not found`) 값이 남지 않는다.
- `DB_PASS` — 셸과 Compose 에서 `p#ss` 다. `$word` 가 없는 변수라 빈 글이 됐다(`#` 는 빈칸 뒤가 아니라 남았다). Compose 는 경고를 남기고 셸은 말이 없다. systemd 만 뜻대로 `p#ss$word` 다.
- `API_URL` — 셸과 Compose 는 닫는 따옴표 뒤를 주석으로 보아 주소만 읽는다. systemd 는 줄 가운데의 `#` 를 주석으로 보지 않아 `https://api.example/v1# prod` 가 된다. 주소 뒤에 메모가 붙었는데 오류가 없다.
- `REGION` — 셸과 Compose 는 `kr` 이다. systemd 는 `export REGION` 을 키로 읽지 못해 `REGION` 이 **생기지 않는다.**
- `CERT` — Compose 만 두 줄이다. 셸과 systemd 는 큰따옴표 안의 `\n` 을 글자로 둔다.
- 오류나 경고를 내는 것은 셸(`app: command not found`)과 Compose(없는 변수 `word`)뿐이다. systemd 는 세 자리에서 뜻과 다른데 유닛은 그대로 뜬다 — `export` 줄에 대해서만 저널에 `Ignoring invalid environment assignment` 를 남긴다.
- 고친 파일 — 빈칸 · `#` · `$` 가 든 값을 작은따옴표로 감싸고, 줄 끝의 메모와 `export` 를 지우고, 두 줄짜리 값은 작은따옴표 안에 진짜 줄바꿈으로 적는다. 세 독자가 다섯 값을 모두 뜻대로 읽는다(python-dotenv 와 dotenv(npm)도 같았다).

```text
APP_NAME='my app'
DB_PASS='p#ss$word'
API_URL='https://api.example/v1'
REGION=kr
CERT='l1
l2'
```

- 이 파일을 `docker run --env-file` 에 주면 작은따옴표가 값에 들고 `CERT` 는 첫 줄만 남는다. 네 독자가 모두 같게 읽는 것은 `REGION=kr` 같은 줄뿐이다 — 빈칸 · `#` · `$` · 줄바꿈이 든 값은 독자마다 파일을 따로 두거나, Compose 에서 `format: raw` 로 그 독자의 문법에 맞춘다.
