# TypeScript 탄생 ~ 1.0 (2010 ~ 2014)

> 이 편은 **원본 저장소 없이 1차 출처에서 새로 쓴 글**이다(다른 갈래의 본문 편처럼 원문을 다시 쓴 것이 아니다).\
> 그래서 「그 뒤」 편처럼 사실 문장마다 출처를 달았다 — 괄호 안의 `[n]` 은 맨 아래 「출처」 표의 번호다.\
> 다루는 때는 2010 가을 ~ 2014-09 이고, 기준일은 **2026-12-22** 다.

## 한눈에 — 쉽게 말하면

이미 사람이 가득 사는 집에 방을 새로 들이는 길은 둘이다.\
집을 허물고 새로 짓거나, 집은 그대로 두고 벽에 **떼어 낼 수 있는 안내판**만 붙이는 것이다.\
TypeScript 는 뒤의 길을 골랐다 — 이미 쓰인 JavaScript 를 그대로 받고, 그 위에 타입이라는 안내판을 붙였다가, 실행할 때는 안내판을 모두 떼어 낸다.

| 비유 | 실체 |
|------|------|
| 사람이 가득 사는 집 | 이미 쓰이고 있던 JavaScript 코드와 라이브러리 |
| 집을 허물지 않는다 | 모든 JavaScript 프로그램이 그대로 TypeScript 프로그램이다 |
| 떼어 낼 수 있는 안내판 | 타입 주석 — 검사와 편집기 도움에만 쓰이고, 내보내는 JavaScript 에서는 지워진다 |
| 남의 집 문에 붙이는 안내판 | 선언 파일(`.d.ts`) — 라이브러리 코드를 고치지 않고 타입만 따로 적는다 |

```text
TypeScript 가 하는 일 (명세 1장의 예 [9])

  입력 (.ts)                          출력 (.js)
  +-------------------------------+   +---------------------------+
  | function f(s: string) {       |   | function f(s) {           |
  |     return s;                 |-->|     return s;             |
  | }                             |   | }                         |
  +-------------------------------+   +---------------------------+
        |
        +-- 검사: f({}) 는 오류, f("hello") 는 통과
            (검사는 컴파일할 때만 하고, 출력에는 흔적이 없다)
```

그림의 코드는 1.1 판 명세 1장의 예를 줄바꿈만 바꿔 옮겼다 [9].\
이 편의 물음은 하나다 — **Microsoft 는 왜 새 언어가 아니라 "JavaScript 의 상위 집합 + 지워지는 타입"을 만들었나.**

## 연표 정보

아래 표의 날짜는 모두 출처의 글자 그대로다.

| 때 | 일 | 출처 |
|----|----|------|
| 2010 가을 | Luke Hoban 과 Steve Lucco 가 큰 JavaScript 코드를 다루는 프로젝트를 시작(사내 이름 Strada) | [3] |
| 2011-02-01 | Strada 의 첫 시연(가까운 팀 밖에서 처음) | [3] |
| 2012-10-01 | TypeScript 공개 · 0.8.0 이 npm 에 올라감 | [1] [4] [11] |
| 2012-10-05 | GitHub 의 DefinitelyTyped 저장소가 만들어짐 | [5] |
| 2013-06-18 | 0.9.0 — 제네릭 · 새 컴파일러 기반 | [6] [4] |
| 2014-04-02 | 1.0 — 안정판 · 풀 리퀘스트를 받기 시작 | [7] [4] |
| 2014-07-21 | 새 컴파일러 발표 · GitHub 로 옮김 | [8] |
| 2014-07-28 | 위키에 「TypeScript Design Goals」 첫 판 | [10] |
| 2014-09 | 언어 명세 1.1 판 | [9] |

## 시대적 배경

2012년의 공개 글은 JavaScript 가 처음에 웹 페이지의 클라이언트 쪽 스크립트 언어로 설계됐고, 오랫동안 DOM 을 다루는 이벤트 처리기 정도에 쓰였다고 적는다 [1].\
그 결과 JavaScript 에는 큰 애플리케이션을 짜고 유지하는 데 필요한 기능 — 글의 말로 "distinct contracts between components and developers" 를 만드는 기능 — 이 빠져 있었다고 본다 [1].

