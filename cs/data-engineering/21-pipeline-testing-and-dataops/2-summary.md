# data-engineering/21-pipeline-testing-and-dataops — 파이프라인 테스트와 DataOps: 배포 전에 로직·모양·차이 보기, 개발과 운영 데이터 환경 나누기, 검증한 뒤 공개하기 — 정리 (힌트)

## 해결하는 문제

[10번](../10-data-quality-and-data-observability/2-summary.md)은 파이프라인이 **도는 중에** 적재된 데이터를 검사하는 법을 다뤘고, [19번 §3](../19-transformation-layers-and-semantic-layer/2-summary.md)은 단위 테스트와 데이터 테스트가 보는 것이 다르다는 데까지 갔다. 그 사이에 빠진 것이 있다. 변환 SQL을 고친 PR을 **병합하기 전에** 무엇을 볼 수 있고, 그것을 어디에서 돌려 보나다. 이 글은 그 자리를 메운다. [08번](../08-idempotent-pipelines-and-backfill/2-summary.md)의 "같은 입력이면 같은 출력"이 여기서 쓰는 비교의 전제이고, 뒤로는 [engineering-practice/06](../../engineering-practice/06-ci-cd-pipelines/2-summary.md)의 CI와 [reliability/23](../../reliability/23-deployment-strategies/2-summary.md)의 블루그린을 데이터 쪽에서 다시 만난다.

테스트만 보고 병합하면 이렇게 된다.

```text
  PR: orders 모델의 주문 날짜를 UTC에서 한국 시각으로 바꾼다 (SQL 한 줄)

  단위 테스트 1개 ........ PASS      ← 기대 출력에 날짜를 적지 않았다
  데이터 테스트 3개 ...... PASS      ← 키는 유일하고 상태 값도 허용된 값이다
  병합 → 다음 날 아침
  일별 매출 150행 가운데 150행의 숫자가 어제 화면과 다르다      ← 의도한 만큼인가, 사고인가?
```

- *DataOps*: 분석 파이프라인을 소프트웨어처럼 다루는 실천의 묶음. 하는 일을 코드로 적고, 버전을 남기고, 자동으로 검사하고, 쉽게 만들고 버리는 환경에서 실험한다(1절의 선언문).
- *데이터 환경(environment)*: 같은 코드가 만든 테이블이 놓이는, 서로 떨어진 자리. 운영(prod)은 사용자가 읽는 자리이고 개발(dev)·CI는 고치는 사람과 자동 검사가 쓰는 자리다.
- *차이 견주기(data diff)*: 같은 모델을 옛 코드와 새 코드로 만든 두 테이블을 키로 맞춰, 무엇이 더해지고 빠지고 바뀌었는지 세는 일.
  - 흔한 오해: 차이 견주기는 테스트가 아니다. 통과와 실패를 말해 주지 않는다. 바뀐 양을 보여 주고, 그것이 의도와 맞는지는 사람이 판단한다.

쉬운 예: 식당이 국물 레시피를 바꾼다.
- 손님이 먹는 솥에 바로 새 양념을 넣지 않는다. 시식용 작은 냄비에서 먼저 끓인다.
- 시식 냄비에 육수부터 새로 내지 않는다. 주방에 이미 끓여 둔 육수를 떠 와서 양념만 바꾼다.
- 옛 국물과 새 국물을 나란히 놓고 맛본다. "먹을 만하다"가 아니라 "어디가 얼마나 달라졌나"를 본다.
- 괜찮으면 그때 손님 솥을 바꾼다.

똑같은 구조다.\
"시식 냄비 = 개발·CI 환경", "끓여 둔 육수를 떠 오기 = 운영의 상류 테이블을 빌려 읽기", "나란히 맛보기 = 차이 견주기", "손님 솥을 바꾸기 = 검증한 뒤 공개"다.

실무 예:
- 조인을 정리한 PR이 테스트를 모두 통과했는데, 병합한 다음 날 주문 수가 0.5% 줄었다.
- 개발자가 모델 하나를 고쳐 돌려 보려는데, 상류 테이블 스무 개를 자기 스키마에 먼저 만들어야 한다.
- 컬럼 타입을 정수에서 실수로 바꿨더니 그 테이블을 읽던 다른 팀의 리포트가 깨졌다.

이 글의 도구 이름과 옵션은 dbt Core 1.12.8 · dbt-duckdb 1.12.0 · DuckDB 2.0.1의 문서와 실행 결과, dbt-audit-helper 0.14.0의 README, Apache Iceberg 문서, Snowflake 문서를 기준으로 한다. 원리는 도구와 무관하고, dbt는 그것을 한 대에서 확인하기 쉬운 한 가지 예다. 실험은 dbt v1 엔진인 dbt Core로 돌렸고, dbt v2에서 같은지는 확인하지 않았다.

## 동작·원리

### 1. 두 가지가 변한다 — 코드와 데이터

```text
                  코드가 바뀐다 (PR)                         데이터가 바뀐다 (매일의 적재)
                  ──────────────────                        ────────────────────────────
  고정해 두는 것   데이터 — 적어 둔 행, 어제의 운영 데이터      코드
  언제 보나        병합 전 (CI)                              실행할 때마다
  보는 수단        단위 테스트 · 계약 · 빈 실행                데이터 테스트 · 관측 (10번)
                  운영과 차이 견주기                          검증한 뒤 공개 (7절)
  놓치면           틀린 규칙이 운영 테이블에 들어간다           틀린 원본이 대시보드까지 간다
```

- 파이프라인의 결과는 코드와 데이터 둘 다에 달려 있다. 한쪽을 고정해야 다른 쪽의 변화를 볼 수 있다. 배포 전 테스트는 데이터를 고정하고 코드의 변화를 본다. 10번의 검사는 거꾸로다.
- DataOps 선언문(The DataOps Manifesto, DataKitchen이 관리)의 원칙 가운데 이 글이 다루는 것은 넷이다.
  - 9 "Analytics is code": 도구마다 만들어 내는 코드와 설정이 데이터에 한 일을 기술한다.
  - 11 "Make it reproducible": 데이터 · 설정 · 코드를 모두 버전으로 남긴다.
  - 12 "Disposable environments": 운영을 닮았고, 떨어져 있고, 쉽게 만들고 버리는 환경을 준다.
  - 15 "Quality is paramount": 코드 · 설정 · 데이터의 이상을 자동으로 잡는 토대 위에 파이프라인을 짓는다.
