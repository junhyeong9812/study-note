# 아웃박스로 발행을 보장하기 — 보낼 것을 업무 변경과 함께 기록하기

주문이 `PENDING → APPROVED → SHIPPED`로 바뀔 때마다 그 사실을 메시지로 내보내는 작은 서비스를 계층으로 나눠 만든다.\
글의 outbox 쪽을 손으로 해 보는 문제다. 업무 상태의 저장과 "보낼 것"의 기록(아웃박스)을 한 작업 단위로 쓰고, 발행기(릴레이)는 따로 돌며 아웃박스에서 꺼내 내보낸다.\
요점은 세 가지다. 주문만 남고 메시지가 빠지는 길이 없다. 내보내다 실패한 것은 남아 다음 차례에 다시 나간다(적어도 한 번). 그래서 받는 쪽은 같은 메시지를 다시 받아도 한 번만 처리한다.

진짜 DB · 브로커는 쓰지 않는다. 저장소와 브로커는 포트(application 이 바깥에 바라는 꼴)이고, 테스트는 실패를 주입할 수 있는 가짜를 끼운다. 트랜잭션은 메모리의 작업 단위(unit of work)로 흉내 낸다 — commit 해야 남고, commit 전에 실패하면 아무것도 남지 않는다.

## 만들 것

패키지 `orders`를 세 계층과 조립 지점으로 나눈다. 시작 폴더(`starter/`)에는 `orders/__init__.py`와 `orders/bootstrap.py`(조립 지점의 뼈대)만 있다. 계층 폴더와 그 안의 파일은 직접 만든다 — 파일을 몇 개로 나누고 무엇이라 부를지는 자유다.

```text
orders/
  __init__.py
  bootstrap.py     조립 지점 — build() 와 new_memory_store()
  domain/          주문의 규칙(전이 · 금액 · 메시지의 내용 · 포인트 셈)
  application/     쓰임새(주문 바꾸기 · 발행기 · 받는 쪽)와 포트
  infra/           포트의 메모리 구현(기본 저장소 등)
```

조립 지점의 약속은 다음과 같다. 테스트는 이 두 함수와 아래 두 포트의 꼴만 쓴다.

```python
# orders/bootstrap.py
def build(*, broker, store=None):   # 테스트는 늘 키워드로 부른다
    ...                             # 아래 표의 메서드를 가진 앱 객체를 돌려준다

def new_memory_store():
    ...                             # orders/infra 의 메모리 저장소를 새로 하나 만들어 돌려준다
```

- `broker` — 브로커 포트. 테스트가 늘 가짜를 넘긴다.
- `store` — 저장소 포트. `None`이면 `new_memory_store()`를 불러 **build 마다 새로** 만든 저장소를 쓴다(모듈 전역에 두지 않는다).
- `new_memory_store()` — 아래 저장소 포트를 지키는 메모리 저장소. 클래스는 `orders/infra`에 두고, 여기서는 만들어 돌려주기만 한다. 테스트는 이것을 따로 불러 저장소의 약속(작업 단위 · 복사)을 본다.

앱 객체의 메서드는 다음 표와 같다.

| 메서드 | 하는 일 | 돌려주는 것 · 실패 |
|---|---|---|
| `place_order(customer_id, amount)` | `PENDING` 주문을 만들고 그 메시지를 아웃박스에 쓴다 | 주문 id(`str`, 주문마다 다름) · 금액이 양의 정수가 아니면 `ValueError` |
| `approve(order_id)` | `PENDING → APPROVED` + 그 메시지 | 없음 · 다른 상태면 `ValueError` · 없는 주문이면 `LookupError` |
| `ship(order_id)` | `APPROVED → SHIPPED` + 그 메시지 | 없음 · 다른 상태면 `ValueError` · 없는 주문이면 `LookupError` |
| `status_of(order_id)` | commit 된 지금 상태 | `"PENDING"` · `"APPROVED"` · `"SHIPPED"` · 없는 주문이면 `LookupError` |
| `relay_once()` | 발행기를 한 차례 돌린다 | 이번 차례에 내보내고 표시한 메시지 수(`int`) |
| `consume(message)` | 받는 쪽이 메시지 하나를 처리한다 | 정하지 않음 |
| `points_of(customer_id)` | 받는 쪽이 쌓은 그 고객의 포인트 | `int` · 처음 보는 고객이면 `0` |

