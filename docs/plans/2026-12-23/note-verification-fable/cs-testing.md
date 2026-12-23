# cs/testing — 학습 글 검증 기록

- 무엇을: `cs/testing/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 묶음의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처의 원문을 `curl` · `gh api` 로 받아 글자 그대로 대조했다(받은 날 2026-12-23). 실험은 다시 돌리지 못했다(이 PC 의 Java 는 8 이고 Docker 는 쓰지 않는다) — 실험 출력과 그 아래의 표 · 관찰 줄 · 정답의 수를 서로 읽어 맞춰 보고, 금액 계산은 손으로 다시 했다.
- 고친 것: 명세의 "바로 고친다"에 드는 것만. 제목 · 질문 번호 · 질문의 글 · 파일 이름은 그대로다. 받아 둔 원문은 저장소에 싣지 않았다.

## 묶음 01 (2026-12-23) — 01 ~ 05

대조한 출처(모두 2026-12-23 에 받음):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| 『Software Engineering at Google』 11장 <https://abseil.io/resources/swe-book/html/ch11.html> | `ch11.html` · `.txt` | GWS 이야기의 두 문장(80% · "dropped by half" · 변경 수가 기록적) · 이득 여섯 항목 · 비욘세 규칙 · 크기와 범위의 정의 · small · medium · large 의 제약 · 범위 셋 · 80/15/5 와 "very rough guideline" · 다른 균형을 허용하는 대목 · 아이스크림 콘 · 모래시계와 그 원인 · 1% · 0.15% · 자동 재실행의 맞교환 · 커버리지(실행만 잰다 · small 에서만 · 바닥과 천장 · 대신 물을 셋) · "The Limits of Automated Testing" |
| 같은 책 12장 <https://abseil.io/resources/swe-book/html/ch12.html> | `ch12.html` · `.txt` | brittle test 의 정의 · "automated test suite … a bit of a stretch" · 변경 네 종류와 "typically" · Test via Public APIs · "how a system arrived at its result" · 각주 6(arrange · act · assert) · 절 이름 다섯 |
| 같은 책 13장 <https://abseil.io/resources/swe-book/html/ch13.html> | `ch13.html` · `.txt` | Prefer Realism Over Isolation · "difficult to scale" · 실제 구현을 고르는 세 기준 · faking · stubbing · interaction testing · "With stubbing, there is no way to ensure …" · Fakes Should Be Tested · Fake 는 실제 구현을 가진 팀이 · "Prefer to perform interaction testing only for state-changing functions" · Avoid overspecification |
| Fowler "TestPyramid" <https://martinfowler.com/bliki/TestPyramid.html> | `fowler-pyramid.*` | 날짜(2012-05-01) · Cohn 2009 · "brittle, expensive to write, and time consuming to run" · "a missing or incorrect unit test" |
| Fowler "Mocks Aren't Stubs" <https://martinfowler.com/articles/mocksArentStubs.html> | `fowler-mocks.*` | 처음 낸 날과 고친 날(2004-07-08 · 2007-01-02) · 다섯 더블의 정의 · 고전파 · mockist 의 원칙 두 문장 · Detroit / London · need-driven · middle-out · Object Mother · "a ripple of failing tests" · "more coupled to the implementation of a method" · Tell Don't Ask · role interface · collecting parameter · 저자의 입장 문장 |
| xunitpatterns.com 의 Test Double · Test Stub · Test Spy · Mock Object · Fake Object · Dummy Object · Four-Phase Test | `xunit-*.html` · `.txt` | 책의 쪽 번호 일곱(522 · 529 · 538 · 544 · 551 · 728 · 358) · 스턴트 대역의 비유 · "replace the real DOC (not the SUT!)" · 세 패턴의 요약 문장 · 네 단계의 이름 |
| Khorikov "False positives vs. flaky tests" <https://khorikov.org/posts/2020-02-11-false-positives-flaky-tests/> · "When to Mock" <https://enterprisecraftsmanship.com/posts/when-to-mock/> | `khorikov-fp.*` · `khorikov-whentomock.*` | 거짓 양성 · 회귀 방지 · 리팩터링 내성의 정의 문장 · flaky 는 유지보수성 쪽 · 날짜(2020-04-15) · mock 과 stub 의 두 갈래 · "never assert interactions with stubs" 와 그 까닭 문장 · 관리형 · 비관리형 의존 |
| Manning livebook 2 · 3 · 4장(무료로 보이는 앞부분) | `livebook-ch{2,3,4}.*` | 장 · 절의 제목(2.1 ~ 2.4 · 3.1 ~ 3.6 · 4.1 ~ 4.5) · 2.1 의 세 속성 문장. 본문은 유료라 열지 못했다 |
| 2차 요약 — talon.one · binaryphile · gniemann · dzx.fr · olano.dev · srikanth.sastry.name | `talon.*` · `binaryphile.*` · `gniemann.*` · `dzx.*` · `olano.*` · `srikanth.*` | 글이 "2차 요약에서 확인"이라고 적은 대목 일곱이 그 글들에 있는지(곱셈 가치 · "non-negotiable" · 첫째와 셋째 사이의 균형 · "immediate connection to the client's goals" · "mutable dependencies, including classes of your own" · "replace unmanaged dependencies by mocks" · "The more the test is coupled …") |
| Freeman 외 "Mock Roles, not Objects" <https://jmock.org/oopsla2004.pdf> · GOOS 차례 <https://growing-object-oriented-software.com/toc.html> | `oopsla2004.pdf` · `.txt` · `goos-toc.*` | 저자 넷 · 참고문헌 [10] 이 Endo-Testing 임 · 8장의 제목과 절 둘 |
| Mockito 소스(`gh api` · 태그 v5.18.0 · v5.24.0) | `mockito-*.java` | `Reporter` 의 "Wanted but not invoked:" · "No interactions wanted here:" · `DefaultMockitoConfiguration` 이 `ReturnsEmptyValues` 를 돌려줌 · `ReturnsEmptyValues` javadoc · `Mockito` javadoc 13절의 "*does not* delegate …" · `MockitoExtension` 기본 생성자와 `MockitoSettings.strictness()` 의 `STRICT_STUBS` · `Strictness` javadoc |
| Kent Beck "Canon TDD" <https://newsletter.kentbeck.com/p/canon-tdd> | `canon-tdd.*` | 날짜(2023-12-11) · 다섯 단계의 문장 · 두 설계 결정 · 실수 여덟 문장 · 옛 주소가 지금도 새 주소로 넘어감(301) |
| 『TDD by Example』 Pearson 견본 PDF · 독자 노트(stanislaw.github.io) | `tddbe-sample.pdf` · `.txt` · `stanislaw.*` | 장 번호와 쪽(25장 123 · 28장 151 · 32장 193) · 색인의 쪽(Fake It 151–153 · One to Many 155–156 · Test Lists 126–127 · Evident Data 130–131 · deleting tests 198) · "As soon as I get unexpected red bar …" |
| PostgreSQL 17 문서 7.5 · Maven Surefire "Using JUnit 5 Platform" | `pg17-order.*` · `surefire-junit.*` | "NULLS FIRST is the default for DESC order" · "Filtering by Tags" 와 `groups` · `excludedGroups` |

손으로 다시 계산한 것: 05 의 9,005 × 0.9 = 8,104.5(정수 연산 8,104 · HALF_UP 8,105) · 55 × 0.9 = 49.5(49 · 50) · 02 · 04 의 B4(100,000 − 100,000 × 100 / 100 = 0) · 실험 표의 합(02 의 D 3개 · 3건, 04 의 L 2개 · 3건, 커밋 12개 · 빨강 넷 · 목록 다섯).

### 01-why-test-and-pyramid

본 것: `2-summary.md` 265줄 · `1-question.md` 18줄 · `3-answer.md` 92줄. 사실 · 낡음은 문제 없음(11장의 인용과 크기 표 · 범위 정의 · 수치, Fowler 의 인용 둘, PostgreSQL · Surefire 문서의 대목이 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:31 | 질문정답 | "두 번째처럼 small이면서 범위가 넓은 테스트가 가능하고" → "… 범위가 단위보다 넓은(중간) 테스트가 가능하고" | 바로 위의 표와 정리 글의 그림은 이 테스트의 범위를 "중간"으로 적는다. 정리 글에서 "넓은 범위"는 E2E 를 가리키는 말이라 정답 안에서 어긋났다 | 고침 |
| `2-summary.md`:234 | 질문정답 | 장애 4 의 대처에 한 문장 더함 — "SWE@G 11장은 '의존의 깨지는 변경을 잡을 수 있나', '테스트가 안정적이고 믿을 만한가'도 함께 묻는다." | 정답 9 가 대는 셋 가운데 둘이 정리 글에 없었다. 11장 "A Note on Code Coverage": "Do you have confidence that everything your customers expect to work will work? Do you feel confident you can catch breaking changes in your dependencies? Are your tests stable and reliable?" | 고침 |
| `3-answer.md`:43 | 이해 | "(사실 점검 재실행: small 2.7~3.2초 …)" → "(같은 날 다시 3회 돌렸을 때: small 2.7~3.2초 …)" | "사실 점검 재실행"은 글을 쓰던 때의 작업 낱말이라 읽는 사람이 뜻을 알 수 없다. 정리 글 154줄의 말("같은 날 같은 코드를 다시 3회 돌렸을 때")에 맞췄다 — 수치는 그대로 | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:31 "… 가 꼽는 이득(원문 항목: …)." → "… 가 꼽는 이득은 여섯이다(원문 항목: …)."(서술어가 없던 문장 · 원문 항목이 여섯임은 11장에서 확인).

갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 02-good-unit-tests

본 것: `2-summary.md` 304줄 · `1-question.md` 18줄 · `3-answer.md` 91줄. 사실 · 질문정답 · 낡음은 문제 없음(12장 · 13장의 인용, Khorikov 블로그의 정의 셋, xunitpatterns 의 네 단계와 358쪽, Mockito 5.18 의 두 문구, 2차 요약 다섯의 대목이 글과 같다. 실험 출력과 표 · 관찰 · 정답 4 ~ 6 의 수가 서로 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:298 | 이해 | 근거 목록에 한 줄 더함 — Khorikov "When to Mock"(2020-04-15)과 주소 | 본문 231줄 · 253줄이 이 글을 근거로 드는데 목록에 없었다. 글을 열어 관리형 · 비관리형 의존의 대목과 날짜를 확인했다 | 고침 |
| `2-summary.md`:300 | 이해 | 2차 요약 줄에 olano.dev 요약과 주소를 더함 | 본문 76줄이 "2차 요약(olano.dev)"의 인용이라 적는데 주소가 어디에도 없었다. 그 글에 인용 문장이 글자 그대로 있다 | 고침 |
| `2-summary.md`:45 · 54 · 58 · 76 | 확인하지 못함 | Khorikov 책 4장 본문에 기대는 네 대목(곱셈 가치 · 4.4절의 예 · "non-negotiable" · "The more the test is coupled …")은 글이 이미 `[?]` 나 "직접 확인하지 못했다"로 적어 두었다 | livebook 은 장 머리와 절 제목까지만 무료다. 2차 요약에 그 대목이 있는 것까지만 확인했다 — 표시는 그대로 둔다 | 확인하지 못함 |

문장 다듬기: 2줄 — `2-summary.md`:18 "늘어나는 테스트 묶음의 실패를 훑느라 테스트 유지가 팀 시간의 점점 큰 몫을 먹는다" → "계속 커지는 테스트 묶음에서 늘어나는 실패를 하나씩 살피느라 팀 시간에서 테스트 유지가 차지하는 몫이 갈수록 커진다"(12장의 "a larger and larger proportion of the team’s time … an increasing number of failures in an ever-growing test suite"를 옮긴 문장) · :54 "앞의 세 기둥은 서로 당긴다." → "앞의 세 기둥은 하나를 올리면 다른 쪽이 내려가기 쉽다."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 2 · 구조 제안 0 · 확인하지 못함 1.

### 03-test-doubles

본 것: `2-summary.md` 383줄 · `1-question.md` 19줄 · `3-answer.md` 98줄. 사실 · 질문정답 · 낡음은 문제 없음(Fowler 의 다섯 정의, xunitpatterns 의 요약 문장 셋과 쪽 번호 여섯, Khorikov "When to Mock"의 정의와 인용 둘, 13장의 인용과 절 이름, GOOS 8장의 절 이름, Mockito 5.24.0 소스의 다섯 군데가 글과 같다. Mockito 의 설명은 5.24.0 으로 판을 밝혀 두어 낡지 않는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:206 | 이해 | "통과했다(사실 점검 재실행, 같은 환경)." → "통과했다(같은 환경에서 따로 돌려 확인)." | 작업 낱말 — 읽는 사람이 뜻을 알 수 없다. 결과는 그대로 | 고침 |
| `2-summary.md`:377 | 이해 | "실험 목록(코드는 scratchpad `ts/03/doubles`, 고친 판은 `ts/03/doubles-fixed`)" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다)" | 이 저장소에 없는 자리를 가리킨다(따라가 볼 수 없다) · `cs/README.md` 5절(진행 기록은 cs 밖) | 고침 |
| `2-summary.md`:382 | 이해 | "D(사실 점검 재실행): …" → "D(C를 확인하려고 따로 돌린 것): …" | 위와 같음 | 고침 |
| `2-summary.md`:383 | 이해 | "E(2차 리뷰 판정 재현, scratchpad `ts/adj-03/spy`): …" → "E(`spy()`의 복사 확인): …" | 위와 같음 | 고침 |
| `2-summary.md`:83 (3절의 표 · Mockito 줄) | 구조 | 표의 한 칸에 문장 여섯이 들어 있다(`verify` 가 Test Spy 에 가깝다는 것과 `spy()` 가 복사본이라는 것). 안: 표에는 "하나의 객체가 stub 도 mock 도 된다"만 남기고 나머지 둘은 표 아래 목록으로 내린다 | 표의 칸이 길어 화면에서 읽기 어렵다. 내용은 5절과 적용 2절에 다시 나온다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 04-classical-vs-london

본 것: `2-summary.md` 234줄 · `1-question.md` 18줄 · `3-answer.md` 91줄. 사실 · 질문정답 · 낡음은 문제 없음(Fowler 의 인용 다섯과 논쟁의 축, Khorikov 2.1 의 문장과 절 제목, 13장의 "difficult to scale", OOPSLA 2004 논문의 저자와 참고문헌 [10], GOOS 8장, Mockito 5.18.0 의 기본 응답 경로가 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:140 | 이해 | 표의 줄 이름 "버그 1건당 빨강 개수" → "잡은 버그 1건당 빨강 개수" | 바로 위 출력에서 L 은 B4 에 빨강이 0개다(`B4 L 통과=6 실패=0`). "1~2개"는 잡은 세 건(B1 1 · B2 2 · B3 1)에만 맞는다. C 는 네 건을 다 잡아 1 ~ 4개 그대로 | 고침 |
| `2-summary.md`:134 | 구조 | 변경 여섯(R1 ~ B4)의 풀이가 출력 블록과 실패 메시지 뒤에 온다. 안: 풀이 줄을 출력 블록 앞(109줄의 실험 표시 위)으로 올린다 | 02 를 읽지 않은 사람은 출력을 먼저 보고 나서야 R2 · B4 의 뜻을 안다 | 제안 |
| `3-answer.md`:83 | 확인하지 못함 | "실제 라이브러리로 일으키기 어려운 동작을 흉내 낼 때 같은 예외를 GOOS 가 두는지"는 글이 이미 `[?]` 로 적어 두었다 | GOOS 는 차례만 공개되어 있어 8장 본문을 열지 못했다 — 표시는 그대로 둔다 | 확인하지 못함 |

문장 다듬기: 2줄 — `2-summary.md`:7 "기준 없이 섞으면 두 단점을 다 얻는다." → "기준 없이 섞으면 양쪽의 단점을 다 떠안는다." · :200 "mock을 늘리면 장애 1·2를 산다." → "mock을 늘리면 위의 장애 1·2를 불러온다."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 2 · 구조 제안 1 · 확인하지 못함 1.

### 05-tdd

본 것: `2-summary.md` 298줄 · `1-question.md` 19줄 · `3-answer.md` 70줄. 사실 · 질문정답 · 낡음은 문제 없음(Canon TDD 의 다섯 단계 · 두 설계 결정 · 실수 문장 여덟과 날짜, 견본 PDF 의 장 번호와 색인 쪽, 독자 노트의 인용이 글과 같다. 커밋 기록 · 단계별 결과 표 · 관찰 · 정답의 수가 서로 맞고 금액 계산이 맞다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:295 | 이해 | "실험 목록(코드는 scratchpad `ts/03/tdd`, 별도 git 저장소)" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다 — 별도 git 저장소에서 돌렸다)" | 03 과 같은 까닭(이 저장소에 없는 자리) | 고침 |
| `2-summary.md`:190 | 확인하지 못함 | 『TDD by Example』 198쪽의 "deleting tests" 본문은 글이 이미 `[?]` 로 적어 두었다 | 견본 PDF 에는 차례 · 1장 · 색인만 있다. 색인의 "deleting tests, 198"과 32장이 193쪽에서 시작함까지만 확인했다 — 표시는 그대로 둔다 | 확인하지 못함 |
| `3-answer.md`:34 | 확인하지 못함 | 정답 4 의 Obvious Implementation 예 `sum += unitPrice * quantity` 와 정리 글 그림의 `sum += price * qty;` 가 이름이 다르다 | 실험 코드가 저장소에 없어 어느 쪽이 실제 코드인지 알 수 없다. 뜻은 같아 고치지 않았다 | 확인하지 못함 |

문장 다듬기: 1줄 — `2-summary.md`:134 "목록 항목이 이미 일반화된 구현에 덮였다." → "이미 일반화된 구현이 이 목록 항목까지 덮고 있었다."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 01 의 합과 확인

- 본 줄: 2,018줄(다섯 주제의 세 파일씩 · `metadata.md` 는 빼고 셈).
- 갈래별 합: 사실 0 · 질문정답 2 · 낡음 0 · 이해 9 · 문장 6 · 구조 제안 2 · 확인하지 못함 4. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제 다섯 모두 `git diff origin/main` 에 제목 줄 변경 0 · 질문 수(9 · 9 · 10 · 9 · 10)와 정답 제목 수가 앞과 같음 · 파일 목록 같음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 검사기 테스트 335개 · 동기화 스크립트 테스트 35개 통과 · `gen_area_readme.py --check` 통과.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 인용이 많고 거의 다 맞았다. 고칠 것은 사실보다 **작업 낱말이 남은 곳**에서 나온다 — "사실 점검 재실행" · "2차 리뷰 판정 재현" · "scratchpad `ts/…`" 꼴이 실험 목록과 괄호 안에 남아 있다(06 ~ 21 에도 같은 꼴이 여러 군데 보인다). 결과는 건드리지 말고 낱말만 풀어 쓴다.
- 02 · 04 와 같은 주문 코드 실험(R1 · R2 · B1 ~ B4)을 06 뒤의 글도 가리킬 수 있다 — 출력 아래 표의 줄 이름과 수를 출력과 하나씩 맞춰 본다(04 의 "버그 1건당"처럼 못 잡은 건이 빠진 범위).
- 이미 받아 둔 원문(SWE@G 11 ~ 13장 · Fowler 둘 · xunitpatterns 일곱 · Khorikov 둘 · Mockito 5.18.0 / 5.24.0 소스 · Canon TDD)을 다시 쓸 수 있다. Khorikov 책 · GOOS · 『TDD by Example』 본문은 열리지 않는다 — 글의 `[?]` 는 그대로 둔다.

## 묶음 02 (2026-12-23) — 06 ~ 10

새로 대조한 출처(모두 2026-12-23 에 받음 · 묶음 01 에서 받아 둔 SWE@G 11 · 13장, GOOS 차례도 다시 썼다):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| Dan North "Introducing BDD" <https://dannorth.net/blog/introducing-bdd/> | `north-bdd.*` | 블로그 날짜(2006-09-20) · "first appeared in Better Software magazine in March 2006" · Given-When-Then 틀 세 줄 · 절 제목 "Acceptance criteria should be executable" · "BDD provides a “ubiquitous language” for analysis" |
| GOOS 차례 <https://growing-object-oriented-software.com/toc.html> | `goos-toc.*` | 06 이 드는 장 · 절 이름 열(1 · 2 · 4 · 5 · 6 · 8 · 10장) |
| ISTQB CTFL Syllabus v4.0.1 <https://astqb.org/assets/documents/ISTQB_CTFL_Syllabus_v4.0.1.pdf> | `ctfl401.pdf` · `.txt` | 4.2.1(같게 처리 · 분할당 하나 · 겹치지 않고 비어 있지 않음 · 무효 분할도 커버리지 항목 · Each Choice) · 4.2.2(순서 있는 분할 · 2값 / 3값 · `x ≤ 10` 대 `x = 10` 예) · 4.2.3("–" · "N/A" · 실현 가능한 열 · 지수 증가 · 최소화와 위험 기반) · 4.2.4(상태표가 금지 전이를 빈칸으로 · 세 기준 · 결함 가림 · "most widely used" · "minimum requirement for mission and safety-critical software") |
| ISTQB CTAL-TA Syllabus v4.0 <https://astqb.org/assets/documents/ISTQB-CTAL-TA-Syllabus-v4.0-EN-4.pdf> | `ctalta40.pdf` · `.txt` | 3.1.2 — interaction failures · base choice · pairwise · "finding a minimal set … is generally difficult" · 손으로 더하는 조합 · "about 97% of failures are caused by only one or two interacting conditions" |
| Kuhn · Wallace · Gallo, IEEE TSE 2004(NIST 프리프린트) | `kuhn2004.pdf` · `.txt` | 리콜 342건 가운데 109건 · Table 1 의 2-way 줄(97 · 76.1 · 70.3 · 93.3) |
| JUnit 5.13.4 User Guide · javadoc <https://docs.junit.org/5.13.4/user-guide/> | `junit5134-ug.*` · `junit5134-random.*` · `junit5134-repeated.*` | 절 번호(2.11 · 2.16 · 2.21 · 2.22 · 2.22.2) · "deterministic but intentionally nonobvious" · "true unit tests typically should not rely on the order" · 순차 실행이 기본이고 병렬은 5.3 부터 · `@ResourceLock` · `failureThreshold`(5.10 부터 · 기본 `Integer.MAX_VALUE`) · `MethodOrderer.Random` 의 기본 시드와 `CONFIG` 로그 · 설정 키 · `#writing-tests-parameterized-tests` 닻 |
| SWE@G 14장 <https://abseil.io/resources/swe-book/html/ch14.html> | `ch14.*` | 저자 · Fidelity 의 정의 · Unfaithful doubles · Configuration issues · Hermeticity · "Often these two factors are in direct conflict" · 절 이름 둘 · "Lower internal system timeouts and delays" |
| Fowler "IntegrationTest" · "Eradicating Non-Determinism in Tests" | `fowler-integration.*` · `fowler-nondeterminism.*` | 날짜(2018-01-16 · 2011-04-14) · 좁은 · 넓은 통합 테스트의 정의 · 격리의 상한 예(8개 · 한 주) · Mingle 팀이 격리 스위트를 다음 단계에서 돌린 대목 |
| Testcontainers for Java 문서 넷 · moby-ryuk README · 저장소(2.0.5 · 1.21.4 의 클래스 자리 · Maven Central 의 두 pom) | `tc-junit5.*` · `tc-dind.*` · `tc-config.*` · `tc-kafka.*` · `moby-ryuk-README.md` | static / 인스턴스 필드의 수명 · "only been tested with sequential test execution … unsupported" · Ryuk 의 설명 문장 · `TESTCONTAINERS_RYUK_DISABLED` · `TESTCONTAINERS_HOST_OVERRIDE` 와 기본 게이트웨이 · `RYUK_RECONNECTION_TIMEOUT` 10s · `KafkaContainer("apache/kafka-native:3.8.0")` · 2.x 의 모듈 이름과 패키지 |
| H2 Features · PostgreSQL 17 문서 3.4 · 부록 A | `h2-features.*` · `pg17-tx.*` · `pg17-errcodes.*` | "only a small subset of the differences" · PostgreSQL 모드의 권장 URL · "ON CONFLICT DO NOTHING is supported" · "ROLLBACK TO is the only way to regain control …" · 오류 코드 넷 |
| Spring Boot 소스(`gh api` · v3.3.0 · v3.4.0 · v4.1.1) · 참조 문서 둘 | `sb-ACTD-*.java` · `sb-tc.*` · `sb-testing.*` | `replace` 기본값(`ANY` → `NON_TEST`) · `NON_TEST` 가 테스트 DB 로 보는 연결 셋 · v4.1.1 의 파일 자리 · "connection details take precedence" · `@DynamicPropertySource` · 컨텍스트 캐시 경고 · "If an embedded database is available on the classpath" |
| Luo 외 FSE 2014 <https://mir.cs.illinois.edu/lamyaa/publications/fse14.pdf> | `luo-fse14.pdf` · `.txt` | 201 · 51 · 161 · 74 / 32 / 19 와 백분율 · F.2 · F.3 · F.4 · F.6 · F.8 · F.10 · F.12 · 절 번호(3.1 · 3.1.3 · 3.1.4 · 3.2 · 4.2.1 · 4.2.3 · 5.1.1 · 5.2) · 126 / 23 · 순서 의존의 출처 3 / 6 / 10 · 42 / 74 와 23 / 42 · sleep 수정의 60% · 네트워크 60% / 40% · Java 6 → 7 · TAP 의 160만 · 7.3만(4.56%)과 개인 교신 각주 |
| Micco, Google Testing Blog 2016-05-27 | `micco2016.*` | 1.5% · 16% · 84% · 정의 문장 · 3번 연속 · 15분 / 45분 · "could easily mask a real race condition" · 격리하며 버그 등록 |
| Maven Surefire "Rerun Failing Tests" | `surefire-rerun.*` | 통과하거나 횟수가 다할 때까지 · flaky 로 세고 빌드는 성공 · `Flakes: 1` · 3.0.0-M6 부터 `failOnFlakeCount` |
| Awaitility 문서 <https://www.awaitility.org/docs/usage/defaults/> · 옛 위키 | `awaitility-defaults.*` · `awaitility-usage.*` | 기본 상한 10초 · 폴링 간격 100ms · 옛 위키의 Defaults 절이 "Moved to www.awaitility.org/docs/usage/defaults/" 로 바뀜 |
| Java SE 21 javadoc — `Clock` · `ScheduledExecutorService` · `ConcurrentHashMap` | `java21-*.{html,txt}` | 인용 문장 일곱("The primary purpose …" · "Best practice …" · "always returns the same instant" · "The main use case for this is in testing" · "All implementations must be thread-safe" · "Subsequent executions are suppressed" · "The entire method invocation is performed atomically") |
| jcstress README · Lincheck README(`gh api`) | `jcstress-README.md` · `lincheck-README.md` | jcstress 의 한 줄 소개 · Lincheck 의 스트레스 / 제한된 모델 체킹 · linearizability by default · 재현 가능한 실행 흔적 · "Lincheck 3.0 Changes" |

