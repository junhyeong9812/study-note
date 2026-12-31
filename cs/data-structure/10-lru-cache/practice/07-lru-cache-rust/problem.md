# LRU 캐시 — 맵과 줄을 겹쳐 엮기 (Rust)

해시맵(어디 있나)과 이중 연결 리스트(언제 썼나)를 겹쳐 찾기 · 넣기 · 버리기가 전부 O(1)인 LRU 캐시를 만든다.\
부품을 따로 만든다 — 줄(이중 연결 리스트)이 한 파일, 그 줄을 쓰는 캐시가 한 파일, 캐시를 쓰는 쪽(적중률 · 중복 제거)이 한 파일이다.\
요점은 세 가지다. `get`은 읽기가 아니다. 축출은 맵과 줄 양쪽에서 한다. 용량만큼은 담긴다.\
[04-lru-cache-java](../04-lru-cache-java/problem.md)(Java)와 같은 문제를 Rust로 옮긴 것이다. 줄을 잇는 방법만 다르다.

## 줄을 번호로 잇는다

다른 언어의 판은 노드가 앞뒤 노드를 서로 가리킨다. Rust에서 그렇게 하면 한 노드의 주인이 둘이 되어, 안전한 코드로는 `Rc<RefCell<…>>`과 `Weak`를 겹쳐야 한다.\
여기서는 노드(칸)를 `Vec` 하나에 모아 두고, 앞뒤를 `Vec`의 자리 번호로 적는다. 주인은 `Vec` 하나뿐이고 번호는 그냥 수라서 마음대로 복사해 둘 수 있다.

```text
칸 번호     0        1        2        3
든 것       a        (빈 칸)   c        d
앞(older)   없음               0        2
뒤(newer)   2                 3        없음

가장 오래된 칸 = 0 · 가장 최근 칸 = 3 · 빈 칸 = [1]      줄: a → c → d
```

칸을 빼도 `Vec`에서 지우지 않는다 — 지우면 뒤 칸들의 번호가 바뀐다. 대신 빈 칸으로 적어 두었다가 다음에 넣을 때 다시 쓴다.

## 만들 것

크레이트 `lru`의 세 파일을 채운다. 시작 폴더(`starter/`)에 뼈대가 있고, 공개 꼴의 시그니처는 이미 적혀 있다(몸은 `todo!()`다). `src/lib.rs`는 이미 다 있다.

```text
src/list.rs       줄 — SlotId(이미 다 있다), SlotList
src/cache.rs      캐시 — Cache (줄은 SlotList 를 쓴다)
src/problems.rs   캐시를 쓰는 쪽 — hit_ratio, deduplicate_stream (캐시는 Cache 를 쓴다)
```

공개 꼴은 다음과 같다. `pub`이 아닌 필드 · 메서드 · 함수 · 타입은 마음대로 더해도 된다. 테스트는 공개 꼴만 본다.

```rust
// src/list.rs
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct SlotId(usize); // 칸의 번호 — 안에 든 것은 바꿔도 되지만 derive 는 그대로 둔다

pub struct SlotList<T> { /* 필드는 직접 정한다 — 칸들의 Vec, 빈 칸의 번호, 양 끝의 번호 */ }

impl<T> SlotList<T> {
    pub fn new() -> Self;
    pub fn push_newest(&mut self, item: T) -> SlotId;       // 가장 최근 자리에 넣고 번호를 준다
    pub fn remove(&mut self, id: SlotId) -> Option<T>;      // 줄에서 빼고 든 것을 준다
    pub fn move_to_newest(&mut self, id: SlotId);           // 가장 최근 자리로 옮긴다
    pub fn get(&self, id: SlotId) -> Option<&T>;
    pub fn get_mut(&mut self, id: SlotId) -> Option<&mut T>;
    pub fn oldest(&self) -> Option<SlotId>;                 // 가장 오래된 칸, 비었으면 None
    pub fn iter(&self) -> impl Iterator<Item = &T>;         // 든 것을 오래된 것부터
}

// src/cache.rs
pub struct Cache<K, V> { /* 필드는 직접 정한다 — 맵 HashMap<K, SlotId> 와 줄 SlotList<(K, V)> */ }

impl<K: Eq + Hash + Clone, V> Cache<K, V> {
    pub fn new(capacity: usize) -> Self;
    pub fn capacity(&self) -> usize;
    pub fn len(&self) -> usize;                             // 지금 든 항목의 수
    pub fn hits(&self) -> usize;
    pub fn misses(&self) -> usize;
    pub fn evictions(&self) -> usize;
    pub fn get(&mut self, key: &K) -> Option<&V>;
    pub fn put(&mut self, key: K, value: V);
    pub fn contains(&self, key: &K) -> bool;
    pub fn remove(&mut self, key: &K) -> Option<V>;
    pub fn keys_in_order(&self) -> Vec<K>;                  // 오래된 것부터
}

// src/problems.rs
pub fn hit_ratio<K: Eq + Hash + Clone>(capacity: usize, accesses: &[K]) -> f64;
pub fn deduplicate_stream<T: Eq + Hash + Clone>(capacity: usize, stream: &[T]) -> Vec<T>;
```

