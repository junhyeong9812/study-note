package lru

import "iter"

// ListNode 는 줄의 한 칸 — 키 · 값 · 앞(Prev) · 뒤(Next).
// 꼬리표(센티널)는 키 · 값을 채우지 않은 노드다.
type ListNode[Key comparable, Value any] struct {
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
	panic("TODO")
}

// LinkLast 는 줄에 없는 node 를 맨 뒤(Tail 바로 앞) = "방금 씀" 자리에 끼운다. O(1).
func (list *DoublyLinkedList[Key, Value]) LinkLast(node *ListNode[Key, Value]) {
	panic("TODO")
}

// Unlink 는 줄에 있는 node 를 빼낸다. 빼낸 node 는 앞뒤를 놓는다(Prev · Next 가 nil). O(1).
func (list *DoublyLinkedList[Key, Value]) Unlink(node *ListNode[Key, Value]) {
	panic("TODO")
}

// Oldest 는 가장 오래된 노드(Head.Next). 줄이 비었으면 nil.
func (list *DoublyLinkedList[Key, Value]) Oldest() *ListNode[Key, Value] {
	panic("TODO")
}

// All 은 노드를 오래된 것부터 최근 것까지 차례로 준다(for node := range list.All()). 꼬리표는 주지 않는다.
func (list *DoublyLinkedList[Key, Value]) All() iter.Seq[*ListNode[Key, Value]] {
	panic("TODO")
}
