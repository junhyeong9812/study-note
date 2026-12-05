# LRU 캐시 — 맵과 줄을 겹쳐 엮기 (TypeScript)

해시맵(어디 있나)과 이중 연결 리스트(언제 썼나)를 겹쳐 찾기 · 넣기 · 버리기가 전부 O(1)인 LRU 캐시를 만든다.\
부품을 따로 만든다 — 줄(이중 연결 리스트)이 한 모듈, 그 줄을 쓰는 캐시가 한 모듈, 캐시를 쓰는 쪽(적중률 · 중복 제거)이 한 모듈이다.\
요점은 세 가지다. `get`은 읽기가 아니다. 축출은 맵과 줄 양쪽에서 한다. 용량만큼은 담긴다.\
[01-lru-cache](../01-lru-cache/problem.md)(Python)와 같은 문제를 TypeScript로 옮긴 것이다. 캐시는 키와 값의 타입을 받는 제네릭(`LruCache<Key, Value>`)이다.

## 만들 것

폴더 `lru/` 의 세 모듈을 채운다. 시작 폴더(`starter/`)에 뼈대가 있고, 공개 꼴의 타입은 이미 적혀 있다.

```text
lru/
  linked-list.ts   줄 — ListNode, DoublyLinkedList
  cache.ts         캐시 — LruCache (줄은 linked-list.ts 의 것을 쓴다)
  problems.ts      캐시를 쓰는 쪽 — hitRatio, deduplicateStream (캐시는 cache.ts 의 것을 쓴다)
```

공개 표면은 다음과 같다. 비공개 필드(`#`로 시작하거나 `private`)와 메서드는 마음대로 더해도 된다. 테스트는 공개 표면만 본다.\
공개 꼴의 타입 매개변수(`Key` · `Value` · `Item`)에는 제약(`extends`)을 달지 않는다 — 테스트가 제약 없는 `LruCache<Key, Value>`로 쓰므로(`function statistics<Key, Value>(cache: LruCache<Key, Value>)` 등), `Value extends {} | null`처럼 달면 타입 검사에서 걸린다(`TS2344`). `undefined`를 막는 것은 `put`의 실행 때 검사다(요구사항 7).

```typescript
// lru/linked-list.ts
export class ListNode<Key, Value> {          // 시작 폴더에 이미 있다
  key: Key | undefined;                      // 꼬리표에는 키 · 값이 없어서 undefined 를 품는다
  value: Value | undefined;
  prev: ListNode<Key, Value> | null;
  next: ListNode<Key, Value> | null;
  constructor(key?: Key, value?: Value);
}

export class DoublyLinkedList<Key, Value> {
  readonly head: ListNode<Key, Value>;       // 꼬리표(센티널) — 키 · 값이 없다
  readonly tail: ListNode<Key, Value>;       // 꼬리표(센티널)
  linkLast(node: ListNode<Key, Value>): void;  // 맨 뒤(tail 바로 앞)에 끼운다
  unlink(node: ListNode<Key, Value>): void;    // 줄에서 빼낸다
  oldest(): ListNode<Key, Value> | null;       // head.next, 비었으면 null
  [Symbol.iterator](): Generator<ListNode<Key, Value>, void, undefined>;  // 노드를 오래된 것부터
}

// lru/cache.ts
export class LruCache<Key, Value> {
  constructor(capacity: number);
  get capacity(): number;                    // 읽기만 — 아래 넷도 마찬가지
  get hits(): number;
  get misses(): number;
  get evictions(): number;
  get size(): number;                        // 지금 든 항목의 수
  get(key: Key): Value | undefined;          // 값, 없으면 undefined
  put(key: Key, value: Value): void;
  contains(key: Key): boolean;
  remove(key: Key): Value | undefined;       // 지운 값, 없으면 undefined
  keysInOrder(): Key[];                      // 오래된 것부터
}

// lru/problems.ts
export function hitRatio<Key>(capacity: number, accesses: readonly Key[]): number;
export function deduplicateStream<Item>(capacity: number, stream: readonly Item[]): Item[];
```

