"""알림 한 통을 보낸다 — 일시 실패면 기다렸다가 다시 보낸다."""

from collections.abc import Callable

from notify.models import REJECTED, RETRIES_EXHAUSTED, Notification
from notify.ports import MessageGateway, PermanentFailure, TemporaryFailure

MAX_ATTEMPTS = 3
FIRST_WAIT_SECONDS = 1


class DeliveryFailed(Exception):
    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


def deliver(
    notification: Notification,
    contact: str,
    gateway: MessageGateway,
    wait: Callable[[int], None],
) -> None:
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            gateway.send(contact, notification.message, idempotency_key=notification.notification_id)
            return
        except PermanentFailure as failure:
            raise DeliveryFailed(REJECTED) from failure
        except TemporaryFailure:
            if attempt < MAX_ATTEMPTS:
                wait(FIRST_WAIT_SECONDS * 2 ** (attempt - 1))
    raise DeliveryFailed(RETRIES_EXHAUSTED)
