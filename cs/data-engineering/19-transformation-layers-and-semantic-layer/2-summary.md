# data-engineering/19-transformation-layers-and-semantic-layer — 변환의 층과 시맨틱 레이어: 원본 → 정제 → 마트, SQL 변환을 모듈로 나누고 테스트하기, 지표의 정의를 한 곳에 두기 — 정리 (힌트)

## 해결하는 문제

[02번](../02-oltp-olap-and-warehouse/2-summary.md)은 분석 저장소에 층이 있다는 것과 ELT(원본을 먼저 싣고 웨어하우스 안에서 변환)를 다뤘고, [03번](../03-dimensional-modeling/2-summary.md)·[04번](../04-slowly-changing-dimensions/2-summary.md)은 마지막 층에 놓일 팩트와 차원의 모양을 다뤘다. 그 사이에 빠진 것이 있다. 원본에서 마트까지 가는 **변환 SQL 자체를 어떻게 나누고, 어떻게 검사하고, 그 위의 지표를 어디에 정의하나**다. 이 글은 그 자리를 메운다. [16번](../16-de-symptom-index/2-summary.md)의 증상 "대시보드마다 숫자가 다르다"는 원인을 찾는 법까지만 말한다. 여기서는 그 증상이 생기지 않게 하는 구조를 본다. 지표 하나를 무엇으로 정의할지는 [data-analysis/16](../../data-analysis/16-metrics-design/2-summary.md)의 주제이고, 이 글은 정해진 정의를 **한 곳에만 적어 두는 법**을 다룬다.

변환을 나누지 않으면 이렇게 된다.

```text
  원본 테이블 raw_orders (status: done · DONE · cancel · refund,  is_test: Y · N)
        │
        ├─→ 대시보드 A의 SQL:  WHERE status = 'done'             → 11월 매출 139,000
        ├─→ 대시보드 B의 SQL:  WHERE lower(status) <> 'cancel'   → 11월 매출 199,000
        └─→ 정산 리포트의 SQL: 완료만, 테스트 주문 제외           → 11월 매출  60,000

  세 SQL은 각자 오류 없이 돈다. "매출"의 규칙이 세 곳에 따로 적혀 있을 뿐이다.
```

- *변환(transformation)*: 원본 데이터를 분석에 쓸 모양으로 바꾸는 일. 이름 바꾸기·타입 맞추기·조인·집계가 모두 여기에 든다.
- *변환의 층*: 변환을 한 번에 하지 않고 단계로 나눈 것. 앞 단계의 결과만 다음 단계가 읽는다.
- *시맨틱 레이어(semantic layer)*: 지표의 계산식과 지표를 자를 수 있는 축을 한 곳에 선언해 두고, 질의가 올 때마다 그 선언에서 SQL을 만들어 주는 층.

쉬운 예: 급식실에서 반찬마다 조리사가 밭에서 온 채소를 각자 씻고 각자 썬다고 하자.
- 어떤 조리사는 껍질을 벗기고 어떤 조리사는 안 벗긴다. 같은 "감자 100 g"이 반찬마다 다르다.
- 그래서 손질 담당이 한 번 씻고 다듬어 둔 재료만 조리대로 보낸다.
- "1인분"이 몇 g인지는 식단표 한 장에 적는다. 조리사가 각자 정하지 않는다.

똑같은 구조다.\
"밭에서 온 채소 = 원본 층", "손질한 재료 = 정제 층", "완성된 반찬 = 마트", "1인분을 적은 식단표 = 지표 정의"다.

실무 예:
- 마케팅 대시보드와 재무 리포트의 월 매출이 다르다. 한쪽은 환불을 빼고 한쪽은 안 뺀다.
- 원본의 상태 코드에 대문자 값이 섞여 들어온 날부터 한 대시보드의 매출만 줄었다.
- 월별로 미리 계산해 둔 "평균 주문 금액"을 분기 화면이 다시 평균 내어 다른 숫자가 나왔다.

이 글의 도구 이름과 설정은 dbt Core 1.12.8(2026-12-02 PyPI 등록)과 MetricFlow 0.214.0의 문서·실행 결과를 기준으로 한다. dbt는 `select` 문으로 쓴 변환을 웨어하우스 안에서 실행해 주는 도구다. 층의 개념은 도구와 무관하고, dbt는 그 개념을 파일과 설정으로 옮긴 한 가지 예다. dbt 문서는 엔진을 dbt v1과 dbt v2로 나눠 적는다. 실험은 v1인 dbt Core 1.12.8로 돌렸고, v2에서 설정의 꼴과 동작이 같은지는 확인하지 않았다.

## 동작·원리

### 1. 변환을 층으로 쌓는다 — 원본 · 정제 · 마트

```text
  원본 층                정제 층                   (중간 층)                  마트
  raw_orders      ─→   stg_orders          ─┐
  원본 그대로           이름·타입·값 맞춤      ├─→ int_… (조인·grain 바꾸기) ─→ orders    ─→ BI·지표
  raw_customers   ─→   stg_customers       ─┘                               customers
                       원본 테이블과 1:1                                     개체 하나 = 행 하나

  왼쪽: 바깥 시스템이 정한 모양(테이블이 많고 좁다)  →→  오른쪽: 우리가 정한 모양(테이블이 적고 넓다)
```

dbt 문서 "How we structure our dbt projects"는 이 흐름을 "source-conformed"에서 "business-conformed"로 옮겨 가는 일이라고 부른다. 앞쪽은 우리가 손댈 수 없는 바깥 시스템이 정한 모양이고, 뒤쪽은 우리가 정한 개념과 정의를 따르는 모양이다. 문서는 층 셋을 든다.

