# distributed/40-durable-execution-and-workflow-engines — 질문

## 질문

1. (왜) 주문 사가의 조정자를 두 가지로 짤 수 있다. 하나는 `saga(order_id, step)` 표에 걸음을 적어 가며 `step` 값으로 갈래를 고르는 손으로 짠 상태 기계이고, 다른 하나는 `reserve(); charge(); ship();`처럼 위에서 아래로 읽히는 코드를 지속 실행 엔진 위에서 돌리는 것이다. (ㄱ) 조정자가 죽었다 살아났을 때 두 방식은 각각 무엇을 저장해 둔 덕에 이어 가나? (ㄴ) "실행 중이던 프로그램의 메모리를 통째로 저장했다가 되살리면 된다"는 생각은 왜 통하지 않나? (ㄷ) 이력을 다시 돌려 되살리는 방식이 얻는 것 둘과 치르는 것 둘을 말하라.
2. (예측) 아래 워크플로를 지속 실행 엔진(Temporal)에서 돌린다. `trace`는 불릴 때마다 그 줄의 글과 "지금 재실행 중인가"를 찍는다. 세 액티비티는 저마다 장부 파일에 한 줄을 쓴다. 워커1이 `reserve`와 `charge`를 끝내고 `ship`을 받았는데, `ship`이 장부에 쓰기 **전에** 워커1의 프로세스가 죽었다. 그 뒤 워커2를 띄웠다. (ㄱ) 워커2에서 `trace`는 몇 번 찍히고 줄마다 "재실행 중"은 참인가 거짓인가? (ㄴ) 실행이 끝난 뒤 장부에는 `reserve` · `charge` · `ship`이 각각 몇 줄이고 어느 워커가 썼나? (ㄷ) 코드 어디에도 "죽었다 살아나면"을 다루는 줄이 없는데 이어진 까닭은?

   ```java
   public String run(String orderId) {
       OrderActivities act = activities();
       trace("reserve 를 부른다");
       String reserved = act.reserve(orderId);
       trace("charge 를 부른다");
       String charged = act.charge(orderId);
       trace("ship 을 부른다");
       String shipped = act.ship(orderId);
       trace("끝");
       return reserved + "," + charged + "," + shipped;
   }
   ```
3. (경계) 지속 실행 엔진(Temporal)에서 워크플로가 `reserve → charge → ship` 차례로 액티비티를 부른다. `charge` 액티비티가 결제 장부에 한 줄을 쓴 **뒤**, 엔진에 "끝났다"고 알리기 **전에** 워커가 죽었다. 다른 워커가 이어받아 실행은 정상으로 끝났다. (ㄱ) 장부에 `charge`는 몇 줄인가? 까닭은? (ㄴ) 끝난 실행의 이력에는 `charge`의 예약 · 시작 · 완료 사건이 몇 벌 있나? 이력만 보고 "결제는 한 번 돌았다"고 말할 수 있나? (ㄷ) 이 일을 막으려면 무엇을 열쇠로 삼아 어디에서 중복을 걸러야 하나? 액티비티 안에서 "장부를 찾아보고 없으면 쓴다"로 충분하지 않은 경우는?
4. (경계) 재실행 방식의 엔진은 워크플로 코드가 "결정적"이기를 요구한다. Temporal을 놓고 답하라. (ㄱ) 재실행할 때 엔진이 이력과 맞춰 보는 것은 정확히 무엇인가? (ㄴ) 타이머를 기다리며 돌고 있는 실행이 있다. 아래 여섯 변경 가운데 그 실행을 깨는 것과 깨지 않는 것을 가르고 까닭을 말하라. (ㄷ) 시계 · 난수 · 네트워크 호출을 워크플로 코드에서 직접 하지 말라는 규칙은 (ㄱ)에서 어떻게 따라 나오나? 액티비티에는 왜 이 규칙이 없나?

   ```text
   (1) charge 액티비티에 넘기는 금액 인자를 바꾼다
   (2) 맨 앞에 checkFraud 액티비티 호출을 하나 더한다
   (3) reserve 와 charge 의 차례를 맞바꾼다
   (4) charge 액티비티의 재시도 정책과 타임아웃을 바꾼다
   (5) 20초 타이머를 30초로 바꾼다
   (6) ship 액티비티 호출을 지운다
   ```
5. (예측) 옛 정의로 시작한 주문 하나가 `reserve`를 끝내고 20초 타이머를 기다리고 있다. 이때 워커를 내리고 새 정의 A로 워커를 띄웠다. (ㄱ) 타이머가 울린 뒤 이 실행은 어떤 상태가 되나? `charge`는 도는가? 실패한 실행의 수는 늘어나는가? (ㄴ) 이어서 워커를 새 정의 B로 바꿨다. 기다리던 그 실행과, B로 새로 시작한 주문은 각각 어떤 걸음을 거쳐 끝나나? (ㄷ) 이런 어긋남을 배포하기 전에 알아낼 방법은?

   ```java
   // 옛 정의
   String reserved = act.reserve(orderId);
   Workflow.sleep(Duration.ofSeconds(20));
   String charged = act.charge(orderId);
   String shipped = act.ship(orderId);

   // 새 정의 A
   String checked = act.checkFraud(orderId);
   String reserved = act.reserve(orderId);
   Workflow.sleep(Duration.ofSeconds(20));
   String charged = act.charge(orderId);
   String shipped = act.ship(orderId);

   // 새 정의 B
   int version = Workflow.getVersion("fraud-check", Workflow.DEFAULT_VERSION, 1);
   String checked = version == Workflow.DEFAULT_VERSION ? "no-check" : act.checkFraud(orderId);
   String reserved = act.reserve(orderId);
   Workflow.sleep(Duration.ofSeconds(20));
   String charged = act.charge(orderId);
   String shipped = act.ship(orderId);
   ```
