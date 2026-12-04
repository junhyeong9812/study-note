# 규모가 커지면 브로커마다 무엇이 달라지나

초당 메시지 수, 메시지 크기, 보관할 양, 받는 쪽의 수가 커질 때 방식마다 무엇이 유리해지고 무엇이 문제가 되는지 보는 물음이다.\
방향만 적는다 — 경계값(초당 몇 건부터 등)은 적지 않고 "아직 재지 않음"으로 둔다.\
숫자는 모두 제품이 문서에 적은 한도(실측이 아니라 사양)다.\
확인한 날: 2026-11-22.

## 초당 메시지 수

- **Kafka**: 파티션을 늘리면 한 그룹에서 함께 읽는 소비자를 늘릴 수 있다([장단점 표](02-feature-comparison.md)).\
  보내는 쪽이 복제를 기다릴수록 잃지 않는 대신 지연이 는다([설계](https://kafka.apache.org/44/design/design/)의 "tradeoff between latency and durability").\
  아직 재지 않음 — 메시징 실험에서, `acks=all`과 `acks=1`의 처리량과 지연.
- **RabbitMQ**: 자동 ack가 가장 빠른 전달 속도를 내고 수동 ack는 그만큼 내준다([Confirms](https://www.rabbitmq.com/docs/confirms)).\
  quorum queue는 복제 멤버가 많을수록 처리량이 낮다([Quorum Queues](https://www.rabbitmq.com/docs/quorum-queues)).\
  아직 재지 않음 — 메시징 실험에서, 잃지 않는 설정과 자동 ack의 처리량, 노드 수별 처리량.
- **Redis Streams**: 모든 요청을 한 스레드로 처리한다([Latency](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/)).\
  `appendfsync always`는 아주 느리고 아주 안전하다고 문서가 적는다([Persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/)).\
  아직 재지 않음 — 메시징 실험에서, `appendfsync` 설정별 처리량.
- **NATS**: 복제 수를 늘리는 것은 처리량을 늘리는 방법이 아니고 부하를 더한다([Surviving node loss](https://docs.nats.io/learn/jetstream/surviving-node-loss)).\
  메모리 저장은 파일보다 빠르지만 재시작하면 잃는다([Streams](https://docs.nats.io/nats-concepts/jetstream/streams)).\
  아직 재지 않음 — 메시징 실험에서, core와 JetStream(파일, 복제 1과 3)의 처리량.
- **클라우드 큐**: SQS FIFO 큐는 파티션마다 API 동작별 초당 호출 수에 한도가 있고, high throughput 모드로 넘을 수 있다(제품의 한도, [메시지 한도](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html)).\
  집 서버에서 망을 왕복한다.\
  아직 재지 않음 — 메시징 실험에서, 집 서버에서 클라우드 큐까지의 보내기·받기 지연.

## 메시지 크기

- **Kafka**: `message.max.bytes` 기본 1048588바이트(레코드 배치의 한도, 바꿀 수 있다 — [브로커 설정](https://kafka.apache.org/44/configuration/broker-configs/)).\
  크기에 따른 처리량은 방향도 아직 재지 않음 — 메시징 실험에서, 메시지 크기별 처리량.
- **RabbitMQ**: `max_message_size` 기본 16777216바이트, 최대 536870912바이트([Configuration](https://www.rabbitmq.com/docs/configure)).\
  quorum queue는 메시지가 클수록 처리량이 낮고 디스크를 많이 쓴다([Quorum Queues](https://www.rabbitmq.com/docs/quorum-queues)).\
  RabbitMQ stream도 메시지가 클수록 처리량이 준다([Streams](https://www.rabbitmq.com/docs/streams)).\
  아직 재지 않음 — 메시징 실험에서, 메시지 크기별 처리량과 디스크.
- **Redis Streams**: 메시지 하나의 한도는 문서에서 확인하지 못했다.\
  데이터셋이 메모리보다 클 수 없어([FAQ](https://redis.io/docs/latest/develop/get-started/faq/)), 메시지가 클수록 담을 수 있는 메시지 수가 준다.\
  아직 재지 않음 — 메시징 실험에서, 메시지 크기별 메모리.\
  처리량은 방향도 아직 재지 않음 — 메시징 실험: 메시지 크기별 처리량.
- **NATS**: `max_payload` 기본 1MB, 최대 64MB.\
  8MB를 넘는 값은 권하지 않고, 줄이면 클라이언트가 메시지를 나눠 보내야 할 수 있다([Configuration](https://docs.nats.io/running-a-nats-service/configuration)).\
  크기에 따른 처리량은 방향도 아직 재지 않음 — 메시징 실험에서, 메시지 크기별 처리량.
- **클라우드 큐**: SQS 최대 1 MiB, 더 크면 Extended Client Library로 보낸다([메시지 한도](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html)).\
  OCI Queue 최대 256 KB([OCI Queue](https://docs.oracle.com/en-us/iaas/Content/queue/overview.htm)).\
  모두 제품의 한도라 그보다 큰 메시지는 한 메시지로 보낼 수 없다.

## 보관할 양

- **Kafka**: 읽어도 지우지 않고, 토픽의 보관 기간이 지나면 버린다.\
  데이터는 파일 시스템에 둔다([소개](https://kafka.apache.org/intro/), [설계](https://kafka.apache.org/44/design/design/)).\
  아직 재지 않음 — 메시징 실험에서, 보관 기간별 디스크.
- **RabbitMQ**: queue는 ack되면 지우고, 쌓이면 quorum queue의 메모리 색인이 는다([Quorum Queues](https://www.rabbitmq.com/docs/quorum-queues)).\
  아직 재지 않음 — 메시징 실험에서, 쌓였을 때의 메모리와 처리량.\
  오래 둘 것은 RabbitMQ stream이 메모리를 적게 쓰지만, 보관 정책이 없으면 디스크가 찰 때까지 커진다([장단점 표](02-feature-comparison.md)).
- **Redis Streams**: 데이터셋이 메모리보다 클 수 없어 넘치면 잘라야 하고, 잘라 낸 것은 다시 읽지 못한다([장단점 표](02-feature-comparison.md)).\
  아직 재지 않음 — 메시징 실험에서, 메시지 수별 메모리.
- **NATS**: core는 보관하지 않아 쌓이지 않는 대신, 꺼져 있던 받는 쪽은 받지 못한다([장단점 표](02-feature-comparison.md)).\
  JetStream은 한도(크기, 나이, 개수)에 닿으면 기본으로 오래된 것부터 지우고, 새것을 거절하게 바꿀 수 있다([Streams](https://docs.nats.io/nats-concepts/jetstream/streams)).\
  아직 재지 않음 — 메시징 실험에서, 보관량별 디스크.
- **클라우드 큐**: SQS 기본 4일, 최대 14일([메시지 한도](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html)).\
  OCI Queue 기본 1일, 최대 7일([OCI Queue](https://docs.oracle.com/en-us/iaas/Content/queue/overview.htm)).\
  제품의 한도라 그보다 오래 둘 수 없다.

## 받는 쪽의 수

- **Kafka**: 그룹을 더하면 그룹마다 같은 토픽을 따로 읽는다([설계](https://kafka.apache.org/44/design/design/)).\
  받는 쪽이 늘 때 브로커의 부하는 방향도 아직 재지 않음 — 메시징 실험에서, 그룹 수별 처리량.
- **RabbitMQ**: queue로 여러 받는 쪽에 보내려면 받는 쪽마다 큐를 하나씩 바인딩해야 해서, 받는 쪽이 많으면 비효율적일 수 있다고 문서가 적는다.\
  RabbitMQ stream은 받는 쪽이 몇이든 큐 하나에서 읽는다([Streams](https://www.rabbitmq.com/docs/streams)).\
  아직 재지 않음 — 메시징 실험에서, 받는 쪽 수별 처리량.
- **Redis Streams**: 한 Redis Streams 키에 consumer group을 여럿 둘 수 있다([Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)).\
  그룹이 늘 때의 처리량과 메모리는 방향도 아직 재지 않음 — 메시징 실험에서, 그룹 수별 처리량과 메모리.
- **NATS**: core는 연결된 구독자 모두에게 보낸다([Core NATS](https://docs.nats.io/nats-concepts/core-nats)).\
  JetStream의 Interest 정책은 관심 있는 소비자가 모두 읽으면 지운다([Retention policies](https://docs.nats.io/learn/jetstream/retention-policies)).\
  받는 쪽이 늘 때의 처리량은 방향도 아직 재지 않음 — 메시징 실험에서, 받는 쪽 수별 처리량.
- **클라우드 큐**: 받는 쪽마다 SNS 토픽에 큐를 하나씩 구독시켜, 받는 쪽이 늘면 큐가 는다([SNS → SQS](https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html)).\
  아직 재지 않음 — 메시징 실험에서, 받는 쪽 수별 보내기·받기 지연.

## 아직 정하지 않은 것

- 모든 경계값(어느 규모부터 어느 방식이 유리한가).\
  메시징 실험이 잰 뒤에 정한다.

## 관련 cs 주제

- [distributed/21-kafka-internals](../../../cs/distributed/21-kafka-internals/)
- [distributed/17-queues-logs-and-delivery-semantics](../../../cs/distributed/17-queues-logs-and-delivery-semantics/)
- [reliability/21-scaling-principles](../../../cs/reliability/21-scaling-principles/)
- RabbitMQ·Redis Streams·NATS 전용 — 주제 없음 — 쓸 것.

## 관련 실험

- 없음.\
  위의 "아직 재지 않음"이 메시징 실험(아직 하지 않음)의 측정 목록이다.
