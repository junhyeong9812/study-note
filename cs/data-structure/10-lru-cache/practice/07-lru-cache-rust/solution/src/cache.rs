use std::collections::HashMap;
use std::hash::Hash;

use crate::list::{SlotId, SlotList};

/// LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다.
///
/// 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
/// 맵의 값은 값(`V`)이 아니라 칸의 번호다 — 키로 번호를 O(1) 에 쥐면 줄에서 빼고 옮기는 것도 O(1) 이다.
/// 불변식: 맵에 있는 키의 집합과 줄에 있는 키의 집합이 정확히 같다.
pub struct Cache<K, V> {
    capacity: usize,
    index: HashMap<K, SlotId>,
    /// 축출할 때 줄에서 고른 것을 맵에서도 지우려면 키를 알아야 한다. 그래서 줄이 키도 든다.
    order: SlotList<(K, V)>,
    hits: usize,
    misses: usize,
    evictions: usize,
}

impl<K: Eq + Hash + Clone, V> Cache<K, V> {
    /// 용량이 `capacity` 인 빈 캐시. 0 이면 "용량은 1 이상이어야 한다" 로 패닉한다.
    pub fn new(capacity: usize) -> Self {
        assert!(capacity > 0, "용량은 1 이상이어야 한다");
        Cache { capacity, index: HashMap::new(), order: SlotList::new(), hits: 0, misses: 0, evictions: 0 }
    }

    /// 만들 때 정한 용량. 바뀌지 않는다.
    pub fn capacity(&self) -> usize {
        self.capacity
    }

    /// 지금 든 항목의 수.
    pub fn len(&self) -> usize {
        self.index.len()
    }

    /// `get` 이 값을 찾은 횟수.
    pub fn hits(&self) -> usize {
        self.hits
    }

    /// `get` 이 값을 못 찾은 횟수.
    pub fn misses(&self) -> usize {
        self.misses
    }

    /// 자리를 만들려고 캐시가 스스로 버린 횟수. `remove` 로 지운 것은 세지 않는다.
    pub fn evictions(&self) -> usize {
        self.evictions
    }

    /// `key` 의 값. 없으면 `None`.
    ///
    /// 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다. 그래서 `&mut self` 다.
    pub fn get(&mut self, key: &K) -> Option<&V> {
        // 번호는 Copy 라서 꺼내 두면 맵의 빌림이 여기서 끝난다 — 아래에서 줄을 고칠 수 있다.
        let Some(&id) = self.index.get(key) else {
            self.misses += 1;
            return None;
        };
        self.hits += 1;
        // LRU 의 정의가 "최근에 쓴 것을 남긴다"이므로, 썼다는 것을 줄의 자리로 기록한다.
        self.order.move_to_newest(id);
        self.order.get(id).map(|(_, value)| value)
    }

    /// `key` 에 `value` 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
    ///
    /// 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 버리고 넣는다.
    pub fn put(&mut self, key: K, value: V) {
        if let Some(&id) = self.index.get(&key) {
            // 경우 1 — 있는 키: 값만 바꾸고 가장 최근으로. 축출도 통계 변화도 없다.
            if let Some(entry) = self.order.get_mut(id) {
                entry.1 = value;
            }
            self.order.move_to_newest(id);
            return;
        }
        if self.index.len() == self.capacity {
            // 경우 3 — 새 키, 꽉 참: 넣기 "전에" 버린다(넣고 나서 버리면 한순간 용량 + 1 개가 된다).
            // 넣기 전에 세므로 == 가 맞다. 넣은 뒤에 세는 쪽이라면 > 가 맞다 — 세는 시점이 부호를 정한다.
            self.evict_oldest();
        }
        // 경우 2 — 새 키, 자리 있음: 줄에 넣고 받은 번호를 맵에 적는다.
        let id = self.order.push_newest((key.clone(), value));
        self.index.insert(key, id);
    }

    /// `key` 가 있는가. 순서도 통계도 바꾸지 않는다 — 봤다고 "썼다"고 치지 않는다.
    pub fn contains(&self, key: &K) -> bool {
        self.index.contains_key(key)
    }

    /// `key` 를 지우고 그 값을 돌려준다. 없으면 `None`. 축출이 아니므로 `evictions` 를 세지 않는다.
    pub fn remove(&mut self, key: &K) -> Option<V> {
        let id = self.index.remove(key)?;
        self.order.remove(id).map(|(_, value)| value)
    }

    /// 키를 오래된 것부터 최근 것까지 담은 `Vec` — 앞에서부터 곧 버려질 차례다.
    pub fn keys_in_order(&self) -> Vec<K> {
        self.order.iter().map(|(key, _)| key.clone()).collect()
    }

    fn evict_oldest(&mut self) {
        // 맵과 줄 양쪽에서 지운다. 줄에서만 떼면 맵에 유령이 남아 영영 축출되지 않고,
        // 맵에서만 지우면 다음 축출이 이미 지운 것을 또 골라 용량을 넘는다. 어느 쪽도 오류 없이 조용히 어긋난다.
        let oldest = self.order.oldest().expect("꽉 찬 캐시의 줄은 비지 않는다");
        if let Some((key, _)) = self.order.remove(oldest) {
            self.index.remove(&key);
        }
        self.evictions += 1;
    }
}
