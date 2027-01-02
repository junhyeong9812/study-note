# languages — TypeScript: 타입을 검사하고 지운다 (정리)

TypeScript의 논리는 하나다 — **실행기를 새로 만들지 않고, JavaScript 위에 검사하는 층만 얹은 뒤 실행 전에 지운다.** 타입이 실행 파일에 남지 않는 것, 타입 시스템에 알고 남겨 둔 구멍이 있는 것, 이름이 아니라 모양으로 맞추는 것, 검사의 세기를 설정으로 고르는 것은 따로 떨어진 성질이 아니라 "이미 있는 JavaScript 코드와 실행기를 그대로 쓴다"는 한 조건에서 나온 결과다. 그 조건이 이기는 자리가 "JavaScript가 도는 곳에서 여럿이 오래 고치는 코드"이고, 지는 자리가 "실행 중에 들어오는 값까지 언어가 보증해야 하는 코어"다.

이 글이 메우는 자리는 이렇다. [`syntax/`](../syntax/README.md)의 48편은 TypeScript의 타입을 **어떻게 쓰는가**를 규칙 하나씩 다루고, [변천사](../../../history/typescript/README.md)는 그 규칙이 **언제 · 무엇에 대한 반작용으로** 생겼는가를 다룬다. 이 글은 그 둘 사이에서 **지금 이 언어를 고르면 무엇을 얻고 무엇을 내는가**를 묻는다. 여기서 본 손익은 [cs/language 21 — 언어 고르기](../../../cs/language/21-language-choice-tradeoffs/2-summary.md)의 비교 축으로 이어진다.

인용은 TypeScript 공식 저장소의 위키 · 핸드북 · 공식 블로그(devblogs.microsoft.com/typescript)와 Node.js 공식 문서 기준이고, 2026-12-31 에 원문을 열어 확인했다.

---

## 한눈에 — 쉽게 말하면

TypeScript는 **공사 전에 도면을 살피고 도장을 찍어 주는 사람**이다.

```text
도면을 살피는 사람 (TypeScript)           문마다 서 있는 경비 (Java · Kotlin 의 실행기)
+------------------------------+         +------------------------------+
| 공사 전에 도면을 읽는다        |         | 건물이 쓰이는 동안 서 있다     |
| 어긋난 치수를 미리 짚는다      |         | 들어오는 것을 하나씩 확인한다  |
| 도장을 찍고 현장을 떠난다      |         | 안 맞으면 그 자리에서 막는다   |
+------------------------------+         +------------------------------+
  → 건물에는 아무것도 더하지 않는다          → 건물마다 경비의 값이 든다
  → 도면에 없던 손님은 막지 못한다          → 도면에 없던 손님도 문에서 걸린다
```

**언어도 똑같은 구조다.** 컴파일러는 소스를 읽어 어긋난 타입을 짚고, 타입 표기를 지운 JavaScript를 내놓는다. 실행 중에는 TypeScript가 없다 — 바깥에서 들어온 값이 적어 둔 타입과 다르면 그것을 막을 것이 남아 있지 않다.

쉽게 말하면, TypeScript의 장점과 청구서는 **"JavaScript를 바꾸지 않는다"는 한 조건의 양면**이다.

---

## 이 문서가 답하려는 질문

개념 정리다(질문 글 없음). 아홉 가지를 절마다 답한다.

```text
왜 생겼나               규모가 커진 JavaScript (§1)
타입은 어디까지 가나      실행 전까지만 (§2)
타입이 맞으면 안전한가     아니다 — 알고 남긴 구멍이 있다 (§3)
무엇으로 같은 타입인가     이름이 아니라 모양 (§4)
얼마나 엄하게 검사하나     설정이 정한다 (§5)
누가 검사하고 누가 돌리나  둘이 따로다 (§6)
검사는 공짜인가           시간과 메모리를 낸다 (§7)
판은 얼마나 깨지나        판 번호가 약속하지 않는다 (§8)
그래서 어디에             층마다 다른 답 (§9)
```

---

## 전체 흐름 — 한 조건이 청구서가 되는 차례

```text
출발점: 이미 있는 JavaScript 코드와 실행기를 그대로 쓴다
        ↓
언어의 선택      모든 JavaScript 가 곧 TypeScript 다 · 타입은 지운다 · 모양으로 맞춘다
        ↓
타입 시스템의 선택  건전성을 목표에서 뺐다 · any 와 단언이라는 문 · 세기는 설정으로
        ↓
청구서          경계의 값은 검사 밖 · 통과해도 터지는 자리 · 검사 시간 · 판마다 새 오류
        ↓
갚는 길         경계에서 실행 중 검사를 직접 쓴다 · 엄격한 설정 · 판을 고정한다
        ↓
이기는 자리:  브라우저와 Node.js 위에서 여럿이 오래 고치는 코드 · 기존 JavaScript 의 이전
지는 자리:    들어오는 값까지 언어가 막아야 하는 코어 · 타입이 맞으면 안전하다는 보증이 필요한 층
```

---

## 1. 출발점 — 규모가 커진 JavaScript

