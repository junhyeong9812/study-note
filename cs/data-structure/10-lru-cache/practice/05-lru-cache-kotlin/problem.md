# LRU 캐시 — 맵과 줄을 겹쳐 엮기 (Kotlin)

해시맵(어디 있나)과 이중 연결 리스트(언제 썼나)를 겹쳐 찾기 · 넣기 · 버리기가 전부 O(1)인 LRU 캐시를 만든다.\
부품을 따로 만든다 — 줄(이중 연결 리스트)이 한 파일, 그 줄을 쓰는 캐시가 한 파일, 캐시를 쓰는 쪽(적중률 · 중복 제거)이 한 파일이다.\
요점은 세 가지다. `get`은 읽기가 아니다. 축출은 맵과 줄 양쪽에서 한다. 용량만큼은 담긴다.\
[01-lru-cache](../01-lru-cache/problem.md)(Python)와 같은 문제를 Kotlin으로 옮긴 것이다. 캐시는 키와 값의 타입을 받는 제네릭(`LruCache<Key, Value>`)이고, "없음"은 널 가능 타입의 `null`이다.

## 만들 것

패키지 `lru` 의 세 파일을 채운다. 시작 폴더(`starter/`)에 뼈대가 있고, 공개 꼴의 시그니처는 이미 적혀 있다(몸은 `TODO(…)`).

```text
lru/
  LinkedList.kt   줄 — ListNode, DoublyLinkedList
  LruCache.kt     캐시 — LruCache (줄은 LinkedList.kt 의 것을 쓴다)
  Problems.kt     캐시를 쓰는 쪽 — hitRatio, deduplicateStream (캐시는 LruCache.kt 의 것을 쓴다)
```

공개 꼴은 다음과 같다. `private` 필드 · 함수 · 클래스는 마음대로 더해도 된다. 테스트는 아래 꼴만 본다 — 이름 · 타입 · 널 가능 여부 · 공개 범위(`internal` 포함)를 바꾸면 테스트가 컴파일되지 않는다.

```kotlin
// lru/LinkedList.kt
package lru

class ListNode<Key, Value>(var key: Key? = null, var value: Value? = null) {  // 시작 폴더에 이미 있다
    var prev: ListNode<Key, Value>?          // 꼬리표에는 키 · 값이 없어서 key · value 가 널 가능이다
    var next: ListNode<Key, Value>?
}

class DoublyLinkedList<Key, Value> : Iterable<ListNode<Key, Value>> {
    val head: ListNode<Key, Value>           // 꼬리표(센티널) — 키 · 값이 없다
    val tail: ListNode<Key, Value>           // 꼬리표(센티널)
    fun linkLast(node: ListNode<Key, Value>) // 맨 뒤(tail 바로 앞)에 끼운다
    fun unlink(node: ListNode<Key, Value>)   // 줄에서 빼낸다
    fun oldest(): ListNode<Key, Value>?      // head.next, 비었으면 null
    override fun iterator(): Iterator<ListNode<Key, Value>>  // 노드를 오래된 것부터
}

// lru/LruCache.kt
package lru

class LruCache<Key : Any, Value : Any>(capacity: Int) {
    val capacity: Int                        // 읽기만 — 아래 넷도 마찬가지(바깥에서 바꿀 수 없다)
    val hits: Long
    val misses: Long
    val evictions: Long
    val size: Int                            // 지금 든 항목의 수
    internal val order: DoublyLinkedList<Key, Value>  // 순서를 드는 줄 — 테스트가 들여다본다
    fun get(key: Key): Value?                // 값, 없으면 null
    fun put(key: Key, value: Value)
    operator fun contains(key: Key): Boolean // key in cache 로도 쓴다
    fun remove(key: Key): Value?             // 지운 값, 없으면 null
    fun keysInOrder(): List<Key>             // 오래된 것부터
}

// lru/Problems.kt
package lru

fun <Key : Any> hitRatio(capacity: Int, accesses: List<Key>): Double
fun <Item : Any> deduplicateStream(capacity: Int, stream: List<Item>): List<Item>
```

`hits` · `misses` · `evictions`는 바깥에서 읽기만 한다 — `var hits: Long = 0` 에 `private set` 을 붙이거나, `private` 필드를 두고 `val hits: Long get() = …` 로 내보인다. `val`로 적은 것은 바깥에서 `var`처럼 쓸 수 없으면 된다.

## 요구사항

줄 — `lru/LinkedList.kt`