## 요구사항

줄 — `lru/linked-list.ts`

1. `DoublyLinkedList`는 꼬리표 노드 `head` · `tail`을 양 끝에 둔다. 빈 줄은 `head.next`가 `tail`, `tail.prev`가 `head`다. 꼬리표는 바뀌지 않는다.
2. `linkLast(node)`는 줄에 없는 `node`를 맨 뒤(`tail` 바로 앞)에 끼운다. `unlink(node)`는 줄에 있는 `node`를 빼내고, 빼낸 노드의 `prev` · `next`를 `null`로 놓는다. 둘 다 O(1)이다.
3. `oldest()`는 가장 오래된 노드(`head.next`)를, 줄이 비었으면 `null`을 돌려준다. 줄을 훑으면(`for (const node of 줄)`) 노드가 오래된 것부터 나오고 꼬리표는 나오지 않는다.

캐시 — `lru/cache.ts`

4. `new LruCache<Key, Value>(capacity)`는 `capacity`가 1 이상의 정수가 아니면(`0` · `-1` · `1.5` · `NaN`) `RangeError`를 던진다. `capacity`는 바뀌지 않는다.
5. `get(key)`는 값을, 없으면 `undefined`를 돌려준다. 찾으면 그 키를 가장 최근으로 옮기고 `hits`를 하나 올린다. 못 찾으면 `misses`를 하나 올리고 순서는 그대로다.
6. `put(key, value)`는 세 경우로 갈린다.
   - 이미 있는 키 — 값을 바꾸고 가장 최근으로 옮긴다. 축출도 통계 변화도 없다.
   - 새 키, 자리 있음 — 가장 최근 자리에 넣는다.
   - 새 키, 꽉 참 — 가장 오래 안 쓴 것을 버리고(`evictions`를 하나 올린다) 넣는다. 용량만큼은 버리지 않고 담는다.
7. `put`의 값 타입은 `Value`다 — `Value`가 `undefined`를 품지 않으면 `put(key, undefined)`는 타입 검사에서 막힌다(테스트가 `// @ts-expect-error`로 이것을 본다. 값 타입을 `Value | undefined`로 넓히면 그 줄이 쓸모없어져 타입 검사가 실패한다). `Value`에 제약을 달아 막지는 않는다(위 "공개 표면" — 테스트가 제약 없는 꼴로 쓴다). 타입 검사 없이 부르는 쪽을 위해 실행 중에도 막는다 — `value`가 `undefined`면 `TypeError`를 던지고 캐시는 그대로다(순서 · 크기 · 값 · 통계 모두). `null` · `0` · `""` · `false`는 값이다.
8. `contains(key)`는 있는지만 본다. 순서도 통계도 바꾸지 않는다.
9. `remove(key)`는 지운 값을, 없으면 `undefined`를 돌려준다. 축출이 아니므로 `evictions`를 세지 않는다.
10. `keysInOrder()`는 키를 오래된 것부터 최근 것까지 돌려준다 — 앞에서부터 곧 버려질 차례다. `size`와 그 길이는 언제나 같다.
11. `get` · `put` · `contains` · `remove`와 축출은 O(1)이다(평균) — 넷 모두 시간 테스트가 꽉 찬 큰 캐시에서 잰다. 맵의 값은 값이 아니라 노드이고, 순서는 `DoublyLinkedList`가 든다.

캐시를 쓰는 쪽 — `lru/problems.ts`

12. `hitRatio(capacity, accesses)`는 접근 순서 `accesses`를 용량 `capacity`의 `LruCache`에 흘렸을 때의 적중률(`hits ÷ 전체 접근 수`, 0~1)을 돌려준다. `get`이 `undefined`면 `put`한다. `accesses`가 비었으면 `0`이다.
13. `deduplicateStream(capacity, stream)`은 최근에 **본** `capacity`개 안에 이미 있는 것을 버리고, 살아남은 것만 차례대로 돌려준다. 다시 본 것은 최근으로 갱신된다. `stream`이 비었으면 빈 배열이다.

