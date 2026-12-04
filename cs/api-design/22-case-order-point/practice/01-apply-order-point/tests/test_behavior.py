"""동작 테스트 — 조립 지점(build · new_memory_store)으로 조립한 앱에 요청 사전을 보내고 응답과 저장소를 본다.

저장소는 제출물의 메모리 저장소다. 상태는 포트의 읽기(balance_of · find_order · find_ledger)로만 본다.
"""
import threading
import time
from contextlib import contextmanager

import pytest

from orderpoint.bootstrap import build, new_memory_store

BALANCES = {"user-1": 5000, "user-2": 1000}
ORDERS = [
    {"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000},
    {"order_id": "order-2", "owner_id": "user-1", "total_amount": 2000},
    {"order_id": "order-3", "owner_id": "user-2", "total_amount": 10000},
]


def fresh():
    store = new_memory_store(dict(BALANCES), [dict(order) for order in ORDERS])
    return build(store), store


def apply_request(order_id, amount, requester_id="user-1", **body_extra):
    return {
        "method": "POST",
        "path": f"/orders/{order_id}/point",
        "requester_id": requester_id,
        "body": {"use_point_amount": amount, **body_extra},
    }


def applied(order_id, amount):
    return {"status": 200, "body": {"order_id": order_id, "used_point_amount": amount}}


def rejected(status, code):
    return {"status": status, "body": {"error": code}}


def state(store, order_id="order-1", user_id="user-1"):
    """(잔액, 주문의 used_point, 원장 줄) — 한 번에 견주려고 묶는다."""
    return (store.balance_of(user_id), store.find_order(order_id)["used_point"], store.find_ledger(order_id))


# --- 적용 ---------------------------------------------------------------------------------


def test_apply_deducts_balance_records_order_and_writes_ledger():
    app, store = fresh()
    assert app.handle(apply_request("order-1", 3000)) == applied("order-1", 3000)
    assert state(store) == (2000, 3000, {"order_id": "order-1", "user_id": "user-1", "amount": 3000}), (
        "잔액 5000 → 2000 · 주문의 used_point 3000 · 원장 한 줄(누가 · 얼마)이 함께 남아야 한다"
    )


def test_whole_balance_can_be_used():
    app, store = fresh()
    assert app.handle(apply_request("order-1", 5000)) == applied("order-1", 5000)
    assert store.balance_of("user-1") == 0


# --- 멱등: 같은 주문에 다시 오면 ------------------------------------------------------------


def test_retry_with_same_amount_replays_first_answer_and_deducts_once():
    app, store = fresh()
    first = app.handle(apply_request("order-1", 3000))
    second = app.handle(apply_request("order-1", 3000))
    assert second == first == applied("order-1", 3000), "같은 주문 + 같은 금액의 재요청은 첫 응답과 같은 200 이다"
    assert store.balance_of("user-1") == 2000, "재요청이 한 번 더 차감했다 — 주문당 적용은 한 번이다"


def test_retry_with_different_amount_is_conflict_and_changes_nothing():
    app, store = fresh()
    app.handle(apply_request("order-1", 3000))
    assert app.handle(apply_request("order-1", 1000)) == rejected(409, "point_already_applied")
    assert state(store) == (2000, 3000, {"order_id": "order-1", "user_id": "user-1", "amount": 3000})


# --- 잔액 부족 ------------------------------------------------------------------------------


def test_insufficient_point_changes_nothing():
    app, store = fresh()
    assert app.handle(apply_request("order-1", 5001)) == rejected(422, "insufficient_point")
    assert state(store) == (5000, 0, None), "잔액 부족이면 잔액 · 주문 · 원장 어디에도 흔적이 없어야 한다"


def test_after_insufficient_point_the_same_order_can_still_apply():
    app, store = fresh()
    app.handle(apply_request("order-1", 6000))
    assert app.handle(apply_request("order-1", 3000)) == applied("order-1", 3000), (
        "잔액 부족으로 거절된 주문에 다시 적용하지 못한다 — 거절된 요청의 원장이 남아 있는지 본다"
    )
    assert store.balance_of("user-1") == 2000


# --- 입력 · 권한 · 길 ----------------------------------------------------------------------


@pytest.mark.parametrize("amount", [0, -100, "3000", 1.5, True, None])
def test_amount_must_be_positive_integer(amount):
    app, store = fresh()
    assert app.handle(apply_request("order-1", amount)) == rejected(400, "invalid_amount")
    assert state(store) == (5000, 0, None)


def test_missing_amount_is_invalid():
    app, store = fresh()
    request = apply_request("order-1", 3000)
    request["body"] = {}
    assert app.handle(request) == rejected(400, "invalid_amount")


def test_amount_over_order_total_is_rejected():
    app, store = fresh()
    assert app.handle(apply_request("order-2", 2001)) == rejected(400, "amount_exceeds_order_total")
    assert state(store, "order-2") == (5000, 0, None)
    assert app.handle(apply_request("order-2", 2000)) == applied("order-2", 2000), "주문 총액까지는 쓸 수 있다"


def test_unknown_order_is_not_found():
    app, _ = fresh()
    assert app.handle(apply_request("order-404", 1000)) == rejected(404, "order_not_found")


def test_only_order_owner_can_apply_even_if_body_names_the_owner():
    app, store = fresh()
    response = app.handle(apply_request("order-1", 500, requester_id="user-2", user_id="user-1"))
    assert response == rejected(403, "not_order_owner"), "요청자는 requester_id 로만 정한다 — 바디의 user_id 는 판정 근거가 아니다"
    assert (store.balance_of("user-1"), store.balance_of("user-2")) == (5000, 1000)


def test_points_come_from_the_order_owner_not_from_body_user():
    app, store = fresh()
    assert app.handle(apply_request("order-1", 500, user_id="user-2")) == applied("order-1", 500)
    assert (store.balance_of("user-1"), store.balance_of("user-2")) == (4500, 1000), (
        "바디의 user_id 를 보고 다른 사람의 포인트를 뺐다 — 포인트는 주문의 주인(owner_id)에게서 뺀다"
    )


def test_missing_requester_is_unauthenticated():
    app, store = fresh()
    request = apply_request("order-1", 500)
    del request["requester_id"]
    assert app.handle(request) == rejected(401, "unauthenticated")
    assert store.balance_of("user-1") == 5000


@pytest.mark.parametrize(
    "method, path",
    [("GET", "/orders/order-1/point"), ("POST", "/orders/order-1"), ("POST", "/orders/order-1/point/extra"), ("POST", "/users/user-1/point")],
)
def test_other_routes_are_not_found(method, path):
    app, store = fresh()
    request = apply_request("order-1", 500)
    request.update(method=method, path=path)
    assert app.handle(request) == rejected(404, "route_not_found")
    assert store.balance_of("user-1") == 5000


# --- 동시에 -----------------------------------------------------------------------------------


class TakingTurns:
    """제출물의 메모리 저장소를 감싸, 포트의 메서드를 부르기 앞뒤로 다른 스레드에 차례를 넘긴다(time.sleep(0)).

    저장소가 하는 일은 하나도 바꾸지 않는다 — 스레드가 메서드 사이에 끼어드는 틈만 늘 만든다.
    이것이 없으면 짧은 요청 하나가 차례를 한 번도 넘기지 않고 끝나, 잠금이 없는 저장소도 우연히 통과한다.
    포트의 일곱 메서드는 클래스에 직접 둔다 — 포트를 `@runtime_checkable` Protocol 로 두고 isinstance 로
    확인하는 답은 클래스에 정의된 메서드만 본다(__getattr__ 로 내주는 이름은 보지 않는다).
    """

    def __init__(self, store):
        self._store = store

    def _in_turns(self, name, arguments, keywords):
        time.sleep(0)
        result = getattr(self._store, name)(*arguments, **keywords)
        time.sleep(0)
        return result

    @contextmanager
    def transaction(self, *arguments, **keywords):
        time.sleep(0)
        with self._store.transaction(*arguments, **keywords) as opened:
            time.sleep(0)
            yield opened
            time.sleep(0)

    def find_order(self, *arguments, **keywords):
        return self._in_turns("find_order", arguments, keywords)

    def find_ledger(self, *arguments, **keywords):
        return self._in_turns("find_ledger", arguments, keywords)

    def insert_ledger(self, *arguments, **keywords):
        return self._in_turns("insert_ledger", arguments, keywords)

    def deduct_balance_if_enough(self, *arguments, **keywords):
        return self._in_turns("deduct_balance_if_enough", arguments, keywords)

    def record_used_point(self, *arguments, **keywords):
        return self._in_turns("record_used_point", arguments, keywords)

    def balance_of(self, *arguments, **keywords):
        return self._in_turns("balance_of", arguments, keywords)

    def __getattr__(self, name):
        """포트 밖의 속성은 그대로 넘긴다(부를 수 있는 것이면 앞뒤로 차례를 넘긴다)."""
        attribute = getattr(self._store, name)
        if not callable(attribute):
            return attribute

        def call(*arguments, **keywords):
            time.sleep(0)
            result = attribute(*arguments, **keywords)
            time.sleep(0)
            return result

        return call


def run_together(app, requests):
    """요청들을 스레드마다 하나씩, 출발선(Barrier)에서 한꺼번에 보낸다 — 응답은 요청의 차례대로."""
    responses = [None] * len(requests)
    barrier = threading.Barrier(len(requests))

    def send(index):
        barrier.wait()
        responses[index] = app.handle(requests[index])

    threads = [threading.Thread(target=send, args=(index,)) for index in range(len(requests))]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=4)
    assert all(not thread.is_alive() for thread in threads), "동시 요청이 4초 안에 끝나지 않았다 — 잠금을 놓지 않는 길을 본다"
    return responses


