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
