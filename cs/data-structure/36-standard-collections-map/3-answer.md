# data-structure/36-standard-collections-map — 정답

## 정답

### 1. 세 칸과 약속한 곳

- ① C++ 표준은 `std::map`이 어느 트리인지 말하지 않는다. 복잡도와 무효화 규칙만 정한다 — 찾기는 "Logarithmic". 그 규칙을 지키려고 libstdc++가 고른 구조가 레드-블랙 트리다(`_Rb_tree`).
- ② Java와 Rust는 클래스 문서가 구조와 비용을 함께 적는다. `TreeMap`은 "A Red-Black tree based `NavigableMap` implementation", `BTreeMap`은 "An ordered map based on a B-Tree".
- ③ ECMAScript 명세는 `Map`이 해시 표이거나, 평균으로 원소 수에 대해 부분 선형인 접근 시간을 주는 다른 장치여야 한다고만 한다. 구조는 엔진이 정한다.
- 달라지는 것: 믿을 수 있는 폭이다.
  - 표준 · 명세가 약속한 것(C++의 로그 시간, JavaScript의 부분 선형)은 어느 구현에서나 성립한다.
  - 구현의 문서나 헤더에서 본 것(libstdc++의 레드-블랙 트리)은 그 구현에서만 확인된 사실이다. 다른 표준 라이브러리에서는 다시 확인해야 한다.
  - 명세가 비용을 적지 않은 것(JavaScript `Array`의 구조, Go 맵의 비용)은 약속이 없다. 엔진 · 런타임이 정한다.

### 2. 덱의 가운데 칸 읽기

- `t_list`(`lst[mid]`)와 `t_end`(`dq[n - 1]`)는 n이 여덟 배가 돼도 거의 그대로다. `t_deque`(`dq[mid]`)는 n이 두 배가 될 때마다 약 두 배가 된다.
  - 실험 값: `deque[mid]` 24.38 → 53.16 → 98.37 → 200.05 ms, `list[mid]` 0.45 ~ 0.48 ms, `deque[끝]` 0.70 ~ 0.83 ms(CPython 3.12.3).
- 근거
  - `list`는 CPython에서 가변 길이 배열이다(FAQ "really variable-length arrays, not Lisp-style linked lists"). 인덱스 읽기가 크기와 무관하다.
  - `collections.deque` 문서: "Indexed access is O(1) at both ends but slows to O(n) in the middle. For fast random access, use lists instead."
- 다른 언어의 "덱"
  - C++ `std::deque`: 표준이 임의 접근 반복자를 요구한다 → 가운데 읽기가 상수 시간.
  - Rust `VecDeque`: 자라는 링 버퍼, 비용 표에서 `get(i)`가 O(1).
  - Java `ArrayDeque`: 크기가 자라는 배열로 만들었지만 `List`가 아니라서 인덱스로 읽는 메서드가 없다.
- 교훈: 이름이 같아도 비용 계약이 다르다. C++ · Rust의 습관으로 Python의 덱 가운데를 루프에서 읽으면 O(n²)이 된다.

### 3. 해시 맵을 도는 차례

- 넣은 차례를 약속하는 것: Python `dict`(3.7부터 "guaranteed to be insertion order")와 JavaScript `Map`(명세 "in key insertion order") 둘뿐이다.
- 약속하지 않는 것: Java `HashMap`("makes no guarantees as to the order of the map"), C++ `std::unordered_map`(다시 해시하면 차례가 바뀐다), Go `map`, Rust `HashMap`("in arbitrary order").
- Go가 특히 테스트를 흔드는 까닭: 명세가 차례를 정하지 않을 뿐 아니라 "not guaranteed to be the same from one iteration to the next"라고 적는다. 같은 맵을 같은 프로그램에서 다시 돌아도 차례가 다를 수 있으므로, 차례에 기댄 단언이 어떤 실행에서는 지나가고 어떤 실행에서는 실패한다.
- 고치는 길
  1. 키를 모아 정렬한 뒤 그 차례로 꺼낸다.
  2. 차례를 약속하는 컬렉션으로 바꾼다 — 넣은 차례면 `LinkedHashMap`, 정렬된 차례면 `TreeMap` · `BTreeMap` · `std::map`.

### 4. Java 컬렉션 셋 — 돌면서 짝수 지우기

- 실험 출력(OpenJDK 21.0.5)

```text
ArrayList            | 본 것: 1 2 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 4, 5, 6]
ArrayDeque           | 본 것: 1 2 3 4 6 | java.util.ConcurrentModificationException | 남은 것: [1, 3, 5]
CopyOnWriteArrayList | 본 것: 1 2 3 4 5 6 | 남은 것: [1, 3, 5]
```

