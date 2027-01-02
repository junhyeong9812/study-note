# js/syntax/53 — `node:test` 와 `assert`: 「예외가 올라오면 실패, 돌아오면 통과 — `actual` 은 첫 인자이고, `fail 0` 은 돌린 것 가운데 실패로 센 것이 없다는 뜻이다」 — 정답

출력은 모두 Node 20.19.6 에서 받았다. 실행마다 달라지는 `duration_ms` 줄, `---` · `...` 줄, Node 내부의 스택 줄은 뺐고 폴더 경로는 `<dir>` 로 바꿨다.

## 정답

### 1. `a` ok · `b` not ok(`RangeError`) · `c` ok · `d` not ok(`AssertionError`) · `e` not ok(`TypeError`) — `tests 5` · `pass 2` · `fail 3` · 종료 코드 1

**출력**

```text
ok 1 - a
not ok 2 - b
  error: 'not enough ink'
  code: 'ERR_TEST_FAILURE'
  name: 'RangeError'
ok 3 - c
not ok 4 - d
  error: |-
    Expected values to be strictly equal:

    0 !== 1

  code: 'ERR_ASSERTION'
  name: 'AssertionError'
  expected: 1
  actual: 0
not ok 5 - e
  error: "Cannot read properties of undefined (reading 'length')"
  code: 'ERR_TEST_FAILURE'
  name: 'TypeError'
# tests 5
# pass 2
# fail 3
exit=1
```

**왜 그런가**

- 러너는 테스트 함수에서 예외가 올라오면 실패, 그냥 돌아오면 통과로 적는다(정리 글 동작 (1)). `b` 는 검사 대상 `take` 가 던진 `RangeError` 가, `e` 는 `stock.cap` 이 `undefined` 라서 난 `TypeError` 가 올라왔다. 단언이 던진 것이 아니어도 러너에게는 같은 실패다.
- `c` 는 단언이 없다. `take("pen", 1)` 이 던지지 않았으므로 통과다. 이 통과는 「`take` 가 예외 없이 돌아왔다」 까지만 말하고 돌려준 값이 옳은지는 말하지 않는다.
- `d` 는 async 함수가 돌려준 프라미스가 거부돼 실패했다. 값이 0 인 까닭은 세 테스트가 모듈의 `stock` 하나를 함께 쓰기 때문이다. `a` 가 3 을 2 로, `c` 가 1 로, `d` 가 0 으로 줄였다. `d` 는 앞의 테스트가 몇 번 꺼냈는지에 기대고 있어, `c` 를 지우면 통과로 바뀐다. 테스트가 서로의 상태에 기대면 하나를 고칠 때 다른 것이 깨진다.

### 2. `withTax(1000)` 이 낸 값은 1100 — `actual: 1200` 은 테스트가 첫 인자에 적은 기대값이다 · 둘째 실패는 단언에 닿기 전의 `TypeError`

**왜 그런가**

- `actual` 은 단언의 첫 인자, `expected` 는 둘째 인자의 값이다(정리 글 동작 (2)). 이 테스트는 `assert.equal(1200, withTax(1000))` 으로 기대값을 앞에 적었다. 그래서 출력의 `actual: 1200` 이 기대값이고 `expected: 1100` 이 코드가 낸 값이다. `Math.round(1000 * 1.1)` 은 1100 이다.
- 고쳐 적으면 `assert.equal(withTax(1000), 1200)` 이다. 통과와 실패는 그대로지만 `actual: 1100` · `expected: 1200` 으로 찍혀 글자 그대로 읽힌다(바꿔 돌려 확인했다).
- 첫 실패는 `name: 'AssertionError'` · `code: 'ERR_ASSERTION'` 이다. 여기서는 단언이 두 값을 견줘 어긋났다는 뜻이다. 둘째 실패는 `name: 'TypeError'` · `code: 'ERR_TEST_FAILURE'` 다. 단언이 던진 것이 아니다. `order.items[0]` 이 `undefined` 라 `.price` 를 읽다가 던졌고, 그것은 `assert.equal` 의 인자를 만드는 도중이므로 단언은 불리지 않았다.
- 먼저 열 줄은 `stack` 의 첫 줄이다. 첫 실패는 7번 줄(단언의 줄 — 기대값 1200 이 옳은지와 `withTax` 의 세율을 본다), 둘째 실패는 12번 줄(빈 배열의 0번 원소를 읽은 줄 — 테스트의 준비가 틀렸다)이다.

