//! 연산마다 O(1) 인가 — 큰 줄과 캐시에 많은 연산을 시간 상한 안에.
//!
//! O(1) 풀이는 상한의 몇십 분의 일 안에 끝난다. 한 연산이라도 항목 수에 비례하면(줄을 훑어 키를 찾기 · `VecDeque` 에서 지우기 ·
//! 가장 오래된 것을 전부 훑어 고르기) 연산마다 수만 칸을 보게 되어 상한을 넘는다. 단계마다 따로 상한을 두고 연산 100번마다
//! 시간을 재어 넘는 자리에서 멈춘다 — 느린 풀이가 실행 전체의 상한을 다 쓰면 테스트마다의 결과가 하나도 남지 않는다.

mod common;

use std::sync::mpsc::{self, RecvTimeoutError};
use std::thread;
use std::time::{Duration, Instant};

use common::Generator;
use lru::{Cache, SlotList, hit_ratio};

const CAPACITY: u32 = 50_000;
const OPERATIONS: u32 = 200_000;
const ROUNDS: u32 = 100_000; // 한 바퀴 = 연산 하나에서 셋
const CHECK_EVERY: u32 = 100;
const STAGE_BUDGET: Duration = Duration::from_secs(2);

/// `operation` 을 `count` 번 부르며 시간을 재고, 상한을 넘으면 그 자리에서 실패시킨다.
#[track_caller]
fn run_stage(what: &str, count: u32, mut operation: impl FnMut(u32)) {
    let started = Instant::now();
    for step in 0..count {
        operation(step);
        if step % CHECK_EVERY == 0 || step == count - 1 {
            let elapsed = started.elapsed();
            assert!(
                elapsed <= STAGE_BUDGET,
                "{what}: {count}번 가운데 {}번째에서 이미 {:.1}초 — 상한 {}초. 항목 수에 비례하는 연산이 섞였다(O(1) 이 아니다)",
                step + 1,
                elapsed.as_secs_f64(),
                STAGE_BUDGET.as_secs()
            );
        }
    }
}

fn filled_cache() -> Cache<u32, u32> {
    let mut cache = Cache::new(CAPACITY as usize);
    run_stage("빈 캐시를 put 으로 채우기", CAPACITY, |key| cache.put(key, key));
    cache
}

#[test]
fn list_operations_stay_constant_time() {
    let mut generator = Generator::new(1);
    let mut list = SlotList::new();
    let mut ids = Vec::new();
    run_stage("빈 줄을 push_newest 로 채우기", CAPACITY, |item| ids.push(list.push_newest(item)));
    run_stage("긴 줄에서 move_to_newest", ROUNDS, |_| {
        list.move_to_newest(ids[generator.below(CAPACITY) as usize]);
    });
    run_stage("긴 줄에서 remove · push_newest", ROUNDS, |_| {
        let position = generator.below(CAPACITY) as usize;
        let item = list.remove(ids[position]).expect("줄에 있는 칸이다");
        ids[position] = list.push_newest(item);
    });
    run_stage("긴 줄에서 oldest · get · get_mut", ROUNDS, |_| {
        let oldest = list.oldest().expect("줄이 비지 않았다");
        assert!(list.get(oldest).is_some() && list.get_mut(ids[generator.below(CAPACITY) as usize]).is_some());
    });
    run_stage("긴 줄에서 iter 의 첫 걸음 — 미리 모아 두면 여기서 걸린다", ROUNDS, |_| {
        assert!(list.iter().next().is_some());
    });
}

#[test]
fn walking_the_whole_list_is_linear() {
    let mut list = SlotList::new();
    run_stage("빈 줄을 push_newest 로 채우기", CAPACITY, |item| {
        list.push_newest(item);
    });
    let mut items = list.iter();
    run_stage("긴 줄을 iter 로 끝까지 — 걸음마다 처음부터 다시 세면 여기서 걸린다", 4 * CAPACITY, |step| {
        let expected = step % CAPACITY;
        if expected == 0 {
            items = list.iter(); // 네 번 훑는다
        }
        assert_eq!(items.next(), Some(&expected), "iter 가 준 차례가 다르다");
    });
    assert_eq!(items.next(), None, "넣은 것보다 많이 준다");
}