> **DOM(Document Object Model)** — 브라우저가 웹 페이지를 객체의 나무로 보여 주고, 스크립트가 그것을 고치게 해 주는 인터페이스.\
> 예: 버튼을 누르면 글자를 바꾸는 짧은 스크립트가 DOM 을 다루는 코드다.

그런데 쓰임은 이미 그 처음 모습을 넘어서 있었다.\
같은 글은 지난 5년 동안 JavaScript 의 속도가 9개월마다 두 배가 됐고(WebKit SunSpider 벤치마크 기준), JavaScript 가 브라우저 밖의 앱과 클라우드(Node.js 등)로 퍼졌다고 적는다 [1].\
그래서 "applications of unprecedented size" 가 JavaScript 로 쓰이기 시작했는데, 큰 JavaScript 애플리케이션을 만드는 일은 어려웠다는 것이 Microsoft 의 진단이었다 [1].

사내의 사정도 같았다.\
초기 작업을 맡았던 Luke Hoban 은 Office 의 엔지니어링 VP 들이 개발 팀이 C++ · C# 에서 JavaScript 로 빠르게 옮겨 가고 있다고 말했다고 회고한다 [3].\
그 팀들은 C++ · C# 의 타입 시스템과 Visual Studio 가 주던 생산성 도구와 확신을 그리워했다 [3].

표준 쪽의 큰 시도는 그 전에 멈췄다 — [js 01 편의 「2000s 중반 — ES4의 좌초」](../js/01-탄생-ES5.md)는 선택적 정적 타입까지 넣으려던 ES4 를 2008년에 두 진영이 버리기로 타협했다고 적는다.\
TypeScript 팀이 클래스를 표준에 맞추기로 했을 때도 ES6 가 ES4 보다 나을지는 미리 알 수 없었다고 Hoban 은 적는다 [3].

## 주요 변화 (언제·왜)

### 1) 이미 있던 세 길 — Script# · Closure Compiler · CoffeeScript (2010)

큰 JavaScript 를 다루는 도구는 TypeScript 전에도 있었다.\
공개 글은 Microsoft 안의 팀을 포함한 개발자들이 정적 타입을 위해 Script# 을, 코드 검사를 위해 jslint 같은 린트 도구를, 구성 요소 사이의 계약을 위해 Closure Compiler 를 썼다고 적는다 [1].\
Hoban 의 회고는 그 시절의 길을 셋으로 나눈다 [3].

| 길 | 하는 일 | Hoban 이 본 한계 또는 자리 |
|----|---------|---------------------------|
| Script# | C# 으로 짜고 JavaScript 로 바꾼다 | 실제로 도는 실행 모델에서 한 발 떨어져 있어 "impedance mismatch" 를 겪었다 |
| Closure Compiler(Google) | JavaScript 주석 안에 타입을 적어 압축을 돕고, 그 김에 타입 오류를 알린다 | 문법은 JavaScript 그대로다 |
| CoffeeScript | 컴파일하면 JavaScript 가 되는 언어 | JavaScript 로 옮겨지는 언어 가운데 처음으로 널리 쓰였다 |

(출처: 표 전체 [3])