1. `DoublyLinkedList`는 꼬리표 노드 `head` · `tail`을 양 끝에 둔다. 빈 줄은 `head.next`가 `tail`, `tail.prev`가 `head`다. 꼬리표는 바뀌지 않는다.
2. `linkLast(node)`는 줄에 없는 `node`를 맨 뒤(`tail` 바로 앞)에 끼운다. `unlink(node)`는 줄에 있는 `node`를 빼내고, 빼낸 노드의 `prev` · `next`를 `null`로 놓는다. 둘 다 O(1)이다.
3. `oldest()`는 가장 오래된 노드(`head.next`)를, 줄이 비었으면 `null`을 돌려준다. 줄을 훑으면(`for (node in 줄)` · `줄.toList()`) 노드가 오래된 것부터 나오고 꼬리표는 나오지 않는다.

캐시 — `lru/LruCache.kt`

4. `LruCache<Key, Value>(capacity)`는 `capacity`가 1보다 작으면(`0` · `-1`) `IllegalArgumentException`을 던진다(`require`). `capacity`는 바뀌지 않는다.
5. `get(key)`는 값을, 없으면 `null`을 돌려준다. 찾으면 그 키를 가장 최근으로 옮기고 `hits`를 하나 올린다. 못 찾으면 `misses`를 하나 올리고 순서는 그대로다.
6. `put(key, value)`는 세 경우로 갈린다.
   - 이미 있는 키 — 값을 바꾸고 가장 최근으로 옮긴다. 축출도 통계 변화도 없다.
   - 새 키, 자리 있음 — 가장 최근 자리에 넣는다.
   - 새 키, 꽉 참 — 가장 오래 안 쓴 것을 버리고(`evictions`를 하나 올린다) 넣는다. 용량만큼은 버리지 않고 담는다.
7. 키와 값의 타입은 널이 될 수 없다(`Key : Any` · `Value : Any`). `get` · `remove`의 `null`이 "없음"이므로, 값이 `null`일 수 있으면 "값이 null인 키"와 "없는 키"를 가를 수 없다 — 이 검사를 실행 중이 아니라 타입이 컴파일 때 한다. 그래서 `put(key, null)`은 컴파일되지 않고, 실행 중의 검사는 두지 않는다(테스트도 보지 않는다). `0` · `""` · `false`는 값이다.
8. `contains(key)`(`key in cache`)는 있는지만 본다. 순서도 통계도 바꾸지 않는다.
9. `remove(key)`는 지운 값을, 없으면 `null`을 돌려준다. 축출이 아니므로 `evictions`를 세지 않는다. `put` · `contains` · `remove`는 `hits` · `misses`를 바꾸지 않는다.
10. `keysInOrder()`는 키를 오래된 것부터 최근 것까지 돌려준다 — 앞에서부터 곧 버려질 차례다. `size`와 그 길이는 언제나 같다.
11. 맵의 값은 값이 아니라 노드이고, 순서는 `DoublyLinkedList`가 든다 — 그 줄이 `order`다. `order`는 캐시를 만들 때 하나 생기는 줄이고, 읽을 때마다 그 같은 객체다(시작 코드에 `internal val order = DoublyLinkedList<Key, Value>()`로 이미 있다 — 읽을 때마다 새 줄을 만들어 돌려주는 계산형 getter는 안 된다). `get` · `put` · 축출 · `remove`가 바로 이 줄을 고친다. 테스트는 `order`를 한 번 받아 쥐고, 연산 뒤에 그 줄을 앞으로 · 뒤로(역순) 훑은 키가 `keysInOrder()`와 같은지 본다. `order`는 `internal`이다 — 같은 모듈(한 번에 함께 컴파일되는 소스 — 여기서는 풀이와 테스트)에서만 보이고, 테스트는 읽기만 한다.
12. `get` · `put` · `contains` · `remove`와 축출은 O(1)이다(평균) — 넷 모두 시간 테스트가 꽉 찬 큰 캐시에서 잰다. `put`은 새 키와 있는 키 둘 다, `contains` · `remove`는 있는 키와 없는 키 둘 다 잰다. `size`도 O(1)이다(`put`이 쓰면 채우기가 느려진다).

캐시를 쓰는 쪽 — `lru/Problems.kt`

