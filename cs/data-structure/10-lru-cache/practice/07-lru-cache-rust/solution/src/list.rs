/// 줄의 한 칸을 가리키는 번호. `Vec` 의 자리라서 참조와 달리 마음대로 복사해 둘 수 있다.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct SlotId(usize);

struct Slot<T> {
    /// 빈 칸은 `None` — 이미 뺀 번호를 알아보는 것도 이것이다.
    item: Option<T>,
    older: Option<usize>,
    newer: Option<usize>,
}

/// 줄 — 칸들을 `Vec` 하나에 모아 두고 앞뒤를 칸의 번호로 잇는 이중 연결 리스트.
///
/// 노드가 서로를 참조로 가리키면 한 노드의 주인이 둘이 되어 안전한 코드로 쓰기 어렵다. 여기서는 주인이 `Vec` 하나뿐이고
/// 앞뒤는 그냥 수라서, 줄을 고칠 때 `&mut self` 하나면 된다.
pub struct SlotList<T> {
    slots: Vec<Slot<T>>,
    /// 뺀 칸의 번호들 — 다음 `push_newest` 가 다시 쓴다. 다시 쓰지 않으면 넣고 빼기를 되풀이할 때 `slots` 가 끝없이 자란다.
    vacant: Vec<usize>,
    oldest: Option<usize>,
    newest: Option<usize>,
}

impl<T> SlotList<T> {
    /// 빈 줄.
    pub fn new() -> Self {
        SlotList { slots: Vec::new(), vacant: Vec::new(), oldest: None, newest: None }
    }

    /// `item` 을 가장 최근 자리에 넣고 그 칸의 번호를 돌려준다. 빈 칸이 있으면 다시 쓴다.
    pub fn push_newest(&mut self, item: T) -> SlotId {
        let slot = Slot { item: Some(item), older: None, newer: None };
        let index = match self.vacant.pop() {
            Some(index) => {
                self.slots[index] = slot;
                index
            }
            None => {
                self.slots.push(slot);
                self.slots.len() - 1
            }
        };
        self.link_newest(index);
        SlotId(index)
    }

    /// 그 칸을 줄에서 빼고 든 것을 돌려준다. 이미 뺀 칸이면 `None` 이고 줄은 그대로다.
    pub fn remove(&mut self, id: SlotId) -> Option<T> {
        // 빈 칸이면 여기서 끝난다 — 링크를 건드리지도, 빈 칸으로 두 번 적지도 않는다.
        let item = self.slots.get_mut(id.0)?.item.take()?;
        self.unlink(id.0);
        self.vacant.push(id.0);
        Some(item)
    }

    /// 줄에 있는 칸을 가장 최근 자리로 옮긴다. 번호는 그대로다.
    pub fn move_to_newest(&mut self, id: SlotId) {
        // 떼는 것이 먼저다. 떼지 않고 이으면 맨 끝의 칸이 자기 자신을 가리켜 고리가 생긴다.
        self.unlink(id.0);
        self.link_newest(id.0);
    }

    /// 그 칸에 든 것. 이미 뺀 칸이면 `None`.
    pub fn get(&self, id: SlotId) -> Option<&T> {
        self.slots.get(id.0)?.item.as_ref()
    }

    /// 그 칸에 든 것을 고칠 수 있게. 이미 뺀 칸이면 `None`.
    pub fn get_mut(&mut self, id: SlotId) -> Option<&mut T> {
        self.slots.get_mut(id.0)?.item.as_mut()
    }

    /// 가장 오래된 칸의 번호. 줄이 비었으면 `None`.
    pub fn oldest(&self) -> Option<SlotId> {
        self.oldest.map(SlotId)
    }

    /// 든 것을 오래된 것부터 최근 것까지 하나씩 준다. 미리 모아 두지 않는다.
    pub fn iter(&self) -> impl Iterator<Item = &T> {
        // 처음 번호와 "다음 번호를 구하는 법"만 주면 successors 가 걸음마다 하나씩 구한다.
        std::iter::successors(self.oldest, |&index| self.slots[index].newer)
            .filter_map(|index| self.slots[index].item.as_ref())
    }

    /// 이웃끼리 직접 잇는다. 이웃이 없는 쪽은 줄의 끝이 바뀐다.
    fn unlink(&mut self, index: usize) {
        let Slot { older, newer, .. } = self.slots[index];
        match older {
            Some(older) => self.slots[older].newer = newer,
            None => self.oldest = newer,
        }
        match newer {
            Some(newer) => self.slots[newer].older = older,
            None => self.newest = older,
        }
    }

    /// 줄에 없는 칸을 가장 최근 자리에 잇는다.
    fn link_newest(&mut self, index: usize) {
        self.slots[index].older = self.newest;
        self.slots[index].newer = None;
        match self.newest {
            Some(newest) => self.slots[newest].newer = Some(index),
            None => self.oldest = Some(index),
        }
        self.newest = Some(index);
    }
}
