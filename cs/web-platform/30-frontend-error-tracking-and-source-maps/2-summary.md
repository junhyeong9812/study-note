# web-platform/30-frontend-error-tracking-and-source-maps — 프론트엔드 에러 추적과 소스맵: 남의 브라우저에서 난 오류를 모으고 원본 줄로 되돌린다 — 정리 (힌트)

## 해결하는 문제

이 글이 메우는 자리부터 적는다. [08번](../08-web-performance-vitals/2-summary.md)은 사용자 브라우저에서 **성능 지표**를 모아 보내는 법(RUM)을 다뤘고, [20번](../20-performance-budgets-and-regression-gates/2-summary.md)은 배포 **전에** 회귀를 막는 게이트를 다뤘다. [09번](../09-js-modules-and-bundling/2-summary.md)은 번들을 축소하고 파일 이름에 내용 해시를 넣는다는 데까지 갔다. 그런데 배포한 **뒤에** 사용자 브라우저에서 난 예외를 어떻게 알게 되고, 축소한 파일의 `1:32` 같은 위치를 어떻게 원본의 줄로 읽는지는 이 영역에 없었다. [23번](../23-web-symptom-index/2-summary.md)은 "`error` · `unhandledrejection` 수집"을 이미 갖췄다고 놓고 증상을 찾는다. 이 글은 그 전제를 채운다.

서버의 오류와 견주면 빈자리가 넷이다.

```text
  서버에서 난 오류                          브라우저에서 난 오류
  내 기계에서 난다 → 로그에 남는다            남의 기계에서 난다 → 그 사람의 콘솔에 찍히고 끝   ① 모으기
  스택이 소스의 줄 그대로다                  축소한 한 줄짜리 파일의 1:32 다                  ② 되돌리기
  지금 도는 판이 하나다(배포 중에는 둘쯤)     닫지 않은 탭마다 옛 판이 돈다                    ③ 릴리스와 묶기
  소스는 서버 밖으로 안 나간다               되돌리는 표(소스맵)에 원본이 통째로 들어 있다      ④ 숨기기
```

쉬운 예: 번역서의 독자가 "37쪽 둘째 줄이 이상하다"고 알려 왔다. 원서의 어디인지 찾으려면 번역판 쪽수와 원서 쪽수를 잇는 대응표가 있어야 한다. 대응표는 판마다 다르므로 독자가 읽은 것이 몇 판인지도 알아야 한다. 그리고 그 대응표에 원서 전문이 붙어 있다면, 서점에 번역서와 함께 내놓을지는 따로 정할 일이다.

똑같은 구조다. 독자는 사용자, 번역서는 축소한 번들, 대응표는 소스맵, 판은 릴리스다.

  - *에러 추적(error tracking)*: 사용자 브라우저에서 난 오류를 모아 서버로 보내고, 같은 것끼리 묶어 "무엇이 · 어느 배포부터 · 몇 명에게" 났는지 보이게 하는 일.
  - *축소(minify)*: 동작은 그대로 두고 공백을 없애고 이름을 한두 글자로 줄여 파일을 작게 만드는 빌드 단계([09번](../09-js-modules-and-bundling/2-summary.md) 3절의 ④).
  - *소스맵(source map)*: 생성된 파일의 (줄, 열)을 원본 파일의 (줄, 열)로 잇는 JSON 파일.
  - *릴리스(release)*: 배포한 코드의 한 판. 이 글에서는 그 판에 붙인 이름(판 번호나 커밋 해시)까지 가리킨다.

실무 예:
- 대시보드의 오류 대부분이 `Script error.` 한 줄이다. 파일도 줄도 없다(장애 1).
- 스택이 `app.min.js:1:48213`(예시) 같은 줄뿐이라 어느 코드인지 알 수 없다(장애 2).
- 되돌린 줄을 보고 고쳤는데 오류가 그대로다. 알고 보니 다른 릴리스의 맵이었다(장애 3).

## 동작·원리

### 1. 오류가 새어 나오는 길 — error · unhandledrejection · 자원 실패

브라우저는 잡히지 않은 오류를 종류에 따라 다른 이벤트로 알린다. 수집기는 이 길을 따로따로 들어야 한다.

```text
  무엇이 났나                         어디로 오나                          무엇이 들어 있나
  동기로 던져진 예외(핸들러 · 타이머)  → window 의 error (ErrorEvent)       message · filename · lineno · colno · error
  잡지 않은 Promise 거부 · async 의 throw → window 의 unhandledrejection    promise · reason
  자원(img · script · link) 을 못 받음  → 그 요소의 error (버블하지 않는다)   target 뿐 — 메시지 없음
  try/catch 가 삼킨 것                → 어디로도 안 온다                   직접 넘겨야 한다
```

- **스크립트 오류**: HTML 표준 §8.1.4.6 "Runtime script errors"의 report an exception 단계가 전역 객체에 `error`를 `ErrorEvent`로 낸다. `ErrorEvent`는 `message` · `filename` · `lineno` · `colno` · `error`를 가진다. 값은 표준이 정하지 않는다("implementation-defined values derived from exception").
- **Promise 거부**: MDN `Window: error event`는 이 이벤트가 동기로 던져진 스크립트 오류에만 난다고 적는다. Promise가 거부됐고(`async` 함수 안의 잡히지 않은 `throw` 포함) 거부 핸들러가 없으면 `unhandledrejection`이 대신 난다. 거부가 언제 "잡히지 않았다"로 판정되는지는 [js/syntax/37](../../../languages/js/syntax/37-promise-state-model/2-summary.md)에 있다.
- **자원 실패**: MDN `HTMLElement: error event`는 이 이벤트가 취소할 수 없고 버블하지 않는다고 적는다. `window`에서 받으려면 캡처 단계의 리스너여야 한다(이벤트의 단계는 [04번](../04-dom-and-event-model/2-summary.md)).
- **삼킨 오류**: `catch`가 받은 오류는 이벤트를 내지 않는다(실험 라). 프레임워크가 안에서 잡은 오류도 그럴 수 있어, 프레임워크는 따로 알리는 자리를 둔다. React는 Error Boundary가 잡은 오류를 `onCaughtError`로, 잡지 못한 오류를 `onUncaughtError`로 넘겨받는 `createRoot`의 옵션을 두고, 이것으로 자체 오류 보고를 만들라고 적는다(react.dev `createRoot`).

### 실험: 오류 열한 가지가 어느 리스너로 오는가

