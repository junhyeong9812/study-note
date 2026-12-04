"""동작 — 받는 쪽(consume): 승인 사건마다 포인트를 적립하고, 같은 메시지를 다시 받아도 한 번만 처리한다.

메시지는 가짜 브로커가 받은 것을 테스트가 손으로 건넨다 — 같은 것을 두 번 건네 중복 전달을 만든다.
"""

import pytest

from fake_ports import FakeBroker, FakeStore, StoreFailure
from orders.bootstrap import build


def assemble():
    store, broker = FakeStore(), FakeBroker()
    return build(broker=broker, store=store), store, broker


def deliver_all(app, broker):
    for message in broker.published:
        app.consume(message)


def test_an_approval_earns_one_percent_points_rounded_down():
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_999)
    app.approve(order_id)
    app.relay_once()
    deliver_all(app, broker)
    assert app.points_of("customer-1") == 109, "승인된 주문 금액의 1%(내림)"


def test_only_approvals_earn_points():
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    app.relay_once()
    deliver_all(app, broker)
    assert app.points_of("customer-1") == 0, "대기(PENDING) 메시지는 포인트가 없다"
    app.approve(order_id)
    app.ship(order_id)
    broker.published.clear()
    app.relay_once()
    deliver_all(app, broker)
    assert app.points_of("customer-1") == 100, "배송(SHIPPED)은 포인트를 더하지 않는다"


def test_points_add_up_per_customer():
    app, store, broker = assemble()
    for customer_id, amount in [("customer-1", 10_000), ("customer-1", 5_000), ("customer-2", 300)]:
        app.approve(app.place_order(customer_id, amount))
    app.relay_once()
    deliver_all(app, broker)
    assert app.points_of("customer-1") == 150
    assert app.points_of("customer-2") == 3
    assert app.points_of("nobody") == 0


def test_the_same_message_twice_is_processed_once():
    app, store, broker = assemble()
    app.approve(app.place_order("customer-1", 10_000))
    app.relay_once()
    deliver_all(app, broker)
    deliver_all(app, broker)
    assert app.points_of("customer-1") == 100, "같은 message_id 를 다시 받으면 처리하지 않는다"


def test_the_same_content_with_another_message_id_is_another_event():
    # 중복을 가리는 열쇠는 사건의 id(message_id)다 — 주문 · 상태가 같아도 message_id 가 다르면 둘 다 처리한다.
    app, store, broker = assemble()
    app.approve(app.place_order("customer-1", 10_000))
    app.relay_once()
    approval = next(message for message in broker.published if message["status"] == "APPROVED")
    app.consume(approval)
    app.consume({**approval, "message_id": approval["message_id"] + "-another"})
    assert app.points_of("customer-1") == 200, (
        "내용은 같고 message_id 만 다른 두 메시지는 서로 다른 사건이다 — 중복은 (주문, 상태)가 아니라 message_id 로 가린다"
    )


def test_a_resent_message_after_a_crash_earns_points_once():
    # 발행기가 내보낸 뒤 표시 전에 죽어 승인 메시지가 두 번 나간다 — 받는 쪽은 한 번만 적립한다.
    app, store, broker = assemble()
    app.approve(app.place_order("customer-1", 10_000))
    store.fail_next("mark_published", after_successes=1)
    with pytest.raises(StoreFailure):
        app.relay_once()
    app.relay_once()
    approvals = [message for message in broker.published if message["status"] == "APPROVED"]
    assert len(approvals) == 2, "준비: 승인 메시지가 두 번 나갔어야 한다"
    deliver_all(app, broker)
    assert app.points_of("customer-1") == 100


def test_each_build_keeps_its_own_record_of_processed_messages():
    # 받는 쪽의 기록(처리한 message_id · 포인트)도 build 마다 따로다 — 모듈 전역에 두지 않는다.
    first, first_store, first_broker = assemble()
    first.approve(first.place_order("customer-1", 10_000))
    first.relay_once()
    second, second_store, second_broker = assemble()
    deliver_all(first, first_broker)
    deliver_all(second, first_broker)
    assert first.points_of("customer-1") == 100
    assert second.points_of("customer-1") == 100, (
        "다른 build 의 받는 쪽이 이미 처리한 message_id 라며 건너뛰었다 — 처리한 기록을 모듈 전역에 두지 않는다"
    )
