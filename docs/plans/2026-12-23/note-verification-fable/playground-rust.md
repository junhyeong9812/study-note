# playground/rust — 글 검증 기록

- 무엇을: `playground/rust/` 의 주제를 다섯씩 묶어, 주제마다 세 파일(`2-summary.md` · `1-question.md` · `3-answer.md` — 이 갈래에는 `4-study.md` 가 없다)을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다.
- 어떻게: 이 갈래의 글은 「실행하지 않음」으로 쓰인 초안이라, 정답 코드와 정리 글의 문법 예 · 퀴즈의 예상 값을 저장소 밖 임시 자리에서 rustc 1.92.0(64비트 Linux)으로 모두 컴파일해 돌려 대조했다. 글이 `(확인 필요)` 로 남긴 서술은 Rust 1.92.0 표준 라이브러리 소스의 문서 주석(공식 저장소의 `1.92.0` 태그)과 릴리스 노트 · The Rust Programming Language · 에디션 안내서를 직접 받아 글자 그대로 대조했고, 시간이 지나면 달라질 서술(불안정 기능 · 정렬 구현)은 2026-12-24 의 `master`(개발 판 1.103.0)와도 대조했다.
- 남긴 것: 고친 것은 주제마다의 표에 앞 → 뒤와 근거를 적었다. 확인된 서술은 `(확인 필요)` 표시를 떼고, 문서나 실행으로 확인하지 못한 것은 표시를 그대로 두었다. 받아 둔 출처 원문과 실험 코드는 저장소에 싣지 않았다. 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름 · `metadata.md` 는 바꾸지 않았다(글 머리와 「실행 검증」 표의 「실행하지 않음」은 `metadata.md` 와 짝이라 그대로 두었다).

출처의 줄임 — 아래 표에서 `std:<경로>` 는 <https://github.com/rust-lang/rust/blob/1.92.0/library/> 아래의 파일이다.

## 묶음 01 (2026-12-24) — rust-algorithms 02 · 14, rust-collections 03 · 07 · 10

기준 `origin/main` = `8f8ba0c5a`. 검사기 기준 수(시작 전) 901 PASS / 0 FAIL.

### rust-algorithms/02-sorting

