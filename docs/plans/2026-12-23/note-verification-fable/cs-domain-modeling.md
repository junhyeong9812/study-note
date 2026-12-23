# cs/domain-modeling — 글 검증 기록

- 무엇을: `cs/domain-modeling/` 의 주제를 다섯씩 묶어 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 본다.
- 어떻게: 사실은 글이 단 1차 출처(공식 문서 · 명세 · 원문 PDF · 공식 저장소)를 직접 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 고치는 범위: 제목 · 질문 번호와 수 · 파일 이름은 그대로 두고, 확인된 틀림 · 어긋남 · 뜻이 안 통하는 문장 · 어색한 문장만 고쳤다. 절의 차례와 큰 줄기는 제안으로만 남긴다.

## 묶음 01 (01 ~ 05)

- 기준: `origin/main` a6b11ef7 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · 생성 문서 비교 통과.
- 이 다섯 주제에는 `4-study.md` 가 없어 세 파일만 봤다.
- 실험: 이 PC 에는 JDK 8 실행 환경만 있고(컴파일러 없음) Docker 를 쓰지 않아, 글의 실험(JDK 21 · Hibernate 6.6.29 · PostgreSQL 17)은 다시 돌리지 못했다. 출력과 "관찰" 줄 · 정답의 수치를 읽어서 대조했다.
- 대조한 출처(직접 받음, 2026-12-23): Evans 『DDD Reference』(2015) PDF · Fowler bliki `AnemicDomainModel` · `POJO` · `UbiquitousLanguage` · `EvansClassification` · `ValueObject` · PoEAA 「Service Layer」(InformIT) · Vernon "Effective Aggregate Design" 1 ~ 3부 PDF · Hibernate ORM 6.6 User Guide · Jakarta Persistence 3.1 명세 · Spring Data JDBC 문서 · Spring Framework 6.2.x 소스 둘(`gh api`) · NASA MCO 사고조사위원회 1단계 보고서 PDF · SIX `list-one.xml`.

### 01-domain-vs-application-logic

- 본 것: `2-summary.md` 285줄 · `1-question.md` 18줄 · `3-answer.md` 57줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:225 | 이해 | "서비스 밖에서 상태 setter를 부르지 않는지" → "`domain` 패키지 밖에서 상태 setter를 부르지 않는지" | 같은 글 「2. 사본을 찾는다」의 진단 명령이 "상태를 서비스·컨트롤러가 직접 바꾸는 곳"을 찾으려고 `setStatus(` 를 `/domain/` 밖에서 찾는다 — "서비스 밖"이면 애플리케이션 서비스의 setter 호출이 허용돼 이 명령과 어긋난다. 도메인 서비스의 setter 호출(장애 4)은 `domain` 패키지 안이라 이 규칙으로도 잡히지 않는다 | 고침 |
| 3-answer.md:39 (정답 6) | 질문정답 | "권한 확인(인증 · 인가)은 애플리케이션 서비스가 하고 면제 규칙의 판단은 엔티티가 한다"가 정답에만 있다 → 정리 글 「3. 판단을 엔티티로 옮기고…」의 상담원 예외 줄에 한 문장을 더하는 안 | 정리 글 216줄은 "명시적 인자로 넣는다"까지만 적는다. 질문 6 은 정리 글만으로 답할 수 있어(어디에 · 어떻게) 틀림은 아니다 | 제안 |
| 2-summary.md:67 · 279 | 사실 | "4장의 그림 4.2(온라인 뱅킹 이체)" 의 그림 번호 | 글은 2003 최종 원고 PDF 로 대조했다고 적는다. 그 원고와 책 본문은 공개된 1차 출처가 아니라 열지 못했다(dddcommunity 의 목차에는 그림 번호가 없다) | 확인하지 못함 |

- 맞음을 확인한 것: 애플리케이션 계층 인용문과 도메인 계층 정의(Fowler `AnemicDomainModel` 이 옮긴 Evans 원문과 글자 일치 · 글의 날짜 2003-11-25) · Stafford 의 domain logic / application logic / workflow logic(InformIT 본문) · DDD Reference 「Layered Architecture」의 "eliminate any dependency on infrastructure…" · "depends only on the layers below" · "Hexagonal Architecture may serve as well or better" · Vernon 1부의 "it is a rule of thumb and should be the goal in most cases" · 원본 노트를 가리키는 절 이름 다섯(실제 제목과 일치) · 실험 출력과 관찰 · 정답 4 · 5 의 수(2/3 · 0/3 · 3파일 · 1파일).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 02-pojo-and-persistence-ignorance

- 본 것: `2-summary.md` 277줄 · `1-question.md` 18줄 · `3-answer.md` 60줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:42 (정답 6) | 질문정답 | "리스너에는 엔티티 대신 필요한 값(id·DTO)을 넘기고, 리스너가 자기 트랜잭션에서 다시 읽는다." → "세션 밖에서 쓸 데이터는 조회 시점에 DTO로 만들어 내보낸다. 리스너에는 엔티티 대신 그 값(id·DTO)을 넘기고, 더 필요한 것은 리스너가 자기 트랜잭션에서 다시 읽는다." | 질문 6 은 "대처 세 가지"를 묻는데 셋째가 정답에만 있었다. 정리 글 장애 2 의 대처는 트랜잭션 경계 안으로 · 조회 시점에 DTO 로 · fetch join 이다 — 정답의 셋째를 정리 글의 "DTO 로 내보낸다"에 이었다 | 고침 |
| 2-summary.md:227 | 이해 | "(원본 01 회색지대 4)" → "(01번의 원본 노트 「경계의 회색지대」 회색지대 4)" | "원본 01"이 가리키는 글이 드러나지 않는다(이 주제의 원본은 `pojo` 이고 회색지대는 01번의 원본 `domain-vs-application-logic` 에 있다 — 그 글의 `#### 회색지대 4` 확인) | 고침 |

- 맞음을 확인한 것: Fowler `POJO`(2003-12-08 · Parsons · MacKenzie · 2000년 9월 발표 · "fancy name") · Hibernate 6.6 가이드의 절 번호(3.4.1 ~ 3.4.7 · 3.3.11 · 6.2.2)와 표의 세 줄(생성자 가시성 · final · 접근자) · "persistent identity = Java identity inside a session" · 3.3.11 의 record 임베더블 예 · in-line dirty tracking 의 풀이 · 원본 노트를 가리키는 절 이름 넷 · 실험 출력과 관찰 · 정답 9 의 수(0.78 ~ 1.44 ms · 3808 ~ 4117 ms · 재실행 범위).
- 최신성: Hibernate 6.6 가이드 주소가 지금도 같은 판을 낸다. 글의 문장은 모두 "6.6" · "6.6.29" 로 판을 못박아 적혀 있어 고칠 것이 없다.
- 문장 다듬기: 2줄 — "ORM 요구가 생성자 설계를 끌어당긴다" → "ORM의 요구가 생성자 설계에 영향을 준다"(인자 없는 생성자가 하나 더 필요할 뿐 다른 생성자는 자유롭게 둘 수 있어 "정해진다"로는 적지 않는다) · 코드 주석 "프록시를 견디는 동등성" → "프록시와 비교해도 맞는 동등성".
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 03-ubiquitous-language

- 본 것: `2-summary.md` 279줄 · `1-question.md` 18줄 · `3-answer.md` 59줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:230 | 사실 | "…\"Small Forces\"가 미터 단위를 쓰지 않은 것으로 판정했다 … 받는 쪽은 미터 단위로 가정해" → "…미터법 단위(metric units)를 쓰지 않은 것으로 … 받는 쪽은 미터법 단위로 가정해" | 보고서 원문: "the failure to use metric units in the coding of a ground software file, “Small Forces,”" · "the trajectory modelers assumed the data was provided in metric units per the requirements" <https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf> — 요구된 단위는 뉴턴·초라 "미터"가 아니라 미터법 단위다 | 고침 |
| 3-answer.md:57 (정답 9) | 사실 | 같은 두 곳("미터 단위" → "미터법 단위(metric units)" · "미터법 단위로 가정해") | 위와 같음 | 고침 |
| 3-answer.md:11 (정답 1) | 질문정답 | "번역 노력이 깊은 모델 통찰을 막는다"가 정답에만 있다 → 정리 글 「1. 언어가 갈라진 프로젝트」의 Evans 2장 목록에 한 줄을 더하는 안 | 질문 1 의 "해악 세 가지"는 정리 글의 세 줄로 답이 된다 — 덧붙은 한 문장만 정리 글에 없다. 책 본문 문장이라 출처를 열지 못해 정리 글에 옮기지 않았다 | 제안 |
| 2-summary.md:55 · 61 | 사실 | 2장 그림의 이름 · "하나의 모델을 전제하고 여러 모델의 공존은 14장으로 넘긴다" | 2003년 책 본문에만 있는 것이라 열지 못했다(DDD Reference 2015 에는 없다) | 확인하지 못함 |

- 맞음을 확인한 것: DDD Reference 「Ubiquitous Language」의 "Therefore" 세 문장 · "Recognize that a change in the language is a change to the model." · "Translation blunts communication and makes knowledge crunching anemic." · "Domain experts should object to terms…"(Reference 와 Fowler `UbiquitousLanguage` 2006-10-31 둘 다) · 처방이 4쪽에 있다는 쪽수 · MCO 보고서의 날짜(1999-11-10) · 소실일(1999-09-23) · N-s 와 lbf-s · 4.45배 · 실험 A 의 집계(5 / 5 / 2 / 3 — 주문 여섯 건을 손으로 다시 셌다) · 실험 C 의 4건.
- 같은 영역에 알릴 것: `28-dm-incidents/2-summary.md` 의 그림(49줄)과 57줄 · `3-answer.md` 8줄도 "미터 단위"라 적는다(같은 보고서) — 그 주제를 맡는 묶음이 본다.
- 문장 다듬기: 2줄 — "외부 API를 두들기거나" → "외부 API에 요청이 몰리거나" · "반대로 `completedAt`처럼 허용하고 싶은 이름도 잡히므로" → "같은 까닭으로 `completedAt`처럼…"(둘 다 부분 문자열 일치의 결과라 반대가 아니다).
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 1 · 확인하지 못함 1.

### 04-entities-and-value-objects

- 본 것: `2-summary.md` 327줄 · `1-question.md` 18줄 · `3-answer.md` 87줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:128 | 질문정답 | 대안 두 가지를 적은 문장 뒤에 덧붙임: "가이드는 natural-id 쪽이 가장 좋다(\"best\")고 적되, 유일성을 보장하는 것이 엔티티 식별자뿐일 때가 있다고 덧붙인다 — 업무 키가 있어야 쓸 수 있는 방법이다." | 질문 5 는 "대안 두 가지와 각 대가"를 묻는데 natural-id 쪽의 대가가 정답에만 있었다. Hibernate 6.6 가이드 3.4.7: "Although using a natural-id is best for equals and hashCode, sometimes you only have the entity identifier that provides a unique constraint." <https://docs.hibernate.org/orm/6.6/userguide/html_single/Hibernate_User_Guide.html> | 고침 |
| 2-summary.md:111 | 사실 | 관찰의 "장바구니에서 500원짜리 줄을 지우지 못한다" — 출력에는 `list.remove(같은 값)=false` 만 있고 500원이 보이지 않는다 | 실험 코드가 저장소에 없어 출력의 "같은 값"이 500원인지 대조하지 못했다. 실험 기록이라 고치지 않았다 | 확인하지 못함 |

- 맞음을 확인한 것: DDD Reference 의 Entities("thread of identity" · "The model must define what it means to be the same thing." · "aka Reference Objects" · 구분 수단 둘)와 Value Objects(불변 · Side-effect-free Functions · 식별성을 주지 않음 · "hurt system performance, add analytical work, and muddle the model") · 문서의 CC BY 4.0 표기 · Fowler `EvansClassification`(2005-12-14 · "One clear division…") · `ValueObject`(2016-11-14) · Hibernate 가이드 3.4.7 의 네 줄과 Example 136 ~ 145 · Example 142 의 `Set` 계약 설명 · "workaround"의 두 조건 · Jakarta Persistence 3.1 §2.6 의 "not sharable … undefined semantics" · SIX `list-one.xml` 의 공표일(2026-09-17 — 지금도 같은 판)과 KRW 0 · USD 2 · JPY 0 · KWD 3 · 정답 5 의 "often not feasible".
- 문장 다듬기: 2줄 — "원시값 `long`은 이 자리를 갖지 못한다" → "원시값 `long`에는 이런 검사를 둘 자리가 없다" · "불변으로 두면 공유해도 교체만 가능해 새지 않는다" → "불변으로 두면 공유해도 바꾸는 길이 교체뿐이라, 한쪽의 변경이 다른 쪽으로 새지 않는다".
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 1.

### 05-aggregates-and-invariants

