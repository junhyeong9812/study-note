# cs/engineering-practice — 학습 글 검증 기록

- 무엇을: `cs/engineering-practice/` 의 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다.
- 어떻게: 사실은 글이 단 1차 출처의 원문을 직접 받아 글자 그대로 대조했고, git 동작은 일회용 저장소(git 2.43.0)에서 다시 돌렸다. JDK 21 · Docker 가 필요한 실험은 다시 돌리지 못해 출력과 풀이를 읽어서 대조했다.
- 받아 둔 출처 원문은 저장소에 싣지 않았다. 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름은 바꾸지 않았다.

## 묶음 01 (01 ~ 05) — 2026-12-23

이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다.

### 01-lifecycle-and-agile

본 것: `2-summary.md` 288줄 · `1-question.md` 19줄 · `3-answer.md` 78줄(385줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:154 | 질문정답 | "반복된 문제가 거의 그대로다(약 17.5)" → "(17.65 — NONE은 20.21)" | 같은 글의 실험 출력(시나리오 A, RITUAL 17.65 · NONE 20.21)과 정답 5("17.65 vs NONE 20.21"). 관찰 줄의 수만 출력과 달랐다 | 고침 |
| 2-summary.md:184 | 사실 | "McConnell은 이 중간 지점을 따로 설명한다" — 어느 책 · 어느 대목인지 글에 없다 | 출처를 찾아 열지 못했다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- 스크럼 가이드 2020(https://scrumguides.org/scrum-guide.html): 회고의 목적 "to plan ways to increase quality and effectiveness" · "They may even be added to the Sprint Backlog for the next Sprint" · 타임박스(8 · 4 · 3시간, 데일리 15분, 스프린트 "one month or less") · "emergent, ordered list" · "No changes are made that would endanger the Sprint Goal" · "Scope may be clarified and renegotiated with the Product Owner" · DoD 의 정의 · "no sub-teams or hierarchies" · velocity · story point 낱말 없음 · "burn-downs, burn-ups, or cumulative flows".
- 개정 안내(https://scrumguides.org/revisions.html): 세 질문 삭제 · "One Team, Focused on One Product".
- 애자일 원칙(https://agilemanifesto.org/principles.html): 3번 · 10번 · 12번의 원문.
- Royce 1970(글이 단 보관 사본): "I believe in this concept, but the implementation described above is risky and invites failure." · "STEP 3: DO IT TWICE" · "waterfall" 0번.
- SWEBOK v4 장 번호(IEEE CS 페이지의 장별 웨비나 목록): 10장 Software Engineering Process.
- 실험 출력과 관찰의 나머지 수(REAL 4.37 · 반복 1 · 3 · 6 의 대소 · 시나리오 B 865.7)와 정답 5 는 서로 맞는다. JDK 21 이 없어 다시 돌리지는 못했다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 02-requirements-engineering

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 74줄(387줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:135 | 이해 | "아래 4절 표 기준으로는 비기능 요구다" → "위 4절 표 기준으로는" | 이 문장은 `### 실험` 절에 있고, 가리키는 `### 4. 기능 요구와 비기능 요구` 는 그 앞에 있다 | 고침 |
| 2-summary.md:293 | 낡음 | 근거 줄 끝에 "2026-12 기준 JUnit 사용자 안내서의 현재 판은 6.1.3이다. "Tagging and Filtering" 절과 `org.junit.jupiter.api.Tag`는 그 판에도 그대로 있다" 를 덧붙임 | https://docs.junit.org/current/writing-tests/tagging-and-filtering.html — 머리 "JUnit User Guide 6.1.3" · "Test classes and methods can be tagged via the @Tag annotation." · 예의 `import org.junit.jupiter.api.Tag;`. 본문의 `@Tag` 예와 절의 제목 "(JUnit 5)" 는 그대로 두었다(JUnit 5 에서도 맞다) | 고침 |
| 2-summary.md:14 ~ 15 · 40 ~ 42 · 55 ~ 56 · 61 · 97 ~ 98 | 사실 | ISO/IEC/IEEE 29148:2018 의 정의 번호(3.1.19 ~ 3.1.28)와 5.2.5 의 아홉 특성 | 표준 본문은 유료라 열지 못했고, 글이 단 견본 PDF 도 이번에는 받지 않았다. 글이 이미 `[?]` 로 둔 자리(준수 · 5.2.7 의 범주 · SWEBOK 의 절 이름)는 그대로 두었다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- arXiv 2403.17479 표 3(https://arxiv.org/html/2403.17479): S1 Subjective language(User friendly) · S2 Ambiguous adverb/adjective(Almost) · S3 Non-verifiable terms(Sufficient, as far as possible — "This work, [16]") · S4 Superlatives(Highest) · S5 Comparative(More exact) · S6 Negative statement(Must not) · S7 Vague pronouns · S8 Uncertain Verbs(May, can — "This work") · S9 Polysemy("This work"). 글의 목록과 "저자들이 새로 더한 다의어 · 불확실한 동사" 가 맞다.
- SWEBOK v4 1장 Software Requirements(장별 웨비나 목록).
- 실험 출력의 수: v2 의 테스트 7개 = 1 + 3 + 1 + 1 + 0 + 고아 1 · 요구 커버 4/5 · v1 의 1/3. 관찰 · 정답 4 · 정답 7 의 집합식과 맞는다. JDK 21 이 없어 다시 돌리지는 못했다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 03-version-control-and-git-internals

본 것: `2-summary.md` 409줄 · `1-question.md` 18줄 · `3-answer.md` 91줄(518줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:340 | 사실 | "동료 쪽 `git status`가 `[ahead 1, behind 1]`" → "동료 쪽 `git status -sb`가 `[ahead 1, behind 1]`(옵션 없는 `git status`는 같은 상태를 "have diverged"로 적는다)" | 일회용 bare 원격 + 클론 둘로 다시 돌림(git 2.43.0): `git status` 는 "Your branch and 'origin/main' have diverged, and have 1 and 1 different commits each, respectively." · `git status -sb` 는 "## main...origin/main [ahead 1, behind 1]" | 고침 |
| 2-summary.md:375 | 질문정답 | 장애 4 의 대처 끝에 "커밋한 적 없는 작업 트리 변경은 참조가 가리킨 적이 없어 reflog에 없다. `reset --hard`로 날리면 이 방법으로는 되살리지 못한다." 를 덧붙임 | 질문 6("reflog로 복구할 수 있는 것과 없는 것")의 정답은 "커밋한 적 없는 작업 트리 변경"을 드는데 정리 글에 그 말이 없었다. 다시 돌려 확인: 커밋하지 않은 수정 뒤 `git reset --hard origin/main` → reflog 에는 `reset: moving to origin/main` 과 앞선 커밋만 있고 수정은 사라졌다. 문장은 reflog 로 되살리는 길에 한정했다(스테이징한 블롭을 `git fsck` 로 찾는 길은 말하지 않았다) | 고침 |
| 2-summary.md:269 | 이해 | "바이트 수는 **문자 수가 아니라 바이트 수**다" → "헤더에 넣는 크기는 **문자 수가 아니라 바이트 수**다" | 주어와 서술어가 같은 말이라 뜻이 서지 않았다. 바로 위 코드의 `"blob " + content.length + "\0"` 을 가리킨다 | 고침 |
| 2-summary.md:402 | 사실 | "SWEBOK v4 Software Configuration Management KA(장 번호 `[?]`)" → "SWEBOK v4 8장 Software Configuration Management(장 번호는 IEEE CS 페이지의 장별 웨비나 목록으로 확인)" | https://www.computer.org/education/bodies-of-knowledge/software-engineering — "Chapter 8: Software Configuration Management, Slides of Chapter 8" | 고침 |
| 2-summary.md:86 | 낡음 | "SHA-256 저장소와 SHA-1 저장소는 아직 서로 호환되지 않는다" · 기본 `sha1` — 그대로 둠 | 지금의 git-init 문서(https://git-scm.com/docs/git-init): "sha1 is the default. Note: At present, there is no interoperability between SHA-256 repositories and SHA-1 repositories." | 문제 없음 |

대조해 맞은 것(고치지 않음):
- 다시 돌린 것(git 2.43.0): 블롭 `ce0136…` · `cc628c…` · 트리 `dfe677…` · `f17b8d…` · 루트 트리 `f0dd3b` · `d70b48`(그림과 실험 출력의 해시가 날짜와 무관한 것은 모두 같다) · 객체 5 → 9 · SHA-256 블롭 `2cf8d83d…` · `checkout --ours` 해결 뒤 첫 부모 diff 0줄 · 다시 병합하면 "Already up to date." · `git log -S` 는 수정 커밋만, `-m -S` 는 병합 커밋도 · `--remerge-diff` 가 버린 줄을 `-` 로 보임.
- 설치본 문서와 릴리스 노트(2.43): 2.34.0 "The `ort` strategy is used instead of `recursive` as the default merge strategy." · 2.13.0 충돌 탐지 SHA-1 기본 · git-merge-tree 의 "modify/delete, mode conflict, binary file changed on both sides, file/directory conflicts, various rename conflict permutations" · `core.logAllRefUpdates`.
- 지금의 merge-strategies 문서(https://git-scm.com/docs/merge-strategies): "recursive: This is now a synonym for ort. It was an alternative implementation until v2.49.0, but was redirected to mean ort in v2.50.0. … default … from Git v0.99.9k until v2.33.0." · 공통 조상이 여럿일 때 "creates a merged tree of the common ancestors".
- SWE@G 16장(https://abseil.io/resources/swe-book/html/ch16.html): "one repository (and one branch) actually defined to be the ultimate source of truth" · 지은이 Titus Winters.
- 다시 돌리지 않고 읽어서 대조한 것: force push 실험의 출력(커밋 날짜 고정이라 해시를 재현할 수 없다) · Java `MessageDigest` 실험(값은 `sha1sum` · `sha256sum` 으로 같음을 확인).

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 04-branching-strategies

본 것: `2-summary.md` 303줄 · `1-question.md` 18줄 · `3-answer.md` 77줄(398줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:61 | 질문정답 | "5. 추상을 지운다(필요 없으면)." — 조건을 지웠다가 되돌려 처음 글 그대로 둠 | 출처의 "Ideal steps" 는 조건 없이 "Remove the abstraction" 이지만, 같은 쪽의 뒤 문단이 "As it happens you could leave the abstraction in place, if your unit tests are able to benefit because of the possibility of another seam that can be mocked." 라고 적는다(https://trunkbaseddevelopment.com/branch-by-abstraction/). 조건이 맞는 한정어이고 정리 글의 "⑤ 추상 제거" 와도 부딪치지 않는다 | 문제 없음 |

대조해 맞은 것(고치지 않음):
- trunkbaseddevelopment.com: 한 줄 정의("a single branch called 'trunk' … resist any pressure to create other long-lived development branches by employing documented techniques") · 짧은 기능 브랜치("should only last a couple of days. Any longer than two days, and there is a risk …" · "one (or two if pair-programming)") · Branch by Abstraction 의 다섯 단계 · Branch for release("reproduce the bug on the trunk, fix it there with a test … then cherry-pick that to the release branch" · "Release branches are not merged back into trunk").
- DORA(https://dora.dev/capabilities/trunk-based-development/): "three or fewer active branches" · "at least once a day" · "Don't have code freezes and don't have integration phases" · 함정 셋 · 측정 항목 넷 · 2016 · 2017 자료.
- Driessen(https://nvie.com/posts/a-successful-git-branching-model/): "January 5, 2010" · "Note of reflection · March 5, 2020" 과 그 본문.
- SWE@G 16장: "trunk-based development, rely heavily on testing and CI, keep the build green, and disable incomplete/untested features at runtime" · "predictive relationship" · "release branches are generally benign" · "release branches are practically nonexistent".
- Hodgson(https://martinfowler.com/articles/feature-toggles.html): "09 October 2017" · "Savvy teams view their Feature Toggles as inventory which comes with a carrying cost" · "time bombs" · 네 분류의 수명과 동적성 · "rolling out a new release with a toggle configuration change is usually perfectly acceptable".
- Fowler(https://martinfowler.com/articles/branching-patterns.html): "28 May 2020" · "Semantic Conflict".
- 시뮬레이션 표와 관찰의 셈: 802/151 = 5.3 · 854/94 = 9.1 · 151/23 = 6.6 · 529/12 = 44.1 · 802/3 = 267.3 · 864/3 = 288.0. 시드 3 ~ 5 의 값은 글에 없어 범위만 보았다. 시뮬레이션은 다시 돌리지 않았다(스크립트 전문이 글에 없다).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 05-code-review

본 것: `2-summary.md` 276줄 · `1-question.md` 18줄 · `3-answer.md` 66줄(360줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:19 ↔ 2-summary.md `### 2. 승인 기준` | 구조 | 정답 3 은 eng-practices "Speed of Code Reviews" 의 "느린 리뷰가 질 낮은 코드의 승인 압력과 리팩터링 회피를 낳는다" 를 끌어 쓰는데 정리 글의 2절에는 그 대목이 없다. 2절에 한 줄을 보태면 질문 3 의 뒷부분을 정리 글만으로 풀 수 있다 | 원문에는 있다: "When reviews are slow, there is increased pressure to allow developers to submit CLs that are not as good as they could be. Slow reviews also discourage code cleanups, refactorings" (https://google.github.io/eng-practices/review/reviewer/speed.html). 정답의 줄기(코드 건강을 분명히 개선하면 승인)는 정리 글에 있어 고치지 않고 남긴다 | 제안 |

대조해 맞은 것(고치지 않음):
- eng-practices: "favor approving a CL once it is in a state where it definitely improves the overall code health" · "there is no such thing as "perfect" code—there is only better code" · "100 lines is usually a reasonable size for a CL, and 1000 lines is usually too large" · "One business day is the maximum time it should take to respond" · "LGTM With Comments" · 리팩터링 분리와 "Small cleanups … can be included" · "What to look for" 의 열두 항목.
- SWE@G 9장(https://abseil.io/resources/swe-book/html/ch09.html): 지은이 · "checking for code correctness is not the primary benefit Google accrues from the process of code review" · "about 200 lines of code" · "About 35% of the changes at Google are to a single file" · 하루 안 첫 피드백 · "most reviews have one person assuming all three roles" · "Automate Where Possible" 와 presubmit.
- Sadowski 외 2018(글이 단 PDF): 인터뷰 12 · 설문 44 · 900만 변경 · "fewer than 25% of changes have more than one reviewer" · "median reviewer count of 1" · "over 35% … modify only a single file and about 90% modify fewer than 10 files" · "median number of lines modified is 24" · 첫 피드백 "under an hour for small changes and about 5 hours for very large changes" · "under 4 hours" · "12.5 comments per change for changes of about 1250 lines" · 기대 주제 넷 · "Defect finding is welcomed but not the only focus."
- Bacchelli · Bird 2013(초록): "code and change understanding is the key aspect of code reviewing … most of which are not met by current tools".
- Cohen, Cisco 사례 연구(글이 단 PDF): 10개월 · 2500건 · 320만 줄 · 50명 · "LOC under review should be under 200, not to exceed 400" · "less than 300 LOC/hour … Rates under 500 are still good" · "less than 60 minutes, not to exceed 90" · "between 100 and 300 lines of code at a time and spend 30-60 minutes" · "faster than 450 lines/hour the defect density is below average in 87% of the cases" · 작성자 준비. 70 ~ 90% 수치는 이 PDF 에 없다(글의 `[?]` 가 맞다).
- GitHub 문서(code owners): 위치 "`.github/`, root, or `docs/`" · "the last matching pattern takes the most precedence" · "an approval from any of the owners is sufficient".
- git-range-diff 문서(https://git-scm.com/docs/git-range-diff): `--creation-factor` "Defaults to 60. Try a larger value if git range-diff erroneously considers a large change a total rewrite".
- 실험 출력의 셈: 31 + 31 = 62줄 · 동작 커밋 2줄 · `pr-size.js` 출력과 관찰 · 정답 5 가 서로 맞는다. 실험은 다시 돌리지 않았다(저장소를 만드는 스크립트가 글에 없다).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합계와 검사

- 고침: 사실 2 · 질문정답 2 · 낡음 1 · 이해 2 · 문장 0. 제안 1 · 확인하지 못함 2.
- 질문의 글(`1-question.md`)은 고치지 않았다.
- 제목 줄의 diff 0 · 질문 수(10 · 9 · 9 · 9 · 9)와 정답 수가 앞과 같음 · 파일 목록 같음.
- 검사: 검사기 테스트 335 OK · 동기화 스크립트 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 생성 문서 일치.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 출처의 원문을 따옴표로 옮긴 곳이 많고 거의 맞다. 어긋남은 바깥 사실보다 글 안쪽에서 나왔다 — 실험 출력 아래 관찰 줄의 수 · "아래/위 N절" 가리킴말 · 정답에만 있는 항목(조건은 출처의 뒤 문단까지 읽고 판단한다) · 명령의 출력 꼴(어느 옵션에서 그 꼴이 나오나).
- git 을 다루는 주제는 일회용 저장소에서 다시 돌릴 수 있다(git 2.43.0). 메시지를 대조할 때는 `LC_ALL=C` 로 돌려야 글의 영어 출력과 맞춰 볼 수 있다. JDK 21 실험은 값만 다른 도구(`sha1sum` 따위)로 대조한다.
- SWEBOK v4 의 장 번호는 IEEE CS 페이지의 장별 웨비나 목록으로 확인된다 — `[?]` 로 남은 장 번호가 뒤 주제에 있으면 같은 길로 푼다.
