# language/29-interpreter-and-bytecode-vm — 인터프리터와 바이트코드 VM: 트리를 걷는 평가, 환경과 클로저, 스택 기계의 실행 루프 — 정리 (힌트)

## 해결하는 문제

[03](../03-parsing-grammars-ast/2-summary.md)은 소스를 AST로 만들었고, [04](../04-semantic-analysis-and-scopes/2-summary.md)는 이름이 어느 선언을 가리키는지 정했다. [22](../22-ir-and-optimization/2-summary.md)와 [23](../23-jit-tiered-compilation-and-warmup/2-summary.md)은 그 코드를 더 빠르게 만드는 이야기다.\
그 사이, **"그래서 프로그램은 어떻게 실제로 도는가"** 는 [01](../01-compile-interpret-jit/2-summary.md) 3절의 한 대목(바이트코드와 평가 루프)뿐이었다. 이 주제가 그 자리를 메운다 — 읽는 자리는 04 뒤, 05 앞이다.

AST가 손에 있다. 이것을 돌리는 길은 둘이다.

```text
  AST ──(가) 트리를 그대로 걸으며 값을 구한다──────────────▶ 결과
   │
   └──(나) 한 줄짜리 명령 열(바이트코드)로 번역 ─▶ 실행 루프가 한 명령씩 ─▶ 결과
```

- (가)가 *트리 워킹 인터프리터*, (나)가 *바이트코드 VM*이다.
  - *트리 워킹 인터프리터(tree-walk interpreter)*: 파싱이 끝난 AST를 가지와 잎 하나씩 따라가며 노드를 평가하는 구현(Crafting Interpreters 2.2.2).
  - *바이트코드 VM*: 가상의 기계를 위한 명령 열을 만들고, 그 기계를 소프트웨어로 흉내 내는 프로그램이 명령을 하나씩 실행하는 구현. 바이트코드 · 스택 머신의 뜻은 [01](../01-compile-interpret-jit/2-summary.md) 3절에 있다.

쉬운 예: 요리책 읽기.
- 레시피에 "소스는 12쪽 참조", 12쪽에 "육수는 30쪽 참조"가 있다. 읽는 사람이 쪽을 넘나들며, 어디까지 읽었는지를 손가락 여러 개로 짚고 있다(가).
- 미리 한 장짜리 작업 순서표로 풀어 적는다. "1. 육수 끓임 2. 소스에 육수 넣음 3. …". 부엌에서는 위에서 아래로 한 줄씩 읽는다. 중간 결과는 조리대에 올려 둔다(나).

똑같은 구조다.\
(가)는 만들기 쉽고, 손가락(호스트의 호출 스택)이 모자라면 멈춘다. (나)는 번역이라는 일이 한 번 더 들고, 그 대신 번역할 때 미리 해 둘 수 있는 일이 생긴다.

실무 예:
- 깊게 재귀하는 파이썬 코드가 `RecursionError: maximum recursion depth exceeded`로 죽는다. 같은 깊이의 재귀가 JVM 위에 직접 만든 수식 평가기에서는 `StackOverflowError`다.
- 소스 없이 `.pyc`만 넣은 이미지가 파이썬 판을 올린 뒤 `ImportError: bad magic number`로 뜨지 않는다.
- 순수 파이썬 `for` 문이 CPU 한 코어를 다 쓰는데, 같은 일을 `sum()`에 넘기면 몇 배 빠르다.

## 동작·원리

### 1. 트리를 걸으며 평가한다 — 자식 먼저, 그다음 나

```text
  1 + 2 * 3            eval(+)
        +               ├─ eval(1)        → 1
       / \              ├─ eval(*)
      1   *             │    ├─ eval(2)   → 2
         / \            │    ├─ eval(3)   → 3
        2   3           │    └─ 2 * 3     → 6
                        └─ 1 + 6          → 7
```

- 평가 함수 하나가 노드의 종류를 보고 갈린다. 자식을 재귀로 평가한 값을 받아 자기 일을 한다.
  - 이 차례가 *후위 순회*다. Crafting Interpreters 7장은 "each node evaluates its children before doing its own work"라고 적는다.
- 책은 노드 종류마다 메서드를 두는 방문자 패턴으로 쓴다([software-design/27](../../software-design/27-design-patterns-gof/2-summary.md)). 아래는 같은 일을 Java 21의 패턴 매칭 `switch`로 쓴 것이다(실험 A의 코드에서 추림).

```java
static Object eval(Node node, Env env) {
    return switch (node) {
        case Num x -> x.v();
        case Var x -> env.get(x.name());
        case Bin x -> {
            long a = (Long) eval(x.l(), env), b = (Long) eval(x.r(), env);
            yield switch (x.op()) { case '+' -> a + b; case '*' -> a * b; /* … */ };
        }
        case If x -> (Long) eval(x.c(), env) != 0 ? eval(x.t(), env) : eval(x.e(), env);
        case Fun x -> new Closure(x, env);
        case Call x -> { /* 2절 */ }
        // …
    };
}
```

- 눈여겨볼 것 둘.
  - **중간 값이 어디 있나** — `a`와 `b`는 `eval`의 지역 변수다. 곧 *호스트 언어의 호출 스택*에 있다. 계산이 깊어지면 호스트 스택이 깊어진다.
  - **제어 흐름이 무엇인가** — `If`는 호스트의 `? :`가, 반복은 호스트의 `while`이 맡는다. 인터프리터는 대상 언어의 제어 흐름을 호스트 언어의 제어 흐름으로 그대로 옮긴 것이다.

### 2. 환경 — 이름을 값에 묶는 사슬, 그리고 클로저

변수의 값은 *환경*에 있다. 환경 레코드와 스코프 체인의 뜻은 [07](../07-scope-closures-first-class-functions/2-summary.md) 1절에 있다. 여기서는 인터프리터가 그것을 어떻게 들고 다니는지만 본다.

```text
  let makeCounter = fun() { let n = 0; fun() { n = n + 1 } };
  let c1 = makeCounter();
  c1();

   전역 환경 { makeCounter, c1 }
        ▲ 부모
   makeCounter 호출의 환경 { n: 0 → 1 }      ← 호출이 끝났어도 남아 있다
        ▲ 부모                 ▲
   c1 호출의 환경 { }          └── c1 = 클로저(함수 본문, 이 환경을 가리킴)
```

