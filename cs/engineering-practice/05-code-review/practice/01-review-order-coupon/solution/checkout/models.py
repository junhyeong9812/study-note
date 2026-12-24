"""주문 줄 · 쿠폰 · 적용 결과의 꼴."""

from dataclasses import dataclass
from datetime import datetime

PERCENT = "percent"
FIXED = "fixed"


@dataclass(frozen=True)
class OrderLine:
    line_id: str
    unit_price: int
    quantity: int

    @property
    def amount(self) -> int:
        return self.unit_price * self.quantity


@dataclass(frozen=True)
class Coupon:
    kind: str  # PERCENT 또는 FIXED
    value: int  # PERCENT 면 할인율(%), FIXED 면 할인 금액(원)
    minimum_order_amount: int
    expires_at: datetime
    maximum_discount: int | None = None  # PERCENT 에만 있다


@dataclass(frozen=True)
class CouponResult:
    order_amount: int
    discount_amount: int
    payable_amount: int
    line_discounts: dict[str, int]  # 줄 id → 그 줄에 나눠 준 할인액


class CouponRejected(Exception):
    """쿠폰을 쓸 수 없다. reason 은 화면이 안내 글을 고르는 데 쓴다."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason
