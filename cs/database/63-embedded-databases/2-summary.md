# database/63-embedded-databases — 임베디드 DB: 프로세스 안에서 도는 DB의 잠금 · WAL 모드 · 충분한 자리 — 정리 (힌트)

## 해결하는 문제

PostgreSQL이나 MySQL을 쓰려면 DB 서버라는 프로세스를 따로 띄워야 한다. 설치하고, 설정하고, 계정을 만들고, 네트워크로 접속한다. 휴대전화 앱의 설정 저장, 명령줄 도구의 캐시, 한 대로 도는 작은 서비스에는 이 품이 일보다 크다. 그렇다고 직접 만든 파일 형식에 `fopen`으로 쓰면 다른 문제가 생긴다.

```text
  직접 만든 파일                             따로 띄운 DB 서버
  쓰다가 죽으면 반쯤 쓴 파일이 남는다          원자적 커밋 · 질의 · 동시 접근을 준다
  두 프로세스가 함께 쓰면 서로 덮어쓴다        대신 프로세스 하나 · 포트 · 계정 · 백업 절차가 생긴다
  "조건에 맞는 것만"을 코드로 짜야 한다        질의마다 네트워크(또는 소켓)를 한 번 왕복한다
```

- 둘 사이의 자리가 비어 있다. 원자적 커밋과 SQL은 필요한데 서버는 필요 없는 자리다.

쉬운 예: 가계부를 은행 창구에 맡기면 직원이 차례를 세우고 장부를 지킨다. 대신 갈 때마다 창구까지 가야 한다. 가계부를 내 서랍에 두면 바로 꺼내 쓴다. 대신 직원이 없다. 식구 여럿이 한 공책에 쓰려면 식구끼리 "쓰는 사람은 한 번에 하나"라는 규칙을 지켜야 한다.

똑같은 구조다.\
임베디드 DB는 DB 엔진이 라이브러리로 애플리케이션 프로세스 안에 들어가 파일을 직접 읽고 쓴다. 차례를 세워 줄 서버 프로세스가 없으므로, 같은 파일을 여는 프로세스들이 **파일 잠금**으로 서로 차례를 정한다.

실무 예:
- 배치 스크립트 둘이 같은 SQLite 파일에 쓰다가 한쪽이 `database is locked`로 죽는다.
- 돌고 있는 서비스의 DB 파일을 `cp`로 백업했는데 복원해 보니 최근 주문이 없다.

이 주제의 자리: [36번](../36-data-models-document-graph/2-summary.md)은 데이터를 어떤 꼴(관계 · 문서 · 그래프)로 둘지를 골랐다. 이 글은 다른 축을 본다 — DB 엔진이 **어디서** 도는가. [19번](../19-wal-and-logging/2-summary.md)이 세운 "로그를 먼저 쓰고 페이지는 나중에"와 [15번](../15-two-phase-locking-and-deadlock/2-summary.md)의 잠금이 서버 없이 파일 하나 위에서 어떻게 구현되는지를 SQLite로 본다. 뒤로는 서버 DB의 연결과 풀([21번](../21-connection-pooling/2-summary.md)), 복제([32번](../32-replication-leader-follower/2-summary.md))로 이어진다 — 임베디드 DB가 주지 않는 것들이다. SQLite와 DuckDB가 나온 내력은 변천사 글(`history/database/02-오픈소스-웹-시대` · `history/database/05-특화-현대-DB`)에 있다.

> 제품 한정: 설명은 SQLite의 문서(2026-12-31에 연 것 — 그날의 최신 판은 3.55.0)를 따르고, 실험은 Python 3.12.3에 든 SQLite 3.45.1로 돌렸다.

## 동작·원리

### 1. 서버가 없다 — 라이브러리가 파일을 직접 읽고 쓴다

```text
  클라이언트/서버 DB                         임베디드 DB
  ┌────────┐  SQL(네트워크)  ┌──────────┐     ┌──────────────────────┐
  │  앱    │ ─────────────▶ │ DB 서버   │     │ 앱 프로세스            │
  └────────┘ ◀───────────── │ 프로세스  │     │  ┌────────────────┐  │
                            └────┬─────┘     │  │ DB 엔진(라이브러리)│  │  함수 호출
                                 │ 파일 I/O   │  └───────┬────────┘  │
                              ┌──▼───┐       └──────────┼───────────┘
                              │ 파일  │                  │ 파일 I/O
                              └──────┘               ┌──▼───┐
                                                     │ 파일  │  ◀── 다른 프로세스도 같은 파일을 직접 연다
                                                     └──────┘
```

- *임베디드 DB(embedded database)*: DB 엔진이 애플리케이션과 같은 프로세스 · 같은 주소 공간에서 도는 DB. in-process DB라고도 한다. SQLite가 대표다.
  - 흔한 오해: "서버리스 DB"와 같은 말이다 — SQLite 문서는 둘을 나눈다. 엔진이 앱 프로세스 안에서 도는 것이 원래 뜻(classic serverless)이고, 서버가 있지만 서비스 회사가 굴려 주는 것은 다른 뜻(neo-serverless)이다. 뒤쪽은 [62번](../62-cloud-native-database-architecture/2-summary.md)의 것이다.
- *연결(connection)*: 서버 DB에서는 소켓이지만 여기서는 프로세스 안의 객체 하나다(`sqlite3_open`이 돌려주는 것). 연결마다 따로 트랜잭션을 갖는다.
- SQLite 문서는 자리를 한 문장으로 적는다. "SQLite does not compete with client/server databases. SQLite competes with fopen()."
- 서버가 없어서 얻는 것: 설치 · 설정 · 관리할 프로세스가 없다. 질의가 함수 호출이라 네트워크 왕복이 없다. DB가 파일 하나다.
- 서버가 없어서 잃는 것(문서 "SQLite Is Serverless")
  - 앱의 버그가 엔진의 메모리를 망가뜨릴 수 있다. 서버라면 클라이언트의 잘못된 포인터가 서버의 메모리에 닿지 않는다.
  - 서버는 오래 떠 있는 프로세스 하나라 접근을 더 잘게 조절한다(더 잘게 나눈 잠금 · 더 높은 동시성). 임베디드 DB는 프로세스들이 파일을 사이에 두고 맞춰야 한다.
- 같은 꼴의 다른 엔진: DuckDB는 분석용 임베디드 DB다. 값을 묶음으로 처리하는 컬럼 실행 엔진을 쓴다([37번](../37-row-vs-column-storage/2-summary.md)). 프로세스 안에서 쓸 때는 읽고 쓰는 프로세스가 하나이고, 여러 프로세스가 함께 열려면 모두 읽기 전용이어야 한다(DuckDB 2.0 문서 "Concurrency").

