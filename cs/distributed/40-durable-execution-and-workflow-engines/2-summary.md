# distributed/40-durable-execution-and-workflow-engines — 지속 실행과 워크플로 엔진: 이력을 다시 돌려 이어 가는 실행, 결정적 재실행의 제약 — 정리 (힌트)

## 해결하는 문제

[23번](../23-orchestration-vs-choreography/2-summary.md)은 "조정자는 영속 상태 기계다"라고 적고 사가 표의 `step` 칸을 손으로 기록했다. [15번](../15-saga/2-summary.md)은 워크플로 엔진을 쓰면 상태 저장 · 재시도 · 타임아웃을 엔진이 맡는다고 한 줄로만 적었다. 이 글은 그 엔진이 **어떻게** 맡는지를 다룬다. 엔진은 "지금 몇 번째 걸음인가"를 칸에 적지 않는다. 한 일을 이력에 쌓고, 죽으면 코드를 처음부터 다시 돌려 이력과 맞춰 가며 제자리를 찾는다. 그 대가로 코드는 **다시 돌려도 같은 길을 가야** 한다. 실험은 Temporal로 돌렸고, 같은 얼개를 쓰는 다른 엔진은 문서로 견줬다. "언제 시작하나"를 맡는 스케줄러는 [reliability/30](../../reliability/30-scheduler-and-cron-ha/2-summary.md)의 범위이고, 여기서는 시작한 실행이 중간에 죽어도 끝까지 가게 하는 쪽만 본다.

- *지속 실행(durable execution)*: 실행의 상태와 진행을 저장해 두고, 실패가 나면 멈춘 자리에서 이어 끝까지 가게 하는 것(Temporal 문서 "What is Durable Execution?").
- *워크플로(workflow)*: 걸음의 차례를 적은 코드. 23번의 조정자에 해당한다.
- *액티비티(activity)*: 워크플로가 부르는 걸음 하나. 바깥 세상에 닿는 일(결제 API 호출, DB 쓰기)은 여기에 둔다.
- *이력(event history)*: 한 실행에서 일어난 사건을 차례로 쌓은, 덧붙이기만 하는 로그.
- *재실행(replay)*: 워크플로 코드를 처음부터 다시 돌리되, 이력에 결과가 있는 걸음은 실제로 하지 않고 적힌 결과를 돌려주는 것.

쉬운 예: 요리사가 레시피대로 요리하면서 한 일과 결과를 수첩에 적는다.
- 요리사가 쓰러지면 다른 요리사가 온다. 냄비 속을 들여다봐서는 어디까지 했는지 알 수 없다.
- 새 요리사는 레시피를 첫 줄부터 다시 읽는다. 수첩에 적힌 줄은 손대지 않고 "했다"로 넘긴다. 수첩이 끝난 줄부터 진짜로 한다.
- 레시피가 "기분에 따라 소금을 먼저"라고 적혀 있으면 수첩과 어긋난다. 수첩에는 설탕이 먼저였는데 이번에는 소금부터 하려 든다.

똑같은 구조다. 레시피가 워크플로 코드, 수첩이 이력, 줄 하나하나의 실제 조리가 액티비티다.

실무 예:
- Temporal은 워크플로 실행의 걸음을 이력에 적고, 워커가 멈추면 다른 워커가 이력을 재실행해 지역 변수까지 되살린 뒤 이어 간다(같은 문서).
- Azure Durable Functions의 오케스트레이터는 일이 생길 때마다 함수 전체를 처음부터 다시 실행해 지역 상태를 되살린다(Microsoft Learn "Durable Orchestrations Overview").
- AWS Lambda durable functions는 체크포인트를 쌓고, 다시 불리면 코드를 처음부터 돌리되 끝난 체크포인트는 건너뛴다. 한 실행은 1년까지 간다(AWS Lambda 문서 "Lambda durable functions").

## 동작·원리

### 1. 손으로 짠 상태 기계와 무엇이 다른가

```text
  손으로 짠 조정자 (23번)                      지속 실행
  ────────────────────────────────           ────────────────────────────────────
  saga 표: (order_id, step)                   이력: 사건 1, 2, 3, … (덧붙이기만)
  코드: switch (step) { case PAID: … }        코드: reserve(); charge(); ship();   ← 위에서 아래로
  저장하는 것: "지금 어느 걸음인가"            저장하는 것: "무슨 일이 일어났나"
  되살리기: step 을 읽고 그 갈래로 뛴다        되살리기: 코드를 처음부터 돌려 이력과 맞춘다
```

- 손으로 짠 조정자는 걸음이 늘 때마다 `step` 값과 갈래가 는다. 지역 변수에 들고 있던 값(예약 번호)은 표의 칸으로 따로 빼야 재시작 뒤에 남는다.
- "실행 중인 프로그램을 통째로 저장했다가 되살리면 되지 않나"가 먼저 떠오른다. 주류 언어의 런타임은 콜 스택 · 변수 · 힙을 포함한 실행 상태의 체크포인트를 지원하지 않는다(Burckhardt 외 2021, 1절 C1). 힙 밖의 상태(C로 짠 라이브러리)까지 있으면 더 어렵다(같은 논문 6절).
- 그래서 실행 상태 대신 **사건의 이력**을 저장한다. 코드가 결정적이면 이력을 재실행해 메모리의 상태를 되살릴 수 있다. 이 방식은 언어를 가리지 않고, 중간 걸음을 나중에 들여다볼 수 있다. 대신 비결정과 큰 이력이 문제가 된다(같은 논문 6절).
- 같은 논문은 서버리스에서 워크플로를 짜는 길을 넷으로 나눈다. 바깥의 조정자 기계, 트리거로 함수 잇기, 선언형 스키마(JSON 상태 기계 등), 그리고 보통의 코드를 쓰되 진행을 기록하고 재실행으로 되살리는 방식이다(2.3절). 이 글의 중심은 넷째다.

### 2. 이력과 재실행 — 코드를 처음부터 다시 돌려 자리를 찾는다

```text
  워커 (내 프로세스)                               엔진 서버 (이력의 주인)
  ┌──────────────────────────┐   ① 워크플로 태스크   ┌─────────────────────────────┐
  │ 워크플로 코드            │◀──────────────────── │ 이력 (append-only)          │
  │   reserve(); ─┐          │   ② 명령              │  5 ActivityTaskScheduled    │
  │   charge();   │ 명령 발생 │─────────────────────▶│  6 ActivityTaskStarted      │
  │   ship();     ┘          │                       │  7 ActivityTaskCompleted    │
  ├──────────────────────────┤   ③ 액티비티 태스크   │  8 WorkflowTaskScheduled …  │
  │ 액티비티 코드 (바깥 호출) │◀──────────────────── │                             │
  │                          │──── ④ 결과 ─────────▶│  태스크 큐 · 타이머          │
  └──────────────────────────┘                       └─────────────────────────────┘
```

