# 동기 호출을 재시도할까 — 등급별 재시도, 멱등 키, 간격과 예산

실패하거나 타임아웃된 동기 호출을 다시 보낼지, 다시 보낸다면 어떻게 보낼지 정하는 물음이다.\
재시도할지는 [중요도 등급](01-criticality.md)의 줄이 정한다.\
재시도하는 호출은 모두 백오프와 지터, 상한과 예산의 줄을 함께 따른다.\
여러 층으로 이어지면 "한 층에서만 재시도" 줄과 [동기 호출의 타임아웃](02-sync-timeouts.md)의 "구간마다 나눈다" 줄도 따른다.\
측정 조건은 [동기 호출의 타임아웃](02-sync-timeouts.md)의 "근거와 측정 조건"이다.

> **멱등 키(idempotency key)** — 부르는 쪽이 요청마다 만들어 싣는 식별자. 불린 쪽은 같은 키를 같은 요청으로 본다.\
> 예: 결제 요청에 `Idempotency-Key: 7f3a…`를 실어 보내고, 타임아웃 뒤 같은 키로 다시 보내면 결제는 한 번만 일어난다.

> **백오프(backoff) / 지터(jitter)** — 백오프는 다시 시도할 때마다 기다리는 간격을 늘리는 것, 지터는 그 간격에 무작위 값을 섞는 것.\
> 예: 100ms → 200ms → 400ms로 늘리되, 매번 0\~그 값 사이에서 무작위로 고른다.

> **재시도 예산(retry budget)** — 요청 하나가 아니라 부르는 쪽 프로세스 전체의 재시도에 두는 상한.\
> 예: "재시도는 보낸 호출의 10%까지" — 장애가 길어지면 예산이 바닥나 재시도가 멈춘다.

> **서킷 브레이커(circuit breaker)** — 실패가 쌓이면 한동안 호출을 막고 바로 실패시킨 뒤, 몇 건만 흘려 회복을 확인하는 장치.\
> 예: 결제가 연달아 실패하면 30초 동안 결제 호출을 보내지 않고 바로 "결제 일시 중단"을 돌려준다.

## 상황별 선택 — 두 번 처리되면 틀리는 호출

### 상태를 바꾸는 호출인데 두 번 처리되면 틀린다 (등급과 상관없이)

- **상황**: 상태를 바꾸는 호출이고, [중요도 등급](01-criticality.md)의 "두 번 처리되면 틀리나"가 예다.
- **선택**: 부르는 쪽이 만든 멱등 키를 계약에 넣고, 재시도할 때는 같은 키를 싣는다.\
  불린 쪽은 키 기록과 변경을 한 트랜잭션으로 하고, 같은 키에는 처음과 같은 뜻의 응답을 돌려준다.
- **얻는 것**: 결과를 모르는 채 다시 보내도 두 번 처리되지 않는다.\
  이 호출이 멱등이 된다.\
  실측의 섞음에서 키가 없을 때 두 번 처리된 요청이, 키가 있으면 모두 0건이었다(넣은 섞음에서 정해진 값 — 결과 문서 2절).
- **내주는 것**: 불린 쪽이 키와 결과를 저장하고, 보관 기간을 정하고, 같은 키에 다른 내용이 온 경우를 처리한다.\
  키 기록이 변경과 함께 커밋되는 만큼 쓰기가 느려진다.\
  실측(장애 없이 40/s × 30s, 키를 끄고 켜고 번갈아 6회씩):
  - 층마다 자기 몫 시간의 p50이 짝마다 주문 +0.45\~+1.08ms, 재고 +0.23\~+1.03ms로 여섯 짝 모두 늘었다.
  - 차의 가운데값(+0.61·+0.51ms)이 조건 안의 변동(0.37·0.47ms)보다 컸다 — 재고는 0.51 대 0.47로 0.04ms 차이다.
  - 결제는 +0.10\~+0.68ms(가운데값 +0.27ms)로 늘어난 방향만 한결같았다.
  - 부른 쪽이 받는 응답 시간에서는 구분할 수 없었다(+0.5ms, 응답 시간의 단위가 1ms).
  - 실행 차례에 따라 차가 달랐고, 까닭은 확인하지 않았다.
