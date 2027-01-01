# 로드맵의 새 주제 — data-engineering 기록

새 주제를 쓸 때마다 절 하나를 덧붙인다. 기존 글은 고치지 않았고, 넣으면 좋은 링크는 "넣을 링크"에만 적었다.

## 18-workflow-orchestration-and-dag-scheduling — 워크플로 오케스트레이션과 DAG 스케줄링 (2026-12-31)

### 범위

잡 여러 개를 어떤 순서로, 어느 날짜의 데이터에 대해 돌릴지를 정하는 스케줄러 쪽이다. 작업 의존 그래프와 태스크 인스턴스의 상태(`trigger_rule` · `upstream_failed` · 잎 태스크로 정하는 실행의 끝 상태), 데이터 구간 · 논리 날짜 · 실행 시각의 구분과 두 시간표(트리거 · 데이터 구간), 캐치업과 백필(이미 있는 실행을 논리 날짜로 본다), 센서의 세 방식과 재시도 · 시간 설정, 스케줄러와 워커가 죽었을 때(상태는 메타데이터 DB · 행 락으로 여러 스케줄러 · 고아 태스크를 맡거나 다시 돌림). 기준 판은 Apache Airflow 3.4.1(2026-12-11 릴리스 — 릴리스 노트와 PyPI 의 날짜. GitHub 릴리스 글은 12-14 에 올라왔다)이다.

파일: `1-question.md`(질문 10) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 7 · 새 질문 N1 · 통합 Q10) · `metadata.md`. 영역 목록은 `curriculum.md` 18a.3절의 08 앞에 줄을 더하고 생성기로 `cs/data-engineering/README.md` 를 다시 만들었다(줄의 요지 끝에 "읽는 자리: 07 뒤 · 08 앞"). 이 영역의 기존 주제에는 `4-study.md` 가 없어, 꼴은 `cs/os/28` 과 `cs/README.md` 9절을 따랐다.

### 이미 있어 뺀 것과 가리킨 글

| 뺀 것 | 가리킨 글 |
|---|---|
| 스케줄러 프로세스의 이중화(리더 · 락 · 회차 선점) · 놓친 실행의 세 정책 · 쿠버네티스 CronJob | `reliability/30` — 여기는 캐치업의 켜고 끔이 세 정책의 어느 것인지만 |
| 잡 하나의 청크 커밋 · 체크포인트 · 실행 이력의 상태 기계 · 시간대와 DST | `reliability/31` |
| Airflow 의 `execution_timeout` · `dagrun_timeout` · `max_active_runs` · 심장 박동 시간 초과 · Deadline Alerts | `reliability/32`(Airflow 3.3 문서로 이미 다룬다) — 여기는 센서의 시간 설정 셋과 기본값 표만 |
| 재시도 간격과 백오프 · 지터의 원리 | `reliability/06` |
| 순수한 태스크 · 파티션 덮어쓰기 · 백필의 뜻 · 시점별 규칙 · 늦게 온 데이터 | `data-engineering/08` — 여기는 스케줄러가 백필 실행을 만드는 규칙(다시 처리하는 방식 셋 · 동시 실행 상한 · 논리 날짜)만 |
| 위상 정렬과 칸 알고리즘 · 순환 탐지 | `data-structure/34` · `algorithm/12` |
| 행 락 · `SKIP LOCKED` 의 원리 | `database/15` |
| 이벤트 루프 | `os/27` |

실행 이력을 재생해 함수의 중간부터 이어 가는 엔진(durable execution — 분석이 `distributed/40` 으로 제안한 주제)은 쓰지 않았다. 경계를 한 문단으로만 적었다(Airflow 3.3 의 Resumable Tasks 를 한 줄 언급). Dagster · Prefect · Luigi 같은 다른 오케스트레이터, 자산(asset) 기반 스케줄, 동적 태스크 매핑, XCom, 실행기의 종류는 범위 밖이라 쓰지 않았다.

### 연 출처

모두 저장소 `apache/airflow` 의 태그 `3.4.1` 에서 원문을 받았다(2027-01-01 — 아래 "확인하지 못한 것"의 날짜 메모 참고).

