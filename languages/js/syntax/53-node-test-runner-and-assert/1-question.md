# js/syntax/53 — `node:test` 와 `assert`: 「러너는 무엇을 보고 통과라 적고, 실패 출력의 어느 줄이 고칠 자리인가 — 초록불은 어디까지 말하나」 — 질문

## 이 파일을 푸는 법

- 예측 문항은 소스만 보고 테스트마다 `ok` 인지 `not ok` 인지를 먼저 적은 뒤 답을 연다. 요약의 수(`tests` · `pass` · `fail` · `skipped` · `todo`)와 종료 코드까지 적는다.
- 통과라고 적은 테스트마다 스스로 물어라 — 「이 테스트는 확인하려던 호출에 실제로 닿았는가」.
- 모든 문항은 Node 20.19.6 에서 `node --test` 로(1 · 2 · 5 · 6 · 7 · 8 · 9 · 10번), 또는 `node 파일` 로(3 · 4번) 돌린다고 본다.

## 질문

<!-- 질문 하나 = 한 덩어리. 유형: (왜) / (예측) / (경계) / (연결) -->

1. 다섯 테스트의 상태와 요약 (예측)

아래 파일 하나를 `node --test` 로 돌린다. 테스트 `a` ~ `e` 가 각각 `ok` 인지 `not ok` 인지, 요약의 `tests` · `pass` · `fail` 과 종료 코드는 무엇인지 적어라. `not ok` 인 것마다 올라온 예외의 이름(`name`)도 적어라. 그리고 단언이 없는 `c` 의 상태가 「`take` 가 옳게 동작한다」 를 말해 주는지, `d` 의 상태가 앞의 테스트들과 어떤 관계에 있는지를 설명하라.

```js
import test from "node:test";
import assert from "node:assert/strict";

const stock = { pen: 3, ink: 0 };
const take = (name, count) => {
  if (stock[name] < count) throw new RangeError(`not enough ${name}`);
  stock[name] -= count;
  return stock[name];
};

test("a", () => {
  assert.equal(take("pen", 1), 2);
});

test("b", () => {
  take("ink", 1);
});

test("c", () => {
  take("pen", 1);
});

test("d", async () => {
  const left = await Promise.resolve(take("pen", 1));
  assert.equal(left, 1);
});

test("e", () => {
  assert.equal(stock.cap.length, 0);
});
```

2. 실패 블록 두 개 읽기 (연결)

아래 테스트 파일을 돌렸더니 그 아래의 출력이 나왔다(실행마다 달라지는 줄과 Node 내부의 스택 줄은 뺐고 폴더 경로는 `<dir>` 로 바꿨다). 첫 실패에서 `withTax(1000)` 이 실제로 돌려준 값은 얼마인가? 출력의 `actual` 줄이 그 값인가 — 아니라면 왜 그런가, 테스트를 어떻게 고쳐 적어야 하는가? 두 실패의 `code` 와 `name` 이 다른 것은 무엇을 뜻하며, 둘째 실패에서 단언은 실행됐는가? 실패마다 먼저 열어 볼 줄 번호를 하나씩 적어라.

```js
import test from "node:test";
import assert from "node:assert/strict";

const withTax = (price) => Math.round(price * 1.1);

test("tax on 1000", () => {
  assert.equal(1200, withTax(1000));
});

test("tax on empty order", () => {
  const order = { items: [] };
  assert.equal(withTax(order.items[0].price), 0);
});
```

```text
not ok 1 - tax on 1000
  location: '<dir>/price.test.mjs:6:1'
  failureType: 'testCodeFailure'
  error: |-
    Expected values to be strictly equal:

    1200 !== 1100

  code: 'ERR_ASSERTION'
  name: 'AssertionError'
  expected: 1100
  actual: 1200
  operator: 'strictEqual'
  stack: |-
    TestContext.<anonymous> (file://<dir>/price.test.mjs:7:10)
not ok 2 - tax on empty order
  location: '<dir>/price.test.mjs:10:1'
  failureType: 'testCodeFailure'
  error: "Cannot read properties of undefined (reading 'price')"
  code: 'ERR_TEST_FAILURE'
  name: 'TypeError'
  stack: |-
    TestContext.<anonymous> (file://<dir>/price.test.mjs:12:39)
```

3. 같은 호출, 두 모듈 (예측)

