# data-engineering/20-query-engines-on-object-storage-and-pruning — 객체 저장소 위의 질의 엔진과 걸러내기: 파일 위에서 바로 질의하기, 파티션·통계·정렬로 읽는 양 줄이기, 작은 파일 문제, 한 대에서 도는 분석 엔진 — 정리 (힌트)

## 해결하는 문제

[14번](../14-lakehouse-table-formats/2-summary.md)은 객체 저장소의 파일 묶음을 테이블로 만드는 메타데이터와 커밋을 다뤘다. [database/37](../../database/37-row-vs-column-storage/2-summary.md)은 그 파일 하나의 안쪽(컬럼 저장과 압축)을, [database/54](../../database/54-query-execution-models/2-summary.md)는 읽은 값을 계산하는 방식(벡터화 실행)을 다뤘다. 그 사이에 빠진 것이 있다. 질의 하나가 들어왔을 때 엔진이 **수많은 파일 가운데 무엇을 읽지 않고 넘어가는가**다. 이 글은 그 자리를 메운다. 뒤로는 [08번](../08-idempotent-pipelines-and-backfill/2-summary.md)의 파티션 단위 덮어쓰기와 14번의 compaction이 왜 그런 단위와 크기로 일하는지의 배경이 된다.

파일 위에서 질의하면 DB가 대신해 주던 것이 없다.

```text
  DB 서버에 묻는다                          파일에 묻는다
  ─────────────────                        ──────────────────────────────
  인덱스(B+Tree)로 행의 자리를 찾는다        인덱스가 없다. 파일 이름과 파일 끝의 요약뿐이다
  서버가 디스크에서 필요한 페이지만 읽는다    엔진이 저장소에 "이 파일의 몇 번째 바이트부터 몇 바이트"를 요청한다
  비용 = 읽은 페이지 수                     비용 = 요청 수 + 받은 바이트

  where ts >= '2026-11-17' and ts < '2026-11-18' and status = 500
  → 한 달 로그 300만 행 가운데 1,026행. 나머지 299만 행을 읽지 않으려면 무엇이 있어야 하나?
```

- *질의 엔진(query engine)*: 데이터를 자기가 저장하지 않고, 남이 저장한 파일이나 테이블을 읽어 SQL을 계산하는 프로그램. Trino가 예다. DuckDB는 자체 저장 형식도 있지만, 이 글에서는 파일을 바로 읽는 질의 엔진으로 쓴다.
- *프루닝(pruning)*: 조건에 맞는 행이 있을 수 없는 조각(파티션·파일·행 그룹·페이지)을 열지 않고 건너뛰는 일. [database/33](../../database/33-partitioning-and-sharding/2-summary.md)의 "파티션 가지치기"와 같은 말이다. 이 글의 제목은 이것을 "걸러내기"라고 적었다.
  - 흔한 오해: 프루닝은 맞는 행을 찾아 주지 않는다. 볼 필요가 없는 조각을 빼 줄 뿐이고, 남은 조각은 끝까지 읽어야 한다.

쉬운 예: 이삿짐 상자 300개에서 겨울 장갑을 찾는다.
- 상자가 방 이름별로 쌓여 있으면 "옷방" 더미만 본다.
- 상자 겉에 "양말 ~ 장갑"처럼 든 물건의 범위가 적혀 있으면 그 상자만 연다.
- 범위 쪽지는 물건을 가나다순으로 나눠 담았을 때만 쓸모가 있다. 아무렇게나 담았으면 상자마다 "가방 ~ 후드티"라고 적혀서 전부 열어야 한다.

똑같은 구조다.\
"방 이름 = 파티션", "겉면의 범위 쪽지 = 파일 안의 최솟값·최댓값 통계", "가나다순으로 나눠 담기 = 정렬"이다. 상자를 손바닥만 하게 만들어 3만 개로 늘리면 쪽지를 읽는 일만으로 하루가 간다. 이것이 작은 파일 문제다.

실무 예:
- 날짜 폴더로 나눈 로그에 타임스탬프 조건만 걸어서, 하루치를 보려는 질의가 모든 날짜의 파일을 연다.
- 수집기가 1분마다 파일을 하나씩 떨군다. 한 달 뒤 전체 집계가 몇 초씩 걸린다.
- 노트북 한 대로 몇십 GB의 Parquet을 분석하려는데 서버형 분석 DB를 띄울 자원이 없다.

이 글의 도구 이름과 옵션은 DuckDB 2.0.1(2026-11-20 PyPI 등록)의 문서와 실행 결과, Apache Parquet 형식 저장소, Apache Iceberg 문서와 명세, Delta Lake 문서를 기준으로 한다. 걸러내기의 원리는 엔진과 무관하고, DuckDB는 그것을 한 대에서 눈으로 확인하기 쉬운 한 가지 예다.

## 동작·원리

### 1. 파일 위에서 바로 질의한다 — 엔진은 요청으로 읽는다

```text
  질의 엔진                                   객체 저장소 (또는 디스크)
  ─────────                                  ────────────────────────────
  ① 이름 나열(LIST)            ──────────▶   logs/day=2026-11-17/data_0.parquet ...
  ② 파일 끝의 메타데이터 읽기    ──Range──▶   [ 열 조각들 ............ | 파일 메타데이터 | 길이 4바이트 | "PAR1" ]
  ③ 필요한 열 조각만 읽기        ──Range──▶   [ ...... bytes 열의 조각 ...... ]
  ④ 읽은 값을 풀어 계산한다(벡터화)           범위 요청의 응답은 바이트뿐이다. 조건은 엔진이 계산한다
```

