# cs/web-platform — 학습 글 검증 기록

- 무엇을: `cs/web-platform/` 의 주제를 다섯씩 묶어, 주제마다 `2-summary.md` · `1-question.md` · `3-answer.md` 를 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 01 ~ 05 에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(Chromium 설계 문서와 소스 · WHATWG HTML/DOM/Fetch 표준 · W3C/WICG 명세 · web.dev · MDN 원문 · RFC)를 `curl` 로 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 글의 실험(headless Chrome 151 · Playwright · jsdom)은 다시 돌리지 않았고, 출력과 그 아래 "관찰" 줄의 수 · 산수만 대조했다.
- 지킨 것: 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록은 그대로다. 질문의 글은 한 곳도 고치지 않았다. 구조는 고치지 않고 제안으로 남겼다.

## 묶음 01 (01 ~ 05) — 기준 `a6b11ef7`

검사: `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL(WARN 290 그대로). 검사기 테스트 335 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

### 01-browser-architecture

본 것: `2-summary.md` 245줄 · `1-question.md` 18줄 · `3-answer.md` 82줄(345줄).

대조한 출처: Chromium "Multi-process Architecture" · "Site Isolation" · Chrome for Developers "RenderingNG architecture" · "Inside look at modern web browser (part 4)" · MDN `Cross-Origin-Opener-Policy`(mdn/content 원문) · Chromium 소스 `net/base/registry_controlled_domains/registry_controlled_domain.cc` · `services/network/public/cpp/orb/orb_api.h`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:28 · 99 · 237, `3-answer.md` 1번 · 6번 | 사실 | "하위 리소스(이미지·스크립트)는 그 렌더러로 들어온다(Site Isolation 문서, Limitations)" → 근거 절을 "Recommendations for Web Developers"(CORB 최선 노력은 Limitations 그대로)로 | <https://www.chromium.org/Home/chromium-security/site-isolation/> — Limitations 절에는 "Sites vs Origins" · "Filtering cross-site data: … CORB is a best effort approach" · "Unavailable in some settings" 셋만 있다. 이미지·스크립트 대목은 Recommendations 절의 "other resources which any site is allowed to request (e.g., images, scripts, etc.)" | 고침 |
| `2-summary.md`:159 | 질문정답 | "호스트를 뒤집어 넣어 가장 긴 공개 접미사를 찾는다" → "도메인은 오른쪽 라벨이 상위라(`kr` → `co` → `example`), 호스트를 뒤집어 넣으면 루트에서부터 따라가며 … 한 번의 순회로 찾을 수 있다" | 질문 7 이 "왜 뒤집어 조회하나"를 묻는데 까닭이 정답에만 있었다. 소스의 `LookupSuffixInReversedSet` · `effective_tld_names-reversed-inc.cc` 로 뒤집어 조회함을 확인. 처음에는 "뒤집어 넣어야 … 찾을 수 있다"로 고쳤으나, 뒤집지 않고 접미사마다 따로 조회해도 찾을 수는 있어 정답 7번과 같은 말("한 번의 순회로")로 좁혔다 | 고침 |
| `2-summary.md`:99 | 이해 | "CORB(현재 ORB)도 최선 노력 방식이다" → "막을 수 있는 만큼만 막는 최선 노력(best effort) 방식이다" | 풀이 없이 나온 직역 낱말. 원문 "a best effort approach that tries to protect as much sensitive content as possible" | 고침 |
| `2-summary.md`:210 | 이해 | "탭 간 동기화(같은 사이트 탭 둘)가 한쪽이 무거울 때 다른 쪽까지 느려진다고 가정하고 …" → "같은 사이트 탭 둘을 동기화하면서, 한쪽이 무거우면 다른 쪽까지 느려진다고 가정하고 …" | 주어와 서술어가 맞지 않던 문장 | 고침 |
| `2-summary.md`:101 ~ 102 | 낡음(제안) | 연혁에 "Chrome 92: Android 에서 서드파티 로그인(OAuth) 사이트와 COOP 헤더를 쓰는 사이트까지 격리, 확장 프로그램끼리도 격리"를 한 줄 덧붙이는 안 | 같은 문서 Current Status: "In Chrome 92, this expanded to include sites that use third-party login providers (e.g., OAuth) and sites that adopt Cross-Origin-Opener-Policy headers." 지금 글이 틀린 것은 아니다("부터") | 제안 |

문장 다듬기: 2줄 — "재현이 기기·Chrome 판마다 다르다" → "… Chrome 버전마다 다르다" · "저사양 기기 탭이 OS에 의해 정리되는지 RUM으로 관찰한다" → "저사양 기기에서 OS가 탭을 정리하는지 RUM(실사용자 측정)으로 관찰한다".

맞다고 확인한 것(고치지 않음): 설계 문서의 인용 넷 · 메모리 10 ~ 13% · Chrome 67/77 · Android 2GB · 사이트의 정의와 `document.domain` 까닭 · RenderingNG 의 프로세스 배정 문장 · non-fast scrollable region · COOP 표(`same-origin` 끼리 같은 출처일 때만 같은 그룹) · DAFSA(`kDafsa`).

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 02-rendering-pipeline

본 것: `2-summary.md` 273줄 · `1-question.md` 18줄 · `3-answer.md` 93줄(384줄).

대조한 출처: web.dev "Rendering performance" · "Stick to compositor-only properties and manage layer count" · CSS Will Change Level 1(편집자 초안) · WHATWG HTML(semantics · webappapis · parsing) · "RenderingNG architecture" · Blink `style-calculation.md` · `selector_checker.cc` · `selector_filter.h` · `element_rule_collector.cc`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:120, `3-answer.md` 4번 | 사실 | "4× 스로틀에서 약 4~5배로 늘었다" → "4배 안팎으로 늘었다(교차 코드의 범위를 끝끼리 견주면 약 3.7~4.3배, 아래 재실행은 약 4.6~4.9배)" | 글의 실험 출력으로 다시 계산: 함수 실행 532.6/145.7 = 3.66 · 767.3/180.5 = 4.25, `LayoutDuration` 503.7/136.3 = 3.70 · 682.9/161.3 = 4.23. 재실행은 함수 579.2/124.2 = 4.66 · 914.9/185.8 = 4.92, `LayoutDuration` 533.9/116.5 = 4.58 · 798.8/171.2 = 4.67(처음에는 함수만 세어 4.7~4.9배로 적었던 것을 바로잡음). 첫 출력만으로는 5배에 닿지 않는다 | 고침 |
| `2-summary.md`:206 | 구조 | 장애 1 의 제목 "읽기·쓰기 교대 → layout thrashing 강제 동기 레이아웃"은 낱말 둘이 이음 없이 붙어 있다 — "읽기·쓰기 교대 → 강제 동기 레이아웃 반복(layout thrashing)" 꼴로 | 제목은 학습 기록의 자리라 고치지 않는다 | 제안 |

문장 다듬기: 3줄(+ 위 사실 고침과 같은 줄의 "시간은 판마다 흔들렸고" → "시간은 실행마다 달랐고") — "시간 값은 흔들릴 수 있다" → "시간 값은 실행마다 달라질 수 있다" · "…는 [13 …]이 본문이다" → "…는 [13 …]에서 자세히 다룬다" · "판에 따라 이름이 다르다" → "Lighthouse 버전에 따라 이름이 다르다".

맞다고 확인한 것: 픽셀 파이프라인 다섯 칸과 세 경로 · RenderingNG 12단계의 이름 · "only two properties … transforms and opacity" · 레이어 비용 문장(메모리 · CPU↔GPU 대역폭) · Will Change §1.2(미리 걸기 · 끝나면 떼기) · §2("might avoid doing that when there are too many elements") · script-blocking style sheet 의 조건 · HTML 13.2.5 Tokenization / 13.2.6 Tree construction · 8.1.7.3 의 "Recalculate styles and update layout" · `p.cname` → `ClassRules["cname"]` · `MatchSelector` 의 실패 단위 · SelectorFilter("essentially a Bloom filter with only one hash function") · 레이어 면적과 1.6MB 어림의 산수.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 3 · 구조 제안 1 · 확인하지 못함 0.

### 03-event-loop

본 것: `2-summary.md` 239줄 · `1-question.md` 19줄 · `3-answer.md` 86줄(344줄).

대조한 출처: WHATWG HTML 8.1.7 Event loops(webappapis) · Timers · Long Tasks API · Event Timing(편집자 초안) · Prioritized Task Scheduling(WICG) · web.dev "Interaction to Next Paint (INP)".

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:233 | 낡음 | "W3C Long Tasks API … <https://w3c.github.io/longtasks/>" → "Long Tasks API(WICG 초안 — 옛 주소는 이 주소로 넘어온다) … <https://wicg.github.io/longtasks/>", 처리 단계의 문장도 함께 적음 | 옛 주소는 "Moved to https://wicg.github.io/longtasks/" 한 장만 돌려준다. 새 문서의 머리는 "Draft Community Group Report, 23 November 2026 … published by the Web Platform Incubator Community Group. It is not a W3C Standard nor is it on the W3C Standards Track." 본문의 두 문장("whose duration exceeds 50ms" · "less than the long tasks threshold of 50 ms, abort these steps")은 그대로 | 고침 |
| `3-answer.md` 5번 | 사실 | "`duration`은 … 8ms 단위로 제공한다(고해상도 타이머로 악용되는 것을 막기 위해)" → "8ms 단위로 반올림해 제공한다(120Hz 화면의 응답성은 잴 수 있게 하면서, 더 잘게 쪼갠 표시 시각이 `duration`으로 드러나지 않게 하려는 것)" | <https://w3c.github.io/event-timing/> — "The duration attribute additionally has an 8 millisecond granularity (computed by rounding to the nearest 8ms), which allows measuring responsiveness even on 120Hz displays while avoiding exposing finer-grained presentation timing through duration alone" | 고침 |
| `3-answer.md` 2번 | 질문정답 | 그림의 "③ (병렬) 렌더링 기회" → "※ (병렬) 렌더링 기회" | 정리 글 1절의 그림에서 ③ 은 "긴 태스크 보고 · 유휴 기간"이고 렌더링은 번호 없는 병렬 단계다. 정답의 ③ 이 다른 것을 가리켰다 | 고침 |
| `2-summary.md`:52 | 구조 | "(2026-10 판 확인)" 같은 확인 시점은 본문보다 `metadata.md` 의 「확인」 칸에 두는 안 | 12-23 에 같은 절(8.1.7.3)의 문장들이 그대로임을 확인했다. `metadata.md` 는 이 작업의 범위 밖 | 제안 |

문장 다듬기: 1줄 — "수치는 판마다 다르다" → "수치는 브라우저·버전마다 다르다".

맞다고 확인한 것: 처리 모델의 차례(태스크 → 체크포인트 → 긴 태스크 보고 → 유휴 기간, 렌더링은 병렬로 렌더링 태스크 소스에) · "Task queues are sets, not queues" · "The microtask queue is not a task queue" · 렌더링 업데이트 안의 차례(resize → scroll → 미디어 쿼리 → 애니메이션 → 전체화면 → rAF → 스타일·레이아웃(ResizeObserver 루프)) · Filter non-renderable documents · Unnecessary rendering · 유휴 마감 50ms 와 60Hz 16.67ms 주석 · 타이머 중첩 5 초과 4ms · map of active timers(ordered map) · run steps after a timeout 의 기다림 규칙 · 체크포인트의 재진입 플래그와 뒤처리 셋 · Event Timing 의 104ms · 16ms · INP 200/500ms · p75 · `scheduler.postTask` 우선순위 셋.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 04-dom-and-event-model

본 것: `2-summary.md` 335줄 · `1-question.md` 19줄 · `3-answer.md` 124줄(478줄).

대조한 출처: WHATWG DOM 표준(1.1 · 2.2 · 2.7 · 2.9 · 4.2) · React 블로그 "React v17.0" · Blink `third_party/blink/renderer/core/dom/events/event_target.cc`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:192 | 이해 | "환경: 위와 같음." → "환경: 「실험: 실제 클릭의 전파 순서」와 같음(headless Chrome 151 — 바로 위 jsdom 실험과 다르다)." | 바로 위 실험은 jsdom(vitest)인데 이 실험은 CDP `Performance.getMetrics` 를 쓰고 라벨도 headless Chrome 151 이다. 가리킴말이 뒤에 끼어든 실험 때문에 어긋났다 | 고침 |
| `2-summary.md`:234 | 이해 | "깊이 d에 대해 O(d)마다 선택자 매칭." → "자기 자신에서 시작해 조상을 하나씩 올라가며 선택자를 맞춰 본다. 깊이가 d면 선택자 매칭을 O(d)번 한다." | "O(d)마다"가 뜻이 통하지 않았다 | 고침 |
| `2-summary.md`:287 | 이해 | "정말 막아야 하는 리스너는 캡처 단계의 상위 리스너가 먼저 처리하게 설계한다." → "정말 전파를 막아야 하면, 그 이벤트를 꼭 받아야 하는 상위 리스너를 캡처 단계에 달아 먼저 처리하게 설계한다." | 무엇을 막고 누가 먼저 받는지가 한 문장에 뒤섞여 있었다. 4절("버블하지 않는 이벤트도 조상의 캡처 리스너로는 받을 수 있다")과 같은 뜻으로 풀었다 | 고침 |
| `2-summary.md`:163 ~ 190 | 구조 | jsdom 실험("같은 클릭은 같은 객체")을 Chrome 실험 둘의 뒤로 옮기거나, 실험마다 환경을 다시 적는 안 | 환경이 다른 실험이 사이에 끼어 "위와 같음"이 두 번 이어진다(192 · 218줄) | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것: 절 번호(1.1 Trees · 2.2 Event · 2.7 EventTarget · 2.9 Dispatching events · 4.2 Node tree) · "tree order is preorder, depth-first traversal" · 경로 역순 캡처와 정순 버블 · "If event's bubbles attribute is false, then continue" · 리스너 목록 복제 · stop propagation flag 로 invoke 가 바로 돌아옴 · canceled flag 의 조건(in passive listener flag) · default passive value 의 이벤트 넷 · React 17 인용 · Chrome 위반 메시지의 글자(`event_target.cc`) · 누수 실험의 산수(300 × 53 = 15,900).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 05-fetch-from-browser

본 것: `2-summary.md` 320줄 · `1-question.md` 19줄 · `3-answer.md` 88줄(427줄).

대조한 출처: WHATWG Fetch 표준(§2.2.1 ~ 2.2.5 · 3.3.5 · 4.1 · 4.8 ~ 4.10 · 5.4 · 5.6) · MDN `Access-Control-Max-Age` · `AbortSignal.timeout()`(mdn/content 원문) · RFC 6265 §8.5 · Requests 문서(quickstart) · Go `net/http` `client.go`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:13 | 사실 | 대비 그림의 서버 쪽 "타임아웃은 라이브러리 기본값이 있다" → "타임아웃 기본값은 라이브러리마다 다르다 (없는 것도 있다)" | 기본값이 없는 널리 쓰이는 클라이언트가 있다. Requests 문서: "Nearly all production code should use this parameter in nearly all requests. Failure to do so can cause your program to hang indefinitely" · Go `net/http` `Client.Timeout`: "A Timeout of zero means no timeout." | 고침 |
| `2-summary.md`:188 | 이해 | "`catch`가 받은 메시지는 셋 다 `Failed to fetch`로 같다. 원인(연결 실패인지 CORS인지)은 …" → "CORS 헤더가 없는 세 경우와 연결 거부(없는 포트), `include` + `ACAO: *`까지 모두 `Failed to fetch`로 같다. …" | 출력에서 `Failed to fetch` 는 CORS 헤더가 없는 셋 + 없는 포트 하나 + `include` 와 `ACAO: *` 하나로 다섯이다. "셋"만 세면 뒤 문장의 "연결 실패인지 CORS인지"와 맞물리지 않는다 | 고침 |
| `3-answer.md` 6번 | 질문정답 | "요청은 이미 서버에 갔고, 서버는 계속 처리했다." → "요청은 이미 서버에 닿았고, 클라이언트가 끊어도 서버 처리가 되돌려지지는 않는다(서버가 그 뒤 끝까지 처리했는지는 이 실험이 따로 재지 않았다)." | 정리 글의 실험이 보인 것은 서버 로그에 요청이 남았다는 것까지다("서버 로그에는 요청이 남았다" · "중단은 … 서버 처리를 되돌리지 않는다"). 정답이 실험보다 넓게 말했다 | 고침 |
| `2-summary.md`:314 | 구조 | 근거 목록의 "keepalive 본문 합계 64KiB 제한"은 본문 어디에도 쓰이지 않고 절 번호도 없다 — 빼거나, 쓰는 자리(web-api/34)를 가리키는 안 | 표준에는 있다(HTTP-network-or-cache fetch: "greater than 64 kibibytes, then return a network error") — 틀린 것은 아니고 자리가 없다 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것: 절 번호 전부(지금의 표준에 4.2 Override fetch 가 있지만 4.8 ~ 4.10 은 글과 같다) · ok status 200 ~ 299 · CORS-safelisted method · 128바이트 · credentials 기본 "same-origin" 인용 · use-CORS-preflight 와 ReadableStream · "If max-age is failure or null, then set max-age to 5" · 상한과 캐시 없는 구현의 허용 · 캐시 키(네트워크 분할 키 · 출처 · URL · credentials · 메서드/헤더 이름) · CORS check(`include` 가 아니면 `*` 통과) · integrity 는 본문을 다 읽은 뒤 넘김 · 연결 단계의 "retry in case of a timeout" · MDN 의 2시간/24시간/5초 · `TimeoutError` 와 활성 시간(bfcache) · RFC 6265 §8.5 "Cookies do not provide isolation by port"(RFC 6265 는 12-23 에도 폐기되지 않았다).

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합

- 본 줄 수 1,978. 고침: 사실 4 · 질문정답 3 · 낡음 1 · 이해 6 · 문장 6. 제안 5. 확인하지 못함 0. 질문의 글을 고친 곳 0.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수 9 · 9 · 9 · 10 · 10 과 정답 제목 수가 앞뒤로 같다 · `cs/web-platform` 의 파일 목록이 `origin/main` 과 같다.
- 다시 돌리지 못한 것: 글의 실험 전부(Playwright · headless Chrome 151 · jsdom 은 이 PC 에 갖추지 않았다). 출력과 관찰 줄의 산수만 대조했다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 표준의 절 번호와 인용이 대체로 정확하다. 틀림은 **글 자신의 실험 출력과 그 아래 관찰 줄 사이**(배수 · "셋 다" 같은 수)와 **근거의 절 이름**(같은 문서의 다른 절)에서 나왔다 — 출력의 수로 관찰 줄을 다시 계산해 본다.
- 실험이 나중에 끼어든 자리에서 "환경: 위와 같음"이 다른 환경을 가리킨다(04). 실험 절마다 바로 위 실험의 환경을 확인한다.
- "판"(버전의 뜻) · "흔들리다"(실행마다 달라진다는 뜻)가 주제마다 한두 곳 남아 있다. `w3c.github.io/longtasks` 는 `wicg.github.io/longtasks` 로 옮겨졌다 — 08 · 16 에서 같은 주소를 쓰는지 본다.

## 묶음 02 (06 ~ 10) — 기준 `09094c97`(가지의 앞 묶음 끝) · `origin/main` 은 `a6b11ef7`

검사: `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL(WARN 290 그대로). 검사기 테스트 335 · sync 테스트 35 통과, 생성 문서 `--check` 통과. 이 다섯 주제에도 `4-study.md` 는 없다. 글의 실험(headless Chrome 151 · Playwright · esbuild · React 19.2.8)은 다시 돌리지 않았고, 출력과 관찰 줄의 수 · 산수만 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

