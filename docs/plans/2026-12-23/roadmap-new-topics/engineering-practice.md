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

## 22-infrastructure-as-code-and-gitops — 코드형 인프라와 GitOps

### 범위

- 명령과 선언: 절차(셸 스크립트) · 자원마다의 원하는 값(Ansible 의 Resource Model) · 전체의 원하는 상태(OpenTofu · Terraform).
- 설정 · 상태 · 실제 셋의 견줌: 상태가 있는 까닭 셋(대응 · 메타데이터 · 성능), 일대일 묶음, 어느 쪽이 다르면 어떤 계획이 나오나.
- plan → apply: 추측 계획과 저장한 계획, 낡은 계획의 거절, `-refresh-only` · `-refresh=false` · `-target` · `-detailed-exitcode`, 지운 뒤 만들기(replace)와 `prevent_destroy` · `create_before_destroy`.
- 상태 파일을 여럿이 쓰기: 원격 상태 · 잠금 · `force-unlock` · 상태와 계획 파일의 비밀값.
- GitOps: Weaveworks 2017 의 다섯 줄, OpenGitOps 원칙 넷과 용어집, 밀어 넣기와 끌어다 맞추기, Argo CD(자동 동기화 · `prune` · `selfHeal` · 확인 주기) · Flux(`interval` · `prune` · `suspend`)의 기본 동작.
- 적용: 있는 것을 `import` 로 들여오기, PR 에서 plan · 병합 뒤 apply, 정해진 시각의 plan 으로 드리프트 찾기, 쿠버네티스 없는 서버에서의 작은 끌어오기(Docker Compose), 손으로 고친 뒤의 뒤처리.
- 장애 여섯: 손으로 고친 값이 사라짐 · 상태를 잃음 · 읽지 않은 replace · 검토한 계획과 다른 적용 · 남은 잠금 · "전부 없어졌다"로 읽고 지우거나 잊음.
- 파일: 정리 글(450줄) · 질문 10 · 정답 10 · 단계 학습(절 8 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 08(컨테이너 이미지) 뒤, 09 앞. 폴더 번호는 22 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 17절 표의 21 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다).

### 이미 있어 뺀 것과 가리킨 글

- 명령형 · 선언형 · 원하는 상태 · 조정 루프 · 레벨 방식의 정의와 실험은 `reliability/54` 에 있다 — 다시 정의하지 않고 가리켰다. "한 필드에 주인은 하나"(자동 확장기와 선언 파일이 `replicas` 를 번갈아 씀)도 54 의 적용 3절 · 장애 2 를 가리키고, 이 글은 `ignore_changes` · `ignoreDifferences` 한 줄만 썼다.
- 환경 사이 설정 드리프트의 정의와 견주는 스크립트는 `software-design/48`, DR 리전의 드리프트는 `reliability/46`, 설정 변경을 단계로 나눠 반영하고 되돌리기는 `reliability/56` — 가리켰다.
- 수동 배포 누락과 산출물 해시로 확인하기는 `engineering-practice/06` · `19` 에 있다(이 글은 쓰지 않았다). 멱등은 `reliability/13`, 시크릿 관리는 `security/09`, 낙관적 잠금은 `database/52`, 분산 잠금은 `distributed/12`, 타이머는 `os/45` — 한 줄로 가리켰다.
- Terraform 의 라이선스 변경과 OpenTofu 의 출범은 `engineering-practice/13` 의 연표에 있다 — 가리켰다.
- 낱말 검색(GitOps · Terraform · OpenTofu · 코드형 인프라 · Ansible · Argo CD · Flux · 드리프트 · 선언적): `cs/` 에서 걸린 글은 위의 것들과 다른 뜻의 것(Flux 아키텍처 — `software-design/42` · `web-platform/21`, 시계 드리프트 — `distributed`)이었다. `languages/` · `playground/` 에는 이 범위의 글이 없었다(`playground/python` 의 SSH 원격 실행 글에 Ansible 이 낱말로만 나온다).

### 연 출처(원문을 받아 확인한 것 — 모두 2026-12-31)

- Martin Fowler, "InfrastructureAsCode"(2016-03-01) — 정의 · 실천 여섯 · 이점. "SnowflakeServer"(2012-07-10) — 다시 만들기 · 바꾸기 어려움. <https://martinfowler.com/bliki/InfrastructureAsCode.html>
- OpenTofu 문서(저장소 `opentofu/opentofu` 태그 v1.13.14 의 `website/docs`) — `intro/index` · `language/state/index` · `purpose` · `remote` · `locking` · `sensitive-data` · `cli/state/recover` · `cli/commands/plan` · `apply` · `refresh` · `state/rm` · `language/resources/behavior` · `language/import/index` · `language/settings/backends/local`. 릴리스 날짜는 GitHub 릴리스에서(v1.13.14 — 2026-12-28).
- Terraform 문서(저장소 `hashicorp/web-unified-docs` 의 `content/terraform/v1.14.x` · `v1.17.x`) — "Purpose of Terraform State"를 OpenTofu 것과 줄 단위로 견줬다(도구 이름과 몇 문장만 다름). `cli/commands/plan`(v1.14)은 추측 계획 · `-refresh-only` · `-detailed-exitcode` 가 있는 것만 봤다.
- `hashicorp/terraform-provider-local` v2.9.1 — `docs/resources/file.md` 와 `internal/provider/resource_local_file.go` 의 `Read`(파일이 없거나 내용의 SHA-1 이 상태의 ID 와 다르면 상태에서 뺀다).
- Ansible 문서(저장소 `ansible/ansible-documentation` 의 `devel`) — 용어집 "Idempotency" · "Resource Model". check mode 문서도 받았으나 글에 쓰지 않았다.
- OpenGitOps `PRINCIPLES.md` · `GLOSSARY.md` · `README.md`(태그 v1.0.0 — 릴리스 2021-10-08). <https://github.com/open-gitops/documents>
- Weaveworks, "GitOps - Operations by Pull Request"(2017-08-07) — 원래 주소가 닫혀 웹 아카이브의 2018년 사본으로 읽었다.
- Argo CD 문서(저장소 `argoproj/argo-cd` 태그 v3.6.7 의 `docs`) — `user-guide/auto_sync` · `core_concepts` · `operator-manual/architecture` · `user-guide/diffing` · `faq`(확인 주기).
- Flux 문서 — `fluxcd/website` 의 `content/en/flux/concepts.md` 와 `fluxcd/kustomize-controller` 의 `docs/spec/v1/kustomizations.md`. 둘 다 받은 날의 `main` 이다(태그로 고정하지 않았다).
- Docker Compose 문서(저장소 `docker/compose` 의 `main` — `docs/reference/compose_up.md`).

### 돌린 실험과 돌리지 못한 것

