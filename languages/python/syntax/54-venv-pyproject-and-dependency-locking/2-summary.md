# python/syntax/54-venv-pyproject-and-dependency-locking — 가상 환경 · pyproject.toml · 잠금 — 정리 (힌트)

## 이 주제가 메우는 자리

42번 주제는 `import` 가 `sys.path` 의 폴더들을 차례로 뒤져 모듈을 찾는다는 데까지 갔다([42](../42-modules-packages-and-import/2-summary.md)). 그런데 그 폴더들에 **어느 패키지의 어느 판이 들어 있는가**는 언어가 정하지 않는다. 이 주제는 그 빈칸을 다룬다 — 프로젝트마다 따로 둔 설치 자리(가상 환경), 필요한 패키지를 적는 파일(`pyproject.toml`), 실제로 깔린 판을 적어 두는 파일(잠금 파일), 그리고 이 셋을 한 명령으로 다루는 도구 `uv` 다.
이 도구들이 언제 어떤 까닭으로 나왔는지는 변천사 [04편 — 패키징 생태계](../../../../history/python/04-패키징-생태계/post.md)가 다룬다. 여기는 **지금 어떻게 쓰고 어디서 틀리나**만 본다.
53번 주제까지의 코드는 표준 라이브러리만 썼다. 이 주제 뒤로는 바깥 패키지를 쓰는 코드를 "내 PC에서는 되는데"가 되지 않게 돌릴 수 있다.

이 주제의 사실은 세 층 가운데 하나에 넣는다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준** | 파이썬 문서와 패키징 명세(PyPA specifications · PEP)가 정한 것 | 원문 인용 |
| **도구** | pip · uv 가 그렇게 하는 것. 판이 오르면 바뀔 수 있다 | 그 도구의 문서 + 실행 출력 |
| **이 PC의 관찰** | 이 배포판 · 이 날짜의 패키지 저장소에서 이번에 본 것 | 실행 출력 |

## 이 판

Python 3.12.3(Ubuntu 24.04.5 LTS) · uv 0.14.0 · pip 26.3.1 에서 돌렸다. uv 0.14.0 은 2026-12-17 에, pip 26.3.1 은 2026-12-10 에 나왔고 2026-12-31 에 각각 가장 새 판이다(GitHub 릴리스 목록 · pip `NEWS.rst`). uv 는 아직 1.0 이 아니다. 출력의 `<실험>` 은 실험 폴더의 절대 경로를, `~` 는 홈 폴더를 바꿔 적은 것이다.

## 한눈에 — 쉽게 말하면

**패키지는 "어디에 깔렸나 · 무엇을 바랐나 · 실제로 무엇이 깔렸나" 세 가지가 따로다. 가상 환경은 첫째를, `pyproject.toml` 은 둘째를, 잠금 파일은 셋째를 맡는다.**

```text
 pyproject.toml            uv.lock / pylock.toml         .venv/
 "python-dateutil>=2.8"    python-dateutil 2.9.0.post0   lib/python3.12/site-packages/
  (바라는 범위)      잠금   six 1.17.0 + sha256    맞춤   dateutil/  six.py
       사람이 쓴다  ----->  도구가 쓴다           ----->  도구가 채운다
       git 에 넣는다        git 에 넣는다                 git 에 넣지 않는다
```

> **가상 환경(virtual environment)** — 기반 파이썬의 표준 라이브러리는 같이 쓰면서 바깥 패키지를 까는 자리(`site-packages`)만 따로 가진 폴더.\
> 예: `python3 -m venv .venv` 로 만든 `.venv/`. 그 안의 `bin/python` 으로 돌리면 `sys.path` 에 드는 바깥 패키지의 자리는 `.venv/lib/python3.12/site-packages` 하나다.

> **잠금 파일(lock file)** — 의존성을 풀어 나온 결과(직접 적지 않은 패키지까지 전부의 정확한 판과 파일 해시)를 적어 둔 파일.\
> 예: `uv.lock` 에는 `pyproject.toml` 에 적지 않은 `six 1.17.0` 도 들어 있다.

> **전이 의존성(transitive dependency)** — 내가 적은 패키지가 다시 필요로 하는 패키지.\
> 예: `python-dateutil 2.9.0.post0` 이 `six` 를 필요로 하므로, `python-dateutil` 만 적어도 `six` 가 깔린다.

## 이 주제가 답하려는 질문

1. 가상 환경은 무엇으로 이루어져 있고, 활성화는 그 가운데 무엇을 바꾸는가.
2. `pyproject.toml` 에 적은 범위와 잠금 파일에 적힌 판은 왜 따로 있어야 하는가.
3. 선언 · 잠금 파일 · 환경 셋이 어긋났을 때 도구는 어느 쪽을 믿고 무엇을 고치는가.

## 동작 방식

### (1) 가상 환경은 폴더 하나다 — `pyvenv.cfg` 와 `sys.prefix`

가상 환경을 만들면 폴더 하나가 생기고, 그 안에는 설정 파일 하나 · 파이썬으로 가는 링크 · 빈 `site-packages` 가 있다.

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
===== 명령: ls v1/lib/python3.12/site-packages =====
(exit 0)
```

환경 안에 파이썬이 통째로 복사되지 않았다. `bin/python` 은 기반 파이썬(`/usr/bin/python3`)으로 가는 심볼릭 링크다. 그런데도 이 링크로 돌리면 다른 환경이 된다.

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

```text
===== 명령: python3 show.py =====
executable  = /usr/bin/python3
prefix      = /usr
base_prefix = /usr
가상 환경인가 = False
  path: /usr/lib/python312.zip
  path: /usr/lib/python3.12
  path: /usr/lib/python3.12/lib-dynload
  path: ~/.local/lib/python3.12/site-packages
  path: /usr/local/lib/python3.12/dist-packages
  path: /usr/lib/python3/dist-packages
