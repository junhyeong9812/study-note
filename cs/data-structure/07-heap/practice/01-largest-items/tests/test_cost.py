"""견준 횟수가 항목 수에 비례하는가 — compare 를 부른 횟수를 센다.

항목이 n 개면 상한은 6n 이다. 전부 정렬하면 2만 개에서 항목마다 13번, 10만 개에서 15번쯤 견준다.
항목의 차례는 씨앗을 고정해 섞는다.
"""

import random

import pytest

from counted_comparison import assert_picks_largest
from largest import largest_items

COMPARISONS_PER_ITEM = 6


@pytest.mark.parametrize(
    ("item_count", "count"), [(20_000, 1), (20_000, 10), (20_000, 100), (100_000, 10)]
)
def test_comparisons_grow_with_the_number_of_items(item_count, count):
    scores = list(range(item_count))
    random.Random(item_count + count).shuffle(scores)
    assert_picks_largest(
        largest_items,
        scores,
        count,
        call_limit=COMPARISONS_PER_ITEM * item_count,
        limit_reason=f"항목 {item_count}개에서 {count}개를 고르는 중이다(상한은 항목마다 {COMPARISONS_PER_ITEM}번). "
        "결과에 들지 못할 항목끼리도 차례를 정하고 있지 않은지 본다",
    )
