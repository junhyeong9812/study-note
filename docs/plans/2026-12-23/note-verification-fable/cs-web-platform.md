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
