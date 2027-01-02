# python/syntax/54-venv-pyproject-and-dependency-locking — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 표준 라이브러리의 세 줄은 같고 바깥 패키지의 자리만 다르다 — 파이썬은 불린 경로 옆에서 `pyvenv.cfg` 를 찾는다

**출력**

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

**왜 그런가**

- 같은 줄은 `base_prefix = /usr` 와 표준 라이브러리의 세 줄(`python312.zip` · `python3.12` · `lib-dynload`)이다. 가상 환경은 기반 파이썬의 표준 라이브러리를 같이 쓴다.
- 다른 줄은 `executable` · `prefix` · `가상 환경인가` 와 바깥 패키지의 자리다. 기반의 세 폴더(사용자 `site-packages` 와 `dist-packages` 둘)가 빠지고 환경의 `site-packages` 하나가 들어왔다.
- 파이썬은 시작할 때 실행 파일이 있는 폴더나 그 위 폴더에서 `pyvenv.cfg` 를 찾는데, 링크를 실제 파일의 자리로 바꾸지 않고 **불린 경로** 기준으로 찾는다. `v1/bin/python` 으로 불리면 `v1/pyvenv.cfg` 가 보이고, `/usr/bin/python3` 으로 불리면 보이지 않는다. 실행 파일은 하나여도 환경은 경로가 정한다.
- 찾으면 `sys.prefix` 가 그 폴더가 되고 `sys.base_prefix` 는 기반의 자리로 남는다. 둘이 다른지가 가상 환경의 판별법이다.
- `include-system-site-packages` 를 `true` 로 고치면 환경의 `site-packages` **뒤에** 기반의 세 폴더가 다시 붙는다. 격리가 풀려 기반에 깔린 패키지가 보인다.

### 2. ① `/usr` · 없음 ② 환경 · 없음 ③ 환경 · 환경 ④ `/usr` · 환경 — 활성화는 `PATH` 와 `VIRTUAL_ENV` 를 바꿀 뿐이다

**출력**

```text
prefix = /usr / VIRTUAL_ENV = 없음
prefix = <실험>/w2q/v1 / VIRTUAL_ENV = 없음
prefix = <실험>/w2q/v1 / VIRTUAL_ENV = <실험>/w2q/v1
prefix = /usr / VIRTUAL_ENV = <실험>/w2q/v1
```

**왜 그런가**

- 활성화는 환경의 `bin` 을 `PATH` 맨 앞에 넣고 `VIRTUAL_ENV` 를 세운다. 그래서 ③ 의 `python3` 은 환경의 것으로 잡힌다. 파이썬 쪽의 무엇을 바꾸는 것이 아니다.
- ② 는 활성화하지 않았는데 환경에서 돌았다. 환경을 정하는 것은 **어느 경로의 `python` 이 도느냐**다(1번).
- ④ 는 활성화한 채인데 환경 밖이다. `VIRTUAL_ENV` 는 셸이 세운 글자라 그대로 넘어왔지만 기반 파이썬을 경로로 불렀으므로 `prefix` 는 `/usr` 다. 그래서 `VIRTUAL_ENV` 는 판별의 근거가 못 되고, `sys.prefix != sys.base_prefix` 로 본다.
- cron · systemd 처럼 셸의 활성화가 이어지지 않는 자리에서는 `/…/v1/bin/python 스크립트.py` 처럼 환경의 파이썬을 절대 경로로 적는다. venv 문서도 활성화 없이 환경의 인터프리터를 경로로 부르면 된다고 적는다.

### 3. `bin/pip` 은 실행되지 않고 `python -m pip` 은 돈다 — 첫 줄에 옛 자리의 절대 경로가 적혀 있다

**출력**

```text
===== 명령: mv v1 moved =====
(exit 0)
===== 명령: moved/bin/pip --version =====
./common.sh: line 7: moved/bin/pip: cannot execute: required file not found
(exit 127)
===== 명령: moved/bin/python -m pip --version =====
pip 26.3.1 from <실험>/w3/moved/lib/python3.12/site-packages/pip (python 3.12)
(exit 0)
```

