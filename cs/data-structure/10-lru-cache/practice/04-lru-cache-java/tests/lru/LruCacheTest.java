package lru;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * 캐시(lru/LruCache.java) — get 은 읽기가 아니다 · 축출은 맵과 줄 양쪽에서 · 용량만큼은 담긴다.
 *
 * <p>맨 아래 대조 테스트는 같은 연산을 느리지만 뻔한 모형(SlowModel)에도 흘려 매번 결과를 견준다.
 * 테스트마다 5초의 상한을 건다.
 */
@Timeout(value = 5, threadMode = Timeout.ThreadMode.SEPARATE_THREAD)
class LruCacheTest {

    static LruCache<Integer, String> filled(int capacity, Integer... keys) {
        LruCache<Integer, String> cache = new LruCache<>(capacity);
        for (Integer key : keys) {
            cache.put(key, "value-" + key);
        }
        return cache;
    }

    /** (hits, misses, evictions) */
    static List<Long> statistics(LruCache<?, ?> cache) {
        return List.of(cache.hits(), cache.misses(), cache.evictions());
    }

    // --- 만들기 ---------------------------------------------------------------------------------

    @Test
    void capacityZeroIsRejected() {
        assertThrows(IllegalArgumentException.class, () -> new LruCache<Integer, String>(0));
    }

    @Test
    void negativeCapacityIsRejected() {
        assertThrows(IllegalArgumentException.class, () -> new LruCache<Integer, String>(-1));
    }

    @Test
    void newCacheIsEmpty() {
        LruCache<Integer, String> cache = new LruCache<>(3);
        assertEquals(3, cache.capacity());
        assertEquals(0, cache.size());
        assertEquals(List.of(), cache.keysInOrder());
        assertEquals(List.of(0L, 0L, 0L), statistics(cache), "새 캐시의 hits · misses · evictions 는 0 이다");
    }

    // --- 용량과 축출 -----------------------------------------------------------------------------

    @Test
    void fillsExactlyToCapacityBeforeEvicting() {
        // 용량 3 에 셋을 넣었을 때 벌써 하나를 버리면(부등호 하나 차이) 용량 3 짜리가 2 개만 담는다.
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        assertEquals(3, cache.size(), "용량만큼은 담겨야 한다");
        assertEquals(0, cache.evictions(), "자리가 있었는데 버렸다");
        assertEquals(List.of(1, 2, 3), cache.keysInOrder());
    }

    @Test
    void puttingANewKeyIntoAFullCacheEvictsTheOldest() {
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        cache.put(4, "value-4");
        assertEquals(List.of(2, 3, 4), cache.keysInOrder(), "가장 오래 안 쓴 1 이 버려져야 한다");
        assertEquals(3, cache.size());
        assertEquals(1, cache.evictions());
        assertNull(cache.get(1), "버린 키를 get 하면 없어야 한다");
    }

    @Test
    void capacityOneKeepsOnlyTheLastKey() {
        LruCache<Integer, String> cache = filled(1, 1, 2, 3);
        assertEquals(List.of(3), cache.keysInOrder());
        assertEquals(2, cache.evictions());
        assertEquals("value-3", cache.get(3));
    }

    @Test
    void evictionRemovesTheKeyFromBothIndexAndOrder() {
        // 줄에서만 떼면 맵에 유령이 남고(containsKey 가 참, 영영 축출되지 않음),
        // 맵에서만 지우면 keysInOrder 가 size 보다 길어진다. 매 put 마다 둘을 견준다.
        LruCache<Integer, String> cache = new LruCache<>(3);
        for (int key = 0; key < 100; key++) {
            cache.put(key, "value-" + key);
            assertEquals(cache.size(), cache.keysInOrder().size(), "size 와 줄 길이가 어긋났다 (key=" + key + ")");
            assertTrue(cache.size() <= 3, "용량 3 을 넘었다: " + cache.size() + " (key=" + key + ")");
            if (key >= 3) {
                assertFalse(cache.containsKey(key - 3), "버린 키 " + (key - 3) + " 가 아직 있다고 한다");
            }
        }
        assertEquals(List.of(97, 98, 99), cache.keysInOrder());
        assertEquals(97, cache.evictions());
    }

