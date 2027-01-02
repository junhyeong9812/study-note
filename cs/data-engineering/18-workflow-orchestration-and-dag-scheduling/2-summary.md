# data-engineering/18-workflow-orchestration-and-dag-scheduling — 워크플로 오케스트레이션과 DAG 스케줄링: 데이터 구간과 실행 시각, 센서와 재시도, 캐치업, 스케줄러가 죽었을 때 — 정리 (힌트)

## 해결하는 문제

[07번](../07-batch-stream-architectures/2-summary.md)은 배치와 스트림을 어떻게 나눠 돌릴지를 다뤘고, [08번](../08-idempotent-pipelines-and-backfill/2-summary.md)은 "백필은 파티션을 다시 고르는 일"이라고 말한다. 그 사이에 빠진 것이 있다. 잡 여러 개를 **어떤 순서로, 어느 날짜의 데이터에 대해** 돌릴지를 정하는 쪽이다. 이 글은 그 자리를 메운다. 08번의 `ds`(파티션 날짜)가 어디서 오는 값인지가 여기서 정해진다.

cron 세 줄로 시작해 보자.

```text
  00:10  extract.sh      (원천에서 어제 주문을 꺼낸다)
  00:40  transform.sh    (수수료를 집계한다)       ← extract가 35분 걸린 날은 반쪽 데이터로 돈다
  01:10  load.sh         (마트에 싣는다)           ← transform이 실패한 날도 그대로 돈다

  cron이 아는 것: "지금 몇 시인가"
  cron이 모르는 것: ① 앞 잡이 끝났나·성공했나  ② 이 실행이 어느 날짜의 데이터를 맡았나
                    ③ 서버가 꺼져 있던 사흘 동안 못 돈 실행이 있었나
```

- *워크플로 오케스트레이션(workflow orchestration)*: 여러 작업의 의존 관계와 실행 시점을 한곳에 선언해 두고, 스케줄러가 순서·재시도·놓친 실행을 맡아 돌리는 일.
- *DAG(directed acyclic graph, 방향 비순환 그래프)*: 작업을 점, "먼저 끝나야 한다"를 화살표로 그린 그래프. 화살표를 따라가 제자리로 돌아오는 길이 없다. 그래프의 정의는 [data-structure/08](../../data-structure/08-graph/2-summary.md)에 있다.
- *태스크(task)*: DAG의 점 하나. 실행의 기본 단위다.
- *DAG 실행(Dag Run)*: DAG를 어느 한 시점에 대해 한 번 돌린 것. 그 안의 태스크 하나하나는 *태스크 인스턴스*가 되고, 상태를 가진다.

쉬운 예: 급식실은 재료 검수 → 손질 → 조리 → 배식 순서로 일한다.
- 검수가 안 끝났으면 손질을 시작하지 않는다. 시계가 11시를 가리켜도 마찬가지다.
- 화요일 식단은 화요일 식단표로 만든다. 월요일에 못 만든 반찬을 화요일에 보충할 때도 월요일 식단표를 본다.

똑같은 구조다.\
"앞 단계가 끝나야 다음 단계 = 의존 그래프", "어느 요일의 식단표인가 = 실행이 맡은 데이터 구간", "못 만든 날 보충 = 놓친 실행 따라잡기"다.

실무 예:
- 집계 잡이 추출 잡보다 먼저 끝나 어제 매출이 절반으로 찍혔다.
- 사흘 멈췄던 스케줄러를 켰더니 잡은 초록인데 가장 최근 하루만 차고 앞의 이틀은 파티션이 비어 있다.
- 다시 돌린 과거 실행이 전부 같은 날(돌린 날의 어제)의 데이터를 계산했다.

이 글의 수치와 이름은 Apache Airflow 3.4.1(2026-12-11 릴리스) 문서와 소스를 기준으로 한다. 스케줄러 프로세스의 이중화와 회차 선점은 [reliability/30](../../reliability/30-scheduler-and-cron-ha/2-summary.md), 잡 하나를 중간부터 다시 시작하는 법은 [reliability/31](../../reliability/31-batch-job-restart-and-checkpoint/2-summary.md)의 주제라 여기서는 가리키기만 한다.

## 동작·원리

### 1. 작업을 그래프로 선언한다 — 태스크 인스턴스와 상태

```text
  DAG 선언                     DAG 실행 하나(한 시점에 대한 인스턴스)
  extract ─→ transform ─┬→ load          extract[success] ─→ transform[failed] ─┬→ load[upstream_failed]
                        └→ report                                               └→ report[?]

  태스크 인스턴스의 상태(주 경로)
  none ──의존 충족──→ scheduled ──실행기에 넘김──→ queued ──워커가 시작──→ running ──→ success
                          ↑                                                   ├──→ failed
                          └───── 재시도 간격이 지남 ───── up_for_retry ←──────┘ (재시도가 남았으면)
  none ──상류가 실패──→ upstream_failed
```

- 스케줄러는 DAG 실행마다 "의존이 풀린 태스크"를 찾아 실행기(executor)에 넘긴다. 의존 순서대로 하나씩 꺼내는 일은 위상 정렬과 같다([data-structure/34](../../data-structure/34-dependency-resolver/2-summary.md)).
- Airflow 문서 "Tasks"의 기본 규칙: 태스크는 바로 위 상류 태스크가 **모두 성공**했을 때 돈다(`trigger_rule`의 기본값 `all_success`). 상류가 실패하면 그 태스크는 돌지 않고 `upstream_failed`가 된다.
  - *상류(upstream)·하류(downstream)*: 화살표의 바로 앞·바로 뒤 태스크. Airflow 문서는 "바로 앞의 것"만 상류라고 부른다고 적는다.
  - `trigger_rule`을 `all_done`으로 바꾸면 상류의 성공 여부와 상관없이 상류가 끝나기만 하면 돈다. 알림·정리 태스크에 쓴다.
- DAG 실행의 끝 상태는 **잎 태스크**(하류가 없는 태스크)로 정한다(문서 "Dag Runs"). 잎이 전부 `success`나 `skipped`면 `success`, 잎 하나라도 `failed`나 `upstream_failed`면 `failed`다.
  - 문서가 경고하는 함정: 잎 태스크가 `all_done` 하나뿐이면 가운데가 실패해도 그 잎이 성공해 실행 전체가 `success`로 찍힌다.
