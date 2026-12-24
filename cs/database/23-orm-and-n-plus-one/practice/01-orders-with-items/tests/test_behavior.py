"""붙인 결과가 맞는가 — 주문의 차례와 주문마다의 항목만 본다. 저장소를 부른 횟수는 보지 않는다."""

import random

from counted_store import CountedStore, Order, OrderItem, assert_attaches_items
from order_list import orders_with_items


def test_example_from_the_problem():
    first, second, third = Order(7, "민지"), Order(3, "준호"), Order(5, "서연")
    keyboard, monitor, mouse = OrderItem(1, 3, "키보드"), OrderItem(2, 7, "모니터"), OrderItem(3, 3, "마우스")
    store = CountedStore([keyboard, monitor, mouse])
    assert orders_with_items([first, second, third], store) == [
        (first, [monitor]),
        (second, [keyboard, mouse]),
        (third, []),
    ]


def test_no_orders():
    assert_attaches_items(orders_with_items, [], [OrderItem(1, 1, "키보드")])


def test_orders_without_any_items():
    # 항목이 없는 주문도 빈 리스트와 함께 남는다.
    assert_attaches_items(orders_with_items, [Order(1, "민지"), Order(2, "준호")], [])


def test_items_of_other_orders_are_left_out():
    items = [OrderItem(1, 1, "키보드"), OrderItem(2, 99, "모니터"), OrderItem(3, 1, "마우스")]
    assert_attaches_items(orders_with_items, [Order(1, "민지")], items)


def test_items_of_different_orders_are_interleaved():
    # 저장소는 항목 번호 차례로 준다. 한 주문의 항목이 이어져 있지 않다.
    items = [OrderItem(number, 1 + number % 3, f"상품{number}") for number in range(12)]
    assert_attaches_items(orders_with_items, [Order(1, "민지"), Order(2, "준호"), Order(3, "서연")], items)


def test_random_orders():
    generator = random.Random(20261224)
    for _ in range(100):
        orders = [Order(number, f"손님{number}") for number in generator.sample(range(20), generator.randint(0, 10))]
        items = [OrderItem(number, generator.randrange(20), f"상품{number}") for number in range(generator.randint(0, 40))]
        assert_attaches_items(orders_with_items, orders, items)
