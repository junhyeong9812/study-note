# web-platform/28-client-side-routing-and-navigation — 클라이언트 쪽 라우팅과 내비게이션: 문서는 그대로 두고 주소만 바꾼다 — 정리 (힌트)

## 해결하는 문제

이 글이 메우는 자리부터 적는다. [10번](../10-rendering-strategies/2-summary.md)은 HTML을 누가 언제 만드는지를 다뤘고, [09번](../09-js-modules-and-bundling/2-summary.md)은 코드를 조각(chunk)으로 나눠 필요할 때 받는 법을 다뤘다. 그런데 "화면을 바꿀 때 문서를 새로 받지 않는 앱"이 주소 · 뒤로 가기 · 스크롤 · 포커스를 어떻게 다루는지를 한자리에서 설명한 글은 이 영역에 없었다(포커스만 [11번](../11-accessibility-basics/2-summary.md) 장애 4에 요지가 있다). [23번](../23-web-symptom-index/2-summary.md)의 증상(`ChunkLoadError` · "SPA 화면 전환 뒤 스크린리더 침묵")은 이 내용을 안다고 놓고 쓴다. 이 글은 그 사이를 잇는다.

링크를 누르면 브라우저는 새 문서를 받아 온다. 이때 브라우저가 말없이 해 주는 일이 여럿 있다.

```text
  문서를 바꾸는 이동에서 브라우저가 해 주는 일        문서를 안 바꾸면
  ① 주소창의 주소를 바꾼다                          → 누가 바꾸나?
  ② 방문 기록에 한 칸을 더한다(뒤로 가기가 된다)     → 누가 더하나?
  ③ 그 주소로 서버에 물으면 그 화면이 온다           → 서버는 그 주소를 아나?
  ④ 새 화면은 맨 위에서, 돌아온 화면은 보던 자리에서  → 누가 기억하나?
  ⑤ 포커스를 문서 처음으로 돌리고 새 제목을 알린다    → 누가 알리나?
  ⑥ 그 화면의 코드와 데이터를 받는다                 → 언제 받나?
```

쉬운 예: 식당에서 자리를 옮기는 일이다. 다른 식당으로 가면(문서를 바꾸는 이동) 주소도 영수증도 자리도 새로 생긴다. 같은 식당 안에서 테이블만 옮기면(문서 안의 이동) 빠르지만, "지금 몇 번 테이블인지"를 적어 두는 일은 손님과 직원이 직접 해야 한다. 적어 두지 않으면 나갔다 돌아왔을 때 처음 자리로 안내받는다.

똑같은 구조다. 문서 하나로 여러 화면을 보여 주는 앱은 위의 여섯 가지를 브라우저 대신 맡는다.

  - *SPA(Single-Page Application, 단일 페이지 앱)*: 문서 하나를 받은 뒤 화면을 JS로 바꿔 그리는 앱. 화면을 바꿀 때 새 문서를 받지 않는다.
  - *클라이언트 쪽 라우팅(client-side routing)*: 주소를 화면에 짝짓는 일을 서버가 아니라 브라우저의 JS가 하는 것. 그 일을 하는 코드를 라우터(router)라 부른다.

실무 예:
- 목록에서 상세로 갔다가 뒤로 왔더니 목록이 맨 위다(장애 2).
- 주소를 복사해 동료에게 보냈더니 404가 뜬다(장애 1).
- 배포한 뒤 메뉴를 눌러도 화면이 안 바뀐다. 주소만 바뀌어 있다(장애 4).

## 동작·원리

### 1. 문서를 바꾸는 이동과 문서 안의 이동

브라우저는 탭마다 방문 기록을 줄로 가진다. HTML 표준은 이것을 세션 히스토리라 부른다.

  - *세션 히스토리(session history)*: 한 탭이 거쳐 온 항목의 줄. 뒤로 · 앞으로 가기는 이 줄 위에서 현재 위치를 옮기는 일이다.
  - *항목(session history entry)*: 줄의 한 칸. HTML 표준 §7.4.1.1에 따르면 주소(URL) · 문서의 상태 · History API가 붙인 상태 값 · 스크롤 복원 방식 · 스크롤 위치 · 폼 값 같은 사용자 상태를 가진다.

```text
  문서를 바꾸는 이동                     문서 안의 이동(SPA)
  [ /  ]──▶[ /list ]──▶[ /detail ]      [ /  ][ /list ][ /detail ]
   문서A      문서B        문서C           └────── 문서 A 하나 ──────┘
   항목마다 문서가 다르다                  여러 항목이 문서 하나를 함께 쓴다
```

- HTML 표준은 "A single Document can represent many session history entries over time"이라고 적는다. 여러 항목이 문서 하나를 가리킬 수 있다.
- `pushState`로 하는 문서 안의 이동은 표준의 말로 내비게이션(navigate 알고리즘)이 아니다. 문서 안의 이동 가운데 `#…`만 바꾸는 fragment 이동은 예외로, navigate 알고리즘을 거친다. 표준 §7.4.2: "The URL and history update steps are often used during so-called 'single-page app navigations' … but they do not trigger the navigate algorithm."
- 그래서 브라우저가 내비게이션에 묶어 둔 일들(요청 · `load` · 포커스 초기화 · bfcache)이 일어나지 않는다. 이 글의 나머지는 그 빈자리를 하나씩 본다.

### 2. History API — 항목을 더하고 고치고 옮겨 다닌다

```js
history.pushState(state, '', '/list');     // 새 항목을 더하고 주소를 바꾼다
history.replaceState(state, '', '/list');  // 지금 항목을 고친다(칸 수는 그대로)
history.back();  history.forward();  history.go(-2);   // 줄 위에서 옮겨 간다
window.addEventListener('popstate', (e) => { /* e.state · location 을 보고 다시 그린다 */ });
```

