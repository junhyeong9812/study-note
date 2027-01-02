# api-design/32-api-governance-and-inventory — 질문

## 질문

1. (왜) 팀이 열이고 API가 쉰 개인 조직이 아래 장치 하나를 들였다. 그 뒤에 두 사건이 났다. 두 사건 모두 이 장치가 막지 못했다. 사건마다 이 장치가 "무엇을 입력으로 보는 검사"라서 볼 수 없었는지 설명하고, 그 사건을 잡으려면 무엇과 무엇을 견주는 장치가 필요한지 말하라.

   ```text
   들인 것   저장소마다 PR 에서 OpenAPI 문서를 lint 한다 (규칙 40개, 전부 통과해야 병합)

   사건 A    주문 API 의 응답 필드 total 을 amount 로 바꾼 PR 이 lint 를 통과해 병합됐다.
             배포 뒤 파트너의 정산 배치가 금액을 null 로 읽었다.
   사건 B    beta.api.example.com 에서 운영과 같은 API 가 돌고 있었다.
             이 호스트의 명세는 어느 저장소에도 없다. 운영 호스트에 걸린 속도 제한이 여기에는 없었다.
   ```

2. (왜) 어떤 조직의 스타일 가이드에 아래 규칙 여섯이 있다. 기계의 검사로 옮길 것과 사람의 리뷰에 남길 것으로 나누고, 나누는 기준을 한 문장으로 말하라. 이렇게 나누면 리뷰어가 하는 일은 어떻게 달라지는가? 그 아래의 `.proto` 조각은 규칙을 어긴 필드에 주석을 달아 둔 것이다. 이런 주석을 달지 않은 채 한 해가 지나면 다른 API에서 어떤 일이 생기는지도 말하라.

   ```text
   ① 경로의 조각은 소문자와 하이픈으로 쓴다
   ② 자원의 경계는 도메인 모델과 맞춘다
   ③ 연산마다 operationId 를 둔다
   ④ 필드의 이름은 그 값의 뜻을 전해야 한다
   ⑤ info 에 x-audience 를 적고, 값은 정해진 다섯 가운데 하나다
   ⑥ 이미 있는 API 로 풀 수 있으면 새 API 를 만들지 않는다
   ```

   ```proto
   message Book {
     // (-- aip.dev/not-precedent: This field was present before there was a
     //     standard field. Ordinarily, it should be spelled `create_time`. --)
     google.protobuf.Timestamp creation_time = 1;
   }
   ```

3. (예측) Spectral로 아래 문서를 아래 규칙 묶음으로 검사한다(다른 묶음은 `extends`하지 않았다). 규칙 셋이 각각 무엇을 보고하는지(또는 보고하지 않는지)와 그때의 등급을 적고, 명령의 종료 코드를 예측하라. 경로 이름만 `/coupons/{code}/redeem-now`로 고친 뒤 다시 돌리면 종료 코드는 어떻게 되는가? `x-audience`가 없는 문서를 실패시키려면 규칙을 어떻게 더해야 하는가?

   ```yaml
   # coupons.yaml
   openapi: 3.1.0
   info:
     title: Coupons API
     version: 2.0.0
   paths:
     /coupons:
       get:
         operationId: listCoupons
         responses:
           "200":
             description: 쿠폰 목록
     /coupons/{code}/redeemNow:
       post:
         responses:
           "200":
             description: 썼다
   ```

   ```yaml
   # rules.yaml
   rules:
     rule-a:
       severity: error
       given: $.paths[*]~
       then:
         function: pattern
         functionOptions:
           match: "^(\/|[a-z0-9-.]+|{[a-zA-Z0-9_]+})+$"
     rule-b:
       given: $.paths[*][get,post]
       then:
         field: operationId
         function: truthy
     rule-c:
       severity: error
       given: $.info
       then:
         field: x-audience
         function: enumeration
         functionOptions:
           values: [company-internal, external-partner, external-public]
   ```

   ```bash
   spectral lint coupons.yaml --ruleset rules.yaml
   ```

