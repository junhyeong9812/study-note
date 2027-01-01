# data-engineering/18-workflow-orchestration-and-dag-scheduling — 질문

## 질문

1. (왜) 아래 cron 세 줄로 일별 수수료 집계를 돌린다. cron이 알지 못해서 생기는 문제 셋을 들고, 워크플로 오케스트레이터가 각각을 무엇으로 맡는지 말하라.

   ```text
   00:10  extract.sh      (원천에서 어제 주문을 꺼낸다)
   00:40  transform.sh    (수수료를 집계한다)
   01:10  load.sh         (마트에 싣는다)
   ```

2. (예측) 아래 모양의 DAG를 한 번 돌렸다. `report`만 `trigger_rule="all_done"`이고 나머지는 기본값이다. `transform`이 재시도 없이 실패하면 네 태스크의 상태와 DAG 실행의 끝 상태는 각각 무엇인가? 이 DAG에서 `load`를 빼면 실행의 끝 상태는 어떻게 달라지나?

   ```text
   extract ─→ transform ─┬→ load
                         └→ report
   ```

3. (왜) 매일 하루치 주문을 요약하는 잡을, 이웃한 두 자정 사이를 데이터 구간으로 삼는 시간표로 돌린다. 스케줄러가 만든 실행 가운데 12-01의 데이터를 맡은 것은 언제 시작해야 하고, 그 실행의 논리 날짜는 무엇인가? "무슨 데이터인가"와 "언제 도는가"를 한 값으로 쓰면 어떤 실행에서 결과가 틀어지나? `execution_date`라는 옛 이름은 왜 오해를 부르나?
4. (예측) cron 표현 `0 0 * * *`(UTC)를 두 시간표로 읽는다. `CronDataIntervalTimetable`은 이웃한 두 cron 시각 사이를 데이터 구간으로 삼고, `CronTriggerTimetable`은 기본으로 cron 시각 한 점을 구간으로 삼는다. 12-04 00:00에 시작하는 실행의 데이터 구간과 논리 날짜는 시간표마다 무엇인가? 아래 질의를 쓰는 잡은 시간표에 따라 어느 날을 집계하나? Airflow 3에서 cron 문자열만 적으면 어느 쪽이 골라지나?

   ```sql
   SELECT count(*), sum(amount) FROM orders_raw WHERE event_date = '{{ ds }}';
   ```

5. (예측) `CronDataIntervalTimetable("0 0 * * *")`를 쓰는 DAG가 구간 `[11-30, 12-01)`의 실행까지 돌고 멈췄다. 12-04 06:00에 다시 켰다. `catchup=True`일 때와 `catchup=False`일 때 각각 어떤 구간의 실행이 만들어지나? `catchup=False`에서 어떤 실행도 맡지 않는 구간은 무엇이고, 그때 오류나 경고가 남는가?
6. (경계) 캐치업과 백필은 무엇이 다른가? 백필에서 "이미 실행이 있는 날짜"를 다루는 방식 셋은 무엇인가? 그리고 아래 상황에서 기본값으로 12-01~12-03을 백필하면 어느 논리 날짜의 실행이 만들어지며, 무엇을 조심해야 하나?

   ```text
   이미 있는 실행(손으로 띄움):  logical_date = 12-02,  데이터 구간 = [12-01, 12-02)
   스케줄된 실행의 규칙:         logical_date = 12-02 이면 데이터 구간 = [12-02, 12-03)
   ```

7. (비교) 센서가 기다리는 방식 셋(`poke`·`reschedule`·지연 가능한 방식)은 워커 자리를 각각 어떻게 쓰나? 워커 자리가 100개인 클러스터에서 DAG 100개가 `poke` 센서에서 기다리면 무슨 일이 생기나? 아래 센서에서 세 시간 설정은 각각 무엇의 상한이고, 넘었을 때 재시도 여부는 어떻게 다른가?

   ```python
   sensor = SFTPSensor(
       task_id="sensor",
       path="/root/test",
       execution_timeout=timedelta(seconds=60),
       timeout=3600,
       retries=2,
       mode="reschedule",
   )
   ```

8. (장애 진단) 사흘 멈췄던 DAG를 `catchup=True`로 다시 켰다. 실행은 날짜별로 세 개가 생겼고 전부 `success`다. 그런데 마트에는 어제 파티션만 있고 그 앞의 이틀은 비어 있다. 태스크의 핵심은 아래와 같다. 원인은 무엇이고 어떻게 고치나? 고치기 전까지 캐치업은 어떻게 두어야 하나?

   ```python
   @task
   def transform():
       target = datetime.now(timezone.utc).date() - timedelta(days=1)
       overwrite_partition(ds=target)
   ```

9. (예측) 스케줄러 A가 `extract >> transform >> load`를 돌리다가, `transform`의 결과를 테이블에 쓴 직후 상태를 `success`로 적기 전에 죽었다. 실행과 태스크 인스턴스의 상태는 DB에 있고, `dag_run`에는 `(dag_id, logical_date)` 유일 제약이 있다. 이 스케줄러는 태스크를 자기 프로세스 안에서 직접 돌리고, 심장 박동이 30초 넘게 끊긴 스케줄러는 죽은 것으로 본다. 60초 뒤 스케줄러 B가 떠서 이어받는다. 세 태스크는 각각 실제로 몇 번 도나? `transform`의 출력이 (가) `INSERT`만 하는 방식 (나) 그 날짜를 지우고 넣는 방식일 때 결과 테이블의 그 날짜는 각각 몇 행인가? B는 왜 `transform`을 건너뛰지 못하나?
10. (연결) "태스크는 실행이 건네준 데이터 구간만 보고, 그 구간의 출력을 통째로 덮어쓴다"는 규칙 하나가 다음 네 경우를 어떻게 한꺼번에 안전하게 만드는지 설명하라. (가) 예정보다 늦게 시작한 실행 (나) 캐치업으로 만든 과거 실행 (다) 실패 뒤의 재시도 (라) 워커나 스케줄러가 죽은 뒤 다시 돈 태스크.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
