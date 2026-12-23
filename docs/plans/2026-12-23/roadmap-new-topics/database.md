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
