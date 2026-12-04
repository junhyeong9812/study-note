"""발행기 — 아웃박스에서 꺼내 내보내고, 내보낼 때마다 하나씩 표시한다."""

from orders.application.ports import Broker, OrderStore


class OutboxRelay:
    def __init__(self, store: OrderStore, broker: Broker):
        self._store = store
        self._broker = broker

    def relay_once(self):
        """한 차례 — 실패하면 그 자리에서 멈추고 예외를 올린다. 표시하지 못한 것은 다음 차례에 다시 나간다."""
        published = 0
        for message in self._store.pending_outbox():
            self._broker.publish(message)
            # 표시를 차례 끝에 몰지 않는다 — 중간에 죽으면 앞의 것이 전부 다시 나간다(재발행 폭주).
            self._store.mark_published(message["message_id"])
            published += 1
        return published
