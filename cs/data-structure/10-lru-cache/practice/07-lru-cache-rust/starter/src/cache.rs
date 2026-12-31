#![allow(dead_code, unused_variables)] // 다 채웠으면 이 줄을 지운다 — 컴파일러의 경고가 도움이 된다

use std::hash::Hash;

/// LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다.
///
/// 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
/// 필드에 맵(`HashMap<K, SlotId>`) 하나와 줄(`SlotList<(K, V)>`) 하나를 둔다.
pub struct Cache<K, V> {
    // 필드는 직접 정한다. (K · V 를 쓰는 필드가 없으면 컴파일되지 않아 두는 자리다)
    placeholder: Option<(K, V)>,
}

impl<K: Eq + Hash + Clone, V> Cache<K, V> {
    /// 용량이 `capacity` 인 빈 캐시. 0 이면 "용량은 1 이상이어야 한다" 로 패닉한다.
    pub fn new(capacity: usize) -> Self {
        todo!()
    }

    /// 만들 때 정한 용량. 바뀌지 않는다.
    pub fn capacity(&self) -> usize {
        todo!()
    }

    /// 지금 든 항목의 수.
    pub fn len(&self) -> usize {
        todo!()
    }

    /// `get` 이 값을 찾은 횟수.
    pub fn hits(&self) -> usize {
        todo!()
    }

    /// `get` 이 값을 못 찾은 횟수.
    pub fn misses(&self) -> usize {
        todo!()
    }

    /// 자리를 만들려고 캐시가 스스로 버린 횟수. `remove` 로 지운 것은 세지 않는다.
    pub fn evictions(&self) -> usize {
        todo!()
    }

    /// `key` 의 값. 없으면 `None`.
    ///
    /// 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다. 그래서 `&mut self` 다.
    pub fn get(&mut self, key: &K) -> Option<&V> {
        todo!()
    }

    /// `key` 에 `value` 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
    ///
    /// 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 버리고 넣는다.
    pub fn put(&mut self, key: K, value: V) {
        todo!()
    }

    /// `key` 가 있는가. 순서도 통계도 바꾸지 않는다.
    pub fn contains(&self, key: &K) -> bool {
        todo!()
    }

    /// `key` 를 지우고 그 값을 돌려준다. 없으면 `None`. 축출이 아니므로 `evictions` 를 세지 않는다.
    pub fn remove(&mut self, key: &K) -> Option<V> {
        todo!()
    }

    /// 키를 오래된 것부터 최근 것까지 담은 `Vec` — 앞에서부터 곧 버려질 차례다.
    pub fn keys_in_order(&self) -> Vec<K> {
        todo!()
    }
}
