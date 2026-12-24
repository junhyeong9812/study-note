package lru

import "iter"

// ListNode 는 줄의 한 칸 — 키 · 값 · 앞(Prev) · 뒤(Next).
// 꼬리표(센티널)는 키 · 값을 채우지 않은 노드다.
type ListNode[Key comparable, Value any] struct {
	// 축출할 때 줄에서 고른 노드를 맵에서도 지우려면 키를 알아야 한다. 그래서 노드가 키를 든다.
	Key   Key
	Value Value
	Prev  *ListNode[Key, Value]
	Next  *ListNode[Key, Value]
}

// DoublyLinkedList 는 줄 — 꼬리표(센티널) 노드 Head · Tail 을 양 끝에 둔 이중 연결 리스트.
//
// Head.Next 가 가장 오래 안 쓴 것, Tail.Prev 가 가장 최근에 쓴 것이다.
// 노드를 손에 쥐고 있으면 줄 어디서든 O(1) 에 빼고(Unlink) 맨 뒤에 끼운다(LinkLast).
// Head 와 Tail 은 바뀌지 않는다. 빈 줄은 Head.Next 가 Tail, Tail.Prev 가 Head 다.
type DoublyLinkedList[Key comparable, Value any] struct {
	Head *ListNode[Key, Value]
	Tail *ListNode[Key, Value]
}

// NewDoublyLinkedList 는 꼬리표 둘만 있는 빈 줄을 만든다.
func NewDoublyLinkedList[Key comparable, Value any]() *DoublyLinkedList[Key, Value] {
	head := &ListNode[Key, Value]{}
	tail := &ListNode[Key, Value]{}
	// 꼬리표 둘을 서로 잇는다. 이제 실제 노드는 언제나 앞뒤 이웃을 갖는다 —
	// Unlink 와 LinkLast 에 "비었나 · 첫 노드인가 · 끝 노드인가" 분기가 하나도 없는 까닭이다.
	head.Next = tail
	tail.Prev = head
	return &DoublyLinkedList[Key, Value]{Head: head, Tail: tail}
}

// LinkLast 는 줄에 없는 node 를 맨 뒤(Tail 바로 앞) = "방금 씀" 자리에 끼운다. O(1).
func (list *DoublyLinkedList[Key, Value]) LinkLast(node *ListNode[Key, Value]) {
	// Tail.Prev(지금의 마지막)를 먼저 읽어 둔 뒤에 Tail.Prev 를 갈아 끼운다.
	// 차례를 뒤집으면 원래 마지막 노드로 가는 길을 잃는다.
	last := list.Tail.Prev
	node.Prev = last
	node.Next = list.Tail
	last.Next = node
	list.Tail.Prev = node
}

// Unlink 는 줄에 있는 node 를 빼낸다. 빼낸 node 는 앞뒤를 놓는다(Prev · Next 가 nil). O(1).
func (list *DoublyLinkedList[Key, Value]) Unlink(node *ListNode[Key, Value]) {
	// 앞 두 줄이 이웃끼리 직접 잇는다. 노드를 이미 쥐고 있어서 훑지 않는다.
	node.Prev.Next = node.Next
	node.Next.Prev = node.Prev
	// 뒤 두 줄이 떼어낸 노드의 손을 놓는다. 놓지 않으면 바깥에서 이 노드 하나만 붙들어도
	// 이웃, 이웃의 이웃이 줄줄이 메모리에 남는다(가비지 컬렉터가 거두지 못한다).
	node.Prev = nil
	node.Next = nil
}

// Oldest 는 가장 오래된 노드(Head.Next). 줄이 비었으면 nil.
func (list *DoublyLinkedList[Key, Value]) Oldest() *ListNode[Key, Value] {
	if list.Head.Next == list.Tail {
		return nil
	}
	return list.Head.Next
}

// All 은 노드를 오래된 것부터 최근 것까지 차례로 준다(for node := range list.All()). 꼬리표는 주지 않는다.
func (list *DoublyLinkedList[Key, Value]) All() iter.Seq[*ListNode[Key, Value]] {
	return func(yield func(*ListNode[Key, Value]) bool) {
		for node := list.Head.Next; node != list.Tail; node = node.Next {
			// 부르는 쪽이 break 하면 yield 가 false 를 돌려준다. 그 뒤에 또 부르면 런타임이 패닉한다.
			if !yield(node) {
				return
			}
		}
	}
}
