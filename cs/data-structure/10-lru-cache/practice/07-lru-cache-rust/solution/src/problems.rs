use std::hash::Hash;

use crate::cache::Cache;

/// 접근 순서 `accesses` 를 용량 `capacity` 의 `Cache` 에 흘렸을 때의 적중률(0.0~1.0). 비었으면 0.0.
pub fn hit_ratio<K: Eq + Hash + Clone>(capacity: usize, accesses: &[K]) -> f64 {
    if accesses.is_empty() {
        return 0.0;
    }
    // 값은 쓰지 않는다 — 이 캐시는 "봤다/안 봤다"만 기억한다.
    let mut cache = Cache::new(capacity);
    for key in accesses {
        // 캐시를 쓰는 코드의 기본 모양: get 이 못 찾으면 put 한다.
        // 이미 있으면 get 이 순서를 이미 갱신했으므로 더 할 일이 없다.
        if cache.get(key).is_none() {
            cache.put(key.clone(), ());
        }
    }
    // 적중 판정은 캐시의 일이다. 밖에서 따로 세면 규칙이 두 곳에 생긴다 — 캐시가 센 hits 를 읽는다.
    // 나누기 전에 f64 로 바꾼다. 나눈 뒤에 바꾸면 정수 나눗셈이라 적중률이 100% 가 아닌 한 0 이 된다.
    cache.hits() as f64 / accesses.len() as f64
}

/// 최근에 본 서로 다른 `capacity` 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다.
pub fn deduplicate_stream<T: Eq + Hash + Clone>(capacity: usize, stream: &[T]) -> Vec<T> {
    let mut seen = Cache::new(capacity);
    let mut survivors = Vec::new();
    for item in stream {
        // contains 가 아니라 get 이다. 다시 본 것은 "최근에 봤다"로 갱신되어야 창의 뜻이
        // "최근에 본 capacity 개"가 된다. contains 를 쓰면 "최근에 넣은 capacity 개"로 바뀐다.
        if seen.get(item).is_none() {
            survivors.push(item.clone());
            seen.put(item.clone(), ());
        }
    }
    survivors
}