`ValueError` · `LookupError`는 그 하위 클래스여도 된다(직접 만든 예외를 그 아래에 두면 된다).

### 포트 — 저장소(`store`)

저장소는 주문과 아웃박스를 함께 담는다. 쓰기는 작업 단위로만 하고, 읽기와 표시는 저장소에 바로 한다.

```python
unit_of_work = store.begin()               # 작업 단위 하나를 연다
unit_of_work.save_order(order_id, order)   # 주문 저장(order 는 아무 객체 — 저장소가 복사해 둔다)
unit_of_work.add_outbox(message)           # 아웃박스에 메시지 하나
unit_of_work.commit()                      # 쌓은 것을 한꺼번에 남긴다
unit_of_work.rollback()                    # 버린다(commit 하지 않은 작업 단위는 남지 않는다)

store.load_order(order_id)        # commit 된 주문(복사본), 없으면 None
store.pending_outbox()            # commit 됐고 아직 표시하지 않은 메시지의 list — 들어간 차례(오래된 것부터)
store.mark_published(message_id)  # 내보냈다고 표시한다
```

- 작업 단위의 어느 호출이든(`save_order` · `add_outbox` · `commit`) 예외를 던질 수 있다. 그러면 그 작업 단위의 것은 아무것도 남지 않는다. commit 이나 rollback 을 한 작업 단위는 다시 쓰지 않는다 — 다음 쓰기는 `begin()`으로 새로 연다.
- 그래서 `orders/infra`의 메모리 저장소는 끝난(commit 이나 rollback 을 한) 작업 단위에 `save_order` · `add_outbox` · `commit`을 부르면 `RuntimeError`(그 하위 클래스여도 된다)를 던지고 아무것도 남기지 않는다. 끝난 작업 단위의 `rollback`은 아무 일도 하지 않아도 된다.
- 저장소는 저장할 때와 읽을 때 값을 복사한다. 불러온 주문 객체를 고쳐도 저장된 것은 바뀌지 않는다.

### 포트 — 브로커(`broker`)

```python
broker.publish(message)   # 내보낸다. 예외를 던질 수 있다(브로커가 내려감) — 그러면 그 메시지는 나가지 않았다
```

### 메시지의 꼴

아웃박스에 쓰고 브로커로 내보내는 메시지는 JSON 으로 옮길 수 있는 `dict`이고, 다음 칸을 가진다. 칸을 더 둘 수 있다.

| 칸 | 값 |
|---|---|
| `message_id` | `str` — 메시지마다 다르다 |
| `order_id` | `str` — 그 주문의 id |
| `status` | `str` — 이 전이로 된 상태(`"PENDING"` · `"APPROVED"` · `"SHIPPED"`) |
| `customer_id` | `str` — 주문한 고객 |
| `amount` | `int` — 주문 금액 |

## 요구사항

주문 바꾸기

1. `place_order` · `approve` · `ship`은 주문 저장과 그 전이의 메시지 하나를 **같은 작업 단위**에 쓰고 commit 한다. 상태가 한 번 바뀔 때 commit 은 한 번이다.
2. 그 작업 단위의 어디서 실패하든 그 예외는 그대로 호출한 쪽으로 올라가고, 주문도 메시지도 남지 않는다. 상태는 전과 같고, 다시 부르면 전이가 된다.
3. 거절(금액 · 전이 · 없는 주문)은 아무것도 쓰지 않는다.
4. 상태를 바꾸는 쪽은 브로커에 직접 보내지 않는다. 내보내기는 발행기의 일이다.

발행기 — `relay_once()`