실험은 다시 돌리지 못했다(Java 21 · Docker 가 필요하다). 대신 출력과 표 · 관찰 · 정답의 수를 서로 맞춰 보고, 계산으로 확인되는 것은 다시 계산했다: 06 의 테스트 수(1 + 3 + 1 + 3 + 2 = 10 · 실패 2 · 경로 변경 뒤 3 + 1 + 2 = 6) · 07 의 값 쌍 89 · 세 값 조합 261 · 하한 12 · 8 / 41,001 ≈ 0.02% · 결정 테이블 6열 · `@CsvSource` 의 12번째 줄 · 09 의 161 − 74 − 32 − 19 = 36 · 시드별 실패 줄의 1 이 12개 · 다섯 번의 범위(0 ~ 4 · 8 ~ 15 · 30 ~ 32) · 0.5⁴ = 1/16 · log₂200 ≈ 7.6 · 10 의 `plusMonths(1)` 이 어긋나는 2026년의 7일 · 뉴욕의 DST 전날 이틀 · 만료 판정 세 변형의 결과 · 백오프의 마감 시각(100 · 300 · 700ms) · 배율 일곱(1.76 ~ 3.38) · 169 ~ 243 / 2000 = 8 ~ 12% · C(20, 10) = 184,756 · 말일 보정 테스트 네 줄.