- `ArrayList`: 2를 지운 뒤 다음 원소를 받으려는 자리에서 `ConcurrentModificationException`. 본 것은 `1 2`, 2 하나만 지워져 `[1, 3, 4, 5, 6]`이 남는다.
- `ArrayDeque`: 이것도 던지지만 **끝까지 돈 뒤에** 던졌다. 본 것은 `1 2 3 4 6`(5를 건너뛰었다)이고 짝수 셋이 이미 다 지워져 `[1, 3, 5]`가 남는다.
- `CopyOnWriteArrayList`: 예외가 없다. 반복자가 만들어진 때의 배열을 그대로 보는 "snapshot" 방식이라 여섯을 다 보고, 컬렉션에는 `[1, 3, 5]`가 남는다.
- "예외가 났으니 컬렉션은 그대로다"가 틀린 까닭
  - 예외는 되돌리기가 아니다. `ArrayList`도 2는 이미 지워진 뒤다.
  - 확인의 시점이 컬렉션마다 다르다. `ArrayDeque`는 고친 횟수를 세지 않고, 처음 크기만큼 돌다가 빈 칸을 읽을 때에야 던진다. 그래서 수정을 전부 끝낸 뒤에야 알렸다.
  - Javadoc이 이 확인을 "best-effort"라고 하고, 이 예외에 기대어 정확성을 지키는 프로그램은 틀렸다고 적는다.

### 5. Python `list` — 이웃한 짝수

- 결과: `seen`은 `[1, 2, 5, 6]`, `c`는 `[1, 4, 5, 8]`. 예외는 없다. 지워야 할 4와 8이 남는다.
- 까닭: `list`의 반복자는 "다음에 읽을 번호"만 쥐고 있다.
  - 번호 1에서 2를 보고 지우면 뒤 원소가 한 칸씩 당겨져 4가 번호 1로 온다. 반복자는 번호 2로 올라가므로 4를 보지 못하고 5를 본다.
  - 6을 지울 때도 같다. 8이 당겨지고, 반복자의 번호는 길이를 넘어 루프가 끝난다.
- `dict`로 하면: 첫 짝수를 지운 뒤 다음 걸음에서 `RuntimeError: dictionary changed size during iteration`이 난다(실험: 본 것 `[1, 2]`). 다만 문서의 약속은 "may raise a `RuntimeError` or fail to iterate over all entries"다 — 던진다는 보장이 아니다.
- 같은 코드가 `[1, 2, 3, 4, 5, 6]`에서는 우연히 맞는 결과(`[1, 3, 5]`)를 낸다. 입력에 따라 맞기도 틀리기도 하므로 작은 테스트로는 드러나지 않는다.

### 6. Go — 슬라이스와 맵

- (가) 슬라이스: range는 돌기 전에 슬라이스를 **한 번만** 평가한다(명세 "The range expression x is evaluated before beginning the loop"). 그래서 처음 길이인 6번을 돌려고 한다. 끝까지 가지 못한다.
  - 실험: 다섯째 걸음에서 `panic: runtime error: slice bounds out of range [5:3]`. 그때 `s`는 `[1 3 5]`로 줄어 있고, `s[i+1:]`의 `i+1 = 5`가 길이 3을 넘는다.
  - 그 걸음에서 읽은 `x`는 6이다 — 이미 지운 값이 밑의 배열에 남아 있던 것이다. 패닉이 없는 입력에서는 이런 값을 다시 읽고 조용히 지나간다(다섯 갈래의 ④).
- (나) 맵: 나오지 않는다. 명세가 정한 동작이다 — "If a map entry that has not yet been reached is removed during iteration, the corresponding iteration value will not be produced."
  - 실험: 본 것(정렬) `[1 3 5 6]`, 남은 것 `[1 3 5]`. 6은 이 실행에서 맨 처음 닿은 키였다(차례는 실행마다 다르다). 이미 닿은 키는 지워도 본 것에 남는다.
- 맵에 돌면서 넣으면: 정해져 있지 않다 — "that entry may be produced during the iteration or may be skipped."
  - 실험(새 키 100개, 1000번): 자리를 넉넉히 잡은 맵에서는 최소 36 ~ 50, 최대 100개가 나왔고, 자리를 잡지 않은 맵에서는 0개였다.

### 7. C++ — 넣은 뒤의 반복자와 포인터

| 컨테이너 | 반복자 | 포인터 | 구조에서 오는 까닭 |
|---|---|---|---|
| `std::vector`(용량이 꽉 참) | 무효 | 무효 | 한 덩어리 배열을 새로 잡아 옮긴다 — 주소가 전부 바뀐다 |
| `std::deque`(끝에 넣기) | 무효 | **유효** | 덩이 여러 개 + 덩이를 가리키는 표 — 원소는 제자리, 표는 바뀔 수 있다 |
| `std::list` | 유효 | 유효 | 원소마다 따로 잡은 노드 — 이웃의 연결만 바뀐다 |
| `std::unordered_map`(다시 해시) | 무효 | **유효** | 버킷의 표는 새로 만들고 노드는 그대로 둔다 |