    // --- get 은 읽기가 아니다 ------------------------------------------------------------------------

    @Test
    void getMovesTheKeyToMostRecent() {
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        assertEquals("value-1", cache.get(1));
        assertEquals(List.of(2, 3, 1), cache.keysInOrder(), "get 한 키가 맨 뒤(가장 최근)로 가지 않았다");
    }

    @Test
    void getDecidesWhoIsEvictedNext() {
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        cache.get(1);
        cache.put(4, "value-4");
        assertTrue(cache.containsKey(1), "방금 get 한 1 이 버려졌다 — get 이 순서를 갱신하지 않는다");
        assertFalse(cache.containsKey(2), "가장 오래 안 쓴 것은 2 였다");
    }

    @Test
    void getOfMissingKeyReturnsNullAndChangesNothingButMisses() {
        LruCache<Integer, String> cache = filled(3, 1, 2);
        assertNull(cache.get(9));
        assertEquals(List.of(1, 2), cache.keysInOrder(), "없는 키의 get 이 순서를 바꿨다");
        assertEquals(List.of(0L, 1L, 0L), statistics(cache));
    }

    @Test
    void hitsAndMissesCountEveryGet() {
        LruCache<String, String> cache = new LruCache<>(2);
        cache.put("a", "value-a");
        cache.put("b", "value-b");
        for (String key : List.of("a", "x", "b", "a", "y", "y")) {
            cache.get(key);
        }
        assertEquals(3, cache.hits(), "a · b · a 세 번 찾았다");
        assertEquals(3, cache.misses(), "x · y · y 세 번 못 찾았다");
    }

    @Test
    void emptyLookingValuesAreStillHits() {
        // 0 · "" · false · 빈 리스트도 값이다. "없음"은 null 하나뿐이다.
        LruCache<String, Object> cache = new LruCache<>(4);
        cache.put("zero", 0);
        cache.put("empty", "");
        cache.put("false", false);
        cache.put("list", List.of());
        assertEquals(0, cache.get("zero"));
        assertEquals("", cache.get("empty"));
        assertEquals(false, cache.get("false"));
        assertEquals(List.of(), cache.get("list"));
        assertEquals(4, cache.hits());
        assertEquals(0, cache.misses());
    }

    // --- containsKey 는 보기만 한다 -------------------------------------------------------------------

    @Test
    void containsKeyChangesNeitherOrderNorStatistics() {
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        assertTrue(cache.containsKey(1));
        assertFalse(cache.containsKey(9));
        assertEquals(List.of(1, 2, 3), cache.keysInOrder(), "containsKey 가 순서를 바꿨다 — 봤다고 썼다고 치지 않는다");
        assertEquals(List.of(0L, 0L, 0L), statistics(cache), "containsKey 가 통계를 바꿨다");
    }

    // --- put 의 세 경우 ------------------------------------------------------------------------------

    @Test
    void putExistingKeyReplacesValueAndMovesItToMostRecent() {
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        cache.put(1, "new");
        assertEquals(List.of(2, 3, 1), cache.keysInOrder(), "이미 있는 키를 put 하면 맨 뒤로 가야 한다");
        assertEquals(3, cache.size(), "이미 있는 키를 put 했는데 항목 수가 바뀌었다");
        assertEquals(0, cache.evictions(), "이미 있는 키를 put 했는데 무언가를 버렸다");
        assertEquals("new", cache.get(1), "값이 바뀌지 않았다");
    }

    @Test
    void putExistingKeyIntoFullCacheDoesNotEvict() {
        LruCache<Integer, String> cache = filled(2, 1, 2);
        cache.put(1, "again");
        assertEquals(List.of(2, 1), cache.keysInOrder());
        assertEquals(0, cache.evictions());
    }