5. 아직 표시하지 않은 메시지를 `pending_outbox()`의 차례대로 하나씩 내보낸다. 아웃박스의 메시지를 그대로(같은 칸 · 같은 값) 내보낸다.
6. 내보낼 때마다 그 메시지를 바로 표시한다. 내보내기 전에 표시하지 않는다.
7. 내보내기나 표시가 실패하면 그 차례는 그 자리에서 멈추고 그 예외를 그대로 올린다(삼키지 않는다). 실패한 메시지를 건너뛰고 뒤의 것을 먼저 내보내지 않는다. 표시하지 못한 메시지는 다음 차례에 다시 나간다 — 내보낸 뒤 표시 전에 실패한 것도 다시 나간다(중복이지 유실이 아니다).

받는 쪽 — `consume(message)` · `points_of(customer_id)`

8. `APPROVED` 메시지마다 그 고객에게 주문 금액의 1%(내림)를 포인트로 쌓는다. `PENDING` · `SHIPPED`는 쌓지 않는다.
9. 같은 `message_id`를 다시 받으면 처리하지 않는다. 중복을 가리는 열쇠는 사건의 id(`message_id`)다 — 내용(주문 · 상태)이 같아도 `message_id`가 다르면 다른 사건이라 처리한다. 받는 쪽의 기록도 build 마다 따로다.

## 지킬 규칙 — 구조

구조 테스트가 제출한 파일의 `import` 문을 표준 라이브러리 `ast`로 읽어 판정한다. 상대 import(`from ..domain import x`)는 절대 이름으로 풀어 세고, `from orders import infra`는 `orders.infra`를 import 한 것으로 센다.

- **의존은 안쪽으로만** — `domain`은 다른 계층을 import 하지 않는다. `application`은 `domain`만, `infra`는 `domain` · `application`만 import 한다. 어느 계층도 `orders.bootstrap`을 import 하지 않는다. 그래서 포트(저장소 · 브로커의 꼴)는 `application`(또는 `domain`)에 두고 `infra`가 구현한다.
- `application`은 `domain`을 쓴다(적어도 하나 import 한다).
- `orders/` 바로 아래에는 `__init__.py` · `bootstrap.py` · 세 계층 폴더만 둔다. 코드는 계층 안에 둔다.
- **조립 지점은 조립만** — `bootstrap.py`에는 import 문과 `build` · `new_memory_store` 두 함수만 둔다. 클래스 · 다른 함수 · 함수 안의 함수 · lambda 는 두지 않고, `if TYPE_CHECKING:` 같은 블록 안의 import 도 두지 않는다(타입 힌트가 필요하면 계층 쪽에 둔다). `build`는 `application`과 `infra`를 import 해 만들어 잇는다. 앱 객체가 필요하면 그 클래스는 계층에 둔다.
- **제출물에는 `orders` 하나** — 제출물의 최상위에는 `orders` 말고 다른 파일 · 폴더를 두지 않고, 계층 파일과 `bootstrap.py`는 `orders` 밖의 제출 모듈(제출물 루트의 `.py` · 폴더, 테스트 보조 모듈 포함)을 import 하지 않는다. 표준 라이브러리는 import 해도 된다.
- **이름을 글자로 숨겨 import 하지 않는다** — 계층 파일과 `bootstrap.py`에서 `importlib` · `builtins` 모듈, `__import__` · `exec` · `eval` · `compile`, `sys.modules`를 쓰지 않는다(의존 방향을 판정할 수 없게 된다).
- 실행해서도 본다 — 새 프로세스에서 `domain`의 모듈만 import 하면 다른 계층이 따라 올라오지 않고, `application`의 모듈만 import 하면 `infra` · `bootstrap`이 따라 올라오지 않는다. 패키지의 `__init__.py`가 바깥 계층을 import 해도 여기서 걸린다.
- `__init__.py`는 두어도 되고 안 두어도 된다.

## 제약

- 표준 라이브러리만 쓴다. 네트워크 · 파일 · 시계 · 잠(`time.sleep`)을 쓰지 않는다 — 발행기는 "한 번 돌기" 함수이고, 몇 번 돌릴지는 테스트가 정한다.
- 제출물의 최상위 이름으로 `orders` 말고 다른 것을 두지 않는다(구조 테스트가 본다). 특히 테스트 파일 · 보조 모듈의 이름(`test_*` · `fake_ports` · `conftest`)과 겹치면 러너가 거절한다.
- 테스트 하나가 5초 안에 끝나지 않으면 실패한다. 발행기가 같은 차례 안에서 같은 메시지를 끝없이 다시 꺼내는 경우다.

