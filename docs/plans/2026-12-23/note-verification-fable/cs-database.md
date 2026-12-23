# cs/database — 학습 글 검증 기록

- 무엇을: `cs/database/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다. 이 영역의 첫 다섯 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(PostgreSQL 17 · MySQL 8.4 공식 문서, PostgreSQL · Spring Framework 소스, Codd 1970 · Leis 2015 논문, CMU 15-445 강의 노트, Silberschatz 7판 슬라이드)를 직접 받아 글자 그대로 대조했다. MySQL 문서와 CMU 노트는 원 주소가 막혀(403 · 시간 초과) 웹 아카이브(web.archive.org)에 보관된 원문을 받았다. 이 PC 에서는 PostgreSQL · MySQL 실험을 다시 돌리지 못해 실험 기록은 읽어서 대조했고, 표준 SQL 로 정해지는 수치(윈도 프레임 · 순위 · 재귀 CTE 행 수 · 팬아웃 합 · `NOT IN`)만 SQLite 3.45.1 로 한 번 더 돌려 맞춰 보았다.
- 남긴 것: 받아 둔 원문과 스크립트(`chk.py`)는 저장소에 싣지 않았다. 절의 제목 · 질문의 번호와 수 · 파일 이름은 바꾸지 않았고 질문 글은 한 줄도 고치지 않았다.

## 묶음 01 (2026-12-23 · 기준 `a6b11ef7`)

### 01-relational-model-and-algebra

본 것: `2-summary.md` 288줄 · `1-question.md` 17줄 · `3-answer.md` 87줄(392줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:19 | 질문정답 | "…데이터 종속이라 불렀다. 그중 첫째가 순서 종속이다." → "…이라 불렀다. 순서 종속·인덱스 종속·접근 경로 종속 셋을 들었고(§1.2.1~1.2.3), 그중 첫째가 순서 종속이다." | 정답 1 은 "Codd는 순서 종속·인덱스 종속·접근 경로 종속을 들었다"고 답하는데 정리 글에는 순서 종속뿐이었다. Codd 1970 §1.2 "Data Dependencies in Present Systems" 의 소절 제목 "1.2.1. Ordering Dependence" · "1.2.2. Indexing Dependence" · "1.2.3. Access Path Dependence". | 고침 |
| 2-summary.md:160 | 이해 | "`synchronize_seqscans`(기본 켜짐)는 큰 테이블의 순차 스캔을 중간부터 시작해 한 바퀴 돌 수 있게 한다." → "…는 같은 큰 테이블을 동시에 읽는 순차 스캔들이 같은 블록을 비슷한 때에 읽어 I/O를 나눠 쓰게 한다. 그래서 스캔이 먼저 돌고 있는 스캔의 위치에 맞춰 테이블 중간부터 시작하고, 끝까지 읽으면 처음으로 돌아가 나머지를 읽을 수 있다." | 왜 중간부터 시작하는지가 빠져 있었다. PostgreSQL 17 19.13.1: "This allows sequential scans of large tables to synchronize with each other, so that concurrent scans read the same block at about the same time and hence share the I/O workload. When this is enabled, a scan might start in the middle of the table and then “wrap around” the end to cover all rows, so as to synchronize with the activity of scans already in progress." <https://www.postgresql.org/docs/17/runtime-config-compatible.html> | 고침 |
| 2-summary.md:53~59 | 구조 | 제안: 릴레이션의 성질 (4) 의 단서("단, Codd는 이어서 … 권한다")를 코드 상자 밖의 불릿으로 빼기 | 상자 안의 한 줄이 다른 줄의 두 배 길이라 표처럼 읽히지 않는다. 내용은 Codd §1.3 과 같다. | 제안 |

- 확인해서 맞은 것: Codd §1.3 의 다섯 성질("(2) The ordering of rows is immaterial. (3) All rows are distinct. (4) The ordering of columns is significant …") · CMU L1 의 절 번호(§2 Flat File Strawman · §4 Relational Model 의 data independence · §5 선언형/절차형 · §6 "exact same attributes" · Observation 의 "1 billion tuples … only 1 tuple") · "A relation is an unordered set … It is possible to have repeated / duplicated elements" · PostgreSQL 17 7.5 "unspecified order … must not be relied on" · SELECT 의 "SELECT ALL (the default)" · GROUP BY 의 출력 열 이름 · 9.25.5 Row Constructor Comparison(절 번호) · 집계 `min` 이 `tid` 를 받는다(9.21) · MySQL 8.4 10.2.1.19 "the server is free to return those rows in any order" · 17.6.2.1(보조 인덱스에 PK 열) · `UNION`/`UNION ALL` 건수(SQLite 로도 2 · 1).
- 실험 기록(PostgreSQL 17.11 · MySQL 8.4.10 의 ctid · 계획 출력)은 다시 돌리지 못했다 — 읽어서 설명과 맞는지만 보았다.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 02-keys-and-constraints

본 것: `2-summary.md` 273줄 · `1-question.md` 18줄 · `3-answer.md` 87줄(378줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:160 · 273 | 낡음 | (없음) → "이 표로 번역하는 것은 Spring Framework 5.x까지의 기본 동작이다. 6.0부터는 클래스패스 루트에 직접 둔 `sql-error-codes.xml`이 있을 때만 이 표를 쓰고, 없으면 `SQLExceptionSubclassTranslator`가 기본 번역기다(`JdbcAccessor.java`). 기본 번역기에서도 6.0.3부터는 SQLSTATE `23505`, 또는 SQLSTATE `23000`에 에러 번호 `1062`면 `DuplicateKeyException`이 되고(6.0.0~6.0.2는 유일 위반도 상위 타입인 `DataIntegrityViolationException`으로 냈다), 그 밖의 무결성 위반(SQLSTATE `23…`)은 `DataIntegrityViolationException`이 된다(`SQLStateSQLExceptionTranslator.java`)." 근거 목록에 두 소스 한 줄 더함 | 글은 `sql-error-codes.xml` 의 표가 지금도 기본 경로인 것처럼 읽혔다. `JdbcAccessor.java`(main · 6.0.x) Javadoc: "A SQLErrorCodeSQLExceptionTranslator used by default if a user-provided `sql-error-codes.xml` file has been found in the root of the classpath. Otherwise, SQLExceptionSubclassTranslator serves as the default translator as of 6.0." · 5.3.x 의 같은 파일은 DataSource 가 있으면 `new SQLErrorCodeSQLExceptionTranslator(dataSource)`. `SQLStateSQLExceptionTranslator.indicatesDuplicateKey`: `"23505".equals(sqlState) \|\| ("23000".equals(sqlState) && DUPLICATE_KEY_ERROR_CODES.contains(errorCode))` · 목록에 `1062, // MySQL/MariaDB` · 클래스 `"23"` 은 `DataIntegrityViolationException`. <https://github.com/spring-projects/spring-framework/tree/main/spring-jdbc/src/main/java/org/springframework/jdbc/support> | 고침 |
| 3-answer.md:86 | 낡음 | "…둘 다 `DataIntegrityViolationException`의 하위다." 뒤에 → "Spring Framework 6.0부터는 클래스패스 루트에 직접 둔 `sql-error-codes.xml`이 없으면 이 표 대신 `SQLExceptionSubclassTranslator`가 기본 번역기인데, 6.0.3부터는 여기서도 `23505`와 MySQL `1062`(SQLSTATE `23000`)가 `DuplicateKeyException`이 된다(6.0.0~6.0.2에서는 상위 타입인 `DataIntegrityViolationException`)." | 위와 같다. 6.0.3부터는 결과(어떤 예외가 되나)가 두 경로에서 같아 답의 요지는 그대로다. | 고침 |
| 2-summary.md:56 | 구조 | 제안: 표의 `FOREIGN KEY` 줄 "인덱스" 칸에 든 긴 괄호(DEFERRABLE UNIQUE · MySQL `restrict_fk_on_non_standard_key`)를 표 아래 불릿으로 빼기 | 한 칸에 문장 넷이 들어 표로 읽히지 않는다. 내용은 출처와 같다(PostgreSQL 17 5.5.5 "non-partial unique index" · CREATE TABLE "non-deferrable unique or primary key constraint" · MySQL 8.4 7.1.8 "when ON (the default), prevents the use of non-unique keys or partial keys as foreign keys"). | 제안 |
| 3-answer.md:87 | 질문정답 | 제안: 정답 9 의 "트랜잭션 안이면 PostgreSQL은 그 트랜잭션이 중단 상태가 되므로 롤백 후 다시 시작해야 한다"를 정리 글 「적용 2」에도 한 줄 두기 | 정답에만 있고 정리 글에 없다. 이 동작의 출처를 이번에 열어 보지 않아 정리 글에 더하지 않았다. | 제안 |

