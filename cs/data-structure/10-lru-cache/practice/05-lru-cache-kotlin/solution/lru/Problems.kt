/* 캐시를 쓰는 쪽 — 적중률 시뮬레이션과 "최근 capacity 개" 기준 중복 제거. */
package lru

/** 접근 순서 accesses 를 용량 capacity 의 LRU 캐시에 흘렸을 때의 적중률(0.0~1.0). 비었으면 0.0. */
fun <Key : Any> hitRatio(capacity: Int, accesses: List<Key>): Double {
    if (accesses.isEmpty()) {
        return 0.0
    }
    // 값은 쓰지 않는다 — 이 캐시는 "봤다/안 봤다"만 기억한다.
    val cache = LruCache<Key, Boolean>(capacity)
    for (key in accesses) {
        // 캐시를 쓰는 코드의 기본 모양: get 이 null 이면 put 한다.
        // 이미 있으면 get 이 순서를 이미 갱신했으므로 더 할 일이 없다.
        if (cache.get(key) == null) {
            cache.put(key, true)
        }
    }
    // 적중 판정은 캐시의 일이다. 밖에서 따로 세면 규칙이 두 곳에 생긴다 — 캐시가 센 hits 를 읽는다.
    // hits 는 Long, accesses.size 는 Int 라 그대로 나누면 정수 나눗셈이다 — 적중률이 100% 가 아닌 한 0 이 된다.
    return cache.hits.toDouble() / accesses.size
}

/** 최근에 본 capacity 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다. */
fun <Item : Any> deduplicateStream(capacity: Int, stream: List<Item>): List<Item> {
    val seen = LruCache<Item, Boolean>(capacity)
    val survivors = ArrayList<Item>()
    for (item in stream) {
        // contains 가 아니라 get 이다. 다시 본 것은 "최근에 봤다"로 갱신되어야 창의 뜻이
        // "최근에 본 capacity 개"가 된다. contains 를 쓰면 "최근에 넣은 capacity 개"로 바뀐다.
        if (seen.get(item) != null) {
            continue
        }
        survivors.add(item)
        seen.put(item, true)
    }
    return survivors
}
