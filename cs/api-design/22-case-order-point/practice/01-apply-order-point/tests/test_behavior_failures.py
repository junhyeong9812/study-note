"""동작 테스트(실패의 갈래) — 조립 지점 build 에 테스트의 가짜 저장소를 끼워, 메모리 저장소로는 만들기 어려운 순간을 만든다.

  - 중간에 끊김: 정해 둔 쓰기에서 저장소가 죽는다 → 원장 · 잔액 · 주문 어디에도 반만 된 흔적이 없어야 한다.
  - 사전 조회와 삽입 사이에 끼어든 요청(TOCTOU): 사전 조회(원장 · 주문의 used_point)는 "적용 전"인데 원장에는 이미 있다 → 두 번 빼지 않는다.
  - 조회로는 잔액이 넉넉한데 조건부 차감은 0 행: 판정은 balance_of 가 아니라 차감이 바꾼 행 수로 → 422 · 원장 되돌리기.
  - 세 쓰기(원장 · 잔액 · 주문)는 트랜잭션 하나 안에서.
가짜 저장소의 꼴은 문제 글의 PointStore 다(recording_store.py).
"""
import pytest

from orderpoint.bootstrap import build
from recording_store import RecordingStore

ORDER = {"order_id": "order-1", "owner_id": "user-1", "total_amount": 20000}


def apply_request(amount, order_id="order-1", requester_id="user-1"):
    return {"method": "POST", "path": f"/orders/{order_id}/point", "requester_id": requester_id, "body": {"use_point_amount": amount}}


def snapshot(store):
    return (store.balance_of("user-1"), store.find_order("order-1")["used_point"], store.ledger.get("order-1"))


def assert_transaction_rules_kept(store):
    problems = store.problems()
    assert not problems, "\n".join(problems)


def test_three_writes_happen_in_one_transaction():
    store = RecordingStore({"user-1": 5000}, [ORDER])
    response = build(store).handle(apply_request(3000))
    assert_transaction_rules_kept(store)
    assert response == {"status": 200, "body": {"order_id": "order-1", "used_point_amount": 3000}}, (
        f"잔액 5000 에 3000 적용 — 200 과 {{order_id, used_point_amount}} 바디여야 한다(받은 응답: {response})"
    )
    assert store.transactions_with_writes == 1, (
        f"쓰기가 있었던 트랜잭션이 {store.transactions_with_writes}개 — 원장 · 잔액 · 주문의 세 쓰기는 트랜잭션 하나에 묶는다"
    )
    assert snapshot(store) == (2000, 3000, {"order_id": "order-1", "user_id": "user-1", "amount": 3000}), (
        f"세 쓰기가 다 남아야 한다 — (잔액, used_point, 원장) = {snapshot(store)}"
    )


@pytest.mark.parametrize("dies_at", ["insert_ledger", "deduct_balance_if_enough", "record_used_point"])
def test_store_dying_midway_leaves_no_half_done_state(dies_at):
    store = RecordingStore({"user-1": 5000}, [ORDER], fail_on=dies_at)
    response = build(store).handle(apply_request(3000))
    assert_transaction_rules_kept(store)
    assert response == {"status": 500, "body": {"error": "internal_error"}}, (
        f"저장소가 {dies_at} 에서 죽었으면 500 internal_error 다(클라이언트가 다시 보내도 되는 실패) — 받은 응답: {response}"
    )
    assert snapshot(store) == (5000, 0, None), (
        f"{dies_at} 에서 죽은 뒤 반만 된 흔적이 남았다 — (잔액, used_point, 원장) = {snapshot(store)}"
    )


def test_store_back_after_dying_lets_the_retry_succeed_once():
    store = RecordingStore({"user-1": 5000}, [ORDER], fail_on="record_used_point")
    app = build(store)
    app.handle(apply_request(3000))
    store.fail_on = None
    response = app.handle(apply_request(3000))
    assert response == {"status": 200, "body": {"order_id": "order-1", "used_point_amount": 3000}}, (
        f"죽은 요청은 아무것도 남기지 않았으니 재시도는 처음 적용처럼 200 이다(받은 응답: {response}) — "
        "죽은 요청의 원장이 남아 재시도를 막는지 본다"
    )
    assert snapshot(store) == (2000, 3000, {"order_id": "order-1", "user_id": "user-1", "amount": 3000}), (
        "죽은 뒤의 재시도가 곧 복구다 — 한 번만 빠져야 한다"
    )