13. `hitRatio(capacity, accesses)`는 접근 순서 `accesses`를 용량 `capacity`의 `LruCache`에 흘렸을 때의 적중률(`hits ÷ 전체 접근 수`, 0.0~1.0)을 돌려준다. `get`이 `null`이면 `put`한다. `accesses`가 비었으면 `0.0`이다.
14. `deduplicateStream(capacity, stream)`은 최근에 **본** 서로 다른 항목 `capacity`개(스트림의 마지막 `capacity`칸이 아니다 — 같은 항목이 거듭 와도 창의 한 자리다) 안에 이미 있는 것을 버리고, 살아남은 것만 차례대로 돌려준다. 다시 본 것은 최근으로 갱신된다. `stream`이 비었으면 빈 리스트다. 예: 용량 2에 `[1, 2, 2, 2, 1]`이면 마지막 1을 볼 때 창이 {1, 2}라 버려져 `[1, 2]`다(마지막 2칸 `[2, 2]`로 보면 `[1, 2, 1]`이 되는데, 그것은 틀린 답이다).

13 · 14의 "`LruCache`를 쓴다"는 테스트가 가르지 않는다. 지키는지는 스스로 본다.

## 제약

- 키는 `HashMap`의 규칙(`equals` · `hashCode`)으로 가른다 — `1`과 `"1"`은 다른 키이고, 값이 같은 `data class`(`Pair` 등)는 다른 객체여도 같은 키다.
- 용량은 1부터 10만까지, 테스트 하나의 연산 수는 60만까지다.
- 시간: 용량 10만의 캐시에서 세 가지를 잰다. (가) 빈 캐시를 `put` 10만 번으로 채우고, `get` · `put`(없으면 넣기 — 절반쯤 축출) 20만 번, 있는 키에 다시 `put` 5만 번 — 채우기까지 합쳐 4초 안. (나) 빈 캐시를 `put` 10만 번으로 채우고, 있는 키의 `contains` · `remove` · 다시 `put` 5만 바퀴, 없는 키의 `contains` · `remove` 5만 바퀴 — 채우기까지 합쳐 4초 안. (다) 접근 20만 번의 `hitRatio` 한 번 — 4초 안. O(1) 풀이는 러너(CPU 하나 · JIT 는 C1 만)에서 테스트마다 0.5초 안쪽이고, CPU를 4분의 1로 줄여도 가장 느린 값이 (가) 1.8초 · (나) 1.5초 · 적중률 0.6초였다(실측 두 번). 연산마다 줄이나 리스트를 훑으면(`indexOf` · `first { }` · `any { }` · `count()` · `removeAt` 포함) 넘는다.
- `java.util.LinkedHashMap`의 접근 순서(`LinkedHashMap(16, 0.75f, true)` + `removeEldestEntry`)는 이 캐시를 표준 라이브러리로 만든 것이다. 그것으로 순서를 대신하면 줄(`order`)이 순서를 들지 않는다 — 줄을 비워 두든, `order`를 읽을 때마다 맵을 훑어 새 줄을 만들어 돌려주든, 요구사항 11의 테스트(같은 줄인지 · 받아 둔 줄이 연산을 따라 바뀌는지)에서 걸린다. 맵은 "키 → 노드"를 찾는 데에만 쓴다(`HashMap` · `mutableMapOf()` — `mutableMapOf()`가 돌려주는 `LinkedHashMap`도 삽입 차례만 기억할 뿐이라 괜찮다).
- 쓸 수 있는 것은 JDK의 표준 라이브러리와 kotlin-stdlib뿐이다(코루틴 등 다른 라이브러리는 없다). 실행 때 네트워크가 없다.

## Kotlin에서 조심할 것