- 돌렸다(OpenTofu 1.13.14 · hashicorp/local 2.9.1 · Linux) — 파일 둘을 관리하는 설정으로 A: 빈 상태에서 만들기와 "No changes"(종료 코드 0) · B: 실제 파일을 손으로 고침(종료 코드 2 · `-refresh-only` · 적용 뒤 설정의 값으로 돌아감) · C: 상태 파일을 치움("2 to add")과 되찾음 · D: 블록을 지움("1 to destroy") · E: 저장한 계획을 만든 뒤 다른 적용이 끼어듦("Saved plan is stale", 종료 코드 1) · F: 동시에 두 `apply`(둘째가 잠금 오류). 두 번 돌려 출력이 같았다. 실제 파일을 지운 뒤의 계획("1 to add", 종료 코드 2)도 한 번 돌려 봤다(단계 학습의 바꾼 질문에 쓴 값).
- 돌렸다(Python 3.12.3 · git 2.43.0 · Linux) — 실제 git 저장소를 정본으로 둔 모형. 밀어 넣기 · 끌어다 맞추기(되돌리기와 지우기 꺼짐 / 되돌리기만 켬 / 둘 다 켬)를 여덟 틱 동안. 저장소와 실제가 달랐던 틱이 6 · 4 · 1 · 0. 두 번 돌려 출력이 같았다.
- 돌리지 않았다 — Terraform · Argo CD · Flux · Ansible · Docker Compose(Docker 는 쓰지 않기로 돼 있다 · 쿠버네티스 클러스터 없음). 클라우드 자원 · 원격 백엔드 · `import` · `force-unlock` · `prevent_destroy` · `create_before_destroy` 는 문서로만 확인했다. 적용 2 · 3절의 명령 묶음은 예시다.
- 실험의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 돌린 PC 의 시계는 그 이튿날 새벽이었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` — 적용 4절 "배포에서 사람 손을 뺀다" 끝이나 "관련 주제·근거"의 후속에 한 줄: 배포할 자리(인프라)를 코드로 적고 드리프트를 찾는 법은 `[22-infrastructure-as-code-and-gitops](../22-infrastructure-as-code-and-gitops/2-summary.md)`.
- `cs/engineering-practice/08-container-image-optimization/2-summary.md` "관련 주제·근거"의 후속 — 읽는 자리의 다음 주제.
- `cs/software-design/48-configuration-and-12factor/2-summary.md` — 적용 3절 "진단 — 환경 사이 드리프트" 끝이나 장애 1 의 대처에 한 줄(인프라 쪽의 드리프트와 `plan`).
- `cs/reliability/54-container-orchestration-and-reconciliation/2-summary.md` — 장애 2 의 원인 줄("저장소의 선언을 주기적으로 적용하는 도구")이나 "관련 주제·근거"에 한 줄(GitOps 에이전트의 `selfHeal` · `prune`).
- `cs/reliability/56-configuration-change-safety/2-summary.md` "관련 주제·근거"의 선행 — 변경을 코드로 적고 계획을 검토하기.
- `cs/reliability/46-disaster-recovery/2-summary.md` — "드리프트를 관리한다" 줄 근처에 한 줄.
- `cs/engineering-practice/13-build-vs-buy-and-adoption/2-summary.md` — OpenTofu 연표 줄에 한 줄(도구의 동작은 22).
- `cs/engineering-practice/19-practice-symptom-index/2-summary.md` — "한 서버만 다른 동작" 줄의 가리킴에 22 를 더할 수 있다.

### 확인하지 못한 것

- 클라우드 자원에서 밖에서 바뀐 속성이 계획에 "제자리에서 고침"으로 나오는 모습은 돌려 보지 못했다. 실험의 `local_file` 은 내용이 달라지면 없어진 것으로 읽는 자원이라 "만든다"로 나왔다(글에 그렇게 적었다).
- 저장한 계획이 낡았는지를 도구가 무엇으로 판정하는지(상태의 일련번호 등)는 문서에서 찾지 못해 글에 쓰지 않았다. 오류 문구와 동작만 실험으로 봤다.
- Docker Compose 의 `up` 이 설정이 바뀌지 않은 컨테이너에 손으로 가한 변경까지 되돌리는지는 확인하지 못했다(정리 글의 `[?]` 한 곳).
- Flux 문서 둘과 Compose 문서는 태그가 아니라 `main` 을 받았다. Flux 의 "5분마다"(개념 문서)와 "`interval` 은 꼭 적는 칸"(명세)은 서로 다른 문서의 말이라 글에는 "`.spec.interval` 마다"로만 적었다.
- Weaveworks 글은 웹 아카이브 사본이다. 원래 주소는 열리지 않았다.
- Terraform 자체는 설치하지 않았다. Terraform 의 동작은 OpenTofu 의 실험과 두 문서가 같다는 것에 기댔다.
- roadmap.sh 와 CS2023 의 해당 대목은 다시 열지 않았다(분석 문서의 근거를 그대로 받았다).

### 출처 대조 — 22

정리 글의 사실 문장 약 95개(Fowler 글 둘의 정의 · 날짜 · 실천 여섯 · OpenTofu 문서의 상태의 목적 셋 · 일대일 · 계획의 차례 · 선택지 넷 · 종료 코드 · 잠금 · 민감한 데이터 · `refresh` 의 경고 · lifecycle · `import` · 프로바이더의 `Read` · Ansible 용어집 · OpenGitOps 원칙 넷과 용어집 · Weaveworks 의 다섯 줄 · Argo CD 의 기본값과 확인 주기 · Flux 의 `interval` · `prune` · `suspend` · Compose 의 `up`)를 원문을 새로 받아 대조했고, 실험 둘(OpenTofu A ~ F · 밀어 넣기와 끌어다 맞추기 네 방식)을 다른 자리에서 다시 돌려 글의 출력과 글자까지 같은 값을 얻었다. 질문 3 의 설정 그대로의 세 경우, 지운 파일의 계획(종료 코드 2), 상태 없이 적용(같은 경로에 덮어씀), `prevent_destroy` 의 거절과 블록을 지웠을 때 막지 못하는 것도 따로 돌려 확인했다. 고친 것 여섯: 장애 6 의 "보이는 형태"(실제를 "없다"로 잘못 읽으면 계획은 삭제가 아니라 전부 다시 만들기로 나온다 — 돌려서 확인. 커리큘럼 줄도 맞춤) · Argo CD 의 `ignoreDifferences` 가 `ignore_changes` 와 "같은 일을 한다"고 한 것(기본으로는 견줌에만 쓰이고 동기화에서는 저장소의 값이 적용된다) · "에이전트가 도는 곳에서는" 손 수정이 되돌아간다고 넓게 말한 두 곳(되돌리는 설정이 켜진 때만) · 상태와 계획 파일이 평문이라는 말에 OpenTofu 의 암호화 설정이라는 조건 · 밀어 넣기의 정의에 지운 파일도 반영한다는 것(정리 글과 질문 9). 이때 OpenTofu 의 "State and Plan Encryption"(v1.13.14)과 Argo CD 의 "Sync Options"(v3.6.7)를 새로 열어 근거에 더했다. 남은 약한 곳: Argo CD · Flux · Compose · Terraform 은 문서로만 확인했고, 제자리에서 고치는 계획과 원격 백엔드의 잠금은 돌려 보지 못했다. Compose 의 `[?]` 한 곳도 그대로다.

## 23-ai-assisted-development — AI 와 함께 개발하기

### 범위

- 쓰는 쪽만 다뤘다 — 코딩 에이전트에게 일을 맡기고 확인하는 사람의 자리.
- 병목이 옮겨 간다: DORA 2024 · 2025 의 발표 수치, METR 2025 의 무작위 실험(예상 · 사후 어림 · 실제)과 2026-02 의 뒤이은 글, 대기열 모형.
- 작은 단위: 잘 잘린 과제의 세 조건, 맡기지 않을 일, 구체적인 글, 명세 파일과 새 세션, 단위마다 커밋, 작업 트리.
- 검증 루프: 끝난 것처럼 보일 때 멈춤, 돌려 볼 검사, 검사를 거는 단계, 부탁과 강제, 증거로 받는 보고, 검사가 과녁이 될 때(ImpossibleBench).
- 리뷰 부담: 맡긴 사람이 첫 리뷰어, 믿음이 검증을 앞지름(Perry 외), 만든 쪽이 승인하지 못하게 하는 제품의 통제, 새 리뷰어와 다시 맡기기의 차이, 지어낸 패키지 이름, 읽는 차례.
- 권한과 비밀값: 내 계정과 내 환경 변수로 돈다, 승인을 끄는 것은 가둔 곳에서만, 읽기 거부 규칙과 그 가장자리, 비밀값을 닿지 않는 곳에.
- 지침 파일: `AGENTS.md` 의 목적과 우선순위, 무엇을 적고 적지 않나.
- 장애 여섯: 검사 없이 "완료" · 초록인데 요구가 안 됨 · 큰 PR 이 쌓임 · 없는 패키지 · 비밀값이 대화와 커밋에 · 지침을 어김.
- 파일: 정리 글(382줄) · 질문 10 · 정답 10 · 단계 학습(절 9 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 21(디버깅 방법) 뒤. 폴더 번호는 23 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 17절 표의 22 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다). 작업 목록의 자리는 "21 뒤"인데 선수에 06 이 들어 있다 — 21 의 읽는 자리가 06 앞이므로 둘이 어긋난다. 글은 06 을 선행으로 적었고 목록의 줄에는 "21 뒤"만 적었다. 읽는 차례는 경로 설정에서 06 뒤로 잡는 편이 맞아 보인다.

### 이미 있어 뺀 것과 가리킨 글

- 승인 규칙의 차례 · 권한 단계 · 격리가 승인을 대신하는 자리 · 자격 증명을 경계 밖에 두기는 `ai-engineering/32` 가 깊게 다룬다 — 다시 쓰지 않고 가리켰다. 이 글은 쓰는 사람이 기억할 셋(승인을 끄는 것은 가둔 곳에서만 · 읽기는 거부 규칙으로 · 규칙은 도구 호출에 맞춘다)과 실험 B 만 썼다.
- 에이전트 루프 · 턴 예산 · 종료 조건은 `ai-engineering/20`, 간접 인젝션과 "보장은 모델 밖에서"는 `ai-engineering/22`, 문맥 예산 · 컴팩션 · 기억 파일은 `ai-engineering/29`, 채점기와 보여 주지 않은 과제는 `ai-engineering/30` — 한 줄로 가리켰다. 하네스와 문맥 창은 다시 길게 정의하지 않았다.
- 변경의 크기에 대한 공개 수치와 큰 PR 의 형식적 승인은 `engineering-practice/05`, 필수 검사와 파이프라인은 `06`, WIP 상한과 리틀의 법칙은 `01`, 장수 브랜치는 `04`, 굿하트의 법칙은 `09` — 가리켰다.
- TDD 의 사이클은 `testing/05`, 변이 테스트는 `testing/15`, 속성 기반 테스트는 `testing/14`, typosquatting 은 `security/25`, 최소 권한은 `security/01`, 시크릿 관리는 `security/09`, 환경 변수의 상속은 `os/41` — 가리켰다.
- 하네스의 지침 · 스킬 · 훅을 꾸미는 법(만드는 쪽)은 쓰지 않았다. ai-engineering 영역에 들어올 주제의 몫이고 아직 없는 글이라 링크는 걸지 않았다.
- 낱말 검색(코딩 에이전트 · Claude Code · Copilot · AI 보조 · 바이브 코딩): `cs/` 에서 걸린 글은 `ai-engineering/26` · `29` · `30` · `32` 와 `testing/14`(jqwik 의 조항 한 줄)이고, 쓰는 쪽의 실천을 주제로 다룬 글은 없었다. `languages/` · `playground/` 에는 걸린 글이 없었다.

### 연 출처(원문을 받아 확인한 것 — 모두 2026-12-31)

- MIT "The Missing Semester" 2026 "Agentic Coding" — 정의 · 인턴의 관리자 · 하네스가 하는 일 · Privacy · Use cases(피드백 루프 · 테스트 주도) · Parallel agents · AGENTS.md · What to watch out for · 연습 문제의 yolo mode. <https://missing.csail.mit.edu/2026/agentic-coding/>
- Claude Code 문서 "Best practices for Claude Code"(마크다운 원문) — 결정적 · 비결정적 지시의 표, "Tell Claude what it can't see", "Give Claude a check to run", `Stop` 훅, 거부 규칙과 그 가장자리, "Steer the session", "Let Claude run without you"의 다섯 물음, "Run sessions in parallel", "What you can stop doing". 같은 문서의 "Security" · "Settings"도 받았으나 글에 쓰지 않았다. <https://code.claude.com/docs/en/best-practices>
- GitHub 문서 "Best practices for using GitHub Copilot to work on tasks" — 잘 잘린 과제 · 맡기지 않을 일 · 지침 파일의 종류. "Risks and mitigations for GitHub Copilot cloud agent" — 사람의 리뷰와 병합 · 맡긴 사용자의 승인 금지 · 가지 하나 · 공동 저자 · 숨긴 글 거르기. <https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations>
- AGENTS.md 사이트 — 목적 · FAQ(필수 칸 · 충돌할 때) · 관리 주체. <https://agents.md/>
- Google Cloud 블로그 "Announcing the 2024 DORA report"(2024-10-22) · "Announcing the 2025 DORA Report"(2025-09-23) — 수치와 풀이. dora.dev 의 2024 · 2025 보고서 쪽 · AI 쪽 · 2025 정오표 쪽(요약 문단만).
- arXiv 초록 쪽 넷 — 2507.09089(METR 2025) · 2510.20270(ImpossibleBench) · 2211.03622(Perry 외 — 학회 표기 CCS '23 은 같은 쪽의 학술지 참조 줄에서) · 2406.10279(Spracklen 외).
- METR, "We are Changing our Developer Productivity Experiment Design"(2026-02-24) — 뒤이은 실험의 한계와 19% 의 신뢰 구간. 2025-07-10 의 원래 글도 받았으나 수치는 arXiv 초록에서 옮겼다.

### 돌린 실험과 돌리지 못한 것

- 돌렸다(Python 3.12.3 `unittest` · git 2.43.0 · Linux) — A: 일회용 저장소에서 종료 코드가 0 인 변경 넷(고침 · 테스트 삭제 · 건너뛰기 · 입력만 맞춤)을 테스트 폴더의 diff · 돌린 수 · 건너뜀 수 · 저장소 밖의 검사로 가름. 두 번 돌려 출력이 같았다. 입력만 맞춘 변경에 250,000 을 넣으면 225,000 이 나오는 것, 기대값을 180000 으로 고친 변경이 통과하는 것(단계 학습의 바꾼 질문)도 따로 확인했다.
- 돌렸다(bash 5.2 · git 2.43.0 · Linux) — B: 무시한 `.env` 가 `git ls-files` · `git grep` 에는 없고 `ls -A` · `grep -r` 에는 있음, 내보낸 환경 변수가 자식 셸에 보이고 `env -u` · `env -i` 로는 보이지 않음, `git worktree add` 로 만든 작업 트리에 `.env` 가 없음. 두 번 돌려 출력이 같았다. 질문 8 의 명령 묶음도 그대로 돌려 같은 결과를 봤다.
- 돌렸다(Python 3.12.3) — C: 리뷰 여력 하루 400줄 · 만드는 양 300줄과 1,200줄 · 대기 상한 800줄 · 여력 두 배의 네 방식을 20일. 난수가 없는 모형이고 수치는 예시다. 바꾼 질문의 값(여력 600줄 — 병합 12,000 · 대기 12,000)은 손으로 계산했다.
- 돌리지 않았다 — 코딩 에이전트 자체. 실험 A 의 변경 넷은 손으로 만든 것이다. `Stop` 훅 · 거부 규칙 · 샌드박스 · Copilot 의 통제는 문서로만 확인했다. 적용 2절의 맡기는 글은 예시다.
- 실험의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 돌린 PC 의 시계는 그 이튿날이었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/engineering-practice/05-code-review/2-summary.md` "관련 주제·근거"의 후속·연결 — 한 줄: 에이전트가 쓴 변경의 리뷰와 승인 규칙은 `[23-ai-assisted-development](../23-ai-assisted-development/2-summary.md)`.
- `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` "관련 주제·근거"의 후속 — 필수 검사가 에이전트의 검증 루프를 지키는 자리.
- `cs/engineering-practice/21-debugging-methodology/2-summary.md` "관련 주제·근거" — 읽는 자리의 다음 주제(새 주제끼리라 같은 묶음에서 넣을 수 있다).
- `cs/engineering-practice/09-dora-metrics/2-summary.md` — 2025 보고서를 적은 줄 근처에 한 줄(AI 도입과 안정성의 관계는 23).
- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` "관련 주제·근거" — 만든 에이전트를 쓰는 쪽의 실천.
- `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md` "관련 주제·근거" — 쓰는 사람의 자리에서 본 권한과 비밀값(무시한 파일 · 환경 변수의 실험).
- `cs/ai-engineering/30-agent-evaluation/2-summary.md` — "완료라고 말했는데 환경에는 없다" 장애 근처에 한 줄(작업 중의 검증 루프).
- `cs/testing/05-tdd/2-summary.md` "관련 주제·근거" — 테스트를 먼저 쓰고 사람이 살핀 뒤 구현을 맡기기.
- `cs/security/25-supply-chain-security/2-summary.md` — typosquatting 절 끝에 한 줄(모델이 지어낸 패키지 이름).

### 확인하지 못한 것

- DORA 2024 · 2025 보고서는 PDF 를 받아 글이 쓴 수치와 AI 의 영향을 적은 쪽만 읽었다(출처 대조 때 — 처음 쓸 때는 열지 못했다). 나머지 장은 읽지 않았다. 일곱 능력(AI Capabilities Model)은 글에 쓰지 않았다.
- 논문 넷은 arXiv 초록만 읽었다(ImpossibleBench 는 출처 대조 때 5.3절을 더 읽었다). ImpossibleBench 의 나머지 모델별 속임 비율, Spracklen 외의 "같은 이름이 되풀이해 나온다"는 결과, Perry 외의 과제별 수치는 본문에 있어 쓰지 않았다.
- METR 의 2026-02 글은 머리말에서 "20% 느려짐"이라 적고 본문에서 "19% 더 걸림(신뢰 구간 +2% ~ +39%)"이라 적는다. 글은 arXiv 초록의 19% 를 따랐고 신뢰 구간은 쓰지 않았다.
- Claude Code · Copilot 문서는 받은 날의 판이다(판 번호가 없는 문서). 제품의 이름과 기본값은 바뀐다 — 글에 "제품 문서라 판에 따라 바뀐다"고 적었다. Copilot 문서는 제품을 "cloud agent"라 부른다(예전 이름 coding agent).
- `AGENTS.md` 를 어느 제품이 실제로 읽는지는 사이트의 목록과 Copilot 문서의 지침 파일 목록만 봤다. OpenAI Codex 문서는 열지 않았다.
- `.gitignore` 를 따르는 검색 도구(ripgrep 의 기본 동작 등)는 문서를 열지 않아 글에 쓰지 않았다. 실험 B 는 `grep -r` 과 `ls` 로만 보였다.
- roadmap.sh 와 분석 문서의 근거는 다시 열지 않았다.

### 출처 대조 — 23

정리 글의 사실 문장 약 90개(Missing Semester 의 정의 · 주의 · yolo mode, Claude Code "Best practices" 의 인용과 설정, Copilot 문서 둘의 과제 조건과 통제, agents.md, DORA 두 해의 수치, METR 의 실험과 2026-02 의 글, 논문 셋의 수치)를 원문을 새로 받아 대조했다. 수치와 날짜는 모두 맞았다. 실험 셋을 다른 자리에서 다시 돌려 같은 값을 얻었고, 대기열 모형은 따로 짠 코드로도 확인했다. 질문 8 의 명령 묶음, 바꾼 질문의 값(기대값을 고친 변경 · 리뷰 여력 600줄)도 돌려 봤다. 질문 9 의 패키지 이름은 PyPI 에 없는 이름이다(2026-12-31 조회).

고친 것: ① 하네스가 기본으로 확인을 묻는다는 말에 제품마다 기본값이 다름을 더함(Claude Code 의 대화형 세션은 자동 단계에서 시작) ② "같은 일을 다시 맡기는 것은 도움이 되지 않는다"를 문서가 말한 만큼(하위 에이전트에 넘기기)으로 좁힘 — Missing Semester 는 여러 번 돌려 고르기를 권할 만한 방법으로 적는다(질문 7 · 정답 · 단계 학습도) ③ 검사의 세기 차례에서 새 리뷰어를 가장 센 쪽에 둔 것 ④ `Stop` 훅의 한도 ⑤ 실험 C 의 상한 규칙이 돌린 코드와 다르게 적힌 것과 표의 뜻이 헷갈리는 칸 이름(소수 둘째 자리까지 다시 출력) ⑥ 조사와 측정이 병목의 이동을 "같은 쪽으로 가리킨다"고 넓게 말한 것 ⑦ "제품들은" 규칙으로 둔다고 넓게 말한 것(확인한 것은 Copilot 하나) ⑧ CI 는 에이전트가 고칠 수 없는 곳이라는 단정 — PR 이 워크플로 파일을 고칠 수 있음을 더함 ⑨ 빠져나갈 길에 대한 단정을 ImpossibleBench 5.3절의 측정으로 바꿈 ⑩ 샌드박스 밖 재시도 · 환경 변수를 걸러 내는 하네스 · `AGENTS.md` 를 읽는 조건 · 지침에 적을 것의 범위 · 사람이 직접 할 일의 말투 · 멈추는 것이 "가장 싸다"는 말. DORA 보고서 본문에서 "25% 늘 때마다"와 변경의 크기에 대한 가설을 확인해 근거에 더했다.

새로 연 출처: DORA 2024 · 2025 보고서 PDF, ImpossibleBench 5.3절, Claude Code 문서 "How Claude remembers your project", GitHub 문서 "Events that trigger workflows". 남은 약한 곳: 에이전트를 실제로 돌린 실험이 없고, 하네스의 동작은 Claude Code 와 Copilot 두 제품의 문서에만 기댄다. 둘 다 자주 바뀌는 문서다. 읽는 차례 · 단위의 기준 표 · 적용 4절은 출처가 아니라 글의 정리다.

## 25-release-management-and-versioning — 릴리스 관리와 버전

### 범위

- 내는 쪽의 버전 규칙: SemVer 2.0.0 의 공개 API 선언 · 낸 판은 고치지 않기 · 폐기는 MINOR · 시험판과 빌드 메타데이터 · 우선순위(11항), 실수했을 때의 FAQ. 달력 버전(CalVer)과 빌드 식별자, 세 이름이 답하는 물음.
- 이름을 커밋에 묶기: 주석 태그와 가벼운 태그, `git describe`, 나간 태그를 다시 붙이는 문제("On Re-tagging" · 2.20 부터의 fetch 거절).
- 변경 기록: Keep a Changelog 1.1.0 의 정의 · 지침 · 종류 · `Unreleased` · 커밋 로그를 붙이는 것의 문제 · `[YANKED]`, Conventional Commits 1.0.0 과 SemVer 의 대응, 릴리스에 든 변경의 보고서(SRE 8장).
- 릴리스 브랜치: 자르는 까닭과 자르는 점, 뒤늦게 만들기, 체리픽 뒤 다시 시험, 옮길 수 있는 변경의 종류와 차례 · 지원 기간(쿠버네티스), 지우기 전의 태그, `cherry-pick -x`.
- 산출물 승격: 태그와 다이제스트, 움직이는 이름과 고정된 이름, 패키지 라벨(SRE 8장), 밀폐 빌드와 옛 릴리스의 재빌드.
- 되돌리는 단위: 릴리스 = 빌드 + 설정 · 유일한 ID · 덧붙이기만 하는 장부(Twelve-Factor V), 설정을 묶는 네 방식(SRE 8장), 밖에 낸 라이브러리의 거둬들이기(npm · Cargo · Go).
- 장애 다섯: 같은 버전인데 내용이 다름 · 움직이는 태그로 배포 · 트렁크에서 초록이던 수정이 릴리스 브랜치에서 깨짐 · 마이너 판인데 쓰는 쪽이 깨짐 · 되돌렸는데 낫지 않음.
- 파일: 정리 글(430줄) · 질문 10 · 정답 10 · 단계 학습(절 10 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 06(CI/CD) 뒤. 폴더 번호는 25 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 17절 표의 23 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다). 번호 24 는 이 작업 트리에 아직 없다 — 건드리지 않았다.

### 이미 있어 뺀 것과 가리킨 글

- SemVer 세 자리의 뜻 · 범위 표기(`^` · `~`) · 해석기 · 락파일은 `language/19` 가 받는 쪽에서 다룬다 — 세 자리의 뜻은 다시 정의하지 않고 가리켰다. 이 글은 내는 쪽의 항(1 · 3 · 7 · 9 · 10 · 11항과 FAQ)만 썼다.
- 릴리스 브랜치에서 고치는 방향(트렁크에서 고치고 체리픽) · `git cherry` · 제품 성격으로 브랜치 방식을 고르기는 `engineering-practice/04` 의 3절 · 적용 1절 · 장애 3 — 가리켰다. 이 글은 자르는 점 · 다시 시험 · 옮길 것의 종류와 차례 · 지원 기간 · 닫기를 썼다.
- "한 번 빌드, 같은 방식으로 배포"와 환경마다 다시 빌드하는 장애는 `engineering-practice/06` 의 4절 · 장애 4, 재현 가능 빌드는 `07`, 이미지 다이제스트는 `08` — 가리켰다. 이 글은 한 번 만든 것에 이름이 붙는 방식(승격)만 썼다.
- 롤백이 되는 변경과 안 되는 변경 · 배포 전략은 `reliability/23`, 설정 변경의 안전은 `reliability/56`, 플래그는 `reliability/24`, 스키마는 `database/26`, HTTP API 의 폐기 절차와 호환의 분류는 `api-design/07`, 서명과 출처는 `security/25`, 릴리스 단계에서 설정을 붙이기 한 줄은 `software-design/48` — 가리켰다.
- 태그 객체와 참조의 구조는 `engineering-practice/03` — 가리켰다.
- 낱말 검색(SemVer · 유의적 버전 · changelog · 변경 기록 · 릴리스 노트 · Conventional Commits · CalVer · 릴리스 브랜치 · 체리픽 · 승격 · 릴리스 엔지니어링 · yank · retract): `cs/` 에서 걸린 글은 위의 것들이고, 변경 기록 · Conventional Commits · CalVer · 승격 · 거둬들이기를 다룬 글은 없었다. `languages/` 의 changelog 는 언어 판의 릴리스 노트를 가리키는 줄이고 `playground/` 에는 이 범위의 글이 없었다.

### 연 출처(원문을 받아 확인한 것 — 모두 2026-12-31)

- Semantic Versioning 2.0.0 — 저장소 `semver/semver` 의 태그 `v2.0.0` 의 `semver.md`. 명세 1 ~ 11항과 FAQ(0.y.z · 실수로 낸 비호환 · 폐기). 항 번호는 이 글의 차례다(웹 사이트 판은 11항을 하위 항으로 나눠 적는다). <https://semver.org/spec/v2.0.0.html>
- calver.org — 꼴의 표기(`YY.0M` · `YYYY.0M.0D`), Ubuntu · yt-dlp 의 예, "When to use CalVer?", "What about breaking changes?". <https://calver.org/>
- Keep a Changelog 1.1.0 — 정의 · Guiding Principles · Types of changes · Unreleased · "Commit log diffs" · "Ignoring Deprecations" · yanked releases. <https://keepachangelog.com/en/1.1.0/>
- Conventional Commits 1.0.0 — Summary 와 Specification(타입 · scope · `!` · `BREAKING CHANGE` 꼬리말 · 그 밖의 타입은 SemVer 에 효과 없음). <https://www.conventionalcommits.org/en/v1.0.0/>
- 『Site Reliability Engineering』 8장 "Release Engineering" — 머리말 · High Velocity · Hermetic Builds · Enforcement(변경 보고서) · Building(빌드 식별 플래그) · Branching · Testing · Packaging(MPM 라벨) · Configuration Management(네 방식). <https://sre.google/sre-book/release-engineering/>
- git v2.43.0 의 `Documentation/` — `git-tag.txt`(주석 · 가벼운 태그, "On Re-tagging") · `git-describe.txt`(설명 · 예 · `--dirty` · `--contains`) · `git-cherry-pick.txt`(`-x`) · `pull-fetch-param.txt`(2.20 부터 태그 갱신 거절) · `config/versionsort.txt` · `fetch-options.txt`(받기만 하고 글에는 쓰지 않았다).
- trunkbaseddevelopment.com "Branch for release" — Late creation of release branches · Branching from before HEAD · CD teams do not do release branches · Fix production bugs on Trunk · Release branch deletion. <https://trunkbaseddevelopment.com/branch-for-release/>
- Kubernetes 웹 사이트 저장소 `main` 의 `releases/patch-releases.md`(Support Period) · 커뮤니티 저장소의 `contributors/devel/sig-release/cherry-picks.md`(옮길 수 있는 종류 · 전부에 · 최신부터).
- OCI Distribution Specification v1.1.1 `spec.md` — Tag 의 정의 · `<reference>`. Docker 문서 저장소 `main` 의 "Building best practices" — "Pin base image versions".
- The Twelve-Factor App "V. Build, release, run". <https://12factor.net/build-release-run>
- npm "Unpublish Policy" · Cargo 책 `cargo yank` · Go Modules Reference 의 `retract` 절(저장소 `golang/website` 의 `_content/ref/mod.md`).
- Martin Fowler "DeploymentPipeline" — 받았으나 글에 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

- 돌렸다(Node.js 18.19.1) — 실험 1: 명세 11항을 옮긴 비교 함수로 열한 버전을 정렬하고 문자열 정렬과 견줌. 빌드 메타데이터 · 시험판의 견줌 넷. 정리 글에는 문자열 정렬의 줄을 줄여(`…`) 옮겼다.
- 돌렸다(git 2.43.0 · bash) — 실험 2: A `describe` 와 두 가지 태그 · B 태그에서 릴리스 브랜치를 만들어 `cherry-pick -x` · C 받은 뒤에 태그를 `-f` 로 다시 붙임(`fetch --tags` 거절 · 두 사본의 커밋이 다름) · D 태그의 버전 정렬과 `versionsort.suffix`. 두 번 돌려 출력이 같았다. 메시지는 `LC_ALL=C.UTF-8` 로 받았다.
- 돌렸다(Node.js 18.19.1 · git 2.43.0) — 실험 3: 빈 커밋으로 만든 저장소에서 마지막 태그 뒤의 커밋 메시지를 읽어 다음 버전과 변경 기록 초안을 냄(세 경우). 정리 글에는 (나)의 되풀이되는 줄을 빼고 옮겼다.
- 돌렸다(Python 3.12.3) — 실험 4: 폴더를 저장소로 쓴 모형(다이제스트 · 태그 · 다시 빌드와 승격 · 릴리스 장부 · 움직이는 태그). 두 번 돌려 출력이 같았다.
- 돌리지 않았다 — 컨테이너 레지스트리(Docker 금지) · npm · Cargo · Go 모듈의 발행과 거둬들이기 · 원격 저장소로의 push. 문서의 설명을 옮겼다. 단계 학습의 바꾼 질문 답(`2.0.0-rc.*` 의 차례 · `git describe --tags` 에서 가벼운 태그가 없을 때 · `fix` 에 `BREAKING CHANGE` 꼬리말)은 규칙에서 손으로 따졌다.
- 실험의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 돌린 PC 의 시계는 그 이튿날이었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` "관련 주제·근거"의 후속 — 한 줄: 나간 것에 이름을 붙이고 승격하고 되돌리는 단위는 `[25-release-management-and-versioning](../25-release-management-and-versioning/2-summary.md)`. 4절 "한 번 빌드" 줄 끝에도 넣을 수 있다.
- `cs/engineering-practice/04-branching-strategies/2-summary.md` 3절 "릴리스 브랜치 — 고치는 방향" 끝 — 자르는 점 · 다시 시험 · 지원 기간은 25.
- `cs/language/19-modules-and-dependency-resolution/2-summary.md` 2절 "semver" 끝 — 내는 쪽의 규칙(공개 API · 우선순위 · 거둬들이기)은 25.
- `cs/api-design/07-versioning-and-compatibility/2-summary.md` "관련 주제·근거" — 라이브러리와 산출물의 버전 · 변경 기록.
- `cs/reliability/23-deployment-strategies/2-summary.md` 5절 "롤백이 되는 변경과 안 되는 변경" 끝 — 되돌리는 대상(산출물과 설정의 묶음 · 릴리스 장부)은 25.
- `cs/engineering-practice/08-container-image-optimization/2-summary.md` "관련 주제·근거" — 태그와 다이제스트로 승격하기.
- `cs/engineering-practice/03-version-control-and-git-internals/2-summary.md` 태그 객체 줄 근처 — 릴리스 태그와 `git describe`.
- `cs/security/25-supply-chain-security/2-summary.md` "관련 주제·근거" — 나간 버전의 거둬들이기(yank · deprecate · retract).