- 테스트할 코드는 변환 SQL만이 아니다. 작업의 순서를 적은 오케스트레이션 코드([18번](../18-workflow-orchestration-and-dag-scheduling/2-summary.md))도 대상이다. Airflow 문서는 DAG을 운영 수준의 코드로 다루라고 적고 세 가지를 든다(Best Practices "Testing a Dag" — 돌려 보지 않았다).
  - 파일을 파이썬으로 그냥 실행해 보는 *로더 테스트*. 설치되지 않은 의존성과 문법 오류를 잡는다.
  - DAG이 오류 없이 읽히고 태스크 수와 의존 관계가 기대와 같은지 보는 단위 테스트.
  - 직접 만든 오퍼레이터는 DAG 실행 없이 `execute()`를 바로 불러 본다.

### 2. 로직을 작은 입력으로 본다 — 적어 둔 행과 표본

- 규칙이 맞는지는 손으로 적은 입력 몇 행과 기대 출력으로 본다. 이것이 단위 테스트이고 정의와 쓰는 자리는 19번 §3에 있다. 입력을 작게 만드는 일반 기법은 [testing/11](../../testing/11-test-data-and-fixtures/2-summary.md)의 픽스처다.
- 적어 둔 행은 **적은 경우만** 본다. 기대 출력에 적지 않은 컬럼은 견주지도 않는다. 해결하는 문제의 그림에서 단위 테스트가 통과한 까닭이다. 기대 출력에 `order_date`가 없었다. 날짜를 적어도 입력이 UTC 10 ~ 12시의 주문뿐이면 여전히 통과했고, 한 행을 20시로 바꾸고 날짜를 적자 실패했다(실험 3의 (가)에서 돌렸다). 그래서 실제 데이터의 일부(표본)로 모델 전체를 돌려 보는 단계를 더 둔다.
- dbt가 주는 수단은 둘이다.
  - `--empty`: 입력을 0행으로 바꿔 SQL을 실행한다. 실제 데이터를 처리하는 비용 없이 DDL과 DML이 웨어하우스에서 도는지 확인한다(문서 "About the `--empty` flag").
  - `--sample`: `ref()`와 `source()`를 시간 창으로 자른 부분 질의로 감싼다. 지금은 시간 기준 표본만 된다. 자를 컬럼(`event_time`)을 적어 두지 않은 상류는 **경고 없이 전체를 읽는다**(문서 "About the `--sample` flag"). 실험 2의 프로젝트에서 7일 창을 주니 `event_time`을 적은 때는 `orders`가 46,666행, 적지 않은 때는 경고 없이 200,000행이 됐다.
- 표본은 뽑는 법에 따라 조인을 망가뜨린다.

#### 실험 1: 표본을 뽑는 두 방법

- 데이터: 합성 원본. 고객 2,000명, 주문 200,000건(2026-11-01부터 30일). 주문의 0.5%쯤(969건)은 고객 표에 없는 고객 번호를 갖고, `USD` 주문은 50건이다.
- "따로"는 주문과 고객을 각자 해시로 N%씩 고른다. "키로"는 고객을 N% 고르고 그 고객의 주문을 모두 가져온다.

(실험, DuckDB 2.0.1 · Python 3.12.3 · 리눅스 x86_64, 2027-01-02 — `exp1_sample.py`)

```text
전체           주문  200000  고객이 붙은 주문  199031 (99.5%)  USD  50  refunded  6148
따로 5%         주문   10086  고객이 붙은 주문     475 (4.7%)  USD   2  refunded   295  고객 표본   97
키로 5%         주문    9739  고객이 붙은 주문    9739 (100.0%)  USD   2  refunded   332  고객 표본   97
따로 1%         주문    2029  고객이 붙은 주문      15 (0.7%)  USD   1  refunded    47  고객 표본   20
키로 1%         주문    2037  고객이 붙은 주문    2037 (100.0%)  USD   1  refunded    61  고객 표본   20
따로 0.1%       주문     216  고객이 붙은 주문       0 (0.0%)  USD   0  refunded     3  고객 표본    1
키로 0.1%       주문     107  고객이 붙은 주문     107 (100.0%)  USD   0  refunded     4  고객 표본    1
```

- 따로 5%씩 뽑으면 주문의 4.7%만 고객을 찾는다. 두 표본이 서로를 모르기 때문이다. 고객을 찾지 못한 주문이 9,611건이라, 이 표본에 참조 무결성 검사를 걸면 코드와 상관없이 그만큼 실패한다(계산: 10,086 − 475).
- 키로 뽑으면 조인은 살지만 다른 것이 사라진다. 고객이 붙은 주문이 100.0%가 됐다. 전체에서는 99.5%다. **고객 표에 없는 주문 969건이 표본에 한 건도 없다.** 부모 쪽에서 키를 골랐기 때문이다.
- 드문 값은 표본이 작아지면 없어진다. `USD`는 0.1% 표본에 0건이다. 표본은 "SQL이 실제 모양의 데이터에서 도는가"를 보는 수단이고, 경계값은 적어 둔 행이 맡는다.

(실험, dbt Core 1.12.8 · dbt-duckdb 1.12.0, 2027-01-02 — `dbt build --empty --target dev`. 시각 칸을 줄이고 모델 줄만 남겼다. 단위 테스트 1개와 데이터 테스트 3개는 모두 PASS였다. 아래 셋째 줄부터는 컬럼 이름을 `regoin`으로 틀리게 고친 뒤의 출력)

```text
4 of 8 OK created sql table model dev_alice.orders ............................. [OK 0 in 0.08s]
8 of 8 OK created sql table model dev_alice.daily_revenue ...................... [OK 0 in 0.09s]
1 of 1 ERROR creating sql table model dev_alice.daily_revenue .................. [ERROR in 0.12s]
  Binder Error: Referenced column "regoin" not found in FROM clause!
```

- 빈 실행은 0행짜리 테이블을 만들었고 없는 컬럼을 0.1초대에 잡았다. 데이터 테스트는 0행이라 전부 통과했다. 빈 실행의 통과는 "SQL이 성립한다"까지만 말한다. 값이 있어야 나는 오류도 지나간다. 지역 이름을 정수로 바꾸는 `cast(c.region as integer)`를 넣으니 빈 실행은 통과했고 실제 데이터에서는 변환 오류로 실패했다.

### 3. 모양을 약속으로 막는다 — 모델 계약

