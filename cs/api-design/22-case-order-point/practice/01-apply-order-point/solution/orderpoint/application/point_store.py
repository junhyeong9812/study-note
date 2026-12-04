"""포트 — application 이 저장소에 바라는 꼴. infra 가 이 꼴을 채우고, 테스트는 같은 꼴의 가짜를 끼운다."""
from typing import ContextManager, Protocol


class PointStore(Protocol):
    def transaction(self) -> ContextManager[None]:
        """블록 안의 쓰기는 블록이 예외 없이 끝나야 남는다 — 예외로 끝나면 전부 되돌린다."""

    def find_order(self, order_id: str) -> dict | None:
        """{"order_id", "owner_id", "total_amount", "used_point"} · 없으면 None"""

    def find_ledger(self, order_id: str) -> dict | None:
        """{"order_id", "user_id", "amount"} · 없으면 None"""

    def insert_ledger(self, order_id: str, user_id: str, amount: int) -> bool:
        """넣었으면 True · 같은 order_id 가 이미 있으면 False (UNIQUE)"""

    def deduct_balance_if_enough(self, user_id: str, amount: int) -> int:
        """바꾼 행 수 — 잔액이 넉넉해 뺐으면 1, 모자라면 0 (조건부 UPDATE)"""

    def record_used_point(self, order_id: str, amount: int) -> None:
        """주문에 사용한 포인트를 적는다."""

    def balance_of(self, user_id: str) -> int:
        """보유 포인트 · 모르는 사용자면 0"""
