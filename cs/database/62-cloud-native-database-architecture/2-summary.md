# database/62-cloud-native-database-architecture — 클라우드 네이티브 DB의 구조: 저장과 컴퓨트를 나누고 로그를 저장소로 보낸다 — 정리 (힌트)

## 해결하는 문제

DB 서버 한 대는 쿼리를 실행하는 일과 데이터를 보관하는 일을 한 몸으로 한다. 클라우드에서는 이 한 몸이 여러 군데서 걸린다.

```text
  한 몸인 DB 인스턴스                         클라우드에서 생기는 일
  ┌───────────────────────────┐
  │ SQL · 트랜잭션 · 버퍼 캐시   │   인스턴스가 죽는다       -> 디스크가 그 안에 있으면 데이터도 못 쓴다
  │ WAL · 데이터 파일 · 복구    │   CPU만 더 필요하다       -> 디스크까지 든 큰 서버로 옮긴다
  └───────────────────────────┘   읽기 복제본을 하나 더    -> 데이터 전체를 한 벌 더 복사한다
                                  밤에는 아무도 안 쓴다    -> 따로 끄고 켜야 하고, 꺼진 동안의 연결은 실패한다
```

- 그래서 디스크를 인스턴스 밖의 네트워크 저장소로 뺀다. 그런데 DB는 변경 하나에 여러 가지를 쓴다. 로그도 쓰고, 고친 페이지도 쓰고, 찢어진 페이지에 대비한 사본도 쓴다([19번](../19-wal-and-logging/2-summary.md) 5절). 저장소가 네트워크 건너에 있고 여러 벌로 복제되면 이 쓰기가 전부 네트워크를 건넌다. 병목이 디스크에서 네트워크로 옮겨 간다(Aurora 2017 논문 1절).

쉬운 예: 가게 주인이 금고와 장부를 가게 안에 둔다. 가게가 불이 나면 장부도 탄다. 가게를 넓히려면 금고째 이사해야 한다. 그래서 금고를 은행에 맡긴다. 그런데 거래 한 건마다 장부 책 전체를 은행으로 실어 보내면 길이 막힌다. 거래 전표만 보내고, 은행이 전표를 모아 장부를 만들어 두게 한다.

똑같은 구조다.\
DB 인스턴스(가게)는 쿼리만 실행하고, 데이터는 따로 떨어진 저장 계층(은행)이 맡는다. 인스턴스는 페이지(장부)를 보내지 않고 **로그 레코드(전표)만** 보낸다. 저장 계층이 그 로그로 페이지를 만든다. 이것이 "로그가 곧 DB"라는 말의 뜻이다.

실무 예:
- 개발용 DB를 밤새 꺼 두는 설정으로 바꿨더니 아침 첫 요청이 연결 타임아웃으로 실패한다.
- 운영 DB와 같은 데이터가 든 시험용 DB를 몇 초 만에 받았는데 저장 요금은 거의 늘지 않는다.

이 주제의 자리: [19번](../19-wal-and-logging/2-summary.md)이 "커밋은 로그가 디스크에 닿는 것이고 페이지는 나중에 써도 된다"를 세웠고, [32번](../32-replication-leader-follower/2-summary.md)이 로그를 다른 서버로 보내는 복제를 다뤘다. [55번](../55-distributed-databases/2-summary.md)은 계산 노드와 저장 계층을 나눈 shared-disk 구조를 그림 한 장으로 소개했다. 이 글은 그 구조의 안쪽을 본다 — 로그를 저장소가 처리하게 하면 커밋 · 읽기 · 복구 · 복제본이 어떻게 달라지는가. 그 위에 서는 것이 컴퓨트를 0까지 줄이는 서버리스 DB이고, 그 대가인 깨어나는 시간과 식은 캐시는 [reliability/42번](../../reliability/42-cold-start-and-scale-from-zero/2-summary.md)의 콜드 스타트와 같은 문제다. 제품이 나온 차례는 변천사 글(`history/database/05-특화-현대-DB`)에 있다.

> 제품 한정: 구조의 설명은 Amazon Aurora의 논문(SIGMOD 2017)과 AWS · Neon의 문서(2026-12-31에 연 것)를 따른다. 이 PC에서 돌린 것은 PostgreSQL 19.0과 작은 모형뿐이고, 두 서비스에서 직접 잰 값은 없다.

## 동작·원리

### 1. 무엇을 나누나 — 인스턴스의 수명과 데이터의 수명

```text
  한 몸                         나눈 구조
  ┌──────────────┐             ┌────────────┐ ┌────────────┐
  │ SQL          │             │ SQL        │ │ SQL        │   컴퓨트 노드: 쿼리 · 트랜잭션 · 락 · 버퍼 캐시
  │ 트랜잭션 · 락  │             │ 트랜잭션    │ │ (읽기 전용) │   죽어도 · 꺼도 · 바꿔도 데이터는 그대로
  │ 버퍼 캐시     │             │ 버퍼 캐시   │ │ 버퍼 캐시   │
  │ ──────────── │             └─────┬──────┘ └─────┬──────┘
  │ 로그 · 저장   │                   │ 로그 레코드     │ 페이지 읽기
  │ 복구 · 백업   │             ┌─────▼──────────────▼──────┐
  └──────────────┘             │ 저장 계층: 로그 받기 · 페이지 │   여러 가용 영역에 복제, 여러 DB가 함께 씀
                               │ 만들기 · 복구 · 백업         │
                               └───────────────────────────┘
```

- *컴퓨트 노드(compute node)*: 쿼리를 실행하는 DB 인스턴스. 55번의 "계산 노드"와 같은 말이다. 내구성 있는 상태를 갖지 않는다.
- *저장 계층*: 로그와 페이지를 보관하는 따로 된 서비스. 한 DB만의 것이 아니라 여러 DB가 함께 쓰는 서버 무리다(multi-tenant).
- 나누는 까닭을 논문은 한 문장으로 적는다. "Instance lifetime does not correlate well with storage lifetime." 인스턴스는 죽고, 고객이 끄고, 부하에 따라 크기를 바꾼다. 데이터는 그 사이에도 남아 있어야 한다(2.1절).
- Aurora에서 인스턴스에 남는 것은 쿼리 처리기 · 트랜잭션 · 락 · 버퍼 캐시 · 접근 방법 · undo 관리다. 저장 서비스로 넘어간 것은 redo 로깅 · 내구성 있는 저장 · 크래시 복구 · 백업과 복원이다(1절). 논문은 넘긴 부분을 전통적인 DB의 "lower quarter"라 부른다.
  - 흔한 오해: 저장을 나누면 쓰기도 여러 노드로 나뉜다 — 아니다. 이 글의 구조에서 쓰는 노드는 하나다. 쓰기를 여러 노드로 나누는 것은 55번의 분산 DB다.

### 2. 나누면 네트워크가 병목이 된다 — 그래서 페이지를 보내지 않는다