| 출처 | 본 것 |
|---|---|
| `airflow-core/docs/core-concepts/dag-run.rst` | 실행의 끝 상태와 잎 태스크(`all_done` 잎의 경고) · Data Interval(3 의 기본 시간표) · 수동 실행의 구간 · Catchup · Backfill · 태스크 다시 돌리기 |
| `…/authoring-and-scheduling/timetable.rst` | 트리거 시간표와 데이터 구간 시간표의 차이 · 캐치업의 동작과 `max_active_runs` · `run_after` 와 `run_id` |
| `…/core-concepts/tasks.rst` | 상류 · 하류의 뜻 · 상태 목록과 옮겨 가는 길 · Timeouts(`SFTPSensor` 예) · Task Instance Heartbeat Timeout |
| `…/core-concepts/dags.rst` | Trigger Rules · Latest Only · Depends On Past |
| `…/core-concepts/sensors.rst` · `…/authoring-and-scheduling/deferring.rst` | `poke` · `reschedule` 와 고르는 기준 · 센서 매개변수 · 워커 자리 100개의 예 · 트리거러 |
| `…/core-concepts/backfill.rst` | 다시 처리하는 방식 셋 · 백필의 `max_active_runs` · dry run |
| `…/administration-and-deployment/scheduler.rst` | 스케줄러 루프 세 단계 · 여러 스케줄러와 행 락 · DB 요건 · `orphaned_tasks_check_interval` 의 설명 |
| `…/core-concepts/overview.rst` · `faq.rst` · `best-practices.rst` · `templates-ref.rst` · `…/core-concepts/resumable-tasks.rst` · `…/installation/upgrading_to_airflow3.rst` | 구성 요소 · `execution_date` 의 뜻 · 태스크를 트랜잭션처럼 · `ds` 의 정의 · durable execution 의 정의 · 3.0 에서 바뀐 기본값 둘 |
| `airflow-core/src/airflow/config_templates/config.yml` | 글에 적은 기본값 여덟과 `create_cron_data_intervals` · `catchup_by_default` |
| `…/models/dagrun.py` · `…/jobs/scheduler_job_runner.py` · `…/utils/state.py` | `dag_run` 의 유일 제약 둘 · `adopt_or_reset_orphaned_tasks` · `skip_locked=True` · `adoptable_states` |

받아 두었지만 글에 쓰지 않은 것: `cron.rst`(프리셋 표) · `asset-scheduling.rst`.

문서끼리 어긋난 곳이 하나 있다. `scheduler.rst` 는 "`@daily` 잡은 그날이 끝난 뒤에 돈다"고만 적는데, `dag-run.rst` · `timetable.rst` · `config.yml` 은 3 의 기본이 폭 0 인 트리거 시간표라고 적는다. 실험 1 이 뒤쪽과 같아 뒤쪽을 기준으로 삼고, 글에 어긋남을 그대로 적었다.

### 돌린 실험

Airflow 3.4.1 을 저장소 밖 임시 자리의 가상 환경에 설치해(PyPI · 공식 constraints 파일 · Python 3.12.3 · SQLite 메타데이터 DB) 돌렸다. Docker 는 쓰지 않았다.

1. 두 시간표 클래스(`CronTriggerTimetable` · `CronDataIntervalTimetable`)에 `0 0 * * *` 를 주고 `next_dagrun_info` 를 차례로 부름 — cron 문자열만 적은 DAG 의 시간표, `catchup` 켬 · 끔, 앞선 실행이 없을 때와 멈췄다 켰을 때. "지금"은 `utcnow` 를 바꿔 끼워 고정.
2. `airflow dags test` 로 DAG 둘을 한 번씩 — 재시도(`try_number` 1 → 2) · `upstream_failed` · `all_done` · 잎 태스크로 정해지는 실행의 끝 상태 · 수동 실행의 구간(`logical_date` 12-02 에 구간 `[12-01, 12-02)`). 상태는 메타데이터 DB 에서 읽음.
3. `airflow backfill create … --dry-run` — 기본값에서 이미 실행이 있는 논리 날짜가 빠지고 `--reprocess-behavior completed` 에서 들어옴.
4. Python + SQLite 모형 — 스케줄러가 태스크의 결과를 쓴 직후 죽고 다른 스케줄러가 이어받음(append 2행 · 덮어쓰기 1행). Airflow 가 아닌 모형임을 글에 밝혔다.
5. (출처 대조에서 더함 — 글의 실험 4) `PythonSensor` 를 `poke` · `reschedule` 로 `airflow dags test` — 재시도 뒤 `timeout` 이 두 방식 모두 처음부터 다시 세어졌다. 문서의 설명과 다르다.

### 돌리지 못한 것

