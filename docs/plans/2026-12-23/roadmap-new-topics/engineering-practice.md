# 로드맵의 새 주제 — engineering-practice

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 21-debugging-methodology — 디버깅 방법

### 범위

- 결함 · 감염 · 실패의 사슬과 "거슬러 올라가 멈출 곳".
- 디버깅의 차례: 문제 적기 → 재현 → 가설과 예측 → 시험 → 고침 → 회귀 테스트. 시험을 고르는 기준과 틀린 가설의 기록.
- 재현: 세 조건(Minimal · Complete · Reproducible), 종료 코드를 내는 스크립트, 가끔만 나타나는 실패의 재현.
- 둘로 나눠 좁히기: 무엇을 나누나(이력 · 입력 · 구성요소 · 테스트 집합 · 설정), 성립 조건(바뀌는 지점이 하나), `git bisect` 의 `skip` · `old`/`new` · `--first-parent`.
- 입력 줄이기: ddmin 과 1-minimal, 비용.
- 고친 뒤: 진단의 두 조건(인과 · 잘못), 회귀 테스트를 먼저 넣기, 같은 실수 찾기.
- 디버거 · 로그 · 기록-재생 · 시스템 콜 추적 · 분산 추적 가운데 고르기(방법만).
- 장애 여섯: 증상만 고침 · 가끔만 실패하는 재현으로 bisect · 빌드 안 되는 구간 · 줄인 재현이 다른 버그 · 관찰하면 사라짐 · 상관을 원인으로 봄.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 9 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 05(코드 리뷰) 뒤, 06(CI/CD) 앞. 폴더 번호는 21 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 17절 표의 끝에 줄을 더하고 README 는 생성기로 다시 만들었다).

### 이미 있어 뺀 것과 가리킨 글

- `git bisect run` 의 종료 코드 규칙(0 · 125 · 1~127 · 128 이상)과 첫 진단 명령은 `engineering-practice/19` 적용 2절에 있다 — 규칙은 한 줄로 다시 적고 가리켰다. 이 글은 19 에 없는 것(건너뛴 구간의 결과 · 가끔만 실패하는 재현 · `--first-parent` · `old`/`new`)을 썼다.
- "작은 커밋이면 bisect 가 짚는 범위가 작다"와 그 실험은 `software-design/13` — 가리키기만 했다.
- 이진 탐색(경계 찾기) 자체는 `algorithm/06`, 테스트 오염자를 이분으로 찾기는 `testing/20` · `testing/09`, 불안정 테스트의 원인과 실패율 올리기는 `testing/09`, 축소(shrinking)는 `testing/14` — 한 줄로 가리켰다.
- 성능 문제의 가설 검증(예측을 먼저 적기 · 한 번에 하나만 바꾸기)은 `reliability/20`, 사고 대응과 사후 분석은 `reliability/26`, 로그 · 분산 추적 · 프로파일링은 `reliability/15` · `17` · `36`, `strace` 가 대상을 느리게 하는 것은 `os/02` — 가리켰다.
- 디버거의 장치(ptrace · 심볼 · 코어 덤프)는 os 영역의 새 주제 몫이라 쓰지 않았다(아직 없는 글이라 링크는 걸지 않았다).
- 낱말 검색(bisect · 디버깅 · 디버거 · 최소 재현 · 델타 디버깅): `cs/` 에서 걸린 글은 위의 것들이고 디버깅의 방법을 주제로 다룬 글은 없었다. `languages/` 의 bisect 는 Python `bisect` 모듈이고, `playground/` 에는 이 범위의 글이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-23)