```text
  네트워크 저장소 위의 MySQL + 다른 AZ의 대기 인스턴스(논문 그림 2)
    쓰는 것: redo 로그 · binlog · 고친 데이터 페이지 · 이중 쓰기(double-write) · 메타데이터 파일
    차례:   ① 저장소 -> ② 그 미러 -> ③ 대기 인스턴스로 동기 미러링 -> ④ 대기 쪽 저장소 -> ⑤ 그 미러
            ①③⑤가 차례로 · 동기로 일어난다 -> 지연이 더해지고, 가장 느린 하나를 기다린다

  Aurora(논문 그림 3)
    네트워크를 건너는 쓰기: redo 로그 레코드뿐 -> 여섯 벌에 한꺼번에 보내고 넷의 응답만 기다린다
```

- *AZ(Availability Zone, 가용 영역)*: 한 리전 안에서 전원 · 네트워크 · 배포 · 침수 같은 고장이 서로 번지지 않게 떼어 놓은 구역. 영역끼리는 지연이 작은 링크로 이어져 있다(2.1절).
- 전통적인 구성이 나쁜 까닭은 둘이다. **어떻게** 쓰느냐(차례로, 동기로)와 **무엇을** 쓰느냐(같은 정보를 여러 꼴로)다(3.1절).
- Aurora에서는 "the only writes that cross the network are redo log records"다. 백그라운드 쓰기든 체크포인트든 캐시에서 쫓아낼 때든, DB 계층은 페이지를 쓰지 않는다(3.2절).
- 논문의 측정(3.2절 표 1 — SysBench 쓰기 전용, 100GB, 30분, r3.8xlarge)은 아래와 같다. 여섯 벌로 불려 보내는데도 트랜잭션마다의 I/O가 7.7배 적었다. 내가 돌린 값이 아니라 논문의 값이다.

| 구성 | 30분 동안의 트랜잭션 | 트랜잭션마다의 I/O |
|---|---|---|
| 미러링한 MySQL | 780,000 | 7.4 |
| Aurora(복제본 포함) | 27,378,000 | 0.95 |

### 실험: 같은 변경을 로그 레코드로 쓸 때와 페이지째 쓸 때

"무엇을 쓰느냐"의 크기를 PostgreSQL에서 쟀다. 20만 행(힙 8,696페이지, `fillfactor = 70`이라 새 행 버전이 같은 페이지에 들어간다)의 테이블에서 서로 다른 페이지에 있는 2,000행을 한 문장으로 고치고, 그 문장이 만든 WAL을 `EXPLAIN (ANALYZE, WAL)`로 봤다. 문장 앞에는 매번 `CHECKPOINT`를 했다.

(실험, PostgreSQL 19.0 PGDG 꾸러미 · Ubuntu 24.04 x86_64 · 유닉스 소켓, 2026-12-31 — 원출력에서 줄을 골라 실었다)

```text
UPDATE acct SET bal = bal + 1 WHERE id % 100 = 0;      -- 2,000행, 페이지마다 한 행

full_page_writes = on   WAL: records=2000 fpi=2001 bytes=11912245 fpi bytes=11766240
                        이어진 CHECKPOINT 가 데이터 파일에 쓴 페이지: 2002
full_page_writes = off  WAL: records=2000 bytes=158000
```

- 변경 그 자체를 적은 레코드는 2,000개에 158,000바이트다(레코드 하나에 79바이트).
- 기본 설정에서는 같은 문장이 11,912,245바이트를 만든다. 약 75배다. 그 가운데 11,766,240바이트(98.8%)가 페이지 전체 이미지(`fpi`)다. 체크포인트 뒤에 페이지를 처음 고칠 때 찢어진 페이지에 대비해 페이지를 통째로 로그에 넣기 때문이다(PostgreSQL 19 문서 `full_page_writes`).
- 그 뒤의 체크포인트는 고친 페이지 2,002장을 데이터 파일에 또 쓴다. 8,192바이트씩이면 약 16.4MB다(직접 계산).
- 이 PC에서는 이 바이트가 한 디스크로 간다. 저장소가 네트워크 건너에 여섯 벌로 있으면 이 바이트가 그 수만큼 네트워크를 건넌다. 레코드만 보내면 건너는 것은 첫 줄의 158,000바이트 쪽이다.
- `full_page_writes = off`는 크기를 보려고 끈 것이다. 문서는 끄면 장애 뒤에 복구할 수 없거나 조용한 손상이 생길 수 있다고 적는다. 운영에서 끄라는 뜻이 아니다.

### 3. 로그가 곧 DB — 저장 노드가 페이지를 만든다

```text
  저장 노드 하나가 하는 일(논문 그림 4)
   ① 레코드를 받아 메모리 큐에 넣는다        ┐ 쓰기 요청이 기다리는 것은 여기까지
   ② 디스크에 적고 응답한다                 ┘
   ③ 레코드를 정리하고 빠진 번호를 찾는다
   ④ 같은 묶음의 다른 노드와 주고받아 빠진 것을 메운다(gossip)
   ⑤ 레코드를 접어 새 페이지를 만든다(coalesce)
   ⑥ 로그와 페이지를 주기적으로 객체 저장소(S3)로 보낸다
   ⑦ 옛 판을 주기적으로 지운다   ⑧ 페이지의 CRC를 주기적으로 검사한다
```

- 페이지를 만드는 로그 적용기(log applicator)가 DB에서 저장 계층으로 옮겨 갔다. 저장 노드는 페이지를 백그라운드에서, 또는 읽기 요청이 왔을 때 만든다(3.2절).
- 페이지를 처음부터의 모든 변경으로 매번 다시 만들면 너무 비싸다. 그래서 백그라운드에서 계속 만들어 둔다. 논문의 표현으로는 엔진이 보기에 "the log is the database"이고, 저장소가 만들어 둔 페이지는 "simply a cache of log applications"다. 만들어 두기는 맞는 결과를 내는 데에는 없어도 된다(3.2절).
- 체크포인트와의 차이: 체크포인트는 redo 로그 **전체**의 길이에 따라 돈다. 페이지 만들기는 **그 페이지**에 쌓인 변경의 길이에 따라 돈다. 변경이 길게 쌓인 페이지만 다시 만든다(3.2절).
- 백그라운드 일의 양은 앞쪽 부하와 반대로 움직이게 한다. 저장 노드가 쓰기를 받느라 바쁘면 옛 판 지우기를 미룬다. 전통적인 DB에서는 쓰기가 몰릴수록 체크포인트와 페이지 쓰기도 함께 는다(3.3절).
- Neon의 구조도 같은 꼴이고 일을 셋으로 더 나눴다(Neon 문서 "The lakebase architecture").
  - *safekeeper*: WAL을 여러 대에 복제해 받아 두는 서비스. 트랜잭션은 safekeeper의 쿼럼이 WAL을 받았다고 답하면 커밋된 것이다(Paxos).
  - *pageserver*: WAL을 페이지로 바꾸는 서비스. 컴퓨트 노드가 "이 LSN 때의 이 페이지"를 달라고 하면, 만들어 둔 것이 있으면 주고 없으면 기준 페이지에 WAL을 그 LSN까지 적용해 만든다. 컴퓨트 노드는 메모리와 로컬 NVMe 캐시를 먼저 보고, 둘 다 없을 때만 요청한다.
  - 객체 저장소: 오래된 내역을 고칠 수 없는 파일로 보관한다. 쿼리의 경로에는 없고 pageserver만 읽는다.
