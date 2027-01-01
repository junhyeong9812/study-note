# data-engineering/20-query-engines-on-object-storage-and-pruning — 질문

## 질문

1. (왜) 객체 저장소에 Parquet 파일 30개로 놓인 한 달치 로그에 아래 질의를 보낸다. 파일에는 B+Tree 같은 인덱스가 없다. 엔진이 Parquet 파일 하나에서 가장 먼저 읽는 부분은 어디이고, 형식이 그것을 그 자리에 둔 까닭은 무엇인가? 원격 파일에서 "필요한 부분만" 읽는 것은 어떤 요청으로 이루어지나? 파일 위의 질의에서 줄여야 하는 비용 둘은 무엇인가?

   ```sql
   SELECT count(*), sum(bytes)
   FROM read_parquet('s3://logs/*/*.parquet')
   WHERE day = DATE '2026-11-17' AND status = 500;
   ```

2. (예측) 같은 접근 로그 300만 행(30일치, 하루 10만 행)을 세 가지로 배치했다. 행 그룹은 12만 2,880행씩이다. 아래 질의를 세 배치에 각각 보내면(C에는 괄호 안의 조건으로 바꿔 보낸다) 열어 보는 파일 수와 읽는 행 그룹 수는 각각 얼마쯤인가? A와 B는 같은 데이터, 같은 파일 수인데 읽는 양이 달라지는 까닭을 행 그룹 통계의 모양으로 설명하라.

   ```text
   A  파일 1개, 행 순서를 섞어서 씀          행 그룹 25개
   B  파일 1개, ts 순으로 정렬해서 씀        행 그룹 25개
   C  day=2026-11-01/ … day=2026-11-30/ 폴더 30개, 폴더마다 파일 1개(행 그룹 1개)

   질의:  where ts >= '2026-11-17' and ts < '2026-11-18' and status = 500
          (C 에는 where day = '2026-11-17' and status = 500)
   ```

3. (경계) 날짜 폴더(`day=2026-11-01/` … `day=2026-11-30/`, 폴더마다 파일 1개)로 나눈 로그에 아래 두 질의를 DuckDB로 보냈다. 폴더 안의 행은 `ts` 순이다. 두 질의의 결과는 같은가? 열어 보는 파일 수는 각각 몇 개인가? (나)에서 읽는 행 그룹이 그래도 적은 까닭은 무엇인가? 이 배치가 객체 저장소에 있다면 (나)는 무엇이 더 드나? Iceberg의 숨은 파티션은 (나)처럼 쓴 질의를 어떻게 처리하나?

   ```sql
   -- (가)
   SELECT count(*), sum(bytes) FROM read_parquet('hive/*/*.parquet')
   WHERE day = DATE '2026-11-17' AND status = 500;

   -- (나)
   SELECT count(*), sum(bytes) FROM read_parquet('hive/*/*.parquet')
   WHERE ts >= TIMESTAMP '2026-11-17' AND ts < TIMESTAMP '2026-11-18' AND status = 500;
   ```

4. (예측) 로그 300만 행을 아래 세 가지로 배치했다. `client_id`는 5만 종이고 한 달 내내 고르게 나온다. 질의 (가) `where client_id = 4242`와 질의 (나) `where <11-17 하루> and client_id = 4242`를 보낸다. (가)에서 X와 Y가 읽는 행 그룹 수는 각각 얼마쯤인가? (나)에서 가장 적게 읽는 배치는 어느 것이고 왜 그런가? 그 배치가 (가)에서 치르는 값은 무엇인가?

   ```text
   X  파일 1개, ts 순                               행 그룹 25개
   Y  파일 1개, client_id 순                         행 그룹 25개
   Z  day= 폴더 30개, 폴더 안은 client_id 순          폴더마다 행 그룹 5개(합 150개)
   ```

5. (왜) `ts` 순으로 쓴 파일(행 그룹 25개)에 `where path = '/health/deep'`을 보냈다. 이 경로는 300만 행 가운데 7행뿐이고 모두 같은 날에 있다. `path` 열의 행 그룹 통계는 아래와 같다. 최솟값·최댓값만으로는 행 그룹 몇 개가 남는가? 그런데 실제로는 `Row Groups Scanned: 1 / 25`였다. 무엇이 나머지를 뺐고, 그 구조가 할 수 있는 대답 두 가지는 무엇인가? 어떤 열에 이 구조가 쓸모 있나?

   ```text
   행 그룹마다 path 열의 통계 (25개 모두 같은 모양)
     min = /api/items/0
     max = /static/app-9.js
   ```