    /**
     * put(key, null) 이 NullPointerException 을 던진 뒤 캐시가 그대로인지 본다.
     *
     * <p>던지기 전에 축출 · 이동 · 통계를 이미 바꿨다면 예외가 나도 캐시는 망가진 채다. 검사는 바꾸기 전에 한다.
     */
    static void assertNullValueIsRejectedWithoutChange(String situation, int capacity, List<Integer> keys, int key) {
        LruCache<Integer, String> cache = filled(capacity, keys.toArray(new Integer[0]));
        cache.get(keys.get(keys.size() - 1)); // 맨 뒤의 키를 쓴다 — 있는 키(1)는 가장 오래된 자리에 남아, 옮겨지면 순서가 바뀐다
        cache.get(-1);
        List<Object> before = List.of(cache.keysInOrder(), cache.size(), statistics(cache));
        assertThrows(NullPointerException.class, () -> cache.put(key, null), situation + ": put(" + key + ", null) 이 NullPointerException 을 던지지 않았다");
        List<Object> after = List.of(cache.keysInOrder(), cache.size(), statistics(cache));
        assertEquals(before, after, situation + ": put(" + key + ", null) 이 던지기 전에 (순서, 크기, 통계) 를 바꿨다");
        for (Integer existing : keys) {
            assertTrue(cache.containsKey(existing), situation + ": 있던 키 " + existing + " 가 사라졌다");
        }
        for (Integer existing : keys) {
            assertEquals("value-" + existing, cache.get(existing), situation + ": 키 " + existing + " 의 값이 바뀌었다");
        }
    }

    @Test
    void putNullValueWithNewKeyIntoFullCacheIsRejectedWithoutChange() {
        assertNullValueIsRejectedWithoutChange("꽉 찬 캐시 · 새 키", 3, List.of(1, 2, 3), 4);
    }

    @Test
    void putNullValueWithExistingKeyIsRejectedWithoutChange() {
        assertNullValueIsRejectedWithoutChange("꽉 찬 캐시 · 있는 키", 3, List.of(1, 2, 3), 1);
    }

    @Test
    void putNullValueIntoCacheWithRoomIsRejectedWithoutChange() {
        assertNullValueIsRejectedWithoutChange("자리 있는 캐시 · 새 키", 3, List.of(1, 2), 9);
    }

    // --- remove 는 축출이 아니다 ---------------------------------------------------------------------

    @Test
    void removeDeletesFromBothSidesAndIsNotAnEviction() {
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        assertEquals("value-2", cache.remove(2));
        assertEquals(List.of(1, 3), cache.keysInOrder());
        assertEquals(2, cache.size());
        assertFalse(cache.containsKey(2));
        assertEquals(0, cache.evictions(), "사용자가 지운 것을 축출로 셌다");
    }

    @Test
    void removeMissingKeyReturnsNull() {
        LruCache<Integer, String> cache = filled(2, 1);
        assertNull(cache.remove(9));
        assertEquals(List.of(1), cache.keysInOrder());
        assertEquals(List.of(0L, 0L, 0L), statistics(cache), "remove 는 통계를 바꾸지 않는다");
    }

    @Test
    void removeFreesASlot() {
        LruCache<Integer, String> cache = filled(2, 1, 2);
        cache.remove(1);
        cache.put(3, "value-3");
        assertEquals(List.of(2, 3), cache.keysInOrder(), "자리가 비었는데 버렸다");
        assertEquals(0, cache.evictions());
    }

    // --- 키의 규칙 ----------------------------------------------------------------------------------

    record UserKey(String kind, int id) {
    }

    @Test
    void keysAreComparedWithEqualsAndHashCode() {
        // 같은 내용의 다른 객체도 같은 키다 — 맵이 equals · hashCode 로 가르기 때문이다(== 가 아니다).
        LruCache<Object, String> cache = new LruCache<>(2);
        cache.put(new UserKey("user", 7), "profile");
        cache.put(new String("page:/home"), "html");
        assertEquals("profile", cache.get(new UserKey("user", 7)), "같은 내용의 레코드를 다른 키로 보았다");
        assertEquals("html", cache.get(new String("page:/home")), "같은 글자의 문자열을 다른 키로 보았다");
        assertEquals(List.of(new UserKey("user", 7), "page:/home"), cache.keysInOrder(), "get 한 차례대로 — 다른 객체로 get 해도 같은 키의 자리가 옮겨진다");
        assertEquals(2, cache.size());
    }