- 본 것: `2-summary.md` 337줄(고친 뒤 338줄) · `1-question.md` 18줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:68 (새 줄) | 질문정답 | 「2. Vernon … 4규칙」에 한 줄을 더함: "2부(규칙 3): 다른 애그리거트의 객체 참조를 들고 있지 않으면, 그 참조를 따라가 같은 트랜잭션에서 함께 고칠 수 없다. 서비스가 ID로 따로 꺼내 고치는 것까지 막지는 못한다 — 한 요청에서 여러 애그리거트를 참조한다고 둘 이상을 고쳐도 되는 것은 아니라고 Vernon은 적는다. 또 참조를 미리 불러오지 않으니 애그리거트가 작아져, 불러오는 시간과 메모리가 덜 든다." | 질문 3 은 "각 규칙이 막는 실패"를 묻는데 규칙 3 이 막는 것이 정답 표에만 있었다. Vernon 2부: "If you don't hold any reference, you can't modify another aggregate." · "Reference by identity doesn't completely prevent navigation through the model." · "referencing multiple aggregates in one request does not give license to cause modification on two or more of them." · "Aggregates with inferred object references are thus automatically smaller because references are never eagerly loaded. The model can perform better because instances require less time to load and take less memory." <https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_2.pdf> | 고침 |
| 2-summary.md:118 | 이해 | "…는 구조는 크기와 무관하게 남는다" → "…는 구조는 그 수치가 달라져도 남는다" | 앞 문장은 충돌 **수**가 사용자 수 · 작업 시간에 따라 달라진다는 말인데, 이 절은 애그리거트의 크기를 다루므로 "크기와 무관하게"가 "애그리거트 크기와 무관하게"로 읽혀 절의 결론과 반대가 된다. 정답 4 의 같은 문장("수치는 … 바뀐다. 구조는 남는다")에 맞췄다 | 고침 |
| 2-summary.md:149 | 이해 | "이 쓰기 왜곡을 막지 않는다" → "이 쓰기 왜곡(write skew — 각자 읽은 값으로 판단한 뒤 서로 다른 행을 써서, 합쳐 보면 규칙이 깨지는 이상 현상)을 막지 않는다" | 풀이 없이 처음 나온 용어. 이어 가리키는 `database/14` 는 이 현상을 "write skew"로만 적어 낱말로 이어지지 않았다 | 고침 |
| 2-summary.md:246 ~ 249 | 구조 | 실험 C 끝의 예외 이름 문단(부트스트랩 방식별 예외 · Spring 의 변환)이 한 불릿에 여섯 문장이다 → 장애 1 의 "보이는 형태"와 합쳐 한 곳에서 표로 보이는 안 | 같은 예외 이름이 실험 C 끝과 장애 1 두 곳에 나뉘어 길게 적혀 있다. 절의 글을 옮기는 일이라 고치지 않았다 | 제안 |

- 맞음을 확인한 것: Vernon 1부의 불변식 정의("a business rule that must always be consistent" · transactional = "immediate and atomic") · Bill · Joe 시나리오 · "properly designed aggregate … one aggregate instance per transaction in all cases" · Hedhman 의 70% / 30%("two to three total entities" · "doesn't indicate that all domain models will have a 70/30 split") · "strip all aggregates bare, and as a result fail to protect true invariants" · 구매 주문 예 인용 · 2부의 네 까닭(User Interface Convenience · Lack of Technical Mechanisms · Global Transactions · Query Performance)과 user-aggregate affinity · "Ask Whose Job It Is"(2부 · 3부) · 3부의 네 규칙 목록 · DDD Reference Aggregates 의 다섯 문장 · Spring Data JDBC 문서의 정의 세 줄 · Jakarta Persistence 3.1 §3.4.2 의 "All non-relationship fields and properties and all relationships owned by the entity are included in version checks." · Hibernate 가이드 27.1.7 과 "Jakarta Persistence OptimisticEntityLockException" 표현 · Spring Framework 6.2.x 의 두 변환(`EntityManagerFactoryUtils` 393 ~ 394줄 · `HibernateJpaDialect` 328 ~ 335줄) · 실험 A · B 의 출력과 관찰의 범위(출력의 여섯 측정이 모두 적힌 범위 안) · 정답 4 · 5 의 수.
- 최신성: PostgreSQL 17 · Hibernate 6.6 · Spring Framework 6.2.x 는 모두 글이 판을 못박아 적었고 가리키는 문서 · 가지가 지금도 열린다. 고칠 것이 없다.
- 문장 다듬기: 5줄 — "같은 경계로 트랜잭션과 분산을 다스린다" → "같은 경계를 트랜잭션과 분산의 단위로 쓴다" · "그 결정이 더 건전하다고 적는다" → "더 타당하다고 적는다"(정리 글과 정답 6) · "애그리거트를 앙상하게 벗겨" → "애그리거트를 지나치게 깎아 내" · 정답 5 "한 명만 이기고, 진 쪽은" → "한 번에 한 명만 성공하고, 실패한 쪽은"(모두 합치면 세 명이 성공한다).
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 5 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합

- 본 줄 수 1,933 · 고침: 사실 2 · 질문정답 3 · 낡음 0 · 이해 4 · 문장 11줄 · 제안 3 · 확인하지 못함 3.
- 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문 번호와 수(주제마다 9) · 파일 목록은 `origin/main` 과 같다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 Evans 2003년 책을 "최종 원고 PDF 로 대조"했다고 적는데 그 원고는 공개 출처가 아니다 — DDD Reference(2015) PDF 와 Fowler bliki 가 옮긴 인용문으로 대조되는 것만 확인하고, 책에만 있는 것(그림 번호 · 장 넘김)은 "확인하지 못함"으로 적는다.
- 되풀이되는 꼴: 질문이 "셋" · "각 대가" · "각 규칙이 막는 것"을 묻는데 그 가운데 하나가 정답에만 있다(02 · 04 · 05). 정답의 줄을 정리 글의 절과 하나씩 맞춰 본다.
- `28-dm-incidents` 는 "metric units"를 "미터 단위"로 옮긴 곳이 있다(정리 글의 그림 · 57줄, 정답 글 8줄) — 03 에서 "미터법 단위"로 고친 것과 맞춘다.

## 묶음 02 (06 ~ 10)

- 기준: 묶음 01 의 끝 1dc76fdb(`origin/main` a6b11ef7 위) · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 통과 · 생성 문서 비교 통과.
- 동기화 스크립트 테스트 35: 되풀이해 돌리면 대부분 통과하고, 가끔 `test_실제_요청_연결이_안_되면_열_번_뒤_실패한다` 하나가 실패한다(일곱 번 가운데 두 번을 봤다)(기다린 시간의 목록에 다른 테스트의 값이 섞여 든다 — 돌릴 때마다 결과가 달라지는 테스트다). 이 묶음은 `scripts/` 를 건드리지 않았고 스크립트는 범위 밖이라 고치지 않았다.
- 이 다섯 주제에도 `4-study.md` 가 없어 세 파일만 봤다.
- 실험: JDK 21 · PostgreSQL 17 · Spring 6.2.11 · Hibernate 6.6.29 실험은 다시 돌리지 못했다. 출력의 수를 손으로 다시 셌고(06 의 첫 위반 분포 합 9,974 · 불법 상태 17 · 도달 상태 7, 07 · 08 의 `diff --stat` 줄 수, 10 실험 A 의 스무 건을 규칙 v1 · v2 로 다시 계산), 09 의 소스 경로는 해당 태그의 소스를 받아 대조했다.
- 대조한 출처(직접 받음, 2026-12-23): Fowler bliki `AnemicDomainModel` · `CommandQuerySeparation` · `EvansClassification` · Vernon 『IDDD』 1장 InformIT 발췌(2쪽) · 같은 책 Pearson 견본 PDF(목차 · 장 안내) · Vernon "Effective Aggregate Design" 1 · 2부 · PoEAA 카탈로그 다섯 쪽(Transaction Script · Table Module · Domain Model · Service Layer · Repository) · PoEAA 「Service Layer」(InformIT) · Evans · Fowler "Specifications" PDF · Evans 『DDD Reference』(2015) PDF · Evans 2003년 책의 목차(InformIT) · Spring Data JPA 문서 「Transactionality」 · 「Query Methods」 · Spring Data Commons 「Publishing Events from Aggregate Roots」 · Spring Data JDBC 「Why Spring Data JDBC?」 · Spring Security 「Method Security」 · Spring Framework 「Using @Transactional」 · 「Transaction-bound Events」 · `TransactionSynchronization` Javadoc(6.2.x · current) · Spring Framework v6.2.11 소스 여섯(`gh api`) · 이슈 #30679 · #31414 · #31907 · pgjdbc REL42.7.4 `PgConnection` · HikariCP `ProxyConnection` · Hibernate ORM 6.6 User Guide · Jakarta Persistence 3.1 명세. 글이 "요약으로 확인"했다고 적은 PoEAA 2장 요약 블로그도 받아 글의 문장과 맞춰 봤다(2차 자료).

### 06-anemic-vs-rich-model

- 본 것: `2-summary.md` 269줄 · `1-question.md` 18줄 · `3-answer.md` 62줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:51 | 낡음 | "지금 시장의 프레임워크 대부분이 … 부추긴다" → "책을 쓴 당시(발췌 2012) 시장의 프레임워크 대부분이 … 부추겼다(원문 인용)" | Vernon 의 문장은 "Just about every framework on the market today requires, and therefore promotes, the use of public properties on simple objects." 이고 발췌의 날짜는 Nov 9, 2012 다 <https://www.informit.com/articles/article.aspx?p=1944876&seqNum=2> — "지금"으로 옮기면 2026년의 사실처럼 읽힌다 | 고침 |
| 3-answer.md:17 (정답 2) | 낡음 | "시장의 프레임워크 대부분이" → "책을 쓴 당시(발췌 2012) 시장의 프레임워크 대부분이 … 부추겼다" | 위와 같음 | 고침 |
| 2-summary.md:188 | 이해 | "원본 pojo 「현대 자바」" → "「현대 자바에서의 모습」" | 가리키는 글의 절 제목이 `### 현대 자바에서의 모습` 이다(Lombok `@Data` · `@Setter` 대목이 그 절에 있음을 확인) | 고침 |
| 3-answer.md:43 (정답 6) | 질문정답 | "프록시가 필요하면 클래스 · 메서드를 final 로 하지 않는다"가 정답에만 있다 → 정리 글 실험 C 의 관찰에 한 구절을 더하는 안 | 정리 글은 "(요구사항은 02번 표)"로 넘긴다. 질문 6 은 정리 글의 두 가지(필드 접근 · `protected` 인자 없는 생성자)로 답이 되어 틀림은 아니다 | 제안 |
| 2-summary.md:193 | 사실 | "Evans 4장은 … Smart UI 같은 단순한 접근이 맞을 수 있다고 쓴다" | 2003년 책 본문에만 있다(DDD Reference 2015 에는 Smart UI 항목이 없다) — 열지 못했다 | 확인하지 못함 |

- 맞음을 확인한 것: Fowler 글의 날짜(2003-11-25) · "bags of getters and setters" · "contrary to the basic idea of object-oriented design; which is to combine data and process together" · "procedural style design" · "you essentially end up with Transaction Scripts" · "Domain Models aren't always the best tool" · Evans 애플리케이션 계층 인용 · Vernon 의 두 질문(Table 1.3)과 "Hint: The correct answers are either “Yes” to both questions or “No” to both questions." · "It's anemic" · "your domain is doing well" · Table 1.4 의 연표(1991 VisualBasic properties and property sheets · 1997 JavaBean specification) · Hibernate 비판이 "from a historical perspective"이고 "hidden getters and setters, and even direct field access"를 지원한다는 단서 · 실험 A 의 첫 위반 분포 합(4171 + 80 + 3 + 1679 + 127 + 43 + 3871 = 9,974) · 불법 상태 17(세 조건의 합집합 8 + 4 + 8 − 2 − 0 − 1) · 도달 상태 일곱과 그림의 화살표 · 07번 실험의 수(5파일 23줄 · 1파일 5줄) · 원본 노트의 절 이름 셋.
- 문장 다듬기: 2줄 — "테스트할 상태도 7개로 준다" → "7개로 줄어든다"('준다'가 '내준다'로도 읽힌다) · "\"ORM 때문에 setter가 필요하다\"는 이 설정에서는" → "…는 말은 이 설정에서는".
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 2 · 구조 제안 1 · 확인하지 못함 1.

### 07-domain-logic-patterns-and-service-layer

- 본 것: `2-summary.md` 328줄(고친 뒤 332줄) · `1-question.md` 19줄 · `3-answer.md` 65줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:81 ~ 84 (새 줄) | 질문정답 | 「3. Service Layer」에 "업무 로직의 두 갈래(Stafford)" 네 줄을 더함 — domain logic(순수하게 문제 영역 · 예: 수익 인식 계산 전략) · application logic(애플리케이션의 책임 · 예: 계약 관리자에게, 그리고 연동된 다른 애플리케이션에도 알리기 — "관리자와 연동된 애플리케이션"으로 붙여 읽히지 않게 나눠 적음 · "workflow logic"이라고도) · 나누는 까닭(재사용 · 워크플로 도구로 다시 구현) | 질문 4 의 앞 절반("Stafford가 말한 domain logic과 application logic은 무엇이 다른가")이 이 주제의 정리 글에 없었다(01번에만 있다). Stafford: "“domain logic,” having to do purely with the problem domain (such as strategies for calculating revenue recognition on a contract), and “application logic,” having to do with application responsibilities … (such as notifying contract administrators, and integrated applications, of revenue recognition calculations). Application logic is sometimes referred to as “workflow logic,”" · "domain object classes are less reusable across applications if they implement application-specific logic" · "makes it harder to reimplement the application logic in, say, a workflow tool" <https://www.informit.com/articles/article.aspx?p=1398617&seqNum=4> | 고침 |
| 2-summary.md:325 | 낡음 | Spring Data JPA 4.1 Reference 의 주소 뒤에 "판 번호 없는 이 주소는 그때그때의 최신 판을 보여 준다(2026-12-23에는 4.2.1, 이 글이 옮긴 문장은 그대로다)"를 덧붙임 | 그 주소가 지금 4.2.1 을 낸다. 글이 옮긴 문장 다섯("inherit the transactional configuration from SimpleJpaRepository" · "readOnly flag is set to true" · "facade or service implementation that (typically) covers more than one repository" · "The transaction configuration at the repositories is then neglected" · "Declared query methods (including default methods) do not get any transaction configuration applied by default.")이 4.2.1 에 그대로 있다 <https://docs.spring.io/spring-data/jpa/reference/jpa/transactions.html> | 고침 |
| 2-summary.md:326 | 낡음 | Spring Security 7.1 Reference 의 주소 뒤에 같은 풀이(2026-12-23에는 7.2.1) | 그 주소가 지금 7.2.1 을 낸다. "Enforcing security at the service layer" · "when you use annotation-based Method Security, then unannotated methods are not secured. To protect against this, declare a catch-all authorization rule in your HttpSecurity instance."가 그대로 있다 <https://docs.spring.io/spring-security/reference/servlet/authorization/method-security.html> | 고침 |
| 2-summary.md:40 · 57 ~ 60 · 85 | 사실 | PoEAA 2장의 문장들(Table Module 과 레코드 셋 · 복잡도를 정량으로 잴 수 없음 · Service Layer 는 얇게) | 글이 단 요약 블로그와는 맞는다(받아서 대조). 책 본문은 공개 출처가 아니라 열지 못했다 — 글도 "요약으로 확인한 범위만"이라고 적는다 | 확인하지 못함 |
| 2-summary.md:61 | 사실 | Evans 4장 Smart UI 의 장점 · 단점 문장 | 2003년 책 본문에만 있다 | 확인하지 못함 |

