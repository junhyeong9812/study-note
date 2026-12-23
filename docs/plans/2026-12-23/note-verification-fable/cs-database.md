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

## 묶음 05 (2026-12-23 · 기준 `0e33505e`)

이 다섯 주제에도 `4-study.md` 가 없다. 새로 받은 출처: HikariCP 6.3.0 태그의 README · `HikariPool.java` · `HikariConfig.java` · `PoolBase.java` · `ConcurrentBag.java` · `ProxyLeakTask.java` · `MicrometerMetricsTracker.java` 와 위키 "About Pool Sizing", PostgreSQL 17 의 19.3 · 50.2 · 53.2 문서와 소스 `proc.c` · `postgres.c` · `timeout.c` · `errcodes.txt`, MySQL 8.4 의 7.1.12.1 · B.3.2.5 · 15.3.3 과 Connector/J 의 네트워크 속성(원 주소가 막혀 웹 아카이브의 원문), node-postgres 의 `pool.mdx` · `client.mdx` · `transactions.mdx` 와 `pg-pool/index.js`, PgBouncer 기능 표, pgjdbc `use.md`, Spring Framework 6.2.x 와 main 의 트랜잭션 문서(adoc) · `JpaTransactionManager.java` · `HibernateJpaDialect.java` · `HibernateJpaVendorAdapter.java` · `DataSourceUtils.java` · `Transactional.java` · `TransactionSynchronization.java` · `AbstractPlatformTransactionManager.java` · `TransactionalEventListener.java` · `LazyConnectionDataSourceProxy.java`, Spring Boot 1.5.x · 2.0.x 의 `DataSourceBuilder.java` 와 3.5.x 의 `JpaBaseConfiguration.java`, Hibernate ORM 6.6 의 `StatefulPersistenceContext.java` · `NativeQueryImpl.java` · `QueryLogging.java` · `StatementPreparerImpl.java`, Jakarta Persistence 3.1 의 연관 어노테이션 넷과 명세, Fowler 카탈로그의 일곱 쪽, Rails 가이드, TypeORM 문서, Spring Data JPA `query-methods.adoc`, JDK 21 `ForkJoinTask.java`. 받아 둔 원문은 저장소에 싣지 않았다.

### 21-connection-pooling

