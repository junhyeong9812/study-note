# LRU 캐시 — 맵과 줄을 겹쳐 엮기 (Go)

해시맵(어디 있나)과 이중 연결 리스트(언제 썼나)를 겹쳐 찾기 · 넣기 · 버리기가 전부 O(1)인 LRU 캐시를 만든다.\
부품을 따로 만든다 — 줄(이중 연결 리스트)이 한 파일, 그 줄을 쓰는 캐시가 한 파일, 캐시를 쓰는 쪽(적중률 · 중복 제거)이 한 파일이다.\
요점은 세 가지다. `Get`은 읽기가 아니다. 축출은 맵과 줄 양쪽에서 한다. 용량만큼은 담긴다.\
[04-lru-cache-java](../04-lru-cache-java/problem.md)(Java)와 같은 문제를 Go로 옮긴 것이다. 캐시는 키와 값의 타입을 받는 제네릭(`Cache[Key, Value]`)이고, "없음"은 `null`이 아니라 둘째 결과의 `false`로 말한다.

## 만들 것

패키지 `lru`의 세 파일을 채운다. 시작 폴더(`starter/`)에 뼈대가 있고, 공개 꼴의 시그니처는 이미 적혀 있다(몸은 `panic("TODO")`다).

```text
list.go       줄 — ListNode(이미 다 있다), DoublyLinkedList
cache.go      캐시 — Cache (줄은 DoublyLinkedList 를 쓴다)
problems.go   캐시를 쓰는 쪽 — HitRatio, DeduplicateStream (캐시는 Cache 를 쓴다)
```

공개 꼴은 다음과 같다. 소문자로 시작하는 필드 · 메서드 · 함수 · 타입은 마음대로 더해도 된다. 테스트는 공개 꼴과, 요구사항 10이 말하는 `Cache`의 필드 타입을 본다(줄 필드의 값은 고리를 막는 데만 연다 — 아래 "Go에서 조심할 것").

```go
// list.go
type ListNode[Key comparable, Value any] struct { // 시작 폴더에 이미 있다
	Key   Key
	Value Value
	Prev  *ListNode[Key, Value]
	Next  *ListNode[Key, Value]
}

type DoublyLinkedList[Key comparable, Value any] struct {
	Head *ListNode[Key, Value] // 꼬리표 — 키 · 값을 채우지 않는다
	Tail *ListNode[Key, Value] // 꼬리표
}

func NewDoublyLinkedList[Key comparable, Value any]() *DoublyLinkedList[Key, Value]
func (list *DoublyLinkedList[Key, Value]) LinkLast(node *ListNode[Key, Value]) // 맨 뒤(Tail 바로 앞)에 끼운다
func (list *DoublyLinkedList[Key, Value]) Unlink(node *ListNode[Key, Value])   // 줄에서 빼낸다
func (list *DoublyLinkedList[Key, Value]) Oldest() *ListNode[Key, Value]       // Head.Next, 비었으면 nil
func (list *DoublyLinkedList[Key, Value]) All() iter.Seq[*ListNode[Key, Value]] // 노드를 오래된 것부터

// cache.go
type Cache[Key comparable, Value any] struct{ /* 필드는 직접 정한다 — 요구사항 10 */ }

func New[Key comparable, Value any](capacity int) *Cache[Key, Value]
func (cache *Cache[Key, Value]) Capacity() int
func (cache *Cache[Key, Value]) Hits() int
func (cache *Cache[Key, Value]) Misses() int
func (cache *Cache[Key, Value]) Evictions() int
func (cache *Cache[Key, Value]) Len() int                      // 지금 든 항목의 수
func (cache *Cache[Key, Value]) Get(key Key) (Value, bool)     // 값과 true, 없으면 제로 값과 false
func (cache *Cache[Key, Value]) Put(key Key, value Value)
func (cache *Cache[Key, Value]) Contains(key Key) bool
func (cache *Cache[Key, Value]) Remove(key Key) (Value, bool)  // 지운 값과 true, 없으면 제로 값과 false
func (cache *Cache[Key, Value]) KeysInOrder() []Key            // 오래된 것부터 — 새 슬라이스

// problems.go
func HitRatio[Key comparable](capacity int, accesses []Key) float64
func DeduplicateStream[Item comparable](capacity int, stream []Item) []Item
```

