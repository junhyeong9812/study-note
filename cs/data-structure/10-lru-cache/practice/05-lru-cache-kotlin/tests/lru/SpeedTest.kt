/*
 * get · put · 축출이 O(1) 인가 — 큰 캐시에 많은 연산을 시간 상한 안에.
 *
 * O(1) 풀이는 상한의 몇 분의 일 안에 끝난다. 상한은 느린 기계에서도 흔들리지 않게 넉넉히 둔다.
 * 한 연산이라도 항목 수에 비례하면(줄을 훑어 키를 찾기 · 리스트에서 지우기 · 가장 오래된 것을 전부 훑어 고르기)
 * 10만 개에서 연산마다 수만 칸을 보게 되어 상한을 넘는다. 넘는 순간 멈추므로 테스트가 끝없이 돌지 않는다.
 * (연산 사이사이에 스스로 시간을 잰다 — 느린 풀이가 실행 전체의 시간 상한을 다 먹지 않게.)
 */
package lru

import kotlin.random.Random
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class SpeedTest {
    companion object {
        const val CAPACITY = 100_000
        const val OPERATIONS = 200_000
        const val BUDGET_SECONDS = 4.0
        const val CHECK_EVERY = 1_000
        const val REMOVE_ROUNDS = 50_000 // 한 바퀴 = contains · remove · put 세 연산
    }

    /** 상한을 넘으면 그 자리에서 실패시킨다. */
    private class Stopwatch(private val what: String) {
        private val started = System.nanoTime()

        fun check(done: Int) {
            val elapsed = (System.nanoTime() - started) / 1e9
            assertTrue(elapsed <= BUDGET_SECONDS,
                "$what: ${done}번째 연산에서 이미 ${"%.1f".format(elapsed)}초 — 상한 ${BUDGET_SECONDS}초. " +
                    "항목 수에 비례하는 연산이 섞였다(O(1) 이 아니다)")
        }
    }

    @Test
    fun `get and put on a full cache stay constant time`() {
        val generator = Random(20261128) // 씨앗을 고정한다
        val cache = LruCache<Int, Int>(CAPACITY)
        val stopwatch = Stopwatch("용량 $CAPACITY 캐시에 put · get ${OPERATIONS}번")
        for (key in 0 until CAPACITY) {
            cache.put(key, key)
            if (key % CHECK_EVERY == 0) {
                stopwatch.check(key)
            }
        }
        for (step in 0 until OPERATIONS) {
            val key = generator.nextInt(2 * CAPACITY) // 절반쯤은 적중, 절반쯤은 미스 뒤 축출
            if (cache.get(key) == null) {
                cache.put(key, key)
            }
            if (step % CHECK_EVERY == 0) {
                stopwatch.check(step)
            }
        }
        stopwatch.check(OPERATIONS)
        assertEquals(CAPACITY, cache.size)
        assertEquals(OPERATIONS.toLong(), cache.hits + cache.misses)
        assertEquals(cache.misses, cache.evictions, "꽉 찬 캐시에서는 미스마다 하나씩 버렸어야 한다")
    }

    @Test
    fun `contains and remove on a full cache stay constant time`() {
        val generator = Random(20261130)
        val cache = LruCache<Int, Int>(CAPACITY)
        for (key in 0 until CAPACITY) {
            cache.put(key, key)
        }
        val stopwatch = Stopwatch("용량 $CAPACITY 캐시에 contains · remove · put ${REMOVE_ROUNDS}바퀴")
        for (step in 0 until REMOVE_ROUNDS) {
            val key = generator.nextInt(CAPACITY)
            assertTrue(key in cache, "넣어 둔 키 $key 가 없다고 한다")
            assertEquals(key, cache.remove(key))
            cache.put(key, key) // 지운 자리를 다시 채운다 — 꽉 찬 상태를 유지한다
            if (step % CHECK_EVERY == 0) {
                stopwatch.check(step)
            }
        }
        stopwatch.check(REMOVE_ROUNDS)
        assertEquals(CAPACITY, cache.size)
        assertEquals(0L, cache.evictions, "지운 자리를 다시 채웠을 뿐인데 버렸다")
    }

    @Test
    fun `hit ratio over a long random trace`() {
        val generator = Random(20261129)
        val accesses = List(OPERATIONS) { generator.nextInt(5_000) }
        val started = System.nanoTime()
        val ratio = hitRatio(1_000, accesses)
        val elapsed = (System.nanoTime() - started) / 1e9
        assertTrue(elapsed <= BUDGET_SECONDS, "접근 ${OPERATIONS}번의 적중률에 ${"%.1f".format(elapsed)}초 — 상한 ${BUDGET_SECONDS}초")
        assertTrue(ratio > 0.1 && ratio < 0.4, "키 5000 개 · 용량 1000 이면 적중률은 0.2 근처다 — $ratio")
    }
}
