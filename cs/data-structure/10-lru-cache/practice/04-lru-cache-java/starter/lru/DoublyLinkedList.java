package lru;

import java.util.Iterator;

/**
 * 줄 — 꼬리표(센티널) 노드 head · tail 을 양 끝에 둔 이중 연결 리스트.
 *
 * <p>head.next 가 가장 오래 안 쓴 것, tail.prev 가 가장 최근에 쓴 것이다.
 * 노드를 손에 쥐고 있으면 줄 어디서든 O(1) 에 빼고(unlink) 맨 뒤에 끼운다(linkLast).
 * head 와 tail 은 키 · 값이 없는 노드이고 바뀌지 않는다. 빈 줄은 head.next 가 tail, tail.prev 가 head 다.
 */
public class DoublyLinkedList<Key, Value> implements Iterable<ListNode<Key, Value>> {
    public final ListNode<Key, Value> head;
    public final ListNode<Key, Value> tail;

    public DoublyLinkedList() {
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }

    /** 줄에 없는 node 를 맨 뒤(tail 바로 앞) = "방금 씀" 자리에 끼운다. O(1). */
    public void linkLast(ListNode<Key, Value> node) {
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }

    /** 줄에 있는 node 를 빼낸다. 빼낸 node 는 앞뒤를 놓는다(prev · next 가 null). O(1). */
    public void unlink(ListNode<Key, Value> node) {
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }

    /** 가장 오래된 노드(head.next). 줄이 비었으면 null. */
    public ListNode<Key, Value> oldest() {
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }

    /** 노드를 오래된 것부터 최근 것까지 차례로 준다. 꼬리표는 주지 않는다. */
    @Override
    public Iterator<ListNode<Key, Value>> iterator() {
        throw new UnsupportedOperationException("아직 만들지 않았다");
    }
}