## 요구사항

줄 — `src/list.rs`

1. `new()`는 빈 줄을 만든다. 빈 줄의 `oldest()`는 `None`이고 `iter()`는 아무것도 주지 않는다.
2. `push_newest(item)`은 `item`을 가장 최근 자리에 넣고 그 칸의 번호를 돌려준다. 줄에 함께 있는 칸들의 번호는 서로 다르다.
3. `remove(id)`는 그 칸을 줄에서 빼고 든 것을 돌려준다. 이미 뺀 번호면 `None`이고 줄은 그대로다. `get` · `get_mut`도 이미 뺀 번호면 `None`이다.
4. `move_to_newest(id)`는 줄에 있는 칸을 가장 최근 자리로 옮긴다. 번호와 든 것은 그대로다. 이미 가장 최근인 칸이면 아무것도 바뀌지 않는다. 뺀 번호로는 부르지 않는다.
5. **뺀 칸을 다시 쓴다.** 다시 쓰지 않으면 넣고 빼기를 되풀이할 때 `Vec`이 끝없이 자란다. 빈 칸은 동시에 여럿일 수 있고, 모두 다시 쓴다. 테스트는 1KiB짜리를 하나씩 4만 번, 또 열 개를 넣고 열 개를 빼기를 4천 번 되풀이하며 메모리가 8MiB 넘게 늘면 실패시킨다(리눅스에서만 잰다). 어느 빈 칸부터 쓰는지, 곧바로 쓰는지 조금 모았다가 쓰는지는 자유다.
   - 뺀 칸이 다시 쓰인 뒤에 옛 번호가 무엇을 가리키는지는 정하지 않는다 — 테스트하지 않는다.
6. `iter()`는 든 것을 오래된 것부터 하나씩 준다. 부를 때 미리 모아 두지 않는다 — 첫 하나를 꺼내는 것도 O(1)이다. 처음부터 끝까지 훑는 일은 모두 합쳐 O(n)이다 — 걸음마다 처음부터 다시 세지 않는다.
7. `iter()`로 끝까지 훑는 것을 빼면 줄의 연산은 전부 O(1)이다(평균).

캐시 — `src/cache.rs`

8. `new(capacity)`는 `capacity`가 0이면 패닉한다. 패닉의 글에 `용량은 1 이상이어야 한다`가 들어 있어야 한다. `capacity()`는 바뀌지 않는다.
9. `get(key)`는 값의 참조를, 없으면 `None`을 돌려준다. 찾으면 그 키를 가장 최근으로 옮기고 `hits`를 하나 올린다. 못 찾으면 `misses`를 하나 올리고 순서는 그대로다. 값이 `None`이나 `()`여도 넣은 값이다 — 넣었으면 `Some(&None)`이다.
10. `put(key, value)`는 세 경우로 갈린다.
    - 이미 있는 키 — 값을 바꾸고 가장 최근으로 옮긴다. 축출도 통계 변화도 없다. 들고 있던 키를 새로 받은 키로 바꾸는지는 자유다(`==`로 같은 키다).
    - 새 키, 자리 있음 — 가장 최근 자리에 넣는다.
    - 새 키, 꽉 참 — 가장 오래 안 쓴 것을 버리고(`evictions`를 하나 올린다) 넣는다. 용량만큼은 버리지 않고 담는다.
11. `contains(key)`는 있는지만 본다. 순서도 통계도 바꾸지 않는다.
12. `remove(key)`는 지운 값을, 없으면 `None`을 돌려준다. 축출이 아니므로 `evictions`를 세지 않는다. 다른 통계도 바꾸지 않는다.
13. `keys_in_order()`는 키를 오래된 것부터 최근 것까지 담은 `Vec`을 돌려준다 — 앞에서부터 곧 버려질 차례다. `len()`과 그 길이는 언제나 같다.
    넣고 버리기 · 넣고 지우기를 되풀이해도 메모리가 계속 늘지 않는다 — 5의 규칙이 지켜지면 저절로 된다. 테스트는 캐시도 5와 같은 방법으로 잰다.
14. `get` · `put` · `contains` · `remove` · `len`과 축출은 O(1)이다(평균) — 시간 테스트가 꽉 찬 큰 캐시에서 갈래마다 잰다. 맵의 값은 값이 아니라 칸의 번호이고, 순서는 `SlotList`가 든다.

캐시를 쓰는 쪽 — `src/problems.rs`

