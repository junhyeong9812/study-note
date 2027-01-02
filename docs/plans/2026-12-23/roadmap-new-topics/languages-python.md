# 로드맵의 새 주제 — languages/python 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 54-venv-pyproject-and-dependency-locking — 가상 환경 · pyproject.toml · 잠금 (2026-12-31)

### 범위

- 쓰는 법과 틀리는 자리만 맡았다: 가상 환경이 무엇으로 이루어지나(`pyvenv.cfg` · `sys.prefix` 와 `sys.base_prefix` · `site-packages`) · 활성화가 바꾸는 것 · 환경을 옮기면 깨지는 까닭과 기반 파이썬에 깔기를 막는 규칙 · `pyproject.toml` 의 의존성 세 자리(`dependencies` · `optional-dependencies` · `dependency-groups`)와 `requires-python` · `~=` · 선언(범위)과 잠금 파일(확정)의 차이 · 선언 · 잠금 파일 · 환경이 어긋났을 때의 `uv lock --check` · `uv sync --locked` · `--frozen` · pip 쪽의 `freeze` · 해시 검사 · `pylock.toml` · uv 의 명령이 묶는 것.
- 파일: `1-question.md`(9문항) · `2-summary.md`(523줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. `languages/python/syntax/README.md` 의 주제 목록에 54번 줄을 더했다.
- 정리 글이 브리핑의 300 ~ 450줄보다 길다. 실행 출력을 줄을 골라 실었는데도 절 여덟의 출력이 그만큼 나왔다. 같은 갈래의 기존 주제(42번 848줄 · 53번 1110줄)보다는 짧다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` · `history/` · `issue/` 에서 venv · pyproject · `uv.lock` · pylock 을 찾았다.
- `history/python/04-패키징-생태계/post.md` 가 distutils 에서 uv 까지의 차례와 까닭, `requirements.txt` 의 한계, PEP 517 · 518 · 621 · 751 의 도입을 다룬다. 그래서 "언제 · 왜 나왔나"는 쓰지 않고 그 글을 가리켰다. 빌드 프론트엔드와 백엔드의 나뉨도 그 글의 몫으로 두고 `[build-system]` 은 "배포 파일을 만들 때 쓰는 도구를 적는 자리" 한 줄만 적었다.
- `history/python/99-그-뒤/post.md` 가 pip 25.1 ~ 26.3.1 의 `pylock.toml` 지원과 uv 0.13 · 0.14 의 판 소식을 적는다. 이 글은 그 판에서 실제로 돌린 결과만 실었다.
- `languages/python/syntax/42-modules-packages-and-import` 가 `sys.path` 와 `import` 를 다룬다. `import` 의 동작은 다시 쓰지 않고 가리켰다.
- `issue/python/module-resolution-and-accidental-pass` 가 `pyproject.toml` 의 pytest 경로 설정을 다룬다. 관련 자료에 한 줄로 걸었다.
- `playground/python/` 의 글들은 `pyproject.toml` 을 도구 설정(`[tool.pytest]` · coverage)의 자리로만 쓴다. 겹치지 않는다.
- conda · poetry · pipenv · pipx 는 범위 밖으로 두었다(변천사 04편이 다룬다).

### 연 출처

모두 원문을 받아 읽었다(기준일 2026-12-31).

- CPython 3.12 가지의 `Doc/library/venv.rst` — 환경의 성질(버리고 다시 만드는 것 · 옮기지 않는 것) · `pyvenv.cfg` 의 `home` 과 `include-system-site-packages` · "How venvs work"(`sys.prefix != sys.base_prefix` · 활성화가 하는 일 · 활성화가 꼭 필요하지 않다는 문장 · 스크립트의 첫 줄과 "inherently non-portable"). <https://docs.python.org/3.12/library/venv.html>
- 같은 가지의 `Doc/library/site.rst` — `pyvenv.cfg` 가 있을 때의 `sys.prefix` 와 `include-system-site-packages` 의 뜻. <https://docs.python.org/3.12/library/site.html>
- PyPA 명세(`pypa/packaging.python.org` 의 `source/specifications/`) — `pyproject-toml`(표 넷 · `[build-system]` · `[project]` 의 `dependencies` 와 `optional-dependencies` · `requires-python`) · `dependency-groups`(메타데이터에 넣지 않는다는 규칙 · PEP 735) · `version-specifiers`(Compatible release) · `pylock-toml`(파일 이름 · `lock-version`) · `virtual-environments`(링크를 따라가지 않고 `pyvenv.cfg` 를 찾는다는 문장) · `externally-managed-environments`(두 조건과 `--break-system-packages`). <https://packaging.python.org/en/latest/specifications/>
- `dependency-specifiers` 명세와 PEP 405 · PEP 668 · PEP 751 의 원문도 받았다. PEP 751 은 머리의 Status(Final)와 Resolution(2025-03-31)만 썼고 나머지는 인용하지 않았다.
- pip 저장소 주 가지의 `docs/html/topics/secure-installs.md`(해시 검사 방식 · "all-or-nothing" · 26.2 의 `--no-require-hashes`) · `repeatable-installs.md`(고정과 해시 검사가 막는 것) · `docs/html/cli/pip_freeze.rst` · `pip_lock.rst` · `NEWS.rst`(25.1 의 `pip lock` · 26.1 의 `-r pylock.toml` · 26.3.1 의 날짜). <https://pip.pypa.io/en/stable/topics/secure-installs/>
- uv 저장소 주 가지의 `docs/concepts/projects/layout.md`(`.venv` · `uv.lock` · `pylock.toml` 과의 관계) · `sync.md`(자동 잠금과 맞춤 · `--locked` · `--frozen` · 남는 패키지 지우기 · extra 와 `dev` 그룹 · 판 올리기) · `dependencies.md`(기본 그룹) · `run.md` · `docs/concepts/resolution.md`(`--exclude-newer`) · `docs/pip/environments.md` · `docs/guides/projects.md`(`uv add`). <https://docs.astral.sh/uv/concepts/projects/sync/>
- 판: uv 의 GitHub 릴리스 목록(`gh api` — 맨 위가 0.14.0, 2026-12-17 게시) · pip 의 태그 목록과 PyPI JSON API(26.3.1, 2026-12-10).
- PyPI JSON API 의 `python-dateutil`(판마다의 올린 날과 `requires_dist` — 2.9.0.post0 · 3.0.0 · 4.0.0)과 `six`.
- 인용한 영문은 원문의 표시 글자(rst 의 백틱 · 별표, 마크다운의 밑줄)를 뺀 글자로 받은 파일과 대조했다.

### 돌린 실험과 돌리지 못한 것

- 환경: Python 3.12.3 · Ubuntu 24.04.5 LTS · uv 0.14.0 · pip 26.3.1. uv 는 이 PC에 없어 공식 저장소의 0.14.0 릴리스에 딸린 리눅스 x86_64 실행 파일(압축 파일의 sha256 `5ef099434875a9c9178db4c6d058b829f9b0619aaf9258ee38dec848acc216b9` — 릴리스의 `.sha256` 파일과 같음)을 저장소 밖 임시 자리에 받아 썼다. pip 은 기반 파이썬에 없어 실험 환경마다 `uv pip install pip==26.3.1` 로 넣었다.
- 돌린 것: 환경의 구성과 `sys.path`(`e1`) · 활성화와 `--system-site-packages`(`e2` · 질문 2번의 스크립트 그대로 `e2q`) · 스크립트의 첫 줄과 옮기기 · 기반 파이썬에 깔기(`e3`) · 두 날짜의 잠금과 판 올리기(`e4`) · 어긋남의 네 명령과 남는 패키지(`e5` · 선언을 좁힌 경우 `e5b`) · `pip freeze` · 해시 검사 · `pip lock`(`e6`) · 세 자리와 휠의 메타데이터 · `requires-python` · `~=`(`e7`) · `uv export` 로 만든 `pylock.toml` 을 pip 으로 깔기(`e8`).
- 글의 ```` ```text ```` 블록의 줄은 실험 출력 파일의 줄과 스크립트로 대조했다(그림과 질문 5번의 조건 표는 출력이 아니다). 절대 경로는 `<실험>` 과 `~` 로 바꿨다. 긴 출력은 줄을 골라 실었다.
- 돌리지 않은 것: Windows · macOS · `uv python install`(파이썬 내려받기는 꺼 두었다) · `uv venv` 와 `uv add`(문서의 설명을 옮기고 글에 그렇게 적었다) · `python3-venv` 가 깔린 보통의 `python3 -m venv`(이 PC에는 없어 `--without-pip` 로 만들었다) · poetry · pipenv · conda.
- 저장소의 상태에 기대는 출력: `python-dateutil 4.0.0` · `tzdata 2026.6` · `idna 3.22` · `iniconfig 2.3.1` 은 돌린 날의 PyPI 가 준 판이다. 다시 돌리면 달라질 수 있고 글에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/python/syntax/README.md` 「뺀 것과 이유」의 첫 줄 "패키징·가상환경·`pip`·`pyproject.toml` — … `history/python/04-패키징-생태계.md` 가 이미 다룬다" — 54번이 생겼으므로 "쓰는 법은 54번, 도입 역사는 변천사 04편"으로 고쳐야 목록과 맞는다(기존 설명이라 이번에는 손대지 않았다. 같은 글의 「실행 환경」의 "28 / 53" 도 마찬가지다).
- `languages/python/syntax/42-modules-packages-and-import/2-summary.md` 「관련 자료」 — "`sys.path` 에 어느 `site-packages` 가 드는가는 `../54-venv-pyproject-and-dependency-locking/2-summary.md` (1)절".
- `history/python/04-패키징-생태계/post.md` 의 「virtualenv / venv」 절과 「uv」 절 끝 — "쓰는 법과 틀리는 자리는 `languages/python/syntax/54`".
- `history/python/99-그-뒤/post.md` 의 패키징 대목(pip 26.x 의 `pylock.toml`) — "uv 가 쓴 `pylock.toml` 을 pip 26.3.1 이 읽어 까는 실행은 `languages/python/syntax/54` (7)절".
- `issue/python/module-resolution-and-accidental-pass/2-summary.md` 의 `pyproject.toml` 대목 — "환경의 `sys.path` 가 어떻게 정해지나는 54번 (1)절".
- 학습 경로 설정에서 읽는 자리는 53번 뒤다(경로 설정은 이 작업 밖).

### 확인하지 못한 것

- `bin/python` 을 링크로 두는가 복사하는가는 플랫폼과 옵션에 따라 다르다고 venv 문서가 적는다. 이 글은 Linux 의 링크만 보았다.
- `uv.lock` 이 여러 플랫폼의 해소 결과를 함께 담는다는 것은 uv 문서의 문장만 옮겼다. 플랫폼마다 달라지는 의존성으로 확인하지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 상대 링크의 대상 파일이 있는지는 스스로 대조했다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조

원문과 판 목록을 새로 받고 실험 열하나(`e0` ~ `e8` · `e2q` · `e5b`)를 다시 받은 uv 0.14.0 · pip 26.3.1 로 다시 돌렸다. 출력은 걸린 시간과 휠의 해시(만들 때마다 다르다) 말고는 같았고, 영문 인용은 모두 원문에 있었다. 정리 글 · 정답의 사실 문장 약 270개를 대조해, 단계 학습과 목록 줄까지 합쳐 서른세 곳을 고쳤다(밝혀진 까닭과 링크를 더한 것 포함). 굵은 것은 다섯이다 — ① "10월에는 2.9.0.post0" 을 "10월 1일에는"으로(3.0.0 이 10월 21일에 올라와 10월 31일로 자르면 3.0.0 이다) ② 잠금 파일과 의존성 그룹이 "배포 파일에 들어가지 않는다"를 메타데이터의 이야기로 좁힘(hatchling 으로 만든 소스 묶음에는 `uv.lock` 과 `pyproject.toml` 이 들어 있었다) ③ 해시의 전부 요구와 `[build-system]` 없는 프로젝트를 "기본으로"로 좁힘(`--no-require-hashes` · `tool.uv.package`) ④ 같은 판 번호로 내용이 바뀌는 일은 PyPI 가 막는다는 문서의 단서를 더함 ⑤ 경로가 길거나 빈칸이 있으면 스크립트의 첫 줄이 `#!/bin/sh` 가 되는 예외를 더함. 확인하지 못했던 넷은 풀었다 — `uv lock --check` 가 문서와 다른 까닭(uv 0.14.0 소스가 `requires-dist` 를 그대로 견준다), 범위를 적은 줄의 해시가 받아들여지는 까닭(pip 이 고른 판으로 `==` 요구를 만들어 검사한다), `ensurepip` 가 든 패키지(Ubuntu noble 의 `python3.12-venv` 파일 목록), `.venv/.gitignore` 의 내용(`*`). `cs/language/19` 와 `cs/security/25` 가 잠금 파일의 원리와 해시의 한계를 이미 다뤄 관련 자료에 걸었다. 남은 약한 곳은 셋이다 — Linux 한 대에서만 돌린 것, 여러 플랫폼의 잠금을 실행으로 보지 않은 것, uv 가 1.0 전이라 (6)절의 문서와 다른 동작이 판에 따라 바뀔 수 있는 것.