- 맞음을 확인한 것: PoEAA 카탈로그의 한 줄 정의 넷(글자 일치) · Stafford 의 domain facade("thin facades over a Domain Model … don't implement any business logic") · operation script("thicker classes that directly implement application logic but delegate to encapsulated domain object classes for domain logic") · "When to Use It"의 두 문장 · Fowler `CommandQuerySeparation` 의 날짜(2005-12-05) · Meyer 가 만든 말 · "Popping a stack is a good example of a query that modifies state" · Spring Framework 「Using @Transactional」의 self-invocation 과 `aspectj` 모드 · 실험 A 의 `diff --stat`(삽입 1 + 2 × 3 = 7 · 삭제 1 + 3 = 4) · 실험 C · D 의 출력과 관찰 · 정답 3 · 6 · 8 의 수 · 원본 노트의 절 이름(회색지대 4 · 「스프링과 POJO」의 self-invocation).
- 문장 다듬기: 2줄 — "Domain Model의 가치는 익숙해지면 점점 복잡해지는 로직을 잘 정돈된 방식으로 다룰 기법이 많다는 데 있다" → "…가치는, 익숙해지고 나면 점점 복잡해지는 로직을 정돈해서 다룰 기법이 많다는 데 있다" · "어느 쪽이 이기는지는" → "어느 쪽이 나은지는".
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 2 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 2.

### 08-domain-services-and-policies

- 본 것: `2-summary.md` 284줄(고친 뒤 285줄) · `1-question.md` 18줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:48 (새 줄) | 질문정답 | 세 특징 아래에 한 줄을 더함: "상태를 두지 않는 까닭(이 노트의 해석): 서비스 객체는 보통 하나를 만들어 여러 요청이 함께 쓴다. 필드에 요청의 값을 담아 두면 그 값이 다른 요청으로 새거나 동시에 고쳐질 수 있고, 결과가 호출 순서에 따라 달라져 테스트하기 어렵다." | 질문 4 의 뒤 절반("도메인 서비스가 상태를 가지면 어떤 문제가 생길 수 있나")의 답이 정답에만 있었다. 정답이 "(해석)"이라 적은 내용을 같은 표시로 옮겼다 — 새 사실은 없다. 서비스 객체가 보통 하나라는 것은 Fowler `EvansClassification` 의 "Typically you will have only one instance of each service object type within your execution context." <https://martinfowler.com/bliki/EvansClassification.html> | 고침 |
| 2-summary.md:47 | 사실 | Evans 5장의 "좋은 서비스의 세 특징" | 글이 "Goodreads 독자 발췌로 확인, 본문 미열람"이라 적은 대목 — 책 본문을 열지 못했다 | 확인하지 못함 |

- 맞음을 확인한 것: DDD Reference 「Services」의 네 문장("add an operation to the model as a standalone interface declared as a service" · "Define a service contract, a set of assertions about interactions with the service" · "State these assertions in the ubiquitous language of a specific bounded context" · "Give the service a name, which also becomes part of the ubiquitous language" · "distorts the definition of a model-based object or adds meaningless artificial objects") · 2003년 책 목차의 "Services and the Isolated Domain Layer" · "Specification" · "Strategy (aka Policy)" · Fowler 가 옮긴 애플리케이션 계층 인용 · Vernon 2부의 "Having an application service resolve dependencies frees the aggregate from relying on either a repository or a domain service." · 네 까닭과 "these and others" · 견본 PDF 목차의 "Chapter 7 Services" · 실험 B 의 `diff --stat` 넷(3 / 1 · 7 / 2 · 3 / 0 · 7 / 1)과 표 · 정답 5 의 수(9,000원의 10% = 900 · 10 / 30 일할 = 3,000).
- 문장 다듬기: 2줄 — "엔티티의 규칙까지 빨아들여도" → "가져가도" · "파일과 간접만 늘린다" → "파일과 간접 계층만 늘린다".
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 1.

### 09-domain-events

- 본 것: `2-summary.md` 325줄 · `1-question.md` 19줄 · `3-answer.md` 69줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:49 | 질문정답 | "보통 일어난 시각과 관련 엔티티의 ID를 담는다" → "이벤트의 설명(무슨 일이 일어났나)에 더해, 보통 일어난 시각과 관련 엔티티의 ID를 담는다" | 질문 2 는 "보통 담는 정보 셋"을 묻는데 정리 글에는 둘뿐이고 셋째(이벤트 설명)가 정답에만 있었다. DDD Reference: "In addition to a description of the event, a domain event typically contains a timestamp for the time the event occurred and the identity of entities involved in the event." <https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf> | 고침 |
| 2-summary.md:316 | 낡음 | `TransactionSynchronization` Javadoc 의 `current` 주소 뒤에 "`current` 주소는 그때그때의 최신 판을 보여 준다 — 2026-12-23에는 7.1.1이고, 이 글이 옮긴 6.2의 두 문장은 그대로다"를 덧붙임 | 본문은 "Javadoc(Spring 6.2)"라 적는데 주소는 지금 7.1.1 을 낸다. 6.2.x 와 current 둘 다 받아 "with no commit following anymore!" · "Use PROPAGATION_REQUIRES_NEW" · `afterCompletion` 의 "will be logged but not propagated"가 같음을 확인했다. 판 번호는 받을 때의 캐시에 따라 7.1.0 으로도 나온다 — 캐시를 거치지 않은 응답이 7.1.1 이다 | 고침 |

- 맞음을 확인한 것: DDD Reference 「Domain Events」의 문장들("Model information about activity in the domain as a series of discrete events" · "distinct from system events" · "ordinarily immutable" · 입력 시각과 입력한 사람 · "an identity for the domain event can be based on some set of these properties … recognized as the same") · 목차의 `*` 와 "* New term introduced since the 2004 book." · Vernon 견본 PDF 의 "Domain Events were not formally introduced by Eric Evans as part of DDD…" · Spring Framework 문서의 phase 넷과 기본값 · "If no transaction is running, the listener is not invoked at all" · `fallbackExecution` · v6.2.11 소스의 차례(`doCommit` → `triggerAfterCommit` → `triggerAfterCompletion` → `cleanupAfterCompletion`) · AFTER_COMMIT 리스너가 `afterCompletion(int status)` 안에서 도는 것 · `doBegin` 이 `con.getAutoCommit()` 일 때만 `setMustRestoreAutoCommit(true)` · `doCleanupAfterCompletion` 의 `con.setAutoCommit(true)` · `RestrictedTransactionalEventListenerFactory` 의 검사(BEFORE_COMMIT 제외 · 오류 문장 글자 일치) · `AbstractTransactionManagementConfiguration` 과 XML 파서가 등록하는 팩토리의 차이 · pgjdbc `setAutoCommit` 의 `if (!this.autoCommit) { commit(); }` · HikariCP `close()` 의 `if (isCommitStateDirty && !isAutoCommit) delegate.rollback()` · 이슈 셋의 마일스톤(6.1.0-M2 · 6.1.0-RC1 · 6.1.3) · Spring Data Commons 의 발행 메서드 목록과 "deleteById(…) is notably absent" · `distributed/16` 의 중복 127건.
- 최신성: Spring Framework 문서 · Spring Data Commons 문서의 주소는 지금 7.1.1 · 4.2.1 을 내고, 글이 옮긴 내용은 그대로다. 글의 실험과 소스 경로는 6.2.11 로 못박혀 있다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 10-repositories-and-factories

- 본 것: `2-summary.md` 302줄 · `1-question.md` 19줄 · `3-answer.md` 77줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:45 | 이해 | "메모리 안 컬렉션이라는 착각을 주는 서비스" → "…착각(illusion — 실제로는 저장소에서 꺼내 오지만 컬렉션처럼 보이게 한다)을 주는 서비스" | 풀이 없이 나온 직역 낱말. 원문: "create a service that can provide the illusion of an in-memory collection of all objects of that aggregate's root type" (DDD Reference 「Repositories」) | 고침 |
| 2-summary.md:223 | 이해 | "(database/25 §2)" → "(database/25 「적용」의 2절)" | 그 글에는 2번 절이 둘이다(동작 · 원리의 「2. 매퍼를 받치는 패턴들」과 적용의 「2. Spring Data 리포지토리를 비대하게 만들지 않기」) — 가리키는 대목은 뒤쪽에 있다 | 고침 |
| 2-summary.md:62 · 3-answer.md 정답 3 | 사실 | Vernon 12장의 두 스타일 풀이(저장을 내비치지 않음 · 바꿀 때마다 `save()`) | 견본 PDF 의 목차("Collection-Oriented Repositories" 402쪽 · "Persistence-Oriented Repositories" 418쪽)까지만 확인했다. 본문은 열지 못했다 | 확인하지 못함 |
| 2-summary.md:125 | 사실 | Evans 6장의 재구성 팩토리 대목(새 추적 ID 를 주지 않음 · 불변식 위반을 다르게 다룸) | 글이 "Goodreads 독자 발췌로 확인(본문 미열람)"이라 적은 대목 — 절 제목 셋은 목차로 확인했고 본문은 열지 못했다 | 확인하지 못함 |

- 맞음을 확인한 것: DDD Reference 「Repositories」(추가 · 제거 메서드 · "criteria meaningful to domain experts" · "fully instantiated objects … or return proxies" · "Provide repositories only for aggregate roots that actually need direct access" · 제약 없는 쿼리의 두 위험과 "mere data containers") · 「Factories」("may itself have no responsibility in the domain model but is still part of the domain design" · "Create an entire aggregate as a piece, enforcing its invariants" · "possibly after assembling the elements with a builder") · PoEAA Repository("Mediates between the domain and data mapping layers using a collection-like interface" · Edward Hieatt and Rob Mee · "construct query specifications declaratively") · Spring Data JDBC 의 세 줄("If you save an entity, it gets saved. If you do not, it does not. There is no dirty tracking and no session." · "completely loaded entity. No lazy loading or caching is done." · "one Repository per aggregate root") · Vernon 1부의 "These redesigned methods have a [CQS] query contract, and act as factories." · 2003년 책 목차의 절 셋 · "Specifications"의 지은이 둘 · Jakarta Persistence 3.1 §2.1 "The no-arg constructor must be public or protected." · Hibernate 가이드 6.10.1 Dynamic updates 와 인용 · Spring Data JPA 「Query Methods」의 "the method name would get unnecessarily ugly … JPA named queries … or rather annotate your query method with @Query" · 실험 A 를 다시 계산(반납일 = 기준일 − (id − 1) mod 10 일 · 짝수 id 가 VIP 일 때 v2 는 [7, 9, 17, 19] · v1 은 14건 · 차이 10건 — 출력과 같다) · 2³ − 1 = 7 · 05번의 실험 C · C-3.
- 최신성: Spring Data JDBC · Spring Data JPA 문서의 주소는 지금 4.2.1 을 내고 옮긴 문장은 그대로다(글에 판 번호를 적지 않아 고칠 것이 없다).
- 문장 다듬기: 2줄 — "컬렉션 지향은 저장을 암시하지 않고 변경을 자동으로 반영한다" → "컬렉션 지향은 인터페이스가 저장(영속성)을 내비치지 않고, 객체의 변경을 자동으로 반영한다" · "테스트용 메모리 구현은 실제로 `HashMap`이다" → "`HashMap` 하나로 만들 수 있다"(늘 그런 것은 아니다).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 2 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 02 의 합

- 본 줄 수 1,946 · 고침: 사실 0 · 질문정답 3 · 낡음 5 · 이해 3 · 문장 8줄 · 제안 1 · 확인하지 못함 6.
- 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문 번호와 수(06 · 08 은 9, 07 · 09 · 10 은 10) · 정답 번호 · 파일 목록은 `origin/main` 과 같다.

### 다음 묶음이 알아야 할 것

- 되풀이되는 꼴 하나 더: 질문이 두 가지를 묻는데 뒤 절반의 답이 정답에만 있다(07 의 질문 4 · 08 의 질문 4 · 09 의 질문 2). 질문을 "~ 은? ~ 은?"으로 쪼개 조각마다 정리 글의 줄을 찾는다.
- 판 번호 없는 Spring 문서 주소(`docs.spring.io/…/reference/…` · `docs/current/javadoc-api`)는 지금 Spring Framework 7.1.1 · Spring Data 4.2.1 · Spring Security 7.2.1 을 낸다. 글이 "4.1 문서" · "7.1 문서" · "Javadoc(6.2)"처럼 판을 적은 곳은 옮긴 문장이 지금 판에도 있는지 대조하고 근거 줄에 그 사실을 적는다.
- Evans 2003년 책 · Vernon 『IDDD』 본문은 목차(InformIT · Pearson 견본 PDF)까지만 열린다. Vernon 1장은 InformIT 발췌로, "Effective Aggregate Design"은 받아 둔 PDF 로 대조된다.