수집기를 페이지의 첫 스크립트로 싣고, 경우마다 새 페이지에서 받은 것을 찍었다. 페이지의 출처는 `http://A`, 다른 출처(CDN 구실)는 `http://B`다(둘은 포트가 다른 루프백 서버).

- ① 버블 단계의 `window` `error` 리스너 — `message` · `filename` · `lineno` · `colno` · `error` · `target`을 적는다.
- ② 캡처 단계의 `window` `error` 리스너 — 대상이 `window`가 아닌 것만 적는다(스크립트 오류는 ①이 받는다).
- ③ `unhandledrejection` 리스너 — `reason`을 적는다.

`(실험, headless Chrome 159.0.8154.58, 2027-01-01)` 세 번 돌려 같은 출력이다. 포트 번호는 `A` · `B`로 바꿔 적었다.

```text
[가. 동기 throw(타이머 안)]
  {"via":"error(bubble)","isErrorEvent":true,"message":"Uncaught TypeError: Cannot read properties of null (reading 'x')","filename":"http://A/case.html","lineno":1,"colno":146,"error":"TypeError","target":"window"}
[나. 잡지 않은 Promise 거부]
  {"via":"unhandledrejection","reason":"Error: 결제 API 실패","hasStack":true}
[다. async 함수 안의 throw]
  {"via":"unhandledrejection","reason":"Error: async 안","hasStack":true}
[라. try/catch 로 삼킨 오류]
  (수집기가 받은 것 없음)
[마. 없는 이미지]
  {"via":"error(capture)","isErrorEvent":false,"target":"IMG","src":"http://A/no-such.png"}
[바. 없는 스크립트]
  {"via":"error(capture)","isErrorEvent":false,"target":"SCRIPT","src":"http://A/no-such.js"}
[사. 다른 출처 스크립트(crossorigin 없음)]
  {"via":"error(bubble)","isErrorEvent":true,"message":"Script error.","filename":"","lineno":0,"colno":0,"error":null,"target":"window"}
[아. 다른 출처 스크립트(crossorigin + 서버의 ACAO)]
  {"via":"error(bubble)","isErrorEvent":true,"message":"Uncaught TypeError: Cannot read properties of undefined (reading 'color')","filename":"http://B/cors/cdn/widget.js","lineno":3,"colno":23,"error":"TypeError","target":"window"}
[자. crossorigin 만 달고 서버는 ACAO 없음]
  {"via":"error(capture)","isErrorEvent":false,"target":"SCRIPT","src":"http://B/cdn/widget.js"}
[차. 다른 출처 스크립트의 Promise 거부(crossorigin 없음)]
  (수집기가 받은 것 없음)
[카. 같은 것(crossorigin + ACAO)]
  {"via":"unhandledrejection","reason":"Error: cdn rejected","hasStack":true}
```

- (가)와 (나) · (다)는 서로 다른 리스너로 온다. `error`만 들으면 `async` 코드의 오류를 전부 놓친다.
- (마) · (바)는 버블 리스너 ①에는 오지 않고 캡처 리스너 ②에만 왔다. `ErrorEvent`가 아니라서 메시지도 줄 번호도 없다. 남길 수 있는 것은 어느 요소의 어느 주소였는지뿐이다.

### 2. "Script error." — 다른 출처의 스크립트는 가려진다

위 실험 (사)가 그 한 줄이다. 메시지는 `Script error.`, 파일 이름은 빈 문자열, 줄과 열은 0, `error`는 `null`이다.

- HTML 표준은 클래식 스크립트에 *muted errors*라는 참 · 거짓 값을 둔다. 표준의 설명: "This is used to mute errors for cross-origin scripts, since that can leak private information." 다른 출처에서 CORS 없이 받은 스크립트가 여기에 든다.
- report an exception 단계는 이 값이 참이면 `message`를 `"Script error."`로, `filename`을 빈 문자열로, `lineno` · `colno`를 0으로, `error`를 null로 바꾼다. 실험 (사)의 값과 글자까지 같다.
- Promise 거부는 더 조용하다. MDN은 다른 출처 스크립트에서 난 거부는 `unhandledrejection`을 내지 않는다고 적는다. 실험 (차)에서 수집기는 아무것도 받지 못했다.
- 푸는 법은 양쪽을 함께 바꾸는 것이다. `<script>`에 `crossorigin="anonymous"`를 달고, 스크립트를 주는 서버가 `Access-Control-Allow-Origin`을 붙인다. 실험 (아) · (카)에서 메시지 · 파일 · 줄 · 스택이 다 왔다. CORS의 규칙은 [security/21](../../security/21-same-origin-and-cors/2-summary.md)에 있다.
- 한쪽만 바꾸면 풀리지 않는다. 서버가 헤더만 붙이고 속성을 달지 않으면 여전히 `Script error.`다(따로 돌려 확인했다). 속성만 달면 더 나빠진다. 실험 (자)처럼 서버가 헤더를 주지 않으면 스크립트가 아예 실리지 않아, 오류가 가려지는 대신 기능이 사라진다.

### 3. 축소한 번들의 스택은 왜 읽을 수 없나

오류의 스택은 `error.stack`이라는 문자열로 온다.

- `Error.prototype.stack`은 표준이 아니다. MDN은 주요 엔진이 모두 구현하지만 문자열의 정확한 내용에 기댈 수 없다고 적는다. 형식도 다르다. V8은 `at 함수 (파일:줄:열)`, SpiderMonkey와 JavaScriptCore는 `함수@파일:줄:열`이다. 받는 쪽은 형식마다 따로 읽어야 한다.
- 스택의 위치는 **브라우저가 실행한 파일**의 위치다. 아래 실험의 축소한 번들은 코드가 한 줄에 다 있어 줄은 모두 1이고 열만 다르다. 함수 이름도 `n` · `c`로 바뀌어 있다(아래 실험 나).
- 맵을 공개해 두어도 달라지지 않는다. esbuild 문서: "the browser only uses the source maps to alter the display of stack traces when they are logged to the console. The stack traces themselves are not modified so inspecting error.stack in your code will still give the unmapped stack trace". 개발자 도구의 화면만 바뀌고, 스크립트가 읽는 문자열은 그대로다.

그래서 되돌리는 일은 오류를 **받은 쪽**이 한다. 소스맵 표준(ECMA-426)의 들머리도 목표 가운데 하나로 "Support server-side stack trace deobfuscation"을 든다.

### 4. 소스맵의 형식 — 생성 위치를 원본 위치로