- **요청하지 않는다.** MDN `pushState()`: 브라우저는 호출 뒤 그 URL을 불러오려 하지 않는다. 다만 나중에(예: 브라우저를 다시 켠 뒤) 불러올 수 있다. 서버가 그 주소를 알아야 하는 까닭이 여기 있다(4절).
- **같은 출처만.** HTML 표준 "can have its URL rewritten": scheme · username · password · host · port가 다르면 `SecurityError`다. `http(s)`에서는 path · query · fragment를 바꿀 수 있다. 주소창을 남의 사이트 주소로 꾸미는 것을 막는 규칙이다.
- **상태 값은 직렬화된다.** 표준은 `StructuredSerializeForStorage(data)`로 저장한다. 함수나 DOM 노드는 넣을 수 없다. MDN: 일부 브라우저는 상태를 디스크에 저장하고 크기 상한을 두므로, 큰 값은 `sessionStorage` 등에 두라고 권한다.
- **둘째 인자는 쓰이지 않는다.** MDN: 역사적인 이유로 남아 있고 생략할 수 없다. 빈 문자열을 넘긴다.
- **`pushState`는 `popstate`를 내지 않는다.** `popstate`는 줄 위에서 옮겨 갈 때(뒤로 · 앞으로 · `history.back()`) 난다. 표준 §7.4.4는 이 차이를 "somewhat of an unfortunate historical accident"라 부르고, fragment(`#…`) 이동은 `popstate`를 내는데 `pushState()`는 내지 않는다고 적는다.
  - 그래서 라우터는 **두 길**을 따로 듣는다. 앱이 스스로 옮길 때는 `pushState` 뒤에 직접 그리고, 사용자가 뒤로 · 앞으로 갈 때는 `popstate`에서 그린다.
- MDN `popstate`: 원치 않는 팝업을 막으려고, 사용자가 페이지와 상호작용한 적이 없으면 브라우저가 `popstate`를 내지 않을 수 있다.
- 앞으로 갈 칸이 남아 있을 때 `pushState`를 하면 그 칸들은 사라진다. 표준의 갱신 단계가 `history.length`를 "index + 1"로 맞춘다.

### 실험: pushState는 요청도 popstate도 만들지 않는다

환경: Google Chrome 159.0.8154.58(headless) · playwright-core 1.60.0 · Node v18.19.1의 정적 서버(루프백). 첫 줄의 `length=2`는 빈 탭에서 실험 주소로 온 칸이 하나 더 있어서다.

`(실험, headless Chrome 159, 2026-12-31)`

```text
처음 length=2 path=/
pushState 두 번 뒤 length=4 path=/detail?tab=2 popstate=0 state={"n":2}
replaceState 뒤 length=4 search=?tab=3 popstate=0
다른 출처: SecurityError
서버가 받은 요청: []
history.back() → ["popstate state={\"n\":1} path=/list"]
location.hash 바꿈 → ["popstate state=null path=/list#sec"]
```

- 주소는 두 번 바뀌었지만 서버가 받은 요청은 없다. `popstate`도 0번이다.
- `history.back()`에서 처음으로 `popstate`가 났고, 그 항목에 넣어 둔 `{"n":1}`이 돌아왔다.
- `location.hash`를 바꾸자 `popstate`가 났다. 표준이 적은 그 비대칭이다. 이 실험에서는 스크립트가 부른 `history.back()`에도 `popstate`가 났다(사용자 입력 없이).

### 3. 라우터가 하는 일

```text
  앱이 옮길 때                                  사용자가 뒤로 · 앞으로 갈 때
  click ─▶ 가로챌 링크인가? ─아니오─▶ 브라우저에 맡김     popstate
             │예  preventDefault()                        │
             ▼                                            ▼
        주소 → 라우트 찾기 ◀──────────────────────── location 을 읽는다
             ▼
        그 화면의 코드 · 데이터를 받는다(7절)
             ▼
        pushState(항목 더하기) ··· 뒤로 · 앞으로일 때는 건너뛴다(이미 옮겨졌다)
             ▼
        화면을 바꿔 그린다 → 스크롤(5절) → 포커스 · 제목(6절)
```

- **가로채기**: 문서 하나에 `click` 리스너를 하나 두고 링크에서 올라온 이벤트를 받는다([04번](../04-dom-and-event-model/2-summary.md)의 위임). `preventDefault()`로 브라우저의 이동을 막는다.
  - 가로채면 안 되는 클릭이 있다. 새 탭 · 새 창으로 여는 클릭(Ctrl · Meta · Shift), `target="_blank"`, `download`, 다른 출처의 주소는 브라우저에 맡긴다. 이것을 빠뜨리면 Ctrl을 누른 클릭이 새 탭이 아니라 같은 탭에서 열린다. 가운데 버튼은 `click`이 아니라 `auxclick`을 내므로(MDN) `click` 리스너에는 오지 않는다.
  - MDN Navigation API: 이 방식은 모든 이동을 다루지 못하고 사용자가 누른 링크만 잡는다(9절).
- **주소를 적는 세 방식**(Vue Router 문서 "Different History modes"):

| 방식 | 주소의 꼴 | 서버 설정 | 쓰는 곳 |
|---|---|---|---|
| HTML5(History API) | `/user/42` | 필요하다(4절) | 기본. 문서가 권하는 방식 |
| 해시 | `/#/user/42` | 필요 없다 — `#` 뒤는 서버로 가지 않는다 | `file://`로 여는 앱 등. SEO에 나쁘다고 문서가 적는다 |
| 메모리 | 주소를 바꾸지 않는다 | — | Node · SSR, 주소가 `about:`인 문서(`srcdoc` iframe 등) |

### 4. 서버의 몫 — 깊은 주소로 들어오는 첫 요청

`pushState`로 만든 주소는 브라우저 안에서만 뜻이 있다. 새로 고침 · 공유한 링크 · 북마크는 그 주소를 **서버에** 묻는다.

- Vue Router 문서: 서버 설정이 없으면 사용자가 그 주소로 바로 들어올 때 404를 받는다. 고치는 법은 "정적 자원과 맞지 않는 주소에는 앱이 사는 `index.html`을 주는" 폴백 한 줄이다.
- nginx라면 `try_files $uri $uri/ /index.html;`이다. nginx 문서: 적힌 차례로 파일이 있는지 보고, 하나도 없으면 마지막 인자로 내부 리다이렉트한다.
- 폴백에는 대가가 있다. 서버는 어떤 주소가 앱에 있는 화면인지 모르므로, 없는 화면에도 200과 같은 HTML을 준다(아래 실험).