## 묶음 03 (11 ~ 15)

- 기준: 묶음 02 의 끝 f18b8bf9(`origin/main` a6b11ef7 위) · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · 생성 문서 비교 통과.
- 이 다섯 주제에도 `4-study.md` 가 없어 세 파일만 봤다.
- 실험: JDK 21 · PostgreSQL 17.11 실험은 그대로 다시 돌리지 못했다. 대신 이 PC 의 JDK 8u514(`jjs` — 번들 tzdb 2026f) · Python · Node 18.19.1 로 같은 계산을 옮겨 돌렸다. 12 의 실험 B(`double` 100만 번 = 10000.000000171856) · C(seed 7 · 1,000 ~ 100,000원 = `1000 + nextInt(99001)` 로 옮기니 총액 51714157 · 건별 합 1706580 · 합계 1회 1706567 · 차이 13 이 글자 그대로 나온다) · D(하루 길이 넷 · Lord_Howe · Apia · Santiago · XAU −1), 13 의 실험 B ~ F 와 RFC 9557 파싱 셋 · 마지막 저장 전이(New_York 2008-11-02 · London 1997-10-26), 14 의 실험 A(배분 열 줄) · B(seed 42 · 가격 `100 + nextInt(100000)` 로 옮기니 4309건 · 최대 4원) · C(33,000개 · 첫 예 10,005원 · 차이는 모두 1원) · D 의 예외 문장 둘 · Node 출력 여섯 줄이 글과 같았다. PostgreSQL 실험(11 의 동시 전이 · 13 · 14 의 재현)은 문서로만 대조했다.
- 13 의 실험 A 는 새 규칙을 고정 오프셋으로 모형화한 것인데, tzdb 2026f 가 든 JDK 8u514 로 `America/Winnipeg` 2026-12-01 09:00 을 바꾸니 `2026-12-01T14:00:00Z` 가 나왔다 — 글이 모형으로 낸 "다시 계산한 UTC"와 같다.
- 대조한 출처(직접 받음, 2026-12-23): Harel 1987 논문 PDF(글의 주소는 받을 때 "사이트 점검 중" 안내만 냈다 — Internet Archive 에 보존된 같은 주소의 사본을 받아 첫 쪽과 참고문헌 쪽을 그림으로 읽었다 · 권 · 호 · 쪽은 Crossref 로도 확인) · JLS SE 21 14장 · 15장 · Jakarta Persistence 3.1 명세 · PostgreSQL 17 문서 여섯 쪽(13.2 · 8.5 · B.2 · 설치의 configure 옵션 · 9.3 · 8.1 · 9.9) · IANA tzdb NEWS · Skeet 2019 글 · RFC 9557 · Java SE 21 API 여섯(`RoundingMode` · `MathContext` · `BigDecimal` · `Currency` · `ZonedDateTime` · `LocalDate`) · openjdk/jdk21u `ZoneRules.java` · `LocalDate.java`(`gh api`) · Microsoft 의 2012-02-29 사후 분석 · Wikipedia "Zune 30" · Fowler 『PoEAA』 Money 카탈로그 쪽과 초안 사본 · SIX `list-one.xml` · InformIT 의 『Analysis Patterns』 목차 · NASA MCO 1단계 보고서(묶음 01 에서 받은 것). 받아 둔 원문은 저장소에 싣지 않았다.

### 11-state-machines-in-domain

- 본 것: `2-summary.md` 315줄 · `1-question.md` 19줄 · `3-answer.md` 69줄.
- 사실 · 질문정답 · 낡음 · 이해: 문제 없음.
- 맞음을 확인한 것: 실험의 수를 손으로 다시 셌다 — 상태 8 × 이벤트 7 = 56 · 허용 9 · 거부 47 · if문 예시가 통과시킨 19칸(SHIP 5 + CANCEL 3 + REFUND 6 + PREPARE 5 — 출력의 목록과 하나씩 맞음) · ON_HOLD 를 더한 뒤 72칸 · 허용 12 · 통과 21. Harel 초록의 "extend conventional state-transition diagrams with essentially three elements, dealing, respectively, with the notions of hierarchy, concurrency and communication" · 8(3) 231–274 · 참고문헌 [12] 의 CS84-05(1984). JLS 15.28.1 "It is a compile-time error if a switch expression is not exhaustive" <https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html> · 명세의 "the enumerated type is assumed to be ORDINAL" · PostgreSQL 13.2 의 "The search condition of the command (the WHERE clause) is re-evaluated" 와 "could not serialize access due to concurrent update" <https://www.postgresql.org/docs/17/transaction-iso.html> · basic/09 의 `EnumMap` · 결과 3갈래 · BFS.
- 최신성: Harel PDF 의 주소는 2026-12-23 에 점검 안내만 냈다(잠깐의 일로 보여 주소는 그대로 뒀다).
- 문장 다듬기: 3줄 — "2칸을 더 새게 했다" → "불법 전이 2칸을 더 통과시켰다" · "56칸 중 19칸을 새게 했고" → "56칸 중 불법 전이 19칸을 통과시켰고" · "47칸 중 19칸을 새게 했다" → "통과시켰다"(같은 글의 실험 해설이 이미 "통과시켰다"를 쓴다).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 3 · 구조 제안 0 · 확인하지 못함 0.

### 12-time-money-and-units

- 본 것: `2-summary.md` 265줄(고친 뒤 266줄) · `1-question.md` 18줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:169 (새 줄) | 질문정답 | 타입 표 아래에 한 줄을 더함: "회의 시작(미래 일정)을 결제 시각처럼 `Instant` 하나로만 두면, 회의 전에 그 지역의 시간대 규칙이 바뀌었을 때 처음 뜻한 현지 시각(예: 09:00)을 되살릴 수 없다. 그래서 현지 시각 + tz ID를 원본으로 둔다(13번 노트 실험 A에서 1시간 어긋났다)." | 질문 7 의 뒤 절반("회의 시작을 결제 시각과 같은 타입으로 두면 무엇이 문제인가")의 답이 정답에만 있었다. 정답 7 의 문장을 옮겼고 새 사실은 없다(13 의 실험 A 출력: 09:00 → 10:00 · 두 UTC 차이 `PT1H`) | 고침 |

- 맞음을 확인한 것: 1 lbf = 0.45359237 × 9.80665 = 4.4482216152605 N(곱이 딱 떨어진다) · 10 lbf·s = 44.48 N·s · 54.48 · 실험 B · C · D 를 옮겨 돌린 값(위) · 2026-03-08 이 3월 둘째 일요일 · 2026-11-01 이 11월 첫째 일요일 · `RoundingMode.HALF_EVEN` 의 "It is sometimes known as \"Banker's rounding,\"" · `Currency.getDefaultFractionDigits` 의 "In the case of pseudo-currencies, such as IMF Special Drawing Rights, -1 is returned." · `atStartOfDay(ZoneId)` 의 "at the earliest valid time" · `ZoneRules` 의 `lastRules` 갈래와 `Arrays.binarySearch` · 『Analysis Patterns』 목차의 "3. Observations and Measurements. Quantity. Conversion Ratio." · MCO 보고서의 근본 원인 문장 · "low by a factor of 4.45" · "On September 29, 1999" · `SM_FORCES` · SIS 의 Newton-seconds · RFC 9557 의 꼴(오프셋 뒤에 접미사) · SIX 목록의 공표일(오늘 받은 것도 `Pblshd="2026-09-17"` — KRW 0 · USD 2 · KWD 3 · XAU N.A.).
- 문장 다듬기: 1줄 — "여름에 시계를 당기는 제도" → "앞당기는 제도".
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 13-instant-vs-local-time-and-tz-rules

- 본 것: `2-summary.md` 360줄 · `1-question.md` 19줄 · `3-answer.md` 85줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:28 | 사실 | "Unicode CLDR의 캐나다 시간 표기 버그를 피하려는 임시 처리 — 2026b 항목 참고" → "Unicode CLDR과 ICU의 한계(원문 \"limitation\")를 피해 가려는 임시 처리 — 같은 처리를 먼저 쓴 2026b 항목 참고" | NEWS 2026e: "This new temporary hack works around a limitation in Unicode CLDR 48.2.2 (2026-09-21) and ICU 78.3 (2026-03-17), and is planned to be removed after CLDR and ICU are fixed." — 원문은 버그라 하지 않고, 표기라고도 하지 않으며, ICU 도 함께 든다 <https://data.iana.org/time-zones/tzdb/NEWS> | 고침 |
| 2-summary.md:98 | 이해 | "재계산 작업이 필요하다(적용 §3)" → "(적용 §2)" | 재계산 배치는 「2. 실무 예 — 미래 일정 테이블과 재계산 작업」에 있다. 3절은 반복 일정 규칙이다 | 고침 |
| 2-summary.md:203 | 이해 | "전환 뒤로 계속 1시간 밀린다(03-09 03:30, 11-02 01:30)" → "계속 1시간 어긋난다(봄에는 늦게 03-09 03:30, 가을에는 이르게 11-02 01:30)" | 같은 실험 D 출력에서 가을은 02:30 이 01:30 으로 당겨진다 — "밀린다"는 봄에만 맞다 | 고침 |
| 2-summary.md:313 | 이해 | "전환 뒤 매일 1시간 밀린다 — 실험 D 출력 …03-09T03:30" → "매일 1시간 어긋난다 — 봄 전환 뒤에는 늦게: 실험 D 출력 …" | 위와 같음 | 고침 |
| 3-answer.md:60 (정답 6) | 질문정답 | "실험 D 출력 끝에서 `2026-03-08 02:30 유효 오프셋 = []`." → "공백 시각 `2026-03-08T02:30`의 유효 오프셋 목록은 비어 있다(`[]`)." | 정리 글에 실린 실험 D 출력(여섯 줄)에는 그 줄이 없다. 값은 옮겨 돌려 확인했다(`getValidOffsets` → `[]` · 중복 시각 01:30 은 `[-04:00, -05:00]`) | 고침 |
| 3-answer.md:66 (정답 7) | 낡음 | "IANA 최신은 2026e(2026-09-29)." → "글을 쓴 때(2026-10-03)의 IANA 최신은 2026e(2026-09-29)였다(그 뒤 2026-10-27에 2026f가 나왔다 — IANA NEWS)." | NEWS 맨 위: "Release 2026f - 2026-10-27 23:16:49 -0700"(쿠바가 2026-11-01 에 시계를 되돌리지 않음 · 윤초 폐지). 매니토바의 규칙은 2026f 에서 바뀌지 않았다 | 고침 |

- 맞음을 확인한 것: NEWS 2026e 의 "Manitoba moves to permanent -05 on 2026-10-31." · "temporarily model the change to occur on 2026-11-01 at 02:00"(원문은 줄이 나뉘어 있다) · 2025a(2025-01-15)의 "Paraguay stopped changing its clocks after the spring-forward transition on 2024-10-06" · "This affects timestamps starting 2025-03-22" · Skeet 글의 날짜(2019-03-27) · "UTC start: derived field for convenience" · "Time zone rules version: for optimization purposes" · 코드 주석 "Preserve the local time, but with the new time zone rules" · RFC 9557(April 2024 · Standards Track · Updates 3339) · critical 표시("MUST NOT act on the IXDTF string unless it can process the suffix tag") · 3.4 의 MUST / MAY 와 예시 문자열 둘 · `Z` 의 뜻("the time in UTC is known, but the offset to local time is unknown") · PostgreSQL 8.5 의 "the latest known rules for a given time zone will continue to be observed indefinitely far into the future" · B.2 의 "assigned the UTC offset that prevailed just after the transition" 과 "the standard-time interpretation is preferred when in doubt" · 설치 문서의 "PostgreSQL includes its own time zone database" · "The main advantage of using this option is that the PostgreSQL package won't need to be upgraded whenever any of the many local daylight-saving time rules change." · 9.9.4 `AT TIME ZONE` · `ZonedDateTime` Javadoc 의 공백("adjusted to be later by the length of the gap") · 중복("the earlier offset" · "the previous offset will be retained") · `resolvePreviousValid` 소스(2월 28 / 29 · 4 · 6 · 9 · 11월 30) · `ZoneRules` 의 두 갈래 · Azure 글의 두 인용(글자 일치 — "UST" 도 원문 그대로) · Wikipedia 의 Zune 대목(Freescale 의 MC13783 PMIC 드라이버 · "recharge after midday GMT on January 1, 2009") · 실험 B 의 31일 달 일곱(1 · 3 · 5 · 7 · 8 · 10 · 12월) · 실험 D 의 +24h 계산(07:30Z · 06:30Z) · 가리키는 `java/syntax/51` 의 절((3) · (4) · (7) · 「tzdb 판이 달라졌다」).
- 최신성: 글의 판 번호(JDK 21.0.12 → 2026b · 17.0.19 → 2026a · postgres:17 → 2026c)는 "실측" 날짜가 붙은 실험 기록이라 그대로 뒀다. 마지막 저장 전이의 목록(쓰이는 자료구조 절 — "tzdb 2026b" 표시)도 그 판의 기록이다: 2026f 에서는 `America/Winnipeg` 의 마지막 전이가 2026-03-08 이고 반복 규칙이 0개다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 1 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 14-money-arithmetic-rounding-allocation

