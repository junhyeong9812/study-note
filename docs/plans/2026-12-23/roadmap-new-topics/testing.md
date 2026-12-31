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

## 23-ci-test-strategy-selection-and-parallelism — CI 의 테스트 전략 (2026-12-31)

### 범위

- 변경 수 × 테스트 수의 곱과 세 가지 조절(언제 · 무엇을 · 어떻게), presubmit 과 post-submit 에 무엇을 두는지의 기준과 맞바꿈, 테스트 선택(의존 그래프 · 의존 거리 · 예측 선택 · 결과 캐시), 샤딩과 병렬 실행(개수 대 소요 시간 · 하한 · 준비 시간 · 도구마다의 나누는 법), 묶어서 돌리기와 범인 찾기(불안정 테스트와의 관계), 격리 대기열이 CI 에서 놓이는 자리.
- 읽는 자리는 09 뒤다. 폴더 번호는 23이라 커리큘럼 14절 표의 끝에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README 는 생성기로 다시 만들었다(초안 22 → 23).
- 파일: `1-question.md`(9문항 — 자료는 질문마다 몸 안에 넣었다) · `2-summary.md`(439줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 N1) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` 에서 presubmit · post-submit · 테스트 선택 · 샤드 · 격리(quarantine) · 병합 큐 · TAP 을 찾았다. 테스트 선택과 테스트 샤딩을 다룬 글은 없었다(샤드는 데이터베이스 쪽 글에만 나온다).
- 일부가 이미 있어 **좁혔다**.
  - presubmit · post-submit 의 뜻, "빠른 것 먼저"(커밋 단계 5 ~ 10분), 병합 큐와 mid-air collision, 파이프라인 DAG 와 임계 경로, 묶음의 이분 탐색 한 줄: `engineering-practice/06`. 이 글은 뜻을 다시 정의하지 않고 "각 단계에 무엇을 둘지의 기준과 내주는 것"만 썼다.
  - 불안정 테스트의 원인 · 재시도가 가리는 것 · 격리의 조건(담당자 · 기한 · 상한, Fowler · Micco): `testing/09`. 이 글의 6절은 격리가 CI 의 어느 줄에 놓이고 재시도와 무엇이 다른지만 다루고 나머지는 가리켰다.
  - 테스트의 크기와 범위: `testing/01`. 병렬 실행이 드러내는 공유 자원: `testing/09` 장애 5 · `testing/11`. 입력 해시와 캐시 · 영향 범위: `engineering-practice/07`.
- 다시 정의하지 않고 가리킨 것: 탐욕법(`algorithm/23`), 이분 탐색(`algorithm/06`), 그래프 탐색(`algorithm/11` · `12`).

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- 『Software Engineering at Google』 23장 — presubmit 의 기준과 맞바꿈, 전부를 presubmit 에 두지 않는 까닭, 95%+, TAP(의존 그래프 · 묶음 · 범인 찾기 · 자동 롤백), 밀폐 테스트와 Assistant(14분의 1 · 하루 50건), Takeout(12분의 1 · 표시의 자동 정리), hotlist. <https://abseil.io/resources/swe-book/html/ch23.html>
- Memon 외 "Taming Google-Scale Continuous Testing"(2017) — 자원의 곱, 초당 커밋 하나, 마일스톤 45분, 550만 가운데 6만 3천, 1.23%, 의존 거리 10, 모의 실행의 42%. <https://research.google.com/pubs/archive/45861.pdf>
- Machalica 외 "Predictive Test Selection"(arXiv 1810.05286v2) — 의존으로 고르기의 보장과 10⁴ 개, 분류기, 3분의 1 미만 · 비용 절반 · 95% · 99.9%, 어림이라는 점, 불안정성, Stabilization. <https://arxiv.org/abs/1810.05286>
- J. Micco(2016) — 전이의 84%. <https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html>
- Bazel — Test encyclopedia(Test sharding), Common definitions(`shard_count` · `flaky`), Command-Line Reference(`--cache_test_results` · `--test_sharding_strategy` · `--flaky_test_attempts`), Query language(`rdeps`). <https://bazel.build/reference/test-encyclopedia>
- Node.js `doc/api/cli.md`(`--test-shard`)와 v18.19.1 의 `lib/internal/test_runner/runner.js`(정렬한 목록의 `index % total`). Jest `docs/CLI.md`(`--shard`)와 `packages/jest-test-sequencer/src/index.ts`(경로의 SHA-1 로 정렬).
- pytest-xdist `docs/distribution.rst`(`--dist` 의 방식), Gradle "Testing in Java & JVM projects"(`maxParallelForks` · `forkEvery` · 태그), CircleCI 의 테스트 분할 문서(소요 시간 · 기록이 없을 때).
- GitHub Docs 저장소 — 매트릭스(`fail-fast` 기본값 · `max-parallel` · `continue-on-error`), "Skipping workflow runs"(건너뛴 워크플로의 Pending), 건너뛴 작업의 Success, 필수 워크플로와 경로 필터. <https://github.com/github/docs>
- Go 1.27.1 의 `go help test` · `go help testflag` · `go help build` 출력과 `cmd/go/internal/test/test.go`(`modTimeCutoff` 2초).
- 받아 두었으나 글의 근거로 쓰지 않은 것: SWE@G 11장, Fowler "Eradicating Non-Determinism in Tests"(09 가 이미 인용), GitHub "Managing a merge queue", Graham(1969)의 PDF(스캔본이라 글자를 읽지 못했다).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · 24코어 · 일반 사용자, 2026-12-31.

- Go 1.27.1: 패키지 넷(`api → order → money`, `report`)의 모듈에서 `go test ./...` 를 일곱 단계로 돌렸다 — 그대로(넷 다 cached) · 주석만 고침(넷 다 cached) · `money.Round` 의 동작을 고침(셋 재실행 · 실패, `report` cached) · 되돌림 · 모듈 안의 `testdata` 파일(`report` 만 재실행) · 모듈 밖 파일(넷 다 cached — 통과로 보고) · `-count=1`(실패). 단계 사이에 3초씩 쉬었다(처음 돌렸을 때는 쉬지 않아 2초 규칙 때문에 모듈 밖 파일의 단계에서도 재실행됐다).
- Node v18.19.1: 테스트 파일 12개(100 ~ 4,000 ms 의 `setTimeout`)를 `--test-shard=i/3` 과 소요 시간으로 나눈 파일 목록으로, 샤드 셋을 동시에 띄워(`--test-concurrency=1`) 세 번씩. 8.0초 대 5.3초, 세 번 모두 0.1초 단위까지 같았다.
- Python 3.12(계산, 시드 103): 로그정규 소요 시간 400개를 나누는 법 셋 · 샤드 수 1 ~ 64 로 계산. 변경 16개 묶음의 이분 탐색을 불안정 비율 0 · 1.5 · 5 · 20%, 확인 1 · 3회로 20만 번씩. 글에는 "계산"이라고 밝혔다.
- 돌리지 못한 것: Bazel · Jest · pytest-xdist · Gradle 의 병렬 실행 · CircleCI · GitHub Actions(설치돼 있지 않거나 CI 가 필요하다). 글의 YAML 과 Gradle 설정은 문서의 예를 줄인 것이고 실행하지 않았다고 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/testing/09-flaky-tests/2-summary.md` — "관련 주제·근거"의 선행·연결에: `[23-ci-test-strategy-selection-and-parallelism](../23-ci-test-strategy-selection-and-parallelism/2-summary.md) — 격리한 테스트가 CI 의 어느 줄에 놓이나, 불안정 테스트가 고르기와 범인 찾기를 틀리게 하는 길`. 적용 4절 "격리(quarantine)는 기한을 두고 쓴다"의 끝에도 같은 링크.
- `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` — 3절 "커밋 단계와 이후 단계"의 presubmit 불릿 아래와 장애 5 "느린 파이프라인"의 대처 줄(병렬화 · 테스트 분할)에: `testing/23 — 단계마다 무엇을 두나, 테스트 선택과 샤딩`.
- `cs/testing/01-why-test-and-pyramid/2-summary.md` — 장애 1 "아이스크림 콘 CI"의 대처에: `23 — 느린 테스트를 어느 단계에 두고 어떻게 나눠 돌리나`.
- `cs/testing/20-test-symptom-index/2-summary.md` — "테스트가 느리다" 갈래에: `23 — 준비 시간 · 가장 긴 테스트 · 샤드의 쏠림`.
- `cs/engineering-practice/07-build-systems-and-reproducibility/2-summary.md` — 증분 빌드의 "영향 범위" 줄에: `testing/23 — 같은 계산으로 돌릴 테스트를 고르기, 빠진 입력이 내는 틀린 초록`.
- `cs/testing/11-test-data-and-fixtures/2-summary.md` — 4절 "영속 픽스처의 격리"에: `23 — 샤딩과 병렬 실행`.
- `languages/go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/2-summary.md` — `t.Parallel` 을 다루는 자리에: `cs/testing/23 — 패키지 캐시가 보는 입력과 보지 못하는 입력`.

