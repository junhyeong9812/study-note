# database/58-in-memory-key-value-stores — 인메모리 키-값 저장소: 한 스레드, 영속, 축출, 복제 — 정리 (힌트)

## 해결하는 문제

디스크에 사는 DB는 질의 하나가 파서, 플래너, 버퍼 풀, 락을 거치고, 쓰기라면 WAL까지 거친다. "이 세션 토큰이 유효한가", "이 사용자가 1분에 몇 번 불렀나"처럼 키 하나로 값 하나를 찾는 일에는 이 단계들이 무겁다.\
인메모리 키-값 저장소는 데이터 전체를 메모리에 두고, 키로 값을 찾는 명령만 받는다. 그래서 명령 하나가 마이크로초 단위로 끝난다.

쉬운 예: 은행 창구 뒤 금고(DB)와 창구 직원 책상 위의 메모판이다.
- 메모판은 손만 뻗으면 읽고 쓴다. 직원이 한 명이라 두 손님의 요청이 섞이지 않는다.
- 대신 책상은 좁고(메모리 한도), 정전이 나면 메모가 날아간다(휘발).

똑같은 구조다. 빠른 까닭(메모리 + 한 명이 차례로 처리)이 곧 약점(용량 한도 + 휘발 + 느린 요청 하나가 줄 전체를 세움)이다.\
이 주제는 그 맞바꿈을 Redis의 실행 모델로 본다. 수치와 기본값은 Redis Open Source 8.12.2(2026-12-08 릴리스) 기준이다.

실무 예:
- 캐시(30번), 속도 제한, 분산 락, 멱등 키 저장소가 모두 "Redis에 넣는다"로 끝난다. 그런데 서버를 다시 띄우면 값이 남는지, 메모리가 차면 무슨 일이 생기는지는 설정마다 다르다.
- `KEYS *` 한 번에 모든 API가 1초씩 멈췄다.
- 장애 조치(failover) 뒤에 "OK"를 받은 쓰기가 사라졌다.

이 주제의 자리: 앞 주제 [os/26](../../os/26-io-multiplexing-epoll/2-summary.md)의 epoll 이벤트 루프와 [19번](../19-wal-and-logging/2-summary.md)의 로그·fsync가 한 제품 안에서 어떻게 쓰이는지를 잇는다. 뒤 주제 [30번](../30-caching-with-databases/2-summary.md)부터의 캐시 글들은 "캐시 서버가 어떻게 도는가"를 이 글에 맡기고 DB와 캐시의 일관성을 다룬다. 통신 형식은 [systems/resp-protocol](../../systems/resp-protocol/2-summary.md)에 있어 여기서는 다루지 않는다.

## 동작·원리

### 1. 명령을 한 줄로 세운다 — 한 스레드 이벤트 루프

```text
  클라이언트 A ─┐                      ┌────────── 메인 스레드 하나 ──────────┐
  클라이언트 B ─┼─▶ 소켓들 ─▶ epoll ─▶ │ 읽기 → 명령 해석 → 실행 → 응답 쓰기 │ ─▶ 다음 소켓
  클라이언트 C ─┘   (준비된 것만)       └──────────────────────────────────────┘
                                         실행 중에는 다른 명령이 끼어들지 못한다
```

- Redis 문서는 설계를 "*mostly* single threaded"라고 적는다. 프로세스 하나가 멀티플렉싱으로 모든 클라이언트를 받고, 요청은 순서대로 하나씩 처리된다(Redis latency 문서 "Single threaded nature of Redis").
  - *멀티플렉싱*: 스레드 하나가 소켓 여러 개를 지켜보다가 준비된 것만 처리하는 방식. 리눅스에서는 epoll이다 — 정의와 동작은 [os/26](../../os/26-io-multiplexing-epoll/2-summary.md). 이 글의 실험 서버도 `INFO server`에 `multiplexing_api:epoll`로 나왔다.
- 한 번에 하나씩인데도 느리지 않은 까닭을 같은 문서는 둘로 든다. 요청 하나를 끝내는 시간이 작다(데이터가 메모리에 있다). 그리고 소켓 읽기·쓰기 같은 시스템 호출에서 막히지 않게 설계됐다.
- 루프의 뼈대는 `src/ae.c`의 `aeMain`이다. 멈추라는 표시가 없는 동안 `aeProcessEvents`를 되풀이해 부른다.
- "mostly"인 까닭은 둘이다.
  - 느린 디스크 I/O는 2.4부터 백그라운드 스레드가 한다(같은 문서). 큰 값을 지우는 `UNLINK`도 다른 스레드가 메모리를 돌려준다(`redis.conf` LAZY FREEING).
  - `io-threads`를 켜면 소켓 읽기, 프로토콜 해석, 응답 쓰기를 I/O 스레드가 맡는다. 기본값은 꺼짐이다(`redis.conf` THREADED I/O — 실험 서버의 `CONFIG GET io-threads`는 `1`). 설정 파일의 설명에 명령 실행을 I/O 스레드가 맡는다는 말은 없다.
- 락이 없어도 되는 까닭이 여기 있다. 자료구조를 만지는 스레드가 하나라서 두 명령이 같은 키를 동시에 고칠 수 없다.
- 대가도 여기서 나온다. 문서의 표현대로 요청 하나가 느리면 다른 클라이언트가 모두 그 요청을 기다린다.

### 실험: 한 연결의 KEYS가 다른 연결의 PING을 세운다

키 300만 개(`DEBUG POPULATE 3000000 key 16`)를 넣었다. 한 연결이 `KEYS *`를 보내고 0.05초 뒤 다른 연결이 `PING`을 보냈다. 시간은 `redis-cli` 프로세스를 띄우는 시간(약 8ms)을 포함한다.

```text
(실험, Redis 8.12.2 로컬 빌드 · Linux 7.0 x86_64 · 다른 작업으로 부하가 높던 PC, 2026-12-23)
before: PING 7 ms
during: PING 927 ms
after : PING 6 ms
slow command 'KEYS *' took 2897 ms, lines=3000000
```