### 3. 갈리는 줄은 넷 — `'10'`/`10` · `0`/`-0` · `undefined`/`null` · `[1, 2]`/`[1, '2']` 를 `node:assert` 만 지나보낸다

**출력**

```text
equal('10', 10)                 returns   throws
equal(0, -0)                    returns   throws
equal(NaN, NaN)                 returns   returns
equal(undefined, null)          returns   throws
deepEqual([1, 2], [1, '2'])     returns   throws
deepEqual({ n: 1 }, { n: 1 })   returns   returns
equal({ n: 1 }, { n: 1 })       throws    throws
```

**왜 그런가**

- `node:assert` 는 레거시 모드라 `equal` · `deepEqual` 이 `==` 로 견준다. `'10' == 10` · `undefined == null` 이 참이고, 배열의 원소 `2 == '2'` 도 참이다. `node:assert/strict` 는 같은 이름이 `strictEqual` · `deepStrictEqual` 로 동작하고 원시 값을 `Object.is` 로 견준다(정리 글 동작 (3)).
- `0` 과 `-0` 은 `==` 로도 `===` 로도 같지만 `Object.is` 로는 다르다. 그래서 엄격 모드만 던진다. `NaN` 끼리는 `Object.is` 로 같고, 레거시 모드의 `equal` 도 `NaN` 끼리는 같다고 따로 다룬다.
- 마지막 줄은 두 모듈이 모두 던진다. `equal` 은 어느 모드에서도 객체의 내용을 보지 않고, 따로 만든 두 객체는 `==` 로도 `Object.is` 로도 다르다. 내용을 견주는 것은 그 윗줄의 `deepEqual` 이다.
- 문자열 `'10'` 을 돌려주는 풀이는 `node:assert` 로 쓴 테스트가 놓친다. 첫 줄이 그 경우다.

### 4. `a` returns · `b` throws · `c` throws · `d` returns · `e` throws · `f` returns · `g` throws — `g` 의 `+   qty: 2` 가 `receipt` 의 값이다

**출력**

```text
a returns
b throws
c throws
d returns
e throws
f returns
g throws
Expected values to be strictly deep-equal:
+ actual - expected

  {
    name: 'pen',
+   qty: 2
-   qty: '2'
  }
```

**왜 그런가**

- `a` — 객체의 프로퍼티는 차례를 보지 않는다. `paid` 를 앞에 적어도 같다.
- `b` — 배열은 자리마다 견준다. 0번 자리가 `pen` 과 `ink` 로 다르다.
- `c` — 프로퍼티는 같지만 프로토타입이 다르다. `Money` 의 객체와 보통 객체다. `d` 는 둘 다 `Money` 라 같다.
- `e` — 값이 `undefined` 인 프로퍼티 `note` 가 한쪽에만 있다. 없는 것과 `undefined` 인 것은 다르다.
- `f` — `Set` 의 원소는 차례를 보지 않는다.
- `g` — 숫자 `2` 와 문자열 `'2'` 는 `Object.is` 로 다르다. diff 의 범례 `+ actual - expected` 에 따라 `+` 줄이 첫 인자(`receipt.lines[0]`)의 값이고 `-` 줄이 둘째 인자의 값이다(정리 글 동작 (4)).

### 5. `a` not ok · `b` ok · `c` ok · `d` ok · `e` not ok · `f` ok — `pass 4` · `fail 2` · 규칙이 없다고 알린 것은 `a` 와 `e`, 엉뚱한 예외에도 실패할 것은 `a` 뿐

**출력**

```text
not ok 1 - a
  error: 'Missing expected exception (RangeError).'
ok 2 - b
ok 3 - c
ok 4 - d
not ok 5 - e
  error: 'Missing expected exception: overdraft must be rejected'
ok 6 - f
# pass 4
# fail 2
```

**왜 그런가**