- 태스크끼리는 기본으로 값을 주고받지 않고 따로 돈다(문서 "Tasks"). 그래서 한 태스크를 그것만 다시 돌릴 수 있다.

이 글에 나오는 구성 요소는 다섯이다(문서 "Architecture Overview" — 문서에는 API 서버 등이 더 있다). *스케줄러*가 실행을 만들고 태스크를 실행기에 넘긴다. *DAG 프로세서*가 DAG 파일을 읽어 직렬화한다. *워커*가 태스크를 실제로 돌린다. *트리거러(triggerer)*는 기다리는 태스크를 맡는다(4절). 그리고 이 모두의 상태는 *메타데이터 DB*(보통 PostgreSQL이나 MySQL)에 있다. 마지막 것이 5절의 열쇠다.

### 2. 실행마다 구간이 붙는다 — 데이터 구간과 실행 시각

```text
  시각 ──────────┬───────────────────────┬───────────────────────┬─────────→
             12-01 00:00             12-02 00:00             12-03 00:00
                 │←── 12-01의 데이터 ──→│←── 12-02의 데이터 ──→│
                 │   (데이터 구간)       │                       │
                                         ↑ 12-01 구간을 맡은 실행이 여기서 시작한다(실행 시각)
                                           이 실행의 논리 날짜 = 12-01, 벽시계 = 12-02
```

- *데이터 구간(data interval)*: 실행 하나가 맡은 시간 범위 `[data_interval_start, data_interval_end)`. 그 실행은 이 범위의 데이터만 읽고 쓴다.
- *논리 날짜(logical date)*: 실행을 가리키는 날짜. Airflow의 스케줄된 실행에서는 `data_interval_start`와 같다(문서 "Data Interval"). 손으로 띄운 실행에서는 다를 수 있다(이 절 끝). 2.2 이전의 이름은 `execution_date`였다.
  - 흔한 오해: "execution date = 실행한 날"이 아니다. 문서 FAQ가 이 이름을 "historical name"이라 부르고, `data_interval_start`·`data_interval_end`가 뜻이 더 정확하니 그쪽을 쓰라고 적는다.
- *실행 시각*: 실행이 실제로 시작할 수 있는 시각. Airflow 3에서는 `run_after`라는 이름으로 실행마다 기록된다.

왜 둘을 가르나. 문서 FAQ의 설명이 가장 짧다. 2016-02-19의 데이터를 요약하려면 그날 데이터가 다 모인 **2016-02-20 자정 직후**에 돌려야 한다. 그러니 "무슨 데이터인가"(02-19)와 "언제 도는가"(02-20)는 처음부터 다른 값이다. 하나의 값으로 뭉치면 늦게 돈 실행·다시 돈 실행이 엉뚱한 날을 계산한다.

Airflow에는 같은 cron 표현을 읽는 시간표(timetable)가 두 가지 있다.

| 시간표 | 데이터 구간 | 논리 날짜 | 12-04 00:00에 시작하는 실행 |
|---|---|---|---|
| `CronDataIntervalTimetable` | 이웃한 두 cron 시각 사이 | 구간의 시작 | 구간 `[12-03, 12-04)`, 논리 날짜 12-03 |
| `CronTriggerTimetable` | 폭이 0인 한 점(기본) | 그 시각 자체 | 구간 `[12-04, 12-04)`, 논리 날짜 12-04 |

- **Airflow 3의 기본은 `CronTriggerTimetable`이다.** `schedule="@daily"`처럼 cron 문자열만 주면 설정 `[scheduler] create_cron_data_intervals`(기본 `False`)에 따라 이쪽이 골라진다. Airflow 2에서는 데이터 구간 쪽이 기본이었다(3.0 업그레이드 문서: "is now `False` by default").
- 날짜별 파티션을 채우는 잡이면 구간이 있는 시간표를 명시하는 편이 뜻이 분명하다. 폭 0인 구간으로는 "어디부터 어디까지"를 잡이 스스로 계산해야 한다.
- 같은 3.4.1 문서의 "Scheduler" 쪽은 아직 "`@daily` 잡은 그날이 끝난 뒤에 돈다"고만 적는다. 이것은 데이터 구간 시간표일 때의 설명이다. "Dag Runs"·"Timetables" 쪽과 설정 파일, 아래 실험은 위 표와 같다.

#### 실험 1: 같은 cron 표현, 두 시간표

`0 0 * * *`(UTC)를 두 시간표 클래스에 주고 `next_dagrun_info`를 차례로 불렀다. `start_date`는 12-01 00:00이고 "지금"은 12-04 06:00으로 고정했다(`utcnow`를 바꿔 끼움).

(실험, Airflow 3.4.1 · Python 3.12.3 · croniter 7.0.0, 2027-01-01)

```text
== 0. schedule='0 0 * * *' 만 적은 DAG 의 시간표(기본 설정)
   CronTriggerTimetable
== 1. start_date=12-01 00:00, 지금=12-04 06:00, catchup=True, 앞선 실행 없음
   CronTriggerTimetable
       logical_date=12-01 00:00  data_interval=[12-01 00:00, 12-01 00:00)  run_after=12-01 00:00
       logical_date=12-02 00:00  data_interval=[12-02 00:00, 12-02 00:00)  run_after=12-02 00:00
       logical_date=12-03 00:00  data_interval=[12-03 00:00, 12-03 00:00)  run_after=12-03 00:00
       logical_date=12-04 00:00  data_interval=[12-04 00:00, 12-04 00:00)  run_after=12-04 00:00
   CronDataIntervalTimetable
       logical_date=12-01 00:00  data_interval=[12-01 00:00, 12-02 00:00)  run_after=12-02 00:00
       logical_date=12-02 00:00  data_interval=[12-02 00:00, 12-03 00:00)  run_after=12-03 00:00
       logical_date=12-03 00:00  data_interval=[12-03 00:00, 12-04 00:00)  run_after=12-04 00:00
```

- 12-04 00:00에 시작하는 실행을 보자. 데이터 구간 시간표에서는 논리 날짜가 12-03이고, 트리거 시간표에서는 12-04다. **같은 시각에 도는 잡이 하루 다른 날짜를 받는다.**
- 템플릿 변수 `{{ ds }}`는 논리 날짜의 `YYYY-MM-DD`다(문서 "Templates reference"). `WHERE event_date = '{{ ds }}'`로 쓴 잡은 시간표가 바뀌면 다른 날을 집계한다.
- 데이터 구간 시간표는 12-04 구간(`[12-04, 12-05)`)의 실행을 아직 만들지 않았다. 그 구간이 끝나지 않았기 때문이다.

