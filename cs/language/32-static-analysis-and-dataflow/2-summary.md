# language/32-static-analysis-and-dataflow — 정적 분석과 데이터 흐름: 분석이 보는 것, 합류와 고정점, 건전함과 놓침의 트레이드오프 — 정리 (힌트)

## 해결하는 문제

[03](../03-parsing-grammars-ast/2-summary.md)이 소스를 AST로 만들었고 [04](../04-semantic-analysis-and-scopes/2-summary.md)가 이름마다 선언을 붙였다. 이 주제는 그 둘을 재료로 **실행하지 않고 프로그램의 동작을 묻는 도구**(린터 · 타입 검사기 · 컴파일러 경고 · 보안 분석기)가 실제로 무엇을 보고, 어디에서 틀리는지를 다룬다.\
04 뒤에 읽고 [05](../05-type-systems/2-summary.md)로 넘어간다. 완벽한 분석기가 없다는 증명과 건전 · 완전의 뜻은 [algorithm/41](../../algorithm/41-computability-and-halting/2-summary.md)이 다뤘고, 도구를 팀에 들이는 법(게이트 · 베이스라인)은 [engineering-practice/14](../../engineering-practice/14-quality-standards/2-summary.md) · [15](../../engineering-practice/15-security-standards/2-summary.md)가 다룬다. 여기서는 그 사이, 분석기의 안쪽만 본다.

- *정적 분석(static analysis)*: 프로그램을 실행하지 않고 코드를 읽어 실행 때의 성질을 알아내는 일. 컴파일러의 최적화([22](../22-ir-and-optimization/2-summary.md))도, 오류 찾기도, IDE의 "이 함수를 부르는 곳"도 같은 기술을 쓴다(Møller · Schwartzbach, *Static Program Analysis* 1.1절).
- *오탐 · 미탐*: 없는 결함을 있다고 하는 것, 있는 결함을 놓치는 것. 표와 건전(sound) · 완전(complete)의 뜻은 algorithm/41의 5절에 있다. 테스트는 입력 몇 개를 실제로 돌려 돌린 길만 안다. 가능한 길을 모두 따지려는 정적 분석은 대신 답에 "모른다"를 섞는다.

쉬운 예: 건물의 소방 점검을 불을 내지 않고 한다.
- 창고의 물건 딱지에서 "인화성"이라는 글자를 찾는다. 빠르지만 딱지를 떼면 못 찾는다.
- 도면을 보고 방마다 비상구가 있는지 센다. 방의 모양은 알지만 사람이 어느 차례로 지나가는지는 모른다.
- 사람이 지나가는 길을 도면 위에서 하나하나 따라가 본다. 문이 잠길 수 있는지 모르면 "잠길 수 있다"고 치고 따진다. 정확하지만 길이 많으면 끝이 없다.

똑같은 구조다.\
글자 찾기가 토큰과 AST의 모양 검사, 도면이 스코프와 타입, 길 따라가기가 데이터 흐름 분석이다. "모르면 잠긴다고 친다"가 근사이고, 어느 쪽으로 칠지가 이 주제의 끝에서 다루는 선택이다.

실무 예:
- 린터는 통과했는데 계산 결과가 `NaN`이다. 대입되지 않은 변수를 읽었다.
- 컴파일러의 판만 올렸는데 `-Werror` 빌드가 새 경고로 깨진다.
- 타입 검사가 오류 0개인데 운영에서 `TypeError: Cannot read properties of null`이 난다.
- 보안 분석기가 0건이라 했는데 이중 해제가 다른 파일의 함수를 거쳐 일어났다.

## 동작·원리

### 1. 분석이 보는 것 — 표현의 층

분석기는 소스 글자를 그대로 보지 않는다. 컴파일러의 앞 단계가 만든 표현 가운데 하나를 본다. 어느 표현을 보느냐가 그 분석이 **알 수 없는 것**을 정한다.

```text
  보는 표현              알 수 있는 것                      이 층만으로는 모르는 것
  ─────────────────────────────────────────────────────────────────────────────────────────
  글자 · 토큰            들여쓰기 · 금지된 낱말              낱말이 주석인지 코드인지
  AST (03)              "== 를 썼다" 같은 코드의 모양       이 이름이 어느 선언인가
  이름 · 스코프 (04)      안 쓰는 변수 · 선언 없는 이름        값의 형 · 실행의 차례
  타입 (05)              문자열에 숫자 연산을 했다            같은 형 안에서 값이 무엇인가
  제어 흐름 그래프 (22)   닿지 못하는 문장 · 반환 없는 길       그 길에서 변수가 가진 값
  데이터 흐름 (2절)       이 줄에서 대입됐나 · null 일 수 있나   함수 밖에서 일어난 일
  호출 그래프 · 별칭 (4절) 다른 함수 · 다른 이름을 거친 흐름      리플렉션 · eval · 네이티브 코드
```

- 책의 구분도 같다. AST는 "suitable for flow-insensitive analyses"이고, 문장의 차례가 중요한 분석은 프로그램을 제어 흐름 그래프로 본다(같은 책 2.4 · 2.5절). 기본 블록과 제어 흐름 그래프(CFG)의 정의는 [22](../22-ir-and-optimization/2-summary.md) 1절에 있다.
- 린터의 규칙이 서는 자리도 이 층이다. ESLint의 규칙은 AST를 걸으며 노드마다 불리는 함수의 묶음이고("while traversing the abstract syntax tree"), 필요하면 스코프 정보(`getScope` — "track references to variables")와 코드 경로를 받는다. 코드 경로는 "a control flow graph that execution can take through a program"이다(ESLint 문서 Custom Rules · Code Path Analysis).
- 아래 층일수록 실행에 가까운 것을 알지만, 그 표현을 만들고 따라가는 계산이 든다(4절).

### 실험 A: 한 파일, 층마다 다른 규칙

```javascript
function price(order, coupon) {
  var unused = order.items.length;
  if (order.total == null) {
    return 0;
    console.log('empty');
  }
  var rate;
  if (coupon) {
    rate = coupon.rate;
  }
  return order.total * rate;
}

function run(code) {
  eval(code);
  var again = eval;
  again(code);
  global['ev' + 'al'](code);
}
```