**왜 그런가**

- `bin/pip` 은 파이썬 스크립트이고 첫 줄 `#!<실험>/w3/v1/bin/python` 이 그것을 돌릴 인터프리터다. 폴더 이름이 바뀌자 그 경로에 파일이 없어 실행되지 못했다(셸이 돌려준 종료 상태 127).
- `moved/bin/python -m pip` 은 첫 줄을 거치지 않는다. 옮긴 자리의 `python` 이 자기 옆의 `pyvenv.cfg` 를 찾아 그 환경의 `site-packages` 에서 `pip` 모듈을 읽는다.
- 얻는 것: 첫 줄이 절대 경로라서 `PATH` 가 무엇이든, 활성화하지 않아도 그 명령은 자기 환경의 파이썬으로 돈다.
- 잃는 것: 환경을 옮기거나 복사할 수 없다. venv 문서는 환경을 일반적으로 옮길 수 없는 것("inherently non-portable, in the general case")이라 적는다.
- 문서가 적는 방법은 새 자리에서 **다시 만드는 것**이다. 그러려면 무엇을 깔았는지가 환경 밖의 파일(요구 파일 · 잠금 파일)에 있어야 한다.

### 4. 메타데이터에는 `idna` 와 조건 붙은 `python-dateutil` 이 실리고 `iniconfig` 는 실리지 않는다

**출력**

```text
===== 명령: unzip -p dist/demo54-0.1.0-py3-none-any.whl demo54-0.1.0.dist-info/METADATA | grep -E '^(Name|Version|Requires|Provides)' =====
Name: demo54
Version: 0.1.0
Requires-Python: >=3.12
Requires-Dist: idna>=3
Provides-Extra: dates
Requires-Dist: python-dateutil<3,>=2.8; extra == "dates"
===== 명령: v/bin/python -m pip freeze =====
demo54 @ file://<실험>/w7/dist/demo54-0.1.0-py3-none-any.whl#sha256=be498ed438c242afc5ef5ff048b90d60467b25c1a32c9a7166a40845c51a6a39
idna==3.22
python-dateutil==2.9.0.post0
six==1.17.0
(exit 0)
===== 명령: v/bin/python spec.py =====
~=2.8      -> ['2.8.0', '2.8.2', '2.9.0.post0']
~=2.8.0    -> ['2.8.0', '2.8.2']
>=2.8,<3   -> ['2.8.0', '2.8.2', '2.9.0.post0']
==2.8.*    -> ['2.8.0', '2.8.2']
(exit 0)
```

가운데 `pip freeze` 는 `demo54[dates]` 로 깐 뒤의 것이다. extra 없이 깐 뒤에는 `demo54` 와 `idna==3.22` 두 줄뿐이었다.

**왜 그런가**

- `dependencies` 의 `idna>=3` 은 조건 없는 `Requires-Dist` 가 된다(환경 조건을 달지 않았으므로). 이 패키지를 까는 사람은 모두 받는다.
- `optional-dependencies` 의 `dates` 는 `Provides-Extra: dates` 와 `extra == "dates"` 라는 조건이 붙은 `Requires-Dist` 가 된다. `demo54[dates]` 로 부른 사람만 `python-dateutil` 과 그 전이 의존성 `six` 를 받는다.
- `[dependency-groups]` 의 `iniconfig` 는 메타데이터에 없다. 명세가 빌드 도구에게 의존성 그룹을 배포 파일의 메타데이터에 넣지 말라고 정한다. 이 저장소에서 개발하는 사람만 받는다(예: `uv sync`).
- 테스트 도구를 `dependencies` 에 적으면 조건 없는 `Requires-Dist` 가 되어 이 패키지를 쓰는 모든 환경에 따라 깔린다.
- `~=2.8` 은 `>=2.8, ==2.*` 라서 `2.8.0` · `2.8.2` · `2.9.0.post0` 을 받고, `~=2.8.0` 은 `>=2.8.0, ==2.8.*` 라서 `2.8.0` · `2.8.2` 만 받는다. 적은 자릿수의 마지막 칸만 오를 수 있다.