### 06-outside-in-tdd-and-acceptance-tests

본 것: `2-summary.md` 312줄 · `1-question.md` 19줄 · `3-answer.md` 73줄. 사실 · 낡음은 문제 없음(GOOS 의 장 · 절 이름 열과 North 글의 인용 · 날짜가 글과 같다. 실험 A · B 의 출력과 표 · 관찰 · 정답 5 · 6 의 수가 서로 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:47 | 질문정답 | "같은 경로 변경에서 3개 모두 … 실패했다" → "경로를 다시 바꿨을 때(`/v3/accounts`) 3개 모두 … 실패했다" | 정리 글의 실험 B 에서 개선 드라이버는 `/v2/members` 가 아니라 서버 경로를 다시 `/v3/accounts` 로 바꾼 실행에서 셋 다 실패했다 — "같은 경로 변경"은 어긋난다 | 고침 |
| `2-summary.md`:309 | 이해 | "실험 목록(코드는 scratchpad `ts/03/outside`, 개선 드라이버는 `ts/03/outside2`, 조립 실수 원본은 `outside/App.java.buggy.txt`)" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다)" | 이 저장소에 없는 자리를 가리킨다 · `cs/README.md` 5절 | 고침 |
| `2-summary.md`:52 · 69 · 71 | 확인하지 못함 | GOOS 본문에 기대는 세 대목(1장의 두 루프 그림 · 4장의 Walking Skeleton 정의 문장 · 낱말의 유래가 Cockburn)은 글이 이미 `[?]` 나 "책 본문은 열지 못했다"로 적어 두었다 | GOOS 는 차례만 공개되어 있다 — 표시는 그대로 둔다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 07-test-design-techniques

