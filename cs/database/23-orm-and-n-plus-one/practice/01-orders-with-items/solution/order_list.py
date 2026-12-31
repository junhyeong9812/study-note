"""주문 목록 화면에 보일 자료 — 주문마다 그 주문의 항목을 붙인다."""


def orders_with_items(orders, store):
    """(주문, 그 주문의 항목 리스트)의 리스트를 orders 의 차례대로 돌려준다.

    필요한 주문 번호를 먼저 다 모아 저장소를 한 번만 부르고, 받은 항목은 메모리에서 주문별로 나눈다.
    """
    # 주문마다 빈 리스트를 먼저 만들어 둔다 — 항목이 없는 주문은 저장소의 답에 나오지 않는다.
    items_by_order = {order.number: [] for order in orders}
    for item in store.find_items_of_orders(list(items_by_order)):
        # 항목은 주문별로 모여 있지 않고 항목 번호 차례로 온다. 받은 차례대로 넣으면 주문 안의 차례도 지켜진다.
        items_by_order[item.order_number].append(item)
    return [(order, items_by_order[order.number]) for order in orders]
