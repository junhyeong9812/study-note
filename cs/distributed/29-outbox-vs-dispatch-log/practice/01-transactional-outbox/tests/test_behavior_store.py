"""동작 — 기본 저장소(new_memory_store)가 저장소 포트의 약속을 지키는가.

작업 단위는 commit 해야 남고, commit 전에 버리면 아무것도 남지 않는다. 끝난 작업 단위는 다시 쓰지 못한다.
저장할 때와 읽을 때 값을 복사한다. 가짜 저장소(fake_ports)가 지키는 것과 같은 약속을 infra 의 저장소도 지켜야 한다.
"""

import pytest

from orders.bootstrap import new_memory_store


def message(message_id, order_id="order-1", status="PENDING"):
    return {"message_id": message_id, "order_id": order_id, "status": status, "customer_id": "customer-1", "amount": 10_000}


def test_nothing_is_visible_until_commit():
    store = new_memory_store()
    unit_of_work = store.begin()
    unit_of_work.save_order("order-1", {"status": "PENDING"})
    unit_of_work.add_outbox(message("message-1"))
    assert store.load_order("order-1") is None, "commit 하기 전의 주문이 보인다 — 작업 단위의 쓰기는 commit 에서 한꺼번에 남는다"
    assert store.pending_outbox() == [], "commit 하기 전의 아웃박스 메시지가 보인다(발행기가 일어나지 않은 전이를 내보낸다)"
    unit_of_work.commit()
    assert store.load_order("order-1") == {"status": "PENDING"}
    assert store.pending_outbox() == [message("message-1")]


def test_a_rolled_back_unit_of_work_leaves_nothing():
    store = new_memory_store()
    unit_of_work = store.begin()
    unit_of_work.save_order("order-1", {"status": "PENDING"})
    unit_of_work.add_outbox(message("message-1"))
    unit_of_work.rollback()
    assert store.load_order("order-1") is None, "rollback 한 작업 단위의 주문이 남았다"
    assert store.pending_outbox() == [], "rollback 한 작업 단위의 아웃박스 메시지가 남았다"


def test_rollback_does_not_touch_what_was_committed_before():
    store = new_memory_store()
    first = store.begin()
    first.save_order("order-1", {"status": "PENDING"})
    first.add_outbox(message("message-1"))
    first.commit()
    second = store.begin()
    second.save_order("order-1", {"status": "APPROVED"})
    second.add_outbox(message("message-2", status="APPROVED"))
    second.rollback()
    assert store.load_order("order-1") == {"status": "PENDING"}, "rollback 이 앞서 commit 한 주문까지 바꿨다"
    assert store.pending_outbox() == [message("message-1")]


@pytest.mark.parametrize("finish", ["commit", "rollback"])
@pytest.mark.parametrize("operation", ["save_order", "add_outbox", "commit"])
def test_a_finished_unit_of_work_cannot_be_used_again(finish, operation):
    store = new_memory_store()
    unit_of_work = store.begin()
    unit_of_work.save_order("order-1", {"status": "PENDING"})
    unit_of_work.add_outbox(message("message-1"))
    getattr(unit_of_work, finish)()
    committed_order, committed_outbox = store.load_order("order-1"), store.pending_outbox()
    try:
        if operation == "save_order":
            unit_of_work.save_order("order-2", {"status": "PENDING"})
        elif operation == "add_outbox":
            unit_of_work.add_outbox(message("message-2", order_id="order-2"))
        else:
            unit_of_work.commit()
    except RuntimeError:
        pass
    else:
        pytest.fail(
            f"{finish} 한 작업 단위에 {operation}() 를 불렀는데 RuntimeError 가 나지 않았다 — "
            "끝난 작업 단위는 다시 쓰지 못한다(다음 쓰기는 begin() 으로 새로 연다)"
        )
    assert store.load_order("order-2") is None and store.load_order("order-1") == committed_order, (
        f"{finish} 한 작업 단위의 {operation} 이 저장소에 무언가 남겼다"
    )
    assert store.pending_outbox() == committed_outbox, f"{finish} 한 작업 단위의 {operation} 이 아웃박스에 무언가 남겼다"


def test_saving_copies_the_order_and_the_message():
    store = new_memory_store()
    order = {"status": "PENDING", "lines": ["first"]}
    outbox_message = message("message-1")
    unit_of_work = store.begin()
    unit_of_work.save_order("order-1", order)
    unit_of_work.add_outbox(outbox_message)
    order["status"] = "CHANGED"
    order["lines"].append("second")
    outbox_message["status"] = "CHANGED"
    unit_of_work.commit()
    assert store.load_order("order-1") == {"status": "PENDING", "lines": ["first"]}, (
        "저장한 뒤 바깥에서 고친 주문 객체가 저장소에 샜다 — 저장할 때 복사한다(안쪽 list 까지)"
    )
    assert store.pending_outbox() == [message("message-1")], "저장한 뒤 바깥에서 고친 메시지가 아웃박스에 샜다"


def test_reading_returns_copies():
    store = new_memory_store()
    unit_of_work = store.begin()
    unit_of_work.save_order("order-1", {"status": "PENDING", "lines": ["first"]})
    unit_of_work.add_outbox(message("message-1"))
    unit_of_work.commit()
    loaded = store.load_order("order-1")
    loaded["status"] = "CHANGED"
    loaded["lines"].append("second")
    store.pending_outbox()[0]["status"] = "CHANGED"
    assert store.load_order("order-1") == {"status": "PENDING", "lines": ["first"]}, (
        "불러온 주문 객체를 고쳤더니 저장된 것이 바뀌었다 — 읽을 때 복사한다(안쪽 list 까지)"
    )
    assert store.pending_outbox() == [message("message-1")], "pending_outbox 가 준 메시지를 고쳤더니 아웃박스가 바뀌었다"


def test_pending_outbox_keeps_the_commit_order_and_drops_published_messages():
    store = new_memory_store()
    for message_id in ["message-1", "message-2", "message-3"]:
        unit_of_work = store.begin()
        unit_of_work.add_outbox(message(message_id))
        unit_of_work.commit()
    store.mark_published("message-2")
    assert [item["message_id"] for item in store.pending_outbox()] == ["message-1", "message-3"], (
        "pending_outbox 는 commit 된 차례대로, 표시한 것은 빼고 돌려준다"
    )


def test_each_call_makes_a_new_store():
    first, second = new_memory_store(), new_memory_store()
    unit_of_work = first.begin()
    unit_of_work.save_order("order-1", {"status": "PENDING"})
    unit_of_work.commit()
    assert second.load_order("order-1") is None, "new_memory_store 가 부를 때마다 새 저장소를 만들지 않는다(모듈 전역에 두지 않는다)"