### 06-browser-storage

본 것: `2-summary.md` 302줄 · `1-question.md` 19줄 · `3-answer.md` 80줄(401줄).

대조한 출처: WHATWG Storage 표준(§7 · §7.1) · W3C IndexedDB(키 비교 · §5.10) · MDN "Storage quotas and eviction criteria"(mdn/content 원문과 마지막 커밋 날짜) · WebKit 블로그(2020-03-24) · Chromium 소스 `storage_area.mojom` · `storage_area_map.cc` · Chrome for Developers "Storage Buckets" · "Storage partitioning" · blink-dev 공지(2026-04-25) · Chrome Platform Status 항목 5161589557821440 · RFC 6265 §6.1.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:103 · 296, `3-answer.md` 10번 | 낡음 | "blink-dev 공지(2026-04-25): 148 DevTrial, 150 출시" → "공지의 계획은 148 DevTrial, 150 출시였고 … 그 뒤 일정이 밀려 Chrome Platform Status(2026-08-17 갱신)는 DevTrial 149, 출시 156으로 적는다", 근거 목록에 그 항목의 주소를 덧붙임 | 공지 원문: "Estimated milestones Shipping on desktop 150 DevTrial on desktop 148". <https://chromestatus.com/feature/5161589557821440> 의 API 응답(갱신 2026-08-17): DevTrial 단계 `desktop_first` 149, 출시 단계 `desktop_first` 156 · `browsers.chrome.desktop` 156. 글의 실험(Chrome 151 디스크 프로필에 `*.indexeddb.leveldb`)과도 맞는다. 덧붙여 바로잡음: 156 의 안정판 날짜(2026-10-20)가 이미 지나 "출시 156"만 적으면 나온 것으로 읽힌다 — 안정판 159.0.8154.112 의 `content_features.cc` 에서 `kIdbSqliteOnDiskRollout` 이 `FEATURE_DISABLED_BY_DEFAULT` 임을 적고, 실제 적용 범위는 확인하지 못했다고 밝혔다. 사이에 문장이 끼어 가리키는 것이 흐려진 "그 앞 단계에서"는 "디스크에 앞서"로 바꿨다 | 고침 |
| `2-summary.md`:111 | 이해 | `Secure` 풀이 줄 끝에 이어 붙어 있던 `SameSite` 풀이를 따로의 줄로 나누고 "교차 사이트 요청에 실을지" → "교차 사이트 요청에 쿠키를 실을지 정한다" | 용어 둘이 한 줄에 붙어 `SameSite` 가 `Secure` 풀이의 일부처럼 읽혔다(용어는 나온 자리 아래에서 하나씩 푼다 — `cs/README.md`) | 고침 |

문장 다듬기: 1줄 — "`secure.js`(판정 때 추가)" → "`secure.js`(나중에 덧붙인 확인)".

맞다고 확인한 것(고치지 않음): `kPerStorageAreaQuota = 10485760` · `QuotaForString` = 길이 × `sizeof(UChar)` · 키 비교의 타입 차례(array > binary > string > date > number) · §5.10 "Firing an error event"(`canceled flag` 가 false 면 abort) · Storage §7.1 "least impacts the user" 와 버킷을 통째로 지움("cleared in its entirety") · MDN 의 60% · 10%/10 GiB · 50%/8 TiB · macOS 14/iOS 17 · LRU · Firefox 만 묻는다는 것 · Safari 7일과 서버 쿠키 제외 · MDN 글의 마지막 갱신 2026-01-05 · WebKit 의 저장소 목록과 홈 화면 웹 앱의 따로 세기 · Storage Buckets 는 Chromium 122 · 저장소 분할은 Chrome 115 · RFC 6265 §6.1 의 4096 · 50 · 3000 · 실험 출력의 산수(4Mi + 1020Ki ≈ 5Mi 문자 · 42~54ms 는 16.7ms 의 2.5~3.2배).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 07-service-workers-and-offline

본 것: `2-summary.md` 261줄 · `1-question.md` 19줄 · `3-answer.md` 90줄(370줄).

대조한 출처: W3C Service Workers(§2.1 · §2.3 · Update · importScripts · Try Activate · §6.1) · web.dev "The service worker lifecycle" · Chromium 소스 `service_worker_context.h` · `service_worker_version.cc`(main 과 66.0.3359.158).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:183 | 이해 | "(기본 `updateViaCache`가 메인 스크립트의 `max-age`를 무시하고 재검증해도, `importScripts`·모듈 의존은 다르다)" → "(기본 `updateViaCache`인 `imports`에서 메인 스크립트는 `max-age`를 무시하고 재검증하지만, `importScripts`로 가져온 스크립트는 HTTP 캐시의 `max-age`를 따른다 — web.dev)" | "다르다"가 무엇이 어떻게 다른지 말하지 않았다. web.dev: "They still respect caching headers when fetching resources loaded inside a service worker via importScripts()". 표준의 importScripts 단계도 캐시 모드를 `no-cache` 로 두는 조건이 `update via cache mode is "none"` · 강제 우회 · 등록이 stale 셋뿐이다. stale(24시간)이면 `importScripts` 도 재검증하므로 그 예외를 문장에 덧붙였다 | 고침 |
| `2-summary.md`:183 | 사실 | 처음에 위 문장에서 뺐던 "모듈 의존"을 "Chromium은 모듈의 정적 `import`도 그렇다"로 되살림 — 앞의 글이 틀리지 않았다 | 표준 Update 알고리즘의 "perform the fetch" 훅은 최상위인지 가리기 전에 `update via cache mode is not "all"` 이면 `no-cache` 를 건다 — 글대로면 모듈 의존도 재검증하는 것으로 읽힌다. Chromium 구현은 다르다: `service_worker_loader_helpers.cc` 의 `ShouldBypassCacheDueToUpdateViaCache` 는 `kImports` 에서 `is_main_script` 일 때만 참이고, `service_worker_update_checker.cc` 는 URL 이 메인 스크립트와 같을 때만 메인으로 본다. 그래서 Chromium 으로 좁혀 적었다 | 고침 |

문장 다듬기: 3줄 — "Chromium 66판도 1초였다" → "Chromium 66 버전도 1초였다" · "66판 비교" → "66 버전 비교" · "무조건 `skipWaiting`은 옛 페이지가 새 워커의 캐시(옛 청크가 지워진)로 요청하는 혼합 상태를 만들 수 있다" → "묻지 않고 무조건 `skipWaiting`을 하면, 옛 페이지가 옛 청크가 이미 지워진 새 워커의 캐시에 요청하는 혼합 상태가 생길 수 있다".

