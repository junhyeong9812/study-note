package lru;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * get · put(새 키 · 있는 키) · containsKey · remove(있는 키 · 없는 키) · 축출이 O(1) 인가 — 큰 캐시에 많은 연산을 시간 상한 안에.
 *
 * <p>O(1) 풀이는 상한의 몇 분의 일 안에 끝난다. 상한은 느린 기계에서도 흔들리지 않게 넉넉히 둔다.
 * 한 연산이라도 항목 수에 비례하면(줄을 훑어 키를 찾기 · 리스트에서 지우기 · 가장 오래된 것을 전부 훑어 고르기)
 * 연산마다 수만 칸을 보게 되어 상한을 넘는다. (가) · (나)는 단계마다 따로 상한을 두고 연산 1,000번마다 시간을 재어 넘는 자리에서 멈춘다
 * — 느린 풀이가 끝까지 돌며 실행 전체의 시간 상한(컴파일 포함 30초)을 다 쓰지 않게 한다.
 * 단계를 나눈 까닭: 한 갈래(있는 키의 put · 없는 키의 containsKey 등)만 느린 풀이도 그 갈래를 많이 부르는 단계에서 걸린다.
 * 크기와 상한은 실측으로 정했다: 테스트의 JVM 은 C1 컴파일러만 쓰고, O(1) 풀이는 CPU 를 4분의 1로 줄여도 상한의 절반 안에 든다.
 */
@Timeout(value = 10, threadMode = Timeout.ThreadMode.SEPARATE_THREAD)
class LruCacheSpeedTest {

    static final int CAPACITY = 50_000;
    static final int OPERATIONS = 100_000;
    static final int REMOVE_ROUNDS = 50_000; // 한 바퀴 = containsKey · remove · put 세 연산
    static final int OVERWRITES = 50_000; // 있는 키를 다시 put
    static final int MISSING_ROUNDS = 50_000; // 한 바퀴 = 없는 키의 containsKey · remove
    static final long BUDGET_NANOSECONDS = 3_000_000_000L;
    static final int CHECK_EVERY = 1_000;

    /** 상한을 넘으면 그 자리에서 실패시킨다. */
    static final class Stopwatch {
        final String what;
        final long started = System.nanoTime();

        Stopwatch(String what) {
            this.what = what;
        }

        void check(int done) {
            long elapsed = System.nanoTime() - started;
            assertTrue(elapsed <= BUDGET_NANOSECONDS, String.format(
                    "%s: %,d번째 연산에서 이미 %.1f초 — 상한 %.0f초. 항목 수에 비례하는 연산이 섞였다(O(1) 이 아니다)",
                    what, done, elapsed / 1e9, BUDGET_NANOSECONDS / 1e9));
        }
    }

    @Test
    void getAndPutOnAFullCacheStayConstantTime() {
        Random generator = new Random(20261128L); // 씨앗을 고정한다
        LruCache<Integer, Integer> cache = new LruCache<>(CAPACITY);
        Stopwatch stopwatch = new Stopwatch(String.format("용량 %,d 캐시를 채우고 get · put %,d번", CAPACITY, OPERATIONS));
        for (int key = 0; key < CAPACITY; key++) {
            cache.put(key, key);
            if (key % CHECK_EVERY == 0) {
                stopwatch.check(key);
            }
        }
        for (int step = 0; step < OPERATIONS; step++) {
            int key = generator.nextInt(2 * CAPACITY); // 절반쯤은 적중, 절반쯤은 미스 뒤 축출
            if (cache.get(key) == null) {
                cache.put(key, key);
            }
            if (step % CHECK_EVERY == 0) {
                stopwatch.check(step);
            }
        }
        stopwatch.check(OPERATIONS);
        assertEquals(CAPACITY, cache.size());
        assertEquals(OPERATIONS, cache.hits() + cache.misses());
        assertEquals(cache.misses(), cache.evictions(), "꽉 찬 캐시에서는 미스마다 하나씩 버렸어야 한다");

        // 있는 키를 다시 put — 값을 바꾸고 맨 뒤로 옮기는 갈래. 키를 찾으려고 줄을 훑으면 여기서 걸린다.
        List<Integer> present = cache.keysInOrder();
        long evictionsBefore = cache.evictions();
        Stopwatch overwriting = new Stopwatch(String.format("용량 %,d 의 꽉 찬 캐시에 있는 키를 다시 put %,d번", CAPACITY, OVERWRITES));
        for (int step = 0; step < OVERWRITES; step++) {
            Integer key = present.get(generator.nextInt(present.size()));
            cache.put(key, -key);
            if (step % CHECK_EVERY == 0) {
                overwriting.check(step);
            }
        }
        overwriting.check(OVERWRITES);
        assertEquals(CAPACITY, cache.size(), "있는 키를 덮어썼을 뿐인데 항목 수가 바뀌었다");
        assertEquals(evictionsBefore, cache.evictions(), "있는 키를 덮어썼을 뿐인데 버렸다");
    }

