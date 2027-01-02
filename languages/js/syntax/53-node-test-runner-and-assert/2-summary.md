# js/syntax/53 — `node:test` 와 `assert`: 「테스트는 함수 하나이고, 예외가 올라오면 실패다 — 초록불은 『러너가 찾아서 돌린 함수에서 예외가 올라오지 않았다』 까지만 말한다」 — 정리 (힌트)

이 주제는 [32 — 오류 처리와 `Error`](../32-error-handling-and-error/2-summary.md)의 `throw` 와 [39 — `async`/`await`](../39-async-await/2-summary.md)의 「async 함수는 늘 프라미스를 돌려준다」에서 이어진다. Node 의 테스트 러너는 이 둘만으로 통과와 실패를 정한다. 테스트 함수에서 예외가 올라오거나 돌려준 프라미스가 거부되면 실패이고, 아니면 통과다. 사이트의 실습은 JavaScript 풀이를 `node --test` 로 채점하므로, 이 글을 읽은 뒤에는 실습의 테스트 파일과 채점 출력을 읽을 수 있어야 한다. 무엇을 검사할지 고르는 일은 이 글이 아니라 [cs/testing](../../../../cs/testing/README.md)의 몫이다.

## 한눈에 — 쉽게 말하면

**테스트 러너는 「함수를 하나씩 불러 보고, 예외가 올라오는지만 적는 기록원」 이다. 기록원은 함수 안에서 무엇을 확인했는지 모른다. 확인은 `assert` 가 하고, 값이 어긋나면 `assert` 가 예외(`AssertionError`)를 던진다. 기록원은 그 예외를 보고 「실패」 라고 적는다.**

- **예외가 올라오면 실패, 돌아오면 통과** — 단언이 하나도 없는 테스트도 통과한다(동작 (1)).
- **실패 블록에서 먼저 볼 것은 `expected` · `actual` 과 스택의 첫 줄** — `actual` 은 단언의 첫 인자 자리다(동작 (2)).
- **`node:assert` 와 `node:assert/strict` 는 같은 이름 `equal` 로 다른 비교를 한다** — 앞은 `==`, 뒤는 `Object.is`(동작 (3)).
- **돌려주지 않은 프라미스는 기다리지 않는다** — 테스트는 통과로 적히고, 나중에 난 실패는 그 테스트의 결과가 아니라 진단 줄(`# Error: …`)에 적힌다(동작 (6)).
- **돌지 않은 테스트는 실패로 세지 않는다** — 이름 무늬에 안 맞는 파일 · `skip` · `todo` 는 `fail 0` 인 채 지나간다(동작 (8)).

```text
 node --test
    │  이름 무늬에 맞는 파일을 찾는다 (*.test.mjs · test-*.mjs · test/ 아래 …)
    ▼
 파일마다 자식 프로세스 하나 ──▶ 파일을 위에서 아래로 실행: test(...) · describe(...) 가 테스트를 등록
    │                       그 뒤에 등록된 테스트 함수를 차례로 부른다
    │                          ├─ 예외가 올라옴 / 돌려준 프라미스가 거부됨 ──▶ not ok (fail)
    │                          └─ 그냥 돌아옴 / 프라미스가 이행됨          ──▶ ok (pass)
    ▼
 요약: tests · pass · fail · skipped · todo   → fail 이 1 이상이거나 자식이 0 아닌 코드로 끝나면 종료 코드 1
```

## 이 주제가 답하려는 질문

1. **러너는 무엇을 보고 통과와 실패를 정하나** — 동기 함수 · 프라미스를 돌려주는 함수 · 단언이 없는 함수에서?
2. **실패 출력의 어느 줄이 「코드가 낸 값」 이고 어느 줄이 「고칠 자리」 인가** — `assert` 의 함수마다 무엇을 견주고 무엇을 놓치나?
3. **초록불이 거짓이 되는 길은 무엇인가** — 기다리지 않은 프라미스 · 돌지 않은 파일 · `todo` · 느슨한 비교 · 넓게 잡은 `throws`?

## 동작 방식

출력은 모두 Node 20.19.6 에서 `node --test` 로 받은 TAP(Test Anything Protocol — 줄마다 `ok` / `not ok` 로 결과를 적는 글자 형식) 출력이다. 실행마다 달라지는 `duration_ms` 줄, `---` · `...` 줄, Node 내부(`node:internal/…`)의 스택 줄은 뺐고 실행 폴더의 경로는 `<dir>` 로 바꿨다.

### (1) 테스트는 함수 하나다 — 예외가 올라오면 실패, 돌아오면 통과

`test(이름, 함수)` 는 함수를 등록한다. 러너는 그 함수를 부르고 세 가지 가운데 하나로 결과를 정한다. 동기 함수는 예외를 던지면 실패이고, 프라미스를 돌려주는 함수는 그 프라미스가 거부되면 실패이며, 콜백을 받는 함수는 콜백의 첫 인자가 참 같은 값이면 실패다(문서: test — 들머리 「processed in one of three ways」). 실패가 하나라도 있으면 프로세스의 종료 코드는 1 이다(같은 절 「If any tests fail, the process exit code is set to `1`」).

```js
import test from "node:test";
import assert from "node:assert/strict";

const total = (prices) => prices.reduce((sum, price) => sum + price, 0);
const average = (prices) => {
  if (prices.length === 0) throw new RangeError("empty cart");
  return total(prices) / prices.length;
};

test("total of two items", () => { assert.equal(total([1000, 2000]), 3000); });
test("total of three items", () => { assert.equal(total([1000, 1000, 500]), 3000); });
test("average of empty cart", () => { assert.equal(average([]), 0); });
test("async total", async () => { assert.equal(await Promise.resolve(total([1, 2])), 4); });
test("no assertion at all", () => { total([1, 2]); });
```

