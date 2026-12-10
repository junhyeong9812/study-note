# history/python/99-그-뒤 — 정답

## 정답

### 1. 「공식 지원」은 「기본값」이 아니다

- 3.14에서 free-threading의 상태가 올라갔다 — 「What's New In Python 3.14」의 표제는 "PEP 779: Free-threaded Python is officially supported"다.
- 그러나 PEP 779 본문은 단계를 나눈다: "Phase II would make the free-threaded build officially supported but still optional, and phase III would make the free-threaded build the default." 3.14가 들어간 것은 Phase II이고, Phase III(기본값)는 기준일(2026-12-10) 현재 오지 않았다.
- 그래서 free-threaded 빌드는 여전히 별도 빌드이고, 일반 빌드에는 GIL이 그대로 있다 — 보통의 `python3.14`로는 동료의 기대가 이루어지지 않는다.
- free-threaded 빌드를 따로 골라 쓴다면, 3.14에서 PEP 703의 구현이 완결돼 임시 우회책들이 영구적 해법으로 교체됐고, free-threaded 모드에서도 특화 적응형 인터프리터가 켜지며, 단일 스레드 코드의 성능 손해가 대략 5~10%로 줄었다(원본이 적은 3.13 시점은 약 10~15%).
- 근거: 「2. free-threading — 「실험적」에서 「공식 지원」으로. **기본값은 아니다**」

### 2. 3~5%는 JIT의 것이 아니고, tail-call은 꼬리 호출 최적화가 아니다

- 3.14 문서의 JIT 표제는 "Windows and macOS binary releases now support the experimental just-in-time compiler"다 — JIT은 여전히 실험적이고, 달라진 것은 공식 바이너리 배포본에서 그 실험 기능을 켤 수 있게 됐다는 점이다.
- 「3~5% 빨라졌다」는 수치는 별개 항목인 tail-call 인터프리터의 것이다 — 표준 `pyperformance`의 기하평균이고, 베이스라인은 같은 3.14를 Clang 19로 빌드하되 이 인터프리터를 뺀 것이며, 이 기능은 "opt-in for now"다.
- tail-call 인터프리터는 개별 opcode를 구현한 작은 C 함수들 사이를 꼬리 호출로 옮겨 다니는 인터프리터로, 바뀐 것은 인터프리터 내부의 C 함수 호출 방식이다.
- 문서는 "This is not to be confused with tail call optimization of Python functions, which is currently not implemented in CPython."이라 못 박는다 — 재귀 함수의 꼬리 호출 최적화가 들어간 것이 아니다.
- 근거: 「3. JIT 은 여전히 experimental — 그리고 3.14 의 성능 수치는 JIT 의 것이 아니다」

### 3. 표준은 Final, 구현은 experimental

- 표준 자체(PEP 751)는 2025년 3월 승인됐고, PEP 페이지의 Status는 Final(Resolution 2025-03-31)이다.
- 원본이 멈춘 pip 25.1(2025-04-26)의 항목은 "Add a new, *experimental*, `pip lock` command, implementing PEP 751"이다 — 그때까지는 락파일을 만드는 쪽만 있었다.
- 읽는 쪽은 26.1(2026-04-26)에서 "Add experimental support to read requirements from standardized `pylock.toml` files (`-r pylock.toml`)"로 들어왔다 — 읽는 쪽도 experimental이다.
- 그러니 「이제 파이썬에 표준 락파일이 자리잡았다」로 읽으면 안 된다 — 표준은 Final이지만, pip 쪽 구현은 만드는 쪽 · 읽는 쪽 모두 실험 단계로 적혀 있다.
- 근거: 「4. 패키징 — `pylock.toml` 이 「만드는 쪽」에서 「읽는 쪽」으로 넘어갔다」

### 4. 번들 pip과 ssl 모듈 — 두 겹의 대응

