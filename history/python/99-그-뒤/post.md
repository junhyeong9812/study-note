# Python — 그 뒤 (2026-12 기준)

## 원본이 멈춘 자리

원본 repo 는 여섯 편인데, **편마다 멈춘 자리가 다르다.**\
그래서 한 사건으로 잘라 말할 수 없고, 범위를 여기 밝혀 둔다.

| 원본 | 마지막으로 다룬 것 | 원문의 표현 |
|------|-------------------|-------------|
| `03-현대-Python.md` | **Python 3.13 (2024년 10월)** | 문서 제목부터 "현대 Python (3.5 \~ 3.13)" 이고, 마지막 절이 "## Python 3.13 (2024년 10월)" 이다 |
| `06-핵심-개념-진화.md` | 3.13 의 free-threading·JIT — 둘 다 **실험적** | "free-threading과 JIT 모두 **실험적(experimental)** — 기본 빌드에는 꺼져 있고, 별도 빌드/옵션으로 활성화한다" |
| `04-패키징-생태계.md` | **PEP 751**(`pylock.toml`) 승인과 **pip 25.1**(2025-04) | "Brett Cannon의 **PEP 751**이 2025년 3월 승인되며 … pip은 25.1(2025-04)에 실험적 `pip lock`을 추가했고" |
| `05-데이터-ML-생태계.md` | LLM 시대의 Python — 연도를 못 박지 않는다 | — |

그래서 이 문서의 범위는 이렇다.

- **언어 릴리스**는 **Python 3.13(2024-10) 다음**부터.
- **패키징**은 **2025년 4월 다음**부터.
- 기준일은 **2026-12-22**.\
  처음 판은 **2026-09-20** 까지를 담았고, 그 뒤의 일은 「2026-09-20 뒤」 소제목(6\~8절)과 표의 덧붙인 행으로 이었다.\
  2026-12-10 판 뒤의 12일은 「2026-12-10 뒤」 소제목과 문단 머리의 같은 표시로 한 번 더 이었다 — 표시가 없는 문장은 2026-12-10 판 그대로다.\
  「**정정(2026-12-10)**」은 2026-12-10 에 이미 틀렸거나 낡은 문장을 고친 자리, 「**보충(2026-12-10)**」은 틀리지 않았지만 빠뜨린 사실을 더한 자리다.

원문이 앞을 내다본 문장도 하나 있다.\
`06-핵심-개념-진화.md` 가 PEP 703 의 단계적 도입을 적으면서 **"Python 3.14: PEP 779에 따라 '지원되는(supported)' 상태로 승격"** 이라고 썼다.\
「원문이 「예정」이라 한 것은 어떻게 됐나」 절이 그 자리를 받는다.

## 그 뒤 무슨 일이 있었나

### 1. Python 3.14 — 2025년 10월 7일

원본이 3.13(2024-10)에서 멈춘 뒤 나온 첫 정식 릴리스다.\
연 1회·10월이라는 주기가 그대로 지켜졌다.

공식 「What's New In Python 3.14」가 표제로 드는 PEP 들이다.\
**PEP 779**(free-threading)도 같은 표제 목록에 있지만, 분량이 커서 아래 2절에서 따로 다룬다.

| PEP | 내용 |
|-----|------|
| **PEP 649 · 749** | 애노테이션의 **지연 평가**. 애노테이션을 즉시 평가하지 않고 annotate 함수에 담아 두었다가 필요할 때 평가한다. 들여다보는 도구로 `annotationlib` 모듈이 새로 들어왔다(VALUE·FORWARDREF·STRING 형식) |
| **PEP 750** | **템플릿 문자열(t-string)**. f-string 의 `f` 대신 `t` 접두사를 쓰면, 합쳐진 문자열이 아니라 정적 부분과 보간 부분을 담은 `Template` 객체가 나온다 |
| **PEP 734** | 표준 라이브러리의 **다중 인터프리터** — `concurrent.interpreters` 모듈 |
| **PEP 758** | `as` 절이 없을 때 `except`·`except*` 의 예외 타입 나열에 괄호를 요구하지 않음 |
| **PEP 765** | `finally` 블록을 `return`·`break`·`continue` 로 빠져나가면 컴파일러가 `SyntaxWarning` 을 낸다 |
| **PEP 768** | 외부 디버거를 안전하게 붙이는 인터페이스 — `sys.remote_exec()` |
| **PEP 784** | **Zstandard 압축** — `compression.zstd` 모듈, 그리고 `lzma`·`bz2`·`gzip`·`zlib` 을 묶은 `compression` 패키지 |
| **PEP 776** | Emscripten 을 tier 3 공식 지원 플랫폼으로 |
| **PEP 741** | Python Configuration C API |
| **PEP 761** | 공식 릴리스의 **PGP 서명 중단**. 표제 문장이 "PGP signatures have been discontinued for official releases" 다 — 언어·라이브러리가 아니라 **배포 쪽** 항목이다 |

그 밖에 REPL 의 구문 강조, `python -m asyncio ps PID` / `pstree PID` 같은 asyncio 내부 관찰 명령, 오류 메시지 개선이 들어갔다.

### 2. free-threading — 「실험적」에서 「공식 지원」으로. **기본값은 아니다**

이 문서에서 가장 조심해서 읽어야 할 자리다.

원본은 3.13 의 free-threading 을 **실험적(experimental)** 이라 적었다.\
3.14 에서 그 상태가 올라갔다 — 「What's New In Python 3.14」가 표제 항목으로 이렇게 적는다.

> "**PEP 779**: Free-threaded Python is officially supported"

**그런데 「공식 지원」이 「기본값」이 아니다.**\
PEP 779 본문이 단계를 셋으로 나누어 직접 말한다.

> "Phase II would make the free-threaded build **officially supported but still optional**, and **phase III would make the free-threaded build the default**."

3.14 가 들어간 것은 **Phase II** 다.\
Phase III(기본값)는 아직 오지 않았다.\
즉 **free-threaded 빌드는 여전히 별도 빌드이고, 일반 빌드에는 GIL 이 그대로 있다.**

3.14 에서 실제로 달라진 것:

- PEP 703 의 구현이 완결돼, 임시 우회책들이 영구적 해법으로 교체됐다.
- free-threaded 모드에서도 **특화 적응형 인터프리터(specializing adaptive interpreter)** 가 켜진다.
- 단일 스레드 코드의 성능 손해가 **대략 5\~10%** 로 줄었다.
  원본은 3.13 시점의 수치를 **"약 10\~15% 느리다"** 로 적었으니, 그 폭이 좁혀진 것이다.