- 본 것: `2-summary.md` 302줄 · `1-question.md` 19줄 · `3-answer.md` 86줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:104 | 이해 | "합계 세액을 정한 뒤 줄에 배분한다(§5)" → "(§6)" | 배분은 「6. 배분 — 곱셈이 아니라 allocator」다. 5절은 할인 · 세금 계산 순서다 | 고침 |
| 2-summary.md:21 | 이해 | "1원 단위 지폐는 없고 누군가 1원을 더 내야 한다." → "값이 10,000원이면 3으로 나누어떨어지지 않고, 1원보다 작게는 낼 수 없으니 누군가 1원을 더 내야 한다." | 앞 문장은 뜻이 통하지 않는다(문제는 1원짜리 돈이 없는 것이 아니라 1원보다 작게 쪼갤 수 없는 것 — 바로 위 그림의 10000 / 3 = 3333.33…. 금액을 10,000원으로 못 박았다 — 나머지가 2인 값(10,001원)이면 두 사람이 1원씩 더 내야 해서 "나누어떨어지지 않으면 누군가 1원"은 넓은 말이다) | 고침 |
| 2-summary.md:56 · 254 · 260 · 170 | 구조 | 실험 E(통화 자릿수 · "센트 가정") · F(`equals` / `compareTo` / `HashSet` / `TreeSet` / `stripTrailingZeros`)는 결과가 본문 문장에만 인용되고 출력 블록이 없다 → 「2. 통화별 소수 자릿수」와 「7. 직렬화」에 출력 블록을 싣는 안 | 다른 실험(A ~ D · Node)은 모두 출력 블록이 있다. 실험 기록을 지어 넣을 수 없어 제안으로 둔다(값 자체는 옮겨 돌려 확인: `1.0`.equals(`1.00`) = false · `100`.stripTrailingZeros() = `1E+2` · KWD 3 · CLF 4) | 제안 |

- 맞음을 확인한 것: Fowler 초안 사본의 "Multiplication works well for the former, but an allocator works better for the latter." · "Matt Foemmel's simple conundrum" · 3.5 / 1.5 의 반올림 풀이("Rounding down gives me 4 cents and rounding up gives me six cents") · "scattering pennies across the allocated monies in a way that looks pseudo-random from the outside" · 코드의 `for (int i = 0; i < remainder; i++) results[i].amount++;`(앞 칸부터) · 원본 주소는 오늘도 404 이고 사본 주소는 열린다 · 반올림 모드 표(`RoundingMode` Javadoc 의 표와 맞음) · `MathContext(int)` 의 "the HALF_UP rounding mode" · `DECIMAL64` 의 HALF_EVEN · `longValue()` 의 "any fractional part of this BigDecimal will be discarded" · PostgreSQL 9.3 의 "For numeric, ties are broken by rounding away from zero. For double precision, the tie-breaking behavior is platform dependent, but “round to nearest even” is the most common rule." · 8.1 의 "the system will round the value to the specified number of fractional digits" · SIX 목록(KRW · JPY 0 · USD · EUR 2 · KWD · BHD 3 · CLF 4 — 공표일 2026-09-17 그대로) · 적용 절의 `allocate` 를 옮겨 무작위 2만 건으로 "합 = 원금 · 각 몫과 비례값의 차이 < 1"을 확인 · 12 를 가리키는 "적용 §2".
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 15-basic-modeling-exercises

- 본 것: `2-summary.md` 256줄(고친 뒤 258줄) · `1-question.md` 19줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:173 (새 줄) | 질문정답 | 4단계 표 아래에 한 줄을 더함: "3단계 뒤에 두는 까닭(이 노트의 묶음 제안): 3단계의 09(결과 3갈래)·10(취소 결과 셋)·13(4갈래 결과)에서 \"결과를 값으로 돌려준다\"를 상태 전이의 맥락에서 먼저 만난다. 4단계는 그것을 검증·판정 일반(사유 목록·결측·집행 방식)으로 넓힌다." | 질문 10 의 뒤 절반("왜 4단계를 3단계 다음에 두는지")의 답이 정답에만 있었다. 정답 10 의 문장을 옮겼다 — 편마다의 결과 타입은 `basic/` 의 글로 확인(09 APPLIED / IGNORED / REJECTED · 10 CANCELLED / DUPLICATE / INSUFFICIENT · 13 `StockResult {OK, DUPLICATE, SHORT, UNKNOWN}`) | 고침 |

- 맞음을 확인한 것(`basic/` 의 글과 대조): 01 의 TODO 다섯 이름 · 측정 넷(444 · 571 · 720 · 943)과 "넷 다 절반이 넘었다"(그 글에 지금도 그대로 있다) · 40분 · `chargeIgnoringMidnight` · 06 의 635 / 1,000 · `refundByUnusedDays` · `ProrationPolicy` 네 필드 · 05 의 9,723줄 중 1,109줄 · `unpairedCount` · 12 의 규칙 4 와 `stored()` · 09 의 64칸 · 빈칸 55 · 13 의 `shouldRetry` · 14 의 `lotCount()` · 21 의 `Decision` 4값 · 07 의 22 ~ 08시와 `QuietHours` · 18 의 `ShippingPolicy` · 29 의 `FareRule` 과 "환승 30분, 최대 4회" · 24 의 동점 규칙 셋 · 03 의 "2명 테스트는 통과하고 3명부터" · 02 의 고아 좌석 · 표의 30편과 6단계의 편 수(6 + 6 + 7 + 4 + 4 + 3 = 30).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합

- 본 줄 수 1,992 · 고침: 사실 1 · 질문정답 3 · 낡음 1 · 이해 5 · 문장 4줄 · 제안 1 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문 번호와 수(12 는 9, 나머지는 10) · 정답 번호 · 파일 목록은 `origin/main` 과 같다.

### 다음 묶음이 알아야 할 것

- `17-subdomains` 의 정리 글에 "IANA 최신판은 2026e(2026-09-29 공표)"가 있다 — 2026-10-27 에 2026f 가 나왔다(13 의 정답 7 과 같은 꼴).
- `basic/01-parking-fee` 의 "넷 다 절반이 넘었다"(표의 444 / 1,000 과 어긋남)를 15 의 정리 글 · 질문 9 · 정답 9 가 "어긋나 있다"는 사실로 가리킨다. `basic/01` 을 고치면 15 의 그 세 곳이 낡는다 — 함께 본다.
- `basic/` 의 글에는 원본 과제의 절대 경로가 여러 줄 있다(예: `basic/13-inventory` 의 관련 주제 절). 공개 저장소이니 그 묶음에서 본다.
- 이 PC 의 JDK 8(`jjs`)로 `java.time` · `BigDecimal` · `java.util.Random` 의 계산을 옮겨 돌릴 수 있다(번들 tzdb 는 2026f). 실험의 seed 와 범위가 글에 적혀 있으면 수가 글자 그대로 다시 나온다.
- 글 안의 "§N" 가리킴은 절 번호와 하나씩 대조한다(13 의 "적용 §3" · 14 의 "§5"가 한 칸씩 어긋나 있었다).

## 묶음 04 (16 ~ 20)

- 기준: 묶음 03 의 끝 1bb841f6(`origin/main` a6b11ef7 위) · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · 생성 문서 비교 통과.
- 이 다섯 주제에도 `4-study.md` 가 없어 세 파일만 봤다.
- 실험: JDK 21 실험(16 · 18 · 19 · 20 의 Java 프로그램과 `git diff --stat`)은 원본 코드가 저장소에 없어 다시 돌리지 못했다. 출력을 글의 그림 · 코드 조각 · 관찰과 손으로 대조했다(16 의 파일 수 1 · 2 · 2 · 1 · 3 과 필드별 사용 컨텍스트, 18 의 그래프에서 번지는 곳 5 · 2 · 1, 19 의 4파일 · 3파일 · 1파일, 20 의 두 보드의 이벤트 · 명령 · 정책 수 3 / 2 / 1 과 7 / 6 / 5 · 반응 없는 이벤트). 17 의 시간대 실험은 Python `zoneinfo` 로 옮겨 돌렸다 — 2026 · 2027년 모두 고정 UTC-5 가 238일, "4 ~ 10월" 규칙이 24일 틀리고 틀린 날의 처음 · 끝(2026-03-08 ~ 03-31 · 2027-03-14 ~ 11-06)이 글과 같다.
- 대조한 출처(직접 받음, 2026-12-23): Evans 『DDD Reference』(2015) PDF(묶음 01 에서 받은 것 — Definitions · Bounded Context · Continuous Integration · IV부 정의 셋과 패턴 아홉 · V부 Core Domain · Generic Subdomains · Domain Vision Statement · Highlighted Core · Segregated Core · 목차 끝 각주) · Fowler bliki `BoundedContext` · Vernon 『IDDD』 Pearson 견본 PDF(목차 · 색인) · Evans 2003년 책의 목차(InformIT) · 2차 정리 블로그(글이 Khononov 의 근거로 든 것) · IANA tzdb NEWS · DDD Crew 저장소 셋의 README 와 라이선스 파일(`gh api` — core-domain-charts · context-mapping · eventstorming-glossary-cheat-sheet) · Robinson "Consumer-Driven Contracts" · Conway 의 누리집 · Azure Architecture Center "Anti-Corruption Layer pattern" · Stack Overflow 답변 909287(Stack Exchange API) · Software Architecture wiki 의 ACL 쪽 · AWS Prescriptive Guidance 의 ACL 쪽(열림만 확인) · JEP 441 · Brandolini 2013년 글 · Leanpub 의 책 쪽 · eventstorming.com · Spring Framework 레퍼런스 "Standard and Custom Events". 받아 둔 원문은 저장소에 싣지 않았다.
- 열지 못한 것: Evans 2003년 책 · Vernon 『IDDD』 · Khononov 『Learning DDD』의 본문. 글이 이미 그 대목마다 `[?]` 나 "2차 정리로 확인"을 달아 두었고, 그 표시는 그대로 맞다(새로 확인하지 못한 의심은 없다).

### 16-bounded-contexts

- 본 것: `2-summary.md` 300줄(고친 뒤 301줄) · `1-question.md` 18줄 · `3-answer.md` 71줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:27 (새 줄) | 질문정답 | 용어 풀이에 한 줄을 더함: "*컨텍스트(context)*: 단어나 문장이 놓인 배경. 그 배경이 뜻을 정한다(같은 문서 \"Definitions\")." | 질문 2 가 모델 · 컨텍스트 · 바운디드 컨텍스트 셋의 정의를 묻는데 컨텍스트의 정의는 정답에만 있었다. Reference "Definitions": "context The setting in which a word or statement appears that determines its meaning." <https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf> | 고침 |

- 맞음을 확인한 것: Reference 의 model · bounded context 정의 · Bounded Context 처방 네 문장("Explicitly set boundaries in terms of team organization, usage within specific parts of the application, and physical manifestations such as code bases and database schemas." 등) · "Multiple models are inevitable, yet when code based on distinct models is combined, software becomes buggy, unreliable, and difficult to understand." · Continuous Integration 의 "as few as three or four people can encounter serious problems" 와 "breaking down the system into ever-smaller contexts eventually loses a valuable level of integration and coherency" · Context Map 의 "Name each bounded context, and make the names part of the ubiquitous language." · 머리말의 "my 2004 book" · Fowler 글의 날짜(15 January 2014) · 전력 회사의 "meter" 예 · "Time and time again I see this confusion recur with polysemes like “Customer” and “Product”" · "Bounded Contexts have both unrelated concepts (such as a support ticket only existing in a customer support context) but also share concepts" · "Usually the dominant one is human culture" · IDDD 목차의 2장 "Size of Bounded Contexts"(68쪽) · 2003년 책의 14장 제목 · 2차 정리의 "Breaking down the ubiquitous language into bounded contexts is a design decision, while subdomains are discovered." · 실험 출력과 관찰 여섯(연체 45일의 티켓이 두 설계 모두 HIGH 로 바뀌는 것까지).
- 문장 다듬기: 2줄 — "버그가 늘고, 신뢰가 떨어지고, 이해가 어려워진다" → "소프트웨어에 버그가 늘고, 믿기 어려워지고, 이해하기 어려워진다"(원문의 주어가 software 다) · "(사실 점검 재실행 변형, 같은 환경: …)" → "(이 변형을 같은 환경에서 다시 돌린 결과: …)".
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 17-subdomains

- 본 것: `2-summary.md` 243줄 · `1-question.md` 18줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:127 | 낡음 | "IANA 최신판은 2026e(2026-09-29 공표, IANA tzdb NEWS)라서, JDK에 든 판은 IANA보다 늦을 수 있다." → "실험한 때(2026-10-03)의 IANA 최신판은 2026e(2026-09-29 공표, IANA tzdb NEWS)였고 그 뒤 2026-10-27에 2026f가 나왔다. 이렇게 JDK에 든 판은 IANA보다 늦을 수 있다." | NEWS 맨 위: "Release 2026f - 2026-10-27 23:16:49 -0700" · "Release 2026e - 2026-09-29 17:14:38 -0700" <https://data.iana.org/time-zones/tzdb/NEWS>(13 의 정답 7 과 같은 꼴) | 고침 |
| 3-answer.md:71 (정답 9) | 질문정답 | "폴더(서브도메인)별 커밋·서로 다른 작성자 수를 센다." → "폴더(서브도메인)별 서로 다른 작성자 수를 센다." | 정리 글의 진단 명령은 `sort -u` 로 (폴더, 작성자) 쌍을 하나씩만 남긴 뒤 세므로 커밋 수는 나오지 않는다 — 정리 글도 "폴더별 서로 다른 작성자 수"라고만 적는다 | 고침 |