### 2. 롤백 저널 모드의 잠금 — 파일 하나에 다섯 상태

SQLite의 기본 모드다(`journal_mode=DELETE`). 잠금의 단위는 행도 테이블도 아니고 **DB 파일 전체**다.

```text
  UNLOCKED ──▶ SHARED ──▶ RESERVED ──▶ PENDING ──▶ EXCLUSIVE
               읽는 중      쓸 예정       읽는 쪽이      파일에 쓰는 중
               (여럿)      (하나만)      빠지길 기다림    (혼자)

                 새 SHARED를 받나     다른 RESERVED를 받나
  SHARED만          받는다               받는다(하나)
  RESERVED         받는다               거절
  PENDING          거절                 거절        ← 이미 있는 SHARED는 계속 읽는다
  EXCLUSIVE        거절                 거절
```

- *롤백 저널(rollback journal)*: 고치기 전의 원래 페이지를 따로 적어 두는 파일(`<DB 이름>-journal`). 트랜잭션이 실패하면 이것으로 되돌린다. 19번 2절의 undo에 해당한다.
- 쓰는 차례("File Locking And Concurrency" 5절)
  - SHARED를 잡고, RESERVED를 잡는다. RESERVED는 한 번에 하나다. 이 동안 다른 프로세스는 계속 읽는다.
  - 고칠 페이지의 원래 내용을 저널에 쓴다. 변경은 먼저 메모리에만 둔다.
  - 변경이 캐시(기본 약 2MB)를 넘치면 커밋 전이라도 아래의 차례로 EXCLUSIVE를 잡고 DB 파일에 쓰기 시작한다(cache spill). 그때부터 커밋할 때까지 다른 프로세스는 읽지 못한다.
  - 커밋할 때 저널을 디스크에 sync하고(OS의 캐시를 지나 장치에 닿게 한다 — 5절), PENDING을 거쳐 EXCLUSIVE를 잡는다. 읽는 쪽의 SHARED가 다 풀릴 때까지 기다린다.
  - 메모리의 변경을 DB 파일에 쓰고 디스크에 sync한 뒤 저널을 지운다. **저널을 지우는 순간이 커밋이다.**
- PENDING이 있는 까닭: 읽는 쪽이 끊이지 않으면 쓰는 쪽이 영영 EXCLUSIVE를 못 잡는다(writer starvation). PENDING은 이미 읽던 쪽은 두고 **새로 읽으려는 쪽만** 막아 읽는 쪽이 빠지게 한다.
- 장애 복구: 쓰던 프로세스가 죽으면 저널이 남는다(hot journal). 다음에 이 파일을 여는 프로세스가 읽기 전에 저널로 되돌린다. 복구를 맡을 서버가 없으니 다음에 오는 프로세스가 한다.
- 격리는 직렬화 가능이다. 쓰기를 실제로 한 줄로 세워서 얻는다("Isolation In SQLite"). 격리 수준의 뜻은 [14번](../14-isolation-levels-and-anomalies/2-summary.md)에 있다.

### 실험: 저널 모드에서 읽는 연결 하나가 커밋을 막는다

연결 셋(A · B · C)이 같은 파일을 연다. 기다리지 않게 `busy_timeout`은 0으로 두었다.

(실험, SQLite 3.45.1 · Python 3.12.3 `sqlite3` · `journal_mode=DELETE`, 2026-12-31)

```text
A  BEGIN; SELECT count(*)                    -> 1
B  BEGIN IMMEDIATE                           -> ok
C  BEGIN IMMEDIATE                           -> SQLITE_BUSY: database is locked
B  INSERT 'new'                              -> ok
C  SELECT count(*)                           -> 1
B  COMMIT                                    -> SQLITE_BUSY: database is locked
C  SELECT count(*)                           -> SQLITE_BUSY: database is locked
A  SELECT count(*)                           -> 1
A  INSERT 'mine'                             -> SQLITE_BUSY: database is locked
A  COMMIT                                    -> ok
B  COMMIT (again)                            -> ok
C  SELECT count(*)                           -> 2
```

- B가 RESERVED를 잡은 동안 C의 쓰기 시작은 거절되고 C의 읽기는 된다.
- B의 `COMMIT`은 A의 SHARED 때문에 EXCLUSIVE를 못 잡아 실패한다. 실패했지만 B는 PENDING을 잡은 채라 그 뒤 C의 **새 읽기까지** 거절된다. 이미 읽던 A는 계속 읽는다.
- A가 쓰려 하면 거절된다. B는 A가 빠지기를, A는 B가 끝나기를 기다리는 꼴이라 한쪽이 물러나야 한다. A가 트랜잭션을 끝내자 B의 커밋이 된다.

### 3. WAL 모드 — 읽기와 쓰기가 서로를 막지 않는다

`PRAGMA journal_mode=WAL`로 바꾼다. 저널 모드를 뒤집은 것이다.

```text
  롤백 저널 모드                              WAL 모드
  원래 내용 ──▶ 저널 파일                      원래 내용 ──▶ DB 파일에 그대로
  변경     ──▶ DB 파일에 직접                  변경     ──▶ WAL 파일(-wal) 끝에 덧붙임
  커밋 = 저널을 지운다                         커밋 = 커밋 표시가 든 레코드를 WAL에 덧붙인다

  읽는 쪽(WAL 모드):
    시작할 때 WAL의 마지막 커밋 자리를 기억한다(end mark)
    페이지가 필요하면  ① WAL에서 end mark 앞의 가장 새 사본  ② 없으면 DB 파일
```