- 생산자와 소비자 사이의 계약이 무엇을 담는지는 [09번](../09-data-contracts-and-schema-registry/2-summary.md)에 있다. 여기서는 그 가운데 **테이블의 모양**(컬럼 이름과 타입)을 배포 전에 강제하는 한 가지 구현을 본다.
- dbt의 *모델 계약(model contract)*: 모델의 YAML에 `contract: {enforced: true}`를 두면 모든 컬럼의 `name`과 `data_type`을 적어야 한다. dbt는 모델을 만들 때 두 가지를 다르게 한다(문서 "Model contracts").
  - 만들기 전에 *사전 점검(preflight)* 을 한다. 모델의 질의가 돌려줄 컬럼의 이름과 타입이 적은 것과 같은지 본다. 컬럼의 순서는 보지 않는다.
  - 컬럼 이름 · 타입 · 제약을 DDL에 넣어 웨어하우스에 보낸다.
- 계약과 데이터 테스트의 차이(같은 문서의 FAQ): 계약은 돌려주는 데이터셋의 **모양**을 정하고, 어기면 모델이 만들어지지 않는다. 데이터 테스트는 만들어진 **뒤에** 내용을 검사한다.
- 타입을 견줄 때 크기 · 정밀도 · 스케일 같은 세부는 보지 않는다(`varchar(256)`과 `varchar(257)`을 가리지 않는다 — 문서 "contract"). 제약은 플랫폼이 강제하는 것만 실제로 막는데, 문서는 대부분의 플랫폼이 `not_null`만 강제한다고 적는다.
- 이전 상태와 견줄 때 dbt는 *깨는 변경(breaking change)* 을 찾는다. 컬럼을 지우는 것, 컬럼의 타입을 바꾸는 것, 제약을 지우거나 바꾸는 것, 계약이 있는 모델을 지우거나 이름을 바꾸거나 끄는 것이다. 버전이 있는 모델이면 오류, 없으면 경고다.

(실험, 같은 환경 — 계약이 걸린 `daily_revenue`의 매출 식 끝에 `/ 1.1`을 붙이고 운영 대상으로 `dbt build`. 시각 칸과 매크로 호출 줄은 줄였다)

```text
1 of 1 ERROR creating sql table model prod.daily_revenue ....................... [ERROR in 0.14s]
  This model has an enforced contract that failed.
  Please ensure the name, data_type, and number of columns in your contract match the columns in your model's definition.

  | column_name | definition_type | contract_type | mismatch_reason    |
  | ----------- | --------------- | ------------- | ------------------ |
  | revenue     | DOUBLE          | HUGEINT       | data type mismatch |
```

- 실패 뒤에 운영 테이블을 조회하니 150행, 합계 4,589,491,000, `revenue` 타입 `HUGEINT`로 그대로였다. 같은 변경을 계약을 끄고 돌리면 오류 없이 `revenue`가 `DOUBLE`인 테이블이 만들어졌다.
- 계약에서 `order_count` 컬럼을 지우고 운영의 이전 상태와 견주게 하니(`--state`) 경고가 났고 빌드는 이어졌다: `Breaking change to contracted, unversioned model daily_revenue` · `Columns were removed: - order_count`. 같은 모델에 버전(`v: 1`)을 붙이고 되풀이하니 오류로 멈췄다.

### 4. 환경을 나눈다 — 스키마와 빌려 읽기

```text
  같은 웨어하우스, 다른 스키마                      고친 것은 orders 하나
  ──────────────────────────                      ───────────────────────────────────────────
  prod        stg_orders  stg_customers  orders  daily_revenue     ← 사용자가 읽는다
  dev_alice   (비어 있다)                                           ← 개발자마다 하나
  ci_pr_42                               orders' daily_revenue'    ← PR마다 하나. 끝나면 지운다
                   ▲            ▲
                   └── orders' 가 읽는 상류는 prod 의 것 (defer)
```

- dbt는 환경을 프로필의 *타깃(target)* 으로 나눈다. 타깃마다 접속 정보와 스키마가 다르다. 문서는 **한 데이터베이스 안의 서로 다른 스키마**로 나누기를 권한다. 설정이 가장 쉽고 비용이 가장 적다는 것이다. 개발자마다 자기 스키마(`dbt_<사용자 이름>`)를 둔다("dbt environments").
- 모델에 따로 스키마를 정해도 dbt는 `<타깃 스키마>_<정한 스키마>`로 만든다. 타깃 스키마를 무시하면 모든 개발자가 같은 스키마에 만들어 서로의 작업을 덮어쓰기 때문이다("Custom schemas").
- dbt 플랫폼의 CI는 PR마다 임시 스키마(`dbt_cloud_pr_<job_id>_<pr_id>`)에 만들고, PR을 닫거나 병합하면 지운다. PR마다 스키마가 달라서 여러 PR의 검사가 동시에 돈다("Continuous integration in dbt").
- 나눈 환경에는 데이터가 없다. 모델 하나를 돌리려면 그 상류가 그 환경에 있어야 한다. 이 비용을 줄이는 방법이 넷이다.
  - **빌려 읽기(defer)**: 고르지 않은 상류가 내 환경에 없으면 다른 환경(운영)의 것을 읽는다(5절).
  - **복사 없는 복제(zero-copy clone)**: Snowflake의 복제본은 만든 순간 원본의 마이크로 파티션을 전부 함께 쓰고 저장 공간을 더 쓰지 않는다. 어느 쪽이든 고치면 그쪽만의 새 파티션이 생긴다(Snowflake "Cloned table, schema, and database storage"). `dbt clone`은 이 기능이 있는 플랫폼(Snowflake · Databricks · BigQuery)에서 원본이 테이블이면 복제본을, 그 밖에는 원본을 가리키는 뷰를 만든다("clone").
  - **테이블의 브랜치**: Iceberg의 브랜치는 스냅샷을 가리키는 이름이고 따로 쓸 수 있다(7절). 다만 스키마는 브랜치마다 따로가 아니다. 문서는 테이블의 스키마가 모든 브랜치에 걸쳐 유효하다고 적는다("Branching and Tagging").
  - **데이터 줄이기**: 타깃 이름을 보고 개발에서만 최근 며칠로 자른다(문서 "Best practices for workflows"의 `target.name == 'dev'` 패턴). 2절의 `--sample`도 여기에 든다.

### 5. 바뀐 것만 만든다 — 상태 비교와 defer

