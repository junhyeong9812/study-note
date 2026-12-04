"""받는 쪽 — 승인 사건마다 포인트를 적립한다. 같은 메시지를 다시 받아도 한 번만 처리한다."""

from orders.application.ports import PointsLedger
from orders.domain.points import earns_points, points_for


class PointsConsumer:
    def __init__(self, ledger: PointsLedger):
        self._ledger = ledger

    def consume(self, message):
        if self._ledger.has_processed(message["message_id"]):
            return  # 적어도 한 번 전달 — 다시 온 것은 이미 처리했다
        points = points_for(message["amount"]) if earns_points(message["status"]) else 0
        self._ledger.record(message["message_id"], message["customer_id"], points)

    def points_of(self, customer_id):
        return self._ledger.points_of(customer_id)