> **오해하기 쉬운 자리** — 「Python 3.14 부터 GIL 이 없어졌다」는 틀렸다.\
> 출처가 말하는 것은 **GIL 없는 빌드가 실험 딱지를 떼고 공식 지원 대상이 됐다**는 것이고, **선택 사항(optional)** 임을 같은 문장에서 명시한다.\
> 기본 빌드를 바꾸는 단계는 PEP 779 가 Phase III 라 부르는 별도의 단계다.

### 3. JIT 은 여전히 experimental — 그리고 3.14 의 성능 수치는 JIT 의 것이 아니다

여기도 상태 표현을 그대로 옮긴다.\
「What's New In Python 3.14」의 표제 문장은 이렇다.

> "Windows and macOS binary releases now support the **experimental** just-in-time compiler"

**「실험적」이라는 단어가 그대로 남아 있다.**\
달라진 것은 **공식 바이너리 배포본에서 그 실험 기능을 켤 수 있게 됐다**는 점이다.

그리고 3.14 문서에 실린 「3\~5% 빨라졌다」는 수치는 **JIT 의 것이 아니라 별개 항목의 것**이다.\
문서는 「A new type of interpreter」라는 절을 따로 두고 **tail-call 인터프리터**를 설명한다.

> "It uses tail calls between small C functions that implement individual Python opcodes, rather than one large C `case` statement. … Preliminary benchmarks suggest a geometric mean of **3-5% faster** on the standard `pyperformance` benchmark suite, **depending on platform and architecture**. **The baseline is Python 3.14 built with Clang 19, without this new interpreter.**"

조건을 그대로 옮기면 이렇다.

- 잰 대상: 표준 `pyperformance` 벤치마크 스위트의 **기하평균**
- 비교 베이스라인: **같은 3.14 를 Clang 19 로 빌드하되 이 인터프리터를 뺀 것**
- 전제: **Clang 19 이상**, **x86-64 · AArch64** 에서만 동작. GCC 지원은 "a future release of GCC is expected to support this as well" 로 적힌 예정
- 상태: **"This feature is opt-in for now"** — 기본이 아니다.\
  문서는 PGO(프로파일 기반 최적화)를 함께 켤 것을 강력히 권한다("the only configuration that has been tested and validated")

문서는 이름 때문에 생기는 오해까지 직접 막아 둔다.

> "This is not to be confused with tail call optimization of Python functions, which is currently not implemented in CPython."

> **오해하기 쉬운 자리 둘** —\
> ① 「Python 3.14 의 JIT 덕분에 3\~5% 빨라졌다」는 출처가 하는 말이 아니다.\
> 그 수치는 **tail-call 인터프리터** 절의 것이고, JIT 은 같은 문서에서 여전히 **experimental** 로 불린다.\
> ② 「tail-call 인터프리터」는 **Python 함수의 꼬리 호출 최적화가 아니다.**\
> 문서가 "currently not implemented in CPython" 이라 못 박는다.\
> 바뀐 것은 인터프리터 내부의 C 함수 호출 방식이다.

### 4. 패키징 — `pylock.toml` 이 「만드는 쪽」에서 「읽는 쪽」으로 넘어갔다

원본은 PEP 751 이 승인되고(**2025년 3월** — PEP 페이지의 Resolution 은 **2025-03-31**, Status 는 **Final**), pip 25.1(2025-04)이 실험적 `pip lock` 을 더한 데까지 적었다.\
**즉 그때까지는 「락파일을 만드는」 쪽만 있었다.**\
그 뒤 pip 변경 이력에서 확인되는 것은 이렇다.

| pip 버전 | 날짜 | 변경 이력이 적는 것 |
|----------|------|---------------------|
| 25.1 | 2025-04-26 | "Add a new, *experimental*, `pip lock` command, implementing **PEP 751**" — **원본이 다룬 지점** |
| 25.2 | 2025-07-30 | Python 3.14 지원 선언, 다운로드 자동 재개를 기본으로 |
| 25.3 | 2025-10-24 | 레거시 `setup.py develop` 방식 제거, `--global-option`·`--build-option` 제거 |
| 26.0 | 2026-01-30 | **PEP 723** 인라인 스크립트 메타데이터(`--requirements-from-script`), `--all-releases`·`--only-final`·`--uploaded-prior-to` |
| **26.1** | **2026-04-26** | **"Add experimental support to read requirements from standardized `pylock.toml` files (`-r pylock.toml`)"** |
| 26.2 | 2026-07-29 | `pylock.toml` 의 `upload-time` 필드 지원, `--use-feature=venv-isolation`(실험) |
| 26.2.1 | 2026-08-04 | virtualenv 의 keyring 공급자 수정 |

**읽는 쪽도 여전히 experimental 이다.**\
변경 이력의 문장에 `experimental` 이 그대로 붙어 있다.\
그러니 「이제 파이썬에 표준 락파일이 자리잡았다」로 읽으면 안 된다 — 표준은 Final 이지만, pip 쪽 **구현**은 만드는 쪽·읽는 쪽 모두 실험 단계로 적혀 있다.

uv 쪽은 2026-09-20 현재도 **1.0 이 아니었다**(2026-12-10 에도 아니다 — 8절).\
그때 GitHub 릴리스 목록의 최신은 **0.12.17(2026-09-18)** 이었고, 그 앞도 0.12.x 가 며칠 간격으로 이어진다.\
원본이 uv 를 "Python의 Cargo를 지향"한다고 소개한 도구인데, **버전 번호로 보면 아직 0.x 를 벗어나지 않았다.**

### 5. Python 3.15 — 2026-09-20 현재 **아직 정식이 아니었다**

이 절은 2026-09-20 판의 기록이다.\
3.15 는 그 뒤 **2026-10-09** 에 정식이 됐다 — 6절에 잇는다.

PEP 790(Python 3.15 Release Schedule, Status: Active)이 2026-09-20 에 적고 있던 일정이다.

| 단계 | 날짜 |
|------|------|
| 알파 1 | 2025-10-14 |
| 알파 8 | 2026-04-07 |
| **베타 1**(기능 동결) | 2026-05-07 |
| 베타 4 | 2026-07-18 |
| **RC 1** | 2026-08-04 |
| **RC 2** | 2026-09-01 |
| **정식(final)** | **2026-10-01 예정** (실제로는 RC 3 를 한 번 더 내고 2026-10-09 — 6절) |

