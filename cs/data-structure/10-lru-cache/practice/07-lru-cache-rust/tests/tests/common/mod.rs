//! 여러 테스트 파일이 함께 쓰는 도우미. `tests/common.rs` 로 두면 이것도 테스트 파일로 돌아서 폴더에 둔다.
#![allow(dead_code)] // 테스트 파일마다 따로 컴파일되어, 그 파일이 쓰지 않는 도우미가 늘 있다

use std::cell::Cell;

use lru::Cache;

/// 줄을 훑는 칸 수의 상한 — 고리를 끊는 데만 쓴다. 줄의 길이는 판정하지 않으므로 넉넉하게 둔다.
pub const WALK_LIMIT: usize = 100_000;

thread_local! {
    static KEY_CLONES: Cell<usize> = const { Cell::new(0) };
}

/// 복사된 횟수를 세는 키.
///
/// `keys_in_order` 는 키를 하나씩 복사해 담으므로, 줄에 고리가 있으면 복사가 끝나지 않는다. 그대로 두면 `Vec` 이 끝없이 늘어
/// 메모리 상한에 걸리고 다른 테스트의 결과까지 모두 사라진다. 상한에서 패닉해 그 테스트만의 실패로 만든다.
#[derive(Debug, PartialEq, Eq, Hash)]
pub struct Key(pub u32);

impl Clone for Key {
    fn clone(&self) -> Self {
        let clones = KEY_CLONES.get() + 1;
        KEY_CLONES.set(clones);
        assert!(
            clones <= WALK_LIMIT,
            "키를 {WALK_LIMIT}번 넘게 복사했다 — keys_in_order 가 끝나지 않는다. 줄에 고리가 생겼다: \
             move_to_newest 가 옮기기 전에 떼는지, 떼고 잇는 번호가 맞는지 본다"
        );
        Key(self.0)
    }
}

/// `keys_in_order` 를 부르고 키의 수만 꺼낸다. 부르기 전에 복사 횟수를 0 으로 돌린다.
pub fn keys_in_order<V>(cache: &Cache<Key, V>) -> Vec<u32> {
    KEY_CLONES.set(0);
    let keys: Vec<Key> = cache.keys_in_order();
    KEY_CLONES.set(0);
    keys.into_iter().map(|key| key.0).collect()
}

/// 씨앗이 고정된 난수(xorshift) — 실패가 매번 같은 곳에서 난다.
pub struct Generator(u64);

impl Generator {
    pub fn new(seed: u64) -> Self {
        Generator(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1)
    }

    /// 0 이상 `limit` 미만.
    pub fn below(&mut self, limit: u32) -> u32 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        ((self.0 >> 32) % u64::from(limit)) as u32
    }
}

/// 이 프로세스가 지금 차지한 메모리(KiB). 리눅스가 아니어서 알 수 없으면 `None`.
fn resident_kibibytes() -> Option<usize> {
    let status = std::fs::read_to_string("/proc/self/status").ok()?;
    let line = status.lines().find_map(|line| line.strip_prefix("VmRSS:"))?;
    line.trim().trim_end_matches("kB").trim().parse().ok()
}

/// 넣고 빼기를 되풀이해도 메모리가 늘지 않는지 본다 — 뺀 칸을 다시 쓰지 않으면 칸이 되풀이한 만큼 쌓인다.
///
/// `cycle` 은 1KiB 짜리를 넣고 빼는 한 바퀴이고 `cycles` 번 부른다. 모두 4만 개를 넣고 빼면 쌓이는 쪽은 약 40MiB 가 는다.
/// 상한은 8MiB — 뺀 칸을 수천 개까지 모아 두었다가 한꺼번에 치우는 풀이도 지난다.
/// 프로세스 전체의 메모리를 재므로 테스트마다 프로세스가 다른 러너에서만 믿는다. 내 컴퓨터에서는 `-- --test-threads=1` 로 돌린다.
pub fn require_steady_memory(cycles: u32, mut cycle: impl FnMut(u32)) {
    const ALLOWED_KIBIBYTES: usize = 8 * 1024;
    let Some(before) = resident_kibibytes() else { return };
    for step in 0..cycles {
        cycle(step);
        if step % 100 == 0 || step == cycles - 1 {
            let grown = resident_kibibytes().unwrap_or(before).saturating_sub(before);
            assert!(
                grown <= ALLOWED_KIBIBYTES,
                "넣고 빼기 {}바퀴에 메모리가 {}MiB 늘었다 — 뺀 칸을 다시 쓰지 않아 칸이 끝없이 쌓인다",
                step + 1,
                grown / 1024
            );
        }
    }
}
