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

## 19-transformation-layers-and-semantic-layer — 변환의 층과 시맨틱 레이어 (2026-12-31)

### 범위

원본에서 마트까지 가는 변환 SQL을 어떻게 나누고 검사하며, 그 위의 지표를 어디에 정의하나다. 변환의 층(dbt 문서의 정제 · 중간 · 마트와 층마다 하는 일 · 하지 않는 일 · 저장 방식, 메달리온의 bronze · silver · gold와의 대응), 모델과 `ref` · `source`(의존 그래프가 코드에서 나온다), 단위 테스트와 데이터 테스트의 차이(`dbt build`의 순서, 서로 못 보는 결함), 시맨틱 레이어(식을 두는 세 자리, 엔티티 · 차원 · 지표, 비율 지표의 재계산, fan-out 조인의 거절, 대가). 기준 판은 dbt Core 1.12.8(PyPI 2026-12-02) · dbt-duckdb 1.12.0 · dbt-metricflow 0.16.0 / metricflow 0.214.0 · DuckDB 2.0.1이다.

파일: `1-question.md`(질문 10) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 6 · 새 질문 없음 · 통합 Q10) · `metadata.md`. 영역 목록은 `curriculum.md` 18a.2절의 04 뒤(13 앞)에 줄을 더하고 생성기로 `cs/data-engineering/README.md`를 다시 만들었다(줄의 요지 끝에 "읽는 자리: 04 뒤", 등급은 권장).

### 이미 있어 뺀 것과 가리킨 글

| 뺀 것 | 가리킨 글 |
|---|---|
| 분석 저장소의 층 그림 · 원본 적재 층 · ETL과 ELT · 층 이름이 팀마다 다르다는 것 | `data-engineering/02` §2 · §3 — 여기는 그 위의 변환 층을 나누는 규칙만. dbt의 staging이 02번의 "raw·staging"과 다른 층을 가리킨다는 것을 한 줄로 적었다 |
| 데이터 테스트의 정의(실패 행을 고르는 select) · 내장 검사 넷 · `severity` · 차단과 경고 | `data-engineering/10` §2 · §3 — 여기는 단위 테스트와의 차이만 |
| grain · 가산 · 비가산 지표 · 팩트끼리 조인하지 않기(drill-across) | `data-engineering/03` §2 ~ §4 |
| 지표를 무엇으로 정의하나 · 비율 지표의 두 평균 · 델타 방법 | `data-analysis/16` |
| "대시보드마다 숫자가 다르다"의 원인 후보 표 | `data-engineering/16` §5 — 여기는 구조적 대처 |
| 다의어("활성")의 전역 정의와 소유 | `data-engineering/15` |
| 스키마 · 의미의 계약, 계보 수집 | `data-engineering/09` · `11` |
| 의존 그래프의 위상 정렬, 스케줄러의 데이터 구간 | `data-structure/34` · `data-engineering/18` |
| 좋은 단위 테스트의 조건 | `testing/02` |

쓰지 않은 것: dbt의 증분 모델과 스냅샷, 모델 계약(contract)과 버전, 매크로와 패키지, Jinja, 익스포저, 저장된 질의와 캐시, 누적 · 전환 · 파생 지표의 세부, time spine의 쓰임, Looker(LookML) · Cube 같은 다른 시맨틱 레이어 제품, dbt v2 엔진. 정리 글의 분량 상한 때문에 처음 쓴 "정제 층에서 조인 · 집계를 했을 때"의 장애 항목과 정제 · 마트 모델의 SQL 전문은 뺐다(규칙은 1절의 표와 실험 1의 설명에 남아 있다).

### 연 출처

dbt 문서는 저장소 `dbt-labs/docs.getdbt.com`의 `current` 브랜치(받은 날의 머리 커밋 2026-12-24)에서 마크다운 원문을 받았다. 받은 PC의 시계는 2027-01-01이다(아래 "확인하지 못한 것"의 날짜 메모).

| 출처 | 본 것 |
|---|---|
| `best-practices/how-we-structure/1-guide-overview.md` ~ `4-marts.md` | source-conformed → business-conformed · 층 셋 · 정제 층의 허용 변환과 금지(조인 · 집계) · 뷰로 두는 까닭 둘 · 1:1 · DRY · 중간 층의 쓰임과 저장 방식 · 마트(개체 grain · 팀별 마트 안티패턴 · `tax_revenue`와 `revenue` · 넷이나 다섯을 넘으면 중간 모델) · "moving past marts into _metrics_" · 개발의 순서 |
| `docs/build/sql-models.md` · `reference/dbt-jinja-functions/ref.md` · `docs/build/sources.md` | 모델의 정의 · `ref`가 하는 두 가지 · `source` 선언으로 얻는 셋 |
| `docs/build/unit-tests.md` · `snippets/_unit-tests-prereqs.md` | 언제 붙이나 · 개발과 CI에서만 · `dbt build`의 순서 · 제약(SQL 모델 · 바로 위 모델이 있어야 함 · `--empty`) · 필요한 컬럼만 |
| `docs/use-dbt-semantic-layer/dbt-sl.md` · `sl-faqs.md` | 지표 정의를 모델링 층으로 · 테이블로 지표를 계산하는 것은 "static approach" · 머티리얼라이즈하지 않음 · 마트 위에 세움 · 독점 제품과 오픈 소스 구성 요소, 로컬 질의와 API의 경계 |
| `docs/build/about-metricflow.md` · `semantic-models.md` · `metrics-overview.md` · `ratio-metrics.md` · `join-logic.md` · `latest-metrics-spec.md` · `metricflow-time-spine.md` · `ossie-semantic-models.md` · `snippets/_latest-yaml-spec-availability.md` · `website/constants.js` | 엔티티 · 차원 · 지표 · 지표의 유형 다섯 · 새 YAML 명세(`measures` → 단순 지표, 모델 하나에 시맨틱 모델 하나)와 받는 버전 · 조인 유형 표와 fan-out · time spine 설정 · Ossie 0.1.0 / 0.1.1 · 문서의 "dbt v1" / "dbt v2" 표기 |
| Databricks 문서 "What is the medallion lakehouse architecture?"(HTML, 쪽의 표시 Last updated on Dec 23, 2026) | 세 이름이 품질을 가리킨다 · "recommended best practice but not a requirement" · bronze와 silver의 조건 · 층마다 하는 일 |
| `dbt-labs/metricflow` README · `apache/ossie` README와 `core-spec/spec.md` | License History(0.209.0부터 Apache 2.0) · Ossie의 이전 이름과 목적 · 핵심 명세 0.3.0.dev0 "DRAFT version" |
| PyPI JSON(dbt-core · dbt-duckdb · dbt-metricflow · metricflow · duckdb · dbt-semantic-interfaces) | 판 번호와 올라온 날 |

