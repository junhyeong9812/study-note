# LRU 캐시 — 맵과 줄을 겹쳐 엮기 (Java)

해시맵(어디 있나)과 이중 연결 리스트(언제 썼나)를 겹쳐 찾기 · 넣기 · 버리기가 전부 O(1)인 LRU 캐시를 만든다.\
부품을 따로 만든다 — 줄(이중 연결 리스트)이 한 클래스, 그 줄을 쓰는 캐시가 한 클래스, 캐시를 쓰는 쪽(적중률 · 중복 제거)이 한 클래스다.\
요점은 세 가지다. `get`은 읽기가 아니다. 축출은 맵과 줄 양쪽에서 한다. 용량만큼은 담긴다.\
[01-lru-cache](../01-lru-cache/problem.md)(Python)와 같은 문제를 Java로 옮긴 것이다. 캐시는 키와 값의 타입을 받는 제네릭(`LruCache<Key, Value>`)이고, 메서드의 이름은 글의 `Cache` 계약(`containsKey` · `size` · `hits()` 등)을 따른다.

## 만들 것

패키지 `lru` 의 세 클래스를 채운다. 시작 폴더(`starter/`)에 뼈대가 있고, 공개 꼴의 시그니처는 이미 적혀 있다(몸은 `UnsupportedOperationException`을 던진다).

```text
lru/
  ListNode.java           줄의 한 칸 — 시작 폴더에 이미 다 있다
  DoublyLinkedList.java   줄 — DoublyLinkedList
  LruCache.java           캐시 — LruCache (줄은 DoublyLinkedList 를 쓴다)
  LruCacheProblems.java   캐시를 쓰는 쪽 — hitRatio, deduplicateStream (캐시는 LruCache 를 쓴다)
```

공개 꼴은 다음과 같다. `private` 필드 · 메서드 · 중첩 클래스는 마음대로 더해도 된다. 테스트는 공개 꼴과, 요구사항 11이 말하는 `LruCache`의 필드만 본다.

```java
// lru/ListNode.java — 시작 폴더에 이미 있다
public class ListNode<Key, Value> {
    public final Key key;                    // 꼬리표(센티널)는 키 · 값이 null 이다
    public Value value;
    public ListNode<Key, Value> prev;
    public ListNode<Key, Value> next;
    public ListNode();                       // 꼬리표
    public ListNode(Key key, Value value);
}

// lru/DoublyLinkedList.java
public class DoublyLinkedList<Key, Value> implements Iterable<ListNode<Key, Value>> {
    public final ListNode<Key, Value> head;  // 꼬리표 — 키 · 값이 없다
    public final ListNode<Key, Value> tail;  // 꼬리표
    public DoublyLinkedList();
    public void linkLast(ListNode<Key, Value> node);   // 맨 뒤(tail 바로 앞)에 끼운다
    public void unlink(ListNode<Key, Value> node);     // 줄에서 빼낸다
    public ListNode<Key, Value> oldest();              // head.next, 비었으면 null
    public Iterator<ListNode<Key, Value>> iterator();  // 노드를 오래된 것부터
}

// lru/LruCache.java
public class LruCache<Key, Value> {
    public LruCache(int capacity);
    public int capacity();                   // 읽기만 — 아래 넷도 마찬가지
    public long hits();
    public long misses();
    public long evictions();
    public int size();                       // 지금 든 항목의 수
    public Value get(Key key);               // 값, 없으면 null
    public void put(Key key, Value value);
    public boolean containsKey(Key key);
    public Value remove(Key key);            // 지운 값, 없으면 null
    public List<Key> keysInOrder();          // 오래된 것부터 — 새 List
}

// lru/LruCacheProblems.java
public final class LruCacheProblems {
    public static <Key> double hitRatio(int capacity, List<Key> accesses);
    public static <Item> List<Item> deduplicateStream(int capacity, List<Item> stream);
}
```

`Iterator` · `List`는 `java.util`의 것이다.

## 요구사항

줄 — `lru/DoublyLinkedList.java`

