"""시각순으로 정렬된 흐름 여러 개를 시각순의 흐름 하나로 합친다."""


def merge_streams(streams, emit):
    """streams 의 행을 전부 합쳐, 시각이 이른 것부터 emit(row) 로 하나씩 내보낸다.

    결과는 맞다. 그러나 첫 행을 내보내기 전에 모든 행을 읽어 들고 있는다.
    """
    rows = []
    for stream in streams:
        for row in stream:
            rows.append(row)
    rows.sort(key=lambda row: row.time)
    for row in rows:
        emit(row)
