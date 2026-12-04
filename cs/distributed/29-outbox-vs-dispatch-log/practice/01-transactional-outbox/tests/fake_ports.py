"""테스트가 조립 지점에 끼우는 가짜 포트 — 저장소(store)와 브로커(broker). 실패를 한 번씩 주입할 수 있다.

진짜 DB 처럼 굴게 한 것 두 가지:
- 작업 단위(unit of work)는 commit 해야 보인다. commit 전에 실패하거나 commit 하지 않고 버리면 아무것도 남지 않는다.
- 저장할 때와 읽을 때 값을 복사한다. 저장한 객체를 나중에 고쳐도 저장된 것은 바뀌지 않는다.
"""

import copy
import json

PUBLISH_LIMIT = 1_000  # 테스트 하나가 내보내는 메시지는 열 개 안팎이다 — 넘으면 끝없이 도는 발행기
REQUIRED_MESSAGE_FIELDS ={"message_id": str, "order_id": str, "status": str, "customer_id": str, "amount": int}


class StoreFailure(Exception):
    """가짜 저장소가 주입받아 던지는 실패 — DB 연결이 끊긴 것과 같다."""


class BrokerDown(Exception):
    """가짜 브로커가 주입받아 던지는 실패 — 브로커가 내려간 것과 같다."""


def check_message(message):
    """메시지의 꼴 — 브로커로 나가는 것은 JSON 으로 옮길 수 있는 dict 이고 정해진 칸을 가진다."""
    assert isinstance(message, dict), f"메시지는 dict 여야 한다: {type(message).__name__}"
    for field, field_type in REQUIRED_MESSAGE_FIELDS.items():
        assert field in message, f"메시지에 {field} 칸이 없다: {message!r}"
        assert type(message[field]) is field_type, (
            f"메시지의 {field} 칸은 {field_type.__name__} 여야 한다: {message[field]!r}"
        )
    try:
        return json.loads(json.dumps(message))
    except (TypeError, ValueError) as error:
        raise AssertionError(f"메시지를 JSON 으로 옮길 수 없다(브로커로 나가는 글이다): {error}") from error


class FakeUnitOfWork:
    """작업 단위 하나 — save_order · add_outbox 로 쌓고 commit 으로 한꺼번에 남긴다."""

    def __init__(self, store):
        self._store = store
        self._orders = {}
        self._messages = []
        self._finished = False

    def _check_open(self, operation):
        assert not self._finished, f"이미 commit/rollback 한 작업 단위에 {operation} 을 불렀다 — 작업 단위는 begin() 으로 새로 연다"

    def save_order(self, order_id, order):
        self._check_open("save_order")
        assert isinstance(order_id, str), f"order_id 는 str 이어야 한다: {order_id!r}"
        self._store._maybe_fail("save_order")
        self._orders[order_id] = copy.deepcopy(order)

    def add_outbox(self, message):
        self._check_open("add_outbox")
        message = check_message(message)
        self._store._maybe_fail("add_outbox")
        self._messages.append(message)

    def commit(self):
        self._check_open("commit")
        self._store._maybe_fail("commit")
        self._finished = True
        self._store._apply(self._orders, self._messages)

    def rollback(self):
        self._finished = True


class FakeStore:
    """저장소 포트의 가짜. 테스트만 쓰는 것: fail_next · commits · committed_messages · published_ids."""

    def __init__(self):
        self._orders = {}
        self._outbox = []  # [{"message": dict, "published": bool}] — commit 된 차례
        self._failures = {}  # 연산 이름 → 그 연산이 몇 번 더 성공한 뒤 한 번 실패하나
        self.commits = []  # commit 마다 {"orders": [order_id…], "messages": [message…]}

    # --- 테스트가 실패를 주입한다 ---------------------------------------------------------------

    def fail_next(self, operation, after_successes=0):
        """operation(save_order · add_outbox · commit · mark_published)이 after_successes 번 성공한 뒤 한 번 실패한다."""
        self._failures[operation] = after_successes

    def _maybe_fail(self, operation):
        if operation not in self._failures:
            return
        if self._failures[operation] == 0:
            del self._failures[operation]
            raise StoreFailure(f"저장소 실패(주입): {operation}")
        self._failures[operation] -= 1

    def _apply(self, orders, messages):
        known_ids = {entry["message"]["message_id"] for entry in self._outbox}
        new_ids = [message["message_id"] for message in messages]
        duplicated = (known_ids & set(new_ids)) or {item for item in new_ids if new_ids.count(item) > 1}
        assert not duplicated, f"아웃박스에 같은 message_id 가 두 번 들어간다: {sorted(duplicated)}"
        self._orders.update(orders)
        self._outbox += [{"message": message, "published": False} for message in messages]
        self.commits.append({"orders": sorted(orders), "messages": copy.deepcopy(messages)})

    # --- 포트(앱이 부른다) -----------------------------------------------------------------------

    def begin(self):
        return FakeUnitOfWork(self)

    def load_order(self, order_id):
        return copy.deepcopy(self._orders.get(order_id))

    def pending_outbox(self):
        return [copy.deepcopy(entry["message"]) for entry in self._outbox if not entry["published"]]

    def mark_published(self, message_id):
        self._maybe_fail("mark_published")
        for entry in self._outbox:
            if entry["message"]["message_id"] == message_id:
                entry["published"] = True
                return
        raise KeyError(f"아웃박스에 없는 message_id 를 표시하려 했다: {message_id!r}")

    # --- 테스트가 본다 ---------------------------------------------------------------------------

    def committed_messages(self):
        return [copy.deepcopy(entry["message"]) for entry in self._outbox]

    def published_ids(self):
        return [entry["message"]["message_id"] for entry in self._outbox if entry["published"]]


class FakeBroker:
    """브로커 포트의 가짜 — 받은 메시지를 차례대로 모은다(JSON 으로 한 번 옮긴 사본)."""

    def __init__(self):
        self.published = []
        self._failure_after = None

    def fail_next(self, after_successes=0):
        """publish 가 after_successes 번 성공한 뒤 한 번 실패한다(그 메시지는 받지 않는다)."""
        self._failure_after = after_successes

    def publish(self, message):
        assert len(self.published) < PUBLISH_LIMIT, (
            f"브로커가 메시지를 {PUBLISH_LIMIT}개 넘게 받았다 — relay_once 가 표시하지 않은 메시지를 끝없이 다시 내보낸다"
        )
        message = check_message(message)
        if self._failure_after is not None:
            if self._failure_after == 0:
                self._failure_after = None
                raise BrokerDown("브로커 실패(주입)")
            self._failure_after -= 1
        self.published.append(message)

    def published_ids(self):
        return [message["message_id"] for message in self.published]
