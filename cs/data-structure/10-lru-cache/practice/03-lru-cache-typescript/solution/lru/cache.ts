/** LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다. */

import { DoublyLinkedList, ListNode } from "./linked-list.ts";

/**
 * 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
 *
 * 맵의 값은 값(value)이 아니라 노드다 — 키로 노드를 O(1) 에 쥐면 줄에서 빼고 끼우는 것도 O(1) 이다.
 * 불변식: 맵에 있는 키의 집합과 줄에 있는 키의 집합이 정확히 같다.
 */
export class LruCache<Key, Value> {
  readonly #capacity: number;
  readonly #index = new Map<Key, ListNode<Key, Value>>();
  readonly #order = new DoublyLinkedList<Key, Value>();
  #hits = 0;
  #misses = 0;
  #evictions = 0;

  constructor(capacity: number) {
    if (!Number.isInteger(capacity) || capacity < 1) {
      throw new RangeError(`용량은 1 이상의 정수여야 한다: ${capacity}`);
    }
    this.#capacity = capacity;
  }

  /** 만들 때 정한 용량. 바뀌지 않는다. */
  get capacity(): number {
    return this.#capacity;
  }

  /** get 이 값을 찾은 횟수. */
  get hits(): number {
    return this.#hits;
  }

  /** get 이 값을 못 찾은 횟수. */
  get misses(): number {
    return this.#misses;
  }

  /** 자리를 만들려고 캐시가 스스로 버린 횟수. remove 로 지운 것은 세지 않는다. */
  get evictions(): number {
    return this.#evictions;
  }

  /** 지금 든 항목의 수. */
  get size(): number {
    return this.#index.size;
  }

  /**
   * key 의 값. 없으면 undefined.
   *
   * 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다.
   */
  get(key: Key): Value | undefined {
    const node = this.#index.get(key);
    if (node === undefined) {
      this.#misses += 1;
      return undefined;
    }
    this.#hits += 1;
    // LRU 의 정의가 "최근에 쓴 것을 남긴다"이므로, 썼다는 것을 줄의 자리로 기록한다.
    this.#order.unlink(node);
    this.#order.linkLast(node);
    return node.value;
  }

  /**
   * key 에 value 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
   *
   * 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 먼저 버리고 넣는다.
   * value 의 타입이 undefined 를 막지만, 타입 검사 없이 부르는 쪽(JavaScript)을 위해 실행 중에도 TypeError 로 막는다.
   */
  put(key: Key, value: Value): void {
    if (value === undefined) {
      // get 이 undefined 로 "없음"을 말하므로, undefined 값을 받으면 있는 것과 없는 것을 가를 수 없다.
      throw new TypeError("값으로 undefined 를 넣을 수 없다 — get 의 undefined 는 '없음'이다");
    }
    const existing = this.#index.get(key);
    if (existing !== undefined) {
      // 경우 1 — 있는 키: 값만 바꾸고 맨 뒤로. 축출도 통계 변화도 없다.
      existing.value = value;
      this.#order.unlink(existing);
      this.#order.linkLast(existing);
      return;
    }
    if (this.#index.size === this.#capacity) {
      // 경우 3 — 새 키, 꽉 참: 넣기 "전에" 버린다(넣고 나서 버리면 한순간 용량 + 1 개가 된다).
      // 넣기 전에 세므로 === 가 맞다. 넣은 뒤에 세는 쪽이라면 > 가 맞다 — 세는 시점이 부호를 정한다.
      this.#evictOldest();
    }
    // 경우 2 — 새 키, 자리 있음: 노드를 만들어 맵과 줄 양쪽에 넣는다.
    const node = new ListNode(key, value);
    this.#index.set(key, node);
    this.#order.linkLast(node);
  }

  /** key 가 있는가. 순서도 통계도 바꾸지 않는다 — 봤다고 "썼다"고 치지 않는다. */
  contains(key: Key): boolean {
    return this.#index.has(key);
  }

  /** key 를 지우고 그 값을 돌려준다. 없으면 undefined. 축출이 아니므로 evictions 를 세지 않는다. */
  remove(key: Key): Value | undefined {
    const node = this.#index.get(key);
    if (node === undefined) {
      return undefined;
    }
    this.#index.delete(key);
    this.#order.unlink(node);
    return node.value;
  }

  /** 키를 오래된 것부터 최근 것까지 — 앞에서부터 곧 버려질 차례다. */
  keysInOrder(): Key[] {
    const keys: Key[] = [];
    for (const node of this.#order) {
      // 줄을 훑으면 꼬리표가 나오지 않으므로 키가 늘 있다 — 꼬리표 때문에 넓힌 타입을 여기서 좁힌다.
      keys.push(node.key as Key);
    }
    return keys;
  }

  #evictOldest(): void {
    const oldest = this.#order.oldest();
    if (oldest === null) {
      // 용량이 1 이상이라 꽉 찬 캐시의 줄은 비지 않는다. 비었다면 맵과 줄이 이미 어긋난 것이라 조용히 넘기지 않는다.
      throw new Error("꽉 찬 캐시의 줄이 비었다 — 맵과 줄이 어긋났다");
    }
    // 맵과 줄 양쪽에서 지운다. 줄에서만 떼면 맵에 유령이 남아 영영 축출되지 않고,
    // 맵에서만 지우면 다음 축출이 빈 방을 치우고 끝나 용량을 넘는다. 어느 쪽도 예외 없이 조용히 어긋난다.
    this.#index.delete(oldest.key as Key);
    this.#order.unlink(oldest);
    this.#evictions += 1;
  }
}