- 세 번 돌린 `during`은 888 ~ 965ms였다. 서버가 `SLOWLOG`에 남긴 `KEYS *`의 실행 시간은 938,263µs였다. `PING`은 `KEYS`가 끝날 때까지 줄에서 기다렸다.
- 같은 키 공간을 `SCAN <cursor> COUNT 1000`으로 300번 나눠 읽었을 때 가장 느린 호출은 15ms였다(`redis-cli` 띄우는 시간 포함). 일을 잘게 나누면 호출 사이에 다른 명령이 들어갈 틈이 생긴다.
- `KEYS`는 키 수 N에 대해 O(N)이고, 명령 문서가 디버깅용이라고 적는다. `SCAN`은 한 번에 조금씩 돌려주는 대신 보장이 약하다. 순회 내내 있던 원소는 빠지지 않지만, 순회 중에 생기거나 사라진 원소는 나올 수도 안 나올 수도 있고 같은 원소가 두 번 나올 수도 있다(SCAN 문서 "Scan guarantees").

### 2. 명령 하나가 원자적이다 — 여러 명령을 묶는 길

- 명령 하나는 실행 도중에 다른 명령이 끼어들지 않는다(1절). 그래서 `INCR`, `SET … NX`, `LPUSH` 같은 명령 하나는 그 자체로 원자적이다.
- 문제는 **명령 둘 사이**다. `GET`으로 읽고 앱에서 계산해 `SET`으로 쓰면, 두 명령 사이에 다른 클라이언트의 명령이 들어온다.

```text
  A: GET c → 10                  SET c 11
  B:           GET c → 10                   SET c 11      ← 두 번 올렸는데 11 (갱신 유실)
```

여러 명령을 한 덩어리로 실행하는 길은 셋이다.

| 길 | 어떻게 묶나 | 실행 중 다른 명령 | 한계 |
|---|---|---|---|
| 명령 하나 | `INCR`·`SET NX`처럼 읽기와 쓰기가 한 명령 | 못 끼어든다 | 준비된 명령이 있을 때만 |
| `MULTI` … `EXEC` | 명령을 큐에 쌓았다가 `EXEC`에서 차례로 실행 | 못 끼어든다 | 앞 명령의 결과를 보고 다음 명령을 정할 수 없다. 롤백이 없다 |
| Lua 스크립트(`EVAL`)·함수 | 서버 안에서 스크립트를 실행 | 서버의 다른 활동이 모두 멈춘다 | 스크립트가 길면 1절의 느린 명령과 같다 |

- `MULTI`의 보장은 둘이다. 트랜잭션 안의 명령은 차례로 실행되고 그 사이에 다른 클라이언트의 요청이 처리되지 않는다. `EXEC`를 부르지 않고 연결이 끊기면 아무것도 실행되지 않는다(Redis transactions 문서).
- 관계형 DB의 트랜잭션([13번](../13-transactions-acid/2-summary.md))과 다른 점: **롤백이 없다.** `EXEC` 뒤에 한 명령이 실패해도 나머지 명령은 실행된다. 문서는 롤백을 지원하면 단순함과 성능에 큰 영향이 있어서라고 적는다. 큐에 넣는 단계에서 걸린 오류(문법·인자 수)는 다르다 — 2.6.5부터 `EXEC`가 트랜잭션 전체를 거절한다.
- `WATCH`는 낙관적 잠금이다. 지켜보던 키가 `EXEC` 전에 바뀌면 `EXEC`가 null을 돌려주고 아무것도 실행하지 않는다. 앱은 다시 읽고 재시도한다([17번](../17-occ-and-timestamp-ordering/2-summary.md)의 버전 비교와 같은 발상).
- 스크립트에 대해 문서는 원자적 실행을 보장하고, 실행되는 동안 서버의 모든 활동이 막힌다고 적는다(Redis "Scripting with Lua"). 스크립트가 5초(`busy-reply-threshold`의 기본값)를 넘기면 서버가 다른 클라이언트에 BUSY 오류로 답하기 시작한다(`redis.conf`).

### 실험: 카운터를 GET 뒤 SET으로 올리기와 INCR로 올리기

프로세스 8개가 각각 300번씩 카운터를 1 올렸다. 기대값은 2400이다.

```text
(실험, Redis 8.12.2 · bash + redis-cli, 2026-12-23) — 세 번 실행
expected 2400  GET+SET=503  INCR=2400
expected 2400  GET+SET=506  INCR=2400
expected 2400  GET+SET=502  INCR=2400
```

- `GET` 뒤 `SET`은 올린 횟수의 약 5분의 4를 잃었다. `INCR`는 세 번 모두 정확했다.
- 같은 서버에서 `MULTI` → `SET a abc` → `LPOP a` → `SET b 1` → `EXEC`를 보냈다. `EXEC`의 답은 `OK` · `WRONGTYPE Operation against a key holding the wrong kind of value` · `OK`였고, 그 뒤 `GET a`는 `abc`, `GET b`는 `1`이었다. 가운데 명령이 실패했지만 앞뒤 명령은 반영됐다(롤백 없음).
- `WATCH stock` 뒤에 다른 연결이 `DECR stock`을 했더니, `MULTI` · `DECR stock` · `EXEC`의 `EXEC`는 빈 응답(null)을 돌려줬고 `stock`은 다른 연결이 만든 0 그대로였다.

### 3. 값이 자료형이다 — 인코딩은 크기에 따라 바뀐다

- 키-값 저장소라고 해도 값이 바이트 덩어리만은 아니다. 문자열, 리스트, 해시, 셋, 정렬 셋, 스트림 같은 자료형이 있고 자료형마다 명령이 따로 있다(Redis data types 문서). 서버가 자료형을 알기 때문에 "리스트 앞에 하나 넣기"가 읽고-고치고-쓰기 없이 명령 하나(`LPUSH`)로 끝난다 — 2절의 원자성이 여기서 쓸모를 얻는다.
- 같은 자료형도 안쪽 표현(인코딩)은 크기에 따라 다르다. 작을 때는 연속된 메모리 한 덩어리(listpack)에 담아 포인터를 아끼고, 기준을 넘으면 해시 테이블이나 트리로 바꾼다.

