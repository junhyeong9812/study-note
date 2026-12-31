//! 캐시를 쓰는 쪽(src/problems.rs) — 적중률과 "최근에 본 서로 다른 capacity 개" 기준 중복 제거.

use lru::{deduplicate_stream, hit_ratio};

/// 0, 1, …, width-1 을 차례로 돌아 length 개.
fn scan(width: usize, length: usize) -> Vec<usize> {
    (0..length).map(|position| position % width).collect()
}

#[track_caller]
fn require_ratio(ratio: f64, expected: f64, why: &str) {
    assert!((ratio - expected).abs() <= 1e-9, "hit_ratio = {ratio}, 기대 {expected} — {why}"); // NaN 도 여기서 걸린다
}

// --- hit_ratio ---------------------------------------------------------------------------------

#[test]
fn hit_ratio_of_the_traced_example() {
    let why = "세 번째와 다섯 번째 접근(1)만 적중한다. 0 이면 정수로 나눈 것이다(나누기 전에 f64 로)";
    require_ratio(hit_ratio(2, &[1, 2, 1, 3, 1, 2]), 2.0 / 6.0, why);
}

#[test]
fn hit_ratio_of_no_accesses_is_zero() {
    let nothing: [u32; 0] = [];
    require_ratio(hit_ratio(3, &nothing), 0.0, "빈 접근의 적중률은 0 이다(0 으로 나누면 NaN)");
}

#[test]
fn hit_ratio_of_one_key_repeated() {
    require_ratio(hit_ratio(1, &["a", "a", "a", "a"]), 3.0 / 4.0, "처음 한 번만 못 찾는다");
}

#[test]
fn sequential_scan_one_wider_than_capacity_never_hits() {
    // 서로 다른 키 4 개를 용량 3 에 돌아가며 찍으면, 가장 오래 안 쓴 것이 곧 바로 다음에 쓸 것이다.
    // 버그가 아니라 LRU 의 가정(최근 쓴 것을 또 쓴다)이 반대로 틀린 경우다.
    require_ratio(hit_ratio(3, &scan(4, 400)), 0.0, "순차 스캔에서 LRU 는 한 번도 맞히지 못해야 한다");
}

#[test]
fn one_more_slot_turns_the_scan_into_almost_all_hits() {
    require_ratio(hit_ratio(4, &scan(4, 400)), 396.0 / 400.0, "용량을 하나만 늘리면 첫 네 번만 못 찾는다");
}

// --- deduplicate_stream --------------------------------------------------------------------------

#[test]
fn deduplicate_refreshes_what_it_sees_again() {
    // get 이 다시 본 1 을 최근으로 올리므로, 1 은 창에 남고 2 가 먼저 밀려난다.
    let survivors: Vec<u32> = deduplicate_stream(3, &[1, 2, 3, 1, 4, 1, 2]);
    assert_eq!(survivors, [1, 2, 3, 4, 2], "[1, 2, 3, 4, 1, 2] 라면 다시 본 것을 최근으로 갱신하지 않은 것이다(contains 가 아니라 get)");
}

#[test]
fn window_holds_distinct_items_not_the_last_stream_positions() {
    // 마지막 두 칸을 창으로 삼으면 끝의 1 을 볼 때 창이 [2, 2] 라 1 이 살아남는다.
    let survivors: Vec<u32> = deduplicate_stream(2, &[1, 2, 2, 2, 1]);
    assert_eq!(survivors, [1, 2], "[1, 2, 1] 이라면 창을 스트림의 마지막 capacity 칸으로 잡은 것이다 — 창은 서로 다른 항목 capacity 개다");
}

#[test]
fn narrow_window_misses_older_duplicates() {
    assert_eq!(deduplicate_stream(1, &[1, 2, 1, 2]), [1, 2, 1, 2], "용량 1 은 바로 앞의 것만 기억한다");
    assert_eq!(deduplicate_stream(4, &[1, 2, 1, 2]), [1, 2], "창이 넉넉하면 전부 잡는다");
}

#[test]
fn cycle_wider_than_window_catches_nothing() {
    assert_eq!(deduplicate_stream(2, &[1, 2, 3, 1, 2, 3]), [1, 2, 3, 1, 2, 3], "다시 볼 때마다 이미 밀려나 있다");
}

#[test]
fn deduplicate_keeps_order_and_accepts_any_item_type() {
    let events = ["login", "click", "login", "click", "logout", "login"].map(String::from);
    assert_eq!(deduplicate_stream(2, &events), ["login", "click", "logout", "login"]);
    let nothing: [String; 0] = [];
    assert!(deduplicate_stream(3, &nothing).is_empty(), "빈 스트림에서는 아무것도 나오지 않는다");
}