- Parquet 파일은 데이터 뒤에 파일 메타데이터를 쓴다. 한 번에 이어서 쓸 수 있게 하려는 것이다. 읽는 쪽은 먼저 파일 메타데이터를 읽어 관심 있는 열 조각(column chunk)의 자리를 찾고, 그 조각들을 읽는다(parquet-format README "File format").
- 원격 파일이면 이 "자리부터 몇 바이트"가 HTTP 범위 요청(Range)이다. DuckDB 문서는 Parquet 메타데이터와 범위 요청을 합쳐 질의에 실제로 필요한 부분만 내려받는다고 적고, 이것을 *부분 읽기(partial reading)* 라 부른다(httpfs "Partial Reading"). 범위 요청 자체는 [network/41](../../network/41-range-requests-and-resume/2-summary.md)에 있다.
- 파일 이름의 나열도 요청이다. DuckDB는 S3의 글로브를 ListObjectsV2 호출로 구현한다(httpfs "S3 API").
- 요청 하나하나에 왕복 시간이 든다. AWS 문서는 작은 객체의 지연(큰 객체는 첫 바이트까지의 지연)을 대략 100–200밀리초로 적는다(S3 "Best practices design patterns: optimizing Amazon S3 performance"). 그래서 파일 위의 질의는 **받는 바이트와 보내는 요청의 수**를 줄이는 일이 된다.
- 엔진의 모양은 둘로 나뉜다. 여러 대가 나눠 읽는 분산 엔진과 한 프로세스 안에서 도는 엔진이다(6절). 이 글의 걸러내기는 어느 한쪽에만 있는 방법이 아니다.

### 2. 걸러내기의 단계 — 열 · 파티션 · 통계 · 블룸 필터

```text
  where day = '2026-11-17' and status = 500  →  sum(bytes)

  전체 파일 30개 ──(파티션: 경로의 day=…)──▶ 파일 1개
                 ──(행 그룹 통계: min/max)──▶ 그 안의 행 그룹 가운데 범위가 겹치는 것
                 ──(페이지 인덱스)─────────▶ 그 안의 페이지 가운데 범위가 겹치는 것
                 ──(열 고르기)─────────────▶ status 와 bytes 열 조각만
                 ──▶ 남은 값을 풀어서 조건을 실제로 계산한다
```

- *열 고르기(projection pushdown)*: 질의에 나온 열의 조각만 읽는다. 컬럼 형식이라 가능하다(database/37).
- *파티션 프루닝*: 행을 어떤 열의 값에 따라 폴더로 나눠 쓰고, 조건이 그 열에 걸리면 폴더째 건너뛴다.
  - *Hive 파티셔닝*: 폴더 이름을 `키=값`으로 짓는 관례. 파티션 열의 값은 파일 안이 아니라 경로에서 읽는다. DuckDB는 파티션 키에 건 필터를 파일 단위로 내려보내 필요 없는 파일을 읽지 않는다(DuckDB "Hive Partitioning").
- *행 그룹 통계*: Parquet은 행 그룹의 열 조각마다 `min_value`·`max_value`·`null_count`를 둘 수 있다(`parquet.thrift`의 `Statistics`). 조건의 값이 그 범위 밖이면 그 행 그룹을 읽지 않는다. DuckDB 문서는 이것을 존 맵(zonemap)이라 부른다. 같은 발상의 DB 인덱스(BRIN)는 [database/40](../../database/40-filters-and-specialized-indexes/2-summary.md)에 있다.
  - *행 그룹(row group)*: 파일 안에서 행을 가로로 자른 묶음. 열마다 열 조각 하나가 들어 있다(database/37의 PAX).
  - 통계의 범위는 실제 최솟값·최댓값이 아니어도 된다. 더 짧게 자른 값일 수 있다(명세의 예: `"Blart Versenwald III"` 대신 `min_value="B"`, `max_value="C"`). 그래서 통계가 말해 주는 것은 "여기에는 없다"뿐이다.
- *페이지 인덱스*: 행 그룹보다 작은 단위(페이지)마다의 범위를 파일 끝 가까이에 따로 모은 것이다. 이전 형식에서는 페이지 머리를 하나씩 읽어야 건너뛸지 알 수 있었다(parquet-format `PageIndex.md`). DuckDB는 2.0부터 페이지 인덱스를 읽고 쓴다(Parquet 문서 "Partial Reading").
- *블룸 필터*: 값의 종류가 많고 최솟값·최댓값이 넓게 벌어진 열은 범위로 걸러지지 않는다. 블룸 필터는 "확실히 없다"거나 "아마 있다"고만 답하는 작은 구조로, 이런 열의 `=` 조건을 행 그룹 단위로 거른다(parquet-format `BloomFilter.md`). 구조는 [data-structure/11](../../data-structure/11-bloom-filter/2-summary.md)에 있다.
- 테이블 포맷을 쓰면 같은 일이 **파일을 열기 전에** 일어난다. Iceberg는 매니페스트에 파일마다의 파티션 값과 열의 상·하한을 적어 두고, 계획 단계에서 그것으로 파일을 뺀다(Iceberg 문서 "Performance" — 메타데이터의 모양은 14번).

### 실험 1: 같은 300만 행을 다섯 가지로 배치하고 같은 질의를 돌린다

- 데이터: 합성 접근 로그 300만 행(2026-11-01부터 30일, 하루 10만 행). 열은 `ts`·`client_id`(5만 종)·`path`(161종)·`status`·`bytes`·`user_agent`.
- 배치: `flat`(행 순서를 섞은 파일 1개) · `sorted`(`ts`순 파일 1개) · `hive`(`day=` 폴더 30개, 폴더마다 파일 1개) · `byclient`(`client_id`순 파일 1개) · `hive_client`(`day=` 폴더 30개, 폴더 안은 `client_id`순, 행 그룹 20,480행).
- 숫자는 `EXPLAIN ANALYZE`가 내는 `Scanning Files` · `Total Files Read` · `Row Groups Scanned` · `Data Read`다.

