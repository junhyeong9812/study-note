/*
 * 줄(lru/LinkedList.kt) — 꼬리표 노드 · 링크 네 줄 · 떼어낸 노드의 손 놓기.
 *
 * assertSound 가 앞으로 훑은 것과 뒤로 훑은 것이 서로의 역순인지 본다.
 * prev 를 제대로 잇지 않는 줄도 앞으로만 훑으면 멀쩡해 보이기 때문이다.
 * assertSound 는 풀이의 훑기(iterator)를 쓰지 않고 링크를 직접 따라가며, 칸 수에 상한을 두어 고리가 있어도 멈춘다.
 * 캐시의 테스트(LruCacheTest)도 캐시의 줄(order)을 이것으로 본다.
 */
package lru

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertNotNull
import kotlin.test.assertNull
import kotlin.test.assertSame
import kotlin.test.assertTrue
import kotlin.test.fail

/** 줄을 앞뒤로 훑어 expectedKeys 와 같은지, 링크가 서로 맞물리는지 본다. 고리가 있으면 멈춘다. */
fun <Key, Value> assertSound(order: DoublyLinkedList<Key, Value>, expectedKeys: List<Key>, where: String = "") {
    val limit = expectedKeys.size + 1
    val forward = ArrayList<Key?>()
    var current: ListNode<Key, Value>? = order.head.next
    while (current !== order.tail) {
        if (current == null) fail("앞으로 훑다가 null 을 만났다 — 줄이 끊겼다(여기까지 $forward) $where")
        val next = current.next ?: fail("키 ${current.key} 의 next 가 null 이다 — 줄이 끊겼다 $where")
        assertSame(current, next.prev, "키 ${current.key} 의 다음 노드가 이 노드를 prev 로 가리키지 않는다 $where")
        forward.add(current.key)
        assertTrue(forward.size <= limit, "앞으로 ${limit}칸 넘게 훑었다 — 고리가 생겼다($forward) $where")
        current = next
    }
    val backward = ArrayList<Key?>()
    current = order.tail.prev
    while (current !== order.head) {
        if (current == null) fail("뒤로 훑다가 null 을 만났다 — prev 가 이어져 있지 않다(여기까지 $backward) $where")
        backward.add(current.key)
        assertTrue(backward.size <= limit, "뒤로 ${limit}칸 넘게 훑었다 — 뒤쪽에 고리가 생겼다($backward) $where")
        current = current.prev
    }
    assertEquals<List<Key?>>(expectedKeys, forward, "앞으로 훑은 차례가 기대와 다르다 $where")
    assertEquals<List<Key?>>(forward.reversed(), backward, "뒤로 훑은 것이 앞으로 훑은 것의 역순이 아니다 $where")
}

class LinkedListTest {
    /** keys 를 차례로 linkLast 한 줄과 노드들. */
    private fun linked(vararg keys: String): Pair<DoublyLinkedList<String, String>, Map<String, ListNode<String, String>>> {
        val order = DoublyLinkedList<String, String>()
        val nodes = keys.associateWith { key -> ListNode(key, "value-$key") }
        for (key in keys) {
            order.linkLast(nodes.getValue(key))
        }
        return order to nodes
    }

    @Test
    fun `empty list links the two sentinels to each other`() {
        val order = DoublyLinkedList<String, String>()
        assertSame(order.tail, order.head.next, "빈 줄은 head.next 가 tail 이다")
        assertSame(order.head, order.tail.prev, "빈 줄은 tail.prev 가 head 다")
        assertTrue(order.head.key == null && order.tail.key == null, "꼬리표는 키를 담지 않는다")
        assertNull(order.oldest(), "빈 줄의 oldest() 는 null 이다")
        assertEquals(emptyList(), order.toList(), "빈 줄을 훑으면 아무것도 안 나온다 — 꼬리표는 나오지 않는다")
    }

    @Test
    fun `link last appends in order and keeps both directions`() {
        val (order, _) = linked("a", "b", "c")
        assertSound(order, listOf("a", "b", "c"))
        assertEquals(listOf("a", "b", "c"), order.map { node -> node.key }, "훑기는 오래된 것부터다")
    }

    @Test
    fun `single node is both oldest and newest`() {
        val (order, nodes) = linked("only")
        val only = nodes.getValue("only")
        assertSame(only, order.head.next)
        assertSame(only, order.tail.prev)
        assertSame(only, order.oldest())
    }

    @Test
    fun `oldest is the first linked node`() {
        val (order, nodes) = linked("a", "b", "c")
        assertSame(nodes.getValue("a"), order.oldest())
    }

    @Test
    fun `link last onto a non empty list keeps the old last reachable`() {
        // linkLast 가 tail.prev 를 먼저 바꾸면 원래 마지막 노드로 가는 길을 잃는다 — 뒤로 훑으면 드러난다.
        val (order, nodes) = linked("a", "b")
        order.linkLast(ListNode("c", "value-c"))
        assertSound(order, listOf("a", "b", "c"))
        val second = nodes.getValue("b")
        assertEquals("c", second.next?.key)
        assertSame(second, order.tail.prev?.prev)
    }

    @Test
    fun `unlink middle first and last`() {
        val (order, nodes) = linked("a", "b", "c", "d")
        order.unlink(nodes.getValue("b"))
        assertSound(order, listOf("a", "c", "d"))
        order.unlink(nodes.getValue("a"))
        assertSound(order, listOf("c", "d"))
        assertSame(nodes.getValue("c"), order.oldest(), "맨 앞을 뗐으면 그다음이 가장 오래된 것이다")
        order.unlink(nodes.getValue("d"))
        assertSound(order, listOf("c"))
    }

    @Test
    fun `unlinking the only node returns to the empty state`() {
        val (order, nodes) = linked("only")
        order.unlink(nodes.getValue("only"))
        assertSame(order.tail, order.head.next, "다 떼어내면 꼬리표 둘이 다시 서로를 가리켜야 한다")
        assertSame(order.head, order.tail.prev, "다 떼어내면 꼬리표 둘이 다시 서로를 가리켜야 한다")
        assertNull(order.oldest())
    }

    @Test
    fun `unlinked node lets go of its neighbours`() {
        // 떼어낸 노드가 이웃을 붙들고 있으면, 그 노드 하나만 남아 있어도 줄 전체가 메모리에서 풀려나지 않는다.
        val (order, nodes) = linked("a", "b", "c")
        val middle = nodes.getValue("b")
        order.unlink(middle)
        assertNull(middle.prev, "떼어낸 노드의 prev 가 아직 이웃을 가리킨다")
        assertNull(middle.next, "떼어낸 노드의 next 가 아직 이웃을 가리킨다")
    }

    @Test
    fun `unlink then link last moves a node to the back`() {
        val (order, nodes) = linked("a", "b", "c")
        val first = nodes.getValue("a")
        order.unlink(first)
        order.linkLast(first)
        assertSound(order, listOf("b", "c", "a"))
        assertEquals("value-a", first.value, "옮겨도 노드의 값은 그대로다")
    }

    @Test
    fun `many moves keep the list sound`() {
        val keys = (0 until 20).map { number -> "key-$number" }
        val (order, nodes) = linked(*keys.toTypedArray())
        val expected = keys.toMutableList()
        for (step in 0 until 200) {
            val key = keys[(step * 7) % 20]
            val node = assertNotNull(nodes[key])
            order.unlink(node)
            order.linkLast(node)
            expected.remove(key)
            expected.add(key)
            assertSound(order, expected, "(${step}번째 옮기기)")
        }
    }
}
