# cs/data-engineering — 학습 글 검증 기록

- 무엇을: `cs/data-engineering/` 의 주제를 다섯씩 묶어 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 주제에는 `4-study.md` 가 없어 세 파일만 봤다.
- 어떻게: 글이 근거로 든 1차 출처(공식 문서 · 논문 · 출판사 목차)를 직접 받아 글의 문장과 글자 그대로 대조했다. 실험 기록은 다시 돌리지 못해(PostgreSQL · Java 21 없음) 출력 안의 수끼리 계산이 맞는지만 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 고친 기준: 출처로 확인된 틀림 · 질문과 정답과 정리 글의 어긋남 · 낡은 문장 · 뜻이 통하지 않는 문장만 고쳤다. 절의 제목 · 질문의 번호와 수 · 파일 이름은 그대로다.

## 묶음 01 (2026-12-23) — 01 ~ 05

기준: `origin/main` a6b11ef7. 시작 때 `check_notes.py --all` = 873 PASS / 0 FAIL.

### 01-system-of-record-and-derived-data

본 것: `2-summary.md` 232줄 · `1-question.md` 17줄 · `3-answer.md` 79줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:33 | 질문정답 | "이벤트 소싱에서는 이벤트 로그가 원천, 현재 상태 테이블이 파생이다(…)." → 같은 줄 끝에 "보통의 CRUD 시스템과는 거꾸로다. 거기서는 현재 상태 테이블이 원천이고 변경 로그(WAL·binlog)는 그 부산물이다."를 더함 | 질문 4 가 "이벤트 소싱에서는 그 관계가 어떻게 뒤집히나"를 묻고 정답 4 가 "보통의 CRUD 는 현재 상태 테이블이 원천 · 변경 로그는 부산물"로 답하는데, 정리 글에는 뒤집히기 전의 관계가 없었다(정답에만 있는 답). 정답의 문장을 정리 글로 옮겼다 | 고침 |
| `2-summary.md`:96 · 147 · 179 · 186 · 193 | 구조 | "커리큘럼 ⚠" · "(⚠ 커리큘럼)"이 풀이 없이 나온다(이 영역의 모든 주제에 같은 표기). 처음 나오는 자리에 "커리큘럼의 주의 항목"이라고 한 번 풀어 주는 안 | 장애 절의 `###` 제목 안에 들어 있어 제목은 바꿀 수 없다. 본문의 첫 자리만 푸는 것도 영역 열일곱 주제에 같은 꼴로 넣어야 해 제안으로 남긴다 | 제안 |

