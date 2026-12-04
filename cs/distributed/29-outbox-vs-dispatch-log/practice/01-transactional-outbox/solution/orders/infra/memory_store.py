"""메모리 저장소 — 주문과 아웃박스를 한 곳에 두고, 작업 단위가 commit 할 때 한꺼번에 반영한다."""

import copy

from orders.application.ports import OrderStore, UnitOfWork


class UnitOfWorkFinished(RuntimeError):
    """commit 이나 rollback 을 한 작업 단위를 다시 쓰려 했다 — 다음 쓰기는 begin() 으로 새로 연다."""


class MemoryUnitOfWork(UnitOfWork):
    def __init__(self, store):
        self._store = store
        self._orders = {}
        self._messages = []
        self._finished = False

    def save_order(self, order_id, order):
        self._check_open("save_order")
        self._orders[order_id] = copy.deepcopy(order)

    def add_outbox(self, message):
        self._check_open("add_outbox")
        self._messages.append(copy.deepcopy(message))

    def commit(self):
        self._check_open("commit")
        self._finished = True
        self._store._apply(self._orders, self._messages)
        self._orders, self._messages = {}, []

    def rollback(self):
        # 끝난 작업 단위의 rollback 은 아무 일도 하지 않는다(commit 이 실패한 뒤 부르는 길).
        self._finished = True
        self._orders, self._messages = {}, []

    def _check_open(self, operation):
        if self._finished:
            raise UnitOfWorkFinished(f"이미 끝난 작업 단위에 {operation} 을 불렀다")


class MemoryOrderStore(OrderStore):
    def __init__(self):
        self._orders = {}
        self._outbox = []  # commit 된 메시지 — 들어간 차례(오래된 것부터)
        self._published = set()  # 표시한 message_id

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
