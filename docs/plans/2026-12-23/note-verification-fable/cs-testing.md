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
