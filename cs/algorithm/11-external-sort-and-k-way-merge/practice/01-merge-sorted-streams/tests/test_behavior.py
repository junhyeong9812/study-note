"""합친 결과가 맞는가 — 값과 차례만 본다. 행을 몇 개 들고 있었는지는 보지 않는다."""

import random

from counted_streams import assert_same_rows, expected_rows, merged, rows_at
from stream_merge import merge_streams


def assert_merges(rows_of_streams):
    assert_same_rows(merged(merge_streams, rows_of_streams), expected_rows(rows_of_streams))


def test_example_from_the_problem():
    web, payment, mail = rows_at("web", [1, 4, 9]), rows_at("payment", [2, 4]), rows_at("mail", [3])
    assert_same_rows(
        merged(merge_streams, [web, payment, mail]),
        [web[0], payment[0], mail[0], web[1], payment[1], web[2]],
    )


def test_no_streams_emits_nothing():
    assert merged(merge_streams, []) == [], "흐름이 하나도 없으면 아무것도 내보내지 않는다"


def test_all_streams_empty_emits_nothing():
    assert merged(merge_streams, [[], [], []]) == [], "빈 흐름만 있으면 아무것도 내보내지 않는다"


def test_empty_streams_among_others():
    assert_merges([[], rows_at("a", [2, 5]), [], rows_at("b", [1, 9]), []])


def test_single_stream_comes_out_as_it_is():
    assert_merges([rows_at("only", [0, 3, 3, 8])])


def test_equal_times_come_out_in_stream_order():
    # 시각이 같으면 앞선 흐름의 행이 먼저, 한 흐름 안에서는 앞선 행이 먼저다.
    assert_merges([rows_at("first", [5, 5, 7]), rows_at("second", [5, 7, 7]), rows_at("third", [5, 5])])


def test_streams_of_very_different_lengths():
    assert_merges([rows_at("short", [50]), rows_at("long", range(300)), rows_at("middle", range(0, 300, 30))])


def test_streams_that_do_not_overlap():
    # 뒤 흐름이 통째로 앞선 시각이다 — 한 흐름이 끝난 뒤에도 나머지를 끝까지 내보내야 한다.
    assert_merges([rows_at("late", range(20, 30)), rows_at("early", range(10)), rows_at("between", range(10, 20))])


def test_random_streams_match_sorting_everything():
    generator = random.Random(20261224)
    for _ in range(200):
        stream_count = generator.randint(1, 7)
        # 시각의 범위를 좁게 두어 같은 시각이 자주 나오게 한다.
        assert_merges([
            rows_at(f"stream{number}", sorted(generator.randint(0, 15) for _ in range(generator.randint(0, 12))))
            for number in range(stream_count)
        ])
