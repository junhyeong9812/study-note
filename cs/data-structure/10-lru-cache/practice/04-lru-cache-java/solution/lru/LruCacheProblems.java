package lru;

import java.util.ArrayList;
import java.util.List;

/**
 * 캐시를 쓰는 쪽 — 적중률 시뮬레이션과 "최근 capacity 개" 기준 중복 제거.
 *
 * <p>둘 다 lru/LruCache.java 의 LruCache 를 쓴다.
 */
public final class LruCacheProblems {

    private LruCacheProblems() {
    }

    /** 접근 순서 accesses 를 용량 capacity 의 LRU 캐시에 흘렸을 때의 적중률(0.0~1.0). 비었으면 0.0. */
    public static <Key> double hitRatio(int capacity, List<Key> accesses) {
        if (accesses.isEmpty()) {
            return 0.0;
        }
        // 값은 쓰지 않는다 — 이 캐시는 "봤다/안 봤다"만 기억한다.
        LruCache<Key, Boolean> cache = new LruCache<>(capacity);
        for (Key key : accesses) {
            // 캐시를 쓰는 코드의 기본 모양: get 이 null 이면 put 한다.
            // 이미 있으면 get 이 순서를 이미 갱신했으므로 더 할 일이 없다.
            if (cache.get(key) == null) {
                cache.put(key, Boolean.TRUE);
            }
        }
        // 적중 판정은 캐시의 일이다. 밖에서 따로 세면 규칙이 두 곳에 생긴다 — 캐시가 센 hits 를 읽는다.
        // (double) 을 빼면 long / int 가 정수 나눗셈이 되어 적중률이 100% 가 아닌 한 0 이 된다.
        return (double) cache.hits() / accesses.size();
    }

    /** 최근에 본 capacity 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다. */
    public static <Item> List<Item> deduplicateStream(int capacity, List<Item> stream) {
        LruCache<Item, Boolean> seen = new LruCache<>(capacity);
        List<Item> survivors = new ArrayList<>();
        for (Item item : stream) {
            // containsKey 가 아니라 get 이다. 다시 본 것은 "최근에 봤다"로 갱신되어야 창의 뜻이
            // "최근에 본 capacity 개"가 된다. containsKey 를 쓰면 "최근에 넣은 capacity 개"로 바뀐다.
            if (seen.get(item) != null) {
                continue;
            }
            survivors.add(item);
            seen.put(item, Boolean.TRUE);
        }
        return survivors;
    }
}