- dbt는 실행하면서 프로젝트의 노드들을 적은 `manifest.json`을 산출물로 남긴다. 운영 실행의 manifest를 `--state`로 주면 지금 코드와 견줄 수 있다("About local state in dbt").
  - `state:modified`: 새 노드와, 이전과 달라진 노드. 뒤에 `+`를 붙이면 그 하류까지다.
  - `--defer`: `ref`를 풀 때 그 노드가 **고른 노드가 아니고 내 환경에 없으면** 상태 manifest의 환경을 가리킨다. `--favor-state`를 주면 내 환경에 있어도 상태 쪽을 가리킨다("Defer").
- 둘을 합친 것을 문서는 "slim CI"라 부른다: `dbt run -s state:modified+ --defer --state <운영 산출물>`.
- 상태 비교가 보지 못하는 것(문서 "Caveats to state comparison" · FAQ)
  - `var`나 `env_var`의 값만 바뀐 것은 그 모델을 바뀐 것으로 잡지 못한다(`var`는 돌려서 확인했다). 다만 그 값 때문에 모델의 설정이 달라지면 잡힐 수 있다고 문서는 적는다.
  - `tags`와 `meta`의 변경은 세지 않는다(의도된 동작).
  - 1 MiB를 넘는 seed 파일은 내용이 아니라 경로로만 견준다.
  - 파일이 바뀌었는지를 볼 뿐 상류 **데이터**가 바뀌었는지는 보지 않는다. 공백이나 별칭만 바꿔도 바뀐 것으로 센다.

#### 실험 2: 모델 하나를 고친 PR

프로젝트는 `stg_orders` · `stg_customers`(뷰) → `orders` → `daily_revenue`(테이블) 네 모델이다. 운영을 만들고 그 manifest를 남긴 뒤, `orders`의 날짜 식을 `cast(ordered_at as date)`에서 `cast(ordered_at + interval 9 hour as date)`로 고쳤다.

(실험, dbt Core 1.12.8 · dbt-duckdb 1.12.0 · DuckDB 2.0.1, 2027-01-02 — `dbt ls -s "state:modified+" --state ../prod-artifacts --target ci`. 머리의 로그 줄은 줄였다)

```text
shop.daily_revenue
shop.orders
shop.accepted_values_orders_order_status__completed__cancelled__refunded
shop.not_null_orders_order_id
shop.unique_orders_order_id
unit_test:shop.revenue_rule
```

- `+` 없이 `state:modified`만 주면 `daily_revenue`가 빠진 다섯 줄이 나왔다. 정제 모델 둘은 어느 쪽에도 없다.
- 같은 선택을 `--defer` 없이 빌드하면 첫 노드에서 실패했다: `relation "wh"."ci_pr_42"."stg_orders" because the relation doesn't exist`. `--defer --state ../prod-artifacts`를 붙이자 6개가 모두 통과했고, 실행된 SQL의 상류는 운영을 가리켰다.

(실험, 같은 환경 — `--defer`로 빌드한 뒤 `target/run/…/orders.sql`의 `from` 절)

```text
from "wh"."prod"."stg_orders" as o
left join "wh"."prod"."stg_customers" as c on c.customer_id = o.customer_id
```

- CI 스키마(`ci_pr_42`)에는 고친 `orders`와 그 하류 `daily_revenue` 두 테이블만 생겼다. 정제 뷰 둘은 만들어지지 않았다.
- 주석 한 줄만 더한 `stg_customers`도 `state:modified+`에 잡혔고 하류 둘까지 셋이 골라졌다.
- CI 스키마에 지난 실행의 `orders`(7일치만 든 것)가 남아 있을 때 `daily_revenue`만 `--defer`로 빌드하니 35행이 됐다. dbt가 내 환경에 있는 것을 먼저 읽었기 때문이다. `--favor-state`를 붙이니 150행이었다.

### 6. 운영과 견준다 — 차이 견주기

```text
  prod.orders (옛 코드)              ci_pr_42.orders (새 코드)        같은 입력에서 만든 두 결과
        └──────────── 키(order_id)로 맞춘다 ────────────┘
   한쪽에만 있는 키  → 빠진 행 · 더해진 행
   양쪽에 있는 키    → 열마다 값이 다른 행의 수
```

- 테스트는 "규칙을 어겼나"를 보고, 차이 견주기는 "무엇이 얼마나 달라졌나"를 본다. 새 코드의 결과를 기대값과 견주는 것이 아니라 **지금 운영의 결과**와 견준다. 옛 동작을 기준으로 삼는 점에서 [testing/17](../../testing/17-characterization-tests-legacy/2-summary.md)의 골든 마스터와 같은 발상이다.
- 전제는 두 테이블이 같은 입력에서 만들어졌다는 것이다. 모델이 멱등해야 성립한다(08번). dbt 문서도 상태 선택과 defer가 모델의 멱등성에 기댄다고 적는다.
- 도구의 예
  - dbt-audit-helper(dbt Labs의 패키지): `compare_and_classify_query_results`는 두 질의를 기본 키로 맞춰 행마다 `identical` · `modified` · `added` · `removed`로 나누고 수를 센다. `compare_all_columns`는 컬럼마다 완전히 같은 행, 값이 어긋난 행, 한쪽이 NULL인 행, 한쪽에 없는 행의 수를 낸다. `quick_are_queries_identical`은 전체 행의 해시를 견줘 같은지만 빨리 답한다. 지금은 Snowflake와 BigQuery에서만 된다(README — 돌려 보지 않았다).
  - dbt 플랫폼의 Advanced CI "compare changes": PR의 결과와 운영의 마지막 상태를 견줘 기본 키 · 행 · 컬럼의 변화를 실행 화면에 보이고, 그 요약을 PR에 댓글로 단다. Enterprise 요금제의 기능이다("Advanced CI" — 돌려 보지 않았다).
- 두 쪽의 데이터 범위가 다르면 차이가 거짓으로 난다. 문서가 드는 경우는 둘이다. CI가 데이터의 일부만 만들면 빠진 부분이 "지워진 행"으로 보이고, CI가 더 늦게 돌아 더 새 데이터를 가지면 "새 행"으로 보인다. 모델에 `event_time` 컬럼을 적어 두면 두 쪽에 모두 있는 시간 구간만 견준다("Optimizing comparisons").

#### 실험 3: 테스트는 모두 통과한 세 변경

세 변경 모두 실험 2처럼 CI 스키마에 빌드했다. (가)와 (나)는 단위 테스트 1개와 데이터 테스트 3개가 전부 PASS였다.