```text
ok 1 - total of two items
not ok 2 - total of three items
not ok 3 - average of empty cart
not ok 4 - async total
ok 5 - no assertion at all
# tests 5
# pass 2
# fail 3
exit=1
```

(요약의 나머지 줄은 뺐다.) 2번은 단언이 던진 `AssertionError` 로, 3번은 검사 대상이 던진 `RangeError` 로, 4번은 async 함수가 돌려준 프라미스의 거부로 실패했다. 러너에게 셋은 같은 「실패」 다. 5번은 아무것도 확인하지 않았는데 통과다. 통과는 「검사했다」 가 아니라 「예외가 올라오지 않았다」 를 뜻한다.

### (2) 실패 출력 읽기 — `not ok` 블록의 `expected` · `actual` 과 스택의 첫 줄

위 실행의 2번과 3번 블록이다.

```text
not ok 2 - total of three items
  location: '<dir>/e1/cart.test.mjs:11:1'
  failureType: 'testCodeFailure'
  error: |-
    Expected values to be strictly equal:

    2500 !== 3000

  code: 'ERR_ASSERTION'
  name: 'AssertionError'
  expected: 3000
  actual: 2500
  operator: 'strictEqual'
  stack: |-
    TestContext.<anonymous> (file://<dir>/e1/cart.test.mjs:11:45)
not ok 3 - average of empty cart
  location: '<dir>/e1/cart.test.mjs:12:1'
  failureType: 'testCodeFailure'
  error: 'empty cart'
  code: 'ERR_TEST_FAILURE'
  name: 'RangeError'
  stack: |-
    average (file://<dir>/e1/cart.test.mjs:6:34)
    TestContext.<anonymous> (file://<dir>/e1/cart.test.mjs:12:52)
```

읽는 차례는 이렇다. `location` 은 그 테스트가 등록된 줄이다. `name` 과 `code` 는 실패의 종류를 가른다. `AssertionError` · `ERR_ASSERTION` 이면 단언이 어긋났다는 뜻이고(문서: assert — Class: assert.AssertionError 「`code` … Value is always `ERR_ASSERTION`」), 다른 이름이면 대개 단언이 아니라 코드가 스스로 던졌다는 뜻이다(앞의 단언이 통과한 뒤에 던졌을 수도 있다. 단언의 메시지 자리에 `Error` 객체를 주면 `AssertionError` 대신 그 객체가 던져지는 예외도 있다 — 문서: assert — `assert.strictEqual()`). `actual` 은 단언의 첫 인자, `expected` 는 둘째 인자의 값이다(같은 절 「`actual` … Set to the `actual` argument」). 그래서 `assert.equal(코드가 낸 값, 기대값)` 차례로 적어야 `actual: 2500` 이 「코드가 낸 값」 으로 읽힌다. 인자를 거꾸로 적어도 통과와 실패는 같지만 출력의 두 자리가 바뀐다.

`stack` 의 첫 줄은, Node 내부의 줄을 빼면, 예외를 던진 자리다. 단언이 던졌으면 첫 줄이 테스트 파일의 단언 줄(11:45)이고, 검사 대상이 던졌으면 첫 줄이 검사 대상의 줄(6:34)이며 그 아래에 그것을 부른 테스트의 줄이 온다. 내 파일의 줄이 첫 줄이 아닐 때도 있다. `JSON.parse("{")` 가 던진 `SyntaxError` 는 첫 줄이 `JSON.parse (<anonymous>)` 이고 둘째 줄이 테스트의 줄이었다. `return assert.rejects(…)` 로 돌려준 단언이 실패했을 때는 스택에 Node 내부의 줄만 있었다 — 그때는 `location` 으로 테스트를 찾는다.

리포터(reporter — 러너의 결과를 글자로 바꾸는 부분)를 `--test-reporter=spec` 으로 바꾸면 사람이 읽기 좋은 꼴이 된다(`✖ total of three items` 아래에 같은 내용이 온다). 이 판에서는 표준 출력이 터미널이면 `spec`, 아니면 `tap` 이 기본이다(문서: test v20.19.6 — Test reporters). Node 23.0.0 부터는 터미널이 아니어도 `spec` 이 기본이다(문서: test v26.15.1 — Test reporters 의 변경 기록). 문서는 리포터의 출력 글자가 판마다 달라질 수 있으니 프로그램으로 기대지 말라고 적는다(「subject to change between versions」).

### (3) `node:assert` 와 `node:assert/strict` — 같은 `equal` 이 다른 비교를 한다

`assert` 모듈에는 모드가 둘 있다. `node:assert` 에서 가져오면 레거시 모드이고 `equal` · `deepEqual` 이 `==` 로 견준다. `node:assert/strict` 에서 가져오면 엄격 모드이고 같은 이름의 함수가 엄격한 짝(`strictEqual` · `deepStrictEqual`)처럼 동작한다(문서: assert — Strict assertion mode · Legacy assertion mode). `strictEqual` 은 `Object.is` 로 견준다(문서: assert — `assert.strictEqual()`). 같은 호출 열 개를 두 모듈로 불러 돌아오는지 던지는지를 찍었다.