### 확인하지 못한 것

- 저장소 제품(Docker Hub · Harbor · GHCR 등)에 태그를 다시 붙이지 못하게 하는 설정이 있는지는 열지 않았다. OCI 명세에서 그런 규칙을 찾지 못했다는 것은 낱말 검색으로 본 것이다 — 정리 글 5절에 `[?]` 로 적었다.
- SRE 책 8장은 구글 안쪽 도구(Rapid · MPM · Sisyphus)의 설명이다. 밖의 도구에 그대로 맞는지는 글이 따로 확인하지 않았다. 책의 발행 연도는 글에 적지 않았다.
- Humble · Farley 『Continuous Delivery』는 열지 못했다. 승격의 정의는 책의 인용이 아니라 이 글의 풀이다.
- 쿠버네티스 문서는 받은 날의 `main` 이다. 지원 기간(약 14개월)과 체리픽의 규칙은 바뀔 수 있다. Go 프로젝트의 백포트 규칙은 trunkbaseddevelopment.com 이 옮긴 것만 봤고 글에 쓰지 않았다.
- npm 정책 문서는 판 번호가 없는 문서다. 72시간을 넘긴 패키지의 조건도 바뀔 수 있다.
- GitHub Releases 의 기능(고칠 수 없는 릴리스 등) · 서명된 태그의 검증 · 릴리스 자동화 도구(semantic-release · release-please 등)는 열지 않아 쓰지 않았다.
- 장애 3 의 흐름(체리픽 뒤 릴리스 브랜치에서 깨짐)은 재현하지 않았다. `TypeError: … is not a function` 은 없는 함수를 부를 때의 메시지만 Node.js 로 확인했다.
- roadmap.sh 와 분석 문서의 근거(CS2023 SE-Tools)는 다시 열지 않았다.