- 맞음을 확인한 것: Reference "Core Domain" 의 "scarce, highly skilled developers tend to gravitate to technical infrastructure or neatly definable domain problems that can be understood without specialized domain knowledge" · 처방("Boil the model down." · "Make the core small." · "Apply top talent to the core domain, and recruit accordingly." · "Justify investment in any other part by how it supports the distilled core.") · "Generic Subdomains" 의 처방 넷과 "(because they will gain little domain knowledge from them)" · "supporting model and code" · "supporting players" · Domain Vision Statement 의 "(about one page)" · "Write this statement early and revise it as you gain new insight." · Highlighted Core 의 "Flag the elements of the core domain within the primary repository of the model" · IDDD 색인의 "types of, 52" · "Supporting Subdomains, 52" · "Generic Subdomains, 52" · 목차의 "Focus on the Core Domain … 50" · "Subdomains and Bounded Contexts at Work … 44" · 2차 정리의 일반 · 지원 정의 문장 · DDD Crew core-domain-charts 의 두 축(business differentiation · complexity)과 라이선스 둘(README CC BY 4.0 · `LICENCE.md` CC BY-SA 4.0 — 오늘도 같다) · 실험의 수(위 — 옮겨 돌림) · "두 전이일 사이는 늘 34주"와 "틀린 날 24는 해마다 같다"(3월 둘째 일요일이 d일이면 3월의 틀린 날 32 − d, 11월의 틀린 날 d − 8 이라 합이 늘 24 — d = 8 ~ 14 를 모두 넣어 봤다).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 18-context-mapping

- 본 것: `2-summary.md` 256줄 · `1-question.md` 19줄 · `3-answer.md` 73줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:85 | 사실 | ACL 처방의 "안에서 양방향으로 번역한다" → "안에서 필요에 따라 한쪽 또는 양쪽 방향으로 번역한다" | Reference "Anticorruption Layer": "Internally, the layer translates in one or both directions as necessary between the two models." — 요약이 원문보다 좁았다(19 의 정리 글은 "한 방향이나 양방향"으로 바르게 적는다) | 고침 |
| 2-summary.md:87 | 질문정답 | Published Language 줄의 "OHS와 자주 함께 쓴다" → "OHS와 자주 함께 쓴다(이때 OHS는 열린 접점이고, PL은 그 접점에서 쓰는 언어다)" | 질문 7 의 "왜 자주 함께 쓰나"의 답(열린 접점과 그 접점의 언어)이 정답에만 있었다. 정답 7 의 문장을 옮겼고 새 사실은 없다. Reference: "Published language is often combined with open-host service." — 늘 함께 쓴다는 말이 아니므로(내부 모델을 그대로 내보이는 OHS 도 있다) "이때"로 함께 쓰는 경우에 한정했다 | 고침 |

- 맞음을 확인한 것: Reference IV부의 정의 셋(강을 낀 두 도시의 예 · "The upstream team may succeed independently of the fate of the downstream team." · mutually dependent · free) · Context Map 처방("This includes the implicit models of non-object-oriented subsystems." · "Map the existing terrain. Take up transformations later.") · 패턴 아홉의 처방 요약(Partnership 의 "Interdependent features should be scheduled so that they are completed for the same release." 와 서버 쪽 CI 의 테스트 · Shared Kernel 의 "Keep this kernel small." · Customer/Supplier 의 "Adding these tests to the upstream team’s test suite" · Conformist 의 "slavishly adhering" · Open-host Service 의 "use a one-off translator" 와 "typically some of them will be conformist and some will build anticorruption layers" · Published Language 의 "it essentially becomes frozen" · Separate Ways 의 "Integration is always expensive, and sometimes the benefit is small." · Big Ball of Mud 의 셋) · ACL 절의 "The models of legacy systems are usually weak (if not big balls of mud) … making it impractical to conform" · 목차의 `*` 표시 셋과 각주 "* New term introduced since the 2004 book." · DDD Crew context-mapping README 의 "nine context map patterns and three different team relationships" 와 라이선스 둘 · 2차 정리의 묶음(협력 둘 · 고객-공급자 아래 셋) · Robinson 글의 날짜(12 June 2006)와 "provider contracts emerge to meet consumer expectations and demands" · Conway 의 "Datamation … published it April 1968" · IDDD 목차의 3장 Context Maps · 실험 출력과 그림의 맞물림(모두 순응이면 5곳 · 고른 맵은 Ordering · Search 2곳 · Shipping 변경은 Tracking 1곳).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 19-anti-corruption-layer

- 본 것: `2-summary.md` 277줄 · `1-question.md` 19줄 · `3-answer.md` 66줄. 문제 없음(고친 곳 없음).
- 맞음을 확인한 것: Reference "Anticorruption Layer" 의 "A large interface with an upstream system can eventually overwhelm the intent of the downstream model altogether, causing it to be modified to resemble the other system’s model in an ad hoc fashion." · "As a downstream client, create an isolating layer …" · "requiring little or no modification to the other system" · "in one or both directions as necessary" · Azure 문서(`ms.date` 2026-05-28 — 글이 적은 판 그대로다)의 "Communication between subsystem A and the anti-corruption layer always uses the data model and architecture of subsystem A." · "You can implement the layer as a component within the application or as an independent service." · 고려점(지연 · 서비스 하나 더 · 확장 · "monitoring, release, and configuration processes" · 영구인가 걷어 낼 것인가 · "enforcing input validation and sanitization at this boundary" · "correlation IDs and structured logging") · 맞지 않는 때("no significant semantic differences" · "Avoid placing business rules or orchestration in the layer.") · Stack Overflow 답변이 옮긴 원문 문장("One way of organizing the design of the ANTICORRUPTION LAYER is as a combination of FACADES, ADAPTERS (both from Gamma et al. 1995), and translators …") · wiki 의 퍼사드 · 어댑터 풀이 · JEP 441(Release 21 · Delivered) · software-design/50 의 5절이 ACL 절인 것 · 실험 출력과 관찰 다섯(4파일 가운데 3파일을 고침 · 번역기 11줄).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 20-event-storming

- 본 것: `2-summary.md` 266줄 · `1-question.md` 19줄 · `3-answer.md` 96줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:25 | 사실 | "2013년 여름 직전에 지금 이름을 붙였다." → "2013년 여름에 널리 퍼지기 직전에 지금 이름을 붙였다." | Brandolini 2013: "I managed to find a cooler name - EventStorming - just before the whole thing exploded in summer 2013." — 원문은 여름에 퍼지기 직전이라 한다 <https://ziobrando.blogspot.com/2013/11/introducing-event-storming.html> | 고침 |
| 3-answer.md:90 (정답 9) | 이해 | "양쪽에만 있는 이름을 모두 신호로 본다." → "어느 한쪽에만 있는 이름(코드에만 있는 것·보드에만 있는 것)을 모두 신호로 본다." | "양쪽에만 있는"은 뜻이 통하지 않는다. 정리 글의 진단 절: "코드에만 있고 보드에 없는 이벤트, 보드에만 있고 코드에 없는 이벤트가 둘 다 신호다." | 고침 |

- 맞음을 확인한 것: 원글의 날짜(Monday, November 18, 2013) · "Event-Based modelling workshop that I presented at Italian Agile Day 2012" · "in hours instead of weeks" · "a large meeting room with 6..8 people" · "an Ikea paper roll" · 주황 · 파랑 · 보라의 쓰임("Explore the origin of Domain Events") · 애그리거트의 풀이("the portion of the system that receives commands and decides whether to execute them or not, thus producing a domain event") · "The resulting model is fully behavioral: there is no underlying data model that constraints the implementation" · eventstorming.com 의 "EventStorming is a flexible workshop format for collaborative exploration of complex business domains." · DDD Crew 용어집의 색 여덟 · "A Domain Event is a verb at the past tense." · Big Picture 의 "10-30+ people on one paper roll" · 단계 넷(Chaotic exploration · Enforce the timeline · Hotspots · Add concepts when needed) · Pivotal Events 의 "the events with the highest number of people interested" · Constraint 의 "It was called an aggregate before which is now officially a legacy word in EventStorming" · 라이선스 둘(README CC BY 4.0 · `LICENSE` CC BY-SA 4.0) · Leanpub 의 70% · 마지막 펴냄 2021-08-26 · 목차의 세 장 이름(오늘도 그대로다) · Spring 문서의 "by default, event listeners receive events synchronously" · "publishEvent() method blocks until all listeners have finished processing the event" · "it operates inside the transaction context of the publisher if a transaction context is available" · 실험의 두 보드에서 나오는 빈틈(첫 보드 셋 · 고친 보드의 "환불 완료됨"과 핫스폿 하나).
- 최신성: 판 번호 없는 Spring 문서 주소는 오늘 7.1.1 을 낸다. 글은 "Framework 7.0 … 6.2판 문서도 같은 문장"이라 적고, 옮긴 세 문장은 7.1.1 에도 그대로 있어 고치지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 합

- 본 줄 수 1,813 · 고침: 사실 2 · 질문정답 3 · 낡음 1 · 이해 1 · 문장 2줄 · 제안 0 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문 번호와 수(16 · 17 은 9, 나머지는 10) · 정답 번호 · 파일 목록은 `origin/main` 과 같다.

### 다음 묶음이 알아야 할 것

- 되풀이되는 꼴 둘: 질문이 "셋을 정의하라" · "왜 함께 쓰나"를 묻는데 그 가운데 한 조각이 정답에만 있다(16 의 질문 2 · 18 의 질문 7) · Reference 의 처방을 옮긴 표의 한 칸이 원문보다 좁다(18 의 "양방향").
- DDD Crew 저장소 셋 · Azure 의 ACL 문서 · Leanpub 의 책 쪽 · Brandolini 2013년 글은 오늘도 글이 적은 그대로다. `21-cqrs` 부터 이 출처들을 다시 쓰면 받아 둔 것으로 대조할 수 있다.
- 16 ~ 20 의 실험은 원본 코드가 저장소에 없어 출력을 그림 · 관찰과 손으로 맞췄다. 시간대 계산은 Python `zoneinfo` 로도 옮겨 돌릴 수 있다.

## 묶음 05 (21 ~ 25)

- 기준: 묶음 04 의 끝 bf27bb20(`origin/main` a6b11ef7 위) · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · 생성 문서 비교 통과.
- 이 다섯 주제에도 `4-study.md` 가 없어 세 파일만 봤다.
- 실험: 다섯 주제의 실험은 PostgreSQL 17.11 컨테이너와 JDK 21 에서 돌린 것이라 다시 돌리지 못했다(Docker 를 쓰지 않았고 원본 스크립트가 저장소에 없다). 출력을 그림 · 관찰 · 정답의 수와 손으로 대조했다 — 21 의 누락 수와 대기 시간, 22 의 40 = 33 + 7 과 주문 3 의 10,300 × 0.90 = 9,270, 23 의 599 + 403 = 1,002 와 `TreeMap` 네 줄(시각을 +09 로 옮겨 구간과 맞춤), 24 의 전표 번호 1 · 4 · 5 와 동시 이체 세 경우의 잔액 · 커밋 시간의 배수(14,307 / 2,412 ≈ 5.9 · 19,536 / 3,472 ≈ 5.6), 25 의 총액 차 16,873 = 5,171 + 2,651 + 8,571 + 5,000 − 4,519 − 1 과 `EXCEPT` 두 방향의 줄 · 분류별 건수의 합 1,001.
- 대조한 출처(직접 받음, 2026-12-23): Fowler bliki `CQRS` · `CommandQuerySeparation`(묶음 01 에서 받은 것) · eaaDev 의 `Effectivity` · `TemporalProperty` · `AccountingTransaction` · `AccountingNarrative` · 목록 쪽 · Evans 『DDD Reference』(2015) 감사의 글 · W3C PROV-DM · PostgreSQL 17 문서(9장 목차 · 9.17 · 9.28.10 · 8장 목차 · 8.5 · 8.14 · 부록 F 목차 · CREATE TRIGGER · 13.2 · 7.2 · 7.4 · 19.6 의 `max_slot_wal_keep_size`) · PostgreSQL 18 릴리스 노트 · Square 개발자 블로그의 Books 글 · Modern Treasury "Accounting for Developers, Part I" · InformIT 의 『Analysis Patterns』 목차 · Stripe 문서 셋(Payout reconciliation report · 보고서 열 설명 · Idempotent requests) · 토스페이먼츠 API 레퍼런스. 받아 둔 원문은 저장소에 싣지 않았다.
- 열지 못한 것: Kleppmann 『DDIA』 12장 본문 · Meyer 의 책 · Fowler 『Analysis Patterns』 본문. 글이 그 대목마다 "발췌로 확인 · 본문 미열람" · "목차로 확인"이라 적어 두었고 그 표시는 그대로 맞다(새로 확인하지 못한 의심은 없다).

### 21-cqrs

- 본 것: `2-summary.md` 285줄 · `1-question.md` 19줄 · `3-answer.md` 65줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:161 | 이해 | "위치가 단조 증가한다는 가정이 시퀀스 구멍에서 깨진다(실험)." → "\"위치보다 작은 seq는 모두 이미 읽었다\"는 가정이 시퀀스 구멍에서 깨진다(실험 — 위치 자체는 계속 커지기만 했다)." | 같은 글의 실험 그림에서 체크포인트는 40 → 42 로 커지기만 한다. 깨진 것은 "42 아래는 다 읽었다"는 가정이다(41 이 뒤늦게 커밋된다) — 앞 문장은 실험과 맞지 않았다 | 고침 |
| 2-summary.md:162 | 이해 | "`Hash Anti Join`(해시 반조인)" → "`Hash Anti Join`(해시 안티 조인 — 짝이 없는 행만 남기는 조인)" | "반조인"은 흔히 세미 조인(semi join)을 가리키는 말이라 안티 조인의 풀이로 쓰면 거꾸로 읽힌다. 풀이 없이 나온 직역 낱말 | 고침 |

