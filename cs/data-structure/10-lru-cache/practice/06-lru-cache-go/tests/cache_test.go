package lru_test

import (
	"fmt"
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
	"unsafe"

	"lru"
)

// 캐시(cache.go) — Get 은 읽기가 아니다 · 축출은 맵과 줄 양쪽에서 · 용량만큼은 담긴다.
//
// 맨 아래 대조 테스트는 같은 연산을 느리지만 뻔한 모형(slowModel)에도 흘려 매번 결과를 견준다.

// filled 는 keys 를 차례로 넣은 캐시 — 값은 "value-<키>".
func filled(capacity int, keys ...int) *lru.Cache[int, string] {
	cache := lru.New[int, string](capacity)
	for _, key := range keys {
		cache.Put(key, fmt.Sprintf("value-%d", key))
	}
	return cache
}

// statistics 는 통계 셋 — 구조체라 == 로 견준다.
type statistics struct{ Hits, Misses, Evictions int }

func statisticsOf[Key comparable, Value any](cache *lru.Cache[Key, Value]) statistics {
	return statistics{cache.Hits(), cache.Misses(), cache.Evictions()}
}

// keysInOrder 는 줄이 끝나는지 먼저 보고 KeysInOrder 를 부른다. 이 파일은 KeysInOrder 를 늘 이것으로 부른다.
func keysInOrder[Key comparable, Value any](t *testing.T, cache *lru.Cache[Key, Value]) []Key {
	t.Helper()
	requireListEnds(t, cache)
	return cache.KeysInOrder()
}

// listWalkLimit 은 줄을 훑는 칸 수의 상한 — 고리를 끊는 데만 쓴다. 용량과 상관없이 넉넉하게 둔다:
// 줄의 길이는 판정하지 않는다(낡은 노드를 남겼다가 한꺼번에 치우는 풀이의 줄은 용량보다 길 수 있고, 그것도 바른 답이다).
// 이 파일의 테스트는 캐시 하나에 연산을 3,000번까지 하므로 고리가 없는 줄은 이 상한에 닿지 않는다.
const listWalkLimit = 100_000

// requireListEnds 는 Cache 가 든 줄을 listWalkLimit 칸까지만 훑어, 그 안에 끝나지 않으면 그 테스트를 실패시킨다.
//
// 고리가 생긴 줄을 KeysInOrder 가 훑으면 슬라이스가 끝없이 늘어 메모리 상한에 걸리고, 그때는 다른 테스트의 결과까지 모두 사라진다.
// 제출 코드의 훑기에는 밖에서 상한을 둘 수 없어 비공개 필드의 값을 연다. 연 값은 이 상한에만 쓴다 — 줄의 내용 · 차례 · 길이는 여기서 보지 않고,
// 줄을 찾지 못하면 아무것도 말하지 않는다(필드의 꼴은 structure_test.go 가 타입으로 본다).
func requireListEnds[Key comparable, Value any](t *testing.T, cache *lru.Cache[Key, Value]) {
	t.Helper()
	fields := reflect.ValueOf(cache).Elem()
	if fields.Kind() != reflect.Struct {
		return
	}
	for position := range fields.NumField() {
		field := fields.Field(position)
		if field.Type() != reflect.TypeFor[*lru.DoublyLinkedList[Key, Value]]() {
			continue
		}
		order := *(**lru.DoublyLinkedList[Key, Value])(unsafe.Pointer(field.UnsafeAddr()))
		if order == nil || order.Head == nil || order.Tail == nil {
			continue
		}
		steps := 0
		for node := order.Head.Next; node != nil && node != order.Tail; node = node.Next {
			if steps++; steps > listWalkLimit {
				t.Fatalf("줄을 앞으로 %d칸 넘게 훑어도 끝나지 않는다 — 고리가 생겼거나 줄이 끝없이 길다. "+
					"Get · Put 이 노드를 옮기기 전에 떼는지, LinkLast · Unlink 의 링크 네 줄이 맞는지 본다", listWalkLimit)
			}
		}
		steps = 0
		for node := order.Tail.Prev; node != nil && node != order.Head; node = node.Prev {
			if steps++; steps > listWalkLimit {
				t.Fatalf("줄을 뒤로 %d칸 넘게 훑어도 끝나지 않는다 — 고리가 생겼거나 줄이 끝없이 길다. "+
					"Get · Put 이 노드를 옮기기 전에 떼는지, LinkLast · Unlink 의 링크 네 줄이 맞는지 본다", listWalkLimit)
			}
		}
	}
}

