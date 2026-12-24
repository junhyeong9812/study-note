"""테스트가 끼우는 가짜 — 연락처 저장소 · 발송 공급자 · 기다림. 부른 것을 적어 두기만 하고 실제로 기다리지 않는다."""

from notify.models import Notification
from notify.ports import PermanentFailure, TemporaryFailure

SEND_LIMIT = 1_000  # 테스트 하나가 보내는 것은 많아야 이백 번이다 — 넘으면 끝없이 다시 보내는 것이다


class FakeDirectory:
    def __init__(self, contacts):
        self._contacts = dict(contacts)
        self.lookups = 0

    def find_contact(self, user_id):
        self.lookups += 1
        return self._contacts.get(user_id)

    def find_contacts(self, user_ids):
        self.lookups += 1
        return {user_id: self._contacts[user_id] for user_id in user_ids if user_id in self._contacts}


class FakeGateway:
    """failures: {연락처: [첫 시도의 실패, 둘째 시도의 실패, …]} — 적힌 것을 다 쓰면 성공한다."""

    def __init__(self, failures=None):
        self._failures = {contact: list(planned) for contact, planned in (failures or {}).items()}
        self.attempts = []  # 부른 차례대로 (연락처, 글, 멱등 키)

    def send(self, contact, message, idempotency_key):
        self.attempts.append((contact, message, idempotency_key))
        if len(self.attempts) > SEND_LIMIT:
            raise AssertionError(f"공급자를 {SEND_LIMIT}번 넘게 불렀다 — 다시 보내기가 끝나지 않는다")
        planned = self._failures.get(contact)
        if planned:
            raise planned.pop(0)

    def keys_for(self, contact):
        return [key for sent_to, _, key in self.attempts if sent_to == contact]


class RecordedWait:
    def __init__(self):
        self.seconds = []

    def __call__(self, seconds):
        self.seconds.append(seconds)


def temporary(times):
    return [TemporaryFailure("공급자가 바쁘다(테스트)") for _ in range(times)]


def permanent():
    return [PermanentFailure("없는 번호(테스트)")]


def notification_for(number):
    return Notification(f"notification-{number}", f"user-{number}", f"안내 {number}")


def contacts_for(numbers):
    return {f"user-{number}": f"contact-{number}" for number in numbers}
