"""주문 — PENDING → APPROVED → SHIPPED. 전이마다 그 사실을 알리는 메시지를 만든다."""

from dataclasses import dataclass, replace

PENDING = "PENDING"
APPROVED = "APPROVED"
SHIPPED = "SHIPPED"

# 지금 상태 → 다음으로 갈 수 있는 상태
NEXT_STATUS = {PENDING: APPROVED, APPROVED: SHIPPED}


class InvalidAmount(ValueError):
    """주문 금액이 양의 정수가 아니다."""


class InvalidTransition(ValueError):
    """지금 상태에서 갈 수 없는 상태로 바꾸려 했다."""


@dataclass(frozen=True)
class Order:
    order_id: str
    customer_id: str
    amount: int
    status: str

    @classmethod
    def place(cls, order_id, customer_id, amount):
        if type(amount) is not int or amount <= 0:
            raise InvalidAmount(f"주문 금액은 양의 정수다: {amount!r}")
        return cls(order_id=order_id, customer_id=customer_id, amount=amount, status=PENDING)

    def approve(self):
        return self._move_to(APPROVED)

    def ship(self):
        return self._move_to(SHIPPED)

    def _move_to(self, status):
        if NEXT_STATUS.get(self.status) != status:
            raise InvalidTransition(f"주문 {self.order_id}: {self.status} 에서 {status} 로 갈 수 없다")
        return replace(self, status=status)

    def event_message(self, message_id):
        """지금 상태가 된 사실을 알리는 메시지 — 브로커로 나가는 글이라 JSON 으로 옮길 수 있는 값만 담는다."""
        return {
            "message_id": message_id,
            "order_id": self.order_id,
            "status": self.status,
            "customer_id": self.customer_id,
            "amount": self.amount,
        }