손으로 띄운 실행은 규칙이 다르다. 문서는 수동 실행의 데이터 구간이 넘겨준 `logical_date`에서 나온다고 가정하지 말라고 적는다. 실험 2에서 `logical_date=12-02`로 손으로 띄운 실행은 구간 `[12-01, 12-02)`를 받았다. 스케줄된 실행이라면 같은 논리 날짜에 `[12-02, 12-03)`이 붙는다(위 출력).

### 3. 놓친 구간을 어떻게 하나 — 캐치업과 백필

```text
  cron 시각:   12-01   12-02   12-03   12-04
  실행:          ✔     (스케줄러가 꺼져 있었다)     ← 12-04 06:00에 다시 켬
  catchup=True  : 12-02, 12-03, 12-04 를 차례로 만든다(각자 자기 구간을 받는다)
  catchup=False : 가장 최근 것 하나만 만든다. 12-02, 12-03 은 만들지 않는다
```

- *캐치업(catchup)*: 스케줄러가 마지막 실행 뒤로 놓친 스케줄 시각마다 DAG 실행을 만들어 따라잡는 동작. DAG를 껐다 켤 때에도 적용된다(문서 "Catchup").
- **Airflow 3의 기본은 캐치업을 하지 않는 것이다**(`[scheduler] catchup_by_default = False`. 3.0에서 바뀌었다). 이때 시간표는 "가장 최근에 해당하는 시각" 하나만 고른다.
- `catchup=True`면 놓친 실행을 시간 순서로 만들고, 이 실행들은 DAG의 `max_active_runs`(기본 16)까지 동시에 돌 수 있다(문서 "Timetables").
- [reliability/30 §4](../../reliability/30-scheduler-and-cron-ha/2-summary.md)의 세 정책에 대면 `catchup=True`는 "몰아서 전부", `False`는 "최근 하나만"이다. 어느 쪽이 맞는지는 잡의 계약이 정한다. 날짜별 파티션을 채우는 잡은 빈 날이 곧 결함이고, 캐시를 새로 고치는 잡은 최근 하나면 된다.

(실험, Airflow 3.4.1 · Python 3.12.3, 2027-01-01 — 실험 1의 이어지는 출력: 12-01 자정에 시작한 실행까지 돌고 멈췄다가 12-04 06:00에 다시 켠 경우)

```text
   CronTriggerTimetable      catchup=True
       logical_date=12-02 00:00  data_interval=[12-02 00:00, 12-02 00:00)  run_after=12-02 00:00
       logical_date=12-03 00:00  data_interval=[12-03 00:00, 12-03 00:00)  run_after=12-03 00:00
       logical_date=12-04 00:00  data_interval=[12-04 00:00, 12-04 00:00)  run_after=12-04 00:00
   CronDataIntervalTimetable catchup=True
       logical_date=12-01 00:00  data_interval=[12-01 00:00, 12-02 00:00)  run_after=12-02 00:00
       logical_date=12-02 00:00  data_interval=[12-02 00:00, 12-03 00:00)  run_after=12-03 00:00
       logical_date=12-03 00:00  data_interval=[12-03 00:00, 12-04 00:00)  run_after=12-04 00:00
   CronTriggerTimetable      catchup=False
       logical_date=12-04 00:00  data_interval=[12-04 00:00, 12-04 00:00)  run_after=12-04 00:00
   CronDataIntervalTimetable catchup=False
       logical_date=12-03 00:00  data_interval=[12-03 00:00, 12-04 00:00)  run_after=12-04 00:00
```

- `catchup=False`에서는 두 시간표 모두 실행을 하나만 만들었다. 데이터 구간 시간표 기준으로 `[12-01, 12-02)`와 `[12-02, 12-03)`은 어떤 실행도 맡지 않는다. 건너뛰었다는 오류도 경고도 나오지 않았다.
- 캐치업으로 만든 실행은 벽시계로는 12-04에 돌지만 **각자 자기 구간을 받는다.** 태스크가 구간만 보고 일하면 결과가 제때 돈 것과 같다. 문서도 태스크가 구간이 아니라 "Now"에 맞춰 쓰였다면 캐치업을 끄라고 적는다.

*백필*은 캐치업과 달리 사람이 날짜 범위를 주어 과거 실행을 만드는 일이다(문서 "Backfill"). 백필의 뜻과 파티션 덮어쓰기는 [08번](../08-idempotent-pipelines-and-backfill/2-summary.md)에서 다룬다. 스케줄러 쪽에서 알아 둘 것은 셋이다.

- 이미 실행이 있는 날짜를 어떻게 할지 고른다. `none`(없는 날짜만 — 기본) · `failed`(없거나 실패한 날짜) · `completed`(끝난 실행도 다시).
- 백필의 `max_active_runs`는 DAG의 `max_active_runs`와 따로 적용된다. 문서는 이것이 백필이 스케줄 용량을 얼마나 쓸지 정하는 주된 수단이라고 적는다.
- "실행이 이미 있나"는 **논리 날짜**로 본다. 메타데이터 DB의 `dag_run` 테이블에 `(dag_id, logical_date)` 유일 제약이 있다(소스 `models/dagrun.py`). 같은 날짜의 실행이 둘 생기지 않게 하는 회차 키다([reliability/30 §1](../../reliability/30-scheduler-and-cron-ha/2-summary.md)의 ③).

(실험, Airflow 3.4.1 `airflow backfill create … --dry-run`, 실험 2에서 논리 날짜 12-02의 수동 실행이 이미 있는 DB, 2027-01-01)

```text
$ airflow backfill create --dag-id daily_fee --from-date 2026-12-01 --to-date 2026-12-03 --dry-run
Runs to be attempted:
| logical_date              | partition_key   | partition_date   |
| 2026-12-01 00:00:00+00:00 |                 |                  |
| 2026-12-03 00:00:00+00:00 |                 |                  |
```

- 기본값(`none`)에서 12-02가 빠졌다. `--reprocess-behavior completed`로 바꾸자 세 날짜가 모두 나왔다(표의 테두리 줄은 줄였다).
- 그런데 그 수동 실행이 맡은 구간은 `[12-01, 12-02)`였다. 논리 날짜만 보고 "12-02는 했다"고 넘어가면, 스케줄된 실행이라면 12-02에 붙었을 구간 `[12-02, 12-03)`은 비게 된다(해석 — 백필을 끝까지 돌려 확인하지는 않았다).

