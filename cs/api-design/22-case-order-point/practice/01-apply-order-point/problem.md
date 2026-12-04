# 주문 포인트 적용 — 네 계층으로 나누기

`POST /orders/{order_id}/point` 를 domain · application · infra · api 네 계층으로 나눠 만든다.\
주제 글이 말로 푼 세 장치 — 조건부 차감(확인과 차감이 한 동작) · `order_id` UNIQUE(주문당 한 번) · 원장과 잔액과 주문을 묶는 한 트랜잭션 — 를 계층 사이의 약속으로 옮겨 보는 문제다.\
HTTP 서버는 띄우지 않는다. api 계층은 요청 사전(dict)을 받아 응답 사전을 내는 얇은 처리기다. 표준 라이브러리만 쓴다.

요점은 세 가지다.
application 은 저장소를 포트(아래 `PointStore`)로만 부른다 — 그래서 테스트가 자기 가짜 저장소를 끼워 "중간에 끊김"과 "사전 조회 뒤에 끼어든 요청"을 만들 수 있다.
같은 주문의 재요청은 차감하지 않는다 — 사전 조회가 낡았어도.
반만 된 상태를 남기지 않는다 — 잔액 부족이어도, 저장소가 중간에 죽어도.

## 만들 것

패키지 `orderpoint` 를 이 꼴로 만든다. 시작 폴더(`starter/`)에는 `orderpoint/__init__.py` 와 조립 지점 `orderpoint/bootstrap.py` 만 있다. 나머지 폴더 · 파일은 직접 만든다.

```text
orderpoint/
  __init__.py
  bootstrap.py     조립 지점 — 네 계층을 모두 아는 곳은 여기 하나
  domain/          규칙 — 주문의 주인인가 · 금액이 맞는가 · 같은 주문의 재요청을 어떻게 답하나
  application/     유스케이스 — 포트(PointStore)를 불러 한 요청을 처리한다
  infra/           포트를 채우는 메모리 저장소
  api/             요청 사전 → 응답 사전 (길 · 요청자 · 바디를 읽고, 거절의 까닭을 상태 번호로)
```

계층 폴더 안의 파일 이름 · 클래스 이름 · 나누는 법은 자유다. `orderpoint/` 바로 아래에는 위의 넷과 두 파일만 둔다. 각 계층 폴더에는 `__init__.py` 말고 코드 파일이 하나 이상 있어야 한다. `__init__.py` 는 두어도 되고 빼도 된다.

테스트가 쓰는 약속은 아래 셋뿐이다.

| 약속 | 자리 | 꼴 |
|---|---|---|
| 조립 | `orderpoint/bootstrap.py` | `build(store)` → `handle(request: dict) -> dict` 를 가진 객체(api 계층에 산다) |
| 메모리 저장소 | `orderpoint/bootstrap.py` | `new_memory_store(balances, orders)` → `PointStore` 꼴의 객체(infra 계층에 산다) |
| 포트 | 어디에 적든 자유 | `PointStore` — 아래 일곱 메서드 |

`new_memory_store` 의 `balances` 는 `{사용자 id: 보유 포인트}`, `orders` 는 `[{"order_id", "owner_id", "total_amount"}, ...]` 다. 주문의 `used_point` 는 `0` 에서 시작한다. 받은 사전을 그대로 쥐지 않고 제 것으로 옮겨 담는다.

포트의 꼴은 다음과 같다. 테스트의 가짜 저장소도 이 꼴이므로, application 은 이 일곱 메서드만 부른다.

```python
class PointStore(Protocol):
    def transaction(self): ...
        # with 블록. 블록 안의 쓰기는 블록이 예외 없이 끝나야 남는다 — 예외로 끝나면 전부 되돌린다.
        # 블록 안에서 다시 열지 않는다(요청 하나 = 트랜잭션 하나).
        # with 가 돌려주는 값은 정해 두지 않았다(가짜 저장소는 None 을 준다) — `as` 로 받아 쓰지 않고 메서드는 저장소에 부른다.
    def find_order(self, order_id: str) -> dict | None: ...
        # {"order_id", "owner_id", "total_amount", "used_point"} · 없으면 None · 적용 전 주문의 used_point 는 0
    def find_ledger(self, order_id: str) -> dict | None: ...
        # 원장의 그 주문 줄 {"order_id", "user_id", "amount"} · 없으면 None
    def insert_ledger(self, order_id: str, user_id: str, amount: int) -> bool: ...
        # 넣었으면 True · 같은 order_id 가 이미 있으면 넣지 않고 False (UNIQUE)
    def deduct_balance_if_enough(self, user_id: str, amount: int) -> int: ...
        # 바꾼 행 수 — 잔액이 넉넉해 뺐으면 1, 모자라면 빼지 않고 0 (조건부 UPDATE)
    def record_used_point(self, order_id: str, amount: int) -> None: ...
        # 주문에 사용한 포인트를 적는다
    def balance_of(self, user_id: str) -> int: ...
        # 보유 포인트 · 모르는 사용자면 0
```