(실험, ESLint 6.4.0 · Node 18.19.1, 2026-12-31 · 설정 파일 없이 규칙 `eqeqeq` · `no-unused-vars` · `no-unreachable` · `no-eval` · `no-undef`만 켬 · 파일 끝의 `module.exports` 줄은 싣지 않음)

```text
   2:7   warning  'unused' is assigned a value but never used  no-unused-vars
   3:19  warning  Expected '===' and instead saw '=='          eqeqeq
   5:5   warning  Unreachable code                             no-unreachable
  15:3   warning  eval can be harmful                          no-eval
  16:15  warning  eval can be harmful                          no-eval
```

- 다섯 줄이 세 층에서 나왔다. `eqeqeq`는 AST의 모양, `no-unused-vars`는 스코프의 참조 목록, `no-unreachable`은 코드 경로다.
- `no-eval`은 15줄의 호출과 16줄의 `eval`이라는 이름의 참조를 잡았다. 17줄(`again(code)`)과 18줄(이름을 실행 중에 이어 붙임)은 잡지 못했다. 둘을 잡으려면 "이 변수에 지금 무슨 값이 들어 있나"를 따라가야 하고, 그것은 이 규칙이 보는 층 밖이다.
- 11줄도 조용하다. `coupon`이 없으면 `rate`는 대입되지 않은 채 곱해진다. 같은 파일을 불러 `price({items:[1], total:100}, null)`을 돌리니 `NaN`이 나왔다.
- 같은 함수에 형을 붙여 TypeScript 7.0.2(`tsc --strict`)에 넣으면 그 줄이 걸린다 — `error TS2454: Variable 'rate' is used before being assigned.` 이 판정에는 길마다 대입이 있었는지를 따지는 분석이 필요하다. 그것이 2절이다.

### 2. 데이터 흐름 분석의 틀 — 추상 값 · 전달 함수 · 합류 · 고정점

[22](../22-ir-and-optimization/2-summary.md) 3절은 데이터 흐름 분석을 CFG의 간선을 따라 사실을 퍼뜨려 더 안 바뀔 때까지 반복하는 방법이라고 적었다. 여기서는 그 부품 넷을 본다.

- *추상 값(abstract value)*: 실제 값을 몇 개의 묶음으로 줄인 것. "null인가"만 궁금하면 참조 하나의 값은 넷이면 된다.

```text
            MAYBE          ← 모른다 (null 일 수도, 아닐 수도)
           /     \
        NULL    NONNULL    ← 확실히 안다
           \     /
          UNREACHED        ← 아직 이 지점에 닿은 길이 없다
```

- 책의 부호 분석이 같은 꼴이다. 값을 양 · 음 · 0으로 묶고, 모를 때를 위해 "a special abstract value (⊤) representing “don’t know”"를 둔다(4.1절). 위로 갈수록 덜 아는 것이고, 이렇게 순서가 있고([math/03](../../math/03-sets-relations-orders/2-summary.md)의 부분 순서) 어느 값들이든 "모두보다 위인 가장 낮은 값"과 "모두보다 아래인 가장 높은 값"이 정해지는 집합을 *격자(lattice)*라고 부른다.
- *전달 함수(transfer function)*: 문장 하나가 추상 값을 어떻게 바꾸는가. `conn = null`은 들어온 값이 무엇이든 `NULL`을 내고, `conn = open()`은 `NONNULL`을 내고, 대입이 아닌 문장은 들어온 값을 그대로 낸다. 아직 닿은 길이 없는 문장은 대입이라도 `UNREACHED`로 둔다(시작 문장은 닿은 것으로 친다).
- *합류(join)*: 길 둘이 만나는 지점에서 두 값을 하나로 합치는 연산. `NULL`과 `NONNULL`이 만나면 `MAYBE`다. 분석이 정밀도를 잃는 첫째 자리가 여기다.
- *고정점(fixed point)*: 모든 노드에서 "들어온 값을 합류하고 전달 함수를 적용한 결과"가 지금 값과 같아진 상태. 반복문이 있으면 뒤의 값이 앞으로 돌아오므로 한 번 지나가서는 닿지 않는다.

```text
        [conn = null]                 NULL
              │
              ▼
     ┌─▶[while (tries > 0)]──────▶[use(conn)]
     │        │                    처음: NULL → 되돌아온 뒤: MAYBE
     │        ▼
     │   [if (ok())]───┐
     │        │        │
     │        ▼        │
     │  [conn = open()]│          NONNULL
     │        │        │
     │        ▼        ▼
     └──[tries = tries - 1]        NULL ⊔ NONNULL = MAYBE   (⊔ = 합류)
```

```java
static Nullness joinConservative(Nullness left, Nullness right) {
    if (left == Nullness.UNREACHED) return right;
    if (right == Nullness.UNREACHED) return left;
    return left == right ? left : Nullness.MAYBE;
}

// 작업 목록: 값이 바뀐 노드의 다음 노드만 다시 계산한다 (실험 B · C의 코드에서 조건 간선을 거르는 줄과 횟수 · 출력 줄을 뺐다)
while (!worklist.isEmpty()) {
    int current = worklist.poll();
    Nullness in = Nullness.UNREACHED;
    for (Edge edge : edges) {
        if (edge.to() == current) in = join.apply(in, out[edge.from()]);
    }
    Nullness result = transfer(nodes.get(current), in);
    if (result == out[current]) continue;          // 안 바뀌었으면 퍼뜨리지 않는다
    out[current] = result;
    for (Edge edge : edges) {
        if (edge.from() == current && !worklist.contains(edge.to())) worklist.add(edge.to());
    }
}
```

- **끝나는 까닭.** 들어오는 값이 위로 가면 합류와 전달 함수의 결과도 위로 가거나 그대로다(*단조*, monotone). 그래서 값은 격자에서 위로만 움직이고, 격자의 높이는 유한하다. 위 격자에서 한 노드의 값은 많아야 두 번 오른다. 책의 고정점 정리도 이 둘(monotone · "finite height")을 조건으로 둔다(4.4절). 구간처럼 높이가 끝없는 격자를 쓰면 반복이 끝나지 않을 수 있어, 값을 일부러 크게 건너뛰는 *넓히기(widening)*를 쓴다(6.2절).
- 격자와 프로그램 분석을 이은 것은 Kildall(1973), Kam과 Ullman(1977)의 연구다(책 4장 들머리). 분석이 건전하다는 것의 뜻을 언어의 의미와 이어 따지는 이론이 Cousot 부부가 1970년대에 낸 *추상 해석(abstract interpretation)*이다(12장 들머리). 이 논문들은 이 글에서 직접 읽지 않았다.