### 출처 대조

정리 글의 앞 여섯 절에 있는 목록과 표의 줄 125개를 훑어, 사실을 말하는 것은 원문을 새로 받아(SemVer · calver.org · Keep a Changelog · Conventional Commits · SRE 책 8장 · git 2.43.0 문서 다섯 · trunkbaseddevelopment.com · Kubernetes 문서 둘 · OCI 배포 명세 · Docker 문서 · Twelve-Factor V · npm · Cargo · Go) 견주고, 실험 넷을 다시 돌려 출력이 같음을 봤다. `git describe --dirty` 와 `--contains` 도 돌려 출력을 글에 넣었다.

고친 것: ① 거둬들이기 세 가지를 모두 "새로 받지 못하게 하기"로 묶은 것 — npm 의 `deprecate` 는 경고만 하고 `retract` 된 버전도 받을 수 있다(핵심 문장 · 장애 4 · 정답 10 · 단계 학습도) ② npm 에서 72시간 뒤에도 조건을 채우면 내릴 수 있다는 것이 빠진 것 ③ 먼저 거둬들이면 빌드가 선다는 말을 후보에서 빼는 저장소로 좁힘 ④ 문자열 정렬이 옛 판을 "고른다"는 단정 — 글의 목록에서도 `2.0.0` 은 맞게 뽑힌다 ⑤ Conventional Commits 의 그 밖의 타입에 붙는 조건(호환을 깬다는 표시가 없을 때) ⑥ 달력 버전이 지원의 끝을 말한다는 것의 조건 ⑦ 소스에서 다시 빌드한 브랜치의 예로 맞지 않는 `NoSuchMethodError` ⑧ 글의 차례와 어긋난 실험 번호(1 · 2) ⑨ 질문 7 에 초안을 만드는 규칙이 없어 혼자 풀리지 않던 것 ⑩ "큰 프로젝트"의 범위 · `versionsort.suffix` 의 결과 · 이름표가 빠른 까닭의 말투. Twelve-Factor V 의 릴리스 정의는 `software-design/48` 의 1절에도 있어 가리키는 링크를 더했다.