받아 두었지만 글에 쓰지 않은 것: `5-the-rest-of-the-project.md` · `measures.md` · `entities.md` · `simple.md` · `exposures.md` · `metricflow-commands.md`(명령의 옵션 이름만 확인).

### 돌린 실험

저장소 밖 임시 자리의 Python 3.12.3 가상 환경에 PyPI에서 위 판들을 설치해 돌렸다(웨어하우스는 파일 하나짜리 DuckDB. Docker는 쓰지 않았다). dbt 프로젝트는 seed 2 · 정제 뷰 2 · 마트 테이블 2(+ 날짜 테이블 1) · 단위 테스트 1 · 데이터 테스트 4 · 시맨틱 모델 2 · 지표 4다.

1. 같은 원본 12행에 "월 매출" 질의 셋(원본을 직접 읽는 둘 · 마트를 읽는 하나) — 11월 139,000 · 199,000 · 60,000.
2. 마트의 규칙을 틀리게 고치고 `dbt build --select orders` — 단위 테스트 FAIL, 모델과 데이터 테스트 SKIP, 마트의 매출 합은 그대로 185,000. 같은 상태에서 `--exclude-resource-type unit_test` — 데이터 테스트 넷 PASS, 매출 333,000.
3. `mf query`로 단순 지표 둘과 비율 지표를 월 · 전체 · 지역으로 자름, `--explain`으로 만들어진 SQL, fan-out 방향 질의의 거절, `mf validate-configs`(오류 0). 두 달 비율의 평균 25,625는 같은 마트에 SQL로 계산.
4. 글의 그림과 명령 절에 쓴 것: `dbt compile --select orders`(컴파일된 이름) · `dbt ls --select "+orders"` · `dbt test --select "test_type:unit"`.
5. (출처 대조에서 더함) 원본에 같은 주문을 한 번 더 넣고 `dbt build` — 단위 테스트 PASS, `unique` FAIL 1, 마트는 이미 만들어져 매출 235,000. 새 상태 값 `hold` 한 행 — `accepted_values` PASS, `not_null` FAIL 1(정제 모델의 `case`가 NULL로 바꾼다).

### 돌리지 못한 것

- Snowflake · BigQuery 같은 실제 웨어하우스 · dbt v2 엔진 · dbt 플랫폼의 Semantic Layer API와 BI 연동 · Ossie 문서로 정의한 시맨틱 모델 · 증분 모델 · ephemeral 모델 · 메달리온 아키텍처(Databricks). 문서의 인용으로 적었다.

### 넣을 링크

| 기존 글 | 자리 | 넣을 한 줄 |
|---|---|---|
| `cs/data-engineering/02-oltp-olap-and-warehouse/2-summary.md` | "2. 분석 저장소의 층"의 층 이름 불릿 또는 "관련 주제·근거"의 후속 목록 | 19 — 원본 위의 변환을 정제 · 중간 · 마트로 나누는 규칙 |
| `cs/data-engineering/04-slowly-changing-dimensions/2-summary.md` | "관련 주제·근거"의 후속 목록 | 19 — 팩트와 차원을 만드는 변환 SQL을 나누고 테스트하기 |
| `cs/data-engineering/10-data-quality-and-data-observability/2-summary.md` | "2. 품질 검사"의 dbt 데이터 테스트 불릿 근처 | 19 — 모델을 만들기 전에 도는 단위 테스트와의 차이 |
| `cs/data-engineering/16-de-symptom-index/2-summary.md` | "5. 대시보드마다 숫자가 다르다"의 표 아래 | 19 — 이 증상을 구조로 막는 법(원본을 읽는 곳 하나 · 지표 정의 하나) |
| `cs/data-analysis/16-metrics-design/2-summary.md` | "장애 3. 두 대시보드의 평균 CTR이 다르다"의 대처 또는 "관련 주제·근거" | 19 — 정한 지표 정의를 한 곳에 선언해 두기(시맨틱 레이어) |
| `cs/data-engineering/03-dimensional-modeling/2-summary.md` | "4. 공통 차원과 drill-across" 끝 | 19 — 엔티티 유형으로 fan-out 조인을 거절하는 도구 |

### 확인하지 못한 것

