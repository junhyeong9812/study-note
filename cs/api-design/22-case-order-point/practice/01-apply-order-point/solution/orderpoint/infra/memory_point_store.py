"""메모리 저장소 — DB 의 세 장치(조건부 UPDATE · UNIQUE · 트랜잭션)를 메모리로 흉내 낸다.

잠금 하나(RLock)가 트랜잭션 전체를 감싼다 — 트랜잭션은 한 번에 하나씩 돈다(직렬).
되돌리기는 쓰기마다 남긴 되돌림 목록을 거꾸로 돌린다.
"""
import threading
from contextlib import contextmanager


class MemoryPointStore:
    def __init__(self, balances, orders):
        self._lock = threading.RLock()
        self._balances = dict(balances)
        self._orders = {
            order["order_id"]: {
                "order_id": order["order_id"],
                "owner_id": order["owner_id"],
                "total_amount": order["total_amount"],
                "used_point": order.get("used_point", 0),
            }
            for order in orders
        }
        self._ledger = {}
        self._undo_steps = None  # 열린 트랜잭션의 되돌림 목록 · 닫혀 있으면 None

    @contextmanager
    def transaction(self):
        with self._lock:
            if self._undo_steps is not None:
                raise RuntimeError("트랜잭션 안에서 트랜잭션을 다시 열 수 없다")
            self._undo_steps = []
            try:
                yield
            except BaseException:
                for undo in reversed(self._undo_steps):
                    undo()
                raise
            finally:
                self._undo_steps = None

    def _remember(self, undo):
        if self._undo_steps is not None:
            self._undo_steps.append(undo)

    def find_order(self, order_id):
        with self._lock:
            order = self._orders.get(order_id)
            return dict(order) if order is not None else None

    def find_ledger(self, order_id):
        with self._lock:
            entry = self._ledger.get(order_id)
            return dict(entry) if entry is not None else None

    def insert_ledger(self, order_id, user_id, amount):
        with self._lock:
            if order_id in self._ledger:
                return False
            self._ledger[order_id] = {"order_id": order_id, "user_id": user_id, "amount": amount}
            self._remember(lambda: self._ledger.pop(order_id))
            return True

    def deduct_balance_if_enough(self, user_id, amount):
        with self._lock:
            balance = self._balances.get(user_id, 0)
            if balance < amount:
                return 0
            self._balances[user_id] = balance - amount
            self._remember(lambda: self._balances.__setitem__(user_id, self._balances[user_id] + amount))
            return 1

    def record_used_point(self, order_id, amount):
        with self._lock:
            order = self._orders[order_id]
            previous = order["used_point"]
            order["used_point"] = amount
            self._remember(lambda: order.__setitem__("used_point", previous))

    def balance_of(self, user_id):
        with self._lock:
            return self._balances.get(user_id, 0)