### 4. 기다리기와 다시 하기 — 센서와 재시도

```text
  센서: 조건이 참이 될 때까지 기다렸다가 success, 제한 시간을 넘기면 failed
  poke(기본)      워커 자리 ████████████████████████  (기다리는 내내 차지)
  reschedule      워커 자리 █····█····█····█          (확인할 때만 차지, 사이는 up_for_reschedule)
  deferrable      워커 자리 █··················█      (트리거러가 대신 기다린다, 상태 deferred)
```

- *센서(sensor)*: 기다리는 일만 하는 태스크. 파일이 생기거나 다른 DAG의 태스크가 끝나는 것 같은 바깥 조건을 확인하고, 조건이 참이 되면 성공해 하류를 풀어 준다(문서 "Sensors").
- 왜 필요한가. 데이터 구간이 끝났다고 원천 데이터가 다 도착한 것은 아니다. "00:10쯤이면 왔겠지"라는 cron의 가정을 "왔는지 확인한다"로 바꾼다.
- `poke` 방식은 기다리는 동안 워커 자리 하나를 계속 차지한다. 문서 "Deferrable Operators"의 예: 워커 자리가 100개인데 100개 DAG가 센서에서 기다리면 클러스터가 사실상 놀고 있는데도 **아무것도 돌릴 수 없다**.
- `reschedule`은 확인 사이에 자리를 내놓는다. 문서의 기준은 확인 간격이다. 1초마다 확인하면 `poke`, 1분마다면 `reschedule`이 맞다.
- *지연 가능한(deferrable) 연산자*는 기다림을 트리거러에 넘긴다. 트리거러는 프로세스 하나의 asyncio 이벤트 루프에서 많은 기다림을 함께 돌린다([os/27](../../os/27-event-based-concurrency/2-summary.md)의 구조).

*재시도*는 태스크 단위다. 실패한 태스크에 재시도가 남아 있으면 `up_for_retry`가 되고, 재시도 간격이 지나면 다시 `scheduled`로 간다.

| 설정 | 기본값(3.4.1 `config.yml`) | 뜻 |
|---|---|---|
| `retries` | 0 (`default_task_retries`) | 재시도 횟수. 기본으로는 재시도하지 않는다 |
| `retry_delay` | 300초 (`default_task_retry_delay`) | 재시도 사이의 간격 |
| 간격의 상한 | 86400초 (`max_task_retry_delay`) | 전역 설정. 태스크에서 덮어쓸 수 없다 |

- 센서에는 시간 설정이 셋 겹친다(문서 "Timeouts"의 `SFTPSensor` 예 — `reschedule` 방식이다). `execution_timeout`은 확인 **한 번**의 상한이고 넘으면 `AirflowTaskTimeout`이 나며 재시도할 수 있다. `timeout`은 확인 사이에 기다린 시간까지 더한 **전체** 상한이고 넘으면 `AirflowSensorTimeout`이 나며 재시도 없이 실패한다. 네트워크 장애 같은 다른 실패는 `retries`만큼 다시 한다.
  - `poke` 방식에서는 한 시도가 확인을 여러 번 하므로 `execution_timeout`도 확인 한 번이 아니라 그 시도 전체를 잰다(소스 `sdk/bases/sensor.py`의 설명).
  - **문서와 동작이 어긋나는 곳**: 문서는 재시도해도 `timeout`을 처음부터 다시 세지 않는다고 적는다. 3.4.1에서 돌려 보니 `poke`와 `reschedule` 모두 재시도마다 처음부터 다시 셌다(실험 4). 공식 저장소에도 이 어긋남이 이슈 #77255로 열려 있다. 그래서 3.4.1에서 센서가 기다리는 시간은 `timeout`보다 길어질 수 있다.
- 재시도가 있다는 것은 태스크가 여러 번 돈다는 뜻이다. 문서 "Best Practices"는 태스크를 DB 트랜잭션처럼 다루라고 적는다. 재실행에 `INSERT`를 쓰지 말고, "최신 데이터"가 아니라 정해진 파티션을 읽고 쓰며(`data_interval_start`를 파티션으로), 태스크 안에서 `now()`로 핵심 계산을 하지 말라고 한다. 08번의 "순수한 태스크"와 같은 말이다.
- 재시도 간격과 백오프의 원리는 [reliability/06](../../reliability/06-retry-backoff-jitter/2-summary.md), 잡과 태스크의 타임아웃 계층은 [reliability/32](../../reliability/32-batch-and-job-time-bounds/2-summary.md)에 있다.

#### 실험 2: 재시도와 upstream_failed

DAG 둘을 `airflow dags test <dag_id> 2026-12-02`로 한 번씩 돌렸다. 모양은 둘 다 `extract >> transform >> [load, report]`이고 `report`만 `trigger_rule="all_done"`이다. `daily_fee`의 `transform`은 `retries=1`에 첫 시도만 실패하고, `daily_fee_broken`의 `transform_b`는 재시도 없이 실패한다.

(실험, Airflow 3.4.1 · SQLite 메타데이터 DB, 2027-01-01 — 태스크가 찍은 줄과 DB의 상태)

```text
RESULT extract 구간=[12-01 00:00, 12-02 00:00) logical_date=12-02 벽시계의 어제=12-31
RESULT transform try_number=1
RESULT transform try_number=2
RESULT load 실행
RESULT report 실행
RESULT extract_b 실행
RESULT report_b 실행
dag_run
   daily_fee | manual | 2026-12-02 | 2026-12-01 | 2026-12-02 | success
   daily_fee_broken | manual | 2026-12-02 | 2026-12-01 | 2026-12-02 | failed
task_instance (시도마다 한 줄)
   daily_fee | extract | 1 | success
   daily_fee | transform | 1 | up_for_retry
   daily_fee | load | 1 | success
   daily_fee | report | 1 | success
   daily_fee | transform | 2 | success
   daily_fee_broken | extract_b | 1 | success
   daily_fee_broken | transform_b | 1 | failed
   daily_fee_broken | load_b | 0 | upstream_failed
   daily_fee_broken | report_b | 1 | success
```

