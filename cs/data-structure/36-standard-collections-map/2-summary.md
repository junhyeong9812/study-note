# data-structure/36-standard-collections-map — 표준 컬렉션 지도: 이름 뒤의 구조와 비용 계약, 순회 중 수정이 갈리는 다섯 갈래 — 정리 (힌트)

## 해결하는 문제

이 영역의 앞 주제들은 구조를 하나씩 다뤘다(동적 배열 · 연결 리스트 · 덱 · 해시 맵 · 이진 탐색 트리 · 힙). [02-adt-and-cost-contracts](../02-adt-and-cost-contracts/2-summary.md)는 "같은 인터페이스, 다른 비용"을 Java의 `List` 하나로 보였다. 이 주제는 그 사이의 빈 곳을 메운다. 날마다 쓰는 표준 라이브러리의 이름이 그 구조들 가운데 **어느 것**인지를 여섯 언어의 표로 모으고, 구조마다 다른 **반복자 무효화**를 한자리에서 견준다. 뒤의 [43-ds-symptom-index](../43-ds-symptom-index/2-summary.md)는 증상에서 원인으로 거꾸로 찾는 색인이다. 이 주제는 그 색인을 쓰기 전에 머리에 있어야 하는 지도다.

이름만 보고 구조를 짐작하면 두 군데에서 틀린다.

```text
  같은 낱말 "deque"                          가운데 칸 d[n/2] 를 읽으면
  ─────────────────────────────────────────────────────────────
  C++     std::deque          임의 접근 반복자를 준다          → 상수 시간
  Rust    VecDeque            자라는 링 버퍼, get(i) O(1)      → 상수 시간
  Python  collections.deque   "가운데에서는 O(n)으로 느려진다"   → n 에 비례 (아래 실험)
  Java    ArrayDeque          인덱스로 읽는 메서드가 없다        → 쓸 수 없다

  같은 실수 "돌면서 지운다"                     결과
  ─────────────────────────────────────────────────────────────
  Rust    Vec                 컴파일이 안 된다
  Java    ArrayList           예외가 난다
  Python  list                예외 없이 원소를 건너뛴다
  C++     std::vector         정의되지 않은 동작
```

- 앞의 표는 **비용 계약**이 이름을 따라가지 않는다는 것을, 뒤의 표는 **순회 중 수정의 결과**가 언어와 구조를 따라 갈린다는 것을 보인다.
  - *표준 컬렉션*: 언어의 표준 라이브러리(또는 언어 자체)가 주는 자료구조. Java의 `java.util`, C++의 컨테이너, Python의 내장 타입과 `collections`, Go의 슬라이스 · 맵과 `container/*`, Rust의 `std::collections`, JavaScript의 `Array` · `Map` · `Set`.
  - *반복자(iterator)*: 컬렉션의 원소를 차례로 하나씩 내주는 객체. `for (x : list)` 같은 문장은 속에서 반복자를 만들어 쓴다.
  - *반복자 무효화(iterator invalidation)*: 컬렉션을 고친 뒤, 그전에 만든 반복자(또는 원소를 가리키던 포인터 · 참조)를 더는 믿을 수 없게 되는 것. C++ 표준의 낱말이다. 다른 언어는 같은 일을 "순회 중 수정"이라 부르고 대응이 저마다 다르다.

쉬운 예: 나라마다 콘센트 모양이 다르다.
- "전기를 쓴다"는 같다. 그런데 전압과 꽂는 모양이 나라마다 다르다. 집에서 쓰던 기기를 그대로 꽂으면 안 꽂히거나(막아 준다), 꽂히긴 하는데 타 버린다(막아 주지 않는다).
- 여행 가방에 넣어야 하는 것은 기기의 설명서가 아니라 **나라별 전압 · 플러그 표 한 장**이다.

똑같은 구조다.\
"맵에 넣고 돈다"는 어느 언어에서나 같다. 그런데 그 맵이 해시 표인지 트리인지, 돌다가 고치면 막아 주는지는 언어마다 다르다. 한 언어의 습관을 다른 언어에 그대로 꽂으면 안 꽂히거나(컴파일 오류 · 예외) 꽂히고 탄다(조용한 건너뜀 · 정의되지 않은 동작).

실무 예:
- Java를 쓰던 사람이 Python에서 `for x in items: items.remove(x)`를 쓴다. 예외가 없으니 맞게 돈 줄 안다. 지워야 할 원소의 일부가 남는다.
- Python의 `heapq`에 익숙한 사람이 Rust의 `BinaryHeap`에서 가장 작은 값을 기다린다. 가장 큰 값이 먼저 나온다.
- Go 서비스의 테스트가 맵을 돈 차례대로 결과를 견준다. 로컬에서는 지나가다가 가끔 실패한다.

## 동작·원리

### 1. 지도를 읽는 세 칸 — 이름 · 구조 · 계약이 적힌 곳

```text
  ┌─ 이름 ──────────┐   ┌─ 구조 ──────────────┐   ┌─ 계약이 적힌 곳 ─────────────────┐
  │ ArrayList       │ → │ 동적 배열            │ → │ 클래스 문서(Javadoc)              │
  │ std::vector     │ → │ 동적 배열            │ → │ 표준의 복잡도 · 무효화 문장         │
  │ JS Array        │ → │ (명세가 정하지 않음)   │ → │ 없다 — 엔진이 정한다               │
  └────────────────┘   └────────────────────┘   └───────────────────────────────┘
        ① 무엇인가             ② 얼마나 드나              ③ 그 약속을 누가 했나
```

- ①에서 ②로 가는 화살표가 이 주제의 표다. 구조를 알면 비용은 그 구조의 leaf에서 따라 나온다(동적 배열이면 끝에 넣기가 분할상환 상수 — [01-dynamic-array](../01-dynamic-array/2-summary.md)).
- ③이 언어마다 다르다. 약속한 곳이 **표준 · 명세**인지 **구현의 문서**인지에 따라 믿을 수 있는 폭이 다르다.
  - C++ 표준은 `std::map`이 어느 트리인지 말하지 않고 복잡도와 무효화 규칙만 정한다(찾기는 "Logarithmic" — 작업 초안 [associative.reqmts]). 구조가 얼마간 드러나는 컨테이너도 있다 — `std::unordered_map`은 원소를 버킷에 나눠 담는다고 적는다(3절). `std::map`의 규칙을 지키려고 libstdc++가 고른 구조가 레드-블랙 트리다(GCC 13 `bits/stl_map.h`의 `_Rb_tree`).
  - Java와 Rust는 클래스 문서가 구조와 비용을 함께 적는다(`TreeMap` Javadoc "A Red-Black tree based `NavigableMap` implementation", Rust `BTreeMap` 문서 "An ordered map based on a B-Tree").
  - ECMAScript 명세는 `Map`에 대해 "must be implemented using either hash tables or other mechanisms that, on average, provide access times that are sublinear on the number of elements in the collection"이라고만 한다(24.1 Map Objects). 구조는 엔진의 몫이다.