```text
(실험, Redis 8.12.2, OBJECT ENCODING, 2026-12-23) — 명령과 답을 두 열로 옮김
SET n 12345               -> int          SET s "hello world"      -> embstr
ZADD 원소 3개             -> listpack     ZADD 원소 200개          -> btree
HSET 필드 2개             -> listpack     HSET 필드 600개          -> hashtable
SADD 1 2 3                -> intset       SADD a b c               -> listpack
```

- 바뀌는 기준은 설정값이다: 해시는 `hash-max-listpack-entries 512` · `hash-max-listpack-value 64`, 정렬 셋은 `zset-max-listpack-entries 128` · `zset-max-listpack-value 64`(`redis.conf` 8.12.2). 위 실험의 200개와 600개가 각각 그 기준을 넘는 수다.
- 큰 정렬 셋의 `btree`는 8.12에서 들어온 B+ 트리 인코딩이다(8.12 릴리스 노트 "Substantial memory reduction for large sorted set with a new B+ tree encoding"). 문서의 sorted sets 쪽은 아직 스킵 리스트와 해시 테이블을 함께 쓴다고 적지만, 8.12.2의 `src/t_zset.c` 주석은 스킵 리스트 인코딩의 정렬 셋이 키 공간에 저장되지 않는다고 적는다. 판에 따라 달라지는 구현이므로 `OBJECT ENCODING`으로 확인한다.
- 자료형마다 명령의 시간 복잡도가 문서에 적혀 있다. 1절 때문에 O(N) 명령을 큰 값에 쓰는 것이 곧 전체 지연이다.

### 4. 메모리의 것을 디스크에 남긴다 — 스냅숏과 추가 전용 로그

메모리에만 있으면 프로세스가 죽을 때 전부 사라진다. Redis가 디스크에 남기는 길은 둘이고 함께 켤 수 있다(Redis persistence 문서).

```text
  RDB(스냅숏)  : 어느 시점의 데이터 전체를 파일 하나로        ── 저장점 사이의 쓰기는 잃는다
  AOF(추가 전용 로그): 쓰기 명령을 받은 차례로 파일 끝에 덧붙임 ── fsync 주기만큼만 잃는다
     시작할 때: AOF가 켜져 있으면 AOF를 읽어 재생한다(더 잘 보존된 쪽)
```

- *RDB*: 정해 둔 조건에서 데이터 전체의 시점 스냅숏을 뜬다. 기본 저장점은 `save 3600 1 300 100 60 10000`이다 — 3600초에 1건, 300초에 100건, 60초에 10000건 이상 바뀌면 저장한다(`redis.conf`, 실험 서버의 `CONFIG GET save`로 확인).
- *AOF*(append-only file): 데이터를 바꾸는 명령을 받을 때마다 로그 끝에 덧붙이고, 다시 시작할 때 재생한다. 기본값은 `appendonly no`다.
- AOF의 `appendfsync`가 잃을 수 있는 양을 정한다. fsync가 무엇을 보장하는지는 [os/24](../../os/24-fsync-and-durability/2-summary.md).

| `appendfsync` | 언제 fsync | 잃을 수 있는 것(문서·설정 파일의 설명) |
|---|---|---|
| `always` | 명령 묶음을 덧붙일 때마다, 응답을 보내기 전에 | 가장 안전하고 매우 느리다 |
| `everysec`(기본) | 1초에 한 번, 백그라운드 스레드가 | 전원 장애 같은 사고에서 1초 분량 |
| `no` | 하지 않는다 — 운영체제에 맡긴다 | 커널이 내보내기 전의 것(문서는 리눅스에서 보통 30초마다라고 적는다) |

- [19번](../19-wal-and-logging/2-summary.md)의 WAL과 견주면 차이가 둘이다.
  - 순서: WAL은 데이터 페이지를 고치기 **전에** 로그를 쓴다. AOF는 명령을 **실행한 뒤에** 덧붙인다 — 문서는 여러 클라이언트의 명령 묶음을 실행한 뒤 write 한 번과 fsync 한 번으로 덧붙이고(`always`일 때) 그 뒤에 응답을 보낸다고 적는다. 같은 fsync에 여러 쓰기를 싣는 점은 19번의 group commit과 같다.
  - 내용: AOF는 페이지의 바뀐 바이트가 아니라 명령 자체를 통신 프로토콜 형식 그대로 적는다(아래 실험의 파일 내용).
- 로그는 계속 길어지므로 **다시 쓰기**(rewrite)를 한다. 카운터를 100번 올린 기록은 최종값 하나로 줄일 수 있다. 7.0부터 AOF는 기준 파일 하나(스냅숏)와 증분 파일들, 그리고 이들을 적은 manifest로 나뉜다. 다시 쓰기는 자식 프로세스가 새 기준 파일을 만들고 부모는 새 증분 파일에 계속 덧붙인 뒤 manifest를 원자적으로 바꾼다. `aof-use-rdb-preamble yes`(기본)라서 기준 파일은 RDB 형식이다.
- 기본 정책 `everysec`에 대해 설정 파일은 이렇게 적는다: 전원 장애에서는 1초 분량의 쓰기를, Redis 프로세스에만 문제가 생기고 운영체제는 멀쩡하면 쓰기 하나를 잃을 수 있다. write(2)로 커널에 넘어간 데이터는 프로세스가 죽어도 커널이 디스크에 내보내기 때문이다.

### 실험: 쓰기 500건 뒤 kill -9

같은 쓰기 500건(`SET order:N paid`)을 한 뒤 서버 프로세스를 `kill -9`로 죽이고 같은 디렉터리에서 다시 띄웠다.

```text
(실험, Redis 8.12.2 로컬 빌드 · ext4, 2026-12-23)
== (A) 기본 설정: save 3600 1 300 100 60 10000 · appendonly no
dbsize before kill: 500
dbsize after kill -9 + restart: 0
== (B) appendonly yes · appendfsync everysec
dbsize before kill: 500
dbsize after kill -9 + restart: 500
```