남은 약한 곳: 저장소 넷(컨테이너 · npm · Cargo · Go)의 동작은 문서에만 기대고, 승격과 되돌리기의 실험은 모형이다. 이름 고르기(SemVer · CalVer · 빌드 식별자)와 적용 1절의 차례는 출처가 아니라 글의 정리다.

## 26-platform-engineering-and-golden-paths — 플랫폼 엔지니어링과 표준 경로

### 범위

- 요청표의 줄과 셀프서비스: 분야별 운영 팀 · 백로그 결합(Bottcher) · 다른 팀을 기다린 작업이 10 ~ 12배 느렸다는 조사 · Team Topologies 의 세 상호작용 방식.
- 플랫폼의 정의와 두께: 전부 중앙 · 전부 팀 · 플랫폼의 견줌, 자율의 "끌림", CNCF 백서와 Bottcher · Team Topologies 의 정의, 플랫폼 팀이 하지 않는 일, 가장 얇은 쓸 만한 플랫폼(위키 한 쪽), 이름만 바꾼 플랫폼.
- 표준 경로: Spotify 의 정의(의견이 들어 있고 지원받는 길)와 유래(소문 주도 개발), 벗어날 수 있음과 그 비용(포장도로), 길 하나의 내용물, SRE 책 32장의 프레임워크, "선택할 수 있고 조립할 수 있다"와 "황금 우리".
- 길을 주는 두 꼴: 복사하는 템플릿(Backstage 소프트웨어 템플릿)과 참조하는 기본값(프레임워크), 소프트웨어 카탈로그, 황금 상태(검사 목록).
- 플랫폼을 제품으로: 성질과 플랫폼 팀의 일(CNCF 백서), 의무로 채택시키기의 결과, 독점과 경쟁(Bottcher), 성숙도 모델의 채택 네 단계, 처음 만들 것, DORA 의 함정 다섯.
- 재는 것: 네 갈래(만족 · 효율 · 전달 · 채택), DORA 2024 요약의 맞바꿈(안정성 · 처리량), J 곡선, 2025년의 채택 수치.
- 장애 다섯: 요청표를 처리하는 팀이 됨 · 만들었는데 쓰지 않음 · 표준을 바꿨는데 따라오지 않음 · 기본값의 새 판이 한꺼번에 깸 · 길이 하나뿐이라 몰래 나감.
- 파일: 정리 글(377줄) · 질문 10 · 정답 10 · 단계 학습(절 8 · 새 질문 1 · 통합 2) · `metadata.md`.
- 읽는 자리: 16(운영 표준) 뒤. 폴더 번호는 26 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 17절 표의 25 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다).