소스맵은 JSON 객체 하나다. ECMA-426(2026-12-14 초안을 봤다) 9절의 필드는 다음과 같다.

| 필드 | 뜻 |
|---|---|
| `version` | 늘 정수 3이다 |
| `sources` | 원본 파일의 목록(주소나 경로) |
| `sourcesContent` | 원본 파일의 **내용** 목록. 선택이다. `sources`와 같은 차례 |
| `names` | 원본의 이름(함수 · 변수) 목록. 선택이다 |
| `mappings` | 위치 대응을 부호화한 문자열 하나 |
| `file` · `sourceRoot` · `ignoreList` | 생성 파일의 이름 · `sources` 앞에 붙일 뿌리 · 서드파티로 볼 `sources`의 번호 |

`mappings`가 본문이다. 표준 9.2절의 구조를 그림으로 옮긴다.

```text
  mappings = "MACO,SAASA,EAAYC,…;…;…"
              └┬─┘ └─┬─┘        │
            조각 하나(segment)   └ `;` 마다 생성 파일의 다음 줄
            `,` 로 나눈다

  조각의 칸(1개 · 4개 · 5개)                         값은 앞 조각과의 차이다
   ① 생성 파일의 열       — 줄이 바뀌면 0부터 다시
   ② sources 의 번호      ┐
   ③ 원본의 줄            ├ 파일 끝까지 이어서 더한다
   ④ 원본의 열            │
   ⑤ names 의 번호(선택)  ┘
  줄 · 열 · 번호는 모두 0부터 센다.

  칸 하나 = base64 VLQ. 글자 하나가 6비트다.
   M = 12 = 0 0110 0  → 이어짐 0 · 값 0110(=6) · 부호 0  → +6
       맨 위 비트: 뒤에 글자가 더 있나   맨 아래 비트(첫 글자만): 부호
   "MACO" → [6, 0, 1, 7]  = 생성 열 6 · sources[0] · 원본 줄 1 · 원본 열 7
```

- 차이로 적는 까닭은 크기다. 표준의 주: VLQ 부호화는 앞선 판(Revision 2)보다 소스맵을 50% 줄였다(Google Calendar로 한 시험).
- 칸이 1개인 조각은 원본이 없는 생성 코드(컴파일러가 만든 코드), 4개는 이름이 없는 대응, 5개는 이름까지 있는 대응이다(표준 9.2절의 주).
- **찾기**: 스택의 (줄, 열)이 주어지면 생성 위치가 그보다 크지 않은 마지막 조각을 고른다(표준 12.1절). 그 줄에 조각이 있으면 생성 열이 그 열보다 크지 않은 마지막 것이다. 표준은 푼 조각을 생성 위치 순으로 정렬해 두므로(9.2.3절) 이진 탐색으로 찾을 수 있다.
- **번들이 맵을 가리키는 법**은 둘이다(표준 11.1절). 파일 끝의 주석 `//# sourceMappingURL=app.min.js.map`과 HTTP 응답 헤더 `SourceMap: <url>`이다. 둘 다 있으면 헤더가 이긴다. 둘 다 없어도 맵은 쓸 수 있다. 맵을 가진 쪽이 어느 파일의 것인지 알기만 하면 된다(5절 · 6절).

### 실험: 축소한 스택을 손으로 되돌린다

파일 셋짜리 앱을 esbuild로 묶고 축소했다. 결제 버튼을 누르면 쿠폰이 없는 장바구니가 `applyCoupon`에 들어가 `TypeError`가 난다.

```js
// src/price.js — src/cart.js 의 checkout(cart) 가 applyCoupon(total, cart.coupon) 을 부른다
// 내부 규칙: 쿠폰 VIP2026 은 30% 할인이다 (밖에 알리지 않는다)
export function applyCoupon(total, coupon) {
  if (coupon.code === 'VIP2026') return Math.round(total * 0.7);
  return total;
}
```

`(실험, esbuild 0.28.2 · headless Chrome 159.0.8154.58 · Node v18.19.1, 2027-01-01)` 세 번 돌려 같은 출력이다. 출처는 `http://app`으로 바꿔 적었다.

```text
== 2-가. 축소하지 않은 번들의 스택
TypeError: Cannot read properties of undefined (reading 'code')
    at applyCoupon (http://app/v1-plain/app.js:4:16)
    at checkout (http://app/v1-plain/app.js:11:12)
    at HTMLButtonElement.<anonymous> (http://app/v1-plain/app.js:17:50)

== 2-나. 축소한 번들 + 공개한 맵(파일 끝에 sourceMappingURL 주석)
error 이벤트: filename=http://app/v1-linked/app.min.js lineno=1 colno=32
TypeError: Cannot read properties of undefined (reading 'code')
    at n (http://app/v1-linked/app.min.js:1:32)
    at c (http://app/v1-linked/app.min.js:1:136)
    at HTMLButtonElement.<anonymous> (http://app/v1-linked/app.min.js:1:289)
서버가 받은 요청: 200 /v1-linked/app.min.js

== 2-다. mappings 의 첫 조각 셋을 손으로 푼다
MACO   → [6, 0, 1, 7]
SAASA  → [9, 0, 0, 9, 0]
EAAYC  → [2, 0, 0, 12, 1]

== 2-라. 스택의 프레임을 v1 맵으로 되돌린다(직접 짠 풀이)
n @ 1:32  →  app/src/price.js:3:14
c @ 1:136  →  app/src/cart.js:5:10  이름 applyCoupon
HTMLButtonElement.<anonymous> @ 1:289  →  app/src/main.js:5:48  이름 checkout
```

- (나)에서 맵이 공개돼 있어도 `error.stack`은 축소한 위치 그대로다. 서버가 받은 요청에도 `.map`이 없다. 이 실행에서 브라우저는 맵을 받지 않았다(개발자 도구를 열지 않은 headless 실행이다).
- (다)의 첫 조각은 4절의 그림과 같다. 둘째 조각 `SAASA`는 생성 열을 9 더해 15, 원본 열을 9 더해 16으로 옮기고 `names[0]`(`applyCoupon`)을 가리킨다.
- (라)의 풀이는 표준 9.2절을 따라 직접 짰다. Node의 `SourceMap.findEntry`도 세 프레임에 같은 위치를 냈다(출력은 싣지 않았다). `price.js:3:14`는 `coupon.code`의 `code`다. 오류 메시지(`reading 'code'`)와 맞는다.
- 프레임에 붙은 "이름"을 조심한다. `c @ 1:136`의 이름은 `applyCoupon`인데, 그 프레임이 속한 함수는 `checkout`이다. 맵은 **그 위치에 있는 토큰**의 원래 이름을 줄 뿐, 그 위치를 감싼 함수의 이름을 주지 않는다. 감싼 함수의 이름과 범위를 맵에 싣자는 제안("scopes")이 TC39의 소스맵 그룹에서 3단계에 있다.