- `transform`은 두 번 돌았고 두 번째에 성공했다. `extract`는 다시 돌지 않았다. 재시도의 단위가 DAG가 아니라 태스크다.
- `transform_b`가 실패하자 `load_b`는 한 번도 돌지 않고(시도 0) `upstream_failed`가 됐다. `all_done`인 `report_b`는 돌아서 성공했다.
- `daily_fee_broken`의 실행은 `failed`다. 잎 둘 가운데 `load_b`가 `upstream_failed`이기 때문이다. `load_b`가 없었다면 잎은 `report_b` 하나이고 실행은 `success`였을 것이다(1절의 함정).
- `extract`가 찍은 줄: 구간은 12-01인데 "벽시계의 어제"는 12-31이다. 어제를 `now() - 1일`로 구하는 태스크는 이 실행에서 12-31을 계산한다.

#### 실험 4: 센서가 재시도하면 `timeout`은 어디서부터 세나

`PythonSensor` 하나를 `poke`와 `reschedule`로 한 번씩 돌렸다(`airflow dags test`). `timeout=8`초, 확인 간격 2초, `retries=1`, 재시도 간격 1초다. 조건은 계속 거짓이고, 세 번째 확인에서 한 번 예외를 낸다.

(실험, Airflow 3.4.1 · SQLite 메타데이터 DB, 2027-01-01 — 확인한 시각과 끝의 오류만 추림)

```text
== poke
첫 시도   22:52:55  22:52:57  22:52:59(예외)
재시도    22:53:00  22:53:02  22:53:04  22:53:06  22:53:08
AirflowSensorTimeout: Sensor has timed out; run duration of 8.004332146956585 seconds exceeds the specified timeout of 8.0.
== reschedule
첫 시도   22:53:18  22:53:20  22:53:22(예외)
재시도    22:53:23  22:53:25  22:53:28  22:53:30  22:53:32
AirflowSensorTimeout: Sensor has timed out; run duration of 8.787586 seconds exceeds the specified timeout of 8.0.
```

- 두 방식 모두 첫 확인부터 재면 약 13~14초 만에 끝났다. 오류가 적은 시간은 8초 남짓이다. 재시도가 시작된 때부터 다시 센 것이다.

### 5. 스케줄러가 죽었을 때 — 상태는 DB에 있다

```text
  스케줄러 A ──┐                     ┌── 워커 1 (태스크 실행, 심장 박동)
  스케줄러 B ──┼──→ 메타데이터 DB ←──┼── 워커 2
               │   dag_run · task_instance · job(심장 박동)
  A가 죽는다 → A의 job 심장 박동이 멈춘다
            → B가 "죽은 스케줄러가 넘긴 queued·running 태스크"를 찾아 맡는다(adopt). 못 맡으면 상태를 비워 다시 돌린다
```

- 스케줄러는 무엇을 돌렸는지를 자기 메모리에 두지 않는다. 실행과 태스크 인스턴스의 상태가 메타데이터 DB에 있으므로, 스케줄러가 죽어도 **끝난 태스크는 끝난 채로 남는다.** 다시 뜬 스케줄러는 DB를 읽고 이어 간다.
- 스케줄러 루프는 세 단계다(문서 "Scheduler"). 새 DAG 실행이 필요한 DAG를 찾아 실행을 만든다. 실행들을 살펴 돌릴 수 있는 태스크 인스턴스를 찾거나 실행을 끝낸다. 돌릴 태스크를 풀(pool)과 동시 실행 한도 안에서 실행기에 넘긴다.
- 스케줄러를 여럿 띄울 수 있다(2.0부터). 합의 알고리즘이나 ZooKeeper를 쓰지 않고 **메타데이터 DB의 행 락**으로 조정한다. 문서는 그 까닭을 운영 표면을 작게 두려는 것이라고 적는다.
  - 태스크를 `scheduled`에서 실행기로 넘기는 구간은 한 번에 스케줄러 하나만 들어간다. 풀 테이블의 행마다 쓰기 락을 잡는다(`SELECT … FOR UPDATE NOWAIT`에 가까운 질의). 소스를 보면 살펴볼 실행과 고아 태스크의 행을 집을 때는 `SKIP LOCKED`로 다른 스케줄러가 잡은 행을 건너뛴다. 행 락의 원리는 [database/15](../../database/15-two-phase-locking-and-deadlock/2-summary.md).
  - 그래서 DB가 이 두 절을 지원해야 한다. 문서가 드는 것은 PostgreSQL 12+와 MySQL 8.0+다.
- 죽은 스케줄러는 심장 박동으로 알아낸다. 마지막 박동이 `scheduler_health_check_threshold`(기본 30초)보다 오래되면 죽은 것으로 보고, `orphaned_tasks_check_interval`(기본 300초)마다 그 스케줄러가 넘긴 `queued`·`running` 태스크를 다른 스케줄러가 맡는다. 문서는 그동안에도 **태스크는 계속 돈다**고 적는다. 워커가 스케줄러와 따로 있는 구성에서 그렇다(해석 — 문서 "Architecture Overview"는 기본 설치에서 워커가 스케줄러의 일부일 수 있다고 적는다).
  - 소스(`scheduler_job_runner.py`의 `adopt_or_reset_orphaned_tasks`)는 실행기가 맡지 못한 태스크 인스턴스의 상태를 비워 다음 시도로 넘긴다. 즉 이어받지 못하면 **다시 돈다**.
- 워커가 죽는 경우는 태스크 인스턴스의 심장 박동으로 잡는다. `task_instance_heartbeat_timeout`(기본 300초) 동안 박동이 없으면 스케줄러가 그 태스크를 실패로 처리하거나, 재시도가 남았으면 다시 돌린다(문서 "Task Instance Heartbeat Timeout" — 예전 이름은 좀비 태스크).

이어받지 못한 태스크와 워커를 잃은 태스크의 복구 수단은 "다시 돌리기"다. 어디까지 했는지를 태스크 안쪽까지 기억하지는 않는다. 실행 이력을 재생해 함수의 중간부터 이어 가는 엔진은 다른 종류의 도구이고 이 글의 범위 밖이다. Airflow는 3.3부터 "Resumable Tasks"로 태스크 하나가 바깥 잡의 ID를 남겼다가 재시도 때 다시 붙는 기능을 따로 둔다.

#### 실험 3: 도중에 죽은 스케줄러를 다른 스케줄러가 잇는다 (모형)