세 길은 모두 한쪽이 모자랐다.\
Hoban 은 그들이 원한 것을 셋의 교차점 — JavaScript 의 의미(CoffeeScript 처럼)와 문법(Closure Compiler 처럼)에 되도록 가깝고, 타입 검사와 풍부한 도구(Script# 처럼)를 주는 언어 — 이라고 적는다 [3].\
글의 말로는 "best of all worlds" 다 [3].

여기서 이 편의 첫 결정이 나온다.\
**새 문법의 언어(Script# 의 C#, CoffeeScript)로 JavaScript 를 대신하지 않고, JavaScript 자체에 타입을 얹는다.**\
그 대가로 JavaScript 의 이상한 동작도 함께 안고 가야 한다 — 이 점은 7)절의 설계 목표 표에서 다시 나온다.

### 2) 사내 곁가지 프로젝트 Strada 와 첫 시연 (2010 ~ 2011)

Hoban 은 2010 가을에 Steve Lucco 와 함께 이 일을 시작했고, 2010 가을과 겨울 동안 곁가지 프로젝트(side-project)로 진행했다고 적는다 [3].\
사내 이름은 Strada 였다 [3].\
첫 시연을 한 달 앞두고 유일한 엔지니어였던 Lucco 가 손목을 다쳐, Hoban 은 동작하는 컴파일러 없이 경험을 보여 줄 시연을 급히 만들었다 [3].\
가까운 팀 밖에서 한 첫 Strada 시연은 2011-02-01 이었다 [3].

그 시연에는 뒤에 TypeScript 에 남은 것과 버려진 것이 섞여 있었다.\
아래 표는 Hoban 이 회고에서 짚은 것을 나눈 것이다 [3].

| 남은 것 | 바뀐 것 (시연 때 → 뒤의 TypeScript) |
|---------|-------------------------------------|
| 주석 없이 코드 안에서 타입이 흐르는 추론 | 타입을 이름 앞에 쓰기(`string name`) → 이름 뒤에 쓰기(`name: string`) |
| 구현과 타입을 한 번에 적는 클래스 | 오늘의 `any` 자리에 `var` 라는 이름 → `any` |
| 타입 없는 JavaScript 와 이어 쓰기(`extern`) | C# 꼴의 상속 `class Foo : Bar` → `extends` |
| 인터페이스 | 숫자 타입 `double` → `number` |
| 해당 없음 | HTML 의 `<script type="text/strada">` 를 페이지에서 바로 컴파일 → 따로 빌드하는 흐름 |

(출처: 표 전체 [3])

타입을 이름 뒤에 쓰게 바꾼 까닭을 Hoban 은 둘로 든다.\
타입을 앞에 두면 문법을 해석할 때 문제가 여럿 생겼고, ActionScript 와 폐기된 ECMAScript 4 처럼 `name: string` 꼴을 쓴 JavaScript 비슷한 언어의 선례가 있었다 [3].\
숫자 타입은 시연 때 `double` 이었고, `int` 도 더할까 생각했지만 그것은 JavaScript 의 의미에서 멀어지는 일이었다고 적는다 [3].\
(`double` 이 `number` 로 바뀐 것을 같은 방향 — JavaScript 의 의미에 가깝게 — 으로 읽는 것은 이 편의 설명이다. 출처는 `double` 을 버린 까닭을 따로 적지 않는다.)

페이지에서 바로 컴파일하는 꼴은 작은 CoffeeScript 프로젝트에서 흔했지만, 큰 개발 팀과 이야기해 보니 실제 운영 흐름에는 맞지 않았다 [3].\
시연 뒤 Lucco 가 첫 진짜 TypeScript 컴파일러를 만들었고, 그것으로 첫 사내 고객 — 뒤에 VS Code 가 될 것을 만들던 팀 — 이 TypeScript 를 실제로 쓰기 시작했다 [3].

### 3) 표준 쪽에 건 클래스 (2011 ~ 2012)

가장 오래 다툰 것은 클래스의 꼴이었다.\
Hoban 은 F# 과 비슷한 짧은 "functional" 클래스 문법을 원했고, 그것은 당시 흔하던 "상태를 클로저에 가두는" JavaScript 클래스 꼴과도 잘 맞았다 [3].\
그러나 진행 중이던 ECMAScript 클래스 작업은 다른 방향 — 오늘 표준이 된 프로토타입 기반 클래스 — 으로 가고 있었다 [3].

> **클로저(closure)** — 함수가 자신이 만들어진 자리의 변수를 붙잡아 두는 것.\
> 예: 바깥 함수의 지역 변수를 안쪽 함수가 계속 읽고 고치면, 그 변수는 바깥에서 볼 수 없는 "숨은 상태"가 된다.

팀은 결국 표준과 맞추는 쪽을 골랐다 [3].\
Hoban 은 그것이 당시에는 위험한 내기였다고 적는다 — ES6 가 끝내 나오지 못한 ES4 보다 나을지 미리 알 수 없었기 때문이다 [3].\
그래도 돌아보면 이 선택이 TypeScript 가 ES3 · ES5 에서 ECMAScript 2017 과 그 뒤로 자라는 동안 JavaScript 위의 "as thin as possible of a layer" 로 남게 해 준 열쇠였다고 평가한다 [3].

공개 글도 같은 말을 한다.\
TypeScript 의 클래스 선언 문법은 "emerging ECMAScript 6 standard" 의 클래스 제안에 맞췄고, 모듈도 ECMAScript 6 의 제안에 맞췄다고 적는다 [1].\
**새 기능을 따로 만들기보다 표준이 갈 길을 미리 따라간다** — 이것이 뒤의 설계 목표 "Align with current and future ECMAScript proposals." 로 적힌다 [10].

### 4) 공개 — TypeScript 0.8 (2012-10-01)

Microsoft 개발자 사업부의 부사장 S. Somasegar [2] 는 2012-10-01 의 글에서 TypeScript 를 "a new programming language that solves a very specific problem – getting JavaScript development to scale" 라고 소개했다 [1].\
같은 날 npm 에 `typescript` 0.8.0 이 올라갔다 [4].\
TypeScript 팀은 1.0 공지에서 첫 판을 "TypeScript 0.8 in October 2012" 라고 적고 [7], 10주년 글에서 공개일을 "October 1st, 2012" 로 적는다 [11].\
Anders Hejlsberg 는 공개 때 Channel 9 의 「Introducing TypeScript」 영상으로 언어를 소개했다 [1] [2].

공개 글이 내건 약속은 넷이다 [1].

| 약속 | 공개 글의 말 |
|------|-------------|
| 상위 집합 | "all JavaScript code is already TypeScript code" |
| 지워지는 타입 | 타입 주석은 출력에서 "entirely compiled away (or “erased”)" |
| 점진적 타입 | 타입은 선택이고, 개발자가 원하는 만큼 붙여 도구와 오류 찾기를 "gradually" 켠다 |
| 기존 라이브러리 설명 | 선언 파일("declare files")로 라이브러리 코드를 고치지 않고 타입을 붙인다 |

(출처: 표 전체 [1])

> **상위 집합(superset)** — 다른 언어의 모든 프로그램을 그대로 받으면서 무언가를 더한 언어.\
> 예: 공개 글의 말대로 기존 JavaScript 프로그램을 TypeScript 파일에 그대로 "copy-and-paste" 할 수 있다 [1].

> **점진적 타입(gradual typing)** — 타입을 한꺼번에 다 붙이지 않고, 붙인 만큼만 검사받는 방식.\
> 예: 파일 하나를 옮겨 놓고 함수 몇 개에만 타입을 적어도 컴파일된다.

열림도 처음부터 약속의 일부였다.\
언어 명세는 Open Web Foundation 의 OWFa 1.0 아래에, 컴파일러는 CodePlex 에서 Apache 2.0 라이선스로 공개됐다 [1].\
글은 TypeScript 가 ECMAScript 표준을 정하는 TC39 의 작업 위에 서 있고, 공동체가 원하면 TypeScript 를 표준 기구에 낼 수도 있다고 적는다 [1].

> **TC39** — JavaScript 의 공식 표준인 ECMAScript 를 정하는 Ecma International 의 위원회.\
> 예: 2012-10-15 의 Microsoft 글은 TC39 를 "Ecma International’s TC39 committee" 라 부르고, ECMAScript 의 방향을 정하는 곳이라고 적는다 [2].

공개 직후 타입을 남이 대신 적는 흐름도 시작됐다.\
GitHub 의 DefinitelyTyped 저장소는 2012-10-05 에 만들어졌다 [5].\
0.9 공지는 DefinitelyTyped 같은 공동체 프로젝트로 라이브러리 타입의 생태계가 생겼다고 적는다 [6].\
그 생태계의 이야기는 「03 생태계 정착」 편(준비 중)과 [js 05 편의 「4. TypeScript」](../js/05-빌드-생태계.md)가 다룬다.

### 5) 명세가 적은 규칙 — 지워지는 타입 · 구조적 타입 · 앰비언트 선언

1.0 뒤 첫 명세(1.1 판, 2014-09)의 1장은 TypeScript 를 이렇게 정의한다 — "TypeScript is a syntactic sugar for JavaScript." [9]\
이어서 TypeScript 문법이 ES5 문법의 상위 집합이고, 모든 JavaScript 프로그램이 TypeScript 프로그램이라고 적는다 [9].\
컴파일러는 파일 안에서만 변환하고 변수 이름을 바꾸지 않아, 출력된 JavaScript 를 직접 디버깅하기 쉽다고도 적는다 [9].

**첫째 규칙은 지워지는 타입이다.**\
명세는 "In general, TypeScript erases all type information before emiting JavaScript." 라고 적는다 [9].\
「한눈에」의 그림이 그 예다 — 타입 주석 `: string` 은 검사에만 쓰이고 출력에서 사라진다 [9].\
뒤의 설계 목표는 이 성질을 "Impose no runtime overhead on emitted programs." 라고 적는다 [10].

**둘째 규칙은 구조적 타입이다.**\
명세는 "Object types are compared structurally." 라고 적는다 [9].\
아래는 명세 1.4절의 예를 줄바꿈만 바꿔 옮긴 것이다 [9].

```typescript
interface Point {
    x: number;
    y: number;
}
function getX(p: Point) {
    return p.x;
}
class CPoint {
    x: number;
    y: number;
    constructor(x: number,  y: number) {
        this.x = x;
        this.y = y;
    }
}
getX(new CPoint(0, 0));  // Ok, fields match
getX({ x: 0, y: 0, color: "red" });  // Extra fields Ok
getX({ x: 0 });  // Error: supplied parameter does not match
```

`CPoint` 는 `Point` 를 구현한다고 선언하지 않았는데도 통과한다 — 필요한 멤버를 모두 갖췄기 때문이다 [9].\
클래스는 원하면 `implements` 로 인터페이스를 구현한다고 밝혀 검사를 받을 수 있다 [9].

> **구조적 타입(structural typing)** — 타입의 이름이 아니라 가진 멤버의 모양이 맞는지로 호환을 정하는 방식. 반대는 이름으로 정하는 명목적 타입(nominal typing)이다.\
> 예: 위 코드의 객체 리터럴 `{ x: 0, y: 0, color: "red" }` 는 어떤 타입으로도 선언되지 않았지만 `Point` 자리에 들어간다.

왜 구조적이어야 했나는 지워지는 타입에서 나온다.\
타입이 실행 때 남지 않으니, 실행 중에 "이 객체는 `Point` 클래스로 만들었나"를 물을 길이 없다.\
JavaScript 코드는 객체 리터럴을 아무 데서나 만들어 넘기므로, 모양을 보는 쪽이 이미 쓰인 코드를 그대로 받는다.\
(이 두 문장은 명세 1.4절과 설계 목표 "Use a consistent, fully erasable, structural type system." [10] 을 잇는 이 편의 설명이다 — 출처가 이 인과를 한 문장으로 적지는 않는다.)

**셋째 규칙은 앰비언트 선언이다.**\
명세는 앰비언트 선언이 변수를 TypeScript 의 범위에 들이지만 "has zero impact on the emitted JavaScript program" 이라고 적는다 [9].\
다른 구성 요소가 그 변수를 대 준다고 컴파일러에게 알리는 장치다 — 명세의 예는 jQuery 를 쓰려고 `declare var $;` 를 적는 것이다 [9].\
기본으로 들어가는 `lib.d.ts` 가 JavaScript 내장 라이브러리와 DOM 의 선언을 준다 [9].

> **앰비언트 선언(ambient declaration)** — 구현 없이 "이런 이름이 어딘가에 있다"는 타입 정보만 적는 선언. 출력 코드에는 아무것도 남지 않는다.\
> 예: `declare var document;` — 명세는 타입을 적지 않으면 `any` 로 추론되고, `any` 는 도구가 그 객체에 대해 아무것도 가정하지 않는다는 뜻이라고 적는다 [9].

### 6) 0.9 — 제네릭과 다시 짠 컴파일러 (2013-06-18)

0.9.0 은 2013-06-18 에 나왔다 [6] [4].\
공지는 이 판을 그때까지 가장 큰 갱신이라 부르고, 0.8 사용자가 가장 많이 원한 기능을 제네릭이라고 적는다 [6].\
공지는 0.9 의 언어 변화가 JavaScript API 의 꼴을 "accurate and faithful descriptions" 로 적게 하는 데 맞춰져 있다고 말한다 [6].

> **제네릭(generics)** — 타입을 매개변수로 받아, 입력과 출력의 타입 관계를 적는 기능.\
> 예: 배열의 `map` 은 원소 타입 `T` 를 받아 콜백이 돌려주는 타입 `U` 의 배열을 돌려준다.

공지의 예는 JavaScript 의 `Array#map` 을 타입으로 적은 것이다 [6].

```typescript
interface Array<T> {
    // ...
    map<U>(callbackfn: (value: T, index: number, array: T[]) => U): U[];
    // ...
}
var array: Array<string> = ["John", "Sam", "George"];
var lengths = array.map((val, idx, arr) => val.length);
```

여기서 눈여겨볼 것은 새 기능이 **JavaScript 의 새 동작이 아니라, 이미 있는 JavaScript API 를 설명하는 힘**이라는 점이다.

컴파일러도 이때 크게 바뀌었다.\
공지는 다시 설계한 컴파일러가 편집기 안의 증분 성능을 높이려는 것이고, 이미 TypeScript 로 쓰이는 "100k+ line of code" 규모의 코드베이스에 맞추려는 것이라고 적는다 [6].\
대가도 적었다 — 명령줄 컴파일은 0.8 보다 다소 느려졌다 [6].

### 7) 1.0 — 안정판과 열린 저장소 (2014-04-02 ~ 2014-09)

1.0 은 2014-04-02 에 나왔다 [7] [4].\
공지는 1.0 이 안정된 플랫폼을 주어 사용자가 애플리케이션을 만들고, "type definition files files that are compatible with future TypeScript versions" 를 만들고 나눌 수 있게 한다고 적는다 [7].\
공지는 TypeScript 로 쓰인 코드베이스 가운데 50만 줄을 넘는 것도 있다고 적는다 [7].

1.0 은 기여의 문도 열었다.\
공지는 이날부터 컴파일러와 언어 서비스에 대한 풀 리퀘스트를 받는다고 적는다 — 처음에는 버그 수정 · 문서 · 정리에 집중한다 [7].\
2014-07-21 에는 두 가지를 알렸다 — 새 컴파일러, 그리고 CodePlex 에서 GitHub 로 옮기기다 [8].\
새 컴파일러는 같은 1.0 명세를 따르면서 실제 코드를 지금 컴파일러보다 "5x faster" 로 컴파일했고, 목표는 새 기능이 아니라 더 깨끗한 구조라고 적었다 [8].

같은 해 여름, 팀은 그동안의 결정 규칙을 글로 남겼다.\
위키의 「TypeScript Design Goals」는 2014-07-28 에 처음 만들어졌다 [10].\
아래 표는 그 첫 판에서 이 편의 결정과 바로 닿는 것만 고른 것이다(원문 그대로) [10].

| 목표 / 하지 않을 것 | 원문 |
|---------------------|------|
| 목표 | "Impose no runtime overhead on emitted programs." |
| 목표 | "Preserve runtime behavior of all JavaScript code." |
| 목표 | "Use a consistent, fully erasable, structural type system." |
| 하지 않을 것 | "Apply a sound or "provably correct" type system. Instead, strike a balance between correctness and productivity." |
| 하지 않을 것 | "Provide an end-to-end build pipeline." |
| 하지 않을 것 | "Provide additional runtime functionality or libraries. Instead, use TypeScript to describe existing libraries." |

(출처: 표 전체 [10] — 첫 판 `53ffa9b`)

2014-09-16 에는 목표 하나가 더해졌다 — "Do not cause substantial breaking changes from TypeScript 1.0." [10]

> **건전한(sound) 타입 시스템** — 검사를 통과한 프로그램이 실행 중에 타입 오류를 일으키지 않는다고 보장하는 타입 시스템.\
> 예: 설계 목표는 이것을 "하지 않을 것"에 넣고, 정확성과 생산성 사이의 균형을 고른다고 적는다 [10].

## 영향과 의의

2022-10-01 의 10주년 글은 설계 목표가 놀랄 만큼 잘 버텼다고 적는다 [11].\
글은 "Impose no runtime overhead on emitted programs." 같은 목표들이 TypeScript 를 "simply being a type-checker for JavaScript" 쪽으로 이끌었다고 말한다 [11].\
그래서 팀은 타입 시스템에 집중하고, 새 런타임 문법과 동작을 더하지 않았다 [11].

지워지는 타입의 뜻도 그 글이 한 문장으로 적는다 — "converting TypeScript to JavaScript needed to be as easy as stripping away types." [11]\
글은 이것을 깨닫는 데 초기에 "a few missteps" 가 있었다고 인정한다 [11].\
지금은 쓸모 있는 런타임 기능이 없을 때 TypeScript 에 바로 넣지 않고, TC39 에서 표준으로 밀어 모든 JavaScript 개발자가 쓰게 한다고 적는다 [11].

"빌드 파이프라인을 끝까지 맡지 않는다"는 결정도 오래 남았다.\
10주년 글은 TypeScript 가 린터 · 번들러 · 압축기 · 빌드 조율 도구가 되어 달라는 요청을 여러 번 받았지만, 다른 도구를 밀어내지 않고 함께 맞물리는 쪽을 지켰다고 적는다 [11].\
컴파일러가 하던 일을 다른 도구가 나눠 갖게 된 이야기는 「04 모듈 · 빌드 · 런타임」 편(준비 중)의 몫이다.

이 편의 물음으로 돌아가면 답은 이렇다.\
TypeScript 는 JavaScript 를 대신하는 언어가 되려 하지 않았다.\
이미 쓰인 코드를 그대로 받고(상위 집합), 실행에 흔적을 남기지 않고(지워지는 타입), 모양으로 맞추고(구조적 타입), 남의 라이브러리를 고치지 않고 설명했다(선언 파일).\
그 대가로 완전한 안전(건전성)을 내려놓았다 — 그 맞바꿈이 어디까지 갔는지는 「02 타입 시스템 진화」 편(준비 중)이 다룬다.

## 용어 풀이

본문에서 이미 인용 블록으로 푼 말(DOM · 클로저 · 상위 집합 · 점진적 타입 · TC39 · 구조적 타입 · 앰비언트 선언 · 제네릭 · 건전한 타입 시스템)은 그 자리에 두고 여기서 되풀이하지 않았다.

- **선언 파일(`.d.ts`)** — 구현 없이 타입 정보만 담은 파일. 공개 글은 "declare files" 라 부르고, 명세는 기본 선언 파일 `lib.d.ts` 를 든다 [1] [9].
- **언어 서비스(language service)** — 편집기에 자동 완성 · 오류 표시 같은 기능을 주는 컴파일러 옆의 부품. 1.0 은 컴파일러와 함께 이것에 대한 풀 리퀘스트를 받기 시작했다 [7].
- **`any`** — 도구가 그 값에 대해 아무것도 가정하지 않는 타입 [9]. Strada 시연 때는 이 자리의 이름이 `var` 였다 [3].

## 출처

이 편은 원본 저장소 없이 아래 출처를 열어 새로 썼다(모두 2026-12-22 에 열었다).\
인용은 출처의 글자 그대로이고, 날짜는 글에 박힌 발행일 또는 저장소의 기록이다.

| # | 제목 | URL | 발행일 | 종류 |
|---|------|-----|--------|------|
| 1 | TypeScript: JavaScript Development at Application Scale (S. Somasegar) | https://learn.microsoft.com/en-us/archive/blogs/somasegar/typescript-javascript-development-at-application-scale | 2012-10-01 | 1차 · 공식 블로그(보관본) |
| 2 | TypeScript: A New Open and Interoperable Programming Language (Kerry Godes) | https://learn.microsoft.com/en-us/archive/blogs/openness/typescript-a-new-open-and-interoperable-programming-language | 2012-10-15 | 1차 · 공식 블로그(보관본) |
| 3 | The first TypeScript demo (Luke Hoban) | https://hackernoon.com/the-first-typescript-demo-905ea095a70f | 2017-10-09 | 1차 · 당사자의 회고 |
| 4 | npm 레지스트리 `typescript` 의 `time` 기록 | https://registry.npmjs.org/typescript | 기록(0.8.0 = 2012-10-01T15:35:41Z · 0.9.0 = 2013-06-18 · 1.0.0 = 2014-04-02) | 1차 · 배포 기록 |
| 5 | GitHub API — DefinitelyTyped 저장소의 `created_at` | https://api.github.com/repos/DefinitelyTyped/DefinitelyTyped | 2012-10-05T16:39:45Z | 1차 · 저장소 기록 |
| 6 | Announcing TypeScript 0.9 | https://devblogs.microsoft.com/typescript/announcing-typescript-0-9/ | 2013-06-18 | 1차 · 공식 블로그 |
| 7 | Announcing TypeScript 1.0 (Jonathan Turner) | https://devblogs.microsoft.com/typescript/announcing-typescript-1-0/ | 2014-04-02 | 1차 · 공식 블로그 |
| 8 | New Compiler and Moving to GitHub | https://devblogs.microsoft.com/typescript/new-compiler-and-moving-to-github/ | 2014-07-21 | 1차 · 공식 블로그 |
| 9 | TypeScript Language Specification, Version 1.1 (`v1.1` 태그의 `doc/`) | https://github.com/microsoft/TypeScript/blob/v1.1/doc/TypeScript%20Language%20Specification.docx | 2014-09 | 1차 · 언어 명세 |
| 10 | TypeScript Design Goals (위키) · 그 편집 기록 | https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals · https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals/_history | 첫 판 2014-07-28 · 1.0 호환 목표 2014-09-16 | 1차 · 공식 저장소 위키 |
| 11 | Ten Years of TypeScript | https://devblogs.microsoft.com/typescript/ten-years-of-typescript/ | 2022-10-01 | 1차 · 공식 블로그 |

- [3] 은 Microsoft 의 공식 글이 아니라 초기 작업을 맡았던 당사자의 회고다. 2010 ~ 2011 의 사내 일은 이 글 하나에만 기대므로, 「연표 정보」의 2010 · 2011 두 줄과 1) · 2) · 3)절의 Strada 이야기는 그 글의 주장으로 읽는다.
- [3] 의 원래 자리(Medium)는 열람이 막혀(403) 같은 저자의 HackerNoon 게재본을 열었다.
- [10] 의 편집 기록은 위키 저장소(`TypeScript.wiki.git`)를 받아 `git log` 로 읽었다 — 첫 판 `53ffa9b`(2014-07-28) · 1.0 호환 목표를 더한 `18b9d50`(2014-09-16).
- [9] 는 1.0 뒤의 첫 명세다(저장소의 커밋 `542f3601` 「Language Specification updated to version 1.1」, 2014-09-03). 1.0 판 명세(Version 1.0, April 2014)도 저장소의 첫 커밋 `214df64e`(2014-07-12)의 `doc/` 에 있고, 이 편이 인용한 1장의 문장과 예는 두 판이 글자까지 같다.

### 확인하지 못해 뺀 것

아래 표는 쓸까 했지만 출처를 열어 확인하지 못해 넣지 않은 것이다.

| 주장하지 않은 것 | 어디를 열었나 | 무엇을 못 찾았나 |
|------------------|--------------|------------------|
| Anders Hejlsberg 가 언어의 설계를 이끌었다 | [1] · [2] · [3] | [2] 는 그가 소개 영상에 나왔다고만, [3] 은 "Anders and the team" 이라고만 적는다. 설계를 이끌었다는 문장은 없다 |
| 1.0 을 어느 행사에서 발표했나 | [7] | 행사 이름 |
| Channel 9 「Introducing TypeScript」 영상의 내용 | 열지 않았다 | 영상의 말 — 그래서 영상의 내용은 적지 않았다 |
| DefinitelyTyped 를 누가 만들었나 | [5] | 만든 사람(저장소 기록은 만든 날만 준다) |