- 3.15.1(2026-10-21)은 "an expedited security release"이고, 릴리스 페이지는 "This release upgrades the bundled pip to version 26.2.2, which includes certifi 2026.10.19 to address the eMudhra / emSign CA certificate security incident."라 적는다 — Python이 함께 실어 주는 pip을 올린 것이다.
- 3.15.2는 한 걸음 더 나가 표준 라이브러리 쪽에서 막았다: "This is an expedited security release to address the compromised eMudhra intermediate CA keys. These keys are now blocked by the ssl module as a last resort against their use."
- 같은 페이지의 보안 항목 목록에도 "CVE-2026-115557 gh-160040: Distrust compromised eMudhra intermediate CA keys"로 올라 있다.
- python.org의 릴리스 목록을 보면 같은 날 다른 브랜치도 나왔고(2026-10-21에 3.14.9 · 3.13.17, 2026-10-25에 3.14.10 · 3.13.18 · 3.12.16 · 3.11.18), 이 편은 이들도 같은 사고를 다룬다고 적는다 — 페이지 문장으로 옮긴 것은 둘이다: 3.13.17의 페이지는 임베디드 pip을 26.2.2로 올려 certifi를 2026.10.19로 올린다고, 3.11.18의 페이지는 "This expedited release addresses the eMudhra/emSign certificate incident."라 적는다.
- 근거: 「2026-09-20 뒤 — 2026-12-10 까지」

### 5. 두 수치의 베이스라인이 다르다

- What's New의 JIT 절: "Results from the pyperformance benchmark suite report a 7-8% geometric mean performance improvement for the JIT over the standard CPython interpreter built with all optimizations enabled on x86-64 Linux. On AArch64 macOS, the JIT has an 11-12% speedup over the tail calling interpreter with all optimizations enabled."
- 7~8%는 x86-64 Linux에서 모든 최적화를 켠 표준 인터프리터와 비교한 값이고, 11~12%는 AArch64 macOS에서 모든 최적화를 켠 tail-call 인터프리터와 비교한 값이다 — 두 수치의 베이스라인이 서로 달라 크기를 나란히 견줄 수 없다.
- 같은 절은 JIT 빌드와 비 JIT 빌드의 차이가 "roughly 15% slowdown to over 100% speedup" 범위로 벌어진다고도 적는다 — 그 범위의 아래 끝은 속도 향상이 아니라 느려짐이다. 같은 절은 이 범위에 `unpack_sequence` 마이크로벤치마크를 뺀 값이고 x86-64 Linux와 AArch64 macOS 시스템에서의 값이라는 조건을 붙인다.
- 또 3.15 정식에서도 JIT은 「실험적」이다 — 릴리스 페이지의 표제 문장이 "The experimental JIT compiler has been significantly upgraded,"다.
- 근거: 「2026-09-20 뒤 — 2026-12-10 까지」

### 6. 「기본으로 설치」는 「기본 빌드」가 아니다

- PEP 779에서 Phase II는 "officially supported but still optional", Phase III가 "the free-threaded build the default"이고, 3.14가 들어간 것은 Phase II다.
- 3.15 릴리스 페이지의 배포 변경 항목은 "The official macOS binaries now install free-threading support by default"다 — 「by default」인 것은 macOS 공식 바이너리가 free-threading 지원을 **설치하는 것**이고, 실행할 때 쓰이는 기본 빌드가 바뀐다는 문장은 찾지 못했다고 이 편은 적는다.
- 같은 3.15의 free-threading 안내서는 비교 대상을 "the default GIL-enabled build"라 부른다 — 여전히 GIL이 켜진 빌드가 기본이다.
- 그래서 PEP 779의 Phase III(기본값)는 기준일 현재도 오지 않았다.
- 근거: 「2. free-threading — 「실험적」에서 「공식 지원」으로. **기본값은 아니다**」 · 「2026-09-20 뒤 — 2026-12-10 까지」 · 「아직 안 끝난 것」

### 7. 기능이 늘어도 딱지는 그대로다

- 출발점(4절): 만드는 쪽은 25.1의 "Add a new, *experimental*, `pip lock` command", 읽는 쪽은 26.1의 "Add experimental support to read requirements …"로 들어왔다.
- 26.3(2026-11-02)은 읽는 쪽에 기능을 더했다 — `-r pylock.toml[extra1,extra2]`로 extras 선택, `--group`으로 로컬 pylock 파일의 그룹 선택, `-r pylock.toml`에서 `--no-binary` 지원.
- 26.2.2는 certifi를 2026.10.19로 올린 한 줄이다.
- 26.3의 `pylock.toml` 항목들은 기능을 더할 뿐 실험 딱지를 뗐다는 문장이 없고, 26.1 뒤로 26.2.2 · 26.3의 변경 이력에서 그 상태를 바꾸는 줄을 찾지 못했다고 이 편은 적는다.
- 근거: 「4. 패키징 — `pylock.toml` 이 「만드는 쪽」에서 「읽는 쪽」으로 넘어갔다」 · 「2026-09-20 뒤 — 2026-12-10 까지」 · 「아직 안 끝난 것」
