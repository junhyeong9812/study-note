"""테스트가 끼워 넣는 가짜 저장소 — 문제 글의 PointStore 꼴을 따른다(제출물의 infra 를 쓰지 않는다).

DB 의 세 장치를 흉내 낸다: 조건부 차감(바꾼 행 수) · order_id UNIQUE(넣었는가) · 트랜잭션(블록이 예외로 끝나면 전부 되돌린다).
그리고 테스트가 보고 싶은 것을 남긴다.
  - 트랜잭션 밖에서 한 쓰기 · 트랜잭션 안에서 다시 연 트랜잭션
  - 쓰기가 있었던 트랜잭션의 수
  - 정해 둔 쓰기에서 저장소가 죽기(fail_on — 프로세스가 그 줄에서 끊긴 것과 같다)
  - 낡은 사전 조회(stale_reads — 원장을 넣어 보기 전까지 find_ledger 는 None, find_order 의 used_point 는 0 을 낸다.
    사전 조회와 삽입 사이에 다른 요청이 먼저 원장을 넣은 TOCTOU 를 그대로 만든다 — 그것을 알려 주는 것은 insert_ledger 의 False 뿐이다)
  - 조회로는 넉넉한데 차감은 0 행(balance_taken_at_deduct — 다른 요청이 차감 직전에 잔액을 가져간 순간.
    balance_of 는 넉넉하다고 답하지만 deduct_balance_if_enough 는 빼지 않고 0 을 낸다 — 판정은 바꾼 행 수로 한다)
"""
import copy
from contextlib import contextmanager


class StoreFailure(Exception):
    """정해 둔 자리에서 저장소가 죽었다."""


class RecordingStore:
    def __init__(self, balances, orders, ledger=(), fail_on=None, stale_reads=False, balance_taken_at_deduct=False):
        self.balances = dict(balances)
        self.orders = {order["order_id"]: {"used_point": 0, **order} for order in orders}
        self.ledger = {entry["order_id"]: dict(entry) for entry in ledger}
        self.fail_on = fail_on
        self.stale_reads = stale_reads
        self.balance_taken_at_deduct = balance_taken_at_deduct
        self.insert_attempted = set()
        self.deduct_attempts = []  # (user_id, amount) — 조건부 차감을 불렀는지 본다
        self.writes_outside_transaction = []
        self.nested_transactions = 0
        self.transactions_with_writes = 0
        self._open = None  # 열린 트랜잭션: {"snapshot": ..., "writes": 쓰기 수}

    # --- 테스트가 보는 것 -------------------------------------------------------------------

    def problems(self):
        """트랜잭션 규칙을 어긴 것 — 비어 있어야 한다."""
        found = []
        if self.writes_outside_transaction:
            found.append(f"트랜잭션 밖에서 썼다: {self.writes_outside_transaction}")
        if self.nested_transactions:
            found.append(f"트랜잭션 안에서 트랜잭션을 다시 열었다({self.nested_transactions}번) — 요청 하나는 트랜잭션 하나다")
        return found

    # --- PointStore ---------------------------------------------------------------------------

    @contextmanager
    def transaction(self):
        if self._open is not None:
            self.nested_transactions += 1
            raise RuntimeError("트랜잭션 안에서 트랜잭션을 다시 열었다")
        self._open = {"snapshot": self._snapshot(), "writes": 0}
        try:
            yield
        except BaseException:
            self._restore(self._open["snapshot"])
            raise
        finally:
            if self._open["writes"]:
                self.transactions_with_writes += 1
            self._open = None

    def find_order(self, order_id):
        order = self.orders.get(order_id)
        if order is None:
            return None
        if self.stale_reads and order_id not in self.insert_attempted:
            return dict(order, used_point=0)
        return dict(order)

    def find_ledger(self, order_id):
        if self.stale_reads and order_id not in self.insert_attempted:
            return None
        entry = self.ledger.get(order_id)
        return dict(entry) if entry is not None else None

    def insert_ledger(self, order_id, user_id, amount):
        self._before_write("insert_ledger", order_id)
        self.insert_attempted.add(order_id)
        if order_id in self.ledger:
            return False
        self.ledger[order_id] = {"order_id": order_id, "user_id": user_id, "amount": amount}
        return True

    def deduct_balance_if_enough(self, user_id, amount):
        self._before_write("deduct_balance_if_enough", user_id)
        self.deduct_attempts.append((user_id, amount))
        if self.balance_taken_at_deduct or self.balances.get(user_id, 0) < amount:
            return 0
        self.balances[user_id] -= amount
        return 1

    def record_used_point(self, order_id, amount):
        self._before_write("record_used_point", order_id)
        self.orders[order_id]["used_point"] = amount

    def balance_of(self, user_id):
        return self.balances.get(user_id, 0)

    # --- 속 ---------------------------------------------------------------------------------

    def _before_write(self, name, target):
        if self.fail_on == name:
            raise StoreFailure(f"{name} 에서 저장소가 죽었다(테스트가 정해 둔 자리)")
        if self._open is None:
            self.writes_outside_transaction.append(f"{name}({target})")
        else:
            self._open["writes"] += 1

    def _snapshot(self):
        return copy.deepcopy((self.balances, self.orders, self.ledger))

    def _restore(self, snapshot):
        self.balances, self.orders, self.ledger = copy.deepcopy(snapshot)
