"""발송이 바깥에 기대는 것 — 연락처 저장소와 발송 공급자."""

from collections.abc import Iterable
from typing import Protocol


class TemporaryFailure(Exception):
    """잠시 뒤 다시 보내면 될 수 있는 실패(응답 없음 · 공급자가 바쁨)."""


class PermanentFailure(Exception):
    """다시 보내도 되지 않는 실패(없는 번호 · 수신 거부)."""


class ContactDirectory(Protocol):
    def find_contact(self, user_id: str) -> str | None:
        """한 사람의 연락처. 없으면 None."""

    def find_contacts(self, user_ids: Iterable[str]) -> dict[str, str]:
        """여러 사람의 연락처를 {사용자 id: 연락처} 로. 연락처가 없는 사람은 빠진다."""


class MessageGateway(Protocol):
    def send(self, contact: str, message: str, idempotency_key: str) -> None:
        """한 통을 보낸다. 실패하면 TemporaryFailure 또는 PermanentFailure 를 던진다."""