### 확인하지 못한 것

- 분석이 까닭으로 든 CS2023 SE-Validation 의 문구("Pre-commit and post-commit testing")는 원문을 열지 않았다. 글에도 싣지 않았다.
- "긴 것부터 가장 가벼운 곳에" 탐욕의 최악 비율(Graham 1969)은 원문이 스캔본이라 글자를 대조하지 못해 수치를 싣지 않았다. 하한(평균과 가장 긴 것 가운데 큰 쪽)은 산수로만 적었다.
- Machalica 외가 실린 학회 이름은 받은 arXiv 판에서 확인하지 못해 arXiv 번호와 판의 날짜만 적었다.
- Go 실험에서 주석만 고쳤을 때 넷 다 cached 인 까닭("컴파일 결과가 같아 같은 테스트 바이너리로 본다")은 해석이다. 캐시 키의 계산을 소스로 끝까지 따라가지 않았다.
- Bazel · Jest · xdist · Gradle · CircleCI · GitHub Actions 의 동작은 문서와 소스의 설명이다. Jest 의 소스는 main 가지의 것이고 어느 릴리스부터 그 꼴인지는 확인하지 않았다.
- GitHub 의 "건너뛴 작업은 Success"와 "경로 필터로 건너뛴 워크플로는 Pending"은 문서의 문장이다. 실제 저장소에서 재현하지 않았다.
- 두 계산 실험(샤드 수 · 범인 찾기)은 가정한 분포와 확률 위의 값이다. 준비 90초와 불안정 비율은 예시다.
- `4-study.md` 는 검사기의 꼴만 통과했다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