본 것: `2-summary.md` 370줄 · `1-question.md` 191줄 · `3-answer.md` 448줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:184 · 185 | 낡음 | "원본 팁은 TimSort 기반이라고 한다" · "원본 팁은 pdqsort 기반이며 …" → 원본 팁의 말은 두되 "Rust 1.81 부터의 구현은 driftsort" · "1.81 부터 ipnsort 로 바뀌었고, 할당하지 않는다는 점은 표준 문서에도 적혀 있다"를 덧붙임 | 릴리스 노트 1.81.0(2024-09-05): "Replace sort implementations with stable `driftsort` and unstable `ipnsort`" (<https://github.com/rust-lang/rust/blob/1.92.0/RELEASES.md>) · `std:alloc/src/slice.rs` "The current implementation is based on [driftsort] by Orson Peters and Lukas Bergdoll" · `std:core/src/slice/mod.rs` "The current implementation is based on [ipnsort] by Lukas Bergdoll and Orson Peters" · "This sort is unstable (i.e., may reorder equal elements), in-place (i.e., does not allocate)". `master` 도 같다 | 고침 |
| `2-summary.md`:305 · 306 | 낡음 | 「구현 세부사항」 표의 "TimSort 기반 … (확인 필요)" · "pdqsort 기반 … (확인 필요)" → "지금은 맞지 않는다. Rust 1.81 에서 … driftsort / ipnsort" | 위와 같다 | 고침 |
| `2-summary.md`:307 | 사실 | "문서에 제자리 정렬로 적힌 것으로 보인다 (확인 필요)" → "표준 문서가 적은 성질 — 「제자리(in-place), 곧 할당하지 않는다」. 반대로 `sort` 는 짧은 슬라이스가 아니면 보조 메모리를 할당한다" | `std:core/src/slice/mod.rs` 위 문장 · `std:alloc/src/slice.rs` "Short slices are handled without allocation, medium sized slices allocate `self.len()` and beyond that it clamps at `self.len() / 2`" | 고침 |
| `2-summary.md`:308 | 사실 | "원본 팁의 경험적 서술 — 보장이 아니고 데이터에 따라 다르다" → 표준 문서의 권고와 예외(일부가 이미 정렬된 슬라이스)를 덧붙임 | `std:alloc/src/slice.rs` "When applicable, unstable sorting is preferred because it is generally faster than stable sorting and it doesn't allocate auxiliary memory. … The exception are partially sorted slices, which may be better served with `slice::sort`" | 고침 |
| `2-summary.md`:287 | 사실 | "차례로 빌려도 … 컴파일될 것으로 보인다 (… 추론, 확인 필요)" → "컴파일된다 (… rustc 1.92 로 컴파일해 정렬 결과까지 확인했다)" | `quick_sort(&mut arr[..p]); quick_sort(&mut arr[p + 1..]);` 꼴로 바꾼 함수를 컴파일해 `[3,1,4,1,5,9,2,6]` 과 `1..=7` 을 정렬 — 오류 없이 맞게 정렬됨 | 고침 |
| `2-summary.md`:364 | 낡음 | "내부 알고리즘을 … 바꾼 것으로 알려져 있다 … (확인 필요)" → "Rust 1.81(2024-09)부터 … driftsort 는 퀵 정렬과 머지 정렬을, ipnsort 는 퀵 정렬과 힙 정렬을 섞은 알고리즘 — API 약속은 그대로" | 릴리스 노트 1.81.0 · `std:alloc/src/slice.rs` "combines the fast average case of quicksort with the fast worst case and partial run detection of mergesort" · `std:core/src/slice/mod.rs` "combines the fast average case of quicksort with the fast worst case of heapsort" | 고침 |
| `2-summary.md`:365 | 사실 | `f64` · `total_cmp` 의 "(확인 필요)" → "(컴파일 오류) — 표준 문서가 안내하는 대로" | `std:alloc/src/slice.rs` "By using an alternative comparison function with `slice::sort_by` such as [`f32::total_cmp`] or [`f64::total_cmp`] …" · `vec![2.5, 1.0].sort()` 는 E0277(`{float}: Ord` is not satisfied) | 고침 |
| `2-summary.md`:366 | 사실 | `sort_by_key(\|&x\| Reverse(x))` 의 "(확인 필요)" → 실행 결과를 적음 | rustc 1.92 — `[3, 1, 2]` → `[3, 2, 1]` | 고침 |
| `2-summary.md`:367 | 사실 | "`sort_by_cached_key` 가 키를 한 번만 계산한다 (확인 필요)" → "키 함수를 원소마다 많아야 한 번 부른다" | `std:alloc/src/slice.rs` "During sorting, the key function is called at most once per element" | 고침 |
| `2-summary.md`:368 | 사실 | `min_by_key` 의 "(확인 필요)" → 표시를 떼고 선택 정렬의 `min_idx` 와 이음 | `std:core/src/iter/traits/iterator.rs` "If several elements are equally minimum, the first element is returned." | 고침 |
| `2-summary.md`:369 · 370 | 사실 | 피벗 고르기 · 작은 쪽만 재귀하면 스택 O(log n) — "(확인 필요)" 그대로 | 표준 라이브러리 문서의 일이 아니라 알고리즘 교재의 서술이다. 교재 원문을 열지 않았다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(다섯 정렬 · `sort_by_key` 의 `[(1, 'b'), (1, 'a'), (2, 'c')]` · 내림차순 `[90, 64, 34, 25, 22, 12, 11]`) · 「문법」 절의 예(컴파일됨) · 퀴즈 1(`[2, 1, 4, 5, 8]` 과 `2`) · 퀴즈 3(바깥 루프 1번 · 비교 3번) · 선택 정렬의 `[2a, 2b, 1]` → `[1, 2b, 2a]` · 정렬된 7개 입력에서 Lomuto 퀵 정렬의 재귀 깊이 7. 문서로 맞은 것: 원소가 `Copy` 인 배열은 `Copy`(`std:core/src/primitive_docs.rs` "Arrays of *any* size implement the following traits if the element type allows it: [`Copy`] …").

문장 다듬기: 0줄.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 5 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### rust-algorithms/14-heap-impl

본 것: `2-summary.md` 349줄 · `1-question.md` 198줄 · `3-answer.md` 312줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:245 | 이해 | "`peek().unwrap().0` 처럼 `.0` 을 빠뜨리면 타입이 맞지 않는다" → "`peek().unwrap().0` 에서 `.0` 을 빠뜨리면 `&Reverse<i32>` 가 남는다 — `i32` 자리에 넣으면 타입이 맞지 않고, `{}` 로 찍을 수도 없다" | 앞 문장은 `.0` 이 붙은 식을 「빠뜨린」 예로 들어 뜻이 통하지 않았다. rustc 1.92: `let x: i32 = h.peek().unwrap();` 은 E0308, `println!("{}", h.peek().unwrap())` 은 E0277(`Reverse<i32>` doesn't implement `std::fmt::Display`) | 고침 |
| `2-summary.md`:250 | 사실 | "이 뺄셈은 넘침(overflow)이다" → 뒤에 "디버그 빌드에서는 그 자리에서 패닉하고, 릴리스 빌드에서는 아주 큰 수로 감싸 돌아 뒤따르는 `self.data[parent]` 가 범위를 벗어나 패닉한다" | rustc 1.92 — 디버그 `attempt to subtract with overflow` · `-O` 빌드는 `parent` = 9223372036854775807, 인덱싱에서 `index out of bounds`. The Rust Programming Language 3.2 절 "When you’re compiling in debug mode, Rust includes checks for integer overflow that cause your program to _panic_ at runtime … in release mode with the `--release` flag … Rust performs _two’s complement wrapping_" (<https://github.com/rust-lang/book/blob/main/src/ch03-02-data-types.md>) | 고침 |
| `2-summary.md`:292 | 사실 | "표준 `BinaryHeap` 의 `push` 는 문서에서 기대 비용을 더 낮게 적는다는 말이 있다 (확인 필요)" → "`pop` 을 최악 O(log n), `push` 를 기대 비용 O(1)(… 오름차순으로만 넣는 최악에는 한 번당 O(log n))로 적는다" | `std:alloc/src/collections/binary_heap/mod.rs` 표 "push *O*(1)~ · pop *O*(log(*n*)) · peek *O*(1)" · "The expected cost of `push`, averaged over every possible ordering of the elements being pushed, and over a sufficiently large number of pushes, is *O*(1). … In the worst case, elements are pushed in ascending sorted order and the amortized cost per push is *O*(log(*n*))" | 고침 |
| `2-summary.md`:293 | 사실 | "넘침 때 패닉하는지 감싸 도는지는 빌드 설정에 달렸다 (확인 필요)" → 디버그 = 패닉 · `--release` = 감싸 돎을 밝힘 | 위 250줄과 같다 | 고침 |
| `2-summary.md`:344 · 346 | 사실 | `into_sorted_vec` · `into_vec` · `from(Vec)` · `iter()` 의 "(확인 필요)" → 표시를 떼고 무엇을 주는지 덧붙임 | 같은 파일의 `pub fn into_sorted_vec` · `pub fn into_vec`("in arbitrary order") · `iter` "Returns an iterator visiting all values in the underlying vector, in arbitrary order." | 고침 |
| `2-summary.md`:345 | 사실 | "bottom-up heapify 는 O(n) 이라고 알려져 있다 … (확인 필요)" → "`BinaryHeap::from(vec)` 은 제자리에서 O(n) 에 끝난다고 표준 문서가 적는다 — 하나씩 push 할 때의 최악 O(n log n) 보다 빠르다" | 같은 파일 `From<Vec<T>>` "This conversion happens in-place, and has *O*(*n*) time complexity." | 고침 |
| `2-summary.md`:348 | 사실 | `Ord` · `f64` 의 "(확인 필요)" → "(`push` 가 `T: Ord` 를 요구한다) … 컴파일 오류다" | 같은 파일 `impl<T: Ord, A: Allocator> BinaryHeap<T, A>` · rustc 1.92: `BinaryHeap::new().push(1.5f64)` 는 E0277 | 고침 |
| `2-summary.md`:291 · 347 · 349 | 사실 | 표준 `BinaryHeap` 의 내부 배치 · 같은 값의 꺼내는 차례 · 다익스트라의 흔한 꼴 — "(확인 필요)" 그대로 | 문서에 그렇게 「약속하지 않는다」고 적은 문장을 찾지 못했다(없음을 확인하는 일이라 열어 본 범위로는 단정하지 않는다). 다익스트라는 관례의 서술이다 — 표준 문서의 예는 `Reverse` 가 아니라 `Ord` 를 뒤집어 구현한 구조체를 쓴다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(`peek: Some(1)` · `1 2 3 4 5 8` · `Some(8)` · `8 5 3 1` · `1 3 4 5 8` · `3번째로 큰 수: 6`) · 「문법」 절의 예 · 퀴즈 2(`3` · 남는 값 1, 2, 3). 읽어서 맞은 것: 퀴즈 1(`[1, 3, 8, 5]`) · 퀴즈 3(`[2, 3, 8, 5, 4]`) · 여섯 값 뒤의 `[1, 3, 2, 5, 4, 8]` · Top K 표의 줄마다의 힙.

문장 다듬기: 1줄 · 대표("그 자식이 다른 자식보다 커진 채 부모가 되어" → "그 자식이 다른 자식보다 큰 채로 부모가 되어").

갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 3.

### rust-collections/03-linkedlist

본 것: `2-summary.md` 302줄 · `1-question.md` 163줄 · `3-answer.md` 343줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:185(새 줄) | 사실 | (없음) → "위 예의 `["c", "d"].into_iter()` 가 원소 자체(`&str`)를 내는 것은 에디션 2021 부터다 — 에디션을 주지 않은 `rustc`(기본 2015)에서는 `&&str` 를 내어 그 줄이 컴파일되지 않는다. cargo 프로젝트로 돌리거나 `rustc --edition 2021` 을 쓴다" | 「문법」 절의 예를 `rustc`(에디션 없이)로 컴파일하면 E0277("`LinkedList<&str>` cannot be built from an iterator over elements of type `&&str`"), `--edition 2021` 이면 컴파일된다. 이 주제의 질문 글은 「확인 방법」으로 `rustc linkedlist.rs` 를 든다. 에디션 안내서 "In Rust 2015 and 2018 code, the compiler will still resolve `array.into_iter()` to `(&array).into_iter()` like before" (<https://github.com/rust-lang/edition-guide/blob/master/src/rust-2021/IntoIterator-for-arrays.md>) · rustc 책 "`--edition` … The default is `2015`" (<https://github.com/rust-lang/rust/blob/1.92.0/src/doc/rustc/src/command-line-arguments.md>) | 고침 |
| `2-summary.md`:236 | 사실 | "포인터 크기는 플랫폼에 따라 다르므로 정확한 숫자는 환경마다 다르다(확인 필요)" → "노드는 값 말고 `next` · `prev` 포인터 둘을 담으므로 64비트에서는 16바이트, 32비트에서는 8바이트" | `std:alloc/src/collections/linked_list.rs` `struct Node<T> { next: Option<NonNull<Node<T>>>, prev: Option<NonNull<Node<T>>>, element: T }` · 64비트에서 `size_of::<Option<NonNull<u8>>>() * 2` = 16 | 고침 |
| `2-summary.md`:252 | 사실 | "표준 라이브러리 문서가 밝히는 복잡도(확인 필요)" → "문서가 메서드마다 밝히는 복잡도(`append` 는 「O(1) 시간과 O(1) 메모리」)" | 같은 파일 `append` "This operation should compute in *O*(1) time and *O*(1) memory." · `push_front` · `push_back` · `pop_front` · `pop_back` "This operation should compute in *O*(1) time." | 고침 |
| `2-summary.md`:253 | 사실 | `{:?}` 의 꼴 "(확인 필요)" → "(목록 꼴로 찍는다 — rustc 1.92 로 확인)" | 같은 파일 `f.debug_list().entries(self).finish()` · 실행 출력 `[0, 1, 2, 3]` | 고침 |
| `2-summary.md`:254 | 사실 | "플랫폼 · 할당기에 따라 다르다(확인 필요)" → "포인터 크기(8바이트 × 2)에 따른 값 — 플랫폼에 따라 다르고, 할당기가 노드마다 더 쓰는 몫은 여기에 들어 있지 않다" | 위 `Node` 의 정의 | 고침 |
| `2-summary.md`:256 · 301 | 낡음 | "커서 API 가 안정판에 있는지는 버전에 따라 다르다(확인 필요)" · "오랫동안 불안정(nightly) 기능이었다(확인 필요)" → "Rust 1.92 에서도 불안정 기능(`linked_list_cursors`) … 안정판의 `LinkedList` 로는 이 O(1) 중간 삽입을 쓸 길이 없다" · "1.92 에서도, 2026-12 의 개발 판(1.103)에서도 불안정 … 안정판에서 쓰면 E0658" | 같은 파일 `#[unstable(feature = "linked_list_cursors", issue = "58533")] pub fn cursor_front` — `1.92.0` 태그와 `master`(`src/version` = 1.103.0) 모두. rustc 1.92(안정판)에서 `l.cursor_front()` 는 E0658 | 고침 |
| `2-summary.md`:298 ~ 300 | 사실 | `split_off` O(n) · `len` O(1) · `clear` O(n) 의 "(확인 필요)" → 표시를 떼고 "(표준 문서)" | 같은 파일 `split_off` "This operation should compute in *O*(*n*) time." · `len` "… in *O*(1) time." · `clear` "… in *O*(*n*) time." · 구조체의 `len: usize` 필드 | 고침 |
| `2-summary.md`:302 · 303 | 사실 | `Vec::append` 의 비용 · 할당기의 관리 비용 — "(확인 필요)" 그대로 | `Vec::append` 의 문서는 복잡도를 적지 않는다("Moves all the elements of `other` into `self`, leaving `other` empty."). 할당기의 몫은 할당기마다의 일이다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체 · 퀴즈 1 ~ 3 의 출력 · `append` 뒤 `list2` = `[]` · `list[2]` 는 E0608. 문서로 맞은 것: 「대부분 `Vec` 이나 `VecDeque` 를 쓰라」(모듈 문서 "NOTE: It is almost always better to use [`Vec`] or [`VecDeque`] because array-based containers are generally faster, more memory efficient, and make better use of CPU cache.") · `contains` O(n).

문장 다듬기: 0줄.

갈래별 수: 사실 8 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### rust-collections/07-binaryheap

본 것: `2-summary.md` 353줄 · `1-question.md` 168줄 · `3-answer.md` 310줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:115 | 사실 | 그림의 `vec![1..=8]` → `vec![1, 2, 3, 4, 5, 6, 7, 8]` | `vec![1..=8]` 은 Rust 에서 범위 하나를 담은 벡터다. 정답 코드는 `vec![1, 2, 3, 4, 5, 6, 7, 8]` 을 쓴다 | 고침 |
| `3-answer.md`:96(새 줄) · `2-summary.md`:253(새 줄) | 질문정답 | 퀴즈 8 의 정답 "안 된다" 에 "`iter()` 로 모든 원소를 훑어 직접 찾을 수는 있다. 다만 정해지지 않은 순서로 도는 O(n) 순회라, 힙이 곧바로 보여 주는 값이 아니다"를 덧붙이고, 같은 말을 정리 글 「어디서 틀리나 3」에도 넣음 | 질문은 "하나도 꺼내지 않고 … 알아낼 수 있나?"인데 `iter()` 로는 꺼내지 않고 찾을 수 있어 "안 된다"만으로는 틀린다. `std:alloc/src/collections/binary_heap/mod.rs` `iter` "Returns an iterator visiting all values in the underlying vector, in arbitrary order." · 실행: `[10, 5, 8, 3]` 의 힙에서 `iter()` 로 8 을 찾은 뒤에도 `len()` 은 4 | 고침 |
| `2-summary.md`:278 · `3-answer.md`:105 | 사실 · 질문정답 | "표준 라이브러리는 이 둘이 서로 맞기를 요구하므로 … (확인 필요)" → 문서가 요구하는 문장을 옮기고 표시를 뗌. 정답 9 의 "(확인 필요)" 도 뗌 | `std:core/src/cmp.rs` `PartialOrd` "The methods of this trait must be consistent with each other and with those of [`PartialEq`]. … 1. `a == b` if and only if `partial_cmp(a, b) == Some(Equal)`." · `Ord` "Implementations must be consistent with the [`PartialOrd`] implementation". 실행: priority 가 같고 이름이 다른 두 `Task` 는 `cmp` = `Equal`, `==` = `false` | 고침 |
| `2-summary.md`:299 · 350 | 사실 | "std 문서의 정확한 표기(평균 · 최악 구분)는 (확인 필요)" · "「평균 O(1), 최악 O(log n)」처럼 나누어 적는 것으로 안다 (확인 필요)" → `pop` 최악 O(log n) · `peek` O(1) · `from(Vec)` O(n) · `push` 기대 O(1)(오름차순으로만 넣는 최악에는 한 번당 O(log n) · 배열을 다시 잡는 한 번의 호출은 O(n)) | 위 14-heap-impl 의 292줄과 같은 문서 + "The worst case cost of a *single* call to `push` is *O*(*n*). The worst case occurs when capacity is exhausted and needs a resize." · `pop` "The worst case cost of `pop` on a heap containing *n* elements is *O*(log(*n*))." | 고침 |
| `2-summary.md`:300 | 낡음 | "`drain_sorted` 는 nightly 에서만 — … Rust 버전에 따라 달라질 수 있다 (확인 필요)" → "Rust 1.92 에서도, 2026-12 의 개발 판(1.103)에서도 불안정 기능(`binary_heap_drain_sorted`)이다" | 같은 파일 `#[unstable(feature = "binary_heap_drain_sorted", issue = "59278")]` — `1.92.0` 태그와 `master` 모두. 안정판 rustc 1.92 에서 E0658 | 고침 |
| `2-summary.md`:351 | 사실 | 내부 가변성의 논리 오류 "(확인 필요)" → 문서의 말(패닉 · 틀린 결과 · 끝나지 않음이 있을 수 있지만 UB 는 아님)을 덧붙임 | 같은 파일 "It is a logic error for an item to be modified in such a way that the item's ordering relative to any other item … changes while it is in the heap. … The behavior resulting from such a logic error is not specified, but will be encapsulated to the `BinaryHeap` that observed the logic error and not result in undefined behavior. This could include panics, incorrect results, aborts, memory leaks, and non-termination." | 고침 |
| `2-summary.md`:352 · 353 | 사실 | `PeekMut::pop` · `into_vec` 의 "(확인 필요)" → "(Rust 1.18 부터)" · "문서의 말로는 「정해지지 않은 순서」" | 같은 파일 `#[stable(feature = "binary_heap_peek_mut_pop", since = "1.18.0")]` · `into_vec` "in arbitrary order" · 실행: `PeekMut::pop` 이 10 을 꺼냄 | 고침 |
| `2-summary.md`:349 · 354 | 사실 | 같은 우선순위의 꺼내는 차례 · 다익스트라의 흔한 꼴 — "(확인 필요)" 그대로 | 14-heap-impl 의 같은 줄과 같다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체 — `[9, 4, 5, 1, 1, 3]`(정리 글의 교과서식 그림과 같다) · `9 5 4 3 1 1` · `Some(Reverse(1))` · `1 1 3 4 5` · `[1, 3, 5, 8, 9]` · 수정 후 `[8, 5, 1, 3]`(정리 글의 그림과 같다) · `Some(8)` · `Top-3: [91, 87, 73]` · 작업 10 → 8 → 5 → 1. 「문법」 절의 예도 컴파일된다. 읽어서 맞은 것: Top-K 표의 줄마다의 힙.

문장 다듬기: 0줄.

갈래별 수: 사실 7 · 질문정답 3 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### rust-collections/10-iterator-advanced

본 것: `2-summary.md` 402줄 · `1-question.md` 255줄 · `3-answer.md` 608줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:294 ~ 295 | 사실 | "그러면 힌트가 실제 남은 개수(0)와 크게 어긋나고, step 이 크면 뒤따르는 덧셈이 넘쳐 디버그 빌드에서 패닉할 수도 있다 (확인 필요)" → 두 경우를 갈라 적음: `StepRange::new(5, 0, 1)` 은 힌트가 `(18446744073709551611, Some(18446744073709551611))` · `0..20 step 3` 이 `current = 21` 까지 간 뒤에는 차이 −1 에 step 3 을 더하는 덧셈이 넘쳐 디버그는 `attempt to add with overflow` 패닉, 릴리스는 감싸 돌아 `(0, Some(0))` | 앞 글은 두 경우 모두 "아주 큰 수 → 힌트가 크게 어긋난다"로 읽혔는데, 끝까지 간 뒤의 경우는 큰 힌트가 나오지 않는다. 정답 코드의 `StepRange` 를 그대로 옮겨 rustc 1.92(64비트)로 돌림 — 디버그와 `-O` 둘 다. 범위를 넓혀도 같은지 보았다: 시작 · 끝 −40 ~ 40, step ±1 ~ ±12 와 ±1000 · 100000 의 비지 않은 범위 87,480개를 끝까지 돌린 뒤의 힌트 계산은 「차이 0 이라 0」(19,400)이거나 「덧셈이 넘침」(68,080)뿐이고 넘치지 않은 큰 수는 0개였으며, 감싸 돈 결과는 모두 0 이었다. 글에는 예로 든 두 경우만 적었다 | 고침 |
| `3-answer.md`:85 | 질문정답 | 정답 7 의 "step 이 크면 … 패닉할 수도 있다 (확인 필요)" · "같은 문제는 `0..20 step 3` 이 `current = 21` 까지 간 뒤에도 생긴다" → "음수 차이는 … 간 뒤에도 생긴다. 이때는 차이 −1 에 step 3 을 더하는 덧셈이 넘쳐, 디버그 빌드에서는 패닉하고 릴리스 빌드에서는 감싸 돌아 `(0, Some(0))`" | 위와 같다(「같은 문제」= 거의 무한한 힌트 로 읽히면 틀린다) | 고침 |
| `2-summary.md`:216 · 280 · 339 · `3-answer.md`:98 | 사실 · 질문정답 | "`fuse` 를 빼도 같은 결과일 것이다 (확인 필요)" 셋 → "같은 결과다(rustc 1.92 로 확인)" · 표의 "`vec::IntoIter` 구현 (확인 필요)" → "표준 라이브러리의 약속 — `vec::IntoIter` 가 `FusedIterator` 를 구현한다" | `std:alloc/src/vec/into_iter.rs` `impl<T, A: Allocator> FusedIterator for IntoIter<T, A> {}` · `std:core/src/iter/traits/marker.rs` "Calling next on a fused iterator that has returned `None` once is guaranteed to return [`None`] again." · 실행: `fuse` 없이 `Some(1), Some(2), Some(3), None, None` | 고침 |
| `2-summary.md`:337 | 사실 | "`Vec` 구현이 힌트를 쓰는 방식 — 트레이트는 「힌트」라고만 약속한다 (확인 필요)" → "(1.92 소스의 일반 경로는 첫 요소를 받은 뒤 적어도 하한 + 1 만큼 자리를 잡는다) — 트레이트 문서는 자리 잡기 같은 최적화에 쓰라는 「힌트」라고만 적는다" | `std:alloc/src/vec/spec_from_iter_nested.rs` `let (lower, _) = iterator.size_hint(); let initial_capacity = cmp::max(RawVec::<T>::MIN_NON_ZERO_CAP, lower.saturating_add(1));`(작은 원소는 하한이 0 이어도 최소 용량으로 잡힌다 — `i32` 에서 용량 4 로 확인. 길이를 믿을 수 있는 `TrustedLen` 이터레이터는 상한만큼 잡는 다른 경로다) · `std:core/src/iter/traits/iterator.rs` "`size_hint()` is primarily intended to be used for optimizations such as reserving space for the elements of the iterator" | 고침 |
| `2-summary.md`:341 | 사실 | "디버그 빌드는 보통 패닉, 릴리스 빌드는 보통 감싸 돈다 (확인 필요)" → "디버그 빌드는 패닉하고 `--release` 빌드는 감싸 돈다(The Rust Programming Language 3.2 절). 프로필의 `overflow-checks` 설정으로 바꿀 수 있다" | 위 14-heap-impl 의 250줄과 같은 책의 대목 · Cargo 책 「Profiles」의 `overflow-checks`(dev 는 `true`, release 는 `false` — <https://doc.rust-lang.org/cargo/reference/profiles.html>) | 고침 |
| `2-summary.md`:397 | 사실 | "`FusedIterator` … `fuse()` 를 거의 공짜로 만든다고 알려져 있다 (확인 필요)" → "구현하라고 표준 문서가 권한다 — … 이미 그런 이터레이터에 붙인 `fuse()` 는 성능 손해가 없다" | `std:core/src/iter/traits/marker.rs` "This trait should be implemented by all iterators that behave this way because it allows optimizing [`Iterator::fuse()`]. … If the iterator is already fused, the additional [`Fuse`] wrapper will be a no-op with no performance penalty." | 고침 |
| `2-summary.md`:398 · 399 · 401 · 403 | 사실 | `ExactSizeIterator` · `size_hint` 와 `unsafe` · `windows(n)` · `DoubleEndedIterator` 의 "(확인 필요)" → 표시를 뗌 | `std:core/src/iter/traits/exact_size.rs` "Returns the exact remaining length of the iterator." · `iterator.rs` "must not be trusted to e.g., omit bounds checks in unsafe code. An incorrect implementation of `size_hint()` should not lead to memory safety violations." · `std:core/src/slice/mod.rs` "Returns an iterator over all contiguous windows of length `size`. The windows overlap." · `iterator.rs` `fn rev(self) -> Rev<Self> where Self: Sized + DoubleEndedIterator` | 고침 |
| `2-summary.md`:400 | 사실 | "`VecDeque` 의 `pop_front` 가 흔한 대안이다 (확인 필요)" → "`Vec::remove` 의 문서도 앞에서 빼려면 `VecDeque::pop_front` 를 고려하라고 적는다" | `std:alloc/src/vec/mod.rs` `remove` "Because this shifts over the remaining elements, it has a worst-case performance of *O*(*n*). … If you'd like to remove elements from the beginning of the `Vec`, consider using [`VecDeque::pop_front`] instead." | 고침 |
| `2-summary.md`:188 | 이해 | 그림의 "1..10 의 참조를 내는 이터레이터" → "1 ~ 10 의 참조를 내는 이터레이터" | Rust 의 `1..10` 은 10 을 넣지 않는 범위라, 바로 아래 줄의 `[4, …, 10]` 과 어긋나게 읽힌다 | 고침 |
| `2-summary.md`:342 | 사실 | `println!` 의 인수가 왼쪽부터 차례로 평가된다 — "(확인 필요)" 그대로 | 실행 결과는 `Some(1), Some(2), Some(3), None, None` 으로 글과 같다. 다만 그 차례를 약속하는 문서의 문장은 열어 보지 않았다 | 확인하지 못함 |
| `2-summary.md`:402 | 사실 | `take_while` · `peekable` 의 권고 — "(확인 필요)" 그대로 | 「읽기 쉽다」는 평가의 서술이라 출처로 확인할 것이 아니다 | 확인하지 못함 |
| `1-question.md`:77 | 구조 | 질문 10 이 `first3` · `windows` 라는 변수 이름을 발췌 코드 없이 쓴다 — 같은 파일의 실습 시작 코드까지 읽어야 무엇인지 안다. 질문 앞에 `nums.iter()` · `data.into_iter()` 의 두 줄을 「질문용 발췌」로 넣는 안 | 질문의 글은 틀렸을 때만 고친다(불변식 2) — 정리 글 「동작 방식 (1)」에 답의 근거가 있어 풀 수는 있다 | 제안 |

돌려서 맞은 것: 정답 코드 전체(누적합 · 누적 평균 `[10.0, 15.0, 20.0, 21.25, 20.0, 22.5]` · `inspect` 꼬리표의 차례 · `by_ref` · 피보나치 15개 · `Some(1346269)` · `StepRange` 둘 · 창 넷 · `from_fn` · `successors` · `repeat` · `once + chain`) · 「문법」 절의 `Countdown`(`[3, 2, 1]` · `[5, 4]` · `[3, 2, 1]`) · 퀴즈 8(`[1, 3]`) · `size_hint` 의 `(7, Some(7))` · `(5, Some(5))` · step 0 의 `(0, Some(0))` · 퀴즈 6(다 떨어진 `Windowed` 는 `None` 을 세 번 낸 뒤 — 버퍼 `[5, 6]` → `[6]` → `[]` — 네 번째 호출에서 `removal index (is 0) should be < len (is 0)` 패닉) · `size` 0 의 `Windowed` 는 둘째 호출에서 패닉 · `.fuse()` 로 감싸면 열두 번을 불러도 `None` · `iter.take(3)` 뒤의 `iter.collect()` 는 E0382 · `Fibonacci` 는 92개를 내고 끝난다(내지 못한 것은 상태에 남은 두 값 7540113804746346429 · 12200160415121876738 — 「어디서 틀리나 3」의 "마지막 것들"과 맞는다). 문서로 맞은 것: `size_hint` 의 기본값 `(0, None)` · `None` 뒤의 `next`("calling `next()` again may or may not eventually start returning [`Some(Item)`] again at some point").

문장 다듬기: 0줄.

갈래별 수: 사실 12 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### 묶음 01 의 끝

- 검사: `check_notes.py --all` 901 PASS / 0 FAIL(시작 전과 같다) · `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL) · `gen_area_readme.py --check` 통과 · 검사기와 동기화 스크립트의 테스트 통과.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `origin/main` 과의 diff 에 제목 줄의 변화 0 · 질문 수(9 · 9 · 8 · 10 · 10)와 정답 수가 고치기 전과 같음 · 파일 목록 같음 · `1-question.md` 는 다섯 주제 모두 고치지 않음.
- 이 갈래에서 되풀이되는 꼴: ① 글마다 「구현 세부사항 대 언어 보장」 표와 「더 들어가면」에 `(확인 필요)` 가 열 개 안팎 있다 — 대부분 표준 라이브러리의 문서 주석 한 줄로 확인된다. ② 원본 과제의 팁이 옛 구현을 말한다(정렬의 TimSort · pdqsort). ③ 「nightly 에서만」 같은 서술은 판마다 다시 보아야 한다. ④ 정리 글의 「문법」 예가 에디션 2021 의 동작에 기대는데 질문 글의 「확인 방법」은 에디션 없는 `rustc` 를 든다. ⑤ 넘침의 서술이 "패닉할 수도 있다"로 뭉뚱그려져 있다 — 디버그와 릴리스를 둘 다 돌려 갈라 적는다. ⑥ 퀴즈가 발췌 코드 없이 실습 코드의 이름을 쓴다(제안으로만).
