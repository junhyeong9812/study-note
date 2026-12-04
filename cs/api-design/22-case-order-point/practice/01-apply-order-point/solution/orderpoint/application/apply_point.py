"""유스케이스 — 주문에 포인트를 적용한다(원장 한 줄 · 잔액 차감 · 주문 기록을 한 트랜잭션으로)."""
from orderpoint.application.point_store import PointStore
from orderpoint.domain.order import Order
from orderpoint.domain.point_use import PointUse
from orderpoint.domain.rejections import InsufficientPoint, OrderNotFound


class _LedgerAlreadyExists(Exception):
    """원장에 같은 주문이 이미 있다 — 사전 조회 뒤에 다른 요청이 먼저 넣었다(TOCTOU)."""


def _point_use_of(ledger_row: dict) -> PointUse:
    return PointUse(ledger_row["order_id"], ledger_row["user_id"], ledger_row["amount"])


class ApplyPoint:
    def __init__(self, store: PointStore):
        self._store = store

    def execute(self, order_id: str, requester_id: str, amount: int) -> PointUse:
        order_row = self._store.find_order(order_id)
        if order_row is None:
            raise OrderNotFound()
        order = Order(order_row["order_id"], order_row["owner_id"], order_row["total_amount"], order_row["used_point"])
        order.check_point_use(requester_id, amount)

        # 사전 조회는 방어가 아니라 최적화다 — 뻔한 재요청을 트랜잭션 없이 싸게 돌려보낸다.
        recorded = self._store.find_ledger(order_id)
        if recorded is not None:
            return _point_use_of(recorded).answer_retry(amount)

        try:
            with self._store.transaction():
                # 방어는 원장의 UNIQUE — 사전 조회와 이 줄 사이에 다른 요청이 끼어들었어도 한 번만 넣힌다.
                if not self._store.insert_ledger(order_id, order.owner_id, amount):
                    raise _LedgerAlreadyExists()
                # 확인과 차감이 한 동작 — 잔액을 읽어 앱에서 빼지 않는다.
                if self._store.deduct_balance_if_enough(order.owner_id, amount) == 0:
                    raise InsufficientPoint()  # 예외로 블록을 나가 방금 넣은 원장도 되돌린다
                self._store.record_used_point(order_id, amount)
        except _LedgerAlreadyExists:
            return _point_use_of(self._store.find_ledger(order_id)).answer_retry(amount)
        return PointUse(order_id, order.owner_id, amount)