`iter`는 표준 라이브러리의 패키지다. `iter.Seq[T]`는 `func(yield func(T) bool)`이고, `for node := range list.All()`로 훑는다.

## 요구사항

줄 — `list.go`

1. `NewDoublyLinkedList`는 꼬리표 노드 `Head` · `Tail`(서로 다른 두 노드)을 양 끝에 둔 빈 줄을 만든다. 빈 줄은 `Head.Next`가 `Tail`, `Tail.Prev`가 `Head`다. 꼬리표는 바뀌지 않는다.
2. `LinkLast(node)`는 줄에 없는 `node`를 맨 뒤(`Tail` 바로 앞)에 끼운다. `Unlink(node)`는 줄에 있는 `node`를 빼내고, 빼낸 노드의 `Prev` · `Next`를 `nil`로 놓는다. 둘 다 O(1)이다.
3. `Oldest()`는 가장 오래된 노드(`Head.Next`)를, 줄이 비었으면 `nil`을 돌려준다. `All()`로 훑으면 노드가 오래된 것부터 나오고 꼬리표는 나오지 않는다. 부르는 쪽이 `break`하면(`yield`가 `false`를 돌려주면) 거기서 멈춘다. 훑는 동안 줄을 바꾸는 일은 없다.

캐시 — `cache.go`

4. `New(capacity)`는 `capacity`가 1보다 작으면 패닉한다. `Capacity()`는 바뀌지 않는다.
5. `Get(key)`는 값과 `true`를, 없으면 제로 값과 `false`를 돌려준다. 찾으면 그 키를 가장 최근으로 옮기고 `Hits`를 하나 올린다. 못 찾으면 `Misses`를 하나 올리고 순서는 그대로다. `0` · `""` · `false` · `nil`도 넣은 값이다 — 넣었으면 `true`다.
6. `Put(key, value)`는 세 경우로 갈린다.
   - 이미 있는 키 — 값을 바꾸고 가장 최근으로 옮긴다. 축출도 통계 변화도 없다.
   - 새 키, 자리 있음 — 가장 최근 자리에 넣는다.
   - 새 키, 꽉 참 — 가장 오래 안 쓴 것을 버리고(`Evictions`를 하나 올린다) 넣는다. 용량만큼은 버리지 않고 담는다.
7. `Contains(key)`는 있는지만 본다. 순서도 통계도 바꾸지 않는다.
8. `Remove(key)`는 지운 값과 `true`를, 없으면 제로 값과 `false`를 돌려준다. 축출이 아니므로 `Evictions`를 세지 않는다. 다른 통계도 바꾸지 않는다.
9. `KeysInOrder()`는 키를 오래된 것부터 최근 것까지 담은 **새** 슬라이스를 돌려준다 — 앞에서부터 곧 버려질 차례다. 돌려준 뒤의 연산(다시 부른 `KeysInOrder` 포함)이 그 슬라이스를 바꾸지 않고, 그 슬라이스를 고쳐도 캐시는 그대로다. `Len()`과 그 길이는 언제나 같다. 비었으면 `nil`이어도 된다.
10. `Get` · `Put` · `Contains` · `Remove` · `Len`과 축출은 O(1)이다(평균) — 시간 테스트가 꽉 찬 큰 캐시에서 갈래마다 잰다. 맵의 값은 값이 아니라 노드이고, 순서는 `DoublyLinkedList`가 든다. 그래서 `Cache`가 직접 선언한 필드 가운데
    - 맵인 것이 정확히 하나이고 그 타입은 `map[Key]*ListNode[Key, Value]`다(키도 값도 이 타입 그대로 — 바탕 타입으로 견주므로 이름 붙인 맵 타입은 괜찮다),
    - `*DoublyLinkedList[Key, Value]`인 것이 정확히 하나다,
    - `container/list`의 타입(`list.List` · `list.Element`)이 든 것은 없다.

    테스트(`structure_test.go`)가 `reflect`로 이 필드들의 타입을 본다. 필드의 이름은 마음대로다. 맵과 줄을 다른 구조체 속에 넣으면 테스트가 보지 못해 실패한다.

캐시를 쓰는 쪽 — `problems.go`

