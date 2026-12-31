"""알림과 발송 결과의 꼴."""

from dataclasses import dataclass, field

NO_CONTACT = "no_contact"
REJECTED = "rejected"
RETRIES_EXHAUSTED = "retries_exhausted"


@dataclass(frozen=True)
class Notification:
    notification_id: str
    user_id: str
    message: str


@dataclass(frozen=True)
class FailedNotification:
    notification_id: str
    reason: str  # NO_CONTACT · REJECTED · RETRIES_EXHAUSTED


@dataclass
class DispatchReport:
    sent: list[str] = field(default_factory=list)  # 보낸 알림의 id
    failed: list[FailedNotification] = field(default_factory=list)
