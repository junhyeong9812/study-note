/*
 * 줄 — 꼬리표(센티널) 노드 둘을 양 끝에 둔 이중 연결 리스트.
 *
 * head.next 가 가장 오래 안 쓴 것, tail.prev 가 가장 최근에 쓴 것이다.
 * 노드를 손에 쥐고 있으면 줄 어디서든 O(1) 에 빼고(unlink) 맨 뒤에 끼운다(linkLast).
 */
package lru

/**
 * 줄의 한 칸 — 키 · 값 · 앞(prev) · 뒤(next).
 *
 * 꼬리표에는 키 · 값이 없다. 그래서 key · value 의 타입이 널 가능(`Key?` · `Value?`)이다.
 */
class ListNode<Key, Value>(var key: Key? = null, var value: Value? = null) {
    // 축출할 때 줄에서 고른 노드를 맵에서도 지우려면 키를 알아야 한다. 그래서 노드가 키를 든다.
    var prev: ListNode<Key, Value>? = null
    var next: ListNode<Key, Value>? = null
}

/**
 * 꼬리표 노드 head · tail 을 양 끝에 둔 이중 연결 리스트.
 *
 * head 와 tail 은 키 · 값이 없는 노드이고 바뀌지 않는다. 빈 줄은 head.next 가 tail, tail.prev 가 head 다.
 */
class DoublyLinkedList<Key, Value> : Iterable<ListNode<Key, Value>> {
    val head = ListNode<Key, Value>()
    val tail = ListNode<Key, Value>()

    init {
        // 꼬리표 둘을 서로 잇는다. 이제 실제 노드는 언제나 앞뒤 이웃을 갖는다 —
        // unlink 와 linkLast 에 "비었나 · 첫 노드인가 · 끝 노드인가" 분기가 하나도 없는 까닭이다.
        head.next = tail
        tail.prev = head
    }

    /** 줄에 없는 node 를 맨 뒤(tail 바로 앞) = "방금 씀" 자리에 끼운다. O(1). */
    fun linkLast(node: ListNode<Key, Value>) {
        // tail.prev(지금의 마지막)를 먼저 읽어 node 에 담은 뒤에 tail.prev 를 갈아 끼운다.
        // 차례를 뒤집으면 원래 마지막 노드로 가는 길을 잃는다.
        val last = checkNotNull(tail.prev) { "꼬리표가 서로 이어져 있어 tail.prev 는 비지 않는다" }
        node.prev = last
        node.next = tail
        last.next = node
        tail.prev = node
    }

    /** 줄에 있는 node 를 빼낸다. 빼낸 node 는 앞뒤를 놓는다(prev · next 가 null). O(1). */
    fun unlink(node: ListNode<Key, Value>) {
        // 줄에 있는 노드는 꼬리표 사이에 있으므로 앞뒤가 비지 않는다 — 비었으면 줄에 없는 노드를 받은 것이다.
        val before = checkNotNull(node.prev) { "줄에 없는 노드를 빼려 했다" }
        val after = checkNotNull(node.next) { "줄에 없는 노드를 빼려 했다" }
        // 앞 두 줄이 이웃끼리 직접 잇는다. 노드를 이미 쥐고 있어서 훑지 않는다.
        before.next = after
        after.prev = before
        // 뒤 두 줄이 떼어낸 노드의 손을 놓는다. 놓지 않으면 바깥에서 이 노드 하나만 붙들어도
        // 이웃, 이웃의 이웃이 줄줄이 메모리에 남는다.
        node.prev = null
        node.next = null
    }

    /** 가장 오래된 노드(head.next). 줄이 비었으면 null. */
    fun oldest(): ListNode<Key, Value>? {
        val first = head.next
        return if (first === tail) null else first
    }

    /** 노드를 오래된 것부터 최근 것까지 차례로 준다. 꼬리표는 주지 않는다. */
    override fun iterator(): Iterator<ListNode<Key, Value>> = object : Iterator<ListNode<Key, Value>> {
        private var current = head.next

        override fun hasNext(): Boolean = current != null && current !== tail

        override fun next(): ListNode<Key, Value> {
            val node = current
            if (node == null || node === tail) {
                throw NoSuchElementException("줄의 끝을 지나 훑었다")
            }
            current = node.next
            return node
        }
    }
}