- Google 『Site Reliability Engineering』 12장 "Effective Troubleshooting" — 가설-연역 방법 · Problem Report · Triage · Simplify and reduce · What touched it last · Test and Treat · Negative Results · Cure · 사례(`merge_join`) · Making Troubleshooting Easier. <https://sre.google/sre-book/effective-troubleshooting/>
- Andreas Zeller, 『The Debugging Book』 "Introduction to Debugging" — 낱말 넷 · cause-effect chain · scientific method · Checking Diagnoses · Homework after the Fix · Keep a Log · Rubberducking. "Reducing Failure-Inducing Inputs"(DeltaDebugger) — 비용 설명 한 대목(최선은 로그, 최악은 제곱에 비례)만 봤다. <https://www.debuggingbook.org/>
- A. Zeller, R. Hildebrandt, "Simplifying and Isolating Failure-Inducing Input", IEEE TSE 28(2), 2002 — 초록 · 1절(896줄 · 57번 · `<SELECT>`) · 정의 8 ~ 10 · ddmin 의 정의 · 명제 11 ~ 13. PDF 를 받아 글자로 바꿔 읽었고, 수식이 깨져 보인 명제 12 · 13(|c|² + 3|c| · 2·log₂|c|)은 PDF 6쪽을 그림으로 열어 확인했다. <https://www.st.cs.uni-saarland.de/papers/tse2002/tse2002.pdf>
- git-bisect 문서(git-scm.com — "last updated in 2.56.0") — Alternate terms · Bisect skip · Bisect run(종료 코드) · `--first-parent` · EXAMPLES(`make || exit 125` · hot-fix 병합 · 스크립트를 저장소 밖에). 설치본 2.43.0 의 man 에서 `--first-parent` 대목이 같음을 봤다. <https://git-scm.com/docs/git-bisect>
- Christian Couder, "Fighting regressions with git bisect"(git 문서 `git-bisect-lk2009` — 저자 · 날짜는 git 저장소의 `Documentation/git-bisect-lk2009.adoc` 머리에서) — first bad commit 이 여럿일 수 있음 · Bisection algorithm · Avoiding untestable commits · Using test suites and git bisect together · Adapting your work-flow. <https://git-scm.com/docs/git-bisect-lk2009>
- Stack Overflow 도움말 "How to create a Minimal, Reproducible Example". <https://stackoverflow.com/help/minimal-reproducible-example>
- MIT "The Missing Semester" 2026 "Debugging and Profiling" — Printf Debugging and Logging · Debuggers · Record-Replay Debugging · System Call Tracing(2020 강의도 받았으나 글은 2026 것을 따랐다). <https://missing.csail.mit.edu/2026/debugging-profiling/>
- rr 프로젝트 첫 쪽 — "record a failure once, then debug the recording, deterministically". <https://rr-project.org/>
- 받았으나 글에 쓰지 않은 것: Python `pdb` 문서 · `strace(1)` man 페이지. 열지 못한 것: debuggingrules.com(401) — Agans 의 아홉 규칙은 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