(실험, DuckDB 2.0.1 · Python 3.12.3 · 리눅스 x86_64 ext4, 스레드 4, 2027-01-01 — 로컬 디스크. 질의는 `select count(*), sum(bytes) … where <조건>`)

```text
  (가) 하루치 500 오류: <그날> and status = 500              → 결과 1,026행
  배치와 조건                        읽은 파일   행 그룹 스캔   Data Read
  flat     · ts 범위                 1           25 / 25        32.3 MB
  sorted   · ts 범위                 1            1 / 25         1.1 MB
  hive     · day = '2026-11-17'      1 (1/30)     1 / 1        444.7 kB
  hive     · ts 범위만               30            1 / 30         1.4 MB
  hive     · strftime(day,…) = …     1 (1/30)     1 / 1        444.7 kB

  (나) 한 클라이언트의 한 달: client_id = 4242               → 결과 61행
  flat                               1           25 / 25       약 25 MB
  sorted   (ts순)                    1           25 / 25       약 25 MB
  byclient (client_id순)             1            1 / 25       576.2 kB
  hive_client                        30          43 / 150      약 5.7 MB

  (다) 한 클라이언트의 하루: <그날> and client_id = 4242     → 결과 1행
  sorted   (ts순)                    1            1 / 25         1.6 MB
  byclient (client_id순)             1            1 / 25         1.3 MB
  hive_client · day 조건             1 (1/30)     1 / 5        163.4 kB

  (라) sorted 파일 전체에서 열만 바꾼다 (파일 크기 48.2 MB)
  count(*)                           -            -             65.5 kB
  status 별 count                    1           25 / 25       416.7 kB
  sum(bytes)                         1           25 / 25        12.0 MB
  여섯 열 모두                        1           25 / 25        48.1 MB
```

- 관찰 (가): 섞인 파일은 행 그룹 25개를 전부 읽었다. 같은 데이터를 `ts`로 정렬만 해도 1개로 줄었다. 날짜 폴더로 나누면 열어 본 파일부터 1개다.
- 관찰 (라): 열을 줄이면 읽는 양이 그만큼 준다. 값이 네 종류뿐인 `status`는 열 조각이 작고, 무작위에 가까운 `bytes`는 크다. `count(*)`는 행 그룹을 하나도 읽지 않았다. 행 수는 파일 메타데이터에 있다.
- 한계: 로컬 디스크에서 쟀다. 객체 저장소의 요청 지연은 재지 않았다. `Data Read`는 DuckDB가 보고한 값이고 같은 질의를 다시 돌리면 조금 달라지는 칸이 있다((나)의 `flat`·`sorted`는 24.6 ~ 25.7 MB).

### 3. 통계는 정렬돼 있어야 쓸모 있다 — 정렬과 군집

(실험, 실험 1과 같은 환경, 2027-01-01 — `parquet_metadata()`로 본 `ts` 열의 행 그룹 통계, 앞의 2개씩)

```text
  sorted   rg=0  min=2026-11-01 00:00:00      max=2026-11-02 05:29:27.456
  sorted   rg=1  min=2026-11-02 05:29:28.32   max=2026-11-03 10:58:55.776
  flat     rg=0  min=2026-11-01 00:00:09.504  max=2026-11-30 23:59:19.392
  flat     rg=1  min=2026-11-01 00:00:06.048  max=2026-11-30 23:59:50.496

  11-17 하루와 범위가 겹치는 행 그룹:   flat 25 / 25      sorted 1 / 25
  4242 를 담을 수 있는 행 그룹(client_id):   sorted 25 / 25    byclient 1 / 25    hive_client 43 / 150
```

- 통계는 값과 **물리적 자리가 상관있을 때** 잘 거른다. 섞인 파일은 행 그룹마다 범위가 거의 한 달 전체라서 하루를 묻는 조건이 행 그룹을 하나도 빼지 못한다. 예외는 전체 범위의 가장자리다. 같은 파일에 `ts < '2026-11-01 00:00:05'`를 물으면 5 / 25만 읽었다. DuckDB 문서도 자주 거르는 열로 정렬해 쓰면 행 그룹의 범위가 좁고 겹치지 않게 된다고 적는다("Sorting Rows to Improve Row Group Pruning").
- 정렬은 하나뿐이다. `ts`로 정렬한 파일은 `client_id` 조건에 25 / 25를 읽고(실험 1 (나)), `client_id`로 정렬한 파일은 거꾸로다. 한 배치가 잘 받는 질의는 그 배치의 정렬 열에 조건을 건 질의다.
- 두 열을 함께 받는 방법 셋을 본다.
  - **파티션 + 파티션 안의 정렬**: 실험의 `hive_client`. 날짜는 폴더로, 클라이언트는 정렬로 거른다. (다)에서 163.4 kB로 가장 적게 읽었다. 대신 날짜 조건 없이 클라이언트만 물으면 30개 파일을 모두 열고 43 / 150을 읽는다.
  - **여러 열을 섞은 순서로 모으기**: Delta Lake의 `OPTIMIZE … ZORDER BY (열, …)`는 관련된 정보를 같은 파일 묶음에 모으고, 그 모임을 데이터 건너뛰기가 자동으로 쓴다. 열을 더할수록 모임의 효과는 떨어진다(Delta 문서 "Z-Ordering"). Iceberg의 `rewrite_data_files`는 `sort_order`에 `zorder(c1,c2)`와 `hilbert(c1,c2)`를 받는다(Spark Procedures).
  - **군집 열을 선언해 두기**: Delta Lake 3.1 이상의 liquid clustering은 `CLUSTER BY`로 군집 열을 정하고 `OPTIMIZE`가 점진적으로 모은다. 파티셔닝이나 `ZORDER`와 함께 쓸 수 없다(Delta 문서 "Use liquid clustering for Delta tables").