```text
call                            node:assert             node:assert/strict
equal(1, '1')                   returns                 throws strictEqual
equal(null, undefined)          returns                 throws strictEqual
equal(NaN, NaN)                 returns                 returns
equal(-0, 0)                    returns                 throws strictEqual
equal([1], [1])                 throws ==               throws strictEqual
deepEqual([1], ['1'])           returns                 throws deepStrictEqual
deepEqual({a: 1}, {a: 1})       returns                 returns
deepEqual([], {})               throws deepEqual        throws deepStrictEqual
deepEqual(-0, 0)                returns                 throws deepStrictEqual
deepEqual(/a/gi, new Date())    throws deepEqual        throws deepStrictEqual
strict.equal === strict.strictEqual: true
```

레거시 모드에서는 `1` 과 `'1'`, `null` 과 `undefined`, `[1]` 과 `['1']` 이 같다고 지나간다. 타입이 틀린 값을 돌려주는 풀이가 통과한다는 뜻이다. 엄격 모드는 `Object.is` 라서 `===` 와도 두 곳이 다르다. `NaN` 끼리는 같고 `-0` 과 `0` 은 다르다(세 비교의 차이는 [33 — 동등성 세 종류](../33-equality-three-kinds/2-summary.md)). 레거시 모드의 `equal` 은 `==` 로 견주지만 `NaN` 끼리는 같다고 따로 다룬다(문서: assert — `assert.equal()` 「`NaN` is specially handled」). `equal` 은 어느 모드에서도 객체의 내용을 보지 않는다 — 내용이 같은 두 배열도 서로 다른 객체면 던진다. 내용을 견주는 것은 `deepEqual` 이다. 문서의 예 `assert.deepEqual(/a/gi, new Date())` 는 「레거시 모드에서 던지지 않는다」 고 적혀 있지만 이 두 판에서는 던졌다. 문서와 실행이 갈린 자리이므로 이 줄에 기대지 않는다.

### (4) `deepEqual` 과 diff — `+` 가 코드가 낸 값이다

엄격 모드의 `deepEqual` 은 구조를 따라 내려가며 견준다. 원시 값은 `Object.is` 로, 객체는 프로토타입이 같은지와 자기 소유의 열거 가능한 프로퍼티를 본다. 프로퍼티의 차례와 `Map` 의 키 · `Set` 의 원소의 차례는 보지 않는다(문서: assert — `assert.deepStrictEqual()` 의 Comparison details). 어긋나면 메시지에 diff 가 붙는다. 아래 소스는 돌린 스크립트에서 호출만 옮긴 것이고, 스크립트는 호출마다 예외를 잡아 메시지를 찍는다.

```js
class Point { constructor(x, y) { this.x = x; this.y = y; } }
const order = { id: 7, items: ["pen", "ink"], total: 2500 };
assert.deepEqual(order, { id: 7, items: ["pen", "cap"], total: 3000 });   // [a]
assert.deepEqual({ a: 1, b: 2 }, { b: 2, a: 1 });                          // [b] returns
assert.deepEqual(new Point(1, 2), { x: 1, y: 2 });                         // [c]
assert.deepEqual({ a: 1 }, { a: 1, b: undefined });                        // [e]
assert.deepEqual(new Map([["a", 1], ["b", 2]]), new Map([["b", 2], ["a", 1]]));   // [f] returns
```

```text
[a nested] AssertionError generatedMessage=true
    | Expected values to be strictly deep-equal:
    | + actual - expected
    |
    |   {
    |     id: 7,
    |     items: [
    |       'pen',
    | +     'ink'
    | -     'cap'
    |     ],
    | +   total: 2500
    | -   total: 3000
    |   }
[c prototype] AssertionError generatedMessage=true
    | + Point {
    | - {
    |     x: 1,
    |     y: 2
    |   }
[e missing key] AssertionError generatedMessage=true
    |   {
    |     a: 1,
    | -   b: undefined
    |   }
```

diff 의 둘째 줄 `+ actual - expected` 가 범례다. `+` 줄은 첫 인자(코드가 낸 값)에만 있는 것이고 `-` 줄은 둘째 인자(기대값)에만 있는 것이다. `[a]` 는 두 군데가 다르다는 것을 한 번에 보여 준다. `[c]` 는 프로퍼티가 같아도 클래스의 객체와 보통 객체는 다르다고 본다. `[e]` 는 값이 `undefined` 인 프로퍼티와 없는 프로퍼티를 다르다고 본다(`[c]` · `[e]` 의 출력은 머리 두 줄을 뺐다).

### (5) 예외를 기대한다 — `assert.throws` 의 둘째 인자

`assert.throws(fn, error, message)` 는 `fn` 을 불러 예외가 나오는지 본다. 둘째 인자는 클래스 · 정규식 · 검증 함수 · 객체(프로퍼티마다 견준다)일 수 있고, 문자열은 될 수 없다. 문자열을 주면 둘째 인자가 빠진 것으로 보고 그 문자열을 메시지로 쓴다(문서: assert — `assert.throws()` 「`error` cannot be a string」). 그 문자열이 던져진 예외의 글과 똑같을 때만 `ERR_AMBIGUOUS_ARGUMENT` 로 막는다(같은 절).

```js
const withdraw = (balance, amount) => {
  if (amount <= 0) throw new RangeError("amount must be positive");
  if (amount > balance) throw new Error("insufficient funds");
  return balance - amount;
};
```