(실험, 같은 환경 — `diff.py`가 `prod`와 `ci_pr_42`의 같은 테이블을 키로 맞춘 결과. 세 실행의 출력을 모아 줄을 맞췄고, 차이가 0인 열의 줄은 줄였다. "전체 합" 줄은 따로 조회한 값이다)

```text
(가) 날짜를 한국 시각으로
orders          rows: a 200,000  b 200,000   removed(only in a) 0   added(only in b) 0   matched 200,000
                  order_date     differs in   75,000 matched rows (37.5%)
daily_revenue   rows: a 150  b 155   removed(only in a) 0   added(only in b) 5   matched 150
                  order_count    differs in      144 matched rows (96.0%)
                  revenue        differs in      150 matched rows (100.0%)
                전체 합: 매출 4,589,491,000 → 4,589,491,000 · 주문 수 200,000 → 200,000

(나) left join 을 join 으로 "정리"
orders          rows: a 200,000  b 199,031   removed(only in a) 969   added(only in b) 0   matched 199,031
daily_revenue   rows: a 150  b 120   removed(only in a) 30   added(only in b) 0   matched 120
                전체 합: 매출 4,589,491,000 → 4,567,256,000 · 주문 수 200,000 → 199,031

(다) 로직은 그대로, CI 에서만 최근 7일
orders          rows: a 200,000  b 46,666   removed(only in a) 153,334   added(only in b) 0   matched 46,666
orders (order_date >= 2026-11-24 인 행만)
                rows: a 46,666  b 46,666   removed(only in a) 0   added(only in b) 0   matched 46,666
```

- (가) 행 수와 전체 합은 그대로다. 달라진 것은 `order_date` 한 열의 37.5%(24시간 가운데 9시간)다. 그 결과 일별 매출은 150행 모두의 숫자가 바뀌고 12-01의 5행이 새로 생긴다. 서울의 11-01 매출은 35,811,000에서 22,118,000이 됐다. 의도한 변경이지만 **퍼지는 범위**는 테스트 결과에 없었다.
- (나) 고객 표에 없는 주문 969건이 사라졌다. 일별 매출에서는 지역이 `unknown`인 30행이 통째로 빠졌다. `unique` · `not_null` · `accepted_values`는 남은 행만 보므로 통과한다. 단위 테스트의 입력 3행에는 고객이 없는 주문이 없었다.
- (다) 코드의 로직은 같은데 "15만 행 삭제"가 나왔다. 두 쪽에 모두 있는 구간만 견주니 차이가 0이다. 이 변경에서는 단위 테스트도 실패했다. 타깃이 `ci`일 때만 붙는 `where`가 2026-11-03으로 적어 둔 입력 3행을 모두 걸러 냈다. `where`를 모델에서 빼고 `--sample`로 같은 7일을 자르니 단위 테스트는 통과했지만 빠진 행은 153,334 그대로였다. 줄이는 자리를 옮겨도 두 쪽의 범위는 여전히 다르다.

### 7. 검증한 뒤 공개한다 — write-audit-publish

```text
  바로 덮어쓰고 검사 (A)                     따로 쓰고 → 검사 → 공개 (B)
  ──────────────────                       ───────────────────────────
  운영 테이블을 새 결과로 바꾼다              ① 쓰기: 읽는 쪽이 보지 않는 자리에 쓴다
  검사한다                                   ② 검사: 거기서 검사한다
  실패 → 읽는 쪽은 이미 틀린 값을 본다         ③ 공개: 통과하면 이름이 가리키는 곳만 바꾼다
                                             실패 → 공개하지 않는다. 읽는 쪽은 어제 값을 본다 (늦음)
```

- 1절의 오른쪽 칸(데이터가 바뀐다)에 대한 배포 쪽의 답이다. 10번 §3은 dbt의 데이터 테스트가 모델이 만들어진 **뒤** 돌아서 이미 갱신된 테이블을 되돌리지 않는다는 것까지 말했다. 이 절은 그 "검증용 자리에서 검사한 뒤 게시"의 모양이다.
- Iceberg 문서의 *검사용 브랜치(audit branch)* 절차("Branching and Tagging")
  - 테이블 속성 `write.wap.enabled`를 켠다(기본값 `false` — "Configuration").
  - `audit-branch`를 만들고 쓰기를 그 브랜치로 보낸다(`spark.wap.branch`). 메인 테이블의 이력과 따로다.
  - 검증 작업이 그 브랜치의 상태를 검사한다.
  - 통과하면 `fast_forward` 프로시저로 `main`을 그 브랜치의 끝으로 옮긴다.
- 테이블 포맷이 없으면 같은 일을 이름으로 한다. 날짜마다 새 스키마에 만들고, 사용자가 읽는 뷰가 가리키는 곳을 바꾼다. 환경 두 벌을 두고 가리키는 곳을 넘기는 블루그린(reliability/23)과 같다. dbt 문서는 `dbt clone`의 쓸모로 블루그린 배포를 든다.

#### 실험 4: 하루치가 두 번 실린 날

원본에 11-30 하루치 6,666행이 한 번 더 실렸다. 검사는 "그날의 매출이 앞선 7일 중앙값의 0.5배에서 1.5배 사이인가" 하나다.

(실험, DuckDB 2.0.1 · Python 3.12.3, 2027-01-02 — `exp6_publish.py`. 값은 서울의 11-30 매출)

```text
처음        A(seoul 11-30) = 38824000   B = 38824000
원본에 다시 실린 행: 6666
(A) 검사에 걸린 날: [(datetime.date(2026, 11, 30), 309992000, 153564000)]
(A) 검사 실패 뒤 읽는 쪽이 보는 값 = 77648000
(B) 검사에 걸린 날: [(datetime.date(2026, 11, 30), 309992000, 153564000)]
(B) 검사 실패 뒤 읽는 쪽이 보는 값 = 38824000
(B) 고친 뒤 검사에 걸린 날: []
(B) 공개 전에 시작한 읽기: 공개 전 (datetime.date(2026, 11, 30), 150) · 공개 뒤에도 (datetime.date(2026, 11, 30), 150)   새 읽기: (datetime.date(2026, 12, 1), 155)
```

