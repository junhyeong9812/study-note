"""메모리 저장소 — 주문과 아웃박스를 한 곳에 두고, 작업 단위가 commit 할 때 한꺼번에 반영한다."""

import copy

from orders.application.ports import OrderStore, UnitOfWork


class MemoryUnitOfWork(UnitOfWork):
    def __init__(self, store):
        self._store = store
        self._orders = {}
        self._messages = []

    def save_order(self, order_id, order):
        self._orders[order_id] = copy.deepcopy(order)

    def add_outbox(self, message):
        self._messages.append(copy.deepcopy(message))

    def commit(self):
        self._store._apply(self._orders, self._messages)
        self._orders, self._messages = {}, []

    def rollback(self):
        self._orders, self._messages = {}, []


class MemoryOrderStore(OrderStore):
    def __init__(self):
        self._orders = {}
        self._outbox = []  # [메시지, 표시 여부] — commit 된 차례
        self._published = set()

    def begin(self):
        return MemoryUnitOfWork(self)

    def _apply(self, orders, messages):
        self._orders.update(orders)
        self._outbox.extend(messages)

    def load_order(self, order_id):
        return copy.deepcopy(self._orders.get(order_id))

    def pending_outbox(self):
        return [copy.deepcopy(message) for message in self._outbox if message["message_id"] not in self._published]

    def mark_published(self, message_id):
        self._published.add(message_id)
