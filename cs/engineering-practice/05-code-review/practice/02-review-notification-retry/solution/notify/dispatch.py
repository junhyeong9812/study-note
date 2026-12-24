"""알림 묶음을 차례로 보내고 결과를 모은다."""

import logging
from collections.abc import Callable

from notify.delivery import DeliveryFailed, deliver
from notify.models import NO_CONTACT, DispatchReport, FailedNotification, Notification
from notify.ports import ContactDirectory, MessageGateway

logger = logging.getLogger(__name__)


def dispatch(
    notifications: list[Notification],
    directory: ContactDirectory,
    gateway: MessageGateway,
    wait: Callable[[int], None],
) -> DispatchReport:
    report = DispatchReport()
    contacts = directory.find_contacts({notification.user_id for notification in notifications})
    for notification in notifications:
        contact = contacts.get(notification.user_id)
        if contact is None:
            report.failed.append(FailedNotification(notification.notification_id, NO_CONTACT))
            continue
        try:
            deliver(notification, contact, gateway, wait)
        except DeliveryFailed as failure:
            logger.warning("알림 발송 실패 id=%s reason=%s", notification.notification_id, failure.reason)
            report.failed.append(FailedNotification(notification.notification_id, failure.reason))
            continue
        report.sent.append(notification.notification_id)
    return report