- *명령(command)*: 워크플로 코드가 엔진에 내는 요청. "이 액티비티를 예약하라", "타이머를 시작하라", "실행을 끝내라"가 있다. 엔진은 명령을 받아 사건으로 이력에 적는다(Temporal 문서 "Workflow Definition" — Deterministic constraints).
- *워크플로 태스크(workflow task)*: "워크플로 코드를 한 걸음 진행시켜라"는 일감. 실행이 시작될 때, 액티비티가 끝날 때, 타이머가 울릴 때 등 워크플로의 상태에 영향을 줄 사건마다 엔진이 만든다(Temporal 문서 "Tasks").
- 워커가 워크플로 태스크를 받았는데 그 실행이 캐시에 없으면, 이력 전체를 받아 코드를 처음부터 재실행한다. 전에 한 액티비티 호출과 타이머는 이력의 결과를 곧바로 돌려받는다. 새로 할 일에 닿으면 거기서부터 명령을 내고 태스크를 마친다(같은 문서).
- 재실행 중에 코드가 낸 명령은 이력의 같은 자리에 있는 사건과 맞춰 본다. 맞으면 넘어가고, 어긋나면 비결정 오류다(5절).
- 걸음마다 재실행하는 것은 아니다. 워커는 실행의 상태를 메모리에 캐시하고, 엔진은 다음 워크플로 태스크를 같은 워커의 전용 큐(sticky queue)로 보낸다. 그 워커가 기본 5초 안에 받지 않으면 원래 큐로 돌려 아무 워커나 받게 한다(Temporal 문서 "Sticky Execution").
- 기다림도 이력에 남는다. 타이머는 저장되므로 워커나 서버가 내려가 있던 동안 시각이 지났어도 올라오는 대로 이어진다. 기다리는 동안 워커는 자원을 더 쓰지 않는다(Temporal 문서 "Timers and Start Delays").

### 3. 실험: 걸음 사이에서 워커를 죽인다

워크플로는 세 걸음이다. 코드의 `trace`는 재실행을 눈으로 보려고 일부러 넣은 출력이다. 액티비티는 "장부 파일에 한 줄 쓰기"를 바깥 세상의 효과로 삼았다.

```java
    public static class OrderV1 implements OrderWorkflow {        // 예약 → 결제 → 배송
        @Override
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
    }
```

(실험, Temporal CLI 1.11.0의 개발 서버(Server 1.33.0 · 메모리 저장) · Java SDK 1.42.0 · Java 21.0.5 Temurin · Linux 7.0, 2026-12-31. 워커 시작과 워크플로 시작을 알리는 줄은 뺐다)

```text
== [A-1] ship 이 효과를 내기 전에 워커가 죽는다
  [워커1] 워크플로 코드: reserve 를 부른다                (재실행 중=false)
  [워커1] 액티비티 reserve: 장부에 썼다 (시도 1)
  [워커1] 워크플로 코드: charge 를 부른다                 (재실행 중=false)
  [워커1] 액티비티 charge: 장부에 썼다 (시도 1)
  [워커1] 워크플로 코드: ship 을 부른다                   (재실행 중=false)
  [워커1] 액티비티 ship: 여기서 프로세스가 죽는다
  (워커1 종료 코드 137)
  [워커2] 액티비티 ship: 장부에 썼다 (시도 2)
  [워커2] 워크플로 코드: reserve 를 부른다                (재실행 중=true)
  [워커2] 워크플로 코드: charge 를 부른다                 (재실행 중=true)
  [워커2] 워크플로 코드: ship 을 부른다                   (재실행 중=true)
  [워커2] 워크플로 코드: 끝                            (재실행 중=false)
결과: reserve-ok,charge-ok,ship-ok
--- 장부
reserve order=order-e1 key=order-e1/59b1d8ff-312d-3b1e-8513-70ee00384d13 by=워커1 attempt=1
charge order=order-e1 key=order-e1/350b40c3-85f9-367f-9d94-1bd9d056293a by=워커1 attempt=1
ship order=order-e1 key=order-e1/78b4cbe7-dd63-3c1c-b7f8-7577ef627da9 by=워커2 attempt=2
```

- 워커2는 워크플로 코드를 **첫 줄부터** 다시 돌렸다(`재실행 중=true` 세 줄). 그런데 장부에는 `reserve`와 `charge`가 한 줄씩뿐이다. 재실행에서 두 호출은 액티비티를 다시 돌리지 않고 이력의 결과를 돌려받았다.
- 죽은 `ship`은 시작-종료 타임아웃(3초로 뒀다) 뒤에 엔진이 다시 시도했고 워커2가 받았다(`시도 2`).
- 이 실행의 이력은 사건 25개다. 걸음마다 `ActivityTaskScheduled` · `Started` · `Completed`와 워크플로 태스크의 `Scheduled` · `Started` · `Completed`가 붙는다. 20 ~ 21번은 `WorkflowTaskScheduled` 뒤의 `WorkflowTaskTimedOut`이었고, 이력에 적힌 시간 초과의 종류는 `SCHEDULE_TO_START`(받아 가기까지의 시한)다. 죽은 워커1의 전용 큐로 간 태스크를 아무도 받지 않은 자국으로 읽힌다(2절의 sticky queue).
- 워크플로 코드에는 "죽었다 살아나면"을 다루는 줄이 없다. 23번에서 손으로 짠 `resumeInFlightSagas()`와 `step` 칸이 하던 일을 재실행이 한다.

### 4. 액티비티는 한 번 넘게 돌 수 있다 — 이력에 남기 전의 틈

"끝난 걸음은 다시 돌지 않는다"는 **이력에 끝났다고 적힌** 걸음의 이야기다. 액티비티의 결과는 액티비티가 돌아오거나 오류를 낼 때까지 이력에 남지 않는다(Temporal 문서 "Activity Definition" — Idempotency).

(실험, 3절과 같은 환경, 2026-12-31. 워크플로 코드의 출력과 이력의 나머지 줄은 뺐다)

```text
== [A-2] charge 가 효과를 낸 뒤, 끝났다고 알리기 전에 워커가 죽는다
  [워커1] 액티비티 charge: 장부에 썼다 (시도 1)
  [워커1] 액티비티 charge: 여기서 프로세스가 죽는다
  [워커2] 액티비티 charge: 장부에 썼다 (시도 2)
--- 장부
reserve order=order-e2 key=order-e2/d924cec9-bb63-3c57-aedc-eae7d5591fce by=워커1 attempt=1
charge order=order-e2 key=order-e2/eafcf1f3-8fae-3551-aa22-a90eafa51e2f by=워커1 attempt=1
charge order=order-e2 key=order-e2/eafcf1f3-8fae-3551-aa22-a90eafa51e2f by=워커2 attempt=2
ship order=order-e2 key=order-e2/3a290fd0-a98c-3577-9df5-0697d463538b by=워커2 attempt=1
--- 이력
 11 ACTIVITY_TASK_SCHEDULED Charge
 12 ACTIVITY_TASK_STARTED attempt=2
 13 ACTIVITY_TASK_COMPLETED
== [A-3] A-2 와 같되 액티비티가 멱등 키를 본다
  [워커1] 액티비티 charge: 장부에 썼다 (시도 1)
  [워커1] 액티비티 charge: 여기서 프로세스가 죽는다
  [워커2] 액티비티 charge: 키 order-e3/cb7ecbd9-1612-3751-803a-1109794d3b34 는 이미 장부에 있다 → 효과를 건너뛴다 (시도 2)
--- 장부
reserve order=order-e3 key=order-e3/e934f957-5db0-372b-9d66-4d4285ea3d81 by=워커1 attempt=1
charge order=order-e3 key=order-e3/cb7ecbd9-1612-3751-803a-1109794d3b34 by=워커1 attempt=1
ship order=order-e3 key=order-e3/b9ed81ab-daa0-3836-b794-a91ad6f3804b by=워커2 attempt=1
```