Airflow가 아니라 같은 구조를 Python과 SQLite로 만든 모형이다. 상태 테이블 셋(`dag_run`에 `(dag_id, logical_date)` 유일 제약 · `task_instance` · 심장 박동을 적는 `job`)만 둔다. 스케줄러 A가 `transform`의 결과를 쓴 직후, 상태를 `success`로 적기 전에 `os._exit(9)`로 죽는다. 60초 뒤 스케줄러 B가 뜬다. 이 모형은 스케줄러가 태스크를 직접 돌리므로, 스케줄러가 죽으면 태스크도 함께 죽는다.

(실험, Python 3.12.3 · SQLite, 2027-01-01 — 두 번 돌려 출력이 같았다)

```text
== transform 의 출력 방식: append
[A] 실행 2026-12-03 를 만들었다
[A] extract success
[A] transform 의 결과를 쓴 직후, 상태를 적기 전에 죽는다
   스케줄러 A 의 종료 코드 9
[B] 실행 2026-12-03 는 이미 있다 — 새로 만들지 않는다
[B] 주인이 죽은 running 태스크 transform → 상태를 비우고 다시 돌린다
[B] extract 는 이미 success — 건너뛴다
[B] transform success
[B] load success
   태스크마다 실제로 돈 횟수: {'extract': 1, 'load': 1, 'transform': 2}
   시도 횟수(기록): {'extract': 1, 'transform': 2, 'load': 1}
   daily_fee: [('2026-12-03', 2, 200)]
== transform 의 출력 방식: overwrite
   태스크마다 실제로 돈 횟수: {'extract': 1, 'load': 1, 'transform': 2}
   daily_fee: [('2026-12-03', 1, 100)]
```

- B는 실행을 새로 만들지 않았고(유일 제약), 끝난 `extract`를 건너뛰었다. 상태가 DB에 있어서 가능한 일이다.
- `transform`은 실제로 두 번 돌았다. 스케줄러는 "결과는 썼지만 상태를 못 적은" 것과 "시작도 못 한" 것을 가르지 못한다.
- 출력이 append면 같은 날짜에 2행·200건이 됐고, 덮어쓰기면 1행·100건이었다(overwrite 쪽의 앞부분 출력은 append와 같아 줄였다). 스케줄러가 줄 수 있는 것은 "적어도 한 번"이고, "한 번 돈 것과 같은 결과"는 태스크가 만든다.

## 쓰이는 자료구조·알고리즘

- **DAG와 위상 정렬** — "상류가 모두 끝난 태스크부터"는 진입 차수가 0인 점부터 꺼내는 칸(Kahn) 알고리즘과 같다. 순환이 있으면 순서를 만들 수 없다. [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md) · DFS로 구하는 법은 [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md)
- **상태 기계** — 태스크 인스턴스는 정해진 상태 사이만 옮겨 간다(1절 그림). 잡 실행 이력을 상태 기계로 보는 것은 [reliability/31 §3](../../reliability/31-batch-job-restart-and-checkpoint/2-summary.md)과 같다.
- **반열린 구간** — 데이터 구간 `[start, end)`는 끝을 포함하지 않는다. 데이터 구간 시간표에서는 이웃한 구간이 겹치지도 비지도 않아서, 스케줄 범위 안의 시각마다 그것을 담는 구간이 하나로 정해진다.
- **유일 키로 회차 선점** — `(dag_id, logical_date)` 유일 제약이 같은 회차의 실행을 하나로 만든다. [reliability/30-scheduler-and-cron-ha](../../reliability/30-scheduler-and-cron-ha/2-summary.md)
- **행 락과 `SKIP LOCKED`** — 여러 스케줄러가 같은 행을 두 번 집지 않게 한다. [database/15-two-phase-locking-and-deadlock](../../database/15-two-phase-locking-and-deadlock/2-summary.md)
- **심장 박동과 제한 시간** — 죽은 스케줄러와 죽은 워커를 "한동안 소식이 없다"로 판정한다. 느린 것과 죽은 것을 구분할 수 없다는 한계도 같다.

## 적용 — 풀어나가는 법

### 1. 태스크가 구간만 보게 만든다

쉬운 예: 급식실 보충 조리는 "오늘 날짜"가 아니라 주문서에 적힌 날짜의 식단표를 본다. 잡도 같다. 실행이 건네준 구간만 본다.

- [ ] 읽을 범위를 `data_interval_start`·`data_interval_end`에서 계산하나? `now()`·`CURRENT_DATE`·"가장 최근 파일"을 쓰지 않나?
- [ ] 쓸 파티션도 구간에서 정하나? 그 파티션을 덮어쓰나([08번](../08-idempotent-pipelines-and-backfill/2-summary.md))?
- [ ] 시간표를 명시했나? cron 문자열만 두면 Airflow 3에서는 폭 0인 구간이 온다.
- [ ] 손으로 띄운 실행에서도 맞는 구간이 오나? 수동 실행은 구간 규칙이 다르다(2절).
- [ ] 캐치업을 켤지 끌지를 잡의 계약으로 정했나? 기본값에 맡기지 않았나?

### 2. DAG의 모양 (Airflow 3.4 — 실험 2의 DAG를 줄인 것)

```python
import datetime
import pendulum
from airflow.sdk import DAG, task
from airflow.timetables.interval import CronDataIntervalTimetable

with DAG(
    "daily_fee",
    schedule=CronDataIntervalTimetable("0 0 * * *", timezone="UTC"),   # 구간이 있는 시간표를 명시
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=True,                       # 빈 날이 결함인 잡
    max_active_runs=2,                  # 따라잡을 때 한꺼번에 몰리지 않게
):
    @task(retries=2, retry_delay=datetime.timedelta(minutes=5))
    def transform(data_interval_start=None, data_interval_end=None):
        # 읽을 범위와 쓸 파티션을 구간에서만 정한다. 같은 구간이면 몇 번 돌아도 같은 결과
        overwrite_partition(start=data_interval_start, end=data_interval_end)

    extract() >> transform() >> load()
```

- `extract`·`load`·`overwrite_partition`의 몸은 줄였다. 위 모양에서 `retries`·`catchup`·`max_active_runs`의 값은 예시다.

### 3. 멈췄다 켜기 전에 정할 것