- Neon의 pageserver는 받은 WAL을 페이지별로 모아 *레이어 파일*에 적는다. 파일은 두 가지다. 어느 LSN 때의 키 범위를 통째로 담은 이미지 파일과, 어느 LSN 범위의 WAL 레코드(나 페이지 이미지)를 담은 델타 파일이다. 파일은 만든 뒤에 고치지 않는다(저장소 `neondatabase/neon`의 `docs/pageserver-storage.md` · `docs/glossary.md`).

### 실험: 레코드만 받는 저장 노드의 모형

저장 노드를 40줄쯤의 Python으로 흉내 냈다. 쓰기는 `(LSN, 페이지, 키, 값)` 레코드를 덧붙이기만 하고, 읽기 `get_page(페이지, LSN)`이 기준 이미지에 그 LSN까지의 레코드를 적용해 페이지를 만든다. 실제 서비스의 코드가 아니라 원리를 보는 모형이다.

```python
def get_page(self, page, lsn):                    # 읽기: "이 LSN 때의 이 페이지"
    base_lsn, image = self.base.get(page, (0, {}))
    assert base_lsn <= lsn, "그 시점의 레코드는 이미 접혀 사라졌다"
    image = dict(image)
    for rec_lsn, key, value in self.log.get(page, []):
        if base_lsn < rec_lsn <= lsn:
            image[key] = value
            self.applied += 1
    return image
```

두 계좌의 잔액을 다섯 번씩 고쳐 레코드 10개(LSN 1부터 10)를 보낸 뒤 읽었다.

(실험, Python 3.12.3 · 직접 쓴 모형, 2026-12-31)

```text
받은 것: 레코드 10 개 · 페이지 이미지 0개
LSN 10의 P7: {'kim': 500, 'lee': 500} · 적용한 레코드 10
LSN  4의 P7: {'kim': 200, 'lee': 200} · 적용한 레코드 4
접은 뒤 LSN 10의 P7: {'kim': 500, 'lee': 500} · 적용한 레코드 2
접은 뒤 LSN 4의 P7: 거절 — 그 시점의 레코드는 이미 접혀 사라졌다
가지의 P7: {'kim': -1, 'lee': 400} · 가지가 따로 가진 것: 레코드 1 개
부모의 P7: {'kim': 500, 'lee': 500}
```

- 저장 노드는 페이지를 한 장도 받지 않았는데 페이지를 내준다. 로그만 있으면 페이지는 다시 만들 수 있는 것이다.
- LSN을 주면 **그때의** 페이지가 나온다. 과거 시점의 읽기와 복원이 따로 된 기능이 아니라 읽기의 인자 하나다.
- LSN 8까지 접어 두면 최신 페이지를 만드는 데 적용할 레코드가 10개에서 2개로 준다. 대신 접은 지점보다 앞의 시점은 못 만든다. 어디까지 접어도 되는지는 "아직 그 시점을 읽을 쪽이 있는가"가 정한다(5절의 PGMRPL, 서비스의 보존 기간).
- 가지는 부모의 LSN 8 때의 상태를 가리키고 제 변경 1개만 따로 갖는다. 부모의 페이지는 바뀌지 않는다(6절).

### 4. 여섯 벌과 쿼럼 — AZ 하나와 노드 하나를 견딘다

- 쿼럼의 두 규칙은 [distributed/09번](../../distributed/09-quorums/2-summary.md)의 것이다. 사본 V개에서 읽기 쿼럼 Vr과 쓰기 쿼럼 Vw가 `Vr + Vw > V`이고 `Vw > V/2`다(2.1절).
- 흔한 구성은 AZ마다 한 벌씩 세 벌에 2/3 쿼럼이다. 논문은 이것이 모자란다고 본다. 큰 저장 무리에서는 어느 순간에나 몇 개의 디스크와 노드가 고장 나 고쳐지는 중이다. 그때 AZ 하나가 통째로 나가면 그 AZ의 사본과 고쳐지던 사본, 두 벌을 한꺼번에 잃는다. 노드의 고장은 서로 무관해도 AZ의 고장은 그 안의 모든 노드에 **함께** 온다(2.1절).
- Aurora가 고른 목표는 둘이다. (a) AZ 하나와 노드 하나를 더 잃어도(AZ+1) 데이터를 잃지 않는다 (b) AZ 하나를 잃어도 쓰기가 된다. 그래서 세 AZ에 두 벌씩 여섯 벌을 두고 쓰기 쿼럼 4/6 · 읽기 쿼럼 3/6을 쓴다. 읽기 쿼럼이 남아 있으면 사본을 더 만들어 쓰기 쿼럼을 다시 세울 수 있다(2.1절).
- 볼륨은 10GB짜리 *세그먼트*로 잘려 있고, 세그먼트 여섯 벌이 한 묶음(Protection Group)이다. 잘게 자른 까닭은 고치는 시간을 줄이려는 것이다. 10GB 세그먼트는 10Gbps 링크에서 10초에 다시 만든다. 쿼럼을 잃으려면 같은 10초 안에 고장 둘과 다른 AZ의 장애가 겹쳐야 한다(2.2절).

### 실험: 고장 조합을 전부 세어 보기

두 구성에서 노드가 k개 고장 나는 모든 조합을 Python으로 세고, AZ 단위의 고장 둘을 따로 봤다.

(실험, Python 3.12.3 · 직접 쓴 계산, 2026-12-31)

```text
AZ마다 1개씩 3벌: V=3 Vw=2 Vr=2
  노드 1개 고장(3가지): 쓰기 가능 3 · 읽기 가능 3
  노드 2개 고장(3가지): 쓰기 가능 0 · 읽기 가능 0
  AZ 하나 전체 고장: 남은 2 -> 쓰기 가능 · 읽기 가능
  AZ 하나 + 노드 하나: 남은 1 -> 쓰기 불가 · 읽기 불가
AZ마다 2개씩 6벌: V=6 Vw=4 Vr=3
  노드 1개 고장(6가지): 쓰기 가능 6 · 읽기 가능 6
  노드 2개 고장(15가지): 쓰기 가능 15 · 읽기 가능 15
  노드 3개 고장(20가지): 쓰기 가능 0 · 읽기 가능 20
  노드 4개 고장(15가지): 쓰기 가능 0 · 읽기 가능 0
  AZ 하나 전체 고장: 남은 4 -> 쓰기 가능 · 읽기 가능
  AZ 하나 + 노드 하나: 남은 3 -> 쓰기 불가 · 읽기 가능
```

- 세 벌은 "AZ 하나 + 노드 하나"에서 읽기 쿼럼까지 잃는다. 남은 한 벌이 최신인지 확인할 길이 없다.
- 여섯 벌은 같은 고장에서 쓰기는 멈추지만 읽기 쿼럼 3이 남는다. 데이터를 잃지 않았으므로 사본을 다시 만들어 쓰기를 되살릴 수 있다.

### 5. 커밋 · 읽기 · 복구 — 합의 왕복 없이

```text
  LSN ──────────────────────────────────────────────────────────>
       [쓰기 쿼럼에 굳음 ─────────── VDL]····· 보냈지만 아직 응답을 기다리는 레코드
                                      ▲
            커밋 LSN ≤ VDL 인 트랜잭션에만 "커밋됐다"고 답한다
```