- 날짜: 초안 날짜는 묶음의 기준일(2026-12-31)로 적었다. 출처를 받고 실험을 돌린 PC의 시계는 2027-01-01이어서 글의 실험 라벨과 열람 날짜는 2027-01-01이다.
- dbt v2에서 YAML 명세와 `dbt build`의 순서가 같은지 돌려 보지 않았다. 글에는 "dbt 문서는 엔진을 v1과 v2로 나눠 적는다"까지만 적었다. 처음 돌린 `dbt seed`가 v2를 알리는 줄을 한 번 찍었지만 출력 파일로 남기지 못해 글에 쓰지 않았다.
- `dbt build`에서 단위 테스트가 실패하면 모델이 SKIP되는 것은 실험(1.12.8 · DuckDB)으로 본 것이다. 문서는 순서(단위 테스트 → 모델 → 데이터 테스트)만 적는다.
- MetricFlow가 fan-out을 거절하는 것은 `primary → foreign` 한 경우만 돌렸다. 문서 표의 나머지 칸과 여러 팩트 사이의 full outer join은 돌리지 않았다.
- dbt Semantic Layer의 독점 · 요금제 경계는 FAQ의 문장을 옮긴 것이고 플랫폼에서 확인하지 않았다.
- 메달리온 표의 "gold는 다른 층보다 데이터셋이 적다"는 문서의 예에 나온 문장이다(일반 규칙으로 적혀 있지는 않다).
- 질문 9의 YAML은 질문에 필요한 선언만 남겨 줄인 것이라 그대로는 돌려 보지 않았다(실험의 파일에는 시간 차원과 `agg_time_dimension`이 있다). 출처 대조에서 `revenue`의 식을 질문처럼 `amount`로 바꾸고 시간 차원은 남긴 채 돌려 (가)는 결과가 나오고 (나)는 거절되는 것을 봤다.

### 출처 대조

정리 글의 문장(코드 밖 약 220개 — 예시와 풀이 · 표의 줄 포함)을 읽으며 그 가운데 사실 문장을 dbt 문서의 `current` 브랜치 · Databricks 문서 · MetricFlow와 Ossie 저장소 · PyPI에서 새로 받은 원문과 견주고, 실험 1 ~ 4를 새 가상 환경에서 다시 돌려 같은 결과를 얻었다. 고친 것: 정제 층에서 조인을 하지 않는 까닭(문서는 겹치는 계산과 하류로 번지는 관계를 든다. grain을 잃는다는 것은 집계의 까닭이다)과 `base` 모델이라는 예외 · 단위 테스트를 운영에서 돌리지 않는 까닭(문서의 말은 계산 자원이다) · 시맨틱 모델이 아무것도 저장하지 않는다는 말은 기본 동작에 한함(캐시와 내보내기가 따로 있다) · 시맨틱 레이어를 쓰면 마트를 정규화해 두라는 문서의 권고가 빠져 있던 것 · 정답 6의 새 상태 값은 이 프로젝트에서 `accepted_values`가 아니라 `not_null`이 잡음(돌려서 확인). 질문 1은 층 이야기가 나오는 2절의 퀴즈로 옮겼다. 남은 약한 곳: 캐시 · 내보내기와 dbt v2, 플랫폼 쪽 동작은 문서의 인용이고, 메달리온의 칸 대응은 두 문서를 나란히 놓고 읽은 해석이다.

## 20-query-engines-on-object-storage-and-pruning — 객체 저장소 위의 질의 엔진과 걸러내기 (2026-12-31)

### 범위

질의 하나가 들어왔을 때 엔진이 파일 묶음 가운데 무엇을 읽지 않고 넘어가는가다. 파일 위에서 바로 질의하는 방식(파일 끝의 메타데이터 · 범위 요청 · 나열도 요청), 걸러내기의 단계(열 고르기 · Hive 파티션 · 행 그룹 통계 · 페이지 인덱스 · 블룸 필터), 통계가 쓸모 있으려면 정렬돼 있어야 한다는 것과 정렬이 하나뿐이라는 것(파티션 + 정렬 · Z-order · liquid clustering), 파티션 값을 누가 만드나(Hive 방식과 Iceberg의 숨은 파티션 · 포함 투영), 작은 파일 문제(파일 수와 시간 · 나열 비용 · 크기 권고), 한 대에서 도는 분석 엔진(DuckDB의 자리 · 디스크로 넘기기 · 한계 · 분산 엔진과의 경계).

파일: `1-question.md`(질문 10) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 7 · 새 질문 없음 · 통합 Q8 · Q10) · `metadata.md`. 영역 목록은 `curriculum.md` 18a.1절의 14 아래에 줄을 더하고 생성기로 `cs/data-engineering/README.md` 를 다시 만들었다(줄의 요지 끝에 "읽는 자리: 14 뒤").

### 이미 있어 뺀 것과 가리킨 글

`duckdb` · `pruning` · `프루닝` · `row group` · `zone map` · `pushdown` · `hive partition` · `bloom` 을 `cs/` · `languages/` · `playground/` 의 정리 글에서 찾았다. 이 주제를 깊게 다룬 글은 없었고(DuckDB는 19번의 실험 환경으로만 나온다), 일부가 겹치는 글은 짧게 쓰고 가리켰다.

| 겹치는 것 | 가리킨 글 |
|---|---|
| 컬럼 저장 · 행 그룹(PAX) · 열 조각 · 압축과 정렬 | `database/37` |
| 벡터화 실행 · 차단 연산자 | `database/54` |
| 매니페스트의 통계 · 작은 파일과 계획 시간 · compaction과 그 기본값 | `data-engineering/14` |
| 블록 범위 요약(BRIN) · 존 맵이라는 이름 | `database/40` · `database/45` |
| DB 안의 파티션 가지치기(키가 조건에 있어야 한다) | `database/33` |
| 블룸 필터의 구조 | `data-structure/11` |
| HTTP 범위 요청 | `network/41` |

쓰지 않은 것: Parquet의 인코딩과 페이지의 안쪽, ORC, 동적 필터(조인 쪽에서 만든 조건을 스캔으로 내리는 것), 조인 순서와 통계(카디널리티 추정), 캐시(결과 · 메타데이터 · 원격 파일), 객체 저장소의 요금과 요청 한도, Spark · ClickHouse의 파일 질의, DataFusion · Polars 같은 다른 한 대 엔진, DuckLake · Quack의 세부, Z-order · 힐베르트 곡선의 계산 방법.

### 연 출처

GitHub 저장소의 원문은 `raw.githubusercontent.com` 에서 받았다. 받은 PC의 시계는 2027-01-01이다.

