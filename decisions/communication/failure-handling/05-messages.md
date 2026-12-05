# 메시지를 잃지 않고 두 번 반영하지 않으려면 — Outbox, 확인 시점, Inbox, 다시 받기

메시지 하나가 실패하거나 두 번 올 때 무엇을 켜고 끌지 정하는 물음이다.\
메시지는 등급과 상관없이 Outbox + 메시지 브로커 + Inbox를 거친다 — 그 선택은 [동기 호출인가 메시지인가](../service-to-service/02-sync-call-or-message.md)에 있고 여기서 되풀이하지 않는다.\
잃으면 안 되는 메시지의 브로커는 [어느 브로커를 쓰나](../messaging/01-which-broker.md)의 머리말대로 그 방식의 잃지 않는 설정으로 세운다.\
이 문서는 [중요도 등급](01-criticality.md)에 따라 무엇을 켜고 끄나만 정한다.

이 문서의 근거는 내 판단과 일반 지식이다.\
메시징 실험은 아직 하지 않아 실측이 없다.

## 상황별 선택

### 잃어도 되는 메시지 — Outbox를 빼나

- **상황**: 등급이 "잃어도 된다"인 메시지다.
- **선택**: Outbox를 빼지 않는다([동기 호출인가 메시지인가](../service-to-service/02-sync-call-or-message.md) 그대로).\
  빼는 안(커밋 뒤 바로 보내는 안, 저장하지 않는 방식을 쓰는 안)은 메시징 실험 뒤 다시 본다.
- **얻는 것**: 규칙이 하나다.\
  메시지 쪽 선택을 바꾸지 않는다.
- **내주는 것**: 잃어도 되는 메시지에도 메시지 릴레이와 늦게 닿음의 대가를 치른다(크기는 아직 재지 않음).
- **근거**: 내 판단(2026-11-23) · 일반 지식: [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html)("Messages are guaranteed to be sent if and only if the database transaction commits") · 아직 재지 않음 — 메시징 실험에서, Outbox 유무별 보내기 지연과 처리량, 보내는 쪽을 죽였을 때 잃은 건수.
- **확인한 날**: 2026-11-23

### 받는 쪽이 메시지를 처리한다 — 언제 확인하나 (등급과 상관없이)

- **상황**: 받는 쪽이 메시지를 처리한다(잃어도 되는 메시지도 든다).
- **선택**: 처리를 마친 뒤에 확인(ack)하거나 읽은 위치를 저장한다(최소 한 번 전달).\
  받자마자 확인하는 자동 확인은 쓰지 않는다.\
  방식마다의 설정은 [장단점 표](../messaging/02-feature-comparison.md).
- **얻는 것**: 받는 쪽이 처리 중에 죽어도 그 메시지가 다시 온다.
- **내주는 것**: 같은 메시지가 두 번 올 수 있어 아래 Inbox 절이 필요하다.\
  확인이 늦는 만큼 처리량이 준다(크기는 아직 재지 않음).