- 비용 보장의 세 갈래(최악 · 분할상환 · 가정이 붙은 기대값)는 [02-adt-and-cost-contracts](../02-adt-and-cost-contracts/2-summary.md) 2절이 정의했다. 여기서는 다시 정의하지 않고 표의 칸에 어느 갈래인지만 적는다.

### 2. 차례가 있는 컬렉션 — 동적 배열 · 덱 · 연결 리스트

| 구조 | Java | C++ | Python | Go | Rust | JavaScript |
|---|---|---|---|---|---|---|
| 동적 배열 | `ArrayList` | `std::vector` | `list` | 슬라이스 + `append` | `Vec` | `Array`(구조는 명세 밖) |
| 덱 | `ArrayDeque` | `std::deque` | `collections.deque` | 없음 | `VecDeque` | 없음 |
| 이중 연결 리스트 | `LinkedList` | `std::list` | 없음 | `container/list` | `LinkedList` | 없음 |

- **동적 배열** — 여섯 언어에 모두 이 자리의 목록이 있다. JavaScript의 `Array`만은 구조를 명세가 정하지 않는다.
  - Java `ArrayList` Javadoc: `get` · `set` 등은 "run in constant time", `add`는 "amortized constant time".
  - C++ [vector.overview]: "(amortized) constant time insert and erase operations at the end; insert and erase in the middle take linear time."
  - Python의 `list`는 이름과 달리 연결 리스트가 아니다. 공식 FAQ: "CPython's lists are really variable-length arrays, not Lisp-style linked lists."
  - Go의 슬라이스는 배열의 한 구간을 가리키는 기술자다(명세: "A slice is a descriptor for a contiguous segment of an underlying array"). 자라는 일은 내장 함수 `append`가 한다 — 자세한 것은 [go/syntax/05](../../../languages/go/syntax/05-arrays-vs-slices-value-and-header/2-summary.md).
  - Rust 비용 표(`std::collections` 문서): `Vec`의 `get(i)`는 O(1), `insert(i)`는 O(n-i)(분할상환 표시 `*`).
- **덱** — 같은 이름 아래 구조가 셋이다.
  - Java `ArrayDeque`: "Resizable-array implementation of the `Deque` interface." 대부분의 연산이 "amortized constant time". `List`가 아니라서 인덱스로 읽는 메서드가 없다.
  - Rust `VecDeque`: "A double-ended queue implemented with a growable ring buffer." 비용 표에서 `get(i)`는 O(1).
  - C++ `std::deque`: 표준은 "supports random access iterators"와 양 끝의 상수 시간 넣기 · 지우기를 요구한다([deque.overview]). libstdc++는 이를 원소 배열인 덩이 여러 개와, 그 덩이들을 가리키는 포인터의 배열로 채운다(GCC 13 `bits/stl_deque.h` 주석 "%map is an array of map_size pointers-to-nodes", 덩이는 "a simple array-of-Tp").
  - Python `collections.deque`: "Indexed access is O(1) at both ends but slows to O(n) in the middle. For fast random access, use lists instead." 구조는 덩이를 잇는 이중 연결 리스트다(CPython 3.12.3 `Modules/_collectionsmodule.c` 주석 "Data for deque objects is stored in a doubly-linked list of fixed length blocks"). 그래서 가운데 칸은 덩이를 차례로 건너가야 닿는다.
  - Go와 JavaScript의 표준에는 덱이 없다. 배열로 큐를 흉내 내면 앞에서 빼는 비용을 스스로 따져야 한다. JavaScript 명세의 `Array.prototype.shift`는 뒤 원소를 하나씩 앞 번호로 옮긴다. Go에서 `s[1:]`로 자르면 원소는 옮기지 않지만 밑의 배열을 그대로 함께 쓴다(덱의 구조는 [04-queue-deque](../04-queue-deque/2-summary.md) · [25-ring-buffer](../25-ring-buffer/2-summary.md)).
- **이중 연결 리스트** — 있다고 해서 먼저 고를 것은 아니다.
  - Rust `LinkedList` 문서: "It is almost always better to use `Vec` or `VecDeque` because array-based containers are generally faster, more memory efficient, and make better use of CPU cache."
  - 연결 리스트가 이기는 경우(반복자가 이미 자리를 잡은 삽입)는 [02-adt-and-cost-contracts](../02-adt-and-cost-contracts/2-summary.md)의 실험에 있다.

### 실험: 같은 이름 덱, 가운데 칸 읽기

Python에서 `list`와 `deque`에 같은 수 n개를 넣고 가운데 칸과 끝 칸을 2만 번씩 읽었다.

```python
lst = list(range(n)); dq = deque(range(n)); mid = n // 2
t_list  = min(timeit.repeat(lambda: lst[mid],  number=20000, repeat=5))
t_deque = min(timeit.repeat(lambda: dq[mid],   number=20000, repeat=5))
t_end   = min(timeit.repeat(lambda: dq[n - 1], number=20000, repeat=5))
```

(실험, CPython 3.12.3 · Linux x86-64, 2026-12-31 — 5번 가운데 최소)

```text
n= 100000 list[mid]    0.46ms  deque[mid]    24.38ms  deque[끝]    0.76ms  (2만 번)
n= 200000 list[mid]    0.46ms  deque[mid]    53.16ms  deque[끝]    0.77ms  (2만 번)
n= 400000 list[mid]    0.48ms  deque[mid]    98.37ms  deque[끝]    0.83ms  (2만 번)
n= 800000 list[mid]    0.45ms  deque[mid]   200.05ms  deque[끝]    0.70ms  (2만 번)
```

- `list[mid]`와 `deque[끝]`은 n이 여덟 배가 돼도 그대로다. `deque[mid]`는 n이 두 배가 될 때마다 약 두 배다(24 → 53 → 98 → 200 ms). 문서의 "O(n) in the middle" 그대로다.
- C++나 Rust에서 덱을 인덱스로 읽던 습관을 Python에 옮기면, 가운데를 읽는 루프 하나가 O(n²)이 된다.

### 3. 찾는 컬렉션 — 해시 · 정렬 · 우선순위 큐

| 구조 | Java | C++ | Python | Go | Rust | JavaScript |
|---|---|---|---|---|---|---|
| 해시 맵 | `HashMap` | `std::unordered_map` | `dict` | `map` | `HashMap` | `Map` |
| 정렬 맵 | `TreeMap`(레드-블랙 트리) | `std::map`(libstdc++: 레드-블랙 트리) | 없음 | 없음 | `BTreeMap`(B-트리) | 없음 |
| 우선순위 큐 | `PriorityQueue` | `std::priority_queue` | `heapq`(함수 모음) | `container/heap`(인터페이스) | `BinaryHeap` | 없음 |

