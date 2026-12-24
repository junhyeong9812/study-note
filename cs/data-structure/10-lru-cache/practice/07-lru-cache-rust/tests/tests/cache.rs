//! 캐시(src/cache.rs) — get 은 읽기가 아니다 · 축출은 맵과 줄 양쪽에서 · 용량만큼은 담긴다.
//! 맨 아래 대조 테스트는 같은 연산을 느리지만 뻔한 모형(SlowModel)에도 흘려 매번 결과를 견준다.

mod common;

use common::{Generator, Key, keys_in_order, require_steady_memory};
use lru::Cache;

/// 공개 꼴의 타입을 못 박는다 — 돌려주는 타입이 다르면 컴파일되지 않는다.
#[allow(dead_code)]
fn signatures() {
    let _: fn(usize) -> Cache<Key, u32> = Cache::new;
    let _: [fn(&Cache<Key, u32>) -> usize; 5] = [Cache::capacity, Cache::len, Cache::hits, Cache::misses, Cache::evictions];
    let _: for<'cache> fn(&'cache mut Cache<Key, u32>, &Key) -> Option<&'cache u32> = Cache::get;
    let _: fn(&mut Cache<Key, u32>, Key, u32) = Cache::put;
    let _: fn(&Cache<Key, u32>, &Key) -> bool = Cache::contains;
    let _: fn(&mut Cache<Key, u32>, &Key) -> Option<u32> = Cache::remove;
    let _: fn(&Cache<Key, u32>) -> Vec<Key> = Cache::keys_in_order;
}

/// `keys` 를 차례로 넣은 캐시 — 값은 키의 열 배.
fn filled(capacity: usize, keys: &[u32]) -> Cache<Key, u32> {
    let mut cache = Cache::new(capacity);
    for &key in keys {
        cache.put(Key(key), key * 10);
    }
    cache
}

#[track_caller]
fn require_keys<V>(cache: &Cache<Key, V>, expected: &[u32], why: &str) {
    assert_eq!(keys_in_order(cache), expected, "{why}");
    assert_eq!(cache.len(), expected.len(), "len 과 keys_in_order 의 길이는 언제나 같다");
}

/// (hits, misses, evictions)
fn statistics<V>(cache: &Cache<Key, V>) -> (usize, usize, usize) {
    (cache.hits(), cache.misses(), cache.evictions())
}

// --- 만들기 -----------------------------------------------------------------------------------

#[test]
#[should_panic(expected = "용량은 1 이상이어야 한다")]
fn capacity_zero_panics() {
    let _: Cache<Key, u32> = Cache::new(0);
}

#[test]
fn new_cache_is_empty() {
    let cache = filled(3, &[]);
    assert_eq!(cache.capacity(), 3);
    require_keys(&cache, &[], "새 캐시는 비어 있다");
    assert_eq!(statistics(&cache), (0, 0, 0), "새 캐시의 hits · misses · evictions 는 0 이다");
}

// --- 용량과 축출 -------------------------------------------------------------------------------

#[test]
fn fills_exactly_to_capacity_before_evicting() {
    // 용량 3 에 셋을 넣었을 때 벌써 하나를 버리면(부등호 하나 차이) 용량 3 짜리가 2 개만 담는다.
    let cache = filled(3, &[1, 2, 3]);
    require_keys(&cache, &[1, 2, 3], "용량만큼은 담겨야 한다");
    assert_eq!(cache.evictions(), 0, "자리가 있었는데 버렸다");
}

#[test]
fn new_key_into_a_full_cache_evicts_the_oldest() {
    let mut cache = filled(3, &[1, 2, 3]);
    cache.put(Key(4), 40);
    require_keys(&cache, &[2, 3, 4], "가장 오래 안 쓴 1 이 버려져야 한다");
    assert_eq!(cache.evictions(), 1);
    assert_eq!(cache.get(&Key(1)), None, "버린 키를 get 하면 없어야 한다");
    assert_eq!(cache.capacity(), 3, "용량은 바뀌지 않는다");
}

#[test]
fn capacity_one_keeps_only_the_last_key() {
    let mut cache = filled(1, &[1, 2, 3]);
    require_keys(&cache, &[3], "용량 1 은 마지막 것만 담는다");
    assert_eq!(cache.evictions(), 2);
    assert_eq!(cache.get(&Key(3)), Some(&30));
}

#[test]
fn eviction_removes_the_key_from_both_map_and_list() {
    // 줄에서만 떼면 맵에 유령이 남고(contains 가 참, 영영 축출되지 않음),
    // 맵에서만 지우면 keys_in_order 가 len 보다 길어진다. 매 put 마다 둘을 견준다.
    let mut cache = Cache::new(3);
    for key in 0..100 {
        cache.put(Key(key), key);
        assert_eq!(cache.len(), keys_in_order(&cache).len(), "len 과 줄의 길이가 어긋났다 (key={key})");
        assert!(cache.len() <= 3, "용량 3 을 넘었다: {} (key={key})", cache.len());
        if key >= 3 {
            assert!(!cache.contains(&Key(key - 3)), "버린 키 {} 가 아직 있다고 한다", key - 3);
        }
    }
    require_keys(&cache, &[97, 98, 99], "마지막 셋이 남는다");
    assert_eq!(cache.evictions(), 97);
}

