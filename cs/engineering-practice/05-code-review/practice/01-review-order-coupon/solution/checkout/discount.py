"""쿠폰 하나가 주문 금액에서 얼마를 깎는지 셈한다."""

from checkout.models import PERCENT, Coupon


def discount_amount_of(coupon: Coupon, order_amount: int) -> int:
    if coupon.kind == PERCENT:
        discount_amount = order_amount * coupon.value // 100
        if coupon.maximum_discount is not None:
            discount_amount = min(discount_amount, coupon.maximum_discount)
        return discount_amount
    return min(coupon.value, order_amount)
