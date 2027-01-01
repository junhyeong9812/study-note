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
