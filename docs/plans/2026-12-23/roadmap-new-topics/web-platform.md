# 로드맵의 새 주제 — web-platform

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 28-client-side-routing-and-navigation — 클라이언트 쪽 라우팅과 내비게이션

### 범위

- 문서를 바꾸는 이동과 문서 안의 이동(세션 히스토리와 항목), History API(`pushState` · `replaceState` · `popstate` · 같은 출처 규칙 · 상태의 직렬화), 라우터가 하는 일(가로채기 · 주소를 적는 세 방식), 서버 폴백과 그 대가, 스크롤 복원(`scrollRestoration`의 `auto` · `manual`), 전환 뒤의 포커스와 알림, 라우트 단위 코드 분할과 전환의 순서, bfcache와 SPA, Navigation API.
- 장애 여섯: 새로 고침 · 공유 링크의 404 · 스크롤이 맨 위이거나 중간 · 포커스가 `body` · 배포 뒤 주소만 바뀜 · bfcache로 돌아온 옛 상태 · 리다이렉트를 `pushState`로 해서 뒤로 가기가 먹지 않음.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 9 · 통합 1) · `metadata.md`.
- 읽는 자리: 10(rendering-strategies) 뒤. 커리큘럼 정본 16.1 표의 끝에 28번 줄을 더하고 "권장 학습 순서"의 10 뒤에 28을 넣었다. 영역 README는 생성기로 다시 만들었다.

### 이미 있어 뺀 것과 가리킨 글

- bfcache의 이벤트 순서(`pagehide` · `pageshow` · `freeze`)와 bfcache를 막는 조건은 `languages/web-api/24-document-lifecycle-events`가 실험으로 깊게 다룬다 — 다시 쓰지 않고 가리켰다. 이 글은 SPA와 만나는 점(문서 안의 전환에는 쓰이지 않음 · 돌아올 때 힙이 되살아남 · 뒤로 가기의 세 갈래)만 썼다.
- 동적 `import()` · chunk · 해시 파일명 · 배포 뒤의 `ChunkLoadError`와 대처(옛 chunk를 남기는 배포)는 `web-platform/09-js-modules-and-bundling`이 다룬다 — 가리키고, 라우팅과 만나는 자리(전환이 요청을 품음 · 주소와 코드의 순서)만 썼다.
- 화면 전환 뒤의 포커스 · `aria-live`는 `web-platform/11-accessibility-basics` 장애 4에 요지가 있다 — 역할 · 이름의 설명은 가리키고, 실험과 사용자 조사만 더했다.
- 이벤트 위임은 `web-platform/04` · `languages/web-api/18`, URL 상태는 `web-platform/21`, 서비스 워커가 옛 HTML을 주는 경우는 `web-platform/07`, SPA 전환의 지표는 `web-platform/08` — 가리켰다.
- `languages/web-api`의 목록에는 46번 "History API 와 `popstate`"가 계획으로 적혀 있으나 폴더는 39번까지만 있다(쓴 글 없음). 그 글이 쓰이면 `pushState`의 호출 세부는 그쪽이 맡고 이 글은 가리키면 된다.
- `playground/`에는 이 범위의 글이 없었다(낱말 검색: pushState · popstate · History API · scrollRestoration · Navigation API · bfcache).

### 연 출처(원문을 받아 대조한 것 — 2026-12-31)

