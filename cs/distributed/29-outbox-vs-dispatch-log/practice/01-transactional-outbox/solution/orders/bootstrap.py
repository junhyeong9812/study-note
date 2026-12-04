"""조립 지점 — 모든 계층을 아는 곳은 여기 하나다.

이 파일에는 import 문과 build · new_memory_store 두 함수만 둔다. 클래스 · 다른 함수 · 함수 안의 함수(lambda 포함) ·
`if TYPE_CHECKING:` 같은 블록은 두지 않는다 — 일은 계층(orders/domain · orders/application · orders/infra)이 하고,
여기서는 만들어 잇기만 한다.
"""

from orders.application.order_service import OrderService
from orders.application.ordering_app import OrderingApp
from orders.application.outbox_relay import OutboxRelay
from orders.application.points_consumer import PointsConsumer
from orders.infra.memory_points_ledger import MemoryPointsLedger
from orders.infra.memory_store import MemoryOrderStore


def build(*, broker, store=None):
    """계층을 조립해 주문 앱을 돌려준다.

    broker — 메시지를 내보내는 포트. publish(message) 하나를 가진다.
    store  — 주문과 아웃박스를 담는 저장소 포트. None 이면 new_memory_store() 로 새로 만들어 쓴다.

    돌려주는 앱의 메서드(약속은 problem.md 의 표):
    place_order(customer_id, amount) · approve(order_id) · ship(order_id) · status_of(order_id) ·
    relay_once() · consume(message) · points_of(customer_id)
    """
    if store is None:
        store = new_memory_store()
    return OrderingApp(
        orders=OrderService(store),
        relay=OutboxRelay(store, broker),
        consumer=PointsConsumer(MemoryPointsLedger()),
    )


def new_memory_store():
    """orders/infra 의 메모리 저장소를 새로 하나 만들어 돌려준다."""
    return MemoryOrderStore()