- **해시 맵** — 이름은 비슷하고 충돌을 푸는 법과 약속의 문장이 다르다.
  - Java `HashMap`: get · put이 "constant-time performance …, assuming the hash function disperses the elements properly among the buckets". 기본 부하율 0.75를 넘으면 버킷 수를 약 두 배로 늘려 다시 해시한다(Javadoc). 버킷 안의 구조는 [05-hashmap](../05-hashmap/2-summary.md).
  - C++ [unord.req.general]: "The worst-case complexity for most operations is linear, but the average case is much faster." 원소는 버킷에 담긴다고 표준이 적는다.
  - Python FAQ: "CPython's dictionaries are implemented as resizable hash tables."
  - Go 1.24 릴리스 노트: "a new builtin map implementation based on Swiss Tables". 언어 명세는 맵의 비용을 적지 않는다.
  - Rust `HashMap` 문서: "The hash table implementation is a Rust port of Google's SwissTable." 기본 해시는 "currently SipHash 1-3"이고 HashDoS를 견디려고 씨앗을 무작위로 잡는다. 비용 표의 `~`는 기대값이라는 표시다.
  - 열린 주소법 계열(Swiss Table)은 [29-open-addressing](../29-open-addressing/2-summary.md), HashDoS는 [44-ds-incidents](../44-ds-incidents/2-summary.md).
- **해시 맵을 도는 차례** — 구조가 같아도 약속이 다르다.

| 언어 | 도는 차례에 대한 약속 | 근거 |
|---|---|---|
| Java `HashMap` | 없다. 시간이 지나도 같다는 보장도 없다 | Javadoc "makes no guarantees as to the order of the map" |
| Java `LinkedHashMap` | 넣은 차례(이중 연결 리스트를 함께 둔다) | Javadoc "maintains a doubly-linked list running through all of its entries" |
| C++ `std::unordered_map` | 없다. 다시 해시하면 바뀐다 | [unord.req.general] "Rehashing … changes ordering between elements" |
| Python `dict` | 넣은 차례 | "Changed in version 3.7: Dictionary order is guaranteed to be insertion order." |
| Go `map` | 없다. 돌 때마다 같다는 보장도 없다 | 명세 "not guaranteed to be the same from one iteration to the next" |
| Rust `HashMap` | 없다 | `keys()` 문서 "in arbitrary order" |
| JavaScript `Map` | 넣은 차례 | 명세 `Map.prototype.forEach` "in key insertion order" |

- **정렬 맵** — 표준에 있는 언어는 셋뿐이다. Rust는 이진 트리가 아니라 B-트리를 골랐다. `BTreeMap` 문서는 노드마다 원소 여러 개를 이어진 배열에 담아 할당 횟수와 캐시 미스를 줄인다고 까닭을 적는다([15-b-tree](../15-b-tree/2-summary.md) · [16-red-black-tree](../16-red-black-tree/2-summary.md)).
- **우선순위 큐** — 구조는 모두 이진 힙([07-heap](../07-heap/2-summary.md))이고, **먼저 나오는 쪽**이 갈린다.
  - 가장 작은 것이 먼저: Java `PriorityQueue`("The head of this queue is the least element"), Python `heapq`("called a “min heap” in textbooks"), Go `container/heap`("each node is the minimum-valued node in its subtree").
  - 가장 큰 것이 먼저: Rust `BinaryHeap`("This will be a max-heap."), C++ `std::priority_queue`(기본 비교가 `less`이고 `top()`은 속 컨테이너의 `front()` — [priority.queue]).
  - Python과 Go는 컬렉션 타입이 아니다. Python은 보통의 `list`에 힙 규칙을 지키게 하는 함수들이고, Go는 사용자의 타입이 `heap.Interface`를 구현해야 한다.
  - 같은 수 여섯(`5 1 4 2 6 3`)을 넣고 하나를 꺼내 봤다: Python `heappop`과 Java `poll`은 1, Go `heap.Pop`(정수의 작은 쪽을 앞세운 `Less`)도 1, Rust `pop`과 C++ `top`은 6이다(실험 목록의 `pq.*` · `heap.go` · `IterMod.java`).
  - 힙을 **도는** 차례는 정렬된 차례가 아니다. Java의 예는 [java/syntax/39](../../../languages/java/syntax/39-collections-framework-map/2-summary.md)에 있다.

### 4. 순회 중 수정 — 같은 실수에 다섯 갈래의 결과

```text
  for (x : 컬렉션) { if (조건) 컬렉션에서 x 를 지운다 }
                      │
      ┌───────────────┼───────────────┬──────────────────┬────────────────────┐
      ▼               ▼               ▼                  ▼                    ▼
  ① 컴파일 오류     ② 예외          ③ 정해진 동작       ④ 조용한 건너뜀        ⑤ 정의되지 않은 동작
  Rust             Java 일반 컬렉션  Go map            Python list          C++ 컨테이너
                   Python dict·set  JS Map·Set        JS Array
                   · deque          Java 동시성 컬렉션  Go 슬라이스
  ◀── 일찍, 시끄럽게 알려 준다                           늦게, 조용히 틀린다 ──▶
```

- ① **컴파일 오류** — Rust는 돌고 있는 동안 컬렉션을 빌려 쓴 상태로 본다. 같은 컬렉션을 고치려면 또 한 번 가변으로 빌려야 하고, 컴파일러가 이를 막는다(오류 E0502: "A variable already borrowed with a certain mutability … was borrowed again with a different mutability").
- ② **예외** — 반복자가 "내가 만들어진 뒤 컬렉션이 바뀌었는가"를 확인하고 바뀌었으면 던진다.
  - *fail-fast 반복자*: Java 문서의 낱말. `ConcurrentModificationException` Javadoc은 이런 반복자가 "fail quickly and cleanly, rather that risking arbitrary, non-deterministic behavior at an undetermined time in the future"라고 적는다.
    - 흔한 오해: "이 예외는 스레드가 둘일 때 난다." 같은 문서가 "does not always indicate that an object has been concurrently modified by a different thread"라고 하고, 한 스레드가 돌면서 직접 고쳐도 던진다고 적는다.
  - 이 확인은 **보장이 아니다**. `ArrayList` Javadoc: "Fail-fast iterators throw `ConcurrentModificationException` on a best-effort basis. Therefore, it would be wrong to write a program that depended on this exception for its correctness". 확인의 구현과 예외가 안 나는 경우는 [java/syntax/43](../../../languages/java/syntax/43-iterator-and-fail-fast/2-summary.md)과 [43-ds-symptom-index](../43-ds-symptom-index/2-summary.md) 1절이 다룬다.
  - Python의 `dict`도 약속의 폭이 같다: "Iterating views while adding or deleting entries in the dictionary may raise a `RuntimeError` or fail to iterate over all entries."
