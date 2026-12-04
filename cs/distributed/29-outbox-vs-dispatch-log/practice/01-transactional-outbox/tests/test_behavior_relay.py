"""동작 — 발행기(relay_once): 아웃박스에서 꺼내 내보내고, 실패하면 남아 다음 차례에 다시 나간다(적어도 한 번).

조립 지점(orders.bootstrap.build)에 가짜 저장소 · 가짜 브로커(fake_ports)를 끼워 돌린다.
"""

import pytest

from fake_ports import BrokerDown, FakeBroker, FakeStore, StoreFailure
from orders.bootstrap import build


def assemble():
    store, broker = FakeStore(), FakeBroker()
    return build(broker=broker, store=store), store, broker


def three_messages(app, store):
    """주문 둘 · 메시지 셋(A 대기, B 대기, A 승인) — 아웃박스의 commit 차례대로 id 를 돌려준다."""
    first = app.place_order("customer-1", 10_000)
    second = app.place_order("customer-2", 2_500)
    app.approve(first)
    return [message["message_id"] for message in store.committed_messages()]


def test_relay_with_nothing_pending_publishes_nothing():
    app, store, broker = assemble()
    assert app.relay_once() == 0
    assert broker.published == []


def test_relay_publishes_pending_messages_oldest_first_and_marks_them():
    app, store, broker = assemble()
    identifiers = three_messages(app, store)
    assert app.relay_once() == 3, "relay_once 는 이번 차례에 내보내고 표시한 수를 돌려준다"
    assert broker.published_ids() == identifiers, "아웃박스에 들어간 차례(오래된 것부터)대로 내보낸다"
    assert broker.published == store.committed_messages(), "아웃박스의 메시지를 그대로 내보낸다"
    assert sorted(store.published_ids()) == sorted(identifiers), "내보낸 메시지는 저장소에 표시한다(mark_published)"


def test_a_published_message_is_not_published_again():
    app, store, broker = assemble()
    identifiers = three_messages(app, store)
    app.relay_once()
    assert app.relay_once() == 0
    order_id = app.place_order("customer-3", 700)
    assert app.relay_once() == 1, "새로 들어온 것만 나간다"
    assert broker.published_ids()[:3] == identifiers
    assert [(message["order_id"], message["status"]) for message in broker.published[3:]] == [(order_id, "PENDING")]


def test_a_rolled_back_change_is_never_published():
    app, store, broker = assemble()
    order_id = app.place_order("customer-1", 10_000)
    store.fail_next("commit")
    with pytest.raises(StoreFailure):
        app.approve(order_id)
    app.relay_once()
    assert [message["status"] for message in broker.published] == ["PENDING"], "commit 되지 않은 전이는 나가지 않는다"


def test_when_the_broker_is_down_the_message_stays_and_goes_out_next_round():
    app, store, broker = assemble()
    identifiers = three_messages(app, store)
    broker.fail_next()
    with pytest.raises(BrokerDown):
        app.relay_once()
    assert store.published_ids() == [], "내보내지 못한 메시지를 표시하면 잃는다(표시는 내보낸 뒤에)"
    assert app.relay_once() == 3
    assert broker.published_ids() == identifiers, "다음 차례에 처음부터 차례대로 나간다"


def test_relay_stops_at_the_first_failure_and_keeps_the_order():
    app, store, broker = assemble()
    identifiers = three_messages(app, store)
    broker.fail_next(after_successes=1)
    with pytest.raises(BrokerDown):
        app.relay_once()
    assert broker.published_ids() == identifiers[:1], "실패한 메시지를 건너뛰고 뒤의 것을 먼저 보내지 않는다"
    assert app.relay_once() == 2
    assert broker.published_ids() == identifiers


def test_a_crash_midway_resends_only_the_unmarked_part():
    # 세 번째 발행에서 죽는다 — 앞의 둘은 이미 표시됐어야 한다. 표시를 차례 끝에 몰면 앞의 둘이 또 나간다(재발행 폭주).
    app, store, broker = assemble()
    identifiers = three_messages(app, store)
    broker.fail_next(after_successes=2)
    with pytest.raises(BrokerDown):
        app.relay_once()
    assert sorted(store.published_ids()) == sorted(identifiers[:2]), "내보낼 때마다 하나씩 표시한다"
    assert app.relay_once() == 1
    assert broker.published_ids() == identifiers, "다시 나간 것은 표시되지 않았던 세 번째 하나뿐이어야 한다"


def test_published_but_not_marked_goes_out_again_at_least_once():
    # 내보낸 뒤 표시 전에 죽는다(글의 ③) — 그 메시지는 다음 차례에 다시 나간다. 중복이지 유실이 아니다.
    app, store, broker = assemble()
    identifiers = three_messages(app, store)
    store.fail_next("mark_published", after_successes=1)
    with pytest.raises(StoreFailure):
        app.relay_once()
    assert broker.published_ids() == identifiers[:2]
    assert app.relay_once() == 2
    assert broker.published_ids() == [identifiers[0], identifiers[1], identifiers[1], identifiers[2]]