- **근거**: 내 판단(2026-11-23 — 등급과 따로 묻는다) · 일반 지식: [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)("incorporate a unique caller-provided client request identifier into our API contract", 키 기록과 변경의 ACID, "semantically equivalent response"), [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry)("Consider whether the operation is idempotent. If so, it's inherently safe to retry") · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 얻는 것과 내주는 것 — 결과 문서 2절 · 아직 재지 않음 — 키 행이 쌓였을 때(보관 기간)의 쓰기 지연, 장애가 섞인 부하에서의 쓰기 지연.
- **확인한 날**: 2026-12-03

## 상황별 선택 — 등급마다

### 잃으면 안 된다 · 두 번 처리되면 틀려 멱등 키를 싣는다

- **상황**: 등급이 "잃으면 안 된다"이고, 두 번 처리되면 틀려 위 줄의 멱등 키를 싣는다.
- **선택**: 일시적 실패와 타임아웃에 정한 횟수까지 같은 키로 재시도한다.\
  다 써도 결과를 모르면 실패로 단정하지 않고 "확인 중"으로 둔다.\
  같은 키로 나중에 결과를 확인해 맞춘다(보정).
- **얻는 것**: 처리됐는데 실패로 보고해 다시 처리하거나, 처리되지 않았는데 성공으로 보는 일을 막는다.\
  실측의 섞음에서 결과 모름 400건을 같은 키로 다시 보내자 모두 한 번 처리로 모였고, 키 없이 다시 보내면 모두 두 번 처리됐다(넣은 섞음에서 정해진 값 — 결과 문서 3절).
- **내주는 것**: "확인 중" 상태와 그것을 나중에 확인하는 작업(보정 배치 등)을 만든다.\
  사용자는 결과를 바로 받지 못한다.\
  다시 보낸 요청 하나의 응답 시간은 p99 14\~24ms였다.
- **근거**: 일반 지식: 위 두 AWS 글(타임아웃의 부작용, 같은 키에 같은 뜻의 응답) · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 결과 문서 3절 · 아직 재지 않음 — "확인 중"이 맞춰지기까지의 시간과 보정 배치의 주기(이 실험은 다시 보내는 때를 실행 스크립트가 정해 재지 않았다), 다시 보낸 것도 결과 모름일 때.
- **확인한 날**: 2026-12-03

### 잃으면 안 된다 · 키가 없고, 두 번 처리돼도 틀리지 않는다 (그 자체로 멱등)

- **상황**: 등급이 "잃으면 안 된다"이고, 키가 없지만 그 호출이 그 자체로 멱등이다.
- **선택**: 일시적 실패와 타임아웃에 정한 횟수까지 재시도한다.\
  다 써도 결과를 모르면 실패로 단정하지 않고 "확인 중"으로 두고, 같은 요청을 나중에 다시 보내 맞춘다.
- **얻는 것**: 키를 저장하지 않고도 결과를 맞춘다.
- **내주는 것**: "확인 중" 상태와 나중에 다시 보내는 작업을 만든다.\
  사용자는 결과를 바로 받지 못한다.
- **근거**: 내 판단(2026-11-23 — 같은 요청을 나중에 다시 보내 맞춘다) · 일반 지식: [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry)("If so, it's inherently safe to retry") · 아직 재지 않음 — "확인 중"이 맞춰지기까지의 시간.
- **확인한 날**: 2026-12-03

### 잃으면 안 된다 · 두 번 처리되면 틀리는데 키를 실을 수 없다

- **상황**: 등급이 "잃으면 안 된다"이고, 두 번 처리되면 틀리는데 상대가 키를 받지 않는다.
- **선택**: 재시도하지 않는다.\
  결과를 모를 때 어떻게 맞출지는 정해 둔 답이 없다(상대가 외부 시스템이면 외부 연계 문서 — 아직 쓰지 않음).\
  따져 볼 것: 상대에게 결과를 조회할 방법이 있나 / 사람이 확인하는 절차로 둘 수 있나 / 상대가 키를 받게 바꿀 수 있나.
- **얻는 것**: 재시도로 두 번 처리되는 일이 생기지 않는다.\
  실측의 섞음에서 키 없이 재시도하면, 타임아웃으로 끊긴 첫 시도가 늦게 처리되고 재시도도 처리돼 그 요청은 모두 두 번 처리됐다(넣은 섞음에서 정해진 값 — 결과 문서 4절).