- 확인해서 맞은 것: PostgreSQL 17 5.5.1~5.5.6 의 절 번호와 인용("satisfied if the check expression evaluates to true or the null value" · "two null values are not considered equal" · "A table can have at most one primary key" · "NO ACTION allows the check to be deferred … whereas RESTRICT does not" · "does not automatically create an index on the referencing columns") · 62.5 "the would-be inserter must wait to see if that transaction commits. If it rolls back then there is no conflict" · ALTER TABLE 의 락("most forms of ADD table_constraint require an ACCESS EXCLUSIVE lock, ADD FOREIGN KEY requires only a SHARE ROW EXCLUSIVE lock … also … on the referenced table" · "validation acquires only a SHARE UPDATE EXCLUSIVE lock … a ROW SHARE lock is also required on the table referenced") · 15 릴리스 노트의 `NULLS NOT DISTINCT` · `ri_triggers.c` 의 `FOR KEY SHARE OF x` · MySQL 8.4 15.1.20.5(인덱스 자동 생성 · "might be silently dropped" · InnoDB `NO ACTION` = `RESTRICT` · NDB 만 지연 검사 · `SET DEFAULT` 거부) · 15.1.20.6("TRUE or UNKNOWN" · `NOT ENFORCED`) · 8.0판 같은 절("Prior to MySQL 8.0.16 … parsed and ignored") · 15.1.15("permits multiple NULL values") · 15.2.7("ignorable errors … generate warnings instead") · `sql-error-codes.xml` 의 PostgreSQL(`useSqlStateForTranslation` · `21000,23505` · `23000,23502,23503,23514`) · MySQL(`1062` · `…1451,1452,…`).
- 문장 다듬기: 2줄. `2-summary.md:56` "부분 아닌 유일 인덱스" → "부분 인덱스가 아닌 유일 인덱스" · `2-summary.md:206` "기본 격리 수준(…)에서 로컬 재현이 두 행을 만들었다" → "기본 격리 수준(…)에서도 로컬 재현에서 두 행이 들어갔다".
- 실험 기록(대기 시간 · 트리거 시간 8.870 · 0.411 · 에러 코드)은 다시 돌리지 못했다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 2 · 구조 제안 2(구조 1 · 질문정답 1) · 확인하지 못함 0.

### 03-normalization