- WHATWG HTML 표준 "Navigation and session history" — 항목의 구성(§7.4.1.1), "URL and history update steps"와 navigate 알고리즘을 부르지 않는다는 주(§7.4.2 · §7.4.4), `popstate` 뒤의 "Restore persisted state"(§7.4.6.2 · §7.4.6.5), scroll restoration mode. <https://html.spec.whatwg.org/multipage/browsing-the-web.html>
- WHATWG HTML 표준 "APIs related to navigation and session history" — "shared history push/replace state steps", "can have its URL rewritten"와 그 표. <https://html.spec.whatwg.org/multipage/nav-history-apis.html>
- MDN `History.pushState()` · `popstate` 이벤트 · `History.scrollRestoration` · "Navigation API" · `NavigateEvent.intercept()` — 인자 · 예외 · Baseline 표시 · `focusReset`과 `scroll`의 기본값 · 한계. <https://developer.mozilla.org/en-US/docs/Web/API/History/pushState>
- Chrome for Developers "Modern client-side routing: the Navigation API" — 스크롤 · 포커스 처리. <https://developer.chrome.com/docs/web-platform/navigation-api>
- web.dev "Back/forward cache"(2026-10-16 갱신) — 힙까지의 스냅샷 · SPA의 soft navigation · 복원 뒤의 낡은 데이터 · `no-store`. <https://web.dev/articles/bfcache>
- Vue Router "Different History modes" — 세 방식과 서버 폴백. <https://router.vuejs.org/guide/essentials/history-mode.html>
- nginx `try_files`. <https://nginx.org/en/docs/http/ngx_http_core_module.html#try_files>
- React Router `<ScrollRestoration>`(문서의 판 표시 8.5.5) · react.dev `lazy` · Vite "Load Error Handling". <https://reactrouter.com/api/components/ScrollRestoration>
- Marcy Sutton의 사용자 조사(Gatsby 블로그, 2019-07-11). <https://www.gatsbyjs.com/blog/2019-07-11-user-testing-accessible-client-routing/>
- 받았으나 글에 쓰지 않은 것: MDN 용어집 "SPA", HTML 표준 "Document lifecycle" · "User interaction"(포커스가 사라진 요소에서 어디로 가는지의 문장을 찾지 못했다).

### 돌린 실험과 돌리지 못한 것