본 것: `2-summary.md` 338줄 · `1-question.md` 19줄 · `3-answer.md` 94줄. 사실 · 질문정답은 문제 없음(CTFL 4.2.1 ~ 4.2.4 와 CTAL-TA 3.1.2 의 대목, Kuhn 외의 Table 1 이 글과 같다. CTFL 은 지금도 v4.0.1 이 걸려 있다. 실험 출력 · 관찰 · 정답 3 · 6 · 7 의 수가 서로 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:334 | 낡음 | "JUnit 5 User Guide … <https://junit.org/junit5/docs/current/user-guide/#writing-tests-parameterized-tests>" → "JUnit 5.13.4 User Guide … <https://docs.junit.org/5.13.4/user-guide/#writing-tests-parameterized-tests>" | 옛 주소는 지금 `docs.junit.org/current/` 를 거쳐 6.1.3 의 개요 쪽으로 넘어가 닻이 닿지 않는다(301 → 302 → 301). 5.13.4 의 사용자 안내서에 그 닻이 있고, 이 글의 실험이 5.13.4 다 | 고침 |
| `2-summary.md`:29 | 이해 | "쿠폰 조건 `amount > 50000`을 `>=`로 써야 했는데 반대로 썼다." → "쿠폰 조건을 `amount >= 50000`으로 써야 했는데 `amount > 50000`으로 썼다." | `>` 는 `>=` 의 반대가 아니다 — 무엇을 잘못 썼는지가 문장에서 읽히지 않았다. 장애 1 의 원인 줄과 같은 내용 | 고침 |
| `2-summary.md`:74 · 152 · 246 | 이해 | 코드 주석의 `// scratchpad/ts/07/…/TechniquesExp.java 발췌` 꼴 셋 → 파일 이름만(`// TechniquesExp.java 발췌` · `// OrderTransitionTest.java 발췌` · `// ShippingTest.java`) | 이 저장소에 없는 자리 | 고침 |
| `2-summary.md`:335 | 이해 | "실험 목록(2026-10-03, 코드는 scratchpad/ts/07/)" → "실험 목록(2026-10-03, 실험 코드는 이 저장소에 싣지 않았다)" | 위와 같음 | 고침 |
| `2-summary.md`:338 | 이해 | "사실 점검 재실행(같은 환경, `--network none`) — …" → "같은 환경에서 다시 돌린 결과(`--network none`) — …" | 작업 낱말 — 결과는 그대로 | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:115 "조건(행)과 동작(행), 그리고 조건의 한 조합 = 한 열(규칙)로 업무 규칙을 적은 표." → "조건과 동작을 행에 두고, 조건의 조합 하나를 열 하나(규칙)로 두어 업무 규칙을 적은 표."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 6 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 08-integration-tests-real-dependencies

본 것: `2-summary.md` 350줄 · `1-question.md` 19줄 · `3-answer.md` 77줄. 사실 · 질문정답 · 낡음은 문제 없음(14장 · Fowler · Testcontainers 문서 넷 · moby-ryuk · H2 · PostgreSQL 17 · Spring Boot 소스 셋과 문서 둘이 글과 같다. 실험 출력과 표 · 정답 2 ~ 4 가 서로 맞는다). Spring Boot 참조 문서의 주소는 판이 없는 주소라 지금은 4.2.0 을 보여 준다 — 글이 드는 문장 넷은 4.2.0 에도 그대로 있고 글은 본 판(4.1.1)을 밝혀 두었으므로 그대로 둔다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:180 | 이해 | "점검 재실행에서는 3.920 s·0.084 s" → "다시 돌렸을 때는 3.920 s·0.084 s" | 작업 낱말 — 수치는 그대로 | 고침 |
| `2-summary.md`:212 | 이해 | "점검 재실행 2회는 postgres 3.02·3.32초 …" → "다시 돌린 2회는 postgres 3.02·3.32초 …" | 위와 같음 | 고침 |

문장 다듬기: 2줄 — `2-summary.md`:49 "밀폐성(hermeticity) 과 충실도가 서로 당긴다고 적는다." → "… 자주 정면으로 부딪친다고 적는다."(14장 "Often these two factors are in direct conflict." 를 옮긴 문장 — 묶음 01 의 02 에서 풀어 쓴 "서로 당긴다"와 같은 꼴) · :23 "방언·락·트랜잭션 의미가 다른 곳에서 운영에서만 실패한다." → "방언·락·트랜잭션 의미가 H2와 다른 자리에서는 운영에 가서야 실패한다."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 09-flaky-tests

본 것: `2-summary.md` 424줄(고친 뒤 425줄) · `1-question.md` 18줄 · `3-answer.md` 78줄. 사실은 문제 없음(Luo 외의 수와 절 번호, Micco 의 수 셋과 인용, 11 · 13 · 14장, Fowler, JUnit 5.13.4 의 기본값 넷, Surefire 문서가 글과 같다. 74 / 161 은 45.96% 지만 논문이 45% 로 적는다 — 글은 논문을 따른다. 실험 A ~ C 의 출력과 관찰 · 정답 3 ~ 5 의 수가 서로 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:351 | 질문정답 | 적용 4절에 한 줄 더함 — "격리한 테스트도 버려 두지 않는다. 격리 스위트로 계속 돌려 실패율을 보고 고쳐졌는지 확인한다(Fowler: 한 팀은 격리 스위트를 배포 파이프라인에서 건강한 테스트 바로 다음 단계에 두었다. 다만 대부분의 팀에는 주 파이프라인 밖에 두라고 권한다)." | 정답 7 의 셋째 조건("격리 스위트도 계속 돌리고 실패율을 측정")이 정리 글에 없었다. Fowler: "You should not abandon such tests" · "Our Mingle team puts its quarantine suite into the deployment pipeline one stage after its healthy tests." · "So for most teams I'd advise keeping the quarantined tests out of the main pipeline."(이 단서를 빼면 다음 줄의 "주 경로에서 뺌"과 어긋나 보인다) | 고침 |
| `2-summary.md`:421 | 낡음 | "Awaitility Usage(…) <https://github.com/awaitility/awaitility/wiki/Usage>" → "Awaitility Usage — Defaults(…) <https://www.awaitility.org/docs/usage/defaults/>" | 옛 위키의 Defaults 절은 지금 "Moved to www.awaitility.org/docs/usage/defaults/" 한 줄뿐이다. 새 쪽: "If you don’t specify any timeout Awaitility will wait for 10 seconds … By default the poll interval and poll delay are 100 milliseconds." | 고침 |
| `2-summary.md`:205 | 이해 | "사실 점검 재실행(같은 코드·같은 명령, 조건마다 3번 더, 2026-10-03): … 조건 판은 아홉 번 모두 0회였다." → "같은 코드·같은 명령으로 조건마다 3번 더 돌렸다(2026-10-03). … 신호를 기다리는 판은 아홉 번 모두 0회였다." | 작업 낱말 · "조건 판"은 글의 다른 곳에 없는 이름이다(다른 곳은 "신호를 기다리는 판") — 수치는 그대로 | 고침 |
| `2-summary.md`:206 · 208 | 이해 | "위 출력과 재실행을 합친 다섯 번" → "위 출력과 다시 돌린 것을 합친 다섯 번" · "재실행 포함" → "다시 돌린 것 포함" | 실험 C 에서 "재실행"은 Surefire 의 재시도를 가리킨다 — 같은 낱말이 두 뜻으로 쓰였다 | 고침 |
| `2-summary.md`:264 · 281 | 이해 | "(사실 점검 재실행에서는 …" → "(같은 명령으로 따로 다시 돌렸을 때는 …" · "(재실행 6번도 같음)" → "(따로 다시 돌린 6번도 같음)" | 위와 같음 | 고침 |
| `2-summary.md`:422 · 424 | 이해 | "실험 목록(코드: `scratchpad/ts/09/e09/`, 환경: …)" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다. 환경: …)" · "(사실 점검에서 각 3번 더)" → "(같은 명령으로 각 3번 더)" | 이 저장소에 없는 자리 · 작업 낱말 | 고침 |
| `3-answer.md`:37 · 45 | 이해 | "조건마다 2번 + 사실 점검 재실행 3번" → "조건마다 2번 + 같은 명령으로 3번 더" · "(사실 점검 재실행도 같은 결과)" → "(따로 다시 돌렸을 때도 같은 결과)" | 작업 낱말 | 고침 |
| `2-summary.md`:138 ~ 208 · 210 | 구조 | 실험 A 가 `MethodOrderer.Random` 과 시드를 쓰는데 그 둘의 풀이는 뒤의 "4. JUnit 5의 실행 순서와 병렬 실행"에 있다. 안: 4절을 실험 A 앞으로 올리거나, 실험 A 의 첫 목록에 "`MethodOrderer.Random` 은 시드로 메서드 순서를 섞는 JUnit 의 순서 정하기다(4절)" 한 줄을 둔다 | 읽는 차례에서 풀이가 쓰임보다 뒤에 온다 | 제안 |

문장 다듬기: 1줄 — `2-summary.md`:73 "스레드끼리 바람직하지 않게 얽힌다(…)" → "스레드들이 서로 끼어들어 원하지 않은 결과를 낸다(…)"(논문의 "interacting in a non-desirable manner" 를 옮긴 문장).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 9 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 10-testing-time-and-concurrency

본 것: `2-summary.md` 393줄(고친 뒤 395줄) · `1-question.md` 18줄 · `3-answer.md` 68줄. 사실 · 질문정답은 문제 없음(Java SE 21 javadoc 의 인용 일곱, 13 · 14장, jcstress README 가 글과 같다. 실험 A ~ E 의 출력과 표 · 관찰 · 정답 3 ~ 7 의 수가 서로 맞고, 날짜 · 조합 계산이 맞다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:214 | 낡음 | Lincheck 줄 끝에 한 문장 더함 — "3.0부터는 임의의 동시 코드를 시험하는 데 초점을 둔다. 코드를 `Lincheck.runConcurrentTest { ... }`로 감싸면 인터리빙을 탐색하고, 자료구조용 선언형 API도 그대로 있다(README의 "Lincheck 3.0 Changes"와 "Quick Start", 2026-12-23 확인)." | 지금의 README 머리: "Lincheck now focuses on testing arbitrary concurrent code still providing declarative API for testing concurrent data structures" · 빠른 시작이 `Lincheck.runConcurrentTest` 다. `runConcurrentTest` 는 2.39 소스에도 실험 표시(`@ExperimentalModelCheckingAPI`)로 있어, "3.0 부터 된다"가 아니라 "3.0 부터 초점을 둔다"로 적었다. 글의 앞 문장(자료구조 · 스트레스 / 모델 체킹 · linearizability by default · 실행 흔적)은 README 에 그대로 있어 두었다 | 고침 |
| `2-summary.md`:388 | 낡음 | Awaitility 의 주소를 09 와 같이 새 문서 쪽으로 | 09 의 줄과 같은 근거 | 고침 |
| `2-summary.md`:126 | 이해 | 3절의 그림 아래 용어 풀이 한 줄 더함 — "*가상 시간(virtual time)*: 실제로 기다리지 않고, 테스트가 시계 값을 직접 앞으로 돌려 만드는 시간의 흐름." | "가상 시간"이 절 제목 둘과 본문에 풀이 없이 쓰였다 · `cs/README.md` 3절(용어는 처음 나오는 자리 아래에서 푼다). 3절은 그림뿐이고 글이 없었다 | 고침 |
| `2-summary.md`:130 · 175 · 218 | 이해 | "범위는 집필 3번 + 사실 점검 재실행 4번, 총 7번" 셋 → "범위는 처음 3번 + 같은 명령으로 다시 돌린 4번, 총 7번" | 작업 낱말 — 수는 그대로 | 고침 |
| `2-summary.md`:244 | 이해 | "(같은 실행끼리 비교 — 집필: 213/78, …, 사실 점검 재실행: 173/92, …)" → "(… — 처음 3번: 213/78, …, 다시 돌린 4번: 173/92, …)" | 위와 같음 | 고침 |
| `2-summary.md`:149 · 393 | 이해 | "코드 `scratchpad/ts/adj-09/e10/TtlVariants.java`" 둘 → "`TtlVariants.java`" | 이 저장소에 없는 자리 | 고침 |
| `2-summary.md`:390 | 이해 | "실험 목록(코드: `scratchpad/ts/09/e10/TimeConc.java`, 실행: …, 집필 3번 + 사실 점검 재실행 4번)" → "실험 목록(실험 코드 `TimeConc.java`는 이 저장소에 싣지 않았다. 실행: …, 처음 3번 + 같은 명령으로 다시 4번)" | 위와 같음 | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:116 "고정 시계는 1년 365일을 밀리초 단위 시간에 훑게 해 준다." → "고정 시계를 쓰면 1년 365일을 밀리초 단위의 짧은 시간에 훑을 수 있다."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 8 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 02 의 합과 확인

- 본 줄: 2,300줄(다섯 주제의 세 파일씩 · `metadata.md` 는 빼고 셈).
- 갈래별 합: 사실 0 · 질문정답 2 · 낡음 4 · 이해 26 · 문장 5 · 구조 제안 1 · 확인하지 못함 1. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제 다섯 모두 `git diff origin/main` 에 제목 줄 변경 0 · 질문 수(10 · 10 · 10 · 9 · 9)와 정답 제목 수가 앞과 같음 · `1-question.md` 변경 없음 · 파일 목록 같음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 검사기 테스트 335개 · 동기화 스크립트 테스트 35개 통과 · `gen_area_readme.py --check` 통과.

### 다음 묶음이 알아야 할 것

- 묶음 01 의 말 그대로다 — 인용과 수는 거의 다 맞고, 고칠 것은 **작업 낱말**("사실 점검 재실행" · "집필 N번" · "scratchpad `ts/…`" — 본문의 괄호 · 코드 주석의 첫 줄 · 실험 목록)에서 나온다. 11 ~ 20 에도 같은 꼴이 남아 있다(여덟 파일). 실험 C 처럼 글 안에 Surefire 의 "재실행"이 따로 있으면 낱말이 두 뜻으로 겹치니 풀어 쓸 때 가려 쓴다.
- **옮겨 간 문서 주소**가 이 묶음의 새 꼴이다: 판 없는 JUnit 주소(`junit.org/junit5/docs/current/…`)는 6.x 로 넘어가 닻이 죽는다 — 글의 실험 판(5.13.4)의 주소로 · Awaitility 의 위키는 `www.awaitility.org/docs/usage/…` 로 옮겨 갔다 · Lincheck 은 3.0 에서 쓰임이 넓어졌다(11 뒤의 글이 Lincheck · Awaitility · JUnit 의 "current" 주소를 들면 같이 본다). Spring Boot 참조 문서의 판 없는 주소는 지금 4.2.0 이다.
- 받아 둔 원문에 SWE@G 14장 · Luo 외 · Micco · Fowler 둘 · JUnit 5.13.4 안내서 · ISTQB 둘 · Testcontainers 문서 · Java SE 21 javadoc 셋이 더해졌다 — 11(픽스처) · 12(테스트 냄새) · 20(증상 색인)이 같은 출처를 든다.

## 묶음 03 (2026-12-23) — 11 ~ 15

새로 대조한 출처(모두 2026-12-23 에 받음 · 앞 묶음에서 받아 둔 SWE@G 12장 · GOOS 차례 · JUnit 5.13.4 안내서도 다시 썼다):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| xunitpatterns.com 의 Fresh Fixture · Shared Fixture · Minimal Fixture · Standard Fixture · Creation Method · Erratic Test | `xunit-fresh-fixture.*` 등 여섯 | 인용 다섯("This defines the state …" · "brand-new test fixture" · "reuse the same instance" · "smallest and simplest" · "Intent Revealing Names") · 쪽 번호(311 · 317 · 302 · 305 · 415) · 변수 종류별 수명(지역 · 인스턴스 · 클래스) · "collisions" · Immutable Shared Fixture 를 먼저 고려 · "hang around" 와 Unrepeatable Test · Interacting Tests · Test Run War · Lonely Test · Erratic Test 의 정의 문장 |
| xunitpatterns.com 의 Test Smells · Obscure Test · Fragile Test · Slow Tests · Assertion Roulette · Conditional Test Logic · Test Code Duplication · Custom Assertion · Parameterized Test · Delegated Setup · Humble Object · Test-Specific Subclass | `xunit-test-smells.*` 등 열둘 | 세 갈래의 스멜 열다섯 · 스멜 여섯의 정의 문장과 Cause 목록 · 쪽 번호 열(186 · 239 · 253 · 224 · 200 · 213 · 474 · 607 · 411 · 695) · Mystery Guest · General Fixture · Eager Test · Overspecified Software 의 뜻 · "tests for our tests" · 패턴 다섯의 질문과 답 · Humble 변형 셋 · Feathers 의 원 글 안내. Test-Specific Subclass 페이지에는 쪽 안내가 없다 |
| Fowler "ObjectMother" <https://martinfowler.com/bliki/ObjectMother.html> | `fowler-objectmother.*` | 날짜(2006-10-24) · 정의 문장 · "coined on a Thoughtworks project" · "many tests will depend on the exact data in the mothers" · Schuh · Punke |
| Nat Pryce "Test Data Builders" <https://natpryce.com/articles/000714.html> | `pryce-builders.*` | 날짜(2007-08-27) · 빌더의 네 요소 · "commonly used or safe values" · "You can add constructor arguments without breaking tests at all" · "does not cope at all well with variation in the test data". 글이 적은 `http://www.…` 주소는 `https://www.…` 로 넘어간 뒤 TLS 오류로 열리지 않는다 |
| maven-surefire-plugin `test` 목표 문서 · Maven Central 의 판 목록 | `surefire-test-mojo.*` | `runOrder` 의 값 여섯과 기본값 · `runOrderRandomSeed`(3.0.0-M6) · "Since 3.6.0, alphabetical, reversealphabetical and random also sort the test methods inside each class for JUnit 5/6 tests" · "hourly was removed in 3.6.0" · 지금의 판 3.7.0 |
| Pact 문서 다섯(How Pact works · What is Pact good for · Matching · Can I Deploy · Pending pacts) | `pact-*.{html,txt}` | 소비자 테스트의 물음 문장 · "minimal expected response" · "without having to spin up the services together" · 제공자 상태 · Postel 의 법칙(응답의 "unexpected" 값은 무시 · 요청 본문과 쿼리는 허용하지 않음 · 헤더는 예외) · 맞지 않는 곳(공개 API · 제공자 기능 테스트 · pass through · 성능과 부하) · `can-i-deploy` 예시 명령 · 검증 행렬 · `record-deployment` · `enablePending` 과 "first successful verification" |
| Ian Robinson "Consumer-Driven Contracts" · Fowler "ContractTest" | `robinson-cdc.*` · `fowler-contracttest.*` | 날짜(2006-06-12 · 2011-01-12) · 세 계약의 구분과 "subset" · "need not be run as part of your regular deployment pipeline" · "Often running just once a day is plenty" · "shouldn't necessarily break the build" |
| Maven Central — `au.com.dius.pact.consumer:junit5` 의 판 목록 · Confluent "Schema Evolution and Compatibility" | `confluent-evolution.*` | Pact JVM 4.7.5 가 있다(지금 4.7.7) · 포맷 셋의 호환 규칙 표와 BACKWARD 의 뜻 |
| Claessen · Hughes, ICFP 2000 <https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/quick.pdf> | `quickcheck.pdf` · `.txt` · `quickcheck-flow.txt` | "OK, passed 100 tests" · 2.3 의 `Arguments exhausted after 64 tests.` 와 후보 1000(기본값) · 2.4 의 `classify` · "43% trivial" · `collect` · "The best solution, though, is to replace the condition with a custom test data generator" · 5.4 의 Gill("Three problems were found" · `smaller :: a -> [a]`) |
| fast-check 4.10.2(npm 꾸러미) | `fast-check.d.ts` · `fast-check.js` | "Number of runs before success: 100 by default" · "Way to replay a failing property directly with the counterexample" · "biased by default" · `shrinkInteger` 와 `halvePosInteger`(`floor(n / 2)`) |
| jqwik User Guide 1.10.1 <https://jqwik.net/docs/1.10.1/user-guide.html> · `current` | `jqwik-1101.*` · `jqwik-current.*` | `tries` 1000 · `BOUNDED`(10초) · `MIXIN` · `SAMPLE_FIRST` · "starting with version 1.10 jqwik comes with an Anti-AI Usage Clause". `current` 는 지금 1.10.2 다 |
| Jia · Harman, IEEE TSE 2011(저자 판 PDF) · Crossref 의 서지 | `jia-harman.pdf` · `.txt` | II.A 의 두 가설(DeMillo 외 1978 · Offutt 의 문장 "Complex mutants are coupled to simple mutants …") · "program equivalence is undecidable" · MS 의 정의(죽인 수 / 등가가 아닌 변이체 수) · III 의 Mutant Sampling · Selective Mutation · IV 의 제목 · 37권 5호 649–678쪽. 글이 적은 UCL 의 주소는 세 번 모두 시간 초과였다 |
| Petrović · Ivanković, ICSE-SEIP 2018 <https://research.google.com/pubs/archive/46584.pdf> | `google-mutation.pdf` · `.txt` | 7만 diff · 110만 변이체 · 15만 발견 · 20% → 80% · 6,000명 · 줄당 변이체 하나와 무작위 연산자 · arid 노드의 예("a log statement, calls to memory-reserving functions … or writes to stdout") · "A compound node is an arid node iff all of its compounds are arid" · 참고문헌 [11] 이 Just 외 2014 |
| PIT 문서 셋(Mutators · Basic concepts · Maven) | `pit-*.{html,txt}` | DEFAULTS 묶음의 연산자 열하나 · "not be too easy to detect … minimise the number of equivalent mutations" · 바이트코드를 바꿈 · 로깅 줄과 `FLOGCALL` · 결과 일곱 · 시간 초과의 예 · `mutationThreshold` · `testStrengthThreshold` 의 정의 · `timeoutFactor` 1.25 · `timeoutConstant` 4000 · `withHistory` |

다시 돌려 본 것: 14 의 실험 가운데 시드를 고정한 넷을 글의 생성기 코드와 버그 설명대로 다시 짜서 fast-check 4.10.2(Node 18)로 돌렸다 — `fc.statistics`(시드 42 · 1만 개)의 다섯 비율, chars 0/200 · runs 200/200, dedup 전체 int 47/200(축소 반례 37종 · 앞의 셋 `[-3,0,-3]` `[5,0,5]` `[-16,0,-16]`) · 0..3 범위 200/200(4종), sort 시드 1 ~ 30 의 30/30 과 한쪽이 0 근처인 쌍 5개가 모두 글과 같았다. `shrinkInteger(1000, 0)` 의 후보 차례(0 · 500 · 750 · 875)도 소스로 확인했다. 다시 짠 코드는 저장소에 싣지 않았다.

돌리지 못한 것(Java 21 · Docker): 11 의 실험 A ~ C, 12 의 단언 스타일 실험, 13 의 Pact 실험, 15 의 PIT 실험. 출력과 표 · 관찰 · 정답의 수를 서로 맞춰 보고 계산되는 것은 다시 계산했다 — 11 의 순서별 횟수(4 + 4 + 2 + 5 + 3 + 2 = 20 · 통과 8 · 실패 12) · 2,000 × 0.95 = 1,900 · 12 의 세금과 합계(1,000 / 900 · 11,000 / 10,900) · 배송비 규칙의 두 결함 입력 · 실행 순서 여덟 · 15 의 변이체 14개(6번 줄 2 · 7번 줄 6 · 8번 줄 5 · 9번 줄 1) · PartialTest 의 6 / 14 와 6 / 8 · `abs` 의 다섯 · 할인 금액 여덟 줄(99,999 VIP → 95,000) · 14 의 정렬 반례 셋의 차(2,147,483,649 · −2,147,483,648).

### 11-test-data-and-fixtures

본 것: `2-summary.md` 321줄 · `1-question.md` 19줄 · `3-answer.md` 81줄. 사실 · 질문정답은 문제 없음(xunitpatterns 의 인용과 쪽 번호, Fowler · Pryce 의 인용과 날짜, GOOS 22장의 절 이름, 12장의 "should state those values directly" · DAMP, JUnit 5.13.4 의 2.11 · 2.12 가 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:247 · 316, `3-answer.md`:60 | 낡음 | "Surefire `runOrder`는 테스트 **클래스** 순서를 정한다 …" 뒤에 한 문장 더함 — "3.6.0부터는 alphabetical·reversealphabetical·random이 JUnit 5·6 테스트의 클래스 안 메서드 순서도 함께 정한다(`@TestMethodOrder`를 붙인 클래스는 제 순서를 지킨다 …)" · 근거 목록과 정답 8 의 명령 주석에도 같은 단서(근거 목록에는 메서드 순서까지 정하는 값이 셋뿐임을 함께 적었다 — 기본값 filesystem 은 아니다) | Surefire `test` 목표 문서: "Since 3.6.0, alphabetical, reversealphabetical and random also sort the test methods inside each class for JUnit 5/6 tests. A class with @TestMethodOrder keeps its own order." 지금의 판은 3.7.0 이다. 정리 글 코드 블록의 `# Surefire: …` 주석 줄은 손대지 않았다(줄 머리가 `# ` 라 제목 줄 확인에 걸린다) | 고침 |
| `2-summary.md`:312 | 낡음 | Pryce 글의 주소 `http://www.natpryce.com/articles/000714.html` → `https://natpryce.com/articles/000714.html` | 옛 주소는 `https://www.…` 로 넘어간 뒤 TLS 오류로 열리지 않는다. `www` 없는 주소에서 같은 글(2007-08-27)이 열린다 | 고침 |
| `2-summary.md`:67 | 이해 | "테스트 간 "collisions" → *Erratic Test*. 하위 원인이 …" → "테스트끼리 부딪쳐("collisions") *Erratic Test*(어떤 때는 통과하고 어떤 때는 실패하는 테스트)가 될 수 있다. 그 원인 가운데 하나가 …" | *Erratic Test* 가 풀이 없이 처음 나왔다. 뜻은 그 페이지의 정의 문장 "sometimes they pass and sometimes they fail". "될 수 있다"는 Shared Fixture 페이지의 "can lead to “collisions” between tests possibly resulting in Erratic Tests" | 고침 |
| `2-summary.md`:318 | 이해 | "실험 목록(코드는 scratchpad `ts/03/fixtures`, …)" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다)" | 이 저장소에 없는 자리 | 고침 |

문장 다듬기: 4줄 — `2-summary.md`:70 "많은 테스트를 섬기다 보면" → "많은 테스트에 두루 쓰이다 보면" · :202 "테스트가 끝나도 "hang around"해서," → "테스트가 끝나도 그대로 남아서("hang around")," · :266 "여러 테스트를 섬기는 표준 픽스처가" → "여러 테스트가 함께 쓰는 표준 픽스처가"(`3-answer.md`:81 도 같은 낱말).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 2 · 문장 4 · 구조 제안 0 · 확인하지 못함 0.

### 12-test-smells-and-xunit-patterns

본 것: `2-summary.md` 305줄 · `1-question.md` 19줄 · `3-answer.md` 117줄. 질문정답 · 낡음은 문제 없음(스멜 분류와 정의 · Cause 목록 · 쪽 번호 열 · 패턴 다섯의 문장, JUnit 5.13.4 의 2.5 · 2.11 · 2.17, 12장의 절 이름 둘이 글과 같다. 실험 출력과 표 · 관찰 · 정답 3 ~ 6 · 10 의 수와 순서가 서로 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:17 | 사실 | "(페이지마다 "책 N쪽을 보라"는 안내가 붙어 있다)" → "(스멜·패턴 페이지 대부분에 …)" | Test-Specific Subclass 페이지에는 쪽 안내가 없다(스멜 목록 페이지를 뺀 열일곱 페이지 가운데 하나) — 글의 표도 이 패턴에만 쪽을 적지 않았다 | 고침 |
| `2-summary.md`:184 | 이해 | "(실험 출력의 `Suppressed:`·`Multiple Failures`)" → "(실험 출력의 `(3 failures)`·`Multiple Failures`)" | 글에 실린 출력에는 `Suppressed:` 가 없다. 실린 출력에 있는 두 낱말로 가리키게 했다 | 고침 |
| `2-summary.md`:79 | 이해 | "테스트 특유의 같음 판단·…" → "테스트 특유의 같음 판단(이 테스트에서 무엇을 "같다"고 볼지)·…" | "test-specific equality" 의 직역이 풀이 없이 나왔다(쓰이는 자료구조 절과 정답 6 에도 같은 낱말이 있어 처음 자리에서 한 번 풀었다) | 고침 |
| `2-summary.md`:94 ~ 123 | 구조 | 실험의 코드 블록에는 a1 · a2 · a3 · b1 · c1 · c2 만 있는데 출력과 표에는 a4 · b2 도 나온다. 안: 코드 블록에 a4(통화 `assertTrue` 한 줄)와 b2(정답 4 의 고친 테스트)를 보탠다 | 읽는 사람이 표의 a4 · b2 가 어떤 코드인지 본문에서 찾을 수 없다(b2 는 정답 4 에만 있다). 실험 코드가 저장소에 없어 줄을 지어 넣지 않았다 | 제안 |

문장 다듬기: 1줄 — `2-summary.md`:62 "테스트가 소프트웨어의 구조·동작을 필요 이상으로 말한다." → "… 필요 이상으로 자세히 정해 둔다."("A test says too much about how the software should be structured or behave." 를 옮긴 문장).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 13-contract-testing

본 것: `2-summary.md` 291줄 · `1-question.md` 19줄 · `3-answer.md` 71줄. 사실 · 질문정답 · 낡음은 문제 없음(Pact 문서 다섯 · Robinson · Fowler 의 대목과 날짜가 글과 같다. Pact JVM 은 4.7.5 로 판을 밝혀 두었고 pending pacts 는 지금도 켜야 동작한다 — 문서: "In the future, this feature will be enabled by default". 실험 출력과 표 · 정답 4 가 서로 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:222 | 이해 | "계약은 "모양과 의미의 최소 약속"만 본다." → "계약은 요청·응답의 내용과 형식만 본다(같은 문서: "checking the contents and format of requests and responses")." | 장애 3 은 "의미 변경은 타입 매처로 못 잡는다"고 적는데 여기서는 계약이 "의미의 약속"을 본다고 해 앞뒤가 어긋났다. Pact 문서 "What is Pact good for": "Pact is about checking the contents and format of requests and responses." | 고침 |
| `2-summary.md`:29 | 이해 | "… 소비자만 운영에서 깨진다(커리큘럼 ⚠ 칸)." → "…(아래 장애 시나리오 1)." | "커리큘럼 ⚠ 칸"은 글을 쓰던 때의 작업 낱말이다. 같은 장애가 장애 시나리오 1 이다 | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:255 "`enablePending`(언어별 같은 옵션)을 켜야" → "`enablePending`(언어에 따라 이름은 다르고 구실은 같은 옵션)을 켜야"(문서의 "enablePending (or equivalent for your language)").

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 14-property-based-testing

본 것: `2-summary.md` 295줄 · `1-question.md` 19줄 · `3-answer.md` 78줄. 사실 · 질문정답은 문제 없음(QuickCheck 논문의 절 번호와 출력 · 수, fast-check 4.10.2 의 주석 셋과 축소 소스, jqwik 1.10.1 의 기본값 넷이 글과 같다. 시드를 고정한 실험 넷은 다시 돌려 같은 수가 나왔다 — 위 "다시 돌려 본 것").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:289 | 낡음 | jqwik User Guide 의 주소 `…/docs/current/user-guide.html` → `…/docs/1.10.1/user-guide.html` | `current` 는 지금 1.10.2 의 안내서다. 글이 본 판(1.10.1)의 주소에 기본값 넷과 Anti-AI 조항의 안내가 그대로 있다 | 고침 |
| `2-summary.md`:90 · 290 | 이해 | 코드 주석 "// scratchpad/ts/07/fc/props.mjs 발췌 …" → "// props.mjs 발췌 …" · "실험 목록(2026-10-03, 코드는 scratchpad/ts/07/fc/)" → "실험 목록(2026-10-03, 실험 코드는 이 저장소에 싣지 않았다)" | 이 저장소에 없는 자리 | 고침 |
| `2-summary.md`:165 · 295, `3-answer.md`:73 | 이해 | "(재실행, 같은 환경)" → "(같은 환경에서 따로 돌린 결과)" · "사실 점검 재실행(같은 환경) — 위 4개 결정적 출력(시드 고정) 일치." → "같은 환경에서 다시 돌린 결과 — 위 4개 가운데 시드를 고정한 출력은 모두 일치." · "(재실행 시드 1~30 중 5개는" → "(시드 1~30으로 다시 돌린 30개 중 5개는" | 작업 낱말 — 수는 그대로 | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 5 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 15-mutation-testing

본 것: `2-summary.md` 309줄 · `1-question.md` 19줄 · `3-answer.md` 76줄. 사실은 문제 없음(Jia · Harman 의 절과 정의, Google 논문의 수 다섯과 arid 의 정의, PIT 문서 셋의 연산자 묶음 · 점수 정의 · 기본값이 글과 같다. 변이체의 수와 점수 계산, 생존자와 그것을 죽이는 입력이 코드와 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:299 | 낡음 | Jia · Harman 논문의 주소 `http://crest.cs.ucl.ac.uk/…/JiaH10.pdf` → `https://doi.org/10.1109/TSE.2010.62` | 옛 주소는 `http` · `https` 모두 시간 초과로 닿지 않는다(세 번). DOI 는 IEEE Xplore 의 그 논문으로 넘어가고, Crossref 의 서지가 글의 "IEEE TSE 37(5), 2011"과 같다(37권 5호 649–678쪽). 본문 대조는 다른 대학에 걸린 저자 판 PDF 로 했다 | 고침 |
| `2-summary.md`:179 | 질문정답 | "로그 출력·메모리 예약 호출처럼" → "로그 출력·메모리 예약 호출·표준 출력(stdout) 쓰기처럼" | 정답 7 이 드는 셋 가운데 "stdout 쓰기"가 정리 글에 없었다. 논문: "a log statement, calls to memory-reserving functions like std::vector::reserve or writes to stdout" | 고침 |
| `2-summary.md`:76 · 145 · 305 | 이해 | 코드 주석 "// scratchpad/ts/07/m/src/main/java/exp/Pricing.java …" 둘 → "// src/main/java/exp/….java …" · "실험 목록(2026-10-03, 코드는 scratchpad/ts/07/m/)" → "실험 목록(2026-10-03, 실험 코드는 이 저장소에 싣지 않았다)" | 이 저장소에 없는 자리 | 고침 |
| `2-summary.md`:309 | 이해 | "사실 점검 재실행(같은 환경, `--network none`) — …" → "같은 환경에서 다시 돌린 결과(`--network none`) — …" | 작업 낱말 — 결과는 그대로 | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 4 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합과 확인

- 본 줄: 2,039줄(다섯 주제의 세 파일씩 · `metadata.md` 는 빼고 셈).
- 갈래별 합: 사실 1 · 질문정답 1 · 낡음 4 · 이해 15 · 문장 6 · 구조 제안 1 · 확인하지 못함 0. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제 다섯 모두 `git diff origin/main` 에 제목 줄 변경 0 · 질문 수(다섯 모두 10)와 정답 제목 수가 앞과 같음 · `1-question.md` · `metadata.md` 변경 없음 · 파일 목록 같음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 검사기 테스트 335개 · 동기화 스크립트 테스트 35개 통과 · `gen_area_readme.py --check` 통과.

### 다음 묶음이 알아야 할 것

- 코드 블록 안의 `# …` 주석 줄(bash)은 고치지 마라 — 제목 줄 기계 확인(`^[-+]#{1,6} `)에 걸린다. 고칠 말은 블록 아래의 풀이 줄에 적는다(11 에서 한 번 걸려 되돌렸다).
- **닿지 않는 주소**가 이 묶음의 꼴이다: 옛 대학 서버의 논문 PDF(시간 초과) · `http://www.` 로 적힌 개인 블로그(TLS 오류) · 판 없는 `current` 주소(jqwik 은 1.10.2 로 넘어갔다). 근거 목록의 주소는 하나씩 열어 본다. 논문은 DOI 로 바꾸고 Crossref 로 서지를 맞춘다.
- Surefire 는 3.6.0 에서 `runOrder` 가 메서드 순서까지 정하게 바뀌었다(지금 3.7.0) — 16 뒤의 글이 `runOrder` · `hourly` 를 들면 같이 본다. 작업 낱말("scratchpad" · "사실 점검 재실행" · "커리큘럼 ⚠ 칸")은 16 ~ 21 에도 남아 있을 것이다. JS 로 된 실험(fast-check)은 Node 18 에서 다시 돌려 볼 수 있다.

## 묶음 04 (2026-12-23) — 16 ~ 21

대조한 출처(모두 2026-12-23 에 받음 — 받아 둔 원문은 저장소에 싣지 않았다):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| JaCoCo 문서 셋 <https://www.jacoco.org/jacoco/trunk/doc/counters.html> · `flow.html` · `changes.html` | `jacoco-*.{html,txt}` | 명령 · 분기 · 줄의 정의 · "exception handling is not considered as branches" · `v(G) = B - D + 1` · 줄 색 셋("Only a part of the instruction …") · `boolean[]` 프로브 · "about 30%" · "typically is less than 10%" · 0.8.0 의 "Private empty no-argument constructors" |
| Google Testing Blog "Code Coverage Best Practices"(2020-08-07) | `google-coverage.*` | 60 · 75 · 90% · "project wide goals above 90% are most likely not worth it" · per-commit 99% · 90% · "paramount" · "incidental" · "a low code coverage number does guarantee …" · 변이 테스트 |
| Fowler "TestCoverage"(2012-04-17) | `fowler-testcoverage.*` | 날짜 · "of little use as a numeric statement" · "upper 80s or 90s" · "suspicious of anything like 100%" |
| ISTQB CTFL v4.0.1 4.3.1 ~ 4.3.3(앞 묶음에서 받은 PDF) | `ctfl401.*` | 분기의 정의 · 0 으로 나누는 예 · "a specific path" · "Branch coverage subsumes statement coverage" · "defects of omission". 글이 적은 주소도 200 |
| Hayhurst 외, NASA/TM-2001-210876 | `nasa-mcdc.*` | 2.3.5 의 "a minimum of n+1 test cases" · 2.3.6 의 2ⁿ · DO-178B level A |
| Inozemtseva · Holmes, ICSE 2014 | `inozemtseva.*` | 31,000 스위트 · 다섯 시스템 · "up to 724,000 lines" · "low to moderate correlation" · "stronger forms of coverage do not provide greater insight" · "should not be used as a quality target" |
| 『Software Engineering at Google』 11 · 13 · 14장(앞 묶음에서 받음) | `ch11.*` · `ch13.*` · `ch14.*` | "A Note on Code Coverage"의 세 문단 · Seams 의 정의와 의존성 주입 · "environment of highest fidelity" · "configuration changes are the number one reason for our major outages" · prober 의 정의 · "already affecting end users" · Webdriver Torso · UI 테스트의 두 어려움과 "split the tests … at the UI/API boundary" |
| Feathers "Characterization Testing"(2016-08-08) | `feathers-char.*` | 날짜 · placeholder 절차 · "document your system's actual behavior, not check for the behavior you wish your system had" · "it becomes its own specification" · 버그를 기능으로 여긴 사용자 |
| WELC 출판사 공개 샘플 PDF | `welc-sample.*` | "To me, legacy code is simply code without tests." · 4장의 seam 정의 · 3 · 11 · 12 · 13장의 제목과 절 이름. 3 · 11 · 12 · 13장 본문은 샘플에 없다 |
| Wikipedia 「Characterization test」(원문 위키 글) · ApprovalTests.Java README(`gh api`) | `wiki-chartest.txt` · `approvaltests-README.md` | "This term was coined by Michael Feathers" · `*.received.*` → `*.approved.*` · "must be checked into … source control" · `Approvals.verifyAll("", names)` |
| Wacker "Just Say No to More End-to-End Tests"(2015-04-22) | `wacker.*` | 90% 조건 · 날짜별 통과율 아홉 · "Rounds up to 90%" · "a week late" · 70/20/10 |
| Testing Library "About Queries" · "Guiding Principles" | `tl-queries.*` · `tl-principles.*` | 우선순위의 차례 · `getBy` · `queryBy` · `findBy` 의 표 · "default timeout of 1000ms" · "your test should resemble how users interact with your code" |
| Playwright "Locators" · "Auto-waiting" · 저장소의 `docs/src/actionability.md` 와 그 커밋 기록(`gh api`) | `pw-locators.*` · `pw-actionability.*` · `pw-actionability-src.md` | "CSS and XPath are not recommended …" · 권장 로케이터 목록 · `TimeoutError` · 클릭의 검사 목록 — **Not Inert 가 더해져 있다**(2026-11-03 커밋 "wait for elements to be non-inert") |
| jsdom README(`gh api`) | `jsdom-README.md` | "Unimplemented parts of the web platform"의 Navigation · Layout · "returning zeros for many layout-related properties" |
| SRE Workbook 16장 "Canarying Releases" | `srewb-canary.*` | 저자 · "a partial and time-limited deployment …" · "perhaps no more than a dozen" · "clearly attributable to the change we are canarying" · "Before/After Evaluation Is Risky" |
| Spinnaker "Canary Best Practices" · "How the NetflixACAJudge works" | `spin-best.*` · `spin-judge.*` | "deployed at the same time" · 같은 크기 · "cache warmup time, the heap size" · "at least 50 pieces of time series data per metric" · "several hours" · Mann-Whitney U(분포 가정 없음) · Pass · High · Low · 점수 |
| k6 "Checks" · k6 저장소 `errext/exitcodes/codes.go`(`gh api`) | `k6-checks.*` · `k6-codes.go` | "will not return a 'failed' exit status" · "combine checks with thresholds" · `ThresholdsHaveFailed ExitCode = 99` |
| nginx `ngx_http_mirror_module` · Envoy `RequestMirrorPolicy` | `nginx-mirror.*` · `envoy-route.*` | (1.13.4) · "Responses to mirror subrequests are ignored" · 예제 설정 · "fire and forget" · `-shadow` |
| Maven Surefire "Rerun Failing Tests"(3.7.0) · JUnit 5.13.4 문서 두 주소 | `surefire-rerun.*` | "Since 3.0.0-M6 … failOnFlakeCount" · 두 주소 모두 200 |
| Apple 보안 업데이트 목록(2014) · iOS 7.0.6 · OS X 10.9.2 의 보안 내용 | `apple-*.{html,txt}` | 날짜 넷(02-21 셋 · 02-25) · "Secure Transport failed to validate the authenticity of the connection. This issue was addressed by restoring missing validation steps." · 옛 주소가 지금도 `101445` 로 넘어감 |
| NVD CVE-2014-1266(API 2.0) | `nvd-2014-1266.json` | published 2014-02-22 · 설명 원문 · CVSS v3.1 7.4 HIGH · v2 5.8 MEDIUM |
| Apple 공개 소스 `Security` 의 두 태그의 `sslKeyExchange.c`(`gh api`) | `Security-55471.c` · `Security-55471.14.c` | `diff` 가 `631d630` 한 줄 · 글의 코드 블록이 618 ~ 650행과 글자까지 같음 · 836 ~ 843행의 TLS 1.2 갈림 · 845 ~ 848행의 호출자 |
| Langley "Apple's SSL/TLS bug"(2014-02-22) | `langley.*` | 인용 여섯(시험의 어려움 · GCC 4.8.2 · Clang 3.3 · `-Wunreachable-code` · 코드 리뷰 · TLS 1.2 와 판 고르기 · 암호 스위트) |
| CrowdStrike PIR(2024-07-25 1900 UTC 갱신판) · RCA PDF(2024-08-06 · 12쪽) | `cs-pir.*` · `cs-rca.*` | 날짜와 시각(02-28 · 03-05 · 04-08 ~ 04-24 · 07-19 04:09 · 05:27 · 07-25 · 07-27 · 08-09 · 08-19) · 21 / 20 · "configuration data; it is not code or a kernel driver" · 정적 시험 사례 12개 · 소견 1 ~ 6 의 제목과 조치 · 요약 문단 · 덤프의 `r11=…14` 와 주소 · 센서 릴리스의 단계와 N / N-1 / N-2 |
| JLS SE 21 §14.22 | `jls14.*` | "It is a compile-time error if a statement cannot be executed because it is unreachable." |

다시 계산하거나 돌려 본 것(다시 짠 코드는 저장소에 싣지 않았다):

- 17 의 실험 B · B′ 를 글의 코드와 입력 조합대로 작은 스크립트로 옮겨 계산했다(레거시는 `double` 과 `floor(x + 0.5)`, B 는 10진 `HALF_UP`). 정확히 .5 인 총액 17개(음수 3개) · 음수 방지를 빼면 둘이 달라지는 3줄(SILVER,100,0.5 · SILVER,101,10.0 · BRONZE,101,0.5) · B 와 달라지는 15줄 · `1.005 * 100` = 100.49999999999999 가 모두 글과 같다. 손 테스트 셋과 `S|101|-41` 도 맞다.
- 19 의 카나리 표는 난수 생성기의 코드가 글에 다 실리지 않아 같은 수를 다시 내지 못했다. 대신 식으로 어림했다 — 같은 판에서 순진 규칙이 실패로 보는 비율은 (1 − 두 오류 수가 같을 확률) / 2 로 n = 200 에서 약 40%, 2,000 에서 약 47%, 20,000 에서 약 49% · z-검정의 검출력은 n = 200 에서 약 21%(이산 분포라 표의 23.7 ~ 25.3% 와 조금 다르다), 2,000 에서 약 83%. 글의 표와 어긋나지 않는다. 섀도 실험의 예(990 × 0.85 = 841.5 → 842 / 841)와 k6 의 수(15개 가운데 10개 = 66.66%)도 맞다.
- 20 의 확률 셋(0.95²⁰ = 0.358 · 0.99¹⁰⁰ = 0.366 · 29 · 59 · 299번)을 다시 계산했다. `NN-k` 가리킴 90개가 모두 leaf 의 「장애 시나리오와 대처」에 있고 빠진 시나리오도 없음을 스크립트로 세었고, 표에 옮겨 적힌 메시지 · 수 약 80개가 leaf 01 ~ 19 의 글에 그대로 있는지 하나씩 찾아봤다(모두 있음 — 12-1 줄의 `48_300` 은 11-2 의 예다. 그 줄이 11-2 도 함께 가리키므로 틀리지 않다).
- 21 의 실험 B 는 글에 실린 모듈 코드를 그대로 Node 18 에서 불러 봤다 — 와일드카드만이면 통과 · 21번째에 정규식을 넣으면 정의(21)와 대조한 검증은 통과하고 `TypeError: Cannot read properties of undefined (reading 'buf')` · 넘기는 수(20)와 대조하면 `field count 21 != 20` · 범위 검사를 켜면 `false` · 필드마다 하나씩 넣으면 21번째에서만 터진다. 글의 출력과 같다(테스트 파일은 글에 없어 테스트의 수 5 / 3 / 2 는 다시 세지 못했다).

돌리지 못한 것(Java 21 · Docker · 실험 코드가 글에 다 실리지 않음): 16 의 JaCoCo · PIT 실험, 17 의 실험 A · C, 18 의 jsdom 실험, 19 의 k6 실험, 21 의 실험 A-1 ~ A-3. 출력과 표 · 관찰 · 정답의 수를 서로 맞춰 봤다 — 16 의 네 스위트의 줄 · 분기 · 변이 수(1 / 14 = 7% · 6 / 14 = 43% · 11 / 14 = 79%)와 입력으로 따져 본 덮인 분기(PartialTest 4 / 8 · WeakTest 7 / 8), 18 의 판 × 스타일 여덟 줄과 표, 21 의 A-2 세 실행과 A-3 의 줄 번호 풀이.

### 16-coverage-and-its-limits

본 것: `2-summary.md` 244줄 · `1-question.md` 19줄 · `3-answer.md` 85줄. 사실 · 질문정답 · 낡음은 문제 없음(JaCoCo 문서 셋, Google · Fowler · SWE@G 의 입장과 수치, ISTQB 4.3.1 ~ 4.3.3, NASA 튜토리얼의 n+1 · 2ⁿ, Inozemtseva–Holmes 의 수와 결론이 글과 같다. 정답에만 있는 두 대목 — "낮은 커버리지는 넓은 영역이 테스트되지 않음을 보장한다" · "최대 72만 4천 줄" — 도 원문에 있다. 판을 밝힌 JaCoCo 0.8.14 · PIT 1.20.4 의 설명은 낡지 않는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:241 | 이해 | "실험 목록(2026-10-03, 코드는 scratchpad/ts/07/m/ — 15번 노트와 같은 실행)" → "실험 목록(2026-10-03, 15번 노트와 같은 실행 — 실험 코드는 이 저장소에 싣지 않았다)" | 이 저장소에 없는 자리 | 고침 |
| `2-summary.md`:244 | 이해 | "사실 점검 재실행(같은 환경) — …" → "같은 환경에서 다시 돌린 결과 — …" | 글을 쓰던 때의 작업 낱말 — 결과는 그대로 | 고침 |
| `2-summary.md`:115 | 이해 | "`MathUtil`(private 생성자 있음)도 PIT 2/3" → "15번 노트의 `MathUtil`(…)도 PIT 2/3" | `MathUtil` 은 이 글에 나오지 않는 클래스다(15번 노트의 등가 변이체 실험) | 고침 |
| `3-answer.md`:78 | 이해 | "변이 테스트(Test strength)로" → "변이 테스트(PIT의 Test strength — 실행된 변이 가운데 죽인 비율, 15번 노트)로" | 정리 글에 없는 낱말이 풀이 없이 나왔다. 풀이는 15번 노트의 정의(죽인 수 / (죽인 수 + 생존 수) · 실행되지 않은 변이는 뺌) | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:135 "커버리지 종류는 전부 CFG 위의 덮개 문제다" → "… CFG 위에서 무엇을 덮느냐의 문제다"(뒤따르는 "노드 덮기 · 간선 덮기 · 경로 덮기"와 맞춤).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 17-characterization-tests-legacy

본 것: `2-summary.md` 309줄 · `1-question.md` 18줄 · `3-answer.md` 80줄. 사실 · 질문정답 · 낡음은 문제 없음(Feathers 글의 날짜 · 절차 · 인용 둘, WELC 샘플의 머리말 문장 · seam 정의 · 장과 절의 이름, ApprovalTests README, SWE@G 13장 Seams 가 글과 같다. 실험 B 의 수는 다시 계산해 같았다 — 위).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:131 · 305 · 308 | 이해 | "코드 `scratchpad/ts/adj-09/e17/src/legacy/RoundProbe.java`, 같은 105조합을 …" → "따로 짠 `RoundProbe.java`로 같은 105조합을 …" · "실험 목록(코드: `scratchpad/ts/09/e17/` — …" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다 — …" · "반올림 재검(`scratchpad/…/RoundProbe.java`, …" → "반올림 재검(`RoundProbe.java`, …" | 이 저장소에 없는 자리 | 고침 |
| `2-summary.md`:246 | 구조 | 장애 시나리오 1 의 제목 끝 "(⚠ 커리큘럼)"은 글을 쓰던 때의 표시다. 안: 제목에서 떼어 낸다 | 제목이라 손대지 않았다(절의 식별자가 제목에서 나온다). 01 ~ 19 의 여러 글에 같은 표시가 있다(18 · 19 는 제목 앞의 "⚠") | 제안 |
| `2-summary.md`:54 · 187 · 199 | 확인하지 못함 | WELC 3 · 11 · 12 · 13장 본문에 기대는 세 대목은 글이 이미 `[?]` 와 "본문 미열람"으로 적어 두었다 | 출판사 샘플에는 그 장들의 본문이 없다. 장과 절의 이름까지만 확인했다 — 표시는 그대로 둔다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 18-e2e-and-ui-testing

본 것: `2-summary.md` 257줄 · `1-question.md` 18줄 · `3-answer.md` 73줄. 사실은 문제 없음(Fowler · Wacker 의 인용과 수, SWE@G 14장, Testing Library 의 우선순위와 1000ms, Playwright Locators 의 문장, jsdom README 가 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:142 · 254 | 낡음 | actionability 검사의 풀이를 "(클릭이라면 보임·안정(애니메이션 끝)·이벤트를 받음·활성)"으로 한정하고 한 문장 더함 — "이 노트를 쓴 뒤 문서가 여기에 Not Inert(`inert` 속성이 붙은 요소나 그 안의 요소가 아님)를 더해, 지금(2026-12 확인) 클릭의 검사는 다섯이다." · 근거 목록의 검사 이름에도 Not Inert | Playwright "Auto-waiting": "for locator.click(), Playwright will ensure that: … element is Visible · element is Stable … · element Receives Events … · element is Enabled · element is Not Inert" · "Element is considered not inert when it is not a part of an inert subtree." 저장소의 문서 원본에 2026-11-03 커밋("feat(actionability): wait for elements to be non-inert")으로 들어갔다 — 글은 2026-10-03 에 썼다 | 고침 |
| `3-answer.md`:56 | 낡음 | 정답 6 의 네 검사 뒤에 한 문장 더함 — "지금의 문서(2026-12 확인)는 여기에 Not Inert(…)를 더해 클릭의 검사가 다섯이다." | 위와 같다 | 고침 |
| `1-question.md`:10 | 질문정답 | 질문 6 "… Playwright의 actionability 검사 네 가지는?" → "… Playwright가 클릭 전에 보는 actionability 검사는?" | 문서가 드는 클릭의 검사가 다섯이 되어 "네 가지"가 틀린 수가 됐다(문서의 표에는 Editable 까지 여섯 칸이 있다 — 동작마다 다르다). 수를 빼고 "클릭 전에"로 한정했다. **질문의 글을 고친 곳** | 고침 |
| `2-summary.md`:34 | 이해 | "… 빨강 → 커리큘럼 ⚠ 칸 "선택자 취약 → UI 변경마다 대량 실패"." → "… 빨강 → 선택자가 마크업에 묶여 UI 변경마다 대량으로 실패한다(아래 장애 시나리오 1)." | 작업 낱말. 같은 장애가 장애 시나리오 1 이다 | 고침 |
| `2-summary.md`:257 | 이해 | "점검 재실행 1회는 3031ms" → "뒤에 다시 돌린 1회는 3031ms" | 작업 낱말 — 수는 그대로 | 고침 |

문장 다듬기: 3줄 — `2-summary.md`:48 "공개 API로 E2E를 몰아가는 편이 쉬운 경우가 많다고 적는다" → "E2E 테스트는 공개 API를 불러서 돌리는 편이 쉬운 경우가 많다고 적는다"(14장의 "use the public API to drive the end-to-end tests") · :237 같은 문장 · :65 "DOM은 자주 바뀌어 탄력 없는 테스트로 이어지므로" → "DOM은 자주 바뀌어 테스트가 잘 깨지게 되므로"("leading to non resilient tests").

갈래별 수: 사실 0 · 질문정답 1 · 낡음 2 · 이해 2 · 문장 3 · 구조 제안 0 · 확인하지 못함 0.

### 19-testing-in-production

본 것: `2-summary.md` 288줄 · `1-question.md` 18줄 · `3-answer.md` 73줄. 사실 · 질문정답 · 낡음은 문제 없음(SWE@G 14장의 인용 넷과 Webdriver Torso, SRE Workbook 16장, Spinnaker 문서 둘, k6 Checks 와 종료 코드 99, nginx · Envoy 의 문장이 글과 같다. 카나리 표는 식으로 어림한 값과 어긋나지 않는다 — 위. 장애 2 가 가리키는 reliability/23 의 "장애 5"도 그 글의 다섯째 시나리오가 맞다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:29 | 이해 | "… 안다(커리큘럼 ⚠ 칸 "운영 검증 없이 배포 → 테스트 환경에서 재현 안 되는 장애")." → "… 안다(아래 장애 시나리오 1)." | 작업 낱말. 같은 장애가 장애 시나리오 1 이다 | 고침 |
| `2-summary.md`:183 | 이해 | "지표는 변경에 귀속되는 소수(…)로 고른다" → "지표는 변경에 귀속되는(값이 움직인 까닭이 이번 변경이라고 가를 수 있는) 소수(…)로 고른다" | "attributable" 의 직역이 풀이 없이 처음 나왔다. SRE Workbook: "The source of changes in the observed metrics should be clearly attributable to the change we are canarying, and should not be influenced by external factors." | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 20-test-symptom-index

본 것: `2-summary.md` 397줄 · `1-question.md` 19줄 · `3-answer.md` 106줄. 사실 · 질문정답 · 낡음은 문제 없음(`NN-k` 90개와 옮겨 적힌 메시지 · 수가 leaf 와 맞고 — 위 — 확률 계산, Surefire 의 `failOnFlakeCount`(3.0.0-M6), JUnit 의 두 설정 키가 맞다. 앞 묶음들이 leaf 01 ~ 15 를 고친 뒤에도 시나리오의 번호와 이 글이 옮긴 수는 달라지지 않았다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:394 | 이해 | "(종합 노트 — 브리핑 §5에서 선택)" → "(다른 노트를 묶는 종합 노트라서)" | 작업 낱말 | 고침 |
| `2-summary.md`:396 | 이해 | "사실 점검 대조(2026-10-03): …" → "leaf와의 대조(2026-10-03): …" | 작업 낱말 | 고침 |
| `2-summary.md`:397 | 이해 | "링크 검증: `scratchpad/ts/20/render20.py`가 …" → "링크 검증: 따로 짠 스크립트(이 저장소에 싣지 않았다)가 …" | 이 저장소에 없는 자리 | 고침 |
| `3-answer.md`:43 | 이해 | "(사실 점검 재실행에서는 6번 모두 `Flakes: 1` — …)" → "(같은 명령으로 따로 다시 돌렸을 때는 6번 모두 `Flakes: 1` — …)" | 작업 낱말. 09 노트의 말("같은 명령으로 따로 다시 돌렸을 때는 …")에 맞췄다 — 수는 그대로 | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 21-test-incidents

본 것: `2-summary.md` 504줄 · `1-question.md` 17줄 · `3-answer.md` 80줄. 사실 · 질문정답은 문제 없음(Apple 문서 셋의 날짜와 문장, NVD 의 설명 · 게시일 · 점수, 두 태그의 소스와 줄 번호, Langley 의 인용, PIR · RCA 의 날짜 · 수 · 인용 · 소견 번호, JLS 14.22 가 글과 같다. 실험 B 의 모듈은 다시 불러 같은 결과를 봤다 — 위).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:168 · 169 | 낡음 | "… 정식 배포 예정" → "… 정식 배포 예정(RCA를 낸 2024-08-06 기준의 계획)" · "… 검사 추가 예정" → "… 검사 추가 예정(같은 기준의 계획)" | 두 줄의 "예정"은 2024-08-06 의 RCA 가 적은 계획이다(RCA: "This release will be generally available by August 9, 2024." · "This fix will be released to production by August 19, 2024."). 지금 읽으면 아직 남은 일처럼 읽혀 기준 날짜를 밝혔다 | 고침 |
| `3-answer.md`:66 | 낡음 | "검사 추가(2024-08-19까지 예정)." → "검사 추가(RCA를 낸 2024-08-06 기준으로 2024-08-19까지 예정)." | 위와 같다 | 고침 |
| `2-summary.md`:497 · 501 · 504 | 이해 | "실험 목록(모두 scratchpad `ts/20/`, 컨테이너 …" → "실험 목록(실험 코드는 이 저장소에 싣지 않았다. 모두 컨테이너 …" · "공용 로컬 저장소 `ts/m2`" → "미리 채워 둔 Maven 로컬 저장소" · "사실 점검 재실행(같은 코드·같은 이미지, …)" → "같은 코드·같은 이미지로 다시 돌린 결과(…)" | 이 저장소에 없는 자리 · 작업 낱말 — 결과는 그대로 | 고침 |
| `2-summary.md`:168 · 169 | 확인하지 못함 | 두 조치가 그 날짜에 실제로 나갔는지 | RCA 뒤의 1차 문서를 찾아 열지 못했다. 글은 RCA 의 계획으로만 적는다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 04 의 합과 확인

- 본 줄: 2,605줄(여섯 주제의 세 파일씩 · `metadata.md` 는 빼고 셈).
- 갈래별 합: 사실 0 · 질문정답 1 · 낡음 4 · 이해 18 · 문장 4 · 구조 제안 1 · 확인하지 못함 2. 질문의 글은 한 곳(18 의 질문 6)을 고쳤다.
- 불변식 1: 주제 여섯 모두 `git diff origin/main` 에 제목 줄 변경 0 · 질문 수(10 · 9 · 9 · 9 · 10 · 8)와 정답 제목의 번호가 앞과 같음 · `metadata.md` 변경 없음 · 파일 목록 같음. `1-question.md` 는 18 의 한 줄만 바뀌었다(번호 그대로).
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · 검사기 테스트 335개 · 동기화 스크립트 테스트 35개 통과 · `gen_area_readme.py --check` 통과.

### 다음 묶음이 알아야 할 것

- `cs/testing/` 의 스물한 주제를 모두 봤다(01 ~ 21).
- 이 묶음의 꼴: 글을 쓴 뒤 **제품 문서에 항목이 더해져 수가 달라진 곳**(Playwright 의 actionability — 넷이 다섯으로). 글이 "네 가지" · "세 가지"처럼 수로 묻거나 적은 목록은 지금의 문서에서 다시 센다. 사고 보고서의 "예정"은 보고서를 낸 날의 계획임을 밝힌다.
- 제목에 남은 "(⚠ 커리큘럼)" · "⚠" 표시는 제목이라 손대지 않았다 — 따로 정할 일이다.