| 출처 | 본 것 |
|---|---|
| `apache/parquet-format`(master) `README.md` · `PageIndex.md` · `BloomFilter.md` · `src/main/thrift/parquet.thrift` | Glossary(row group · column chunk · page) · File format(메타데이터가 데이터 뒤, single pass writing, 읽는 쪽은 메타데이터부터) · 페이지 인덱스의 문제와 접근(ColumnIndex · OffsetIndex, 정렬된 열의 이진 탐색, 잘라 적은 경계값) · 블룸 필터의 문제와 대답의 꼴, 256비트 블록 · `Statistics` 구조체(`min_value` · `max_value` · `null_count` · 경계값이 실제 값이 아니어도 됨) |
| `duckdb/duckdb-web`(main) `docs/2.0/` — `data/partitioning/hive_partitioning.md` · `partitioned_writes.md` · `data/parquet/overview.md` · `tips.md` · `metadata.md` · `guides/performance/file_formats.md` · `how_to_tune_workloads.md` · `sql/statements/copy.md` · `connect/concurrency.md` · `core_extensions/httpfs/https.md` · `s3api.md`, 그리고 `why_duckdb.md` | Hive 파티셔닝과 필터 내려보내기 · `PARTITION_BY` 는 식을 받지 않음 · 파티션당 100 MB 권고 · 2.0의 `ORDER_BY` · 부분 읽기와 존 맵 · 2.0의 페이지 인덱스 · `ROW_GROUP_SIZE` 기본 122,880과 정렬 권고 · 블룸 필터와 `parquet_bloom_probe` · 파일 100 MB ~ 10 GB · 행 그룹 10만 ~ 100만 · 행 그룹 크기 측정 표 · Parquet과 DuckDB 형식의 TPC-H 비교 · out-of-core와 한계 · "작은 질의 여럿"은 설계 목표가 아님 · `WRITE_BLOOM_FILTER` 기본값 · 프로세스와 쓰기 · Quack과 DuckLake · 범위 요청 · ListObjectsV2 · 서버 없이 프로세스 안에서 |
| `apache/iceberg`(main) `docs/docs/partitioning.md` · `performance.md` · `spark-procedures.md` · `format/spec.md` | Hive 방식의 문제(값을 쓰는 쪽이 만든다 · 조용히 틀린 결과 · 필터를 빠뜨리면 전체를 읽는다) · 숨은 파티션 · 계획이 노드 하나에서 끝난다 · 매니페스트의 파티션 값과 열의 상 · 하한으로 파일 빼기 · `rewrite_data_files` 의 `strategy` 와 `sort_order`(`zorder` · `hilbert`) · Partition Transforms 표 · Sorting(기본 정렬과 스트리밍 쓰기의 예외) · Scan Planning의 포함 투영 |
| `delta-io/delta`(master) `docs/src/content/docs/optimizations-oss/index.mdx` · `delta-clustering.mdx` | Data skipping(최솟값 · 최댓값, 배치에 달린 효과) · Z-Ordering(같은 파일 묶음에 모으기 · 열을 더하면 효과가 떨어짐) · liquid clustering(3.1 이상 · 파티셔닝 · `ZORDER` 와 함께 못 씀 · `OPTIMIZE` 로 점진적으로) |
| `trinodb/trino`(master) `docs/src/main/sphinx/overview/concepts.md` | 코디네이터 · 워커 · 커넥터 · 스플릿의 정의 |
| AWS 문서 "Best practices design patterns: optimizing Amazon S3 performance"(HTML) | 작은 객체의 지연 대략 100–200밀리초 |
| Raasveldt · Mühleisen, "DuckDB: an Embeddable Analytical Database", SIGMOD 2019 demo(PDF) | 초록과 1절 — 프로세스 안에서 도는 분석용 시스템의 빈자리 |
| `duckdb/duckdb-web`(main) `_posts/2025-03-07-parquet-bloom-filters-in-duckdb.md` | 블룸 필터는 딕셔너리 인코딩을 고른 열 조각에 쓴다 |
| PyPI JSON(duckdb) | 2.0.1의 올라온 날(2026-11-20) |

받아 두었지만 글에 쓰지 않은 것: Raasveldt · Mühleisen CIDR 2020 논문 · "Presto: SQL on Everything" 논문 · Trino의 Hive 커넥터와 동적 필터 문서 · DuckDB의 `environment.md` · `limits.md` · `multiple_files/overview.md`.

### 돌린 실험

저장소 밖 임시 자리에서 PyPI의 duckdb 2.0.1 휠을 풀어 Python 3.12.3으로 돌렸다(이 PC에는 pip과 venv가 없어 휠을 직접 받아 풀었다. Docker는 쓰지 않았다). 데이터는 DuckDB의 `hash()` 로 만든 합성 접근 로그 300만 행이라 다시 만들어도 같다.

1. `gen.py` + `exp1.py` — 다섯 배치(섞인 파일 1 · `ts` 순 1 · 날짜 폴더 30 · `client_id` 순 1 · 날짜 폴더 + `client_id` 순)에 질의 19개. `EXPLAIN ANALYZE` 의 파일 수 · 행 그룹 수 · `Data Read`, `parquet_metadata()` 의 통계 겹침, `parquet_bloom_probe()`. 두 번 돌렸고 파일 · 행 그룹 수는 같았다(`Data Read` 는 세 칸이 조금 달랐다).
2. `exp2.py` + `exp2b.py` — 같은 300만 행을 파일 1 · 30 · 720 · 43,200개로 쓰고 전체 집계와 한 시간 질의, 나열 시간. 질의는 두 번, 나열은 한 번.
3. `exp3.py` — 메모리 한도 100 MB에서 `group by` 와 `string_agg`, 임시 디렉터리 유무. 두 번.
4. `exp4.py` — 질문 5 · 10에 쓴 자료(`path` 열의 통계가 25개 모두 같은 것, 43,200개 배치에 하루치 질의의 계획). 한 번.

### 돌리지 못한 것

