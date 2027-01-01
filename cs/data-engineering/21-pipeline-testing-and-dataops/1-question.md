# data-engineering/21-pipeline-testing-and-dataops — 질문

## 질문

1. (왜) 변환 SQL을 고친 PR이 아래처럼 지나갔다. 파이프라인의 결과를 바꾸는 것은 두 가지다. 그 둘은 무엇이고, 병합 전의 검사와 도는 중의 검사는 각각 무엇을 고정해 두고 무엇의 변화를 보는가? 아래에서 돈 검사들은 각각 어느 쪽인가? 한쪽만 있으면 무엇을 놓치는가?

   ```text
   PR 을 올렸다      단위 테스트(적어 둔 입력 3행) ........ PASS
   병합했다
   매일 새벽의 실행   모델을 만든다 → 데이터 테스트(unique · not_null) ... PASS
   사흘 뒤           상류가 그날치를 빈 파일로 보냈다. 그날의 실행도 오류 없이 끝났다
   ```

2. (예측) 아래 두 테이블에서 개발용 표본을 두 방법으로 뽑았다. 각 표본에서 `orders left join customers`를 하면 고객이 붙는 주문의 비율은 대략 얼마인가? 방법 B의 표본에는 한 건도 들어 있지 않은 주문이 있다. 어떤 주문이고 왜 그런가? 표본의 비율을 0.1%로 줄이면 `USD` 주문은 몇 건쯤 남는가? 이 결과로 보면 표본과 손으로 적은 입력 행은 각각 무엇을 맡아야 하는가?

   ```text
   customers    2,000행   (customer_id, region)
   orders     200,000행   (order_id, customer_id, status, amount, currency)
     - 주문 969건은 customers 에 없는 customer_id 를 갖는다
     - currency 가 USD 인 주문은 50건, 나머지는 KRW

   방법 A   orders 에서 5%, customers 에서 5%를 각자 고른다
   방법 B   customers 에서 5%를 고르고, orders 는 그 고객의 주문을 모두 가져온다
   ```

3. (경계) 단위 테스트가 없는 dbt 프로젝트에서 `--empty`를 붙여 빌드한 결과가 아래와 같다. `--empty`는 입력을 어떻게 바꿔 실행하는가? 이 프로젝트에 결함을 하나씩 넣고 같은 명령을 다시 돌리면, ㄱ과 ㄴ은 각각 잡히는가? 데이터 테스트 셋이 통과한 것은 무엇을 뜻하는가? 이 실행이 통과했을 때 말할 수 있는 것은 어디까지인가?

   ```text
   dbt build --empty --target dev
     OK created sql table model dev_alice.orders ............. [OK 0 in 0.08s]
     OK created sql table model dev_alice.daily_revenue ...... [OK 0 in 0.09s]
     PASS unique_orders_order_id
     PASS not_null_orders_order_id
     PASS accepted_values_orders_order_status__completed__cancelled__refunded

   결함 ㄱ   daily_revenue.sql 이 없는 컬럼 이름(regoin)을 읽는다
   결함 ㄴ   orders.sql 의 매출 규칙이 환불된 주문도 매출로 센다
   ```

4. (왜) 다른 팀의 리포트가 읽는 `daily_revenue` 모델에 아래 설정이 있다. 누군가 모델의 SQL에서 매출 식을 아래처럼 고치고 운영 대상으로 빌드했다. 빌드는 어떻게 되고, 그 뒤 운영 테이블은 어떤 상태인가? 이 설정의 `enforced`가 `false`였다면 어떻게 됐겠는가? 이 장치와 데이터 테스트는 검사하는 것과 검사하는 때가 어떻게 다른가? `varchar(256)`을 `varchar(257)`로 바꾼 것도 잡히는가? 설정에서 컬럼 하나를 지운 뒤 이전 상태와 견주게 하면 무엇이 나오나?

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

   ```sql
   -- 고치기 전: 정수 컬럼 amount 의 합
   sum(case when is_revenue then amount else 0 end) as revenue
   -- 고친 뒤
   sum(case when is_revenue then amount else 0 end) / 1.1 as revenue
   ```

5. (예측) 아래 프로젝트에서 PR이 `orders.sql`의 날짜 식 한 줄을 고쳤다. 명령 (가)와 (나)는 각각 어느 모델을 내는가? (다)는 어떻게 되고 까닭은 무엇인가? (라)에서 `orders`를 만드는 SQL의 `from`은 어느 스키마의 `stg_orders`를 가리키고, `ci_pr_42` 스키마에는 무엇이 생기는가? 이런 상태 비교가 "바뀌었다"고 잡지 못하는 변화를 둘 말하라.

   ```text
   stg_orders    (뷰) ─┐
                       ├─▶ orders (테이블) ─▶ daily_revenue (테이블)
   stg_customers (뷰) ─┘

   prod 스키마        네 모델이 모두 만들어져 있다. 그때의 manifest.json 이 prod-artifacts/ 에 있다
   ci_pr_42 스키마    비어 있다
   ```

   ```sh
   dbt ls    -s "state:modified"  --state prod-artifacts --target ci --resource-type model          # (가)
   dbt ls    -s "state:modified+" --state prod-artifacts --target ci --resource-type model          # (나)
   dbt build -s "state:modified+" --state prod-artifacts --target ci                                # (다)
   dbt build -s "state:modified+" --state prod-artifacts --target ci --defer                        # (라)
   ```

