//! 줄(src/list.rs) — 넣기 · 빼기 · 옮기기 · 뺀 칸을 다시 쓰기.
//! 훑을 때는 `take` 로 칸 수에 상한을 두어, 고리가 생겨도 끝난다.

mod common;

use common::{Generator, WALK_LIMIT, require_steady_memory};
use lru::{SlotId, SlotList};

/// 공개 꼴의 타입을 못 박는다 — 돌려주는 타입이 다르면 컴파일되지 않는다.
#[allow(dead_code)]
fn signatures() {
    let _: fn() -> SlotList<u32> = SlotList::new;
    let _: fn(&mut SlotList<u32>, u32) -> SlotId = SlotList::push_newest;
    let _: fn(&mut SlotList<u32>, SlotId) -> Option<u32> = SlotList::remove;
    let _: fn(&mut SlotList<u32>, SlotId) = SlotList::move_to_newest;
    let _: fn(&SlotList<u32>, SlotId) -> Option<&u32> = SlotList::get;
    let _: fn(&mut SlotList<u32>, SlotId) -> Option<&mut u32> = SlotList::get_mut;
    let _: fn(&SlotList<u32>) -> Option<SlotId> = SlotList::oldest;
}

/// `items` 를 차례로 넣은 줄과 그 번호들.
fn filled<const COUNT: usize>(items: [&'static str; COUNT]) -> (SlotList<&'static str>, [SlotId; COUNT]) {
    let mut list = SlotList::new();
    let ids = items.map(|item| list.push_newest(item));
    (list, ids)
}

#[track_caller]
fn require_order(list: &SlotList<&'static str>, expected: &[&str]) {
    let found: Vec<&str> = list.iter().take(expected.len() + 3).copied().collect();
    assert_eq!(found, expected, "iter 가 준 차례가 다르다(오래된 것부터 · 기대보다 셋 넘게는 보지 않는다)");
    let oldest: Option<&&str> = list.oldest().and_then(|id| list.get(id));
    assert_eq!(oldest, expected.first(), "oldest 가 가리키는 칸이 줄의 처음과 다르다");
}

#[test]
fn new_list_is_empty() {
    let (list, []) = filled([]);
    assert_eq!(list.oldest(), None, "빈 줄의 oldest 는 None 이다");
    require_order(&list, &[]);
}

#[test]
fn push_newest_appends_in_order() {
    let (list, [a, b, c]) = filled(["a", "b", "c"]);
    require_order(&list, &["a", "b", "c"]);
    assert_eq!([list.get(a), list.get(b), list.get(c)], [Some(&"a"), Some(&"b"), Some(&"c")], "번호마다 제가 넣은 것이 나온다");
    assert!(a != b && b != c && a != c, "칸마다 번호가 다르다: {a:?} {b:?} {c:?}");
}

#[test]
fn get_mut_changes_the_item_in_place() {
    let (mut list, [a, b]) = filled(["a", "b"]);
    *list.get_mut(a).expect("줄에 있는 칸이다") = "changed";
    require_order(&list, &["changed", "b"]);
    assert_eq!(list.get(b), Some(&"b"));
}

#[test]
fn remove_middle_oldest_and_newest() {
    let (mut list, [a, b, c, d]) = filled(["a", "b", "c", "d"]);
    assert_eq!(list.remove(b), Some("b"));
    require_order(&list, &["a", "c", "d"]);
    assert_eq!(list.remove(a), Some("a"));
    require_order(&list, &["c", "d"]);
    assert_eq!(list.remove(d), Some("d"));
    require_order(&list, &["c"]);
    list.push_newest("e");
    require_order(&list, &["c", "e"]);
    assert_eq!(list.get(c), Some(&"c"));
}

#[test]
fn removing_the_only_item_empties_the_list() {
    let (mut list, [only]) = filled(["only"]);
    assert_eq!(list.remove(only), Some("only"));
    require_order(&list, &[]);
    list.push_newest("next");
    require_order(&list, &["next"]);
}

#[test]
fn removed_slot_is_gone() {
    let (mut list, [a, b, c]) = filled(["a", "b", "c"]);
    assert_eq!(list.remove(b), Some("b"));
    assert_eq!(list.get(b), None, "뺀 칸을 get 하면 None 이다");
    assert_eq!(list.get_mut(b), None, "뺀 칸을 get_mut 하면 None 이다");
    assert_eq!(list.remove(b), None, "뺀 칸을 또 빼면 None 이다");
    require_order(&list, &["a", "c"]);
    // 두 번 뺀 칸을 빈 칸으로 두 번 적으면, 뒤에 넣는 둘이 한 칸을 나눠 쓴다.
    let d = list.push_newest("d");
    let e = list.push_newest("e");
    assert_eq!([list.get(d), list.get(e)], [Some(&"d"), Some(&"e")], "새로 넣은 둘이 같은 칸을 쓴다");
    require_order(&list, &["a", "c", "d", "e"]);
    assert_eq!([list.get(a), list.get(c)], [Some(&"a"), Some(&"c")]);
}

#[test]
fn move_to_newest_from_every_position() {
    let (mut list, [a, b, c]) = filled(["a", "b", "c"]);
    list.move_to_newest(a);
    require_order(&list, &["b", "c", "a"]);
    list.move_to_newest(c);
    require_order(&list, &["b", "a", "c"]);
    // 이미 맨 끝인 칸 — 떼지 않고 이으면 자기 자신을 가리킨다.
    list.move_to_newest(c);
    require_order(&list, &["b", "a", "c"]);
    assert_eq!([list.get(a), list.get(b), list.get(c)], [Some(&"a"), Some(&"b"), Some(&"c")], "옮겨도 번호는 그대로다");
}

#[test]
fn moving_the_only_item_changes_nothing() {
    let (mut list, [only]) = filled(["only"]);
    list.move_to_newest(only);
    require_order(&list, &["only"]);
    assert_eq!(list.remove(only), Some("only"));
    require_order(&list, &[]);
}

/// 같은 연산을 느리지만 뻔한 모형(차례대로 든 `Vec`)에도 흘려 매번 견준다.
#[test]
fn matches_the_slow_model() {
    let mut generator = Generator::new(20_261_224);
    let mut list = SlotList::new();
    let mut model: Vec<(SlotId, u32)> = Vec::new();
    for step in 0..3_000 {
        let choice = generator.below(5);
        if model.is_empty() || (choice < 2 && model.len() < 8) {
            model.push((list.push_newest(step), step));
        } else {
            let (id, item) = model.remove(generator.below(model.len() as u32) as usize);
            if choice == 2 {
                assert_eq!(list.remove(id), Some(item), "{step}번째 연산 remove({id:?})");
            } else {
                list.move_to_newest(id);
                model.push((id, item));
            }
        }
        let found: Vec<u32> = list.iter().take(WALK_LIMIT).copied().collect();
        let expected: Vec<u32> = model.iter().map(|&(_, item)| item).collect();
        assert_eq!(found, expected, "{step}번째 연산 뒤의 차례가 다르다");
        assert_eq!(list.oldest(), model.first().map(|&(id, _)| id), "{step}번째 연산 뒤의 oldest 가 다르다");
        for &(id, item) in &model {
            assert_eq!(list.get(id), Some(&item), "{step}번째 연산 뒤의 get({id:?})");
        }
    }
}

#[test]
fn removed_slots_are_reused() {
    let mut list = SlotList::new();
    let kept = list.push_newest([0_u8; 1024]);
    require_steady_memory(40_000, |step| {
        let id = list.push_newest([step as u8; 1024]);
        assert_eq!(list.remove(id).map(|item| item[0]), Some(step as u8));
    });
    assert_eq!(list.iter().take(3).count(), 1, "처음에 넣은 것 하나만 남는다");
    assert!(list.get(kept).is_some());
}

#[test]
fn every_removed_slot_is_reused() {
    // 여럿을 뺀 뒤 여럿을 넣는다 — 빈 칸을 하나만 기억하면 나머지 아홉 칸이 바퀴마다 버려진다.
    let mut list = SlotList::new();
    require_steady_memory(4_000, |step| {
        let ids: [SlotId; 10] = std::array::from_fn(|_| list.push_newest([step as u8; 1024]));
        for id in ids {
            assert_eq!(list.remove(id).map(|item| item[0]), Some(step as u8));
        }
    });
    assert_eq!(list.iter().take(3).count(), 0, "넣은 것을 모두 뺐다");
}