- **근거**: 내 판단(2026-11-23) · 일반 지식: [Kafka 설계](https://kafka.apache.org/44/design/design/)("process the messages, and finally save its position … "at-least-once""), [RabbitMQ Confirms](https://www.rabbitmq.com/docs/confirms)("automatic message acknowledgement should be considered unsafe") · 아직 재지 않음 — 메시징 실험에서, 확인 시점별 처리량([어느 브로커를 쓰나](../messaging/01-which-broker.md)의 RabbitMQ 절의 수동 ack와 자동 ack와 같은 항목).
- **확인한 날**: 2026-11-23

> **최소 한 번 전달(at-least-once)** — 메시지가 적어도 한 번은 처리되도록 보장하는 대신, 두 번 이상 올 수 있는 전달.\
> 예: 처리 뒤 확인을 보내기 직전에 받는 쪽이 죽으면, 브로커는 확인을 못 받아 같은 메시지를 다시 보낸다.

### 같은 메시지가 두 번 올 수 있다 — Inbox

- **상황**: 위 절로 받는다(같은 메시지가 두 번 올 수 있다).\
  값을 덮어 쓰는 처리도 든다.
- **선택**: 받는 쪽은 처리한 메시지의 id를 처리와 같은 트랜잭션에 적고(Inbox), 이미 적힌 id면 버린다.
- **얻는 것**: 다시 온 메시지가 두 번 반영되지 않는다.\
  처리가 멱등인지 메시지마다 가르지 않는다.
- **내주는 것**: 처리마다 id를 한 번 더 쓰고, id를 언제 지울지 정한다.\
  처리가 DB 밖의 일(메일 보내기, 외부 호출)이면 한 트랜잭션으로 묶이지 않아 이것만으로 막지 못한다(아래 "아직 정하지 않은 것").
- **근거**: 내 판단(2026-11-20 — Inbox, 2026-11-23 — 덮어 쓰는 처리도) · 일반 지식: [Idempotent consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html)("the message handler inserts the message's ID into the PROCESSED_MESSAGE table") · 아직 재지 않음 — 메시징 실험에서, Inbox 기록이 더하는 처리 지연.
- **확인한 날**: 2026-11-23

### 살아 있는 받는 쪽이 처리에 실패했다 — 다시 받기

- **상황**: 받는 쪽은 살아 있는데 메시지 처리에 실패했다(예외, 처리 중에 부른 곳의 장애).
- **선택**: 처리된 것으로 확인하지 않고, 그 방식의 건별 재시도로 그 메시지를 다시 받게 한다.\
  방식마다의 지원과 조건은 [기능 표](../messaging/02-feature-comparison.md)의 "건별 재시도와 실패분 모으기"다.\
  그 칸이 지원하지 않거나 조건을 채우지 못하면 [어느 브로커를 쓰나](../messaging/01-which-broker.md)의 "정해 둔 답이 없는 경우"다.
- **얻는 것**: 일시적 실패가 풀리면 그 메시지가 처리된다.\
  정한 횟수를 넘기면 아래 실패분 절로 간다.
- **내주는 것**: 다시 받는 동안 그 메시지가 받는 쪽에 일을 더 시킨다.\
  다시 받으면 순서가 바뀔 수 있다([메시지의 순서](06-message-ordering.md)).\
  방식에 따라 실패분을 옮기는 코드를 받는 쪽이 만든다(기능 표).
- **근거**: 일반 지식: [기능 표](../messaging/02-feature-comparison.md)의 "건별 재시도와 실패분 모으기" 칸의 출처 · 아직 재지 않음 — 메시징 실험에서, 다시 받는 동안의 처리량과 지연.
- **확인한 날**: 2026-12-03

### 잃으면 안 되는 메시지를 정한 횟수만큼 다시 받아도 처리하지 못한다

- **상황**: 등급이 "잃으면 안 된다"인 메시지가, 정한 횟수만큼 다시 받아도 처리되지 않는다.
- **선택**: 실패분을 따로 모으고, 모인 것을 사람이 알게 한다(알림).\
  원인을 고친 뒤 다시 보낼지는 사람이 정한다.\
  방식별 지원과 주의는 [기능 표](../messaging/02-feature-comparison.md).
- **얻는 것**: 처리할 수 없는 메시지 하나가 끝없이 다시 오지 않고, 잃지 않고 남는다.
- **내주는 것**: 모인 곳을 지켜보고 다시 보내는 절차를 만든다.\
  다시 보내면 순서가 바뀐다([메시지의 순서](06-message-ordering.md)).\
  횟수를 정해야 한다.
- **근거**: 내 판단(2026-11-23) · 일반 지식: [RabbitMQ Dead Letter Exchanges](https://www.rabbitmq.com/docs/dlx)("returned more times to a quorum queue than the delivery-limit") · 아직 재지 않음 — 동기 호출 실험은 메시지를 재지 않았다: 일시적 실패가 몇 번째 시도 안에 풀리는지.
- **확인한 날**: 2026-11-23

### 잃어도 되는 메시지를 정한 횟수만큼 다시 받아도 처리하지 못한다

- **상황**: 등급이 "잃어도 된다"인 메시지가, 정한 횟수만큼 다시 받아도 처리되지 않는다.
- **선택**: 따로 모으지 않고 버린 뒤 건수만 기록한다.
- **얻는 것**: 모인 곳을 운영하지 않는다.
- **내주는 것**: 원인을 나중에 볼 메시지가 남지 않는다.
- **근거**: 내 판단(2026-11-23) · 일반 지식: [기능 표](../messaging/02-feature-comparison.md)(dead letter를 두지 않으면 버린다) · 버린 건수는 아직 세지 않았다(동기 호출 실험은 메시지를 재지 않았다).
- **확인한 날**: 2026-11-23

## 아직 정하지 않은 것

- **메시지 처리가 DB 밖의 일(메일 보내기, 외부 호출)을 포함해 Inbox로 중복을 막지 못하는 경우**는 절이 없다.\
  [중요도 등급](01-criticality.md)의 비밀번호 재설정 메일은 등급을 정한 뒤 이 문서를 따라가면 여기서 멈춘다.
- **메시지를 다시 받는 것과, 그 처리 안의 동기 호출 재시도가 겹치는 경우**는 절이 없다.

  > **초안의 판단 — 확인하지 않았다** — 이 겹침을 절로 만들지 않고 "아직 정하지 않은 것"으로 둔 것은 초안이 정한 것이다(2026-12-03). 아직 확인하지 않았다.
- **잃어도 되는 메시지에서 Outbox를 빼는 안**은 메시징 실험 뒤 다시 본다.

## 관련 cs 주제

- [distributed/16-outbox-and-dual-write](../../../cs/distributed/16-outbox-and-dual-write/)
- [distributed/29-outbox-vs-dispatch-log](../../../cs/distributed/29-outbox-vs-dispatch-log/)
- [distributed/17-queues-logs-and-delivery-semantics](../../../cs/distributed/17-queues-logs-and-delivery-semantics/)
- [distributed/18-consumer-failure-handling](../../../cs/distributed/18-consumer-failure-handling/)
- [reliability/13-idempotency](../../../cs/reliability/13-idempotency/)
- Inbox(멱등 소비자) — 주제 없음 — 쓸 것.

## 관련 실험

- 없음.\
  이 문서의 "아직 재지 않음"은 메시징 실험(아직 하지 않음)의 측정 목록이다.\
  동기 호출 쪽은 [lab/communication-reliability-lab](../../../lab/communication-reliability-lab/)이 쟀다.