### 5. 올리기와 숨기기 — 맵을 누구에게 줄 것인가

맵은 오류를 되돌리는 쪽에게 필요하다. 사용자의 브라우저에게는 필요 없다(3절). 문제는 맵에 든 것이다.

`(실험, 위와 같은 환경, 2027-01-01)`

```text
== 2-마. 맵이 싣고 있는 것
sourcesContent 가 있는 맵: 1396 바이트 · 첫 원본의 첫 줄: "// 내부 규칙: 쿠폰 VIP2026 은 30% 할인이다 (밖에 알리지 않는다)"
sources-content=false 맵: 650 바이트 · sourcesContent: undefined · sources: ["app/src/price.js","app/src/cart.js","app/src/main.js"]
그 맵으로 되돌린 첫 프레임: n @ 1:32  →  app/src/price.js:3:14
번들: 337 바이트(주석 포함) · 301 바이트(주석 없음)

== 2-바. 주석을 뺀 빌드(external)를 맵째로 웹서버에 올렸다면
GET /v1-external/app.min.js.map → 200
GET /v1-external/no-such.js.map → 404
번들 안의 문자열: "VIP2026"
```

- `sourcesContent`가 있는 맵은 원본 파일을 주석까지 통째로 담는다. 번들(337바이트)보다 맵(1396바이트)이 크다.
- `sourcesContent`를 빼도 위치는 똑같이 되돌려진다. 다만 파일 경로와 원래 이름들은 남는다.
- 주석을 빼는 것만으로는 숨겨지지 않는다. 맵 파일이 웹서버에 있으면 이름을 짐작해(`.js` 뒤에 `.map`) 받을 수 있다.
- 맵을 숨겨도 **번들에 든 것은 공개다**. 쿠폰 코드 문자열은 축소한 번들에 그대로 있다. 축소와 소스맵 숨기기는 읽기 어렵게 할 뿐 비밀을 지키지 못한다. 비밀값은 브라우저로 보내는 코드에 두지 않는다.

고를 수 있는 길은 넷이다.

| 길 | 번들의 주석 | 맵 파일의 자리 | 얻는 것 | 치르는 것 |
|---|---|---|---|---|
| 공개 | 있다 | 웹서버 | 누구나 개발자 도구에서 원본으로 디버깅한다 | 원본과 주석이 공개된다 |
| 숨김(hidden) | 없다 | 에러 서비스에만 올린다. 웹서버에는 두지 않는다 | 스택은 되돌리고 원본은 안 나간다 | 운영 화면을 개발자 도구로 볼 때 원본이 안 보인다. 올리는 단계가 빠지면 조용히 안 풀린다 |
| 내용 없음(nosources) | 있다 | 웹서버 | 원본 없이 파일 · 줄만 되돌린다 | 파일 이름과 구조는 드러난다 |
| 접근 제한 | 있다 | 웹서버(사내망 · 토큰이 있을 때만 응답) | 사내에서는 공개처럼 쓴다 | 서버 설정이 맵의 유일한 방어선이 된다 |

- webpack 문서는 `hidden-source-map`을 "오류 보고의 스택을 되돌리는 데만 쓰고 브라우저 개발 도구에는 드러내지 않으려 할 때" 쓰라고 하고, 그 맵 파일을 웹서버에 배포하지 말라고 적는다. `nosources-source-map`에는 "It still exposes filenames and structure for decompiling, but it doesn't expose the original code."라는 경고를 단다.
- Vite의 `build.sourcemap`은 기본값이 `false`이고, `'hidden'`은 `true`와 같되 번들의 주석을 뺀다. esbuild는 `--sourcemap`(linked) · `--sourcemap=external`(주석 없음) · `inline` · `both`의 네 방식과 `--sources-content=false`를 둔다.
- 에러 서비스가 웹서버에서 맵을 받아 가게 하는 길(공개 · 접근 제한)에는 약점이 있다. Sentry 문서: 서비스가 서버에 닿지 못할 수 있고, 자산 주소에 판이 없으면 판이 어긋날 수 있고, 받아 오는 시간 때문에 일부 오류에 맵이 안 붙을 수 있다.

### 6. 릴리스와 묶기 — 어느 맵이 이 스택의 것인가

맵은 **그 번들 한 판**에만 맞는다. 코드가 한 줄 바뀌면 그 뒤의 열이 밀린다. 그런데 브라우저에는 여러 판이 함께 돈다. 탭을 닫지 않은 사용자는 어제의 번들로 오늘 오류를 낸다([09번](../09-js-modules-and-bundling/2-summary.md) 실험 C의 옛 탭과 같은 사정이다).

`(실험, 위와 같은 환경, 2027-01-01)` `price.js`에 함수 하나를 더한 v2를 같은 파일 이름으로 배포했다.

```text
== 3-가. 릴리스 v2 를 배포했다(같은 파일 이름). v2 에서 난 스택
TypeError: Cannot read properties of undefined (reading 'code')
    at r (http://app/v2-linked/app.min.js:1:66)
    at c (http://app/v2-linked/app.min.js:1:177)
    at HTMLButtonElement.<anonymous> (http://app/v2-linked/app.min.js:1:332)
-- 서버에 남아 있던 v1 맵으로 되돌리면
r @ 1:66  →  app/src/price.js:4:10  이름 total
c @ 1:177  →  app/src/main.js:3:25
HTMLButtonElement.<anonymous> @ 1:332  →  app/src/main.js:6:2
-- 보고의 release 로 v2 맵을 골라 되돌리면
r @ 1:66  →  app2/src/price.js:8:14
c @ 1:177  →  app2/src/cart.js:6:10  이름 applyCoupon
HTMLButtonElement.<anonymous> @ 1:332  →  app2/src/main.js:5:48  이름 checkout
```

- 틀린 맵은 **오류를 내지 않는다**. `price.js:4:10`이라는 그럴듯한 위치를 낸다. 실제로는 없는 호출 순서(`price.js` → `main.js` → `main.js`)가 보이지만, 프레임 하나만 보면 틀린 줄을 믿게 된다. 그래서 보고마다 "어느 판에서 났나"를 실어 보내고, 받은 쪽은 그것으로 맵을 고른다.

