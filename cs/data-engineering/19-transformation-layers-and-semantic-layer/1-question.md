# data-engineering/19-transformation-layers-and-semantic-layer — 질문

## 질문

1. (왜) 원본 테이블 `raw_orders`에는 주문 12건이 아래처럼 들어 있다. 세 화면이 "매출"을 각자의 조건으로 구한다. 세 질의는 오류 없이 도는가? A와 B는 각각 어떤 행을 잘못 넣거나 빠뜨리는가? 변환을 층으로 나눈다면 "상태 값의 대소문자를 맞추는 일"과 "무엇이 매출인가를 정하는 일"은 각각 어느 층에 몇 번 적히나?

   ```text
   status    is_test   건수   금액 합
   DONE      N          1      20,000
   Done      N          1      35,000
   cancel    N          1       5,000
   done      N          5     130,000
   done      Y          2     100,000      (is_test = Y 는 테스트 주문)
   refund    N          2      48,000

   화면 A:  sum(amt) where status = 'done'
   화면 B:  sum(amt) where lower(status) <> 'cancel'
   화면 C:  완료된 주문만, 테스트 주문은 뺀다
   ```

2. (경계) 아래 여섯 변환을 정제(staging) 층에서 하는 것과 그 뒤의 층으로 미루는 것으로 나눠라. 미루는 것들은 왜 정제 층에서 하지 않나? dbt 문서는 정제 층의 모델을 원본 테이블과 어떤 관계로 두고 어떤 방식으로 저장하라고 권하나?

   ```text
   (가) 컬럼 이름 cust 를 customer_id 로 바꾼다
   (나) 센트 단위 금액을 원 단위로 환산한다
   (다) 주문 상세 여러 줄을 주문 1건으로 합쳐 금액을 더한다
   (라) 주문에 고객 테이블을 붙여 지역 컬럼을 가져온다
   (마) 문자열 날짜를 date 타입으로 바꾼다
   (바) 상태 코드를 completed · cancelled · refunded 세 범주로 맞춘다
   ```

3. (비교) 메달리온 아키텍처의 bronze · silver · gold라는 이름은 각 층의 무엇을 가리키나? 문서가 silver 층에 거는 조건 하나를 말하라. dbt의 정제 층과 silver가 정확히 같은 칸이 아닌 까닭은 무엇인가? 층의 이름 체계를 고르기 전에 먼저 확인할 것은 무엇인가?
4. (왜) 마트 모델을 아래 두 가지로 쓸 수 있다. `ref`가 하는 일 두 가지는 무엇인가? (가)처럼 쓰면 무엇을 사람이 따로 챙겨야 하나? `source`는 어느 층에서만 쓰라고 권하며, 원본을 `source`로 선언해 두면 얻는 것은 무엇인가?

   ```sql
   -- (가)
   select order_id, amount from analytics.stg_orders

   -- (나)
   select order_id, amount from {{ ref('stg_orders') }}
   ```

