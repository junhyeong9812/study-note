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

## 묶음 03 (11 ~ 15) — 2026-12-23

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 다시 돌린 것은 12 의 몬테카를로(글의 핵심 코드를 한 파일로 옮겨 JDK 21.0.5 로)와 15 의 OSV 질의 · ASVS 요구사항 계수 · 13 의 Scorecard · npm · GitHub API 조회다. PMD · SpotBugs 실험은 다시 돌리지 않고 출력과 풀이를 읽어서 대조했다.

### 11-documentation-practices

본 것: `2-summary.md` 305줄 · `1-question.md` 17줄 · `3-answer.md` 55줄(377줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:57 · 260 · 3-answer.md:25 | 낡음 | "diataxis.fr은 이 둘(튜토리얼 · 방법 가이드)이 서로 무너져 합쳐지는 것을 "최악의 경우"로 든다" → "diataxis.fr은 이 둘을 섞는 것이 소프트웨어 제품 문서에서 가장 흔한 혼동이라고 쓴다. "The map"은 서로 다른 유형이 완전히 무너져 하나로 합쳐지는 것을 "최악의 경우"로 든다. 그러면 어느 쪽의 필요도 채울 수 없다."(260줄 · 정답 3 은 "서로 다른 유형이 무너져 합쳐지는 것을") | https://diataxis.fr/map/ 의 지금 글 "In the worst case there is a complete collapse of different forms into each other, making it impossible to meet the needs served by either." 사이트 저장소(`evildmp/diataxis-documentation-framework`)의 2026-08-16 판까지는 "a complete or partial collapse of tutorials and how-to guides into each other" 였고 2026-09-03 커밋에서 바뀌었다(사이트에 실린 것은 2026-12-20 — 아래 줄). "가장 흔한 혼동"은 https://diataxis.fr/tutorials-how-to/ 의 "the single most common conflation made in software product documentation is that between the tutorial and the how-to guide" | 고침 |
| 2-summary.md:65 ~ 71 | 낡음 | 나침반 표의 "행동을 알려 준다 / 인지를 알려 준다 / 기술 습득" → "행동을 이끈다(directs action) / 있는 것을 기술한다(describes what is) / 기술을 기르는 데(development of skill)". 두 질문 아래에 사이트가 2026년 12월에 낱말을 바꿨다는 것, 앞 판의 낱말, 지금 판의 두 질문("direction or description? development or application of skill?"), 풀이는 거의 그대로라는 것, 이 글은 앞 판의 짧은 낱말(행동/인지 · 습득/적용)을 쓴다는 것을 한 줄로 보탬 | https://diataxis.fr/compass/ 의 지금 표("directs action · describes what is · development of skill · application of skill")와 풀이("directs action: practical steps, doing / describes what is: theoretical or propositional knowledge, thinking / development of skill: study, acquisition / application of skill: work"). 저장소의 2026-08-16 판까지는 "informs action / informs cognition · acquisition of skill" 과 "action or cognition? acquisition or application?" 이었고 풀이의 뒤쪽 글은 하나만 달랐다("acquisition: study" → "development of skill: study, acquisition"). 저장소의 커밋은 2026-09-03 이지만 사이트에 실린 것은 2026-12-20 이다 — Internet Archive 의 2026-12-18 사본까지 앞 판의 낱말이고, 사이트의 News & Updates(https://diataxis.fr/news/) 2026-12-20 "Content updates" 가 "I have done a lot of work on wording used in multiple places (starting with diagrams)" 라고 적는다 | 고침 |
| 2-summary.md:103 | 질문정답 | "주인이 없으니 많은 문서가 낡았다. 중복 문서가 생겼다." → "주인이 없으니 많은 문서가 낡았다. 새 문서를 더하는 절차가 없어 중복 문서가 생겼다. 이름 공간이 평평해서 문서에 계층을 잡지 못했다." | 정답 4 가 드는 GooWiki 의 문제 가운데 "새 문서를 추가하는 절차가 없어" · "평평한 이름 공간"이 정리 글에 없었다. SWE@G 10장(https://abseil.io/resources/swe-book/html/ch10.html) "Because no process was put in place for adding new documents, duplicate documents and document sets began appearing. GooWiki had a flat namespace, and people were not good at applying any hierarchy to the documentation sets." | 고침 |
| 2-summary.md:30 ~ 41 · 1-question.md:6 · 3-answer.md:12 ~ 19 | 낡음 | 1절 그림의 괄호 영어("cognition" · "acquisition")와 질문 2 · 정답 2 의 "행동/인지 · 습득/적용"을 사이트의 지금 낱말(이끎/기술 · 기름/적용)로 바꿀지 | 풀이가 같아 지금 글로도 질문을 풀 수 있고, 질문의 글과 그림을 바꾸면 이미 푼 기록이 풀린다. 2절에 다리 문장을 두는 데서 멈췄다 | 제안 |

대조해 맞은 것(고치지 않음):
- diataxis.fr: 머리 글의 어원("dia ("across") and taxis ("arrangement")") · "four distinct needs, and four corresponding forms of documentation" · "The map" 의 표(하는 일 · 답하는 질문 넷 · 지향 · 형식)와 요리 비유 넷 · "The compass" 가 스스로를 "truth-table or decision-tree" 라 부르는 것 · 문장 · 낱말 단위로도 문서 전체로도 쓴다는 것.
- SWE@G 10장: "Documentation Is Like Code" 의 일곱 항목(일곱째의 "tools have still not caught up here") · GooWiki("7 to 10 documents … on setting up Borg" · 각주 3 "around 90% of the documents had no views or updates in the previous few months") · 소스 관리로 옮긴 뒤("their own owners, canonical locations within the source tree, and processes for identifying bugs" · "dramatically improve") · `g3doc` · 유형 다섯 · 리뷰 셋(technical · audience · writing) · "completeness, accuracy, and clarity" · API 문서에 설계 결정을 섞지 말라는 것 · "Deprecating Documents"("This no longer works!" · freshness 예시 두 줄 · "three months" · "low-cost means").
- GitLab 문서(`allow_failure: true`): 실패해도 파이프라인이 이어지고 주황 경고가 붙는다.
- 글 안의 셈: 2026-03-02 → 2026-10-05 는 217일 · 첫 점검 7건(런북 6 + 메타데이터 없음 1) · 날짜만 올린 뒤 4건. 실험 출력 · 관찰 · 정답 5 · 6 이 서로 맞는다. 저장소를 만드는 스크립트가 글에 없어 실험은 다시 돌리지 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 12-estimation-and-planning

본 것: `2-summary.md` 265줄 · `1-question.md` 19줄 · `3-answer.md` 82줄(366줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:243 · 262 · 3-answer.md:73 | 사실 | Brooks 의 법칙이 『The Mythical Man-Month』 2장에 있다는 것과 그 문장 | 책의 본문을 열지 못했다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- McConnell 『Software Estimation』 견본(출판사 PDF): 1.1 의 추정 · 목표 · 약속의 정의("a prediction of how long a project will take or how much it will cost" · "a statement of a desirable business objective" · "a promise to deliver defined functionality at a specific level of quality by a certain date" · "more aggressive or more conservative") · 1.2 "unbiased, analytical process" 와 "biased, goal-seeking process" · 1.3 의 대화(3개월 전시회 · 5개월 · 100% 기능과 날짜 가운데 무엇이 중요한가 · 팁 2) · 1.4 "A single-point estimate is usually a target masquerading as an estimate" 와 "a limit to how well a project can go but no limit to how many problems can occur" · 목차의 4.2 · 7장(7.4 "Use Judgment Only as a Last Resort") · 8장 · 식 1 · 2(109쪽) · 10.1 의 "The Law of Large Numbers" · 10.3 · 12.3 · 12.4 · 22장과 그림 22-1.
- Construx 백서(Version 1, January 2010): 4배 · 0.25배 · 16배 · "first 20-30% of the total calendar time" · 일주일을 더 줘도 안 된다는 답 · "it's only possible to be more lucky" · 구름 · "committing to what you will not do" · 약속 시점의 "2x to 4x" 와 "about 30%" · 짧은 반복의 4배 → 1.6배 · "about ±25%".
- SWEBOK v4 9장 Software Engineering Management(PDF 목차).
- 다시 돌린 것(JDK 21.0.5, 글의 `triangular` 와 반복문을 한 파일로 옮김, 시드 42 · 7 · 2026, 각 10만 회): PERT 합 34.3 · [독립] 평균 38.7 · P10 33.5 · P50 38.5 · P80 42.1 · P90 44.0 ~ 44.1 · P99 48.5 ~ 48.7 · P(합≤30일) 1.0 ~ 1.1% · [공통요인] 평균 43.8 · P50 43.1 · P90 53.2 · P(합≤30일) 0.6% · "합 > 44.1일" 9.7 ~ 9.9%(독립) · 44.4 ~ 44.5%(공통요인). 글의 수와 맞는다([공통요인] 시드 42 의 P99 만 62.1 로 0.1 달랐다 — 난수를 뽑는 차례가 원본과 다를 수 있어 고치지 않았다).
- 글 안의 셈: 가능성 최대 합 30 · 최선 합 18 · 최악 합 68 · (18 + 30 + 68) / 3 = 38.67 · (4 + 24 + 15) / 6 = 7.17 · 25 / 3 = 8.33 · 5.6 × 1.13 ≈ 6.3.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 13-build-vs-buy-and-adoption

본 것: `2-summary.md` 334줄 · `1-question.md` 18줄 · `3-answer.md` 57줄(409줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:210 | 이해 | "실험은 1%씩 올리는 선형 탐색을 썼다." 뒤에 "그래서 46%는 직접 만들기를 처음 넘는 정수 값이다(45%에서는 22,189로 아직 22,200 아래다). 식으로 풀면 교차점은 약 45.1%다."를 보탬 | 글의 코드로 셈하면 구매 + 종료 = 3,600 × (1 + x + x²) + 5,800 (x = 1 + 인상률)이고 22,200 과 같아지는 x 는 1.4508 이다. 45% 는 22,189 · 46% 는 22,330. "약 46% 넘게 오르면"이 46% 에서 비로소 뒤집힌다는 뜻으로 읽힐 수 있었다 | 고침 |

대조해 맞은 것(고치지 않음):
- Fowler "UtilityVsStrategicDichotomy"("29 July 2010"): 급여 · 하수관 · "catastrophic error" · "not doing something before your competitors do" · "opportunity cost … far greater than costs of software development itself" · "The 80/20 rule applies, except it may be more like 95/5" · Ross Pettit 의 말 · "This is not a static dichotomy" · "cripple your ability to differentiate" · "just as wasteful" · "adjust your business process to match the software" · "politically infeasible".
- OpenSSF Scorecard(`gh api`): README "Aggregate Score"(10 · 7.5 · 5 · 2.5) · "Project Non-Goals"("heuristics; there are false positives and false negatives" · "tells you nothing about what individual behaviors a repository is or is not doing" · "multiple ways of arriving at the same score") · docs/checks.md 의 Maintained(보관 · 주 1회 · 90일 · 짝수 판정의 예 · "investigate further") · Code-Review(~30 커밋 · 암묵 리뷰 · Prow · Gerrit) · Contributors("last 30 commits" · 5회 · 3곳)와 위험 등급 · 소스의 `ListContributors`(쪽 크기 지정 없음) · `minContributionsPerUser = 5` · v5.2.0 릴리스 노트의 CODEOWNERS 줄.
- 공개 API 를 오늘 다시 조회: `junit-team/junit5` 는 지금도 2025-06-22 스캔의 8.3 에 멈춰 있다(새 이름은 2026-12-20 스캔 8.5 — 글의 7.9 는 10-04 스캔의 값이라 고치지 않았다) · npm `request` 2.88.2(2020-02-11) deprecated · GitHub `archived: false`.
- HashiCorp(본 사이트가 429 로 막아 Internet Archive 사본으로 받음): 블로그 "Aug 10, 2023" 과 "from Mozilla Public License v2.0 (MPL 2.0) to the Business Source License (BSL, also known as BUSL) v1.1 on all future releases … APIs, SDKs, and almost all other libraries will remain MPL 2.0" · BSL 의 Additional Use Grant 원문 · FAQ "The license change is not retroactive" · FAQ 갱신 글의 내부 사용과 다른 도구로 만든 경쟁 제품.
- Linux Foundation 보도자료 둘(2023-09-20 OpenTofu "open source successor to the MPLv2-licensed Terraform" · 2024-03-28 Valkey "continue development on Redis 7.2.4 … BSD").
- Redis: 2024-03-20 글(7.4 부터 RSALv2 · SSPLv1 · "neither RSALv2 nor SSPL is an OSI-approved license" · "not retroactive" · "until Redis Community Edition 9.0 is released") · 2025-05-01 의 AGPLv3 글. `redis/redis` 의 릴리스 목록에 9.0 은 아직 없다(오늘 가장 새 것은 8.12.2) — "9.0 출시 때까지"라는 문장이 지금도 선다.
- Heroku "Heroku's Next Chapter"(2022-08-25): "Starting November 28, 2022, we plan to stop offering free product plans".
- 글 안의 셈: 직접 6,000 + (3,600 + 1,200 + 600) × 3 = 22,200 · 구매 10,800 + 1,000 + 1,800 = 13,600 · 종료 포함 16,600 · 인상 20% 18,904 · 50% 22,900 · 80% 27,544 · 가중합 아홉 칸(2.85 · 3.69 · 3.15 / 3.13 · 3.47 · 3.13 / 3.35 · 3.29 · 3.12). 실험 출력 · 관찰 · 정답 2 · 3 · 4 가 서로 맞는다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 14-quality-standards

본 것: `2-summary.md` 342줄 · `1-question.md` 17줄 · `3-answer.md` 62줄(421줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:152 ~ 158 · 187 ~ 188 | 사실 | v2 에 더한 `refund` 메서드를 글의 코드대로 세면 `int tmp` 와 빈 `catch` 가 두 줄 떨어져 있는데, 실험 출력은 23행과 26행(세 줄)이다 | v1 은 "요지"라고 밝혔고 v2 의 실제 파일이 글에 없어 줄 수를 맞춰 볼 수 없다. 옛 위반 셋의 +3 이동(8 → 11 · 14 → 17 · 17 → 20)과 새 위반 2건이라는 결론은 서로 맞는다. 실험 기록이라 고치지 않았다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- Google eng-practices 두 글: "favor approving a CL once it is in a state where it definitely improves the overall code health of the system being worked on, even if the CL isn't perfect" · "Technical facts and data overrule opinions and personal preferences." · "On matters of style, the style guide is the absolute authority."(Consistency 절에도) · "Nit:" · "Don't block CLs from being submitted based only on personal style preferences." · "should not include major style changes combined with other changes … makes merges and rollbacks more complex".
- SonarSource "Understanding quality gates"(오늘 다시 받음): Sonar way 의 네 조건 · fudge factor(새 줄 20 · 커버 대상 새 줄 20 · 기본 켜짐) · "Security Hotspots are being phased out. Rules that previously raised hotspots now raise vulnerabilities (in Standard Experience) or security issues (in MQR Mode)". 문서는 이제 기본 제공 게이트를 둘("Sonar way" · "Sonar way for agentic AI")로 적지만 기본으로 쓰이는 것은 여전히 "Sonar way" 다.
- PMD 7.7.0 문서: UnusedLocalVariable "Variables whose name starts with ignored or unused are filtered out."
- maven-pmd-plugin 의 `check` 골: "Fails the build if there were any PMD violations in the source code." · 기본 단계 verify · `failOnViolation` · `excludeFromFailureFile`. 플러그인의 지금 판은 3.28.0(PMD 7.17.0)이지만 글은 3.26.0 을 판 번호와 함께 적고 "플러그인 버전과 PMD 버전은 따로 움직인다"고 밝혀 그대로 두었다.
- Scrum Guide 2020 의 DoD 세 문장(묶음 01 에서 받은 원문).
- ISO/IEC 25010:2023 의 아홉 특성과 하위 특성 이름(analysability · modifiability · testability · faultlessness)은 원문이 유료라 같은 저장소의 원본 노트와만 대조했다.

문장 다듬기: 2줄 · 대표: "논쟁이 사실 대화가 되지 않는다" → "논쟁이 사실을 놓고 하는 대화가 되지 않는다"(2-summary.md:55 · 3-answer.md:18 — "사실"이 "실은"으로 읽힐 수 있었다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 1.

### 15-security-standards

본 것: `2-summary.md` 324줄 · `1-question.md` 18줄 · `3-answer.md` 68줄(410줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:173 | 이해 | "같은 장은 조직이 쓰지 않는 장(예: GraphQL·WebSocket·SOAP)을 빼고 맞춤 ASVS를 만들라고 권한다" → ""What is the ASVS" 장은 조직이 쓰지 않는 장(…)" | 바로 앞의 두 줄이 "For Users Of 4.0" 장과 원본 노트를 말해 "같은 장"이 그쪽으로 읽힌다. 권고의 원문 "each organization should create its own tailored ASVS, omitting irrelevant sections (e.g., GraphQL, WebSockets, SOAP, if unused)" 는 `0x03-What-is-the-ASVS.md` 에 있다(태그 `v5.0.0_release`). 정답 6 도 그 장을 든다 | 고침 |
| 2-summary.md:48 | 사실 | Top 10:2025 가 2025-11 의 행사에서 공개됐다는 것과 최종판 확정일(글이 `[?]` 로 둠) | top10.owasp.org/2025 와 프로젝트 쪽에는 "Welcome to the OWASP Top 10:2025 Release." · "The most current released version is the OWASP Top 10 2025." 만 있고 날짜가 없다. 저장소에 릴리스 태그도 없다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- OWASP Top 10:2025: "standard awareness document for developers and web application security" · A01 ~ A10 의 이름 열.
- ASVS 5.0.0(`gh api`, 태그 `v5.0.0_release`, 릴리스 2025-05-30): 장 파일 17개(V1 Encoding and Sanitization ~ V17 WebRTC) · 요구사항 행을 다시 세어 345 · 수준 열 70 · 183 · 92 · "Each ASVS level indicates the security requirements that are required to achieve from that level" · "some requirements apply to a particular level but have more stringent conditions for higher levels" · "it is important to maintain traceability" · "In 5.0.0 there are 70 L1 requirements out of a total of 345 requirements".
- NIST CSRC(오늘 다시 받음): SP 800-218 은 "Date Published: February 2022" · Rev. 1 은 지금도 "(Initial Public Draft)" 이고 "Date Published: December 17, 2025 · Comments Due: January 30, 2026 (public comment period is CLOSED)" · 제목의 "SSDF Version 1.2". 최종본 주소는 아직 없다.
- 행정안전부 고시(law.go.kr 의 행정규칙 쪽, 오늘 조회): 지금 판이 여전히 "[시행 2025. 1. 2.] [행정안전부고시 제2025-1호, 2025. 1. 2., 일부개정]" · 제2조 12호의 정의 · 제50조 ① ~ ③ · 제52조 · 제53조 ① · ④ 와 각 호 셋 · 별표 3(붙임 PDF): 설계단계 네 분류 20항목(10 · 8 · 1 · 1) · 구현단계 일곱 분류 49항목(17 · 16 · 2 · 3 · 5 · 4 · 2) · 구현단계 첫 항목 "SQL 삽입" · "적절하지 않은 난수 값 사용".
- OSV 문서: querybatch 의 쪽 나눔(한 질의 1,000건 · 전체 3,000건 · 토큰이 붙은 질의만 다시) · 스키마의 `introduced` · `fixed` · `last_affected` · `limit`.
- OSV API 를 오늘 다시 질의: 권고 여섯의 CVE · 요약 · 공개일 · 범위가 표와 같다. 건수는 log4j-core 세 판 모두 하나씩 늘어 8 · 4 · 5건이다(새로 붙은 것은 GHSA-h383-gmxw-35v2). 글의 7 · 3 · 4건은 "2026-10-05 조회 — 결과는 질의 날짜에 따라 바뀐다"고 밝힌 실험 기록이고, 늘어난 것이 글의 주장 그대로라 고치지 않았다.
- SpotBugs 출력 아홉 줄의 범주 셈: `SECURITY` 3(SQL 둘 · `PREDICTABLE_RANDOM`) + `BAD_PRACTICE` 3 + `EXPERIMENTAL` 2 + `MALICIOUS_CODE` 1 = 9. 정리 글 · 정답 4 가 서로 맞는다. 다시 돌리지는 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 03 의 합계와 검사

- 고침: 사실 0 · 질문정답 1 · 낡음 2 · 이해 2 · 문장 2. 제안 1 · 확인하지 못함 3.
- 질문의 글(`1-question.md`)은 고치지 않았다.
- 제목 줄의 diff 0 · 질문 수(8 · 10 · 9 · 8 · 9)와 정답 수가 앞과 같음 · 파일 목록 같음.
- 검사: 검사기 테스트 335 OK · 동기화 스크립트 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 생성 문서 일치.

### 다음 묶음이 알아야 할 것(묶음 03 뒤)

- diataxis.fr 은 2026-12-20 에 낱말을 바꿨다(저장소의 커밋은 2026-09-03 · 나침반의 "informs action / cognition · acquisition" → "directs action / describes what is · development of skill", 지도의 "최악의 경우"가 튜토리얼 · 방법 가이드에서 "서로 다른 유형"으로). `19-practice-symptom-index` 의 222줄 언저리에 11 의 옛 문장("diataxis.fr은 이 둘이 합쳐지는 것을 …")이 그대로 있다 — 19 를 볼 때 11 의 지금 문장과 맞춘다.
- hashicorp.com 은 이 User-Agent 를 429 로 막는다 — Internet Archive 사본으로 받되 `curl --compressed` 를 써야 글이 풀린다. law.go.kr 의 행정규칙 본문은 `admRulLsInfoR.do` 에 `admRulSeq` 를 POST 로 보내면 받아지고, 별표는 `flDownload.do?flSeq=` 로 PDF 가 온다.
- JDK 21 은 이 PC 의 sdkman 아래에 있어(21.0.5) 난수 시뮬레이션 같은 순수 Java 실험은 다시 돌릴 수 있다. 이 묶음에서도 어긋남은 바깥 사실보다 "같은 장" 가리킴말 · 정답에만 있는 항목 · 그 사이 바뀐 바깥 문서의 낱말에서 나왔다.

## 묶음 04 (16 ~ 20) — 2026-12-23

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 다시 돌린 것은 19 의 `VersionDrift`(JDK 21.0.5 로 컴파일 · 닿지 않는 주소 하나로 실행해 종료 코드 1) · 18 의 원문 추출(글의 awk 를 그대로 두 POD 에) · 18 · 20 의 손익분기와 모형 수치의 손 계산이다. Logback · license-maven-plugin · 정규식 시간 · 법령 diff 실험은 다시 돌리지 않고 출력과 풀이를 읽어서 대조했다. 법령은 law.go.kr 의 오늘 현행 본문을 받아 조문을 글자 그대로 대조했다.

### 16-operational-standards

본 것: `2-summary.md` 339줄 · `1-question.md` 18줄 · `3-answer.md` 62줄(419줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:207 | 이해 | "무작위 생성은 권고(SHOULD, 비규범 8.2절)이고, 더 짧은 내부 ID를 쓰는 시스템을 위한 처리도 같은 절에 있다" → "… 같은 8절의 8.3 · 8.4에 있다" | W3C Trace Context 의 목차: "8.2 Randomness of trace-id" · "8.3 Handling trace-id for compliant platforms with shorter internal identifiers" · "8.4 Interoperating with existing systems which use shorter identifiers". 바로 앞에서 8.2절을 짚어 "같은 절"이 8.2 로 읽혔다 <https://www.w3.org/TR/trace-context/> | 고침 |
| 2-summary.md:336 | 낡음 | ISO/IEC 20000-1:2018 의 "2026-10 현재 개정 여부 `[?]`" | iso.org 의 표준 쪽이 이 요청에 본문을 주지 않았다(5KB 의 막는 쪽만 온다). 글이 스스로 `[?]` 로 둔 자리라 그대로 두었다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- OpenTelemetry Logs Data Model(오늘 받음 · "Status: Stable" · 명세 1.64.0): 필드 목록 열둘(Timestamp · ObservedTimestamp · TraceId · SpanId · TraceFlags · SeverityText · SeverityNumber · Body · Resource · InstrumentationScope · Attributes · EventName) · SeverityNumber 의 여섯 범위(1-4 TRACE … 21-24 FATAL).
- W3C Trace Context: "trace-id = 32HEXDIGLC ; 16 bytes array identifier. All zeroes forbidden" · "vendors MUST ignore the traceparent" · 8절 머리의 "This section is non-normative" · 8.2 의 "Randomly generated value of trace-id SHOULD be preferred" · 4.3 "A traceparent is Received" 의 높은 버전 처리("uses the format defined in this specification (00) to parse").
- Prometheus "Metric and label naming": "MUST refer to a single unit" · "SHOULD use base units" · "SHOULD have a suffix describing the unit, in plural form … an accumulating count has total as a suffix" · "Do not use labels to store dimensions with high cardinality … such as user IDs, email addresses" · 기본 단위 표의 meters · grams · joules.
- SRE Book 32장: PRR 의 두 목적("Verify that a service meets accepted standards of production setup and operational readiness" · "minimize the number and severity of incidents") · "A PRR is considered a prerequisite for an SRE team to accept responsibility for managing the production aspects of a service." · 여섯 영역.
- Logback 매뉴얼: "JsonEncoder since versions 1.3.8/1.4.8 … follows the JSON Lines standard".
- 실험 A 의 셈: a.log 13줄 = 이벤트 3 + 예외 줄과 스택 10 · ERROR 한 건 = 11조각 · d.log 의 위반 일곱 가지가 두 줄의 내용과 맞음 · 검사기의 `else if` 가 전부 0 인 값을 잡는 차례. 정답 3 · 4 · 5 가 출력과 같다. 다시 돌리지는 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 17-legal-standards

본 것: `2-summary.md` 345줄 · `1-question.md` 19줄 · `3-answer.md` 76줄(440줄).

고친 사실 · 질문정답 · 낡음은 없다.

대조해 맞은 것(고치지 않음):
- 개인정보 보호법(law.go.kr 오늘 현행 — "[시행 2026. 9. 11.] [법률 제21445호, 2026. 3. 10., 일부개정]"): 제21조 ① ~ ③ · 제30조의3 · 제34조 ① 3호의 "구체적인 정보" · 6호 · 7호 · ② 신설 · ③ 의 "회수ㆍ삭제 등 피해 확산을 방지하기 위한 조치" · ④ 신고 · ⑤ · 제64조의2 ①(100분의 3) · ②(100분의 10 · 신설 2026. 3. 10.) · 부칙 제1조("제32조의2제1항 단서 … 2027년 7월 1일부터 시행" — 그래서 오늘 현행의 제32조의2 ① 에는 아직 단서가 없다) · 제12조 ① 의 "준수를 권장".
- 시행령: 제16조 ① 1호 · 제39조 ①(72시간 · "해소된 후 즉시") · 제39조의2 ① 1호 · 2호 · ② · 제39조의3 ① ~ ④ · 제40조 ①("같은 조 제4항 전단" · "즉시"). 정답 7 의 두 경우 · 기한 · 갈음이 조문과 같다.
- 안전성 확보조치 기준("[시행 2026. 7. 1.] [개인정보보호위원회고시 제2026-9호]"): 제5조 ③ 최소 3년 · 제8조 ① 1년 이상과 2년 이상의 세 경우(5만명 · 고유식별정보 또는 민감정보 · 기간통신사업자) · ③ 위 · 변조 방지. 표준 개인정보 보호지침("[시행 2025. 4. 11.] 고시 제2025-4호"): 제10조 ① 5일 이내 · ② · ③ · 제11조 ① · ②.
- 전자상거래법 시행령 제6조 ① 1 ~ 4호(6개월 · 5년 · 5년 · 3년) · ② 3호(동의를 철회한 소비자의 거래기록을 별도로 보존). 정보통신망법 제50조 ③(오후 9시 ~ 다음 날 오전 8시).
- **글이 적은 판과 오늘의 판**: 글은 시행령을 "대통령령 제36671호, 2026-09-11 시행", 전자상거래법 시행령을 "2026-07-21 시행본"으로 적고 "2026-10-05 조회"라고 밝혔다. 오늘 현행은 각각 "[시행 2026. 11. 10.] [대통령령 제36804호, 타법개정]" · "[시행 2026. 12. 1.] [대통령령 제36900호, 타법개정]"이다. 글이 인용한 조문(제16조 · 제39조 ~ 제40조 · 전자상거래법 시행령 제6조)의 개정 표시는 그 뒤로 바뀌지 않았고 본문도 글과 같다. 조회 날짜가 붙은 기록이라 고치지 않았다 — 다음에 이 글을 손볼 때 "근거" 의 판을 새로 적으면 된다.
- SPDX License List(`gh api` · 저장소 `spdx/license-list-data`): 가장 새 릴리스가 여전히 v3.29.0(2026-09-16) · `licenses.json` 의 라이선스 740 · `isOsiApproved` 154 · `SSPL-1.0` · `BUSL-1.1` · `CC-BY-NC-4.0` · `JSON` 이 false · `JSON` 의 `isFsfLibre` false · `exceptions.json` 에 `Universal-FOSS-exception-1.0`.
- 라이선스 원문: MIT 의 고지 문장 · Apache-2.0 §4 (a) ~ (d) · GPL-3.0 의 "To "convey" a work means any kind of propagation that enables other parties to make or receive copies. Mere interaction with a user through a computer network, with no transfer of a copy, is not conveying." · AGPL-3.0 §13("if you modify the Program, your modified version must prominently offer all users interacting with it remotely through a computer network … an opportunity to receive the Corresponding Source") · LGPL-2.1 §6 의 3년 서면 제안 · 역공학.
- FSF 목록: Apache-2.0 "compatible with version 3 of the GNU GPL … not compatible with GPL version 2 … certain patent termination and indemnification provisions" · JSON License "Thus, the license is nonfree". ASF 의 따온 문장도 글자 그대로다. logback 라이선스 쪽: "dual-licensed under either the terms of the Eclipse Public License v2.0 … or … GNU Lesser General Public License version 2.1".
- Maven Central POM: logback-parent 1.5.12 의 `Eclipse Public License - v 1.0` · `GNU Lesser General Public License` · mysql-connector-j 9.1.0 의 라이선스 이름과 `protobuf-java` 4.26.1 의존 · h2 2.3.232 의 `MPL 2.0` · `EPL 1.0` · org.json 20140107 `The JSON License` · 20231013 · 20240303 `Public Domain`.
- 실험 A 의 셈: 선언 6 → 목록 8 · ALLOW 3 · REVIEW 3 · DENY 2 · `Map.of` 의 여덟 쌍. 실험 B 의 "바뀐 곳 10" · "2" 는 출력의 줄 수와 같고, 풀이의 항 · 호 번호가 현행 조문과 맞는다. 둘 다 다시 돌리지는 않았다.

문장 다듬기: 1줄 · 대표: "조용히 허용되는 조용한 실패가 된다" → "아무도 모르게 허용된다(조용한 실패)"(3-answer.md:33).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 18-engineering-virtues

본 것: `2-summary.md` 231줄 · `1-question.md` 18줄 · `3-answer.md` 63줄(312줄).

고친 사실 · 질문정답 · 낡음은 없다.

대조해 맞은 것(고치지 않음):
- perlglossary 두 판(metacpan 에서 오늘 받음): 지금 판 머리의 "derived from the Glossary of Programming Perl, Fourth Edition" · 옛 판(perl 5.8.8) 끝의 "Based on the Glossary of Programming Perl, Third Edition". 글의 awk 로 세 항목을 뽑으니 차이가 글과 같다 — "and document" → "and then document" · "Zeus zaps you for" → "for which Zeus zaps you" · impatience 는 같음. perlfaq 의 가장 새 판은 여전히 5.20250619(metacpan 의 `latest`).
- Wall, "Diligence, Patience, and Humility"(oreilly.com 공개본): "These are virtues of passion. … They're not really opposites, because you can do them all at the same time." · "If you think a single community can't embrace opposing values, then you should spend more time with Perl." · "This is true in Perl. It's also true of Perl."
- 손익분기 표를 손으로 다시 셈: 배포 체크리스트 360 + 25w ≤ 150w → 3주 · 같은 질문 → 문서 180 + 12w ≤ 60w → 4주 · 신규 입사자 960 + 37.5w ≤ 60w → 43주 · 분기 보고서는 52주에 수작업 약 240분 < 자동화 480분 이상이라 이득 없음. 정답 6 의 "약 114주"는 횟수를 1/13 로 잡은 값이다(표의 0.08 은 그 값을 두 자리로 찍은 것).
- Hacker Noon 글의 주소는 지금도 열린다(200).

문장 다듬기: 1줄 · 대표: "실험 대신 원문 대조로 대신한 주제다" → "실험을 원문 대조로 대신한 주제다"(2-summary.md:230).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 19-practice-symptom-index

본 것: `2-summary.md` 579줄 · `1-question.md` 19줄 · `3-answer.md` 151줄(749줄).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:222 | 낡음 | "diataxis.fr은 이 둘이 합쳐지는 것을 최악의 경우로 듦" → "diataxis.fr은 서로 다른 유형이 무너져 하나로 합쳐지는 것을 최악의 경우로 듦" | "The map" 의 지금 문장 "In the worst case there is a complete collapse of different forms into each other, making it impossible to meet the needs served by either." — 튜토리얼 · 방법 가이드 둘을 짚지 않는다. 묶음 03 에서 11 의 같은 문장을 고쳤고 이 줄은 그 leaf 를 옮긴 것이다 <https://diataxis.fr/map/> | 고침 |
| 2-summary.md:123 | 사실 | "import 한 줄 추가에 "새 위반" 5건, 실제 새 위반은 2건" → "파일 위에 주석·import 3줄을 끼우고 새 메서드를 더하자 "새 위반" 5건, 실제 새 위반은 2건" | 14 의 실험은 "v2에서 파일 위에 주석·import 3줄을 끼우고 새 메서드(위반 2건)를 더했다"이고 5건 · 2건은 그 출력이다. "import 한 줄"은 14 장애 3 의 "현상" 문장이라, 한 줄만 더해서는 실제 새 위반 2건이 나올 수 없다 | 고침 |
| 2-summary.md:576 | 사실 | "JDK 21.0.12 temurin(01·02·04·07·10·…)" 의 07 | 07 의 글에는 `eclipse-temurin:21-jdk` 와 재현 빌드의 21.0.11 만 있고 21.0.12 라는 판이 없다. 같은 날 같은 이미지를 쓴 다른 leaf 는 21.0.12 라 틀렸다고 볼 근거도 없다 | 확인하지 못함 |

대조해 맞은 것(고치지 않음):
- `NN-k` 가리킴: leaf 01 ~ 18 의 「장애 시나리오와 대처」에서 `### k.` 를 다시 뽑으니 87개이고, 이 글의 링크가 87개를 모두 한 번 이상 가리킨다. 링크의 번호와 폴더 번호가 어긋난 곳이 없고, 결정 트리 열두 그림의 가지마다 적힌 `NN-k` 가 그 시나리오의 제목과 뜻이 맞는다(아흔다섯 가지를 하나씩 읽음).
- 옮겨 온 수치 · 메시지 백마흔 개 남짓을 지금의 leaf 글(앞 묶음들이 고친 뒤의 것)과 글자로 대조: 01 의 20.21 · 17.65 · 4.37 · 04 의 267.3 ~ 288.0 · 6.6 ~ 9.8 · 5.3 ~ 9.1배 · 정답 4 의 94 ~ 151 · 453 ~ 529 · 802 ~ 864 · 덩어리 43 ~ 51 · 48 ~ 61 · 06 의 해시 둘과 29분 · 22분 · 07 의 해시 셋과 캐시 키 둘 · 08 의 11.7s · 2.5s · 150MB · 11.78kB · 09 의 honest · gamed 다섯 지표와 "새 커밋 없는 배포 17회" · 10 의 12 · 24 / 8 · 20 과 `debt-missed` 출력 · 12 의 1.0% · 68일 · 48.7일 · 13 의 6,000 · 10,800 · 22,200 · 13,600 · 약 46% · 8.3 · 7.9 · 15 의 9 bugs · 권고 4건 · 16 · 17 의 값. 모두 leaf 에 있다(10 의 `RefundService FOOD 100 BOOK 100` 은 leaf 출력의 빈칸을 줄여 옮긴 것).
- git-bisect 문서의 `bisect run` 종료 코드(0 · 125 · 1 ~ 127 · 그 밖은 중단) · `--remerge-diff` 는 2.36 부터 · log₂ 1000 ≈ 10.
- 정답 10 의 SEC 문단(¶15 · ¶26 · ¶41)은 20 에서 받은 원문과 같다.
- `VersionDrift` 는 글의 코드 그대로 컴파일되고, 닿지 않는 인스턴스 하나를 주면 `1  UNREACHABLE  […]` 과 종료 코드 1 이 나온다(글의 "응답 실패가 하나라도 있으면 실패").

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 20-practice-incidents

본 것: `2-summary.md` 427줄 · `1-question.md` 19줄 · `3-answer.md` 118줄(564줄). 문제 없음.

대조해 맞은 것(고치지 않음):
- SEC Release No. 34-70694(묶음 02 에서 받은 Internet Archive 사본 — 18쪽 · 98,373바이트): ¶1 의 212 · "over a 45-minute period" · "over 4 million executions in 154 stocks for more than 397 million shares" · 80종목 약 35억 달러 · 74종목 약 31.5억 달러 · "lost over $460 million" · ¶12(RLP · 8월 1일) · ¶13("remained present and callable" · "repurposed a flag") · ¶14(2003 · 2005 · "did not retest") · ¶15(7월 27일 · 단계 배포 · 한 대 누락 · 두 번째 기술자 · 서면 절차) · ¶16 · ¶17("approximately 45 minutes" · "realized a $460 million loss") · ¶19(8:01 · "Power Peg disabled" · 97통 · 경보로 설계하지 않음) · ¶21(나가는 주문 대조 없음 · 개장 경매 주문) · ¶25(33 Account) · ¶26 · ¶27("This action worsened the problem") · ¶41("simple double-check" · BNET · 2003년에 남기기로) · ¶42 · IV절의 열흘 · 1,200만 달러 · "without admitting or denying the findings".
- Knight 보도자료(EDGAR 8-K 첨부 99.1 의 Internet Archive 사본을 오늘 받음): 제목 · "realized pre-tax loss of approximately $440 million".
- Cloudflare 상세 글(오늘 받음): 13:31 · 13:37 · 13:42("deployed a minor change to the rules for XSS detection via an automatic process" · "With the tests passing, TeamCity automatically began deploying the change at 13:42") · "Three minutes later" · 14:00 · 14:02 · 14:07 · 14:09 · 14:52 · "27 minutes" · "lost 80% of our traffic" · 476건 · 3시간에 1건 · 초당 약 350건 · p99 2.29s · "more than 180 cities" · "haven't had a global outage for six years" · "specifically allows" · "by design" · "simulate" · "correctly" · 취약점 열하나의 차례와 내용 · 후속 조치(3,868 · 7월 19일 · 7월 31일) · DOG · PIG · Canary 셋 · "hours or days" · 부록의 Thompson 1968.
- Cloudflare 당일 글: "For about 30 minutes" · "At its worst traffic dropped by 82%" · "Update at 2009 UTC" · 1402 · 1409 · 1452.
- 실험 A 를 손으로 다시 셈: 212건을 여덟 대에 돌려 나누면 27 · 27 · 27 · 27 · 26 · 26 · 26 · 26 → 새 판 81 × 4 + 78 × 4 = 636 · A2 = 636 − 78 + 26,000 = 26,558(약 41.8배) · A3 = 212,000 · B2 = 558. 실험 B 의 배율(2.66 → 19.5 · 3.50 → 27.97 · 2.49 → 19.1 · 6.11 → 48.8초)은 7.4 ~ 8.0배라 "약 7 ~ 8배"와 맞고, RE2J 의 가장 큰 값이 3,385us 라 "3.5ms 이하"와 맞는다. 정규식 시간 실험과 실험 C 는 다시 돌리지 않았다.
- 다른 글을 가리키는 자리: `testing/21` 의 장애 4 · `reliability/53` 의 사건 4 가 CrowdStrike 이고, `reliability/24` 의 장애 1 이 Knight · `reliability/04` 에 F-17 이 있다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 합계와 검사

- 고침: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 2. 제안 0 · 확인하지 못함 2.
- 질문의 글(`1-question.md`)은 고치지 않았다.
- 제목 줄의 diff 0 · 질문 수(9 · 10 · 9 · 10 · 10)와 정답 수가 앞과 같음 · 파일 목록 같음.
- 검사: 검사기 테스트 335 OK · 동기화 스크립트 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 생성 문서 일치.

### 다음 묶음이 알아야 할 것(묶음 04 뒤)

- law.go.kr 의 법령 본문은 `법령/<이름>` 쪽에서 `lsiSeq` · `efYd` 를 읽어 `lsInfoR.do` 에 POST 로 보내면 받아진다(행정규칙은 `행정규칙/<이름>` 쪽의 `admRulSeq`). 시행령은 타법개정으로 번호와 시행일이 자주 바뀐다 — 글의 "조회 날짜"가 붙은 판은 인용한 조문의 개정 표시가 그대로인지를 본다.
- 색인 글(19)은 leaf 의 「장애 시나리오」 제목을 스크립트로 다시 뽑아 `NN-k` 와 맞추고, 옮겨 온 수치는 leaf 의 지금 글과 글자로 대조하면 빨리 끝난다. 어긋남은 leaf 의 "현상" 문장과 실험 출력의 수가 한 칸에 섞인 곳 · 앞 묶음이 leaf 를 고친 뒤 색인에 남은 옛 문장에서 나왔다.
- `cs/engineering/development-standards/legal-standards/` (17 의 원본)는 신고 조항을 제34조 ③ 으로 적는다. 현행은 ④ 다 — 17 이 이미 밝혀 둔 차이이고, 그 글은 이 영역 밖이라 손대지 않았다.