맞다고 확인한 것: 상태 값 여섯(§2.1) · `updateViaCache` 의 처음 값 `imports` 와 stale 86400초(§2.3) · 메인 스크립트의 `no-cache` 조건 · Try Activate 의 두 조건(활성 워커 없음 / 처리 중 이벤트 없음 + (클라이언트 없음 또는 skip waiting)) · §6.1 Secure Context · 갱신의 세 계기와 24시간 · 바이트 비교 · "clients overlap during a refresh" · `kUpdateDelay = base::Milliseconds(1000)` 과 타이머 `Reset()` · 66 버전의 `FromSeconds(1)` · 실험 출력과 관찰 줄(0.5초 안 0회 · 3.5초 안 1회 · 8 → 9 의 한 박자 늦음).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 3 · 구조 제안 0 · 확인하지 못함 0.

### 08-web-performance-vitals

본 것: `2-summary.md` 355줄 · `1-question.md` 19줄 · `3-answer.md` 82줄(456줄).

대조한 출처: web.dev "Web Vitals" · "LCP" · "Optimize LCP" · "INP" · "CLS" · "Why lab and field data can be different" · "TBT" · Chrome for Developers "Measuring soft navigations" · "CrUX methodology" · Lighthouse "Performance scoring" · `docs/throttling.md` · Layout Instability(WICG) · `web-vitals` 6.2.2 npm 꾸러미의 소스와 README.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:313 · 344 | 낡음 | "CrUX 반영 방식은 아직 정해지지 않았다" · "CrUX 반영 미정" → "CrUX에는 소프트 내비게이션 지표가 실험 지표로 들어갔고, 2027년 5월에 정식 지표로 올릴 계획이다" | <https://developer.chrome.com/docs/web-platform/soft-navigations> — "We have launched experimental versions of the Core Web Vitals metrics in CrUX. … We plan to graduate these experimental metrics to stable metrics in May 2027." | 고침 |
| `2-summary.md`:349 | 사실 | "W3C Layout Instability https://wicg.github.io/layout-instability/" → "Layout Instability(WICG 초안 — W3C 표준 트랙 문서가 아니다) … — §2.4 Input Exclusion(제외할 입력)·§5.1(최근 입력 500ms)" | 문서의 머리: "Draft Community Group Report, 8 November 2026 … It is not a W3C Standard nor is it on the W3C Standards Track." 본문 4절이 가리키는 "Input Exclusion" 은 이 문서의 §2.4 다. 500ms 는 §2.4 가 아니라 §5.1 "Report the layout shift"("less than 500 milliseconds in the past")에 있어 자리를 나눠 적었다 | 고침 |
| `2-summary.md`:147 · 354 ~ 355 | 구조 | 코드 주석과 실험 목록의 `scratchpad/wp/08/…` 는 저장소에 없는 자리다 — 지우거나 "저장소에 싣지 않았다"로 바꾸는 안(10번의 `wp/10/e10/` 도 같다) | 읽는 사람이 열 수 없는 경로다. 실험 목록의 꼴을 바꾸는 일이라 고치지 않았다 | 제안 |

문장 다듬기: 1줄 — "개발자 PC 무스로틀이면 빠른 쪽으로, Lighthouse 기본 모바일(…)이어도 실제 사용자 분포 전체는 대표하지 못한다" → "개발자 PC에서 스로틀 없이 재면 빠른 쪽으로 치우치고, Lighthouse 기본 모바일(…)로 재도 실제 사용자 분포 전체를 대표하지는 못한다".

맞다고 확인한 것: 임계값 셋과 p75 · 모바일/데스크톱 분리 · INP 의 2023 pending · 2024 stable · LCP 후보 요소와 크기 규칙 · 제외 휴리스틱 셋 · 입력 뒤 새 항목 없음 · bfcache · 네 조각의 비중(~40% · <10% · ~40% · <10%) · INP 의 대상 입력과 "50번마다 하나 무시" · CLS 의 세션 창(1초 · 5초) · 영향 비율 × 거리 비율 · `hadRecentInput` 500ms 와 이산 입력 · CrUX 의 사용자 조건 셋과 빠지는 플랫폼 · 28일 · TBT 의 정의와 200ms · Lighthouse 10 의 가중치 · 150ms · 1.6Mbps/750Kbps · CPU 4× · "bottom 25% of 4G … top 25% of 3G" · Chrome 151 의 소프트 내비게이션 기본 켬 · `web-vitals` 의 최대 10개 · `/50` · `< 1000` · `< 5000` · `['event', 'first-input']` · `navigationURL`. 산수: 0.6169 × 0.375 = 0.2313 · 바운딩 박스면 0.2938 · 20명의 nearest-rank 로 p50 은 10번째(데스크톱) · p75 는 15번째(모바일) · p95 는 19번째(저사양) · 저사양이 6명 이상이면 p75 가 넘어감 · 상호작용 500번에서 `min(9, 10)` = 9.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 09-js-modules-and-bundling

본 것: `2-summary.md` 309줄 · `1-question.md` 19줄 · `3-answer.md` 89줄(417줄).

대조한 출처: ECMA-262(§16.2 Modules, 여러 쪽 판) · tc39/ecma262 의 커밋 기록 · WHATWG HTML(module map) · esbuild API 문서 · webpack "Tree Shaking" 가이드(원문) · webpack `lib/web/JsonpChunkLoadingRuntimeModule.js` · Vite `docs/guide/build.md` · Vite 8 발표 글(2026-03-12) · npm 의 esbuild 판 목록.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:49 · 182 · 300, `3-answer.md` 3번 | 사실 | "`[[DFSIndex]]`·`[[DFSAncestorIndex]]`로 순환(강연결 요소)을 묶어 처리한다" → "방문 순번과 `[[DFSAncestorIndex]]` 필드로 … (방문 순번을 담던 `[[DFSIndex]]` 필드는 2025-06 편집 변경으로 알고리즘 안의 지역 변수가 됐다)" | 지금의 ECMA-262 §16.2 에는 `[[DFSIndex]]` 가 한 번도 나오지 않고 `[[DFSAncestorIndex]]` 만 있다("If [[Status]] is either linking or evaluating, this is either the module's depth-first traversal index or that of an "earlier" module in the same strongly connected component" · `InnerModuleLinking ( module, stack, index )`). tc39/ecma262 의 커밋 "Editorial: Replace [[DFSIndex]] with a local variable (#3625)"(2025-06-27) | 고침 |

문장 다듬기: 1줄 — "개별 import·ESM 판 교체" → "개별 import·ESM 버전으로 교체".

맞다고 확인한 것: 없는 이름의 import 는 링크 때 `SyntaxError` · 모듈 맵의 키 = (URL, 모듈 타입) · esbuild "It currently only works with the esm output format" · esbuild 0.28.2 는 있는 판(2026-08-08) · webpack 의 `error.name = 'ChunkLoadError'` 와 `'Loading chunk ' + chunkId + ' failed.'` · `sideEffects` 의 CSS 예외와 `/*#__PURE__*/` · Vite 의 `vite:preloadError` 와 HTML `Cache-Control: no-cache` · Vite 8 의 Rolldown(2026-03-12 발표, 그 앞은 Rollup). 실험의 산수: 번들 없음 약 870ms ≈ 8 왕복 · preload 약 330ms ≈ 3 왕복 · 번들 약 225ms ≈ 2 왕복 · 서버 도착 시각(138 ~ 153ms 에 여섯, 249ms 에 entry)과 풀이가 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 10-rendering-strategies

본 것: `2-summary.md` 320줄 · `1-question.md` 18줄 · `3-answer.md` 90줄(428줄).

대조한 출처: web.dev "Rendering on the Web" · "TBT" · react.dev `hydrateRoot` · `renderToString` · `renderToPipeableStream` · React 19.2 블로그(reactjs/react.dev 원문) · React 소스 `ReactDOMFizzInstructionSetShared.js`(v19.2.0) · Google Search Central "JavaScript SEO basics" · Lighthouse "Time to Interactive" · Steam 공지 · Qwik 문서 "Resumable" · reactwg/react-18 토론 37.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:141, `3-answer.md` 3번 | 사실 | "CSR의 FCP(3.7~4.4초)는 SSR(0.63~0.75초)의 약 5배다" → "6배쯤이다(범위의 같은 끝끼리 견주면 약 5.8배, 재실행 둘에서는 약 4.8~6.1배)" · 정답 "약 5배 빠르다" → "6배쯤 빠르다(같은 끝끼리 견주면 약 5.8배)" | 글의 출력으로 다시 계산: 3652/632 = 5.78 · 4380/748 = 5.86. 재실행 3452/564 = 6.12 · 3540/744 = 4.76, 3684/612 = 6.02 · 4172/804 = 5.19. 첫 출력에서 5배에 닿으려면 범위를 엇갈려(3652/748 = 4.9) 견줘야 한다 | 고침 |
| `2-summary.md`:212 | 이해 | "한 단계짜리 피할 수 없는 차이(타임스탬프 등)는 `suppressHydrationWarning`을 쓸 수 있다" → "한 요소의 속성이나 텍스트가 피할 수 없이 다르면(타임스탬프 등) `suppressHydrationWarning`으로 경고를 끌 수 있다. 한 단계 깊이에만 적용된다" | "한 단계짜리 차이"가 뜻이 통하지 않았다. react.dev: "If a single element's attribute or text content is unavoidably different … you may silence the hydration mismatch warning" · "This only works one level deep, and is intended to be an escape hatch" | 고침 |
| `2-summary.md`:223 · 241 | 구조 | 장애 1 · 2 의 제목 끝 "(⚠ 커리큘럼)"은 읽는 사람에게 뜻이 없는 만든 이의 표시다 — 떼거나 06 ~ 09 처럼 증상 낱말("⚠ 텍스트 불일치" 꼴)로 바꾸는 안 | 제목은 학습 기록의 자리라 고치지 않았다 | 제안 |

문장 다듬기: 2줄 — 표의 머리 "예 → 쪽으로" → "예라면 고를 쪽" · "CSR을 유지하면 코드 분할(09번)과 데이터 요청을 HTML에서 미리 시작(…)한다" → "CSR을 유지한다면 코드를 분할하고(09번), 데이터 요청을 HTML에서 미리 시작한다(…)".

맞다고 확인한 것: web.dev 의 용어 정의와 2019-02-06 · 2026-01-05 · "most server-side rendering solutions serialize …" · 정적 렌더링의 TTFB · CSR 과 INP · `hydrateRoot` 의 "the same output" · 속성 차이는 고쳐진다는 보장 없음 · 불일치 원인 목록 · "will not attempt to patch mismatched text content" · `renderToString` 의 스트리밍 · 데이터 대기 미지원과 fallback · `onShellReady` · `onAllReady`(크롤러 · 정적 생성) · React 19.2 의 경계 모으기와 2.5초 · 소스의 `FALLBACK_THROTTLE_MS = 300` · `TARGET_VANITY_METRIC = 2300` 과 `requestAnimationFrame` · `setTimeout` · "not all bots can run JavaScript" · Lighthouse 10 의 TTI 제거 · Steam 공지의 문장(11:50 ~ 13:20 PST · 약 34k · 두 번째 캐시 설정) · Qwik 의 셋(리스너 · 컴포넌트 트리 · 애플리케이션 상태) · 토론 37 의 날짜 2021-06-05 · React 19.2.8 은 있는 판. 산수: FCP 와 반응 시작의 간격(SSR 2.3~3.0초 · SSG 2.4~3.2초 · 스트리밍 3.3~3.7초) · 109,251 + 87,981 = 197,232(HTML 198,212 의 나머지 980B 는 머리 · 스크립트 태그).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 02 의 합

- 본 줄 수 2,072. 고침: 사실 4 · 질문정답 0 · 낡음 2 · 이해 3 · 문장 8. 제안 2. 확인하지 못함 0. 질문의 글을 고친 곳 0.
- 불변식 1 의 기계 확인: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수 10 · 10 · 10 · 10 · 9 와 정답 제목 수가 앞뒤로 같다 · `cs/web-platform` 의 파일 목록이 `origin/main` 과 같다.
- 다시 돌리지 못한 것: 글의 실험 전부. 출력과 관찰 줄의 산수만 대조했다.

### 다음 묶음이 알아야 할 것

- 이 묶음의 틀림은 **글을 쓴 뒤(또는 쓰기 전에 이미) 바뀐 바깥 문서**에서 나왔다: 일정이 밀린 기능(Chrome Platform Status 의 지금 값과 공지 때의 값) · "아직 정해지지 않았다"던 것이 정해짐 · 명세에서 사라진 필드 이름. "~ 하는 중" · "미정" · 표준의 내부 필드 이름은 지금의 원문에서 글자로 찾아본다(`chromestatus.com/api/v0/features/<번호>` 는 JSON 으로 바로 받을 수 있다).
- 관찰 줄의 수가 출력과 어긋난 것은 이 영역에서 세 번째다(02 의 배수 · 05 의 "셋 다" · 10 의 배수). "약 N배"는 출력의 범위로 같은 끝끼리 나눠 본다.
- `wicg.github.io` 주소에 "W3C" 이름표가 붙은 근거 줄이 또 있었다(08). 16 의 Long Tasks 도 같은지 본다. 근거 목록의 `scratchpad/…` · `wp/…` 경로는 제안으로만 남겼다.

