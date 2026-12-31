# playground/animation — 학습 글 검증 기록

- 무엇을: `playground/animation/` 의 두 주제를 주제마다 `2-summary.md` · `1-question.md` · `3-answer.md` 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 갈래에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(CSS Motion Path 초안 · WHATWG HTML 표준의 캔버스와 애니메이션 프레임 절 · CSS Transforms · W3C Pointer Events · MDN 원문)를 `curl` 로 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 글이 "실행하지 않음"으로 둔 예제는 headless Chrome 159 와 Node 18 로 돌려 수와 좌표를 쟀다(Firefox 는 이 기계에서 headless 로 뜨지 않아 재지 못했다). 정답 글의 코드는 `_source/` 의 원본 항목과 기계로 견줬다.
- 지킨 것: 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록은 그대로다. 질문의 글과 정답 글은 한 곳도 고치지 않았다. 구조는 고치지 않고 제안으로 남겼다. 글에 남아 있던 `(확인 필요)` 표식은 출처나 실행으로 확인한 것만 출처로 바꿨고, 확인하지 못한 것은 표식을 그대로 뒀다.

## 묶음 01 (advanced-effects 01 · 12) — 기준 `b782cfc3`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(이 검사기는 `playground/` 를 보지 않는다). `check_question_form.py --all` 통과. 불변식 1 의 기계 확인 — 두 주제 모두 제목 줄의 diff 없음 · 질문과 정답의 번호 줄 수 같음(01: 질문 파일 20 · 정답 10, 12: 질문 파일 15 · 정답 8) · 파일 목록 같음.

### advanced-effects/01-particle-field

본 것: `2-summary.md` 338줄 · `1-question.md` 162줄 · `3-answer.md` 325줄.

