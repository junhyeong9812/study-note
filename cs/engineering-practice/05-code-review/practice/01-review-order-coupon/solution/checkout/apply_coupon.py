"""주문에 쿠폰을 적용하고, 할인액을 주문 줄에 나눈다."""

from datetime import datetime

from checkout.discount import discount_amount_of
from checkout.models import Coupon, CouponRejected, CouponResult, OrderLine


def apply_coupon(lines: list[OrderLine], coupon: Coupon, now: datetime) -> CouponResult:
    order_amount = sum(line.amount for line in lines)
    check_usable(coupon, order_amount, now)

    discount_amount = discount_amount_of(coupon, order_amount)
    return CouponResult(
        order_amount=order_amount,
        discount_amount=discount_amount,
        payable_amount=order_amount - discount_amount,
        line_discounts=split_discount(lines, order_amount, discount_amount),
    )


def check_usable(coupon: Coupon, order_amount: int, now: datetime) -> None:
    if now > coupon.expires_at:
        raise CouponRejected("expired")
    if order_amount < coupon.minimum_order_amount:
        raise CouponRejected("below_minimum")


def split_discount(lines: list[OrderLine], order_amount: int, discount_amount: int) -> dict[str, int]:
    """줄 금액에 비례해 나누고, 버림으로 남은 원은 금액이 큰 줄부터 1원씩 더한다."""
    line_discounts = {line.line_id: discount_amount * line.amount // order_amount for line in lines}
    remaining = discount_amount - sum(line_discounts.values())

    largest_first = sorted(lines, key=lambda line: line.amount, reverse=True)
    for line in largest_first[:remaining]:
        line_discounts[line.line_id] += 1
    return line_discounts
