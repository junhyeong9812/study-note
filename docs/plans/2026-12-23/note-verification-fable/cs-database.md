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

## 묶음 03 (2026-12-23 · 기준 `6265238e`)

- 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 사실은 PostgreSQL 17 문서(14.1 · 14.2 · 13.2 ~ 13.5 · 19.4 · 19.7 · 19.10 ~ 19.12 · 28.4 · 36.15 · 50.5 · 60장 · 66.3 · 68.1 · PREPARE · BEGIN · F.3 · F.30)와 소스(`REL_17_STABLE` 의 `analyze.c` · `lwlock.h` · `deadlock.c` · lmgr `README` · `README-SSI` · `README.tuplock`), PostgreSQL 14 · 18 릴리스 노트와 18 의 14.1, MySQL 8.4 문서(10.2.1.4 · 10.2.1.7 · 10.9.6 · 15.3.1 · 15.3.7 · 15.7.3.1 · 15.8.2 · 17.7.1 · 17.7.2.1 · 17.7.2.2 · 17.7.5.2 · 17.8.10.1 · 17.14 · 17.20.5 · 19.1.6.4 — 웹 아카이브에 보관된 원문)와 `lock0priv.h`, CMU 15-445 Fall 2024 강의 노트 12 · 15 · 16 · 17(웹 아카이브), Berenson 외 1995(MSR-TR-95-51), Spring Framework 6.2.x 소스, HikariCP 소스, Connector/J `MysqlErrorNumbers`, pgJDBC 문서, Java 21 `java.sql.Connection` 을 직접 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 문서의 절 번호 · 기본값 · 따옴표로 옮긴 문장 · 논문의 Remark 번호 · 강의 노트의 수치(1.4시간 · 50초 · 0.75초 · 0.45초)를 줄마다 원문과 맞춰 보았고 어긋난 곳이 없었다. 고친 것은 모두 글 안의 가리킴말 · 풀이 없이 나온 낱말 · 정답에만 있던 조각이다.
- PostgreSQL · MySQL 실험은 다시 돌리지 못했다. 실험 기록의 수는 손 계산으로 맞는지만 보았다(Seq Scan 비용 9,673 · 독립 가정 50행과 5행 · 블록 중첩 루프 6,500 I/O · 교착 실험의 1000 ms 와 190 ms · `Rows Removed by Join Filter` 는 계산할 조건이 글에 없어 그대로 두었다).

### 11-join-algorithms

