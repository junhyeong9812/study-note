/**
 * 줄(lru/linked-list.ts) — 꼬리표 노드 · 링크 네 줄 · 떼어낸 노드의 손 놓기.
 *
 * assertSound 가 앞으로 훑은 것과 뒤로 훑은 것이 서로의 역순인지 본다.
 * prev 를 제대로 잇지 않는 줄도 앞으로만 훑으면 멀쩡해 보이기 때문이다.
 */

import { describe, test } from "node:test";
import assert from "node:assert/strict";

import { DoublyLinkedList, ListNode } from "./lru/linked-list.ts";

type Letters = DoublyLinkedList<string, string>;

/** 줄을 앞뒤로 훑어 expectedKeys 와 같은지, 링크가 서로 맞물리는지 본다. 고리가 있으면 멈춘다. */
function assertSound<Key>(order: DoublyLinkedList<Key, string>, expectedKeys: readonly Key[]): void {
  const limit = expectedKeys.length + 1;
  const forward: (Key | undefined)[] = [];
  let current: ListNode<Key, string> | null = order.head.next;
  while (current !== order.tail) {
    assert.ok(current !== null, `앞으로 훑다가 null 을 만났다 — 줄이 끊겼다(여기까지 ${JSON.stringify(forward)})`);
    assert.ok(current.next != null, `키 ${JSON.stringify(current.key)} 의 next 가 비었다 — 줄이 끊겼다`);
    assert.ok(current.next.prev === current, `키 ${JSON.stringify(current.key)} 의 다음 노드가 이 노드를 prev 로 가리키지 않는다`);
    forward.push(current.key);
    assert.ok(forward.length <= limit, `앞으로 ${limit}칸 넘게 훑었다 — 고리가 생겼다(${JSON.stringify(forward)})`);
    current = current.next;
  }
  const backward: (Key | undefined)[] = [];
  current = order.tail.prev;
  while (current !== order.head) {
    assert.ok(current !== null, `뒤로 훑다가 null 을 만났다 — prev 가 이어져 있지 않다(여기까지 ${JSON.stringify(backward)})`);
    backward.push(current.key);
    assert.ok(backward.length <= limit, `뒤로 ${limit}칸 넘게 훑었다 — 뒤쪽에 고리가 생겼다(${JSON.stringify(backward)})`);
    current = current.prev;
  }
  assert.deepEqual(forward, expectedKeys, "앞으로 훑은 차례가 기대와 다르다");
  assert.deepEqual(backward, [...forward].reverse(), "뒤로 훑은 것이 앞으로 훑은 것의 역순이 아니다");
}

/** keys 를 차례로 linkLast 한 줄과 노드들. */
function linked<Key>(...keys: Key[]): { order: DoublyLinkedList<Key, string>; nodes: Map<Key, ListNode<Key, string>> } {
  const order = new DoublyLinkedList<Key, string>();
  const nodes = new Map(keys.map((key) => [key, new ListNode<Key, string>(key, `value-${String(key)}`)] as const));
  for (const node of nodes.values()) {
    order.linkLast(node);
  }
  return { order, nodes };
}

/** nodes 에서 key 의 노드 — 없으면 테스트가 틀린 것이다. */
function nodeOf<Key>(nodes: Map<Key, ListNode<Key, string>>, key: Key): ListNode<Key, string> {
  const node = nodes.get(key);
  assert.ok(node !== undefined, `테스트가 만들지 않은 키 ${String(key)}`);
  return node;
}

describe("sentinels", () => {
  test("empty list links the two sentinels to each other", () => {
    const order: Letters = new DoublyLinkedList();
    assert.ok(order.head.next === order.tail, "빈 줄은 head.next 가 tail 이다");
    assert.ok(order.tail.prev === order.head, "빈 줄은 tail.prev 가 head 다");
    assert.ok(order.head.key === undefined && order.tail.key === undefined, "꼬리표는 키를 담지 않는다");
    assert.equal(order.oldest(), null, "빈 줄의 oldest() 는 null 이다");
    const all: ListNode<string, string>[] = [...order];
    assert.deepEqual(all, [], "빈 줄을 훑으면 아무것도 안 나온다 — 꼬리표는 나오지 않는다");
  });
});