- 객체 저장소(S3 등) 위의 원격 질의와 요청 수 · Trino · Spark · Iceberg의 숨은 파티션과 `rewrite_data_files` · Delta Lake의 `ZORDER BY` 와 liquid clustering · DuckDB의 Quack과 DuckLake. 문서의 인용으로 적었다.

### 넣을 링크

| 기존 글 | 자리 | 넣을 한 줄 |
|---|---|---|
| `cs/data-engineering/14-lakehouse-table-formats/2-summary.md` | "쓰이는 자료구조·알고리즘"의 "min/max 통계로 가지치기(zone map)" 불릿 또는 "관련 주제·근거"의 연결 목록 | 20 — 파일과 행 그룹 단위의 걸러내기, 통계가 쓸모 있으려면 필요한 정렬 |
| `cs/data-engineering/14-lakehouse-table-formats/2-summary.md` | "장애 1. 작은 파일 폭증"의 원인 | 20 — 테이블 포맷 없이 잰 파일 수와 시간(나열 · 열기의 비용) |
| `cs/database/37-row-vs-column-storage/2-summary.md` | "4. 실행도 칼럼 단위로" 끝 또는 "관련 주제·근거" | 20 — 컬럼 파일 위에서 엔진이 열 · 행 그룹을 골라 읽는 법 |
| `cs/database/54-query-execution-models/2-summary.md` | "4. 행 단위 CPU가 한계면 모델을 바꾼다" | 20 — 벡터화 엔진을 한 프로세스 안에서 파일에 바로 쓰는 경우 |
| `cs/database/40-filters-and-specialized-indexes/2-summary.md` | "쓰이는 자료구조·알고리즘"의 존 맵 불릿 | 20 — Parquet 행 그룹 통계와 블룸 필터로 하는 같은 일 |
| `cs/database/33-partitioning-and-sharding/2-summary.md` | "3. 파티션 가지치기(pruning)" 끝 | 20 — 파일 위의 Hive 파티션과 숨은 파티션 |
| `cs/data-engineering/08-idempotent-pipelines-and-backfill/2-summary.md` | "관련 주제·근거"의 연결 목록 | 20 — 덮어쓰기의 단위인 파티션을 얼마나 잘게 나눌까 |
| `cs/network/41-range-requests-and-resume/2-summary.md` | "관련 주제·근거"의 연결 목록 | 20 — 범위 요청으로 컬럼 파일의 일부만 읽는 질의 엔진 |

### 확인하지 못한 것

- 날짜: 초안 날짜는 묶음의 기준일(2026-12-31)로 적었다. 출처를 받고 실험을 돌린 PC의 시계는 2027-01-01이어서 글의 실험 라벨과 열람 날짜는 2027-01-01이다.
- 기준 문헌으로 제안된 DDIA 2판은 열지 못했다. 글의 근거에 넣지 않았다.
- 실험은 모두 로컬 디스크(ext4)다. 객체 저장소에서 요청 수가 시간을 얼마나 키우는지는 재지 않았다. 글의 "원격이면 요청이 든다"는 DuckDB · AWS 문서의 문장에서 이은 것이다.
- `Data Read` 는 DuckDB가 보고한 값이다. 파일을 여는 비용과 나열 비용을 나눠 재지는 못했다(나열만 `glob()` 으로 따로 쟀다). 43,200개 배치에서 파티션 조건 질의의 약 2.4초 가운데 나열(약 0.95초) 밖의 몫이 무엇인지는 가르지 않았다.
- 43,200개 배치에서 `Data Read` 가 합계 크기와 비슷한 까닭("파일이 작아 메타데이터를 읽으면 거의 다 읽는다")은 해석이다. 글에도 해석으로 적었다.
- 파티션 열을 함수로 감싼 조건(`strftime(day, …)`)이 걸러지는 것은 DuckDB 2.0.1에서 본 것이다. 다른 엔진은 확인하지 않았다.
- 페이지 인덱스가 실제로 페이지를 건너뛰는지는 실험으로 보지 못했다(`EXPLAIN ANALYZE` 가 행 그룹 수까지만 보여 준다). 문서의 문장으로 적었다.
- `4-study.md` 의 바꾼 질문 Q5의 답에서 블룸 필터 쪽은 `client_id` 에 필터가 있다고 가정한 것이다. DuckDB 2.0.1은 이 열에 필터를 쓰지 않았다.
- Trino는 개념 문서의 정의만 옮겼다. 분산 엔진과 한 대 엔진의 성능을 견주지 않았다.

### 출처 대조

정리 글의 사실 문장 약 150개를 Parquet 형식 저장소 · DuckDB 2.0 문서 · Iceberg 문서와 명세 · Delta Lake · Trino · AWS 문서 · SIGMOD 2019 논문 · PyPI의 원문과 견주었다(논문은 받아 둔 사본으로, 나머지는 새로 받은 원문이나 그것과 같음을 확인한 사본으로 보았다). 실험 1 ~ 4는 새로 받은 DuckDB 2.0.1 휠로 다시 돌렸다. 파일 수와 행 그룹 수는 모두 같았고, 43,200개 배치의 시간은 글의 범위보다 몇 % 길게 나온 것이 있다(전체 집계 3.5 ~ 3.7초, 파티션 조건 2.6 ~ 2.7초). 고친 것: DuckDB가 블룸 필터를 딕셔너리 인코딩한 열 조각에만 쓴다는 단서가 빠져 있던 것(`client_id` 에는 필터가 없었다) · 통계가 상관있을 때"만" 거른다는 단정(섞인 파일도 범위 가장자리의 조건은 5 / 25로 걸렀다) · 형식이 섞인 파티션 이름이 늘 조용히 지나간다는 서술(날짜 타입으로 견주면 변환 오류가 났다) · Iceberg 문서의 형식 예를 거꾸로 옮긴 것 · 전체 집계 시간의 배수(350 ~ 415배) · 걸러내기가 정해진 순서로 일어난다는 말 · DuckDB를 저장하지 않는 엔진의 예로 든 것 · 바꾼 질문 Q2의 조건(`ts` 순 파일을 `status` 로 정렬하면 `ts` 질의가 11 / 25로 걸러져 답과 어긋났다)과 Q8의 크기 근거. 남은 약한 곳: 원격 저장소와 Trino · Iceberg · Delta 쪽은 문서의 인용이고, 43,200개 배치에서 나열 밖의 시간이 어디에 드는지는 가르지 않았다.

