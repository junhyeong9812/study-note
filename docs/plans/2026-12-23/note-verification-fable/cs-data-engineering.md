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

## 묶음 03 (2026-12-23) — 11 ~ 17

기준: `origin/main` a6b11ef7 위에 묶음 02 의 커밋(f4658e5b 까지). 시작 때 `check_notes.py --all` = 873 PASS / 0 FAIL. 이 묶음은 주제가 일곱이다(영역의 남은 주제 전부).

### 11-data-lineage

본 것: `2-summary.md` 286줄 · `1-question.md` 18줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:278 | 낡음 | "OpenLineage "Object Model"(문서 1.53.0)" → "OpenLineage "Object Model"(쓸 때 문서 1.53.0, 2026-12-23에 1.56.0에서 아래 OpenLineage 항목을 다시 확인)" | 글이 든 주소(`openlineage.io/docs/spec/…`)에 판이 없어 따라 바뀐다. 2026-12-23 의 다섯 페이지(Object Model · Run Cycle · SQL Job Facet · Column Level Lineage Dataset Facet · Naming Conventions)가 모두 "Version: 1.56.0" 이다. 글의 문장은 1.56.0 에도 그대로다 — 아래 "대조하고 맞은 것" | 고침 |

대조하고 맞은 것(OpenLineage 문서는 2026-12-23 의 1.56.0 판): Object Model 의 "Jobs are identified by a unique name within a namespace" · cron 의 Python 스크립트 예 · "runId that is generated by the client as UUID … It is recommended to use UUIDv7 format" · "this should result in a separate Run for each day" · Dataset 의 "For databases, this should be a table. For cloud storage, this is often an object in a bucket. This can represent a directory" · RunEvent(runtime) · JobEvent("also known as static lineage") · DatasetEvent(design-time) · Run facet 목록의 `sql`("Captures the SQL query, if this job runs one")과 SQL Job Facet 문서의 `job.facets.sql`(글이 적은 두 문서의 어긋남이 지금도 그대로다) · `version` facet 의 "Iceberg snapshot ID" · `outputStatistics`("row count and byte size"). Run Cycle 의 상태 여섯과 "COMPLETE, ABORT and FAIL are terminal events" · BATCH · STREAMING · SERVICE. Column Level Lineage 의 DIRECT(IDENTITY · TRANSFORMATION · AGGREGATION) · INDIRECT(JOIN · GROUP_BY · FILTER · SORT · WINDOW · CONDITIONAL — "IF, CASE WHEN or COALESCE") · 변환마다 `type` · `subtype` · `description` · `masking`. Naming 의 `postgres://{host}:{port}` · `{database}.{schema}.{table}`. OpenLineage 2-0-2 JSON 스키마의 `outputFacets`. PostgreSQL 17 문서 39.2 의 `_RETURN` 규칙. 실험의 수(다시 돌리지 못해 글의 SQL 여덟 줄에서 손으로 따라감): 테이블 간선 9 · `raw.orders` 하류 다섯과 홉 수 · `region` 의 직접 파생 넷 · INDIRECT 로 더해지는 둘(`daily_revenue.revenue` 3 · `dash.revenue.revenue` 4) · `dash.revenue.revenue` 의 원천 다섯(모두 거리 4) · `raw.users.email` 의 사본 넷 — 모두 글의 출력과 같다. 컬럼 간선 40 은 모형이 간선을 세는 법이 글에 없어 대조하지 못했다(출력 그대로 둠).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 12-data-retention-and-erasure

본 것: `2-summary.md` 311줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:128 | 문장 | "**그 데이터를 연 유일한 키**를 지워" → "**그 데이터를 열 수 있는 유일한 키**를 지워" | "연"이 지난 일로 읽혀 뜻(복호할 수 있는 단 하나의 키)이 흐렸다. 뜻은 그대로다 | 고침 |

문장 다듬기: 1줄(위 표의 줄이 전부다).