아래 스크립트는 같은 호출 일곱 개를 `node:assert` 와 `node:assert/strict` 로 한 번씩 불러, 줄마다 호출의 이름과 두 모듈의 결과(`returns` 또는 `throws`)를 찍는다. 일곱 줄을 적어라. 두 열이 갈리는 줄마다 각 모듈이 무엇으로 견줬기에 갈렸는지를 적고, 두 열이 모두 `throws` 인 줄이 왜 그런지도 설명하라. 어떤 풀이가 숫자 대신 문자열 `'10'` 을 돌려준다면 어느 모듈로 쓴 테스트가 그것을 놓치는가?

```js
import legacy from "node:assert";
import strict from "node:assert/strict";

const calls = [
  ["equal('10', 10)", (a) => a.equal("10", 10)],
  ["equal(0, -0)", (a) => a.equal(0, -0)],
  ["equal(NaN, NaN)", (a) => a.equal(NaN, NaN)],
  ["equal(undefined, null)", (a) => a.equal(undefined, null)],
  ["deepEqual([1, 2], [1, '2'])", (a) => a.deepEqual([1, 2], [1, "2"])],
  ["deepEqual({ n: 1 }, { n: 1 })", (a) => a.deepEqual({ n: 1 }, { n: 1 })],
  ["equal({ n: 1 }, { n: 1 })", (a) => a.equal({ n: 1 }, { n: 1 })],
];
const outcome = (run, a) => {
  try { run(a); return "returns"; } catch (error) { return "throws"; }
};
for (const [name, run] of calls) {
  console.log(name.padEnd(32) + outcome(run, legacy).padEnd(10) + outcome(run, strict));
}
```

4. `deepEqual` 일곱 개와 diff (예측)

아래 스크립트는 검사 일곱 개를 차례로 돌려 이름과 `returns` · `throws` 를 찍고, `g` 가 던지면 그 메시지도 찍는다. 일곱 줄을 적어라. 던지는 것마다 두 값의 무엇이 달라서인지를 적어라. `g` 의 메시지에는 `+` 로 시작하는 줄과 `-` 로 시작하는 줄이 하나씩 있다 — 각 줄의 내용을 적고 어느 쪽이 `receipt` 에서 온 값인지 밝혀라.

```js
import assert from "node:assert/strict";

class Money { constructor(amount) { this.amount = amount; } }
const receipt = { id: 12, lines: [{ name: "pen", qty: 2 }, { name: "ink", qty: 1 }], paid: true };
const checks = {
  a: () => assert.deepEqual(receipt, { paid: true, id: 12, lines: [{ name: "pen", qty: 2 }, { name: "ink", qty: 1 }] }),
  b: () => assert.deepEqual(receipt.lines, [{ name: "ink", qty: 1 }, { name: "pen", qty: 2 }]),
  c: () => assert.deepEqual(new Money(500), { amount: 500 }),
  d: () => assert.deepEqual(new Money(500), new Money(500)),
  e: () => assert.deepEqual({ id: 12 }, { id: 12, note: undefined }),
  f: () => assert.deepEqual(new Set([1, 2]), new Set([2, 1])),
  g: () => assert.deepEqual(receipt.lines[0], { name: "pen", qty: "2" }),
};
for (const [name, run] of Object.entries(checks)) {
  try { run(); console.log(name, "returns"); }
  catch (error) { console.log(name, "throws"); if (name === "g") console.log(error.message); }
}
```

5. 예외를 기대하는 테스트 여섯 (예측)

아래 파일을 `node --test` 로 돌린다. `a` ~ `f` 의 상태와 요약의 `pass` · `fail` 을 적어라. 통과한 테스트마다 「`withdraw` 가 던져야 할 예외를 던졌기 때문에 통과했는가」 를 따져, 그렇다고 할 수 있는 것과 없는 것으로 나눠라. 「잔액보다 많이 꺼내면 막는다」 를 확인하려 한 테스트는 `a` · `c` · `d` · `e` 넷이다 — 그 가운데 규칙이 없다는 것을 실패로 알린 것을 모두 골라라. 구현이 잔액을 넘는 요청에 엉뚱하게 `TypeError` 를 던지도록 바뀌어도 여전히 실패할 것은 그 넷 가운데 어느 것인가?

```js
import test from "node:test";
import assert from "node:assert/strict";

class Account {
  constructor(balance) {
    if (balance < 0) throw new RangeError("balance must not be negative");
    this.balance = balance;
  }
  withdraw(amount) {
    if (amount <= 0) throw new RangeError("amount must be positive");
    this.balance -= amount;
    return this.balance;
  }
}

test("a", () => {
  const account = new Account(100);
  assert.throws(() => account.withdraw(500), RangeError);
});

test("b", () => {
  const account = new Account(100);
  assert.throws(() => account.withdraw(-5), { name: "RangeError", message: "amount must be positive" });
});

test("c", () => {
  const account = new Account(100);
  assert.throws(() => account.withdrow(500));
});

test("d", () => {
  assert.throws(() => {
    const account = new Account(-100);
    account.withdraw(500);
  }, RangeError);
});

test("e", () => {
  const account = new Account(100);
  assert.throws(() => account.withdraw(500), "overdraft must be rejected");
});

test("f", () => {
  const account = new Account(100);
  assert.throws(() => account.withdraw(0), Error);
});
```