4. (예측) 주문 API의 명세가 1.4.0에서 1.5.0으로 아래처럼 바뀌었다. CI가 `oasdiff breaking <1.4.0> <1.5.0> --fail-on ERR`을 돌린다. 다섯 변경 가운데 어느 것이 오류로 보고되는지 고르고 변경마다 까닭을 한 줄씩 적어라. (나)는 도구의 보고에 어떤 모습으로 나오는가? 이 단계의 종료 코드는 무엇인가?

   ```text
   (가) POST /orders            요청 본문에 필수 필드 currency 를 더했다
   (나) GET  /orders/{orderId}  응답의 필수 필드 total 의 이름을 amount 로 바꿨다 (amount 는 필수가 아니다)
   (다) GET  /orders/{orderId}  응답 필드 status 의 enum [PAID, SHIPPED, CANCELLED] 에 REFUNDED 를 더했다
   (라) GET  /orders/{orderId}  응답에 선택 필드 note 를 더했다
   (마) DELETE /orders/{orderId} 를 지웠다 (지우기 전의 명세에 deprecated 표시는 없었다)
   ```

5. (경계) 아래 변경이 담긴 PR은 파괴적 변경 검사를 통과했고 lint도 통과했다. 배포 뒤 파트너가 계산한 정산 금액이 100배 달라졌다. 두 판의 명세를 견주는 도구가 이 변경을 보지 못한 까닭을 호환성의 세 종류로 설명하라. 이런 변경은 무엇으로 잡을 수 있고, 처음부터 어떻게 내야 했는가?

   ```diff
    Order:
      type: object
      required: [id, status, total]
      properties:
        id: { type: string }
        status: { type: string }
   -    total: { type: integer, description: 주문 금액. 단위는 원이다. }
   +    total: { type: integer, description: 주문 금액. 단위는 전(원의 100분의 1)이다. }
   ```

6. (맞바꿈) `.proto`의 메시지가 아래처럼 바뀌었다. `buf breaking`을 가장 엄격한 묶음 `FILE`로 돌릴 때와 가장 느슨한 묶음 `WIRE`로 돌릴 때, 두 변경이 각각 보고되는지 예측하고 까닭을 말하라. 아래 두 팀은 어느 쪽 묶음을 골라야 하는가? 고르는 기준을 한 문장으로 말하라.

   ```proto
   // 바꾸기 전
   message Order {
     string id = 1;
     int32 total = 2;
     string memo = 3;
   }

   // 바꾼 뒤
   message Order {
     string id = 1;
     int32 total_amount = 2;
     int64 memo = 3;
   }
   ```

   ```text
   팀 X  이 메시지는 사내 서비스 둘 사이에서 바이너리로만 오간다. 두 서비스는 스키마가 바뀔 때마다 코드를 다시 생성해 함께 고친다.
   팀 Y  이 메시지에서 생성한 Go 코드를 다른 회사들이 라이브러리로 가져다 쓴다.
   ```

7. (예측) 오늘은 2026-12-31이다. `DELETE /orders/{orderId}`를 명세에서 지우는 PR 셋이 있다. 지우기 전의 명세만 서로 다르다. `oasdiff breaking --fail-on ERR`의 결과를 각각 예측하고 까닭을 말하라. 이 검사가 통과한 PR이라도 병합하기 전에 따로 확인해야 하는 것은 무엇이고, 그것이 명세의 어디에도 없는 까닭은 무엇인가?

   ```yaml
   # PR 1 — 지우기 전의 명세
   /orders/{orderId}:
     delete:
       operationId: cancelOrder

   # PR 2 — 지우기 전의 명세
   /orders/{orderId}:
     delete:
       operationId: cancelOrder
       deprecated: true
       x-sunset: "2026-06-30"

   # PR 3 — 지우기 전의 명세
   /orders/{orderId}:
     delete:
       operationId: cancelOrder
       deprecated: true
       x-sunset: "2027-06-30"
   ```

