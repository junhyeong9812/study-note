# 동기 호출로 부를까, 메시지로 알릴까

서비스 하나가 다른 서비스에 무언가를 넘길 때, 응답을 기다리는 동기 호출로 할지 "일어났다"를 알리는 메시지로 할지 정하는 물음이다.\
가르는 기준은 하나 — 부른 쪽이 그 응답값이 있어야 다음 일을 할 수 있는가.\
여러 서비스에 걸친 작업이면 이 물음보다 [함께 성공하거나 함께 실패해야 하는가](01-consistency.md)를 먼저 정한다.

## 상황별 선택

### 부른 쪽이 그 응답값으로 바로 다음 일을 한다

- **상황**: 응답값을 받아야 다음 일을 할 수 있다.
- **선택**: 동기 호출.\
  무엇으로 부를지는 [HTTP인가 gRPC인가](03-http-or-grpc.md)에서 정한다.
- **얻는 것**: 응답값을 받아 바로 다음 일을 한다.
- **내주는 것**: 부른 쪽이 응답을 기다린다.\
  불린 쪽이 느리거나 응답하지 않으면 기다리는 요청이 스레드 같은 자원을 잡고 있어, 관련 없는 부분까지 실패할 수 있다.\
  이것을 막는 타임아웃과 재시도는 [동기 호출의 타임아웃](../failure-handling/02-sync-timeouts.md)과 [재시도와 멱등 키](../failure-handling/03-sync-retries-and-idempotency-keys.md)에 있다.
- **근거**: 내 판단(2026-11-20 — 선택, 얻는 것) · 일반 지식(내주는 것): [Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) · 실측(내주는 것 — 불린 쪽이 느려질 때 부른 쪽의 스레드와 지연, 결과 모름): [동기 호출의 타임아웃](../failure-handling/02-sync-timeouts.md)의 "모든 동기 호출 (등급과 상관없이)" 절.
- **확인한 날**: 2026-12-03

### "일어났다"를 알리기만 하면 되고, 받는 쪽이 같은 프로세스·같은 트랜잭션이다

- **상황**: 사건 하나가 일어났다는 것만 알리면 된다.\
  받는 쪽이 같은 프로세스 안, 같은 트랜잭션 안에 있다.
- **선택**: 인메모리 이벤트.
- **얻는 것**: 가볍다.\
  통신 계층만 나중에 바꿀 수 있다.
- **내주는 것**: 프로세스가 죽으면 처리 중이던 이벤트를 잃는다.
- **근거**: 내 판단(2026-11-20 — 선택과 얻는 것은 예전 프로젝트 Hybrid-Event-Driven-Architecture의 README가 가른 "인메모리 이벤트와 브로커 메시지"의 구분을 그대로, 2026-11-22 — 내주는 것) · 아직 재지 않음 — 메시징 실험에서, 잃는 건수와 브로커를 거칠 때와 견준 지연.
- **확인한 날**: 2026-11-22

> **메시지 브로커** — 보내는 쪽과 받는 쪽 사이에서 메시지를 받아 두었다가 받는 쪽에 넘겨 주는 서버(Kafka, RabbitMQ 등).\
> 예: 주문 서비스가 "주문이 생겼다"를 브로커에 넣으면, 배송 서비스가 꺼져 있던 동안에도 메시지가 남아 있다가 켜진 뒤 넘어간다.

> **Outbox** — 보내는 쪽이 업무 데이터와 "보낼 메시지"를 같은 DB 트랜잭션에 함께 쓰고, 따로 된 장치(message relay)가 그 표를 읽어 브로커로 보내는 방식.\
> 예: 주문 행과 "주문이 생겼다" 메시지 행을 한 트랜잭션에 넣으면, 주문은 저장됐는데 메시지만 사라지는 일이 없다.

> **Inbox** — 받는 쪽이 처리한 메시지의 id를 처리와 같은 트랜잭션에 적고, 이미 적힌 id가 다시 오면 버리는 방식.\
> 예: 같은 "결제 완료" 메시지가 두 번 와도, 두 번째는 id가 이미 있어 포인트를 두 번 쌓지 않는다.

### "일어났다"를 알리기만 하면 되고, 받는 쪽이 다른 프로세스나 다른 트랜잭션이다

- **상황**: 사건 하나가 일어났다는 것만 알리면 된다.\
  받는 쪽이 다른 프로세스이거나 다른 트랜잭션이다.
- **선택**: 메시지 — Outbox + 메시지 브로커 + Inbox.\
  어느 브로커를 쓸지는 [어느 브로커를 쓰나](../messaging/01-which-broker.md), 중요도에 따른 확인 시점과 중복 처리, 실패분 모으기는 [메시지의 전달 보장](../failure-handling/05-messages.md)에 있다.
- **얻는 것**: DB와 브로커에 따로 쓰다 한쪽만 되는 일을 막는다.\
  받는 쪽의 장애가 보내는 쪽으로 번지지 않는다.
- **내주는 것**: Outbox의 메시지를 브로커로 보내는 장치(message relay)를 따로 둔다.\
  같은 메시지가 두 번 갈 수 있어 받는 쪽을 멱등으로 만든다.\
  Outbox를 거치는 만큼 받는 쪽에 늦게 닿는다(크기는 아직 재지 않음).
- **근거**: 내 판단(2026-11-20 — 선택과 얻는 것, 위 절과 같은 구분) · 일반 지식(내주는 것): [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) · 아직 재지 않음 — 메시징 실험에서, Outbox를 거친 전달 지연.
- **확인한 날**: 2026-11-22

값을 끊임없이 흘려보내는 경우(시세, 진행 상황)는 [HTTP인가 gRPC인가](03-http-or-grpc.md)의 "서버에서 계속 보낸다, 양쪽이 주고받는다 — 내부 서비스 사이" 절로 간다.

## 아직 정하지 않은 것

- 이 문서 안에서는 없다.\
  메시지를 고른 뒤의 일(브로커, 순서, 실패분)은 [messaging/](../messaging/)과 [failure-handling/](../failure-handling/)이 다룬다.

## 관련 cs 주제

- [distributed/16-outbox-and-dual-write](../../../cs/distributed/16-outbox-and-dual-write/)
- [distributed/17-queues-logs-and-delivery-semantics](../../../cs/distributed/17-queues-logs-and-delivery-semantics/)
- [distributed/03-partial-failure-and-timeouts](../../../cs/distributed/03-partial-failure-and-timeouts/)
- [reliability/13-idempotency](../../../cs/reliability/13-idempotency/)
- [reliability/10-circuit-breaker](../../../cs/reliability/10-circuit-breaker/)
- Inbox(멱등 소비자) — 주제 없음 — 쓸 것.
- 인메모리 이벤트와 브로커 메시지의 구분 — 주제 없음 — 쓸 것.

## 관련 실험

- [lab/communication-reliability-lab](../../../lab/communication-reliability-lab/) — 동기 호출 절의 내주는 것(불린 쪽이 느려질 때)을 잰 실험.\
  원본 결과 문서: [communication-reliability-lab `docs/results/task-06-servers.md`](https://github.com/measured-labs/communication-reliability-lab/blob/2cf7a7dcd51dd21e1ea2ab4df35350a52bb659d1/docs/results/task-06-servers.md) 1-2절.
- 메시지 쪽 두 절의 "아직 재지 않음"은 메시징 실험(아직 하지 않음)에서 잴 것이다.