- A-2에서 결제가 **두 번** 장부에 올랐다. 워커1은 효과를 냈지만 "끝났다"를 엔진에 알리지 못했다. 엔진이 보기에는 끝나지 않은 액티비티이므로 다시 시도했다. Temporal 문서가 드는 경우 그대로다. 액티비티가 성공했는데 워커가 알리기 직전에 죽으면 이력에 완료가 없으므로 다시 시도되고, 멱등하지 않으면 결제가 두 번 된다.
- 그런데 이력에는 `Charge`가 한 번뿐이다. 시도가 거듭되는 동안 이력에 있는 것은 `ActivityTaskScheduled` 하나이고, `Started`는 마지막 사건과 함께 적힌다(Temporal 문서 "Events and Event History"). 이력만 보고 "한 번 돌았다"고 읽으면 틀린다. `attempt=2`가 단서다.
- 두 시도의 키가 같다(`…/eafcf1f3-…`). 실행과 액티비티 ID로 만든 키는 재시도 사이에 같고 실행 사이에 다르므로 멱등 키로 쓸 수 있다. 같은 문서는 Run ID(실행마다 다른 ID)와 Activity ID의 조합을 든다. 실험은 보기 쉽게 워크플로 ID와 액티비티 ID를 이었다. Java SDK 1.42.0은 액티비티 ID를 Run ID에서 끌어내므로 이래도 실행 사이에 겹치지 않지만, Go SDK의 기본 액티비티 ID는 실행 안의 차례 번호다. 그런 SDK에서 워크플로 ID를 쓰면 continue-as-new로 이어진 실행들(워크플로 ID가 같다, 8절)의 키가 겹쳐 해야 할 결제를 건너뛸 수 있다. 문서대로 Run ID를 쓴다. A-3은 그 키가 장부에 있으면 효과를 건너뛰게 했다.
- 키로 중복을 가르는 일은 액티비티가 부르는 **상대 서비스**가 해야 한다(같은 문서). 실험의 "장부에서 찾아보고 쓴다"는 한 프로세스씩만 돌아서 통한 단순화다. 동시에 두 시도가 돌 수 있는 곳에서는 조회와 쓰기를 원자적으로 해야 한다([reliability/13](../../reliability/13-idempotency/2-summary.md)).
- Temporal의 기본 재시도는 끝이 없다. 기본 정책은 첫 간격 1초, 배수 2.0, 최대 간격은 첫 간격의 100배, 최대 시도 횟수 무한이다(Temporal 문서 "Retry Policies"). 엔진마다 다르다. Burckhardt 외 2021의 Durable Functions는 액티비티 코드가 던진 예외를 저절로 다시 시도하지 않고 오케스트레이션에 다시 던진다(3.1절).
- 정리하면, 워크플로 코드의 진행은 이력 덕에 "한 번 한 것처럼" 보이고, 액티비티의 효과는 at-least-once다. Azure 문서도 같은 말을 한다. 바깥의 변경은 성공했는데 완료 기록이 실패하면 그 작업은 다시 실행된다. 최대 시도 횟수를 1로 두면 다시 돌지는 않지만(Temporal 문서 "Retry Policies"), 효과가 났는지 모르는 채 실패를 받게 된다.

### 5. 결정적 재실행의 제약 — 워크플로 코드가 해서는 안 되는 것

재실행이 맞아떨어지려면 워크플로 코드는 **같은 입력에 같은 명령을 같은 차례로** 내야 한다(Temporal 문서 "Workflow Definition"). 이것이 이 방식이 치르는 값이다.

- 맞춰 보는 것은 명령의 종류와 정체다. 액티비티는 타입(이름)과 ID로 맞추고, 인자 · 결과 · 타임아웃 · 재시도 정책은 견주지 않는다(같은 문서 "Changing Activity arguments and options"). 그래서 액티비티에 넘기는 값을 바꾸는 것은 돌던 실행을 깨지 않는다. 타이머의 길이를 바꾸는 것도 그렇다(0으로나 0에서 바꾸는 것은 SDK에 따라 예외다). 걸음을 더하거나 빼거나 차례를 바꾸는 것이 깬다.
- 무엇까지 견주는지는 엔진마다 다르다. 위는 Temporal의 기준이다. Azure Durable Functions의 문서는 액티비티의 이름 · 입력 형 · 출력 형을 바꾸는 것도 깨는 변경으로 든다(Microsoft Learn "Versioning in Durable Functions").
- 어긋나는 까닭은 둘이다(같은 문서).
  - 돌고 있는 실행이 쓰는 워크플로 코드를 고쳤다.
  - 코드 안에 본래 비결정인 갈래가 있다. 시계나 난수로 갈리는 `if`가 대표다.
- 그래서 워크플로 코드에서는 다음을 직접 하지 않는다(Temporal 문서 "Workflow logic requirements"(Java) · Microsoft Learn "Durable orchestrator code constraints").
  - 시스템 시계 읽기, 시드 없는 난수, `UUID.randomUUID()`.
  - 네트워크 · DB · 파일 같은 I/O. 바깥에 닿는 일은 액티비티로 보낸다.
  - 언어의 스레드와 `Thread.sleep`. 엔진이 주는 비동기 · 타이머를 쓴다.
  - 바뀔 수 있는 전역 변수와 설정 읽기. 설정이 바뀌면 실행의 길이 달라진다.
- 엔진은 대신 쓸 것을 준다. 결과를 이력에 적어 두거나(액티비티, `sideEffect`), 이력에서 결정적으로 끌어낸다(워크플로의 현재 시각, 엔진이 준 난수)(Temporal 문서 "Intrinsic non-deterministic logic"). Java SDK의 `Workflow.currentTimeMillis()`는 마지막 워크플로 태스크의 시각을 돌려준다.
- 제약은 워크플로 코드에만 걸린다. 액티비티는 재실행되지 않으므로 무엇이든 해도 된다. 대신 4절의 값(한 번 넘게 돈다)을 치른다.
- 이 제약은 Temporal만의 것이 아니다. Azure 문서는 오케스트레이터가 이벤트 소싱으로 상태를 지키므로 결정적이어야 한다고 적고, DBOS 문서도 워크플로 메서드가 같은 입력에 같은 걸음을 같은 차례로 불러야 한다고 적는다. Burckhardt 외 2021은 재실행 방식이 원래의 실행과 같게 동작함을 **결정적인 오케스트레이션에 대해** 증명한다(6.3절).

