/*
 * 캐시(lru/LruCache.kt) — get 은 읽기가 아니다 · 축출은 맵과 줄 양쪽에서 · 용량만큼은 담긴다.
 *
 * "줄이 순서를 든다"는 캐시의 줄(internal 인 order)을 직접 들여다보아 가른다.
 * 맨 아래 비교 테스트는 같은 연산을 느리지만 뻔한 모형(SlowModel)에도 흘려 매번 결과를 견준다.
 */
package lru

import kotlin.random.Random
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertFalse
import kotlin.test.assertNull
import kotlin.test.assertSame
import kotlin.test.assertTrue
import org.junit.jupiter.api.Nested
import org.junit.jupiter.params.ParameterizedTest
import org.junit.jupiter.params.provider.ValueSource

private fun <Key : Any> filled(capacity: Int, vararg keys: Key): LruCache<Key, String> {
    val cache = LruCache<Key, String>(capacity)
    for (key in keys) {
        cache.put(key, "value-$key")
    }
    return cache
}

private fun statistics(cache: LruCache<*, *>): Triple<Long, Long, Long> =
    Triple(cache.hits, cache.misses, cache.evictions)

class LruCacheTest {
    @Nested
    inner class Construction {
        @ParameterizedTest
        @ValueSource(ints = [0, -1, Int.MIN_VALUE])
        fun `capacity below one is rejected`(capacity: Int) {
            assertFailsWith<IllegalArgumentException>("용량은 1 이상이다 — 아니면 IllegalArgumentException") {
                LruCache<Int, String>(capacity)
            }
        }

        @Test
        fun `new cache is empty`() {
            val cache = LruCache<Int, String>(3)
            assertEquals(3, cache.capacity)
            assertEquals(0, cache.size)
            assertEquals(emptyList(), cache.keysInOrder())
            assertEquals(Triple(0L, 0L, 0L), statistics(cache), "새 캐시의 hits · misses · evictions 는 0 이다")
        }
    }

    @Nested
    inner class CapacityAndEviction {
        @Test
        fun `fills exactly to capacity before evicting`() {
            // 용량 3 에 셋을 넣었을 때 벌써 하나를 버리면(부등호 하나 차이) 용량 3 짜리가 2 개만 담는다.
            val cache = filled(3, 1, 2, 3)
            assertEquals(3, cache.size, "용량만큼은 담겨야 한다")
            assertEquals(0L, cache.evictions, "자리가 있었는데 버렸다")
            assertEquals(listOf(1, 2, 3), cache.keysInOrder())
        }

        @Test
        fun `putting a new key into a full cache evicts the oldest`() {
            val cache = filled(3, 1, 2, 3)
            cache.put(4, "value-4")
            assertEquals(listOf(2, 3, 4), cache.keysInOrder(), "가장 오래 안 쓴 1 이 버려져야 한다")
            assertEquals(3, cache.size)
            assertEquals(1L, cache.evictions)
            assertNull(cache.get(1), "버린 키를 get 하면 없어야 한다")
        }

        @Test
        fun `capacity one keeps only the last key`() {
            val cache = filled(1, "a", "b", "c")
            assertEquals(listOf("c"), cache.keysInOrder())
            assertEquals(2L, cache.evictions)
        }

        @Test
        fun `eviction removes the key from both index and order`() {
            // 줄에서만 떼면 맵에 유령이 남고(contains 가 참, 영영 축출되지 않음),
            // 맵에서만 지우면 keysInOrder 가 size 보다 길어진다. 매 put 마다 둘을 견준다.
            val cache = LruCache<Int, String>(3)
            for (key in 0 until 100) {
                cache.put(key, "value-$key")
                assertEquals(cache.size, cache.keysInOrder().size, "size 와 줄 길이가 어긋났다 (key=$key)")
                assertTrue(cache.size <= 3, "용량 3 을 넘었다: ${cache.size} (key=$key)")
                if (key >= 3) {
                    assertFalse((key - 3) in cache, "버린 키 ${key - 3} 가 아직 있다고 한다")
                }
            }
            assertEquals(listOf(97, 98, 99), cache.keysInOrder())
            assertEquals(97L, cache.evictions)
        }
    }

