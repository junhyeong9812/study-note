from dataclasses import dataclass

from orderpoint.domain.rejections import PointAlreadyApplied


@dataclass(frozen=True)
class PointUse:
    """원장의 한 줄 — 어느 주문에 누가 얼마를 썼나. 주문마다 한 줄이다(order_id 가 자연 멱등 키)."""

    order_id: str
    user_id: str
    amount: int

    def answer_retry(self, amount: int) -> "PointUse":
        """같은 주문에 다시 온 요청 — 금액이 같으면 이미 된 적용을 그대로 돌려주고, 다르면 충돌이다."""
        if amount != self.amount:
            raise PointAlreadyApplied()
        return self
