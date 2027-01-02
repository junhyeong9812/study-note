# software-design/57-architecture-views-and-diagrams — 질문

## 질문

1. (왜) 구조를 설명하는 그림 한 장에 서버 · 앱 · 클래스 · 데이터 흐름을 함께 담으면 무엇이 문제가 되나? Kruchten(1995)이 그런 그림의 상자와 화살표에 던진 물음을 들고, 뷰가 "누구의 무엇"에 답하도록 정해지는지를 이해관계자 · 관심사 · 뷰포인트 · 뷰 네 낱말로 이어 말하라.
2. (경계) C4에서 컨테이너와 컴포넌트를 가르는 기준은 무엇인가? 다음 다섯이 각각 C4의 무엇인지(또는 어느 것도 아닌지)와 까닭을 말하라. (가) 브라우저에서 도는 React 단일 페이지 앱과, 그것을 내려 주고 JSON API도 받는 Spring 서버 (나) 그 Spring 서버 안에서 인터페이스 하나 뒤에 묶인 주문 처리 클래스들 (다) 여러 앱이 함께 쓰는 공용 유틸 JAR (라) PostgreSQL 안의 주문 스키마 (마) 운영 환경에서 그 Spring 서버를 띄운 Docker 컨테이너 세 개.
3. (판단) C4의 네 수준(시스템 컨텍스트 · 컨테이너 · 컴포넌트 · 코드) 가운데 C4 문서가 모든 팀에 권하는 것과 권하지 않는 것은 무엇인가? 수준마다 독자가 누구인지와, 그림이 낡는 속도가 수준마다 어떻게 다른지를 근거로 "손으로 유지할 그림을 어디까지로 잡을지"를 정하라.
4. (예측) 아래 Structurizr DSL을 그대로 읽어 시스템 컨텍스트 뷰(`systemContext shop`)를 내보낸다. 이 뷰에 나오는 상자와 화살표를 모두 적어라. DSL에 쓰지 않은 화살표가 나온다면 어느 줄에서 어떻게 생긴 것인가? 이 방식으로 화살표를 적을 때 얻는 것은 무엇인가?

   ```text
   model {
       customer = person "고객"
       pg   = softwareSystem "결제 대행사"
       mail = softwareSystem "메일 발송 서비스"
       shop = softwareSystem "쇼핑몰" {
           spa = container "웹 앱"
           api = container "API 서버" {
               orderController = component "OrderController"
               orderService    = component "OrderService"
               paymentGateway  = component "PaymentGateway"
               orderRepository = component "OrderRepository"
           }
           db     = container "주문 DB"
           worker = container "알림 작업자"
       }
       customer -> spa "주문한다"
       spa -> orderController "주문 API를 부른다"
       orderController -> orderService "주문 생성을 맡긴다"
       orderService -> paymentGateway "결제를 요청한다"
       orderService -> orderRepository "주문을 저장한다"
       paymentGateway -> pg "승인을 요청한다"
       orderRepository -> db "읽고 쓴다"
       worker -> db "발송 대기 행을 읽는다"
       worker -> mail "메일 발송을 요청한다"
   }
   views {
       systemContext shop "1-context" {
           include *
       }
   }
   ```

5. (예측) 아래 모델에 동적 뷰를 더했다. 뷰의 둘째 줄까지는 문제없이 읽힌다. 셋째 줄 `spa -> db "주문을 바로 저장"`을 읽을 때 도구는 어떻게 하나? 그 까닭을 동적 뷰가 정적 모델의 무엇을 보이는 것인지로 설명하고, 손으로 그린 시퀀스 다이어그램과 견주어 이 동작이 막아 주는 것을 말하라.

   ```text
   model {
       customer = person "고객"
       shop = softwareSystem "쇼핑몰" {
           spa = container "웹 앱"
           api = container "API 서버"
           db  = container "주문 DB"
       }
       customer -> spa "주문한다"
       spa -> api "주문 API를 부른다"
       api -> db "읽고 쓴다"
   }
   views {
       dynamic shop "order-flow" {
           customer -> spa "주문 버튼을 누른다"
           spa -> api "POST /orders"
           spa -> db "주문을 바로 저장"
       }
   }
   ```

6. (연결) 아래는 어느 쇼핑몰의 컨테이너 다이어그램에 있는 화살표 전부다. 이 그림만 보고 (가) ~ (라) 가운데 답할 수 있는 것과 없는 것을 가르고, 답할 수 없는 물음마다 어떤 그림이 답하는지 말하라. UML이 그림을 나누는 두 갈래로 보면 답할 수 없는 물음들은 왜 이 그림 밖에 있나? (가) 알림 작업자는 어느 저장소를 읽나 (나) 결제 승인 요청과 주문 저장 가운데 무엇이 먼저인가 (다) 주문 확인 메일은 고객이 주문 응답을 받기 전에 나가나 (라) 운영에서 API 서버는 몇 개 떠 있나.

   ```text
   고객 -> 웹 앱 : 주문한다 [HTTPS]
   웹 앱 -> API 서버 : 주문 API를 부른다 [JSON/HTTPS]
   API 서버 -> 결제 대행사 : 승인을 요청한다 [JSON/HTTPS]
   API 서버 -> 주문 DB : 읽고 쓴다 [JDBC]
   알림 작업자 -> 주문 DB : 발송 대기 행을 읽는다 [JDBC]
   알림 작업자 -> 메일 발송 서비스 : 메일 발송을 요청한다 [HTTPS]
   ```

7. (예측) 컴포넌트 다이어그램의 화살표와 코드의 패키지 의존을 집합으로 견주는 검사를 CI에 넣었다. 컴포넌트와 패키지는 `OrderController` = `shop.web`, `OrderService` = `shop.order`, `PaymentGateway` = `shop.payment`, `OrderRepository` = `shop.persistence`로 맞춰 두었다. 아래 두 자료로 검사는 무엇을 찍고 통과하나 실패하나? 화살표의 수만 세는 검사였다면 결과가 어땠겠는가? 찍힌 줄마다 그대로 두면 어떤 일이 생기는지 말하라.

   ```text
   [그림의 화살표]
   OrderController -> OrderService
   OrderService -> PaymentGateway
   OrderService -> OrderRepository

   [jdeps -verbose:package 출력에서 shop.* 끼리의 줄]
   shop.order -> shop.persistence
   shop.web   -> shop.order
   shop.web   -> shop.persistence
   ```

8. (장애 진단) 한 팀의 문서에 그림이 넉 장 있다. 같은 서버가 첫 장에서는 "주문 시스템", 둘째 장에서는 "Order API", 셋째 장에서는 "백엔드"로 나온다. 지난달 이름을 "주문 API"로 바꿨는데 넷째 장 한 곳에만 반영됐다. 또 둘째 장의 상자 사이 선에는 글이 없고 화살촉이 양쪽에 달려 있다. 원인을 둘로 나눠 말하고 각각의 대처를 적어라. 그림 도구를 바꾸지 않고 할 수 있는 것도 하나 말하라.
9. (맞바꿈) "기능마다 시퀀스 다이어그램을 다 그려 두자"는 제안이 나왔다. C4 문서와 arc42가 동작 그림의 수에 대해 권하는 것은 무엇이고, 어떤 흐름을 골라 그리라고 하나? Kruchten의 4+1에서 시나리오가 나머지 네 뷰와 겹치는데도 따로 두는 까닭 둘을 함께 들어, 다 그릴 때 잃는 것과 하나도 그리지 않을 때 잃는 것을 견주어라.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