- ③ **정해진 동작** — 명세나 문서가 "돌면서 고치면 이렇게 된다"를 적어 둔 경우다.
  - Go 명세(`for` 문의 range 절): "If a map entry that has not yet been reached is removed during iteration, the corresponding iteration value will not be produced. If a map entry is created during iteration, that entry may be produced during the iteration or may be skipped."
  - ECMAScript 명세(`Map.prototype.forEach`의 주): "New keys added after the call to forEach begins are visited." 아직 닿지 않은 채 지워진 키는, 끝나기 전에 다시 넣지 않는 한 찾아가지 않는다.
  - Java의 동시성 컬렉션: `CopyOnWriteArrayList`의 반복자는 만들어진 때의 배열을 그대로 보는 "snapshot" 방식이고, `java.util.concurrent`의 대부분은 "weakly consistent" 순회다 — "they will never throw `ConcurrentModificationException`"(패키지 문서). 동시성 쪽 이야기는 [29-concurrent-data-structures](../29-concurrent-data-structures/2-summary.md).
- ④ **조용한 건너뜀** — 반복자가 "다음에 읽을 번호"만 쥐고 있는 배열 계열이다. 지우면 뒤 원소가 한 칸 당겨지고, 반복자는 번호를 하나 올리므로 당겨진 원소를 보지 못한다. 예외는 없다.
  - Python 튜토리얼은 이 자리에서 "Code that modifies a collection while iterating over that same collection can be tricky to get right"라고만 하고, 사본을 돌거나 새 컬렉션을 만들라고 권한다.
  - JavaScript의 배열 반복자는 걸음마다 길이를 다시 읽는다(명세 `%ArrayIteratorPrototype%.next`: 번호가 길이 이상이면 끝). 그래서 돌면서 넣으면 넣은 것도 돈다.
  - Go의 range는 슬라이스를 돌기 전에 한 번만 평가한다(명세 "The range expression x is evaluated before beginning the loop"). 돌면서 줄여도 도는 횟수는 처음 길이다.
- ⑤ **정의되지 않은 동작** — C++은 확인하지 않는다. 무효가 된 반복자는 어느 원소와도 이어지지 않은 값일 수 있고, 그런 값으로 하는 일의 결과를 표준이 정하지 않는다([iterator.requirements.general] "An invalid iterator is an iterator that may be singular", "Results of most expressions are undefined for singular values"). 대신 **어느 연산이 무엇을 무효로 만드는지**를 컨테이너마다 적어 둔다(5절).

### 실험: 돌면서 짝수를 지운다 — 여섯 언어

`1 2 3 4 5 6`을 담고, 돌면서 짝수를 만나면 그 컬렉션에서 지운다. "본 것"은 루프가 실제로 받은 원소다.

```java
static void run(String name, Collection<Integer> c) {
    c.addAll(List.of(1, 2, 3, 4, 5, 6));
    StringBuilder seen = new StringBuilder();
    try {
        for (Integer x : c) {
            seen.append(x).append(' ');
            if (x % 2 == 0) c.remove(x);          // remove(Object)
        }
        System.out.println(name + " | 본 것: " + seen + "| 남은 것: " + c);
    } catch (RuntimeException e) {
        System.out.println(name + " | 본 것: " + seen + "| " + e.getClass().getName() + " | 남은 것: " + c);
    }
}
```

(실험, OpenJDK 21.0.5 Temurin · Linux x86-64, 2026-12-31)

```text
ArrayList            | 본 것: 1 2 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 4, 5, 6]
LinkedList           | 본 것: 1 2 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 4, 5, 6]
ArrayDeque           | 본 것: 1 2 3 4 6 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 5]
HashSet              | 본 것: 1 2 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 4, 5, 6]
TreeSet              | 본 것: 1 2 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 4, 5, 6]
CopyOnWriteArrayList | 본 것: 1 2 3 4 5 6 | 남은 것: [1, 3, 5]
ConcurrentSkipListSet | 본 것: 1 2 3 4 5 6 | 남은 것: [1, 3, 5]
ConcurrentHashMap 키  | 본 것: 1 2 3 4 5 6 | 남은 것: [1, 3, 5]
```

같은 일을 Python · JavaScript · Go · Rust · C++로 했다(코드는 실험 목록의 파일).

(실험, CPython 3.12.3 · Node v18.19.1 · go1.27.1 · rustc 1.92.0 · g++ 13.3.0 `-std=c++20 -O0` · Linux x86-64, 2026-12-31)

```text
[Python]
list        | 본 것: [1, 2, 4, 6] | 남은 것: [1, 3, 5]
list 이웃한 짝수 | 본 것: [1, 2, 5, 6] | 남은 것: [1, 4, 5, 8]          ← 처음 [1, 2, 4, 5, 6, 8]
deque       | 본 것: [1, 2] | RuntimeError: deque mutated during iteration | 남은 것: [1, 3, 4, 5, 6]
set         | 본 것: [1, 2] | RuntimeError: Set changed size during iteration | 남은 것: [1, 3, 4, 5, 6]
dict        | 본 것: [1, 2] | RuntimeError: dictionary changed size during iteration | 남은 것: [1, 3, 4, 5, 6]

[JavaScript]
Array 지우기 | 본 것: 1 2 4 6 | 남은 것: 1 3 5
Array 이웃한 짝수 | 본 것: 1 2 5 6 | 남은 것: 1 4 5 8                   ← 처음 1 2 4 5 6 8
Map 지우기   | 본 것: 1 2 3 4 5 6 | 남은 것: 1 3 5
Array 넣기   | 본 것: 1 2 3 11 12 13 | 남은 것: 1 2 3 11 12 13         ← 처음 1 2 3, 길이 6까지 넣음

[Go]
slice 지우기 | 본 것: [1 2 4 6 6] | panic: runtime error: slice bounds out of range [5:3] | 남은 것: [1 3 5]
map 지우기   | 본 것(정렬): [1 3 5 6] | 남은 것(정렬): [1 3 5]            ← 아직 닿지 않은 짝수 키를 모두 지움

[Rust]
error[E0502]: cannot borrow `v` as mutable because it is also borrowed as immutable

[C++  std::vector]
보통 빌드          : vector 본 것: 1 2 4 6 6 6 | 남은 것: 1
-D_GLIBCXX_DEBUG : Error: attempt to increment a singular iterator.   (종료 코드 134)
```

