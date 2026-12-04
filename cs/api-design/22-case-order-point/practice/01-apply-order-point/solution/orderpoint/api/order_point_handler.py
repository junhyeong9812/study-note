"""POST /orders/{order_id}/point — 요청 사전을 읽어 유스케이스를 부르고 응답 사전을 낸다."""
import re

from orderpoint.application.apply_point import ApplyPoint
from orderpoint.domain.rejections import PointUseRejected

ROUTE = re.compile(r"/orders/(?P<order_id>[^/]+)/point")

# 4xx = 같은 요청을 다시 보내도 같은 까닭으로 실패한다 · 5xx = 나중에는 될 수 있다
STATUS_BY_CODE = {
    "invalid_amount": 400,
    "amount_exceeds_order_total": 400,
    "not_order_owner": 403,
    "order_not_found": 404,
    "point_already_applied": 409,
    "insufficient_point": 422,
}


def _error(status, code):
    return {"status": status, "body": {"error": code}}


class OrderPointHandler:
    def __init__(self, apply_point: ApplyPoint):
        self._apply_point = apply_point

    def handle(self, request: dict) -> dict:
        route = ROUTE.fullmatch(str(request.get("path", ""))) if request.get("method") == "POST" else None
        if route is None:
            return _error(404, "route_not_found")
        # 요청자는 인증이 끝난 자리(requester_id)에서만 — 바디의 user_id 는 보지 않는다
        requester_id = request.get("requester_id")
        if not requester_id:
            return _error(401, "unauthenticated")
        body = request.get("body")
        amount = body.get("use_point_amount") if isinstance(body, dict) else None
        if type(amount) is not int:  # bool 은 int 의 하위형이라 isinstance 로는 통과한다
            return _error(400, "invalid_amount")

        try:
            point_use = self._apply_point.execute(route["order_id"], requester_id, amount)
        except PointUseRejected as rejection:
            return _error(STATUS_BY_CODE[rejection.code], rejection.code)
        except Exception:
            return _error(500, "internal_error")
        return {"status": 200, "body": {"order_id": point_use.order_id, "used_point_amount": point_use.amount}}