def test_insufficient_point_rolls_back_the_ledger_line():
    store = RecordingStore({"user-1": 1000}, [ORDER])
    response = build(store).handle(apply_request(3000))
    assert_transaction_rules_kept(store)
    assert response == {"status": 422, "body": {"error": "insufficient_point"}}, f"잔액 1000 에 3000 — 422 insufficient_point(받은 응답: {response})"
    assert snapshot(store) == (1000, 0, None), (
        f"잔액 부족인데 흔적이 남았다 — (잔액, used_point, 원장) = {snapshot(store)}. 원장을 먼저 넣었다면 그것도 되돌려야 한다"
    )


def test_deduct_changing_no_rows_is_insufficient_even_if_balance_looked_enough():
    """balance_of 는 5000 이라 답하지만, 차감 직전에 다른 요청이 잔액을 가져가 조건부 차감은 0 행을 바꿨다."""
    store = RecordingStore({"user-1": 5000}, [ORDER], balance_taken_at_deduct=True)
    response = build(store).handle(apply_request(3000))
    assert_transaction_rules_kept(store)
    assert store.deduct_attempts, "deduct_balance_if_enough 를 부르지 않았다 — 잔액은 조건부 차감 하나로 뺀다"
    assert response == {"status": 422, "body": {"error": "insufficient_point"}}, (
        f"조건부 차감이 0 행을 바꿨으면 잔액 부족(422 insufficient_point)이다(받은 응답: {response}) — "
        "balance_of 로 먼저 본 값은 안내일 뿐이다. 판정은 deduct_balance_if_enough 가 돌려준 바꾼 행 수로 한다"
    )
    assert snapshot(store) == (5000, 0, None), (
        f"차감이 0 행이었는데 흔적이 남았다 — (잔액, used_point, 원장) = {snapshot(store)}. 먼저 넣은 원장도 되돌려야 한다"
    )


def already_applied_by_another_request():
    """다른 요청이 사전 조회와 삽입 사이에 먼저 3000 을 적용해 커밋했다 — 이 요청의 조회(find_ledger · find_order 의
    used_point)는 그것을 못 보고 적용 전 값을 낸다. 이미 적용됐음을 알려 주는 것은 insert_ledger 의 False 뿐이다."""
    return RecordingStore(
        {"user-1": 2000},
        [dict(ORDER, used_point=3000)],
        ledger=[{"order_id": "order-1", "user_id": "user-1", "amount": 3000}],
        stale_reads=True,
    )


def test_stale_precheck_with_same_amount_replays_without_deducting_again():
    store = already_applied_by_another_request()
    response = build(store).handle(apply_request(3000))
    assert_transaction_rules_kept(store)
    assert store.balance_of("user-1") == 2000, (
        "원장 넣기가 False(이미 있음)였는데 잔액이 줄었다 — 사전 조회가 '적용 전'이라 했어도 insert_ledger 가 False 면 "
        "차감하지 않는다(차감을 먼저 했다면 되돌린다). 사전 조회는 방어가 아니라 최적화다"
    )
    assert response == {"status": 200, "body": {"order_id": "order-1", "used_point_amount": 3000}}, (
        f"이미 같은 금액으로 적용된 주문이다 — 첫 응답과 같은 200 이어야 한다(받은 응답: {response}). "
        "조회(find_ledger · find_order)는 적용 전 값을 냈다 — 이미 적용됐음은 insert_ledger 의 False 로만 알 수 있다. "
        "False 를 받으면 원장의 줄로 재요청에 답한다"
    )


def test_stale_precheck_with_different_amount_is_conflict():
    store = already_applied_by_another_request()
    response = build(store).handle(apply_request(1000))
    assert_transaction_rules_kept(store)
    assert store.balance_of("user-1") == 2000, "원장 넣기가 False 였는데 잔액이 줄었다 — 이미 적용된 주문은 다시 차감하지 않는다"
    assert response == {"status": 409, "body": {"error": "point_already_applied"}}, (
        f"이미 3000 으로 적용된 주문에 1000 — 다른 금액의 재요청은 409 point_already_applied 다(받은 응답: {response}). "
        "이미 적용됐음은 insert_ledger 의 False 로만 알 수 있다 — 조회는 적용 전 값을 냈다"
    )