describe("linkLast", () => {
  test("appends in order and keeps both directions", () => {
    const { order } = linked("a", "b", "c");
    assertSound(order, ["a", "b", "c"]);
    const keys: (string | undefined)[] = [...order].map((node) => node.key);
    assert.deepEqual(keys, ["a", "b", "c"], "훑기는 오래된 것부터다");
  });

  test("single node is both oldest and newest", () => {
    const { order, nodes } = linked("only");
    const only = nodeOf(nodes, "only");
    assert.ok(order.head.next === only && order.tail.prev === only);
    assert.ok(order.oldest() === only);
  });

  test("oldest is the first linked node", () => {
    const { order, nodes } = linked("a", "b", "c");
    assert.ok(order.oldest() === nodeOf(nodes, "a"));
  });

  test("link last onto a non empty list keeps the old last reachable", () => {
    // linkLast 가 tail.prev 를 먼저 바꾸면 원래 마지막 노드로 가는 길을 잃는다 — 뒤로 훑으면 드러난다.
    const { order, nodes } = linked("a", "b");
    order.linkLast(new ListNode("c", "value-c"));
    assertSound(order, ["a", "b", "c"]);
    const second = nodeOf(nodes, "b");
    assert.ok(second.next?.key === "c" && order.tail.prev?.prev === second);
  });
});

describe("unlink", () => {
  test("middle first and last", () => {
    const { order, nodes } = linked("a", "b", "c", "d");
    order.unlink(nodeOf(nodes, "b"));
    assertSound(order, ["a", "c", "d"]);
    order.unlink(nodeOf(nodes, "a"));
    assertSound(order, ["c", "d"]);
    assert.ok(order.oldest() === nodeOf(nodes, "c"), "맨 앞을 뗐으면 그다음이 가장 오래된 것이다");
    order.unlink(nodeOf(nodes, "d"));
    assertSound(order, ["c"]);
  });

  test("unlinking the only node returns to the empty state", () => {
    const { order, nodes } = linked("only");
    order.unlink(nodeOf(nodes, "only"));
    assert.ok(order.head.next === order.tail && order.tail.prev === order.head,
      "다 떼어내면 꼬리표 둘이 다시 서로를 가리켜야 한다");
    assert.equal(order.oldest(), null);
  });

  test("unlinked node lets go of its neighbours", () => {
    // 떼어낸 노드가 이웃을 붙들고 있으면, 그 노드 하나만 남아 있어도 줄 전체가 메모리에서 풀려나지 않는다.
    const { order, nodes } = linked("a", "b", "c");
    const middle = nodeOf(nodes, "b");
    order.unlink(middle);
    assert.equal(middle.prev, null, "떼어낸 노드의 prev 가 아직 이웃을 가리킨다");
    assert.equal(middle.next, null, "떼어낸 노드의 next 가 아직 이웃을 가리킨다");
  });

  test("unlink then linkLast moves a node to the back", () => {
    const { order, nodes } = linked("a", "b", "c");
    const first = nodeOf(nodes, "a");
    order.unlink(first);
    order.linkLast(first);
    assertSound(order, ["b", "c", "a"]);
    assert.equal(first.value, "value-a", "옮겨도 노드의 값은 그대로다");
  });

  test("many moves keep the list sound", () => {
    const keys = Array.from({ length: 20 }, (_, position) => position);
    const { order, nodes } = linked(...keys);
    const expected = [...keys];
    for (let step = 0; step < 200; step += 1) {
      const key = (step * 7) % 20;
      order.unlink(nodeOf(nodes, key));
      order.linkLast(nodeOf(nodes, key));
      expected.splice(expected.indexOf(key), 1);
      expected.push(key);
      assertSound(order, expected);
    }
  });
});