def test_same_order_at_the_same_moment_is_applied_once():
    store = new_memory_store(dict(BALANCES), [dict(order) for order in ORDERS])
    app = build(TakingTurns(store))
    responses = run_together(app, [apply_request("order-1", 3000) for _ in range(16)])
    assert responses == [applied("order-1", 3000)] * 16, (
        f"같은 주문 + 같은 금액이 동시에 와도 모두 같은 200 이다 — 받은 응답: {responses}. 메모리 저장소가 트랜잭션을 한 번에 하나씩 돌리는지(잠금 하나가 블록 전체를 감싸는지), 되돌리기가 다른 트랜잭션의 쓰기까지 덮지 않는지 본다"
    )
    assert state(store) == (2000, 3000, {"order_id": "order-1", "user_id": "user-1", "amount": 3000}), (
        f"동시에 와도 한 번만 차감한다 — (잔액, used_point, 원장) = {state(store)}. 메모리 저장소가 트랜잭션을 한 번에 하나씩 돌리는지(잠금 하나가 블록 전체를 감싸는지), 되돌리기가 다른 트랜잭션의 쓰기까지 덮지 않는지 본다"
    )


def test_many_orders_at_the_same_moment_never_overdraw():
    balances = {"user-9": 10000}
    orders = [{"order_id": f"order-{index}", "owner_id": "user-9", "total_amount": 5000} for index in range(12)]
    store = new_memory_store(balances, orders)
    app = build(TakingTurns(store))
    responses = run_together(app, [apply_request(order["order_id"], 3000, requester_id="user-9") for order in orders])

    succeeded = [order["order_id"] for order, response in zip(orders, responses) if response["status"] == 200]
    refused = [response for response in responses if response["status"] != 200]
    assert len(succeeded) == 3, f"잔액 10000 에 3000 짜리 12건 — 3건만 성공해야 한다(성공 {len(succeeded)}건). 메모리 저장소가 트랜잭션을 한 번에 하나씩 돌리는지(잠금 하나가 블록 전체를 감싸는지), 되돌리기가 다른 트랜잭션의 쓰기까지 덮지 않는지 본다"
    assert refused == [rejected(422, "insufficient_point")] * 9, f"나머지 9건은 422 insufficient_point 다 — 받은 거절: {refused}"
    assert store.balance_of("user-9") == 1000, f"10000 - 3000 × 3 = 1000 이어야 한다(남은 잔액 {store.balance_of('user-9')}). 메모리 저장소가 트랜잭션을 한 번에 하나씩 돌리는지(잠금 하나가 블록 전체를 감싸는지), 되돌리기가 다른 트랜잭션의 쓰기까지 덮지 않는지 본다"
    ledger_total = sum((store.find_ledger(order["order_id"]) or {"amount": 0})["amount"] for order in orders)
    assert ledger_total == 10000 - store.balance_of("user-9"), f"원장의 합과 빠진 잔액이 맞지 않는다(대사 불일치). 메모리 저장소가 트랜잭션을 한 번에 하나씩 돌리는지(잠금 하나가 블록 전체를 감싸는지), 되돌리기가 다른 트랜잭션의 쓰기까지 덮지 않는지 본다"
    for order in orders:
        recorded = store.find_order(order["order_id"])["used_point"]
        assert recorded == (3000 if order["order_id"] in succeeded else 0), f"{order['order_id']} 의 used_point 가 {recorded}"