잔액을 통째로 쓰는 메서드(`set_balance` 같은 것)는 포트에 없다. 잔액을 바꾸는 길은 조건부 차감 하나다.\
`balance_of` 로 잔액을 먼저 볼 수는 있다. 그러나 그 값은 안내일 뿐이다 — 읽은 뒤 차감하기 전에 다른 요청이 잔액을 가져갈 수 있다. 잔액 부족의 판정은 `deduct_balance_if_enough` 가 돌려준 바꾼 행 수로 한다.

## 요청과 응답

요청 사전은 이 꼴이다. `requester_id` 는 인증이 끝난 요청자다(토큰에서 꺼낸 자리라고 생각한다). 바디의 다른 칸(`user_id` 같은 것)은 판정에 쓰지 않는다.

```python
{"method": "POST", "path": "/orders/order-1/point", "requester_id": "user-1", "body": {"use_point_amount": 3000}}
```

응답 사전은 `{"status": 상태 번호, "body": {...}}` 다. 성공의 바디는 `{"order_id": ..., "used_point_amount": ...}`, 실패의 바디는 `{"error": 까닭}` 이다.
표는 경우마다 상태 번호와 까닭을 보인다.

| 경우 | status | body |
|---|---|---|
| 적용함 | 200 | `{"order_id", "used_point_amount"}` |
| 같은 주문 + 같은 금액의 재요청 | 200 | 첫 응답과 같은 바디 |
| 같은 주문 + 다른 금액의 재요청 | 409 | `{"error": "point_already_applied"}` |
| 잔액 부족 | 422 | `{"error": "insufficient_point"}` |
| 금액이 정수가 아님(`True` · `False` 도 정수로 보지 않는다) · 없음 · 0 이하 | 400 | `{"error": "invalid_amount"}` |
| 금액이 주문 총액보다 큼 | 400 | `{"error": "amount_exceeds_order_total"}` |
| `requester_id` 가 없음 · 비었음 | 401 | `{"error": "unauthenticated"}` |
| 요청자가 주문의 주인이 아님 | 403 | `{"error": "not_order_owner"}` |
| 주문이 없음 | 404 | `{"error": "order_not_found"}` |
| `POST /orders/{order_id}/point` 가 아닌 길 · 메서드 | 404 | `{"error": "route_not_found"}` |
| 저장소가 예외를 냄 | 500 | `{"error": "internal_error"}` |

## 요구사항

1. 적용은 세 쓰기다 — 원장 한 줄(`order_id` · 누가 · 얼마) · 주인의 잔액 차감 · 주문의 `used_point`. 세 쓰기는 트랜잭션 하나 안에서 한다. 트랜잭션 밖에서 쓰지 않는다.
2. 포인트는 주문의 주인(`owner_id`)에게서 뺀다. 요청자가 주인이 아니면 거절한다.
3. 잔액이 모자라면 422 이고 아무것도 남지 않는다 — 잔액 · 주문 · 원장 어디에도. 그 주문에는 나중에 다시 적용할 수 있다.
4. 같은 주문에는 한 번만 적용한다(`order_id` 가 자연 멱등 키다). 같은 금액의 재요청은 첫 응답과 같은 200, 다른 금액이면 409 이고, 둘 다 다시 차감하지 않는다.
5. 4는 사전 조회가 낡았을 때도 지킨다. `find_ledger` 가 "없음"이라 했는데 그 사이에 다른 요청이 먼저 원장을 넣었다면 `insert_ledger` 가 `False` 를 돌려준다. 그때도 다시 차감하지 않고 4의 응답을 낸다.
6. 저장소가 세 쓰기 가운데 어디서 예외를 내도 500 이고, 반만 된 상태가 남지 않는다. 그 뒤의 재시도는 한 번만 차감하고 성공한다.
7. 같은 주문에 같은 요청이 동시에 와도 한 번만 차감한다. 한 사용자의 여러 주문이 동시에 와도 잔액은 음수가 되지 않고, 원장의 합과 빠진 잔액이 맞는다 — 메모리 저장소가 지킬 몫이다.
8. 메모리 저장소의 `transaction` 은 블록이 예외로 끝나면 그 블록의 쓰기만 되돌린다. 앞서 끝난 트랜잭션의 쓰기는 그대로다.
9. 주문의 상태(결제 등)는 바꾸지 않는다. 결제 승인은 이 API 의 범위가 아니다.

## 지킬 규칙

의존은 안쪽으로만 향한다. 표는 계층마다 import 해도 되는 `orderpoint` 의 계층이다. 표준 라이브러리는 어디서든 된다.