### 이미 있어 뺀 것과 가리킨 글

- "검사보다 기본값"의 그림과 골든 패스의 한 줄 정의, 로그 스키마 · 지표 규칙 같은 표준의 내용은 `engineering-practice/16` 의 4절과 적용 — 다시 쓰지 않고 가리켰다. 이 글은 그 기본값을 누가 어떤 꼴로 주는가를 썼다. 16 은 "골든 패스"로, 이 글은 "표준 경로"로 적고 첫 자리에서 둘이 같은 말임을 밝혔다.
- 인지 부하의 정의는 `software-design/01`, 좁은 인터페이스와 깊은 속은 `software-design/03` — 가리켰다.
- Team Topologies 의 네 팀 유형과 콘웨이의 법칙은 `engineering/agile-and-squad` 가 한 줄로 소개한다 — 팀 유형을 다시 풀지 않고 플랫폼 팀의 정의와 상호작용 방식 셋만 썼다. 그 글의 "스트림 정렬 팀"이라는 옮김을 따랐다.
- 데이터 쪽의 셀프서비스 플랫폼은 `data-engineering/15` 의 원칙 셋째와 장애 4 — 가리켰다.
- 이용률과 기다리는 시간의 관계(M/M/1)는 `math/10` · `reliability/21` — 공식을 쓰지 않고 실험으로만 보이고 가리켰다.
- 파이프라인은 `06`, 코드형 인프라는 `22`, 네 지표는 `09`, 만들지 사 올지는 `13`, 내는 쪽의 버전 규칙은 `25`, 운영 준비도 점검(PRR)은 `reliability/44`, 일부에 먼저 내기는 `reliability/23`, 설정의 층은 `software-design/48` — 가리켰다.
- 낱말 검색(플랫폼 엔지니어링 · golden path · paved road · 내부 개발자 플랫폼 · Team Topologies · Backstage · 플랫폼 팀 · 인지 부하 · 표준 경로 · thinnest viable): `cs/` 에서 걸린 글은 위의 것들이고, 플랫폼을 제품으로 보기 · 복사와 참조 · 카탈로그 · 채택 단계를 다룬 글은 없었다. `languages/` · `history/` 에서 걸린 것은 "웹 플랫폼" 같은 다른 뜻이었고 `playground/` 에는 이 범위의 글이 없었다.