- 커밋이 DB 파일을 건드리지 않는다. 그래서 읽는 쪽은 원래의 DB 파일을 계속 읽고, 쓰는 쪽은 그동안 WAL에 덧붙인다.
- *end mark*: 읽기 트랜잭션이 시작할 때 기억한 WAL 안의 자리. 트랜잭션 동안 바뀌지 않으므로 한 시점의 DB만 본다. 문서는 WAL 모드의 격리를 스냅샷 격리라 적는다. 스냅샷의 뜻은 [16번](../16-mvcc/2-summary.md) 2절에 있다 — 거기는 행의 버전이고 여기는 페이지의 사본이다.
- *wal-index*: WAL 안에서 페이지의 자리를 빨리 찾게 하는 색인. 공유 메모리에 두고, 그 메모리는 DB와 같은 폴더의 `-shm` 파일을 `mmap`한 것이다. 그래서 **WAL 모드의 프로세스들은 같은 기계에 있어야 하고, 네트워크 파일 시스템에서는 동작하지 않는다**(문서 "Write-Ahead Logging" 1절 · 2.2절).
- 19번의 WAL과 다른 점: PostgreSQL의 WAL은 "무엇이 어떻게 바뀌었나"를 적은 레코드의 줄이고 페이지는 따로 쓴다(체크포인트 뒤 처음 고치는 페이지만 이미지를 함께 싣는다 — 19번 5절). SQLite의 WAL에는 바뀐 **페이지의 새 사본**이 통째로 들어간다. 실험에서 WAL 파일의 크기는 32 + 4,120 × 프레임 수였다 — 프레임 하나가 페이지 4,096바이트에 머리 24바이트다.
- 쓰는 쪽은 여전히 하나다. WAL 파일이 하나이기 때문이다(2.2절).
  - 흔한 오해: WAL 모드로 바꾸면 쓰기도 동시에 된다 — 아니다. 바뀌는 것은 읽기와 쓰기 사이다.
- WAL 모드는 파일에 남는다. 한 번 바꾸면 닫았다 열어도, 다른 연결에서도 WAL이다. 파일이 셋(`app.db` · `app.db-wal` · `app.db-shm`)이 되고, 마지막 연결이 정상으로 닫히면 뒤의 둘은 지워진다.
- 판도 본다. 3.7.0 ~ 3.51.2에는 연결 둘 이상이 같은 순간에 쓰거나 체크포인트를 돌 때 아주 드물게 파일이 깨질 수 있는 버그가 있다(문서의 이름은 "WAL-reset bug"). 3.51.3에서 고쳤고 3.44.6 · 3.50.7에도 고친 것이 들어갔다. 문서는 급하지는 않지만 올리라고 적는다. 이 글의 실험에 쓴 3.45.1도 이 범위에 든다.

### 실험: 같은 차례를 WAL 모드로

(실험, 같은 환경 · `journal_mode=WAL`, 2026-12-31)

```text
A  BEGIN; SELECT count(*)                    -> 1
B  BEGIN IMMEDIATE                           -> ok
C  BEGIN IMMEDIATE                           -> SQLITE_BUSY: database is locked
B  INSERT 'new'                              -> ok
C  SELECT count(*)                           -> 1
B  COMMIT                                    -> ok
C  SELECT count(*)                           -> 2
A  SELECT count(*)                           -> 1
A  INSERT 'mine'                             -> SQLITE_BUSY_SNAPSHOT: database is locked
A  COMMIT                                    -> ok
A  INSERT 'mine' (new txn)                   -> ok
files                                        -> ['app.db', 'app.db-shm', 'app.db-wal']
files after close                            -> ['app.db']
```

- B의 커밋이 A가 읽는 중에도 된다. 저널 모드와 갈리는 줄이다.
- A는 여전히 1을 본다. A의 end mark가 B의 커밋보다 앞이다.
- A가 그 트랜잭션에서 쓰려 하면 `SQLITE_BUSY_SNAPSHOT`이다. A가 본 스냅샷이 이미 최신이 아니다. 쓰게 두면 DB의 내역이 두 갈래가 된다(문서의 말로 "fork the history"). A는 트랜잭션을 끝내고 새로 시작해야 한다.
- 쓰는 쪽 둘(B와 C)이 겹치면 한쪽이 거절되는 것은 두 모드가 같다.

### 4. 체크포인트 — WAL의 내용을 DB 파일로 옮긴다

- *체크포인트*: WAL에 쌓인 페이지를 DB 파일로 옮기는 일. 저널 모드에는 읽기 · 쓰기 둘뿐이지만 WAL 모드에는 셋째 연산이 생긴다. 19번 6절의 체크포인트와 목적이 같다 — 로그를 다시 쓸 수 있게 한다.
- 기본은 자동이다. 커밋이 끝났을 때 WAL이 1,000페이지 이상이면 그 커밋을 한 스레드가 체크포인트를 돈다(`wal_autocheckpoint`의 기본 1000). 그래서 대부분의 커밋은 빠르고 가끔 하나가 느리다.
- 체크포인트는 읽는 쪽과 함께 돌 수 있다. 다만 **가장 오래된 읽기의 end mark를 넘어서는 옮기지 못한다.** 넘으면 그 읽기가 쓰고 있는 DB 파일의 페이지를 덮어쓰게 된다.
- WAL을 처음부터 다시 쓰는 것은 "전부 옮겼고 WAL을 쓰는 읽기가 하나도 없을 때"다. 그 전까지 WAL은 자란다. WAL이 길수록 읽기는 느려진다 — 읽을 때마다 WAL에 그 페이지가 있는지 찾아야 한다.
- 방식 넷(`PRAGMA wal_checkpoint(...)`): `PASSIVE`는 아무도 기다리지 않고 할 수 있는 만큼만 한다(자동 체크포인트가 이것이다). `FULL` · `RESTART` · `TRUNCATE`는 쓰는 쪽과 읽는 쪽이 비켜 주기를 기다리며 끝까지 하려 하고, `TRUNCATE`는 WAL 파일을 0바이트로 줄인다.

### 실험: 읽기 트랜잭션 하나가 WAL을 키운다

한 연결이 500바이트짜리 행을 한 건씩 커밋한다. 다른 연결이 읽기 트랜잭션을 연 채 두는 경우와 아닌 경우다.

(실험, 같은 환경 · `journal_mode=WAL` · `synchronous=NORMAL`, 2026-12-31)

```text
reader holds a read transaction: False
  after  2000 commits  wal =   4120032 bytes (1000 frames)
  after  6000 commits  wal =   4120032 bytes (1000 frames)
  wal_checkpoint(PASSIVE)  -> (0, 504, 504)
reader holds a read transaction: True
  after  2000 commits  wal =  10308272 bytes (2502 frames)
  after  6000 commits  wal =  30916512 bytes (7504 frames)
  wal_checkpoint(PASSIVE)  -> (0, 7504, 3)
  wal_checkpoint(TRUNCATE) -> (1, 7504, 3)  wal = 30916512
  reader still sees 1 row(s)
  reader COMMIT
  wal_checkpoint(TRUNCATE) -> (0, 0, 0)  wal = 0
```