- 검사는 두 방식에서 똑같이 걸렸다. 다른 것은 실패한 뒤다. (A)의 읽는 쪽은 두 배가 된 77,648,000을 보고, (B)의 읽는 쪽은 어제의 38,824,000을 본다.
- (B)의 공개는 `create or replace view` 한 문장이다. 공개 전에 시작한 읽기 트랜잭션은 끝까지 옛 결과(150행)를 봤고 새 읽기는 새 결과(155행)를 봤다. 반쯤 바뀐 상태는 없었다.
- 옛 스키마(`build_1130`)가 남아 있어서 되돌리기는 뷰를 다시 돌려놓는 것이다. 그 대가는 저장 공간과, 남은 것을 치우는 작업이다.

## 쓰이는 자료구조·알고리즘

- **의존 그래프의 하류 찾기** — `state:modified+`는 바뀐 노드에서 간선을 따라 닿는 노드를 모두 모은다. [data-structure/34](../../data-structure/34-dependency-resolver/2-summary.md) · [algorithm/11](../../algorithm/11-bfs/2-summary.md)
- **해시로 같은지 보기** — dbt는 1 MiB보다 작은 seed 파일의 해시를 저장해 내용이 바뀌었는지 본다. 행 전체의 해시를 견주는 빠른 검사도 같은 발상이다. 해시가 같으면 같다고 보되 어디가 다른지는 말해 주지 못한다. [algorithm/12](../../algorithm/12-hash-functions/2-summary.md)
- **키로 맞춘 전체 외부 조인** — 차이 견주기의 몸통이다. 두 집합의 차(한쪽에만 있는 키)와 교집합(양쪽의 값 비교)을 한 번에 얻는다. [database/11](../../database/11-join-algorithms/2-summary.md)
- **이름이 스냅샷을 가리킨다** — 복제본 · 브랜치 · 뷰 바꾸기는 데이터를 복사하지 않고 가리키는 곳만 바꾼다. 읽는 쪽이 옛 스냅샷을 끝까지 보는 것은 MVCC다. [14번](../14-lakehouse-table-formats/2-summary.md) · [database/16](../../database/16-mvcc/2-summary.md)

## 적용 — 풀어나가는 법

### 1. PR 하나가 지나는 길

쉬운 예부터 보자. 식당의 새 레시피는 재료가 맞는지 보고(모양), 작은 냄비에 끓이고(환경), 옛 국물과 견주고(차이), 그 뒤에 손님 솥을 바꾼다(공개). 싼 검사가 앞에 온다.

1. **읽히는가** — 프로젝트를 파싱하고 SQL 문법 검사기를 돌린다. 데이터가 필요 없다.
2. **로직이 맞는가** — 단위 테스트. 적어 둔 행만 쓴다.
3. **모양이 맞는가** — 계약의 사전 점검, 빈 실행. 0행으로 웨어하우스에서 돈다.
4. **실제 데이터에서 도는가** — 바뀐 모델과 하류만 CI 스키마에 만들고 데이터 테스트를 돌린다. 상류는 운영을 빌려 읽는다.
5. **무엇이 달라졌나** — 운영의 같은 테이블과 키로 견준다. 행 수, 한쪽에만 있는 키, 열마다 다른 행의 수, 전체 합.
6. **사람이 본다** — 차이가 PR의 의도와 맞는지. 의도하지 않은 열이 바뀌었거나 행이 사라졌으면 멈춘다.
7. **병합한 뒤에도** — 운영 실행은 검증한 뒤 공개한다(7절). 코드가 맞아도 오늘의 원본이 틀릴 수 있다.

같은 구조를 실무로 옮길 때 정할 것:

- [ ] 개발자와 PR마다 스키마가 따로인가? 끝난 PR의 스키마를 지우는 작업이 있나?
- [ ] 운영 실행의 manifest를 CI가 읽을 수 있는 곳에 남기나?
- [ ] 다른 팀이 읽는 모델에 계약이 걸려 있나?
- [ ] 모델마다 기본 키가 무엇인지 적혀 있나? 키가 없으면 견줄 수 없다.
- [ ] CI가 데이터를 줄여 만들면, 차이 견주기도 같은 구간만 보나?

### 2. CI 작업의 모양 (dbt Core 1.12 — 실험에 쓴 명령)

```sh
# 운영 실행이 남긴 manifest.json 을 prod-artifacts/ 에 받아 둔 뒤
dbt ls    -s "state:modified+" --state prod-artifacts --target ci      # 무엇이 골라지나
dbt build -s "state:modified+" --state prod-artifacts --target ci --defer
# 단위 테스트 → 모델 → 데이터 테스트의 차례로 돈다(19번 §3). 그 뒤 차이를 본다(아래 3)
```

```yaml
models:
  - name: daily_revenue
    config:
      contract:
        enforced: true
    columns:
      - name: order_date
        data_type: date
      - name: region
        data_type: varchar
      - name: order_count
        data_type: bigint
      - name: revenue
        data_type: hugeint
```

- CI 스키마는 PR마다 다르게 하고 실행 전에 비운다. 남은 테이블이 있으면 `--defer`가 운영 대신 그것을 읽는다(실험 2).
- 타깃에 따라 데이터를 자르는 `where`를 모델에 넣으면 단위 테스트의 입력도 잘린다(실험 3 (다)). 자르는 조건은 단위 테스트의 입력 날짜가 걸리지 않게 두거나, 자르는 일을 `--sample`처럼 모델 밖에 둔다. 어느 쪽이든 차이는 같은 구간만 견준다.

### 3. 차이를 보는 질의 (DuckDB 2.0.1 — 실험 3 (가)의 상태에서 돌린 것)

```sql
select count(*) filter (where b.order_id is null)                     as removed,
       count(*) filter (where a.order_id is null)                     as added,
       count(*) filter (where a.order_id = b.order_id
                          and a.order_date is distinct from b.order_date) as order_date_differs,
       count(*) filter (where a.order_id = b.order_id
                          and a.amount is distinct from b.amount)         as amount_differs
from prod.orders a
full outer join ci_pr_42.orders b on a.order_id = b.order_id;
```

- 결과는 `(0, 0, 75000, 0)`이었다.
- 값은 `<>`가 아니라 `is distinct from`으로 견준다. `<>`는 한쪽이 NULL이면 참이 아니라서, 값이 NULL로 바뀐 행을 세지 못한다([database/04](../../database/04-sql-joins-and-aggregation/2-summary.md)).
- 키는 두 쪽에서 유일해야 한다. 유일하지 않으면 조인이 행을 부풀려 수가 맞지 않는다. audit-helper의 README도 기본 키가 두 테이블에서 유일하고 NULL이 아니어야 한다고 적는다.