1. 멈춘 동안의 구간이 필요한가. 필요하면 `catchup=True`이거나, 켠 뒤 그 범위를 백필한다.
2. 따라잡는 실행이 한꺼번에 몇 개 돌아도 되나. `max_active_runs`와 풀로 상한을 둔다. 회복 직후가 가장 약한 순간이다([reliability/30](../../reliability/30-scheduler-and-cron-ha/2-summary.md) 장애 5).
3. 같은 테이블의 앞 파티션에 기대는 잡인가. 그렇다면 `depends_on_past=True`로 앞 실행의 같은 태스크가 성공해야 돌게 한다. CLI 도움말은 이 경우 백필을 최근 것부터 거꾸로 돌리는 `--run-backwards`를 지원하지 않는다고 적는다.
4. 과거 실행에서는 돌면 안 되는 태스크(알림 메일 등)가 있나. `LatestOnlyOperator` 아래에 두면 최신 실행이 아닐 때 하류를 건너뛴다.

### 4. 확인하는 명령

```sh
# 어느 날짜의 실행이 있고 없는가 — logical_date 열에서 빈 날을 찾는다
airflow dags list-runs daily_fee
# 한 실행 안에서 어느 태스크가 어떤 상태인가
airflow tasks states-for-dag-run daily_fee 2026-12-02T00:00:00+00:00
# 백필이 만들 실행을 미리 본다(만들지 않는다)
airflow backfill create --dag-id daily_fee --from-date 2026-12-01 --to-date 2026-12-03 --dry-run
# 스케줄러가 살아 있나(심장 박동)
airflow jobs check --job-type SchedulerJob
```

- 위의 셋은 실험 환경에서 돌려 본 명령이다. `airflow jobs check`는 도움말만 확인했다(스케줄러를 띄우지 않았다).
- 실행이 있고 `success`라는 것은 "그 태스크들이 오류 없이 끝났다"까지만 말한다. 구간의 데이터가 맞게 들어갔는지는 행 수 대조로 본다([10번](../10-data-quality-and-data-observability/2-summary.md)).

## 장애 시나리오와 대처

### 1. 멈췄다 켠 DAG가 놓친 날을 건너뛴다 → 파티션이 빈다

- **현상**: 스케줄러 장애나 DAG 일시 정지 뒤, 가장 최근 하루를 뺀 나머지 날의 일별 지표가 0이거나 빈칸이다.
- **보이는 형태**: 실행 목록에 그 날짜의 실행이 없다. 실패한 실행도 없어 경보가 울리지 않는다. 실험 1: `catchup=False`에서 실행 하나만 생겼다.
- **원인**: Airflow 3의 기본은 캐치업을 하지 않는 것이다. `catchup`을 적지 않은 DAG는 2에서 올라오면 같은 코드로 동작이 바뀐다.
- **대처**: 빈 날이 결함인 잡은 `catchup=True`를 명시한다. 이미 빈 날은 그 범위를 백필한다. "마지막으로 성공한 구간의 끝"이 기준보다 오래되면 울리는 경보를 둔다.

### 2. 다시 돈 과거 실행이 전부 같은 날을 계산한다

- **현상**: 사흘 치를 따라잡았더니 어제 파티션만 세 번 덮이고 앞의 이틀은 그대로 비어 있다. append 잡이면 어제 숫자가 몇 배가 된다.
- **보이는 형태**: 실행은 날짜별로 다 있고 전부 `success`다. 실험 2: 구간은 12-01인데 벽시계의 어제는 12-31이었다.
- **원인**: 태스크가 구간이 아니라 `now()`·`CURRENT_DATE`로 날짜를 구한다. 제때 돌 때만 우연히 맞았다.
- **대처**: 읽고 쓸 범위를 `data_interval_start`·`data_interval_end`에서만 구한다. 고치기 전까지는 캐치업을 끄고 과거를 돌리지 않는다.

### 3. 버전을 올린 뒤 파티션이 하루씩 밀린다

- **현상**: Airflow 2에서 3으로 올린 다음 날부터 대시보드의 "어제"가 비고, 방금 시작된 "오늘"이 거의 빈 채로 찍힌다.
- **보이는 형태**: 잡은 같은 시각에 돌고 성공한다. `{{ ds }}`가 하루 뒤의 날짜다. 실험 1: 12-04 00:00 실행의 논리 날짜가 12-03에서 12-04로 바뀐다.
- **원인**: cron 문자열의 기본 시간표가 데이터 구간에서 트리거로 바뀌었다(`create_cron_data_intervals`의 기본 `False`).
- **대처**: 시간표를 `CronDataIntervalTimetable`로 명시하거나 설정을 `True`로 둔다. 업그레이드 문서도 옛 동작을 지키려면 이 설정을 명시하라고 적는다. 올리기 전에 실행 하나의 구간을 찍어 비교한다.

### 4. 센서가 워커 자리를 다 차지해 아무것도 돌지 않는다

- **현상**: 상류 파일이 늦은 날, 관계없는 DAG의 태스크까지 `scheduled`나 `queued`에서 움직이지 않는다. 워커의 CPU는 거의 쓰이지 않는다.
- **보이는 형태**: `running` 태스크의 대부분이 센서다. `queued`가 오래되면 `task_queued_timeout`(기본 600초)에 걸려 재시도되거나 실패한다.
- **원인**: `poke` 방식 센서는 기다리는 내내 워커 자리를 쥔다.
- **대처**: 확인 간격이 긴 센서는 `reschedule`이나 지연 가능한 방식으로 바꾼다. 센서에 `timeout`을 두고, 센서 전용 풀로 자리 수를 가둔다.

### 5. 워커나 스케줄러가 죽은 뒤 태스크가 다시 돌아 행이 두 배가 된다

- **현상**: 노드 교체가 있던 날의 지표가 정확히 2배다.
- **보이는 형태**: 그 태스크의 시도가 2 이상이다. 같은 파티션에 행이 겹친다. 실험 3: append에서 2행·200건.
- **원인**: 심장 박동이 끊긴 태스크를 스케줄러가 다시 돌렸다(워커가 죽은 경우에는 재시도가 남아 있을 때). 첫 시도는 결과를 이미 쓴 뒤였다.
- **대처**: 출력을 구간 단위 덮어쓰기로 바꾼다([08번](../08-idempotent-pipelines-and-backfill/2-summary.md)). 바깥 시스템에 잡을 던지는 태스크는 같은 잡이 두 번 제출되지 않게 잡 ID를 구간에서 만든다.

## 핵심 문장