### 6. 실험: 돌던 실행이 있는데 코드를 바꾼다

옛 정의는 `reserve → 20초 타이머 → charge → ship`이다. 타이머를 기다리는 동안 워커를 죽이고, 맨 앞에 사기 검사를 끼운 새 정의로 워커를 띄웠다.

```java
    public static class OrderTimerV2 implements OrderWorkflow {   // 맨 앞에 사기 검사를 끼워 넣었다
        @Override
        public String run(String orderId) {
            OrderActivities act = activities();
            String checked = act.checkFraud(orderId);
            String reserved = act.reserve(orderId);
            Workflow.sleep(Duration.ofSeconds(20));
```

```java
    public static class OrderTimerV3 implements OrderWorkflow {   // 같은 변경을 판 표시 뒤에 넣었다
        @Override
        public String run(String orderId) {
            OrderActivities act = activities();
            int version = Workflow.getVersion("fraud-check", Workflow.DEFAULT_VERSION, 1);
            String checked = version == Workflow.DEFAULT_VERSION ? "no-check" : act.checkFraud(orderId);
            String reserved = act.reserve(orderId);
```

(실험, 3절과 같은 환경, 2026-12-31. 긴 오류 글은 줄을 나눠 적었고 `…` 자리는 줄였다. `←` 뒤는 덧붙인 풀이다)

```text
== [B-2] 맨 앞에 checkFraud 를 끼워 넣은 정의로 워커를 띄운다. 30초 기다린다
 11 TIMER_STARTED 20s
 12 TIMER_FIRED
 13 WORKFLOW_TASK_SCHEDULED
 14 WORKFLOW_TASK_STARTED
 15 WORKFLOW_TASK_FAILED WORKFLOW_TASK_FAILED_CAUSE_NON_DETERMINISTIC_ERROR | [TMPRL1100] Failure handling event 5
    of type 'EVENT_TYPE_ACTIVITY_TASK_SCHEDULED' during replay. [TMPRL1100] Command COMMAND_TYPE_SCHEDULE_ACTIVITY_TASK
    doesn't match event EVENT_TYPE_ACTIVITY_TASK_SCHEDULED with EventId=5 on check activityType with an expected value
    'name: "CheckFraud" ' and an actual value 'name: "Reserve" '. …
  HistoryLength         15
  Running    order-d1        OrderWorkflow  36 seconds ago
--- 장부
reserve order=order-d1 key=order-d1/52affcaa-8e60-3f39-91e4-d5d204b41f20 by=워커-v1 attempt=1
== [B-3] 같은 변경을 getVersion 뒤에 둔 정의로 워커를 띄운다
결과: no-check,reserve-ok,charge-ok,ship-ok                  ← 멈춰 있던 order-d1
결과: checkFraud-ok,reserve-ok,charge-ok,ship-ok            ← 새로 시작한 order-d2
--- order-d2 의 이력 앞머리
  5 MARKER_RECORDED Version
  6 ACTIVITY_TASK_SCHEDULED CheckFraud
== [B-4] 받아 둔 이력을 워커 없이 정의에 다시 먹인다 (WorkflowReplayer)
(타이머를 기다리던 때의 이력)
재실행 timer-v1 × 1번 (사건 11개): 통과 1, 실패 0, …
재실행 timer-v2 × 1번 (사건 11개): 통과 0, 실패 1, …
  첫 오류: [TMPRL1100] Failure handling event 5 of type 'EVENT_TYPE_ACTIVITY_TASK_SCHEDULED' during replay. …
재실행 timer-v3 × 1번 (사건 11개): 통과 1, 실패 0, …
재실행 timer-30s × 1번 (사건 11개): 통과 1, 실패 0, …          ← 타이머만 30초로
재실행 timer-noship × 1번 (사건 11개): 통과 1, 실패 0, …       ← 타이머 뒤의 ship 을 지움
(끝난 뒤의 이력)
재실행 timer-30s × 1번 (사건 31개): 통과 1, 실패 0, …
재실행 timer-noship × 1번 (사건 31개): 통과 0, 실패 1, …
  첫 오류: [TMPRL1100] Failure handling event 25 of type 'EVENT_TYPE_ACTIVITY_TASK_SCHEDULED' during replay. …
== [B-5] 워크플로 코드 안의 동전 던지기
재실행 coin-bad × 200번 (사건 17개): 통과 104, 실패 96, …
재실행 coin-good × 200번 (사건 17개): 통과 200, 실패 0, …
```

- **실행은 실패하지 않고 멈췄다**(B-2). 타이머가 울리자 새 워커가 이력을 재실행했고, 첫 명령이 `CheckFraud` 예약인데 이력의 5번은 `Reserve` 예약이었다. 워크플로 태스크가 실패했고 실행은 `Running`으로 남았다. 결제도 배송도 일어나지 않았다. 워커의 로그에는 같은 태스크의 2번째 · 3번째 시도가 찍혔다. 워크플로 태스크의 실패는 엔진이 백오프를 두고 다시 시도하고, 실행은 태스크가 성공하거나 사람이 종료하거나 실행 타임아웃(기본은 없음)에 닿을 때까지 열려 있다(Temporal 문서 "Tasks" · "Retry Policies").
- **멈춘 실행은 잃은 것이 아니다**(B-3). 판 표시를 넣은 정의로 워커를 바꾸자 같은 실행이 이어져 끝났다. `getVersion`은 재실행 중인 이력에 표시가 없으면 기본 판을 돌려줘 옛 길로 가고, 새 실행에서는 이력에 `MarkerRecorded`를 남기고 새 길로 간다.
- **배포 전에 알 수 있다**(B-4). 운영에서 받아 둔 이력을 새 코드에 먹여 보는 재실행 테스트는 서버도 워커도 없이 같은 오류를 냈다.
- **어긋남은 이력에 이미 적힌 자리에서만 난다**(B-4). 타이머의 길이만 바꾼 정의는 두 이력 모두 통과했다. 타이머 뒤의 `ship`을 지운 정의는 타이머를 기다리던 이력은 통과하고, `ship`을 이미 예약한 끝난 이력에서는 실패했다. 같은 변경이 어떤 실행은 깨고 어떤 실행은 그냥 지나간다.
- **본래 비결정인 코드는 가끔만 걸린다**(B-5). 워크플로 코드에서 `ThreadLocalRandom`으로 갈래를 고른 정의는 실제 실행에서 문제없이 끝났다. 그 이력을 200번 재실행하자 96번이 어긋났다(다시 돌린 200번씩에서는 92번과 106번). 엔진이 준 난수(`Workflow.newRandom()`)로 바꾼 정의는 200번 모두 맞았다. 캐시 덕에 재실행 없이 끝나는 실행이 많으므로 이런 결함은 워커가 재시작하거나 실행이 캐시에서 밀려난 뒤에야 드러난다.