본 것: `2-summary.md` 326줄 · `1-question.md` 19줄 · `3-answer.md` 90줄(435줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:72 | 이해 | "DB 쪽 세션이 적은데 풀이 비었다면 누수다." → "DB에서 보면 세션이 거의 다 `idle`인데(하는 일이 없는데) 풀은 전부 `active`라면 누수다." | 질문 8 의 로그는 `total=10, active=10` 이다. 풀이 연 커넥션 열 개는 반납되지 않았어도 DB 에 세션으로 그대로 있으니 "세션이 적다"로는 누수를 가릴 수 없다. 누수된 커넥션은 일을 하지 않아 DB 에서는 `idle` 로 보이고(트랜잭션을 연 채면 2번 항목의 `idle in transaction`), 풀은 빌려 준 것으로 센다. | 고침 |
| 2-summary.md:155 | 이해 | `setConnectionTimeout(0)` 풀이 줄이 위키의 최소 크기 식과 `Tn` · `Cm` 풀이 사이에 끼어 있었다 → 바로 위의 재현 줄 아래로 옮겼다(글자는 그대로) | 식(`Tn × (Cm − 1) + 1`) 바로 아래 줄이 식의 기호 풀이가 아니어서 `Tn` · `Cm` 풀이가 식과 떨어졌다. | 고침 |
| 2-summary.md:56 | 문장 | "풀 2개, `connectionTimeout` 1000ms" → "풀 크기 2, …" | 풀이 둘이라는 뜻으로 읽힌다. 출력은 `total=2` 인 풀 하나다. | 고침 |

- 사실: HikariCP 6.3.0 README(`connectionTimeout` 30000 · 최소 250 · `keepaliveTime` 120000 과 "must be less than the `maxLifetime`" · `maxLifetime` 1800000 과 "several seconds shorter than any database or infrastructure imposed connection time limit" · 최소 30000 · "An in-use connection will never be retired" · `minimumIdle` 을 두지 말라는 권고 · `validationTimeout` 5000 과 "must be less than the `connectionTimeout`" · `leakDetectionThreshold` 0 과 2000), `HikariPool.java`(`aliveBypassWindowMs` 500 · `lifeTimeVarianceFactor` 4 와 주석 "default variance upto 25% of the maxLifetime" · 시간 초과 메시지 · `recycle()` 의 `isMarkedEvicted`), `HikariConfig.java`(0 → `Integer.MAX_VALUE` · 250 미만 거부), `ConcurrentBag.java`(`threadList` → `sharedList` 의 CAS → `handoffQueue.poll` · 상태 값 넷 · 머리 주석의 "superior performance to LinkedBlockingQueue"), `ProxyLeakTask.java` 의 경고 문구, 마이크로미터 지표 이름 여섯, 위키("provided by the PostgreSQL project as a starting point" · `((core_count * 2) + effective_spindle_count)` · "9 = ((4 * 2) + 1)" · "there hasn't been any analysis so far regarding how well the formula works with SSDs" · "Axiom: You want a small pool, saturated with threads waiting for connections" · `Tn × (Cm − 1) + 1` 과 8 · 3 → 17 · "not necessarily the optimal pool size, but the minimum required to avoid deadlock"), PostgreSQL 17 50.2("process per user" · postmaster), 19.3.1("typically 100" · 예약 3 과 0 · "can only be set at server start" · "including shared memory"), `postinit.c` 와 `proc.c` 의 두 `FATAL` 문구와 `ERRCODE_TOO_MANY_CONNECTIONS`, MySQL 8.4 7.1.12.1(연결마다 전용 스레드) · B.3.2.5(`max_connections + 1` 과 `CONNECTION_ADMIN`), node-postgres(`max` 10 · `idleTimeoutMillis` 10000 · `connectionTimeoutMillis` 0 · `maxLifetimeSeconds` · `pg-pool/index.js` 의 `if (!this.options.connectionTimeoutMillis) { this._pendingQueue.push(…) }` 와 "timeout exceeded when trying to connect"), PgBouncer 기능 표(`SET/RESET` 과 세션 수준 advisory lock 이 transaction 모드에서 "Never"), Spring Boot 의 기본 풀(1.5.x `DataSourceBuilder` 는 Tomcat 풀이 첫째, 2.0.x 는 Hikari 가 첫째), Spring 의 "Could not open JDBC Connection for transaction"이 글과 같다.
- 계산: 400 × 0.020 = 8 · 400 × 0.060 = 24 · 97 − 7 = 90 · 90 ÷ 12 = 7.5 → 7 · 2³¹ ms ≈ 24.86일. 정답 9 의 "97번째를 넘기는 순간"은 `postinit.c` 의 검사(자기 자리를 잡은 뒤 남은 자리가 3보다 적으면 거부)로 따져 보아 맞다.
- 실험 기록(풀 고갈 · 풀 교착 · `wait_timeout`)은 다시 돌리지 못해 읽어서 맞춰 보았다. `waiting=0` 은 시간이 다 된 스레드가 대기 수에서 먼저 빠진 뒤 메시지를 만들기 때문이다(`ConcurrentBag.borrow` 의 `finally`).
- 문장 다듬기: 1줄(위 표).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 22-database-side-timeouts

본 것: `2-summary.md` 343줄 · `1-question.md` 19줄 · `3-answer.md` 111줄(473줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:179 | 이해 | "이 절 §2의 "주인 잃은 쿼리"가 쌓인다." → "§2에서 본 쿼리, 곧 클라이언트는 떠났는데 서버에서 계속 도는 "주인 잃은 쿼리"가 쌓인다." | "주인 잃은 쿼리"라는 말은 §2 에 없고 정답 10 의 제목에만 있다. 따옴표로 가리킨 말을 풀어 적었다. | 고침 |
| 2-summary.md:313 | 이해 | "`maxLifetime` < 경로상 가장 짧은 idle 한도." → 뒤에 "21번이 적은 대로 idle 한도는 `keepaliveTime`을 그보다 짧게 두어도 피할 수 있고, `maxLifetime`으로 맞추는 쪽이 더 보수적이다."를 더했다 | 이 장애는 "21 §장애 4 와 같다"고 적는데 21번의 대처는 `keepaliveTime` 이 먼저이고 `maxLifetime` 은 "더 보수적인 방법"이다. HikariCP README: `keepaliveTime` — "in order to prevent it from being timed out by the database or network infrastructure". <https://github.com/brettwooldridge/HikariCP> | 고침 |

- 사실: PostgreSQL 17 19.11.1(`statement_timeout` "from the time a command arrives at the server until it is completed" · 넷 모두 "A value of zero (the default) disables" · "not recommended because it would affect all sessions" 셋 · `lock_timeout` "applies separately to each lock acquisition attempt" · "rather pointless" · `transaction_timeout` "shorter or equal … the longer timeout is ignored" · "Prepared transactions are not subject to this timeout" · `idle_in_transaction_session_timeout` 의 두 쓰임), 19.3.1 `client_connection_check_interval`("polling the socket" · 기본 0 · "Linux, macOS, illumos and the BSD family" · TCP keepalive 를 함께 맞추라는 문단), 53.2.8(새 연결 · PID 와 비밀 키 · "no direct way to tell whether a cancel request has succeeded"), `postgres.c` 의 메시지 여섯과 `errcodes.txt`(25P03 · 25P04 · 55P03 · 57014 · 57P05), `timeout.c`("Routines to multiplex SIGALRM interrupts for multiple timeout reasons" · "List of active timeouts ordered by their fin_time and priority"), lmgr `README`(규칙 1 "does not conflict with any existing or waiting lock request" · 깨우는 조건 (a)(b) · "Rule (b) ensures that conflicting requests are granted in order of arrival" · soft edge), MySQL 8.4(`max_execution_time` "applies to read-only SELECT statements" · "ignored for SELECT statements in stored programs" · `SET_VAR` Yes, `innodb_lock_wait_timeout` 50 · `SET_VAR` No · "the current statement is rolled back (not the entire transaction)" · `--innodb-rollback-on-timeout` · "does not apply to waits for table locks", `lock_wait_timeout` 31536000, 15.3.3), pgjdbc(`socketTimeout` 초 · 기본 0 · `cancelSignalTimeout` 10 · "sent out of band over its own connection"), Connector/J(`socketTimeout` 밀리초 · 기본 0), node-postgres 의 `Client` 설정 주석 넷, Spring 6.2.x `DataSourceUtils.applyTimeout`(`stmt.setQueryTimeout(holder.getTimeToLiveInSeconds())`) · `HibernateJpaDialect`(`session.getTransaction().setTimeout`), Hibernate 6.6 `StatementPreparerImpl.setStatementTimeout`, PgBouncer 기능 표가 글과 같다.
- 실험 기록(소켓 타임아웃과 쿼리 타임아웃 · 락 대기열 · 25P03 · 1205)은 다시 돌리지 못해 읽어서 맞춰 보았다. 정리 글 · 정답의 수치(2023ms · 2013ms · 2047ms · pid)는 서로 어긋나지 않는다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 23-orm-and-n-plus-one

본 것: `2-summary.md` 265줄 · `1-question.md` 18줄 · `3-answer.md` 70줄(353줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:5 · 68 | 이해 | "(원고 §1)" → "(원고 [jpa.md](…) §1 — 아래의 "원고 §N"은 모두 이 글의 절이다)" · "원본 [jpa.md]" → "원고 [jpa.md]" | "원고"가 어느 글인지는 맨 끝 절에 가서야 나오고, 같은 글을 한 곳은 "원본"이라 불렀다. 가리키는 글은 `engineering/data-access/jpa.md` 이고 §1 · §2 · §4 · §5 의 제목이 글과 맞는다. | 고침 |
| 2-summary.md:64 ~ 67 | 이해 | "flush가 일어나는 때는 셋이다" 아래 목록이 넷이었다 → 넷째 줄("겹치지 않는 테이블을 조회하면 flush하지 않는다")을 둘째 줄(겹치는 JPQL/HQL 쿼리 직전) 뒤로 붙이고 절 번호 7.1.2 를 적었다 | 넷째 줄은 flush 가 일어나는 때가 아니라 둘째의 단서다. Hibernate 6.6 가이드 7.1.2: "The reason why the Advertisement entity query didn’t trigger a flush is that there’s no overlapping between the Advertisement and the Person tables". | 고침 |

- 사실: Hibernate 6.6 가이드 6.2.2("walk every entity associated with the persistence context" · "a performance-inhibiting approach" · 바이트코드 강화), 7.1 의 세 절과 예 441 ~ 443, 16.3.7("Read-only entities are skipped by the dirty checking mechanism"), "As of Hibernate 6, duplicate results arising from the use of join fetch are automatically removed by Hibernate in memory", "must retrieve all matching results from the database and apply the limit in memory", A.17.4(기본 false), "The effect of an update or delete statement is not reflected in the persistence context …" 와 "It is the responsibility of the application …", "fetch all the required associations prior to closing the Persistence Context", 소스 `StatefulPersistenceContext`(`private HashMap<EntityKey, EntityHolderImpl> entitiesByKey;`) · `QueryLogging`(`"firstResult/maxResults specified with collection fetch; applying in memory", id = 90003004`), Jakarta Persistence 3.1 의 `fetch()` 기본값 넷, Spring 6.2.x `HibernateJpaVendorAdapter`(`jpaProperties.put(AvailableSettings.CONNECTION_HANDLING, PhysicalConnectionHandlingMode.DELAYED_ACQUISITION_AND_HOLD)` · JTA 는 제외), Spring Boot 3.5.x `JpaBaseConfiguration`(`@ConditionalOnBooleanProperty(name = "spring.jpa.open-in-view", matchIfMissing = true)`)이 글과 같다.
- 네이티브 SQL 의 flush(2-summary.md:67): 가이드 7.1.3 의 글은 "by default, the Session API will trigger a flush automatically when executing a native query"인데 바로 아래 예 442 는 flush 되지 않는 것을 보이고 "To flush the Session, the query must use a synchronization"이라고 적어 가이드 안에서 서로 어긋난다. 정리 글은 예 쪽을 따랐고 소스와 맞다 — `NativeQueryImpl.shouldFlush`: `if ( effectiveFlushMode == FlushMode.AUTO ) { return getSession().getFactory().getSessionFactoryOptions().isJpaBootstrap(); }`. 고치지 않았다.
- 계산: 1 + 100 = 101 · 1 + ⌈100 ÷ 30⌉ = 5 · 100 × 5 = 500행 · 1 + ⌈5 ÷ 2⌉ = 4.
- 실험 기록(문장 수 6 → 2 → 1 · EAGER 의 추가 5문장 · HHH90003004)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 24-transaction-boundaries-in-app-code

본 것: `2-summary.md` 367줄 · `1-question.md` 19줄 · `3-answer.md` 87줄(473줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:179 | 사실 | "`HibernateJpaDialect.prepareFlushMode`가 readOnly면 `FlushMode.MANUAL`로 바꾸고, 트랜잭션 로컬 EntityManager면 `session.setDefaultReadOnly(true)`를 부른다." → "`prepareFlushMode`가 readOnly면 `FlushMode.MANUAL`로 바꾼다. 이것을 부르는 `beginTransaction`은 트랜잭션 로컬 EntityManager이고 readOnly면 `session.setDefaultReadOnly(true)`도 부른다." | `setDefaultReadOnly` 를 부르는 곳은 `prepareFlushMode` 가 아니라 `beginTransaction` 이다. Spring 6.2.x: `FlushMode previousFlushMode = prepareFlushMode(session, definition.isReadOnly()); if (definition instanceof ResourceTransactionDefinition rtd && rtd.isLocalResource()) { previousFlushMode = null; if (definition.isReadOnly()) { session.setDefaultReadOnly(true); } }`. <https://github.com/spring-projects/spring-framework/blob/6.2.x/spring-orm/src/main/java/org/springframework/orm/jpa/vendor/HibernateJpaDialect.java> | 고침 |
| 3-answer.md:66 ~ 70 | 질문정답 | 질문 8 은 "두 가지 주의점"을 묻는데 정답의 주의점이 셋이었다 → "트랜잭션이 없으면 호출되지 않는다"를 동작 쪽으로 옮기고 주의점을 `afterCommit` javadoc 의 둘로 맞췄다 | 정리 글 198줄이 "주의 둘(`TransactionSynchronization.afterCommit` javadoc)"로 자원이 묶여 있음과 예외의 전파를 들고, 트랜잭션이 없을 때의 동작은 그 앞줄에서 따로 적는다. javadoc: "Use PROPAGATION_REQUIRES_NEW for any transactional operation that is called from here" · "will be propagated to the caller". | 고침 |

- 사실: Spring 6.2.x 문서 "Using @Transactional"("only external method calls coming in through the proxy are intercepted" · `@PostConstruct` · "Consider using AspectJ mode" · "merely metadata"), "Rolling Back"("only in the case of runtime, unchecked exceptions" · Vavr `Try` · "As of Spring Framework 6.1 … `CompletableFuture` (and general `Future`) return values … exceptionally completed at the time of being returned"), "Transaction Propagation"("silently ignoring the local isolation level, timeout value, or read-only flag" · `validateExistingTransaction` · `UnexpectedRollbackException` 의 취지 · "exceeding the number of concurrent threads by at least 1" · NESTED 와 JDBC savepoints), "Transaction-bound Events"(phase 넷 · "the listener is not invoked at all" · `fallbackExecution`), 반응형의 Reactor context, javadoc(`readOnly` "just serves as a hint … not necessarily cause failure of write access attempts … silently ignore the hint" · `afterCommit` · `setEnforceReadOnly` 의 "SET TRANSACTION READ ONLY" · `LazyConnectionDataSourceProxy` "not until first creation of a Statement"), `JpaTransactionManager`(6.2.x 는 `setNestedTransactionAllowed(true)` 와 "defaults to "true" but should rather be "false" … As of Spring Framework 7.0, the default will be "false"", main 은 "defaults to "false"" 이고 생성자의 그 줄이 없다), `HibernateJpaDialect.beginTransaction` 의 `prepareConnection` 과 `ON_CLOSE` 조건, `AbstractPlatformTransactionManager` 의 로그와 예외 문구 다섯, pgjdbc `readOnlyMode`(기본 `transaction` · "sending `BEGIN READ ONLY`"), node-postgres "Transactions"("You must use the same client instance for all statements within a transaction … Do not use transactions with the pool.query method"), JDK 21 `ForkJoinTask.invoke()`("Commences performing this task, awaits its completion if necessary")가 글과 같다.
- 계산: 20 × (2 − 1) + 1 = 21.
- 실험 기록(프록시 클래스 이름 · 자기 호출 · 롤백 규칙 · 55P03 · 풀 고갈)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-data-source-patterns

본 것: `2-summary.md` 281줄 · `1-question.md` 18줄 · `3-answer.md` 78줄(377줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:208 | 질문정답 | (없음) → 선택지 (b) `orm.xml` 아래에 "→ 대신 XML을 따로 유지해야 하고, 이름을 바꿀 때 리팩터링 도구가 덜 돕는다"를 더했다 | 질문 8 이 선택지 셋의 "각각의 비용"을 묻는데 (a) · (c)의 비용만 정리 글에 있고 (b)의 비용은 정답 8 에만 있었다. | 고침 |
| 2-summary.md:116 | 이해 | 표의 "DB 없이 규칙 테스트" 칸 "스크립트를 목(mock)으로" → "게이트웨이를 목(mock)으로 바꾸면 된다" | 게이트웨이 구조에서 규칙은 스크립트에 있고 DB 를 아는 것은 게이트웨이다. 규칙을 DB 없이 돌리려면 바꿔 끼울 것은 게이트웨이다. | 고침 |
| 3-answer.md:22 | 문장 | 정답 3 의 첫 줄에서 "테스트가 느려지고, 데이터 준비가 필요하다."가 단서 문장(규칙과 저장을 나누면 따로 테스트할 수 있다) 뒤에 있었다 → 앞 문장(DB 가 필요하다) 바로 뒤로 옮겼다 | 단서 뒤에 오면 "나눠 두어도 느려진다"로 읽힌다. 낱말은 그대로다. | 고침 |
| 2-summary.md (동작·원리 · 적용) | 구조 | 이 주제에는 `### 실험: …` 절이 없다. 쿼리 객체의 `toSql` 을 돌린 출력(정답 6 이 "로컬에서 Java 21로 실행해 확인"이라고 적은 것)을 라벨을 붙여 실험 절로 싣는 안 | `cs/README.md` 3절 "편마다 실행으로 보일 수 있는 핵심 주장을 1개 이상 싣는다". 절을 더하는 일이라 고치지 않았다. | 제안 |

- 사실: Fowler 카탈로그의 일곱 쪽(Table Data Gateway "One instance handles all the rows in the table" · "Mixing SQL in application logic can cause several problems …" · Row Data Gateway "Testing is awkward too since, if your in-memory objects are tied to a database, tests are slower to run" · Active Record "the most obvious approach" · Data Mapper "keeping them independent of each other and the mapper itself" · "needn't know even that there's a database present" · Metadata Mapping "a simple tabular form" · Query Object "an interpreter" · Repository "acting like an in-memory domain object collection" · "one-way dependency" · 쪽마다의 장 번호 10 · 13), Jakarta Persistence 3.1 명세의 6장 Criteria API · 12장 XML Object/Relational Mapping Descriptor, Rails 가이드("The Active Record pattern is described by Martin Fowler in the book …"), TypeORM("In TypeORM you can use both the Active Record and the Data Mapper patterns" · `BaseEntity`), Spring Data JPA("the method name parser does not support the keyword one wants to use or the method name would get unnecessarily ugly" · 이름 있는 쿼리 · `@Query`), 원고 `spring-data-jdbc.md` §6 의 제목과 `comparison.md` 의 "그래프 저장이냐 조건부 상태 전이냐"가 글과 같다.
- 코드 예: `toSql` 은 이 PC 의 JDK(8)로 돌리지 못해 같은 재귀를 Python 으로 옮겨 돌렸다 — `status = ? AND (amount > ? OR vip = ?)` · `[PAID, 1000, true]` 로 글과 같다. 왼쪽이 `Or` 인 트리로도 돌려 괄호가 붙는 것을 보았다(`(a = ? OR b = ?) AND c = ? AND d = ?`).
- 문장 다듬기: 1줄(위 표).
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 05 의 합과 검사

- 본 줄 수 2,111. 고침: 사실 1 · 질문정답 2 · 낡음 0 · 이해 7 · 문장 2. 제안 1(구조) · 확인하지 못함 0. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 9 · 10 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 05 의 출처 대조로 바로잡은 것

| 파일:줄 | 처음 고친 글 → 바로잡은 글 | 근거 |
|---|---|---|
| 21 · 3-answer.md:72 | "세션이 거의 다 `idle`인데 풀은 전부 `active`라면 누수다" → "앱이 커넥션을 쥐고만 있는 것이다. 반납을 빠뜨린 누수이거나, 트랜잭션이 끝난 뒤에도 커넥션을 쥔 채 딴 일을 하는 코드다(OSIV 등)" | "누수다"로 못 박으면 반례가 있다. 23번 정리 글 125줄이 적은 대로 OSIV 에서는 트랜잭션이 끝난 뒤에도 요청 끝까지 커넥션을 잡는다. 이때 DB 세션은 `idle` 이고 풀은 `active` 로 세지만 요청이 끝나면 반납되므로 누수가 아니다. |
| 24 · 3-answer.md:70 | "여기서 던진 예외는 호출자에게 가지만" → "`afterCommit`에서 던진 예외는 호출자에게 가지만" | 질문이 `afterCommit` 과 `@TransactionalEventListener` 를 함께 묻는데 예외의 전파는 앞의 것에만 맞다. 리스너는 `TransactionalApplicationListenerSynchronization` 의 `afterCompletion` 에서 불리고, `TransactionSynchronizationUtils.invokeAfterCompletion` 은 예외를 잡아 로그만 남긴다. <https://github.com/spring-projects/spring-framework/blob/6.2.x/spring-tx/src/main/java/org/springframework/transaction/event/TransactionalApplicationListenerSynchronization.java> |

- 제안: 24번 정리 글 198줄 아래와 정답 8 에 "`@TransactionalEventListener`(`AFTER_COMMIT`)에서 던진 예외는 호출자에게 가지 않고 로그만 남는다"를 더하는 안(근거는 위 표의 둘째 줄).
- 나머지 고친 곳은 새로 받은 출처(HikariCP 6.3.0 의 README · `HikariConfig.java` 와 위키, Hibernate 6.6 가이드 7.1, Spring 6.2 의 `HibernateJpaDialect.java` · `TransactionSynchronization.java` · `TransactionalEventListener.java`)나 글 안의 다른 줄과 대조했고 그대로 두었다.

### 다음 묶음이 알아야 할 것 (묶음 05 뒤)

- 21 ~ 25번은 기본값 · 문서 인용 · 소스의 문구가 거의 다 맞았다(HikariCP · PostgreSQL · MySQL · Spring · Hibernate · Fowler 카탈로그를 모두 열어 대조). 결함은 (가) 질문이 센 수("두 가지" · "각각의")와 정답 · 정리 글의 수가 어긋나는 곳, (나) "셋이다" 뒤의 목록이 넷인 곳처럼 목록과 머리말이 어긋나는 곳, (다) 소스의 메서드 이름을 한 줄에 둘 적으며 일을 잘못 나눈 곳, (라) 다른 주제의 규칙을 줄여 옮기다 좁아진 곳에서 나왔다.
- Hibernate 6.6 가이드 7.1.3 은 글과 예가 서로 어긋난다(네이티브 부트스트랩의 `Session` 이 네이티브 쿼리 앞에서 flush 하는가). 소스(`NativeQueryImpl.shouldFlush`)가 기준이다. 51 · 52번이 같은 대목을 쓰면 소스로 본다.
- Spring Framework 7.0 에서 바뀐 것: `JpaTransactionManager` 의 `nestedTransactionAllowed` 기본이 false(24번은 이미 적었다). 받아 둔 것: Spring 6.2.x 와 main 의 트랜잭션 문서 다섯과 소스, HikariCP 6.3.0 소스, Fowler 카탈로그 일곱 쪽, pgjdbc · node-postgres · PgBouncer 문서 — 26(스키마 이관의 `lock_timeout`) · 51 · 52 · 56번에서 다시 쓸 수 있다.

## 묶음 06 (2026-12-23 · 기준 `abb87fd5`)

이 다섯 주제에는 `4-study.md` 가 없다. 새로 받은 출처: PostgreSQL 17 문서(8.5 · 9.9 · 5.3)와 `timestamp.h`, PostgreSQL 18 문서(ALTER TABLE · 9.14)와 11 · 15 릴리스 노트, MySQL 8.4 문서 일곱 쪽과 8.0 "What Is New", Connector/J 문서 두 쪽, pgJDBC 문서, RFC 9562 · RFC 3339, Hibernate 7.0 소스와 `whats-new.adoc`, Flyway 소스, gh-ost README, pt-online-schema-change 문서, Brandur 의 글, Stripe 의 글, "Scaling Memcache at Facebook"(NSDI 2013), GDPR 제12 · 17조, 국가법령정보센터의 개인정보 보호법 제21조. MySQL 문서는 원 주소가 막혀 웹 아카이브에 보관된 원문(2026년 보관본)을 받았다. 받아 둔 원문은 저장소에 싣지 않았다.

### 26-schema-migration

본 것: `2-summary.md` 344줄 · `1-question.md` 19줄 · `3-answer.md` 110줄(473줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:88 | 질문정답 | (없음) → "행 락 대기의 상한은 `innodb_lock_wait_timeout`(8.4 기본값 50초)이라는 다른 변수다(22번 노트)."를 더했다 | 질문 10 이 "두 변수의 8.4 기본값"을 묻는데 정리 글에는 `lock_wait_timeout` 의 기본값만 있고 `innodb_lock_wait_timeout` 은 이름도 없었다(정답 10 에만 50초). MySQL 8.4 17.14 InnoDB Startup Options and System Variables: `innodb_lock_wait_timeout` "Default Value 50". <https://dev.mysql.com/doc/refman/8.4/en/innodb-parameters.html> | 고침 |
| 2-summary.md:139 | 낡음 | "`NOT VALID`는 FOREIGN KEY와 CHECK에만 쓸 수 있다(문서)." → "PostgreSQL 17에서 `NOT VALID`는 FOREIGN KEY와 CHECK에만 쓸 수 있다(문서). 그래서 NOT NULL이 목표일 때 CHECK를 거쳐 간다. PostgreSQL 18부터는 NOT NULL 제약에도 `NOT VALID`를 붙일 수 있다(18 문서 ALTER TABLE)." | 17 문서: "the option NOT VALID, which is currently only allowed for foreign key and CHECK constraints." 18 문서: "which is currently only allowed for foreign-key, CHECK, and not-null constraints." 18 릴리스 노트: "Allow ALTER TABLE to set the NOT VALID attribute of NOT NULL constraints". <https://www.postgresql.org/docs/18/sql-altertable.html> | 고침 |
| 2-summary.md:125 | 이해 | "참고: 원본 §2 표의" → "참고: 원고 §2 표의" | 같은 글(`server-design/08-deployment-ops.md`)을 27 · 153줄은 "원고"라 부른다. 이 글에서 "원본"은 복제의 원본 DB(204 · 291줄)를 가리키는 말이기도 하다. 그 글 §2 의 표에 "`NOT NULL` 컬럼 즉시 추가 → 테이블 전체 락 (DB·버전에 따라)" 줄이 있다. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 ALTER TABLE("an ACCESS EXCLUSIVE lock is acquired unless explicitly noted" · Notes 의 비휘발 기본값 "stored in the table's metadata" · 휘발 기본값과 타입 변경의 재작성 · "binary coercible" · "The rewriting forms of ALTER TABLE are not MVCC-safe" · `VALIDATE CONSTRAINT` 의 SHARE UPDATE EXCLUSIVE · 유효한 CHECK 가 있으면 `SET NOT NULL` 의 스캔 생략), CREATE INDEX(두 번의 스캔 · "ignored for querying purposes … still consume update overhead" · "the “invalid” index continues to enforce its uniqueness constraint afterwards"), 13.3 "Once acquired, a lock is normally held until the end of the transaction", 19.11 의 `lock_timeout`, 27.2, 11 릴리스 노트 "Allow ALTER TABLE to add a column with a non-null default without doing a table rewrite". MySQL 8.4 17.12.1("INSTANT is the default algorithm in MySQL 8.4" · `ROW_FORMAT=COMPRESSED` 와 FULLTEXT · "The maximum number of row versions permitted is 64 (255 as of MySQL 9.1.0)" · `ERROR 4092 (HY000): Maximum row versions reached …` · `OPTIMIZE TABLE` 로 0 · "Changing the column data type is only supported with ALGORITHM=COPY"), 17.12.2(세 단계와 "a pending exclusive metadata lock requested by an online DDL operation blocks subsequent transactions on the table"), 15.1.1 "Atomic DDL is not transactional DDL", 7.4.4(커밋 전까지 캐시에 모았다가 "writes the entire transaction to the binary log"), `lock_wait_timeout` 31536000. Flyway `FlywayModel.java` 의 `model.setTable("flyway_schema_history")`, gh-ost README("triggerless" · "uses the binary log stream"), pt-online-schema-change 문서의 트리거.
- 실험 기록(pg_locks · metadata_locks · filenode · `NOT VALID` → `VALIDATE` · INVALID 인덱스 · 1846 · DDL 과 ROLLBACK)은 다시 돌리지 못해 읽어서 맞춰 보았다. 정리 글과 정답의 수치(3.8 ms · 2.7 ms · pid)는 서로 어긋나지 않는다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 27-temporal-types-and-session-timezone

본 것: `2-summary.md` 259줄 · `1-question.md` 18줄 · `3-answer.md` 101줄(378줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:102 | 질문정답 | (없음) → `connectionTimeZone` 풀이 끝에 "`SERVER`로 두면 서버 세션 변수(`time_zone`·`system_time_zone`)에서 세션 시간대를 알아내려 한다."를 더했다 | 정답 4 가 해결 예로 `connectionTimeZone=SERVER`("서버에 물어 변환")를 드는데 정리 글에는 `LOCAL` 뿐이었다. Connector/J 6.3.11: "If set to "SERVER" then the driver attempts to detect the session time zone from the values configured on the MySQL server session variables 'time_zone' or 'system_time_zone'." <https://dev.mysql.com/doc/connector-j/en/connector-j-connp-props-datetime-types-processing.html> | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 8.5.1.3("silently ignore any time zone indication" · 저장은 UTC), 표 8.9(8 bytes · 294276 AD · 1 microsecond), 8.5.3, 9.9.2 `date_trunc(field, source [, time_zone ])`, 9.9.4, `timestamp.h` 의 `#define POSTGRES_EPOCH_JDATE 2451545 /* == date2j(2000, 1, 1) */`. MySQL 8.4 13.2.2("MySQL converts TIMESTAMP values from the current time zone to UTC for storage, and back from UTC to the current time zone for retrieval. (This does not occur for other types such as DATETIME.)" · 범위 `'1970-01-01 00:00:01.000000'` ~ `'2038-01-19 03:14:07.499999'` · `'9999-12-31 23:59:59.499999'` · "zero" 값), 7.1.15(`SYSTEM` · `ERROR 1298 (HY000): Unknown or incorrect time zone` · `mysql_tzinfo_to_sql /usr/share/zoneinfo | mysql -u root -p mysql`). Connector/J 6.3.11(`preserveInstants` true · `connectionTimeZone` "Default is "LOCAL"" · `forceConnectionTimeZoneToSession` false · 셋 다 8.0.23 · "this option has no effect if used in conjunction with "connectionTimeZone=LOCAL"" · `serverTimezone` 은 별칭). pgJDBC("ZonedDateTime, Instant and OffsetTime / TIME WITH TIME ZONE are not supported. Also note that all OffsetDateTime instances will have be in UTC (have offset 0)"). Hibernate 6.6 의 `hibernate.jdbc.time_zone`. RFC 3339 5.6(`time-offset = "Z" / time-numoffset`) · 4.3.
- 계산: 2026-09-30 15:30:00 UTC = 1790782200(`date` 로 확인) · 2^31 − 1 초 = 2038-01-19 03:14:07 UTC · 일별 합계 600/400 과 100/900 · 1988-07-01 12:00 Asia/Seoul = 02:00 UTC(이 PC 의 tzdata 로 확인).
- 실험 기록(세션 시간대별 표시 · −09:00:00 · `date_trunc` · 2038 경계 · 오프셋 리터럴)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 28-key-strategy-surrogate-natural-public-id

본 것: `2-summary.md` 257줄 · `1-question.md` 18줄 · `3-answer.md` 88줄(363줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:84 · 176 | 낡음 | "PostgreSQL 17에는 `uuidv7()` 함수가 없다 … SQL 함수로 만들었다." 뒤에 "PostgreSQL 18부터는 내장 `uuidv7()`이 있다(18 문서 9.14 UUID Functions)."를 더했다 · 176줄 "PostgreSQL 17은 앱에서 생성하거나 함수를 둔다" 뒤에 "(18부터는 내장 `uuidv7()`)" | 18부터는 함수가 있다(지금의 최신 판은 2026-11-19에 나온 19이고, 19 문서에도 그대로 있다). PostgreSQL 18 9.14: "uuidv7 ( [ shift interval ] ) → uuid". 18 릴리스 노트: "Add UUID version 7 generation function uuidv7()". <https://www.postgresql.org/docs/18/functions-uuid.html> | 고침 |

- 확인해서 맞은 것: RFC 9562 §2.1("have poor database-index locality") · §5.4 · §5.7(unix_ts_ms 48 · ver 4 · rand_a 12 · var 2 · rand_b 62) · §6.2 Method 3("Replace Leftmost Random Bits with Increased Clock Precision") · §6.11("sort as opaque raw bytes") · §6.13("requiring 288 bits … SHOULD be stored … as the underlying 128-bit binary value" · "Postal codes, license or other identification numbers" · "avoid name-based UUID natural keys and, instead, to utilize time-based UUID surrogate keys") · §8("SHOULD NOT assume that UUIDs are hard to guess" · "MUST NOT be used as security capabilities" · "a very small attack surface" · "UUIDv4 (Section 5.4) SHOULD be utilized"). PostgreSQL 17 5.3("An identity column, however, does not guarantee uniqueness …"), CREATE INDEX(fillfactor 90 · "when extending the index at the right (adding new largest key values)"), F.31. MySQL 8.4 17.6.2.1 · 17.6.2.2("about 15/16 full" · "from 1/2 to 15/16 full") · 14.23(`UUID()` 는 버전 1 · `swap_flag` 가 time-low 와 time-high 를 바꿈). Stripe 의 글(2022-08-30 · 접두어로 종류를 알아봄 · "know which table to query" · "since 2012").
- 코드 예: Node 18 로 돌렸다 — `JSON.parse('{"id":9007199254740993}').id` → `9007199254740992` · `1234567890123456789` → `1234567890123456800` · `JSON.stringify({id: 1n})` → `Do not know how to serialize a BigInt`. 22 × log2(62) ≈ 130.99.
- 실험 기록(`pgstatindex` · `data_length` · 시퀀스 빈틈)은 다시 돌리지 못해 읽어서 맞춰 보았다(4408 → 8456 kB ≈ 1.92배 · 417 → 867페이지 ≈ 2.08배 · 08번의 "약 1.4배"와 같다).
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 29-soft-delete-and-data-lifecycle

본 것: `2-summary.md` 266줄 · `1-question.md` 18줄 · `3-answer.md` 94줄(378줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:178 | 낡음 | "6.6 문서 기준 표시 컬럼은 참/거짓 값이다 … `@OneToMany`에 달면 예외다(문서)." 뒤에 "Hibernate 7.0부터는 삭제한 시각을 적는 `SoftDeleteType.TIMESTAMP` 전략도 있다(소스 `SoftDeleteType`, 기본 컬럼 `deleted`)."를 더했다 | 바로 위의 코드 주석이 "`deleted_at` 타임스탬프를 유지하려면 조회 조건만 붙인다"고 적는데, 지금의 판에는 시각을 적는 전략이 있다. Hibernate 7.0 `whats-new.adoc`: "Soft-delete now supports the strategy of tracking the timestamp at which the soft-delete occurred". 7.0 의 `SoftDeleteType.java` 에 `TIMESTAMP( "deleted" )`, 6.6 의 같은 파일에는 `ACTIVE` · `DELETED` 뿐이다. <https://github.com/hibernate/hibernate-orm/blob/7.0/whats-new.adoc> | 고침 |
| 2-summary.md:254 | 낡음 | "`33-partitioning-and-sharding` — 초안 [systems/partitioning-vs-sharding]" → "[33-partitioning-and-sharding](../33-partitioning-and-sharding/2-summary.md) — 기초 [systems/partitioning-vs-sharding]" | 33번 글이 아직 없던 때의 줄이다. 지금은 `33-partitioning-and-sharding/2-summary.md` 가 있고 그 글이 `systems/partitioning-vs-sharding` 을 "원본(기초)"로 가리킨다. | 고침 |
| 2-summary.md:264 | 낡음 | "법률 제19234호, 2023-09-15 시행본" → 뒤에 "(2026-09-11 시행본인 법률 제21445호에서도 제21조는 같다)"를 더했다 | 국가법령정보센터의 지금 조문: "[시행 2026. 9. 11.] [법률 제21445호, 2026. 3. 10., 일부개정] 제21조(개인정보의 파기) ① … 지체 없이 그 개인정보를 파기하여야 한다. 다만, 다른 법령에 따라 보존하여야 하는 경우에는 그러하지 아니하다. <개정 2023.3.14> ② … 복구 또는 재생되지 아니하도록 조치하여야 한다. ③ … 다른 개인정보와 분리하여서 저장ㆍ관리하여야 한다." 정리 글 116줄 · 정답 6 의 세 항과 같다. <https://www.law.go.kr/법령/개인정보보호법> | 고침 |

- 확인해서 맞은 것: Brandur 의 글(Jul 19, 2022 · 첫째 단점 "soft deletion logic bleeds out into all parts of your code" 와 ORM 이 붙여 줘도 운영자가 빠뜨린다는 대목 · "foreign keys are effectively lost" · `deleted_record` 와 `to_jsonb(deleted.*)` · 되돌리기가 "isn’t easily reversible"), PostgreSQL 17 11.8(예 11.3 "enforces uniqueness among the rows that satisfy the index predicate" · "x < ?" · 계획 시점의 대조), 13.2.1, 24.1, 5.5.5, 15 릴리스 노트의 `UNIQUE NULLS NOT DISTINCT`, MySQL 8.4 15.1.15(함수 키 파트 · "permits multiple NULL values") · 15.1.20.8 · 17.8.9, Hibernate 6.6 가이드 3.12("The @SoftDelete annotation is new in 6.4" · `ACTIVE`/`DELETED` 와 기본 컬럼 `active`/`deleted` · "Annotating a @OneToMany association with @SoftDelete will throw an exception") · 6.9.1, GDPR 제17조("without undue delay") · 제12조 3항("within one month of receipt of the request … may be extended by two further months").
- 실험 기록(재가입 · 부분 인덱스의 계획 · FK 위반 · 생성 컬럼 · 배치와 복구의 경합)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 30-caching-with-databases

본 것: `2-summary.md` 250줄 · `1-question.md` 19줄 · `3-answer.md` 84줄(353줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:248 | 사실 | "MySQL 8.0 Reference Manual 1.4 What Is New in MySQL 8.0" → "… 1.3 What Is New in MySQL 8.0" | 8.0 문서의 그 쪽 제목은 "1.3 What Is New in MySQL 8.0"이다(웹 아카이브 2026-12-12 보관본). 인용한 문장 "The query cache was removed."는 그 쪽에 그대로 있다. <https://dev.mysql.com/doc/refman/8.0/en/mysql-nutshell.html> | 고침 |
| 2-summary.md:56 | 이해 | "참고: 원본 §3 "갱신 vs 삭제"의 예제는" → "참고: 원고 §3 …" | 이 글에서 "원본"은 DB(18 · 84 · 90 · 101줄)를 가리키고, `server-design/04-caching.md` 는 다른 줄에서 모두 "원고"라 부른다. 그 글 §3 에 "갱신 vs 삭제 — 삭제가 안전하다" 절과 `@Transactional` 안의 `cache.delete` 예가 있다. | 고침 |
| 2-summary.md:53 · 157 | 구조 | 제안: 커밋 후 삭제가 실패했을 때를 한 줄로 잇는 안 — "`@TransactionalEventListener`(`AFTER_COMMIT`)에서 던진 예외는 호출자에게 가지 않고 로그만 남는다. 삭제가 실패해도 요청은 성공으로 끝나므로 TTL 이 마지막 장치다" | 묶음 05 의 24번에서 대조한 것(`TransactionSynchronizationUtils.invokeAfterCompletion` 이 예외를 잡아 로그만 남긴다). 정리 글 101줄의 "캐시 쪽 실패는 삭제 + TTL로 수렴"과 53줄의 커밋 후 훅 사이에 다리가 없다. 새 사실을 더하는 일이라 고치지 않았다. | 제안 |

- 확인해서 맞은 것: "Scaling Memcache at Facebook" §2("We choose to delete cached data instead of updating it because deletes are idempotent" · 원본이 아니므로 "allowed to evict cached data") · §3.2.1 Leases("a 64-bit token bound to the specific key" · "similar to how load-link/store-conditional operates" · "return a token only once every 10 seconds per key" · "peak database query rate of 17K/s … 1.3K/s") · §4.1(mcsqueal · "invalidated once the transaction commits") · §5(remote marker · "deleting or evicting keys is always a safe action; it may induce more load on databases, but does not impair consistency"), Spring 6.2 "Transaction-bound Events"(기본 `AFTER_COMMIT`), 원고 `04-caching.md` 의 절 이름(§2 캐시 패턴 · §3 "그래도 남는 경쟁 상태" · §4 의 "10배" · §6 "먼저 쿼리를 고치고, 그래도 안 되면 캐시")과 `08-deployment-ops.md` §1 "포맷 바꿀 땐 키를 바꾼다". 정리 글이 "§3.2 "Leases""라고 적은 곳은 논문의 3.2 Reducing Load 아래 3.2.1 Leases 다 — 근거 목록이 "§3.2 Reducing Load의 Leases"로 풀어 적어 그대로 두었다.
- 계산: 1 ÷ (1 − 0.9) = 10 · 20,000 × 0.05 = 1,000 · 1 ÷ (1 − 0.95) = 20.
- 질문 7 은 "대처 세 가지"를 묻고 정리 글(장애 ②)은 넷을 든다. 정답 7 이 둘을 묶어 셋으로 적고 넷 가운데 어느 셋을 대도 답이 되므로 그대로 두었다.
- 실험 기록(커밋 전 3초 동안 1000 을 읽음)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 06 의 합과 검사

- 본 줄 수 1,945. 고침: 사실 1 · 질문정답 2 · 낡음 5 · 이해 2 · 문장 0. 제안 1(구조) · 확인하지 못함 0. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 9 · 9 · 9 · 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 06 의 출처 대조로 바로잡은 것

- 글의 수정은 바로잡은 것이 없다. 사실 · 질문정답 · 낡음 여덟을 출처를 새로 받아 대조했고 모두 맞았다.
- 28번 기록의 근거 글만 고쳤다: "지금의 판(18)"이라 적었으나 PostgreSQL 19 가 2026-11-19에 나왔다. 정리 글의 "18부터"는 19 문서(9.14 의 `uuidv7()` · ALTER TABLE 의 not-null `NOT VALID`)에서도 맞다. <https://www.postgresql.org/docs/19/functions-uuid.html>

### 다음 묶음이 알아야 할 것 (묶음 06 뒤)

- 26 ~ 30번은 문서 인용 · 기본값 · 절 번호가 거의 다 맞았다. 결함은 (가) "17에는 없다" · "17에서는 ~ 만 된다"처럼 한 판에 묶어 적은 문장이 그 뒤 판에서 풀린 곳(PostgreSQL 18 의 `uuidv7()` · NOT NULL 의 `NOT VALID`, Hibernate 7.0 의 `SoftDeleteType.TIMESTAMP`), (나) 뒤 번호의 글이 없던 때에 링크 없이 적어 둔 줄(29번의 33번), (다) 질문이 묻는 값이 정답에만 있는 곳, (라) 원고(`systems/server-design/…`)를 한 군데만 "원본"이라 부른 곳에서 나왔다. 31 ~ 35번도 원고를 가리키는 "참고:" 인용 줄과 "관련 주제"의 링크 없는 번호를 먼저 본다.
- MySQL 문서의 장 번호는 판마다 다르다 — 8.0 의 "What Is New"는 1.3 이고, 8.4 의 번호(17.12 · 15.1.1 · 13.2.2 · 7.1.15 · 14.23)는 글과 같았다. INSTANT 의 행 버전 상한은 8.4 에서 64, 9.1.0 부터 255 다.
- 받아 둔 것: "Scaling Memcache at Facebook" 전문(31 · 49번의 캐시 글), MySQL 8.4 Online DDL 두 쪽과 binlog(32 · 34번), RFC 9562, PostgreSQL 18 ALTER TABLE, Connector/J 의 날짜 · 시간 속성 쪽.

## 묶음 07 (2026-12-23 · 기준 `6b49d749`)

이 다섯 주제에는 `4-study.md` 가 없다. 새로 받은 출처: AWS Builders' Library "Caching challenges and strategies", Redis 문서 네 쪽(Keys and values · redis-cli · Key eviction · cluster spec)과 7.4 의 `redis.conf` · `redis-cli.c`, Spring Data Redis 3.5.x · 4.0.x 소스, Spring Framework 6.2.x 소스, jackson-databind 2.18 · 3.x 의 `DeserializationFeature`, Java SE 21 의 `Serializable` · `Files` · `Charset` · `String`, PostgreSQL 17 문서(26.2 · 26.4 · 19.5 · 19.6 · 19.11 · 9.28 · 5.12 · UPDATE · COPY · 24.1 · 23.3)와 `postgres.c` · `standby.c`, MySQL 8.4 문서(19.4.10 · 19.1.6.2 · 19.1.6.3 · 19.1.7.1 · 19.2.1.1 · 14.18.2 · 7.4.4.2 · 26.2.4 · 26.2.4.1 · 26.4 · 26.6.1 · 15.2.2 · 15.2.9 · 15.2.17 · 8.1.6), GitHub 의 2012-09-14 글, CMU 15-445 Fall 2024 Lecture #22 노트, Debezium PostgreSQL 커넥터 문서, Citus 문서, gh-ost `doc/command-line-flags.md`, pg_repack 문서, Stripe "Online migrations at scale", RFC 4180, WHATWG Encoding, OWASP "CSV Injection", Microsoft 지원 문서. MySQL 문서와 CMU 노트는 원 주소가 막혀 웹 아카이브에 보관된 원문을 받았다. 받아 둔 원문은 저장소에 싣지 않았다.

### 31-cache-key-versioning-and-serialization

본 것: `2-summary.md` 270줄 · `1-question.md` 19줄 · `3-answer.md` 85줄(374줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:64 | 낡음 | "deprecated다(Jackson 3 기반으로 이동). 이 절은 3.x 기준이다." → "deprecated다(Jackson 3 기반 `GenericJacksonJsonRedisSerializer`·`JacksonJsonRedisSerializer`로 이동). 이 절은 3.x 기준이다. Jackson 3.0부터는 `FAIL_ON_UNKNOWN_PROPERTIES`의 기본값이 `false`다(jackson-databind 3.x 소스 주석)." | 같은 절 60줄이 "기본값은 `true`다"라고 적는데 이는 Jackson 2 의 값이다. jackson-databind 3.x `DeserializationFeature.java`: "Feature is disabled by default as of Jackson 3.0 (in 2.x it was enabled)." · `FAIL_ON_UNKNOWN_PROPERTIES(false)`. 2.18 의 같은 파일은 `FAIL_ON_UNKNOWN_PROPERTIES(true)`. Spring Data Redis 4.0.x 소스: "@deprecated since 4.0 in favor of {@link GenericJacksonJsonRedisSerializer}" · "in favor of {@link JacksonJsonRedisSerializer}". <https://github.com/FasterXML/jackson-databind/blob/3.x/src/main/java/tools/jackson/databind/DeserializationFeature.java> | 고침 |
| 2-summary.md:258 | 낡음 | "reliability `29-cache-stampede` — 원고:" → "[reliability/29-cache-stampede](../../reliability/29-cache-stampede/2-summary.md) — 원고:" | 그 글이 없던 때에 링크 없이 적어 둔 줄이다. 지금은 `cs/reliability/29-cache-stampede/2-summary.md` 가 있다. | 고침 |

- 확인해서 맞은 것: AWS 글("Cached data is treated as if it were in a persistent store" · "older versions can gracefully handle seeing new formats/fields" · poison pill · "discarding the cached data can lead to mass refreshes of caches, which can lead to dependent service throttling or brownouts" · soft TTL / hard TTL · negative cache "using a different TTL" · request coalescing "only one pending request is out for uncached resources"), Redis Keys and values("a key of 1024 bytes is a bad idea" · "hashing it (for example with SHA1) is a better idea" · `"object-type:id"` · 해시 태그), redis-cli("`--hotkeys` … only works when maxmemory-policy is *lfu"), Key eviction(Morris counter), 7.4 `redis.conf` 의 `# maxmemory-policy noeviction`, Spring Data Redis 3.5.x(`defaultCacheConfig()` 주석의 eternal · cache null values yes · `JdkSerializationRedisSerializer` · `SEPARATOR = "::"` · `"Cannot deserialize"` · `this(new ObjectMapper(), …)` · `"@class"` · `"Could not read JSON:…"`), Spring Framework 6.2.x(`SimpleKeyGenerator` — "Returns the parameter itself if a single non-null value is given" · 배열이면 `SimpleKey`, `SimpleCacheErrorHandler` 의 `throw exception`, `Jackson2ObjectMapperBuilder` — "`FAIL_ON_UNKNOWN_PROPERTIES` is disabled"), Java SE 21 `Serializable`(`InvalidClassException` · 명시 선언 권고), "Scaling Memcache at Facebook" §3.2.1(64비트 토큰 · 키당 10초 · 한 주 관측 17K/s → 1.3K/s).
- 코드 예: TTL 지터를 Node 18 로 다섯 번 다시 돌렸다 — 다섯 번 모두 54 ~ 65분에 걸쳐 만료됐고 분당 수는 766 ~ 897개였다(글의 796 ~ 871개는 한 번 돌린 값이고 같은 범위다). `java.util.Date` 의 `serialVersionUID` 는 7523967970034938905 로 글의 메시지와 맞다.
- 질문과 정답: 정답 2 의 "대소문자를 통일한다"와 정답 9 의 "캐시와 DB를 주기적으로 대조한다"는 정리 글에 없는 덧붙임이지만 질문이 묻는 답(정규화 · write-behind 와 대처)은 정리 글에 있어 그대로 두었다.
- 문장 다듬기: 3줄. 대표 — "옛 코드는 새 형식·필드를 우아하게 다뤄야 한다" → "옛 코드는 새 형식·필드를 만나도 오류 없이 처리해야 한다"(정리 글 21줄 · 정답 4 의 같은 문장) · "DB 부하가 치솟고 p99가 튄다" → "DB 부하와 p99가 함께 치솟는다".
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 3 · 구조 제안 0 · 확인하지 못함 0.

### 32-replication-leader-follower

본 것: `2-summary.md` 294줄 · `1-question.md` 19줄 · `3-answer.md` 87줄(400줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:18 | 질문정답 | (없음) → "그래서 복제가 푸는 것은 가용성과 읽기 확장까지다. 팔로워도 리더와 같은 쓰기를 전부 재생하고 모든 노드가 전체 데이터를 가지므로, 팔로워를 늘려도 쓰기 용량과 데이터 크기는 그대로다(원본 §1 "복제로 해결되지 않는 것" — 이쪽은 33번의 분할이 맡는다). 잘못 실행한 `DROP`도 그대로 전파되므로 백업을 대신하지도 못한다(20번)."을 더했다 | 질문 1 이 "어떤 문제는 풀지 못하나 · 팔로워를 늘려도 쓰기 용량이 그대로인 이유"를 묻는데 정리 글에는 푸는 것 둘만 있고 못 푸는 것은 정답 1 과 원고에만 있었다. 원고 `systems/server-design/03-data-layer.md` §1 "복제로 해결되지 않는 것": "쓰기 부하 — 모든 복제본이 같은 쓰기를 다 수행한다 … 데이터 크기 — 각 복제본이 전체 데이터를 갖는다". 33번 정리 글의 첫 문단도 같은 말을 한다. | 고침 |
| 2-summary.md:80 | 질문정답 | (없음) → "다른 값 `AFTER_COMMIT`은 스토리지 엔진에 커밋한 **뒤에** 응답을 기다린다. 응답이 오기 전에 다른 클라이언트가 그 커밋을 볼 수 있어서, 그때 리더가 죽어 페일오버하면 이미 본 데이터가 새 리더에 없을 수 있다(19.1.6.2)."를 더했다 | 질문 4 가 `AFTER_SYNC` 와 `AFTER_COMMIT` 의 차이를 묻는데 정리 글에는 `AFTER_SYNC` 뿐이었다. MySQL 8.4 19.1.6.2 `rpl_semi_sync_source_wait_point`: "AFTER_COMMIT: The source writes each transaction to its binary log and the replica, syncs the binary log, and commits the transaction to the storage engine. The source waits for replica acknowledgment of transaction receipt after the commit." · "After the commit and before replica acknowledgment, other clients can see the committed transaction before the committing client. … it is possible for such clients to see a loss of data relative to what they saw on the source." <https://dev.mysql.com/doc/refman/8.4/en/replication-options-source.html> | 고침 |
| 2-summary.md:281 | 낡음 | "distributed `06-replication-strategies`·`07-consistency-models`·`10-leader-election` — [distributed/README](…)" → 세 글의 `2-summary.md` 로 가는 링크 셋 | 세 글이 지금은 `cs/distributed/` 아래에 있다(영역 README 만 가리키던 줄). | 고침 |
| 2-summary.md:115 · 282 | 사실 | DDIA 1판 5장의 절 이름과 세 용어(read-your-writes · monotonic reads · consistent prefix reads)의 분류 | 책이라 원문을 열지 못했다. 고치지 않았다. | 확인하지 못함 |

- 확인해서 맞은 것: PostgreSQL 17 26.2.5 · 26.2.8("PostgreSQL streaming replication is asynchronous by default. … The amount of data loss is proportional to the replication delay at the time of failover."), 26.2.6("replication slots can cause the server to retain so many WAL segments that they fill up the space allocated for pg_wal"), 19.5.1 `synchronous_commit`("If synchronous_standby_names is empty, the only meaningful settings are on and off; remote_apply, remote_write and local all provide the same local synchronization level as on" · `remote_apply` 의 "it has become visible to queries on the standby(s)"), 19.6.1 `max_slot_wal_keep_size`(-1 기본), 19.6.3 `max_standby_streaming_delay`("The default is 30 seconds" · "not the same as the maximum length of time a query can run before cancellation; rather it is the maximum total time allowed to apply WAL data once it has been received") · `hot_standby_feedback`("can cause database bloat on the primary" · 기본 off), 26.4(힌트 비트는 WAL 에 남지 않음 · `hot_standby_feedback` 와 cleanup 충돌), 27.2 의 `write_lag` · `flush_lag` · `replay_lag` 풀이와 wait event `SyncRep`("Waiting for confirmation from a remote server during synchronous replication."), 9.28 `pg_last_xact_replay_timestamp`("the time at which the commit or abort WAL record for that transaction was generated on the primary"), `pg_rewind`, `postgres.c` 의 `ERRCODE_T_R_SERIALIZATION_FAILURE` + "canceling statement due to conflict with recovery", `standby.c` 의 `ERRCODE_T_R_DEADLOCK_DETECTED` + "User transaction caused buffer deadlock with recovery.". MySQL 8.4 19.4.10("MySQL replication by default is asynchronous" · "only after the events have been written to its relay log and flushed to disk" · "the source reverts to asynchronous replication" · 실패한 리더는 "should be discarded"), 19.1.6.2(`AFTER_SYNC` 기본 · timeout 10000), 19.1.6.3(`replica_parallel_workers` 4), 19.1.7.1(`Seconds_Behind_Source` 0 이 "not strictly true"인 경우), 14.18.2(`WAIT_FOR_EXECUTED_GTID_SET` 의 기본 timeout 0), 19.2.1.1(`UUID()` · `SYSDATE()` · `RAND()` · `NOW()`), 7.4.4.2. GitHub 글(2012-09-14 · 16개 비공개 저장소 · 8:19 ~ 8:26 의 7분 · "We use Redis to query dashboard event stream entries and repository routes from automatically generated MySQL ids").
- 실험 기록(binlog 이벤트 · WAL 의 `HOT_UPDATE` · 슬롯의 339 MB · `ERROR 1193`)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 이 글은 원고(`systems/server-design/…`)를 처음부터 끝까지 "원본"이라 부른다. 글 안에서 한결같고 다른 뜻의 "원본"과 섞이지 않아 그대로 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 2 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 33-partitioning-and-sharding

본 것: `2-summary.md` 262줄 · `1-question.md` 19줄 · `3-answer.md` 93줄(374줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:8 · 38 · 41 · 72 · 115 · 140 · 167 · 206 과 1-question.md 의 질문 7 | 이해 | 제안: 원고(`systems/…`)를 가리키는 "원본"을 "원고"로 바꾸는 안 | 이 글에서 "원본"은 재샤딩에서 옮겨 오는 쪽 샤드도 가리킨다(173 ~ 179 · 212 · 222 · 224줄의 "원본의 변경 로그" · "원본과 새 샤드"). 두 뜻이 한 글에 섞여 있다. 질문 7 의 글("원본이 '사전 분할'을 권하는 이유는?")도 함께 바꿔야 해서 고치지 않았다(질문 글은 틀렸을 때만 고친다). | 제안 |
| 2-summary.md:39 · 67 · 125 · 254 | 사실 | DDIA 1판 6장의 절 이름("Skewed Workloads" · "Partitioning and Secondary Indexes" · "Request Routing")과 분류 | 책이라 원문을 열지 못했다. 고치지 않았다. | 확인하지 못함 |

- 확인해서 맞은 것: PostgreSQL 17 5.12.1("inclusive at the lower end and exclusive at the upper end" · "far faster than a bulk operation. These commands also entirely avoid the VACUUM overhead caused by a bulk DELETE"), 5.12.2.2(`DETACH PARTITION … CONCURRENTLY` · "the DEFAULT partition will be scanned … whilst holding an ACCESS EXCLUSIVE lock on the DEFAULT partition" · 미리 둔 `CHECK` 제약), 5.12.2.3("the constraint's columns must include all of the partition key columns … can only directly enforce uniqueness within their own partitions"), 5.12.6, F.30 pg_stat_statements. MySQL 8.4 26.2.4(`MOD(expr, num)`), 26.2.4.1("less likely to be evenly distributed"), 26.4("Pruning can also be applied to short ranges, which the optimizer can convert into equivalent lists of values" · "used only if the range size is smaller than the number of partitions"), 26.6.1("every unique key on the table must use every column in the table's partitioning expression"). CMU 15-445 Fall 2024 Lecture #22("only 1/n fraction of the keys are moved"), Debezium("Reads the current position in the server's transaction log" · "continues streaming from the position that it read in Step 2"), Citus 문서(coordinator · reference table · co-location), 원고 `03-data-layer.md` §2 의 표("범위 쿼리 불가" · "실무에서 가장 실용적" · "처음부터 논리 샤드를 많이" · "흔한 실수" · 확장 사다리).
- 계산: `MOD(id, 4)` 로 id 1 · 2 · 5 · 9 → p1 에 3행 · p2 에 1행. `hash % 4 → % 5` 에서 제자리에 남는 것은 `h mod 20` 이 0 ~ 3 인 키라 1/5 이다. 같은 꼴의 시뮬레이션(Python · MD5 · 키 10만)을 한 번 돌렸다 — 80.0% 이동 · vnode 100개에서 18.7% 이동 · 두 링 모두 새 노드가 아닌 곳으로 옮겨진 키 0. vnode 1개의 이동량은 노드가 놓인 자리에 따라 크게 달라진다(이번에는 9.7%). 글의 54.5% 는 새 노드의 부하 54488 과 맞는다(옮겨진 키는 모두 새 노드로 간다).
- 실험 기록(가지치기 `EXPLAIN` · PK 거부 · 범위 밖 INSERT · `ERROR 1503` · `ERROR 1526` · 짧은 범위 가지치기)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 4줄. 대표 — "전 파티션을 훑는다" → "모든 파티션을 스캔한다"(정리 글 41줄 · 정답 2) · "그래프에서 하나만 튄다" → "그래프에서 한 샤드만 치솟는다" · "대조를 필수 관문으로 둔다" → "대조를 전환의 필수 조건으로 둔다".
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 4 · 구조 제안 1 · 확인하지 못함 1.

### 34-large-backfill-and-batch-dml

본 것: `2-summary.md` 290줄 · `1-question.md` 19줄 · `3-answer.md` 85줄(394줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:136 | 낡음 | "reliability `13-idempotency`(원고: …)" → "[reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md)(원고: …)" | 그 글이 없던 때에 링크 없이 적어 둔 줄이다. 지금은 `cs/reliability/13-idempotency/2-summary.md` 가 있다. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 UPDATE("table bloat, increased replica lag, and increased lock contention … smaller batches, possibly with a VACUUM operation on the table between batches. While there is no LIMIT clause for UPDATE … a self-join on the system column ctid"), 24.1.2("it will not return the space to the operating system, except in the special case where one or more pages at the end of a table become entirely free"), 27.2("For an asynchronous standby, the replay_lag column approximates the delay before recent transactions became visible to queries"), 19.11 `lock_timeout`("A value of zero (the default) disables the timeout"). MySQL 8.4 15.2.2("repeat the DELETE statement until the number of affected rows is less than the LIMIT value") · 15.2.17 · 17.3("commit transactions regularly, including transactions that issue only consistent reads") · `binlog_cache_size`("The size of the memory buffer to hold changes to the binary log during a transaction"). gh-ost `command-line-flags.md`(chunk-size "default is 1000; allowed range is 10 to 100000" · max-lag-millis 와 changelog 테이블의 heartbeat · nice-ratio "sleeps one millisecond for every millisecond spent copying rows" · critical-load "bail out immediately" · `critical-load-hibernate-seconds` · `critical-load-interval-millis`), Stripe 글(2017-02-02 · 네 단계 · 백필은 Part 1 안 · Hadoop 과 MapReduce), pg_repack 문서("without holding an exclusive lock on the processed tables during processing" · ACCESS EXCLUSIVE 는 처음과 끝에만).
- 계산: OFFSET 청크의 흐름을 손으로 다시 따라갔다 — k = 0 ~ 4 가 1000행씩 처리하고 k = 5 에서 남은 5,000행에 OFFSET 5000 이라 0행(처리 5,000 · 남은 5,000). 비멱등 재실행은 1000원이 앞 5,000행 4000원 · 뒤 5,000행 2000원.
- 실험 기록(1205 · 28 → 57 MB · 체크포인트 재실행 · `<=>`)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 1줄 — "배타 락을 쥐지 않고" → "배타 락을 잡지 않고".
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 35-bulk-file-import-export

본 것: `2-summary.md` 321줄 · `1-question.md` 18줄 · `3-answer.md` 101줄(440줄). 고친 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:142 | 이해 | 제안: 로컬 재현의 정규식 `'^[=+\-@\t\r]'` 에 LF 가 없다는 것을 한마디 덧붙이는 안 | 같은 글 137 · 242줄과 정답 9 의 위험 시작 문자 목록에는 LF(0x0A)가 있다(OWASP 의 지금 목록과 같다). 142줄은 그때 돌린 실험의 기록이라 고치지 않았다. | 제안 |

- 확인해서 맞은 것: RFC 4180(Informational · 2005-10 · "there is no formal specification in existence … seems to be followed by most implementations" · "should be enclosed in double-quotes" · "must be escaped by preceding it with another double quote" · "double quotes may not appear inside the fields" · ABNF 의 `file` 과 `escaped`), WHATWG Encoding(레이블 `ks_c_5601-1987` · `windows-949` · "This matches the KS X 1001 standard and the Unified Hangul Code, more commonly known together as Windows Codepage 949. It covers the Hangul Syllables block of Unicode in its entirety" · decode 의 BOM sniff 와 바이트 버리기), OWASP(시작 문자 `=` `+` `-` `@` 탭 · CR · LF · 전각 · 세 가지 완화 · "not reliable in Microsoft Excel after saving and re-opening" · 따옴표 안 탭 · "There is no universal CSV sanitization strategy that is safe for all spreadsheet applications and all downstream consumers"), Microsoft 지원 문서("normally if it was saved with BOM" · Power Query), PostgreSQL 17 COPY("more a convention than a standard" · "quoted values containing embedded carriage returns and line feeds" · `ON_ERROR` 의 "error converting a column's input value into its data type" · `LOG_VERBOSITY verbose` · "COPY TO STDOUT always sends "\n"") · 23.3 의 UHC 와 별칭 WIN949, MySQL 8.4 15.2.9("The LOCAL modifier has the same effect as IGNORE. This occurs because the server has no way to stop transmission of the file in the middle of the operation") · 8.1.6("By default, local_infile is disabled"), Java SE 21 `Files`(`readAllBytes` 의 `OutOfMemoryError` · `newBufferedReader` 의 `IOException`) · `Charset.decode` 와 `String(byte[], Charset)`("always replaces malformed-input and unmappable-character sequences").
- 코드 예: 정리 글의 파서를 그대로 떼어 Node 18 로 돌렸다 — 인용 필드의 쉼표 · `""` · 따옴표 안 CRLF · BOM 제거 · 3글자 청크와 16바이트 청크(`TextDecoder` 스트림)에서 같은 결과 · `1,"abc` → `line 1: unterminated quote` · `abc"def` → `quote inside unquoted field` · `""` → 한 행 · `maxField` 초과 → `field too long`. `TextDecoder('utf-8')` 는 BOM 을 지웠고 `Buffer.toString` 은 남겼다. Java 8(Nashorn)로 — `8C 63 B9 E6` 을 `EUC-KR` 로 읽으면 `MalformedInputException: Input length = 1` · `MS949` 로는 "똠방" · CP949 "홍길동"을 `new String(bytes, UTF_8)` 로 읽으면 `ȫ�浿`. `split(',')` 는 5칸.
- 실험 기록(COPY · LOAD DATA 의 오류 문구 · `ON_ERROR ignore` · `IGNORE` 의 값 변환 · 3948)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 07 의 합과 검사

- 본 줄 수 1,982. 고침: 사실 0 · 질문정답 2 · 낡음 4 · 이해 0 · 문장 8. 제안 2 · 확인하지 못함 2(둘 다 DDIA — 책). 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10 · 10 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 07 의 출처 대조로 바로잡은 것

되돌린 것은 없다. 질문정답 둘 · 낡음 넷을 출처를 새로 받아(jackson-databind 2.18 · 3.x, Spring Data Redis 4.0.x, MySQL 8.4 19.1.6.2) 또는 링크가 가리키는 파일로 대조했고 모두 맞았다. 31번의 낡음 수정이 남긴 어긋남만 고쳤다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 31 2-summary.md:60 · 3-answer.md:29 | 질문정답 | "기본값은 `true`다" → 정리 글 "기본값은 Jackson 2에서 `true`다(jackson-databind 2.x 소스)" · 정답 4 "Jackson 2의 … 기본값은 `true`다(3.0부터는 `false`)" | 64줄에 "3.0부터는 `false`"를 더한 뒤 60줄과 정답 4 는 판 없이 `true` 라고만 적어 서로 어긋났다. jackson-databind 2.18 `FAIL_ON_UNKNOWN_PROPERTIES(true)` · 3.x `FAIL_ON_UNKNOWN_PROPERTIES(false)`. | 고침 |
| 31 2-summary.md:64 | 이해 | "이 절은 3.x 기준이다." → "이 절은 Spring Data Redis 3.x(Jackson 2) 기준이다." | 바로 뒤에 "Jackson 3.0부터는"이 붙어 "3.x"가 Jackson 3 으로도 읽혔다. | 고침 |

### 다음 묶음이 알아야 할 것 (묶음 07 뒤)

- 31 ~ 35번도 문서 인용 · 기본값 · 절 번호는 모두 맞았다. 결함은 (가) 질문이 묻는 것이 정답과 원고에만 있고 정리 글에 없는 곳(32번의 "복제가 못 푸는 것" · `AFTER_COMMIT`), (나) 뒤에 생긴 글을 링크 없이 번호만 적어 둔 "관련 주제" 줄(reliability 13 · 29번, distributed 06 · 07 · 10번), (다) 한 판의 기본값을 판 이름 없이 적은 곳(Jackson 2 의 `FAIL_ON_UNKNOWN_PROPERTIES` — 3.0 부터 `false`)에서 나왔다.
- 32 · 33번은 원고를 "원본"이라 부른다. 33번은 재샤딩의 "원본" 샤드와 섞이고 질문 7 의 글에도 들어 있어 제안으로만 남겼다. 36번부터도 "원본"이 두 뜻으로 쓰이는지 먼저 본다.
- 웹 아카이브의 `id_` 주소는 gzip 으로 온다 — `curl --compressed` 로 받는다. 받아 둔 것: MySQL 8.4 복제 여섯 쪽 · 파티셔닝 여덟 쪽 · LOAD DATA · DELETE · UPDATE, PostgreSQL 17 의 26.2 · 26.4 · 19.5 · 19.6 · 19.11 · 9.28 · 5.12 · COPY, RFC 4180, WHATWG Encoding.

## 묶음 08 (2026-12-23 · 기준 `6d8c0585`)

36 ~ 40번에는 `4-study.md` 가 없어 세 파일만 보았다. 새로 받은 출처: PostgreSQL 17 문서(8.14 · 64.2 ~ 64.6 · 11.2 · 11.10 · F.6) · 9.6 문서 11.2 · 10 과 19 의 릴리스 노트, PostgreSQL 소스 REL_17_STABLE(`access/hash/` 의 README · `hash.c` · `hashutil.c` · `hashinsert.c` · `hashpage.c` · `hash.h` · `brin.c`), MySQL 8.4 문서 아홉 쪽(웹 아카이브), RocksDB main 의 `options.h` · `advanced_options.h` · `table.h` · `column_family.cc` · `compaction_iterator.cc` 와 위키 저장소, ClickHouse 문서 셋 · 26.3 릴리스 글 · `Settings.cpp`, Apache Parquet Concepts, Neo4j Cypher Manual. CMU 15-445 노트(L1 · L2 · L5 · L7 · L9 · L12)는 앞 묶음이 받아 둔 것을 썼다. 받아 둔 원문은 저장소에 싣지 않았다.

### 36-data-models-document-graph

본 것: `2-summary.md` 270줄 · `1-question.md` 18줄 · `3-answer.md` 77줄(365줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:44 | 사실 | "이름 붙은 필드와 값(스칼라·배열·중첩 문서)의 계층으로 레코드를 저장한다." → "이름 붙은 필드와 값의 계층으로 레코드를 저장한다. 값은 스칼라·배열이거나 다른 문서를 가리키는 포인터다." | 이 줄이 근거로 든 CMU 15-445 Fall 2024 Lecture #01 §7: "The document data model is a collection of record documents containing a hierarchy of named field/value pairs. A field's value can be either a scalar type, an array of values, or a pointer to another document." <https://15445.courses.cs.cmu.edu/fall2024/notes/01-relationalmodel.pdf> | 고침 |
| 2-summary.md:125 · 268 | 사실 | "한 경로 안에서 같은 간선은 다시 안 지나지만" → "한 `MATCH` 결과 안에서 같은 간선은 다시 안 지나지만" · 근거 줄의 "(기본: 한 경로에서 같은 관계 재사용 안 함)" → "(기본: 한 `MATCH` 결과에서 같은 관계를 다시 지나지 않음, 노드는 다시 지날 수 있음)" | Neo4j Cypher Manual "Paths with unique relationships": "By default Cypher does not allow the same relationship to be traversed more than once in a given MATCH result, regardless of the direction it is traversed in. The same restriction does not hold for nodes, which may be re-traversed any number of times in a matched path." 범위가 경로 하나가 아니라 `MATCH` 결과 하나다. | 고침 |
| 2-summary.md:268 | 낡음 | `<https://neo4j.com/docs/cypher-manual/current/patterns/reference/>` → `<https://neo4j.com/docs/cypher-manual/current/patterns/unique-relationship-paths/>` | 옛 주소는 지금 301 로 `patterns/` 첫 쪽에 떨어지고, 그 이름의 글은 `patterns/unique-relationship-paths/` 에 있다(둘 다 직접 받아 확인). | 고침 |
| 2-summary.md:17 | 이해 | "얽힌 관계(…)는 표와 조인으로 쓰면 쿼리가 길고 깊이를 미리 모른다." → "얽힌 관계(…)는 몇 단계를 따라가야 할지 미리 알 수 없다. 그래서 표와 조인으로 쓰면 쿼리가 길어진다." | "깊이를 미리 모른다"는 표로 쓴 결과가 아니라 데이터의 성질이고, 쿼리가 길어지는 까닭이다(같은 글 104 · 115줄과 정답 6). 앞뒤가 뒤집혀 읽혔다. | 고침 |
| 2-summary.md:58 | 이해 | "논리적으로 한 값이라 한 번에 읽힌다는 뜻이다." → "그러니 여기서 지역성은 디스크에서 붙어 있다는 뜻이 아니라, 논리적으로 한 값이라 한 번에 읽힌다는 뜻이다." | 주어가 없어 무엇이 "뜻이다"인지 읽히지 않았다. 앞 문장(큰 `jsonb` 는 TOAST 로 따로 청크 저장)과 윗줄(지역성)을 잇는 말이다. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 8.14("stores an exact copy of the input text, which processing functions must reparse on each execution" · "slightly slower to input … significantly faster to process" · "all the key/value pairs are kept. (The processing functions consider the last value as the operative one.)" · `\u0000` 과 numeric 범위) · 8.14.2("any update acquires a row-level lock on the whole row. Consider limiting JSON documents to a manageable size") · 8.14.4 · 5.5.1("a check constraint is satisfied if the check expression evaluates to true or the null value") · 65.2 TOAST. MySQL 8.4 13.5(자동 검증 · "last duplicate key wins") · 15.1.15 의 다중 값 인덱스. CMU Lecture #02 §1("SQL:2023 Property Graph Queries, Multi-Dimensional Arrays"). PostgreSQL 19 가 2026-11-19 에 나왔지만 릴리스 노트와 SQL 명령 목록에 속성 그래프 항목이 없다 — "PostgreSQL 17 … 은 이를 지원하지 않는다"는 그대로 맞다.
- DDIA 2장: 원서는 열지 못했고, 글이 스스로 밝힌 대로 번역 저장소 Vonng/ddia 의 1판 2장으로 대조했다(임피던스 불일치 · 지역성과 "전체를 다시 쓴다" · IMS 의 "复制（非规范化）数据或手动解决引用" · 암묵적 스키마와 정적/동적 타입 비유 · MySQL `ALTER TABLE` 의 전체 복사 · 예 2-2 · 예 2-4 의 Cypher 네 줄 · "4 行 … 29 行" · 트리플 저장소 · "关系模型和文档模型的混合"). 그 저장소의 파일 자리는 `ch2.md` 에서 `content/v1/zh/data-models.md` 로 옮겨졌다 — 근거 줄의 "`ch2`로 대조"는 그때의 기록이라 그대로 두었다.
- 이 글의 "원본"(212줄 "원본 변경 이벤트")은 복사본의 원본 한 뜻으로만 쓰였다.
- 실험 기록(22P02 · 3140 · 3156 · 3819 · 23514 · WAL 422KB · `CREATE PROPERTY GRAPH` 문법 오류)은 다시 돌리지 못해 읽어서 맞춰 보았다. (31 + 0 + 40) / 3 = 23.67 · (31 + 40) / 2 = 35.5.
- 문장 다듬기: 없음(위의 이해 둘이 전부다).
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 37-row-vs-column-storage

본 것: `2-summary.md` 221줄 · `1-question.md` 17줄 · `3-answer.md` 86줄(324줄). 고친 것 없음 — 본 것 · 문제 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:215 | 사실 | DDIA 1판 3장의 절 이름 "Column-Oriented Storage" | 책이라 원문을 열지 못했다. 글도 "이 노트의 수치는 인용하지 않았다"고 적어 두었다. 고치지 않았다. | 확인하지 못함 |

- 확인해서 맞은 것: CMU 15-445 Fall 2024 L5(NSM "Inefficient for scanning large portions of the table and/or a subset of the attributes" · DSM "Reduces the amount of I/O wasted per query" · "Slow for point queries, inserts, updates, and deletes because of tuple splitting/stitching" · "The most commonly used approach is fixed-length offsets" · "A less common approach is to use embedded tuple ids" · PAX 의 행 그룹 · 비트맵은 "only practical if the value cardinality is low" · Roaring · order-preserving). Apache Parquet Concepts("A row group consists of a column chunk for each column" · "guaranteed to be contiguous in the file" · "Column chunks are divided up into pages"). ClickHouse 문서 ALTER("asynchronous background processes" · "mutations execute by rewriting whole data parts" · "There is no atomicity … a SELECT query that started executing during a mutation will see data from parts that have already been mutated along with data from parts that have not been mutated yet" · `system.mutations`) · ALTER UPDATE("unlike similar queries in OLTP databases this is a heavy operation not designed for frequent use" · `IN PARTITION`) · UPDATE("Lightweight updates are currently beta" — 오늘도 베타다) · 26.3 릴리스 글("starting with 26.3 LTS, asynchronous inserts are enabled by default") · master 의 `Settings.cpp`(`DECLARE(Bool, async_insert, true, …` · `{"26.2", false, true, "Enable async inserts by default."}`).
- ClickHouse 문서의 세 주소(`/docs/sql-reference/statements/…`)는 지금 `/docs/reference/statements/…` 로 넘겨 준다. 옛 주소로도 같은 글이 열려 그대로 두었다.
- 압축 실험: 같은 꼴의 합성 데이터(10만 행 · country 5종 · status 3종 · amount 1 ~ 10만 무작위)를 Python 3 zlib 레벨 6 으로 다시 돌렸다 — 원문 2,243,212바이트 · 행 단위 660,099 · 칼럼별 572,513(id 212,846 · country 46,078 · status 39,164 · amount 274,425) · 정렬 뒤 country 333 · status 1,589 · status 연속 구간 66,634 → 15 · country 5. 난수가 달라 끝자리만 다르고 글의 수와 같은 크기다(id 는 글자까지 같다). 6667페이지 × 8KB = 52MB · 4바이트 × 10만 = 400KB.
- PostgreSQL 실험(443 · 6667 버퍼)은 다시 돌리지 못해 06번 6절의 표와 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 38-lsm-storage-engine

본 것: `2-summary.md` 240줄 · `1-question.md` 18줄 · `3-answer.md` 94줄(352줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:13 | 이해 | "결산 때 옛 줄을 정리한다(초안 §2와 같은 비유)." → "결산 때 옛 줄을 정리한다(기존 초안 [systems/lsm-tree](../../systems/lsm-tree/2-summary.md) §2의 "기존 것은 고치지 않고 새로 쓰고, 읽을 때 최신 것을 우선한다"를 비유로 옮긴 것이다)." | "초안"이 무엇인지는 220줄에 가서야 나온다(처음 나온 자리에 풀이가 없었다). 또 그 초안 §2 에는 회계 비유가 없고 같은 생각이 글로 있다("기존 것 안 고치고 새로 (42,"B")를 쓴다 … 읽을 때 최신 것을 우선하면 된다") — "같은 비유"가 맞지 않았다. | 고침 |
| 2-summary.md:75 | 이해 | "한 바이트가 L1 아래로 내려갈 때마다 그 레벨의 약 10배와 섞여 다시 쓰인다." → "한 바이트가 L1 아래로 한 레벨 내려갈 때마다, 약 10배 큰 다음 레벨의 데이터와 섞여 다시 쓰인다." | "그 레벨의 약 10배"가 무엇의 10배인지 읽히지 않았다. Tuning Guide: "when a byte from level 1 is compacted into level 2, it is compacted with 10 bytes from level 2 (because level 2 is 10x bigger)". 정답 4 의 말과 맞췄다. | 고침 |
| 2-summary.md:164 | 이해 | 코드 주석 "소비한 구간 [head, tail) 을 한 번에 지운다" → "소비한 구간 [oldHead, newHead) 를 한 번에 지운다" | 바로 아랫줄이 `db.deleteRange(keyOf(queueId, oldHead), keyOf(queueId, newHead))` 다. `tail` 이라는 이름은 코드에 없다. | 고침 |
| 2-summary.md:239 | 사실 | DDIA 1판 3장의 절 이름 "SSTables and LSM-Trees" · O'Neil 외 논문의 서지(Acta Informatica, 1996) | 책과 논문 원문을 열지 못했다(글도 "원문 미열람"이라 적었다). 고치지 않았다. | 확인하지 못함 |

- 확인해서 맞은 것(RocksDB main, 오늘): `options.h`(`write_buffer_size = 64 << 20` · `level0_file_num_compaction_trigger = 4` · `max_bytes_for_level_base = 256 * 1048576`) · `advanced_options.h`(`max_write_buffer_number = 2` · `level0_slowdown_writes_trigger = 20` · `level0_stop_writes_trigger = 36` · `max_bytes_for_level_multiplier = 10` · soft `64 * 1073741824ull` · hard `256 * 1073741824ull` · `level_compaction_dynamic_level_bytes = true` 와 "from an empty DB, we make last level the base level" 주석 · `SkipListFactory`) · `table.h`(`filter_policy = nullptr` · `block_size = 4 * 1024`) · `column_family.cc`("Stalling writes because we have %d level-0 files" · "Stopping writes because of estimated pending compaction bytes" · `max_write_buffer_number > 3 && num_unflushed_memtables >= max_write_buffer_number - 1`) · `compaction_iterator.cc` 의 `KeyNotExistsBeyondOutputLevel`. 위키 Tuning Guide(세 증폭의 정의와 예 · "(512 MB + 512 MB + 5GB + 51GB + 512GB) / (500GB) = 1.14" · "1 + 2 + 10 + 10 + 10 = 33" · "number_of_level0_files + number_of_non_empty_levels" · "Default bits_per_key is 10, which yields ~1% false positive rate" · "Block size is 4KB by default" · Universal 의 "temporarily increase size amplification by a factor of two" 와 샤딩 권고 · `max_size_amplification_percent` 200), Write Stalls("typically 1ms" · "if one column family triggers write stall, the whole DB will be stalled" · `no_slowdown` → `Status::Incomplete()` · 조절 수단 넷 · FAQ 안내), Compaction("Rocksdb implements Tiered+Leveled (termed Level Compaction in the code)" · "Classic Leveled compaction, introduced by LSM-tree paper by O'Neil et al, minimizes space amplification at the cost of read and write amplification" · "Tiered compaction minimizes write amplification at the cost of read and space amplification"), Overview("The default implementation of the memtable for RocksDB is a skiplist. The skiplist is a sorted set, which is a necessary construct when the workload interleaves writes with range-scans" · "removes duplicate and overwritten keys in the memtable when it is flushed"), Delete A Range Of Keys(MyRocks 의 테이블 ID 접두사 · "the chunk of tombstones may slow down iterators" · `SingleDelete` · `NewCompactOnDeletionCollectorFactory` · "For users of RocksDB 5.18+, the native DeleteRange function"), Implement Queue Service(`<queue_id, sequence_id>` · big endian · `Seek(<queue_id, 0>)` 와 마지막 항목의 `Next()` · `iterate_upper_bound`).
- 계산: (1 − e^(−0.7))^7 = 0.0082 · 569 / 500 = 1.138 · 500 / 50 = 10. tombstone 모형의 수는 손으로 맞춰 보았다 — flush 만 한 상태에서 값 99,000 + tombstone 99,000 + 살아 있는 첫 키 1 = 198,001, 병합 뒤 tombstone 99,000 + 1 = 99,001.
- 08번에서 옮긴 수(WAL 1.6배 · 건드린 버퍼 2.7배 · 잎 밀도 66%)는 08번 정리 글의 90 · 213 · 243줄과 같다.
- 초안을 가리키는 다른 자리(「[Claude 추가]」 A · B · C)는 그 초안의 절과 맞는다.
- 문장 다듬기: 없음(위의 이해 셋이 전부다).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 39-hash-indexes

본 것: `2-summary.md` 248줄 · `1-question.md` 17줄 · `3-answer.md` 75줄(340줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:115 | 질문정답 | "3000행에서 버킷이 10개(307 × 10 = 3070), 10만 행에서 326개(maxbucket 325)였다." → "빈 테이블에 만든 인덱스는 버킷 8개(`maxbucket = 7`)로 시작했다(처음 버킷 수는 인덱스를 만들 때 어림한 행 수로 잡는다 — hash.c `hashbuild`). 307 × 8 = 2456행을 넘기 전인 1000·2000행에서는 그대로 8개였고, 3000행에서 10개(307 × 10 = 3070), 10만 행에서 326개(maxbucket 325)였다." | 질문 4 가 1000 · 2000 · 3000행의 버킷 수를 묻는데 처음 버킷 수 8 은 정답 4 에만 있었다(정리 글만으로는 1000 · 2000행의 답이 나오지 않는다). 수는 정답 4 의 실험 기록 그대로다. 덧붙인 까닭은 REL_17_STABLE `hash.c` `hashbuild`: `estimate_rel_size(heap, NULL, &relpages, &reltuples, &allvisfrac);` → `num_buckets = _hash_init(index, reltuples, MAIN_FORKNUM);` 와 `hashpage.c` 의 `dnumbuckets = num_tuples / ffactor`. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 64.6("support only single-column indexes and do not allow uniqueness checking" · "support only the = operator" · "stores just the 4-byte hash value … may be much smaller than B-trees … makes all hash index scans lossy" · "an unbalanced hash index might actually be worse than a B-tree" · "most suitable for unique, nearly unique data" · 부분 인덱스 · "no provision to shrink a hash index, other than by rebuilding it with REINDEX. There is no provision for reducing the number of buckets" · "exactly one existing bucket will need to be "split"" · "The expansion occurs in the foreground, which could increase execution time for user inserts" · 페이지 안 정렬과 "no assumption about the relative ordering of hash codes across different index pages") · 64.1.4.3 Deduplication · F.23 pageinspect · F.31 pgstattuple. 소스: `hashutil.c` 의 `bucket = hashkey & highmask; if (bucket > maxbucket) bucket = bucket & lowmask;` · `hashinsert.c` 의 `(double) metap->hashm_ffactor * (metap->hashm_maxbucket + 1)` · `hashpage.c` 의 `new_bucket = metap->hashm_maxbucket + 1; old_bucket = (new_bucket & metap->hashm_lowmask);` 와 주석 "if there is any pending scan, the split will give up which is not good, but harmless" · `hash.h` 의 `HASH_DEFAULT_FILLFACTOR 75` · README("we try to estimate the required index size"). 9.6 문서 11.2("Hash index operations are not presently WAL-logged … hash index use is presently discouraged") · 10 릴리스 노트("Add write-ahead logging support to hash indexes"). MySQL 8.4 10.3.9("used only for equality comparisons that use the = or <=> operators" · ORDER BY · 행 수 추정) · 17.5.3("built on demand" · "a source of contention under heavy workloads" · "consider running benchmarks with it enabled and disabled" · SEMAPHORES 와 `btr0sea.c`) · 17.14(`innodb_adaptive_hash_index` 기본 OFF · "Before MySQL 8.4, this option was enabled by default" · parts 기본 8) · 18.3("They use hash indexes by default"). CMU L7("Typically the new hash table is twice the size" · 확장 해싱의 "most significant bits" · 선형 해싱의 split pointer).
- 계산: 그림의 확장 해싱을 손으로 다시 따라갔다(5 = 101 → 01 로 B 분할 · 12 = 1100 → 00 로 디렉터리 두 배 · 8 → 000 · 4 와 12 → 100). 13 & 15 = 13 > 9 → 13 & 7 = 5 · 10 & 7 = 2. `ffactor` 307 = 8192 × 75% ÷ 20바이트. 307 × 9 = 2763 < 3000 ≤ 3070 · 307 × 325 = 99,775 < 100,000 ≤ 100,082 — 10개와 326개가 맞는다. 20만 행 뒤에 만든 인덱스의 768 버킷은 200000 / 307 = 651 을 `_hash_spareindex` 의 다음 단계 경계로 올린 값이다.
- 실험 기록(Note 3502 · `INDEX_TYPE = BTREE` · 24 MB 대 12 MB · `overflow_pages = 110` · 111 버퍼)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- Litwin 1980 · Fagin 1979 는 글이 이미 "원문 미열람 [?]"로 적어 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 40-filters-and-specialized-indexes

본 것: `2-summary.md` 285줄 · `1-question.md` 18줄 · `3-answer.md` 67줄(370줄). 고친 것 없음 — 본 것 · 문제 없음.

- 확인해서 맞은 것: CMU L9("a Bloom filter guarantees that it will never has false negatives" · Counting Bloom filter "Deletion is possible" · Cuckoo filter · "PostgreSQL's Generalized Inverted Index uses a B+tree to build the term dictionary") · L12(프로브 단계의 Bloom Filter · sideways information passing). RocksDB 위키 Bloom Filter("9.9 bits per key (1% false positive rate)" · "15.5 bits per key (0.1% false positive rate)"). PostgreSQL 17 F.6("most useful when a table has many attributes and queries test arbitrary combinations of them. A traditional btree index is faster than a bloom index" · "only support equality queries" · "The default is 80 bits" · `col1 — col32`) · 64.4("stores a set of (key, posting list) pairs … Each key value is stored only once") · 64.4.4.1("When the table is vacuumed or autoanalyzed, or when gin_clean_pending_list function is called, or if the pending list becomes larger than gin_pending_list_limit" · "searches must scan the list of pending entries" · "an update that causes the pending list to become "too large" will incur an immediate cleanup cycle" · `fastupdate` 끄기) · 64.4.5 · 64.5.1.1("page ranges that are already summarized will cause the summary information to be updated" · "does not automatically acquire a summary tuple" · `autosummarize` "which it isn't by default" · `brin_summarize_new_values`) · 64.5.2(minmax · inclusion · bloom · minmax-multi) · `brin.c`("For page ranges with no indexed tuple, we must return the whole range") · F.33("the search string need not be left-anchored" · "a pattern with no extractable trigrams will degenerate to a full-index scan") · 11.2("if your database does not use the C locale you will need to create the index with a special operator class" · GiST 의 nearest-neighbor) · 11.10(`text_pattern_ops`) · 64.2("B-trees, R-trees and many other indexing schemes can be implemented in GiST") · 64.3(quad-trees · k-d trees · radix trees). MySQL 8.4 14.9.6(`innodb_ft_min_token_size`) · 14.9.8("converted to a union of ngram terms" · "converted to an ngram phrase search" · 최소 길이 설정은 ngram 에서 무시) · 17.14(`innodb_ft_min_token_size` 기본 3) · 13.4.10("SPATIAL INDEX creates an R-tree index" · `NOT NULL`) · 10.3.3(SRID 제한 칼럼) · 13.4.11(`MBRContains`).
- 계산: 블룸 필터 그림의 켜진 비트(2 · 7 · 9 · 11 · 14)와 화살표 자리 · C 와 D 의 답을 손으로 맞춰 보았다. bloom 인덱스 393 페이지는 항목 16바이트(TID 6 + 서명 10) × 20만 ÷ 8KB 와 맞고, BRIN 의 `lossy=256` 은 128페이지 범위 둘이다. 17 MB ≈ 2240 블록.
- 실험 기록(pg_trgm · GIN 적재 75 ms 대 2982 ms · BRIN · GiST · MySQL FULLTEXT)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 08 의 합과 검사

- 본 줄 수 1,751. 고침: 사실 2 · 질문정답 1 · 낡음 1 · 이해 5 · 문장 0. 제안 0 · 확인하지 못함 2(DDIA 3장의 절 이름 둘 — 책). 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 8 · 9 · 8 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 08 의 출처 대조로 바로잡은 것

통째로 되돌린 것은 없다. 사실 둘 · 낡음 하나 · 질문정답 하나를 출처를 새로 받아(Neo4j Cypher Manual, PostgreSQL REL_17_STABLE 의 `hash.c` · `hashpage.c` · `hashinsert.c` · `hashutil.c`, 웹 아카이브의 CMU L1, RFC 8259) 대조했다. Cypher 의 규칙과 옮겨 간 주소, 39번의 처음 버킷 수는 맞았고, 36번의 문서 모델 정의는 고친 문장이 글의 다른 줄과 어긋나 바로잡았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 36 2-summary.md:44 | 사실 | "값은 스칼라·배열이거나 다른 문서를 가리키는 포인터다." → "값은 스칼라·배열·다른 문서다(CMU 노트의 말로는 "다른 문서를 가리키는 포인터"). … JSON에서는 다른 문서를 값 자리에 그대로 중첩해 넣을 수 있다(RFC 8259 §3)." | CMU L1 §7 의 글자는 "a pointer to another document" 가 맞다. 그러나 그것만 옮기면 중첩 문서가 빠져, 같은 글의 그림("포함 관계 = 중첩" · `contact_info{ }`)과 정답 1("연락처는 중첩 객체다")에 어긋난다. RFC 8259 §3: "A JSON value MUST be an object, array, number, or string, or one of the following three literal names". <https://www.rfc-editor.org/rfc/rfc8259.txt> | 고침 |
| 36 2-summary.md:58 | 이해 | "여기서 지역성은" → "이런 값에서 지역성은" | "여기서"가 절 전체로 읽히면 윗줄의 "보통 하나의 연속된 문자열로 저장되므로"와 어긋난다. TOAST 로 나뉘는 큰 `jsonb` 값에만 하는 말이다. | 고침 |
| 38 2-summary.md:13 | 이해 | 따옴표 안의 "기존 것은 고치지 않고 새로 쓰고, 읽을 때 최신 것을 우선한다" → "기존 것 안 고치고 새로 … 쓴다", "읽을 때 최신 것을 우선하면 된다" | 따옴표로 묶었는데 초안(`cs/systems/lsm-tree/2-summary.md` 39줄)의 글자와 달랐다. | 고침 |

### 다음 묶음이 알아야 할 것 (묶음 08 뒤)

- 36 ~ 40번도 문서 인용 · 기본값 · 절 번호 · 소스의 식은 모두 맞았다(RocksDB main 의 기본값과 ClickHouse 26.3 의 `async_insert` 도 오늘 그대로다). 결함은 (가) 근거로 든 문서보다 좁거나 다르게 옮긴 한 구절(CMU 의 "pointer to another document" · Cypher 의 "in a given MATCH result"), (나) 옮겨 간 외부 문서 주소(Neo4j), (다) 글 뒤쪽에서야 풀리는 가리킴말("초안")과 주어가 빠진 문장, (라) 질문이 묻는 수가 정답에만 있는 곳(39번의 처음 버킷 수)에서 나왔다.
- 41번부터는 `systems/…` 의 옛 초안을 "초안" · "원본"이라 부르는 글이 더 나올 수 있다 — 처음 나온 자리에 무엇을 가리키는지 있는지 먼저 본다.
- 받아 둔 것: PostgreSQL 17 의 색인 장(64.2 ~ 64.6)과 해시 소스 일곱 파일 · `brin.c`, RocksDB 위키 저장소 전체와 main 의 헤더 넷, MySQL 8.4 의 JSON · 해시 · FULLTEXT · SPATIAL 아홉 쪽, ClickHouse ALTER · UPDATE 문서, Vonng/ddia 1판 2장(`content/v1/zh/data-models.md` — 옛 `ch2.md` 자리는 404 다).

## 묶음 09 (2026-12-23 · 기준 `81fd2325`)

이 다섯 주제에도 `4-study.md` 가 없다. 새로 받은 것: PostgreSQL REL_17_STABLE 의 `tuplesort.c` · `nodeAgg.c` · `buffile.c` · `fd.c` · `postmaster.c` · `checkpointer.c` · `xact.c` · `xlogutils.c` · `backend_startup.c` · `md.c` · `transam/README`, PostgreSQL 17 문서(5.9 · CREATE POLICY · CREATE VIEW · SET · PREPARE TRANSACTION · 19.5), CMU 15-445 Fall 2024 L11 노트(웹 아카이브), MySQL 8.4 문서 일곱 쪽(웹 아카이브)과 `log0recv.cc`, ClickHouse 저장소 `26.8` 가지의 소스 다섯 파일과 `docs/` 열다섯 쪽 · `master` 의 설정 파일 둘, Prometheus storage 문서, RRDtool `rrdcreate` 문서. 저장소에 싣지 않았다.

### 41-sorting-and-aggregation

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 88줄(401줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:67 | 사실 | "(`tuplesort.c`의 `TSS_BOUNDED` 주석: 힙 정렬이 퀵소트보다 싸지는 지점의 휴리스틱)" → "(`tuplesort.c` `tuplesort_puttuple_common`의 주석: …)" | 그 말은 상태 이름 `TSS_BOUNDED` 의 주석("Loading tuples into bounded-size heap")이 아니라 `tuplesort_puttuple_common` 안의 주석에 있다: "We do so if the input tuple count exceeds twice the desired tuple count (this is a heuristic for where heapsort becomes cheaper than a quicksort), or if we've just filled workMem and have enough tuples to meet the bound." 바로 아랫줄(68줄)도 같은 함수를 가리킨다. <https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/utils/sort/tuplesort.c> | 고침 |

- 확인해서 맞은 것: `tuplesort.c` 머리 주석("The algorithm we use is a balanced k-way merge. Before PostgreSQL 15, we used the polyphase merge algorithm (Knuth's Algorithm 5.4.2D)" · "now we always use quicksort for run generation" · "loading about workMem/M bytes from each tape in turn" · "The final merge is then performed on-the-fly … this saves one cycle of writing all the data out to disk and reading it in") · 조건식 `state->memtupcount > state->bound * 2 || (state->memtupcount > state->bound && LACKMEM(state))` · `make_bounded_heap` 의 "Reverse sort direction so largest entry will be at root" · `"top-N heapsort"`. `nodeAgg.c`("we enter "spill mode". In spill mode, we advance the transition states only for groups already in the hash table … spilled in a partitioned manner … it must be spilled recursively" · `HASHAGG_MIN_PARTITIONS 4` · `HASHAGG_MAX_PARTITIONS 1024` · "HyperLogLog is used for estimating the cardinality of the spilled tuples" · `used_bits`). PostgreSQL 17 19.4.1(`work_mem` "four megabytes (4MB)" · "the total memory used could be many times the value of work_mem" · "Sort operations are used for ORDER BY, DISTINCT, and merge joins. Hash tables are used in hash joins, hash-based aggregation, memoize nodes and hash-based processing of IN subqueries" · `hash_mem_multiplier` 2.0 와 "Consider increasing hash_mem_multiplier …") · 19.4.2(`temp_file_limit` "-1 (the default) means no limit" · "A transaction attempting to exceed this limit will be canceled") · 19.8(`log_temp_files` -1 · "when it is deleted"). 메시지 꼴: `fd.c` 의 "temporary file: path \"%s\", size %lu" · "temporary file size exceeds temp_file_limit (%dkB)" · `buffile.c` 의 "could not write to file \"%s\": %m" · `postmaster.c` 의 "%s (PID %d) was terminated by signal %d: %s" · "Failed process was running: %s" · `errcodes.txt` 의 53400 `configuration_limit_exceeded`. CMU L11("1 + ⌈log_{B−1}⌈N/B⌉⌉ passes" · "2N × (# of passes)" · "can combine up to B − 1 runs in each pass" · h1 분할과 h2 재해시 · "(COUNT, SUM) for AVG" · "hashing is always more efficient unless the data is already sorted beforehand"). MySQL 8.4 10.2.1.16(`Sort_merge_passes` · "Change the tmpdir system variable to point to a dedicated file system with large amounts of free space" · `filesort_summary`) · 10.4.4(`tmp_table_size` "16777216 bytes (16 MiB)" · `temptable_max_ram` "3% of the total memory available on the server, with a minimum of 1 GB and a maximum of 4 GB" · `temptable_max_mmap` "The default value is 0 (disabled)" · `Created_tmp_disk_tables` 의 알려진 한계 · `physical_ram` · `physical_disk`) · 7.1.8(`sort_buffer_size` 262144).
- 계산: 26936 kB ÷ 8 = 3,367 페이지 · ⌈3,367 / 512⌉ = 7 · 2 × 3,367 × 2 = 13,468 · 4 MB × 2.0 = 8 MB · 5 노드 × 100 세션 = 500배.
- 실험 기록(`external merge` 855 ms 대 `quicksort` 1033 ms · `COLLATE "C"` · `top-N heapsort 26kB` · 해시 집계 5배치 · MySQL 101청크)은 다시 돌리지 못해 읽어서 맞춰 보았다. "3배 빨라졌다"는 855 → 323 ms 가 2.6배, 1033 → 342 ms 가 3.0배다 — 어림으로 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 42-recovery-aries-checkpoints

본 것: `2-summary.md` 309줄 · `1-question.md` 20줄 · `3-answer.md` 87줄(416줄). 고친 것 없음 — 본 것 · 문제 없음.

- 확인해서 맞은 것: CMU L21("developed at IBM research in early 1990s" · STEAL + NO-FORCE · "Repeating History During Redo" · `flushedLSN` · `recLSN` · `MasterRecord` 표 · `pageLSN ≤ flushedLSN` · CLR 의 `undoNextLSN` 과 "they never need to be undone" · "the ATT contains every transcation without the TXN-END log record" · "The DPT contains all pages that are dirty in the buffer pool. It doesn't matter if the changes were caused by a transaction that is running, committed, or aborted" · 퍼지 체크포인트의 BEGIN · END 와 "the LSN of the <CHECKPOINT-BEGIN> record is recorded in the MasterRecord" · 재실행을 건너뛰는 세 조건 · "At the end of the redo phase, write TXN-END log records for all transactions with status COMMIT" · "pick the largest lastLSN across all transactions in the ATT"). PostgreSQL 17 28.5("A checkpoint is begun every checkpoint_timeout seconds, or if max_wal_size is about to be exceeded, whichever comes first. The default settings are 5 minutes and 1 GB" · "If no WAL has been written since the previous checkpoint, new checkpoints will be skipped even if checkpoint_timeout has passed") · 19.5.4(`recovery_prefetch`) · 19.8(`log_startup_progress_interval` "The default is 10 seconds" · `log_checkpoints` "The default is on") · PREPARE TRANSACTION("its state is fully stored on disk … even if a database crash occurs before the commit is requested"). 소스: `xlogutils.c` 의 `if (lsn <= PageGetLSN(BufferGetPage(*buf))) return BLK_DONE;` · `transam/README` 의 "there's never any need to flush an abort record, since the presumption after a crash would be that the transaction aborted anyway" · `xact.c` `RecordTransactionAbort` 의 `if (!TransactionIdIsValid(xid))` 조기 반환 · `checkpointer.c` 의 `(flags & CHECKPOINT_CAUSE_XLOG) && elapsed_secs < CheckPointWarning` 과 "checkpoints are occurring too frequently (%d seconds apart)" · `xlog.c` 의 `" wal"` · `" time"` · `backend_startup.c` 의 "the database system is in recovery mode"(DETAIL 없음) 과 "the database system is not yet accepting connections" + "Consistent recovery state has not been yet reached." · `postmaster.c` 머리 주석("able to recover from crashes of individual backends by resetting shared memory" · "so as not to become stuck if a crashing backend screws up locks or shared memory"). MySQL 8.4 17.18.2(복구 단계의 차례 · "three or four times the amount of time a transaction is active before it is interrupted" · "You cannot cancel transactions that are being rolled back" · "rolls back transactions that were not committed or in XA PREPARE state" · "performed by a background thread, executed in parallel with transactions from new connections" · `innodb_force_recovery` 3 이상) · 17.11.3("fuzzy checkpointing … in small batches" · "scans the log files forward from the checkpoint") · 17.6.5(`SET GLOBAL innodb_redo_log_capacity`) · 17.6.4 · 17.20.3(3 = `SRV_FORCE_NO_TRX_UNDO`) · XA Restrictions(`XA RECOVER`) · `log0recv.cc` 의 `if (recv->start_lsn >= page_lsn`.
- 계산: 예제의 분석 · 재실행 · 취소를 손으로 다시 따라갔다(ATT = {T1: 80} · DPT = {P1: 20, P2: 30, P3: 60} · 시작 20 · CLR 90 · 100 · 110 과 `undoNextLSN` 60 · 20 · 10). `0x207A5628 − 0x289D2C0` = 502,301,544 B = 479.0 MiB · `1/16C8D4E8 − 1/12B4E410` = 65.2 MiB · 913016863 − 865191733 = 47,825,130 B = 45.6 MiB · 22:03:02 → 22:07:27 = 4분 25초.
- 실험 · 관찰 기록(WAL 덤프 · `pg_controldata` · 크래시 복구 로그 · InnoDB LOG 절 · `MY-014084` 경고)은 다시 돌리지 못해 읽어서 맞춰 보았다. Mohan 외 1992 는 글이 이미 "원문 미열람"이라 적어 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 43-row-level-security

본 것: `2-summary.md` 285줄 · `1-question.md` 19줄 · `3-answer.md` 101줄(405줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:26 | 이해 | "…는 원고 [systems/postgres-rls](…)에 있다." → "…는 원고 [systems/postgres-rls](…)에 있다(아래의 "원본 「…」"은 모두 이 글의 절이다)." | 이 줄만 "원고"라 부르고 79 · 139 · 157 · 173줄과 질문 10 · 정답 3 은 같은 글을 "원본"이라 부른다. "원본"이 무엇인지 글 안에 없었다. 네 곳이 드는 절 이름(「기본 사용법 — USING vs WITH CHECK」 · 「함정 ② 정책 평가 비용」 · 「이중 방어선 — ORM 레벨 (Hibernate)」)과 옮긴 문장은 그 글의 97 · 123 · 140 · 151 · 155 · 166줄과 맞는다. 질문 글은 그대로 두었다. | 고침 |
| 2-summary.md:108 | 이해 | "…**에러**로 닫힌다. 둘 다 fail-closed다." → "…**에러**로 닫힌다. 한 번도 설정한 적 없는 세션(NULL)이면 비교가 NULL이 되어 0행이고, 한 번 `SET LOCAL`을 거친 세션(`''`)이면 에러다. 둘 다 fail-closed다." | "둘 다"가 가리키는 두 경우 가운데 하나(0행)가 문장에 없었다. 위 그림의 ① NULL 과 ③ `''` 가 그 둘이고, `tenant_id = NULL` 은 참이 아니라 행이 걸러진다(같은 글 199줄 "설정 없는 세션 → 0행 또는 에러"). | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 5.9("the table's owner is typically not subject to row security policies" · "a default-deny policy is used" · "Operations that apply to the whole table, such as TRUNCATE and REFERENCES, are not subject to row security" · "evaluated for each row prior to any conditions or functions coming from the user's query. (The only exceptions to this rule are leakproof functions …)" · "always the privilege of the table owner only" · "Referential integrity checks, such as unique or primary key constraints and foreign key references, always bypass row security … "covert channel"" · `row_security` 를 off 로 두면 "This does not in itself bypass row security; what it does is throw an error"). CREATE POLICY(`ON CONFLICT DO UPDATE` 의 "if the existing row does not pass the USING expressions, an error will be thrown … The same applies to an UPDATE action of a MERGE command" · MERGE 의 "the target relation's SELECT policies are applied to the updated row … except that an error is thrown if they are not satisfied" · PERMISSIVE 는 OR, RESTRICTIVE 는 AND). CREATE VIEW("by default, the row-level security policies of the view owner are applied … if the view has security_invoker set to true, then the policies and permissions of the invoking user are used instead"). SET("Issuing this outside of a transaction block emits a warning and otherwise has no effect"). 9.28(`current_setting` 의 "unless missing_ok is supplied and is true (in which case NULL is returned)" · `set_config(…, is_local)`). HikariCP `ProxyConnection.java` 의 `DIRTY_BIT_` 여섯(READONLY · AUTOCOMMIT · ISOLATION · CATALOG · NETTIMEOUT · SCHEMA). PgBouncer features 표(SET/RESET — 세션 Yes · 트랜잭션 Never). Hibernate 6.6 가이드("Filters apply to entity queries, but not to direct fetching, unless otherwise configured using the applyToLoadByKey flag" · 23.3.1 `@TenantId`). MySQL 8.4 15.1 의 문 목록(15.1.1 ~ 15.1.37)에 정책 문이 없다.
- 실험 기록(롤별 가시성 · 명령별 정책의 INSERT 구멍 · 세션 변수의 NULL → `''` · `DISCARD ALL` 뒤 `''` · `bigint = text` 연산자 없음 · 뷰 3행 · 유니크 위반 · `row_security = off` 에러)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 44-timeseries-resolution-tiers

본 것: `2-summary.md` 267줄 · `1-question.md` 18줄 · `3-answer.md` 90줄(375줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:238 | 이해 | "(원고 ops-patterns/17의 lateDrops)" → "([ops-patterns/17-timeseries](…)의 lateDrops)" | 이 글에서 "원고"는 `systems/timeseries-resolution-tiers` 다(18 · 55 · 251줄). `lateDrops` 는 그 글에 없고 `ops-patterns/17-timeseries/2-summary.md` 의 56 · 109 · 115 · 118줄에 있다 — 19줄이 따로 소개한 글이다. 정답 6 도 "(ops-patterns/17 lateDrops)"라고만 적는다. | 고침 |
| 2-summary.md:256 | 이해 | "범위 파티셔닝. 초안: [systems/partitioning-vs-sharding]" → "범위 파티셔닝. 원고: [systems/partitioning-vs-sharding]" | 같은 목록의 두 줄 위(254줄)는 같은 갈래의 글을 "원고"라 부른다. 한 목록 안에서 이름이 둘이었다. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 9.9.3(`date_bin` — "bins the input timestamp into the specified interval (the stride) aligned with a specified origin") · 24.1.2("it will not return the space to the operating system, except in the special case where one or more pages at the end of a table become entirely free and an exclusive table lock can be easily obtained" · VACUUM FULL 의 "requires extra disk space for the new copy of the table" 와 ACCESS EXCLUSIVE) · 절 번호 5.12 · 8.1 · 11.3. `md.c` 의 "could not extend file \"%s\": %m" 과 `errhint("Check free disk space.")`. Prometheus storage("If neither this flag nor storage.tsdb.retention.size is set, the retention time defaults to 15d" — 오늘의 문서도 같다). RRDtool `rrdcreate`("The purpose of an RRD is to store data in the round robin archives (RRA)" · consolidation function). MySQL 8.4 의 `ON DUPLICATE KEY UPDATE` 와 RANGE COLUMNS. 원고를 가리키는 55줄(재집계 표 · 정답 4번의 rollup of rollup)은 그 글의 124줄 절과 `3-answer.md` 4번에 있다.
- 계산: 182.5 × 86,400 = 15,768,000 · 604,800 · 129,600 · 17,520 · 182.5 × 24 = 4,380 · (10 × 100 + 1000 × 200) / 1010 = 199.0099 · 중앙값의 평균 (1 + 100) / 2 = 50.5 · `BETWEEN` 의 3601 + 3601 + 3600 = 10,802. 95줄의 N = 1 반례(01:59 에 온 00:59:30 행 — 02:05 잡은 [01:00, 02:00) 만 다시 계산)와 N = 2 를 손으로 따라가 맞았다(N × 1시간 ≥ 1시간 + 1시간).
- 실험 기록(롤업 두 번의 21,600 · 늦은 행의 3600 대 3601 · DETACH 3.4 ms · `n_dead_tup = 21600` · 두 DB 의 파티션 없음 에러 · DEFAULT 파티션 에러)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 45-clickhouse-mergetree

본 것: `2-summary.md` 348줄 · `1-question.md` 17줄 · `3-answer.md` 83줄(448줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:344 | 사실 | "PostgreSQL 17 문서 11.8 BRIN Indexes" → "PostgreSQL 17 문서 64.5 BRIN Indexes" | 그 주소의 쪽 제목은 "64.5. BRIN Indexes"다(17 의 11.8 은 Partial Indexes). 같은 영역의 08번 글도 "64.5 BRIN Indexes"로 적는다. <https://www.postgresql.org/docs/17/brin.html> | 고침 |
| 2-summary.md:79 | 이해 | "원본은 "INSERT 한 번 = 파트 하나"라고 요약한다." → "원본 노트 [systems/clickhouse-mergetree](…)(아래의 "원본"은 모두 이 글이다)는 "INSERT 한 번 = 파트 하나"라고 요약한다." | "원본"이 어느 글인지는 321줄에 가서야 나온다(처음 나온 자리에 풀이가 없었다). 그 글의 5 · 27 · 308줄에 그 요약이 있고, 81 · 127 · 227 · 271줄이 드는 절(「대응 관계부터 잡기」 · 「관련 설정」 · 「async_insert」 · 「모니터링 쿼리」)도 그 글에 있다. | 고침 |

- 확인해서 맞은 것(ClickHouse `26.8` 가지): `MergeTreeSettings.cpp` 의 기본값(`index_granularity` 8192 · `parts_to_delay_insert` 1000 · `parts_to_throw_insert` 3000 과 "Prior to version 23.6 this setting was set to 300" · `max_parts_in_total` 100000 · `max_delay_to_insert` 1 과 "Starting from version 23.1 formula has been changed to" · `min_delay_to_insert_ms` 10 · `max_avg_part_size_for_too_many_parts` 1 GiB · `old_parts_lifetime` 8 × 60 · `max_bytes_to_merge_at_max_space_in_pool` 150 GiB 와 "Corresponds roughly to the maximum possible part size created by an automatic background merge" · `default_min_bytes_for_wide_part` 10485760 과 Cloud 의 1 GiB · `non_replicated_deduplication_window` 0 · `index_granularity_bytes`). `Settings.cpp`(`async_insert` true · `wait_for_async_insert` true · `async_insert_max_data_size` 10485760 과 "Cloud default value: 104857600" · `async_insert_busy_timeout_max_ms` 200 과 Cloud 1000 · `_min_ms` 50 · `async_insert_max_query_number` 450 · `async_insert_use_adaptive_busy_timeout` true). `SettingsChangesHistory.cpp` 의 26.2 `{"async_insert", false, true, "Enable async inserts by default."}`. `MergeTreeData.cpp` `delayInsertOrThrowIfNeeded`(`parts_count_in_partition >= active_parts_to_throw_insert` · "Too many parts ({} with average size of {}) in table '{}'. Merges are processing significantly slower than inserts" · `getMaxPartsCountAndSizeForPartition` · "Delaying inserting block by {} ms. because there are {} parts …" · 테이블 전체 · 비활성 파트 · dead blob 의 같은 에러 코드). `AsynchronousInsertQueue.cpp` 의 `has_enough_queries`(`… && isDeduplicationEnabledForInsert`). 문서: MergeTree("Parts belonging to different partitions are not merged" · 마크 그림과 `[0, 3)` · `[6, 8)` · `[1, 3)` · `[7, 8)` · `[1, 10]` · "it is always more effective to use an index than a full scan" · "up to index_granularity * 2 extra rows in each data block" · "ClickHouse does not require a unique primary key"), Custom Partitioning Key("In 10-15 minutes after inserting" · "more than about a thousand partitions" · 파트 이름의 chunk level 과 mutation version · "Don't partition your data by client identifiers or names" · "unless targeting an observability use case where partitioning by day is common"), ReplacingMergeTree("Data deduplication occurs only during a merge. Merging occurs in the background at an unknown time"), sparse primary indexes(generic exclusion search · "order the primary key columns by cardinality in ascending order"), `_async_inserts.mdx`("default 100 MiB" — 글이 소스와 다르다고 적은 그대로다 · "Since version 24.2 … adaptive flush timeouts by default" · "there's no guarantee the data will be persisted" · "Since version 26.2 … automatic deduplication for asynchronous inserts" · `max_insert_block_size`), KB("Each synchronous INSERT creates at least one data part. If an insert contains rows for several partition values, ClickHouse can create one part for each affected partition"), ALTER … MODIFY ORDER BY("only columns added by the ADD COLUMN command in the same ALTER query"), Avoid OPTIMIZE FINAL("avoids merging parts larger than ~150 GB … OPTIMIZE FINAL ignores this safeguard" · "FINAL is okay to use if your queries are filtering on the same columns as those in your primary key"), `system.asynchronous_insert_log` 의 `status` Enum('Ok' · 'ParsingError' · 'FlushError') · `system.asynchronous_inserts`("pending asynchronous inserts in queue"). PostgreSQL 17 65.2("TOAST_TUPLE_THRESHOLD bytes (normally 2 kB)").
- 최신성: 저장소에는 오늘 `26.12` 가지까지 있다. `master` 의 `MergeTreeSettings.cpp` · `Settings.cpp` 에서 위 기본값을 다시 보았고 모두 26.8 과 같다. 글은 판을 "26.8"로 못 박아 적어 그대로 두었다.
- 계산: 1000 × (2000 − 1000 + 1) / (3000 − 1000) = 500.5 ms.
- 실험 기록(BRIN 24 kB 대 B-tree 6600 kB · `lossy=128` · recheck 19496)은 다시 돌리지 못해 읽어서 맞춰 보았다. 글이 스스로 "[?]"로 남긴 세 곳(마크 파일의 확장자 · 파티션 키를 제자리에서 바꾸는 법 · 디스크 부족 로그의 글자)은 그대로 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 09 의 합과 검사

- 본 줄 수 2,045. 고침: 사실 2 · 질문정답 0 · 낡음 0 · 이해 5 · 문장 0. 제안 0 · 확인하지 못함 0. 질문 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 10 · 10 · 9 · 8)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 09 의 출처 대조로 바로잡은 것

통째로 되돌린 것은 없다. 사실 둘은 출처를 새로 받아 대조했고 맞았다(`tuplesort.c` REL_17_STABLE 의 1265 ~ 1276줄 주석이 `tuplesort_puttuple_common` 안에 있다 · PostgreSQL 17 문서의 쪽 제목 "64.5. BRIN Indexes" 와 "11.8. Partial Indexes"). 이해 다섯 가운데 둘은 새로 쓴 말이 조금 넓어 좁혔다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 43 2-summary.md:108 | 이해 | "한 번 `SET LOCAL`을 거친 세션(`''`)이면 에러다" → "`SET LOCAL`만 거친 세션(`''`)이면 에러다" | 세션 범위 `SET` 도 쓴 세션은 `SET LOCAL` 이 끝나면 `''` 가 아니라 그 `SET` 의 값이 보여 에러가 나지 않는다(같은 글 111 · 112줄의 교차 노출). SET 문서: "A special case is SET followed by SET LOCAL within a single transaction: … afterwards (if the transaction is committed) the SET value will take effect". <https://www.postgresql.org/docs/17/sql-set.html> | 고침 |
| 45 2-summary.md:79 | 이해 | "(아래의 "원본"은 모두 이 글이다)" → "(아래에서 다른 글의 링크 없이 쓴 "원본"은 이 글이다)" | 같은 글 328줄의 "원본 [systems/lsm-tree](…)"은 다른 글이다. | 고침 |

### 다음 묶음이 알아야 할 것 (묶음 09 뒤)

- 41 ~ 45번도 문서 인용 · 기본값 · 소스의 식 · 손 계산은 모두 맞았다. 결함은 (가) 근거의 자리가 어긋난 곳(주석이 붙은 함수 이름 · PostgreSQL 문서의 절 번호 — BRIN 은 17 에서 64.5 다), (나) `systems/…` 의 옛 글을 가리키는 "원본" · "원고" · "초안"이 한 글 안에서 섞이거나 처음 나온 자리에 풀이가 없는 곳에서만 나왔다.
- ClickHouse 문서는 저장소 `docs/` 아래(`reference/…` · `concepts/best-practices/…` · `snippets/…` · `resources/support-center/knowledge-base/…`)의 `.mdx` 로 받으면 된다. 가지 이름이 판 번호다(`26.8` — 오늘 `26.12` 까지 있다).
- 받아 둔 것: 위 머리의 목록. PostgreSQL 문서의 쪽 제목 줄(받아 둔 글의 둘째 줄)로 절 번호를 한 번에 대조할 수 있다.

## 묶음 10 (2026-12-23 · 기준 `cadbb6ec`)

이 다섯 주제에도 `4-study.md` 가 없다. 새로 받은 것: PostgreSQL 17 문서(12.1 · 12.2 · 12.3 · 12.5 · 12.6 · 12.9 · 9.7 · 9.17 · 47.2 · 47.9 · NOTIFY · LISTEN · 8.17 · btree_gist · 부록 D.2), 18 문서(CREATE TABLE · 부록 D.2), 19 문서(릴리스 노트 · CREATE TABLE · UPDATE · 부록 D.2)와 판 지원 표, `contrib/pg_trgm/trgm_op.c`(REL_17_STABLE), MySQL 8.4 문서 둘(14.9.2 · 17.6.2.4 — 웹 아카이브), Elasticsearch 저장소 `docs/reference/` 의 글 열넷과 `elastic/docs-content` 의 글 넷, `elasticsearch-specification` 의 파일 다섯, Apache Lucene `main` 의 소스 여섯, Redis 문서 저장소의 글 셋, Caffeine `master` 의 소스 넷과 위키, Unicode 16.0 3장, Kulkarni · Michels 2012(웹 아카이브와 SIGMOD Record 의 PDF), Fowler "Bitemporal History", Snodgrass 책의 목차, 『Introduction to Information Retrieval』 차례(웹 아카이브 — 원 주소는 시간 초과). 저장소에 싣지 않았다.

### 46-full-text-search-and-analyzers

본 것: `2-summary.md` 415줄 · `1-question.md` 18줄 · `3-answer.md` 84줄(517줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 1-question.md:5 | 질문정답 | "역색인으로도 풀리지 않는 LIKE 대비 이점 두 가지를 더 대라." → "역색인이 LIKE보다 나은 점 두 가지를 더 대라." | 앞 문장은 글자대로 읽으면 "역색인으로도 풀리지 않는 이점"이라 뜻이 통하지 않는다. 정답 1 은 "LIKE 대비 이점 — 순위 · 정규화"를 답으로 든다(정리 글 12 · 13줄). 질문의 번호 · 유형 · 묻는 것은 그대로다. | 고침(질문 글) |
| 2-summary.md:219 | 질문정답 | (없음) → "문서 길이를 점수에 반영할지는 두 함수의 `normalization` 인자(비트마스크)로 고른다. 기본값 0은 길이를 무시한다(12.3.3 Ranking Search Results)." | 정답 6 의 "길이 정규화는 `normalization` 비트마스크로 고른다(기본 0 = 길이 무시)"가 정리 글에 없었다. PostgreSQL 17 12.3.3: "0 (the default) ignores the document length". <https://www.postgresql.org/docs/17/textsearch-controls.html> | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 12.3("Ranks vectors based on the frequency of their matching lexemes" · "the ranking functions do not use any global information" · "Because to_tsvector(NULL) will return NULL, it is recommended to use coalesce" · `websearch_to_tsquery` 의 "will never raise syntax errors" · `ts_headline` 의 XSS 경고) · 12.6.2("converting the input token to lower case and checking it against a file of stop words") · 12.6.4("Thesauruses are used during indexing so any change in the thesaurus dictionary's parameters requires reindexing") · 12.9("an index entry for each word (lexeme), with a compressed list of matching locations" · "GIN indexes store only the words (lexemes) of tsvector values, and not their weight labels" · GiST 서명 "124 bytes" 와 "hashing each word into a single bit") · 12.2.2("only a query reference that uses the 2-argument version of to_tsvector with the same configuration name will use that index") · 12.5 의 하이픈 토큰 · F.33("two spaces prefixed and one space suffixed" · "a pattern with no extractable trigrams will degenerate to a full-index scan" · 임계값 0.3 · 0.6 · 0.5). `trgm_op.c` `compact_trigram` 의 "use only 3 upper bytes from crc". MySQL 8.4 14.9.8(`ngram_token_size` 최소 1 · 최대 10 · "As a read-only variable" · 최소 · 최대 길이 옵션 무시 · "abc" → "ab bc") · 14.9.6(재구축이 필요한 변수 여섯과 "Modifying innodb_ft_min_token_size, innodb_ft_max_token_size, or ngram_token_size requires restarting the server") · 14.9.2("Sphinx … based on BM25 and TF-IDF") · 17.6.2.4("The first six index tables comprise the inverted index") · `innodb_ft_min_token_size` 기본 3 · `ngram_token_size` 기본 2. Elasticsearch: nori 분석기의 구성 넷 · `decompound_mode` 세 값과 기본 `discard` · mecab-ko-dic · `세종시 세종 시` · "Usually, the same analyzer should be applied at index time and at search time" · "The `analyzer` setting can **not** be updated on existing fields" · `search_analyzer` 는 update mapping API 로 갱신 가능 · `synonym_graph` 의 "designed to be used as part of a search analyzer only" 와 `updateable` · BM25 기본 `k1` 1.2 · `b` 0.75 · `SearchType` 의 "Documents are scored using local term and document frequencies for the shard". Lucene: `BM25Similarity.idf` 의 `Math.log(1 + (docCount - docFreq + 0.5D) / (docFreq + 0.5D))` 와 `freq / (freq + norm)` · `KoreanTokenizer` 의 "rolling Viterbi search to find the least cost segmentation (path)" · nori `Viterbi.java` 의 `UnknownDictionary`. 『Introduction to Information Retrieval』 차례의 Tokenization(2.2 아래) · 6장 제목 · "Okapi BM25: a non-binary model".
- 계산: ln(1 + 990.5 / 10.5) = 4.557 · ln 2 = 0.693 · 1 / 2.2 = 0.4545 · 2 / 3.2 = 0.625 · 10 / 11.2 = 0.893 · dl/avgdl = 0.5 → 0.571 · 2 → 0.323. `'삼성전자'` 의 트라이그램 5개(앞 공백 둘 · 뒤 공백 하나를 붙인 7글자).
- 최신성: Elastic 의 옛 주소(`/guide/en/…/current/…`)는 새 문서 자리로 넘어간다. 글이 단 새 주소(`/docs/reference/…` · `/docs/api/…`)는 모두 열린다.
- 실험 기록(PostgreSQL 17.11 의 tsvector · 실행 계획 · `ts_rank`, MySQL 8.4.10 의 ngram 결과와 점수)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 47-autocomplete-and-typeahead

본 것: `2-summary.md` 326줄 · `1-question.md` 17줄 · `3-answer.md` 69줄(412줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:253 | 질문정답 | (없음) → "취소만으로는 현재 입력과 다른 결과가 그려지는 것을 다 막지 못한다. 위 코드에서 취소는 다음 요청을 보내는 순간(`fetchSuggest` 안)에 일어난다. 입력이 바뀐 뒤 디바운스로 기다리는 150ms 사이에 앞 요청의 응답이 도착하면, 그 응답은 아직 취소되지 않았다. 질의 확인(`body.q !== currentInput()`)이 없으면 "삼성"을 친 화면에 "삼" 결과가 잠시 그려진다. 그래서 응답의 질의가 현재 입력과 같은지도 확인한다." | 질문 7("`AbortController`만으로 충분한가?")의 답("부족할 수 있다 — 취소가 닿기 전에 응답이 이미 도착")을 정리 글만으로는 낼 수 없었다(정리 글은 둘 다 하라고만 적는다). 논리: 같은 글의 코드에서 `inflight?.abort()` 는 `fetchSuggest` 안에 있고 `fetchSuggest` 는 `setTimeout(…, 150)` 뒤에 돈다 — 그 사이에 온 응답은 `body.q !== currentInput()` 검사만이 버린다. 문장을 "위 코드에서"로 한정했다. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 11.10("compared strictly character by character rather than according to the locale-specific collation rules … when the database does not use the standard "C" locale") · 9.7.1("The default escape character is the backslash … To match the escape character itself, write two escape characters"). Elasticsearch: `edge_ngram` 의 "These default gram lengths are almost entirely useless" · "if the `max_gram` is `3`, searches for `apple` won't match the indexed term `app`" · `truncate` 의 "`apply`, `approximate` and `apple`" · `search_analyzer` 글의 edge n-gram 자동완성 예 · search-as-you-type 의 "Wraps the analyzer of `my_field._3gram` with an edge ngram token filter" · "Both prefix completion … and infix completion" · `multi_match` 의 `bool_prefix` · `max_shingle_size` "The default is 3, and valid values … 2 - 4 inclusive" · completion 의 "defaults to `50` UTF-16 code points" · "costly to build and are stored in-memory" · "Suggestions are near real-time … documents once deleted are never shown" · `weight` "A positive integer or a string containing a positive integer" · "automatically cancels a search request when your client's HTTP connection closes". Lucene `FST.java`("Represents an finite state machine (FST), using a compact byte[] format") · `NRTSuggester.java`("executes Top N search on a weighted FST" · "Output: Pair<Long, BytesRef> containing weight, surface form and docID" · "inadmissible due to over-pruning of potential paths"). Unicode 16.0 3.12(SBase = AC00 · LCount 19 · VCount 21 · TCount 28 · NCount 588 · SCount 11172 · `LIndex = SIndex div NCount` · `VIndex = (SIndex mod NCount) div TCount` · `TIndex = SIndex mod TCount`).
- 계산: '삼' = U+C0BC = 49340 · SIndex 5308 · 9 · 0 · 16 · `0xAC00 + (9 × 21 + 4) × 28 + 21` = 49457 = U+C131 = '성' · '성' 다음 글자 '섲' · 호환 자모 ㅅ = U+3145 와 그 다음 ㅆ · 19 × 21 × 28 = 11172 · 30000 × 2 = 60000(30%).
- 최신성: Unicode 는 17.0 이 나와 있다. 글은 판을 "16.0"으로 못 박았고 3.12 의 상수는 판에 따라 바뀌지 않는 것이라 그대로 두었다.
- 실험 기록(접두사 LIKE 의 실행 계획 · `jamo()` · 맞춤 계획과 일반 계획)은 다시 돌리지 못해 읽어서 맞춰 보았다. 글이 "[?]"로 남긴 세 곳(`function_score` 로 섞는 편 · 인기 접두사의 적중률 · 서비스 워커 경로)은 그대로 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 48-search-index-sync-and-reindexing

본 것: `2-summary.md` 336줄 · `1-question.md` 17줄 · `3-answer.md` 80줄(433줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:175 | 사실 | "단, 최근 30초 동안 검색 요청이 없던 샤드는 refresh를 미룬다" → "단, `index.refresh_interval`을 따로 정하지 않은 인덱스에서는 최근 30초(`index.search.idle.after` 기본값) 동안 검색 요청이 없던 샤드가 refresh를 미룬다" | 조건 하나가 빠져 원문보다 넓었다. Index settings: "If this setting is not explicitly set, shards that haven't seen search traffic for at least `index.search.idle.after` seconds will not receive background refreshes until they receive a search request" · `index.search.idle.after` "(default is `30s`)". <https://www.elastic.co/docs/reference/elasticsearch/index-settings/index-modules> | 고침 |
| 2-summary.md:165 | 사실 | "`version_type: external`로 하면 원본 버전을 보존하고, 대상에 더 오래된 버전만 덮어쓴다." → "…원본 버전을 보존한다. 대상에 없는 문서는 만들고, 대상에 있는 문서는 그 버전이 원본보다 오래됐을 때만 덮어쓴다." | "대상에 더 오래된 버전만"이 무엇을 덮는지 읽히지 않았고, 없는 문서를 만든다는 것이 빠져 있었다. `ReindexRequest.ts`: "Setting `version_type` to `external` causes Elasticsearch to preserve the `version` from the source, create any documents that are missing, and update any documents that have an older version in the destination than they do in the source." <https://github.com/elastic/elasticsearch-specification/blob/main/specification/_global/reindex/ReindexRequest.ts> | 고침 |
| 2-summary.md:45 · 316 | 낡음 | "[ops-patterns/07-outbox](…)(distributed `16-outbox-and-dual-write`)에 있다" → "[ops-patterns/07-outbox](…)와 [distributed/16-outbox-and-dual-write](…)에 있다" · 316줄 "distributed `16-outbox-and-dual-write` → [ops-patterns/07-outbox](…)" → 두 글의 링크 | 그 글이 지금은 `cs/distributed/16-outbox-and-dual-write/` 에 있다(이름만 적던 줄). 묶음 07 의 32번과 같은 꼴이다. | 고침 |
| 2-summary.md:59 ~ 61 | 이해 | "그래서 두 가지가 풀린다." 아래 첫 줄이 "원시 WAL에는 커밋 전 변경도 있다 …"(예외)였다 → 풀리는 둘(한쪽만 성공 · 순서 꼬임)을 먼저 두고 예외를 "예외:"로 시작해 셋째 줄로 옮겼다 | "두 가지"를 세면 첫 줄이 그 둘에 들지 않아 앞뒤가 맞지 않았다. 글자는 "예외: " 두 글자만 더했다. | 고침 |

- 확인해서 맞은 것: PostgreSQL 17 47.2.2("They will prevent removal of required resources even when there is no connection using them. This consumes storage because neither required WAL nor required rows from the system catalogs can be removed by VACUUM") · 47.9("incremental streaming of in-progress transactions") · NOTIFY("the notify events are not delivered until and unless the transaction is committed") · 9.17("transaction aborts or database crashes can result in gaps in the sequence of assigned values") · 9.27(`pg_snapshot_xmin ( pg_snapshot ) → xid8`) · 19.6(`max_slot_wal_keep_size` "-1 (the default) … unlimited" · "the standby using the slot may no longer be able to continue replication due to removal of required WAL files") · SELECT 의 `SKIP LOCKED`. Elasticsearch: `VersionType` 의 "strictly higher than the version of the stored document or if there is no existing document" 와 `external_gte` · `index.gc_deletes` "Defaults to `60s`" · `index.refresh_interval` "defaults to `1s` in Elastic Stack and `5s` in Serverless … `5s` is also the minimum value" · Aliases 의 "multiple actions in a single atomic operation" · "has no downtime and never points to both streams at the same time" · "If an alias points to multiple indices or data streams and `is_write_index` isn't set, the alias rejects write requests" · Reindex 의 "requires `_source` to be enabled" · "Reindex does not copy the settings from the source … Mappings, shard counts, and replicas, for example, must be configured ahead of time" · "Each sub-request gets a slightly different snapshot of the source" · "By default, version conflicts abort the reindex process" · "You **cannot** change the field type of an existing field" · Delete API 의 버전 충돌 409.
- 논리: 3절의 seq 3 · 4 폴링 표와 `seq > 2 → {3, 4}`, 예시 워커의 "같은 버전도 409"(엄격히 클 때만)와 그 주석을 따라가 맞았다.
- 최신성: 오늘의 Reindex 글은 원본을 point-in-time 으로 읽는다는 문단이 더해져 있다 — 글이 인용한 문장들은 그대로 있다. 옛 주소 둘(`aliases.html` · `docs-reindex.html`)은 새 자리로 넘어간다. `max_slot_wal_keep_size` 의 기본값은 글이 "PostgreSQL 17 기본"으로 한정해 적었다.
- 실험 기록(binlog 이벤트 · 논리 슬롯 에러 · NOTIFY 와 시퀀스 빈틈 · 두 세션의 seq 순서)은 다시 돌리지 못해 읽어서 맞춰 보았다. Kleppmann 책은 글이 이미 "원문 미열람"이라 적어 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 49-multi-level-caching

본 것: `2-summary.md` 316줄 · `1-question.md` 17줄 · `3-answer.md` 68줄(401줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:118 | 사실 | "soft reference는 메모리 압박 때 **전역** LRU처럼 한꺼번에 치워진다." → "…메모리 압박 때 캐시를 가리지 않고 **전역** LRU 순서로 치워진다." | "한꺼번에"는 javadoc 에 없는 말이다. `Caffeine.softValues()`: "Softly referenced objects will be garbage-collected in a <i>globally</i> least-recently-used manner, in response to memory demand." 정답 6 도 "전역 LRU처럼 치워져"라고만 적는다. <https://github.com/ben-manes/caffeine/blob/master/caffeine/src/main/java/com/github/benmanes/caffeine/cache/Caffeine.java> | 고침 |
| 2-summary.md:266 | 이해 | "기본 대처표는 원본 04-caching §5." → "기본 대처표는 원본 [systems/server-design/04-caching.md](…) §5에 있다." | "원본"이 어느 글인지는 291 · 296줄에 가서야 나온다(처음 나온 자리에 풀이가 없었다). 그 글의 「5. 핫키 문제」 절에 대처표가 있다. | 고침 |
| 2-summary.md:304 | 이해 | "- Redis 문서" 아래 첫 줄이던 Spring Framework `@Transactional` 줄 → "- Spring Framework 문서 — …"로 꺼내 "Redis 문서" 앞에 따로 두었다 | Spring 문서가 "Redis 문서" 묶음 안에 들어 있었다. 내용(인터페이스 프록시는 public 만 · 6.0 부터 클래스 프록시는 protected · package-visible 도)은 Spring Framework 6.2 문서와 맞다: "As of 6.0, `protected` or package-visible methods can also be made transactional for class-based proxies by default. Note that transactional methods in interface-based proxies must always be `public`". | 고침 |

- 확인해서 맞은 것: Redis client-side caching("The invalidation table can contain a maximum number of entries … by pretending that such key was modified (even if it was not)" · "we do is just store client IDs" · BCAST 의 "costs no memory at all in the server side" · "proportional both to the number of keys tracked and the number of clients requesting such keys" · `OPTIN` · NOLOOP 절 · `__redis__:invalidate` · "caching-in-progress" 예 · "Such a race condition is not possible when using a single connection" · 연결이 끊기면 비우기와 PING · "make sure you also request the key TTL" · "Putting a max TTL on every key is a good idea" · "Limiting the amount of memory used by clients is absolutely needed" · 계속 `INCR` 되는 전역 카운터와 드물게 읽히는 키). Pub/Sub("exhibits _at-most-once_ message delivery semantics"). `CLIENT TRACKING` since 6.0.0. `redis.conf` 의 `tracking-table-max-keys 1000000` 과 "In the "stats" INFO section". `redis-cli.c` 의 "only works when maxmemory-policy is *lfu". Cluster spec(`HASH_SLOT = CRC16(key) mod 16384` · 해시 태그). Caffeine: "will not perform any type of eviction" · "in most circumstances it is better to set a per-cache maximum size instead of using soft references" · `Cache.get` 의 "enters it into this cache unless {@code null}. The entire method invocation is performed atomically, so the function is applied at most once per key. Some attempted update operations … may be blocked … so the computation should be short and simple" · `BoundedLocalCache` 주석("A new entry starts in the admission window … If the main space is already full, then a historic frequency filter determines whether to evict the newly admitted entry or the victim entry" · "The admission window uses LRU and the main space uses Segmented LRU" · "using hill climbing") · `admit` 의 `candidateFreq >= ADMIT_HASHDOS_THRESHOLD`(6)와 `(random & 127) == 0` · `FrequencySketch` 의 "limited to 15 (4-bits) and an aging process periodically halves the popularity" · 위키 Efficiency("a 4-bit CountMinSketch, growing at 8 bytes per cache entry" · "Unlike `ARC` and `LIRS`, this policy does not retain evicted keys" · "competitive with `ARC` and `LIRS`").
- 계산: 인스턴스 20 × 1초에 한 번 = 초당 약 20회 · 1 / 128.
- 최신성: Redis · Caffeine 의 인용 문장은 오늘의 저장소에도 그대로 있다.
- 실험 기록: 이 글에는 로컬 재현이 없다(글이 그렇게 적었다). Einziger 외 2017 은 글이 "원문 미열람"이라 적어 두었고 ACM 주소는 자동 요청을 막아(403) 열지 못했다 — 글의 주장에 쓰인 것은 Caffeine 소스다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 50-temporal-and-bitemporal-tables

본 것: `2-summary.md` 333줄 · `1-question.md` 18줄 · `3-answer.md` 116줄(467줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:324 | 낡음 | `<https://cs.ulb.ac.be/public/_media/teaching/infoh415/tempfeaturessql2011.pdf>` → `<https://sigmodrecord.org/publications/sigmodRecord/1209/pdfs/07.industry.kulkarni.pdf>` | 앞 주소는 오늘 인증서가 맞지 않고(호스트 이름 불일치) 인증서를 무시해도 404 다. SIGMOD Record 의 자리는 열리고 같은 글이다("Temporal features in SQL:2011 — Krishna Kulkarni, Jan-Eike Michels (IBM Corporation)" · "SIGMOD Record, September 2012 (Vol. 41, No. 3)"). | 고침 |

- 확인해서 맞은 것: Kulkarni · Michels 2012("SQL:2011 has adopted a closed-open period model" · `FOR PORTION OF EPeriod FROM DATE '2011-02-03' TO DATE '2011-09-10'` 과 `ENo = 22217` · "that row gets split into two or three contiguous rows" · `TIMESTAMP(12) GENERATED ALWAYS AS ROW START` · `WITH SYSTEM VERSIONING` · "users are not allowed to assign or change the values of Sys_start or Sys_end" · "result in the automatic insertion of a historical system row" · 각주 3 "it does require the transaction timestamp of a transaction to remain fixed during the entire transaction" · `FOR SYSTEM_TIME AS OF TIMESTAMP '2011-01-02 00:00:00'` · 절이 없으면 "returns only the current system rows" · 2.4 Bitemporal tables). Fowler(2021-04-07 · Sally 의 2/25 급여 · 2/15 인상 · 3/15 통보 · "people found them confusing. So instead we started to use actual/record"). Snodgrass 목차(5 Defining State Tables · 7 Modifying State Tables · 9 Transaction-Time State Tables · 10 Bitemporal Tables). PostgreSQL 17 8.17.6("The two-argument form constructs a range in standard form (lower bound inclusive, upper bound exclusive)") · 8.17.7("int4range, int8range, and daterange all use a canonical form … that is, [)") · CREATE TABLE `EXCLUDE`("not all of these comparisons will return TRUE. If all of the specified operators test for equality, this is equivalent to a UNIQUE constraint") · 부록 D.2 의 T180 · T181 · T502 · 9.9.5. PostgreSQL 18 CREATE TABLE("UNIQUE (id, valid_at WITHOUT OVERLAPS) behaves like EXCLUDE USING GIST (id WITH =, valid_at WITH &&)" · "Empty ranges/multiranges are not permitted" · `PERIOD` 외래 키) · 18 릴리스 노트("Temporal constraints … for PRIMARY KEY, UNIQUE, and FOREIGN KEY") · 18 부록 D.2 의 T180 · T181. MySQL 8.4 17.7.2.3.
- 최신성: PostgreSQL 19 가 2026-11-19 에 나왔다. 19 문서의 부록 D.2 에도 T180 · T181 · T502 가 그대로 있고, UPDATE 문서에 `FOR PORTION OF` 가 없고, 릴리스 노트의 시간 테이블 항목은 문서 절을 더한 것뿐이다("Add documentation section about temporal tables"). 글은 "17 · 18"로 판을 못 박아 적었고 19 에서도 같아 그대로 두었다.
- 손으로 따라간 것: 소급 정정의 세 행과 두 질의(부산 · 서울) · `[1/1, 3/1) && [3/1, ∞)` = false · 트리거의 `tstzrange(t, t)` = empty · 겹침 조건 `a.valid_from < b.valid_from AND b.valid_from < a.valid_to` 로 3/1 ~ 9/30 과 6/1 ~ 12/31 이 잡힘.
- 실험 기록(제외 제약의 거부 · 바이템포럴 질의 · 트리거 이력의 `empty` · 범위 하한 오류 · MySQL 의 1064 와 겹친 두 행)은 다시 돌리지 못해 읽어서 맞춰 보았다. SQL:2011 본문은 글이 이미 "직접 열람하지 않았다"고 적어 두었다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 10 의 합과 검사

- 본 줄 수 2,230. 고침: 사실 3 · 질문정답 3 · 낡음 2 · 이해 3 · 문장 0. 제안 0 · 확인하지 못함 0. 질문 글(`1-question.md`)은 46번의 1번 한 곳을 고쳤다(뜻이 통하지 않던 마지막 문장 — 묻는 것과 번호는 그대로).
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 8 · 8 · 8 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 10 의 출처 대조로 바로잡은 것

- 47 `2-summary.md:253`: 처음 더한 문장은 디바운스 사이에 도착한 앞 응답을 "순서 역전"이라 부르고 "취소되지 않은 채 그려진다"고 적었다. 위 코드에는 질의 확인이 있어 그 응답은 그려지지 않고, 이 경우는 앞 응답이 먼저 와서 순서가 뒤바뀐 것도 아니다. 글의 코드를 작은 스크립트로 옮겨(응답 시각만 흉내) 돌려 보았다: 질의 확인을 빼면 입력이 "삼성"일 때 "삼"이 그려진 뒤 "삼성"으로 바뀌고, 확인을 넣으면 "삼성"만 그려진다. 다음 요청을 보낸 뒤에 도착하는 앞 응답은 취소만으로도 그려지지 않았다. 문장을 "현재 입력과 다른 결과가 그려지는 것"과 "질의 확인이 없으면"으로 바로잡았다.
- 나머지 수정은 PostgreSQL 17 문서 · Elasticsearch 문서와 `ReindexRequest.ts` · `VersionType.java` · Caffeine 소스 · Spring 문서 · SIGMOD Record 의 논문을 새로 받아 맞춰 보았고 맞았다.

### 다음 묶음이 알아야 할 것 (묶음 10 뒤)

- 46 ~ 50번도 문서 인용 · 기본값 · 소스의 식 · 손 계산은 거의 다 맞았다. 결함은 (가) 정답에만 있고 정리 글에 없는 답(46 의 `normalization` · 47 의 "취소만으로 충분한가"), (나) 원문의 조건 하나를 떨어뜨린 한 줄 요약(48 의 refresh 를 미루는 조건 · 49 의 "한꺼번에"), (다) 그 사이 생긴 글을 이름만으로 가리키는 줄(`distributed/16-…`)과 죽은 바깥 링크(50 의 논문 주소)에서 나왔다. 바깥 링크는 주소마다 한 번씩 열어 본다.
- Elasticsearch 문서는 `elastic/elasticsearch` 저장소의 `docs/reference/`(`text-analysis/` · `elasticsearch/mapping-reference/` · `elasticsearch/index-settings/` · `elasticsearch/rest-apis/` · `elasticsearch-plugins/`)와 `elastic/docs-content` 저장소(`manage-data/data-store/` · `solutions/search/`)의 `.md` 로 받으면 된다. API 의 풀이는 `elasticsearch-specification` 의 `.ts` 주석이 원문이다.
- 웹 아카이브에서 `id_` 로 받은 MySQL 문서는 gzip 으로 올 때가 있다 — 글자가 깨져 보이면 풀어서 읽는다. PostgreSQL 19 문서(2026-11-19 발표)가 열려 있어 "17 · 18"로 적힌 문장은 19 문서로 한 번 더 본다.

## 묶음 11 (2026-12-23 · 기준 `7b65d017`)

이 일곱 주제(51 ~ 57)에도 `4-study.md` 가 없다. 새로 받은 것: Hibernate ORM 6.6 User Guide 와 `PersistentSet.java`(6.6 가지), Spring Boot 3.5.x `SpringImplicitNamingStrategy.java`, CMU 15-445 Fall 2024 노트 다섯(10 · 13 · 14 · 23 · 24 — 원 주소가 시간 초과라 웹 아카이브의 원문), PostgreSQL REL_17_STABLE 소스(`nbtinsert.c` · `nbtsplitloc.c` · `nbtree.h` · `hash/README` · `hashpage.c`)와 `varsup.c`(13 · 16 · 17 가지), PostgreSQL 17 문서(27.2 · 50.6 · 30 · 15.1 ~ 15.4 · 24.1 · F.30 · 9.9 · 13.3 · 11.7 · 8.14 · INSERT)와 9.4 문서 24.1 · 17.0 릴리스 노트 · RFC 9110 · RFC 6585, mysql-server `mysql-8.4.10` 의 `btr0cur.cc` · `sync0rw.cc`, MySQL 8.4 문서 여섯(17.14 · 7.1.8 · 15.1.20.6 · 14.17.7 · 15.1.15 · 15.3.8 — 웹 아카이브)과 Connector/J 문서 하나(웹 아카이브), Connector/J `release/9.x` 의 `NativeProtocol.java` · `SQLError.java`, pgJDBC 문서와 `QueryExecutorImpl.java`, Spring Framework `6.2.x` 와 태그 `v6.2.8` · `v6.2.9` 의 spring-jdbc 소스 · `sql-error-codes.xml` · 예외 클래스 넷, Spanner OSDI 2012 논문, CockroachDB 문서 셋, TiDB 문서 저장소의 글 셋과 `stable` 판의 PD Microservices 쪽, Sentry · GitHub 의 사후 분석 글, Fowler 카탈로그의 Implicit Lock 쪽. 앞 묶음이 받아 둔 Jakarta Persistence 3.1 명세 · `nbtree/README` · GitLab 사후 분석 · CMU L11 · L22 도 다시 썼다. 받아 둔 원문은 저장소에 싣지 않았다.

### 51-object-relational-structural-mapping

본 것: `2-summary.md` 329줄 · `1-question.md` 18줄 · `3-answer.md` 102줄(449줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:293 | 질문정답 | "스키마에 `order_lines` 같은 생각지 않은 연결 테이블이 있다." → 뒤에 "(Spring Boot의 기본 이름 규칙 `SpringImplicitNamingStrategy`는 `주인 테이블_필드` 꼴로 짓는다. JPA 명세의 기본 이름은 `Order_OrderLine`이다)"를 붙였다 | 같은 글 87줄과 정답 4 는 연결 테이블 이름을 `A_B`(`Order_OrderLine`)라고 적는데 장애 5 만 `order_lines` 라 서로 어긋나 보였다. 둘 다 맞고 이름 규칙이 다르다. Jakarta Persistence 3.1 2.11.5.1: "There is a join table that is named A_B (owner name first)". Spring Boot `SpringImplicitNamingStrategy.determineJoinTableName`: `source.getOwningPhysicalTableName() + "_" + source.getAssociationOwningAttributePath().getProperty()`. <https://github.com/spring-projects/spring-boot/blob/3.5.x/spring-boot-project/spring-boot/src/main/java/org/springframework/boot/orm/jpa/hibernate/SpringImplicitNamingStrategy.java> | 고침 |
| 2-summary.md:317 | 낡음 | "database `23-orm-and-n-plus-one` — 원고: [engineering/data-access](…)" → "[23-orm-and-n-plus-one](../23-orm-and-n-plus-one/2-summary.md) — ORM의 영속성 컨텍스트와 N+1. 원고: [engineering/data-access](…)" | 그 글이 지금은 `cs/database/23-orm-and-n-plus-one/` 에 있다(이름만 적던 줄). 붙인 풀이는 그 글의 제목이다. 묶음 07 · 10 과 같은 꼴이다. | 고침 |

- 확인해서 맞은 것: Jakarta Persistence 3.1 2.11.5.1(단방향 OneToMany 의 조인 테이블과 "there is a unique key constraint on it") · 2.13("An implementation is required to support the single table per class hierarchy inheritance mapping strategy and the joined subclass strategy" · "Support for the table per concrete class inheritance mapping strategy is optional in this release. Applications that use this mapping strategy will not be portable") · 2.13.1("requires that the columns that correspond to state specific to the subclasses be nullable") · 2.13.2("In deep class hierarchies, this may lead to unacceptable performance") · 2.13.3("poor support for polymorphic relationships" · "SQL UNION queries (or a separate SQL query per subclass)"). Hibernate 6.6 User Guide 의 절 번호와 제목(3.2.40 JSON mapping · 3.3.8 Custom instantiation · 3.3.11 Aggregate embeddable mapping · 3.7.10 Using IDENTITY columns · 3.8.2 @OneToMany · 3.9.7 @ElementCollection · 3.9.11 Bags · 3.10 Natural Ids · 3.14 Inheritance)과 문장("Hibernate will only use the JSON type if explicitly configured through @JdbcTypeCode( SqlTypes.JSON )" · "Hibernate will not be able to batch INSERT statements for the entities using the IDENTITY generation" · "Jakarta Persistence requires embeddable classes to follow Java Bean conventions" · "Hibernate deletes all database rows from the link table (e.g. Person_Phone) that are associated with the parent Person entity and reinserts the ones that are still found" · "Because the parent-side cannot uniquely identify each individual child, Hibernate deletes all link table rows" · 예의 `DELETE FROM Person_Phone WHERE Person_id = 1` 과 `delete from Person_phones where Person_id=1`). `PersistentSet#getDeletes`(스냅숏에 있고 지금 집합에 없는 원소만 삭제 목록에). PoEAA 의 12장 이름은 Fowler 카탈로그의 묶음 제목과 같다. PostgreSQL 17 의 상속 절은 5.11 이다.
- 계산 · 논리: `CHECK (dtype <> 'X' OR col IS NOT NULL)` 은 "타입이 X 면 NOT NULL"과 같은 식이다. 5절 표와 정답 5 의 표가 같다.
- 실험 기록(조건부 CHECK 의 거부 · 고아 행 둘 · 20만 행 JSON 검색의 계획 · Class Table 의 조인 계획 · MySQL 함수 인덱스 전후)은 다시 돌리지 못해 읽어서 맞춰 보았다. MySQL 8.4 문서의 절 번호(15.1.20.6 CHECK Constraints · 14.17.7 JSON Schema Validation Functions · 15.1.15 CREATE INDEX Statement)와 PostgreSQL 17 의 11.7 · 8.14.4 는 쪽 제목으로 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 52-offline-concurrency-patterns

본 것: `2-summary.md` 267줄 · `1-question.md` 18줄 · `3-answer.md` 101줄(386줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:256 | 이해 | "[api-design/03-stock-deduct](../../api-design/24-case-stock-deduct/2-summary.md)" → "[api-design/24-case-stock-deduct](../../api-design/24-case-stock-deduct/2-summary.md)" | 링크의 글자와 가는 곳이 달랐다. `api-design/03` 은 `03-status-codes-for-apis` 이고 재고 차감 글은 `24-case-stock-deduct` 다. 같은 글을 가리키는 14 · 17 · 18번은 모두 `api-design/24-case-stock-deduct` 라고 적는다. | 고침 |

- 확인해서 맞은 것: Jakarta Persistence 3.1 3.4.2("must not modify the version value" · "All non-relationship fields and properties and all relationships owned by the entity are included in version checks" · merge 의 stale 검사) · 3.4.4.1 의 제목 · 3.4.5("the flush method should be used by the application to force the database writes to occur" · "An OptimisticLockException always causes the transaction to be marked for rollback") · 4.10("Bulk update maps directly to a database update operation, bypassing optimistic locking checks. Portable applications must manually update the value of the version column"). Fowler 카탈로그의 Implicit Lock("The key to any locking scheme is that there are no gaps in its use … if an item might be locked anywhere it must be locked everywhere")과 16장 이름. Spring Framework 6.2.x 의 `JpaOptimisticLockingFailureException extends ObjectOptimisticLockingFailureException extends OptimisticLockingFailureException`. RFC 9110 의 절 번호(8.8.3 ETag · 13.1.1 If-Match · 15.5.13 412 Precondition Failed)와 13.1.1 의 "lost update" · RFC 6585 의 3절(428 Precondition Required) · PostgreSQL 17 의 9.9.5 Current Date/Time · 13.3.5 Advisory Locks · INSERT 문서("guarantees an atomic INSERT or UPDATE outcome; provided there is no independent error, one of those two outcomes is guaranteed, even under high concurrency").
- 손으로 따라간 것: 락 테이블의 다섯 걸음(alice 획득 → bob 0행 → 만료 뒤 bob 획득 → alice `DELETE 0` → bob `DELETE 1`)을 획득 문장의 `WHERE` 로, 줄 버전만일 때의 8 − 4 + 6 = 10 두 번과 합계 12 를 따라가 맞았다.
- 실험 기록(버전 조건 UPDATE · 락 테이블 · 합계 12 와 루트 버전의 차단)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 문장 다듬기: 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 53-index-concurrency-control

본 것: `2-summary.md` 266줄 · `1-question.md` 18줄 · `3-answer.md` 91줄(375줄). 문제 없음.

- 확인해서 맞은 것: CMU 15-445 Fall 2024 Lecture #10(락과 래치의 표 · "it is developer's responsibility to avoid deadlocks" · futex 의 두 단 · 안전한 노드 "for insertion: it is not full … for deletion: it is more than half full" · 기본 프로토콜의 "always acquire an exclusive latch on the root for every insert/delete operation" · 개선된 프로토콜의 "release all previous latches, and restart the transaction using the original Insert/Delete protocol" · 리프 스캔의 "no-wait" · 해시 테이블의 페이지 래치와 슬롯 래치 · "all threads move in the same direction" · 크기를 바꿀 때의 전체 래치). `nbtree/README`("a correct implementation of Lehman and Yao's high-concurrency B-tree management algorithm" · "Lehman and Yao don't require read locks, but assume that in-memory copies of tree pages are unshared" · left-link · "This is safe when moving right or up, but not when moving left or down (else we'd create the possibility of deadlocks)" · Fastpath For Index Insertion · INCOMPLETE_SPLIT). `nbtinsert.c` 의 `BTREE_FASTPATH_MIN_LEVEL 2` 와 `_bt_getrootheight(rel) >= BTREE_FASTPATH_MIN_LEVEL` · `nbtsplitloc.c` 주석("we instead try to arrange to leave the left split page fillfactor% full … instead of the 50% full result") · `nbtree.h` 의 `BTREE_DEFAULT_FILLFACTOR 90` · `hash/README`("We choose to always lock the lower-numbered bucket first") · `hashpage.c` 의 조건부 클린업 락. InnoDB `sync0rw.cc` 의 호환성 표(S – SX 공존 · SX – SX 배타)와 `btr0cur.cc` 의 `BTR_MODIFY_TREE` 가지(history list 가 길고 읽기 I/O 가 밀린 삭제 의도 · 공간 인덱스는 X, 나머지는 SX, `upper_rw_latch = RW_X_LATCH`)와 기본 가지(`mtr_s_lock` · `RW_S_LATCH`). PostgreSQL 17 표 27.12(`BufferContent` "Waiting to access a data page in memory" · `WALWrite` "Waiting for WAL buffers to be written to disk")와 표 27.9(`WalSync` "Waiting for a WAL file to reach durable storage"). Connector/J `rewriteBatchedStatements` 의 "Default Value false"(웹 아카이브).
- 계산: 52 MB / 245만 행 ≈ 21.2바이트 · 112 MB / 275만 행 ≈ 40.7바이트 · 비 약 1.9.
- 실험 기록(`BufferContent` 36 대 0 · 인덱스 크기 · MySQL 계측기의 기본값)은 다시 돌리지 못해 읽어서 맞춰 보았다. 글이 "[?]"로 남긴 세 곳(요약 테이블에 개별 이벤트 소비자가 필요한가 · SEMAPHORES 절에 보이는 모양 둘)은 그대로 두었다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 54-query-execution-models

본 것: `2-summary.md` 302줄 · `1-question.md` 18줄 · `3-answer.md` 85줄(405줄). 문제 없음.

- 확인해서 맞은 것: CMU Fall 2024 Lecture #13 — 노트의 제목이 "Query Processing I" 이고(강의 일정 표에는 "Query Execution I" 로 적혀 있다 — 글은 노트의 제목을 따랐다) "the most common processing model and is used by almost every (row-based) DBMS" · 차단 연산자의 예(joins · subqueries · ORDER BY) · 구체화 모델의 OLTP / OLAP · 벡터화 모델의 SIMD · "the bottom-to-top approach can allow for tighter control of caches/registers in pipelines". Lecture #14 — "process per worker and thread per worker. A third common database usage pattern takes an embedded approach" · intra-operator · inter-operator · bushy · 교환 연산자 셋. PostgreSQL 17 문서 50.6("This is essentially a demand-pull pipeline mechanism. Each time a plan node is called, it must deliver one more row, or report that it is done delivering rows") · 30.2 의 절 번호 · 15.1(리더도 병렬 부분을 실행 · Gather Merge 의 "order-preserving merge") · 15.2(쓰기 예외 넷 · `DECLARE CURSOR` 와 PL/pgSQL `FOR` 루프 · "user-defined functions are marked PARALLEL UNSAFE by default" · 이미 병렬인 쿼리 안의 쿼리 · "The client sends an Execute message with a non-zero fetch count … Since libpq currently provides no way to send such a message") · 15.3.4 Parallel Append("spread out the participating processes as evenly as possible across its child plans") · 15.4("it may throw errors or produce wrong answers when used in a parallel query"). MySQL 8.4 17.14 `innodb_parallel_read_threads`("(available logical processors / 8), min of 4" · "The second read can be performed in parallel. This feature does not apply to secondary index scans") · 7.1.8 `thread_handling`(기본 `one-thread-per-connection` · `loaded-dynamically` 는 스레드 풀 플러그인이 정함). pgJDBC 문서 "Getting results based on a cursor"의 네 조건과 `QueryExecutorImpl.calculateRowsToFetch`(포털을 쓰지 않으면 `maxRows`, 쓰면 `fetchSize` 와 `maxRows` 가운데 작은 쪽).
- 계산: 3 + 2,004 = 2,007 · 19,144 × 3 = 57,432.
- 최신성: 글은 "PostgreSQL 17" · "MySQL 8.4" 로 판을 못 박아 적었다. 글이 "[?]"로 남긴 한 곳(MySQL 의 일반 `SELECT` 병렬 실행)은 그대로 두었다.
- 실험 기록(`LIMIT` 의 2,007행 · 병렬 집계 36.0 ms 대 68.8 ms · JIT 29.8 → 58.3 ms)은 다시 돌리지 못해 읽어서 맞춰 보았다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 55-distributed-databases

본 것: `2-summary.md` 262줄 · `1-question.md` 19줄 · `3-answer.md` 96줄(377줄). 문제 없음.

- 확인해서 맞은 것: CMU Fall 2024 Lecture #22("A distributed DBMS divides a single logical database across multiple physical resources" · "The goal of a partitioning scheme is to maximize single-node transactions") · #23("Two-Phase Commit (2PC) blocks until the coordinator recovers. On the other hand, Paxos is non-blocking if a majority of participants are alive" · "2PC is a degenerate case of Paxos … 2PC sets F = 0" · CAP 의 "updates will not be allowed until a majority of nodes are reconnected, typically done in traditional or NewSQL DBMSs" · PACELC) · #24(push 와 pull · "If one node fails during query execution, then the whole query fails" · 분산 조인의 네 경우와 broadcast · shuffle · "This is usually based on a shared-disk architecture. This approach is used in Snowflake, Google BigQuery, Amazon Redshift"). Spanner OSDI 2012("Running two-phase commit over Paxos mitigates the availability problems" · "ε is typically a sawtooth function of time, varying from about 1 to 7 ms over each poll interval. ε is therefore 4 ms most of the time" · 통신 지연 1 ms · `TT.now().latest` · "is at least 2 ∗ ε. This wait is typically overlapped with Paxos communication" · "commit wait is about 5ms, and Paxos latency is about 9ms" · "T1's commit timestamp is smaller than T2's" · 디렉터리를 옮기는 까닭 · 절 번호 3 · 4.1.2 · 4.2.1). CockroachDB Transaction Layer("when a node detects that its clock is out of sync with at least half of the other nodes in the cluster by 80% of the maximum offset allowed, it crashes immediately" · "Parallel Commits is an optimized atomic commit protocol that cuts the commit latency of a transaction in half, from two rounds of consensus down to one") · Distribution Layer 의 meta range · Transaction Retry Error Reference("All transaction retry errors use the SQLSTATE error code 40001"). TiDB TSO("The first 46 bits are the physical timestamp" · "The last 18 bits are the logical timestamp" · "a UNIX timestamp in milliseconds") · `tidb_enable_1pc`("Default value: ON" · "transactions that only affect one Region").
- 최신성: TiDB 의 PD Microservices 는 `stable` 판(v8.5) 문서에 "Currently, the PD microservices feature is experimental"이 그대로 있다. 문서 저장소의 `master` 가지에서는 이 경고가 빠져 있으므로 다음 안정판이 나오면 "실험 기능"이라는 말(56 · 260줄)을 다시 본다 — 지금은 글이 가리키는 `stable` 과 같아 그대로 두었다. CockroachDB `stable` 은 오늘 v26.4 로 넘어가고 인용한 문장들은 그대로 있다.
- 실험 기록(XA 준비 뒤 끊긴 연결 · `data_locks` · `ERROR 1205` · PostgreSQL 의 준비 트랜잭션 거부)은 다시 돌리지 못해 읽어서 맞춰 보았다. 글이 "[?]"로 남긴 한 곳(1-복제본 실험의 ε)은 그대로 두었다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 56-db-symptom-index

본 것: `2-summary.md` 417줄 · `1-question.md` 19줄 · `3-answer.md` 98줄(534줄). 문제 없음.

- 확인해서 맞은 것: Spring Framework 6.2.x `JdbcAccessor.getExceptionTranslator()`(`hasUserProvidedErrorCodesFile()` 이면 `SQLErrorCodeSQLExceptionTranslator`, 아니면 `SQLExceptionSubclassTranslator`) · `SQLStateSQLExceptionTranslator`(`"40001"` → `CannotAcquireLockException`, 그 밖의 `40` · `61` → `PessimisticLockingFailureException`, `"23505"` 또는 `"23000"` + 1062 → `DuplicateKeyException`, `53` · `57` 은 자원 실패 묶음, `55` 는 어느 묶음에도 없음, `"57014"` → `QueryTimeoutException`) · 태그 `v6.2.8` 의 그 파일에는 `57014` 가 없고 `v6.2.9` 에 있다 · `SQLExceptionSubclassTranslator` 의 `SQLTransactionRollbackException` 가지 · `sql-error-codes.xml`(MySQL `cannotAcquireLockCodes` 1205,3572 · `deadlockLoserCodes` 149,1213 · `duplicateKeyCodes` 1062 / PostgreSQL 55P03 · 40001 · 40P01 · 53300 등) · `DeadlockLoserDataAccessException` 과 `CannotSerializeTransactionException` 의 `@Deprecated(since = "6.0.3")`. Connector/J `MysqlErrorNumbers`(`ER_LOCK_WAIT_TIMEOUT` 줄의 "Overrides "HY000" due to Bug#16634180" · 1213 → 40001) · `NativeProtocol`(`xOpen.equals("HY000")` 이면 `mysqlToSqlstate(errno)`) · `SQLError`(`sqlState.startsWith("40")` → `MySQLTransactionRollbackException`). PostgreSQL `varsup.c` — 16 가지 "database is not accepting commands to avoid wraparound data loss", 17 가지 "… that assign new transaction IDs …", 17 의 `xidWrapLimit - 3000000` · `- 40000000`, 13 의 `- 1000000` 과 거기서 다시 `- 10000000`. PostgreSQL 17 문서의 절 번호(24.1.2 · 24.1.5 · F.30 · 표 27.9 의 `WalSync`).
- 다른 글과 맞물림: 1205 가 교착 때문인 경우를 가리키는 "15번 시나리오 4" · "21번 시나리오 3"은 그 글들의 장애 4("교착 탐지를 껐더니 …") · 장애 3("풀이 너무 커서 느려진다")과 맞는다. 표의 leaf 링크는 검사기가 모두 있는 파일로 확인했다. 표의 코드 · 메시지 · 기본값 가운데 leaf 글에서 온 것(1205 의 50초 · `wait_timeout` 28800 · `max_standby_streaming_delay` 30초 · 4092 · `MY-014084` · ClickHouse · RocksDB 문구 등)은 앞 묶음들이 그 leaf 를 볼 때 원문과 맞춰 본 것이다.
- 글이 스스로 적은 한계: 기본 번역 경로는 소스 읽기로만 정리했다(JVM 에서 실행하지 않음) · JPA 경로의 매핑은 "[?]". 그대로 두었다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 57-db-incidents

본 것: `2-summary.md` 356줄 · `1-question.md` 19줄 · `3-answer.md` 88줄(463줄). 문제 없음.

- 확인해서 맞은 것 — GitLab 사후 분석: 타임라인의 시각과 값(± 17:20 수동 LVM 스냅숏과 "24 hours (at 01:00 UTC)" · ± 19:00 · ± 23:00 · `max_wal_senders` 3 → 32 · `max_connections` 8000 → 2000 과 "applied almost a year ago and was working fine" · strace 의 poll · ± 23:30 과 "a second or two" · "around 300 GB") · 절차 넷과 "primarily used for failover purposes and not for disaster recovery" · `pg_dump` 9.2 와 9.6 · `PG_VERSION` · DMARC · Azure 스냅숏이 DB 서버에는 꺼져 있던 것 · 시퀀스 100,000 · "around 60Mbps" · 약 18시간 · 2월 1일 17:00 과 18:00 · 서두의 "between 17:20 and 00:00 UTC"와 「Data loss impact」의 "17:20 UTC and 23:30 UTC"가 실제로 다르다 · "roughly 5,000 projects, 5,000 comments and 700 new user accounts" · 5 Whys 의 두 문제 · "there was no ownership" · PS1 항목. 글의 주소는 날짜가 빠진 새 주소로 넘어가 열린다.
- Sentry 글(David Cramer · 2015-07-23): "On Monday, July 20th, Sentry was down for most of the US working day" · "fewer than one million transactions left" · 단일 사용자 모드의 "general advice" · 새 하드웨어로의 페일오버 · 백로그 flush · "nearly 3 hours" · 한 relation 만 남은 것과 그 표의 쓰임 · "Five minutes later, the system was fully restored" · 이틀 뒤 "going on 24 hours" · 설정 여섯 줄 · 256GB 와 RAID 셋 · 갱신의 "internal limit of 1GB for the relevant paths".
- GitHub 글(Jason Warner · 2018-10-30): 22:52 · "restored in 43 seconds" · Orchestrator 의 정족수 · 22:54 · 23:02 · 23:07 · 23:09 · 23:11 · 23:13 의 "nearly 40 minutes"와 뒤 문단의 "30+ minutes" · 23:19 · 00:05 · "every four hours" · "decompress, checksum, prepare, and load" · "tested daily at minimum" · "never needed to fully rebuild an entire cluster from backup … delayed replicas" · 00:41 · 06:51 · 07:46 · 11:12 · "power decay function instead of a linear trajectory" · 13:15 · 16:24 · 16:45 의 "over five million hook events and 80 thousand Pages builds" · "~200,000 webhook payloads" · 23:03 · "24 hours and 11 minutes" · 954건 · "behaved as configured".
- PostgreSQL: 9.4 문서의 "fewer than 1 million transactions left"와 거부 문구 · 17 문서 24.1.5("refuse to assign new XIDs once there are fewer than three million transactions left" · "Operations that modify database records or truncate relations will fail. The VACUUM command can still be run normally" · "The only reason to use single-user mode in this scenario is if you wish to TRUNCATE or DROP unneeded tables … The three-million-transaction safety margin exists to let the administrator do this") · 17.0 릴리스 노트("vacuum is no longer silently limited to one gigabyte of memory") · `varsup.c` 의 임계값(위 56번과 같은 원문).
- 계산: 22:52 ~ 23:13 = 21분 · 22:52 ~ 다음 날 23:03 = 24시간 11분.
- 글이 "[?]"로 남긴 두 곳(커리큘럼의 "백업 5종" · Sentry 가 쓴 판)은 그대로 두었다.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 11 의 합과 검사

- 본 줄 수 2,989. 고침: 사실 0 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0. 제안 0 · 확인하지 못함 0. 질문 글(`1-question.md`)은 한 줄도 고치지 않았다.
- 불변식 1: 일곱 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 9 · 9 · 9 · 10 · 10 · 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.

### 묶음 11 의 출처 대조로 바로잡은 것

- 51 `2-summary.md:293`: 더한 풀이의 두 이름(`order_lines` · `Order_OrderLine`)은 맞지만 엔티티에 `@Table` 로 이름을 주지 않았을 때만 그렇다. 같은 글의 테이블은 `orders` 라서 그 조건을 덧붙였다. Hibernate 6.6.29 로 단방향 `@OneToMany List<OrderLine> lines` 의 메타데이터를 만들어 테이블 이름을 뽑았다(Spring 쪽은 `SpringImplicitNamingStrategy` 의 식을 옮긴 클래스와 `CamelCaseToUnderscoresNamingStrategy`): 이름을 주지 않으면 `Order_OrderLine` / `order_lines`, `@Table(name = "orders")` 이면 `orders_OrderLine` / `orders_lines`. Spring Boot 3.5.x `HibernateProperties` 는 이 두 규칙을 기본으로 건다. <https://github.com/spring-projects/spring-boot/blob/3.5.x/spring-boot-project/spring-boot-autoconfigure/src/main/java/org/springframework/boot/autoconfigure/orm/jpa/HibernateProperties.java>
- 나머지 둘(51 의 23번 글 링크 · 52 의 재고 차감 글 이름)은 링크가 가리키는 파일과 그 제목으로 맞춰 보았고 맞았다.

### 다음 묶음이 알아야 할 것 (묶음 11 뒤)

- 51 ~ 57번은 문서 인용 · 절 번호 · 소스의 식 · 사후 분석의 시각과 수가 모두 맞았다. 결함은 (가) 그 사이 생긴 글을 이름만으로 가리키는 줄, (나) 링크의 글자와 가는 곳이 다른 줄, (다) 같은 것을 정리 글과 정답이 다른 이름 규칙으로 적어 어긋나 보이는 곳에서만 나왔다. (다)는 한쪽을 지우기 전에 두 이름이 각각 어디서 나오는지 소스로 본다 — `order_lines` 는 Spring Boot 의 이름 규칙으로 맞는 이름이었다.
- 56 · 57번은 다른 글을 묶는 색인과 사건 글이다. 표의 값은 leaf 글과 같은 원문을 쓰므로, leaf 의 값이 뒤에 바뀌면 이 두 글의 같은 줄도 함께 본다.
- 받는 길: Hibernate User Guide 는 한 쪽짜리 HTML 이고 제목 줄로 절 번호를 한 번에 대조할 수 있다. CMU 노트는 웹 아카이브(`web/2025id_/…/fall2024/notes/NN-이름.pdf`)로 받는다. CockroachDB 문서의 `stable` 은 새 문서 자리로 넘어가 열리고, TiDB 문서는 `pingcap/docs` 저장소의 `.md`(가지 `master` 와 `release-8.5` 가 다를 수 있다 — 글이 가리키는 `stable` 쪽을 본다).