## 21-pipeline-testing-and-dataops — 파이프라인 테스트와 DataOps (2026-12-31)

### 범위

변환 SQL을 고친 PR을 병합하기 전에 무엇을 볼 수 있고 어디에서 돌려 보나다. 코드의 변화와 데이터의 변화를 나눠 보기(DataOps 선언문의 원칙 넷), 작은 입력으로 로직 보기(적어 둔 행 · 빈 실행 · 표본과 표본을 뽑는 법), 모델 계약으로 컬럼 이름과 타입을 배포 전에 막기, 환경을 스키마로 나누고 상류를 빌려 읽기(defer · 복사 없는 복제 · 브랜치 · 데이터 줄이기), 상태 비교로 바뀐 모델과 하류만 만들기, 운영의 같은 테이블과 키로 맞춰 차이 견주기, 검증한 뒤 공개하기(write-audit-publish)까지다.

파일: `1-question.md`(질문 10) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 8 · 새 질문 없음 · 통합 Q10 · 4절은 퀴즈 없이 예측과 대조만) · `metadata.md`. 영역 목록은 `curriculum.md` 18a.4절의 10 아래에 줄을 더하고 생성기로 `cs/data-engineering/README.md` 를 다시 만들었다(줄의 요지 끝에 "읽는 자리: 10 뒤").

### 이미 있어 뺀 것과 가리킨 글

`DataOps` · `write-audit-publish` · `state:modified` · `--defer` · `zero-copy` · `blue/green` · `data diff` · `골든` · `스냅샷 테스트` 를 `cs/` · `languages/` · `playground/` 에서 찾았다. 이 주제를 다룬 글은 없었다(걸린 것은 OS의 zero-copy, 배포 전략의 블루그린 같은 다른 뜻이다). 분석 문서가 절 제목만 보고 "없다"고 한 판정은 낱말 검색으로도 맞았다. 다만 이웃 글과 일부가 겹쳐 그 부분은 짧게 쓰고 가리켰다.

| 겹치는 것 | 가리킨 글 |
|---|---|
| 단위 테스트와 데이터 테스트의 정의와 차이 · `dbt build` 의 차례 · 모델과 `ref` | `data-engineering/19` §3 |
| 데이터 테스트의 내장 검사 · 차단과 경고 · "dbt의 테스트는 만든 뒤에 돈다" | `data-engineering/10` §2 · §3 |
| 계약에 담기는 것 · 호환성 모드 · 강제 지점 | `data-engineering/09` |
| 멱등한 태스크 · 덮어쓰는 동안 읽는 쪽이 보는 것 | `data-engineering/08` |
| 픽스처 · 골든 마스터 · 소비자 주도 계약 테스트 | `testing/11` · `testing/17` · `testing/13` |
| 블루그린 배포 · CI 파이프라인 | `reliability/23` · `engineering-practice/06` |
| 스냅샷과 브랜치의 바탕(메타데이터 트리) · MVCC | `data-engineering/14` · `database/16` |

쓰지 않은 것: 파이썬 변환 코드(pandas · Spark)의 단위 테스트 작성법, Great Expectations · Soda 같은 검사 도구의 비교, SQLMesh의 가상 환경, lakeFS · Nessie 같은 저장소 수준의 브랜치, Delta Lake의 얕은 복제, 스키마 마이그레이션 도구, 스트리밍 파이프라인의 테스트, 합성 데이터 만들기와 개인 정보 가리기, 운영 데이터 복사의 권한 문제, DataOps의 조직 · 지표 쪽(주기 시간 등 — `engineering-practice/09` 의 자리).

### 연 출처

GitHub 저장소의 원문은 `raw.githubusercontent.com` 과 GitHub API로, 나머지는 HTML로 받았다. 받은 PC의 시계는 2027-01-01이다.

