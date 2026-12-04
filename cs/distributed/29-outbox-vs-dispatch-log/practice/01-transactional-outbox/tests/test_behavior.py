"""동작 — 주문의 전이와 작업 단위: 업무 상태의 저장과 아웃박스 기록은 한 commit 에 함께 든다.

조립 지점(orders.bootstrap.build)에 가짜 저장소 · 가짜 브로커(fake_ports)를 끼워 돌린다.
"""

import pytest

from fake_ports import FakeBroker, FakeStore, StoreFailure
from orders.bootstrap import build


def assemble():
    store, broker = FakeStore(), FakeBroker()
    return build(broker=broker, store=store), store, broker


# --- 전이 ------------------------------------------------------------------------------------


def test_a_placed_order_is_pending_and_each_order_gets_its_own_id():
    app, store, broker = assemble()
    first = app.place_order("customer-1", 10_000)
    second = app.place_order("customer-1", 10_000)
    assert isinstance(first, str) and isinstance(second, str), "place_order 는 주문 id(str)를 돌려준다"
    assert first != second, "주문마다 id 가 달라야 한다"
    assert app.status_of(first) == "PENDING"


def test_orders_move_pending_approved_shipped():
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    app.approve(order_id)
    assert app.status_of(order_id) == "APPROVED"
    app.ship(order_id)
    assert app.status_of(order_id) == "SHIPPED"


@pytest.mark.parametrize("amount", [0, -100, 10.5, "10000"])
def test_an_order_without_a_positive_integer_amount_is_rejected_and_nothing_is_written(amount):
    app, store, broker = assemble()
    with pytest.raises(ValueError):
        app.place_order("customer-1", amount)
    assert store.commits == [], "거절한 주문은 저장소에 아무것도 남기지 않는다"


@pytest.mark.parametrize("steps", [("ship",), ("approve", "approve"), ("approve", "ship", "approve"), ("approve", "ship", "ship")])
def test_a_transition_out_of_order_is_rejected_and_leaves_no_message(steps):
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    for step in steps[:-1]:
        getattr(app, step)(order_id)
    status_before = app.status_of(order_id)
    messages_before = store.committed_messages()
    with pytest.raises(ValueError):
        getattr(app, steps[-1])(order_id)
    assert app.status_of(order_id) == status_before, "거절한 전이는 상태를 바꾸지 않는다"
    assert store.committed_messages() == messages_before, "거절한 전이는 아웃박스에 메시지를 남기지 않는다"


@pytest.mark.parametrize("operation", ["approve", "ship", "status_of"])
def test_an_unknown_order_is_a_lookup_error(operation):
    app, store, broker = assemble()
    with pytest.raises(LookupError):
        getattr(app, operation)("no-such-order")


# --- 한 단위로 쓰기 ---------------------------------------------------------------------------


def test_every_state_change_is_committed_together_with_its_outbox_message():
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    app.approve(order_id)
    app.ship(order_id)
    assert len(store.commits) == 3, (
        f"상태가 바뀔 때마다 commit 은 한 번이다(주문 저장과 아웃박스 기록을 같은 작업 단위로) — commit {len(store.commits)}번"
    )
    for commit, status in zip(store.commits, ["PENDING", "APPROVED", "SHIPPED"]):
        assert commit["orders"] == [order_id], f"{status}: 이 commit 에 주문 저장이 없다 — {commit}"
        assert [(message["order_id"], message["status"]) for message in commit["messages"]] == [(order_id, status)], (
            f"{status}: 주문을 저장한 commit 에 그 전이의 아웃박스 메시지가 하나 함께 들어야 한다 — {commit}"
        )


def test_messages_carry_the_order_and_have_unique_ids():
    app, store, broker = assemble()
    first = app.place_order("customer-1", 10_000)
    second = app.place_order("customer-2", 2_500)
    app.approve(first)
    messages = store.committed_messages()
    assert [(message["order_id"], message["status"], message["customer_id"], message["amount"]) for message in messages] == [
        (first, "PENDING", "customer-1", 10_000),
        (second, "PENDING", "customer-2", 2_500),
        (first, "APPROVED", "customer-1", 10_000),
    ]
    identifiers = [message["message_id"] for message in messages]
    assert len(set(identifiers)) == len(identifiers), f"message_id 는 메시지마다 달라야 한다: {identifiers}"