### 연 출처(원문을 받아 확인한 것 — 모두 2026-12-31)

- CNCF TAG App Delivery "CNCF Platforms White Paper"(PDF 이름으로 본 판은 v1.0) — Why platforms · What is a platform · Platform maturity · Attributes of platforms(일곱) · Attributes of platform teams · Challenges · Enabling platform teams · How to measure · Capabilities. <https://tag-app-delivery.cncf.io/whitepapers/platforms/>
- CNCF TAG App Delivery "Platform Engineering Maturity Model" — What is platform engineering · How to use this model · 표 · Adoption 의 네 단계. 나머지 네 측면(Investment · Interfaces · Operations · Measurement)은 표와 일부 단계만 읽고 글에 쓰지 않았다. <https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/>
- Evan Bottcher "What I Talk About When I Talk About Platforms"(martinfowler.com, 2018-03-05) — 전문. <https://martinfowler.com/articles/talk-about-platforms.html>
- Gary Niemen "How We Use Golden Paths to Solve Fragmentation in Our Software Ecosystem"(Spotify Engineering, 2020-08-17) — 전문. <https://engineering.atspotify.com/2020/08/how-we-use-golden-paths-to-solve-fragmentation-in-our-software-ecosystem>
- Team Topologies "Key Concepts"(네 팀 유형 · 세 상호작용 방식의 한 줄 정의) · "What is a Thinnest Viable Platform (TVP)?"(저자들의 대담을 옮긴 글 — 위키 한 쪽). <https://teamtopologies.com/key-concepts>
- 『Site Reliability Engineering』 32장 "The Evolving SRE Engagement Model" — "Evolving Services Development: Frameworks and SRE Platform" 절(Lessons Learned · Toward a Structural Solution · New Service and Management Benefits). <https://sre.google/sre-book/evolving-sre-engagement-model/>
- DORA "Capabilities: Platform engineering"(마지막 고침 2026-01-12) — 전문. 2024 · 2025 보고서의 소개 쪽(2024 쪽의 핵심 결과 요약만 썼다). <https://dora.dev/capabilities/platform-engineering/>
- Google Cloud 블로그 "Light the way ahead: Platform Engineering, Golden Paths, and the power of self-service"(2023-09-12) — What is a Golden Path · Golden Path Principles. <https://cloud.google.com/blog/products/application-development/golden-paths-for-engineering-execution-consistency>
- Backstage 문서 — "Software Templates" 소개 · "Writing Templates"(머리 부분) · "Software Catalog" 소개 · "Descriptor Format"(Kind: Component 의 필수 칸). 받은 날의 최신 릴리스는 `v1.58.0`(2026-12-15 — GitHub API 로 확인). <https://backstage.io/docs/features/software-templates/>
- Thoughtworks Technology Radar "Platform engineering product teams" — 2017-03 ~ 2021-10 의 다섯 글. <https://www.thoughtworks.com/radar/techniques/platform-engineering-product-teams>

### 돌린 실험과 돌리지 못한 것