- **Java** — 일반 컬렉션 다섯이 모두 던졌다. 그런데 `ArrayDeque`는 끝까지 돈 뒤에야 던졌고(본 것 `1 2 3 4 6` — 5를 건너뛰었다) 지우기는 이미 다 끝나 있다. "예외가 났으니 아무 일도 안 일어났다"가 아니다. 동시성 컬렉션 셋은 예외 없이 여섯을 다 봤다.
- **Python** — `deque` · `set` · `dict`는 던지고 `list`는 던지지 않는다. `list`는 3과 5를 보지 않았지만 우연히 결과가 맞았다. 짝수가 이웃한 입력에서는 4와 8이 남는다 — 같은 코드가 입력에 따라 맞기도 틀리기도 한다.
- **JavaScript** — `Array`는 Python의 `list`와 같은 건너뜀이다. `Map`은 명세대로 여섯을 다 보고 맞게 지웠다. `Array`에 돌면서 넣으면 넣은 것까지 돈다(끝을 스스로 막지 않으면 끝나지 않는다).
- **Go** — 슬라이스는 처음 길이 6만큼 돌려고 하다가, 줄어든 슬라이스의 범위를 벗어나 다섯째 걸음에서 패닉했다. 다섯째에 본 6은 이미 지운 값이 배열에 남은 것이다. 맵은 명세대로다. 맨 처음 닿은 키가 이 실행에서는 6이었고(차례는 실행마다 다르다), 그 뒤 닿지 않은 짝수 키는 나오지 않았다.
- **Go의 "넣기"** — 맵에 돌면서 새 키 100개를 넣고 그 가운데 몇 개가 같은 순회에 나오는지 1000번 셌다. 자리를 넉넉히 잡아 둔 맵(`make(map[int]bool, 1024)`)에서는 최소 36 ~ 50, 최대 100이었고(세 번 실행) 서로 다른 값이 49 ~ 53가지였다. 자리를 잡지 않은 맵에서는 네 번 실행 모두 0이었다. 명세의 "may be produced … or may be skipped" 그대로다.
- **Rust** — 실행 파일이 만들어지지 않았다. 같은 일을 하는 `v.retain(|x| x % 2 != 0)`은 `[1, 3, 5]`를 냈다.
- **C++** — 보통 빌드는 6을 세 번 보고 하나만 남겼다. 다섯 번 돌려 다섯 번 같은 출력이었지만, 정의되지 않은 동작이므로 이 출력에 뜻은 없다. libstdc++의 디버그 모드로 빌드하면 반복자를 올리는 자리에서 멈춘다.

### 5. C++의 무효화 규칙은 구조에서 나온다

C++은 확인해 주지 않는 대신 규칙을 표준에 적었다. 규칙은 외울 것이 아니라 구조를 알면 따라 나온다.

| 컨테이너 | 넣을 때 | 지울 때 | 구조에서 오는 까닭 |
|---|---|---|---|
| `std::vector` | 용량을 넘어 다시 잡으면 전부 무효. 아니면 넣은 자리부터 뒤가 무효 | 지운 자리부터 뒤가 무효 | 한 덩어리의 배열 — 옮기면 주소가 전부 바뀌고, 안 옮겨도 뒤 원소가 밀린다 |
| `std::deque` | 가운데에 넣으면 반복자 · 참조 전부 무효. 끝에 넣으면 반복자는 전부 무효, **참조는 유효** | 가운데를 지우면 전부 무효. 맨 앞을 지우면 지운 원소의 것만, 맨 뒤를 지우면 거기에 끝 반복자까지 | 덩이 여러 개 + 덩이를 가리키는 표 — 끝에 넣어도 원소는 제자리, 표는 바뀔 수 있다 |
| `std::list` | 아무것도 무효가 안 된다 | 지운 원소의 것만 무효 | 원소마다 따로 잡은 노드 — 이웃의 연결만 바뀐다 |
| `std::map` · `std::set` | 아무것도 무효가 안 된다 | 지운 원소의 것만 무효 | 트리의 노드 — 회전해도 노드는 그 자리 |
| `std::unordered_map` | 다시 해시하면 반복자 전부 무효, **참조는 유효** | 지운 원소의 것만 무효 | 버킷의 표 + 노드 — 표는 새로 만들고 노드는 그대로 |

- 근거: 작업 초안 [vector.modifiers] "Reallocation invalidates all the references, pointers, and iterators referring to the elements in the sequence", [deque.modifiers] "An insertion at either end of the deque invalidates all the iterators to the deque, but has no effect on the validity of references to elements of the deque", [list.modifiers] "Does not affect the validity of iterators and references", [associative.reqmts.general] "the erase members shall invalidate only iterators and references to the erased elements", [unord.req.general] "Rehashing invalidates iterators, … but does not invalidate pointers or references to elements".
- 표에서 읽을 것은 **반복자와 참조가 따로 무효가 된다**는 점이다. `std::deque`와 `std::unordered_map`은 반복자는 죽어도 원소의 주소는 산다.

(실험, g++ 13.3.0 `-std=c++20 -O0` · Linux x86-64, 2026-12-31)

```text
push_back: capacity 4 -> 8, 저장소가 옮겨졌나 = 예
list: 셋째 원소의 주소가 그대로인가 = 예
```

- 원소 넷이 든 `vector`에 하나를 더 넣자 저장소가 옮겨졌다. 그전에 잡아 둔 포인터는 풀린 메모리를 가리킨다. `list`는 앞뒤에 넣고 맨 앞을 지워도 셋째 원소의 주소가 그대로다.
- 컨테이너 다섯 × 연산 일곱의 전체 격자와 도구로 잡는 법은 [cpp/syntax/43](../../../languages/cpp/syntax/43-iterator-categories-and-invalidation-rules/2-summary.md)이 다룬다.

## 쓰이는 자료구조·알고리즘

- 표의 줄마다 대응하는 구조
  - 동적 배열 [01-dynamic-array](../01-dynamic-array/2-summary.md) · 연결 리스트 [02-linked-list](../02-linked-list/2-summary.md) · 스택 [03-stack](../03-stack/2-summary.md) · 덱 [04-queue-deque](../04-queue-deque/2-summary.md) · 링 버퍼 [25-ring-buffer](../25-ring-buffer/2-summary.md)
  - 해시 맵 [05-hashmap](../05-hashmap/2-summary.md) · 열린 주소법 [29-open-addressing](../29-open-addressing/2-summary.md)
  - 이진 탐색 트리 [06-binary-search-tree](../06-binary-search-tree/2-summary.md) · 레드-블랙 트리 [16-red-black-tree](../16-red-black-tree/2-summary.md) · B-트리 [15-b-tree](../15-b-tree/2-summary.md)
  - 힙 [07-heap](../07-heap/2-summary.md)
