# config-formats/06 — .env 파일과 치환 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 글자는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) 아래 세 줄짜리 파일을 여섯 독자에게 준다 — bash(`set -a; . 파일`), Compose 가 쓰는 compose-go, `docker run --env-file` 이 쓰는 docker/cli, systemd 의 `EnvironmentFile=`, python-dotenv, dotenv(npm). 독자마다 `NAME` · `PORT` · `MODE` 가 어떤 값이 되는지 적어라. 파일을 통째로 거절하는 독자가 있는가, 있다면 어느 줄 때문인가? bash 는 첫째 줄과 둘째 줄을 무엇으로 읽는가 — 셸의 `.` 은 파일을 어떻게 다루는 명령인가? 이 파일이 "맞는 `.env` 인가"를 판정할 표준이 있는가, 독자들의 문서는 무엇이라 적는가?

```text
NAME=web app
PORT = 8080
MODE="prod"
```

2. (왜) ★ 아래 파일은 Compose 의 `env_file:` 로 컨테이너에 넣어 잘 쓰던 것이다. 같은 파일을 `docker run --env-file` 에 주었더니 애플리케이션이 데이터베이스에 붙지 못한다. 컨테이너 안에서 `DB_URL` 과 `GREETING` 은 글자 하나까지 무엇인가? 오류가 나는가? docker/cli 의 소스는 이 자리를 무엇이라 적는가? 같은 파일을 bash 로 `source` 하면 `JSON` 은 무엇이 되는가, 나머지 다섯 독자와 왜 다른가 — 따옴표를 "값의 어디에 있을 때" 따옴표로 보는가로 설명하라.

```text
DB_URL="postgres://db/app"
GREETING='hi there'
JSON={"a":"b"}
```

3. (경계) ★ 아래 파일에는 `#` 가 네 번 나온다. 여섯 독자(bash · compose-go · docker/cli · systemd · python-dotenv · dotenv(npm))에서 `PASSWORD` · `COLOR` · `NOTE` · `KEY` 가 각각 무엇이 되는가? 값 안의 `#` 를 주석의 시작으로 보는 조건을 독자를 세 무리로 나눠 적어라. 비밀번호에 `#` 가 들어 있을 때 가장 위험한 독자는 누구이고, 그때 오류가 나는가? `KEY` 처럼 큰따옴표로 감싸면 여섯이 모두 같은 값을 읽는가? dotenv(npm)의 README 가 이 규칙에 대해 판을 들어 적은 것은 무엇이고, 그것이 "표준이 없다"와 어떻게 이어지는가?

```text
PASSWORD=s3cret#1
COLOR=#ff0000
NOTE=on # off
KEY="a # b"
```

4. (예측) 인증서 같은 여러 줄짜리 값을 env 파일에 넣으려 한다. (가)는 줄바꿈을 `\n` 으로 적었고 (나)는 작은따옴표 안에 진짜 줄바꿈을 넣었다. (가)의 `PEM` 을 여섯 독자는 각각 "줄바꿈이 든 값"으로 읽는가 "백슬래시와 `n` 이 든 값"으로 읽는가? 셸과 systemd 가 그렇게 읽는 까닭을 큰따옴표 안의 백슬래시 규칙으로 설명하라. (가)의 `WIN` 은 compose-go · python-dotenv 와 dotenv(npm)에서 어떻게 달라지는가? `MSG` 는 갈리는가? (나)를 여섯 독자에게 주면 누가 다르게 읽고, 그 독자에서 `PEM` 의 값과 둘째 · 셋째 줄은 어떻게 되는가 — 오류가 나는가?

```text
(가)
PEM="-----BEGIN-----\nabc\n-----END-----"
WIN="C:\tools\run"
MSG='a\tb'

(나)
PEM='-----BEGIN-----
abc
-----END-----'
NEXT=1
```

5. (왜) ★ 비밀번호의 해시를 env 파일에 넣었다. `HASH` 줄은 따옴표 없이, `QUOTED` 줄은 같은 값을 작은따옴표로 감쌌다. 이 파일을 bash 로 `source` 하면 `HASH` 는 무엇이 되는가 — `$2` · `$12` · `$abcdef` 를 셸이 각각 무엇으로 읽는지 따라가라. Compose(compose-go)에서는 무엇이 되고 무엇을 알려 주는가? docker/cli · systemd · dotenv(npm)에서는? python-dotenv 는 왜 그대로 두는가? 여섯 독자에서 `QUOTED` 는 모두 같은 값인가? 이 파일에 `CMD=$(rm -rf data)` 같은 줄이 있었다면 여섯 가운데 누가 무슨 일을 하는가?

```text
HASH=$2b$12$abcdef
QUOTED='$2b$12$abcdef'
```

6. (예측) 아래 파일을 읽기 전에 환경에는 `LOG_LEVEL` 과 `DEBUG_ON` 이 **빈 값으로** 들어 있고, `HOST` 와 `PORT` 는 없다. bash · compose-go · python-dotenv 에서 `LOG` · `DEBUG` · `URL` 은 각각 무엇이 되는가? `${이름:-기본값}` 과 `${이름-기본값}` 의 차이는 셸에서 무엇이고, python-dotenv 는 그 둘을 각각 어떻게 읽는가? `HOST` 가 없는 것을 세 독자는 오류로 다루는가? "`HOST` 가 없으면 읽기를 멈추게" 하려면 셸과 Compose 에서 어떤 꼴로 적는가, 같은 꼴을 python-dotenv 에 주면 어떻게 되는가? Compose 가 받지 않는 셸의 꼴(`${X/a/b}` 따위)을 만나면 Compose 는 거절하는가 다른 값으로 읽는가?