(exit 0)
===== 명령: v1/bin/python show.py =====
executable  = <실험>/w1/v1/bin/python
prefix      = <실험>/w1/v1
base_prefix = /usr
가상 환경인가 = True
  path: /usr/lib/python312.zip
  path: /usr/lib/python3.12
  path: /usr/lib/python3.12/lib-dynload
  path: <실험>/w1/v1/lib/python3.12/site-packages
(exit 0)
```

- 파이썬은 시작할 때 자기 실행 파일이 있는 폴더나 그 위 폴더에서 `pyvenv.cfg` 를 찾는다. 링크를 따라가 실제 파일의 자리로 바꾸지 않고 찾는다(명세: "without resolving symlinks to the executable"). 그래서 같은 실행 파일이 **어느 경로로 불렸느냐**에 따라 다른 환경이 된다.
- 찾으면 `sys.prefix` 가 그 폴더가 되고 `sys.base_prefix` 는 기반 파이썬의 자리로 남는다. 둘이 다르면 가상 환경이다(venv 문서: "to determine if the current interpreter is running from a virtual environment").
- 표준 라이브러리 세 줄(`/usr/lib/python3.12` …)은 두 출력에서 같다. 바뀐 것은 바깥 패키지의 자리뿐이다 — 기반의 세 폴더가 빠지고 환경의 `site-packages` 하나가 들어왔다.
- `--system-site-packages` 로 만들면 `pyvenv.cfg` 의 `include-system-site-packages` 가 `true` 가 되고 기반의 자리들이 환경의 자리 **뒤에** 다시 붙는다. 이미 만든 환경의 이 줄을 `true` 로 고쳐도 같은 결과였다(이 PC의 관찰). 기반의 `site-packages` 를 볼지는 이 설정 한 줄이 정한다. 다만 환경 변수 `PYTHONPATH` 로 준 폴더는 이 줄이 `false` 여도 환경 안의 `sys.path` 앞쪽에 들어왔다.

**이 PC의 관찰** — 옵션 없이 `python3 -m venv v0` 을 돌리면 `ensurepip is not available` 이라며 실패했다. Ubuntu 24.04 는 pip 을 넣어 주는 모듈 `ensurepip` 를 `python3.12-venv` 패키지에 따로 떼어 두기 때문이다(Ubuntu 패키지의 파일 목록 · 오류 문구는 "On Debian/Ubuntu systems, you need to install the python3-venv package"). 그래서 이 글의 환경은 `--without-pip` 로 만들고, pip 이 필요한 실험에서는 `uv pip install --python v1/bin/python pip==26.3.1` 로 넣었다.

### (2) 활성화는 PATH 를 바꿀 뿐이다

`activate` 스크립트는 셸의 환경 변수를 바꾼다. 파이썬 쪽은 아무것도 달라지지 않는다.

```text
===== 활성화 전 =====
python3 = /usr/bin/python3
VIRTUAL_ENV = 없음
===== . v1/bin/activate 뒤 =====
python3 = <실험>/w2/v1/bin/python3
VIRTUAL_ENV = <실험>/w2/v1
PATH 의 첫 칸 = <실험>/w2/v1/bin
prefix = <실험>/w2/v1
===== 활성화하지 않고 환경의 python 을 경로로 부른다 =====
prefix = <실험>/w2/v1
VIRTUAL_ENV = 없음
===== 활성화했지만 기반 python 을 경로로 부른다 =====
prefix = /usr
VIRTUAL_ENV = <실험>/w2/v1
가상 환경인가 = False
```

- 활성화는 환경의 `bin` 을 `PATH` 맨 앞에 넣고 `VIRTUAL_ENV` 를 세운다. 그래서 `python3` 이라고만 쳐도 환경의 것이 먼저 잡힌다.
- 셋째 블록: 활성화하지 않아도 환경의 `python` 을 경로로 부르면 그 환경에서 돈다. venv 문서도 활성화가 꼭 필요하지 않다고 적는다("as you can just specify the full path to that environment's Python interpreter when invoking Python").
- 넷째 블록: 활성화했어도 기반 파이썬을 경로로 부르면 환경 밖이다. `VIRTUAL_ENV` 는 셸이 세운 글자일 뿐이라 "지금 가상 환경인가"의 근거가 못 된다. cron · systemd · Dockerfile 처럼 셸의 활성화가 이어지지 않는 자리에서는 환경의 `bin/python` 을 경로로 적는 쪽이 확실하다.

### (3) 환경은 옮기지 않고 다시 만든다 — 스크립트의 첫 줄

환경에 깔린 명령(`pip` 같은 것)은 작은 파이썬 스크립트이고, 첫 줄(`#!`)에 그 환경의 파이썬이 **절대 경로로** 적힌다.

```text
===== 명령: head -1 v1/bin/pip =====
#!<실험>/w3/v1/bin/python
(exit 0)
===== 명령: mv v1 moved =====
(exit 0)
===== 명령: moved/bin/pip --version =====
./common.sh: line 7: moved/bin/pip: cannot execute: required file not found
(exit 127)
===== 명령: moved/bin/python -m pip --version =====
pip 26.3.1 from <실험>/w3/moved/lib/python3.12/site-packages/pip (python 3.12)
(exit 0)
```