| 출처 | 본 것 |
|---|---|
| `dbt-labs/docs.getdbt.com`(`current`) `docs/mesh/govern/model-contracts.md` · `reference/resource-configs/contract.md` · `snippets/_versions-contracts.md` | 사전 점검과 DDL · 계약과 데이터 테스트의 차이 · "Most platforms only enforce `not_null`" · 크기 · 정밀도 · 스케일은 견주지 않음 · 깨는 변경의 목록 · 버전 있는 모델은 오류, 없는 모델은 경고 |
| 같은 저장소 `docs/environments-in-dbt.md` · `docs/local/dbt-environments.md` · `docs/build/custom-schemas.md` | 타깃으로 환경 나누기 · 한 데이터베이스의 다른 스키마를 권함 · `dbt_<username>` · `<target_schema>_<custom_schema>` 와 그 까닭 |
| 같은 저장소 `reference/node-selection/state-selection.md` · `methods.md`(state) · `defer.md` · `state-comparison-caveats.md` · `faqs/State/state-modified-difference.md` · `reference/commands/clone.md` | 상태와 manifest · `state:modified` 와 하위 선택자 · defer의 두 조건과 `--favor-state` · 주의(환경마다 다른 제한, 여러 부모의 테스트) · 상태 비교가 보지 못하는 것 · 복제가 되는 플랫폼과 뷰로 대신하는 경우 · 쓸모(블루그린 등) |
| 같은 저장소 `docs/build/empty-flag.md` · `sample-flag.md` · `best-practices/best-practice-workflows.md` | 0행 입력으로 DDL · DML 확인 · 시간 기준 표본과 `event_time` 이 없을 때 경고 없이 전체를 읽는 것 · slim CI의 명령 · `target.name == 'dev'` 로 데이터 줄이기 |
| 같은 저장소 `docs/deploy/continuous-integration.md` · `advanced-ci.md` | PR마다의 임시 스키마 이름과 지우는 때 · 동시 실행 · compare changes(기본 키 · 행 · 컬럼, PR 댓글, Enterprise) · 겹치는 구간만 견주기 |
| `dbt-labs/dbt-audit-helper` README(0.14.0, 2026-05-19) | `compare_and_classify_query_results` 의 출력 열 · `compare_all_columns` 의 출력 열 · `quick_are_queries_identical`(Snowflake · BigQuery) · 기본 키가 유일하고 NULL이 아니어야 한다는 조건 |
| `apache/iceberg`(main) `docs/docs/branching.md` · `configuration.md` · `spark-procedures.md` | Audit Branch의 여섯 단계 · 스키마는 모든 브랜치에 걸쳐 유효 · `write.wap.enabled` 기본 `false` · `fast_forward` 와 `publish_changes` |
| Snowflake 문서 "Data storage considerations"(HTML) · "CREATE … CLONE"(HTML) | 복제본이 만든 순간 마이크로 파티션을 함께 쓰고 저장 공간을 쓰지 않음 · 고치면 그쪽만의 새 파티션 |
| The DataOps Manifesto(HTML, 영어판) | 원칙 18개의 이름과 글 — 9 · 11 · 12 · 15 |
| `apache/airflow`(main) `airflow-core/docs/best-practices.rst` | "Testing a Dag" — 로더 테스트 · DAG 단위 테스트 · 오퍼레이터의 `execute()` 직접 호출 · 자체 검사 · 스테이징 환경 |
| PyPI(설치 때의 판) | dbt-core 1.12.8 · dbt-duckdb 1.12.0 · duckdb 2.0.1 |

받아 두었지만 글에 쓰지 않은 것: `docs/build/unit-tests.md`(19번이 이미 인용) · `best-practices/clone-incremental-models.md` · `reference/commands/build.md` · Snowflake "Cloning considerations".

### 돌린 실험

저장소 밖 임시 자리에서 Python 3.12.3 가상 환경을 만들고(pip은 `get-pip.py` 로 그 안에만 넣었다) PyPI의 dbt-core 1.12.8 · dbt-duckdb 1.12.0 · duckdb 2.0.1을 설치해 돌렸다. Docker는 쓰지 않았다. 데이터는 DuckDB의 `hash()` 로 만든 합성 원본(고객 2,000 · 주문 200,000)이라 다시 만들어도 같다. `run_all.sh` 하나로 처음부터 다시 돌릴 수 있고, 두 번 돌려 같은 숫자를 봤다.

1. `gen.py` + `exp1_sample.py` — 테이블마다 따로 뽑은 표본과 고객 키로 뽑은 표본(5% · 1% · 0.1%)에서 고객이 붙는 주문의 비율, 드문 값의 수.
2. `dbt ls` · `dbt build` — `state:modified` 와 `state:modified+` 가 고르는 노드, `--defer` 가 없을 때의 실패와 있을 때 실행된 SQL, CI 스키마에 남은 테이블이 있을 때(`--favor-state` 유무), 주석만 더한 모델.
3. `diff.py` — 세 변경(날짜를 한국 시각으로 · `left join` 을 `join` 으로 · CI에서만 최근 7일)을 운영과 키로 견주기. 셋째에서는 단위 테스트가 실패하는 것도 봤다. 적용 3절의 질의도 같은 상태에서 돌렸다.
4. 계약 — 타입이 바뀌는 변경의 빌드 실패와 그 뒤의 운영 테이블, 계약을 끈 빌드, 컬럼을 지운 뒤 이전 상태와의 비교(경고).
5. `dbt build --empty` — 0행 빌드, 컬럼 이름 오타.
6. `exp6_publish.py` — 바로 덮어쓰고 검사하기와 따로 쓰고 검사한 뒤 뷰를 바꿔 공개하기, 공개 전에 시작한 읽기 트랜잭션.

처음 만든 합성 데이터는 `hash(i, '글자')` 꼴로 열을 만들어 열끼리 상관이 생겼다(5% 표본에 환불 주문이 0건). `hash(concat(i, '-글자'))` 로 바꿔 다시 만들고 실험을 전부 다시 돌렸다. 글의 숫자는 모두 고친 뒤의 것이다.

### 돌리지 못한 것

- Snowflake · BigQuery · Databricks의 복제와 `dbt clone` · Iceberg의 브랜치와 `fast_forward`(Spark가 필요하다) · dbt 플랫폼의 CI와 Advanced CI · dbt-audit-helper의 매크로 · dbt v2 엔진 · Airflow의 DAG 테스트. 문서의 인용으로 적었고 글에 "돌려 보지 않았다"고 밝혔다.

### 넣을 링크

| 기존 글 | 자리 | 넣을 한 줄 |
|---|---|---|
| `cs/data-engineering/10-data-quality-and-data-observability/2-summary.md` | "3. 차단 vs 경고 — 어디에 두나"의 "검증용 테이블에서 검사한 뒤 게시하는 단계를 따로 둔다" 불릿, 또는 "관련 주제·근거" | 21 — 검증한 뒤 공개하는 절차의 모양과, 병합 전에 코드의 변화를 보는 검사들 |
| `cs/data-engineering/19-transformation-layers-and-semantic-layer/2-summary.md` | "3. 변환을 테스트한다 — 단위 테스트와 데이터 테스트" 끝, 또는 "관련 주제·근거"의 후속 목록 | 21 — 두 테스트가 모두 통과한 변경을 운영과 견줘 보는 법, 모델 계약 |
| `cs/data-engineering/09-data-contracts-and-schema-registry/2-summary.md` | "4. 강제 지점 — 어디서 막나" | 21 — 변환 도구가 빌드 전에 컬럼 이름과 타입을 막는 모델 계약 |
| `cs/data-engineering/08-idempotent-pipelines-and-backfill/2-summary.md` | "관련 주제·근거"의 연결 목록 | 21 — 멱등성이 전제인 상태 비교와 차이 견주기 |
| `cs/data-engineering/16-de-symptom-index/2-summary.md` | 증상 지도의 "합계가 조금 적다"(3절)와 "과거 리포트가 바뀜"(4절)의 갈래 | 21 — 병합 전에 차이 견주기로 미리 보는 법 |
| `cs/testing/17-characterization-tests-legacy/2-summary.md` | "관련 주제·근거"의 연결 목록 | data-engineering/21 — 운영 테이블을 골든 마스터로 삼는 차이 견주기 |
| `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` | "관련 주제·근거"의 연결 목록 | data-engineering/21 — 데이터 파이프라인의 CI(바뀐 모델만 빌드, 환경 나누기) |
| `cs/reliability/23-deployment-strategies/2-summary.md` | 블루그린 설명 뒤 또는 "관련 주제·근거" | data-engineering/21 — 테이블의 블루그린(검증한 뒤 이름이 가리키는 곳 바꾸기) |