**2026-09-20 은 RC 2 와 정식 사이**였다.\
「정정(2026-12-10)」 그때 파이썬 개발자 가이드의 버전 표도 3.15 를 **`prerelease`** 로 적었고, 정식일을 이탤릭(예정)으로 두었다 — 3.13 은 `bugfix`, 3.14 도 `bugfix` 였다.

3.15 의 「What's New」 초안이 2026-09-20 에 표제로 들던 것(그때는 **아직 확정된 정식 릴리스의 내용이 아니었다** — 정식의 표제와 대조한 결과는 6절):

| PEP | 내용 |
|-----|------|
| **PEP 810** | **명시적 지연 임포트** — `lazy import json` 처럼 써서 시작 시간을 줄인다 |
| **PEP 814** | `frozendict` 내장 타입 |
| **PEP 661** | `sentinel` 내장 타입 |
| **PEP 799** | 프로파일링 전용 패키지(`profiling.tracing`·`profiling.sampling`)와 고빈도 표본 프로파일러 **Tachyon** |
| **PEP 831** | 프레임 포인터를 기본 활성화 |
| **PEP 798** | 컴프리헨션 안에서의 언패킹 — `[*L for L in lists]` |
| **PEP 686** | **UTF-8 을 기본 인코딩으로** |
| **PEP 829** | 패키지 시작 설정 파일 |
| **PEP 728 · 747 · 800** | 타입 쪽 — 타입 지정 extra items 를 갖는 `TypedDict`, `TypeForm`, 타입 시스템의 disjoint bases |
| **PEP 803 · 820 · 793** | **free-threaded 빌드용 Stable ABI**(`abi3t`) 등 C API |
| **PEP 782 · 788** | `PyBytesWriter` C API, C API 의 finalization 보호 |

「정정(2026-12-10)」 같은 문서가 그때 JIT 에 대해 "The JIT compiler has been significantly upgraded" 라 적었고, **공식 Windows 64비트 바이너리가 tail-call 인터프리터를 쓰게 된다**고 적었다.\
3.14 에서 opt-in 이던 tail-call 인터프리터가 한 배포 채널의 기본으로 들어가는 셈이다 — **다만 2026-09-20 에는 아직 정식 릴리스가 아닌 문서의 서술이었다**(정식에서 어떻게 됐는지는 6절).

### 2026-09-20 뒤 — 2026-12-10 까지

여기부터가 2026-12-10 판에서 이은 부분이다.\
줄기는 셋이다 — 3.15 의 정식 출시, 3.16 의 일정, 패키징 도구의 다음 버전.

#### 6. Python 3.15.0 — 2026-10-09, 예정보다 8일 늦게

2026-09-20 에 PEP 790 이 적었던 정식일은 2026-10-01 이었다.\
실제로는 그 사이에 **RC 3(2026-10-02)** 이 끼어들었다.\
RC 3 의 릴리스 페이지가 이유를 적는다.

> "We got some last-minute lazy-import release blockers, and it makes sense to include them in 3.15.0 final."

같은 페이지가 그 주에 예정했던 정식을 "postponed until next week" 라 적고, 다음 릴리스를 "3.15.0 final, scheduled for 2026-10-09" 로 둔다.\
PEP 790 의 일정표도 지금은 RC 3 를 **2026-10-02**, 정식을 **2026-10-09** 로 적는다.\
페이지가 말하는 "lazy-import" 는 3.15 의 표제 기능인 PEP 810(명시적 지연 임포트)의 그 기능이다.

정식과 그 뒤의 유지보수 릴리스다(python.org 의 다운로드 목록과 PEP 790 의 일정표).

| 버전 | 날짜 | 비고 |
|------|------|------|
| 3.15.0 rc 3 | 2026-10-02 | 2026-09-20 판이 옮긴 일정표에 없던 세 번째 RC |
| **3.15.0** | **2026-10-09** | 정식 |
| 3.15.1 | 2026-10-21 | 첫 유지보수 릴리스. 릴리스 페이지가 이것도 "an expedited security release" 라 적는다 — 번들 pip 을 26.2.2 로 올렸다(아래) |
| 3.15.2 | 2026-10-25 (python.org) / 2026-10-26 (PEP 790) | 릴리스 페이지가 "an expedited security release" 라 적는다. **두 1차 출처의 날짜가 하루 다르다** |
| 3.15.3 | 2026-12-08 | 기준일 현재 최신 |

3.15.1 과 3.15.2 를 서둘러 낸 까닭은 하나의 인증서 사고다.\
3.15.1 의 릴리스 페이지는 이렇게 적는다.

> "This release upgrades the bundled pip to version 26.2.2, which includes certifi 2026.10.19 to address the eMudhra / emSign CA certificate security incident."

3.15.2 는 한 걸음 더 나가 표준 라이브러리 쪽에서 막았다.

> "This is an expedited security release to address the compromised eMudhra intermediate CA keys. These keys are now blocked by the ssl module as a last resort against their use."

같은 페이지의 보안 항목 목록에는 이 일이 "CVE-2026-115557 gh-160040: Distrust compromised eMudhra intermediate CA keys" 로 올라 있다.\
python.org 의 릴리스 목록을 보면 같은 날 다른 브랜치도 나왔다 — 2026-10-21 에 3.14.9 · 3.13.17, 2026-10-25 에 3.14.10 · 3.13.18 · 3.12.16 · 3.11.18.\
이들도 같은 사고를 다룬다 — 예를 들어 3.13.17 의 페이지는 "This release upgrades the embedded pip to 26.2.2, to upgrade its copy of certifi to 2026.10.19, to address the eMudhra / emSign CA certificate security incident." 라 적고, 3.11.18 의 페이지는 "This expedited release addresses the eMudhra/emSign certificate incident." 라 적는다.

3.15.0 릴리스 페이지가 표제로 드는 PEP 는 **5절 표의 초안 목록과 같다** — PEP 810 · 814 · 661 · 799 · 831 · 798 · 686 · 829 · 728 · 747 · 800 · 803 · 820 · 793 · 782 · 788 이 모두 정식의 표제에 그대로 있다.\
초안에 있다가 정식에서 빠진 표제 PEP 는 찾지 못했다.

5절에서 「아직 정식 릴리스가 아닌 문서의 서술」이라 묶어 둔 것들이 정식에서 어떻게 적혔는지는 이렇다.