- **내주는 것**: 일시적 실패가 그대로 실패가 된다.\
  결과 모름을 맞추는 방법을 따로 정해야 한다.
- **근거**: 내 판단(2026-11-22 — "재시도는 멱등일 때만") · 일반 지식: [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry)("Consider whether the operation is idempotent") · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 결과 문서 4절 · 아직 재지 않음 — 실제 실패 분포에서 재시도하지 않아 실패로 남는 몫.
- **확인한 날**: 2026-12-03

### 다시 요청하면 된다 · 멱등이다 (그 자체로든 멱등 키로든)

- **상황**: 등급이 "다시 요청하면 된다"이고, 그 호출이 멱등이다.
- **선택**: 일시적 실패와 타임아웃에 정한 횟수까지 자동으로 재시도한다.\
  멱등이라 타임아웃으로 결과를 모르는 채 다시 보내도 틀리지 않는다.

  > **초안의 판단 — 확인하지 않았다** — 자동 재시도의 대상에 "타임아웃"을 넣은 것은 초안이 줄의 뜻(멱등이면 다시 보내도 틀리지 않는다)에서 빈 곳을 메운 것이다(2026-12-03). 아직 확인하지 않았다.
- **얻는 것**: 정한 횟수 안에 풀리는 일시적 실패와 타임아웃은 사용자에게 보이지 않는다.
- **내주는 것**: 재시도는 불린 쪽에 일을 더 시킨다 — 최대 시도를 늘린 만큼 불린 쪽이 받는 호출이 늘었다(넣은 섞음에서 정해진 값).\
  재시도로 늘어난 성공은 테일 레이턴시에 쌓인다.\
  실측(지수 백오프 100ms 시작·상한 1000ms, 시도마다 타임아웃 1000ms, 섞음의 일부 요청은 첫 시도에만 1500ms 지연):
  - 최대 시도 1·2·3·5에서 성공한 요청의 p90이 15\~18·117\~118·317\~318·1112ms였다.
  - p99는 22\~28·1116\~1117·1115\~1116·1521ms였다.
  - 이 계단(p90·p99가 서는 자리와 높이)은 넣은 섞음의 비율과 간격·타임아웃의 산수가 정한다.\
    예: 최대 5의 p99 1521ms ≈ 간격 100+200+400+800ms + 사슬 하나.
  - 잰 것은 그 위에 얹힌 사슬 하나의 시간이다(정상 사슬 p50 14\~16ms).
