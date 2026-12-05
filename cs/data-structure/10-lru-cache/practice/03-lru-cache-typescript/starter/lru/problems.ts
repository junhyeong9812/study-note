/**
 * 캐시를 쓰는 쪽 — 적중률 시뮬레이션과 "최근 capacity 개" 기준 중복 제거.
 *
 * 둘 다 lru/cache.ts 의 LruCache 를 쓴다.
 */

import { LruCache } from "./cache.ts";

/** 접근 순서 accesses 를 용량 capacity 의 LRU 캐시에 흘렸을 때의 적중률(0~1). 비었으면 0. */
export function hitRatio<Key>(capacity: number, accesses: readonly Key[]): number {
  throw new Error("아직 만들지 않았다");
}

/** 최근에 본 capacity 개 안에 이미 있는 것은 버리고, 살아남은 것만 차례대로 돌려준다. */
export function deduplicateStream<Item>(capacity: number, stream: readonly Item[]): Item[] {
  throw new Error("아직 만들지 않았다");
}
