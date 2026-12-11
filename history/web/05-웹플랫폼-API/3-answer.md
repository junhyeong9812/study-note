# history/web/05-웹플랫폼-API — 정답

## 정답

### 1. 브라우저 밖의 바이너리, 그래서 표준 기능으로

- 2000년대 중반까지 동영상 · 게임 · 애니메이션 같은 "리치한 웹 경험"은 대부분 플러그인이 담당했고, 플러그인은 강력했다.
- 그러나 플러그인은 브라우저 외부의 바이너리라 보안 구멍 · 크래시 · 배터리 소모 · 모바일 미지원이라는 약점을 안고 있었다 — 모바일 쪽은 특히 2007년 iPhone의 Flash 거부가 드러냈다.
- 2004년 결성된 WHATWG(Apple · Mozilla · Opera)는 "플러그인이 하던 일을 브라우저의 표준 기능으로 끌어들인다"는 방향으로 HTML5를 추진했다.
- 근거: 「시대적 배경 — 문서에서 애플리케이션으로」

### 2. W3C의 DOM 권고, 그리고 표준이 채운 추상화의 자리

- `document.all`(IE) ↔ `document.layers`(Netscape)의 분열을 끝내려고, W3C는 1998년 10월 1일 DOM Level 1을 권고로 발표했다 — 문서를 객체 트리로 표현해 스크립트가 읽고 바꾸게 하는 언어 중립 · 플랫폼 중립 인터페이스다.
- 2000년의 DOM Level 2는 IE의 `attachEvent`와 분열돼 있던 이벤트 모델을 표준(`addEventListener`)으로 통일했고, 지금은 WHATWG의 DOM Living Standard가 단일 출처다.
- 표준 DOM 이전의 크로스 브라우저 분열은 jQuery(2006) 같은 라이브러리가 추상화로 메웠는데, DOM · 이벤트 모델이 표준화되고 `querySelector`(Selectors API, 2008년경)가 들어오면서 그 존재 이유가 점차 옅어졌다.
- 근거: 「1. DOM 표준화 — 스크립트가 문서를 조작하는 공통 인터페이스」

### 3. 개념은 같고 API가 현대화됐다

- fetch는 AJAX의 개념 — 페이지 전체를 다시 받지 않고 서버와 데이터만 주고받기 — 을 바꾼 것이 아니다. AJAX의 개념은 같고 API가 현대화된 것이다.
- XMLHttpRequest는 콜백 · `readyState` · 이벤트가 뒤엉켜 쓰기 불편했다 — `readyState === 4`(끝났나)와 `status === 200`(성공인가)을 사람이 손으로 갈라 줘야 했다.
- 2015년 WHATWG Fetch Standard의 `fetch()`는 Promise를 반환해 `async/await`와 자연스럽게 맞물리고, 요청 · 응답 · 헤더 · CORS · 캐시를 `Request`/`Response`/`Headers` 객체로 일급화했다.
- 근거: 「2. AJAX — 페이지를 새로고침하지 않는 비동기 통신」

### 4. 낡은 OpenGL ES 모델에서 GPU 컴퓨팅 플랫폼으로

- WebGL은 OpenGL ES 2.0을 JavaScript에 바인딩한 저수준 API였고, 내부적으로 노후한 OpenGL ES 모델에 묶여 있었다.
- 그래서 GPU 범용 연산(GPGPU)을 일급으로 지원하지 못했다.
- WebGPU는 Vulkan/Direct3D 12/Metal 같은 현대 그래픽 API에 대응하며, 컴퓨트 셰이더로 GPU를 그래픽뿐 아니라 머신러닝 · 물리 시뮬레이션 같은 범용 병렬 계산에 쓰게 한다 — 브라우저가 GPU 컴퓨팅 플랫폼이 된 것이다.
- 근거: 「3. 멀티미디어 — 플러그인 없이 그리고, 재생하고, 계산한다」

### 5. 묻고 답하는 길 대신 열어 두는 길

- AJAX · 폴링은 "클라이언트가 묻고 서버가 답하는" 단방향 모델이라, 서버가 먼저 푸시해야 하는 시세 같은 경우엔 잦은 폴링으로 낭비가 컸다 — 대부분의 답은 "없어요"다.
- WebSocket은 HTTP 핸드셰이크로 시작해 프로토콜을 업그레이드하는 방식이다.
- 그 뒤로는 단일 TCP 연결 위에서 양방향 · 전이중 통신을 제공한다 — 클라이언트가 묻지 않아도 서버가 생기는 대로 먼저 보낸다.
- 근거: 「4. 통신 — 서버가 먼저 말하고, 브라우저끼리 직접 연결한다」

### 6. 새 기술이 아니라 세 가지의 조합에 붙인 이름

