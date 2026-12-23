package lru_test

import (
	"math/rand/v2"
	"testing"
	"time"

	"lru"
)

// Get · Put(새 키 · 있는 키) · Contains · Remove(있는 키 · 없는 키) · Len · 축출이 O(1) 인가 — 큰 캐시에 많은 연산을 시간 상한 안에.
//
// O(1) 풀이는 상한의 몇십 분의 일 안에 끝난다. 한 연산이라도 항목 수에 비례하면(줄을 훑어 키를 찾기 · 슬라이스에서 지우기 ·
// 가장 오래된 것을 전부 훑어 고르기) 연산마다 수만 칸을 보게 되어 상한을 넘는다. 단계마다 따로 상한을 두고 연산 1,000번마다
// 시간을 재어 넘는 자리에서 멈춘다 — go test 에는 테스트마다의 시간 상한이 없어, 느린 풀이가 끝까지 돌면 실행 전체의 상한을
// 넘겨 테스트마다의 결과가 하나도 남지 않는다.

const (
	speedCapacity   = 50_000
	speedOperations = 200_000
	speedRounds     = 100_000 // 한 바퀴 = 연산 하나에서 셋
	checkEvery      = 1_000
	stageBudget     = 2 * time.Second
)

// runStage 는 operation 을 count 번 부르며 연산 1,000번마다 시간을 재고, 상한을 넘으면 그 자리에서 실패시킨다.
func runStage(t *testing.T, what string, count int, operation func(step int)) {
	t.Helper()
	started := time.Now()
	for step := range count {
		operation(step)
		if step%checkEvery == 0 || step == count-1 {
			if elapsed := time.Since(started); elapsed > stageBudget {
				t.Fatalf("%s: %d번 가운데 %d번째에서 이미 %.1f초 — 상한 %.0f초. 항목 수에 비례하는 연산이 섞였다(O(1) 이 아니다)",
					what, count, step+1, elapsed.Seconds(), stageBudget.Seconds())
			}
		}
	}
}

func fillForSpeed(t *testing.T) *lru.Cache[int, int] {
	t.Helper()
	cache := lru.New[int, int](speedCapacity)
	runStage(t, "빈 캐시를 Put 으로 채우기", speedCapacity, func(step int) { cache.Put(step, step) })
	return cache
}

func TestGetAndPutOnAFullCacheStayConstantTime(t *testing.T) {
	defer failOnPanic(t)
	generator := rand.New(rand.NewPCG(20261223, 1)) // 씨앗을 고정한다
	cache := fillForSpeed(t)
	runStage(t, "꽉 찬 캐시에 Get, 못 찾으면 Put", speedOperations, func(int) {
		key := generator.IntN(2 * speedCapacity) // 절반쯤은 적중, 절반쯤은 미스 뒤 축출
		if _, found := cache.Get(key); !found {
			cache.Put(key, key)
		}
	})
	if cache.Len() != speedCapacity || cache.Hits()+cache.Misses() != speedOperations || cache.Misses() != cache.Evictions() {
		t.Fatalf("Len = %d · 통계 = %+v — 꽉 찬 캐시에서는 미스마다 하나씩 버렸어야 한다", cache.Len(), statisticsOf(cache))
	}
}

func TestPutExistingKeyStaysConstantTime(t *testing.T) {
	defer failOnPanic(t)
	// 값을 바꾸고 맨 뒤로 옮기는 갈래. 키를 찾으려고 줄을 훑으면 여기서 걸린다.
	generator := rand.New(rand.NewPCG(20261223, 2))
	cache := fillForSpeed(t)
	runStage(t, "꽉 찬 캐시에 있는 키를 다시 Put", speedOperations, func(step int) {
		cache.Put(generator.IntN(speedCapacity), step)
	})
	if cache.Len() != speedCapacity || cache.Evictions() != 0 {
		t.Fatalf("Len = %d · Evictions = %d — 있는 키를 덮어썼을 뿐이다", cache.Len(), cache.Evictions())
	}
}