### 실험: 깊은 주소에서 새로 고침, 그리고 폴백의 대가

`(실험, headless Chrome 159 · Node v18 정적 서버, 2026-12-31)`

```text
fallback=0: pushState 뒤 요청 [] · 새로 고침 ["GET /detail → 404"] · 상태 404 · 화면 "Not Found"
fallback=1: pushState 뒤 요청 [] · 새로 고침 ["GET /detail → 200 (index.html)","GET /app.js → 200"] · 상태 200 · 화면 "상세"
```

폴백을 켠 서버에 없는 주소를 직접 물었다(Node의 `fetch`).

`(실험, Node v18 정적 서버, 2026-12-31)`

```text
GET /detail → 200 text/html; charset=utf-8 · 본문 277B
GET /no-such-screen → 200 text/html; charset=utf-8 · 본문 277B
GET /routes/no-such.js → 404 text/plain; charset=utf-8 · 본문 9B
```

- 폴백이 없으면 앱 안에서는 잘 가던 `/detail`이 새로 고침에서 404다.
- 폴백의 대가: 없는 화면(`/no-such-screen`)에도 서버는 200과 같은 HTML을 준다. "없는 화면"인지는 라우터만 안다. 그래서 라우터에 "맞는 라우트 없음" 화면이 있어야 한다.
- 이 서버는 확장자가 있는 경로에는 폴백하지 않게 했다. 지워진 JS 파일에 HTML을 200으로 주면 404가 아니라 엉뚱한 파싱 오류로 보이기 때문이다.

### 5. 스크롤 — 새 화면은 위에서, 돌아온 화면은 보던 자리에서

- 항목은 스크롤 위치를 가진다. 뒤로 · 앞으로 갈 때 브라우저는 `popstate`를 낸 **뒤에** 그 위치로 되돌리려 한다(표준 "update document for history step application": `popstate` → "Restore persisted state").
- `history.scrollRestoration`(표준의 scroll restoration mode)으로 방식을 고른다.
  - `"auto"`(처음 값): 브라우저가 되돌린다.
  - `"manual"`: 페이지가 맡는다. 브라우저는 되돌리려 하지 않는다.
- 표준의 주의: 브라우저가 되돌리지 않는다고 위치가 (0,0)이 되는 것은 아니다. 앱은 어떤 위치도 가정하지 말고 원하는 값으로 **스스로 맞추라**고 적는다.
- SPA에서 두 군데가 어긋난다.
  - 새 화면으로 갈 때: 문서가 그대로라 스크롤도 그대로다. 아무도 맨 위로 올리지 않는다.
  - 돌아올 때: 브라우저가 되돌리려는 순간에 화면의 내용이 아직 없으면(데이터를 기다리는 중) 문서가 짧아 그 자리로 갈 수 없다.

### 실험: 스크롤 네 가지

목록(200줄)을 1500까지 내린 뒤 상세로 가고, 상세를 300까지 내린 뒤 뒤로 · 앞으로 갔다. `scrollY`를 읽었다.

`(실험, headless Chrome 159 · 뷰포트 800×600, 2026-12-31)` 세 번 돌려 같은 값이었다.

```text
(가) 아무것도 안 함 · 바로 그림      : 목록 1500 → 상세로 간 직후 1500 · 상세 300 에서 뒤로 → 1500 · 다시 앞으로 → 300
(나) 새 화면은 맨 위로 · 바로 그림    : 목록 1500 → 상세로 간 직후 0 · 상세 300 에서 뒤로 → 1500 · 다시 앞으로 → 300
(다) 맨 위로 · 300ms 뒤에 그림(auto) : 목록 1500 → 상세로 간 직후 0 · 상세 300 에서 뒤로 → 0 · 다시 앞으로 → 0
(라) 맨 위로 · 300ms · manual + 직접 : 목록 1500 → 상세로 간 직후 0 · 상세 300 에서 뒤로 → 1500 · 다시 앞으로 → 300
```

- (가) 새 화면이 1500에서 시작했다. 사용자는 상세의 중간부터 본다.
- (나) `pushState` 뒤 `scrollTo(0, 0)` 한 줄로 고쳐진다. 내용을 `popstate` 핸들러 안에서 곧바로 그리면 브라우저의 복원(`auto`)이 맞는 자리를 찾았다.
- (다) 핸들러가 "불러오는 중…"을 먼저 그리고 300ms 뒤에 내용을 채우자 복원이 0에 머물렀다. 표준은 브라우저가 복원을 여러 번 시도할 수 있다고 적지만, 이 실험의 Chrome은 내용이 온 뒤 다시 맞추지 않았다.
- (라) `manual`로 바꾸고, 떠날 때 항목의 키로 `scrollY`를 적어 두었다가 내용을 그린 뒤 `scrollTo`로 되돌렸다. React Router의 `<ScrollRestoration>`도 같은 뼈대다(문서: 브라우저의 스크롤 복원을 흉내 내고, 위치를 `sessionStorage`에 두며, 키의 기본은 `location.key`).

### 6. 포커스와 알림 — 문서가 안 바뀌면 아무도 알려 주지 않는다

- 문서를 바꾸는 이동에서는 포커스가 새 문서의 처음으로 돌아가고 스크린리더가 새 제목을 읽는다. 문서 안의 이동에는 둘 다 없다.
- 눌린 링크가 새 화면에서 사라지면 포커스는 `body`로 떨어진다. 키보드 사용자는 지금 어디에 있는지를 잃는다.

`(실험, headless Chrome 159, 2026-12-31)` 링크에 포커스를 두고 Enter를 눌렀다.

```text
focus=none: 누르기 전 A 상세 → 전환 뒤 BODY
focus=h1: 누르기 전 A 상세 → 전환 뒤 H1 상세
```

- `body`로 떨어졌다고 다음 Tab이 꼭 문서의 처음에서 시작하지는 않는다. 바뀌는 영역 앞에 머리말 링크를 하나 두고 같은 전환 뒤 Tab을 한 번 누르자, 머리말이 아니라 새 화면의 첫 링크로 갔다(같은 환경, 세 번 같은 결과). HTML 표준은 포커스와 따로 "sequential focus navigation starting point"를 두고, 그것을 옮길지를 브라우저에 맡긴다. 그래서 다른 브라우저에서는 다를 수 있다.