// --- get 은 읽기가 아니다 --------------------------------------------------------------------------

#[test]
fn get_moves_the_key_to_most_recent() {
    let mut cache = filled(3, &[1, 2, 3]);
    assert_eq!(cache.get(&Key(1)), Some(&10));
    require_keys(&cache, &[2, 3, 1], "get 한 키가 맨 뒤(가장 최근)로 가야 한다");
    assert_eq!(cache.get(&Key(1)), Some(&10));
    require_keys(&cache, &[2, 3, 1], "이미 가장 최근인 키를 get 하면 차례는 그대로다");
}

#[test]
fn get_decides_who_is_evicted_next() {
    let mut cache = filled(3, &[1, 2, 3]);
    cache.get(&Key(1));
    cache.put(Key(4), 40);
    assert!(cache.contains(&Key(1)), "방금 get 한 1 이 버려졌다 — get 이 순서를 갱신하지 않는다");
    assert!(!cache.contains(&Key(2)), "2 가 남아 있다 — 가장 오래 안 쓴 것은 2 였다");
}

#[test]
fn get_of_missing_key_changes_nothing_but_misses() {
    let mut cache = filled(3, &[1, 2]);
    assert_eq!(cache.get(&Key(9)), None);
    require_keys(&cache, &[1, 2], "없는 키의 get 이 순서를 바꿨다");
    assert_eq!(statistics(&cache), (0, 1, 0), "못 찾은 것 하나만 센다");
}

#[test]
fn hits_and_misses_count_every_get() {
    let mut cache = filled(2, &[1, 2]);
    for key in [1, 8, 2, 1, 9, 9] {
        cache.get(&Key(key));
    }
    assert_eq!(statistics(&cache), (3, 3, 0), "1 · 2 · 1 을 찾고 8 · 9 · 9 를 못 찾았다");
}

#[test]
fn empty_looking_values_are_still_hits() {
    // None 이나 () 도 넣은 값이다. "없음"은 바깥쪽 None 하나로만 말한다.
    let mut cache: Cache<Key, Option<u32>> = Cache::new(2);
    cache.put(Key(1), None);
    assert_eq!(cache.get(&Key(1)), Some(&None));
    assert_eq!(cache.hits(), 1);
    assert_eq!(cache.remove(&Key(1)), Some(None));
    assert_eq!(cache.remove(&Key(1)), None);
    let mut seen: Cache<u32, ()> = Cache::new(2);
    seen.put(1, ());
    assert_eq!(seen.get(&1), Some(&()));
    assert_eq!(seen.get(&2), None);
    assert_eq!((seen.hits(), seen.misses()), (1, 1), "값이 () 여도 넣은 것은 찾은 것이다");
}

// --- contains 는 보기만 한다 ----------------------------------------------------------------------

#[test]
fn contains_changes_neither_order_nor_statistics() {
    let cache = filled(3, &[1, 2, 3]);
    assert!(cache.contains(&Key(1)));
    assert!(!cache.contains(&Key(9)));
    require_keys(&cache, &[1, 2, 3], "contains 가 순서를 바꿨다 — 봤다고 썼다고 치지 않는다");
    assert_eq!(statistics(&cache), (0, 0, 0), "contains 가 통계를 바꿨다");
}

// --- put 의 세 경우 ------------------------------------------------------------------------------

#[test]
fn put_existing_key_replaces_the_value_and_moves_it_to_most_recent() {
    let mut cache = filled(3, &[1, 2, 3]);
    cache.put(Key(1), 77);
    require_keys(&cache, &[2, 3, 1], "이미 있는 키를 put 하면 맨 뒤로 가고 항목 수는 그대로다");
    assert_eq!(statistics(&cache), (0, 0, 0), "이미 있는 키를 put 했는데 통계가 바뀌었다");
    assert_eq!(cache.get(&Key(1)), Some(&77), "값이 바뀌지 않았다");
}

#[test]
fn put_existing_key_into_a_full_cache_does_not_evict() {
    let mut cache = filled(2, &[1, 2]);
    cache.put(Key(1), 11);
    cache.put(Key(1), 12);
    require_keys(&cache, &[2, 1], "꽉 찼어도 있는 키의 put 은 버리지 않는다");
    assert_eq!(cache.evictions(), 0);
}

// --- remove 는 축출이 아니다 ----------------------------------------------------------------------

#[test]
fn remove_deletes_from_both_sides_and_is_not_an_eviction() {
    let mut cache = filled(3, &[1, 2, 3]);
    assert_eq!(cache.remove(&Key(2)), Some(20));
    require_keys(&cache, &[1, 3], "2 만 빠진다");
    assert!(!cache.contains(&Key(2)));
    assert_eq!(statistics(&cache), (0, 0, 0), "사용자가 지운 것을 셌다");
}

