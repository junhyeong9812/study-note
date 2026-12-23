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