5. (예측) 마트 `orders`의 매출 규칙을 아래처럼 잘못 고친 뒤 `dbt build --select orders`를 돌렸다. 이 모델에는 아래 단위 테스트 하나와 데이터 테스트 넷(`order_id`의 `unique` · `not_null`, `order_status`의 `not_null` · `accepted_values`)이 붙어 있다. 단위 테스트에서 기대와 다르게 나오는 행은 어느 것인가? 모델 만들기와 데이터 테스트 넷은 각각 어떻게 되나? 실행이 끝난 뒤 웨어하우스의 `orders` 테이블은 어느 규칙으로 만들어진 것인가?

   ```text
   고치기 전:  order_status = 'completed' and not is_test   as is_revenue
   고친 뒤:    order_status <> 'cancelled'                   as is_revenue
   ```

   ```yaml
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

6. (경계) 마트 `orders`에는 주문 12건이 아래처럼 들어 있고, 매출은 `is_revenue`가 참인 행의 금액 합이다. 바른 규칙은 "완료된 주문이고 테스트 주문이 아니다"다. 누군가 규칙을 `order_status <> 'cancelled'`로 잘못 고쳤고, 이 모델에는 단위 테스트가 없다. 데이터 테스트 넷(`order_id`의 `unique` · `not_null`, `order_status`의 `not_null` · `accepted_values(completed, cancelled, refunded)`)은 각각 통과하나? 매출은 얼마에서 얼마로 바뀌나? 반대로 단위 테스트는 잡지 못하고 데이터 테스트가 잡는 결함의 예를 하나 들어라. dbt 문서는 단위 테스트를 어느 환경에서 돌리라고 권하고 까닭은 무엇인가?

   ```text
   order_status   is_test   건수   금액 합
   completed      false      7     185,000
   completed      true       2     100,000
   refunded       false      2      48,000
   cancelled      false      1       5,000
   (order_id 는 12건이 모두 다르고 NULL 이 없다)
   ```

7. (예측) 월별 화면이 쓰는 롤업 테이블이 아래와 같다. 분기 화면이 이 테이블의 `avg_order_value` 컬럼에 `avg()`를 걸어 "두 달의 평균 주문 금액"을 보여 준다. 그 값은 얼마인가? 두 달 전체의 평균 주문 금액은 얼마인가? 두 값이 다른 까닭은 무엇인가? 롤업 테이블을 계속 쓴다면 무엇을 저장하고 나눗셈은 언제 해야 하나?

   ```text
   month     revenue   order_count   avg_order_value
   2026-11    60,000        3            20,000
   2026-12   125,000        4            31,250
   ```

8. (비교) "평균 주문 금액 = 매출 ÷ 주문 수"라는 식을 둘 수 있는 자리는 셋이다. BI 도구마다, 미리 집계한 롤업 테이블, 시맨틱 레이어. 자르는 축(월 · 지역 · 상태 …)이 늘어날 때 세 자리에서 각각 무엇이 늘어나나? 시맨틱 모델을 정의하면 웨어하우스에 무엇이 새로 저장되나? 시맨틱 레이어를 쓰는 대가 둘을 말하라.
9. (예측) 두 마트에 아래처럼 엔티티와 지표를 선언했다(시간 차원 등 이 질문과 무관한 선언은 줄였다). MetricFlow에 (가) `revenue`를 `customer__region`으로 잘라 달라는 질의와 (나) `customer_count`를 `order__order_status`로 잘라 달라는 질의를 보냈다. 각각 결과가 나오나, 거절되나? 까닭을 엔티티의 유형으로 설명하라. (가)에서 지역 컬럼이 `orders`에 없는데도 자를 수 있는 까닭은 무엇인가?

   ```yaml
   models:
     - name: orders                  # 한 행 = 주문 1건
       columns:
         - name: order_id
           entity: {type: primary, name: order}
         - name: customer_id
           entity: {type: foreign, name: customer}
         - name: order_status
           dimension: {type: categorical}
       metrics:
         - {name: revenue, type: simple, agg: sum, expr: amount}
     - name: customers               # 한 행 = 고객 1명
       columns:
         - name: customer_id
           entity: {type: primary, name: customer}
         - name: region
           dimension: {type: categorical}
       metrics:
         - {name: customer_count, type: simple, agg: count, expr: customer_id}
   ```

10. (연결) 같은 회의에 나온 "11월 평균 주문 금액"이 화면마다 다르다. 조사해 보니 원인이 셋이었다. (가) 한 화면은 원본 테이블을 직접 읽는다 (나) `finance_orders`와 `marketing_orders`라는 마트가 따로 있다 (다) 한 화면은 일별 롤업의 평균 컬럼을 다시 평균 낸다. 각각을 없애는 구조적 조치를 하나씩 대라. 세 조치를 모두 한 뒤에도 "규칙을 틀리게 고친 SQL"과 "원본에 중복으로 실린 행"은 남는다. 이 둘은 각각 어떤 테스트가 언제 잡나?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