def test_writing_does_not_publish_by_itself():
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    app.approve(order_id)
    assert broker.published == [], "상태를 바꾸는 쪽은 브로커에 직접 보내지 않는다 — 내보내기는 발행기(relay_once)의 일이다"


@pytest.mark.parametrize("failing_operation", ["save_order", "add_outbox", "commit"])
def test_when_placing_fails_midway_neither_the_order_nor_the_message_remains(failing_operation):
    app, store, broker = assemble()
    store.fail_next(failing_operation)
    with pytest.raises(StoreFailure):
        app.place_order("customer-1", 10_000)
    assert store.committed_messages() == [], f"{failing_operation} 이 실패했는데 아웃박스 메시지가 남았다"
    assert store.commits == [], f"{failing_operation} 이 실패했는데 무언가 commit 됐다(주문만 따로 남는 구현)"


@pytest.mark.parametrize("failing_operation", ["save_order", "add_outbox", "commit"])
@pytest.mark.parametrize("transition", ["approve", "ship"])
def test_when_a_transition_fails_midway_the_status_and_the_outbox_stay_as_before(transition, failing_operation):
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    if transition == "ship":
        app.approve(order_id)
    status_before = app.status_of(order_id)
    messages_before = store.committed_messages()
    store.fail_next(failing_operation)
    with pytest.raises(StoreFailure):
        getattr(app, transition)(order_id)
    assert app.status_of(order_id) == status_before, (
        f"{transition} 의 {failing_operation} 이 실패했는데 상태가 바뀌었다 — 저장만 되고 아웃박스가 빠진 것과 같다"
    )
    assert store.committed_messages() == messages_before, (
        f"{transition} 의 {failing_operation} 이 실패했는데 아웃박스 메시지가 남았다 — 일어나지 않은 전이가 나간다"
    )
    getattr(app, transition)(order_id)
    assert app.status_of(order_id) != status_before, "실패한 뒤 다시 부르면 전이가 된다"


def test_a_failed_transition_does_not_leak_through_a_shared_object():
    # 불러온 주문 객체를 고친 뒤 저장이 실패해도, 다음에 불러온 주문은 고치기 전 그대로여야 한다.
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    store.fail_next("commit")
    with pytest.raises(StoreFailure):
        app.approve(order_id)
    assert app.status_of(order_id) == "PENDING"
    app.approve(order_id)
    app.ship(order_id)
    assert app.status_of(order_id) == "SHIPPED"


# --- 기본 저장소(orders/infra) ----------------------------------------------------------------


def test_the_default_memory_store_keeps_orders_and_outbox():
    broker = FakeBroker()
    app = build(broker=broker)
    order_id = app.place_order("customer-1", 10_000)
    app.approve(order_id)
    app.ship(order_id)
    assert app.status_of(order_id) == "SHIPPED"
    assert app.relay_once() == 3
    assert [(message["order_id"], message["status"]) for message in broker.published] == [
        (order_id, "PENDING"),
        (order_id, "APPROVED"),
        (order_id, "SHIPPED"),
    ]
    assert app.relay_once() == 0, "내보내고 표시한 메시지는 다음 차례에 다시 나가지 않는다"


def test_each_build_gets_its_own_default_store():
    first_broker, second_broker = FakeBroker(), FakeBroker()
    first = build(broker=first_broker)
    second = build(broker=second_broker)
    order_id = first.place_order("customer-1", 10_000)
    assert second.relay_once() == 0, "build 마다 저장소가 따로다(모듈 전역에 두지 않는다)"
    with pytest.raises(LookupError):
        second.status_of(order_id)
    assert first.relay_once() == 1


def test_build_without_a_store_uses_new_memory_store(monkeypatch):
    # store 가 None 이면 build 는 new_memory_store() 로 저장소를 만든다 — 그 저장소의 약속은 test_behavior_store.py 가 본다.
    import orders.bootstrap

    made = []

    def recording_new_memory_store():
        made.append(FakeStore())
        return made[-1]

    monkeypatch.setattr(orders.bootstrap, "new_memory_store", recording_new_memory_store)
    app = build(broker=FakeBroker())
    assert len(made) == 1, "build(store=None) 이 new_memory_store() 를 한 번 불러 저장소를 만들어야 한다"
    app.place_order("customer-1", 10_000)
    assert len(made[0].commits) == 1, "build 가 new_memory_store() 로 만든 저장소를 쓰지 않는다"