## 묶음 03 (11 ~ 15) — 기준 `8b281535`(가지의 앞 묶음 끝) · `origin/main` 은 `a6b11ef7`

검사: `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL(WARN 290 그대로). 검사기 테스트 335 · sync 테스트 35 통과, 생성 문서 `--check` 통과. 이 다섯 주제에도 `4-study.md` 는 없다. 글의 실험(headless Chrome 151 · Playwright · axe-core · sharp · subset-font)은 다시 돌리지 않았고, 출력과 관찰 줄의 수 · 산수만 대조했다. 12 의 코드 예 둘(`pickLocale` · `parseLocaleNumber`)과 복수형 표는 Node 18 로 저장소 밖에서 돌려 글과 같은 값을 봤다. 받아 둔 원문은 저장소에 싣지 않았다. 질문의 글은 한 곳도 고치지 않았다.

### 11-accessibility-basics

본 것: `2-summary.md` 331줄 · `1-question.md` 19줄 · `3-answer.md` 70줄(420줄).

대조한 출처: WebAIM Million 2026 · WCAG 2.2(권고안 2024-12-12) · WAI-ARIA 1.2(권고안 2023-06-06 — `/TR/wai-aria/` 의 최신판도 1.2) · W3C "Using ARIA" · ARIA APG "Read Me First" · Accessible Name and Description Computation 1.2 · axe-core 규칙 목록(`develop`).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:266 | 이해 | "셋 중 하나만 넣으면 반쪽이다(실험 `#rolebtn`)" → "셋 중 하나라도 빠지면 반쪽이다(실험 `#rolebtn` — 역할과 포커스만 있고 키 처리가 없다)" | 실험의 `#rolebtn` 은 `role="button"` 과 `tabindex="0"` 둘을 넣고 키 처리 하나가 빠진 요소다. "하나만 넣은" 예가 아니다 | 고침 |
| `2-summary.md`:170 | 이해 | "스크린리더는 "링크"라고 읽는데 키보드로는 갈 수 없는 상태다" → "접근성 트리에는 "링크"로 나오는데 … (스크린리더 발화는 재지 않았다)" | 같은 글이 세 곳에서 "발화는 재지 않았다"고 적는다. 실험이 본 것은 CDP 의 `role=link` 뿐이다 | 고침 |
| `3-answer.md` 9번 | 구조 | 정답의 "`closedby` 없음 = auto 면 Esc 닫기도 따라온다 · `closedby="none"` 이나 `cancel` 취소로 바꿀 수 있다"는 정리 글에서 근거 목록 한 줄에만 있다 — 장애 2 의 대처에 한 줄로 옮기는 안 | 질문 9 는 이것을 묻지 않아(빠진 것 · 고치는 법) 답에는 지장이 없다 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): WebAIM Million 2026 의 수 다섯("95.9% of home pages had detected WCAG 2 failures" · 평균 56.1 · "Missing form input labels 51%" · "Empty buttons 30.6%" · ARIA 있음 59.1 대 없음 42)과 조사 시점(2026-02) · WAVE 로 검사 · WCAG 2.2 의 수준(2.1.1 · 2.1.2 · 2.4.3 · 4.1.2 · 3.1.1 · 3.3.2 는 A, 2.4.7 · 2.4.11 · 2.5.8 은 AA) · 2.1.1 의 Note 1(손글씨) · 2.5.8 의 예외 다섯 · 4.1.1 Parsing 삭제 · Using ARIA 넷째 규칙의 글자 · APG 의 "ARIA roles do not cause browsers to provide keyboard behaviors or styling" 과 "No ARIA is better than Bad ARIA" · axe 규칙 일곱의 이름 · Tab 11번과 출력의 정지점 수(10 + BODY).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 12-internationalization-and-localization

본 것: `2-summary.md` 417줄 · `1-question.md` 19줄 · `3-answer.md` 74줄(510줄).

대조한 출처: RFC 9110(§12.5.4 · §12.5.5 · §17.13) · RFC 9111 §2 · RFC 4647(§2 · §3.4) · Unicode 블로그 "CLDR 47 Release: MessageFormat 2.0 Stable"(2025-03-13) · messageformat.unicode.org · CLDR `supplementalData.xml`(main) · MDN `Number.prototype.toLocaleString`(mdn/content 원문) · McKenzie "Falsehoods Programmers Believe About Names".

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:408 | 사실 | "MDN `Number.prototype.toLocaleString` Performance 절(formatter 재사용)" → "… 머리말(formatter 재사용 — 지금 원문에는 Performance 절이 따로 없고 설명 첫머리에 있다)" | mdn/content 의 `number/tolocalestring/index.md` 의 제목은 Syntax · Parameters · Return value · Examples … 뿐이다. 대목 "Every time `toLocaleString` is called, it has to perform a search in a big database of localization strings, which is potentially inefficient. When the method is called many times with the same arguments, it is better to create an `Intl.NumberFormat` object …"는 머리말의 둘째 문단에 있다 | 고침 |
| `2-summary.md`:288 | 이해 | "서버가 숫자를 문자열로 내려 주지 않는다." → "서버는 로캘 서식을 입힌 문자열(`1.234,50 €` 같은 것)을 내려 주지 않는다." | 사실을 말하는 문장처럼 읽혔고, 같은 글의 장애 3 대처("전송 형식은 … 점 소수점 문자열이나 최소 단위 정수")와 어긋나 보였다. 막으려는 것은 서식을 입힌 문자열이다 | 고침 |

문장 다듬기: 1줄 — "MDN은 `toLocaleString`을 반복 호출할 때마다 로캘 데이터 검색을 하므로 formatter 재사용이 효율적이라고 설명한다" → "MDN은 `toLocaleString`이 부를 때마다 로캘 데이터를 찾아야 하므로, 같은 인자로 여러 번 부를 때는 formatter를 만들어 다시 쓰는 편이 낫다고 설명한다".

맞다고 확인한 것(고치지 않음): RFC 9110 의 예(`da, en-gb;q=0.8, en;q=0.7`)와 풀이 · "this behavior cannot be relied upon" · 프라이버시 문장과 §17.13 · RFC 4647 §3 의 여러 방식 · RFC 9111 §2 의 최소 캐시 키 · RFC 4647 §2 의 대소문자 무시 · CLDR 47 의 날짜와 "advanced from Final Candidate to Stable" · MF2 예시(공백만 다르다) · 러시아어 복수형 규칙 셋 · McKenzie 의 네 문장 · 실험 5 의 복수형 표(Node 18 의 `Intl.PluralRules` 로 여섯 언어 · 열 값이 모두 같다) · 실험 4 의 `parseFloat` · `Number` 값 · `pickLocale(['de-CH','fr'])` = `de` · `pickLocale(['DE-CH'])` = `de` · `parseLocaleNumber('1.234,5','de-DE')` = 1234.5 · 빈 입력의 `RangeError` · RTL 실험의 산수(400 − 100 − 40 = 260) · 정렬 출력의 차례. `ar-SA` 의 날짜가 그레고리력으로 나온 것은 Node 18(CLDR 44)에서는 이슬람력으로 달리 나오지만, CLDR main 의 `calendarPreference territories="SA"` 가 `gregorian` 을 앞에 두어 글의 Chrome 151 출력과 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 13-critical-path-and-resource-loading

본 것: `2-summary.md` 290줄 · `1-question.md` 18줄 · `3-answer.md` 78줄(386줄).

대조한 출처: web.dev "Fetch Priority" · "Don't fight the browser preload scanner" · "Optimize LCP" · WHATWG HTML(links · semantics · urls-and-fetching) · Chromium `net/socket/client_socket_pool_manager.cc`(main).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:110 | 사실 | "1초 CSS·동기 JS는 FCP와 LCP를 둘 다 1초 넘게 민다" → "… 둘 다 1초 뒤(1072~1092ms)로 민다. 베이스라인보다 FCP는 약 1초, LCP는 약 0.8초 늦다" | 글의 출력으로 계산: FCP 는 52~92 → 1072~1092(+980~1040), LCP 는 264~272 → 1072~1092(+800~828). LCP 는 1초 넘게 늘지 않았다 | 고침 |
| `2-summary.md`:114 · 249 | 사실 | "18ms에 요청" · "실험: 18ms 요청" → "17~21ms" | 출력의 `css-bg+preload` 줄은 "이미지 요청 도착 17~21". 정답 4번도 17~21ms 로 적는다 | 고침 |
| `2-summary.md`:289 ~ 290 | 구조 | 실험 목록의 `scratchpad/wp/08/…` · 입력 사진의 호스트 경로는 저장소에 없는 자리다 — 스크립트를 `practice/` 로 옮기거나 경로를 빼는 안 | 앞 묶음과 같은 꼴(제안으로만) | 제안 |

문장 다듬기: 1줄 — "지원 판" → "지원 브라우저 버전".

맞다고 확인한 것(고치지 않음): `g_max_sockets_per_group` 의 6(kNormal) · 255(kWebSocket) · web.dev 의 "Images start at "Low" priority … boosted to "High". As of Chrome 117, the first 5 large images are set to "Medium"" · 지원 버전 102 · 132 · 17.2 · Google Flights 2.6s → 1.9s · HTML 의 "If destination is null, then return" · `blocking` 은 `stylesheet` · `expect` 에만("must only be specified on link elements that have a rel attribute containing those keywords") · "secondary HTML parser called a preload scanner" · "Never lazy-load your LCP image, as that will always lead to unnecessary resource load delay" · 실험 B 의 0.63초 → 1.55초 · 14 · 15 를 가리키는 수(1.47s → 5.4s · 37ms · 363ms)가 그 글과 같음.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 14-image-optimization

본 것: `2-summary.md` 276줄 · `1-question.md` 18줄 · `3-answer.md` 71줄(365줄).

대조한 출처: WHATWG HTML(images · rendering · urls-and-fetching)과 whatwg/html 커밋 `5955a33e3`(2026-11-05) · web.dev "Browser-level image lazy loading" · Chromium `third_party/blink/renderer/core/frame/settings.json5`(main) · Google "WebP" · AOMedia AVIF 명세.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:57 · 61 · 145 · 154 · 261, `3-answer.md` 2번 · 9번 | 낡음 | "HTML 표준은 마지막 선택을 "구현이 정하는 방식(implementation-defined manner)"으로 남긴다. 브라우저가 망 상태·캐시에 있는 후보 등을 고려할 여지다" → "HTML 표준은 마지막 선택도 정해 둔다(2026-11 개정 …). 밀도 오름차순으로 놓고 밀도가 DPR 이상인 첫 후보, 없으면 마지막 후보. 남은 재량은 하나 — 더 높은 밀도의 후보가 네트워크 요청 없이 이미 있으면 그것을 골라도 된다". 그림의 "(구체 규칙은 브라우저 재량)" · 관찰의 "Chrome 내부 규칙 전체는 확인하지 않았다 `[?]`" · 자료구조 절과 정답 둘의 "망·캐시 재량"도 같은 말로 맞춤 | <https://html.spec.whatwg.org/multipage/images.html> 의 "select an image source from a source set": "Let selectedSource be the first image source in candidates whose associated pixel density is greater than or equal to devicePixelRatio, if there is one; otherwise the last image source in candidates. If candidates contains an image source whose associated pixel density is greater than selectedSource's … and whose image data is already available without a network request …, then the user agent may set selectedSource to one such image source." 커밋 `5955a33e3`("Define responsive image source selection normatively", 2026-11-05)이 "In an implementation-defined manner, choose one image source from sourceSet" 를 지우고, 머리 예시의 "possibly other factors such as the user's network conditions" 도 "possibly whether a higher-density image is already available" 로 바꿨다. 글의 실험 다섯 경우(400×1 → 400w · 400×2 → 800w · 400×3 → 1600w · 1280×1 → 1600w · 640 → 800w)는 새 규칙으로도 같은 답이다 | 고침 |
| `2-summary.md`:75, `3-answer.md` 5번 | 이해 | "`width`·`height` 속성은 `width`·`height` 속성값으로 대응될 뿐 아니라 `aspect-ratio` 속성 …" → "`width`·`height` 속성(HTML)은 CSS `width`·`height` 속성의 값으로 대응될 뿐 아니라 CSS `aspect-ratio` 속성 …" | HTML 의 속성(attribute)과 CSS 의 속성(property)이 같은 낱말로 이어져 무엇이 무엇에 대응되는지 읽히지 않았다. 원문: "use the parsed integers as a presentational hint for the 'aspect-ratio' property of the form auto w / h" | 고침 |
| `2-summary.md`:119 · 146 | 확인하지 못함 | 변형의 이름은 `/nosizes` 인데 관찰 줄은 "srcset 없이 `src`만 둔"이라고 적는다. `srcset` 은 있고 `sizes` 만 없는 페이지라면 `100vw` 로 계산해 800w 를 받았어야 하므로, 3840w 를 받은 출력은 "`src` 만"이라는 풀이와 맞는다 — 이름과 풀이 가운데 어느 쪽이 스크립트와 같은지는 스크립트가 저장소에 없어 보지 못했다 | 글의 출력 · 정답 2번("`sizes`를 생략하면 `100vw`") | 확인하지 못함 |
| `2-summary.md`:273 ~ 276 | 구조 | 실험 목록의 `scratchpad/wp/08/…` · 입력 사진의 호스트 경로 — 13 과 같은 안 | 앞 묶음과 같은 꼴 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `lazyLoadingImageMarginPx` 여섯 값(4G 1250 · 3G 2500 · 2G 6000 · Slow2G 8000 · Offline 8000 · Unknown 3000 — 12-23 의 main 도 같다) · web.dev 의 "On fast connections (4G) … 1250px and on slower connections (3G or lower) … 2500px" · "image dimensions default to 0×0 pixels" · HTML 의 "If scripting is disabled for element, then return false. This is an anti-tracking measure …" · `sizes` 가 없으면 `100vw`("If sizes is null, then return 100vw") · Google 의 "25-34% smaller than comparable JPEG images at equivalent SSIM quality index" 와 VP8 키프레임 예측 부호화 · AVIF 명세의 "storage of [AV1] images in the generic image file format [HEIF], which is based on [ISOBMFF]" · 산수(154/14 = 11 · 38.4/12.6 = 3.05 · 39,300B = 38.4KiB · 요청 시작의 차 80~112ms).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 15-web-font-loading