    @Nested
    inner class GetIsNotARead {
        @Test
        fun `get moves the key to most recent`() {
            val cache = filled(3, 1, 2, 3)
            assertEquals("value-1", cache.get(1))
            assertEquals(listOf(2, 3, 1), cache.keysInOrder(), "get 한 키가 맨 뒤(가장 최근)로 가지 않았다")
        }

        @Test
        fun `get decides who is evicted next`() {
            val cache = filled(3, 1, 2, 3)
            cache.get(1)
            cache.put(4, "value-4")
            assertTrue(1 in cache, "방금 get 한 1 이 버려졌다 — get 이 순서를 갱신하지 않는다")
            assertFalse(2 in cache, "가장 오래 안 쓴 것은 2 였다")
        }

        @Test
        fun `get of a missing key returns null and changes nothing but misses`() {
            val cache = filled(3, 1, 2)
            assertNull(cache.get(9))
            assertEquals(listOf(1, 2), cache.keysInOrder(), "없는 키의 get 이 순서를 바꿨다")
            assertEquals(Triple(0L, 1L, 0L), statistics(cache))
        }

        @Test
        fun `hits and misses count every get`() {
            val cache = filled(2, "a", "b")
            for (key in listOf("a", "x", "b", "a", "y", "y")) {
                cache.get(key)
            }
            assertEquals(3L, cache.hits, "a · b · a 세 번 찾았다")
            assertEquals(3L, cache.misses, "x · y · y 세 번 못 찾았다")
        }

        @Test
        fun `zero empty and false values are still hits`() {
            // 0 · "" · false 도 값이다. "없음"은 null 하나뿐이다.
            val cache = LruCache<String, Any>(3)
            cache.put("zero", 0)
            cache.put("empty", "")
            cache.put("false", false)
            assertEquals(0, cache.get("zero"))
            assertEquals("", cache.get("empty"))
            assertEquals(false, cache.get("false"))
            assertEquals(3L, cache.hits, "거짓 같은 값을 '없음'으로 셌다")
            assertEquals(0L, cache.misses)
        }
    }

    @Nested
    inner class ContainsOnlyLooks {
        @Test
        fun `contains changes neither order nor statistics`() {
            val cache = filled(3, 1, 2, 3)
            assertTrue(cache.contains(1))
            assertFalse(cache.contains(9))
            assertEquals(listOf(1, 2, 3), cache.keysInOrder(), "contains 가 순서를 바꿨다 — 봤다고 썼다고 치지 않는다")
            assertEquals(Triple(0L, 0L, 0L), statistics(cache), "contains 가 통계를 바꿨다")
        }

        @Test
        fun `in operator is contains`() {
            val cache = filled(2, "a", "b")
            assertTrue("a" in cache)
            assertTrue("z" !in cache)
            assertEquals(listOf("a", "b"), cache.keysInOrder(), "in 이 순서를 바꿨다")
        }
    }

    @Nested
    inner class PutHasThreeCases {
        @Test
        fun `put of an existing key replaces the value and moves it to most recent`() {
            val cache = filled(3, 1, 2, 3)
            cache.put(1, "new")
            assertEquals(listOf(2, 3, 1), cache.keysInOrder(), "이미 있는 키를 put 하면 맨 뒤로 가야 한다")
            assertEquals(3, cache.size, "이미 있는 키를 put 했는데 항목 수가 바뀌었다")
            assertEquals(0L, cache.evictions, "이미 있는 키를 put 했는데 무언가를 버렸다")
            assertEquals("new", cache.get(1), "값이 바뀌지 않았다")
        }

        @Test
        fun `put of an existing key into a full cache does not evict`() {
            val cache = filled(2, 1, 2)
            cache.put(1, "again")
            assertEquals(listOf(2, 1), cache.keysInOrder())
            assertEquals(0L, cache.evictions)
            assertEquals(Triple(0L, 0L, 0L), statistics(cache), "put 은 hits · misses 를 세지 않는다")
        }
    }

    @Nested
    inner class RemoveIsNotAnEviction {
        @Test
        fun `remove deletes from both sides and is not an eviction`() {
            val cache = filled(3, 1, 2, 3)
            assertEquals("value-2", cache.remove(2))
            assertEquals(listOf(1, 3), cache.keysInOrder())
            assertEquals(2, cache.size)
            assertFalse(2 in cache)
            assertEquals(0L, cache.evictions, "사용자가 지운 것을 축출로 셌다")
        }

        @Test
        fun `remove of a missing key returns null`() {
            val cache = filled(2, 1)
            assertNull(cache.remove(9))
            assertEquals(listOf(1), cache.keysInOrder())
            assertEquals(Triple(0L, 0L, 0L), statistics(cache), "remove 는 통계를 바꾸지 않는다")
        }

        @Test
        fun `remove frees a slot`() {
            val cache = filled(2, 1, 2)
            cache.remove(1)
            cache.put(3, "value-3")
            assertEquals(listOf(2, 3), cache.keysInOrder(), "자리가 비었는데 버렸다")
            assertEquals(0L, cache.evictions)
        }
    }

    @Nested
    inner class Keys {
        @Test
        fun `keys are compared by equals and hash code`() {
            // HashMap 의 규칙 — 1 과 "1" 은 다른 키이고, 값이 같은 data class(Pair)는 다른 객체여도 같은 키다.
            val cache = LruCache<Any, String>(3)
            cache.put(1, "number")
            cache.put("1", "string")
            cache.put(Pair("user", 7), "profile")
            assertEquals(3, cache.size, "1 과 \"1\" 을 같은 키로 봤다")
            assertEquals("profile", cache.get(Pair("user", 7)), "값이 같은 다른 Pair 를 다른 키로 봤다")
            assertEquals(listOf<Any>(1, "1", Pair("user", 7)), cache.keysInOrder())
        }
    }