- Marcy Sutton의 사용자 조사(Gatsby 블로그, 2019-07-11 — 보조 기술 사용자 5명): 포커스를 **제목(heading)** 으로 옮긴 것이 스크린리더 사용자에게 가장 좋았다. 앱의 맨 위로 되돌리는 것은 큰 앱에서 부담이 컸다. 화면을 크게 확대해 쓰는 사용자에게는 넓은 요소에 생긴 포커스 테두리가 화면을 가려, 작은 크기의 건너뛰기 링크를 포커스 대상으로 두는 안이 권고로 나왔다.
- 최소한의 처리: 새 화면의 `<h1 tabindex="-1">`에 `focus()`, `document.title` 갱신. `focus()`는 그 요소가 보이게 스크롤하므로, 자리를 되돌린 화면에서는 `focus({ preventScroll: true })`로 부른다(「적용」 2). 역할 · 이름 · `aria-live`의 설명은 [11번](../11-accessibility-basics/2-summary.md) 장애 4에 있다.

### 7. 라우트마다 나눈 코드 — 화면 전환이 곧 내려받기다

코드 분할의 방법과 해시 파일명은 [09번](../09-js-modules-and-bundling/2-summary.md)이 다룬다. 여기서는 라우팅과 만나는 자리만 본다.

- 라우트는 코드를 나누기 좋은 경계다. 화면 하나의 코드는 그 화면에 갈 때만 필요하다. 라우트의 화면을 동적 `import()`로 부르면 번들러가 그 화면을 따로 된 chunk로 만든다.
- React의 `lazy`: 문서에 따르면 컴포넌트를 처음 그리려 할 때까지 `load`를 부르지 않는다. 받는 동안은 `<Suspense>`의 대체 화면이 보인다.
- 그래서 **화면 전환이 네트워크 요청을 품는다.** 느릴 수도, 실패할 수도 있다.

`(실험, headless Chrome 159, 2026-12-31)`

```text
첫 화면 뒤 받은 것: ["/app.js"]
보고서로 감: ["GET /routes/reports.js → 200"] · 화면 "보고서"
목록 갔다가 다시 보고서: []
chunk 지운 뒤 push-first: 요청 ["GET /routes/reports.js → 404"] · 주소 /reports · 화면 "홈" · ["navigate 실패: TypeError: Failed to fetch dynamically imported module: http://localhost:41973/routes/reports.js"]
chunk 지운 뒤 load-first: 요청 ["GET /routes/reports.js → 404"] · 주소 / · 화면 "홈" · ["navigate 실패: TypeError: Failed to fetch dynamically imported module: http://localhost:41973/routes/reports.js"]
```

- 보고서 화면의 코드는 처음 갈 때 한 번 받았다. 두 번째에는 요청이 없다(같은 문서의 모듈 맵 — 09번).
- 서버에서 그 chunk를 지운 뒤(배포를 흉내 냄) 전환은 실패했다. 이때 **순서**가 결과를 가른다.
  - `pushState`를 먼저 한 라우터(push-first): 주소는 `/reports`인데 화면은 "홈"이다. 주소와 화면이 어긋난다.
  - 코드를 받은 뒤 `pushState`를 한 라우터(load-first): 주소도 화면도 그대로다. 실패를 알리기만 하면 된다.
  - load-first가 치르는 것: 코드를 받는 동안 주소도 화면도 그대로라, 느린 망에서는 눌러도 반응이 없어 보인다. 받는 동안의 진행 표시를 따로 둔다.
- Vite 문서 "Load Error Handling": 새 배포가 옛 자원을 지우면 옛 코드를 가진 사용자가 import 오류를 만난다. Vite는 `vite:preloadError` 이벤트를 내고, 예로 `window.location.reload()`를 든다.

### 8. bfcache와 SPA — 문서 사이의 뒤로 가기

bfcache(뒤로 · 앞으로 캐시)의 이벤트 순서와 막는 조건은 [languages/web-api/24](../../../languages/web-api/24-document-lifecycle-events/2-summary.md)가 실험으로 다룬다. 여기서는 SPA와 만나는 점만 적는다.

- web.dev "Back/forward cache": bfcache는 JS 힙까지 포함한 페이지 전체의 스냅샷이다. 브라우저가 맡는 내비게이션에서 동작하므로 SPA 안의 화면 전환(soft navigation)에는 쓰이지 않는다. 다만 다른 문서로 나갔다가 SPA로 **돌아올 때** 앱을 처음부터 다시 띄우지 않게 해 준다.

SPA 안에서 `/` → `/list` → `/detail`로 간 뒤(장바구니에 '사과'를 담고 700까지 스크롤), 다른 문서로 나갔다가 뒤로 왔다.

`(실험, headless Chrome 159, 2026-12-31)` Playwright는 기본으로 bfcache를 끄므로 (다)는 그 인자를 뺐다.

```text
(가) bfcache 끔 · fallback 없음 뒤로 1: 주소 /detail · 요청 ["GET /detail → 404"] · 화면 "Not Found"
(나) bfcache 끔 · fallback 있음 뒤로 1: 주소 /detail · 요청 ["GET /detail → 200 (index.html)"] · ["load","pageshow persisted=false"] · boot=1 · cart=[] · scrollY=700 · 화면 "상세"
(나) bfcache 끔 · fallback 있음 뒤로 2: 주소 /list · 요청 [] · ["popstate state={\"key\":\"k1\"} path=/list"] · 화면 "목록"
(다) bfcache 켬 · fallback 없음 뒤로 1: 주소 /detail · 요청 [] · ["pageshow persisted=true"] · boot=1 · cart=["사과"] · scrollY=700 · 화면 "상세"
(다) bfcache 켬 · fallback 없음 뒤로 2: 주소 /list · 요청 [] · ["popstate state={\"key\":\"k1\"} path=/list"] · 화면 "목록"
```