- 구조를 둘 합친 표준 컬렉션: Java `LinkedHashMap`은 해시 표에 이중 연결 리스트를 함께 둔다. 접근 차례 모드는 [10-lru-cache](../10-lru-cache/2-summary.md)의 조합 그대로다.
- 표에 없는 구조: 그래프([08-graph](../08-graph/2-summary.md)) · 트라이([09-trie](../09-trie/2-summary.md))는 이 주제가 연 여섯 언어의 컬렉션 문서(`java.util` · C++ [containers] · Python `collections` · Go `container/*` · Rust `std::collections` · ECMAScript의 컬렉션 두 장)에 없다. 표준 라이브러리의 나머지 전체는 훑지 않았다. 필요하면 맵과 목록을 엮어 직접 만든다.
- fail-fast 확인에 쓰이는 것은 컬렉션마다 다르다.
  - Java `ArrayList` · `HashMap` · `TreeMap`은 "고친 횟수"를 센다. 반복자가 만들어질 때의 수와 지금의 수를 견준다(구현은 [java/syntax/43](../../../languages/java/syntax/43-iterator-and-fail-fast/2-summary.md)).
  - Java `ArrayDeque`에는 이 수가 없다. 반복자는 처음 크기만큼 돌려고 하다가 빈 칸을 읽으면 던진다(OpenJDK 21.0.5 `ArrayDeque.java`의 `nonNullElementAt`). 위 실험에서 마지막 원소를 지나서야 던진 까닭이다.

## 적용 — 풀어나가는 법

### 1. 낯선 언어의 컬렉션을 만났을 때 — 세 가지를 찾는다

1. **구조** — 문서의 첫 문장을 읽는다. 대개 거기 있다("Resizable-array implementation", "based on a B-Tree", "implemented with a growable ring buffer"). 없으면 그 문서가 구조를 약속하지 않은 것이다(C++ `std::map` · JavaScript · Python `deque`). 그때는 복잡도 문장과 쓰는 구현의 문서를 본다.
2. **도는 차례** — 넣은 차례인가, 정렬된 차례인가, 약속이 없는가. 약속이 없는 맵을 돈 결과를 화면 · 테스트 · 직렬화에 그대로 쓰지 않는다.
3. **돌면서 고치면** — 4절의 다섯 갈래 가운데 어디인가. ④와 ⑤에 속하면 도구가 알려 주지 않는다는 뜻이다.

쉬운 예로 Rust의 `VecDeque`를 처음 본다고 하자. 첫 문장이 "growable ring buffer"다. 그러면 양 끝 넣기 · 빼기와 인덱스 읽기가 싸고, 가운데 넣기가 비싸다는 것이 [25-ring-buffer](../25-ring-buffer/2-summary.md)에서 따라 나온다. 비용 표가 이를 확인해 준다(`get(i)` O(1), `insert(i)` O(min(i, n-i))).

### 2. 돌면서 지워야 할 때 — 언어마다의 옳은 꼴

| 언어 | 옳은 꼴 | 메모 |
|---|---|---|
| Java | `list.removeIf(x -> x % 2 == 0)` 또는 `Iterator.remove()` | 반복자 자신의 `remove`는 무효화하지 않는다 |
| C++ | `it = m.erase(it)` 또는 `std::erase_if(v, pred)` | `erase`가 다음 반복자를 돌려준다 |
| Python | 사본을 돈다 · 새 목록을 만든다(`[x for x in xs if x % 2]`) | 튜토리얼이 권하는 두 길 |
| Go | 맵은 `delete`를 그대로 · 슬라이스는 `slices.DeleteFunc` | 맵에서 지우기는 명세가 정한 동작이다 |
| Rust | `v.retain(\|x\| x % 2 != 0)` | 돌면서 고치는 꼴은 컴파일되지 않는다 |
| JavaScript | `Array`는 `filter`로 새로 · `Map`은 `delete`를 그대로 | `Map`에서 지우기는 명세가 정한 동작이다 |

```java
// 틀린 꼴 — ArrayList 면 예외, 끝에서 둘째를 지우면 예외 없이 건너뛴다
for (Integer x : list) if (x % 2 == 0) list.remove(x);

// 옳은 꼴
list.removeIf(x -> x % 2 == 0);
```

- 공통된 생각은 하나다. **지우는 일을 컬렉션이나 반복자에게 맡긴다.** 그러면 번호를 당기거나 다음 자리를 고르는 일을 구조를 아는 쪽이 한다.
- C++의 옳은 꼴은 위 실험에서 `std::map`으로 돌렸다: 본 것 `1 2 3 4 5 6`, 남은 것 `1 3 5`.

### 3. 진단 — 증상에서 지도로

- **예외나 컴파일 오류가 났다** → ① ②다. 고칠 자리가 스택 트레이스와 오류 줄에 있다. 예외를 잡아 넘기지 않는다([43-ds-symptom-index](../43-ds-symptom-index/2-summary.md) 1절).
- **예외는 없는데 건수가 안 맞는다** → ④를 먼저 의심한다. 넣은 수 − 지워야 할 수 = 남은 수인지 센다. 이웃한 대상이 있는 입력으로 다시 돌려 본다.
- **C++에서 가끔만 죽거나 값이 이상하다** → ⑤다. 디버그 모드로 다시 빌드해 같은 입력을 돌린다.

```bash
g++ -std=c++20 -O0 -D_GLIBCXX_DEBUG -o app_dbg app.cpp && ./app_dbg
```

- 위 실험에서 이 빌드는 `Error: attempt to increment a singular iterator.`를 내고 종료 코드 134로 끝났다. 이 플래그는 `std::vector` 같은 표준 클래스의 크기와 동작을 바꾼다. 그래서 컨테이너를 주고받는 코드끼리는 켠 것과 끈 것을 섞어 링크할 수 없다(libstdc++ 매뉴얼 「Using the Debug Mode」). 시험 빌드 전체에 켠다(쓰는 법은 [cpp/syntax/43](../../../languages/cpp/syntax/43-iterator-categories-and-invalidation-rules/2-summary.md)).
- **테스트가 가끔만 실패한다** → 약속 없는 차례에 기댄 곳을 찾는다. 해시 맵을 돈 결과를 그대로 견주는 단언이 있는가.

## 장애 시나리오와 대처

### 1. 다른 언어의 습관으로 덱의 가운데를 인덱스로 읽는다

