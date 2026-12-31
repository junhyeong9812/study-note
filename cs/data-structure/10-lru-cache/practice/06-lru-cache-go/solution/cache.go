package lru

import "fmt"

// Cache 는 LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다.
//
// 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
// 맵의 값은 값(Value)이 아니라 노드다 — 키로 노드를 O(1) 에 쥐면 줄에서 빼고 끼우는 것도 O(1) 이다.
// 불변식: 맵에 있는 키의 집합과 줄에 있는 키의 집합이 정확히 같다.
type Cache[Key comparable, Value any] struct {
	capacity  int
	index     map[Key]*ListNode[Key, Value]
	order     *DoublyLinkedList[Key, Value]
	hits      int
	misses    int
	evictions int
}

// New 는 용량이 capacity 인 빈 캐시를 만든다. capacity 가 1 보다 작으면 패닉한다.
func New[Key comparable, Value any](capacity int) *Cache[Key, Value] {
	if capacity < 1 {
		panic(fmt.Sprintf("lru: 용량은 1 이상이어야 한다: %d", capacity))
	}
	return &Cache[Key, Value]{
		capacity: capacity,
		index:    make(map[Key]*ListNode[Key, Value]),
		order:    NewDoublyLinkedList[Key, Value](),
	}
}

// Capacity 는 만들 때 정한 용량. 바뀌지 않는다.
func (cache *Cache[Key, Value]) Capacity() int {
	return cache.capacity
}

// Hits 는 Get 이 값을 찾은 횟수.
func (cache *Cache[Key, Value]) Hits() int {
	return cache.hits
}

// Misses 는 Get 이 값을 못 찾은 횟수.
func (cache *Cache[Key, Value]) Misses() int {
	return cache.misses
}

// Evictions 는 자리를 만들려고 캐시가 스스로 버린 횟수. Remove 로 지운 것은 세지 않는다.
func (cache *Cache[Key, Value]) Evictions() int {
	return cache.evictions
}

// Len 은 지금 든 항목의 수.
func (cache *Cache[Key, Value]) Len() int {
	return len(cache.index)
}

// Get 은 key 의 값과 true. 없으면 제로 값과 false.
//
// 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다.
func (cache *Cache[Key, Value]) Get(key Key) (Value, bool) {
	node, found := cache.index[key]
	if !found {
		cache.misses++
		var none Value
		return none, false
	}
	cache.hits++
	// LRU 의 정의가 "최근에 쓴 것을 남긴다"이므로, 썼다는 것을 줄의 자리로 기록한다.
	cache.moveToNewest(node)
	return node.Value, true
}

// Put 은 key 에 value 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
//
// 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 먼저 버리고 넣는다.
func (cache *Cache[Key, Value]) Put(key Key, value Value) {
	if node, found := cache.index[key]; found {
		// 경우 1 — 있는 키: 값만 바꾸고 맨 뒤로. 축출도 통계 변화도 없다.
		node.Value = value
		cache.moveToNewest(node)
		return
	}
	if len(cache.index) == cache.capacity {
		// 경우 3 — 새 키, 꽉 참: 넣기 "전에" 버린다(넣고 나서 버리면 한순간 용량 + 1 개가 된다).
		// 넣기 전에 세므로 == 가 맞다. 넣은 뒤에 세는 쪽이라면 > 가 맞다 — 세는 시점이 부호를 정한다.
		cache.evictOldest()
	}
	// 경우 2 — 새 키, 자리 있음: 노드를 만들어 맵과 줄 양쪽에 넣는다.
	node := &ListNode[Key, Value]{Key: key, Value: value}
	cache.index[key] = node
	cache.order.LinkLast(node)
}

// Contains 는 key 가 있는가. 순서도 통계도 바꾸지 않는다 — 봤다고 "썼다"고 치지 않는다.
func (cache *Cache[Key, Value]) Contains(key Key) bool {
	_, found := cache.index[key]
	return found
}

// Remove 는 key 를 지우고 그 값과 true 를 돌려준다. 없으면 제로 값과 false. 축출이 아니므로 Evictions 를 세지 않는다.
func (cache *Cache[Key, Value]) Remove(key Key) (Value, bool) {
	node, found := cache.index[key]
	if !found {
		var none Value
		return none, false
	}
	delete(cache.index, key)
	cache.order.Unlink(node)
	return node.Value, true
}

// KeysInOrder 는 키를 오래된 것부터 최근 것까지 담은 새 슬라이스 — 앞에서부터 곧 버려질 차례다.
func (cache *Cache[Key, Value]) KeysInOrder() []Key {
	keys := make([]Key, 0, len(cache.index))
	for node := range cache.order.All() {
		keys = append(keys, node.Key)
	}
	return keys
}

func (cache *Cache[Key, Value]) moveToNewest(node *ListNode[Key, Value]) {
	cache.order.Unlink(node)
	cache.order.LinkLast(node)
}

func (cache *Cache[Key, Value]) evictOldest() {
	// 용량이 1 이상이라 꽉 찬 캐시의 줄은 비지 않는다. 비었다면 맵과 줄이 이미 어긋난 것이고,
	// 그때 oldest 는 nil 이라 바로 아래 줄에서 패닉한다 — 조용히 넘어가지 않는다.
	oldest := cache.order.Oldest()
	// 맵과 줄 양쪽에서 지운다. 줄에서만 떼면 맵에 유령이 남아 영영 축출되지 않고,
	// 맵에서만 지우면 다음 축출이 빈 방을 치우고 끝나 용량을 넘는다. 어느 쪽도 오류 없이 조용히 어긋난다.
	delete(cache.index, oldest.Key)
	cache.order.Unlink(oldest)
	cache.evictions++
}