**JIT — 여전히 「experimental」, 이번에는 수치가 붙었다.**\
릴리스 페이지의 표제 문장은 "The experimental JIT compiler has been significantly upgraded," 다 — 「실험적」이라는 단어가 3.15 에서도 남아 있다.\
What's New 의 JIT 절이 수치를 조건과 함께 적는다.

> "Results from the pyperformance benchmark suite report a 7-8% geometric mean performance improvement for the JIT over the standard CPython interpreter built with all optimizations enabled on x86-64 Linux. On AArch64 macOS, the JIT has an 11-12% speedup over the tail calling interpreter with all optimizations enabled."

두 수치의 베이스라인이 서로 다르다는 점을 그대로 옮긴다.

- **7\~8%** — x86-64 Linux, 비교 대상은 **모든 최적화를 켠 표준 인터프리터**.
- **11\~12%** — AArch64 macOS, 비교 대상은 **모든 최적화를 켠 tail-call 인터프리터**.
- 같은 절이 JIT 빌드와 비 JIT 빌드의 차이가 "roughly 15% slowdown to over 100% speedup" 범위로 벌어진다고도 적는다 — 그 범위의 아래 끝은 속도 향상이 아니라 느려짐(slowdown)이다.\
  「보충(2026-12-10)」 같은 절은 이 범위에 조건 둘을 붙인다 — `unpack_sequence` 마이크로벤치마크를 빼고("ignoring the `unpack_sequence` microbenchmark") 잰 값이고, x86-64 Linux 와 AArch64 macOS 시스템에서의 값이다.

**tail-call 인터프리터 — Windows 공식 바이너리의 기본이 됐다.**\
릴리스 페이지의 표제 문장은 "The official Windows 64-bit binaries now use the tail-calling interpreter" 다.\
What's New 의 빌드 변경 절이 조건을 적는다 — **Visual Studio 2026(MSVC 18)** 로 빌드한 64비트 빌드에서 쓸 수 있고, "Results on Visual Studio 18.1.1 report between 15-20% speedup on the geometric mean of pyperformance on Windows x86-64 over the switch-case interpreter on an AMD Ryzen 7 5800X."\
이 15\~20% 는 **AMD Ryzen 7 5800X · Windows x86-64 에서 switch-case 인터프리터와 비교해** 잰 값이다.

**free-threading — 기본값은 여전히 아니다.**\
릴리스 페이지의 배포 변경 항목에 "The official macOS binaries now install free-threading support by default" 가 있다.\
그런데 3.15 의 free-threading 안내서는 비교 대상을 "the default GIL-enabled build" 라 부르고, 단일 스레드 손해를 이렇게 적는다.

> "On the pyperformance benchmark suite, the average overhead ranges from about 1% on macOS aarch64 to 8% on x86-64 Linux systems."

> **오해하기 쉬운 자리 셋** — 「3.15 부터 macOS 에서 GIL 없는 Python 이 기본이다」는 출처가 하는 말이 아니다.\
> 릴리스 페이지가 「by default」라 적은 것은 macOS 공식 바이너리가 free-threading 지원을 **설치하는 것**이고, 실행할 때 쓰이는 기본 빌드가 바뀐다는 문장은 찾지 못했다.\
> 같은 버전의 안내서는 여전히 GIL 이 켜진 빌드를 "default" 라 부른다.\
> PEP 779 의 Phase III(기본값)는 기준일 현재도 오지 않았다.

2026-09-20 뒤 파이썬 개발자 가이드의 버전 표도 바뀌었다.\
3.15 는 `bugfix`, 3.14 도 `bugfix` 이고, 2026-09-20 에 `bugfix` 였던 **3.13 은 `security`** 로 내려갔다 — 3.15 출시 때문이 아니라, 개발자 가이드가 `security` 단계를 정식 "After two years" 로 정하고 있어 3.13(정식 2024-10-07)이 그 시점에 이른 것이다.\
3.10 은 **2026-10-01** 에 지원이 끝났다 — python.org 의 「Active Python releases」 표가 3.10 을 "end-of-life, last release was 3.10.22" 로, 지원 종료를 2026-10-01 로 적고, 마지막 3.10.22 의 날짜도 Oct. 1, 2026 이다.

#### 7. Python 3.16 — 알파가 나왔다. 정식은 2027-10 예정

3.16 의 일정은 **PEP 826**(Python 3.16 Release Schedule, Status: Active, Created 23-Feb-2026)이 적는다.\
릴리스 매니저는 **Savannah Ostrowski** 다.

| 단계 | 날짜 | PEP 826 의 구분 |
|------|------|-----------------|
| 개발 시작 | 2026-05-07 | Actual |
| 알파 1 | 2026-10-13 | Actual |
| 알파 2 | 2026-11-10 | Actual |
| 알파 3 | 2026-12-15 | Expected |
| **베타 1**(기능 동결) | 2027-05-04 | Expected |
| RC 1 | 2027-07-27 | Expected |
| RC 2 | 2027-08-31 | Expected |
| **정식(final)** | **2027-10-05** | Expected |

**정식 날짜가 1차 출처끼리 하루 다르다.**\
PEP 826 은 "3.16.0 final: Tuesday, 2027-10-05" 라 적고, 파이썬 개발자 가이드의 버전 표와 python.org 의 「Active Python releases」 표는 3.16 의 첫 릴리스를 **2027-10-06**(예정)으로 적는다.\
이 문서는 일정을 정하는 문서인 PEP 826 의 값을 표에 두고, 다른 두 곳의 값을 여기 함께 적어 둔다.

PEP 826 은 수명도 적는다 — 보안 업데이트가 "until approximately October 2032" 까지다.

#### 8. 패키징 — pip 26.3 과 uv 0.13

4절에서 따라가던 둘이다.

pip 은 2026-09-20 뒤 두 번 나왔다(pip 변경 이력).

| pip 버전 | 날짜 | 변경 이력이 적는 것 |
|----------|------|---------------------|
| 26.2.2 | 2026-10-20 | certifi 를 2026.10.19 로 올린 한 줄 — 6절의 eMudhra / emSign CA 사고 대응이다(3.15.1 릴리스 페이지가 이 버전을 번들한 까닭으로 적는다) |
| **26.3** | **2026-11-02** | `pylock.toml` 을 읽는 쪽에 기능이 붙었다 — "Add support for selecting extras in pylock.toml files with `-r pylock.toml[extra1,extra2]`." · `--group` 으로 로컬 pylock 파일의 그룹 선택 · `-r pylock.toml` 에서 `--no-binary` 지원 |