- 읽는 쪽이 없으면 WAL은 1,000프레임(약 4MB)에서 더 자라지 않는다. 체크포인트 뒤에 처음부터 다시 쓴다.
- 읽기 트랜잭션 하나가 열려 있으면 WAL이 커밋 수에 비례해 자란다(6,000건에 약 31MB). `wal_checkpoint`가 돌려준 셋은 (막혔나 · WAL의 프레임 수 · DB 파일로 옮긴 수)다. 7,504프레임 가운데 3만 옮겼다 — 그 읽기의 end mark까지다.
- `TRUNCATE`도 못 한다(첫 값 1). 읽기가 끝나자 곧바로 된다. 출력에서 4,000건 때의 두 줄과 읽는 쪽이 없을 때의 `TRUNCATE` 줄은 뺐다.
- 서버 DB의 MVCC에서 긴 트랜잭션 하나가 옛 버전의 정리를 막아 테이블이 부푸는 것([16번](../16-mvcc/2-summary.md) 장애 1)과 같은 꼴이다. 오래된 읽기가 보는 것을 지울 수 없어서 정리가 그 자리에 멈춘다.

### 5. 커밋의 비용 — 디스크에 sync하는 횟수

커밋이 "됐다"고 하려면 쓴 것이 디스크에 닿아야 한다. `write`만으로는 OS의 캐시까지다([os/24번](../../os/24-fsync-and-durability/2-summary.md)). `PRAGMA synchronous`가 언제 sync할지를 정한다.

- *sync*: 쓴 것이 OS의 캐시를 지나 저장 장치에 닿을 때까지 기다리는 호출. 리눅스에서는 `fsync` · `fdatasync`다. SQLite 문서의 낱말을 그대로 쓴다.

| 값 | 하는 일 | 잃을 수 있는 것(전원 장애 · OS 크래시) |
|---|---|---|
| `FULL`(기본) | 커밋마다 sync한다 | WAL 모드에서는 잃지 않는다. 저널 모드에서는 파일 시스템에 따라 마지막 커밋이 되돌려질 수 있다 |
| `EXTRA` | `FULL`에 더해, 저널을 지운 뒤 폴더도 sync한다 | 저널 모드에서 위의 경우를 막는다. WAL 모드에서는 `FULL`과 같다 |
| `NORMAL` | 덜 자주 sync한다. WAL 모드에서는 체크포인트 때만 | WAL 모드: 마지막 커밋 몇 개가 되돌려질 수 있다. 파일은 깨지지 않는다. 저널 모드: 옛 파일 시스템에서 깨질 가능성이 아주 조금 있다 |
| `OFF` | sync하지 않는다 | 파일이 깨질 수 있다 |

- 애플리케이션만 죽는 경우(프로세스 크래시)에는 어느 값이든 커밋이 남는다. OS에 넘어간 데이터는 OS가 쓴다(`PRAGMA synchronous` 문서).
- 문서는 WAL 모드의 대부분의 애플리케이션에 `NORMAL`이 성능과 안전의 좋은 균형이라고 적는다. 전원 장애 때 마지막 커밋을 잃어도 되는가가 판단의 기준이다.

### 실험: 커밋 1,000번에 sync는 몇 번인가

100바이트짜리 행 1,000건을 넣는다. sync 호출(`fsync` · `fdatasync`)은 `strace`로 셌다.

(실험, 같은 환경 · ext4 · NVMe SSD · 시간은 세 번 돌린 범위, 2026-12-31)

```text
  모드 · synchronous      트랜잭션 수 × 행     sync 호출     걸린 시간
  DELETE · FULL            1,000 × 1          4,000        13.5 – 13.6 s
  DELETE · EXTRA           1,000 × 1          5,000        21.3 – 21.6 s
  WAL    · FULL            1,000 × 1          1,003         7.5 –  7.9 s
  WAL    · NORMAL          1,000 × 1              3         30  –  36 ms
  DELETE · FULL                1 × 1,000          4         20  –  23 ms
  WAL    · FULL                1 × 1,000          1          9  –  11 ms
```

- 저널 모드는 커밋마다 네 번, WAL 모드는 한 번이다. 저널 모드의 넷은 저널의 내용 · 저널을 만든 폴더 · 저널의 머리(페이지 수) · DB 파일이다(`strace`가 보인 파일의 차례). WAL · `NORMAL`의 3은 중간에 한 번 돈 체크포인트의 것이다.
- 비용을 정하는 것은 행 수가 아니라 **커밋 수**다. 같은 1,000행을 한 트랜잭션으로 묶으면 13.5초가 20ms 남짓이 된다. 19번 3절의 group commit과 같은 생각을 애플리케이션이 한다.
- 시간은 이 디스크의 값이다(sync 한 번에 수 ms). 다른 장치에서는 다르다. 횟수는 모드와 설정이 정하지만, 파일 시스템의 성질에 따라 SQLite가 저널의 sync 하나를 줄이기도 한다(문서 "Atomic Commit In SQLite" 7.5절).

### 6. 쓰는 쪽은 한 번에 하나 — 기다리게 하거나 바로 실패하거나

- 쓰기 트랜잭션은 DB 파일 하나에 한 번에 하나다. 나머지는 `SQLITE_BUSY`를 받는다. Python에서는 `sqlite3.OperationalError: database is locked`다.
- *busy timeout*: 잠겨 있을 때 바로 실패하지 않고 정해 둔 시간까지 잠깐씩 자며 다시 해 보게 하는 설정(`PRAGMA busy_timeout = 밀리초`). SQLite 자체의 기본은 "기다리지 않음"이다. Python의 `sqlite3.connect`는 `timeout=5.0`(5초)을 기본으로 건다.
- 트랜잭션을 여는 법 둘(문서 "Transaction" 2.2절)
  - `BEGIN`(= `BEGIN DEFERRED`, 기본): 아직 아무것도 잡지 않는다. 첫 문장이 `SELECT`면 읽기 트랜잭션이 되고, 나중에 쓰는 문장이 오면 쓰기로 **올리려** 한다.
  - `BEGIN IMMEDIATE`: 그 자리에서 쓰기 트랜잭션을 시작한다. 다른 쓰기가 있으면 여기서 `SQLITE_BUSY`다.
- 읽다가 쓰기로 올리는 것이 위험한 자리다. 그 사이에 다른 연결이 커밋했으면 올릴 수 없다(3절의 `SQLITE_BUSY_SNAPSHOT`). 그리고 SQLite는 busy 처리기를 부르는 것이 교착이 될 수 있다고 보면 부르지 않고 바로 `SQLITE_BUSY`를 돌려준다(`sqlite3_busy_handler` 문서). 기다려도 풀리지 않는 대기이기 때문이다.

### 실험: busy timeout이 구하는 경우와 못 구하는 경우