- *VDL(Volume Durable LSN)*: 굳었다고 치는 지점. 로그가 빠짐없이 모인 구간 안에서, 미니 트랜잭션이 끝나는 가장 큰 LSN이다. 1007까지 다 모였어도 끝나는 지점이 900 · 1000 · 1100이면 VDL은 1000이다(4.1절의 예).
  - *미니 트랜잭션*: 한 덩어리로 적용해야 하는 이어진 로그 레코드의 묶음. 트랜잭션 하나가 여러 미니 트랜잭션으로 나뉜다.
- DB는 레코드 묶음마다 쓰기 쿼럼의 응답을 받으며 이 값을 앞으로 민다(4.1절 · 4.2.1절). LSN의 정의는 [42번](../42-recovery-aries-checkpoints/2-summary.md) 1절에 있다.
- **커밋**: 커밋을 맡은 스레드는 트랜잭션의 커밋 LSN을 대기 목록에 적어 두고 다른 일을 한다. VDL이 그 커밋 LSN 이상이 되면 따로 있는 스레드가 클라이언트에 응답한다. WAL 규칙(19번)과 같은 약속인데, "로컬 디스크에 닿았다"가 "쓰기 쿼럼에 닿았다"로 바뀌었다(4.2.2절).
- **읽기**: 페이지는 버퍼 캐시에서 준다. 캐시에 없을 때만 저장소에 요청한다. 이때 읽기 쿼럼을 모으지 않는다. DB는 자기가 보낸 레코드와 받은 응답을 알고 있어, 요청 시점의 VDL(read-point)까지 다 받은 세그먼트 하나를 골라 그 시점의 페이지를 달라고 한다(4.2.3절).
- **캐시에서 쫓아내기**: 전통적인 DB는 고친 페이지를 쫓아내기 전에 디스크에 쓴다([07번](../07-buffer-pool/2-summary.md) 3절). Aurora는 쓰지 않고 버린다. 대신 쫓아낼 수 있는 페이지를 페이지 LSN과 VDL의 비교로 제한한다. 지키려는 것은 둘이다. 그 페이지의 변경이 모두 로그에 굳었을 것, 그리고 캐시에 없을 때 지금의 VDL 시점으로 요청하면 굳은 최신 판이 올 것(4.2.3절).
- **옛 레코드 지우기**: DB는 진행 중인 읽기들의 가장 낮은 read-point를 묶음마다 계산해 저장 노드에 알린다(PGMRPL). 그보다 낮은 시점의 페이지 요청은 오지 않는다는 약속이다. 저장 노드는 그 아래의 레코드를 접어 페이지로 만들고 레코드를 지운다(4.2.3절).
- **역압**: LSN은 VDL보다 정해진 값(LAL, 논문 때 1,000만) 넘게 앞서 나가지 못한다. 저장소나 네트워크가 못 따라오면 쓰기가 늦춰진다(4.2.1절).
- **복구**: 전통적인 DB는 재시작하면 마지막 체크포인트부터 redo 로그를 다시 적용한 뒤에 문을 연다(42번). Aurora에서는 redo 적용이 저장 계층에서 늘 돌고 있어 시작할 때 할 일이 없다. 다시 뜬 DB는 묶음마다 읽기 쿼럼에 물어 VDL을 다시 세우고 그 뒤의 레코드를 잘라 낸다. 끝나지 않은 트랜잭션의 undo는 문을 연 뒤에 한다. 논문은 초당 10만 건 넘게 쓰던 중에 죽어도 대개 10초 안에 복구된다고 적는다(3.2절 · 4.3절).
- 2PC 같은 여러 단계의 동기 프로토콜을 쓰지 않는 까닭: 쓰는 노드가 하나이고 LSN을 그 노드가 매기므로, "어디까지 굳었나"라는 지점 하나만 앞으로 밀면 된다(4.1절). Neon은 이 자리에 Paxos로 묶인 safekeeper를 둔다.

### 6. 읽기 복제본과 가지 — 데이터를 복사하지 않는다

- **복제본**: Aurora는 쓰기 인스턴스 하나와 읽기 복제본 15개까지가 같은 볼륨을 함께 쓴다. 복제본을 더해도 저장 공간과 디스크 쓰기가 늘지 않는다(4.2.4절). 32번의 복제본이 데이터 한 벌을 통째로 갖는 것과 다르다.
- 쓰기 인스턴스는 저장소로 보내는 로그를 복제본에도 보낸다. 복제본은 레코드가 가리키는 페이지가 **제 버퍼 캐시에 있으면** 적용하고 없으면 버린다. 없는 페이지는 나중에 저장소에서 읽으면 된다. 복제본은 VDL 이하의 레코드만, 미니 트랜잭션 단위로 적용한다(4.2.4절).
- 지연은 논문에서 "20 ms or less", 지금의 문서에서 "usually much less than 100 milliseconds"다. 문서는 쓰기가 몰리면 지연이 는다고 덧붙인다. 0이 아니므로 32번의 "방금 쓴 글이 안 보인다"는 여기서도 생긴다.
- 장애 조치: 복제본은 이미 같은 볼륨을 보고 있다. 승격할 때 데이터를 따라잡을 일이 없다. 논문은 이를 "failovers to replicas without loss of data"라 적는다(초록). 승격하는 동안 쓰기 인스턴스로의 요청은 잠깐 예외로 실패한다(AWS 문서 "Replication with Amazon Aurora").
- **가지와 복제(clone)**: 페이지가 "어느 LSN 때의 판"으로 불리므로, 새 DB는 기존 내역의 한 지점을 가리키기만 하면 된다. 그 뒤에 바뀐 것만 따로 쌓는다([os/05번](../../os/05-fork-exec-wait/2-summary.md)의 copy-on-write와 같은 발상이다).
  - Neon의 *가지(branch)*: "A branch is a copy-on-write clone of your data." 지금이나 과거의 상태에서 만들 수 있고, 가지에 쓴 것은 델타로 저장된다. 만드는 일이 부모에 부하를 주지 않는다(Neon 문서 "Branching").
  - 과거의 한 시점에서 가지를 만들거나 그 시점으로 되돌리려면 그때까지의 변경 내역이 남아 있어야 한다. Neon은 내역을 얼마나 오래 둘지를 프로젝트의 설정(history window)으로 두고, 그 기간 안의 시점으로만 되돌릴 수 있다. 기간을 늘리면 저장 비용이 는다(같은 문서).
  - Aurora의 clone: copy-on-write로 만든다. 처음에는 추가 공간이 거의 들지 않고, 원본이나 복제 쪽에서 데이터가 바뀔 때만 공간이 더 잡힌다(AWS 문서 "Cloning a volume").

### 7. 서버리스 — 컴퓨트를 0까지 줄인다

```text
  부하    ▁▂▅▇▅▂▁▁▁▁▁▁▁▁▁▁▁▂▅
  컴퓨트  ▁▂▅▇▅▂▁▁____________▁▂▅       ____ = 0 (정지). 저장 계층은 그대로 있다
                  │← 정해진 시간 동안 쓰이지 않음 →│← 첫 연결이 깨운다
```