- Iceberg는 정렬을 테이블의 속성으로 둔다(*sort order*). 쓰는 쪽은 기본 정렬 순서대로 써야 하지만, 스트리밍 쓰기처럼 비용이 지나치게 크면 그러지 않아도 된다(Spec "Sorting").

### 4. 파티션 값을 누가 계산하나 — Hive 방식과 숨은 파티션

```text
  Hive 방식                                         Iceberg의 숨은 파티션
  ─────────                                         ─────────────────────
  파티션 열 event_date 가 테이블의 열로 보인다         파티션 = day(event_time) 이라는 관계를 테이블이 안다
  쓸 때: 쓰는 쪽이 event_date 값을 만들어 준다         쓸 때: Iceberg가 event_time 에서 계산한다
  읽을 때: where event_time … and event_date = …      읽을 때: where event_time … 만 쓴다
          (event_date 를 빼면 전체를 읽는다)                  (조건을 파티션 조건으로 바꿔 준다)
```

- Hive 방식에서 엔진은 `event_time`과 `event_date`가 관계 있다는 것을 모른다. 그래서 질의가 파티션 열에 직접 조건을 걸어야 한다. Iceberg 문서는 그 필터가 빠지면 "Hive would scan through every file in the table"이라고 적는다("Partitioning").
- 실험 1 (가)의 `hive · ts 범위만`이 이 경우다. DuckDB는 30개 파일을 모두 열었다. 다만 파일마다의 `ts` 통계 덕분에 행 그룹은 1 / 30만 읽었고 결과는 같았다. 로컬에서는 차이가 작지만, 원격이면 파일을 여는 것마다 요청이 든다.
- 파티션 열을 함수로 감싼 `strftime(day, '%Y%m%d') = '20261117'`은 DuckDB 2.0.1에서 1 / 30으로 걸러졌다. 파티션 값은 파일마다 하나라서 식을 파일마다 계산해 볼 수 있다. 다른 엔진이 같은 식을 거르는지는 확인하지 않았다.
- *숨은 파티션(hidden partitioning)*: Iceberg는 열의 값에 변환(`year`·`month`·`day`·`hour`·`bucket[N]`·`truncate[W]` 등)을 적용해 파티션 값을 스스로 만든다. 읽는 쪽 조건은 *포함 투영(inclusive projection)* 으로 파티션 조건이 된다. `ts > X`는 `ts_day >= day(X)`가 된다(Spec "Partition Transforms", "Scan Planning").
- Hive 방식의 더 큰 위험은 느림이 아니라 **틀린 결과**다. 파티션 값의 형식을 잘못 쓰면(문서의 예: `20181201`이어야 하는데 `2018-12-01`) "silently incorrect results, not query failures"가 된다. 다른 열이나 다른 시간대로 만들어도 실패가 아니라 틀린 결과가 나온다(Iceberg "Partitioning").

### 5. 작은 파일 — 걸러낼 것이 없어도 느리다

(실험 2, 실험 1과 같은 환경, 2027-01-01 — `sorted`의 300만 행을 `PARTITION_BY`로 다시 쓴 네 배치. 시간은 5회의 중앙값이고 두 번 돌린 범위)

```text
  파일 수    합계 크기    파일당 행   전체 집계(status 별 count)        한 시간(파티션 열 조건)
                                      읽은 파일 · read 호출 · 시간       읽은 파일 · 시간
        1     48.2 MB    3,000,000         1 ·     29 ·   8.5 ~ 9.7 ms   (ts 조건) 1 · 5.1 ~ 5.5 ms
       30     48.4 MB      100,000        30 ·     63 ·  10.8 ~ 12.6 ms  -
      720     62.1 MB        4,166       720 ·  1,443 ·  65.4 ~ 69.7 ms   1 ·    40.9 ~ 45.0 ms
   43,200    133.6 MB           69    43,200 · 86,403 · 3,413 ~ 3,530 ms  60 · 2,439 ~ 2,502 ms

  파일 이름 나열만(glob):  1개 0.9 ms · 30개 1.8 ms · 720개 16.8 ms · 43,200개 950.3 ms
```

- 같은 300만 행인데 파일이 43,200개가 되자 저장 크기는 약 2.8배, 전체 집계 시간은 약 350 ~ 415배가 됐다. 파일마다 매직 넘버와 파일 메타데이터가 붙고(1절의 그림), 파일마다 열기와 읽기 호출이 든다.
- 파티션 조건으로 60개 파일만 읽은 질의도 약 2.4초가 걸렸다. 43,200개의 이름을 나열하는 데만 약 0.95초가 들었다. **프루닝은 읽는 양을 줄이지만 나열하고 고르는 비용은 남는다.**
- 43,200개 배치에 하루치를 물으면 이렇다. `ts` 범위만 걸면 43,200개를 모두 열어 134.4 MB를 읽고 약 3.8초, `day` 조건을 걸면 1,440개를 열어 4.5 MB를 읽고 약 2.5초였다(한 번 돌림). 134.4 MB는 합계 크기와 비슷하다. 파일이 수 kB라서 메타데이터를 읽는 것만으로 파일을 거의 다 읽게 된다(해석). 파일 30개 배치에서는 `ts` 범위만 건 한 시간 질의가 8.6 ~ 9.9밀리초였다.
- 파티션을 잘게 나누는 것과 작은 파일은 같은 문제다. 파티션 열의 값 종류가 곧 폴더 수이고, 폴더마다 적어도 파일 하나가 생긴다.
- 문서의 권고(DuckDB 2.0 "File Formats", "Partitioned Writes", "Parquet Tips")
  - 파일 하나는 100 MB ~ 10 GB. 파티션 하나에 데이터가 적어도 100 MB.
  - 행 그룹은 10만 ~ 100만 행. DuckDB는 행 그룹 단위로만 병렬화하므로, 파일 전체의 행 그룹 수가 스레드 수 이상이면 좋다. 쓰기 기본값은 122,880행이다.
  - 행 그룹이 작으면 골라 읽는 질의는 빨라지고 전체를 읽는 질의는 느려진다. 문서의 측정에서 행 그룹 2,048행은 알맞은 크기보다 약 3.7배 느렸다.