대조하고 맞은 것: EDPB Guidelines 02/2025 확정판(PDF 표지 "Version 2.0 · Adopted on 07 July 2026")의 §4.2 문단 48("In general, it is not advisable to store personal data on the blockchain") · 문단 50("technical impossibility cannot be invoked to justify non-compliance with GDPR requirements") · 문단 51("upon deletion of this decryption key, the encrypted data will be unintelligible, at least until the algorithm is broken, the decryption techniques advance sufficiently …, or if the key had already been compromised or leaked" · "encrypted personal data is still personal data and encryption does not remove the need for GDPR compliance") · §5.2 의 제목 "Right to erasure and right to object". Kafka 4.1 Design "Log Compaction"(앞 묶음이 받아 둔 4.1 판)의 "The active segment will not be compacted even if all of its messages are older than the minimum compaction time lag" · "logs that do not exceed min.cleanable.dirty.ratio are not compacted" · "this compaction deadline is not a hard guarantee". Kafka 4.1 `Admin.java` 의 `deleteRecords`("Delete records whose offset is smaller than the given offset of the corresponding partition") · 글이 든 `docs/design/design.md` 가 4.1 브랜치에 있음. event-driven.io 글(2023-11-26)의 "For GDPR, it's 30 days" · Forgettable Payload 의 "URN or link" · "we should NEVER put PII information like email, user name, or insurance id into the topic or stream name" · Crypto Shredding. 실험의 수: 평문 `user_002@example.invalid` 24바이트 + nonce 12 + 태그 16 = 52 · 30,000 + 41,000 = 71,000 · 103,000 − 71,000 = 32,000 · 잔존 테이블 다섯(출력의 아홉 줄을 테이블로 묶음).