    @Nested
    inner class TheListHoldsTheOrder {
        // 순서는 캐시 안의 줄(order — DoublyLinkedList)이 든다. 줄은 캐시를 만들 때 하나 생기고, 읽을 때마다 그 같은 줄이다.
        // 테스트는 줄을 한 번 받아 쥐고 연산 뒤에 그 줄을 다시 훑는다 — 맵이 순서까지 기억하는 지름길
        // (java.util.LinkedHashMap 의 접근 순서 등)로 keysInOrder 만 맞추고 줄을 따로 두거나 읽을 때마다 새로 만들면 여기서 걸린다.

        @Test
        fun `the list is one object that follows puts gets and evictions`() {
            val cache = filled(3, 1, 2, 3)
            val order = cache.order
            assertSame(order, cache.order, "order 를 읽을 때마다 다른 줄이 나온다 — 캐시가 든 줄 하나여야 한다")
            assertSound(order, listOf(1, 2, 3), "(넣은 뒤)")
            cache.get(1)
            assertSound(order, listOf(2, 3, 1), "(get(1) 뒤 — 미리 받아 둔 줄)")
            cache.put(2, "again")
            assertSound(order, listOf(3, 1, 2), "(put(2) 덮어쓰기 뒤 — 미리 받아 둔 줄)")
            cache.put(4, "value-4")
            assertSound(order, listOf(1, 2, 4), "(꽉 찬 캐시에 put(4) 뒤 — 3 이 버려진다 · 미리 받아 둔 줄)")
            assertSame(order, cache.order, "연산 뒤에 order 가 다른 줄로 바뀌었다")
        }

        @Test
        fun `the list loses removed keys`() {
            val cache = filled(3, 1, 2, 3)
            val order = cache.order
            cache.remove(2)
            assertSound(order, listOf(1, 3), "(remove(2) 뒤 — 미리 받아 둔 줄)")
            cache.remove(1)
            cache.remove(3)
            assertSound(order, emptyList(), "(다 지운 뒤 — 미리 받아 둔 줄)")
        }

        @Test
        fun `the oldest node of the list is the next to go`() {
            val cache = filled(2, "a", "b")
            val order = cache.order
            cache.get("a")
            assertEquals("b", order.oldest()?.key, "줄의 맨 앞이 다음에 버려질 키여야 한다")
            cache.put("c", "value-c")
            assertEquals("a", order.oldest()?.key)
            assertEquals(listOf("a", "c"), cache.keysInOrder())
        }
    }

    /** 같은 계약을 리스트 하나로 뻔하게 — 느리지만(O(n)) 틀리기 어려운 모형. */
    private class SlowModel(val capacity: Int) {
        val entries = ArrayList<Pair<Int, Int>>() // (키, 값) — 앞이 가장 오래된 것
        var hits = 0L
        var misses = 0L
        var evictions = 0L

        fun position(key: Int): Int? = entries.indexOfFirst { entry -> entry.first == key }.takeIf { index -> index >= 0 }

        fun get(key: Int): Int? {
            val position = position(key)
            if (position == null) {
                misses += 1
                return null
            }
            hits += 1
            val entry = entries.removeAt(position)
            entries.add(entry)
            return entry.second
        }

        fun put(key: Int, value: Int) {
            val position = position(key)
            if (position != null) {
                entries.removeAt(position)
            } else if (entries.size == capacity) {
                entries.removeAt(0)
                evictions += 1
            }
            entries.add(key to value)
        }

        fun remove(key: Int): Int? = position(key)?.let { position -> entries.removeAt(position).second }

        fun keysInOrder(): List<Int> = entries.map { entry -> entry.first }
    }

    @ParameterizedTest
    @ValueSource(ints = [1, 2, 3, 5])
    fun `matches the slow model operation by operation`(capacity: Int) {
        val generator = Random(20261128 + capacity) // 씨앗을 고정한다 — 실패가 매번 같은 곳에서 난다
        val cache = LruCache<Int, Int>(capacity)
        val model = SlowModel(capacity)
        val order = cache.order // 한 번 받아 쥔 줄을 매 연산 뒤에 다시 훑는다
        val operations = listOf("get", "get", "put", "put", "remove", "contains")
        for (step in 0 until 3000) {
            val operation = operations[generator.nextInt(operations.size)]
            val key = generator.nextInt(8)
            val where = "(용량 $capacity, ${step}번째 연산 $operation($key))"
            when (operation) {
                "get" -> assertEquals(model.get(key), cache.get(key), "get 의 값이 다르다 $where")
                "put" -> {
                    cache.put(key, step)
                    model.put(key, step)
                }
                "remove" -> assertEquals(model.remove(key), cache.remove(key), "remove 의 값이 다르다 $where")
                else -> assertEquals(model.position(key) != null, key in cache, "contains 가 다르다 $where")
            }
            assertEquals(model.keysInOrder(), cache.keysInOrder(), "순서가 다르다 $where")
            assertSound(order, model.keysInOrder(), where)
            assertEquals(model.entries.size, cache.size, "size 가 다르다 $where")
            assertEquals(Triple(model.hits, model.misses, model.evictions), statistics(cache),
                "(hits, misses, evictions) 가 다르다 $where")
        }
    }
}
