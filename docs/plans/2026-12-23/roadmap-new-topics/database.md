# 로드맵의 새 주제 — database 기록

새 주제를 쓸 때마다 절 하나를 덧붙인다. 기존 글은 고치지 않았고, 넣으면 좋은 링크는 "넣을 링크"에만 적었다.

## 58-in-memory-key-value-stores — 인메모리 키-값 저장소 (2026-12-23)

### 범위

Redis의 실행 모델이다. 한 스레드 이벤트 루프와 명령의 원자성(명령 하나 · `MULTI`/`WATCH` · 스크립트), 자료형과 크기에 따른 인코딩, 영속(RDB 스냅숏 · AOF · `appendfsync`), fork와 쓰기 시 복사의 비용, 만료와 축출, 비동기 복제 · Sentinel · 클러스터 슬롯. 기준 판은 Redis Open Source 8.12.2(2026-12-08 릴리스 — `gh api` 로 최신 릴리스임을 확인)다.

파일: `1-question.md`(질문 10) · `2-summary.md`(381줄) · `3-answer.md` · `4-study.md`(절 11 · 통합 Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 9.8절의 30 앞에 줄을 더하고 생성기로 `cs/database/README.md` 를 다시 만들었다(줄의 요지 끝에 "읽는 자리: 30 앞").

### 이미 있어 뺀 것과 가리킨 글

| 뺀 것 | 가리킨 글 |
|---|---|
| epoll · 이벤트 루프의 정의 | `os/26-io-multiplexing-epoll` · `os/27-event-based-concurrency`(27 의 장애 절이 "KEYS 가 루프를 점유"를 한 줄로 다룬다 — 여기서는 실험으로 보였다) |
| 통신 형식(RESP) | `systems/resp-protocol` |
| WAL 규칙 · group commit · fsync 의 보장 | `database/19` · `os/24` — AOF 와의 차이만 적었다 |
| 쓰기 시 복사의 정의 · THP 가 fork 뒤 복사를 키우는 문제 | `os/05` · `os/10`(Redis `BGSAVE` 장애가 이미 있다) |
| 비동기 복제의 유실 창 · `WAIT` · `min-replicas-to-write` 실험 | `distributed/06`(Redis 7.4 로 한 실험이 있다) — 여기는 복제 ID · 전체 재동기화와 "영속을 끈 마스터" 만 |
| 슬롯 계산식의 풀이 · 해시 태그 규칙 · 핫 키 | `database/49` · `database/31` — 여기는 `MOVED` · `CROSSSLOT` 과 원자성의 범위만 |
| LRU 의 구조 · LFU 의 Morris 카운터 | `data-structure/10` · `database/31` |
| 캐시 패턴 · 무효화 · 스탬피드 | `database/30` · `ops-patterns/09` |
| 분산 락 · 클라이언트 측 캐싱 | `ops-patterns/11` · `distributed/32` · `database/49` |
| 과반 · 리더 선출의 원리 | `distributed/09` · `distributed/10` — Sentinel 은 quorum 과 과반의 구분 한 문단만 |

Pub/Sub · 스트림의 소비자 그룹 · 모듈(JSON · 검색 · 벡터) · ACL · TLS 는 범위 밖이라 쓰지 않았다.

### 연 출처

문서는 저장소 `redis/docs` 의 `main` 에서 원문 마크다운을 받았고(2026-12-23), 소스와 설정 파일은 `redis/redis` 태그 `8.12.2` 의 소스 묶음에서 읽었다.

| 출처 | 본 것 |
|---|---|
| `operate/oss_and_stack/management/optimization/latency.md` | "mostly single threaded" · 느린 명령과 `KEYS` · fork 의 페이지 테이블 계산(24GB → 48MB) · THP |
| `develop/using-commands/transactions.md` | `MULTI` 의 두 보장 · `EXEC` 뒤 실패에도 나머지 실행 · 롤백 없음의 까닭 · 2.6.5 의 큐 단계 오류 · `WATCH` |
| `develop/programmability/eval-intro.md` | 스크립트의 원자적 실행 · 실행 중 서버 활동이 막힘 |
| `operate/oss_and_stack/management/persistence.md` | RDB · AOF 의 장단점 · `appendfsync` 셋 · 7.0 의 여러 파일 AOF 와 다시 쓰기 · "PostgreSQL 에 견줄" 권고 |
| `develop/reference/eviction/index.md` | `maxmemory` 기본값 · 정책 열 가지(LRM 8.6 · 8.12 의 축출 보호) · 근사 LRU 와 `maxmemory-samples` · 버퍼는 한도 계산에서 빠짐 · 적중률 식 |
| `commands/expire.md` · `keys.md` · `scan.md` · `wait.md` · `waitaof.md` | 수동 · 능동 만료와 복제본의 `DEL` 대기 · `KEYS` 의 O(N) 과 경고 · `SCAN` 의 보장 · 두 명령의 "강한 일관성이 아니다" |
| `operate/oss_and_stack/management/replication.md` | 비동기 · 복제 ID 와 오프셋 · `PSYNC` · 전체 재동기화 · 영속을 끈 마스터의 위험 |
| `operate/oss_and_stack/management/sentinel.md` | quorum 은 장애 판정에만 · 승격은 과반 |
| `operate/oss_and_stack/reference/cluster-spec.md` | 16384 슬롯 · CRC16 · `MOVED` · 여러 키 명령의 조건 · "Write safety" · `NODE_TIMEOUT` · `SELECT` 불가 |
| `develop/data-types/_index.md` · `sorted-sets.md` · `operate/…/memory-optimization.md` | 자료형 목록 · 정렬 셋의 설명(스킵 리스트 + 해시 테이블) · listpack 기준 설정의 이름 |
| `redis.conf`(8.12.2) | `save` · `appendonly` · `appendfsync` · `aof-use-rdb-preamble` · `maxmemory-policy` · `maxmemory-samples` · `active-expire-effort` · `io-threads` · `hz` · `disable-thp` · `busy-reply-threshold` · `cluster-node-timeout` · listpack 기준값 · LAZY FREEING |
| `src/ae.c` · `src/expire.c` · `src/t_zset.c` · `src/object.c` · `00-RELEASENOTES`(8.12.2) | `aeMain` 의 루프 · 능동 만료의 상수 · 큰 정렬 셋이 B+ 트리라는 주석과 인코딩 이름 `btree` · 8.12 의 변경 |

받아 두었지만 글에 쓰지 않은 것: `scaling.md` · `pipelining.md` · `keyspace.md` · `programmability/_index.md` · `latency-monitor.md` · `src/evict.c`.

### 돌린 실험

Redis 8.12.2 를 소스에서 빌드해(gcc 13.3 · Linux 7.0 x86_64 · 24코어) 저장소 밖 임시 자리에서 루프백으로만 돌렸다. 그때 PC 의 부하가 높아 시간 값은 크기의 감으로만 읽는다.

1. 키 300만 개에서 `KEYS *` 동안 다른 연결의 `PING`(3회: 927 · 965 · 888ms, `SLOWLOG` 938,263µs) · `SCAN COUNT 1000` 300회(가장 느린 호출 15ms).
2. 8프로세스 × 300회 카운터 — `GET`+`SET` 503 · 506 · 502, `INCR` 2400 세 번. `MULTI` 안의 `WRONGTYPE` 뒤 나머지 반영. `WATCH` 뒤 다른 연결의 변경 → `EXEC` null.
3. `OBJECT ENCODING` — 문자열 · 정렬 셋(3 / 200) · 해시(2 / 600) · 셋.
4. 쓰기 500건 뒤 `kill -9` — 기본 설정 0개, `appendonly yes` 500개. AOF 디렉터리의 세 파일과 증분 파일의 첫머리.
5. 키 200만 개 × 200바이트에서 `BGSAVE` — 쓰기 없음 `rdb_last_cow_size` 1,568,768, 저장 중 100만 개 덮어씀 206,532,608.
6. 만료 시각이 같은 키 20만 개 — 다 지워지는 데 약 1.4초.
7. `maxmemory 20mb` — `noeviction` 은 1000건 가운데 591건 거절, `allkeys-lru` 는 13,765개 축출하고 모두 받음.
8. 마스터 1 + 복제본 1 — 복제본 쓰기 거절, 영속을 끈 마스터를 다시 띄우자 복제본이 전체 재동기화로 비워짐.
9. 마스터 3개 클러스터 — `MOVED` · `CROSSSLOT` · 해시 태그 · `SELECT` 거절.

글의 출력 블록 가운데 실험 3 · 5 · 6 · 7 · 9 는 원출력에서 줄을 골라 한 줄씩 다시 늘어놓은 것이다(라벨에 그렇게 적었다). 값은 원출력 그대로다.

돌리지 못한 것: 전원 장애에서 `appendfsync` 값마다의 유실(프로세스만 죽였다) · Sentinel 과 클러스터의 장애 조치와 그때의 쓰기 유실 · `io-threads` 를 켠 처리량 · `appendfsync always` 의 지연. 글에는 문서의 설명만 적고 실험 목록에 "돌리지 않은 것"으로 밝혔다.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제 · 근거"에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/database/30-caching-with-databases/2-summary.md` | "관련 주제·근거"의 선행 | `[58-in-memory-key-value-stores](../58-in-memory-key-value-stores/2-summary.md) — 캐시 서버의 실행 모델(영속 · 축출 · 복제)` |
| `cs/database/49-multi-level-caching/2-summary.md` | "관련 주제·근거"의 선행 | 같은 링크 — 클러스터 슬롯과 `MOVED` |
| `cs/database/31-cache-key-versioning-and-serialization/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — `maxmemory-policy` 와 `noeviction` |
| `cs/database/19-wal-and-logging/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — 추가 전용 로그의 다른 꼴(AOF) |
| `cs/os/26-io-multiplexing-epoll/2-summary.md` · `cs/os/27-event-based-concurrency/2-summary.md` | "관련 주제·근거"의 후속 | `[database/58-in-memory-key-value-stores](../../database/58-in-memory-key-value-stores/2-summary.md) — 이벤트 루프 하나로 도는 저장소` |
| `cs/distributed/06-replication-strategies/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 복제 ID · 전체 재동기화 |
| `cs/systems/resp-protocol/2-summary.md` | "관련 주제·근거" | 같은 링크 — 이 프로토콜을 쓰는 서버의 실행 모델 |

### 확인하지 못한 것

- `io-threads` 를 켰을 때 명령 실행이 메인 스레드에 남는다는 것은 `redis.conf` 의 설명(I/O 스레드는 소켓 읽기 · 해석 · 쓰기를 맡는다)에서 읽은 것이다. 소스(`src/iothread.c` 류)로 확인하지는 않아 글에는 "설정 파일의 설명에 명령 실행을 맡는다는 말은 없다"로만 적었다.
- `appendfsync everysec` 에서 "프로세스만 죽으면 쓰기 하나"는 설정 파일의 문장이고, 까닭(write 로 커널에 넘어간 데이터는 남는다)은 일반 원리로 덧붙였다. 실험은 500건이 모두 남는 것까지만 보였다.
- 8.12 의 B+ 트리 인코딩이 정렬 셋의 명령 복잡도 표기를 바꾸는지는 보지 않았다(문서의 O(log N) 표기는 그대로다).
- `redis/docs` 의 `main` 은 판마다 고정된 문서가 아니다. 문서의 문장이 8.12.2 의 동작과 어긋나는 곳(정렬 셋의 구조)은 소스 쪽을 따랐다.
- 다른 판 · 다른 제품(Valkey · Memcached)과의 차이는 다루지 않았다.
- 영역 목록의 등급을 `필수`로 적었다(분석의 등급 S 를 옮긴 것 — 커리큘럼의 등급 기준으로 다시 볼 만하다). `curriculum.md` 끝의 영역별 주제 수 표(데이터베이스 57)는 고치지 않았다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 95개(수치 · 기본값 · 판 번호 · 날짜 · 인용 · 명령의 동작 · 실험 출력)를 출처를 새로 받아 대조했다(redis.io 문서 14쪽 · `redis/redis` 태그 `8.12.2` 의 `redis.conf` · `src/ae.c` · `src/expire.c` · `src/t_zset.c` · `00-RELEASENOTES` · `gh api` 의 릴리스 목록). 실험은 같은 판의 빌드로 아홉 가지를 모두 다시 돌렸고 값이 크기에서 맞았다(`KEYS *` 동안 `PING` 818 ~ 907ms · `GET`+`SET` 499 · `INCR` 2400 · `kill -9` 뒤 0 / 500 · 저장 중 덮어쓴 복사분 약 201MB · 만료 20만 개 약 1.5초 · `noeviction` 591건 거절 · 복제본 `Flushing old data` · `CROSSSLOT`, 클러스터에서 `MULTI` 와 스크립트도 슬롯이 다르면 `CROSSSLOT`). 고친 것은 둘이다 — "해결하는 문제"의 첫 문장이 읽기도 WAL 을 거친다고 적은 것을 "쓰기라면 WAL까지"로, 적용 3의 적중률 문장이 문서에 없는 "한도가 작거나"를 덧붙인 것을 문서의 말(정책이 지우지 말아야 할 키를 자주 지움)로 바꿨다. 남은 약한 곳: "한 스레드인데 빠른 까닭"에서 문서는 막히지 않는 시스템 호출을 주된 까닭으로 들지만 글은 두 까닭을 나란히 적는다 · `maxmemory-samples` 의 설명은 3.0 부터의 후보 풀을 빼고 줄였다 · 클러스터에서 `MULTI` · 스크립트가 같은 슬롯을 요구한다는 문장은 명세가 아니라 실험으로 뒷받침된다.

## 59-conceptual-modeling-and-er-to-schema — 개념 모델링과 ER에서 스키마로 (2026-12-31)

### 범위

테이블을 만들기 전의 단계다. 설계의 세 단계(개념 · 논리 · 물리), ER 모델의 낱말(개체 · 속성 · 관계 · 차수 · 역할), 대응 카디널리티(최대)와 참여(최소), 까마귀발 표기를 읽는 법, 관계를 테이블로 옮기는 규칙(관계 집합의 키가 자리를 정한다 — 1:n 은 "여럿" 쪽의 외래 키, n:m 은 연결 테이블, 1:1 은 유일 제약이 붙은 외래 키), 선언으로 지켜지는 최소와 지켜지지 않는 최소, 서로를 가리키는 두 테이블과 미룬 검사, 약한 개체와 식별 관계, 삼항 관계, 있는 스키마에서 관계를 거꾸로 읽기.

파일: `1-question.md`(질문 10 — 자료는 질문마다 몸 안에) · `2-summary.md`(444줄) · `3-answer.md` · `4-study.md`(절 12 · 통합 Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 9.1절의 표에 번호 차례로(36 뒤) 줄을 더하고 생성기로 `cs/database/README.md` 를 다시 만들었다(요지 끝에 "읽는 자리: 02 뒤, 03 앞"). 등급 칸은 01 ~ 03 과 같은 `필수` 로 적었다(제안의 등급은 A).

정리 글의 본문은 2026-12-24 에 쓰다가 끊긴 것을 이어받았다. 2026-12-31 에 사실 문장을 받아 둔 원문과 하나씩 다시 대조하고, 실험 스크립트 둘을 다시 돌려 출력이 글자까지 같은 것을 확인한 뒤 날짜를 2026-12-31 로 맞췄다. 질문 · 정답 · 단계 학습 · `metadata.md` 는 2026-12-31 에 새로 썼다.

### 이미 있어 뺀 것과 가리킨 글

`cs/` · `languages/` · `playground/` · `history/` 에서 ER · 개체 · 카디널리티 · 약한 개체 · 연결 테이블 · 까마귀발을 찾았다. 개념 모델과 ER 을 다룬 글은 없었다(`playground/cse/15-database` 는 낱말 표에 "ER" 과 "개념 스키마" 한 줄씩뿐이다).

| 뺀 것 | 가리킨 글 |
|---|---|
| 릴레이션 · 튜플 · "릴레이션의 카디널리티" 의 정의 | `database/01` — 낱말이 다른 뜻임을 한 줄로만 |
| 후보 키 · 외래 키 · `UNIQUE` · `NOT NULL` · `CHECK` 의 정의와 검사 방식, MySQL InnoDB 가 검사를 미루지 못함, PostgreSQL · MySQL 의 진단 명령 | `database/02` |
| `ON DELETE` 동작과 `DEFERRABLE` 의 문법, `NO ACTION` 과 `RESTRICT` 의 차이 | `languages/sql/syntax/44` — 여기는 "부품이면 `CASCADE`" 의 기준과 서로를 가리키는 두 테이블의 실험만 |
| 함수 종속 · 정규형 · 무손실 분해의 조건 · 쉼표 목록 열(1NF 위반) | `database/03` — 삼항 관계의 실험은 "쪼개면 없는 행이 생긴다" 까지만 보이고 조건은 03 으로 넘겼다 |
| 대리 키와 자연 키를 고르는 기준 | `database/28` |
| 상속 매핑 3종의 비교, JPA 의 연관 매핑 | `database/51` — 교재의 두 방법만 두 줄로 |
| 조인 팬아웃과 합계가 부푸는 원리 | `database/04` · `languages/sql/syntax/25` — 여기는 연결 테이블의 중복 쌍이 그 원인이 되는 한 경우만 |
| 문서 모델에서의 다대다 | `database/36` |
| 관계의 꼴을 바꾸는 이관의 차례 | `database/26` |
| ORM 의 관계 선언(`relationship` · `secondary`) | `playground/python/python-libraries/06-sqlalchemy-relationships` — 가리키지 않았다(라이브러리의 쓰임이라 층이 다르다) |

UML 클래스 그림 · IDEF1X · 확장 ER 의 집합(aggregation) · 스타 스키마 같은 분석용 모델링은 범위 밖이라 쓰지 않았다.

### 연 출처

2026-12-24 에 받았고, 2026-12-31 에 PostgreSQL 두 쪽 · SQLite · Mermaid 문서를 다시 받아 글이 같은 것을(태그를 뗀 글 기준), 교재 슬라이드와 CS2023 PDF 는 크기가 같은 것을 확인했다. PostgreSQL 의 `current` 가 19 임도 확인했다.

| 출처 | 본 것 |
|---|---|
| Peter Pin-Shan Chen, "The Entity-Relationship Model — Toward a Unified View of Data"(ACM TODS 1권 1호, 1976) — MIT 슬론 작업 논문(CISR No. 30, 1977)으로 다시 찍은 판의 스캔과 그 OCR 글 <https://archive.org/details/entityrelationshx00chen> | 2.1절 네 층 · 2.2절 개체와 관계의 정의와 결혼의 각주 · 2.3.2절과 그림 9 의 weak entity relation · 3.1절 (1) 세 개체 집합 위의 관계 (4) 1:n · m:n · 1:1 (5) 존재 의존 · 3.2절 설계의 네 걸음. OCR 글은 글자가 많이 깨져 있어 인용한 두 문장은 스캔 그림과 맞춰 읽었다 |
| Silberschatz · Korth · Sudarshan 『Database System Concepts』 7판 6장 슬라이드 <https://www.db-book.com/slides-dir/PDF-dir/ch6.pdf> | Design Phases · Design Alternatives · Design Approaches · Relationship Sets · Roles · Degree · Complex Attributes · Mapping Cardinality Constraints · Total and Partial Participation · `l..h` 표기 · Choice of Primary key for Binary Relationship · Weak Entity Sets · Redundant Attributes · Representing Entity Sets / Relationship Sets · Redundancy of Schemas · Representing Specialization via Schemas · Entities vs. Attributes / Relationship sets · Binary Vs. Non-Binary · Converting Non-Binary Relationships to Binary Form |
| ACM · IEEE-CS · AAAI 『CS2023』 Data Management 지식 영역 <https://csed.acm.org/wp-content/uploads/2023/09/DM-Version-Gamma.pdf> | DM-Modeling 의 "Conceptual models" · DM-Relational 의 "Mapping conceptual schema to a relational schema" 와 학습 성과 "1:1, 1:n, and n:m" — 범위를 잡는 데만 썼다 |
| PostgreSQL 19 문서 5.5 Constraints(5.5.5 Foreign Keys) <https://www.postgresql.org/docs/19/ddl-constraints.html> | 다대다의 `order_items` 예와 `PRIMARY KEY (product_no, order_id)` · `CASCADE` 와 `RESTRICT` / `NO ACTION` 을 고르는 기준 · 참조 열을 `NOT NULL` 로 선언하라는 문장 |
| PostgreSQL 19 문서 CREATE TABLE <https://www.postgresql.org/docs/19/sql-createtable.html> | `DEFERRABLE` 을 받는 제약의 종류 · `INITIALLY DEFERRED` |
| SQLite "Foreign Key Support" <https://www.sqlite.org/foreignkeys.html> | 2절(기본으로 꺼짐 · 연결마다 켠다) · 4.2절(미룬 외래 키는 커밋할 때 확인) |
| Mermaid 문서 "Entity Relationship Diagrams"(저장소 `mermaid-js/mermaid` 의 `develop` 가지) <https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/syntax/entityRelationshipDiagram.md> | 까마귀발 표기의 글자와 뜻의 표 · 식별(`--`)과 비식별(`..`) · "entity type 을 그냥 entity 라 부른다" |

받아 두었지만 글에 쓰지 않은 것: PostgreSQL 19 의 SET CONSTRAINTS 쪽.

### 돌린 실험

SQLite 3.45.1 · Python 3.12.3 의 `sqlite3` 모듈 · 메모리 DB · 연결마다 `PRAGMA foreign_keys = ON`. 2026-12-24 에 돌린 것을 2026-12-31 에 다시 돌려 출력이 같았다.

1. 다대다 — 학생 테이블의 과목 열(두 번째 과목 거절) · 복합 기본 키의 연결 테이블(같은 쌍 · 없는 학생 거절, 학점 합 6 · 3) · 대리 키만 둔 연결 테이블(같은 쌍이 두 번, 학점 합 9, 뒤늦은 유일 인덱스 실패 → 중복을 지운 뒤 성공하고 합 6).
2. 1:1 — 외래 키만(두 행) · 외래 키 + `UNIQUE` · 공유 기본 키(둘 다 거절) · 프로필 없는 회원은 셋 다 못 막음.
3. 참여 — NULL 을 받는 외래 키 · `NOT NULL` 외래 키 · 사원 없는 부서가 남음.
4. 약한 개체 — 복합 기본 키 · 없는 주문의 줄 거절 · `ON DELETE CASCADE`.
5. 서로를 가리키는 두 `NOT NULL` 외래 키 — 즉시 검사(둘 다 실패) · 미룬 검사(성공, 짝 없는 팀은 커밋에서 실패).
6. 삼항 관계를 이항 테이블 셋으로 나눠 다시 조인 — 3행이 4행.
7. 도서관 DDL 전체 · 같은 실물의 두 번째 대출 · 진단 조회 셋 · 외래 키를 끈 연결.
8. 질문 9 · 10 의 스키마(정리 글에는 싣지 않았다) — 제안된 기본 키의 `loan` 이 같은 회원 · 같은 실물의 두 번째 행을 유일 위반으로 거절하는 것, 질문 10 의 DDL 이 만들어지고 저자 없는 도서가 `LEFT JOIN` 조회에 잡히는 것.

글의 출력 블록은 원출력에서 줄을 골라 실었다(실험 목록에 그렇게 적었다).

돌리지 못한 것: PostgreSQL · MySQL 에서의 같은 실험(Docker 를 쓰지 않았다 — 제품 문서의 설명만 적었다) · Mermaid 블록의 그리기(문법은 문서의 표와 예를 따랐다).

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제·근거" 에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/database/02-keys-and-constraints/2-summary.md` | "관련 주제·근거" 의 후속 | `[59-conceptual-modeling-and-er-to-schema](../59-conceptual-modeling-and-er-to-schema/2-summary.md) — 관계의 수(1:1 · 1:n · n:m)를 어떤 키와 제약으로 옮기나` |
| `cs/database/03-normalization/2-summary.md` | "관련 주제·근거" 의 선행 | 같은 링크 — 정규화로 검사할 테이블이 어디서 나오나(개념 모델 → 테이블) |
| `cs/database/51-object-relational-structural-mapping/2-summary.md` | "관련 주제·근거" 의 선행 | 같은 링크 — 1:n 은 외래 키, n:m 은 연결 테이블이 되는 까닭 |
| `cs/database/28-key-strategy-surrogate-natural-public-id/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 연결 테이블 · 약한 개체에 대리 키를 줄 때 따로 걸 유일 제약 |
| `cs/database/36-data-models-document-graph/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 다대다를 관계 모델로 옮기는 규칙 |
| `languages/sql/syntax/44-foreign-key-referential-actions/2-summary.md` | 관련 글을 적는 자리 | `[database/59](../../../../cs/database/59-conceptual-modeling-and-er-to-schema/2-summary.md) — 약한 개체에는 CASCADE, 서로를 가리키는 두 테이블에는 미룬 검사` |

학습 경로에서는 02 뒤 · 03 앞에 놓는다(경로 설정은 이 작업 밖).

### 확인하지 못한 것

- Chen 논문은 ACM 판이 아니라 MIT 작업 논문으로 다시 찍은 판의 스캔으로 읽었다. 절 번호와 인용 문장은 그 판의 것이다(작업 논문 판의 쪽 머리에 "ACM Transactions on Database Systems, Vol. 1, No. 1, March 1976" 이 찍혀 있다).
- Silberschatz 는 교재 본문이 아니라 저자가 공개한 슬라이드를 읽었다. 근거 표기는 슬라이드의 제목이다.
- 까마귀발 표기의 `최소..최대` 칸은 Mermaid 문서의 뜻 풀이("Zero or one" 등)를 이 글이 숫자로 옮긴 것이다. Silberschatz 의 `l..h` 는 선이 붙은 개체가 관계에 몇 번 끼는가를 적는 표기라 까마귀발과는 수를 적는 끝이 반대다 — 정리 글 3절에 그 차이를 한 줄로 적었다(슬라이드의 그림은 글로 뽑히지 않아 슬라이드의 글과 예문으로만 확인했다).
- PostgreSQL · MySQL 에서의 동작은 돌려 보지 않았다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 90개(정의 · 인용 · 절 번호 · 옮기는 규칙 · 제품의 동작 · 실험 출력)를 출처를 새로 받아 대조했다(Chen 논문의 스캔 OCR 글 · Silberschatz 7판 6장 슬라이드 · CS2023 PDF · PostgreSQL 19 의 두 쪽 · SQLite 외래 키 문서 · Mermaid 문서). 실험 스크립트 셋은 다시 돌려 출력이 글자까지 같았고, 글에 실린 출력 블록의 줄이 모두 원출력에 있으며, 도서관 DDL 과 질문 7 · 10 의 SQL 은 글에서 직접 뽑아 돌려도 같았다. `l..h` 표기의 수가 개체 쪽에 붙는 것은 슬라이드의 그림으로도 확인했다.

고친 것은 일곱이다.

- "외래 키가 가리키는 쪽의 최소 1은 선언으로 적히지 않는다"는 단정에 반례가 있었다. 부모가 자식 하나를 `NOT NULL` 외래 키로 되가리키게 하고 검사를 미루면 지켜진다(SQLite 에서 돌려 확인 — 부서만 넣은 커밋과 하나뿐인 사원의 삭제가 모두 실패). 5절 · 핵심 문장 · 장애 4 · 질문 4 · 정답 3 과 4 · 단계 학습 Q4 를 그에 맞게 고쳤다.
- 서로를 꼭 가리키는 꼴의 "첫 행을 넣을 수 없다"를 문장마다 검사하며 한 행씩 넣는 경우로 좁혔다.
- 거꾸로 읽는 규칙 "외래 키가 기본 키의 일부이면 약한 개체"에 다중값 속성을 더했다(같은 글의 `book_tag` 가 반례였다).
- Mermaid 의 선: 서로 없이도 존재하는 관계에 식별 관계의 `--` 를 쓴 두 곳(적용 3 의 도서와 저자, 질문 8 의 부서와 사원)을 `..` 로 바꾸고, Mermaid 의 식별 기준이 6절보다 넓다고 적었다.
- PostgreSQL 문서의 "could be appropriate" · "more appropriate" 를 "맞다"로 옮긴 것을 문서의 세기로 낮췄다(정답 6 도).
- 같은 문서의 상품 삭제 예 "could be considered problematic" 도 "문제가 될 수 있다"로 낮췄다.
- 장애 1 의 `OR` 까지 인덱스를 타지 못한다는 문장을 앞이 `%` 인 `LIKE` 로 좁혔다.

남은 약한 곳: 교재는 본문이 아니라 슬라이드로 대조했다 · PostgreSQL · MySQL 에서 돌려 본 것은 없다 · Mermaid 블록은 그려 보지 않았다 · 거꾸로 읽는 규칙은 흔한 꼴의 규칙이라 다른 제약이 함께 걸린 스키마에서는 어긋날 수 있다.
