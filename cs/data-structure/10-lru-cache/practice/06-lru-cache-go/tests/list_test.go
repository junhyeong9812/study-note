package lru_test

import (
	"fmt"
	"path/filepath"
	"runtime"
	"slices"
	"strings"
	"testing"

	"lru"
)

// 줄(list.go) — 꼬리표 노드 · 링크 네 줄 · 떼어낸 노드의 손 놓기.
//
// requireSound 가 앞으로 훑은 것과 뒤로 훑은 것이 서로의 역순인지 본다.
// Prev 를 제대로 잇지 않는 줄도 앞으로만 훑으면 멀쩡해 보이기 때문이다.
// 훑기는 칸 수에 상한을 두어 고리가 생겨도 끝난다.

// failOnPanic 은 제출 코드의 패닉을 그 테스트만의 실패로 바꾼다. 패닉을 그대로 두면 Go 가 뒤의 테스트를 돌리지 않는다.
// 제출 코드를 부르는 테스트마다 첫 줄에 defer 로 둔다.
func failOnPanic(t *testing.T) {
	t.Helper()
	if reason := recover(); reason != nil {
		t.Fatal(panicText(reason))
	}
}

// panicText 는 패닉의 글과 난 줄. recover 한 defer 함수 안에서 부른다.
func panicText(reason any) string {
	return fmt.Sprintf("패닉: %v (%s)", reason, panicLocation())
}

// panicLocation 은 패닉이 난 줄 — 부른 차례를 거슬러 runtime 이 아닌 첫 자리.
func panicLocation() string {
	counters := make([]uintptr, 32)
	frames := runtime.CallersFrames(counters[:runtime.Callers(1, counters)])
	panicking := false
	for {
		frame, more := frames.Next()
		if frame.Function == "runtime.gopanic" {
			panicking = true
		} else if panicking && !strings.HasPrefix(frame.Function, "runtime.") {
			return fmt.Sprintf("%s:%d", filepath.Base(frame.File), frame.Line)
		}
		if !more {
			return "자리를 모름"
		}
	}
}

type stringNode = lru.ListNode[string, string]
type stringList = lru.DoublyLinkedList[string, string]

// requireSound 는 줄을 앞뒤로 훑어 expectedKeys 와 같은지, 링크가 서로 맞물리는지 본다. 고리가 있으면 멈춘다.
func requireSound(t *testing.T, order *stringList, expectedKeys ...string) {
	t.Helper()
	limit := len(expectedKeys) + 1
	var forward []string
	for current := order.Head.Next; current != order.Tail; current = current.Next {
		if current == nil {
			t.Fatalf("앞으로 훑다가 nil 을 만났다 — 줄이 끊겼다(여기까지 %v)", forward)
		}
		if current.Next == nil {
			t.Fatalf("키 %q 의 Next 가 nil 이다 — 줄이 끊겼다", current.Key)
		}
		if current.Next.Prev != current {
			t.Fatalf("키 %q 의 다음 노드가 이 노드를 Prev 로 가리키지 않는다", current.Key)
		}
		forward = append(forward, current.Key)
		if len(forward) > limit {
			t.Fatalf("앞으로 %d칸 넘게 훑었다 — 고리가 생겼다(%v)", limit, forward)
		}
	}
	var backward []string
	for current := order.Tail.Prev; current != order.Head; current = current.Prev {
		if current == nil {
			t.Fatalf("뒤로 훑다가 nil 을 만났다 — Prev 가 이어져 있지 않다(여기까지 %v)", backward)
		}
		backward = append(backward, current.Key)
		if len(backward) > limit {
			t.Fatalf("뒤로 %d칸 넘게 훑었다 — 뒤쪽에 고리가 생겼다(%v)", limit, backward)
		}
	}
	if !slices.Equal(forward, expectedKeys) {
		t.Fatalf("앞으로 훑은 차례 = %v, 기대 %v", forward, expectedKeys)
	}
	slices.Reverse(backward)
	if !slices.Equal(backward, forward) {
		t.Fatalf("뒤로 훑은 것을 뒤집으면 %v — 앞으로 훑은 %v 와 다르다", backward, forward)
	}
}

// iteratedKeys 는 All 로 훑은 키 — 칸 수에 상한을 두어 고리가 있어도 끝난다.
func iteratedKeys(t *testing.T, order *stringList, limit int) []string {
	t.Helper()
	var keys []string
	for node := range order.All() {
		if node == nil {
			t.Fatalf("All 이 nil 을 주었다(여기까지 %v)", keys)
		}
		keys = append(keys, node.Key)
		if len(keys) > limit {
			t.Fatalf("All 이 %d개 넘게 주었다 — 고리가 생겼거나 꼬리표를 넘어 훑는다(%q)", limit, keys)
		}
	}
	return keys
}

// linkAll 은 keys 를 차례로 LinkLast 한 줄과 그 노드들(키 → 노드).
func linkAll(keys ...string) (*stringList, map[string]*stringNode) {
	order := lru.NewDoublyLinkedList[string, string]()
	nodes := make(map[string]*stringNode)
	for _, key := range keys {
		nodes[key] = &stringNode{Key: key, Value: "value-" + key}
		order.LinkLast(nodes[key])
	}
	return order, nodes
}

