/**
 * 캐시(lru/cache.ts) — get 은 읽기가 아니다 · 축출은 맵과 줄 양쪽에서 · 용량만큼은 담긴다.
 *
 * 맨 아래 비교 테스트는 같은 연산을 느리지만 뻔한 모형(SlowModel)에도 흘려 매번 결과를 견준다.
 * 변수에 적은 타입(LruCache<number, string> 등)은 공개 꼴의 선언 타입을 본다 — 어긋나면 타입 검사에서 멈춘다.
 */

import { describe, test } from "node:test";
import assert from "node:assert/strict";

import { LruCache } from "./lru/cache.ts";
import { SeededRandom } from "./seeded-random.ts";

function filled<Key>(capacity: number, ...keys: Key[]): LruCache<Key, string> {
  const cache = new LruCache<Key, string>(capacity);
  for (const key of keys) {
    cache.put(key, `value-${String(key)}`);
  }
  return cache;
}

function statistics<Key, Value>(cache: LruCache<Key, Value>): [number, number, number] {
  return [cache.hits, cache.misses, cache.evictions];
}

describe("construction", () => {
  for (const capacity of [0, -1, 1.5, Number.NaN]) {
    test(`capacity ${capacity} is rejected`, () => {
      assert.throws(() => new LruCache<number, string>(capacity), RangeError, "용량은 1 이상의 정수다 — 아니면 RangeError");
    });
  }

  test("new cache is empty", () => {
    const cache: LruCache<number, string> = new LruCache(3);
    const capacity: number = cache.capacity;
    const size: number = cache.size;
    const keys: number[] = cache.keysInOrder();
    assert.equal(capacity, 3);
    assert.equal(size, 0);
    assert.deepEqual(keys, []);
    assert.deepEqual(statistics(cache), [0, 0, 0], "새 캐시의 hits · misses · evictions 는 0 이다");
  });
});

describe("capacity and eviction", () => {
  test("fills exactly to capacity before evicting", () => {
    // 용량 3 에 셋을 넣었을 때 벌써 하나를 버리면(부등호 하나 차이) 용량 3 짜리가 2 개만 담는다.
    const cache = filled(3, 1, 2, 3);
    assert.equal(cache.size, 3, "용량만큼은 담겨야 한다");
    assert.equal(cache.evictions, 0, "자리가 있었는데 버렸다");
    assert.deepEqual(cache.keysInOrder(), [1, 2, 3]);
  });

  test("putting a new key into a full cache evicts the oldest", () => {
    const cache = filled(3, 1, 2, 3);
    cache.put(4, "value-4");
    assert.deepEqual(cache.keysInOrder(), [2, 3, 4], "가장 오래 안 쓴 1 이 버려져야 한다");
    assert.equal(cache.size, 3);
    assert.equal(cache.evictions, 1);
    assert.equal(cache.get(1), undefined, "버린 키를 get 하면 없어야 한다");
  });

  test("capacity one keeps only the last key", () => {
    const cache = filled(1, "a", "b", "c");
    assert.deepEqual(cache.keysInOrder(), ["c"]);
    assert.equal(cache.evictions, 2);
  });

  test("eviction removes the key from both index and order", () => {
    // 줄에서만 떼면 맵에 유령이 남고(contains 가 참, 영영 축출되지 않음),
    // 맵에서만 지우면 keysInOrder 가 size 보다 길어진다. 매 put 마다 둘을 견준다.
    const cache = new LruCache<number, string>(3);
    for (let key = 0; key < 100; key += 1) {
      cache.put(key, `value-${key}`);
      assert.equal(cache.size, cache.keysInOrder().length, `size 와 줄 길이가 어긋났다 (key=${key})`);
      assert.ok(cache.size <= 3, `용량 3 을 넘었다: ${cache.size} (key=${key})`);
      if (key >= 3) {
        assert.equal(cache.contains(key - 3), false, `버린 키 ${key - 3} 가 아직 있다고 한다`);
      }
    }
    assert.deepEqual(cache.keysInOrder(), [97, 98, 99]);
    assert.equal(cache.evictions, 97);
  });
});

