/*
 * get · put · contains · remove · 축출이 O(1) 인가 — 큰 캐시에 많은 연산을 시간 상한 안에.
 *
 * O(1) 풀이는 상한의 몇 분의 일 안에 끝난다. 상한은 느린 기계에서도 흔들리지 않게 넉넉히 둔다.
 * 한 연산이라도 항목 수에 비례하면(줄을 훑어 키를 찾기 · 줄을 세어 크기를 알기 · 가장 오래된 것을 전부 훑어 고르기)
 * 10만 개에서 연산마다 수만 칸을 보게 되어 상한을 넘는다.
 *
 * 시계는 테스트를 시작할 때 켜고(채우기도 잰다) 모든 단계에서 연산 100번마다 본다 — 넘는 자리에서 곧바로 멈추므로,
 * 느린 풀이도 테스트 하나가 상한 남짓에 실패로 끝나고 실행 전체의 시간 상한을 먹지 않는다.
 * JUnit 의 @Timeout 은 쓰지 않는다 — 계산만 하는 반복은 중단 요청(interrupt)을 보지 않아 멈추지 않고,
 * 따로 도는 스레드에서 끊으면(SEPARATE_THREAD) 끊긴 반복이 하나뿐인 CPU 를 계속 차지해 뒤의 테스트까지 느려진다.
 */
package lru

import kotlin.random.Random
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNull
import kotlin.test.assertTrue

class SpeedTest {
    companion object {
        const val CAPACITY = 100_000
        const val OPERATIONS = 200_000
        const val BUDGET_SECONDS = 4.0
        const val CHECK_EVERY = 100 // 느린 풀이는 한 연산이 10만 칸을 훑는다 — 자주 보아야 상한을 크게 넘기 전에 멈춘다
        const val REPUT_ROUNDS = 50_000 // 있는 키에 다시 put
        const val REMOVE_ROUNDS = 50_000 // 한 바퀴 = contains · remove · put 세 연산
        const val MISSING_ROUNDS = 50_000 // 한 바퀴 = 없는 키의 contains · remove 두 연산
    }

    /** 상한을 넘으면 그 자리에서 실패시킨다. */
    private class Stopwatch(private val what: String) {
        private val started = System.nanoTime()

        fun check(stage: String, done: Int) {
            val elapsed = (System.nanoTime() - started) / 1e9
            assertTrue(elapsed <= BUDGET_SECONDS,
                "$what: $stage ${done}번째 연산에서 이미 ${"%.1f".format(elapsed)}초 — 상한 ${BUDGET_SECONDS}초. " +
                    "항목 수에 비례하는 연산이 섞였다(O(1) 이 아니다)")
        }
    }

    /** 0 부터 CAPACITY - 1 까지를 넣어 꽉 채운다 — 채우는 동안에도 시계를 본다. */
    private fun fill(cache: LruCache<Int, Int>, stopwatch: Stopwatch) {
        for (key in 0 until CAPACITY) {
            cache.put(key, key)
            if (key % CHECK_EVERY == 0) {
                stopwatch.check("채우기", key)
            }
        }
    }

    @Test
    fun `get and put on a full cache stay constant time`() {
        val generator = Random(20261128) // 씨앗을 고정한다
        val cache = LruCache<Int, Int>(CAPACITY)
        val stopwatch = Stopwatch("용량 $CAPACITY 캐시에 put · get ${OPERATIONS}번 · 있는 키에 다시 put ${REPUT_ROUNDS}번")
        fill(cache, stopwatch)
        for (step in 0 until OPERATIONS) {
            val key = generator.nextInt(2 * CAPACITY) // 절반쯤은 적중, 절반쯤은 미스 뒤 축출
            if (cache.get(key) == null) {
                cache.put(key, key)
            }
            if (step % CHECK_EVERY == 0) {
                stopwatch.check("get · put", step)
            }
        }
        assertEquals(CAPACITY, cache.size)
        assertEquals(OPERATIONS.toLong(), cache.hits + cache.misses)
        assertEquals(cache.misses, cache.evictions, "꽉 찬 캐시에서는 미스마다 하나씩 버렸어야 한다")
        val evictionsBefore = cache.evictions
        val present = cache.keysInOrder()
        for (step in 0 until REPUT_ROUNDS) {
            val key = present[generator.nextInt(present.size)]
            cache.put(key, step) // 있는 키 — 값을 바꾸고 맨 뒤로. 버리지 않는다
            if (step % CHECK_EVERY == 0) {
                stopwatch.check("있는 키에 다시 put", step)
            }
        }
        stopwatch.check("끝", REPUT_ROUNDS)
        assertEquals(CAPACITY, cache.size)
        assertEquals(evictionsBefore, cache.evictions, "있는 키에 다시 put 했을 뿐인데 버렸다")
    }

    @Test
    fun `contains and remove on a full cache stay constant time`() {
        val generator = Random(20261130)
        val cache = LruCache<Int, Int>(CAPACITY)
        val stopwatch = Stopwatch("용량 $CAPACITY 캐시를 채우고 contains · remove · put ${REMOVE_ROUNDS}바퀴 · 없는 키 ${MISSING_ROUNDS}바퀴")
        fill(cache, stopwatch)
        for (step in 0 until REMOVE_ROUNDS) {
            val key = generator.nextInt(CAPACITY)
            assertTrue(key in cache, "넣어 둔 키 $key 가 없다고 한다")
            assertEquals(key, cache.remove(key))
            cache.put(key, key) // 지운 자리를 다시 채운다 — 꽉 찬 상태를 유지한다
            if (step % CHECK_EVERY == 0) {
                stopwatch.check("contains · remove · put", step)
            }
        }
        for (step in 0 until MISSING_ROUNDS) {
            val key = CAPACITY + generator.nextInt(CAPACITY) // 넣은 적 없는 키
            assertFalse(key in cache, "넣은 적 없는 키 $key 가 있다고 한다")
            assertNull(cache.remove(key), "넣은 적 없는 키 $key 를 지웠다고 한다")
            if (step % CHECK_EVERY == 0) {
                stopwatch.check("없는 키의 contains · remove", step)
            }
        }
        stopwatch.check("끝", MISSING_ROUNDS)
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
