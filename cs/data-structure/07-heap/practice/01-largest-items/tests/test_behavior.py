"""고른 결과가 맞는가 — 무엇을 어떤 차례로 돌려주는지만 본다. 견준 횟수는 보지 않는다."""

import random

import pytest

from counted_comparison import CountedComparison, assert_picks_largest, items_of
from largest import largest_items


def test_example_from_the_problem():
    items = items_of([40, 10, 90, 20, 70])
    picked = largest_items(list(items), 3, CountedComparison())
    assert picked == [items[2], items[4], items[0]], "큰 것부터 90 · 70 · 40 이다"


def test_no_items():
    assert_picks_largest(largest_items, [], 3)


def test_count_of_zero():
    assert_picks_largest(largest_items, [5, 1, 3], 0)


def test_count_of_one_is_the_maximum():
    assert_picks_largest(largest_items, [5, 1, 9, 3], 1)


@pytest.mark.parametrize("count", [4, 5, 100])
def test_count_as_large_as_the_items_or_larger(count):
    # 항목이 모자라면 있는 것을 모두, 큰 것부터 돌려준다.
    assert_picks_largest(largest_items, [2, 8, 5, 1], count)


@pytest.mark.parametrize("scores", [range(100), range(100, 0, -1)], ids=["ascending", "descending"])
def test_items_already_in_order(scores):
    assert_picks_largest(largest_items, list(scores), 7)


def test_all_items_equal():
    assert_picks_largest(largest_items, [6] * 20, 5)


def test_equal_items_around_the_boundary():
    # 셋째 자리에 크기 7 이 넷 걸려 있다. 그 가운데 하나만 들어간다.
    assert_picks_largest(largest_items, [7, 9, 7, 1, 7, 8, 7], 3)


def test_random_items_match_sorting_everything():
    generator = random.Random(20261224)
    for _ in range(300):
        # 크기의 범위를 좁게 두어 같은 크기가 자주 나오게 한다.
        scores = [generator.randint(-10, 10) for _ in range(generator.randint(0, 25))]
        assert_picks_largest(largest_items, scores, generator.randint(0, 12))
