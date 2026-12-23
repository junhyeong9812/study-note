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

## 묶음 02 (2026-12-23) — 06 ~ 10

기준: `origin/main` a6b11ef7 위에 묶음 01 의 커밋(a6e691f5 까지). 시작 때 `check_notes.py --all` = 873 PASS / 0 FAIL.

### 06-event-data-modeling

본 것: `2-summary.md` 320줄 · `1-question.md` 17줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:144 | 이해 | "생산자가 타임스탬프를 넣지 않으면 Kafka 생산자가 자기 현재 시각을 붙인다" → "애플리케이션 코드가 레코드에 타임스탬프를 넣지 않으면 Kafka 생산자 클라이언트가 자기 현재 시각을 붙인다" | 한 문장에 "생산자"가 두 뜻(이벤트를 내는 코드 · Kafka 클라이언트)으로 나와 누가 무엇을 하는지 읽히지 않았다. Kafka 4.1 `ProducerRecord` javadoc(<https://kafka.apache.org/41/javadoc/org/apache/kafka/clients/producer/ProducerRecord.html>): "If the user did not provide a timestamp, the producer will stamp the record with its current time." | 고침 |
| `2-summary.md`:142 | 사실 | 실험 3 의 "1,000건 중 5건" — 실험 1 · 2 는 2,000건이다. 실험 3 이 하루치(1,000건)만 본 것인지 | 실험 스크립트(`e.sql` §4)가 저장소에 없고 다시 돌리지 못했다. 출력에는 5건 · 02:59:58 만 있어 분모를 대조할 수 없다. 글의 기록이라 고치지 않았다 | 확인하지 못함 |

대조하고 맞은 것: CloudEvents 1.0.2 명세(v1.0.2 태그의 `spec.md`)의 필수 넷 · 선택 넷 · `id` 의 "Producers MUST ensure that `source` + `id` is unique for each distinct event" 와 재전송 MAY · `specversion` 의 값 `1.0` · `type` 예 `com.example.object.deleted.v2` · `dataschema` 의 "Incompatible changes to the schema SHOULD be reflected by a different URI" · `time` 의 "Timestamp of when the occurrence happened" 와 같은 `source` 의 일관성 MUST. Kafka 4.1 Topic Configs 의 `message.timestamp.type` 기본 `CreateTime` · `message.timestamp.after.max.ms` 기본 3600000(1 hour) · `message.timestamp.before.max.ms` 기본 9223372036854775807. PostgreSQL 17 문서 9.9.5 의 `now()`(트랜잭션 시작 시각) · `clock_timestamp()`. DDIA 1판 11장의 절 제목 둘(앞 묶음이 받아 둔 목차 사본). 실험의 수: 86.4초 간격이면 9시간 = 375건 · 15시간 = 625건, 90분 늦은 것이 `g % 30 = 0` 이면 10-01 에서 자정을 넘는 것은 g = 960(23:02) · 990(23:45) 둘이라 998 / 1000 / 2 와 "23시대" 가 맞다(생성 식은 글에 없어 출력에서 거꾸로 맞춘 것이다) · 재전송 40건 × 100 = 4,000 = 2%.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 07-batch-stream-architectures

본 것: `2-summary.md` 253줄 · `1-question.md` 18줄 · `3-answer.md` 75줄. 문제 없음(고친 것 없음).

대조하고 맞은 것: Kreps 2014(<https://www.oreilly.com/radar/questioning-the-lambda-architecture/> — `datePublished` 2014-07-02)의 "Code will always change." · "maintaining code that needs to produce the same result in two complex distributed systems is exactly as painful as it seems like it would be" · "if you want to reprocess up to 30 days of data, set your retention in Kafka to 30 days" · "Kafka or some other system that will let you retain the full log … and that allows for multiple subscribers" · "you don't run your reprocessing there" · 2x 저장과 high-volume writes · "The real advantage isn't about efficiency at all" · A/B 전환 · "not to try to do both at the same time". Marz 2011(글의 날짜 October 13, 2011)의 "Query = Function(All Data)" · CRUD → CR · realtime layer(11번) · "speed layer" 는 0번 · human fault-tolerance. 『Big Data』의 "Part 3. Speed layer" 와 April 2015(출판사 목차의 Internet Archive 2025 사본 · Manning 책 소개). Kafka 4.1 Consumer Configs 의 `auto.offset.reset`(earliest · latest · by_duration · none) · Topic Configs 의 `retention.ms` 604800000(7 days) · `retention.bytes` -1 · `segment.ms` 7 days · `local.retention.*` -2 · Design 의 "at least the last known value". Kafka 4.1.0 소스 `LogSegment.java` 의 `shouldRoll` · `timeWaitedForRoll`(`messageTimestamp - 첫 배치의 maxTimestamp`). 실험의 수: (1,000 − 30) × 100 + 20 × 100 = 99,000 · 97,000 · 96,000 + 100,000 = 196,000 · 로그 시작 2120 이면 3,000 − 2,120 = 880건이고 하루 100건이라 09-29 부터 9일 · 재실행 2005 → 995건 · 2094 → 906건 · 둘 다 09-28 부터 10일.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 08-idempotent-pipelines-and-backfill

본 것: `2-summary.md` 308줄 · `1-question.md` 17줄 · `3-answer.md` 70줄. 문제 없음(고친 것 없음).

대조하고 맞은 것: Beauchemin 2018(원 페이지는 403 이라 Internet Archive 2024 사본 — "Jan 8, 2018")의 "A pure task should be deterministic and idempotent" · "forcing an overwrite approach" · "each partition to a task instance" · UPDATE · APPEND · DELETE 대신 파티션 덮어쓰기 · "TRUNCATE PARTITION is typically a "free" metadata operation, a DELETE operation may be expensive" · "A persistent and immutable staging area" · 3년 일별이면 깊이 "beyond a thousand" · "hundreds of partition using a DAG that cannot be parallelized" · 2017 / 2018 세금 예와 "parameter tables" using effective dates · 차원 스냅샷 · 늦게 오는 사실은 event-processing time 으로 파티션 · "won't be able to benefit from partition pruning" · 두 시각으로 함께 나누기. 실험의 수: 100 × 10,000 × 2.5% = 25,000 · 300 × 10,000 × 3% = 90,000 · × 2.5% = 75,000(−16.7%) · 107 × 10,000 × 2.5% = 26,750. 동시 덮어쓰기와 `last_run_at` 의 풀이(READ COMMITTED 에서 둘째 DELETE 가 새 행을 보지 못함 · `now()` 가 트랜잭션 시작 시각)는 다시 돌리지 못해 논리로만 따라가 봤고 어긋남이 없다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 09-data-contracts-and-schema-registry

본 것: `2-summary.md` 414줄 · `1-question.md` 18줄 · `3-answer.md` 99줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:405 | 낡음 | "(문서 표기 Confluent Platform 8.3, 2026-10-07 열람)" → "(쓸 때 문서 표기 Confluent Platform 8.3, 2026-10-07 열람. 2026-12-23에 8.4 문서에서 아래 항목을 다시 확인)" | 글이 든 주소가 `platform/current` 라 판이 따라 바뀐다. 2026-12-23 의 릴리스 노트 제목이 "Release Notes for Confluent Platform 8.4" 다(<https://docs.confluent.io/platform/current/release-notes/index.html>). 8.4 문서에서 글의 문장을 다시 대조했다 — 아래 "대조하고 맞은 것" | 고침 |
| `2-summary.md`:137 | 낡음 | "…표가 또 달라진다(같은 문서)." 뒤에 "2026-12-23에 본 8.4 문서에는 셋째 정책 `LOGICAL`도 있다. JSON Schema에는 strict 규칙을 쓰고, 세 포맷 모두에 Flink·Iceberg가 스키마를 SQL로 옮기는 방식에 바탕을 둔 검사를 더한다."를 더함 | 같은 문서의 "Logical compatibility policy": "You can set a third compatibility policy, LOGICAL, alongside STRICT and LENIENT. For JSON Schema, LOGICAL applies the STRICT rules from the preceding tables. For Avro, Protobuf, and JSON Schema alike, LOGICAL also adds checks based on how Apache Flink or Iceberg maps the schema to SQL." 글은 정책을 lenient · strict 둘로만 적었다. 글이 쓰인 10-07 에 이 절이 있었는지는 보지 못했다 | 고침 |
| `2-summary.md`:217 | 이해 | "실험 2가 이 경우다." → "바로 아래 실험(이름 바뀐 필드가 하류에서 NULL이 된다)이 이 경우다." | 이 글의 실험 둘에는 번호가 없고(제목이 "실험: …"), 앞 실험의 갈래가 A · B · C 라 "실험 2" 가 가리키는 곳이 없다 | 고침 |

대조하고 맞은 것(Confluent 문서는 2026-12-23 의 8.4 판): "Schema Evolution and Compatibility" 의 기본 `BACKWARD`("not BACKWARD_TRANSITIVE") · "so that you can rewind consumers to the beginning of the topic" · X 가 X · X-1 을 읽고 X-2 는 "not necessarily" · Avro / Protobuf 규칙표의 여덟 행(HTML 표를 칸마다 풀어 글의 표 · 모형의 여섯 행 · Protobuf 열의 풀이와 같음) · Protobuf 는 `BACKWARD_TRANSITIVE` 권장("adding new message types is not forward compatible") · 호환되지 않는 변경은 "create a brand-new topic" · Maven Plugin. "Formats, Serializers, and Deserializers" 의 version byte + 4바이트 ID(big-endian) + Protobuf message indexes · "As of Confluent Platform 8.1.1 … 16-byte schema GUID in a message header" · `TopicNameStrategy` 가 기본이고 "implicitly requires all messages in the same topic to conform to the same schema" · `auto.register.schemas` · `use.latest.version`. API Reference 의 `defaultToGlobal` · `POST /compatibility/subjects/(subject)/versions`("perform the same compatibility check as register") · `is_compatible` · `verbose` 의 `messages` · 등록의 "409 Conflict – Incompatible schema". "Data Contracts" 의 "only available on Confluent Enterprise and Confluent Cloud with the Stream Governance Advanced package … version 7.4 or above". "Validate Broker-side Schemas IDs" 의 `confluent.value.schema.validation=true` 와 "Messages with a null value or a null key pass validation". Confluent `AbstractKafkaAvroDeserializer.getReaderSchema`(reader 가 없으면 writer 스키마). Apache Kafka 4.1 `TopicConfig.java` 에 schema 라는 낱말 0번. Avro 1.12.0 명세의 "An implementation may optionally use aliases" 와 enum `default`. ODCS: GitHub 릴리스의 최신이 v3.2.0(2026-09-08)이라 "최신판 v3.2.0" 은 지금도 맞다 · Data Quality 절의 라이브러리 지표 다섯과 `mustBeLessThan` · 전체 예제 파일의 `slaProperties`(latency · retention · frequency · timeOfAvailability) · `team`. 실험의 수: 130,300 + 129,900 + 130,100 = 390,300 · 100 / 300 = 33%.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 10-data-quality-and-data-observability

본 것: `2-summary.md` 302줄 · `1-question.md` 18줄 · `3-answer.md` 104줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:41 · 294 · `3-answer.md`:32 | 낡음 | "현재판(2026-09-25 갱신, …)" → "현재판(쓸 때 2026-09-25 갱신, 2026-12-23에 본 판은 2026-12-17 갱신. 둘 다 …)" · 본문과 정답 2 에 "(2026-12-17 갱신판도 다섯 이름이 같다)"를 더함 | Monte Carlo 의 글(<https://www.montecarlodata.com/blog-what-is-data-observability/>)이 2026-12-23 에 "Updated Dec 17 2026" 로 적는다. 다섯 축은 그대로 "Freshness Quality Volume Schema Lineage" 이고 Quality 의 풀이("percent NULLS, percent uniques and if your data is within an accepted range") · "I coined the term data observability in 2019" · "If 200 million rows suddenly turns into 5 million, you should know." 도 그대로다. 질문 2 가 "현재판"을 물어 정답의 판 표기도 맞췄다 | 고침 |
| `2-summary.md`:63 · 297 | 낡음 | "GX Core 1.23.2 문서" → "GX Core 문서 — 쓸 때 1.23.2, 2026-12-23에 1.25.0에서 다시 확인" | 글이 든 주소(`docs.greatexpectations.io/docs/core/…`)에 판이 없어 따라 바뀐다. 2026-12-23 의 "GX Core overview" 가 "Version: 1.25.0" 이고 "An Expectation is a verifiable assertion about data." 는 그대로다. Expectation 갤러리의 `ExpectColumnValuesToNotBeNull` 도 그대로다 | 고침 |
| `2-summary.md`:299 | 구조 | 근거 목록의 OpenLineage Object Model(`dataQualityMetrics` · `dataQualityAssertions` facet)이 본문 어디에서도 쓰이지 않는다. "1. 관측 5축"의 계보 줄이나 "적용 3"에 "검사 결과를 계보 이벤트의 facet 으로 실어 보낼 수 있다"는 한 줄을 넣거나, 근거에서 빼 11번으로 넘기는 안 | 원문(<https://openlineage.io/docs/spec/object-model>)의 문장은 글의 요약과 같다("row count, byte size, null count, distinct count …"). 본문에 새 내용을 더하는 일이라 제안으로 남긴다 | 제안 |

대조하고 맞은 것: dbt "Add data tests to your DAG" 의 "select statements that seek to grab "failing" records, ones that disprove your assertion" · "zero failing rows, it passes" · 내장 넷(`unique` · `not_null` · `accepted_values` · `relationships`) · singular. dbt-adapters 기본 매크로 셋(`unique` · `relationships` 는 `is not null` 로 거르고 `accepted_values` 는 `not in`). `severity`("error or warn (default: error)") · `error_if` · `warn_if`("default: !=0") · 예시 `error_if: ">1000"` `warn_if: ">10"` · `--warn-error`. `build` 의 "a test failure will cause those downstream resources to skip entirely". freshness 의 `loaded_at_field`. Micrometer "Gauges" 의 "the registration will be ignored" · "maintain only a weak reference" · "reporting a NaN or nothing". 실험의 수: 직전 평균 (400 + 400 + 0) / 3 = 266.7 · 400 × 40% = 160 · 10-04 09:00 − 10-02 06:40 = 2일 2시간 20분 · EWMA 는 α = 0.2 로 다시 계산하면 10,484 × 0.8 = 8,387 이고 분산 0.8 × (σ² + 0.2 × 10,484²) 의 3σ 가 13,813 으로 출력과 같다(3σ = 6,377 에서 σ 를 거꾸로 구함) · 3,842 는 10,183 − 8,050 = 2,133 보다 커 밴드 안 · 13,424 는 11,004 + 7,023 = 18,027 보다 작아 밴드 안 · 70 − 28 − 3 = 39일.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 02 의 합과 검사

- 본 줄: 2,117줄(다섯 주제의 세 파일).
- 고침: 사실 0 · 질문정답 0 · 낡음 4 · 이해 2 · 문장 0. 제안 1 · 확인하지 못함 1. 질문의 글은 고치지 않았다.
- 검사: 검사기 테스트 335개 OK · sync 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작 때와 같음) · `gen_area_readme.py --check` 같음.
- 불변식 1: 다섯 주제 모두 `git diff origin/main` 의 제목 줄 변경 0 · 질문 수(8 · 9 · 8 · 9 · 9)와 정답 수가 고치기 전과 같음 · 파일 목록 같음.

### 다음 묶음이 알아야 할 것

- 이 묶음에서 고친 것은 모두 **판이 박히지 않은 주소**에서 나왔다: `docs.confluent.io/platform/current`(2026-12-23 에 8.4) · `docs.greatexpectations.io/docs/core`(1.25.0) · Monte Carlo 의 글(2026-12-17 갱신) · ODCS `latest`(v3.2.0 그대로). 11 뒤의 주제가 `current` · `latest` · `stable` 주소를 쓰면 판과 인용 문장을 다시 본다. 본문의 인용 · 수치 · 실험의 계산은 다섯 주제 모두 원문과 맞았다.
- docs.confluent.io · docs.getdbt.com · docs.micrometer.io · openlineage.io · bitol-io.github.io · montecarlodata.com 은 `curl` 로 본문이 받아진다. medium.com 의 글과 oreilly.com 의 책 목차는 막혀 Internet Archive 사본으로 본다(Internet Archive 가 잠깐 내려가 있을 때가 있다 — 조금 뒤 다시 받는다).
- 실험 안의 갈래 이름(A · B · C)과 실험 번호가 섞인 가리킴("실험 2" · "실험 C")을 한 번씩 따라가 본다.