- 근거(작업 초안): [vector.modifiers] "Reallocation invalidates all the references, pointers, and iterators", [deque.modifiers] "An insertion at either end of the deque invalidates all the iterators to the deque, but has no effect on the validity of references", [list.modifiers] "Does not affect the validity of iterators and references", [unord.req.general] "Rehashing invalidates iterators, … but does not invalidate pointers or references to elements".
- 읽을 것: 반복자와 참조(포인터)는 **따로** 무효가 된다. 반복자는 "컨테이너 안의 자리"를 알아야 하므로 표가 바뀌면 죽고, 포인터는 원소의 주소만 알면 되므로 원소가 옮겨지지 않는 한 산다.
- `vector`가 용량에 여유가 있었다면: 다시 잡지 않으므로 넣은 자리보다 앞의 반복자 · 포인터는 유효하다(끝에 넣었으니 `vi` · `vp`는 유효, 끝 반복자만 무효).
- 실험(g++ 13.3.0): 원소 넷인 `vector`에 `push_back` → capacity 4 → 8, 저장소가 옮겨졌다.

### 8. 예외 없이 일부가 남는다

- 갈래: ④ 조용한 건너뜀.
- 어떤 컬렉션에서, 왜 예외가 없나
  - 배열 계열 — Python `list`, JavaScript `Array`. 반복자가 "다음에 읽을 번호"만 쥐고 있고, 컬렉션이 바뀌었는지 확인하지 않는다.
  - 지우면 뒤 원소가 한 칸 당겨지는데 반복자는 번호를 하나 올리므로, 지운 것 바로 뒤의 원소를 보지 못한다. 그래서 대상이 이웃해 있을 때만 남는다.
  - Go의 슬라이스는 같은 꼴에서 패닉하거나 이미 지운 값을 다시 읽는다.
- 확인: 넣은 수 − 지워야 할 수 = 남은 수인지 센다(지운 건수와 지워야 할 건수를 견준다). 대상이 이웃한 입력으로 다시 돌려 본다.
- 고치는 법 — 공통된 생각: **지우는 일을 컬렉션이나 반복자에게 맡긴다.** 번호를 당기고 다음 자리를 고르는 일을 구조를 아는 쪽이 한다.
  - 예: Python은 사본을 돌거나 새 목록을 만든다(`[x for x in xs if …]`), JavaScript `Array`는 `filter`, Java는 `removeIf` · `Iterator.remove()`, Rust는 `retain`, Go 슬라이스는 `slices.DeleteFunc`.
  - 지운 수를 세어 기대한 수와 견주는 단언을 함께 넣는다.
- C++이었다면: ⑤ 정의되지 않은 동작이다.
  - 증상은 "일부가 남는다"로 정해지지 않는다. 가끔 죽거나 쓰레기 값이 나오고, 보통 빌드에서는 재현이 들쭉날쭉하다(실험의 보통 빌드: 6을 세 번 보고 하나만 남김).
  - 확인: `-D_GLIBCXX_DEBUG`로 다시 빌드해 같은 입력을 돌린다(실험: `Error: attempt to increment a singular iterator.`, 종료 코드 134). 고칠 때는 `it = c.erase(it)` 나 `std::erase_if`.

### 9. 우선순위 큐의 방향

- 나오는 값
  - 1(가장 작은 것): Java `PriorityQueue`("The head of this queue is the least element"), Python `heapq`(min heap), Go `container/heap`(각 노드가 자기 아래에서 가장 작은 값 — `Less`를 `<`로 쓴 경우).
  - 6(가장 큰 것): Rust `BinaryHeap`("This will be a max-heap."), C++ `std::priority_queue`(기본 비교 `less`, `top()`은 속 컨테이너의 `front()`).
  - 실험: Python `heappop` → 1, Java `poll` → 1, Go `heap.Pop` → 1(작은 쪽을 앞세운 `Less`), Rust `pop` → 6, C++ `top` → 6.
- 갈리는 것: 구조는 모두 이진 힙이다. 갈리는 것은 "비교에서 앞서는 쪽"을 뿌리에 두느냐 "뒤서는 쪽"을 두느냐 — 먼저 나오는 방향뿐이다.
- "컬렉션 타입이 아니다"
  - Python `heapq`는 보통의 `list`에 힙 규칙을 지키게 하는 함수 모음이다. 힙은 그냥 `list`다.
  - Go `container/heap`은 사용자의 타입이 `heap.Interface`를 구현해야 쓸 수 있는 연산 모음이다.
- 옮길 때: 문서에서 min인지 max인지 먼저 확인하고, 방향을 뒤집으려면 비교를 뒤집는다. Rust는 값을 `std::cmp::Reverse`로 감싼다.
