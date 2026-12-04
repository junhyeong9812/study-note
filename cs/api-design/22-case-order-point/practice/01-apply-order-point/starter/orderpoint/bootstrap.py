"""조립 지점 — 계층을 만들고 이어 붙인다. 네 계층을 모두 아는 곳은 여기 하나다."""


def build(store):
    """store(PointStore 의 꼴을 따르는 저장소)로 앱을 조립해 돌려준다.

    돌려주는 것은 `handle(request: dict) -> dict` 를 가진 api 계층의 객체다.
    store 는 무엇이든 될 수 있다 — new_memory_store 가 만든 것이든, 테스트가 끼워 넣는 가짜든.
    """
    raise NotImplementedError("계층을 나눠 만든 뒤 여기서 조립한다")


def new_memory_store(balances, orders):
    """infra 계층의 메모리 저장소를 만들어 돌려준다.

    balances: {사용자 id: 보유 포인트} · orders: [{"order_id", "owner_id", "total_amount"}, ...]
    """
    raise NotImplementedError("infra 계층에 저장소를 만든 뒤 여기서 돌려준다")