재고 4,000개를 스레드 8개가 500번씩 "읽고 → 1 줄여 쓰기"로 가져간다. 연결은 스레드마다 하나, `busy_timeout`은 5초다.

(실험, 같은 환경 · `journal_mode=WAL` · `synchronous=NORMAL` · 여섯 번 돌린 범위, 2026-12-31)

```text
  여는 법            성공          실패(바로 돌아온 오류)                          남은 재고 + 성공
  BEGIN             790 – 838    SQLITE_BUSY 1,524 – 1,597                    4,000
                                 SQLITE_BUSY_SNAPSHOT 1,582 – 1,686
  BEGIN IMMEDIATE   4,000        0                                            4,000
```

- `BEGIN`으로 열면 5초를 기다리게 해 두었는데도 다섯 가운데 넷이 실패한다. 읽은 뒤에 쓰기로 올리는 자리에서는 기다리지 않고 바로 오류가 온다.
- `BEGIN IMMEDIATE`로 열면 시작하는 자리에서 차례를 기다리므로 전부 성공한다. 기다림은 짧다 — 4,000건이 다 끝나는 데 163 ~ 231ms였다.
- 어느 쪽도 재고를 잘못 세지는 않았다(남은 재고 + 성공 = 4,000). 실패한 쪽은 쓰지 못했을 뿐이다. 갱신 유실([14번](../14-isolation-levels-and-anomalies/2-summary.md))을 오류로 바꿔 준 것이다.
- 스레드 대신 프로세스 8개로 돌려도 같았다. `BEGIN`은 714 ~ 877건만 성공했고 `BEGIN IMMEDIATE`는 4,000건이 다 성공했다(세 번씩).
- 따로 잰 것: 쓰기가 0.5초 걸리는 동안 다른 연결의 `BEGIN IMMEDIATE`는 `busy_timeout=0`이면 0ms에 `SQLITE_BUSY`, 3초면 529ms 뒤에 성공했다.

## 쓰이는 자료구조·알고리즘

- **읽기-쓰기 잠금과 쓰는 쪽 우선** — SHARED는 여럿, EXCLUSIVE는 혼자. PENDING이 새 읽기를 막아 쓰는 쪽의 굶주림을 푼다. 잠금의 일반론은 [os/16-locks-and-spinlocks](../../os/16-locks-and-spinlocks/2-summary.md), 교착은 [os/19-deadlock](../../os/19-deadlock/2-summary.md).
- **undo 저널과 redo 로그** — 롤백 저널은 원래 내용을 남기는 undo 쪽이고, WAL은 새 내용을 덧붙이는 redo 쪽이다([19-wal-and-logging](../19-wal-and-logging/2-summary.md)).
- **덧붙이기만 하는 로그 + 해시 색인** — WAL은 프레임을 뒤에 붙이고, wal-index의 해시 표가 "이 페이지의 가장 새 프레임"을 찾는다(문서 "WAL-mode File Format" 2.2절).
- **스냅샷** — 읽기마다의 end mark가 보이는 범위를 정한다([16-mvcc](../16-mvcc/2-summary.md)).
- **B-트리** — 테이블과 인덱스가 페이지로 된 B-트리다([data-structure/15-b-tree](../../data-structure/15-b-tree/2-summary.md) · [08-btree-indexes](../08-btree-indexes/2-summary.md)).
- **공유 메모리 · `mmap`** — 프로세스들이 wal-index를 함께 본다([os/14-mmap-and-page-cache](../../os/14-mmap-and-page-cache/2-summary.md) · [os/30-ipc](../../os/30-ipc/2-summary.md)).

## 적용 — 풀어나가는 법

### 1. 언제 충분한가 — 세 가지를 묻는다

쉬운 예: 서랍 속 가계부는 식구가 번갈아 쓰는 동안 충분하다. 다른 집에 사는 사람도 써야 하거나, 여럿이 같은 순간에 써야 하거나, 서랍에 안 들어가게 커지면 은행으로 간다. SQLite 문서의 점검표("Appropriate Uses For SQLite" 3절)가 같은 세 물음이다.

| 물음 | 임베디드 DB로 충분 | 서버 DB로 간다 |
|---|---|---|
| SQL을 내는 코드와 데이터 사이에 네트워크가 있나 | 같은 기계에 있다 | 여러 기계가 같은 DB에 직접 접근한다 |
| 쓰는 쪽이 같은 순간에 여럿이어야 하나 | 줄 서서 번갈아 쓰면 된다(쓰기 한 건이 ms 단위) | 줄 세울 수 없는 동시 쓰기가 많다 |
| 데이터가 얼마나 큰가 | 파일 하나로 편하게 다룰 크기 | 문서의 말로 "테라바이트대로 넘어갈 듯하면" |

- "사용자가 네트워크 건너에 있다"는 걸리지 않는다. 문서에서 애플리케이션은 SQL을 내는 코드다. 웹 서버와 DB 파일이 같은 기계에 있으면 첫 물음을 지난다.
- 문서가 드는 수: 하루 10만 번(100K hits/day) 아래의 요청을 받는 사이트면 무리가 없고 이것은 보수적인 어림이다. DB 하나의 크기 한도는 281TB다.
- 걸리는 자리는 서버를 여러 대로 늘릴 때다. 문서는 쓰기가 많거나 서버가 여러 대 필요한 사이트면 클라이언트/서버 DB를 고려하라고 적는다. 파일은 한 기계의 것이다.
- 잘 맞는 자리(문서 1절): 기기 안의 저장소 · 애플리케이션의 파일 형식 · 방문이 적거나 보통인 사이트 · 서버 DB의 로컬 캐시 · 테스트와 시연 · 데이터 분석 · 프로그램 안의 임시 DB.

### 2. 연결을 열 때 정한다

증상은 "가끔 `database is locked`"다. 원리는 6절이다 — 기다리는 시간의 기본값이 0이거나 짧고, 설정의 일부는 연결마다 다시 해야 한다. 코드로는 연결을 여는 한 곳에 모은다.

```python
import sqlite3

def open_db(path):
    conn = sqlite3.connect(path, timeout=5.0, isolation_level=None)   # timeout = busy timeout, None = BEGIN을 직접 쓴다
    conn.execute("PRAGMA journal_mode=WAL")       # 파일에 남는다 — 한 번이면 되지만 매번 불러도 된다
    conn.execute("PRAGMA synchronous=NORMAL")     # 연결마다
    conn.execute("PRAGMA foreign_keys=ON")        # 연결마다
    return conn
```