26.3 의 `pylock.toml` 항목들은 기능을 더할 뿐, **실험 딱지를 뗐다는 문장은 없다.**\
26.1 이 읽는 쪽을 "experimental" 로 들인 뒤로, 26.2.2 · 26.3 의 변경 이력에서 그 상태를 바꾸는 줄을 찾지 못했다.

uv 는 **0.13** 으로 올라갔지만 여전히 **1.0 이 아니다.**\
0.13.0(2026-10-09 — 3.15.0 정식과 같은 날)의 릴리스 노트 첫 문장이 "uv 0.13.0 makes Python 3.15 the default stable Python version." 이고, 같은 노트가 깨지는 변경(breaking changes) 여덟 가지를 함께 적는다.\
2026-12-10 현재 GitHub 릴리스 목록의 최신은 **0.13.13(2026-12-04)** 이었다(그 뒤 0.14.0 — 아래 「2026-12-10 뒤」 절).

### 2026-12-10 뒤 — 2026-12-22 까지

여기부터가 2026-12-22 판에서 이은 부분이다.\
열이틀 사이에 이 편의 줄기에 닿은 일은 셋이다 — 3.16 의 세 번째 알파, pip 의 수정판, uv 0.14.

#### 9. Python 3.16 알파 3 — 일정대로 2026-12-15, 그리고 `??` 연산자

7절 표에서 「Expected」였던 알파 3 이 그 날짜에 나왔다.\
PEP 826 은 이제 이 줄을 「Actual」 칸에 "3.16.0 alpha 3: Tuesday, 2026-12-15" 로 옮겨 적고, python.org 의 소스 다운로드 목록도 "Python 3.16.0a3 - Dec. 15, 2026" 이다.\
릴리스 페이지는 이 판을 "the third of seven planned alphas" 라 부르고, 기능을 더할 수 있는 기한을 "Features can be added until beta 1 on May 4, 2027" 로 적는다 — **3.16 은 여전히 정식이 아니다.**

같은 페이지가 알파 3 에서 새로 들어온 것으로 맨 앞에 드는 것이 **None 병합 연산자 `??`(PEP 824)** 다.

> "None-coalescing operator ?? (PEP 824). New in alpha 3, value ?? fallback uses fallback only if value is None."

> **None 병합 연산자(None-coalescing operator)** — 왼쪽 값이 `None` 이 아니면 그 값을, `None` 이면 오른쪽 값을 돌려주는 연산자. `or` 가 참거짓(truthiness)을 보는 것과 달리 `None` 인지만 본다.\
> 예 — PEP 824 의 초록은 `a ?? b` 가 대략 `_t if ((_t := a) is not None) else b` 와 같다고 적는다("It is roughly equivalent to").

PEP 824 의 머리는 Status `Final`, Python-Version `3.16`, Resolution 24-Nov-2026 이다.\
⚠️ 그러니 `??` 는 **3.15 에는 없고**, 지금 쓸 수 있는 곳은 3.16 의 알파뿐이다 — 릴리스 페이지가 알파를 두고 "not recommended for production use" 라 적는다.

#### 10. 패키징 — pip 26.3.1, 그리고 uv 0.14.0

**pip 26.3.1(2026-12-10)** 은 2026-12-10 판에 없던 수정판이다.\
변경 이력의 항목은 버그 수정 둘뿐이다 — "Fix wheel installation when Python uses the distutils install scheme." · "Fix an import error on no-op installs with legacy .egg-info metadata."\
`pylock.toml` 의 실험 표기를 바꾸는 줄은 이번에도 없다.

**uv 0.14.0 이 2026-12-17 에 나왔다** — 릴리스 노트 첫머리가 "Released on 2026-12-17." 이고, 2026-12-22 의 GitHub 릴리스 목록에서도 맨 위다.\
**여전히 1.0 이 아니다.**\
노트는 깨지는 변경(breaking changes)을 길게 나열하면서도 "We expect most users to be able to upgrade without making changes." 라 적는다 — 그 절의 항목은 23개다(직접 센 값).

그 가운데 6절의 인증서 사고와 이어지는 항목이 하나 있다.\
macOS · Windows 에서 uv 가 자기 안에 묶어 둔 Mozilla 루트 인증서 대신 **운영체제의 인증서 저장소**를 기본으로 쓴다("Use system certificates by default on macOS and Windows").\
노트가 든 까닭이 바로 그 사고다 — "when we removed an eMudhra root certificate in uv 0.13.4, you had to upgrade uv to pick up the change. Now, if a certificate authority is compromised, uv can stop trusting it as soon as your system does, without waiting for a new uv release."\
⚠️ Linux 는 그대로다 — 노트는 "On Linux, uv still uses the bundled roots by default because minimal container images often lack system certificates." 라 적는다.

캐시 쪽 변화도 하나 옮긴다 — 같은 wheel 을 내용으로 한 벌만 저장하는 방식(content-addressed cache)이 기본이 됐고, 노트는 이것이 "This stabilizes the `content-addressed-cache` preview feature." 라 적는다.

## 원문이 「예정」이라 한 것은 어떻게 됐나

원본에서 앞을 내다본 문장을 모아 대조하면 이렇다.

| 원문의 문장 | 어떻게 됐나 | 근거 |
|-------------|-------------|------|
| `06` — "**Python 3.14**: PEP 779에 따라 '지원되는(supported)' 상태로 승격" | **그대로 됐다.** 3.14 의 What's New 가 표제로 "PEP 779: Free-threaded Python is officially supported" 를 단다 | docs.python.org 3.14 What's New |
| `06` — "**기본값 전환**: 향후 수년간 보류 — 기존 빌드는 여전히 GIL이 기본" | **여전히 그렇다.** PEP 779 가 기본값 전환을 **Phase III** 로 따로 두고, 3.14 가 들어간 Phase II 는 "officially supported but **still optional**" 이라 적는다 | PEP 779 |
| `06` — free-threaded 빌드는 단일 스레드에서 "약 **10\~15%** 느리다" | 3.14 에서 **"roughly 5-10%"** 로 적힌다. 폭이 좁혀졌다 | docs.python.org 3.14 What's New |
| `03` — 3.13 의 JIT 성능 향상은 "미미하다(modest)" … "앞으로 몇 개 버전에 걸쳐 키워 갈 인프라의 첫 삽" | 3.14 에서도 JIT 은 **experimental** 그대로이고, 달라진 것은 Windows·macOS 바이너리 배포본이 그 실험 기능을 지원하게 된 것이다. 3.15 의 What's New **초안**은 "The JIT compiler has been significantly upgraded" 라 적었다(2026-09-20 판). 2026-12-10 덧붙임: **3.15 정식(2026-10-09)에서도 JIT 은 "experimental"** 로 불리고, 처음으로 조건이 붙은 수치(x86-64 Linux 7\~8% 등 — 6절)가 실렸다 | docs.python.org 3.14 / 3.15 What's New · python.org 3.15.0 릴리스 페이지("experimental" 표제 문장) |
| `04` — PEP 751 은 락파일 "**표준화 시도**" | 표준 자체는 **Final**(Resolution 2025-03-31). pip 은 26.1(2026-04-26)에서 **읽는 쪽**(`-r pylock.toml`)까지 붙였는데, **양쪽 다 changelog 에 `experimental` 로 적혀 있다**. 2026-12-10 덧붙임: 26.3(2026-11-02)이 읽는 쪽에 extras · group · `--no-binary` 를 더했지만, 실험 딱지를 뗀다는 줄은 없다 | PEP 751 · pip changelog |

