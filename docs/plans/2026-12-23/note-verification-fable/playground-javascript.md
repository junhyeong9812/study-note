# playground/javascript — 학습 글 검증 기록

- 무엇을: `playground/javascript/` 의 주제 넷을 한 묶음으로, 주제마다 `2-summary.md` · `1-question.md` · `3-answer.md` 를 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(CSSOM · CSSOM View · CSS Transforms · CSS Color 4 · Pointer Events 편집자 초안 · HTML 표준 · ECMAScript 명세 · web-platform-tests · Chrome Platform Status)를 `curl` 로 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 글의 예제는 브라우저 DOM 을 쓰는 것이라 돌리지 않았고, 산수와 DOM 없이 돌릴 수 있는 계산만 Node 18 로 다시 돌렸다.
- 지킨 것: 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록은 그대로다. 질문의 글은 한 곳도 고치지 않았다. 글이 "(확인 필요)"로 남겨 둔 문장은 출처를 연 것만 확정해 고쳤고, 열지 않은 것은 그대로 두었다.

## 묶음 01 (넷) — 기준 `8f8ba0c5a`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS / 0 FAIL). 검사기 테스트 387 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

불변식 1 의 기계 확인: 네 주제 모두 `git diff origin/main` 에 제목 줄의 변경이 없다 · 질문 글의 번호 줄 수(13 · 19 · 21 · 21)와 정답의 `### N.` 수(8 · 8 · 9 · 9)가 고치기 전과 같다 · 바뀐 파일은 `2-summary.md` 넷과 `3-answer.md` 셋뿐이다.

### dom-style/07-constructable-stylesheets

본 것: `2-summary.md` 240줄 · `1-question.md` 140줄 · `3-answer.md` 213줄(593줄).

