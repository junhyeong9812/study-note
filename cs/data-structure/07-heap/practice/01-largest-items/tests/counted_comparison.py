"""계측기 — 비교 함수를 몇 번 불렀는지 센다.

시간 대신 횟수를 잰다. 횟수는 기계가 빠르든 느리든 같아서 테스트가 흔들리지 않는다.
상한을 넘으면 그 자리에서 멈추고 까닭을 적은 실패로 끝난다.
"""


class Item:
    """고를 항목. 항목끼리는 `<` 로 견줄 수 없다 — 넘겨받은 compare 로만 견준다."""

    def __init__(self, name, score):
        self.name = name
        self._score = score

    def __repr__(self):
        return f"Item({self.name}, 크기 {self._score})"


class CountedComparison:
    """compare(left, right) — left 가 크면 양수, 같으면 0, 작으면 음수. 부른 횟수를 센다."""

    def __init__(self, call_limit=None, limit_reason=""):
        self._call_limit = call_limit
        self._limit_reason = limit_reason
        self.calls = 0

    def __call__(self, left, right):
        self.calls += 1
        self.check_limit()
        return (left._score > right._score) - (left._score < right._score)

    def check_limit(self):
        if self._call_limit is not None and self.calls > self._call_limit:
            raise AssertionError(f"compare 를 {self._call_limit}번 넘게 불렀다 — {self._limit_reason}")


def items_of(scores):
    """크기의 목록으로 항목을 만든다. 크기가 같아도 이름이 달라 서로 다른 항목이다."""
    return [Item(f"item{position}", score) for position, score in enumerate(scores)]


def assert_picks_largest(largest_items, scores, count, call_limit=None, limit_reason=""):
    """scores 로 만든 항목에서 count 개를 고르게 하고 결과를 본다. 크기가 같은 항목은 어느 것을 골라도 된다."""
    items = items_of(scores)
    compare = CountedComparison(call_limit, limit_reason)
    picked = largest_items(list(items), count, compare)
    # 풀이가 예외를 잡아 삼켜도 상한을 넘은 것은 남는다.
    compare.check_limit()

    assert isinstance(picked, list), f"리스트가 아니라 {type(picked).__name__} 을 돌려줬다"
    given = {id(item) for item in items}
    assert all(id(item) in given for item in picked), "넘겨받지 않은 것이 결과에 들었다"
    assert len({id(item) for item in picked}) == len(picked), "같은 항목이 결과에 두 번 들었다"
    expected_scores = sorted(scores, reverse=True)[:count]
    assert len(picked) == len(expected_scores), f"{len(picked)}개를 돌려줬다. 기대는 {len(expected_scores)}개다"
    for position, (item, expected_score) in enumerate(zip(picked, expected_scores)):
        assert item._score == expected_score, f"{position}번째가 {item} 이다. 크기가 {expected_score} 이어야 한다"