- 연결은 스레드마다(또는 요청마다) 따로 갖는다. 트랜잭션은 연결에 붙어 있다.
- 외래 키 검사가 연결마다 꺼진 채 시작한다는 것은 [59번](../59-conceptual-modeling-and-er-to-schema/2-summary.md)이 다뤘다.
- `synchronous=NORMAL`은 5절의 표를 보고 고른다. 전원 장애 때 마지막 커밋을 잃으면 안 되는 데이터면 `FULL`로 둔다.

### 3. 읽고 고치는 트랜잭션은 처음부터 쓰기로 연다

```python
def take_one(conn, item_id):
    conn.execute("BEGIN IMMEDIATE")               # 여기서 차례를 기다린다
    try:
        (qty,) = conn.execute("SELECT qty FROM stock WHERE id = ?", (item_id,)).fetchone()
        if qty <= 0:
            conn.execute("ROLLBACK")
            return False
        conn.execute("UPDATE stock SET qty = ? WHERE id = ?", (qty - 1, item_id))
        conn.execute("COMMIT")
        return True
    except BaseException:
        if conn.in_transaction:
            conn.execute("ROLLBACK")
        raise
```

- 6절 실험의 `BEGIN IMMEDIATE` 줄이 이 함수다. `"BEGIN IMMEDIATE"`를 `"BEGIN"`으로만 바꾼 것이 실패가 다섯 가운데 넷이던 줄이다.
- 쓰기 트랜잭션 안에서 느린 일(바깥 API 호출 · 큰 계산)을 하지 않는다. 그 동안 다른 쓰기가 전부 줄을 선다. 트랜잭션의 경계는 [24번](../24-transaction-boundaries-in-app-code/2-summary.md)과 같다.
- 읽기만 하는 트랜잭션은 `BEGIN`으로 열고 **빨리 닫는다**(4절).

### 4. 백업은 파일 복사가 아니라 엔진에게 시킨다

돌고 있는 DB의 상태는 DB 파일 하나가 아니라 DB 파일과 저널(`-journal` · `-wal`)이 함께 정한다. 문서가 드는 안전한 길은 `VACUUM INTO '파일'` · 백업 API(Python의 `Connection.backup`) · `sqlite3_rsync`(3.47.0부터)다.

(실험, 같은 환경 · `journal_mode=WAL` · 연결을 연 채 300행을 넣은 뒤, 2026-12-31)

```text
live db           : 300 rows {'app.db': 8192, 'app.db-shm': 32768, 'app.db-wal': 1248392}
cp app.db only    : (0, 'ok')
cp app.db + -wal  : (300, 'ok')
VACUUM INTO       : (300, 'ok')
Connection.backup : (300, 'ok')
```

- DB 파일만 복사하면 0행이다. 300행은 아직 WAL에만 있다. `PRAGMA integrity_check`는 `ok`라 깨졌다는 신호도 없다. 이 검사는 파일 안의 구조와 `UNIQUE` · `CHECK` · `NOT NULL` 제약을 볼 뿐 빠진 행이 있는지는 모른다.
- 늘 온전한 옛 DB가 복사되는 것도 아니다. 문서는 DB 파일을 WAL과 떼어 놓으면 커밋을 잃거나 **파일이 깨질 수 있다**고 적는다("Write-Ahead Logging" 4절). 인덱스가 있는 테이블에서 열린 읽기가 체크포인트를 반쯤에서 멈추게 한 뒤 쓰기 없이 DB 파일만 복사했더니, `integrity_check`가 `row 301 missing from index`를 줄줄이 냈다. `-wal`까지 함께 복사한 것은 `ok`였다(실험, 같은 환경).
- `-wal`을 함께 복사한 것은 이 실험에서 쓰는 쪽이 멈춰 있었기 때문에 맞았다. 복사하는 동안 쓰기가 있으면 옛 내용과 새 내용이 섞일 수 있다("How To Corrupt An SQLite Database File" 1.2절).
- 주기 · 보존 · 복원 연습은 [20번](../20-backup-and-pitr/2-summary.md)의 것이 그대로 적용된다.

### 5. 상태를 본다

```sql
PRAGMA journal_mode;                 -- delete | wal
PRAGMA busy_timeout;                 -- 이 연결이 기다리는 ms
PRAGMA wal_checkpoint(PASSIVE);      -- (막혔나, WAL의 프레임 수, 옮긴 수) — 둘째와 셋째가 벌어지면 오래된 읽기가 있다
PRAGMA integrity_check;              -- ok 가 아니면 파일이 깨졌다
```

- 파일 크기도 본다. `-wal`이 4MB쯤(페이지 4,096바이트 × 1,000)을 크게 넘어 계속 자라면 체크포인트가 막혀 있다.

## 장애 시나리오와 대처

### 1. 가끔 `database is locked`로 쓰기가 실패한다

- **현상**: 평소에는 되던 쓰기가 다른 작업이 돌 때만 실패한다.
- **보이는 형태**: `SQLITE_BUSY`. Python `sqlite3.OperationalError: database is locked`.
- **원인**: 쓰기는 한 번에 하나인데 기다리는 시간이 0이거나, 다른 쓰기 트랜잭션이 그 시간보다 오래 열려 있다. 저널 모드라면 열린 읽기 하나가 커밋을 막고 있을 수도 있다(2절 실험).
- **대처**
  - 긴급: `busy_timeout`을 쓰기 한 건보다 넉넉히 준다. 실패한 쓰기는 다시 시도한다.
  - 근본: 쓰기 트랜잭션을 짧게 한다. 여러 건은 한 트랜잭션으로 묶는다(5절 실험). 읽기와 쓰기가 섞이면 WAL 모드로 바꾼다.

### 2. 기다리게 해 두었는데도 바로 실패한다

- **현상**: `busy_timeout`을 5초로 올렸는데 `database is locked`가 기다림 없이 온다.
- **보이는 형태**: 오류까지 걸린 시간이 0ms에 가깝다. 확장 오류 코드가 `SQLITE_BUSY_SNAPSHOT`(517)일 수 있다.
- **원인**: `BEGIN`으로 열어 먼저 읽고 나중에 쓴다. 쓰기로 올리는 자리에서는 기다려도 풀리지 않으므로 SQLite가 바로 돌려준다(6절).
- **대처**: 쓸 트랜잭션은 `BEGIN IMMEDIATE`로 연다. 라이브러리가 `BEGIN`을 대신 내고 있으면 그 설정을 바꾼다(Python은 `isolation_level`). 그래도 받은 `SQLITE_BUSY_SNAPSHOT`은 트랜잭션을 되돌리고 처음부터 다시 한다 — 읽은 값이 이미 낡았다.