### 실험 B: 작업 목록이 고정점에 닿기까지

위 그림의 프로그램을 노드 6개 · 간선 7개로 적어, 위 코드의 분석기로 돌렸다. 변수는 `conn` 하나만 따라간다.

(실험, 직접 쓴 `MiniFlow.java` · OpenJDK 21.0.5 Temurin, 2026-12-31 · 줄 하나가 노드 하나의 계산 한 번 · 두 번 돌려 출력이 같음)

```text
  conn = null        in=UNREACHED out=NULL      changed
  while (tries > 0)  in=NULL      out=NULL      changed
  if (ok())          in=NULL      out=NULL      changed
  conn = open()      in=NULL      out=NONNULL   changed
  tries = tries - 1  in=MAYBE     out=MAYBE     changed
  use(conn)          in=NULL      out=NULL      changed
  while (tries > 0)  in=MAYBE     out=MAYBE     changed
  if (ok())          in=MAYBE     out=MAYBE     changed
  use(conn)          in=MAYBE     out=MAYBE     changed
  conn = open()      in=MAYBE     out=NONNULL   
  tries = tries - 1  in=MAYBE     out=MAYBE     
```

- 노드는 6개인데 계산은 11번이다. `tries = tries - 1`의 값이 `MAYBE`가 되자 반복문의 머리가 다시 계산됐고, 그 변화가 `use(conn)`까지 다시 퍼졌다.
- 첫 번째로 지나갈 때 `use(conn)`은 `NULL`이었다. 한 번만 지나가고 멈추는 분석은 "반복문을 한 번도 돌지 않은 길"만 본 셈이다.
- 마지막 두 줄은 값이 바뀌지 않아 더 퍼뜨리지 않았다. 작업 목록이 비면 그것이 고정점이다. 결론은 "`use(conn)`에서 `conn`은 `MAYBE`"다. 한 번도 `ok()`가 참이 아니면 실제로 null이므로 맞는 경고다.

### 3. 방향과 합치는 법 — 앞 · 뒤, may · must

"사실의 집합"을 퍼뜨리는 데이터 흐름 분석은 방향과 합치는 법으로 네 종류로 나뉜다(책 5.8절).

```text
                 앞으로(지나온 일을 안다)           뒤로(앞으로 일어날 일을 안다)
  may  (∪)      reaching definitions              live variables
                이 값은 어느 대입에서 왔을 수 있나     이 값이 뒤에서 읽힐 수 있나
  must (∩)      available expressions             very busy expressions
                이 식은 어느 길로 와도 계산돼 있나     이 식은 어느 길로 가도 계산되나
```

- *may 분석*: "그럴 수 있다"를 모은다. 길이 만나면 합집합이다. 책의 말로 "computes an over-approximation of the set of facts that hold"다.
- *must 분석*: "어느 길로 와도 그렇다"만 남긴다. 길이 만나면 교집합이다. "computes an under-approximation"이다.
- 실험 A에서 `tsc`가 답한 물음(읽기 전에 대입됐나)이 forward · must의 꼴이고, Java의 확정 대입이 그 분석이다. 책은 초기화된 변수 분석을 "We need definite information, which implies a must analysis"라고 적고(5.9절), Java 명세는 같은 것을 말로 적는다 — 대입이 "on every possible execution path to the access"에 있어야 한다(JLS 21 16장).
- **어느 쪽으로 틀려도 되는가는 결과를 쓰는 쪽이 정한다.** 책 1.2절: 근사가 보수적이라는 것은 "all errors lean to the same side, which is determined by our intended application"이다.
  - 최적화는 틀린 사실을 받으면 프로그램의 뜻을 바꾼다. 그래서 "상수다"는 확실할 때만 말하고 나머지는 "모른다"로 둔다(같은 절 — "Program analyses that are used for optimizations typically require soundness"). 검증 도구는 결함을 놓치지 않으면 건전하다고 하고 헛경고는 낼 수 있다. 자동 테스트 도구는 보고한 오류가 모두 진짜면 건전하다고 하고 놓칠 수 있다(같은 절). 같은 낱말이 반대쪽을 가리킨다.

### 실험 C: 합류를 바꾸면 틀리는 방향이 바뀐다

프로그램 둘을 같은 분석기에 넣는다. `retry`는 실험 B의 것이다(진짜 결함). `flagged`는 같은 `flag`로 두 번 갈린다(결함 없음) — `conn = null; if (flag) conn = open(); log(); if (flag) use(conn);`

분석기는 셋이다. 보수적 합류(2절의 코드), 낙관적 합류(둘 중 하나라도 `NONNULL`이면 `NONNULL`로 친다), 그리고 보수적 합류를 `flag`가 참인 길과 거짓인 길로 나눠 따로 돌리는 것이다.

(실험, 같은 `MiniFlow.java` · OpenJDK 21.0.5, 2026-12-31 · `transfers`는 노드 계산 횟수)

```text
retry   / conservative join : use(conn) sees MAYBE    -> WARN   (transfers=11)
retry   / optimistic join   : use(conn) sees NONNULL  -> silent (transfers=11)
retry   / split by flag     : use(conn) sees MAYBE    -> WARN   (transfers=22)
flagged / conservative join : use(conn) sees MAYBE    -> WARN   (transfers=6)
flagged / optimistic join   : use(conn) sees NONNULL  -> silent (transfers=6)
flagged / split by flag     : use(conn) sees NONNULL  -> silent (transfers=12)
```

- 보수적 합류는 진짜 결함을 잡았고 결함 없는 코드에도 경고했다. `log()` 앞에서 두 길을 합치며 "`flag`가 참인 길에서만 `NONNULL`"이라는 짝을 잃었기 때문이다.
- 낙관적 합류는 헛경고를 없앴고 진짜 결함도 놓쳤다. 고친 것은 한 줄(합류)이고, 바뀐 것은 틀리는 방향이다.
- 길을 나눈 분석은 둘 다 맞혔다. 값은 계산 횟수 두 배다. 나누는 조건이 n개면 갈래는 2ⁿ개까지 는다.

