"""행을 얼마나 들고 있는가 — 읽었지만 아직 내보내지 않은 행의 수를 센다.

흐름이 k 개면 상한은 2k 다. 흐름마다 하나씩이면 충분하고, 하나씩 미리 더 읽는 답도 들어오게 두 배를 준다.
흐름이 아무리 길어도 상한은 그대로다.
"""

import random

from counted_streams import assert_same_rows, expected_rows, merged, rows_at
from stream_merge import merge_streams

HELD_ROWS_PER_STREAM = 2


def assert_merges_holding_few_rows(rows_of_streams):
    stream_count = len(rows_of_streams)
    actual = merged(
        merge_streams,
        rows_of_streams,
        held_limit=HELD_ROWS_PER_STREAM * stream_count,
        limit_reason=f"흐름은 {stream_count}개다. 다음 행을 내보내기 전에 꼭 필요한 것보다 많이 읽어 모으지 않는지 본다",
    )
    assert_same_rows(actual, expected_rows(rows_of_streams))


def random_streams(stream_count, rows_per_stream):
    generator = random.Random(stream_count)
    return [
        rows_at(f"stream{number}", sorted(generator.randrange(1_000_000) for _ in range(rows_per_stream)))
        for number in range(stream_count)
    ]


def test_eight_long_streams():
    assert_merges_holding_few_rows(random_streams(stream_count=8, rows_per_stream=1_500))


def test_sixty_four_streams():
    assert_merges_holding_few_rows(random_streams(stream_count=64, rows_per_stream=300))


def test_single_long_stream():
    assert_merges_holding_few_rows(random_streams(stream_count=1, rows_per_stream=1_500))


def test_one_long_stream_among_short_ones():
    short_streams = [rows_at(f"short{number}", [number, 5_000 + number, 11_000 + number]) for number in range(7)]
    assert_merges_holding_few_rows(short_streams + [rows_at("long", range(12_000))])


def test_streams_that_do_not_overlap():
    # 한 흐름이 끝날 때까지 다른 흐름의 행은 나가지 못한다. 모든 흐름을 같은 걸음으로 읽으면 그동안 쌓인다.
    assert_merges_holding_few_rows([
        rows_at(f"stream{number}", range(1_500 * number, 1_500 * (number + 1))) for number in range(8)
    ])


def test_long_runs_of_equal_times():
    # 전부 같은 시각이면 앞선 흐름을 끝까지 내보낸 뒤에야 다음 흐름의 차례다.
    assert_merges_holding_few_rows([rows_at(f"stream{number}", [7] * 1_500) for number in range(8)])