- 맞음을 확인한 것: Fowler `CQRS` 의 날짜(14 July 2011) · "It's a pattern that I first heard described by Greg Young." · "you can use a different model to update information than the model you use to read information" · "beware that for most systems CQRS adds risky complexity" · "split that conceptual model into separate models for update and display, which it refers to as Command and Query respectively following the vocabulary of CommandQuerySeparation" · "so far the majority of cases I've run into have not been so good, with CQRS seen as a significant force for getting a software system into serious difficulties" · "CQRS should only be used on specific portions of a system (a BoundedContext in DDD lingo)" · `CommandQuerySeparation` 의 "The term 'command query separation' was coined by Bertrand Meyer in his book “Object Oriented Software Construction”" · Reference 감사의 글의 "Let me start with Greg Young, Udi Dahan and the people inspired by them, for CQRS and Event Sourcing." · PostgreSQL 17 의 절 번호 9.17 · 9.28.10 과 "the value obtained by nextval is not reclaimed for re-use if the calling transaction later aborts. This means that transaction aborts or database crashes can result in gaps in the sequence of assigned values." · `max_slot_wal_keep_size` 의 "the standby using the slot may no longer be able to continue replication due to removal of required WAL files" · 다른 글을 가리키는 자리 넷(distributed/20 의 실험 이름과 p50 15ms · max 3006ms · database/32 의 절 이름 · distributed/16 의 3절과 장애 5 · server-design/03 의 3절 · 4절과 표의 "CDC ✅ 유실 없음, 순서 보장").
- 문장 다듬기: 2줄 — "집필 3회 + 사실 점검 재실행 3회에서 14~25건" → "집필 3회 + 재실행 3회에서 14~25건"(94줄 · 실험 목록 282줄도 같은 꼴 — 정답 4 의 표기와 맞췄다).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 22-decision-log-and-provenance

- 본 것: `2-summary.md` 284줄 · `1-question.md` 19줄 · `3-answer.md` 63줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:38 | 이해 | 결정 레코드 그림의 "seq 40"(주문 3 의 행) → "seq 3" | 같은 글의 해시 체인 실험 출력에서 seq 40 은 주문 40 의 행이다(`40 | 40 | t | f`). 그림의 나머지 값(주문 3 · 10,300 · 9,270 · 09:03+09)은 실험의 주문 3 행과 같으므로 seq 만 다른 행의 것이었다. 실험의 원본 스크립트는 열지 못했고, 글 안의 두 자리를 맞춘 것이다 | 고침 |

- 맞음을 확인한 것: PROV-DM 의 판(W3C Recommendation 30 April 2013)과 정의 "provenance is defined as a record that describes the people, institutions, entities, and activities involved in producing, influencing, or delivering a piece of data or a thing" · 관계의 방향(`wasGeneratedBy` · `used` · `wasDerivedFrom` · `wasAssociatedWith`) · PostgreSQL 17 의 절 번호 9.5 · 8.14 · 8.5.1.3 과 "jsonb does not preserve white space, does not preserve the order of object keys, and does not keep duplicate object keys. If duplicate keys are specified in the input, only the last value is kept." · "When a timestamp with time zone value is output, it is always converted from UTC to the current timezone zone, and displayed as local time in that zone." · 실험의 수(GOLD 33 + 새 GOLD 7 = 40 · 주문 3 의 00:03:00+00 = 09:03+09) · reliability/18 의 4 · 5 · 6절과 "WARN 에서 환불 승인 0/100".
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 23-versioned-rules-and-effective-dating

- 본 것: `2-summary.md` 317줄 · `1-question.md` 19줄 · `3-answer.md` 71줄. 사실 · 질문과 정답 · 낡음 · 이해에서 고친 곳 없음.
- 맞음을 확인한 것: Fowler `Effectivity` 의 "Add a time period to an object to show when it is effective." 와 날짜(07 March 2004) · `Temporal Property` 의 날짜(07 March 2004) · 두 글 머리의 "this material is very much in draft form" · PostgreSQL 17 의 절 번호 8.17 · F.8 btree_gist · PostgreSQL 18 릴리스 노트의 "Allow the specification of non-overlapping PRIMARY KEY, UNIQUE, and foreign key constraints … This is specified by WITHOUT OVERLAPS for PRIMARY KEY and UNIQUE" · 실험의 수(599 + 403 = 1,002 · 주문 1001 의 3,000 / 3,500 · 72건 가운데 00:00 ~ 02:59 의 36건) · `TreeMap` 출력 네 줄(UTC 시각을 +09 로 옮기면 첫 판 이전 · v1 의 끝 1마이크로초 전 · v2 의 시작 · v3 의 시작) · advanced/09 의 규칙 ① ② 와 `MissingPolicy` · database/50 의 3 · 4 · 5절.
- 문장 다듬기: 3줄 — "입력 스냅숏" → "입력 스냅샷"(정리 글 80줄 · 정답 7 — 가리키는 22 의 표기와 맞춤) · "스키마(핵심, `scratchpad/dm/12/exp23.sql`):" → "스키마(핵심, 실험 목록의 `exp23.sql`):"(저장소에 없는 작업 자리의 경로를 뺐다).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 3 · 구조 제안 0 · 확인하지 못함 0.

### 24-double-entry-ledger

- 본 것: `2-summary.md` 445줄 · `1-question.md` 19줄 · `3-answer.md` 94줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:135 | 이해 | "분개 두 줄을 넣는 사이에는 합이 0이 아니다. 문장마다 검사하면 첫 줄에서 거절된다." → "분개를 한 줄씩 따로 넣으면 그 사이에는 합이 0이 아니다. 문장마다 검사하면 첫 줄에서 거절된다." | 같은 글의 `transfer` 함수는 두 줄을 한 `INSERT` 문장으로 넣는다 — 그 경우에는 문장 끝 검사도 통과하므로 "한 줄씩 따로 넣을 때"로 한정해야 맞다. 정답 3 은 이미 "분개를 한 줄씩 넣으면"이라 적는다. PostgreSQL 17 CREATE TRIGGER: "They can be fired either at the end of the statement causing the triggering event, or at the end of the containing transaction" | 고침 |
| 2-summary.md:371 | 이해 | "대략 제곱으로 자란다(해석)." → "대략 제곱으로 자란다(해석 — 딱 제곱이면 2배에 4배인데 실측은 그보다 컸다)." | 앞 문장의 실측은 2배에 약 5.5 ~ 5.9배다(표의 값으로 14,307 / 2,412 ≈ 5.9 · 19,536 / 3,472 ≈ 5.6). 제곱이면 4배라 읽는 사람이 수가 안 맞는다고 느낀다 — 어긋남을 글에 드러냈다 | 고침 |

- 맞음을 확인한 것: Fowler `Accounting Transaction` 의 "Link two (or more) entries together so that the total of all entries in a transaction is zero" · 날짜(22 January 2005) · "A two-legged transaction only ever has two entries … A multi-legged transaction allows any number of entries" · `AccountingNarrative` 의 세 Adjustment 문장("With Reversal Adjustment you leave the incorrect Accounting Transactions in place, but for each one you post an opposite Accounting Entry to cancel it out." · "leads to lots of entries that just cancel each other out" · Replacement 의 "you lose history of Accounting Transactions within the accounting framework. (You still can reconstitute it used Parallel Model, but that's not as direct.)") · eaaDev 목록의 Accounting Patterns 여섯(Posting Rule 없음) · InformIT 목차의 6장 "Inventory and Accounting" 과 "Posting Rules. … Posting Rule Execution. Posting Rules for Many Accounts." · Square 글의 날짜(October 16, 2019) · 지은이 · "all transactions (which we call “journal entries”) must balance to 0" · "effectively append-only and immutable once stored" · "a monotonic counter for each book reflecting its current version" · Modern Treasury 글의 날짜(펴냄 2022-08-17 · 고침 2025-08-13 — 오늘도 같다) · "Debit normal accounts increase with a debit entry and decrease with a credit entry." · "it's more accurate to store immutable transactions and always compute balances from those transactions" · PostgreSQL 17 의 "Constraint triggers must be AFTER ROW triggers on plain tables" · "triggers may be defined to fire for TRUNCATE, though only FOR EACH STATEMENT" · 13.2.1 의 "The search condition of the command (the WHERE clause) is re-evaluated" · 13.2.2 의 "a snapshot as of the start of the first non-transaction-control statement in the transaction" 와 "(and actually updated or deleted the row, not just locked it)" · 9.17 의 `ON CONFLICT` 로도 번호가 빈다는 문장 · reliability/04 의 F-22 · F-23 · 스냅샷 측정의 범위(11.770 / 9.975ms · 1.464 / 1.450ms).
- 정답 7 의 Difference Adjustment 풀이("전표 수는 적지만 원래 맞는 값이 한 전표에 드러나지 않는다")는 글쓴이의 풀이이고 틀리지 않다. Fowler 가 든 단점은 "more complicated to do" 다 — 고치지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-reconciliation

- 본 것: `2-summary.md` 351줄 · `1-question.md` 19줄 · `3-answer.md` 90줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:272 | 낡음 | "Stripe 문서는 키를 최소 24시간 뒤 정리할 수 있고, 정리된 뒤 같은 키를 쓰면 새 요청으로 처리한다고 적는다. 키가 정리된 뒤의 재시도는 …" → "Stripe 문서는 API v1에서 만든 지 24시간 이상 된 키를 자동으로 지우고, 지워진 뒤 같은 키를 쓰면 새 요청으로 처리한다고 적는다. 키가 지워진 뒤의 재시도는 …" | 오늘의 문서: "For API v1, Stripe automatically removes keys after they're at least 24 hours old. If you reuse a key after Stripe removes it, Stripe treats the request as new." <https://docs.stripe.com/api/idempotent_requests> — "지울 수 있다"가 "자동으로 지운다"로 바뀌었고 API v1 에 한정됐다 | 고침 |
| 2-summary.md:342 | 낡음 | 근거 줄의 "키는 최소 24시간 뒤 정리 가능" → "API v1은 24시간 이상 된 키를 자동으로 지움" | 위와 같다 | 고침 |
| 3-answer.md:67 (정답 7) | 낡음 | "Stripe 문서: 키는 최소 24시간 뒤 정리될 수 있고, 정리된 뒤 같은 키를 쓰면 새 요청으로 처리된다." → "Stripe 문서: API v1에서는 만든 지 24시간 이상 된 키가 자동으로 지워지고, 지워진 뒤 같은 키를 쓰면 새 요청으로 처리된다." | 위와 같다 | 고침 |

- 맞음을 확인한 것: Stripe 보고서 문서의 "The Payout reconciliation report helps you match the payouts you receive in your bank account with the batches of payments and other transactions that they relate to." · "only available if you have Automatic payouts enabled" · "If you use manual payouts … see the Balance report instead." · "reports in the Stripe Dashboard are always for a complete day" · "Report data follows a separate processing schedule" · 열 설명의 "Dates in the requested timezone, or UTC if not provided." · 멱등 문서의 "Stripe saves the status code and body of the first request … Retries with the same key return the saved response" · 토스페이먼츠 레퍼런스의 `GET /v1/payments/orders/{orderId}`("승인된 결제를 orderId 로 조회합니다") · `GET /v1/settlements` 의 `dateType`("soldDate(정산 매출일)나 paidOutDate(정산 지급일) 중 하나") · PostgreSQL 17 의 절 번호 7.2.1.1 · 7.4 와 "duplicates are eliminated unless EXCEPT ALL is used" · 실험의 수(위 — 총액 차의 분해 · `EXCEPT` 에 O303 이 없는 까닭 · `EXCEPT ALL` 여섯 줄 · 993 + 8 = 1,001 · 376 = 375 + O202) · 날짜 경계 그림의 9시간 두 구간 · advanced/18 의 2,893 / 6,000 · reliability/04 의 F-20 · F-21("대사 + 대사가 도는지 감시") · F-23.
- 문장 다듬기: 1줄 — "그 지급에 묶인 거래 묶음과 맞추게 한다" → "그 지급에 들어 있는 거래 묶음과 맞추게 한다".
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 3 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 05 의 합

- 본 줄 수 2,160 · 고침: 사실 0 · 질문정답 0 · 낡음 3 · 이해 5 · 문장 6줄 · 제안 0 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문 번호와 수(다섯 모두 10) · 정답 번호 · 파일 목록은 `origin/main` 과 같다.
- 다른 영역에 알릴 것: `cs/reliability/13-idempotency` 의 정리 글 37줄 · 294줄과 정답 24줄이 Stripe 의 멱등 키를 "24시간 이상 지나면 지울 수 있다"로 적는다 — 오늘의 문서는 "API v1 은 24시간 이상 된 키를 자동으로 지운다"이다(이 묶음에서는 고치지 않았다).

### 다음 묶음이 알아야 할 것

- 되풀이되는 꼴 셋: 글 안의 그림이 실험 출력의 한 행을 옮기면서 한 칸만 다른 행의 값을 쓴다(22 의 seq) · "해석" 줄의 어림(제곱)이 바로 앞의 실측 배수와 어긋난다(24) · 바깥 제품 문서(Stripe)의 "~ 할 수 있다"가 그 사이 "자동으로 ~ 한다"로 바뀐다(25).
- PostgreSQL 17 문서의 절 번호(7.2.1.1 · 7.4 · 8.5.1.3 · 8.14 · 8.17 · 9.5 · 9.17 · 9.28.10 · 13.2.1 · 13.2.2 · F.8)는 오늘도 글이 적은 그대로다. `26` 부터 같은 번호가 나오면 받아 둔 것으로 대조할 수 있다.
- 21 ~ 25 의 실험은 PostgreSQL 컨테이너의 것이라 다시 돌리지 못했다. 수는 출력끼리 · 출력과 관찰 사이의 덧셈과 뺄셈으로 맞췄다.

## 묶음 06 (26 ~ 28)