### 7. 판을 다루는 법 — 패치, 워커 고정, 새 실행으로 넘기기

워크플로는 며칠, 몇 달을 돈다. 그 사이 코드는 여러 번 배포된다. 길은 셋이다.

| 방법 | 하는 일 | 치르는 값 |
|---|---|---|
| 패치(`getVersion` · `patched`) | 코드 안에 옛 길과 새 길을 함께 둔다 | 갈래가 쌓인다. 옛 실행이 다 끝나고 보존 기간이 지난 뒤에야 지울 수 있다 |
| 워커 버전 고정(Worker Versioning) | 실행을 시작한 빌드의 워커에 묶는다 | 옛 빌드의 워커를 실행이 끝날 때까지 띄워 둔다 |
| 새 실행으로 넘기기(continue-as-new) | 상태를 인자로 넘겨 새 이력으로 시작한다 | 넘기는 자리에서 상태를 인자로 추려야 한다 |

- Temporal 문서는 워커 버전 고정을 권한다. 워크플로 타입마다 한 빌드에서 끝나게 하는 *Pinned*와 새 빌드로 옮겨 가는 *Auto-Upgrade*를 고르고, 뒤의 것은 패치로 재실행 안전을 직접 지켜야 한다(Temporal 문서 "Worker Versioning").
- Azure Durable Functions도 같은 문제를 비슷한 길로 푼다. 문서는 오케스트레이션 버전 관리, 나란히 배포(side-by-side), 돌던 인스턴스를 모두 멈추기 셋을 견준다(Microsoft Learn "Versioning in Durable Functions").
- 오래 도는 워크플로는 배포 주기에 맞춰 주기적으로 continue-as-new를 하면 살아 있는 판의 수가 줄어든다(Temporal 문서 "Continue-As-New"). 다만 Pinned로 고정한 워크플로는 기본으로 continue-as-new 사슬에서도 판을 물려받으므로, 새 실행도 옛 빌드에서 돈다(Temporal 문서 "Worker Versioning").

### 8. 이력은 끝없이 자랄 수 없다 — 한도와 continue-as-new

(실험, 3절과 같은 환경, 2026-12-31. C-1의 표는 실행마다의 출력을 모은 것이고, 재실행 시간은 받아 둔 이력을 `WorkflowReplayer`로 20번 데운 뒤 20번 돌린 평균을 두 번 잰 값이다)

```text
== [C-1] 액티비티를 N 번 부르는 워크플로: 이력의 사건 수와, 그 이력을 처음부터 재실행하는 시간
      N | 이력의 사건 수 | 재실행 한 번
     10 |             65 |   11 ~ 12 ms
    100 |            605 |   21 ms
  1,000 |          6,005 |   58 ~ 59 ms
  5,000 |         30,005 |  190 ~ 203 ms
== [C-2] 9,000 번을 한 실행으로
실패: WorkflowFailedException | Workflow history count exceeds limit.
  (427초)
loop-9000-r1: 사건 51201개
51200 WORKFLOW_TASK_SCHEDULED
51201 WORKFLOW_EXECUTION_TERMINATED
== [C-3] 9,000 번을 1,000 번마다 continue-as-new 로 끊어서
결과: 9000
  (451초)
      1   Completed loop-9000c-r1
      8   ContinuedAsNew loop-9000c-r1
loop-9000c-r1: 사건 6005개
```

- **사건 수는 6N + 5였다**(C-1). 액티비티 한 번에 액티비티의 사건 셋과 워크플로 태스크의 사건 셋이 붙는다. 걸음을 잘게 자를수록 이력이 빨리 큰다.
- **재실행의 값은 이력의 길이를 따라 는다**(C-1). 사건 6,005개에서 30,005개로 다섯 배가 되자 재실행은 세 배 남짓 걸렸다. 이 시간은 메모리에 있는 이력을 다시 돌리는 것만 잰 값이다. 서버에서 이력을 받아 오는 시간은 들어 있지 않다. 평소에는 캐시가 재실행을 건너뛰게 하므로(2절), 이 값은 워커를 재시작한 직후에 한꺼번에 치른다.
- **한도를 넘은 실행은 엔진이 종료한다**(C-2). Temporal은 한 실행의 이력을 사건 51,200개 또는 50 MB로 제한하고 10,240개 · 10 MB부터 경고한다(Temporal 문서 "Workflow Execution limits"). 실험에서는 액티비티 8,533개가 끝난 뒤 51,201번째 사건이 `WORKFLOW_EXECUTION_TERMINATED`였다. 서버 로그에는 사건 10,241개부터 `history count exceeds warn limit.`이 찍혔다. 그때까지 낸 효과는 남고 워크플로는 결과 없이 닫혔다.
- **continue-as-new는 이력을 끊는다**(C-3). 상태를 인자로 넘겨 새 실행을 시작한다. 새 실행은 워크플로 ID가 같고 실행 ID가 다르며 자기 이력을 새로 쌓는다(Temporal 문서 "Continue-As-New"). 실험에서는 실행 아홉 개가 사슬로 이어졌고 마지막 실행의 이력은 6,005개였다. 이어 가려고 넘긴 상태는 "몇 번째까지 했나"다.
- 한도는 엔진마다 있다. AWS Step Functions의 Standard 워크플로는 실행 하나의 이력이 사건 25,000개에 닿으면 그 실행이 실패한다(AWS 문서 "Step Functions service quotas"). Burckhardt 외 2021도 걸음이 아주 많은 워크플로는 하위 오케스트레이션으로 나누거나 continue-as-new를 써서 한 번에 재실행할 이력을 작게 하라고 적는다(3.5절).

### 9. 엔진의 갈래 — 코드로 쓰는가, 선언으로 쓰는가

| 엔진 | 흐름을 적는 꼴 | 진행을 두는 곳 | 흐름 코드의 결정성 |
|---|---|---|---|
| Temporal | 일반 언어의 코드 | 엔진 서버의 이력 | 필요(재실행) |
| Azure Durable Functions | 일반 언어의 코드 | 덧붙이기만 하는 실행 이력 | 필요(재실행) |
| AWS Lambda durable functions | 일반 언어의 코드 | 체크포인트 | 필요(재실행 — 끝난 체크포인트를 건너뛴다) |
| DBOS | 일반 언어의 코드(라이브러리) | 애플리케이션의 PostgreSQL | 필요 |
| AWS Step Functions | JSON 상태 기계(Amazon States Language) | 서비스의 실행 이력 | 해당 없음(코드를 재실행하지 않는다) |

