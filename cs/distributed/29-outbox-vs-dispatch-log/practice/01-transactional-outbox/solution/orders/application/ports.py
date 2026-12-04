"""포트 — application 이 바깥에 바라는 것. 구현은 infra(또는 테스트의 가짜)가 한다."""

from typing import Protocol


class UnitOfWork(Protocol):
    """작업 단위 — 쌓은 쓰기가 commit 에서 한꺼번에 남거나, 하나도 남지 않는다."""

    def save_order(self, order_id, order): ...

    def add_outbox(self, message): ...

    def commit(self): ...

    def rollback(self): ...


class OrderStore(Protocol):
    """주문과 아웃박스를 함께 담는 저장소."""

    def begin(self) -> UnitOfWork: ...

    def load_order(self, order_id): ...

    def pending_outbox(self) -> list: ...

    def mark_published(self, message_id): ...


class Broker(Protocol):
    def publish(self, message): ...


class PointsLedger(Protocol):
    """받는 쪽의 기록 — 처리한 message_id 와 고객별 포인트."""

    def has_processed(self, message_id) -> bool: ...

    def record(self, message_id, customer_id, points): ...

    def points_of(self, customer_id) -> int: ...
