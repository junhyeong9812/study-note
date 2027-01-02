# cs/engineering — 학습 글 검증 기록

- 무엇을: `cs/engineering/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 묶음의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처의 원문을 `curl` 로 받아 글자 그대로 대조했다(받은 날 2026-12-24). 법령은 국가법령정보센터의 지금 시행되는 조문을 받아, 글의 인용 블록을 줄마다 기계로 맞춰 봤다(공백과 가운뎃점 · 따옴표의 꼴만 고르게 한 뒤 원문에 그 문장이 그대로 있는지).
- 고친 것: 명세의 "바로 고친다"에 드는 것만. 제목 · 질문 번호 · 파일 이름은 그대로다. 질문의 글은 한 곳만 고쳤다(03 의 8번 — 틀린 판 번호). 받아 둔 원문은 저장소에 싣지 않았다.

## 묶음 01 (2026-12-24) — agile-and-squad · clean-code · design-patterns-gof · legal-standards · operational-standards

대조한 출처(모두 2026-12-24 에 받음):

| 출처 | 대조한 것 |
|---|---|
| Scrum Guide 2020 <https://scrumguides.org/scrum-guide.html> | 책임 셋의 이름("the Developers, the Product Owner, and the Scrum Master") · "self-managing" · 스프린트 "one month or less" · 데일리 스크럼 "a 15-minute event for the Developers" · "The Developers can select whatever structure and techniques they want" · "The Product Owner is one person, not a committee" |
| 애자일 선언 <https://agilemanifesto.org/> · 원칙 · 역사 | 네 가치와 "while there is value in the items on the right, we value the items on the left more" · "sustainable development" · 2001년 2월 유타 스노버드 · 17명 · "Light" 방법론 |
| Conway 의 누리집 <https://www.melconway.com/Home/Conways_Law.html> | "In 1967 I submitted a paper … Datamation … which published it April 1968" |
| Kniberg · Ivarsson "Scaling Agile @ Spotify"(2012-10, PDF) · Spotify Engineering "Spotify engineering culture (part 1)"(2014-03-27) | 글이 2012년 10월의 것 · "only a snapshot of our current way of working" · 트라이브 "smaller than 100 people or so" · 소개 영상을 실은 글의 날짜 |
| Pragmatic Bookshelf 의 *Beyond Legacy Code* 책 소개 <https://pragprog.com/titles/dblegacy/beyond-legacy-code/> | 저자 David Scott Bernstein · 2015년 7월 · 차례의 "Practice 5: Create CLEAN Code" 와 그 아래 다섯 절 |
| *The Pragmatic Programmer* 20주년판의 공개 발췌(DRY 장 PDF) | "Every piece of knowledge must have a single, unambiguous, authoritative representation within a system." |
| Fowler "AnemicDomainModel" · "TellDontAsk" · 책 소개 "Refactoring to Patterns" | 2003-11-25 · "anti-pattern" · "Refactoring to Patterns by Joshua Kerievsky 2004" |
| OpenJDK JEP 409 · JEP 406 · JEP 441 | Sealed Classes 가 17 에서 정식 · Pattern Matching for switch 는 17 에서 미리보기(JEP 406), 21 에서 정식(JEP 441) |
| 국가법령정보센터 — 개인정보 보호법(법률 제21445호, 2026-09-11 시행) · 같은 법 시행령(대통령령 제36804호, 2026-11-10 타법개정) · 개인정보의 안전성 확보조치 기준(고시 제2026-9호, 2026-07-01 시행) · 표준 개인정보 보호지침(고시 제2025-4호) · 전자상거래법 시행령(제6조) · 정보통신망법 시행령(제49조) | 정리 글의 인용 블록 86문장 전부(어긋남 0) · 조문 부록의 인용 206문장(어긋난 셋은 "[제목개정 …]" 같은 개정 표시 줄뿐) · 풀어 쓴 대목의 수와 조항(72시간 · 1천 명 · 30일 게시 · 열람 10일 · 열람 항목 다섯 · 접속기록 1년 / 2년 · 권한 기록 3년 · 내부 관리계획 연 1회 점검 · 전송 요구의 시행일 2025-03-13 과 2026-06-01 · 과징금 3% / 10% 와 가중 사유 셋 · 제30조의3 · 거래기록 5년 · 5년 · 3년 · 6개월 · ISMS 의무 기준) |
| Google SRE 책 — Eliminating Toil · Service Level Objectives · Monitoring Distributed Systems · Postmortem Culture, SRE Workbook "How SRE Relates to DevOps" | toil "below 50% of each SRE's time" 와 특성 여섯 · SLA 의 "consequences" · 골든 시그널 넷 · blameless · "class SRE implements interface DevOps" |

손으로 다시 계산한 것: operational-standards 의 10,000,000 × 0.001 = 10,000 · 43,200분의 1% · 0.1% · 0.01% · 0.001%(432 · 43.2 · 4.32 · 0.432분 ≈ 26초) · 사고 타임라인의 22분(3 + 10 + 9)과 "9분 만에 원인 후보". clean-code 의 마스킹 예(`substring(0, 4)` · `substring(12)` 로 16자리에서 "1234-****-****-5678").

### agile-and-squad

본 것: `2-summary.md` 492줄 · `1-question.md` 40줄 · `3-answer.md` 82줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:304 | 사실 | "2012년 영상이 널리 퍼지며" → "2012년에 낸 글과 2014년의 소개 영상이 널리 퍼지며" | 2012년에 나온 것은 글("Scaling Agile @ Spotify", 머리의 날짜 "Oct 2012")이고, 영상을 실은 글 "Spotify engineering culture (part 1)"은 2014-03-27 이다 | 고침 |
| `2-summary.md`:136 | 낡음 | 역할 표의 "개발팀 … 자기조직화"에 덧붙임 — 2020년판 스크럼 가이드는 이 역할을 '개발자(Developers)'라 부르고 팀이 '스스로 관리한다(self-managing)'고 적는다 | Scrum Guide 2020: "Scrum defines three specific accountabilities within the Scrum Team: the Developers, the Product Owner, and the Scrum Master." · "self-managing, meaning they internally decide who does what, when, and how" | 고침 |
| `2-summary.md`:144 | 낡음 | 데일리 스크럼의 "어제/오늘/장애물 공유"에 덧붙임 — 2020년판은 이 세 질문을 정해 두지 않으며, 스프린트 목표로 가는 진척에 초점을 두고 다음 하루의 실행 계획을 내기만 하면 진행 방식은 개발자들이 고른다(처음에 덧붙인 "…자리라고만 적는다"는 틀려 바로잡음 — 같은 절이 장애물을 찾는 일도 적는다: "Daily Scrums improve communications, identify impediments") | Scrum Guide 2020: "The Developers can select whatever structure and techniques they want, as long as their Daily Scrum focuses on progress toward the Sprint Goal and produces an actionable plan for the next day of work." | 고침 |
| `2-summary.md`:441 | 이해 | 콘웨이 논문의 해 — "(1968, *Datamation*)" → "(1967년에 써서 1968년 4월 *Datamation*에 실렸다 — 본문의 "(1967)"은 쓴 해다)" | 본문 284줄과 정답 9는 1967, 근거 목록은 1968 이라 서로 달라 보였다. Conway: "In 1967 I submitted a paper … Datamation … published it April 1968" | 고침 |
| `2-summary.md`:247 · 260 · 462 | 확인하지 못함 | 스쿼드 "6~12명" | 2012년 글에는 스쿼드의 사람 수가 없다(트라이브의 "100 people or so"만 있다). 영상의 말은 글자로 받지 못했다 — 그대로 둔다 | 확인하지 못함 |
| `2-summary.md`:207 ~ 213 | 확인하지 못함 | 칸반의 "핵심 원칙" 다섯 | 칸반의 1차 출처(Anderson 의 책)를 열지 못했다 — 그대로 둔다 | 확인하지 못함 |
| `1-question.md`:17 · 25 / `3-answer.md` 7 · 11 | 구조 | 7번(WIP 를 1 로 두면)의 단점과 11번(1인 조직의 콘웨이)의 답은 정리 글에 없고 정답이 스스로 "내 추론"이라 밝힌다. 정리 글의 「개인·소규모 개발에 애자일을 어떻게 적용하는가」에 두 문단을 더하거나 질문을 정리 글 안의 것으로 바꾸는 안 | 정리 글만 읽고는 답의 뒷부분을 댈 수 없다. 질문을 바꾸는 일이라 고치지 않았다 | 제안 |

문장 다듬기: 없음.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### clean-code

본 것: `2-summary.md` 658줄 · `1-question.md` 38줄 · `3-answer.md` 102줄. 코드 예는 읽어서 대조했다(조각이라 그대로는 돌지 않는다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:650 | 사실 | "제프 랭어(Jeff Langr)의 클린 코드 관련 저술에서 쓰인 것으로 알려져 있으나 … (확인 필요)" → 책으로 확인되는 것은 David Scott Bernstein 의 *Beyond Legacy Code*(Pragmatic Bookshelf, 2015)이고 그 다섯째 실천이 "Create CLEAN Code"라는 것. 처음 만든 이는 확인하지 못했다고 적음 | 출판사의 책 소개와 차례: "Practice 5: Create CLEAN Code — Quality Code is Cohesive / Loosely Coupled / Encapsulated / Assertive / Non-Redundant". 랭어의 저술이라는 말의 근거는 찾지 못했다 | 고침 |
| `2-summary.md`:649 | 질문정답 | "응집도·결합도 7등급의 출처." → "응집도·결합도 등급의 출처." | 본문의 사다리는 응집도 일곱 · 결합도 여섯이다(정답 13도 그렇게 적는다) | 고침 |
| `2-summary.md`:639 | 이해 | 용어 풀이의 DRY — "단일하고 권위 있는 표현" → "단일하고 모호하지 않은, 권위 있는 표현" | 본문 467줄의 인용과 원문("single, unambiguous, authoritative")에 맞춤 | 고침 |
| `1-question.md`:32 | 구조 | 13번의 "응집도·결합도의 7등급 사다리" — 결합도는 여섯이다. "등급 사다리"로 고치는 안 | 정답 13이 "결합도는 6등급이 정본"이라고 이미 밝혀 풀 수는 있다. 질문의 글이라 고치지 않았다 | 제안 |
| `1-question.md`:11 · 14 | 구조 | 4번(SRP 와의 차이) · 5번(캡슐화와 테스트)은 답이 정리 글에 없고 힌트와 형제 주제에 기댄다. 정리 글의 E · A 절에 한 문단씩 더하는 안 | 정답 4는 스스로 그렇게 밝히고, 정답 5는 밝히지 않는다 | 제안 |
| `2-summary.md`:651 | 구조 | "스탬프 결합·내용 결합이 이 규칙(디미터 법칙)을 어긴 형태다" — 본문의 스탬프 결합 예(`order.getPayment().getAmount()`)에만 들어맞는 말이라 "본문의 스탬프 결합 예가"로 좁히는 안 | 큰 구조체를 넘기는 것 자체는 디미터 법칙과 다른 이야기다. 출처로 가릴 일이 아니라 제안으로 둔다 | 제안 |

문장 다듬기: 없음.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 3 · 확인하지 못함 0.

### design-patterns-gof

본 것: `2-summary.md` 441줄 · `1-question.md` 68줄 · `3-answer.md` 146줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:292 | 사실 | "Java 17+ 의 sealed interface + 패턴 매칭 switch" → 판 번호를 풀어 적음(sealed 는 17 에서, switch 의 패턴 매칭은 21 에서 정식 — 17 에서는 미리보기) | JEP 409(Sealed Classes, Release 17) · JEP 406(Pattern Matching for switch (Preview), Release 17) · JEP 441(Pattern Matching for switch, Release 21) | 고침 |
| `1-question.md`:24 | 사실 | 8번 "Java 17+ 의 sealed interface + 패턴 매칭 switch는" → "Java 21+ 의 …" | 위와 같다. 둘을 함께 정식으로 쓸 수 있는 것은 21 부터다 — 질문의 글이지만 사실이 틀려 고쳤다 | 고침 |
| `3-answer.md`:125 | 사실 | 정답 21의 "Java 17+에선" → "Java 21+에선" | 위와 같다 | 고침 |
| `2-summary.md`:396 | 사실 | "Martin Fowler, "Refactoring to Patterns"의 관점" → "Joshua Kerievsky, *Refactoring to Patterns*(2004, 마틴 파울러 시그니처 시리즈)의 관점" | Fowler 의 책 소개: "Refactoring to Patterns by Joshua Kerievsky 2004" | 고침 |
| `2-summary.md`:257 ~ 258 | 구조 | State 의 "기본은 전부 허용 안 함으로 두고 허용되는 전이만 오버라이드"와 "상태가 추가되면 컴파일러가 빠진 곳을 알려준다"가 함께 서려면 조건이 있다(기본 구현을 두면 컴파일러는 알려주지 않는다 — 추상 메서드로 둔 것만 알려준다). 한 문장으로 갈라 적는 안 | 글의 줄기(원고의 판단)를 건드려 제안으로 둔다 | 제안 |
| `1-question.md`:20 | 구조 | 6번(State 와 `enum + switch` 가 갈리는 때)의 첫 답은 정리 글에 그대로는 없다 | 정리 글은 `if/switch` 보다 나은 까닭만 적는다 | 제안 |
| `2-summary.md`:341 | 확인하지 못함 | `JdbcTemplate` · `RestTemplate` 을 Template Method 의 예로 드는 표 | 이 클래스들은 상속이 아니라 콜백으로 빈 단계를 받는다 — Spring 문서에서 이 분류를 가릴 대목을 찾지 않았다. 그대로 둔다 | 확인하지 못함 |

문장 다듬기: 없음.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### development-standards/legal-standards

본 것: `2-summary.md` 391줄 · `1-question.md` 17줄 · `3-answer.md` 40줄 · 조문 부록 `provisions.md` 456줄(대조에만 썼고 고치지 않았다). 인용 블록은 지금 시행되는 조문과 모두 같다 — 법은 법률 제21445호 그대로이고, 시행령은 글이 대조한 뒤 한 번 더 바뀌었으나(대통령령 제36804호, 2026-11-10 타법개정) 인용한 조문은 그대로다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:243 | 낡음 | 접근 통제 항목의 끝 "비밀번호 작성 규칙" → "인증수단의 안전한 적용·관리(지금의 고시에는 비밀번호 작성 규칙을 따로 정한 조항이 없다 — 제5조 ⑤ …)" | 고시 제2026-9호에 "작성 규칙"이라는 말이 없다. 제5조 ⑤: "개인정보처리자는 개인정보취급자 또는 정보주체의 인증수단을 안전하게 적용하고 관리하여야 한다." | 고침 |
| `2-summary.md`:221 | 낡음 | "(개인정보보호위원회 고시, 2023 통합 개정)" → "… 2023 통합 개정 — 지금의 판은 고시 제2026-9호, 2026-07-01 시행)" | 법령정보센터의 머리: "[시행 2026. 7. 1.] [개인정보보호위원회고시 제2026-9호, 2026. 7. 1., 일부개정]". 조문 부록은 이미 이 판으로 적혀 있다 | 고침 |
| `2-summary.md`:186 | 질문정답 | 자동화된 결정 절의 문단 끝에 한 문장 더함 — 기준과 절차 · 처리 방식을 미리 공개해야 한다(④ · 시행령 제44조의4) | 정답 7의 "결정 기준·절차 공개"가 정리 글에 없었다. 법 제37조의2 ④: "자동화된 결정의 기준과 절차, 개인정보가 처리되는 방식 등을 정보주체가 쉽게 확인할 수 있도록 공개하여야 한다." | 고침 |
| `2-summary.md`:383 | 낡음 | 실행 환경의 기준일 문장에 덧붙임 — 시행령은 2026-11-10 에 타법개정(대통령령 제36804호)이 있었으나 인용한 조문은 그대로다(2026-12-24 대조) | 법령정보센터의 시행령 머리와 인용 86문장의 기계 대조 | 고침 |
| `2-summary.md`:186 | 확인하지 못함 | "자동화된 결정이 이루어진다는 사실을 미리 알린 경우에는 거부권이 인정되지 않아(① 단서)" | ① 단서의 글은 "제15조제1항제1호ㆍ제2호 및 제4호에 따라 이루어지는 경우"까지다. "미리 알린"은 조문에 없다(해설의 풀이로 보인다) — 해설서를 열지 못해 그대로 둔다 | 확인하지 못함 |
| `2-summary.md` 전체 | 구조 | 절 번호가 1 · 2 · 4 · 5 → 3 · 7 → 6 의 차례로 놓인다(일곱 절 꼴에 맞추며 옮긴 자리). 번호를 읽는 차례로 다시 매기는 안 | 제목이 바뀌는 일이라 제안으로 둔다 | 제안 |

문장 다듬기: 없음.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### development-standards/operational-standards

본 것: `2-summary.md` 289줄 · `1-question.md` 17줄 · `3-answer.md` 31줄. 문제 없음 — Google SRE 책의 대목(toil 50%와 특성 · SLA 의 결과 · 골든 시그널 · blameless · "class SRE implements interface DevOps")이 글과 같고, 계산과 타임라인의 수가 서로 맞으며, 질문 일곱의 답이 모두 정리 글에 있다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:18 ~ 44 | 확인하지 못함 | ISO/IEC 20000-1:2018 의 조항 4 ~ 10 과 조항 8 의 하위 구성 · 이 판이 지금도 현행인지 | iso.org 의 표준 쪽이 자동 요청을 막는다(403). 표준 본문은 유료다 — 그대로 둔다 | 확인하지 못함 |
| `2-summary.md`:41 ~ 42 | 구조 | 8.5 의 "이행"(transition)과 8.6 의 "이행"(fulfilment)이 같은 낱말이다. 8.6 쪽에 "요청을 들어주는 일"이라고 한 번 풀어 주는 안 | 영어 이름을 출처로 확인하지 못해 고치지 않았다 | 제안 |
| `2-summary.md` 전체 | 구조 | 절 번호가 2.4 → 2.6, 3.3 → 3.5 로 건너뛰고 2.5 · 3.4 가 「장애 시나리오와 대처」에 있다 | 제목이 바뀌는 일이라 제안으로 둔다 | 제안 |

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

## 묶음 02 (2026-12-24) — development-standards/quality-standards · development-standards/security-standards · failure-point-checklist · solid-principles

이 묶음의 네 주제에도 `4-study.md` 가 없다. 대조한 출처(모두 2026-12-24 에 받음 — 받은 원문은 저장소에 싣지 않았다):

| 출처 | 대조한 것 |
|---|---|
| ISO/IEC 25010:2023 의 공개 미리보기(표준의 앞쪽 — 머리말 · 소개 · 용어 3.4.4 까지. iTeh 의 표본 PDF) | 머리말의 바뀐 점: "Safety has been added as a quality characteristic with subcharacteristics, i.e. operational constraint, risk identification, fail safe, hazard warning and safe integration." · "Usability and portability have been replaced with interaction capability and flexibility respectively." · "Inclusivity and self-descriptiveness, resistance, and scalability have been added as subcharacteristics of interaction capability, security, and flexibility respectively." · "User interface aesthetics and maturity have been replaced with user engagement and faultlessness respectively." · "Accessibility has been split into inclusivity and user assistance." · 사용 품질이 25019 로 옮겨짐 |
| ISO 25000 포털 <https://iso25000.com/index.php/en/iso-25000-standards/iso-25010>(정리 글이 단 참고 — ISO 의 것은 아니다) · arc42 "Update on ISO 25010, version 2023" | 아홉 특성과 하위 특성의 이름 · 하위 특성의 한 줄 뜻(기능 적합성 ~ 신뢰성) |
| OWASP Top 10:2025 — Introduction · A01 · A02 · A09 · A10 · "Establishing a Modern Application Security Program" <https://owasp.org/Top10/2025/> | 열 항목의 이름과 차례 · "two new categories and one consolidation" · SSRF "has been rolled into this category" · A02 "moved up from #5 in 2021 to #2 in 2025" · A03 이 A06:2021 의 확장 · A09 "voted into a position in the list from the community survey" · A10 "failing open" · "anyone wanting to adopt an application security standard to use the OWASP … ASVS" |
| OWASP ASVS 5.0.0(공식 저장소의 `v5.0.0_release` — `5.0/en/` 의 머리 글 셋과 V6 · V8 · V11) | 2025-05-30 릴리즈 · "around 350 requirements which are divided into 17 chapters"(세어 보면 345) · 17 챕터의 이름 · L1 "a critical starting point" · L2 "Most applications should be striving to achieve this level" · L3 "the highest levels of security" · "Level 1 is not necessarily penetration testable by an external tester without internal access to documentation or code" · 6.2.1(8자) · 6.2.9(64자) · 6.2.12(유출 비밀번호) · 8.2.2 · 8.3.1 · 11.4.2 |
| NIST CSRC — SP 800-218 <https://csrc.nist.gov/pubs/sp/800/218/final> · SP 800-218 Rev. 1 초안 <https://csrc.nist.gov/pubs/sp/800/218/r1/ipd> | v1.1 이 2022년 2월의 최종본 · v1.2 는 "Initial Public Draft"(2025-12-17, 의견 마감 2026-01-30 — "public comment period is CLOSED") · Rev. 1 의 최종본 쪽은 아직 없다(404) |
| 미 관리예산처 M-22-18(2022-09) · M-26-05(2026-01-23) | M-22-18 "required to obtain a self-attestation from the software producer" · M-26-05 "OMB Memoranda M-22-18 and M-23-16, a companion policy, are hereby rescinded." · "Agencies may choose to use … the Secure Software Development Attestation Form." |
| Apache Kafka 4.1 — Topic · Producer · Consumer 설정 문서 · `KafkaConsumer` javadoc | 설정 이름 `unclean.leader.election.enable`(기본 false — "replicas not in the ISR set to be elected as leader as a last resort") · `min.insync.replicas` · `acks` · `enable.idempotence` · `enable.auto.commit` 기본 true · "Using automatic offset commits can also give you 'at-least-once' delivery, but the requirement is that you must consume all data returned from each call to poll(Duration) before any subsequent calls, or before closing the consumer. If you fail to do either of these, it is possible for the committed offset to get ahead of the consumed position, which results in missing records." |
| Spring Boot 3.0 Migration Guide(공식 저장소 위키) | "Jakarta EE now uses jakarta packages rather than javax." |

손으로 다시 계산한 것: solid-principles 의 정사각형 예(`setWidth(5)` → `setHeight(4)` 뒤 넓이 16) · 저장소 인터페이스의 메서드 수 8 과 "안 쓰는 메서드 7개".

### development-standards/quality-standards

본 것: `2-summary.md` 319줄 · `1-question.md` 23줄 · `3-answer.md` 31줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:101 · 119 · 251 | 사실 | "accessibility는 inclusivity로 이어지고 … user assistance·self-descriptiveness가 신규 추가" · "user assistance (2023 신규)" · "user assistance는 신규" → accessibility 가 inclusivity 와 user assistance 둘로 나뉘고 self-descriptiveness 가 새로 들어왔다 | 표준 머리말 "Accessibility has been split into inclusivity and user assistance." | 고침 |
| `3-answer.md`:11 | 질문정답 | 2번 정답의 "user assistance와 self-descriptiveness가 신규 추가됐다" → 정리 글과 같게(둘로 나뉨 · self-descriptiveness 가 새로 들어옴). 질문의 글은 그대로 둔다 | 위와 같음 | 고침 |
| `2-summary.md`:116 ~ 120 · `3-answer.md`:11 | 확인하지 못함 | user assistance 의 뜻을 "도움이 필요한 순간 제품이 도움을 주는가"로 적었다. 포털의 뜻풀이는 "Degree to which a product can be used by people with the widest range of characteristics and capabilities to achieve specified goals in a specified context of use"(옛 accessibility 의 뜻)이고, inclusivity 는 "people of various backgrounds"다. 이대로면 "스크린리더·키보드만으로도" 물음은 user assistance 쪽에 가깝다 | 표준의 용어 절(3.4.7 언저리)은 미리보기에 없고 iso.org 는 자동 요청을 막는다(403). 포털은 1차 출처가 아니라 고치지 않았다 — 표준 본문을 볼 수 있으면 두 항목의 뜻과 물음을 다시 맞추는 안 | 확인하지 못함 |
| `2-summary.md`:293 ~ 294 · 311 · 315 | 확인하지 못함 | iso.org 의 25010 · 25019 쪽이 지금도 열리는지 · 9126 의 해(2001) · 25022 · 25023 · 25040 의 이름 | iso.org 가 403. 25019 로 사용 품질이 옮겨진 것만 머리말로 확인했다 | 확인하지 못함 |

문장 다듬기: 없음.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### development-standards/security-standards

본 것: `2-summary.md` 306줄 · `1-question.md` 23줄 · `3-answer.md` 34줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:38 | 낡음 | "미 행정명령 EO 14028 이후 연방 조달의 사실상 요구 기준." → EO 14028 뒤 연방 기관이 공급자의 자기 증명을 받아야 했으나(M-22-18) 2026년 1월 M-26-05 가 그 지침을 폐지해 지금은 기관이 골라 쓰는 참고 기준 · 최종본은 v1.1, v1.2 는 초안 | M-26-05 "M-22-18 and M-23-16 … are hereby rescinded" · NIST CSRC 의 두 쪽 | 고침 |
| `2-summary.md`:23 | 사실 | 따옴표 안의 "L1이 … 블랙박스 침투테스트만으로 검증 가능한 수준은 아니다" → "… 반드시 검증할 수 있는 것은 아니다"(문서 · 코드를 보지 못하는 외부 시험자라는 조건도 넣음) | ASVS 5.0 "Level 1 is not necessarily penetration testable by an external tester without internal access to documentation or code" — 원문은 "늘 못 한다"가 아니다 | 고침 |
| `2-summary.md` 전체 | 구조 | 절 번호가 2 · 3 · 4 · 5 로 나오고 "1. OWASP Top 10 (2025)" 가 「장애 시나리오와 대처」 아래 맨 뒤에 있다. 「전체 흐름」은 Top 10 → ASVS → SSDF 의 차례로 읽으라고 한다 — Top 10 의 개요 표만이라도 앞에서 먼저 보이는 안 | 제목과 차례가 바뀌는 일이라 제안으로 둔다 | 제안 |

질문 일곱의 답은 모두 정리 글에 있다(SSRF 의 흡수 · fail-open · 세 기준의 층 · 레벨의 기준 · A02 와 가드레일). 문장 다듬기: 없음.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### failure-point-checklist

본 것: `2-summary.md` 219줄 · `1-question.md` 29줄 · `3-answer.md` 109줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:95 · 114 · 187 · 197 · `3-answer.md`:25 · 80 | 사실 | 설정 이름 `unclean.leader.election`(`=false`) → `unclean.leader.election.enable`(`=false`) · 용어 풀이에 "(ISR에 들지 못한)"을 덧붙임 | Kafka 4.1 Topic 설정 문서의 이름이 `unclean.leader.election.enable` 이다 — 앞의 이름으로는 설정이 먹지 않는다 | 고침 |
| `2-summary.md`:211 | 사실 | "처리 전에 커밋하면(auto-commit 기본값의 함정)" → "(기본값인 자동 커밋도, 받은 메시지를 다 처리하기 전에 다음 poll을 부르거나 컨슈머를 닫으면 같은 꼴이 된다)" | `KafkaConsumer` javadoc — 자동 커밋도 받은 것을 다 처리한 뒤 다음 `poll` 을 부르면 at-least-once 다. 기본값 자체가 유실을 만드는 것이 아니다 | 고침 |
| `3-answer.md`:56 | 질문정답 | 6번 질문은 "처리 전에 커밋하면 무엇이, 후에 커밋하면 무엇이 생기는가 · 왜 후자가 나은가"를 묻는데 6번 정답의 본문에는 그 답이 없고 글 끝의 `[Claude 추가]` 로 미뤄져 있었다 → 정답의 첫 줄에 답(전 = 유실 · 후 = 중복 · 중복은 멱등 소비로 흡수)을 적고 정리 글의 어느 대목인지 밝혔다 | 정리 글 211줄(「[Claude 추가] 더 알면 좋은 것」의 첫 항목)에 있는 내용이다 | 고침 |
| `3-answer.md`:56 · 105 | 사실 | "유실은 되돌릴 수단이 없다"(56 은 이번에 새로 쓴 줄, 105 는 본래 있던 줄) → "유실된 메시지는 저절로 다시 오지 않는다" + 유실을 알아채고 보존 기간 안에 오프셋을 되돌려야만 다시 읽을 수 있다는 것 | `KafkaConsumer` javadoc "a consumer can re-consume older records" — 브로커에 남아 있는 동안은 되돌릴 수 있어 앞의 말은 너무 넓다 | 고침(출처 대조로 바로잡음) |

문장 다듬기: 없음.

갈래별 수: 사실 3 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### solid-principles

본 것: `2-summary.md` 903줄 · `1-question.md` 56줄 · `3-answer.md` 98줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:43 | 질문정답 | "자세한 건 이 폴더의 1-question.md 1번 질문에서 다룬다" → "3번 질문" | SRP 의 판정 기준과 응집도의 차이를 묻고 답하는 것은 3번이다(1번은 원칙 사이의 우선순위) | 고침 |
| `3-answer.md`:11 ~ 13 | 질문정답 | 2번 정답의 "충돌 해소 4개가 전부 이 축으로 환원된다"(든 것은 셋) → "넷 가운데 셋이 이 물음으로 풀린다" + 나머지 하나(ISP ↔ 파일 수)의 푸는 법을 정리 글대로 적음 · 정리 글에 없는 "동작의 정확성"은 "(정리 글 밖의 덧붙임)"으로 갈라 뒤에 둠 | 정리 글 「충돌하는 지점」의 넷 — ISP ↔ 파일 수는 "구현은 한 클래스로 합쳐도 된다"로 푼다 | 고침 |
| `2-summary.md`:797 | 낡음 | 위반 신호의 `javax.persistence` → `jakarta.persistence`(Spring Boot 2까지는 `javax.persistence`) | Spring Boot 3.0 Migration Guide "Jakarta EE now uses jakarta packages rather than javax" | 고침 |
| `2-summary.md`:476 | 구조 | 표의 "빠트리면 — 좋은 instanceof: 컴파일 시점에 드러난다". `instanceof Cancellable` 로 좁히는 자리에서는 새 타입이 `Cancellable` 을 빠트려도 컴파일 오류가 아니라 거절 쪽 가지로 간다 — 컴파일 오류가 되는 것은 `Cancellable` 을 받는 함수에 넘길 때다. 칸을 "`Cancellable` 을 받는 함수에 넘기면 컴파일 오류"로 좁히는 안 | 글쓴이의 표를 고쳐 쓰는 일이라 제안으로 둔다 | 제안 |
| `1-question.md`:30 ~ 50 · `3-answer.md`:70 ~ 100 | 확인하지 못함 | 7번의 `replayWithLsn` 과 정답의 `Recovery.kt` 발췌가 원본 코드와 같은지 | 원본 저장소가 이 저장소 밖이다. `project/db-engine/08-01-wal-recovery/2-summary.md` 의 설명(1패스에서 `perTxInserts` · `committed` / `aborted` 를 모으고 2패스에서 커밋된 것만 반영 · `replay` 는 `replayWithLsn` 의 래퍼)과는 어긋나지 않는다 | 확인하지 못함 |

문장 다듬기: 2줄 — "도메인 파일에서의 변경이 일어나지 않는다" → "도메인 파일은 바뀌지 않는다"(136) · "그래서 자기 방어를 하게 된다면," → "그래서 호출자는 이렇게 자기 방어를 하게 된다."(450 — 쉼표로 끊긴 채 코드로 넘어가던 문장).

갈래별 수: 사실 0 · 질문정답 2 · 낡음 1 · 이해 0 · 문장 2 · 구조 제안 1 · 확인하지 못함 1.