- 환경 하나 = "이름 → 값" 해시 맵 + 바깥 환경을 가리키는 참조. Crafting Interpreters 8.5의 `Environment`가 이 꼴이다(`enclosing` 필드).
- **함수 값 = 본문 + 만들어진 자리의 환경.** 이것이 *클로저*다. 10.6절의 `LoxFunction`은 `declaration`과 `closure`(환경) 두 필드를 갖는다.
- **호출 = 새 환경을 만들고, 그 부모를 "함수가 만들어진 자리의 환경"으로 잡는다.** 부른 자리의 환경이 아니다.

```java
case Call x -> {
    Closure f = (Closure) eval(x.callee(), env);
    Env callEnv = new Env(f.env());            // 부모 = 정의된 자리의 환경
    for (int i = 0; i < x.args().size(); i++)
        callEnv.vars.put(f.fn().params().get(i), eval(x.args().get(i), env));   // 인자는 부른 자리에서 평가
    yield eval(f.fn().body(), callEnv);
}
```

- 이 한 줄(`new Env(f.env())`)이 정적 스코프를 만든다. 부모를 `env`(부른 자리)로 바꾸면 위 프로그램은 `n`을 찾지 못한다(실험 A).
- 비용: 변수를 읽을 때마다 사슬을 따라 올라가며 해시 맵을 뒤진다.
  - Crafting Interpreters 11장은 이것을 한 번만 하도록 고친다. 실행 전에 트리를 한 번 훑어, 변수의 쓰임마다 "환경을 몇 칸 올라가면 있나(hops)"를 적어 둔다. 정적 스코프에서는 같은 쓰임이 늘 같은 선언을 가리키기 때문이다. 04의 의미 분석이 하는 일의 한 조각이다.
  - 이 "미리 적어 둔다"를 끝까지 밀면 이름이 번호가 된다. 그것이 3절이다.

### 3. 번역 — 트리를 한 줄로 펴고, 이름을 번호로 바꾼다

같은 트리를 후위 순회하되, 값을 구하지 않고 **명령을 적는다.**

```text
  gen(+)                       적힌 명령
   ├─ gen(1)        →   0  CONST 0      ; 1
   ├─ gen(*)
   │    ├─ gen(2)   →   2  CONST 1      ; 2
   │    ├─ gen(3)   →   4  CONST 2      ; 3
   │    └─ 자기     →   6  MUL
   └─ 자기          →   7  ADD
                        8  RET
```

- 평가기의 `a + b` 자리에 `emit(ADD)`가 들어갔을 뿐, 걷는 차례는 같다. 번역기는 "값 대신 명령을 내놓는 평가기"다.
- 번역하면서 미리 해 두는 일이 셋이다.
  - **이름 → 칸 번호.** 함수가 선언한 변수에 0, 1, 2…를 매긴다. 실행 때는 `LOAD 1`처럼 배열의 칸을 바로 읽는다. 해시도 사슬도 없다.
  - **제어 흐름 → 점프.** `while`은 "조건, 거짓이면 끝으로 점프, 몸통, 처음으로 점프"가 된다. 끝의 주소는 몸통을 다 적어야 알므로, 빈칸으로 적어 두고 나중에 채운다.
    - *뒤채움(backpatching)*: 아직 모르는 점프 목적지를 비워 두고, 목적지가 정해진 뒤 돌아가 채우는 기법.
  - **없는 이름 찾기.** 번호를 매기려면 선언을 찾아야 한다. Mini처럼 모든 이름에 번호를 매기는 번역기는 못 찾으면 실행하기 전에 오류를 낸다(7절 — 전역을 실행 때 이름으로 찾는 언어는 다르다).

```text
  i = 0; s = 0; while (i < N) { s = s + i * 2; i = i + 1 }; s      (실험 C의 번역 결과에서 반복 부분 — `;` 와 `←` 뒤는 덧붙인 설명)

  10  LOAD           0        ; i          ← 반복의 처음
  12  CONST          2        ; N
  14  LT
  15  JUMP_IF_FALSE  38                    ← 38은 몸통을 다 적은 뒤에 채운 값
  17  LOAD           1        ; s
  19  LOAD           0        ; i
  21  CONST          3        ; 2
  23  MUL
  24  ADD
  25  STORE          1        ; s
  27  POP
  28  LOAD           0
  30  CONST          4        ; 1
  32  ADD
  33  STORE          0        ; i
  35  POP
  36  JUMP           10                    ← 뒤로 가는 점프(백엣지)
  38  …
```

- 트리 노드 하나는 이 실험에서 40바이트였다(종류 · 값 · 칸 번호 · 자식 포인터 둘). 위 프로그램 전체의 바이트코드는 44바이트다.
- Crafting Interpreters 14.1.1은 트리의 문제를 이렇게 적는다 — 노드마다 객체와 포인터가 붙고, 힙에 흩어져 "does bad things for spatial locality". 바이트코드는 "a dense, linear sequence"다. 캐시와 지역성은 [architecture/11](../../architecture/11-memory-hierarchy-and-locality/2-summary.md).

### 4. 실행 루프 — 꺼내고, 가르고, 실행한다

```java
for (;;) {
    int op = code[pc++];                                   // 꺼내기: pc는 벌써 다음 명령을 가리킨다
    switch (op) {                                          // 가르기
        case CONST -> stack[sp++] = consts[code[pc++]];    // 실행
        case LOAD  -> stack[sp++] = locals[code[pc++]];
        case STORE -> locals[code[pc++]] = stack[sp - 1];
        case MUL   -> { long b = (Long) stack[--sp]; stack[sp - 1] = (Long) stack[sp - 1] * b; }
        case JUMP  -> pc = code[pc];
        case JUMP_IF_FALSE -> { int target = code[pc++]; if ((Long) stack[--sp] == 0) pc = target; }
        // …
    }
}
```

- 트리 평가기에서 호스트 스택의 지역 변수였던 중간 값이, 여기서는 VM이 직접 든 배열 `stack`에 있다. 이것이 *피연산자 스택*이다([data-structure/03-stack](../../data-structure/03-stack/2-summary.md)).
- "어디까지 했나"는 호스트의 반환 주소가 아니라 정수 `pc` 하나다.
  - *가르기(dispatch)*: 명령 번호를 보고 그 명령을 구현한 코드로 가는 일. Crafting Interpreters 15장은 "We do that process for every single instruction, every single time one is executed"라서 VM에서 성능에 가장 민감한 곳이라고 적는다.
