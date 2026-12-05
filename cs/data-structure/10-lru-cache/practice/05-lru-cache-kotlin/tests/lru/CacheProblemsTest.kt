/* 캐시를 쓰는 쪽(lru/Problems.kt) — 적중률 시뮬레이션과 "최근 capacity 개" 기준 중복 제거. */
package lru

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue
import org.junit.jupiter.api.Nested

/** 실수 비교 — 나누는 차례가 달라도 같은 값으로 본다. */
private const val TOLERANCE = 1e-9

class CacheProblemsTest {
    @Nested
    inner class HitRatio {
        @Test
        fun `hit ratio of the traced example`() {
            // 용량 2 에 1, 2, 1, 3, 1, 2 — 세 번째 접근(1)과 다섯 번째 접근(1)만 적중한다.
            assertEquals(2.0 / 6, hitRatio(2, listOf(1, 2, 1, 3, 1, 2)), TOLERANCE)
        }

        @Test
        fun `hit ratio is not integer division`() {
            val ratio = hitRatio(2, listOf(1, 2, 1, 3, 1, 2))
            assertTrue(ratio > 0.0 && ratio < 1.0,
                "적중률이 $ratio 다 — 0 이나 1 이면 정수로 나눈 것이다(Long ÷ Int 는 정수 나눗셈 — toDouble 을 먼저)")
        }

        @Test
        fun `hit ratio of no accesses is zero`() {
            assertEquals(0.0, hitRatio(3, emptyList<Int>()), TOLERANCE)
        }

        @Test
        fun `hit ratio of one key repeated`() {
            assertEquals(3.0 / 4, hitRatio(1, listOf(7, 7, 7, 7)), TOLERANCE, "처음 한 번만 못 찾는다")
        }

        @Test
        fun `sequential scan one wider than capacity never hits`() {
            // 서로 다른 키 4 개를 용량 3 에 돌아가며 찍으면, 가장 오래 안 쓴 것이 곧 바로 다음에 쓸 것이다.
            // 버그가 아니라 LRU 의 가정(최근 쓴 것을 또 쓴다)이 반대로 틀린 경우다.
            val scan = List(400) { position -> position % 4 }
            assertEquals(0.0, hitRatio(3, scan), TOLERANCE, "순차 스캔에서 LRU 는 한 번도 맞히지 못해야 한다")
        }

        @Test
        fun `one more slot turns the scan into almost all hits`() {
            // 같은 입력에 용량을 하나만 늘리면 첫 네 번만 못 찾는다 — 0% 와 99% 사이의 절벽.
            val scan = List(400) { position -> position % 4 }
            assertEquals(396.0 / 400, hitRatio(4, scan), TOLERANCE)
        }
    }

    @Nested
    inner class DeduplicateStream {
        @Test
        fun `keeps first sightings within the recent window`() {
            // get 이 다시 본 1 을 최근으로 올리므로, 1 은 창에 남고 2 가 먼저 밀려난다.
            // contains 로 판정하면 1 이 밀려나 [1, 2, 3, 4, 1, 2] 가 나온다.
            assertEquals(listOf(1, 2, 3, 4, 2), deduplicateStream(3, listOf(1, 2, 3, 1, 4, 1, 2)),
                "[1, 2, 3, 4, 1, 2] 라면 다시 본 것을 최근으로 갱신하지 않은 것이다(contains 가 아니라 get)")
        }

        @Test
        fun `narrow window misses older duplicates`() {
            assertEquals(listOf(1, 2, 1, 2), deduplicateStream(1, listOf(1, 2, 1, 2)), "용량 1 은 바로 앞의 것만 기억한다")
            assertEquals(listOf(1, 2), deduplicateStream(4, listOf(1, 2, 1, 2)), "창이 넉넉하면 전부 잡는다")
        }

        @Test
        fun `window holds distinct items not the last stream positions`() {
            // 창은 "최근에 본 서로 다른 항목 capacity 개"다 — "스트림의 마지막 capacity 칸"이 아니다.
            // 용량 2 에 1, 2, 2, 2, 1: LRU 창은 마지막 1 을 볼 때 {1, 2} 라 1 을 버린다 → [1, 2].
            // 마지막 2 칸([2, 2])으로 창을 만들면 1 이 이미 빠져 다시 살아남는다 → [1, 2, 1].
            assertEquals(listOf(1, 2), deduplicateStream(2, listOf(1, 2, 2, 2, 1)),
                "[1, 2, 1] 이라면 창을 스트림의 마지막 capacity 칸으로 잡은 것이다 — 같은 항목이 반복돼도 창의 한 자리다")
        }

        @Test
        fun `cycle wider than the window catches nothing`() {
            // 용량 2 에 서로 다른 키 3 개가 돈다. 다시 볼 때마다 이미 밀려나 있다 — 순차 스캔 0% 와 같은 현상.
            assertEquals(listOf(1, 2, 3, 1, 2, 3), deduplicateStream(2, listOf(1, 2, 3, 1, 2, 3)))
        }

        @Test
        fun `deduplicate of an empty stream is empty`() {
            assertEquals(emptyList(), deduplicateStream(3, emptyList<Int>()))
        }

        @Test
        fun `keeps order and accepts string items`() {
            val events = listOf("login", "click", "login", "click", "logout", "login")
            assertEquals(listOf("login", "click", "logout", "login"), deduplicateStream(2, events))
        }
    }
}
