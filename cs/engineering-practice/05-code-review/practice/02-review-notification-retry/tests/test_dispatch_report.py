"""묶음의 결과와 연락처 조회(요구사항 1 ~ 3)."""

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


def summary(report):
    return list(report.sent), [(failed.notification_id, failed.reason) for failed in report.failed]


def test_every_notification_is_sent_in_the_given_order():
    gateway = FakeGateway()
    report = dispatch(
        [notification_for(2), notification_for(1), notification_for(3)],
        FakeDirectory(contacts_for([1, 2, 3])),
        gateway,
        RecordedWait(),
    )
    assert [(contact, message) for contact, message, _ in gateway.attempts] == [
        ("contact-2", "안내 2"),
        ("contact-1", "안내 1"),
        ("contact-3", "안내 3"),
    ], f"요구사항 1(발송): 받은 차례대로 한 통씩 그 사람의 연락처로 보낸다 — 보낸 것 {gateway.attempts}"
    assert summary(report) == (["notification-2", "notification-1", "notification-3"], []), (
        f"요구사항 1(발송): 모두 보냈으면 sent 에 받은 차례대로 있고 failed 는 비어 있다 — 받은 결과 {summary(report)}"
    )


def test_two_notifications_for_one_user_are_both_sent():
    first, second = Notification("order-paid", "user-1", "결제됨"), Notification("order-shipped", "user-1", "발송됨")
    gateway = FakeGateway()
    report = dispatch([first, second], FakeDirectory(contacts_for([1])), gateway, RecordedWait())
    assert [message for _, message, _ in gateway.attempts] == ["결제됨", "발송됨"], (
        f"요구사항 1(발송): 한 사람에게 가는 알림이 둘이면 둘 다 보낸다 — 보낸 것 {gateway.attempts}"
    )
    assert summary(report) == (["order-paid", "order-shipped"], [])


def test_empty_batch():
    gateway = FakeGateway()
    report = dispatch([], FakeDirectory({}), gateway, RecordedWait())
    assert (summary(report), gateway.attempts) == (([], []), []), "요구사항 1(발송): 빈 묶음이면 보내는 것도 결과도 없다"


@pytest.mark.parametrize(
    ("failures", "expected_reason"),
    [(permanent, "rejected"), (lambda: temporary(3), "retries_exhausted")],
    ids=["rejected", "retries_exhausted"],
)
def test_undelivered_notification_is_reported_as_failed(failures, expected_reason):
    report = dispatch(
        [notification_for(1), notification_for(2), notification_for(3)],
        FakeDirectory(contacts_for([1, 2, 3])),
        FakeGateway({"contact-2": failures()}),
        RecordedWait(),
    )
    assert summary(report) == (["notification-1", "notification-3"], [("notification-2", expected_reason)]), (
        "요구사항 2(결과): 셋 가운데 둘째가 끝내 가지 않았다 — sent 에는 간 것만, failed 에는 가지 않은 것이 "
        f"까닭 {expected_reason!r} 와 함께 있어야 한다. 받은 (sent, failed) = {summary(report)}"
    )


def test_user_without_contact_is_reported_and_not_sent():
    gateway = FakeGateway()
    report = dispatch(
        [notification_for(1), notification_for(2)], FakeDirectory(contacts_for([2])), gateway, RecordedWait()
    )
    assert summary(report) == (["notification-2"], [("notification-1", "no_contact")]), (
        f"요구사항 2(결과): 연락처가 없으면 까닭 'no_contact' 로 남고 나머지는 나간다 — 받은 (sent, failed) = {summary(report)}"
    )
    assert len(gateway.attempts) == 1, "요구사항 2(결과): 연락처가 없는 알림으로는 공급자를 부르지 않는다"


def test_mixed_batch_is_reported_in_the_given_order():
    report = dispatch(
        [notification_for(number) for number in range(1, 8)],
        FakeDirectory(contacts_for([1, 2, 3, 5, 6, 7])),
        FakeGateway({"contact-2": permanent(), "contact-6": temporary(3)}),
        RecordedWait(),
    )
    expected = (
        ["notification-1", "notification-3", "notification-5", "notification-7"],
        [("notification-2", "rejected"), ("notification-4", "no_contact"), ("notification-6", "retries_exhausted")],
    )
    assert summary(report) == expected, (
        "요구사항 2(결과): 까닭이 서로 달라도 sent 와 failed 는 저마다 받은 차례대로다 — "
        f"받은 (sent, failed) = {summary(report)}"
    )


@pytest.mark.parametrize("batch_size", [1, 2, 200])
def test_contact_lookups_do_not_grow_with_the_batch(batch_size):
    numbers = range(batch_size)
    directory = FakeDirectory(contacts_for(numbers))
    dispatch([notification_for(number) for number in numbers], directory, FakeGateway(), RecordedWait())
    assert directory.lookups <= 1, (
        f"요구사항 3(연락처 조회): 묶음 하나에 저장소를 한 번까지 부른다 — 알림 {batch_size}개에 {directory.lookups}번 불렀다"
    )