- 러너가 실행 폴더의 `*.kt`를 한꺼번에 `kotlinc`로 컴파일한 뒤 테스트를 돌린다. 컴파일 오류가 하나라도 있으면 테스트를 돌리지 않고 "빌드 실패"로 끝나며, 결과에 컴파일러의 글(`error: …`)이 나온다. 공개 꼴의 이름이나 타입을 바꾸면 테스트 쪽에서 컴파일 오류가 난다.
- 컴파일이 느리다. 시간 상한 45초 안에 컴파일까지 든다 — 이 문제의 모범 답안은 개발 PC에서 컴파일과 테스트를 합쳐 약 23~24초이고 그 가운데 테스트는 2초 남짓이다. 시간 테스트는 상한(4초)을 넘는 자리에서 곧바로 멈추므로, 연산마다 훑는 느린 풀이도 실패로 끝나며 전체가 26~32초였다(같은 PC · 다른 작업이 거의 없을 때).
- 줄에 고리가 생기면(줄에 이미 있는 노드를 `unlink` 없이 다시 `linkLast` 하는 등 — 예: `get`에서 `unlink`를 빠뜨리기) 줄을 훑는 `keysInOrder` 가 끝나지 않고 리스트를 끝없이 키운다. 그러면 테스트의 힙(128MiB)이 다 차 실행이 결과 없이 끝나고(`OutOfMemoryError` 가 출력에 보인다), 어느 테스트가 걸렸는지는 남지 않는다. 그런 결과가 나오면 `linkLast` · `unlink`의 링크 네 줄부터 본다. 줄의 테스트(`LinkedListTest`)는 칸 수에 상한을 두고 링크를 직접 따라가므로 고리가 있어도 멈춘다.
- 파일을 더할 때 이름이 `Test`로 시작하거나 `Test` · `Tests`로 끝나지 않게 한다(`CacheTest.kt` · `TestHelpers.kt` 등). 러너가 그런 이름을 테스트 파일로 보아 제출을 받지 않는다. 폴더 `META-INF` · 파일 `junit-platform.properties`도 두지 않는다.
- `package kotlin…`은 쓸 수 없다(컴파일러가 막는다). 풀이는 `package lru` 에 둔다.

## 통과의 기준

컴파일을 지나고 `tests/`의 테스트가 전부 통과하면 된다. 테스트는 JUnit Jupiter와 kotlin-test이고 진입 명령은 러너의 것이다. 시간 상한은 45초다.

- `lru/LinkedListTest.kt` — 빈 줄 · 하나 · 가운데 · 처음 · 끝에서 빼기, 떼어낸 노드의 손 놓기. 줄을 앞뒤로 훑어 서로의 역순인지 본다(`assertSound` — 캐시의 테스트도 쓴다).
- `lru/LruCacheTest.kt` — 용량과 축출 · `get`의 순서 갱신 · `contains` · `put`의 세 경우 · `remove` · 키의 규칙 · 캐시의 줄(`order`)이 하나의 같은 줄이고 그 줄이 순서를 드는지, 그리고 같은 연산을 느린 모형에도 흘려 연산마다 결과와 줄을 견주는 테스트(씨앗 고정).
- `lru/CacheProblemsTest.kt` — 글의 손 추적 예 · 정수 나눗셈 아님 · 순차 스캔 0% · 창의 크기 · 창은 서로 다른 항목으로 센다.
- `lru/SpeedTest.kt` — 큰 캐시에서의 시간(`get` · `put`, `contains` · `remove`, 적중률). (가) · (나)는 채우기부터 모든 단계에서 연산 100번마다 시간을 재어 상한을 넘는 자리에서 멈춘다. 적중률은 `hitRatio` 한 번을 통째로 잰 뒤에 상한과 견주므로, 느린 풀이면 끝까지 돈 뒤에 실패한다.

결과의 테스트 이름은 `lru.LruCacheTest::GetIsNotARead::get moves the key to most recent()` 꼴이다(테스트 클래스 · 묶음 · 테스트).

## 글과의 연결

이 문제는 [10-lru-cache](../../2-summary.md)의 `LRUCache`(TODO 1~6)와 문제 1 · 3(`hitRatio` · `deduplicateStream`)을 Kotlin으로 옮긴 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다(코드는 Java다).

- 「구조」 맵의 값이 노드인 까닭, 꼬리표 두 개가 없애 주는 분기(정답 6 · 7번).
- 「동작 — 조회」 `get`은 읽기가 아니다 — 꺼내면서 맨 뒤로 옮긴다. `linkLast`는 `tail.prev`를 먼저 읽는다(정답 9번).
- 「동작 — 추가와 축출」 `put`의 세 갈래, 맵과 줄 양쪽에서 지우기, 넣기 전에 버리기(정답 8 · 11번).
- 「문제 1 · 3」 `hits`를 캐시에 맡기기와 정수 나눗셈, `contains`가 아니라 `get`(정답 1 · 3번). Kotlin도 Java처럼 `Long ÷ Int`는 정수 나눗셈이다 — `hits.toDouble()`을 먼저 한다.
- 「장애 시나리오와 대처」 1 · 2번 — 순차 스캔에서 0%, 용량 하나 차이의 절벽(정답 10번).
- `LinkedHashMap`의 접근 순서로 줄을 대신하는 것은 정답 11번의 `LinkedHashMapLRU`와 같은 자리다 — 직접 엮어 본 뒤에 견주어 본다.
