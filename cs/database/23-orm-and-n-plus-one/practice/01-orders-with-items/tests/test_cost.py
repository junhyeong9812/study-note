"""저장소를 몇 번 부르는가 — 주문이 몇 건이든 상한은 두 번이다."""

import pytest

from counted_store import Order, OrderItem, assert_attaches_items
from order_list import orders_with_items

STORE_CALL_LIMIT = 2


def assert_attaches_in_few_calls(orders, items):
    assert_attaches_items(
        orders_with_items,
        orders,
        items,
        call_limit=STORE_CALL_LIMIT,
        limit_reason=f"주문은 {len(orders)}건이다. 주문이 늘어나는 만큼 저장소를 부르고 있지 않은지 본다",
    )


@pytest.mark.parametrize("order_count", [3, 100, 1_000])
def test_calls_do_not_grow_with_the_number_of_orders(order_count):
    orders = [Order(number, f"손님{number}") for number in range(order_count)]
    items = [OrderItem(number, number % order_count, f"상품{number}") for number in range(3 * order_count)]
    assert_attaches_in_few_calls(orders, items)


def test_orders_without_items_do_not_cost_extra_calls():
    # 항목이 있는 주문은 열에 하나뿐이다. 빈 주문을 하나씩 다시 물으면 상한을 넘는다.
    orders = [Order(number, f"손님{number}") for number in range(500)]
    items = [OrderItem(number, 10 * number, f"상품{number}") for number in range(50)]
    assert_attaches_in_few_calls(orders, items)
