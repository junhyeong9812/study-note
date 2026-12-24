package lru_test

import (
	"reflect"
	"strings"
	"testing"

	"lru"
)

// 캐시의 속 — 맵의 값은 노드이고, 순서는 직접 만든 줄(DoublyLinkedList)이 든다.
//
// 표준 라이브러리의 container/list 로 줄을 대신해도 겉으로는 똑같은 LRU 캐시가 된다.
// 그러면 이 문제가 시키는 것(맵과 줄을 직접 엮기)이 사라지므로, 겉의 동작만 보는 다른 테스트로는 가를 수 없는 그것을
// 여기서 reflect 로 본다. 보는 것은 Cache 가 직접 선언한 필드의 타입뿐이다(값은 열지 않는다).
// 맵은 바탕 타입으로 견준다 — type index[…] map[…]… 처럼 이름 붙인 맵 타입도 받는다.

func TestCacheFieldsAreOneMapOfNodesAndOneList(t *testing.T) {
	defer failOnPanic(t)
	cacheType := reflect.TypeFor[lru.Cache[int, string]]()
	if cacheType.Kind() != reflect.Struct {
		t.Fatalf("Cache 는 구조체여야 한다 — %s 다", cacheType.Kind())
	}
	keyType := reflect.TypeFor[int]()
	nodeType := reflect.TypeFor[*lru.ListNode[int, string]]()
	listType := reflect.TypeFor[*lru.DoublyLinkedList[int, string]]()
	var maps, lists []string
	for position := range cacheType.NumField() {
		field := cacheType.Field(position)
		if strings.Contains(field.Type.String(), "list.List") || strings.Contains(field.Type.String(), "list.Element") {
			t.Errorf("필드 %s 의 타입이 %s 다 — container/list 대신 직접 만든 줄(*DoublyLinkedList)을 쓴다", field.Name, field.Type)
		}
		if field.Type.Kind() == reflect.Map {
			maps = append(maps, field.Name)
			if field.Type.Elem() != nodeType {
				t.Errorf("맵 필드 %s 의 값이 %s 다 — 맵의 값은 값이 아니라 노드(%s)다", field.Name, field.Type.Elem(), nodeType)
			}
			if field.Type.Key() != keyType {
				t.Errorf("Cache[int, string] 의 맵 필드 %s 의 키가 %s 다 — 맵의 키는 캐시의 키 타입(%s) 그대로다", field.Name, field.Type.Key(), keyType)
			}
		}
		if field.Type == listType {
			lists = append(lists, field.Name)
		}
	}
	if len(maps) != 1 {
		t.Errorf("Cache 의 필드 가운데 맵이 정확히 하나여야 한다 — %d개다 %v", len(maps), maps)
	}
	if len(lists) != 1 {
		t.Errorf("Cache 의 필드 가운데 *DoublyLinkedList 가 정확히 하나여야 한다 — %d개다 %v", len(lists), lists)
	}
}