출처 스물한 곳을 새로 받아 정리 글의 사실 문장(어림으로 100개 남짓)과 견주고, Go · Node 실험과 두 계산을 모두 다시 돌렸다. 계산은 글자까지 같았고, Node 는 8.0초 대 5.3초, Go 는 단계마다의 cached · 재실행 · 실패가 같았다. 열 곳을 고쳤다: 질문 4의 조건(되돌린 뒤 한 번 돌려 두지 않으면 ⓑ 에서 되돌린 파일의 시각이 달라져 ⓒ 에서 `report` 가 다시 돌고 실패한다 — 실행으로 확인), Go 의 캐시가 파일의 내용이 아니라 크기와 고친 시각을 본다는 점(두 곳), Takeout 의 표시 자동 정리에서 불안정 테스트는 예외라는 점과 격리에서 나가는 조건, Memon 외의 1.23%가 실행이 아니라 테스트의 비율이라는 점(논문의 머리말은 실행이라 적지만 본문 표 II 의 설명은 테스트마다의 이력이다), 자동 롤백 조건의 까닭을 출처의 말로, `continue-on-error` 의 범위, 준비 시간을 먼저 줄이라는 일반 단정, "가장 흔한 자리"라는 단정, 실험 출력에서 뺀 줄의 설명, 건너뛴 작업의 근거 링크. 이에 맞춰 정답 4 · 8과 단계 학습 Q8의 요소도 고쳤다. 남은 약한 곳: Bazel · Jest · pytest-xdist · Gradle · CircleCI · GitHub Actions 는 문서와 소스만 보았고, CI 가 저장소를 새로 받을 때 Go 의 캐시가 맞지 않는다는 것은 `touch` 실험에서 미룬 해석이며, 격리에서 나가는 횟수의 산수는 실행끼리 독립이라고 본 값이다.
