# 로드맵의 새 주제 — testing 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 22-fuzzing-and-sanitizers — 퍼징과 새니타이저 (2026-12-31)

### 범위

- 퍼징의 세 부품(타깃 · 엔진 · 오라클), 커버리지 유도(간선 · 횟수 구간 · AFL 의 측정), 말뭉치(시드 · 자라는 말뭉치 · 사전)와 두 가지 줄이기(말뭉치 줄이기 · 입력 하나 줄이기), 새니타이저가 퍼징의 오라클로 하는 일과 비용, 속성 기반 테스트와의 차이(입력의 출처 · 기본 오라클 · 도는 방식)와 겹쳐 쓰는 법, 퍼즈 타깃의 조건(결정적 · 빠름 · 좁음 · 입력 검사), 적용의 차례와 CI 의 두 갈래.
- 읽는 자리는 14 뒤, 15 앞이다. 폴더 번호는 22라 커리큘럼 14절 표의 끝에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README 는 생성기로 다시 만들었다(초안 21 → 22).
- 파일: `1-question.md`(10문항 — 자료는 질문마다 몸 안에 넣었다) · `2-summary.md`(431줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` 에서 퍼징 · fuzz · sanitizer · 새니타이저 · ASan · TSan 을 찾았다. 퍼징은 낱말로만 나왔다(`testing/21` 의 CrowdStrike 보고서 인용, `language/20` · `language/27` · `security/30` 의 "퍼징으로 경로를 늘린다" 한 줄, `languages/go/syntax/49` 의 "이 묶음 밖", `playground/rust/.../06-proptest` 의 "확인 필요" 한 줄). 주제로 다룬 글이 없어 퍼징 쪽은 전부 썼다.
- 새니타이저는 이미 깊게 다뤄져 있어 **좁혔다**. 그림자 메모리와 레드존(`language/20` · `security/24`), 종류마다 보는 것 · 켜는 플래그 · 함께 못 켜는 조합 · 종료 코드(`languages/c/syntax/58`), ThreadSanitizer 의 보고(`os/15` · `language/13`)는 다시 정의하지 않고 가리켰다. 이 글에는 "퍼징의 오라클로서 무엇을 메우나"와 느려짐의 표(세 줄), 운영 빌드에 켜지 않는 까닭만 두었다.
- 다시 정의하지 않고 가리킨 것: 성질 · 생성기 · 축소 · 시드(`testing/14`), 커버리지의 종류와 제어 흐름 그래프(`testing/16`), ddmin(`engineering-practice/21`), 가끔만 실패하는 테스트(`testing/09`), 시계 주입(`testing/10`), 탐욕법(`algorithm/23`), 의사난수(`math/12`), 블룸 필터(`data-structure/11`).
- Go 의 퍼징 문법(`FuzzXxx` · `f.Add`)은 실험에 쓴 만큼만 실었다. 언어마다 켜는 법은 Go 쪽 새 주제(55)의 범위다.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- LLVM "libFuzzer" — 소개 문장 · Status(원저자들이 개발을 멈춤) · 타깃의 조건 · Corpus · `-merge` · `-minimize_crash` · `-dict` · `-timeout` 1200 · `-rss_limit_mb` 2048 · `trace-cmp` · Fuzzer-friendly build mode · 파일을 인자로 주면 재실행만. <https://llvm.org/docs/LibFuzzer.html>
- M. Zalewski "Technical whitepaper for afl-fuzz" — 1절(간선 · 64 kB 맵 · 겹침 표) · 2절(횟수 구간) · 3절(GNU patch 표 · 탐욕 방식) · 4절(솎기 5 ~ 10배) · 5절(`afl-tmin`). <https://lcamtuf.coredump.cx/afl/technical_details.txt>
- Miller · Fredriksen · So(1990) — 요약의 25 ~ 33% · 약 90개 · 일곱 유닉스 · 전화선 잡음 · 크래시와 멈춤. <https://www.paradyn.org/papers/fuzz.pdf>. Miller 의 fuzz 페이지(기준의 설명). <https://pages.cs.wisc.edu/~bart/fuzz/fuzz.html>
- Serebryany 외, USENIX ATC 2012 — 73% · 3.4배 · 3.5절 False Negatives. <https://www.usenix.org/system/files/conference/atc12/atc12-final39.pdf>
- Clang 문서 — SanitizerCoverage(간선마다의 계측 · `trace-cmp`), AddressSanitizer(2배 · Security Considerations), MemorySanitizer(3배), ThreadSanitizer(5 ~ 15배). <https://clang.llvm.org/docs/SanitizerCoverage.html> · <https://clang.llvm.org/docs/AddressSanitizer.html> · <https://clang.llvm.org/docs/MemorySanitizer.html> · <https://clang.llvm.org/docs/ThreadSanitizer.html>
- google/fuzzing 저장소 `docs/` — "Why fuzz?"(변이 · 생성 기반, 찾는 버그의 목록, 기능 테스트를 대신하지 않음) · "What makes a good fuzz target"(초당 1,000 · 10, 타임아웃 · OOM · 얕은 버그) · "Glossary"(Fuzzer 라는 말의 겹침) · "Structure-Aware Fuzzing". <https://github.com/google/fuzzing/tree/master/docs>
- Go "Go Fuzzing" — 1.18 · 시드와 생성된 말뭉치의 자리 · 실패 입력의 저장과 재실행 · 타임아웃(문서는 1초로 적는다 — 아래 실험과 다르다) · 최소화. <https://go.dev/doc/security/fuzz/>
- D. R. MacIver "What is Property Based Testing?"(2016-05-14). <https://hypothesis.works/articles/what-is-property-based-testing/>
- The Fuzzing Book "Greybox Fuzzing"(그레이박스의 뜻). <https://www.fuzzingbook.org/html/GreyboxFuzzer.html>
- Jazzer README(JUnit 5 통합 · 회귀 모드와 `JAZZER_FUZZ=1` · bug detectors)와 최신 릴리스 v0.30.0(2026-02-24, GitHub API). <https://github.com/CodeIntelligenceTesting/jazzer>
- ClusterFuzzLite 첫 화면(code change fuzzing · batch fuzzing). <https://google.github.io/clusterfuzzlite/>
- 받아 두었으나 글의 근거로 쓰지 않은 것: OSS-Fuzz README · ideal integration, AFL++ README · fuzzing_in_depth, libFuzzer 튜토리얼, H. Böck 의 Heartbleed 글(2015-04-07), The Fuzzing Book 의 Fuzzer · Coverage · Reducer 장, Go 튜토리얼 · `testing` 패키지 문서, UBSan 문서.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · 24코어 · 일반 사용자, 2026-12-31.

- C(clang 18.1.3 · libFuzzer · `-g -O1`): 길이 필드를 믿는 장난감 파서에 ① 균등 무작위 바이트 1억 회 × 시드 3(ASan 빌드, 머리를 지난 입력 0개) ② 커버리지 유도 · 새니타이저 없이 2,000만 회(cov 12/13 · 보고 0건) ③ 커버리지 유도 + ASan, 시드 1 ~ 10(17,885 ~ 266,365회에 `heap-buffer-overflow`).
- 같은 타깃: `-minimize_crash=1`(9 → 6 → 5바이트), 줄인 입력의 두 빌드 재실행(종료 코드 0과 1), 새니타이저 없이 시드 다섯으로 따로 키운 말뭉치를 모은 67개(내용이 다른 것은 47개)를 `-merge=1` 로 14개로 줄이고 ASan 빌드로 다시 실행(9개 보고).
- 체크섬(FNV-1a 32비트) 검사를 앞에 둔 타깃: 검사 있음 2,000만 회 × 시드 3(cov 10/19 · 보고 0건), `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION` 으로 끈 빌드 시드 1 ~ 3(195,699 · 307,994 · 397,186회에 검출).
- Go 1.27.1(워커 24): `Quote` · `Unquote` 장난감 코덱에 패닉만 보는 타깃 30초(11,166,529회 · 통과), 왕복을 단언하는 타깃 5회(모두 1초 안에 실패 · 33 ~ 59바이트 입력을 1바이트로 최소화 · `testdata/fuzz/` 에 저장), `-fuzz` 없는 `go test` 가 저장된 입력으로 실패, 고친 뒤 통과와 30초 퍼징(9,352,253회 · 통과).
- 출처 대조에서 더한 실험: 정수 넘침 타깃을 `-fsanitize=fuzzer,address,undefined` 로 20만 회(보고하고도 종료 코드 0 · 재현 파일 없음), `-fno-sanitize-recover=undefined` 를 더함(그 입력에서 멈춤 · 종료 코드 1). Go 1.27.1 무한 루프 타깃(`-fuzztime=25s` 는 `PASS`, `-fuzztime=95s` 는 60초에 실패).
- 실행 횟수와 찾은 입력은 시드와 실행마다 다르다. 글에는 시드를 고정한 로그와 여러 시드의 범위를 실었다.
- 돌리지 못한 것: AFL++(설치돼 있지 않다) · Jazzer(실행 파일을 받지 않았다 — README 의 예를 "실행하지 않았다"고 밝혀 실었다) · ClusterFuzzLite(CI 와 컨테이너가 필요하다) · MSan · TSan(이 글의 실험 범위 밖 — 문서의 수치만 옮겼다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/testing/14-property-based-testing/2-summary.md` — "관련 주제·근거"의 후속·연결에: `[22-fuzzing-and-sanitizers](../22-fuzzing-and-sanitizers/2-summary.md) — 생성기 대신 커버리지 피드백으로 입력을 찾는 방법, 성질을 퍼즈 타깃의 오라클로 쓰기`.
- `cs/testing/16-coverage-and-its-limits/2-summary.md` — "관련 주제·근거"의 연결에: `22 — 커버리지를 수치가 아니라 탐색의 신호로 쓰는 경우`.
- `cs/testing/21-test-incidents/2-summary.md` — CrowdStrike 표의 "퍼징" 줄과 "쓰이는 자료구조" 의 퍼징 불릿 옆에: `22 — 퍼징의 원리`.
- `cs/testing/20-test-symptom-index/2-summary.md` — "초록인데 운영 장애" 갈래에: `22 — 죽지 않는 잘못(새니타이저 · 성질 단언)`.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` — 적용 2절의 "새니타이저는 실행된 경로만 본다. 퍼징으로 경로를 늘린다" 줄에: `testing/22` 링크.
- `cs/security/24-memory-safety-exploits/2-summary.md` — 적용의 "CI에서 ASan·UBSan으로 테스트를 돌린다" 줄에: `testing/22 — 입력을 넓히는 퍼징`.
- `cs/language/27-pl-incidents/2-summary.md` · `cs/security/30-security-incidents/2-summary.md` — 교훈 표의 "퍼징 + AddressSanitizer 빌드" 칸에: `testing/22`.
- `languages/c/syntax/58-ub-tools-warnings-and-sanitizers/2-summary.md` — "관련 자료"에: `cs/testing/22 — 새니타이저가 실행되지 않은 경로를 못 보는 한계를 퍼징으로 메우기`.
- `languages/go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/2-summary.md` — "퍼징은 이 묶음 밖이다" 줄에: `cs/testing/22`(원리).

### 확인하지 못한 것

- libFuzzer 의 실험 로그에서 `ft:` 가 늘어난 것이 횟수 구간 때문이라는 해석은 글에 싣지 않았다(libFuzzer 의 구간이 AFL 의 것과 같은지 소스로 확인하지 않았다). 횟수 구간의 수치는 AFL 문서의 것만 적었다.
- 체크섬 실험에서 엔진이 체크섬을 두 번 맞힌 까닭을 "`trace-cmp` 로 비교문의 두 값을 봤다"로 적은 것은 로그의 `CMP- DE:` 표시와 문서의 설명을 이은 해석이다. 내부 동작을 소스로 따라가지는 않았다.
- AFL 의 측정 표(GNU patch 2.7.3)와 Miller 의 수치는 원문의 값을 옮긴 것이고 다시 재지 않았다.
- Jazzer · ClusterFuzzLite 의 동작은 문서의 설명이다. OSS-Fuzz 의 누적 수치는 README 가 "As of May 2025"로 적은 값이라 글에 싣지 않았다.
- `4-study.md` 는 검사기의 꼴만 통과했다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

출처 열여덟 곳을 새로 받아 정리 글의 사실 문장(어림으로 90개 남짓)과 견주고, C · Go 실험을 모두 다시 돌렸다. 시드를 고정한 libFuzzer 의 실행 횟수(시드 1 ~ 10, 체크섬 빌드 셋)와 말뭉치의 수(67 → 14 → 9)는 같게 나왔다. 열 곳을 고쳤다: 용어집이 드는 엔진의 예(AFL++ → AFL), UBSan 이 기본으로는 멈추지 않는다는 점과 명령의 `-fno-sanitize-recover=undefined`(적힌 명령대로면 보고하고도 종료 코드 0), Go 의 타임아웃(문서의 1초가 아니라 1.27.1 에서는 60초), AFL 의 탐욕 방식 문장과 피드백 없음 행의 "같은 실행 횟수"를 출처의 세기로, 말뭉치 67개에 겹친 내용이 든다는 점, 줄인 입력의 마지막 바이트가 실행마다 다르다는 점, 체크섬 로그의 시드, `fuzz` 이름의 유래, "도달하지 못한다"의 단정. 질문 · 정답 · 단계 학습에서 고칠 것은 없었다. 남은 약한 곳: `CMP-` 줄의 해석은 소스로 따라가지 않았고, Jazzer · ClusterFuzzLite 는 문서만 보았으며, Go 의 처리량은 기계의 부하에 따라 달라진다(다시 돌렸을 때 30초에 905만 회).