- `withdraw` 에는 잔액을 보는 줄이 없다. `withdraw(500)` 은 던지지 않고 -400 을 돌려준다. `a` 는 그것을 「예외가 없다」 로 알렸다.
- `e` 도 실패했지만 우연에 가깝다. 둘째 인자가 문자열이면 기대하는 예외가 아니라 메시지로 쓰인다(정리 글 동작 (5)). 그래서 `e` 는 예외의 종류를 보지 않는 단언이고, 예외가 아예 없었기 때문에 실패했다. 잔액을 넘으면 `TypeError` 를 던지도록 구현을 바꿔 돌리면 `a` 는 여전히 실패하고 `e` 는 통과한다(돌려 확인했다).
- `c` 는 통과했지만 `withdraw` 를 부르지 않았다. `withdrow` 는 없는 메서드라 `TypeError` 가 났고, 둘째 인자가 없는 `assert.throws` 는 그것을 받아들였다.
- `d` 도 통과했지만 `withdraw` 에 닿지 않았다. 콜백의 첫 줄 `new Account(-100)` 이 `RangeError` 를 던졌다. `assert.throws` 는 콜백의 어느 줄이 던졌는지 가리지 않는다.
- `withdraw` 가 던져서 통과한 것은 `b` 와 `f` 다. `b` 는 이름과 글까지 견줬다. `f` 는 `Error` 라고 넓게 적어 `RangeError` 가 아닌 다른 예외였어도 통과했을 테니 `b` 보다 약하다.
- 규칙을 확인하려 한 넷 가운데 규칙이 없음을 실패로 알린 것은 `a` 와 `e` 이고, 규칙이 요구하는 예외의 종류까지 지키는 것은 `a` 하나다. `c` 와 `d` 는 규칙이 있는 것처럼 통과했다.

### 6. `a` not ok · `b` ok · `c` not ok · `d` ok · `e` ok — 믿어도 되는 `ok` 는 `e` 뿐이다

**출력**

```text
not ok 1 - a
ok 2 - b
not ok 3 - c
  error: 'Missing expected rejection (RangeError).'
ok 4 - d
ok 5 - e
# Error: Test "b" at rate.test.mjs:14:1 generated asynchronous activity after the test ended. This activity created the error "AssertionError [ERR_ASSERTION]: Expected values to be strictly equal:\\n\\n1 !== 2\\n" and would have caused the test to fail, but instead triggered an unhandledRejection event.
# Error: Test "d" at rate.test.mjs:22:1 generated asynchronous activity after the test ended. This activity created the error "AssertionError [ERR_ASSERTION]: The error is expected to be an instance of "TypeError". Received "RangeError"\\n\\nError message:\\n\\nunknown currency" and would have caused the test to fail, but instead triggered an unhandledRejection event.
# pass 3
# fail 2
exit=1
```

**왜 그런가**

- 러너는 테스트 함수가 돌려준 프라미스만 기다린다(정리 글 동작 (6)). `a` 는 async 함수 안에서 `await` 했으므로 단언의 실패가 돌려준 프라미스의 거부가 됐다. `b` 는 `.then` 으로 만든 프라미스를 돌려주지 않았다. 함수는 곧바로 돌아왔고 러너는 통과로 적었다. 단언은 5밀리초 뒤에 실패했다.
- `c` 는 `assert.rejects` 가 돌려준 프라미스를 `return` 했다. `loadRate("KRW")` 는 거부되지 않으므로 「거부가 없다」 로 실패한다. 옳게 쓴 테스트다(기대가 틀렸을 뿐이다).
- `d` 는 async 함수지만 `assert.rejects` 앞에 `await` 가 없다. 함수가 돌려준 프라미스는 곧바로 이행돼 통과로 적혔다. 종류가 다르다는 것(`TypeError` 를 기대했는데 `RangeError`)은 테스트의 결과가 아니라 맨 아래 진단 줄 `# Error: Test "d" …` 에만 나타난다.
- `e` 는 `await` 했고 종류도 맞다. 믿어도 되는 통과다.
- 진단 줄이 있으면 통과라고 적힌 그 테스트를 다시 본다. 이 실행의 종료 코드는 다른 실패만으로도 1 이라 거짓 통과가 있다는 것을 따로 알려 주지 않는다. 어느 테스트가 거짓 통과인지는 진단 줄의 이름에서만 알 수 있다.

### 7. `B E 1 A E 2 A E I 3 A created=3` — `one` ok · `two` not ok · `three` ok · `tests 3` · `suites 2` · `fail 1`

**출력**

```text
    ok 1 - one
    not ok 2 - two
      error: |-
        Expected values to be strictly equal:

        1 !== 2

    # Subtest: inner
        ok 1 - three
    ok 3 - inner
not ok 1 - basket
  failureType: 'subtestsFailed'
# B E 1 A E 2 A E I 3 A created=3
# tests 3
# suites 2
# fail 1
```

**왜 그런가**

