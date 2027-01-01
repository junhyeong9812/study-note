# 로드맵의 새 주제 — domain-modeling

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 29-validation-layers-and-specification — 검증의 층과 Specification

### 범위

- 검사를 "판단에 무엇이 필요한가"로 넷으로 나눈다(형식 · 불변식 · 상태에 기대는 규칙 · 정책)와 층마다 검사하는 자리.
- 층의 차례와 오류를 알리는 두 방식(첫 오류에서 예외 · 모아서 돌려주기 — Notification), Jakarta Validation 의 `Validator.validate` 와 그룹 시퀀스.
- 유효함은 동작에 묶인다(Fowler "ContextualValidation" · Bogard) — `isValid()` 하나와 동작마다의 규칙 묶음.
- Specification 패턴: `isSatisfiedBy`, 쓰임 셋(검증 · 선택 · 주문 제작), 구현 셋(Hard Coded · Parameterized · Composite), 포섭(Subsumption)과 부분 충족(Partially Satisfied Specification), 쓰지 말 때.
- 명세 · 정책 · 엔티티 메서드 가운데 무엇을 어디에 두나.
- 장애 여섯: `isValid()` 하나가 저장을 막음 · 첫 오류에서 예외 · 뒤 층까지 모으기 · 규칙 두 벌(검증과 조회) · 상태 검사만 믿음 · 명세 과용.
- 파일: 정리 글(408줄) · 질문 10 · 정답 10 · 단계 학습(절 8 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 08(도메인 서비스와 정책) 뒤. 폴더 번호는 29 이고, 커리큘럼 정본 13.2 절의 끝에 줄을 더해 읽는 자리를 적은 뒤 `cs/domain-modeling/curriculum.md` 를 생성기로 다시 만들었다.

### 이미 있어 뺀 것과 가리킨 글

분석은 "검증의 자리는 `software-design/23` 한 곳, Specification 은 검색 결과 0"이라고 적었지만 실제로는 일부가 다뤄져 있었다. 그래서 범위를 좁혔다.

- 검증의 3분법(입력 형식 검증 · 도메인 불변식 · 컨텍스트 의존 규칙)과 예 코드, 중복 검사의 해법 셋과 TOCTOU 는 원고 `domain-modeling/domain-vs-application-logic` 「회색지대 1 · 2」에 있다. 이 글은 3분법을 표 한 장으로만 다시 적고(정책을 넷째 줄로 더함) 그 글을 가리켰다. 유니크 검사의 해법은 다시 쓰지 않았다.
- 컨트롤러에만 둔 규칙을 다른 진입점이 우회하는 장애는 `domain-modeling/01` 장애 2 — 가리키기만 했다.
- parse, don't validate 와 검증한 사실을 타입에 남기기는 `software-design/24`, 사전조건 · 클래스 불변식과 방어적 중복은 `software-design/23` — 다시 풀지 않았다.
- 명세를 조회 조건으로 쓰기(쿼리 메서드 폭증 · Spring Data JPA `Specification` 으로 저장소 구현 · 규칙이 SQL 에 복제됐을 때의 실험)는 `domain-modeling/10` 3절과 실험 A — 가리켰고, 이 글은 검증 쪽과 패턴 자체(구현 셋 · 포섭 · 부분 충족)를 썼다.
- 정책 객체(Strategy)와 if 와의 맞바꿈은 `domain-modeling/08`, 동시성 앞에서 불변식을 지키는 것은 `domain-modeling/05` 실험 B, DB 제약은 `domain-modeling/06` 「적용」 4절, 여러 검증 오류의 응답 꼴(`errors` 배열)은 `api-design/04` 3절 — 모두 한 줄로 가리켰다.
- 낱말 검색(Specification · 명세 패턴 · isSatisfiedBy · Notification · isValid · 형식 검증 · 입력 검증): `cs/` 에서 패턴으로서의 Specification 을 다룬 글은 `domain-modeling/08`(한 줄)과 `domain-modeling/10`(3절)뿐이었다. `languages/` · `playground/` 에는 이 범위를 다루는 글이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Eric Evans · Martin Fowler, "Specifications"(PDF 를 글자로 바꿔 전부 읽음) — 핵심 생각 · `isSatisfiedBy` · 쓰임 셋과 예 · Consequences · When Not to Use · 구현 셋의 좋은 점과 대가 · Subsumption · Partially Satisfied Specification · 전체 프로토콜. <https://martinfowler.com/apsupp/spec.pdf>
- InformIT 의 『Domain-Driven Design』 목차 — 9장 "SPECIFICATION" · "Applying and Implementing SPECIFICATION", 10장 "Extending SPECIFICATIONS in a Declarative Style", 출간일(2003-08-20). 절 이름만 확인했다. <https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217>
- Martin Fowler, "ContextualValidation"(2005-12-07) 전문. <https://martinfowler.com/bliki/ContextualValidation.html>
- Martin Fowler, "Replacing Throwing Exceptions with Notification in Validations"(2014-12-09) — 들머리와 "When to use this refactoring" 절. <https://martinfowler.com/articles/replaceThrowWithNotification.html>
- Martin Fowler, "Notification"(2004-08-09) — 정의와 "How it Works" 첫 문단. <https://martinfowler.com/eaaDev/Notification.html>
- Jimmy Bogard, "Validation in a DDD world"(2009-02-15) 전문. <https://lostechies.com/jimmybogard/2009/02/15/validation-in-a-ddd-world/>
- Jakarta Validation 3.1 명세(Final · Release 2024-03-28) — 1.2 Specification goals, 5.4 Group and group sequence, 5.4.2 Group sequence, 6.1 Validator API 의 `validate` 서명과 주석. <https://jakarta.ee/specifications/bean-validation/3.1/jakarta-validation-spec-3.1.html>
- OWASP Cheat Sheet Series, "Input Validation Cheat Sheet" — 저장소의 마크다운 원문(master 가지)으로 Introduction · Input Validation Strategies · Parse Safely, Then Validate 를 읽었다. <https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md>
- Spring Data JPA 문서 "Specifications"(문서의 판 표시 4.2.1) — Evans 의 명세 개념에 바탕을 둔다는 문장, `PredicateSpecification`(4.0 에 들어옴). <https://docs.spring.io/spring-data/jpa/reference/jpa/specifications.html>
- Java SE 21 API `java.util.function.Predicate` — `and` · `or` · `negate` 와 단락 평가. <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/Predicate.html>
- 받았지만 글에 인용하지 않은 것: Evans 『DDD Reference』(2015) PDF(Specification 항목이 없음을 확인 — "Declarative Design" 에서 낱말로만 나온다), RFC 9457(`errors` 확장의 예 — `api-design/04` 가 이미 다뤄 가리키기만 했다).

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — A: 같은 검사 일곱 개를 첫 오류에서 예외를 던지는 방식과 층마다 모으는 방식으로(요청 5번 vs 3번). B: 같은 주문을 `isValid()` 하나와 동작마다의 규칙 묶음에. C: 조합 명세로 검증 · 선택 · 못 채운 잎 · 명세끼리의 포섭, 그리고 `or` 노드를 더하면 못 채운 잎의 목록이 틀리는 것(출처 대조 때 더함). 모두 JDK 21.0.5 temurin · Linux 7.0 · 단일 파일 실행, 각 3회 같은 출력. 정리 글의 코드(실험 A 의 `checkCollect`, 실험 C 의 `Spec` · `MaxTemp`)는 돌린 소스에서 옮겼다.
- 돌리지 않았다 — 「적용」 2절의 Jakarta Validation 애노테이션 코드와 Spring Data JPA 의 명세(의존성을 받지 않았다). 글에 "돌려 보지 않았다"고 밝혔다. 「적용」 3절의 grep 과 테스트 조각도 돌리지 않은 본보기다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/domain-modeling/08-domain-services-and-policies/2-summary.md` — 동작·원리 4절의 "참/거짓 판정 규칙(조건 충족 여부)은 같은 책 9장의 SPECIFICATION으로 꺼낼 수 있다" 줄 끝이나 "관련 주제·근거"의 후속에 한 줄: 검증의 층과 명세 패턴은 `[29-validation-layers-and-specification](../29-validation-layers-and-specification/2-summary.md)`.
- `cs/domain-modeling/10-repositories-and-factories/2-summary.md` — 동작·원리 3절(쿼리 메서드 폭증과 명세)의 Evans 9장 줄 아래: 패턴 자체(구현 셋 · 포섭 · 부분 충족)와 검증 쪽 쓰임.
- `cs/domain-modeling/01-domain-vs-application-logic/2-summary.md` 장애 2의 대처 줄이나 "관련 주제·근거" — 검증을 층으로 나누는 법.
- `cs/domain-modeling/domain-vs-application-logic/2-summary.md` 「회색지대 1」 끝 — 3분법에 정책을 더한 네 층과 오류를 모으는 법.
- `cs/software-design/24-types-as-invariants/2-summary.md` "관련 주제·근거" — 타입으로 남기기 전후의 검증 층.
- `cs/api-design/04-error-format-problem-details/2-summary.md` 3절(여러 오류를 한 번에) — 서버 안에서 오류를 모으는 쪽(Notification).

### 확인하지 못한 것

- Evans 『Domain-Driven Design』 9 · 10장의 본문은 열지 못했다. 패턴의 내용은 Evans · Fowler 의 논문에서만 옮겼고 책은 절 이름만 적었다.
- "Specifications" 논문의 발표 연도는 PDF 에 없어 글에 적지 않았다.
- 같은 논문의 Subsumption 정의 문장("B is a special case of A if and only if … where A is satisfied by X, B will always be satisfied by X also")은 바로 뒤의 예(롱비치 경유)와 `and` 규칙이 가리키는 방향과 반대로 읽힌다. 글은 예와 `and` 규칙의 방향으로 적고 그 사실을 한 줄로 밝혔다. 어느 쪽이 저자의 뜻인지는 책으로 확인하지 못했다.
- 검사를 넷으로 묶은 것(3분법 + 정책)은 이 글의 정리이고 한 출처의 분류가 아니다. 글에 그렇게 적었다.
- Fowler 의 "Notification"(2004)은 저자가 초안 상태라고 밝힌 글이다. OWASP 문서 · Spring Data JPA 문서는 판이 붙지 않은(또는 지금 판의) 문서를 받았다.
- `math/01` 이 함의를, `security/18` 이 입력을 질의에 넣는 문제를 다룬다는 것은 제목과 주제 목록으로만 보고 가리켰다(본문의 해당 절을 읽지 않았다).

### 출처 대조

출처 열 곳을 모두 새로 받아 정리 글의 사실 문장 약 90개(어림)를 원문과 견주고, 실험 셋을 다시 돌려 같은 출력을 얻었다. 정리 글에서 열 곳을 고쳤다 — 여권의 불변식 예(만료일이 지났는지는 오늘 날짜를 알아야 한다)를 바꿈 · 실험 A 의 "지난 날짜" 검사가 불변식이 아님을 밝히고 이름표를 바꿔 다시 돌림(출력은 같다) · Fowler "Notification" 의 정의에서 빠진 대목 · Bogard 의 추정 표현 · 논문이 "패턴을 다시 생각하라"고 한 신호에서 빠진 `isGeneralizationOf` · 논문의 신호가 아닌 것을 논문의 것으로 적은 장애 6의 원인 · 못 채운 잎 모으기가 `or` 에서는 틀린다는 한계(반례를 돌려 확인)와 그에 맞춘 두 문장 · 「적용」 2절 코드의 빠진 상한과 선언 없는 변수. 정답 글은 한 곳(같은 신호), 단계 학습은 세 곳(같은 신호 · Q9 와 Q10 의 첫 힌트가 답의 낱말을 쓰던 것)을 고쳤다. 남은 약한 곳: 책의 9 · 10장 본문은 여전히 미열람이고, 「적용」 2절의 코드는 요청 레코드만 Jakarta Validation API 3.1.1 로 컴파일해 봤을 뿐 검증기로 돌리지 않았으며, Spring Data JPA 쪽은 문서로만 확인했다.
