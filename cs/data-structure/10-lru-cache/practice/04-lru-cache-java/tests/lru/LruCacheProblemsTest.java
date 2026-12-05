package lru;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/** 캐시를 쓰는 쪽(lru/LruCacheProblems.java) — 적중률 시뮬레이션과 "최근 capacity 개" 기준 중복 제거. */
@Timeout(value = 5, threadMode = Timeout.ThreadMode.SEPARATE_THREAD)
class LruCacheProblemsTest {

    static final double TOLERANCE = 1e-9;

    /** 0, 1, …, width-1 을 차례로 돌아 length 개. */
    static List<Integer> scan(int width, int length) {
        List<Integer> accesses = new ArrayList<>(length);
        for (int position = 0; position < length; position++) {
            accesses.add(position % width);
        }
        return accesses;
    }

    // --- hitRatio ----------------------------------------------------------------------------------

    @Test
    void hitRatioOfTheTracedExample() {
        // 용량 2 에 1, 2, 1, 3, 1, 2 — 세 번째 접근(1)과 다섯 번째 접근(1)만 적중한다.
        assertEquals(2.0 / 6, LruCacheProblems.hitRatio(2, List.of(1, 2, 1, 3, 1, 2)), TOLERANCE);
    }

    @Test
    void hitRatioIsNotIntegerDivision() {
        double ratio = LruCacheProblems.hitRatio(2, List.of(1, 2, 1, 3, 1, 2));
        assertTrue(0.0 < ratio && ratio < 1.0,
                "적중률이 " + ratio + " 다 — 0 이나 1 이면 정수로 나눈 것이다(hits / 전체 를 나누기 전에 double 로)");
    }

    @Test
    void hitRatioOfNoAccessesIsZero() {
        assertEquals(0.0, LruCacheProblems.hitRatio(3, List.of()), "빈 접근의 적중률은 0.0 이다(0 으로 나누면 NaN)");
    }

    @Test
    void hitRatioOfOneKeyRepeated() {
        assertEquals(3.0 / 4, LruCacheProblems.hitRatio(1, List.of(7, 7, 7, 7)), TOLERANCE, "처음 한 번만 못 찾는다");
    }

    @Test
    void sequentialScanOneWiderThanCapacityNeverHits() {
        // 서로 다른 키 4 개를 용량 3 에 돌아가며 찍으면, 가장 오래 안 쓴 것이 곧 바로 다음에 쓸 것이다.
        // 버그가 아니라 LRU 의 가정(최근 쓴 것을 또 쓴다)이 반대로 틀린 경우다.
        assertEquals(0.0, LruCacheProblems.hitRatio(3, scan(4, 400)), "순차 스캔에서 LRU 는 한 번도 맞히지 못해야 한다");
    }

    @Test
    void oneMoreSlotTurnsTheScanIntoAlmostAllHits() {
        // 같은 입력에 용량을 하나만 늘리면 첫 네 번만 못 찾는다 — 0% 와 99% 사이의 절벽.
        assertEquals(396.0 / 400, LruCacheProblems.hitRatio(4, scan(4, 400)), TOLERANCE);
    }

    // --- deduplicateStream ----------------------------------------------------------------------------

    @Test
    void deduplicateKeepsFirstSightingsWithinTheRecentWindow() {
        // get 이 다시 본 1 을 최근으로 올리므로, 1 은 창에 남고 2 가 먼저 밀려난다.
        // containsKey 로 판정하면 1 이 밀려나 [1, 2, 3, 4, 1, 2] 가 나온다.
        List<Integer> survivors = LruCacheProblems.deduplicateStream(3, List.of(1, 2, 3, 1, 4, 1, 2));
        assertEquals(List.of(1, 2, 3, 4, 2), survivors,
                "[1, 2, 3, 4, 1, 2] 라면 다시 본 것을 최근으로 갱신하지 않은 것이다(containsKey 가 아니라 get)");
    }

    @Test
    void windowHoldsDistinctItemsNotTheLastStreamPositions() {
        // 창은 "서로 다른 항목 capacity 개"다 — 스트림의 마지막 capacity 칸이 아니다.
        // 용량 2 에 1, 2, 2, 2, 1: LRU 창은 [1] → [1, 2] → (2 다시 봄) → (2 다시 봄) → 1 은 아직 창 안이라 버린다 → [1, 2].
        // 마지막 2 칸을 창으로 삼으면 1 을 볼 때 창이 [2, 2] 라 1 이 살아남아 [1, 2, 1] 이 된다.
        List<Integer> survivors = LruCacheProblems.deduplicateStream(2, List.of(1, 2, 2, 2, 1));
        assertEquals(List.of(1, 2), survivors,
                "[1, 2, 1] 이라면 창을 스트림의 마지막 capacity 칸으로 잡은 것이다 — 창은 서로 다른 항목 capacity 개(LruCache)다");
    }

    @Test
    void narrowWindowMissesOlderDuplicates() {
        assertEquals(List.of(1, 2, 1, 2), LruCacheProblems.deduplicateStream(1, List.of(1, 2, 1, 2)), "용량 1 은 바로 앞의 것만 기억한다");
        assertEquals(List.of(1, 2), LruCacheProblems.deduplicateStream(4, List.of(1, 2, 1, 2)), "창이 넉넉하면 전부 잡는다");
    }

    @Test
    void cycleWiderThanWindowCatchesNothing() {
        // 용량 2 에 서로 다른 키 3 개가 돈다. 다시 볼 때마다 이미 밀려나 있다 — 순차 스캔 0% 와 같은 현상.
        assertEquals(List.of(1, 2, 3, 1, 2, 3), LruCacheProblems.deduplicateStream(2, List.of(1, 2, 3, 1, 2, 3)));
    }

    @Test
    void deduplicateOfEmptyStreamIsEmpty() {
        assertEquals(List.of(), LruCacheProblems.deduplicateStream(3, List.of()));
    }

    @Test
    void deduplicateKeepsOrderAndAcceptsAnyItemType() {
        List<String> events = List.of("login", "click", "login", "click", "logout", "login");
        assertEquals(List.of("login", "click", "logout", "login"), LruCacheProblems.deduplicateStream(2, events));
    }
}