func requireKeys[Key comparable, Value any](t *testing.T, cache *lru.Cache[Key, Value], why string, expected ...Key) {
	t.Helper()
	if keys := keysInOrder(t, cache); !slices.Equal(keys, expected) {
		t.Fatalf("KeysInOrder() = %v, 기대 %v — %s", keys, expected, why)
	}
	if cache.Len() != len(expected) {
		t.Fatalf("Len() = %d, 기대 %d — Len 과 KeysInOrder 의 길이는 언제나 같다", cache.Len(), len(expected))
	}
}

func requireStatistics[Key comparable, Value any](t *testing.T, cache *lru.Cache[Key, Value], why string, expected statistics) {
	t.Helper()
	if counted := statisticsOf(cache); counted != expected {
		t.Fatalf("통계 = %+v, 기대 %+v — %s", counted, expected, why)
	}
}

func requireGet[Key comparable, Value comparable](t *testing.T, cache *lru.Cache[Key, Value], key Key, expected Value) {
	t.Helper()
	if value, found := cache.Get(key); !found || value != expected {
		t.Fatalf("Get(%v) = (%v, %t), 기대 (%v, true)", key, value, found, expected)
	}
}

// --- 만들기 ---------------------------------------------------------------------------------

// newPanics 는 New(capacity) 가 패닉했는가.
func newPanics(capacity int) (panicked bool) {
	defer func() { panicked = recover() != nil }()
	lru.New[int, string](capacity)
	return false
}

func TestCapacityBelowOnePanics(t *testing.T) {
	defer failOnPanic(t)
	lru.New[int, string](1) // 1 은 받는다 — 무엇에든 패닉하는 New 가 이 테스트를 지나지 않게
	for _, capacity := range []int{0, -1} {
		if !newPanics(capacity) {
			t.Errorf("New(%d) 가 패닉하지 않았다", capacity)
		}
	}
}

func TestNewCacheIsEmpty(t *testing.T) {
	defer failOnPanic(t)
	cache := lru.New[int, string](3)
	if cache.Capacity() != 3 {
		t.Fatalf("Capacity() = %d, 기대 3", cache.Capacity())
	}
	requireKeys(t, cache, "새 캐시는 비어 있다")
	requireStatistics(t, cache, "새 캐시의 통계는 0 이다", statistics{})
}

// --- 용량과 축출 -----------------------------------------------------------------------------

func TestFillsExactlyToCapacityBeforeEvicting(t *testing.T) {
	defer failOnPanic(t)
	// 용량 3 에 셋을 넣었을 때 벌써 하나를 버리면(부등호 하나 차이) 용량 3 짜리가 2 개만 담는다.
	cache := filled(3, 1, 2, 3)
	requireKeys(t, cache, "용량만큼은 담겨야 한다", 1, 2, 3)
	requireStatistics(t, cache, "자리가 있었는데 버렸다", statistics{})
}

func TestPuttingANewKeyIntoAFullCacheEvictsTheOldest(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2, 3)
	cache.Put(4, "value-4")
	requireKeys(t, cache, "가장 오래 안 쓴 1 이 버려져야 한다", 2, 3, 4)
	requireStatistics(t, cache, "하나를 버렸다", statistics{Evictions: 1})
	if value, found := cache.Get(1); found || value != "" {
		t.Fatalf("버린 키의 Get(1) = (%q, %t), 기대 (\"\", false)", value, found)
	}
}

func TestCapacityOneKeepsOnlyTheLastKey(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(1, 1, 2, 3)
	requireKeys(t, cache, "용량 1 은 마지막 것만 담는다", 3)
	requireStatistics(t, cache, "둘을 버렸다", statistics{Evictions: 2})
	requireGet(t, cache, 3, "value-3")
}