6. 프라미스를 기다리는 테스트와 기다리지 않는 테스트 (예측)

아래 파일을 `node --test` 로 돌린다. `a` ~ `e` 의 상태를 적어라. `loadRate("KRW")` 는 1 을 돌려주므로 `a` 와 `b` 는 둘 다 틀린 기대를 적은 테스트다 — 두 테스트의 상태가 같은가, 다르다면 왜인가? `d` 가 기대한 예외의 종류는 실제와 다르다 — `d` 의 상태는 무엇이고 그 어긋남은 출력의 어디에 나타나는가? 상태가 `ok` 인 테스트 가운데 믿어도 되는 것은 어느 것인가?

```js
import test from "node:test";
import assert from "node:assert/strict";

const loadRate = async (code) => {
  await new Promise((resolve) => setTimeout(resolve, 5));
  if (code !== "KRW") throw new RangeError("unknown currency");
  return 1;
};

test("a", async () => {
  assert.equal(await loadRate("KRW"), 2);
});

test("b", () => {
  loadRate("KRW").then((rate) => assert.equal(rate, 2));
});

test("c", () => {
  return assert.rejects(loadRate("KRW"), RangeError);
});

test("d", async () => {
  assert.rejects(loadRate("USD"), TypeError);
});

test("e", async () => {
  await assert.rejects(loadRate("USD"), RangeError);
});
```

7. 훅이 도는 차례와 테스트 사이의 상태 (예측)

아래 파일을 `node --test` 로 돌린다. 프로세스가 끝날 때 찍히는 한 줄(`trace` 의 글자들과 `created=` 의 값)을 적어라. `one` · `two` · `three` 의 상태와 요약의 `tests` · `suites` · `fail` 도 적어라. 실패하는 테스트가 있다면 그 테스트를 쓴 사람이 무엇을 잘못 믿었는지를 설명하라.

```js
import { describe, test, before, beforeEach, afterEach } from "node:test";
import assert from "node:assert/strict";

const trace = [];
let created = 0;

describe("basket", () => {
  let basket;
  before(() => { trace.push("B"); });
  beforeEach(() => { basket = []; created += 1; trace.push("E"); });
  afterEach(() => { trace.push("A"); });

  test("one", () => {
    basket.push("pen");
    trace.push("1");
    assert.equal(basket.length, 1);
  });

  test("two", () => {
    basket.push("ink");
    trace.push("2");
    assert.equal(basket.length, 2);
  });

  describe("inner", () => {
    beforeEach(() => { basket.push("cap"); trace.push("I"); });
    test("three", () => {
      trace.push("3");
      assert.equal(basket.length, 1);
    });
  });
});

process.on("exit", () => console.log(trace.join(" "), "created=" + created));
```

8. 어느 파일이 돌고 무엇이 세지나 (경계)

한 폴더에 아래 열 파일이 있고, 그 폴더에서 경로 없이 `node --test` 를 돌린다. 파일마다 테스트가 하나씩 들어 있으며 그 한 줄을 옆에 적었다(import 줄은 모든 파일이 같아 뺐다). 돌아가는 테스트의 이름을 모두 적고, 요약의 `tests` · `pass` · `fail` · `skipped` · `todo` 와 종료 코드를 적어라. 돌지 않는 파일마다 까닭을 한마디씩 적어라. 이 폴더의 단언 가운데 `assert.equal(1, 2)` 는 일곱 군데다 — 그 가운데 몇 개가 `fail` 로 세지는가?

```text
price.test.mjs                  test("p1", () => { assert.equal(1, 1); });
price-test.mjs                  test("p2", { todo: true }, () => { assert.equal(1, 2); });
test-price.mjs                  test("p3", { skip: true }, () => { assert.equal(1, 2); });
price.spec.mjs                  test("p4", () => { assert.equal(1, 2); });
Price.Test.mjs                  test("p5", () => { assert.equal(1, 2); });
pricetest.mjs                   test("p6", () => { assert.equal(1, 2); });
src/tax_test.mjs                test("p7", () => { assert.equal(1, 1); });
test/fixtures.mjs               test("p8", () => { assert.equal(1, 1); });
tests/fixtures.mjs              test("p9", () => { assert.equal(1, 2); });
node_modules/lib/lib.test.mjs   test("p10", () => { assert.equal(1, 2); });
```

