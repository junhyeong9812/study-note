"""계측기 — 읽었지만 아직 내보내지 않은 행이 몇 개인지 센다.

메모리의 크기나 시간 대신 행의 수를 센다. 수는 기계가 빠르든 느리든 같아서 테스트가 흔들리지 않는다.
상한을 넘으면 그 자리에서 멈춘다 — 전부 읽어 모으는 답도 끝까지 가지 않고 까닭을 적은 실패로 끝난다.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Row:
    """흐름의 행 하나. 행끼리는 `<` 로 견줄 수 없다 — 시각(time)을 견준다."""

    time: int
    text: str


class CountedStream:
    """앞에서부터 한 번만 읽는 흐름. 행을 넘길 때마다 계측기에 알린다."""

    def __init__(self, rows, meter):
        self._rows = iter(rows)
        self._meter = meter

    def __iter__(self):
        return self

    def __next__(self):
        row = next(self._rows)
        self._meter.on_read(row)
        return row


class HeldRowMeter:
    """들고 있는 행(읽은 행 - 내보낸 행)을 센다. held_limit 이 None 이면 상한 없이 결과만 모은다."""

    def __init__(self, held_limit=None, limit_reason=""):
        self._held_limit = held_limit
        self._limit_reason = limit_reason
        self._held_rows = {}
        self.emitted = []
        self.problem = None

    def on_read(self, row):
        self._held_rows[id(row)] = row
        if self._held_limit is not None and len(self._held_rows) > self._held_limit:
            self._stop(
                f"읽고 아직 내보내지 않은 행이 {len(self._held_rows)}개가 됐다"
                f"(상한 {self._held_limit}개 · 그때까지 내보낸 행 {len(self.emitted)}개) — {self._limit_reason}"
            )

    def emit(self, row):
        if self._held_rows.pop(id(row), None) is None:
            self._stop(f"{row!r} 를 내보냈다 — 흐름에서 읽은 행을 그대로, 한 번씩만 내보낸다")
        self.emitted.append(row)

    def _stop(self, problem):
        # 풀이가 예외를 잡아 삼켜도 남도록 적어 둔다(merged 가 끝에서 다시 본다).
        self.problem = self.problem or problem
        raise AssertionError(problem)


def merged(merge_streams, rows_of_streams, held_limit=None, limit_reason=""):
    """rows_of_streams(흐름마다의 행 목록)를 흐름으로 바꿔 합치고, 내보낸 행의 목록을 돌려준다."""
    meter = HeldRowMeter(held_limit, limit_reason)
    streams = [CountedStream(rows, meter) for rows in rows_of_streams]
    merge_streams(streams, meter.emit)
    assert meter.problem is None, meter.problem
    return meter.emitted


def expected_rows(rows_of_streams):
    """바른 결과 — 전부 이어 붙여 시각으로 정렬한다. 시각이 같으면 앞선 흐름의 행이, 한 흐름 안에서는 앞선 행이 먼저다."""
    return sorted((row for rows in rows_of_streams for row in rows), key=lambda row: row.time)


def rows_at(stream_name, times):
    """시각의 목록으로 행을 만든다. 글에 흐름의 이름과 차례를 적어 같은 시각의 행도 서로 다르다."""
    return [Row(time, f"{stream_name}-{position}") for position, time in enumerate(times)]


def assert_same_rows(actual, expected):
    """행의 수를 견주고, 처음으로 어긋난 자리를 짧게 알린다."""
    for position, (actual_row, expected_row) in enumerate(zip(actual, expected)):
        assert actual_row == expected_row, f"{position}번째로 내보낸 행이 {actual_row} 이다. 기대는 {expected_row} 이다"
    assert len(actual) == len(expected), f"내보낸 행이 {len(actual)}개다. 읽을 행은 {len(expected)}개였다"