func TestEvictionRemovesTheKeyFromBothIndexAndOrder(t *testing.T) {
	defer failOnPanic(t)
	// 줄에서만 떼면 맵에 유령이 남고(Contains 가 참, 영영 축출되지 않음),
	// 맵에서만 지우면 KeysInOrder 가 Len 보다 길어진다. 매 Put 마다 둘을 견준다.
	cache := lru.New[int, string](3)
	for key := range 100 {
		cache.Put(key, fmt.Sprintf("value-%d", key))
		if length := len(keysInOrder(t, cache)); cache.Len() != length {
			t.Fatalf("Len() = %d 인데 KeysInOrder 의 길이는 %d (key=%d) — 맵과 줄이 어긋났다", cache.Len(), length, key)
		}
		if cache.Len() > 3 {
			t.Fatalf("용량 3 을 넘었다: %d (key=%d)", cache.Len(), key)
		}
		if key >= 3 && cache.Contains(key-3) {
			t.Fatalf("버린 키 %d 가 아직 있다고 한다", key-3)
		}
	}
	requireKeys(t, cache, "마지막 셋이 남는다", 97, 98, 99)
	requireStatistics(t, cache, "97개를 버렸다", statistics{Evictions: 97})
}

// --- Get 은 읽기가 아니다 ------------------------------------------------------------------------

func TestGetMovesTheKeyToMostRecent(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2, 3)
	requireGet(t, cache, 1, "value-1")
	requireKeys(t, cache, "Get 한 키가 맨 뒤(가장 최근)로 가야 한다", 2, 3, 1)
}

func TestGetDecidesWhoIsEvictedNext(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2, 3)
	cache.Get(1)
	cache.Put(4, "value-4")
	if !cache.Contains(1) {
		t.Fatal("방금 Get 한 1 이 버려졌다 — Get 이 순서를 갱신하지 않는다")
	}
	if cache.Contains(2) {
		t.Fatal("2 가 남아 있다 — 가장 오래 안 쓴 것은 2 였다")
	}
}

func TestGetOfMissingKeyChangesNothingButMisses(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2)
	if value, found := cache.Get(9); found || value != "" {
		t.Fatalf("없는 키의 Get(9) = (%q, %t), 기대 (\"\", false)", value, found)
	}
	requireKeys(t, cache, "없는 키의 Get 이 순서를 바꿨다", 1, 2)
	requireStatistics(t, cache, "못 찾은 것 하나만 센다", statistics{Misses: 1})
}

func TestHitsAndMissesCountEveryGet(t *testing.T) {
	defer failOnPanic(t)
	cache := lru.New[string, string](2)
	cache.Put("a", "value-a")
	cache.Put("b", "value-b")
	for _, key := range []string{"a", "x", "b", "a", "y", "y"} {
		cache.Get(key)
	}
	requireStatistics(t, cache, "a · b · a 를 찾고 x · y · y 를 못 찾았다", statistics{Hits: 3, Misses: 3})
}

func TestZeroValuesAreStillHits(t *testing.T) {
	defer failOnPanic(t)
	// 0 · "" · false · nil 도 값이다. "없음"은 둘째 결과의 false 하나로만 말한다.
	cache := lru.New[string, any](4)
	values := map[string]any{"zero": 0, "empty": "", "false": false, "nil": nil}
	for _, key := range []string{"zero", "empty", "false", "nil"} {
		cache.Put(key, values[key])
	}
	for _, key := range []string{"zero", "empty", "false", "nil"} {
		if value, found := cache.Get(key); !found || value != values[key] {
			t.Fatalf("Get(%q) = (%v, %t), 기대 (%v, true) — 제로 값도 넣은 값이다", key, value, found, values[key])
		}
	}
	requireStatistics(t, cache, "넷 다 찾았다", statistics{Hits: 4})
	if value, found := cache.Remove("nil"); !found || value != nil {
		t.Fatalf("Remove(\"nil\") = (%v, %t), 기대 (nil, true)", value, found)
	}
}

// --- Contains 는 보기만 한다 -------------------------------------------------------------------