본 것: `2-summary.md` 333줄 · `1-question.md` 19줄 · `3-answer.md` 68줄(420줄).

대조한 출처: CSS Fonts Module Level 4(편집자 초안 — §3.2 와 `font-display` · `unicode-range`) · web.dev "Best practices for fonts" · "Prevent layout shifting … by preloading optional fonts" · Chrome for Developers "Improved font fallbacks" · Chromium `font_resource.cc` · `remote_font_face_source.cc` · `document_loader.h`(main).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:52 | 질문정답 | `optional` 의 뜻 칸 끝에 "한 번 대체 폰트로 그린 글자는 그 페이지가 끝날 때까지 이 폰트로 바꾸지 않는다"를 덧붙임 | 정답 8번이 "대체 폰트로 그린 뒤에는 그 페이지 수명 동안 바꾸지 않는다"고 답하는데 정리 글에는 없었다(질문 8 의 "언제 끝까지 대체 폰트로 남나"). 원문: "once the text has been painted to the screen with a fallback font instead, it must not be rendered with the optional font for the rest of the page's lifetime" | 고침 |
| `3-answer.md` 3번 | 확인하지 못함 | `auto` 의 웹 폰트 시각 "4.11~4.14초" — 글에 실린 두 출력은 4139ms · 4131ms(4.13~4.14초)다. 4.11 은 출력에 싣지 않은 재실행의 값일 수 있다 | 글의 실험 출력(1회차 · 2회차). 재실행의 출력은 저장소에 없다 | 확인하지 못함 |
| `2-summary.md`:330 ~ 333 | 구조 | 실험 목록의 `scratchpad/wp/08/…` · 폰트의 호스트 경로 — 13 과 같은 안 | 앞 묶음과 같은 꼴 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): §3.2 의 "At the moment the user agent first attempts to use a given downloaded font face on a page, the font face's font download timer is started" · 값별 권장(block 3s · swap 100ms 이하 · fallback 100ms 이하와 3s) · `auto` 의 주석("Many browsers have a default policy similar to that specified by block") · "user agents may use slightly different durations, or more sophisticated behaviors" · `unicode-range` 의 "hint for user agents when deciding whether or not to download a font resource" · "render with a fallback font face" · "might have finished downloading" · `kFontLoadWaitShort` 100ms · `kFontLoadWaitLong` 3000ms · `kLCPLimit` 2000ms · `NeedsInterventionToAlignWithLCPGoal` 의 조건 · `ShouldTriggerWebFontsIntervention`(오프라인 ~ 3G 이고 `auto`) · `kOptional` 분기의 세 조건 · web.dev 의 "WOFF2 compresses 30% better than WOFF" · Chrome 83 과 100ms · "Starting in Next 13, next/font …" 과 Fontaine · 산수(3757/4120 = 91.2% · 3757/3219 = 116.7% · 4582/7 ≈ 650 · U+0020~00FF 는 224자). 장애 1 의 "커리큘럼"은 이 영역이 장애 제목에 다는 표시(`⚠ 커리큘럼`)와 같은 낱말이라 그대로 뒀다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 03 의 수

본 줄: 2,101줄. 고침: 사실 3 · 질문정답 1 · 낡음 1 · 이해 4 · 문장 2. 구조 제안 4 · 확인하지 못함 2.

### 다음 묶음이 알아야 할 것

- **WHATWG HTML 은 글을 쓴 뒤(2026-10-04)에도 바뀐다.** "구현이 정한다(implementation-defined)" · "UA 재량"이라고 적은 자리는 지금의 원문에서 그 낱말을 찾아본다 — 없으면 `gh api search/commits`(`repo:whatwg/html` + 낱말)로 바뀐 커밋과 날짜를 찾을 수 있다. 16 ~ 23 가운데 이미지 · 로딩을 다시 말하는 글(17 · 20 · 23)에 "srcset 후보는 브라우저 재량"이 있는지 본다.
- 관찰 줄의 수가 출력과 어긋난 것이 이 영역에서 네 번째다(13 의 "1초 넘게" · "18ms"). 한 값만 적힌 수는 출력의 범위 안에 있는지, "N 넘게"는 베이스라인을 빼고도 그런지 본다.
- 이 묶음의 표준 인용 · Chromium 상수 · web.dev 의 수는 모두 지금 원문과 같았다. 근거 목록의 MDN 은 절 이름이 바뀌어 있을 수 있다(mdn/content 의 원문 `index.md` 에서 `^#` 로 제목을 본다).

## 묶음 04 (16 ~ 20) — 기준 `20454a09`(가지의 앞 묶음 끝) · `origin/main` 은 `a6b11ef7`