묶는 법은 셋이고 함께 쓸 수 있다.

| 묶는 열쇠 | 하는 법 | 약한 곳 |
|---|---|---|
| 릴리스 이름 + 파일 경로 | 빌드가 릴리스 이름을 번들에 심고, 수집기가 보고에 싣는다. 맵은 그 이름 아래에 올린다 | 이름이 한 글자라도 다르거나, 자산의 경로가 올린 것과 다르면 못 찾는다 |
| 내용 해시가 든 파일 이름 | 내용이 바뀌면 이름이 바뀐다([09번](../09-js-modules-and-bundling/2-summary.md)). 같은 실험에서 esbuild의 `[hash]` 이름은 v1이 `app-SCQYPJYU.js`, v2가 `app-7MWLU6MR.js`였다 | 해시가 없는 파일(진입 파일을 고정 이름으로 둔 경우)에는 못 쓴다 |
| Debug ID | 번들 끝에 `//# debugId=<UUID>`, 맵에 같은 값의 `debugId`를 넣는다. 보고는 그 ID를 싣는다 | 표준의 일부가 아니라 제안(2단계)이다. 빌드나 올리는 도구가 심어 줘야 한다 |

- Sentry 문서는 파일 이름에 기댄 옛 방식이 믿기 어려웠다고 적는다. 자산을 내주는 경로를 바꾸면 이름이 맞지 않아 맵을 찾지 못했다. 지금 권하는 방식은 Debug ID이고, 릴리스 이름으로 묶는 방식은 옛 도구를 위한 길로 남아 있다.
- Debug ID는 번들과 맵이 **스스로 누구인지 말하게** 한다. 제안의 글: "making build artifacts self-identifying". 같은 경로 · 같은 릴리스 이름을 실수로 다시 써도 섞이지 않는다.
- **순서**: 맵을 올린 **뒤에** 배포한다. Sentry 문서: 맵은 그 릴리스에서 오류가 나기 전에 올라와 있어야 하고, 나중에 올려도 이미 받은 오류에는 거슬러 붙이지 않는다.
- **보존**: 옛 탭이 옛 판의 오류를 보내므로 지난 릴리스의 맵을 지우지 않는다. Sentry는 Debug ID가 붙은 산출물을 마지막으로 쓰인 뒤 90일 동안 둔다고 적는다.
- 릴리스 이름은 맵을 고르는 데만 쓰이지 않는다. "이 오류가 어느 배포부터 났나"를 가르는 축이다. Debug ID로 맵을 묶어도 보고에 릴리스를 싣는 까닭이다.

### 7. 보내기와 줄이기 — 수집기가 스스로 장애가 되지 않게

오류는 몰려서 난다. 렌더 루프 안의 오류 하나는 한 탭에서 초당 수십 번 난다.

- **보내기**: 페이지가 닫히는 중에도 나가야 한다. `visibilitychange`(hidden)에서 `navigator.sendBeacon`으로 보낸다. 까닭과 제한은 [08번](../08-web-performance-vitals/2-summary.md) 「적용」 2와 [web-api/34](../../../languages/web-api/34-send-beacon-and-keepalive/2-summary.md)에 있다.
- **묶기**: 같은 오류를 하나로 센다. 묶는 열쇠를 지문(fingerprint)이라 부른다. Sentry 문서는 스택이 있으면 묶음이 사실상 스택으로 정해진다고 적고, 이렇게 덧붙인다: "Minimized JavaScript source code will destroy the grouping in detrimental ways." 코드가 바뀐 배포에서는 축소한 스택의 열과 이름이 달라져, 같은 오류가 다른 묶음이 되기 쉽다. 맵은 읽기뿐 아니라 묶기에도 필요하다.
- **줄이기**: 브라우저에서 먼저 줄인다. 같은 지문은 횟수만 올리고, 종류의 수에 상한을 두고, 필요하면 일부만 보낸다(Sentry의 `sampleRate`는 0과 1 사이의 고정 비율이다).
- **거르기**: 내 코드가 아닌 오류가 섞인다. 브라우저 확장, 서드파티 위젯, 2절의 `Script error.`가 그렇다. Sentry 문서는 서버에서 거르는 것보다 브라우저에서 거르기를 권한다. 보내는 비용까지 없어지기 때문이다.
- **개인정보**: 오류 메시지 · 주소 · 스택에 사용자의 값이 실린다. 무엇을 가리고 얼마나 둘지는 [security/27](../../security/27-pii-classification-masking-retention/2-summary.md)의 일이다. 아래 실험에서 그 한 가지를 본다.

### 실험: 같은 오류 300번을 보고 하나로

「적용」 2의 수집기를 실은 페이지 `/shop/cart?token=abc`에서 같은 오류를 300번, Promise 거부를 한 번 내고 없는 이미지를 하나 넣었다. 6초 뒤 서버가 받은 것을 찍었다.

`(실험, headless Chrome 159.0.8154.58, 2027-01-01)` 마흔 번(넷씩 함께) 돌려 스물여섯 번이 아래 출력이다. 나머지 열네 번은 세 줄의 차례만 달랐다(이미지의 실패가 언제 도착하느냐에 따라 `resource` 줄의 자리가 바뀐다). 요청의 수와 `count`는 마흔 번 모두 같다.

```text
서버가 받은 보고 요청: 1 번
{"count":1,"kind":"resource","message":"http://app/no-such.png","release":"web@2026.12.31-a1b2c3d","page":"/shop/cart","top":""}
{"count":1,"kind":"unhandledrejection","message":"결제 API 실패","release":"web@2026.12.31-a1b2c3d","page":"/shop/cart","top":"at http://app/shop/cart?token=abc:7:18"}
{"count":300,"kind":"error","message":"undefinedFunction is not defined","release":"web@2026.12.31-a1b2c3d","page":"/shop/cart","top":"at http://app/shop/cart?token=abc:6:77"}
```

- 요청은 한 번이고 오류 300번은 `count: 300`인 한 줄이다. 묶지 않았다면 요청이 300번이다.
- `page`에는 경로만 실었는데(`location.pathname`), **스택의 프레임에 쿼리 문자열이 그대로 있다**(`?token=abc`). 문서 안에 직접 쓴 스크립트의 프레임은 문서의 주소를 파일 이름으로 쓰기 때문이다. 주소의 값을 지우려면 스택 문자열도 함께 손봐야 한다.

