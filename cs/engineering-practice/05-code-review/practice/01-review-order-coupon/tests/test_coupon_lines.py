"""할인액을 주문 줄에 나누기, 그리고 넘겨받은 주문(요구사항 6 · 7)."""

from datetime import datetime, timezone

import pytest

from checkout.apply_coupon import apply_coupon
from checkout.models import FIXED, Coupon, OrderLine

NOW = datetime(2026, 3, 1, 12, 0, tzinfo=timezone.utc)
EXPIRES_AT = datetime(2026, 3, 31, tzinfo=timezone.utc)


def fixed_coupon(value):
    return Coupon(kind=FIXED, value=value, minimum_order_amount=0, expires_at=EXPIRES_AT)


def test_discount_is_split_in_proportion_to_line_amounts():
    lines = [OrderLine("shirt", 10_000, 1), OrderLine("socks", 2_000, 5), OrderLine("coat", 60_000, 1)]
    result = apply_coupon(lines, fixed_coupon(8_000), NOW)
    assert result.line_discounts == {"shirt": 1_000, "socks": 1_000, "coat": 6_000}, (
        f"요구사항 6(줄 나누기): 줄 금액 10,000 · 10,000 · 60,000에 8,000원을 비례로 나눈다 — 받은 값 {result.line_discounts}"
    )


def test_remaining_won_goes_to_larger_lines_one_by_one():
    lines = [OrderLine("small", 1_000, 1), OrderLine("large", 3_000, 1), OrderLine("middle", 2_000, 1)]
    result = apply_coupon(lines, fixed_coupon(1_001), NOW)
    # 비례로 나누면 166.8 · 500.5 · 333.6 → 버리면 166 · 500 · 333, 남은 2원은 large 와 middle 에 1원씩
    assert result.line_discounts == {"small": 166, "large": 501, "middle": 334}, (
        f"요구사항 6(줄 나누기): 버림으로 남은 2원은 금액이 큰 줄부터 1원씩이다 — 받은 값 {result.line_discounts}"
    )


def test_remaining_won_goes_to_the_earlier_line_when_amounts_are_equal():
    lines = [OrderLine("first", 5_000, 1), OrderLine("second", 5_000, 1), OrderLine("third", 5_000, 1)]
    result = apply_coupon(lines, fixed_coupon(1_000), NOW)
    assert result.line_discounts == {"first": 334, "second": 333, "third": 333}, (
        f"요구사항 6(줄 나누기): 금액이 같으면 앞에 있는 줄이 먼저다 — 받은 값 {result.line_discounts}"
    )


def test_line_too_small_for_a_won_stays_with_zero():
    lines = [OrderLine("bag", 10_000, 1), OrderLine("sticker", 10, 1)]
    result = apply_coupon(lines, fixed_coupon(100), NOW)
    # 비례로 나누면 99.9 · 0.09 → 버리면 99 · 0, 남은 1원은 bag 에
    assert result.line_discounts == {"bag": 100, "sticker": 0}, (
        f"요구사항 6(줄 나누기): 나눠 받을 것이 0원인 줄도 결과에 들어간다 — 받은 값 {result.line_discounts}"
    )


@pytest.mark.parametrize(
    ("line_amounts", "discount_amount", "expected_shares"),
    [
        ([3_690, 10_570, 7_750], 22_010, [3_690, 10_570, 7_750]),  # 주문 금액을 모두 깎는다
        ([500, 5_500, 6_000], 4_200, [175, 1_925, 2_100]),  # 주문 금액의 35%
    ],
    ids=["whole_order", "part_of_order"],
)
def test_shares_without_a_fraction_are_exact(line_amounts, discount_amount, expected_shares):
    lines = [OrderLine(f"line-{position}", amount, 1) for position, amount in enumerate(line_amounts)]
    result = apply_coupon(lines, fixed_coupon(discount_amount), NOW)
    shares = [result.line_discounts.get(line.line_id) for line in lines]
    assert shares == expected_shares, (
        f"요구사항 6(줄 나누기): 줄 금액 {line_amounts}에 {discount_amount:,}원을 비례로 나누면 "
        f"나머지 없이 {expected_shares} 이다 — 받은 값 {shares}"
    )


def test_line_discounts_add_up_to_the_discount():
    lines = [OrderLine("a", 3_300, 1), OrderLine("b", 1_700, 3), OrderLine("c", 900, 7), OrderLine("d", 10, 1)]
    for value in range(1, 3_000, 7):
        result = apply_coupon(lines, fixed_coupon(value), NOW)
        assert sum(result.line_discounts.values()) == result.discount_amount, (
            f"요구사항 6(줄 나누기): 줄 할인의 합 {sum(result.line_discounts.values())} 이 "
            f"할인액 {result.discount_amount} 과 다르다"
        )


def test_given_order_is_left_as_it_was():
    lines = [OrderLine("small", 1_000, 1), OrderLine("large", 9_000, 1), OrderLine("middle", 4_000, 1)]
    before = list(lines)
    apply_coupon(lines, fixed_coupon(1_000), NOW)
    assert lines == before, (
        "요구사항 7(넘겨받은 주문): 쿠폰을 적용한 뒤 호출한 쪽의 주문 줄이 달라졌다 — "
        f"전 {[line.line_id for line in before]}, 뒤 {[line.line_id for line in lines]}"
    )