본 것: `2-summary.md` 262줄 · `1-question.md` 17줄 · `3-answer.md` 71줄(350줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:215 | 이해 | "…계획 시간은 약 1~2ms였다. 조인 수만으로 계획이 폭발하지는 않는다. 비용은 주로 …" → "…약 1~2ms였다. 이 실험(사슬 꼴 조인)에서는 조인 수만으로 계획 시간이 폭발하지 않았다. 가능한 조인 순서의 수 자체는 테이블이 늘수록 지수적으로 늘지만(PostgreSQL 17 14.3), 플래너가 위의 collapse 한도와 `geqo`로 탐색 범위를 줄인다. 비용은 주로 …" | 실험 한 번(사슬 꼴 · 1,000행 · 14개)의 결과를 조건 없는 일반화로 적었다. 같은 글의 133줄 "경우의 수가 빠르게 는다"와도 어긋나게 읽혔다. PostgreSQL 17 14.3: "the number of possible join orders grows exponentially as the number of tables expands. Beyond ten or so input tables it's no longer practical to do an exhaustive search … the PostgreSQL planner will switch from exhaustive search to a genetic probabilistic search" <https://www.postgresql.org/docs/17/explicit-joins.html> | 고침 |
| 2-summary.md:17 · 201 | 구조 | 제안: 로컬 재현의 출력 `7 \| 2 \| {kim@new.com,kim@old.com}` 은 열이 셋인데 본문의 점검 쿼리(152~155줄)는 열이 둘이다 — 쿼리에 `array_agg(DISTINCT customer_email)` 을 적거나 출력을 두 열로 | 실험 기록이라 고치지 않았다(실제로 돌린 쿼리를 알 수 없다). | 제안 |
| 2-summary.md:82 · 93 | 사실 | "2NF는 슬라이드에 없는 고전 정의로 적었다 [?]" | 슬라이드에 2NF 가 없는 것은 확인했다(전문에 "2NF" · "second normal" 없음). 2NF 정의의 1차 출처(Codd 1971)는 열지 못해 `[?]` 를 그대로 둔다. | 확인하지 못함 |

- 확인해서 맞은 것: Silberschatz 7판 7장 슬라이드 — `in_dep` 의 "repetition of information" · "Need to use null values" · 암스트롱 공리 세 줄과 "sound … complete" · (AG)+ 예 · 손실 없는 분해 조건 · `dept_advisor` ("Any decomposition of dept_advisor will not include all the attributes in s_ID, dept_name → i_ID") · "Comparison of BCNF and 3NF" · "Denormalization for Performance" 의 Alternative 1 · 2 · "Other Design Issues". A+ = {A, B, C, H} · `dept_advisor` 의 후보 키 둘(손 계산). PostgreSQL 17 19.7(`geqo` on · `geqo_threshold` 12 "at least this many FROM items" · `from_collapse_limit` 8 · `join_collapse_limit` 은 같은 값) · F.33 pg_trgm("index searches for LIKE and ILIKE") · MySQL 8.4 7.1.8 `optimizer_search_depth` 기본 62 · Leis 외 2015 §3 "the errors grow exponentially (note the logarithmic scale)".
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 04-sql-joins-and-aggregation

본 것: `2-summary.md` 272줄 · `1-question.md` 18줄 · `3-answer.md` 80줄(370줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:61 | 이해 | "또는 `LATERAL` 서브쿼리로 주문마다 집계한다." → "또는 `LATERAL` 서브쿼리(앞에 적은 테이블의 열을 참조할 수 있는 서브쿼리 — 주문 한 행마다 한 번씩 계산한다고 보면 된다)로 주문마다 집계한다." | `LATERAL` 이 정리 글 본문에도 정답에도 풀이 없이 나왔다(정리 글에는 근거 목록의 한 낱말뿐). CMU L2 §11: "The LATERAL operator allows a nested query to reference attributes in other nested queries that precede it. You can think of lateral joins like a for loop that allows you to invoke another query for each tuple". | 고침 |
| 2-summary.md:243 | 이해 | 제안: "응답률 = count(answer) / count(*)"는 맞는데 — 글자 그대로 SQL 로 쓰면 PostgreSQL 에서 정수 나눗셈이 된다는 단서를 붙이거나 식을 `count(answer)::numeric / count(*)` 로 | 같은 절의 246줄이 정수 나눗셈을 경고한다(PostgreSQL 17 9.3 "for integral types, division truncates the result towards zero"). 따옴표 안은 정의를 말로 적은 것이라 틀렸다고 보지 않아 두었다. | 제안 |

- 확인해서 맞은 것: PostgreSQL 17 SELECT "Description" 의 처리 순서 · "In case of ambiguity, a GROUP BY name will be interpreted as an input-column name" · 7.2.1.1 "a restriction placed in the ON clause is processed before the join, while a restriction placed in the WHERE clause is processed after the join" · 7.2.3 의 함수 종속 · 9.24.3 "the result of the NOT IN construct will be null, not true" · 9.21(`array_agg` · `json_agg` "including nulls" · "sum of no rows returns null, not zero") · MySQL 8.4 10.2.1.10 "null-rejected" · 14.19.3("the server is free to choose any value from each group" · `ANY_VALUE()`) · 7.1.11 기본 SQL 모드의 `ONLY_FULL_GROUP_BY` · CMU L2("SQL is based on bags" · HAVING 의 별칭은 표준 아님 · "IN: Equivalent to =ANY()"). 팬아웃 8 · 300, `NOT IN` 0건 · `NOT EXISTS` 2건, ON/WHERE 결과, 3치 논리 식 값은 SQLite 로도 같은 값이 나왔다.
- 문장 다듬기: 2줄. `2-summary.md:146` "한 쪽 행을 여러 번 복제" → "'일' 쪽 행을 여러 번 복제" · `2-summary.md:251` "일 대 다 조인은 한쪽 행을 복제하고" → "일 대 다 조인은 '일' 쪽 행을 복제하고"("한쪽"이 어느 쪽인지가 문장에 없었다).
- 실험 기록의 계획 출력(`Hash Anti Join` · `hashed SubPlan`)과 350/150 은 다시 돌리지 못했다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 2 · 구조 제안 1(이해 제안) · 확인하지 못함 0.

### 05-window-functions-and-cte

본 것: `2-summary.md` 313줄 · `1-question.md` 18줄 · `3-answer.md` 91줄(422줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:112 | 구조 | 제안: `Run Condition` 줄의 긴 괄호(릴리스 노트 인용 · `explain.c` 의 갈래 비교)를 「관련 주제·근거」로 옮기고 본문에는 "PostgreSQL 15+"만 남기기 | 한 불릿에 문장 넷과 영어 인용이 들어 있다. 내용은 맞다(아래). | 제안 |

- 확인해서 맞은 것: PostgreSQL 17 4.2.8 "The default framing option is RANGE UNBOUNDED PRECEDING … up through the current row's last ORDER BY peer. Without ORDER BY, this means all rows of the partition" · 9.22 "first_value, last_value, and nth_value consider only the rows within the “window frame” … likely to give unhelpful results for last_value" · 7.8.2 의 평가 절차와 Note · `CYCLE id SET is_cycle USING path` · 7.8.3("just once" · `big_table` 예) · 12 릴리스 노트("automatically inlined if they have no side-effects, are not recursive, and are referenced only once") · 14(SEARCH · CYCLE) · 15("Improve the performance of window functions that use row_number(), rank(), dense_rank() and count()") · `explain.c` 의 "Run Condition" 은 REL_15_STABLE 에 있고 REL_14_STABLE 에 없다 · `nodeWindowAgg.c` 머리 주석의 tuplestore 와 `use_pass_through = !node->topWindow \|\| node->partNumCols > 0`(정답 5 의 설명과 맞는다) · MySQL 8.4 14.20.3(`frame_units: {ROWS \| RANGE}` · 기본 프레임) · 15.2.20(`cte_max_recursion_depth` 1000 · 비재귀 항이 열 타입을 정함 · 엄격 모드 오류/아니면 잘림) · 10.2.2.4 "A recursive CTE is always materialized" · CMU L2 §9 의 네 단계 · §12 "temporary table that is scoped to a single query" · "provably Turing-complete". 기본 프레임 10 · 60 · 60 · 100 과 ROWS 10 · 30 · 60 · 100, 순위 세 함수, `last_value`, 재귀 조직도의 회차, 깊이 상한의 13행 · 최대 depth 10, `UNION` 의 네 행은 SQLite 로도 같은 값이 나왔다.
- 문장 다듬기: 2줄. `2-summary.md:186` "정렬 + 한 번 훑기 … 앞에서부터 훑으며 창을 옮긴다" → "정렬 + 한 번 스캔 … 앞에서부터 차례로 읽으며 창을 옮긴다" · `3-answer.md:9` "앞에서부터 훑으며 누계를" → "앞에서부터 차례로 읽으며 누계를"(낱말 표의 "훑다").
- 실험 기록(57014 · 3636 · 1406 · 1235 · `CYCLE` 출력 · 계획)은 다시 돌리지 못했다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합과 검사

- 본 줄 수 1,912. 고침: 사실 0 · 질문정답 1 · 낡음 2 · 이해 3 · 문장 6. 제안 6 · 확인하지 못함 1. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(8 · 9 · 8 · 9 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 01 의 출처 대조로 바로잡은 것

| 파일:줄 | 처음 고친 글 → 바로잡은 글 | 근거 |
|---|---|---|
| 02 · 2-summary.md:160 · 273, 3-answer.md:86 | "기본 번역기에서도 … `DuplicateKeyException`이 된다"(6.0 전체) → "6.0.3부터" + 6.0.0~6.0.2 는 `DataIntegrityViolationException` | 태그 v6.0.0 · v6.0.1 · v6.0.2 의 `SQLStateSQLExceptionTranslator.java` · `SQLExceptionSubclassTranslator.java` 에는 `DuplicateKeyException` 을 만드는 줄이 없고 v6.0.3 부터 있다. 이슈 #29511 "Duplicate key violation gets translated to DataIntegrityViolationException instead of DuplicateKeyException in Spring 6"(마일스톤 6.0.3) <https://github.com/spring-projects/spring-framework/issues/29511> |
| 03 · 2-summary.md:215 | "이 실험(사슬 꼴 조인, 기본 설정)" → "이 실험(사슬 꼴 조인)" | 실험 기록에 설정이 적혀 있지 않다 — 없던 조건을 더한 것이라 뺐다. |

### 다음 묶음이 알아야 할 것

- `dev.mysql.com` 과 CMU 강의 노트는 지정한 User-Agent 로 받으면 막힌다(403 · 시간 초과). `https://web.archive.org/web/2026id_/<원 주소>` 로 보관된 원문을 받으면 된다(gzip 으로 올 때가 있다).
- 이 영역의 글은 문서의 절 번호와 인용이 대체로 맞다. 결함은 사실보다 "정답에만 있는 내용" · "실험 한 번을 일반화한 문장" · "풀이 없이 나온 낱말" 쪽에서 나온다. Spring 의 예외 번역을 말하는 다른 주제(18 · 23 · 24번 등)가 `sql-error-codes.xml` 을 기본 경로로 적었는지 볼 것(6.0부터 기본이 바뀌었고, 기본 번역기가 `DuplicateKeyException` 을 내는 것은 6.0.3부터다).
- DB 실험은 못 돌린다. 표준 SQL 로 정해지는 값은 `python3` 의 `sqlite3`(3.45.1 — 윈도 함수 · 재귀 CTE 지원)로 맞춰 볼 수 있다. 계획 출력 · 에러 코드 · 락 대기는 읽어서만 대조한다.

## 묶음 02 (2026-12-23 · 기준 `2e7b1754`)

- 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 사실은 PostgreSQL 17 · 18 문서와 소스(REL_17_STABLE · 태그 REL_17_11), MySQL 8.4 문서(웹 아카이브에 보관된 원문)와 `page0page.h`, CMU 15-445 Fall 2024 강의 노트와 일정표, UTS #10, PostgreSQL wiki, Spring Framework 6.2.12 소스를 직접 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 이 묶음은 앞선 작업이 07 · 08 의 정리 글을 고치다 끊긴 자리에서 이었다. 남아 있던 다섯 줄은 출처로 다시 확인한 뒤 살렸다(아래 표에 함께 적었다).
- PostgreSQL · MySQL 실험은 다시 돌리지 못했다. 실험 기록의 수는 손 계산으로 맞는지만 보았다(페이지당 행 수 · 페이지 수 · 죽은 튜플 비율 · 배수).

### 06-pages-and-tuple-layout

본 것: `2-summary.md` 310줄 · `1-question.md` 18줄 · `3-answer.md` 86줄(414줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:139 | 질문정답 | (없음) → "얻는 것은 인덱스 쓰기를 더는 것만이 아니다. 한 행을 여러 번 갱신해 생긴 중간 버전을 VACUUM을 기다리지 않고 평소 동작(SELECT 포함) 중에 치울 수 있다(65.7)." | 정답 4 의 "중간 버전은 평소 SELECT 중에도 정리될 수 있다"가 정리 글에 없었다. PostgreSQL 17 65.7: "row versions other than the oldest and the newest can be completely removed during normal operation, including SELECTs, instead of requiring periodic vacuum operations." | 고침 |
| 2-summary.md:263 | 질문정답 | "…인덱스는 688,128바이트로 덜 컸다." 뒤에 → "대가로 테이블이 처음부터 크다(45 → 89페이지)." | 정답 4 의 "대가: 처음부터 테이블이 크다(재현에서 45 → 89페이지)"가 정리 글에 없었다. 수는 정답의 실험 기록 그대로다(1만 행 · 페이지당 226행의 절반 113행 → 89페이지로 손 계산과 맞는다). | 고침 |
| 2-summary.md:141 | 이해 | "PG는 **힙 페이지**가, InnoDB는 **undo**와 보조 인덱스의 삭제 표시 레코드가 purge 전까지 쌓인다." → "PG에서는 옛 버전이 **힙 페이지**에 VACUUM 전까지 쌓이고, InnoDB에서는 **undo**와 보조 인덱스의 삭제 표시 레코드가 purge 전까지 쌓인다." | 앞 절의 주어("힙 페이지가")와 서술어("purge 전까지 쌓인다")가 맞지 않았다 — PostgreSQL 에는 purge 가 없다. 내용은 같은 절의 앞 불릿(VACUUM 이 치운다)과 같다. | 고침 |
| 2-summary.md:168 · 269 | 구조 | 제안: `ERROR 1118` 의 까닭(768바이트 미만 고정 길이 칼럼은 밖으로 못 나간다)이 「5. 한 페이지에 안 들어가는 값」과 장애 3 에 같은 길이로 두 번 나온다 — 앞의 것을 한 줄로 줄이고 장애 3 을 가리키기 | 겹치는 설명. 내용은 MySQL 8.4 17.10 과 같다. | 제안 |

- 확인해서 맞은 것: PostgreSQL 17 65.1(`_fsm` · 1GB 세그먼트) · 65.2("wider than TOAST_TUPLE_THRESHOLD bytes (normally 2 kB)" · 18바이트 포인터 · 1GB 상한 · 네 전략) · 65.6("logically equivalent, so a particular item (row) can be stored in any page" · 헤더 24바이트 · 표 65.4 · "a 1 bit indicates not-null" · "make sure you have the right alignment") · 65.7(요약 인덱스 예외 · fillfactor) · 24.1.2("except in the special case where one or more pages at the end of a table become entirely free") · MySQL 8.4 17.3(숨은 필드 셋의 크기 · 보조 인덱스의 삭제 표시) · 17.6.2.1 · 17.10("less than or equal to 40 bytes are stored in line" · "greater than or equal to 768 bytes are encoded as variable-length fields" · 20바이트 포인터) · 17.11.2("slightly less than half a database page") · `page0page.h`("The number may drop below the minimum in the first and the last slot" · `MAX_N_OWNED = 8` · `MIN_N_OWNED = 4`) · CMU L3(힙 파일) · L4(단편화 · 오버플로 페이지).
- 손 계산으로 맞은 실험 수: 행 34 · 32바이트와 정렬 여백 6, `pd_upper` 8080 → 8040, 56 대 42바이트, 페이지당 226 · 15행과 443 · 6667페이지, 45 → 266페이지(행마다 버전 여섯)와 `dead_tuple_percent 73.43`, TOAST 세 값의 `lp_len` 34 · 153 · 46.
- 문장 다듬기: 1줄. `2-summary.md:75` "이 "한 번 거친 간접 참조"가 슬롯 페이지의 핵심이다." → "이렇게 슬롯을 한 번 거쳐 가리키는 것(간접 참조)이 슬롯 페이지의 핵심이다."
- 갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 07-buffer-pool

본 것: `2-summary.md` 315줄 · `1-question.md` 18줄 · `3-answer.md` 91줄(424줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:109 · 307 | 낡음 | "링 버퍼 조건은 `heapam.c`의 `scan->rs_nblocks > NBuffers / 4`다(REL_17_STABLE)." → "…`heapam.c` `initscan`의 `scan->rs_nblocks > NBuffers / 4`다(태그 REL_17_11 기준. 그 뒤 REL_17_STABLE 가지에서는 같은 비교를 지역 변수로 옮겨 `nblocks > NBuffers / 4`로 적는다. 뜻은 같다)." 근거 목록의 같은 식에도 "태그 REL_17_11" | 글이 옮긴 식이 가리킨 가지에서 그 사이 바뀌었다. `heapam.c` 태그 REL_17_11: `scan->rs_nblocks > NBuffers / 4)` · REL_17_STABLE(오늘): `nblocks > NBuffers / 4)`. | 고침 |
| 2-summary.md:152 | 사실 | "종료·복구 종료 체크포인트에서만 그것까지 쓴다" → "종료·복구 종료 체크포인트와, 호출자가 전부 쓰라고 지정한(`CHECKPOINT_FLUSH_ALL`) 체크포인트에서만 그것까지 쓴다" | `bufmgr.c` `BufferSync`(REL_17_STABLE): "if CHECKPOINT_IS_SHUTDOWN, CHECKPOINT_END_OF_RECOVERY or CHECKPOINT_FLUSH_ALL is set, we write even unlogged buffers" · `if (!((flags & (CHECKPOINT_IS_SHUTDOWN \| CHECKPOINT_END_OF_RECOVERY \| CHECKPOINT_FLUSH_ALL)))) mask \|= BM_PERMANENT;` | 고침 |
| 2-summary.md:135 | 이해 | "이것이 InnoDB의 스캔 저항이다. 운영자가 고를 수 있는 두 개의 조절 수단이다." → "…스캔 저항이다. 운영자가 조절할 수 있는 값은 old 구간의 비율(`innodb_old_blocks_pct`)과 이 시간 창(`innodb_old_blocks_time`) 둘이다." | 둘째 문장에 주어가 없어 "두 개"가 무엇인지 읽히지 않았다. MySQL 8.4 17.8.3.3: "Both innodb_old_blocks_pct and innodb_old_blocks_time can be specified in the MySQL option file … or changed at runtime". | 고침 |
| 2-summary.md:283 | 이해 | "InnoDB는 `innodb_io_capacity`와 `_lwm`으로 미리 조금씩 쓴다." → "…`innodb_io_capacity`와 `innodb_max_dirty_pages_pct_lwm`으로 미리 조금씩 쓴다." | 앞에 붙을 이름 없이 `_lwm` 만 있어 `innodb_io_capacity_lwm`(없는 변수)으로 읽혔다. 같은 글 147줄 · 313줄이 가리키는 변수는 `innodb_max_dirty_pages_pct_lwm`(기본 10)이다. | 고침 |
| 1-question.md | 구조 | 제안: 「4. 왜 운영체제 캐시(mmap)에 맡기지 않나」를 묻는 질문이 없다(질문 7 은 권장 크기만 묻는다) — 질문을 하나 더하거나 질문 7 에 묶기 | 질문을 더하는 일이라 고치지 않았다. | 제안 |

- 확인해서 맞은 것: 버퍼 README(핀 · "For sequential scans, a 256KB ring is used" · "we instead discard the buffer from the ring" · VACUUM 링은 "WAL is flushed if needed" · "ring size of 16MB (but not more than 1/8th of shared_buffers)") · `freelist.c`(`ring_size_kb` 256 / 16 × 1024 / 2048 · `Min(NBuffers / 8, ring_buffers)` · 핀 없는 버퍼의 usage_count 만 내린다 — 글이 적은 README 와 코드의 차이 그대로) · `bufmgr.c` `PinBuffer`("Ring buffers shouldn't evict others from pool. Thus we don't make usagecount more than 1") · PostgreSQL 17 19.4.1(25% · 40% · `max_wal_size`) · `vacuum_buffer_usage_limit` 기본 2MB · 절 번호 19.4.5 · F.25 · 27.2.13 · MySQL 8.4 17.5.1("3/8 of the buffer pool is devoted to the old sublist" · "up to 80% of physical memory" · `not young` 의 뜻) · 17.8.3.3(37 · 1000) · 17.8.3.1 · CMU L6("Why not use the OS?"의 네 줄 · sequential flooding · LRU-K · localization · priority hints · "An approximation for LRU-2 … two linked lists and only evict from the old list") · 일정표의 강의 이름 "Lecture #06: Memory Management"(노트 제목은 "Buffer Pools").
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 08-btree-indexes

본 것: `2-summary.md` 265줄 · `1-question.md` 18줄 · `3-answer.md` 92줄(375줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:21 | 질문정답 | (없음) → "이진 탐색 트리처럼 노드 하나에 키가 하나뿐이면 층이 log₂N(20만 행이면 약 18층)이 되고, 층마다 페이지를 하나씩 읽어야 한다." | 질문 1 은 "정렬 배열이나 이진 탐색 트리 대신"을 묻는데 정리 글에는 이진 탐색 트리가 한 번도 나오지 않았다(정답 1 에만 있었다). log₂200,000 ≈ 17.6. | 고침 |
| 2-summary.md:41 | 질문정답 | "내부 노드는 길 안내용 구분 키만 가진다(CMU 15-445 L8)." 뒤에 → "값이 빠진 만큼 내부 노드 한 페이지에 구분 키가 더 많이 들어가 갈래 수가 커진다." | 질문 1 의 뒷부분("값을 잎에만 두고 … 무엇을 쉽게 하나")의 답 가운데 "갈래가 더 많아진다"가 정답 1 에만 있었다. | 고침 |
| 2-summary.md:143 | 이해 | "MySQL 8.4 `CREATE INDEX ix ON users ((lower(email)))` → `Index lookup … using ix_lower_email`" → "`CREATE INDEX ix_lower_email ON users ((lower(email)))` → …" | 만든 인덱스의 이름(`ix`)과 바로 뒤 계획에 나온 이름(`ix_lower_email`)이 달랐다. 계획은 실험 기록이라 두고 명령의 이름을 맞췄다. | 고침 |
| 2-summary.md:82~90 | 구조 | 제안: 「2. 삽입과 분할」 안의 WAL · FPI 실험(쓰기 비용)을 장애 1 로 옮기거나 따로 절로 | 절 하나가 분할의 원리 · 밀도 실험 · WAL 실험 셋을 담아 길다. 절을 나누는 일이라 고치지 않았다. | 제안 |

- 확인해서 맞은 것: PostgreSQL 17 64.1.4.1("Page splits “cascade upwards” in a recursive fashion … a root page split operation takes place") · 64.1.4.2 · 64.1.4.3 · 64.5 · F.31 · CREATE INDEX("B-trees use a default fillfactor of 90" · "also when extending the index at the right") · 11.9("All indexes in PostgreSQL are secondary indexes") · nbtree README("only when it's become completely empty of items … a scan moving in the opposite direction might miss the items") · MySQL 8.4 17.6.2.2(1/16 · 15/16 · 1/2 ~ 15/16 · "MERGE_THRESHOLD, which is 50%") · 17.8.11 · 17.6.2.3 · 15.1.15 · 14.3("For comparisons of a string column with a number, MySQL cannot use an index on the column") · CMU L8("Every inner node other than the root is at least half full") · 일정표의 "Lecture #09: Indexes & Filters II"(노트 제목은 "Indexes II").
- 손 계산으로 맞은 수: 잎당 366개(색인 튜플 20바이트 · 페이지당 407개의 90%) · 5,800만 · 230억 · 1052/767 ≈ 1.37과 3049/2149 ≈ 1.42 · 1.9배 · 1.7배 · WAL 1.6배 · dirtied 2.7배.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 09-index-design

본 것: `2-summary.md` 279줄 · `1-question.md` 18줄 · `3-answer.md` 86줄(383줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:56 · 275 | 낡음 | "PostgreSQL 17 B-tree에는 skip scan이 없다. 18 문서 11.3에서 처음 설명된다." → "…없다. 18에서 들어왔다(18 릴리스 노트 "Allow skip scans of btree indexes", 설명은 18 문서 11.3)." 근거 목록에 릴리스 노트 한 줄 | 18 은 설명만 더한 것이 아니라 기능을 넣었다. PostgreSQL 18 릴리스 노트: "Allow skip scans of btree indexes" · 머리의 "Support for "skip scan" lookups that allow using multicolumn B-tree indexes in more cases." <https://www.postgresql.org/docs/18/release-18.html> | 고침 |
| 3-answer.md:26 | 낡음 | "18 문서에 설명이 추가됐다." → "18에서 들어왔다(설명은 18 문서 11.3)." | 위와 같다. | 고침 |
| 2-summary.md:209 · 276 | 사실 | "실제 변환 방향은 제품·타입 조합마다 다르다 [?]." → "변환 방향은 제품·타입 조합마다 다르므로 `EXPLAIN`으로 확인한다. 확인된 예 하나: MySQL은 문자열 컬럼을 숫자와 비교하면(`WHERE str_col = 1`) 그 컬럼의 인덱스로 값을 찾지 못한다. `'1'`·`' 1'`·`'1a'`처럼 1로 바뀌는 문자열이 여럿이어서다(MySQL 8.4 14.3)." 근거 목록에 14.3 | `[?]` 로 남아 있던 문장에 확인한 예를 하나 붙였다. MySQL 8.4 14.3: "For comparisons of a string column with a number, MySQL cannot use an index on the column to look up the value quickly. … The reason for this is that there are many different strings that may convert to the value 1, such as '1', ' 1', or '1a'." 다른 조합은 열어 보지 않아 일반화하지 않았다. | 고침 |
| 2-summary.md:31 | 이해 | 그림의 "(42, 01-01 08:62)" → "(42, 01-01 09:02)" | 62분은 없는 시각이다. 같은 그림의 `(42, 00:42)` · `(43, 00:43)` 과 실험의 수(하루 조건에 워커마다 720행 통과 = 분마다 한 행 · 테넌트 500종)로 보면 둘째 행은 542분째 = 09:02 다. 설명용 그림이고 실험 출력이 아니다. | 고침 |
| 3-answer.md:31 | 사실 | "`Heap Fetches: 800`… 옛 버전과 새 버전의 인덱스 항목을 모두 확인했기 때문으로 보인다." | 추측으로 적힌 풀이다. 실험을 다시 돌리지 못했고 이 수를 설명하는 문서의 대목을 찾지 못했다. 그대로 두었다. | 확인하지 못함 |
| 2-summary.md:101~115 · 233~238 | 구조 | 제안: 「4. 표현식 인덱스」와 장애 3 이 08번의 「5. 인덱스를 못 타는 조건」 · 장애 2 와 같은 예(`lower(email)`)로 겹친다 — 여기서는 08번을 가리키고 설계 판단(정규화 저장 대 표현식 인덱스)만 남기기 | 두 주제에 같은 설명이 있다. 절을 줄이는 일이라 고치지 않았다. | 제안 |

- 확인해서 맞은 것: PostgreSQL 17 11.3(등호 · 첫 부등호 규칙과 `(a, b, c)` 예 · "in most cases the planner would prefer a sequential table scan") · 11.8("x < 1 implies x < 2; otherwise the predicate condition must exactly match" · "Matching takes place at query planning time … parameterized query clauses do not work with a partial index") · 11.7 · 11.9 · 65.7 · CREATE INDEX(INVALID · 유일 인덱스의 둘째 스캔 · 파티션 테이블의 `CONCURRENTLY`) · MySQL 8.4 10.2.1.2("The query references only one table" · "references only columns in the index") · 10.3.6 · 10.3.12(`use_invisible_indexes`) · CMU L8("Composite Index" · "Selection Conditions").
- 손 계산으로 맞은 수: 한 주 조건의 `rows=20`(10,080 / 500) · `Rows Removed by Filter: 99280`(100,000 − 720) · 버퍼 807(800 + 7) · 시간 약 10배(2.73 / 0.26).
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 10-collation-and-text-comparison

본 것: `2-summary.md` 330줄 · `1-question.md` 19줄 · `3-answer.md` 154줄(503줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:229 · 328 | 낡음 | "`sql-error-codes.xml`의 MySQL `duplicateKeyCodes`에 1062가 있다." → "Spring Framework 5.x까지는 `sql-error-codes.xml`의 MySQL `duplicateKeyCodes`(1062)로 번역한다. 6.0부터는 클래스패스 루트에 직접 둔 `sql-error-codes.xml`이 없으면 이 표를 쓰지 않고, 6.0.3부터 기본 번역기가 SQLSTATE `23000`에 에러 번호 1062면 같은 예외를 낸다(`SQLStateSQLExceptionTranslator`의 `indicatesDuplicateKey`. 6.0.0~6.0.2는 상위 타입 `DataIntegrityViolationException`)." 근거 목록에 그 소스 | 묶음 01 의 02번과 같은 결함이다(근거는 그 절 — `JdbcAccessor.java` 의 Javadoc · 태그 v6.0.0 ~ v6.0.3 의 번역기 · 이슈 #29511). `SQLStateSQLExceptionTranslator.java`: "either SQL state 23505 as a specific indication, or the generic SQL state 23000 with a well-known vendor code" · 목록의 `1062,  // MySQL/MariaDB`. | 고침 |
| 2-summary.md:120 · 329 | 낡음 | "…`LIKE`가 `ERROR: nondeterministic collations are not supported for LIKE`로 실패했다(PostgreSQL 17.11)." 뒤에 → "PostgreSQL 18부터는 `LIKE`가 비결정적 collation을 받는다(18 릴리스 노트 "Allow LIKE with nondeterministic collations")." 근거 목록에 한 줄 | 18 에서 바뀐 동작이다. PostgreSQL 18 릴리스 노트: "Allow LIKE with nondeterministic collations (Peter Eisentraut)". | 고침 |
| 3-answer.md:55 | 낡음 | "로컬 재현: `ERROR: … not supported for LIKE`." → "로컬 재현(PostgreSQL 17.11): `ERROR: … not supported for LIKE`. 18부터는 `LIKE`가 된다." | 위와 같다. | 고침 |
| 2-summary.md:317 | 낡음 | "database `32-replication-leader-follower` — 복제본의 locale 불일치." → `[32-replication-leader-follower](../32-replication-leader-follower/2-summary.md)` 링크로 | 글을 쓸 때 없던 32번 주제가 지금은 있다(폴더와 세 파일). | 고침 |
| 3-answer.md:107 | 사실 | "PostgreSQL 15부터는 `datcollversion` 불일치 경고(`collation "…" has version mismatch`)가 나온다." → "PostgreSQL 15부터는 DB 기본 collation의 기록된 버전(`datcollversion`)이 지금 버전과 다르면 접속할 때 경고(`database "…" has a collation version mismatch`)가 나온다. 따로 만든 collation은 `collation "…" has version mismatch`로 나온다." | 두 경고의 문구가 다르다. `postinit.c`(REL_17_STABLE): `errmsg("database \"%s\" has a collation version mismatch", name)` · `pg_locale.c`: `errmsg("collation \"%s\" has version mismatch", …)`. 정리 글의 재현(265~271줄)은 따로 만든 collation 의 것이라고 스스로 적고 있어 두었다. | 고침 |
| 2-summary.md:234 | 이해 | "요구사항을 먼저 정한다(동작·원리 적용 1의 표)." → "…(적용 1의 표)." | 가리키는 표는 「적용 — 풀어나가는 법」 1 에 있다. 「동작·원리」에는 그런 표가 없다. | 고침 |
| 2-summary.md:281 | 구조 | 제안: 장애 3 의 「원인」 아래에 든 "확인 방법"(`sort` 시험)을 「보이는 형태」나 「대처」로 옮기기 | 원인 목록에 확인 방법이 섞여 있다. 불릿을 다른 묶음으로 옮기는 일이라 제안으로 남긴다. | 제안 |

- 확인해서 맞은 것: UTS #10(Version 18.0.0 · Date 2026-08-31 · 표 2 의 다섯 줄 "role < roles < rule" … · 4 Variable Weighting) · PostgreSQL 17 23.2("lower, upper, and initcap; by pattern matching operators; and by to_char") · 23.2.2.4("All standard and predefined collations are deterministic" · "performance penalty" · "B-tree cannot use deduplication" · "pattern matching operations" · "There are different trade-offs for each approach") · ALTER COLLATION("the C library's version is used as a proxy … maintainers are free to back-port" · ICU 는 "available on all platforms" · "this does not actually check whether all affected objects have been rebuilt correctly") · F.1 amcheck("an inconsistency in the collation order between a primary server and a standby server") · 51.15 `pg_database` · PostgreSQL wiki "Locale data changes"("glibc version 2.28, released 2018-08-01" · 영향받는 네 경로와 `pg_dump` · 논리 복제 · "C" · "POSIX" · ICU 는 영향 없음 · `sort` 시험) · MySQL 8.4 12.3.1 · 12.10.1(UCA 9.0.0 · `NO PAD` 대 `PAD SPACE` 표의 `utf8mb4_bin` = PAD SPACE) · 12.8.5 · Connector/J(`characterEncoding` · `connectionCollation`) · Spring Framework 6.2.12 `HibernateJpaDialect.java`(`ConstraintViolationException` → `DataIntegrityViolationException` — `jdbcExceptionTranslator` 를 따로 넣지 않았을 때).
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 4 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 02 의 합과 검사

- 본 줄 수 2,099. 고침: 사실 3 · 질문정답 4 · 낡음 7 · 이해 6 · 문장 1. 제안 5 · 확인하지 못함 1. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 9 · 9 · 9 · 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 02 의 출처 대조로 바로잡은 것

| 파일:줄 | 처음 고친 글 → 바로잡은 글 | 근거 |
|---|---|---|
| 10 · 2-summary.md:229 · 328 | "6.0.3부터 기본 번역기가 SQLSTATE `23000`에 에러 번호 1062면 …(6.0.0~6.0.2는 상위 타입)" → "6.0.4부터 …(6.0.0~6.0.3은 상위 타입)" | 태그 v6.0.3 의 `SQLStateSQLExceptionTranslator.java` · `SQLExceptionSubclassTranslator.java` 는 `"23505".equals(…)` 일 때만 `DuplicateKeyException` 을 만들고 1062 가 없다. `23000` 과 1062 를 보는 `indicatesDuplicateKey` 는 태그 v6.0.4 부터 있다. 이슈 #29699 "Conflict on insert gets translated to DataIntegrityViolationException instead of DuplicateKeyException in Spring 6"(마일스톤 6.0.4) <https://github.com/spring-projects/spring-framework/issues/29699> |
| 06 · 2-summary.md:141 | "PG에서는 옛 버전이 힙 페이지에 VACUUM 전까지 쌓이고" → 뒤에 "(HOT 갱신의 중간 버전은 그 전에도 치울 수 있다)" | 같은 절에 새로 더한 139줄(중간 버전은 VACUUM 을 기다리지 않는다 — PostgreSQL 17 65.7)과 어긋났다. |
| 08 · 2-summary.md:21 | "키가 하나뿐이면 층이 log₂N" → "키가 하나뿐이면 균형이 잡혀 있어도 층이 log₂N" | 한쪽으로 치우친 이진 탐색 트리는 N층까지 간다. log₂N 은 균형일 때의 값이다. |
| 10 · 3-answer.md:139 | "대가: LIKE 불가" → "대가: LIKE 불가(PostgreSQL 17까지)" | 같은 글 55줄에 더한 "18부터는 `LIKE`가 된다"와 맞췄다. PostgreSQL 18 릴리스 노트: "Allow LIKE with nondeterministic collations". |

- 남은 것: 02번(2-summary.md:160 · 273, 3-answer.md:86)도 MySQL `1062` 를 6.0.3부터라고 적었다. `23505` 는 6.0.3부터가 맞고 `23000` + `1062` 는 6.0.4부터다. 이 묶음의 주제가 아니어서 고치지 않았다 — 따로 고쳐야 한다. 묶음 01 의 표와 "다음 묶음이 알아야 할 것"의 "6.0.3부터"도 MySQL 에는 6.0.4 로 읽는다.

### 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- 이 영역의 글은 "PostgreSQL 17 에는 없다 / 안 된다"고 적은 곳이 18 에서 바뀐 경우가 있다(B-tree skip scan · 비결정적 collation 의 `LIKE`). 18 릴리스 노트를 받아 두고 "17" · "없다" · "못 쓴다"가 붙은 문장마다 찾아본다.
- 소스의 식을 옮기고 `REL_17_STABLE` 이라고 적은 줄은 가지가 그 사이 움직였을 수 있다 — 실험에 쓴 판의 태그(`REL_17_11`)와 가지를 둘 다 받아 비교한다.
- 질문 1(왜)의 답 가운데 한 조각이 정답에만 있는 꼴이 06 · 08 에서 되풀이됐다. 56번(`sql-error-codes.xml` 의 표를 근거로 든다)과 18번은 Spring 의 예외 번역 문장을 볼 것.