TypeScript는 새 실행 환경을 만들려는 언어가 아니라 **JavaScript로 큰 프로그램을 짜는 불편**에서 나왔다. 2012년 10월 1일의 공개 글은 이 언어를 소개하는 첫 문장에서 풀려는 문제를 하나로 적는다 — "JavaScript 개발을 규모에 맞게 키우는 것." 까닭도 적었다. JavaScript는 웹 페이지의 스크립트 언어로 설계돼서 큰 응용 프로그램을 쓰고 유지하는 데 필요한 기능, 특히 "컴포넌트 사이와 개발자 사이에 뚜렷한 계약을 만드는" 기능이 빠져 있다는 것이다([TypeScript: JavaScript Development at Application Scale](https://learn.microsoft.com/en-us/archive/blogs/somasegar/typescript-javascript-development-at-application-scale)).

같은 글에서 뒤의 절들을 묶는 조건이 둘 나온다.

- **모든 JavaScript가 TypeScript다.** 글은 기존 JavaScript 프로그램을 TypeScript 파일에 "말 그대로 복사해 붙여 넣을 수 있다"고 적는다. 기존 라이브러리는 고치지 않고, 그 타입을 따로 적은 선언 파일로 쓴다.
- **결과물은 표준 JavaScript다.** 컴파일러가 내놓는 것은 "어느 브라우저 · 어느 호스트 · 어느 운영체제에서나" 돌고, 기존의 압축 도구 · 린트 · 빌드 도구에 그대로 물린다.

이 두 조건이 설계 목표로 굳었다. 공식 저장소의 「TypeScript Design Goals」는 목표에 "내놓는 프로그램에 실행 중 부담을 지우지 않는다", "모든 JavaScript 코드의 실행 중 동작을 보존한다", "일관되고 완전히 지울 수 있는 구조적 타입 시스템을 쓴다"를 적고, 목표가 **아닌 것**에 "건전한, 곧 '옳음이 증명되는' 타입 시스템을 적용한다"와 "프로그램에 실행 중 타입 정보를 더하거나 거기에 기댄다"를 적는다([TypeScript Design Goals](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals)). §2 ~ §4는 이 문서의 세 줄을 하나씩 풀어 쓴 것이다.

Strada라는 사내 프로젝트에서 0.8 공개와 1.0까지의 이야기, 그 앞에 있던 다른 길들(Script# · Closure Compiler · CoffeeScript)은 [변천사 01편](../../../history/typescript/01-탄생-1.0/post.md)에 있다.

---

## 2. 지워지는 타입 — 실행 중에는 아무것도 남지 않는다

핸드북은 이 성질을 한 문장으로 적는다 — "타입 표기는 프로그램의 실행 중 동작을 절대 바꾸지 않는다." 타입 표기는 JavaScript의 일부가 아니어서 TypeScript를 그대로 돌릴 수 있는 브라우저나 실행기가 없고, 그래서 컴파일러가 TypeScript에만 있는 코드를 벗겨 내거나 바꿔야 한다([Handbook — The Basics, Erased Types](https://www.typescriptlang.org/docs/handbook/2/basic-types.html#erased-types)).

얻는 것은 분명하다. 결과물이 그냥 JavaScript이므로 (`target` 으로 고른 문법을 아는 실행기라면) 어디서나 돌고, 타입을 적었다고 느려지지 않는다(§1의 목표 "실행 중 부담을 지우지 않는다"). 타입을 위한 런타임 라이브러리도 없다.

내는 것은 **경계**다. 컴파일러가 본 적 없는 값 — 네트워크 응답, 파일, 사용자 입력 — 에는 적어 둔 타입이 약속일 뿐이고, 실행 중에 그 약속을 확인할 것이 남아 있지 않다.

```ts
interface Transfer {
  amount: number;
  to: string;
}

const body = '{"amount":"100","to":"acct-1"}';
const transfer: Transfer = JSON.parse(body);
const fee = 10;
console.log(transfer.amount + fee);
console.log(typeof transfer.amount);
```

```text
[측정] tsc 7.0.2 (기본 설정 — strict 켜짐) → Node.js 18.19.1
$ tsc --pretty false --outDir out e1-boundary.ts
exit=0
$ node out/e1-boundary.js
10010
string
```

`[측정]` 컴파일러는 오류를 하나도 내지 않았다. 그런데 `amount` 에는 수 `100` 이 아니라 문자열 `"100"` 이 들어 있었고, 수수료 10을 더한 결과는 110이 아니라 `10010` 이다. 오류도 예외도 없이 **틀린 값**이 나왔다. 까닭은 둘이 겹친 것이다 — `JSON.parse` 가 돌려주는 값의 타입이 `any` 라서 어떤 타입의 변수에도 검사 없이 들어가고(§5), 방출된 JavaScript에는 `Transfer` 라는 이름이 아예 없다.

```js
"use strict";
const body = '{"amount":"100","to":"acct-1"}';
const transfer = JSON.parse(body);
const fee = 10;
console.log(transfer.amount + fee);
console.log(typeof transfer.amount);
```

`[측정]` 위가 방출된 파일 전체다. `interface` 선언과 `: Transfer` 표기가 사라졌다. 타입 정보가 실행 중에도 남는 언어라면 글자를 객체로 바꾸는 자리에서 필드의 타입을 확인할 수 있다. TypeScript에는 그 자리에 설 것이 없다. 이것은 빠뜨린 기능이 아니라 §1의 비목표("실행 중 타입 정보를 더하거나 거기에 기대지 않는다")다.

그래서 방어선을 **경계마다 직접** 세워야 한다. 밖에서 온 값은 `unknown` 으로 받아 실행 중에 모양을 확인하는 코드를 쓰고, 그 코드를 통과한 뒤에야 타입을 붙인다. 무엇이 지워지고 무엇이 남는지는 [syntax 01](../syntax/01-what-ts-adds-and-erases/2-summary.md), `unknown` 으로 받아 좁히기를 강제하는 법은 [syntax 04](../syntax/04-any-unknown-never-void/2-summary.md) · [13](../syntax/13-type-guards-and-predicates/2-summary.md)에 있다.

---

## 3. 건전성 — 타입이 맞아도 터지는 자리를 알고 남겼다

타입 시스템이 **건전하다**는 것은 검사를 통과한 프로그램이 실행 중에 타입이 어긋나는 일을 내지 않는다는 뜻이다. TypeScript는 이것을 목표에서 뺐다. 설계 목표 문서는 비목표에 "건전한 타입 시스템"을 적고 바로 이어 대신 할 것을 적는다 — "옳음과 생산성 사이에서 균형을 잡는다"([TypeScript Design Goals](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals)). 핸드북도 숨기지 않는다 — TypeScript의 타입 시스템은 컴파일할 때 안전하다고 알 수 없는 연산을 일부 허용하고, 그런 자리는 "주의 깊게 검토한" 것이라고 적는다([Handbook — Type Compatibility, A Note on Soundness](https://www.typescriptlang.org/docs/handbook/type-compatibility.html#a-note-on-soundness)).

구멍 둘을 돌려 보면 이렇다. `as` 나 `any` 를 쓰지 않았고 엄격 설정(`strict`)이 켜져 있다.

```ts
interface Animal {
  name: string;
}
interface Dog extends Animal {
  bark(): string;
}

const dogs: Dog[] = [{ name: "a", bark: () => "woof" }];
const animals: Animal[] = dogs;
animals.push({ name: "cat" });
console.log(dogs.length);
console.log(dogs[1].bark());
```

```text
[측정] tsc 7.0.2 (기본 설정) → Node.js 18.19.1
$ tsc --pretty false --outDir out e2-unsound.ts
exit=0
$ node out/e2-unsound.js
2
TypeError: dogs[1].bark is not a function
```

`[측정]` `Dog[]` 을 `Animal[]` 로 넘길 수 있고, 그 배열에 `Dog` 가 아닌 것을 넣을 수 있다. 같은 배열을 `Dog[]` 로 보는 쪽에서 `bark()` 를 부르면 그제야 터진다. Java의 배열도 같은 대입을 허용하지만 넣는 순간 실행기가 `ArrayStoreException` 을 던진다([cs/language 05](../../../cs/language/05-type-systems/2-summary.md)의 「변성」). TypeScript에는 넣는 자리를 지키는 실행기가 없어(§2) 오류가 **넣은 곳이 아니라 꺼내 쓴 곳**에서 난다.

```ts
const rates: number[] = [];
const first: number = rates[0];
console.log(first);
console.log(first.toFixed(2));
```

```text
[측정] tsc 7.0.2 → Node.js 18.19.1
$ tsc --pretty false --outDir out e2b-index.ts
exit=0
$ node out/e2b-index.js
undefined
TypeError: Cannot read properties of undefined (reading 'toFixed')

$ tsc --pretty false --noEmit --noUncheckedIndexedAccess e2b-index.ts
e2b-index.ts(2,7): error TS2322: Type 'number | undefined' is not assignable to type 'number'.
  Type 'undefined' is not assignable to type 'number'.
exit=1
```

`[측정]` 빈 배열의 0번을 읽은 값의 타입이 `number` 로 나온다. 아래 세 줄이 보여 주듯 이것을 막는 설정(`noUncheckedIndexedAccess`)이 따로 있는데 기본으로는 꺼져 있다. 켜면 `rates[0]` 처럼 번호로 읽는 자리마다 `undefined` 를 처리해야 한다 — "옳음과 생산성의 균형"이 무슨 뜻인지를 설정 하나가 보여 준다. 이 설정이 잡는 것과 부르는 비용은 [syntax 41](../syntax/41-index-and-optional-property-strict-flags/2-summary.md)에 있다.

여기에 개발자가 직접 여는 문이 더해진다. `any` 는 그 값에 대한 검사를 모두 끄고, 단언(`as`)과 `!` 는 컴파일러의 판단을 개발자의 말로 덮는다([syntax 30](../syntax/30-type-assertions-and-non-null/2-summary.md)). 그래서 TypeScript에서 "컴파일을 통과했다"가 뜻하는 것은 "타입 오류가 없다"가 아니라 **"검사기가 보는 범위에서, 개발자가 덮지 않은 자리에는 어긋남이 없다"**다. [Rust](../../rust/언어-특성/README.md)가 컴파일 통과에 거는 보증과는 무게가 다르다.

---

## 4. 구조적 타입 — 이름이 아니라 모양으로 맞춘다

TypeScript에서 두 타입이 맞는지는 선언한 이름이 아니라 **멤버의 모양**으로 정한다. 핸드북은 까닭을 JavaScript에서 찾는다 — 구조적 타입 시스템은 "JavaScript 코드가 보통 쓰이는 방식에 바탕을 두고" 설계했고, JavaScript는 함수 식과 객체 리터럴 같은 이름 없는 객체를 널리 쓰므로 이름으로 맞추는 쪽보다 구조로 맞추는 쪽이 훨씬 자연스럽다는 것이다([Handbook — Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)). §1의 조건("기존 JavaScript를 그대로")이 타입을 맞추는 규칙까지 정한 셈이다.

얻는 것은 **이미 있는 코드에 타입을 씌울 수 있다**는 점이다. 클래스를 상속하거나 `implements` 를 적지 않은 객체 리터럴도 모양만 맞으면 그 타입이다. 고치지 않은 라이브러리에 바깥에서 타입을 붙이는 일(§5의 선언 파일)과도 잘 맞는다 — 핸드북도 JavaScript 라이브러리에 있는 관계를 나타내기에 구조로 맞추는 쪽이 자연스럽다고 적는다.

내는 것은 **뜻이 다른데 모양이 같은 값**이 섞이는 것이다.

```ts
interface Won {
  amount: number;
}
interface Dollar {
  amount: number;
}

function addWon(a: Won, b: Won): Won {
  return { amount: a.amount + b.amount };
}

const price: Won = { amount: 15000 };
const tip: Dollar = { amount: 3 };
console.log(addWon(price, tip));
```

```text
[측정] tsc 7.0.2 (기본 설정) → Node.js 18.19.1
$ tsc --pretty false --outDir out e3-structural.ts
exit=0
$ node out/e3-structural.js
{ amount: 15003 }
```

`[측정]` 원과 달러를 더했는데 컴파일러는 막지 않았다. `Won` 과 `Dollar` 가 이름만 다르고 모양이 같아서 같은 타입으로 통한다. C#이나 Java처럼 이름으로 맞추는 언어에서는 모양이 같아도 관계를 선언하지 않은 타입은 대입할 수 없다(위 문서가 `Pet` 과 `Dog` 의 예로 든다). TypeScript에서 이 구분을 세우려면 모양에 표식을 하나 더 넣는 관용구(브랜드 타입)를 **개발자가 직접** 써야 한다 — 언어가 주는 것이 아니라 규칙의 틈을 쓰는 것이다. 구조적 타입의 규칙과 브랜드 타입은 [syntax 05](../syntax/05-structural-typing/2-summary.md)가 실험과 함께 다룬다.

---

## 5. 점진적 도입 — 검사의 세기가 설정이다

TypeScript는 처음부터 **조금씩 들일 수 있게** 만들어졌다. 2012년의 공개 글은 타입 시스템이 "가볍다"고 적으며 뜻을 풀었다 — JavaScript에서 옮겨 올 때 프로젝트 전체에 한꺼번에 타입을 달도록 강제하지 않고, 타입은 선택이며, 원하는 만큼 더해 가면 된다([같은 글](https://learn.microsoft.com/en-us/archive/blogs/somasegar/typescript-javascript-development-at-application-scale)). 이것을 떠받치는 장치가 셋이다.

- **`any`.** 핸드북의 정의로는 어떤 값 때문에 타입 검사 오류가 나는 것을 원하지 않을 때 쓰는 타입이고, 그 값에서는 어떤 속성이든 읽고 함수처럼 부르고 어느 타입에든 대입할 수 있다. 타입을 적지 않았고 문맥에서 추론할 수도 없으면 컴파일러는 보통 `any` 로 둔다([Handbook — Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#any)).
- **선언 파일.** 타입 없이 쓴 JavaScript 라이브러리의 모양을 `.d.ts` 파일에 따로 적는다(§1). 타입과 구현이 **다른 파일 · 다른 저장소 · 다른 사람**의 손에 있을 수 있다는 뜻이고, 둘이 어긋나면 컴파일은 통과하고 실행에서 드러난다([syntax 37](../syntax/37-writing-declaration-files/2-summary.md)).
- **엄격함을 고르는 설정.** 검사 규칙의 여럿이 켜고 끄는 플래그다.

셋째가 이 절의 요점이다. 같은 소스가 설정에 따라 맞는 프로그램이 되기도 하고 틀린 프로그램이 되기도 한다.

```ts
function textLength(text: string | null) {
  return text.length;
}

function pickId(row) {
  return row.id;
}

console.log(textLength("ab"), pickId({ id: 1 }));
console.log(textLength(null));
```

```text
[측정] tsc 7.0.2 → Node.js 18.19.1
$ tsc --pretty false --noEmit e5-strict.ts
e5-strict.ts(2,10): error TS18047: 'text' is possibly 'null'.
e5-strict.ts(5,17): error TS7006: Parameter 'row' implicitly has an 'any' type.
exit=1

$ tsc --pretty false --strict false --outDir out e5-strict.ts
exit=0
$ node out/e5-strict.js
2 1
TypeError: Cannot read properties of null (reading 'length')
```

`[측정]` 기본 설정에서는 오류 둘이 나고, `strict` 를 끄면 하나도 나지 않은 채 실행에서 터진다. `strict` 를 끈 TypeScript는 `null` 을 가려내지 않고 타입을 적지 않은 매개변수를 조용히 `any` 로 둔다.

기본값은 엄격한 쪽으로 옮겨 왔다. `strict` 는 TypeScript 6.0(2026-03-23)부터 기본으로 켜진다 — 6.0의 공지는 까닭을 "더 엄격한 타입에 대한 수요가 계속 늘고, 새 프로젝트의 대부분이 엄격 모드를 원한다"로 적는다([Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) · [TSConfig — strict](https://www.typescriptlang.org/tsconfig/#strict)). 그 앞의 판에서는 꺼진 것이 기본이었다.

그래서 "TypeScript를 쓴다"는 말만으로는 무엇이 막히는지 알 수 없다. 남의 코드베이스를 받았을 때 먼저 볼 것은 **`tsconfig.json` 의 엄격 설정과 `any` · 단언이 쓰인 수**다 — 언어가 하나가 아니라 설정마다 다른 세기의 방언이 있는 셈이다. `strict` 가 켜는 플래그와 기존 코드에 차례로 켜는 순서는 [syntax 39](../syntax/39-strict-bundle/2-summary.md), JavaScript 파일에 검사를 거는 길은 [syntax 48](../syntax/48-js-file-type-checking/2-summary.md)에 있다.

---

## 6. 검사와 실행의 분업 — 돌리는 쪽은 검사하지 않는다

타입이 실행에 영향을 주지 않으므로(§2) **검사하는 일과 JavaScript로 바꾸는 일이 거의 서로 기대지 않는다**(다른 파일의 `const enum` 값을 끼워 넣는 것처럼 타입 정보가 있어야 하는 변환이 예외다). 컴파일러부터 그렇다. 핸드북의 「Emitting with Errors」는 타입 오류가 있어도 `tsc` 가 결과 파일을 내놓는다고 적고 이것을 TypeScript의 핵심 가치 하나로 설명한다 — "대개는 당신이 TypeScript보다 더 잘 안다." 돌아가던 JavaScript를 옮겨 오는 동안 타입 오류 때문에 실행을 막을 까닭이 없다는 것이다. 막고 싶으면 `noEmitOnError` 를 켠다([Handbook — The Basics, Emitting with Errors](https://www.typescriptlang.org/docs/handbook/2/basic-types.html#emitting-with-errors)).

이 분리가 실행기 쪽으로 넓어졌다. Node.js는 지울 수 있는 TypeScript 문법만 든 파일을 그대로 실행한다. Node.js 문서가 적는 방식은 "TypeScript 문법을 공백으로 바꾸고, 타입 검사는 하지 않는다"이다. 이 기능(type stripping)은 22.6.0에 들어와 23.6.0과 22.18.0에서 기본으로 켜졌고 25.2.0과 24.12.0에서 안정 단계가 됐다([Node.js — Modules: TypeScript](https://nodejs.org/api/typescript.html)). 이 PC의 Node.js는 18이라 이 기능은 **돌리지 않았다**.

얻는 것은 **빠른 한 바퀴**다. 빌드 단계 없이 쓴 코드를 바로 돌리고, 검사는 편집기와 CI(continuous integration, 지속적 통합)에서 따로 돈다. 타입 표기를 JavaScript 문법 자체에 넣어 실행기가 주석처럼 무시하게 하자는 제안도 TC39(JavaScript 표준을 정하는 위원회)에 올라 있다 — 다만 2026-12-31 에도 1단계다([tc39/proposal-type-annotations](https://github.com/tc39/proposal-type-annotations) · [Stage 1 Proposals](https://github.com/tc39/proposals/blob/main/stage-1-proposals.md)).

내는 것은 둘이다.

- **검사를 건너뛸 수 있다.** 실행기가 검사하지 않으므로, `tsc` 를 돌리는 단계가 빌드나 CI에 없으면 타입 오류가 있는 코드가 그대로 배포된다. 컴파일이 실패하면 실행 파일이 나오지 않는 언어에서는 없는 종류의 사고다. 방어선이 언어가 아니라 **파이프라인의 설정**에 선다.
- **지울 수 없는 문법이 짐이 된다.** 지우기만 하는 실행기는 코드를 새로 만들어야 하는 문법을 받지 못한다. Node.js 문서는 그런 것으로 `enum` 선언 · 실행 코드가 든 `namespace` · 매개변수 프로퍼티 · import 별칭을 들고, 이들은 오류가 된다고 적는다. `tsconfig.json` 도 읽지 않으므로 경로 별칭처럼 설정에 기대는 기능도 쓸 수 없다(같은 문서). TypeScript가 "JavaScript에 타입만 더한다"에서 벗어나 값까지 더했던 자리가 지금 값을 치르는 셈이다([syntax 01](../syntax/01-what-ts-adds-and-erases/2-summary.md)의 「안 지워지는 넷」 · [31](../syntax/31-enum-pitfalls/2-summary.md)).

검사와 방출이 갈라져 있을 때 플래그가 하는 일은 [syntax 02](../syntax/02-type-checking-vs-emit/2-summary.md) · [36](../syntax/36-type-only-imports-and-exports/2-summary.md)에 있다.

---

## 7. 검사의 값 — 컴파일러를 옮겨 써야 했다

지워지는 타입은 실행 시간을 내지 않는다. 대신 **개발하는 동안의 시간과 메모리**를 낸다. 검사기는 프로젝트의 모든 파일과 의존 라이브러리의 선언을 읽어 타입을 계산하고, 편집기는 글자를 칠 때마다 그 계산에 기댄다.

이 값이 커져서 TypeScript 팀은 컴파일러를 다른 언어로 옮겼다. 2025년 3월의 글은 코드베이스가 커질수록 TypeScript의 값어치도 커지지만 "가장 큰 코드베이스까지는 규모를 따라가지 못한 경우가 많다"고 적고, 큰 프로젝트의 개발자가 긴 로드 · 검사 시간을 겪는다고 인정했다. 그 글이 실은 표에서 150만 줄인 VS Code 코드베이스에 `tsc` 를 돌리는 시간은 77.8초였고, Go로 옮긴 구현은 7.5초였다([A 10x Faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/)). 이 구현이 TypeScript 7.0(2026-07-08)이다. 공지는 원래 코드베이스의 구조와 논리를 지키며 옮긴 것이라 적고, 빨라진 까닭으로 네이티브 코드의 속도와 메모리를 공유하는 멀티스레딩을 들며 전체 빌드에서 보통 8 ~ 12배 빨라진다고 적는다([Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/)).

```text
[측정] tsc 7.0.2 · 파일 600개 · 182,398줄(만들어 낸 단순한 코드) · --noEmit · 세 번씩
기본(검사기 4개)           1.80 ~ 1.83 s   사용자 CPU 9.0 ~ 10.0 s   최대 메모리 1.0 ~ 1.1 GB
--singleThreaded         5.20 ~ 5.38 s   사용자 CPU 6.4 ~ 6.7 s    최대 메모리 1.1 GB

한 줄짜리 파일
tsc --noEmit hello.ts    0.42 ~ 0.43 s
node hello.js            0.08 ~ 0.10 s
```

`[측정]` 읽을 것은 셋이다. 첫째, 옮긴 뒤의 컴파일러로도 18만 줄을 검사하는 데 **1기가바이트 남짓의 메모리**를 썼다. 둘째, 벽시계 시간이 줄어든 것은 코어를 여럿 써서다(7.0은 타입 검사기를 기본으로 넷 띄운다) — 한 스레드로 돌리면 세 배 가까이 걸리고, 여럿으로 돌리면 CPU 시간의 합은 오히려 늘었다. 공지도 검사기 수를 늘리면 빨라지되 보통 메모리를 더 쓰고, 코어와 메모리가 적은 CI 기계에서는 수를 줄이는 쪽이 나을 수 있다고 적는다(같은 글). 셋째, 한 줄짜리 파일도 검사에 0.4초가 든다 — 같은 코드를 Node.js로 돌리는 시간의 네다섯 배다. 만들어 낸 코드는 타입이 단순해서 이 수치로 실제 프로젝트의 시간을 어림하면 안 된다.

타입 수준에서 계산을 많이 시키는 코드(깊은 조건부 타입 · 큰 유니온)는 이 값을 줄 수가 아니라 **타입의 복잡도**에 따라 키운다. 어디서 검사 시간이 타는지, 7.0이 바꾼 것과 바꾸지 않은 것은 [syntax 45](../syntax/45-type-level-performance/2-summary.md)가 수치로 다룬다.

---

## 8. 호환성과 판 — 판 번호가 약속하지 않는 것

TypeScript의 판 번호는 **시맨틱 버저닝(semantic versioning, 호환을 깨면 맨 앞 번호를 올리는 규칙)을 따르지 않는다.** 공식 저장소의 「TypeScript는 시맨틱 버저닝을 따라야 한다」는 이슈(2017년)에 저장소 쪽이 답한 말이 그대로다 — TypeScript는 깨는 변경이 주 판을 뜻한다는 의미의 시맨틱 버저닝을 따른다고 한 적이 없고, 약속하는 것은 안정판이 나온 뒤의 패치 판(2.1.5와 2.1.6 사이)에서 깨지 않는다는 것이다. 그래서 의존성은 첫 자리만이 아니라 **둘째 자리까지** 고정하라고 권한다. 다만 그 답이 예로 든 `^2.1` 은 npm의 규칙으로는 2.9도 받아들인다 — 둘째 자리에서 멈추려면 `~2.1` 로 적어야 하고, 같은 이슈의 뒤 댓글도 그렇게 짚는다. TypeScript 팀의 다른 사람은 까닭을 이렇게 댔다 — 규칙을 글자대로 따르면 "말 그대로 모든 릴리스가 주 판이 된다." 틀린 타입을 내던 것이나 오류를 내지 못하던 것을 고치는 일이 모두 깨는 변경이고, 그런 수정을 판마다 수십 개씩 하기 때문이다([microsoft/TypeScript#14116](https://github.com/microsoft/TypeScript/issues/14116)).

이것은 타입 검사기라는 물건의 성질이다. 검사기가 나아진다는 것은 **어제 통과하던 코드가 오늘 오류가 된다**는 뜻이다. 설정 문서도 `strict` 항목에 같은 말을 적어 둔다 — 앞으로의 판이 이 플래그 아래에 더 엄격한 검사를 넣을 수 있으므로 TypeScript를 올리면 프로그램에 새 타입 오류가 생길 수 있다([TSConfig — strict](https://www.typescriptlang.org/tsconfig/#strict)). 설계 목표의 약속은 "1.0 으로부터 **큰** 깨는 변경을 일으키지 않는다"까지다([TypeScript Design Goals](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals)).

2026년의 세 판이 이 성질을 그대로 보여 준다.

| 판 | 공개 | 무엇이 바뀌었나 |
|---|---|---|
| 6.0 | 2026-03-23 | JavaScript로 짠 코드베이스의 마지막 판으로 예고된, 5.9와 7.0 사이의 다리. `strict` 가 기본으로 켜지고 `target: es5` · `baseUrl` · `moduleResolution node10` 등이 폐기 예고됐다 |
| 7.0 | 2026-07-08 | Go로 옮긴 컴파일러. 6.0의 새 기본값을 그대로 받고, 6.0이 폐기 예고한 것을 오류로 만들었다. 프로그램에서 부르는 API 없이 나왔다 |
| 7.1 | 2026-12-17 | 새 API가 실렸다(6.0까지의 것과 다르다). `.vue` 같은 파일을 읽게 하는 연결 지점(content mapper)이 생겼다 |

(출처: [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) · [7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) · [7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/))

7.0의 공지는 6.0에서 깨끗이 컴파일되는 TypeScript 코드라면 거의 모두 (정한 조건 아래에서) 7.0에서도 똑같이 컴파일돼야 한다고 적는다. 다만 JavaScript 파일의 검사는 JSDoc의 몇 가지 꼴을 더 받지 않게 바뀌었다. 더 크게 걸린 쪽은 **도구**다. 컴파일러를 자기 안에 끼워 쓰는 도구는 7.0에 API가 없어 6.0에 머물러야 했고, 공지는 Vue · MDX · Astro · Svelte 등을 쓰는 프로젝트가 당분간 6.0을 계속 써야 한다고 적었다. 다섯 달 뒤의 7.1이 이 자리를 메우기 시작했다 — 공지는 이 넷의 content mapper가 이미 시제품이나 구현으로 나와 있고 일부는 정식 판 전이라고 적는다. TypeScript를 고른다는 것은 언어만이 아니라 **컴파일러에 붙어 사는 도구의 묶음**을 고르는 일이고, 그 묶음의 판이 함께 맞아야 한다.

타입 선언의 생태계에도 창이 있다. 라이브러리의 타입을 모아 둔 DefinitelyTyped는 나온 지 두 해가 안 된 TypeScript 판에서만 패키지를 시험한다([DefinitelyTyped — Support Window](https://github.com/DefinitelyTyped/DefinitelyTyped#support-window)). 컴파일러를 오래 묵히면 새로 받은 선언 파일이 읽히지 않을 수 있고, 그때는 TypeScript 판마다 붙은 태그로 예전 패키지를 받아야 한다(같은 문서).

운영에서의 뜻은 둘이다 — **컴파일러의 판을 둘째 자리까지 고정하고, 올리는 일을 새 오류를 고치는 작업으로 잡는다.** 그리고 올리지 않고 버틸 수 있는 기간에도 끝이 있다. 판마다 들어온 기능은 [syntax 목록의 「버전 기준」](../syntax/README.md)에 표로 있다.

---

## 9. 정리 — 어디에 서고 어디에 서지 않나

앞의 여덟 절을 한 표로 모으면 이렇다.

| 결정 | 사는 것 | 내는 것 | 갚는 길 |
|---|---|---|---|
| JavaScript의 상위 집합 (§1) | 기존 코드 · 라이브러리 · 실행기를 그대로 | JavaScript의 실행 모형과 함정도 그대로 | — (조건이다) |
| 타입을 지운다 (§2) | 실행 중 부담 0 · JavaScript가 도는 모든 곳 | 밖에서 온 값은 검사 밖, 조용히 틀린 값 | 경계에서 `unknown` 으로 받아 실행 중 검사 |
| 건전성을 목표에서 뺐다 (§3) | 흔한 JavaScript 관용구가 그대로 통과 | 통과해도 터지는 자리 | 더 엄격한 플래그 · `any` 와 단언을 줄인다 |
| 모양으로 맞춘다 (§4) | 객체 리터럴 · 고치지 않은 라이브러리에 타입 | 뜻이 다른 같은 모양이 섞인다 | 브랜드 타입(직접 쓴다) |
| 세기를 설정으로 (§5) | 조금씩 들인다 | 프로젝트마다 다른 세기의 언어 | `strict` · 설정을 먼저 읽는다 |
| 검사와 실행이 따로 (§6) | 빌드 없이 돌린다 · 빠른 변환 | 검사를 건너뛴 배포 · 지울 수 없는 문법 | CI에 `tsc` 단계 · 지울 수 있는 문법만 |
| 검사는 개발할 때 (§7) | 실행 시간 0 | 검사 시간과 메모리 | 7.0의 병렬 검사 · 타입을 단순하게 |
| 판 번호 (§8) | 판마다 나아지는 검사 | 올릴 때마다 새 오류 · 도구 묶음의 판 맞추기 | 둘째 자리까지 고정 |

**서는 자리.**

- **JavaScript가 도는 곳에서 여럿이 오래 고치는 코드.** 브라우저의 화면과 Node.js의 서비스. 실행기를 고를 수 없는 자리(브라우저)에서 실행 전 검사를 얻는 길이다 — §1의 출발 조건 그대로다.
- **이미 있는 JavaScript 코드베이스.** 한꺼번에 다시 쓰지 않고 파일 하나씩 옮긴다(§5).
- **화면과 서버가 같은 타입 정의를 나눠 쓰는 자리.** 같은 언어라 요청 · 응답의 모양을 한 번 적어 양쪽 컴파일러가 본다. 다만 그 타입은 실행 중에 확인되지 않으므로(§2) 경계의 검사는 따로 있어야 한다.

**서지 않는 자리.**

- **들어오는 값까지 언어가 막아야 하는 코어.** 타입은 실행 전의 약속이고 실행 중에는 없다. 돈이 오가는 요청의 모양을 실행기가 확인해 주기를 바란다면 클래스가 실행 중에 남는 [Java · JVM](../../java/언어-특성/README.md) · [Kotlin](../../kotlin/언어-특성/README.md) 쪽이 기본값으로 더 막아 준다.
- **"컴파일되면 그 종류의 오류는 없다"는 보증이 필요한 층.** 건전성이 목표가 아니다(§3). 그 보증을 사람의 시간으로 사는 것이 [Rust](../../rust/언어-특성/README.md)다.
- **CPU를 여러 코어에 태우거나 작게 떠서 상주하는 프로그램.** 이것은 TypeScript가 아니라 그 아래 JavaScript 실행기의 성질이다 — 타입을 더해도 실행 모형은 바뀌지 않는다(§1의 목표 "모든 JavaScript 코드의 실행 중 동작을 보존한다"). 이 자리는 [Go](../../go/언어-특성/README.md)가 선다.

결론은 "TypeScript의 타입은 믿을 수 없다"가 아니다. **타입이 막아 주는 범위가 어디까지인지를 아는 것**이다 — 컴파일러가 본 코드 안에서, 개발자가 덮지 않은 자리에서, 켜 둔 설정의 세기만큼. 물을 것은 그 층의 값이 **어디에서 들어오는가**(컴파일러가 본 코드인가 바깥인가), 그리고 틀렸을 때 **실행 전에 아는 것으로 충분한가 실행 중에도 막아야 하는가**다.

---

## 핵심 문장

- **TypeScript의 장점과 청구서는 "JavaScript를 바꾸지 않는다"는 한 조건의 양면이다.**
- **타입은 실행 전에 검사하고 지운다** — 실행 중 부담이 없는 대신, 밖에서 들어온 값이 타입과 다르면 막을 것이 없고 조용히 틀린 값이 된다.
- **건전성은 빠뜨린 것이 아니라 목표에서 뺀 것이다** — "컴파일을 통과했다"는 "검사기가 보는 범위에서 덮지 않은 자리에 어긋남이 없다"까지다.
- **모양으로 맞추는 규칙은 기존 JavaScript에 타입을 씌우려고 고른 것이다** — 값으로 뜻이 다른 같은 모양이 섞인다.
- **검사의 세기는 언어가 아니라 설정이 정한다** — 남의 코드베이스에서는 `tsconfig.json` 부터 읽는다.
- **돌리는 쪽은 검사하지 않는다** — 타입 검사가 파이프라인에 없으면 타입 오류가 그대로 배포된다.
- **물을 것은 그 값이 어디에서 들어오는가, 실행 전에 아는 것으로 충분한가다.**

---

## 관련 자료

- 같은 묶음: [Java · JVM](../../java/언어-특성/README.md)(타입이 실행 중에도 남는 쪽) · [Kotlin](../../kotlin/언어-특성/README.md)(컴파일러가 거부하게 만드는 쪽) · [Rust](../../rust/언어-특성/README.md)(컴파일 통과에 보증을 거는 반대 극) · [Go](../../go/언어-특성/README.md)(7.0의 컴파일러가 옮겨 간 언어 · 배포와 기동의 다른 답) · [C · C++ · C#](../../c-cpp-csharp.md).
- 이 언어로 쓰는 법: [`syntax/`](../syntax/README.md) — 지워지는 것과 남는 것(01) · 검사와 방출의 분리(02) · 구조적 타입(05) · 단언(30) · `strict` 묶음(39) · 타입 수준 성능(45). 그 아래의 JavaScript는 [`js/syntax/`](../../js/syntax/README.md).
- 원리: [cs/language 05 — 타입 시스템](../../../cs/language/05-type-systems/2-summary.md) · [21 — 언어 고르기](../../../cs/language/21-language-choice-tradeoffs/2-summary.md).
- 언제 그렇게 됐나: [TypeScript 변천사](../../../history/typescript/README.md).
- 통독 권장: [TypeScript Design Goals](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals)(한 쪽짜리 — 목표와 비목표) → [Handbook — Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)(구멍을 어디에 왜 남겼나) → [A 10x Faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/)(검사의 값) → [Node.js — Modules: TypeScript](https://nodejs.org/api/typescript.html)(지우기만 하는 실행기).
- 실습: §2의 `JSON.parse` 예에서 `const transfer: Transfer` 를 `const transfer: unknown` 으로 바꿔 컴파일해 본다 — 오류 없던 코드에서 컴파일러가 이제 어느 줄을 막는지를 보면 경계의 방어선을 어디에 세워야 하는지가 오 분 만에 잡힌다.

---

## 용어 풀이

- **상위 집합(Superset)** — JavaScript 프로그램의 문법을 TypeScript가 그대로 받는다는 관계. 타입 오류까지 없다는 뜻은 아니다(`let x = 1; x = "a"` 는 오류가 나지만 방출되고 실행된다).
- **타입 지우기(Type Erasure)** — 컴파일러가 타입 표기를 없애고 JavaScript만 내놓는 것. 실행 중에는 타입 정보가 없다.
- **방출(Emit)** — 컴파일러가 결과 파일(`.js` · `.d.ts`)을 쓰는 일. 타입 검사와 따로 돈다.
- **건전성(Soundness)** — 검사를 통과한 프로그램이 실행 중에 타입이 어긋나지 않는다는 성질. TypeScript의 목표가 아니다.
- **구조적 타입(Structural Typing)** — 두 타입이 맞는지를 이름이 아니라 멤버의 모양으로 정하는 방식. 이름으로 정하는 쪽은 명목적 타입(Nominal Typing).
- **`any`** — 그 값에 대한 타입 검사를 끄는 타입. `never` 를 뺀 어느 타입에든 들어가고 어느 타입이든 받는다.
- **선언 파일(`.d.ts`)** — 구현 없이 타입만 적은 파일. JavaScript 라이브러리에 바깥에서 타입을 붙인다.
- **`strict`** — 엄격한 검사 플래그 여럿을 한꺼번에 켜는 설정. 6.0부터 기본으로 켜진다.
- **타입 스트리핑(Type Stripping)** — 실행기가 타입 문법을 공백으로 바꿔 지우고 바로 실행하는 것. 검사는 하지 않는다.
- **시맨틱 버저닝(Semantic Versioning)** — 호환을 깨는 변경이면 맨 앞 번호를 올리는 판 번호 규칙. TypeScript는 따르지 않는다.
- **네이티브 포트** — 컴파일러를 Go로 옮겨 쓴 구현. TypeScript 7.0이 이것이다.

---

## 실행 환경

`[측정]`이라 표시한 출력과 수치는 이 글을 쓰면서 직접 돌려 받은 것이다. 환경: `tsc` 7.0.2 · Node.js 18.19.1 · Linux 7.0.0 x86-64(24 논리 코어).

- 진단은 `--pretty false` 로 받았다. 실행 오류의 출력은 스택 줄을 뺐다.
- §7의 시간은 한 자리에서 세 번씩 쟀고 같은 PC에서 다른 작업이 함께 돌고 있었다. 배수의 크기로만 읽고 끝자리는 믿지 않는다.
- 2026-12-31 의 최신 판은 7.1.2다(npm 레지스트리의 `latest`). 이 PC의 컴파일러는 7.0.2라 7.1의 것은 돌리지 않았고 공지를 인용했다.
- Node.js의 type stripping은 이 PC의 Node.js(18)에 없어 돌리지 않았고 공식 문서를 인용했다.

## 출처

이 글은 다른 언어 특성 노트(Go · Java · Kotlin · Rust)와 달리 옮겨 온 원고가 없다. 같은 절 골격을 따라 2026-12-31 에 새로 썼다(초안 · claude-fable-5-2 · 사람의 확인 전).

사실 문장은 본문에 링크한 1차 출처(TypeScript 공식 저장소의 위키와 이슈 · 핸드북과 TSConfig 문서 · 공식 블로그 · Node.js 공식 문서 · TC39 제안 저장소 · DefinitelyTyped 저장소)를 2026-12-31 에 열어 확인한 것이고, 인용문은 그 영어 원문을 옮긴 것이다. 「한눈에」의 비유와 「전체 흐름」 · §9의 표, 그리고 여러 성질을 "JavaScript를 바꾸지 않는다"는 한 조건으로 묶은 것, §9의 서는 자리와 서지 않는 자리는 이 글의 해석이다.
