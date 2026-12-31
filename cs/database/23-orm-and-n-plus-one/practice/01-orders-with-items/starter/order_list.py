"""주문 목록 화면에 보일 자료 — 주문마다 그 주문의 항목을 붙인다."""


def orders_with_items(orders, store):
    """(주문, 그 주문의 항목 리스트)의 리스트를 orders 의 차례대로 돌려준다.

    결과는 맞다. 그러나 주문이 늘어나는 만큼 저장소를 더 부른다.
    """
    result = []
    for order in orders:
        result.append((order, store.find_items_of_order(order.number)))
    return result