- 컴퓨트 노드에 내구성 있는 상태가 없으니 크기를 바꾸거나 꺼도 데이터는 안전하다. 서버리스 DB는 이 성질 위에 선다. 줄고 느는 것은 컴퓨트이고, 저장 요금은 꺼져 있는 동안에도 나온다(AWS 문서 "How Aurora serverless works" · 자동 일시 정지 문서).
- 두 서비스의 문서가 적는 값은 아래와 같다(2026-12-31에 연 문서). 문서의 값이고 내가 잰 값이 아니다.

| 항목 | Aurora serverless | Neon |
|---|---|---|
| 크기의 단위 | ACU — 메모리 약 2GiB와 그에 맞는 CPU · 네트워크 | CU — 문서의 예는 2 CU가 RAM 8GB |
| 범위 | 0–384 ACU(엔진과 플랫폼 판에 따라 다르다) | 자동 조절의 폭은 최대와 최소의 차 8 CU까지 |
| 0으로 가는 조건 | 최소를 0 ACU로 두고, 사용자 연결이 없는 채 기본 300초(5분, 최대 86,400초) | 돌고 있는 쿼리가 없는 채 5분(무료 요금제는 고정, 16 CU 이하만) |
| 깨어나는 시간 | 대략 15초, 24시간 넘게 멈춰 있었으면 30초 이상일 수 있다 | 몇백 밀리초, 7일 넘게 쉬었으면 조금 더 |

- 깨어난 뒤에도 대가가 남는다.
  - 버퍼 캐시가 비어 있다. Neon 문서는 깨어난 뒤 메모리 버퍼가 식어 있어 처음 쿼리가 더 걸릴 수 있다고 적는다. AWS 문서는 최소 용량을 "일하는 데이터가 버퍼 풀에 들어가는 크기"로 두라고 권한다. 그래야 한가할 때 버퍼 풀의 내용이 버려지지 않는다.
  - Aurora serverless 인스턴스는 깨어날 때 **작은 용량에서 시작해** 늘어난다. 멈추기 직전의 용량이 컸어도 그렇다(자동 일시 정지 문서).
  - Neon에서는 세션에 붙은 것이 사라진다. 멈출 때 놀고 있는 연결을 닫기 때문이다. 세션 매개변수 · 임시 테이블 · prepared statement · advisory lock · `LISTEN`이다(Neon 문서 "Compute lifecycle").
- 0으로 가지 못하게 막는 것은 서비스마다 다르다.
  - Aurora serverless: 열려 있는 사용자 연결 하나면 된다. 쿼리를 돌리지 않는 연결도 그렇다. RDS Proxy가 붙은 클러스터, 논리 복제나 binlog 복제를 켠 클러스터의 쓰기 인스턴스도 멈추지 않는다(자동 일시 정지 문서).
  - Neon: 돌고 있는 쿼리다. 놀고 있기만 한 연결은 막지 못하고 닫힌다. 트랜잭션을 연 채 놀고 있는 연결(idle in transaction)은 쓰이는 것으로 친다. 논리 복제의 구독자가 붙어 있어도 멈추지 않는다(문서 "Compute lifecycle" · "Scale to Zero").
- 줄이고 늘릴 때 연결을 끊지 않으려 한다. AWS 문서는 대부분의 조절이 인스턴스를 같은 호스트에 둔 채 일어난다고 적는다. Neon은 Postgres를 VM 안에서 돌리고 그 VM의 CPU와 메모리를 조절한다. 노드가 차면 VM을 다른 기계로 옮긴다(문서 "Autoscaling architecture"). 조절의 제어 루프 일반은 [reliability/41번](../../reliability/41-autoscaling/2-summary.md)이다.

### 실험: 다시 띄운 직후의 버퍼 캐시

"깨어난 직후의 식은 캐시"를 PostgreSQL을 다시 띄워 봤다. 20만 행 테이블에서 무작위 키 5,000개를 기본 키 인덱스로 찾는 조회를, 켜 둔 채로 세 번 · 다시 띄운 직후 · 그다음에 돌렸다(다시 띄우기를 세 번 되풀이). `shared_buffers`는 256MB다.

(실험, PostgreSQL 19.0 PGDG 꾸러미 · Ubuntu 24.04 x86_64 · `track_io_timing = on`, 2026-12-31 — `EXPLAIN (ANALYZE, BUFFERS)`의 맨 윗줄과 실행 시간만 실었다. 시간은 세 번의 범위다)

```text
켜 둔 채                  Buffers: shared hit=20032                Execution Time: 10.1 – 15.3 ms
다시 띄운 직후의 첫 실행    Buffers: shared hit=15666 read=4366      Execution Time: 31.9 – 32.1 ms
                          I/O Timings: shared read=21.830 – 21.874
그다음 실행               Buffers: shared hit=20032                Execution Time: 8.9 – 15.6 ms
다시 띄운 뒤 pg_prewarm   Buffers: shared hit=20000 read=32        Execution Time: 12.0 ms
```

- 같은 조회가 다시 띄운 직후에는 4,366페이지를 버퍼 캐시 밖에서 읽었고 실행 시간이 두세 배였다. 한 번 읽고 나면 원래대로 돌아간다.
- 이 PC에서 그 4,366번의 읽기는 21.8ms였다. 한 번에 약 5µs다(직접 계산 — 파일이 OS의 페이지 캐시에 있었다). 저장 계층이 네트워크 건너에 있어 한 번에 0.5ms(예시)가 걸리고 차례로 읽는다면 같은 조회의 읽기만 약 2.2초다(직접 계산). 식은 캐시의 값은 "빠진 페이지 수 × 한 번의 왕복"이다.
- 조회 전에 `pg_prewarm`으로 테이블과 인덱스를 버퍼 캐시에 올리자(8,696 + 551블록) 첫 실행부터 캐시에서 읽었다.

## 쓰이는 자료구조·알고리즘

- **LSN으로 줄 세운 로그** — 쓰는 노드 하나가 매기는 단조 증가 번호. 커밋 · 읽기 시점 · 복제본의 적용 · 가지의 분기점이 모두 이 번호 하나로 표현된다([42-recovery-aries-checkpoints](../42-recovery-aries-checkpoints/2-summary.md)).
- **쿼럼(V · Vw · Vr)** — 겹침으로 최신 사본을 보장한다. 여기서는 읽기 쿼럼을 평소에는 쓰지 않고 복구 때만 쓴다([distributed/09-quorums](../../distributed/09-quorums/2-summary.md)).
- **로그 재생으로 페이지 만들기** — 기준 이미지 + 그 뒤의 레코드 = 어느 시점의 페이지. 크래시 복구의 redo와 같은 연산을 읽기 경로와 백그라운드에서 돌린다.
- **고치지 않는 파일의 층과 병합** — Neon의 pageserver는 WAL을 L0 델타 파일로 쌓고 모이면 L1으로 합쳐 다시 나눈다. LSM 트리의 병합과 같은 꼴이다([38-lsm-storage-engine](../38-lsm-storage-engine/2-summary.md)).
- **copy-on-write와 구조 공유** — 가지와 clone이 부모의 페이지를 가리키다가 바뀐 것만 따로 갖는다([data-structure/26-persistent](../../data-structure/26-persistent/2-summary.md)).
- **버퍼 캐시** — 컴퓨트 노드에 남은 큰 상태다. 잃어도 데이터는 안전하지만 다시 채우는 데 시간이 든다. 그래서 컴퓨트를 끄는 일의 대가가 캐시로 나타난다([07-buffer-pool](../07-buffer-pool/2-summary.md)).