- 현상: 덱의 가운데를 번호로 읽는 루프를 Python으로 옮겼더니 데이터가 두 배일 때 시간이 네 배다.
- 보이는 형태: 예외 없음. CPU 한 코어 100%. 프로파일에서 `deque`의 인덱스 읽기 줄이 대부분을 차지한다.
- 원인: `collections.deque`의 가운데 읽기는 O(n)이다(문서 · 위 실험). C++ `std::deque`나 Rust `VecDeque`의 O(1)을 이름만 보고 옮겼다.
- 대처: 가운데를 읽어야 하면 `list`를 쓴다(문서가 그렇게 권한다). 양 끝만 쓰는 자리에만 `deque`를 둔다. 옮기기 전에 그 언어의 문서 첫 문장과 비용 문장을 읽는다.

### 2. 돌면서 지웠는데 예외 없이 일부가 남는다

- 현상: 만료된 항목을 지우는 정리 작업 뒤에도 만료된 항목이 남아 있다. 다시 돌리면 조금 더 지워진다.
- 보이는 형태: 오류 로그 없음. "지운 건수"가 "지워야 할 건수"보다 적다. 대상이 이웃해 있을 때만 남는다.
- 원인: 배열 계열(Python `list` · JavaScript `Array`)은 지우면 뒤 원소가 당겨지고 반복자의 번호는 그대로 올라가, 당겨진 원소를 건너뛴다(④). Go의 슬라이스는 같은 꼴에서 패닉하거나 이미 지운 값을 다시 읽는다.
- 대처: 2절 표의 옳은 꼴로 바꾼다. 지운 수를 세어 기대한 수와 견주는 단언을 넣는다.

### 3. 넣은 뒤에 옛 포인터 · 반복자를 쓴다 (C++)

- 현상: 원소가 적을 때는 멀쩡하다가, 어느 크기를 넘으면 가끔 값이 깨지거나 죽는다.
- 보이는 형태: 어떤 날은 SIGSEGV, 어떤 날은 조용한 쓰레기 값. 보통 빌드에서는 재현이 들쭉날쭉하다.
- 원인: `std::vector`에 넣다가 용량을 넘어 저장소가 옮겨졌다(위 실험: 4 → 8). 그전에 잡은 포인터 · 참조 · 반복자가 모두 무효다. `std::unordered_map`은 다시 해시할 때 반복자만 무효가 된다.
- 대처: 넣기 전에 `reserve`로 용량을 잡거나, 포인터 대신 인덱스를 쥔다. 주소가 살아야 하면 `std::list` · `std::map`처럼 노드로 된 컨테이너를 쓴다. 시험 빌드에 `-D_GLIBCXX_DEBUG`를 켠다.

### 4. 약속 없는 차례에 기댄다

- 현상: 맵을 돌아 만든 목록 · 응답의 차례가 실행마다 다르다. 스냅샷 테스트가 가끔 실패한다.
- 보이는 형태: 값은 모두 맞는데 차례만 다르다. Go에서 특히 잦다.
- 원인: Go 명세는 맵의 차례가 "not guaranteed to be the same from one iteration to the next"라고 적는다. Java `HashMap` · Rust `HashMap` · C++ `std::unordered_map`도 차례를 약속하지 않는다. Python `dict`와 JavaScript `Map`의 넣은 차례를 다른 언어에 기대했다.
- 대처: 차례가 필요하면 키를 모아 정렬하거나, 차례를 약속하는 컬렉션을 쓴다(`LinkedHashMap` · `TreeMap` · `BTreeMap` · `std::map`). Go의 차례 이야기는 [go/syntax/09](../../../languages/go/syntax/09-maps-declaration-comma-ok-delete-and-iteration-order/2-summary.md).

### 5. 우선순위 큐에서 반대쪽이 먼저 나온다

- 현상: "가장 이른 마감부터" 처리하려던 작업이 가장 늦은 것부터 나온다.
- 보이는 형태: 오류 없음. 처리 차례가 거꾸로다.
- 원인: Java · Python · Go의 표준 힙은 가장 작은 것이 먼저이고, Rust `BinaryHeap`과 C++ `std::priority_queue`는 가장 큰 것이 먼저다.
- 대처: 옮길 때 문서에서 "min"인지 "max"인지 확인한다. 방향을 뒤집으려면 비교를 뒤집는다(Rust는 `std::cmp::Reverse`로 감싼다 — `BinaryHeap` 문서의 예).

## 핵심 문장

- 표준 컬렉션의 이름은 구조를 약속하지 않는다. 같은 "deque"가 Python에서는 가운데 읽기 O(n), C++ · Rust에서는 O(1)이다.
- 비용의 약속이 어디 적혀 있는지가 언어마다 다르다. Java · Rust는 클래스 문서가 구조를 말하고, C++ 표준은 `std::map`에 복잡도와 무효화 규칙만 정하고, ECMAScript 명세는 "평균 부분 선형"만 요구한다.
- 돌면서 고치는 같은 실수가 다섯 갈래로 끝난다 — 컴파일 오류, 예외, 정해진 동작, 조용한 건너뜀, 정의되지 않은 동작. 뒤로 갈수록 늦게, 조용히 틀린다.
- 예외는 최선 노력이다. Java `ArrayDeque`는 다 지운 뒤에 던졌고, Python `list`는 던지지 않는다. 예외가 없다는 것은 맞게 돌았다는 증거가 아니다.
- C++의 무효화 규칙은 구조에서 나온다. 한 덩어리 배열이면 옮길 때 전부, 노드면 지운 것만, 표 + 노드면 반복자만 죽고 주소는 산다.
- 돌면서 지워야 하면 지우는 일을 컬렉션에 맡긴다(`removeIf` · `erase_if` · `retain` · `filter`).

## 관련 주제·근거