1. `DoublyLinkedList`는 꼬리표 노드 `head` · `tail`을 양 끝에 둔다(`new ListNode<>()`). 빈 줄은 `head.next`가 `tail`, `tail.prev`가 `head`다. 꼬리표는 바뀌지 않는다.
2. `linkLast(node)`는 줄에 없는 `node`를 맨 뒤(`tail` 바로 앞)에 끼운다. `unlink(node)`는 줄에 있는 `node`를 빼내고, 빼낸 노드의 `prev` · `next`를 `null`로 놓는다. 둘 다 O(1)이다.
3. `oldest()`는 가장 오래된 노드(`head.next`)를, 줄이 비었으면 `null`을 돌려준다. 줄을 훑으면(`for (ListNode<Key, Value> node : 줄)`) 노드가 오래된 것부터 나오고 꼬리표는 나오지 않는다. 이터레이터는 `Iterator`의 약속을 지킨다 — 마지막 노드 뒤에서 `hasNext()`는 `false`이고, 그때 `next()`를 부르면 `NoSuchElementException`을 던진다.

캐시 — `lru/LruCache.java`

4. `new LruCache<Key, Value>(capacity)`는 `capacity`가 1보다 작으면 `IllegalArgumentException`을 던진다. `capacity()`는 바뀌지 않는다.
5. `get(key)`는 값을, 없으면 `null`을 돌려준다. 찾으면 그 키를 가장 최근으로 옮기고 `hits`를 하나 올린다. 못 찾으면 `misses`를 하나 올리고 순서는 그대로다.
6. `put(key, value)`는 세 경우로 갈린다.
   - 이미 있는 키 — 값을 바꾸고 가장 최근으로 옮긴다. 축출도 통계 변화도 없다.
   - 새 키, 자리 있음 — 가장 최근 자리에 넣는다.
   - 새 키, 꽉 참 — 가장 오래 안 쓴 것을 버리고(`evictions`를 하나 올린다) 넣는다. 용량만큼은 버리지 않고 담는다.
7. `value`가 `null`이면 `put`은 `NullPointerException`을 던지고 캐시는 그대로다 — 순서 · 크기 · 값 · 통계 모두(`get`의 `null`이 "없음"이기 때문이다). `0` · `""` · `false` · 빈 리스트는 값이다.
8. `containsKey(key)`는 있는지만 본다. 순서도 통계도 바꾸지 않는다.
9. `remove(key)`는 지운 값을, 없으면 `null`을 돌려준다. 축출이 아니므로 `evictions`를 세지 않는다. 통계도 바꾸지 않는다.
10. `keysInOrder()`는 키를 오래된 것부터 최근 것까지 담은 **새** `List`를 돌려준다 — 앞에서부터 곧 버려질 차례다. 돌려준 뒤의 연산이 그 `List`를 바꾸지 않고, 그 `List`를 고쳐도(`clear()` 등) 캐시는 그대로다(고칠 수 없는 `List`를 돌려주어도 된다). `size()`와 그 길이는 언제나 같다.
11. `get` · `put` · `containsKey` · `remove`와 축출은 O(1)이다(평균) — 시간 테스트가 꽉 찬 큰 캐시에서 `get`(있는 키 · 없는 키) · `put`(새 키와 축출 · 있는 키) · `containsKey` · `remove`(있는 키 · 없는 키)를 갈래마다 잰다. 맵의 값은 값이 아니라 노드이고, 순서는 `DoublyLinkedList`가 든다. 그래서 `LruCache`가 선언한 (static 이 아닌) 필드 가운데
    - `java.util.Map`인 것이 정확히 하나 — 키마다 그 키의 `ListNode`를 담는다(값을 담지 않는다),
    - `DoublyLinkedList`인 것이 정확히 하나 — 그 줄의 키 차례가 `keysInOrder()`와 같다,
    - `java.util.LinkedHashMap` · `java.util.LinkedHashSet`인 것은 없다.

    테스트(`LruCacheStructureTest`)가 리플렉션으로 이 필드들의 값을 열어 본다 — 작은 캐시에서도, 용량 200을 꽉 채운 큰 캐시에서도. 필드의 이름과 선언 타입(`Map` · `HashMap` 등)은 마음대로다. 맵과 줄은 `LruCache`가 **직접 선언한 필드**로 둔다 — 중첩 클래스 · 다른 객체 속에 넣으면 테스트가 보지 못해 실패한다.

캐시를 쓰는 쪽 — `lru/LruCacheProblems.java`

