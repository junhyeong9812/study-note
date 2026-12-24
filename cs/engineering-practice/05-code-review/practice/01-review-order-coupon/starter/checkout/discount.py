"""쿠폰 하나가 주문 금액에서 얼마를 깎는지 셈한다."""

from checkout.models import PERCENT, Coupon


def discount_amount_of(coupon: Coupon, order_amount: int) -> int:
    if coupon.kind == PERCENT:
        rate = coupon.value / 100
        discount_amount = int(order_amount * rate)
        if coupon.maximum_discount is not None:
            discount_amount = min(discount_amount, coupon.maximum_discount)
        return discount_amount
    return coupon.value
