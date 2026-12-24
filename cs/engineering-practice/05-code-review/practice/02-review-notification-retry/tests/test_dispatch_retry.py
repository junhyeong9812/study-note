"""다시 보내기 — 몇 번, 얼마나 기다려, 어떤 멱등 키로(요구사항 4 ~ 6)."""

import pytest

from fake_ports import (
    FakeDirectory,
    FakeGateway,
    RecordedWait,
    contacts_for,
    notification_for,
    permanent,
    temporary,
)
from notify.dispatch import dispatch
from notify.models import Notification


def dispatch_numbers(numbers, failures):
    gateway, wait = FakeGateway(failures), RecordedWait()
    dispatch([notification_for(number) for number in numbers], FakeDirectory(contacts_for(numbers)), gateway, wait)
    return gateway, wait


@pytest.mark.parametrize(
    ("failure_count", "expected_attempts"), [(0, 1), (1, 2), (2, 3), (3, 3), (5, 3)]
)
def test_temporary_failure_is_tried_up_to_three_times(failure_count, expected_attempts):
    gateway, _ = dispatch_numbers([1], {"contact-1": temporary(failure_count)})
    assert len(gateway.attempts) == expected_attempts, (
        f"요구사항 4(다시 보내기): 일시 실패가 {failure_count}번 이어질 때 시도는 {expected_attempts}번이어야 하는데 "
        f"{len(gateway.attempts)}번이다"
    )


def test_permanent_failure_is_not_tried_again():
    gateway, wait = dispatch_numbers([1], {"contact-1": permanent()})
    assert (len(gateway.attempts), wait.seconds) == (1, []), (
        "요구사항 4(다시 보내기): 영구 실패는 한 번으로 끝내고 기다리지 않는다 — "
        f"시도 {len(gateway.attempts)}번, 기다림 {wait.seconds}"
    )


def test_permanent_failure_after_a_temporary_one_ends_the_attempts():
    gateway, wait = dispatch_numbers([1], {"contact-1": temporary(1) + permanent()})
    assert (len(gateway.attempts), wait.seconds) == (2, [1]), (
        "요구사항 4(다시 보내기): 일시 실패 뒤의 영구 실패에서 끝낸다 — "
        f"시도 {len(gateway.attempts)}번, 기다림 {wait.seconds}"
    )


@pytest.mark.parametrize(
    ("failure_count", "expected_waits"),
    [(0, []), (1, [1]), (2, [1, 2]), (3, [1, 2])],
    ids=["0_failures", "1_failure", "2_failures", "3_failures"],
)
def test_waits_between_attempts(failure_count, expected_waits):
    _, wait = dispatch_numbers([1], {"contact-1": temporary(failure_count)})
    assert wait.seconds == expected_waits, (
        f"요구사항 5(기다림): 일시 실패가 {failure_count}번 이어질 때 시도와 시도 사이의 기다림은 {expected_waits}초여야 하는데 "
        f"{wait.seconds} 이다"
    )


def test_each_notification_starts_its_own_attempts_and_waits():
    gateway, wait = dispatch_numbers([1, 2], {"contact-1": temporary(1), "contact-2": temporary(1)})
    assert (len(gateway.attempts), wait.seconds) == (4, [1, 1]), (
        "요구사항 4 · 5: 시도 횟수와 기다림은 알림마다 처음부터 센다 — "
        f"시도 {len(gateway.attempts)}번, 기다림 {wait.seconds}"
    )


def test_every_attempt_of_one_notification_uses_the_same_key():
    gateway, _ = dispatch_numbers([1], {"contact-1": temporary(2)})
    keys = gateway.keys_for("contact-1")
    assert len(set(keys)) == 1, (
        f"요구사항 6(멱등 키): 공급자가 시도 {len(keys)}번을 한 통의 알림으로 알아볼 수 없다 — 받은 키 {keys}"
    )


def test_different_notifications_use_different_keys():
    gateway, _ = dispatch_numbers([1, 2, 3], {})
    keys = [key for _, _, key in gateway.attempts]
    assert all(isinstance(key, str) and key for key in keys) and len(set(keys)) == 3, (
        f"요구사항 6(멱등 키): 알림이 다르면 키도 다른, 비어 있지 않은 글자여야 한다 — 받은 키 {keys}"
    )


def test_notifications_to_one_user_use_different_keys():
    # 첫째와 셋째는 받는 사람과 글까지 같지만 다른 알림이다.
    notifications = [
        Notification("order-1-paid", "user-1", "결제됨"),
        Notification("order-1-shipped", "user-1", "발송됨"),
        Notification("order-2-paid", "user-1", "결제됨"),
    ]
    gateway = FakeGateway()
    dispatch(notifications, FakeDirectory(contacts_for([1])), gateway, RecordedWait())
    keys = gateway.keys_for("contact-1")
    assert len(keys) == 3 and len(set(keys)) == 3, (
        f"요구사항 6(멱등 키): 한 사람에게 가는 알림 셋은 받는 사람이나 글이 같아도 서로 다른 알림이다 — 받은 키 {keys}"
    )
