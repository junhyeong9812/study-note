"""시각순으로 정렬된 흐름 여러 개를 시각순의 흐름 하나로 합친다."""

import heapq


def merge_streams(streams, emit):
    """streams 의 행을 전부 합쳐, 시각이 이른 것부터 emit(row) 로 하나씩 내보낸다.

    흐름은 저마다 정렬돼 있으므로, 다음에 내보낼 행은 언제나 각 흐름의 맨 앞 행 가운데 있다.
    그래서 흐름마다 맨 앞 하나만 들고 있으면 된다.
    """
    # 힙의 원소는 (시각, 흐름의 번호, 행)이다. 시각이 같으면 번호가 작은 흐름이 먼저 나온다.
    # 한 흐름의 행은 힙에 하나뿐이라 번호가 겹치지 않는다 — 견줄 수 없는 행끼리 견주는 일이 없다.
    heads = []
    for stream_number, stream in enumerate(streams):
        row = next(stream, None)
        if row is not None:
            heads.append((row.time, stream_number, row))
    heapq.heapify(heads)

    while heads:
        _, stream_number, row = heads[0]
        # 내보낸 뒤에 읽는다. 방금 나간 행의 자리에 같은 흐름의 다음 행이 들어온다.
        emit(row)
        next_row = next(streams[stream_number], None)
        if next_row is None:
            heapq.heappop(heads)
        else:
            heapq.heapreplace(heads, (next_row.time, stream_number, next_row))
