# database/59-conceptual-modeling-and-er-to-schema — 개념 모델링과 ER에서 스키마로: 관계의 수가 테이블의 모양을 정한다 — 정리 (힌트)

## 해결하는 문제

"학생이 과목을 수강한다"는 요구를 듣고 곧바로 테이블을 만들었다.

```text
  student(id, name, course_id)        <- 학생 행에 과목 번호 칸 하나

  kim이 과목을 하나 더 듣는다. 어디에 적나?
    (가) course_id2 열을 더한다        -> 세 번째 과목에서 또 막힌다
    (나) course_id에 '10,20'을 넣는다   -> 외래 키를 걸 수 없고 조인이 안 된다
    (다) kim의 행을 하나 더 넣는다       -> 기본 키가 막는다. 키를 풀면 이름이 두 곳에 적힌다
```

- 세 길이 모두 막힌 까닭은 열 이름이나 타입이 아니다. "한 학생이 과목을 **몇 개까지** 듣나, 한 과목을 학생 **몇 명까지** 듣나"를 묻지 않고 테이블부터 그렸기 때문이다.
- 답이 "양쪽 다 여럿"이면 이 관계는 학생 테이블에도 과목 테이블에도 들어갈 자리가 없다. 테이블이 하나 더 있어야 한다.

쉬운 예: 집을 짓기 전에 평면도를 그린다. 방이 몇 개이고 어느 방이 어느 방과 문으로 이어지는지를 먼저 정한다. 벽돌을 쌓은 뒤에 "이 방에서 저 방으로도 가야 한다"를 알게 되면 벽을 허물어야 한다.

똑같은 구조다.\
개념 모델링은 테이블을 만들기 전에 **무엇이 있고(개체), 무엇과 무엇이 이어지며(관계), 한쪽 하나에 반대쪽이 몇 개 붙는가(카디널리티)**를 그림으로 정하는 일이다. 그 답이 정해지면 테이블의 수와 외래 키의 자리, 제약이 규칙대로 따라 나온다.

실무 예:
- 연결 테이블에 같은 쌍이 두 번 들어가 합계가 부풀었다.
- 회원마다 하나라고 믿은 프로필이 둘이 되어 단건 조회가 깨졌다.
- "주문에는 상품이 한 줄 이상"이라는 규칙이 스키마 어디에도 없어 빈 주문이 쌓였다.

이 주제의 자리: 앞 주제 [01번](../01-relational-model-and-algebra/2-summary.md)이 릴레이션이 무엇인지를, [02번](../02-keys-and-constraints/2-summary.md)이 키와 제약이 무엇을 막는지를 다뤘다. 이 글은 그 둘을 재료로 "요구를 어떤 테이블들로 나눌까"를 정하는 첫 단계를 다룬다. 뒤 주제 [03번](../03-normalization/2-summary.md)의 정규화는 이렇게 나온 테이블을 함수 종속으로 검사하는 단계이고, [51번](../51-object-relational-structural-mapping/2-summary.md)은 같은 규칙을 객체 쪽에서 본다.

## 동작·원리

### 1. 설계의 세 단계 — 개념 · 논리 · 물리

```text
  요구 수집          개념 설계                 논리 설계                   물리 설계
  "누가 무엇을   ->  개체 · 관계 · 속성    ->  테이블 · 열 · 키 · 제약  ->  인덱스 · 저장 구조
   기록하나"         (ER 그림)                 (CREATE TABLE)              (06 ~ 09번)
                     제품과 무관               관계 모델에 맞춤             제품마다 다름
```

- Silberschatz 7판 6장은 설계를 이렇게 나눈다. 먼저 사용자의 데이터 요구를 모은다. 다음에 데이터 모델을 골라 요구를 *개념 스키마*로 옮긴다. 마지막에 추상 모델을 구현으로 옮기는데, 이것이 논리 설계(스키마를 정함)와 물리 설계(저장 배치를 정함)다(6장 슬라이드 "Design Phases").
  - *개념 스키마(conceptual schema)*: 무엇을 기록하고 그것들이 어떻게 이어지는지를 적은 것. 테이블인지 문서인지는 아직 정하지 않는다.
- 같은 장은 설계가 피해야 할 것을 둘로 든다. 같은 정보를 되풀이해 적는 *중복*과, 요구의 어떤 면을 담지 못하는 *불완전함*이다("Design Alternatives"). 들머리의 (가)는 불완전함이고 (다)는 중복이다.
- 설계의 도구도 둘이다. 개체와 관계로 그리는 ER 모델(이 글)과, 나쁜 설계를 형식으로 가려내는 정규화 이론(03번)이다("Design Approaches").
- ER 모델은 Peter Chen이 1976년 ACM TODS 1권 1호에 낸 논문에서 나왔다. 논문은 데이터를 보는 층을 넷으로 나누고, ER 모델이 그 가운데 위의 두 층(머릿속의 개체와 관계 · 그것을 데이터로 적는 구조)을 다룬다고 적는다(Chen 1976 2.1절).

### 2. 개체 · 속성 · 관계 — ER 모델의 낱말

```text
        ┌─────────┐         ╱╲          ┌─────────┐
        │ student │────────╱수강╲────────│ course  │
        └─────────┘        ╲    ╱        └─────────┘
          id  name          ╲╱            id  title  credits
          ──                 │            ──
                         enrolled_on         네모 = 개체 집합 · 마름모 = 관계 집합
                                             밑줄 = 기본 키 · 관계에도 속성이 붙는다
```

- Chen의 정의는 짧다. 개체는 "구별해서 가리킬 수 있는 '것'"이고("An entity is a "thing" which can be distinctly identified"), 관계는 "개체들 사이의 연관"이다("A relationship is an association among entities" — 2.2절).
  - *개체(entity)*: 회원 한 명, 과목 하나처럼 다른 것과 구별되는 것 하나.
  - *개체 집합(entity set)*: 같은 속성을 가진 개체의 모음. 테이블로 옮겨지는 것은 이쪽이다. 실무에서는 개체 집합을 그냥 "개체"라고 부른다(Mermaid 문서도 이 관행을 적는다).
  - *관계 집합(relationship set)*: 개체 집합들에서 하나씩 뽑은 묶음 `(e1, e2, …, en)`의 집합. 수학의 관계다(Silberschatz 6장 "Relationship Sets"). **집합**이므로 같은 묶음은 한 번만 든다.
- 속성은 개체를 설명하는 값이다. 종류에 따라 옮기는 법이 달라진다(6장 "Complex Attributes").
  - *복합 속성*: 더 작은 부분으로 나뉘는 속성. 주소 = 도로명 + 시 + 우편번호.
  - *다중값 속성*: 한 개체가 값을 여러 개 갖는 속성. 전화번호들.
  - *유도 속성*: 다른 속성에서 계산되는 속성. 생년월일에서 나오는 나이.
