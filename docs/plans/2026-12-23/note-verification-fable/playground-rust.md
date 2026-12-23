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

## 묶음 02 (2026-12-24) — rust-error-concurrency 04, rust-io 02 · 05 · 09 · 12

기준 `origin/main` = `8f8ba0c5a`(묶음 01 의 커밋 위에 이었다). 검사기 기준 수(시작 전) 901 PASS / 0 FAIL.

출처의 줄임(이 묶음에서 더한 것) — `anyhow:<경로>` 는 <https://github.com/dtolnay/anyhow/blob/master/> (받은 때의 판 1.0.105) · `csv:<경로>` 는 <https://github.com/BurntSushi/rust-csv/blob/master/> (1.4.0) · `tempfile:<경로>` 는 <https://github.com/Stebalien/tempfile/blob/master/> (3.27.0) 아래의 파일이다. 「돌림」은 rustc 1.92.0(64비트 Linux)으로 컴파일해 돌린 것이다.

### rust-error-concurrency/04-anyhow

본 것: `2-summary.md` 347줄 · `1-question.md` 210줄 · `3-answer.md` 362줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:261 ~ 264 | 사실 | "`Box<dyn Error>` 자체는 `Error` 를 구현하지 않는 것으로 안다 — 그렇다면 이 줄은 컴파일되지 않는다(확인 필요)" → "구현하지 않는다 — 그래서 이 줄은 컴파일되지 않는다(E0599)". `map_err` 로 바꾸는 방법 · 실제 anyhow 가 이 경우를 따로 다룬다는 서술의 "(확인 필요)"를 떼고 근거를 적음 | 돌림: 정답 코드 그대로는 `error[E0599]: the method with_context exists for enum Result<u32, Box<dyn Error>>, but its trait bounds were not satisfied … trait bound Box<dyn std::error::Error>: std::error::Error was not satisfied`. `std:alloc/src/boxed.rs` `impl<E: Error> Error for Box<E>`(크기가 정해진 `E` 만). `anyhow:src/context.rs` — 비공개 트레이트 `ext::StdError` 를 `E: std Error + Send + Sync + 'static` 과 `anyhow::Error` 양쪽에 구현하고 `impl<T, E> Context<T, E> for Result<T, E> where E: ext::StdError + Send + Sync + 'static` | 고침 |
| `2-summary.md`:264 · `3-answer.md`:354 | 사실 | (없던 것) → 정답 코드에 컴파일을 막는 곳이 하나 더 있음을 적음: `fn find_user(users: &[User], name: &str) -> Result<&User>` 는 E0106, `<'a>` 수명을 적어야 한다. 「풀이 요점」의 주의 줄을 두 오류와 고친 뒤의 실제 출력으로 고쳐 씀 | 돌림: `error[E0106]: missing lifetime specifier … this function's return type contains a borrowed value, but the signature does not say whether it is borrowed from users or name`. 두 곳을 고친 판은 컴파일되고 `성공: Alice(30세)` · `실패: 이름이 비어있습니다` · `실패: 'Alice' 사용자 생성 중: 나이가 비현실적입니다: 300` · `실패: 'Bob' 사용자 생성 중: 나이 파싱 실패: invalid digit found in string` · `items.get(5): Err("인덱스 범위 초과")` · `완료` 를 찍는다 | 고침 |
| `2-summary.md`:210 · `3-answer.md`:49 | 질문정답 | "그 전제가 의심스러운 까닭은 「어디서 틀리나 4」에 있다" · "컴파일 문제가 없다는 전제 위에 있다" → "원본 코드 그대로는 컴파일되지 않는다 — 두 곳을 고친 뒤의 흐름이다" | 위 두 줄과 같다 — 정리 글 · 정답이 같은 사실을 같은 말로 적도록 맞춤 | 고침 |
| `2-summary.md`:268 | 이해 | "한글 이름은 17글자만 넘어도(51바이트) 걸린다" → "17글자만 되어도(51바이트) 걸린다" | 17글자가 곧 51바이트라 「넘어도」가 맞지 않는다. 돌림: 한글 16글자는 통과, 17글자는 `이름이 너무 깁니다: 51 글자`, 20글자는 `60 글자`(퀴즈 7 의 정답과 같다) | 고침 |
| `2-summary.md`:289 · `3-answer.md`:13 | 사실 | `ParseIntError` 의 문구 "(확인 필요)" → "Rust 1.92 에서 `invalid digit found in string` — 문구는 약속이 아니다" | `std:core/src/num/error.rs` `IntErrorKind::InvalidDigit => "invalid digit found in string"` · 돌림 | 고침 |
| `2-summary.md`:290 | 사실 | 문자열로 만든 `Box<dyn Error>` 의 `{:?}` 모양 "(확인 필요)" → "문자열의 `Debug` 꼴(따옴표가 붙는다)" | 돌림: `let e: Box<dyn Error> = "문자열 에러".into(); println!("{:?}", e)` → `"문자열 에러"` | 고침 |
| `2-summary.md`:343 | 사실 | `main` 이 `Err` 를 돌려줄 때 "(확인 필요)" → "표준 에러에 `Error: ` 뒤로 `Debug` 형식 · 실패 종료 코드(Linux 에서 1)" | `std:std/src/process.rs` `impl<T: Termination, E: fmt::Debug> Termination for Result<T, E>` — `io::attempt_print_to_stderr(format_args_nl!("Error: {err:?}")); ExitCode::FAILURE` · 돌림: `Error: ParseIntError { kind: InvalidDigit }` · 종료 코드 1 | 고침 |
| `2-summary.md`:344 ~ 346 | 사실 | `anyhow::Error` 의 `Debug` 의 `Caused by:` · context 뒤의 `downcast_ref` · `{:#}` 의 한 줄 — "(확인 필요)"를 뗌(`{}` 는 맨 바깥 설명만 찍는다는 말을 덧붙임) | `anyhow:src/lib.rs` "To print causes as well using anyhow's default formatting of causes, use the alternate selector "{:#}"." · "The Debug format "{:?}" includes your backtrace if one was captured. Note that this is the representation you get by default if you return an error from `fn main`" · 예 `Error: Failed to read instrs from ./path/to/instrs.json / Caused by: No such file or directory (os error 2)` · 「Effect on downcasting」 절 "Anyhow's context supports both of the following use cases" | 고침 |
| `2-summary.md`:347 · 348 | 사실 | `bail!` = `return Err(anyhow!(…))` · `Send + Sync` — "(확인 필요)"를 떼고 "`anyhow::Error` 는 담는 에러에 `Send` · `Sync` · `'static` 을 요구한다"를 덧붙임 | `anyhow:src/macros.rs` "This macro is equivalent to `return Err(anyhow!($args...))`" · `anyhow:src/lib.rs` "`Error` requires that the error is `Send`, `Sync`, and `'static`." | 고침 |
| `1-question.md`:155 · `3-answer.md`:251 | 구조 | 시작 코드와 정답 코드의 `find_user` 시그니처 · `create_user` 의 `with_context` 줄이 그대로라 「확인 방법」(`rustc anyhow.rs`)대로 하면 컴파일되지 않는다. 정답 코드는 원본 과제의 주석판을 옮긴 것이라 이 글에서 고치지 않고 「풀이 요점」에 고치는 법만 적었다. 원본 과제의 코드를 고친 뒤 두 코드 블록을 다시 옮기는 안 | 위 E0599 · E0106 | 제안 |

돌려서 맞은 것(두 곳을 고친 판으로): 퀴즈 1(`나이 파싱 실패: invalid digit found in string`) · 퀴즈 2(`나이는 0보다 커야 합니다: 0` · `"-5"` 는 파싱 실패) · 퀴즈 3(`완료`) · 퀴즈 6(`()` 를 돌려주는 `main` 안의 `ensure!` 는 E0308 `expected (), found Result<_, _>`) · 퀴즈 7(60 > 50) · 「문법」 절의 `check_port`(`Ok(80)` · `Err("포트는 0일 수 없다")` · `Err("포트 파싱 실패: invalid digit found in string")`). 문서로 맞은 것: 「anyhow 는 앱, thiserror 는 라이브러리」(`anyhow` README "Use Anyhow if you don't care what error type your functions return, you just want it to be easy. This is common in application code. Use thiserror if you are a library that wants to design your own dedicated error type(s)").

문장 다듬기: 0줄.

갈래별 수: 사실 7 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### rust-io/02-bufread-bufwrite

본 것: `2-summary.md` 329줄 · `1-question.md` 202줄 · `3-answer.md` 337줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:274 | 사실 | 기본 버퍼 8KB "바뀔 수 있다(확인 필요)" → "표준 문서가 「지금은 8 KiB 이고 뒤에 바뀔 수 있다」고 적는다" | `std:std/src/io/buffered/bufreader.rs` · `bufwriter.rs` "Creates a new `BufReader<R>` with a default buffer capacity. The default is currently 8 KiB, but may change in the future." | 고침 |
| `2-summary.md`:325 | 사실 | `BufWriter::into_inner()` 의 "(확인 필요)"를 뗌 | `std:std/src/io/buffered/bufwriter.rs` "The buffer is written out before returning the writer." · "An `Err` will be returned if an error occurs while flushing the buffer." | 고침 |
| `2-summary.md`:326 | 사실 | `lines()` 가 `\r\n` 의 `\r` 까지 지운다 "(확인 필요)"를 뗌 | `std:std/src/io/mod.rs` "Each string returned will *not* have a newline byte (the `0xA` byte) or `CRLF` (`0xD`, `0xA` bytes) at the end." · 돌림: `"ab\r\ncd\n"` 을 「문법」 절의 `copy_upper` 로 옮기면 `"AB\nCD\n"` | 고침 |
| `2-summary.md`:327 | 사실 | 큰 읽기는 내부 버퍼를 거치지 않는다 "(확인 필요)" → "(Rust 1.92 의 구현 — 문서의 약속은 아니다)" · "버퍼보다 크고" → "버퍼 크기 이상이고" | `std:std/src/io/buffered/bufreader.rs` 의 `read` 안 주석 "If we don't have any buffered data and we're doing a massive read (larger than our internal buffer), bypass our internal buffer entirely." — 문서 주석이 아니라 구현의 주석이라 그렇게 한정해 적었다. 조건식은 `buf.len() >= self.capacity()` 라 크기가 같을 때도 거치지 않는다 | 고침 |
| `2-summary.md`:328 | 사실 | "표준 출력도 버퍼링된다 … (확인 필요)" → "(줄 단위 — 개행마다 내보낸다)" 를 밝히고 표시를 뗌 | `std:std/src/io/stdio.rs` "By default, the handle is line-buffered when connected to a terminal, meaning it flushes automatically when a newline (`\n`) is encountered." · `Stdout` 의 필드 `LineWriter<StdoutRaw>` | 고침 |
| `2-summary.md`:329 | 사실 | `lines()` 는 줄마다 새 `String` 을 할당한다 "(확인 필요)"를 뗌 | `std:std/src/io/mod.rs` `impl<B: BufRead> Iterator for Lines<B>` 의 `next` — `let mut buf = String::new(); match self.buf.read_line(&mut buf)` | 고침 |
| `2-summary.md`:268 | 사실 | 「얼마나 빨라지는지는 파일 크기 · 읽기 크기 · 운영체제에 따라 다르다 (확인 필요)」 — 그대로 | 재어 보아야 하는 서술이다. 이 묶음에서는 재지 않았다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(처음 5줄 · `읽은 바이트: 25` · 세그먼트 100개 · `':' 까지: 12 bytes -> "라인 0001:"` · `총 2685바이트, 42개 청크` · 에러 로그 둘 · `에러 수: 2`) · 퀴즈 1(`"라인 0001: 데이터_7\n라인 0002: 데이터_14"`) · 퀴즈 2 · 퀴즈 3(`"라인 0001:"` 과 `split(b':')` 의 `"라인 0001"`) · UTF-8 이 아닌 줄에서 `lines()` 는 `Err(InvalidData)`. 읽어서 맞은 것: 「6번째 줄까지는 읽힌다」(정답 코드가 `line?` 뒤에 `i >= 5` 를 본다). 문서로 맞은 것: `Drop` 때의 flush 는 에러를 버린다(`bufwriter.rs` "It is critical to call `flush` before `BufWriter<W>` is dropped. Though dropping will attempt to flush the contents of the buffer, any errors that happen in the process of dropping will be ignored.").

문장 다듬기: 0줄.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### rust-io/05-stdin-stdout

본 것: `2-summary.md` 368줄 · `1-question.md` 191줄 · `3-answer.md` 333줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:296 · 297 · 310 | 사실 | 원본 팁 「stdin 은 기본적으로 줄 버퍼링된다」에 대해 "터미널이 … 때문일 수 있고 … 따로 봐야 한다(확인 필요)" · 표의 "의심스러운 주장 … (확인 필요)" → "Rust 의 stdin 은 줄 버퍼가 아니라 `BufReader`(덩어리 버퍼)다. 한 줄씩 들어오는 것은 터미널의 기본 모드(canonical 모드) 때문이다" · 표는 "맞지 않는다" | `std:std/src/io/stdio.rs` `pub struct Stdin { inner: &'static Mutex<BufReader<StdinRaw>> }` · "Each handle is a shared reference to a global buffer of input data to this process." · Linux `termios(3)` "In canonical mode: Input is made available line by line. An input line is available when one of the line delimiters is typed (NL, EOL, EOL2; or EOF at the start of line)" — 엔터 말고 입력 끝 키로도 넘어간다 (<https://man7.org/linux/man-pages/man3/termios.3.html>) | 고침 |
| `2-summary.md`:309 | 사실 | "stdout 이 줄 버퍼링이다 — 현재 구현(문서화된 동작인지 버전별로 확인 필요)" → "표준 문서가 「터미널에 이어져 있으면 기본으로 줄 버퍼링」이라고 적는다. 터미널이 아닐 때의 방식은 문서가 말하지 않는 구현 세부" | `std:std/src/io/stdio.rs` "By default, the handle is line-buffered when connected to a terminal, meaning it flushes automatically when a newline (`\n`) is encountered. For immediate output, you can manually call the `flush` method." | 고침 |
| `2-summary.md`:367 | 사실 · 낡음 | "터미널이 아닐 때(파이프 · 파일)도 줄 버퍼링으로 동작하는 것으로 안다 — C 의 stdio 와 다를 수 있다(확인 필요)" → "Rust 1.92 에서는 줄 버퍼링으로 동작한다 — 소스에 고칠 일 메모가 있어 뒤 판에서 바뀔 수 있다. C 와 같은지는 확인하지 않았다(확인 필요)" | 같은 파일 `// FIXME: this should be LineWriter or BufWriter depending on the state of stdout (tty or not).` · `inner: &'static ReentrantLock<RefCell<LineWriter<StdoutRaw>>>` — 2026-12-24 의 `master` 도 같다. 돌림: 표준 출력을 파이프와 `/dev/null` 로 돌린 채 `print!("A")` → 1.5초 → `println!("B")` → 1.5초 → `print!("C")` 를 하면 `write(1, "AB\n", 3)` 이 1.5초에, `write(1, "C", 1)` 이 끝날 때 나간다. C 쪽은 열지 않았다 | 고침(C 와의 비교는 확인하지 못함) |
| `2-summary.md`:366 | 사실 | stdout 잠금은 재진입 잠금 "…멈추지 않는 것으로 안다(확인 필요)" → "멈추지 않는다(정답 코드도 끝까지 돈다)" | 같은 파일 `ReentrantLock` · 돌림: 정답 코드의 `stdout_buffering_demo`(잠금을 쥔 `BufWriter` 가 살아 있는 채 `println!`)가 멈추지 않고 끝난다 | 고침 |
| `2-summary.md`:363 ~ 365 | 사실 | `read_line` 은 덧붙인다 · EOF 에서 `Ok(0)` · `BufWriter` 의 drop — "(확인 필요)"를 뗌 | 같은 파일 `Stdin::read_line` "Previous content of the buffer will be preserved. To avoid appending to the buffer, you need to `clear` it first." · `std:std/src/io/mod.rs` "If this function returns `Ok(0)`, the stream has reached EOF." · 돌림: 입력 `ab\n` 뒤 둘째 `read_line` 은 0. `bufwriter.rs` 의 문장은 위 02 주제와 같다 | 고침 |
| `2-summary.md`:368 · 369 | 낡음 | "최근 Rust 에는 `io::read_to_string` … (도입 버전 확인 필요)" · "`Stdin::lines()` … 최근 버전에 있다(도입 버전 확인 필요)" → "Rust 1.65 부터" · "Rust 1.62 부터" | `std:std/src/io/mod.rs` `#[stable(feature = "io_read_to_string", since = "1.65.0")]` · `std:std/src/io/stdio.rs` `#[stable(feature = "stdin_forwarders", since = "1.62.0")]` | 고침 |
| `2-summary.md`:239 | 이해 | 「문법」 예의 `use` 줄 풀이에 "(위 예는 `lines()` 를 쓰지 않아 `BufRead` 에 「쓰지 않는 import」 경고가 붙는다)"를 덧붙임 | 돌림: `warning: unused import: BufRead`. 풀이는 「`lines()` 용 `BufRead`」라고 적는데 예에는 `lines()` 가 없다 | 고침 |
| `3-answer.md`:18 | 사실 | 퀴즈 1 의 `ParseIntError` 문구 "추론한 것이다(확인 필요)" → "문구다(Rust 1.92 — 구현의 것이라 바뀔 수 있다)" | `std:core/src/num/error.rs` · 돌림: `Err("파싱 에러: invalid digit found in string")` | 고침 |

돌려서 맞은 것: 정답 코드 전체 · 퀴즈 1 ~ 3(`[10, 20, 30] []` · `abc` · `200` · `25` · `-3` 의 네 줄) · `"42\n".parse::<i32>()` 는 `Err` · 「문법」 절의 예(`3 4 x 5` → `합: 12`). 읽어서 맞은 것: 「`println!` 은 자동 flush」의 풀이(「어디서 틀리나 8」 — `LineWriter` 가 개행에서 내보낸다는 위 문서와 맞는다).

문장 다듬기: 0줄.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### rust-io/09-serde-csv

본 것: `2-summary.md` 351줄 · `1-question.md` 212줄 · `3-answer.md` 373줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:347 | 사실 | "`csv` 크레이트는 헤더 이름과 구조체 필드 이름을 맞춰 매핑하는 것으로 알려져 있어 … (확인 필요)" → "헤더가 있으면 이름으로 맞춘다 … 대신 이름이 글자까지 같아야 한다 — 쉼표 뒤에 공백이 있는 이 예제 데이터는 「필드가 없다」는 에러가 난다" | `csv:src/reader.rs` "Tuples and tuple structs decode their fields in the order that they are defined. Structs will do the same only if `has_headers` has been disabled using `ReaderBuilder`, otherwise, structs and maps are deserialized based on the fields defined in the header row." · 돌림(csv 1.4.0 · serde 1): 컬럼 차례를 `salary,name,active,department` 로 바꿔도 `Employee` 로 읽힌다 · `name, department, salary, active` 는 `CSV deserialize error: record 1 (line: 2, byte: 33): missing field department` | 고침 |
| `2-summary.md`:348 | 사실 | "`trim` 설정이 `ReaderBuilder` 에 있다고 알려져 있다 (확인 필요)" → "있다 — `.trim(csv::Trim::All)` 을 켜면 공백 낀 헤더와 값도 읽힌다" | `csv:src/reader.rs` `pub fn trim(&mut self, trim: Trim)` "Whether fields are trimmed of leading and trailing whitespace or not. By default, no trimming is performed." · 돌림: 같은 데이터가 `Ok(Employee { name: "Alice", department: "Eng", salary: 95000.0, active: true })` | 고침 |
| `2-summary.md`:346 | 사실 | `Deserialize` · `Serialize` derive 가 있어야 한다 "(확인 필요)"를 떼고, "크레이트와 쓸 수 없다" → "이 두 메서드에 쓸 수 없다"(derive 없이도 `StringRecord` 로는 읽고 쓸 수 있다) | `csv:src/reader.rs` `pub fn deserialize<D>(&mut self) … where D: DeserializeOwned` · `csv:src/writer.rs` `pub fn serialize<S: Serialize>(&mut self, record: S)` | 고침 |
| `2-summary.md`:349 | 사실 | RFC 4180 · 따옴표는 두 번 겹쳐 적는다 "(확인 필요)" → "따옴표로 감싼 값 안의 따옴표는 두 번 겹쳐 적는다" | RFC 4180 2절 7항 "If double-quotes are used to enclose fields, then a double-quote appearing inside a field must be escaped by preceding it with another double quote." (<https://www.rfc-editor.org/rfc/rfc4180.txt>) · 돌림: `csv` 의 `Writer` 가 `Seoul, "Korea"` 를 `"Seoul, ""Korea"""` 로 쓰고 `Reader` 가 되읽는다 | 고침 |
| `2-summary.md`:350 | 사실 | `to_csv_row` 에 "경고를 낼 수 있다 (확인 필요)" → "쓰이지 않는 메서드라는 경고를 낸다(컴파일은 된다)" | 돌림: `warning: method to_csv_row is never used` | 고침 |
| `2-summary.md`:351 | 사실 | 고유 메서드 `to_string` 과 `Display` — "(확인 필요)"를 뗌 | 정답 코드의 `CsvWriter` 는 `impl Display` 없이 `fn to_string(&self) -> String` 을 직접 가진다(읽음). `Display` 를 구현한 타입이 `{}` 로 찍히는 것은 언어의 기본 동작이다 | 고침 |
| `2-summary.md`:163 | 사실 | "평균은 87600 이다(직접 계산한 값 — 실행하지 않음)" → "(정답 코드를 돌려도 `평균 급여: 87600` 이 찍힌다)" | 돌림: `평균 급여: 87600` · `Engineering 부서: 3명, 평균 급여: 95000` · `Marketing 부서: 2명, 평균 급여: 76500` · `활성 직원: 4/5` | 고침 |
| `2-summary.md`:299 | 사실 | `f64` 의 Display · Debug 의 꼴 — 돌려 확인한 동작임을 적고, 「규칙이 문서로 보장되는 범위는 확인 필요」는 그대로 | 돌림: `95000.0_f64` 는 `{}` 로 `95000`, `{:?}` 로 `95000.0`. 그 규칙을 약속하는 문서 문장은 찾지 않았다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(헤더 · 행 수 5 · 이름 다섯 · 쓰기 결과의 `Alice,Engineering,95000,true` 꼴) · 퀴즈 1(`["id", "name"]` · `2`) · 퀴즈 2(`Ok(false)` · `true`) · 퀴즈 3(`"name,salary\nAlice,95000\n"`) · 퀴즈 5(다섯 칸 `["Kim", "\"Seoul", "Korea\"", "50000.0", "true"]` · `salary 파싱 에러`) · 퀴즈 7(칸이 셋인 행의 맵은 키 3개) · `"1"` · `"TRUE"` 는 `bool` 로 파싱되지 않는다 · 없는 컬럼 이름은 빈 `Vec` · 「문법」 절의 예(`["a", "b"] 2 Ok(1.0) false`) · `HashMap` 의 맵을 찍은 키 차례가 행마다 다르다. `csv` 크레이트의 `has_headers(false)` · `delimiter(b'\t')` 도 돌려 보았다(`StringRecord(["a", "b"])`).

문장 다듬기: 0줄.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### rust-io/12-tempfile

본 것: `2-summary.md` 339줄 · `1-question.md` 215줄 · `3-answer.md` 367줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:286 | 사실 | 원본 주석 「`flush()` → 디스크에 즉시 반영」에 대해 "의심스럽다 — … `flush` 가 하는 일이 거의 없고 … `sync_all` 의 일로 알려져 있다 (확인 필요)" → "맞지 않는다 — `flush` 가 Unix 와 Windows 에서 지금은 아무 일도 하지 않는다고 표준 문서가 적는다. 디스크까지 내려보내는 것은 `sync_all` 의 일이다" | `std:std/src/fs.rs` `impl Write for &File` 의 `flush` "Since a `File` structure doesn't contain any buffers, this function is currently a no-op on Unix and Windows. Note that this may change in the future." · `sync_all` "Attempts to sync all OS-internal file content and metadata to disk." · `std:std/src/sys/fs/unix.rs` `pub fn flush(&self) -> io::Result<()> { Ok(()) }` | 고침 |
| `2-summary.md`:281 · 336 | 사실 | `drop` 이 불리는 경우 "프로세스가 강제로 끝나는 경우는 별개다 (확인 필요)" · "`process::exit` · `panic = "abort"` · 신호 … 임시 파일이 남는다 (확인 필요)" → 표시를 떼고 "패닉이 스택을 되감을 때는 불린다"를 덧붙임 | `std:std/src/process.rs` `exit` "Note that because this function never returns, and that it terminates the process, no destructors on the current stack or any other thread's stack will be run." · 돌림(정답 코드의 `TempDir` 로): 정상 종료 = 지워짐 · `process::exit(0)` = 남음 · 기본 빌드의 `panic!` = 지워짐 · `-C panic=abort` 의 `panic!` = 남음 · `SIGTERM` = 남음 | 고침 |
| `2-summary.md`:273 ~ 275 | 사실 · 이해 | "`target.parent()` 는 `unwrap_or(Path::new("."))` 로 현재 디렉토리를 대신 쓴다" → "`None` 이면 … 대신 쓴다. 다만 `None` 인 것은 루트 · 드라이브 접두사로 끝나는 경로와 빈 경로뿐이고(이런 경로는 파일 이름도 없어 다음 `unwrap()` 에서 패닉), 이름만 있는 경로의 `parent()` 는 빈 경로 `Some("")` 다 — 결과는 같다" | `std:std/src/path.rs` `parent` "Returns `None` if the path terminates in a root or prefix, or if it's the empty string." · `file_name` "Returns `None` if the path terminates in `..`." — 구현은 마지막 조각이 `Component::Normal` 일 때만 `Some` 이라 접두사로 끝나도 `None` · 돌림: `Path::new("config.json").parent()` = `Some("")` · `Path::new("/").parent()` = `None` · `Path::new("").parent()` = `None` · `Path::new("a/..").file_name()` · `Path::new("/").file_name()` · `Path::new("").file_name()` 모두 `None`. 앞 글은 이름만 있는 경로가 `"."` 갈래로 간다고 읽혔다 | 고침 |
| `2-summary.md`:262 · `3-answer.md`:69 | 사실 | "다른 파일시스템일 수 있고, 그러면 원자적 교체를 기대할 수 없다" 뒤에 "`fs::rename` 은 새 이름이 다른 마운트 지점에 있으면 아예 실패한다(Linux 에서는 `CrossesDevices`)"를 덧붙임 | `std:std/src/fs.rs` `rename` "This will not work if the new name is on a different mount point." · POSIX `rename()` "[EXDEV] The links named by new and old are on different file systems and the implementation does not support links between file systems." (<https://pubs.opengroup.org/onlinepubs/9699919799/functions/rename.html>) · 돌림: 디스크의 임시 디렉토리에서 메모리 파일시스템으로 `fs::rename` → `Err(CrossesDevices)`(os error 18) | 고침 |
| `2-summary.md`:284 · 338 · `3-answer.md`:63 | 사실 | 열린 파일을 지우는 일 — "운영체제마다 다르다 (확인 필요)" → "Linux 에서는 열린 채로도 지워진다. 표준 문서는 「플랫폼에 따라 … 즉시 삭제를 막을 수 있다」고만 적는다". 「더 들어가면」은 Windows 쪽에만 "(확인 필요)"를 남김. 정답 5 의 "(확인 필요) 항목에 기댄다"를 그에 맞춤 | `std:std/src/fs.rs` `remove_file` "Note that there is no guarantee that the file is immediately deleted (e.g., depending on platform, other open file descriptors may prevent immediate removal)." · 돌림: 열린 `File` 이 있는 경로에 `remove_file` → `Ok(())`, 그 뒤 그 핸들에 `write_all` → `Ok(())`. Windows 는 돌릴 수 없었다 | 고침(Windows 는 확인하지 못함) |
| `2-summary.md`:285 | 사실 | PID 의 재사용 "(확인 필요)" → "(POSIX: 프로세스 ID 는 그 프로세스가 살아 있는 동안 유일하다)" | POSIX 기본 정의 3.300 "Process ID — The unique positive integer identifier representing a process during its lifetime." · 3.301 "Process Lifetime — The period of time that begins when a process is created and ends when its process ID is returned to the system." (<https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap03.html>) | 고침 |
| `2-summary.md`:337 | 사실 | `create_new(true)` · `create_dir` 는 있으면 실패 · `create_dir_all` 은 있어도 성공 "…으로 알려져 있다 (확인 필요)" → 표시를 뗌 | `std:std/src/fs.rs` `create_new` "Sets the option to create a new file, failing if it already exists." · 돌림: `create_dir` 두 번째 = `Err(AlreadyExists)` · `create_dir_all` 두 번째 = `Ok(())` · 있는 파일에 `create_new(true)` = `Err(AlreadyExists)` | 고침 |
| `2-summary.md`:340 | 사실 | 이름 없는 임시 파일이 「더 안전하다고 알려져 있다 … (확인 필요)」 → 크레이트 문서의 말로 고쳐 적음(경로에 기대지 않는다 · 마지막 핸들이 닫히면 OS 가 지운다) | `tempfile:src/lib.rs` "`tempfile()` relies on the OS to remove the temporary file once the last handle is closed. `TempDir` and `NamedTempFile` both rely on Rust destructors for cleanup." · "In the presence of pathological temporary file cleaner, relying on file paths is unsafe … This isn't an issue for `tempfile` as it doesn't rely on file paths." | 고침 |
| `2-summary.md`:341 | 낡음 | "`TempDir` 에는 자동 삭제를 끄는 메서드가 따로 있다 (이름 · 버전 확인 필요)" → "`keep()`(3.20 에서 `into_path()` 의 이름을 바꾼 것)과 `disable_cleanup(true)`(3.20 에 더해짐)" | `tempfile:CHANGELOG.md` 3.20.0 "Rename `TempDir::into_path` (via deprecation) to `TempDir::keep` to mirror `NamedTempFile::keep`." · "Add `TempDir::disable_cleanup`, `NamedTempFile::disable_cleanup`, and `TempPath::disable_cleanup`" · `tempfile:src/dir/mod.rs` `pub fn keep(mut self) -> PathBuf` · `pub fn disable_cleanup(&mut self, disable_cleanup: bool)` | 고침 |
| `2-summary.md`:287 · 339 | 사실 | 전원 장애 때 새 파일이 비어 있을 수 있다 · `sync_all` 뒤 `rename` 하고 디렉토리도 동기화하라는 권고 — "(확인 필요)" 그대로 | 그 권고를 적은 1차 출처(파일시스템 문서)를 열지 않았다. POSIX `rename()` 은 내구성을 말하지 않는다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(끝난 뒤 임시 디렉토리가 남지 않는다) · 퀴즈 1(`안: true` · `밖: false`) · 퀴즈 2(`output_0.tmp` · `output_1.tmp` · 다시 `output_0.tmp`) · 퀴즈 3(`.config.json.tmp` 는 남지 않는다) · 퀴즈 4 · `let _ = TempDir::new(..)?` 는 그 자리에서 지워지고 `_guard` 는 살아 있다 · 「문법」 절의 예(`hi` 를 찍고 파일이 지워진다). 문서로 맞은 것: `rename` 의 원자성(POSIX "a link named new shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by new or old before the operation began").

문장 다듬기: 0줄.

갈래별 수: 사실 8 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 3.

### 묶음 02 의 끝

- 불변식 1 의 기계 확인: 다섯 주제 모두 `origin/main` 과의 diff 에 제목 줄의 변화 0 · 질문 수(9 · 9 · 9 · 10 · 10)와 정답 수가 고치기 전과 같음 · 파일 목록 같음 · `1-question.md` 는 다섯 주제 모두 고치지 않음.
- 이 묶음에서 새로 보인 꼴: ① 정답 코드가 컴파일되지 않는 주제가 있다(anyhow — 글이 한 곳을 의심만 했고 실제로는 두 곳이다). 정답 코드는 먼저 그대로 컴파일해 본다. ② 원본 과제의 팁 · 주석이 틀린 곳(「stdin 은 줄 버퍼링」 · 「`flush()` → 디스크에 즉시 반영」)을 글이 "의심스럽다(확인 필요)"로 남겨 두었다 — 표준 라이브러리 소스의 구조체 정의와 문서 주석으로 판정된다. ③ 바깥 크레이트(anyhow · csv · tempfile)의 서술은 크레이트 저장소의 문서 주석과 CHANGELOG 로, csv 는 저장소 밖 임시 프로젝트에서 돌려 확인했다. ④ 「도입 버전 확인 필요」는 소스의 `#[stable(since = …)]` 한 줄로 끝난다. ⑤ 운영체제에 따라 갈리는 서술은 Linux 쪽만 돌려 확인하고 다른 쪽은 표시를 남겼다.
- 검사: `check_notes.py --all` 901 PASS / 0 FAIL(시작 전과 같다) · `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL) · `gen_area_readme.py --check` 통과 · 검사기의 테스트 387개와 동기화 스크립트의 테스트 35개 통과.

## 묶음 03 (2026-12-24) — rust-patterns 02 · 04 · 14, rust-practical 04 · 05

기준 `origin/main` = `8f8ba0c5a`(묶음 02 의 커밋 위에 이었다). 검사기 기준 수(시작 전) 901 PASS / 0 FAIL.

출처의 줄임(이 묶음에서 더한 것) — `ref:<경로>` 는 Rust Reference <https://github.com/rust-lang/reference/blob/master/src/> · `book:<경로>` 는 The Rust Programming Language <https://github.com/rust-lang/book/blob/main/src/> · `regex:<경로>` 는 <https://github.com/rust-lang/regex/blob/master/> (받은 때의 판 1.13.2) · `reqwest:<경로>` 는 <https://github.com/seanmonstar/reqwest/blob/master/> (0.13.5) 아래의 파일이다. 「돌림」은 rustc 1.92.0(64비트 Linux)으로 컴파일해 돌린 것이고, 크레이트를 쓰는 것은 cargo 로 regex 1.13.2 · reqwest 0.13.5 · tokio 1 을 받아 돌렸다(reqwest 는 바깥 서버가 아니라 같은 프로그램 안에 띄운 로컬 TCP 서버에 보냈다).

### rust-patterns/02-newtype-pattern

본 것: `2-summary.md` 349줄 · `1-question.md` 253줄 · `3-answer.md` 372줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:216 | 사실 | "`Copy` 를 파생하려면 `Clone` 도 함께 파생해야 하고" → "`Clone` 도 구현되어 있어야 하고(보통 함께 파생한다)" | 돌림 — `#[derive(Copy)]` 에 `Clone` 을 손으로 구현하면 컴파일되고, `Clone` 이 아예 없으면 E0277(`B: Clone` is not satisfied). 필요한 것은 파생이 아니라 구현이다 | 고침 |
| `2-summary.md`:291 · `3-answer.md`:103 | 사실 | zero-cost 줄의 "(확인 필요)" → 기본 표현이 약속하는 배치는 안전에 필요한 것뿐이고 `repr(transparent)` 일 때 안쪽 타입과 같다고 약속됨을 밝힘 | `ref:type-layout.md` "The only data layout guarantees made by this representation are those required for soundness. These are: 1. The offset of a field is divisible by that field's alignment. 2. The alignment of the type is at least the maximum alignment of its fields." · "For structs, it is further guaranteed that the fields do not overlap." · "Structs and enums with this representation have the same layout and ABI as the only non-size 0 non-alignment 1 field" | 고침 |
| `2-summary.md`:294 | 사실 | `binary_search` 의 "(확인 필요)" → "같은 입력에는 늘 같은 위치를 주지만 그 위치는 판이 바뀌면 달라질 수 있다" | `std:core/src/slice/mod.rs` "If there are multiple matches, then any one of the matches could be returned. The index is chosen deterministically, but is subject to change in future versions of Rust." | 고침 |
| `2-summary.md`:295 | 사실 | `{:.2}` 반올림의 "(확인 필요)" → 돌려 본 값(`2.675` → `2.67`, `0.125` → `0.12`, `0.375` → `0.38`)을 적음 | 돌림. 문서의 문장으로 확인한 것이 아니라 1.92 의 실행 결과다 — 그렇게 적었다 | 고침 |
| `2-summary.md`:345 | 사실 | `repr(transparent)` 의 "(확인 필요)" → "배치와 ABI 가 안쪽 타입과 같다" | 위 `ref:type-layout.md` 의 transparent 절 | 고침 |
| `2-summary.md`:346 | 사실 | 고아 규칙 우회의 "(확인 필요)" → 책의 예임을 밝힘 | `book:ch20-02-advanced-traits.md` "let’s say we want to implement `Display` on `Vec<T>`, which the orphan rule prevents us from doing directly … We can make a `Wrapper` struct that holds an instance of `Vec<T>`" (Listing 20-24 의 제목이 "Creating a `Wrapper` type around `Vec<String>` to implement `Display`") | 고침 |
| `2-summary.md`:347 | 사실 | `From` · `TryFrom` 의 "(확인 필요)" → 컴파일해 확인했고, `TryFrom` 은 2021 에디션부터 `use` 없이 쓰인다는 것을 덧붙임 | 돌림 — 에디션을 주지 않은 `rustc` 는 E0405("'std::convert::TryFrom' is included in the prelude starting in Edition 2021"), `--edition 2021` 은 통과 | 고침 |
| `2-summary.md`:348 | 사실 | "`derive_more` 가 그중 하나로 알려져 있다 (확인 필요)" → 무엇을 주는지 적음 | crates.io 의 `derive_more` 2.1.1 "Adds #[derive(x)] macros for more traits" · 저장소 README 의 목록에 `From` · `Display` · `Deref` | 고침 |
| `2-summary.md`:349 | 사실 | `Wrapping<T>` 의 "(확인 필요)" → 표시를 뗌 | `std:core/src/num/wrapping.rs` "Provides intentionally-wrapped arithmetic on `T`." · "The underlying value can be retrieved through the `.0` index of the `Wrapping` tuple." | 고침 |

돌려서 맞은 것: 정답 코드 전체(`42.20km` · `42195.0m` · `26.22mi` · 주문 두 줄 · 오류 문장 · `[1, 1, 2, 3, 4, 5, 9]` · `길이: 7, 첫 번째: 1` · `contains 7: false`) · 퀴즈 1 ~ 3 · `binary_search(&2)` = `Err(2)` · 한 모듈 안의 `Email("bad".to_string())` 은 컴파일됨 · `"@."` 은 검사를 통과 · `sorted.push(0)` 은 E0599, `sorted.sort()` 는 E0596, `sorted[0] = 5` 는 E0594 · `Copy` 를 뺀 타입의 둘째 호출은 E0382 · `let wrong: Meters = Kilometers(5.0);` 은 E0308. 문서로 맞은 것: 모듈 가시성(`ref:visibility-and-privacy.md` "If an item is private, it may be accessed by the current module and its descendants.").

문장 다듬기: 0줄.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-patterns/04-strategy-pattern

본 것: `2-summary.md` 339줄 · `1-question.md` 196줄 · `3-answer.md` 397줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:203 · 225 ~ 227 | 사실 | "`if` 의 두 갈래가 서로 다른 클로저를 돌려주면 타입이 맞지 않는다" → 「값을 붙잡은」 클로저로 한정하고, 두 갈래가 모두 아무것도 붙잡지 않으면 함수 포인터로 바뀌어 컴파일된다는 예외를 덧붙임 | 돌림 — `fn pick(v: bool) -> impl Fn(f64) -> f64 { if v { \|p\| p * 0.8 } else { \|p\| p } }` 는 오류 없이 컴파일되고, 두 갈래가 `r` 을 붙잡으면 E0308("`if` and `else` have incompatible types"). `ref:type-coercions.md` "Non capturing closures to `fn` pointers" 와 최소 상한 강제(LUB coercion — `if`/`else` 갈래의 타입 맞추기) · `ref:types/closure.md` "Non-async, non-capturing closures can be coerced to function pointers" | 고침 |
| `1-question.md`:69 | 질문정답 | 질문 8 "서로 다른 클로저를 돌려주는 `fn pick` … 는 만들 수 있는가?" → "값을 붙잡은 서로 다른 클로저를 돌려주는 …" | 위와 같다 — 앞의 글로는 답이 둘이다(붙잡지 않는 클로저면 「만들 수 있다」). 정답의 제목 「만들 수 없다」가 맞도록 질문을 좁혔다 | 고침 |
| `3-answer.md`:96 · 98 | 질문정답 | 정답 8 에 「값을 붙잡은」 한정과, 붙잡지 않는 클로저 둘은 함수 포인터로 맞춰진다는 한 줄을 더함 | 위와 같다 | 고침 |
| `3-answer.md`:24 | 사실 | "(원본에 근거 없음 — 추론)" → "이 예의 두 곱셈은 … `90000.0` · `80000.0` 으로 딱 떨어진다" | 돌림 — `100000.0 * (1.0 - 0.1)` 과 `100000.0 * (1.0 - 0.2)` 를 `{:?}` 로 찍으면 `90000.0` · `80000.0` | 고침 |
| `2-summary.md`:275 | 사실 | 필드 없는 구조체의 크기 "정확한 보장 문구는 (확인 필요)" → 언어 보장 | `ref:type-layout.md` "For structs with no fields or where all fields are zero sized, it is further guaranteed that the structs are themselves zero sized." · 돌림 `size_of::<BubbleSort>()` = 0 | 고침 |
| `2-summary.md`:276 | 사실 | 제네릭의 타입별 코드 "언어 명세의 문구는 (확인 필요)" → 책이 단형화라 부르는 `rustc` 의 방식 | `book:ch10-01-syntax.md` "Rust accomplishes this by performing monomorphization of the code using generics at compile time. _Monomorphization_ is the process of turning generic code into specific code by filling in the concrete types that are used when compiled." | 고침 |
| `2-summary.md`:278 | 사실 | `dyn` 호출의 "구체 방식(메서드 표)은 `rustc` 구현 (확인 필요)" → Reference 가 vtable 을 적는다 | `ref:types/trait-object.md` "a _virtual method table_, often just called a _vtable_ …" · "Calling a method on a trait object results in virtual dispatch at runtime: that is, a function pointer is loaded from the trait object vtable and invoked indirectly." | 고침 |
| `2-summary.md`:280 | 사실 | `{:.0}` 의 "반올림 세부 규칙은 (확인 필요)" → 돌려 본 값(`0.5` → `0`, `1.5` → `2`, `2.5` → `2`) | 돌림(1.92 의 실행 결과로 적었다) | 고침 |
| `2-summary.md`:335 | 사실 | 함수 포인터 필드의 "(확인 필요)" → 표시를 떼고 붙잡지 않는 클로저가 그 자리에 들어감을 덧붙임 | 돌림 — `struct H { f: fn(f64) -> f64 }` 에 함수와 `\|x\| x * 2.0` 을 넣어 호출 | 고침 |
| `2-summary.md`:336 | 사실 | "크기 0 인 값을 `Box::new` 로 감싸면 … 알려져 있다 (확인 필요)" → 문서의 동작 | `std:alloc/src/boxed.rs` `Box::new` "This doesn't actually allocate if `T` is zero-sized." | 고침 |
| `2-summary.md`:338 | 사실 | `Send` 의 "(확인 필요)" → E0277 | 돌림 — `Box<dyn Fn(f64) -> f64>` 를 `thread::spawn` 의 클로저로 옮기면 E0277("cannot be sent between threads safely"), `+ Send` 를 붙이면 통과 | 고침 |
| `2-summary.md`:340 | 사실 | "외부 크레이트가 있다고 알려져 있다 (확인 필요)" → `enum_dispatch` | crates.io 의 `enum_dispatch` 0.3.13 "Near drop-in replacement for dynamic-dispatched method calls with up to 10x the speed" | 고침 |

돌려서 맞은 것: 정답 코드 전체(네 금액 · 세 정렬의 `[11, 12, 22, 25, 34, 64, 90]` · 검증 네 줄 · 비교 세 줄) · 퀴즈 1 ~ 3 · 「문법」 절의 예(컴파일됨) · `self.strategy(price)` 는 E0599 · `move` 를 뺀 팩토리는 E0373 · 지역 변수를 빌린 클로저를 `'static` 자리에 넣으면 E0373 · `"가나".len()` = 6 · 빈 `Vec` 의 버블 정렬은 패닉하지 않음. 문서로 맞은 것: `Box<dyn Trait>` 의 기본 수명이 `'static`(`ref:lifetime-elision.md` "If the trait has no lifetime bounds, then the lifetime is inferred in expressions and is `'static` outside of expressions.").

문장 다듬기: 0줄.

갈래별 수: 사실 10 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-patterns/14-extension-trait

본 것: `2-summary.md` 362줄 · `1-question.md` 209줄 · `3-answer.md` 678줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:79 · 81 · 87 · 90 · 301, `3-answer.md`:96 | 사실 | 메서드 찾기 그림의 "① 이 타입(과 자동 역참조한 타입)에 고유 메서드 … ② 없으면 범위의 트레이트" → ① · ② 를 후보 타입 하나마다 차례로 따진다고 고치고, 「고유 메서드가 먼저」를 같은 타입 안의 말로 한정. 표의 "(확인 필요)" 는 그 규칙으로 바꿈 | `ref:expressions/method-call-expr.md` "Then, for each candidate type `T`, search for a visible method with a receiver of that type in the following places: 1. `T`'s inherent methods … 1. Any of the methods provided by a visible trait implemented by `T`." · "The lookup is done for each type in order, which can occasionally lead to surprising results." · 돌림 — `String` 에 `trim` 을 가진 트레이트를 구현하면 `String` 값의 `s.trim()` 은 `str` 의 고유 메서드가 아니라 그 트레이트 메서드를 부르고(앞의 그림대로라면 고유 메서드가 불려야 한다), 같은 트레이트의 `len` 은 `String` 의 고유 메서드에 진다 | 고침 |
| `2-summary.md`:292 | 사실 | "끝난 뒤에 원소가 더 나올 수 있다 (원본에 근거 없음 — 추론)" → 돌려 본 결과를 적음 | 돌림 — `Some(1), None, Some(3), None, …` 을 내는 반복자를 `intersperse_with(0)` 으로 감싸 여섯 번 부르면 `Some(1) Some(3) None Some(5) Some(7) None` | 고침 |
| `2-summary.md`:357 | 사실 | 구현 일관성의 "(확인 필요)" → Reference 의 정의 | `ref:items/implementations.md` "A trait implementation is considered incoherent if either the orphan rules check fails or there are overlapping implementation instances." · "It prevents conflicting trait implementations across different crates and is key to ensuring coherence." | 고침 |
| `2-summary.md`:359 | 사실 | `itertools` 의 "(확인 필요)" → 실제 선언을 적음 | <https://github.com/rust-itertools/itertools/blob/master/src/lib.rs> `pub trait Itertools: Iterator {` · `impl<T> Itertools for T where T: Iterator + ?Sized {}` | 고침 |
| `2-summary.md`:360 | 낡음 | `intersperse` 와 `unstable_name_collisions` 의 "(확인 필요)" → 이 예제의 `intersperse_with` 가 바로 그 경우이고 1.92 에서 경고가 나며, 2026-12 의 개발 판에서도 불안정임을 적음 | `std:core/src/iter/traits/iterator.rs` 와 `master` 의 같은 파일 모두 `#[unstable(feature = "iter_intersperse", issue = "79524")]` 아래 `fn intersperse_with` · 돌림 — 실습의 「확인 방법」대로 `vec!["a", "b", "c"].into_iter().intersperse_with("-")` 를 부르면 `["a", "-", "b", "-", "c"]` 가 나오되 "a method with this name may be added to the standard library in the future" 경고 | 고침 |
| `2-summary.md`:361 | 사실 | "모호성 오류가 날 수 있다 (확인 필요)" → `f64` 는 고유 메서드, `i32` 는 E0034 | 돌림 — `clamp` 를 가진 트레이트를 `f64` · `i32` 에 구현하면 `2.5_f64.clamp(0.0, 1.0)` 은 통과, `5_i32.clamp(0, 3)` 은 E0034("multiple applicable items in scope") | 고침 |
| `2-summary.md`:362 | 사실 | 봉인된 트레이트의 "(확인 필요)" → 방법 한 줄과 출처 | <https://github.com/rust-lang/api-guidelines/blob/master/src/future-proofing.md> "Sealed traits protect against downstream implementations (C-SEALED)" · "The empty private `Sealed` supertrait cannot be named by downstream crates" | 고침 |
| `2-summary.md`:363 | 사실 | "경고 대상이 될 수 있다 (확인 필요)" → 실제 경고 둘 | 돌림 — "method `intersperse_with` is never used" · "struct `IntersperseWith` is never constructed" | 고침 |
| `3-answer.md`:110 · 111 | 사실 | "`len()` 이 10을 넘는다 … (한 글자의 바이트 수는 원본에 근거 없음 — 추론)" → "한글 한 글자가 UTF-8 로 3바이트라 `len()` 이 18" | 돌림 — `"가나다라마바".len()` = 18, `truncate_with_ellipsis(10)` = `"가나다라마바..."` | 고침 |

돌려서 맞은 것: 정답 코드 전체(`'Hello World ...'` · `'Hello World Rust'` · `'ha, ha, ha'` · 정렬 · 중복제거 `[3, 1, 4, 5, 9, 2, 6]` · 「처리: n -> n²」 다섯 줄 · `100` · `0` · `true` · `false`) · 퀴즈 3 ~ 6 · 빈도 줄의 동점 순서가 실행마다 달라짐(네 번 돌려 네 번 다름 — 퀴즈 8) · `-5_i32.clamp_to(0, 100)` = `-5` · `truncate_with_ellipsis(2)` = `"..."` · `"abcdefghij"` 를 6 으로 자르면 `"abc..."` · `vec![2, 1, 2, 3].unique()` = `[2, 1, 3]` · `IntersperseWith` 의 표(빈 반복자 `[]` · 원소 하나 `[1]` · 셋 `a - b - c`) · `use` 없이 부르면 E0599("items from traits can only be used if the trait is in scope") · `impl Display for Vec<i32>` 는 E0117 · `'ß'.to_uppercase()` 는 `"SS"`(여러 글자) · 소비하지 않은 `tap_each` 의 콜백은 0번.

문장 다듬기: 0줄.

갈래별 수: 사실 8 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-practical/04-regex-rust

본 것: `2-summary.md` 359줄 · `1-question.md` 226줄 · `3-answer.md` 594줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:204 | 낡음 | `OnceLock` · `lazy_static!` 만 적은 줄에 "크레이트의 문서가 지금 권하는 것은 `std::sync::LazyLock`(Rust 1.80 부터)" 를 덧붙임 | `regex:src/lib.rs` "Instead, we recommend using [`std::sync::LazyLock`], or the [`once_cell`] crate, if you can't use the standard library." · 릴리스 노트 1.80.0(2024-07-25)의 안정화 목록에 `LazyLock` | 고침 |
| `2-summary.md`:268 | 사실 | "역추적에 기대는 기능(앞뒤 살피기 등)은 … 막혀 있을 수 있다(확인 필요)" → 앞뒤 살피기와 역참조는 지원하지 않고 `Regex::new` 가 `Err` | `regex:src/lib.rs` "it lacks several features that are not known how to implement efficiently. This includes, but is not limited to, look-around and backreferences." · 돌림 — `a(?=b)` 는 "look-around, including look-ahead and look-behind, is not supported", `(a)\1` 은 "backreferences are not supported" | 고침 |
| `2-summary.md`:298 | 사실 | 「선형 시간」의 보장 줄에 문서의 정확한 약속(검색 한 번이 최악 O(m × n), `find_iter` · `captures_iter` 는 최악 O(m × n²))을 덧붙임 | `regex:src/lib.rs` "all regex searches in this crate have worst case `O(m * n)` time complexity, where `m` is proportional to the size of the regex and `n` is proportional to the size of the string being searched" · "if you consider `m` to be a constant … then the search can be said to run in \"linear time.\"" · "routines like [`Regex::find_iter`] and [`Regex::captures_iter`] actually have worst case `O(m * n^2)` search time" | 고침 |
| `2-summary.md`:300 | 사실 | "얼마나 큰지는 확인 필요" → "패턴의 크기에 따라 몇 마이크로초에서 몇 밀리초" | `regex:src/lib.rs` "It takes anywhere from a few microseconds to a few **milliseconds** depending on the size of the pattern." (돌림 — 로그 패턴의 컴파일 1000번 2.2초, 같은 패턴의 `is_match` 1000번 0.3밀리초) | 고침 |
| `2-summary.md`:353 | 사실 | `Match::start()` 의 "(확인 필요)" → 퀴즈 2 의 문장에서 바이트 위치 8 · 26 · 44 · 58 | `regex:src/regex/string.rs` 의 문서 주석(바이트 오프셋) · 돌림 | 고침 |
| `2-summary.md`:354 | 사실 | 유니코드 `\d` 의 "(확인 필요)" → `٣` 의 예 | 돌림 — `^\d$` 는 `٣` 에 맞고 `^(?-u:\d)$` · `^[0-9]$` 는 맞지 않음 | 고침 |
| `2-summary.md`:355 ~ 357 | 사실 | `$name` · `${1}` · `Regex::split` · `RegexSet` 의 "(확인 필요)" → 표시를 떼고 예를 적음 | 돌림 — `replace_all("2026-04 2025-12", "$m/$y")` = `04/2026 12/2025` · `"${1}년"` = `2026년` · `split` = `["a", "b", "c"]` · `RegexSet::matches` = `[0, 1]` | 고침 |
| `2-summary.md`:358 | 낡음 | "`(?<name>...)` 꼴도 받는다(크레이트 버전에 따라 다름 — 확인 필요)" → "`regex` 1.8.0 — 2023-04 — 부터" | `regex:CHANGELOG.md` 1.8.0 (2023-04-20) "Named captures can now be written as `(?<name>re)` in addition to `(?P<name>re)`." | 고침 |
| `2-summary.md`:359 | 사실 | `fancy-regex` 의 "(확인 필요)" → 그런 기능을 쓰는 패턴은 역추적으로 돈다 | <https://github.com/fancy-regex/fancy-regex/blob/main/README.md> "it uses backtracking to implement \"fancy\" features such as look-around and backtracking" · crates.io 의 `fancy-regex` 0.22.0 | 고침 |

돌려서 맞은 것: 정답 코드 전체(이메일 다섯 · 전화번호 넷 · IP 다섯 · URL 셋 · 숫자 넷 · 마스킹 · 로그 넷 · 에러 로그 1건) · 퀴즈 1 ~ 3(`(4, 15000)` · `(16, -3000)` · `(28, 12000)` · `(40, 10.5)` · `a` 와 `b` 의 `path` 가 둘 다 `/` · `c` 는 `None`) · 퀴즈 7(`010-1111-2222` 는 그대로 남고 `\d{4}` 의 `replace_all` 은 `010-****-****`) · 퀴즈 8(`is_email("a+b@example.com")` = `false`, 주석의 정규식은 맞음) · 「문법」 절의 예(`true INFO 서버 시작됨`) · 「어디서 틀리나 4」(손 구현은 `1.2.3` · `5.` 을 한 덩어리로, 정규식은 `1.2` · `3` · `5` 로) · 포트가 `u16` 을 넘거나 숫자가 아니면 `None`.

문장 다듬기: 0줄.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-practical/05-http-reqwest

본 것: `2-summary.md` 406줄 · `1-question.md` 235줄 · `3-answer.md` 801줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:337 | 낡음 | "reqwest 0.12 · tokio 1 — 다른 버전의 API 는 확인 필요" → 2025-12 에 0.13 이 나왔고 「동작 방식 (5)」 꼴의 코드가 0.13.5 에서도 `json` feature 만으로 돈다는 것, 0.13 에서 달라진 것 둘을 적음 | crates.io 의 `reqwest`(0.13.0 = 2025-12-30 · 최신 0.13.5 = 2026-09-08) · `reqwest:CHANGELOG.md` v0.13.0 "`rustls` is now the default TLS backend, instead of `native-tls`." · "`query` and `form` are now crate features, disabled by default." · 돌림(0.13.5 — `Vec<User>` 로 받기 · `json!` 으로 보내기) | 고침 |
| `2-summary.md`:399 | 사실 | `HeaderMap` 의 "(확인 필요)" → 이름을 소문자로 맞춰 담고, 실제 `header` 는 같은 이름을 덮지 않고 덧붙인다는 것을 적음 | <https://github.com/hyperium/http/blob/master/src/header/name.rs> 의 문서 주석(이름을 `HeaderName` 으로 바꿀 때 소문자로) · RFC 9110 5.1 절 "Field names are case-insensitive" (<https://www.rfc-editor.org/rfc/rfc9110.txt>) · 돌림 — `.header("content-type", "a").header("Content-Type", "b")` 뒤 `get_all("CONTENT-TYPE")` = `["a", "b"]` | 고침 |
| `2-summary.md`:400 | 사실 | "`Err` 로 바꾸지 않는 것으로 안다 … (확인 필요)" → 단정으로 | 돌림 — 404 를 주는 로컬 서버에 `send().await` 는 `Ok`, `status()` = 404, `error_for_status()` 는 `Err` · `reqwest:src/async_impl/response.rs` `pub fn error_for_status(self) -> crate::Result<Self>` | 고침 |
| `2-summary.md`:401 · 403 · 406 | 사실 | 타임아웃 · `blocking` · `thiserror` 의 "(확인 필요)" → 표시를 뗌 | 돌림 — `Client::builder().timeout(Duration::from_secs(5)).build()?` · `reqwest::blocking::Client::new().get(..).send()` = 200 · <https://github.com/dtolnay/thiserror/blob/master/README.md> "A `Display` impl is generated for your error if you provide `#[error(\"...\")]`" 와 `#[from]` 의 예 | 고침 |
| `2-summary.md`:402 | 사실 | "`Arc` 로 감싸 `clone()` 이 가볍다고 알려져 있다 (확인 필요)" → 문서의 말로 | `reqwest:src/async_impl/client.rs` "The `Client` holds a connection pool internally to improve performance … it is advised that you create one and **reuse** it. You do **not** have to wrap the `Client` in an [`Rc`] or [`Arc`] to **reuse** it, because it already uses an [`Arc`] internally." | 고침 |
| `2-summary.md`:404 | 사실 | `Deserialize` 의 "(확인 필요)" → `T: DeserializeOwned` | `reqwest:src/async_impl/response.rs` `pub async fn json<T: DeserializeOwned>(self) -> crate::Result<T>` | 고침 |
| `2-summary.md`:405 | 사실 | "`Put` 변형 · `timeout_ms` · `Request.headers` · `Response.headers` … dead_code 경고가 날 수 있다 (확인 필요)" → `Client::put` 을 더해 다섯 개가 난다고 적음 | 돌림 — rustc 1.92 의 경고 다섯("variant `Put` is never constructed" · "field `headers` is never read" 둘 · "field `timeout_ms` is never read"(`Client` 의 것) · "method `put` is never used") | 고침 |
| `3-answer.md`:136 | 질문정답 | 요구 조건 15 의 자리 "`map_err(ApiError::Network)?` · `map_err(ApiError::Parse)`" → 정답 코드에 적힌 꼴 "`map_err(\|e\| ApiError::Network(e))?` · `map_err(\|e\| ApiError::Parse(e))`" | 같은 파일의 정답 코드가 클로저 꼴로 적혀 있어 표가 가리키는 글자가 코드에 없었다(동작은 같다) | 고침 |

돌려서 맞은 것: 정답 코드 전체(GET · POST · DELETE · 에러 처리 네 구간의 줄 · 끝의 중괄호가 하나씩 찍힘) · 퀴즈 1 ~ 4 · 퀴즈 7(`other` → 다음 요청은 `rust-app/1.0` · `text/plain` 이 남고 바디는 그대로) · DELETE 응답의 `json::<String>()` 은 `Err("JSON 파싱 실패")` · `json::<Vec<i32>>()` 도 `String` 을 줌 · `(200..300)` 에 300 은 들지 않음 · `map_err` 를 뺀 `?` 는 E0277("`?` couldn't convert the error to `ApiError`"). 실제 reqwest 0.13.5 로 맞은 것: `.send().await?.json().await?` 로 `Vec<User>` 받기 · `.json(&json!(..))` 가 `content-type: application/json` 과 직렬화된 바디를 보냄 · 연결 실패는 `is_connect()`, 형이 맞지 않는 바디는 `is_decode()` 인 오류(「에러 세 갈래」의 실제 짝).

다른 글과 어긋나는 곳은 없었다. 「동작 방식 (4)」의 `ApiError::Network` 풀이에 있는 "DNS 실패 등"은 원본 주석의 말이다.

문장 다듬기: 0줄.

갈래별 수: 사실 8 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 끝

- 검사: `check_notes.py --all` 901 PASS / 0 FAIL(시작 전과 같다) · `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL) · `gen_area_readme.py --check` 통과 · 검사기와 동기화 스크립트의 테스트 통과.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `origin/main` 과의 diff 에 제목 줄의 변화 0 · 질문 수(열씩)와 정답 수가 고치기 전과 같음 · 파일 목록 같음. `1-question.md` 는 Strategy 의 질문 8 한 줄만 고쳤다(답이 둘이 되는 질문).
- 이 갈래에서 되풀이되는 꼴(묶음 01 · 02 에 더해): ④ 「늘 그렇다」로 적힌 컴파일러 규칙에 예외가 있다 — 클로저의 타입(붙잡지 않으면 함수 포인터로 맞춰진다) · 메서드 찾기(후보 타입마다 고유 → 트레이트). 규칙 문장은 작은 반례를 컴파일해 본다. ⑤ 외부 크레이트를 흉내 낸 예제는 「실제 크레이트에서는」 줄이 손 구현과 다르게 움직인다(reqwest 의 `header` 는 덧붙이고, regex 의 위치는 바이트) — 크레이트를 받아 돌려 대조한다. ⑥ 크레이트의 판과 권고가 그 사이 바뀐다(reqwest 0.13 · `LazyLock`) — crates.io 와 CHANGELOG 를 연다. ⑦ 에디션을 주지 않은 `rustc` 는 2015 에디션이다 — 글의 「확인 방법」이 `rustc 파일.rs` 인 주제에서 2021 의 것(`TryFrom` 의 prelude 등)을 덧붙일 때 적어 둔다.

### 묶음 03 의 교차 대조

사실 · 질문정답 · 낡음으로 고친 것을 모두 출처를 새로 받고 rustc 1.92.0 · regex 1.13.2 · reqwest 0.12.28 과 0.13.5 로 다시 돌려 대조했다. 아래 셋은 새로 쓴 문장이 지나치게 넓어 바로잡았고, 나머지는 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `rust-patterns/14-extension-trait/2-summary.md`:87 · 90, `3-answer.md`:96 | 사실 | "고유 메서드가 같은 타입에 있으면 고유 메서드가 먼저 불린다" → `self` 를 받는 꼴도 같을 때로 한정하고, 후보 차례에 빠져 있던 `&T` · `&mut T` 를 적음 | `ref:expressions/method-call-expr.md` "Then, for each candidate `T`, add `&T` and `&mut T` to the list immediately after `T`." · "because `&self` methods are looked up first, the trait method is found before the struct's `&mut self` method is found" · 돌림 — 한 타입에 고유 `&mut self` 와 트레이트 `&self` 를 두면 트레이트 메서드가 불린다 | 고침 |
| `rust-patterns/14-extension-trait/2-summary.md`:361 | 사실 | "트레이트 메서드끼리 이름이 겹치면 … 모호성 오류가 난다" → `self` 를 받는 꼴까지 같을 때로 한정 | 돌림 — `i32` 에 `clamp(self, ..)` 를 붙이면 E0034, `clamp(&self, ..)` 를 붙이면 오류 없이 `Ord::clamp` 가 불린다(`5_i32.clamp(0, 3)` = 3) | 고침 |
| `rust-practical/05-http-reqwest/2-summary.md`:399 | 사실 | "「나중 값이 이긴다」는 이 시뮬레이션의 `HashMap` 에서만 맞는 말이다" → `header` 에 한정하고, 덮어쓰는 길로 `headers(..)` 를 적음 | `reqwest:src/async_impl/request.rs` 의 `header_sensitive` 는 `append`, `headers` 는 `replace_headers` · 돌림(두 판 모두) — `.header("x-a", "1").headers({x-a: 2})` 뒤 `x-a` 는 `2` 하나 | 고침 |

## 묶음 04 (2026-12-24) — rust-practical 08 · 09 · 10 · 11, rust-project-structures 03

기준 `origin/main` = `8f8ba0c5a`(앞선 묶음의 커밋 `3ef196887` 위에 이어 했다). 검사기 기준 수(시작 전) 901 PASS / 0 FAIL.

이 묶음의 다섯 주제는 모두 바깥 크레이트(sqlx · log · env_logger · tracing · tracing-subscriber · config · dotenv)를 표준 라이브러리로 흉내 낸 예제다. 정답 코드는 rustc 1.92.0 으로 모두 컴파일해 돌렸고, 「실제 크레이트에서는」으로 적힌 서술은 크레이트의 공식 저장소 소스와 문서 주석을 받아 대조했다. config 0.15.27 과 tracing-subscriber 0.3.24 는 작은 프로그램을 지어 직접 돌렸다. sqlx 는 DB 가 있어야 돌아 소스와 문서로만 대조했다.

출처의 줄임 — `sqlx:<경로>` 는 <https://github.com/launchbadge/sqlx/blob/main/> · `tracing:<경로>` 는 <https://github.com/tokio-rs/tracing/blob/main/> · `env_logger:<경로>` 는 <https://github.com/rust-cli/env_logger/blob/main/> · `log:<경로>` 는 <https://github.com/rust-lang/log/blob/master/> · `config:<경로>` 는 <https://github.com/rust-cli/config-rs/blob/main/> · `book:<파일>` 은 <https://github.com/rust-lang/book/blob/main/src/> 아래의 파일이다. 크레이트의 판과 날짜는 crates.io 의 API(`/api/v1/crates/<이름>`)에서 2026-12-24 에 읽었다.

### rust-practical/08-database-sqlx

본 것: `2-summary.md` 359줄 · `1-question.md` 175줄 · `3-answer.md` 742줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:25 ~ 37 | 질문정답 | 퀴즈 2 의 예상 출력 "Charlie: 0건, 0원 · Diana: 0건, 0원" → "0건, -0원"(rustc 1.92 로 돌린 결과), 풀이의 "Rust 버전에 따라 … 찍힐 수 있다 (확인 필요)" → "Rust 1.82 부터 빈 `f64` 합은 `-0.0`" | 정답 코드를 rustc 1.92 로 돌린 출력 "Charlie: 0건, -0원" · `std:core/src/iter/traits/accum.rs` 의 `float_sum_product!` 가 `iter.fold(-0.0, …)` · rust-lang/rust PR 129321 "Change neutral element of <fNN as iter::Sum> to neg_zero"(2024-08-21 병합 · 마일스톤 1.82.0) | 고침 |
| `2-summary.md`:361 | 사실 | "부호가 Rust 버전에 따라 … `-0.0` 일 수 있고 … (확인 필요)" → "Rust 1.82 부터 `-0.0` 이다 … `0원` 으로 찍으려면 `fold(0.0, …)`" | 위와 같다 | 고침 |
| `2-summary.md`:67 · 313 | 사실 | "쿼리 결과를 구조체로 받기 — `query_as!(User, …)` + `FromRow`" → 매크로 `query_as!` 는 `FromRow` 를 쓰지 않고, `FromRow` 를 쓰는 것은 함수 `query_as` 라는 것을 적음 | `sqlx:src/macros/mod.rs` "**This macro does not use [`FromRow`][crate::FromRow]**; in fact, no trait implementations are required at all" · `sqlx:sqlx-core/src/query_as.rs` "A single SQL query as a prepared statement, mapping results using [`FromRow`]." | 고침 |
| `2-summary.md`:219 ~ 220 | 낡음 | 원본의 `sqlx = "0.7"` · `runtime-tokio-native-tls` 뒤에 "최신은 0.9.1 · 0.9.0 에서 묶은 feature 이름이 지워졌다 · 0.9 에서는 `runtime-tokio` 와 `tls-native-tls` 를 따로"를 덧붙임 | crates.io 의 `sqlx`(0.9.0 = 2026-05-21 · 0.9.1 = 2026-11-18) · `sqlx:CHANGELOG.md` 0.9.0 의 "Deleted deprecated combination runtime+TLS features (e.g. `runtime-tokio-native-tls`)" · `v0.7.4` 와 `v0.8.6` 의 `Cargo.toml` 에는 `runtime-tokio-native-tls = ["runtime-tokio", "tls-native-tls"]` 가 있다 | 고침 |
| `2-summary.md`:290 ~ 291 | 사실 | "쓰이지 않는 import 라 컴파일러 경고 대상이다(… 추론)" · "`next_order_id` · `status` 필드와 `find_by_id` · `deactivate` 메서드도 … 쓰이지 않는다" → 실제 경고 여섯 개의 대상으로 | rustc 1.92 의 경고: "unused import: `std::collections::HashMap`" · "field `email` is never read" · "fields `id` and `status` are never read" · "field `next_order_id` is never read" · "method `find_user_by_id` is never used" · "methods `find_by_id` and `deactivate` are never used" | 고침 |
| `2-summary.md`:303 | 사실 | `$1` 자리표시자의 "(확인 필요)" → MySQL/MariaDB 는 `?` | `sqlx:README.md` "use a question mark `?` instead of `$1` for MySQL/MariaDB" | 고침 |
| `2-summary.md`:358 | 사실 | 오프라인 모드의 "(확인 필요)" → `.sqlx` 폴더 · `SQLX_OFFLINE` | `sqlx:README.md` "The `DATABASE_URL` environment variable must be set at build time to a database which it can prepare queries against" · `sqlx:sqlx-cli/README.md` "Invoking `prepare` saves query metadata to `.sqlx` in the current directory." · "The presence of a `DATABASE_URL` environment variable will take precedence over the presence of `.sqlx`" | 고침 |
| `2-summary.md`:359 | 사실 | `Transaction` 이 drop 되면 롤백의 "(확인 필요)" → 단정 | `sqlx:sqlx-core/src/transaction.rs` "If neither are called before the transaction goes out-of-scope, [`rollback`] is called. In other words, [`rollback`] is called on `drop` if the transaction is still in-progress." | 고침 |
| `2-summary.md`:360 | 사실 | 시퀀스의 "되돌아가지 않는다고 알려져 있다 … (확인 필요)" → 단정 | <https://www.postgresql.org/docs/current/functions-sequence.html> "the value obtained by `nextval` is not reclaimed for re-use if the calling transaction later aborts. This means that transaction aborts or database crashes can result in gaps in the sequence of assigned values." | 고침 |
| `2-summary.md`:362 | 사실 | 격리의 "(확인 필요)" → 기본 격리 수준을 적음 | <https://www.postgresql.org/docs/current/transaction-iso.html> "Read Committed is the default isolation level in PostgreSQL." | 고침 |
| `2-summary.md`:363 · `3-answer.md`:65 | 사실 | 함수형 API 의 "(확인 필요)" · "(원본에 근거 없음 — 추론)" → `FromRow` 가 열마다 타입을 보고 맞지 않으면 오류 | `sqlx:sqlx-core/src/query_as.rs` "The `FromRow` implementation will check [`Type::compatible()`] for each column … If an incompatible mapping is detected, an error is returned. To statically assert compatible types at compile time, see the `query!()` family of macros." | 고침 |

돌려서 맞은 것: 정답 코드 전체 · 퀴즈 1(`User { id: 4, … }` · `User { id: 2, … active: false }`) · 퀴즈 3(5 → 4 → 5, `[TX]` 줄 넷) · Frank 의 `id` 6. sqlx 를 부르는 「문법」의 최소 예제는 돌리지 못했다(DB 가 있어야 컴파일된다) — 매크로 문서의 꼴과 읽어 대조했다.

문장 다듬기: 0줄.

갈래별 수: 사실 9 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-practical/09-testing

본 것: `2-summary.md` 390줄 · `1-question.md` 223줄 · `3-answer.md` 717줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:45 ~ 51 | 질문정답 | 퀴즈 3 의 예상 "총 결과: 11 성공, 0 실패" · "모두 11개다" → "12 성공" · "모두 12개다" | 정답 코드를 rustc 1.92 로 돌린 마지막 줄 "총 결과: 12 성공, 0 실패" · 같은 글의 7 + 5 · `1-question.md` 의 실습도 "12개 검사"라 적는다 | 고침 |
| `3-answer.md`:43 | 질문정답 | 퀴즈 3 의 절 제목 "「총 결과: 11 성공, 0 실패」 — 열한 검사가 모두 통과한다" 를 "12 성공 … 열두 검사"로 | 위와 같다. 제목 줄은 바꾸지 않는 자리라 그대로 두고, 본문에 「제목의 11 · 열한은 잘못 센 수다」를 한 줄 적었다 | 제안 |
| `2-summary.md`:81 · `3-answer.md`:79 | 이해 | "`#[test]` 가 붙은 함수를 하나씩 돌리고" → "저마다 따로 돌리고" | 같은 글의 「더 들어가면」이 "기본으로 테스트를 여러 스레드에서 나란히 돌리며"라 적어 「하나씩」과 어긋난다 · `book:ch11-02-running-tests.md` "by default they run in parallel using threads" | 고침 |
| `2-summary.md`:210 ~ 211 · 279 | 사실 | "`cargo test` 는 테스트 안의 `println!` 출력을 기본으로 가린다" → 가려지는 것은 통과한 테스트의 출력이고 실패한 테스트의 출력은 보여 준다 | `book:ch11-02-running-tests.md` "if we call `println!` in a test and the test passes, we won’t see the `println!` output in the terminal … If a test fails, we’ll see whatever was printed to standard output with the rest of the failure message." | 고침 |
| `2-summary.md`:324 | 낡음 | `--nocapture` 의 줄에 "rustc 1.92 의 실행기 도움말은 `--no-capture` 로 적고, `--nocapture` 도 그대로 받는다"를 덧붙임 | `rustc --test` 로 지은 실행 파일의 `--help` 가 "--no-capture    don't capture stdout/stderr of each task"를 적는다 · 두 이름 모두로 돌려 가려지던 출력이 나오는 것을 확인 | 고침 |
| `2-summary.md`:326 · 390 | 사실 | mockall 의 "(확인 필요)" 둘 → `.times(1)` · `#[automock]` | <https://github.com/asomers/mockall/blob/master/mockall/src/lib.rs> 의 문서 주석 — 예제의 `mock.expect_foo() … .times(1)` · "[`#[automock]`](attr.automock.html). It can mock most traits, or structs" | 고침 |
| `2-summary.md`:383 | 사실 | 비공개 함수 시험의 "(확인 필요)" → 단정 + 통합 테스트는 라이브러리 crate 에만 | `book:ch11-03-test-organization.md` "Rust’s privacy rules do allow you to test private functions" · "using only the public interface" · 「Integration Tests for Binary Crates」 절 · 돌림(비공개 `priv_fn` 을 `mod tests` 에서 불러 통과) | 고침 |
| `2-summary.md`:384 ~ 386 | 사실 | `should_panic(expected)` · `Result` 를 돌려주는 테스트 · `--test-threads=1` 의 "(확인 필요)" → 단정 | `book:ch11-01-writing-tests.md` "You can’t use the `#[should_panic]` annotation on tests that use `Result<T, E>`" · `book:ch11-02-running-tests.md` "`$ cargo test -- --test-threads=1`" · 돌림(`#[should_panic(expected = "3자리")]` 통과 · `Err` 를 돌려준 테스트는 FAILED) | 고침 |
| `2-summary.md`:387 | 사실 | 패닉 훅의 "함께 나올 수 있다 (확인 필요)" → "`✗` 줄 앞에 `thread 'main' panicked at …` 이 나온다" | 돌림 — `catch_unwind` 로 잡은 `assert_eq!` 의 패닉 메시지가 표준 에러에 찍힌 뒤 `is_err()` 가 참 | 고침 |
| `2-summary.md`:388 | 사실 | "`AssertUnwindSafe` 없이도 컴파일될 수 있다 … (확인 필요)" → "컴파일된다(이 예제의 열두 블록)" | 정답 코드에서 `AssertUnwindSafe(…)` 를 뗀 것을 rustc 1.92 로 지어 돌림 — 오류 없이 "총 결과: 12 성공, 0 실패". 「이 예제에서」로 한정했다 | 고침 |
| `2-summary.md`:389 | 사실 | "쓰이지 않는 코드 경고를 낼 수 있다 (확인 필요)" → 경고 다섯 개의 대상 | rustc 1.92 의 경고: "unused variable: `amount`" · "unused variable: `transaction_id`" · "method `refund` is never used" · "struct `StripeGateway` is never constructed" · "field `refund_result` is never read" | 고침 |

돌려서 맞은 것: 정답 코드 전체 · 퀴즈 1(`-150 / 100 = -1` · `-150 % 100 = -50` · `-50 / 100 = 0`) · 퀴즈 7(`"원".len()` = 3 · `to_uppercase()` 는 그대로) · 퀴즈 8(`Debug` 를 뺀 `Money` 의 `assert_eq!` 는 E0277 "`Money` doesn't implement `Debug`", 필드 비교는 그대로 됨) · `String` 과 `&str` 의 `assert_eq!`.

문장 다듬기: 0줄.

갈래별 수: 사실 7 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### rust-practical/10-logging

본 것: `2-summary.md` 324줄 · `1-question.md` 232줄 · `3-answer.md` 612줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:320 · 267 | 사실 | "실제 `env_logger` 는 … 가장 구체적인(긴) 이름을 고른다고 알려져 있다(확인 필요)" → 단정 + 차례를 바꿔 적어도 같다는 예 · 표의 "같다고 보장하지 않는다" → "다르다" | `env_logger:crates/env_filter/src/filter.rs` "Sort the directives by length of their name" · `env_logger:crates/env_filter/src/directive.rs` "Search for the longest match, the vector is assumed to be pre-sorted." `for directive in directives.iter().rev()` · 같은 파일의 시험 `filter_beginning_longest_match` | 고침 |
| `2-summary.md`:228 | 사실 | 「접두사 일치는 이름 경계를 모른다」에 "실제 `env_logger` 도 접두사로 찾으므로 같은 일이 생긴다"를 덧붙임 | `env_logger:src/lib.rs` "the log can be filtered using prefix-search based on the specified log target. For example, `RUST_LOG=example` would match the following targets: … `examples::and_more_examples`" | 고침 |
| `2-summary.md`:67 | 사실 | "변형(variant)을 **선언한 차례대로** 작은 것부터 큰 것이 된다" → 값을 직접 매기면 그 값을 따른다는 한정을 덧붙임(조사 「을」도 「이」로) | `std:core/src/cmp.rs` "When `derive`d on enums, variants are ordered primarily by their discriminants." · 돌림 — `enum L { A = 5, B = 1 }` 에서 `L::A < L::B` 는 `false` | 고침 |
| `2-summary.md`:264 | 사실 | `Duration` 의 `Debug` 꼴 "(확인 필요)" → 표준 문서의 말과 1.92 의 꼴 | `std:core/src/fmt/mod.rs` "`Debug` implementations of types provided by the standard library (`std`, `core`, `alloc`, etc.) are not stable, and may also change with future Rust versions." · 돌림 — `1.5ms` · `42ns` | 고침 |
| `2-summary.md`:321 | 사실 | "레벨을 먼저 확인한 뒤에야 메시지를 꾸민다고 알려져 있다(확인 필요)" → 단정 | `log:src/macros.rs` `if lvl <= $crate::STATIC_MAX_LEVEL && lvl <= $crate::max_level() { … }` 안에서 `format_args!` 를 넘긴다 | 고침 |
| `2-summary.md`:322 | 사실 · 이해 | 파사드의 "(확인 필요)" → 단정 + 「파사드」를 한 번 풀어 씀 + `RUST_LOG` 가 없으면 `error` 만 | `log:src/lib.rs` "If no logging implementation is selected, the facade falls back to a “noop” implementation that ignores all log messages." · `env_logger:src/lib.rs` "**By default all logging is disabled except for the `error` level**" | 고침 |
| `2-summary.md`:323 | 사실 | `let _ =` 의 "(확인 필요)" → "(rustc 1.92 로 확인)" | 돌림 — `let _ = S("a");` 는 다음 줄보다 먼저 `drop a` 를 찍고, `let _b = S("b");` 는 함수 끝에서 찍는다 | 고침 |
| `2-summary.md`:324 | 사실 | `%` · `?` 의 "(확인 필요)" → 단정 | `tracing:tracing/src/lib.rs` "The `?` sigil is shorthand that specifies a field should be recorded using its [`fmt::Debug`] implementation" · "The `%` sigil operates similarly, but indicates that the value should be recorded using its [`fmt::Display`] implementation" | 고침 |
| `2-summary.md`:325 | 사실 | "`tracing` 은 스팬에 들어가고 나오는 일을 재개 시점마다 다시 맞춰 준다(확인 필요)" → 그렇게 해 주는 것은 `#[instrument]` · `.instrument(span)` 이고, `enter()` 의 가드를 `.await` 너머로 쥐면 틀어진다 | `tracing:tracing/src/span.rs` "`Span::enter` should be used very carefully or avoided entirely. Holding the drop guard returned by `Span::enter` across `.await` points will result in incorrect traces." · "This will enter the span _every_ time the future is polled, and exit it whenever the future yields." | 고침 |
| `2-summary.md`:326 | 사실 | (새 줄) 「동작 방식 (6)」의 `.json()` 은 `json` feature 가 있어야 하고, `#[instrument]` 는 인자를 `Debug` 로 기록한다 | `tracing:tracing-subscriber/Cargo.toml` `default = ["smallvec", "fmt", "ansi", "tracing-log", "std"]` · `json = [...]` · 돌림(tracing-subscriber 0.3.24 — `json` 없이 `.json()` 은 E0599) · `tracing:tracing-attributes/src/lib.rs` "arguments passed to `skip` do _not_ need to implement `fmt::Debug`" | 고침 |

돌려서 맞은 것: 정답 코드 전체(경고 없음) · 퀴즈 1(여섯 줄, `db::pool` 의 `Trace` 만 빠짐) · 퀴즈 2(시작 둘 → `db_query 완료` → `http_request 완료`, 필드는 완료 줄에만). 퀴즈 3 · 6 은 `enabled` 를 읽어 대조했다.

글이 「원본에 근거 없음 — 추론」으로 둔 "한국에서 보면 시가 9시간 어긋난다"는 맞다(`UNIX_EPOCH` 는 UTC 기준) — 표시는 그대로 두었다.

문장 다듬기: 0줄.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-practical/11-config

본 것: `2-summary.md` 374줄 · `1-question.md` 248줄 · `3-answer.md` 689줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:371 · 229 · 318 | 사실 | "`__` 를 중첩 구분자로 쓰려면 `Environment::with_prefix("APP").separator("__")` 처럼 … (확인 필요)" → 그 꼴은 `APP__DATABASE__URL` 을 찾는다 · 팁의 `APP_DATABASE__URL` 은 `.prefix_separator("_").separator("__")` · `with_prefix("APP")` 만으로는 중첩이 풀리지 않는다 | `config:src/env.rs` 의 `prefix_separator` 문서 "Defaults to [`separator`](Environment::separator()) if that is set, otherwise `_`." 와 `collect` 의 `(None, Some(sep)) => sep` · 돌림(config 0.15.27 — `APP_DATABASE__URL` 을 준 채로: `with_prefix` 만 = 파일 값 · `.separator("__")` = 파일 값(`APP_PORT` 도 무시) · `.prefix_separator("_").separator("__")` = 환경변수 값 · `APP__DATABASE__URL` 을 주면 `.separator("__")` 가 읽음) · `v0.14.0` 의 `src/env.rs` 도 같은 식 | 고침 |
| `2-summary.md`:299 · `3-answer.md`:89 | 사실 | "… 구분자를 `__` 로 따로 둔다는 것이 팁의 뜻으로 읽힌다(원본에 근거 없음 — 추론)" → 단정 + `max_connections` 의 예 | `config:src/env.rs` "Consider a nested configuration such as `redis.password`, a separator of `_` would allow an environment key of `REDIS_PASSWORD` to match." · 돌림 — `.separator("_")` 에 `APP_DATABASE_MAX_CONNECTIONS=50` 을 주면 `database.max.connections` = `50` 이 되고 `max_connections` 필드는 파일 값 10 이 남는다 | 고침 |
| `2-summary.md`:317 · 372 | 사실 | "뒤에 더한 소스가 이기는 것으로 알려져 있다(확인 필요)" · 표의 "(원본 팁의 주장 · 확인 필요)" → 단정 | `config:src/builder.rs` "It registers ordered sources of configuration to later build consistent [`Config`] from them." · 돌림 — 파일 → 환경변수 차례면 환경변수 값, 환경변수 → 파일 차례면 파일 값 | 고침 |
| `2-summary.md`:231 | 낡음 | 원본의 `config = "0.14"` · `toml = "0.8"` · `dotenv = "0.15"` 뒤에 지금의 최신 판을 덧붙임 | crates.io — `config` 0.15.27(0.15.0 = 2024-12-17) · `toml` 1.2.3 · `dotenv` 0.15.0(2019 뒤로 새 판 없음) | 고침 |
| `2-summary.md`:373 | 사실 | "`dotenv` 크레이트는 관리가 멈춰 … 알려져 있다(확인 필요)" → RustSec 의 알림 번호와 대안 | <https://github.com/rustsec/advisory-db/blob/main/crates/dotenv/RUSTSEC-2021-0141.md> `informational = "unmaintained"` · `date = "2021-12-24"` · "# dotenv is Unmaintained" · Alternatives: dotenvy · <https://github.com/allan2/dotenvy/blob/main/README.md> "A well-maintained fork of the dotenv crate." | 고침 |
| `2-summary.md`:370 | 사실 | `try_deserialize` 의 "(확인 필요)" → `T: Deserialize` | `config:src/config.rs` `pub fn try_deserialize<'de, T: Deserialize<'de>>(self) -> Result<T>` | 고침 |
| `2-summary.md`:322 | 사실 | `derive(Debug)` 꼴의 "(확인 필요)" → 표준 문서의 말 | `std:core/src/fmt/mod.rs` "Derived `Debug` formats are not stable, and so may change with future Rust versions." | 고침 |
| `2-summary.md`:374 | 사실 | "커맨드라인 층은 흔히 `clap` 크레이트로 읽어 마지막에 덮는다(확인 필요)" | 「흔히」를 받쳐 줄 1차 출처가 없다(clap 이 있다는 것은 crates.io 로 확인 — 4.6.10) | 확인하지 못함 |
| `2-summary.md`:375 | 사실 | "민감 필드는 `Debug` 를 직접 구현해 가리는 방식이 쓰인다(확인 필요)" | 비밀 값을 감싸는 크레이트(secrecy)의 README 는 "secrets aren't accidentally copied, logged, or otherwise exposed" 까지만 적는다 — 「`Debug` 를 직접 구현」이라는 꼴을 받쳐 주는 문장을 찾지 못했다 | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(경고 하나 — `timeout_secs` 가 읽히지 않음) · 퀴즈 1(소스 목록 `["defaults", "toml_file", "env_vars"]` · `0.0.0.0:9090 (workers: 2)` · `debug (json)`) · 퀴즈 2(`port=8080, log=warn, db_pool=50, workers=8`) · 퀴즈 3(`[info"  # trace, debug, info, warn, error]`) · 퀴즈 7(`abc` · `70000` 은 아래 층의 3000 이 남고 `build` 는 통과, `0` 은 `Err`) · 퀴즈 8(`[logging]` 아래의 `url` 이 `database.url` 로) · 모르는 프로필 `prod` 는 `sources` 에만 남음.

문장 다듬기: 0줄.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### rust-project-structures/03-logging-tracing

본 것: `2-summary.md` 392줄 · `1-question.md` 252줄 · `3-answer.md` 358줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:70 ~ 71 · 283 ~ 284 · 331 · `3-answer.md`:345 | 사실 | "차례를 바꾸면 비교 결과도 함께 바뀌고" · "derive 한 비교는 변형의 차례(이 코드에서는 판별값 0~4 와 같다)를 따른다" · 표의 "어느 쪽을 따르는지는 확인 필요" → derive 한 비교는 판별값을 따른다(이 코드는 판별값을 직접 적었으므로 선언 차례만 바꿔서는 비교가 바뀌지 않는다) | `std:core/src/cmp.rs` "When `derive`d on enums, variants are ordered primarily by their discriminants. … However, manually setting the discriminants can override this default behavior" · 돌림 — `enum L { A = 5, B = 1 }` 에서 `L::A < L::B` 는 `false` | 고침 |
| `2-summary.md`:218 | 사실 | (새 줄) 예제의 `Cargo.toml` 은 `env-filter` 만 켜는데 초기화 코드의 `.json()` 은 `json` 기능이 있어야 한다 | `tracing:tracing-subscriber/Cargo.toml` 의 `default` 에 `json` 이 없다 · 돌림(tracing-subscriber 0.3.24 · `features = ["env-filter"]`) — `fmt().with_env_filter(EnvFilter::from_default_env()).json()` 은 E0599 "no method named `json` found for struct `SubscriberBuilder…`" | 고침 |
| `2-summary.md`:322 | 사실 | 「필드 없는 Span」의 "(코드에서 읽은 것)" → "(rustc 1.92 로 확인)" | 돌림 — 필드 없는 Span 의 줄이 `  SPAN [outer]  elapsed=10.183ms`(공백 둘) | 고침 |
| `2-summary.md`:332 | 사실 | `thread::sleep` 의 "(확인 필요)" → 문서의 말 | `std:std/src/thread/mod.rs` "The thread may sleep longer than the duration specified due to scheduling specifics or platform-dependent functionality. It will never sleep less." | 고침 |
| `2-summary.md`:334 | 사실 | `{:.3?}` 의 "(정확한 꼴은 확인 필요)" → 1.92 의 꼴 | 돌림 — `10.168ms` · `1.500µs` · `2.000s` · `std:core/src/fmt/mod.rs` 의 `Debug` 가 안정적이지 않다는 문장 | 고침 |
| `2-summary.md`:389 ~ 390 | 사실 | `skip` · `%` · `?` 의 "(확인 필요)" → 단정 | `tracing:tracing-attributes/src/lib.rs` "To skip recording one or more arguments to a function or method, pass the argument's name inside the `skip()` argument … arguments passed to `skip` do _not_ need to implement `fmt::Debug`" · `tracing:tracing/src/lib.rs` 의 `?` · `%` 문장 · 돌림(`#[instrument(skip(db))]` 의 줄이 `get_user{id=3}` — `db` 는 없다) | 고침 |
| `2-summary.md`:391 | 사실 | `init()` 은 패닉 · `try_init()` 은 오류의 "(확인 필요)" → "(0.3.24 로 확인)" | `tracing:tracing-subscriber/src/util.rs` "This method panics if a global default subscriber has already been set" · 돌림 — 두 번째 `try_init()` 은 `Err`, 두 번째 `init()` 은 "Unable to install global subscriber" 패닉 | 고침 |
| `2-summary.md`:392 | 사실 | `exit` · `forget` 의 "찍히지 않을 수 있다(확인 필요)" → "찍히지 않는다" | `std:std/src/process.rs` "no destructors on the current stack or any other thread's stack will be run" · `std:core/src/mem/mod.rs` "Takes ownership and “forgets” about the value **without running its destructor**." | 고침 |
| `2-summary.md`:393 | 사실 | `Instrument` 의 "(확인 필요)" → poll 마다 들어가고 나온다 · `enter()` 의 경고 | `tracing:tracing/src/span.rs` — rust-practical/10 과 같은 대목 | 고침 |
| `2-summary.md`:394 ~ 395 | 사실 | `Instant` 의 "(확인 필요)" → 표준 문서의 말 · (새 줄) `EnvFilter::from_default_env()` 는 `RUST_LOG` 가 없으면 `ERROR` 만 | `std:std/src/time.rs` "A measurement of a monotonically nondecreasing clock." · `tracing:tracing-subscriber/src/filter/env/mod.rs` `pub const DEFAULT_ENV: &'static str = "RUST_LOG";` · "a default directive enabling the [`ERROR`] level is added" · 돌림 — `RUST_LOG` 없이는 `info!` 가 한 줄도 안 찍히고, `RUST_LOG=info,trtest::handlers=debug` 로는 `DEBUG trtest::handlers: …` 까지 찍힌다 | 고침 |

돌려서 맞은 것: 정답 코드 전체(경고 하나 — `Trace` · `Warn` 변형이 만들어지지 않음) · 퀴즈 1(네 줄의 차례 · `db_query` 10.168ms ≤ `handle_request` 11.278ms) · 퀴즈 2(`b` 만) · 퀴즈 3(`let _` 은 SPAN 줄이 먼저 · `let _guard` 는 `작업 중` 이 먼저) · 퀴즈 10(`{ version = "0.3", … }`) · 「어디서 틀리나 2」(`drop` 을 빼면 `db_query` 줄이 마지막 로그 뒤, 바깥 Span 줄 바로 앞). 실제 tracing 으로 맞은 것: `target` 이 모듈 경로(`trtest::handlers`)로 찍히고 `RUST_LOG` 의 `trtest::handlers=debug` 가 그 모듈의 `debug!` 만 연다.

다른 글과 어긋나는 곳: 없다. 「`tracing` 은 `log` 의 상위 호환」은 원본 팁의 말로 적혀 있다 — `tracing` 문서는 `tracing-log` 라는 「compatibility layer」가 `log` 의 기록을 `tracing` 이벤트로 바꿔 준다고만 적는다.

문장 다듬기: 0줄.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 끝

- 검사: `check_notes.py --all` 901 PASS / 0 FAIL(시작 전과 같다) · `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL) · `gen_area_readme.py --check` 통과 · 검사기의 테스트 통과. 동기화 스크립트의 테스트는 첫 번에 하나가 떨어졌고(다른 검사와 한꺼번에 돌린 때) 이어서 세 번 다시 돌려 세 번 모두 35개가 통과했다 — 글과 무관한, 시간을 재는 시험이다.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `origin/main` 과의 diff 에 제목 줄의 변화 0 · 질문 수(9 · 10 · 9 · 10 · 10)와 정답 수가 고치기 전과 같음 · 파일 목록 같음 · `1-question.md` 는 다섯 주제 모두 고치지 않음.
- 제목에 틀린 수가 든 곳 하나: `rust-practical/09-testing/3-answer.md` 의 퀴즈 3 정답 제목("11 성공 … 열한 검사")은 12 가 맞다. 제목 줄이라 그대로 두고 본문에 한 줄을 적었다 — 제목을 고칠지는 따로 정한다.
- 이 갈래에서 되풀이되는 꼴(묶음 01 ~ 03 에 더해): ⑧ 「예상」으로 적힌 퀴즈 출력이 돌려 보면 다르다 — 빈 `f64` 합의 `-0`(Rust 1.82 부터) · 검사 수를 잘못 센 합. 정답 코드는 빠짐없이 돌려 출력과 견준다. ⑨ 원본이 문자열로만 찍는 「실제 크레이트 사용법」은 그대로는 돌지 않는 곳이 있다 — 켜지 않은 feature 의 메서드(`.json()`) · 기본으로는 켜지지 않는 동작(config 의 `__` 중첩). 작은 프로그램을 지어 원본의 꼴 그대로 돌려 본다. ⑩ 원본 `Cargo.toml` 주석의 판이 그 사이 올랐다(sqlx 0.9 · config 0.15 · toml 1.x) — 지워진 feature 이름까지 CHANGELOG 로 본다. ⑪ derive 한 `PartialOrd` 를 「선언 차례」로 풀이한 글 — 판별값을 직접 적은 enum 에서는 판별값을 따른다.

### 묶음 04 의 교차 대조

사실 · 질문정답 · 낡음으로 고친 것을 모두 출처를 새로 받고 rustc 1.92.0 · config 0.15.27 · tracing-subscriber 0.3.24 · env_logger 0.11 로 다시 돌려 대조했다(sqlx 는 소스와 문서로만 대조했다). 아래 셋은 새로 쓴 문장이 지나치게 넓어 바로잡았고, 나머지는 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `rust-practical/09-testing/2-summary.md`:383 | 사실 | "`tests/` 의 통합 테스트는 라이브러리 crate 에만 걸 수 있다" → 바이너리 crate 에서 안 되는 것은 함수를 `use` 로 가져오는 일이고, 실행 파일을 돌려 보는 통합 테스트는 쓸 수 있다 | `book:ch11-03-test-organization.md` "we can’t create integration tests in the _tests_ directory and bring functions defined in the _src/main.rs_ file into scope with a `use` statement" · 돌림 — 라이브러리가 없는 패키지의 `tests/bin.rs` 에서 `env!("CARGO_BIN_EXE_…")` 로 실행 파일을 돌린 테스트가 통과 | 고침 |
| `rust-practical/10-logging/2-summary.md`:326 | 사실 | "`#[tracing::instrument]` 는 함수의 인자를 `Debug` 로 기록하므로" → 기본 타입이 아닌 인자를 `Debug` 로 찍는다 | `tracing:tracing-attributes/src/lib.rs` "Arguments that are `tracing` [primitive types] implementing the [`Value` trait] will be recorded as fields of that type. Types which do not implement `Value` will be recorded using [`fmt::Debug`]." | 고침 |
| `rust-practical/11-config/2-summary.md`:318 | 사실 | "구분자를 지정하지 않으면 중첩을 풀지 않는다" → "이름 속 밑줄을 중첩으로 풀지 않는다" | 돌림 — `with_prefix("APP")` 만 준 채로 이름에 점이 든 `APP_DATABASE.URL` 을 주면 `database.url` 이 덮인다(`APP_DATABASE__URL` 은 덮지 못한다) | 고침 |

## 묶음 05 (2026-12-24) — rust-project-structures 08 · 09 · 10, rust-systems 03 · 13

기준 `origin/main` = `8f8ba0c5a`(앞선 묶음의 커밋 `275aebe00` 위에 이어 했다). 검사기 기준 수(시작 전) 901 PASS / 0 FAIL.

다섯 주제의 정답 코드는 rustc 1.92.0(64비트 Linux · glibc 2.39)으로 모두 컴파일해 돌렸고, 퀴즈의 「예상」 출력과 경계 질문의 답은 작은 프로그램을 따로 지어 하나씩 돌려 견주었다. 문자열로만 찍는 「실제 크레이트 사용법」은 jsonwebtoken 12.0.0 · memmap2 0.9.12 로 작은 프로젝트를 지어 원본의 꼴 그대로 돌려 보았다(tower · tower-http · axum 은 소스와 문서로만 대조했다).

출처의 줄임 — `jwt:<경로>` 는 <https://github.com/Keats/jsonwebtoken/blob/master/> · `tower:<경로>` 는 <https://github.com/tower-rs/tower/blob/master/> · `tower-http:<경로>` 는 <https://github.com/tower-rs/tower-http/blob/main/tower-http/> · `axum:<경로>` 는 <https://github.com/tokio-rs/axum/blob/main/axum/> · `memmap2:<경로>` 는 <https://github.com/RazrFalcon/memmap2-rs/blob/master/> · `reference:<파일>` 은 <https://github.com/rust-lang/reference/blob/master/src/> · `edition:<파일>` 은 <https://github.com/rust-lang/edition-guide/blob/master/src/> · `rustc-book:<파일>` 은 <https://github.com/rust-lang/rust/blob/1.92.0/src/doc/rustc/src/> · `RELEASES` 는 <https://github.com/rust-lang/rust/blob/1.92.0/RELEASES.md> · `man:<이름>` 은 <https://man7.org/linux/man-pages/> 의 쪽 · `posix:<이름>` 은 <https://pubs.opengroup.org/onlinepubs/9699919799/functions/> 의 쪽이다. RFC 는 <https://www.rfc-editor.org/rfc/> 의 글이다.

### rust-project-structures/08-auth-jwt

본 것: `2-summary.md` 378줄 · `1-question.md` 204줄 · `3-answer.md` 398줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:320 | 낡음 | `encode` · `decode` 의 꼴이 "버전마다 다를 수 있음 (확인 필요)" → 원본의 꼴은 11 까지의 것 · 12.0.0(2026-11-13)부터 `from_secret` 이 `Result` 를 돌려줘 `?` 가 붙는다 · 10.0.0 부터 암호 구현 feature 를 골라야 한다 · `Claims` 는 serde derive 가 있어야 한다 | `jwt:CHANGELOG.md` "## 12.0.0 (2026-11-13) … BREAKING: `EncodingKey` and `DecodingKey` reject empty HMAC keys" · "## 10.0.0 (2025-09-29) BREAKING: now using traits for crypto backends, you have to choose between `aws_lc_rs` and `rust_crypto`" · `jwt:src/encoding.rs` `pub fn from_secret(secret: &[u8]) -> Result<Self>`(v11.1.0 태그에서는 `-> Self`) · 돌림(12.0.0 · `rust_crypto`) — 원본 꼴 그대로는 E0308 "expected `&EncodingKey`, found `&Result<EncodingKey, Error>`", `?` 를 붙이면 발급 · 검증이 돈다 | 고침 |
| `2-summary.md`:375 | 사실 | `Validation::default()` 의 "(확인 필요)" → `validate_exp: true` · `exp` 가 없으면 오류 · leeway 60초 · 허용 알고리즘 HS256 | `jwt:src/validation.rs` `required_claims.insert("exp".to_owned())` · `leeway: 60` · `validate_exp: true` · "Defaults to `vec![Algorithm::HS256]`" · 돌림 — 30초 전에 만료된 토큰은 통과, 90초 전에 만료된 토큰은 `ExpiredSignature` | 고침 |
| `2-summary.md`:287 | 사실 | "아주 큰 만료 초를 주면 넘칠 수 있다" → 만료 초 `u64::MAX` 로 디버그 빌드의 `generate` 가 패닉한다 | 돌림 — "attempt to add with overflow"(`-O` 로 지으면 패닉 없음) | 고침 |
| `2-summary.md`:291 | 사실 | 쓰지 않는 import 경고의 "(확인 필요)" → 경고 글 | 돌림 — "warning: unused import: `std::collections::HashMap`" | 고침 |
| `2-summary.md`:315 | 사실 | 일반 `+` 넘침의 "(확인 필요)" → Reference 의 말과 돌린 결과 | `reference:expressions/operator-expr.md` "Integer operators will panic when they overflow when compiled in debug mode. The `-C debug-assertions` and `-C overflow-checks` compiler flags can be used to control this more directly." | 고침 |
| `2-summary.md`:316 | 사실 | `SystemTime` 의 "(확인 필요)" → 문서의 말 | `std:std/src/time.rs` "Distinct from the [`Instant`] type, this time measurement **is not monotonic**. … comparing two `SystemTime` instances … returns a [`Result`]" | 고침 |
| `2-summary.md`:373 | 사실 | base64url 의 "(확인 필요)" → RFC | RFC 7519 3절 "A JWT is represented as a sequence of URL-safe parts separated by period ('.') characters. Each part contains a base64url-encoded value." · 돌림 — 12.0.0 이 낸 토큰의 가운데 조각이 base64url 인 JSON | 고침 |
| `2-summary.md`:374 | 사실 | 일정 시간 비교의 "(확인 필요)" → RFC 가 적는 범위를 덧붙임(「일정 시간 비교」라는 방법까지는 적지 않는다) | RFC 7515 10.9절 "When cryptographic algorithms are implemented in such a way that successful operations take a different amount of time than unsuccessful operations, attackers may be able to use the time difference to obtain information about the keys employed. Therefore, such timing differences must be avoided." | 고침 |
| `2-summary.md`:376 | 사실 | `alg: none` 의 "(확인 필요)" → RFC | RFC 8725 2.1절 "The algorithm can be changed to "none" by an attacker, and some libraries would trust this value" · 3.1절 "Libraries MUST enable the caller to specify a supported set of algorithms" | 고침 |
| `2-summary.md`:377 | 사실 | 401 · 403 의 "(확인 필요)" → RFC | RFC 9110 15.5.2절 "lacks valid authentication credentials for the target resource" · 15.5.4절 "the server understood the request but refuses to fulfill it. … the server considers them insufficient to grant access" | 고침 |
| `2-summary.md`:321 | 사실 | 「`jsonwebtoken` 이 Rust 에서 가장 많이 쓰인다」 — 내려받은 수를 견준 1차 자료를 열지 않았다 | — | 확인하지 못함 |
| `2-summary.md`:378 | 사실 | 「JWT 는 발급 뒤 개별로 취소하기 어렵다」 — 규격의 문장으로는 찾지 못했다(RFC 7519 · 8725 에 `revoc` 로 시작하는 낱말이 없다) | — | 확인하지 못함 |
| `2-summary.md` 「어디서 틀리나 3」 | 구조 | 「HTTP 의 인증 방식 이름(`Bearer`)은 대소문자를 가리지 않는다 — 이 예제의 `strip_prefix` 는 가린다」를 한 줄 더하는 안 | RFC 9110 11.1절 "It uses a case-insensitive token to identify the authentication scheme" | 제안 |

돌려서 맞은 것: 정답 코드 전체(다섯 시나리오의 줄 · 끝의 중괄호) · 퀴즈 1 ~ 3 의 「예상」 · 퀴즈 4(`exp` 를 늘리면 `InvalidSignature`) · 퀴즈 7(`kim.lee` 통과 · `kim:lee` 는 `InvalidFormat`) · 퀴즈 8(만료 초 0 으로 `now == exp` 일 때 `Ok`) · 퀴즈 9(`bearer abc.def` · `Bearer ` 둘 다 「잘못된 토큰 형식」) · 「어디서 틀리나 3」의 `Bearer  x`(토큰이 `" x"`) · 「어디서 틀리나 5」의 빈 비밀키(어떤 페이로드든 `0000000000000000`).

문장 다듬기: 0줄.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### rust-project-structures/09-middleware-tower

본 것: `2-summary.md` 353줄 · `1-question.md` 198줄 · `3-answer.md` 401줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:352 | 낡음 | `tower-http` 의 기능 플래그 "(확인 필요)" → 모든 미들웨어가 기본으로 꺼져 있다 · 원본 예시의 `TimeoutLayer::new` 는 `tower-http` 의 것이라면 0.6.7 부터 deprecated(`with_status_code` 를 쓴다) · `tower` 에도 `TimeoutLayer::new` 가 따로 있다 | `tower-http:src/lib.rs` "All middleware are disabled by default and can be enabled using [cargo features]." · `tower-http:CHANGELOG.md` "# 0.6.7 … `TimeoutLayer::new()` should be replaced with `TimeoutLayer::with_status_code()`" · `tower-http:src/timeout/service.rs` `#[deprecated(since = "0.6.7", note = "Use `TimeoutLayer::with_status_code` instead")]` · `tower:tower/src/timeout/layer.rs` `pub const fn new(timeout: Duration) -> Self` | 고침 |
| `2-summary.md`:351 | 사실 | axum 의 "(확인 필요)" → `MethodRouter::layer` · `route_layer` · `Router::layer` 를 이어 부르면 대체로 아래에서 위로 · `ServiceBuilder` 로 모으면 위에서 아래로 | `axum:src/docs/middleware.md` "To method routers with [`MethodRouter::layer`] and [`MethodRouter::route_layer`]" · "Generally speaking, this results in middleware being executed from bottom to top." · "`ServiceBuilder` works by composing all layers into one such that they run top to bottom." | 고침 |
| `2-summary.md`:347 | 사실 | 실제 `Service` 의 "(확인 필요)" → `Service<Request>` · `poll_ready(&mut self, cx)` · `call(&mut self, req)` | `tower:tower-service/src/lib.rs` `pub trait Service<Request>` · `type Response` · `type Error` · `type Future` · `fn poll_ready(&mut self, cx: &mut Context<'_>) -> Poll<Result<(), Self::Error>>` · `fn call(&mut self, req: Request) -> Self::Future` | 고침 |
| `2-summary.md`:348 | 사실 | 실제 `Layer` 의 "(확인 필요)" → 단정 | `tower:tower-layer/src/lib.rs` `pub trait Layer<S> { type Service; fn layer(&self, inner: S) -> Self::Service; }` | 고침 |
| `2-summary.md`:350 | 사실 | 정적 디스패치 · `Box<dyn Service>` 의 "(확인 필요)" → 돌린 결과 | 돌림 — `std::any::type_name` 이 `…CorsMiddleware<…AuthMiddleware<…LoggingMiddleware<…AppHandler>>>` · `impl Service for Box<dyn Service>` 를 더한 뒤 `Box<dyn Service>` 를 `LoggingMiddleware` 로 다시 감싸 부름 · `book:ch10-01-syntax.md` "Rust accomplishes this by performing monomorphization of the code using generics at compile time." | 고침 |
| `2-summary.md`:353 | 사실 | dead code 경고의 "(확인 필요)" → 경고 글 | 돌림 — "warning: field `body` is never read … `Request` has derived impls for the traits `Clone` and `Debug`, but these are intentionally ignored during dead code analysis" | 고침 |
| `2-summary.md`:296 | 사실 | `Instant` 의 "(확인 필요)" → 문서의 표와 덧붙인 말 | `std:std/src/time.rs` "The following system calls are [currently] being used by `now()` … UNIX … [clock_gettime] with `CLOCK_MONOTONIC` … **Disclaimer:** These system calls might change over time." | 고침 |
| `2-summary.md`:275 | 사실 | 「헤더 이름은 대소문자를 가리지 않는다」에 출처를 붙임 | RFC 9110 5.1절 "Field names are case-insensitive" | 고침 |
| `2-summary.md`:349 | 사실 | 「타임아웃은 동기 `call` 로는 바깥에서 끊기 어렵다」 — 설계의 풀이라 문서의 문장으로 대조하지 못했다(`tower:tower/src/timeout/mod.rs` 는 "If the response does not complete within the specified timeout, the response will be aborted." 라고만 적는다) | — | 확인하지 못함 |

`ServiceBuilder` 의 차례(위에 쓴 층이 바깥)는 맞았다 — `tower:tower/src/builder/mod.rs` "Layers that are added first will be called with the request first. The argument to `service` will be last to see the request."

돌려서 맞은 것: 정답 코드 전체(네 요청의 줄) · 퀴즈 1 ~ 3 · 8 의 「예상」 · 퀴즈 6(`[CORS] 거부: http://b.com` 을 찍고도 200) · 퀴즈 7(`"Bearer 토큰값입니다"` 는 "byte index 17 is not a char boundary; it is inside '입' (bytes 16..19)" 로 패닉) · 「문법」의 `PathPrinter` · 소문자 `authorization` 은 401.

문장 다듬기: 0줄.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### rust-project-structures/10-testing-patterns

본 것: `2-summary.md` 358줄 · `1-question.md` 209줄 · `3-answer.md` 373줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:190 · 269 · 349 | 낡음 | (새 줄 · 덧붙임) 지금 문서의 이름은 `--no-capture` 이고 `--nocapture` 는 옛 이름이다 | `rustc-book:tests/index.md` "#### `--no-capture` … `--nocapture` is a deprecated alias for `--no-capture`." · 돌림 — 1.92 에서 둘 다 통한다 | 고침 |
| `2-summary.md`:189 · 268 | 사실 | "테스트 안의 `println!` 은 기본으로 감춰지고" · "표준 출력을 가둔다" → 감춰지는 것은 통과한 테스트의 출력이고 실패한 테스트의 것은 보여 준다 | `rustc-book:tests/index.md` "Usually the output is captured, and only displayed if the test fails." · `book:ch11-02-running-tests.md` "By default, if a test passes, Rust’s test library captures anything printed to standard output." · 돌림 — 실패한 테스트의 `println!` 만 `---- … stdout ----` 아래에 찍힘 | 고침 |
| `2-summary.md`:236 | 사실 | "`#[test]` 함수 자체는 테스트 빌드가 아니면 실행되지 않지만, 모듈 안의 다른 항목은 실린다" → "컴파일되지 않지만 … 컴파일된다" | `reference:attributes/testing.md` "These functions are only compiled when in test mode." · 돌림 — `#[cfg(test)]` 없는 `mod tests` 안의 `#[test]` 함수가 없는 함수를 불러도 `rustc` 는 통과하고 `rustc --test` 에서만 E0425 | 고침 |
| `2-summary.md`:280 | 사실 | 쓰이지 않는 코드 경고의 "(확인 필요)" → 경고 글 | 돌림 — "warning: method `is_positive` is never used" | 고침 |
| `2-summary.md`:298 | 사실 | `mockall` · `proptest` 의 "확인 필요" 를 뗌 | `mockall` 소스의 문서 주석 "`#[automock]` … It can mock most traits, or structs" · `proptest` README(아래 줄) | 고침 |
| `2-summary.md`:299 | 사실 | `i64` 넘침의 "(확인 필요)" → 돌린 결과 | 돌림 — `Money::new(i64::MAX / 2, "KRW").multiply(3)` 은 `cargo test` 에서 "attempt to multiply with overflow", `cargo test --release` 에서 통과 · `reference:expressions/operator-expr.md`(08 과 같은 대목) | 고침 |
| `2-summary.md`:354 | 사실 | `Result` 를 돌려주는 테스트와 `#[should_panic]` 의 "(확인 필요)" → 책 | `book:ch11-01-writing-tests.md` "You can’t use the `#[should_panic]` annotation on tests that use `Result<T, E>`." | 고침 |
| `2-summary.md`:355 | 사실 | `#[ignore]` 의 "(확인 필요)" → 책 · 돌림 | `book:ch11-02-running-tests.md` "we can use `cargo test -- --ignored`" · 돌림 | 고침 |
| `2-summary.md`:356 | 사실 | 문서 테스트의 "(확인 필요)" → 「라이브러리 크레이트라면」을 붙여 단정 | Cargo 문서 `cargo test` "Documentation tests are also run by default, which is handled by rustdoc." · "--doc Test only the library's documentation." | 고침 |
| `2-summary.md`:357 | 사실 | `ok_or` 의 "(확인 필요)" → 문서의 말 | `std:core/src/option.rs` "Arguments passed to `ok_or` are eagerly evaluated; if you are passing the result of a function call, it is recommended to use [`ok_or_else`], which is lazily evaluated." | 고침 |
| `2-summary.md`:358 | 사실 | 축소의 "(확인 필요)" → README 의 말 | <https://github.com/proptest-rs/proptest/blob/main/proptest/README.md> "the input is automatically reduced to a _minimal_ test case" | 고침 |
| `2-summary.md`:359 | 사실 | `unwrap()` 의 패닉 메시지 "(확인 필요)" → 실제 메시지 | 돌림 — ``panic message: "called `Result::unwrap()` on an `Err` value: \"통화 불일치: KRW vs USD\""`` · `expected` 가 안 맞으면 "panic did not contain expected string" | 고침 |
| `3-answer.md`:30 | 사실 | "정확한 Debug 표기 꼴은 … 추론한 것이다" → 돌려 확인 | 돌림 — `add: Ok(Money { amount: 3000, currency: "KRW" })` · `다른 통화: Err("통화 불일치: KRW vs USD")` | 고침 |

돌려서 맞은 것: 정답 코드의 `main` 출력 · 테스트 아홉이 모두 통과 · 퀴즈 1(`cargo test test_money_add` 는 둘만 · "7 filtered out") · 퀴즈 3(같은 통화로 바꾸면 "test did not panic as expected") · 「어디서 틀리나 9」(USD 를 주는 가짜는 `Err("통화 불일치: KRW vs USD")`).

문장 다듬기: 0줄.

갈래별 수: 사실 12 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-systems/03-ffi-c-calling

본 것: `2-summary.md` 330줄 · `1-question.md` 155줄 · `3-answer.md` 316줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:325 | 낡음 | 2024 에디션의 "(확인 필요)" → 단정 · 원본은 `rustc --edition 2024` 로 지어지지 않는다 · `cargo new` 가 만드는 프로젝트는 2024 라 원본을 그대로 붙이면 안 된다 | `edition:rust-2024/unsafe-extern.md` "Starting with the 2024 Edition, it is now required to include the `unsafe` keyword on an `extern` block." · `edition:rust-2024/unsafe-attributes.md` 의 `#[unsafe(no_mangle)]` · 돌림 — "error: extern blocks must be unsafe" · "error: unsafe attribute used without unsafe" · `cargo new` 의 `Cargo.toml` 에 `edition = "2024"` · rustc 책 "The default is `2015`" | 고침 |
| `2-summary.md`:331 | 낡음 | "패닉이 … C 로 풀려 나가는 것은 문제가 되므로 (확인 필요)" → Rust 1.81 부터 프로세스를 중단시킨다 · `catch_unwind` 로도 못 잡는다 | `RELEASES` 1.81.0 "Abort on uncaught panics in `extern "C"` functions." · 돌림 — `extern "C" fn` 안의 `panic!` 을 `catch_unwind` 로 감싸도 "panic in a function that cannot unwind … aborting"(종료 코드 134) | 고침 |
| `2-summary.md`:326 · 266 | 사실 | "2024 에디션의 `unsafe extern` 블록 안에서는 … `safe fn`" → Rust 1.82 부터 모든 에디션 · 표의 「호출은 `unsafe` 가 필요하다」에 그 예외를 붙임 | `edition:rust-2024/unsafe-extern.md` "Rust 1.82 added the ability in all editions to mark [`extern` blocks] with the `unsafe` keyword." · "Items marked as `safe` can be used without an `unsafe` block." · 돌림 — `safe fn abs` 를 `unsafe` 없이 부름 | 고침 |
| `2-summary.md`:144 · 205 · 249 ~ 250 · `3-answer.md`:306 | 사실 | `from_bytes_with_nul` 은 "마지막이 `\0` 인지 검증" → 내부의 `\0` 도 거부한다 | `std:core/src/ffi/c_str.rs` "ensuring that the byte slice is nul-terminated and does not contain any interior nul bytes" · 돌림 — `b"hello"` 는 `Err(NotNulTerminated)`, `b"he\0llo\0"` 는 `Err(InteriorNul { position: 2 })` | 고침 |
| `2-summary.md`:244 · 273 · `3-answer.md`:71 | 사실 | `abs(INT_MIN)` 의 "(원본에 근거 없음 — 추론)" → POSIX 의 문장 | `posix:abs.html` "If the result cannot be represented, the behavior is undefined."(쪽 머리에 ISO C 를 따른다고 적혀 있다 — ISO C 원문은 열지 않았다) | 고침 |
| `2-summary.md`:246 | 사실 | `checked_abs` 의 "(확인 필요)" → 돌린 결과 | 돌림 — `i32::MIN.checked_abs()` 는 `None` | 고침 |
| `2-summary.md`:255 · 270 | 사실 | `size_t` 와 `usize` 의 "(확인 필요)" → 표준 라이브러리의 불안정 별칭 | `std:core/src/ffi/primitives.rs` "Equivalent to C's `size_t` type" · `pub type c_size_t = usize;`(`#[unstable(feature = "c_size_t", …)]`) | 고침 |
| `2-summary.md`:259 ~ 260 | 사실 | `12.0` 의 "(추론, 확인 필요)" → 돌린 결과 | 돌림 — `sqrt(144) = 12` · `{:?}` 는 `12.0` | 고침 |
| `2-summary.md`:269 | 사실 | `c_char` 의 "(확인 필요)" → `i8` 또는 `u8` · `c_int` 는 AVR · MSP430 에서 `i16` | `std:core/src/ffi/primitives.rs` 의 `c_char_definition`("These are the targets on which c_char is unsigned" … `pub(super) type c_char = u8;` · "On every other target, c_char is signed.") · `c_int = i16` 갈래 | 고침 |
| `2-summary.md`:272 | 사실 | `sqrt` 와 libm 의 "(확인 필요)" → 이 환경에서 본 것 | 돌림 — glibc 2.39 에서 `gcc -fno-builtin` 은 `-lm` 없이 "undefined reference to `sqrt'" · rustc 로 지은 예제의 `nm` 은 `U abs` · `U strlen`(glibc)과 지역 심볼 `t sqrt` · `ldd` 에 `libm` 없음 · `libcompiler_builtins` rlib 에 약한 심볼 `W sqrt` | 고침 |
| `2-summary.md`:225 | 사실 | (새 줄) 한 줄로 쓴 `as_ptr()` 에 rustc 가 기본으로 경고한다 | 돌림 — "warning: a dangling pointer will be produced because the temporary `CString` will be dropped … `#[warn(dangling_pointers_from_temporaries)]` on by default" | 고침 |
| `2-summary.md`:327 | 사실 | `std::ffi::c_char` 의 "(확인 필요)" → 1.64 부터 | `RELEASES` 1.64.0 의 안정화 목록 `ffi::c_char` | 고침 |
| `2-summary.md`:328 | 사실 | `c"hello"` 의 "(확인 필요)" → 1.77 부터 | `RELEASES` 1.77.0 "Stabilize C-string literals." · 돌림 | 고침 |
| `2-summary.md`:329 | 사실 | `into_raw` · `from_raw` 의 "(확인 필요)" → 문서 | `std:alloc/src/ffi/c_str.rs` 의 `into_raw` · `from_raw` 문서 · 돌림(왕복) | 고침 |
| `2-summary.md`:330 | 사실 | 「`bindgen` 으로 헤더에서 뽑는 일이 많다 · `libc` 크레이트를 쓰기도 한다」 — 쓰임새의 말이라 1차 자료로 대조하지 못했다 | — | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체(원본 주석의 `12.0` 만 다르다 — 정리 글 「어디서 틀리나 9」가 이미 짚었다) · 퀴즈 1(`5` · `true`) · 퀴즈 2(`[72, 101, 108, 108, 111]` · `16`) · 퀴즈 3(`to_str` 은 `Utf8Error`, `to_string_lossy` 는 `ab�cd`) · `null 포함` 줄은 `Err(NulError(5, [104, …]))`.

문장 다듬기: 0줄.

갈래별 수: 사실 12 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### rust-systems/13-mmap

본 것: `2-summary.md` 364줄 · `1-question.md` 182줄 · `3-answer.md` 281줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:299 · 364 | 사실 | 신호 · Windows 의 "(확인 필요)" → POSIX 의 SIGBUS · Windows 의 `EXCEPTION_IN_PAGE_ERROR` | `posix:mmap.html` "references within the address range starting at pa and continuing for len bytes to whole pages following the end of an object shall result in delivery of a SIGBUS signal" · <https://github.com/MicrosoftDocs/win32/blob/docs/desktop-src/Memory/reading-and-writing-from-a-file-view.md> "Reading from or writing to a file view of a file other than the page file can cause an **EXCEPTION_IN_PAGE_ERROR** exception." · 돌림(memmap2 0.9.12) — 매핑한 뒤 파일을 길이 0 으로 줄이고 `mmap[5000]` 을 읽으면 버스 오류(종료 코드 135) | 고침 |
| `2-summary.md`:298 · 361 | 사실 | 공유 매핑의 "(확인 필요)" → `map` · `map_mut` 은 `MAP_SHARED`, `map_copy` 는 `MAP_PRIVATE` | `memmap2:src/unix.rs` 의 `libc::MAP_SHARED \| populate \| no_reserve` · `libc::MAP_PRIVATE …` · `man:man2/mmap.2.html` "MAP_SHARED Share this mapping. Updates to the mapping are visible to other processes mapping the same region" · "MAP_PRIVATE Create a private copy-on-write mapping." · 돌림 — 다른 쓰기 매핑이 쓴 42 가 읽기 매핑에서 바로 보임 | 고침 |
| `2-summary.md`:167 | 사실 | (덧붙임) 같은 프로세스 안에서 파일을 고쳐도 마찬가지다 | `memmap2:src/lib.rs` "All file-backed memory map constructors are marked `unsafe` because of the potential for *Undefined Behavior* (UB) using the map if the underlying file is subsequently modified, in or out of process." | 고침 |
| `2-summary.md`:227 | 사실 | (덧붙임) 쓰기 전용으로 연 파일에 `map_mut` 은 `PermissionDenied` | 돌림(memmap2 0.9.12 · Linux) · `man:man2/mmap.2.html` 의 `EACCES`("MAP_SHARED was requested and PROT_WRITE is set, but fd is not open in read/write (O_RDWR) mode") | 고침 |
| `2-summary.md`:242 ~ 243 | 사실 | `read` 의 "(확인 필요)" → 문서의 말 | `std:std/src/io/mod.rs` "It is not an error if the returned value `n` is smaller than the buffer size, even when the reader is not at the end of the stream yet." · `fn read_exact` | 고침 |
| `2-summary.md`:291 | 사실 | `/tmp` 의 "실패할 수 있다 (확인 필요)" → 없는 디렉터리 아래면 `NotFound` · `std::env::temp_dir()` | 돌림 — 없는 디렉터리 아래의 경로로 `File::create` 는 `Err(NotFound)` | 고침 |
| `2-summary.md`:360 | 사실 | 페이지 폴트의 "(확인 필요)" → `MAP_POPULATE` 의 문장 | `man:man2/mmap.2.html` "MAP_POPULATE … Populate (prefault) page tables for a mapping. … This will help to reduce blocking on page faults later." | 고침 |
| `2-summary.md`:362 | 사실 | `Deref` 의 "(확인 필요)" → 소스와 돌림 | `memmap2:src/lib.rs` `impl Deref for Mmap { type Target = [u8];` · 돌림 — `&mmap` 을 `&[u8]` 인자로 넘김 | 고침 |
| `2-summary.md`:363 | 사실 | `madvise` 의 "(확인 필요)" → 두 힌트와 `Mmap::advise` | `man:man2/madvise.2.html` "MADV_RANDOM Expect page references in random order. (Hence, read ahead may be less useful than normally.)" · "MADV_SEQUENTIAL … (Hence, pages in the given range can be aggressively read ahead …)" · `memmap2:src/lib.rs` `pub fn advise(&self, advice: Advice)` | 고침 |
| `2-summary.md`:365 | 사실 | 파일 잠금의 "(확인 필요)" → 문서의 말 | `man:man2/flock.2.html` "flock() places advisory locks only; given suitable permissions on a file, a process is free to ignore the use of flock() and perform I/O on the file." · `memmap2:src/lib.rs` "Solutions such as file permissions, locks or process-private (e.g. unlinked) files exist but are platform specific and limited." | 고침 |
| `3-answer.md`:34 | 이해 | "2번 줄 안의 14번째 자리" → "2번 줄의 시작(86)에서 14바이트 떨어진 자리(0 부터 세어 14번)" — 「14번째」로 읽으면 한 칸 앞(`,`)이 된다 | 논리 — 86 + 14 = 100 · 돌림(오프셋 100 의 첫 바이트가 공백) | 고침 |
| `3-answer.md` 퀴즈 2 의 제목 | 구조 | 제목의 "14번째 바이트부터" 를 "오프셋 14 부터" 로 바꾸는 안 — 제목 줄이라 그대로 두었다 | 위와 같다 | 제안 |

돌려서 맞은 것: 정답 코드 전체(파일 크기 44890 · 세 빈도 1000 · 두 조각 · `[36, 79, 122]`) · 「동작 방식 (6)」의 계산 · 퀴즈 6(`"xxABCDEF"` 는 `[]`, 길이가 같은 `"ABCDEF"` 도 `[]`, `"ABCDEFx"` 는 `[0]`) · memmap2 0.9.12 로 원본의 읽기 · 쓰기 매핑 꼴이 그대로 돈다(빈 파일의 매핑은 길이 0 으로 성공). `memmap2` 의 지금 판은 0.9.12 라 원본의 `"0.9"` 는 그대로 맞다.

문장 다듬기: 0줄.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 05 의 끝

- 검사: `check_notes.py --all` 901 PASS / 0 FAIL(시작 전과 같다) · `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL) · `gen_area_readme.py --check` 통과 · 검사기의 테스트 387개와 동기화 스크립트의 테스트 35개 통과.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `origin/main` 과의 diff 에 제목 줄의 변화 0 · 질문 수(10 · 10 · 9 · 9 · 9)와 정답 수가 고치기 전과 같음 · 파일 목록 같음 · `1-question.md` 는 다섯 주제 모두 고치지 않음.
- 다른 글에 알릴 것: `languages/rust/syntax/58-testing-unit-integration-and-doc-tests` 와 `playground/rust/rust-practical/09-testing` 에도 `--nocapture` 가 나온다(지금 문서의 이름은 `--no-capture`). `languages/rust/syntax/47-editions-2021-vs-2024-and-cargo-fix` · `history/rust/02-에디션` 은 `extern "C" {` 블록을 다룬다 — `safe fn` 이 「2024 에디션의 것」이 아니라 1.82 부터 모든 에디션의 것이라는 점을 같이 볼 만하다.
- 이 갈래에서 되풀이되는 꼴(묶음 01 ~ 04 에 더해): ⑫ 원본이 문자열로 찍는 바깥 크레이트의 호출 꼴이 그 사이의 큰 판 올림으로 깨졌다(jsonwebtoken 12 의 `from_secret` 이 `Result` · tower-http 0.6.7 의 `TimeoutLayer::new` deprecated) — CHANGELOG 의 BREAKING · Deprecated 줄을 읽고, 지을 수 있으면 원본 꼴 그대로 지어 본다. ⑬ 원본이 옛 에디션의 꼴이다(`extern "C" { }` · `#[no_mangle]`) — `rustc 파일.rs` 로는 통하지만 `cargo new` 의 기본 에디션(2024)으로는 지어지지 않는다. `--edition 2024` 로 한 번 더 지어 본다. ⑭ 「2024 에디션부터」로 적힌 기능이 실은 그 앞의 판에서 모든 에디션에 들어왔고 에디션은 의무로만 바꾼 것(`unsafe extern` · `safe fn` 은 1.82). ⑮ 검증 함수의 조건을 하나만 적은 글(`from_bytes_with_nul` 은 끝의 `\0` 과 내부의 `\0` 을 함께 본다) — 오류 타입의 변형을 모두 읽는다. ⑯ 정답의 「몇 번째」가 0 부터 센 오프셋과 섞였다 — 오프셋 계산은 돌려서 그 자리의 바이트를 본다.

### 묶음 05 의 교차 대조

사실 · 질문정답 · 낡음으로 고친 것을 모두 출처를 새로 받고 rustc 1.92.0 · jsonwebtoken 12.0.0 과 11.1.0 · memmap2 0.9.12 로 다시 돌려 대조했다(tower · tower-http · axum 은 소스와 문서로만 대조했다). 아래 다섯은 새로 쓴 문장이 지나치게 넓어 바로잡았고, 나머지는 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `rust-systems/03-ffi-c-calling/2-summary.md`:328 | 사실 | `c"hello"` 는 "Rust 1.77 부터" → 2021 에디션 이상에서만이라는 조건을 붙임(같은 글이 `rustc 파일.rs` 의 기본을 2015 로 적는다) | `reference:tokens.md` "C string literals are accepted in the 2021 edition or later." · 돌림 — 에디션 2015 · 2018 은 오류, 2021 · 2024 는 통과 | 고침 |
| `rust-systems/03-ffi-c-calling/2-summary.md`:272 | 사실 | "C 프로그램은 `-lm` 없이 `sqrt` 를 링크하지 못한다" → 실행 때 정해지는 값으로 부를 때로 한정(앞의 확인은 `-fno-builtin` 을 준 것이었다) | 돌림(gcc · glibc 2.39) — `sqrt(144.0)` 은 `-lm` 없이 링크되고, 인자가 변수면 "undefined reference to `sqrt'" | 고침 |
| `rust-project-structures/08-auth-jwt/2-summary.md`:377 | 사실 | 고치면서 빠진 한정어 "흔히" 를 되살리고, 403 대신 404 를 쓰는 경우를 덧붙임 | RFC 9110 15.5.4절 "An origin server that wishes to "hide" the current existence of a forbidden target resource MAY instead respond with a status code of 404 (Not Found)." | 고침 |
| `rust-project-structures/08-auth-jwt/2-summary.md`:320 | 사실 | 암호 구현 feature 를 "골라야 한다" → 고르지 않으면 `CryptoProvider` 를 직접 만들어 넣어야 한다는 길을 덧붙임 | `jwt:README.md` "If you select neither feature, you need to provide your own `CryptoProvider`." | 고침 |
| `rust-systems/13-mmap/2-summary.md`:299 | 사실 | Windows 에서 접근 오류가 모두 `EXCEPTION_IN_PAGE_ERROR` 로 오는 듯한 문장 → 매핑된 뷰를 읽고 쓰다 난 I/O 오류로 한정 | Microsoft 문서 「Reading and Writing From a File View」 "To guard against exceptions due to input and output (I/O) errors …" | 고침 |

## 묶음 06 (2026-12-24) — rust-testing-security 06 · 10 · 11 · 14 · 15

기준 `origin/main` = `8f8ba0c5a` · 앞선 묶음의 끝 `7d6c86e9f` 위에 이었다. 검사기 기준 수(시작 전) 901 PASS / 0 FAIL.

다섯 주제 모두 정답 코드를 rustc 1.92.0 으로 컴파일해 돌렸고, 글이 문자열로만 찍는 바깥 크레이트의 코드는 원본 꼴 그대로 지어 보았다(proptest 1.12.0 · argon2 0.5.3 과 0.6.0 · aes-gcm 0.10.3 과 0.11.1). 정답 코드의 본문과 주석은 고치지 않았다 — 돌린 결과가 주석과 다른 곳은 정리 글과 정답 풀이에 적었다.

출처의 줄임 — `proptest:<경로>` 는 <https://github.com/proptest-rs/proptest/blob/main/> 아래 · `pwh:<경로>` 는 <https://github.com/RustCrypto/password-hashes/blob/master/> 아래 · `aeads:<경로>` 는 <https://github.com/RustCrypto/AEADs/blob/master/> 아래 · `owasp:<이름>` 은 <https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/> 아래의 파일이다.

### rust-testing-security/06-proptest

본 것: `2-summary.md` 408줄 · `1-question.md` 258줄 · `3-answer.md` 651줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:158 ~ 159 · 193 · 293 ~ 294 | 사실 | 「`% 4` 로 만들면 반복 구간이 자주 생긴다」 → 그것은 원본 주석의 의도이고, 이 LCG 에서는 `% 4` 의 값이 `2, 1, 0, 3` 차례로만 돌아 이웃한 값이 같은 적이 없다 · `count += 1` 줄도 실행되지 않는다 | 돌림 — 프로퍼티 6 의 데이터 100 개를 모두 찍어 이웃한 값이 같은 곳 0 · 시작 값은 0 이나 2. 논리 — 곱셈 상수는 4 로 나눈 나머지가 1, 덧셈 상수는 3 이라 아래 두 비트는 한 걸음에 3 씩 는다 | 고침 |
| `3-answer.md`:77 ~ 79 · 642 | 질문정답 | 정답 5 와 풀이 요점이 「자주 생긴다」로만 적음 → 의도와 실제를 나눠 적음(정리 글과 맞춤) | 위와 같다 | 고침 |
| `2-summary.md`:279 ~ 281 · 348 | 사실 | 「최소」인지 "확인 필요" → `minimal failing input` 은 proptest 의 말이지만 가장 작은 반례라는 뜻은 아니다 | 돌림(proptest 1.12.0) — `dedup` 을 심은 정렬의 길이 보존이 `minimal failing input: v = [81, 81]` 로, 저장 파일에는 `shrinks to v = [-10, -10]` 도 남음(`[0, 0]` 이 아니다) · `proptest:proptest/README.md` "the input is automatically reduced to a _minimal_ test case" | 고침 |
| `2-summary.md`:313 ~ 314 | 사실 | (덧붙임) 넘침 검사를 끈 빌드에서도 `next_i32(i32::MIN, i32::MAX)` 는 멈춘다 — `range` 가 0 이 되어 `% range` 가 패닉 | 돌림 — 디버그 "attempt to subtract with overflow" · `rustc -O` "attempt to calculate the remainder with a divisor of zero" | 고침 |
| `2-summary.md`:325 · 350 | 사실 | 쓰지 않는 `use` 의 "(원본에 근거 없음 — 추론)" → 돌린 결과와 린트 이름 | 돌림 — "warning: unused import: `std::fmt`" · "`#[warn(unused_imports)]` (part of `#[warn(unused)]`) on by default" | 고침 |
| `2-summary.md`:345 | 사실 | 릴리스 빌드의 넘침 "(확인 필요)" → Reference 의 말 | <https://github.com/rust-lang/reference/blob/master/src/behavior-not-considered-unsafe.md> "When the programmer has enabled `debug_assert!` assertions … implementations must insert dynamic checks that `panic` on overflow. Other kinds of builds may result in `panics` or silently wrapped values on overflow, at the implementation's discretion." | 고침 |
| `2-summary.md`:347 | 사실 | LCG 상수의 "(확인 필요)" → 같은 두 상수가 PCG 의 C 구현에 있다 | <https://github.com/imneme/pcg-c/blob/master/include/pcg_variants.h> `#define PCG_DEFAULT_MULTIPLIER_64  6364136223846793005ULL` · `#define PCG_DEFAULT_INCREMENT_64   1442695040888963407ULL` | 고침 |
| `2-summary.md`:402 | 사실 | 낮은 비트의 "(확인 필요)" → 돌린 결과 | 돌림 — `% 2` 는 `0, 1` 번갈아 · `% 4` 는 `0, 3, 2, 1` 되풀이 · `(x >> 33) % 4` 는 되풀이 없음 | 고침 |
| `2-summary.md`:403 | 사실 | 256 의 "(확인 필요)" → 성공한 입력 256 개 · 바꾸는 법 | `proptest:book/src/proptest/tutorial/config.md` "The default number of successful test cases that must execute for a test as a whole to pass is currently 256." · `proptest:proptest/src/test_runner/config.rs` `cases: 256,` | 고침 |
| `2-summary.md`:404 | 사실 | `proptest-regressions` 의 "(확인 필요)" → 책의 말과 돌린 결과 | `proptest:book/src/proptest/failure-persistence.md` "it _persists_ that failing case in a file … rooted at `proptest-regressions`. Later runs of tests will replay those test cases before generating novel cases." · "It is recommended to check these files in to your source control" · 돌림(파일 생김) | 고침 |
| `2-summary.md`:405 | 사실 | 「`prop_assert!` 가 shrinking 과 더 잘 맞는다」 → 효과는 같고 다른 것은 출력이다 | `proptest:proptest/src/sugar.rs` "Both panicking via `assert!` and returning a test case failure have the same effect as far as proptest is concerned; however, the Rust runtime implicitly prints every panic to stderr by default … which can make test failures unnecessarily noisy." · 돌림(`assert_eq!` 로도 줄어든 반례가 나오고 줄이는 동안 패닉 메시지가 여러 번 찍힘) | 고침 |
| `2-summary.md`:406 | 사실 | 조합기의 "(확인 필요)" → 책의 세 절 | `proptest:book/src/proptest/tutorial/transforming-strategies.md` · `filtering.md` · `enums.md` 에 `prop_map` · `prop_filter` · `prop_oneof!` | 고침 |
| `2-summary.md`:407 | 사실 | `quickcheck` 크레이트의 "(확인 필요)" → 두 README 의 말(「원조」는 그대로 확인 필요) | <https://github.com/BurntSushi/quickcheck/blob/master/README.md> "It should be the same strategy used in Koen Claessen's QuickCheck for Haskell" · `proptest:proptest/README.md` "Proptest is a property testing framework (i.e., the QuickCheck family)" | 고침 |
| `2-summary.md`:408 | 사실 | 퍼징의 "(확인 필요)" → Rust Fuzz Book 의 정의와 두 도구 | <https://github.com/rust-fuzz/book/blob/master/src/introduction.md> "Fuzz testing is a software testing technique used to find security and stability issues by providing pseudo-random data as input to the software." · "**afl.rs** and **cargo-fuzz**" · <https://github.com/rust-fuzz/cargo-fuzz/blob/main/README.md> "A `cargo` subcommand for fuzzing with `libFuzzer`!" | 고침 |
| `3-answer.md`:10 · 37 · 43 · 54 · 98 | 사실 | 「예상 (실행하지 않음 …)」 셋과 「거의 확실하다 (추론)」 → 돌린 결과(프로퍼티 4 는 `FAILED (iteration 0)` · `길이 변경: 25 -> 24`, 5 는 `FAILED (iteration 1)`) | 돌림 | 고침 |
| `2-summary.md`:401 | 사실 | 곱셈 상수가 Knuth 의 MMIX 상수라는 말 — 책(TAOCP 2권)을 열지 못했다 | — | 확인하지 못함 |
| `2-summary.md`:407 | 사실 | Haskell 의 QuickCheck 가 「원조」라는 말 — 1차 자료(논문)를 열지 못했다 | — | 확인하지 못함 |
| `2-summary.md` 「어디서 틀리나」 | 구조 | 「이 LCG 로는 RLE 의 반복 경로가 검사되지 않는다」를 따로 한 절로 세우는 안 — 지금은 3번 절 안에 넣었다(제목을 더하지 않으려고) | 위 첫 줄 | 제안 |

돌려서 맞은 것: 정답 코드 전체(일곱 줄 `OK (100 iterations)`) · 퀴즈 2 · 3 의 출력 · 「문법」 절의 `buggy_sort` 예(`FAILED (iteration 1)` · `길이 변경: [2, 1, 0, 3, 2] -> [0, 1, 2, 3]`) · `next_string(0)` 의 패닉 · 원본의 `proptest!` 꼴(`"[a-z]{0,100}"` · `prop::collection::vec(-100..100i32, 0..50)`)이 1.12.0 에서 그대로 지어진다. `proptest = "1.0"` 은 지금도 1.12.0 으로 풀린다.

문장 다듬기: 0줄.

갈래별 수: 사실 14 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### rust-testing-security/10-password-hashing

본 것: `2-summary.md` 319줄 · `1-question.md` 196줄 · `3-answer.md` 538줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:27 ~ 47 · `2-summary.md`:91 · 255 ~ 258 | 사실 | 퀴즈 2 의 셋째 줄 「틀린 비밀번호: false」 → 실제로는 `true` — 원본의 라운드 식은 256 라운드부터 비밀번호와 솔트에 상관없이 같은 해시를 낸다(1000 라운드면 `f7` 이 32번) | 돌림 — 정답 코드 그대로 「틀린 비밀번호:   true」 · 입력 18가지로 라운드 수를 바꿔 보면 128 까지는 서로 다르고 160 · 256 · 1000 · 100000 에서는 한 값 · 반복 10 이면 `"wrong"` 은 `false`. 논리 — 맨 아래 비트는 「자기 XOR 다음 칸 XOR 라운드 비트」로 움직이고 32칸 고리에서 이 식을 32번 되풀이하면 처음 값이 지워진다. 아래 k 비트가 모든 칸에서 같아지면 그 위의 비트도 같은 식을 따르므로 32 × 8 = 256 라운드 안에 모든 비트가 지워진다 | 고침 |
| `3-answer.md` 퀴즈 2 의 제목 | 구조 | 제목 「`false` · `true` · `false` · `true`」 를 「`false` · `true` · `true` · `true`」 로 바꾸는 안 — 제목 줄이라 그대로 두고, 바로 아래에 실제 결과가 제목과 다르다고 적었다 | 위와 같다 | 제안 |
| `1-question.md`:192 ~ 193 | 질문정답 | 실습의 확인 방법 「검증 결과가 올바른 비밀번호에만 `true` 인지」 → 올바른 비밀번호가 `true` 인지 보고, `"wrong"` 도 `true` 로 찍힌다는 것을 알림(번호 붙은 질문은 고치지 않았다) | 위와 같다 | 고침 |
| `3-answer.md`:101 ~ 102 | 질문정답 | 정답 8 「보통 `false` 가 나온다」 → 제대로 된 해시라면 `false`, 이 예제의 1000 라운드에서는 `true` | 돌림 — 솔트 자리에 hex 가 아닌 글자 32개 · 해시 자리에 `f7…` 를 넣은 문자열이 `true` | 고침 |
| `3-answer.md`:535 | 질문정답 | 풀이 요점에 돌린 결과 한 줄을 더함 | 위와 같다 | 고침 |
| `2-summary.md`:178 ~ 179 · 271 | 낡음 | `argon2 = "0.5"` 의 호출 꼴에 「0.5 에서도 `OsRng` 는 `std` 기능이 있어야 한다 · 0.6.0 에서 꼴이 바뀌었다」를 더함 · 표의 "다른 버전은 확인 필요" → 0.6.0 에서 바뀜 | 돌림 — 0.5.3 에 기능 없이 지으면 E0432(`OsRng` 는 `getrandom` 기능 뒤) · `features = ["std"]` 면 통과 · 0.6.0 에 원본 꼴은 E0432(`SaltString`) · E0061(`hash_password` 는 인자 하나). `pwh:argon2/CHANGELOG.md` "## 0.6.0 (2026-08-27)" · "Bump `password-hash` to v0.6" · "Removed - `std` feature" · `pwh:argon2/src/lib.rs` 의 예 `use argon2::{password_hash::{PasswordHasher, PasswordVerifier, phc::PasswordHash}, Argon2};` · `argon2.hash_password(password)?.to_string()` | 고침 |
| `2-summary.md`:204 | 낡음 | (덧붙임) 2026-12 의 최신 판은 `argon2` 0.6.0 · `bcrypt` 0.19.3 | crates.io API 의 `max_stable_version`(2026-12-24) | 고침 |
| `2-summary.md`:228 ~ 229 · 269 · `3-answer.md`:40 ~ 41 · 108 | 사실 | 시계 해상도의 "(확인 필요)" 넷 → 표준 문서의 말 · 뒤 8바이트는 늘 0 | `std:std/src/time.rs` "The precision of `SystemTime` can depend on the underlying OS-specific time format. For example, on Windows the time is represented in 100 nanosecond intervals whereas Linux can represent nanosecond intervals." · 돌림(솔트 hex 의 뒤 16글자가 `0` · 연달아 부른 쌍 백만 개가 모두 다름) | 고침 |
| `2-summary.md`:242 ~ 243 | 사실 | (덧붙임) 패닉 메시지 둘 | 돌림 — "byte index 6 is out of bounds of `abcd`" · "byte index 2 is not a char boundary" | 고침 |
| `2-summary.md`:270 · `3-answer.md`:92 | 사실 | 상수 시간의 "(확인 필요)" → `subtle` 의 말 | <https://github.com/dalek-cryptography/subtle/blob/main/README.md> "This crate represents a “best-effort” attempt" · "should execute in constant time provided that a) the bitwise operations are constant-time and b) the bitwise operations are not recognized as a conditional assignment and optimized back into a branch." | 고침 |
| `2-summary.md`:317 | 사실 | Argon2 변형의 "(확인 필요)" → RFC 9106 | <https://www.rfc-editor.org/rfc/rfc9106.txt> "Argon2 has one primary variant, Argon2id, and two supplementary variants, Argon2d and Argon2i." · "Argon2id works as Argon2i for the first half of the first pass over the memory and as Argon2d for the rest" · `pwh:argon2/README.md`(0.5.3) "chosen as the winner of the Password Hashing Competition in July 2015" | 고침 |
| `2-summary.md`:318 | 사실 | 기본값의 "(확인 필요)" → 두 판 모두 Argon2id · 19 MiB · 2 · 1 | 돌림 — 0.5.3 과 0.6.0 모두 `$argon2id$v=19$m=19456,t=2,p=1$…` · `owasp:Password_Storage_Cheat_Sheet.md` "Use Argon2id with a minimum configuration of 19 MiB of memory, an iteration count of 2, and 1 degree of parallelism." | 고침 |
| `2-summary.md`:319 | 사실 | bcrypt 72바이트의 "(확인 필요)" → 크레이트의 말 | <https://github.com/Keats/rust-bcrypt/blob/master/README.md> "Most if not all bcrypt implementation truncates the password after 72 bytes." · "0.16.0: add `non_truncating_*` functions" | 고침 |
| `2-summary.md`:320 | 사실 | 페퍼의 "(확인 필요)" → OWASP 의 말 | `owasp:Password_Storage_Cheat_Sheet.md` "A pepper is **shared between stored passwords**" · "should not be stored along with the generated hash" · `pwh:argon2/src/lib.rs` `Argon2::new_with_secret(` | 고침 |
| `2-summary.md`:321 | 사실 | 다시 해싱의 "(확인 필요)" → OWASP 의 말 | 같은 글 "The most common approach to upgrading the work factor is to wait until the user next authenticates, then re-hash their password with the new work factor. … hashes may never be upgraded if the user doesn't log back into the application." | 고침 |
| `3-answer.md`:10 · 49 · 122 | 사실 | 「예상 (실행하지 않음 …)」 둘 → 돌린 결과 · 정답 10 에 판의 말을 더함 | 돌림 — `길이: 103 문자` · 반복 10 인 해셔로 1000 짜리 저장값을 검증하면 `true` | 고침 |
| `2-summary.md`:211 · `3-answer.md`:72 | 사실 | 「GPU 로 초당 수십억 개」 — 수치의 1차 자료를 찾지 못했다 | — | 확인하지 못함 |
| `2-summary.md`:316 | 사실 | 「`subtle` 로 맡기는 일이 많다」 — 쓰임새의 말이라 대조하지 못했다(크레이트가 하는 일은 README 로 확인해 덧붙였다) | — | 확인하지 못함 |

돌려서 맞은 것: 퀴즈 1(103) · 퀴즈 3(`true`) · 「문법」 절의 값(44 · 88 · 44 · `0a` · 10 · `["", "1000", "ab", "cd"]` · `false`) · 조각이 다섯인 저장값과 숫자가 아닌 반복 횟수는 `false` · 대문자로 바꾼 저장값은 `false` · argon2 0.5.3 의 검증(`Ok(())` / `Err(Password)`).

문장 다듬기: 0줄.

갈래별 수: 사실 12 · 질문정답 3 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### rust-testing-security/11-encryption

본 것: `2-summary.md` 357줄 · `1-question.md` 211줄 · `3-answer.md` 570줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:69 ~ 70 · `3-answer.md`:57 | 사실 | 「키나 nonce 가 하나라도 다르면 … 키스트림 전체가 달라진다」 → 대개 그렇고, 섞는 식이 `×31 + b` 뿐이라 다른 nonce 가 같은 키스트림을 만들기도 한다 | 돌림 — 끝 두 바이트가 `[1, 0]` 과 `[0, 31]` 인 두 nonce 의 암호문 23바이트가 같음 · 키 `[1, 0]` 과 `[0, 37]` 의 결과도 같음 | 고침 |
| `2-summary.md`:204 ~ 205 · `3-answer.md`:118 | 낡음 | `aes-gcm = "0.10"` 의 코드에 「원본의 `use` 줄만으로는 `generate_nonce` 를 찾지 못한다 · 0.11 에서 꼴이 바뀌었다」를 더함 | 돌림 — 0.10.3 에 원본 꼴은 E0599("trait `AeadCore` which provides `generate_nonce` is implemented but not in scope") · 가져오면 평문 23 → 암호문 39 · 0.11.1 은 E0432(`aes_gcm::aead::OsRng`) · E0599(`generate_nonce`) · `generate_key` 는 deprecated 경고. `aeads:aes-gcm/CHANGELOG.md` "## 0.11.0 (2026-06-28)" · "Bump `aead` to v0.6" · 0.11.1 의 `src/lib.rs` 예 `let key = Key::<Aes256Gcm>::generate();` · `let nonce = Nonce::generate(); // MUST be unique per message` | 고침 |
| `2-summary.md`:262 | 사실 | (덧붙임) nonce 12바이트 가운데 뒤 4바이트는 늘 0 | 돌림 — 암호문의 앞 12바이트가 `…, F3, 18, 00, 00, 00, 00` | 고침 |
| `2-summary.md`:305 | 사실 | 시계 해상도의 "(확인 필요)" → 표준 문서의 말 | `std:std/src/time.rs` 의 `SystemTime` 정밀도 문장(위 주제와 같다) | 고침 |
| `2-summary.md`:306 | 사실 | `sleep` 의 "(확인 필요)" → 표준 문서의 말 | `std:std/src/thread/mod.rs` "The thread may sleep longer than the duration specified due to scheduling specifics or platform-dependent functionality. It will never sleep less." · `std:std/src/time.rs` "this time measurement **is not monotonic**" | 고침 |
| `2-summary.md`:356 | 사실 | 인증 태그의 "(확인 필요)" → RFC 5116 과 돌린 결과 | <https://www.rfc-editor.org/rfc/rfc5116.txt> 5.1절 "An authentication tag with a length of 16 octets (128 bits) is used." · "An AEAD_AES_128_GCM ciphertext is exactly 16 octets longer than its corresponding plaintext." · 돌림(23 → 39 · 한 비트 바꾼 암호문과 다른 키는 `Err(Error)`) | 고침 |
| `2-summary.md`:357 | 사실 | nonce 가 겹칠 때의 "(확인 필요)" → RFC 5116 5.1.1절 | "The inadvertent reuse of the same nonce by two invocations of the GCM encryption operation, with the same key, but with distinct plaintext values, undermines the confidentiality of the plaintexts protected in those two invocations, and undermines all of the authenticity and integrity protection provided by that key." | 고침 |
| `2-summary.md`:358 | 사실 | 카운터 nonce 의 "(확인 필요)" → RFC 5116 3.2절 | "The following method to construct nonces is RECOMMENDED. The nonce is formatted … with the initial octets consisting of a Fixed field, and the final octets consisting of a Counter field." | 고침 |
| `2-summary.md`:359 | 사실 | `chacha20poly1305` 의 "(확인 필요)" → README 의 말 | `aeads:chacha20poly1305/README.md` "ChaCha20Poly1305 is notable for being simple and fast when implemented in pure software." | 고침 |
| `2-summary.md`:360 | 사실 | `zeroize` 의 "(확인 필요)" → README 의 말 | <https://github.com/RustCrypto/utils/blob/master/zeroize/README.md> "Securely zero memory (a.k.a. zeroize) while avoiding compiler optimizations." | 고침 |
| `3-answer.md`:10 · 26 ~ 29 · 46 · 56 | 사실 | 「예상 (실행하지 않음 …)」 셋 → 돌린 결과 · 「찍힐 것으로 본다」 → 찍힌다 | 돌림 — `암호문 길이: 35 (nonce 12 + 데이터 23)` · 틀린 키의 줄은 대체 문자가 섞인 글자 · `동일: false` · `enc1` 의 앞 8바이트는 nonce | 고침 |
| `2-summary.md`:361 | 사실 | 「키는 코드 바깥에서 주입하는 것이 일반적이다」 — 쓰임새의 말이라 대조하지 못했다 | — | 확인하지 못함 |

돌려서 맞은 것: 정답 코드 전체 · 키 글자 수(「어디서 틀리나 7」의 31바이트) · 「문법」 절의 XOR 왕복 · `to_bytes` 의 헤더(nonce 255 는 255, 256 은 0, 300 은 44 로 적혀 경계가 어긋남) · `from_bytes` 의 두 오류 · 짧은 데이터의 `Err("데이터가 너무 짧습니다")`.

문장 다듬기: 0줄.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### rust-testing-security/14-input-sanitization

본 것: `2-summary.md` 383줄 · `1-question.md` 203줄 · `3-answer.md` 646줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:108 | 사실 | (덧붙임) `u16` 파싱은 앞의 `+` 를 받는다 — `validate_port("+80")` 은 `Ok(80)` | 돌림 · `std:core/src/num/mod.rs` 의 `from_str` 문서(부호 없는 정수는 "an optional `+` sign followed by only digits") | 고침 |
| `2-summary.md`:284 · 326 | 사실 | 백슬래시 이스케이프의 "(확인 필요)" 둘 → PostgreSQL 은 `E'…'` 문자열에서만 백슬래시를 읽는다 | <https://www.postgresql.org/docs/current/sql-syntax-lexical.html>(19) "To include a single-quote character within a string constant, write two adjacent single quotes, e.g., 'Dianne''s horse'." · "Within an escape string, a backslash character (\) begins a C-like backslash escape sequence" | 고침 |
| `2-summary.md`:325 | 사실 | `$1` 의 "(확인 필요)" → PostgreSQL 과 SQLite 의 문서 | 같은 글 "A dollar sign ($) followed by digits is used to represent a positional parameter in the body of a function definition or a prepared statement." · <https://www.sqlite.org/lang_expr.html> "?NNN A question mark followed by a number NNN holds a spot for the NNN-th parameter." | 고침 |
| `2-summary.md`:327 | 사실 | 254 의 "(확인 필요)" → RFC 5321 과 RFC 3696 의 정오표 | <https://www.rfc-editor.org/rfc/rfc5321.txt> 4.5.3.1.3절 "The maximum total length of a reverse-path or forward-path is 256 octets (including the punctuation and element separators)." · <https://www.rfc-editor.org/errata/eid1690> "the upper limit on address lengths should normally be considered to be 254" | 고침 |
| `2-summary.md`:378 | 사실 | `Path::starts_with` 의 "(확인 필요)" → 표준 문서와 돌린 결과 | `std:std/src/path.rs` "Only considers whole path components to match." · 돌림(`false` / 문자열 비교는 `true`) | 고침 |
| `2-summary.md`:379 | 사실 | `canonicalize` 의 "(확인 필요)" → 표준 문서와 돌린 결과 | `std:std/src/path.rs` "Returns the canonical, absolute form of the path with all intermediate components normalized and symbolic links resolved." · 오류 조건 "`path` does not exist." · 돌림(`NotFound`) | 고침 |
| `2-summary.md`:380 | 사실 | Windows 접두사의 "(확인 필요)" → 표준 문서의 말 | `std:std/src/path.rs` 의 `PathBuf::push` "if `path` has a prefix but no root, it replaces `self`." · 돌림(Linux 에서 `"C:foo"` 는 base 아래에 붙음) | 고침 |
| `2-summary.md`:381 | 사실 | 널 바이트의 "(확인 필요)" → 돌린 결과 | 돌림 — `File::open("a\0b")` 는 `InvalidInput` "file name contained an unexpected NUL byte" | 고침 |
| `2-summary.md`:382 | 사실 | HTML 맥락의 "(확인 필요)" → OWASP 의 말 | `owasp:Cross_Site_Scripting_Prevention_Cheat_Sheet.md` 의 다섯 절(HTML · HTML Attribute · JavaScript · CSS · URL Contexts) · "**Always surround attribute values with double (`"`) or single (`'`) quotation marks.**" | 고침 |
| `2-summary.md`:383 | 사실 | 컴파일 시점 검사의 "(확인 필요)" → `sqlx` 의 말 | <https://github.com/launchbadge/sqlx/blob/main/README.md> "featuring compile-time checked queries without a DSL" · "`macros`: Add support for the `query*!` macros, which allows compile-time checked queries." | 고침 |
| `2-summary.md`:384 | 사실 | newtype 의 "(확인 필요)" → 돌린 결과 · 같은 모듈 안에서는 만들 수 있다는 한정을 더함 | 돌림 — 다른 모듈에서 `m::Username("x".to_string())` 은 E0603 · `&str` 을 넘기면 E0308 | 고침 |
| `3-answer.md`:10 · 30 · 45 | 사실 | 「예상 (실행하지 않음 …)」 셋 → 돌린 결과 | 돌림 — 이메일 여섯 줄 · 두 쿼리 문자열 · `가나다라마 (15 bytes)` | 고침 |

돌려서 맞은 것: 정답 코드 전체 · 「동작 방식」의 모든 예(`validate_username("  alice_bob ")` · 포트 넷 · 경로 여섯 · `limit_input` 의 15 와 14) · 퀴즈 6(절대 경로 검사를 지우면 `"/etc/shadow"` 는 「기본 경로를 벗어났습니다」, `"/var/www/uploads_evil/x"` 는 통과) · 퀴즈 7(`"가나"` · `"123abc"` 통과) · 한글 11자는 「최대 30자」에 걸림 · `"a b@x.y"` 통과 · 「문법」 절의 코드.

문장 다듬기: 0줄.

갈래별 수: 사실 12 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### rust-testing-security/15-unsafe-audit

본 것: `2-summary.md` 361줄 · `1-question.md` 248줄 · `3-answer.md` 599줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:52 | 이해 | 「**언언 쓰나**」 → 「**언제 쓰나**」(깨진 낱말 — 다른 절의 꼴과 같게) | 논리 | 고침 |
| `2-summary.md`:292 · `3-answer.md`:94 | 사실 | (덧붙임) 대안 표의 `OnceCell` — 표준 라이브러리의 `std::cell::OnceCell` 은 `static` 에 둘 수 없다. 전역 상태에는 `OnceLock` · `LazyLock` | 돌림 — `static G: OnceCell<i32>` 는 E0277("`OnceCell<i32>` cannot be shared between threads safely") · `OnceLock` · `LazyLock` 은 통과 · 릴리스 노트 1.70.0 의 `std::cell::OnceCell` · `std::sync::OnceLock` | 고침 |
| `2-summary.md`:200 | 사실 | (덧붙임) `cargo deny check` 의 네 검사 | <https://github.com/EmbarkStudios/cargo-deny/blob/main/README.md> 의 Licenses · Bans · Advisories · Sources 절("The sources check ensures crates only come from sources you trust.") | 고침 |
| `2-summary.md`:253 | 사실 | 「`# Safety` 와 `// SAFETY:` 의 나눔」의 "(원본에 근거 없음 — 추론)" → Clippy 의 두 린트 | <https://github.com/rust-lang/rust-clippy/blob/master/clippy_lints/src/undocumented_unsafe_blocks.rs> "Checks for `unsafe` blocks and impls without a `// SAFETY: ` comment explaining why the unsafe operations performed inside the block are safe." · `clippy_lints/src/doc/mod.rs` 의 `MISSING_SAFETY_DOC` "`pub unsafe fn` without `# Safety` docs" | 고침 |
| `2-summary.md`:265 ~ 266 | 사실 | 「UB 인가 논리 오류인가」의 "(원본에 근거 없음 — 추론)" → 돌린 결과 | 돌림 — 하나만 넣은 버퍼에 `get_unchecked(5)`: 디버그는 「인덱스 범위 초과: 5 >= 1」 패닉, `rustc -O` 는 패닉 없이 0 | 고침 |
| `2-summary.md`:270 · `3-answer.md`:101 | 사실 | 빌림 규칙에 기댄 풀이의 "(원본에 근거 없음 — 추론)" 둘 → 근거를 적음 | <https://github.com/rust-lang/book/blob/main/src/ch04-02-references-and-borrowing.md> "At any given time, you can have _either_ one mutable reference _or_ any number of immutable references." · "References must always be valid." | 고침 |
| `2-summary.md`:357 | 낡음 | 2024 에디션의 "(확인 필요)" → 에디션 안내서와 돌린 결과 · 「문법」 절의 예도 2024 에서는 경고가 난다는 말을 더함 | <https://github.com/rust-lang/edition-guide/blob/master/src/rust-2024/unsafe-op-in-unsafe-fn.md> "The `unsafe_op_in_unsafe_fn` lint now warns by default." · 돌림 — 정답 코드는 `--edition 2024` 에서 E0133 경고 셋, 2015 · 2018 · 2021 에서는 0 · 「문법」 절의 코드는 2024 에서 하나 | 고침 |
| `2-summary.md`:358 | 사실 | Miri 의 "(확인 필요)" → README 의 말 | <https://github.com/rust-lang/miri/blob/master/README.md> "Miri tests one of many possible executions of your program, but it will miss bugs that only occur in a different possible execution." · "Miri fundamentally cannot ensure that your code is *sound*." | 고침 |
| `2-summary.md`:359 | 사실 | RustSec 의 "(확인 필요)" → README 의 말 | <https://github.com/rustsec/rustsec/blob/main/cargo-audit/README.md> "Audit your dependencies for crates with security vulnerabilities reported to the RustSec Advisory Database." | 고침 |
| `2-summary.md`:360 | 사실 | `LazyLock` 의 "(확인 필요)" → 1.80(2024-07-25) | 릴리스 노트 1.80.0 의 안정화 목록 `LazyCell` · `LazyLock` | 고침 |
| `2-summary.md`:361 | 사실 | `dead_code` 의 "(확인 필요)" → 경고 셋 | 돌림 — "function `bytes_to_str_unchecked` is never used" · "function `copy_nonoverlapping` is never used" · "struct `SafeWrapper` is never constructed" | 고침 |
| `2-summary.md`:362 | 사실 | 「길이가 맞지 않으면 패닉」 → `count` 가 어느 한쪽 길이를 넘으면 슬라이스를 자르는 자리에서 패닉(두 조각의 길이는 늘 `count` 로 같다) | 돌림 — "range end index 5 out of range for slice of length 4" | 고침 |
| `2-summary.md`:363 | 사실 | `_unchecked` 짝의 "(확인 필요)" → 이 예제가 쓰는 두 짝으로 한정 | 정답 코드의 `get` / `get_unchecked` · `from_utf8` / `from_utf8_unchecked` | 고침 |
| `3-answer.md`:10 · 26 · 45 | 사실 | 「예상 (실행하지 않음 …)」 둘과 `unwrap` 의 "(추론)" → 돌린 결과 | 돌림 — `Some(5)` · `None` · `[0, …, 9]` · 세 줄(`[미검증]`) · "called `Result::unwrap()` on an `Err` value: \"버퍼가 가득 찼습니다\"" | 고침 |
| `2-summary.md` 「어디서 틀리나 9」의 표 · `3-answer.md` 퀴즈 9 의 제목 | 구조 | 표와 제목의 「`OnceCell`, `LazyLock`」 을 「`OnceLock`, `LazyLock`」 으로 바꾸는 안 — 원본 표를 옮긴 것이고 제목 줄이라 그대로 두고 표 아래에 풀이를 달았다 | 위 둘째 줄 | 제안 |

돌려서 맞은 것: 정답 코드 전체 · 가득 찬 버퍼의 `Err("버퍼가 가득 찼습니다")` · `raw_utils` 의 두 함수(`[1, 2, 3, 0]` · `ok`) · 잘못된 UTF-8 의 `Err(Utf8Error { valid_up_to: 0, … })` · 「문법」 절의 코드(`Some(9)`). Miri 의 설치 · 실행 명령과 감지 목록은 README 와 맞다(`rustup +nightly component add miri` · "Out-of-bounds memory accesses and use-after-free" · "Invalid use of uninitialized data" · "Not sufficiently aligned memory accesses and references" · "Data races"). Miri 자체는 돌리지 않았다(nightly 를 깔지 않았다).

문장 다듬기: 0줄.

갈래별 수: 사실 11 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 06 의 끝

- 검사: `check_notes.py --all` 901 PASS / 0 FAIL(시작 전과 같다) · `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL) · `gen_area_readme.py --check` 통과 · 검사기의 테스트 387개와 동기화 스크립트의 테스트 35개 통과.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `origin/main` 과의 diff 에 제목 줄의 변화 0 · 번호 붙은 줄(질문과 요구 조건)이 고치기 전과 글자까지 같음 · 정답 수(10 · 10 · 10 · 9 · 10) 같음 · 파일 목록 같음 · `metadata.md` 는 고치지 않음. `1-question.md` 는 `10-password-hashing` 의 실습 「확인 방법」 한 곳만 고쳤다(번호 붙은 질문은 그대로).
- 다른 글에 알릴 것: `argon2` · `aes-gcm` · `password-hash` 의 2026 년 큰 판 올림(0.6 · 0.11 · 0.6)으로 `SaltString::generate(&mut OsRng)` · `Aes256Gcm::generate_nonce(&mut OsRng)` 꼴이 지어지지 않는다 — 같은 꼴을 적은 다른 갈래의 글(`rust-practical` 의 인증 · 보안 주제, `languages/rust` 의 암호 예)이 있으면 같이 볼 만하다.
- 이 갈래에서 되풀이되는 꼴(묶음 01 ~ 05 에 더해): ⑰ 원본이 손으로 만든 난수 · 해시가 실제로는 뜻한 대로 움직이지 않는다(2^64 LCG 의 아래 비트는 주기가 짧아 `% 4` 가 되풀이 · 손으로 만든 라운드 식은 256 라운드부터 입력과 무관한 값) — 「예상」 줄을 추론으로 두지 말고 돌려서, 주석이 말하는 의도와 실제 출력을 따로 적는다. ⑱ 정답의 제목이 틀린 예상 값을 담은 경우 — 제목은 두고 바로 아래에 실제 결과를 적은 뒤 제안으로 남긴다. ⑲ 원본이 문자열로 찍는 `use` 줄이 그 판에서도 모자라다(트레이트를 가져오지 않았거나 기능을 켜지 않았다) — 원본 꼴 그대로 한 번, 고친 꼴로 한 번 짓는다. ⑳ 원본의 대안 표가 이름만 적어(`OnceCell`) 표준 라이브러리의 같은 이름과 뜻이 갈린다 — 표의 이름을 그 자리에 실제로 써 본다.

### 묶음 06 의 교차 대조

사실 · 질문정답 · 낡음으로 고친 것을 모두 출처를 새로 받고 rustc 1.92.0 · proptest 1.12.0 · argon2 0.5.3 과 0.6.0 · aes-gcm 0.10.3 과 0.11.1 로 다시 돌려 대조했다. 퀴즈 2 의 해시는 라운드 수마다 무작위 입력 5000 가지로 다시 돌렸다(128 라운드까지 모두 다르고, 160 라운드부터 모두 같다). 아래 여섯을 바로잡았고, 나머지는 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `14-input-sanitization/2-summary.md`:284 · 326 | 사실 | "PostgreSQL 은 `E'…'` 문자열에서만 백슬래시를 읽는다" → 보통의 `'…'` 와 C 식 이스케이프로 한정하고, 빠진 한정어 "설정마다" 를 되살림 | PostgreSQL 19 문서 4.1.2.3절 — `U&'…'` 도 "writing a backslash followed by the four-digit hexadecimal code point number" · 18 문서 4.1.2.2절 "If the configuration parameter standard_conforming_strings is off, then PostgreSQL recognizes backslash escapes in both regular and escape string constants." · 19 릴리스 노트 "Force standard_conforming_strings to always be on" | 고침 |
| `10-password-hashing/3-answer.md`:39 ~ 40 | 질문정답 | "해시 부분도 달라" 바로 다음 줄이 "해시 부분은 같다" 로 어긋남 → 제대로 된 해시와 이 예제를 나눠 적음 | 돌림 — 두 문자열의 해시 부분이 모두 `f7` 32번 | 고침 |
| `10-password-hashing/1-question.md`:192 ~ 193 | 질문정답 | 실습의 확인 방법이 퀴즈 2 의 답(`"wrong"` 도 `true`)을 드러냄 → 3-answer 퀴즈 2 의 실행 결과와 견주라고만 적음 | 논리(번호 붙은 질문은 그대로) | 고침 |
| `11-encryption/2-summary.md`:205 · `3-answer.md`:113 | 낡음 | 0.11 의 `generate()` 꼴에 `aead::Generate` 를 가져와야 한다는 말을 더함 | 돌림(0.11.1) — 가져오지 않으면 E0599, 가져오면 암호문 39바이트 | 고침 |
| `11-encryption/3-answer.md`:34 | 사실 | "키가 다르면 시작 상태가 달라져" → "대개" 를 붙임(정리 글의 고친 문장과 맞춤) | 돌림 — 끝 두 바이트가 `[1, 0]` 과 `[0, 37]` 인 키의 결과가 같음 | 고침 |
| `15-unsafe-audit/2-summary.md`:253 | 사실 | `undocumented_unsafe_blocks` 가 늘 알리는 듯한 문장 → `restriction` 묶음이라 켜야 한다는 말을 더함 | `clippy_lints/src/undocumented_unsafe_blocks.rs` `pub UNDOCUMENTED_UNSAFE_BLOCKS, restriction,` | 고침 |