11. `HitRatio(capacity, accesses)`는 접근 순서 `accesses`를 용량 `capacity`의 `Cache`에 흘렸을 때의 적중률(`Hits ÷ 전체 접근 수`, 0.0~1.0)을 돌려준다. `Get`이 못 찾으면 `Put`한다. `accesses`가 비었으면(`nil` 포함) `0`이다.
12. `DeduplicateStream(capacity, stream)`은 최근에 **본** 서로 다른 항목 `capacity`개(용량 `capacity`의 `Cache`) 안에 이미 있는 것을 버리고, 살아남은 것만 차례대로 새 슬라이스로 돌려준다(버린 것이 없어도 받은 `stream`을 그대로 돌려주지 않는다). 받은 `stream`은 바꾸지 않는다. 다시 본 것은 버려지더라도 최근으로 갱신된다. 창은 스트림의 마지막 `capacity`칸이 아니다 — 용량 2에 `1, 2, 2, 2, 1`이면 마지막 1을 볼 때 마지막 두 칸은 `2, 2`지만, 서로 다른 최근 항목 둘은 `1, 2`라서 1을 버린다(`[1 2]`). `stream`이 비었으면 빈 슬라이스다(`nil`이어도 된다).

11 · 12의 "`Cache`를 쓴다"와, 순서를 실제로 드는 것이 10의 그 줄인지는 테스트가 가르지 않는다. 지키는지는 스스로 본다.

## 제약

- 키는 `==`로 가른다 — 내용이 같은 구조체도 같은 키다. `NaN`처럼 자기 자신과 같지 않은 키와, 맵의 키로 쓸 수 없는 값을 담은 인터페이스는 오지 않는다.
- 여러 고루틴이 한 캐시를 함께 쓰지 않는다 — 잠금은 필요 없다.
- 용량은 1부터 5만까지(1보다 작은 값은 `New`에만 온다), 테스트 하나의 연산은 70만 번까지다.
- 시간: 용량 5만의 캐시에서 단계마다 따로 2초의 상한을 두고 잰다. 단계는 빈 캐시 채우기(`Put` 5만 번) · `Get`하고 못 찾으면 `Put` 20만 번 · 있는 키를 다시 `Put` 20만 번 · 있는 키의 `Contains` · `Remove` · `Put` 10만 바퀴 · 없는 키의 `Contains` · `Remove` 10만 바퀴 · `Len` 10만 번 · 접근 20만 번의 `HitRatio` 한 번이다. O(1) 풀이는 여러 단계를 합친 테스트 하나가 0.2초 안쪽이고, CPU를 4분의 1로 줄여도 가장 느린 테스트가 0.72초였다(개발 PC에서 세 번 · 다른 일이 함께 돌던 때). 한 갈래라도 줄이나 슬라이스를 훑으면(줄을 세어 크기 알기 · 맵에 없을 때 줄을 한 번 더 훑기 포함) 그 갈래를 부르는 단계가 상한에 걸려 멈춘다.
- 표준 라이브러리의 `container/list`로 줄을 대신하지 않는다. 겉의 동작은 같아지지만 맵과 줄을 직접 엮는 것이 이 문제다 — 요구사항 10의 테스트가 가른다.
- Go 1.27의 표준 라이브러리만 쓴다. 실행 때 네트워크가 없다.

## Go에서 조심할 것

