/* LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다. */
package lru

/**
 * 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
 *
 * 줄은 lru/LinkedList.kt 의 DoublyLinkedList 를 쓴다. 필드는 마음대로 더한다(private 을 권한다).
 * 아래 `get() = TODO(…)` 인 프로퍼티는 타입과 공개 범위만 지키면 필드로 바꿔도 된다(예: `val capacity: Int = capacity`).
 * 줄(order)은 그대로 둔다 — 순서는 이 줄 하나가 들고, 캐시의 연산이 이 줄을 고친다.
 */
class LruCache<Key : Any, Value : Any>(capacity: Int) {
    init {
        TODO("capacity 가 1 보다 작으면 IllegalArgumentException(require)")
    }

    /** 만들 때 정한 용량. 바뀌지 않는다. */
    val capacity: Int
        get() = TODO("capacity")

    /** get 이 값을 찾은 횟수. */
    val hits: Long
        get() = TODO("hits")

    /** get 이 값을 못 찾은 횟수. */
    val misses: Long
        get() = TODO("misses")

    /** 자리를 만들려고 캐시가 스스로 버린 횟수. remove 로 지운 것은 세지 않는다. */
    val evictions: Long
        get() = TODO("evictions")

    /**
     * 순서를 드는 줄 — 이미 만들어 두었다. 캐시가 만들어질 때 하나 생기고, 읽을 때마다 이 같은 줄이다.
     * 테스트가 들여다본다(같은 모듈 안에서만 보인다). 바깥에서 고치지 않는다.
     */
    internal val order = DoublyLinkedList<Key, Value>()

    /** 지금 든 항목의 수. */
    val size: Int
        get() = TODO("size")

    /**
     * key 의 값. 없으면 null.
     *
     * 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다.
     */
    fun get(key: Key): Value? {
        TODO("get")
    }

    /**
     * key 에 value 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
     *
     * 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 먼저 버리고 넣는다.
     */
    fun put(key: Key, value: Value) {
        TODO("put")
    }

    /** key 가 있는가(`key in cache`). 순서도 통계도 바꾸지 않는다. */
    operator fun contains(key: Key): Boolean {
        TODO("contains")
    }

    /** key 를 지우고 그 값을 돌려준다. 없으면 null. 축출이 아니므로 evictions 를 세지 않는다. */
    fun remove(key: Key): Value? {
        TODO("remove")
    }

    /** 키를 오래된 것부터 최근 것까지 — 앞에서부터 곧 버려질 차례다. */
    fun keysInOrder(): List<Key> {
        TODO("keysInOrder")
    }
}