2026-09-20 판 자신이 「예정」이나 「아직」으로 적은 것도 그 뒤를 대조한다(2026-12-10 덧붙임).

| 2026-09-20 판의 문장 | 어떻게 됐나 | 근거 |
|----------------------|-------------|------|
| 3.15 정식 "**2026-10-01 예정**" | **8일 늦게 나왔다.** lazy-import 쪽 release blocker 로 RC 3(2026-10-02)을 더 내고, 정식은 **2026-10-09** | python.org 3.15.0rc3 · 3.15.0 릴리스 페이지, PEP 790 |
| 3.15 의 기능 목록은 "What's New **초안**의 것" | 초안의 표제 PEP 가 **모두 정식 표제에 그대로 들어갔다** | python.org 3.15.0 릴리스 페이지 |
| 3.15 초안 — "The JIT compiler has been significantly upgraded" | 정식 표제는 "The experimental JIT compiler has been significantly upgraded," — **여전히 experimental**. x86-64 Linux 에서 7\~8%, AArch64 macOS 에서 11\~12%(베이스라인이 서로 다르다) | python.org 3.15.0 릴리스 페이지(표제 문장) · docs.python.org 3.15 What's New(수치) |
| 3.15 초안 — 공식 Windows 64비트 바이너리가 tail-call 인터프리터를 쓴다 | **그대로 됐다.** 정식 표제에 "The official Windows 64-bit binaries now use the tail-calling interpreter" | python.org 3.15.0 릴리스 페이지 · 3.15 What's New |
| free-threading 의 기본값화(Phase III) — "아직 오지 않았다" | **여전히 오지 않았다.** 3.15 의 안내서가 GIL 이 켜진 빌드를 "the default GIL-enabled build" 라 부른다 | docs.python.org 3.15 free-threading 안내서 |
| tail-call 인터프리터의 GCC 지원 — "a future release of GCC is expected to support this as well" | **확인하지 못했다**(아래 「확인하지 못한 것」) | — |
| uv 1.0 — "오지 않았다" | **여전히 오지 않았다.** 0.13 으로 올라갔고 최신은 0.13.13(2026-12-04) | astral-sh/uv 릴리스 목록 |

2026-12-10 뒤 — 2026-12-10 판이 7절 표에서 「Expected」로 옮긴 3.16 알파 3 은 **그 날짜(2026-12-15)에 나왔다**(9절).\
같은 판이 「오지 않았다」고 적은 uv 1.0 은 2026-12-22 에도 오지 않았다 — 최신은 0.14.0(2026-12-17)이다(10절).

## 아직 안 끝난 것

기준일(2026-12-10) 현재 **정식이 아니거나 기본이 아닌** 것들이다.\
정식·기본으로 읽지 말 것.

- **Python 3.16** — 정식이 아니다.\
  **알파 2(2026-11-10)** 까지 나왔고, 정식은 PEP 826 이 **2027-10-05**, 개발자 가이드와 python.org 가 **2027-10-06** 으로 적는 예정이다.\
  2026-12-10 뒤 — 알파 3(2026-12-15)이 나왔다. 여전히 알파다(9절).\
  (2026-09-20 판에서 이 자리에 있던 3.15 는 **2026-10-09 에 정식이 됐다** — 6절.)
- **free-threading 의 기본값화** — 오지 않았다.\
  PEP 779 의 **Phase III** 이고, 3.14 가 들어간 것은 Phase II(공식 지원·여전히 선택)다.\
  3.15 에서 macOS 공식 바이너리가 free-threading 지원을 기본으로 설치하게 됐지만, 3.15 의 안내서는 여전히 GIL 이 켜진 빌드를 "default" 라 부른다.
- **JIT** — 3.14 에 이어 3.15 에서도 **experimental** 이다.
- **tail-call 인터프리터** — 3.14 에서 **opt-in** 이고 **Clang 19 이상 · x86-64/AArch64** 에서만 동작한다.\
  3.15 에서 **공식 Windows 64비트 바이너리**는 이것을 쓰게 됐다(MSVC 18).\
  GCC 지원은 "a future release of GCC is expected to support this as well" 로 적힌 예정이고, 그 뒤를 확인하지 못했다.
- **pip 의 `pylock.toml`** — 만드는 쪽(`pip lock`, 25.1)도 읽는 쪽(`-r pylock.toml`, 26.1)도 changelog 표현이 **experimental** 이다.\
  26.3(2026-11-02)이 읽는 쪽에 기능을 더했지만 그 표현을 바꾸는 줄은 없다.
- **uv 1.0** — 오지 않았다.\
  최신은 **0.13.13(2026-12-04)** 이다(2026-09-20 판에서는 0.12.17(2026-09-18)).\
  2026-12-10 뒤 — 0.14.0(2026-12-17)이 나왔지만 1.0 은 아니다(10절).

### 확인하지 못한 것

- **PEP 751 을 각 도구가 어디까지 받아들였는지의 전수.**\
  pip 쪽은 변경 이력으로 확인했으나, poetry·PDM·uv 의 대응 범위는 검색 결과(2차 출처)에만 있었고 각 프로젝트의 1차 문서로 확인하지 못했다.\
  uv 에 대해서는 **버전 번호와 날짜만** 1차(GitHub 릴리스 목록)로 확인해 적었다.