```text
LOG=${LOG_LEVEL:-info}
DEBUG=${DEBUG_ON-off}
URL=http://${HOST}:${PORT:-80}
```

7. (경계) ★ 개발자의 터미널에는 예전에 `export PORT=9000` 을 해 둔 것이 남아 있다. 프로젝트의 `.env` 는 (가)다. 이 상태에서 (1) 파이썬 프로그램이 `load_dotenv()` 를 부른다 (2) `load_dotenv(override=True)` 를 부른다 (3) Node 프로그램이 dotenv 의 `config()` 를 부른다 (4) 셸 스크립트가 `set -a; . ./.env; set +a` 를 한다. 넷에서 프로그램이 보는 `PORT` 와 `URL` 은 각각 무엇인가? "`.env` 를 고쳤는데 값이 안 바뀐다"는 어느 경우인가? 치환이 채우는 `${PORT}` 는 어느 쪽의 값을 쓰는가? systemd 유닛에 `Environment=PORT=9000` 과 `EnvironmentFile=` 이 함께 있으면 어느 쪽이 남는가? (나)에서 `=` 없는 `TOKEN` 줄을 compose-go · docker/cli · python-dotenv(`dotenv_values`) · dotenv(npm)는 각각 무엇으로 읽는가 — 환경에는 `TOKEN=t-123` 이 있다.

```text
(가)
PORT=3000
URL=http://localhost:${PORT}

(나)
TOKEN
EMPTY=
```

8. (예측) ★ 아래 세 파일이 한 폴더에 있고 `docker compose up` 을 한다. 셸의 환경에는 이 이름들이 없다. 서비스 `db` 의 이미지는 무엇이 되는가? 컨테이너 안의 환경에서 `VERSION` · `LOG` · `DB_PASSWORD` 는 각각 무엇인가? `command` 는 어떤 글자로 컨테이너에 건네지는가 — `${LOG:-none}` 과 `$$VERSION` 을 각각 따라가라. `.env` 의 `VERSION=3` 과 `api.env` 의 `VERSION=9` 는 각각 어디에 쓰이는가? 셸에서 `export DB_PASSWORD=from-shell` 을 한 뒤 다시 띄우면 무엇이 바뀌는가? `.env` 에만 적고 `environment` 에도 `env_file` 에도 이름을 올리지 않은 변수는 컨테이너에 들어가는가?

```text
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
```

9. (연결) ★ 운영자가 아래 `app.env` 하나를 세 군데서 쓰려 한다 — (가) Compose 의 `env_file:`, (나) systemd 유닛의 `EnvironmentFile=`, (다) 배포 스크립트의 `set -a; . ./app.env; set +a`. 운영자의 뜻은 이렇다 — `APP_NAME` 은 `my app` · `DB_PASS` 는 `p#ss$word` 라는 글자 아홉 개 · `API_URL` 은 주소이고 뒤의 `# prod` 는 메모 · `REGION` 은 `kr` · `CERT` 는 두 줄(`l1` 과 `l2`). 세 독자에서 다섯 값이 각각 무엇이 되는지 적고, 운영자의 뜻과 다른 자리마다 까닭을 대라. 오류나 경고를 내는 독자는 누구이고 무엇에 대해서인가? 세 독자가 모두 운영자의 뜻대로 읽게 파일을 고쳐 적어라. 고친 파일을 `docker run --env-file` 에 주면 어떻게 되는가 — 네 독자가 모두 같게 읽는 꼴이 있는가?

```text
APP_NAME=my app
DB_PASS=p#ss$word
API_URL="https://api.example/v1"   # prod
export REGION=kr
CERT="l1\nl2"
```

## 실행 환경

★ **이 주제의 예측은 「이 파일은 누가 읽는가, 그 독자는 이 글자를 기호로 읽는가 글자로 두는가」다.** 줄마다 "독자가 누구인가 · 따옴표를 벗기는가 · `#` 와 빈칸을 어떻게 보는가 · 백슬래시를 푸는가 · `$` 를 치환하는가(어떤 꼴까지) · 같은 이름이 환경에 이미 있는가"를 먼저 정하고 답한다.

정리 글의 출력은 bash 5.2.21 · compose-go v2.17.0(Docker Compose v5.8.1 이 쓰는 판) · docker/cli v29.10.1 의 `pkg/kvfile` · systemd 255 · python-dotenv 1.2.5 · dotenv(npm) 18.0.10(Ubuntu 24.04 · `LC_ALL=C.UTF-8`)에서 돌린 것이다. 독자를 밝히지 않은 질문은 이들에서의 답이다. `docker` 명령 자체는 돌리지 않았다 — Compose 와 `docker run --env-file` 에 대한 답은 그 프로그램이 쓰는 라이브러리를 직접 부른 결과와 문서의 문장이다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