```text
[a no 2nd arg]     assert.throws(() => withdraw(100, 500))                         returns
[b class ok]       assert.throws(() => withdraw(100, -1), RangeError)              returns
[c class wrong]    assert.throws(() => withdraw(100, 500), RangeError)             AssertionError: The error is expected to be an instance of "RangeError". Received "Error"
[d base class]     assert.throws(() => withdraw(100, -1), Error)                   returns
[f object]         assert.throws(…(100, 500), { name: "Error", message: "insufficient funds" })   returns
[h string]         assert.throws(() => withdraw(100, 500), "amount must be positive")   returns
[j not thrown]     assert.throws(() => withdraw(100, 50), RangeError)              AssertionError: Missing expected exception (RangeError).
[l typo]           assert.throws(() => withdrow(100, 500))                         returns
[m call not fn]    assert.throws(withdraw(100, 500), Error)                        Error: insufficient funds
```

(호출과 결과를 한 줄에 나란히 적었다. 결과 칸은 실행에서 받은 글의 첫 줄이고 `[ERR_ASSERTION]` 같은 코드 표시는 뺐다.)

놓치는 통과가 넷이다. `[a]` 와 `[l]` 은 둘째 인자가 없어 무슨 예외든 받는다 — `[l]` 은 함수 이름을 잘못 적어 난 `ReferenceError` 로 통과했고 검사하려던 `withdraw` 는 불리지도 않았다. `[d]` 는 넓은 클래스를 적어 하위 클래스가 모두 통과한다. `[h]` 는 문자열이 기대값이 아니라 메시지로 쓰여, 다른 글의 예외가 나왔는데도 통과한다. `[m]` 은 함수를 넘기지 않고 불러 버려서, 예외가 단언 밖에서 그대로 올라온다. 예외의 종류와 글까지 확인하려면 `[f]` 처럼 객체를 준다.

### (6) 비동기 테스트 — 돌려주지 않은 프라미스는 기다리지 않는다

러너가 기다리는 것은 테스트 함수가 **돌려준** 프라미스뿐이다. 함수 안에서 만들고 돌려주지 않은 프라미스는 러너가 모른다. `assert.rejects` 는 프라미스를 돌려주는 단언이라 `await` 하거나 돌려줘야 한다(문서: assert — `assert.rejects()` 「Returns: {Promise}」).

```js
const fetchPrice = async (id) => {
  await new Promise((resolve) => setTimeout(resolve, 10));
  if (id < 0) throw new RangeError("bad id");
  return id * 100;
};

test("a awaited equal", async () => { assert.equal(await fetchPrice(3), 301); });
test("b promise not returned", () => { fetchPrice(3).then((price) => assert.equal(price, 301)); });
test("c promise returned", () => fetchPrice(3).then((price) => assert.equal(price, 301)));
test("d rejects not awaited", () => { assert.rejects(fetchPrice(3), RangeError); });
test("e rejects awaited", async () => { await assert.rejects(fetchPrice(3), RangeError); });
test("f throws on async fn", () => { assert.throws(() => fetchPrice(-1), RangeError); });
test("g rejects ok", async () => { await assert.rejects(fetchPrice(-1), RangeError); });
```

```text
not ok 1 - a awaited equal
ok 2 - b promise not returned
not ok 3 - c promise returned
ok 4 - d rejects not awaited
not ok 5 - e rejects awaited
not ok 6 - f throws on async fn
ok 7 - g rejects ok
# Error: Test "b promise not returned" at async.test.mjs:11:1 generated asynchronous activity after the test ended. This activity created the error "AssertionError [ERR_ASSERTION]: Expected values to be strictly equal:\\n\\n300 !== 301\\n" and would have caused the test to fail, but instead triggered an unhandledRejection event.
# Error: Test "d rejects not awaited" at async.test.mjs:13:1 generated asynchronous activity after the test ended. … "Missing expected rejection (RangeError)." …
```

(진단의 둘째 줄은 가운데를 줄였고, `f` 가 만든 프라미스의 거부를 알리는 셋째 진단 줄은 뺐다.) `b` 와 `d` 는 `a` · `e` 와 같은 것을 확인하려 했는데 통과로 적혔다. 테스트 함수가 돌아온 뒤에 단언이 실패했기 때문이다. 러너는 이런 「테스트가 끝난 뒤의 활동」 을 테스트의 결과에 넣지 않고 진단 줄(`# Error: …`)로 따로 알린다(문서: test — Extraneous asynchronous activity). `f` 는 async 함수에 `assert.throws` 를 썼다. async 함수는 던지지 않고 거부된 프라미스를 돌려주므로 「예외가 없다」 로 실패한다.

이 진단이 종료 코드까지 닿는지도 봤다. `d` 와 같은 꼴의 테스트 하나만 든 파일을 돌리면 테스트 줄은 `ok 1 - rejects not awaited` 인데 그 아래에 파일의 이름으로 `not ok 1 - <dir>/e9/false-green.test.mjs`(`exitCode: 1`) 가 하나 더 적히고 요약은 `pass 1` · `fail 1`, 종료 코드는 1 이었다. 끝난 테스트에서 처리되지 않은 거부가 올라오면 러너가 진단 줄을 적고 자식 프로세스의 종료 코드를 1 로 두기 때문이다(소스: `lib/internal/test_runner/harness.js` v20.19.6 의 `createProcessEventHandler`). 다만 어느 테스트가 틀렸는지는 진단 줄의 이름에서만 알 수 있다.

### (7) 묶음과 훅 — `describe` 는 등록이고 `beforeEach` 가 테스트마다 다시 돈다

`describe(이름, 함수)` 는 테스트를 묶음(suite)으로 묶는다(`suite` 의 별칭이고 `it` 은 `test` 의 별칭이다 — 문서: test — `describe()` and `it()` aliases). `describe` 의 몸은 테스트를 등록하려고 곧바로 실행되고, 테스트 함수는 그 뒤에 돈다. 훅은 넷이다. `before` · `after` 는 묶음에 한 번, `beforeEach` · `afterEach` 는 테스트마다 돈다(문서: test — `before()` · `beforeEach()` 「runs before each test in the current suite」).