## 적용 — 풀어나가는 법

### 1. 이 구조가 주는 것과 받는 것을 견준다

쉬운 예: 금고를 은행에 맡기면 가게를 닫아도 돈은 안전하다. 대신 금고를 열 때마다 은행까지 다녀와야 한다. 같은 구조로 따진다.

| 얻는 것 | 까닭 | 치르는 것 |
|---|---|---|
| 인스턴스가 죽어도 데이터가 남고 복구가 짧다 | redo 적용이 저장 계층에서 늘 돈다 | 캐시에 없는 페이지의 읽기가 네트워크 왕복이다 |
| 복제본 · 가지를 복사 없이 만든다 | 같은 내역의 한 지점을 가리킨다 | 복제본의 지연은 0이 아니다 |
| CPU와 메모리만 따로 조절한다, 0까지 | 컴퓨트에 내구성 있는 상태가 없다 | 깨어나는 시간 · 식은 캐시 · 사라지는 세션 상태 |
| 저장 공간이 쓰는 만큼만 잡힌다 | 볼륨이 세그먼트 단위로 는다 | 저장 계층은 서비스의 것이라 설정과 관측이 문서가 여는 만큼이다 |

- 부하가 고르고 늘 켜 두는 DB라면 서버리스의 이점은 작다. AWS 문서도 고른 부하에는 용량을 미리 정하는 구성이 맞다고 적는다.
- 쓰기가 한 노드를 넘는가는 이 구조가 풀지 않는다. 그 물음은 [33번](../33-partitioning-and-sharding/2-summary.md)과 55번의 것이다.

### 2. 깨어나는 시간을 연결 설정에 넣는다

증상은 "아침 첫 요청만 실패"다. 원리는 7절의 표다 — 정지한 컴퓨트는 첫 연결이 깨우고, 그 시간이 클라이언트의 연결 타임아웃보다 길면 실패한다. 코드로는 연결 타임아웃을 깨어나는 시간보다 길게 두고, 일시적인 연결 실패를 정해 둔 한도 안에서만 다시 시도한다.

```java
// 깨어나는 동안의 연결 실패를 정해 둔 한도 안에서만 다시 시도한다
static Connection connectWithResume(DataSource ds, Duration budget)
        throws SQLException, InterruptedException {
    long deadline = System.nanoTime() + budget.toNanos();
    for (int attempt = 1; ; attempt++) {
        try {
            return ds.getConnection();
        } catch (SQLException e) {
            if (!connectionFailed(e)) throw e;                    // 인증 실패 같은 것은 바로 올린다
            long backoffMs = Math.min(200L << Math.min(attempt, 4), 3_000)
                    + ThreadLocalRandom.current().nextLong(100);
            if (System.nanoTime() + backoffMs * 1_000_000 > deadline) throw e;  // 한도를 넘기면 그만둔다
            Thread.sleep(backoffMs);
        }
    }
}

// SQLSTATE 08 = 연결 예외. 드라이버마다 예외의 클래스가 달라 클래스로 가르지 않는다
static boolean connectionFailed(SQLException e) {
    String state = e.getSQLState();
    if (state == null) return e instanceof SQLTransientConnectionException;  // 풀이 기다리다 포기
    return state.startsWith("08");
}
```

(실험, JDK 21.0.5 temurin, 2026-12-31 — 처음 몇 번을 SQLSTATE `08001`로 실패하게 만든 가짜 `DataSource`로 돌렸다. 대기 시간에는 무작위 값이 들어 있다)

```text
세 번 실패한 뒤 열리는 경우 · 한도 20초:  시도 4 에 연결 · 3.0 초
끝내 열리지 않는 경우 · 한도 5초:        포기: 시도 4 번 · 2.9 초 · connect timed out
```

예외의 클래스가 아니라 SQLSTATE로 가르는 까닭은 실제 드라이버로 봤다.

(실험, JDK 21.0.5 temurin · pgjdbc 42.7.3 · HikariCP 7.0.2 · MySQL Connector/J 9.4.0 · PostgreSQL 19.0, 2026-12-31)

```text
pgjdbc · 닫힌 포트               PSQLException                     08001   다시 시도
pgjdbc · 답이 없는 포트(타임아웃)   PSQLException                     08001   다시 시도
pgjdbc · 틀린 비밀번호            PSQLException                     28P01   바로 올림
HikariCP 뒤의 pgjdbc · 닫힌 포트   SQLTransientConnectionException   08001   다시 시도
HikariCP 뒤의 pgjdbc · 틀린 비밀번호 SQLTransientConnectionException   28P01   바로 올림
Connector/J · 닫힌 포트          CommunicationsException           08S01   다시 시도
```

- `SQLTransientConnectionException`만 잡았다면 pgjdbc와 Connector/J의 연결 실패는 다시 시도하지 않고, HikariCP 뒤의 인증 실패는 다시 시도했을 것이다.

- AWS 문서의 권고는 이렇다. 연결 타임아웃을 15초보다 길게(하루 넘게 쉬는 DB면 30초 이상) 두고, 첫 시도가 일시적인 까닭으로 실패하면 다시 연결한다. 인증 실패는 다시 시도하지 않는다. 위 코드는 SQLSTATE `08`만 다시 시도하므로 인증 실패(`28`)는 바로 올라간다.
- 한도 없는 재시도는 두지 않는다. 깨어나지 못하는 DB 앞에서 요청이 쌓인다([reliability/06번](../../reliability/06-retry-backoff-jitter/2-summary.md)).
- Aurora serverless를 0으로 줄이고 싶으면 커넥션 풀의 놀고 있는 연결도 본다. 풀이 연결을 하나라도 열어 두면 멈추지 않는다([21번](../21-connection-pooling/2-summary.md)).

### 3. 깨어난 직후의 느린 쿼리를 본다

```sql
-- 이 쿼리가 버퍼 캐시 밖에서 읽은 페이지 수(read)와 그 시간
EXPLAIN (ANALYZE, BUFFERS) SELECT sum(a.bal) FROM keys k JOIN acct a ON a.id = k.id;
-- 깨운 직후 자주 쓰는 테이블과 인덱스를 미리 올린다(확장 pg_prewarm)
SELECT pg_prewarm('acct'), pg_prewarm('acct_pkey');
```

- `Buffers`의 `read`가 크고 `hit`가 작으면 식은 캐시다. 위 실험에서 첫 실행만 `read=4366`이었다.
- 미리 올리기는 그만큼의 읽기를 먼저 치르는 것이다. 서비스가 `pg_prewarm`을 받는지는 서비스의 문서에서 확인한다(확인하지 않았다).
- 늘 빨라야 하는 DB는 0까지 줄이지 않는다. 최소 용량을 일하는 데이터가 메모리에 들어가는 크기로 둔다(AWS 문서의 권고).

### 4. 가지와 복제본을 쓸 때 확인할 것