### 4. 정밀도의 축 — 차례 · 경로 · 호출 문맥 · 별칭

분석이 헛경고를 내는 까닭은 대개 아래 넷 가운데 하나를 뭉갰기 때문이다. 하나를 살리면 대개 계산이 는다.

- **차례(흐름 민감, flow-sensitive).** 문장의 차례를 보는가. 책 3.5절의 예에서 `x = alloc 17; x = 42; return x + 87;`은 실행하면 문제가 없는데 차례를 보지 않는 타입 분석은 거절한다 — "the order of execution of the program instructions is abstracted away". TypeScript의 좁히기(narrowing)는 타입 검사에 차례를 들인 것이다. 문서는 이것을 "control flow analysis"라 부르고, 변수가 "can be observed to have a different type at each point"라고 적는다(Handbook, Narrowing).
- **경로(경로 민감, path-sensitive).** 합류에서 잃는 짝을 지키는가. 책 7장: 경로 민감과 관계 분석은 "preserving correlations that would otherwise be lost by joins"에 관한 것이다. 실험 C의 셋째 분석기가 이것의 가장 작은 꼴이다.
- **호출 문맥(문맥 민감, context-sensitive).** 같은 함수를 부르는 곳들을 따로 보는가. 책 8.2절의 예에서 `f(z) { return z*42; }`를 `f(0)`과 `f(87)`로 부르면, 문맥을 보지 않는 분석은 `z`를 "모른다"로 합치고 두 결과도 모두 "모른다"가 된다. 한 호출에서 들어간 값이 다른 호출의 반환 자리로 나오는 길("interprocedurally invalid paths")을 따라가기 때문이다. 책은 덧붙인다 — "Although the analysis is still sound, the resulting loss of precision may be unacceptable."
- **별칭(alias)과 힙.** 두 이름이 같은 칸을 가리키는가. `*x = 42; *y = -87; z = *x;`에서 `z`의 값은 `x`와 `y`가 같은 곳을 가리키는지에 달렸다(책 11장 들머리). 실행 중의 칸은 끝없이 많으므로 분석은 "이 `alloc` 자리에서 만든 칸 전부"를 하나로 친다(*할당 지점 추상화*, 11.1절). 결과는 "sets that may be too large but never too small"이 되게 잡는다.
- **부를 대상.** `x.m()`이 어느 구현을 부르는지도 분석으로 정한다([17](../17-dispatch-and-polymorphism-mechanics/2-summary.md)의 동적 디스패치). 선언된 형의 하위 클래스 전부를 후보로 두는 것부터 실제로 만들어진 클래스만 남기는 것까지 굵기가 여럿이다(책 10.5절).
- **값이 아니라 출처를 퍼뜨리는 분석.** 보안 분석기는 같은 틀로 "이 값이 사용자 입력에서 왔는가"를 퍼뜨린다(*테인트 추적, taint tracking*). CodeQL 문서는 함수 안의 흐름(local)과 함수 · 객체의 속성을 넘는 흐름(global)을 나누고, 뒤쪽이 "typically more time and energy intensive"라고 적는다. 어려운 점으로 든 것도 위의 축과 같다 — 소스가 없는 라이브러리, 실행 때 정해지는 호출 대상, 별칭(About data flow analysis). 인젝션에서의 쓰임은 [security/18](../../security/18-injection/2-summary.md).

### 실험 D: 같은 코드, 도구마다 다른 답

```c
int compute(int key);

int correlated(int flag, int key) {   /* (가) 읽는 길에서는 대입돼 있다 */
    int value;
    if (flag) value = compute(key);
    puts("work");
    if (flag) return value;
    return 0;
}

int real_bug(int key) {               /* (나) key 가 0 이하면 대입 없이 읽는다 */
    int value;
    if (key > 0) value = compute(key);
    return value;
}

int always(void) {                    /* (다) 어느 길에도 대입이 없다 */
    int value;
    return value + 1;
}
```

(실험, gcc 13.3.0 · clang 18.1.3 · OpenJDK 21.0.5 `javac`, 2026-12-31 · `경고` = 그 함수에 초기화 경고가 나옴, `—` = 안 나옴 · `javac` 줄은 (가)와 같은 꼴의 Java 메서드)

```text
                                              (가) correlated   (나) real_bug   (다) always
  gcc -O0 -Wall                                    —               —            경고
  gcc -O1 -Wall  ·  gcc -O2 -Wall                  —              경고           경고
  clang -Wall (-O0 · -O1 · -O2 같음)               —              경고           경고
  clang -Wall -Wconditional-uninitialized         경고             경고           경고
  gcc -O0 -fanalyzer  ·  clang --analyze           —              경고           경고
  javac                                           오류
```

- **`gcc -O0`은 진짜 결함 (나)를 놓쳤다.** GCC 문서: `-Wmaybe-uninitialized`는 "only possible in optimizing compilation, because otherwise GCC does not keep track of the state of variables". 이 경고의 분석은 최적화 단계 안에 있다. 문서는 그래서 경고가 나는 변수가 "depend on the precise optimization options and version of GCC used"라고 적는다.
- **clang은 최적화 수준과 상관없이 같았다.** 코드를 만들지 않고 앞단만 돌리는 `-fsyntax-only`로도 같은 경고가 나왔다. 최적화 단계에 기대지 않고 판정한다는 뜻이다. (나)의 경고는 `-Wsometimes-uninitialized`이고 글은 "is used uninitialized whenever 'if' condition is false"였다. `-Wall`로는 나오지 않던 `-Wconditional-uninitialized`를 따로 켜자 (가)에도 "may be uninitialized when used here"가 났다 — 실험 C의 보수적 합류와 같은 답이다.
- **javac는 (가)를 컴파일하지 않는다.** `error: variable conn might not have been initialized`. 명세가 조건식의 값을 보지 않기로 정했기 때문이다(algorithm/41의 실험과 같은 규칙 — "the values of expressions are not taken into account in the flow analysis", JLS 16장. `true` 같은 상수식과 `&&` · `||` · `? :`는 따로 다룬다). 헛경고를 오류로 만든 대신 이 판정은 어느 Java 컴파일러에서나 같다.
- **경로를 따라가는 두 분석기는 (가)에 조용하고 (나)를 잡았다.** GCC 문서는 `-fanalyzer`를 "coverage-guided symbolic execution"이라 하고 Clang 문서는 Static Analyzer를 "path-sensitive, inter-procedural analysis based on symbolic execution technique"이라고 적는다.