- `before` 는 묶음에 한 번(`B`), `beforeEach` 와 `afterEach` 는 테스트마다 돈다(`E … A` 가 세 번). 안쪽 묶음의 테스트 `three` 에는 바깥의 `beforeEach`(`E`)가 먼저, 안쪽의 것(`I`)이 다음에 돈다(정리 글 동작 (7)).
- `beforeEach` 가 테스트마다 `basket` 을 새 배열로 바꾼다. 그래서 `created` 는 3 이고, `two` 가 볼 때 `basket` 에는 자기가 넣은 `ink` 하나뿐이다. `two` 를 쓴 사람은 `one` 이 넣은 `pen` 이 남아 있다고 믿었다. 테스트는 앞 테스트가 남긴 것에 기대면 안 된다.
- `three` 는 바깥 훅이 비운 `basket` 에 안쪽 훅이 `cap` 을 넣어 길이가 1 이다.
- 묶음 `basket` 은 안의 테스트가 실패해 `not ok` 로 적히지만 요약의 `tests` 에는 세지 않는다. 묶음은 `suites 2`(`basket` · `inner`)로 따로 센다.

### 8. 도는 것은 `p1` · `p2` · `p3` · `p7` · `p8` — `tests 5` · `pass 3` · `fail 0` · `skipped 1` · `todo 1` · 종료 코드 0 · 일곱 가운데 `fail` 로 세지는 것은 없다

**출력**

```text
not ok 1 - p2 # TODO
ok 2 - p1
ok 3 - p7
ok 4 - p3 # SKIP
ok 5 - p8
# tests 5
# pass 3
# fail 0
# skipped 1
# todo 1
exit=0
```

**왜 그런가**

- 러너가 줍는 이름은 확장자를 뗀 이름이 `test` 이거나 `test-` 로 시작하거나 `.test` · `-test` · `_test` 로 끝나는 것, 그리고 폴더 `test` 아래의 모든 파일이다(정리 글 동작 (8)). `price.test.mjs` · `price-test.mjs` · `test-price.mjs` · `src/tax_test.mjs` · `test/fixtures.mjs` 가 맞는다.
- 돌지 않는 다섯: `price.spec.mjs` 는 무늬에 없는 관례다. `Price.Test.mjs` 는 대소문자가 다르다. `pricetest.mjs` 는 구분자가 없다. `tests/fixtures.mjs` 는 폴더 이름이 `test` 가 아니고 파일 이름도 무늬에 안 맞는다. `node_modules` 아래는 건너뛴다.
- `p2` 는 `todo` 라 실행되고 `not ok` 로 찍히지만 실패로 세지 않는다. `p3` 은 `skip` 이라 함수가 불리지 않는다.
- `assert.equal(1, 2)` 일곱 군데 가운데 다섯(`p4` · `p5` · `p6` · `p9` · `p10`)은 파일이 돌지 않았고, 하나(`p3`)는 건너뛰었고, 하나(`p2`)는 `todo` 로 세졌다. `fail` 은 0 이고 종료 코드도 0 이다. 돌지 않은 파일에 대해서는 출력에 아무 줄도 없다.

### 9. 테스트는 6 개 — 실패는 `limit 0 is rejected` 와 `holds up to the limit` · 고칠 곳은 `limit < 0` 과 `length > this.limit`

**출력**

```text
    not ok 1 - limit 0 is rejected
      error: 'Missing expected exception (RangeError): limit must be an integer of 1 or more'
    ok 2 - limit -1 is rejected
    ok 3 - limit 2.5 is rejected
    ok 4 - limit "3" is rejected
    not ok 1 - holds up to the limit
      error: 'Missing expected exception (RangeError): the third push must be rejected'
    ok 2 - pop returns the last pushed value
# tests 6
# suites 2
# pass 4
# fail 2
```

**왜 그런가**