6. (예측) `ts` 순으로 쓴 48.2 MB짜리 Parquet 파일 하나(300만 행, 여섯 열: `ts`·`client_id`·`path`·`status`·`bytes`·`user_agent`)에 조건 없는 질의 넷을 보낸다. 엔진이 읽는 바이트가 적은 것부터 차례로 늘어놓고 까닭을 말하라. (가)는 행 그룹을 몇 개 읽는가? 이 차이가 가능한 것은 파일 형식의 어떤 성질 때문인가?

   ```sql
   -- (가)
   SELECT count(*) FROM 'sorted/all.parquet';
   -- (나)
   SELECT sum(bytes) FROM 'sorted/all.parquet';
   -- (다)
   SELECT status, count(*) FROM 'sorted/all.parquet' GROUP BY status;
   -- (라)
   SELECT count(DISTINCT ts), sum(client_id), sum(length(path)), sum(status), sum(bytes), sum(length(user_agent))
   FROM 'sorted/all.parquet';
   ```

7. (예측) 같은 300만 행을 파티션 열만 바꿔 네 번 썼다. 전체 집계(`status`별 행 수)를 네 배치에 보내면 시간과 저장 크기는 파일 수에 따라 어떻게 달라지나? 라에 `where day = '2026-11-17' and hour = 9`를 보내면 파일 60개만 읽는다. 그 질의는 가의 한 시간 질의만큼 빠른가? 까닭은 무엇인가? 파티션을 잘게 나누는 것과 작은 파일 문제는 어떤 관계인가?

   ```text
   배치   파티션 열             파일 수    파일당 행
   가     없음                       1    3,000,000
   나     day                       30      100,000
   다     day, hour                720        4,166
   라     day, hour, minute     43,200           69
   ```

8. (비교) 하루 2억 행의 이벤트 테이블을 객체 저장소에 쓴다. 질의의 대부분은 "어느 날(또는 며칠)의 데이터"를 보고, 그 가운데 절반은 `tenant_id`(3,000종) 하나로, 일부는 `user_id`(수천만 종) 하나로 좁힌다. 아래 세 안을 견줘라. 각 안에서 폴더 수는 하루에 몇 개가 되나? 값 종류가 많은 열을 파티션 열로 쓰면 무엇이 일어나고, 그런 열은 무엇으로 받는 것이 맞나? 한 가지 정렬로 두 열을 다 받을 수 없을 때 쓸 수 있는 방법 둘을 말하라.

   ```text
   안 1   파티션: day                     정렬: 없음
   안 2   파티션: day, tenant_id          정렬: 없음
   안 3   파티션: day                     정렬: tenant_id
   ```

9. (경계) 한 프로세스 안에서 도는 분석 엔진(DuckDB)에 메모리 한도를 100 MB로 걸고 아래 네 경우를 돌렸다. 각각 끝까지 도는가, 메모리 부족으로 실패하는가? 가와 나가 갈리는 까닭, 다가 임시 자리가 있어도 그렇게 되는 까닭을 말하라. 이런 엔진이 서버 없이도 큰 데이터를 다룰 수 있는 까닭 셋과, 분산 엔진이 필요해지는 경우를 말하라.

   ```text
   가  select … from (select ts, count(*) from log group by ts)   임시 디렉터리 있음   (그룹 300만 개)
   나  같은 질의                                                 임시 디렉터리 없음
   다  select length(string_agg(user_agent, ',')) from log        임시 디렉터리 있음
   라  다와 같은 질의                                            메모리 한도 없음
   ```

10. (장애 진단) 홈랩의 수집기가 웹 서버 접근 로그를 1분마다 Parquet 파일 하나로 떨군다. 경로는 아래와 같다. 한 달이 지나자 파일이 43,200개가 됐고 "그제의 5xx 건수" 질의가 로컬 디스크에서도 4초 가까이 걸린다. 질의와 `EXPLAIN ANALYZE`의 일부가 아래에 있다. 느린 원인 둘을 출력의 어느 줄에서 읽어 내는가? 질의만 고쳐서 줄일 수 있는 것과 그래도 남는 것은 각각 무엇인가? 남는 것을 없애려면 배치를 어떻게 바꾸고, 이미 쌓인 파일은 어떻게 하나?

    ```text
    logs/day=2026-11-29/hour=23/minute=59/data_0.parquet      (파일 하나에 평균 69행)

    select count(*) from read_parquet('logs/**/*.parquet')
    where ts >= timestamp '2026-11-29' and ts < timestamp '2026-11-30' and status >= 500;

    Data Read: 134.4 MB
    Table Scan
      Filters: (ts >= '2026-11-29 00:00:00'::TIMESTAMP) AND (ts < '2026-11-30 00:00:00'::TIMESTAMP), status >= 500
      Total Files Read: 43200
      Row Groups Scanned: 677 / 43200
    ```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