### 5. ㉮ · ㉯ 는 2.9.0.post0 + six, 새 폴더는 4.0.0 + tzdata — ㉰ 뒤에는 `import six` 가 깨진다

**출력**

```text
===== 명령: uv lock --exclude-newer 2026-10-01T00:00:00Z =====
Using CPython 3.12.3 interpreter at: /usr/bin/python3
Resolved 3 packages in 3ms
(exit 0)
===== (나) 오늘, 날짜 제한 없이 다시 잠근다 =====
===== 명령: uv lock =====
Using CPython 3.12.3 interpreter at: /usr/bin/python3
Resolving despite existing lockfile: Global exclude-newer cutoff removed
Resolved 3 packages in 3ms
(exit 0)
===== 명령: lockview =====
version = 1
name = "demo54"
version = "0.1.0"
dependencies = [
    { name = "python-dateutil" },
requires-dist = [{ name = "python-dateutil", specifier = ">=2.8" }]
name = "python-dateutil"
version = "2.9.0.post0"
dependencies = [
    { name = "six" },
name = "six"
version = "1.17.0"
(exit 0)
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

**왜 그런가**

- ㉮ 는 10월 1일 뒤에 올라온 3.0.0 과 4.0.0 을 없는 것으로 치므로 `>=2.8` 에서 가장 새 판은 2.9.0.post0 이고, 그 판이 필요로 하는 `six 1.17.0` 이 함께 적힌다.
- ㉯ 는 날짜 제한이 없는데도 2.9.0.post0 을 그대로 둔다. uv 는 이미 잠긴 판이 선언의 범위 안에 있으면 그 판을 고른다. 새 판이 올라왔다는 것만으로 잠금 파일을 낡았다고 보지 않는다.
- 잠금 파일이 없는 새 폴더에서는 기댈 잠긴 판이 없으므로 오늘의 가장 새 판 `4.0.0` 과 그 전이 의존성 `tzdata` 가 적힌다(정리 글 (5)절의 둘째 출력). **같은 선언이 푼 날에 따라 다른 결과가 된다.**
- ㉰ 는 잠긴 판을 버리고 다시 푼다. `python-dateutil` 이 4.0.0 으로 오르고 `six` 가 잠금 파일에서 빠진다. `uv sync` 가 환경에서 `six` 를 지우므로 `uses_six.py` 는 `ModuleNotFoundError` 로 끝난다.
- 규칙: **직접 `import` 하는 패키지는 직접 선언한다.** `six` 는 이 프로젝트가 적은 적 없는 전이 의존성이었고, 남의 패키지가 판을 올리며 버리자 함께 사라졌다.
- 잠금 파일을 git 에 넣지 않으면 동료는 선언만 받아 자기가 까는 날, 범위 안의 최신 판(오늘이면 4.0.0)을 받는다.

### 6. `--check` 와 `--locked` 는 실패, `--frozen` 은 성공하되 `idna` 를 깔지 않고, `uv sync` 에서 처음 깔린다

**출력**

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
  cause: Requirements for `demo54==0.1.0` differ; added: idna>=3

hint: To update the lockfile, run `uv lock`.
(exit 1)
===== 명령: uv sync --frozen =====
Checked 2 packages in 0.05ms
(exit 0)
===== 명령: uv pip freeze =====
python-dateutil==2.9.0.post0
six==1.17.0
(exit 0)
===== 명령: uv sync =====
Resolved 4 packages in 3ms
Installed 1 package in 5ms
 + idna==3.22
(exit 0)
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

**왜 그런가**

- `uv lock --check` 와 `uv sync --locked` 는 선언과 잠금 파일이 다르면 잠금 파일을 고치지 않고 오류로 끝난다(종료 상태 1). 둘은 같은 검사다.
- `uv sync --frozen` 은 선언을 보지 않고 잠금 파일대로만 깐다. 성공하지만 잠금 파일에 없는 `idna` 는 깔리지 않았다.
- 옵션 없는 `uv sync` 가 잠금 파일을 고치고(패키지 넷으로 다시 풀었다) 환경에 `idna` 를 깐다. `idna` 가 처음 깔리는 것은 여기다.
- 손으로 넣은 `packaging` 은 `uv run` 뒤에는 남고 `uv sync` 뒤에는 지워진다. `uv sync` 는 잠금 파일에 없는 것을 지우는 맞춤이 기본이고, `uv run` 은 모자란 것만 채운다.
- CI 에서는 `--locked`(또는 `uv lock --check`)를 쓴다. 선언을 고치고 잠금 파일을 갱신하지 않은 커밋을 실패로 드러내야 하기 때문이다. 옵션 없는 `uv sync` 는 CI 안에서 조용히 다시 풀어, 저장소에 없는 잠금 상태로 테스트를 돌리게 된다.

### 7. 해시가 없고 섞여 적힌다 — 해시는 한 줄에라도 있으면 전부에 요구되고, 하나라도 틀리면 아무것도 깔리지 않는다

**출력**

```text
===== 명령: v3/bin/python -m pip install --quiet --no-cache-dir -r partial.txt =====
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements. Here is a list of those requirements along with the hashes their downloaded archives actually had. Add lines like these to your requirements files to prevent tampering. (If you did not enable --require-hashes manually, note that it turns on automatically when any package has a hash.)
    six==1.17.0 --hash=sha256:4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274