- 폴더 이름을 바꾸자 `bin/pip` 의 첫 줄이 가리키는 파일이 없어져 실행되지 않았다. `python -m pip` 는 첫 줄을 거치지 않아 그대로 돈다.
- 환경의 경로가 아주 길거나(이 PC에서 159자) 빈칸이 들어 있으면 `pip` 의 첫 줄은 `#!/bin/sh` 가 되고, 절대 경로는 둘째 줄의 `exec` 에 적혔다. 적히는 줄만 다르고 옮기면 깨지는 것은 같았다(이 PC의 관찰).
- 이 절대 경로 덕에 (2)의 "활성화 없이 돈다"가 성립한다. 대신 환경은 옮길 수 없게 된다. venv 문서는 환경을 "inherently non-portable, in the general case" 라 적고, 옮겨야 하면 새 자리에 다시 만들라고 한다.
- 다시 만들 수 있으려면 **무엇을 깔았는지가 환경 밖에 적혀 있어야 한다.** (4)절부터가 그 파일이다. 환경 폴더 자체는 git 에 넣지 않는다.

기반 파이썬에 바로 까는 길은 이 PC에서 막혀 있다.

```text
===== 명령: uv pip install --system six==1.17.0 =====
Using Python 3.12.3 environment at: /usr
error: The interpreter at `/usr` is externally managed, and indicates the following:
```

배포판이 표준 라이브러리 폴더에 `EXTERNALLY-MANAGED` 라는 파일을 두면, 설치 도구는 가상 환경 밖(`sys.prefix == sys.base_prefix`)에서의 설치를 거절한다(externally managed environments 명세). 운영체제의 패키지 관리자가 깐 파이썬 패키지와 섞이는 것을 막으려는 규칙이다. 덮어쓰는 옵션(`--break-system-packages`)이 있지만 이름 그대로의 위험을 진다.

### (4) `pyproject.toml` — 의존성을 적는 세 자리

`pyproject.toml` 은 TOML 로 쓰는 프로젝트 설정 파일이고, 명세가 정한 표는 넷이다("Four tables are currently specified" — `[build-system]` · `[project]` · `[dependency-groups]` · `[tool]`). 의존성을 적는 자리는 그 가운데 셋이다.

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

[project.scripts]
demo54 = "demo54:main"

