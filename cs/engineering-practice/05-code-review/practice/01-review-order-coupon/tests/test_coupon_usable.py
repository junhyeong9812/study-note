"""쿠폰을 쓸 수 있는가 — 최소 주문 금액과 마감 시각(요구사항 1 · 2)."""

from datetime import datetime, timedelta, timezone

import pytest

from checkout.apply_coupon import apply_coupon
from checkout.models import FIXED, Coupon, CouponRejected, OrderLine

NOW = datetime(2026, 3, 1, 12, 0, tzinfo=timezone.utc)


def coupon_with(minimum_order_amount=0, expires_at=NOW + timedelta(days=1)):
    return Coupon(kind=FIXED, value=1_000, minimum_order_amount=minimum_order_amount, expires_at=expires_at)


def reject_reason(lines, coupon):
    """거절의 까닭. 거절하지 않았으면 None."""
    try:
        apply_coupon(lines, coupon, NOW)
    except CouponRejected as rejected:
        return rejected.reason
    return None


@pytest.mark.parametrize(
    ("order_amount", "expected_reason"),
    [(29_999, "below_minimum"), (30_000, None), (30_001, None)],
)
def test_minimum_order_amount(order_amount, expected_reason):
    reason = reject_reason([OrderLine("line-1", order_amount, 1)], coupon_with(minimum_order_amount=30_000))
    assert reason == expected_reason, (
        f"요구사항 1(최소 주문 금액): 최소 30,000원 쿠폰을 {order_amount:,}원 주문에 썼다 — "
        f"거절의 까닭이 {expected_reason!r} 이어야 하는데 {reason!r} 이다(None 은 적용됨)"
    )


def test_minimum_is_compared_with_the_sum_of_every_line():
    lines = [OrderLine("line-1", 7_000, 3), OrderLine("line-2", 10_000, 1)]
    reason = reject_reason(lines, coupon_with(minimum_order_amount=30_000))
    assert reason is None, f"요구사항 1(최소 주문 금액): 7,000원 셋과 10,000원 하나는 31,000원이다 — 거절됨({reason!r})"


@pytest.mark.parametrize(
    ("seconds_after_expiry", "expected_reason"),
    [(-1, None), (0, None), (1, "expired")],
)
def test_expiry(seconds_after_expiry, expected_reason):
    coupon = coupon_with(expires_at=NOW - timedelta(seconds=seconds_after_expiry))
    reason = reject_reason([OrderLine("line-1", 10_000, 1)], coupon)
    assert reason == expected_reason, (
        f"요구사항 2(마감 시각): 마감에서 {seconds_after_expiry}초 지난 때에 썼다 — "
        f"거절의 까닭이 {expected_reason!r} 이어야 하는데 {reason!r} 이다(None 은 적용됨)"
    )


def test_expiry_is_reported_before_the_minimum():
    coupon = coupon_with(minimum_order_amount=30_000, expires_at=NOW - timedelta(days=1))
    reason = reject_reason([OrderLine("line-1", 10_000, 1)], coupon)
    assert reason == "expired", f"요구사항 2(마감 시각): 둘 다 어긋나면 까닭은 'expired' 다 — 받은 까닭 {reason!r}"