```js
const log = [];
console.log("file: top");
describe("cart", () => {
  console.log("describe body: cart");
  let items;
  before(() => log.push("before"));
  beforeEach(() => { items = []; log.push("beforeEach"); });
  afterEach(() => log.push("afterEach"));
  after(() => { log.push("after"); console.log(log.join(" > ")); });

  test("first", () => { items.push("pen"); log.push("first:" + items.length); });
  test("second", () => { items.push("ink"); log.push("second:" + items.length); assert.equal(items.length, 2); });
  describe("nested", () => {
    console.log("describe body: nested");
    beforeEach(() => log.push("nested beforeEach"));
    test("third", () => { log.push("third:" + items.length); });
  });
});
console.log("file: bottom");
```

```text
# file: top
# describe body: cart
# describe body: nested
# file: bottom
# before > beforeEach > first:1 > afterEach > beforeEach > second:1 > afterEach > beforeEach > nested beforeEach > third:0 > afterEach > after
```

`file: bottom` 이 어느 테스트보다 먼저 찍혔다. 이 파일처럼 맨 위에 `await` 가 없으면 파일이 끝까지 실행돼 등록이 끝난 뒤에 테스트가 돈다(맨 위에서 타이머를 `await` 한 파일에서는 그 사이에 먼저 등록한 묶음의 테스트가 돌았다). `second` 는 `items.length` 가 2 이리라 기대했지만 `beforeEach` 가 `items` 를 새 배열로 바꿔 1 이었고 실패했다. 테스트는 앞 테스트가 남긴 것에 기대면 안 되고, `beforeEach` 가 그 기댐을 끊어 준다. 안쪽 묶음의 테스트에는 바깥의 `beforeEach` 가 먼저, 안쪽의 것이 다음에 돈다. 묶음은 안의 테스트가 하나라도 실패하면 `not ok … failureType: 'subtestsFailed'` 로 적히지만 요약의 `tests` 에는 세지 않는다(이 실행은 `tests 3` · `suites 2` · `fail 1`).

테스트 안에서 `t.test(…)` 로 만드는 하위 테스트는 묶음과 달리 부모가 기다려 주지 않는다. `await` 없이 만들면 부모가 먼저 끝나 하위 테스트가 `failureType: 'cancelledByParent'` · `error: 'test did not finish before its parent and was cancelled'` 로 적혔다(문서: test — Subtests 「Any subtests that are still outstanding when their parent finishes are cancelled and treated as failures」).

### (8) 돌지 않는 테스트 — 파일 이름 무늬 · `skip` · `todo` · 깨진 import

경로를 주지 않은 `node --test` 는 지금 폴더 아래에서 이름이 무늬에 맞는 `.js` · `.cjs` · `.mjs` 파일만 테스트 파일로 돌린다. 무늬는 확장자를 뗀 이름이 `test` 인 것, `test-` 로 시작하는 것, `.test` · `-test` · `_test` 로 끝나는 것이고, 이름이 `test` 인 폴더 아래의 파일은 무늬와 상관없이 전부이며, `node_modules` 는 건너뛴다(문서: test v20.19.6 — Test runner execution model). 한 줄짜리 테스트를 열다섯 파일에 넣고 돌렸다.

```text
돈 파일 (tests 8 · exit=0)          돌지 않은 파일 (아무 줄도 나오지 않는다)
  sum.test.mjs   sum-test.mjs         Sum.Test.mjs   sumtest.mjs   sum.spec.mjs   sum.test.txt
  sum_test.mjs   test-sum.mjs         tests/anything.mjs   tests/helpers.mjs
  test.mjs       src/deep.test.mjs    node_modules/pkg/x.test.mjs
  test/anything.mjs   tests/test-data.mjs
```

대소문자가 다른 `Sum.Test.mjs`, 구분자가 없는 `sumtest.mjs`, 다른 관례의 `sum.spec.mjs` 는 조용히 빠진다. 거꾸로 `tests/test-data.mjs` 는 자료를 담으려던 파일이어도 `test-` 로 시작해 테스트 파일로 돈다. 폴더 이름 `tests` 는 `test` 가 아니므로 그 아래 파일은 무늬를 따른다. 최신 판(26.15.1)의 문서는 같은 무늬를 글롭 여섯 줄로 적고 TypeScript 확장자의 무늬를 더했다.

파일 안에서 테스트를 빼는 표시는 둘이다. `skip` 은 함수를 부르지 않는다. `todo` 는 함수를 부르지만 실패해도 실패로 세지 않고 종료 코드에도 닿지 않는다(문서: test — TODO tests 「are executed, but are not treated as test failures」).

```js
test("a plain", () => { assert.equal(1, 1); });
test("b skip option", { skip: "not on this platform" }, () => { assert.equal(1, 2); });
test("c todo failing", { todo: "rounding rule undecided" }, () => { assert.equal(1, 2); });
test("d todo passing", { todo: true }, () => { assert.equal(1, 1); });
test("e no body");
test("f only", { only: true }, () => { assert.equal(1, 1); });
```

```text
ok 1 - a plain
ok 2 - b skip option # SKIP not on this platform
not ok 3 - c todo failing # TODO rounding rule undecided
ok 4 - d todo passing # TODO
ok 5 - e no body
ok 6 - f only
# 'only' and 'runOnly' require the --test-only command-line option.
# tests 6 · pass 3 · fail 0 · skipped 1 · todo 2 · exit=0   (요약의 줄을 한 줄로 모았다)
```