(exit 1)
===== (다) 두 줄 다 해시를 달되 six 의 해시 끝 글자를 바꾼 파일 =====
===== 명령: v3/bin/python -m pip install --quiet --no-cache-dir -r tampered.txt =====
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.
    six==1.17.0 from https://files.pythonhosted.org/packages/b7/ce/149a00dd41f10bc29e5921b496af8b574d8413afcd5e30dfa0ed46c2cc5e/six-1.17.0-py2.py3-none-any.whl (from -r tampered.txt (line 2)):
        Expected sha256 4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3270
             Got        4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274

(exit 1)
===== 명령: v3/bin/python -m pip freeze =====
(exit 0)
```

**왜 그런가**

- `pip freeze` 의 모자란 점 하나: 환경에 깔린 것을 전부 `==` 로 적으므로 내가 바란 것과 데려온 것(전이 의존성), 손으로 깐 것이 한 파일에 섞여 구분되지 않는다. 둘: 판 번호만 적히고 파일의 해시가 없어, 같은 판 번호로 내용이 다른 파일이 와도 모른다.
- `partial.txt` 는 실패한다. 한 줄에라도 `--hash` 가 있으면 pip 은 기본으로 해시 검사를 켜고 **모든 줄**에 해시를 요구한다(26.2 부터 `--no-require-hashes` 로 끌 수 있다). 해시 없는 줄 하나로 다른 코드가 들어올 수 있으면 나머지를 검사한 뜻이 없어서다.
- 해시 한 글자가 틀린 파일에서는 해시가 맞는 `python-dateutil` 도 깔리지 않았다(뒤의 `pip freeze` 가 비었다). 하나라도 틀리면 아무것도 깔지 않는다.
- 해시 검사가 막는 것은 저장소나 HTTPS 인증서 쪽이 뚫려 다른 파일이 오는 경우와, 그것을 허락하는 저장소에서 같은 판 번호로 내용이 바뀌는 경우다.
- `pylock.toml` 은 도구마다 다른 꼴로 적던 "정확한 판 + 해시의 목록"을 하나의 TOML 꼴로 정한 표준이다(PEP 751). pip 26.3.1 에서 만드는 명령 `pip lock` 과 읽는 기능 `-r pylock.toml` 은 둘 다 실험 표시가 붙어 있다.

### 8. 새 개념은 없다 — 환경 만들기 · 잠그기 · 맞추기 · 환경의 파이썬으로 돌리기를 묶었다

**출력**

```text
===== 명령: uv sync =====
Using CPython 3.12.3 interpreter at: /usr/bin/python3
Creating virtual environment at: .venv
Resolved 5 packages in 87ms
   Building demo54 @ file://<실험>/w7
      Built demo54 @ file://<실험>/w7
