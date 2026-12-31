# database/59-conceptual-modeling-and-er-to-schema — 질문

## 질문

1. (왜) 관계를 "이 A와 이 B가 이어져 있다"는 행의 모음 `R(A의 키, B의 키)`로 보자. 사원과 부서(사원 하나에 부서 하나, 부서 하나에 사원 여럿)의 관계는 사원 테이블의 열 하나로 들어간다. 학생과 과목(양쪽 다 여럿)의 관계는 왜 어느 쪽 테이블에도 들어가지 못하고 따로 테이블이 되어야 하나? 두 경우에 `R`의 키가 무엇인지로 설명하라. 사원과 부서의 관계를 거꾸로 부서 테이블에 두려 하면 무슨 일이 생기나?
2. (예측) SQLite에서 외래 키 검사를 켜고 아래 테이블을 만들었다. `course`에는 10번과 20번(각 3학점), `student`에는 1번 kim과 2번 lee가 들어 있다.

   ```sql
   CREATE TABLE enrollment (
     student_id  INT NOT NULL REFERENCES student(id),
     course_id   INT NOT NULL REFERENCES course(id),
     enrolled_on TEXT NOT NULL,
     PRIMARY KEY (student_id, course_id));
   CREATE TABLE enrollment_b (
     id         INTEGER PRIMARY KEY,
     student_id INT NOT NULL REFERENCES student(id),
     course_id  INT NOT NULL REFERENCES course(id));

   -- (가) 차례로 실행한다
   INSERT INTO enrollment VALUES (1,10,'2026-03-02');
   INSERT INTO enrollment VALUES (1,20,'2026-03-02');
   INSERT INTO enrollment VALUES (2,10,'2026-03-03');
   INSERT INTO enrollment VALUES (1,10,'2026-03-09');
   INSERT INTO enrollment VALUES (3,10,'2026-03-09');
   -- (나)
   INSERT INTO enrollment_b(student_id, course_id) VALUES (1,10),(1,20),(1,10);
   ```

   (가)의 다섯 문장은 각각 성공하나 실패하나? 실패한다면 어느 제약 때문인가? (나) 뒤에 `enrollment_b`를 `course`와 조인해 kim의 학점을 더하면 얼마가 나오나? 이어서 `enrollment_b(student_id, course_id)`에 유일 인덱스를 만들려 하면 어떻게 되나?
3. (예측) "회원마다 프로필이 하나"를 세 가지로 선언했다. SQLite에서 외래 키 검사를 켰고 `member`에는 1번과 2번이 들어 있다.

   ```sql
   CREATE TABLE profile_a (id INTEGER PRIMARY KEY, member_id INT NOT NULL REFERENCES member(id), bio TEXT);
   CREATE TABLE profile_b (id INTEGER PRIMARY KEY, member_id INT NOT NULL UNIQUE REFERENCES member(id), bio TEXT);
   CREATE TABLE profile_c (member_id INTEGER PRIMARY KEY REFERENCES member(id), bio TEXT);
   ```

   세 테이블 각각에 회원 1번의 프로필을 두 번 넣으면 두 번째 `INSERT`는 어떻게 되나? 그 결과로 보면 외래 키는 무엇을 지키고 무엇을 지키지 않나? 세 선언 가운데 "프로필이 없는 회원"을 막는 것이 있나?
4. (경계) 사원과 부서를 아래처럼 옮겼다.

   ```sql
   CREATE TABLE dept (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
   CREATE TABLE emp  (id INTEGER PRIMARY KEY, dept_id INT REFERENCES dept(id));
   ```

   규칙 셋이 있다. (가) "사원은 부서에 꼭 속한다" (나) "부서가 없는 사원도 있다" (다) "부서에는 사원이 한 명 이상 있다". 이 가운데 열 제약으로 선언할 수 있는 것과 없는 것을 가르고, 선언할 수 있는 것은 위 DDL을 어떻게 두면 되는지 말하라. 선언할 수 없는 규칙은 왜 `CHECK`로도 `emp.dept_id`의 외래 키로도 적히지 않으며, 무엇으로 지키나?
5. (예측) 두 테이블이 서로를 `NOT NULL` 외래 키로 가리킨다. SQLite에서 외래 키 검사를 켜고 돌린다.

   ```sql
   CREATE TABLE team   (id INTEGER PRIMARY KEY, lead_id INT NOT NULL REFERENCES player(id));
   CREATE TABLE player (id INTEGER PRIMARY KEY, team_id INT NOT NULL REFERENCES team(id));

   BEGIN;
   INSERT INTO team VALUES (1, 100);
   INSERT INTO player VALUES (100, 1);
   COMMIT;
   ```

   이 트랜잭션 뒤 두 테이블의 행 수는 각각 몇인가? 두 외래 키에 `DEFERRABLE INITIALLY DEFERRED`를 붙여 테이블을 다시 만들고 같은 트랜잭션을 돌리면 어떻게 달라지나? 그 상태에서 아래를 돌리면 어느 문장에서 무슨 일이 생기나?

   ```sql
   BEGIN;
   INSERT INTO team VALUES (2, 200);
   COMMIT;
   ```

   검사를 미루지 않고 첫 행을 넣게 하는 다른 길은 무엇이고 그 대가는 무엇인가?
