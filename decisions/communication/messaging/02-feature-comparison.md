# 브로커 방식마다 무엇을 지원하고 무엇을 내주나

[어느 브로커를 쓰나](01-which-broker.md)에서 고른 방식(또는 이미 운영하는 방식)이 이 작업에 필요한 기능을 모두 채우는지, 그 대가가 무엇인지 확인하는 물음이다.\
선택이 없는 사실만 모은 두 표를 방식마다의 목록으로 풀었다.\
확인한 날: 2026-11-22(두 표 모두).\
근거는 모두 공식 문서(일반 지식)이고, 링크가 그 출처다.\
낱말(다시 읽기, 키 순서, 라우팅, 건별 재시도와 실패분 모으기, 잃지 않는 설정)은 [어느 브로커를 쓰나](01-which-broker.md)의 "근거와 전제"에 있다.

## 기능 표 — 필요한 기능을 채우나

칸은 셋 가운데 하나다 — 지원, 조건부(조건을 적었다), 확인하지 않았다.\
"확인하지 않았다"는 지원하지 않는다는 뜻이 아니다.

조건부인 칸의 조건을 이번 설계가 채우지 못하거나, 조건부인 칸끼리 조건이 부딪히거나, "확인하지 않았다"에 걸리면 정해 둔 답이 없다([어느 브로커를 쓰나](01-which-broker.md)의 "정해 둔 답이 없는 경우").\
예: 키 순서와 실패분 모으기가 함께 필요하면, Kafka에서는 share group이 필요한데 그때의 순서는 확인하지 않았으므로 답이 없다.

### Kafka