### 4. 확인하는 명령

```sh
# 지금 코드가 운영과 무엇이 다른가(모델만)
dbt ls -s "state:modified" --state prod-artifacts --resource-type model
# defer 가 어디를 가리켰나: 실행된 SQL 의 from 절을 본다
grep -n 'from "' target/run/shop/models/orders.sql
# SQL 이 성립하는가만 싸게 본다
dbt build --empty --target dev
```

- 세 명령 모두 실험 환경에서 돌렸다. 둘째 명령은 `from "wh"."prod"."stg_orders" as o`를 냈다.
- 차이가 뜻밖에 클 때는 먼저 두 쪽의 행 수와 날짜 범위를 본다. 범위가 다르면 코드가 아니라 환경의 차이다.

## 장애 시나리오와 대처

### 1. 테스트는 전부 통과했는데 행이 사라졌다

- **현상**: 조인이나 필터를 정리한 PR을 병합한 뒤 주문 수와 매출이 조금 줄었다.
- **보이는 형태**: CI는 초록이다. 대시보드에서 한 구분(지역 `unknown`)이 통째로 없어졌다. 실험 3 (나)에서는 200,000행 가운데 969행이 빠졌고 매출 합이 22,235,000 줄었다.
- **원인**: 걸려 있던 데이터 테스트 셋은 남은 행이 규칙을 지키는지만 본다. 단위 테스트의 입력에는 짝이 없는 행이 없었다. "행이 빠지지 않는다"를 보는 검사가 없었다.
- **대처**: 병합 전에 운영과 키로 견줘 한쪽에만 있는 행의 수를 본다. 빠진 경우(고객이 없는 주문)를 단위 테스트의 입력에 더한다. 행 수를 상류와 맞추는 데이터 테스트를 둔다(10번).

### 2. 차이 견주기가 "15만 행 삭제"를 낸다

- **현상**: 로직을 건드리지 않은 PR인데 차이 보고서가 대량 삭제를 보여 준다. 사람들이 보고서를 믿지 않게 된다.
- **보이는 형태**: 값이 다른 행은 0이고 한쪽에만 있는 행만 많다(실험 3 (다): 153,334). 빠진 행의 날짜가 한쪽으로 몰려 있다.
- **원인**: CI가 데이터의 일부만 만들었거나 운영과 다른 시각의 데이터를 읽었다. 두 테이블이 같은 입력에서 나오지 않았다.
- **대처**: 두 쪽에 모두 있는 구간으로 견주는 범위를 좁힌다. CI가 읽는 상류를 운영의 것으로 고정한다(defer).

### 3. CI 스키마에 남은 옛 테이블을 읽는다

- **현상**: 같은 PR을 다시 돌렸더니 하류 모델의 행 수가 지난번과 다르다. 또는 고치지 않은 모델의 결과가 운영과 다르다.
- **보이는 형태**: 실험 2에서 `daily_revenue`가 150행이 아니라 35행으로 만들어졌다. 실행된 SQL의 `from`이 `prod`가 아니라 CI 스키마를 가리킨다.
- **원인**: `--defer`는 내 환경에 그 테이블이 **없을 때만** 다른 환경을 가리킨다. 지난 실행이 남긴 테이블이 있으면 그것을 읽는다.
- **대처**: CI 스키마를 PR(또는 커밋)마다 새로 만들고 끝나면 지운다. 남은 것을 무시하려면 `--favor-state`를 쓴다.

### 4. 표본을 테이블마다 따로 뽑았다

- **현상**: 개발 환경에서 조인 결과가 거의 비고, 참조 무결성 테스트가 코드와 상관없이 실패한다.
- **보이는 형태**: 실험 1에서 5% 표본끼리의 조인은 주문의 4.7%만 고객을 찾았다. 나머지 9,611건은 `relationships` 검사의 실패 행이 된다.
- **원인**: 두 표본이 서로의 키를 모른다. defer로 한쪽은 표본을, 한쪽은 운영 전체를 읽을 때도 같은 일이 생긴다(dbt 문서 "Defer"의 주의).
- **대처**: 키를 기준으로 뽑는다(부모에서 키를 고르고 자식은 그 키의 행을 모두). 그래도 부모가 없는 자식 행은 표본에 없으므로 그 경우는 단위 테스트로 본다. 표본 환경에서는 `relationships` 테스트를 빼는 방법도 문서에 있다.

### 5. 검사가 덮어쓴 뒤에 돈다

- **현상**: 데이터 테스트가 실패 알림을 보냈는데 대시보드에는 이미 틀린 숫자가 떠 있다.
- **보이는 형태**: 잡은 실패로 끝났다. 그런데 운영 테이블은 새 값이다(실험 4 (A): 38,824,000이어야 할 값이 77,648,000).
- **원인**: 운영 테이블을 먼저 바꾸고 나서 검사했다. 실패는 알려 줄 뿐 되돌리지 않는다.
- **대처**: 읽는 쪽이 보지 않는 자리에 쓰고, 검사하고, 통과하면 공개한다. 공개가 막힌 날은 데이터가 늦으므로 신선도 경보로 보이게 한다(10번 §3).

## 핵심 문장

- 파이프라인의 결과는 코드와 데이터 둘 다에 달려 있다. 배포 전 테스트는 데이터를 고정하고 코드의 변화를 보며, 도는 중의 검사는 코드를 고정하고 데이터의 변화를 본다.
- 싼 검사가 앞에 온다. 적어 둔 행의 단위 테스트, 계약의 사전 점검과 빈 실행, 바뀐 모델만의 빌드, 운영과의 차이 견주기의 차례다. 뒤로 갈수록 실제 데이터를 더 쓰고, 앞 단계가 보지 않은 것을 본다.
- 환경은 스키마로 나누고, 상류는 운영의 것을 빌려 읽거나 복사 없이 복제한다. 나눈 환경의 값은 그 안의 데이터가 무엇인가에 달려 있어서, 줄인 데이터와 남은 테이블이 결과를 바꾼다.
- 테스트는 규칙을 어겼는지를 말하고, 차이 견주기는 무엇이 얼마나 달라졌는지를 말한다. 통과한 변경도 열 하나의 37.5%를 바꾸거나 969행을 지울 수 있다. 차이가 의도와 맞는지는 사람이 본다.
- 코드가 맞아도 오늘의 원본이 틀릴 수 있다. 그래서 운영 실행은 따로 쓰고, 검사하고, 통과한 것만 공개한다. 그 값은 늦은 데이터다.