`c` 는 `not ok` 로 찍혔는데 `fail` 은 0 이다. 몸이 없는 `test("e no body")` 는 통과다. `only` 는 `--test-only` 를 줘야 뜻이 있고, 주면 맨 위의 테스트 가운데 `only` 가 없는 것은 `# SKIP 'only' option not set` 으로 건너뛴다(`only` 를 단 테스트의 하위 테스트는 표시가 없어도 돈다 — 문서: test — `only` tests).

파일이 테스트에 닿기 전에 깨지면 테스트 이름이 하나도 나오지 않는다. 검사 대상이 내보내지 않는 이름을 import 한 파일은 파일 경로를 이름으로 한 실패 하나로 적혔다.

```text
# SyntaxError: The requested module './calc.mjs' does not provide an export named 'subtract'
not ok 1 - <dir>/e7/broken/missing-export.test.mjs
  failureType: 'testCodeFailure'
  exitCode: 1
  error: 'test failed'
```

그 파일의 테스트 둘은 요약의 `tests` 에 없다. 파일마다 자식 프로세스로 도는데, 자식이 0 으로 끝나면 통과이고 아니면 실패이며 파일이 `node:test` 를 쓰지 않아도 된다(문서: test — Test runner execution model 「If the child process finishes with an exit code of 0, the test is considered passing」). 그래서 테스트를 하나도 등록하지 않는 파일도 `ok` 한 줄로 세진다.

### (9) 실습의 테스트 파일 읽기 — 반복문이 만든 테스트와 메시지 인자

실습의 테스트 파일은 `describe` · `test` 와 `node:assert/strict` 의 `equal` · `deepEqual` · `ok` · `throws` 를 쓴다(이 저장소의 JavaScript · TypeScript 실습 테스트 파일에서 센 것). 같은 꼴의 파일을 일부러 틀린 구현에 돌렸다. 구현은 용량 0 을 막지 않고(`capacity < 0`), 가득 차기 전에 하나를 버린다(`size >= capacity`).

```js
describe("construction", () => {
  for (const capacity of [0, -1, 1.5, Number.NaN]) {
    test(`capacity ${capacity} is rejected`, () => {
      assert.throws(() => new LruCache(capacity), RangeError, "capacity must be an integer of 1 or more");
    });
  }
});

describe("eviction", () => {
  test("fills exactly to capacity before evicting", () => {
    const cache = filled(3, 1, 2, 3);
    assert.equal(cache.size, 3, "a cache of capacity 3 must hold 3 keys");
    assert.deepEqual(cache.keysInOrder(), [1, 2, 3]);
  });
});
```

```text
    not ok 1 - capacity 0 is rejected
      error: 'Missing expected exception (RangeError): capacity must be an integer of 1 or more'
    ok 2 - capacity -1 is rejected
    ok 3 - capacity 1.5 is rejected
    ok 4 - capacity NaN is rejected
    not ok 1 - fills exactly to capacity before evicting
      error: |-
        a cache of capacity 3 must hold 3 keys

        2 !== 3

      expected: 3
      actual: 2
```

(소스와 출력은 이 절이 쓰는 부분만 보였다.) `for` 가 `test` 를 네 번 불러 테스트 넷이 등록된다. 이름은 템플릿 리터럴이 만든 글이라 어느 입력이 어긋났는지가 이름에 나온다. 넷은 서로 따로 돌아 하나가 실패해도 나머지 결과가 남는다. 단언의 마지막 인자는 메시지다. 첫 실패의 `capacity must be…` 는 구현이 던진 글이 아니라 테스트를 쓴 사람이 적은 설명이고, 앞의 `Missing expected exception (RangeError)` 가 「던져야 하는데 아무것도 던지지 않았다」 는 사실이다. 둘째 실패에서는 메시지 아래에 `2 !== 3` 이 함께 찍혔다. 한 테스트 안에서는 첫 단언이 던지면 그 뒤의 단언(`deepEqual`)은 돌지 않는다.

메시지를 준 `equal` 의 글은 판마다 달랐다. Node 18.19.1 에서는 `error: 'a cache of capacity 3 must hold 3 keys'` 한 줄뿐이고 `2 !== 3` 이 없었다. `expected` · `actual` 줄은 두 판 모두에 있었다. 값은 메시지의 글이 아니라 이 두 줄에서 읽는다.

## 문법 — 형태와 규칙

| 꼴 | 뜻 |
|---|---|
| `import test from "node:test"` · `import { describe, test, it, before, after, beforeEach, afterEach } from "node:test"` | `node:` 를 붙여야만 가져올 수 있다(문서: test — 「only available under the `node:` scheme」) |
| `import assert from "node:assert/strict"` | 엄격 모드. `import assert from "node:assert"` 는 레거시 모드 |
| `test(이름, 함수)` · `test(이름, { skip, todo, only, timeout }, 함수)` | `timeout` 의 기본값은 `Infinity`(문서: test — `test()`) |
| `assert.equal(actual, expected, message)` | 엄격 모드에서 `Object.is`. 객체의 내용은 보지 않는다 |
| `assert.deepEqual(actual, expected, message)` | 구조를 견준다. 프로토타입도 본다 |
| `assert.ok(value, message)` | `value` 가 참 같은 값인지만 본다 |
| `assert.throws(fn, error, message)` · `await assert.rejects(promiseOrFn, error, message)` | `error` 는 클래스 · 정규식 · 객체 · 검증 함수 |
| `node --test` · `node --test 경로…` · `--test-reporter=spec` · `--test-name-pattern=정규식` · `--test-only` | 경로를 주면 그 파일은 이름 무늬와 상관없이 돈다 |