- 선언형은 흐름이 데이터라서 재실행할 코드가 없다. 결정성 제약이 없는 대신 흐름을 일반 언어로 쓰지 못한다. Step Functions의 Standard 워크플로는 1년까지 돌고, 재시도를 따로 적지 않는 한 태스크와 상태를 한 번 넘게 돌리지 않는 exactly-once 모델이다. Express는 5분까지이고 at-least-once 모델이다. 같은 문서의 표는 Express를 다시 갈라 비동기는 at-least-once, 결과를 기다리는 동기는 at-most-once로 적는다. 문서는 멱등하지 않은 일(결제 등)의 조율에는 앞의 것이, 멱등한 일에는 뒤의 것이 맞다고 적는다(AWS 문서 "Choosing workflow type in Step Functions").
- AWS 문서는 Lambda durable functions가 재실행 기반의 실행 모델이라 걸음의 이름이나 동작을 재실행을 깨는 쪽으로 바꾸면, 돌던 실행이 이어 가지 못하거나 틀린 결과를 낼 수 있다고 적는다("Best practices for Lambda durable functions"). 걸음 밖의 코드가 결정적이어야 한다는 요구는 SDK 안내서에 있다("Determinism during replay"). Restate도 함수가 죽으면 저널을 재실행해 끝난 걸음을 건너뛴다고 적는다(Restate 문서 "Key concepts").
- 표의 "필요"는 문서가 그렇게 요구한다는 뜻이다. 엔진마다 어긋남을 알아채는 정도와 오류의 꼴은 다르다. 이 글에서 돌려 본 것은 Temporal뿐이다.
- 워크플로 엔진이라는 이름을 함께 쓰는 데이터 파이프라인의 DAG 스케줄러는 다른 물음을 푼다. 그쪽은 "어느 데이터 구간을 언제 돌리나"가 중심이고, 이쪽은 "실행 하나가 죽어도 이력으로 이어 가나"가 중심이다.

## 쓰이는 자료구조·알고리즘