#[test]
fn remove_missing_key_returns_none() {
    let mut cache = filled(2, &[1]);
    assert_eq!(cache.remove(&Key(9)), None);
    require_keys(&cache, &[1], "없는 키의 remove 는 아무것도 바꾸지 않는다");
    assert_eq!(statistics(&cache), (0, 0, 0), "remove 는 통계를 바꾸지 않는다");
}

#[test]
fn remove_frees_a_place() {
    let mut cache = filled(2, &[1, 2]);
    cache.remove(&Key(1));
    cache.put(Key(3), 30);
    require_keys(&cache, &[2, 3], "자리가 비었는데 버렸다");
    assert_eq!(cache.evictions(), 0);
}

// --- 키의 규칙 -----------------------------------------------------------------------------------

#[test]
fn keys_are_compared_by_value() {
    // 따로 만든 String 도 글자가 같으면 같은 키다 — 맵이 Eq · Hash 로 가르기 때문이다.
    let mut cache: Cache<String, u32> = Cache::new(2);
    cache.put("page:/home".to_string(), 1);
    cache.put("page:/about".to_string(), 2);
    assert_eq!(cache.get(&["page:", "/home"].concat()), Some(&1));
    cache.put("page:/new".to_string(), 3);
    assert!(cache.contains(&"page:/home".to_string()), "같은 글자의 키로 get 했는데 그 키가 최근이 되지 않았다");
    assert!(!cache.contains(&"page:/about".to_string()));
}

// --- 메모리 --------------------------------------------------------------------------------------

#[test]
fn evicting_and_removing_do_not_pile_up_memory() {
    let mut cache: Cache<u32, [u8; 1024]> = Cache::new(4);
    require_steady_memory(40_000, |step| {
        cache.put(step, [1; 1024]); // 꽉 차 있으면 하나를 버린다
        if step % 3 == 0 {
            cache.remove(&step);
        }
    });
    assert!(cache.len() <= 4);
}

// --- 느린 모형과의 대조 -----------------------------------------------------------------------------

/// 같은 계약을 `Vec` 하나로 뻔하게 — 느리지만(O(n)) 틀리기 어려운 모형. 앞이 가장 오래된 것.
struct SlowModel {
    capacity: usize,
    entries: Vec<(u32, u32)>,
    statistics: (usize, usize, usize),
}

impl SlowModel {
    /// 그 키의 항목을 빼내어 값을 돌려준다.
    fn take(&mut self, key: u32) -> Option<u32> {
        let position = self.entries.iter().position(|entry| entry.0 == key)?;
        Some(self.entries.remove(position).1)
    }

    fn get(&mut self, key: u32) -> Option<u32> {
        let Some(value) = self.take(key) else {
            self.statistics.1 += 1;
            return None;
        };
        self.statistics.0 += 1;
        self.entries.push((key, value));
        Some(value)
    }

    fn put(&mut self, key: u32, value: u32) {
        if self.take(key).is_none() && self.entries.len() == self.capacity {
            self.entries.remove(0);
            self.statistics.2 += 1;
        }
        self.entries.push((key, value));
    }
}

fn require_same_as_slow_model(capacity: usize) {
    let mut generator = Generator::new(capacity as u64);
    let mut cache: Cache<Key, u32> = Cache::new(capacity);
    let mut model = SlowModel { capacity, entries: Vec::new(), statistics: (0, 0, 0) };
    for step in 0..3_000 {
        let key = generator.below(8);
        let choice = generator.below(6);
        let place = format!("용량 {capacity}, {step}번째 연산");
        match choice {
            0 | 1 => assert_eq!(cache.get(&Key(key)).copied(), model.get(key), "{place} get({key})"),
            2 | 3 => {
                cache.put(Key(key), step);
                model.put(key, step);
            }
            4 => assert_eq!(cache.remove(&Key(key)), model.take(key), "{place} remove({key})"),
            _ => {
                let expected = model.entries.iter().any(|entry| entry.0 == key);
                assert_eq!(cache.contains(&Key(key)), expected, "{place} contains({key})");
            }
        }
        let expected: Vec<u32> = model.entries.iter().map(|entry| entry.0).collect();
        require_keys(&cache, &expected, &format!("{place} 뒤의 차례(연산 {choice}, 키 {key})"));
        assert_eq!(statistics(&cache), model.statistics, "{place} 뒤의 (hits, misses, evictions)");
    }
}

#[test]
fn matches_the_slow_model_at_capacity_one() {
    require_same_as_slow_model(1);
}

#[test]
fn matches_the_slow_model_at_capacity_two() {
    require_same_as_slow_model(2);
}

#[test]
fn matches_the_slow_model_at_capacity_five() {
    require_same_as_slow_model(5);
}
