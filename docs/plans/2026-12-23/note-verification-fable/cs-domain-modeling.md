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