- 가지는 시퀀스와 identity 열의 상태도 복사한다. 부모와 가지가 같은 ID를 만들 수 있으므로, 두 쪽의 행을 견주거나 합칠 때 생성된 ID만으로 행을 구분하지 않는다(Neon 문서 "Branching").
- 가지에 든 것은 운영 데이터 그대로다. 개인정보가 든 운영 DB의 가지를 개발자에게 여는 일은 [security/27번](../../security/27-pii-classification-masking-retention/2-summary.md)의 문제다. Neon 문서는 스키마만 가져오는 가지를 따로 둔다.
- 복제본에서 읽는 코드는 32번 적용 2절의 read-your-writes 처리를 그대로 갖춘다. 볼륨을 함께 써도 복제본의 캐시는 로그를 받아 따라가는 것이다.

## 장애 시나리오와 대처

### 1. 멈춰 있던 DB의 첫 연결이 타임아웃난다

- **현상**: 한동안 요청이 없던 뒤의 첫 요청만 실패하고, 잠시 뒤에 다시 하면 된다.
- **보이는 형태**: 앱 로그에 연결 타임아웃(JDBC라면 `connect timed out` 류의 `SQLException`). Aurora라면 그 시각에 인스턴스가 깨어나기 시작하고 마쳤다는 이벤트가 있다.
- **원인**: 자동 일시 정지한 컴퓨트를 첫 연결이 깨운다. Aurora serverless는 그 시간이 대략 15초이고 하루 넘게 멈췄으면 30초 이상일 수 있다. 클라이언트의 연결 타임아웃이 그보다 짧다.
- **대처**
  - 긴급: 연결 타임아웃을 깨어나는 시간보다 길게 올리고 연결을 한도 안에서 다시 시도한다(적용 2).
  - 근본: 사용자 요청을 받는 운영 DB는 최소 용량을 0보다 크게 둔다. 0은 개발 · 시험 · 가끔 쓰는 DB에 쓴다. 호출 쪽의 타임아웃 사슬은 [reliability/07번](../../reliability/07-timeout-taxonomy-by-layer/2-summary.md)으로 맞춘다.

### 2. 0으로 줄지 않아 요금이 그대로다

- **현상**: Aurora serverless의 최소 용량을 0으로 두었는데 밤새 컴퓨트 요금이 나온다.
- **보이는 형태**: 용량 지표가 0으로 내려가지 않는다. 쿼리는 거의 없다.
- **원인**: 멈춤의 조건은 "쿼리가 없다"가 아니라 "사용자 연결이 없다"이다. 커넥션 풀의 놀고 있는 연결, 모니터링 도구, 닫지 않은 개발 도구의 창이 막는다. RDS Proxy · 논리 복제 · binlog 복제도 막는다(자동 일시 정지 문서). Neon은 놀고 있는 연결을 닫고 멈추므로 같은 풀이라도 결과가 다르다(7절).
- **대처**: DB에서 열린 연결의 출처를 조회해 하나씩 닫는다(`pg_stat_activity`). 풀의 최소 연결 수를 0으로 두고 놀고 있는 연결의 수명을 짧게 한다. 막는 기능을 꼭 써야 하면 그 DB는 0이 되지 않는 것으로 예산을 잡는다.

### 3. 깨어난 직후와 용량이 줄어든 뒤에 지연이 급증한다

- **현상**: 쉬다가 트래픽이 돌아온 첫 몇 분만 응답이 느리다.
- **보이는 형태**: 같은 쿼리의 `EXPLAIN (ANALYZE, BUFFERS)`에서 `read`가 크다(실험: `hit=15666 read=4366`, 실행 시간 두세 배). 디스크 읽기 지표가 치솟는다.
- **원인**: 컴퓨트를 끄거나 줄이면 버퍼 캐시가 버려진다. 빠진 페이지마다 저장 계층까지의 왕복이 든다. Aurora serverless는 깨어날 때 작은 용량에서 시작한다.
- **대처**: 최소 용량을 일하는 데이터가 들어가는 크기로 올린다. 깨운 직후 자주 쓰는 테이블을 미리 읽는다(적용 3). 예열이 끝나기 전에는 트래픽을 조금씩 보낸다(reliability/42번 장애 2).

### 4. 멈춘 동안 정기 작업이 돌지 않았다

- **현상**: 밤마다 도는 정리 작업이 며칠째 안 돌았다. 테이블이 부풀고 통계가 낡았다.
- **보이는 형태**: 에러가 없다. `pg_cron`의 실행 기록이 비어 있거나 중간에 끊겨 있다. 죽은 튜플 수가 계속 는다.
- **원인**: Aurora serverless는 사용자 연결이 없는 내부 작업(autovacuum · `pg_cron` · MySQL의 purge와 이벤트 스케줄러)을 하려고 스스로 깨어나지 않는다. 멈출 시각에 돌고 있던 작업은 취소된다(자동 일시 정지 문서).
- **대처**: 작업 시각 전에 바깥에서 연결을 맺어 깨운다. 정지까지의 시간을 늘려 사용자 활동 뒤에 autovacuum이 돌 시간을 준다. 예약 작업은 DB 안이 아니라 바깥의 스케줄러가 DB에 접속해 돌리게 한다(문서의 권고).

### 5. 정지를 지난 세션 상태가 사라져 앱이 깨진다

- **현상**: Neon처럼 놀고 있는 연결을 닫고 멈추는 서비스에서, 쉬었다 돌아온 뒤 `prepared statement … does not exist` 류의 에러가 나거나, 알림을 기다리던 워커가 조용히 아무것도 받지 못한다.
- **보이는 형태**: 연결이 끊겼다 다시 맺어진 흔적. 잡아 두었던 advisory lock이 풀려 같은 작업이 두 번 돈다.
- **원인**: 컴퓨트가 멈추면 연결이 닫히고 세션에만 있던 것(세션 매개변수 · 임시 테이블 · prepared statement · advisory lock · `LISTEN`)이 사라진다(Neon 문서 "Compute lifecycle").
- **대처**: 다시 연결할 때 세션 설정과 `LISTEN`을 다시 건다. 오래 잡는 락과 알림에 기대는 워커가 붙는 DB는 0으로 줄이지 않는다. 락을 잃어도 두 번 돌지 않게 작업을 멱등하게 만든다.

## 핵심 문장

- 클라우드 네이티브 DB는 인스턴스의 수명과 데이터의 수명을 뗀다. 컴퓨트 노드는 쿼리와 버퍼 캐시만 갖고, 로깅 · 저장 · 복구 · 백업은 여러 영역에 복제된 저장 계층이 맡는다.
- 나누면 병목이 네트워크로 옮겨 간다. 그래서 페이지를 보내지 않고 로그 레코드만 보내며, 저장 계층이 그 로그로 페이지를 만든다. 만들어 둔 페이지는 로그를 적용한 결과의 캐시다.
- 커밋은 "로그가 쓰기 쿼럼에 굳은 지점이 내 커밋 LSN을 지났다"이다. 쓰는 노드가 하나라 이 지점 하나만 앞으로 밀면 되고, 재시작 때 redo를 다시 적용할 일이 없다.
- 페이지가 "어느 LSN 때의 판"으로 불리므로 복제본 · 가지 · 과거 시점의 복원이 데이터의 복사가 아니라 내역의 한 지점을 가리키는 일이 된다.
- 여섯 벌 · 쓰기 4 · 읽기 3은 AZ 하나의 고장에 쓰기를, AZ 하나와 노드 하나의 고장에 데이터를 지키려는 수다.
- 서버리스는 상태 없는 컴퓨트를 0까지 줄이는 것이고, 대가는 깨어나는 시간 · 식은 버퍼 캐시 · 사라지는 세션 상태다. 멈추는 조건은 서비스마다 다르다. Aurora serverless는 놀고 있는 연결 하나로도 멈추지 않고, Neon은 놀고 있는 연결을 닫고 멈춘다.