- 테이블 포맷에서는 작은 파일이 메타데이터 항목도 늘려 계획 시간을 키운다. 합치는 작업(compaction)과 그 기본값은 14번에 있다.

### 6. 한 대에서 도는 분석 엔진

```text
  분산 엔진 (Trino)                                 프로세스 안의 엔진 (DuckDB)
  ────────────────                                 ──────────────────────────
  클라이언트 ─▶ 코디네이터 ─▶ 워커 여럿              내 프로그램(파이썬 · CLI) 안의 라이브러리
               (계획 · 스플릿 배분)  (스플릿을 읽어 계산)   (계획 · 읽기 · 계산이 한 프로세스의 스레드들)
  커넥터가 데이터 소스마다의 읽는 법을 맡는다          확장(parquet · httpfs …)이 형식과 프로토콜을 맡는다
```

- Trino는 분산 질의 엔진이다. 코디네이터가 문장을 해석하고 계획을 세우고 워커를 관리하며, 워커가 태스크를 실행한다. 태스크가 처리하는 데이터의 조각이 *스플릿(split)* 이고, 코디네이터가 커넥터에게 테이블의 스플릿 목록을 묻는다(Trino "Concepts").
- DuckDB는 기본으로 별도의 서버 프로세스 없이 호스트 프로세스 안에 들어가 돈다. 설치하고 관리할 서버 소프트웨어가 없다(DuckDB "Why DuckDB"). 만든 이들은 SQLite의 자리(프로세스 안, 트랜잭션용)에 대응하는 **분석용** 시스템이 없다는 데서 출발했다(Raasveldt·Mühleisen, SIGMOD 2019).
- 한 대로 되는 까닭은 세 가지다.
  - 위의 걸러내기로 읽는 양 자체가 준다.
  - 컬럼 벡터화 실행으로 값 하나에 드는 CPU가 작다(database/54). 행 그룹 단위로 여러 코어에 나눈다.
  - 메모리보다 큰 작업을 디스크로 넘긴다(*out-of-core*). `GROUP BY`·`JOIN`·`ORDER BY`·윈도우 같은, 입력을 끝까지 봐야 결과를 내는 연산자가 대상이다(DuckDB "Tuning Workloads").
- 한계도 문서에 있다.
  - 그런 연산자가 한 질의에 여럿이면 여전히 메모리 부족 예외가 날 수 있다. `string_agg()` 같은 일부 집계 함수는 디스크로 넘기지 못한다.
  - 작은 질의 여럿을 동시에 빨리 처리하는 것은 주된 설계 목표가 아니다. 크고 드문 질의에 맞춰져 있다.
  - 프로세스 안에서 쓸 때 DuckDB 자체 형식의 DB 파일에 쓰는 프로세스는 하나다. 여러 프로세스의 쓰기는 2.0에 실린 클라이언트-서버 프로토콜(Quack)이나 DuckLake로 한다("Concurrency").
- Parquet을 바로 읽을지 DuckDB 형식으로 먼저 실을지도 맞바꿈이다. DuckDB 문서의 TPC-H(규모 30) 측정에서 Parquet 위의 질의는 DuckDB 형식보다 1.1 ~ 4.1배(중앙값 2.8배) 느렸다. 조인이 많거나 같은 데이터에 여러 번 물을 때는 먼저 싣기를 권한다("File Formats").
- 테이블 포맷도 한 대를 돕는다. Iceberg 문서는 메타데이터로 메타데이터 파일부터 거르므로 스캔 계획이 노드 하나에서 끝난다고 적는다("Performance").

(실험 3, DuckDB 2.0.1, 2027-01-01 — `sorted` 파일에 `set memory_limit = '100MB'`)

```text
  group by ts (그룹 300만 개), 임시 자리 있음      OK  (3000000, 1)
  group by ts (그룹 300만 개), 임시 자리 없음      Out of Memory Error: failed to allocate data of size 8.0 MiB (89.0 MiB/95.3 MiB used)
  string_agg(user_agent, ','), 임시 자리 있음      Out of Memory Error: failed to allocate data of size 16.0 MiB (83.4 MiB/95.3 MiB used)
  string_agg(user_agent, ','), 한도 없음           OK  (결과 길이 184,889,516)
```

## 쓰이는 자료구조·알고리즘