- 선행: [02-adt-and-cost-contracts](../02-adt-and-cost-contracts/2-summary.md)(비용 보장의 세 갈래) · [01-dynamic-array](../01-dynamic-array/2-summary.md) · [02-linked-list](../02-linked-list/2-summary.md) · [03-stack](../03-stack/2-summary.md) · [04-queue-deque](../04-queue-deque/2-summary.md) · [05-hashmap](../05-hashmap/2-summary.md) · [06-binary-search-tree](../06-binary-search-tree/2-summary.md) · [07-heap](../07-heap/2-summary.md) · [08-graph](../08-graph/2-summary.md) · [09-trie](../09-trie/2-summary.md) · [10-lru-cache](../10-lru-cache/2-summary.md)
- 후속: [43-ds-symptom-index](../43-ds-symptom-index/2-summary.md)(증상에서 거꾸로 찾기 — 1절이 `ConcurrentModificationException`) · [44-ds-incidents](../44-ds-incidents/2-summary.md) · [29-concurrent-data-structures](../29-concurrent-data-structures/2-summary.md)(여러 스레드의 수정)
- 언어마다의 깊은 글(이 주제는 가리키기만 한다)
  - Java: [39-collections-framework-map](../../../languages/java/syntax/39-collections-framework-map/2-summary.md) · [43-iterator-and-fail-fast](../../../languages/java/syntax/43-iterator-and-fail-fast/2-summary.md)
  - C++: [41-choosing-sequence-containers](../../../languages/cpp/syntax/41-choosing-sequence-containers/2-summary.md) · [42-associative-containers-ordered-vs-hashed](../../../languages/cpp/syntax/42-associative-containers-ordered-vs-hashed/2-summary.md) · [43-iterator-categories-and-invalidation-rules](../../../languages/cpp/syntax/43-iterator-categories-and-invalidation-rules/2-summary.md)
  - Python: [10-list-methods-and-sort-key](../../../languages/python/syntax/10-list-methods-and-sort-key/2-summary.md) · [12-dict-and-key-requirements](../../../languages/python/syntax/12-dict-and-key-requirements/2-summary.md) · [43-collections](../../../languages/python/syntax/43-collections/2-summary.md)
  - Go: [05-arrays-vs-slices-value-and-header](../../../languages/go/syntax/05-arrays-vs-slices-value-and-header/2-summary.md) · [09-maps-declaration-comma-ok-delete-and-iteration-order](../../../languages/go/syntax/09-maps-declaration-comma-ok-delete-and-iteration-order/2-summary.md)
  - Rust: [38-vec-api-capacity-retain-and-drain](../../../languages/rust/syntax/38-vec-api-capacity-retain-and-drain/2-summary.md) · [39-hashmap-vs-btreemap-and-entry-api](../../../languages/rust/syntax/39-hashmap-vs-btreemap-and-entry-api/2-summary.md)
  - JavaScript: [23-map-set-and-weak-collections](../../../languages/js/syntax/23-map-set-and-weak-collections/2-summary.md) · C#(이 주제의 표에는 없다): [10-collection-choosing-list-dictionary-hashset-queue-stack](../../../languages/csharp/syntax/10-collection-choosing-list-dictionary-hashset-queue-stack/2-summary.md)
- 근거 문서(2026-12-31에 받은 판)
  - Java SE 21 API 문서 — `ArrayList` · `LinkedList` · `ArrayDeque` · `HashMap` · `LinkedHashMap` · `TreeMap` · `PriorityQueue` · `ConcurrentModificationException` · `CopyOnWriteArrayList` · 패키지 `java.util.concurrent` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/package-summary.html>
  - C++ 작업 초안 — [vector.overview] · [vector.modifiers] · [deque.overview] · [deque.modifiers] · [list.modifiers] · [associative.reqmts.general] · [unord.req.general] · [priority.queue] <https://eel.is/c++draft/containers> · [iterator.requirements.general] <https://eel.is/c++draft/iterator.requirements.general>
  - OpenJDK 21.0.5 소스 `java/util/ArrayDeque.java`(JDK에 딸린 `src.zip`) · CPython 3.12.3 소스 <https://github.com/python/cpython/blob/v3.12.3/Modules/_collectionsmodule.c>
  - GCC 13.3.0 libstdc++ 헤더 — `bits/stl_map.h`(`_Rb_tree`) · `bits/stl_tree.h`("Red-black tree class") · `bits/stl_deque.h` · `debug/safe_iterator.h` · libstdc++ 매뉴얼 「Using the Debug Mode」 <https://gcc.gnu.org/onlinedocs/libstdc++/manual/debug_mode_using.html>
  - Python 3.12 문서 — `collections.deque` <https://docs.python.org/3.12/library/collections.html> · 사전 뷰와 넣은 차례 <https://docs.python.org/3.12/library/stdtypes.html> · `heapq` <https://docs.python.org/3.12/library/heapq.html> · 설계 FAQ(목록 · 사전의 구현) <https://docs.python.org/3.12/faq/design.html> · 튜토리얼 「for Statements」 <https://docs.python.org/3.12/tutorial/controlflow.html> · 「Using Lists as Queues」 <https://docs.python.org/3.12/tutorial/datastructures.html>
  - Go 언어 명세 — 슬라이스 타입 · 맵 타입 · `for` 문의 range 절 <https://go.dev/ref/spec> · `container/list` · `container/heap` <https://pkg.go.dev/container/heap> · Go 1.24 릴리스 노트(맵의 새 구현) <https://go.dev/doc/go1.24> · `go doc slices.DeleteFunc`(go1.27.1)
  - Rust 표준 라이브러리 문서 — `std::collections`(고르는 법 · 비용 표) <https://doc.rust-lang.org/std/collections/index.html> · `HashMap` · `VecDeque` · `BTreeMap` · `BinaryHeap` · `LinkedList` · 오류 E0502 <https://doc.rust-lang.org/error_codes/E0502.html>
  - ECMAScript 명세(초안) — 24.1 Map Objects · `Map.prototype.forEach` · 24.2 Set Objects <https://tc39.es/ecma262/multipage/keyed-collections.html> · `%ArrayIteratorPrototype%.next` · `Array.prototype.shift` <https://tc39.es/ecma262/multipage/indexed-collections.html>
- 실험 목록(2026-12-31, Linux x86-64, 모두 한 PC에서)
  - `itermod.py`(CPython 3.12.3) — 가운데 칸 읽기 `list` · `deque` n = 10만 ~ 80만, 돌면서 짝수 지우기 `list` · `deque` · `set` · `dict`
  - `IterMod.java`(OpenJDK 21.0.5 Temurin) — 돌면서 짝수 지우기, 일반 컬렉션 다섯과 동시성 컬렉션 셋, `PriorityQueue`에 수 여섯을 넣고 `poll`
  - `itermod.js`(Node v18.19.1) — `Array` 지우기 · 넣기, `Map` 지우기
  - `main.go`(go1.27.1) — 슬라이스 지우기, 맵 지우기, 맵에 넣기 1000번 × 세 번 실행(자리를 잡은 맵 · 잡지 않은 맵)
  - `itermod.rs` · `retain.rs`(rustc 1.92.0) — 돌면서 `retain`(컴파일 오류 E0502), `retain`만
  - `itermod.cpp`(g++ 13.3.0 `-std=c++20 -O0`, 보통 빌드와 `-D_GLIBCXX_DEBUG`) — `vector` 돌면서 지우기, `map`의 옳은 꼴, `push_back` 전후 저장소, `list` 원소 주소
  - `pq.cpp` · `pq.rs` · `heap.go` · `heapq` 한 줄 — 같은 수 여섯을 넣고 하나 꺼내기
  - 돌리지 않은 것: 다른 컴파일러 · 다른 표준 라이브러리(libc++ · MSVC)의 `std::deque` · `std::map` 구현, 다른 JavaScript 엔진. 표의 "libstdc++" 칸은 이 PC의 헤더에서만 확인했다.