요구사항 11의 "순서는 `DoublyLinkedList`가 든다"와 12 · 13의 "`LruCache`를 쓴다"는 테스트가 가르지 않는다. 지키는지는 스스로 본다.

## 제약

- 키는 `Map`의 키 규칙(SameValueZero)으로 가른다 — `1`과 `"1"`은 다른 키이고, 객체는 같은 참조여야 같은 키다. 값은 `undefined`가 아닌 아무 값이다.
- 용량은 1부터 20만까지, 테스트 하나의 연산 수는 60만까지다.
- 시간: 용량 20만의 캐시에서 세 가지를 잰다. (가) 빈 캐시를 `put` 20만 번으로 채우고 이어서 `get` · `put` 20만 번 — 채우기까지 합쳐 5초 안. (나) 꽉 찬 캐시에서 `contains` · `remove` · 다시 `put` 5만 바퀴 — 채우기는 빼고 5초 안. (다) 접근 20만 번의 `hitRatio` 한 번 — 5초 안. O(1) 풀이는 러너(CPU 하나)에서 테스트마다 0.5초 안쪽이고, CPU를 4분의 1로 줄여도 가장 느린 값이 (가) 1.8초 · (나) 1.2초 · 적중률 0.5초였다(실측 10번 — 테스트 하나가 시작해서 끝날 때까지의 시간이라 (가)는 채우기를 포함한다). 연산마다 줄이나 배열을 훑으면(`indexOf` · `splice` · `findIndex` 포함) 넘는다.
- 내장 `Map`은 키를 넣은 차례를 기억한다. 그래서 키를 지웠다 다시 넣어 맨 뒤로 보내고 `keys().next()`로 맨 앞을 꺼내면 줄 없이도 LRU가 된다. 이 지름길을 쓰지 않는다. `Map`은 "키 → 노드"를 찾는 데에만 쓰고, 순서는 직접 만든 줄이 든다. 맵과 줄을 직접 엮는 것이 이 문제다. 테스트는 이것을 따로 가르지 않는다 — 다만 실측에서 이 지름길은 시간 테스트 (가)에 상한 5초 가운데 4.5초가 걸렸고(CPU 하나), CPU를 4분의 1로 줄이자 상한을 넘었다. 기계에 따라 통과하기도 걸리기도 하므로 통과를 근거로 삼지 않는다.
- 의존성(npm 패키지)은 쓸 수 없다. 실행 때 네트워크가 없다.

## TypeScript에서 조심할 것

- 코드는 Node가 타입만 지우고 그대로 돌린다(컴파일해서 다른 코드로 바꾸지 않는다). 그래서 **지울 수 있는 문법만** 쓴다. `enum` · `namespace` · 생성자의 매개변수 속성(`constructor(private size: number)`)은 쓸 수 없다 — 필드를 따로 적고 생성자에서 넣는다. `private` · `readonly` 같은 수식어와 타입 표기는 괜찮다.
- `import`의 경로에는 `.ts` 확장자까지 쓴다 — `import { LruCache } from "./cache.ts";`. 타입만 가져올 때는 `import type { ListNode } from "./linked-list.ts";`로 쓴다(값으로도 쓰면 그냥 `import`).
- 테스트 전에 러너가 타입 검사(`tsc` — `strict`)를 돈다. 타입 오류가 하나라도 있으면 테스트를 돌리지 않고 "빌드 실패"로 끝나며, 결과에 컴파일러의 글(`TS2322` 등)이 나온다. 테스트 파일은 변수에 공개 꼴의 타입을 적어 두었다(`const keys: number[] = cache.keysInOrder()` 등) — 공개 꼴의 타입을 바꾸면 거기서 걸린다. 타입 검사의 설정은 러너의 것이라 문제가 바꾸지 못한다.
- 줄에 고리가 생기면 훑기(`keysInOrder` · `for...of`)가 끝나지 않는다. Node의 테스트는 도는 코드를 중간에 멈추지 못해서, 그 테스트 파일의 Node가 메모리를 다 써서 죽거나(실측: `SIGABRT`) 실행 전체가 시간 상한에 걸린다. 그러면 그 파일의 테스트 이름이 결과에서 빠져 실패가 아니라 "미완료"(`missing_tests`)로 끝나고, 어느 테스트가 걸렸는지는 남지 않는다. 그런 결과가 나오면 `linkLast` · `unlink`의 링크 네 줄부터 본다.
- 파일을 더할 때 이름에 `test`를 넣지 않는다(`lru-test.ts` · `test-helpers.ts` 등). Node가 그런 이름을 테스트 파일로 줍기 때문에 러너가 제출을 받지 않는다. `package.json` · `tsconfig.json`도 두지 않는다.

