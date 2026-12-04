/**
 * 캐시를 쓰는 쪽(lru/problems.ts) — 적중률 시뮬레이션과 "최근 capacity 개" 기준 중복 제거.
 *
 * 변수에 적은 타입(number · number[] · string[])은 공개 꼴의 선언 타입을 본다 — 어긋나면 타입 검사에서 멈춘다.
 */

import { describe, test } from "node:test";
import assert from "node:assert/strict";

import { deduplicateStream, hitRatio } from "./lru/problems.ts";

/** 실수 비교 — 나누는 차례가 달라도 같은 값으로 본다. */
function assertClose(actual: number, expected: number, message?: string): void {
  assert.ok(Math.abs(actual - expected) < 1e-9, `${message ?? "값이 다르다"} — 기대 ${expected}, 실제 ${actual}`);
}

describe("hitRatio", () => {
  test("hit ratio of the traced example", () => {
    // 용량 2 에 1, 2, 1, 3, 1, 2 — 세 번째 접근(1)과 다섯 번째 접근(1)만 적중한다.
    assertClose(hitRatio(2, [1, 2, 1, 3, 1, 2]), 2 / 6);
  });

  test("hit ratio is not cut to an integer", () => {
    const ratio: number = hitRatio(2, [1, 2, 1, 3, 1, 2]);
    assert.ok(ratio > 0 && ratio < 1, `적중률이 ${ratio} 다 — 0 이나 1 이면 정수로 자른 것이다(Math.floor · | 0)`);
  });

  test("hit ratio of no accesses is zero", () => {
    assert.equal(hitRatio(3, []), 0);
  });

  test("hit ratio of one key repeated", () => {
    assertClose(hitRatio(1, [7, 7, 7, 7]), 3 / 4, "처음 한 번만 못 찾는다");
  });

  test("sequential scan one wider than capacity never hits", () => {
    // 서로 다른 키 4 개를 용량 3 에 돌아가며 찍으면, 가장 오래 안 쓴 것이 곧 바로 다음에 쓸 것이다.
    // 버그가 아니라 LRU 의 가정(최근 쓴 것을 또 쓴다)이 반대로 틀린 경우다.
    const scan = Array.from({ length: 400 }, (_, position) => position % 4);
    assert.equal(hitRatio(3, scan), 0, "순차 스캔에서 LRU 는 한 번도 맞히지 못해야 한다");
  });

  test("one more slot turns the scan into almost all hits", () => {
    // 같은 입력에 용량을 하나만 늘리면 첫 네 번만 못 찾는다 — 0% 와 99% 사이의 절벽.
    const scan = Array.from({ length: 400 }, (_, position) => position % 4);
    assertClose(hitRatio(4, scan), 396 / 400);
  });
});

describe("deduplicateStream", () => {
  test("keeps first sightings within the recent window", () => {
    // get 이 다시 본 1 을 최근으로 올리므로, 1 은 창에 남고 2 가 먼저 밀려난다.
    // contains 로 판정하면 1 이 밀려나 [1, 2, 3, 4, 1, 2] 가 나온다.
    const survivors: number[] = deduplicateStream(3, [1, 2, 3, 1, 4, 1, 2]);
    assert.deepEqual(survivors, [1, 2, 3, 4, 2],
      "[1, 2, 3, 4, 1, 2] 라면 다시 본 것을 최근으로 갱신하지 않은 것이다(contains 가 아니라 get)");
  });

  test("narrow window misses older duplicates", () => {
    assert.deepEqual(deduplicateStream(1, [1, 2, 1, 2]), [1, 2, 1, 2], "용량 1 은 바로 앞의 것만 기억한다");
    assert.deepEqual(deduplicateStream(4, [1, 2, 1, 2]), [1, 2], "창이 넉넉하면 전부 잡는다");
  });

  test("cycle wider than the window catches nothing", () => {
    // 용량 2 에 서로 다른 키 3 개가 돈다. 다시 볼 때마다 이미 밀려나 있다 — 순차 스캔 0% 와 같은 현상.
    assert.deepEqual(deduplicateStream(2, [1, 2, 3, 1, 2, 3]), [1, 2, 3, 1, 2, 3]);
  });

  test("deduplicate of an empty stream is empty", () => {
    const nothing: number[] = deduplicateStream<number>(3, []);
    assert.deepEqual(nothing, []);
  });

  test("keeps order and accepts string items", () => {
    const events: string[] = ["login", "click", "login", "click", "logout", "login"];
    const survivors: string[] = deduplicateStream(2, events);
    assert.deepEqual(survivors, ["login", "click", "logout", "login"]);
  });
});