## 쓰이는 자료구조·알고리즘

- **가변 길이 정수(VLQ) + 차이 부호화**: 작은 수를 적은 글자로 적고, 앞 값과의 차이만 적어 수를 작게 만든다. 바이트를 쓰는 가변 길이 정수는 [network/24-application-protocol-framing](../../network/24-application-protocol-framing/2-summary.md)에 있다. 소스맵은 글자(6비트)를 단위로 쓴다.
- **이진 탐색**: 생성 위치로 조각을 찾는다. 조각이 (줄, 열) 순으로 놓여 있어 된다 — [algorithm/06-binary-search](../../algorithm/06-binary-search/2-summary.md). "그 값보다 크지 않은 마지막 것"을 찾는 꼴이다.
- **해시맵과 내용 해시**: 수집기의 지문 → 보고, 받는 쪽의 Debug ID(또는 릴리스 + 경로) → 맵 — [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md). 파일 이름의 해시는 "이 내용의 판"을 가리킨다 — [security/04-hash-functions-and-digests](../../security/04-hash-functions-and-digests/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 순서 — 배포 파이프라인에 넣는 차례

```text
  ① 빌드     맵을 만든다(주석 없이) · 릴리스 이름을 번들에 심는다
  ② 올리기   맵을 에러 서비스에 올린다(릴리스 이름 · Debug ID 로 묶어서)
  ③ 빼기     웹서버로 가는 산출물에서 .map 을 뺀다
  ④ 배포     여기서 처음 사용자가 새 번들을 받는다
  ⑤ 확인     일부러 낸 오류 하나가 원본 줄로 보이는가 · 맵의 주소가 404 인가
```

- ②가 ④보다 앞선다(6절). ②가 실패하면 배포를 멈춘다. 멈추지 않으면 "맵이 안 붙는 릴리스"가 조용히 나간다.
- ③을 ②와 같은 단계에 두면 순서가 뒤집혀도 맵이 새지 않는다(올린 뒤 지운다). 파이프라인 자체는 [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md)의 일이다.

### 2. 코드 — 수집기 뼈대

실무에서는 에러 서비스의 SDK가 이 일을 한다. 무엇을 하는지 보려고 뼈대만 짠 것이다(위 「실험: 같은 오류 300번을 보고 하나로」에서 돌린 코드다).

```js
const RELEASE = document.querySelector('meta[name="release"]').content;
const MAX_KINDS = 20;                 // 한 번에 보낼 서로 다른 오류의 상한
const queue = new Map();              // 지문 → 보고 하나(count 로 횟수를 센다)
function capture(kind, error, extra) {
  const stack = error && error.stack ? String(error.stack) : '';
  const message = error && error.message ? error.message : String(error);
  const fingerprint = kind + '|' + message + '|' + (stack.split('\n')[1] || '').trim();
  const held = queue.get(fingerprint);
  if (held) { held.count += 1; return; }            // 같은 오류는 횟수만 올린다
  if (queue.size >= MAX_KINDS) return;              // 종류가 넘치면 버린다
  queue.set(fingerprint, { count: 1, kind, message, stack, release: RELEASE, page: location.pathname, ...extra });
}
addEventListener('error', (event) => {
  if (event.target === window) {                    // 스크립트 오류
    capture('error', event.error || event.message, { filename: event.filename, lineno: event.lineno, colno: event.colno });
  } else {                                          // 자원 실패(캡처 단계에서만 온다)
    capture('resource', event.target.src || event.target.href || event.target.tagName, {});
  }
}, true);
addEventListener('unhandledrejection', (event) => capture('unhandledrejection', event.reason, {}));
function flush() {
  if (queue.size === 0) return;
  navigator.sendBeacon('/collect', JSON.stringify([...queue.values()]));
  queue.clear();
}
addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') flush(); });
setInterval(flush, 5000);
```

- 리스너 하나를 캡처 단계에 달면 스크립트 오류와 자원 실패가 다 온다. `event.target`이 `window`인지로 가른다. `event.error`가 `null`이면(2절의 가려진 오류) `event.message`를 쓴다.
- 이 스크립트는 다른 스크립트보다 **먼저** 실려야 한다. 뒤에 실리면 그 앞에서 난 오류를 놓친다.
- 프레임워크가 잡은 오류는 프레임워크가 주는 자리(React의 `onCaughtError` 등)에서 `capture`를 직접 부른다(React로는 돌려 보지 않았다).
- 단순화: 지문은 메시지와 맨 위 프레임만 본다. 메시지에 사용자마다 다른 값이 들면 묶이지 않는다. 종류가 20을 넘으면 넘는 것은 세지 않고 버린다.
- 단순화: 맨 위 프레임을 `stack`의 둘째 줄로 잡는 것은 V8의 꼴에만 맞는다. SpiderMonkey · JavaScriptCore의 스택은 첫 줄부터 프레임이라(3절) 둘째 프레임을 보게 된다.
- 단순화: `sendBeacon`의 반환값을 보지 않는다. 본문이 한도(64KiB)를 넘어 `false`가 와도 `queue`를 비우므로 그 보고는 사라진다([web-api/34](../../../languages/web-api/34-send-beacon-and-keepalive/2-summary.md)).

### 3. 진단

```sh
# 번들이 맵을 가리키는가 — 파일 끝의 주석과 응답 헤더
curl -s https://app.example/assets/app.min.js | tail -c 120
curl -sI https://app.example/assets/app.min.js | grep -i '^sourcemap'
# 맵이 밖에서 받아지는가 — 200 이고 application/json 같은 맵의 응답이면 공개돼 있다
# (SPA 폴백이 있는 서버는 없는 주소에도 200 과 text/html 을 줄 수 있다)
curl -s -o /dev/null -w '%{http_code} %{content_type}\n' https://app.example/assets/app.min.js.map
# 다른 출처의 스크립트가 CORS 헤더를 주는가 — 요청에 Origin 이 있을 때만 붙이는 서버가 있어 함께 보낸다
curl -sI -H 'Origin: https://app.example' https://cdn.example/widget.js | grep -i '^access-control-allow-origin'
```

맵이 맞는지는 프레임 하나를 손으로 되돌려 본다. Node라면 `node:module`의 `new SourceMap(맵 JSON).findEntry(줄 - 1, 열 - 1)`이 원본의 파일 · 줄 · 열을 준다(실험에서 쓴 것. 넣는 값도 돌려주는 `originalLine` · `originalColumn`도 0부터 센다).

- 나온 줄의 코드가 오류 메시지와 맞는지 본다. 메시지는 `reading 'code'`인데 되돌린 줄에 `.code`가 없으면 다른 판의 맵이다(6절).

## 장애 시나리오와 대처

### 1. 대시보드가 "Script error."로 가득하다

- **현상**: 오류 수는 많은데 무슨 오류인지 알 수 없다.
- **보이는 형태**: 메시지 `Script error.`, 파일 이름 빈 문자열, 줄 0, 스택 없음.
- **원인**: 다른 출처(CDN · 서드파티)의 클래식 스크립트에서 난 오류다. 브라우저가 내용을 가린다(2절).
- **대처**: 내 CDN이면 `<script crossorigin="anonymous">`와 서버의 `Access-Control-Allow-Origin`을 **함께** 넣는다. 속성만 넣으면 스크립트가 실리지 않는다. 손댈 수 없는 서드파티의 것이면 수집기에서 거르고 수만 센다.

### 2. 스택이 축소한 파일의 줄 1뿐이다 — 맵이 붙지 않는다

- **현상**: 오류는 오는데 원본의 파일과 줄로 바뀌지 않는다.
- **보이는 형태**: 프레임이 모두 줄 1에 큰 열 번호, 함수 이름이 한 글자.
- **원인**: 맵을 올리지 않았다. 또는 배포한 뒤에 올렸다(그 사이에 받은 오류에는 거슬러 붙지 않는다). 또는 보고의 릴리스 이름 · 파일 경로가 올린 것과 다르다.
- **대처**: 올리기를 배포보다 앞에 두고 실패하면 배포를 멈춘다. 릴리스 이름은 한 곳에서 만들어 빌드와 올리기가 같이 쓴다. Debug ID를 쓰면 경로와 이름이 달라도 묶인다.

### 3. 되돌린 줄이 엉뚱하다 — 다른 릴리스의 맵

- **현상**: 원본 위치가 나오는데 그 줄에는 그런 오류가 날 코드가 없다.
- **보이는 형태**: 메시지와 줄이 맞지 않는다. 있을 수 없는 호출 순서가 보인다(6절 실험의 `price.js` → `main.js` → `main.js`).
- **원인**: 같은 파일 이름으로 여러 판을 배포했고 받은 쪽이 판을 가리지 않았다. 옛 탭의 오류에 새 맵이 붙거나 그 반대다. 틀린 맵은 오류를 내지 않는다.
- **대처**: 보고에 릴리스를 싣고 그것으로 맵을 고른다. 파일 이름에 내용 해시를 넣거나 Debug ID를 쓴다. 지난 릴리스의 맵을 남겨 둔다.

### 4. 소스맵이 공개돼 원본과 주석이 내려받아진다

- **현상**: 누구나 개발자 도구에서 원본 소스 트리와 주석을 본다.
- **보이는 형태**: 번들 끝에 `//# sourceMappingURL=…`. `GET /assets/app.min.js.map`이 200. 맵 안에 `sourcesContent`.
- **원인**: 빌드가 맵을 번들 옆에 만들었고 배포가 폴더를 통째로 올렸다. 주석만 뺀 경우에도 파일은 받아진다(5절 실험 2-바).
- **대처**: 숨김 방식으로 만들고 맵을 웹서버로 가는 산출물에서 뺀다. 배포 뒤 맵의 주소가 404인지 확인한다. 이미 공개됐다면 맵에 있던 것이 알려졌다고 보고 다룬다. 번들에 든 문자열은 맵과 상관없이 공개다.

### 5. 오류 하나가 수집 서버를 덮는다

- **현상**: 배포 직후 수집 엔드포인트의 요청이 치솟고, 에러 서비스의 할당량이 바닥난다. 다른 오류의 보고가 버려진다.
- **보이는 형태**: 같은 메시지의 보고가 한 탭에서 초당 수십 번. 사용자의 망 사용량도 는다.
- **원인**: 타이머 · 렌더 루프 · 스크롤 핸들러 안의 오류가 되풀이된다. 수집기가 난 대로 다 보낸다.
- **대처**: 브라우저에서 지문으로 묶어 횟수만 올리고 모아서 보낸다(7절 실험). 종류의 상한과 샘플링을 둔다. 서버 쪽에도 유입 제한을 둔다.

### 6. 사용자는 오류를 봤는데 대시보드는 조용하다

- **현상**: "버튼이 안 눌린다"는 문의가 오는데 수집된 오류가 없다.
- **보이는 형태**: 사용자의 콘솔에는 `Uncaught (in promise)`가 있다. 또는 이미지 · 스크립트 요청이 실패했다.
- **원인**: 수집기가 `error`만 듣는다. Promise 거부는 `unhandledrejection`으로, 자원 실패는 버블하지 않는 `error`로 온다(1절 실험). `catch`가 삼켰거나 프레임워크가 잡았을 수도 있다. 수집기가 늦게 실렸을 수도 있다.
- **대처**: 세 길을 다 듣는다. 수집기를 첫 스크립트로 둔다. `catch`에서 버리지 않고 `capture`로 넘긴다. 예외 없이 진행되는 장애는 오류 수집으로 잡히지 않으니 [23번](../23-web-symptom-index/2-summary.md)의 지표 쪽에서 찾는다.

## 핵심 문장

- 브라우저의 오류는 세 길로 온다. 동기 예외는 `error`, Promise 거부는 `unhandledrejection`, 자원 실패는 캡처 단계에서만 받는 `error`다. 삼킨 오류는 어디로도 오지 않는다.
- 다른 출처의 스크립트에서 난 오류는 `Script error.`로 가려진다. `crossorigin` 속성과 서버의 CORS 헤더를 함께 넣어야 풀리고, 속성만 넣으면 스크립트가 실리지 않는다.
- 브라우저는 `error.stack`을 소스맵으로 바꿔 주지 않는다. 축소한 위치를 받은 쪽이 맵으로 되돌린다.
- 소스맵은 생성 위치를 원본 위치로 잇는 표이고, `sourcesContent`가 있으면 원본 전체를 담는다. 되돌리는 쪽에만 주고 웹서버에는 두지 않는 것이 숨김 방식이다.
- 맵은 번들 한 판에만 맞고, 틀린 맵은 오류 없이 그럴듯한 틀린 줄을 낸다. 보고에 릴리스를 싣고, 맵은 배포보다 먼저 올리고, 지난 판의 맵을 남긴다.
- 수집기는 같은 오류를 묶고 상한을 둔다. 축소한 스택은 코드가 바뀐 배포마다 달라지기 쉬우므로 맵은 읽기뿐 아니라 묶기에도 필요하다.

## 관련 주제·근거

- 선행
  - [08-web-performance-vitals](../08-web-performance-vitals/2-summary.md) — RUM, `visibilitychange`와 `sendBeacon`으로 보내기
  - [09-js-modules-and-bundling](../09-js-modules-and-bundling/2-summary.md) — 번들 · 축소 · 내용 해시 파일 이름 · 배포 뒤의 옛 탭
  - [04-dom-and-event-model](../04-dom-and-event-model/2-summary.md) — 캡처와 버블(읽는 자리: 20번 뒤)
- 후속·연결
  - [20-performance-budgets-and-regression-gates](../20-performance-budgets-and-regression-gates/2-summary.md) — 배포 전의 게이트. 이 글은 배포 뒤의 관측이다
  - [23-web-symptom-index](../23-web-symptom-index/2-summary.md) — 모은 오류의 원문에서 원인 찾기. 예외 없이 진행되는 장애
  - [security/21-same-origin-and-cors](../../security/21-same-origin-and-cors/2-summary.md) — `crossorigin`과 CORS 헤더
  - [security/27-pii-classification-masking-retention](../../security/27-pii-classification-masking-retention/2-summary.md) — 오류 보고에 실리는 개인정보
  - [reliability/15-logging](../../reliability/15-logging/2-summary.md) · [reliability/43-alerting-and-on-call](../../reliability/43-alerting-and-on-call/2-summary.md) · [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) — 서버 쪽 로그와 알림, 올리기를 배포 앞에 두는 파이프라인
  - [languages/js/syntax/32-error-handling-and-error](../../../languages/js/syntax/32-error-handling-and-error/2-summary.md) · [37-promise-state-model](../../../languages/js/syntax/37-promise-state-model/2-summary.md) · [languages/web-api/34-send-beacon-and-keepalive](../../../languages/web-api/34-send-beacon-and-keepalive/2-summary.md) · [16-event-propagation-phases](../../../languages/web-api/16-event-propagation-phases/2-summary.md) — `Error` 객체, 거부가 잡히지 않았다고 판정되는 때, 떠나는 페이지에서 보내기, 이벤트의 단계
- 문서(2027-01-01에 원문을 받아 대조)
  - WHATWG HTML 표준 §8.1.4.6 "Runtime script errors" · §8.1.4.7 "Unhandled promise rejections" — report an exception, `ErrorEvent`, muted errors와 `"Script error."` <https://html.spec.whatwg.org/multipage/webappapis.html>
  - MDN `Window: error event`(동기 오류에만) · `Window: unhandledrejection event`(다른 출처 스크립트의 거부는 내지 않는다) · `HTMLElement: error event`(버블하지 않는다) <https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event> · <https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event> · <https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event>
  - MDN `Error.prototype.stack`(비표준, 엔진마다의 형식) · `SourceMap` 헤더(주석보다 헤더가 우선) <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/stack> · <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/SourceMap>
  - ECMA-426 "Source map format specification"(2026-12-14 초안) — 들머리의 목표, 6절 base64 VLQ, 9절 필드, 9.2절 mappings, 11.1절 연결하는 법, 12.1절 위치 찾기 <https://tc39.es/ecma426/>. 같은 저장소의 제안 "Debug ID"(2단계) · "Scopes"(3단계) <https://github.com/tc39/ecma426/blob/main/proposals/debug-id.md> · <https://github.com/tc39/ecma426/blob/main/proposals/scopes.md>
  - esbuild API "Sourcemap" · "Sources content" — 네 방식, 브라우저는 `error.stack`을 바꾸지 않는다 <https://esbuild.github.io/api/#sourcemap>
  - webpack "Devtool" — `hidden-source-map` · `nosources-source-map`의 설명과 경고 <https://webpack.js.org/configuration/devtool/> · Vite "Build Options — build.sourcemap" <https://vite.dev/config/build-options#build-sourcemap> · Node.js v18 `node:module`의 `SourceMap` <https://nodejs.org/docs/latest-v18.x/api/module.html> · react.dev `createRoot` — `onCaughtError` · `onUncaughtError` <https://react.dev/reference/react-dom/client/createRoot>
  - Sentry 문서(에러 서비스 하나의 예로 봤다. 문서의 SDK 판 표시 11.30.0) — "Source Maps" · "Troubleshooting Source Maps"(올리는 때) · "What are Debug IDs"(파일 이름 방식의 약점 · 90일) · "Legacy Uploading Methods"(릴리스로 묶기) · "Hosting Publicly" · "Releases & Health" · "Filtering" · "Sampling" · "Issue Grouping" <https://docs.sentry.io/platforms/javascript/sourcemaps/> · <https://docs.sentry.io/platforms/javascript/sourcemaps/troubleshooting_js/debug-ids/> · <https://docs.sentry.io/concepts/data-management/event-grouping/>
- 실험 목록(Google Chrome 159.0.8154.58 headless · playwright-core 1.60.0 · esbuild 0.28.2 · Node v18.19.1 · 루프백의 정적 서버 둘 · 2027-01-01 · 수집기 말고는 각각 세 번 돌려 포트 번호 말고는 같은 출력)
  - 오류 열한 가지: 동기 throw · Promise 거부 · `async`의 throw · 삼킨 오류 · 없는 이미지 · 없는 스크립트 · 다른 출처 스크립트(`crossorigin`과 CORS 헤더의 세 조합. 헤더만 있는 넷째 조합은 따로 돌렸다) · 다른 출처 스크립트의 Promise 거부(두 조합).
  - 소스맵: 축소 전후의 스택, 맵을 공개했을 때의 `error.stack`과 서버 요청, `mappings`의 손풀이와 Node `SourceMap`의 대조, `sourcesContent` 유무의 크기와 내용, 주석 없는 빌드의 맵 요청.
  - 릴리스: v2의 스택을 v1 맵 · v2 맵으로 되돌리기, 내용 해시가 든 파일 이름(v1 · v2).
  - 수집기: 같은 오류 300번 · 거부 1번 · 없는 이미지 1개를 요청 하나로(마흔 번 · 줄의 차례만 세 가지).
  - 돌리지 않은 것: Firefox · Safari, 개발자 도구를 연 상태의 맵 요청, 에러 서비스(Sentry 등)에 맵 올리기와 Debug ID 심기, React의 오류 옵션.
