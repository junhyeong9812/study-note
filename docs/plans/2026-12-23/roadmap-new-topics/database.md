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

## 61-database-roles-privileges-and-encryption — DB의 역할 · 권한 · 암호화 (2026-12-31)

### 범위

DB 계정이 무엇까지 할 수 있는가다. 접속이 지나는 문의 차례(`pg_hba.conf` → 인증 → `CONNECT` → 스키마 `USAGE` → 객체 권한), 역할(로그인 · 그룹 · 소속의 상속과 `SET ROLE` · 속성), 소유자의 타고난 힘과 `GRANT`로 주는 권한의 구분, `PUBLIC`의 기본 권한, 시퀀스 · 열 권한, 기본 권한(`ALTER DEFAULT PRIVILEGES`), 정의자 권한 함수, `pg_hba.conf`의 처음 맞는 줄과 SCRAM, 접속 암호화(`sslmode` 여섯 값), 저장 암호화의 세 층(디스크 · 열 · 앱), DB 감사(문장 로그와 pgAudit). 기준 판은 PostgreSQL 19.0(2026-11-19 릴리스 — `versions.json` 으로 현재 판임을 확인)이다.

파일: `1-question.md`(질문 10 — 자료는 질문마다 몸 안에) · `2-summary.md`(456줄) · `3-answer.md` · `4-study.md`(절 12 · 통합 Q5 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 의 database 표에서 43 의 줄 앞에 줄을 더하고 생성기로 `cs/database/README.md` 를 다시 만들었다(요지 끝에 "읽는 자리: 43 앞"). 등급 칸은 43 과 같은 `권장` 으로 적었다(제안의 등급은 A).

### 이미 있어 뺀 것과 가리킨 글

`cs/` · `languages/` · `playground/` 에서 `GRANT` · `REVOKE` · `CREATE ROLE` · `DEFAULT PRIVILEGES` · `pg_hba` · `sslmode` · `pgaudit` · 저장 암호화 · `SECURITY DEFINER` · `BYPASSRLS` · `scram` 을 찾았다. 역할과 `GRANT` 를 설명하는 글은 없었다(`database/43` 과 `reliability/18` 이 `GRANT` 한 줄씩을 쓰기만 한다. `languages/sql/syntax/48` 은 뷰의 `SECURITY DEFINER` 를 낱말로만 쓴다).

| 뺀 것 | 가리킨 글 |
|---|---|
| 최소 권한 · fail-safe 기본값의 원칙 | `security/01` — 여기는 DB 의 문법으로 옮기는 데까지 |
| 행 수준 보안의 정책 · `FORCE` · `BYPASSRLS` · 뷰의 `security_invoker` | `database/43` · `systems/postgres-rls` — 여기는 "소유자는 정책을 받지 않는다"를 실험 한 번과 장애 하나로만 |
| 접근 제어 모델(ACL · RBAC)의 정의 | `security/15` |
| 솔트와 반복으로 키를 늘리는 원리 · HMAC | `security/08` · `security/05` — SCRAM 은 저장 꼴과 "비밀번호를 싣지 않는다"만 |
| TLS 핸드셰이크 · 인증서 사슬 · 발급과 교체 | `network/29` · `network/32` — 여기는 `sslmode` 값마다 무엇을 확인하는가만 |
| 봉투 암호화 · 키의 교체 · 시크릿 관리 | `security/09` |
| 어느 열이 암호화 · 가림의 대상인가 | `security/27` |
| 업무 감사 기록의 설계 · 로그에 남기면 안 되는 것 · 변조 탐지 | `reliability/18` · `security/26` — 여기는 DB 계정의 행동을 남기는 데까지 |
| WAL · 백업의 구조 | `database/19` · `database/20` — 평문이 거기에도 남는다는 실험만 |
| 이관을 돌리는 차례 | `database/26` |

클라이언트 인증서 인증 · GSSAPI · LDAP · 미리 만든 역할(`pg_read_all_data` 등)의 낱낱 · `CREATEROLE` 의 16판 변화 · 보안 레이블 · 서버가 데이터 파일을 스스로 암호화하는 기능(제품마다 다르다)은 범위 밖이라 쓰지 않았다. MySQL 등 다른 제품의 역할 · 암호화는 문서를 열지 못해(아래) 쓰지 않았다.

### 연 출처

모두 2026-12-31 에 `curl` 로 원문을 받았다(GitHub 는 `gh api`).

| 출처 | 본 것 |
|---|---|
| PostgreSQL 19 문서 21장 Database Roles(21.1 ~ 21.5) <https://www.postgresql.org/docs/19/user-manag.html> | 역할은 클러스터 전체 · `CREATE USER` 와 `LOGIN` · 슈퍼유저 · 속성 · 소속의 `INHERIT` 와 `SET` · 속성은 상속되지 않음 · 역할 없애기의 차례 · 미리 만든 역할 |
| 5.9 Privileges <https://www.postgresql.org/docs/19/ddl-priv.html> | 소유자의 타고난 권리 · 권한의 종류 · `PUBLIC` 의 기본 권한 · 표 5.1 · 5.2 · `aclitem` 의 꼴 · `(none)` |
| 5.10 Row Security Policies · 5.11 Schemas | 소유자와 `BYPASSRLS` 문장 · 5.11.4 · 5.11.6(`public` 스키마의 `CREATE`) |
| GRANT · REVOKE · ALTER DEFAULT PRIVILEGES · CREATE ROLE · ALTER ROLE · SET ROLE · CREATE FUNCTION · REASSIGN OWNED · DROP OWNED | GRANT 의 Notes(열 권한 · 시퀀스) · 기본 권한이 현재 역할의 것만 적용됨 · 스키마 단위 설정은 더해지기만 함 · `SECURITY DEFINER` 와 `search_path` |
| 20.1 The pg_hba.conf File · 20.4 Trust · 20.5 Password Authentication · `pg_authid` | 처음 맞는 줄 · 줄의 종류 · `+` · `trust` · SCRAM 과 md5 · 저장 꼴 |
| 18.8 Encryption Options · 18.9 Secure TCP/IP Connections with SSL · libpq 32.19 SSL Support · libpq 연결 매개변수 | 암호화의 층 여섯 · `ssl = on` 은 클라이언트의 선택 · 표 32.1 · `sslmode` 여섯 값의 뜻 · 기본값 `prefer` |
| 19.3 Connections and Authentication · 19.8 Error Reporting and Logging · F.26 pgcrypto | `password_encryption` · `scram_iterations` 기본값 · `log_statement` · `log_connections` 의 값 · F.26.8.3 Security Limitations |
| 릴리스 노트 15.0 · 16.0 · 17.0 · 19.0 | `public` 스키마의 `CREATE` · MD5 인증 성공 때의 경고(16 · 17 은 받았지만 글에 쓰지 않았다) |
| pgAudit README(저장소 `pgaudit/pgaudit` 의 `main`) | Why pgAudit 의 `DO` 예 · Settings · `pgaudit.log` 의 종류 · Object Audit Logging · Format · Caveats |
| RFC 5802 · RFC 7677 <https://www.rfc-editor.org/rfc/rfc5802> | 1절의 성질 · 2.2절의 `Hi()` · 3절의 `SaltedPassword` · `StoredKey` |
| PGDG apt 저장소의 `Packages` 목록 | 실험에 쓴 꾸러미의 판과 SHA-256 |

열지 못한 것: MySQL 8.4 참조 매뉴얼(역할 · InnoDB 저장 암호화 · 암호화 연결 등 여섯 쪽 — `curl` 에 403). 요약 도구로 돌려 받지 않고 MySQL 의 내용을 글에서 뺐다.

### 돌린 실험

PostgreSQL 19.0(PGDG 꾸러미 `19.0-2.pgdg24.04+1` 을 내려받아 풀기만 하고 사용자 권한으로 띄운 임시 클러스터 · Docker 와 sudo 없이) · pgAudit 19.0 · pgcrypto 1.4 · OpenSSL 3.0.13 · Ubuntu 24.04 x86_64. 유닉스 소켓과 루프백으로만 접속했다. 2026-12-31.

1. 권한 없는 역할이 스키마 → 테이블 → 시퀀스의 차례로 막히는 것 · identity 열은 시퀀스 권한 없이 들어감 · 앱 역할의 `TRUNCATE` · `DROP` · `ALTER` · `CREATE`(`shop` · `public`) 거절 · 임시 테이블은 됨.
2. 기본 권한 — 설정 전에 만든 테이블 · 설정 뒤 · 슈퍼유저가 만든 테이블 · `\ddp` · `\dp`.
3. 소유자가 자기에게 `REVOKE ALL` → `SELECT` 거절 · `(none)` · 다시 `GRANT` · `DROP`.
4. 그룹 역할 — 상속하는 구성원과 `INHERIT FALSE` 구성원 · `SET ROLE` · 열 권한(`WHERE` 에 쓴 열의 거절) · 테이블 권한 뒤 열 단위 `REVOKE` 가 듣지 않음.
5. 정의자 권한 함수 — 테이블 권한 없는 역할의 호출 · `PUBLIC` 에게서 `EXECUTE` 를 거둔 뒤의 거절.
6. `REVOKE CONNECT … FROM PUBLIC` 뒤의 접속 거절 · 카탈로그 조회 다섯 · 권한이 남은 역할의 `DROP ROLE` 과 `DROP OWNED`.
7. 행 수준 보안이 걸린 테이블 — 소유자 4행 · 앱 역할 0행 · 설정 뒤 1행.
8. 저장된 비밀번호의 머리 글자 · 틀린 비밀번호 · 비밀번호 없는 역할(클라이언트의 에러 글은 같고 서버 로그의 `DETAIL` 이 다름).
9. `pg_hba.conf` — `reject` 줄의 차례 둘 · `hostssl` 만 둔 뒤의 `sslmode` 다섯 경우(`disable` · `prefer` · `require` · `verify-full` 의 이름 불일치와 일치 · 다른 CA 의 `verify-ca`) · `+shop_read` 의 구성원 · 다른 데이터베이스.
10. TCP 중계기(Python 3.12)에 적힌 바이트 — `sslmode=disable` 과 `require` 에서 낱말이 든 줄 수.
11. 평문 열과 `pgp_sym_encrypt` 열의 값을 데이터 파일 · WAL · `pg_dump` · 서버 로그(`log_statement = 'mod'`)에서 찾기 · 틀린 키의 복호화.
12. `log_connections` · `log_statement = 'ddl'` · pgAudit 의 세션 감사(`role, ddl`)와 객체 감사 · 앱 역할의 `SET pgaudit.log` 거절.

글의 출력 블록은 원출력에서 줄을 골라 실었고, 줄 끝의 `--` 주석(그 줄을 실행한 역할)은 글에서 붙인 것이다. 9 · 10 의 클라이언트 쪽 출력은 화면에서 옮겼다(서버 쪽 줄은 서버 로그에 남아 있다). 에러 글에 든 임시 자리의 경로는 싣지 않았다.

돌리지 못한 것: 디스크 · 파일시스템 암호화(관리자 권한이 필요하다) · 클라이언트 인증서 인증 · 다른 호스트 사이의 실제 중간자(루프백의 중계기로 "보이는 바이트"만 확인했다) · 14판 이하에서 올린 데이터베이스의 `public` 스키마 · MySQL 등 다른 제품.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제·근거" 에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/database/43-row-level-security/2-summary.md` | "관련 주제·근거" 의 선행 | `[61-database-roles-privileges-and-encryption](../61-database-roles-privileges-and-encryption/2-summary.md) — 역할 · 소유자 · GRANT: "소유자가 아닌 런타임 롤"을 만드는 법` |
| `cs/database/02-keys-and-constraints/2-summary.md` | "관련 주제·근거" 의 후속 | 같은 링크 — 만든 테이블에 누가 무엇을 할 수 있나 |
| `cs/database/26-schema-migration/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 이관을 돌리는 역할과 기본 권한 |
| `cs/database/20-backup-and-pitr/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 덤프와 WAL 에 평문이 남는다(저장 암호화의 층) |
| `cs/security/01-security-principles/2-summary.md` | "관련 주제·근거" 의 후속 | `[database/61](../../database/61-database-roles-privileges-and-encryption/2-summary.md) — 최소 권한을 DB 계정으로: 소유자 · 앱 · 읽기 전용` |
| `cs/security/15-access-control-models/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — DB 의 ACL 과 역할 소속 |
| `cs/reliability/18-logs-traces-audit-roles/2-summary.md` | "관련 주제·근거" 의 연결 | `[database/61](../../database/61-database-roles-privileges-and-encryption/2-summary.md) — DB 계정의 행동을 남기는 문장 로그와 pgAudit` |

학습 경로에서는 43 앞에 놓는다(경로 설정은 이 작업 밖).

### 확인하지 못한 것

- 다른 제품(MySQL 등)의 역할 · 암호화 · 감사는 문서를 열지 못해 쓰지 않았다. 글은 PostgreSQL 19 한정이라고 들머리에 적었다.
- 정답 4 의 "권한 없는 열로 거를 수 있으면 조건을 바꿔 가며 값을 알아낼 수 있다"는 문서의 문장이 아니라 이 글의 풀이다(문서는 `WHERE` 에서 열을 읽으려면 `SELECT` 가 필요하다고만 적는다).
- 정리 글의 표 "줄 수 있는 권한"은 문서의 표 5.1 · 5.2 에서 여섯 종류만 옮겼다.
- SCRAM 의 저장값만으로 클라이언트인 척할 수 없다는 것은 RFC 5802 1절의 문장이고 실험하지 않았다.
- `pg_stat_ssl` 의 `ssl = f` 는 루프백의 평문 연결에서만 확인했다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 110개를 출처를 새로 받아 대조했다(PostgreSQL 19 문서 스물두 쪽과 DROP TABLE · `role_table_grants` 두 쪽 · 15.0 과 19.0 릴리스 노트 · `versions.json` · pgAudit README · RFC 5802). 실험은 PostgreSQL 19.0 의 새 임시 클러스터에서 스크립트 여섯과 `pg_hba.conf` · `sslmode` · 중계기를 모두 다시 돌렸다. 글에 실린 에러 글 · 행 수 · 줄 수가 같았고, 중계기에 적힌 바이트 수만 조금 달랐다(1051 → 1061, 3166 → 3168). 적용 1 의 SQL 도 그대로 돌아갔다.

고친 것은 열둘이다.

- `sslmode=require` 는 "인증서를 확인하지 않는다"고 단정했으나, 루트 CA 파일이 있으면 `verify-ca` 처럼 확인한다(libpq 32.19.1 · 다른 CA 를 주면 실패하는 것을 확인). 7절 · 장애 3 · 질문 7 · 단계 학습 Q7 에 조건을 넣었다.
- "SCRAM 이라 비밀번호가 선에 실리지 않는다"는 서버가 SCRAM 을 요구할 때의 말이다. 가짜 서버를 띄워 `require` 로 붙였더니 비밀번호와 문장이 그대로 넘어갔다. 6 · 7절과 정답 7 에 `require_auth` 와 함께 더했다.
- 소유자의 힘이 소유 역할의 구성원과(5.9) 테이블이면 스키마의 소유자에게도(DROP TABLE) 닿는 것이 빠져 있었다. 둘 다 돌려 확인했다.
- `log_statement` 를 꺼도 에러로 끝난 문장은 기본으로 평문과 키까지 적힌다. 8절 · 장애 4 · 정답 9 에 더하고 단계 학습 Q9 의 바꾼 질문에 "에러 없이 끝났다"는 조건을 넣었다.
- pgAudit 이 "닿은 객체의 이름을 줄마다 적는다"는 README 보다 넓었다. 세션 감사의 `SELECT` · DML 줄은 기본으로 이름이 비어 있다. 객체 감사가 `TRUNCATE` 를 다루지 않는 것도 적었다.
- 감사 설정은 "슈퍼유저만" 바꿀 수 있다는 것에 반례가 있었다. `GRANT SET ON PARAMETER` 를 받은 역할도 바꿨다.
- 적용 1 의 기본 권한이 읽기 전용 그룹에 새 테이블의 모든 열을 열어, 글이 든 문제(분석 계정이 전화번호를 읽는다)를 다시 만든다. 열로 다시 주는 줄을 더했다.
- 앱에서 암호화한 열은 "걸러 내지 못한다"를 "원래 값의 뜻대로"로 좁혔다.
- `PUBLIC` 이 스키마에 권한이 없다는 문장에 `public` 스키마의 `USAGE` 를 예외로 적었다(5.11.4).
- 소유자가 아닌 역할의 권한은 "소유자가 GRANT 한 것만"이 아니라 `GRANT` 로 받은 것이다(grant option).
- `role_table_grants` 는 지금 역할이 주거나 받은 것만 보이고, `has_table_privilege` 는 상속하는 소속만 센다. 진단 조회의 주석을 고쳤다.
- `pg_hba.conf` 를 고친 뒤의 다시 읽기에 Windows 의 예외를 적었다.

남은 약한 곳: PostgreSQL 19 한정이고 다른 제품은 다루지 않는다 · 디스크 암호화와 14판 이하에서 올린 데이터베이스는 문서로만 확인했다 · 같은 값이 같은 암호문이 되는 암호화 방식(같음 비교는 된다)은 다루지 않는다 · 정리 글이 456줄로 길다.

## 60-stored-procedures-and-triggers — 저장 프로시저와 트리거 (2026-12-31)

### 범위

로직을 DB 안에 둘 때 얻는 것과 치르는 것이다. 로직을 둘 수 있는 자리(앱 · 저장 루틴 · 트리거 · 선언 제약)의 맞바꿈, 함수와 프로시저의 차이(`CALL` · 출력 매개변수 · 트랜잭션 제어), 왕복 수와 지연, 프로시저 안의 `COMMIT`이 되는 조건과 예외 블록, 트리거의 시점(`BEFORE` · `AFTER`)과 수준(행 · 문장) · 반환값 · 이름 차례, 문장과 같은 트랜잭션 · 실행하는 역할, `WHEN` · `UPDATE OF` · 전이 테이블과 비용, 트리거가 실행되지 않는 길(`TRUNCATE` · `session_replication_role` · `DISABLE TRIGGER`), 연쇄 트리거, 루틴의 몸 안의 의존이 추적되지 않는 것과 늦게 드러나는 오류, 자리를 고르는 차례, 진단 조회. 기준 판은 PostgreSQL 19.0(`versions.json` 으로 현재 판임을 확인)이다.

제안의 범위는 "뷰 · 구체화 뷰 · 저장 프로시저 · 트리거"였고 종합에서 저장 프로시저와 트리거로 좁혀졌다. 그 좁힌 범위대로 썼다.

파일: `1-question.md`(질문 10 — 자료는 질문마다 몸 안에) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 11 · 통합 Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 9.1절의 표에서 59 의 줄 뒤에 줄을 더하고 생성기로 `cs/database/README.md` 를 다시 만들었다(요지 끝에 "읽는 자리: 05 뒤"). 등급 칸은 05 와 같은 `권장` 으로 적었다(제안의 등급은 B).

### 이미 있어 뺀 것과 가리킨 글

`cs/` · `languages/` · `playground/` · `history/` 에서 `CREATE TRIGGER` · `CREATE PROCEDURE` · `plpgsql` · 저장 프로시저 · 트리거 함수를 찾았다. 트리거와 프로시저가 무엇인지 설명하는 글은 없었다. 쓰기만 하는 글이 넷 있다(`database/50` 의 이력 트리거 · `domain-modeling/24` 의 제약 트리거 · `reliability/18` 의 덧붙이기만 되는 테이블 · `reliability/48` 의 Busy Database 한 줄). `languages/sql/syntax/README.md` 는 저장 프로시저 · 트리거 · 커서를 목록에서 뺐다고 적는다.

| 뺀 것 | 가리킨 글 |
|---|---|
| 뷰 · 구체화 뷰 · 새로 고침 | `languages/sql/syntax/48` — 관련 주제에 "범위 밖"으로 한 줄 |
| 선언 제약(`CHECK` · 외래 키 · `UNIQUE`)의 정의와 검사 방식 | `database/02` — 여기는 "트리거보다 먼저 볼 자리"로만 |
| 미룬 제약 트리거(`CREATE CONSTRAINT TRIGGER … DEFERRABLE`)의 쓰임과 `search_path` 를 빠뜨린 사고 | `domain-modeling/24` — 여기는 "미뤘으면 커밋 직전"만 |
| 이력 행을 만드는 트리거의 설계 | `database/50` |
| 정의자 권한 함수에서 챙길 것(`EXECUTE` 거두기 · `search_path`) · 소유자와 앱 역할 | `database/61` — 여기는 트리거 함수가 누구의 권한으로 실행되는가의 실험만 |
| 왕복을 줄이는 일반적인 방법(배치 · 파이프라인) | `reliability/40` |
| Busy Database 안티패턴의 자리와 다른 안티패턴 | `reliability/48` — 여기는 원문의 두 대목만 |
| 잠금 방식 · 교착 탐지 · 잠금 대기의 상한 | `database/15` · `database/22` — 여기는 트리거가 만든 숨은 잠금의 실험만 |
| 커밋 뒤에 바깥으로 보내는 구조(outbox) | `distributed/16` |
| 논리 복제 · 복제의 구조 | `database/32` — 여기는 구독자에서 트리거가 실행되지 않는다는 것만 |
| 큰 작업을 나누는 법 · 파일 적재 | `database/34` · `database/35` |
| 준비된 문장과 캐시된 계획의 함정 | `database/12` |
| 데이터를 고치는 CTE | `languages/sql/syntax/54` |

커서 · 동적 SQL(`EXECUTE`)과 SQL 주입 · 이벤트 트리거 · 뷰의 `INSTEAD OF` 트리거 · 규칙(rule) · PL/pgSQL 의 문법 전반 · `MERGE` 와 `ON CONFLICT` 에서의 트리거 차례 · 파티션 테이블의 트리거 · 다른 절차 언어(PL/Python 등)는 범위 밖이라 쓰지 않았다. MySQL 등 다른 제품의 저장 프로그램은 문서를 열지 못해(아래) 쓰지 않았다.

### 연 출처

모두 2026-12-31 에 `curl` 로 원문을 받았다.

| 출처 | 본 것 |
|---|---|
| PostgreSQL 19 문서 37.1 Overview of Trigger Behavior <https://www.postgresql.org/docs/19/trigger-definition.html> · 37.2 Visibility of Data Changes | 행 · 문장 수준 · 0행 문장 · 시점 · 같은 트랜잭션 · 실행하는 역할 · 반환값 · 이름 차례 · `WHEN` · `BEFORE` 와 `AFTER` 의 쓰임 · 연쇄 · 전이 테이블 |
| CREATE TRIGGER <https://www.postgresql.org/docs/19/sql-createtrigger.html> | 기본 수준 · 제약 트리거 · `REFERENCING` 의 조건 · Notes(권한 · `UPDATE OF`) · Compatibility(이름 차례) |
| 41.10 Trigger Functions · `pg_trigger` 카탈로그 | `NEW` · `OLD` · `TG_*` · 전이 테이블의 예 · `tgenabled` 의 네 값 |
| 36.4 User-Defined Procedures · CREATE PROCEDURE · CALL | 함수와의 차이 · `SECURITY DEFINER` 와 `SET` 절의 제한 · 트랜잭션 블록 안의 `CALL` |
| 41.1 Overview(41.1.1) · 41.8 Transaction Management · 41.6.8 Trapping Errors · 41.11.2 Plan Caching | 줄어드는 것 셋 · 중간 커밋의 조건 · 예외 블록과 서브트랜잭션 · SQL 이 처음 실행될 때 분석됨 |
| 5.5.1 Check Constraints · 5.16 Dependency Tracking | 다른 행을 보는 `CHECK` 와 트리거 · 몸이 문자열인 루틴의 의존 |
| 19.11.1(`session_replication_role`) · ALTER TABLE(`DISABLE/ENABLE [REPLICA \| ALWAYS] TRIGGER`) · 29.10 Architecture · TRUNCATE · COPY | 복제 적용에서 트리거가 실행되지 않는 까닭 · `TRUNCATE` 와 `COPY` 의 트리거 |
| 14.1.2 EXPLAIN ANALYZE · 9.28 System Information Functions · 19.9(`track_functions`) · 27.2.27 `pg_stat_user_functions` | 트리거 시간의 표시 · `pg_trigger_depth` · `current_user` 와 `session_user` · 함수 통계 |
| Microsoft Learn "Busy Database antipattern"(갱신 2026-05-07) <https://learn.microsoft.com/en-us/azure/architecture/antipatterns/busy-database/> | Problem description · Considerations |

받아 두었지만 글에 쓰지 않은 것: PostgreSQL 19 의 이벤트 트리거 · 함수의 휘발성 · SPI 트랜잭션 · NOTIFY · PL/pgSQL 포팅 · 규칙과 트리거의 비교 · SET CONSTRAINTS · 명시적 잠금 쪽, pgbench 문서.

열지 못한 것: MySQL 8.4 참조 매뉴얼의 트리거 쪽(`curl` 에 403) · MariaDB 문서(다른 주소로 넘겨져 받지 않았다). 요약 도구로 돌려 받지 않고 다른 제품의 내용을 글에서 뺐다. SQL 표준(SQL/PSM)의 본문도 열지 않았다 — 표준과의 차이는 PostgreSQL 문서의 Compatibility 절이 적은 것만 옮겼다.

### 돌린 실험

PostgreSQL 19.0(PGDG 꾸러미 `19.0-2.pgdg24.04+1` 을 풀기만 하고 사용자 권한으로 띄운 임시 클러스터 · Docker 와 sudo 없이) · pgbench 19.0 · Python 3.12 · Ubuntu 24.04 x86_64. 유닉스 소켓과 루프백으로만 접속했다. 2026-12-31.

1. 왕복 — 이체를 문장 여섯과 `CALL` 하나로(pgbench 클라이언트 1 · 8초 · 3회씩): 기본 · `synchronous_commit = off` · 바이트를 늦게 넘기는 TCP 중계기.
2. 프로시저 — 3행마다 `COMMIT` 하다 8번 행에서 예외 · 트랜잭션 블록 안의 `CALL` · 함수 · `SECURITY DEFINER` · `SET` 절 프로시저의 `COMMIT` · 예외 블록이 되돌리는 범위.
3. 트리거의 차례 — 네 종류의 실행 차례 · 0행 문장 · 이름 차례(220 과 210) · `BEFORE` 의 `RETURN NULL` · `RETURN` 없음 · `RETURN NEW` · `AFTER` 의 `RETURN NULL`.
4. 같은 트랜잭션 — 롤백 뒤의 감사 줄 · 문장의 제약 위반 · 트리거의 제약 위반 · `UPDATE OF` 와 `WHEN` · `WHEN` 없는 `UPDATE OF` 에 `SET price = price`.
5. 권한 — 감사 테이블 권한이 없는 역할 · `SECURITY DEFINER` 로 바꾼 뒤 · 그 안의 `current_user` 와 `session_user`(실제 로그인으로) · `TRIGGER` 권한 없는 역할의 `CREATE TRIGGER`.
6. 비용 — 20만 행 `UPDATE` 를 트리거 없이 · 행 수준 · 문장 수준과 전이 테이블로 3회씩 · `EXPLAIN ANALYZE` 의 트리거 줄 · `pg_stat_user_functions`.
7. 실행되지 않는 길 — `COPY` · `TRUNCATE` · `session_replication_role = replica` · `DISABLE TRIGGER` · 앱 역할의 거절.
8. 연쇄 — 자신을 다시 부르는 트리거의 `stack depth limit exceeded` · `pg_trigger_depth()` 조건.
9. 숨은 잠금 — 집계 트리거가 붙은 두 세션의 잠금 대기(`lock_timeout`) · 다른 글은 바로 들어감 · 트리거를 끈 경우 · 반대 차례의 두 트랜잭션의 교착 · 끈 동안 틀려진 집계 값.
10. 늦게 드러나는 오류 — 없는 테이블을 쓰는 함수의 생성과 호출 · 열 이름 바꾸기 · 트리거가 쓰는 테이블 지우기 · 트리거가 쓰는 함수의 `DROP`.
11. 진단 조회 셋과 `\d`, 단계 학습의 바꾼 질문 다섯(`mark_done(5)` · null 을 돌려주는 `BEFORE UPDATE` · `WHEN` 이 거짓일 때 실패하는 함수 · 프로시저가 쓰는 열의 `DROP COLUMN` · 함수 안에서 부른 프로시저의 `COMMIT`).

글의 출력 블록은 원출력에서 줄을 골라 실었고 `--` 뒤의 풀이(줄 수 · 실행한 역할)는 글에서 붙였다. 시간은 3회의 범위다. 중계기는 0.5 ms 를 쉬게 했지만 실제로 더해진 왕복 지연은 약 2.6 ms 였다(두 방법 각각의 늘어난 시간을 왕복 수로 나눠 계산 — 글에는 이 계산값을 적었다).

돌리지 못한 것: 다른 기기 사이의 실제 네트워크 지연 · MySQL 등 다른 제품.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제·근거" 에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/database/05-window-functions-and-cte/2-summary.md` | "관련 주제·근거" 의 후속 | `[60-stored-procedures-and-triggers](../60-stored-procedures-and-triggers/2-summary.md) — 문장 하나로 안 되는 절차를 DB 안에 둘 때의 값과 비용` |
| `cs/database/02-keys-and-constraints/2-summary.md` | "관련 주제·근거" 의 후속 | 같은 링크 — 제약으로 못 적는 규칙을 트리거로 지킬 때 |
| `cs/database/50-temporal-and-bitemporal-tables/2-summary.md` | "관련 주제·근거" 의 선행 | 같은 링크 — 트리거의 시점 · 반환값 · 실행되지 않는 길 |
| `cs/database/61-database-roles-privileges-and-encryption/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 트리거 함수는 누구의 권한으로 실행되나 |
| `cs/database/26-schema-migration/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 루틴의 몸 안의 의존은 추적되지 않는다 |
| `cs/database/34-large-backfill-and-batch-dml/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 행 트리거가 붙은 테이블의 대량 작업 |
| `cs/domain-modeling/24-double-entry-ledger/2-summary.md` | "관련 주제·근거" 의 선행 | `[database/60](../../database/60-stored-procedures-and-triggers/2-summary.md) — 트리거가 문장과 같은 트랜잭션에서 실행된다는 것` |
| `cs/reliability/48-performance-and-stability-antipatterns-in-code/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — Busy Database: 로직을 DB 에 둘 때의 값과 비용 |
| `cs/reliability/40-batching-and-round-trips/2-summary.md` | "관련 주제·근거" 의 연결 | 같은 링크 — 여러 문장을 호출 하나로(왕복 수와 지연의 실험) |
| `languages/sql/syntax/README.md` | 저장 프로시저 · 트리거를 뺐다고 적은 줄 | `cs/database/60-stored-procedures-and-triggers` 를 가리키는 한마디 |

학습 경로에서는 05 뒤에 놓는다(경로 설정은 이 작업 밖).

### 확인하지 못한 것

- 다른 제품(MySQL 등)의 저장 프로그램과 트리거는 문서를 열지 못해 쓰지 않았다. 글은 PostgreSQL 19 한정이라고 들머리에 적었다.
- 왕복 실험의 수치는 이 기기 한 대의 것이다. 커밋 flush 약 2.8 ms 와 왕복 약 0.02 ms 는 측정값의 차에서 계산했다. 중계기는 실제 네트워크가 아니다.
- "드라이버나 프레임워크가 트랜잭션을 자동으로 여는 설정이면 중간 커밋이 실패한다"는 `CALL` 문서의 조건에서 이끈 풀이다. 드라이버로 돌려 보지 않았다.
- 적용 1 의 "고르는 차례" 다섯은 문서의 문장이 아니라 이 글의 정리다(근거는 5.5.1 · 41.1.1 · 37.1 · Busy Database 글).
- `AFTER` 트리거의 사건이 "큐"에 쌓인다는 표현은 문서의 "queued" · "saved until end of statement" 를 옮긴 것이고 소스의 자료구조를 확인한 것은 아니다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 120개를 출처를 새로 받아 대조했다(PostgreSQL 19 문서 스물다섯 쪽 · 19.0 릴리스 노트 · Azure "Busy Database"). 실험은 PostgreSQL 19.0 의 새 임시 클러스터에서 스크립트를 모두 다시 돌렸고, 에러 글 · 행 수 · 호출 수가 같았다. 왕복의 수치도 비슷한 범위로 다시 나왔다.

고친 것은 열셋이다.

- 20만 행 `UPDATE` 의 세 경우는 한 테이블에 이어서 재어 테이블이 불어난 영향이 섞여 있었다. 잴 때마다 테이블을 새로 만들어 다시 쟀다(0.55 · 1.10 ~ 1.15 · 0.78 ~ 0.80초). "어느 쪽이든 두 배쯤"은 틀려서 행 수준 두 배쯤, 문장 수준 1.4배쯤으로 고쳤다(6절 · 장애 3 · 정답 6).
- "왕복 하나가 약 0.02 ms"에는 문장마다의 파싱과 계획이 섞여 있었다. 준비된 문장으로 재면 차이가 절반쯤으로 준다. "다른 것은 왕복의 수뿐"(정답 1 · 단계 학습 Q1)도 고쳤다.
- 선언 제약은 "못 건너뛴다"에 반례가 있었다. `session_replication_role = replica` 이면 외래 키 검사도 꺼진다(19.11.1 · 돌려 확인). 1절의 표와 7절에 적었다.
- "원장 줄이 없다가 생길 수 없다"를 "트리거가 실행되는 한"으로 좁혔다(5절 · 정답 4).
- `UPDATE OF 열` 은 `BEFORE` 트리거가 바꾼 열을 보지 못한다(CREATE TRIGGER 의 Notes). 글의 감사 트리거가 가격 변화를 놓치는 것을 돌려 확인하고 6절 · 적용 2 에 더했다.
- 구독자의 적용 프로세스는 `ENABLE ALWAYS` 여도 행 트리거만 실행한다(29.10). 임시 클러스터 둘 사이의 실제 논리 복제로 확인했다(7절 · 장애 4 · 단계 학습 Q8).
- 트리거를 끄는 길이 "소유자와 슈퍼유저에게만" 열려 있다는 것에 반례가 있었다. 그 설정의 `SET` 권한을 받은 역할도 바꾼다(19.11.1). `TRUNCATE` 권한도 함께 적었다(7절 · 정답 8).
- 다른 행을 세어 막는 트리거는 동시에 쓰는 트랜잭션을 보지 못한다. 두 세션으로 확인하고 적용 1 과 단계 학습 Q10 의 바꾼 질문에 넣었다.
- 예로 든 `transfer` 는 없는 계좌에서 보내도 받는 쪽의 잔액을 늘린다. 검사를 줄인 예임을 밝혔다.
- `WHEN (pg_trigger_depth() = 0)` 은 재귀만 막지 않고 다른 트리거가 일으킨 변화도 건너뛴다(8절).
- 몸 안의 의존을 추적하지 않는다는 말에 예외(SQL 언어의 `BEGIN ATOMIC` 꼴 · 5.16)를 더하고 핵심 문장을 PL/pgSQL 로 좁혔다.
- 사건의 큐가 "행 수만큼 메모리를 쓴다"는 근거가 없어 문서의 말(14.4.4)로 바꿨다.
- 실제 논리 복제를 돌리지 않았다는 줄을 지웠다.

남은 약한 곳: PostgreSQL 19 한정이고 다른 제품은 다루지 않는다 · 왕복의 수치는 기기 한 대와 중계기의 것이다 · 드라이버로 트랜잭션을 자동으로 연 채 `CALL` 한 경우는 돌려 보지 않았다 · 적용 1 의 고르는 차례는 문서의 문장이 아니라 이 글의 정리다.

## 62-cloud-native-database-architecture — 클라우드 네이티브 DB의 구조 (2026-12-31)

### 범위

저장과 컴퓨트를 나눈 DB의 안쪽이다. 인스턴스의 수명과 데이터의 수명을 떼는 까닭, 나누면 네트워크가 병목이 되어 페이지 대신 로그 레코드만 보내는 것, "로그가 곧 DB"(저장 계층이 로그로 페이지를 만들고 어느 LSN 때의 페이지든 내준다), 여섯 벌 · 쓰기 4 · 읽기 3 쿼럼과 AZ+1 · 10GB 세그먼트, 굳은 지점(VDL)으로 하는 커밋 · 쿼럼 없는 읽기 · redo 재적용 없는 복구, 볼륨을 함께 보는 읽기 복제본, copy-on-write 가지와 내역의 보존 기간, 서버리스(0까지 줄이기 · 깨어나는 시간 · 식은 버퍼 캐시 · 사라지는 세션 상태 · 멈춤을 막는 연결). 구조의 설명은 Aurora의 2017년 논문과 AWS · Neon의 문서를 따랐다.

파일: `1-question.md`(질문 10 — 자료는 질문마다 몸 안에) · `2-summary.md`(443줄) · `3-answer.md` · `4-study.md`(절 11 · 통합 Q7 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 9.7절의 55 바로 아래에 줄을 더하고 생성기로 `cs/database/README.md` 를 다시 만들었다(요지 끝에 "읽는 자리: 55 뒤"). 등급 칸은 55 와 같은 `심화` 로 적었다(제안의 등급은 B).

### 이미 있어 뺀 것과 가리킨 글

`cs/` · `languages/` · `playground/` · `history/` 에서 Aurora · Neon · disaggregat · 서버리스 · shared-disk · 컴퓨트를 찾았다. `cs/` 에서 구조를 다룬 글은 없었고(`database/55` 의 shared-disk 그림 한 장과 한 줄), `history/database/05-특화-현대-DB` 가 제품의 차례와 요지를 몇 문단으로 적고 있다. 그 글은 "무엇이 언제 나왔나"이고 이 글은 "안에서 어떻게 도나"라 겹침이 얕다고 보고 썼다.

| 뺀 것 | 가리킨 글 |
|---|---|
| WAL 규칙 · 찢어진 페이지의 정의 · `full_page_writes` 와 doublewrite 의 설명 · 체크포인트 | `database/19` — 여기는 그 쓰기의 크기를 재는 실험만 |
| LSN 의 정의 · ARIES 의 redo / undo · 체크포인트 간격과 복구 시간 | `database/42` |
| 리더-팔로워 복제 · 복제 지연 · read-your-writes 의 구현 | `database/32` — 여기는 "볼륨을 함께 보는 복제본" 과의 차이만 |
| shared-nothing 과 shared-disk 의 분류 · 분산 트랜잭션 · NewSQL | `database/55` |
| 쿼럼의 두 규칙의 풀이 · sloppy quorum · 읽기 복구 | `distributed/09` — 여기는 6벌 · 4 · 3 이라는 수의 까닭만 |
| Paxos 의 동작 | `distributed/28` — safekeeper 가 Paxos 를 쓴다는 한 줄만 |
| 버퍼 풀의 교체 정책 · 고친 페이지를 쓰는 때 | `database/07` |
| 콜드 스타트의 구간 · 예열 · 오토스케일의 제어 루프 | `reliability/42` · `reliability/41` |
| 재시도와 백오프 · 타임아웃 사슬 | `reliability/06` · `reliability/07` |
| 커넥션 풀의 설정 | `database/21` |
| copy-on-write 의 정의 · 구조 공유 | `os/05` · `data-structure/26` |
| 연속 아카이브와 PITR | `database/20` — 가리키기만 했다 |
| 제품이 나온 차례(Aurora 2014 · Snowflake · BigQuery · Neon · PlanetScale) | `history/database/05-특화-현대-DB` — 링크 없이 경로만 적었다 |

분석용 클라우드 DB(Snowflake · BigQuery)의 구조 · 레이크하우스 · Aurora 의 여러 리전 구성과 쓰기 노드 여럿인 제품(Aurora DSQL 류) · Socrates · PolarDB · AlloyDB 는 범위 밖이라 쓰지 않았다. 기준으로 제안된 DDIA 2판 1장은 열지 못해 쓰지 않았다.

### 연 출처

모두 2026-12-31 에 받았다.

| 출처 | 본 것 |
|---|---|
| A. Verbitski 외, "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases"(SIGMOD 2017) — 스탠퍼드 CS245 읽기 자료의 PDF 를 받아 `pdftotext` 로 읽었다. 서지는 <https://www.amazon.science/publications/amazon-aurora-design-considerations-for-high-throughput-cloud-native-relational-databases> | 초록 · 1절(병목이 네트워크로 · 넘긴 것과 남긴 것 · "lower quarter") · 2.1절(쿼럼의 두 규칙 · AZ 의 정의 · 2/3 이 모자란 까닭 · AZ+1 · 6벌 4/6 3/6) · 2.2절(10GB 세그먼트 · Protection Group · 10초 · 64TB) · 3.1절(그림 2 의 쓰기와 차례) · 3.2절(로그 레코드만 · 표 1 · "the log is the database" · 체크포인트와의 차이 · 시작할 때 할 일 없음) · 3.3절(그림 4 의 여덟 단계 · 백그라운드와 앞쪽 부하의 반대 상관) · 4.1절(VCL · VDL · CPL · 2PC 를 쓰지 않는 까닭) · 4.2.1 ~ 4.2.4절(LAL 1,000만 · 커밋 · 읽기와 read-point · PGMRPL · 복제본 15개 · 20ms) · 4.3절(복구 · 10초 · undo 는 문을 연 뒤) |
| 같은 저자들, "Amazon Aurora: On Avoiding Distributed Consensus for I/Os, Commits, and Membership Changes"(SIGMOD 2018) — 위스콘신 CS839 읽기 자료의 PDF | 초록과 1절의 첫 문단만. 글에는 "초록과 1절만 봤다" 고 적었다 |
| AWS Aurora 사용자 안내서 — Amazon Aurora storage · Amazon Aurora reliability · Replication with Amazon Aurora · How Aurora serverless works · 자동 일시 정지(`aurora-serverless-v2-auto-pause`) · Cloning a volume | 세 AZ 의 클러스터 볼륨과 인스턴스와 무관한 데이터 · 복제본 15개와 "much less than 100 milliseconds" 와 승격 중의 실패 · ACU(약 2GiB) 와 0–384 의 표 · 최소 용량의 권고 · 고른 부하에는 미리 정한 용량 · 자동 일시 정지의 기본 300초와 최대 86,400초 · 깨어나는 시간 15초와 24시간 뒤 30초 이상 · 멈춤을 막는 조건(사용자 연결 · RDS Proxy · 논리 복제 · binlog 복제) · 내부 작업의 취소와 스스로 깨어나지 않음 · 작은 용량에서 시작 · 연결 재시도의 권고 · copy-on-write clone |
| Neon 문서(저장소 `neondatabase/website` 의 `content/docs/introduction/` 원문 마크다운, `gh api`) — architecture-overview · scale-to-zero · compute-lifecycle · autoscaling · autoscaling-architecture · branching | 컴퓨트 · safekeeper(Paxos 쿼럼) · pageserver(LSN 을 준 페이지 요청) · 객체 저장소 · 쓰기와 읽기의 경로 · 5분과 몇백 밀리초 · 16 CU 이하 · 7일 넘게 쉰 경우 · 식은 버퍼 · 세션 상태 · CU 와 자동 조절의 폭 8 CU · VM 의 자원 조절과 옮기기 · 가지의 정의와 시퀀스의 복사 · history window(무료 6시간 · 유료 기본 1일) |
| 저장소 `neondatabase/neon` 의 `docs/pageserver-storage.md` · `docs/glossary.md` · `docs/walservice.md` · `docs/pageserver-walredo.md`(`main`, `gh api`) | 레이어 파일(이미지 · 델타) · 고치지 않는 파일 · L0 과 L1 · safekeeper 의 과반 · GetPage@LSN 이라는 이름 |
| PostgreSQL 19 문서 19.5(`full_page_writes`) · 28.1 Reliability · EXPLAIN(`WAL` 선택지) · F.31 pg_prewarm | 페이지 전체를 넣는 때와 까닭 · 끄면 생기는 위험 · `fpi` 의 뜻 · `pg_prewarm` 의 쓰임. `current` 가 19 임도 확인했다 |

받아 두었지만 글에 쓰지 않은 것: AWS 의 Backups · FaultTolerance · Overview 쪽, Neon 의 read-replicas · high-availability · serverless 쪽과 저장소의 README · `pageserver-services.md`.

Neon 의 문서는 2026-12 에 제품을 "Lakebase Postgres" 라고도 부른다(구조 글의 제목이 "The lakebase architecture"). 글에서는 서비스 이름 Neon 으로만 적었다. AWS 의 문서는 "Aurora Serverless v2" 가 아니라 "Aurora serverless" 로 적고 있어 그 표기를 따랐다(URL 에는 `serverless-v2` 가 남아 있다).

### 돌린 실험

PostgreSQL 19.0(PGDG 꾸러미 `19.0-2.pgdg24.04+1` 을 풀기만 하고 사용자 권한으로 띄운 임시 클러스터 · Docker 와 sudo 없이 · `shared_buffers = 256MB` · `autovacuum = off`) · Python 3.12.3 · JDK 21.0.5 · Ubuntu 24.04 x86_64 · Linux 7.0 · 24코어. 유닉스 소켓으로만 접속했다. 2026-12-31.

1. 20만 행(힙 8,696페이지 · fillfactor 70)의 테이블에서 서로 다른 페이지의 2,000행을 고치는 `UPDATE` 한 문장의 WAL — `full_page_writes = on` · 체크포인트 직후 `records=2000 fpi=2001 bytes=11912245 fpi bytes=11766240`, 이어진 체크포인트가 쓴 페이지 2,002(`pg_stat_checkpointer.buffers_written` 의 차), `off` · 새로 만든 같은 테이블 · 체크포인트 직후 `records=2000 bytes=158000`.
2. 무작위 키 5,000개를 기본 키 인덱스로 찾는 조회(중첩 루프로 고정) — 켜 둔 채 세 번 `hit=20032` · 10.1 ~ 15.3ms, 다시 띄운 직후 세 번 모두 `hit=15666 read=4366` · I/O 21.83 ~ 21.87ms · 31.9 ~ 32.1ms, 그다음 실행 `hit=20032` · 8.9 ~ 15.6ms, 다시 띄운 뒤 `pg_prewarm` 두 번(8,696 + 551블록) 뒤 `hit=20000 read=32` · 12.0ms.
3. 직접 쓴 저장 노드의 모형(Python 40줄쯤) — 레코드 10개, 어느 LSN 때의 페이지, LSN 8까지 접은 뒤의 적용 수(10 → 2)와 앞 시점의 거절, 가지.
4. 직접 쓴 쿼럼 계산(Python) — 3벌 2/2 와 6벌 4/3 에서 노드 k개 고장의 모든 조합과 AZ 단위의 고장 둘.
5. 연결 재시도 코드(Java) — 가짜 `DataSource` 로 "세 번 실패 뒤 연결"(3.0초)과 "한도 5초 안에 못 붙어 포기"(2.9초). 실제 드라이버(pgjdbc 42.7.3 · Connector/J 9.4.0)와 HikariCP 7.0.2 가 닫힌 포트 · 답이 없는 포트 · 틀린 비밀번호에 던지는 예외의 클래스와 SQLSTATE.

실험 1 은 처음에 같은 테이블에서 문장을 되풀이했다가, 뒤의 실행에 가지치기 레코드가 섞여 수가 흐려져(같은 문장이 `records=3999`) 경우마다 테이블을 새로 만드는 꼴로 바꿨다. 글에 실은 것은 바꾼 뒤의 값이다. 실험 2 도 처음의 계획(병렬 순차 스캔 + 해시 조인)이 캐시에 남지 않는 읽기 방식을 써서, 인덱스로 찾는 계획으로 고정해 다시 돌렸다.

돌리지 못한 것: Aurora 와 Neon 그 자체(계정이 필요하다) — 두 서비스의 수치는 모두 논문과 문서의 값이고 글의 표와 문장에 그렇게 적었다. 네트워크 건너의 저장소에서 캐시 미스 한 번의 시간(글의 0.5ms 는 "(예시)" 로 적은 계산용 값이다) · 여러 대에 걸친 쿼럼 쓰기와 복구 · 실제 자동 일시 정지와 깨어나기 · 가지 만들기.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제 · 근거"에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/database/55-distributed-databases/2-summary.md` | "동작·원리" 1절의 shared-disk 설명 아래나 "관련 주제·근거"의 연결 | `[62-cloud-native-database-architecture](../62-cloud-native-database-architecture/2-summary.md) — 계산과 저장을 나눈 구조의 안쪽(로그를 저장소로 · 서버리스)` |
| `cs/database/19-wal-and-logging/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — 로그만 저장소로 보내는 구조, `full_page_writes` 의 크기를 잰 실험 |
| `cs/database/32-replication-leader-follower/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — 볼륨을 함께 보는 복제본 |
| `cs/database/42-recovery-aries-checkpoints/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — redo 적용을 저장 계층이 늘 하는 구조 |
| `cs/database/21-connection-pooling/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 유휴 연결이 서버리스 DB 의 정지를 막는다 |
| `cs/distributed/09-quorums/2-summary.md` | "관련 주제·근거"의 연결 | `[database/62-cloud-native-database-architecture](../../database/62-cloud-native-database-architecture/2-summary.md) — 6벌 · 쓰기 4 · 읽기 3 과 AZ+1` |
| `cs/reliability/42-cold-start-and-scale-from-zero/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — DB 의 0까지 줄이기와 식은 버퍼 캐시 |

### 확인하지 못한 것

- 논문 4.2.3절은 캐시에서 쫓아낼 수 있는 페이지를 "page LSN … greater than or equal to the VDL" 로 적는다. 바로 뒤에 든 두 목적(변경이 모두 로그에 굳었다 · 지금의 VDL 로 요청하면 최신의 굳은 판이 온다)과 부등호의 방향이 맞는지 판단하지 못해, 글에는 방향을 적지 않고 "페이지 LSN 과 VDL 의 비교로 제한한다" 와 두 목적만 적었다.
- 논문은 2017년의 Aurora MySQL 이다. 지금의 Aurora 가 같은 수(10GB 세그먼트 · LAL 1,000만 · 10초 복구)인지, Aurora PostgreSQL 이 같은 방식으로 페이지 전체 이미지를 보내지 않는지는 확인하지 않았다. 글은 수마다 "논문" 을 붙였다.
- 2018년 논문은 초록과 1절만 읽었다. 쿼럼 구성원 바꾸기(에포크)는 쓰지 않았다.
- Neon 의 safekeeper 가 몇 대이고 쿼럼이 몇인지는 받은 문서에 수가 없어 적지 않았다. pageserver 가 요청 때 WAL 을 적용한다는 것과 레이어 파일의 꼴은 저장소의 `docs/` 에서 읽은 것이고 소스로 확인하지는 않았다. 그 `docs/` 가 지금의 구현과 맞는지도 보지 않았다(저장소의 마지막 push 는 2026-08-31 이다).
- 서비스가 `pg_prewarm` 을 받는지는 확인하지 않았고 글에 그렇게 적었다.
- 정답 8 의 "실패한 첫 시도가 깨우기를 시작했다" 는 AWS 문서의 두 문장(연결 시도가 깨운다 · 연결은 다 깨어난 뒤에 맺어진다)에서 이은 것이다. 타임아웃으로 끊긴 시도 뒤에도 깨어나기가 이어지는지를 문서가 글자로 말하지는 않는다.
- 장애 5 의 에러 글(`prepared statement … does not exist`)과 "같은 작업이 두 번 돈다" 는 Neon 문서의 "세션에 있던 것이 사라진다" 에서 이은 일반적인 결과다. 서비스에서 재현하지 않았다.
- 실험 2 의 읽기 시간은 OS 의 페이지 캐시에서 온 것이다(한 번에 약 5µs). 네트워크 저장소에서의 값이 아니다.
- 등급 `심화` 와 `curriculum.md` 끝의 영역별 주제 수 표는 앞 주제들과 같이 그대로 두었다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 130개를 출처를 새로 받아 대조했다(Aurora 2017년 논문의 PDF — amazon.science 가 싣는 파일 · AWS 문서 다섯 쪽 · Neon 문서 여섯 쪽 · `neondatabase/neon` 의 `docs/` 셋 · PostgreSQL 19 문서 네 쪽). 실험은 새 임시 클러스터에서 다시 돌렸다. WAL 의 바이트 수 · 체크포인트가 쓴 페이지 수 · `Buffers` 의 수 · 두 Python 모형의 출력이 같았고, 시간은 비슷한 범위였다(다시 띄운 직후 33 ~ 43 ms).

고친 것은 아홉이다.

- 멈춤을 막는 것이 "열린 연결 하나"라는 말은 Aurora serverless 에만 맞다. Neon 은 돌고 있는 쿼리가 5분 동안 없으면 놀고 있는 연결을 닫고 멈춘다(Compute lifecycle). 7절 · 적용 2 · 장애 2 · 핵심 문장 · 질문과 정답 9 · 단계 학습 Q9 를 서비스별로 나눴다.
- 세션 상태가 사라진다는 장애 5 도 놀고 있는 연결을 닫고 멈추는 서비스(Neon)의 것으로 좁혔다. Aurora 는 사용자 연결이 있으면 멈추지 않는다.
- 연결 재시도 코드는 예외의 클래스로 갈라, 실제 pgjdbc 와 Connector/J 의 연결 실패를 다시 시도하지 않고 HikariCP 뒤의 인증 실패는 다시 시도했다. SQLSTATE 로 가르게 고치고 실제 드라이버로 돌린 결과를 실었다(정답 8 에도 한 문장).
- VDL 의 정의가 논문의 VCL(빠짐없이 모인 지점)과 섞여 있었다. 미니 트랜잭션이 끝나는 지점이라는 조건과 논문의 예를 더했다.
- "꺼 두면 다시 켤 때 복구부터 한다"는 정상 종료에는 맞지 않아 바꿨다.
- 버퍼 캐시가 컴퓨트에 남은 "유일한" 큰 상태라는 말을 낮추고, Neon 의 로컬 NVMe 캐시를 적었다.
- 델타 파일에는 페이지 이미지도 들어갈 수 있다(`pageserver-storage.md`).
- 단계 학습 Q2 의 바꾼 질문("20장에 100행씩")은 이 테이블에서 나올 수 없는 수라, 돌려 본 "200장에 10행씩"(`fpi=201`)으로 바꿨다. 실험과 질문 2 에 `fillfactor = 70` 을 적었다.
- 장애 1 의 "다시 시작됐다는 이벤트"를 문서대로 깨어나기의 시작과 끝을 알리는 이벤트로 고쳤다.

남은 약한 곳: 두 서비스를 직접 돌려 본 것이 없다 · 구조의 수치는 2017년 논문의 것이다 · 논문 4.2.3절의 부등호 방향은 여전히 판단하지 못했다 · 타임아웃으로 끊긴 첫 시도 뒤에도 깨어나기가 이어진다는 것은 문서의 두 문장에서 이은 말이다.

## 63-embedded-databases — 임베디드 DB (2026-12-31)

### 범위

프로세스 안에서 도는 DB를 SQLite로 본다. 서버가 없어 얻는 것과 잃는 것(두 뜻의 서버리스), 롤백 저널 모드의 파일 잠금 다섯 상태와 커밋의 순간 · hot journal, WAL 모드(변경을 덧붙임 · end mark와 스냅샷 · 공유 메모리의 wal-index · 같은 기계라는 제약), 체크포인트와 오래된 읽기, `synchronous` 와 sync 횟수, 쓰는 쪽 하나(`busy_timeout` · `BEGIN IMMEDIATE` · `SQLITE_BUSY_SNAPSHOT`), 언제 충분한가의 세 물음, 백업. 제안의 범위("잠금 · WAL 모드 · 언제 충분한가") 그대로다. DuckDB 는 "같은 꼴의 다른 엔진" 으로 세 문장만 적었다.

파일: `1-question.md`(질문 10 — 자료는 질문마다 몸 안에) · `2-summary.md`(436줄) · `3-answer.md` · `4-study.md`(절 14 · 통합 Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 9.1절의 36 · 59 · 60 아래(번호 차례)에 줄을 더하고 생성기로 `cs/database/README.md` 를 다시 만들었다(요지 끝에 "읽는 자리: 36 뒤"). 등급 칸은 36 과 같은 `권장` 으로 적었다(제안의 등급은 B).

### 이미 있어 뺀 것과 가리킨 글

`cs/` · `languages/` · `playground/` · `history/` 에서 SQLite · 임베디드 · embedded · DuckDB · RocksDB · LMDB 를 찾았다. `cs/` 에서 SQLite 는 실험의 도구(`math/01` · `math/05` · `database/59`)이거나 낱말 하나(`os/22` · `web-platform/06` · `data-structure/15` · `data-structure/32`)였고, 잠금 · WAL 모드 · 맞는 자리를 다룬 글은 없었다. `playground/python` 의 글들은 SQLite 를 예제의 DB 로만 쓴다. `history/database/02-오픈소스-웹-시대` 가 SQLite 의 내력과 "서버가 없다" 는 꼴을, `history/database/05-특화-현대-DB` 가 DuckDB 의 자리를 몇 문단으로 적는다. 그 글들은 "언제 · 왜 나왔나" 이고 이 글은 "안에서 어떻게 도나" 라 겹침이 얕다고 보고 썼다.

| 뺀 것 | 가리킨 글 |
|---|---|
| WAL 규칙 · steal / no-force 와 undo · redo · group commit · 체크포인트의 일반론 | `database/19` — 여기는 SQLite 의 WAL 이 페이지 사본을 덧붙인다는 차이만 |
| 격리 수준의 정의 · 갱신 유실 | `database/14` |
| 스냅샷과 가시성 · 긴 트랜잭션이 정리를 막는 것 | `database/16` — 같은 꼴이라는 한 줄만 |
| 2PL 과 교착의 일반론 | `database/15` · `os/19` |
| `fsync` 의 뜻과 저장장치의 거짓말 | `os/24` — sync 의 정의 한 줄만 다시 적었다 |
| 파일 시스템의 저널링 | `os/23` — 링크만 |
| `mmap` · 공유 메모리 | `os/14` · `os/30` |
| 백업의 주기 · 보존 · 복원 연습 | `database/20` |
| 트랜잭션 경계 | `database/24` |
| SQLite 의 외래 키 검사가 연결마다 꺼져 있다는 것 | `database/59` |
| 컬럼 저장과 벡터 실행 | `database/37` |
| 클라우드의 서버리스 DB | `database/62` |
| SQLite · DuckDB 가 나온 내력 | `history/database/02-오픈소스-웹-시대` · `history/database/05-특화-현대-DB` — 링크 없이 경로만 적었다 |

RocksDB · LMDB 같은 키-값 라이브러리, SQLite 의 파일 형식과 B-트리 페이지, 스레드 모드, 공유 캐시, `ATTACH` 와 여러 파일에 걸친 커밋, 복제 도구(엔진 밖의 것), `BEGIN CONCURRENT` 같은 가지의 기능, 브라우저의 SQLite(WASM · OPFS)는 범위 밖이라 쓰지 않았다. 기준으로 제안된 DDIA 2판은 소개 글에서 "embedded databases" 라는 낱말이 있는 것만 확인했고 책은 열지 못해 근거로 쓰지 않았다.

### 연 출처

모두 2026-12-31 에 `curl` 로 받았다.

| 출처 | 본 것 |
|---|---|
| sqlite.org 첫 쪽 · Release History | 최신 판 3.55.0(2026-12-07) · 실험에 쓴 3.45.1 의 날짜(2024-01-30) |
| Appropriate Uses For SQLite(`whentouse.html`) | `fopen()` 과의 견줌 · 맞는 자리 열 남짓 · 안 맞는 자리 넷 · 점검표 셋 · 100K hits/day · 281TB · "terabyte range" · "application" 의 뜻(Nota Bene) |
| SQLite Is Serverless(`serverless.html`) | classic / neo serverless 의 정의 · 서버가 없어 잃는 것 둘 |
| File Locking And Concurrency In SQLite Version 3(`lockingv3.html`) | 3절(다섯 상태) · 4절(롤백 저널 · hot journal 과 되돌리는 차례) · 5절(쓰는 차례 · 저널 삭제가 커밋 · 5.1 writer starvation) |
| Write-Ahead Logging(`wal.html`) | 1절(장단점 · 같은 호스트) · 2절(뒤집은 꼴 · 체크포인트 · end mark · wal-index · 쓰는 쪽 하나 · 성능) · 3절(자동 체크포인트 1000 · PASSIVE · 모드가 남음) · 4절(WAL 파일의 수명 · 떼어 놓으면 잃는다) · 6절(WAL 이 커지는 세 경우) · 7절(`-shm` 은 mmap 한 파일) · 9절 · 11절(WAL-reset 버그: 3.7.0 ~ 3.51.2, 3.51.3 에서 고침) |
| WAL-mode File Format(`walformat.html`) | wal-index 의 해시 표(2.2절)만 |
| Database File Format(`fileformat2.html`) | WAL 파일의 머리 32바이트 · 프레임 머리 24바이트(실험의 파일 크기 32 + 4,120 × 프레임 수와 맞는다) |
| Transaction(`lang_transaction.html`) | 2.1절(읽기 · 쓰기 트랜잭션과 올리기) · 2.2절(DEFERRED · IMMEDIATE · EXCLUSIVE) |
| Isolation In SQLite(`isolation.html`) | 직렬화 가능 · 저널 모드에서 읽는 쪽을 내보내는 것 · WAL 의 스냅샷 격리 · `SQLITE_BUSY_SNAPSHOT` 의 예("fork the history") |
| Result and Error Codes(`rescode.html`) | `SQLITE_BUSY`(5) · `SQLITE_LOCKED`(6) · `SQLITE_BUSY_SNAPSHOT`(517) |
| `sqlite3_busy_handler` · `sqlite3_busy_timeout` | 기본 처리기 NULL · 교착이 될 수 있으면 부르지 않는다는 문단 |
| PRAGMA(`pragma.html`) | `journal_mode` · `synchronous`(네 값) · `busy_timeout` · `wal_autocheckpoint` · `wal_checkpoint`(방식과 반환값 셋) · `locking_mode` · `page_size`(기본 4096) · `foreign_keys` |
| How To Corrupt An SQLite Database File(`howtocorrupt.html`) | 1.2절(안전한 백업 셋 · `sqlite3_rsync` 3.47.0) · 1.3 ~ 1.4절 · 2.1 ~ 2.3절 · 2.7절(fork) |
| SQLite Over a Network(`useovernet.html`) · FAQ 5 · 6번 | 네트워크 파일 시스템의 잠금과 sync · "not frequent or repeatable" · NFS 의 `fcntl` 잠금 |
| VACUUM(`lang_vacuum.html`) · SQLite Backup API(`backup.html`) | `VACUUM INTO` 가 한 시점의 사본을 만든다는 것 · 백업 API 의 개요 |
| DuckDB "Why DuckDB" · 2.0 문서 "Concurrency" | 프로세스 안에서 도는 분석용 엔진 · 컬럼 벡터 실행 · 읽고 쓰는 프로세스 하나 / 여럿은 읽기 전용 |
| Python 3.12 `sqlite3` 문서 | `connect` 의 `timeout=5.0` · `isolation_level` |
| M. Kleppmann, DDIA 2판 소개 글(2026-03-24) | "embedded databases" 가 지형의 하나로 적힌 것만 |

받아 두었지만 글에 쓰지 않은 것(`atomiccommit` 은 출처 대조에서 근거로 더했다): `appfileformat` · `mostdeployed` · `testing` · `tempfiles` · `threadsafe` · `limits` · `fasterthanfs` · `cli` · `sqlite3_wal_checkpoint_v2`.

### 돌린 실험

SQLite 3.45.1(Python 3.12.3 의 `sqlite3` 모듈) · Ubuntu 24.04 x86_64 · Linux 7.0 · ext4 · NVMe SSD · 24코어. 2026-12-31. `sqlite3` 명령줄 도구는 이 PC 에 없어 전부 Python 으로 돌렸다.

1. 연결 셋(A · B · C)으로 같은 차례를 `journal_mode=DELETE` 와 `WAL` 에서(`busy_timeout=0`) — 저널 모드에서 B 의 커밋 실패와 그 뒤 C 의 새 읽기 거절, WAL 모드에서 커밋 성공과 A 의 `SQLITE_BUSY_SNAPSHOT`, 연 동안과 닫은 뒤의 파일 목록.
2. 읽기 트랜잭션을 연 채 · 열지 않은 채 6,000건을 커밋 — `-wal` 4,120,032바이트에서 멈춤 / 10,308,272 → 20,608,272 → 30,916,512바이트, `wal_checkpoint(PASSIVE)` 가 `(0, 504, 504)` / `(0, 7504, 3)`, `TRUNCATE` 가 `(1, 7504, 3)` → 읽기를 끝낸 뒤 `(0, 0, 0)`.
3. 1,000행을 넣으며 `strace -f -e trace=fsync,fdatasync` 로 센 호출 수(표시 사이만) — DELETE · FULL 4,000 / DELETE · EXTRA 5,000 / WAL · FULL 1,003 / WAL · NORMAL 3 / 한 트랜잭션으로 4 · 1 · 0. 시간은 `strace` 없이 세 번씩.
4. 스레드 8개 × 500번의 "읽고 1 줄여 쓰기"(`busy_timeout` 5초) — `BEGIN` 은 790 ~ 838건 성공 · `SQLITE_BUSY` 1,524 ~ 1,597 · `SQLITE_BUSY_SNAPSHOT` 1,582 ~ 1,686(여섯 번), `BEGIN IMMEDIATE` 는 4,000건 성공 · 163 ~ 231ms. 프로세스 8개로 `BEGIN` 714 ~ 877건, `BEGIN IMMEDIATE` 4,000건(세 번씩). 어느 실행에서도 성공 수 + 남은 재고 = 4,000.
5. 쓰기가 0.5초 걸리는 동안의 `BEGIN IMMEDIATE` — `busy_timeout` 0초면 0ms 에 `SQLITE_BUSY`, 3초면 529ms 뒤 성공. `BEGIN` 으로 읽은 뒤 다른 연결이 커밋하고 나서의 `UPDATE` 는 3초를 줘도 0ms 에 `SQLITE_BUSY_SNAPSHOT`.
6. 연결을 연 채 300행을 넣고 DB 파일만 복사(0행 · `integrity_check` `ok`) · `-wal` 까지 복사(300행) · `VACUUM INTO`(300행) · `Connection.backup`(300행).
7. 단계 학습의 바꾼 질문에 적은 답 — A 가 트랜잭션 없이 읽기만 했을 때의 B 의 커밋(성공), 2,000건 뒤 읽기를 끝냈을 때의 `-wal`(10,308,272 → 10,320,632 에서 멈춤), WAL · FULL 로 100건씩 열 번(sync 10), DELETE · EXTRA 한 트랜잭션(sync 5), `TRUNCATE` 체크포인트 뒤의 `cp`(300행).

쓰지 않은 실험: 스레드 8개의 넣기만 하는 쓰기를 `busy_timeout` 0초와 5초로(0초면 4,000 가운데 158 ~ 178건만 성공) — 재고 실험과 겹쳐 뺐다.

돌리지 못한 것: 전원 장애와 OS 크래시(`synchronous` 값에 따른 유실은 문서의 설명이다) · 네트워크 파일 시스템 위의 SQLite · 쓰다가 죽은 프로세스의 hot journal 복구 · DuckDB · 3.45.1 보다 새 판.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제 · 근거"에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/database/36-data-models-document-graph/2-summary.md` | "관련 주제·근거"의 후속 | `[63-embedded-databases](../63-embedded-databases/2-summary.md) — 엔진이 어디서 도는가(프로세스 안의 DB)` |
| `cs/database/19-wal-and-logging/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — 서버 없이 파일 하나 위에서 하는 저널과 WAL, 커밋마다의 sync 횟수를 센 실험 |
| `cs/database/15-two-phase-locking-and-deadlock/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 파일 전체에 거는 다섯 상태의 잠금 |
| `cs/database/16-mvcc/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 페이지 사본과 end mark 로 하는 스냅샷, 오래된 읽기가 붙드는 WAL |
| `cs/database/20-backup-and-pitr/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 돌고 있는 SQLite 파일의 복사와 `VACUUM INTO` |
| `cs/database/59-conceptual-modeling-and-er-to-schema/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 실험에 쓴 SQLite 의 잠금과 연결 설정 |
| `cs/os/24-fsync-and-durability/2-summary.md` | "관련 주제·근거"의 연결 | `[database/63-embedded-databases](../../database/63-embedded-databases/2-summary.md) — 커밋 1,000번의 sync 호출 수(저널 모드 4,000 · WAL 1,003 · NORMAL 3)` |
| `cs/os/22-file-system-implementation/2-summary.md` | "단일 파일 DB(SQLite)" 를 적은 줄(적용 쪽) | 같은 링크 |
| `cs/web-platform/06-browser-storage/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — IndexedDB 의 뒤에 있는 SQLite |

### 확인하지 못한 것

- 실험은 3.45.1 이다. 2026-12-31 의 최신 판(3.55.0)에서 같은 출력이 나오는지는 돌리지 못했다. 3.45.1 은 문서가 적는 WAL-reset 버그의 범위(3.7.0 ~ 3.51.2)에 든다 — 글의 3절에 한 줄로 적었다(출처 대조에서 더함).
- 읽다가 쓰기로 올릴 때 `busy_timeout` 을 줘도 바로 `SQLITE_BUSY` 가 오는 것은 실험의 관찰이고, 까닭은 `sqlite3_busy_handler` 문서의 "교착이 될 수 있으면 부르지 않는다" 로 이었다. 그 문서의 예는 저널 모드의 잠금이고, WAL 모드에서 같은 규칙이 어느 코드로 적용되는지는 소스로 확인하지 않았다.
- 커밋에 실패한 연결이 PENDING 을 잡은 채 남는다는 것은 실험(그 뒤 새 읽기가 거절됨)과 문서의 다섯 상태에서 이은 것이다. 문서가 "실패한 뒤에도 PENDING 을 유지한다" 고 글자로 적지는 않는다.
- 장애 5 의 `database disk image is malformed` 는 일부러 깨뜨린 파일에서 본 `SQLITE_CORRUPT` 의 글이다. 네트워크 파일 시스템에서 재현한 것이 아니다.
- DuckDB 는 문서만 읽었다.
- 등급 `권장` 과 `curriculum.md` 끝의 영역별 주제 수 표는 앞 주제들과 같이 그대로 두었다.

### 출처 대조 (2026-12-31)

정리 글 · 정답 · 단계 학습의 사실 문장 약 120개를 새로 받은 출처(SQLite 문서 스무 쪽 · DuckDB 두 쪽 · Python 3.12 `sqlite3` 문서)와 대조했다. 실험은 새로 짠 스크립트로 다시 돌렸다. 두 모드의 잠금 차례 · `-wal` 의 크기와 체크포인트의 반환값 · 복사 넷의 행 수가 같았다. sync 호출 수는 저널 모드의 4,000 · 5,000 · 4 가 같았고, WAL 모드는 시작 전에 체크포인트로 WAL 을 비워 둔 탓에 하나씩 많았다(1,004 · 4 · 2). 재고 실험은 `BEGIN` 이 765 ~ 834건, `BEGIN IMMEDIATE` 가 4,000건 성공으로 비슷한 범위였다.

고친 것은 아홉이다.

- 재고 실험의 실패 비율을 "넷 가운데 셋"이라 적었는데 790 ~ 838 / 4,000 은 다섯 가운데 넷이 실패한 것이다. 정리 글 두 곳과 단계 학습 Q7 을 고쳤다.
- 저널 모드에서 쓰는 쪽이 커밋할 때까지 읽기를 막지 않는다는 설명에 예외가 빠져 있었다. 변경이 캐시를 넘치면 커밋 전에 EXCLUSIVE 를 잡는다(cache spill). 돌려 보니 500바이트 행 약 3,500건을 넣었을 때 새 읽기가 거절됐다. 2절에 더하고 단계 학습 Q4 의 바꾼 질문에 조건을 넣었다.
- DB 파일만 복사하면 온전한 옛 DB 가 된다는 말은 늘 맞지는 않다. 체크포인트가 반쯤 끝난 DB 파일만 복사하자 `integrity_check` 가 인덱스에서 빠진 행을 알렸다. 적용 4 · 장애 4 · 정답 8 에 더했다.
- `integrity_check` 는 "구조만" 보는 것이 아니라 `UNIQUE` · `CHECK` · `NOT NULL` 도 본다(PRAGMA 문서).
- "횟수는 (다른 장치에서도) 같다"를 낮췄다. 파일 시스템의 성질에 따라 sync 하나를 줄인다. 커밋마다의 네 번이 무엇인지도 `strace` 와 "Atomic Commit In SQLite" 로 맞춰 적었다.
- "읽다가 쓰기로 올리면 바로 실패한다"에 다른 연결이 커밋했거나 쓰는 중일 때라는 조건을 넣었다.
- PostgreSQL 의 WAL 에도 체크포인트 뒤 처음 고치는 페이지의 이미지가 실린다는 것을 더했다(19번 5절과 맞춤).
- 실험에 쓴 3.45.1 이 드는 WAL-reset 버그를 3절에 한 줄로 적었다.
- 질문 10 이 질문 5 의 답(체크포인트가 가장 오래된 읽기를 넘지 못함)을 미리 말해, 묻는 꼴로 바꿨다.

영역 목록의 "굳히기 횟수"는 글의 낱말대로 "sync 횟수"로 맞췄다.

남은 약한 곳: 전원 장애와 네트워크 파일 시스템은 돌려 보지 못하고 문서로만 적었다 · 실험은 3.45.1 이라 최신 판의 출력은 모른다 · WAL 모드에서 쓰기로 올릴 때 busy 처리기를 부르지 않는 코드는 소스로 보지 않았다 · DuckDB 는 문서만 읽었다.
