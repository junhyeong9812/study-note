"""계측기 — 저장소를 몇 번 불렀는지 센다. 진짜 데이터베이스 대신 메모리의 항목을 돌려준다.

시간 대신 횟수를 잰다. 횟수는 기계가 빠르든 느리든 같아서 테스트가 흔들리지 않는다.
상한을 넘으면 그 자리에서 멈추고 까닭을 적은 실패로 끝난다.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    number: int
    customer: str


@dataclass(frozen=True)
class OrderItem:
    number: int
    order_number: int
    product: str


class CountedStore:
    """주문 항목의 저장소. 함수 하나를 부를 때마다 데이터베이스에 한 번 다녀오는 것으로 센다."""

    def __init__(self, items, call_limit=None, limit_reason=""):
        self._items = sorted(items, key=lambda item: item.number)
        self._call_limit = call_limit
        self._limit_reason = limit_reason
        self.calls = 0

    def find_items_of_order(self, order_number):
        """주문 하나의 항목을 항목 번호 차례로 돌려준다."""
        self._count_call()
        return [item for item in self._items if item.order_number == order_number]

    def find_items_of_orders(self, order_numbers):
        """여러 주문의 항목을 한꺼번에 항목 번호 차례로 돌려준다. 주문별로 모여 있지 않다."""
        self._count_call()
        wanted = set(order_numbers)
        return [item for item in self._items if item.order_number in wanted]

    def _count_call(self):
        self.calls += 1
        self.check_limit()

    def check_limit(self):
        if self._call_limit is not None and self.calls > self._call_limit:
            raise AssertionError(f"저장소를 {self._call_limit}번 넘게 불렀다 — {self._limit_reason}")


def assert_attaches_items(orders_with_items, orders, items, call_limit=None, limit_reason=""):
    """주문마다 제 항목이 항목 번호 차례로 붙었는지 본다."""
    store = CountedStore(items, call_limit, limit_reason)
    result = orders_with_items(list(orders), store)
    # 풀이가 예외를 잡아 삼켜도 상한을 넘은 것은 남는다.
    store.check_limit()

    assert isinstance(result, list), f"리스트가 아니라 {type(result).__name__} 을 돌려줬다"
    assert [order for order, _ in result] == list(orders), "주문이 빠졌거나 넘겨받은 차례와 다르다"
    expected_items = {order.number: [] for order in orders}
    for item in sorted(items, key=lambda item: item.number):
        if item.order_number in expected_items:
            expected_items[item.order_number].append(item)
    for order, attached in result:
        assert attached == expected_items[order.number], (
            f"주문 {order.number} 의 항목이 {attached} 이다. 기대는 {expected_items[order.number]} 이다"
        )
