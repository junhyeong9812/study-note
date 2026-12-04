"""받는 쪽의 메모리 기록 — 처리한 message_id 와 고객별 포인트."""

from orders.application.ports import PointsLedger


class MemoryPointsLedger(PointsLedger):
    def __init__(self):
        self._processed = set()
        self._points = {}

    def has_processed(self, message_id):
        return message_id in self._processed

    def record(self, message_id, customer_id, points):
        self._processed.add(message_id)
        self._points[customer_id] = self._points.get(customer_id, 0) + points

    def points_of(self, customer_id):
        return self._points.get(customer_id, 0)