describe("get is not a read", () => {
  test("get moves the key to most recent", () => {
    const cache = filled(3, 1, 2, 3);
    const value: string | undefined = cache.get(1);
    assert.equal(value, "value-1");
    assert.deepEqual(cache.keysInOrder(), [2, 3, 1], "get 한 키가 맨 뒤(가장 최근)로 가지 않았다");
  });

  test("get decides who is evicted next", () => {
    const cache = filled(3, 1, 2, 3);
    cache.get(1);
    cache.put(4, "value-4");
    const kept: boolean = cache.contains(1);
    assert.equal(kept, true, "방금 get 한 1 이 버려졌다 — get 이 순서를 갱신하지 않는다");
    assert.equal(cache.contains(2), false, "가장 오래 안 쓴 것은 2 였다");
  });

  test("get of a missing key returns undefined and changes nothing but misses", () => {
    const cache = filled(3, 1, 2);
    assert.equal(cache.get(9), undefined);
    assert.deepEqual(cache.keysInOrder(), [1, 2], "없는 키의 get 이 순서를 바꿨다");
    assert.deepEqual(statistics(cache), [0, 1, 0]);
  });

  test("hits and misses count every get", () => {
    const cache = filled(2, "a", "b");
    for (const key of ["a", "x", "b", "a", "y", "y"]) {
      cache.get(key);
    }
    assert.equal(cache.hits, 3, "a · b · a 세 번 찾았다");
    assert.equal(cache.misses, 3, "x · y · y 세 번 못 찾았다");
  });

  test("falsy values and null are still hits", () => {
    // 0 · "" · false · null 도 값이다. "없음"은 undefined 하나뿐이다.
    const cache = new LruCache<string, number | string | boolean | null>(4);
    cache.put("zero", 0);
    cache.put("empty", "");
    cache.put("false", false);
    cache.put("null", null);
    assert.equal(cache.get("zero"), 0);
    assert.equal(cache.get("empty"), "");
    assert.equal(cache.get("false"), false);
    assert.equal(cache.get("null"), null);
    assert.equal(cache.hits, 4, "거짓 같은 값을 '없음'으로 셌다");
    assert.equal(cache.misses, 0);
  });
});

describe("contains only looks", () => {
  test("contains changes neither order nor statistics", () => {
    const cache = filled(3, 1, 2, 3);
    assert.ok(cache.contains(1) && !cache.contains(9));
    assert.deepEqual(cache.keysInOrder(), [1, 2, 3], "contains 가 순서를 바꿨다 — 봤다고 썼다고 치지 않는다");
    assert.deepEqual(statistics(cache), [0, 0, 0], "contains 가 통계를 바꿨다");
  });
});

describe("put has three cases", () => {
  test("put of an existing key replaces the value and moves it to most recent", () => {
    const cache = filled(3, 1, 2, 3);
    cache.put(1, "new");
    assert.deepEqual(cache.keysInOrder(), [2, 3, 1], "이미 있는 키를 put 하면 맨 뒤로 가야 한다");
    assert.equal(cache.size, 3, "이미 있는 키를 put 했는데 항목 수가 바뀌었다");
    assert.equal(cache.evictions, 0, "이미 있는 키를 put 했는데 무언가를 버렸다");
    assert.equal(cache.get(1), "new", "값이 바뀌지 않았다");
  });

  test("put of an existing key into a full cache does not evict", () => {
    const cache = filled(2, 1, 2);
    cache.put(1, "again");
    assert.deepEqual(cache.keysInOrder(), [2, 1]);
    assert.equal(cache.evictions, 0);
  });

  const undefinedCases: [string, number, number[], number][] = [
    ["full cache new key", 3, [1, 2, 3], 4],
    ["full cache existing key", 3, [1, 2, 3], 1],
    ["cache with room", 3, [1, 2], 9],
  ];
  for (const [label, capacity, keys, key] of undefinedCases) {
    test(`put of undefined is rejected and leaves the cache unchanged (${label})`, () => {
      // 던지기 전에 축출 · 이동 · 통계를 이미 바꿨다면 예외가 나도 캐시는 망가진 채다. 검사는 바꾸기 전에 한다.
      const cache: LruCache<number | string, string> = filled<number | string>(capacity, ...keys);
      cache.get(keys.at(-1)!); // 맨 뒤의 키를 쓴다 — 있는 키(1)는 가장 오래된 자리에 남아, 옮겨지면 순서가 바뀐다
      cache.get("missing");
      const before = [cache.keysInOrder(), cache.size, statistics(cache)];
      assert.throws(
        // @ts-expect-error — 값의 타입이 string 이면 undefined 는 타입 검사가 막는다(put 의 값 타입이 undefined 를 받으면 이 줄이 오류가 된다).
        // 타입 검사 없이 부르는 쪽(JavaScript)을 위해 실행 중의 검사도 따로 본다.
        () => cache.put(key, undefined),
        TypeError,
        "undefined 값은 TypeError 로 거절한다",
      );
      const after = [cache.keysInOrder(), cache.size, statistics(cache)];
      assert.deepEqual(after, before, `put(${key}, undefined) 이 던지기 전에 (순서, 크기, 통계) 를 바꿨다`);
      for (const existing of keys) {
        assert.equal(cache.contains(existing), true, `있던 키 ${existing} 가 사라졌다`);
      }
      for (const existing of keys) {
        assert.equal(cache.get(existing), `value-${existing}`, `키 ${existing} 의 값이 바뀌었다`);
      }
    });
  }
});

