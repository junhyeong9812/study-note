"""얼마를 깎는가 — 정률 · 정액 · 상한 · 결제 금액(요구사항 3 ~ 5)."""

from datetime import datetime, timezone

import pytest

from checkout.apply_coupon import apply_coupon
from checkout.models import FIXED, PERCENT, Coupon, OrderLine

NOW = datetime(2026, 3, 1, 12, 0, tzinfo=timezone.utc)
EXPIRES_AT = datetime(2026, 3, 31, tzinfo=timezone.utc)


def apply_to_amount(order_amount, kind, value, maximum_discount=None):
    coupon = Coupon(
        kind=kind,
        value=value,
        minimum_order_amount=0,
        expires_at=EXPIRES_AT,
        maximum_discount=maximum_discount,
    )
    return apply_coupon([OrderLine("line-1", order_amount, 1)], coupon, NOW)


def test_percent_discount_drops_the_fraction_of_a_won():
    result = apply_to_amount(9_990, PERCENT, 15)
    assert result.discount_amount == 1_498, (
        f"요구사항 3(정률): 9,990원의 15%는 1,498.5원이고 원 아래를 버리면 1,498원이다 — 받은 값 {result.discount_amount}"
    )


def test_percent_discount_is_exact_for_every_rate():
    # 기대값은 다른 길로 구한다: 할인액은 100배 해도 (주문 금액 × 할인율)을 넘지 않는 가장 큰 정수다.
    for order_amount in range(1_000, 60_001, 500):
        for rate in range(1, 101):
            discount_amount = apply_to_amount(order_amount, PERCENT, rate).discount_amount
            hundredfold = order_amount * rate
            assert discount_amount * 100 <= hundredfold < (discount_amount + 1) * 100, (
                f"요구사항 3(정률): {order_amount:,}원의 {rate}%는 {hundredfold / 100:,.2f}원이다. "
                f"원 아래만 버려야 하는데 할인액이 {discount_amount}원이다"
            )


@pytest.mark.parametrize(
    ("order_amount", "expected_discount"),
    [(40_000, 4_000), (50_000, 5_000), (80_000, 5_000)],
)
def test_percent_discount_stops_at_the_maximum(order_amount, expected_discount):
    result = apply_to_amount(order_amount, PERCENT, 10, maximum_discount=5_000)
    assert result.discount_amount == expected_discount, (
        f"요구사항 3(정률): 10% · 최대 5,000원 쿠폰을 {order_amount:,}원에 쓰면 "
        f"{expected_discount:,}원이다 — 받은 값 {result.discount_amount}"
    )


@pytest.mark.parametrize(
    ("order_amount", "expected_discount"),
    [(12_000, 5_000), (5_000, 5_000), (4_999, 4_999), (3_000, 3_000)],
)
def test_fixed_discount(order_amount, expected_discount):
    result = apply_to_amount(order_amount, FIXED, 5_000)
    assert (result.discount_amount, result.payable_amount) == (expected_discount, order_amount - expected_discount), (
        f"요구사항 4 · 5(정액 · 결제 금액): 5,000원 쿠폰을 {order_amount:,}원 주문에 썼다 — "
        f"(할인액, 결제 금액)이 {(expected_discount, order_amount - expected_discount)} 이어야 하는데 "
        f"{(result.discount_amount, result.payable_amount)} 이다"
    )


def test_order_amount_and_payable_amount():
    result = apply_to_amount(20_000, PERCENT, 10)
    assert (result.order_amount, result.payable_amount) == (20_000, 18_000), (
        "요구사항 5(결제 금액): 20,000원에 10% — (주문 금액, 결제 금액)이 (20000, 18000) 이어야 하는데 "
        f"{(result.order_amount, result.payable_amount)} 이다"
    )