- **호출은 프레임을 하나 쌓는다.**

```text
  frames[]                       stack[] (피연산자)
  ┌───────────────────────┐
  │ fib   pc=17  locals[n] │ ◀─ 지금 실행 중
  ├───────────────────────┤
  │ fib   pc=17  locals[n] │     CALL: 지금의 pc를 자기 프레임에 적고, 새 프레임을 올린다
  ├───────────────────────┤     RET : 프레임을 내리고, 아래 프레임의 pc에서 이어 간다.
  │ main  pc=8   locals[…] │           결과 값은 피연산자 스택에 올린다   (pc 값은 예시)
  └───────────────────────┘
```

- *프레임*: 호출 한 번의 상태 묶음 — 그 함수의 지역 변수 칸들과 돌아갈 자리.
  - JVM 명세 2.6도 같은 꼴이다. "A new frame is created each time a method is invoked." 프레임마다 지역 변수 배열과 피연산자 스택이 있고, 두 크기는 컴파일 때 정해져 코드와 함께 온다.
  - 실제 CPU의 프레임([architecture/10](../../architecture/10-calling-convention-and-stack-frame/2-summary.md))과 같은 발상이다. 다른 점은 이 프레임들이 **VM이 든 배열**에 있다는 것이다.
- 그래서 대상 언어의 재귀 깊이가 호스트 스택과 끊긴다. 깊이의 상한은 VM이 정한 수(또는 힙)가 된다.
  - CPython도 이 길을 갔다. 3.11부터 파이썬 함수가 파이썬 함수를 부르면 C 평가 함수를 다시 부르지 않고 새 프레임을 만들어 그 안으로 "점프"한다. 문서는 "Most Python function calls now consume no C stack space"라고 적는다(What's New In Python 3.11).

### 실험 A: 같은 AST를 두 방식으로 — 값 · 일의 양 · 깊은 재귀

- 작은 언어 Mini(정수 · 변수 · 사칙과 `<` · `if` · `while` · 함수와 클로저)를 Java로 만들었다. AST는 손으로 조립했다(파서는 03의 몫). 평가기 `eval`과, 번역기 + 실행 루프 `run`이 같은 AST를 받는다. 카운터 프로그램은 2절의 것에 `c2`를 더해 `c1(); c1(); c2(); c1() * 100 + c2()`로 끝난다.

(실험, Temurin 21.0.5 · Linux 7.0 x86-64 · i7-13700HX, 2026-12-24)

```text
$ java -cp out Mini demo        (번역 결과를 찍는 줄은 생략)
# 1 + 2 * 3
트리: 7  (방문한 노드 5)
   0  CONST          스택 [1]
   2  CONST          스택 [1, 2]
   4  CONST          스택 [1, 2, 3]
   6  MUL            스택 [1, 6]
   7  ADD            스택 [7]
VM:   7
# counter
트리: 302
VM:   302
$ java -cp out Mini dynamic     (호출 환경의 부모를 바꿔 본다)
부모 = 부른 자리의 환경 → MiniError: undefined: n
부모 = 만들어진 자리의 환경: 302
$ java -cp out Mini count       (fib(20), 이어서 0부터 99999까지 도는 while 문)
트리 6765 — 노드 방문 218911, 해시 조회 98508 | VM 6765 — 명령 251750, 해시 조회 0, 최대 프레임 21
트리 9999900000 — 노드 방문 1400010, 해시 조회 600002 | VM 9999900000 — 명령 1700014, 해시 조회 0, 최대 프레임 1
$ java -cp out Mini deep        (down(n) = if (n < 1) 0 else 1 + down(n - 1), 일부 줄 생략)
트리 down(300) = 300
트리 down(1000) → java.lang.StackOverflowError (호스트 스택이 바닥남)
VM   down(100000) = 100000  (최대 프레임 100002)
VM   down(1000000) → MiniError: stack overflow: 프레임 200000개(상한 200000)
```

- 관찰 1 — 두 방식의 값이 같다. `1 + 2 * 3`의 피연산자 스택은 가장 깊을 때 3칸이다.
- 관찰 2 — VM이 실행한 명령 수는 트리의 노드 방문 수보다 **많다**(251750 > 218911). 트리에 없던 `POP` · `JUMP` · `RET` 같은 명령이 생기기 때문이다. 번역이 일의 "개수"를 줄여 주지는 않는다. 사라진 것은 해시 조회다(98508 → 0. VM 쪽 0은 센 값이 아니라, 실행 루프의 코드에 해시 맵이 아예 없다는 뜻이다).
- 관찰 3 — 트리 평가기는 대상 언어의 호출 한 번에 `eval`을 여러 겹 부른다(`Call` → `If` → `Bin` → `Call`). 기본 스택 크기의 JVM에서 깊이 300은 됐고 1000은 죽었다(3회 같음). `-Xss64m`을 주면 100000도 된다.
- 관찰 4 — VM은 프레임을 자기 배열에 쌓으므로 깊이 100000이 호스트 스택과 무관하게 돈다. 상한을 넘으면 호스트의 오류가 아니라 **VM이 만든 오류**로 끝난다. 이 오류는 대상 언어의 예외로 바꿔 줄 수 있다.
- 시간도 쟀다. 이 구현에서는 VM이 더 빠르지 않았다 — `fib(27)` 8회 가운데 뒤 5회가 트리 153~160 ms, VM 170~181 ms(한 번 더 돌린 실행의 뒤 3회는 트리 128~137 ms, VM 177~185 ms). 두 쪽 다 호스트 JVM의 JIT가 기계어로 바꾸고, 값을 `Long` 객체로 싸는 비용이 같이 들기 때문으로 **해석**한다(따로 확인하지 않음). "바이트코드면 빠르다"가 아니라는 것만 읽는다. 속도는 실험 C에서 따로 본다.

### 5. 스택 기계에서 클로저 — 프레임이 사라져도 살아야 하는 변수

트리 평가기에서는 클로저가 공짜였다. 환경이 처음부터 힙 객체였기 때문이다.\
VM은 지역 변수를 프레임의 칸에 둔다. 프레임은 `RET`에서 사라진다. `makeCounter`의 `n`은 어디에 두나.

```text
  (가) 상자(cell) — CPython · 실험의 Mini          (나) 업밸류(upvalue) — Lua 5.0

   makeCounter 프레임        힙                      스택           업밸류
   cells[0] ──────────────▶ ┌───┐                  ┌─────┐  열림   ┌──────┐
                            │ n │ ◀── inc 클로저    │  n  │ ◀────── │ ptr  │ ◀── 클로저
   프레임이 사라져도          └───┘     의 상자 배열   └─────┘         └──────┘
   상자는 남는다                                    변수가 범위를 벗어나면 값을 업밸류 안으로 옮긴다
                                                                    ┌──────┐
                                                             닫힘   │ n값   │ ◀── 클로저
                                                                    └──────┘
```

- (가) **붙잡힌 변수만 처음부터 힙의 상자에 둔다.** 번역기가 "안쪽 함수가 쓰는 바깥 변수"를 미리 가려낸다. 그 변수는 칸 대신 상자를 거쳐 읽고 쓴다(`LOAD_CELL` · `STORE_CELL`). 클로저를 만들 때는 값이 아니라 **상자 자체**를 넘긴다.
  - CPython이 이 꼴이다. 함수 객체의 `__closure__`는 "a tuple of cells that contain bindings for the function’s free variables"이고, 명령은 `MAKE_CELL` · `LOAD_DEREF` · `STORE_DEREF` · `COPY_FREE_VARS`다(Python 3.12 데이터 모델 · `dis` 문서).
- (나) **스택에 그대로 두다가, 필요해질 때 옮긴다.** Lua 5.0 논문 5절: 업밸류는 처음에 변수가 사는 스택 칸을 가리키고("open"), 변수가 범위를 벗어나면 값이 업밸류 안의 칸으로 옮겨 간다("closed"). 접근이 포인터를 거치므로 옮긴 것이 코드에는 보이지 않는다. 변수를 선언한 함수는 그동안 스택에서 직접 읽는다.
  - 여러 클로저가 한 변수를 함께 고칠 수 있도록, 변수 하나에 업밸류는 하나만 만든다. 열린 업밸류의 연결 리스트에서 찾아 다시 쓴다(같은 절).
  - Crafting Interpreters 25장이 (나)를 고른 까닭: 번역기가 한 번 훑는 식이라, `x`의 선언과 대입을 이미 적은 뒤에야 안쪽 함수가 `x`를 붙잡는다는 것을 안다. 적은 코드를 되돌아가 고칠 수 없으니 "붙잡히기 전까지는 보통 지역 변수처럼" 두는 길이 필요했다.
- (다) **값을 복사해 넣는다** — Java 람다. 변수가 바뀌지 않는다는 조건을 걸어 상자를 없앤다. [07](../07-scope-closures-first-class-functions/2-summary.md) 3절.
- 맞바꿈: (가)는 단순하고 번역기가 트리를 미리 한 번 더 훑어야 한다. 붙잡힌 변수는 읽을 때마다 한 번 더 건너간다. (나)는 붙잡히지 않은 동안 스택의 빠른 길을 쓰고, 함수가 끝날 때 "닫는" 일과 열린 업밸류 목록이 든다.

### 실험 B: 상자가 보인다 — Mini와 CPython 3.12

(실험, Temurin 21.0.5 — Mini의 번역 결과, 2026-12-24 · `←` 뒤는 덧붙인 설명)

```text
== makeCounter  (칸 [n], 상자 [n], 최대 스택 1)
   0  CONST          0    ; 0
   2  STORE_CELL     0    ; n
   4  POP
   5  CELL_REF       0    ; n        ← 값이 아니라 상자를 스택에 올린다
   7  MAKE_CLOSURE   0 1    ; inc    ← 상자 1개를 꺼내 클로저에 넣는다
  10  RET
== inc  (칸 [], 상자 [n], 최대 스택 2)
   0  LOAD_CELL      0    ; n
   2  CONST          0    ; 1
   4  ADD
   5  STORE_CELL     0    ; n
   7  RET
```

(실험, CPython 3.12.3 — 같은 카운터를 파이썬으로 쓰고 `dis`, 2026-12-24)

```text
1 2 1                                         ← c1(), c1(), c2()
co_cellvars(make_counter) = ('n',)
co_freevars(inc)          = ('n',)
c1.__closure__[0].cell_contents = 2
c1 과 c2 가 같은 상자인가: False
--- make_counter
              0 MAKE_CELL                1 (n)
              4 LOAD_CONST               1 (0)
              6 STORE_DEREF              1 (n)
              8 LOAD_CLOSURE             1 (n)
             10 BUILD_TUPLE              1
             14 MAKE_FUNCTION            8 (closure)
--- inc
              0 COPY_FREE_VARS           1
              4 LOAD_DEREF               0 (n)
              6 LOAD_CONST               1 (1)
              8 BINARY_OP                0 (+)
             12 STORE_DEREF              0 (n)
```

- 줄 번호 열과 `RESUME` · `LOAD_CONST <code object …>` · 반환 쪽 줄은 뺐다. 명령과 인자는 출력 그대로다(`←` 뒤는 덧붙인 설명).
- 관찰 1 — Mini의 `CELL_REF` + `MAKE_CLOSURE`와 CPython의 `LOAD_CLOSURE` + `BUILD_TUPLE` + `MAKE_FUNCTION`이 같은 일을 한다. 상자를 모아 함수 값에 붙인다.
- 관찰 2 — `make_counter`를 부를 때마다 `MAKE_CELL`이 새 상자를 만든다. 그래서 `c1`과 `c2`의 상자가 다르고(`False`), 세는 수도 따로다.
- 관찰 3 — `inc`의 첫 명령 `COPY_FREE_VARS 1`은 클로저가 든 상자를 새 프레임으로 옮긴다. Mini에서는 실행 루프가 프레임을 만들 때 같은 일을 한다. 바이트코드는 CPython의 구현 세부라 판마다 바뀐다(`dis` 문서) — 이름을 외우지 말고 자기 판에서 본다.

### 6. 가르기의 비용 — switch와 computed goto, 스택과 레지스터

명령 하나마다 "꺼내기 → 가르기"가 붙는다. 프로그램이 하려던 일(더하기 한 번)보다 이 준비가 클 수 있다.

```text
  switch 루프                               computed goto
  ┌──▶ op = *ip++                          L_ADD:  … ; goto *target[*ip++]  ──▶ 다음 명령의 코드로 바로
  │    범위 검사 → 표 → 간접 점프 (한 곳)     L_MUL:  … ; goto *target[*ip++]
  │      ├─ ADD: … ─┐                       L_LOAD: … ; goto *target[*ip++]
  │      ├─ MUL: … ─┤                       명령마다 자기 간접 점프를 갖는다
  └──────┴──────────┘ 루프 머리로 되돌아감
```

- *computed goto*: 레이블의 주소를 값(`&&레이블`)으로 받아 `goto *식;`으로 뛰는 GCC의 C 확장(GCC 13 설명서 6.3 "Labels as Values"). 주소를 배열에 모으면 점프 표가 되고, 명령의 끝에서 다음 명령의 코드로 곧장 뛴다. 표의 범위 검사는 없다. CPython 3.12는 컴파일러가 지원하면 이 방식을 쓴다 — `ceval_macros.h`의 `USE_COMPUTED_GOTOS`가 켜지면 `DISPATCH_GOTO()`가 `goto *opcode_targets[opcode]`가 된다([01](../01-compile-interpret-jit/2-summary.md) 3절).
- 간접 점프는 분기 예측기가 목적지를 맞혀야 싸다([architecture/18](../../architecture/18-pipelining-and-branch-prediction/2-summary.md)).
  - Ertl · Gregg(2003)는 효율적인 인터프리터에서 간접 분기가 실행된 명령의 3.2%~13%이고, 모의 실험한 여러 구성에서 실행 시간의 절반 넘게를 썼다고 보고했다.
  - Rohou 외(2015)는 그 뒤의 인텔 세대(Nehalem · Sandy Bridge · Haswell)에서 다시 재고, Haswell에서는 간접 분기 예측의 정확도가 인터프리터에 더는 결정적이지 않다고 결론 냈다. 논문 제목이 "Don't Trust Folklore"다. **몇 배라는 수는 CPU 세대와 인터프리터를 탄다.**
- 명령 **수**를 줄이는 길이 *레지스터 기계*다.
  - *레지스터 기반 VM*: 명령이 피연산자 스택 대신 프레임의 칸 번호를 직접 읽고 쓰는 VM. 실제 CPU의 레지스터가 아니라 프레임 안의 칸이다.
  - 스택 기계의 `c = a + b`는 `load a; load b; add; store c` 네 명령이다. 레지스터 기계는 `add a b c` 하나다(Crafting Interpreters 15장 설계 노트).
  - Lua 5.0 논문 7절: 4.0의 스택 기계(명령 49종)를 레지스터 기계(35종, 명령 하나 4바이트)로 바꿨다. 1부터 n까지 더하는 반복문 `sum`이 1.23초 → 0.54초가 됐다(Pentium 4, 그림 10). 논문은 값의 밀어 넣기 · 꺼내기가 줄어든 것을 까닭으로 들고, 명령이 커지고 해독이 복잡해지는 것을 대가로 든다.
  - 스택 기계는 번역기가 쉽다. 후위 순회로 적기만 하면 되고 "어느 칸에 둘까"를 정하지 않는다. JVM · CPython이 스택 기계다.

### 실험 C: 트리 · switch · computed goto (C, gcc 13)

- 3절의 반복문(N = 1000만)을 C로 만든 세 실행기로 돌렸다. 세 쪽 모두 변수는 칸 번호로 읽는다(해시 없음). 다른 것은 "트리를 재귀로 걷나 / 바이트 열을 `switch`로 가르나 / computed goto로 가르나"뿐이다.

(실험, gcc 13.3.0 `-O2` · Linux 7.0 x86-64 · i7-13700HX(절전 설정), 2026-12-24, 3회 실행 × 각 5라운드)

| 실행기 | 한 라운드의 시간(15개의 범위) | 반복 한 번에 하는 일 |
|---|---|---|
| 트리 평가(`eval` 재귀) | 1.012 ~ 1.062 s | 노드 방문 14 |
| 바이트코드 + `switch` | 0.937 ~ 0.993 s | 명령 17 |
| 바이트코드 + computed goto | 0.481 ~ 0.508 s | 명령 17 |

- 관찰 1 — 세 실행기의 결과 값은 같다(99999990000000). 트리 평가와 `switch` 루프가 거의 같다. 이 트리는 노드 23개(노드만 920바이트)라 통째로 캐시에 들어 있고, 차례로 할당해 흩어져 있지도 않다. 3절의 지역성 문제가 드러날 조건이 아니다.
- 관찰 2 — 같은 바이트코드인데 가르는 방식만 바꾸자 약 2배가 됐다. 이 실험에서는 "트리냐 바이트코드냐"보다 "실행 루프를 어떻게 짰나"가 더 컸다.
- 시간의 크기는 이 PC의 상태(절전 설정)에 묶인 값이다. 비율만 읽는다. 다른 CPU · 컴파일러에서는 비율도 달라질 수 있다(위의 Rohou 외).

### 7. 실행 전에 걸러 낸다 — 이름과 스택 깊이

번역 단계가 있으면 "돌려 보기 전에" 볼 수 있는 것이 생긴다.

(실험, Temurin 21.0.5 — Mini, 2026-12-24 · 출력에서 고른 줄, 뒤의 두 줄은 손으로 쓴 바이트코드 `CONST 0; ADD; RET`를 넣은 것)

```text
트리: if (1) 7 else x = 7  (x 는 평가되지 않아 오류가 없다)
번역: if (1) 7 else x → MiniError: undefined: x
검증 없이 실행 → java.lang.ArrayIndexOutOfBoundsException: Index -1 out of bounds for length 256
검증 → MiniError: verify(bad): pc=2 ADD — 스택에 1개, 2개 필요
```

- 트리 평가기는 **지나간 가지의 오류만** 본다. 없는 이름 `x`는 그 가지가 실행되는 날 터진다. Mini의 번역기는 가지를 모두 훑어 이름마다 칸 번호를 매기므로 실행 전에 잡는다. (트리 평가기 앞에 분석 단계를 따로 두어도 된다 — 2절의 hops 계산이 그런 단계다.)
  - 바이트코드로 번역하면 언제나 잡히는 것은 아니다. 전역을 실행 때 이름으로 찾는 언어는 번역기가 "전역일 것"으로 보고 넘긴다. CPython 3.12.3에서 `def g(c): return 7 if c else x`는 `x`가 없어도 번역되고 `g(1)`은 7을 낸다(실험 — `x`는 `LOAD_GLOBAL`이 된다). Crafting Interpreters의 clox도 이 오류를 실행 때에야 낸다(25장).
- 스택 기계의 명령은 "스택에 값이 몇 개 있다"를 믿고 돈다. 믿음이 깨지면 VM 자체가 망가진다.
  - Mini의 `verify`는 명령마다 스택 깊이를 따라가 본다. 점프로 갈리는 길은 작업 목록에 넣어 둘 다 본다. 부족하면 거절하고, 가장 깊은 값을 "최대 스택"으로 적어 둔다.
  - JVM이 이 일을 클래스를 연결할 때 한다. 명세 4.10은 링크 때 검증해 두면 인터프리터가 명령마다 할 비싼 검사를 뺄 수 있다고 적고, 그 첫 예로 "There are no operand stack overflows or underflows"를 든다. `max_stack`은 `Code` 속성의 한 칸이다. 클래스 파일의 생김새는 [28](../28-bytecode-reading-and-asm/2-summary.md).
  - CPython은 바이트코드를 검증하지 않는다. 저장소의 `bogus_code_obj.py`는 "Broken bytecode objects can easily crash the interpreter. This is not going to be fixed."라고 적는다. `.pyc`를 읽는 `marshal` 문서는 "not intended to be secure against erroneous or maliciously constructed data"라고 경고한다.

## 쓰이는 자료구조·알고리즘

- **트리의 후위 순회** — 평가도 번역도 같은 순회다. "후위 순회가 계산 순서를 준다"([data-structure/06-binary-search-tree](../../data-structure/06-binary-search-tree/2-summary.md)의 표현식 트리 대목). 재귀로 걷는 것은 깊이 우선 탐색이다([algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md)).
- **환경 사슬** — 해시 맵 + 부모 참조의 연결 리스트. [04](../04-semantic-analysis-and-scopes/2-summary.md) 2절의 "해시 테이블의 스택"이 실행 때의 모습으로 나타난 것이다. 번역은 이것을 배열 칸 번호로 바꾼다.
- **피연산자 스택과 프레임 스택** — 둘 다 배열 + 꼭대기 번호. [data-structure/03-stack](../../data-structure/03-stack/2-summary.md).
- **점프 표** — 명령 번호 → 코드 주소의 배열. `switch`는 컴파일러가 만들고, computed goto는 사람이 만든다.
- **상자(cell) · 업밸류** — 값 하나를 담는 힙 객체. 간접 참조 한 겹으로 "변수의 수명"을 "프레임의 수명"에서 떼어 낸다.
- **작업 목록으로 하는 깊이 계산** — 검증기가 갈림길마다 상태를 들고 따라가는 것은 데이터 흐름 분석의 작은 판이다([22](../22-ir-and-optimization/2-summary.md) 3절).

## 적용 — 풀어나가는 법

1. **내 런타임이 실제로 실행하는 것을 본다.** 추측하지 않는다.
   - Python: `python3 -m dis 파일.py` 또는 `dis.dis(함수)`. 반복 몸통의 명령 수, `LOAD_DEREF`(상자를 거치나) · `LOAD_GLOBAL`(전역을 찾나)을 본다.
   - Java: `javap -c -p 클래스`. 읽는 법은 [01](../01-compile-interpret-jit/2-summary.md) 3절과 [28](../28-bytecode-reading-and-asm/2-summary.md).
2. **"스택이 넘쳤다"면 어느 스택인지 가른다.**
   - 대상 언어의 프레임 상한(파이썬의 `RecursionError`, VM이 만든 오류) → 잡을 수 있고, 상한을 올릴 수 있다.
   - 호스트의 스택(JVM의 `StackOverflowError`, C 프로그램의 세그폴트) → 인터프리터 자신이 재귀로 도는 곳이다. 트리 평가기 · 재귀 하강 파서([03](../03-parsing-grammars-ast/2-summary.md) 장애 1)가 여기에 든다.
3. **인터프리터 위의 뜨거운 반복문은 "명령 수"로 본다.** 명령 하나마다 가르기 값이 붙으므로, 반복 한 번의 명령 수를 줄이거나 반복을 통째로 호스트 쪽(내장 함수 · C 확장)에 넘긴다(장애 3).
4. **작은 언어(규칙 식 · 템플릿 · 설정 식)를 직접 만들 때 고르는 차례.**
   - 트리 평가기로 시작한다(코드가 적다). 입력의 중첩이나 재귀 깊이를 믿을 수 없으면 먼저 깊이 상한을 두고, 그다음에 프레임을 직접 드는 꼴을 생각한다.
   - 같은 식을 수없이 다시 평가하면, 먼저 이름을 번호로 바꾸는 분석 단계를 둔다(실험 A에서 사라진 것이 해시 조회였다). 바이트코드는 그다음이다.
   - 호스트가 JIT를 가진 런타임이면 손으로 만든 바이트코드 루프가 더 빠르다는 보장이 없다(실험 A). 재 보고 정한다.

## 장애 시나리오와 대처

### 1. 깊은 재귀가 호스트 스택을 바닥낸다

- **현상**: 깊게 중첩된 입력이나 깊은 재귀에서만 요청이 죽는다. 얕은 입력은 멀쩡하다.
- **보이는 형태**: JVM 위의 트리 평가기라면 `java.lang.StackOverflowError`이고 스택 트레이스가 `eval` → `eval` → …로 반복된다. CPython이면 `RecursionError: maximum recursion depth exceeded`다(기본 상한 1000 — 실험 환경의 `sys.getrecursionlimit()`).
- **원인**: 트리 평가기는 대상 언어의 호출 · 중첩 한 겹마다 호스트의 프레임을 여러 개 쓴다. 실험 A에서 깊이 300은 됐고 1000은 죽었다. JVM 명세 2.5.2는 스레드의 계산이 허용된 것보다 큰 스택을 요구하면 `StackOverflowError`를 던진다고 정한다.
- **대처**: 급하면 스택을 키운다(`-Xss`, 실험에서 64 MB로 깊이 100000 통과). 뿌리는 둘 가운데 하나다 — 입력의 깊이에 상한을 두어 깔끔한 오류로 바꾸거나, 프레임을 인터프리터가 직접 들게 한다(실험 A의 VM). CPython 3.11 이상은 뒤쪽이라, 순수 파이썬 재귀는 상한만 올리면 깊이 200000도 돌았다(실험 환경 3.12.3). C로 만든 함수를 거치는 재귀는 3.12에서 다른 장치가 따로 막는다(What's New In Python 3.12).

### 2. 다른 판이 만든 바이트코드 — `bad magic number`

- **현상**: 파이썬 판을 올린(또는 내린) 뒤 특정 모듈만 import에 실패한다.
- **보이는 형태**: `ImportError: bad magic number in 'mod': b'\x00\x00\r\n'`(실험 환경 3.12.3에서 `.pyc`의 앞 2바이트를 바꿔 재현).
- **원인**: 바이트코드는 구현 세부라 판마다 명령이 바뀐다. 그래서 `.pyc`의 머리에 판을 나타내는 값이 있다 — `importlib.util.MAGIC_NUMBER`는 "The bytes which represent the bytecode version number"다. 소스가 옆에 있으면 인터프리터가 다시 번역해 쓰므로 드러나지 않는다(실험: 소스를 둔 채 캐시의 앞 2바이트를 바꾸자 오류 없이 돌았고 캐시가 새로 쓰였다). 소스 없이 `.pyc`만 배포했을 때 터진다.
- **대처**: 바이트코드는 그것을 돌릴 인터프리터와 같은 판으로 만든다(이미지 빌드 단계에서 그 이미지의 파이썬으로). 소스를 함께 넣는 편이 안전하다. 클래스 파일에서 닮은 증상(바이트코드를 읽는 라이브러리가 내는 `Unsupported class file major version`)은 [28](../28-bytecode-reading-and-asm/2-summary.md).

### 3. 순수 파이썬 반복문이 CPU 한 코어를 다 쓴다

- **현상**: 배치나 요청 하나가 느리고 프로세스의 CPU가 100%(한 코어)에 붙는다. I/O 대기는 없다.
- **보이는 형태**: 프로파일의 시간이 파이썬 함수의 반복문 줄에 몰려 있다. 호출하는 C 함수는 안 보인다.
- **원인**: 평가 루프는 명령 하나마다 꺼내고 가른다. 실험 환경(CPython 3.12.3)에서 1000만까지 더하는 `for` 문은 `dis`로 보면 반복 한 번에 명령 7개(`FOR_ITER` · `STORE_FAST` · `LOAD_FAST` · `LOAD_FAST` · `BINARY_OP` · `STORE_FAST` · `JUMP_BACKWARD`)였고 0.941~1.016초가 걸렸다. 같은 일을 `sum(range(N))`으로 하면 0.366~0.383초였다(각 5회). 반복이 C 안에서 돌아 가르기가 없어진다.
  - 실제로 가르는 수는 7보다 하나 적다. CPython 3.12는 이어진 `STORE_FAST` · `LOAD_FAST`를 한 명령 `STORE_FAST__LOAD_FAST`로 합쳐 두고 실행한다(`dis.dis(함수, adaptive=True)`로 보인다 — `specialize.c`의 `_PyCode_Quicken`). 7은 "번역된 명령의 수"로 읽는다.
- **대처**: 반복을 내장 함수 · 컴프리헨션 · 배열 연산 라이브러리로 옮겨 "반복 한 번의 바이트코드 수"를 줄인다. 그래도 모자라면 런타임을 바꾸는 문제다([01](../01-compile-interpret-jit/2-summary.md) · [23](../23-jit-tiered-compilation-and-warmup/2-summary.md)). 스레드를 늘리는 것은 답이 아닐 수 있다([15](../15-gil-and-runtime-constraints/2-summary.md)).

### 4. 믿을 수 없는 바이트코드를 읽어 들인다

- **현상**: 플러그인 · 캐시 · 업로드로 받은 "컴파일된 코드"를 불러온 프로세스가 이상하게 죽거나, 공격자가 고른 코드가 돈다.
- **보이는 형태**: 인터프리터 프로세스의 세그폴트, 또는 겉으로는 아무 일 없음.
- **원인**: 스택 기계는 번역기가 지킨 약속(스택 깊이 · 칸 번호 · 점프 목적지)을 믿고 돈다. 실험의 Mini는 약속을 어긴 세 명령으로 배열 밖을 읽었다. JVM은 연결할 때 검증해 이것을 거절하지만(명세 4.10), CPython은 검증하지 않는다. `marshal` 문서는 믿을 수 없는 곳에서 받은 데이터를 풀지 말라고 적는다.
- **대처**: 바이트코드를 신뢰 경계 밖에서 받지 않는다. 받는다면 소스로 받아 직접 번역하거나, 서명으로 출처를 확인한다. 직접 만든 VM이면 읽어 들일 때 검증 단계를 둔다(7절).

## 핵심 문장

- 트리 평가기는 대상 언어의 중간 값과 호출을 호스트의 호출 스택에 얹는다. 그래서 만들기 쉽고, 깊이가 호스트 스택에 묶인다.
- 클로저는 "함수 본문 + 만들어진 자리의 환경"이다. 호출 때 새 환경의 부모를 그 환경으로 잡는 한 줄이 정적 스코프를 만든다.
- 번역은 같은 후위 순회로 값 대신 명령을 적는 일이다. 일의 개수가 줄지는 않는다. 이름이 칸 번호로, 제어 흐름이 점프로 바뀌고, 실행 전에 오류를 볼 자리가 생긴다.
- 실행 루프는 명령마다 꺼내고 가른다. 프레임을 VM의 배열에 두므로 대상 언어의 재귀 깊이가 호스트 스택에서 떨어진다.
- 프레임이 사라져도 살아야 하는 변수는 힙의 상자로 옮긴다. 처음부터 상자에 두는 길(CPython)과 스택에 두다가 닫는 길(Lua의 업밸류)이 있다.
- 빠르기는 형식이 아니라 실행 루프의 짜임과 호스트가 정한다. 재 보고 말한다.

## 관련 주제·근거

- 선행
  - [03-parsing-grammars-ast](../03-parsing-grammars-ast/2-summary.md) — AST, 재귀 하강과 호스트 스택
  - [04-semantic-analysis-and-scopes](../04-semantic-analysis-and-scopes/2-summary.md) — 심벌 테이블 · 스코프 체인
  - [07-scope-closures-first-class-functions](../07-scope-closures-first-class-functions/2-summary.md) — 환경 레코드 · 무엇을 캡처하나 · Java의 값 복사
  - [01-compile-interpret-jit](../01-compile-interpret-jit/2-summary.md) 3절 — 바이트코드 · 스택 머신 · 평가 루프의 첫 소개
- 후속
  - [05-type-systems](../05-type-systems/2-summary.md) — 읽는 차례의 다음
  - [22-ir-and-optimization](../22-ir-and-optimization/2-summary.md) · [23-jit-tiered-compilation-and-warmup](../23-jit-tiered-compilation-and-warmup/2-summary.md) — 같은 코드를 더 빠르게
  - [28-bytecode-reading-and-asm](../28-bytecode-reading-and-asm/2-summary.md) — JVM 클래스 파일과 바이트코드를 읽고 쓰기
- 연결
  - [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md) · [architecture/18-pipelining-and-branch-prediction](../../architecture/18-pipelining-and-branch-prediction/2-summary.md) · [architecture/11-memory-hierarchy-and-locality](../../architecture/11-memory-hierarchy-and-locality/2-summary.md) · [15-gil-and-runtime-constraints](../15-gil-and-runtime-constraints/2-summary.md) — 바이트코드 사이에 스레드가 바뀌는 자리
- 문서·소스(모두 2026-12-24에 원문을 받아 읽음)
  - Robert Nystrom, 『Crafting Interpreters』 웹판 — 2.2.2(트리 워킹) · 7장(후위 순회) · 8.5(환경) · 10.6(클로저) · 11장(hops) · 14.1.1(트리의 지역성) · 15장(가르기 · 레지스터 기반 바이트코드 노트) · 24.3(호출 프레임) · 25.2~25.4(업밸류) <https://craftinginterpreters.com/contents.html>
  - Ierusalimschy · de Figueiredo · Celes, "The Implementation of Lua 5.0"(J.UCS 2005) — 5절(클로저와 업밸류) · 7절(레지스터 기계, 그림 10) <https://www.lua.org/doc/jucs05.pdf>
  - Python 3.12 문서 — `dis`(`MAKE_CELL` · `LOAD_CLOSURE` · `LOAD_DEREF` · `COPY_FREE_VARS`, 바이트코드는 구현 세부) <https://docs.python.org/3.12/library/dis.html> · 데이터 모델(`__closure__` · `cell_contents`) <https://docs.python.org/3.12/reference/datamodel.html> · `importlib.util.MAGIC_NUMBER` <https://docs.python.org/3.12/library/importlib.html> · `marshal` <https://docs.python.org/3.12/library/marshal.html> · What's New In Python 3.11("Inlined Python function calls") <https://docs.python.org/3.12/whatsnew/3.11.html> · 3.12(`sys.setrecursionlimit` 항목) <https://docs.python.org/3.12/whatsnew/3.12.html>
  - CPython v3.12.3 `Python/ceval_macros.h` — `USE_COMPUTED_GOTOS` · `DISPATCH_GOTO()` <https://github.com/python/cpython/blob/v3.12.3/Python/ceval_macros.h> · `Python/specialize.c` — `_PyCode_Quicken`(이어진 명령 합치기) <https://github.com/python/cpython/blob/v3.12.3/Python/specialize.c> · `Lib/test/crashers/bogus_code_obj.py` — 바이트코드 검증기를 두지 않는 까닭 <https://github.com/python/cpython/blob/v3.12.3/Lib/test/crashers/bogus_code_obj.py> · GCC 13.3 설명서 6.3 "Labels as Values" — `&&` · `goto *exp;` · 점프 표 <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Labels-as-Values.html>
  - JVMS SE 21 — 2.5.2(스택과 `StackOverflowError`) · 2.6(프레임) <https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html> · 4.7.3(`max_stack`) · 4.10(검증) <https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-4.html>
  - Ertl · Gregg, "The Structure and Performance of Efficient Interpreters"(JILP 5, 2003) — 초록 <https://www.jilp.org/vol5/v5paper12.pdf> · Rohou · Swamy · Seznec, "Branch Prediction and the Performance of Interpreters — Don't Trust Folklore"(CGO 2015) — 초록 <https://inria.hal.science/hal-01100647>
- 실험 목록(2026-12-24, Linux 7.0 x86-64 · i7-13700HX · 일반 사용자)
  - Mini(Java, Temurin 21.0.5): `1 + 2 * 3`의 스택 추적 · 카운터(두 방식 + 부모를 부른 자리로 바꾼 판) · 일의 양(fib(20) · loop(100000)) · 깊은 재귀(트리 100~100000, VM 100000 · 1000000, `-Xss64m`) · 번역 결과 보기 · 검증(없는 이름 · 스택 모자람) · 시간(fib(27) · loop(3e6) 각 8회, 2회 실행)
  - 세 실행기(C, gcc 13.3.0 `-O2`): N = 1000만, 3회 실행 × 5라운드. N = 1억으로도 한 번 돌렸고 비율이 같았다(트리 10.1~10.9초 · switch 9.4~9.8초 · computed goto 4.8~4.9초)
  - CPython 3.12.3: 카운터의 `dis`와 `__closure__` · `.pyc`의 매직 넘버 바꾸기 · `for` 문과 `sum(range)`(N = 1000만, 각 5회) · 재귀 상한(기본 1000, 100만으로 올린 뒤 깊이 200000) · 없는 이름을 쓰는 가지의 번역과 실행 · `dis`의 `adaptive=True`
  - 돌리지 않음: Lua의 업밸류와 레지스터 기계(논문의 설명과 수치를 인용), JVM의 검증 거절(명세 인용), 분기 예측 실패 수의 계측