같은 분석기의 **보는 범위**도 돌렸다. 구조체의 버퍼를 `release()`가 해제하고 부른 쪽이 한 번 더 해제한다. `release()`를 같은 파일에 둔 것과 다른 파일에 둔 것 둘이다.

(실험, gcc 13.3.0 `-fanalyzer`, 2026-12-31 · 셋째 줄은 `-shared -fPIC`로 링크까지 했고 `own.c`의 경고도 함께 나온다)

```text
gcc -fanalyzer -c own.c                        own.c:10:5: warning: double-‘free’ of ‘b.data’ [CWE-415] [-Wanalyzer-double-free]
gcc -fanalyzer -c caller.c                     (경고 없음)
gcc -fanalyzer -flto own.c caller.c elsewhere.c  caller.c:8:5: warning: double-‘free’ of ‘b.data’ [CWE-415] [-Wanalyzer-double-free]
```

- 같은 결함인데 `release()`의 몸이 다른 파일에 있으면 조용했다. 컴파일러는 파일 하나씩 보고, 그 파일에 없는 함수가 무엇을 하는지 모른다. 링크 때 전체를 보게 하자(`-flto` — [25](../25-lto-pgo-and-binary-size/2-summary.md)) 경고가 나왔다.
- 모르는 함수를 무엇으로 쳤는지도 돌려 볼 수 있다. `malloc`한 버퍼를 해제하지 않고 돌아오는 함수에는 누수 경고가 났는데, 돌아오기 전에 몸을 모르는 `release_elsewhere(&b)`를 부르게 하자 조용해졌다(`gcc -fanalyzer`와 `clang --analyze`가 같았다). "아무 일도 안 한다"고 쳤다면 여전히 누수다. 두 도구는 넘겨준 칸에 무슨 일이든 있었을 수 있다고 보고, 그 칸에 대해 알던 것을 버렸다.
- 알던 것을 버린 뒤가 갈린다. 확실할 때만 말하는 도구는 조용해져서 놓치고, "모르면 경고"하는 도구는 헛경고가 는다. 이 선택이 5절이다.

### 5. 건전함과 놓침 — 누가 무엇을 고르나

완벽한 분석기는 없고(algorithm/41), 그래서 도구마다 어느 쪽으로 틀릴지를 고른다. 고른 것은 대개 문서에 적혀 있다.

```text
  도구 · 분석                      고른 것                                   까닭
  ──────────────────────────────────────────────────────────────────────────────────────────
  최적화의 분석 (22)                 틀린 사실을 말하지 않는다                  틀리면 프로그램의 뜻이 바뀐다
  바이트코드 검증기 (29)             놓치지 않는다                             보안의 경계다
  javac 확정 대입                   놓치지 않는다 · 멀쩡한 코드도 거절          언어의 규칙이라 예측할 수 있어야 한다
  gcc -fanalyzer · go vet          놓치기도 하고 헛경고도 낸다                 결함을 찾는 도구이지 증명기가 아니다
  TypeScript                       일부러 놓친다                             쓰기 편함과의 균형
  전체 프로그램 분석 (보안 분석기)     대부분 넉넉하게, 몇 기능은 없는 셈 친다       넉넉하게만 잡으면 결과가 쓸모없다
```

- GCC 문서의 `-fanalyzer`: "It is neither sound nor complete: it can have false positives and false negatives. It is a bug-finding tool, rather than a tool for proving program correctness."
- `go vet`의 문서: "Vet uses heuristics that do not guarantee all reports are genuine problems"이고, 모든 문제를 검사하지도 않으므로 "guidance only"로 쓰라고 적는다(Go 1.27.1 `cmd/vet/doc.go`).
- TypeScript 설계 목표의 "하지 않을 것" 셋째: "Apply a sound or "provably correct" type system. Instead, strike a balance between correctness and productivity."(TypeScript 위키 Design Goals)
- **리플렉션 · `eval` · 네이티브 코드.** Livshits 외(CACM 2015)는 실제로 쓰이는 전체 프로그램 분석 도구 가운데 일부러 건전하지 않은 선택을 하지 않은 것을 하나도 알지 못한다고 적는다. 흔한 꼴은 이렇다 — 대부분의 기능은 가능한 동작을 모두 넣어 넉넉하게 잡고, 몇 기능은 일어나지 않는 셈 친다. "A practical analysis, therefore, may pretend that eval does nothing, unless it can precisely resolve its string argument at compile time." 논문은 이런 분석에 *soundy*라는 이름을 붙이고, 무엇을 뺐는지 밝히라고 요구한다. 표로 든 것에는 C/C++의 `setjmp`/`longjmp`와 포인터 연산, Java · C#의 리플렉션과 JNI, JavaScript의 `eval`과 동적 코드 로딩이 있다. 건전하게만 잡지 않는 까닭도 같은 글에 있다. 모든 기능을 건전하게 넣으면 "destroys the precision of the analysis"이고, 정밀도를 잃으면 결과가 커져 규모도 감당하지 못한다.

### 실험 E: 타입 검사기가 고른 낙관

