package lru

// Cache 는 LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다.
//
// 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
// 필드에 맵(키 → *ListNode) 하나와 줄(list.go 의 *DoublyLinkedList) 하나를 둔다.
type Cache[Key comparable, Value any] struct {
}

// New 는 용량이 capacity 인 빈 캐시를 만든다. capacity 가 1 보다 작으면 패닉한다.
func New[Key comparable, Value any](capacity int) *Cache[Key, Value] {
	panic("TODO")
}

// Capacity 는 만들 때 정한 용량. 바뀌지 않는다.
func (cache *Cache[Key, Value]) Capacity() int {
	panic("TODO")
}

// Hits 는 Get 이 값을 찾은 횟수.
func (cache *Cache[Key, Value]) Hits() int {
	panic("TODO")
}

// Misses 는 Get 이 값을 못 찾은 횟수.
func (cache *Cache[Key, Value]) Misses() int {
	panic("TODO")
}

// Evictions 는 자리를 만들려고 캐시가 스스로 버린 횟수. Remove 로 지운 것은 세지 않는다.
func (cache *Cache[Key, Value]) Evictions() int {
	panic("TODO")
}

// Len 은 지금 든 항목의 수.
func (cache *Cache[Key, Value]) Len() int {
	panic("TODO")
}

// Get 은 key 의 값과 true. 없으면 제로 값과 false.
//
// 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다.
func (cache *Cache[Key, Value]) Get(key Key) (Value, bool) {
	panic("TODO")
}

// Put 은 key 에 value 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
//
// 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 먼저 버리고 넣는다.
func (cache *Cache[Key, Value]) Put(key Key, value Value) {
	panic("TODO")
}

// Contains 는 key 가 있는가. 순서도 통계도 바꾸지 않는다.
func (cache *Cache[Key, Value]) Contains(key Key) bool {
	panic("TODO")
}

// Remove 는 key 를 지우고 그 값과 true 를 돌려준다. 없으면 제로 값과 false. 축출이 아니므로 Evictions 를 세지 않는다.
func (cache *Cache[Key, Value]) Remove(key Key) (Value, bool) {
	panic("TODO")
}

// KeysInOrder 는 키를 오래된 것부터 최근 것까지 담은 새 슬라이스 — 앞에서부터 곧 버려질 차례다.
func (cache *Cache[Key, Value]) KeysInOrder() []Key {
	panic("TODO")
}
