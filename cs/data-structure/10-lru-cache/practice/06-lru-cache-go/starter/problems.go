package lru

// HitRatio 는 접근 순서 accesses 를 용량 capacity 의 Cache 에 흘렸을 때의 적중률(0.0~1.0). 비었으면 0.
func HitRatio[Key comparable](capacity int, accesses []Key) float64 {
	panic("TODO")
}

// DeduplicateStream 은 최근에 본 서로 다른 capacity 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다.
func DeduplicateStream[Item comparable](capacity int, stream []Item) []Item {
	panic("TODO")
}