func TestContainsRemoveAndLenStayConstantTime(t *testing.T) {
	defer failOnPanic(t)
	generator := rand.New(rand.NewPCG(20261223, 3))
	cache := fillForSpeed(t)
	runStage(t, "꽉 찬 캐시에 있는 키의 Contains · Remove · Put", speedRounds, func(int) {
		key := generator.IntN(speedCapacity)
		if !cache.Contains(key) {
			t.Fatalf("넣어 둔 키 %d 가 없다고 한다", key)
		}
		if value, found := cache.Remove(key); !found || value != key {
			t.Fatalf("Remove(%d) = (%d, %t), 기대 (%d, true)", key, value, found, key)
		}
		cache.Put(key, key) // 지운 자리를 다시 채운다 — 꽉 찬 상태를 유지한다
	})
	// 맵에 없을 때 줄을 훑어 한 번 더 찾으면 여기서 걸린다.
	runStage(t, "꽉 찬 캐시에 없는 키의 Contains · Remove", speedRounds, func(int) {
		key := speedCapacity + generator.IntN(speedCapacity) // 0 ~ speedCapacity-1 만 들어 있다
		if cache.Contains(key) {
			t.Fatalf("넣지 않은 키 %d 가 있다고 한다", key)
		}
		if _, found := cache.Remove(key); found {
			t.Fatalf("넣지 않은 키 %d 를 지웠다고 한다", key)
		}
	})
	// 줄을 세어 크기를 알면 여기서 걸린다.
	runStage(t, "꽉 찬 캐시의 Len", speedRounds, func(int) {
		if length := cache.Len(); length != speedCapacity {
			t.Fatalf("Len() = %d, 기대 %d — 지운 자리를 다시 채웠을 뿐이다", length, speedCapacity)
		}
	})
	if cache.Evictions() != 0 {
		t.Fatalf("Evictions = %d, 기대 0 — 지운 자리를 다시 채웠을 뿐이다", cache.Evictions())
	}
}

func TestHitRatioOverALongRandomTrace(t *testing.T) {
	defer failOnPanic(t)
	generator := rand.New(rand.NewPCG(20261223, 4))
	accesses := make([]int, speedOperations)
	for position := range accesses {
		accesses[position] = generator.IntN(5 * speedCapacity)
	}
	// 한 번의 부름이라 중간에 시계를 볼 수 없다 — 따로 돌려 두고 상한까지만 기다린다. 판정은 고루틴 안에서 잰 시간으로 한다.
	type outcome struct {
		ratio      float64
		elapsed    time.Duration
		panicError string // 패닉의 글과 난 줄, 없으면 빈 글
	}
	finished := make(chan outcome, 1)
	go func() {
		var result outcome
		started := time.Now()
		defer func() {
			if reason := recover(); reason != nil {
				result.panicError = panicText(reason)
			}
			finished <- result
		}()
		result.ratio = lru.HitRatio(speedCapacity, accesses)
		result.elapsed = time.Since(started)
	}()
	var result outcome
	select {
	case result = <-finished:
	case <-time.After(stageBudget):
		// 결과와 타이머가 함께 준비되면 select 는 아무 쪽이나 고른다 — 이미 끝난 답을 떨어뜨리지 않게 한 번 더 본다.
		select {
		case result = <-finished:
		default:
			t.Fatalf("접근 %d번의 HitRatio 가 %.0f초 안에 끝나지 않았다 — 항목 수에 비례하는 연산이 섞였다", len(accesses), stageBudget.Seconds())
		}
	}
	if result.panicError != "" {
		t.Fatal(result.panicError)
	}
	if result.elapsed > stageBudget {
		t.Fatalf("접근 %d번의 HitRatio 에 %.1f초 — 상한 %.0f초. 항목 수에 비례하는 연산이 섞였다", len(accesses), result.elapsed.Seconds(), stageBudget.Seconds())
	}
	if result.ratio < 0.1 || result.ratio > 0.25 {
		t.Fatalf("HitRatio = %v — 키 250,000개 · 용량 50,000 이면 0.2 에 조금 못 미친다", result.ratio)
	}
}