- 관계 집합에도 속성이 붙는다. 수강 신청일은 학생의 것도 과목의 것도 아니고 "이 학생이 이 과목을 듣는다"는 사실의 것이다("Relationship Sets (Cont.)").
- 관계에 끼는 개체 집합의 수를 *차수(degree)*라 한다. 둘이면 이항, 셋이면 삼항이다. 같은 장은 관계 집합의 대부분이 이항이라고 적는다("Degree of a Relationship Set").
- 한 개체 집합이 한 관계에 두 번 낄 수도 있다. 과목과 선수 과목이 그렇다. 이때 각 자리의 이름(`course_id` · `prereq_id`)을 *역할(role)*이라 한다("Roles"). 테이블에서는 자기 자신을 가리키는 외래 키가 된다.
- 무엇을 개체로 보고 무엇을 관계로 볼지는 정해져 있지 않다. Chen은 결혼을 예로 들어, 어떤 사람은 개체로 보고 어떤 사람은 관계로 본다고 적는다. 그 환경에 맞게 정하는 사람의 결정이다(2.2절 각주).

### 3. 카디널리티와 참여 — 관계마다 묻는 두 질문

```text
  질문 1 (최대)  한쪽 하나에 반대쪽이 많아야 몇 개 붙나?     -> 1 또는 여럿
  질문 2 (최소)  한쪽 하나에 반대쪽이 적어도 몇 개 붙어야 하나? -> 0 또는 1

  dept ──1────────n── emp      부서 하나에 사원 여럿, 사원 하나에 부서 하나    1:n
  student ──m────n── course    학생 하나에 과목 여럿, 과목 하나에 학생 여럿    n:m
  member ──1─────1── card      회원 하나에 회원증 하나, 회원증 하나에 회원 하나 1:1
```

- *대응 카디널리티(mapping cardinality)*: 한 개체가 관계를 통해 이어질 수 있는 상대 개체의 수. 이항 관계에서는 일대일 · 일대다 · 다대일 · 다대다 넷 가운데 하나다(Silberschatz 6장 "Mapping Cardinality Constraints").
  - 흔한 오해: 01번의 "카디널리티"(릴레이션의 튜플 수)나 옵티마이저의 카디널리티(행 수 추정)와 같은 말이 아니다. 여기서는 관계 한 줄의 양 끝에 붙는 수다.
- Chen은 자기 그림이 1:n, m:n, 1:1을 가를 수 있다는 것을 장점으로 들었다. 부서와 사원은 1:n이고, 프로젝트와 사원은 m:n이며, 관계 모델은 이 정보를 담지 않는다고 적었다(3.1절 (4)).
- *참여(participation)*는 최소 쪽의 답이다. 개체 집합의 개체가 빠짐없이 관계에 하나 이상 끼면 *전체 참여*, 끼지 않는 개체가 있어도 되면 *부분 참여*다("Total and Partial Participation").
- 둘을 한 번에 적는 표기가 `최소..최대`다. `1..1`은 "꼭 하나", `0..*`는 "없어도 되고 여럿도 된다"다. 최소가 1이면 전체 참여다("Notation for Expressing More Complex Constraints").