### 3. `-wal` 파일이 끝없이 자라고 읽기가 느려진다

- **현상**: `-wal` 파일이 DB 파일보다 훨씬 커져 있고 계속 자란다. 조회가 점점 느려진다.
- **보이는 형태**: `PRAGMA wal_checkpoint(PASSIVE)`의 둘째 값은 크고 셋째 값은 작다(4절 실험의 `(0, 7504, 3)`). `TRUNCATE`는 첫 값이 1이다.
- **원인**: 닫지 않은 읽기 트랜잭션이 있다. 커서를 끝까지 읽지 않고 둔 조회, 열어 둔 채 잊은 관리 도구의 창, 읽기가 끊이지 않는 부하(문서의 "checkpoint starvation"). 자동 체크포인트를 꺼 둔 경우도 같다.
- **대처**
  - 긴급: 오래된 읽기를 끝낸다. 그 뒤 `PRAGMA wal_checkpoint(TRUNCATE)`.
  - 근본: 읽기 트랜잭션을 짧게 하고 커서를 닫는다. 읽기가 끊이지 않는 서비스면 한가한 때에 `RESTART`나 `TRUNCATE` 체크포인트를 따로 돌린다(그 동안 읽는 쪽이 기다릴 수 있다).

### 4. 복사한 DB에 최근 데이터가 없거나 열리지 않는다

- **현상**: 밤마다 `cp`나 파일 동기화 도구로 뜬 백업을 복원했더니 최근 주문이 없다. 드물게 `database disk image is malformed`.
- **보이는 형태**: 행 수가 모자라는데 오류는 없다(적용 4의 실험: 0행 · `integrity_check`는 `ok`).
- **원인**: DB 파일만 복사했다. 커밋된 내용의 일부가 `-wal`에 있었다. 또는 체크포인트가 반쯤만 끝난 DB 파일을 WAL 없이 복사했거나, 복사 도중에 쓰기가 있어 옛 페이지와 새 페이지가 섞였다.
- **대처**: `VACUUM INTO`나 백업 API로 뜬다. 복원한 파일을 열어 행 수와 `PRAGMA integrity_check`를 확인하는 일을 백업 절차에 넣는다. 파일을 옮길 때는 연결을 모두 닫은 뒤 옮긴다.

### 5. 여러 서버가 공유 폴더의 DB 파일 하나를 함께 연다

- **현상**: 서버를 두 대로 늘리면서 DB 파일을 네트워크 파일 시스템(NFS 같은 공유 볼륨)에 올렸다. 시험에서는 잘 돌다가 운영에서 드물게 파일이 깨진다.
- **보이는 형태**: 간헐적인 `database disk image is malformed`(`SQLITE_CORRUPT`). 되풀이해 재현되지 않는다 — 문서도 이런 문제가 "자주도, 되풀이되게도" 나지 않아 초기 시험의 성공을 믿지 말라고 적는다.
- **원인**: WAL 모드는 프로세스들이 같은 기계의 공유 메모리를 봐야 하므로 문서가 네트워크 파일 시스템에서 동작하지 않는다고 적는다. 저널 모드는 파일 잠금에 기대는데, 네트워크 파일 시스템의 잠금과 sync는 구현마다 믿을 만한 정도가 다르다(문서 "SQLite Over a Network" · FAQ 5번). 잠금이 틀리면 둘이 같은 자리를 동시에 고친다.
- **대처**: DB 파일은 한 기계의 로컬 디스크에 두고, 다른 서버는 그 기계의 애플리케이션에 요청으로 접근한다. 여러 서버가 직접 써야 하면 적용 1의 첫 물음에 걸린 것이므로 서버 DB로 옮긴다.

## 핵심 문장

- 임베디드 DB는 엔진이 애플리케이션 프로세스 안에서 돌며 파일을 직접 읽고 쓴다. 서버가 없으므로 같은 파일을 여는 프로세스들이 파일 잠금으로 차례를 정한다.
- SQLite의 잠금 단위는 DB 파일 전체이고 쓰는 쪽은 한 번에 하나다. 저널 모드에서는 커밋하는 동안 읽기도 막히고, 열린 읽기가 커밋을 막는다.
- WAL 모드는 변경을 따로 된 파일에 덧붙여 읽기와 쓰기가 서로를 막지 않게 한다. 대가는 체크포인트라는 셋째 연산, 같은 기계여야 한다는 제약, 오래 열린 읽기가 WAL을 키운다는 것이다.
- 쓰기의 비용은 커밋마다의 sync다. 묶어서 커밋하면 줄고, `synchronous`로 전원 장애 때 잃어도 되는 양과 맞바꾼다.
- 읽고 고치는 트랜잭션은 `BEGIN IMMEDIATE`로 열어 시작할 때 줄을 선다. 읽다가 쓰기로 올리면, 그 사이 다른 연결이 커밋했거나 쓰는 중일 때 기다리는 시간을 줘도 바로 실패한다.
- 충분한가는 셋으로 판단한다 — 코드와 데이터가 같은 기계에 있나, 쓰기가 줄을 설 수 있나, 파일 하나로 다룰 크기인가.

## 관련 주제·근거

- 선행
  - [19-wal-and-logging](../19-wal-and-logging/2-summary.md) — WAL 규칙 · undo와 redo · group commit · 체크포인트
- 연결
  - [36-data-models-document-graph](../36-data-models-document-graph/2-summary.md) · [13-transactions-acid](../13-transactions-acid/2-summary.md) · [14-isolation-levels-and-anomalies](../14-isolation-levels-and-anomalies/2-summary.md) · [15-two-phase-locking-and-deadlock](../15-two-phase-locking-and-deadlock/2-summary.md) · [16-mvcc](../16-mvcc/2-summary.md)
  - [20-backup-and-pitr](../20-backup-and-pitr/2-summary.md) · [21-connection-pooling](../21-connection-pooling/2-summary.md) · [24-transaction-boundaries-in-app-code](../24-transaction-boundaries-in-app-code/2-summary.md) · [32-replication-leader-follower](../32-replication-leader-follower/2-summary.md) · [37-row-vs-column-storage](../37-row-vs-column-storage/2-summary.md)
  - [59-conceptual-modeling-and-er-to-schema](../59-conceptual-modeling-and-er-to-schema/2-summary.md) — SQLite의 외래 키 검사 · [62-cloud-native-database-architecture](../62-cloud-native-database-architecture/2-summary.md) — 다른 뜻의 서버리스
  - [os/24-fsync-and-durability](../../os/24-fsync-and-durability/2-summary.md) · [os/23-crash-consistency-and-journaling](../../os/23-crash-consistency-and-journaling/2-summary.md) · [os/14-mmap-and-page-cache](../../os/14-mmap-and-page-cache/2-summary.md) · [os/30-ipc](../../os/30-ipc/2-summary.md) · [os/16-locks-and-spinlocks](../../os/16-locks-and-spinlocks/2-summary.md) · [os/19-deadlock](../../os/19-deadlock/2-summary.md)
  - [data-structure/15-b-tree](../../data-structure/15-b-tree/2-summary.md) · [08-btree-indexes](../08-btree-indexes/2-summary.md)
