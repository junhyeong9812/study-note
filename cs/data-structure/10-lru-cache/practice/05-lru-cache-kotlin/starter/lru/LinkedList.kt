/*
 * 줄 — 꼬리표(센티널) 노드 둘을 양 끝에 둔 이중 연결 리스트.
 *
 * head.next 가 가장 오래 안 쓴 것, tail.prev 가 가장 최근에 쓴 것이다.
 * 노드를 손에 쥐고 있으면 줄 어디서든 O(1) 에 빼고(unlink) 맨 뒤에 끼운다(linkLast).
 */
package lru

/**
 * 줄의 한 칸 — 키 · 값 · 앞(prev) · 뒤(next). 이미 다 되어 있다.
 *
 * 꼬리표에는 키 · 값이 없다. 그래서 key · value 의 타입이 널 가능(`Key?` · `Value?`)이다.
 */
class ListNode<Key, Value>(var key: Key? = null, var value: Value? = null) {
    var prev: ListNode<Key, Value>? = null
    var next: ListNode<Key, Value>? = null
}

/**
 * 꼬리표 노드 head · tail 을 양 끝에 둔 이중 연결 리스트.
 *
 * head 와 tail 은 키 · 값이 없는 노드이고 바뀌지 않는다. 빈 줄은 head.next 가 tail, tail.prev 가 head 다.
 * 꼬리표 둘은 이미 만들어 두었다 — 서로 잇는 것부터 한다.
 */
class DoublyLinkedList<Key, Value> : Iterable<ListNode<Key, Value>> {
    val head = ListNode<Key, Value>()
    val tail = ListNode<Key, Value>()

    init {
        TODO("꼬리표 둘을 서로 잇는다")
    }

    /** 줄에 없는 node 를 맨 뒤(tail 바로 앞) = "방금 씀" 자리에 끼운다. O(1). */
    fun linkLast(node: ListNode<Key, Value>) {
        TODO("linkLast")
    }

    /** 줄에 있는 node 를 빼낸다. 빼낸 node 는 앞뒤를 놓는다(prev · next 가 null). O(1). */
    fun unlink(node: ListNode<Key, Value>) {
        TODO("unlink")
    }

    /** 가장 오래된 노드(head.next). 줄이 비었으면 null. */
    fun oldest(): ListNode<Key, Value>? {
        TODO("oldest")
    }

    /** 노드를 오래된 것부터 최근 것까지 차례로 준다. 꼬리표는 주지 않는다. */
    override fun iterator(): Iterator<ListNode<Key, Value>> {
        TODO("iterator")
    }
}