- **다시 읽기 — 지원**: 읽어도 지워지지 않고 보관 기간 동안 다시 읽으며, 읽는 위치를 되돌린다([소개](https://kafka.apache.org/intro/), [설계](https://kafka.apache.org/44/design/design/)).
- **키 순서 — 조건부**: 브로커 — 같은 키를 같은 파티션에 쓰고, 그 파티션은 쓰인 순서대로 읽힌다([소개](https://kafka.apache.org/intro/)).\
  받는 쪽 — 한 파티션의 메시지를 차례로 처리한다.\
  share group에서의 순서는 확인하지 않았다.
- **라우팅 — 확인하지 않았다.**
- **건별 재시도와 실패분 모으기 — 조건부**: share group(4.2부터 production-ready)이 레코드별 ack와 전달 횟수를 둔다([설계](https://kafka.apache.org/44/design/design/)).\
  dead-letter queue는 4.4부터 `share.version` 2 이상에서 켠다([운영](https://kafka.apache.org/44/operations/basic-kafka-operations/), [4.4 변경점](https://kafka.apache.org/44/getting-started/upgrade/)).

### RabbitMQ

- **다시 읽기 — 조건부**: RabbitMQ stream을 쓰면 만료될 때까지 몇 번이고 다시 읽는다([Streams](https://www.rabbitmq.com/docs/streams)).\
  queue는 ack되면 지운다([AMQP 개념](https://www.rabbitmq.com/tutorials/amqp-concepts)).
- **키 순서 — 조건부**: 브로커 — queue에 single active consumer를 켜면 한 번에 한 소비자에게만 보내고, RabbitMQ stream은 메시지마다 바뀌지 않는 위치를 매긴다.\
  받는 쪽 — 받은 메시지를 차례로 처리하고, 큐로 되돌리는 메시지는 받은 순서대로 되돌린다.\
  같은 queue에 소비자가 여럿이면 재전달이 순서를 바꿀 수 있다([Queues](https://www.rabbitmq.com/docs/queues)).
- **라우팅 — 지원**: exchange가 라우팅 키, 패턴, 헤더로 큐를 고르거나 바인딩된 큐 모두에 보낸다([AMQP 개념](https://www.rabbitmq.com/tutorials/amqp-concepts)).
- **건별 재시도와 실패분 모으기 — 조건부**: quorum queue는 재전달 한도(4.0부터 기본 20)를 넘긴 메시지를, dead letter exchange를 두었으면 거기로 보내고 두지 않았으면 버린다.\
  4.3부터 nack로 되돌린 것은 한도에 세지 않는다 — dead letter로 보내려면 reject를 써야 하고, 그러지 않으면 끝없이 재전달될 수 있다([Quorum Queues](https://www.rabbitmq.com/docs/quorum-queues), [Dead Letter Exchanges](https://www.rabbitmq.com/docs/dlx)).\
  RabbitMQ stream은 dead letter exchange를 쓸 수 없다([Streams](https://www.rabbitmq.com/docs/streams)).

### Redis Streams

- **다시 읽기 — 지원**: ID 범위를 지정해 지난 메시지를 다시 읽는다([Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)).
- **키 순서 — 확인하지 않았다.**
- **라우팅 — 확인하지 않았다.**
- **건별 재시도와 실패분 모으기 — 조건부**: 처리 중인 목록(PEL)과 전달 횟수를 보고, 멈춘 메시지를 다른 소비자가 가져간다.\
  실패분은 받는 쪽 코드가 다른 키로 옮긴다([Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)).

### NATS JetStream

- **다시 읽기 — 지원**: 재시작해도 남고 다시 읽는다([JetStream](https://docs.nats.io/nats-concepts/jetstream), [Reading back](https://docs.nats.io/learn/jetstream/reading-back)).
- **키 순서 — 확인하지 않았다.**
- **라우팅 — 확인하지 않았다.**
- **건별 재시도와 실패분 모으기 — 조건부**: ack가 제때 오지 않으면 다시 보낸다([JetStream](https://docs.nats.io/nats-concepts/jetstream)).\
  `MaxDeliver`를 넘긴 메시지는 그 소비자에게 다시 전달되지 않고, 메시지는 JetStream의 stream에 남는다.\
  dead-letter queue가 없어, 알림(advisory)을 받아 직접 다른 곳으로 옮긴다([Acknowledgment](https://docs.nats.io/learn/jetstream/acknowledgment)).

## 장단점 표 — 얻는 것, 내주는 것, 잃지 않는 설정

기능 표에 적은 것은 되풀이하지 않고 "기능 표"로 가리킨다.

### Kafka

- **얻는 것**: 기능 표의 다시 읽기와 키 순서.\
  받는 쪽 그룹마다 같은 토픽을 따로 읽는다([설계](https://kafka.apache.org/44/design/design/)).
- **내주는 것**: 순서는 파티션 안에서만 지켜지고, 파티션 수를 늘리면 같은 키가 다른 파티션으로 갈 수 있다([운영](https://kafka.apache.org/44/operations/basic-kafka-operations/)).\
  일반 consumer group의 병렬 소비자는 파티션 수까지다([설계](https://kafka.apache.org/44/design/design/)).\
  보관 기간 동안 데이터를 지우지 않아 그만큼 디스크를 쓴다([소개](https://kafka.apache.org/intro/), 크기는 [규모에 따라 달라지는 것](03-limits-by-scale.md)).
- **잃지 않는 설정**:
  - 클러스터: 브로커 여러 대(흔한 운영 설정은 복제 3이고, 복제 1이면 복제본이 없다).
  - 이번 설계에서: 토픽의 복제 수와 `min.insync.replicas`(쓰기를 받을 최소 복제 수), 보내는 쪽의 `acks=all`, 받는 쪽은 처리한 뒤에 읽은 위치를 저장한다(위치를 먼저 저장하면 at-most-once, 처리한 뒤 저장하면 at-least-once).
  - `acks=all`만으로는 in-sync replica가 하나만 남았을 때 그 하나에만 쓰여, 그것마저 죽으면 잃을 수 있다([소개](https://kafka.apache.org/intro/), [설계](https://kafka.apache.org/44/design/design/)).

### RabbitMQ (queue)

- **얻는 것**: 기능 표의 라우팅과 건별 재시도와 실패분 모으기.
- **내주는 것**: ack된 메시지는 큐에서 지워진다([AMQP 개념](https://www.rabbitmq.com/tutorials/amqp-concepts)).\
  quorum queue는 메시지 색인을 메모리에 둔다([Quorum Queues](https://www.rabbitmq.com/docs/quorum-queues)).
- **잃지 않는 설정**:
  - 클러스터: 노드 셋 이상.
  - 이번 설계에서: quorum queue, publisher confirm, 받는 쪽의 수동 ack.
  - 확인을 받은 메시지는 quorum queue를 둔 노드의 과반이 영구히 사라지지 않는 한 잃지 않는다고 문서가 적는다.\
    quorum queue의 그룹 크기는 셋이 실제로 의미 있는 최소(노드 하나의 장애를 견딤)이고, 노드가 셋보다 적은 클러스터는 quorum queue의 보장을 다 얻지 못한다([Quorum Queues](https://www.rabbitmq.com/docs/quorum-queues)).
  - 확인을 받지 않은 메시지는 지켜 주지 못하고, 자동 ack는 안전하지 않다고 적는다([Confirms](https://www.rabbitmq.com/docs/confirms)).

### RabbitMQ stream

- **얻는 것**: 기능 표의 다시 읽기.\
  받는 쪽이 몇이든 같은 메시지를 큐 하나에서 읽고, 메모리를 적게 쓴다([Streams](https://www.rabbitmq.com/docs/streams)).
- **내주는 것**: dead letter exchange와 poison message 처리가 없다.\
  TTL과 큐 길이 한도 대신 보관 정책(`max-age`, `max-length-bytes`)으로 오래된 것부터 지우고, 보관 정책이 없으면 디스크가 찰 때까지 커진다([Streams](https://www.rabbitmq.com/docs/streams)).
- **잃지 않는 설정**:
  - 클러스터: 노드 셋 이상(장애를 견디는 최소이고, 복제 셋이면 노드 하나의 장애를 견딘다).
  - 이번 설계에서: RabbitMQ stream을 쓴다(항상 디스크에 두고 복제한다)([Streams](https://www.rabbitmq.com/docs/streams)).

### Redis Streams

- **얻는 것**: 브로커를 새로 두지 않는다.\
  consumer group으로 나눠 읽는다.\
  기능 표의 다시 읽기와 건별 재시도([Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)).
- **내주는 것**: 데이터셋이 메모리보다 클 수 없다([FAQ](https://redis.io/docs/latest/develop/get-started/faq/)).\
  문서는 오래 둘 것을 메모리가 아닌 저장소로 옮기라고 적고, `MAXLEN`이나 `XTRIM`으로 잘라 낸 것은 다시 읽지 못한다([Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)).
- **잃지 않는 설정**:
  - 이 문서는 Redis Streams를 잃어도 되는 작업에만 쓴다([어느 브로커를 쓰나](01-which-broker.md)의 첫 줄).
  - AOF를 강한 fsync로 두면 한 대가 재시작할 때의 유실을 줄인다.
  - 장애 조치 때 비동기 복제로 빠지는 것은 이것으로 막지 못하고, `WAIT`를 써도 장애 조치가 데이터가 빠진 복제본을 올릴 수 있다고 문서가 적는다([Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)).
  - 아직 재지 않음 — 메시징 실험에서, 재시작 때와 장애 조치 뒤의 유실 건수.

### NATS (core)

- **얻는 것**: 서버가 메시지를 저장하지 않아 작고 빠르게 둔다고 문서가 적는다.\
  연결된 구독자 모두에게 간다([Core NATS](https://docs.nats.io/nats-concepts/core-nats)).
- **내주는 것**: 최대 한 번 전달.\
  꺼져 있거나 재시작 중이거나 아직 구독하지 않은 받는 쪽은 그 메시지를 받지 못한다([Core NATS](https://docs.nats.io/nats-concepts/core-nats)).
- **잃지 않는 설정**: 저장하지 않으므로 이 설정이 성립하지 않는다([어느 브로커를 쓰나](01-which-broker.md)의 첫 줄에 들지 않는다).

### NATS JetStream

- **얻는 것**: 기능 표의 다시 읽기와 재전달.\
  보관 정책 셋(Limits, Interest, WorkQueue)을 고른다([Retention policies](https://docs.nats.io/learn/jetstream/retention-policies)).
- **내주는 것**: dead-letter queue가 없다(기능 표).\
  메모리 저장은 재시작하면 잃는다([Streams](https://docs.nats.io/nats-concepts/jetstream/streams)).
- **잃지 않는 설정**:
  - 클러스터: 서버 셋 이상(복제 3은 서버 셋에 사본을 하나씩 둔다).
  - 이번 설계에서: JetStream stream의 파일 저장과 복제 3, 받는 쪽은 처리한 뒤 ack한다([Acknowledgment](https://docs.nats.io/learn/jetstream/acknowledgment)).
  - 기본은 복제 1이라 그 서버가 죽으면 함께 멈춘다([Streams](https://docs.nats.io/nats-concepts/jetstream/streams)).
  - 복제 3이면 확인(PubAck)을 받은 메시지는 복제본의 과반에 저장된 뒤라 서버 하나를 잃어도 남는다([Surviving node loss](https://docs.nats.io/learn/jetstream/surviving-node-loss)).

### 클라우드 큐 (SQS, OCI Queue)

- **얻는 것**: 브로커를 직접 운영하지 않는다(이 문서들의 전제 밖).\
  받은 메시지는 정한 시간 동안 다른 소비자에게 보이지 않고, 지우지 않으면 다시 보인다([visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html)).\
  정한 횟수를 넘기면 dead-letter queue로 옮긴다([SQS DLQ](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html), [OCI Queue](https://docs.oracle.com/en-us/iaas/Content/queue/overview.htm)).\
  SQS FIFO 큐는 순서를 지키고, 5분의 중복 제거 간격 안에서 중복을 들이지 않는다(제품의 한도, [SQS FIFO 큐](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html), [FIFO 중복 제거](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html)).\
  그래도 받는 쪽의 멱등은 [동기 호출인가 메시지인가](../service-to-service/02-sync-call-or-message.md)대로 그대로 필요하다.
- **내주는 것**: SQS 표준 큐는 같은 메시지가 두 번 오거나 순서가 바뀔 수 있다([SQS 표준 큐](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)).\
  망 밖으로 나가므로 TLS를 쓴다([암호화](../service-to-service/04-encryption.md)).\
  크기와 보관 기간의 한도는 [규모에 따라 달라지는 것](03-limits-by-scale.md).
- **잃지 않는 설정**: 제품이 맡는다.\
  SQS는 확인 전에 여러 가용 영역에 저장한다([SQS 표준 큐](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)).\
  OCI Queue는 받는 쪽이 꺼져 있어도 메시지를 잃지 않는다고 적는다([OCI Queue](https://docs.oracle.com/en-us/iaas/Content/queue/overview.htm)).

## 아직 정하지 않은 것

- 기능 표의 "확인하지 않았다" 칸은 공식 문서에서 확인하면 그 칸을 고친다.

## 관련 cs 주제

- [distributed/17-queues-logs-and-delivery-semantics](../../../cs/distributed/17-queues-logs-and-delivery-semantics/)
- [distributed/18-consumer-failure-handling](../../../cs/distributed/18-consumer-failure-handling/)
- [distributed/21-kafka-internals](../../../cs/distributed/21-kafka-internals/)
- [distributed/09-quorums](../../../cs/distributed/09-quorums/)
- RabbitMQ·Redis Streams·NATS JetStream 전용 — 주제 없음 — 쓸 것.

## 관련 실험

- 없음.\
  메시징 실험(아직 하지 않음)이 이 표의 크기 있는 대가를 잴 것이다.