같은 뜻을 그리는 표기가 여럿이다. Mermaid 문서는 가장 널리 쓰인다는 까마귀발(crow's foot) 표기를 쓴다.

```text
  선 끝의 모양            Mermaid erDiagram의 글자 (왼쪽 끝 · 오른쪽 끝)    뜻              최소..최대
  동그라미 + 막대         |o  ·  o|                                       없거나 하나      0..1
  막대 둘                 ||  ·  ||                                       꼭 하나          1..1
  동그라미 + 까마귀발     }o  ·  o{                                       없거나 여럿      0..*
  막대 + 까마귀발         }|  ·  |{                                       하나 이상        1..*
```

- 글자와 뜻은 Mermaid 문서 "Relationship Syntax"의 표에서 옮겼다(`최소..최대` 칸은 이 글이 붙였다). 선 끝의 글자는 **그 끝에 있는 개체가 상대 하나에 몇 개 붙는가**를 말한다. `CUSTOMER ||--o{ ORDER`는 "고객 하나에 주문이 0개 이상, 주문 하나에 고객이 꼭 하나"로 읽는다. 선의 `--`는 식별 관계, `..`는 비식별 관계다. Mermaid 문서는 이것을 한쪽이 다른 쪽 없이 존재할 수 없는가로 가른다. 키를 빌려 오는가로 보는 6절보다 넓은 뜻이다.
- Silberschatz의 표기는 다르다. 화살표가 "하나", 화살표 없는 선이 "여럿", 겹줄이 전체 참여다("Representing Cardinality Constraints in ER Diagram"). 그림을 읽을 때는 어느 표기인지부터 확인한다.
- 수를 적는 끝도 서로 반대다. Silberschatz의 `l..h`는 선이 붙은 개체가 관계에 몇 번 끼는가를 그 개체 쪽에 적는다(최대가 1이면 그 개체는 관계에 많아야 한 번 낀다). 까마귀발은 그 끝의 개체가 상대 하나에 몇 개 붙는가를 적는다.

### 4. 관계를 테이블로 옮기는 규칙

규칙의 뿌리는 하나다. **관계 집합의 기본 키가 무엇인가**를 보면 그 관계가 어느 테이블에 들어갈 수 있는지가 정해진다.

```text
  관계 R(A의 키, B의 키) — 한 행 = "이 A와 이 B가 이어져 있다"

  n:m   R의 키 = (A의 키, B의 키)  -> A 테이블과도 B 테이블과도 키가 다르다 -> 따로 테이블
  1:n   R의 키 = "여럿" 쪽의 키     -> "여럿" 쪽 테이블과 키가 같다         -> 그 테이블의 열로 합친다
  1:1   R의 키 = 어느 쪽 키든 된다  -> 어느 쪽 테이블에든 합칠 수 있다
```

- Silberschatz 6장 "Choice of Primary key for Binary Relationship"가 이 세 줄이다. 다대다는 두 키의 합이 최소 슈퍼키이고, 일대다는 "여럿" 쪽의 키가 최소 슈퍼키이며, 일대일은 어느 쪽이든 된다.
- 1:n에서 사원 한 명은 관계에 많아야 한 번 나온다. 그래서 `R(emp_id, dept_id)`의 키는 `emp_id`이고, 이것은 사원 테이블의 키와 같다. 키가 같은 두 테이블은 한 테이블로 합쳐도 행이 늘지 않는다. 합친 결과가 `emp(id, …, dept_id)`이고, `dept_id`가 외래 키다.
- 반대로 "하나" 쪽에 두면 부서 한 행에 사원 번호 여럿을 담아야 한다. 열 하나에는 값 하나만 들어가므로(1NF — 03번) 들머리의 (가) · (나) · (다)로 돌아간다.

| ER의 것 | 테이블로 옮긴 것 | 근거(6장 슬라이드) |
|---|---|---|
| 강한 개체 집합 | 같은 속성의 테이블. 기본 키 그대로 | "Representing Entity Sets" |
| 복합 속성 | 부분마다 열 하나로 편다(`address_city`, `address_zip`) | "…Composite Attributes" |
| 다중값 속성 | 따로 테이블 `(주인의 키, 값)`. 값마다 한 행 | "…Multivalued Attributes" |
| n:m 관계 | 따로 테이블 `(A의 키, B의 키, 관계의 속성)` | "Representing Relationship Sets" |
| 1:n 관계 | "여럿" 쪽 테이블에 "하나" 쪽의 키를 열로 더한다 | "Redundancy of Schemas" |
| 1:1 관계 | 어느 한쪽 테이블에 상대의 키를 열로 더한다 | 같은 곳 (Cont.) |
| 약한 개체 집합 | 주인의 키 + 구별자를 기본 키로 하는 테이블(6절) | "Representing Entity Sets" |

- n:m을 옮긴 테이블을 이 글에서는 *연결 테이블*이라 부른다(51번과 같은 낱말). PostgreSQL 문서도 다대다를 외래 키 둘을 가진 테이블로 구현한다고 적고, 예의 기본 키를 두 외래 키 열의 묶음으로 둔다(`order_items`의 `PRIMARY KEY (product_no, order_id)` — PostgreSQL 19 5.5.5).
- 1:n에서 "여럿" 쪽의 참여가 부분이면 합친 열에 NULL이 생긴다. 같은 장이 그렇게 적는다("Redundancy of Schemas (Cont.)"). 이 NULL이 싫으면 1:n도 따로 테이블로 둘 수 있다.
- 유도 속성은 다른 속성에서 계산되므로 열로 둘지는 선택이다. 열로 두면 원본과 어긋날 수 있는 사본이 생긴다(03번의 반정규화).
- 상속(일반화 · 특수화)을 옮기는 법은 둘이다. 상위 테이블 + 하위 테이블마다 상위의 키와 자기 속성(조회에 두 테이블이 든다), 또는 하위 테이블마다 물려받은 속성까지 전부(겹치는 개체는 같은 값이 두 번 적힌다)("Representing Specialization via Schemas"). 테이블 하나에 모으는 길까지 넣은 세 가지의 비교는 [51번](../51-object-relational-structural-mapping/2-summary.md)의 상속 매핑 절에 있다.

### 실험: 다대다를 한쪽의 외래 키로 담으려 하면

학생 테이블에 `course_id` 열을 둔 꼴(`student_a`)과, 연결 테이블 `enrollment(student_id, course_id, enrolled_on)`에 `PRIMARY KEY (student_id, course_id)`를 둔 꼴을 견줬다. 과목은 10번과 20번(각 3학점), 학생은 1번 kim과 2번 lee다.

```text
(실험, SQLite 3.45.1 · Python 3.12.3 sqlite3 모듈 · PRAGMA foreign_keys = ON, 2026-12-31)
  ok    INSERT INTO student_a VALUES (1,'kim',10)
  ERROR INSERT INTO student_a VALUES (1,'kim',20) -> IntegrityError: UNIQUE constraint failed: student_a.id
  ok    INSERT INTO enrollment VALUES (1,10,'2026-03-02')
  ok    INSERT INTO enrollment VALUES (1,20,'2026-03-02')
  ok    INSERT INTO enrollment VALUES (2,10,'2026-03-03')
  ERROR INSERT INTO enrollment VALUES (1,10,'2026-03-09') -> IntegrityError: UNIQUE constraint failed: enrollment.student_id, enrollment.course_id
  ERROR INSERT INTO enrollment VALUES (3,10,'2026-03-09') -> IntegrityError: FOREIGN KEY constraint failed
  ok    SELECT s.name, sum(c.credits) FROM student s JOIN enrollment e ON e.student_id=s.id JOIN course c ON c.id=e.course_id GROUP BY s.id ORDER BY s.id -> [('kim', 6), ('lee', 3)]
```

- `student_a`는 kim의 두 번째 과목을 받지 못한다. 학생 테이블의 키는 학생 하나에 행 하나를 뜻하기 때문이다.
- 연결 테이블은 kim의 두 과목과 10번 과목의 두 학생을 모두 받는다. 복합 기본 키가 같은 쌍의 두 번째 행을 막고, 외래 키가 없는 학생(3번)을 막는다.
- 관계 집합이 "집합"이라는 정의(같은 묶음은 한 번)를 테이블에서 지키는 것이 이 복합 키다.

연결 테이블에 대리 키(`id`)만 기본 키로 두고 쌍에는 아무 제약도 걸지 않으면 이렇게 된다.

```text
(실험, 같은 환경, 2026-12-31)
  ok    INSERT INTO enrollment_b(student_id,course_id) VALUES (1,10),(1,20),(1,10)
  ok    SELECT s.name, sum(c.credits) FROM student s JOIN enrollment_b e ON e.student_id=s.id JOIN course c ON c.id=e.course_id GROUP BY s.id -> [('kim', 9)]
  ERROR CREATE UNIQUE INDEX enrollment_b_pair ON enrollment_b(student_id, course_id) -> IntegrityError: UNIQUE constraint failed: enrollment_b.student_id, enrollment_b.course_id
```

- 같은 쌍 `(1, 10)`이 두 번 들어갔고 kim의 학점 합이 6이 아니라 9가 됐다. 뒤늦게 유일 인덱스를 걸려 해도 이미 있는 중복 때문에 실패한다.
- 대리 키를 쓰더라도 쌍에는 `UNIQUE (student_id, course_id)`를 건다. 대리 키와 자연 키를 고르는 기준은 [28번](../28-key-strategy-surrogate-natural-public-id/2-summary.md)에 있다.

### 실험: 외래 키만으로는 1:1이 아니다

"회원마다 프로필이 하나"를 세 가지로 선언했다.

```sql
CREATE TABLE profile_fk     (id INTEGER PRIMARY KEY, member_id INT NOT NULL REFERENCES member(id), bio TEXT);
CREATE TABLE profile_unique (id INTEGER PRIMARY KEY, member_id INT NOT NULL UNIQUE REFERENCES member(id), bio TEXT);
CREATE TABLE profile_shared (member_id INTEGER PRIMARY KEY REFERENCES member(id), bio TEXT);
```

```text
(실험, 같은 환경, 2026-12-31)
  ok    INSERT INTO profile_fk(member_id,bio) VALUES (1,'first')
  ok    INSERT INTO profile_fk(member_id,bio) VALUES (1,'second')
  ok    INSERT INTO profile_unique(member_id,bio) VALUES (1,'first')
  ERROR INSERT INTO profile_unique(member_id,bio) VALUES (1,'second') -> IntegrityError: UNIQUE constraint failed: profile_unique.member_id
  ok    INSERT INTO profile_shared VALUES (1,'first')
  ERROR INSERT INTO profile_shared VALUES (1,'second') -> IntegrityError: UNIQUE constraint failed: profile_shared.member_id
  ok    SELECT (SELECT count(*) FROM profile_fk), (SELECT count(*) FROM profile_unique), (SELECT count(*) FROM profile_shared) -> [(2, 1, 1)]
  ok    SELECT m.id FROM member m LEFT JOIN profile_shared p ON p.member_id=m.id WHERE p.member_id IS NULL -> [(2,)]
```

- 외래 키는 "가리키는 회원이 있다"만 말한다. 같은 회원을 가리키는 행이 몇 개인지는 말하지 않는다. 외래 키만 있는 테이블은 1:n이다.
- 1:1의 "많아야 하나"는 외래 키 열의 유일 제약이 만든다. 따로 `UNIQUE`를 걸거나, 외래 키 열을 그대로 기본 키로 쓴다(*공유 기본 키*).
- 마지막 줄을 보면 세 선언 모두 프로필이 없는 회원(2번)을 막지 못한다. "회원마다 프로필이 꼭 하나"의 "꼭"은 5절의 문제다.

### 5. 최소 카디널리티 — 선언으로 되는 것과 안 되는 것

```text
  emp ──n─────1── dept

  "사원은 부서에 꼭 속한다"       사원 쪽 최소 1  -> emp.dept_id NOT NULL          (열 제약으로 된다)
  "부서가 없는 사원도 있다"       사원 쪽 최소 0  -> emp.dept_id NULL 허용
  "부서에는 사원이 한 명 이상"    부서 쪽 최소 1  -> 열 제약으로 적을 자리가 없다
```

- 외래 키를 든 쪽의 최소는 그 열의 `NOT NULL`로 정해진다. 실험에서 NULL을 허용한 열에는 부서 없는 사원이 들어갔고, `NOT NULL` 열에는 `NOT NULL constraint failed`가, 없는 부서 9번에는 `FOREIGN KEY constraint failed`가 났다. PostgreSQL 문서도 참조하는 행이 제약을 피해 가지 못하게 하려면 열을 `NOT NULL`로 선언하라고 적는다(PostgreSQL 19 5.5.5).
- 외래 키가 가리키는 쪽의 최소는 다르다. "이 부서를 가리키는 사원 행이 하나 이상 있다"는 다른 테이블의 행 수에 대한 규칙이다. `CHECK`는 그 행만 보고(02번), 외래 키는 "가리킨 것이 있다"만 본다. 같은 실험에서 사원이 없는 부서 `ops`가 그대로 남았다.
- 그래서 이 꼴에서는 가리키는 쪽의 최소 1을 절차로 지킨다. 부모와 첫 자식을 한 트랜잭션에서 넣고, 어긴 행을 찾는 조회를 따로 둔다(적용 4절).
- 열을 더하면 선언으로 지키는 길도 있다. 부모가 자기 자식 하나를 `NOT NULL` 외래 키로 되가리키게 하는 것이다. 실험(같은 환경)에서 `dept(id, head_id NOT NULL)`의 `(id, head_id)`가 `emp(dept_id, id)`를 가리키게 하고 그 검사를 커밋까지 미뤘다. 부서와 부서장을 함께 넣은 트랜잭션은 커밋됐다. 부서만 넣은 커밋과 하나뿐인 사원의 삭제는 `FOREIGN KEY constraint failed`로 실패했다. 그 대신 두 테이블이 서로를 가리키게 되어 바로 아래의 문제가 따라온다.
- 양쪽이 서로를 꼭 가리켜야 하는 꼴(팀에는 주장이 꼭 있고, 선수는 팀에 꼭 속한다)은 문장마다 검사하면 한 행씩 넣어서는 첫 행을 넣을 수 없다. 어느 쪽을 먼저 넣어도 상대가 아직 없다. 이때는 검사를 커밋까지 미룬다.
  - PostgreSQL은 `DEFERRABLE`인 제약의 검사를 트랜잭션 끝으로 미룰 수 있다. 이 절을 받는 것은 `UNIQUE` · `PRIMARY KEY` · `EXCLUDE` · `REFERENCES`뿐이고 `NOT NULL`과 `CHECK`는 미룰 수 없다(PostgreSQL 19 CREATE TABLE "DEFERRABLE"). 문법과 `NO ACTION` · `RESTRICT`의 차이는 [sql/44](../../../languages/sql/syntax/44-foreign-key-referential-actions/2-summary.md), MySQL InnoDB가 미루지 못한다는 것은 [02번](../02-keys-and-constraints/2-summary.md)에 있다.

### 실험: 서로를 꼭 가리키는 두 테이블

`team(id, lead_id NOT NULL → player)`와 `player(id, team_id NOT NULL → team)`를 만들고, 한 트랜잭션에서 팀과 선수를 차례로 넣었다. 위는 기본(즉시 검사), 아래는 두 외래 키에 `DEFERRABLE INITIALLY DEFERRED`를 붙인 것이다.

```text
(실험, 같은 환경, 2026-12-31)
 mode: immediate (default)
  ok    BEGIN
  ERROR INSERT INTO team VALUES (1, 100) -> IntegrityError: FOREIGN KEY constraint failed
  ERROR INSERT INTO player VALUES (100, 1) -> IntegrityError: FOREIGN KEY constraint failed
  ok    COMMIT
  ok    SELECT (SELECT count(*) FROM team), (SELECT count(*) FROM player) -> [(0, 0)]
 mode: DEFERRABLE INITIALLY DEFERRED
  ok    BEGIN
  ok    INSERT INTO team VALUES (1, 100)
  ok    INSERT INTO player VALUES (100, 1)
  ok    COMMIT
  ok    SELECT (SELECT count(*) FROM team), (SELECT count(*) FROM player) -> [(1, 1)]
  ok    BEGIN
  ok    INSERT INTO team VALUES (2, 200)
  ERROR COMMIT -> IntegrityError: FOREIGN KEY constraint failed
  ok    SELECT count(*) FROM team -> [(1,)]
```

- 즉시 검사에서는 두 `INSERT`가 모두 실패했다. 미룬 검사에서는 문장마다는 통과하고, 커밋할 때 두 행이 서로를 채우고 있으면 받아들여졌다.
- 짝 없이 팀만 넣고 커밋하자 커밋이 실패했다. 미루는 것은 검사의 때이지 검사 자체가 아니다. SQLite 문서도 미룬 외래 키의 위반은 곧바로 보고되지 않고 트랜잭션을 커밋하려 할 때 확인된다고 적는다("Foreign Key Support" 4.2절).
- 다른 길도 있다. 한쪽 열의 `NOT NULL`을 풀어 "주장이 아직 없는 팀"을 잠깐 허용하면 미룰 필요가 없다. 그 대신 최소 1이라는 규칙을 스키마가 지키지 못한다.

### 6. 약한 개체와 식별 관계

```text
  orders(id)  ══════╗                 order_line
                    ║ 식별 관계        ┌──────────┬─────────┬─────┬─────┐
                    ╚═══════════════▶ │ order_id │ line_no │ sku │ qty │   PK = (order_id, line_no)
                                      └──────────┴─────────┴─────┴─────┘
   line_no만으로는 어느 주문의 몇째 줄인지 모른다 -> 주인의 키를 빌려 와야 구별된다
```

- *약한 개체 집합(weak entity set)*: 자기 속성만으로는 구별되지 않고, 다른 개체(*식별 개체* 또는 주인)에 기대어 존재하고 구별되는 개체 집합. 주인의 키에 자기 안에서의 *구별자(discriminator)*를 더해 식별한다(Silberschatz 6장 "Weak Entity Sets").
- Chen도 같은 것을 적었다. 부양가족은 이름과 "어느 사원의 부양가족인가"로 식별되고, 이렇게 관계로 식별되는 개체의 테이블을 *weak entity relation*이라 불렀다(2.3.2절). 사원이 회사를 떠나면 그 부양가족은 더는 관심사가 아닐 수 있다는 것이 존재 의존의 예다(3.1절 (5)).
- 옮기는 규칙: 주인의 키를 열로 넣고 `(주인의 키, 구별자)`를 기본 키로 한다. 주인과 잇는 관계는 이미 그 열에 들어 있으므로 따로 테이블을 만들지 않는다("Redundancy of Schemas (Cont.)").
- 주인이 지워지면 약한 개체도 지워져야 한다. PostgreSQL 문서는 참조하는 테이블이 참조되는 것의 부품이고 따로 존재할 수 없으면 `CASCADE`가 알맞을 수 있고, 둘이 독립된 것이면 `RESTRICT`나 `NO ACTION`이 더 알맞다고 적는다. 주문 항목은 주문의 일부라 주문과 함께 지우고, 상품과 주문은 다른 것이라 상품 삭제가 주문 항목을 지우게 두면 문제가 될 수 있다는 예를 든다(PostgreSQL 19 5.5.5).
- 실험(같은 환경): `order_line`에 `(1,1)` · `(1,2)` · `(2,1)`을 넣었다. `(1,2)`를 한 번 더 넣자 `UNIQUE constraint failed: order_line.order_id, order_line.line_no`, 없는 주문 3번의 줄은 `FOREIGN KEY constraint failed`였다. `ON DELETE CASCADE`를 건 채 주문 1번을 지우자 줄은 `(2, 1, 'A')` 하나만 남았다.
- 약한 개체에 대리 키를 따로 줄 수도 있다. 그러면 다른 테이블이 열 하나로 가리킬 수 있다. 그 대신 "한 주문 안에서 줄 번호는 겹치지 않는다"를 `UNIQUE (order_id, line_no)`로 따로 걸어야 한다.

### 7. 셋 이상이 한 번에 묶이는 관계

"공급자 S가 부품 P를 프로젝트 J에 댄다"는 세 개체가 한 번에 묶여야 뜻이 서는 사실이다. Chen의 그림에도 공급자 · 프로젝트 · 부품의 세 개체 집합 위에 정의된 관계 집합이 있다(3.1절 (1)).

- 옮기는 규칙은 n:m과 같다. 관계 테이블 하나에 세 개체의 키를 모두 넣는다.
- 삼항 관계를 이항 관계 둘이나 셋으로 바꿀 수 있는가. Silberschatz 6장은 겉보기에만 삼항인 것은 이항으로 바꾸는 편이 낫다고 적는다. 아이와 아버지 · 어머니를 한 관계로 묶는 것보다 "아버지" · "어머니" 두 관계로 두면 한쪽만 아는 경우를 적을 수 있다. 그러나 본래 삼항인 관계도 있다("Binary Vs. Non-Binary Relationships").
- 본래 삼항인 관계를 이항으로 바꾸려면 관계 하나하나를 개체로 세운다. 새 개체 집합 E를 만들고 E와 세 개체 집합을 각각 잇는다("Converting Non-Binary Relationships to Binary Form"). 테이블로 보면 E가 곧 세 외래 키를 가진 그 테이블이다.

### 실험: 삼항 관계를 이항 테이블 셋으로 쪼개면

`supply(supplier, part, project)`에 세 행 `('S1','bolt','P1')` · `('S1','nut','P2')` · `('S2','bolt','P2')`를 넣고, 두 열씩 뽑아 테이블 셋(`sup_part` · `part_proj` · `sup_proj`)을 만든 뒤 다시 조인했다.

```text
(실험, 같은 환경, 2026-12-31)
  ok    SELECT count(*) FROM supply -> [(3,)]
  ok    SELECT a.supplier, a.part, b.project FROM sup_part a JOIN part_proj b ON b.part=a.part JOIN sup_proj c ON c.supplier=a.supplier AND c.project=b.project ORDER BY 1,2,3 -> [('S1', 'bolt', 'P1'), ('S1', 'bolt', 'P2'), ('S1', 'nut', 'P2'), ('S2', 'bolt', 'P2')]
  ok    SELECT a.supplier, a.part, b.project FROM sup_part a JOIN part_proj b ON b.part=a.part JOIN sup_proj c ON c.supplier=a.supplier AND c.project=b.project EXCEPT SELECT * FROM supply -> [('S1', 'bolt', 'P2')]
```

- 세 행이 네 행이 됐다. `('S1','bolt','P2')`는 원래 없던 사실이다. S1은 bolt를 대고, bolt는 P2에 쓰이고, S1은 P2에 무엇인가를 댄다. 이 셋이 각각 참이어도 "S1이 bolt를 P2에 댄다"는 참이 아니다.
- 쪼갠 뒤 다시 합쳐 원래가 되지 않는 분해는 정보를 잃은 분해다. 무손실 분해의 조건은 [03번](../03-normalization/2-summary.md)이 다룬다.

## 쓰이는 자료구조·알고리즘

- **관계 = 곱집합의 부분집합**: 관계 집합은 개체 집합들의 곱집합에서 고른 묶음의 집합이다. 1:n은 "여럿" 쪽에서 "하나" 쪽으로 가는 함수(값이 없을 수 있으면 부분 함수)이고, 1:1은 거꾸로도 함수인 것이다. 함수는 정의역의 원소마다 값이 하나이므로 정의역 쪽 테이블의 열 하나로 담긴다. [math/03-sets-relations-orders](../../math/03-sets-relations-orders/2-summary.md)
- **연결 테이블 = 이분 그래프의 간선 목록**: 학생 집합과 과목 집합 사이의 간선 하나가 행 하나다. 복합 기본 키가 같은 간선의 중복을 막는다. [data-structure/08-graph](../../data-structure/08-graph/2-summary.md)
- **복합 키의 유일 B-tree**: 연결 테이블과 약한 개체의 복합 기본 키는 유일 인덱스로 지켜진다([02번](../02-keys-and-constraints/2-summary.md)). 이 인덱스는 앞 열부터 쓰이므로 뒤 열로 찾는 방향에는 인덱스를 따로 둔다([09-index-design](../09-index-design/2-summary.md)).

## 적용 — 풀어나가는 법

### 1. 요구 문장에서 모델로 — 네 걸음

Chen은 설계를 네 걸음으로 적었다. (1) 개체 집합과 관계 집합을 찾는다. (2) 관계마다 1:n인지 같은 뜻의 정보를 찾는다. (3) 값의 집합과 속성을 정한다. (4) 데이터를 개체 · 관계 릴레이션으로 짜고 기본 키를 정한다(3.2절). 도서관의 요구로 따라가 본다.

```text
  요구                                       읽어 낸 것
  ─────────────────────────────────────────  ──────────────────────────────────────────
  도서에는 실물이 여러 권 있다                 book 1 ── n copy · 실물은 도서 없이는 없다 -> 약한 개체
  도서는 저자가 여럿, 저자도 도서가 여럿        book n ── m author · 저자 순서는 관계의 속성
  도서에 분류 태그를 여러 개 붙인다            tag = 다중값 속성
  회원은 회원증을 하나 받을 수 있다            member 1 ── 0..1 card
  회원이 실물을 빌린다. 같은 실물을 또 빌린다   member ── copy, 그런데 같은 쌍이 되풀이된다
```

- 마지막 줄이 걸린다. 관계 집합은 집합이라 `(회원, 실물)` 쌍을 한 번만 담는다. 같은 쌍이 여러 번 일어나고 그때마다 날짜가 다르면, 그것은 두 개체 사이의 관계가 아니라 "대출"이라는 개체다. 자기 키를 주고 회원과 실물을 각각 1:n으로 잇는다.

```sql
CREATE TABLE member      (id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE);
CREATE TABLE member_card (member_id INTEGER PRIMARY KEY REFERENCES member(id),        -- 1:1, 공유 기본 키
                          issued_on TEXT NOT NULL);
CREATE TABLE book        (id INTEGER PRIMARY KEY, isbn TEXT NOT NULL UNIQUE, title TEXT NOT NULL);
CREATE TABLE book_tag    (book_id INT NOT NULL REFERENCES book(id) ON DELETE CASCADE,  -- 다중값 속성
                          tag TEXT NOT NULL, PRIMARY KEY (book_id, tag));
CREATE TABLE author      (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE book_author (book_id INT NOT NULL REFERENCES book(id),                    -- n:m + 관계의 속성
                          author_id INT NOT NULL REFERENCES author(id),
                          position INT NOT NULL, PRIMARY KEY (book_id, author_id));
CREATE TABLE book_copy   (book_id INT NOT NULL REFERENCES book(id) ON DELETE CASCADE,  -- 약한 개체
                          copy_no INT NOT NULL, PRIMARY KEY (book_id, copy_no));
CREATE TABLE loan        (id INTEGER PRIMARY KEY,                                      -- 관계가 아니라 개체
                          member_id INT NOT NULL REFERENCES member(id),
                          book_id INT NOT NULL, copy_no INT NOT NULL,
                          loaned_on TEXT NOT NULL, returned_on TEXT,
                          FOREIGN KEY (book_id, copy_no) REFERENCES book_copy(book_id, copy_no));
CREATE INDEX loan_member ON loan(member_id);
CREATE INDEX loan_copy   ON loan(book_id, copy_no);
```

- 이 DDL은 실험 환경에서 그대로 돌렸다. 같은 회원이 같은 실물을 두 번 빌린 행이 둘 다 들어갔고, 없는 실물 `(1, 3)`의 대출은 `FOREIGN KEY constraint failed`였다.
- 약한 개체를 가리키는 외래 키는 복합 외래 키가 된다(`loan`의 `(book_id, copy_no)`). 이것이 번거로우면 `book_copy`에 대리 키를 준다(6절의 맞바꿈).
- 타입은 SQLite의 것이다. PostgreSQL · MySQL의 타입과 식별 열 문법은 [02번](../02-keys-and-constraints/2-summary.md)의 DDL을 따른다.

### 2. 개체인가 속성인가 관계인가

- **속성이냐 개체냐**: 그것에 대해 더 적을 것이 있거나 여러 개가 붙으면 개체다. 전화번호를 개체로 올리면 번호에 대한 정보를 더 적을 수 있고 번호 여러 개도 담긴다(Silberschatz 6장 "Entities vs. Attributes").
- **관계냐 개체냐**: 개체들 사이에 일어나는 행위는 관계로 그리는 것이 한 가지 기준이다("Entities vs. Relationship sets"). 다만 같은 쌍이 되풀이되거나(위의 대출), 다른 것이 그 관계를 가리켜야 하면 개체로 올린다. 51번도 연결 테이블에 속성이 붙기 시작하면 엔티티로 올린다고 적는다.
- **관계의 속성을 어디에 두나**: 수강 신청일을 학생에 두면 학생이 과목을 둘 들을 때 둘 자리가 없다. 관계가 n:m이면 관계의 속성은 연결 테이블에만 둘 수 있다. 1:n이면 "여럿" 쪽 테이블에 외래 키와 함께 둔다.
- **중복 속성을 그리지 않는다**: 학생 개체에 학과 이름 속성을 그리고 학생과 학과의 관계도 그리면 같은 사실을 두 번 그린 것이다. 그림에서는 속성을 뺀다. 테이블로 옮기면 그 열이 외래 키로 다시 생긴다("Redundant Attributes").

### 3. 그림을 글로 남긴다

그림은 요구가 바뀔 때마다 고쳐야 하므로 저장소에 글로 두는 편이 낫다. Mermaid의 `erDiagram`은 한 줄에 관계 하나를 적는다.

```text
erDiagram
    MEMBER ||--o| MEMBER_CARD : holds
    MEMBER ||--o{ LOAN : makes
    BOOK ||--o{ BOOK_COPY : has
    BOOK_COPY ||--o{ LOAN : "is lent in"
    BOOK }o..|{ AUTHOR : "written by"
```

- 읽는 법은 3절의 표다. 첫 줄은 "회원 하나에 회원증이 없거나 하나, 회원증 하나에 회원이 꼭 하나"다. 이 블록은 그려 보지 않았다. 문법은 Mermaid 문서의 예와 표를 따랐다.
- 마지막 줄의 `|{`는 "도서에는 저자가 하나 이상"이라는 뜻인데, 5절에서 본 대로 이 최소 1은 위 DDL이 지키지 못한다. 그림에 적힌 규칙 가운데 스키마가 지키지 않는 것을 따로 적어 둔다.

### 4. 있는 스키마에서 관계를 거꾸로 읽는다 · 진단

```sql
-- 연결 테이블에 같은 쌍이 두 번 들었나 (유일 제약을 걸기 전에)
SELECT student_id, course_id, count(*) FROM enrollment_b
GROUP BY student_id, course_id HAVING count(*) > 1;
-- 자식이 하나도 없는 부모 (최소 1을 어긴 행)
SELECT o.id FROM orders o LEFT JOIN order_line l ON l.order_id = o.id WHERE l.order_id IS NULL;
-- SQLite: 이 연결에서 외래 키가 켜져 있나, 이 테이블의 외래 키는 무엇인가
PRAGMA foreign_keys;
SELECT "table", "from", "to" FROM pragma_foreign_key_list('loan');
```

- 실험 환경에서 첫 조회는 `(1, 10, 2)`를, 둘째는 줄이 없는 주문 `2`를, 넷째는 `('book_copy', 'book_id', 'book_id')` · `('book_copy', 'copy_no', 'copy_no')` · `('member', 'member_id', 'id')`를 돌려줬다.
- 거꾸로 읽는 규칙은 4절의 표를 뒤집은 것이다. 외래 키 열에 유일 제약이 없으면 1:n, 있으면 1:1, 외래 키 둘이 기본 키를 이루면 n:m, 외래 키가 기본 키의 일부이면 약한 개체이거나 다중값 속성이다(위의 `book_copy`와 `book_tag`). 외래 키 열이 NULL을 받으면 그쪽 참여는 부분이다.
- SQLite는 외래 키 검사가 기본으로 꺼져 있고 연결마다 `PRAGMA foreign_keys = ON`으로 켜야 한다("Foreign Key Support" 2절). 끈 연결에서는 없는 부모 999번을 가리키는 행이 그대로 들어갔다(실험). 이 글의 다른 실험은 모두 켠 연결에서 돌렸다.
- PostgreSQL · MySQL에서 제약과 인덱스를 보는 명령은 [02번](../02-keys-and-constraints/2-summary.md)의 진단 절에 있다.

## 장애 시나리오와 대처

### 1. 다대다였는데 열 하나로 시작했다

- **현상**: "담당자는 한 명"으로 만든 `ticket.assignee_id`에 담당자를 둘 두고 싶다는 요구가 온다. 누군가 `assignee_id2`를 더하거나 쉼표 목록 열로 바꾼다.
- **보이는 형태**: 에러 없음. "이 사람이 맡은 티켓" 조회가 `OR`나 `LIKE '%,7,%'`로 덮인다. 앞이 `%`인 `LIKE`는 일반 B-tree 인덱스를 타지 못한다(03번). 쉼표 목록에는 외래 키를 걸 수 없어 없는 사람의 번호가 남는다.
- **원인**: 관계의 최대 카디널리티가 1:n에서 n:m으로 바뀌었는데 테이블의 꼴은 1:n(외래 키 열)에 머물렀다. n:m 관계의 키는 양쪽 키의 묶음이라 어느 한쪽 테이블에 들어가지 못한다.
- **대처**: 연결 테이블을 만들고 기존 열의 값을 옮긴다. 옮기는 차례(새 테이블 → 이중 쓰기 → 읽기 전환 → 옛 열 삭제)는 [26-schema-migration](../26-schema-migration/2-summary.md)을 따른다. 쉼표 목록 열 자체의 문제는 [03번](../03-normalization/2-summary.md)의 1NF 위반 시나리오에 있다.

### 2. 연결 테이블에 같은 쌍이 두 번 — 합계가 부푼다

- **현상**: 수강 학점, 장바구니 금액, 권한 수 같은 집계가 실제보다 크다. 더블 클릭이나 재시도 뒤에 생긴다.
- **보이는 형태**: 에러 없음. 실험에서 `(1,10)`이 두 번 든 연결 테이블로 학점을 더하자 6이 아니라 9가 나왔다. 뒤늦게 `CREATE UNIQUE INDEX`를 하면 `UNIQUE constraint failed`로 실패한다.
- **원인**: 연결 테이블의 기본 키를 대리 키 하나로만 두고 쌍에는 제약이 없다. 관계 집합이 집합이라는 성질을 스키마가 지키지 않는다.
- **대처**: 중복을 찾아(적용 4절의 조회) 하나만 남기고 지운 뒤 `UNIQUE (a_id, b_id)`를 건다. 실험에서 가장 작은 `id`만 남기고 지운 뒤에는 인덱스가 만들어졌고 합이 6으로 돌아왔다. 앱은 유일 위반을 "이미 신청됨"으로 받는다(02번).

### 3. 1:1이라 믿은 테이블에 행이 둘

- **현상**: 회원 상세 화면이 가끔 오류를 내거나, 새로 고칠 때마다 다른 프로필이 보인다.
- **보이는 형태**: 한 행을 기대한 조회가 두 행을 받는다. `LIMIT 1`을 붙여 둔 코드라면 에러 없이 둘 가운데 아무 행이나 나온다(01번 — 순서 없는 집합).
- **원인**: 프로필 테이블에 외래 키만 있고 그 열에 유일 제약이 없다. 스키마가 말하는 것은 1:n이다. "없으면 만든다"를 두 요청이 동시에 하면 둘 다 만든다(02번의 틈).
- **대처**: 외래 키 열에 `UNIQUE`를 걸거나 공유 기본 키로 바꾼다. 기존 중복은 먼저 합친다.

### 4. 줄이 없는 주문 — 최소 1이 어디에도 없다

- **현상**: 금액이 0인 주문, 참가자가 없는 대화방, 저자가 없는 도서가 쌓인다. 목록에서 내부 조인을 쓰는 화면에는 안 보이고 건수 집계에는 잡혀 두 화면의 수가 다르다.
- **보이는 형태**: 에러 없음. `LEFT JOIN … WHERE 자식.키 IS NULL`로 찾으면 나온다(실험: 줄이 없는 주문 `2`).
- **원인**: "부모에는 자식이 하나 이상"은 자식이 든 외래 키로도 `CHECK`로도 적히지 않는다. 앱이 부모를 넣고 자식을 넣기 전에 실패했거나, 마지막 자식을 지울 때 부모를 그대로 뒀다.
- **대처**: 부모와 첫 자식을 한 트랜잭션에서 넣는다([24-transaction-boundaries-in-app-code](../24-transaction-boundaries-in-app-code/2-summary.md)). 마지막 자식을 지우는 길에서 부모를 어떻게 할지 정한다. 어긴 행을 찾는 조회를 주기로 돌려 경보로 잇는다.

### 5. 삼항 관계를 이항 테이블로 쪼갠 뒤 없는 사실이 조회된다

- **현상**: "이 공급자가 이 프로젝트에 대는 부품" 화면에 실제로는 대지 않는 부품이 나온다.
- **보이는 형태**: 에러 없음. 실험에서 세 행을 두 열씩의 테이블 셋으로 나눠 다시 조인하자 네 행이 나왔고, 남는 한 행 `('S1','bolt','P2')`는 원래 없었다.
- **원인**: 세 개체가 한 번에 묶여야 뜻이 서는 사실을 둘씩의 사실로 나눴다. 둘씩의 사실이 모두 참이어도 셋을 묶은 사실은 참이 아닐 수 있다.
- **대처**: 세 외래 키를 가진 테이블 하나로 되돌린다. 원래 행이 남아 있지 않으면 쪼갠 테이블에서 되살릴 수 없으므로, 나누기 전에 "나눠서 다시 합치면 원래와 같은가"를 실제 데이터로 확인한다(`EXCEPT`로 양쪽을 뺀다).

## 핵심 문장

- 테이블을 그리기 전에 관계마다 두 가지를 묻는다. 한쪽 하나에 반대쪽이 많아야 몇 개인가, 적어도 몇 개여야 하는가.
- 관계 집합의 키가 관계의 자리를 정한다. 1:n은 "여럿" 쪽 테이블의 외래 키 열, n:m은 두 키를 묶어 기본 키로 삼는 연결 테이블, 1:1은 유일 제약이 붙은 외래 키다.
- 외래 키는 "가리킨 것이 있다"만 지킨다. "많아야 하나"는 유일 제약이, 외래 키를 든 쪽의 "적어도 하나"는 `NOT NULL`이 지키고, 외래 키가 가리키는 쪽의 "적어도 하나"는 이 제약들로 적히지 않는다.
- 약한 개체는 주인의 키를 빌려 복합 키로 식별하고 주인과 함께 지운다.
- 같은 쌍이 되풀이되거나 속성이 늘어나는 관계는 개체로 올린다. 셋이 한 번에 묶이는 사실은 둘씩으로 나누지 않는다.

## 관련 주제·근거

- 선행
  - [01-relational-model-and-algebra](../01-relational-model-and-algebra/2-summary.md) — 릴레이션 · 튜플 · 집합
  - [02-keys-and-constraints](../02-keys-and-constraints/2-summary.md) — 후보 키 · 외래 키 · `UNIQUE` · `NOT NULL` · `CHECK`가 막는 것
- 후속
  - [03-normalization](../03-normalization/2-summary.md) — 옮긴 테이블을 함수 종속으로 검사하기, 무손실 분해
  - [28-key-strategy-surrogate-natural-public-id](../28-key-strategy-surrogate-natural-public-id/2-summary.md) — 대리 키와 자연 키
  - [51-object-relational-structural-mapping](../51-object-relational-structural-mapping/2-summary.md) — 같은 규칙을 객체에서 테이블로, 상속 매핑 3종
- 연결
  - [04-sql-joins-and-aggregation](../04-sql-joins-and-aggregation/2-summary.md) — 조인 팬아웃과 합계
  - [36-data-models-document-graph](../36-data-models-document-graph/2-summary.md) — 다대다가 문서 모델에서 어려운 까닭
  - [26-schema-migration](../26-schema-migration/2-summary.md) — 관계의 꼴을 바꾸는 이관
  - [sql/44 FK와 참조 동작](../../../languages/sql/syntax/44-foreign-key-referential-actions/2-summary.md) — `ON DELETE` · 미룬 검사의 문법
  - [math/03-sets-relations-orders](../../math/03-sets-relations-orders/2-summary.md) · [data-structure/08-graph](../../data-structure/08-graph/2-summary.md)
- 논문 · 교재(모두 2026-12-31에 열어 확인)
  - Peter Pin-Shan Chen, "The Entity-Relationship Model — Toward a Unified View of Data", ACM Transactions on Database Systems 1권 1호(1976년 3월). MIT 슬론 경영대 작업 논문(CISR No. 30, 1977년 3월)으로 다시 찍은 판의 스캔을 읽었다 — 2.1절(네 층), 2.2절(개체 · 관계의 정의와 각주), 2.3.2절(weak entity relation), 3.1절((1) 세 개체 집합 위의 관계 · (4) 1:n · m:n · 1:1 · (5) 존재 의존), 3.2절(설계의 네 걸음) <https://archive.org/details/entityrelationshx00chen>
  - Silberschatz · Korth · Sudarshan 『Database System Concepts』 7판 6장 "Database Design Using the E-R Model" 슬라이드 — 설계 단계, 개체 · 관계 · 속성, 대응 카디널리티와 참여, 관계 집합의 기본 키, 약한 개체, 릴레이션 스키마로 줄이기, 특수화, 이항과 비이항 <https://www.db-book.com/slides-dir/PDF-dir/ch6.pdf>
  - ACM · IEEE-CS · AAAI 『CS2023』 Data Management 지식 영역 — DM-Modeling "Conceptual models", DM-Relational "Mapping conceptual schema to a relational schema"와 학습 성과 "1:1, 1:n, and n:m" <https://csed.acm.org/wp-content/uploads/2023/09/DM-Version-Gamma.pdf>
- 제품 문서(2026-12-31에 열어 확인)
  - PostgreSQL 19 5.5.5 Foreign Keys — 다대다의 `order_items` 예, `CASCADE`와 `RESTRICT`를 고르는 기준, 참조 열 `NOT NULL`, 참조하는 열에 인덱스를 자동으로 만들지 않음 <https://www.postgresql.org/docs/19/ddl-constraints.html>
  - PostgreSQL 19 CREATE TABLE — `DEFERRABLE` · `INITIALLY DEFERRED`, 미룰 수 있는 제약의 종류 <https://www.postgresql.org/docs/19/sql-createtable.html>
  - SQLite "Foreign Key Support" — 2절(기본으로 꺼짐, `PRAGMA foreign_keys`), 4.2절(즉시 · 미룬 외래 키) <https://www.sqlite.org/foreignkeys.html>
  - Mermaid "Entity Relationship Diagrams" — 까마귀발 표기의 글자와 뜻, 식별 · 비식별 관계 (저장소 `mermaid-js/mermaid`의 `develop` 가지에서 원문을 읽었다) <https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/syntax/entityRelationshipDiagram.md>
- 실험(SQLite 3.45.1 · Python 3.12.3의 `sqlite3` 모듈 · 메모리 DB · 연결마다 `PRAGMA foreign_keys = ON`, 2026-12-31. 출력 블록은 원출력에서 줄을 골라 실었다)
  - 다대다: 한쪽 외래 키 열과 복합 기본 키의 연결 테이블 · 대리 키만 둔 연결 테이블의 중복 쌍과 학점 합
  - 1:1: 외래 키만 · 외래 키 + `UNIQUE` · 공유 기본 키
  - 참여: NULL을 받는 외래 키와 `NOT NULL` 외래 키 · 자식 없는 부모 · 부모가 자식 하나를 되가리키는 미룬 외래 키
  - 약한 개체: 복합 기본 키와 `ON DELETE CASCADE`
  - 서로를 가리키는 두 `NOT NULL` 외래 키: 즉시 검사와 미룬 검사
  - 삼항 관계를 이항 테이블 셋으로 나눠 다시 조인
  - 도서관 DDL 전체와 진단 조회 · 외래 키를 끈 연결
  - 돌리지 않은 것: PostgreSQL · MySQL에서의 같은 실험(제품 문서의 설명만 적었다), Mermaid 블록의 그리기