대조한 출처: CSSOM 편집자 초안(<https://drafts.csswg.org/cssom-1/>) 6.1.2 · 6.2 · 6.2.3 · web-platform-tests `css/cssom/CSSStyleSheet-constructable-duplicate.html` · Chrome Platform Status "Convert adoptedStyleSheets to use ObservableArray".

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:168 · 195, `3-answer.md`:27 | 사실 | "같은 객체가 두 번 들어간 꼴이다(브라우저가 이것을 어떻게 다루는지는 확인 필요)" · 표의 "확인 필요" → "표준(CSSOM)은 이것을 막지 않는다 — 채택 목록의 차례 그대로 시트 목록에 실릴 뿐이라, 오류 없이 같은 규칙이 한 번 더 놓인다" | CSSOM 6.2: final CSS style sheets 는 "The document or shadow root CSS style sheets" 다음에 "The contents of DocumentOrShadowRoot's adoptedStyleSheets' backing list, in array order". 넣을 때의 검사는 constructed flag 와 constructor document 둘뿐이다. WPT 의 중복 시험이 `[sheets[1], sheets[0], sheets[1]]` 를 오류 없이 넣고 뒤쪽 자리의 규칙이 이기는 것을 본다 | 고침 |
| `2-summary.md`:236 | 사실 | "… 뒤에 놓인 것으로 취급되어, 특이도가 같으면 채택된 시트의 규칙이 이긴다고 알려져 있다 (확인 필요)" → "… 뒤에 놓인다(CSSOM 의 「final CSS style sheets」 …). 그래서 출처 · 중요도 · 계층 · 특이도처럼 먼저 견주는 기준이 모두 같으면 채택된 시트의 규칙이 이긴다" | 위와 같은 대목(문서의 시트 → 채택 목록의 차례). 이기는 조건은 캐스케이드에서 "나중에 나온 것"이 마지막 기준이므로 앞의 기준이 같을 때로 한정했다. 처음에는 기준 넷만 늘어놓았으나 `@scope` 의 가까움(CSS Cascade 6 "Scope Proximity")도 나온 차례보다 먼저 견주므로 "처럼 … 모두"로 넓혔다 | 고침 |
| `2-summary.md`:237 | 낡음 | "예전 구현에서는 … 고정 배열이어서 … 뒤의 구현은 `push` 같은 배열 조작도 받아들인다고 알려져 있다 (확인 필요)" → "예전 표준에서는 … 고정 배열(`FrozenArray`) … 지금 표준은 `ObservableArray` 라서 … (Chromium 은 99 판부터)" | CSSOM 6.2.3: `attribute ObservableArray<CSSStyleSheet> adoptedStyleSheets;` · Chrome Platform Status: "The prior specification for adoptedStyleSheets used a FrozenArray backing array. … normal array operations such as adoptedStyleSheets.push(sheet) can be used." · "at the start of a new Chromium milestone (M99)" | 고침 |
| `2-summary.md`:238 | 사실 | "`@import` 규칙은 처리되지 않는다고 알려져 있다 (확인 필요)" → "넘긴 CSS 안의 `@import` 규칙은 버려진다(CSSOM — 두 메서드 모두 …)" | CSSOM 6.1.2, `replace()` 와 `replaceSync()` 둘 다: "If rules contains one or more @import rules, remove those rules from rules." | 고침 |
| `2-summary.md`:239 | 사실 | "… 넣고 뺄 수도 있다 (확인 필요)" → "(둘 다 `CSSStyleSheet` 의 메서드다)" | CSSOM 6.1.2 의 IDL: `unsigned long insertRule(CSSOMString rule, optional unsigned long index = 0);` · `undefined deleteRule(unsigned long index);` | 고침 |
| `2-summary.md`:240 | 사실 | "시트는 그것을 만든 문서에만 채택할 수 있다는 제약이 있다고 알려져 있다 (확인 필요)" → "… 만든 문서(와 그 문서 안의 Shadow Root)에만 … 다른 문서의 채택 목록에 넣으면 `NotAllowedError` 가 난다(CSSOM)" | CSSOM 6.2.3: "If value's constructed flag is not set, or its constructor document is not equal to this DocumentOrShadowRoot's node document, throw a "NotAllowedError" DOMException." | 고침 |
| `2-summary.md`:196 | 확인하지 못함 | "지원하는 브라우저와 버전 — 이 문서에서 다루지 않음 (확인 필요)" 는 그대로 두었다 | 브라우저마다의 첫 지원 판을 1차 출처로 열지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `replace()` 가 Promise 를 돌려주고 교체를 병렬로 한다는 것("In parallel, do these steps … Resolve promise with sheet") · `replaceSync` 가 규칙 전체를 바꾼다는 것("Set sheet's CSS rules to rules") · 질문 여덟과 정답의 맞물림.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### math-motion/12-momentum-inertia

본 것: `2-summary.md` 282줄 · `1-question.md` 147줄 · `3-answer.md` 238줄(667줄).

대조한 출처: Pointer Events 편집자 초안(<https://w3c.github.io/pointerevents/> — 마우스 이벤트의 정의가 이 문서에 들어 있다) · HTML 표준 "Animation frames" · ECMAScript 명세(`Math.hypot`). 산수(9.5 · 9.025 · 8.57 · 190 · `10 × 0.95⁶⁰ ≈ 0.46` · 4.75)는 Node 18 로 다시 계산해 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:67 | 이해 | "잡는 순간 속도를 0 으로 지운다 — 미끄러지던 카드를 잡으면 그 자리에서 멈춰야 하기 때문이다" → "… 지우지 않으면 미끄러지던 카드를 잡았다가 움직이지 않고 놓았을 때, 남아 있던 옛 속도로 다시 미끄러진다" | 정답 코드에서 마찰 · 이동은 `if (!dragging)` 안에만 있어, 잡고 있는 동안은 속도를 지우지 않아도 카드가 선다. 0 으로 지우는 줄이 막는 것은 놓은 뒤의 일이다(정답 5번의 본문과 같은 설명). 질문 5 가 정리 글만으로 풀리게 됐다 | 고침 |
| `2-summary.md`:237 | 사실 | "`mousemove` 가 얼마나 자주 오나 — 브라우저 · 운영체제 — 언어도 표준도 간격을 정하지 않는다(확인 필요)" → "브라우저 · 기기 · 운영체제 — 표준은 이벤트의 빈도를 「구현 · 기기 · 플랫폼마다 다르다」고만 적고 간격을 정하지 않는다" | Pointer Events 초안의 `mousemove`: "The frequency rate of events while the pointing device is moved is implementation-, device-, and platform-specific" | 고침 |
| `2-summary.md`:238 | 사실 | "실제 `number` 가 언젠가 정확히 0 이 되는지는 부동소수점 동작이다(확인 필요)" → "… Node 18 에서 10 에 0.95 를 거듭 곱해 보면 약 1만 4천 번 뒤 `4.4e-323` 에서 더 줄지 않아, 정확히 0 이 되지 않는다(0.5 를 곱하면 0 이 된다)" | Node 18 로 돌린 결과: 0.95 는 14,513번째에서 `4.4e-323` 에 머문다(0.98 은 `1.2e-322`, 0.51 은 `5e-324`, 0.5 · 0.4 는 0). 가장 작은 수들에서는 곱한 값이 반올림되어 제자리로 돌아오기 때문이다. 돌려 본 값만 문장에 적었다 | 고침 |
| `2-summary.md`:279 | 사실 | "Pointer Events(…)와 `setPointerCapture` 를 쓰는 방법이 있다(확인 필요)" → "(확인 필요)" 를 뗌 | Pointer Events 초안: `setPointerCapture()` — "Set pointer capture for the pointer identified by the argument pointerId to the element on which this method is invoked." | 고침 |
| `3-answer.md`:46 | 이해 | "멈추는 계기는 벽 반사의 `bounce` 뿐이다" → "속도를 줄이는 것은 벽 반사의 `bounce` 뿐이다" | `friction` 이 1 일 때 `bounce = -0.5` 는 닿을 때마다 속도를 절반으로 줄일 뿐 멈추게 하지 않는다 | 고침 |
| `3-answer.md`:56 | 이해 | "(뒤 시나리오는 원본에 근거 없음 — 추론)" → "(잡았다가 바로 놓는 시나리오는 …)" | "뒤 시나리오"가 무엇을 가리키는지 글 안에서 알 수 없었다 | 고침 |
| `3-answer.md`:51 | 질문정답(제안) | 정답 5번의 제목 "잡아도 카드가 멈추지 않거나, 잡자마자 엉뚱하게 날아갈 수 있다" 를 "잡았다가 그대로 놓으면 옛 속도로 다시 미끄러진다" 로 바꾸는 안 | 잡고 있는 동안은 관성 계산이 돌지 않으므로 "잡아도 멈추지 않는다"는 코드와 맞지 않는다. 본문은 맞다. 제목 줄이라 고치지 않았다 | 제안 |
| `2-summary.md`:235 · 236 | 확인하지 못함 | `requestAnimationFrame` 이 초당 몇 번 불리는가 · 주사율이 다르면 감속 시간이 달라진다는 줄의 "(확인 필요)" 는 그대로 | HTML 표준의 "Animation frames" 절은 콜백을 모아 두었다 부르는 절차만 적는다. 횟수와 주사율의 관계를 적은 대목은 열지 못했다 | 확인하지 못함 |
| `2-summary.md`:278 · 280 ~ 282 | 확인하지 못함 | "더 들어가면"의 관행 네 줄(시간 기반 감속 · 평균 속도 · 작은 속도 자르기 · `transform` 이동)의 "(확인 필요)" 는 그대로 | 관행을 적은 줄이라 대조할 1차 출처를 정하지 못했다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 등비급수의 합 `v₀ × f / (1 − f)` 와 19배 · "절반 에너지 손실" 주석의 바로잡음(속도 절반이면 에너지는 1/4) · 질문 1 · 2 · 3 의 수.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0(질문정답 제안 1) · 확인하지 못함 2.

### math-motion/13-sine-wave-motion

본 것: `2-summary.md` 339줄 · `1-question.md` 140줄 · `3-answer.md` 219줄(698줄).

대조한 출처: CSS Color 4(<https://www.w3.org/TR/css-color-4/>) 4.3 · ECMAScript 명세(<https://tc39.es/ecma262/multipage/numbers-and-dates.html>) `Math.sin` · HTML 표준 "Animation frames".

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:274 · 289 | 사실 | "360 을 넘는 hue 를 한 바퀴 돌려 해석한다는 주석의 설명은 CSS 의 각도 처리에 기댄 것이다 (확인 필요)" · 표의 "CSS 색 규칙 (확인 필요)" → "… CSS 의 규칙과 맞는다 — CSS 는 hue 를 0 이상 360 미만으로 정규화하므로 372 는 12 와 같은 색이다" · "CSS 색 규칙(CSS Color 4) — hue 는 0 이상 360 미만으로 정규화된다" | CSS Color 4 4.3: "This number is normalized to the range [0,360). For example, in hsl(-540 0 0) or hsl(540 0 0), the <hue> component is normalized to 180 degrees." | 고침 |
| `2-summary.md`:285 | 사실 | "소수 끝자리 정확도는 엔진마다 근사일 수 있다 (확인 필요)" → "명세는 결과를 「구현이 근사한 값」이라고만 적어, 소수 끝자리는 엔진마다 다를 수 있다" | ECMAScript `Math.sin ( x )`: "Return an implementation-approximated Number value representing the sine of ℝ(n)." | 고침 |
| `2-summary.md`:240, `3-answer.md`:54 | 이해 | "1초에 각도가 1000배 커져" → "각도가 1000배 빨리 커져" | 1초 동안 각도가 1000배가 되는 것이 아니라, 커지는 빠르기가 1000배다(같은 글의 「동작 방식 (6)」은 "1000배 빨리"라고 적는다) | 고침 |
| `2-summary.md`:335 ~ 339 | 확인하지 못함 | "더 들어가면"의 다섯 줄(원 운동 · 각도 누적 · 감쇠 진동 · `transform` 이동 · 푸리에 급수)의 "(확인 필요)" 는 그대로 | 수학의 성질과 관행을 적은 줄이다. 틀린 곳은 보지 못했으나 출처를 열어 대조하지는 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 물결이 왼쪽으로 흐른다는 풀이(`sin(ωt + kx)` 꼴은 x 가 줄어드는 쪽으로 간다) · 주기 `2π / frequency` 와 3.14초 · `scale` 의 범위 0.4 ~ 1.0 · hue 의 최댓값 372 · 진폭 40 · 80 일 때의 범위(85 ~ 165 · 45 ~ 205) · 칸의 가운데 0.02 ~ 0.98.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### math-motion/18-magnetic-effect

본 것: `2-summary.md` 312줄 · `1-question.md` 152줄 · `3-answer.md` 231줄(695줄).

대조한 출처: CSSOM View 편집자 초안(<https://drafts.csswg.org/cssom-view-1/>) `getClientRects()` · CSS Transforms 1(<https://drafts.csswg.org/css-transforms-1/>).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:308 | 사실 | "`getBoundingClientRect` 는 `transform` 이 적용된 뒤의 상자를 돌려준다(확인 필요). 그렇다면 … 끌림이 공식보다 약간 줄어드는 되먹임이 생긴다(확인 필요)" → "… 돌려준다(CSSOM View · CSS Transforms). 그래서 … 끌림이 (3) 의 공식과 조금 달라지는 되먹임이 생긴다. … 60 떨어진 곳에서는 10.5 가 아니라 약 10.2 로 줄고, 100 떨어진 곳에서는 5.8 이 아니라 약 7.4 로 는다(브라우저 실측이 아니라 같은 식을 되풀이 계산한 값)" | CSSOM View: "Apply the transforms that apply to the element and its ancestors." · CSS Transforms: "Transforms are also taken into account when computing client rectangles exposed via … getClientRects() and getBoundingClientRect()". "약간 줄어든다"는 늘 맞지 않는다 — 정답 코드의 식을 한 축으로 옮겨 Node 18 로 되풀이 계산하니(마우스가 그 자리에서 계속 이벤트를 낸다고 두고) 거리 10 · 30 · 60 에서는 줄고(3.21 → 2.47 · 7.88 → 6.59 · 10.50 → 10.20) 90 · 100 · 110 에서는 는다(7.87 → 9.24 · 5.83 → 7.40 · 3.21 → 4.45). 버튼이 다가가면 `factor` 가 커지기 때문이다. 이 값은 이벤트가 계속 올 때의 것이라 그 조건을 본문에도 적었다 — 이벤트가 한 번뿐이면 목표는 공식의 값 그대로다 | 고침 |
| `3-answer.md`:54 | 질문정답(제안) | "좌표와 거리는 JS 의 `mousemove` 이벤트(…)로만 얻는다" 의 "로만" 을 "같은 포인터 이벤트로 얻는다" 로 푸는 안 | `pointermove` 로도 같은 좌표를 얻는다. 원본의 팁("JS mousemove 가 필요")을 옮긴 문장이고 CSS 만으로는 안 된다는 뜻은 맞아 고치지 않았다 | 제안 |
| `2-summary.md`:309 · 311 · 312 | 확인하지 못함 | 주사율과 `t` 보정 · 창 밖으로 나갈 때의 `mouseleave` · 터치 기기와 `prefers-reduced-motion` 의 "(확인 필요)" 는 그대로 | 출처를 열지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 끌림의 최댓값이 거리 60 에서 10.5 · 거리 119 에서 `119 × 0.35 = 41.65` · `lerp` 의 1.5 · 2.775 · readout 문자열(`(10.5).toFixed(1)` · `(0).toFixed(1)` · `(0.5).toFixed(2)` 를 Node 18 로 확인) · 인라인 그림자가 `else` 에서 지워지지 않는다는 풀이(정답 코드에 그 줄이 없다).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0(질문정답 제안 1) · 확인하지 못함 1.

### 이 영역에서 되풀이되는 꼴

- 글이 스스로 "(확인 필요)" · "알려져 있다"로 남겨 둔 줄이 주제마다 다섯 ~ 열 개 있다. 표준에 답이 있는 것(CSSOM · CSS Color · ECMAScript)은 한 번 열면 확정된다. 관행을 적은 줄은 그대로 둔다.
- 원본 주석을 옮긴 풀이는 수치는 맞는데 "왜"가 코드와 어긋나는 곳이 있다(잡는 순간 속도를 지우는 까닭 · 되먹임의 방향). 기준 코드의 식을 작은 스크립트로 옮겨 돌려 보면 드러난다.