- 기준: `origin/main` a6b11ef7 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · 생성 문서 비교 통과.
- 이 세 주제에는 `4-study.md` 가 없어 세 파일만 봤다.
- 실험: 27 · 28 의 실험(JDK 21.0.12 · PostgreSQL 17.11 컨테이너)은 이 PC 에서 다시 돌리지 못했다. 입력과 출력을 읽어서 맞췄다(27 의 쿼리 네 모양은 `INSERT` 행을 손으로 따라가 출력 다섯 줄과 대조 · 28 의 계수는 `python3` 로 `0.45359237*9.80665 = 4.4482216152605` · `10/4.4482216152605 = 2.2481` 을 다시 계산).
- 대조한 출처(직접 받음, 2026-12-23): NASA MCO 사고조사위원회 1단계 보고서 PDF(글이 단 주소가 오늘도 열린다) · *Bates v Post Office (No.6)* 판결문 PDF(313쪽 — `pdftotext` 로 풀어 문단 번호로 찾음) · Microsoft Azure 블로그의 2012-02-29 장애 요약 · IANA tz `NEWS`(오늘의 맨 위 판은 2026f) · 이 저장소의 커리큘럼 글과 `advanced/` 30편 · 01 ~ 26 의 「장애 시나리오와 대처」 제목. 받아 둔 원문은 저장소에 싣지 않았다.

### 26-advanced-modeling-exercises

- 본 것: `2-summary.md` 255줄 · `1-question.md` 19줄 · `3-answer.md` 73줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:172 (「2. 권장 풀이 순서 — 5단계」의 4단계) | 질문정답 | (없음) → "2단계 뒤에 두는 까닭: 재생·대사는 "어느 시각 기준으로 줄 세우나"(16), "마감 뒤에 온 기록을 어디에 넣나"(15)를 전제로 한다. 2단계에서 두 시각·기준 시점을 먼저 익혀 두면 이 단계의 줄 세우기·귀속 규칙이 같은 물음의 연장으로 보인다." | 질문 9 가 "4단계를 2단계 뒤에 두는 이유를 설명하라"고 묻는데 정리 글에는 순서만 있고 까닭이 없었다 — 정답 9 에만 있던 까닭을 정리 글로 옮겼다(새 사실은 더하지 않았다) | 고침 |
| 2-summary.md:225 | 이해 | "13 유예 0일" → "13 유예에 들어간 날이 0일" | advanced/13 은 "1,000건을 10년 굴려도 유예에 들어간 날이 0일"이라 적는다. 같은 편의 질문에 "유예를 0일로 두면"이 따로 있어 "유예 0일"은 유예 기간을 0일로 둔 설정으로 읽힌다 | 고침 |
| 2-summary.md:250 | 이해 | 링크의 글 "api-design/06-refund" → "api-design/27-case-refund" | 링크가 가리키는 폴더는 `api-design/27-case-refund` 다. 글과 주소가 달랐다 | 고침 |
| 1-question.md:10 · 3-answer.md:41 (질문 6) | 질문정답 | "24 와 무엇이 같고 다른가"의 답(전표마다 차대 합 0 불변식 · 적립분마다의 소멸일)은 정리 글에 없고 24 와 advanced/14 · 16 에 있다 → 정리 글 「3. 문제 → 개념 표」 아래에 한 줄을 더하는 안 | (연결) 질문이라 이어진 글을 읽고 답하는 것이 의도일 수 있다. 정리 글은 14 · 16 → 24 의 이어짐만 적는다 | 제안 |
| 2-summary.md:109 | 이해 | 자료구조 표의 "유한 상태 기계 — 11·12·20"에서 12 를 "TTL 만료" 쪽으로만 두는 안 | 표 머리는 "각 편의 「쓰이는 자료구조·알고리즘」 절에서 모았다"인데 advanced/12 의 그 절은 상태 기계를 들지 않고 "TTL 홀드 + LAZY/SWEEP — 11 과 같은 축"만 든다. 홀드에 상태가 있다고 읽을 수는 있어 틀림으로 보지 않았다 | 제안 |

- 맞음을 확인한 것: 조합 수 다섯(04 의 2×3×3 = 18 과 금액을 가르는 3×3 = 9 · 08 의 2×3×2 = 12 · 17 의 3×3×2 = 18 · 20 의 2×3×3 = 18 · 29 의 여덟 조합과 19.7배) · 18 의 2,893 / 6,000 과 "100일 내내 깨끗" · 17 의 "결과를 모르는 호출이 하나라도 있으면 맞는 조합이 없다"와 STOP + FAILED_ONLY · SKIP + WHOLE_BATCH 가 경계 표에 따로 있음 · 08 의 raw → counted → chargeable 과 "0원부터 10만 원" · 01 의 481분째 · 02 · 04 의 "손계산" 항목 · 13 의 유예 0일 · 14 의 "한 번도 안 갈림" · 15 의 여섯 조합과 "윤년 2월 마감 = 3/1 06:00" · 16 의 "지연 5%부터 100/100 갈림" · 20 의 "18조합이 전부 같다" · 자료구조 표의 열여섯 줄(줄마다 든 편의 정리 글에서 그 낱말을 찾아 대조 — 12 의 상태 기계만 위 표의 제안으로 남김) · 커리큘럼 §13.4 의 선행(21, 15) · 링크 대상 폴더.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 27-dm-symptom-index

- 본 것: `2-summary.md` 458줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:66 (정답 9) | 질문정답 | "이미 0원으로 저장된 건은 대사로 찾아 정정한다(19-1)." → "이미 0원·UNKNOWN으로 저장된 건은 대사로 찾아 정정한다("실패"로 잘못 기록된 결제를 대사로 찾아 바로잡는 19-1과 같은 방법)." | 19 의 시나리오 1 은 "이미 실패로 기록된 건은 대사로 찾아 바로잡는다"라고만 적는다 — 질문 9 가 묻는 0원 · UNKNOWN 은 18-1 · 19-2 의 것이다. 처음 고친 문장("0원 합계, "실패"로 기록된 결제 … (19-1)")은 0원 합계를 여전히 19-1 의 것으로 가리키고 질문의 UNKNOWN 을 빠뜨려, 출처 대조에서 한 번 더 바로잡았다 | 고침 |
| 2-summary.md:226 | 이해 | "처음부터 폴드" → "처음부터 폴드(이벤트를 첫 줄부터 차례로 적용해 뷰를 다시 만듦)" | "폴드"가 이 글에서 풀이 없이 처음 나온다. 21 의 풀이("재구축 = 처음부터 다시 접기")와 같은 뜻으로 한 번 풀었다 | 고침 |

- 맞음을 확인한 것: `NN-k` 가리킴 전부(§0 ~ §8 과 장애 절의 가리킴을 01 ~ 26 · 28 의 시나리오 제목 119개와 줄마다 대조 — 어긋난 것 없음) · §6 의 메시지 열 줄(02 의 `failed to lazily initialize…` 와 `No default constructor for entity` · 05 의 40P01 · 07 의 23505 · 09 의 `afterCompletion threw exception` · 10 의 `시작일이 과거: 2025-01-01` · 13 · 28 의 `Invalid date 'February 29' as '2013' is not a leap year`) · 14 의 `round(2.5::numeric)` = 3 · 21 의 `HashSetOp Except` / `Hash Anti Join` · 25 의 분류 이름 셋 · 층의 수(열) · 쿼리 네 모양의 출력(주문 1 의 3,333 + 3,333 + 3,334 = 10,000 · 주문 6 의 12,000 대 11,000 · `FULL OUTER JOIN` 다섯 줄과 `ORDER BY 1, 4` 의 차례) · 일곱 반올림 모드의 합(가까운 쪽 · 내림 계열 3,333 × 3 = 9,999 · 올림 계열 3,334 × 3 = 10,002) · `9007199254740993` = 2^53 + 1 · 미국 DST 규칙(3월 둘째 · 11월 첫째 일요일).
- 문장 다듬기: 1줄 — 정답 1 의 "⑤ 시각 불일치" → "⑤ 시각 어긋남"(정리 글 §0 그림의 이름과 맞춤).
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 28-dm-incidents

- 본 것: `2-summary.md` 429줄 · `1-question.md` 19줄 · `3-answer.md` 70줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:36 | 낡음 | "커리큘럼 행은 Horizon을 "1999~"로 적었다." → "커리큘럼 행은 처음에 Horizon을 "1999~"로 적었고, 뒤에 "2000~"으로 고쳐졌다." | 이 저장소의 커리큘럼 글 §13.5 의 28 행은 지금 "Post Office Horizon 회계 불일치(2000~)"다(커밋 eb91962e 가 고쳤다). 영역 표도 "2000~"이다 | 고침 |
| 2-summary.md:73 | 이해 | "목표 첫 근점 고도 226 km" → "목표 첫 근점(궤도에서 화성에 가장 가까운 점) 고도 226 km" | "근점"이 풀이 없이 나온다. 보고서: "the first periapse altitude (point of closest approach to the planet)" | 고침 |
| 2-summary.md:75 | 이해 | "TCM-4 ~ MOI 사이 한 주" → "TCM-4 ~ MOI(Mars Orbit Insertion, 화성 궤도 진입) 사이 한 주" | "MOI"가 풀이 없이 나온다. 보고서: "the Mars Orbit Insertion (MOI) maneuver" | 고침 |
| 2-summary.md:78 | 이해 | "화성 엄폐로 신호 소실" → "화성 엄폐(우주선이 화성 뒤로 가려짐)로 신호 소실" | "엄폐"가 풀이 없이 나온다. 보고서: "Mars's occultation loss of signal" | 고침 |
| 2-summary.md:79 | 이해 | "ΔV 모델링 불일치" → "ΔV(속도 변화) 모델링 불일치" | 보고서: "velocity change (∆V) modeling issues" | 고침 |

- 맞음을 확인한 것(MCO 보고서): 근본 원인 문장 · "low by a factor of 4.45 (1 pound force=4.45 Newtons)" · "10-14 times more often" 과 비대칭 태양 전지판 · "barbecue" 모드와 전달되지 않음(기여 원인 4) · 처음 넉 달과 1999년 4월 · "within a week" · 시선에 수직(기여 원인 1) · "Mismodeling only occurred in the ground software" · 타임라인의 날짜와 값 전부(12-11 · 09-08 · 09-15 · 226 km · 150-170 km · 110 km · 80 km · 09:00:46 · 09:04:52 · 49초 · 21분 · 09-25 · 09-27 · 09-29 · 57 km · 10-15 · 11-10) · "approximately 170 kilometers lower than planned" · TCM-5 · 기여 원인 여덟의 제목 · 기여 원인 8 의 SIS 와 끝에서 끝 시험.
- 맞음을 확인한 것(판결문 — 문단 번호로): [1] 의 인용문 · [428] 의 날짜 둘과 인용문 넷("circa 40 Branches…" · "At this time we have not communicated…" · "an issue which began in May" · 영향 항목 둘) · 해결안 셋과 첫째안의 "significant data integrity concerns" · "tampering" · [431] · [446] ~ [448](£8,000 × 4 = £32,000 · 차이 £24,000 · 88개 지점 112건 · 연도별 65 + 6 + 9 + 7 + 9 + 16 = 112) · [450] 의 증언 · [676] · [794](2 · 29 · 21) · [824] ~ [825] · [940] · [943] ~ [945] 의 금액 여섯 · [963] ~ [964] · [968] ~ [971] · [973] · [975] ~ [978] · [1001] · [1003] · [1005] · [1008]. 판결문 [973] 의 원문은 "The answer to Issue 12 is…"로 찍혀 있지만 바로 위 [972] 가 "Issue (2)"라 글의 "Issue 2"가 맞다.
- 맞음을 확인한 것(Azure 글 · tz `NEWS`): "The leap day bug is that the GA calculated the valid-to date by simply taking the current date and adding one to its year." · 약 1000대 · 25분 타임아웃 · 연속 3번 · HI · 타임라인의 시각 열넷 · "This is the first time we've ever taken this step" · 7개 클러스터와 "blast" · 33% 크레딧의 대상 넷 · 2022f · 2023a · 2023b · 2023c 의 배포 시각과 문장("Chihuahua moves to year-round -06 on 2022-10-30" · "This year Lebanon springs forward April 20/21 not March 25/26" · "Model Lebanon's DST chaos by reverting data to tzdb 2023a.").
- 실험 A 의 "20년 동안 실패하는 날 5"는 2012 · 2016 · 2020 · 2024 · 2028 의 윤일 다섯으로 셈이 맞다.
- 문장 다듬기: 1줄 — "…는 가정이 그 경계를 지킨다고 믿어진다." → "사람들은 …는 가정이 그 경계를 지켜 준다고 믿는다."
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 4 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 06 의 합

- 본 줄 수 1,422 · 고침: 사실 0 · 질문정답 2 · 낡음 1 · 이해 7 · 문장 2줄 · 제안 2 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문 번호와 수(셋 모두 10) · 정답 번호 · 파일 목록은 `origin/main` 과 같다.
- 다른 영역에 알릴 것: 없음(25 의 Stripe 문장은 묶음 05 가 이미 적었다).

### 다음 묶음이 알아야 할 것

- 이 영역의 번호 붙은 주제(01 ~ 28)는 이 묶음으로 끝났다. `basic/` · `advanced/` 컬렉션(각 30편)은 이 묶음들이 보지 않았다 — 26 · 27 이 옮긴 수치를 대조할 때만 열었다.
- `advanced/` 의 글들은 「근거」 절에 원본 과제의 절대 경로를 적고 있다(저장소 전체에 같은 꼴). 이 작업의 범위 밖이라 고치지 않았다.
- 되풀이되는 꼴 둘: 안내 · 색인 글이 다른 글의 수치를 줄여 옮기면서 뜻이 달라진다(26 의 "유예 0일") · 글이 "커리큘럼은 이렇게 적었다"고 한 자리가 그 사이 고쳐졌다(28).