- PWA는 별도 신기술이 아니라 Service Worker + Web App Manifest + HTTPS의 조합에 붙인 이름이다 — 2015년 6월 15일 Alex Russell과 Frances Berriman이 이 부류를 그렇게 명명했다.
- Service Worker는 페이지와 분리된 백그라운드 스크립트로, 페이지의 네트워크 요청을 가로채 캐시에서 응답할 수 있다 — 오프라인 동작의 핵심이다(백그라운드 동기화 · 푸시 알림도 처리).
- Web App Manifest는 앱 이름 · 아이콘 · 시작 URL · 표시 모드를 담은 JSON이다 — Service Worker와 결합하면 웹사이트를 홈 화면에 설치하고 전체화면 독립 앱처럼 실행할 수 있다.
- HTTPS는 PWA의 핵심 속성 가운데 "신뢰 가능"을 맡는다.
- 근거: 「5. 오프라인·앱화 — 네트워크가 끊겨도, 홈 화면에서 실행된다」

### 7. Shadow DOM의 격리, 그리고 v0→v1의 협상

- Web Components는 Custom Elements · Shadow DOM · HTML Templates 세 표준의 묶음이다.
- 그 가운데 Shadow DOM이 컴포넌트 내부 DOM · 스타일을 외부와 격리(캡슐화)해 전역 CSS 충돌을 차단한다 — 페이지의 `p { color:red }`가 벽에 막혀 컴포넌트 안으로 들어가지 않는다.
- 2011년 Alex Russell이 처음 제안했지만, 브라우저 구현은 표준 협상(v0→v1)으로 시간이 걸려 Chrome · Safari에 2016년경(v1), Firefox에 2018년, Edge에는 Chromium 전환(2020) 이후 들어왔다.
- 근거: 「6. 컴포넌트 — 캡슐화된 재사용 UI를 브라우저 표준으로」

### 8. 이식 가능한 바이너리, 그리고 다언어 실행 플랫폼

- JavaScript는 유연하지만 게임 엔진 · 영상 인코딩 · CAD · 암호화처럼 연산이 무거운 작업엔 한계가 있었다.
- WebAssembly는 브라우저가 실행하는 이식 가능한 저수준 바이너리 명령 형식이다 — C/C++/Rust 등으로 컴파일한 코드를 거의 네이티브에 가까운 속도로 돌리며, JavaScript와 같은 샌드박스 · 같은 메모리 모델 안에서 상호 운용한다.
- 원문은 이것을 브라우저가 JavaScript 전용 런타임에서 다언어 실행 플랫폼이 된 분기점이라 부른다.
- 근거: 「7. 네이티브 코드와 디바이스 — WebAssembly, 그리고 하드웨어 접근」

### 9. 허용 버튼 앞에 보안 컨텍스트가 있다

- 카메라 요청에는 관문이 둘이다 — 먼저 HTTPS인가(보안 컨텍스트)를 보고, 아니면 거부한다. 그다음에 사용자가 허용했는가를 본다.
- `http://`로 열린 페이지에서는 카메라나 Service Worker가 아예 동작하지 않는다 — 허용 버튼까지 가기 전에 막힌다.
- 이 API들의 공통 설계 원칙은 "강력함은 명시적 사용자 동의와 보안 컨텍스트(HTTPS) 뒤에"다 — 네이티브급 권한을 열되, 출처별 권한 · 사용자 제스처 요구 · 보안 출처 제한으로 남용을 막는다.
- 근거: 「7. 네이티브 코드와 디바이스 — WebAssembly, 그리고 하드웨어 접근」

### 10. 한 회사의 사내 기술과 네 브라우저의 합의

- XMLHttpRequest의 기원은 Microsoft다 — Outlook Web Access 팀이 만든 백그라운드 HTTP 요청 객체가 1999년 3월 IE5에 ActiveX 객체 `Microsoft.XMLHTTP`로 탑재됐다.
- Mozilla가 2002년 네이티브 `XMLHttpRequest`로 이식했고 Safari · Opera가 뒤따랐으며, W3C는 2006년부터 `XMLHttpRequest`를 표준화하기 시작했다 — 한 회사의 사내 기술이 우연히 표준이 된 길이다.
- WebAssembly는 asm.js(2013, Mozilla)와 Google PNaCl의 경험을 모아, 4개 브라우저(Chrome · Edge · Firefox · WebKit)가 2017년 3월 MVP 설계 합의에 도달했고, 그달에 Firefox 52 · Chrome 57이, 이후 Safari 11 · Edge 16이 기본 탑재했다.
- 원문은 이 WebAssembly의 "4개 브라우저 동시 합의"(2017)를 WebGPU의 6년 합의 설계와 함께 다자 모델의 성숙을 상징하는 사례로 든다.
- 근거: 「2. AJAX — 페이지를 새로고침하지 않는 비동기 통신」 · 「7. 네이티브 코드와 디바이스 — WebAssembly, 그리고 하드웨어 접근」 · 「표준을 누가 만드는가 — 단일 벤더에서 다자 모델로」
