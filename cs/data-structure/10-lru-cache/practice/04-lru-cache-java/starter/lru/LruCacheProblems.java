package lru;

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
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }

    /** 최근에 본 capacity 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다. */
    public static <Item> List<Item> deduplicateStream(int capacity, List<Item> stream) {
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }
}