- **데이터·ML 생태계(원본 `05`)의 그 뒤.**\
  원본이 그 편에서 연도를 못 박지 않아 「멈춘 자리」를 정할 수 없었고, 주요 라이브러리의 릴리스를 1차 출처로 추적하지 못했다.\
  이 문서는 그 갈래를 다루지 않는다.
- **3.14·3.15 의 성능 비교 수치 일반.**\
  위에 옮긴 수치(3.14 의 free-threaded 5\~10% 손해와 tail-call 3\~5% 개선, 3.15 의 JIT 7\~8%·11\~12%, Windows tail-call 15\~20%, 3.15 free-threaded 의 약 1\~8% 손해) 외에는, 1차 출처가 잰 조건이 함께 적힌 값을 찾지 못해 쓰지 않았다.

2026-12-10 판에서 더 찾아보고도 확인하지 못한 것이다 — 어디를 열어 무엇을 못 찾았는지 적는다.

| 주장하지 않은 것 | 열어 본 곳 | 못 찾은 것 |
|------------------|-----------|-----------|
| free-threading 의 Phase III(기본값화)가 결정됐다 | PEP 779 · 3.15 What's New · 3.15 free-threading 안내서 · 웹 검색 | 기본값 전환을 정한 새 PEP 나 운영위원회 결정. 안내서는 GIL 이 켜진 빌드를 "default" 로 부른다 |
| tail-call 인터프리터를 GCC 로도 빌드할 수 있게 됐다 | 3.15 What's New 의 빌드 변경 절 | GCC 지원을 말하는 문장. 이 절에서 찾은 것은 MSVC 18 쪽뿐이다 — GCC 쪽은 열람한 범위 밖일 수 있어 「없다」로 쓰지 않는다 |
| pip 의 `pylock.toml` 지원이 실험 단계를 벗어났다 | pip 변경 이력의 26.2.2 · 26.3 항목 | 실험 딱지를 떼거나 안정 기능이라 적는 줄 |
| 3.15.2 의 날짜가 하나로 정해진다 | python.org 3.15.2 릴리스 페이지("Oct. 25, 2026") · PEP 790("Monday, 2026-10-26") | 두 값을 맞추는 설명. 그래서 표에 둘 다 적었다 |
| 3.16 정식의 날짜가 하나로 정해진다 | PEP 826("2027-10-05") · 개발자 가이드와 python.org 의 버전 표(2027-10-06, 예정) | 두 값을 맞추는 설명. 7절에 둘 다 적었다 |
| poetry · PDM · uv 의 `pylock.toml` 대응 범위 | (2026-09-20 판과 같은 이유로 이번에도 찾지 않았다) | — |

## 용어 풀이

새로 나온 것만 적는다.

> **Phase II / Phase III (PEP 779)** — free-threaded 빌드를 단계적으로 들이는 구간 이름이다.\
> Phase II 는 「공식 지원하되 여전히 선택」, Phase III 는 「기본값」이다.\
> 예: Python 3.14 는 Phase II 에 들어갔고, Phase III 는 기준일 현재 오지 않았다.

> **tail-call 인터프리터** — 각 파이썬 opcode 를 구현한 작은 C 함수들 사이를 꼬리 호출로 옮겨 다니게 만든 인터프리터다.\
> 기존에는 커다란 C `case` 문 하나였다.\
> 예: 3.14 문서가 "It uses tail calls between small C functions that implement individual Python opcodes, rather than one large C `case` statement" 라 적는다.\
> **파이썬 함수의 꼬리 호출 최적화와는 다른 것**이라고 같은 문서가 덧붙인다.

> **t-string (템플릿 문자열, PEP 750)** — `f` 대신 `t` 접두사를 붙인 문자열 리터럴이다.\
> 합쳐진 문자열 대신 정적 부분과 보간 부분을 나눠 담은 `Template` 객체가 나온다.\
> 예: f-string 은 곧바로 문자열이 되지만, t-string 은 합치기 **전**의 조각을 손에 쥐어 준다.

> **지연 임포트 (lazy import, PEP 810)** — 임포트 문을 만난 자리에서 바로 모듈을 불러오지 않고, 실제로 쓰일 때 불러오는 것이다.\
> 예: 3.15 의 What's New 초안이 `lazy import json` 이라는 표기를 든다.\
> 3.15 는 2026-10-09 에 정식이 됐고, PEP 810 은 그 표제 기능 가운데 하나다.

> **`pylock.toml` (PEP 751)** — 어떤 패키지를 어떤 버전으로 설치할지 못 박아 둔 **표준 락파일** 형식이다.\
> 도구마다 달랐던 `poetry.lock`·`uv.lock` 등을 한 형식으로 모으려는 것이다.\
> 예: pip 은 25.1 에서 이 파일을 **만드는** 쪽을, 26.1 에서 **읽는** 쪽을 실험적으로 붙였다.

아래는 2026-12-10 판에서 더한 낱말이다.

> **RC (release candidate, 릴리스 후보)** — 기능 추가가 끝난 뒤, 정식으로 내보내도 되는지 마지막으로 시험하는 판이다.\
> 막는 버그(release blocker)가 나오면 RC 를 한 번 더 낸다.\
> 예: 3.15 는 일정표에 RC 2 까지만 있었는데, lazy-import 쪽 release blocker 때문에 RC 3(2026-10-02)을 더 내고 정식을 한 주 미뤘다.

> **`bugfix` / `security` / `end-of-life` (개발자 가이드의 상태)** — 한 버전이 지금 어떤 수정을 받는지를 가리키는 값이다.\
> 개발자 가이드의 풀이로는 `bugfix` 는 정식 뒤 버그·보안 수정을 받고 바이너리가 약 두 달마다 나오는 단계, `security` 는 정식 2년 뒤부터 보안 수정만 받고 바이너리는 더 나오지 않는 단계, `end-of-life` 는 정식 5년 뒤 지원이 끝난 단계다.\
> 예: 「정정(2026-12-10)」 3.13 은 정식 2년이 지나 `bugfix` 에서 `security` 로 내려갔고, python.org 는 3.10 을 "end-of-life, last release was 3.10.22" 로 적는다.

## 출처