- 돌렸다(Google Chrome 159.0.8154.58 headless · playwright-core 1.60.0 · Node v18.19.1의 정적 서버 · 전체를 세 번, 포트 번호 말고는 같은 출력): `pushState` · `replaceState` · 다른 출처 · `history.back()` · `location.hash`에서의 `popstate`와 서버 요청 / 깊은 주소의 새로 고침(폴백 없음 · 있음) / 스크롤 네 가지 / 포커스 두 가지 / 라우트의 chunk(처음 · 두 번째 · 지운 뒤의 두 순서) / 다른 문서로 나갔다가 뒤로(bfcache 끔 · 켬) / Navigation API의 `navigate`.
- 돌렸다(보충 스크립트 — 쓸 때 한 번, 출처 대조에서 세 번, 같은 출력): 폴백을 켠 서버에 없는 화면 · 없는 JS를 직접 요청 / 리다이렉트를 `pushState` · `replaceState`로 했을 때의 뒤로 가기.
- 정리 글의 실험 출력은 실행 출력에서 그대로 옮겼다(줄마다 대조).
- 돌렸다(출처 대조에서 더함): 「적용」 2의 코드 조각(상세 · 짧은 화면에서 뒤로 · 지운 chunk · Ctrl 클릭 · `#` 링크) / 포커스를 가진 링크가 사라진 뒤의 Tab 한 번 / 가운데 버튼의 `auxclick`.
- 돌리지 않았다: 브라우저의 뒤로 버튼 · Firefox와 Safari · 실제 스크린리더 · React Router와 Vue Router 같은 라우터 라이브러리.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/web-platform/10-rendering-strategies/2-summary.md` "관련 주제·근거"의 후속·연결에 한 줄 — 문서를 바꾸지 않는 화면 전환은 28번.
- `cs/web-platform/09-js-modules-and-bundling/2-summary.md` 장애 2(배포 직후 `ChunkLoadError`)의 대처나 "관련 주제·근거"의 후속에 한 줄 — 전환에서 주소와 코드의 순서는 28번 7절.
- `cs/web-platform/11-accessibility-basics/2-summary.md` 장애 4(SPA 화면 전환 후 포커스·알림 없음)에 한 줄 — 실험과 조사는 28번 6절. "관련 주제·근거"의 `10-rendering-strategies — SPA 라우팅과 포커스 관리` 줄은 28번을 가리키는 편이 맞다.
- `cs/web-platform/23-web-symptom-index/2-summary.md`의 표 — "새로 고침 · 공유 링크가 404" · "뒤로 왔더니 스크롤이 맨 위" · "뒤로 가기가 먹지 않음"의 줄을 더하고 leaf를 `28-1` · `28-2` · `28-6`으로. `ChunkLoadError` 줄에 `28-4`를 함께.
- `cs/web-platform/21-component-and-state-patterns/2-summary.md`의 "URL 상태" 줄 — `pushState`와 `replaceState`를 고르는 기준은 28번.
- `languages/web-api/24-document-lifecycle-events/2-summary.md`의 관련 글 — bfcache와 SPA의 뒤로 가기는 `cs/web-platform/28`.
- `languages/web-api/README.md`의 46번 줄(미작성) — 쓰일 때 선수 · 연결에 `cs/web-platform/28`.

### 확인하지 못한 것

- 스크롤 실험 (다)(내용이 늦게 오면 브라우저의 복원이 0에 머묾)는 Chrome 159에서만 봤다. 표준은 브라우저가 복원을 여러 번 시도할 수 있다고 적으므로 다른 브라우저 · 다른 판에서는 다를 수 있다.
- 포커스를 가진 요소가 사라지면 `document.activeElement`가 `body`가 된다는 것은 실험으로만 확인했다(표준의 해당 문장은 찾지 못했다). 그 뒤의 Tab이 어디서 시작하는지도 Chrome 159에서만 봤다.
- `cs/web-platform/11-accessibility-basics` 장애 4의 "사용자는 Tab을 처음부터 다시 누른다"는 이 실험과 어긋난다(Chrome은 새 화면의 첫 링크로 갔다). 기존 글이라 고치지 않았다.
- MDN이 적은 "상호작용이 없으면 `popstate`를 내지 않을 수 있다"와, 사용자가 누르는 뒤로 가기 버튼이 스크립트가 더한 항목을 건너뛰는 브라우저의 동작은 재현하지 못했다(뒤의 것은 Chromium 문서로 확인해 장애 6에 적었다). 실험의 뒤로 가기는 모두 스크립트의 `history.back()`이다.
- Navigation API의 Baseline 표시는 MDN의 표시를 옮긴 것이다. 브라우저마다의 판 번호는 확인하지 않았다.
- 폴백이 없는 화면에도 200을 주는 것이 검색 엔진에 주는 영향은 출처를 열지 않아 쓰지 않았다.
- 실제 라우터 라이브러리가 주소와 코드 받기를 어느 순서로 하는지는 확인하지 않았다(글은 직접 짠 라우터의 두 순서를 견준다).

### 출처 대조

정리 글의 사실 문장과 실험 출력 약 110개(어림)를 출처 열여섯 곳을 새로 받아(모자란 근거 넷은 더 찾아) 대조하고, 실험 전부를 세 번 다시 돌렸다(포트 번호 말고는 같은 출력). 틀렸거나 출처보다 더 말한 열두 곳을 고쳤다. 큰 것은 다음과 같다. 「적용」 2의 코드는 `focus()`가 되돌린 스크롤을 맨 위로 튀게 했다(`preventScroll`을 넣고 돌려 확인). 가운데 버튼은 `click`을 내지 않는다. 포커스가 `body`로 떨어져도 Chrome의 다음 Tab은 문서 처음에서 시작하지 않는다. 표준이 내비게이션으로 보지 않는 것은 `pushState` 쪽이고 fragment 이동은 navigate 알고리즘을 거친다. Vue Router의 메모리 방식에 붙은 "뒤로 · 앞으로가 없다"는 지금 문서에 없어 지웠다. Navigation API의 스크롤 기본값에 "fragment가 없으면 맨 위"를 더했다. `no-store`에 관한 문장은 원문의 맥락(광고)에 맞춰 다시 썼다. 23번에 없는 증상과 19번에 없는 내용을 가리킨 문장을 고쳤다. 남은 약한 곳: 실험은 Chrome 159 하나뿐이고, 스크린리더가 새 제목을 읽는다는 문장은 실험도 직접 단 근거도 없으며, 뒤로 버튼의 동작은 문서로만 확인했다.

## 30-frontend-error-tracking-and-source-maps — 프론트엔드 에러 추적과 소스맵

### 범위

- 브라우저의 오류가 오는 세 길(`error` · `unhandledrejection` · 버블하지 않는 자원 실패)과 삼킨 오류, 다른 출처 스크립트의 `Script error.`(muted errors · `crossorigin`과 CORS 헤더), 축소한 번들의 스택(`Error.prototype.stack`의 비표준 · 브라우저는 `error.stack`을 바꾸지 않음), 소스맵의 형식(ECMA-426의 필드 · `mappings` · base64 VLQ · 번들이 맵을 가리키는 두 방법), 맵을 올리고 숨기기(공개 · 숨김 · 내용 없음 · 접근 제한), 릴리스와 묶기(릴리스 이름 · 내용 해시 · Debug ID · 올리는 순서 · 보존), 묶어서 줄여 보내기(지문 · 상한 · 샘플링 · 거르기 · 개인정보).
- 장애 여섯: `Script error.`로 가득한 대시보드 · 맵이 붙지 않는 스택 · 다른 릴리스의 맵으로 되돌린 틀린 줄 · 공개된 소스맵 · 되풀이되는 오류의 폭주 · 사용자는 봤는데 수집되지 않은 오류.
- 파일: 정리 글(453줄) · 질문 10 · 정답 10 · 단계 학습(절 8 · 통합 1) · `metadata.md`.
- 읽는 자리: 20(performance-budgets-and-regression-gates) 뒤. 커리큘럼 정본 16.2 표의 끝에 30번 줄을 더하고 "권장 학습 순서"의 20 뒤에 30을 넣었다. 영역 README는 생성기로 다시 만들었다. 16.2의 제목은 "성능"이라 이 주제와 꼭 맞지는 않는다(배포 뒤의 관측이라 20의 뒤에 두었다 — 표를 나누는 일은 하지 않았다).

### 이미 있어 뺀 것과 가리킨 글

- 사용자 브라우저에서 모아 보내는 법(RUM · `visibilitychange` · `sendBeacon`)은 `web-platform/08-web-performance-vitals` 「적용」 2와 `languages/web-api/34-send-beacon-and-keepalive`가 다룬다 — 가리키고, 오류 보고에만 있는 것(묶기 · 상한 · 릴리스 싣기)만 썼다.
- 축소 · 내용 해시 파일 이름 · 배포 뒤 옛 탭은 `web-platform/09-js-modules-and-bundling`(3절 · 실험 C)에 있다 — 낱말은 가리키고, 맵과 만나는 자리만 썼다.
- `error` · `unhandledrejection`을 모은다는 전제의 수집기와 "스크립트가 받는 예외에는 이유가 빠져 있다"는 `web-platform/23-web-symptom-index`에 있다 — 증상에서 원인 찾기는 그쪽에 두었다.
- Promise 거부가 "잡히지 않았다"로 판정되는 때는 `languages/js/syntax/37-promise-state-model`, 이벤트의 단계는 `web-platform/04` · `languages/web-api/16`, CORS는 `security/21`, 오류 보고의 개인정보는 `security/27`, 가변 길이 정수는 `network/24` — 가리켰다.
- 낱말 검색(소스맵 · source map · sourceMappingURL · Sentry · `window.onerror` · Script error): `cs/` · `languages/` · `playground/`에 소스맵을 설명한 글은 없었다(`opensource/` 아래의 흐름 기록에만 낱말이 나온다). Sentry는 `security/27`과 사건 글에 이름만 나온다.

### 연 출처(원문을 받아 대조한 것 — 2027-01-01)

- WHATWG HTML 표준 "Runtime script errors" · "Unhandled promise rejections" — report an exception의 단계, `ErrorEvent`, muted errors의 정의와 `"Script error."`로 바꾸는 단계. <https://html.spec.whatwg.org/multipage/webappapis.html>
- MDN `Window: error event` · `Window: unhandledrejection event` · `HTMLElement: error event` · `Error.prototype.stack` · `SourceMap` 헤더 · `crossorigin` 속성.
- ECMA-426 "Source map format specification"(2026-12-14 초안) — 들머리의 목표, 6절 base64 VLQ, 9절 필드, 9.2절 mappings와 주, 11.1절 연결하는 법. <https://tc39.es/ecma426/>
- tc39/ecma426 저장소의 제안 `debug-id.md`(2단계) · `scopes.md`(3단계) — `gh api`로 받았다.
- esbuild API 문서(Sourcemap · Sources content) · webpack "Devtool" · Vite "Build Options" · Node.js v18 `node:module`.
- react.dev `createRoot` — `onCaughtError` · `onUncaughtError`.
- Sentry 문서 아홉 쪽(Source Maps · Troubleshooting Source Maps · What are Debug IDs · Legacy Uploading Methods · Hosting Publicly · Releases & Health · Filtering · Sampling · Issue Grouping) — 에러 서비스 하나의 예로.
- 받았으나 글에 쓰지 않은 것: Chrome DevTools의 소스맵 문서(2015년 글), web.dev "What are source maps?".

### 돌린 실험과 돌리지 못한 것

- 돌렸다(Google Chrome 159.0.8154.58 headless · playwright-core 1.60.0 · esbuild 0.28.2 · Node v18.19.1 · 루프백의 정적 서버 둘): 오류 열한 가지가 어느 리스너로 오는가(세 번, 같은 출력) / 축소 전후의 스택 · 맵을 공개했을 때의 `error.stack`과 서버 요청 · `mappings` 손풀이와 Node `SourceMap`의 대조 · `sourcesContent` 유무 · 주석 없는 빌드의 맵 요청 · v2의 스택을 v1 · v2 맵으로(세 번, 같은 출력) / 수집기 뼈대로 같은 오류 300번을 보고 하나로.
- 수집기 실험은 처음에 열네 번 가운데 한 번이 다른 출력이었는데 남기지 못했다. 출처 대조에서 마흔 번 다시 돌려 보니 다른 것은 보고 세 줄의 차례뿐이었다(글의 출력 26 · 다른 차례 13과 1).
- 정리 글의 실험 출력은 실행 출력에서 그대로 옮겼다(줄마다 대조). 실험 2의 블록에서는 출력 한 줄(`Uncaught TypeError…` 메시지 줄)과 Node `SourceMap` 대조 네 줄, 해시 파일 이름 세 줄을 싣지 않고 글로 적었다.
- 돌리지 않았다: Firefox · Safari, 개발자 도구를 연 상태에서 브라우저가 맵을 받는지, 에러 서비스에 맵 올리기와 Debug ID 심기(계정과 도구가 필요하다), React의 오류 옵션, 「적용」 3의 `curl` 명령(예시 호스트).

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/web-platform/08-web-performance-vitals/2-summary.md` "관련 주제·근거"의 후속 — 성능 지표가 아닌 오류를 모으는 쪽은 30번.
- `cs/web-platform/09-js-modules-and-bundling/2-summary.md` 3절(④ 축소, 파일명에 내용 해시)이나 "관련 주제·근거"의 후속 — 축소한 스택을 되돌리는 소스맵은 30번.
- `cs/web-platform/20-performance-budgets-and-regression-gates/2-summary.md` "관련 주제·근거"의 후속 — 배포 뒤의 관측은 30번.
- `cs/web-platform/23-web-symptom-index/2-summary.md` — "콘솔 메시지 원문" 줄과 "RUM에 남겨 둘 것" 절에 30번(수집기 · `Script error.` · 릴리스). 증상 표에 "`Script error.`뿐" · "스택이 축소한 위치뿐"의 줄을 더하면 leaf는 `30-1` · `30-2`.
- `cs/security/27-pii-classification-masking-retention/2-summary.md`의 에러 트래커 그림 근처 — 스택의 프레임에 쿼리 문자열이 실리는 실험은 30번 7절.
- `cs/security/21-same-origin-and-cors/2-summary.md` — `crossorigin` 없이 실은 다른 출처 스크립트의 오류가 가려지는 것은 30번 2절.
- `languages/js/syntax/32-error-handling-and-error/2-summary.md` · `37-promise-state-model/2-summary.md`의 관련 글 — 브라우저에서 모으는 쪽은 `cs/web-platform/30`.

