package lru;

import java.util.Iterator;
import java.util.NoSuchElementException;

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
        head = new ListNode<>();
        tail = new ListNode<>();
        // 꼬리표 둘을 서로 잇는다. 이제 실제 노드는 언제나 앞뒤 이웃을 갖는다 —
        // unlink 와 linkLast 에 "비었나 · 첫 노드인가 · 끝 노드인가" 분기가 하나도 없는 까닭이다.
        head.next = tail;
        tail.prev = head;
    }

    /** 줄에 없는 node 를 맨 뒤(tail 바로 앞) = "방금 씀" 자리에 끼운다. O(1). */
    public void linkLast(ListNode<Key, Value> node) {
        // tail.prev(지금의 마지막)를 먼저 읽어 node 에 담은 뒤에 tail.prev 를 갈아 끼운다.
        // 차례를 뒤집으면 원래 마지막 노드로 가는 길을 잃는다.
        ListNode<Key, Value> last = tail.prev;
        node.prev = last;
        node.next = tail;
        last.next = node;
        tail.prev = node;
    }

    /** 줄에 있는 node 를 빼낸다. 빼낸 node 는 앞뒤를 놓는다(prev · next 가 null). O(1). */
    public void unlink(ListNode<Key, Value> node) {
        // 앞 두 줄이 이웃끼리 직접 잇는다. 노드를 이미 쥐고 있어서 훑지 않는다.
        node.prev.next = node.next;
        node.next.prev = node.prev;
        // 뒤 두 줄이 떼어낸 노드의 손을 놓는다. 놓지 않으면 바깥에서 이 노드 하나만 붙들어도
        // 이웃, 이웃의 이웃이 줄줄이 메모리에 남는다(가비지 컬렉터가 거두지 못한다).
        node.prev = null;
        node.next = null;
    }

    /** 가장 오래된 노드(head.next). 줄이 비었으면 null. */
    public ListNode<Key, Value> oldest() {
        ListNode<Key, Value> first = head.next;
        return first == tail ? null : first;
    }

    /** 노드를 오래된 것부터 최근 것까지 차례로 준다. 꼬리표는 주지 않는다. */
    @Override
    public Iterator<ListNode<Key, Value>> iterator() {
        return new Iterator<>() {
            private ListNode<Key, Value> current = head.next;

            @Override
            public boolean hasNext() {
                return current != tail;
            }

            @Override
            public ListNode<Key, Value> next() {
                if (current == tail) {
                    // Iterator 의 약속 — 끝을 지나 부르면 꼬리표를 주지 않고 NoSuchElementException 이다.
                    throw new NoSuchElementException("줄의 끝을 지났다");
                }
                ListNode<Key, Value> node = current;
                current = current.next;
                return node;
            }
        };
    }
}