- (A)는 저장점(60초에 10000건, 300초에 100건)에 닿기 전에 죽어서 스냅숏 파일이 없었다. 기본 설정의 Redis는 마지막 스냅숏 뒤의 쓰기를 잃는다.
- (B)의 디렉터리에는 `appendonlydir/` 아래 `appendonly.aof.1.base.rdb` · `appendonly.aof.1.incr.aof` · `appendonly.aof.manifest`가 있었다. 증분 파일의 첫머리는 `*2 $6 SELECT $1 0 *3 $3 SET $7 order:1 $4 paid …`(줄마다 CRLF)로, 받은 명령이 프로토콜 형식 그대로였다. 다시 띄운 서버의 로그는 `DB loaded from base file …` · `DB loaded from incr file …` 순서였다.
- 이 실험은 프로세스만 죽였다(운영체제는 살아 있다). 전원이 나가는 경우에 `everysec`가 잃는 1초는 이 PC에서 재현하지 않았다.

### 5. 스냅숏의 비용 — fork와 쓰기 시 복사

- 스냅숏과 AOF 다시 쓰기는 `fork()`로 만든 자식 프로세스가 한다. 자식은 fork 순간의 메모리를 그대로 보고 파일을 쓰고, 부모는 계속 명령을 받는다. 둘이 같은 물리 페이지를 나눠 쓰다가 부모가 고치는 페이지만 복사된다 — 쓰기 시 복사(copy-on-write)의 정의는 [os/05](../../os/05-fork-exec-wait/2-summary.md).
- 비용은 두 군데서 나온다.
  - **fork 자체**: 메인 스레드에서 돌고, 페이지 테이블을 복사하는 동안 명령을 못 받는다. 문서의 계산은 24GB 인스턴스의 페이지 테이블이 24GB / 4kB × 8 = 48MB라는 것이다(Redis latency 문서 "Latency generated by fork").
  - **복사되는 메모리**: 저장하는 동안 쓰기가 많을수록 복사되는 페이지가 늘어 메모리를 더 쓴다.

```text
(실험, Redis 8.12.2 · 키 200만 개 × 값 200바이트 · used_memory 515.95M, 2026-12-23) — INFO에서 고른 값
-- (1) 쓰기 없이 BGSAVE                     rdb_last_cow_size:1568768     latest_fork_usec:24896
-- (2) BGSAVE 도중 키 100만 개를 덮어씀      rdb_last_cow_size:206532608   latest_fork_usec:21948
```

- 저장 중에 키의 절반을 덮어쓰자 복사된 메모리가 약 1.5MB에서 약 197MB로 늘었다. fork 시간(22 ~ 25ms)은 부하가 높던 PC에서 한 번씩 잰 값이라 크기의 감만 준다.
- 그래서 메모리 한도는 데이터 크기에 저장 중 복사될 양을 더해 잡는다. 투명 대형 페이지(THP)가 이 복사를 키우는 문제는 [os/10](../../os/10-paging-and-tlb/2-summary.md)에 있다. 8.12.2의 `redis.conf`는 `disable-thp yes`가 기본이라, 커널 설정이 `always`여도 Redis가 자기 프로세스의 THP를 끄려고 시도한다.

### 6. 키를 지우는 두 길 — 만료와 축출

만료(expire)는 **키마다 정한 시각**이 지나서 지우는 것이고, 축출(eviction)은 **메모리 한도**에 닿아서 지우는 것이다. 까닭이 다르고 고르는 방법도 다르다.

- **만료**는 두 방식으로 일어난다(`EXPIRE` 명령 문서 "How Redis expires keys").
  - 수동: 클라이언트가 그 키에 접근했을 때 시각이 지났으면 지운다.
  - 능동: 다시는 읽히지 않을 키도 있으므로, 주기적으로 만료 시각이 있는 키 가운데 몇 개를 무작위로 뽑아 지난 것을 지운다. 기본 노력(`active-expire-effort 1`)은 만료된 키가 메모리에 10%를 넘게 남지 않게 하는 것이 목표다(`redis.conf`).

```text
(실험, Redis 8.12.2 · hz 10 · 같은 만료 시각을 준 키 20만 개, 아무도 읽지 않음, 2026-12-23) — 0.25초마다 찍은 16줄 가운데 4줄
deadline-232ms  dbsize=200000 expired_keys=0
deadline+341ms  dbsize=138860 expired_keys=61810
deadline+893ms  dbsize=61332  expired_keys=139666
deadline+1441ms dbsize=0      expired_keys=200000
```

- 만료 시각이 지났다고 그 순간에 메모리가 비지 않는다. 20만 개가 다 지워지는 데 약 1.4초가 걸렸다. 능동 만료는 쓸 수 있는 시간에 상한을 두고 조금씩 돈다(`src/expire.c`의 `ACTIVE_EXPIRE_CYCLE_SLOW_TIME_PERC 25` — "Max % of CPU to use"). 한꺼번에 지우면 그동안 다른 명령이 기다리기 때문이다(1절).
- **축출**은 `maxmemory`를 넘었을 때 `maxmemory-policy`에 따라 일어난다(Redis "Key eviction" 문서). 새 데이터를 더하는 명령이 올 때 메모리를 재고, 넘었으면 한도 아래로 내려올 때까지 정책대로 키를 지운다.
  - 기본값은 `maxmemory 0`(64비트에서 한도 없음)과 `maxmemory-policy noeviction`이다. `noeviction`은 지우지 않고 데이터를 더하는 명령에 오류를 돌려준다. 읽기만 하는 명령은 그대로 된다.
  - 정책 이름은 범위와 기준의 조합이다. 범위는 `allkeys-`(모든 키) 또는 `volatile-`(만료 시각이 있는 키만), 기준은 `lru`(가장 오래 안 쓴) · `lfu`(가장 덜 자주 쓴) · `lrm`(가장 오래 안 고친 — 8.6부터) · `random`, 그리고 `volatile-ttl`(남은 시간이 가장 짧은)이다. `volatile-` 정책은 만료 시각이 있는 키가 하나도 없으면 `noeviction`처럼 동작한다.
  - LRU는 근사다. 키 전체를 줄 세우지 않고 `maxmemory-samples`(기본 5)개를 뽑아 그 가운데 가장 오래된 것을 지운다. 정확한 LRU는 메모리가 더 들어서다(같은 문서). 구조의 차이는 [data-structure/10](../../data-structure/10-lru-cache/2-summary.md), LFU의 카운터는 [31번](../31-cache-key-versioning-and-serialization/2-summary.md)에 있다.
  - 복제본과 AOF로 보낼 변경을 쌓아 두는 버퍼는 한도 계산에서 빠진다. 그래서 문서는 복제나 영속을 쓰면 `maxmemory`를 실제 RAM보다 여유 있게 낮추라고 권한다.