## 관련 주제·근거

- 선행
  - [19-wal-and-logging](../19-wal-and-logging/2-summary.md) — WAL 규칙 · 찢어진 페이지와 `full_page_writes` · 체크포인트
  - [32-replication-leader-follower](../32-replication-leader-follower/2-summary.md) — 로그를 보내는 복제 · 복제 지연 · 읽기 보장
- 연결
  - [55-distributed-databases](../55-distributed-databases/2-summary.md) — shared-nothing과 shared-disk, 쓰기를 여러 노드로 나누는 구조
  - [42-recovery-aries-checkpoints](../42-recovery-aries-checkpoints/2-summary.md) · [07-buffer-pool](../07-buffer-pool/2-summary.md) · [20-backup-and-pitr](../20-backup-and-pitr/2-summary.md) · [21-connection-pooling](../21-connection-pooling/2-summary.md) · [33-partitioning-and-sharding](../33-partitioning-and-sharding/2-summary.md) · [38-lsm-storage-engine](../38-lsm-storage-engine/2-summary.md)
  - [distributed/09-quorums](../../distributed/09-quorums/2-summary.md) · [distributed/28-consensus-paxos](../../distributed/28-consensus-paxos/2-summary.md) · [data-structure/26-persistent](../../data-structure/26-persistent/2-summary.md) · [os/05-fork-exec-wait](../../os/05-fork-exec-wait/2-summary.md)
  - [reliability/41-autoscaling](../../reliability/41-autoscaling/2-summary.md) · [reliability/42-cold-start-and-scale-from-zero](../../reliability/42-cold-start-and-scale-from-zero/2-summary.md) · [reliability/06-retry-backoff-jitter](../../reliability/06-retry-backoff-jitter/2-summary.md) · [reliability/07-timeout-taxonomy-by-layer](../../reliability/07-timeout-taxonomy-by-layer/2-summary.md)
  - [software-design/49-multi-tenancy](../../software-design/49-multi-tenancy/2-summary.md) · [security/27-pii-classification-masking-retention](../../security/27-pii-classification-masking-retention/2-summary.md) · [data-engineering/14-lakehouse-table-formats](../../data-engineering/14-lakehouse-table-formats/2-summary.md)
- 논문
  - A. Verbitski 외, "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases", SIGMOD 2017 — 1절(나눈 것과 남긴 것) · 2절(AZ+1 · 6벌 · 4/6 · 3/6 · 10GB 세그먼트) · 3절(네트워크 I/O · 표 1 · 저장 노드의 여덟 단계) · 4절(VDL · 커밋 · 읽기 · 복제본 · 복구) <https://www.amazon.science/publications/amazon-aurora-design-considerations-for-high-throughput-cloud-native-relational-databases>
  - A. Verbitski 외, "Amazon Aurora: On Avoiding Distributed Consensus for I/Os, Commits, and Membership Changes", SIGMOD 2018 — 초록과 1절만 봤다(분산 합의를 대부분의 경우에 피한다는 요지) <https://www.amazon.science/publications/amazon-aurora-on-avoiding-distributed-consensus-for-i-os-commits-and-membership-changes>
- AWS Aurora 사용자 안내서(2026-12-31에 열어 확인)
  - Amazon Aurora storage(세 AZ의 클러스터 볼륨 · 인스턴스와 무관한 데이터) <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html>
  - Replication with Amazon Aurora(복제본 15개까지 · 지연 · 승격) <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Replication.html>
  - How Aurora serverless works(ACU · 0–384 · 최소 용량의 권고) <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.how-it-works.html>
  - 자동 일시 정지(기본 300초 · 깨어나는 시간 · 멈춤을 막는 조건 · 취소되는 내부 작업 · 연결 재시도의 권고) <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html>
  - Cloning a volume(copy-on-write) <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Clone.html>
- Neon 문서(저장소 `neondatabase/website`의 `content/docs/introduction/`, 2026-12-31에 받은 것)
  - The lakebase architecture(컴퓨트 · safekeeper · pageserver · 객체 저장소, 쓰기와 읽기의 경로) <https://neon.com/docs/introduction/architecture-overview>
  - Scale to Zero · Compute lifecycle(5분 · 몇백 밀리초 · 식은 버퍼 · 세션 상태) <https://neon.com/docs/introduction/scale-to-zero> · <https://neon.com/docs/introduction/compute-lifecycle>
  - Autoscaling · Autoscaling architecture(CU · VM의 자원 조절과 옮기기) <https://neon.com/docs/introduction/autoscaling> · <https://neon.com/docs/introduction/autoscaling-architecture>
  - Branching(copy-on-write · 시퀀스의 복사) <https://neon.com/docs/introduction/branching>
  - 저장소 `neondatabase/neon`의 `docs/pageserver-storage.md` · `docs/glossary.md` · `docs/walservice.md`(레이어 파일 · L0과 L1 · safekeeper의 과반) <https://github.com/neondatabase/neon/tree/main/docs>
- PostgreSQL 19 문서(2026-12-31에 열어 확인)
  - 19.5 Write Ahead Log(`full_page_writes`) <https://www.postgresql.org/docs/19/runtime-config-wal.html> · 28.1 Reliability(찢어진 페이지) <https://www.postgresql.org/docs/19/wal-reliability.html>
  - EXPLAIN(`WAL` · `BUFFERS` 선택지) <https://www.postgresql.org/docs/19/sql-explain.html> · F.31 pg_prewarm <https://www.postgresql.org/docs/19/pgprewarm.html>
- 실험(2026-12-31, Ubuntu 24.04 x86_64 · Linux 7.0 · 24코어)
  - PostgreSQL 19.0(PGDG 꾸러미 `19.0-2.pgdg24.04+1`, 사용자 권한으로 띄운 임시 클러스터 · 유닉스 소켓): `full_page_writes`를 켜고 끈 채 같은 `UPDATE`가 만든 WAL의 크기와 체크포인트가 쓴 페이지 수, 다시 띄운 직후 · 그다음 · `pg_prewarm` 뒤의 `Buffers`와 실행 시간
  - Python 3.12.3: 레코드만 받는 저장 노드의 모형(어느 LSN 때의 페이지 · 접기 · 가지), 두 쿼럼 구성의 고장 조합 세기
  - JDK 21.0.5: 가짜 `DataSource`로 연결 재시도 코드의 두 경우, 실제 드라이버(pgjdbc 42.7.3 · Connector/J 9.4.0)와 HikariCP 7.0.2가 연결 실패와 인증 실패에 던지는 예외와 SQLSTATE
  - 돌리지 않은 것: Aurora와 Neon 그 자체(계정이 필요하다) — 두 서비스의 수치는 모두 논문과 문서의 값이다. 네트워크 건너의 저장소에서 캐시 미스 한 번이 걸리는 시간, 여러 대에 걸친 쿼럼 쓰기, 실제 자동 일시 정지와 깨어나기