- (다) bfcache에서 되살아나면 요청도 `load`도 없고 메모리의 장바구니가 그대로다. 한 번 더 뒤로 가면 같은 문서 안의 `popstate`다.
- (나) bfcache가 안 쓰이면 뒤로 가기는 `/detail`을 **서버에** 묻는 새 문서다. 메모리의 상태는 사라졌다. (가)처럼 폴백이 없으면 뒤로 가기가 404가 된다.
- 한 번의 뒤로 가기가 세 가지(문서 안의 `popstate` · bfcache 복원 · 새 문서) 가운데 무엇이 될지는 앱이 고를 수 없다. 셋 다에서 화면이 맞아야 한다.

### 9. Navigation API — 흩어진 가로채기를 이벤트 하나로

- MDN: Navigation API는 History API와 `window.location`의 뒤를 잇는 API이고 SPA의 필요에 맞춰 만들어졌다. MDN의 표시는 "Baseline 2026 — Newly available, since January 2026"이다(2026-12-31에 확인). 오래된 브라우저에는 없을 수 있다.
- `navigate` 이벤트 하나가 모든 종류의 이동에서 난다. `event.intercept({ handler })`를 부르면 그 이동이 문서 안의 이동으로 바뀐다.
- 스크롤과 포커스의 기본 동작이 들어 있다. MDN `intercept()`: `focusReset`의 기본값 `after-transition`은 핸들러의 프라미스가 끝나면 `autofocus`가 있는 첫 요소, 없으면 `<body>`에 포커스를 준다. `scroll`의 기본값은 새 이동이면 fragment로(없으면 맨 위로) 스크롤하고, 다시 찾은 항목이면 핸들러의 프라미스가 끝난 뒤에 지난 위치를 되돌린다.
- MDN이 적은 한계: 첫 로드에서는 `navigate`가 나지 않는다. traverse(뒤로 · 앞으로)의 취소는 아직 구현되지 않았다.

`(실험, headless Chrome 159, 2026-12-31)` 보통의 `<a href>`에 리스너 하나만 두었다.

```text
링크: ["navigate type=push path=/detail canIntercept=true userInitiated=true","navigatesuccess"] · 요청 [] · 주소 /detail · activeElement BODY
history.pushState: ["navigate type=push path=/list canIntercept=true userInitiated=false","navigatesuccess"]
history.back: ["navigate type=traverse path=/detail canIntercept=true userInitiated=false","popstate","navigatesuccess"]
가로채지 않은 주소: 요청 ["GET /other.html → 200"] · 제목 "다른 문서"
```

- 링크 클릭 · `history.pushState` · `history.back`이 모두 같은 `navigate` 이벤트로 왔다. `click` 위임과 `popstate`를 따로 들을 필요가 없다.
- 가로챈 이동은 요청이 없었고, 끝난 뒤 포커스가 `BODY`로 돌아갔다(`focusReset`의 기본값). 제목으로 옮기려면 6절의 처리를 그대로 한다.

## 쓰이는 자료구조·알고리즘