- SQLite 문서(2026-12-31에 열어 확인. 첫 쪽의 최신 판은 3.55.0, 2026-12-07)
  - Appropriate Uses For SQLite — `fopen()`과의 견줌 · 맞는 자리와 안 맞는 자리 · 점검표 · 하루 10만 번 · 281TB <https://www.sqlite.org/whentouse.html>
  - SQLite Is Serverless — 두 뜻의 서버리스 · 서버가 없어 잃는 것 <https://www.sqlite.org/serverless.html>
  - File Locking And Concurrency In SQLite Version 3 — 3절(다섯 상태) · 4절(hot journal) · 5절(쓰는 차례 · 커밋의 순간 · writer starvation) <https://www.sqlite.org/lockingv3.html>
  - Write-Ahead Logging — 1절(장단점) · 2절(동작 · end mark · wal-index · 체크포인트) · 3절(자동 체크포인트 1,000페이지 · 방식 · 모드가 파일에 남음) · 4절(WAL 파일 · 떼어 놓으면 잃거나 깨짐) · 6절(WAL이 커지는 경우) · 7절(`-shm`은 `mmap`한 파일) · 11절(WAL-reset 버그) <https://www.sqlite.org/wal.html>
  - Atomic Commit In SQLite — 3.7절 · 6.2절(저널을 두 번 sync) · 6.3절(cache spill) · 7.5절(sync 하나를 줄이는 파일 시스템) <https://www.sqlite.org/atomiccommit.html>
  - WAL-mode File Format — wal-index의 해시 표 <https://www.sqlite.org/walformat.html>
  - Database File Format — WAL 파일의 머리 32바이트 · 프레임 머리 24바이트 <https://www.sqlite.org/fileformat2.html>
  - Transaction — 2.1절(읽기 · 쓰기 트랜잭션과 올리기) · 2.2절(`DEFERRED` · `IMMEDIATE` · `EXCLUSIVE`) <https://www.sqlite.org/lang_transaction.html>
  - Isolation In SQLite — 직렬화 가능 · WAL 모드의 스냅샷 격리 · `SQLITE_BUSY_SNAPSHOT`의 예 <https://www.sqlite.org/isolation.html>
  - Result and Error Codes — `SQLITE_BUSY`(5) · `SQLITE_BUSY_SNAPSHOT`(517) <https://www.sqlite.org/rescode.html>
  - `sqlite3_busy_handler` · `sqlite3_busy_timeout` — 기본은 처리기 없음 · 교착이 될 수 있으면 부르지 않는다 <https://www.sqlite.org/c3ref/busy_handler.html> · <https://www.sqlite.org/c3ref/busy_timeout.html>
  - PRAGMA — `journal_mode` · `synchronous` · `busy_timeout` · `wal_autocheckpoint` · `wal_checkpoint` · `page_size` <https://www.sqlite.org/pragma.html>
  - How To Corrupt An SQLite Database File — 1.2절(트랜잭션 중의 복사와 안전한 백업 셋) · 1.3 ~ 1.4절(저널과 DB 파일을 떼어 놓기) · 2.1절(잠금이 틀린 파일 시스템) <https://www.sqlite.org/howtocorrupt.html>
  - SQLite Over a Network · FAQ 5번 — 네트워크 파일 시스템의 잠금과 sync <https://www.sqlite.org/useovernet.html> · <https://www.sqlite.org/faq.html>
  - VACUUM(`VACUUM INTO`) · SQLite Backup API <https://www.sqlite.org/lang_vacuum.html> · <https://www.sqlite.org/backup.html>
- 그 밖의 문서(2026-12-31에 열어 확인)
  - DuckDB "Why DuckDB" · 2.0 문서 "Concurrency" — 프로세스 안에서 도는 분석용 엔진 · 읽고 쓰는 프로세스는 하나 <https://duckdb.org/why_duckdb> · <https://duckdb.org/docs/2.0/connect/concurrency.html>
  - Python 3.12 `sqlite3` — `connect`의 `timeout=5.0` · `isolation_level` · `Connection.backup` <https://docs.python.org/3.12/library/sqlite3.html>
- 실험(2026-12-31, SQLite 3.45.1 · Python 3.12.3 `sqlite3` 모듈 · Ubuntu 24.04 x86_64 · Linux 7.0 · ext4 · NVMe SSD · 24코어)
  - 연결 셋으로 같은 차례를 저널 모드와 WAL 모드에서(`busy_timeout=0`) — 출력은 원출력에서 줄을 골라 실었다
  - 읽기 트랜잭션을 연 채 · 열지 않은 채 6,000건을 커밋하며 `-wal`의 크기와 `wal_checkpoint`의 반환값
  - 모드와 `synchronous`의 조합 여섯에서 1,000행을 넣으며 `strace -f -e trace=fsync,fdatasync`로 센 호출 수와 걸린 시간
  - 스레드 8개 × 500번의 "읽고 1 줄여 쓰기"를 `BEGIN`과 `BEGIN IMMEDIATE`로(여섯 번씩), 같은 것을 프로세스 8개로(세 번씩), 쓰기가 0.5초 걸리는 동안의 `BEGIN IMMEDIATE`를 `busy_timeout` 0초와 3초로
  - 연결을 연 채 DB 파일만 복사 · `-wal`까지 복사 · `VACUUM INTO` · `Connection.backup`의 행 수와 `integrity_check`, 체크포인트가 반쯤 끝난 DB 파일만 복사한 것의 `integrity_check`
  - 5절과 6절의 두 표는 여러 번 돌린 출력에서 값을 옮겨 적은 것이다
  - 돌리지 않은 것: 전원 장애와 OS 크래시(`synchronous` 값에 따른 유실은 문서의 설명이다) · 네트워크 파일 시스템 위의 SQLite · 잠금 상태를 보인 두 실험의 연결 셋은 한 프로세스 안의 것이다(프로세스를 나눠 돌린 것은 재고 실험뿐) · DuckDB · 3.45.1보다 새 판의 동작