- 오케스트레이터는 cron이 모르는 세 가지를 맡는다. 작업의 의존 순서, 실행이 맡은 데이터 구간, 놓친 실행이다.
- "무슨 데이터인가"(데이터 구간·논리 날짜)와 "언제 도는가"(실행 시각)는 다른 값이다. 태스크가 구간만 보면 늦게 돌든 다시 돌든 결과가 같다.
- 같은 cron 표현도 시간표에 따라 논리 날짜가 하루 다르다. Airflow 3의 기본은 폭 0인 트리거 시간표이고 캐치업은 꺼져 있다.
- 재시도의 단위는 태스크다. 상류가 실패하면 하류는 돌지 않고 `upstream_failed`가 되며, 실행의 성패는 잎 태스크가 정한다.
- 스케줄러의 상태는 메타데이터 DB에 있어서 죽어도 이어 갈 수 있다. 다만 복구는 "다시 돌리기"이므로 중복 없는 결과는 태스크의 덮어쓰기가 만든다.

## 관련 주제·근거

- 선행
  - [07-batch-stream-architectures](../07-batch-stream-architectures/2-summary.md) — 배치 경로와 재처리
  - [reliability/30-scheduler-and-cron-ha](../../reliability/30-scheduler-and-cron-ha/2-summary.md) — 회차 선점, 놓친 실행의 세 정책, 쿠버네티스 CronJob
  - [reliability/31-batch-job-restart-and-checkpoint](../../reliability/31-batch-job-restart-and-checkpoint/2-summary.md) — 잡 하나의 재시작, 실행 이력, 시간대와 DST
- 후속·연결
  - [08-idempotent-pipelines-and-backfill](../08-idempotent-pipelines-and-backfill/2-summary.md) — 이 글의 구간을 파티션으로 받아 덮어쓰기, 백필
  - [10-data-quality-and-data-observability](../10-data-quality-and-data-observability/2-summary.md) — 초록인데 비어 있는 실행을 잡는 검사
  - [11-data-lineage](../11-data-lineage/2-summary.md) — 잡·실행 단위의 계보
  - [reliability/32-batch-and-job-time-bounds](../../reliability/32-batch-and-job-time-bounds/2-summary.md) — 태스크·실행의 타임아웃, 동시 실행 상한
  - [reliability/06-retry-backoff-jitter](../../reliability/06-retry-backoff-jitter/2-summary.md) · [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md)
  - [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md) · [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md) · [database/15](../../database/15-two-phase-locking-and-deadlock/2-summary.md) · [os/27](../../os/27-event-based-concurrency/2-summary.md)
- 문서와 소스(Apache Airflow 저장소의 태그 `3.4.1`에서 원문을 받아 읽었다, 2027-01-01. 공개 문서의 자리는 <https://airflow.apache.org/docs/apache-airflow/stable/>)
  - `core-concepts/dag-run.rst` "Dag Runs" — 실행의 끝 상태와 잎 태스크, Data Interval, 수동 실행의 구간, Catchup, Backfill
  - `authoring-and-scheduling/timetable.rst` "Timetables" — 트리거 시간표와 데이터 구간 시간표의 차이, 캐치업의 동작, `run_after`
  - `core-concepts/tasks.rst` "Tasks" — 상태 목록과 옮겨 가는 길, Timeouts(`SFTPSensor` 예), Task Instance Heartbeat Timeout
  - `core-concepts/dags.rst` — Trigger Rules, Latest Only, Depends On Past
  - `core-concepts/sensors.rst` · `authoring-and-scheduling/deferring.rst` — `poke`·`reschedule`, 지연 가능한 연산자와 트리거러
  - `core-concepts/backfill.rst` — 다시 처리하는 방식 셋, 백필의 `max_active_runs`
  - `administration-and-deployment/scheduler.rst` — 스케줄러 루프, 여러 스케줄러와 행 락, DB 요건, 고아 태스크
  - `core-concepts/overview.rst` — 구성 요소 · `faq.rst` "What does `execution_date` mean?" · `best-practices.rst` "Creating a task" · `templates-ref.rst`(`ds`) · `core-concepts/resumable-tasks.rst`(3.3.0)
  - `installation/upgrading_to_airflow3.rst` — 3.0에서 바뀐 기본값 둘(`catchup_by_default`·`create_cron_data_intervals`)
  - `config_templates/config.yml` — 이 글의 기본값(`default_task_retries` 0 · `default_task_retry_delay` 300 · `max_task_retry_delay` 86400 · `max_active_runs_per_dag` 16 · `scheduler_health_check_threshold` 30 · `orphaned_tasks_check_interval` 300 · `task_instance_heartbeat_timeout` 300 · `task_queued_timeout` 600)
  - 이슈 [apache/airflow#77255](https://github.com/apache/airflow/issues/77255) — 재시도 때 센서의 `timeout`이 다시 시작된다(2026-11-18 등록, 2027-01-01에 열려 있음)
  - 소스 `models/dagrun.py`(유일 제약 둘) · `jobs/scheduler_job_runner.py`(`adopt_or_reset_orphaned_tasks`, `skip_locked=True`) · `utils/state.py`(`adoptable_states`) · Task SDK `sdk/bases/sensor.py`(`timeout`·`execution_timeout`의 설명)
- 실험 목록(저장소 밖 임시 자리, 리눅스 x86_64, 2027-01-01)
  - 1 `exp1_timetable.py` — Airflow 3.4.1을 가상 환경에 설치(PyPI, 공식 constraints 파일)해 두 시간표의 `next_dagrun_info`를 부름. "지금"은 `utcnow`를 바꿔 끼워 고정
  - 2 `dags/daily_fee.py` + `airflow dags test` — 재시도·`upstream_failed`·`all_done`·수동 실행의 구간. 상태는 SQLite 메타데이터 DB를 읽음. 스케줄러·워커 프로세스는 띄우지 않았다(`dags test`는 한 프로세스에서 돈다)
  - `airflow backfill create … --dry-run` — 기본값과 `--reprocess-behavior completed`
  - 3 `exp3_scheduler_death.py` — Python 3.12.3 + SQLite 모형. Airflow의 스케줄러를 죽인 실험이 아니다
  - 4 `dags/sensor_modes.py` + `airflow dags test` — `PythonSensor`를 `poke`·`reschedule`로 돌려 재시도 뒤의 `timeout`을 봄
- 돌리지 않은 것: 스케줄러 둘을 띄워 하나를 죽이는 실험, 센서의 세 방식에서 워커 자리 수를 재는 실험, 백필을 끝까지 돌리는 실험. 이 부분은 문서와 소스의 인용이다.