## 어디서 틀리나

1. **통과를 「검사했다」 로 읽는다** — 단언이 없거나 몸이 없는 테스트도 `ok` 다(동작 (1) · (8)).
2. **`assert.equal(기대값, 코드가 낸 값)` 으로 적는다** — 결과는 같지만 `actual` 과 `expected` 가 바뀌어 출력을 거꾸로 읽게 된다(동작 (2)).
3. **`node:assert` 에서 가져온다** — `'10'` 과 `10` 이 같다고 지나간다(동작 (3)).
4. **객체를 `equal` 로 견준다** — 내용이 같아도 던진다. 이 판의 글은 「Values have same structure but are not reference-equal」 이었다(동작 (3)).
5. **`assert.throws(fn)` 만 적거나 둘째 인자에 문자열을 준다** — 오타가 낸 `ReferenceError` 로도 통과한다(동작 (5)).
6. **`assert.rejects` 나 `.then` 안의 단언을 `await` 하지도 돌려주지도 않는다** — 테스트는 `ok` 로 적힌다(동작 (6)).
7. **테스트 파일 이름을 `*.spec.mjs` · `Sum.Test.mjs` 로 짓는다** — 찾지 못하고 아무 말도 없다(동작 (8)).
8. **`todo` 를 붙여 둔 실패를 잊는다** — `fail 0` · 종료 코드 0 으로 지나간다(동작 (8)).
9. **`assert.ok(list.length === 3)` 으로 값을 견준다** — 실패해도 `actual: false` · `expected: true` 만 나오고 길이가 몇이었는지는 없다. 값을 견줄 때는 `equal` 을 쓴다.

## 구현 세부사항 대 언어 보장

`node:test` 와 `node:assert` 는 ECMAScript 가 아니라 Node 의 내장 모듈이다. 그래서 「보장」 은 Node 문서가 적은 것까지다.

- **문서가 적은 것** — 통과와 실패의 세 규칙 · 실패가 있으면 종료 코드 1 · `skip` 과 `todo` 의 뜻 · 파일을 찾는 무늬 · 파일마다 자식 프로세스 · `AssertionError` 의 `actual` · `expected` · `operator` · `code` 프로퍼티 · 엄격 모드와 레거시 모드의 비교 방식 · `assert.throws` 의 둘째 인자.
- **판에 매인 것(이 글의 관찰)** — 리포터가 찍는 글자와 줄의 차례 · 기본 리포터(20 은 터미널이 아니면 `tap`, 23.0.0 부터 `spec`) · 메시지를 준 단언의 글에 값이 붙는지(18 은 안 붙고 20 은 붙는다) · `assert.ok` 의 기본 글(18 은 `false == true`, 20 은 단언의 식을 보여 준다) · 진단 줄의 머리(18 은 `# Warning:`, 20 은 `# Error:`) · `location` 의 꼴.
- **문서에 없는데 본 것** — 테스트는 모두 통과했는데 끝난 테스트의 처리되지 않은 거부로 자식이 1 로 끝나면 파일 이름의 `not ok` 줄이 하나 더 나온다 · `t.skip()` 뒤에 예외가 올라온 테스트는 `not ok … # SKIP` 으로 찍히고 `fail 0` 인데 종료 코드가 1 이었다. 문서는 `t.skip()` 뒤에 `return` 하라고만 적는다.
- **안정성** — 테스트 러너는 18 에서 실험적이었고 20.0.0 에서 안정이 됐다(문서: test — 머리의 변경 기록 「The test runner is now stable」).

## 언제 쓰고 언제 안 쓰나

- **쓴다** — 의존성을 더할 수 없거나 더하고 싶지 않은 곳. 사이트의 실습은 표준 라이브러리만 쓰므로 `node:test` 와 `node:assert` 다([cs/README.md](../../../../cs/README.md) 8절).
- **엄격 모드를 쓴다** — 레거시 모드는 문서가 「Legacy」 로 표시하고 `strictEqual` 을 쓰라고 적는다. 새 테스트에서 `node:assert` 를 그대로 가져올 까닭이 없다.
- **이 글이 맡지 않는 것** — 무엇을 검사할 것인가([cs/testing 02](../../../../cs/testing/02-good-unit-tests/2-summary.md)) · 테스트 대역([03](../../../../cs/testing/03-test-doubles/2-summary.md)) · 픽스처([11](../../../../cs/testing/11-test-data-and-fixtures/2-summary.md)). `node:test` 의 mock · 커버리지 · 스냅샷 · 워치 모드는 다루지 않았다.

## 핵심 문장

1. **테스트는 함수 하나이고, 예외가 올라오거나 돌려준 프라미스가 거부되면 실패다** — 단언이 없는 테스트는 통과한다.
2. **실패 블록은 `name` · `code` 로 종류를, `actual` · `expected` 로 값을, `stack` 의 첫 줄로 던진 자리를 읽는다** — `actual` 은 첫 인자다.
3. **`node:assert/strict` 의 `equal` 은 `Object.is`, `deepEqual` 은 프로토타입까지 보는 구조 비교다** — `node:assert` 의 것은 `==` 다.
4. **러너는 돌려준 프라미스만 기다린다** — `assert.rejects` 는 `await` 한다.
5. **`fail 0` 은 「돌린 테스트 가운데 실패로 센 것이 없다」 다** — 찾지 못한 파일 · `skip` · `todo` 는 그 수에 없다. `tests` 의 수와 `# SKIP` · `# TODO` 줄을 함께 본다.