### 확인하지 못한 것

- 실험은 Chrome 159 하나뿐이다. `ErrorEvent`의 값은 표준이 구현에 맡기므로(메시지의 `Uncaught ` 머리말 · 열 번호) 다른 엔진에서는 다르다.
- "브라우저는 개발자 도구를 열지 않으면 맵을 받지 않는다"는 일반 규칙은 출처에서 찾지 못했다. 글에는 이 실행에서 `.map` 요청이 없었다는 관찰만 적었다.
- 모듈 스크립트(`type="module"`)에서는 오류가 가려지지 않는가는 쓰지 않았다(표준은 muted errors를 클래식 스크립트의 항목으로만 둔다는 데까지 확인했다).
- 프레임워크가 잡은 오류가 전역 리스너로 오는지는 돌려 보지 않았다(React 문서의 옵션 설명만 옮겼다).
- 감싼 함수의 이름을 에러 서비스가 실제로 어떻게 찾는지는 쓰지 않았다(글은 맵이 그 위치의 토큰 이름만 준다는 실험 결과와 scopes 제안의 단계만 적었다).
- Sentry 문서의 수치(90일 보존 · SDK 판 표시 11.30.0)는 문서의 것을 옮겼다. 다른 에러 서비스의 동작은 확인하지 않았다.
- ECMA-426은 초안(2026-12-14)을 봤다. 발행된 판과 조문 번호가 다를 수 있다.
- 실험 출력의 날짜는 이 PC의 시계(2027-01-01)이고 `metadata.md`의 초안 날짜는 작업 지시대로 2026-12-31이다.