본 것: `2-summary.md` 231줄 · `1-question.md` 17줄 · `3-answer.md` 61줄(309줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:99 | 구조 | "한눈에 비교" 표의 첫 열 머리가 "중첩 루프(인덱스)"인데 조건 칸은 "아무 조건"이다. 아무 조건이나 받는 것은 인덱스 없는 중첩 루프이고, 인덱스로 찾는 꼴은 인덱스가 받는 조건이어야 한다. 열을 "중첩 루프"로 두고 조건 칸에 "아무 조건(인덱스로 찾으려면 인덱스가 받는 조건)"으로 적는 안. 표의 칸 너비가 함께 바뀌어 고치지 않았다. | 같은 글 45줄("조건이 등호가 아니어도 쓸 수 있는 유일한 기본형")과 46줄("안쪽에 인덱스가 있고 바깥이 작을 때")이 두 꼴을 따로 적는다. | 제안 |

- 사실: CMU L12 의 표("Simple Nested Loop Join … 1.4 hours / Block Nested Loop Join M + (M · N) 50 seconds / Sort-Merge Join … 0.75 seconds / Hash Join 3 · (M + N) 0.45 seconds", "M = 1000, m = 100000, N = 500, n = 40000, B = 100 and 0.1 ms per I/O") · "B − 2 buffers to scan the outer table" · Bloom filter 와 "sideways information passing" · 재귀 분할 · 병합 조인의 최악 M · N, PostgreSQL 17 36.15("in practice the operator must represent equality") · 19.4 의 기본값, PostgreSQL 14 릴리스 노트의 Memoize, MySQL 8.4 10.2.1.4(`join_buffer_size` · `open_files_limit` · `Inner hash join (no condition)` · `NO_BNL` 과 `block_nested_loop`)가 글과 같다.
- 문장 다듬기: 없음. 본 것 · 고칠 것 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 12-query-optimizer-and-explain

본 것: `2-summary.md` 364줄 · `1-question.md` 19줄 · `3-answer.md` 82줄(465줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:140 | 이해 | "`join_collapse_limit`·`from_collapse_limit`(기본 8)은 … 최대 크기다. 1로 두면 쓴 순서대로 조인한다" → "… 최대 크기다. `join_collapse_limit`을 1로 두면 명시적 `JOIN`을 쓴 순서대로 조인한다" | 두 설정을 함께 든 뒤의 "1로 두면"이 어느 쪽인지 알 수 없었다. PostgreSQL 17 19.7.4 `join_collapse_limit`: "Setting it to 1 prevents any reordering of explicit JOINs. Thus, the explicit join order specified in the query will be the actual order in which the relations are joined." `from_collapse_limit` 에는 그런 문장이 없다. <https://www.postgresql.org/docs/17/runtime-config-query.html> | 고침 |
| 2-summary.md:202 | 이해 | "System R의 left-deep 탐색이 원형이다." → 뒤에 "(left-deep: 조인 결과에 테이블을 하나씩 붙여 가서 왼쪽으로만 깊어지는 조인 트리)" | left-deep 이 풀이 없이 한 번만 나왔다. CMU L15 "iteratively construct a "left-deep" tree that minimizes the estimated amount of work to execute the plan". | 고침 |
| 2-summary.md:344 | 이해 | "정렬·집계 노드와 스필 →" → "정렬·집계 노드와 스필(메모리 한도를 넘어 디스크 임시 파일로 넘기는 것) →" | 이 글에서 "스필"이 풀이 없이 처음 나온다. 풀이는 41번 정리 글 11줄의 것을 따랐다("넘으면 디스크 임시 파일로 넘긴다(스필, spill)"). | 고침 |
| 3-answer.md:28 · 2-summary.md:303 | 질문정답 | 상관 컬럼 실험의 `rows=58` 을 정답은 "`Gather`가 `rows=58`로 추정했다"고, 정리 글은 "스캔 노드에서 `rows=58`"이라고 적는다. 병렬 계획이었다면 58 은 `Gather` 의 수이고 그 아래 스캔 노드의 수는 더 작다. | 실험을 다시 돌리지 못해 어느 노드의 수인지 가리지 못했다. 실험 기록이라 고치지 않았다. | 확인하지 못함 |
| 2-summary.md:143 ~ 164 | 낡음 | "EXPLAIN 읽기" 절에 PostgreSQL 18 에서 달라진 출력 두 가지를 한 줄로 덧붙이는 안 — `EXPLAIN ANALYZE` 가 `BUFFERS` 를 스스로 싣고, `actual rows` 가 소수 둘째 자리까지 나온다(17 까지는 반올림한 정수라 `rows × loops` 가 어림값이다). 글은 "PostgreSQL 17"이라고 판을 적어 틀린 문장은 아니어서 고치지 않았다. | PostgreSQL 18 릴리스 노트 E.7.3.2.3: "Automatically include BUFFERS output in EXPLAIN ANALYZE" · "Modify EXPLAIN to output fractional row counts". 18 의 14.1 예: "rows=1.00 loops=10"(17 은 "rows=10 loops=1" 꼴의 정수). <https://www.postgresql.org/docs/18/release-18.html> | 제안 |

- 사실: 비용 상수의 기본값과 `random_page_cost` 의 까닭(19.7.2 "the majority of random accesses to storage, such as indexed reads, are assumed to be in cache"), `geqo_threshold` 12 와 "FULL OUTER JOIN construct counts as only one FROM item", `geqo_seed`, `enable_nestloop`("It is impossible to suppress nested-loop joins entirely"), `analyze.c` 의 `stats->minrows = 300 * stats->attstattarget` 과 두 단계 표본(Vitter), `n_distinct` 의 음수, PREPARE 의 "first five executions", CMU L15 의 가정 셋과 "IBM System R, DB2, MySQL, Postgres, most open-source DBMSs", MySQL 8.4 의 히스토그램 두 종류 · `AUTO UPDATE` 와 `MANUAL UPDATE`(기본) · 10% 와 20, pgJDBC 의 `prepareThreshold`(default 5)와 `prepareThreshold=0`, 장 번호(60장 · 68.1 · F.3 · F.30)가 글과 같다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0(낡음 제안 1) · 확인하지 못함 1.

### 13-transactions-acid

본 것: `2-summary.md` 327줄 · `1-question.md` 18줄 · `3-answer.md` 90줄(435줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:30 | 이해 | "(MySQL InnoDB는 애플리케이션이 `ROLLBACK`을 불러야 한다 — 아래 3절)" → "(… — 아래 동작·원리 2절과 장애 시나리오 3)" | 동작·원리의 3절은 "C — 일관성"이다. 문장 하나가 실패했을 때 InnoDB 가 그 문장만 되돌린다는 내용은 동작·원리 2절("A — 원자성")과 장애 시나리오 3("MySQL에서 오류를 삼키고 커밋")에 있다. | 고침 |

- 사실: CMU L16(로그와 섀도 페이징 · 두 종류의 일관성 · "if a transaction causes an email to be sent, this cannot be rolled back" · "conflict serializable iff the dependency graph is acyclic"), PostgreSQL 17 28.4("three times wal_writer_delay") · BEGIN("autocommit" 모드) · 13.2(시퀀스는 롤백되지 않음), MySQL 8.4 17.20.5("Locks are not released in a rollback of a single SQL statement" · 교착은 트랜잭션 전체 · 락 대기 시간 초과는 문장만) · 17.14("The default setting of 1 is required for full ACID compliance" · `innodb_flush_log_at_timeout` 1 · `innodb_rollback_on_timeout` OFF · Dynamic No) · 19.1.6.4(`sync_binlog` 1), HikariCP `ProxyConnection.close()`(`isCommitStateDirty && !isAutoCommit` 이면 `rollback()`)와 `PoolBase.resetConnectionState`, `Connection.rollback()` 의 "SQLException - if … this Connection object is in auto-commit mode", `@TransactionalEventListener` 의 `phase() default TransactionPhase.AFTER_COMMIT` 이 글과 같다. 충돌 그래프 두 스케줄은 손으로 다시 그려 맞았다.
- DDIA 의 문구(1판 · 2판)는 글이 스스로 단 출처라 다시 열지 않았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 14-isolation-levels-and-anomalies

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 86줄(399줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:101 | 이해 | (없음) → "*rw 의존(rw 충돌)*: 동시에 도는 두 트랜잭션에서 한쪽이 읽은 것을 다른 쪽이 썼는데, 읽은 쪽 스냅샷에는 그 쓰기가 보이지 않는 관계다. 읽은 쪽이 먼저 실행된 것처럼 보이므로 간선은 읽은 쪽 → 쓴 쪽이다(`README-SSI`)." 한 줄을 더했다 | "rw 의존" · "rw 충돌 간선"이 풀이 없이 표와 본문과 질문 6 의 정답에 나왔다. `README-SSI`: "These "rw-conflicts" occur when one transaction attempts to read data which is not visible to it because the transaction which wrote it (or will later write it) is concurrent. The reading transaction appears to have executed first". <https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/storage/lmgr/README-SSI> | 고침 |
| 2-summary.md:282 | 이해 | 링크 글자 "api-design/03-stock-deduct" → "api-design/24-case-stock-deduct" | 링크가 가리키는 폴더는 `api-design/24-case-stock-deduct` 다. 글자와 주소가 어긋났다. | 고침 |

- 사실: Berenson 외의 표기와 식(P4 · A5A · A5B), Remark 3("ANSI SQL isolation should be modified to require P0 for all isolation levels") · Remark 8("READ COMMITTED « Snapshot Isolation") · Remark 9("REPEATABLE READ »« Snapshot Isolation"), PostgreSQL 17 13.2 의 "known in academic database literature … as Snapshot Isolation" · "these locks do not cause any blocking" · "A sequential scan will always necessitate a relation-level predicate lock" · READ ONLY 의 SIRead 락 풀기, 13.5 의 재시도 문장, `README-SSI` 의 위험 구조 · "We only roll back a transaction if Tout commits before Tpivot and Tin" · 거짓 양성, MySQL 8.4 17.7.2.1("It is not recommended to mix locking statements … with non-locking SELECT statements in a single REPEATABLE READ transaction" · SERIALIZABLE 의 `SELECT … FOR SHARE`) · 15.3.7 · 15.3.1, Spring 6.2.x `SQLStateSQLExceptionTranslator`(`"40001".equals(sqlState)` 이면 `CannotAcquireLockException` · 그 밖의 `40` 은 `PessimisticLockingFailureException`)와 두 예외의 `@Deprecated(since = "6.0.3")` 이 글과 같다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 15-two-phase-locking-and-deadlock

본 것: `2-summary.md` 395줄 · `1-question.md` 19줄 · `3-answer.md` 139줄(553줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:90 | 질문정답 | (없음) → 줄 끝에 "의도 락끼리(IX–IX, IS–IX)가 호환인 것은 두 트랜잭션이 서로 다른 행을 잠글 수도 있어서다. 같은 행에서 부딪히는지는 행 락이 가린다."를 더했다 | 질문 3 이 "의도 락끼리는 왜 충돌하지 않는지"를 묻는데 까닭은 정답 3 에만 있었다(정리 글에는 호환 표뿐). MySQL 8.4 17.7.1: "The main purpose of intention locks is to show that someone is locking a row, or going to lock a row in the table." | 고침 |
| 2-summary.md:124 | 이해 | "infomask 비트로 … 여럿이 공유로 잠그면 MultiXact를 쓴다" → "infomask 비트(튜플 헤더의 상태 표시 비트)로 … 여럿이 공유로 잠그면 MultiXact(여러 XID를 한데 묶어 가리키는 ID)를 `xmax`에 대신 적는다" | 두 낱말이 풀이 없이 나왔다. `README.tuplock`: "setting additional infomask bits to distinguish this case from the more normal case of having deleted the tuple" · "we replace the first locker's Xid with a new MultiXactId. Each MultiXact … comprises an array of Xids plus some flags bits for each". | 고침 |
| 2-summary.md:206 | 이해 | "파티션마다 LWLock을 둔다." → "파티션마다 LWLock(공유 메모리 구조를 지키려고 짧게 쥐는 가벼운 내부 락)을 둔다." | LWLock 이 풀이 없이 나왔다. lmgr `README`: "Lightweight locks (LWLocks). These locks are typically used to interlock access to datastructures in shared memory." | 고침 |
| 2-summary.md:51 | 문장 | "축소 단계에서 푼 쓰기 락 뒤의 값을 남이 읽었다." → "축소 단계에서 쓰기 락을 풀자 그 값을 남이 읽었다." | "푼 쓰기 락 뒤의 값"이 무엇을 가리키는지 한 번에 읽히지 않았다. 뜻은 그대로다. | 고침 |

- 사실: CMU L17(2PL 만으로 충돌 직렬화 가능 · 연쇄 중단 · strict 스케줄의 정의 · "Strong Strict 2PL (also known as Rigorous 2PL)" · 희생자 기준 · wait-die 와 wound-wait · "reuses the same timestamp"), PostgreSQL 17 13.3 의 테이블 락 여덟 모드와 거는 명령 · 행 락 네 모드 · "Once acquired, a lock is normally held until the end of the transaction" · "difficult to predict" · "the most restrictive mode" · "wait indefinitely", 19.11 의 `lock_timeout`, `lwlock.h` 의 `LOG2_NUM_LOCK_PARTITIONS 4`, lmgr `README` 의 fast path 와 soft · hard edge 와 "usually by aborting the detecting process' transaction", `deadlock.c` 의 `FindLockCycleRecurse`, MySQL 8.4 17.7.1 의 호환 표와 "Intention locks do not block anything except full table requests" · READ COMMITTED 의 "Record locks for nonmatching rows are released" · 17.7.5.2 의 "small transactions" · 200 · 1,000,000 · `innodb_table_locks = 1` 과 `autocommit = 0`, `lock0priv.h` 의 `lock_rec_t`(`page_id` · `n_bits`), Connector/J `MysqlErrorNumbers`(`ER_LOCK_WAIT_TIMEOUT` → 40001 "Overrides "HY000" due to Bug#16634180" · `ER_LOCK_NOWAIT` 3572 는 HY000), Spring `sql-error-codes.xml` 의 MySQL(1213 · 1205,3572) · PostgreSQL(40P01 · 55P03 · 40001) 코드가 글과 같다. 교착 실험의 시간(1000 ms · 190 ms)은 적힌 차례(A 1초 쉼 · B 0.3초 늦게 · 1.5초 쉼)로 손 계산해 맞았다.
- 문장 다듬기: 1줄(위 표).
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합과 검사

- 본 줄 수 2,161. 고침: 사실 0 · 질문정답 1 · 낡음 0 · 이해 8 · 문장 1. 제안 2 · 확인하지 못함 1. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(8 · 9 · 9 · 9 · 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK(첫 번은 `test_실제_요청_연결이_안_되면_열_번_뒤_실패한다` 하나가 잠드는 시간을 세는 자리에서 떨어졌고, 이어 세 번은 모두 통과했다 — 글과 무관하게 PC 가 바쁠 때 흔들리는 테스트다) · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 03 의 출처 대조로 바로잡은 것

| 파일:줄 | 처음 고친 글 → 바로잡은 글 | 근거 |
|---|---|---|
| 14 · 2-summary.md:101 | "한쪽이 읽은 것을 다른 쪽이 썼는데, …" → "한쪽이 읽은 것을 다른 쪽이 썼는데(읽은 범위에 새 행을 넣은 것도 든다), …" | 처음 글만 보면 이미 읽은 행을 고친 때만 rw 의존인 것처럼 읽힌다. 새 행을 넣어도 생긴다. `README-SSI`: "Inserting a new tuple creates a rw-conflict with any transaction holding a SIREAD lock on the entire relation." 같은 글 100줄("읽은 범위를 `SIRead` 술어 락으로 기록한다")과도 맞췄다. <https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/storage/lmgr/README-SSI> |

- 나머지 아홉 곳은 새로 받은 출처나 글 안의 절 · 링크와 대조했고 그대로 두었다.

### 다음 묶음이 알아야 할 것 (묶음 03 뒤)

- 11 ~ 15번은 문서 절 번호 · 기본값 · 인용이 모두 맞았다. 결함은 글 안의 가리킴말("아래 3절" · 링크 글자와 주소), 풀이 없이 나온 내부 용어(rw 의존 · MultiXact · LWLock · left-deep), 질문의 "왜"가 정답에만 있는 조각에서 나왔다. 16번부터도 이 셋을 먼저 본다.
- Spring 의 예외 번역 문장(14 · 15번)은 6.2.x 소스와 맞는다(`40001` → `CannotAcquireLockException` · 그 밖의 `40` → `PessimisticLockingFailureException` · `55P03` 은 표에 없음 · Connector/J 가 1205 를 `40001` 로 바꿈). 18 · 56번도 같은 문장을 쓰는지 대조만 하면 된다.
- 받아 둔 것: PostgreSQL 17 의 13장 전부 · lmgr `README` · `README-SSI` · `README.tuplock`, MySQL 8.4 의 17.7 절들, CMU 노트 12 · 15 · 16 · 17, Berenson 1995. 16(MVCC) · 17(OCC) · 18 · 19(WAL)에서 다시 쓸 수 있다. 동기화 스크립트 테스트가 한 번 떨어지면 다시 돌려 본다.

## 묶음 04 (2026-12-23 · 기준 `14564c83`)

이 다섯 주제에도 `4-study.md` 가 없다. 새로 받은 출처: CMU 15-445 Fall 2024 노트 18 · 19 · 20 · 21 과 Fall 2023 노트 17(원 주소가 막혀 웹 아카이브의 원문), Kung · Robinson 1981, PostgreSQL 17 의 9.27 · 19.5 · 19.6 · 25.1 · 25.3 · 27.6 · 28.1 ~ 28.6 · `pg_dump` · `pg_basebackup` · `pg_verifybackup` · `INSERT` 문서와 소스 `procarray.c` · `xlog.c` · `pg_combinebackup.c`, PostgreSQL 18 의 19.10, MySQL 8.4 의 17.6.4 · 17.6.5 · 17.7.2.4 · 17.8.9 · 17.18.2 · 9.1 · 9.5.2 · `mysqldump`(웹 아카이브의 원문), Hibernate ORM 6.6 사용자 가이드와 소스, Jakarta Persistence 3.1 · 3.2 의 `Version.java`, GitLab 2017 포스트모템. 받아 둔 원문은 저장소에 싣지 않았다.

### 16-mvcc

본 것: `2-summary.md` 319줄 · `1-question.md` 19줄 · `3-answer.md` 111줄(449줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:137 · 313 | 사실 | "오래 열린 트랜잭션 **하나**가 클러스터 전체의 cutoff를 붙잡는다." → "… 그 데이터베이스에 있는 모든 테이블의 cutoff를 붙잡는다(공유 카탈로그의 cutoff는 다른 데이터베이스의 트랜잭션도 붙잡는다)." 근거 목록에 소스 한 줄을 더했다 | 일반 테이블의 cutoff 는 같은 데이터베이스에 붙은 백엔드만 센다. `procarray.c` `ComputeXidHorizons`: `if (proc->databaseId == MyDatabaseId \|\| MyDatabaseId == InvalidOid \|\| (statusFlags & PROC_AFFECTS_ALL_HORIZONS) \|\| in_recovery) { h->data_oldest_nonremovable = TransactionIdOlder(h->data_oldest_nonremovable, xmin); }` · 주석 "Oldest xid for which deleted tuples need to be retained in normal user defined tables" · "This flag is used for hot standby feedback, which can't be tied to a specific database". <https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/storage/ipc/procarray.c> | 고침 |
| 2-summary.md:172 · 3-answer.md:86 | 이해 | 정리 글 "어느 XID든 앞의 약 20억 개는 과거, 뒤의 약 20억 개는 미래다" · 정답 "뒤로 약 20억은 과거, 앞으로 약 20억은 미래다" → 둘 다 "그보다 오래된 쪽 약 20억 … 과거, 새로운 쪽 약 20억 … 미래" | 같은 사실을 정리 글은 "앞 = 과거", 정답은 "뒤 = 과거"로 반대 낱말로 적었다. PostgreSQL 17 24.1.5: "for every normal XID, there are two billion XIDs that are “older” and two billion that are “newer”". <https://www.postgresql.org/docs/17/routine-vacuuming.html> | 고침 |
| 2-summary.md:123 | 낡음 | autovacuum 의 문턱 식(`50 + 0.2 × 행 수`) 뒤에 "PostgreSQL 18 부터는 이 값에 상한 `autovacuum_vacuum_max_threshold`(기본 1억)가 있다"를 한 줄로 덧붙이는 안. 글이 "PostgreSQL 17 기본"이라고 판을 적어 틀린 문장은 아니어서 고치지 않았다. | PostgreSQL 18 19.10.1: "Specifies the maximum number of updated or deleted tuples needed to trigger a VACUUM in any one table, i.e., a limit on the value calculated with autovacuum_vacuum_threshold and autovacuum_vacuum_scale_factor. The default is 100,000,000 tuples." <https://www.postgresql.org/docs/18/runtime-config-vacuum.html> | 제안 |

- 사실: CMU L19("writers do not block readers and readers do not block writers" · append-only · time-travel · delta · O2N · N2O · 튜플 단위와 트랜잭션 단위 GC), PostgreSQL 17 표 9.83 의 세 성분의 뜻, 24.1.2 의 일반 `VACUUM` 과 `VACUUM FULL`, 24.1.5 의 "two bits per transaction" · 4천만 경고와 3백만 거부 · 두 메시지 · 복구 절차(슈퍼유저 · `VACUUM FULL` 금지 · 단일 사용자 모드), 14 · 16판 문서의 옛 거부 문구, 19.6 `hot_standby_feedback`(off), 19.11 `vacuum_failsafe_age`(16억), 65.7 의 HOT 조건 둘과 "during normal operation, including SELECTs", F.23, 13.2.2 의 스냅샷 시점, MySQL 8.4 17.3(6바이트 `DB_TRX_ID` · 7바이트 `DB_ROLL_PTR` · insert undo 와 update undo), 17.7.2.3 의 Note, 17.8.9("usually less than a few thousand" · `mysqldump --single-transaction` · 자동 커밋을 끈 세션), pg_repack README 의 문장이 글과 같다. 스냅샷 `100:105:101,103` 의 판정 다섯은 표 9.83 의 규칙으로 다시 해 보아 맞았다.
- 실험 기록(pageinspect · `VACUUM VERBOSE` · History list length)은 다시 돌리지 못해 읽어서 맞춰 보았다(1만 행 갱신 → 20000 remain · 10000 dead, 2,000번 갱신 → 6 → 2008).
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0(낡음 제안 1) · 확인하지 못함 0.

### 17-occ-and-timestamp-ordering

본 것: `2-summary.md` 247줄 · `1-question.md` 19줄 · `3-answer.md` 107줄(373줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:115 · 244, 3-answer.md:58 | 낡음 | "허용 타입: Jakarta Persistence 기준 `int` … `java.sql.Timestamp`. Hibernate는 `Instant` 같은 날짜 타입도 허용한다." → "Jakarta Persistence 3.1(Hibernate 6.6이 따르는 판) 기준 … Jakarta Persistence 3.2부터는 표준에도 `java.time.Instant`·`java.time.LocalDateTime`이 들었다." 정답 6 도 같이 맞추고 근거 목록에 한 줄을 더했다 | 표준이 그 사이 바뀌었다. 3.1 의 `Version.java`: "… <code>long</code>, <code>Long</code>, <code>java.sql.Timestamp</code>." 3.2 의 `Version.java`: "{@code long}, {@link Long}, {@code java.sql.Timestamp}, {@link java.time.Instant}, {@link java.time.LocalDateTime}." Hibernate 6.6 가이드 11.1 의 문장("According to Jakarta Persistence, the valid types … java.sql.Timestamp. However, Hibernate allows you to use even Java 8 Date/Time types, such as Instant.")은 3.1 기준이다. <https://github.com/jakartaee/persistence/blob/3.2-3.2.0-RELEASE/api/src/main/java/jakarta/persistence/Version.java> | 고침 |
| 2-summary.md:239 | 이해 | 링크 글자 "api-design/03-stock-deduct" → "api-design/24-case-stock-deduct" | 링크가 가리키는 폴더는 `api-design/24-case-stock-deduct` 다(14번에서 고친 것과 같은 꼴). | 고침 |

- 사실: Kung · Robinson 1981 의 검증 조건 (1) ~ (3)("Ti completes its write phase before Tj starts its read phase" · "The write set of Ti does not intersect the read set of Tj, and Ti completes its write phase before Tj starts its write phase" · "… the read set or the write set of Tj, and Ti completes its read phase before Tj completes its read phase"), CMU Fall 2024 L18(세 단계 · 전방과 후방 검증 · 약점 넷 · "daylight savings" 와 카운터의 오버플로 · 읽기 전용과 서로 다른 데이터), Fall 2023 L17(읽기 · 쓰기 규칙 · Thomas Write Rule · "conflict serializable if it does not use Thomas Write Rule" · "no transaction ever waits" · 기아 · "not recoverable"), PostgreSQL 17 13.2.1 의 WHERE 재평가, Hibernate 6.6 가이드(예 458 · "forbidden" · "less reliable" · `update versioned`) · `StaleObjectStateException` 의 메시지 · `Statistics#getOptimisticFailureCount`, Spring 6.2.12 `HibernateJpaDialect`(두 예외 → `ObjectOptimisticLockingFailureException`)가 글과 같다.
- 질문 3 의 T/O 판정 셋과 토머스 규칙의 범위(`R-TS ≤ TS < W-TS`)는 Fall 2023 L17 의 규칙으로 손으로 다시 해 보아 맞았다. 실험 표의 비율(6605 ÷ 1600 ≈ 4.1 · 17.4 ÷ 4.1 ≈ 4.2 · 1398 ÷ 1600 ≈ 87%)도 맞다.
- 정답 6 의 "같은 시각 해상도 안의 두 갱신 … [?]"는 글이 스스로 확인하지 못했다고 적은 풀이다. 가이드에는 까닭이 없어 그대로 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 18-app-level-concurrency-patterns

본 것: `2-summary.md` 306줄 · `1-question.md` 19줄 · `3-answer.md` 116줄(441줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:30 · 251 · 287, 3-answer.md:108 | 이해 | "api-design 03" · "api-design 02" · 링크 글자 "api-design/03-stock-deduct" · "api-design/02-coupon-issue" → "api-design 24" · "api-design 23" · "api-design/24-case-stock-deduct" · "api-design/23-case-coupon-issue" | 가리키는 주제의 지금 번호는 24(재고 차감) · 23(쿠폰 발급)이고 링크 주소도 그렇다. `api-design/03` 은 다른 주제(`03-status-codes-for-apis`)다. | 고침 |
| 2-summary.md:77 | 사실 | "Spring 6 JDBC … SQLSTATE 23505, 또는 23000 + MySQL 1062)" → 끝에 "— 1062를 보는 것은 6.0.4부터다"를 더했다 | 묶음 02 에서 태그로 확인한 것과 같다(10번 표) — v6.0.3 의 번역기는 `"23505".equals(…)` 만 보고, `23000` 과 1062 를 보는 `indicatesDuplicateKey` 는 v6.0.4 부터 있다. 6.2.x: `return ("23505".equals(sqlState) \|\| ("23000".equals(sqlState) && DUPLICATE_KEY_ERROR_CODES.contains(errorCode)));` <https://github.com/spring-projects/spring-framework/issues/29699> | 고침 |
| 2-summary.md:136 | 질문정답 | (없음) → 줄 끝에 "PostgreSQL이라면 배제 제약(`EXCLUDE USING gist`)으로 겹치는 예약을 DB가 거부하게 할 수도 있다(로컬 재현 — 근거 목록)."를 더했다 | 정답 10 이 배제 제약을 해법으로 드는데 정리 글의 본문에는 없고 근거 목록의 재현 한 줄에만 있었다. | 고침 |

- 사실: PostgreSQL 17 13.2.1(커밋이면 갱신된 행에 WHERE 를 다시 평가 · 롤백이면 원래 행), INSERT 문서("guarantees an atomic INSERT or UPDATE outcome; provided there is no independent error, one of those two outcomes is guaranteed, even under high concurrency"), 부록 A 의 코드(23514 · 23P01 · 25P02 · 25P03), 13.5(23505 · 23P01 도 재시도할 수 있음), MySQL 8.4 15.2.7.2(1 · 2 · 0 과 `CLIENT_FOUND_ROWS` · "multiple unique indexes" · `VALUES()` deprecated), 17.7.1("Gap locks … can co-exist"), 17.7.2.4(`NOWAIT` · `SKIP LOCKED`), 17.20.5, CMU L18 의 index locking 과 gap lock, Spring 6.2.12 `HibernateJpaDialect`(`ConstraintViolationException` → `DataIntegrityViolationException`)가 글과 같다.
- Spring 의 40001 문장은 이 글에 없다(묶음 03 이 대조하라고 한 것 — 해당 없음).
- 실험 기록은 읽어서 맞춰 보았다(8세션 × 30번 = 240번 시도 · 재고 100 → 107 판매 · −7, 8 × 200 = 1600).
- DDIA 의 대목은 글이 스스로 단 출처라 다시 열지 않았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 19-wal-and-logging

본 것: `2-summary.md` 275줄 · `1-question.md` 19줄 · `3-answer.md` 116줄(410줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:200 | 질문정답 | "아카이브(`archive_command`) 실패도 WAL을 쌓는다." → 뒤에 "`pg_stat_archiver`의 `failed_count`·`last_failed_wal`로 확인한다."를 더했다 | 질문 8 이 원인 셋의 확인 쿼리를 묻는데 아카이브 실패를 보는 뷰는 정답 8 에만 있었다. PostgreSQL 17 27.2 `pg_stat_archiver`: "failed_count bigint — Number of failed attempts for archiving WAL files" · "last_failed_wal text". <https://www.postgresql.org/docs/17/monitoring-stats.html> | 고침 |
| 3-answer.md:97 | 문장 | "[?] — 서머리와 같이 1차 문서 문구는 확인하지 못했다." → "[?] — 정리 글과 같이 …" | 이 저장소는 그 파일을 "정리 글"이라 부른다. 뜻은 그대로다. | 고침 |
| 2-summary.md:227 · 3-answer.md:97 | 사실 | "`pg_wal` 안의 파일을 손으로 지우지 않는다 [?]" — 글이 스스로 확인하지 못했다고 적은 문장이다. PostgreSQL 17 의 28장 · 25.3 · 27.6 을 찾아보았으나 이 문장을 그대로 적은 대목을 찾지 못했다. | 그대로 두었다. | 확인하지 못함 |
| 2-summary.md:213 | 사실 | "회전 디스크인데 fsync가 비정상적으로 빠르면 캐시가 거짓말하는 것을 의심한다 [?]" — `pg_test_fsync` 문서를 열지 않았다. | 그대로 두었다. | 확인하지 못함 |

- 사실: CMU L20(steal · force 의 뜻 · "WAL is an example of a STEAL + NO-FORCE system" · "fastest runtime performance" · group commit · 체크포인트의 맞바꿈), PostgreSQL 17 의 장 번호(27.6.2 · 28.1 ~ 28.6 · 19.5 · 표 27.9), 28.1("Avoid disk controllers that have non-battery-backed write caches" · "many of these do not honor cache flush commands by default" · diskchecker), 19.5(`full_page_writes` · `commit_delay` 와 `commit_siblings` 5 · `checkpoint_timeout` 5min · `checkpoint_completion_target` 0.9 · `max_wal_size` "This is a soft limit …" · `wal_skip_threshold` 2MB), 27.6.2("A filled data disk will not result in data corruption" · "database server panic and consequent shutdown might occur"), 표 27.9(`WalSync` "Waiting for a WAL file to reach durable storage" · `WalWrite`), `bufmgr.c` 의 주석, `xlog.c` 의 `ereport(PANIC, … "could not write to log file \"%s\" at offset %u, length %zu: %m")` 와 `"could not write to file \"%s\": %m"`(ERROR), MySQL 8.4 17.6.5("ever-increasing LSN value" · "truncated as the checkpoint progresses" · `#innodb_redo`), 17.18.2("three or four times" · "You cannot cancel transactions that are being rolled back"), 17.14(0 · 1 · 2 의 뜻 · "once per second" 의 한계), 19.1.6.4 의 `sync_binlog`("only in a prepared state")가 글과 같다.
- 실험 표는 손으로 다시 나눠 보았다(7,312 ÷ 1,830 ≈ 4.0 · 35,411 ÷ 1,461 ≈ 24 · 5초에 1,737 커밋 ≈ 348 TPS).
- 문장 다듬기: 1줄(위 표).
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 2.

### 20-backup-and-pitr

본 것: `2-summary.md` 331줄 · `1-question.md` 19줄 · `3-answer.md` 93줄(443줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:294 · 327 | 사실 | "결합 단계에서 참조 백업을 찾지 못한다는 오류가 난다 [?] — 정확한 메시지는 확인하지 못했다." → "`pg_combinebackup`은 넘겨받은 백업들이 한 사슬인지 검사하고 아니면 오류로 끝난다. 맨 앞 백업이 전체 백업이 아니면 `… is an incremental backup, but the first backup should be a full backup`, 뒤 증분이 기대는 LSN에서 시작한 백업이 바로 앞에 없으면(사슬 중간이 빠지면) `… starts at LSN …, but expected …`이다(소스의 문구 — 이 환경에서 돌려 보지는 않았다)." 근거 목록에 소스 한 줄을 더했다 | `pg_combinebackup.c`: `if (i == 0 && previous_tli != 0) pg_fatal("backup at \"%s\" is an incremental backup, but the first backup should be a full backup", …)` · `if (i < n_backups - 1 && start_lsn != check_lsn) pg_fatal("backup at \"%s\" starts at LSN %X/%X, but expected %X/%X", …)`. <https://github.com/postgres/postgres/blob/REL_17_STABLE/src/bin/pg_combinebackup/pg_combinebackup.c> | 고침 |
| 2-summary.md:29 | 질문정답 | "9.6 서버에 9.2 `pg_dump`를 써서 오류로 끝났고," → "백업 작업이 DB 서버가 아닌 앱 서버에서 돌았는데, 거기에는 데이터 디렉터리가 없어 패키지가 기본값인 9.2 `pg_dump`를 골랐다. 서버는 9.6이라 덤프가 매번 오류로 끝났고," | 질문 9 가 원인 사슬을 묻는데 사슬의 첫 두 고리(앱 서버 · 기본값 9.2)는 정답 9 에만 있었다. 포스트모템: "The pg_dump procedure was executed on a regular application server, not the database server. As a result there is no PostgreSQL data directory present on these servers, thus Omnibus defaults to PostgreSQL 9.2." <https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/> | 고침 |
| 2-summary.md:302 | 이해 | "원본 §6 "백업 — 복제와 다르다"([05-ha-topology.md](…))와 같은 결론이다." → "systems/server-design의 [05-ha-topology.md](…) 6절 "백업 — 복제와 다르다"와 같은 결론이다." | "원본"이 무엇인지 글에 없다. 가리키는 글은 `systems/server-design/05-ha-topology.md` 이고 그 6절의 제목이 "백업 — 복제와 다르다"다. | 고침 |
| 2-summary.md:176 | 문장 | "관계 파일도 **일부만** 바뀐 블록짜리 증분 파일로 바뀐다" → "관계 파일도 전부가 아니라 **일부만** 증분 파일(바뀐 블록만 담은 작은 파일)로 바뀐다" | "일부만"이 "바뀐 블록"에 걸리는지 "바뀐다"에 걸리는지 갈렸다. PostgreSQL 17 25.3.3: "some relation files may be replaced by smaller incremental files which contain only the blocks which have been changed since the earlier backup". | 고침 |
| 3-answer.md:61 | 사실 | 정답 6 의 "DROP 커밋(22:17:58.783) 직전 80ms 안에 다른 트랜잭션의 커밋이 셋(.705·.717·.720)" — 정리 글의 `pg_waldump` 발췌에는 .682 와 .783 두 커밋만 있다(가운데는 "…"로 줄였다). 어긋나지는 않으나 실험을 다시 돌리지 못해 셋의 시각을 가리지 못했다. | 실험 기록이라 고치지 않았다. | 확인하지 못함 |

- 사실: PostgreSQL 17 25.1(`pg_dumpall --globals-only`), 25.3.1("return zero exit status if and only if it succeeds" · "will remove or recycle it" · "try again periodically until it succeeds" · "refuse to overwrite any pre-existing archive file" · "GNU cp will return status zero when -i is used and the target file already exists"), 25.3.3("non-relation files will be included in their entirety" · "no built-in mechanism to figure out which backups are still needed"), 25.3.5 의 복원 차례와 `recovery.signal`, 25.3.6, 19.5.6("At most one of …" · `pause` 와 `hot_standby` · "change the recovery target settings to a later target" · "the server will shut down with a fatal error"), 19.5.7(`summarize_wal`), 28.5(`archive_timeout` 을 조정하라는 문장), 27.2("it is not safe to assume that all files older than last_archived_wal have also been successfully archived"), `pg_dump`(`ACCESS SHARE` · "it will refuse to even try"), `pg_basebackup`(기본 CRC32C · SHA 는 변조 확인용 · "incremental backup (--incremental) only works with server version 17 and later"), `pg_verifybackup`("you should still perform test restores"), MySQL 8.4 `mysqldump`(REPEATABLE READ 와 `START TRANSACTION` · `ALTER` 등 다섯 문장 · `READ LOCAL` · "only for a short time at the beginning of the dump" · "may get stalled"), 9.1("Physical backup methods are faster than logical" · "Output is more compact" · MySQL Enterprise Backup), 9.5.2 의 제목, GitLab 포스트모템(약 300 GB · 17:20 UTC 의 LVM 스냅숏 · 서두의 "17:20 and 00:00 UTC" 와 뒤의 "17:20 UTC and 23:30 UTC" · 절차 넷 · DMARC · Azure 스냅숏이 DB 서버에는 꺼져 있었음 · "primarily used for failover purposes and not for disaster recovery")가 글과 같다.
- 실험 기록(`pg_waldump` · 락 대기열 · `SHOW BINLOG EVENTS`)은 다시 돌리지 못해 읽어서 맞춰 보았다(멈출 위치 94423109 = 직전 `Xid` 의 끝).
- 문장 다듬기: 1줄(위 표).
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 04 의 합과 검사

- 본 줄 수 2,116. 고침: 사실 3 · 질문정답 3 · 낡음 1 · 이해 4 · 문장 2. 제안 1(낡음) · 확인하지 못함 3. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(다섯 모두 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 04 의 출처 대조로 바로잡은 것

| 파일:줄 | 처음 고친 글 → 바로잡은 글 | 근거 |
|---|---|---|
| 16 · 2-summary.md:313 | "같은 데이터베이스에 붙은 백엔드와 `hot_standby_feedback`만 센다" → "백엔드 가운데서는 같은 데이터베이스에 붙은 것만 세고, `hot_standby_feedback`과 복제 슬롯의 `xmin`은 데이터베이스와 상관없이 센다" | "만"이 복제 슬롯을 빠뜨려 같은 글 139줄(cutoff 를 붙잡는 것에 복제 슬롯이 든다)과 어긋났다. `ComputeXidHorizons` 는 백엔드를 다 센 뒤 `h->data_oldest_nonremovable = TransactionIdOlder(h->data_oldest_nonremovable, h->slot_xmin);` 을 한다. <https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/storage/ipc/procarray.c> |
| 18 · 2-summary.md:77 | "1062를 보는 것은 6.0.4부터다" → "23505는 6.0.3부터, 1062는 6.0.4부터 본다. 그 전 6.0.x는 상위 타입 `DataIntegrityViolationException`" | 처음 글만 보면 23505 는 6.0.0 부터 되는 것처럼 읽힌다. 태그 v6.0.2 의 `SQLStateSQLExceptionTranslator.java` · `SQLExceptionSubclassTranslator.java` 에는 `DuplicateKeyException` 이 없고, v6.0.3 은 `"23505".equals(…)` 만, v6.0.4 는 `indicatesDuplicateKey` 로 1062 까지 본다. |

- 위 20번 표의 GitLab 포스트모템 인용에서 빠진 낱말("PostgreSQL data directory")을 원문대로 채웠다. 나머지 고친 곳은 새로 받은 출처나 글 안의 링크와 대조했고 그대로 두었다.

### 다른 영역에 알릴 것 (묶음 04)

- 링크 글자 "api-design/03-stock-deduct" · "api-design/02-coupon-issue"(옛 번호)가 다른 영역에도 남아 있다 — `os/19-deadlock` · `os/20-concurrency-bugs` · `domain-modeling/advanced/11-stock-reservation` · `domain-modeling/advanced/02-promotion` · `domain-modeling/basic/13-inventory` · `15-coupon` · `16-promo-code`, 그리고 이 영역의 `52-offline-concurrency-patterns`. 주소는 맞고 글자만 옛 번호다.
- `api-design/23-case-coupon-issue` 와 `24-case-stock-deduct` 의 정리 글 끝에 원본 과제의 저장소 밖 절대 경로가 적혀 있다(공개 저장소).

### 다음 묶음이 알아야 할 것 (묶음 04 뒤)

- 16 ~ 20번도 문서의 절 번호 · 기본값 · 인용은 거의 다 맞았다. 결함은 (가) 옛 번호로 남은 가리킴말("api-design 03" · "원본 §6"), (나) 질문이 묻는 것의 한 조각이 정답에만 있는 곳, (다) 글이 `[?]` 로 남긴 문장 가운데 소스에서 문구를 찾을 수 있는 것, (라) 범위를 넓게 적은 한 낱말("클러스터 전체")에서 나왔다. `[?]` 는 이 저장소의 약속(확인하지 못한 주장의 표시)이니 지우지 말고, 출처를 찾았을 때만 문장으로 바꾼다.
- Hibernate 6.6 가이드가 "Jakarta Persistence 에 따르면"이라고 적은 문장은 3.1 기준이다. 3.2(Hibernate 7)에서 달라진 것이 있는지 24 · 52번에서 같은 문장을 보면 `Version.java` 처럼 표준의 소스와 맞춰 본다.
- 받아 둔 것: CMU 노트 18 ~ 21 · Fall 2023 17, PostgreSQL 17 의 WAL · 백업 장 전부와 `procarray.c` · `xlog.c` · `pg_combinebackup.c`, MySQL 8.4 의 redo · doublewrite · purge · 복구 · `mysqldump` · PITR 절, Hibernate 6.6 가이드 전문, GitLab 포스트모템. 21(복제 전 주제) · 32 · 42 · 57번에서 다시 쓸 수 있다. 웹 아카이브에서 받은 MySQL 문서는 gzip 으로 올 때가 있다 — 풀고 본다.