### 확인하지 못한 것

- 날짜: 초안 날짜는 묶음의 기준일(2026-12-31)로 적었다. 출처를 받은 날은 PC의 시계로 2027-01-01, 실험의 마지막 실행은 2027-01-02 0시 무렵이어서 글의 실험 라벨은 2027-01-02, 문서를 받은 날은 2027-01-01로 적었다.
- 분석 문서가 근거로 든 Reis · Housley 『Fundamentals of Data Engineering』(밑흐름으로서의 DataOps)은 열지 못했다. 글의 근거에 넣지 않았고 DataOps의 정의는 선언문의 원칙으로 대신했다. roadmap.sh의 Data Engineer 로드맵도 열지 않았다.
- 실험은 DuckDB 파일 하나가 웨어하우스다. 스키마로 환경을 나누는 것 · defer · 계약의 사전 점검은 어댑터와 무관한 dbt의 동작으로 읽었지만 다른 웨어하우스에서 돌려 보지는 않았다. 계약 오류의 타입 이름(`HUGEINT` · `DOUBLE`)은 DuckDB의 것이다.
- 깨는 변경은 컬럼을 지우는 것만 돌려 봤다(버전이 없으면 경고, 있으면 오류). 타입 · 제약의 변경과 모델 지우기는 문서의 문장이다.
- "따로 뽑은 표본에 참조 무결성 검사를 걸면 9,611건이 실패한다"는 표본의 수에서 계산한 것이고, 부모가 없는 행을 세는 SQL로 같은 수를 봤다. dbt의 `relationships` 테스트를 표본 위에서 돌리지는 않았다.
- 실험 4의 공개는 DuckDB의 한 프로세스 안 두 연결로 봤다. 다른 프로세스의 읽기나 다른 엔진의 뷰 교체가 같은지는 보지 않았다. 뷰가 가리키는 옛 스키마를 언제 지울지도 다루지 않았다.
- `state:modified` 가 `env_var` 의 값 변화와 1 MiB 넘는 seed의 내용을 잡지 못한다는 것은 문서의 문장이다. `var` 의 값만 바꾼 것이 잡히지 않는 것과 주석만 바꾼 모델이 잡히는 것은 돌려서 봤다.
- dbt 플랫폼의 CI 스키마 이름과 Advanced CI의 요금제 조건은 받은 날의 문서 기준이다.
- `4-study.md` 의 바꾼 질문 가운데 Q3(빈 테이블의 참조 무결성 테스트)의 답은 돌리지 않고 글의 원리에서 이은 것이다. Q6 · Q7 · Q9의 답은 돌려서 확인했다.

### 출처 대조

정리 글의 사실 문장 약 140개를 dbt 문서 저장소 · dbt-audit-helper README · Iceberg · Airflow · Snowflake 문서 · DataOps 선언문 · PyPI의 새로 받은 원문과 견주었다. 실험 1 ~ 6은 새 가상 환경에서 처음부터 다시 돌렸고, 걸린 시간 말고는 행 수 · 비율 · 합계 · 오류 문장이 모두 같았다. 고치거나 더한 것은 아래와 같다.

- 돌려 보고 바로잡은 것: 첫 그림의 단위 테스트가 통과한 까닭(입력이 낮 시간이어서가 아니라 기대 출력에 `order_date` 가 없었다. 입력을 20시로 바꿔도 통과했고, 날짜를 적어야 실패했다) · 8번 질문과 정답, 단계 학습의 Q8(데이터를 줄이는 일을 `--sample` 로 모델 밖에 옮기면 거짓 차이까지 없어진다고 읽혔으나, 빠진 행 153,334는 그대로였다) · 빈 실행이 타입까지 본다는 말(값이 있어야 나는 변환 오류는 지나간다).
- 출처보다 더 말한 것: `dbt clone` 이 복제본을 만드는 조건(원본이 테이블일 때) · `var` 의 값 변화(설정이 달라지면 잡힐 수 있다) · compare changes의 댓글(댓글에는 요약이 달린다) · 겹치는 구간만 견주는 조건(`event_time` 을 적어 둔 모델).
- 단정을 줄인 것: 데이터 테스트는 남은 행"만" 본다(그 실험의 테스트 셋의 이야기다. 정리 글 · 단계 학습) · 뒤 단계일수록 "더 많이 잡는다"(정리 글 · 단계 학습) · 계산이 틀린 것을 "끝내" 잡지 못한다(1번 정답).
- 돌려서 근거를 더한 것: `--sample`(`event_time` 이 있을 때와 없을 때) · 버전이 있는 모델의 깨는 변경은 오류.

남은 약한 곳: Snowflake · Iceberg · dbt 플랫폼 · dbt-audit-helper · Airflow 쪽은 문서의 인용이고, 실험은 파일 하나짜리 DuckDB와 `dbt Core` 1.12.8에서만 봤다.