- **세션 히스토리 = 줄 + 현재 위치**: 뒤로 · 앞으로는 위치만 옮기고, 새 항목을 더하면 현재 위치 뒤의 칸을 버린다. 스택 둘(뒤로 · 앞으로)로 보아도 같다 — [data-structure/03-stack](../../data-structure/03-stack/2-summary.md).
- **라우트 찾기 = 경로 조각의 접두사 매칭**: `/user/42/edit`를 `/`로 잘라 조각마다 내려가며 맞는 라우트를 찾는다. 조각을 간선으로 둔 트라이로 볼 수 있다 — [data-structure/09-trie](../../data-structure/09-trie/2-summary.md).
- **스크롤 위치 표 = 항목 키 → 위치의 해시맵**: `manual` 복원은 항목마다 고유한 키를 `history.state`에 넣고 그 키로 위치를 찾는다 — [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md). 주소를 키로 쓰면 같은 주소를 두 번 거친 기록에서 위치가 섞인다.
- **이벤트 위임**: 링크마다 리스너를 달지 않고 문서의 리스너 하나가 받는다 — [04-dom-and-event-model](../04-dom-and-event-model/2-summary.md) · [languages/web-api/18-event-delegation](../../../languages/web-api/18-event-delegation/2-summary.md).
- **모듈 맵 = (URL, 모듈 타입) → 모듈의 캐시**: 라우트의 chunk를 두 번 받지 않는 까닭이다 — [09-js-modules-and-bundling](../09-js-modules-and-bundling/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 순서 — 화면 전환 하나를 점검하는 차례

1. **주소**: 이 화면의 상태 가운데 공유 · 북마크 · 새로 고침에서 살아야 하는 것(검색어 · 탭 · 페이지 번호)이 주소에 있는가([21번](../21-component-and-state-patterns/2-summary.md)의 URL 상태).
2. **항목을 더할지 고칠지**: 사용자가 "한 걸음 갔다"고 느끼면 `pushState`, 같은 자리의 값만 바뀌면(검색어 입력 · 리다이렉트) `replaceState`.
3. **서버**: 그 주소를 서버에 직접 물으면 무엇이 오는가(`curl`로 본다).
4. **순서**: 코드 · 데이터를 받은 뒤에 주소를 바꾸는가. 실패하면 사용자에게 무엇이 보이는가.
5. **스크롤**: 새 화면은 위에서 시작하는가. 뒤로 왔을 때 보던 자리인가(내용이 늦게 오는 화면에서 본다).
6. **포커스 · 제목**: 전환 뒤 `document.activeElement`와 `document.title`이 새 화면의 것인가.
7. **세 가지 뒤로 가기**: 앱 안에서 · 다른 문서에 갔다가 · 새로 고침한 뒤에 각각 뒤로 가 본다.

### 2. 코드 — 순서를 지키는 전환

```js
history.scrollRestoration = 'manual';            // 복원을 앱이 맡는다
const positions = new Map();                     // 항목 키 → scrollY
let currentKey = history.state?.key ?? 'first';

async function show(path, { push }) {
  positions.set(currentKey, scrollY);            // ① 떠나는 화면의 자리를 적는다
  let html;
  try {
    html = await loadRoute(path);                // ② 코드 · 데이터를 먼저 받는다(실패하면 주소를 안 바꾼다)
  } catch (error) {
    if (push) return showToast('화면을 불러오지 못했습니다. 새로 고침해 주세요.');
    html = errorScreen(error);                   //    뒤로 · 앞으로는 주소가 이미 바뀌었다 → 그 자리에 오류 화면
  }
  if (push) history.pushState({ key: crypto.randomUUID() }, '', path);   // ③ 그다음에 주소
  currentKey = history.state?.key ?? 'first';
  view.innerHTML = html;                         // ④ 그린다
  scrollTo(0, push ? 0 : positions.get(currentKey) ?? 0);                // ⑤ 새 화면은 위, 돌아온 화면은 적어 둔 자리
  document.title = view.querySelector('h1').textContent;                 // ⑥ 제목과 포커스
  view.querySelector('h1').focus({ preventScroll: true });   // <h1 tabindex="-1"> — 옵션이 없으면 ⑤가 되돌린 자리가 맨 위로 튄다
}

document.addEventListener('click', (event) => {
  const link = event.target.closest('a[href]');
  if (!link || event.defaultPrevented || event.button !== 0) return;
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;   // 새 탭 · 새 창 등
  if (link.target || link.hasAttribute('download') || link.origin !== location.origin) return;
  event.preventDefault();
  show(link.pathname + link.search, { push: true });
});
window.addEventListener('popstate', () => show(location.pathname + location.search, { push: false }));
window.addEventListener('pageshow', (event) => { if (event.persisted) refreshStaleData(); });   // bfcache 에서 되살아남
```

- ①~⑥의 순서는 이 글의 실험에서 나왔다. ②와 ③을 바꾸면 7절의 push-first가 된다. ⑤를 ④ 앞에 두면 떠나는 화면의 길이에 잘린다. 짧은 화면에서 뒤로 왔을 때 1500이 아니라 0에 머물렀다.
- `loadRoute` · `showToast` · `errorScreen` · `refreshStaleData`는 앱이 채우는 자리다. 이 넷을 간단히 채워 같은 Chrome에서 돌렸다. 1500까지 내린 목록에서 상세로 가면 0, 뒤로 오면 1500이고 포커스는 새 화면의 `h1`이었다. `preventScroll`을 빼면 뒤로 왔을 때 0이 됐다.
- 뼈대가 다루지 않는 것: `#…`이 붙은 링크(fragment를 버린다), 앞 전환이 끝나기 전에 온 다음 전환(늦게 끝난 쪽이 화면을 덮는다).

### 3. 진단

```sh
# 깊은 주소를 서버에 직접 묻는다 — 200 과 HTML 이면 폴백이 있다
curl -s -o /dev/null -w '%{http_code} %{content_type}\n' https://app.example.com/orders/42
# 없는 자원에도 HTML 을 주는가 — 200 text/html 이면 지워진 chunk 가 파싱 오류로 보인다
curl -s -o /dev/null -w '%{http_code} %{content_type}\n' https://app.example.com/assets/no-such.js
```

- 콘솔에서 `history.length` · `history.state` · `history.scrollRestoration` · `document.activeElement`를 전환 앞뒤로 찍는다.
- 뒤로 갔을 때 무엇이 일어났는지 가른다. Network 탭에 문서 요청이 있으면 새 문서다. 요청이 없고 `pageshow`의 `persisted`가 `true`이면 bfcache다. 둘 다 아니면 문서 안의 `popstate`다.
- 배포 직후의 전환 실패는 Network 탭에서 JS 요청의 404와 콘솔의 `Failed to fetch dynamically imported module`로 보인다.

## 장애 시나리오와 대처

### 1. 새로 고침 · 공유한 링크가 404

- **현상**: 앱 안에서는 잘 열리던 화면이 새로 고침 · 북마크 · 메신저로 받은 링크에서 안 열린다.
- **보이는 형태**: 문서 요청이 `404 Not Found`. 서버 로그에 `GET /orders/42 404`. 뒤로 가기에서도 난다(8절 (가)).
- **원인**: 그 주소는 `pushState`가 만든 것이고 서버에는 그 경로의 파일이 없다. 개발 서버에 폴백이 켜져 있으면(Vite는 `appType`의 기본값 `'spa'`가 그렇다) 운영에 올린 뒤에야 드러난다.
- **대처**: 정적 자원과 맞지 않는 경로에 `index.html`을 주는 폴백을 둔다(nginx `try_files $uri $uri/ /index.html;`). 확장자가 있는 자원 경로는 폴백에서 빼 404를 그대로 낸다. 라우터에 "없는 화면"을 둔다.

### 2. 뒤로 왔더니 목록이 맨 위 · 새 화면이 중간에서 시작

- **현상**: 긴 목록에서 상세로 갔다가 돌아오면 처음부터 다시 내려야 한다. 또는 새 화면이 아래쪽에서 열린다.
- **보이는 형태**: 전환 직후 `scrollY`가 앞 화면의 값(실험 (가) 1500). 뒤로 간 뒤 `scrollY`가 0(실험 (다)).
- **원인**: 문서가 그대로라 스크롤이 초기화되지 않는다. 돌아올 때는 브라우저가 되돌리려는 순간에 목록이 아직 그려지지 않았다.
- **대처**: 새 화면으로 갈 때 `scrollTo(0, 0)`. 돌아오는 화면은 `scrollRestoration = 'manual'`로 바꾸고 내용을 그린 뒤 적어 둔 자리로 옮긴다. 데이터를 메모리에 두어 `popstate`에서 곧바로 그릴 수 있으면 `auto`로도 맞는다(실험 (나)).

### 3. 화면이 바뀌어도 포커스는 사라진 링크에 — 키보드 · 스크린리더 사용자가 길을 잃는다

- **현상**: 화면이 바뀌었는데 스크린리더가 아무것도 읽지 않는다. 키보드 사용자는 포커스가 어디에 있는지 알 수 없다.
- **보이는 형태**: 전환 직후 `document.activeElement`가 `body`(6절 실험). 탭 제목이 앞 화면의 것 그대로다.
- **원인**: 문서 안의 이동에는 브라우저의 포커스 초기화와 새 문서 알림이 없다.
- **대처**: 전환이 끝난 뒤 새 화면의 제목(`tabindex="-1"`)이나 건너뛰기 링크에 포커스를 주고 `document.title`을 바꾼다. Navigation API의 기본 동작(`<body>`나 `autofocus` 요소)에 맡기는 길도 있다.

### 4. 배포한 뒤 메뉴를 눌러도 화면이 안 바뀐다 — 주소만 바뀌어 있다

- **현상**: 배포 전에 열어 둔 탭에서 처음 가는 화면으로 가면 아무 일도 없거나 흰 화면이다.
- **보이는 형태**: 그 화면의 JS 요청이 404. 콘솔에 `TypeError: Failed to fetch dynamically imported module: …`(webpack이면 `ChunkLoadError` — 09번 장애 2). 주소창은 새 주소인데 화면은 앞 화면이다(7절 push-first).
- **원인**: 라우트의 코드는 그 화면에 갈 때 받는다. 배포가 옛 chunk를 지웠다. 라우터가 코드를 받기 전에 주소부터 바꿨다.
- **대처**: 코드를 받은 뒤에 `pushState`를 한다. 실패하면 사용자에게 알리고 한 번 새로 고친다(새 `index.html`이 새 chunk 이름을 준다). 옛 chunk를 한동안 지우지 않는 배포는 09번에, 서비스 워커가 옛 HTML을 주는 경우는 [07번](../07-service-workers-and-offline/2-summary.md)에 있다.

### 5. 뒤로 가기로 돌아온 화면이 옛 상태를 보여 준다

- **현상**: 결제 화면으로 갔다가 장바구니를 고치고 뒤로 왔더니 고치기 전의 내용이 보인다. 로그아웃한 뒤 뒤로 가면 로그인된 화면이 보인다.
- **보이는 형태**: 문서 요청이 없다. `pageshow`의 `persisted`가 `true`. `load`에 걸어 둔 초기화 코드가 돌지 않았다(8절 (다)).
- **원인**: bfcache가 JS 힙까지 그대로 되살렸다. SPA는 상태를 메모리에 오래 들고 있어 낡은 값이 그대로 보인다.
- **대처**: web.dev의 권고대로 `pageshow`에서 `event.persisted`가 `true`이면 민감하거나 낡았을 수 있는 데이터를 다시 받거나 지운다. bfcache를 막는 용도로 `Cache-Control: no-store`에 기대지 않는다. 같은 글은 민감한 정보가 있어 어떤 캐시도 안 되는 페이지에만 쓰라고 하고, Chrome에서는 `no-store`가 bfcache를 막는 동작을 바꾸는 중이라고 적는다([web-api/24](../../../languages/web-api/24-document-lifecycle-events/2-summary.md)의 실험에서는 `no-store` 문서도 되살아났다).

### 6. 뒤로 가기가 먹지 않는다 — 리다이렉트를 pushState로 했다

- **현상**: 뒤로를 눌러도 같은 화면으로 되돌아온다. 여러 번 눌러야 빠져나가거나 끝내 못 나간다.
- **보이는 형태**: 뒤로 갈 때마다 주소가 잠깐 옛 주소였다가 다시 새 주소가 된다.
- **원인**: `/old`에 오면 `/new`로 보내는 리다이렉트가 `pushState`를 썼다. 기록에 `/old`가 남아, 뒤로 가면 `/old`에 닿고 다시 `/new`가 더해진다.

`(실험, headless Chrome 159, 2026-12-31)` `history.back()`을 두 번 불렀다.

```text
push: /list → /old 로 감: 주소 /new · length 5 · 뒤로 1: /new · 뒤로 2: /new
replace: /list → /old 로 감: 주소 /new · length 4 · 뒤로 1: /list · 뒤로 2: /
```

- 위 결과는 스크립트의 `history.back()`이다. 브라우저의 뒤로 **버튼**은 다를 수 있다. Chromium 문서에 따르면 버튼은 사용자 활성화 없이 항목을 더한 문서의 항목들을 건너뛰고, `history.back()`은 건너뛰지 않는다. 버튼에서는 `/new`에 갇히는 대신 앱 밖으로 나가 버릴 수 있다(버튼으로는 돌리지 않았다).
- **대처**: 리다이렉트 · 주소 정규화 · 입력 중인 검색어처럼 "한 걸음"이 아닌 변경은 `replaceState`로 한다.

## 핵심 문장

- `pushState`로 하는 문서 안의 이동은 표준의 내비게이션이 아니다. 요청 · `load` · 스크롤 초기화 · 포커스 초기화 · 새 문서 알림이 일어나지 않으므로 앱이 하나씩 다시 만든다.
- `pushState`는 주소와 기록만 바꾼다. 요청도 `popstate`도 만들지 않는다. `popstate`는 기록 위에서 옮겨 갈 때 나므로 라우터는 두 길을 따로 듣는다.
- `pushState`로 만든 주소는 새로 고침 · 공유 · bfcache가 안 쓰인 뒤로 가기에서 서버로 간다. 서버의 폴백이 없으면 404이고, 폴백이 있으면 없는 화면에도 200이 간다.
- 스크롤은 새 화면에서 올리고 돌아온 화면에서 되돌린다. 브라우저의 복원은 `popstate` 직후에 일어나므로, 내용이 늦게 오는 화면은 `manual`로 직접 되돌린다.
- 라우트마다 코드를 나누면 화면 전환이 네트워크 요청을 품는다. 코드를 받은 뒤에 주소를 바꿔야 실패했을 때 주소와 화면이 어긋나지 않는다.
- 뒤로 가기 한 번은 문서 안의 `popstate` · bfcache 복원 · 새 문서 가운데 하나다. 앱은 고를 수 없으니 셋 다에서 맞게 보여야 한다.

## 관련 주제·근거

- 선행
  - [04-dom-and-event-model](../04-dom-and-event-model/2-summary.md) — 이벤트 위임과 `preventDefault`
  - [09-js-modules-and-bundling](../09-js-modules-and-bundling/2-summary.md) — 동적 `import()` · chunk · 해시 파일명 · 배포 뒤의 `ChunkLoadError`
  - [10-rendering-strategies](../10-rendering-strategies/2-summary.md) — CSR · SSR(읽는 자리: 10번 뒤)
- 후속·연결
  - [11-accessibility-basics](../11-accessibility-basics/2-summary.md) — 화면 전환 뒤의 포커스와 알림(장애 4)
  - [19-hydration-cost-and-partial-hydration](../19-hydration-cost-and-partial-hydration/2-summary.md) — 첫 화면을 서버가 그렸을 때 앱이 뜨는 비용
  - [21-component-and-state-patterns](../21-component-and-state-patterns/2-summary.md) — URL 상태
  - [23-web-symptom-index](../23-web-symptom-index/2-summary.md) — 증상에서 거꾸로 찾기
  - [07-service-workers-and-offline](../07-service-workers-and-offline/2-summary.md) · [08-web-performance-vitals](../08-web-performance-vitals/2-summary.md) — 옛 HTML 고착 · SPA 전환의 지표
  - [languages/web-api/24-document-lifecycle-events](../../../languages/web-api/24-document-lifecycle-events/2-summary.md) — `pagehide` · `pageshow` · bfcache의 이벤트 순서와 막는 조건
  - [languages/web-api/11-scroll-control](../../../languages/web-api/11-scroll-control/2-summary.md) — `scrollTo` · `scrollIntoView` · `history.scrollRestoration`의 값
  - [network/34-http-caching](../../network/34-http-caching/2-summary.md) — `no-store` · `no-cache`
- 문서(2026-12-31에 원문을 받아 대조)
  - WHATWG HTML 표준 §7.4 "Navigation and session history" — 항목의 구성, "URL and history update steps", `popstate`와 "Restore persisted state"의 순서, scroll restoration mode <https://html.spec.whatwg.org/multipage/browsing-the-web.html>
  - WHATWG HTML 표준 §7.2 "APIs related to navigation and session history" — `pushState` · `replaceState`의 단계, "can have its URL rewritten" <https://html.spec.whatwg.org/multipage/nav-history-apis.html>
  - MDN `History.pushState()` — 불러오지 않는다 · 같은 출처 · 상태의 직렬화와 크기 상한 · 쓰이지 않는 둘째 인자 <https://developer.mozilla.org/en-US/docs/Web/API/History/pushState>
  - MDN `popstate` 이벤트 — `pushState`로는 나지 않는다 · 상호작용이 없으면 안 날 수 있다 <https://developer.mozilla.org/en-US/docs/Web/API/Window/popstate_event>
  - MDN `History.scrollRestoration` <https://developer.mozilla.org/en-US/docs/Web/API/History/scrollRestoration>
  - MDN "Navigation API" · `NavigateEvent.intercept()` — Baseline 2026 표시, `focusReset` · `scroll`의 기본값, 한계 <https://developer.mozilla.org/en-US/docs/Web/API/Navigation_API> · <https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/intercept>
  - WHATWG HTML 표준 "User interaction" — sequential focus navigation starting point <https://html.spec.whatwg.org/multipage/interaction.html>
  - MDN `auxclick` 이벤트 — 주 버튼이 아닌 버튼의 클릭 <https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event>
  - Chromium "History manipulation intervention" — 뒤로 버튼이 건너뛰는 항목, `history.back()`은 해당 없음 <https://chromium.googlesource.com/chromium/src/+/main/docs/history_manipulation_intervention.md>
  - Chrome for Developers "Modern client-side routing: the Navigation API" — 스크롤 · 포커스 처리의 설명 <https://developer.chrome.com/docs/web-platform/navigation-api>
  - web.dev "Back/forward cache"(2026-10-16 갱신) — JS 힙까지의 스냅샷, SPA의 soft navigation에는 쓰이지 않음, 복원 뒤 낡은 데이터 갱신, `no-store` <https://web.dev/articles/bfcache>
  - Vue Router "Different History modes" — 세 방식, 서버 폴백과 설정 예 <https://router.vuejs.org/guide/essentials/history-mode.html>
  - nginx `try_files` <https://nginx.org/en/docs/http/ngx_http_core_module.html#try_files>
  - React Router `<ScrollRestoration>`(문서의 판 표시 8.5.5) <https://reactrouter.com/api/components/ScrollRestoration>
  - react.dev `lazy` <https://react.dev/reference/react/lazy>
  - Vite "Building for Production — Load Error Handling" <https://vite.dev/guide/build#load-error-handling>
  - Vite "Shared Options — appType" — 기본값 `'spa'`의 폴백 <https://vite.dev/config/shared-options#apptype>
  - Marcy Sutton "What we learned from user testing of accessible client-side routing techniques with Fable Tech Labs"(Gatsby 블로그, 2019-07-11) <https://www.gatsbyjs.com/blog/2019-07-11-user-testing-accessible-client-routing/>
- 실험 목록(Google Chrome 159.0.8154.58 headless · playwright-core 1.60.0 · Node v18.19.1 · 루프백의 정적 서버 · 2026-12-31 · 전체를 세 번 돌려 포트 번호 말고는 같은 출력)
  - `pushState` · `replaceState` · 다른 출처 · `history.back()` · `location.hash`에서의 `popstate`와 서버 요청.
  - 깊은 주소의 새로 고침: 폴백 없음 · 있음. 폴백을 켠 서버에 없는 화면 · 없는 JS를 직접 요청.
  - 스크롤 네 가지: 처리 없음 · 맨 위로 · 늦게 그림(`auto`) · `manual`과 직접 복원.
  - 포커스: 처리 없음 · 제목으로 옮김. 처리 없음 뒤의 Tab 한 번.
  - 「적용」 2의 뼈대: 상세 · 짧은 화면에서 뒤로 온 자리, `preventScroll`을 뺀 꼴, ④와 ⑤를 바꾼 꼴(한 번).
  - 라우트의 chunk: 처음 · 두 번째 · 지운 뒤(push-first · load-first).
  - 다른 문서로 나갔다가 뒤로: bfcache 끔(폴백 없음 · 있음) · 켬.
  - Navigation API의 `navigate`: 링크 · `history.pushState` · `history.back` · 가로채지 않은 주소.
  - 리다이렉트를 `pushState` · `replaceState`로.
