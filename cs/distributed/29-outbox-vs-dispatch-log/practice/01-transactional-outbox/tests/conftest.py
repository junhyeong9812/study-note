"""테스트마다 시간 상한을 건다 — 끝나지 않는 테스트를 실패로 끝낸다.

발행기가 표시를 하지 못한 메시지를 같은 차례 안에서 되풀이해 꺼내면 relay_once 가 끝나지 않는다.
상한이 없으면 실행 전체가 멈춰 어느 테스트가 걸렸는지조차 남지 않는다(이 문제의 테스트는 대개 0.1초 안에 끝난다).
"""

import signal

import pytest

TEST_SECONDS = 5


class TimeLimitExceeded(AssertionError):
    pass


@pytest.fixture(autouse=True)
def time_limit():
    def interrupt(signal_number, frame):
        raise TimeLimitExceeded(
            f"테스트가 {TEST_SECONDS}초 안에 끝나지 않았다 — relay_once 가 한 차례 안에서 "
            "같은 메시지를 끝없이 다시 꺼내고 있지 않은지 본다"
        )

    previous_handler = signal.signal(signal.SIGALRM, interrupt)
    signal.alarm(TEST_SECONDS)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous_handler)
