# python/syntax/54-venv-pyproject-and-dependency-locking — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스와 조건은 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) 아래처럼 만든 가상 환경 `v1` 이 있다. `python3 show.py` 와 `v1/bin/python show.py` 의 출력은 어느 줄이 같고 어느 줄이 다른가? `v1/bin/python` 은 `/usr/bin/python3` 으로 가는 링크인데 왜 다른 환경으로 도는가? `pyvenv.cfg` 의 둘째 줄을 `true` 로 고치면 `sys.path` 가 어떻게 달라지나?

```text
===== 명령: python3 -m venv --without-pip v1 =====
(exit 0)
===== 명령: cat v1/pyvenv.cfg =====
home = /usr/bin
include-system-site-packages = false
version = 3.12.3
executable = /usr/bin/python3.12
command = /usr/bin/python3 -m venv --without-pip <실험>/w1/v1
(exit 0)
===== 명령: readlink v1/bin/python v1/bin/python3 =====
python3
/usr/bin/python3
(exit 0)
```

```python
# show.py
import sys
print("executable  =", sys.executable)
print("prefix      =", sys.prefix)
print("base_prefix =", sys.base_prefix)
print("가상 환경인가 =", sys.prefix != sys.base_prefix)
for p in sys.path[1:]:
    print("  path:", p)
```

2. (예측) 아래 셸 스크립트의 ① ~ ④ 줄은 각각 `prefix` 와 `VIRTUAL_ENV` 를 무엇으로 찍는가(환경의 자리인가, `/usr` 인가, `없음` 인가)? 활성화가 바꾸는 것은 무엇이고, "지금 가상 환경에서 도는가"를 `VIRTUAL_ENV` 로 판단하면 안 되는 까닭은 무엇인가? cron 이나 systemd 에서 이 환경으로 스크립트를 돌리려면 어떻게 적는 것이 확실한가?

```bash
python3 -m venv --without-pip v1
cat > where.py <<'PY'
import sys, os
print("prefix =", sys.prefix, "/ VIRTUAL_ENV =", os.environ.get("VIRTUAL_ENV", "없음"))
PY
python3 where.py                 # ①
v1/bin/python where.py           # ② 활성화하지 않았다
. v1/bin/activate
python3 where.py                 # ③
/usr/bin/python3 where.py        # ④ 활성화한 채다
```

3. (왜) 아래 환경의 폴더 이름을 `mv v1 moved` 로 바꾼 뒤 `moved/bin/pip --version` 과 `moved/bin/python -m pip --version` 은 각각 어떻게 되고, 둘이 갈리는 까닭은 무엇인가? 환경의 명령이 첫 줄을 이렇게 적기 때문에 얻는 것과 잃는 것은 무엇인가? 환경을 다른 자리나 다른 PC로 가져가야 하면 어떻게 하라고 문서는 적는가?

```text
===== 명령: head -1 v1/bin/pip =====
#!<실험>/w3/v1/bin/python
(exit 0)
===== 명령: v1/bin/pip --version =====
pip 26.3.1 from <실험>/w3/v1/lib/python3.12/site-packages/pip (python 3.12)
(exit 0)
```

4. (경계) 아래 `pyproject.toml` 로 휠을 만들었다. 휠의 메타데이터(`METADATA`)에 `Requires-Dist` 로 실리는 것은 `idna` · `python-dateutil` · `iniconfig` 가운데 어느 것이고 어떤 꼴인가? 이 휠을 `pip install demo54` 로 깔 때와 `pip install "demo54[dates]"` 로 깔 때 따라 깔리는 패키지는 각각 무엇인가? `iniconfig` 는 누가 받는가? 테스트 도구를 `dependencies` 에 적으면 무슨 일이 생기나? 후보 판 `2.7` · `2.8.0` · `2.8.2` · `2.9.0.post0` · `3.0.0` · `4.0.0` 가운데 `~=2.8` 과 `~=2.8.0` 이 받는 것은 각각 어느 것인가?

```toml
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "demo54"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["idna>=3"]

[project.optional-dependencies]
dates = ["python-dateutil>=2.8,<3"]

[dependency-groups]
dev = ["iniconfig>=2"]
```

5. (예측) ★ 아래 프로젝트에서 ㉮ → ㉯ → ㉰ 를 차례로 돌린다. ㉮ 와 ㉯ 뒤의 `uv.lock` 에는 `python-dateutil` 의 어느 판과 어느 전이 의존성이 적히는가? 같은 `pyproject.toml` 을 `uv.lock` 이 없는 새 폴더에 복사해 오늘 `uv lock` 을 돌리면 무엇이 적히는가? ㉰ 뒤에 `uv sync` 를 하고 `uv run uses_six.py` 를 돌리면 어떻게 되고, 이 일에서 얻는 규칙은 무엇인가? 잠금 파일을 git 에 넣지 않으면 동료는 어느 판을 받는가?

```toml
[project]
name = "demo54"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["python-dateutil>=2.8"]
```