- 실행은 러너가 한다 — 제출한 파일 위에 `tests/`를 덮은 한 폴더에서 빌드와 vet을 먼저 하고, 지나면 `go test`를 돌린다. 컴파일 오류가 하나라도 있으면 테스트를 돌리지 않고 "빌드 실패"로 끝나며, 결과에 컴파일러의 글이 나온다. 공개 꼴의 시그니처를 바꿔도 테스트가 컴파일되지 않아 같은 일이 생긴다.
- **쓰지 않는 import와 지역 변수도 컴파일 오류다**(`"fmt" imported and not used` · `declared and not used: node`). 확인하려고 넣은 `fmt.Println`을 지웠으면 `import "fmt"`도 지운다.
- 파일은 폴더 없이 맨 위에 두고 첫 줄은 `package lru`다. `go.mod`는 문제의 것(`tests/go.mod`)이 놓이므로 만들지 않는다.
- 파일을 더할 때 이름이 `_test.go`로 끝나지 않게 한다. `go.work`와 폴더 `vendor`도 두지 않는다. 러너가 그런 제출을 받지 않는다.
- 끊긴 줄을 따라가면 `nil` 포인터를 읽어 패닉한다. 테스트는 패닉을 받아 그 테스트의 실패로 바꾸고 패닉이 난 줄을 적는다(`패닉: … nil pointer dereference (list.go:52)`). 그 줄부터 본다.
- 줄에 고리가 생기면 `KeysInOrder`가 끝없이 슬라이스를 늘리다 메모리 상한에 걸리고, 실행 전체가 멈춰 테스트마다의 결과가 남지 않는다. 그래서 `cache_test.go`는 `KeysInOrder`를 부르기 전에 `Cache`의 `*DoublyLinkedList` 필드를 열어 줄을 10만 칸까지만 훑고, 그 안에 끝나지 않으면(고리이거나 끝없이 긴 줄이면) 그 테스트만 실패시킨다. 필드의 값은 이 상한에만 쓴다 — 줄의 길이는 판정하지 않는다.
  - 그 실패가 나오면 `Get` · `Put`이 노드를 옮기기 **전에** 떼는지부터 본다 — 떼지 않고 `LinkLast`하면 맨 뒤 노드가 자기 자신을 가리킨다. 그다음이 `LinkLast` · `Unlink`의 링크 네 줄이다.
  - 이 확인이 닿지 않는 고리도 있다. `Put`이나 `Get` 자체가 끝없이 도는 풀이는 여전히 실행 전체를 시간 초과나 메모리 초과로 끝내고, 어느 테스트가 걸렸는지 남지 않는다.
- `int / int`는 정수 나눗셈이다. `float64(hits / total)`은 적중률이 100%가 아닌 한 `0`이다. 나누기 **전에** `float64`로 바꾼다.
- 제네릭 타입의 "없음"은 `nil`로 쓸 수 없다. `var none Value`로 제로 값을 만들어 돌려준다.

## 통과의 기준

빌드를 지나고 `tests/`의 테스트가 전부 통과하면 된다. 테스트는 표준 `testing`이고 진입 명령은 러너의 것이다. 시간 상한은 빌드를 포함해 30초다.

- `list_test.go` — 빈 줄 · 하나 · 가운데 · 처음 · 끝에서 빼기, 떼어낸 노드의 손 놓기, `break`에서 멈추기. 줄을 앞뒤로 훑어 서로의 역순인지 본다.
- `cache_test.go` — 용량과 축출 · `Get`의 순서 갱신 · 제로 값 · `Contains` · `Put`의 세 경우 · `Remove` · 키의 규칙 · 새 슬라이스, 그리고 같은 연산을 느린 모형에도 흘려 연산마다 결과를 견주는 테스트(씨앗 고정).
- `structure_test.go` — 요구사항 10의 필드 타입.
- `problems_test.go` — 글의 손 추적 예 · 정수 나눗셈 · 순차 스캔 0% · 창의 크기 · 창이 서로 다른 항목인가(스트림의 마지막 칸이 아닌가).
- `speed_test.go` — 큰 캐시에서의 시간. 단계마다 연산 1,000번마다 시간을 재어 상한을 넘는 자리에서 멈춘다.

## 글과의 연결

이 문제는 [10-lru-cache](../../2-summary.md)의 `LRUCache`(TODO)와 문제 1 · 3(`hitRatio` · `deduplicateStream`)을 옮긴 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다 — 글의 코드는 Java다. 글의 `LRUCache`는 줄을 캐시 안에 두지만, 여기서는 줄을 `DoublyLinkedList`로 떼어 따로 시험한다.

- 「구조」 맵의 값이 노드인 까닭, 꼬리표 두 개가 없애 주는 분기(정답 6 · 7번).
- 「동작 — 조회」 `Get`은 읽기가 아니다 — 꺼내면서 맨 뒤로 옮긴다. `LinkLast`는 `Tail.Prev`를 먼저 읽는다(정답 9번).
- 「동작 — 추가와 축출」 `Put`의 세 갈래, 맵과 줄 양쪽에서 지우기, 넣기 전에 버리기(정답 8 · 11번).
- 「문제 1 · 3」 `Hits`를 캐시에 맡기기와 정수 나눗셈, `Contains`가 아니라 `Get`(정답 1 · 3번).
- 「장애 시나리오와 대처」 1 · 2번 — 순차 스캔에서 0%, 용량 하나 차이의 절벽(정답 10번).