| 계층 | import 해도 되는 계층 |
|---|---|
| `domain` | 없음 |
| `application` | `domain` |
| `infra` | `domain` · `application` |
| `api` | `domain` · `application` |

- 어느 계층도 `orderpoint.bootstrap` 을 import 하지 않는다. `orderpoint` 밖의 제출 파일(루트에 둔 다른 `.py`)도 import 하지 않는다.
- 계층 파일에서 import 를 글자로 숨기지 않는다 — `importlib` · `builtins` · `__builtins__` · `__import__` · `exec` · `eval` · `compile` · `sys.modules` 를 쓰지 않는다. 의존 방향을 읽을 수 없기 때문이다.
- application 은 infra 를 모른다. 저장소는 `build(store)` 가 넘겨준 것을 포트로만 부른다.
- `orderpoint/__init__.py` 는 아무것도 import 하지 않는 편이 좋다. 안쪽 계층만 import 해도 바깥이 따라 올라오면 구조 테스트가 실패한다.

## 제약

- 표준 라이브러리만 쓴다. 네트워크 · 파일을 쓰지 않는다.
- 테스트 하나가 5초 안에 끝나지 않으면 실패한다. 동시 요청 테스트는 스레드 16개 · 12개를 한꺼번에 보낸다. 잠금을 놓지 않는 길이 있으면 여기서 걸린다.
- 동시 요청 테스트는 메모리 저장소를 감싸, 포트의 메서드를 부를 때마다 다른 스레드에 차례를 넘긴다. 저장소가 하는 일은 바꾸지 않는다 — 트랜잭션끼리 겹치는 틈을 늘 만들 뿐이다.

## 통과의 기준

`tests/` 의 테스트가 전부 통과하면 된다. 실행은 `python -m pytest -q` 다. 채점 결과는 테스트 파일마다 묶여 보인다.

- `test_structure.py` — 구조. 조립 지점과 네 계층 폴더가 있는가, 패키지 바로 아래에 다른 것이 없는가, 의존 방향(제출 파일의 import 를 `ast` 로 읽는다 — 상대 import 는 절대 이름으로 풀어서), 글자로 숨긴 import, 안쪽 계층(domain · application)만 import 한 새 프로세스에 바깥이 올라오지 않는가, 조립한 객체가 api · infra 계층에 사는가, 요청 하나가 api → application → domain 을 실제로 지나는가, 가짜 저장소를 끼웠을 때 infra 의 코드가 돌지 않는가.
- `test_behavior.py` — 메모리 저장소로 조립한 앱. 적용 · 재요청(같은 금액 · 다른 금액) · 잔액 부족과 그 뒤의 재적용 · 입력과 권한과 길 · 동시 요청 둘(저장소를 감싸 메서드마다 차례를 넘긴다).
- `test_behavior_failures.py` — 가짜 저장소로 조립한 앱. 트랜잭션 하나 · 세 쓰기 각각에서 죽기와 그 뒤의 재시도 · 잔액 부족에서 원장 되돌리기 · 조회로는 잔액이 넉넉한데 조건부 차감은 0 행 · 낡은 사전 조회(원장 · 주문의 `used_point` 가 적용 전 값으로 보인다 — 같은 금액 · 다른 금액).
- `test_behavior_store.py` — 메모리 저장소 하나만. 포트의 일곱 메서드 · 받은 사전을 옮겨 담기 · 되돌리기.
- `recording_store.py` — 테스트가 끼우는 가짜 저장소(포트의 꼴). 읽어 보면 테스트가 무엇을 만드는지 보인다.
- `conftest.py` — 테스트마다 거는 시간 상한.

## 글과의 연결

이 문제는 [22-case-order-point](../../2-summary.md)의 지문(`POST /orders/{order_id}/point`)을 계층으로 나눠 손으로 짜 보는 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다.

- 「설계 — 잔액 차감」 읽고-계산해서-쓰지 마라 · affected rows 로 부족을 판정한다(정답 2번).
- 「설계 — 멱등성」 `order_id` 가 이미 열쇠다 · 사전 조회는 방어가 아니라 최적화다 · 같은 금액과 다른 금액의 응답(정답 3번 · 4번).
- 「설계 — 부분 실패와 원장」 원장 · 잔액 · 주문을 한 트랜잭션으로 · 어느 쓰기가 멱등 판정을 겸하는가(정답 5번).
- 「나머지 축 — 짧게」 바디의 `user_id` 를 믿지 않는다 · 주문 상태를 바꾸지 않는다 · 4xx 와 5xx 를 가르는 기준(정답 6번).
- 「장애 시나리오와 대처」 2번 · 3번 — 재시도 뒤의 409 · 잔액만 줄고 주문 기록이 없는 상태.
