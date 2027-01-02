# 로드맵의 새 주제 — data-structure 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 36-standard-collections-map — 표준 컬렉션 지도 (2026-12-31)

### 범위

- 여섯 언어(Java · C++ · Python · Go · Rust · JavaScript)의 표준 컬렉션이 어느 구조인지의 표 둘(차례가 있는 컬렉션 · 찾는 컬렉션), 비용의 약속이 어디에 적혀 있는지(표준 · 명세 / 클래스 문서 / 구현의 헤더), 해시 맵을 도는 차례의 약속, 우선순위 큐의 방향, 순회 중 수정의 다섯 갈래(컴파일 오류 · 예외 · 정해진 동작 · 조용한 건너뜀 · 정의되지 않은 동작), C++ 무효화 규칙을 구조에서 읽는 표.
- 읽는 자리는 42 뒤, 43(증상 색인) 앞이다. 폴더 번호는 36이다. 커리큘럼 표의 `#` 칸은 폴더 이름의 앞 두 글자를 그대로 쓰므로, 2.5 소절의 `36-suffix-array`(폴더는 `21-suffix-array`)와 같은 번호 36이 표에 두 번 나온다. 줄은 2.7 소절(영역 마감)에 두고 요지 칸에 읽는 자리와 "번호 36은 폴더 번호"를 적었다. `curriculum.md`는 생성기로 다시 만들었다(초안 44 → 45). `index.md`는 myway 컬렉션의 목록이라 고치지 않았다(43 · 44도 거기에 없다).
- 파일: `1-question.md`(9문항) · `2-summary.md`(402줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 `ConcurrentModificationException` · fail-fast · 반복자 무효화 · `ArrayDeque` · `collections.deque` · `VecDeque` · `std::unordered_map` 을 찾고, 걸린 글의 해당 절을 읽었다.
- 언어마다의 깊은 글이 이미 있다. 그래서 이 주제는 **여섯 언어를 가로지르는 표와 견줌**으로 범위를 좁히고, 한 언어 안의 이야기는 가리키기만 했다.
  - `languages/java/syntax/39`(컬렉션 프레임워크 지도 — 인터페이스 계층 · 구현체 고르기 · `PriorityQueue`를 도는 차례) · `43`(fail-fast의 구현 `modCount` · 예외가 안 나는 경우 · 안전하게 지우는 법). fail-fast의 구현과 "끝에서 둘째를 지우면 예외가 없다"는 다시 쓰지 않았다.
  - `languages/cpp/syntax/43`(무효화 격자 컨테이너 다섯 × 연산 일곱 · 디버그 모드 · ASan) · `41` · `42`. 이 주제의 C++ 표는 다섯 줄로 줄이고 "반복자와 참조가 따로 죽는다"와 구조에서 오는 까닭만 적었다.
  - `languages/go/syntax/09`(맵의 순회 차례 · 돌면서 지우기와 넣기) · `05`(슬라이스 헤더), `languages/python/syntax/10 · 12 · 43`, `languages/rust/syntax/38 · 39`, `languages/js/syntax/23`.
- `cs/data-structure/02-adt-and-cost-contracts`: 비용 보장의 세 갈래(최악 · 분할상환 · 가정이 붙은 기대값)와 Java 컬렉션 일곱의 Javadoc 비용 표. 세 갈래는 다시 정의하지 않았고, Java의 비용 문장은 표에 필요한 것만 짧게 인용했다.
- `cs/data-structure/43-ds-symptom-index` 1절(`ConcurrentModificationException` 또는 예외 없는 건너뛰기) · `29-concurrent-data-structures` 6절(fail-fast Javadoc 인용 · 여러 스레드). 여러 스레드의 수정은 쓰지 않고 가리켰다.
- `cs/data-structure/05-hashmap` · `29-open-addressing` · `44-ds-incidents`: 버킷의 구조 · Swiss Table · HashDoS. 이름만 적고 가리켰다.
- C#은 표에서 뺐다(`languages/csharp/syntax/10`을 관련 주제에 적었다). 여섯 칸을 넘으면 표가 읽히지 않는다.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다(영문 인용은 받은 원문과 글자 대조).

- Java SE 21 API 문서 — `ArrayList`(비용 · fail-fast "best-effort") · `LinkedList` · `ArrayDeque`(구조 · 분할상환 · 구현 인터페이스) · `HashMap`(가정이 붙은 상수 시간 · 부하율 0.75 · 차례 약속 없음) · `LinkedHashMap` · `TreeMap` · `PriorityQueue`(머리는 가장 작은 것) · `HashSet` · `ConcurrentModificationException`(한 스레드에서도) · `CopyOnWriteArrayList`(snapshot) · `ConcurrentHashMap` · 패키지 `java.util.concurrent`(weakly consistent). <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/package-summary.html>
- C++ 작업 초안(eel.is/c++draft) — [vector] · [deque] · [list] · [associative.reqmts] · [unord.req] · [sequence.reqmts] · [priority.queue] · [containers] 전체 · [iterator.requirements.general](singular · invalid iterator). 절 번호는 판마다 바뀌므로 글에는 절의 이름만 적었다.
- GCC 13.3.0에 딸린 libstdc++ 헤더 — `bits/stl_map.h`(`_Rb_tree`) · `bits/stl_tree.h` · `bits/stl_deque.h`(메모리 관리 주석) · `bits/hashtable.h`. libstdc++ 매뉴얼 「Using the Debug Mode」. <https://gcc.gnu.org/onlinedocs/libstdc++/manual/debug_mode_using.html>
- Python 3.12 문서 — `stdtypes`(사전의 넣은 차례 · 뷰를 돌면서 고치기) · `collections`(`deque`의 비용) · `heapq` · 설계 FAQ(목록 · 사전의 구현) · 튜토리얼 `controlflow` · `datastructures` · 언어 참조 `compound_stmts`(쓰지 않음).
- Go — 언어 명세(슬라이스 · 맵 · range 절) · `container/list` · `container/heap` · Go 1.24 릴리스 노트 · 블로그 "Faster Go maps with Swiss Tables"(받았으나 글에 쓰지 않음) · `go doc slices.DeleteFunc` · `go list std`(`container/*`는 heap · list · ring 셋).
- Rust 표준 라이브러리 문서(받은 판의 머리에 std 1.101.0) — `std::collections`(고르는 법 · 비용 표) · `HashMap` · `VecDeque` · `BTreeMap` · `BinaryHeap` · `LinkedList` · `Vec` · 오류 색인 E0502.
- ECMAScript 명세 초안(tc39.es 여러 쪽 판) — `keyed-collections`(24.1 Map · 24.2 Set · `forEach`의 주) · `indexed-collections`(`%ArrayIteratorPrototype%.next`).
- cppreference `cpp/container`는 받았으나 글의 근거로 쓰지 않았다(1차 출처가 아니다).

### 돌린 실험과 돌리지 못한 것

Linux x86-64, 2026-12-31. 컨테이너 없이 이 PC에서 바로 돌렸다.

- `itermod.py`(CPython 3.12.3): 돌면서 짝수 지우기 `list` · `deque` · `set` · `dict` · `OrderedDict` / 가운데 칸 읽기 `list` · `deque`, n = 10만 ~ 80만, 2만 번씩 5회 가운데 최소(한 번 실행한 출력).
- `IterMod.java`(OpenJDK 21.0.5 Temurin): 돌면서 짝수 지우기 — 일반 컬렉션 여섯(`PriorityQueue` 줄은 글에 싣지 않음)과 동시성 컬렉션 셋 / `PriorityQueue`에 수 여섯을 넣고 `poll`.
- `itermod.js`(Node v18.19.1): `Array` 지우기 · 넣기 · `Map` 지우기 · 지우고 넣기(글에 싣지 않음).
- `gomod/main.go`(go1.27.1): 슬라이스 지우기 두 입력 / 맵 지우기 / 맵에 넣기 1000번. 맵에 넣기는 자리를 잡지 않은 맵(`map[int]bool{}`)으로 네 번 돌려 모두 0, 자리를 잡은 맵(`make(map[int]bool, 1024)`)으로 세 번 돌려 최소 50 · 41 · 36, 최대 모두 100이었다. 남긴 소스는 뒤의 것이다.
- `rs/itermod.rs` · `rs/retain.rs` · `pq.rs`(rustc 1.92.0): 컴파일 오류 E0502 / `retain` / `BinaryHeap`의 `pop`.
- `itermod.cpp` · `pq.cpp`(g++ 13.3.0 `-std=c++20 -O0`): `vector` 돌면서 지우기(보통 빌드 다섯 번 같은 출력 · `-D_GLIBCXX_DEBUG` 빌드는 종료 코드 134) / `map`의 옳은 꼴 / `push_back` 전후 저장소 / `list` 원소 주소 / `priority_queue`의 `top`.
- `heap.go`(go1.27.1): `container/heap`에 수 여섯을 넣고 `heap.Pop` → 1(출처 대조 때 돌림).
- 돌리지 못한 것: libc++ · MSVC의 표준 라이브러리 · V8 밖의 JavaScript 엔진 · CPython 3.12 밖의 Python.

### 넣을 링크

기존 글은 고치지 않았다. 검증 브랜치가 병합된 뒤에 넣으면 좋은 자리다.

- `cs/data-structure/02-adt-and-cost-contracts/2-summary.md` — 「관련 주제·근거」의 "후속·연결" 줄 끝에 `[36-standard-collections-map](../36-standard-collections-map/2-summary.md) — 다른 언어의 표준 컬렉션이 어느 구조인가`.
- `cs/data-structure/43-ds-symptom-index/2-summary.md` — 「관련 주제·근거」의 "선행" 줄에 `[36-standard-collections-map](../36-standard-collections-map/2-summary.md) — 색인을 쓰기 전의 지도(순회 중 수정의 다섯 갈래)`.
- `cs/data-structure/29-concurrent-data-structures/2-summary.md` — 6절(fail-fast)을 가리키는 「관련 주제·근거」에 한 줄: 한 스레드의 순회 중 수정을 언어마다 견준 글.
- `cs/data-structure/04-queue-deque/2-summary.md` — 「관련 주제·근거」에 한 줄: 같은 "덱"이 언어마다 다른 구조라는 표.
- `languages/java/syntax/39-collections-framework-map` · `languages/cpp/syntax/43-iterator-categories-and-invalidation-rules`의 「관련 자료」에 한 줄씩: 다른 언어와 견준 표.

### 확인하지 못한 것

- 표의 "없음" 칸(Python · Go · JavaScript에 정렬 맵이 없다 · Go · JavaScript에 덱이 없다 · Python · JavaScript에 이중 연결 리스트가 없다)은 연 문서의 컬렉션 목록에 없다는 것이다. Go는 `go list std`로 `container/*`가 셋뿐임을 확인했고, Python과 JavaScript는 표준 라이브러리 전체를 훑지 않았다.
- 그래프 · 트라이는 여섯 언어의 컬렉션 문서에 없다는 것까지만 확인했다. 표준 라이브러리의 나머지 전체는 훑지 않았다.
- Python 위키의 TimeComplexity 쪽은 스크립트로 그려지는 쪽이라 글자를 받지 못했다. 글에 쓰지 않았다. `set`이 해시 표라는 문장도 같은 까닭으로 쓰지 않았다.
- C++ 표의 "구조에서 오는 까닭" 칸은 libstdc++의 헤더와 표준의 문장에서 읽은 해석이다. 표준은 대개 구조를 말하지 않는다(`std::unordered_map`의 버킷은 적는다).
- JavaScript `Array`의 비용(예: `shift`)은 명세에 없어 적지 않았다.
- Rust 문서는 받은 판(std 1.101.0)이고 실험은 rustc 1.92.0이다. 인용한 문장이 1.92.0의 문서에도 같은지는 대조하지 않았다.

### 출처 대조

정리 글의 영문 인용 조각 · 실험 출력 줄 · 표의 줄을 합쳐 약 140개를 원문을 새로 받아 글자로 맞춰 보고 실험을 모두 다시 돌렸다. 영문 인용은 모두 원문과 같았고, 실험은 시간 값과 Go 맵의 차례처럼 실행마다 달라지는 것 말고는 같은 출력이었다. 고친 것은 아홉이다 — fail-fast 확인이 모두 "고친 횟수"라고 한 것(`ArrayDeque`는 세지 않는다), 이중 연결 리스트를 문서가 모두 말린다고 한 것(근거는 Rust뿐), C++ 표준이 구조를 전혀 말하지 않는다고 한 것(`std::unordered_map`은 버킷을 적는다), Go에서 앞을 자르면 원소를 옮긴다고 읽히던 것, 이진 탐색이 네 배로 느려진다고 한 것, 문서에 구조가 없으면 표준이 정하지 않은 것이라고 한 것, `forEach`에서 지운 키를 다시 넣는 경우, 근거가 없던 Python `deque`의 구조(CPython 소스로 채움), 돌리지 않았던 Go `container/heap`(돌려서 1). 남은 약한 곳: C++ 표의 "구조에서 오는 까닭"은 해석이고, libc++ · MSVC · 다른 JavaScript 엔진에서는 확인하지 않았다.
