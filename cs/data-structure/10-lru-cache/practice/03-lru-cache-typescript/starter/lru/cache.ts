/** LRU 캐시 — "어디 있나"(맵)와 "언제 썼나"(줄)를 겹쳐 찾기 · 넣기 · 버리기를 전부 O(1) 로 만든다. */

import { DoublyLinkedList, ListNode } from "./linked-list.ts";

/**
 * 용량이 정해진 캐시. 꽉 차면 가장 오래 안 쓴 것을 버린다(축출).
 *
 * 줄은 lru/linked-list.ts 의 DoublyLinkedList 를 쓴다. 필드는 마음대로 더한다(# 로 시작하는 비공개 필드를 권한다).
 */
export class LruCache<Key, Value> {
  /** capacity 가 1 이상의 정수가 아니면 RangeError. */
  constructor(capacity: number) {
    throw new Error("아직 만들지 않았다");
  }

  /** 만들 때 정한 용량. 바뀌지 않는다. */
  get capacity(): number {
    throw new Error("아직 만들지 않았다");
  }

  /** get 이 값을 찾은 횟수. */
  get hits(): number {
    throw new Error("아직 만들지 않았다");
  }

  /** get 이 값을 못 찾은 횟수. */
  get misses(): number {
    throw new Error("아직 만들지 않았다");
  }

  /** 자리를 만들려고 캐시가 스스로 버린 횟수. remove 로 지운 것은 세지 않는다. */
  get evictions(): number {
    throw new Error("아직 만들지 않았다");
  }

  /** 지금 든 항목의 수. */
  get size(): number {
    throw new Error("아직 만들지 않았다");
  }

  /**
   * key 의 값. 없으면 undefined.
   *
   * 읽기가 아니다 — 찾으면 그 키를 "가장 최근"으로 옮기고, 찾든 못 찾든 통계를 센다.
   */
  get(key: Key): Value | undefined {
    throw new Error("아직 만들지 않았다");
  }

  /**
   * key 에 value 를 넣는다. 이미 있으면 값을 바꾸고 "가장 최근"으로 옮긴다.
   *
   * 새 키인데 꽉 찼으면 가장 오래 안 쓴 것을 먼저 버리고 넣는다. value 가 undefined 면 TypeError.
   */
  put(key: Key, value: Value): void {
    throw new Error("아직 만들지 않았다");
  }

  /** key 가 있는가. 순서도 통계도 바꾸지 않는다. */
  contains(key: Key): boolean {
    throw new Error("아직 만들지 않았다");
  }

  /** key 를 지우고 그 값을 돌려준다. 없으면 undefined. 축출이 아니므로 evictions 를 세지 않는다. */
  remove(key: Key): Value | undefined {
    throw new Error("아직 만들지 않았다");
  }

  /** 키를 오래된 것부터 최근 것까지 — 앞에서부터 곧 버려질 차례다. */
  keysInOrder(): Key[] {
    throw new Error("아직 만들지 않았다");
  }
}