검사: `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL(WARN 290 그대로). 검사기 테스트 335 · sync 테스트 35 통과, 생성 문서 `--check` 통과. 제목 줄 · 질문과 정답의 번호와 수(9 · 9 · 9 · 10 · 10) · 파일 목록은 `origin/main` 과 같다. 질문의 글은 고치지 않았다. 이 다섯 주제에도 `4-study.md` 는 없다. 글의 실험(headless Chrome 151 · Playwright · React 19.2.8)은 다시 돌리지 않았고, 출력과 관찰 줄의 수 · 산수만 대조했다. 20 의 번들 크기 실험만 Node 18 로 저장소 밖에서 다시 돌렸다. 받아 둔 원문은 저장소에 싣지 않았다.

### 16-long-tasks-and-web-workers

본 것: `2-summary.md` 256줄 · `1-question.md` 18줄 · `3-answer.md` 64줄(338줄).

대조한 출처: web.dev "Optimize long tasks" · "Interaction to Next Paint (INP)" · "Use web workers to run JavaScript off the browser's main thread" · W3C Event Timing(편집자 초안) · Chrome for Developers "Long Animation Frames API" · WHATWG HTML(structured-data · workers).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:15 | 이해 | "페이지의 상호작용 중 가장 느린 축(50번당 최고 1개는 제외)을 고르고" → "… 가장 느린 것(50번당 최고 1개는 제외)을 고르고" | "축"이 "느린 편"으로도 "좌표축"으로도 읽혀 무엇을 고르는지 흐렸다. 정답 3번은 "가장 느린 상호작용(50번당 최고 1개 제외)"이라고 적는다. 원문: "we ignore one highest interaction for every 50 interactions … so the worst interaction is most often reported" | 고침 |
| `2-summary.md`:84 · 253 ~ 256 | 구조 | 코드 머리와 실험 목록의 `scratchpad/wp/16/…` · `scratchpad/wp/fc-16/…` 은 저장소에 없는 자리다 — 스크립트를 `practice/` 로 옮기거나 경로를 빼는 안 | 앞 묶음과 같은 꼴(제안으로만) | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): "Any task that takes longer than 50 milliseconds is a long task … the task's total time minus 50 milliseconds is known as the task's blocking period" · INP 의 200 · 500ms 와 "75th percentile" · 세 조각(input delay · processing duration · presentation delay) · Event Timing 의 "rounded to the nearest 8ms" · "let minDuration be 104" · "the maximum between 16 and options's durationThreshold" · `scheduler.yield()` 의 "its continuation is prioritized" · `setTimeout` 의 "that task gets added to the end of the queue" · "A common deadline is 50 milliseconds" · "We no longer recommend using this API"(`isInputPending`) · "OMT makes your app reliably run on a wider range of devices, but it doesn't make your app faster" · "can sometimes make things marginally slower" · "stringified JSON representation is less than 10 KB" · "Transferring is an irreversible and non-idempotent operation" · StructuredSerializeInternal 의 memory 맵("to avoid serializing objects twice") · LoAF 의 "for scripts longer than 5 milliseconds" 와 "Cross-origin iframes, web workers, service workers, and extension code … won't have script attribution" · Performance 패널의 빨간 삼각형. 실험 출력과 관찰 줄(312 · 242~246 · 302~306 · 56~65 · 8~9, 복제 39.6~48.6 · 240.5~304.7)은 출력의 범위 안이거나 "재실행 포함"으로 넓혀 적혀 있다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 17-list-virtualization

본 것: `2-summary.md` 224줄 · `1-question.md` 18줄 · `3-answer.md` 59줄(301줄).

대조한 출처: web.dev "Virtualize large lists with react-window" · "content-visibility" · react-window 1.8.11 `src/createListComponent.js` · react-window 2.3.3 `dist/react-window.d.ts` · `@tanstack/virtual-core` 3.17.11 `src/index.ts` · CSS Scroll Anchoring(편집자 초안) · CSS Containment 2(편집자 초안) · WAI-ARIA 1.2 · MDN "Window: find()"(mdn/content 원문) · npm 레지스트리.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:79 · 220 ~ 223 | 구조 | 코드 머리와 실험 목록의 `scratchpad/wp/16/…` · `scratchpad/wp/fc-16/…` — 16 과 같은 안 | 앞 묶음과 같은 꼴 | 제안 |

문장 다듬기: 0줄. 본 것 · 문제 없음(구조 제안 하나).

맞다고 확인한 것(고치지 않음): web.dev 의 "has a default value of 1" 과 react-window 1.8.11 의 `overscanCount: 2` · `_getRangeToRender`(멈춰 있거나 진행 방향이면 `Math.max(1, overscanCount)`, 아니면 1) · 2.3.3 의 `List` · `Grid` · `rowHeight` · TanStack 의 첫 측정 분기(`isFirstMeasure ? itemStart < scrollOffsetWithAdj`) · Scroll Anchoring 의 excluded subtree 다섯 조건 · WAI-ARIA 의 "Not required if all elements in the set are present in the DOM" 과 "if only a portion of the rows is present in the DOM" · web.dev 의 "remains available in the document object model and therefore, the accessibility tree" · `content-visibility` 가 CSS Containment 2 의 4절 · `Window.find()` 의 non-standard 표시. 산수: 99840/30 = 3328, (99840+600)/30 = 3348 → 3323 ~ 3353(31행) · 맨 위 26행과 9974 · 108,589/300 ≈ 362 · 2000 × 335 = 670,000 · 누적 높이 예(0 · 31 · 80 · 147 · 232 · 335 …)와 `scrollTop` 150 → 3 · `scrollTop` 12000 에서 179(실제 높이)와 400(추정) · 관찰 줄의 범위(로드 · 레이아웃 · p50 · 최대)가 실린 출력과 맞는다. react-window 의 지금 최신은 2.5.7 이고 글은 "2.3.3 확인"이라고 판을 적어 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 18-ui-rerender-and-memoization

본 것: `2-summary.md` 222줄 · `1-question.md` 18줄 · `3-answer.md` 61줄(301줄).

대조한 출처: react.dev "memo" · "useMemo" · "useCallback"(reactjs/react.dev 원문) · legacy.reactjs.org "Reconciliation"(원문) · LIPIcs ESA 2025 논문 94(PDF 의 초록과 서론) · vuejs.org "Rendering Mechanism" · "Performance"(vuejs/docs 원문) · React DevTools 의 `GeneralSettings.js` · `ProfilerSettings.js`(main).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:90 · 221 ~ 222 | 구조 | 코드 머리와 실험 목록의 `scratchpad/wp/16/…` · `scratchpad/wp/fc-16/…` — 16 과 같은 안 | 앞 묶음과 같은 꼴 | 제안 |

문장 다듬기: 0줄. 본 것 · 문제 없음(구조 제안 하나).

맞다고 확인한 것(고치지 않음): "memoization is a performance optimization, not a guarantee" · "By default, React will compare each prop with `Object.is`" · "`memo` is completely useless if the props passed to your component are *always different*" · "only valuable when your component re-renders often with the same exact props, and its re-rendering logic is expensive" · "accept JSX as children" · "Prefer local state" · React Compiler 의 "automatically applies the equivalent of `memo`" · `useMemo` 의 "(say, `1ms` or more)" 와 "You should only rely on `useMemo` as a performance optimization" · Reconciliation 의 O(n³) · 두 가정 · `Math.random()` key · ESA 2025 의 Demaine 외 O(n³) · Mao O(n^2.9546) · O(n^2.6857) · Vue 의 "a child component only updates when at least one of its received props has changed" · DevTools 문구 둘. 산수: 3000 × 5 = 15,000 · 첫 묶음의 중앙값(plain 626 · memo-broken 674) · 표의 범위가 실린 출력을 품는다(재실행으로 넓힌 범위라고 적혀 있다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 19-hydration-cost-and-partial-hydration

본 것: `2-summary.md` 315줄 · `1-question.md` 19줄 · `3-answer.md` 96줄(430줄).

대조한 출처: web.dev "Rendering on the Web" · react.dev "Server Components" · `'use client'`(원문) · React PR #22448(GitHub API) · React 18 WG discussion 37(GitHub API) · react-dom 19.2.8 `cjs/react-dom-client.development.js` · React v18.0.0 `ReactDOMEventListener.js` · Qwik "Resumable"(qwik.dev 의 지금 화면과 QwikDev/qwik main 의 원문) · Astro "Islands" · "Template directives reference" · "Scripts and event handling"(withastro/docs 원문) · 이 영역의 10번 글.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:28 | 사실 | "문서가 두 배 가까이 커진다(실험 ③의 HTML 크기)" → "초기 상태 JSON과 행마다의 버튼 마크업이 HTML에 들어가 문서가 두 배 넘게 커진다(실험 ③의 HTML 크기 — 2.3~2.4배)" | 글의 출력으로 계산: 58852/25500 = 2.31 · 236144/100146 = 2.36 · 593744/250446 = 2.37. 같은 글의 관찰 줄은 "약 2.3~2.4배", 정답 5번은 n=5000 에서 "약 2.4배(2.37)"라고 적는다. "두 배 가까이"는 10번 실험(마크업 109,251B + JSON 87,981B — 1.8배)의 수와 맞는다. 처음에는 "JSON이 들어가 두 배 넘게"로 고쳤으나 JSON 만으로는 두 배가 되지 않는다 — 행마다의 버튼(`<button>담기</button>` 만 세어도 23B)을 빼면 n=500 · 2000 · 5000 에서 많아야 1.86 · 1.90 · 1.91배다. 그래서 커진 까닭에 버튼 마크업을 함께 적었다(관찰 줄 · 정답 5번과 같다) | 고침 |
| `2-summary.md`:302 | 확인하지 못함 | patterns.dev "Islands Architecture" 의 한 줄 요약("islands와 점진 하이드레이션의 차이(트리를 클라이언트에서 조립하지 않음)")을 원문과 대조하지 못했다 | 12-23 에 `patterns.dev` · `www.patterns.dev` 의 이름 풀이(DNS)가 실패해 원문을 받지 못했다 | 확인하지 못함 |
| `2-summary.md`:312 | 구조 | 실험 목록의 "작업 scratchpad `wp/10/e19/`" — 16 과 같은 안 | 앞 묶음과 같은 꼴 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): PR #22448 의 제목과 병합 날짜(2021-10-04) · 글의 링크 `github.com/react/react/pull/22448` 은 지금 열린다(저장소가 `react/react` 로 옮겨졌고 `facebook/react` 는 그리로 넘어간다) · WG 글의 날짜(2021-06-05)와 글쓴이 · react-dom 19.2.8 의 `dispatchEvent`(연속 이벤트는 `queueIfContinuousEvent`, `discreteReplayableEvents` 면 막는 경계를 동기 레인으로 하이드레이션하는 반복문, 끝에 `null !== blockedOn && nativeEvent.stopPropagation()`) · `discreteReplayableEvents` 의 목록에 click · keydown · input · `unstable_scheduleHydration` 의 우선순위 자리 찾기와 `splice` · v18.0.0 의 `attemptSynchronousHydration` 과 `stopPropagation` · react.dev 의 "renders ahead of time, before bundling, in an environment separate from your client app or SSR server" · "an additional 75K (gzipped) of libraries" · "`'use client'` introduces a server-client boundary in the module dependency tree" · Qwik 의 세 가지(Listeners · Component tree · Application state) · web.dev 의 "can appear to be loaded and interactive, but can't actually respond to input until the client-side scripts for components are executed and event handlers have been attached" · progressive("individual pieces … are "booted up" over time") · partial("reducing their client-side footprint to nearly zero") · Astro 의 "stripping out all client-side JavaScript automatically" 와 지시어 다섯 · Next.js 문서(`streaming.mdx`)의 `self.__next_f` · 10번 글의 수(FCP 632~748 · 반응 시작 3070~3623 · 109,251B · 87,981B) · 출력의 범위(`bLayout` 3856~3980 · `heavyLayout` 4414~4582 · 70~122ms).

Qwik 의 리스너 직렬화 예 `<button on:click="./chunk.js#handler_symbol">` 은 12-23 의 qwik.dev 화면과 같다. 다만 저장소 main 의 원문은 2026-02-03 커밋(`ec571e3a`)에서 `q-e:click` 으로 바뀌어 있다(다음 큰 판의 문서). qwik.dev 가 그 원문으로 바뀌면 이 줄과 정답은 낡는다 — 지금은 고치지 않았다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 20-performance-budgets-and-regression-gates

본 것: `2-summary.md` 316줄 · `1-question.md` 19줄 · `3-answer.md` 73줄(408줄).

대조한 출처: web.dev "Performance budgets 101" · "Web Vitals" · "Why lab and field data can be different" · "How the Core Web Vitals metrics thresholds were defined" · "Total Blocking Time (TBT)" · Chrome for Developers "Lighthouse performance scoring" · Lighthouse `docs/variability.md` · `docs/throttling.md` · `core/config/default-config.js`(v13.9.1) · v10.0.0 · v12.0.0 릴리스 노트(GitHub API) · Lighthouse CI `docs/configuration.md` · webpack `lib/config/defaults.js`(main) · 글이 든 공개 PR(GitHub API) · npm 레지스트리.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:47 | 이해 | TTI 가 풀이 없이 세 번 나온다 → 첫 자리에 "*TTI(Time to Interactive)*는 페이지가 입력에 안정적으로 반응하게 되는 시점이다. Lighthouse는 10.0부터 이 지표를 점수와 리포트 화면에서 뺐다(결과 JSON에는 남아 있다 — Lighthouse v10.0.0 릴리스 노트)."를 덧붙임 | web.dev: "Time to Interactive (TTI) measures how long it takes for a page to become fully interactive and reliably respond to user input". Lighthouse v10.0.0 릴리스 노트(2023-02-09): "Time to Interactive (TTI) no longer contributes to the performance score and is not displayed in the report. However, it is still accessible in the Lighthouse result JSON." v13.9.1 의 설정에도 `{id: 'interactive', weight: 0, group: 'hidden'}`. 같은 글이 Lighthouse 10+ 의 가중치(TTI 없음)를 바로 아래에 적어, 풀이가 없으면 왜 예산의 기준에만 TTI 가 있는지 읽히지 않는다 | 고침 |
| `3-answer.md` 10번 | 이해 | "p75가 기준을 넘지 않으면 조회의 75%가 그 기준 이상이다" → "p75가 "좋음" 기준 안에 들면 조회의 75% 이상이 그 기준을 충족한다" | "기준 이상"이 수로 읽으면 "기준보다 크다(= 더 나쁘다)"가 되어 뜻이 거꾸로다. 원문: "if at least 75 percent of page views to a site meet the "good" threshold, the site is classified as having "good" performance for that metric" | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 예산 세 종류(Quantity-based · Milestone timings · Rule-based) · "Under 5 s Time to Interactive" · "Under 170 KB of critical-path resources (compressed/minified)" · "real-world baseline devices and 3G network speed" · Lighthouse 의 가중치(FCP 10 · SI 10 · LCP 25 · TBT 30 · CLS 25 — 12-19 에 나온 v13.9.1 의 설정도 같다) · variability 의 일곱 원천 · "The median Lighthouse score of 5 runs is twice as stable as 1 run" · "Minimum 2 dedicated cores (4 recommended)" · "Minimum 2GB RAM (4-8GB recommended)" · "**DO NOT** collect multiple Lighthouse reports at the same time on the same machine" · 서버리스 · 버스트형 인스턴스를 피하라는 줄 · throttling 의 "Latency: 150ms" · "1.6Mbps down / 750 Kbps up" · 4× · LHCI 의 `numberOfRuns` 기본 3 · `{"aggregationMethod": "optimistic", "minScore": 1}` · 모으는 법 넷 · `off` · `warn` · `error` · `resource-summary:<resourceType>:(size|count)` · v12.0.0(2024-04-22)의 "remove budgets (#15950)" · 공개 PR 의 제목("fix(ci): enforce Lighthouse budgets via supported resource-summary assertions", 2026-09-29 병합) · webpack 의 250000 둘과 `production ? "warning" : false` · web.dev 의 "75th percentile of page loads, segmented across mobile and desktop devices" 와 "75th percentile value of all page views" · CrUX 의 28일 · TBT 의 "after First Contentful Paint (FCP)".

다시 돌려 본 것: 번들 크기 실험을 저장소 밖 임시 자리에서 Node 18.19 · esbuild 0.28.1 · lodash 4.17.23 · lodash-es 4.18.1 로 돌렸다(진입 파일은 글의 주석대로 새로 썼다 — 글의 것과 글자까지 같지는 않다). `full-lodash min=72.2KB gzip=26.1KB br=23.4KB inputs=2` · `es-lodash min=2.9KB gzip=1.4KB br=1.3KB inputs=641` — 글의 72.3 · 26.3 · 3.0 · 1.5 와 0.2KB 안에서 같고 입력 수 641 은 같다. A/A 의 산수는 글의 배열로 다시 셌다: 한계 508 을 넘는 값이 A2 에 3개(544 · 512 · 512) · noisy 에 5개, 532 를 넘는 값이 각 1개, 다섯 개씩의 중앙값 476 · 484 · 492 와 504 · 500 · 484, 세 묶음의 중앙값 484 · 484 · 500. 전송 KB 는 gzip 크기에 2.8KB(문서)를 더한 값으로 세 변형이 맞는다(0.2 → 3 · 26.3 → 29.1 · 1.5 → 4.3).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 수

본 줄: 1,778줄. 고침: 사실 1 · 이해 3. 구조 제안 4 · 확인하지 못함 1.

### 다음 묶음(21 ~ 24)이 알아야 할 것

- 16 ~ 20 은 앞 묶음보다 결함이 적었다(다섯 주제에 고침 넷). 인용 · 소스 상수 · 릴리스 노트는 모두 지금 원문과 같았다 — 억지로 채우지 않는다.
- **같은 수를 글머리의 "실무 예"가 다르게 말하는 꼴**: 19 의 글머리가 실험 ③을 가리키며 10번 실험의 배율을 적었다. 글머리 · 장애 시나리오 · 핵심 문장이 실험을 가리킬 때는 그 실험의 출력으로 다시 계산한다.
- **Qwik 문서는 저장소 main 과 qwik.dev 화면이 다르다**(main 은 `q-e:click`, 화면은 `on:click`). 22(islands)가 Qwik 의 속성 이름을 적으면 qwik.dev 화면을 기준으로 보고, 바뀌었으면 고친다.
- React 저장소의 주소는 `react/react` 다(`facebook/react` 는 넘어간다). `patterns.dev` 는 12-23 에 이름 풀이가 되지 않았다 — 22 가 이 글을 근거로 들면 다시 받아 본다.
- 풀이 없이 나온 지표 약어(TTI 같은 것)는 08 에 풀이가 있는지 먼저 보고, 없으면 첫 자리에 한 번 푼다.

## 묶음 05 (21 ~ 27) — 기준 `5b48026d`(가지의 앞 묶음 끝) · `origin/main` 은 `a6b11ef7`

검사: `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL(WARN 290 그대로). 검사기 테스트 335 · sync 테스트 35 통과, 생성 문서 `--check` 통과. 제목 줄 · 질문과 정답의 번호와 수(10 · 10 · 9 · 8 · 9 · 10 · 9) · 파일 목록은 `origin/main` 과 같다. 질문의 글은 고치지 않았다. 이 일곱 주제에도 `4-study.md` 는 없다. 글의 브라우저 실험(headless Chrome 151 · 155 · Playwright · React 19.2.8 · 19.3.1)은 다시 돌리지 않았고, 출력과 관찰 줄의 수 · 산수만 대조했다. 26 의 미니 두 트리 실험과 27 의 리스너 · 잠금 · 논리 판정 실험은 Node 18 · jsdom 22 로 저장소 밖에서 다시 돌렸다(글은 Node 20 · jsdom 29). 받아 둔 원문은 저장소에 싣지 않았다.

### 21-component-and-state-patterns

본 것: `2-summary.md` 312줄 · `1-question.md` 19줄 · `3-answer.md` 91줄(422줄).