6. (예측) 아래 워크플로 정의로 주문 하나를 돌렸더니 오류 없이 끝났다. 이력에는 `Reserve`와 `Ship`의 예약이 남았다. 이 끝난 실행의 이력을 받아, 같은 정의에 200번 재실행해 본다. (ㄱ) 200번 가운데 어긋나는 것은 대략 몇 번이겠는가? (ㄴ) 실제 실행은 왜 아무 문제 없이 끝났나? 이런 결함은 운영에서 언제 드러나나? (ㄷ) `ThreadLocalRandom.current()`를 엔진이 주는 난수 `Workflow.newRandom()`으로 바꾸면 결과가 어떻게 달라지나? "난수인데 결정적"이 어떻게 되나?

   ```java
   public String run(String orderId) {
       OrderActivities act = activities();
       boolean express = ThreadLocalRandom.current().nextBoolean();
       String first = express ? act.charge(orderId) : act.reserve(orderId);
       return first + "," + act.ship(orderId);
   }
   ```
7. (경계) 액티비티를 N번 차례로 부르는 워크플로를 Temporal에서 돌려 이력의 사건 수를 셌다. 이 엔진은 한 실행의 이력이 사건 51,200개를 넘으면 그 실행을 종료한다. (ㄱ) 표에서 액티비티 한 번이 이력에 더하는 사건은 몇 개인가? 어떤 사건들이겠는가? (ㄴ) N = 9,000을 한 실행으로 돌리면 어떻게 되나? 몇 번째 액티비티 근처에서인가? (ㄷ) 같은 9,000번을 1,000번마다 continue-as-new로 끊으면 무엇이 달라지나? 끊는 자리에서 코드가 해야 하는 일은? (ㄹ) 한도에 닿지 않더라도 이력이 길면 치르는 값은 무엇이고, 평소에는 왜 그 값이 잘 보이지 않나?

   ```text
     N      | 이력의 사건 수
     10     |     65
     100    |    605
     1,000  |  6,005
   ```
8. (연결) "워크플로 엔진을 쓰면 정확히 한 번 실행된다"는 말을 따져 본다. (ㄱ) 재실행 방식의 엔진에서 워크플로 코드의 진행과 액티비티의 효과는 각각 몇 번 일어난다고 봐야 하나? (ㄴ) AWS Step Functions의 Standard와 Express 워크플로는 이 점에서 문서에 어떻게 적혀 있고, 그 차이는 어떤 일을 어느 쪽에 맡길지에 무슨 뜻을 갖나? (ㄷ) 엔진이 맡아 주는 것 셋과, 엔진을 써도 애플리케이션에 남는 일 셋을 들어라. (ㄹ) 액티비티가 "재고 있음"이라고 답한 결과를 재실행에서 다시 받았을 때 그 값을 어떻게 읽어야 하나?
9. (장애 진단) 주문 워크플로의 새 판을 배포했다. 새로 들어온 주문은 잘 끝난다. 그런데 배포 전에 시작해 "결제 유예 3일" 타이머를 기다리던 주문들이 타이머가 지난 뒤에도 결제되지 않는다. 대시보드의 "실패한 워크플로 수"는 0이다. (ㄱ) 어디를 보면 원인이 보이나? 무엇이 적혀 있겠는가? (ㄴ) 실패 수가 0인 까닭은? (ㄷ) 지금 멈춘 주문들을 살리는 방법 둘과, 다음 배포부터 둘 것 둘을 말하라. (ㄹ) 알람은 무엇에 걸어야 했나?
10. (장애 진단) Temporal 워크플로에 주소 검증 API를 부르는 액티비티가 있다. 재시도 정책은 따로 정하지 않았다. 어떤 주문은 주소가 비어 있어 API가 언제나 400을 돌려준다. 그 주문의 워크플로는 사흘째 `Running`이고, 대기 중인 액티비티의 시도 횟수는 수천이다. 워크플로 코드에 짜 둔 "검증 실패 시 주문 취소와 환불" 보상은 한 번도 돌지 않았다. (ㄱ) 보상이 돌지 않은 까닭은? (ㄴ) 실패를 다시 하면 낫는 것, 무엇인가 바뀌어야 낫는 것, 업무의 부정적 결과로 나누면 이 실패는 어디에 드나? 각각 누가 풀어야 하나? (ㄷ) 재시도 정책과 액티비티 코드를 어떻게 고치겠는가? 상대 API가 잠깐 느려진 경우까지 함께 생각하라.
