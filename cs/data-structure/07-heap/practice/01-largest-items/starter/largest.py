"""항목 가운데 가장 큰 것 몇 개를 고른다."""

import functools


def largest_items(items, count, compare):
    """items 에서 가장 큰 count 개를 큰 것부터 담은 리스트를 돌려준다.

    결과는 맞다. 그러나 몇 개만 필요한데도 모든 항목의 차례를 정한다.
    """
    ordered = sorted(items, key=functools.cmp_to_key(compare), reverse=True)
    return ordered[:count]