- 돌렸다(git 2.43.0 · Node 20.19.6 · Linux, 2026-12-23) — 일회용 저장소(커밋 200개 · 결함은 137번째)에서 `git bisect run`. A: 시험 7번에 범인. B: 131 ~ 140번째가 불러오기 실패(125)일 때 시험 16번 뒤 후보 11개로 멈춤(종료 코드 2). 같은 이력에서 125 대신 1 로 답하면 시험 7번에 131번째를 짚음. A · B 는 두 번 돌려 같은 출력을 봤다.
- 돌렸다 — 절반만 실패하는 재현으로 bisect 20회를 네 번. 커밋마다 1번: 정답 4 · 6 · 7 · 4회. 10번: 정답 19 · 20 · 20 · 20회. 앞쪽 커밋을 짚은 일은 없었다. 무작위라 다시 돌리면 수가 달라진다 — 글에는 범위로 적었다.
- 돌렸다 — JavaScript 로 쓴 ddmin(논문의 세 규칙) 으로 주문 256줄을 줄임: 한 줄 원인 12번 · 두 줄 원인 92번 · 느슨한 판정에서 다른 결함으로 옮겨 감 · 한 줄씩 빼기 256번. 두 번 돌려 같은 출력.
- 돌렸다 — 회귀 테스트 둘을 고치기 전(1개 실패) · 뒤(2개 통과)에 `node --test`.
- 돌리지 않았다 — rr · strace · gdb · pdb(문서의 설명만 옮겼다). 적용 2절의 `repro.sh` 와 bisect 명령 묶음은 예시이고 그대로 돌려 보지 않았다. `--first-parent` · `old`/`new` · `bisect replay` 는 문서로만 확인했다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/engineering-practice/05-code-review/2-summary.md` "관련 주제·근거"의 후속·연결 — 한 줄: 리뷰를 지나친 결함을 찾는 법은 `[21-debugging-methodology](../21-debugging-methodology/2-summary.md)`.
- `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` — "이분 탐색으로 범인 찾기" 줄(`git bisect` 를 03 으로 가리키는 자리)이나 "관련 주제·근거"의 선행에 한 줄.
- `cs/engineering-practice/19-practice-symptom-index/2-summary.md` — 적용 2절의 `git bisect run` 종료 코드 줄 아래에 한 줄(건너뛴 구간 · 가끔만 실패하는 재현은 21).
- `cs/engineering-practice/03-version-control-and-git-internals/2-summary.md` "관련 주제·근거"의 후속 — 이력을 탐색 도구로 쓰기.
- `cs/software-design/13-refactoring/2-summary.md` "관련 주제·근거" — bisect 가 틀리는 경우.
- `cs/testing/09-flaky-tests/2-summary.md` "관련 주제·근거" — 불안정한 재현으로 bisect 할 때.
- `cs/testing/14-property-based-testing/2-summary.md` 축소 설명 근처나 "관련 주제·근거" — ddmin.
- `cs/reliability/26-incident-response-and-postmortem/2-summary.md` "관련 주제·근거" — 완화 뒤의 원인 조사.
- os 영역에 디버거의 장치 주제가 생기면 그 글과 이 글을 서로 가리킨다(이 글 들머리의 "os 영역의 몫"에 링크).

### 확인하지 못한 것

- git-bisect 문서는 git-scm.com 의 지금 문서(2.56.0 에서 마지막으로 바뀜)를 받았다. 설치본 2.43.0 과 문장을 하나하나 대조하지는 않았다(`--first-parent` 대목과 실험에 쓴 `skip` · `run` 의 동작만 봤다).
- Couder 글의 Andreas Ericsson 수치(142.6시간 → 16.2시간)는 한 사람의 메일 인용이라 글에 쓰지 않았다.
- Kernighan 의 말은 Missing Semester 가 인용한 것을 옮겼고 원전("Unix for Beginners")은 열지 않았다.
- 실험 C 의 "절반만 실패"는 `Math.random()` 으로 만든 모형이다. 실제 경쟁 조건의 실패율 분포를 뜻하지 않는다. 실험 D ~ F 도 시험 한 번이 함수 호출 한 번인 모형이다.
- `scripts/sync/tests` 가 처음 돌릴 때 35개 가운데 1개 실패했고(다른 검사와 잇달아 돌릴 때), 바로 다시 세 번 돌리니 모두 통과했다. 이 변경이 닿지 않는 스크립트라 원인은 보지 않았다.

### 출처 대조

정리 글의 사실 문장 약 70개(낱말 넷의 정의 · 인용 7개 · SRE 12장의 각 대목 · git-bisect 문서의 `skip` · `run` 종료 코드 · `--first-parent` · `old`/`new` · `replay` · 저장소 밖 스크립트 · Couder 글의 시험 지점 계산과 저자 · 날짜 · 논문의 1-minimal 정의 · 명제 12 · 13 · 896줄 · 57번 · Stack Overflow 의 세 조건 · Missing Semester 의 도구 구분 · rr 의 제약)를 원문을 새로 받아 대조했고, 실험 A · B(후보 11개 · 종료 코드 2 · 1 로 답하면 `c131`) · D ~ F(12 · 92 · 10번, 한 줄씩 256번) · 회귀 테스트(1 실패 → 2 통과)는 따로 만든 저장소와 스크립트로 다시 돌려 같은 값을 얻었다. 실험 C 는 두 묶음을 다시 돌려 커밋마다 1번일 때 정답 3 · 6회, 10번일 때 20 · 20회였고 앞쪽 커밋을 짚은 일은 없었다 — 무작위라 글의 범위(4 ~ 7회)와 한 번 어긋났으나 관찰의 뜻은 같다. 고친 것 둘: "Problem Report"를 『The Debugging Book』 쪽으로 읽힐 수 있게 "같은 장"이라 적은 것을 "SRE 12장"으로, 시험 지점 계산의 식을 Couder 글대로(조상 수에 1 을 더한 값 a 의 min(a, N − a)) 바로잡았다. 질문 · 정답 · 단계 학습(절 이름 일치 · 힌트)과 기존 글(19 의 종료 코드 규칙 · software-design/13 · testing/09 · 20)과의 어긋남은 찾지 못했다. 남은 약한 곳: 실험 C 의 횟수는 돌릴 때마다 달라진다. rr · strace · 디버거는 돌리지 않고 문서의 설명만 옮겼다.