- **덧붙이기만 하는 로그 + 폴드** — 이력에서 상태를 되살리는 것은 이벤트 소싱의 "이벤트를 접어 상태를 얻는다"와 같은 꼴이다. 다만 접는 함수가 워크플로 코드 자체다. [22-event-sourcing](../22-event-sourcing/2-summary.md)
- **상태 기계** — 23번의 사가 표가 하던 일. 지속 실행에서는 "이력의 어디까지 맞췄나"가 상태다. [domain-modeling/11-state-machines-in-domain](../../domain-modeling/11-state-machines-in-domain/2-summary.md)
- **메모이제이션** — 재실행에서 끝난 걸음은 다시 계산하지 않고 적어 둔 결과를 돌려준다. 열쇠는 이력에서의 자리다. [algorithm/21-dp-basics](../../algorithm/21-dp-basics/2-summary.md)
- **멱등 키** — 실행 ID와 액티비티 ID로 만든다. [api-design/05-idempotency-keys](../../api-design/05-idempotency-keys/2-summary.md) · [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md)
- **지수 백오프** — 액티비티와 워크플로 태스크의 재시도 간격. [reliability/06-retry-backoff-jitter](../../reliability/06-retry-backoff-jitter/2-summary.md)
- **태스크 큐** — 워커가 일감을 가져가는 자리. [17-queues-logs-and-delivery-semantics](../17-queues-logs-and-delivery-semantics/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 엔진을 쓸지 고른다

| 상황 | 먼저 볼 것 | 까닭 |
|---|---|---|
| 걸음이 두셋이고 분 안에 끝난다 | 사가 표를 손으로(23번) | 엔진의 운영과 결정성 제약이 얻는 것보다 크다 |
| 걸음이 많고 갈래 · 기다림 · 사람의 승인이 섞인다 | 지속 실행 엔진 | `step` 값과 갈래를 손으로 늘리는 값이 커진다 |
| 며칠 뒤에 이어지는 일(구독 갱신, 유예 기간) | 지속 실행 엔진의 타이머 | 기다림이 이력에 남고 워커가 내려가도 이어진다 |
| 정해진 시각에 한 번씩 도는 배치 | 스케줄러(reliability/30) | 푸는 문제가 "언제 시작하나"다 |
| 큰 데이터를 청크로 처리하다 이어 가기 | 배치의 체크포인트([reliability/31](../../reliability/31-batch-job-restart-and-checkpoint/2-summary.md)) | 걸음마다 이력 사건을 쌓으면 한도에 닿는다(8절) |

### 2. 워크플로와 액티비티로 가른다

1. 바깥에 닿는 일과 비결정인 일은 모두 액티비티로 보낸다. 워크플로 코드에는 차례 · 갈래 · 기다림만 남긴다.
2. 액티비티 하나는 "다시 돌아도 되는 단위"로 자른다. 세 가지 효과를 한 액티비티에 넣으면 셋째에서 실패했을 때 셋이 다시 돈다. 잘게 자르면 이력이 커진다. 둘을 저울질한다(Temporal 문서 "Activity Definition").
3. 액티비티의 결과는 "그때 본 것"이다. 재고가 있다는 답은 예약이 아니다. 재실행은 그 답을 그대로 다시 주지만 그 사이 재고는 팔렸을 수 있다(Microsoft Learn "Durable Orchestrations Overview"). 확인과 차감은 상대 서비스가 한 번에 하게 한다.
4. 보상은 여전히 내가 짠다. 엔진은 상태와 재시도를 맡을 뿐 무엇을 되돌릴지는 모른다(15번).

### 3. 액티비티를 멱등하게

아래는 실험 A-3에서 쓴 액티비티의 일부다.

```java
            ActivityInfo info = Activity.getExecutionContext().getInfo();
            String key = info.getWorkflowId() + "/" + info.getActivityId();
```

- 이 키를 상대 서비스의 멱등 키로 넘긴다. 같은 액티비티의 재시도는 같은 키를 쓴다. 실무에서는 워크플로 ID 자리에 Run ID를 넣는다(까닭은 동작·원리 4절).
- 재시도 정책에 끝을 둔다. 최대 시도 횟수나 전체 시한을 넘긴 실패는 워크플로 코드에 액티비티 실패로 올라오고, 거기서 보상으로 넘어간다(Temporal 문서 "What is Durable Execution?").

### 4. 코드를 바꾸기 전에 — 재실행 테스트

아래는 실험 B-4에서 돌린 코드의 뼈대다.

```java
                WorkflowExecutionHistory history = WorkflowExecutionHistory.fromJson(Files.readString(Path.of(args[1])));
```

```java
                        WorkflowReplayer.replayWorkflowExecution(history, definition);
```

1. 운영에서 돌고 있는 실행과 최근에 끝난 실행의 이력을 받아 둔다.
2. 빌드에서 새 워크플로 코드에 그 이력을 재실행한다. 어긋나면 빌드를 깬다.
3. 어긋나면 셋 가운데 고른다. 패치를 넣는다, 워커 버전을 고정해 옛 실행은 옛 빌드에서 끝낸다, 옛 실행이 다 끝난 뒤에 배포한다.
4. 이 테스트는 받아 둔 이력이 지나간 길만 본다. 아직 아무 실행도 가지 않은 갈래의 어긋남은 못 잡는다.

### 5. 돌려 본다

이 PC에서 돌린 명령이다. Docker 없이 CLI 하나로 개발 서버가 뜬다(실험은 포트만 바꿨다).

```bash
temporal server start-dev --headless               # 메모리에 저장하는 개발 서버
temporal workflow list                             # 실행의 목록과 상태
temporal workflow describe --workflow-id order-d1  # 이력의 길이, 대기 중인 액티비티
temporal workflow show --workflow-id order-d1      # 이력의 사건을 차례로
```

## 장애 시나리오와 대처

### 1. 배포한 뒤 돌던 워크플로가 조용히 멈췄다

- **현상**: 새 판을 배포한 뒤 며칠 전에 시작한 주문들이 진행되지 않는다. 새로 시작한 주문은 잘 끝난다.
- **보이는 형태**: 실행의 상태는 `Running` 그대로다. 이력의 끝에 `WorkflowTaskFailed`(원인 `NON_DETERMINISTIC_ERROR`)가 있고, 워커 로그에 `[TMPRL1100] … doesn't match event …`가 되풀이된다(실험 B-2). 실패한 실행 수는 늘지 않는다.
- **원인**: 워크플로 코드에 걸음을 더하거나 빼거나 차례를 바꿨다. 옛 이력을 재실행한 새 코드의 명령이 이력과 어긋난다.
- **대처**: 옛 코드로 되돌리거나 패치를 넣은 판을 배포하면 멈춘 실행이 이어진다(실험 B-3). 다음부터는 재실행 테스트를 빌드에 넣는다(적용 4). 실패 수가 아니라 "오래 열린 채 진행이 없는 실행"과 워크플로 태스크 실패를 알람으로 본다.

### 2. 결제가 두 번 나갔다

- **현상**: 같은 주문에 승인이 두 건이다. 워크플로 이력에는 결제 액티비티가 한 번뿐이다.
- **보이는 형태**: 이력의 `ActivityTaskStarted`에 `attempt=2`가 있다(실험 A-2). 워커가 그 시각에 재시작했거나 액티비티가 시작-종료 타임아웃을 넘겼다.
- **원인**: 액티비티가 효과를 낸 뒤 완료를 알리기 전에 죽었다. 엔진은 완료를 모르므로 다시 시도했고, 액티비티가 멱등하지 않았다.
- **대처**: 실행 ID와 액티비티 ID로 만든 멱등 키를 상대 서비스에 넘긴다(적용 3). 느린 상대를 부르는 액티비티의 타임아웃이 짧으면 "아직 도는 중인데 다시 시도"가 생기므로 타임아웃을 상대의 응답 시간에 맞춘다([reliability/05](../../reliability/05-timeouts-and-deadline-propagation/2-summary.md)).

### 3. 오래 돌던 워크플로가 갑자기 종료됐다

- **현상**: 기기마다 워크플로 하나를 두고 5분마다 상태를 확인하는 루프를 돌렸다. 보름 남짓 지나자 오래된 기기부터 차례로 `Terminated`가 된다.
- **보이는 형태**: 기다리던 클라이언트에는 `Workflow history count exceeds limit.`이 돌아오고, 이력의 마지막 사건이 `WorkflowExecutionTerminated`다(실험 C-2). 서버 로그에는 그보다 한참 전부터 `history count exceeds warn limit.`이 찍혀 있었다.
- **원인**: 한 실행의 이력에는 한도가 있다(8절 — 사건 51,200개). 끝나지 않는 루프가 한 실행 안에서 걸음을 쌓았다. 한 바퀴에 액티비티 하나와 타이머 하나면 액티비티 쪽 사건 여섯(8절)과 타이머 쪽 사건 다섯(시작 · 울림과 워크플로 태스크의 셋)이 붙는다. 5분마다 한 바퀴면 하루 288 × 11 = 3,168개이고, 16일쯤에 51,200개를 넘는다.
- **대처**: 루프의 정해진 자리에서 continue-as-new로 넘긴다. 엔진이 "넘길 때가 됐다"고 알려 주는 값을 본다(Temporal 문서 "Continue-As-New"). 걸음이 많은 부분은 자식 워크플로로 나눈다. 이력의 길이를 지표로 걸어 경고 선에서 알람을 받는다.

### 4. 가끔만 나는 비결정 오류

- **현상**: 같은 코드가 몇 주를 잘 돌다가 워커를 재시작한 날 일부 실행만 멈춘다.
- **보이는 형태**: 장애 1과 같은 `NON_DETERMINISTIC_ERROR`인데 최근 배포에 워크플로 코드의 변경이 없다.
- **원인**: 워크플로 코드가 시계 · 난수 · 설정 값 · 순서가 정해지지 않은 컬렉션의 순회로 갈래를 골랐다. 캐시가 살아 있는 동안은 재실행이 없어 드러나지 않았다(실험 B-5: 실제 실행은 통과, 재실행은 200번 가운데 96번 실패).
- **대처**: 갈래를 정하는 값은 엔진이 준 것(워크플로 시각 · 엔진의 난수 · 액티비티의 결과)에서만 얻는다. 끝난 실행의 이력을 여러 번 재실행하는 테스트를 둔다. 한 번의 재실행은 운 좋게 통과할 수 있다.

### 5. 고쳐지지 않는 실패를 끝없이 다시 시도한다

- **현상**: 잘못된 입력을 받은 액티비티가 며칠째 다시 시도되고 있다. 상대 서비스에는 같은 실패 요청이 쌓인다.
- **보이는 형태**: 실행은 `Running`, 대기 중인 액티비티의 시도 횟수가 수천이다. 워크플로 코드에는 오류가 올라오지 않아 보상도 돌지 않는다.
- **원인**: Temporal의 기본 재시도 정책은 최대 시도 횟수가 무한이다(4절). 다시 해도 낫지 않는 실패를 일시적인 실패처럼 다뤘다. Temporal 문서는 실패를 셋으로 가른다. 다시 하면 낫는 것, 무엇인가 바뀌어야 낫는 것, 실패가 아니라 업무의 부정적 결과인 것이다("What is Durable Execution?").
- **대처**: 다시 해도 소용없는 오류는 재시도하지 않는 오류로 던진다. 최대 시도 횟수나 전체 시한을 둔다. 간격을 벌려 이미 힘든 상대에 부하를 더하지 않는다([reliability/06](../../reliability/06-retry-backoff-jitter/2-summary.md)).

## 핵심 문장

- 지속 실행은 "어느 걸음인가"를 저장하지 않고 "무슨 일이 일어났나"를 이력에 쌓는다. 죽으면 코드를 처음부터 재실행하고, 이력에 있는 걸음은 적힌 결과로 넘긴다.
- 그 값이 결정성이다. 워크플로 코드는 같은 입력과 이력에 같은 명령을 같은 차례로 내야 하고, 시계 · 난수 · I/O는 엔진이 준 것이나 액티비티를 거친다.
- 액티비티는 at-least-once다. 효과를 낸 뒤 완료를 알리기 전에 죽으면 다시 돈다. 이력에는 한 번으로 보여도 그렇다. 멱등 키가 필요하다.
- 코드를 바꾸면 돌던 실행이 실패가 아니라 멈춤으로 나타난다. 패치 · 워커 버전 고정 · 새 실행으로 넘기기로 다루고, 받아 둔 이력의 재실행 테스트로 배포 전에 잡는다.
- 이력에는 한도가 있다. 끝나지 않는 워크플로는 continue-as-new로 이력을 끊는다.
- 엔진은 상태 · 재시도 · 타이머를 맡는다. 보상을 무엇으로 할지, 걸음을 멱등하게 할지는 여전히 애플리케이션의 몫이다.

## 관련 주제·근거

- 선행
  - [15-saga](../15-saga/2-summary.md) — 보상과 사가의 상태 기계
  - [23-orchestration-vs-choreography](../23-orchestration-vs-choreography/2-summary.md) — "조정자는 영속 상태 기계다", 손으로 짠 사가 표와 복구
  - [reliability/30-scheduler-and-cron-ha](../../reliability/30-scheduler-and-cron-ha/2-summary.md) — 언제 시작하나, 중복 실행 방지
- 후속·연결
  - [22-event-sourcing](../22-event-sourcing/2-summary.md) — 이벤트를 접어 상태를 얻는다 · [16-outbox-and-dual-write](../16-outbox-and-dual-write/2-summary.md)
  - [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md) · [api-design/05-idempotency-keys](../../api-design/05-idempotency-keys/2-summary.md) — 멱등 키
  - [reliability/31-batch-job-restart-and-checkpoint](../../reliability/31-batch-job-restart-and-checkpoint/2-summary.md) — 배치의 체크포인트와 재시작
  - [39-verifying-distributed-systems](../39-verifying-distributed-systems/2-summary.md) — 결정적 시뮬레이션(같은 입력에 같은 실행) · [testing/10-testing-time-and-concurrency](../../testing/10-testing-time-and-concurrency/2-summary.md)
- 논문
  - Burckhardt, Gillum, Justo, Kallas, McMahon, Meiklejohn, "Durable Functions: Semantics for Stateful Serverless", Proc. ACM Program. Lang. 5(OOPSLA), Article 133, 2021 — 1절 C1 · 2.3절(워크플로를 짜는 네 길) · 3.1절(액티비티의 재시도) · 3.5절(바른 쓰기) · 6절(재실행 모델과 증명) <https://www.microsoft.com/en-us/research/uploads/prod/2021/10/DF-Semantics-Final.pdf>
- 공식 문서(2026-12-31에 받아 확인)
  - Temporal 문서(temporalio/documentation main 가지, 2026-12-30 커밋 2e888d2) — "What is Durable Execution?" · "Workflow Definition"(Deterministic constraints · Versioning) · "Tasks" · "Events and Event History" · "Workflow Execution limits" · "Sticky Execution" · "Timers and Start Delays" · "Activity Definition"(Idempotency) · "Retry Policies" · "Continue-As-New" · "Worker Versioning" · Java "Workflow logic requirements" · Java "Versioning" <https://docs.temporal.io/durable-execution> · <https://docs.temporal.io/workflow-definition>
  - Microsoft Learn "Durable Orchestrations Overview" · "Durable orchestrator code constraints"(2026-10-12 판) · "Versioning in Durable Functions" <https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-orchestrations> · <https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-code-constraints> · <https://learn.microsoft.com/en-us/azure/durable-task/durable-functions/durable-functions-versioning>
  - AWS Lambda 개발자 안내서 "Lambda durable functions" <https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html>
  - AWS Step Functions 개발자 안내서 "Choosing workflow type in Step Functions" · "Step Functions service quotas" <https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html> · <https://docs.aws.amazon.com/step-functions/latest/dg/service-quotas.html>
  - AWS Lambda 개발자 안내서 "Best practices for Lambda durable functions" <https://docs.aws.amazon.com/lambda/latest/dg/durable-best-practices.html> · AWS Durable Execution SDK 개발자 안내서 "Determinism during replay" <https://docs.aws.amazon.com/durable-execution/patterns/best-practices/determinism/>
  - DBOS 문서 "DBOS Architecture" · Java 워크플로 안내의 Determinism 절 <https://docs.dbos.dev/architecture> · <https://docs.dbos.dev/java/tutorials/workflow-tutorial>
  - Restate 문서 "Key concepts"(Durable Execution) <https://docs.restate.dev/foundations/key-concepts>
  - 판: Temporal CLI v1.11.0(2026-12-17 게시, Server 1.33.0 포함) · Temporal Java SDK 1.42.0(2026-12-08 게시) — GitHub 릴리스 API로 확인 <https://github.com/temporalio/cli/releases/tag/v1.11.0>
  - 액티비티 ID를 만드는 법: temporalio/sdk-java v1.42.0 `WorkflowStateMachines.java`의 `randomUUID()`(Run ID와 차례 번호에서) · temporalio/sdk-go `internal/internal_event_handlers.go`(차례 번호) <https://github.com/temporalio/sdk-java/blob/v1.42.0/temporal-sdk/src/main/java/io/temporal/internal/statemachines/WorkflowStateMachines.java> · <https://github.com/temporalio/sdk-go/blob/main/internal/internal_event_handlers.go>
- 실험 목록
  - `Durable.java` 한 파일 + 셸 스크립트 셋(Temporal CLI 1.11.0의 개발 서버 · Java SDK 1.42.0 · Java 21.0.5 Temurin · Linux 7.0, 2026-12-31)
  - [A] 액티비티 도중 워커를 `Runtime.halt`로 죽임: 효과 전(A-1) · 효과 뒤 완료 보고 전(A-2) · 멱등 키(A-3). 두 번 돌려 장부와 이력의 꼴이 같았다(본문은 둘째 실행)
  - [B] 타이머 대기 중 워커를 `kill -9` 하고 정의를 바꿈: 비결정 오류로 멈춤(B-2) · `getVersion`으로 이어 감(B-3) · `WorkflowReplayer`(B-4) · 난수 갈래의 재실행 200번(B-5). B-1 ~ B-4는 세 번 돌려 같았고 B-5의 통과 수는 돌릴 때마다 달랐다. B-4의 `timer-30s` · `timer-noship`과 타이머 뒤의 두 걸음을 맞바꾼 정의(기다리던 이력은 통과, 끝난 이력은 실패)는 같은 이력으로 따로 돌렸다
  - [C] 액티비티를 N번 부르는 워크플로: N = 10 · 100 · 1,000 · 5,000의 사건 수와 재실행 시간(C-1) · 9,000번을 한 실행으로 돌려 한도에서 종료(C-2, 427초) · 1,000번마다 continue-as-new(C-3, 451초). C-2와 C-3은 한 번씩 돌렸다. 종료된 실행의 이력(사건 51,201개)의 재실행 시간은 재지 못했다
  - 돌리지 않은 것: Azure Durable Functions · AWS Lambda durable functions · Step Functions · DBOS · Restate(문서로만 확인). 워커 버전 고정과 Temporal의 운영용 저장소(개발 서버는 메모리 저장이다)