## 통과의 기준

`tests/`의 테스트가 전부 통과하면 된다. 실행은 `python -m pytest -q`이다.

- `test_structure.py` — 계층마다 코드가 있는가 · 제출물의 최상위와 `orders/` 바로 아래의 것 · 계층 사이의 의존 방향(`orders` 밖의 제출 모듈 포함) · `application`이 `domain`을 쓰는가 · 숨긴 import · 조립 지점의 꼴 · `new_memory_store()`가 돌려준 저장소가 `orders/infra`에 사는가 · 새 프로세스에서 안쪽 계층만 import 했을 때.
- `test_behavior.py` — 전이와 거절, 그리고 작업 단위. 상태가 바뀔 때마다 주문과 그 메시지가 같은 commit 에 드는지, `save_order` · `add_outbox` · `commit` 가운데 하나를 실패시켰을 때 둘 다 남지 않는지 본다. 기본 저장소(`store` 없이 build)로도 주문 하나를 끝까지 바꾸고 내보내 보고, 그때 `new_memory_store()`가 불리는지 본다.
- `test_behavior_store.py` — `new_memory_store()`의 저장소 자체. commit 해야 남는가 · commit 전에 버리면(rollback) 아무것도 남지 않는가 · 저장할 때와 읽을 때 값을 복사하는가 · 끝난 작업 단위를 다시 쓰면 `RuntimeError`인가 · 표시한 메시지는 `pending_outbox()`에서 빠지는가.
- `test_behavior_relay.py` — 차례대로 내보내기 · 표시한 것은 다시 나가지 않음 · 브로커가 한 번 내려갔을 때 · 세 번째 발행에서 죽었을 때 다시 나가는 것 · 내보낸 뒤 표시 전에 죽었을 때의 중복.
- `test_behavior_consumer.py` — 승인 사건의 포인트 · 같은 메시지를 두 번 받았을 때 · 내용은 같고 `message_id`만 다른 두 메시지 · 발행기의 중복이 받는 쪽까지 왔을 때 · build 마다 받는 쪽의 기록이 따로인가.
- `fake_ports.py` — 테스트가 끼우는 가짜 저장소 · 가짜 브로커(실패를 한 번씩 주입한다). 포트의 꼴이 헷갈리면 이 파일을 읽는다.
- `conftest.py` — 테스트마다 거는 시간 상한.

구조 테스트는 "어디에 두었나"와 "무엇을 import 했나"만 본다. 일을 올바른 계층에 나눴는지(예: 전이의 규칙이 정말 `domain`에 있는지)는 테스트가 가르지 않는다. 모범 답안과 나란히 놓고 스스로 본다.

## 막히면 볼 글

이 문제는 [29-outbox-vs-dispatch-log](../../2-summary.md)의 outbox 쪽을 계층으로 나눠 만든 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다.

- 「동작·원리 — 1. 어느 실패를 닫나」 ② 커밋 후 발행 전에 죽어도 outbox 행이 남아 릴레이가 보낸다. ③ 발행 후 표시 전에 죽으면 다시 나가 중복이 된다(정답 1 · 2번). 요구사항 1 · 2 · 7이 이것이다.
- 「역할 혼동의 두 방향」 · 「장애 시나리오와 대처」 2번 — 표시를 배치 끝에 몰면 같은 앞부분만 계속 다시 나간다(재발행 폭주, 정답 7번). 요구사항 6이 이것이다.
- 「장애 시나리오와 대처」 3번 · 「핵심 문장」 — 두 방식 모두 중복을 남기므로 소비자 멱등이 필요하다(정답 8번). 요구사항 9가 이것이다.
- 선행 글 [16-outbox-and-dual-write](../../../16-outbox-and-dual-write/2-summary.md) — 이중 쓰기, outbox, 릴레이 크래시 실험.