describe("remove is not an eviction", () => {
  test("remove deletes from both sides and is not an eviction", () => {
    const cache = filled(3, 1, 2, 3);
    const removed: string | undefined = cache.remove(2);
    assert.equal(removed, "value-2");
    assert.deepEqual(cache.keysInOrder(), [1, 3]);
    assert.equal(cache.size, 2);
    assert.equal(cache.contains(2), false);
    assert.equal(cache.evictions, 0, "사용자가 지운 것을 축출로 셌다");
  });

  test("remove of a missing key returns undefined", () => {
    const cache = filled(2, 1);
    assert.equal(cache.remove(9), undefined);
    assert.deepEqual(cache.keysInOrder(), [1]);
  });

  test("remove frees a slot", () => {
    const cache = filled(2, 1, 2);
    cache.remove(1);
    cache.put(3, "value-3");
    assert.deepEqual(cache.keysInOrder(), [2, 3], "자리가 비었는데 버렸다");
    assert.equal(cache.evictions, 0);
  });
});

describe("keys", () => {
  test("keys follow the Map rules", () => {
    // 키는 Map 의 규칙(SameValueZero)으로 가른다 — 1 과 "1" 은 다른 키, 객체는 같은 참조여야 같은 키다.
    const user = { id: 7 };
    const cache = new LruCache<number | string | { id: number }, string>(3);
    cache.put(1, "number");
    cache.put("1", "string");
    cache.put(user, "profile");
    assert.equal(cache.size, 3, "1 과 \"1\" 을 같은 키로 봤다");
    assert.equal(cache.get(user), "profile");
    assert.equal(cache.get({ id: 7 }), undefined, "모양만 같은 다른 객체를 같은 키로 봤다");
    assert.deepEqual(cache.keysInOrder(), [1, "1", user]);
  });
});

/** 같은 계약을 배열 하나로 뻔하게 — 느리지만(O(n)) 틀리기 어려운 모형. */
class SlowModel<Key, Value> {
  readonly capacity: number;
  readonly entries: [Key, Value][] = []; // [키, 값] — 앞이 가장 오래된 것
  hits = 0;
  misses = 0;
  evictions = 0;

  constructor(capacity: number) {
    this.capacity = capacity;
  }

  position(key: Key): number | undefined {
    const position = this.entries.findIndex(([entryKey]) => entryKey === key);
    return position === -1 ? undefined : position;
  }

  get(key: Key): Value | undefined {
    const position = this.position(key);
    if (position === undefined) {
      this.misses += 1;
      return undefined;
    }
    this.hits += 1;
    const [entry] = this.entries.splice(position, 1);
    this.entries.push(entry!);
    return entry![1];
  }

  put(key: Key, value: Value): void {
    const position = this.position(key);
    if (position !== undefined) {
      this.entries.splice(position, 1);
    } else if (this.entries.length === this.capacity) {
      this.entries.shift();
      this.evictions += 1;
    }
    this.entries.push([key, value]);
  }

  remove(key: Key): Value | undefined {
    const position = this.position(key);
    return position === undefined ? undefined : this.entries.splice(position, 1)[0]![1];
  }

  keysInOrder(): Key[] {
    return this.entries.map(([key]) => key);
  }
}

describe("slow model", () => {
  for (const capacity of [1, 2, 3, 5]) {
    test(`matches the slow model operation by operation (capacity ${capacity})`, () => {
      const generator = new SeededRandom(20261128 + capacity); // 씨앗을 고정한다 — 실패가 매번 같은 곳에서 난다
      const cache = new LruCache<number, number>(capacity);
      const model = new SlowModel<number, number>(capacity);
      const operations = ["get", "get", "put", "put", "remove", "contains"] as const;
      for (let step = 0; step < 3000; step += 1) {
        const operation = generator.choice(operations);
        const key = generator.below(8);
        const where = `(용량 ${capacity}, ${step}번째 연산 ${operation}(${key}))`;
        if (operation === "get") {
          assert.equal(cache.get(key), model.get(key), `get 의 값이 다르다 ${where}`);
        } else if (operation === "put") {
          cache.put(key, step);
          model.put(key, step);
        } else if (operation === "remove") {
          assert.equal(cache.remove(key), model.remove(key), `remove 의 값이 다르다 ${where}`);
        } else {
          assert.equal(cache.contains(key), model.position(key) !== undefined, `contains 가 다르다 ${where}`);
        }
        assert.deepEqual(cache.keysInOrder(), model.keysInOrder(), `순서가 다르다 ${where}`);
        assert.equal(cache.size, model.entries.length, `size 가 다르다 ${where}`);
        assert.deepEqual(statistics(cache), [model.hits, model.misses, model.evictions],
          `[hits, misses, evictions] 가 다르다 ${where}`);
      }
    });
  }
});