func TestContainsChangesNeitherOrderNorStatistics(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2, 3)
	if !cache.Contains(1) || cache.Contains(9) {
		t.Fatalf("Contains(1) = %t · Contains(9) = %t, 기대 true · false", cache.Contains(1), cache.Contains(9))
	}
	requireKeys(t, cache, "Contains 가 순서를 바꿨다 — 봤다고 썼다고 치지 않는다", 1, 2, 3)
	requireStatistics(t, cache, "Contains 가 통계를 바꿨다", statistics{})
}

// --- Put 의 세 경우 ------------------------------------------------------------------------------

func TestPutExistingKeyReplacesValueAndMovesItToMostRecent(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2, 3)
	cache.Put(1, "new")
	requireKeys(t, cache, "이미 있는 키를 Put 하면 맨 뒤로 가고 항목 수는 그대로다", 2, 3, 1)
	requireStatistics(t, cache, "이미 있는 키를 Put 했는데 통계가 바뀌었다", statistics{})
	requireGet(t, cache, 1, "new")
}

func TestPutExistingKeyIntoFullCacheDoesNotEvict(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(2, 1, 2)
	cache.Put(1, "again")
	requireKeys(t, cache, "꽉 찼어도 있는 키의 Put 은 버리지 않는다", 2, 1)
	requireStatistics(t, cache, "버린 것이 없다", statistics{})
}

// --- Remove 는 축출이 아니다 ---------------------------------------------------------------------

func TestRemoveDeletesFromBothSidesAndIsNotAnEviction(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(3, 1, 2, 3)
	if value, found := cache.Remove(2); !found || value != "value-2" {
		t.Fatalf("Remove(2) = (%q, %t), 기대 (\"value-2\", true)", value, found)
	}
	requireKeys(t, cache, "2 만 빠진다", 1, 3)
	if cache.Contains(2) {
		t.Fatal("지운 2 가 아직 있다고 한다")
	}
	requireStatistics(t, cache, "사용자가 지운 것을 셌다", statistics{})
}

func TestRemoveMissingKeyReturnsFalse(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(2, 1)
	if value, found := cache.Remove(9); found || value != "" {
		t.Fatalf("Remove(9) = (%q, %t), 기대 (\"\", false)", value, found)
	}
	requireKeys(t, cache, "없는 키의 Remove 는 아무것도 바꾸지 않는다", 1)
	requireStatistics(t, cache, "Remove 는 통계를 바꾸지 않는다", statistics{})
}

func TestRemoveFreesASlot(t *testing.T) {
	defer failOnPanic(t)
	cache := filled(2, 1, 2)
	cache.Remove(1)
	cache.Put(3, "value-3")
	requireKeys(t, cache, "자리가 비었는데 버렸다", 2, 3)
	requireStatistics(t, cache, "버린 것이 없다", statistics{})
}

// --- 키의 규칙 ----------------------------------------------------------------------------------

type userKey struct {
	Kind string
	ID   int
}

func TestKeysAreComparedByValue(t *testing.T) {
	defer failOnPanic(t)
	// 내용이 같은 구조체는 같은 키다 — 맵이 == 로 가르기 때문이다. 키의 타입이 any 여도 같다.
	cache := lru.New[any, string](3)
	cache.Put(userKey{"user", 7}, "profile")
	cache.Put("7", "text")
	cache.Put(7, "number")
	requireGet[any](t, cache, userKey{"user", 7}, "profile")
	requireGet[any](t, cache, "7", "text")
	requireKeys[any](t, cache, "Get 한 차례대로 — 같은 내용의 다른 구조체로 Get 해도 그 키의 자리가 옮겨진다", 7, userKey{"user", 7}, "7")
}