```python
# uses_six.py
import six

print("six =", six.__version__)
```

```text
오늘은 2026-12-31 이다. PyPI 에 올라온 날과 그 판이 필요로 하는 패키지:
  python-dateutil 2.9.0.post0   2024-03-01   six>=1.5
  python-dateutil 3.0.0         2026-10-21   six>=1.6 · tzdata
  python-dateutil 4.0.0         2026-11-01   tzdata
  six 1.17.0                    2024-12-04

㉮ uv lock --exclude-newer 2026-10-01T00:00:00Z    (그 시각 뒤에 올라온 파일은 없는 것으로 친다)
㉯ uv lock
㉰ uv lock --upgrade
```

6. (예측) 아래 상태에서 `pyproject.toml` 의 `dependencies` 에 `"idna>=3"` 을 더하고 **잠금 파일과 환경은 그대로 둔 채** `uv lock --check` · `uv sync --locked` · `uv sync --frozen` · `uv sync` 를 이 차례로 돌린다. 넷은 각각 성공하는가, 그리고 `idna` 는 어느 명령에서 처음 깔리는가? 그 뒤 `uv pip install packaging==25.0` 으로 환경에 하나를 손으로 넣고 `uv run main.py` 와 `uv sync` 를 차례로 돌리면 `packaging` 은 각각 남는가? CI 에서는 넷 가운데 어느 것을 쓰고 왜 그런가?

```toml
[project]
name = "demo54"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["python-dateutil>=2.8,<3"]
```

```text
===== 명령: uv pip freeze =====
python-dateutil==2.9.0.post0
six==1.17.0
(exit 0)
===== 명령: uv lock --check =====
Resolved 3 packages in 1ms
(exit 0)
```

7. (왜) `pip freeze > requirements.txt` 로 만든 파일이 잠금으로서 모자란 점 둘은 무엇인가? 아래 `partial.txt` 를 새 환경에 `pip install -r partial.txt` 로 깔면 어떻게 되고 pip 이 그렇게 하는 까닭은 무엇인가? 두 줄 모두 해시를 달았는데 `six` 의 해시 한 글자가 틀린 파일이면 `python-dateutil` 은 깔리는가? 해시 검사가 막는 일은 무엇인가? `pylock.toml` 은 무엇을 하나로 정한 것이고, pip 26.3.1 에서 이 파일을 만들고 읽는 기능은 어떤 상태인가?

```text
===== 명령: cat partial.txt =====
python-dateutil==2.9.0.post0 --hash=sha256:a8b2bc7bffae282281c8140a97d3aa9c14da0b136dfe83f850eea9a5f7470427
six==1.17.0
(exit 0)
```

8. (연결) `uv venv` · `uv lock` · `uv sync` · `uv run` 을 각각 "표준 라이브러리와 pip 으로 하는 어떤 일"에 대어 말하라. `uv run main.py` 가 활성화 없이 프로젝트의 환경에서 도는 까닭은 무엇인가? 아래 프로젝트에서 `uv sync` 와 `uv sync --no-dev --extra dates` 가 까는 것은 각각 무엇이고, 배포 환경에는 어느 쪽에 가까운 명령을 쓰는가? `[build-system]` 표가 없는 프로젝트를 `uv sync` 하면 프로젝트 자신은 환경에 깔리는가?

```toml
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "demo54"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["idna>=3"]

[project.optional-dependencies]
dates = ["python-dateutil>=2.8,<3"]

[dependency-groups]
dev = ["iniconfig>=2"]
```

9. (경계) 다음 다섯을 「표준(파이썬 문서 · 패키징 명세)」 / 「도구(pip · uv)」 / 「이 PC의 관찰」로 나눠라 — ① `pyvenv.cfg` 가 있으면 `sys.prefix` 가 그 폴더가 되고 `sys.base_prefix` 는 기반 파이썬의 자리로 남는다 ② `uv sync` 가 잠금 파일에 없는 패키지를 환경에서 지운다 ③ `[dependency-groups]` 의 내용은 배포 파일의 메타데이터에 넣지 않는다 ④ 옵션 없는 `python3 -m venv` 가 `ensurepip is not available` 로 실패한다 ⑤ `python-dateutil>=2.8` 이 `4.0.0` 으로 풀린다.

## 실행 환경

★ **이 주제의 예측은 「어느 파이썬이 도는가 · 어느 파일을 기준으로 까는가」다.** 질문마다 "이 명령은 선언 · 잠금 파일 · 환경 가운데 무엇을 읽고 무엇을 고치는가"를 먼저 정하고 답한다.

정리 글의 출력은 Python 3.12.3(Ubuntu 24.04.5 LTS) · uv 0.14.0 · pip 26.3.1 에서 돌린 것이다. 저장소에서 받는 판은 2026-12-31 의 PyPI 기준이다. 출력의 `<실험>` 은 실험 폴더의 절대 경로를 바꿔 적은 것이고, `(exit N)` 은 그 명령의 종료 상태다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
