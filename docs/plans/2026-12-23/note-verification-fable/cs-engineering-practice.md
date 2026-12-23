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

## 묶음 02 (06 ~ 10) — 2026-12-23

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 다시 돌린 것은 make 의 시각 판정(GNU Make 4.3)과 rebase · `merge --squash` 의 날짜(git 2.43.0)다. JDK 21 · Maven · Docker 가 필요한 실험은 출력과 풀이의 셈을 읽어서 대조했고, 07 의 고침이 기대는 Maven 실험 둘만 뒤의 출처 대조에서 다시 돌렸다(07 절).

### 06-ci-cd-pipelines

본 것: `2-summary.md` 359줄 · `1-question.md` 18줄 · `3-answer.md` 69줄(446줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:307 | 사실 | "회사 보도자료(2012-08-02)는 세전 실현 손실 약 4.4억 달러" | 보도자료 원문을 찾아 열지 못했다. 같은 줄의 SEC 명령서 대목은 아래처럼 맞았다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- SWE@G 23장(https://abseil.io/resources/swe-book/html/ch23.html): 지은이 Rachel Tannenbaum · "integrate their work frequently [...] Each integration is verified by an automated build (including test)" · "only fast, reliable ones" 와 "accept some number of rollbacks" · "We call this a mid-air collision" 과 "serializing submits" · "Rolling a change back is often the fastest and safest route to fix a build" · "Policies that say, "Nobody can commit if our latest CI results aren't green" are probably misguided … if the root cause is well understood and clearly would not affect production, blocking commits is unreasonable" · hotlist · "it's expensive for engineers to be blocked on presubmit by failures arising from instability or flakiness" · TAP 이 실패한 배치를 개별 변경으로 쪼개 다시 돌림.
- SWE@G 24장: "smaller batches of changes result in higher quality; in other words, faster is safer".
- Fowler "Continuous Integration"(https://martinfowler.com/articles/continuousIntegration.html): "18 January 2024" · 실천 열하나(그 가운데 "Everyone Pushes Commits To the Mainline Every Day") · Semantic Conflicts 문단(이름을 바꾼 함수 · 정적 타입의 컴파일 실패 · 본문의 미묘한 변경 · self-testing code) · "the XP guideline of a ten minute build is perfectly within reason" · "Usually the best way to fix the build is to revert the latest commit from the mainline" · "deployment pipeline (also known as build pipeline or staged build)".
- Fowler bliki "ContinuousDelivery": "a software development discipline where you build software in such a way that the software can be released to production at any time" · "Continuous Deployment means that every change goes through the pipeline and automatically gets put into production".
- Humble–Farley 5장의 InformIT 발췌(seqNum=2 · 3 · 4): "an automated manifestation of your process for getting software from version control into the hands of your users" · 실천 여섯의 절 제목 · "should be exactly the same as those that went through the acceptance test process" · "The commit stage should ideally take less than five minutes to run, and certainly no more than ten minutes."
- GitHub 문서: `jobs.<job_id>.needs` — "If a job fails or is skipped, all jobs that need it are skipped unless the jobs use a conditional expression … a failure or skip applies to all jobs in the dependency chain" · "jobs, which run in parallel by default" · 호스팅 러너 "With the exception of single-CPU runners, each GitHub-hosted runner is a new virtual machine … Single-CPU runners are hosted in a container on a shared VM" · merge queue "provides the same benefits as the Require branches to be up to date before merging branch protection, but does not require a pull request author to update their pull request branch".
- Maven Failsafe "Usage": `integration-test` · `verify` goal 을 `pom.xml` 에 넣어야 쓰인다.
- SWEBOK v4(PDF 목차): 8장 6절 "Software Release Management and Delivery" · 6장 3.2절 "Deployment/Release Engineering".
- SEC 명령 34-70694(sec.gov 가 막혀 Internet Archive 사본으로 받음): ¶1 "Ultimately, Knight lost over $460 million" · ¶15 "one of Knight's technicians did not copy the new code to one of the eight SMARS computer servers. Knight did not have a second technician review this deployment … Knight had no written procedures that required such a review." · ¶17 "in approximately 45 minutes … Ultimately, Knight realized a $460 million loss on these positions."
- 글 안의 셈: 합 1+3+2+5+8+2+3+2+3 = 29 · 임계 경로 1+3+8+2+3+2+3 = 22 · 실패 실행의 `package start=12 end=12 skipped` 는 코드의 `est = 선행 끝 시각의 최댓값` 과 맞는다. 실험 출력 · 관찰 · 정답 3 · 4 · 5 · 8 이 서로 맞는다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 07-build-systems-and-reproducibility

본 것: `2-summary.md` 396줄 · `1-question.md` 19줄 · `3-answer.md` 77줄(492줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:110 · 385 | 낡음 | "가이드는 Maven 4.0.0-beta-5부터 기본으로 켜진다고 쓴다" → "가이드는 Maven 3.10.0과 4.0.0-beta-5부터 이 속성을 주지 않아도 재현 가능 모드가 기본으로 켜진다고 쓴다. 아래 실험은 그 앞 판인 3.9.16으로 돌렸다." (근거 목록의 "4.0.0-beta-5 기본" → "3.10.0·4.0.0-beta-5부터 기본") | https://maven.apache.org/guides/mini/guide-reproducible-builds.html — "Notice: starting with Maven 3.10.0 and 4.0.0-beta-5, Reproducible Builds mode is active by default (see MNG-8258), without modifying project's pom.xml." 내려받기 쪽은 지금 3.10.3 과 3.9.16 을 함께 싣는다. 실험의 판은 실험 라벨("Maven 3.9.16")에서 옮겼다 — 3.10 에서는 `outputTimestamp` 없이도 해시가 같을 수 있어, 실험이 어느 판의 결과인지 밝혀 둔다 | 고침 |
| 2-summary.md:94 | 질문정답 | 3절의 SWE@G 인용 아래에 "같은 장이 드는 작업 기반의 약점 셋: 빌드 단계를 병렬로 돌리기 어렵다. 증분 빌드가 어렵다(작업이 파일을 내려받거나 타임스탬프를 쓸 수 있어, 소스가 그대로여도 다시 돌려야 하는지 도구가 확신하지 못한다). 빌드 스크립트를 유지하고 디버깅하기 어렵다." 를 보탬 | 질문 7("그 종류의 약점으로 무엇을 드나")의 정답은 병렬화와 타임스탬프 · 다운로드를 드는데 정리 글에는 "증분·캐시가 어렵다"만 있었다. 원문(https://abseil.io/resources/swe-book/html/ch18.html)의 소제목 "Difficulty of parallelizing build steps" · "Difficulty performing incremental builds" · "Difficulty maintaining and debugging scripts" 와 "maybe the task downloads a file that could have changed, or maybe it writes a timestamp that could be different on each run" | 고침 |
| 2-summary.md:303 | 이해 | "실행 2 — Hello.java 한 파일만 고친 뒤, 그리고 Maven 없이 … 같은 삭제를 했다" → "실행 2 — 먼저 Hello.java 한 파일만 고쳐 다시 빌드했다. 이어서 Maven 없이 … 같은 삭제를 했다" | "고친 뒤"를 받는 서술어가 없어 문장이 끊겨 있었다. 아래 출력의 두 구획(한 파일 수정 뒤의 Maven 빌드 · 손 스크립트의 삭제)과 맞췄다 | 고침 |
| 2-summary.md:323 | 이해 | "소스 삭제는 감지해 옛 클래스를 jar에 넣지 않았다" → "기본 모드의 플러그인은 소스 삭제를 감지해 옛 클래스를 jar에 넣지 않았다(실행 1의 3)" | 주어가 없고 바로 위가 `useIncrementalCompilation=false` 실험이라, 어느 모드가 삭제를 감지했는지 잘못 읽힌다. 삭제를 감지한 출력("Recompiling the module because of added or removed source files")은 기본 설정으로 돌린 실행 1 의 3 이다 | 고침 |

대조해 맞은 것(고치지 않음):
- 다시 돌린 것(GNU Make 4.3): 첫 빌드 `cp` · 변경 없음 "up to date" · `touch` 만 해도 `cp` · 내용을 바꾸고 mtime 을 2000-01-01 로 돌리면 "up to date" 이고 `out.txt = a`.
- SWE@G 18장: 지은이 Erik Kuefler · "Most major build systems in use today, such as Ant, Maven, Gradle, Grunt, and Rake, are task based." · "the system can't have enough information to always be able to run builds quickly and correctly" · "the same set of inputs will produce exactly the same output on any machine" · "keyed on both its target and a hash of its inputs" · "each action can see only a restricted view of the filesystem that includes the inputs it has declared" · Blaze 에서 나온 Bazel · Pants · Buck.
- reproducible-builds.org: 정의 "A build is reproducible if given the same source code, build environment and build instructions, any party can recreate bit-by-bit identical copies of all specified artifacts." · SOURCE_DATE_EPOCH "a standardised environment variable that distributions can set centrally … specifies the last modification of something, usually the source code, measured in the number seconds since the Unix epoch" · `export SOURCE_DATE_EPOCH=$(git log -1 --pretty=%ct)`.
- Maven 가이드의 나머지: `mvn artifact:check-buildplan` · `mvn clean verify artifact:compare` · diffoscope · 남는 차이("Require no version ranges in dependencies" · Windows 와 Unix 의 줄 끝 · "the major version only of the JDK" · "environment leaks (username, current directory, …)").
- Docker 문서 "Build cache invalidation": "The modification time of a file (mtime) is not taken into account when calculating the cache checksum."
- Gradle 문서(지금 9.x): "Since a task describes all of its inputs and outputs, Gradle can compute a build cache key that uniquely defines the task's outputs based on its inputs." · Compilation avoidance("typically, changing only the body of a method").
- maven-compiler-plugin `compile-mojo`: `useIncrementalCompilation` 의 "true (default) … the compiler plugin recompiles all sources" · "false (not recommended) this only compiles source files which are newer than their corresponding class files … This does not recompile other classes which use the changed class".
- SLSA: 지금 판이 v1.2 이고 "Verifying artifacts" 쪽이 있다. SWEBOK v4(PDF 목차): 8장 6.1절 "Software Building".
- 글 안의 셈: 진입 차수(util 0 · domain 1 · api 1 · service 2 · app 2)와 Kahn 순서 · 역방향 도달 집합 · 기준 시각 2026-10-04T20:00:00Z 의 서울 날짜(10-05)와 UTC 날짜(10-04) · zip 로컬 헤더의 수정 시각 필드가 11번째 바이트에서 시작함(서명 4 · 버전 2 · 플래그 2 · 압축 2 다음).
- 출처 대조에서 다시 돌린 것(JDK 21.0.5 · maven-jar-plugin 3.5.1 · maven-compiler-plugin 3.15.0, 작은 프로젝트를 새로 만듦):
  - `outputTimestamp` 없이 `clean package` 두 번 — Maven 3.9.16 은 jar 해시가 서로 다르고, 3.10.3 은 같다(엔트리 시각이 1980-02-01 로 고정됨). 110줄의 고침과 맞는다.
  - Maven 3.9.16 의 증분 컴파일 — 기본 모드는 소스를 지우면 "Recompiling the module because of added or removed source files." 를 내고 jar 에 옛 클래스가 없다. `useIncrementalCompilation=false` 는 "Nothing to compile" 이고 지운 `Legacy.class` 가 jar 에 남는다. 323줄에 "기본 모드의"를 밝힌 것이 맞다.
- 다시 돌리지 않고 읽어서 대조한 것: MiniBuild · EnvDep · Maven reactor. 정답 3 의 "08 실험 5/5" 는 08 의 정리 글과 맞는다.

문장 다듬기: 0줄(위 이해 둘은 뜻이 서지 않던 문장이라 따로 셌다).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 08-container-image-optimization

본 것: `2-summary.md` 364줄 · `1-question.md` 19줄 · `3-answer.md` 88줄(471줄).

본 것 · 문제 없음.

대조해 맞은 것(고치지 않음):
- Docker 문서: "Once the cache is invalidated, all subsequent Dockerfile commands generate new images and the cache isn't used." · COPY · ADD 의 체크섬과 mtime · "The cache for RUN instructions isn't invalidated automatically between builds." · "The contents of build secrets are not part of the build cache." · "Steps that change often should appear near the end of the Dockerfile" · 캐시 마운트의 예 `RUN --mount=type=cache,target=/root/.npm npm install` · "The legacy Docker Engine builder processes all stages of a Dockerfile leading up to the selected --target … BuildKit only builds the stages that the target stage depends on." · "A Dockerfile-specific ignore-file takes precedence over the .dockerignore file at the root of the build context if both exist." (`build.Dockerfile.dockerignore` 의 예) · "BuildKit is the default builder for Docker Desktop and Docker Engine users." · scratch.
- distroless README(`gh api`): "They do not contain package managers, shells or any other programs you would expect to find in a standard Linux distribution." · "`gcr.io/distroless/static-debian13`, is around 2 MiB. That's about 50% of the size of `alpine` (~5 MiB), and less than 2% of the size of `debian` (124 MiB)." · `java21-debian13` · `:debug` 의 busybox 셸.
- musl wiki: "musl's resolver queries them all in parallel" · "did not support the use of DNS over TCP until version 1.2.4" · "a default thread stack size of 128k (80k prior to 1.1.21)".
- gcompat README(Adélie Linux 저장소의 `README.rst`): "provides glibc-compatible APIs for use on musl libc systems … designed to be used for binaries that are already compiled against glibc" · "additionally provides a loader stub".
- Kubernetes 문서: `ImagePullBackOff` 의 뜻과 "(for reasons such as invalid image name, or pulling from a private registry without imagePullSecret)" · "a compiled-in limit, which is 300 seconds (5 minutes)" · `imagePullPolicy` 를 생략했을 때의 네 경우 · `kubectl debug -it ephemeral-demo --image=busybox:1.28 --target=ephemeral-demo` · "a container image doesn't include debugging utilities, such as with distroless images".
- OCI image-spec(`gh api`): manifest.md 의 "`layers` array of objects" · descriptor.md 의 "uniquely identifies content by taking a collision-resistant hash of the bytes".
- Docker Hub 태그 목록 API: `eclipse-temurin` 의 `21-jre-alpine` 태그가 지금도 있다.
- 글 안의 셈: 그림의 레이어 크기 합(78.1 + 42.8 + 165 ≈ 286MB) 과 레이어 수 6 · 474 ≈ 308 + 100 + 67 · 474 − 286 = 188 · 654 − 504 = 150 · 504 = 474 + 30 · pull 시간(234 · 108 · 71MB ÷ 12.5MB/s ≈ 19 · 9 · 6초) · 캐시 적중 수와 다시 실행된 단계 목록(5단계 · 6단계 Dockerfile) · `rm` 앞뒤의 바이트 수(286,266,344)와 레이어 5 → 6. 정리 글 · 정답 2 · 3 · 4 · 7 · 9 · 10 이 서로 맞는다.
- Docker 는 쓰지 않았다 — 이미지 실험은 모두 읽어서 대조했다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 09-dora-metrics

본 것: `2-summary.md` 311줄 · `1-question.md` 17줄 · `3-answer.md` 69줄(397줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:82 · 98 · 308 | 사실 | 글이 `[?]` 로 둔 두 자리 — 2025 보고서의 프로필 일곱이 예전의 네 군을 대체했는가 · Goodhart(1975)와 Strathern(1997)의 원문 | 보고서 본문과 두 논문을 열지 못했다. 글이 이미 단정하지 않고 `[?]` 로 두어 그대로 둔다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- dora.dev 가이드(https://dora.dev/guides/dora-metrics/ — 지금도 "Last updated: January 5, 2026"): 다섯 지표의 정의 문장 · 처리량 셋과 불안정성 둘 · "speed and stability are not tradeoffs. In fact, we see that the metrics are correlated for most teams." · Common pitfalls 일곱의 이름과 설명("Every application must deploy multiple times per day by year's end" · "a mobile app and a mainframe system") · Next steps(변경 묶음의 크기를 줄임 · Quick Check · "how long code reviews take or the quality of your tests") · "DORA is a program run by Google Cloud."
- dora.dev history 글(Nathen Harvey, "January 2, 2026"): 2014 의 변수 넷과 "latent construct" · 2015 의 처리량과 안정성 · 2018 availability 와 SDO · 2021 reliability 와 "inaccurately called … the "fifth metric"" · 2023 "renamed and redefined as failed deployment recovery time" 과 그 까닭(외부 요인을 가리지 않음) · 2024 재작업률과 "acted as a proxy for the amount of rework".
- Google Cloud 블로그: `datePublished` 2025-09-23 · "a cluster analysis that reveals seven common team profiles or archetypes" · 'Foundational challenges' · 'Harmonious high achievers'.
- 다시 돌린 것(git 2.43.0): rebase 뒤 작성자 날짜는 그대로이고 커미터 날짜만 바뀐다 · `git merge --squash` 뒤의 커밋은 작성자 날짜도 커밋한 시각이다(정답 6).
- 글 안의 셈: 9 ÷ 3.4 = 2.6 · 26 ÷ 3.4 = 7.6 · 19 ÷ 3.3 = 5.8 · 2/9 = 22.2% · 2/26 = 7.7% · 2/19 = 10.5% · 1/9 = 11.1% · 1/19 = 5.3% · 복구 시간의 중앙값 (0.75 + 6) ÷ 2 = 3.38 · 배포 9 + 재배포 17 = 26 · 기능 커밋 20 + 핫픽스 1 = 21. 실험 출력 · 관찰 · 정답 3 · 4 가 서로 맞는다. 계산 스크립트 전문이 글에 없어 실험은 다시 돌리지 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 10-technical-debt

본 것: `2-summary.md` 282줄 · `1-question.md` 17줄 · `3-answer.md` 68줄(367줄).

본 것 · 문제 없음.

대조해 맞은 것(고치지 않음):
- Cunningham(http://c2.com/doc/oopsla92.html): "March 26, 1992" · "Another, more serious pitfall is the failure to consolidate." 와 "Shipping first time code is like going into debt. A little debt speeds development so long as it is paid back promptly with a rewrite. … The danger occurs when the debt is not repaid. Every minute spent on not-quite-right code counts as interest on that debt. Entire engineering organizations can be brought to a stand-still under the debt load of an unconsolidated implementation" 이 같은 문단에 있다.
- Fowler "TechnicalDebt"(https://martinfowler.com/bliki/TechnicalDebt.html): "21 May 2019" · cruft 의 정의 · 4일 · 6일 · 5일과 "nine days instead of six" · "if I have two more similar features coming up, then I'll end up faster by removing the cruft first" · "none of these costs are objectively measurable" · "pay the principal off gradually" · "crufty but stable areas of code can be left alone … areas of high activity need a zero-tolerance attitude to cruft" · "this is a place where the metaphor breaks down" · "maxing out all their credit cards" · "teams hit that line in weeks rather than months".
- Fowler "TechnicalDebtQuadrant"(https://martinfowler.com/bliki/TechnicalDebtQuadrant.html): "14 October 2009" · 그림 속 네 문장(그림 파일을 받아 눈으로 읽음) · Uncle Bob 의 "a mess is not a debt" · "the useful distinction isn't between debt or non-debt, but between prudent and reckless debt" · "it can take a year of programming on a project before you understand what the best design approach should have been" · "This is the kind of debt that Ward talked about in his video" · "this kind of debt is inevitable and thus should be expected".
- SonarQube Server 문서("Understanding measures and metrics"): "sqale_debt_ratio = technical debt /(cost to develop one line of code * number of lines of code)" · "by default, 30 minutes" · 예(122,563 · 63,987 · 6.4%) · 등급 "A ≤ 5% … B ≥ 5% to <10% C ≥ 10% to <20% D ≥ 20% to < 50% E ≥ 50%".
- 글 안의 셈: 5 + 4 = 9 > 6 · 6 × 3 = 18 과 5 + 4 × 3 = 17 · 누적 줄 수(debt 8 · 20 · 24 / repay 14 · 16 · 19 · 20)와 누적 파일 수 · 1250 × 0.08 = 100 · 122,563 ÷ (63,987 × 30) ≈ 6.4%. 실험 출력 · 관찰 · 정답 4 · 5 · 6 · 7 이 서로 맞는다. 저장소를 만드는 스크립트가 글에 없어 실험은 다시 돌리지 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 02 의 합계와 검사

- 고침: 사실 0 · 질문정답 1 · 낡음 1 · 이해 2 · 문장 0(모두 07). 제안 0 · 확인하지 못함 2.
- 질문의 글(`1-question.md`)은 고치지 않았다.
- 제목 줄의 diff 0 · 질문 수(9 · 10 · 10 · 8 · 8)와 정답 수가 앞과 같음 · 파일 목록 같음.
- 검사: 검사기 테스트 335 OK · 동기화 스크립트 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 생성 문서 일치.

### 다음 묶음이 알아야 할 것(묶음 02 뒤)

- 06 ~ 10 은 따옴표로 옮긴 원문과 글 안의 셈이 거의 다 맞았다. 고친 것은 모두 07 에서 나왔다 — 문서가 그 사이 바뀐 "어느 판부터 기본"(Maven 가이드에 3.10.0 이 더해짐) · 정답에만 있던 항목 · 주어나 서술어가 빠진 실험 풀이 문장.
- 판 번호가 붙은 "~ 부터 기본" · "지금 판" 문장은 문서와 내려받기 쪽을 함께 본다. 실험이 옛 판의 결과면 글이 그 판을 밝히는지도 본다.
- sec.gov 는 이 User-Agent 를 막는다 — SEC 문서는 Internet Archive 사본(`web.archive.org/web/2020id_/…`)으로 받는다. 그림 안의 글(Fowler 의 사분면)은 그림 파일을 받아 읽으면 된다.
- "사실 점검 재실행" 이라는 낱말이 이 영역의 실험 풀이에 여러 번 나온다(07 정답 5 · 08 의 캐시 실험). 뜻이 통해 그대로 두었다.