## 관련 주제·근거

- 선행
  - [08-idempotent-pipelines-and-backfill](../08-idempotent-pipelines-and-backfill/2-summary.md) — 같은 입력이면 같은 출력, 덮어쓰는 동안 읽는 쪽이 보는 것
  - [10-data-quality-and-data-observability](../10-data-quality-and-data-observability/2-summary.md) — 데이터 테스트의 정의, 차단과 경고 · [19-transformation-layers-and-semantic-layer](../19-transformation-layers-and-semantic-layer/2-summary.md) — 모델과 `ref`, 단위 테스트와 데이터 테스트
  - [testing/08-integration-tests-real-dependencies](../../testing/08-integration-tests-real-dependencies/2-summary.md) — 운영과 같은 엔진에서 테스트해야 하는 까닭
- 후속·연결
  - [09-data-contracts-and-schema-registry](../09-data-contracts-and-schema-registry/2-summary.md) — 계약에 담기는 것, 호환성 · [11-data-lineage](../11-data-lineage/2-summary.md) — 하류를 찾는 그래프 · [14-lakehouse-table-formats](../14-lakehouse-table-formats/2-summary.md) — 스냅샷과 브랜치의 바탕 · [18-workflow-orchestration-and-dag-scheduling](../18-workflow-orchestration-and-dag-scheduling/2-summary.md)
  - [testing/11-test-data-and-fixtures](../../testing/11-test-data-and-fixtures/2-summary.md) · [testing/17-characterization-tests-legacy](../../testing/17-characterization-tests-legacy/2-summary.md) — 골든 마스터 · [testing/13-contract-testing](../../testing/13-contract-testing/2-summary.md)
  - [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) · [reliability/23-deployment-strategies](../../reliability/23-deployment-strategies/2-summary.md) — 블루그린
  - [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md) · [algorithm/11-bfs](../../algorithm/11-bfs/2-summary.md) · [algorithm/12-hash-functions](../../algorithm/12-hash-functions/2-summary.md) · [database/11-join-algorithms](../../database/11-join-algorithms/2-summary.md) · [database/04-sql-joins-and-aggregation](../../database/04-sql-joins-and-aggregation/2-summary.md) · [database/16-mvcc](../../database/16-mvcc/2-summary.md)
- 문서(dbt 문서 저장소 `dbt-labs/docs.getdbt.com`의 `current` 브랜치에서 원문을 받아 읽었다, 2027-01-01. 공개 자리는 <https://docs.getdbt.com/>)
  - "Model contracts" · 설정 참조 "contract" — 사전 점검, 테스트와의 차이, 깨는 변경, 타입 비교의 범위
  - "About environments" · "dbt environments" · "Custom schemas" — 타깃과 스키마로 나누기, 스키마 이름의 규칙
  - "About local state in dbt" · 선택 방법 참조의 `state` · "Defer" · "Caveats to state comparison" · FAQ "How is dbt State different from using state:modified?" · "About dbt clone command"
  - "About the `--empty` flag" · "About the `--sample` flag" · "Best practices for workflows"(slim CI, 개발에서 데이터 줄이기)
  - "Continuous integration in dbt" · "Advanced CI" — PR마다의 임시 스키마, compare changes와 겹치는 구간
- 그 밖의 1차 출처(2027-01-01에 받았다)
  - dbt-audit-helper 저장소의 README <https://github.com/dbt-labs/dbt-audit-helper>(0.14.0, 2026-05-19 릴리스)
  - Apache Iceberg 문서(저장소 `apache/iceberg`의 main) — "Branching and Tagging"(Audit Branch, 브랜치와 스키마) · "Configuration"(`write.wap.enabled`) · "Spark Procedures"(`fast_forward`) <https://iceberg.apache.org/docs/latest/branching/>
  - Snowflake 문서 "Data storage considerations"의 "Cloned table, schema, and database storage" 절 <https://docs.snowflake.com/en/user-guide/tables-storage-considerations> · "CREATE … CLONE"
  - The DataOps Manifesto <https://dataopsmanifesto.org/en/> — 원칙 9 · 11 · 12 · 15
  - Apache Airflow 문서 "Best Practices"(저장소 `apache/airflow`의 main, `airflow-core/docs/best-practices.rst`)의 "Testing a Dag"
- 실험 목록(저장소 밖 임시 자리, 리눅스 x86_64, 2027-01-02. Python 3.12.3 가상 환경에 PyPI의 dbt-core 1.12.8 · dbt-duckdb 1.12.0 · duckdb 2.0.1. 웨어하우스는 파일 하나짜리 DuckDB. `run_all.sh`로 처음부터 두 번 돌려 같은 숫자를 봤다)
  - 1 `gen.py` + `exp1_sample.py` — 합성 원본(고객 2,000 · 주문 200,000)에서 따로 뽑은 표본과 키로 뽑은 표본
  - 2 `dbt ls` · `dbt build`에 `state:modified+` · `--defer` · `--favor-state` — 고른 노드, defer가 없을 때의 실패, 실행된 SQL, 남은 CI 테이블, 주석만 바꾼 모델, `var`의 값만 바꾼 비교
  - 3 `diff.py` — 세 변경(한국 시각 · `join` · 최근 7일)을 운영과 키로 견주기. 적용 3절의 질의도 (가)의 상태에서 돌렸다. 단위 테스트의 입력 시각과 기대 컬럼을 바꾼 것, `--sample`로 7일을 자른 것도 여기서 돌렸다
  - 4 계약 — 타입을 바꾼 빌드, 계약을 끈 빌드, 컬럼을 지운 뒤의 상태 비교(버전이 없을 때와 있을 때)
  - 5 `dbt build --empty` — 빈 실행, 컬럼 이름 오타, 값이 있어야 나는 변환 오류
  - 6 `exp6_publish.py` — 바로 덮어쓰기와 따로 쓰고 공개하기, 공개 전에 시작한 읽기 트랜잭션
- 돌리지 않은 것: Snowflake · BigQuery · Databricks의 복제와 `dbt clone`, Iceberg의 브랜치와 `fast_forward`(Spark), dbt 플랫폼의 CI와 Advanced CI, dbt-audit-helper의 매크로, dbt v2 엔진, Airflow의 DAG 테스트. 이 부분은 문서의 인용이다.
