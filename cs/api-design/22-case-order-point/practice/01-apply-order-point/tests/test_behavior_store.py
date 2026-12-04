"""동작 테스트(저장소) — new_memory_store 가 돌려준 저장소가 포트(PointStore)의 약속을 지키는가.

DB 의 세 장치를 메모리로: 조건부 차감(바꾼 행 수 1/0) · order_id UNIQUE(넣었는가) · 트랜잭션(예외면 전부 되돌린다).
"""
import pytest

from orderpoint.bootstrap import new_memory_store


class Interrupted(Exception):
    pass


@pytest.fixture
def store():
    return new_memory_store({"user-1": 5000}, [{"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000}])


def test_find_order_gives_the_four_fields(store):
    assert store.find_order("order-1") == {"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000, "used_point": 0}
    assert store.find_order("order-404") is None


def test_unknown_user_has_zero_balance(store):
    assert store.balance_of("user-1") == 5000
    assert store.balance_of("nobody") == 0


def test_store_keeps_its_own_copy_of_the_seed():
    balances = {"user-1": 5000}
    orders = [{"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000}]
    store = new_memory_store(balances, orders)
    balances["user-1"] = 0
    orders[0]["total_amount"] = 1
    assert store.balance_of("user-1") == 5000, "만들 때 받은 사전을 그대로 쥐면 바깥에서 바꾼 것이 저장소에 샌다"
    assert store.find_order("order-1")["total_amount"] == 20000


def test_conditional_deduct_reports_rows_changed(store):
    assert store.deduct_balance_if_enough("user-1", 3000) == 1
    assert store.balance_of("user-1") == 2000
    assert store.deduct_balance_if_enough("user-1", 3000) == 0, "잔액 2000 에서 3000 은 빼지 않고 0 을 돌려준다"
    assert store.balance_of("user-1") == 2000
    assert store.deduct_balance_if_enough("user-1", 2000) == 1, "잔액과 같은 금액은 뺄 수 있다"
    assert store.balance_of("user-1") == 0


def test_ledger_is_unique_per_order(store):
    assert store.insert_ledger("order-1", "user-1", 3000) is True
    assert store.insert_ledger("order-1", "user-1", 3000) is False, "같은 order_id 의 두 번째 원장은 넣지 않고 False"
    assert store.insert_ledger("order-1", "user-1", 1000) is False
    assert store.find_ledger("order-1") == {"order_id": "order-1", "user_id": "user-1", "amount": 3000}
    assert store.find_ledger("order-2") is None


def test_record_used_point_shows_on_the_order(store):
    store.record_used_point("order-1", 3000)
    assert store.find_order("order-1")["used_point"] == 3000


def test_transaction_keeps_writes_when_block_ends_normally(store):
    with store.transaction():
        store.insert_ledger("order-1", "user-1", 3000)
        store.deduct_balance_if_enough("user-1", 3000)
        store.record_used_point("order-1", 3000)
    assert store.balance_of("user-1") == 2000
    assert store.find_order("order-1")["used_point"] == 3000
    assert store.find_ledger("order-1") is not None


def test_transaction_rolls_back_every_write_on_exception(store):
    with pytest.raises(Interrupted):
        with store.transaction():
            store.insert_ledger("order-1", "user-1", 3000)
            store.deduct_balance_if_enough("user-1", 3000)
            store.record_used_point("order-1", 3000)
            raise Interrupted()
    assert (store.balance_of("user-1"), store.find_order("order-1")["used_point"], store.find_ledger("order-1")) == (5000, 0, None), (
        "블록이 예외로 끝나면 원장 · 잔액 · 주문의 쓰기를 전부 되돌린다"
    )
    assert store.insert_ledger("order-1", "user-1", 3000) is True, "되돌린 원장은 다시 넣을 수 있어야 한다"


def test_rollback_only_undoes_its_own_writes(store):
    with store.transaction():
        store.deduct_balance_if_enough("user-1", 1000)
    with pytest.raises(Interrupted):
        with store.transaction():
            store.deduct_balance_if_enough("user-1", 3000)
            raise Interrupted()
    assert store.balance_of("user-1") == 4000, "앞서 끝난 트랜잭션의 차감까지 되돌렸다"