함수를 부르면 그 함수가 무엇이든 바꿀 수 있다. 좁혀 둔 타입을 호출 뒤에도 믿을 것인가? TypeScript 팀의 메모는 물음을 이렇게 적는다 — "When a function is invoked, what should we assume its side effects are?" 호출마다 좁힌 것을 전부 버리는 비관("pessimistic")과 아무것도 안 바뀐다고 치는 낙관("optimistic")을 들고 "Both of these seem to be bad"라고 적는다. 비관은 null 검사 뒤에 함수 하나를 부른 흔한 코드에 오류를 내고, 낙관은 호출이 실제로 값을 바꾸는 코드에서 틀린다(TypeScript 이슈 #9998 "Trade-offs in Control Flow Analysis"). 아래에서 `tsc`는 낙관 쪽으로 움직인다.

```typescript
type Session = { user: string | null };
const current: Session = { user: 'kim' };
function logout(): void { current.user = null; }

function greet(session: Session): string {
  if (session.user !== null) {
    logout();
    return session.user.toUpperCase();
  }
  return 'guest';
}

function first(names: string[]): string {
  return names[0].toUpperCase();
}
```

(실험, TypeScript 7.0.2 `tsc --strict` · Node 18.19.1, 2026-12-31 · `tsc`의 오류는 0개 · 아래는 만들어진 JS를 돌린 출력)

```text
greet(current) -> TypeError: Cannot read properties of null (reading 'toUpperCase')
first([])      -> TypeError: Cannot read properties of undefined (reading 'toUpperCase')
```

- `greet`에서 검사기는 `logout()`이 `session.user`를 바꾸지 않는다고 쳤다. `session`과 `current`가 같은 객체라는 것(별칭)도, `logout`의 몸도 따지지 않았다.
- `first`는 다른 구멍이다. 배열의 번호 접근은 형이 `string`이다. `--noUncheckedIndexedAccess`를 더하자 같은 줄에 `error TS2532: Object is possibly 'undefined'.`가 났다. 건전함의 일부가 켜고 끄는 설정으로 나와 있다.
- 낙관은 반대쪽으로도 틀린다. 전역 변수 `token`이 `'alpha'`임을 확인한 뒤 `nextToken()`(안에서 `token = 'beta'`)을 부르고 `token === 'beta'`를 견주는 코드에, 같은 `tsc`가 `error TS2367: This comparison appears to be unintentional because the types '"alpha"' and '"beta"' have no overlap.`를 냈다. 실제로는 참이 되는 비교다.

## 쓰이는 자료구조·알고리즘

- **제어 흐름 그래프** — 정점 = 기본 블록, 간선 = 점프. [22](../22-ir-and-optimization/2-summary.md) 1절 · [data-structure/08](../../data-structure/08-graph/2-summary.md). 같은 그래프 위에서 무엇을 세느냐가 커버리지([testing/16](../../testing/16-coverage-and-its-limits/2-summary.md))와 순환 복잡도([software-design/52](../../software-design/52-complexity-metrics/2-summary.md))다.
- **격자와 합류** — 부분 순서와 그 위의 "둘 다보다 위인 가장 작은 것". [math/03](../../math/03-sets-relations-orders/2-summary.md).
- **작업 목록(큐)** — 값이 바뀐 노드의 이웃만 다시 넣는다. [data-structure/04](../../data-structure/04-queue-deque/2-summary.md). 책 5.3절은 전부를 돌아가며 다시 계산하는 방식에서 작업 목록으로 줄여 가는 차례를 보인다.
- **비트 집합** — may · must 분석의 "사실의 집합"은 변수나 식마다 한 비트로 두면 합집합 · 교집합이 낱말 단위 연산이 된다. [data-structure/18](../../data-structure/18-bitset/2-summary.md).
- **심벌 테이블 · 호출 그래프** — 스코프 층의 규칙은 심벌 테이블의 참조 목록을 쓴다([04](../04-semantic-analysis-and-scopes/2-summary.md) 2절). 함수 사이의 분석은 호출 그래프에서 서로 부르는 함수 묶음(강한 연결 요소 — [algorithm/18](../../algorithm/18-scc/2-summary.md))을 한 덩어리로 다룬다.

## 적용 — 풀어나가는 법

### 1. 경고를 읽는 차례

1. **어느 층의 규칙인가.** 모양(AST) · 이름 · 타입 · 흐름 · 경로 가운데 어디인지 규칙의 문서에서 찾는다. 층을 알면 그 규칙이 볼 수 없는 것을 안다(1절의 표).
2. **may인가 must인가.** "might not have been initialized"는 "초기화되지 않는 실행이 있다"가 아니다. "초기화됐다고 보이지 못했다"이다. "may be used uninitialized"도 같다. 경고의 문장이 분석의 방향을 말해 준다.
3. **헛경고라면 무엇을 뭉갰나.** 합류에서 잃은 짝인가(실험 C), 모르는 함수인가(실험 D의 둘째), 별칭인가(실험 E). 까닭을 알면 고칠 자리가 정해진다.
4. **끄기 전에 구조를 바꾼다.** 2번 항목의 방법이다. 규칙을 끄는 일과 억제 주석의 운용은 [engineering-practice/14](../../engineering-practice/14-quality-standards/2-summary.md)의 적용에 있다.

### 2. 분석이 따라올 수 있게 쓴다

분석이 잃는 자리(합류 · 호출 · 별칭)를 코드에서 없애면 헛경고와 놓침이 함께 준다.

```typescript
function greet(session: Session): string {
  const user = session.user;      // 다른 이름으로는 바꿀 수 없는 지역 상수로 옮긴다
  if (user !== null) {
    logout();
    return user.toUpperCase();
  }
  return 'guest';
}
```

(실험, TypeScript 7.0.2 `tsc --strict` · Node 18.19.1, 2026-12-31 · 실험 E의 `greet`만 위처럼 바꿈 · `tsc` 오류 0개)

```text
greet(current) -> KIM
```

- 좁힌 대상이 객체의 속성에서 지역 상수로 바뀌었다. `logout()`이 무엇을 하든 `user`는 바뀌지 않으므로 검사기의 낙관이 사실이 됐다.
- 같은 생각의 다른 꼴: 같은 조건으로 두 번 가르지 않고 한 번의 `if`–`else` 안에서 대입과 사용을 끝낸다(실험 D의 (가)). 값이 없을 수 있음을 형에 넣는다(`Optional` · `T | null` — [software-design/24](../../software-design/24-types-as-invariants/2-summary.md)). 더미 값으로 초기화해 경고만 지우는 것은 진짜 누락까지 가린다(algorithm/41 적용).

### 3. "0건"을 읽는 법 — 도구가 보지 않은 것의 목록

경고가 없다는 것은 "이 도구가 본 범위와 고른 근사 안에서 못 찾았다"이다. 아래를 차례로 확인한다.

- **범위**: 파일 하나인가, 프로그램 전체인가(실험 D의 `-flto`). 라이브러리의 소스가 들어갔나. 프레임워크가 리플렉션으로 부르는 진입점을 도구가 아는가.
- **뺀 기능**: 리플렉션 · `eval` · 동적 로딩 · 네이티브 호출을 어떻게 다루는지 문서에서 찾는다(5절의 soundy).
- **설정**: 최적화 수준에 달린 경고인가(실험 D). 타입 검사기의 엄격함 옵션이 켜져 있나(실험 E의 `--noUncheckedIndexedAccess`). `any`와 형 단언이 검사를 끈 자리는 어디인가.
- **모델**: 테인트 추적은 "어디가 입력이고 어디가 위험한 쓰임인가"의 목록에 기댄다. 목록에 없는 프레임워크의 입력은 입력으로 보이지 않는다. 0건으로 닫을 수 없는 성질은 테스트 · 런타임 검사 · 타입 구조로 따로 막는다([testing/16](../../testing/16-coverage-and-its-limits/2-summary.md)).

## 장애 시나리오와 대처

### 1. 컴파일러를 올리자 `-Werror` 빌드가 깨진다

- **현상**: 코드를 고치지 않았는데 CI가 `error: ‘value’ may be used uninitialized [-Werror=maybe-uninitialized]`로 실패한다. 디버그 빌드에서는 나지 않는다.
- **보이는 형태**: 최적화를 켠 빌드에서만, 또는 특정 컴파일러 판에서만 난다.
- **원인**: 이 경고의 분석이 최적화 단계 안에 있다. 인라이닝과 분기 정리가 달라지면 분석이 보는 그래프가 달라진다(실험 D — GCC 문서가 경고가 최적화 옵션과 판에 달렸다고 적는다).
- **대처**: 경고가 가리킨 길을 실제로 따져 진짜면 고치고, 헛경고면 구조를 바꾼다(적용 2). 흐름 분석에 기대는 경고는 `-Werror`에서 빼고(`-Wno-error=maybe-uninitialized`) 경고로만 둔다. 컴파일러 판은 고정하고 올릴 때 경고의 변화를 따로 본다.

### 2. 분석 0건인데 다른 파일을 거친 결함이 운영에 나갔다

- **현상**: 분석기를 통과한 코드에서 이중 해제 · null 역참조가 난다.
- **보이는 형태**: 결함의 두 끝이 서로 다른 파일(모듈 · 서비스)에 있다. 한 파일로 합치면 분석기가 잡는다.
- **원인**: 분석이 번역 단위 하나만 봤다(실험 D의 둘째). 몸을 모르는 함수에 넘긴 칸은 해제됐는지 알 수 없어, 분석기가 아무 말도 하지 않았다.
- **대처**: 전체를 보게 돌린다(`-flto`, 전체 프로그램 분석). 그럴 수 없으면 경계에 계약을 적는다 — 소유권을 형이나 주석(속성)으로 드러내 분석이 함수 몸 없이도 알게 한다. C에서는 런타임 검사([20](../20-undefined-behavior-and-memory-safety/2-summary.md)의 ASan)로 겹쳐 막는다.

### 3. 타입 검사는 통과했는데 `TypeError`

- **현상**: `tsc --strict` 오류 0개인 코드가 운영에서 `Cannot read properties of null`을 낸다.
- **보이는 형태**: 문제의 줄 바로 위에 null 검사가 있다. 검사와 사용 사이에 함수 호출이나 `await`가 있다.
- **원인**: 검사기가 호출이 좁힌 값을 바꾸지 않는다고 쳤다(실험 E). 또는 배열 번호 접근 · `any` · 형 단언 · 검증하지 않은 외부 데이터가 형과 값을 어긋나게 했다.
- **대처**: 좁힌 값을 지역 상수로 옮긴다(적용 2). `noUncheckedIndexedAccess`를 켠다. 밖에서 온 데이터는 경계에서 런타임 검증을 한다. 타입 검사가 건전하지 않다는 것을 팀이 아는 사실로 둔다.

### 4. "쓰이지 않는 코드"라는 보고를 믿고 지웠더니 운영에서 불린다

- **현상**: 미사용 코드 검사가 표시한 클래스 · 메서드를 지운 뒤 배포하자 `ClassNotFoundException` · `NoSuchMethodException`이 난다.
- **보이는 형태**: 지운 것을 부르는 곳이 소스 검색에는 없다. 설정 파일 · 애너테이션 · 문자열로 된 이름으로 불린다.
- **원인**: 분석의 호출 그래프에 리플렉션 · 의존성 주입 · 직렬화로 가는 간선이 없다. Livshits 외는 리플렉션을 이해하지 못한 채 큰 Java 프로그램을 분석하면 "most of the program will likely be omitted from analysis"라고 적는다. 여기서는 "못 봤다"가 "없다"로 읽혔다.
- **대처**: 지우기 전에 이름을 문자열로 찾고, 프레임워크의 진입점(애너테이션 · 설정)을 도구에 알려 준다. 지운 뒤에는 통합 테스트로 띄워 본다. 같은 문제가 닫힌 세계를 가정하는 빌드에도 있다([24](../24-aot-native-image-and-startup/2-summary.md)의 리플렉션 설정).

### 5. 금지 규칙을 코드의 모양으로 짰더니 돌아서 지나간다

- **현상**: `eval` · 위험한 API를 막는 린트 규칙이 켜져 있는데 같은 호출이 코드에 들어와 있다.
- **보이는 형태**: 금지된 이름이 변수에 담겨 불리거나, 이름이 실행 중에 만들어진다(실험 A의 17 · 18줄).
- **원인**: 규칙이 AST의 모양과 이름의 참조까지만 본다. 값이 어디로 흘러가는지는 그 층에 없다.
- **대처**: 모양 규칙은 실수를 막는 용도로 쓰고 악의를 막는 경계로 쓰지 않는다. 막아야 하는 것은 실행 쪽에서 막는다(브라우저라면 CSP — [security/19](../../security/19-xss-and-csp/2-summary.md), 남의 코드라면 샌드박스 — [31](../31-webassembly-and-sandboxed-runtimes/2-summary.md)). 흐름을 보는 분석기를 겹쳐 쓴다.

## 핵심 문장

- 분석기는 표현의 한 층(글자 · AST · 스코프 · 타입 · 흐름 · 호출 그래프)을 본다. 그 층에 없는 것은 그 규칙이 알 수 없다.
- 데이터 흐름 분석은 추상 값 · 전달 함수 · 합류로 정해지고, 값이 더 바뀌지 않을 때까지 되풀이한다. 격자의 높이가 유한하면 끝난다.
- 합류가 정밀도를 잃는 자리다. 합집합으로 합치면 "그럴 수 있다"(may), 교집합으로 합치면 "어느 길로도 그렇다"(must)가 된다.
- 정밀도는 차례 · 경로 · 호출 문맥 · 별칭을 살릴수록 오르고, 그만큼 대개 계산이 는다.
- 어느 쪽으로 틀릴지는 결과를 쓰는 쪽이 정한다. 최적화와 검증기는 틀린 사실을 말하지 않는 쪽을, 결함 찾기 도구와 TypeScript는 쓸모를 위해 일부를 놓치는 쪽을 골랐다.
- "0건"은 그 도구가 본 범위와 뺀 기능 안에서의 답이다. 범위 · 뺀 기능 · 설정 · 모델을 확인하고 읽는다.

## 관련 주제·근거

- 선행
  - [03-parsing-grammars-ast](../03-parsing-grammars-ast/2-summary.md) — AST
  - [04-semantic-analysis-and-scopes](../04-semantic-analysis-and-scopes/2-summary.md) — 심벌 테이블 · 스코프(읽는 차례의 앞)
  - [algorithm/41-computability-and-halting](../../algorithm/41-computability-and-halting/2-summary.md) — 라이스 정리 · 건전과 완전 · javac의 확정 대입 실험
- 후속
  - [05-type-systems](../05-type-systems/2-summary.md) — 읽는 차례의 다음. 타입 검사와 추론
  - [22-ir-and-optimization](../22-ir-and-optimization/2-summary.md) — 기본 블록 · CFG · SSA, 분석을 쓰는 최적화
- 연결
  - [12-object-layout-and-allocation-reduction](../12-object-layout-and-allocation-reduction/2-summary.md) — 탈출 분석 · [20-undefined-behavior-and-memory-safety](../20-undefined-behavior-and-memory-safety/2-summary.md) — 미정의 동작을 가정으로 쓰는 분석 · [28-bytecode-reading-and-asm](../28-bytecode-reading-and-asm/2-summary.md) · [29-interpreter-and-bytecode-vm](../29-interpreter-and-bytecode-vm/2-summary.md) — 검증기의 흐름 분석
  - [engineering-practice/14-quality-standards](../../engineering-practice/14-quality-standards/2-summary.md) · [engineering-practice/15-security-standards](../../engineering-practice/15-security-standards/2-summary.md) — 분석 도구를 쓰는 쪽(게이트 · 베이스라인 · SAST)
  - [security/18-injection](../../security/18-injection/2-summary.md) — 입력이 실행 자리에 닿는 흐름 · [software-design/24-types-as-invariants](../../software-design/24-types-as-invariants/2-summary.md) — 분석이 볼 수 있게 형에 넣기
- 문서·소스(모두 2026-12-31에 원문을 받아 읽음)
  - Anders Møller · Michael I. Schwartzbach, *Static Program Analysis*(2026-10-15 판) — 1.1 · 1.2절(쓰임 · 근사와 건전함), 2.4 · 2.5절(AST · CFG), 3.5절(차례를 보지 않는 타입 분석), 4.1 · 4.4절(부호 분석 · 고정점 정리), 5.3 · 5.8 · 5.9절(고정점 알고리즘 · 앞뒤와 may/must · 초기화된 변수), 6.2절(넓히기), 7장 들머리와 7.2절(경로), 8.2절(문맥), 10.5절(객체 지향의 호출 대상), 11장 들머리와 11.1절(별칭 · 할당 지점 추상화) <https://cs.au.dk/~amoeller/spa/spa.pdf>
  - Livshits 외, "In Defense of Soundiness: A Manifesto", Communications of the ACM 2015년 2월호 — 저자가 올린 원고 <https://yanniss.github.io/Soundiness-CACM.pdf> · <http://soundiness.org/>
  - The Java Language Specification, Java SE 21 — 16장 Definite Assignment <https://docs.oracle.com/javase/specs/jls/se21/html/jls-16.html> · 14.22절 Unreachable Statements <https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html>
  - GCC 13.3 문서 — Warning Options(`-Wuninitialized` · `-Wmaybe-uninitialized`) <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Warning-Options.html> · Static Analyzer Options(`-fanalyzer`) <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Static-Analyzer-Options.html> · Clang 문서 "Clang Static Analyzer" <https://clang.llvm.org/docs/ClangStaticAnalyzer.html>
  - TypeScript Handbook "Narrowing"(Control flow analysis) <https://www.typescriptlang.org/docs/handbook/2/narrowing.html> · TypeScript 위키 "TypeScript Design Goals" <https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals> · 이슈 #9998 "Trade-offs in Control Flow Analysis"(2016-07-28) <https://github.com/microsoft/TypeScript/issues/9998>
  - ESLint 문서 — Custom Rules <https://eslint.org/docs/latest/extend/custom-rules> · Code Path Analysis <https://eslint.org/docs/latest/extend/code-path-analysis>(문서는 최신 판, 실험은 6.4.0) · CodeQL 문서 "About data flow analysis" <https://codeql.github.com/docs/writing-codeql-queries/about-data-flow-analysis/> · Go 1.27.1 배포본 `src/cmd/vet/doc.go`
- 실험 목록(2026-12-31, Linux 7.0 x86-64 · i7-13700HX · 일반 사용자)
  - ESLint 6.4.0 + Node 18.19.1: 한 파일에 규칙 다섯(실험 A) · 같은 함수의 `NaN` · TypeScript 7.0.2의 `TS2454`
  - 직접 쓴 `MiniFlow.java`(OpenJDK 21.0.5): 작업 목록의 계산 차례(실험 B) · 합류 셋 × 프로그램 둘(실험 C)
  - gcc 13.3.0 · clang 18.1.3 · `javac` 21.0.5: 초기화 경고의 도구 · 최적화 수준별 차이, `-fsyntax-only`의 경고, `-fanalyzer`의 파일 경계와 `-flto`, 모르는 함수를 부른 뒤의 누수 경고(실험 D)
  - TypeScript 7.0.2 + Node 18.19.1: 호출 뒤에도 남는 좁히기 · 배열 번호 접근 · `TS2367`(실험 E) · 지역 상수로 옮긴 것(적용 2)
  - 돌리지 않음: CodeQL(문서 인용) · `go vet`(문서 인용) · 리플렉션을 쓰는 프로그램에 대한 미사용 코드 검사(장애 4는 논문의 문장에 기댐) · 문맥 민감 · 별칭 분석(책의 예를 인용)