- 돌렸다(Node.js 18.19.1) — 실험 1: 요청표의 줄 모형. 씨앗을 고정한 난수로 요청 20만 건씩, 제품 팀 2 ~ 9 와 담당자 1 ~ 3명 · 제품 팀 18 과 담당자 2명. 두 번 돌려 출력이 같았고, 씨앗을 셋 더 바꿔 제품 팀 9 줄의 평균이 2.4 ~ 2.7일인 것을 봤다. 요청의 빈도와 처리 시간은 모형에 넣은 가정이다.
- 돌렸다(Node.js 18.19.1) — 실험 2: 임시 폴더에 기본값 파일과 서비스 여섯의 설정 · 카탈로그 파일을 만들고 "길 위에 있는가" 검사를 세 번 돌린 모형. 두 번 돌려 출력이 같았다.
- 돌리지 않았다 — Backstage(템플릿 실행 · 카탈로그 등록). 문서의 설명을 옮겼다. 적용 2절의 YAML 은 꼴의 예시이고 주석(annotation) 두 줄은 이 글이 지은 이름이다.
- 단계 학습의 바꾼 질문 답 셋(제품 팀 5 의 바쁜 비율 0.50 · 팀 27 과 담당자 3명의 0.90 · 기본값 `1.2.0` 뒤의 타임아웃)은 실험의 규칙에서 손으로 따졌다.
- 실험의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 돌린 PC 의 시계는 그 이튿날이었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/engineering-practice/16-operational-standards/2-summary.md` 4절 "표준을 어떻게 지키게 하나 — 검사보다 기본값"의 골든 패스 풀이 줄 끝 — 한 줄: 그 기본값을 누가 어떤 꼴로 주고 어떻게 재는가는 `[26-platform-engineering-and-golden-paths](../26-platform-engineering-and-golden-paths/2-summary.md)`. "관련 주제·근거"의 후속에도.
- `cs/engineering/agile-and-squad/2-summary.md` 의 Team Topologies 를 소개하는 줄 끝 — 플랫폼 팀이 무엇을 내고 어떻게 채택되는가는 26.
- `cs/engineering-practice/13-build-vs-buy-and-adoption/2-summary.md` "관련 주제·근거" — 내부 플랫폼의 능력을 만들지 사 올지.
- `cs/engineering-practice/09-dora-metrics/2-summary.md` "관련 주제·근거" — 플랫폼의 성과를 재는 데 네 지표를 쓰는 자리.
- `cs/engineering-practice/22-infrastructure-as-code-and-gitops/2-summary.md` "관련 주제·근거" — 인프라 선언을 표준 경로의 템플릿으로 주기.
- `cs/data-engineering/15-data-mesh-and-data-products/2-summary.md` 셋째 원칙(셀프서비스 플랫폼) 줄 끝 — 플랫폼을 제품으로 보기와 얇게 시작하기.
- `cs/software-design/01-complexity/2-summary.md` 인지 부하 풀이 줄 근처 — 팀 단위의 인지 부하와 플랫폼.

### 확인하지 못한 것

- 분석 문서가 "검색 요약으로만 확인"이라고 적은 DORA 2025 의 수치(조직의 90% 채택)는 DORA 의 역량 글(dora.dev)에서 글자로 확인했다 — 90% 와 함께 전담 팀 76% 도 그 글의 수치다. **보고서 PDF 의 본문은 열지 않았다.** 표본과 물음의 글귀는 모른다. 2024년 보고서도 소개 쪽의 요약만 봤다(안정성 · 처리량이 얼마나 내려가는지의 수치는 쓰지 않았다).
- Netflix 기술 블로그의 "Full Cycle Developers at Netflix"는 요청이 403 으로 막혀 받지 못했다. "포장도로"의 설명은 Bottcher 의 글이 옮긴 한 문장에 기댄다.
- 『Team Topologies』 책은 열지 못했다. 팀 유형과 상호작용 방식은 웹 사이트의 한 줄 정의만 썼다. "플랫폼 팀과 쓰는 팀 사이의 기본 방식이 X-as-a-Service 다"는 책의 주장으로 알려져 있으나 확인하지 못해 "셀프서비스로 쓰는 것은 둘째에 해당한다"로만 적었다.
- Bottcher 의 글이 옮긴 "10 ~ 12배"는 그 글의 동료들이 한 조사라고만 적혀 있고 조사 자체는 공개된 것을 찾지 않았다.
- Backstage 의 템플릿이 만든 뒤의 저장소를 따라 고치지 않는다는 것은 문서에서 "그런 설명을 찾지 못했다"이다(읽은 범위는 소개 글과 "Writing Templates" — 정리 글 4절에 `[?]`). 저장소마다 PR 을 자동으로 여는 도구도 확인하지 않았다(장애 3 에 `[?]`).
- CNCF 백서와 성숙도 모델은 판 번호가 쪽에 글자로 적혀 있지 않다. v1.0 은 백서의 PDF 파일 이름에서 읽었다. 성숙도 모델의 판은 적지 않았다.
- "복사와 참조"라는 가름과 적용 1절의 차례 · 적용 3절의 물음 표는 출처의 낱말이 아니라 이 글의 정리다(SRE 책 32장의 "개선을 자동으로 얻는다"와 Spotify 의 "자동으로 올려 줄 수 있다"에 기댄다).
- 실험은 둘 다 모형이다. 실제 조직의 요청 흐름이나 실제 도구의 동작을 잰 것이 아니다.
- roadmap.sh 와 분석 문서의 근거는 다시 열지 않았다.

### 출처 대조 — 26

정리 글의 앞 여섯 절에 있는 설명 줄 약 90개를 훑어, 사실을 말하는 것은 원문을 새로 받아(CNCF 백서 · 성숙도 모델 · Bottcher · Spotify · Team Topologies 두 쪽 · SRE 책 32장 · DORA 역량 글과 2024 소개 쪽 · Google Cloud 블로그 · Backstage 문서 넷 · Thoughtworks 기술 레이더) 맞춰 봤다. 실험 둘은 다시 돌려 출력이 글과 글자까지 같았고, 대기열 모형은 씨앗 여덟을 더 바꿔 제품 팀 9 의 평균이 2.37 ~ 2.58일인 것을 봤다. 질문 10 · 정답 10 · 단계 학습의 답 셋도 정리 글과 맞춰 봤다.

고친 것: ① 셀프서비스를 "맨 먼저 드는 · 첫째 성질"이라 한 것 — 원문은 "규정하는 핵심 성질"이고 차례를 매기지 않는다 ② "표준 경로"라는 말이 Spotify 에서 나왔다는 단정 — 원문은 사내에서 쓰게 된 과정만 적는다 ③ 담당자 2명 · 제품 팀 18 이 "같은 자리로 돌아온다"는 것 — 바쁜 비율은 0.90 으로 같지만 걸린 시간은 10.7배가 아니라 5.6배다 ④ 걸리는 시간이 기다리는 시간의 합이라는 말(처리 시간이 빠져 있었다) ⑤ 기술 레이더의 끝 날짜(2021-04 → 2021-10 — 이름만 바꾸기의 경고는 10월 글에 있다) ⑥ DORA 의 전달 지표는 재작업률까지 다섯 · "핵심 흐름을 해낸 비율"은 원문에 없는 말 · J 곡선은 "그럴 때가 많다" ⑦ "참조는 다음 빌드에 따라온다"와 "락파일로 고정한다"가 부딪치던 것에 조건을 붙임 ⑧ PRR 의 옮김을 `reliability/44` 의 "운영 준비도 점검"에 맞춤(이미 출시된 서비스에도 하므로 "출시 검토"는 맞지 않다) ⑨ `legacy-mail` 의 벗어남 다섯을 질문과 표의 설명으로는 셀 수 없던 것 ⑩ 질문 9 에서 40개 가운데 17개의 사정이 비어 있어 답과 어긋나던 것 ⑪ "의존이 거의 사라졌다"(원문은 대부분) · "명령으로는 채택되지 않는다"는 단정.

남은 약한 곳: DORA 의 수치는 보고서 본문이 아니라 dora.dev 의 글에 기대고, "포장도로"는 Netflix 의 원문이 아니라 Bottcher 가 옮긴 말이다. 복사와 참조의 가름과 적용의 차례는 출처가 아니라 글의 정리이고, 실험 둘은 모형이다.