8. (장애 진단) 오늘은 2026-12-31이다. 위는 팀이 목록에 올린 API이고 아래는 게이트웨이와 로드 밸런서의 접근 로그 30일치를 묶어 센 것이다. 두 표를 견줘 손을 써야 하는 줄을 찾아 종류별로 나누고, 종류마다 가장 먼저 할 일을 적어라. 상태 코드가 404인 줄은 어떻게 다뤄야 하고 까닭은 무엇인가? "호출이 없다"로 나온 연산을 바로 지우면 안 되는 까닭도 말하라.

   ```text
   목록 (호스트는 모두 api.example.com, 주인은 모두 pay-team)
     payments      production                      POST /v2/payments · GET /v2/payments/{paymentId}
     payments-v1   deprecated, sunset 2026-11-30   POST /v1/payments
     refunds       production                      POST /v2/refunds · GET /v2/refunds/{refundId}

   접근 로그 30일치
     호스트                    메서드  경로                    상태  호출자      건수
     api.example.com           POST   /v2/payments            201   partner-1   61,200
     api.example.com           GET    /v2/payments/p-88       200   partner-1   20,410
     api.example.com           POST   /v1/payments            201   partner-2       96
     api.example.com           POST   /v2/refunds             201   partner-1    3,300
     api.example.com           GET    /v2/payments/p-88/raw   200   -               12
     api.example.com           GET    /.env                   404   -            2,140
     staging-api.example.com   GET    /v2/payments/p-1        200   -              880
   ```

9. (장애 진단) API 거버넌스를 맡은 팀이 월요일에 조직의 규칙 묶음을 고쳤다. 아래는 그 뒤 두 주의 기록이다. 무슨 일이 일어났는지 설명하고, 같은 규칙 35개를 이런 일 없이 들이는 차례를 적어라. 이름을 바꿀 수 없는 옛 경로는 어떻게 다뤄야 하고, 그 방법이 "저장소 전체에서 규칙을 끄기"보다 나은 까닭은 무엇인가?

   ```text
   월요일      규칙 35개를 한 번에 더했다. 전부 severity: error
   화요일      저장소 28곳 가운데 26곳의 PR 이 lint 단계에서 실패. 한 저장소에 위반이 평균 140건
               위반의 3분의 1은 이미 공개된 경로와 필드의 이름이다
   그 주 금요일  저장소 9곳이 묶음 전체를 끄는 설정을 넣었다
   두 주 뒤     저장소 17곳이 lint 단계를 빼거나 실패해도 병합되게 바꿨다
   ```

10. (연결) 아래 조직에 거버넌스의 장치 넷(API 목록 · 파괴적 변경 검사 · lint · 목록과 트래픽의 견주기)을 들이려 한다. 들이는 차례를 정하고 차례마다 까닭을 말하라. 지난 분기의 사고 셋 각각에 대해, 넷 가운데 어느 장치가 그것을 병합 전이나 사고 전에 드러낼 수 있었는지와 어느 장치로도 드러나지 않는 것은 무엇인지를 함께 적어라.

    ```text
    조직     팀 12개 · API 60개쯤(정확한 수를 아는 사람이 없다) · 명세가 저장소에 있는 API 는 38개
    사고 1   응답 enum 에 값을 더한 배포 뒤, 값을 엄격하게 읽는 파트너 앱이 멈췄다
    사고 2   3년 전에 만든 관리용 호스트가 인증 없이 열려 있었다. 어느 팀의 것인지 찾는 데 이틀이 걸렸다
    사고 3   팀마다 오류 응답의 꼴이 달라 파트너가 팀 수만큼 오류 처리 코드를 짰다
    ```
