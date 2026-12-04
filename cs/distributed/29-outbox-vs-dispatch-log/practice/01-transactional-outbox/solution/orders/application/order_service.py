"""주문 바꾸기 — 업무 상태의 저장과 아웃박스 기록을 한 작업 단위로 쓴다."""

import uuid

from orders.application.ports import OrderStore
from orders.domain.order import Order


class OrderNotFound(LookupError):
    """없는 주문."""


class OrderService:
    def __init__(self, store: OrderStore):
        self._store = store

    def place_order(self, customer_id, amount):
        order = Order.place(uuid.uuid4().hex, customer_id, amount)
        self._save_with_message(order)
        return order.order_id

    def approve(self, order_id):
        self._save_with_message(self._load(order_id).approve())

    def ship(self, order_id):
        self._save_with_message(self._load(order_id).ship())

    def status_of(self, order_id):
        return self._load(order_id).status

    def _load(self, order_id):
        order = self._store.load_order(order_id)
        if order is None:
            raise OrderNotFound(f"없는 주문: {order_id}")
        return order

    def _save_with_message(self, order):
        # 둘이 같은 commit 에 들어야 한다 — 주문만 남으면 그 전이는 영영 나가지 않는다(유실).
        unit_of_work = self._store.begin()
        try:
            unit_of_work.save_order(order.order_id, order)
            unit_of_work.add_outbox(order.event_message(uuid.uuid4().hex))
            unit_of_work.commit()
        except BaseException:
            unit_of_work.rollback()
            raise