15. `hit_ratio(capacity, accesses)`는 접근 순서 `accesses`를 용량 `capacity`의 `Cache`에 흘렸을 때의 적중률(`hits ÷ 전체 접근 수`, 0.0~1.0)을 돌려준다. `get`이 못 찾으면 `put`한다. 용량 2에 `1, 2, 1, 3, 1, 2`를 흘리면 세 번째와 다섯 번째만 찾아 `2 ÷ 6`이다. `accesses`가 비었으면 `0.0`이다.
16. `deduplicate_stream(capacity, stream)`은 최근에 **본** 서로 다른 항목 `capacity`개(용량 `capacity`의 `Cache`) 안에 이미 있는 것을 버리고, 살아남은 것만 차례대로 돌려준다. 다시 본 것은 버려지더라도 최근으로 갱신된다. 이 `capacity`개(창)는 스트림의 마지막 `capacity`칸이 아니다 — 용량 2에 `1, 2, 2, 2, 1`이면 마지막 1을 볼 때 마지막 두 칸은 `2, 2`지만, 서로 다른 최근 항목 둘은 `1, 2`라서 1을 버린다(`[1, 2]`). `stream`이 비었으면 빈 `Vec`이다.

순서를 실제로 드는 것이 `SlotList`인지(14)와 15 · 16이 `Cache`를 쓰는지는 테스트가 가르지 않는다. 지키는지는 스스로 본다.

## 제약

- 키는 `Eq` · `Hash`로 가른다 — 따로 만든 `String`도 글자가 같으면 같은 키다.
- 여러 스레드가 한 캐시를 함께 쓰지 않는다 — 잠금은 필요 없다.
- 용량은 1부터 5만까지다(0은 `Cache::new`에만 온다).
- 시간: 칸 5만의 줄과 용량 5만의 캐시에서 단계마다 따로 2초의 상한을 두고 잰다(러너는 최적화 수준 1로 컴파일한다). 단계는 다음과 같다.
  - 줄 — 채우기 5만 번 · `move_to_newest` 10만 번 · `remove`하고 `push_newest` 10만 번 · `oldest` · `get` · `get_mut` 10만 번 · `iter`의 첫 하나 10만 번 · 따로 채운 줄을 `iter`로 끝까지 네 번.
  - 캐시 — 채우기(`put` 5만 번) · `get`하고 못 찾으면 `put` 20만 번 · 있는 키를 다시 `put` 20만 번 · 있는 키의 `contains` · `remove` · `put` 10만 바퀴 · 없는 키의 `contains` · `remove` 10만 바퀴 · `len` 10만 번 · 접근 20만 번의 `hit_ratio` 한 번.
  - O(1) 풀이는 여러 단계를 합친 테스트 하나를 돌리는 데 0.1초 안쪽이고, CPU를 4분의 1로 줄여도 가장 느린 테스트 하나가 0.4초였다(개발 PC에서 세 번). 빌드를 뺀, 테스트 하나의 시간이다 — 빌드까지 합친 시간은 아래 「통과의 기준」에 있다. 한 갈래라도 줄을 훑으면(줄을 세어 크기 알기 · 맵에 없을 때 줄을 한 번 더 훑기 · `VecDeque`에서 자리 찾기 포함) 그 갈래를 부르는 단계가 상한에 걸려 멈춘다.
- 표준 라이브러리만 쓴다. 실행 때 네트워크가 없다. 표준 라이브러리의 `LinkedList`나 `VecDeque`로 줄을 대신하지 않는다 — 가운데 칸을 O(1)에 빼지 못한다.
- `unsafe`는 쓰지 않는다. 문제의 `Cargo.toml`이 금지해서 쓰면 빌드 실패다.

## Rust에서 조심할 것