GDPR 조문(제4조 1항 · 5항 · 제5조 1항 (e) · 제12조 3항 · 제17조 1항 · 3항 · 제19조 · 전문 26)은 이번에 원문을 다시 받지 않았다 — 글이 요약한 사유 여섯 · 예외 다섯 · "1개월 + 2개월 연장"은 조문의 항목 수 · 기간과 어긋나는 데가 보이지 않아 고친 것이 없다(확인하지 못함으로 세지 않고 여기 적는다. 대조 워커가 EUR-Lex 사본으로 한 번 더 보면 좋다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 13-data-vault

본 것: `2-summary.md` 326줄 · `1-question.md` 18줄 · `3-answer.md` 89줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:17 ~ 22 · 25 | 질문정답 | 정답 2 의 그림과 풀이가 원천 컬럼을 `record_source` 로 적는데 정리 글의 그림(1절)과 실험 SQL 은 `rec_source` 다. 정답을 `rec_source` 로 맞추는 안 | 같은 컬럼의 이름이 두 글에서 다르다. 뜻(record source)은 정리 글 본문에 풀려 있어 학습자가 헷갈릴 정도는 아니라 고치지 않고 남긴다 | 제안 |

대조하고 맞은 것: AutomateDV "Hashing" 의 단일 컬럼 식 `CAST((MD5_BINARY(NULLIF(UPPER(TRIM(CAST(… AS VARCHAR))), ''))) AS BINARY(16))` · 여러 컬럼의 `CONCAT_WS('||', IFNULL(…, '^^'))` · "choose between MD5 (md5), SHA-1 (sha1) and SHA-256 (sha)" · "AutomateDV will use MD5 by default" · "we do not use hashing for the purposes of security (but rather optimisation and uniqueness)" · "an attacker may be able to brute-force the hashing" · "As per Data Vault 2.0 Standards, HASHDIFF columns should contain the natural key … and the payload" · "automatically sort the provided columns alphabetically". "Satellites" 의 "a concatenation of the payload (below) and the primary key" · `EFFECTIVE_FROM` 은 "not part of the DataVault 2.0 standard". "Point In Time (PIT) tables" 의 "query assistant structure, part of the Business Vault" · "record the Hash Key and the LDTS value" · "equi-joins" · "when referencing at least two Satellites and especially when the Satellites have different rates of update". "NULL Handling" 의 "If all components of a non-hashdiff (PK/HK) hashed column are NULL, then the whole key will evaluate as NULL and the record will not be loaded". Wikipedia "Data vault modeling" 의 절 이름(Basic notions · Layers · Hubs · Links · Satellites · Loading practices · Data vault and dimensional modelling) · "single version of the facts" · "cleansing is done in the data marts". Elsevier 도서 페이지 목차의 "4.3. Hub Definition" · "11.2. Hashing in the Data Warehouse" · "13.10. Creating Dimensions from Same-As Links". 계산: `md5('C001')` = 928c6512… · `md5(' c001 ')` = 059f750f… · `md5('C002')` = dd21c430… · 전각 공백을 앞에 둔 `C001` 의 md5 = f5803043…(Python `hashlib` 로 다시 계산 — 넷 모두 글과 같음) · 10²⁰ ÷ 2¹²⁹ = 1.47 × 10⁻¹⁹ · 3 × 2 = 6행 · 3 × 1000 + 3 × 3000 = 12000 · PIT 예의 좌표(10-03 의 billing 은 10-01, 10-04 는 10-04). 계획 · 실행 시간 측정은 다시 돌리지 못했다(글의 기록 그대로 둠).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 14-lakehouse-table-formats

본 것: `2-summary.md` 321줄 · `1-question.md` 19줄 · `3-answer.md` 91줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:92 · 274 · `3-answer.md`:81 | 사실 | "해당 스냅샷이 없으면 "정보가 부족하다는 오류를 내야 한다"" → "그 시각 이전의 스냅샷이 없거나 `snapshot-log`(선택 필드)가 비어 있으면 "빠진 메타데이터가 무엇인지 알려 주는 오류 메시지를 내야 한다"(… "should raise an informative error message about the missing metadata")". 장애 3 과 정답 9 의 "정보가 부족하다는 오류" · "정보 부족 오류"도 "빠진 메타데이터를 알려 주는 오류 메시지"로 | Iceberg Table Spec Appendix F "Point in Time Reads (Time Travel)"(<https://iceberg.apache.org/spec/>): "If no snapshot exists prior to the timestamp given or "snapshot-log" is not populated (it is an optional field), then systems should raise an informative error message about the missing metadata." 글은 따옴표 안에 "정보가 부족하다는 오류"로 옮겼는데, 원문은 "무엇이 빠졌는지 알려 주는(informative) 오류"이고 조건도 둘이다 | 고침 |

대조하고 맞은 것(Iceberg 문서 `docs/latest` 는 2026-12-23 에도 1.12.0 — 릴리스 페이지 "Apache Iceberg 1.12.0 was released on September 29, 2026"): Configuration 의 `commit.retry.num-retries` 4 · `min-wait-ms` 100 · `max-wait-ms` 60000 · `total-timeout-ms` 1800000 · `history.expire.max-snapshot-age-ms` 432000000(5 days) · `min-snapshots-to-keep` 1 · `max-ref-age-ms` `Long.MAX_VALUE (forever)` · `write.target-file-size-bytes` 536870912(512 MB) · `write.metadata.delete-after-commit.enabled` false · `previous-versions-max` 100 · `format-version` 기본 2. Maintenance 의 "small data files causes an unnecessary amount of metadata and less efficient queries from file open costs" · "It is dangerous to remove orphan files with a retention interval shorter than the time expected for any write to complete … The default interval is 3 days" · HDFS authority 를 바꾼 경우의 "data loss" · "they are no longer available for time travel queries". Spark Procedures 의 `older_than`(Default: 5 days ago) · `retain_last`(defaults to 1). Spark Queries 의 `TIMESTAMP AS OF` · `VERSION AS OF`("a long snapshot ID or a string branch or tag name") · `partitions` 메타데이터 테이블의 `file_count` · `total_data_file_size_in_bytes`. Reliability 의 "O(n) with the number of partitions" · "persistent tree structure". Spec 의 "Versions 1, 2 and 3 … complete and adopted … Version 4 is under active development and has not been formally adopted" · Goals 의 "O(1) remote calls" · "Manifest files are reused across snapshots" · "Append operations have no requirements and can always be applied" · replace · delete · 식 기반 delete · 스키마 변경의 규칙 · File System Tables 의 "deprecated and will be removed in version 4 … unsafe in object stores and local file systems" · `replace` · `overwrite` · `delete` operation 의 뜻 · "v4 forbids new equality deletes" · Version 1 의 "Parquet, Avro, and ORC". Delta `PROTOCOL.md`(master)의 "Delta's transactions are implemented using multi-version concurrency control (MVCC)" · "after a user-specified retention period (default 7 days)" · "Writers MUST never overwrite an existing log entry … atomic primitives" · "PUT-if-absent" · 툼스톤의 만료 규칙. Hudi "Timeline"(문서 판 1.2.1)의 `<requested instant>.<action>.<state>` · `<requested instant>_<completed instant>.<action>` · REQUESTED · INFLIGHT · COMPLETED · 액션 이름들, "Concurrency Control" 의 OCC · MVCC · NBCC. CIDR 2021 논문(앞 묶음이 받아 둔 PDF)의 "although it does not support concurrent writers" · "only support transactions on one table at a time". 실험의 수: 400 − 59 ~ 96 → 유실 76 ~ 85% · 971 ~ 1447 ÷ 400 = 2.4 ~ 3.6배 · 400 + 실패 = 1371 ~ 1847 · 600 − 100 = 500 · 1,000,000 ÷ N. 모형 실험은 다시 돌리지 못했다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 15-data-mesh-and-data-products

본 것: `2-summary.md` 316줄 · `1-question.md` 18줄 · `3-answer.md` 97줄. 문제 없음(고친 것 없음).

대조하고 맞은 것: Dehghani 2019(martinfowler.com — "20 May 2019")의 실패 모드 셋의 제목("Centralized and monolithic" · "Coupled pipeline decomposition" · "Siloed and hyper-specialized ownership") · "teams who have no incentive in providing meaningful, truthful and correct data" · 제품 조건 여섯의 제목 · "field type formatting, identifying polysemes across different domains, datasets address conventions, common metadata fields, event formats such as CloudEvents" · 'artist' 예 · 'play event' 의 두 제품("one near-real-time with lower level of accuracy, including missing or duplicate events, and one with longer delay") · "An architectural quantum, as described in Building Evolutionary Architectures". Dehghani 2020("03 December 2020")의 "collectively necessary and sufficient" · "Architectural quantum, as defined by Evolutionary Architecture, is the smallest unit of architecture that can be independently deployed with high functional cohesion" · "how to identify a 'podcast listener' is a global concern" · 'podcast audienceship' · 대조표의 줄들("Responsible for modeling polysemes" · "Measure success based on the network effect" · "Automated processes implemented by the platform" · "Detect error and recover through platform's automated processing") · "the skills needed to provision this infrastructure are specialized and would be difficult to replicate in each domain". Bitol ODPS(`latest` 는 2026-12-23 에도 v1.1.0 — 변경 기록 "v1.1.0 … APPROVED")의 `apiVersion` Required Yes · `status` 값 다섯 · `outputPorts` "You need at least one, as a data product without output is useless" · `contractId` `[Optional]` · `team` Required No. 실험의 수: 505 − 183 = 322 · 카탈로그 일곱 가운데 셋. Python · Java · PostgreSQL 실험은 다시 돌리지 못했다. O'Reilly 도서 페이지는 열지 않았다(글이 "목차만 확인"으로 적은 범위).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 16-de-symptom-index

본 것: `2-summary.md` 455줄 · `1-question.md` 17줄 · `3-answer.md` 86줄. 문제 없음(고친 것 없음).

이 글은 다른 열다섯 주제의 실험 수와 장애 시나리오 번호를 옮긴 색인이라, 바깥 출처가 아니라 **가리킨 글**과 대조했다. leaf 표기 `NN-k` 일흔 남짓을 각 주제의 「장애 시나리오와 대처」 제목 차례와 맞춰 봤고(01 · 02 · 07 · 11 은 넷, 나머지는 다섯 — 모두 맞음), 표에 옮긴 수를 leaf 글에서 찾아 맞췄다: 10번의 ±6,377 → ±13,813 · 39일 중 21일 · `INSERT 0 0` · NULL 40% / 08번의 1행 → 2행 · 25,000 → 50,000 · 6b · 107 vs 100 · 90,000 → 75,000(−17%) · `fee_before_backfill` / 03번의 1,350,000 → 2,700,000 · 12,217,500 vs 13,217,500 · 0.62 와 0.0232 · 상세 1,200 + 합계 줄 600 / 04번의 `matched_rows` · seoul 300 · busan 700 → 1,000 · `customer_key 102` · 진단 (1) ~ (4) / 05번의 48 MB → 160 MB · 6행 650 → 9행 950 · 서버 로그와 커넥터 오류 문구 · 적용 §2 · §4 / 06번의 998 · 375 · 2,040 · 2,002 → 2,000 · 5건 / 07번의 96,000 → 196,000 · 99,000 → 100,000 · 30일 3,000건 → 9일 880건 · 906 ~ 995 / 02번의 9964 · 0.40 ~ 0.52 → 1.45 ~ 2.78 / 01번의 `mismatched 50, diff_sum 25000` / 12 ~ 15번의 수(이 묶음에서 본 값). `Reconcile.java` 의 출력은 글의 규칙을 손으로 따라가 맞췄다: 65,535 × 250 = 16,383,750 · 964 × 250 = 241,000 · 1,003 × 250 = 250,750 · 250,000 ÷ 1.1 = 227,273 · 여덟 파티션의 모양 일곱(규칙의 차례대로 적용하면 출력의 모양과 같다). 다시 돌리지는 못했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 17-de-incidents

본 것: `2-summary.md` 361줄 · `1-question.md` 18줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:138 ~ 150 | 사실 | Unity 의 8-K Exhibit 99.1 · 10-Q · 실적 발표 준비 원고에서 옮긴 인용과 수($320.1M · $184.0M · $110.0 million · 가이던스 $1,350M ~ $1,425M · 60% · 30% · 10% · "PinPointer" 표기) | sec.gov 가 이 환경의 요청에 403 을 줬고(연락처를 밝힌 User-Agent 를 요구하는 것으로 보인다 — 이름을 싣지 않는 규칙이라 그렇게 보내지 않았다), 준비 원고의 원 주소도 글이 적은 대로 막혀 있다. 보관 사본으로 돌아 받는 길은 이 환경의 권한 판정이 막아 열지 못했다. 고친 것 없음 | 확인하지 못함 |
| `2-summary.md`:177 ~ 190 | 사실 | Equifax 10-K 둘(2022 · 2024 회계연도)의 "CFPB Matters" 와 CFPB 동의 명령 ¶99 ~ 101 · 108 · 109 에서 옮긴 인용과 수(2022-04-08 · 60만 명 이상 · 139,000명 · "test code" · $15M) | 위와 같은 까닭(sec.gov 403 · consumerfinance.gov 는 글이 적은 대로 403 · 보관 사본은 열지 못함). 고친 것 없음 | 확인하지 못함 |

대조하고 맞은 것: PHE 발표문(GOV.UK — "Published: 4 October 2020 · Last updated: 5 October 2020 · Added background information")의 인용 여섯("A technical issue was identified overnight on Friday 2 October …" · "15,841 cases between 25 September and 2 October" · "exceeded the maximum file size that takes these data files and loads then into central systems" · "splits large files and a full end to end review" · "a number of automated and manual checks" · "by specimen date … Today and yesterday's headline number are large due to the backlog") · "over 75% (11,968)" · "by 1am on 3 October" · "between 24 September and 1 October" · 날짜별 표의 여덟 줄(957 · 744 · 757 · 0 · 1415 · 3049 · 4133 · 4786 — 합 15,841 · 마지막 셋 11,968 · 75.6%). Hansard API(`debates/debate/<토론 ID>.json`)의 Hancock 발언 넷("a failure in the automated transfer of files from the labs to PHE's data systems" · "The problem emerged in a PHE legacy system. We had already decided in July to replace this system" · "as of 9 am today, 51% of the cases have now been contacted a second time for contact tracing purposes" · "the challenge of a maximum file size error is that it would not necessarily have appeared on that sort of flow chart"). Microsoft Support 의 ".xls file format has a limit of 65,536 rows in each sheet, while the .xlsx file format has a limit of 1,048,576 rows per sheet". BBC 의 "known as XLS" · "about 65,000 rows" · "each test result created several rows" · "about 1,400 cases" · "CSV files" · "smaller batches". Equifax 발표문("August 02, 2022")의 인용 다섯("a legacy, on-premise server environment in the U.S. slated to be migrated" · "between March 17 and April 6. We can confirm the issue was fixed on April 6. Information in consumer credit reports was not changed" · "less than 300,000 consumers experienced a score shift of 25 points or more" · "a mistake made by our technology team, in one of our legacy applications" · "accelerating the migration" · "collaborating with our customers"). 실험의 수: 65,535 ÷ 3 = 21,845 · 24,000 − 21,845 = 2,155 · 5,155 · 8,155 · 합 15,465 · 건수 합 156,000 · 65,535 ÷ 1,400 = 46.8 · 9,000 + 1,500 = 10,500(70%) · 0 ~ 100 가운데 90 이상 11개 값(10.9%)과 10,808 / 100,000. 같은 PHE 사건을 적은 `data-analysis/28-da-incidents` 사건 4 의 수(15,841 · 11,968 · 75.6%)는 이 글과 같다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 03 의 합과 검사

- 본 줄: 3,104줄(일곱 주제의 세 파일).
- 고침: 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1. 제안 1 · 확인하지 못함 2. 질문의 글은 고치지 않았다.
- 검사: 검사기 테스트 335개 OK · sync 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작 때와 같음) · `gen_area_readme.py --check` 같음.
- 불변식 1: 일곱 주제 모두 `git diff origin/main` 의 제목 줄 변경 0 · 질문 수(9 · 10 · 9 · 10 · 9 · 8 · 9)와 정답 수가 고치기 전과 같음 · `1-question.md` 의 diff 없음 · 파일 목록 같음.

### 이 영역을 마치며 — 뒤의 대조가 알아야 할 것

- 이 묶음에서도 고친 것은 **판이 박히지 않은 주소**(`openlineage.io/docs` — 1.53.0 → 1.56.0)와 **따옴표로 옮긴 명세 문장**(Iceberg Appendix F 의 "informative error")에서 나왔다. Iceberg `docs/latest`(1.12.0) · ODPS `latest`(v1.1.0) · Hudi 문서(1.2.1)는 글이 쓰인 때와 인용 문장이 같다.
- 17번의 Unity · Equifax 후속 자료(SEC 공시 넷 · 실적 발표 준비 원고 · CFPB 동의 명령)는 이 환경에서 열지 못했다. 대조 워커가 열 수 있으면 그 두 줄을 먼저 본다. 12번의 GDPR 조문도 이번에 원문을 다시 받지 않았다.
- 16번은 색인이라 leaf 글의 수가 바뀌면 같이 바뀌어야 한다. 이 묶음과 앞 두 묶음이 leaf 에서 고친 것 가운데 16번이 옮겨 쓴 수 · 문구는 없다(고친 곳은 출처의 판 · 가리킴말 · 정답에만 있던 답이다).