### 출처 대조

정리 글의 사실 문장과 실험 출력 약 100개(어림)를 출처 스물세 쪽을 새로 받아 대조하고, 실험 전부를 다시 돌렸다(오류 열한 가지와 소스맵은 세 번 · 수집기는 마흔 번). 인용한 영어 문장은 모두 원문과 글자가 같았다. 틀렸거나 출처보다 더 말한 열여섯 곳을 고쳤다. 큰 것은 다음과 같다. "한쪽만 넣으면 스크립트가 실리지 않는다"는 `crossorigin` 속성만 넣었을 때의 일이고, 서버가 헤더만 붙이면 `Script error.` 그대로다(돌려 확인). 실험 목록은 네 조합을 돌렸다고 적었으나 셋이었다. 조각 찾기는 표준 12.1절의 규칙(생성 위치가 크지 않은 마지막 것)으로 고쳤다. 「적용」 2의 지문은 V8의 스택 꼴에만 맞고 `sendBeacon`의 실패를 보지 않는다는 한계를 더했다. 「적용」 3의 `curl`은 `Origin`을 보내지 않아 CORS 헤더를 놓칠 수 있었고, SPA 폴백의 200을 맵으로 잘못 볼 수 있었다. `findEntry`가 돌려주는 줄 · 열도 0부터라는 점을 더했다. "줄은 늘 1" · "열이 전부 밀린다" · "배포마다 달라진다"는 말의 범위를 줄였다. 수집기 출력이 가끔 다른 까닭(줄의 차례)을 밝혔다. 남은 약한 곳: 실험은 Chrome 159 하나뿐이고 Firefox의 스택 꼴은 MDN의 예로만 확인했다. 에러 서비스의 동작은 Sentry 문서로만 확인했다. 「적용」 3의 `curl`은 예시 호스트라 돌리지 않았다.
