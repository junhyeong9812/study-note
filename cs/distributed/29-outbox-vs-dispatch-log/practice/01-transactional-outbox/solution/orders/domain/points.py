"""포인트 적립의 규칙 — 승인된 주문 금액의 1%(내림)."""

from orders.domain.order import APPROVED


def earns_points(status):
    """승인 사건만 포인트를 쌓는다(대기 · 배송은 쌓지 않는다)."""
    return status == APPROVED


def points_for(amount):
    return amount // 100
