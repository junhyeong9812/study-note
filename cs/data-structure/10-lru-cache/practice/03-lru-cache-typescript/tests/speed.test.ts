/**
 * get · put · 축출이 O(1) 인가 — 큰 캐시에 많은 연산을 시간 상한 안에.
 *
 * O(1) 풀이는 상한의 몇십 분의 일 안에 끝난다. 상한은 느린 기계에서도 흔들리지 않게 넉넉히 둔다.
 * 한 연산이라도 항목 수에 비례하면(줄을 훑어 키를 찾기 · 배열에서 지우기 · 가장 오래된 것을 전부 훑어 고르기)
 * 20만 개에서 연산마다 수만 칸을 보게 되어 상한을 넘는다. 넘는 순간 멈추므로 테스트가 끝없이 돌지 않는다.
 * (Node 의 테스트별 timeout 은 동기 코드를 멈추지 못한다 — 그래서 연산 사이사이에 스스로 시간을 잰다.)
 */

import { describe, test } from "node:test";
import assert from "node:assert/strict";
import { performance } from "node:perf_hooks";

import { LruCache } from "./lru/cache.ts";
import { hitRatio } from "./lru/problems.ts";
import { SeededRandom } from "./seeded-random.ts";

const CAPACITY = 200_000;
const OPERATIONS = 200_000;
const BUDGET_SECONDS = 5;
const CHECK_EVERY = 1_000;
const REMOVE_ROUNDS = 50_000; // 한 바퀴 = contains · remove · put 세 연산

/** 상한을 넘으면 그 자리에서 실패시킨다. */
class Stopwatch {
  readonly what: string;
  readonly started: number;

  constructor(what: string) {
    this.what = what;
    this.started = performance.now();
  }

  check(done: number): void {
    const elapsed = (performance.now() - this.started) / 1000;
    assert.ok(elapsed <= BUDGET_SECONDS,
      `${this.what}: ${done}번째 연산에서 이미 ${elapsed.toFixed(1)}초 — 상한 ${BUDGET_SECONDS}초. ` +
      "항목 수에 비례하는 연산이 섞였다(O(1) 이 아니다)");
  }
}

describe("speed", () => {
  test("get and put on a full cache stay constant time", () => {
    const generator = new SeededRandom(20261128); // 씨앗을 고정한다
    const cache = new LruCache<number, number>(CAPACITY);
    const stopwatch = new Stopwatch(`용량 ${CAPACITY} 캐시에 put · get ${OPERATIONS}번`);
    for (let key = 0; key < CAPACITY; key += 1) {
      cache.put(key, key);
      if (key % CHECK_EVERY === 0) {
        stopwatch.check(key);
      }
    }
    for (let step = 0; step < OPERATIONS; step += 1) {
      const key = generator.below(2 * CAPACITY); // 절반쯤은 적중, 절반쯤은 미스 뒤 축출
      if (cache.get(key) === undefined) {
        cache.put(key, key);
      }
      if (step % CHECK_EVERY === 0) {
        stopwatch.check(step);
      }
    }
    stopwatch.check(OPERATIONS);
    assert.equal(cache.size, CAPACITY);
    assert.equal(cache.hits + cache.misses, OPERATIONS);
    assert.equal(cache.evictions, cache.misses, "꽉 찬 캐시에서는 미스마다 하나씩 버렸어야 한다");
  });

  test("contains and remove on a full cache stay constant time", () => {
    const generator = new SeededRandom(20261130);
    const cache = new LruCache<number, number>(CAPACITY);
    for (let key = 0; key < CAPACITY; key += 1) {
      cache.put(key, key);
    }
    const stopwatch = new Stopwatch(`용량 ${CAPACITY} 캐시에 contains · remove · put ${REMOVE_ROUNDS}바퀴`);
    for (let step = 0; step < REMOVE_ROUNDS; step += 1) {
      const key = generator.below(CAPACITY);
      assert.ok(cache.contains(key), `넣어 둔 키 ${key} 가 없다고 한다`);
      assert.equal(cache.remove(key), key);
      cache.put(key, key); // 지운 자리를 다시 채운다 — 꽉 찬 상태를 유지한다
      if (step % CHECK_EVERY === 0) {
        stopwatch.check(step);
      }
    }
    stopwatch.check(REMOVE_ROUNDS);
    assert.equal(cache.size, CAPACITY);
    assert.equal(cache.evictions, 0, "지운 자리를 다시 채웠을 뿐인데 버렸다");
  });

  test("hit ratio over a long random trace", () => {
    const generator = new SeededRandom(20261129);
    const accesses = Array.from({ length: OPERATIONS }, () => generator.below(5_000));
    const started = performance.now();
    const ratio = hitRatio(1_000, accesses);
    const elapsed = (performance.now() - started) / 1000;
    assert.ok(elapsed <= BUDGET_SECONDS, `접근 ${OPERATIONS}번의 적중률에 ${elapsed.toFixed(1)}초 — 상한 ${BUDGET_SECONDS}초`);
    assert.ok(ratio > 0.1 && ratio < 0.4, `키 5000 개 · 용량 1000 이면 적중률은 0.2 근처다 — ${ratio}`);
  });
});