## 통과의 기준

타입 검사를 지나고 `tests/`의 테스트가 전부 통과하면 된다. 실행은 Node 내장 테스트(`node --test`)이고 진입 명령은 러너의 것이다. 시간 상한은 30초다.

- `linked-list.test.ts` — 빈 줄 · 하나 · 가운데 · 처음 · 끝에서 빼기, 떼어낸 노드의 손 놓기. 줄을 앞뒤로 훑어 서로의 역순인지 본다.
- `lru-cache.test.ts` — 용량과 축출 · `get`의 순서 갱신 · `contains` · `put`의 세 경우 · `undefined`를 거절한 뒤 그대로인 캐시 · `remove` · 키의 규칙, 그리고 같은 연산을 느린 모형에도 흘려 연산마다 결과를 견주는 테스트(씨앗 고정).
- `cache-problems.test.ts` — 글의 손 추적 예 · 정수로 자르지 않기 · 순차 스캔 0% · 창의 크기.
- `speed.test.ts` — 큰 캐시에서의 시간(`get` · `put`, `contains` · `remove`, 적중률). (가) · (나)는 연산 1,000번마다 시간을 재어 상한을 넘는 자리에서 멈춘다. 적중률은 `hitRatio` 한 번을 통째로 잰 뒤에 상한과 견주므로, 느린 풀이면 끝까지 돈 뒤에 실패한다.
- `seeded-random.ts` — 테스트가 쓰는 씨앗 고정 난수(테스트 파일이 아니다).

타입 검사가 지키는 것은 테스트가 보는 공개 꼴의 타입까지다. 풀이 안쪽에서 `as` · `!`로 타입을 좁히는 것은 테스트가 가르지 않는다 — 어디서 왜 좁히는지는 스스로 본다(꼬리표 때문에 `key`가 `Key | undefined`인 것을 `keysInOrder`에서 어떻게 다룰지가 그 자리다).

## 글과의 연결

이 문제는 [10-lru-cache](../../2-summary.md)의 `LRUCache`(TODO 1~6)와 문제 1 · 3(`hitRatio` · `deduplicateStream`)을 TypeScript로 옮긴 것이다. 정답은 [3-answer.md](../../3-answer.md)에 있다(코드는 Java다).

- 「구조」 맵의 값이 노드인 까닭, 꼬리표 두 개가 없애 주는 분기(정답 6 · 7번).
- 「동작 — 조회」 `get`은 읽기가 아니다 — 꺼내면서 맨 뒤로 옮긴다. `linkLast`는 `tail.prev`를 먼저 읽는다(정답 9번).
- 「동작 — 추가와 축출」 `put`의 세 갈래, 맵과 줄 양쪽에서 지우기, 넣기 전에 버리기(정답 8 · 11번).
- 「문제 1 · 3」 `hits`를 캐시에 맡기기와 정수 나눗셈, `contains`가 아니라 `get`(정답 1 · 3번). TypeScript의 `/`는 늘 실수 나눗셈이라 Java의 함정은 없지만, `Math.floor` · `| 0`을 씌우면 같은 일이 생긴다.
- 「장애 시나리오와 대처」 1 · 2번 — 순차 스캔에서 0%, 용량 하나 차이의 절벽(정답 10번).
- 내장 `Map`의 삽입 차례로 줄을 대신하는 것은 정답 11번의 `LinkedHashMapLRU`와 같은 자리다 — 직접 엮어 본 뒤에 견주어 본다.
