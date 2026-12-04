# 여러 호출을 모은 응답에서 일부가 실패하면 — 전체 실패인가, 비우고 응답하나

응답 하나가 여러 동기 호출의 결과를 모으는데 그 가운데 일부가 실패했을 때(타임아웃 포함), 응답 전체를 실패로 할지 실패한 부분만 비우고 응답할지 정하는 물음이다.\
예: 상품 상세 화면이 상품 정보, 결제 가능 여부, 추천 목록을 모아 보인다.

**차례**: 모아지는 호출마다 먼저 자기 등급의 줄대로 한다 — 재시도하고, 상태를 바꾸는 호출이면 "확인 중"으로 둔다([재시도와 멱등 키](03-sync-retries-and-idempotency-keys.md)).\
그 뒤에도 결과가 없는 호출이 있으면 아래 두 줄이 응답을 정한다.

> **초안의 판단 — 확인하지 않았다** — 위 차례(호출마다 자기 등급의 줄을 먼저, 그래도 결과가 없으면 모으는 줄)는 두 줄의 뜻에서 따라 나온다고 보고 초안이 정한 것이다(2026-12-03). 아직 확인하지 않았다.

## 상황별 선택

### 실패한 호출 가운데 잃으면 안 되는 것이 하나라도 있다

- **상황**: 응답 하나가 여러 호출의 결과를 모으는데 일부가 실패했다(타임아웃 포함).\
  실패한 호출 가운데 등급이 "잃으면 안 된다"인 것이 하나라도 있다.\
  다른 등급의 실패가 함께 있어도 이 줄이 앞선다.

  > **초안의 판단 — 확인하지 않았다** — "다른 등급의 실패가 함께 있어도 이 줄이 앞선다"는 초안이 정한 것이다(2026-12-03 — 다른 답이면 잃으면 안 되는 실패가 가려진다는 이유). 아직 확인하지 않았다.
- **선택**: 응답 전체를 실패로 한다.
- **얻는 것**: 잃으면 안 되는 부분이 빠진 응답을 성공으로 보지 않는다.
- **내주는 것**: 다른 부분이 성공했어도 응답 전체가 실패한다.
- **근거**: 내 판단(2026-11-23) · 크기가 없는 선택이라 잴 것은 없다.
- **확인한 날**: 2026-12-03

### 실패한 호출 가운데 잃으면 안 되는 것이 없다

- **상황**: 응답 하나가 여러 호출의 결과를 모으는데 일부가 실패했다(타임아웃 포함).\
  실패한 호출 가운데 "잃으면 안 된다"인 것이 없다.
- **선택**: 그 부분을 비우고 나머지를 응답하며, 비었다는 표시를 응답에 넣는다.
- **얻는 것**: 부가 기능 하나의 장애로 화면 전체가 실패하지 않는다.
- **내주는 것**: 응답 계약에 비었다는 표시를 정하고, 부르는 쪽(화면)이 그것을 다뤄야 한다.\
  비운 응답을 사용자가 정상 결과로 오해할 수 있다.
- **근거**: 내 판단(2026-11-23) · 일반 지식: [Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker)("degrade its functionality") · 크기가 없는 선택이라 잴 것은 없다.
- **확인한 날**: 2026-12-03

## 아직 정하지 않은 것

- 위 "초안의 판단" 둘 — 호출 줄과 모으는 줄의 차례, 등급이 섞일 때 전체 실패가 앞서는 것.
- 비었다는 표시의 꼴(필드, 상태 코드)은 정하지 않았다.

## 관련 cs 주제

- [reliability/03-failure-at-scale](../../../cs/reliability/03-failure-at-scale/)
- [reliability/28-bulkhead](../../../cs/reliability/28-bulkhead/)
- [api-design/04-error-format-problem-details](../../../cs/api-design/04-error-format-problem-details/)
- [api-design/19-api-gateway-and-bff](../../../cs/api-design/19-api-gateway-and-bff/)
- 부분 응답(graceful degradation) — 주제 없음 — 쓸 것.

## 관련 실험

- [lab/communication-reliability-lab](../../../lab/communication-reliability-lab/) — 이 두 줄은 재지 않았다(결과 문서 11절 "재지 않았다").\
  원본 결과 문서: [communication-reliability-lab `docs/results/task-06-servers.md`](https://github.com/measured-labs/communication-reliability-lab/blob/2cf7a7dcd51dd21e1ea2ab4df35350a52bb659d1/docs/results/task-06-servers.md) 11절.