6. (장애 진단) CI가 아래 명령으로 `daily_revenue` 하나만 빌드했다. 이 PR은 `daily_revenue`도 `orders`도 고치지 않았다. 그런데 만들어진 테이블이 운영의 150행이 아니라 35행이다. 웨어하우스의 상태는 아래와 같다. 왜 이렇게 됐는가? `--defer`가 `ref`를 다른 환경으로 돌리는 조건 둘을 말하고, 고치는 방법을 둘 말하라.

   ```text
   prod.orders             200,000행 (30일치)
   prod.daily_revenue      150행 (30일 × 지역 5)
   ci_pr_42.orders         46,666행 (최근 7일치만 — 지난 실행이 남긴 테이블)

   dbt build -s daily_revenue --state prod-artifacts --target ci --defer
     OK created sql table model ci_pr_42.daily_revenue ....... [OK 35 in 0.25s]
   ```

7. (예측) 아래 PR은 테스트를 모두 통과했다. 병합하기 전에 운영의 `orders`와 CI의 `orders`를 `order_id`로 맞춰 견준다. 한쪽에만 있는 행은 몇 개인가? 값이 달라지는 열은 어느 것이고 전체의 몇 %쯤인가? `daily_revenue`는 행 수가 어떻게 되고, 양쪽에 다 있는 150행 가운데 매출이 달라지는 행은 얼마나 되는가? 전체 매출 합은 달라지는가? 이 견주기가 말해 주는 것은 테스트가 말해 주는 것과 어떻게 다른가?

   ```text
   orders           200,000행. ordered_at 은 UTC 이고 2026-11-01 00:00 부터 30일 동안 고르게 있다
   daily_revenue    orders 를 order_date 와 region(5종)으로 묶어 주문 수와 매출을 낸다. 운영에는 150행

   PR    cast(ordered_at as date)   →   cast(ordered_at + interval 9 hour as date)
   CI    단위 테스트 1개 PASS · 데이터 테스트 3개(unique · not_null · accepted_values) PASS
   ```

8. (장애 진단) 로직을 건드리지 않은 PR인데 차이 보고서가 아래처럼 나왔고, 같은 CI 실행에서 단위 테스트도 실패했다. `orders.sql`의 끝에는 아래 조각이 있다. 단위 테스트의 입력 3행은 `ordered_at`이 모두 2026-11-03이다. 보고서의 "빠진 행"은 진짜로 빠지는 행인가? 값이 다른 행이 0인 것은 무엇을 말해 주는가? 어떻게 견줘야 맞는가? 단위 테스트는 왜 실패했고, 그것을 막으려면 데이터를 줄이는 일을 어디에 두어야 하는가? 그렇게 옮기면 차이 보고서의 빠진 행도 없어지는가?

   ```text
   a = prod.orders   b = ci_pr_42.orders   key = order_id
   rows: a 200,000  b 46,666   removed(only in a) 153,334   added(only in b) 0   matched 46,666
   modified rows (any column): 0
   ```

   ```sql
   from {{ ref('stg_orders') }} as o
   left join {{ ref('stg_customers') }} as c on c.customer_id = o.customer_id
   {% if target.name == 'ci' %}
   where o.ordered_at >= timestamp '2026-11-24 00:00:00'
   {% endif %}
   ```

9. (비교) 상류가 11-30 하루치를 두 번 실어 보낸 날, 일별 매출 테이블을 두 방식으로 갱신한다. 검사는 두 방식이 같다("그날의 매출이 앞선 7일 중앙값의 0.5배에서 1.5배 사이인가"). 검사가 실패한 직후 대시보드가 읽는 서울의 11-30 매출은 A와 B에서 각각 얼마인가? B가 치르는 값 둘은 무엇인가? B에서 공개가 한 문장으로 끝나면, 공개 전에 시작한 읽기는 무엇을 보는가? Iceberg는 이 절차를 무엇으로 하는가?

   ```text
   어제까지의 값     서울 11-30 매출 = 38,824,000
   오늘의 원본       11-30 의 6,666행이 한 번 더 실려 있다

   방식 A   운영 테이블을 새 결과로 바꾼다 → 검사한다
   방식 B   날짜 이름의 새 스키마에 만든다 → 거기서 검사한다 → 통과하면 사용자가 읽는 뷰가 그 스키마를 가리키게 바꾼다
   ```

10. (연결) 아래 PR은 "필요 없는 left join 을 정리"한다며 올라왔고 CI는 전부 초록이었다. 병합한 다음 날 주문 수가 969건 줄고 대시보드에서 지역 `unknown`이 사라졌다. 데이터 테스트 셋과 단위 테스트는 각각 왜 이 변경을 통과시켰는가? 병합 전의 어떤 검사가 이것을 보여 줬겠고, 그 검사의 결과는 어떤 모양이었겠는가? PR 하나가 지나는 검사들을 싼 것부터 차례로 늘어놓고, 이 사고가 다시 나지 않게 어느 단계에 무엇을 더할지 말하라.

    ```sql
    -- 고치기 전
    from {{ ref('stg_orders') }} as o
    left join {{ ref('stg_customers') }} as c on c.customer_id = o.customer_id
    -- 고친 뒤
    from {{ ref('stg_orders') }} as o
    join {{ ref('stg_customers') }} as c on c.customer_id = o.customer_id
    ```

    ```text
    orders 의 데이터 테스트    order_id: unique · not_null     order_status: accepted_values
    단위 테스트의 입력         주문 3행(완료 · 환불 · 취소), 고객 2행. 세 주문 모두 고객 표에 있는 고객의 것이다
    원본                      주문 200,000건 가운데 969건은 고객 표에 없는 customer_id 를 갖는다
    ```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