#[test]
fn get_and_put_stay_constant_time() {
    let mut generator = Generator::new(2);
    let mut cache = filled_cache();
    run_stage("꽉 찬 캐시에 get, 못 찾으면 put", OPERATIONS, |_| {
        let key = generator.below(2 * CAPACITY); // 절반쯤은 적중, 절반쯤은 미스 뒤 축출
        if cache.get(&key).is_none() {
            cache.put(key, key);
        }
    });
    assert_eq!(cache.len(), CAPACITY as usize);
    assert_eq!(cache.hits() + cache.misses(), OPERATIONS as usize);
    assert_eq!(cache.misses(), cache.evictions(), "꽉 찬 캐시에서는 미스마다 하나씩 버렸어야 한다");
}

#[test]
fn put_existing_key_stays_constant_time() {
    // 값을 바꾸고 맨 뒤로 옮기는 갈래. 키를 찾으려고 줄을 훑으면 여기서 걸린다.
    let mut generator = Generator::new(3);
    let mut cache = filled_cache();
    run_stage("꽉 찬 캐시에 있는 키를 다시 put", OPERATIONS, |step| cache.put(generator.below(CAPACITY), step));
    assert_eq!((cache.len(), cache.evictions()), (CAPACITY as usize, 0), "있는 키를 덮어썼을 뿐이다");
}

#[test]
fn contains_remove_and_len_stay_constant_time() {
    let mut generator = Generator::new(4);
    let mut cache = filled_cache();
    run_stage("꽉 찬 캐시에 있는 키의 contains · remove · put", ROUNDS, |_| {
        let key = generator.below(CAPACITY);
        assert!(cache.contains(&key), "넣어 둔 키 {key} 가 없다고 한다");
        assert_eq!(cache.remove(&key), Some(key));
        cache.put(key, key); // 지운 자리를 다시 채운다 — 꽉 찬 상태를 유지한다
    });
    // 맵에 없을 때 줄을 훑어 한 번 더 찾으면 여기서 걸린다.
    run_stage("꽉 찬 캐시에 없는 키의 contains · remove", ROUNDS, |_| {
        let key = CAPACITY + generator.below(CAPACITY);
        assert!(!cache.contains(&key), "넣지 않은 키 {key} 가 있다고 한다");
        assert_eq!(cache.remove(&key), None);
    });
    // 줄을 세어 크기를 알면 여기서 걸린다.
    run_stage("꽉 찬 캐시의 len", ROUNDS, |_| assert_eq!(cache.len(), CAPACITY as usize));
    assert_eq!(cache.evictions(), 0, "지운 자리를 다시 채웠을 뿐이다");
}

#[test]
fn hit_ratio_over_a_long_random_trace() {
    let mut generator = Generator::new(5);
    let accesses: Vec<u32> = (0..OPERATIONS).map(|_| generator.below(5 * CAPACITY)).collect();
    // 한 번의 부름이라 중간에 시계를 볼 수 없다 — 따로 돌려 두고 상한까지만 기다린다. 판정은 스레드 안에서 잰 시간으로 한다.
    let (sender, receiver) = mpsc::channel();
    let worker = thread::spawn(move || {
        let started = Instant::now();
        let ratio = hit_ratio(CAPACITY as usize, &accesses);
        let _ = sender.send((ratio, started.elapsed()));
    });
    let (ratio, elapsed) = match receiver.recv_timeout(STAGE_BUDGET) {
        Ok(finished) => finished,
        Err(RecvTimeoutError::Disconnected) => {
            // 보내지 못하고 끝났다 — hit_ratio 가 패닉했다. 그 패닉을 이 테스트의 실패로 잇는다.
            std::panic::resume_unwind(worker.join().expect_err("패닉한 스레드다"));
        }
        // 기다림이 끝난 바로 그때 답이 왔을 수 있다 — 이미 끝난 답을 떨어뜨리지 않게 한 번 더 본다.
        Err(RecvTimeoutError::Timeout) => receiver.try_recv().unwrap_or_else(|_| {
            panic!("접근 {OPERATIONS}번의 hit_ratio 가 {}초 안에 끝나지 않았다 — 항목 수에 비례하는 연산이 섞였다", STAGE_BUDGET.as_secs())
        }),
    };
    assert!(elapsed <= STAGE_BUDGET, "접근 {OPERATIONS}번의 hit_ratio 에 {:.1}초 — 상한 {}초", elapsed.as_secs_f64(), STAGE_BUDGET.as_secs());
    assert!((0.1..0.25).contains(&ratio), "hit_ratio = {ratio} — 키 250,000개 · 용량 50,000 이면 0.2 에 조금 못 미친다");
}
