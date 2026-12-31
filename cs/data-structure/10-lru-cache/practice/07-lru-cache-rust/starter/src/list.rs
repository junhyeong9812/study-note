#![allow(dead_code, unused_variables)] // 다 채웠으면 이 줄을 지운다 — 컴파일러의 경고가 도움이 된다

/// 줄의 한 칸을 가리키는 번호. `Vec` 의 자리라서 참조와 달리 마음대로 복사해 둘 수 있다.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct SlotId(usize);

/// 줄 — 칸들을 `Vec` 하나에 모아 두고 앞뒤를 칸의 번호로 잇는 이중 연결 리스트.
///
/// 한쪽 끝이 가장 오래된 것, 다른 쪽 끝이 가장 최근 것이다.
/// 번호를 쥐고 있으면 줄 어디서든 O(1) 에 빼고(`remove`) 가장 최근 자리로 옮긴다(`move_to_newest`).
pub struct SlotList<T> {
    // 필드는 직접 정한다 — 칸들의 Vec, 빈 칸의 번호, 양 끝의 번호.
    // (T 를 쓰는 필드가 하나도 없으면 컴파일되지 않아 두는 자리다)
    slots: Vec<T>,
}

impl<T> SlotList<T> {
    /// 빈 줄.
    pub fn new() -> Self {
        todo!()
    }

    /// `item` 을 가장 최근 자리에 넣고 그 칸의 번호를 돌려준다. 빈 칸이 있으면 다시 쓴다.
    pub fn push_newest(&mut self, item: T) -> SlotId {
        todo!()
    }

    /// 그 칸을 줄에서 빼고 든 것을 돌려준다. 이미 뺀 칸이면 `None` 이고 줄은 그대로다.
    pub fn remove(&mut self, id: SlotId) -> Option<T> {
        todo!()
    }

    /// 줄에 있는 칸을 가장 최근 자리로 옮긴다. 번호는 그대로다.
    pub fn move_to_newest(&mut self, id: SlotId) {
        todo!()
    }

    /// 그 칸에 든 것. 이미 뺀 칸이면 `None`.
    pub fn get(&self, id: SlotId) -> Option<&T> {
        todo!()
    }

    /// 그 칸에 든 것을 고칠 수 있게. 이미 뺀 칸이면 `None`.
    pub fn get_mut(&mut self, id: SlotId) -> Option<&mut T> {
        todo!()
    }

    /// 가장 오래된 칸의 번호. 줄이 비었으면 `None`.
    pub fn oldest(&self) -> Option<SlotId> {
        todo!()
    }

    /// 든 것을 오래된 것부터 최근 것까지 하나씩 준다. 미리 모아 두지 않는다.
    #[allow(unreachable_code)] // 채우면서 지운다
    pub fn iter(&self) -> impl Iterator<Item = &T> {
        todo!();
        std::iter::empty() // 돌려줄 타입이 있어야 컴파일된다 — 채우면서 지운다
    }
}