6. (왜) 주문의 줄을 아래처럼 만들었다.

   ```sql
   CREATE TABLE order_line (
     order_id INT NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
     line_no  INT NOT NULL,
     sku      TEXT NOT NULL,
     qty      INT NOT NULL,
     PRIMARY KEY (order_id, line_no));
   ```

   `line_no` 하나만으로는 왜 기본 키가 되지 못하나? 이런 개체 집합을 무엇이라 부르나? 주문과 주문 줄을 잇는 관계를 따로 테이블로 만들지 않는 까닭은 무엇인가? 주문을 지울 때는 `CASCADE`가 맞고, 상품을 지울 때 주문 줄이 함께 지워지게 두면 안 되는 기준은 무엇인가? `order_line`에 대리 키 `id`를 주면 무엇을 얻고 무엇을 따로 걸어야 하나?
7. (예측) "공급자가 부품을 프로젝트에 댄다"를 테이블 하나에 담았다가, 두 열씩 뽑은 테이블 셋으로 나눴다.

   ```sql
   CREATE TABLE supply (supplier TEXT, part TEXT, project TEXT,
                        PRIMARY KEY (supplier, part, project));
   INSERT INTO supply VALUES ('S1','bolt','P1'), ('S1','nut','P2'), ('S2','bolt','P2');

   CREATE TABLE sup_part  AS SELECT DISTINCT supplier, part    FROM supply;
   CREATE TABLE part_proj AS SELECT DISTINCT part, project     FROM supply;
   CREATE TABLE sup_proj  AS SELECT DISTINCT supplier, project FROM supply;

   SELECT a.supplier, a.part, b.project
   FROM sup_part a
   JOIN part_proj b ON b.part = a.part
   JOIN sup_proj  c ON c.supplier = a.supplier AND c.project = b.project;
   ```

   마지막 조회는 몇 행을 돌려주나? `supply`의 세 행과 견주어 달라지는 것이 있으면 어느 행이 왜 그렇게 되는지 설명하라. 이 결과는 셋이 한 번에 묶이는 관계를 테이블로 옮기는 법에 대해 무엇을 말하나?
8. (경계) 아래는 Mermaid `erDiagram`의 한 줄이다. 까마귀발 표기에서 `|o`와 `o|`는 "없거나 하나", `||`는 "꼭 하나", `}o`와 `o{`는 "없거나 여럿", `}|`와 `|{`는 "하나 이상"이다.

   ```text
   DEPT |o..|{ EMP : employs
   ```

   이 줄을 "부서 하나에 사원이 …, 사원 하나에 부서가 …"의 꼴로 읽어라. 선의 어느 끝에 적힌 글자가 어느 개체의 수를 말하는지를 근거로 대라. 부서와 사원 가운데 참여가 전체인 쪽은 어디인가? 그리고 여기서 말하는 카디널리티는 "릴레이션의 카디널리티"나 옵티마이저의 카디널리티와 어떻게 다른 말인가?
9. (경계) 도서관의 요구는 이렇다. "회원이 실물(도서의 한 권)을 빌린다. 같은 회원이 같은 실물을 다른 날 또 빌릴 수 있다." 동료는 이것을 회원과 실물 사이의 다대다 관계로 보고 아래처럼 만들자고 한다. 실물은 `book_copy(book_id, copy_no)`이고 기본 키는 그 두 열의 묶음이다.

   ```sql
   CREATE TABLE loan (
     member_id INT NOT NULL REFERENCES member(id),
     book_id   INT NOT NULL,
     copy_no   INT NOT NULL,
     loaned_on TEXT NOT NULL,
     PRIMARY KEY (member_id, book_id, copy_no),
     FOREIGN KEY (book_id, copy_no) REFERENCES book_copy(book_id, copy_no));
   ```

   이 설계는 요구의 어느 부분을 담지 못하나? 관계 집합의 정의로 까닭을 설명하고 어떻게 고치는지 말하라. `loan`이 실물을 가리키는 외래 키가 열 둘짜리가 된 까닭은 무엇이고, 이것이 번거로우면 무엇과 맞바꿀 수 있나?
10. (연결) 그림 없이 스키마만 받았다.

    ```sql
    CREATE TABLE publisher   (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE author      (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE book        (id INTEGER PRIMARY KEY, title TEXT NOT NULL,
                              publisher_id INT REFERENCES publisher(id));
    CREATE TABLE book_author (book_id   INT NOT NULL REFERENCES book(id),
                              author_id INT NOT NULL REFERENCES author(id),
                              PRIMARY KEY (book_id, author_id));
    CREATE TABLE book_copy   (book_id INT NOT NULL REFERENCES book(id) ON DELETE CASCADE,
                              copy_no INT NOT NULL,
                              PRIMARY KEY (book_id, copy_no));
    CREATE TABLE book_cover  (book_id INTEGER PRIMARY KEY REFERENCES book(id),
                              image_url TEXT NOT NULL);
    ```

    `book`과 `publisher`, `book`과 `author`, `book`과 `book_copy`, `book`과 `book_cover` 사이의 관계가 각각 무엇인지(일대일 · 일대다 · 다대다 · 약한 개체) 읽어 내고, 그렇게 읽은 근거가 되는 제약을 대라. 도서가 출판사와의 관계에 참여하는 것은 전체인가 부분인가? 요구서에 "도서에는 저자가 한 명 이상"이라고 적혀 있다면 이 스키마가 그것을 지키나? 지키지 않는다면 어긴 도서를 찾는 조회를 써라.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