[dependency-groups]
dev = ["iniconfig>=2"]
```

이 프로젝트를 배포 파일(휠)로 만들어 그 안의 메타데이터를 보면 세 자리가 어디로 가는지 드러난다.

```text
===== 명령: unzip -p dist/demo54-0.1.0-py3-none-any.whl demo54-0.1.0.dist-info/METADATA | grep -E '^(Name|Version|Requires|Provides)' =====
Name: demo54
Version: 0.1.0
Requires-Python: >=3.12
Requires-Dist: idna>=3
Provides-Extra: dates
Requires-Dist: python-dateutil<3,>=2.8; extra == "dates"
```

| 자리 | 누가 받나 | 근거 |
|---|---|---|
| `[project]` 의 `dependencies` | 이 패키지를 까는 모든 사람(`; sys_platform == "win32"` 같은 환경 조건을 달면 맞지 않는 환경은 건너뛴다) | 명세: "always considered for installation, but may still contain environment markers" |
| `[project.optional-dependencies]` | `demo54[dates]` 처럼 이름(extra)을 부른 사람만 | 메타데이터의 `extra == "dates"` |
| `[dependency-groups]` | 이 저장소에서 개발하는 사람만. 배포 파일의 메타데이터에는 들어가지 않는다 | 명세: "Build backends MUST NOT include Dependency Group data in built distributions as package metadata." |

- `iniconfig` 는 메타데이터에 없다. 테스트 도구 · 린터처럼 **쓰는 사람에게는 필요 없는 것**을 `dependencies` 에 적으면 그 패키지를 까는 모든 환경에 따라 들어간다.
- `[project.scripts]` 의 한 줄은 환경의 `bin/demo54` 가 된다. 그 파일의 첫 줄도 (3)처럼 환경의 파이썬을 절대 경로로 가리킨다.
- `requires-python` 은 "이 프로젝트가 도는 파이썬의 범위"다. `>=3.13` 으로 고치고 3.12.3 에서 깔자 pip 이 `ERROR: Package 'demo54' requires a different Python: 3.12.3 not in '>=3.13'` 으로 거절했다.
- `[build-system]` 은 이 프로젝트를 **배포 파일로 만들 때** 쓰는 도구를 적는 자리다. 돌리기만 하는 프로젝트에는 없어도 된다. uv 는 기본으로 이 표가 없는 프로젝트를 환경에 깔지 않고 의존성만 깐다(uv 문서: "If the project does not define a build system, it will not be installed." — `tool.uv.package = true` 로 바꿀 수 있다).

의존성 문자열의 범위는 연산자로 적는다. `~=` 가 가장 자주 헷갈린다.

```text
===== 명령: v/bin/python spec.py =====
~=2.8      -> ['2.8.0', '2.8.2', '2.9.0.post0']
~=2.8.0    -> ['2.8.0', '2.8.2']
>=2.8,<3   -> ['2.8.0', '2.8.2', '2.9.0.post0']
==2.8.*    -> ['2.8.0', '2.8.2']
(exit 0)
```

`~=V.N` 은 `>= V.N, == V.*` 와 거의 같다(버전 지정자 명세). **적은 자릿수의 마지막 칸만 오를 수 있다** — `~=2.8` 은 2.x 전체, `~=2.8.0` 은 2.8.x 만이다. 후보는 `2.7` · `2.8.0` · `2.8.2` · `2.9.0.post0` · `3.0.0` · `4.0.0` 여섯이었다.

### (5) 선언은 범위이고 잠금은 확정이다 — 같은 선언이 날마다 다르게 풀린다

`dependencies = ["python-dateutil>=2.8"]` 한 줄만 적은 프로젝트를 두 날짜의 저장소로 잠가 보았다. `--exclude-newer` 는 그 시각 뒤에 올라온 파일을 없는 것으로 치는 uv 의 옵션으로, "10월 1일에 잠갔다"를 다시 만드는 데 썼다.

```text
===== 명령: uv lock --exclude-newer 2026-10-01T00:00:00Z =====
Using CPython 3.12.3 interpreter at: /usr/bin/python3
Resolved 3 packages in 3ms
(exit 0)
===== 명령: lockview =====
exclude-newer = "2026-10-01T00:00:00Z"
requires-dist = [{ name = "python-dateutil", specifier = ">=2.8" }]
name = "python-dateutil"
version = "2.9.0.post0"
dependencies = [
    { name = "six" },
name = "six"
version = "1.17.0"
(exit 0)
===== 명령: grep -c hash = "sha256: uv.lock =====
4
(exit 0)
```

`lockview` 는 `uv.lock` 에서 이름 · 판 · 의존 관계 줄만 고른 `grep` 이고, 여기에는 그 출력에서 프로젝트 자신(`demo54`)의 줄을 빼고 실었다. 잠금 파일에는 선언에 적지 않은 `six` 가 들어 있고, 두 패키지의 배포 파일 넷(소스 묶음과 휠)마다 sha256 해시가 붙었다. 같은 `pyproject.toml` 을 **잠금 파일 없는 새 폴더**에서 오늘 잠그면 이렇게 된다.

```text
===== (라) 같은 pyproject.toml 을 잠금 파일 없이 새 폴더에서 오늘 잠근다 =====
===== 명령: uv lock =====
Using CPython 3.12.3 interpreter at: /usr/bin/python3
Resolved 3 packages in 3ms
(exit 0)
===== 명령: lockview =====
requires-dist = [{ name = "python-dateutil", specifier = ">=2.8" }]
name = "python-dateutil"
version = "4.0.0"
dependencies = [
    { name = "tzdata" },
name = "tzdata"
version = "2026.6"
(exit 0)
```

- PyPI 에 `python-dateutil 3.0.0` 이 2026-10-21 에, `4.0.0` 이 2026-11-01 에 올라왔다(PyPI JSON API 의 `upload_time`). `>=2.8` 은 위쪽이 열려 있으므로 **같은 선언이 10월 1일에는 2.9.0.post0 으로, 12월 31일에는 4.0.0 으로** 풀린다(그 사이인 10월 31일로 잘라 잠그면 3.0.0 이었다). 전이 의존성도 `six` 에서 `tzdata` 로 바뀌었다.
- 잠금 파일이 **있는** 폴더에서는 오늘 `uv lock` 을 다시 돌려도 2.9.0.post0 이 그대로였다. uv 는 잠긴 판이 선언의 범위 안에 있으면 그 판을 고르고, 새 판이 올라왔다는 것만으로는 잠금 파일을 낡았다고 보지 않는다(uv 문서: "uv will prefer the previously locked versions of packages" · "uv will not consider lockfiles outdated when new versions of packages are released").
- 그래서 잠금 파일을 git 에 넣는다(uv 문서: "This file should be checked into version control"). 선언만 넣으면 동료와 배포 서버는 **자기가 까는 날, 범위 안의 최신 판**을 받는다.

판을 올리는 것은 따로 하는 명령이다. 올리고 나면 전이 의존성에 기대던 코드가 깨질 수 있다.

```text
===== 명령: uv lock --upgrade =====
Resolved 3 packages in 55ms
Updated python-dateutil v2.9.0.post0 -> v4.0.0
Removed six v1.17.0
Added tzdata v2026.6
(exit 0)
===== 명령: uv run uses_six.py =====
Traceback (most recent call last):
  File "<실험>/w4/uses_six.py", line 1, in <module>
    import six
ModuleNotFoundError: No module named 'six'
(exit 1)
```

`uses_six.py` 는 `import six` 한 줄로 시작하는 파일이다. `six` 는 이 프로젝트가 적은 적 없는, `python-dateutil` 이 데려온 패키지다. 올리기 전에는 돌았다(`six = 1.17.0`). **직접 `import` 하는 패키지는 직접 적는다** — 전이 의존성은 남의 사정으로 사라진다.

### (6) 선언 · 잠금 파일 · 환경이 어긋났을 때

셋은 따로 있는 파일과 폴더라 서로 어긋날 수 있다. `dependencies` 에 `"idna>=3"` 을 더하고 잠금 파일과 환경은 그대로 둔 채 네 명령을 돌렸다.

```text
===== 명령: uv lock --check =====
Resolved 4 packages in 4ms
error: The lockfile at `uv.lock` needs to be updated, but `--check` was provided.
  cause: Requirements for `demo54==0.1.0` differ; added: idna>=3

hint: To update the lockfile, run `uv lock`.
(exit 1)
===== 명령: uv sync --locked =====
Resolved 4 packages in 3ms
error: The lockfile at `uv.lock` needs to be updated, but `--locked` was provided.
===== 명령: uv sync --frozen =====
Checked 2 packages in 0.05ms
(exit 0)
===== 명령: uv sync =====
Resolved 4 packages in 3ms
Installed 1 package in 5ms
 + idna==3.22
(exit 0)
```

| 명령 | 선언과 잠금 파일이 다르면 | 어디에 쓰나 |
|---|---|---|
| `uv sync` · `uv run` | 잠금 파일을 고치고 환경을 맞춘다 | 개발 중 |
| `uv lock --check` · `uv sync --locked` | 고치지 않고 오류로 끝난다 | CI · 배포 — 잠금 파일을 갱신하지 않은 커밋을 잡는다 |
| `uv sync --frozen` | 선언을 보지 않고 잠금 파일대로 깐다 | 잠금 파일만 믿고 깔아야 할 때(`idna` 는 깔리지 않았다) |

환경 쪽이 어긋난 경우도 보았다. 선언에도 잠금 파일에도 없는 `packaging` 을 `uv pip install` 로 환경에 넣은 뒤다.

```text
===== 명령: uv run main.py =====
ok
(exit 0)
===== 명령: uv pip freeze =====
idna==3.22
packaging==25.0
python-dateutil==2.9.0.post0
six==1.17.0
(exit 0)
===== 명령: uv sync =====
Resolved 4 packages in 0.83ms
Uninstalled 1 package in 0.59ms
 - packaging==25.0
(exit 0)
```

`uv sync` 는 잠금 파일에 없는 패키지를 **지운다**(uv 문서: `uv sync` performs "exact" syncing by default). `uv run` 은 모자란 것만 채우고 남는 것은 둔다. 손으로 깐 패키지에 기대는 코드는 내 환경에서만 돌다가 `uv sync` 한 번에, 또는 동료의 환경에서 깨진다. 환경을 지우고 `uv sync --locked` 로 다시 만들자 같은 세 패키지가 같은 판으로 깔렸다 — (3)의 "다시 만든다"가 이 명령이다.

**문서와 달랐던 자리(이 PC의 관찰 — uv 0.14.0)** — uv 문서는 잠긴 판이 아직 범위 안에 들게 선언을 좁히면 잠금 파일을 최신으로 본다고 적는다("the lockfile will still be considered up-to-date"). 그런데 `>=2.8,<3` 을 `>=2.9,<3` 으로 좁히자 `uv lock --check` 가 실패했다.

```text
  cause: Requirements for `demo54==0.1.0` changed from `python-dateutil>=2.8, <3` to `python-dateutil>=2.9, <3`
```

`uv.lock` 에 선언의 범위(`requires-dist`)가 함께 적혀 있고, uv 0.14.0 은 이것이 지금의 선언과 다르면 잠긴 판이 범위 안에 있어도 어긋난 것으로 본다(소스 `crates/uv-lock/src/lock/mod.rs` 의 `satisfies_requires_dist`). 이어서 `uv lock` 을 돌리면 판은 2.9.0.post0 그대로이고 그 줄만 `>=2.9,<3` 으로 바뀌었다.

### (7) pip 쪽의 잠금 — `freeze` · 해시 검사 · `pylock.toml`

uv 없이 pip 만으로도 같은 일을 단계로 나눠 할 수 있다. 가장 약한 단계가 `pip freeze` 다.

```text
===== 명령: cat requirements.in =====
python-dateutil>=2.8,<3
(exit 0)
===== 명령: v/bin/python -m pip freeze =====
python-dateutil==2.9.0.post0
six==1.17.0
(exit 0)
```

`freeze` 는 **환경에 지금 깔린 것**을 `==` 로 적는다. 전이 의존성까지 고정되지만(pip 문서: "This would pin not only the top-level packages, but also all of their transitive dependencies.") 약점이 둘 있다. 내가 바란 범위(`>=2.8,<3`)와 데려온 것(`six`)이 한 파일에 섞여 구분되지 않고, 손으로 깐 것도 함께 적힌다. 그리고 판 번호만 맞으면 **파일의 내용이 달라도** 모른다. 둘째 약점을 막는 것이 해시 검사다.

```text
===== 명령: cat partial.txt =====
python-dateutil==2.9.0.post0 --hash=sha256:a8b2bc7bffae282281c8140a97d3aa9c14da0b136dfe83f850eea9a5f7470427
six==1.17.0
(exit 0)
===== 명령: v3/bin/python -m pip install --quiet --no-cache-dir -r partial.txt =====
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements. Here is a list of those requirements along with the hashes their downloaded archives actually had. Add lines like these to your requirements files to prevent tampering. (If you did not enable --require-hashes manually, note that it turns on automatically when any package has a hash.)
    six==1.17.0 --hash=sha256:4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274
(exit 1)
```

- 한 줄에라도 `--hash` 가 있으면 기본으로 모든 줄에 해시가 있어야 한다(pip 문서: "hash-checking is an all-or-nothing proposition"). pip 26.2 부터는 `--no-require-hashes` 로 이 요구를 끌 수 있고, 그러면 해시를 적은 줄만 검사한다. 해시 없는 줄 하나로 다른 코드가 들어올 수 있으면 나머지의 검사가 뜻을 잃기 때문이다.
- `six` 의 해시 끝 글자를 바꾼 파일은 `THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE` 로 실패했고, 그 뒤 `pip freeze` 는 비어 있었다. 해시가 맞는 `python-dateutil` 도 깔리지 않았다 — 하나라도 틀리면 아무것도 깔지 않는다.
- 해시가 막는 것은 저장소나 HTTPS 인증서 쪽이 뚫렸을 때와, 같은 판 번호로 내용이 바뀌는 경우다(pip 문서: "This protects against a compromise of PyPI or the HTTPS certificate chain."). 뒤의 것은 그것을 허락하는 저장소의 이야기다 — PyPI 는 판 번호를 올리지 않고 내용을 바꾸는 것을 막는다고 같은 문서가 적는다.

이 해시 달린 목록을 도구마다 다른 꼴로 적던 것을 하나로 정한 표준이 `pylock.toml` 이다(PEP 751 — 2025-03-31 승인, 명세: "for specifying dependencies to enable reproducible installation in a Python environment").

```text
===== 명령: uv export --quiet --format pylock.toml -o pylock.toml =====
(exit 0)
===== 명령: grep -E ^(lock-version|created-by|requires-python|name|version|\[\[packages\]\]) pylock.toml =====
lock-version = "1.0"
created-by = "uv"
requires-python = ">=3.12"
[[packages]]
name = "python-dateutil"
version = "2.9.0.post0"
[[packages]]
name = "six"
version = "1.17.0"
(exit 0)
===== 명령: v/bin/python -m pip install --quiet -r pylock.toml =====
WARNING: Using pylock.toml as a requirements source is an experimental feature. It may be removed/changed in a future release without prior warning.
(exit 0)
```

uv 가 쓴 파일을 pip 이 읽어 같은 판을 깔았다(뒤의 `pip freeze` 가 `python-dateutil==2.9.0.post0` · `six==1.17.0` 이었다). 다만 pip 쪽은 만드는 명령(`pip lock` — 25.1, 2025-04-26)도 읽는 기능(`-r pylock.toml` — 26.1, 2026-04-26)도 26.3.1 에서 아직 실험 표시가 붙어 있다(위 경고 · pip `NEWS.rst`). `uv.lock` 자체는 uv 만 읽는다(uv 문서: "The `uv.lock` format is specific to uv and not usable by other tools.").

### (8) uv 가 한 명령으로 묶는 것

(1) ~ (7)의 조각을 uv 의 명령에 대어 보면 새로 배울 개념은 없다. 묶였을 뿐이다.

| uv 명령 | 하는 일 | 같은 일을 하는 조각 |
|---|---|---|
| `uv venv` | `.venv` 를 만든다 | `python3 -m venv .venv`(1) |
| `uv lock` | 선언을 풀어 `uv.lock` 을 쓴다 | `pip lock` · 해시 달린 요구 파일 만들기(7) |
| `uv sync` | 잠금 파일대로 `.venv` 를 맞춘다(남는 것은 지운다) | `pip install -r`(7) + 남는 것 지우기 |
| `uv run 명령` | 잠그고 · 맞추고 · 환경의 파이썬으로 돌린다 | `uv lock` + `uv sync` + `.venv/bin/python`(2) |
| `uv add 패키지` | `pyproject.toml` 에 한 줄을 더하고 잠그고 맞춘다 | 파일 고치기(4) + `uv lock` + `uv sync` |

- `uv run` 은 활성화를 요구하지 않는다. (2)에서 본 대로 환경의 파이썬을 경로로 부르는 것과 같은 일이어서다. `uv run main.py` 의 `sys.prefix` 는 `<실험>/w4/.venv` 였다.
- `uv sync` 는 `[dependency-groups]` 의 `dev` 를 기본으로 함께 깔고, extra 는 부를 때만 깐다(uv 문서: "The `dev` group is special-cased and synced by default." · "uv does not sync extras by default."). (4)의 프로젝트에서 `uv sync` 는 `iniconfig` 를 깔았고, `uv sync --no-dev --extra dates` 는 그것을 지우고 `python-dateutil` 과 `six` 를 깔았다. 배포 환경에는 `--no-dev` 를 쓴다.
- `.venv` 는 `git status` 에 보이지 않았다. uv 가 그 폴더 안에 `.gitignore` 를 함께 만든다 — 내용은 `*` 한 글자다(uv 문서: "it is automatically excluded from `git` with an internal `.gitignore` file").

## 문법 — 형태와 규칙

1. 가상 환경인가는 `sys.prefix != sys.base_prefix` 로 본다. `VIRTUAL_ENV` 로 보지 않는다.
2. 환경은 옮기거나 복사하지 않는다. 스크립트의 첫 줄과 `pyvenv.cfg` 의 `home` 이 만든 PC의 절대 경로다. 지우고 잠금 파일로 다시 만든다.
3. `dependencies` 는 쓰는 사람 모두가 받는 것, `optional-dependencies` 는 부른 사람만, `dependency-groups` 는 개발하는 사람만 받는다.
4. 선언에는 범위를, 잠금 파일에는 확정된 판과 해시를 둔다. 둘 다 git 에 넣고 환경은 넣지 않는다.
5. 직접 `import` 하는 패키지는 직접 선언한다.
6. CI 와 배포는 `--locked`(또는 해시 검사)로 깐다. 잠금 파일을 고치는 명령을 거기서 돌리지 않는다.

## 어디서 틀리나

### 「활성화했으니 이 환경에서 돈다」

활성화는 `PATH` 와 `VIRTUAL_ENV` 같은 셸의 변수만 바꾼다((2)절). 스크립트의 첫 줄이나 서비스 설정이 `/usr/bin/python3` 을 경로로 부르면 환경 밖에서 돈다.

### 「`requirements.txt` 에 범위를 적어 뒀으니 같은 것이 깔린다」

범위는 까는 날, 그 범위 안의 최신 판으로 풀린다((5)절). 이번에는 10월 1일과 12월 31일 사이에 주 판 번호가 둘 올랐고 전이 의존성이 바뀌었다.

### 「`pip freeze` 를 했으니 잠갔다」

판은 고정되지만 해시가 없고, 손으로 깐 것까지 섞여 적힌다((7)절).

### 「내 환경에서 `import` 가 되니 선언할 필요가 없다」

전이 의존성이거나 손으로 깐 패키지일 수 있다. 앞의 것은 `--upgrade` 에서((5)절), 뒤의 것은 `uv sync` 에서((6)절) 사라진다.

### 「테스트 도구도 `dependencies` 에 적는다」

그 패키지를 까는 모든 환경에 따라 들어간다((4)절). `[dependency-groups]` 에 적는다.

## 표준 · 도구 · 이 PC의 관찰

| 사실 | 층 | 근거 |
|---|---|---|
| `pyvenv.cfg` 가 있으면 `sys.prefix` 가 그 폴더가 되고 `sys.base_prefix` 는 기반의 자리다 | 표준 | `site` · `venv` 문서 |
| `include-system-site-packages` 가 `true` 가 아니면 기반의 `site-packages` 를 찾지 않는다 | 표준 | `site` 문서 |
| 의존성 그룹은 배포 파일의 메타데이터에 넣지 않는다 | 표준 | dependency groups 명세 |
| `~=V.N` 은 `>= V.N, == V.*` | 표준 | version specifiers 명세 |
| `uv sync` 가 잠금 파일에 없는 패키지를 지운다 | 도구(uv) | uv 문서 + (6)절 |
| `--hash` 가 한 줄에라도 있으면 기본으로 전부에 요구한다 | 도구(pip) | pip 문서 + (7)절 |
| `python3 -m venv` 가 `ensurepip` 없이 실패한다 | 이 PC의 관찰(Ubuntu 24.04) | (1)절 |
| `python-dateutil>=2.8` 이 오늘 `4.0.0` 으로 풀린다 | 이 PC의 관찰(2026-12-31 의 PyPI) | (5)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 까닭 |
|---|---|---|
| 돌리기만 하는 서비스 · 스크립트 묶음 | `pyproject.toml` + 잠금 파일, `[build-system]` 없이 | 배포 파일을 만들지 않는다 |
| 남이 가져다 쓰는 라이브러리 | `dependencies` 는 **넓은 범위**로, 잠금 파일은 내 개발과 CI 에만 | 까는 쪽이 읽는 메타데이터에는 잠금 파일이 아니라 `dependencies` 의 범위가 실리고((4)절), 좁은 범위는 쓰는 쪽의 다른 패키지와 부딪친다 |
| CI · 배포 | `uv sync --locked --no-dev` 또는 `pip install --require-hashes -r` | 잠근 것과 다른 것이 깔리면 실패해야 한다 |
| 파이썬이 아닌 라이브러리(C 컴파일러 · 시스템 패키지)까지 맞춰야 한다 | 이 도구들 밖(컨테이너 이미지 등) | 가상 환경은 파이썬 패키지의 자리만 나눈다 |

## 핵심 문장

1. 가상 환경은 `pyvenv.cfg` 가 든 폴더이고, 파이썬은 **자기가 불린 경로** 옆에서 그 파일을 찾아 환경을 정한다.
2. 활성화는 `PATH` 를 바꾸는 편의다. 환경을 정하는 것은 어느 `python` 이 도느냐다.
3. 선언은 범위라서 날마다 다르게 풀린다. 잠금 파일은 한 번 푼 결과를 판과 해시로 적어 그 날을 고정한다.
4. `uv sync` 는 잠금 파일을 기준으로 환경을 맞추고 남는 것을 지운다. `--locked` 는 선언과 잠금 파일이 다르면 실패한다.
5. 직접 `import` 하는 것은 직접 선언한다. 전이 의존성은 판을 올릴 때 사라질 수 있다.

## 관련 자료

* 선행: [42-modules-packages-and-import](../42-modules-packages-and-import/2-summary.md) — `import` 가 `sys.path` 를 어떻게 쓰는가는 그쪽이 정본이다. 여기는 그 목록에 어느 `site-packages` 가 드는가부터 다룬다.
* 원리: [cs/language/19 — 모듈과 의존성 해석](../../../../cs/language/19-modules-and-dependency-resolution/2-summary.md) — 범위를 판으로 푸는 해석기와 락파일(이 글의 잠금 파일)을 언어와 상관없이 다룬다. 해시가 막지 못하는 공격은 [cs/security/25 — 공급망 보안](../../../../cs/security/25-supply-chain-security/2-summary.md)이 다룬다.
* 변천사: [history/python 04편 — 패키징 생태계](../../../../history/python/04-패키징-생태계/post.md) — distutils 에서 uv 까지 왜 이렇게 갈라졌는가. 잠금 파일이 필요해진 까닭(`requirements.txt` 의 한계)도 그쪽이 길게 다룬다.
* 실제 사고: [issue/python — 모듈 해석과 우연한 통과](../../../../issue/python/module-resolution-and-accidental-pass/2-summary.md) — `sys.path` 에 우연히 든 폴더 덕에 테스트가 통과한 경우.
* 공식 문서: [venv(3.12)](https://docs.python.org/3.12/library/venv.html) · [site(3.12)](https://docs.python.org/3.12/library/site.html) · [pyproject.toml 명세](https://packaging.python.org/en/latest/specifications/pyproject-toml/) · [dependency groups](https://packaging.python.org/en/latest/specifications/dependency-groups/) · [version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/) · [pylock.toml](https://packaging.python.org/en/latest/specifications/pylock-toml/) · [externally managed environments](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) · [pip — secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/) · [pip — repeatable installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/) · [uv — locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) · [uv — project layout](https://docs.astral.sh/uv/concepts/projects/layout/)

## 용어 풀이

* **`pyvenv.cfg`**: 가상 환경의 뿌리에 놓이는 `key = value` 파일. `home` 이 기반 파이썬의 자리다.
* **의존성 지정자(dependency specifier)**: `python-dateutil>=2.8,<3` 처럼 이름과 판의 범위를 적는 문자열.
* **extra**: `[project.optional-dependencies]` 의 키. `패키지[이름]` 으로 불러야 깔린다.
* **의존성 그룹(dependency group)**: `[dependency-groups]` 의 키(PEP 735). 배포 파일의 메타데이터에 들어가지 않는 개발용 목록.
* **휠(wheel)**: 풀어 놓기만 하면 깔리는 배포 파일(`.whl`). 소스 묶음(sdist)은 깔 때 빌드가 필요하다.
* **해시 검사(hash-checking)**: 받은 파일의 sha256 이 적어 둔 값과 같을 때만 까는 pip 의 방식.

## 더 들어가면

* **범위를 적은 줄에 해시를 달면** — pip 문서는 해시 검사에서 요구가 `==` 로 고정돼야 한다고 적는다. 그런데 pip 26.3.1 에 `python-dateutil>=2.8 --hash=…`(2.9.0.post0 휠의 해시)를 주자 오류 없이 2.9.0.post0 이 깔렸다. pip 이 판을 고른 뒤 요구를 `이름==고른 판` 으로 바꿔 놓고 검사하기 때문이다(pip 26.3.1 소스 `resolution/resolvelib/candidates.py` 의 `make_install_req_from_link`). 그래도 `==` 로 적는 쪽이 문서가 정한 쓰임이다.
* **여러 플랫폼의 잠금** — `uv.lock` 은 운영체제 · 파이썬 판마다 달라지는 의존성을 한 파일에 담는다고 문서가 적는다. 이 글은 Linux 한 대에서만 돌렸고 그 차이는 보지 않았다.
* **파이썬 자체의 판** — `requires-python = ">=3.13"` 에서 `uv lock` 은 `No interpreter found for Python >=3.13` 으로 끝났다. uv 는 파이썬을 내려받아 깔 수 있는데 이 실험은 그것을 꺼 두었다(`UV_PYTHON_DOWNLOADS=never`).

## 실행 환경

**기준 소스** — 원문을 받아 문장을 찾은 것만 인용했다. 파이썬 문서는 3.12 가지의 `Doc/library/venv.rst` · `site.rst`, 패키징 명세는 `pypa/packaging.python.org` 의 `source/specifications/`(`pyproject-toml` · `dependency-groups` · `version-specifiers` · `pylock-toml` · `virtual-environments` · `externally-managed-environments`), pip 은 `docs/html/topics/`(`secure-installs` · `repeatable-installs`)와 `NEWS.rst`, uv 는 `docs/concepts/projects/`(`layout` · `sync` · `dependencies`)와 `docs/concepts/resolution.md` 다. 문서와 달랐던 두 자리는 uv 0.14.0 과 pip 26.3.1 의 소스에서 까닭을 찾았다. 받은 날은 2026-12-31 기준이고 주 가지(main)의 글이다.

**실행 검증** — 이 글의 출력은 전부 이 PC에서 돌려 나온 것이다. 지어낸 출력은 없다. 실험마다 새 폴더에서 돌렸고 uv 의 캐시도 실험 폴더 안에 두었다. 긴 출력은 줄을 골라 실었고 고른 줄의 글자는 그대로다.\
**날짜에 따라 달라지는 출력** — (5)절의 `4.0.0` · `tzdata 2026.6`, 곳곳의 `idna==3.22` · `iniconfig==2.3.1` 은 2026-12-31 의 PyPI 가 준 판이다. 다른 날 돌리면 다른 수가 나오는 것이 이 주제의 내용이다. `--exclude-newer 2026-10-01T00:00:00Z` 를 준 블록과 `<3` 으로 막은 블록(2.9.0.post0 · six 1.17.0)은 그 범위에 새 판이 올라오지 않는 한 같다.\
**돌리지 않은 것** — Windows · macOS 의 활성화 스크립트, `uv python install`, (8)절 표의 `uv venv` 와 `uv add`(uv 문서의 설명을 옮겼다), 옵션 없는 `python3 -m venv` 가 pip 을 넣어 주는 보통의 경우(이 PC에는 `python3-venv` 가 없다).
