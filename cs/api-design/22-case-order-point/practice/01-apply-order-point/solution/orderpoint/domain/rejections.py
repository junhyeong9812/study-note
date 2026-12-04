"""규칙이 요청을 거절한 까닭 — 까닭마다 클래스 하나.

code 는 응답의 error 로 그대로 나간다. HTTP 상태 번호는 api 가 정한다(domain 은 HTTP 를 모른다).
"""


class PointUseRejected(Exception):
    code = "rejected"


class InvalidAmount(PointUseRejected):
    code = "invalid_amount"


class AmountExceedsOrderTotal(PointUseRejected):
    code = "amount_exceeds_order_total"


class NotOrderOwner(PointUseRejected):
    code = "not_order_owner"


class OrderNotFound(PointUseRejected):
    code = "order_not_found"


class InsufficientPoint(PointUseRejected):
    code = "insufficient_point"


class PointAlreadyApplied(PointUseRejected):
    """같은 주문에 다른 금액으로 다시 왔다 — 이미 적용된 것과 충돌한다."""

    code = "point_already_applied"