| 층 | 하는 일 | 하지 않는 일 | 저장 방식(문서의 권고) |
|---|---|---|---|
| 정제(staging) | 이름 바꾸기, 타입 변환, 단위 환산 같은 기본 계산, 값을 묶어 범주로 나누기 | 조인, 집계 | 뷰 |
| 중간(intermediate) | 여러 조각을 조인, grain 바꾸기(펼치거나 접기), 복잡한 로직을 떼어 내기 | 최종 사용자에게 내보이기 | ephemeral 또는 따로 둔 스키마의 뷰 |
| 마트(marts) | 개체(주문·고객 등) 하나를 그 grain 그대로 넓게 담기 | 같은 개념을 팀마다 다르게 만들기 | 테이블 또는 증분 모델 |

- *정제 층(staging)*: 원본 테이블 하나에 모델 하나를 두어(1:1) 이후의 변환이 쓸 깨끗한 조각으로 만드는 층. 02번의 "원본 적재 층(raw·staging)"에서 staging은 원본을 받아 두는 자리를 뜻했다. dbt의 staging은 그 원본 바로 위의 첫 변환 층이다. 이름이 같아도 가리키는 층이 다르다.
- 정제 층에서 집계와 조인을 하지 않는 까닭을 문서는 따로 적는다. 집계: 이 층은 프로젝트 전체가 쓸 조각을 만드는 자리라서, 여기서 묶어 grain을 바꾸면 나중에 필요할 원본 상세에 접근할 수 없게 된다. 조인: 같은 계산이 겹치고, 헷갈리는 관계가 하류까지 번진다. 예외도 둔다. 삭제 기록이 따로 있는 테이블을 붙일 때처럼 조인이 꼭 필요하면, 원본을 읽는 `base` 모델을 먼저 만들고 정제 모델에서 잇는다. grain의 뜻은 [03번 §2](../03-dimensional-modeling/2-summary.md)에 있다.
- 문서가 정제 층의 기준으로 드는 것은 DRY(Don't Repeat Yourself, 같은 것을 두 번 적지 않기)다. 하류의 어느 모델이든 똑같이 원하는 변환이면 가장 앞쪽에서 한 번만 한다. 저장을 뷰로 하는 까닭으로는 둘을 든다. 하류 모델이 가장 최신의 데이터를 읽게 되고, 최종 사용자가 조회하지 않을 모델에 저장 공간을 쓰지 않는다.
- *ephemeral*: 테이블도 뷰도 만들지 않고, 그 모델을 `ref`한 모델의 SQL 안에 끼워 넣는 dbt의 저장 방식. 웨어하우스에 남지 않아 결과를 따로 조회할 수 없다.
- 중간 층은 규모가 작으면 없어도 된다. 문서의 예제 프로젝트(Jaffle Shop)도 정제 → 마트 두 층으로만 되어 있다. 문서는 마트 하나가 개념을 넷이나 다섯 넘게 엮으면 중간 모델로 나누는 것을 고려하라고 적는다(딱 정해진 규칙은 아니라고 덧붙인다).

층 이름은 도구마다 다르다. Databricks 문서의 메달리온 아키텍처는 같은 흐름을 bronze(raw) · silver(validated) · gold(enriched)로 부른다. 문서는 이 이름들이 각 층에 든 데이터의 **품질**을 가리킨다고 적고, 따르기를 권하지만 "recommended best practice but not a requirement"라고 밝힌다.

| | bronze | silver | gold |
|---|---|---|---|
| 하는 일 | 원본을 받아 둔다. 정리·검증은 최소 | 정리·검증·중복 제거·타입 변환·조인 | 차원 모델링과 집계 |
| 문서의 조건 | 원본 형식 그대로, 쌓이기만 한다. 다시 처리하고 감사할 수 있게 이력을 남긴다 | 레코드마다 검증된, **집계하지 않은** 표현이 적어도 하나 있어야 한다 | 업무 사용자용. 문서의 예에서는 다른 층보다 데이터셋이 적다 |

- 두 이름 체계는 칸이 정확히 겹치지 않는다. silver는 조인을 포함하므로 dbt의 정제 층보다 넓다. 02번이 적은 대로 이름보다 "원본을 그대로 남기는 층이 있나"가 먼저다.

### 2. 모듈로 나눈다 — 모델과 `ref`

```text
  models/staging/stg_orders.sql        models/marts/orders.sql
  ┌──────────────────────────────┐     ┌────────────────────────────────────────┐
  │ select … from                │     │ select … from {{ ref('stg_orders') }}  │
  │   {{ source('shop_raw',      │ ←── │                                        │
  │             'raw_orders') }} │     └────────────────────────────────────────┘
  └──────────────────────────────┘       ref 하나 = 의존 화살표 하나
                                          컴파일하면 → "shop"."main"."stg_orders"
```

- *모델(model)*: `select` 문 하나가 든 `.sql` 파일 하나. dbt가 실행할 때 이 문장을 `create view as`나 `create table as`로 감싸 웨어하우스에 만든다(문서 "SQL models"). 모델의 이름은 파일 이름에서 온다.
- `ref('이름')`은 다른 모델을 가리키는 함수다. 문서 "About ref function"은 이 함수가 하는 일을 둘로 적는다. 하나는 배포 스키마를 설정으로 바꿀 수 있게 실제 테이블 이름을 끼워 넣는 것이고, 다른 하나는 모델 사이의 참조로 **의존 그래프를 자동으로 만드는 것**이다. dbt는 이 그래프의 순서대로 모델을 만든다.
- `source('원천', '테이블')`은 dbt가 만들지 않은 원본 테이블을 가리킨다. 문서 "Sources"는 원본을 이렇게 선언해 두면 계보가 이어지고, 원본에 대한 가정을 테스트할 수 있고, 원본의 신선도를 계산할 수 있다고 적는다. 문서의 권고는 `source`를 정제 층에서만 쓰는 것이다.
- 테이블 이름을 글자로 박은 SQL에는 의존 정보가 없다. 순서는 사람이 따로 적어야 하고, 어느 대시보드가 원본을 직접 읽는지는 SQL을 전부 뒤져야 안다. `ref`로 쓰면 그래프가 코드에서 나온다. 이 그래프를 하루 중 언제 돌릴지는 [18번](../18-workflow-orchestration-and-dag-scheduling/2-summary.md)의 스케줄러가 정한다.

#### 실험 1: 같은 원본, 세 대시보드의 매출

주문 12건(11월 6건 · 12월 6건)을 원본 테이블에 싣고, "월 매출"을 세 가지 SQL로 구했다. A와 B는 원본을 직접 읽고 C는 마트를 읽는다. 정제 모델 `stg_orders`는 컬럼 이름을 바꾸고, `lower(status)`로 상태 값을 `completed` · `cancelled` · `refunded` 셋으로 맞추고, `is_test`를 참·거짓으로 바꾼다. 마트 `orders`는 그것을 `ref`로 읽어 `is_revenue`(완료된 주문이고 테스트 주문이 아니다) 컬럼을 더한다.

(실험, dbt Core 1.12.8 · dbt-duckdb 1.12.0 · DuckDB 2.0.1 · Python 3.12.3, 2027-01-01)

```text
-- 대시보드 A (원본을 직접 읽음)
   select strftime(cast(ordered_at as date), '%Y-%m') as month, sum(amt) as revenue from main_raw.raw_orders where status = 'done' group by 1 order by 1
      ('2026-11', 139000)
      ('2026-12', 91000)
-- 대시보드 B (원본을 직접 읽음)
   select strftime(cast(ordered_at as date), '%Y-%m') as month, sum(amt) as revenue from main_raw.raw_orders where lower(status) <> 'cancel' group by 1 order by 1
      ('2026-11', 199000)
      ('2026-12', 134000)
-- 대시보드 C (마트를 읽음)
   select strftime(ordered_at, '%Y-%m') as month, sum(amount) as revenue from main.orders where is_revenue group by 1 order by 1
      ('2026-11', 60000)
      ('2026-12', 125000)
```

- 같은 12행에서 11월 매출이 139,000 · 199,000 · 60,000이다. 세 질의 모두 오류가 없다.
- 원본의 `status`와 `is_test`로 묶어 세어 보니(같은 스크립트의 넷째 질의), 두 달을 합쳐 A는 대문자가 섞인 `DONE` · `Done`(55,000)을 놓치고 테스트 주문(100,000)을 넣었다. B는 환불(48,000)과 테스트 주문을 넣었다.
- 마트에서는 `lower(status)`로 값을 맞추는 일이 정제 층에 한 번, "무엇이 매출인가"가 마트의 `is_revenue` 컬럼에 한 번 적혀 있다. A와 B가 마트를 읽었다면 셋은 같은 숫자를 냈다.

### 3. 변환을 테스트한다 — 단위 테스트와 데이터 테스트

```text
  dbt build 가 모델 하나에 대해 하는 일(문서 "Unit tests" · 아래 실험 2의 순서)

  ① 단위 테스트     손으로 적은 입력 몇 행 → 모델의 SQL → 기대한 출력과 비교      (실제 데이터를 읽지 않는다)
        │ 실패하면 ②③을 건너뛴다
  ② 모델 만들기     실제 데이터로 테이블·뷰를 만든다
        │
  ③ 데이터 테스트   만들어진 테이블에서 규칙을 어긴 행을 고른다(0행이면 통과)
```

두 테스트는 보는 것이 다르다.

| | 단위 테스트(unit test) | 데이터 테스트(data test) |
|---|---|---|
| 무엇을 검사하나 | 변환 **로직** — 이 입력이면 이 출력이 나오는가 | 만들어진 **데이터** — 유일한가, NULL이 없는가, 허용된 값인가 |
| 입력 | YAML에 적은 고정된 몇 행 | 실제 테이블 전체 |
| 언제 도나 | 모델을 만들기 전 | 모델을 만든 뒤 |
| 잡는 것 | 규칙을 틀리게 쓴 SQL, 아직 데이터에 없는 경계값 | 원본이 바뀌어 깨진 가정, 중복 적재 |
| 못 잡는 것 | 실제 데이터의 이상 | 값의 꼴은 맞지만 계산 규칙이 틀린 것 |

- 데이터 테스트의 정의와 내장 검사 넷, 차단과 경고의 설정은 [10번 §2·§3](../10-data-quality-and-data-observability/2-summary.md)에 있다. 여기서는 단위 테스트와의 차이만 본다.
- dbt 문서 "Unit tests"가 단위 테스트를 붙이라고 드는 자리: 정규식 · 날짜 계산 · 윈도 함수 · 갈래가 많은 `case when` 같은 복잡한 로직, 전에 버그가 보고된 로직, 실제 데이터에 아직 없는 경계값, 큰 리팩토링의 앞.
- 문서는 단위 테스트를 개발과 CI에서만 돌리라고 권한다. 입력이 고정돼 있으니 운영에서 계산 자원을 더 쓸 필요가 없다는 것이다.
- 제약(문서 "Prerequisites"): SQL 모델에만 쓸 수 있다. 테스트할 모델의 바로 위 모델들이 웨어하우스에 이미 있어야 한다(빈 채로 만들어 두는 `--empty` 옵션이 있다). `dict`나 `csv` 형식으로 입력을 적으면 그 테스트에 필요한 컬럼만 적어도 된다.

#### 실험 2: 규칙을 틀리게 고쳤을 때

마트 `orders`의 매출 규칙을 `order_status = 'completed' and not is_test`에서 `order_status <> 'cancelled'`로 잘못 고쳤다. 단위 테스트는 입력 4행(완료 · 환불 · 취소 · 완료인 테스트 주문)과 기대 출력을 적어 둔 것 하나다. 데이터 테스트는 `order_id`의 `unique` · `not_null`, `order_status`의 `not_null` · `accepted_values` 넷이다.

(실험, dbt Core 1.12.8 · dbt-duckdb 1.12.0 · DuckDB 2.0.1, 2027-01-01 — `dbt build --select orders`. 시각 칸, 요약 줄 일부, `3 of 6`~`5 of 6`의 SKIP 줄(데이터 테스트)은 줄였다)

```text
1 of 6 START unit_test orders::revenue_rule .................................... [RUN]
1 of 6 FAIL 1 orders::revenue_rule ............................................. [FAIL 1 in 0.16s]
2 of 6 SKIP relation main.orders ............................................... [SKIP]
6 of 6 SKIP test unique_orders_order_id ........................................ [SKIP]

actual differs from expected:

@@,order_id,is_revenue
  ,1       ,True
→ ,2       ,False→True
  ,3       ,False
→ ,4       ,False→True

Done. PASS=0 WARN=0 ERROR=1 SKIP=5 NO-OP=0 REUSED=0 TOTAL=6
```

- 단위 테스트가 모델보다 먼저 돌았고, 실패하자 모델 만들기와 데이터 테스트가 전부 건너뛰어졌다. 이 실행 뒤에 마트의 매출 합을 다시 조회하니 185,000으로 고치기 전과 같았다. 틀린 규칙이 테이블에 들어가지 않았다.
- 출력의 화살표가 어느 행에서 기대와 달랐는지 보여 준다. 환불(2번)과 테스트 주문(4번)이 매출로 잡혔다.

같은 틀린 규칙을 단위 테스트만 빼고 돌렸다.

(실험, 같은 환경 — `dbt build --select orders --exclude-resource-type unit_test`. 데이터 테스트의 START 줄, `3 of 5`·`4 of 5`의 PASS 줄, 시각 칸은 줄였다. 마지막 줄은 이어서 돌린 조회의 출력)

```text
1 of 5 START sql table model main.orders ....................................... [RUN]
1 of 5 OK created sql table model main.orders .................................. [OK 12 in 0.18s]
2 of 5 PASS accepted_values_orders_order_status__completed__cancelled__refunded  [PASS in 0.04s]
5 of 5 PASS unique_orders_order_id ............................................. [PASS in 0.02s]
Done. PASS=5 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=5
틀린 규칙으로 만들어진 마트의 매출: [(333000,)]
```

- 데이터 테스트 넷이 전부 통과했고 마트의 매출은 185,000에서 333,000이 됐다. 키는 유일하고 상태 값도 허용된 셋 안에 있다. 틀린 것은 값의 꼴이 아니라 계산 규칙이어서 데이터 테스트가 볼 수 없다.
- 거꾸로, 원본에 같은 주문이 두 번 실린 날은 단위 테스트가 잡지 못한다. 단위 테스트는 실제 데이터를 읽지 않는다. 그쪽은 `unique`가 잡는다. 원본에 50,000원짜리 주문 한 행을 한 번 더 넣고 `dbt build`를 돌리니 단위 테스트는 `PASS`, `unique`는 `FAIL 1`이었다. 다만 그때 마트는 이미 만들어져 매출이 235,000이었다. 새 상태 값 `hold`를 한 행 넣었을 때는 정제 모델의 `case`에 없는 값이라 NULL이 되어, `accepted_values`는 통과하고 `not_null`이 실패했다. 둘은 서로를 대신하지 않는다.

### 4. 지표의 정의를 한 곳에 둔다 — 시맨틱 레이어

마트까지 맞춰도 남는 것이 있다. 마트는 행을 담고, 지표는 그 행을 **접는 규칙**이다. "평균 주문 금액 = 매출 ÷ 주문 수"라는 식은 마트의 어느 컬럼에도 없다. 이 식을 두는 자리는 셋이다.

```text
  (가) BI 도구마다               (나) 롤업 테이블                 (다) 시맨틱 레이어
  대시보드 A: sum(x)/count(*)    orders_monthly                  지표 정의(YAML) 한 곳
  대시보드 B: avg(x)             (월, 매출, 주문 수, 평균 금액)      avg_order_value = revenue / order_count
  노트북 C:   …                  orders_by_region …                      │ 질의가 올 때
                                 자르는 축마다 테이블 하나               ▼
  식이 도구 수만큼 있다           식은 한 곳, 축이 늘면 테이블이 는다    축에 맞는 SQL을 그때 만든다
```

- dbt 문서는 시맨틱 레이어의 뜻을 지표 정의를 BI 층에서 모델링 층으로 옮기는 것("Moving metric definitions out of the BI layer and into the modeling layer")이라고 적는다. 정의가 바뀌면 그 지표를 부르는 곳이 모두 함께 바뀐다.
- 문서 FAQ는 (나)를 쓸 수는 있지만 "static"하다고 적는다. 지표는 차원과 시간 단위로 잘라 보아야 쓸모가 있는데, 지표를 담은 테이블을 만들면 자르는 축마다 그 테이블에서 파생한 테이블이 또 필요해진다.
- dbt의 마트 문서도 같은 선을 긋는다. 마트는 개체의 grain을 지키는 곳이고, `user_orders_per_day`처럼 날짜로 묶기 시작하면 "moving past marts into _metrics_"라고 적는다.
- 문서 FAQ: 시맨틱 모델을 정의해도 기본으로는 아무것도 머티리얼라이즈되지 않고 데이터의 사본도 저장하지 않는다(결과를 웨어하우스에 남기는 캐시와 내보내기는 따로 있다). 요청이 오면 밑의 테이블에서 계산한다. 시맨틱 레이어는 마트 층 위에 세우라고 권한다. 이때 마트의 모양은 1절의 표와 달라진다. 마트 문서는 시맨틱 레이어를 쓰면 마트를 넓게 펼치지 말고 되도록 정규화해 두라고 적는다. 조인을 MetricFlow에 맡기기 위해서다.

MetricFlow는 dbt의 시맨틱 레이어에서 SQL을 만드는 부분이다. 선언은 세 가지로 이루어진다(문서 "Semantic models" · "About MetricFlow").

| 선언 | 뜻 | 이 글의 예 |
|---|---|---|
| 엔티티(entity) | 시맨틱 모델 사이의 조인 키. `primary` · `unique` · `foreign` 같은 유형을 적는다 | `orders`의 `order`(primary) · `customer`(foreign) |
| 차원(dimension) | 지표를 묶거나 자르는 축. 시간 차원과 범주 차원 | `ordered_at`(시간) · `region`(범주) |
| 지표(metric) | 컬럼 식 하나에 집계를 건 단순 지표, 그리고 지표끼리 조합한 비율 · 파생 · 누적 · 전환 지표 | `revenue` · `order_count` · `avg_order_value` |

- *시맨틱 모델(semantic model)*: dbt 모델 하나에 붙이는 위 선언의 묶음. 1.12의 YAML에서는 모델의 `semantic_model` 키 아래에 적고, 모델 하나에 시맨틱 모델 하나다.
- 1.11까지는 집계를 `measures`로 적고 지표가 그것을 가리켰다. 문서 "Migrate to the latest YAML spec"은 새 명세에서 `measures`가 단순 지표(`type: simple`)로 바뀌었다고 적는다. 새 명세를 받는 곳은 dbt v1.12 · v2 · 플랫폼의 최신 트랙이다.
- MetricFlow는 엔티티의 유형을 보고 조인을 만든다. 문서 "Joins"의 표에서 `foreign → primary`는 왼쪽 조인으로 허용되고, `primary → foreign`은 행이 불어나는 fan-out이라 허용되지 않는다. [03번 §4](../03-dimensional-modeling/2-summary.md)가 사람이 지키는 규칙으로 적은 것(팩트끼리 직접 조인하지 않는다)을 도구가 강제하는 셈이다.

#### 실험 3: 지표 정의에서 SQL 만들기

실험 1의 마트 위에 단순 지표 `revenue`(`is_revenue`인 행의 금액 합) · `order_count`(`is_revenue`인 행의 수)와 비율 지표 `avg_order_value`(분자 `revenue`, 분모 `order_count`)를 선언했다. 지표는 한 번만 적고 자르는 축을 바꿔 가며 물었다.

(실험, dbt Core 1.12.8 · dbt-metricflow 0.16.0 · metricflow 0.214.0 · DuckDB 2.0.1, 2027-01-01 — 진행 표시 줄은 줄였다)

```text
$ mf query --metrics revenue,order_count,avg_order_value --group-by metric_time__month --order metric_time__month
metric_time__month      revenue    order_count    avg_order_value
--------------------  ---------  -------------  -----------------
2026-11-01T00:00:00       60000              3              20000
2026-12-01T00:00:00      125000              4              31250

$ mf query --metrics revenue,order_count,avg_order_value
  revenue    order_count    avg_order_value
---------  -------------  -----------------
   185000              7            26428.6

$ mf query --metrics revenue,order_count,avg_order_value --group-by customer__region --order customer__region
customer__region      revenue    order_count    avg_order_value
------------------  ---------  -------------  -----------------
busan                   80000              2              40000
seoul                  105000              5              21000
```

- 전체 기간의 평균 주문 금액은 185,000 ÷ 7 = 26,428.6이다. 두 달 값의 평균 (20,000 + 31,250) ÷ 2 = 25,625가 아니다. 비율 지표는 묻는 grain마다 분자와 분모를 다시 합친 뒤 나눠야 한다([03번 §3](../03-dimensional-modeling/2-summary.md)의 비가산 지표).
- 지역(`region`)은 `orders` 마트에 없는 컬럼이다. `customers` 마트에 있고, 두 시맨틱 모델이 `customer` 엔티티로 이어져 있어서 자를 수 있었다.

`--explain`으로 셋째 질의에서 지표 하나만 물었을 때 만들어진 SQL을 봤다.

```sql
SELECT
  customer__region
  , CAST(revenue AS DOUBLE) / CAST(NULLIF(order_count, 0) AS DOUBLE) AS avg_order_value
FROM (
  SELECT
    customers_src_10000.region AS customer__region
    , SUM(subq_1.__revenue) AS revenue
    , SUM(subq_1.__order_count) AS order_count
  FROM (
    SELECT
      customer_id AS customer
      , case when is_revenue then amount else 0 end AS __revenue
      , case when is_revenue then 1 else 0 end AS __order_count
    FROM "shop"."main"."orders" orders_src_10000
  ) subq_1
  LEFT OUTER JOIN
    "shop"."main"."customers" customers_src_10000
  ON
    subq_1.customer = customers_src_10000.customer_id
  GROUP BY
    customers_src_10000.region
) subq_9
```

- 분자와 분모를 요청한 축(지역)으로 각각 합친 다음 바깥에서 나눈다. 분모가 0이면 `NULLIF`로 NULL이 된다. 조인은 `orders`(foreign) → `customers`(primary) 방향의 왼쪽 조인이다. 사람이 대시보드마다 손으로 써야 했던 모양이다.

반대 방향은 거절됐다. `customers` 쪽에 선언한 지표 `customer_count`를 주문 상태로 잘라 달라고 했다.

```text
$ mf query --metrics customer_count --group-by order__order_status
ERROR: Got error(s) during query resolution.
Error #1:
  Message:
    The given input does not match any of the available group-by-items for
    SimpleMetric('customer_count'). Common issues are:
      * No valid join paths exist from the measure to the group-by-item.
        (fan-out join support is pending).
```

- 고객 한 명에 주문이 여럿이라 이 조인은 고객 행을 불린다. 틀린 숫자를 돌려주는 대신 질의가 실패했다(출력에서 다른 원인 둘과 제안 목록 등은 줄였다).

시맨틱 레이어에도 값이 든다. 질의가 올 때마다 조인과 집계를 하므로 계산은 조회 시점으로 옮겨 간다. 그리고 선언은 그 도구의 형식에 갇힌다. dbt 문서 FAQ는 dbt Semantic Layer가 dbt의 독점 제품이고 일부 구성 요소만 오픈 소스라고 적는다. 지표를 정의하고 명령줄로 로컬에서 질의하는 것은 플랫폼 없이도 되지만, API와 BI 도구 연동은 플랫폼이 있어야 한다. MetricFlow 자체는 0.209.0부터 Apache 2.0 라이선스다(저장소 README의 "License History"). 도구 사이에 정의를 옮기는 공통 형식으로는 Apache Ossie(인큐베이팅 — 이전 이름 Open Semantic Interchange)가 있다. 저장소의 핵심 명세는 2026-12-31 기준 "DRAFT version"(0.3.0.dev0)이다. dbt 1.12는 Ossie 문서 0.1.0과 0.1.1을 읽는다(문서 "Apache Ossie semantic layer documents").

## 쓰이는 자료구조·알고리즘

- **DAG와 위상 정렬** — `ref`가 만든 의존 그래프를 상류부터 차례로 만든다. 실험 2에서 단위 테스트 → 모델 → 데이터 테스트의 순서, 실패한 노드의 하류를 건너뛰는 것이 이 그래프 위에서 정해진다. [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md) · 스케줄러 쪽은 [18번](../18-workflow-orchestration-and-dag-scheduling/2-summary.md)
- **뷰와 머티리얼라이즈** — 정제 층은 뷰(저장하지 않고 읽을 때 계산), 마트는 테이블(미리 계산해 저장)이다. 파생 데이터를 언제 계산해 둘지의 문제다. [01-system-of-record-and-derived-data](../01-system-of-record-and-derived-data/2-summary.md)
- **그래프의 경로 찾기** — MetricFlow는 시맨틱 모델을 점, 엔티티로 이어진 조인 경로를 선으로 하는 그래프에서 지표와 차원을 잇는 길을 찾는다(문서 "Joins"). 길이 없거나 fan-out이면 질의를 거절한다. 그래프의 정의는 [data-structure/08](../../data-structure/08-graph/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 층을 나누는 순서

쉬운 예: 급식실에 새 반찬을 넣을 때는 완성된 모습부터 정하고, 필요한 재료를 적고, 손질 담당에게 없는 재료만 새로 부탁한다. dbt 문서도 같은 순서를 적는다. 개발은 DAG의 순서대로 가지 않는다.

1. 결과물의 모양을 먼저 합의한다(문서는 스프레드시트로 목업을 만들라고 적는다).
2. 그 결과를 내는 SQL을 쓰고 어느 테이블이 필요한지 찾는다.
3. 필요한 원본마다 정제 모델이 있는지 본다. 없으면 만든다(원본 테이블 하나에 하나).
4. 마트를 만든다. 로직이 읽기 어려울 만큼 커지면 조각을 떼어 중간 모델로 올려 보낸다.
5. 지표는 마트에 컬럼으로 넣지 않고 지표 정의에 적는다.

점검할 것:

- [ ] 원본 테이블을 직접 읽는 곳이 정제 층뿐인가? 대시보드·노트북이 원본을 읽지 않나?
- [ ] 정제 층에 조인이나 집계가 없나(`base` 모델을 잇는 예외는 빼고)?
- [ ] 같은 개념의 마트가 팀 이름을 달고 둘 있지 않나(`finance_orders` · `marketing_orders`)?
- [ ] 계산 규칙이 든 모델에 단위 테스트가, 키와 값의 가정에 데이터 테스트가 있나?
- [ ] 비율 지표를 미리 나눈 컬럼으로 저장해 두지 않았나?

### 2. 테스트와 지표 정의의 모양 (dbt 1.12의 YAML — 실험에 쓴 파일에서 줄인 것)

```yaml
models:
  - name: orders
    semantic_model:
      enabled: true
    agg_time_dimension: ordered_at            # 지표를 시간으로 자를 때 쓰는 기본 컬럼
    columns:
      - name: order_id
        data_tests: [unique, not_null]
        entity:
          type: primary
          name: order
      - name: customer_id
        entity:
          type: foreign                       # customers 의 primary 와 이어진다
          name: customer
    metrics:
      - name: revenue
        type: simple
        agg: sum
        expr: case when is_revenue then amount else 0 end
      - name: order_count
        type: simple
        agg: sum
        expr: case when is_revenue then 1 else 0 end

metrics:
  - name: avg_order_value                     # 나눈 값을 저장하지 않는다. 분자·분모만 가리킨다
    type: ratio
    numerator: revenue
    denominator: order_count

unit_tests:
  - name: revenue_rule
    model: orders
    given:
      - input: ref('stg_orders')
        rows:
          - {order_id: 1, order_status: completed, is_test: false}
          - {order_id: 2, order_status: refunded,  is_test: false}
          - {order_id: 3, order_status: cancelled, is_test: false}
          - {order_id: 4, order_status: completed, is_test: true}
    expect:
      rows:
        - {order_id: 1, is_revenue: true}
        - {order_id: 2, is_revenue: false}
        - {order_id: 3, is_revenue: false}
        - {order_id: 4, is_revenue: false}
```

- 실험의 파일에는 시간 차원 `ordered_at`과 범주 차원 `order_status`의 선언, `order_status`의 데이터 테스트, `customers` 모델, MetricFlow가 요구하는 날짜 테이블(time spine) 모델의 선언이 더 있다. 위에서는 줄였다.
- 단위 테스트의 입력에는 규칙이 보는 컬럼(`order_status` · `is_test`)만 적었다. 나머지 컬럼은 적지 않아도 됐다.

### 3. 확인하는 명령

```sh
# 모델 하나가 기대는 상류를 본다(ref · source 에서 나온 그래프)
dbt ls --select "+orders" --resource-type model --resource-type source
# 단위 테스트만 돌린다(개발 · CI)
dbt test --select "test_type:unit"
# 상류부터 차례로: 단위 테스트 → 모델 → 데이터 테스트
dbt build
# 지표가 어떤 SQL이 되는지 본다(실행하지 않는다)
mf query --metrics avg_order_value --group-by customer__region --explain
```

- 네 명령 모두 실험 환경에서 돌려 본 것이다. 지표 정의가 웨어하우스의 컬럼과 맞는지는 `mf validate-configs`가 검사한다(이것도 돌려 오류 0을 봤다). `dbt ls --select "+orders"`는 `orders` · `stg_orders` · `source:shop.shop_raw.raw_orders` 셋을 냈다.
- 두 대시보드의 숫자가 다를 때는 먼저 각자가 어느 테이블을 읽는지 본다. 원본을 직접 읽는 쪽이 있으면 규칙이 두 곳에 있는 것이다. 그다음 갈래는 [16번 §5](../16-de-symptom-index/2-summary.md)의 표를 따른다.

## 장애 시나리오와 대처

### 1. 대시보드가 원본을 직접 읽는다 → 같은 이름의 지표가 다르다

- **현상**: 같은 회의에 나온 "11월 매출"이 화면마다 다르다.
- **보이는 형태**: 어느 질의도 실패하지 않는다. 실험 1: 같은 12행에서 139,000 · 199,000 · 60,000.
- **원인**: 값을 맞추는 규칙(대소문자)과 업무 규칙(환불 · 테스트 주문)이 질의마다 따로 적혀 있다. 원본의 값이 바뀌면 일부 질의만 조용히 틀어진다.
- **대처**: 원본을 읽는 곳을 정제 층 하나로 줄이고, 업무 규칙은 마트의 컬럼이나 지표 정의에 한 번만 적는다. BI 계정에서 원본 스키마의 읽기 권한을 뺀다.

### 2. 미리 나눠 둔 비율을 다시 평균 낸다 → 화면마다 다른 평균

- **현상**: 월별 화면의 평균 주문 금액과 분기 화면의 평균 주문 금액이 맞지 않는다.
- **보이는 형태**: 롤업 테이블의 비율 컬럼에 `avg()`가 걸려 있다. 실험 3의 데이터에서 두 달 값을 평균하면 25,625, 분자와 분모를 다시 합쳐 나누면 26,428.6이다.
- **원인**: 비율은 가산되지 않는다. 롤업 테이블은 한 grain의 답만 담고 있는데, 다른 grain의 질문에 그 답을 다시 접어 썼다.
- **대처**: 롤업에는 분자와 분모를 따로 저장하고 나눗셈은 조회할 때 한다. 자르는 축이 많으면 비율 지표를 시맨틱 레이어에 선언해 grain마다 다시 계산하게 한다.

### 3. 테스트는 전부 초록인데 매출이 부풀었다

- **현상**: 변환 SQL을 고친 다음 날부터 매출이 크게 늘었다. 파이프라인과 테스트는 전부 통과했다.
- **보이는 형태**: 실험 2: 데이터 테스트 넷이 모두 `PASS`이고 마트의 매출은 185,000에서 333,000이 됐다.
- **원인**: 데이터 테스트는 키의 유일성과 값의 꼴을 본다. 어느 행을 매출로 셀지를 정하는 계산 규칙은 보지 않는다.
- **대처**: 계산 규칙이 든 모델에 단위 테스트를 두고 CI에서 돌린다. 버그가 난 입력은 단위 테스트의 행으로 더한다. 운영에서는 지표의 전일 대비 변화에 경보를 둔다([10번](../10-data-quality-and-data-observability/2-summary.md)).

### 4. 같은 개념의 마트가 팀마다 생긴다

- **현상**: `finance_orders`와 `marketing_orders`가 따로 있고 주문 수가 서로 다르다.
- **보이는 형태**: 두 마트가 같은 정제 모델에서 갈라져 나와 각자 필터를 건다. 어느 쪽이 "주문"인지 답할 사람이 없다.
- **원인**: 팀의 요구를 같은 개념의 다른 판으로 풀었다. dbt 문서는 이것을 안티패턴으로 꼽는다.
- **대처**: 정말 다른 개념이면 다른 이름을 준다(문서의 예: `finance_revenue` · `marketing_revenue`가 아니라 `tax_revenue` · `revenue`). 같은 개념이면 마트는 하나로 두고 차이는 필터나 지표 정의로 옮긴다. 낱말의 뜻을 누가 정하나는 [15번](../15-data-mesh-and-data-products/2-summary.md)의 문제다.

## 핵심 문장

- 변환을 층으로 나누는 목적은 규칙 하나를 한 곳에만 적는 것이다. 원본을 읽는 곳은 정제 층 하나, 업무 규칙은 마트나 지표 정의 하나다.
- 정제 층은 원본과 같은 grain을 지킨다. 조인과 집계는 그 뒤의 층에서 한다.
- `ref`로 쓴 SQL에서는 의존 그래프가 코드에서 나온다. 만드는 순서와 테스트 순서, 실패했을 때 건너뛸 하류가 그 그래프로 정해진다.
- 단위 테스트는 로직을 모델을 만들기 전에, 데이터 테스트는 데이터를 만든 뒤에 본다. 한쪽이 초록이어도 다른 쪽이 보는 결함은 남는다.
- 지표는 행을 접는 규칙이라 테이블에 저장하면 한 grain의 답만 남는다. 시맨틱 레이어는 식을 한 곳에 두고 질의마다 그 grain의 SQL을 만든다. 대가는 조회 시점의 계산과 도구에 대한 의존이다.

## 관련 주제·근거

- 선행
  - [02-oltp-olap-and-warehouse](../02-oltp-olap-and-warehouse/2-summary.md) — 분석 저장소의 층, ETL과 ELT
  - [03-dimensional-modeling](../03-dimensional-modeling/2-summary.md) — grain, 가산·비가산 지표, 팩트끼리의 조인 · [04-slowly-changing-dimensions](../04-slowly-changing-dimensions/2-summary.md) — 마트에 놓이는 차원의 이력
  - [data-analysis/16-metrics-design](../../data-analysis/16-metrics-design/2-summary.md) — 지표를 무엇으로 정의하나, 비율 지표의 두 평균
- 후속·연결
  - [10-data-quality-and-data-observability](../10-data-quality-and-data-observability/2-summary.md) — 데이터 테스트의 정의와 차단·경고 · [09-data-contracts-and-schema-registry](../09-data-contracts-and-schema-registry/2-summary.md) — 층 사이에서 지킬 스키마와 의미의 약속
  - [11-data-lineage](../11-data-lineage/2-summary.md) — `ref`와 `source`가 만든 그래프가 계보의 재료다 · [18-workflow-orchestration-and-dag-scheduling](../18-workflow-orchestration-and-dag-scheduling/2-summary.md) — 이 변환들을 언제, 어느 구간에 대해 돌리나
  - [16-de-symptom-index](../16-de-symptom-index/2-summary.md) — 증상 5 "대시보드마다 숫자가 다르다" · [15-data-mesh-and-data-products](../15-data-mesh-and-data-products/2-summary.md) · [13-data-vault](../13-data-vault/2-summary.md)
  - [testing/02-good-unit-tests](../../testing/02-good-unit-tests/2-summary.md) · [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md)
- 문서(dbt 문서 저장소 `dbt-labs/docs.getdbt.com`의 `current` 브랜치에서 원문을 받아 읽었다, 2027-01-01. 공개 자리는 <https://docs.getdbt.com/>)
  - "How we structure our dbt projects" 1~4쪽(`best-practices/how-we-structure/`) — source-conformed → business-conformed, 층마다 하는 일과 하지 않는 일, 저장 방식, 개발의 순서, 팀별 마트 안티패턴, 마트와 지표의 경계
  - "SQL models" · "About ref function" · "Sources" — 모델의 정의, `ref`가 하는 두 가지, 원본 선언의 쓸모
  - "Unit tests"와 그 Prerequisites 조각 — 언제 붙이나, 언제 돌리나, `dbt build`의 순서, 제약
  - "About the dbt Semantic Layer" · "Semantic Layer FAQs" — 지표 정의를 모델링 층으로, 머티리얼라이즈하지 않음, 마트 위에 세움, 독점과 오픈 소스의 경계
  - "About MetricFlow" · "Semantic models" · "Creating metrics" · "Ratio metrics" · "Joins" · "Migrate to the latest YAML spec" · "MetricFlow time spine" · "Apache Ossie semantic layer documents" — 엔티티·차원·지표, 새 YAML 명세와 받는 버전, 조인 유형 표와 fan-out
- 그 밖의 1차 출처
  - Databricks 문서 "What is the medallion lakehouse architecture?" <https://docs.databricks.com/aws/en/lakehouse/medallion>(쪽의 표시: Last updated on Dec 23, 2026) — bronze · silver · gold의 뜻과 층마다의 조건
  - MetricFlow 저장소 README "License History" <https://github.com/dbt-labs/metricflow> · Apache Ossie 저장소 <https://github.com/apache/ossie>의 README와 `core-spec/spec.md`(0.3.0.dev0, 초안 표시. 2026-12-31 커밋 기준)
  - PyPI의 패키지 정보 — dbt-core 1.12.8(2026-12-02) · dbt-duckdb 1.12.0(2026-12-14) · dbt-metricflow 0.16.0 · metricflow 0.214.0(2026-11-16) · duckdb 2.0.1(2026-11-20)
- 실험 목록(저장소 밖 임시 자리, 리눅스 x86_64, 2027-01-01. Python 3.12.3 가상 환경에 PyPI에서 설치, 웨어하우스는 파일 하나짜리 DuckDB)
  - 1 `exp1_dashboards.py` — dbt로 원본(seed 2개) · 정제 뷰 2개 · 마트 테이블 2개를 만든 뒤 DuckDB에 매출 질의. 2절 그림의 컴파일된 이름은 `dbt compile --select orders`의 출력
  - 2 `dbt build --select orders` — 마트의 규칙을 틀리게 고친 상태에서, 그리고 `--exclude-resource-type unit_test`를 붙여 한 번 더. 고치지 않은 규칙에서는 단위 테스트 1 · 모델 · 데이터 테스트 4가 모두 통과했다. 원본에 중복 행을 넣은 실행과 새 상태 값을 넣은 실행도 한 번씩 돌렸다
  - 3 `mf query`(월 · 전체 · 지역) · `--explain` · fan-out 방향의 질의 · `mf validate-configs`. 두 달 비율의 평균 25,625는 같은 마트에서 `exp3_rollup.py`로 계산
- 돌리지 않은 것: Snowflake · BigQuery 같은 실제 웨어하우스, dbt v2 엔진, dbt 플랫폼의 Semantic Layer API와 BI 연동, Ossie 문서로 정의한 시맨틱 모델, 증분 모델, 메달리온 아키텍처(Databricks). 이 부분은 문서의 인용이다.
