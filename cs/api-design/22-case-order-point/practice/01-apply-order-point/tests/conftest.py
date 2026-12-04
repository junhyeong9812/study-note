"""테스트마다 시간 상한을 건다 — 끝나지 않는 테스트를 실패로 끝낸다.

동시 요청 테스트는 스레드를 여럿 띄운다. 잠금을 놓지 않거나 트랜잭션 안에서 같은 잠금을 다시 기다리면 끝나지 않는다.
상한이 없으면 실행 전체가 멈춰 어느 테스트가 걸렸는지조차 남지 않는다.
상한은 테스트 모듈의 TEST_SECONDS 로 바꿀 수 있다(없으면 5초 — 이 문제의 테스트는 대개 0.1초 안에 끝난다).
"""

import signal

import pytest

DEFAULT_TEST_SECONDS = 5


class TimeLimitExceeded(AssertionError):
    pass


@pytest.fixture(autouse=True)
def time_limit(request):
    seconds = getattr(request.module, "TEST_SECONDS", DEFAULT_TEST_SECONDS)

    def interrupt(signal_number, frame):
        raise TimeLimitExceeded(
            f"테스트가 {seconds}초 안에 끝나지 않았다 — 잠금을 놓지 않는 길이 있는지, "
            "트랜잭션 안에서 같은 잠금을 다시 기다리지 않는지 본다"
        )

    previous_handler = signal.signal(signal.SIGALRM, interrupt)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous_handler)