- Airflow 스케줄러를 둘 띄워 하나를 죽이는 실험(고아 태스크를 맡는 것 · 다시 돌리는 것) — 문서와 소스의 인용으로 적었다.
- 센서의 세 방식에서 워커 자리 수를 재는 실험 · 백필을 끝까지 돌리는 실험 · `airflow jobs check`(도움말만 확인).

### 넣을 링크

| 기존 글 | 자리 | 넣을 한 줄 |
|---|---|---|
| `cs/data-engineering/07-batch-stream-architectures/2-summary.md` | "관련 주제·근거"의 후속 목록 | 18 — 배치 잡의 순서와 데이터 구간을 정하는 스케줄러 |
| `cs/data-engineering/08-idempotent-pipelines-and-backfill/2-summary.md` | "관련 주제·근거"의 선행 목록(또는 "해결하는 문제"의 실무 예에서 Airflow 가 처음 나오는 줄) | 18 — `ds` 가 어디서 오나(데이터 구간 · 논리 날짜), 캐치업과 백필 실행이 만들어지는 규칙 |
| `cs/reliability/30-scheduler-and-cron-ha/2-summary.md` | "관련 주제·근거"의 후속 목록 | 18 — 놓친 실행의 세 정책이 DAG 스케줄러의 캐치업에서 어떻게 보이나 |
| `cs/reliability/32-batch-and-job-time-bounds/2-summary.md` | "3. Airflow 예" 절의 `schedule` 주석 근처 또는 "관련 주제·근거" | 18 — Airflow 3 의 기본 시간표와 데이터 구간 |
| `cs/data-structure/34-dependency-resolver/2-summary.md` | "워크플로 스케줄러(Airflow 류 DAG)" 불릿 | 18 — 태스크 상태와 `trigger_rule` |

### 확인하지 못한 것

- 날짜: 이 주제의 초안 날짜는 묶음의 기준일(2026-12-31)로 적었다. 출처를 받고 실험을 돌린 PC 의 시계는 2027-01-01 이어서 글의 실험 라벨과 열람 날짜는 2027-01-01 이다.
- "Airflow 2 에서는 데이터 구간 시간표가 기본이었다"는 3.0 업그레이드 문서의 "is now `False` by default" 에 기댄 것이고 2.x 의 설정 파일을 따로 열지는 않았다.
- 백필 dry-run 에서 빠진 논리 날짜 12-02 의 구간 `[12-02, 12-03)` 이 실제로 비는지는 백필을 끝까지 돌려 확인하지 않았다(글에 "해석"으로 적었다).
- 스케줄러가 고아 태스크를 맡지 못했을 때 "상태를 비워 다음 시도로 넘긴다"는 소스(`adopt_or_reset_orphaned_tasks`)를 읽은 것이고 실행으로 확인하지 않았다. 실행기마다 맡을 수 있는 조건은 보지 않았다.
- 트리거 시간표에 `interval=` 을 주었을 때의 논리 날짜(문서는 `trigger_time - interval`)는 돌려 보지 않아 글에 쓰지 않았다.

### 출처 대조

정리 글의 문장(코드 밖 약 225개 — 예시와 풀이 포함)을 읽으며 그 가운데 사실 문장을 태그 `3.4.1` 의 문서 · 소스를 새로 받아 견주고, 실험 1 ~ 3 과 백필 dry-run 을 새 가상 환경에서 다시 돌려 같은 결과를 얻었다. 고친 것: 릴리스 날짜(12-14 → 12-11) · 센서의 재시도가 `timeout` 을 다시 세지 않는다는 문장(문서에는 그렇게 적혀 있으나 3.4.1 의 동작은 다르다 — 실험 4 와 이슈 #77255) · `execution_timeout` 이 확인 한 번의 상한이라는 말은 `reschedule` 에서만 맞음 · 논리 날짜가 `data_interval_start` 와 같다는 말은 스케줄된 실행에 한함 · 사흘을 따라잡거나 건너뛴 예에서 비는 날은 사흘이 아니라 앞의 이틀 · 심장 박동이 끊긴 태스크는 재시도가 남았을 때만 다시 돎 · 태스크가 계속 도는 것은 워커가 따로 있는 구성의 이야기. 질문 3 · 8 · 9 에는 답이 하나로 정해지도록 조건을 더했다. 남은 약한 곳: 스케줄러를 실제로 죽이는 실험이 없어 고아 태스크의 처리는 소스와 문서의 인용이고, 센서의 `timeout` 은 지연 가능한 방식에서 돌려 보지 않았다(이슈에는 같은 동작이라고 적혀 있다).