12. `hitRatio(capacity, accesses)`는 접근 순서 `accesses`를 용량 `capacity`의 `LruCache`에 흘렸을 때의 적중률(`hits ÷ 전체 접근 수`, 0.0~1.0)을 돌려준다. `get`이 `null`이면 `put`한다. `accesses`가 비었으면 `0.0`이다.
13. `deduplicateStream(capacity, stream)`은 최근에 **본** 서로 다른 항목 `capacity`개(용량 `capacity`의 `LruCache`) 안에 이미 있는 것을 버리고, 살아남은 것만 차례대로 새 `List`로 돌려준다. 다시 본 것은 버려지더라도 최근으로 갱신된다. 창은 스트림의 마지막 `capacity`칸이 아니다 — 용량 2에 `1, 2, 2, 2, 1`이면 마지막 1을 볼 때 마지막 두 칸은 `2, 2`지만, 서로 다른 최근 항목 둘은 `1, 2`라서 1을 버린다(`[1, 2]`). `stream`이 비었으면 빈 리스트다.

12 · 13의 "`LruCache`를 쓴다"는 테스트가 가르지 않는다. 지키는지는 스스로 본다.

## 제약

- 키는 `HashMap`의 키 규칙(`equals` · `hashCode`)으로 가른다 — 내용이 같은 다른 객체(`new String("a")` · 레코드)도 같은 키다. 키 · `accesses` · `stream` · 그 원소로 `null`은 오지 않는다. 값은 `null`이 아닌 아무 객체다.
- 용량은 1부터 5만까지, 테스트 하나의 연산 수는 15만까지다.
- 시간: 용량 5만의 캐시에서 두 테스트가 단계마다 따로 3초의 상한을 두고 잰다. (가) 빈 캐시를 `put` 5만 번으로 채우고 이어서 `get` · `put`(못 찾으면 넣고 버린다) 10만 번(채우기까지 합쳐 한 단계) → 있는 키를 다시 `put` 5만 번. (나) 빈 캐시를 `put` 5만 번으로 채우기 → 있는 키의 `containsKey` · `remove` · 다시 `put` 5만 바퀴 → 없는 키의 `containsKey` · `remove` 5만 바퀴. (다) 접근 10만 번(용량 1,000)의 `hitRatio` 한 번 — 3초 안. O(1) 풀이는 러너(CPU 하나)에서 테스트마다 0.5초 안쪽이고, CPU를 4분의 1로 줄여도 가장 느린 값이 (가) 1.29초 · (나) 1.30초 · (다) 0.61초였다(실측 세 번 · 다른 시험이 함께 돌던 PC — 테스트 하나가 시작해서 끝날 때까지의 시간이라 단계를 합친 값이다). 한 갈래라도 줄이나 리스트를 훑으면(`List.remove(Object)` · `indexOf` · 줄을 세어 크기 알기 · 맵에 없을 때 줄을 한 번 더 훑기 포함) 그 갈래를 부르는 단계가 상한 3초에 걸려 멈춘다.
- 테스트의 JVM은 C1 컴파일러만 쓰고(최적화가 약하다) 힙이 128MiB다. 힙을 다 쓰면 결과 없이 끝난다 — 아래 "Java에서 조심할 것".
- 표준 라이브러리의 `LinkedHashMap`(접근 순서 `accessOrder`)으로 줄을 대신하지 않는다. 그 한 줄이면 겉의 동작은 같아지지만 맵과 줄을 직접 엮는 것이 이 문제다 — 요구사항 11의 테스트가 가른다.
- JDK 21의 표준 라이브러리만 쓴다. 실행 때 네트워크가 없다.

## Java에서 조심할 것

- 실행은 러너가 한다 — 제출한 파일 위에 `tests/`를 덮은 한 폴더에서 `javac`가 `*.java` 전부를 컴파일하고, JUnit의 런처가 컴파일한 클래스를 훑어 테스트 클래스를 돌린다. 컴파일 오류가 하나라도 있으면 테스트를 돌리지 않고 "빌드 실패"로 끝나며, 결과에 컴파일러의 글(`error: ';' expected` 등)이 나온다. 공개 꼴의 시그니처를 바꾸면 테스트가 컴파일되지 않아 같은 일이 생긴다.
- 파일과 클래스는 패키지 `lru`에 둔다(첫 줄 `package lru;` · 폴더 `lru/`). 테스트도 같은 패키지에 있다.
- 파일을 더할 때 이름이 `Test`로 시작하거나 `Test` · `Tests`로 끝나지 않게 한다(`LruTest.java` · `TestHelper.java` 등). 런처가 그런 이름을 테스트 클래스로 줍기 때문에 러너가 제출을 받지 않는다. `module-info.java` · `META-INF` · `junit-platform.properties`도 두지 않는다. 보조 클래스는 `LruCache` 안의 `private` 중첩 클래스로 두는 것이 가장 쉽다.
- 줄에 고리가 생기면 `keysInOrder`가 끝없이 리스트를 늘리다 힙(128MiB)을 다 쓴다. JUnit은 `OutOfMemoryError`를 삼키지 않고 실행 전체를 멈추므로 결과가 남지 않고(`no_result`) 어느 테스트가 걸렸는지도 남지 않는다. 그런 결과가 나오면 `linkLast` · `unlink`의 링크 네 줄부터 본다. 줄 자체를 보는 `DoublyLinkedListTest`는 칸 수에 상한을 두고 훑어 고리를 실패로 알린다.
- `long / int`는 정수 나눗셈이다. `hits() / accesses.size()`는 적중률이 100%가 아닌 한 `0`이고, 그 `0`이 `double`로 바뀌어 `0.0`이 된다. 나누기 **전에** `double`로 바꾼다.