func TestKeysInOrderIsASnapshot(t *testing.T) {
	defer failOnPanic(t)
	// 돌려준 슬라이스는 그 순간의 차례다 — 뒤의 연산이 그것을 바꾸지 않고, 그것을 고쳐도 캐시는 그대로다.
	cache := filled(3, 1, 2, 3)
	returned := keysInOrder(t, cache)
	cache.Get(1)
	another := keysInOrder(t, cache) // 다시 불러 본다 — 같은 배열을 되쓰는 풀이는 이때 먼저 준 것을 덮는다
	if !slices.Equal(returned, []int{1, 2, 3}) {
		t.Fatalf("먼저 받은 슬라이스가 뒤의 연산에 따라 %v 로 바뀌었다 — 새 슬라이스를 돌려준다", returned)
	}
	for position := range another {
		another[position] = -1
	}
	requireKeys(t, cache, "돌려준 슬라이스를 고쳤더니 캐시의 차례가 바뀌었다 — 새 슬라이스를 돌려준다", 2, 3, 1)
}

// --- 느린 모형과의 대조 ---------------------------------------------------------------------------

// slowModel 은 같은 계약을 슬라이스 하나로 뻔하게 — 느리지만(O(n)) 틀리기 어려운 모형. 앞이 가장 오래된 것.
type slowModel struct {
	capacity int
	entries  []slowEntry
	counted  statistics
}

type slowEntry struct{ key, value int }

// take 는 key 의 항목을 빼내어 돌려준다.
func (model *slowModel) take(key int) (slowEntry, bool) {
	position := slices.IndexFunc(model.entries, func(entry slowEntry) bool { return entry.key == key })
	if position < 0 {
		return slowEntry{}, false
	}
	entry := model.entries[position]
	model.entries = slices.Delete(model.entries, position, position+1)
	return entry, true
}

func (model *slowModel) get(key int) (int, bool) {
	entry, found := model.take(key)
	if !found {
		model.counted.Misses++
		return 0, false
	}
	model.counted.Hits++
	model.entries = append(model.entries, entry)
	return entry.value, true
}

func (model *slowModel) put(key, value int) {
	if _, found := model.take(key); !found && len(model.entries) == model.capacity {
		model.entries = slices.Delete(model.entries, 0, 1)
		model.counted.Evictions++
	}
	model.entries = append(model.entries, slowEntry{key, value})
}

func (model *slowModel) keys() []int {
	keys := make([]int, 0, len(model.entries))
	for _, entry := range model.entries {
		keys = append(keys, entry.key)
	}
	return keys
}

func TestMatchesTheSlowModel(t *testing.T) {
	// 이 몸에서는 제출 코드를 부르지 않는다 — 여기서 끝나면 하위 테스트의 이름이 결과에서 빠진다.
	for _, capacity := range []int{1, 2, 3, 5} {
		t.Run(fmt.Sprintf("capacity_%d", capacity), func(t *testing.T) {
			defer failOnPanic(t)
			requireMatchesSlowModel(t, capacity)
		})
	}
}

func requireMatchesSlowModel(t *testing.T, capacity int) {
	t.Helper()
	generator := rand.New(rand.NewPCG(20261223, uint64(capacity))) // 씨앗을 고정한다 — 실패가 매번 같은 곳에서 난다
	cache := lru.New[int, int](capacity)
	model := &slowModel{capacity: capacity}
	operations := []string{"Get", "Get", "Put", "Put", "Remove", "Contains"}
	for step := range 3000 {
		operation := operations[generator.IntN(len(operations))]
		key := generator.IntN(8)
		var value, expectedValue int
		var found, expectedFound bool
		switch operation {
		case "Get":
			value, found = cache.Get(key)
			expectedValue, expectedFound = model.get(key)
		case "Put":
			cache.Put(key, step)
			model.put(key, step)
		case "Remove":
			value, found = cache.Remove(key)
			entry, removed := model.take(key)
			expectedValue, expectedFound = entry.value, removed
		case "Contains":
			found = cache.Contains(key)
			expectedFound = slices.Contains(model.keys(), key)
		}
		where := fmt.Sprintf("용량 %d, %d번째 연산 %s(%d)", capacity, step, operation, key)
		if value != expectedValue || found != expectedFound {
			t.Fatalf("%s: 결과 = (%d, %t), 기대 (%d, %t)", where, value, found, expectedValue, expectedFound)
		}
		requireKeys(t, cache, where, model.keys()...)
		requireStatistics(t, cache, where, model.counted)
	}
}
