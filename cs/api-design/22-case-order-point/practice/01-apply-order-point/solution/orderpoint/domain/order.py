from dataclasses import dataclass

from orderpoint.domain.rejections import AmountExceedsOrderTotal, InvalidAmount, NotOrderOwner


@dataclass(frozen=True)
class Order:
    order_id: str
    owner_id: str
    total_amount: int
    used_point: int

    def check_point_use(self, requester_id: str, amount: int) -> None:
        """이 요청자가 이 금액을 이 주문에 쓸 수 있는가 — 잔액은 여기서 보지 않는다(저장소가 차감하며 판정한다)."""
        if requester_id != self.owner_id:
            raise NotOrderOwner()
        if amount <= 0:
            raise InvalidAmount()
        if amount > self.total_amount:
            raise AmountExceedsOrderTotal()