## 통과의 기준

컴파일을 지나고 `tests/`의 테스트가 전부 통과하면 된다. 테스트는 JUnit Jupiter이고 진입 명령은 러너의 것이다. 시간 상한은 컴파일을 포함해 30초다. 테스트마다 5초(시간 테스트는 10초)의 상한을 건다.

- `lru/DoublyLinkedListTest.java` — 빈 줄 · 하나 · 가운데 · 처음 · 끝에서 빼기, 떼어낸 노드의 손 놓기, 이터레이터의 끝. 줄을 앞뒤로 훑어 서로의 역순인지 본다.
- `lru/LruCacheTest.java` — 용량과 축출 · `get`의 순서 갱신 · `containsKey` · `put`의 세 경우 · `null`을 거절한 뒤 그대로인 캐시 · `remove` · 키의 규칙 · 새 `List`, 그리고 같은 연산을 느린 모형에도 흘려 연산마다 결과를 견주는 테스트(씨앗 고정).
- `lru/LruCacheStructureTest.java` — 요구사항 11의 필드(맵의 값이 줄의 노드인가 · 줄의 차례가 `keysInOrder`와 같은가 · `LinkedHashMap`이 없는가). 작은 캐시와 용량 200의 큰 캐시에서 본다.
- `lru/LruCacheProblemsTest.java` — 글의 손 추적 예 · 정수 나눗셈 · 순차 스캔 0% · 창의 크기 · 창이 서로 다른 항목인가(스트림의 마지막 칸이 아닌가).
- `lru/LruCacheSpeedTest.java` — 큰 캐시에서의 시간(`get` · `put`, `containsKey` · `remove`, 적중률). (가) · (나)는 채우기부터 단계마다 연산 1,000번마다 시간을 재어 상한을 넘는 자리에서 멈춘다. 적중률은 `hitRatio` 한 번을 통째로 잰 뒤에 상한과 견주므로, 느린 풀이면 끝까지(또는 테스트의 상한 10초까지) 돈 뒤에 실패한다.

## 글과의 연결

이 문제는 [10-lru-cache](../../2-summary.md)의 `LRUCache`(TODO)와 문제 1 · 3(`hitRatio` · `deduplicateStream`)을 옮긴 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다 — 글의 코드도 Java다. 글의 `LRUCache`는 줄을 캐시 안에 두지만, 여기서는 줄을 `DoublyLinkedList`로 떼어 따로 시험한다.

- 「구조」 맵의 값이 노드인 까닭, 꼬리표 두 개가 없애 주는 분기(정답 6 · 7번).
- 「동작 — 조회」 `get`은 읽기가 아니다 — 꺼내면서 맨 뒤로 옮긴다. `linkLast`는 `tail.prev`를 먼저 읽는다(정답 9번).
- 「동작 — 추가와 축출」 `put`의 세 갈래, 맵과 줄 양쪽에서 지우기, 넣기 전에 버리기(정답 8 · 11번).
- 「문제 1 · 3」 `hits`를 캐시에 맡기기와 정수 나눗셈, `containsKey`가 아니라 `get`(정답 1 · 3번).
- 「장애 시나리오와 대처」 1 · 2번 — 순차 스캔에서 0%, 용량 하나 차이의 절벽(정답 10번).
- `LinkedHashMap`의 `accessOrder`로 줄을 대신하는 것은 글의 `LinkedHashMapLRU`(정답 11번)다 — 직접 엮어 본 뒤에 견주어 본다.