- **범위 요약(존 맵)** — 조각마다 최솟값·최댓값만 두고 범위 밖의 조각을 건너뛴다. PostgreSQL BRIN, ClickHouse 그래뉼과 같은 발상이다. [database/40](../../database/40-filters-and-specialized-indexes/2-summary.md) · [database/45](../../database/45-clickhouse-mergetree/2-summary.md)
- **블룸 필터** — 거짓 음성이 없는 집합 근사. Parquet은 256비트 블록으로 나눈 split block 블룸 필터를 쓴다(`BloomFilter.md`). [data-structure/11](../../data-structure/11-bloom-filter/2-summary.md)
- **이진 탐색** — 정렬된 열이면 페이지 인덱스의 `min_values`·`max_values`에서 이진 탐색으로 맞는 페이지를 찾는다. 정렬되지 않은 열은 차례로 읽는다(`PageIndex.md`). [algorithm/06](../../algorithm/06-binary-search/2-summary.md)
- **컬럼 저장(PAX)과 압축** — 열 고르기가 되는 까닭이고, 정렬하면 압축도 좋아진다. 실험에서 `client_id`순 파일이 40.9 MB로 가장 작았다. [database/37](../../database/37-row-vs-column-storage/2-summary.md)
- **벡터화 실행과 차단 연산자** — 읽은 뒤의 계산과, 메모리를 많이 쓰는 연산자. [database/54](../../database/54-query-execution-models/2-summary.md)
- **병합(compaction)** — 작은 조각을 뒤에서 합치는 일. 쓰기 비용과 읽기 비용의 맞바꿈이다. [data-structure/24](../../data-structure/24-lsm-tree/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 배치를 정하는 순서

쉬운 예부터 보자. 홈랩의 웹 서버 접근 로그를 한 달치 모았다. 묻는 것은 "어제의 5xx", "이 클라이언트가 지난주에 무엇을 했나" 둘이다.

1. **질의를 먼저 적는다.** 어떤 열에 어떤 조건(`=`·범위)이 걸리는지 세어 본다. 거의 모든 질의가 날짜를 건다.
2. **파티션 열은 값 종류가 적고 질의마다 조건에 오는 열로.** 날짜가 맞다. 파티션 하나의 데이터가 100 MB에 한참 못 미치면 단위를 키운다(일 → 월). 실험의 로그는 하루치가 약 1.6 MB라 일 단위는 너무 잘다. 월 단위로 나누거나, 파티션 없이 `ts`로 정렬한 파일 몇 개로 충분하다.
3. **정렬 열은 그다음으로 자주 거르는 열로.** 값 종류가 많은 `client_id`는 파티션으로 두면 폴더가 5만 개가 된다. 정렬로 받는다.
4. **파일과 행 그룹의 크기를 본다.** 수집기가 잘게 떨군 파일은 주기적으로 합쳐 다시 쓴다.
5. **확인한다.** 질의마다 열린 파일 수와 행 그룹 수를 본다(아래 3).

같은 구조를 실무로 옮기면 이렇다. 이벤트 테이블이 하루 수억 행이면 파티션은 일(또는 시), 정렬이나 군집은 테넌트·사용자 ID가 된다. 테이블 포맷을 쓰면 파티션은 `day(ts)` 같은 변환으로 선언하고(4절), 정렬은 compaction 때 함께 한다.

### 2. 쓰는 명령 (DuckDB 2.0.1 — 실험에 쓴 것)

```sql
-- 날짜 폴더로 나누고 폴더 안은 client_id 순, 행 그룹은 작게
COPY (SELECT *, ts::date AS day FROM log ORDER BY ts::date, client_id)
  TO 'hive_client' (FORMAT parquet, PARTITION_BY (day), ROW_GROUP_SIZE 20480);

-- 읽기: 폴더 이름의 키=값 이 열로 붙는다(자동 감지. 분명히 하려면 hive_partitioning = true)
SELECT count(*), sum(bytes)
FROM read_parquet('hive_client/*/*.parquet')
WHERE day = DATE '2026-11-17' AND client_id = 4242;
```

- `PARTITION_BY`에는 식을 쓸 수 없어서 `SELECT`에서 열을 만들어 준다(DuckDB "Hive Partitioning"). 이것이 4절의 "쓰는 쪽이 파티션 값을 만든다"다.
- 2.0부터는 `COPY`의 `ORDER_BY` 옵션으로 파티션 안의 정렬을 적을 수 있다("Partitioned Writes" — 실험에서는 `SELECT … ORDER BY`를 썼다).
- Parquet 쓰기는 블룸 필터를 기본으로 쓴다(`WRITE_BLOOM_FILTER` 기본 `true`, 목표 거짓 양성 비율 0.01 — "COPY"). 다만 딕셔너리 인코딩을 고른 열 조각에만 쓴다(DuckDB 블로그 "Parquet Bloom Filters in DuckDB"). 실험의 `sorted` 파일에서는 `path`·`status`·`user_agent`에만 있고, 행 그룹마다 값이 3만 종을 넘는 `client_id`에는 없었다. 딕셔너리 크기의 상한은 `DICTIONARY_SIZE_LIMIT`(기본 행 그룹 행 수의 1/5)다.

### 3. 확인하는 명령

```sql
-- 얼마나 걸러졌나: Table Scan 상자의 Scanning Files · Row Groups Scanned, 맨 위의 Data Read
EXPLAIN ANALYZE SELECT count(*), sum(bytes) FROM read_parquet('hive/*/*.parquet')
WHERE day = DATE '2026-11-17' AND status = 500;

-- 행 그룹마다의 통계: 범위가 좁고 겹치지 않는가
SELECT row_group_id, row_group_num_rows, stats_min_value, stats_max_value
FROM parquet_metadata('sorted/all.parquet') WHERE path_in_schema = 'ts';

-- 블룸 필터가 이 값에 대해 어느 행 그룹을 빼 주나
SELECT * FROM parquet_bloom_probe('sorted/all.parquet', 'path', '/health/deep');
```

(실험, DuckDB 2.0.1, 2027-01-01 — 첫 질의의 Table Scan 상자. 테두리는 줄였다)

```text
  Function: READ_PARQUET
  Projections: bytes
  Filters: status = 500
  File Filters: day = '2026-11-17'::DATE
  Scanning Files: 1/30
  Total Files Read: 1
  Row Groups Scanned: 1 / 1
```

- `File Filters`에 조건이 보이면 파일 단위로 걸러진 것이다. 조건이 `Filters`에만 있으면 파일은 모두 열렸고 행 그룹에서 걸러졌다.
- 실험 1에서 `path = '/health/deep'`(7행, 하루에만 있는 값)은 `path`의 최솟값·최댓값으로는 25 / 25가 남았다. 블룸 필터가 24개를 빼서 `Row Groups Scanned: 1 / 25`가 됐다.
- 원격 파일이면 `EXPLAIN ANALYZE`가 요청 수와 전송량도 보여 준다고 문서는 적는다("Tuning Workloads" — 돌려 보지 않았다).

## 장애 시나리오와 대처

### 1. 파티션 열에 조건이 없다 → 하루를 보려는 질의가 전체 파일을 연다

- **현상**: 날짜 폴더로 나눈 테이블인데 하루치 질의가 데이터가 쌓일수록 느려진다.
- **보이는 형태**: 오류는 없다. `EXPLAIN ANALYZE`에 `File Filters` 줄이 없고 `Total Files Read`가 전체 파일 수다(실험 1: 30). 객체 저장소면 요청 수와 비용이 파일 수만큼 는다.
- **원인**: 질의가 `ts` 범위만 걸고 파티션 열(`day`)을 걸지 않았다. Hive 방식에서 엔진은 두 열의 관계를 모른다.
- **대처**: 질의에 파티션 열 조건을 함께 건다. 사람이 챙기지 않게 하려면 파티션 조건을 넣은 뷰를 주거나, 숨은 파티션이 있는 테이블 포맷으로 옮긴다.

### 2. 파티션을 너무 잘게 나눴다 → 작은 파일 수만 개

- **현상**: 전체 집계도, 파티션을 잘 건 질의도 느리다. 저장 용량이 데이터 양보다 크다.
- **보이는 형태**: 파일당 수 kB. 실험 2에서 파일 43,200개(파일당 69행)는 합계 133.6 MB, 전체 집계 약 3.4초였다. 파일 1개는 48.2 MB, 약 9밀리초였다.
- **원인**: 값 종류가 많은 열(분·사용자 ID)을 파티션 열로 썼거나, 수집기가 짧은 주기로 파일을 떨군다. 파일마다의 고정 비용(나열·열기·메타데이터)이 데이터보다 커졌다.
- **대처**: 파티션 단위를 키우고(분 → 일), 값 종류가 많은 열은 정렬로 옮긴다. 이미 쌓인 것은 합쳐 다시 쓴다. 테이블 포맷이면 compaction(14번)이다.

### 3. 정렬되지 않은 열로 찾는다 → 통계가 하나도 거르지 못한다

- **현상**: 조건에 맞는 행은 수십 개인데 파일 전체를 읽는 만큼 걸린다.
- **보이는 형태**: `Row Groups Scanned: 25 / 25`(실험 1 (나)). `parquet_metadata()`의 그 열 통계가 행 그룹마다 거의 같은 넓은 범위다.
- **원인**: 그 열의 값이 파일 안에 고르게 흩어져 있다. 최솟값·최댓값이 행 그룹마다 전 범위라 "여기에는 없다"를 말해 주지 못한다.
- **대처**: 자주 거르는 열로 정렬해 다시 쓴다. 이미 다른 열로 정렬돼 있으면 파티션 + 정렬이나 여러 열의 군집(3절)을 쓴다. `=` 조건뿐이면 그 열에 블룸 필터가 있는지 본다(`parquet_metadata()`의 `bloom_filter_length`. 비어 있으면 없다).

### 4. 파티션 값의 형식이 다르다 → 오류 없이 행이 빠질 수 있다

- **현상**: 특정 날짜의 집계가 0이거나 작다. 원본에는 데이터가 있다.
- **보이는 형태**: 질의는 성공한다. 폴더를 보면 `day=20261117`과 `day=2026-11-17`이 섞여 있거나, 날짜가 UTC가 아닌 지역 시간으로 잘려 있다. 두 이름이 섞인 폴더를 DuckDB 2.0.1로 읽으면 `day`가 문자열 열이 됐다. `day = '2026-11-17'`은 그 이름의 폴더만 세고 조용히 끝났고, `day = DATE '2026-11-17'`은 변환 오류로 드러났다.
- **원인**: Hive 방식은 쓰는 쪽이 파티션 값을 만든다. 형식·원본 열·시간대가 틀려도 Hive는 검증하지 못한다(Iceberg "Partitioning"의 지적).
- **대처**: 파티션 값을 만드는 식을 한 곳(적재 코드)에 두고 날짜 타입으로 만든다. 행 수를 원본과 견주는 검사를 둔다([10번](../10-data-quality-and-data-observability/2-summary.md)). 숨은 파티션을 쓰면 이 값을 사람이 만들지 않는다.

### 5. 한 대의 엔진이 메모리 부족으로 죽는다

- **현상**: 작은 표본에서는 돌던 질의가 전체 데이터에서 실패한다.
- **보이는 형태**: `Out of Memory Error: failed to allocate data of size …`(실험 3).
- **원인**: 디스크로 넘길 임시 자리가 없거나, 디스크로 넘기지 못하는 집계 함수(`string_agg` 등)를 쓰거나, 입력을 끝까지 봐야 하는 연산자가 한 질의에 여럿이다.
- **대처**: 임시 디렉터리(`temp_directory`)와 그 디스크의 여유를 확인한다. 질의를 단계로 나눠 중간 결과를 파일로 쓴다. 그래도 한 대의 디스크와 시간으로 안 되면 분산 엔진을 쓸 때다.

## 핵심 문장

- 파일 위의 질의에는 인덱스가 없다. 엔진은 파티션(경로)·통계(최솟값·최댓값)·블룸 필터·열 고르기로 **읽지 않을 것**을 정하고, 남은 것은 끝까지 읽는다.
- 통계는 값과 물리적 자리가 상관있을 때 잘 거른다. 정렬은 하나뿐이어서, 한 배치는 그 정렬 열에 조건을 건 질의만 잘 받는다. 나머지는 파티션과의 조합이나 여러 열의 군집으로 받는다.
- Hive 방식은 파티션 값을 쓰는 쪽이 만들고 읽는 쪽이 그 열에 조건을 걸어야 한다. 빠뜨리면 느려지고, 값을 잘못 만들면 오류 없이 틀릴 수 있다. 숨은 파티션은 그 관계를 테이블이 갖는다.
- 파일마다 고정 비용이 있다. 파티션을 잘게 나눌수록 프루닝은 날카로워지지만 파일 수가 늘고, 어느 선을 넘으면 나열과 열기의 비용이 읽기의 이득을 넘는다.
- 걸러내기와 벡터화 실행, 디스크로 넘기기 덕분에 한 대의 프로세스 안 엔진으로 할 수 있는 분석의 범위가 넓다. 동시 질의가 많거나 한 대의 디스크와 시간을 넘으면 분산 엔진의 자리다.

## 관련 주제·근거

- 선행
  - [database/37-row-vs-column-storage](../../database/37-row-vs-column-storage/2-summary.md) — 컬럼 저장, 행 그룹, 압축 · [database/54-query-execution-models](../../database/54-query-execution-models/2-summary.md) — 벡터화 실행, 차단 연산자
  - [14-lakehouse-table-formats](../14-lakehouse-table-formats/2-summary.md) — 매니페스트의 통계, 작은 파일과 계획 시간, compaction
- 후속·연결
  - [08-idempotent-pipelines-and-backfill](../08-idempotent-pipelines-and-backfill/2-summary.md) — 파티션 단위 덮어쓰기 · [10-data-quality-and-data-observability](../10-data-quality-and-data-observability/2-summary.md) — 행 수 검사
  - [database/33-partitioning-and-sharding](../../database/33-partitioning-and-sharding/2-summary.md) — DB 안의 파티션 가지치기 · [database/40-filters-and-specialized-indexes](../../database/40-filters-and-specialized-indexes/2-summary.md) — BRIN · [database/45-clickhouse-mergetree](../../database/45-clickhouse-mergetree/2-summary.md) — 정렬 키와 희소 인덱스
  - [network/41-range-requests-and-resume](../../network/41-range-requests-and-resume/2-summary.md) · [data-structure/11-bloom-filter](../../data-structure/11-bloom-filter/2-summary.md) · [algorithm/06-binary-search](../../algorithm/06-binary-search/2-summary.md) · [data-structure/24-lsm-tree](../../data-structure/24-lsm-tree/2-summary.md)
- 문서(원문을 받아 읽었다, 2027-01-01)
  - Apache Parquet 형식 저장소 <https://github.com/apache/parquet-format>(master) — `README.md`(Glossary, File format), `PageIndex.md`, `BloomFilter.md`, `src/main/thrift/parquet.thrift`의 `Statistics`
  - DuckDB 2.0 문서(저장소 `duckdb/duckdb-web`의 `docs/2.0/`, 공개 자리 <https://duckdb.org/docs/>) — "Hive Partitioning" · "Partitioned Writes" · "Reading and Writing Parquet Files"(Partial Reading) · "Parquet Tips" · "Querying Parquet Metadata"(Bloom Filters) · 성능 안내의 "File Formats" · "Tuning Workloads" · "COPY" · "Concurrency" · httpfs 확장의 "HTTP(S) Support" · "S3 API Support" · "Why DuckDB" · 블로그 "Parquet Bloom Filters in DuckDB"(2025-03-07)
  - Apache Iceberg 문서(저장소 `apache/iceberg`의 main) — "Partitioning" · "Performance" · "Spark Procedures"(`rewrite_data_files`) · 명세 `format/spec.md`의 Partition Transforms · Sorting · Scan Planning <https://iceberg.apache.org/spec/>
  - Delta Lake 문서(저장소 `delta-io/delta`의 master) — "Optimizations"(Compaction · Data skipping · Z-Ordering) · "Use liquid clustering for Delta tables" <https://docs.delta.io/>
  - Trino 문서 "Trino concepts"(저장소 `trinodb/trino`의 master) <https://trino.io/docs/current/overview/concepts.html>
  - AWS "Best practices design patterns: optimizing Amazon S3 performance" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html>
- 논문
  - Raasveldt, Mühleisen, "DuckDB: an Embeddable Analytical Database", SIGMOD 2019 demo <https://doi.org/10.1145/3299869.3320212> — 초록과 1절(프로세스 안에서 도는 분석용 시스템의 빈자리)
- 실험 목록(저장소 밖 임시 자리, 13세대 Core i7-13700HX · 리눅스 x86_64 · ext4, 2027-01-01. DuckDB 2.0.1 파이썬 패키지, 스레드 4)
  - 1 `gen.py` + `exp1.py` — 합성 로그 300만 행의 다섯 배치에 질의 19개. 파일 · 행 그룹 · `Data Read`, `parquet_metadata()`의 통계, `parquet_bloom_probe()`. 두 번 돌렸다
  - 2 `exp2.py` + `exp2b.py` — 파일 1 · 30 · 720 · 43,200개 배치의 전체 집계와 한 시간 질의, 나열 시간. 질의는 두 번, 나열은 한 번 돌렸다(43,200개를 쓰는 데 약 112초)
  - 3 `exp3.py` — 메모리 한도 100 MB에서 `group by`와 `string_agg`, 임시 자리 유무. 두 번 돌렸다
  - `exp4.py` — `path` 열의 행 그룹 통계, 43,200개 배치에 하루치 질의(`ts` 범위만 · `day` 조건). 한 번 돌렸다
  - 5 확인 질의 — 열마다 블룸 필터가 있는지, 섞인 파일에 범위 가장자리의 조건, 이름 형식이 섞인 파티션 폴더. 한 번 돌렸다
- 돌리지 않은 것: 객체 저장소(S3 등) 위의 원격 질의와 요청 수, Trino · Spark, Iceberg의 숨은 파티션과 `rewrite_data_files`, Delta Lake의 `ZORDER BY`와 liquid clustering, DuckDB의 Quack · DuckLake. 이 부분은 문서의 인용이다.