## 관련 자료

- [Node.js 문서 — Test runner(v20.19.6)](https://nodejs.org/docs/v20.19.6/api/test.html) · [Assert(v20.19.6)](https://nodejs.org/docs/v20.19.6/api/assert.html) · [최신 판의 Test runner](https://nodejs.org/api/test.html)
- [32 — 오류 처리와 `Error`](../32-error-handling-and-error/2-summary.md) — `throw` 와 `Error` 의 하위 클래스. 여기는 그 예외를 러너가 어떻게 적는지.
- [37 — Promise 상태 모델](../37-promise-state-model/2-summary.md) · [39 — `async`/`await`](../39-async-await/2-summary.md) — 처리되지 않은 거부 · async 함수가 던지지 않고 거부를 돌려준다는 것.
- [33 — 동등성 세 종류](../33-equality-three-kinds/2-summary.md) — `==` · `===` · `Object.is`.
- 다른 언어의 같은 자리 — [Go 49](../../../go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/2-summary.md) · [Rust 58](../../../rust/syntax/58-testing-unit-integration-and-doc-tests/2-summary.md).

## 용어 풀이

- **테스트 러너(test runner)** — 테스트 파일을 찾아 테스트 함수를 부르고 결과를 모아 알리는 프로그램. 여기서는 `node --test`.
- **단언(assertion)** — 「이 값이 이래야 한다」 를 확인하고 아니면 예외를 던지는 호출. 예: `assert.equal(total, 3000)`.
- **`AssertionError`** — `assert` 가 던지는 예외. `actual` · `expected` · `operator` 를 갖는다.
- **TAP(Test Anything Protocol)** — 결과를 `ok N - 이름` · `not ok N - 이름` 줄로 적는 글자 형식.
- **훅(hook)** — 테스트 앞뒤에 러너가 불러 주는 함수. `before` · `after` · `beforeEach` · `afterEach`.
- **엄격 모드(strict assertion mode)** — `node:assert/strict`. 언어의 엄격 모드(`"use strict"`)와는 다른 것이다.

## 더 들어가면

- **mock 과 타이머** — `mock.fn` · `mock.method` · `mock.timers`. 문서의 Mocking 절. 이 글은 돌리지 않았다.
- **`t.plan(n)`** — 단언의 수를 미리 적어 「단언이 없는 통과」 를 막는 장치. `t.assert` 로 부른 단언만 센다(문서: test — `context.plan()` 「`t.assert` must be used instead of `assert` directly」). 20.19.6 에서 `t.plan(1)` 뒤에 `assert.equal(1, 1)` 만 부른 테스트는 `plan expected 1 assertions but received 0` 으로 실패했다.
- **프로세스 격리** — 최신 판(26.15.1)의 문서는 격리를 끄면 모든 파일이 한 프로세스에서 돌아 전역 상태가 섞일 수 있다고 적는다. 20.19.6 에는 그 선택지의 설명이 없다.

## 실행 환경

**기준 소스** — 열어서 읽은 것만. Node 저장소의 태그 아래 문서 원문(`doc/api/*.md`)을 받았다.
- `test.md`(v20.19.6) — 들머리의 세 규칙과 종료 코드 · Subtests · Skipping tests · TODO tests · `describe()` and `it()` aliases · `only` tests · Extraneous asynchronous activity · Test runner execution model · Test reporters · `test()` 의 옵션 · `before()` 등 훅 넷.
- `assert.md`(v20.19.6) — Strict assertion mode · Legacy assertion mode · Class: assert.AssertionError · `deepStrictEqual()` 의 Comparison details · `equal()` · `ok()` · `rejects()` · `strictEqual()` · `throws()`. `errors.md` · `cli.md`(v20.19.6) — `ERR_ASSERTION` · `ERR_TEST_FAILURE` · `--test` · `--test-only`. 소스 `lib/internal/test_runner/harness.js`(v20.19.6) — 끝난 테스트에서 온 거부의 처리.
- `test.md`(v18.19.1 · v26.15.1) — 안정성 표시 · 기본 리포터의 변경(v23.0.0) · 파일 무늬의 글롭 표기 · 프로세스 격리.
- Node 의 배포 목록(`dist/index.json`) — 2026-12-31 에 26.15.1 · 24.24.0 · 22.24.0 이 LTS 줄의 최신이고 20 줄의 마지막은 20.20.2, 18 줄의 마지막은 18.20.8 이다.

**실행 검증** — 이 글의 출력은 모두 리눅스 x86-64 에서 실제로 돌려 받았다(2026-12-31). Node 20.19.6 의 출력을 싣고 18.19.1 로 같은 파일을 다시 돌려 견줬다. 두 판이 달랐던 곳은 「구현 세부사항 대 언어 보장」 의 「판에 매인 것」 에 적은 것 가운데 기본 리포터를 뺀 다섯 가지이고, `ok` / `not ok` 의 판정과 요약의 수는 모든 파일에서 같았다. Node 22 이상은 이 머신에 없어 돌리지 않았다 — 최신 판의 것은 문서로만 적었다.

**사이트의 실습 러너** — `node:test` · `node:assert` 와 표준 라이브러리만 쓴다는 것은 [cs/README.md](../../../../cs/README.md) 8절이, `node --test` 로 돈다는 것은 [JavaScript 실습의 문제 글](../../../../cs/data-structure/10-lru-cache/practice/02-lru-cache-javascript/problem.md)이 적은 것이다. 러너의 Node 판과 리포터는 확인하지 못했다. 판이 다르면 출력의 글자가 이 글과 다를 수 있다.