이 문서는 재서술이 아니라 **새로 쓴 것**이다.\
`history/python/` 의 다른 편은 모두 원본 repo(`~/project/python-history/`)를 정본으로 두고 옮긴 것이지만, 이 편만 원본이 없다.\
그래서 원문 대조 자리를 **출처 접지**가 대신한다 — 본문의 사실 주장은 전부 아래 「출처」 절의 항목으로 되돌아간다.\
기준일은 **2026-12-22** 이다(처음 판 2026-09-20, 이어 쓴 판 2026-12-10 · 2026-12-22).\
그 뒤의 일은 담기지 않았다 — 이 문서는 여기서 멈춘다.

**1차 출처** — python.org 의 What's New 문서, peps.python.org 의 PEP 원문, 파이썬 개발자 가이드, pip 의 변경 이력, uv 저장소의 릴리스 목록.

| 제목 | 발행일·상태 | URL |
|------|-------------|-----|
| What's New In Python 3.14 | 3.14 정식 **2025-10-07** | https://docs.python.org/3/whatsnew/3.14.html |
| What's New In Python 3.15 (2026-09-20 열람 때 **초안** — 3.15 는 미출시였다) | 그때의 값: 정식 **2026-10-01 예정** | https://docs.python.org/3.15/whatsnew/3.15.html |
| PEP 779 – Criteria for supported status for free-threaded Python | Status: **Final** | https://peps.python.org/pep-0779/ |
| PEP 790 – Python 3.15 Release Schedule | Status: **Active** | https://peps.python.org/pep-0790/ |
| PEP 751 – A file format to record Python dependencies for installation reproducibility | Status: **Final**, Resolution **2025-03-31** | https://peps.python.org/pep-0751/ |
| Status of Python versions (Python Developer's Guide) | 수시 갱신 | https://devguide.python.org/versions/ |
| pip — Release Notes (changelog) | 수시 갱신 | https://pip.pypa.io/en/stable/news/ |
| Releases · astral-sh/uv (GitHub) | 2026-09-20 열람 때 최신 **0.12.17 — 2026-09-18** | https://github.com/astral-sh/uv/releases |

2026-12-10 판에서 더하거나 다시 연 1차 출처다(열람일 모두 **2026-12-10**).

| 제목 | 발행일·상태 | URL |
|------|-------------|-----|
| Python 3.15.0 (python.org 릴리스 페이지) | **2026-10-09** | https://www.python.org/downloads/release/python-3150/ |
| Python 3.15.0rc3 (python.org 릴리스 페이지) | 2026-10-02 | https://www.python.org/downloads/release/python-3150rc3/ |
| Python 3.15.1 (python.org 릴리스 페이지) | 2026-10-21 | https://www.python.org/downloads/release/python-3151/ |
| Python 3.15.2 (python.org 릴리스 페이지) | 2026-10-25 | https://www.python.org/downloads/release/python-3152/ |
| Python 3.13.17 (python.org 릴리스 페이지) | 2026-10-21 | https://www.python.org/downloads/release/python-31317/ |
| Python 3.11.18 (python.org 릴리스 페이지) | 2026-10-25 | https://www.python.org/downloads/release/python-31118/ |
| Download Python (python.org — 「Active Python releases」 표와 릴리스 목록) | 수시 갱신 | https://www.python.org/downloads/ |
| What's New In Python 3.15 (정식판) | 3.15 정식 **2026-10-09** | https://docs.python.org/3.15/whatsnew/3.15.html |
| Python support for free threading (3.15 문서) | 3.15 | https://docs.python.org/3.15/howto/free-threading-python.html |
| PEP 790 – Python 3.15 Release Schedule | Status: **Active** — RC 3 · 정식 2026-10-09 · 3.15.3 까지 반영 | https://peps.python.org/pep-0790/ |
| PEP 826 – Python 3.16 Release Schedule | Status: **Active**, Created 23-Feb-2026 | https://peps.python.org/pep-0826/ |
| PEP 779 (다시 열람) | Status: **Final** | https://peps.python.org/pep-0779/ |
| PEP 751 (다시 열람) | Status: **Final** — 변동 없음 | https://peps.python.org/pep-0751/ |
| Status of Python versions (다시 열람) | 3.15 `bugfix` · 3.13 `security` | https://devguide.python.org/versions/ |
| pip — Release Notes (다시 열람) | 최신 **26.3 — 2026-11-02** | https://pip.pypa.io/en/stable/news/ |
| uv 0.13.0 (GitHub 릴리스) | 2026-10-09 | https://github.com/astral-sh/uv/releases/tag/0.13.0 |
| Releases · astral-sh/uv (다시 열람) | 최신 **0.13.13 — 2026-12-04** | https://github.com/astral-sh/uv/releases |

2026-12-22 판에서 더하거나 다시 연 1차 출처다(열람일 모두 **2026-12-22**).

| 제목 | 발행일·상태 | URL |
|------|-------------|-----|
| Python 3.16.0a3 (python.org 릴리스 페이지) | **2026-12-15** | https://www.python.org/downloads/release/python-3160a3/ |
| Python Source Releases (python.org — 소스 릴리스 목록) | 수시 갱신 — 3.16.0a3 Dec. 15, 2026 · 3.15.3 Dec. 8, 2026 | https://www.python.org/downloads/source/ |
| PEP 826 (다시 열람) | 알파 3 이 「Actual」 칸 · Last modified 2026-12-15 | https://peps.python.org/pep-0826/ |
| PEP 824 – None-coalescing operators | Status: **Final**, Python-Version 3.16, Resolution 24-Nov-2026 | https://peps.python.org/pep-0824/ |
| pip — Release Notes (다시 열람) | 최신 **26.3.1 — 2026-12-10** | https://pip.pypa.io/en/stable/news/ |
| uv 0.14.0 (GitHub 릴리스) | **2026-12-17** — 2026-12-22 의 목록에서 최신 | https://github.com/astral-sh/uv/releases/tag/0.14.0 |

**2차 출처** — 이 문서는 본문 사실에 2차 출처를 쓰지 않았다.\
검색 과정에서 본 2차 출처(패키징 도구 대응 현황을 정리한 블로그·포럼 글 등)는 1차로 가는 길잡이로만 썼고, 1차로 확인되지 않은 항목(poetry·PDM 의 PEP 751 대응 범위 등)은 「확인하지 못한 것」으로 남겼다.

**원본 repo 인용** — 「원본이 멈춘 자리」와 「원문이 「예정」이라 한 것」 절이 인용한 문장의 출처는 `~/project/python-history/` 의 `03-현대-Python.md` · `04-패키징-생태계.md` · `06-핵심-개념-진화.md` 다.\
읽기만 했고 고치지 않았다.