- **근거**: 내 판단(2026-11-23 — 정한 횟수까지 자동 재시도) · 일반 지식: [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)("retries are selfish"), [gRPC Retry](https://grpc.io/docs/guides/retry/)(재시도 정책이 없으면 안전하게 재시도하지 못하고, 재시도할 상태 코드를 고른다) · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 내주는 것 — 결과 문서 4절 · 아직 재지 않음 — 실제 실패 분포에서 재시도 횟수별 성공률(이 실험의 성공률은 넣은 섞음이 정했다).
- **확인한 날**: 2026-12-03

### 다시 요청하면 된다 · 멱등이 아니고 키를 실을 수 없다

- **상황**: 등급이 "다시 요청하면 된다"이고, 멱등이 아닌데 상대가 키를 받지 않는다.

  > **정해지지 않음(검토 중)** — [중요도 등급](01-criticality.md)의 물음 3은 두 번 처리되면 틀리는데 키를 실을 수 없는 호출을 물음 4(답이 나오지 않을 때)로 보낸다. 그래서 이 줄에는 물음 4에서 그 호출을 "다시 요청하면 된다"로 정할 때만 닿는다. 이 길을 이대로 둘지는 아직 정하지 않았다.
- **선택**: 재시도하지 않고 실패를 부른 쪽에 돌려준다.
- **얻는 것**: 재시도로 두 번 처리되는 일이 생기지 않는다(위 "키를 실을 수 없다" 줄과 같은 기제).
- **내주는 것**: 일시적 실패가 부른 쪽에 보이고, 다시 요청하는 것은 부른 쪽(사람)이 한다.
- **근거**: 내 판단(2026-11-22 — "재시도는 멱등일 때만") · 일반 지식: [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry)("Consider whether the operation is idempotent") · 아직 재지 않음 — 실제 실패 분포에서 부른 쪽에 보이는 실패의 몫.
- **확인한 날**: 2026-12-03

### 잃어도 된다

- **상황**: 등급이 "잃어도 된다"이다.
- **선택**: 재시도하지 않는다.\
  실패는 기록만 하고 넘어간다.
- **얻는 것**: 장애 때 재시도가 부하를 더하지 않는다.\
  부른 쪽이 기다리지 않는다.
- **내주는 것**: 일시적 실패로도 그 값을 잃는다(잃는 건수는 아직 재지 않음).
- **근거**: 일반 지식: [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry)("For some noncritical operations, it's better to fail fast rather than retry several times") · 아직 재지 않음 — 실제 실패 분포에서 일시적 장애 동안 잃은 건수(이 실험의 실패 건수는 넣은 섞음이 정했다 — 결과 문서 5절).
- **확인한 날**: 2026-12-03

## 상황별 선택 — 재시도하는 모든 호출

### 재시도 간격 — 백오프에 지터를 더한다

- **상황**: 재시도하는 호출이면 모두 여기다.
- **선택**: 재시도 간격은 백오프에 지터를 더한다.
- **얻는 것**: 재시도가 시각에 흩어진다 — 같은 장애를 본 여러 클라이언트의 재시도끼리 같은 순간에 몰리지 않는다.\
  실측(500ms마다 20건씩 한꺼번에 보내고 결제가 10초 동안 모두 실패, 최대 시도 4):
  - 지터를 더하면 재시도가 든 50ms 칸이 196\~198개로 흩어지고, 15건 이상 든 칸에 든 재시도의 몫이 0.13\~0.15였다.
  - 고정 200ms와 지수(지터 없음)는 59\~60개, 0.98\~1.00이었다.
  - 이 서버에서는 요청이 오는 주기와 같은 고정 500ms 간격의 50ms 칸 도착 최대가, 간격 없음과 같은 80이었다(노트북에서는 43\~70).
- **내주는 것**: 성공하기까지의 시간이 는다.\
  간격의 시작값과 상한을 정해야 한다.\
  실측은 "지터가 몰림을 줄인다"는 데 조건을 붙인다.
  - 지터는 재시도를 무리의 첫 시도와 같은 칸에도 흩어, 전체 도착의 50ms 칸 최대가 34\~36으로 고정 200ms와 지수(20)보다 컸다.
  - 흉내 낸 1초 창 한도에 몰림을 넣었을 때, 결제의 거절이 멈추기까지는 재시도 없음이 가장 짧고, 간격 없음이 지터보다 짧았다.\
    평소 15/s: 재시도 없음 486\~549ms, 간격 없음 955\~956ms, 지터 1018\~1109ms, 지수 1219\~1221ms, 고정 200ms 1286\~1293ms.
  - 한도 바로 위(평소 17/s, 5회)에서는 고정 200ms가 다섯 번 모두, 지수가 네 번 회복하지 못했고, 지터와 간격 없음은 모두 회복했다.\
    다만 이 자리의 회복 여부는 노트북과 달랐고, 결과 문서는 3\~5회로 확률을 말할 수 없다고 적었다.
  - 한도가 1초 창이라, 지터가 그 안에서 흩는 몫은 회복에 드러나지 않았다.
- **근거**: 내 판단(2026-12-03 — 지터를 유지하고 실측의 조건을 적는다) · 일반 지식: [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)("Always use randomized exponential backoff when scheduling retries"), [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)("If errors are caused by load, retries can be ineffective if all clients retry at the same time. To avoid this problem, we employ jitter") · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 얻는 것과 내주는 것 — 결과 문서 6절 · 아직 재지 않음 — 순간의 몰림에 민감한 한도에서 지터와 간격 없음의 회복 비교.
- **확인한 날**: 2026-12-03

### 재시도하는 호출이 여러 층으로 이어진다 (A→B→C) — 한 층에서만

- **상황**: 재시도하는 호출이 여러 층으로 이어진다.
- **선택**: 재시도는 실패한 호출 바로 위의 층 한 곳에서만 한다(C가 실패하면 B).\
  그 위의 층들은 아래에서 올라온 그 실패를 재시도하지 않고 위로 돌려준다.
- **얻는 것**: 층마다 재시도해 맨 아래의 부하가 곱해지는 것을 막는다.\
  다시 하는 일이 가장 적다.
  - 실측의 섞음에서 두 층이 모두 3회까지 재시도하면, 풀리지 않는 실패 하나가 맨 아래를 3 × 3 = 9번 불렀다(넣은 섞음에서 정해진 값).
  - 위 층(주문→재고)의 타임아웃이 3000ms일 때 성공한 요청의 p99는 재고만 재시도 1115\~1117ms, 주문만 1120\~1122ms, 둘 다 1232\~1236ms였다.
  - 위 층의 타임아웃을 250ms로 짧게 두고 둘 다 재시도하면 p99는 1057\~1058ms로 더 짧았다.\
    하지만 결제가 받은 호출이 가장 많았고(1875, 다른 조건 1406\~1756), 두 번 처리됨이 119건(다른 조건 43)이었다(경합에 기대는 값 — 결과 문서 7절).
- **내주는 것**: 위의 층들이 재시도하지 않는다는 것을 층마다 지켜야 한다.\
  출처끼리 어느 층인지의 방향이 갈린다 — Microsoft의 Retry pattern은 아래 층이 빨리 실패해 부른 쪽에 알리게 하라고 적는다.
- **근거**: 내 판단(2026-11-23 — 실패한 호출 바로 위의 층이라는 위치) · 일반 지식(한 층에서만 재시도한다 — 아래 두 인용은 그 층이 어디인지는 정하지 않는다): [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)("retry at a single point in the stack"), [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)("avoid amplifying retries by issuing retries at multiple levels"), 반대 방향은 [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry)("configure the lower-level task to fail fast and report the reason for the failure back to the task that invoked it") · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 얻는 것 — 결과 문서 7절 · 아직 재지 않음 — 셋보다 깊은 사슬, 층마다 다른 시도 횟수와 간격.
- **확인한 날**: 2026-12-03

### 시도 횟수의 상한과 재시도 예산

- **상황**: 재시도하는 호출이면 모두 여기다.
- **선택**: 요청 하나의 시도 횟수에 상한을 두고, 부르는 쪽 프로세스 전체의 재시도에도 재시도 예산을 둔다.
- **얻는 것**: 장애가 길어져도 재시도가 불린 쪽의 부하를 계속 키우지 않는다.\
  실측(40/s, 결제가 20초 동안 모두 실패, 최대 시도 4, 예산 용량 10·호출마다 0.1):
  - 예산을 켜면 그 20초 동안 결제가 받은 호출이 3156에서 889로, 1초마다 센 도착의 최대가 160\~161에서 53으로 줄었다.
  - 흉내 낸 한도에 평소 25/s로 몰림을 넣으면, 예산 없이 재시도한 간격 넷이 모두 회복하지 못했다.\
    예산을 켜면(고정 200ms) 결제의 거절이 740\~747ms에 멈췄다.
- **내주는 것**: 예산을 넘으면 일시적 실패도 그대로 실패한다.\
  실측:
  - 위 20초 동안 보낸 800건 가운데 성공이 28건에서 0건이 됐다.
  - 회복 실험에서 예산 때문에 하지 못한 재시도가 477\~481건이었다.
  - 재시도하지 않으면 거절이 657\~659ms에 멈춰, 예산을 켠 재시도(740\~747ms)보다 빨랐다.
  - 값(횟수, 예산)을 정해야 한다.
- **근거**: 일반 지식: [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)("Limit retries per request … Consider having a server-wide retry budget"), [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)("limiting retries locally using a token bucket"), [gRPC Retry](https://grpc.io/docs/guides/retry/)(재시도의 throttle) · 실측(communication-reliability-lab, 2026-11-27, 서버 두 대): 얻는 것과 내주는 것 — 결과 문서 8절, 예산 없는 간격 넷은 6절 · 아직 재지 않음 — 예산 값마다의 차이(한 값만 쟀다).
- **확인한 날**: 2026-12-03

### 불린 쪽이 일시적이 아니라 오래 실패할 수 있다 — 서킷 브레이커

- **상황**: 모든 동기 호출에서, 불린 쪽이 잠깐이 아니라 오래 죽어 있을 수 있다.
- **선택**: 서킷 브레이커를 기본으로 두지 않고, 위 줄의 재시도 예산으로 갈음한다.\
  운영 기록(장애 기록, 지표)에서 불린 쪽이 오래 죽은 일이 확인되면, 그 자료를 보고 서킷 브레이커를 더할지 그때 정한다.\
  수치 경계는 두지 않는다.\
  더하기로 하면 어느 라이브러리를 쓸지는 [새 기술을 들일지 정할 때 따져 볼 것](../../README.md)을 본다.
- **얻는 것**: 열림·닫힘·반열림 세 상태의 동작을 시험하고 열고 닫는 기준을 정하지 않아도 된다.\
  서킷 브레이커 때문에 회복이 늦어지는 일이 없다.
- **내주는 것**: 불린 쪽이 오래 죽어도 호출은 바로 실패하지 않고, 타임아웃과 예산 안의 재시도를 거쳐 실패한다.\
  불린 쪽에 회복할 시간을 주는 일을 예산에 맡긴다.
- **근거**: 내 판단(2026-11-23, 2026-12-03 — 더할지는 운영 기록을 보고 그때마다 정한다) · 일반 지식: [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)("circuit breakers introduce modal behavior into systems that can be difficult to test, and can introduce significant addition time to recovery. We have found that we can mitigate this risk by limiting retries locally using a token bucket"), [Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) · 아직 재지 않음 — 같은 장애에서 서킷 브레이커와 재시도 예산의 부른 쪽 지연과 오류, 불린 쪽이 회복한 뒤 정상으로 돌아오기까지의 시간(이번 실험에는 서킷 브레이커가 없었다 — 결과 문서 9절).
- **확인한 날**: 2026-12-03

## 아직 정하지 않은 것

- **상대가 멱등 키를 받지 않거나 결과를 확인할 방법이 없는 경우**(결제 대행사, 메일 서버 같은 외부 시스템)는 외부 연계 문서(아직 쓰지 않음)가 정한다.
- **브라우저가 부르는 호출에서 자동 재시도를 다 쓴 뒤 사용자가 다시 누를 때 같은 멱등 키를 싣나**(키의 수명), **재시도 예산을 무엇 단위로 두나**, **실패를 어디에 기록하나**는 줄이 없다.

  > **초안의 판단 — 확인하지 않았다** — 이 셋을 줄로 만들지 않고 "아직 정하지 않은 것"으로 둔 것은 초안이 정한 것이다(2026-12-03 — 근거와 선택지 조사가 필요한 새 갈림이라서). 아직 확인하지 않았다.
- 위 "정해지지 않음(검토 중)" 하나 — 키를 실을 수 없는 "다시 요청하면 된다" 줄에 닿는 길.
- 위 "초안의 판단" — 멱등인 "다시 요청하면 된다" 줄의 타임아웃 자동 재시도.

## 관련 cs 주제

- [reliability/06-retry-backoff-jitter](../../../cs/reliability/06-retry-backoff-jitter/)
- [reliability/13-idempotency](../../../cs/reliability/13-idempotency/)
- [api-design/05-idempotency-keys](../../../cs/api-design/05-idempotency-keys/)
- [reliability/10-circuit-breaker](../../../cs/reliability/10-circuit-breaker/)
- [reliability/11-rate-limiter](../../../cs/reliability/11-rate-limiter/)
- [reliability/12-backpressure-and-load-shedding](../../../cs/reliability/12-backpressure-and-load-shedding/)
- [reliability/03-failure-at-scale](../../../cs/reliability/03-failure-at-scale/)
- 재시도 예산(retry budget) — 주제 없음 — 쓸 것.

## 관련 실험

- [lab/communication-reliability-lab](../../../lab/communication-reliability-lab/) — 이 문서의 실측 전부.
- 원본 결과 문서: [communication-reliability-lab `docs/results/task-06-servers.md`](https://github.com/measured-labs/communication-reliability-lab/blob/2cf7a7dcd51dd21e1ea2ab4df35350a52bb659d1/docs/results/task-06-servers.md) — 2절(멱등 키), 3절(잃으면 안 된다), 4절(다시 요청하면 된다), 5절(잃어도 된다), 6절(백오프와 지터), 7절(여러 층), 8절(상한과 예산), 9절(서킷 브레이커 — 재지 않음).