- `for` 가 `test` 를 네 번 불러 `construction` 에 테스트 넷이 등록되고 `push and pop` 에 둘이 있다. 이름은 템플릿 리터럴이 만든다(`limit 0 is rejected` · `limit -1 is rejected` · `limit 2.5 is rejected` · `limit "3" is rejected`).
- 생성자의 조건은 `limit < 0` 이라 0 을 받아들인다. `-1` 은 이 조건에, `2.5` 와 `"3"` 은 `Number.isInteger` 에 걸린다.
- `error` 줄의 앞부분 `Missing expected exception (RangeError)` 가 일어난 일이다 — 던져야 하는데 아무것도 던지지 않았다. 콜론 뒤의 글은 `assert.throws` 의 셋째 인자, 곧 테스트를 쓴 사람의 설명이다. 구현이 던진 글이 아니다(구현의 글도 같은 문장이어서 헷갈리기 쉽다 — 구현은 던지지 않았다).
- `push` 의 조건은 `length > this.limit` 이라, 한도 2 인 스택에 둘이 들어 있을 때 `2 > 2` 가 거짓이어서 셋째를 받는다.
- `holds up to the limit` 에서 실행된 단언은 둘이다. `assert.equal(stack.size, 2)` 는 통과했고 `assert.throws` 가 던졌다. 한 테스트 안에서는 첫 실패에서 함수가 끝나므로 그 뒤의 `assert.deepEqual` 은 돌지 않았다(정리 글 동작 (9)).
- 고칠 곳: 생성자를 `limit < 1` 로, `push` 를 `length >= this.limit` 로 바꾼다. 앞의 것만 고쳐 돌리면 `pass 5` · `fail 1` 이 된다(돌려 확인했다).

### 10. `tests 4` · `pass 3` · `todo 1` — 지켜지지 않는 규칙은 (2) · (3) · (4) 이고, 맡은 테스트는 오타 · `todo` · 레거시 비교 · 돌지 않는 파일 때문에 알리지 못했다

**출력**

```text
ok 1 - ten percent off
ok 2 - rate over 100 is rejected
ok 3 - negative price is rejected
not ok 4 - rounds down # TODO decide the rounding rule
  error: "'846' == 845"
  code: 'ERR_ASSERTION'
  name: 'AssertionError'
  expected: 845
  actual: '846'
  operator: '=='
# tests 4
# pass 3
# fail 0
# todo 1
exit=0
```

**왜 그런가**

- 구현은 규칙 (1)만 지킨다. 음수 가격을 보지 않고(규칙 2), `Math.round` 로 반올림하며(규칙 3), `String(…)` 으로 문자열을 돌려준다(규칙 4).
- 규칙 (2) — `negative price is rejected` 는 `discont` 라는 없는 이름을 불렀다. `ReferenceError` 가 났고 둘째 인자가 없는 `assert.throws` 가 그것을 받아 통과했다. `discount` 는 불리지 않았다(정리 글 동작 (5)). 같은 규칙을 `RangeError` 까지 적어 확인하는 테스트가 `coupon.spec.mjs` 에 있지만 그 파일은 이름이 무늬에 맞지 않아 돌지 않았다(동작 (8)).
- 규칙 (3) — `rounds down` 은 실제로 실패했다(`not ok 4`). 그런데 `todo` 가 붙어 있어 `fail` 에 세지 않았고 종료 코드에 닿지 않았다.
- 규칙 (4) — `ten percent off` 는 `node:assert` 의 `equal` 로 견줬다. `'900' == 900` 이 참이라 통과했다(동작 (3)). 엄격 모드로 같은 것을 확인하는 `result is a number` 도 돌지 않는 파일에 있다.
- 알아챌 수 있었던 줄: `not ok 4 - rounds down # TODO` 와 그 아래의 `actual: '846'` · `operator: '=='` (값이 문자열이고 비교가 `==` 다), 요약의 `# todo 1`, 그리고 `# tests 4` — 쓴 테스트는 여섯인데 넷만 셌다.
- 고칠 곳: `coupon.spec.mjs` 의 이름을 무늬에 맞게 바꾼다(예: `coupon-rules.test.mjs`). `coupon.test.mjs` 는 `node:assert/strict` 에서 가져오고, `discont` 를 `discount` 로 고치며 둘째 인자로 `RangeError` 를 주고, `todo` 를 뗀다. `coupon.spec.mjs` 만 경로로 주어 돌리면 두 테스트가 모두 실패한다(`Missing expected exception (RangeError).` · `expected: 900` · `actual: '900'` — 돌려 확인했다).

## 실행 검증

이 파일의 출력은 Node 20.19.6 에서 실제로 돌려 얻었다. Node 18.19.1 로 같은 파일을 돌렸을 때 `ok` · `not ok` 의 판정과 요약의 수는 모두 같았고, 다른 것은 6번의 진단 줄(머리가 `# Warning:` 이고 테스트의 파일과 줄 번호가 없다)과 `location` 줄의 꼴뿐이었다. 출력을 낸 소스의 전문은 `1-question.md` 의 같은 번호 문항에 있다.
