package lru_test

import (
	"math"
	"slices"
	"testing"

	"lru"
)

// 캐시를 쓰는 쪽(problems.go) — 적중률 시뮬레이션과 "최근에 본 서로 다른 capacity 개" 기준 중복 제거.

// scan 은 0, 1, …, width-1 을 차례로 돌아 length 개.
func scan(width, length int) []int {
	accesses := make([]int, length)
	for position := range accesses {
		accesses[position] = position % width
	}
	return accesses
}

func requireRatio(t *testing.T, ratio, expected float64, why string) {
	t.Helper()
	if !(math.Abs(ratio-expected) <= 1e-9) { // NaN 도 여기서 걸린다
		t.Fatalf("HitRatio = %v, 기대 %v — %s", ratio, expected, why)
	}
}

// --- HitRatio ----------------------------------------------------------------------------------

func TestHitRatioOfTheTracedExample(t *testing.T) {
	defer failOnPanic(t)
	requireRatio(t, lru.HitRatio(2, []int{1, 2, 1, 3, 1, 2}), 2.0/6,
		"세 번째와 다섯 번째 접근(1)만 적중한다. 0 이면 정수로 나눈 것이다(나누기 전에 float64 로)")
}

func TestHitRatioOfNoAccessesIsZero(t *testing.T) {
	defer failOnPanic(t)
	requireRatio(t, lru.HitRatio(3, []int{}), 0, "빈 접근의 적중률은 0 이다(0 으로 나누면 NaN)")
	requireRatio(t, lru.HitRatio[int](3, nil), 0, "nil 슬라이스도 빈 접근이다")
}

func TestHitRatioOfOneKeyRepeated(t *testing.T) {
	defer failOnPanic(t)
	requireRatio(t, lru.HitRatio(1, []string{"a", "a", "a", "a"}), 3.0/4, "처음 한 번만 못 찾는다")
}

func TestSequentialScanOneWiderThanCapacityNeverHits(t *testing.T) {
	defer failOnPanic(t)
	// 서로 다른 키 4 개를 용량 3 에 돌아가며 찍으면, 가장 오래 안 쓴 것이 곧 바로 다음에 쓸 것이다.
	// 버그가 아니라 LRU 의 가정(최근 쓴 것을 또 쓴다)이 반대로 틀린 경우다.
	requireRatio(t, lru.HitRatio(3, scan(4, 400)), 0, "순차 스캔에서 LRU 는 한 번도 맞히지 못해야 한다")
}

func TestOneMoreSlotTurnsTheScanIntoAlmostAllHits(t *testing.T) {
	defer failOnPanic(t)
	requireRatio(t, lru.HitRatio(4, scan(4, 400)), 396.0/400, "용량을 하나만 늘리면 첫 네 번만 못 찾는다")
}

// --- DeduplicateStream ----------------------------------------------------------------------------

func requireSurvivors[Item comparable](t *testing.T, capacity int, stream []Item, why string, expected ...Item) {
	t.Helper()
	if survivors := lru.DeduplicateStream(capacity, stream); !slices.Equal(survivors, expected) {
		t.Fatalf("DeduplicateStream(%d, %v) = %v, 기대 %v — %s", capacity, stream, survivors, expected, why)
	}
}

func TestDeduplicateRefreshesWhatItSeesAgain(t *testing.T) {
	defer failOnPanic(t)
	// Get 이 다시 본 1 을 최근으로 올리므로, 1 은 창에 남고 2 가 먼저 밀려난다.
	requireSurvivors(t, 3, []int{1, 2, 3, 1, 4, 1, 2},
		"[1 2 3 4 1 2] 라면 다시 본 것을 최근으로 갱신하지 않은 것이다(Contains 가 아니라 Get)", 1, 2, 3, 4, 2)
}

func TestWindowHoldsDistinctItemsNotTheLastStreamPositions(t *testing.T) {
	defer failOnPanic(t)
	// 마지막 두 칸을 창으로 삼으면 끝의 1 을 볼 때 창이 [2 2] 라 1 이 살아남는다.
	requireSurvivors(t, 2, []int{1, 2, 2, 2, 1},
		"[1 2 1] 이라면 창을 스트림의 마지막 capacity 칸으로 잡은 것이다 — 창은 서로 다른 항목 capacity 개다", 1, 2)
}

func TestNarrowWindowMissesOlderDuplicates(t *testing.T) {
	defer failOnPanic(t)
	requireSurvivors(t, 1, []int{1, 2, 1, 2}, "용량 1 은 바로 앞의 것만 기억한다", 1, 2, 1, 2)
	requireSurvivors(t, 4, []int{1, 2, 1, 2}, "창이 넉넉하면 전부 잡는다", 1, 2)
}

func TestCycleWiderThanWindowCatchesNothing(t *testing.T) {
	defer failOnPanic(t)
	requireSurvivors(t, 2, []int{1, 2, 3, 1, 2, 3}, "다시 볼 때마다 이미 밀려나 있다", 1, 2, 3, 1, 2, 3)
}

func TestDeduplicateOfEmptyStreamIsEmpty(t *testing.T) {
	defer failOnPanic(t)
	requireSurvivors(t, 3, []int{}, "빈 스트림에서는 아무것도 나오지 않는다")
}

func TestDeduplicateKeepsTheStreamUntouched(t *testing.T) {
	defer failOnPanic(t)
	events := []string{"login", "click", "login", "click", "logout", "login"}
	original := slices.Clone(events)
	requireSurvivors(t, 2, events, "문자열 스트림도 같다", "login", "click", "logout", "login")
	if !slices.Equal(events, original) {
		t.Fatalf("받은 스트림이 %v 로 바뀌었다 — 새 슬라이스에 담는다", events)
	}
	// 버린 것이 없어도 새 슬라이스다 — 결과를 고쳐도 받은 스트림은 그대로여야 한다.
	distinct := []int{1, 2, 3}
	survivors := lru.DeduplicateStream(3, distinct)
	for position := range survivors {
		survivors[position] = -1
	}
	if !slices.Equal(distinct, []int{1, 2, 3}) {
		t.Fatalf("돌려받은 결과를 고쳤더니 받은 스트림이 %v 로 바뀌었다 — 버린 것이 없어도 새 슬라이스를 돌려준다", distinct)
	}
}