대조한 출처: Flux "In-Depth Overview"(보관 사이트) · Redux "Three Principles"(저장소 원문) · react.dev "Choosing the State Structure" · "Sharing State Between Components"(저장소 원문) · TanStack Query "Important Defaults" · "Query Invalidation" · "Query Retries" · "Server Rendering"(저장소 main) · patterns.dev "Container/Presentational Pattern"(사이트는 12-23 에 이름 풀이가 되지 않아 Internet Archive 2026-09-30 사본으로 읽음) · React 저장소 `packages/react-devtools-shared/src/devtools/views/Settings/GeneralSettings.js` · npm 레지스트리(react 19.2.8 의 게시일).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:236 · 260 | 사실 | "React DevTools Profiler: "Highlight updates when components render"로" · "Profiler에서 키 입력마다 목록 전체가 번쩍인다" → "React DevTools: 설정(General)의 "Highlight updates when components render"를 켜고" · "React DevTools의 갱신 강조("Highlight updates when components render")를 켜면" | 이 체크 상자는 Profiler 가 아니라 DevTools 설정의 General 에 있다 — React 저장소 `GeneralSettings.js` 118줄 "Highlight updates when components render"(코드 검색으로 이 문구가 든 설정 파일은 이것 하나) | 고침 |
| `2-summary.md`:96 · 305 | 사실 | "patterns.dev: Hooks가 대부분 대체" → "많은 경우 Hooks로 대체할 수 있다"(근거 목록은 원문 문장으로) | 원문: "In many cases, the Container/Presentational pattern can be replaced with React Hooks." — "대부분 대체"는 원문보다 넓다(같은 글이 "we can still use the Container/Presentational pattern, even with React Hooks"라고도 쓴다) | 고침 |
| `2-summary.md`:174 | 질문정답 | 질문 5("각 컴포넌트는 무엇을 보이나")의 정답은 "각자 fetch" 둘이 무효화 신호를 받지 않는다고 답하는데 정리 글에는 그 줄이 없었다 → 실험 ③의 관찰 줄에 정답의 문장("`useEffect(…, [])`로 마운트 때 한 번만 … 이 값은 출력에 싣지 않았다 — 코드로 판단")을 옮겨 적음 | 정답 5번에만 있던 답. 출력에 없는 값이라는 한정도 정답의 것 그대로 옮겼다(새 수치는 더하지 않았다) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): Flux 의 "three major parts: the dispatcher, the stores, and the views" · "a fourth part of the Flux update cycle" · "data flows through the application in a single direction — there are no two-way bindings" · 연쇄 갱신("cascading updates") · Redux 세 원칙의 제목 셋과 "global state … stored in an object tree within a single store" · react.dev 의 원칙 다섯 · "Don't mirror props in state" · `initial` · `default` 접두사 · 제어 · 비제어의 정의("driven by props rather than its own local state") · TanStack Query 의 stale 기본 · 다시 가져오는 계기 셋 · 5분(`5 * 60 * 1000`) · 서버의 `gcTime` `Infinity` · "silently retried 3 times, with exponential backoff delay" · 서버의 재시도 0 · 구조 공유 · `invalidateQueries` 의 두 동작("marked as stale" · "refetched in the background"). 산수: 10글자 × 1000행 = 10,000 · 스크립트 시간 251/217/230 대 78/72/80(약 3배) · 요청 4 = 2 + 1 + 1.

갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 22-islands-and-micro-frontends

본 것: `2-summary.md` 303줄 · `1-question.md` 19줄 · `3-answer.md` 86줄(408줄).

대조한 출처: Jason Miller "Islands Architecture" · Cam Jackson "Micro Frontends"(martinfowler.com) · microservices.io "Client-side UI composition" · Astro 문서 "Islands" · "Template directives reference"(저장소 원문) · webpack 문서 `plugins/module-federation-plugin.mdx` · `concepts/module-federation.mdx`(저장소 main) · module-federation.io "shared" · react.dev "Invalid Hook Call Warning" · patterns.dev "Islands Architecture"(Internet Archive 2026-11-21 사본) · WHATWG HTML "module map"(앞 묶음이 받아 둔 원문).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:76, `3-answer.md` 3번 | 사실 | iframe 의 비용 "조각 사이 통합(라우팅·높이·통신)이 어렵다"(표의 머리는 이 행을 "Jackson 글 기준"이라 하고, 정답은 "(Jackson)"이라 적는다) → "통합이 어렵다 — 라우팅·히스토리·딥링크가 복잡해지고 반응형 화면을 만들기도 까다롭다" | 원문: "It can be difficult to build integrations between different parts of the application, so they make routing, history, and deep-linking more complicated, and they present some extra challenges to making your page fully responsive." — "높이" · "통신"은 이 글에 없다 | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): Miller 의 "coined by Etsy's frontend architect Katie Sylor-Miller during a meeting we had in 2019" · 자리(placeholders or slots) 설명 · Jackson 의 정의("An architectural style where independently deliverable frontend applications are composed into a greater whole") · 2019-06-19 · "re-compile and release every single micro frontend" · "download React n times" · "communicate by sending messages or events … avoid having any shared state" · microservices.io 의 두 문장 · Astro 의 "stripping out all client-side JavaScript automatically" · `client:idle`(`requestIdleCallback`) · `client:visible`(`IntersectionObserver`) · `client:only`("Skips HTML server rendering") · `server:defer` · webpack 의 `singleton`("disabled by default" · "the highest semantic version is used") · `strictVersion` 의 기본값 문장 · "if the shared module has already been used (loaded), the newly provided one is ignored without a warning" · "An already-loaded version is never replaced" · react.dev 의 "resolve to the same module" · `window.React1 === window.React2` · patterns.dev 의 "Progressive hydration still treats the page as one tree … Islands never assemble that tree on the client at all" 와 안 맞는 곳 문장 · module map 의 (URL, 모듈 종류) 키. 산수: 194,727 + 9,340 = 204,067 · 194,727 + 199 = 194,926 · 194,727 + 194,241 = 388,968.

앞 묶음의 당부 대조: 이 글은 Qwik 을 적지 않는다(속성 이름 문제 없음). patterns.dev 는 여전히 이름 풀이가 되지 않아 Internet Archive 사본으로 읽었다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 23-web-symptom-index

본 것: `2-summary.md` 581줄 · `1-question.md` 18줄 · `3-answer.md` 83줄(682줄).

대조한 것: 이 글은 01 ~ 22 의 장애 시나리오를 뒤집은 색인이라, 행마다의 leaf 번호와 수치를 그 leaf 의 지금 글(앞 묶음들이 고친 뒤의 것)과 대조했다. leaf 의 장애 시나리오는 기계로 세어 104건(글의 수와 같다)이고, 글이 쓴 `NN-k` 는 모두 그 번호의 시나리오 제목과 맞는다. 행에 적힌 실험 수치 100여 개를 leaf 에서 찾아 모두 있었다(13 의 1072~1092 · 0.63 → 1.55 · 328 · 560 · 18 · 376, 14 의 1.47 → 5.4 · 0.19 → 4.9 · 154KB · 14KB, 15 의 3초 · 2초 · 4,582KB · 23.9초 · 2.02초 · 37 · 363, 17 의 108,589 · 321MB · 117MB, 19 의 593,744 · 250,446 · 446~618, 20 의 26.3 · 480 → 872 · 15번 중 3번 들). 바깥 출처: web.dev "Largest Contentful Paint" · Chrome for Developers "Discover issues with rendering performance".

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:488 · 496 | 사실 | Rendering 탭 항목 "Layer borders" → "Layer Borders"(글이 "문서 기준"이라고 적은 이름) | <https://developer.chrome.com/docs/devtools/rendering/performance> — "Open the Rendering tab and check Layer Borders." 나머지 넷(Paint flashing · Layout Shift Regions · Frame rendering stats · Scrolling Performance Issues)은 문서와 같다 | 고침 |
| `3-answer.md` 7번 | 질문정답 | "텍스트 LCP가 폰트를 기다림: 15 실험 B, LCP 2016~2020ms" → "15 실험에서 Chrome `auto`는 2초까지 글자가 안 보였고 LCP가 2.02초로 밀렸다(15의 실험 B 2016~2020ms)" | 질문 7이 "실험 수치를 하나씩" 묻는데 정리 글에 있는 수는 "Chrome `auto` 2초"(§1) · "`auto`면 LCP 2.02초"(§6)다. 2016~2020ms 는 15번 글에만 있다 — 정리 글의 수를 앞에 두고 15의 수는 괄호로 | 고침 |
| `2-summary.md`:87 ~ 89 · 115 | 이해 | 수집기 코드의 `log('event-timing', { dur, inputDelay, processing })` 에는 `name` 이 없는데 출력 줄에는 `"name":"click"` 이 있다 | 코드는 "핵심만" 옮긴 발췌라고 적혀 있고 원래 스크립트가 저장소에 없다. 출력(실험 기록)에 맞춰 코드를 지어 고치지 않았다 | 확인하지 못함 |
| `2-summary.md`:126 ~ 132 | 구조 | "관찰과 해석"이 (1) · (2) · (3) · (5)와 이미지만 풀고 (4) 잡지 않은 거부는 줄이 없다 — 출력 첫 줄(`unhandledrejection`)을 가리키는 한 줄을 더하는 안 | 심은 결함 다섯 가운데 하나만 관찰이 비어 있다. 줄을 더하는 일이라 제안으로 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): web.dev 의 "Placeholder images or other images with a low entropy" · 실험 출력의 산수(긴 태스크 302 · 클릭 `dur` 304 = `inputDelay` 3 + `processing` 300 + 프레임 · CLS 0.0202 · 이미지 400ms 늦음과 `layout-shift` 의 t=448) · "4회 실행"(한 번 + 세 번 더) · 증상 지도의 절 번호(§1 ~ §18)와 본문 절의 대응 · 0절 그림의 leaf(05-3 · 07-1 · 10-2 · 10-5 · 19-1 · 16-1 · 11-1 · 13-3 · 13-2 · 15-1).

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 24-web-incidents

본 것: `2-summary.md` 327줄 · `1-question.md` 17줄 · `3-answer.md` 72줄(416줄).

대조한 출처: ICO "Penalty Notice — British Airways plc"(2020-10-16 — ico.org.uk 가 12-23 에 403 을 돌려줘 Internet Archive 의 같은 PDF 를 받아 `pdftotext` 로 읽음) · RiskIQ 글의 Internet Archive 사본(글이 든 주소) · Sansec "Polyfill supply chain attack hits 100K+ sites" · Cloudflare 블로그(2024-06-26) · Valve "Update on Christmas Issues" · PCI SSC 블로그 · W3C "Subresource Integrity"(`/TR/SRI/` 가 지금 보여 주는 2026-03-20 작업 초안과 2016-06-23 권고안) · W3C CSP Level 2 · Level 3.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:246 | 사실 | "`integrity`에 해시를 여러 개 적으면 그중 하나만 맞아도 통과하므로(W3C SRI §3.3.4)" → "그중 가장 강한 알고리즘의 해시들 가운데 하나만 맞아도 통과하므로(W3C SRI 작업 초안 §3.3.3·§3.3.4 — 2016년 권고안에서는 §3.3.4·§3.3.5) … 같은 알고리즘으로 각각 적을 수 있다" | "Do bytes match metadataList?": "Let metadata be the result of getting the strongest metadata from parsedMetadata. For each item in metadata: … If actualValue is a case-sensitive match for expectedValue, return true." — 알고리즘이 섞이면 가장 강한 것의 해시만 본다. 예도 sha384 둘이다. 절 번호 3.3.4 는 지금의 작업 초안 것이고 권고안에서는 3.3.5 다 | 고침 |
| `2-summary.md`:108 · 날짜 표 | 낡음 | Sansec 글의 갱신 "06-26·27·28" → "06-26·27·28, 2026-12-18" + 날짜 표에 2026-12-18 행(bootcdn.net · staticfile.net 이 여전히 라이브러리 끝에 난독화 코드를 붙임 — Referer 를 보내는 모바일 브라우저 · 대개 새 IP 의 첫 다운로드에만) | <https://sansec.io/research/polyfill-supply-chain-attack> — "Update December 18th, 2026: bootcdn.net and staticfile.net still inject malware … They only do so for mobile browsers that send a Referer header, and usually only for the first download from a new IP address. Desktop browsers and repeat downloads get clean copies, so a scan from one server sees nothing." 글의 10-04 조회 뒤에 붙은 갱신이고, 06-28 행이 적은 도메인의 지금 상태다 | 고침 |
| `2-summary.md`:326 | 낡음 | W3C "Subresource Integrity" 주소 뒤에 "(이 주소는 지금 다음 판의 작업 초안(2026-03-20)을 보여 준다. 권고안은 2016-06-23 판 …)" 덧붙임 | `/TR/SRI/` 는 지금 "W3C Working Draft, 20 March 2026"(sri-2 — `Integrity-Policy` 가 든 판)으로 넘어간다. 본문 57줄의 "W3C 표준"은 2016년 권고안으로 맞다 | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): ICO 의 단락과 문장 — 1.2 · 1.7(£20m) · 3.4 ~ 3.8(2018-06-22 · Swissport · Citrix) · 3.15("stored in plain text") · 3.21 ~ 3.22(2018-07-26 · 시험용 기능 · 2015-12 · 95일 · 약 108,000장) · 3.25(08-14 ~ 08-25 · 15일 · "without interrupting the normal BA booking and payment procedure") · 3.26(90분 · 20분 · 각주 20 의 POST) · 3.27(496,636 · 39,480) · 4.1(429,612 · 244,000 · 77,000 · 108,000 · 612) · 5.2 · 5.3(£183.39m · 2019-07-04) · 6.92 ~ 6.93(file integrity monitoring 의 인용 · PCI DSS 3.2.1 의 10.5.5 · 11.5 · "at least weekly"). RiskIQ 의 Modernizr 2.6.2 · "baggage claim information page" · "not break functionality" · 22줄 · `mouseup` · `touchend` · `paymentForm` · `personPaying` · `Last-Modified` 2012-12 · "operated by the threat group Magecart". Sansec 의 인용 넷과 표본 코드(`isPc()` · 0~2시 10% · `admin_id` · `adminlevels` · 분석 도구가 있으면 `setTimeout(…, 2000)`) · 06-25 · 06-27 · 06-28 갱신. Cloudflare 의 인용 다섯과 2024-06-08 15:23:51 · 글쓴이 셋. Valve 의 인용 다섯과 2015-12-30 · `/oldnews/19852` 로 넘어감. PCI SSC 블로그의 "properly authorized, checked for integrity, and monitored for tampering". CSP Level 2 는 권고안(2016-12-15) · Level 3 은 작업 초안(2026-12-08).

