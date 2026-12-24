#![allow(unused_variables)] // 다 채웠으면 이 줄을 지운다

use std::hash::Hash;

/// 접근 순서 `accesses` 를 용량 `capacity` 의 `Cache` 에 흘렸을 때의 적중률(0.0~1.0). 비었으면 0.0.
pub fn hit_ratio<K: Eq + Hash + Clone>(capacity: usize, accesses: &[K]) -> f64 {
    todo!()
}

/// 최근에 본 서로 다른 `capacity` 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다.
pub fn deduplicate_stream<T: Eq + Hash + Clone>(capacity: usize, stream: &[T]) -> Vec<T> {
    todo!()
}
