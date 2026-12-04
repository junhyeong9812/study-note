"""조립 지점 — 계층을 만들고 이어 붙인다. 네 계층을 모두 아는 곳은 여기 하나다."""
from orderpoint.api.order_point_handler import OrderPointHandler
from orderpoint.application.apply_point import ApplyPoint
from orderpoint.infra.memory_point_store import MemoryPointStore


def build(store):
    """store(PointStore 의 꼴을 따르는 저장소)로 앱을 조립한다 — 무엇을 끼우든 application 은 포트만 안다."""
    return OrderPointHandler(ApplyPoint(store))


def new_memory_store(balances, orders):
    return MemoryPointStore(balances, orders)