실행으로 확인한 것(고치지 않음): 원본의 갱신 식을 Node 로 옮겨 돌렸다. 0.98⁶⁰ = 0.2976 · 쌍의 수 3160 과 19900(6.30배) · `(-999,-999)` 에서 `(0,0)` 까지 1412.8 이 글과 같다. 위치를 가두는 줄을 빼면 마우스가 민 점이 벽 밖에서 방향만 바꾸며 끝까지 갇혔고(씨앗 셋에서 80개 가운데 29 ~ 41개), 그 줄이 있으면 0개였다 — 「어디서 틀리나 7」과 정답 9 가 맞다. 마우스를 대지 않으면 가두는 줄이 없어도 갇힌 점이 없었다(글의 "갇힐 수 있다"는 한정이 맞다). 정답 글의 주석판 스크립트와 원본 조각은 `_source/animation/advanced-effects.json` 의 `particle-field` 와 글자가 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:154 | 이해 | "마우스와 점이 정확히 겹치면 `dx / dist` 가 `0 / 0` 이 되어 `NaN` 이 되고, 그 점의 위치가 망가진다" → 앞에 "이 조건이 없으면" 을 붙임 | 바로 윗줄이 "`dist > 0` 은 0 으로 나누기를 막는다" 라, 조건이 있는데도 망가진다고 읽힌다 | 고침 |
| 2-summary:178 | 이해 | (없음) → "여기서 투명도는 `rgba()` 의 넷째 값(알파)이다 — 0 이면 완전히 투명하고, 클수록 선이 진하다" 한 줄 | 그림이 "투명도 0.5 = 가장 진함 · 0 = 선 없음" 이라 낱말의 뜻과 거꾸로 읽힌다. [CSS Color 4](https://www.w3.org/TR/css-color-4/) "00 represents a fully transparent color and ff represent a fully opaque color" | 고침 |
| 2-summary:270 | 사실 | "`NaN` 은 이후 모든 계산을 `NaN` 으로 만들어 그 점이 사라진 것처럼 된다" → "한 번 `NaN` 이 된 속도와 위치는 뒤의 프레임에서도 계속 `NaN` 이다. 좌표가 `NaN` 이면 거리 비교가 모두 거짓이라 선이 이어지지 않고, 캔버스는 `NaN` 좌표의 원을 그리지 않는다. 그래서 그 점은 화면에서 사라진다" | [HTML 표준 캔버스 절](https://html.spec.whatwg.org/multipage/canvas.html) "If any of the arguments are infinite or NaN, then return" · headless Chrome 159 에서 `arc(NaN, NaN, …)` 뒤 칠해진 픽셀 0개. "모든 계산" 은 그 점의 계산만이다 | 고침 |
| 2-summary:292 | 사실 | "보장 없음 — 브라우저와 화면에 달렸다 (확인 필요)" → "보장 없음 — 대개 화면의 주사율(초당 화면을 새로 그리는 횟수)을 따른다(MDN 링크)" | [MDN requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) "The frequency of calls to the callback function will generally match the display refresh rate" | 고침 |
| 2-summary:337 | 사실 | "캔버스를 격자 칸으로 나눠 같은 칸과 이웃 칸의 점끼리만 비교하면 모든 쌍 비교를 줄일 수 있다 (확인 필요)" → 칸의 한 변이 `CONNECT_DIST` 이상 · 이웃은 대각선 포함 · 칸이 캔버스보다 충분히 작고 점이 고르게 퍼져 있을 때라는 조건을 넣음(칸의 크기 조건은 출처 대조에서 더했다) | Node 로 돌림: 한 변 80 이면 빠뜨린 쌍 0(점 80 · 200 · 1000개), 비교 수 3160 → 1003 · 19900 → 6502. 한 변 40 이면 2730쌍 가운데 799쌍을 빠뜨린다. 점을 40×40 안에 몰면 비교 수가 19900 그대로다. 점 200개를 고르게 퍼뜨려도 칸의 한 변이 150 이면 15713, 400(캔버스의 폭)이면 19900 그대로다 | 고침 |
| 2-summary:338 | 사실 | "많은 브라우저가 보이지 않는 탭에서는 … 멈추거나 늦춘다 (확인 필요)" → "대부분의 브라우저는 뒤로 가려진 탭이나 숨은 `<iframe>` 에서 … 멈춘다(MDN 링크)" | 같은 MDN 글 "calls are paused in most browsers when running in background tabs or hidden `<iframe>`s" — "늦춘다" 는 출처에 없다 | 고침 |
| 2-summary:339 | 사실 | `devicePixelRatio` 줄의 "(확인 필요)" → MDN 링크 | [MDN devicePixelRatio](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio) "Correcting resolution in a `<canvas>`" 절 | 고침 |
| 2-summary:340 | 사실 | 시각 인자 줄의 "(확인 필요)" → "그러지 않으면 주사율이 높은 화면에서 더 빨리 움직인다(MDN 링크)" | 같은 MDN 글 "otherwise, the animation will run faster on high refresh-rate screens" | 고침 |
| 2-summary:341 | 사실 | "`pointermove` 를 쓰면 터치 입력도 함께 받을 수 있다 (확인 필요)" → "마우스뿐 아니라 펜과 터치 입력도 함께 받을 수 있다(MDN 링크)" | [MDN Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events) "pointing input devices such as a mouse, pen/stylus or touch" · [W3C Pointer Events](https://www.w3.org/TR/pointerevents3/) 머리말 | 고침 |
| 2-summary:241 · 295 | 사실 | "200개 이하 권장 … (확인 필요)" | 원본 팁의 수다. 기계와 브라우저마다 다른 값이라 출처로 확인할 수 없고 재지 않았다 — 표식을 그대로 둠 | 확인하지 못함 |
| 2-summary 「어디서 틀리나」 1 · 2 | 구조 | 1(점을 너무 많이)과 2(O(n²) 을 잊는다)가 같은 수(80 → 3160 · 200 → 19900)와 같은 원본 팁을 나눠 적는다 — 한 절로 합치는 안 | 두 절의 본문이 서로를 되풀이한다. 절의 제목과 수가 바뀌므로 고치지 않음 | 제안 |
| 1-question:32 · 93 | 구조 | 질문 2 와 실습 요구 7 의 "알파(투명도)" · "투명도" 를 "알파(클수록 진하다)" 로 바꾸는 안 | 값이 클수록 불투명한데 낱말은 투명도다. 뜻은 통하고 정리 글에 풀이를 넣었으므로 질문의 글은 고치지 않음(불변식 2) | 제안 |

문장 다듬기: 0줄 — 한 문장 한 줄의 짧은 글이라 고칠 곳을 찾지 못했다.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### advanced-effects/12-css-motion-path

본 것: `2-summary.md` 296줄 · `1-question.md` 126줄 · `3-answer.md` 215줄.

실행으로 확인한 것(고치지 않음): 원본 예제를 headless Chrome 159 에서 `offset-distance` 를 값마다 고정해 요소의 중심을 쟀다. 0% (30,100) · 25% (150,40) · 50% (270,100) · 75% (150,160) · 100% (30,100) 이고 SVG `getPointAtLength` 의 값과 같다(경로 길이 586.2) — 「동작 방식 (2)」의 표와 정답 1 · 2 가 맞다. 무대를 600×400 으로 키우면 점선은 (60,80) ~ (540,320) 으로 두 배가 되고 요소는 원래 좌표 그대로였다 — 정답 6 이 맞다. `offset-rotate: auto` 의 방향은 0% 위 · 25% 오른쪽 · 50% 아래 · 75% 왼쪽 — 「동작 방식 (3)」의 그림이 맞다. 정답 글의 원본 조각은 `_source/` 의 `css-motion-path` 와 글자가 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:201 | 이해 | "제어점 둘을 지나는 쪽으로 휜 3차 베지어" → "제어점 둘 쪽으로 끌려 휜 3차 베지어" | 같은 글 68줄 · 「핵심 문장」 5 가 "곡선이 제어점을 지나가지는 않는다" 고 적는다 — "지나는" 이 어긋난다 | 고침 |
| 2-summary:223 | 사실 | "여기에 다른 값을 주면 경로 원점이 어디로 잡히는지가 달라질 수 있다 (확인 필요)" → headless Chrome 159 로 잰 값(`top: 50px; left: 20px` 에서 0% 지점이 (50,150))과 "이 브라우저 하나의 관찰" 이라는 한정 | 실행: 네 지점 모두 (20,50) 만큼 옮겨졌다 | 고침 |
| 2-summary:248 | 사실 | "CSS Motion Path 명세 (확인 필요)" → 명세의 `offset-distance` 절 링크 | [CSS Motion Path](https://drafts.csswg.org/motion-1/#offset-distance-property) "Percentages are relative to the total length of the offset path" | 고침 |
| 2-summary:249 | 사실 | "CSS Motion Path 명세 (확인 필요)" → "MDN `path()` — 경로 안의 길이는 px 로 읽는다" | [MDN path()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path) "all the lengths in the path are implicitly defined in pixel (px) units" · 위의 600×400 실행. Motion Path 명세에는 `path()` 의 단위 문장이 없어(`url()` 쪽에만 "units being 1px in size") 근거의 이름을 바꿨다 | 고침 |
| 2-summary:293 | 사실 | `offset-rotate` 초기값 줄의 "(확인 필요)" → 명세 링크 | 같은 명세 `offset-rotate` "Initial: auto" · Chrome 159 의 계산값 `auto 0deg` | 고침 |
| 2-summary:294 | 사실 | `auto 45deg` · `0deg` 줄의 "(확인 필요)" → "같은 명세의 `offset-rotate` 절" | "If specified with an `<angle>`, the angle is added to the rotation component" | 고침 |
| 2-summary:295 | 사실 | "`offset-anchor` 가 정하며, 기본은 요소의 가운데 쪽이다 (확인 필요)" → "초기값 `auto` 는 `transform-origin` 의 점을 쓰므로, `transform-origin` 을 바꾸지 않았으면 요소의 한가운데다(명세 링크)" | 같은 명세 `offset-anchor` "auto: The anchor point is the same as the point indicated by transform-origin" · [CSS Transforms 1](https://www.w3.org/TR/css-transforms-1/) `transform-origin` "Initial: 50% 50%" · 위 실행에서 요소의 중심이 경로 위에 놓임 | 고침 |
| 2-summary:296 | 사실 | `circle()` · `ray()` 줄의 "(확인 필요)" → 명세 링크 | 같은 명세 `<offset-path> = <ray()> \| <url> \| <basic-shape>` | 고침 |
| 2-summary:297 | 사실 | "`offset-*` 이동은 `transform` 과 함께 적용되어, 따로 준 `scale` 등과 겹쳐 쓸 수 있다 (확인 필요)" → "`offset-*` 이 만드는 이동과 회전은 `transform` 과 따로 계산해 겹쳐 적용하므로, `transform: scale(…)` 등과 함께 쓸 수 있다(같은 명세의 1.1절)" | 같은 명세 1.1 "layered after the individual transform properties (translate/rotate/scale …) and before the transform property" | 고침 |
| 2-summary:289 | 문장 | "`4 4` 는 4 그리고 4 쉬기" → "`4 4` 는 4 만큼 긋고 4 만큼 쉰다는 뜻이다" | 명사로 끊긴 문장 | 고침 |
| 2-summary:223 | 사실 | `top` · `left` 가 궤적을 옮기는 것이 다른 브라우저에서도 같은가 | Firefox 로 재지 못했다. 명세는 `offset-position: auto` 를 "to allow a path() to start relative to the element's own position" 이라 적어, 초기값(`normal`)에서 요소의 자리를 기준으로 삼는 것이 명세의 뜻인지 가리지 못했다 — 그래서 글에는 한 브라우저의 관찰로만 적음 | 확인하지 못함 |
| 2-summary:241 · 251 | 사실 | "이모지 글리프가 원래 어느 쪽을 향해 그려졌는지는 글꼴마다 다르다 (확인 필요)" | 글꼴의 그림을 정하는 1차 출처를 찾지 못했다 — 표식을 그대로 둠 | 확인하지 못함 |
| 2-summary 「더 들어가면」 | 구조 | 한 줄을 더하는 안: 명세는 끝 명령이 `Z` 인 경로만 닫힌 고리로 다루고, 이 글의 경로처럼 끝점만 출발점과 같은 경로는 `offset-distance` 가 0% ~ 100% 로 잘린다 | 같은 명세 2.2.1 "closed loops only if the final command in the path list is a closepath command" · 실행: 150% 와 -10% 가 100% · 0% 지점에 머묾. 글의 "닫힌 경로"(끝점 = 출발점)는 글 안에서 한결같고 0% → 100% 에서는 결과가 같아 본문은 고치지 않음 | 제안 |
| 2-summary 「동작 방식 (3)」 | 구조 | 한 줄을 더하는 안: `auto` 는 요소가 움직이는 쪽이 아니라 경로가 그려진 쪽을 본다 — `alternate` 로 되돌아올 때는 뒤를 보고 간다(「동작 방식 (4)」 끝의 막대 예가 `alternate` 를 쓴다) | 같은 명세 "the offset path's direction at the offset position" | 제안 |

문장 다듬기: 1줄(위 표의 289줄).

갈래별 수: 사실 8 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 2 · 확인하지 못함 2.