```text
(실험, Redis 8.12.2 · maxmemory 20mb 를 채운 뒤 값 2000바이트인 새 키 1000개를 SET, 2026-12-23) — 답의 종류별 수와 INFO 값
policy=noeviction    409 OK   591 OOM command not allowed when used memory > 'maxmemory'.
                     GET(읽기) -> 정상   evicted_keys=0
policy=allkeys-lru  1000 OK   used=20.00M dbsize=102908 evicted_keys=13765
```

- 같은 한도에서 정책만 바꿨다. `noeviction`은 한도에 닿은 뒤의 쓰기 591건을 거절했고, `allkeys-lru`는 기존 키 13,765개를 지우고 1000건을 모두 받았다.

### 7. 복제와 클러스터 — 비동기 복사와 16384 슬롯

**복제**는 리더 하나(문서의 용어로 master)가 쓰기를 받고 복제본(replica)이 그 명령 스트림을 받아 재생하는 구조다. 일반 원리는 [32번](../32-replication-leader-follower/2-summary.md)과 [distributed/06](../../distributed/06-replication-strategies/2-summary.md)에 있다. 여기서는 Redis에서 달라지는 것만 적는다.

- 기본이 비동기다. 마스터는 복제본이 명령을 처리하기를 기다리지 않고 클라이언트에 답한다(Redis replication 문서). 그래서 마스터가 "OK"라고 답한 쓰기가 복제본에 닿기 전에 마스터가 죽으면 그 쓰기는 사라진다.
- 마스터마다 복제 ID가 있고, 복제 스트림을 1바이트 만들 때마다 오프셋이 는다. (복제 ID, 오프셋) 쌍이 데이터의 한 판을 가리킨다. 끊겼다 붙은 복제본은 `PSYNC`로 자기 ID와 오프셋을 보내 빠진 부분만 받는다(부분 재동기화). 마스터의 백로그에 그 부분이 없거나 ID를 모르면 전체 재동기화 — 마스터가 스냅숏을 떠 보내고 복제본은 **옛 데이터를 버리고** 새로 싣는다.
- 만료는 마스터가 정한다. 복제본은 키를 스스로 만료시키지 않고 마스터가 보낸 `DEL`을 기다린다(시계 차이로 두 쪽의 데이터가 달라지지 않게).
- `WAIT`(복제본 몇 개가 받았나)와 `WAITAOF`(몇 개가 fsync했나)로 이번 쓰기를 확인할 수 있지만, 두 명령의 문서 모두 Redis를 강한 일관성 저장소로 만들지는 않는다고 적는다. 실험과 한계는 distributed/06에 있다.

```text
(실험, Redis 8.12.2 · 마스터(save "" · appendonly no) 1 + 복제본 1, 2026-12-23)
master dbsize=1000 replica dbsize=1000
replica 에 쓰기: READONLY You can't write against a read only replica.
-- 영속을 끈 마스터를 kill -9 하고 곧바로 다시 띄운다
replica (마스터가 죽은 동안) dbsize=1000 link=master_link_status:down
master dbsize=0 replica dbsize=0 link=master_link_status:up
```

- 영속을 끈 마스터가 빈 채로 다시 뜨자, 복제본은 부분 재동기화를 청했다가(`Trying a partial resynchronization`) 거절되고 전체 재동기화로 자기 데이터 1000건을 버렸다(`Flushing old data`). 다시 뜬 마스터의 복제 ID가 바뀌었기 때문이다. 복제 문서가 "영속을 끈 마스터는 자동 재시작하지 않게 하라"고 적는 까닭이 이것이다.

**장애 조치**는 복제 위에 얹는 층이다. Sentinel은 따로 도는 감시 프로세스들이다. 설정의 quorum만큼의 Sentinel이 마스터에 닿지 않는다고 동의하면 장애로 표시하고, 실제 승격은 Sentinel **과반**의 표를 얻은 하나가 한다(Redis Sentinel 문서). 과반과 리더 선출의 원리는 [distributed/09](../../distributed/09-quorums/2-summary.md) · [distributed/10](../../distributed/10-leader-election/2-summary.md).

**클러스터**는 키를 여러 마스터에 나눈다. 키 공간은 16384개의 슬롯이고 `CRC16(key) mod 16384`로 슬롯을 정한다(Redis Cluster 명세 — 슬롯 계산과 해시 태그는 [49번](../49-multi-level-caching/2-summary.md)에 풀려 있다).

```text
(실험, Redis 8.12.2 · 마스터 3개 클러스터(로컬), 2026-12-23) — 명령과 답을 한 줄씩
CLUSTER KEYSLOT user:1 -> 10778        CLUSTER KEYSLOT {user:1}:cart -> 10778
SET user:1 a (7321번 노드에)            -> MOVED 10778 localhost:7322
MSET user:1 a user:2 b                 -> CROSSSLOT Keys in request don't hash to the same slot
MSET {user:1}:cart x {user:1}:profile y -> OK
SELECT 1                               -> ERR SELECT is not allowed in cluster mode
```

- 노드는 요청을 대신 전달하지 않는다. 자기 슬롯이 아니면 `MOVED <슬롯> <주소>`로 답하고 클라이언트가 다시 보낸다. 그래서 클러스터용 클라이언트는 슬롯 지도를 들고 있다.
- 여러 키를 다루는 명령과 2절의 `MULTI` · 스크립트는 키들이 **같은 슬롯**에 있을 때만 된다. 한 스레드의 원자성은 노드 하나 안의 것이기 때문이다. 묶어야 하는 키는 해시 태그 `{…}`로 같은 슬롯에 둔다.
- 명세는 쓰기 안전을 "받아들일 만한 정도"라고 적는다. 복제가 비동기이고 마지막에 승격된 쪽의 데이터가 남는다("last failover wins"). 과반 쪽에서도 확인받은 쓰기를 잃는 짧은 창이 있고, 소수 쪽에 있던 마스터에 간 쓰기는 창이 더 크다 — 소수 쪽 마스터는 `NODE_TIMEOUT`(설정 `cluster-node-timeout`, 기본 15000ms)이 지나면 쓰기를 거절한다.

