"""항목 가운데 가장 큰 것 몇 개를 고른다."""

import functools
import heapq


def largest_items(items, count, compare):
    """items 에서 가장 큰 count 개를 큰 것부터 담은 리스트를 돌려준다.

    지금까지 본 것 가운데 가장 큰 count 개만 최소 힙에 든다. 꼭대기는 그 가운데 가장 작은 것,
    곧 새 항목이 넘어야 할 문턱이다.
    """
    if count == 0:
        return []

    # heapq 는 `<` 로 견준다. cmp_to_key 가 compare 를 부르는 `<` 를 붙여 준다.
    comparable = functools.cmp_to_key(compare)
    kept = [comparable(item) for item in items[:count]]
    heapq.heapify(kept)

    for item in items[count:]:
        candidate = comparable(item)
        # 대부분의 항목은 문턱을 넘지 못해 여기서 한 번만 견주고 끝난다.
        # 먼저 넣고 나서 하나를 빼면, 버릴 항목도 힙을 오르내리며 여러 번 견준다.
        if kept[0] < candidate:
            heapq.heapreplace(kept, candidate)

    # 힙은 차례대로 늘어서 있지 않다. 남은 count 개만 정렬한다.
    return [candidate.obj for candidate in sorted(kept, reverse=True)]