대조하고 맞은 것: DDIA 1판 목차의 절 제목 일곱(출판사 목차의 Internet Archive 2025-01-05 사본 — 일곱 모두 있음) · 3부 미리보기의 소제목 "Systems of Record and Derived Data"와 인용문 "A system of record, also known as source of truth, holds the authoritative version …"(2025-03-04 사본) · PostgreSQL 17 문서 7.4 의 `EXCEPT` 는 중복을 없애고 `EXCEPT ALL` 은 남김(<https://www.postgresql.org/docs/17/queries-union.html> "duplicates are eliminated unless EXCEPT ALL is used"). 실험의 수: 주문 금액을 `3 × (100 + 37·id mod 900)` 으로 다시 계산하면 revenue 1,644,900 · 주문 7 = 1,077 · 500 을 더한 주문 1 = 911 로 글의 출력과 같다(생성 식은 글에 없어 출력에서 거꾸로 맞춘 것이다).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 02-oltp-olap-and-warehouse

본 것: `2-summary.md` 256줄 · `1-question.md` 17줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:53 | 사실 | "운영 시스템에서 직접 받는 독립(independent) 마트, 둘 다 쓰는 혼합(hybrid) 마트도 있다(Oracle Data Warehousing Guide 「Data Marts」)." → "운영 시스템에서 직접 받는 독립(independent) 마트도 있다(Oracle Database Data Warehousing Guide 19c 1.1절 — 마트를 이 두 갈래로 나눈다)." | Oracle Database Data Warehousing Guide 19c 1.1 "What Is a Data Warehouse?"(<https://docs.oracle.com/en/database/oracle/oracle-database/19/dwhsg/introduction-data-warehouse-concepts.html>): "data marts exist in two styles. Independent data marts are those which are fed directly from source data. … Dependent data marts are fed from an existing data warehouse." — 이 안내서에 「Data Marts」라는 절은 없고 hybrid 라는 낱말도 없다(19c · 23ai 판 둘 다 0번). 정답 3 과 핵심 문장은 처음부터 종속 · 독립 둘만 적어 그대로 맞는다 | 고침 |
| 같은 줄 | 사실 | 혼합(hybrid) 마트라는 갈래가 Oracle 의 다른 글에 있는지 | Oracle 의 소개 글 "What Is a Data Mart?"(<https://www.oracle.com/autonomous-database/what-is-data-mart/>)는 마트의 원천으로 운영 시스템 · 중앙 웨어하우스 · 외부 데이터를 들 뿐 종속 · 독립 · 혼합으로 나누지 않고 hybrid 라는 낱말도 없다. Oracle BI Standard Edition One Tutorial 의 "Data Mart Concepts" A.3 은 "There are two basic types of data marts: dependent and independent" 다. 혼합 마트가 틀렸다고 확인한 것은 아니다 — 글이 든 출처에 없어서 뺐다 | 확인하지 못함 |
| `2-summary.md`:16 | 문장 | "…긴 질의가 적은 작업." → "…긴 질의가 적은 수로 오는 작업." | 앞 줄의 "짧은 요청이 많은 작업"과 짝인데 "긴 질의가 적다"가 "긴 질의는 드물다"로도 읽혔다 | 고침 |

대조하고 맞은 것: Armbrust 외 CIDR 2021 1절의 "first ETLed into lakes, and then again ELTed into warehouses, creating complexity, delays, and new failure modes" · "schema-on-write"(논문 PDF) · PostgreSQL 17 문서 9.28.4 Recovery Control Functions 에 `pg_last_xact_replay_timestamp` · 26.4 Hot Standby · `max_standby_streaming_delay` "The default is 30 seconds" · Microsoft Fabric "Load tables in a dimensional model" 의 staging 테이블(문서 저장소의 원문) · DDIA 1판 3장 절 제목 넷. 실험의 수: 34,995,000 − 34,867,682 = 127,318 · 10,000 − 9,964 = 36 · tps 4,338~4,485 는 15,605~17,073 의 약 1/4 · 22초에 8~9회 = 2.4~2.75초/회.

문장 다듬기: 1줄(위 표).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 03-dimensional-modeling

본 것: `2-summary.md` 301줄 · `1-question.md` 18줄 · `3-answer.md` 86줄. 고친 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:69 | 질문정답 | 정답 7 의 "날짜 차원은 1행이라 `Nested Loop` + 팩트의 `Bitmap Heap Scan`(date_key 인덱스)으로 붙었다"가 정리 글(165줄 · 301줄)에는 없다. 정리 글의 실험 설명에 같은 문장을 한 줄 넣는 안 | 질문 7 은 정리 글의 해시 조인 · 비트맵 설명만으로 풀린다(어긋남은 아니다). 이 문장은 글의 실험 기록이고 실험을 다시 돌리지 못해 정리 글에 옮겨 적지 않았다 | 제안 |

대조하고 맞은 것: Kimball Group "Dimensional Modeling Techniques" 하위 페이지 열여섯(Grain — "the pivotal step" · "binding contract" · "different grains must not be mixed in the same fact table" / Star Schemas and OLAP Cubes / Dimension Table Structure — "wide, flat denormalized tables with many low-cardinality text attributes" / Snowflaked Dimensions / Four-Step Dimensional Design Process / Additive, Semi-Additive, and Non-Additive Facts / Conformed Dimensions / Drilling Across — "sort-merge" / Multipass SQL — "must never issue SQL that joins two fact tables together across the fact table's foreign keys" / Header/Line Fact Tables / Allocated Facts — "unless this aggregation delivers query performance advantages" / Nulls in Fact Tables / Null Attributes in Dimensions / Late Arriving Dimensions — "type 1 overwrites" / Degenerate Dimensions / 팩트 테이블 세 종류) — 글의 요약이 원문보다 넓거나 좁은 곳을 찾지 못했다. PostgreSQL 17 문서 50.5 Planner/Optimizer 의 조인 세 가지 · DDIA 1판 3장 "Stars and Snowflakes: Schemas for Analytics". 실험의 수: 지역별 매출 셋의 합 12,217,500 · 카테고리 넷의 합 12,217,500 · 2 × 12,217,500 = 24,435,000 · 0.62 / 0.2067 / 235 ÷ 10,150 = 0.0232.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 04-slowly-changing-dimensions

본 것: `2-summary.md` 314줄 · `1-question.md` 18줄 · `3-answer.md` 109줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:66(새 줄) | 질문정답 | (없음) → "이 유효 기간은 '그 속성 값이 현실에서 언제부터 언제까지 참이었나'를 담는다. database/50의 유효 시간(valid time)과 같은 축이다. 보통의 Type 2는 기록 시간(DB가 그 사실을 언제 알았나)을 따로 두지 않는다. 그래서 소급 정정을 하고 나면 '그때 알던 기준'의 리포트는 다시 뽑을 수 없다. 그것이 필요하면 두 시간을 모두 두는 바이템포럴로 간다(database/50 §1·§2)." | 질문 9 가 "Type 2 유효 기간과 database/50 의 유효 시간은 어떤 관계인가"를 묻는데 정리 글에는 반열린 구간의 까닭만 있고 두 시간의 관계가 없었다(정답 9 에만 있는 답). 정답 9 의 문장을 정리 글의 "Type 2의 행 변화" 절로 옮겼다. 낱말(유효 시간 · 기록 시간 · 바이템포럴)은 `database/50` 정리 글 §1 의 풀이와 같다 | 고침 |

대조하고 맞은 것: Kimball Group Type 0 ~ 7 페이지 여덟 · Dimension Surrogate Keys · Natural, Durable, and Supernatural Keys(퇴사 뒤 재입사의 예) · Late Arriving Dimensions("the associated fact rows must be restated") · Design Tip #152(Margy Ross, February 5, 2013 — "Ralph introduced the concept of slowly changing dimension (SCD) attributes in 1996" · "4 + 1 equals 5" · "suggested by an HP engineer in 2000 … both 2 + 3 + 1 and 2 x 3 x 1 equal 6" · Type 7 "same functionality as type 6 … via dual keys instead of physically overwriting") · Design Tip #147(Warren Thornthwaite — 옛 키와 새 키를 내구 키로 잇는 매핑) · PostgreSQL 17 문서 11.8 Partial Indexes("enforces uniqueness among the rows that satisfy the index predicate, without constraining those that do not") · 8.17 Range Types. 글이 가리키는 `database/50` 의 §3(반열린 구간) · §4 · §5 는 그 글의 절 번호와 맞다. 실험의 수: 8월 매출 100~600 을 지역 둘씩 묶으면 300 / 700 / 1,100, 이사 뒤 1,000.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 05-change-data-capture

본 것: `2-summary.md` 423줄 · `1-question.md` 18줄 · `3-answer.md` 97줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:409 | 낡음 | "Debezium Features (stable = 3.7)" → "Debezium Features (stable — 쓸 때 3.7, 2026-12-23에 3.8에서 인용 문장을 다시 확인)" | Debezium 의 releases 페이지(<https://debezium.io/releases/>)가 2026-12-23 에 stable 을 3.8.0.Final 로 적는다. 글이 `stable` 주소로 든 문장들(Features 의 "Ensures that all data changes are captured" · PostgreSQL 커넥터의 스냅샷 흐름 · "Logical decoding does not support DDL changes" · `tombstones.on.delete` 기본 true · "Possible duplicates" · `op` 값 여섯 · 증분 스냅샷 중 스키마 변경 미지원 · MySQL 커넥터의 `when_needed` · `no_data`)은 3.8 의 글에도 그대로 있다 | 고침 |
| `2-summary.md`:232 | 이해 | "- 관찰" → "- 관찰(C1~C4는 실험 C가 아니라 이 실험 D의 단계 이름이다. 아래 실험 E의 D1~D3도 실험 D가 아니라 실험 E의 단계 이름이다. 두 실험의 스크립트 파일 이름이 `c.sh`·`d.sh`다)" | 실험 D 의 단계가 C1~C4, 실험 E 의 단계가 D1~D3 이어서 "실험 D(C3)" 같은 가리킴이 실험 C · D 로 읽힌다. 실험 블록의 글자는 기록이라 바꾸지 않고 풀이를 한 줄 달았다(스크립트 이름은 글의 실험 목록 422 · 423줄) | 고침 |
| `2-summary.md`:338 | 이해 | "행을 잃거나(B1) 늘릴 수(B2·A) 있다" → "행을 잃거나(실험 B의 B1) 늘릴 수(실험 B의 B2, 실험 C의 방식 A) 있다" | "A"가 실험 A 로 읽히는데 뜻은 실험 C 의 방식 A(덧붙이기)다 | 고침 |

대조하고 맞은 것: PostgreSQL 17 문서 47.2.1 · 47.2.2("A logical replication slot knows nothing about the state of the receiver(s)" · "persisted only at checkpoint … Logical decoding clients are responsible for avoiding ill effects from handling the same message more than once") · 47.2.5("will show exactly the state of the database after which all changes will be included in the change stream") · F.43 test_decoding · 19.6 `max_slot_wal_keep_size`("-1 (the default) … unlimited") · 52.19 `pg_replication_slots`(`wal_status` 네 값 · `safe_wal_size` 는 상한이 -1 이면 NULL · `inactive_since` · `invalidation_reason` 의 `wal_removed`) · 29.1 Publication("subsequent UPDATE or DELETE operations will cause an error on the publisher") · 53.5.3("Before the first DML message for a given relation OID, a Relation message will be sent") · Debezium PostgreSQL 커넥터 문서의 Replica identity 절("the connector does not emit UPDATE or DELETE events for that table")과 delete events 절("a delete event has no before field")이 서로 다르다는 글의 지적도 원문 그대로다 · Debezium 블로그 2021-10-07 의 "The default chunk size is 1,024"와 Limitations · Kafka 4.1 `delete.retention.ms` "Default: 86400000 (1 day)" · Design 의 tombstone · Operations 의 "hash(key) % number_of_partitions … potentially be shuffled by adding partitions" · MySQL 8.4 19.1.6.4 `binlog_expire_logs_seconds` Default Value 2592000 과 `binlog_expire_logs_auto_purge`(원 페이지는 지금도 오류 화면이라 Internet Archive 2025 사본으로 봤다). 실험의 수: 덧붙이기 6 + 3 = 9행 · 600 + 100 + 100 + 150 = 950 / upsert 6행 · 650 · WAL 조각 16 MB × 3 = 48 MB · × 10 = 160 MB.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 01 의 합과 검사

- 본 줄: 2,060줄(다섯 주제의 세 파일).
- 고침: 사실 1 · 질문정답 2 · 낡음 1 · 이해 2 · 문장 1. 제안 2 · 확인하지 못함 1. 질문의 글은 고치지 않았다.
- 검사: 검사기 테스트 335개 OK · sync 테스트 35개 OK(첫 실행에서 1개가 실패했다가 다시 돌린 두 번은 통과 — 글만 고친 변경과 무관해 보이나 까닭은 보지 않았다) · `check_notes.py --all` 873 PASS / 0 FAIL(시작 때와 같음) · `gen_area_readme.py --check` 같음.
- 불변식 1: 다섯 주제 모두 `git diff origin/main` 의 제목 줄 변경 0 · 질문 수(8 · 8 · 9 · 9 · 9)와 정답 수가 고치기 전과 같음 · 파일 목록 같음.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 근거 목록에 출처를 절 번호까지 적어 두어 대조가 빠르다. 틀린 곳은 본문보다 **출처의 이름과 범위**(안내서의 절 이름 · 그 출처에 없는 갈래를 덧붙인 것)와 **정답에만 있는 답**((연결) 질문이 다른 영역의 글을 가리킬 때 정리 글에 다리가 없음)에서 나왔다.
- `stable` 주소로 든 Debezium 문서는 2026-12-23 에 3.8 이다(글은 3.7 로 적음). Kafka 4.1 · PostgreSQL 17 · MySQL 8.4 는 판을 박은 주소라 그대로다. 06 뒤의 주제가 Debezium · Kafka 의 `stable` · `current` 주소를 쓰면 판을 다시 본다.
- kimballgroup.com · debezium.io · postgresql.org · kafka.apache.org 는 `curl` 로 원문이 받아진다. dev.mysql.com 의 8.4 설명서는 오류 화면이라 Internet Archive 사본으로 본다. oracle.com 의 소개 글과 docs.oracle.com 도 `curl` 로 본문이 받아진다.