    @Test
    void containsKeyAndRemoveOnAFullCacheStayConstantTime() {
        Random generator = new Random(20261130L);
        LruCache<Integer, Integer> cache = new LruCache<>(CAPACITY);
        Stopwatch filling = new Stopwatch(String.format("용량 %,d 캐시를 채우기", CAPACITY));
        for (int key = 0; key < CAPACITY; key++) {
            cache.put(key, key);
            if (key % CHECK_EVERY == 0) {
                filling.check(key);
            }
        }
        // 시간은 채운 뒤부터 다시 잰다 — 채우기는 (가)가 이미 잰다.
        Stopwatch stopwatch = new Stopwatch(String.format("용량 %,d 캐시에 containsKey · remove · put %,d바퀴", CAPACITY, REMOVE_ROUNDS));
        for (int step = 0; step < REMOVE_ROUNDS; step++) {
            int key = generator.nextInt(CAPACITY);
            assertTrue(cache.containsKey(key), "넣어 둔 키 " + key + " 가 없다고 한다");
            assertEquals(key, cache.remove(key));
            cache.put(key, key); // 지운 자리를 다시 채운다 — 꽉 찬 상태를 유지한다
            if (step % CHECK_EVERY == 0) {
                stopwatch.check(step);
            }
        }
        stopwatch.check(REMOVE_ROUNDS);
        assertEquals(CAPACITY, cache.size());
        assertEquals(0, cache.evictions(), "지운 자리를 다시 채웠을 뿐인데 버렸다");

        // 없는 키의 containsKey · remove — 맵에 없을 때 줄을 훑어 한 번 더 찾으면 여기서 걸린다.
        Stopwatch missing = new Stopwatch(String.format("용량 %,d 의 꽉 찬 캐시에 없는 키의 containsKey · remove %,d바퀴", CAPACITY, MISSING_ROUNDS));
        for (int step = 0; step < MISSING_ROUNDS; step++) {
            int key = CAPACITY + generator.nextInt(CAPACITY); // 0 ~ CAPACITY-1 만 들어 있다
            assertFalse(cache.containsKey(key), "넣지 않은 키 " + key + " 가 있다고 한다");
            assertNull(cache.remove(key), "넣지 않은 키 " + key + " 를 지웠다고 한다");
            if (step % CHECK_EVERY == 0) {
                missing.check(step);
            }
        }
        missing.check(MISSING_ROUNDS);
        assertEquals(CAPACITY, cache.size());
    }

    @Test
    void hitRatioOverALongRandomTrace() {
        Random generator = new Random(20261129L);
        List<Integer> accesses = new ArrayList<>(OPERATIONS);
        for (int step = 0; step < OPERATIONS; step++) {
            accesses.add(generator.nextInt(5_000));
        }
        long started = System.nanoTime();
        double ratio = LruCacheProblems.hitRatio(1_000, accesses);
        long elapsed = System.nanoTime() - started;
        assertTrue(elapsed <= BUDGET_NANOSECONDS,
                String.format("접근 %,d번의 적중률에 %.1f초 — 상한 %.0f초", OPERATIONS, elapsed / 1e9, BUDGET_NANOSECONDS / 1e9));
        assertTrue(0.1 < ratio && ratio < 0.4, "키 5000 개 · 용량 1000 이면 적중률은 0.2 근처다 — " + ratio);
    }
}