Prepared 2 packages in 593ms
Installed 3 packages in 2ms
 + demo54==0.1.0 (from file://<실험>/w7)
 + idna==3.22
 + iniconfig==2.3.1
(exit 0)
===== 명령: uv sync --no-dev --extra dates =====
Resolved 5 packages in 1ms
Uninstalled 1 package in 0.82ms
Installed 2 packages in 6ms
 - iniconfig==2.3.1
 + python-dateutil==2.9.0.post0
 + six==1.17.0
(exit 0)
```

**왜 그런가**

- `uv venv` 는 `python3 -m venv .venv` 에, `uv lock` 은 선언을 풀어 해시 달린 목록을 만드는 일(`pip lock`)에, `uv sync` 는 그 목록대로 까는 일(`pip install -r`)에 남는 것 지우기를 더한 것에 해당한다. `uv run` 은 잠그기 · 맞추기를 한 뒤 환경의 파이썬으로 명령을 돌린다.
- `uv run` 에 활성화가 필요 없는 까닭은 2번과 같다. 환경을 정하는 것은 어느 경로의 파이썬이 도느냐이고, uv 가 `.venv` 의 파이썬을 골라 돌린다.
- `uv sync` 는 프로젝트 자신과 `dependencies`(`idna`), 그리고 `dev` 그룹(`iniconfig`)을 깐다. `dev` 그룹은 기본으로 함께 깔리고 extra 는 부를 때만 깔린다.
- `uv sync --no-dev --extra dates` 는 `iniconfig` 를 지우고 `dates` 의 `python-dateutil` 과 전이 의존성 `six` 를 깐다.
- 배포 환경에는 `--no-dev` 쪽을 쓴다(잠금 파일이 어긋나면 실패하게 `--locked` 와 함께). 테스트 도구는 돌리는 데 필요 없다.
- `[build-system]` 이 없으면 uv 는 기본으로 프로젝트 자신을 환경에 깔지 않고 의존성만 깐다. (5)절의 프로젝트가 그랬다 — `uv sync` 가 `python-dateutil` 과 `six` 둘만 깔았다.

### 9. ① · ③ 은 표준, ② 는 도구, ④ · ⑤ 는 이 PC의 관찰이다

- ① **표준** — `site` 모듈 문서와 `venv` 문서가 정한 동작이다. 파이썬의 판이 같으면 어느 PC에서나 같다.
- ② **도구(uv)** — uv 문서가 `uv sync` 의 기본을 그렇게 적고 실행으로 확인했다. pip 에는 이 동작이 없고, uv 의 판이 오르면 바뀔 수 있다.
- ③ **표준** — 의존성 그룹 명세(PEP 735)가 빌드 도구에게 요구하는 규칙이다.
- ④ **이 PC의 관찰** — Ubuntu 24.04 가 `ensurepip` 를 `python3.12-venv` 로 따로 떼어 둔 데서 오는 일이다. `python3-venv` 를 깐 PC나 다른 배포판에서는 pip 이 든 환경이 만들어진다.
- ⑤ **이 PC의 관찰** — 2026-12-31 의 PyPI 에서 본 결과다. 범위로 적은 선언이 어느 판으로 풀리는가는 저장소에 무엇이 올라와 있는가에 달렸고, 다른 날에는 다른 판이 된다. 이것이 잠금 파일이 필요한 까닭이다.

## 실행 검증

출력은 전부 Python 3.12.3(Ubuntu 24.04.5 LTS) · uv 0.14.0 · pip 26.3.1 에서 돌려 나온 것이다. `<실험>` 은 실험 폴더의 절대 경로를, `~` 는 홈 폴더를 바꿔 적은 것이다. 5번의 `lockview` 는 `uv.lock` 에서 이름 · 판 · 의존 관계 줄만 고른 `grep` 이다.