    @Test
    void keysInOrderIsASnapshot() {
        // 돌려준 List 는 그 순간의 차례다 — 뒤의 연산이 그것을 바꾸지 않고, 그것을 고쳐도 캐시는 그대로다.
        LruCache<Integer, String> cache = filled(3, 1, 2, 3);
        List<Integer> snapshot = new ArrayList<>(cache.keysInOrder());
        List<Integer> returned = cache.keysInOrder();
        cache.get(1);
        assertEquals(snapshot, returned, "돌려준 List 가 뒤의 get 에 따라 바뀌었다 — 새 List 를 돌려준다");
        assertEquals(List.of(2, 3, 1), cache.keysInOrder());
        List<Integer> another = cache.keysInOrder();
        try {
            another.clear();
        } catch (UnsupportedOperationException unmodifiable) {
            // 고칠 수 없는 List 를 돌려주어도 된다 — 고칠 수 있다면 고쳐도 캐시는 그대로여야 한다.
        }
        assertEquals(List.of(2, 3, 1), cache.keysInOrder(), "돌려준 List 를 비웠더니 캐시의 차례가 바뀌었다 — 새 List 를 돌려준다");
        assertEquals(3, cache.size(), "돌려준 List 를 비웠더니 캐시의 크기가 바뀌었다");
    }

    // --- 느린 모형과의 대조 ---------------------------------------------------------------------------

    /** 같은 계약을 리스트 하나로 뻔하게 — 느리지만(O(n)) 틀리기 어려운 모형. 앞이 가장 오래된 것. */
    static final class SlowModel {
        final int capacity;
        final List<Integer> keys = new ArrayList<>();
        final List<Integer> values = new ArrayList<>();
        long hits;
        long misses;
        long evictions;

        SlowModel(int capacity) {
            this.capacity = capacity;
        }

        Integer get(int key) {
            int position = keys.indexOf(key);
            if (position < 0) {
                misses += 1;
                return null;
            }
            hits += 1;
            Integer value = values.remove(position);
            keys.remove(position);
            keys.add(key);
            values.add(value);
            return value;
        }

        void put(int key, int value) {
            int position = keys.indexOf(key);
            if (position >= 0) {
                keys.remove(position);
                values.remove(position);
            } else if (keys.size() == capacity) {
                keys.remove(0);
                values.remove(0);
                evictions += 1;
            }
            keys.add(key);
            values.add(value);
        }

        Integer remove(int key) {
            int position = keys.indexOf(key);
            if (position < 0) {
                return null;
            }
            keys.remove(position);
            return values.remove(position);
        }
    }

    static void assertMatchesSlowModel(int capacity) {
        Random generator = new Random(20261128L + capacity); // 씨앗을 고정한다 — 실패가 매번 같은 곳에서 난다
        LruCache<Integer, Integer> cache = new LruCache<>(capacity);
        SlowModel model = new SlowModel(capacity);
        String[] operations = {"get", "get", "put", "put", "remove", "containsKey"};
        for (int step = 0; step < 3000; step++) {
            String operation = operations[generator.nextInt(operations.length)];
            int key = generator.nextInt(8);
            String where = "(용량 " + capacity + ", " + step + "번째 연산 " + operation + "(" + key + "))";
            switch (operation) {
                case "get" -> assertEquals(model.get(key), cache.get(key), "get 의 값이 다르다 " + where);
                case "put" -> {
                    cache.put(key, step);
                    model.put(key, step);
                }
                case "remove" -> assertEquals(model.remove(key), cache.remove(key), "remove 의 값이 다르다 " + where);
                default -> assertEquals(model.keys.contains(key), cache.containsKey(key), "containsKey 가 다르다 " + where);
            }
            assertEquals(model.keys, cache.keysInOrder(), "순서가 다르다 " + where);
            assertEquals(model.keys.size(), cache.size(), "size 가 다르다 " + where);
            assertEquals(List.of(model.hits, model.misses, model.evictions), statistics(cache), "(hits, misses, evictions) 가 다르다 " + where);
        }
    }

    @Test
    void matchesTheSlowModelAtCapacityOne() {
        assertMatchesSlowModel(1);
    }

    @Test
    void matchesTheSlowModelAtCapacityTwo() {
        assertMatchesSlowModel(2);
    }

    @Test
    void matchesTheSlowModelAtCapacityThree() {
        assertMatchesSlowModel(3);
    }

    @Test
    void matchesTheSlowModelAtCapacityFive() {
        assertMatchesSlowModel(5);
    }
}