- 실행은 러너가 한다 — 제출한 파일 위에 `tests/`를 덮은 한 폴더에서 빌드를 먼저 하고, 지나면 테스트마다 프로세스를 하나씩 띄운다. 컴파일 오류가 하나라도 있으면 테스트를 돌리지 않고 "빌드 실패"로 끝나며, 결과에 컴파일러의 글이 나온다. 공개 꼴의 시그니처를 바꿔도 테스트가 컴파일되지 않아 같은 일이 생긴다. 경고는 실패가 아니다.
- `Cargo.toml`과 `Cargo.lock`은 문제의 것(`tests/Cargo.toml` · `tests/Cargo.lock`)이 놓이므로 제출에 넣지 않는다. 내 컴퓨터에서 돌려 볼 때는 `[package]`에 `name = "lru"` · `version = "0.0.0"` · `edition = "2024"` 세 줄을 적은 `Cargo.toml`이면 된다. 제출에 폴더 `tests`, 루트의 `build.rs`, `rust-toolchain` · `rust-toolchain.toml`을 넣으면 러너가 받지 않는다.
- 파일을 더하면(`src/helper.rs`) `src/lib.rs`에 `mod helper;`를 적는다. 적지 않으면 컴파일러가 그 파일을 보지 않는다.
- `src/` 안에 쓴 단위 테스트(`#[cfg(test)]`)는 러너가 돌리지 않는다. 내 컴퓨터에서 돌려 보는 데만 쓴다.
- 빌림: 맵에서 번호를 꺼낼 때 `let Some(&id) = self.index.get(key) else { … };`처럼 복사해 두면 맵의 빌림이 거기서 끝난다. 번호는 `Copy`다. 참조를 든 채로 줄을 고치려 하면 컴파일되지 않는다(`cannot borrow … as mutable because it is also borrowed as immutable`).
- 번호로 잇는 줄에서 실수는 엉뚱한 칸을 읽는 것으로 나타난다. `Vec`의 끝을 넘으면 패닉하고, 결과에 패닉이 난 파일과 줄이 나온다(`src/list.rs:52:9`). 넘지 않으면 오류 없이 차례만 틀어진다.
- 줄에 고리가 생기면 `iter()`가 끝나지 않는다. 테스트는 `iter()`를 상한까지만 훑고, `keys_in_order()`는 복사한 횟수를 세는 키로 부른다 — 키를 10만 번 넘게 복사하면 그 테스트만 실패한다(`키를 100000번 넘게 복사했다 …`).
  - 그 실패가 나오면 `move_to_newest`가 옮기기 **전에** 떼는지부터 본다 — 떼지 않고 이으면 맨 끝의 칸이 자기 자신을 가리킨다. 그다음이 떼고 잇는 번호들이다.
  - 이 확인이 닿지 않는 고리도 있다. `put`이나 `get` 자체가 끝없이 도는 풀이는 실행 전체를 시간 초과로 끝내고, 키를 복사하지 않은 채 줄을 먼저 모으는 `keys_in_order()`는 메모리 초과로 끝낸다. 그때는 어느 테스트가 걸렸는지 남지 않는다.
- `usize / usize`는 정수 나눗셈이다. `(hits / total) as f64`는 적중률이 100%가 아닌 한 `0`이다. 나누기 **전에** `f64`로 바꾼다.

## 통과의 기준

빌드를 지나고 `tests/tests/`의 테스트가 전부 통과하면 된다. 테스트는 표준 `#[test]`이고 진입 명령은 러너의 것이다. 시간 상한은 빌드를 포함해 45초다. 바른 풀이는 개발 PC에서 11~19초였고(다른 일이 함께 돌던 때), 대부분이 빌드다.

- `list.rs` — 빈 줄 · 가운데 · 처음 · 끝에서 빼기, 뺀 번호, 어느 자리에서든 옮기기, 칸 다시 쓰기(메모리 — 하나씩, 열 개씩), 느린 모형과의 대조.
- `cache.rs` — 용량과 축출 · `get`의 순서 갱신 · `contains` · `put`의 세 경우 · `remove` · 키의 규칙 · 메모리, 그리고 같은 연산을 느린 모형에도 흘려 연산마다 결과를 견주는 테스트(씨앗 고정).
- `problems.rs` — 요구사항 15의 예 · 정수 나눗셈 · 순차 스캔 0% · 창의 크기 · 창이 서로 다른 항목인가(스트림의 마지막 칸이 아닌가).
- `speed.rs` — 큰 줄과 캐시에서의 시간. 단계마다 연산 100번마다 시간을 재어 상한을 넘는 자리에서 멈춘다.

## 글과의 연결

이 문제는 [10-lru-cache](../../2-summary.md)의 `LRUCache`(TODO)와 문제 1 · 3(`hitRatio` · `deduplicateStream`)을 옮긴 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다 — 글의 코드는 Java이고 노드를 참조로 잇는다. 여기서는 참조의 자리에 칸의 번호가 온다.

- 「구조」 맵의 값이 노드인 까닭(정답 6번) — 여기서는 노드의 번호다. 글의 꼬리표 두 개(정답 7번)는 써도 되고, 양 끝의 번호를 `Option`으로 들어도 된다.
- 「동작 — 조회」 `get`은 읽기가 아니다 — 꺼내면서 가장 최근으로 옮긴다(정답 9번).
- 「동작 — 추가와 축출」 `put`의 세 갈래, 맵과 줄 양쪽에서 지우기, 넣기 전에 버리기(정답 8 · 11번).
- 「문제 1 · 3」 `hits`를 캐시에 맡기기와 정수 나눗셈, `contains`가 아니라 `get`(정답 1 · 3번).
- 「장애 시나리오와 대처」 1 · 2번 — 순차 스캔에서 0%, 용량 하나 차이의 절벽(정답 10번).