## 쓰이는 자료구조·알고리즘

- **이벤트 루프 + epoll** — 준비된 소켓만 차례로 처리한다. [os/26-io-multiplexing-epoll](../../os/26-io-multiplexing-epoll/2-summary.md) · [os/27-event-based-concurrency](../../os/27-event-based-concurrency/2-summary.md).
- **해시 테이블** — 키에서 값으로 가는 사전과 큰 해시·셋의 인코딩. [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **정렬된 구조(B+ 트리 · 스킵 리스트)** — 정렬 셋의 점수 순서와 범위 조회. 8.12는 큰 정렬 셋에 B+ 트리를 쓴다(3절). [data-structure/15-b-tree](../../data-structure/15-b-tree/2-summary.md) · [data-structure/12-skip-list](../../data-structure/12-skip-list/2-summary.md).
- **추가 전용 로그 + 스냅숏** — 로그는 덧붙이기만 하고, 길어지면 스냅숏으로 접는다. WAL의 체크포인트와 같은 발상이다. [19-wal-and-logging](../19-wal-and-logging/2-summary.md).
- **표본 추출 근사 LRU** — 몇 개만 뽑아 그 가운데 가장 오래된 것을 지운다. [data-structure/10-lru-cache](../../data-structure/10-lru-cache/2-summary.md).
- **해시 분할** — `CRC16(key) mod 16384`. 슬롯이라는 중간 단계를 두어 노드를 늘릴 때 슬롯 단위로 옮긴다. [33-partitioning-and-sharding](../33-partitioning-and-sharding/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 이 인스턴스는 캐시인가 저장소인가부터 정한다

같은 제품이지만 답이 반대다. 한 인스턴스에 둘을 섞으면 어느 쪽 설정도 맞지 않는다(Redis eviction 문서도 섞어 쓸 바에는 인스턴스를 둘로 나누는 쪽을 권한다).

| 묻는 것 | 캐시(원본이 따로 있다) | 저장소(여기가 원본이다 — 락·멱등 키·큐) |
|---|---|---|
| 메모리가 차면 | 지워도 된다 → `maxmemory` + `allkeys-lru`류 | 지우면 안 된다 → `noeviction` + 한도 알림 |
| 다시 띄우면 | 비어도 된다(DB가 버티는지는 30번) | 남아야 한다 → AOF, 잃어도 되는 양으로 `appendfsync` |
| 장애 조치에서 쓰기를 잃으면 | 미스가 늘 뿐이다 | 락이 둘이 되거나 멱등 키가 사라진다 → 그 가능성을 설계에 넣는다 |

### 2. 느린 명령을 찾는다

```bash
redis-cli SLOWLOG GET 10            # 실행 시간이 slowlog-log-slower-than(기본 10000µs)을 넘은 명령
redis-cli INFO commandstats         # 명령마다 호출 수 · 총 시간 · 거절 수
redis-cli --bigkeys                 # 원소가 많은 키를 표본으로 찾는다
```

- 증상은 "특정 API가 아니라 Redis를 쓰는 요청 전부가 같은 순간에 느리다"이다(1절). 문서는 트래픽이 많지 않은데 메인 프로세스의 CPU가 높으면 느린 명령을 의심하라고 적는다.
- 고치는 방향: `KEYS`는 `SCAN`으로, 큰 컬렉션을 통째로 읽는 명령은 범위·커서 명령으로, 큰 키 삭제는 `UNLINK`로 바꾼다. 읽기 전용의 무거운 질의는 복제본으로 보낼 수 있다(같은 문서).

### 3. 메모리 한도와 축출을 본다

```bash
redis-cli INFO memory | grep -E 'used_memory_human|maxmemory_human|maxmemory_policy|mem_not_counted_for_evict'
redis-cli INFO stats  | grep -E 'evicted_keys|expired_keys|keyspace_hits|keyspace_misses'
redis-cli INFO errorstats           # errorstat_OOM 이 늘고 있나
```

- 적중률은 `keyspace_hits / (keyspace_hits + keyspace_misses)`다. 적중률이 기대보다 낮고 `evicted_keys`의 비율이 높으면 고른 정책이 지우지 말아야 할 키를 너무 자주 지우는 것일 수 있다(Redis eviction 문서).
- 컨테이너의 메모리 한도는 `maxmemory`보다 크게 둔다. 5절의 복사분과 6절의 버퍼가 그 위에 얹힌다. 한도에 닿으면 OOM kill이다([os/13](../../os/13-oom-and-memory-limits/2-summary.md)).

### 4. 영속 설정을 잃어도 되는 양으로 고른다

```bash
redis-cli CONFIG GET save
redis-cli CONFIG GET appendonly
redis-cli CONFIG GET appendfsync
redis-cli INFO persistence | grep -E 'rdb_last_bgsave_status|aof_enabled|aof_last_write_status|rdb_last_cow_size'
redis-cli INFO stats | grep latest_fork_usec
```

- 순서: (1) 이 데이터를 얼마나 잃어도 되는지를 시간으로 적는다 (2) 몇 분이면 RDB만, 1초면 AOF `everysec`, 그보다 작아야 하면 `always`와 그 지연을 잰다 (3) 0이어야 하면 이 저장소가 원본이어도 되는지를 다시 묻는다. 문서는 PostgreSQL에 견줄 만한 안전을 원하면 두 방식을 함께 쓰라고 적는다.
- 복제를 쓰면 마스터의 영속을 끄지 않거나, 끌 거면 자동 재시작을 막는다(7절 실험).

## 장애 시나리오와 대처

### 1. 느린 명령 하나가 Redis를 쓰는 요청 전부를 세운다

- **현상**: 수백 ms ~ 수 초 동안 Redis 호출이 모두 느려졌다가 한꺼번에 풀린다.
- **보이는 형태**: 클라이언트의 명령 타임아웃 예외가 여러 서비스에서 같은 시각에. `SLOWLOG`에 `KEYS`, 큰 키의 `DEL`, `SMEMBERS`·`HGETALL`·`LRANGE 0 -1`, 긴 스크립트.
- **원인**: 메인 스레드 하나가 명령을 차례로 실행한다. O(N) 명령이 도는 동안 다른 명령은 줄에서 기다린다(1절 실험: 키 300만 개의 `KEYS *` 동안 `PING`이 약 0.9초).
- **대처**: `SCAN`류와 `UNLINK`로 바꾼다. 값 하나에 원소를 무한히 쌓지 않게 키를 나눈다. 스크립트는 짧게 쓴다.

### 2. `OOM command not allowed when used memory > 'maxmemory'`

- **현상**: 어느 순간부터 쓰기만 실패한다. 읽기는 된다.
- **보이는 형태**: 위 오류 문자열. `INFO errorstats`의 `errorstat_OOM`이 늘고 `evicted_keys`는 0이다.
- **원인**: `maxmemory`는 걸었는데 정책이 기본값 `noeviction`이다. 또는 `volatile-` 정책인데 만료 시각이 있는 키가 없다(6절).
- **대처**: 캐시라면 `allkeys-lru`류로 바꾼다. 저장소라면 정책은 그대로 두고 한도를 늘리거나 키에 만료를 건다 — 여기서 축출을 켜면 락이나 멱등 키가 조용히 사라진다.

### 3. 다시 띄웠더니 데이터가 없다 — 복제본까지 비었다

- **현상**: 재시작(배포 · OOM kill · 노드 교체) 뒤 키가 0개다. 복제본도 0개가 됐다.
- **보이는 형태**: 세션이 모두 풀린다. 속도 제한 카운터와 멱등 키가 초기화된다. 복제본 로그에 `Flushing old data`.
- **원인**: 기본 설정은 AOF가 꺼져 있고 저장점 사이의 쓰기는 디스크에 없다(4절 실험). 영속을 끈 마스터가 빈 채로 다시 뜨면 복제본이 그 빈 상태를 전체 재동기화로 받아 온다(7절 실험).
- **대처**: 원본으로 쓰는 인스턴스는 AOF를 켠다. 컨테이너라면 데이터 디렉터리가 재시작 뒤에도 남는 볼륨인지 확인한다. 영속을 끈 마스터는 자동 재시작하지 않게 하고 장애 조치로 넘긴다.

### 4. 스냅숏 때 지연이 치솟고 메모리가 불어난다

- **현상**: 주기적으로(저장점마다) 수십 ~ 수백 ms의 멈춤이 있고, 그때 RSS가 크게 늘거나 컨테이너가 OOM kill된다.
- **보이는 형태**: `latest_fork_usec`가 크다. `rdb_last_cow_size`가 데이터 크기에 가깝다. 로그의 `Fork CoW for RDB: … peak N MB`.
- **원인**: fork가 메인 스레드에서 페이지 테이블을 복사한다. 저장하는 동안의 쓰기가 페이지를 복사시킨다(5절 실험: 약 1.5MB → 약 197MB).
- **대처**: 메모리 한도에 복사분을 넣는다. 인스턴스를 작게 나눈다(fork 시간은 크기에 비례). 쓰기가 몰리는 시간과 저장을 겹치지 않게 하거나 복제본에서 저장한다. THP는 os/10.

### 5. 장애 조치 뒤 "OK"를 받은 쓰기가 사라졌다

- **현상**: 마스터가 바뀐 직후 방금 쓴 값이 없다. 락을 잡았다고 생각한 두 워커가 같은 일을 한다.
- **보이는 형태**: 오류는 없다. 장애 조치 시각 직전의 쓰기만 빠져 있다.
- **원인**: 복제가 비동기라 마스터가 답한 쓰기가 복제본에 닿지 않은 채 복제본이 승격됐다(7절). 클러스터 명세가 직접 적는 실패 모드다.
- **대처**: 잃으면 안 되는 쓰기는 `WAIT`로 확인하되 그것으로도 0이 되지 않는다는 것을 전제로 둔다(distributed/06). 정확성이 필요한 상호 배제는 펜싱 토큰이나 DB의 제약으로 한 번 더 막는다([ops-patterns/11-distributed-lock](../../ops-patterns/11-distributed-lock/2-summary.md)).

## 핵심 문장

- 인메모리 키-값 저장소가 빠른 까닭은 데이터가 메모리에 있고 메인 스레드 하나가 명령을 차례로 실행하기 때문이다. 같은 까닭으로 느린 명령 하나가 전체를 세운다.
- 명령 하나는 원자적이다. 명령 둘 사이는 아니다 — 읽고-고치고-쓰기는 명령 하나, `MULTI`/`WATCH`, 스크립트 가운데 하나로 묶는다. `MULTI`에는 롤백이 없다.
- 기본 설정은 마지막 스냅숏 뒤의 쓰기를 잃는다. AOF는 `appendfsync`로 잃을 수 있는 양을 고르는 장치다.
- 스냅숏은 fork와 쓰기 시 복사로 뜬다. 비용은 fork 순간의 멈춤과 저장 중 쓰기만큼의 추가 메모리다.
- 만료는 키의 시각, 축출은 메모리 한도 때문에 지운다. 기본 정책 `noeviction`은 지우지 않고 쓰기를 거절한다.
- 복제는 비동기다. 장애 조치와 클러스터는 확인받은 쓰기를 잃을 수 있는 창을 줄일 뿐 없애지 않는다.

## 관련 주제·근거

- 선행
  - [os/26-io-multiplexing-epoll](../../os/26-io-multiplexing-epoll/2-summary.md) — epoll과 이벤트 루프
  - [19-wal-and-logging](../19-wal-and-logging/2-summary.md) — 로그 먼저 쓰기, group commit, 체크포인트
- 연결
  - [os/27-event-based-concurrency](../../os/27-event-based-concurrency/2-summary.md) — 루프를 막는 호출
  - [os/05-fork-exec-wait](../../os/05-fork-exec-wait/2-summary.md) · [os/10-paging-and-tlb](../../os/10-paging-and-tlb/2-summary.md) — fork와 쓰기 시 복사, THP
  - [os/24-fsync-and-durability](../../os/24-fsync-and-durability/2-summary.md) — fsync가 보장하는 것
  - [distributed/06-replication-strategies](../../distributed/06-replication-strategies/2-summary.md) — 비동기 복제의 유실 창, `WAIT` 실험
  - [systems/resp-protocol](../../systems/resp-protocol/2-summary.md) — 통신 형식(RESP)
  - [data-structure/12-skip-list](../../data-structure/12-skip-list/2-summary.md) — 정렬 셋의 옛 인코딩
- 후속
  - [30-caching-with-databases](../30-caching-with-databases/2-summary.md) · [31-cache-key-versioning-and-serialization](../31-cache-key-versioning-and-serialization/2-summary.md) · [49-multi-level-caching](../49-multi-level-caching/2-summary.md) — 이 저장소를 캐시로 쓸 때
  - [distributed/32-distributed-cache-consistency](../../distributed/32-distributed-cache-consistency/2-summary.md) · [ops-patterns/11-distributed-lock](../../ops-patterns/11-distributed-lock/2-summary.md)
- 문서·소스(모두 2026-12-23에 열어 확인. 문서는 저장소 `redis/docs`의 `main`, 소스는 `redis/redis` 태그 `8.12.2`)
  - Redis latency 문서 — "mostly single threaded", 느린 명령, fork의 페이지 테이블 계산, THP <https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/>
  - Redis transactions 문서 — `MULTI`의 두 보장, 롤백 없음, 2.6.5의 큐 단계 오류, `WATCH` <https://redis.io/docs/latest/develop/using-commands/transactions/>
  - Redis "Scripting with Lua" — 원자적 실행, 실행 중 서버 활동이 막힘 <https://redis.io/docs/latest/develop/programmability/eval-intro/>
  - Redis persistence 문서 — RDB·AOF의 장단점, `appendfsync` 셋, 7.0의 여러 파일 AOF와 다시 쓰기 <https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/>
  - Redis "Key eviction" 문서 — `maxmemory`, 정책 목록(LRM은 8.6부터), 근사 LRU, 버퍼는 한도 계산에서 빠짐 <https://redis.io/docs/latest/develop/reference/eviction/>
  - `EXPIRE` 명령 문서 "How Redis expires keys" — 수동·능동 만료, 복제본은 `DEL`을 기다림 <https://redis.io/docs/latest/commands/expire/> · `KEYS` <https://redis.io/docs/latest/commands/keys/> · `SCAN` <https://redis.io/docs/latest/commands/scan/> · `WAITAOF` <https://redis.io/docs/latest/commands/waitaof/>
  - Redis replication 문서 — 비동기, 복제 ID와 오프셋, `PSYNC`, 영속을 끈 마스터의 위험 <https://redis.io/docs/latest/operate/oss_and_stack/management/replication/>
  - Redis Sentinel 문서 — quorum은 장애 판정에만, 승격은 과반 <https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/>
  - Redis Cluster 명세 — 16384 슬롯, `MOVED`, 여러 키 명령의 조건, "Write safety" <https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/>
  - Redis data types 문서 <https://redis.io/docs/latest/develop/data-types/> · sorted sets(스킵 리스트 + 해시 테이블이라는 설명) <https://redis.io/docs/latest/develop/data-types/sorted-sets/>
  - `redis.conf` 8.12.2 — `save`, `appendonly`, `appendfsync`, `aof-use-rdb-preamble`, `maxmemory-policy`, `maxmemory-samples`, `active-expire-effort`, `io-threads`, `hz`, `disable-thp`, `busy-reply-threshold`, `cluster-node-timeout`, listpack 기준값 <https://github.com/redis/redis/blob/8.12.2/redis.conf>
  - `src/ae.c`(`aeMain`) <https://github.com/redis/redis/blob/8.12.2/src/ae.c> · `src/expire.c`(능동 만료의 상한) <https://github.com/redis/redis/blob/8.12.2/src/expire.c> · `src/t_zset.c` 머리 주석(큰 정렬 셋은 B+ 트리, 스킵 리스트는 임시 구조로만) <https://github.com/redis/redis/blob/8.12.2/src/t_zset.c> · 8.12 릴리스 노트(B+ 트리 인코딩) <https://github.com/redis/redis/blob/8.12.2/00-RELEASENOTES>
- 실험(Redis Open Source 8.12.2를 소스에서 빌드 — gcc 13.3 · Linux 7.0 x86_64 · 24코어 · 로컬 디스크 ext4, 2026-12-23. 다른 작업이 함께 돌아 부하가 높았으므로 시간 값은 크기의 감으로만 읽는다)
  - 키 300만 개에서 `KEYS *` 동안 다른 연결의 `PING` 시간(3회) · `SCAN COUNT 1000` 300회
  - 8프로세스 × 300회 카운터 올리기 — `GET`+`SET`과 `INCR`(3회) · `MULTI` 안의 실패 명령 · `WATCH` 뒤 다른 연결의 변경
  - `OBJECT ENCODING` — 문자열·정렬 셋·해시·셋의 크기별 인코딩
  - 쓰기 500건 뒤 `kill -9` — 기본 설정과 `appendonly yes`, AOF 디렉터리의 파일과 내용
  - `BGSAVE` 중 쓰기 유무에 따른 `rdb_last_cow_size` · `latest_fork_usec`
  - 만료 시각이 같은 키 20만 개의 `DBSIZE` 변화 · `maxmemory 20mb`에서 `noeviction`과 `allkeys-lru`
  - 마스터 1 + 복제본 1 — 복제본 쓰기 거절, 영속을 끈 마스터의 재시작 · 마스터 3개 클러스터의 `MOVED` · `CROSSSLOT` · 해시 태그
  - 돌리지 않은 것: 전원 장애에서 `appendfsync`별 유실, Sentinel과 클러스터의 장애 조치, `io-threads`를 켠 처리량