func TestEmptyListLinksTheTwoSentinelsToEachOther(t *testing.T) {
	defer failOnPanic(t)
	order := lru.NewDoublyLinkedList[string, string]()
	if order.Head == nil || order.Tail == nil {
		t.Fatal("꼬리표 Head · Tail 이 있어야 한다")
	}
	if order.Head == order.Tail {
		t.Fatal("Head 와 Tail 은 서로 다른 노드다")
	}
	if order.Head.Next != order.Tail || order.Tail.Prev != order.Head {
		t.Fatal("빈 줄은 Head.Next 가 Tail, Tail.Prev 가 Head 다")
	}
	if oldest := order.Oldest(); oldest != nil {
		t.Fatalf("빈 줄의 Oldest() = %+v, 기대 nil", oldest)
	}
	if keys := iteratedKeys(t, order, 0); len(keys) != 0 {
		t.Fatalf("빈 줄을 훑으면 아무것도 안 나온다 — %v 가 나왔다", keys)
	}
}

func TestLinkLastAppendsInOrderAndKeepsBothDirections(t *testing.T) {
	defer failOnPanic(t)
	order, _ := linkAll("a", "b", "c")
	requireSound(t, order, "a", "b", "c")
	if keys := iteratedKeys(t, order, 3); !slices.Equal(keys, []string{"a", "b", "c"}) {
		t.Fatalf("All 로 훑은 차례 = %v, 기대 [a b c] — 오래된 것부터다", keys)
	}
}

func TestSingleNodeIsBothOldestAndNewest(t *testing.T) {
	defer failOnPanic(t)
	order, nodes := linkAll("only")
	if only := nodes["only"]; order.Head.Next != only || order.Tail.Prev != only || order.Oldest() != only {
		t.Fatal("노드 하나뿐인 줄에서는 Head.Next · Tail.Prev · Oldest() 가 모두 그 노드다")
	}
}

func TestOldestIsTheFirstLinkedNode(t *testing.T) {
	defer failOnPanic(t)
	order, nodes := linkAll("a", "b", "c")
	if order.Oldest() != nodes["a"] {
		t.Fatalf("Oldest() = %+v, 기대 맨 처음 끼운 a", order.Oldest())
	}
}

func TestUnlinkMiddleFirstAndLast(t *testing.T) {
	defer failOnPanic(t)
	order, nodes := linkAll("a", "b", "c", "d")
	order.Unlink(nodes["b"])
	requireSound(t, order, "a", "c", "d")
	order.Unlink(nodes["a"])
	requireSound(t, order, "c", "d")
	if order.Oldest() != nodes["c"] {
		t.Fatal("맨 앞을 뗐으면 그다음이 가장 오래된 것이다")
	}
	order.Unlink(nodes["d"])
	requireSound(t, order, "c")
}

func TestUnlinkingTheOnlyNodeReturnsToTheEmptyState(t *testing.T) {
	defer failOnPanic(t)
	order, nodes := linkAll("only")
	order.Unlink(nodes["only"])
	if order.Head.Next != order.Tail || order.Tail.Prev != order.Head {
		t.Fatal("다 떼어내면 꼬리표 둘이 다시 서로를 가리켜야 한다")
	}
	if order.Oldest() != nil {
		t.Fatal("다 떼어낸 줄의 Oldest() 는 nil 이다")
	}
}

func TestUnlinkedNodeLetsGoOfItsNeighbours(t *testing.T) {
	defer failOnPanic(t)
	// 떼어낸 노드가 이웃을 붙들고 있으면, 그 노드 하나만 남아 있어도 줄 전체가 메모리에서 풀려나지 않는다.
	order, nodes := linkAll("a", "b", "c")
	order.Unlink(nodes["b"])
	if nodes["b"].Prev != nil || nodes["b"].Next != nil {
		t.Fatal("떼어낸 노드의 Prev · Next 가 아직 이웃을 가리킨다 — nil 로 놓는다")
	}
}

func TestUnlinkThenLinkLastMovesANodeToTheBack(t *testing.T) {
	defer failOnPanic(t)
	order, nodes := linkAll("a", "b", "c")
	order.Unlink(nodes["a"])
	order.LinkLast(nodes["a"])
	requireSound(t, order, "b", "c", "a")
	if nodes["a"].Value != "value-a" {
		t.Fatalf("옮긴 노드의 값 = %q — 옮겨도 그대로여야 한다", nodes["a"].Value)
	}
}

func TestAllStopsWhenTheCallerBreaks(t *testing.T) {
	defer failOnPanic(t)
	// break 하면 yield 가 false 를 돌려준다 — 그 뒤에 또 부르는 이터레이터는 런타임이 패닉시킨다.
	order, _ := linkAll("a", "b", "c")
	var seen []string
	for node := range order.All() {
		seen = append(seen, node.Key)
		if len(seen) == 2 {
			break
		}
	}
	if !slices.Equal(seen, []string{"a", "b"}) {
		t.Fatalf("두 개만 보고 멈췄는데 %v 를 보았다", seen)
	}
}

func TestManyMovesKeepTheListSound(t *testing.T) {
	defer failOnPanic(t)
	var keys []string
	for position := range 20 {
		keys = append(keys, fmt.Sprintf("k%d", position))
	}
	order, nodes := linkAll(keys...)
	expected := slices.Clone(keys)
	for step := range 200 {
		key := keys[(step*7)%len(keys)]
		order.Unlink(nodes[key])
		order.LinkLast(nodes[key])
		position := slices.Index(expected, key)
		expected = append(slices.Delete(expected, position, position+1), key)
		requireSound(t, order, expected...)
	}
}