9. 실습의 테스트 파일과 틀린 구현 (연결)

아래는 실습의 풀이(`stack/stack.mjs`)와 그것을 채점하는 테스트 파일이다. `node --test` 가 세는 테스트는 몇 개이고 그 이름은 무엇인가? 실패하는 테스트를 모두 고르고, 실패마다 출력의 `error` 줄에 나올 글을 적어라 — 그 글 가운데 어느 부분이 일어난 일이고 어느 부분이 테스트를 쓴 사람의 설명인가? `holds up to the limit` 안의 단언 셋 가운데 실제로 실행되는 것은 몇 개인가? 풀이에서 고칠 곳 두 군데를 적어라.

```js
// stack/stack.mjs
export class BoundedStack {
  #items = [];
  constructor(limit) {
    if (!Number.isInteger(limit) || limit < 0) throw new RangeError("limit must be an integer of 1 or more");
    this.limit = limit;
  }
  get size() { return this.#items.length; }
  push(value) {
    if (this.#items.length > this.limit) throw new RangeError("stack is full");
    this.#items.push(value);
  }
  pop() { return this.#items.pop(); }
  toArray() { return [...this.#items]; }
}
```

```js
// stack.test.mjs
import { describe, test } from "node:test";
import assert from "node:assert/strict";

import { BoundedStack } from "./stack/stack.mjs";

describe("construction", () => {
  for (const limit of [0, -1, 2.5, "3"]) {
    test(`limit ${JSON.stringify(limit)} is rejected`, () => {
      assert.throws(() => new BoundedStack(limit), RangeError, "limit must be an integer of 1 or more");
    });
  }
});

describe("push and pop", () => {
  test("holds up to the limit", () => {
    const stack = new BoundedStack(2);
    stack.push("a");
    stack.push("b");
    assert.equal(stack.size, 2);
    assert.throws(() => stack.push("c"), RangeError, "the third push must be rejected");
    assert.deepEqual(stack.toArray(), ["a", "b"], "a rejected push must not change the stack");
  });

  test("pop returns the last pushed value", () => {
    const stack = new BoundedStack(2);
    stack.push("a");
    stack.push("b");
    assert.equal(stack.pop(), "b");
    assert.deepEqual(stack.toArray(), ["a"]);
  });
});
```

10. 초록불인데 지켜지지 않는 규칙이 있다 (연결)

한 팀이 아래 세 파일을 한 폴더에 두고 `node --test` 를 돌려 요약의 `fail 0` 과 종료 코드 0 을 보고 배포했다. `coupon.mjs` 의 머리 주석이 규칙 넷을 적고 있다. 실행이 세는 `tests` · `pass` · `todo` 를 적어라. 규칙 넷 가운데 구현이 지키지 않는 것을 모두 찾고, 그 규칙마다 「그 규칙을 맡은 테스트가 왜 알리지 못했는가」 를 테스트 하나에 까닭 하나씩으로 적어라. 출력에서 어느 줄을 봤다면 알아챌 수 있었는지와, 두 테스트 파일에서 고칠 곳을 적어라.

```js
// coupon.mjs
// Rules: (1) rate is a number from 0 to 100  (2) price must not be negative
//        (3) the result is rounded down  (4) the result is a number
export const discount = (price, rate) => {
  if (typeof rate !== "number" || !(rate >= 0 && rate <= 100)) throw new RangeError("rate must be 0..100");
  return String(Math.round(price * (100 - rate) / 100));
};
```

```js
// coupon.test.mjs
import test from "node:test";
import assert from "node:assert";

import { discount } from "./coupon.mjs";

test("ten percent off", () => {
  assert.equal(discount(1000, 10), 900);
});

test("rate over 100 is rejected", () => {
  assert.throws(() => discount(1000, 150), RangeError);
});

test("negative price is rejected", () => {
  assert.throws(() => discont(-1000, 10));
});

test("rounds down", { todo: "decide the rounding rule" }, () => {
  assert.equal(discount(995, 15), 845);
});
```

```js
// coupon.spec.mjs
import test from "node:test";
import assert from "node:assert/strict";

import { discount } from "./coupon.mjs";

test("negative price throws RangeError", () => {
  assert.throws(() => discount(-1000, 10), RangeError);
});

test("result is a number", () => {
  assert.equal(discount(1000, 10), 900);
});
```

## 실행 환경

이 파일의 소스는 모두 Node 20.19.6 에서 돌려 본 것이다. 출력은 `3-answer.md` 에 있다.