다시 돌리지 못한 것: 실험 24-A(headless Chrome · Playwright)는 다시 돌리지 않았다. 출력 여덟 줄과 관찰 줄의 대응만 읽어 대조했다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-stacking-context-and-containing-block

본 것: `2-summary.md` 445줄 · `1-question.md` 18줄 · `3-answer.md` 133줄(596줄).

대조한 출처: CSS 2.2 Appendix E · §11.1.1 · CSS Positioned Layout 3(편집자 초안) · CSS Overflow 3(편집자 초안) · CSS Flexbox 1 · CSS Grid 1(편집자 초안) · MDN "Stacking context" · "Containing block"(mdn/content 원문).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:103 | 사실 | "(CSS Flexbox 1 §4.3·CSS Grid 1 §9.5 [?] — 절 번호는 기억, 동작은 실험 B (3)으로 확인)" → "(CSS Flexbox 1 §4.3 "Flex Item Z-Ordering"·CSS Grid 1 §6.5 "Z-axis Ordering: the z-index property" — flex 아이템의 동작은 실험 B (3)으로도 확인)" | <https://drafts.csswg.org/css-flexbox-1/> 4.3 "Flex Item Z-Ordering": "z-index values other than auto create a stacking context even if position is static". <https://drafts.csswg.org/css-grid-1/> 의 그 절은 6.5 다(9.5 가 아니다). 실험 B (3)은 flex 만 쟀으므로 "flex 아이템의"로 한정 | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): MDN 의 "the z-index values of its child stacking contexts only have meaning within its parent's stacking context" · 쌓임 맥락을 만드는 목록(글이 발췌한 줄 모두 — `container-type: size | inline-size` · `contain: layout | paint` · top layer 포함) · 기준 상자 규칙 넷과 `content-visibility: auto` · CSS Positioned Layout 3 의 "The z-index property applies to all positioned boxes" · "Fixed and sticky positioned boxes nonetheless form a stacking context" · fixed positioning containing block · Appendix E 의 단계 번호(3 음수 · 4 블록 · 5 float · 7 인라인 · 8 auto/0 · 9 양수, "in tree order") · §11.1.1 의 클리핑 문장과 `body` 전파 · CSS Overflow 3 §3.1.4 "Overflow Viewport Propagation" · "must then have a used overflow value of visible" · "must still be scrollable programmatically" · "all descendants whose containing block chain includes the box".

다시 돌리지 못한 것: 실험 A ~ D(headless Chrome 155)는 다시 돌리지 않았다. 출력과 관찰 줄 · 정답의 인용이 글자까지 같은지만 대조했다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 26-portals-and-two-trees

본 것: `2-summary.md` 501줄 · `1-question.md` 19줄 · `3-answer.md` 135줄(655줄).

대조한 출처: react.dev "createPortal"(저장소 원문) · React v17.0 블로그(legacy.reactjs.org) · WHATWG DOM "Dispatching events"(앞 묶음이 받아 둔 원문) · npm 레지스트리(react 19.3.1 · jsdom 29.1.1 · vitest 4.1.12 의 게시일).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:496 | 사실 | React 17 릴리스 노트 주소 뒤의 "URL·날짜는 기억으로 적음 [?]" → "2020-10-20, "it will attach them to the root DOM container into which your React tree is rendered"" | <https://legacy.reactjs.org/blog/2020/10/20/react-v17.html> 가 200 으로 열리고 "React v17.0 — October 20, 2020", "In React 17, React will no longer attach event handlers at the document level under the hood. Instead, it will attach them to the root DOM container into which your React tree is rendered" | 고침 |

문장 다듬기: 0줄.

다시 돌려 본 것: 1 ~ 3절의 코드(`Node` · `nodeOf` · `dispatch` · `createRoot` · `createChild` · `createPortal`)를 글자 그대로 옮겨 Node 18.19 · jsdom 22 로 돌렸다. (a) ~ (d)의 DOM 경로 · 논리 경로 · 단계 1 · 2 의 순서, `inject` 의 dark · dark · light, `contains` 대 논리 조상 네 줄, 트리 순서 `inner-btn, portal2-btn, portal-btn, fake-btn` 이 글의 출력과 같았다. React 실험(react 19.3.1)은 다시 돌리지 않았다.

맞다고 확인한 것(고치지 않음): react.dev 의 "A portal only changes the physical placement of the DOM node. In every other way, the JSX you render into a portal acts as a child node of the React component that renders it" · 글이 적은 패키지 판이 실험 날짜(2026-11-04)에 있었다(react 19.3.1 은 10-14 · vitest 4.1.12 는 10-15 · jsdom 29.1.1 은 04-30 게시) · 이 글이 가리키는 04 번 글의 문장("아직 invoke하지 않은 조상(버블 쪽)에 추가하면 같은 이벤트에서 불릴 수 있다")이 04 번 글에 있다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 27-modal-dialog-behavior

본 것: `2-summary.md` 668줄 · `1-question.md` 18줄 · `3-answer.md` 89줄(775줄).

대조한 출처: WAI-ARIA APG "Dialog (Modal) Pattern" · WHATWG DOM §2.9 · W3C Pointer Events Level 3(권고안 2026-06-30) · Pointer Events 편집자 초안 · UI Events 작업 초안(2026-02-21)과 2024-09-07 판 · CSS Overflow 3 · Chrome for Developers "Console Utilities API reference".

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:190 · 242 · 660 | 사실 | "마우스 기준 순서는 UI Events·Pointer Events 명세가 정한다 (절 번호 미확인) [?]" → Pointer Events Level 3 §11.2(포인터 이벤트 뒤에 대응하는 마우스 이벤트) + "Mouse Event Order" 표(`mousedown → mouseup → click` — UI Events 에서 Pointer Events 4 초안으로 옮겨짐). 근거 목록의 줄도 주소와 절로 바꿈 | <https://www.w3.org/TR/pointerevents3/> §11.2: "Dispatch the pointer event. … If the PREVENT MOUSE EVENT flag is not set … pointerdown, then fire a mousedown event. … pointerup, then fire a mouseup event." 편집자 초안 "Mouse Event Order": "1 mousedown 2 mousemove OPTIONAL … 3 mouseup 4 click". UI Events 2024-09-07 판에는 "Mouse Event Order" 절이 있고, 2026-02-21 판은 `click` · `mousedown` · `mouseup` 을 "[POINTEREVENTS4] defines the following terms"로 가리킨다 | 고침 |
| `2-summary.md`:221, `3-answer.md` 4번 | 사실 | "click은 누른 요소와 뗀 요소의 공통 조상에서 난다고 알려져 있다 (UI Events 원문 미대조) [?]" → "가장 가까운 공통 조상에서 난다(Pointer Events Level 3 §4.2.12.3 … — 포인터가 캡처되지 않았을 때)" | §4.2.12.3 "Event dispatch": "let target be the nearest common inclusive ancestor of the corresponding pointerdown and pointerup targets in the DOM at the moment event is being dispatched"(캡처된 경우는 캡처 대상). 정답에는 "포인터가 캡처되지 않았으면" 조건이 빠져 있어 덧붙였다 | 고침 |
| `2-summary.md`:579 | 사실 | "`getEventListeners(document).keydown` 개수(Chrome DevTools 콘솔 전용) [?]" → "(Chrome DevTools 콘솔에서만 되는 Console Utilities API — 스크립트에서는 못 부른다)" + 근거 목록에 한 줄 | <https://developer.chrome.com/docs/devtools/console/utilities> — "getEventListeners(object) returns the event listeners registered on the specified object", "These functions only work when you call them from the Chrome DevTools Console. They won't work if you try to call them in your scripts." | 고침 |
| `2-summary.md`:599 | 이해 | "(`showModal() [?]`의 스크롤 처리 미측정)" → "(`showModal()`의 스크롤 처리는 미측정 [?])" | 확인하지 못함 표시가 코드 글자 안에 들어가 메서드 이름처럼 읽혔다 | 고침 |
| `2-summary.md`:220 | 구조 | "흔한 오해: "click을 캡처로 들으면 열자마자 닫힘도 해결된다" — 이 경우는 맞다" — 맞는 말에 "흔한 오해" 머리가 붙어 있다. "대안: click 캡처" 같은 머리로 바꾸고 한계(드래그)를 앞에 두는 안 | 다른 "흔한 오해" 줄은 모두 틀린 생각을 바로잡는다. 머리와 줄의 뜻을 바꾸는 일이라 제안으로 | 제안 |

문장 다듬기: 0줄.

글이 스스로 남긴 "미측정" 표시는 그대로 뒀다(재지 못한 것이라 출처로 닫을 수 없다): `pointerdown` 닫기의 click-through · `preventDefault` 없는 `first.focus()` 뒤의 실제 이동 · `showModal()` 의 스크롤 처리.

다시 돌려 본 것: Node 18.19 · jsdom 22 로 (1) 디스패치 도중 붙인 리스너 셋 — click 1 · click 2 의 여섯 줄이 글의 출력과 같다 (2) 잠금 세 구현의 overflow 변화 — naive `hidden · hidden · '' · ''` · saveEveryTime `hidden × 4` · refcount `hidden · hidden · hidden · scroll` 로 글의 표와 같다 (3) `isLogicallyInside` — `contains=false` · 논리 `true`. ESC · Tab · pointerdown 순서 실험은 글에 코드 전체가 없어 다시 돌리지 않았다.

맞다고 확인한 것(고치지 않음): APG 의 Tab · Shift+Tab 순환 · "Escape: Closes the dialog" · "When a dialog closes, focus returns to the element that invoked the dialog unless … The invoking element no longer exists" · "Windows under a modal dialog are inert" · DOM §2.9 의 "Let listeners be a clone of event's currentTarget attribute value's event listener list" · "This avoids event listeners added after this point from being run" · `removed` 가 false 인 리스너만 부름 · CSS Overflow 3 §3.1.4.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 05 의 수

본 줄: 3,954줄(일곱 주제). 고침: 사실 10 · 질문정답 2 · 낡음 2 · 이해 1. 구조 제안 2 · 확인하지 못함 1.

### 다른 영역에 알릴 것

- `languages/web-api/22-input-event-order`: 마우스 이벤트(`click` · `mousedown` · `mouseup` · `mouseenter` 들)의 정의와 "Mouse Event Order" 표가 UI Events 에서 Pointer Events 4 초안으로 옮겨졌다(UI Events 2026-02-21 판). 그 글 1041줄이 `mouseenter` 의 `bubbles` 를 UI Events 가 정한다고 적는다 — 고치지 않았다. 그 글이 쓰는 UI Events 3.6.5 · 3.6.6 의 절 번호는 지금 판의 목차와 같다.
- `cs/security/25-supply-chain-security` · `19-xss-and-csp`: polyfill.io 사건을 적는다면 Sansec 글의 2026-12-18 갱신(bootcdn.net · staticfile.net 이 여전히 악성 코드를 넣음)과, `https://www.w3.org/TR/SRI/` 가 지금 2026-03-20 작업 초안(절 번호가 2016년 권고안과 다르다)을 보여 준다는 것을 본다. 12-23 의 검색으로는 `cs` · `languages` 의 다른 글에 이 주소와 이 사건의 본문이 없다.

### 다음 묶음이 알아야 할 것

- **글이 스스로 단 `[?]`("절 번호는 기억" · "원문 미대조" · "URL은 기억")은 출처를 열면 닫히는 것이 많다**: 25 ~ 27 에서 다섯을 닫았고 하나(Grid 의 절 번호)는 기억이 틀렸다. 재지 못해서 단 `[?]`(실브라우저 미측정)는 닫지 않는다 — 둘을 가른다.
- **명세의 자리가 옮겨진 꼴**: 마우스 이벤트는 UI Events 에서 Pointer Events 4 로, `/TR/SRI/` 는 다음 판의 작업 초안으로 넘어갔다. 절 번호를 적은 글은 주소가 지금 어느 판을 보여 주는지 먼저 본다.
- 열리지 않는 원문은 Internet Archive 사본(`web.archive.org/web/2026/<주소>`)으로 읽을 수 있다 — patterns.dev(이름 풀이 안 됨) · ico.org.uk(403)를 그렇게 읽었고 기록에 사본 날짜를 적었다.
- 28 번부터의 글이 01 ~ 27 의 수치를 다시 인용하면, 23 처럼 leaf 의 지금 글에서 그 수를 찾아 대조한다(이 가지의 앞 묶음들이 leaf 를 고쳤다).
