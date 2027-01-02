# playground/css — 학습 글 검증 기록

- 무엇을: `playground/css/` 의 주제를 다섯씩 묶어, 주제마다 `2-summary.md` · `1-question.md` · `3-answer.md` 를 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(CSSWG 편집자 초안 · W3C CSS 2 · OpenType 명세 · MDN 원문과 호환 자료 `mdn/browser-compat-data`)를 `curl` 로 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 글의 예제는 브라우저 화면에서 보는 것이라 돌리지 않았고(글도 "실행하지 않음"이라 밝힌다), 명세의 문법 · 초기값 · 알고리즘과 대조했다.
- 지킨 것: 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록은 그대로다. 질문의 글은 틀렸거나 답이 지금의 사실과 어긋난 것만 고쳤고, 고친 곳은 주제마다의 표에 적었다. 구조는 고치지 않고 제안으로 남겼다. 글이 `(확인 필요)` 로 남겨 둔 줄은 출처로 확인한 것만 표시를 떼고(틀린 곳은 고쳐), 열지 못한 것은 그대로 두었다.

## 묶음 01 (at-rules 12 ~ 15 · box-model 17) — 기준 `8f8ba0c5a`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 387 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

### at-rules/12-counter-style

본 것: `2-summary.md` 290줄 · `1-question.md` 129줄 · `3-answer.md` 173줄(592줄).

대조한 출처: CSS Counter Styles Level 3 편집자 초안 <https://drafts.csswg.org/css-counter-styles-3/> · MDN 호환 자료 `css/at-rules/counter-style.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:283 ~ 284 | 사실 | "지정하지 않으면 `decimal` 이 폴백이 된다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고, "폴백이 만드는 것은 번호의 문자열뿐이고 `prefix` · `suffix` 는 원래 스타일의 것이 붙는다 — `fixed` 예의 다섯째 마커는 `5` 뒤에 원래 `suffix` 인 공백"을 한 줄 덧붙임 | `fallback` 의 "Initial: decimal". "Note: prefix and suffix don't play a part in this algorithm. … This also implies that the prefix and suffix always come from the specified counter-style, even if the actual representation is constructed by a fallback style." 정리 글 (3)의 "폴백 스타일이 마커를 만든다"만 읽으면 `5.` 이 나온다고 오해할 수 있다 | 고침 |
| `2-summary.md`:286 | 사실 | `suffix` 기본값 `". "` (확인 필요) → 확인 표시를 떼고 `prefix` 의 기본값(빈 문자열)을 덧붙임 | `suffix` "Initial: \". \"" · `prefix` "Initial: \"\"" | 고침 |
| `2-summary.md`:285 · 287 · 288 · 289 | 사실 | `range` 밖은 폴백 · `numeric` · `alphabetic` · 그 밖의 `system` 값과 디스크립터의 (확인 필요) → 확인 표시를 뗌(`numeric` 에 "첫 심볼이 0", `alphabetic` 에 "0 에 해당하는 심볼이 없다"를 덧붙임) | "If a counter style is used to represent a counter value outside of its ranges, the counter style instead drops down to its fallback counter style." · "The first counter symbol in the list is interpreted as the digit 0" · "Alphabetic numbering systems do not contain a digit representing 0" · `system` 의 값 문법 `cyclic \| numeric \| alphabetic \| symbolic \| additive \| [fixed <integer>?] \| [ extends <counter-style-name> ]` | 고침 |
| `2-summary.md`:290 | 사실 | "`decimal` · `disc` 같은 일부 내장 이름은 덮어쓸 수 없다고 알려져 있다 (확인 필요)" → 덮어쓸 수 없는 이름 여섯(`decimal` · `disc` · `circle` · `square` · `disclosure-open` · `disclosure-closed`)을 적고 확인 표시를 뗌 | "Certain non-overridable counter styles — specifically, decimal or any of the predefined symbolic counter styles (<symbolic-glyph>) — cannot be defined by an @counter-style rule; any rule that attempts to do so is invalid and ignored." · "The keyword none … is not a valid <counter-style-name>." | 고침 |
| `2-summary.md`:291 | 사실 | "`counter()` 함수의 둘째 인자로도 쓸 수 있다 (확인 필요)" → "`counter()` · `counters()` 함수에서도 이름으로 쓸 수 있다 — 이때 `prefix` · `suffix` 는 붙지 않는다" | "the prefix and suffix aren't part of the string returned by the counter() or counters() functions." | 고침 |
| `2-summary.md`:241 | 낡음 | "브라우저 구현 (확인 필요)" → "MDN 호환 자료(2026-12 확인)로는 Chrome 91 · Firefox 33 · Safari 17 부터" | `css/at-rules/counter-style.json` 의 `version_added`(`speak-as` 만 Safari 미지원) | 고침 |
| `2-summary.md`:111 ~ 113 · `3-answer.md` 2번 | 구조(제안) | (3)의 본문에 "폴백은 따로 정하지 않으면 `decimal` 이라 다섯째 마커는 숫자 5 다"를 올리는 안 — 지금은 "다른 모양의 마커"라고만 적혀 질문 2 의 답이 "폴백 스타일"에서 멈춘다 | 위와 같은 대목. 본문의 큰 줄기를 바꾸는 일이라 「더 들어가면」에만 적었다 | 제안 |
| `2-summary.md`:231 | 확인하지 못함 | "왼쪽 여백을 좁히면 마커가 들어갈 자리가 모자랄 수 있다 (확인 필요)" | 바깥 마커의 넘침은 화면으로 봐야 한다 — 돌리지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `cyclic` 의 순환("cycles repeatedly through its provided symbols") · `fixed` 가 한 번씩 쓰고 폴백으로 넘김("runs through its list of counter symbols once, then falls back") · `range: auto` 가 `cyclic` · `fixed` 에서 무한 범위 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### at-rules/13-page

본 것: `2-summary.md` 249줄 · `1-question.md` 96줄 · `3-answer.md` 173줄(518줄).

대조한 출처: CSS Paged Media Level 3 편집자 초안 <https://drafts.csswg.org/css-page-3/> · CSS Fragmentation Level 3 <https://drafts.csswg.org/css-break-3/> · MDN `@page` 원문 · MDN 호환 자료 `css/at-rules/page.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:116 · 249, `3-answer.md` 5번 | 사실 | "`:blank` — 빈 페이지(내용이 없는 페이지)" → "강제 페이지 나누기 때문에 끼어든, 내용이 없는 페이지" + 「더 들어가면」에 한 줄 | "The :blank pseudo-class matches content-empty pages that appear as a result of forced page breaks. Only the left, right, recto and verso values of the break-before and break-after properties can generate pages that match :blank." 앞의 글은 원문보다 넓었다 | 고침 |
| `2-summary.md`:197 ~ 199, `3-answer.md` 5번 | 사실 | "`:left` 는 짝수, `:right` 는 홀수"에 "왼쪽에서 오른쪽으로 넘기는 문서의 경우 — 오른쪽에서 왼쪽으로 넘기는 문서는 뒤바뀐다"를 덧붙임 | "In documents with a left-to-right page progression the first page of the document is a right page, and vice versa." · "Arabic and vertically-set Japanese pages typically progress from right to left." MDN 의 예도 주석으로 "even-numbered" · "odd-numbered" 라 적지만 조건 없이 늘 그런 것은 아니다 | 고침 |
| `2-summary.md`:246 · 247 | 사실 | 이름 붙은 페이지 · `A4 landscape` 의 (확인 필요) → 확인 표시를 떼고, Safari 가 방향 키워드를 지원하지 않는다는 것을 덧붙임 | `page` 속성 "Value: auto \| <custom-ident>" · `size` "<length [0,∞]>{1,2} \| auto \| [ <page-size> \|\| [ portrait \| landscape ] ]" · `css/at-rules/page.json` 의 `size` 아래 `landscape` · `portrait` 가 Safari `false`(Chrome 15 · Firefox 95) | 고침 |
| `2-summary.md`:251 | 사실 | "`page-break-*` 는 `break-*` 로 대체되는 흐름이다 (확인 필요)" → "지금은 `break-*` 의 옛 별칭으로 남아 있다" | css-break-3 "UAs that conform to [CSS2] must alias the page-break-before, page-break-after, and page-break-inside properties … by treating the page-break-* properties as legacy shorthands for the break-* properties" | 고침 |
| `2-summary.md`:208 · 248 | 낡음 | 지원 범위의 (확인 필요) → `size` 는 Chrome 15 · Firefox 95 · Safari 18.2 부터, 여백 상자(`@top-center` 등)는 Chrome 131 부터만(2026-12 확인) | `css/at-rules/page.json` 의 `version_added`(여백 상자는 Firefox · Safari `false`) | 고침 |
| `1-question.md` 5번 | 구조(제안) | 질문에 "왼쪽에서 오른쪽으로 넘기는 문서에서"를 넣는 안 — 조건이 없으면 답이 둘이 될 수 있다. 글이 한국어 가로쓰기를 전제로 하고 정리 글과 정답에 조건을 적었으므로 질문은 고치지 않았다 | 위의 Page Progression 대목 | 제안 |
| `2-summary.md`:207 · 250 | 확인하지 못함 | macOS 의 단축키 · 인쇄 대화상자가 `@page` 보다 우선하는 경우 | 브라우저의 인쇄 화면 동작이라 명세로는 판정할 수 없다 — 돌리지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `@page :first` 가 선언한 속성만 덮어쓰는 것(캐스케이드) · 이름 · 의사 클래스 없는 `@page` 가 모든 페이지에 적용 · `break-before` · `break-after` 가 페이지 나누기를 맡는 것 · 질문 1 ~ 4 · 6 · 7 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### at-rules/14-color-profile

본 것: `2-summary.md` 223줄 · `1-question.md` 94줄 · `3-answer.md` 145줄(462줄).

대조한 출처: CSS Color Level 5 편집자 초안 <https://drafts.csswg.org/css-color-5/> · CSS Color Level 4 의 변환 표본 코드 <https://drafts.csswg.org/css-color-4/> · Media Queries Level 5 <https://drafts.csswg.org/mediaqueries-5/> · MDN `@color-profile` 원문(`mdn/content`).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:186 · 166 | 낡음 | "`@color-profile` 을 브라우저가 실제로 처리한다 — 지원 범위는 (확인 필요)" → "MDN 은 이 규칙을 지원하는 브라우저가 아직 없다고 적는다(2026-12 확인)" — 「어디서 틀리나 3」에도 한 줄 | MDN `@color-profile` 원문 "Browser compatibility — Currently, no browsers support this feature." 호환 자료 저장소에도 이 규칙의 항목이 없다 | 고침 |
| `2-summary.md`:185 | 사실 | "P3 의 파랑 기준점은 sRGB 와 거의 같아서 … 계산해 봐야 한다 (확인 필요)" → "명세의 변환 행렬로 계산하면 sRGB 값이 약 (-0.083, 0.508, 1.035) — 빨강이 0 아래, 파랑이 1 위라 sRGB 영역 밖이 맞다" | css-color-4 표본 코드의 `lin_P3_to_XYZ` · `XYZ_to_lin_sRGB` 행렬을 작은 스크립트로 옮겨 `color(display-p3 0.2 0.5 1)` 을 계산했다(선형 값 -0.0076 · 0.2217 · 1.0808 → 감마 뒤 -0.0831 · 0.5081 · 1.0347). 원본 주석("sRGB 영역을 넘는 선명한 파랑")이 맞다 | 고침 |
| `2-summary.md`:221 · 223 · 224 | 사실 | `rendering-intent` 의 네 값 · `device-cmyk` 이름 · `color-gamut: p3` 의 (확인 필요) → 확인 표시를 뗌(`rendering-intent` 의 기본값 · `color-gamut` 의 값 셋을 덧붙임) | `@color-profile = @color-profile [<dashed-ident> \| device-cmyk] { <declaration-list> }` · `rendering-intent` "Value: relative-colorimetric \| absolute-colorimetric \| perceptual \| saturation — Initial: relative-colorimetric" · `color-gamut` "Value: srgb \| p3 \| rec2020" | 고침 |
| `2-summary.md`:70 ~ 77 · `1-question.md` 6번 | 구조(제안) | (2)의 "결과: brand 색 공간 기준의 색으로 배경이 칠해진다"와 질문 6("`@color-profile` 을 써야 하는 경우")은 명세대로의 동작이다 — 지금 브라우저에서는 `color(--brand …)` 선언이 받아들여지지 않으므로, (1)의 머리에 "명세에는 있으나 브라우저가 아직 구현하지 않았다"를 올리는 안 | 위의 MDN 대목 | 제안 |
| `2-summary.md`:222 | 확인하지 못함 | "담지 못하는 색은 가까운 색으로 맞춘다 — 방식은 브라우저마다 다를 수 있다 (확인 필요)" | 브라우저마다의 실제 방식은 화면으로 재야 한다 — 돌리지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 이름이 `--` 로 시작(`<dashed-ident>`) · `src` 가 `<url>` · `color()` 의 첫 자리가 색 공간 이름 · `--display-p3` 과 `display-p3` 이 다른 이름 · 질문 1 ~ 7 의 답(5 · 7번은 글이 스스로 "추론"이라 밝힌다).

갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### at-rules/15-font-palette-values

본 것: `2-summary.md` 229줄 · `1-question.md` 98줄 · `3-answer.md` 157줄(484줄).

대조한 출처: CSS Fonts Level 4 편집자 초안 <https://drafts.csswg.org/css-fonts-4/> · OpenType 명세 CPAL <https://learn.microsoft.com/en-us/typography/opentype/spec/cpal> · MDN 호환 자료 `css/at-rules/font-palette-values.json` · `css/properties/font-palette.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:125 · 202, `3-answer.md` 4번 | 사실 | "팔레트 정의는 반드시 하나의 대상 폰트 패밀리에 묶인다" → "대상 폰트 패밀리를 반드시 적는다 — `font-family` 가 빠지면 규칙 전체가 무시된다(쉼표로 여럿을 적을 수는 있지만 일반 이름은 못 쓴다)" · 핵심 문장과 정답의 "한 폰트" · "하나의 대상 폰트" → "대상 폰트" | `font-family` 서술자 "Value: <font-family-name>#" · "@font-palette-values rules require a font-family descriptor; if it is missing, the @font-palette-values rule is invalid and must be ignored entirely." · "rules that include generic fonts in the list of font families are syntax errors" | 고침 |
| `2-summary.md`:151 · 226 | 사실 | `base-palette` 의 값 "0 이상의 정수" → "(또는 `light` · `dark`)" + 「더 들어가면」에 뜻을 덧붙임 · `font-palette` 키워드의 (확인 필요)를 뗌 | `base-palette` "Value: light \| dark \| <integer [0,∞]>" · "This keyword identifies the first available palette in the font file marked this way. … this value behaves as 0." · `font-palette` "normal \| light \| dark \| <palette-identifier> \| <palette-mix()>" | 고침 |
| `2-summary.md`:227 | 사실 | "`base-palette` 를 생략하면 0번에서 출발한다고 알려져 있다 (확인 필요)" → "생략하거나 폰트에 없는 번호를 적으면 0번 팔레트에서 출발한다" | "If this descriptor is not present in the @font-palette-values, or if the font does not contain a palette at the index of the value of base-palette, it behaves as if 0 were specified." | 고침 |
| `2-summary.md`:225 | 사실 | CPAL · COLR 의 (확인 필요) → 확인 표시를 떼고 "OpenType-SVG 글리프는 색을 글리프 안에 직접 적을 수도 있어 그런 색은 팔레트로 바꾸지 못한다"를 덧붙임 | "In fonts that have a COLR table, the CPAL table is required, and contains all the font-specified colors used by multicolored glyphs." · "SVG glyph descriptions can also include color specifications directly, however. Thus, the CPAL table is optional for fonts with an SVG table." "바꾸지 못한다"의 근거: "The SVG glyph descriptions can express their own explicit or \"hard-coded\" colors as well. These are not related to color variables and thus do not vary by palette selection." | 고침 |
| `2-summary.md`:186 | 낡음 | 지원 범위 (확인 필요) → Chrome 101 · Firefox 107 · Safari 15.4 부터(2026-12 확인) | 두 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:28 · 130 ~ 146 | 구조(제안) | 그림과 데모가 'Noto Color Emoji' 에 "내장 팔레트 0 · 1"과 "[0]빨강 [1]초록"이 있는 것처럼 그린다 — 이 폰트의 팔레트 수와 색 번호는 글 스스로 확인 필요라 적은 것이므로, 그림의 폰트 이름을 가상의 이름으로 바꾸거나 "예를 들어"를 붙이는 안 | 글의 「구현 세부사항 대 언어 보장」 표의 셋째 줄 | 제안 |
| `2-summary.md`:185 · 228 · 229 | 확인하지 못함 | 'Noto Color Emoji' 의 팔레트 수 · 형식에 따른 교체 가능 여부 · 비트맵 글리프 | 폰트 파일을 열어 보지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 이름이 `--` 로 시작 · `override-colors` 의 문법(`[ <integer [0,∞]> <color> ]#`) · 적지 않은 번호는 출발 팔레트의 색 · "This palette will only ever be applied to the fonts with these family names." · 질문 1 ~ 7 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 3.

### box-model/17-padding-inline

본 것: `2-summary.md` 254줄 · `1-question.md` 95줄 · `3-answer.md` 148줄(497줄).

대조한 출처: CSS Logical Properties Level 1 <https://drafts.csswg.org/css-logical-1/> · CSS Box Model Level 4 <https://drafts.csswg.org/css-box-4/> · CSS Writing Modes Level 4 <https://drafts.csswg.org/css-writing-modes-4/> · CSS 2 「Visual formatting model details」 <https://www.w3.org/TR/CSS2/visudet.html> · MDN 호환 자료 `css/properties/padding-inline.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:251 | 사실 | "`direction: rtl` 이면 start 가 오른쪽이 된다 (확인 필요)" → 확인 표시를 떼고 "(2)의 `10px 30px` 라면 오른쪽 10px, 왼쪽 30px"을 덧붙임 | css-writing-modes-4 "inline-start — … For boxes with a used direction value of ltr, this means the line-left side. For boxes with a used direction value of rtl, this means the line-right side." | 고침 |
| `2-summary.md`:252 | 사실 | "패딩 퍼센트는 네 면 모두 포함 블록의 인라인 크기 기준이라고 알려져 있다 (확인 필요)" → 확인 표시를 뗌 | css-box-4 `padding-top` · `padding-right` · `padding-bottom` · `padding-left` "Percentages: refer to logical width of containing block" | 고침 |
| `2-summary.md`:253 | 사실 | "순수 인라인 요소에서 블록 축 패딩은 줄 높이에 영향을 주지 않는다 (확인 필요)" → 확인 표시를 떼고 "(줄 높이는 `line-height` 로만 계산한다)" | CSS 2 §10.6.1 "The vertical padding, border and margin of an inline, non-replaced box start at the top and bottom of the content area, and has nothing to do with the 'line-height'. But only the 'line-height' is used when calculating the height of the line box." | 고침 |
| `2-summary.md`:209 | 낡음 | "브라우저별 지원 범위 — 원본에 없음 (확인 필요)" → Chrome 87 · Firefox 66 · Safari 14.1 부터(2026-12 확인) | `css/properties/padding-inline.json` 의 `version_added` | 고침 |
| `2-summary.md`:78 ~ 80 · `1-question.md` 1번 | 구조(제안) | (2)의 "가로 쓰기에서 글이 왼쪽에서 시작하므로"와 질문 1 은 `direction: ltr`(기본값)을 말없이 전제한다 — (2)에 "(왼쪽에서 오른쪽으로 쓰는 언어일 때)"를 본문으로 올리는 안. 그림의 머리에는 "가로 쓰기(왼→오른)"이라 적혀 있고 기본값이라 틀린 것은 아니다 | 위의 inline-start 정의 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 1 ~ 2개(`<'padding-top'>{1,2}`) · 음수 불가("Negative values for padding properties are invalid.") · 기본값 0 · 상속 안 됨 · 애니메이션 가능("by computed value type") · 퍼센트의 예(400px 의 5% = 20px · 10% = 40px) · `vertical-rl` 에서 위 · 아래에 붙는 것 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 이 영역의 다음 묶음이 알아야 할 것

- 이 영역의 글은 원본 재료(study-site 항목)에서 쓴 초안이라 본문은 좁고 안전하게 적혀 있고, 틀리기 쉬운 것은 「더 들어가면」과 「구현 세부사항 대 언어 보장」 표의 `(확인 필요)` 줄에 몰려 있다. 그 줄들을 명세의 속성 정의 표(Value · Initial · Percentages)와 대조하는 것이 품의 대부분이다.
- 되풀이되는 꼴: 의사 클래스 · 서술자의 한 줄 풀이가 명세보다 넓음(`:blank`) · 가로쓰기와 왼→오른을 말없이 전제한 "왼쪽 · 짝수" · 서술자 값의 문법이 좁게 적힘(`base-palette` 의 키워드 · `font-family` 의 목록).
- 지원 범위는 날짜를 붙여 적었다(2026-12 확인) — 다음에 볼 때 다시 대조할 줄이다.

## 묶음 02 (box-model 20 · 32 · 33 · 36 · 37) — 기준 `bf50617d5`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 387 통과, 생성 문서 `--check` 통과. sync 테스트 35 는 첫 번에 하나가 떨어졌고(다른 검사와 함께 돌아 기계가 바쁠 때) 따로 세 번 다시 돌려 세 번 모두 통과했다 — 글과 무관하다.

이 묶음에서 새로 받은 출처: CSS Backgrounds and Borders Level 3 의 편집자 초안 <https://drafts.csswg.org/css-backgrounds-3/> 과 2024-03-11 후보 권고 초안 <https://www.w3.org/TR/css-backgrounds-3/> · CSS Borders Level 4 <https://drafts.csswg.org/css-borders-4/> · CSS 2 「Box model」 <https://www.w3.org/TR/CSS2/box.html> · 「Tables」 <https://www.w3.org/TR/CSS2/tables.html> · CSS Values Level 4 <https://drafts.csswg.org/css-values-4/> · CSS Transitions Level 2 <https://drafts.csswg.org/css-transitions-2/> · Web Animations <https://drafts.csswg.org/web-animations-1/> · CSS Sizing Level 3 <https://drafts.csswg.org/css-sizing-3/> · MDN 호환 자료 `css/properties/` 의 다섯 속성. 받아 둔 원문은 저장소에 싣지 않았다.

### box-model/20-padding-block

본 것: `2-summary.md` 261줄 · `1-question.md` 101줄 · `3-answer.md` 149줄(511줄).

대조한 출처: CSS Logical Properties Level 1 · CSS Writing Modes Level 4 · CSS Box Model Level 4(묶음 01 에서 받은 것) · MDN 호환 자료 `css/properties/padding-block.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:258 | 사실 · 이해 | "두 개의 롱핸드를 묶은 단축 속성이다 (확인 필요)" → 확인 표시를 떼고, 이 글에서 처음 나오는 「롱핸드」를 "(단축 속성이 묶는 낱낱의 속성)"으로 풀어 씀 | css-logical-1 "These two shorthand properties set the padding-block-start & padding-block-end and padding-inline-start & padding-inline-end, respectively." 값 "<'padding-top'>{1,2}" | 고침 |
| `2-summary.md`:259 | 사실 | "둘은 같은 변을 가리키므로 캐스케이드에서 나중에 오는(또는 우선순위가 높은) 선언이 이긴다 (확인 필요)" → "가로 쓰기에서 `padding-top` 과 `padding-block-start` 는 같은 변을 가리키므로 우선순위가 높은 선언이, 우선순위가 같으면 나중에 적은 선언이 이긴다" | css-logical-1 "the computed value of both properties in the pair is derived from the specified value of the property declared with higher priority in the CSS cascade." · "this requires implementations to maintain relative order of declarations within a CSS declaration block". 같은 변인 것은 가로 쓰기일 때라는 조건이 빠져 있었다 | 고침 |
| `2-summary.md`:260 · 261 | 사실 | `direction: rtl` 이 블록 방향을 바꾸지 않는다 · 같은 꼴의 논리적 속성 가족 — 확인 표시를 뗌 | css-writing-modes-4 "The direction property specifies the inline base direction of a box" · "The writing-mode property determines the block flow direction." · css-logical-1 의 목차(`margin-block` · `inset-block` · `border-block` 단축 속성) | 고침 |
| `2-summary.md`:216 | 낡음 | "원본에 정보 없음 (확인 필요)" → Chrome 87 · Firefox 66 · Safari 14.1 부터(2026-12 확인) | `css/properties/padding-block.json` 의 `version_added` | 고침 |
| `2-summary.md`:110 | 구조(제안) | 포함 블록의 예 "가장 가까운 블록 수준 부모의 내용 영역"을 "가장 가까운 블록 컨테이너 조상의 내용 영역"으로 좁히는 안 — 글이 "보통은"이라 한정했고 쉬운 말로 쓴 것이라 고치지 않았다 | CSS 2 의 포함 블록 정의는 열지 않았다 — 제안으로만 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 1 ~ 2개 · 첫 값이 시작, 둘째 값이 끝 · 음수 불가 · 퍼센트가 포함 블록의 인라인 크기 기준(10% × 400px = 40px) · `vertical-rl` 의 블록 방향이 오른쪽 → 왼쪽("Right-to-left block flow direction") · `padding` 이 물리적 단축 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### box-model/32-border-right-width

본 것: `2-summary.md` 234줄 · `1-question.md` 104줄 · `3-answer.md` 136줄(474줄).

대조한 출처: CSS Backgrounds and Borders Level 3(편집자 초안 · 2024-03-11 후보 권고 초안) · CSS 2 「Box model」 · CSS Sizing Level 3 · CSS Logical Properties Level 1 · MDN 호환 자료 `css/properties/border-right-width.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:149 ~ 151 · 169 ~ 172 · 194, `3-answer.md` 3번 · 5번 | 낡음 | `thin` · `medium` · `thick` 이 "보통 1px · 3px · 5px" · "모든 환경에서 정확히 이 값인지는 (확인 필요)" → "1px · 3px · 5px 과 같다"(지금의 명세가 못 박았고, 옛 CSS 2 는 브라우저에 맡겼다). 정답 5번의 둘째 답 "「보통 5px」 라고만 적었다" → "지금의 명세는 5px 과 같다고 정하므로 믿어도 된다". 원본이 「보통」이라 적은 까닭은 확인할 수 없어 "옛 명세에 맞는 표현"이라고만 적음 | css-backgrounds-3 "The thin, medium, and thick keywords are equivalent to 1px, 3px, and 5px, respectively."(2024-03-11 판에도 같은 문장 · 바뀐 것 목록 "Precisely defined the size of border-width thin, medium, and thick. (Issue 7254)") · CSS 2 §8.5.1 "The interpretation of the first three values depends on the user agent." | 고침 |
| `2-summary.md`:148 · 156 · 209, `3-answer.md` 5번 | 사실 | "양수 길이 값" · "길이는 양수여야 한다" → "0 이상의 길이" — 0 은 받는 값이다(글의 질문 7 도 "0 에서 5px 로"라 적는다) | "<line-width> = <length [0,∞]> \| thin \| medium \| thick — Negative values are invalid." | 고침 |
| `2-summary.md`:233 ~ 234 | 사실 · 낡음 | "`hidden` 일 때도 계산된 두께가 0 이 된다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고, 0 이 「계산된 값」에서 「쓰이는 값」으로 옮겨 간 것을 한 줄로 덧붙임(편집자 초안의 계산된 값은 적은 길이 그대로가 아니라 절대 길이로 바꿔 기기 픽셀에 맞춘 것이라 "선언에서 나온 길이"로 적음) | 2024-03-11 판 "Computed value: absolute length, snapped as a border width; zero if the border style is none or hidden" → 편집자 초안 "Computed value: absolute length, snapped as a border width" · "The resolved value for the border-width properties is the used value. If the border-style corresponding to a given border-width is none or hidden, then the used width is 0." · 바뀐 것 목록 "Changed the special case … from a computed-value effect to a resolved-value effect. (Issue 11494)" | 고침 |
| `2-summary.md`:235 ~ 237 | 사실 | 백분율 불가 · `box-sizing: border-box` · `border-inline-end-width` 의 (확인 필요) → 확인 표시를 뗌(마지막 줄은 "오른쪽에서 왼쪽으로 쓰는 문서에서는 왼쪽"을 밝혀 다시 씀) | "Percentages: N/A" · css-sizing-3 "border-box — … the padding and border of the box (but not its margins) are essentially laid out and drawn inside the used width and height, with the content box sized to fill the remaining space." · css-logical-1 "The mapping depends on the element's writing-mode, direction, and text-orientation." | 고침 |
| `2-summary.md`:65 ~ 81 · `1-question.md` 1번 · `3-answer.md` 1번 · 4번 | 구조(제안) | (2)의 제목과 본문 · 질문 1 은 "계산된 두께 0"이라 적는다 — 편집자 초안의 말로는 "쓰이는 값 0"이다. 화면과 `getComputedStyle` 의 결과는 같아 질문의 답(0 · 선이 없다)은 그대로라 본문은 두고 「더 들어가면」에만 적었다. 편집자 초안이 권고안으로 올라가면 (2)의 제목과 용어 풀이의 예를 고치는 안 | 위의 두 판 대목 | 제안 |
| `2-summary.md`:167 · `3-answer.md`:43 | 구조(제안) | 「어디서 틀리나 2」의 제목 "키워드의 px 값을 정확한 값으로 믿는다"와 정답 5번의 제목 "키워드 px 은 「보통」일 뿐이다"는 옛 명세 때의 말이다 — 제목은 고치지 못해 본문에서 풀었다. 제목을 "키워드로는 1px · 3px · 5px 만 쓸 수 있다" 쪽으로 바꾸는 안 | 위의 키워드 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 `medium` · 상속 안 됨 · 애니메이션 가능("Animation type: by computed value") · 스타일 기본값 `none` · `border-right` 의 값 문법 `<line-width> \|\| <line-style> \|\| <color>` · 0 + 16 + 200 + 16 + 5 = 237px · 질문 1 ~ 4 · 6 · 7 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### box-model/33-border-bottom-width

본 것: `2-summary.md` 241줄 · `1-question.md` 98줄 · `3-answer.md` 147줄(486줄).

대조한 출처: 32 와 같다 + CSS Values Level 4(두께를 기기 픽셀에 맞추는 알고리즘).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:47 ~ 49 · 54 · 140 ~ 142 · 173 ~ 175 · 195, `3-answer.md` 2번 · 5번 · 풀이 요점 | 낡음 | 키워드가 "브라우저가 정한 두께 (보통 1px)" · "브라우저 관례인지 명세 고정값인지 (확인 필요)" → "1px · 3px · 5px 과 같다"(명세의 고정값). 정답 5번의 둘째 답 "「보통」이라 정확한 두께로 믿을 수 없다" → "`thin` 은 1px 이라 2px 이 아니고, 2px 을 뜻하는 키워드는 없다". 풀이 요점 "키워드처럼 브라우저마다 달라질 여지가 없다" → "몇 px 인지가 코드에 그대로 드러난다" | 32 의 키워드 대목과 같다 | 고침 |
| `2-summary.md`:196 | 사실 | "`thin` ≤ `medium` ≤ `thick` 순서 — 명세가 순서를 정한다는 것은 (확인 필요)" → "옛 CSS 2 가 이 순서를 지키라고 했고, 지금은 값이 정해져 저절로 성립한다" | CSS 2 §8.5.1 "The following relationships must hold, however: 'thin' <='medium' <= 'thick'." | 고침 |
| `2-summary.md`:139, `3-answer.md` 5번 | 사실 | "양수 길이 값" → "0 이상의 길이 값" · 정답의 "원본이 「양수 길이 값」만 허용하므로" → "두께는 0 이상의 길이만 받으므로" | "<length [0,∞]>" — 글의 질문 8 도 "0 에서 4px 로"라 적는다 | 고침 |
| `2-summary.md`:238 ~ 240 | 사실 · 낡음 | 퍼센트 불가 · `hidden` · `border-block-end-width` 의 (확인 필요) → 확인 표시를 떼고 「계산값」에서 「쓰이는 값」으로 옮겨 간 것을 한 줄 덧붙임(계산값은 32 와 같이 "선언에서 나온 길이") | 32 의 대목과 같다 · css-logical-1 의 `border-block-end-width` | 고침 |
| `2-summary.md`:242 | 사실 | "아주 얇은 값(예: `0.5px`)은 브라우저가 기기 픽셀에 맞춰 반올림해 그릴 수 있다 (확인 필요)" → "0 보다 크고 기기 픽셀 하나보다 얇은 값은 하나로 올리고, 그보다 굵은 값은 정수 배로 내린다 — `0.5px` 은 기기 픽셀이 CSS 1px 과 같은 화면에서 1px" | css-values-4 "To snap a length as a line width … If the absolute value of len is greater than zero, but less than 1 device pixel, round it away from zero to 1 or -1 device pixel. If the absolute value of len is greater than 1 device pixel, round it towards zero to the nearest integer number of device pixels."(같은 정의가 "snap as a border width"라는 이름도 갖는다). 반올림이 아니라 올림 · 내림이다. 기기 픽셀이 CSS 픽셀의 절반인 화면에서는 `0.5px` 이 그대로 기기 픽셀 하나라 문장을 그 화면으로 한정했다 | 고침 |
| `2-summary.md`:243 | 사실 | `box-shadow` 로 밑줄을 대신하는 것의 (확인 필요) → 확인 표시를 떼고 "그림자는 배치에 영향을 주지 않는다" | css-backgrounds-3 "Shadows do not influence layout" | 고침 |
| `3-answer.md`:18 · 46 | 구조(제안) | 정답 2번의 제목 "기본값 `medium` — 보통 3px" · 5번의 제목 "키워드는 px 이 고정이 아니다"는 옛 명세 때의 말이다 — 제목은 고치지 못해 본문에서 풀었다. 정리 글 「어디서 틀리나 3」의 제목 "키워드 두께를 정확한 px 로 믿는다"도 같다 | 위의 키워드 대목 | 제안 |
| `2-summary.md`:60 ~ 79 | 구조(제안) | (2)의 "두께를 0 으로 계산" · 계산값의 예 — 32 의 제안과 같다 | 32 의 두 판 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 40 + 0 + 5 = 45px · `border-box` 에서 바깥 높이가 그대로이고 내용 영역이 줄어드는 것 · 단축 속성이 빠진 두께를 `medium` 으로 되돌리는 것 · 질문 1 · 3 · 4 · 6 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### box-model/36-border-right-style

본 것: `2-summary.md` 264줄 · `1-question.md` 102줄 · `3-answer.md` 147줄(513줄).

대조한 출처: CSS Backgrounds and Borders Level 3 · CSS 2 「Tables」 §17.6.2.1 · CSS Transitions Level 2 · Web Animations · CSS Logical Properties Level 1.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:216, `3-answer.md` 3번 | 낡음 | "`medium` 두께가 실제로 몇 px 인가 — 브라우저가 정한다 (확인 필요)" → "CSS 명세 — 3px 과 같다" | 32 의 키워드 대목 | 고침 |
| `2-summary.md`:218 | 사실 | "점선의 점 모양(둥근 점인지 네모 점인지)과 간격 — 브라우저가 정한다 (확인 필요)" → "점 모양은 명세가 둥근 점으로 적는다(`dashed` 의 선분은 끝이 네모나다). 간격과 선분의 길이는 브라우저가 정한다" | "dotted — A series of round dots." · "dashed — A series of square-ended dashes." · "Note: There is no control over the spacing of the dots and dashes, nor over the length of the dashes." | 고침 |
| `2-summary.md`:217 | 사실 | 3D 무늬의 색 (확인 필요) → 확인 표시를 떼고 명세가 적은 만큼을 덧붙임 | "groove — Looks as if it were carved in the canvas. (This is typically achieved by creating a "shadow" from two colors that are slightly lighter and darker than the specified border-color.)" | 고침 |
| `2-summary.md`:260 | 사실 | `double` 의 "합이 테두리 두께가 되도록 그린다고 알려져 있다 (확인 필요)" → 앞 문장의 확인 표시를 떼고 "(줄 하나하나의 굵기는 명세가 정하지 않는다)"를 덧붙임. 얇을 때 실선처럼 보인다는 뒤 문장은 표시를 남김 | "double — Two parallel solid lines with some space between them. (The thickness of the lines is not specified, but the sum of the lines and the space must equal border-width.)" | 고침 |
| `2-summary.md`:261 · 262 | 사실 | `transition-behavior: allow-discrete` "바뀌는 순간을 정할 뿐이다 (확인 필요)" → "기본값 `normal` 에서는 전환이 시작되지 않아 즉시 바뀌고, `allow-discrete` 를 주면 무늬 값은 진행의 50% 지점에서 한 번에 바뀐다" · `@keyframes` 의 "중간쯤" → "무늬 값은 구간 진행의 50% 지점". 50% 를 discrete 값 모두로 넓히지 않고 무늬 값으로 좁혔다 — `display` 의 `none` 은 다르다 | css-transitions-2 "When normal is specified, transitions will not be started for discrete properties, only for interpolable properties." · "Note: When values with a discrete animation type are transitioned, they flip at 50% progress." · web-animations-1 "Interpolation swaps from Va to Vb at 50% (p=0.5)" · 예외는 css-display-4 <https://drafts.csswg.org/css-display-4/> "during interpolation between none and any other display value, p values between 0 and 1 map to the non-none value." | 고침 |
| `2-summary.md`:263 · 264 | 사실 | `border-inline-end-style` · 표 병합의 충돌 차례 (확인 필요) → 확인 표시를 떼고 차례를 명세대로 적음(`none` 이 가장 약함 · 두께가 같을 때의 무늬 차례) | CSS 2 §17.6.2.1 "Borders with the 'border-style' of 'hidden' take precedence over all other conflicting borders." · "Borders with a style of 'none' have the lowest priority." · "narrow borders are discarded in favor of wider ones. If several have the same 'border-width' then styles are preferred in this order: 'double', 'solid', 'dashed', 'dotted', 'ridge', 'outset', 'groove', and the lowest: 'inset'." | 고침 |
| `2-summary.md`:131 · 176 · 234 | 구조(제안) | "애니메이션 가능 여부가 「불가」" · "애니메이션: 안 된다(discrete)" — 명세의 말은 "Animation type: discrete"(애니메이션은 되지만 값이 한 번에 뒤바뀐다)이다. "부드럽게 이어지지 않는다(discrete)"로 바꾸는 안. 원본 재료의 칸 이름을 옮긴 것이고 「더 들어가면」에 풀이가 있어 본문은 두었다 | css-backgrounds-3 의 `border-*-style` 정의 표 | 제안 |
| `2-summary.md`:260 | 확인하지 못함 | 두께가 1 ~ 2px 일 때 `double` 이 실선처럼 보인다 | 명세는 줄의 굵기를 정하지 않는다 — 화면으로 봐야 한다(돌리지 않았다) | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `<line-style>` 의 열 값과 차례 · 기본값 `none` · 상속 안 됨 · `border-style` 값 넷의 차례("top, right, bottom, and left") · 색의 기본값 `currentcolor` · `hidden` 이 "Same as none, but has different behavior in the border conflict resolution rules for border-collapsed tables" · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### box-model/37-border-bottom-style

본 것: `2-summary.md` 235줄 · `1-question.md` 93줄 · `3-answer.md` 138줄(466줄).

대조한 출처: 36 과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:90 | 질문정답 | (3)의 그림 "어느 순간 한 번에 바뀐다" → "올리자마자 한 번에 바뀐다" — 정답 2번은 "마우스를 올리는 그 즉시"라 적고 「더 들어가면」도 "즉시"라 적는데 그림만 때를 흐리게 적었다(그림의 코드는 `transition: all 1s` 뿐이라 기본값 `normal` 이다) | css-transitions-2 "When normal is specified, transitions will not be started for discrete properties" | 고침 |
| `2-summary.md`:191 · 192 | 사실 | 3D 무늬의 명암 · 점과 선분의 간격 (확인 필요) → 확인 표시를 뗌 | 36 의 대목과 같다 | 고침 |
| `2-summary.md`:232 | 사실 · 낡음 | "계산된 값이 0 이 되어 … 고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 두 판의 말(계산된 값 → 쓰이는 값)을 적음 | 32 의 두 판 대목 | 고침 |
| `2-summary.md`:234 ~ 236 | 사실 | `double` · 단축 속성 `border-bottom` · 명암의 바탕색 (확인 필요) → `double` 은 명세의 문장(합이 굵기와 같다)을 앞에 두고 "3px 이라는 문턱"에만 표시를 남김 · 나머지는 확인 표시를 뗌(명암은 "보통"을 붙임) | 36 의 `double` · `groove` 대목 · `border-bottom` 의 값 "<line-width> \|\| <line-style> \|\| <color>" | 고침 |
| `2-summary.md`:217 ~ 218 | 이해 | 「관련 자료」의 마지막 줄과 `## 용어 풀이` 사이에 빈 줄이 없었다 → 빈 줄을 넣음(제목 줄은 그대로) | 다른 주제의 꼴과 대조 | 고침 |
| `2-summary.md`:95 · 135 | 구조(제안) | "애니메이션 가능 여부가 `False`" — 36 의 제안과 같다 | 36 의 대목 | 제안 |
| `2-summary.md`:233 | 구조(제안) | "discrete 속성은 … 값은 진행의 50% 지점에서 한 번에 바뀐다"(이번에 고치지 않은 줄)의 뒷부분을 이 속성의 값으로 좁히는 안 — `display` 의 `none` 은 50% 에서 바뀌지 않는다 | 36 의 css-display-4 대목 | 제안 |
| `2-summary.md`:234 | 확인하지 못함 | `double` 이 "대략 3px 이상"이어야 이중선으로 보인다 | 명세는 줄의 굵기를 정하지 않는다 — 화면으로 봐야 한다(돌리지 않았다) | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 정답 2번의 `transition-behavior` 풀이(기본값 `normal` · `allow-discrete` 일 때 0.5초 지점) · 열 키워드의 뜻 · `hidden` 이 표 병합에서 이기는 것("Any border with this value suppresses all borders at this location.") · 질문 1 ~ 8 의 답.

갈래별 수: 사실 3 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 02 에서 더한 것)

- `border-*-width` 의 글은 넷 다 같은 원본에서 나와 같은 낡은 줄을 갖는다: 키워드 `thin` · `medium` · `thick` 을 "보통 1px · 3px · 5px"(지금의 명세는 고정값) · "양수 길이"(0 도 받는다) · 스타일이 `none` 일 때의 0 을 "계산된 값"(편집자 초안은 "쓰이는 값"). `border-top-width` · `border-left-width` 와 `border-width` 를 볼 때 같은 대목으로 대조한다.
- 그 낡은 말이 「어디서 틀리나」와 정답의 **제목**에 들어 있다 — 제목은 고치지 못하므로 본문에서 "제목의 「보통」은 옛 명세 때의 표현"이라 풀고 제안으로 남겼다.
- `border-*-style` 의 글은 "애니메이션 불가"를 원본 재료의 칸에서 옮겼다 — 명세의 말은 `discrete` 다. `transition-behavior` 의 풀이가 있는 글(37)과 없는 글(36)이 섞여 있어 「더 들어가면」에서 맞췄다.

## 묶음 03 (box-model 38 · 40 · 41 · 42 · 46) — 기준 `060eb7370`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 387 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

이 묶음에서 새로 받은 출처: CSS Table Level 3 편집자 초안 <https://drafts.csswg.org/css-tables-3/> · HTML 표준 「Rendering」 <https://html.spec.whatwg.org/multipage/rendering.html> · CSS Basic User Interface Level 4 <https://drafts.csswg.org/css-ui-4/> · CSS Gaps Level 1 <https://drafts.csswg.org/css-gaps-1/>(CSS Box Alignment 3 의 「Gaps Between Boxes」가 옮겨 간 곳) · MDN 호환 자료 `css/properties/` 의 다섯 속성. 앞 묶음에서 받은 CSS Backgrounds and Borders 3(두 판) · CSS 2 「Tables」 · 「Box model」 · CSS Color 4 · CSS Cascading 5 · CSS Logical Properties 1 · CSS Transitions 2 · Web Animations 도 다시 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

### box-model/38-border-left-style

본 것: `2-summary.md` 284줄 · `1-question.md` 97줄 · `3-answer.md` 150줄(531줄).

대조한 출처: CSS Backgrounds and Borders 3(편집자 초안 · 2024-03 후보 권고 초안) · CSS 2 「Tables」 §17.6.2.1 · CSS Transitions 2 · Web Animations · CSS Logical Properties 1 · CSS Basic User Interface 4.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:199 | 사실 | "키프레임 애니메이션에서 값이 중간 시점에 한 번 바뀌는 식으로 다뤄질 수는 있다(확인 필요)" → "선 모양 값이 구간 진행의 50% 지점에서 한 번에 바뀐다" | 36 의 web-animations-1 대목 "Interpolation swaps from Va to Vb at 50% (p=0.5)" · `border-*-style` 의 "Animation type: discrete" | 고침 |
| `2-summary.md`:238 · 239 | 사실 | 3D 무늬의 색 나눔 · 점과 선분의 간격 (확인 필요) → 확인 표시를 떼고 명세가 적은 만큼을 덧붙임(밝은 색 · 어두운 색의 문장은 `groove` 에만 있어 그렇게 밝혀 적음) | 36 의 `groove` · "Note: Border colors close to black or white may need different color calculations than colors in between in order to create the required “3D” effect of groove, ridge, inset, or outset." · "There is no control over the spacing of the dots and dashes, nor over the length of the dashes." 대목 | 고침 |
| `2-summary.md`:280 · 281 | 사실 | `double` · 3D 무늬의 바탕색 (확인 필요) → 명세의 문장(합이 두께와 같다 · `groove` 의 조금 밝은 색과 조금 어두운 색 · 검정과 흰색에 가까운 색의 계산)을 앞에 두고, 얇을 때의 모습 · 검은색일 때 입체감이 약해지는 정도에만 표시를 남김 | 36 의 `double` · `groove` 대목 · 위의 "close to black or white" 대목 | 고침 |
| `2-summary.md`:282 | 사실 | `transition-behavior: allow-discrete` "바뀌는 시점만 정해진다(확인 필요)" → 기본값 `normal` 에서는 전환이 시작되지 않아 즉시 바뀌고, `allow-discrete` 를 주면 선 모양 값은 진행의 50% 지점에서 바뀐다 | 36 의 css-transitions-2 대목 | 고침 |
| `2-summary.md`:283 | 사실 | `border-inline-start-style` (확인 필요) → 확인 표시를 떼고 "가로쓰기"를 덧붙임(세로쓰기에서는 왼쪽 변이 아니다) | css-logical-1 의 예 "border-inline-start: 5px solid gray; /* border-left in latin, border-right in arabic */" | 고침 |
| `2-summary.md`:284 | 사실 | "`box-shadow` 의 안쪽 그림자나 `outline` 을 대신 쓰기도 한다(확인 필요)" → 확인 표시를 떼고 "`outline` 은 자리를 차지하지 않는 대신 네 변이 늘 같아서 왼쪽 한 변에만 긋지는 못한다"를 덧붙임 | css-ui-4 "Outlines do not take up space." · "Note: The outline is the same on all sides. In contrast to borders, there are no outline-top, outline-left, etc. properties." | 고침 |
| `2-summary.md`:285(새 줄) | 낡음 | 본문의 "두께가 0 으로 계산된다 · 계산값은 0"에 대해 「더 들어가면」에 두 판의 말(계산된 값 → 쓰이는 값)을 한 줄 덧붙임(본문은 두었다 — 37 과 같은 처리. 2024-03 판은 W3C 에 지금도 올라 있는 최신 공표판이라 "옛 판"이라 부르지 않는다) | 편집자 초안 "If the border-style corresponding to a given border-width is none or hidden, then the used width is 0." · 2024-03 판의 계산값 칸 "absolute length, snapped as a border width; zero if the border style is none or hidden" | 고침 |
| `2-summary.md`:83 ~ 84 | 구조(제안) | 용어 상자 "계산값 — 브라우저가 선언을 해석해 최종으로 정한 값"은 쓰이는 값(used value)의 풀이에 가깝다. 상자를 "쓰이는 값"으로 바꾸고 (2)의 "0 으로 계산된다"를 "0 으로 쓰인다"로 맞추는 안 — 질문 1 의 정답 제목 · 핵심 문장까지 걸려 있어 본문은 두었다 | 위와 같은 대목 | 제안 |
| `2-summary.md`:140 · 166 · 199 | 구조(제안) | "애니메이션 가능: 아님" · "부드럽게 바꿀 수 없다(discrete)" — 36 의 제안과 같다 | 36 의 대목 | 제안 |
| `2-summary.md`:280 · 281 | 확인하지 못함 | 두께 1 ~ 2px 에서 `double` 의 모습 · 검은색에서 3D 무늬의 입체감 | 명세가 정한 모습이 없다 — 화면으로 봐야 한다(돌리지 않았다) | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 열 값과 기본값 `none` · 상속 안 됨 · `hidden` 이 표 병합에서 이기고 `none` 이 지는 것 · 단축 속성이 생략한 값을 초기값으로 되돌리는 것 · 질문 1 ~ 7 의 답(2번은 기본값 `normal` 이라 올리는 즉시 바뀐다 — 정답의 "건너뛰듯 바뀐다"와 맞다).

갈래별 수: 사실 6 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### box-model/40-border-right-color

본 것: `2-summary.md` 244줄 · `1-question.md` 97줄 · `3-answer.md` 135줄(476줄).

대조한 출처: CSS Backgrounds and Borders 3 · CSS Color 4 · CSS Cascading 5 · CSS Logical Properties 1.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:43 | 이해 | "**언제 쓍나**" → "**언제 쓰나**"(깨진 글자) | 다른 절의 같은 머리말 | 고침 |
| `2-summary.md`:242 | 사실 | `border-inline-end-color` (확인 필요) → 확인 표시를 떼고 "가로쓰기"를 덧붙임 | css-logical-1 의 흐름 상대 속성 묶음 · 38 의 대목 | 고침 |
| `2-summary.md`:243 | 사실 | `transparent` (확인 필요) → 확인 표시를 떼고 "투명한 검정 · 테두리 자리에는 박스의 배경이 비친다"를 덧붙임 | css-color-4 "transparent specifies a transparent black. It is a type of <named-color>." · css-backgrounds-3 `background-clip` "Initial: border-box" · "Note: The background is always drawn behind the border, if any." | 고침 |
| `2-summary.md`:244 | 확인하지 못함 | 색이 다른 두 변이 모서리에서 대각선으로 나뉜다 — 표시는 남기고 명세가 적은 만큼만 덧붙임 | "Note: This specification does not define how borders of different styles should be joined in the corner." 색이 다른 변의 이음은 §4.4 「Color and Style Transitions」가 다룬다: "Color and style transitions must be contained within the segment of the border that intersects the smallest rectangle that contains both border radii as well as the center of the inner curve" · "However it is not defined what these transitions look like" — 대각선인지는 화면으로 봐야 한다 | 확인하지 못함 |
| `2-summary.md`:204 | 확인하지 못함 | `#ef4444` 의 정확한 빛깔은 브라우저 · 화면 색 관리에 달림 | 화면으로 봐야 한다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 `<color>` · 초기값 `currentColor` · 상속 안 됨 · "Animation type: by computed value" · 단축 속성의 되돌림("each “missing” sub-property is assigned its initial value") · 질문 1 ~ 8 의 답.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### box-model/41-border-bottom-color

본 것: `2-summary.md` 254줄 · `1-question.md` 96줄 · `3-answer.md` 143줄(493줄).

대조한 출처: CSS Backgrounds and Borders 3 · CSS Color 4 · CSS 2 「Tables」 §17.6.2.1 · CSS Logical Properties 1 · MDN 호환 자료 `css/properties/border-bottom-color.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:254 | 이해 · 사실 | "이웃 칸의 테두리 색이 충돌하면 별도 규칙으로 하나가 고른다 (확인 필요)"(깨진 문장) → "색만 다르게 충돌하면 따로 정한 규칙으로 하나를 고른다 — 칸 · 행 · 행 묶음 · 열 · 열 묶음 · 표의 차례, 같은 종류끼리면 더 위쪽 · 더 왼쪽" | "If border styles differ only in color, then a style set on a cell wins over one on a row, which wins over a row group, column, column group and, lastly, table. When two elements of the same type conflict, then the one further to the left (if the table's 'direction' is 'ltr'; right, if it is 'rtl') and further to the top wins." | 고침 |
| `2-summary.md`:253 | 사실 | "예전 명세 표기는 `currentColor` 처럼 … (확인 필요)" → "명세에는 `currentColor` 표기도 남아 있지만 … 같은 값이다" — 지금의 문법 · 초기값 칸도 그렇게 적어 "예전"이 맞지 않는다 | css-color-4 "<color> = <color-base> \| currentColor \| <system-color>" · css-backgrounds-3 "Initial: currentColor" · "all of these keywords are ASCII case-insensitive" | 고침 |
| `2-summary.md`:252 | 사실 | `background-clip` (확인 필요) → 확인 표시를 떼고 기본값 `border-box` 와 `padding-box` 의 차이를 덧붙임 | `background-clip` "Initial: border-box" · "border-box — The background is painted within (clipped to) the border box." | 고침 |
| `2-summary.md`:251 | 사실 | `border-block-end-color` (확인 필요) → 확인 표시를 뗌 | css-logical-1 의 블록 끝 변 — 가로쓰기에서 아래쪽 | 고침 |
| `2-summary.md`:200 | 낡음 | "브라우저별 지원 범위 — 원본에 근거 없음 (확인 필요)" → 지원 범위를 적고 렌더링 모습에만 표시를 남김 | 호환 자료의 `version_added` — Chrome 1 · Firefox 1 · Safari 1 · Edge 12 | 고침 |
| `2-summary.md`:200 | 확인하지 못함 | 렌더링 모습 | 화면으로 봐야 한다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): (4)의 "상속되지 않지만 `currentcolor` 가 상속된 `color` 를 가리킨다"("currentcolor represents value of the color property on the same element") · 질문 1 ~ 8 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### box-model/42-border-left-color

본 것: `2-summary.md` 226줄 · `1-question.md` 94줄 · `3-answer.md` 137줄(457줄).

대조한 출처: CSS Backgrounds and Borders 3 · CSS Color 4 · CSS Cascading 5 · CSS Logical Properties 1.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:184 | 사실 | "단축 속성이 빠진 하위 값을 기본값으로 되돌린다 — CSS 명세 (원본에 근거 없음 — 추론)" → "(원본에는 없다 — 명세의 단축 속성 규칙으로 확인)" | css-cascade-5 "When values are omitted from a shorthand form, unless otherwise defined, each “missing” sub-property is assigned its initial value." | 고침 |
| `2-summary.md`:223 · 224 | 사실 | `border-inline-start-color` · `border-color` 값 넷의 차례 (확인 필요) → 확인 표시를 뗌 | "If there are four values they apply to the top, right, bottom, and left, respectively." | 고침 |
| `2-summary.md`:225 | 사실 | `transparent` (확인 필요) → 확인 표시를 떼고 "투명한 선 자리에는 박스의 배경이 비친다"를 덧붙임 | 40 의 대목 | 고침 |
| `2-summary.md`:226 | 사실 | "`color` 를 transition 하면 테두리 색도 함께 바뀌어 보인다 (확인 필요)" → 확인 표시를 떼고 까닭을 덧붙임 | css-color-4 "The currentcolor keyword computes to itself." · "Its used values is determined by resolving color values." | 고침 |
| `2-summary.md`:185 | 확인하지 못함 | 모서리의 경계 모양 · 안티에일리어싱은 브라우저 렌더링 | 40 의 모서리 대목 — 화면으로 봐야 한다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): (4)의 "선이 없으니 두께도 0"(38 의 두 판 대목) · 질문 1 ~ 7 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### box-model/46-border-spacing

본 것: `2-summary.md` 206줄 · `1-question.md` 106줄 · `3-answer.md` 167줄(479줄).

대조한 출처: CSS Table 3 편집자 초안 · CSS 2 「Tables」 §17.6.1 · 「Box model」 · HTML 표준 「Rendering」 · CSS Gaps 1.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:166 · 203 | 사실 | "브라우저 기본 스타일시트가 `table` 에 다른 값을 줄 수 있다 (확인 필요)" · "`2px` 정도를 준다는 말이 있다 (확인 필요)" → "HTML 표준의 기본 스타일시트가 `table` 요소에 `border-spacing: 2px` 을 준다 — 아무것도 주지 않은 `<table>` 의 간격은 2px" | HTML 표준 「Rendering」 "table { box-sizing: border-box; border-spacing: 2px; border-collapse: separate; text-indent: initial; }" | 고침 |
| `2-summary.md`:205 | 사실 | "바깥 테이블에 준 값이 안쪽에 중첩된 테이블에도 물려 내려갈 수 있다 (확인 필요)" → "안쪽 `<table>` 요소까지는 내려가지 않는다(기본 스타일시트의 `2px` 선언이 직접 걸려 있다). 상속된 값이 쓰이는 것은 `display: table` 로 만든 표 상자" | 위의 기본 스타일시트 대목 — 요소에 걸린 선언이 있으면 상속은 쓰이지 않는다(css-cascade-5 의 값 정하는 차례) · "Inherited: yes" | 고침 |
| `2-summary.md`:127 · 167 | 사실 | "애니메이션: 안 된다 (원본 데이터 기준)" · "명세의 애니메이션 유형은 확인 필요" → 원본 데이터의 표기라는 것과 명세의 말(계산값으로 — 길이 사이를 이어 바꿀 수 있다)을 적음 | css-tables-3 `border-spacing` "Animation type: by computed value" · 같은 절의 시험 목록에 `border-spacing-interpolation.html`. 브라우저 화면으로는 보지 않았다 | 고침 |
| `2-summary.md`:202 | 사실 | "음수 길이는 쓸 수 없다고 알려져 있다 (확인 필요)" → "쓸 수 없다 — 명세가 0 이상의 길이만 받는다" | css-tables-3 "Value: <length [0,∞]>{1,2}" · "must be non-negative" · CSS 2 "Lengths may not be negative." | 고침 |
| `2-summary.md`:204 · 206 | 사실 | 셀에 `margin` 이 적용되지 않음 · `gap` 은 바깥 가장자리에 생기지 않음 (확인 필요) → 확인 표시를 뗌 | CSS 2 `margin` "Applies to: all elements except elements with table display types other than table-caption, table and inline-table" · css-gaps-1 "between adjacent boxes within a given layout context, as opposed to between the first/last box and the container’s edge" | 고침 |
| `2-summary.md`:188 ~ 189 | 이해 | 「관련 자료」의 마지막 줄과 `## 용어 풀이` 사이에 빈 줄이 없었다 → 빈 줄을 넣음(제목 줄은 그대로) | 다른 주제의 꼴 | 고침 |
| `2-summary.md`:125 · 132 | 구조(제안) | 문법 표의 "기본값 `0`" 옆이나 (3)에 "HTML 의 `<table>` 은 기본 스타일시트 때문에 2px 에서 시작한다"를 본문으로 올리는 안 — 지금은 「구현 세부사항 대 언어 보장」과 「더 들어가면」에만 있다 | 위의 HTML 표준 대목 | 제안 |
| `2-summary.md`:59 · 146 | 구조(제안) | "가장자리의 틈"에 표의 `padding` 이 더해진다는 것을 한 줄 올리는 안(표에 `padding` 을 주면 가장자리의 틈만 넓어진다) | CSS 2 "The distance between the table border and the borders of the cells on the edge of the table is the table's padding for that side, plus the relevant border spacing distance." | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 하나 · 둘의 뜻("the first gives the horizontal spacing and the second the vertical spacing") · `collapse` 에서 무시("The border-spacing of the table-root is ignored (as if it was set to 0px).") · `border-collapse` 의 초기값 `separate` · 틈의 배경이 표의 배경("the background of the area given by the 'border-spacing' property is always the background of the table element") · `margin` 의 두 값이 (위아래, 좌우) 차례 · 질문 1 ~ 7 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 03 에서 더한 것)

- `border-*-color` 의 글(40 · 41 · 42)은 본문과 질문에 틀린 곳이 없었다 — 고친 것은 모두 「더 들어가면」의 `(확인 필요)` 줄이다. `border-top-color` 와 `border-color` 를 볼 때 같은 대목(초기값 `currentColor` · `transparent` · `background-clip` 의 기본값 · 표 병합에서 색만 다를 때의 차례)으로 대조한다.
- 표의 속성(`border-spacing` · 뒤에 올 `border-collapse` 따위)은 CSS 의 초기값과 HTML 표준의 기본 스타일시트가 다르다(`border-spacing` 은 0 과 2px). "상속된다"는 문장은 기본 스타일시트가 같은 요소에 값을 주는지와 함께 본다.
- 원본 재료의 「애니메이션 가능」 칸은 명세의 "Animation type"과 어긋나는 곳이 있다(`border-spacing` 은 원본 False · 명세 by computed value).
- 깨진 글자("쓍나")와 「관련 자료」 뒤의 빈 줄 빠짐이 한 번씩 더 나왔다.
- 3D 무늬(`groove` · `ridge` · `inset` · `outset`)의 "조금 밝은 색과 조금 어두운 색"은 명세가 `groove` 에만 적은 문장이다 — 36 의 `2-summary.md`:217 과 37 의 :236 은 네 무늬 모두의 말처럼 적혀 있다(제안: 38 처럼 `groove` 의 문장이라고 밝힌다).

## 묶음 04 (box-model 58 · 59 · 60 · 62 · cascade-specificity 01) — 기준 `1aa713ca4`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 387 통과, 생성 문서 `--check` 통과. sync 테스트 35 는 실제 HTTP 연결과 재시도 시간을 재는 `MainOverHttpTest` 의 한두 시험만 떨어졌다 붙었다 했다(여덟 번 돌려 한 번 35 모두 통과 — 기계가 바쁠 때 흔들리는 시험이고 글과 무관하다. 다른 시험은 여덟 번 모두 통과).

이 묶음에서 새로 받은 출처: CSS Box Sizing 3 편집자 초안 <https://drafts.csswg.org/css-sizing-3/> · CSS 2 「Visual formatting model details」 <https://www.w3.org/TR/CSS2/visudet.html> · 「Assigning property values, Cascading, and Inheritance」 <https://www.w3.org/TR/CSS2/cascade.html> · 「User interface」 <https://www.w3.org/TR/CSS2/ui.html> · CSS Writing Modes 4 <https://drafts.csswg.org/css-writing-modes-4/> · CSS Overflow 3 <https://drafts.csswg.org/css-overflow-3/> · CSS Flexible Box Layout 1 <https://drafts.csswg.org/css-flexbox-1/> · CSS Basic User Interface 3 권고(2026-04-07 판) <https://www.w3.org/TR/css-ui-3/> · Level 4 작업 초안(2026-01-20) <https://www.w3.org/TR/css-ui-4/> · Selectors 4 <https://drafts.csswg.org/selectors-4/> · CSSWG 저장소의 이슈 11494 <https://github.com/w3c/csswg-drafts/issues/11494> · MDN 호환 자료 `css/properties/` 의 네 속성과 `css/selectors/` 의 `is` · `not` · `where`, `css/at-rules/layer` · MDN 자료 `mdn/data` 의 `css/properties.json`. 앞 묶음에서 받은 CSS Logical Properties 1 · CSS Backgrounds and Borders 3(두 판) · CSS Basic User Interface 4 편집자 초안 · CSS Cascading 5 · Web Animations · CSS 2 「Box model」도 다시 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

### box-model/58-max-inline-size

본 것: `2-summary.md` 236줄 · `1-question.md` 99줄 · `3-answer.md` 149줄(484줄).

대조한 출처: CSS Box Sizing 3 · CSS 2 「Visual formatting model details」 §10.4 · CSS Logical Properties 1 · Web Animations · MDN 호환 자료 `css/properties/max-inline-size.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:192 | 낡음 | "어느 브라우저 몇 버전부터 지원하나 — 원본에 없음 (확인 필요)" → Chrome 57 · Firefox 41 · Safari 12.1 · Edge 79 부터(값 `min-content` · `max-content` 는 Firefox 66, `fit-content` 는 Firefox 94) | 호환 자료의 `version_added` — chrome 57 · firefox 41 · safari 12.1 · edge 는 `mirror`(Chrome 57 을 비추면 Chromium Edge 의 첫 판 79) · 하위 값 `max-content` · `min-content` 의 firefox 66 · `fit-content` 의 firefox 94 | 고침 |
| `2-summary.md`:232 | 사실 | "`min-inline-size` 와 `max-inline-size` 가 충돌하면 최소값이 이긴다 (확인 필요)" → 확인 표시를 떼고 까닭(먼저 상한으로 누르고, 그 결과가 하한보다 작으면 하한으로 다시 올린다)을 덧붙임 | CSS 2 §10.4 "If the tentative used width is greater than 'max-width', the rules above are applied again, but this time using the computed value of 'max-width' as the computed value for 'width'. If the resulting width is smaller than 'min-width', the rules above are applied again, but this time using the value of 'min-width' as the computed value for 'width'." | 고침 |
| `2-summary.md`:233 | 사실 | "나중에 선언된 쪽이 적용된다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 "서로 다른 규칙에 적었으면 캐스케이드에서 우선순위가 높은 선언이 이긴다"를 덧붙임 | css-logical-1 "the computed value of both properties in the pair is derived from the specified value of the property declared with higher priority in the CSS cascade." · "this requires implementations to maintain relative order of declarations within a CSS declaration block" | 고침 |
| `2-summary.md`:234 | 사실 | "`none` 이나 키워드와 길이 사이는 부드럽게 이어지지 않을 수 있다 (확인 필요)" → "기본으로는 … 한 번에 바뀐다. `interpolate-size: allow-keywords` 를 켜면 크기 키워드와 길이 사이는 이어진다 — `none` 은 켜도 그대로다" | css-sizing-4 `interpolate-size` "allow-keywords — Sizing values can also be combined if one of them is an <size-keyword> and the other is a <length-percentage>." · 호환 자료 `interpolate-size` chrome 129 · firefox false · Chrome 159 에서 잰 값(켜면 `min-content` → `200px` 의 사이 값이 `calc-size(…)` 로 나오고, `none` → `200px` 은 절반에서 한 번에 바뀐다) · css-sizing-3 `max-width` 묶음 "Animation type: by computed value, recursing into fit-content()" · web-animations-1 "If the number of components or the types of corresponding components do not match, or if any component value uses discrete animation and the two corresponding values do not match, then the property values combine as discrete." | 고침 |
| `2-summary.md`:235 | 사실 | `box-sizing: border-box` (확인 필요) → 확인 표시를 뗌 | css-sizing-3 "border-box — Any <length-percentage> values in the sizing properties are applied to the border box … the padding and border of the box (but not its margins) are essentially laid out and drawn inside the used width and height" | 고침 |
| `2-summary.md`:126 ~ 133 | 구조(제안) | 값 표에 지금의 문법에 있는 `stretch` 가 없다(원본의 구문 줄을 따랐다). 표 아래에 "지금의 명세는 `stretch` 도 받는다"를 한 줄 올리는 안 — 지원이 Chrome 138 · Safari 27 뿐이라 본문에는 넣지 않았다 | css-sizing-3 "<box-size> = <length-percentage [0,∞]> \| stretch \| min-content \| max-content \| fit-content" · 호환 자료 `stretch` 의 chrome 138 · firefox false · safari 27 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 초기값 `none` · 상속 안 됨 · 백분율의 기준("relative to width/height of containing block") · 가로 쓰기에서 `max-width` 와 한 쌍(css-logical-1 의 `max-size` 묶음) · 세로 쓰기에서 인라인 크기가 물리적 높이(css-writing-modes-4 "inline size … refers to the physical width (horizontal dimension) in horizontal writing modes, and to the physical height (vertical dimension) in vertical writing modes") · 200 + 16 + 16 = 232px · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### box-model/59-min-block-size

본 것: `2-summary.md` 257줄 · `1-question.md` 101줄 · `3-answer.md` 152줄(510줄).

대조한 출처: CSS Box Sizing 3 · CSS 2 §10.4 · §10.7 · CSS Logical Properties 1 · CSS Flexible Box Layout 1 · CSS Writing Modes 4 · Web Animations · MDN 호환 자료 `css/properties/min-block-size.json` · MDN 자료 `css/properties.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:201 | 사실 | "백분율이 기대대로 먹지 않을 수 있다 (확인 필요)" → "절대 위치로 놓인 요소가 아니면 백분율 `min-block-size` 는 `0` 으로 다뤄진다 — 바닥이 걸리지 않는다" | CSS 2 §10.7 "If the height of the containing block is not specified explicitly (i.e., it depends on content height), and this element is not absolutely positioned, the percentage value is treated as '0' (for 'min-height') or 'none' (for 'max-height')." | 고침 |
| `2-summary.md`:211 | 낡음 | "이 문서는 적지 않는다 (확인 필요)" → Chrome 57 · Firefox 41 · Safari 12.1 · Edge 79 부터(키워드 값의 Firefox 판 포함) | 호환 자료의 `version_added` — 58 과 같은 수 | 고침 |
| `2-summary.md`:253 | 사실 | 최소가 최대보다 크면 최소값이 이긴다 (확인 필요) → 확인 표시를 떼고 까닭을 덧붙임 | 58 의 CSS 2 §10.4 대목(높이는 §10.7 이 같은 차례를 적는다) | 고침 |
| `2-summary.md`:254 | 사실 | `min-inline-size` ↔ `min-width` (확인 필요) → 확인 표시를 뗌 | css-logical-1 의 `min-block-size, min-inline-size` 정의("Logical property group: min-size") · css-writing-modes-4 의 인라인 크기 대목 | 고침 |
| `2-summary.md`:255 | 사실 | "캐스케이드에서 나중 선언이 이긴다고 알려져 있다 (확인 필요)" → "가로 쓰기에서 … 우선순위가 높은 선언이 이기고 우선순위가 같으면 나중에 적은 선언이 이긴다"(같은 축인 것은 가로 쓰기일 때라는 조건이 빠져 있었다) | 58 의 css-logical-1 대목 | 고침 |
| `2-summary.md`:256 | 사실 | "키워드 값 사이는 … 보간되지 않을 수 있다 (확인 필요)" → "서로 다른 키워드 사이는 한 번에 바뀐다. 키워드와 길이 사이도 기본으로는 그렇지만 `interpolate-size: allow-keywords` 를 켜면 이어진다" | 58 의 css-sizing-4 대목과 "different keywords are still not interpolable with each other" · 58 의 web-animations-1 대목 · css-sizing-3 `min-width` 묶음 "Animation type: by computed value, recursing into fit-content()" | 고침 |
| `2-summary.md`:257(새 줄) | 사실 | 문법 표가 `min-content` 를 "가장 좁게 접혔을 때의 크기", `max-content` 를 "접히지 않고 펼쳐졌을 때의 크기"로 풀었는데 이것은 인라인 방향의 뜻이다 — 블록 방향에서는 셋 다 자동 크기와 같다는 줄을 「더 들어가면」에 덧붙임(표는 두었다) | css-sizing-3 "min-content — Use the min-content size in the relevant axis; for a box’s block size, unless otherwise specified, this is equivalent to its automatic size." · `max-content` 도 같은 문장 · "fit-content — … min(max-content, max(min-content, stretch))" | 고침 |
| `2-summary.md`:157 ~ 164 | 구조(제안) | 문법 표의 「풀어 쓰면」 칸에 "블록 방향에서는 내용의 크기 그대로"를 넣어 표 안에서 풀어 주는 안 | 위의 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 「어디서 틀리나 4」와 정답 7번의 내력 — CSS Sizing 3 의 초기값 `auto`("Initial: auto" · "For min-width/min-height, specifies an automatic minimum size. Unless otherwise defined by the relevant layout module, however, it resolves to a used value of 0.") · CSS Logical Properties 1 의 표는 오늘도 "Initial: 0" · MDN 자료 `min-block-size` 의 `initial` 도 `0`(`min-height` 는 `auto`) — "아직"이 오늘도 맞다 · CSS Flexbox 1 의 절 번호 4.5 「Automatic Minimum Size of Flex Items」 · `vertical-rl` 에서 블록 크기가 물리적 너비 · 100 + 16 + 16 = 132px · 질문 1 ~ 8 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### box-model/60-max-block-size

본 것: `2-summary.md` 262줄 · `1-question.md` 94줄 · `3-answer.md` 143줄(499줄).

대조한 출처: CSS Box Sizing 3 · CSS 2 §10.7 · CSS Writing Modes 4 · CSS Overflow 3 · CSS Logical Properties 1 · Web Animations · MDN 호환 자료 `css/properties/max-block-size.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:78 | 이해 | "남은 글은 상자 밖으로 갈 곳이 생긴다"(뜻이 통하지 않는다) → "남은 글은 상자 안에 다 들어가지 못한다" | 바로 아래 세 갈래(삐져나옴 · 잘림 · 스크롤)가 "넘친 글"을 받는다 | 고침 |
| `2-summary.md`:217 | 사실 | "세로 쓰기에서는 너비의 상한이 된다 — 원본에 근거 없음, 추론" → "원본에는 없다. 쓰기 모드 명세가 블록 크기를 세로 쓰기에서 물리적 너비라고 정한다" | css-writing-modes-4 "block size … refers to the physical height (vertical dimension) in horizontal writing modes, and to the physical width (horizontal dimension) in vertical writing modes." | 고침 |
| `2-summary.md`:220 | 낡음 | "브라우저 지원 범위 — 원본에 없음 (확인 필요)" → Chrome 57 · Firefox 41 · Safari 12.1 · Edge 79 부터(키워드 값의 Firefox 판 포함) | 호환 자료의 `version_added` — 58 과 같은 수 | 고침 |
| `2-summary.md`:259 | 사실 | 백분율 `max-block-size` 가 `none` 처럼 다뤄진다고 알려져 있다 (확인 필요) → 확인 표시를 떼고 "절대 위치로 놓인 요소가 아닌 한"을 덧붙임 | 59 의 CSS 2 §10.7 대목 | 고침 |
| `2-summary.md`:260 | 사실 | "대체로 콘텐츠의 블록 크기와 같은 값이 되어 서로 차이가 거의 없다 (확인 필요)" → "따로 정한 경우가 아니면 모두 콘텐츠가 정하는 자동 크기와 같아 서로 차이가 없다 — 상한이 내용의 크기 그대로라서, 내용에 맞춰 자라는 상자(`block-size: auto`)에서는 아무것도 줄이지 않는다" | 59 의 css-sizing-3 대목. 덧붙인 문장은 `block-size` 를 내용보다 크게 정한 상자에서는 성립하지 않아(그때는 내용의 크기까지 줄어든다) `block-size: auto` 로 한정해 적었다 | 고침 |
| `2-summary.md`:261 | 사실 | `none` 과 길이 사이는 보간되지 않는다 (확인 필요) → 확인 표시를 뗌 | 58 의 web-animations-1 대목 | 고침 |
| `3-answer.md`:34 | 질문정답 | 정답 3번 "넘친 글은 파란 배경 아래 바깥까지" → "상자의 배경 아래 바깥까지" — 질문 1 · 3 의 발췌에는 배경색이 없다(파란 배경은 실습의 것) | 질문 1 의 발췌 `.box { max-block-size: 60px; padding: 16px; overflow: auto; }` | 고침 |
| `2-summary.md`:262 | 확인하지 못함 | "접었다 펴는 UI 에서 `max-block-size` 를 넉넉한 길이로 두고 전환하는 기법이 쓰인다" — 표시를 남김 | 쓰임새의 말이라 1차 출처가 없다(`none` 과 길이 사이가 보간되지 않는다는 앞 줄에서 따라 나오는 방편이기는 하다) | 확인하지 못함 |
| `2-summary.md`:167 · 172 ~ 179 | 구조(제안) | 58 과 같다 — 지금의 문법에 있는 `stretch` 가 문법 줄과 값 표에 없다 | 58 의 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `overflow` 의 초기값 `visible`(css-overflow-3 "Initial: visible") · 초기값 `none` · 상속 안 됨 · `block-size: 200px; max-block-size: 60px` → 60px 과 `min` 100 · `max` 60 → 100px(CSS 2 의 상한 → 하한 차례) · 60 + 16 + 16 = 92px · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### box-model/62-outline-width

본 것: `2-summary.md` 227줄 · `1-question.md` 90줄 · `3-answer.md` 139줄(456줄).

대조한 출처: CSS Basic User Interface 4(편집자 초안 · 2026-01-20 작업 초안) · CSS Basic User Interface 3 권고(2026-04-07 판) · CSS 2 「User interface」 · 「Box model」 §8.5.1 · CSS Backgrounds and Borders 3(두 판) · CSSWG 이슈 11494 · MDN 호환 자료 `css/properties/outline-width.json` · Chrome 159 의 계산값(작은 페이지로 쟀다).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:49 ~ 51 · 56 · 91 · 161 ~ 163 · 180 · 198, `3-answer.md`:25 · 44 ~ 46 | 낡음 | 키워드가 "브라우저가 정한 두께 — 보통 1px · 3px · 5px" · "정확한 값은 브라우저가 정한다" → "지금의 명세는 1px · 3px · 5px 과 같다고 정한다(옛 CSS 2 는 브라우저에 맡겼다)". 정답 4번의 본문 "정확한 px 는 보장되지 않고 브라우저(구현)에 달려 있다" → "옛 명세에서는 보장되지 않았다 · 지금은 믿어도 된다 · 다만 키워드는 세 값뿐". 문법 표의 "원본이 적은 대략값" 칸은 원본의 말이라 두었다 | css-ui-4 "The outline-width property accepts the same values as border-width (CSS Backgrounds 3 § 3.3 Line Thickness: the border-width properties), with the same meaning." · css-backgrounds-3 "The thin, medium, and thick keywords are equivalent to 1px, 3px, and 5px, respectively."(2024-03-11 판에도 같은 문장) · CSS 2 §8.5.1 "The interpretation of the first three values depends on the user agent." | 고침 |
| `2-summary.md`:181 · 229(새 줄), `3-answer.md`:18(새 줄) | 낡음 | "`outline-style` 이 `none` 이면 0 으로 계산된다 — CSS 명세의 계산값 규칙으로 알려져 있다 (확인 필요)" → "CSS 2 와 CSS Basic User Interface 3 의 계산값 규칙이다 — Level 3 권고의 2026-04 판은 이 특례를 빼자는 정정 후보를 달았고, Level 4 초안은 뺐다". 「더 들어가면」에 판마다의 말과 Chrome 159 에서 잰 값(5px)을 한 줄, 정답 1번에 같은 덧말을 한 줄, (2)절의 규칙 줄에 짧은 덧말을 더함(질문 1 은 두었다 — 선이 보이지 않는다는 결론은 어느 쪽이든 같다) | CSS 2 `outline-width` "Computed value: absolute length; '0' if the outline style is 'none'" · CSS UI 3 권고(2026-04-07)의 계산값 칸은 "absolute length" 뒤의 "; 0 if the outline style is none" 에 삭제 표시가 있고, 그 까닭이 "Candidate Correction 4: Remove the special-case where outline-width computes to 0 based on outline-style: none" · CSS UI 4 "Computed value: absolute length, snapped as a border width" 와 「Changes from the 16 March 2021 Working Draft」의 "Removed the special case of outline-width having a computed value of 0 when outline-style is none or hidden. (Issue 11494)"(2026-01-20 작업 초안에도 같은 줄) | 고침 |
| `2-summary.md`:223 | 사실 | "`outline` 은 자리를 차지하지 않는다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 "그 상자와 주변 요소의 위치 · 크기가 달라지지 않는다"로 | css-ui-4 "Outlines do not take up space." · "the outline is always on top and doesn’t influence the position or size of the box, or of any other boxes. Therefore, displaying or suppressing outlines does not cause reflow." | 고침 |
| `2-summary.md`:224 · 225 | 사실 | `outline` 단축 속성 · `outline-style` 의 기본값 `none` (확인 필요) → 확인 표시를 뗌 | css-ui-4 `outline` "Value: <'outline-width'> \|\| <'outline-style'> \|\| <'outline-color'>" · `outline-style` "Initial: none" | 고침 |
| `2-summary.md`:226 | 사실 | "퍼센트 값을 쓸 수 없는 것으로 알려져 있다 (확인 필요)" → "쓸 수 없다 — 0 이상의 길이와 키워드 셋만 받는다" | css-ui-4 "Value: <line-width>" · "Percentages: N/A" · css-backgrounds-3 "<line-width> = <length [0,∞]> \| thin \| medium \| thick" | 고침 |
| `2-summary.md`:227 | 사실 | `outline-offset` (확인 필요) → 확인 표시를 떼고 기본값 `0` 을 덧붙임 | css-ui-4 "By default, the outline is drawn starting just outside the border edge. However, it is possible to offset the outline and draw it beyond the border edge." · `outline-offset` "Initial: 0" | 고침 |
| `2-summary.md`:228 | 사실 | "다른 포커스 표시를 마련하는 것이 접근성에 좋다 (확인 필요)" → "포커스 외곽선을 없앨 때는 다른 포커스 표시를 반드시 마련한다 — 명세가 작성자에게 요구하는 것이다" | css-ui-4 "authors must not make the outline invisible on such elements without making sure an alternative highlighting mechanism is provided." | 고침 |
| `2-summary.md`:157, `1-question.md`:84(실습의 확인 방법) | 낡음 | "계산된 `outline-width` 가 0 으로 보이면 이 경우를 먼저 의심한다" → "계산된 `outline-style` 이 `none` 으로 보이면 이 경우다 — 계산된 `outline-width` 는 브라우저에 따라 0 이거나 적힌 두께 그대로다" · 실습의 "`outline-style` 줄을 지우면 0 으로 바뀌는지도 본다" → "외곽선이 사라지는지도 본다"(퀴즈 질문의 글은 그대로다) | Chrome 159 에서 `getComputedStyle` 로 쟀다 — `outline-width: thick; outline-style: none` 은 5px, `outline-width: 4px` 만 남기면 4px. 다른 브라우저는 재지 않았다 | 고침 |
| `2-summary.md`:21 · 29 · 64 ~ 82 · 154 · 198, `1-question.md` 1번, `3-answer.md` 1번 · 3번 | 구조(제안) | Chrome 159 가 이미 Level 4 초안대로 계산하므로, (2)절과 핵심 문장 3 · 질문 1 을 "0 으로 계산된다"가 아니라 "선이 그려지지 않는다(두께 값은 남는다)"를 축으로 다시 쓰는 안 — 절의 제목 「선 모양이 없으면 두께는 0 이 된다」와 질문의 글이 걸려 있어 지금은 덧말만 달았다 | 위의 두 판 대목 | 제안 |
| `3-answer.md`:40, `2-summary.md`:159 | 구조(제안) | 정답 4번의 제목 "「대략」일 뿐 — 정확한 값은 브라우저가 정한다" · 「어디서 틀리나 2」의 제목 "키워드를 정확한 px 로 믿었다"는 옛 명세 때의 말이다 — 제목은 고치지 못해 본문에서 풀었다(33 · 36 의 제안과 같다) | 위의 키워드 대목 | 제안 |
| `2-summary.md`:81 ~ 82 | 구조(제안) | 용어 상자 "계산된 값 — … 실제로 쓰는 최종 값"은 쓰이는 값의 풀이에 가깝다(38 의 제안과 같다) | 38 의 대목 | 제안 |
| `2-summary.md`:220 ~ 229 | 구조(제안) | "`outline-style: auto` 일 때는 `outline-width` 가 무시된다"를 「더 들어가면」에 한 줄 올리는 안(두께를 줬는데 달라지지 않는 또 하나의 경우) | css-ui-4 "The outline-width property is ignored when outline-style is auto." | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 초기값 `medium` · 상속 안 됨 · "Animation type: by computed value"(길이 사이를 이어 바꾼다) · 호환 자료의 지원 범위(Chrome 1 · Firefox 1.5 · Safari 1.2 · Edge 12 — 글은 지원 범위를 말하지 않는다) · 질문 2 · 5 ~ 7 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 4 · 확인하지 못함 0.

### cascade-specificity/01-specificity-calculation

본 것: `2-summary.md` 271줄 · `1-question.md` 140줄 · `3-answer.md` 204줄(615줄).

대조한 출처: Selectors 4 §「Calculating a selector’s specificity」 · CSS Cascading 5 §6.1 「Cascade Sorting Order」 · §7 · CSS 2 §6.4.3 · MDN 호환 자료 `css/selectors/is.json` · `not.json` · `where.json` · `css/at-rules/layer.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:223, `3-answer.md`:76 | 사실 | 인라인의 네 칸 표기 "널리 쓰는 설명용 표기이고, 명세는 … 별개 단계로 다룬다고 알려져 있다 (확인 필요)" · 정답 8번 "설명용 표기이고, 명세의 처리 방식은 따로 확인이 필요하다" → "옛 CSS 2 명세의 표기다(`style` 속성의 선언이면 a=1). 지금의 선택자 명세는 세 칸만 세고, `style` 속성 선언은 캐스케이드 명세가 명시도보다 앞선 별개 단계에서 우선시킨다" — 설명용으로 지어낸 표기가 아니라 옛 명세의 표기였다 | CSS 2 §6.4.3 "count 1 if the declaration is from is a 'style' attribute rather than a rule with a selector, 0 otherwise (= a)" · "Concatenating the four numbers a-b-c-d (in a number system with a large base) gives the specificity." · selectors-4 "count the number of ID selectors in the selector (= A) …" 세 칸 · css-cascade-5 「Element-Attached Styles」 "declarations that are attached directly to an element (such as the contents of a style attribute) rather than indirectly mapped by means of a style rule selector take precedence over declarations the same importance that are mapped via style rule."(차례가 Layers · Specificity 보다 앞) | 고침 |
| `2-summary.md`:222 | 낡음 | "오래된 브라우저의 지원 여부는 (확인 필요)" → `:is()` 는 Chrome 88 · Firefox 78 · Safari 14 부터, `:not()` 안의 선택자 목록은 Chrome 88 · Firefox 84 · Safari 9 부터 | 호환 자료의 `version_added` — `is` chrome 88 · firefox 78 · safari 14 · `not` 의 `selector_list` chrome 88 · firefox 84 · safari 9 | 고침 |
| `2-summary.md`:266, `3-answer.md`:28 | 사실 | "명시도가 완전히 같으면 나중에 나온 선언이 이긴다 (확인 필요)" · 정답 2번의 "(원본에 근거 없음 — 추론 …)" → 확인 표시를 떼고 "명시도 다음 단계가 나온 순서다"로 | css-cascade-5 의 차례 Origin and Importance → Context → Element-Attached Styles → Layers → Specificity → Order of Appearance · "The last declaration in document order wins." | 고침 |
| `2-summary.md`:267 | 사실 | `!important` (확인 필요) → 확인 표시를 떼고 "(출처와 중요도)"를 덧붙임 | 위의 차례의 첫 단계 "Origin and Importance" | 고침 |
| `2-summary.md`:268 · 269 | 사실 | `:where()` 의 명시도 0 · `*` 와 결합자가 점수를 더하지 않음 (확인 필요) → 확인 표시를 뗌 | selectors-4 "The specificity of a :where() pseudo-class is replaced by zero." · "ignore the universal selector" · 예 "UL OL+LI /* a=0 b=0 c=3 */" | 고침 |
| `2-summary.md`:270 | 사실 | 상속받은 값은 직접 맞는 규칙과 겨루지 않는다 (확인 필요) → 확인 표시를 떼고 "상속은 캐스케이드가 값을 내지 못했을 때에만 쓰인다"를 덧붙임 | css-cascade-5 §7 "When the cascade does not result in a value, the specified value must be found some other way. Inherited properties draw their defaults from their parent element through inheritance; all other properties take their initial value." | 고침 |
| `2-summary.md`:271 | 낡음 | "최근에는 `@layer` 로 묶은 계층이 명시도보다 먼저 비교된다 (확인 필요)" → "최근에는"을 빼고 지원 범위(Chrome 99 · Firefox 97 · Safari 15.4)를 적음 | 위의 차례(Layers 가 Specificity 앞) · 호환 자료 `layer` 의 `version_added` | 고침 |
| `2-summary.md`:13 · 20 ~ 23 · 173 ~ 180 · 237 | 구조(제안) | 글 전체가 네 칸 표기(인라인 · ID · 클래스 · 요소)를 축으로 삼는다. 지금의 명세대로 "선택자의 명시도는 세 칸 · 인라인은 그보다 앞선 단계"로 다시 쓰는 안 — 제목 · 질문 8 · 비유 표가 걸려 있어 본문은 두고 「구현 세부사항 대 언어 보장」과 정답 8번에서 풀었다 | 위의 대목 | 제안 |
| `2-summary.md`:138 ~ 141 · 183 | 구조(제안) | `:is()` · `:not()` 과 같은 규칙을 따르는 `:has()`, 가상클래스 한 개에 목록의 가장 높은 명시도를 더하는 `:nth-child(… of S)` 를 「더 들어가면」에 한 줄 올리는 안 | selectors-4 "The specificity of an :is(), :not(), or :has() pseudo-class is replaced by the specificity of the most specific complex selector in its selector list argument." · ":nth-child() or :nth-last-child() … the specificity of the pseudo-class itself (counting as one pseudo-class selector) plus the specificity of the most specific complex selector in its selector list argument (if any)" | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 칸의 배정(ID · 클래스와 속성과 가상클래스 · 요소와 가상요소) · 왼쪽 칸부터의 비교("the specificity with a larger A value is more specific; if the two A values are tied, then …") · `:is(.a, #b)` 가 맞은 쪽과 상관없이 `#b` 의 점수를 쓰는 것(명세의 예 ":is(em, #foo) has a specificity of (1,0,0) … when matched against any of <em>, <p id=foo>, or <em id=foo>") · `:not(#x) .card` 의 0,1,1,0 · `#demo p`(0,1,0,1) > `#target`(0,1,0,0) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 04 에서 더한 것)

- 크기의 논리 속성 글(`*-inline-size` · `*-block-size`)은 본문과 질문에 틀린 곳이 없었다 — 고친 것은 거의 「더 들어가면」의 `(확인 필요)` 줄과 지원 범위 칸이다. 같은 대목으로 대조한다: 상한 → 하한의 차례(CSS 2 §10.4 · §10.7) · 백분율이 내용에 달린 포함 블록에서 `0` / `none`(§10.7) · 블록 방향의 `min-content` · `max-content` · `fit-content` 는 자동 크기 · 논리 속성과 물리 속성의 짝은 캐스케이드 우선순위로(같은 축인 것은 쓰기 모드에 달렸다) · 지원 범위는 넷 다 Chrome 57 · Firefox 41 · Safari 12.1.
- `min-*` 의 초기값은 CSS Sizing 3 이 `auto`, CSS Logical Properties 1 의 표와 MDN 자료가 `0` 이다 — 오늘도 그대로다.
- `outline-*` 의 글: `outline-style: none` 일 때 `outline-width` 가 0 으로 계산된다는 원본의 팁은 CSS 2 · CSS UI 3 의 말이고, Level 3 권고의 2026-04 판은 빼자는 정정 후보를 달았으며 Level 4 초안은 뺐다. Chrome 159 는 적힌 두께를 그대로 계산값으로 낸다. `outline` · `outline-style` · `outline-color` · `outline-offset` 을 볼 때 같은 대목으로 대조한다(`outline-color` 의 `invert` 는 Level 4 에서 물러났고 `auto` 가 들어왔다 — 바뀐 것 목록에 있다).
- 캐스케이드 글: 원본은 명시도를 네 칸(인라인이 첫 칸)으로 적는다 — CSS 2 의 표기다. 지금의 차례(출처와 중요도 → 맥락 → 요소에 붙은 스타일 → 계층 → 명시도 → 나온 순서)로 `02-cascade-order` · `04-important` 를 대조한다.

## 묶음 05 (cascade-specificity 02 · 04 · 06 · 07 · 09) — 기준 `882ddf5bd`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 생성 문서 `--check` 통과. 검사기 테스트 통과, sync 테스트 35 는 세 번 돌려 세 번 모두 통과.

이 묶음에서 새로 받은 출처: CSS Custom Properties for Cascading Variables 1 · 2 편집자 초안(2026-10-09) <https://drafts.csswg.org/css-variables-1/> · <https://drafts.csswg.org/css-variables-2/> · CSS Values and Units 5 <https://drafts.csswg.org/css-values-5/> · CSS Properties and Values API 1 편집자 초안(2026-11-27) <https://drafts.css-houdini.org/css-properties-values-api-1/> · CSS Display 4 <https://drafts.csswg.org/css-display-4/> · CSS Transitions 1 <https://drafts.csswg.org/css-transitions-1/> · CSS Shadow 1 <https://drafts.csswg.org/css-shadow-1/> · Chrome 개발자 도구 문서 「Find invalid, overridden, inactive, and other CSS」 <https://developer.chrome.com/docs/devtools/css/issues> · MDN 호환 자료 `css/at-rules/property.json` · `css/properties/all.json` · `css/properties/custom-property.json` · `css/types/global_keywords.json`. 앞 묶음에서 받은 CSS Cascading 5 편집자 초안(2026-04-13) · Selectors 4 · CSS 2 「Assigning property values, Cascading, and Inheritance」 · HTML 표준 「Rendering」 · CSS Box 4 · CSS Box Alignment 3 · CSS Flexible Box Layout 1 · 호환 자료 `css/at-rules/layer.json` 도 다시 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록은 손대지 않았다. 다만 고친 문장과 질문의 답을 확인하려고 작은 페이지를 Chrome 159 에서 열어 계산값을 쟀다(레이어 안팎의 일반 · `!important` 선언, `all: unset` 을 준 버튼의 포커스 외곽선, 09 의 질문 2 · 3, 06 의 질문 3, flex 아이템인 `h3` 의 `display`) — 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 다른 브라우저는 재지 않았다.

### cascade-specificity/02-cascade-order

본 것: `2-summary.md` 319줄 · `1-question.md` 117줄 · `3-answer.md` 213줄(649줄).

대조한 출처: CSS Cascading 5 §6.1 「Cascade Sorting Order」 · §6.4.3 「Layer Ordering」 · §7 · 「revert」 · 「revert-layer」 · Selectors 4 · HTML 표준 「Rendering」 · MDN 호환 자료 `css/at-rules/layer.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:156 · 253 ~ 255 | 사실 | 「어디서 틀리나 6」 "레이어 밖이 더 세고 `!important` 에서는 뒤집힌다는 설명이 흔하다 — 원본 팁과 정반대다 (확인 필요)" · "정확한 순서는 명세에서 확인해야 한다 (확인 필요)" → "명세는 정반대로 정한다. 레이어에 넣지 않은 선언은 맨 마지막 레이어에 든 것으로 치고, 일반 선언끼리는 나중 레이어가, `!important` 선언끼리는 앞선 레이어가 이긴다" · "표의 `@layer` 자리는 두 줄 모두 거꾸로 읽어야 한다". (4)절 아래의 가리킴말 "의심스러운 점은" → "명세와 어긋나는 점은". 원본 팁을 옮긴 표는 두었다 | css-cascade-5 「Layers」 "any declaration not assigned to an explicit layer is added to an implicit final layer." · "for normal rules the declaration whose cascade layer is latest in the layer order wins, and for important rules the declaration whose cascade layer is earliest wins." · §6.4.3 "Unlayered rules are sorted later than any layered rules within the same parent layer" · Chrome 159 에서 잰 값(레이어 밖 `.l1` 이 레이어 안 `#l1` 을 이김 · 레이어 안 `.imp !important` 가 레이어 밖 `#imp !important` 를 이김) | 고침 |
| `2-summary.md`:270 | 사실 | UA 스타일시트 "명세는 권장 스타일만 제시한다 (확인 필요)" → "HTML 표준의 렌더링 절은 권하는 스타일을 적어 둘 뿐, 꼭 그렇게 그리라고 요구하지 않는다" | HTML 「Rendering」 "User agents are not required to present HTML documents in any particular way. However, this section provides a set of suggestions for rendering HTML documents" | 고침 |
| `2-summary.md`:271 | 낡음 | `@layer` 의 지원 범위 (확인 필요) → Chrome 99 · Firefox 97 · Safari 15.4 부터 | 호환 자료 `layer` 의 `version_added` | 고침 |
| `2-summary.md`:316 | 사실 | 인라인 `style` "선택자 명시도와 따로 취급되어 … 세다는 설명이 일반적이다 (확인 필요)" → "명시도보다 앞선 「요소에 직접 붙은 스타일」 단계에서, 선택자로 닿은 같은 출처 · 같은 중요도의 선언을 이긴다"(출처가 다르면 앞 단계에서 갈린다 — 사용자의 `!important` 는 인라인의 `!important` 를 이긴다) | css-cascade-5 「Element-Attached Styles」 "Separately for normal and important declarations, declarations that are attached directly to an element (such as the contents of a style attribute) … take precedence over declarations the same importance that are mapped via style rule." | 고침 |
| `2-summary.md`:317 | 사실 | "최근 명세에는 … 단계가 더 있다고 한다 (확인 필요)" → "명세의 차례에는 출처·중요도와 `@layer` 사이에 두 단계가 더 있다" | 같은 절의 차례 Origin and Importance → Context → Element-Attached Styles → Layers → Specificity → Order of Appearance | 고침 |
| `2-summary.md`:318 | 사실 | `:where()` 의 명시도 0 (확인 필요) → 확인 표시를 뗌 | selectors-4 "The specificity of a :where() pseudo-class is replaced by zero." | 고침 |
| `2-summary.md`:319 | 사실 | "`revert` · `revert-layer` 키워드는 캐스케이드의 앞 단계 값으로 되돌린다 (확인 필요)" → "`revert` 는 앞 출처의 값으로, `revert-layer` 는 앞 레이어의 값으로" | css-cascade-5 "The revert CSS-wide keyword rolls back the cascade to the cascaded value of the earlier origin." · "The revert-layer CSS-wide keyword rolls back the cascade similar to revert, except it works by cascade layer rather than by cascade origin." | 고침 |
| `2-summary.md`:320 | 사실 | 상속된 값 (확인 필요) → 확인 표시를 떼고 "캐스케이드가 값을 내지 못했을 때만"을 덧붙임 | css-cascade-5 §7 "When the cascade does not result in a value, the specified value must be found some other way. Inherited properties draw their defaults from their parent element through inheritance" | 고침 |
| `2-summary.md`:147 ~ 152 · 289 | 구조(제안) | (4)절의 표가 원본 팁의 `@layer` 자리를 그대로 싣는다(「어디서 틀리나 6」에서 바로잡는다). 표 자체를 명세의 여덟 줄(전환 → 중요 UA → 중요 사용자 → 중요 작성자 → 애니메이션 → 일반 작성자 → 일반 사용자 → 일반 UA)로 바꾸고 레이어는 그 안의 다음 단계로 따로 적는 안 | css-cascade-5 「Origin and Importance」의 목록 | 제안 |
| `2-summary.md`:25 ~ 39 · 191 · 285 | 구조(제안) | 글 전체의 축이 네 단계(출처와 중요도 → `@layer` → 명시도 → 소스 순서)다 — 원본의 구문을 따른 것이다. 그림에 "명세에는 문맥 · 요소에 붙은 스타일 두 단계가 더 있다"를 한 줄 올리는 안(지금은 「더 들어가면」에만 있다) | 위의 차례 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 전환 > `!important` > 애니메이션 > 일반 선언의 차례와 정답 8번 · `!important` 에서 출처의 순서가 거꾸로인 것 · (5)절의 예(`base` 의 `.btn.primary` 가 `theme` 의 `.btn` 에 진다 — Chrome 159 에서도 파랑) · 「어디서 틀리나 5」의 네 자리 표기(CSS 2 의 표기) · 명시도 `0,2,1` · `0,1,1` 의 셈 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### cascade-specificity/04-important

본 것: `2-summary.md` 229줄 · `1-question.md` 117줄 · `3-answer.md` 204줄(550줄).

대조한 출처: CSS Cascading 5 §6.1 · CSS 2 §6.4.3 · Selectors 4 · CSS Transitions 1 · Chrome 개발자 도구 문서.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:173 | 이해 | "네 자리 표기는 맨 앞에 칸 하나를 더 둔 꼴" — 무슨 칸인지 풀이가 없었다 → "맨 앞에 인라인 `style` 속성을 세는 칸 하나를 더 둔 꼴" | CSS 2 §6.4.3 "count 1 if the declaration is from is a 'style' attribute rather than a rule with a selector, 0 otherwise (= a)" | 고침 |
| `2-summary.md`:225 | 사실 | "`!important` 가 붙으면 이 출처들의 우선순위가 뒤집힌다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 두 차례(일반: 작성자 > 사용자 > 브라우저 기본 · 중요: 브라우저 기본 > 사용자 > 작성자)를 적음 | css-cascade-5 「Origin and Importance」 "Important user agent declarations · Important user declarations · Important author declarations · Animation declarations · Normal author declarations · Normal user declarations · Normal user agent declarations" | 고침 |
| `2-summary.md`:226 | 사실 | 인라인 `style` 의 일반 선언이 스타일시트의 `!important` 를 못 이긴다 (확인 필요) → 확인 표시를 떼고 까닭(중요도를 견주는 단계가 먼저)을 덧붙임 | 같은 절의 차례(Origin and Importance 가 Element-Attached Styles 보다 앞) · "Separately for normal and important declarations" | 고침 |
| `2-summary.md`:227 | 사실 | "맨 앞 칸은 인라인 스타일을 세는 칸으로 쓰이는 경우가 많다 (확인 필요)" → "인라인 스타일을 세는 칸이다 — 옛 CSS 2 명세의 표기다. 지금의 선택자 명세는 세 칸만 세고 …" | CSS 2 §6.4.3(위) · selectors-4 의 A · B · C 세 칸 | 고침 |
| `2-summary.md`:228 | 사실 | `@layer` 에서 `!important` 의 층 순서가 반대 (확인 필요) → 확인 표시를 떼고 "일반 선언끼리는 나중 층이, `!important` 선언끼리는 앞선 층이 이긴다" | 02 의 「Layers」 대목 | 고침 |
| `2-summary.md`:229 | 사실 | 개발자 도구에서 진 선언에 줄이 그어진다 (확인 필요) → 확인 표시를 뗌 | Chrome 개발자 도구 문서 "The Styles pane crosses out properties that are overridden by other properties according to the Cascading order." | 고침 |
| `2-summary.md`:230(새 줄) | 사실 | 본문의 "`!important` 는 다른 `!important` 로만 덮인다"는 선언끼리의 말이다 — 전환 중인 값은 `!important` 보다 앞이라는 줄을 「더 들어가면」에 더함(02 의 표와 맞춘다 · 본문과 질문 5 는 두었다) | css-cascade-5 의 목록 첫 줄 "Transition declarations" · css-transitions-1 "the transition adds a style called the current value to the CSS cascade at the level defined for CSS Transitions" | 고침 |
| `2-summary.md`:94 ~ 95 · 135 ~ 139 | 구조(제안) | 캐스케이드 용어 상자의 예 "`!important` 여부 → 명시도 → 선언 순서"와 승자 표에 레이어가 없다. 레이어를 쓰면 `!important` 끼리는 명시도보다 층이 먼저 갈린다는 줄을 표 아래에 올리는 안 | 02 의 「Layers」 대목 · Chrome 159 에서 잰 값 | 제안 |
| `2-summary.md`:160 ~ 168 · 202 | 구조(제안) | "정당한 사용은 두 가지뿐"은 원본 팁의 판단이다 — 「구현 세부사항 대 언어 보장」 표에 "정당한 사용의 목록 = 관행상의 판단" 줄을 더하는 안 | 명세에 없는 말(명세는 `!important` 의 쓰임을 접근성 요구로만 든다) | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `!important` 가 명시도와 상관없이 일반 선언을 이기는 것 · `!important` 끼리 명시도 → 나온 순서 · 선언 하나에만 걸리는 것 · 질문 3 의 답(`class` 속성 안의 차례는 상관없다) · 질문 1 ~ 7 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### cascade-specificity/06-custom-properties

본 것: `2-summary.md` 258줄 · `1-question.md` 140줄 · `3-answer.md` 259줄(657줄).

대조한 출처: CSS Custom Properties 1 · 2 · CSS Values and Units 5 「Resolving in Properties」 · 「Invalid Substitution」 · CSS Properties and Values API 1 · CSS Box 4 · MDN 호환 자료 `css/at-rules/property.json` · `css/properties/custom-property.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:210 | 낡음 | `@property` "브라우저마다 지원 시점이 다르다 (확인 필요)" → Chrome 85 · Firefox 128 · Safari 16.4 부터 | 호환 자료 `property` 의 `version_added` | 고침 |
| `2-summary.md`:254 | 사실 | `var()` 를 미디어 쿼리 · 선택자에 못 쓴다 (확인 필요) → 확인 표시를 떼고 "명세가 따로 정한 곳이 아니면 속성의 값 자리에서만 유효하다. 따로 정한 곳의 예는 컨테이너 쿼리의 조건이다" | css-values-5 "Unless otherwise specified, arbitrary substitution functions can be used in place of any part of any property’s value (including within other functional notations); and are not valid in any other context." · css-conditional-5 <https://drafts.csswg.org/css-conditional-5/> "The var(--query) value used in the query condition is substituted with the computed value of the --query custom property on the relevant query container" · Chrome 159 에서 잰 값(`@container style(--q: var(--q2,300px))` 의 규칙은 걸리고, `@container (width > var(--q))` 와 `@media (min-width: var(--np))` 의 규칙은 걸리지 않는다) | 고침 |
| `2-summary.md`:255 | 사실 | "`@property` 로 `syntax` 를 준 변수는 … 부드럽게 바뀌게 할 수 있다 (확인 필요)" → "`syntax` 에 `<length>` · `<color>` 같은 타입을 준 변수는 … — 그 타입의 값으로 사이 값을 계산한다"(`syntax: '*'` 로 등록한 변수는 등록하지 않은 것과 같아 "syntax 를 준"만으로는 넓다) | css-properties-values-api-1 §2.5 "custom property values interpolate by computed value, in accordance with the type that they parsed as." · §2.4 "If the registration’s syntax is the universal syntax definition, the computed value is the same as for unregistered custom properties" · css-variables-2 의 `--*` 정의 "Animation type: discrete" | 고침 |
| `2-summary.md`:256 | 사실 | 대체값 안의 `var()` (확인 필요) → 확인 표시를 뗌 | css-variables-2 「replace a var() function」 "If result contains the guaranteed-invalid value, and second arg was provided, set result to the result of substitute arbitrary substitution functions on second arg." | 고침 |
| `2-summary.md`:257 | 사실 | 순환 참조 (확인 필요) → 확인 표시를 떼고 "정의되지 않은 변수와 같은 상태다"를 덧붙임 | css-variables-2 "both --one and --two compute to the guaranteed-invalid value, since their substitution contexts have been marked as cyclic." | 고침 |
| `2-summary.md`:258 | 사실 | `getPropertyValue('--bg')` (확인 필요) → 확인 표시를 뗌 | css-variables-1 「APIs」 "They can still be accessed by their proper name via getPropertyValue()/etc." | 고침 |
| `3-answer.md`:43 | 사실 | 정답 3번 "(초기값이 0 이라는 점은 `padding` 의 일반 지식이다 — 원본에 근거 없음 — 추론)" → "(`padding` 의 초기값이 0 이라는 점은 원본에 없다 — 명세가 정한 값이다)" | css-box-4 의 `padding-*` "Initial: 0" · Chrome 159 에서 잰 값(질문 3 의 `.box` 는 `padding-top` 이 0px) | 고침 |
| `2-summary.md`:160 · 166 · 169 · 228 | 구조(제안) | "대체값은 변수가 정의되지 않았을 때만"은 명세로는 "변수의 값이 반드시 무효인 값일 때"다 — 선언이 없을 때 말고도 순환일 때와 `--x: initial` 로 되돌렸을 때가 든다. 「더 들어가면」에 한 줄 올리는 안(핵심 문장 4 와 질문 2 는 그대로 맞다) | css-variables-2 "a fallback value, which is used as the substitution value when the value of the referenced custom property is the guaranteed-invalid value." · "one wants to manually reset a custom property to the guaranteed-invalid value, using the keyword initial will do this." | 제안 |
| `2-summary.md`:165 | 구조(제안) | 문법 절의 "`var()` 는 속성의 **값** 자리에서만 쓴다"에 컨테이너 쿼리 조건이라는 예외를 덧붙이는 안(지금은 「더 들어가면」에만 적었다) | 위의 css-conditional-5 대목 | 제안 |
| `2-summary.md`:119 ~ 136 | 구조(제안) | 지금의 편집자 초안(2026-11-27)은 `@property` 의 세 설명자를 모두 생략할 수 있다고 적는다("While the <custom-property-name> is required, all of the descriptors are optional." · `inherits` 의 "Initial: true"). 글은 셋을 다 적은 예만 보여 틀린 곳은 없다 — 브라우저가 따라오면 (5)절에 한 줄 올리는 안 | 위의 대목(브라우저의 지원은 확인하지 않았다) | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 이름의 대소문자 구분("custom property names are not ASCII case-insensitive") · 기본 상속("Inherited: yes") · 값이 맞지 않을 때의 처리(css-values-5 "Either the property’s inherited value or its initial value depending on whether the property is inherited or not, respectively, as if the property’s value had been specified as the unset keyword." 와 "rather than falling back to an earlier value in the cascade") · `:root` 의 명시도 (0,1,0) · `inherits: false` 일 때 자손이 `initial-value` 를 보는 것 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 3 · 확인하지 못함 0.

### cascade-specificity/07-custom-properties-scope

본 것: `2-summary.md` 247줄 · `1-question.md` 173줄 · `3-answer.md` 255줄(675줄).

대조한 출처: CSS Custom Properties 1 · 2 · CSS Values and Units 5 「Invalid Substitution」 · CSS Properties and Values API 1.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:228 ~ 229 | 문장 | 「관련 자료」의 마지막 줄과 `## 용어 풀이` 사이에 빈 줄이 없었다 → 빈 줄을 넣음(제목 줄은 그대로) | 다른 주제의 같은 자리 | 고침 |
| `2-summary.md`:244 | 사실 | 변수도 폴백도 없으면 계산값 시점에 무효 → `unset` 처럼 (확인 필요) → 확인 표시를 뗌 | css-values-5 「Invalid Substitution」의 "Otherwise" 갈래(06 의 대목)와 "The same would happen if the custom property itself was unset, or contained an invalid var() function." | 고침 |
| `2-summary.md`:245 | 사실 | 값이 속성에 맞지 않으면 폴백도 쓰이지 않는다 (확인 필요) → 확인 표시를 뗌 | 같은 절의 예 `:root { --not-a-color: 20px; } p { background-color: var(--not-a-color); }` "the <p> elements will have transparent backgrounds" · 폴백은 변수의 값이 반드시 무효인 값일 때만(06 의 대목) | 고침 |
| `2-summary.md`:246 | 사실 | `inherits: false` "그러면 이 문서의 스코프 규칙이 달라진다 (확인 필요)" → "그러면 자손은 조상의 값이 아니라 등록할 때 준 초기값을 보므로 …" | css-properties-values-api-1 §3.2 "controlling whether or not the property inherits by default" · §3.3 "controlling the property’s initial value" | 고침 |
| `2-summary.md`:247 | 사실 | 이름의 대소문자 구분 (확인 필요) → 확인 표시를 뗌 | css-variables-2 "While both --foo and --FOO are valid, they are distinct properties" | 고침 |
| `2-summary.md`:248 | 사실 | `setProperty` 로 "그 아래만 다시 칠하게 할 수 있다 (확인 필요)" → "한 요소의 변수만 바꿀 수 있다 — 인라인 스타일로 선언한 것과 같아서, 그 요소와 자손의 `var(--accent)` 만 새 값을 쓴다"("다시 칠한다"는 브라우저의 그리기에 대한 말이라 출처가 없어 값의 범위로 바꿨다) | css-variables-1 「APIs」(`getPropertyValue()` · `setProperty()` 로 이름 그대로 다룬다) · 상속("Inherited: yes") | 고침 |
| `2-summary.md`:106 ~ 107 · 186 · 219 | 구조(제안) | 06 과 같다 — "폴백은 변수가 정의되지 않았을 때만"에 순환 · `initial` 의 경우를 「더 들어가면」에 한 줄 올리는 안 | 06 의 대목 | 제안 |

문장 다듬기: 1줄(빈 줄 하나 — 위 표).

맞다고 확인한 것(고치지 않음): 선언된 요소와 자손에서만 보이는 것(상속) · 가장 가까운 조상의 값 · `:root` 에 같은 이름이 있으면 폴백이 쓰이지 않는 것 · 한 요소에서 변수 선언끼리 명시도로 겨루는 것 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### cascade-specificity/09-all-property

본 것: `2-summary.md` 277줄 · `1-question.md` 145줄 · `3-answer.md` 244줄(666줄).

대조한 출처: CSS Cascading 5 「Resetting All Properties: the all property」 · 「revert」 · 「revert-layer」 · 「revert-rule」 · CSS Display 4 · CSS Flexible Box Layout 1 · CSS Box Alignment 3 · HTML 표준 「Rendering」 · MDN 호환 자료 `css/properties/all.json` · `css/types/global_keywords.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:190 | 이해 | 「어디서 틀리나 2」 "`inline` 이 되는 것은 사실이지만" — 바로 앞 줄이 블록 수준으로 바뀐다고 해 앞뒤가 엇갈려 읽힌다 → "지정된 값이 `inline` 이 되는 것은 사실이지만"(정답 7번의 제목 "지정값은 `inline` 이지만"과 맞춘다) | css-flexbox-1 "The display value of a flex item is blockified" · Chrome 159 에서 잰 값(flex 컨테이너 안의 `all: unset` `h3` 는 계산된 `display` 가 `block`) | 고침 |
| `2-summary.md`:273 | 사실 | `direction` · `unicode-bidi` 가 빠진 까닭 "… 망가뜨리지 않게 하려는 것으로 보인다 (확인 필요)" → "명세는 이렇게 적는다 — 두 속성은 사실 마크업 수준의 기능이라, 글 방향은 작성자의 스타일시트가 아니라 HTML 의 `dir` 속성 같은 마크업으로 정해야 한다" | css-cascade-5 "Note: The excepted CSS properties direction and unicode-bidi are actually markup-level features, and should not be set in the author’s style sheet. … Authors should use the appropriate markup, such as HTML’s dir attribute, instead." | 고침 |
| `2-summary.md`:274 | 사실 | `all` 은 CSS 속성만 건드린다 (확인 필요) → 확인 표시를 뗌 | 같은 절 "The all property is a shorthand that resets all CSS properties except direction and unicode-bidi." | 고침 |
| `2-summary.md`:275 | 사실 | "키보드 포커스 표시까지 사라질 수 있어 (확인 필요)" → "사라진다 — 브라우저 기본 스타일의 `:focus-visible { outline: auto; }` 도 작성자 선언인 `all: unset` 에 진다" | HTML 「Rendering」 ":focus-visible { outline: auto; }" · 출처의 차례(일반 작성자 선언이 일반 UA 선언보다 앞) · Chrome 159 에서 잰 값(포커스를 준 `all: unset` 버튼의 `outline-style` 은 `none`, 보통 버튼은 `auto`) | 고침 |
| `2-summary.md`:276 | 사실 | `:host { all: initial; }` (확인 필요) → 명세가 드는 쓰임(위젯의 루트 요소)을 앞에 적고 확인 표시를 뗌 | css-cascade-5 "if an author specifies all: initial on an element, it will block all inheritance and reset all properties … This can be useful for the root element of a \"widget\" included in a page, which does not wish to inherit the styles of the outer page." | 고침 |
| `2-summary.md`:277 | 낡음 | "`revert` · `revert-layer` 를 지원하기 시작한 시점은 다르다 (확인 필요)" → `all` Chrome 37 · Firefox 27 · Safari 9.1 · `revert` Chrome 84 · Firefox 67 · Safari 9.1 · `revert-layer` Chrome 99 · Firefox 97 · Safari 15.4 | 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:278(새 줄) | 낡음 | 문법 줄 `all: initial \| inherit \| unset \| revert \| revert-layer` 는 원본의 구문이다 — 지금의 편집자 초안은 `revert-rule` 을 더했다는 줄을 「더 들어가면」에 더함(문법 줄과 표는 두었다) | css-cascade-5(2026-04-13) `all` "Value: initial \| inherit \| unset \| revert \| revert-layer \| revert-rule" · "the cascaded value is rolled back such that the specified value is calculated as if the current style rule had not been present at all." · 호환 자료 `revert-rule` chrome 148 · firefox 150 · safari 27 | 고침 |
| `2-summary.md`:161 · 167 ~ 173 | 구조(제안) | 문법 줄과 키워드 표에 `revert-rule` 줄을 더하는 안(질문 9 는 두 키워드만 묻는다) | 위의 대목 | 제안 |
| `2-summary.md`:136 ~ 137, `3-answer.md`:92 | 구조(제안) | "`revert-layer` 는 … 바로 앞 레이어의 값을 쓴다"에 "같은 출처에 앞 레이어의 선언이 없으면 앞 출처로 물러난다"를 덧붙이는 안 | css-cascade-5 "Note: If there are no lower-precedence declarations in the same cascade origin as the revert-layer value, the cascaded value will roll back to the previous origin." | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `all` 이 커스텀 속성을 건드리지 않는 것("It does not reset custom properties") · 키워드만 받는 것("It only accepts the CSS-wide keywords.") · `display` 의 초기값 `inline` · `align-self` 의 초기값 `auto` · 작성자 출처의 `revert` 가 사용자 → UA 로 물러나고 거기에도 없으면 `unset` 과 같은 것 · 질문 2(Chrome 159 에서 `align-self` 가 `auto` 가 되고 버튼이 컨테이너의 너비 400px 로 늘어남) · 질문 3(테두리 `rgb(255, 99, 71)` · 글 방향 `rtl`) · 질문 1 ~ 9 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 05 에서 더한 것)

- 캐스케이드 갈래의 글도 본문과 질문에는 틀린 곳이 없었다 — 고친 것은 거의 「더 들어가면」의 `(확인 필요)` 줄과 지원 범위 칸이다. 틀린 것은 원본 팁의 `@layer` 자리 하나(레이어 밖이 일반 선언에서 더 세고 `!important` 에서는 레이어 안이 더 세다 — 원본은 둘 다 거꾸로다)였다. `layer` 를 다루는 글이 나오면 같은 대목(「Layers」 · §6.4.3)으로 대조한다.
- 변수의 글: `var()` 의 치환과 "계산값 시점의 무효"는 Level 2 초안에서 CSS Values 5 로 옮겨 갔다 — 대목을 찾을 때 css-values-5 의 「Resolving in Properties」 · 「Invalid Substitution」을 본다. 폴백이 쓰이는 조건은 "선언이 없을 때"가 아니라 "값이 반드시 무효인 값일 때"다(순환 · `initial` 포함).
- CSS 전역 키워드에 `revert-rule` 이 더해졌다(편집자 초안 2026-04-13 · Chrome 148 · Firefox 150 · Safari 27). `initial-inherit-unset-revert` 류의 글에서 키워드의 목록을 "다섯"이라고 세면 대조한다.
- `@property` 의 설명자는 지금의 초안에서 모두 생략할 수 있다 — "셋 다 꼭 적어야 한다"는 문장이 나오면 초안과 브라우저의 동작을 따로 확인한다.

## 묶음 06 (color-background 18 · 21 · 22 · 23 · filter-effects 16) — 기준 `2bc385b2c`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 생성 문서 `--check` 통과. 검사기 테스트 387 · sync 테스트 35 통과.

이 묶음에서 새로 받은 출처: CSS Images 3 · 4 편집자 초안 <https://drafts.csswg.org/css-images-3/> · <https://drafts.csswg.org/css-images-4/> · CSS Color Adjustment 1 <https://drafts.csswg.org/css-color-adjust-1/> · CSS Masking 1 <https://drafts.csswg.org/css-masking-1/> · Chrome 개발자 도구 문서 「Emulate CSS media features」 <https://developer.chrome.com/docs/devtools/rendering/emulate-css> · MDN 호환 자료 `css/types/gradient.json` · `css/properties/caret-color.json` · `caret-shape.json` · `caret-animation.json` · `forced-color-adjust.json` · `print-color-adjust.json` · `mask-type.json` · `css/at-rules/media.json`. 앞 묶음이 받아 둔 CSS UI 4(2026-11-13 판) · CSS Backgrounds 3 · CSS Color 4 · Media Queries 5 도 다시 썼다. 받아 둔 원문은 저장소에 싣지 않았다.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록은 손대지 않았다. 고친 문장과 질문의 답은 작은 페이지를 Chrome 159 에서 열어 쟀다 — 계산값(`getComputedStyle`), 강제 색상 모드(`--force-high-contrast` 로 띄운 창 — `forced-colors: active` 가 참), 화면 그림의 픽셀 값(마스크), PDF 인쇄의 픽셀 값. 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 다른 브라우저는 재지 않았다.

### color-background/18-repeating-radial-gradient

본 것: `2-summary.md` 237줄 · `1-question.md` 120줄 · `3-answer.md` 172줄(529줄).

대조한 출처: CSS Images 3 「Radial Gradients」 · 「Repeating Gradients」 · 「Interpolation」 · CSS Images 4 「Interpolating `<gradient>`」 · MDN 호환 자료 `css/types/gradient.json` · `css/at-rules/property.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:190 | 사실 | "`at` 생략 시 중심이 상자 가운데다 — CSS 명세 (확인 필요)" → 확인 표시를 뗌 | css-images-3 "`<position>` … If this argument is omitted, it defaults to center." | 고침 |
| `2-summary.md`:191 | 사실 | "애니메이션 가능하지 않다 — 원본 데이터의 주장 — 명세 세부는 확인 필요" → "CSS Images 3 — 이미지 값의 보간은 이 단계에서 정하지 않고, 구현은 중간 단계 없이 바꿔야 한다. 그라디언트끼리의 보간은 Level 4 초안에 적혀 있지만 Chrome 159 에서는 `transition` 이 시작되지 않는다" | css-images-3 §6 "Interpolation of `<image>` values is not defined in this level. Implementations must abruptly transition them" · css-images-4 §7.4 "Gradient images can be interpolated directly in CSS transitions and animations" · Chrome 159 에서 잰 값(`transition: background-image 2s` 를 건 뒤 1초 시점의 계산값이 이미 끝 값이고, 돌고 있는 전환 목록에 `background-image` 가 없다) | 고침 |
| `2-summary.md`:232 | 사실 | "모양을 생략하면 기본값은 `ellipse` 라고 알려져 있다 (확인 필요)" → "`ellipse` 다. 다만 크기를 길이 하나로 적었으면 `circle` 이 된다" | "If `<radial-shape>` is omitted, the ending shape defaults to a circle if the `<radial-size>` is a single `<length>`, and to an ellipse otherwise." | 고침 |
| `2-summary.md`:233 | 사실 | `<size>` 를 생략하면 `farthest-corner` (확인 필요) → 확인 표시를 떼고 "길이로 적을 때 원은 반지름 하나, 타원은 가로 · 세로 둘"을 덧붙임 | "If omitted it defaults to farthest-corner." · `<radial-size> = <radial-extent> \| <length [0,∞]> \| <length-percentage [0,∞]>{2}` | 고침 |
| `2-summary.md`:234 | 사실 | "첫 정지점이 0 이 아니면 반복은 중심 쪽으로도 거꾸로 이어진다고 명세가 정한다 (확인 필요)" → 확인 표시를 떼고 명세의 말을 옮김 | "the color-stops are repeated infinitely in both directions, with their positions shifted by multiples of the difference between the last specified color-stop’s position and the first specified color-stop’s position." | 고침 |
| `2-summary.md`:237 | 사실 · 이해 | "그라디언트 대신 `@property` 로 등록한 사용자 정의 속성을 정지점 위치에 넣으면 움직이는 물결을 만들 수 있다고 알려져 있다 (확인 필요)" → "그라디언트를 통째로 바꿔 끼우는 대신, 길이로 등록한 속성을 정지점 위치에 넣고 그 속성에 `transition` 을 걸면 …"(「그라디언트 대신」이 무엇을 대신하는지 읽히지 않았다) + 지원 범위 | Chrome 159 에서 잰 값(`--r` 을 `<length>` 로 등록하고 0px → 20px 로 2초 전환, 1초 시점에 `--r` 이 9.9996px 이고 배경의 정지점이 9.9996px · 19.9996px · 29.9996px) · 호환 자료 `@property` chrome 85 · firefox 128 · safari 16.4 | 고침 |
| `2-summary.md`:192 · 235 · 236 | — | 날카로운 경계의 매끈함이 렌더러마다 다르다 · 1 ~ 2px 반복이 모아레처럼 보인다 · `conic-gradient()` 와 겹쳐 레이더 바늘을 만든다 — 화면을 눈으로 봐야 하는 주장이라 출처로 확인하지 못했다. 표시는 그대로 두었다. 명세가 적는 것은 "출력 기기의 해상도로 그릴 수 없을 만큼 반복 단위가 짧으면 평균 색의 단색으로 칠한다"는 것뿐이다 | css-images-3 "the implementation must find the average color of the gradient and render the gradient as a solid-color image" | 확인하지 못함 |
| `2-summary.md`:138 ~ 139 | 구조(제안) | 문법 줄 `[<shape> <size> at <position>,]?` 는 원본의 구문이다. 명세의 꼴은 `[ <radial-shape> \|\| <radial-size> ]? [ at <position> ]?` 로 셋을 따로 생략할 수 있고 모양과 크기의 차례도 자유롭다 — 「문법」에 한 줄 더하는 안 | 위의 문법 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 반복 단위의 길이 = 마지막 정지점 − 첫 정지점 · 같은 위치의 두 정지점에서 색이 바로 바뀌는 것("In effect, the color suddenly changes at that position") · 끝 색과 시작 색이 다르면 마디의 경계가 끊기는 것("will produce sharp transitions if the gradient does not start and end with the same color") · 위치를 적지 않으면 한 마디가 그라디언트 전체를 덮는 것 · 질문 1 ~ 8 의 답(질문 7 은 Chrome 159 에서 잰 값과 같다).

갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### color-background/21-caret-color

본 것: `2-summary.md` 232줄 · `1-question.md` 121줄 · `3-answer.md` 179줄(532줄).

대조한 출처: CSS UI 4(2026-11-13 판) 「Insertion caret」 · 「Coloring the Insertion Caret: the caret-color property」 · `caret-animation` · `caret-shape` · MDN 호환 자료 `css/properties/caret-color.json` · `caret-shape.json` · `caret-animation.json` · 이 저장소의 원본 항목 데이터(`playground/_source/css/color-background.json`).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:118, `3-answer.md`:53 | 사실 | "(원본에 근거 없음 — 추론: 색 값은 사이 값을 계산할 수 있다)" → 명세의 근거를 적음("애니메이션 방식은 「계산값으로」"). 정답 5번의 근거 줄에서도 같은 단서를 뗌 | css-ui-4 `caret-color` "Animation type: by computed value" · Chrome 159 에서 잰 값(아래 228줄) | 고침 |
| `2-summary.md`:161 | 이해 | "키워드에 「커서색상」이 있어 헷갈리기 쉽다" — 어떤 키워드인지 풀이가 없다(CSS 키워드로 읽힌다) → "원본 항목의 검색 키워드에" | 원본 항목 데이터의 `keywords` 에 "커서색상" | 고침 |
| `2-summary.md`:187 | 낡음 | "캐럿의 모양 · 굵기 · 깜빡임 속도 — 이 속성의 범위 밖 — 브라우저와 운영체제가 정한다 (확인 필요)" → 범위 밖인 것은 맞고, 모양과 깜빡임은 `caret-shape` · `caret-animation` 이 다룬다고 덧붙임 | css-ui-4 "The caret-color, caret-animation, and caret-shape properties give the author some amount of control over the appearance of the caret." | 고침 |
| `2-summary.md`:228 | 사실 | "`:focus` 와 `transition` 으로 캐럿 색이 서서히 바뀌게 할 수 있다 (확인 필요)" → 확인 표시를 떼고 잰 값을 적음 | Chrome 159 에서 잰 값(`red` → `blue` 2초 전환을 정확히 1초 지점에 멈춘 계산값 `rgb(128, 0, 128)` — 처음에 적은 `rgb(128, 0, 127)` 은 1초를 조금 지난 때의 값이라 다시 쟀다) | 고침 |
| `2-summary.md`:229 | 사실 | "명세는 `auto` 일 때 브라우저가 배경과 대비가 충분한 색을 고르도록 권한다는 설명이 있다 (확인 필요)" → "`currentcolor` 를 쓰는 것이 좋다고 적고, 대비가 나게 스스로 조정해도 된다고 허락한다 — 「해야 한다」가 아니라 「해도 된다」" | "auto — User agents should use currentColor. User agents may automatically adjust the color of caret to ensure good visibility and contrast with the surrounding content" | 고침 |
| `2-summary.md`:230 | 낡음 | "캐럿의 모양을 정하는 별도 속성이 제안된 적이 있다 (확인 필요)" → `caret-shape`(`auto \| bar \| block \| underscore`) · `caret-animation` 과 지원 범위(Chrome · Edge 144 · 140, Firefox · Safari 없음 — 호환 자료에서 Edge 는 Chrome 과 같은 판이라 「Chrome 만」을 바로잡았다) | css-ui-4 `caret-shape` "Value: auto \| bar \| block \| underscore" · 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:231(새 줄) | 낡음 | 문법 줄 `caret-color: auto \| <color>` 는 원본의 구문이다 — 2026-11-13 의 초안은 둘째 값을 더했다는 줄을 「더 들어가면」에 더함(문법 줄과 표는 두었다) | css-ui-4 "Value: auto \| `<color>` [auto \| `<color>`]?" · "If caret-shape is block … then it determines the color of the text overlapping the caret." · Chrome 159 에서 `CSS.supports('caret-color', 'black yellow')` 가 `false` | 고침 |
| `2-summary.md`:232 | — | "비밀번호 입력칸이나 숫자 입력칸에서도 같은 방식으로 작동하는지는 브라우저마다 다를 수 있다 (확인 필요)" — Chrome 159 에서 두 입력칸의 계산값은 지정한 색이지만 캐럿이 실제로 그 색으로 그려지는지는 화면 없이 재지 못했다 | — | 확인하지 못함 |
| `2-summary.md`:175 | 구조(제안) | 「어디서 틀리나 5」의 제목 "글자 색과 같은 배경에서 캐럿이 묻힌다"는 본문("캐럿 색을 배경색과 비슷하게 고르면")과 어긋난다 — 제목을 "배경과 비슷한 캐럿 색은 묻힌다" 쪽으로 바꾸는 안 | 본문과 제목의 대조 | 제안 |
| `2-summary.md`:76 ~ 78 · 171 ~ 172 | 구조(제안) | "`auto` 는 `currentcolor` 또는 브라우저 기본값 — 어느 쪽인지는 브라우저가 고른다"는 원본의 말이다. 명세는 "`currentcolor` 가 권장, 대비를 위해 조정해도 된다"로 더 좁다 — 본문을 명세의 말로 바꾸는 안(질문 2 · 8 의 답과 핵심 문장 2 가 걸려 있어 두었다. 틀린 말은 아니다) | 위의 `auto` 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 초기값 `auto` · 상속됨("Inherited: yes" — Chrome 159 에서 `form` 에 준 값이 `input` · `textarea` 의 계산값으로 내려간다) · 적용 대상("text or elements that accept text input") · 마우스 포인터는 캐럿이 아닌 것("is not a caret (it’s a cursor)") · 지원 범위를 적은 문장은 없다 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 3 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### color-background/22-forced-color-adjust

본 것: `2-summary.md` 226줄 · `1-question.md` 110줄 · `3-answer.md` 155줄(491줄).

대조한 출처: CSS Color Adjustment 1 「Forced Color Palettes」 · 「Properties Affected by Forced Colors Mode」 · 「Opting Out of a Forced Color Palette: the forced-color-adjust property」 · Media Queries 5 「Detecting Forced Colors Mode」 · Chrome 개발자 도구 문서 「Emulate CSS media features」 · MDN 호환 자료 `css/properties/forced-color-adjust.json` · `css/at-rules/media.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:24 · 34 ~ 35 · 87 ~ 102 · 149 · 190 · 197 | 사실 | `preserve-parent-color` 는 "`color` 는 부모 것을 상속, 나머지는 `auto` 처럼 자동 조정"(원본 데이터의 말) → "물려받는 `color` 는 부모에서 실제로 쓰인 색, 나머지는 `none` 과 같다(조정받지 않는다)". 한눈에 표 · 그림 · 「동작 방식 (3)」 · 값 표 · 「언제 쓰고 언제 안 쓰나」 · 핵심 문장 3 을 함께 고침. 쓰임(글 속 SVG)을 덧붙임 | css-color-adjust-1 "preserve-parent-color — In forced colors mode, if the color property inherits from its parent (i.e. there is no cascaded value or the cascaded value is currentColor, inherit, or another keyword that inherits from the parent), then it computes to the used color of its parent’s color value. **In all other respects, behaves the same as none.**" · "Note: This value is intended solely to get a reasonable behavior from embedded SVG elements" · Chrome 159 에서 잰 값(강제 색상 모드에서 부모의 `color` 가 `rgb(0, 0, 0)` 으로 조정될 때, 이 값을 준 자식은 `color` 가 `rgb(0, 0, 0)`, 지정한 배경색 `rgb(59, 130, 246)` · 테두리색 · `box-shadow` · 그라디언트는 그대로. `color` 를 직접 적은 자식은 그 색이 남고, `none` 을 준 자식은 부모의 원래 색 `rgb(1, 2, 3)` 을 물려받는다) | 고침 |
| `3-answer.md`:59 ~ 60 | 질문정답 | 정답 7번 "`color` 만 부모의 값을 이어받게 하고, 배경 등 나머지 색은 `auto` 처럼 자동 조정한다. 모든 색을 지키려면 `none` 이 필요하다" → "`none` 과 다르게 다뤄지는 것은 `color` 하나다 … 나머지 색은 `none` 과 똑같이 조정받지 않는다" | 위와 같은 대목 | 고침 |
| `1-question.md`:48 | 질문정답 | 질문 7 "조정을 받지 않는 색은 어디까지인가?" → "`none` 을 적었을 때와 다르게 다뤄지는 색은 어디까지인가?" — 앞의 물음대로면 바른 답이 "`color` 를 뺀 나머지 전부"가 되어 정답의 제목("`color` 하나뿐이다" — 바꾸지 못하는 자리)이 틀린 답이 된다. 질문과 정답이 틀린 사실 위에 짝지어 있어 질문의 글을 고쳤다(질문의 제목 줄 · 번호는 그대로) | 위와 같은 대목 | 고침 |
| `2-summary.md`:178 | 사실 | "값 셋 · 기본값 · 상속 · 애니메이션 불가 — CSS 명세 (원본 재료의 서술)" → 명세의 속성 정의로 확인했다고 적음 | "Value: auto \| none \| preserve-parent-color · Initial: auto · Inherited: yes · Animation type: not animatable" | 고침 |
| `2-summary.md`:180 | 사실 | "강제 색상 모드를 켜는 방법 — 운영체제 · 브라우저 (확인 필요)" → "운영체제(색 테마) · 브라우저" | "Operating systems can provide built-in color themes, such as Windows’ high contrast black-on-white and high-contrast white-on-black themes." | 고침 |
| `2-summary.md`:181 | 낡음 | "어느 브라우저가 지원하나 — 브라우저마다 다름 (확인 필요)" → Chrome 89 · Edge 79 · Firefox 113 · Safari 없음 · `preserve-parent-color` 는 Chrome 106 부터, Firefox 없음 | 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:219 ~ 220 | 사실 | `@media (forced-colors: active)` · 시스템 색 키워드 (확인 필요) → 확인 표시를 떼고 "시스템 색으로 적은 색은 `auto` 에서도 바뀌지 않는다"를 덧붙임 | "user agents will match the forced-colors media query and must provide the required color palette through the CSS system colors" · "if its computed value is a color other than a system color, its used value is instead forced to a system color" · Chrome 159 에서 잰 값(`Canvas` · `LinkText` · `ButtonText` 로 적은 색은 그대로) | 고침 |
| `2-summary.md`:221 | 사실 | 조정 대상 · 그림자 · 배경 이미지 "…고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 "`background-color` 는 투명도를 지킨다"를 덧붙임 | 명세의 속성 목록 · "box-shadow and text-shadow compute to none · background-image computes to none unless the original value contains a url() function" · "its alpha channel is taken from the original background-color value" · Chrome 159 에서 잰 값(`rgba(255, 0, 0, 0.5)` → `rgba(255, 255, 255, 0.5)`) | 고침 |
| `2-summary.md`:222 | 사실 | "대표적인 강제 색상 모드는 Windows 의 고대비(대비 테마) 기능이다 (확인 필요)" → "Windows 의 고대비 테마다 — 명세도 이것을 예로 든다" + Apple 의 플랫폼에는 없다는 것. 「대비 테마」라는 이름은 받아 둔 출처에 없어 뺐다 | 위의 「Forced Color Palettes」 대목 · 호환 자료 `forced-colors` 의 safari 주석 "`forced-colors: active` is never true, as Apple platforms have no forced colors mode." | 고침 |
| `2-summary.md`:223 | 사실 | "개발자 도구에서 `forced-colors` 를 흉내 내어 켜 볼 수 있는 경우가 있다 (확인 필요)" → Chrome 개발자 도구 Rendering 탭의 항목 이름을 적음 | Chrome 개발자 도구 문서 "Emulate CSS media feature forced-colors" | 고침 |
| `2-summary.md`:224 ~ 226(새 줄 셋) | 사실 | 「더 들어가면」에 더함 — 명세가 `none` 을 쓰라고 하는 때(작성자가 스스로 색을 조정할 때만 — 명세는 시스템 색을 쓰라고까지는 하지 않아 시스템 색은 예로만 적음) · UA 스타일시트가 `svg` 에 `preserve-parent-color` 를 주는 것 · 명세의 "애니메이션할 수 없음"과 Chrome 의 동작 | "Authors should only use this value when they are themselves adjusting the colors to support the user’s color and contrast needs" · "svg\|svg { forced-color-adjust: preserve-parent-color; }" · Chrome 159 에서 잰 값(강제 색상 모드에서 `svg` 의 계산값이 `preserve-parent-color`, `@keyframes` 에 적은 값은 절반 지점에서 바뀐다) | 고침 |
| `2-summary.md`:153 ~ 156 | 구조(제안) | 「어디서 틀리나 1」의 "색이 의미를 담을 때만 `none`"은 원본 팁의 기준이고 명세의 기준("작성자가 스스로 조정할 때만")과 다르다 — 본문을 명세의 기준으로 다시 쓰고 `@media (forced-colors: active)` 의 예를 더하는 안(질문 4 · 핵심 문장 5 가 걸려 있다) | 위의 `none` 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `auto` 에서 배경 · 글자색이 시스템 색으로 바뀌는 것(Chrome 159: 배경 `rgb(255, 255, 255)` · 글자 `rgb(0, 0, 0)` · 그라디언트는 `none`) · `none` 에서 그대로 남는 것 · 부모의 `none` 이 자식에게 상속되는 것(질문 1) · 모드가 꺼져 있으면 차이가 없는 것(질문 3) · 질문 1 ~ 6 · 8 의 답.

갈래별 수: 사실 8 · 질문정답 2 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### color-background/23-print-color-adjust

본 것: `2-summary.md` 225줄 · `1-question.md` 108줄 · `3-answer.md` 162줄(495줄).

대조한 출처: CSS Color Adjustment 1 「Performance-based Color Adjustments」 · 「Ink Economy: the print-color-adjust property」 · 「The color-adjust Shorthand」 · MDN 호환 자료 `css/properties/print-color-adjust.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:129 · 176 · 189, `3-answer.md`:61 ~ 62 | 사실 | "애니메이션할 수 없다 — `transition` 이나 `@keyframes` 로 두 값 사이를 옮겨 갈 수 없다" → "서서히 바꿀 수 없다 — 중간 값이 없다. 원본 데이터는 「불가」, 명세의 표기는 「불연속」 — `@keyframes` 에 적으면 절반 지점에서 한 번에 바뀐다". 보장 표 · 「언제 쓰고 언제 안 쓰나」 · 정답 7번의 본문을 함께 맞춤 | css-color-adjust-1 `print-color-adjust` "Animation type: discrete" · Chrome 159 에서 잰 값(4초 `@keyframes` 의 1초 시점 `economy`, 3초 시점 `exact`) | 고침 |
| `2-summary.md`:159 · 179 | 사실 | "브라우저가 글자색도 함께 조정하는지는 브라우저마다 다를 수 있다 (확인 필요)" → 명세가 드는 예(배경을 무시하고 글자색을 어둡게)를 적고, 실제로 하는지는 브라우저가 정한다고 적음 | "economy — For example, if the document is being printed, a user agent might ignore any backgrounds and adjust text color to be sufficiently dark, to minimize ink usage." | 고침 |
| `2-summary.md`:165 | 낡음 | "어떤 브라우저 버전부터 표준 이름을 받는지는 이 문서의 재료에 없다 (확인 필요)" → Chrome 136 · Firefox 97 · Safari 15.4 부터, 그 앞의 Chrome(17) · Safari(6)는 `-webkit-` 판만 | 호환 자료의 `version_added` 와 `prefix` | 고침 |
| `2-summary.md`:218 | 사실 | "사용자 옵션과 `print-color-adjust` 가 함께 결과를 정한다 (확인 필요)" → 명세는 사용자의 선택을 이 힌트보다 앞세우라고 적는다 | "If user agents allow users to control this aspect of the document’s display, the user preference must be respected more strongly than the hint provided by print-color-adjust." · `exact` "should not be tweaked or changed except at the user’s request" | 고침 |
| `2-summary.md`:219 | 사실 | "인쇄뿐 아니라 색 최적화 전반에 대한 힌트로 정의되어 있다는 설명이 있다 (확인 필요)" → 명세의 말을 옮김(프린터나 그 비슷한 기기) | "provides a hint to the user-agent about how it should treat color and style choices that might be expensive or generally unwise on a printer or similar device" | 고침 |
| `2-summary.md`:220 | 낡음 | "예전에는 `color-adjust` 라는 이름도 쓰였다 (확인 필요)" → Firefox 48 부터의 이름 · 명세에는 단축 속성으로 남아 있지만 쓰지 말라고 적혀 있다 · Chrome 159 는 받지 않는다 | 호환 자료 firefox `alternative_name: color-adjust` 48 · "The color-adjust shorthand is currently deprecated." · Chrome 159 에서 `CSS.supports('color-adjust', 'exact')` 가 `false` | 고침 |
| `2-summary.md`:221 ~ 222 | 사실 | `@media print` · `forced-color-adjust` (확인 필요) → 확인 표시를 뗌("흔히 모아 둔다"는 "모아 둘 수 있다"로 — 얼마나 흔한지는 출처가 없다) | Media Queries 5 의 `print` 미디어 타입 · 같은 명세의 `forced-color-adjust` | 고침 |
| `2-summary.md`:223 ~ 225(새 줄 셋) | 사실 | 「더 들어가면」에 더함 — Chrome · Safari 에서 `<body>` 의 `exact` 는 자손에만 듣는다(Chrome 159 에서 배경 그래픽 인쇄를 켜면 `<body>` 의 배경도 찍혀 「인쇄하지 않는다」를 좁힘) · Chrome 에서 `-webkit-` 판은 표준 이름의 다른 이름이고 뒤에 적은 쪽이 남는다(「문법」의 "뒤의 표준 값이 남는다"의 근거) · `economy` 의 배경이 배경 그래픽 인쇄를 켜면 찍히고 끄면 빠지는 예 | 호환 자료의 주석 "Chrome does not print backgrounds of the `<body>` element. If this property is set to `exact` for the `<body>` element, it will apply only to its descendants." · Chrome 159 에서 잰 값(`-webkit-print-color-adjust: exact` 만 적은 요소의 `print-color-adjust` 계산값이 `exact`, 표준 뒤에 `-webkit-…: economy` 를 적으면 `economy` · 개발자 도구 프로토콜 `Page.printToPDF` 의 `printBackground` 를 바꿔 가며 뽑은 PDF 의 픽셀: `economy` 상자는 켬 `(59, 130, 246)` · 끔 `(255, 255, 255)`, `exact` 상자는 둘 다 `(244, 63, 94)`, `exact` 를 적은 `<body>` 의 배경은 켬 `(0, 200, 0)` · 끔 `(255, 255, 255)`) | 고침 |
| `3-answer.md`:59 | 구조(제안) | 정답 7번의 제목 "만들 수 없다 — 애니메이션 가능하지 않은 속성이다"는 원본 데이터의 말이다(명세는 불연속) — 제목은 고치지 못해 본문에서 풀었다. 제목을 "만들 수 없다 — 두 값 사이에 중간 값이 없다"로 바꾸는 안 | 위의 "Animation type: discrete" | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 둘 · 초기값 `economy` · 상속됨("Inherited: yes") · `economy` 가 「해도 된다」인 것("should make adjustments … as it deems necessary and prudent") · `exact` 의 뜻 · 그라디언트가 배경 이미지인 것 · 질문 1 ~ 6 · 8 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### filter-effects/16-mask-type

본 것: `2-summary.md` 221줄 · `1-question.md` 115줄 · `3-answer.md` 149줄(485줄).

대조한 출처: CSS Masking 1 「Mask Source Interpretation: the mask-type property」 · 「Mask Image Interpretation: the mask-mode property」 · 「Mask processing」 · CSS Color 4 「Calculating Luminance」 · MDN 호환 자료 `css/properties/mask-type.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:138 · 143 · 172 · 178 · 196 | 사실 | "애니메이션 — 되지 않는다" · "애니메이션 가능 속성이 아니므로" → "서서히는 바뀌지 않는다(원본 데이터는 「불가」, 명세의 표기는 「불연속」)" · "두 값 사이에 중간 값이 없으므로". 성질 표 · 규칙 줄 · 「어디서 틀리나 5」 · 보장 표 · 핵심 문장 4 를 함께 맞춤 | css-masking-1 `mask-type` "Animation type: discrete" | 고침 |
| `2-summary.md`:179 | 사실 | "`<mask>` 요소에만 효과가 있다 — CSS 속성 정의(원본 재료의 팁)" → 명세의 적용 대상으로 확인했다고 적음 | "Applies to: mask elements" · Chrome 159 에서 잰 값(마스크를 건 `rect` 에 `mask-type: alpha` 를 줘도 구멍이 그대로) | 고침 |
| `2-summary.md`:180 | 낡음 | "어느 브라우저가 언제부터 지원하나 — 이 문서는 다루지 않는다 (확인 필요)" → Chrome 24 · Firefox 35 · Safari 7 | 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:218 | 사실 | "휘도 마스크는 밝기와 알파를 함께 반영한다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 명세의 셈(휘도 × 알파)과 잰 값을 적음 | "Multiply the computed luminance value by the corresponding alpha value to produce the mask value." · Chrome 159 에서 잰 값(불투명도 0.5 의 흰색 마스크와 `gray` 마스크 아래의 `tomato` 가 둘 다 `(255, 177, 163)`) | 고침 |
| `2-summary.md`:219 | 사실 | `mask-mode` 의 `match-source` "…따른다고 한다 (확인 필요)" → 확인 표시를 떼고 "기본값"과 "직접 적으면 그쪽이 앞선다"를 덧붙임 | `mask-mode` "Initial: match-source" · "If the `<mask-reference>` of the mask-image property is of type `<mask-source>` the value specified by the referenced mask element’s mask-type property must be used." · "the author can override this preference by setting the mask-mode value to something different than match-source on the masked content" | 고침 |
| `2-summary.md`:220 | 사실 | SVG 속성으로도 쓸 수 있다 "…고 한다 (확인 필요)" → 확인 표시를 뗌 | "The mask-type property is a presentation attribute for SVG elements." · 명세의 예 `<mask id="SVGMask" mask-type="alpha" …>` · Chrome 159 에서 잰 값(속성 꼴로 적은 마스크의 계산값이 `alpha`) | 고침 |
| `2-summary.md`:221 | 사실 | 휘도의 가중치 (확인 필요) → 확인 표시를 떼고 계수(약 0.2126 · 0.7152 · 0.0722)와 "초록이 가장 많이, 파랑이 가장 적게"를 덧붙임 | css-color-4 「Calculating Luminance」의 행렬 가운데 줄 `87098 / 409605, 175762 / 245763, 12673 / 175545` · Chrome 159 에서 잰 값(`#f00` · `#0f0` · `#00f` 마스크 아래의 검정이 흰 바탕에서 201 · 73 · 237 — 비친 정도 0.21 · 0.71 · 0.07) | 고침 |
| `3-answer.md`:34 ~ 37 | 구조(제안) | 정답 3번 "정확히 얼마나 비치는지는 이 문서가 다루지 않는다" — `gray`(`rgb(128, 128, 128)`)는 약 절반(잰 값으로 `tomato` 가 흰 바탕과 반씩 섞인 `(255, 177, 163)`)이라는 것을 더하는 안 | 위의 잰 값 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 초기값 `luminance` · 상속되지 않음("Inherited: no" — Chrome 159 에서 `<svg style="mask-type: alpha">` 안의 `<mask>` 는 계산값이 `luminance` 이고 구멍이 뚫린다) · 「동작 방식 (3)」의 데모(왼쪽 가운데가 흰 바탕 `(255, 255, 255)`, 오른쪽 가운데가 `(255, 99, 71)`) · `alpha` 가 색을 보지 않는 것("The color channels do not contribute to the mask value") · 질문 1 ~ 8 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 06 에서 더한 것)

- 원본 항목 데이터의 **값 풀이가 명세와 반대**인 곳이 있었다(`preserve-parent-color` — "나머지는 자동 조정"이 아니라 "나머지는 `none` 과 같다"). 값 표의 풀이는 `(확인 필요)` 가 없어도 명세의 값 정의와 한 줄씩 대조한다. 정답의 제목이 그 틀린 사실에 걸려 있으면 제목은 두고 질문의 글을 맞췄다.
- 원본 데이터의 "애니메이션 불가"는 명세의 "discrete(불연속)"인 때가 많다(`print-color-adjust` · `mask-type`). "서서히 바뀌지 않는다"는 맞지만 "`@keyframes` 로 옮겨 갈 수 없다"는 틀리다 — 속성 정의의 "Animation type" 줄을 본다. 명세가 "not animatable" 이라 적는 속성(`forced-color-adjust`)도 Chrome 159 에서는 절반 지점에서 바뀐다.
- 강제 색상 모드는 Chrome 을 `--force-high-contrast` 로 띄우면 `forced-colors: active` 가 참이 되어 계산값으로 잴 수 있다. 인쇄는 PDF 로 뽑아 그림으로 바꿔 픽셀을 읽었다 — `--print-to-pdf` 는 배경 그래픽 인쇄를 켠 때와 결과가 같으므로, `economy` 를 잴 때는 `Page.printToPDF` 의 `printBackground` 를 켠 것과 끈 것을 둘 다 잰다. 마스크 같은 그림은 `--screenshot` 의 픽셀로 쟀다.
- CSS UI 4 는 2026-11-13 판에서 `caret-color` 에 둘째 값을, 그리고 `caret-shape` · `caret-animation` 을 두고 있다 — "캐럿의 모양은 정할 수 없다"는 문장이 나오면 대조한다.

## 묶음 07 (filter-effects 18 · 19 · grid 26 · 27 · 28) — 기준 `12edcbefa`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 생성 문서 `--check` 통과. 검사기 테스트 387 · sync 테스트 35 통과.

이 묶음에서 새로 받은 출처: CSS Shapes 1 편집자 초안 <https://drafts.csswg.org/css-shapes-1/> · CSS Box Alignment 3 <https://drafts.csswg.org/css-align-3/>(다시 받음) · CSS Grid 2 <https://drafts.csswg.org/css-grid-2/> · CSS Grid 3 편집자 초안(2026-12-19 판) <https://drafts.csswg.org/css-grid-3/> 과 공개 작업 초안 일곱 판(<https://www.w3.org/standards/history/css-grid-3/> 의 2024-09-19 · 2024-10-03 · 2025-02-07 · 2025-09-17 · 2025-12-16 · 2025-12-23 · 2026-01-21 — 일곱 판의 본문을 모두 받음) · 2023-11-01 의 CSS Grid 3 초안 원문(`w3c/csswg-drafts` 의 `css-grid-3/Overview.bs`, 커밋 `db07383a`) · CSSWG 이슈 9988 · 10231 · 10232 · 10260 · 10552 · Firefox 소스의 `modules/libpref/init/StaticPrefList.yaml` · WebKit 블로그 「Release Notes for Safari Technology Preview 163」 · 「Introducing CSS Grid Lanes」 · MDN 호환 자료 `css/properties/` 의 `shape-margin` · `shape-outside` · `shape-image-threshold` · `place-items` · `place-self` · `justify-self` · `justify-items` · `align-self` · `display` · `fit-tolerance` · `grid-template-rows`. 받아 둔 원문은 저장소에 싣지 않았다.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록은 손대지 않았다. 고친 문장과 질문의 답은 작은 페이지를 Chrome 159 에서 열어 쟀다 — float 옆 글줄의 시작 위치(줄마다 첫 글자의 `Range.getBoundingClientRect()`), 그리드 아이템의 위치와 크기, 계산값, `CSS.supports()`. 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 다른 브라우저는 재지 않았다.

### filter-effects/18-shape-margin

본 것: `2-summary.md` 241줄 · `1-question.md` 123줄 · `3-answer.md` 164줄(528줄).

대조한 출처: CSS Shapes 1 「Float Area Shape: the shape-outside property」 · 「Expanding a Shape: the shape-margin property」 · 「Relation to the box model and float behavior」 · CSS Masking 1 `clip-path` · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:97 ~ 108 · `3-answer.md`:33 ~ 36 | 사실 | "너비 80px 원 + shape-margin 16px → 넓어진 원의 오른쪽 끝은 96px 지점" · "원의 오른쪽 가장자리는 80px 지점" → `circle(50%)` 는 상자 키워드가 없으면 margin box(88 × 80)를 기준으로 잡혀 중심 44px · 반지름 약 42px · 오른쪽 끝 약 86px, 넓히면 약 102px. 80px 지점은 「80px 상자에 꼭 맞는 원」(`clip-path` 가 자른 보이는 원)의 끝이라고 갈라 적음 | "If `<shape-box>` is not supplied, then the reference box defaults to margin-box." · css-masking-1 "If no reference box is specified, the border-box will be used as reference box." · Chrome 159 에서 잰 값(`shape-margin` 없이 `margin-right: 8px` 면 가운데 줄이 86px, `margin-right: 40px` 면 111px, `circle(50%) border-box` 면 80px 에서 시작) | 고침 |
| `2-summary.md`:112 ~ 113 · 143 · 147 | 사실 | 데모의 글과 「보이는 것」 "글줄의 왼쪽 끝이 원의 곡선을 따라 휘며" → 이 값에서는 넓어진 원이 margin box 를 거의 다 덮어 원 옆의 줄이 모두 88px 지점에서 곧게 시작한다(네모 float 과 같다) | Chrome 159 에서 잰 값(원본 예제의 값 · 글 크기 14px · 줄 간격 1.6 — 줄의 시작이 88 · 88 · 88 · 88, `shape-outside` 를 뺀 것도 88 · 88 · 88 · 88, `shape-margin: 0` 이면 82.2 · 86 · 85.8 · 76.1) · "Adding a shape-margin does NOT allow a float area to extend outside a float’s margin box." | 고침 |
| `2-summary.md`:179 ~ 181 | 사실 | 「어디서 틀리나 3」 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값으로 바꾸고, margin 을 키우면 원도 커져 `margin-right: 16px` 로도 줄이 곧게 서는 것과 `circle(50%) border-box` 로 곡선을 살리는 길을 더함 | Chrome 159 에서 잰 값(`margin-right: 16px` — 96 · 96 · 96 · 96, `circle(50%) border-box` + `margin-right: 16px` — 93.2 · 96 · 95.8 · 89) | 고침 |
| `2-summary.md`:197 ~ 204 | 사실 · 낡음 | 보장 표의 `(확인 필요)` 셋 → 명세의 속성 정의 · 적용 대상 · margin box 에서 잘림 · 기준 상자로 채우고, 지원 범위를 Chrome 37 · Firefox 62 · Safari 10.1 로 적음 | `shape-margin` "Initial: 0 · Applies to: floats and initial letter boxes · Inherited: no · Animation type: by computed value" · "the shape is clipped to the float’s margin box" · 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:243 ~ 248 | 사실 | 「더 들어가면」의 `(확인 필요)` 넷을 떼고(백분율의 기준에는 400px 상자의 10% = 40px 예를 더함), 음수를 받지 않는다는 것과 기준 상자의 줄을 더함 | "Percentages: refer to the inline size of the containing block" · "Value: `<length-percentage [0,∞]>`" · `<basic-shape>` 의 문법 · Chrome 159 에서 잰 값(너비 400px 상자 안의 `shape-margin: 10%` 가 40px 만큼 넓힘 · `shape-outside: margin-box` + `shape-margin: 16px` 는 줄이 88px 그대로 · `CSS.supports('shape-margin', '-5px')` 가 `false`) | 고침 |
| `1-question.md`:49 | 질문정답 | 질문 3 "원의 오른쪽 가장자리에서 글이 시작하는 곳까지" → "80px 상자에 꼭 맞는 원의 오른쪽 가장자리(80px 지점)에서 …" — 질문의 코드에는 `clip-path` 가 없어 「원」이 `shape-outside` 의 원(끝이 약 86px)으로 읽히면 답이 약 2px 가 되어 정답(8px)과 어긋난다 | 위의 기준 상자 규칙과 잰 값 | 고침 |
| `3-answer.md`:22 ~ 25 | 사실 | 정답 2 "글줄의 왼쪽 끝은 여전히 원(과 16px 띠, margin box 한계까지)을 따라 휜다" → margin 이 없어 넓어진 원이 상자를 거의 다 덮고 줄이 모두 80px 지점에서 곧게 시작한다 | Chrome 159 에서 잰 값(80 · 80 · 80 · 80, `shape-margin` 을 빼면 75.9 · 80 · 79.7 · 69.3) | 고침 |
| `1-question.md`:71 · 117 | 질문정답 | 실습의 "글이 원의 곡선을 따라 흐르되" · 확인 방법 "글줄의 왼쪽 끝이 원의 곡선을 따라 휘는지" → 정답 코드로는 줄이 곧게 서므로 "원 옆의 줄이 모두 같은 자리에서 시작하는지"를 보고, `shape-margin` 을 `0` 으로 바꿨을 때 휘는지를 비교하게 함(번호 붙은 질문이 아니다) | Chrome 159 에서 잰 값(정답 코드 — 88 · 88 · 88 · 88, `shape-margin: 0` — 82.2 · 86 · 85.8 · 76.1) | 고침 |
| `3-answer.md`:19 | 구조(제안) | 정답 2 의 제목 "글은 넓어진 원 경계를 따라 흐른다"는 이 코드에서 눈에 보이는 결과(곧은 줄)와 다르다 — 제목은 고치지 못해 본문에서 풀었다. 제목을 "박스는 네모로 보이고, 글은 80px 지점에서 곧게 시작한다"로 바꾸는 안 | 위의 잰 값 | 제안 |
| `2-summary.md`:134 ~ 143 · `3-answer.md` 의 실습 | 구조(제안) | 원본 예제가 `shape-margin` 의 효과(곡선을 따른 고른 틈)를 보여 주지 못한다 — 데모와 실습의 값을 `shape-outside: circle(50%) border-box` · `margin-right: 16px` 로 바꾸면 곡선과 틈이 함께 보인다. 원본 과제의 정답 코드를 바꾸는 일이라 제안으로 둔다 | 위의 잰 값 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): float 이 없으면 글이 아래로 내려간다(Chrome 159) · `shape-outside` 없이 `shape-margin` 만 주면 줄의 시작이 그대로(88px) · 전환의 중간 값(25% 지점에서 4px) · 질문 4 ~ 7 의 답.

갈래별 수: 사실 6 · 질문정답 2 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### filter-effects/19-shape-image-threshold

본 것: `2-summary.md` 233줄 · `1-question.md` 115줄 · `3-answer.md` 172줄(520줄).

대조한 출처: CSS Shapes 1 「Shapes from Image」 · 「Choosing Image Pixels: the shape-image-threshold property」 · `shape-outside` 의 `<image>` 값 · CSS Color 4 `<opacity-value>` · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:147 ~ 149 · 165 ~ 172 · 190 · `3-answer.md`:67 | 사실 | 「이상」인가 「초과」인가 — "명세는 「임계값보다 큰」 알파를 넣는다고 적는 것으로 기억한다 (확인 필요)" → 명세는 초과라고 못박고 값 표의 세 줄(`0.0` · `0.5` · `1.0`)을 맞춤 | "The shape is defined by the pixels whose alpha value is greater than the threshold." · "A value of 0.5 means that the shape will enclose all the pixels that are more than 50% opaque." · Chrome 159 에서 잰 값(왼쪽 절반만 불투명한 그라데이션에 임계값 `0` — 줄이 50px 에서 시작) | 고침 |
| `2-summary.md`:101 · 106 · 149 · `3-answer.md`:24 ~ 25 | 사실 | 임계값 `1.0` "완전 불투명한 픽셀만 → 거의 없음(좌상단 끝점 근처)" → 넘는 픽셀이 없어 도형이 빈다 | "The absence of any pixels with an alpha value greater than the specified threshold results in an empty float area that will not affect wrapping." · Chrome 159 에서 잰 값(135deg 그라데이션에 임계값 `1` — 모든 줄이 0px, 임계값 `0` — 모든 줄이 100px) | 고침 |
| `2-summary.md`:91 · 135 · `3-answer.md`:12 | 사실 | "(코드에서 읽은 것 — 렌더 실측 아님)" 셋 → 잰 값 | Chrome 159 에서 잰 값(135deg · 임계값 0.5 · 100px 정사각형 · 줄 높이 10px — 줄의 시작이 99 · 89 · 79 · 70 · 59 · 49 · 40 · 29 · 19 · 9, 데모의 `to right` 120px 상자 — 60px) | 고침 |
| `2-summary.md`:138 | 사실 | 문법에 백분율을 받는다는 줄을 더함(`50%` = `0.5` · Chrome 78 · Firefox 70 부터 · Safari 는 받지 않음) | "Value: `<opacity-value>`" · css-color-4 "`<opacity-value>` = `<number>` \| `<percentage>`" · 호환 자료 `percentages` · Chrome 159 에서 `50%` 의 계산값이 `0.5` | 고침 |
| `2-summary.md`:188 ~ 193 | 사실 · 낡음 | 보장 표의 `(확인 필요)` 다섯 → 명세의 절과 속성 정의 · 지원 범위(Chrome 37 · Firefox 62 · Safari 10.1) | `shape-image-threshold` "Initial: 0 · Applies to: floats · Inherited: no · Animation type: by computed value" · 호환 자료 | 고침 |
| `2-summary.md`:231 ~ 232 | 사실 | 범위 밖 숫자가 잘린다 · CORS `(확인 필요)` → 확인 표시를 떼고 예(`-0.5` → `0`, `2` → `1`)와 "`none` 과 같다"를 더함. CORS 는 한 번 풀어 씀 | "Computed value: specified number, clamped to the range [0,1]" · "If this results in network errors such that there is no valid fallback image, the effect is as if the value none had been specified." · Chrome 159 의 계산값 | 고침 |
| `2-summary.md`:233 | 사실 | "이미지 도형은 margin 상자 안에서 잘리므로 `margin-right` 가 글과의 간격으로 보이지 않을 수 있다 (확인 필요)" → 까닭을 바로잡음(글은 margin 상자가 아니라 도형의 윤곽을 따라 흐른다) | Chrome 159 에서 잰 값(원본 예제에서 `margin-right: 12px` 가 있든 없든 줄의 시작이 99 · 89 · 79 …, `margin-right: 12px` 를 둔 채 `shape-margin: 12px` 를 더하면 111 · 105 · 95 · 85 …, `margin-right` 없이 더하면 margin box 에서 잘려 100 · 100 · 95 · 85 …) | 고침 |
| `3-answer.md`:20 | 구조(제안) | 정답 2 의 제목 "1.0 이면 거의 없다"는 "1.0 이면 비어 있다"가 맞다 — 제목은 고치지 못해 본문에서 풀었다 | "The absence of any pixels with an alpha value greater than the specified threshold results in an empty float area" | 제안 |
| `2-summary.md`:234 | 사실 | "이미지 도형에서 기준 상자는 기본적으로 margin-box 다 (확인 필요)" → content box 다 | "The image is sized and positioned as if it were a replaced element whose specified width and height are the same as the element’s used content box size." · Chrome 159 에서 잰 값(padding 10px · margin 10px 인 100px 상자의 `to right` 그라데이션 — 줄이 70px 에서 시작하고 위 20px 에는 도형이 없다) | 고침 |
| `1-question.md`:66 · 71 | 사실 | 실습의 "절반 이상 불투명한 부분만" · "알파가 절반(0.5) 이상인 부분만" → "절반 넘게" · "절반(0.5)을 넘는" (번호 붙은 질문이 아니라 실습의 요구 조건이다) | 위의 "greater than the threshold" | 고침 |
| `3-answer.md` 의 정답 코드 주석 | 구조(제안) | 원본 정답 코드의 주석 "알파 0.5 이상인 픽셀만 도형에 포함"은 원본 그대로 두고 풀이 요점에 한 줄을 달았다 — 원본 과제의 주석을 고치는 안 | 위와 같음 | 제안 |

문장 다듬기: 1줄(`2-summary.md`:55 "임계값 쪽을 넘는 픽셀" → "임계값을 넘는 픽셀").

맞다고 확인한 것(고치지 않음): 135deg 그라데이션의 알파 0.5 선이 우상단 – 좌하단 대각선인 것 · 색을 바꿔도 윤곽이 같은 것(빨강으로 바꾼 줄의 시작이 같다) · 알파가 0 과 1 뿐이면 임계값 0.2 와 0.8 의 윤곽이 같은 것 · 상속되지 않는 것(부모에 준 `0.5` 가 자식의 계산값에 닿지 않는다) · 전환의 중간 값(25% 지점에서 0.125) · 질문 1 · 3 ~ 6 · 8 의 답.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.

### grid/26-grid--place-items

본 것: `2-summary.md` 248줄 · `1-question.md` 120줄 · `3-answer.md` 185줄(553줄).

대조한 출처: CSS Box Alignment 3 `place-items` · `align-items` · `justify-items` · `justify-self` 의 「Flex Items」 · 「Grid Items」 · CSS Grid 2 「Grid Item Sizing」 · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:149 · 191 ~ 193 · 201 · 221 · `3-answer.md`:61 ~ 62 | 사실 | "애니메이션 가능하지 않다" · "애니메이션 가능이 `False` 다" → "서서히 바뀌지 않는다(원본 데이터는 「불가」, 명세의 표기는 「불연속」)" — `@keyframes` 에서는 절반 지점에서 넘어간다는 것과 보통의 `transition` 은 전환을 만들지 않는다는 것을 더함 | `place-items` "Animation type: discrete" · Chrome 159 에서 잰 값(`transition: all 1s` 로는 전환이 0개 · 키프레임 `start` → `end` 의 40% 지점은 (0, 0), 60% 지점은 (84, 80)) | 고침 |
| `2-summary.md`:150 | 사실 | 초기값 줄을 더함 — `align-items` 는 `normal`, `justify-items` 는 명세에서 `legacy`(물려받은 `legacy` 가 없으면 `normal` 로 계산) | `justify-items` "Initial: legacy" · "otherwise it computes to normal" · Chrome 159 의 계산값(`normal` / `normal`) | 고침 |
| `2-summary.md`:144 · `3-answer.md`:12 · 22 · 32 | 사실 | "(코드에서 읽은 것 — 렌더 실측 아님)" 넷 → 잰 값 | Chrome 159 에서 잰 값(`place-items: center` — 100px 칸의 16 × 20px 아이템이 (42, 40) · `end start` — (0, 80) · `stretch` — 100 × 100px) | 고침 |
| `2-summary.md`:199 ~ 203 | 사실 · 낡음 | 보장 표의 "모듈 이름은 확인 필요" → CSS Box Alignment Module Level 3 · 지원 범위 "(확인 필요)" → Chrome 59 · Firefox 45 · Safari 11 | 명세의 제목 · "if omitted, it is copied from the first value" · 호환 자료 | 고침 |
| `2-summary.md`:246 ~ 251 | 사실 | 「더 들어가면」의 `(확인 필요)` 다섯을 뗌. `normal` 의 줄은 "크기가 정해지지 않은 아이템에 대해 대개"를 "`width` · `height` 를 정하지 않은 보통 아이템 / 제 크기나 비율을 가진 요소는 제 크기로"로 좁히고, `stretch` 도 크기를 준 아이템은 늘리지 않는다는 줄과 `place-items: left` 가 받아들여지지 않는다는 것을 더함 | css-grid-2 "If the grid item has no preferred aspect ratio, and no natural size in the relevant axis (if it is a replaced element), the grid item is sized as for align-self: stretch." · css-align-3 "This property does not apply to flex items" · Chrome 159 에서 잰 값(정렬 없는 칸의 `div` 100 × 100px · 40 × 20px 그림은 그대로 · `place-items: stretch` 아래 30 × 30px 아이템은 그대로 · flex 에서 `center end` 의 둘째 값이 듣지 않음 · `vertical-rl` 에서 `end start` 가 칸의 왼쪽 위 · `CSS.supports('place-items', 'center legacy')` 참 · `'left'` 거짓) | 고침 |
| `2-summary.md`:187 · `3-answer.md`:54 | 문장 | "상속이 `False` 다" → "상속되지 않는다(원본 데이터의 「상속: False」)" | 뜻은 같다 | 고침 |
| `2-summary.md`:155 ~ 161 | 구조(제안) | 값 표의 `start` · `end` 가 "가로쓰기에서 셀 왼쪽 위 / 오른쪽 아래"인데 오른쪽→왼쪽 문서(`direction: rtl`)에서는 가로가 뒤집힌다(잰 값: `end start` 가 칸의 오른쪽 아래) — 표에 "왼쪽→오른쪽 문서에서"를 더하는 안 | Chrome 159 에서 잰 값 | 제안 |

문장 다듬기: 2줄(위 표의 "상속이 `False` 다" 둘).

맞다고 확인한 것(고치지 않음): 값 하나가 두 속성에 복사되는 것 · 남는 자리가 없으면 위치가 같은 것 · 안쪽 그리드에 닿지 않는 것(안쪽 그리드의 계산값이 `normal`) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### grid/27-grid--place-self

본 것: `2-summary.md` 257줄 · `1-question.md` 113줄 · `3-answer.md` 175줄(545줄).

대조한 출처: CSS Box Alignment 3 `place-self` · `align-self` · `justify-self`(`stretch` · `self-start` 의 정의 · 「Flex Items」) · CSS Grid 2 「Grid Item Sizing」 · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:154 · 210 | 사실 | "명세상 애니메이션 방식은 (확인 필요)" → 불연속(중간 값 없이 한 번에 바뀐다) | `place-self` "Animation type: discrete" | 고침 |
| `2-summary.md`:211 | 낡음 | 지원 범위 "(확인 필요)" → Chrome 59 · Firefox 45 · Safari 11 | 호환 자료의 `version_added` | 고침 |
| `2-summary.md`:115 | 사실 | "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | Chrome 159 에서 잰 값(100px 칸 — `start` (0, 0) · `center` (42, 40) · `end` (84, 80) 에 16 × 20px, `stretch` 는 100 × 100px) | 고침 |
| `2-summary.md`:253 ~ 257 · `3-answer.md` 의 풀이 요점 | 사실 | 「더 들어가면」의 `(확인 필요)` 다섯을 뗌. `stretch` 의 조건에 "그 축의 margin 이 `auto` 가 아닐 때"를 더하고, `self-start` 에 예를 더하고, 블록 레이아웃의 `justify-self` 를 "Chrome 130 · Safari 27.3 부터, Firefox 는 아직"으로 적음 | "This property does not apply to flex items" · "When the box’s computed width/height … is auto and neither of its margins (in the appropriate axis) are auto" · `self-start` "corresponding to the alignment subject’s start side" · 호환 자료 `justify-self` 의 `context_block` · Chrome 159 에서 잰 값(크기를 준 아이템과 `margin: auto` 아이템은 `stretch` 에도 늘지 않음 · flex 에서 `place-self: start end` 의 둘째 값이 듣지 않음 · `direction: rtl` 아이템의 `self-start` 는 칸의 오른쪽, `start` 는 왼쪽 · 블록 안의 `justify-self: end` 가 오른쪽으로 붙음) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 초기값 `auto` · 값 하나의 복사 · `center end` 가 오른쪽 가운데, `start end` 가 오른쪽 위(잰 값) · `auto` 가 부모의 `place-items` 를 따르는 것(부모 `center` 아래 `auto` 아이템이 가운데, 자기 값을 준 아이템은 그 값) · 컨테이너에 건 `place-self` 가 아이템에 닿지 않는 것 · 질문 1 ~ 7 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### grid/28-masonry-auto-flow

본 것: `2-summary.md` 251줄 · `1-question.md` 123줄 · `3-answer.md` 197줄(571줄).

대조한 출처: CSS Grid 3 편집자 초안(2026-12-19) · 공개 작업 초안 일곱 판 · 2023-11-01 의 초안 원문(`masonry-auto-flow` 가 실려 있던 판) · CSSWG 이슈 10231 · 10232 · 10260 · 10552 · Firefox 소스의 설정 목록 · WebKit 블로그 두 글 · MDN 호환 자료 `display` 의 `grid-lanes` · `fit-tolerance`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:15 · 122 · 176 ~ 182 · 219 · 231 · `3-answer.md`:57 | 낡음 | "아직 실험적 기능 · Firefox 에서 플래그를 켜면 쓸 수 있다"만 적혀 있었다 → 이 속성은 2024년 7월 초안에서 빠졌고 공개 작업 초안에는 한 번도 실리지 않았다는 것, 지금의 초안은 `display: grid-lanes` · `fit-tolerance` 라는 것, 지금의 Firefox 소스에 그 플래그가 없다는 것을 「한눈에」의 알림 한 줄 · 「어디서 틀리나 1」 · 「언제 쓰고」의 첫 줄 · 핵심 문장 5 · 정답 5 에 적음(원본 팁의 문장은 "원본 팁:"으로 남김) | 이슈 10231 "RESOLVED: Drop masonry-auto-flow"(2024-07-10) · 초안 저장소의 같은 날 커밋 `0ac5d9da` "Remove masonry-auto-flow" · 10232 "RESOLVED: Drop the next value of masonry auto flow"(2024-07-10) · 10260 "RESOLVED: drop the definite-first value of masonry-auto-flow"(2024-06-12) · 작업 초안 일곱 판 모두에 `masonry-auto-flow` 가 0번 · 편집자 초안 "Using display: grid-lanes together with grid-template-columns" · Firefox 설정 목록에 `layout.css.display-grid-lanes.enabled`(값 `false`)만 있고 `grid-template-masonry-value` 는 없음 · Chrome 159 에서 `CSS.supports('grid-template-rows', 'masonry')` · `('masonry-auto-flow', 'pack')` · `('display', 'grid-lanes')` 가 모두 `false` · 호환 자료 `grid-lanes`(Safari 26.4 · Firefox preview · Chrome false) | 고침 |
| `2-summary.md`:142 · `3-answer.md`:41 | 사실 | 미지원 환경의 모습 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | Chrome 159 에서 잰 값(데모 — 4번이 (0, 100) 곧 둘째 행 첫 칸, 행 높이 100px · 50px) | 고침 |
| `2-summary.md`:161 | 사실 | "애니메이션할 수 없다" → "서서히 바뀌지 않는다(빠지기 전 초안의 표기는 「불연속」)" | 2023-11-01 초안 "Animation type: discrete" | 고침 |
| `2-summary.md`:198 | 사실 | 「기본값 두 개의 표기」 "(원본에 근거 없음 — 추론)" → 빠지기 전 초안으로 확인 | 2023-11-01 초안 "Initial: pack" · "items with a definite placement are placed before items with an indefinite position" · "picking definite items first for placement can be inhibited by specifying the ordered keyword" | 고침 |
| `2-summary.md`:211 ~ 213 | 사실 · 낡음 | 보장 표의 `(확인 필요)` 둘과 플래그의 줄 → 어느 초안의 것인지 · 지금은 보장하는 곳이 없다는 것 · 같은 길이일 때의 규칙(옛 초안은 따로 적지 않았고 지금의 초안은 `fit-tolerance` 안이면 차례대로) | 2023-11-01 초안의 배치 알고리즘("Pick the line that resulted in the smallest max_pos") · 편집자 초안 "When multiple tracks are tied for least-filled, placing the items in order looks good." | 고침 |
| `2-summary.md`:253 ~ 256 | 낡음 | 「더 들어가면」의 `(확인 필요)` 넷 → 작업 초안의 수와 기간 · 이름이 바뀐 차례(`masonry-direction` · `display: masonry` → `item-flow` 계열 → `display: grid-lanes`) · 허용 오차 속성의 이름(`masonry-slack` → `item-slack` → `item-tolerance` → `flow-tolerance` → `fit-tolerance`) · Safari 시험판 163(2023년 2월)과 Safari 26.4 | 작업 초안 판마다의 속성 목록과 「Recent Changes」("Defined a new inner display type, grid-lanes" · "Renamed item-tolerance to flow-tolerance" · "Renamed flow-tolerance to fit-tolerance" · "Dropped the item-* proposal for unified flow controls across layout modes") · `fit-tolerance` "normal: Resolves to a used value of 1em in grid lanes layout" · WebKit 블로그 "Enabled Masonry layout by default"(2023-02-08) | 고침 |
| `1-question.md`:117 | 낡음 | 실습의 확인 방법 "플래그를 켠 Firefox 에서 열어 …"에 "지금의 Firefox 소스에는 이 플래그가 없다 — 플래그가 남아 있는 판이 없으면 평범한 3열 그리드 쪽만 확인한다"를 덧붙임(번호 붙은 질문이 아니다) | 위의 Firefox 설정 목록 | 고침 |
| 주제 전체 | 구조(제안) | **다시 쓰기 제안** — 이 주제는 초안에서 빠진 속성을 가르친다. 질문 1 · 2 · 6 · 7 · 8 의 답은 옛 초안으로만 맞고 지금은 어느 브라우저에서도 확인할 수 없다. 주제를 `display: grid-lanes` · `fit-tolerance` 로 다시 쓰거나(질문과 제목이 바뀐다), 「변천」 글로 돌리는 안 | 위의 출처 | 제안 |
| `2-summary.md`:82 · `3-answer.md` 의 풀이 요점 | 확인하지 못함 | 옛 초안대로의 배치(`pack` 에서 4번이 열2 의 40px 지점, 실습에서 4번이 열3 · 5번이 열1, `next` 에서 열1 · 열2)는 초안의 알고리즘을 손으로 따라가 맞다고 봤지만 그 구현이 든 브라우저를 구하지 못해 재지 못했다 — "(코드에서 읽은 것 — 렌더 실측 아님)"을 그대로 둠 | 2023-11-01 초안의 알고리즘(달리는 위치에 `grid-gap` 을 더한다) | 확인하지 못함 |

문장 다듬기: 1줄(`2-summary.md`:122 "실험적 기능이라 대부분의 환경에서" → "초안에서 빠진 속성이라 지금의 브라우저는" — 위 낡음과 함께 고친 줄).

맞다고 확인한 것(고치지 않음): 문법 `[ pack | next ] || [ definite-first | ordered ]` 와 초기값 `pack` · 상속되지 않음(2023-11-01 초안) · 모르는 선언이 버려져 평범한 그리드가 되는 것(Chrome 159) · 질문 3 · 4 · 5 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 4 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 07 에서 더한 것)

- **도형 함수의 기준 상자가 속성마다 다르다** — `shape-outside: circle(50%)` 는 margin box, `clip-path: circle(50%)` 는 border box 가 기본이다. margin 이 있는 요소에서 "같은 원"이라 적은 글은 수치가 어긋난다. `shape-outside` 의 이미지는 또 달라 content box 다.
- "(코드에서 읽은 것 — 렌더 실측 아님)"이 붙은 **데모의 「보이는 것」이 실제와 다른** 곳이 있었다(`shape-margin` 의 원본 예제는 곡선이 전혀 보이지 않는다). float 옆 글줄의 시작 위치는 줄마다 첫 글자의 `Range.getBoundingClientRect()` 로 잴 수 있다.
- 원본 데이터의 값 풀이에서 **경계(이상 · 초과)와 양 끝 값**을 명세의 문장과 대조한다(`shape-image-threshold` 는 초과라서 `1.0` 이 빈 도형이다).
- 정렬 속성(`place-*` · `align-*` · `justify-*`)의 "애니메이션 불가"도 명세에서는 불연속이다. 보통의 `transition` 은 전환을 만들지 않고, 키프레임에서는 절반 지점에서 넘어간다.
- **초안에서 빠지거나 이름이 바뀐 속성**을 다루는 주제가 있다(`masonry-auto-flow`). 속성 이름을 지금의 편집자 초안과 공개 작업 초안에서 찾아 0번이면 CSSWG 이슈의 "RESOLVED" 줄과 옛 초안 원문(`w3c/csswg-drafts` 의 지난 커밋)으로 내력을 확인한다. Firefox 의 플래그 이름은 소스의 설정 목록에서 찾는다.

## 묶음 08 (layout 20 · 21 · 34 · 35 · 37) — 기준 `a99b3add1`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 생성 문서 `--check` 통과. 검사기 테스트 387 · sync 테스트 35 통과. 이 주제들에는 `4-study.md` 가 없어 세 파일씩 봤다.

이 묶음에서 새로 받은 출처: CSS Overflow 3 편집자 초안 <https://drafts.csswg.org/css-overflow-3/>(앞서 받은 것) · CSS Overflow 4 <https://drafts.csswg.org/css-overflow-4/> · CSS Multi-column Layout 1 편집자 초안 <https://drafts.csswg.org/css-multicol-1/> · Level 2 <https://drafts.csswg.org/css-multicol-2/> · CSS Gap Decorations 1 편집자 초안(2026-12-18 판) <https://drafts.csswg.org/css-gaps-1/> · CSS Backgrounds 3 · CSS Values 4(앞서 받은 것) · MDN 호환 자료 `css/properties/` 의 `overflow-inline` · `overflow-block` · `overflow-x` · `overflow-clip-margin` · `scrollbar-gutter` · `column-count` · `column-width` · `columns` · `column-rule` 과 그 낱낱의 속성 셋 · `column-gap` · `column-fill` · `column-span`. 받아 둔 원문은 저장소에 싣지 않았다.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록은 손대지 않았다. 고친 문장과 질문의 답은 작은 페이지를 Chrome 159 에서 열어 쟀다 — 계산값(`getComputedStyle`), 스크롤 크기(`scrollWidth` · `clientWidth`), 열 조각의 위치와 폭(`getClientRects()`), `CSS.supports()`, 구분선의 자리(화면 그림의 빨간 픽셀이 놓인 x 범위). 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 다른 브라우저는 재지 않았다.

### layout/20-overflow-inline

본 것: `2-summary.md` 238줄 · `1-question.md` 107줄 · `3-answer.md` 158줄(503줄).

대조한 출처: CSS Overflow 3 「Managing Overflow: the overflow-x, overflow-y, and overflow properties」 · 「Reserving space for the scrollbar」 · MDN 호환 자료 `overflow-inline.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:194 · 238 | 낡음 | "브라우저 범위 — 원본에 정보 없음 (확인 필요)" · "지원하는 브라우저가 많지 않다고 알려져 있어" → Chrome 135 · Firefox 69 · Safari 26 부터(`clip` 값은 Firefox 81 부터 · 2026-12 확인). 오래 Firefox 만 지원하다가 Chrome · Safari 에 들어왔다 | `overflow-inline.json` 의 `version_added`(Chrome 135 · Firefox 69 · Safari 26, `clip` 은 Firefox 81) · Chrome 159 에서 `CSS.supports('overflow-inline', 'auto')` 참 | 고침 |
| `2-summary.md`:128 · 191 | 사실 | "애니메이션 안 됨"에 "명세의 표기는 「불연속」 — 두 값 사이에 중간 값이 없다"를 덧붙이고 보장 표에 명세 이름(CSS Overflow 3)을 적음 | "Animation type: discrete" · Chrome 159 에서 잰 값(`transition: all 1s` 를 건 상자의 `overflow-block` 을 바꿔도 전환이 0개, 값은 바로 바뀜) | 고침 |
| `2-summary.md`:236 | 사실 | "`visible` 쪽이 `auto` 로 계산된다고 알려져 있다 (확인 필요)" → 확인 표시를 떼고 "`overflow-inline: auto` 만 적어도 블록 방향의 계산값이 `auto`"를 덧붙임 | "if the other axis specifies a scrollable value, a specified value of visible computes to auto" · "The scroll, auto, and hidden values are known as the scrollable values" · Chrome 159 의 계산값(`overflow-inline: auto` 만 준 상자가 `overflow-x: auto` · `overflow-y: auto`, `hidden` 만 준 상자는 `hidden` · `auto`, `clip` 만 준 상자는 `clip` · `visible`) | 고침 |
| `2-summary.md`:237 | 사실 | `hidden` 은 스크립트 스크롤이 남고 `clip` 은 막는다 (확인 필요) → 확인 표시를 떼고 잰 값을 덧붙임 | "However, the content must still be scrollable programmatically" · "overflow: clip forbids scrolling entirely, through any mechanism" · Chrome 159 에서 잰 값(`scrollLeft = 50` 뒤 `hidden` 은 50, `clip` 은 0) | 고침 |
| `2-summary.md`:193 · 235 | 사실 | 스크롤바의 모양 · 짝 속성 `overflow-block` 의 (확인 필요) → 확인 표시를 뗌 | "the appearance and size of the scrollbar, and whether scrollbars appear on the start or end edge of the box, is UA defined" · 속성 정의의 이름 줄 "overflow-x, overflow-y, overflow-block, overflow-inline" | 고침 |
| `2-summary.md`:63 | 이해 | "`nowrap` 이 없으면 … 인라인 방향으로는 넘치지 않는다"에 조건을 덧붙임 — 줄을 바꿀 자리가 있는 보통의 글일 때다(띄어쓰기 없이 이어진 긴 영문 낱말은 `nowrap` 없이도 넘친다) | Chrome 159 에서 잰 값(200px 상자에 알파벳 78자를 띄어쓰기 없이 넣으면 내용의 폭 656px · 보이는 폭 200px). 질문 2 는 "띄어쓰기가 있는 … 문장"이라 답이 그대로다 | 고침 |
| `2-summary.md`:92 | 사실 | 데모의 「보이는 것」 "(코드에서 읽은 것 — 렌더 실측 아님)" → Chrome 159 에서 확인 | Chrome 159 에서 잰 값(데모의 상자 — 내용의 폭 315px · 보이는 폭 216px) | 고침 |
| `2-summary.md`:147 ~ 153 | 구조(제안) | 값 표의 `hidden` 줄에 "스크립트로는 스크롤된다"를 올리는 안 — 지금은 `clip` 줄의 "스크롤 불가"만 있어 `hidden` 과의 차이가 「더 들어가면」까지 가야 풀린다(21 의 정리 글은 본문에 적는다) | 위의 `hidden` · `clip` 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 `visible` · 상속 안 됨("Inherited: no") · 다섯 값 · 수평 쓰기에서 `overflow-x` 와 한 짝("These four properties form a logical property group") · `scroll` 은 넘치지 않아도 스크롤바 자리가 있고 `auto` 는 없는 것(Chrome 159 — 같은 내용의 상자 높이가 39px 과 24px) · 세로쓰기 상자가 세로로 스크롤되는 것(내용 331px · 보이는 높이 200px) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### layout/21-overflow-block

본 것: `2-summary.md` 228줄 · `1-question.md` 101줄 · `3-answer.md` 160줄(489줄).

대조한 출처: CSS Overflow 3 의 같은 절 · 「Expanding Clipping Bounds: the overflow-clip-margin property」 · 「Reserving space for the scrollbar: the scrollbar-gutter property」 · MDN 호환 자료 `overflow-block.json` · `overflow-clip-margin.json` · `scrollbar-gutter.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:226 | 사실 · 낡음 | "`overflow-clip-margin` 으로 … 넓힐 수 있다고 한다 (확인 필요)" → 확인 표시를 떼고, 스크롤 컨테이너에서는 넓어지지 않는다는 것과 지원 범위(Chrome 90 · Firefox 102 부터, Safari 는 아직)를 덧붙임 | "This property defines the overflow clip edge of the box" · "If the box is a scroll container (whether single or dual-axis): the overflow clip edge is clamped to stay within the element’s padding box." · `overflow-clip-margin.json`(Safari `false`) | 고침 |
| `2-summary.md`:226 | 사실 | 위의 고친 줄에 "Chrome 은 두 축이 모두 `clip` 일 때만 넓힌다"를 덧붙임 — 이 주제의 속성(`overflow-block: clip`)만 주면 Chrome 에서는 넓어지지 않는데 그 말이 빠져 있었다 | `overflow-clip-margin.json` 의 Chrome 줄 `partial_implementation` · "Only works when both axes are using `overflow: clip`" · Chrome 159 에서 잰 값(높이 20px · `overflow-clip-margin: 20px` — `overflow-block: clip` 은 20px 까지, `overflow: clip` 은 40px 까지 그려짐) | 고침(출처 대조) |
| `2-summary.md`:228 | 사실 · 낡음 | "`scrollbar-gutter` 로 자리를 미리 잡아 두는 방법도 있다 (확인 필요)" → 값(`stable`)을 적고, 이 속성이 다루는 것이 인라인 방향 양 끝의 스크롤바(가로쓰기의 세로 스크롤바) 자리뿐이라는 것과 지원 범위(Chrome 94 · Firefox 97 · Safari 18.2)를 덧붙임 | "Value: auto \| stable && both-edges?" · "This property affects the presence of scrollbar gutters placed at the inline start edge or inline end edge of the box. The presence of a scrollbar gutter at the block start edge and block end edge of the box cannot be controlled in this level" · `scrollbar-gutter.json` | 고침 |
| `2-summary.md`:225 | 사실 | "`visible` 쪽은 `auto` 로 계산된다고 한다 (확인 필요)" → 확인 표시를 뗌 | 20 의 같은 대목 · Chrome 159 의 계산값(`overflow-block: scroll` 만 준 세로쓰기 상자가 `overflow-x: scroll` · `overflow-y: auto`) | 고침 |
| `2-summary.md`:146 · 183, `3-answer.md`:60 | 사실 | "애니메이션 가능하지 않다" · "원본 재료에 「애니메이션 가능: 아니오」"에 "명세의 표기는 「불연속」 — 두 값 사이에 중간 값이 없다"를 덧붙임 | "Animation type: discrete" · Chrome 159 에서 잰 값(전환 0개) | 고침 |
| `2-summary.md`:117 · 186 | 사실 | 데모의 「보이는 것」 "(코드에서 읽은 것 — 렌더 실측 아님)" → Chrome 159 에서 확인 · 스크롤바의 모양 줄에 "(명세가 브라우저에 맡긴다)" | Chrome 159 에서 잰 값(데모의 상자 — 내용의 높이 136px · 보이는 높이 76px, `height` 를 지우면 둘 다 136px 이라 스크롤이 없다) · 20 의 스크롤바 대목 | 고침 |
| `3-answer.md`:58 | 구조(제안) | 정답 7 의 제목 "바꿀 수 없다 — 애니메이션 가능한 속성이 아니다"는 명세의 표기(불연속)와 말이 다르다 — 제목은 고치지 못해 본문에서 풀었다. "서서히는 바꿀 수 없다 — 중간 값이 없다"로 바꾸는 안 | 위의 "Animation type: discrete" | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `hidden` 상자가 스크롤 컨테이너인 것("They cause the box to be a scroll container") · `clip` 이 스크립트 스크롤도 막는 것 · 가로쓰기에서 `overflow-y`, 세로쓰기에서 `overflow-x` 자리 · 지원 범위의 줄(185 · 227 — 판 번호 Chrome 135 · Firefox 69 · Safari 26 은 호환 자료와 맞는다. "2025년 9월"이라는 날짜는 이번에 따로 대조하지 않았다) · 질문 1 ~ 8 의 답(2번 — `scroll` 만 준 세로쓰기 상자는 내용이 짧아도 가로 스크롤바 자리 15px 이 잡힌다).

갈래별 수: 사실 6 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### layout/34-column-count

본 것: `2-summary.md` 216줄 · `1-question.md` 103줄 · `3-answer.md` 166줄(485줄).

대조한 출처: CSS Multi-column Layout 1 「The Number of Columns: the column-count property」 · 「The Pseudo-algorithm」 · 「Column Gaps and Rules」 · 「Column Balancing: the column-fill property」 · CSS Values 4 「Computation and Combination of `<integer>`」 · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:87 · 121 | 사실 | "`column-width: 200px` → 200px 이상 열이 들어가는 만큼" · 주석 "열은 200px 이상" → "200px 열이 들어가는 만큼(컨테이너가 더 좁으면 좁은 한 열)" · "바라는 열 너비 200px" — 열은 200px 보다 좁아질 수 있다 | "describes the optimal column width. The actual column width may be wider (to fill the available space), or narrower (only if the available space is smaller than the specified column width)." · Chrome 159 에서 잰 값(120px 상자에 `column-width: 150px` — 한 열 · 폭 120px). 35 의 정리 글과도 어긋나 있었다 | 고침 |
| `2-summary.md`:155, `3-answer.md`:64 | 사실 | "허용되지 않는 값 … 기본값 `auto` 가 남는다 (원본에 근거 없음 — 추론)" → 근거를 적음 | "Value: auto \| `<integer [1,∞]>`" · "Values must be greater than 0." · Chrome 159 에서 `CSS.supports('column-count', …)` 가 `0` · `2.5` · `-1` 에 거짓 | 고침 |
| `2-summary.md`:213 | 사실 | 열 수의 식 (확인 필요) → 명세의 식대로 `max(1, …)` 을 넣고 확인 표시를 뗌 | "(09) N := min(column-count, max(1, (10) floor((U + column-gap)/(column-width + column-gap))))" · Chrome 159 에서 잰 값(`column-width: 200px` · `column-count: 3` — 1000px 은 3열(폭 322.7px), 500px 은 2열(242px), 300px 은 1열(300px) · `column-count: 2` 에 1000px 은 2열) | 고침 |
| `2-summary.md`:212 | 사실 | "`normal` 이 쓰이고, 보통 `1em` 정도가 된다 (확인 필요)" → "그 값은 `1em` 이다" | "In a multi-column formatting context the used value of normal for the column-gap property is 1em." · 바뀐 내력 "Changed the value of normal for column-gap to be 1em, rather than a UA-specified length with a suggestion of 1em." | 고침 |
| `2-summary.md`:211 · 214 · 215 · 216 · 174 | 사실 | `column-fill` 의 기본값 · 정수 애니메이션의 반올림 · `columns` · `column-rule` 과 `column-span: all` 의 (확인 필요) → 확인 표시를 뗌. 보장 표의 "브라우저마다 다를 수 있다 (확인 필요)"는 명세의 문장을 붙임 | `column-fill` "Initial: balance" · `column-count` "Animation type: by computed value" · css-values-4 "the result is converted to an `<integer>` by rounding to the nearest integer" · `columns` "Value: `<'column-width'>` \|\| `<'column-count'>`" · `column-span` "Value: none \| all" · "If columns are balanced, user agents should try to minimize variations in column height" | 고침 |
| `2-summary.md`:70 | 사실 | 220px 의 예에 잰 값을 덧붙임 | "(11) W := max(0, (U + column-gap)/N - column-gap)" · Chrome 159 에서 잰 값(700px · 3열 · 간격 20px — 열 폭 220px, 왼쪽 끝 0 · 240 · 480px) | 고침 |
| `2-summary.md`:100 | 구조(제안) | (3)의 "200px 열이 4개 이상 들어가도"는 1000px 에서 정확히 4개다(간격 `1em`) — "4개가 들어가도"로 좁히는 안. 틀린 것은 아니라 고치지 않았다 | 위의 식(`floor(1016 ÷ 216) = 4`) | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 다단 컨테이너의 조건(`column-width` 나 `column-count` 가 `auto` 가 아닐 때 — 식의 (01) ~ (02)) · 상속 안 됨 · 애니메이션 가능 · 첫 문단의 위 여백이 접히지 않는 것(명세의 예 "The margin above the first paragraph has not collapsed" · Chrome 159 — 안쪽 여백 16px 에 문단 여백 16px 이 더해져 32px 아래에서 시작) · 질문 8 의 카드 차례(Chrome 159 — 3단에 나뉘지 않는 카드 여섯이 1 · 2 / 3 · 4 / 5 · 6) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### layout/35-column-width

본 것: `2-summary.md` 222줄 · `1-question.md` 97줄 · `3-answer.md` 157줄(476줄).

대조한 출처: CSS Multi-column Layout 1 「The Inline Size of Columns: the column-width property」 · 「The Pseudo-algorithm」 · 바뀐 내력 · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:133 · 143 · 167 ~ 169 | 사실 | "양수만 된다" · "0 이하 … 는 허용 값이 아니다" · "길이는 양수만 된다 / 허용되지 않는 값이면 선언이 무시되고" → 음수만 허용되지 않고, `0` 은 문법으로 받으며 쓰이는 값이 1px 로 올려 잡혀 실처럼 가는 열이 생긴다 | "Value: auto \| `<length [0,∞]>`" · "Negative values are not allowed. Used values will be clamped to a minimum of 1px." · 바뀐 내력 "Clarified that negative values are not allowed for column-width, and that while 0 may be specified, used values will be clamped to a minimum of 1px." · Chrome 159 에서 잰 값(`CSS.supports('column-width', '0')` 참 · `'-100px'` · `'10%'` 거짓 · 400px 상자의 `column-width: 0` — 계산값 `0px`, 열 폭 약 1.3px) | 고침 |
| `1-question.md`:34 · 36 | 질문정답 | 질문 5 의 이름 "0 이나 음수" · "`-100px` 처럼 양수가 아닌 길이를 주면" → "음수 길이" · "`-100px` 처럼 음수 길이를 주면" — `0` 은 선언이 무시되지 않아 정답("선언이 무시되고 `auto` 로 남는다")과 어긋난다 | 위와 같음 | 고침 |
| `3-answer.md`:50 | 질문정답 | 정답 5 "길이 값은 양수만 허용된다" → "음수 길이는 허용되지 않는다(`0` 은 문법으로는 받으므로 이 답에 들지 않는다)" | 위와 같음 | 고침 |
| `2-summary.md`:182 · 219 ~ 223 | 사실 | 열 수 · 열 폭의 식 · 400px 의 예 · `column-count` 가 상한 · `columns` · 애니메이션의 (확인 필요) → 확인 표시를 뗌(식에 "`column-count` 가 `auto` 일 때"를, 예에 잰 값을 덧붙임) | "(06) N := max(1, (07) floor((U + column-gap)/(column-width + column-gap)))" · "(11) W := max(0, (U + column-gap)/N - column-gap)" · "If both column-width and column-count have non-auto values, the integer value describes the maximum number of columns." · "Animation type: by computed value type" · Chrome 159 에서 잰 값(400px · `150px` · 간격 20px — 열 폭 190px · `CSS.supports('columns', '150px 3')` 참) | 고침 |
| `2-summary.md`:165 | 구조(제안) | 「어디서 틀리나 4」의 제목 "음수 · 0 을 준다"는 둘을 한데 묶는다 — 제목은 고치지 못해 본문에서 갈랐다. "음수를 준다"로 바꾸는 안 | 위의 `0` 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 이상적 너비 — 넓어지거나 좁아진다(위의 "optimal column width" 대목 · Chrome 159 — 120px 상자에서 한 열 · 120px) · `auto` 의 뜻("the column width will be determined by other properties") · 기본값 · 상속 안 됨 · 질문 1 ~ 4 · 6 ~ 8 의 답.

갈래별 수: 사실 2 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### layout/37-column-rule

본 것: `2-summary.md` 253줄 · `1-question.md` 98줄 · `3-answer.md` 163줄(514줄).

대조한 출처: CSS Multi-column Layout 1 「Column Gaps and Rules」 · `column-rule-color` · `column-rule-style` · `column-rule-width` · `column-rule` 의 속성 정의 · CSS Gap Decorations 1 「Gap decoration color / style / width」 · CSS Backgrounds 3 의 `<line-width>` · MDN 호환 자료.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:207 | 낡음 | "`medium` 이 정확히 몇 px 인가 — 명세가 고정하지 않는다 — 브라우저가 정한다 (확인 필요)" → "3px 과 같다(`thin` 은 1px, `thick` 은 5px). 옛 CSS 2 는 브라우저에 맡겼다" | css-backgrounds-3 "The thin, medium, and thick keywords are equivalent to 1px, 3px, and 5px, respectively." · `column-rule-width` "Value: `<line-width>`" · Chrome 159 의 계산값(`column-rule: solid` — 두께 3px). 묶음 02 의 `border-*-width` 주제에서 고친 것과 같은 대목이다 | 고침 |
| `2-summary.md`:133 · 168 · 206 | 사실 | "애니메이션 가능하다" → 두께와 색은 애니메이션 가능하고 스타일은 서서히 바뀌지 않는다(명세의 표기는 「불연속」) | `column-rule-width` · `column-rule-color` "Animation type: by computed value type" · `column-rule-style` "Animation type: discrete" · Chrome 159 에서 잰 값(`2px solid red` → `10px dashed blue` 에 `transition: all 1s` — 전환은 `column-rule-color` · `column-rule-width` 둘뿐) | 고침 |
| `2-summary.md`:166 · 217 | 낡음 | "다단 레이아웃이 걸린 요소에 써야 의미가 있다" · "다단이 없으면 그릴 열 사이가 없다" → 새 초안이 그리드 · 플렉스 컨테이너의 간격에도 이 선을 그리게 넓혔고 Chrome 159 는 이미 그린다(다른 브라우저는 확인하지 못했다)를 덧붙임 | css-gaps-1 의 `column-rule-color` · `column-rule-style` "Applies to: grid containers, flex containers, multicol containers, and grid lanes containers" · Chrome 159 에서 잰 값(폭 300px · 간격 20px · `column-rule: 4px solid` 인 그리드 3열과 플렉스 3칸 모두 x 95 ~ 98 · 201 ~ 204 에 선 — 다단과 같은 자리) | 고침 |
| `2-summary.md`:251 | 사실 | "선 두께가 `column-gap` 보다 넓으면 선이 열의 글자 위로 넘어가 겹칠 수 있다 (확인 필요)" → 선이 간격 밖으로 넘쳐 열과 겹치되, 선은 내용 아래에 깔린다 | "If a column rule is wider than its gap, the adjacent column boxes will overlap the rule" · "Column rules are painted just above the border of the multicol container." · Chrome 159 에서 잰 값(간격 10px · 선 30px — 반투명한 파란 배경의 열 안에서 선이 배경 아래로 비친다) | 고침 |
| `2-summary.md`:253 | 사실 | "열이 비어 있는 자리에는 구분선을 그리지 않는다는 규칙이 있다 (확인 필요)" → "양쪽 열에 모두 내용이 있을 때만 그려진다 — 글이 짧아 첫 열만 차면 3단이어도 선이 하나도 없다" | "Column rules are only drawn between two columns that both have content." · Chrome 159 에서 잰 값(3단 가운데 첫 열만 찬 상자에는 선이 0개, 세 열이 다 찬 상자에는 2개) | 고침 |
| `2-summary.md`:249 · 250 · 252 · 152, `3-answer.md`:67 | 사실 | 낱낱의 속성 이름 · 단축 속성이 뺀 자리를 기본값으로 되돌림 · 스타일 키워드의 (확인 필요) → 확인 표시를 뗌. 데모의 「보이는 것」과 정답 7 의 "(원본에 근거 없음 — 추론)"에 근거를 적음 | "This property is a shorthand for setting column-rule-width, column-rule-style, and column-rule-color … Omitted values are set to their initial values." · `column-rule-style` "Value: `<line-style>`" · Chrome 159 의 계산값(`column-rule-color: red` 뒤의 `column-rule: 2px solid` — 색이 글자색 `rgb(0, 0, 0)`) · 선의 자리(폭 300px · 3열 · 간격 20px · 선 4px — x 95 ~ 98 · 201 ~ 204, 간격의 한가운데) | 고침 |
| `1-question.md` 6번 · `2-summary.md`:190 ~ 193 | 구조(제안) | 「어디서 틀리나 4」와 질문 6 은 "안쪽 `p` 에 걸면 선이 안 생긴다"를 상속으로 푼다 — 더 가까운 까닭은 `p` 가 열(간격)을 만든 요소가 아니라는 것이다(상속되는 속성이었어도 부모의 값이 자식으로 내려갈 뿐 거꾸로는 가지 않는다). 본문의 차례를 "선은 열을 만든 요소가 그린다"가 먼저 오게 바꾸는 안 | `column-rule-*` "Applies to: multicol containers" | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 선이 간격의 한가운데("A column rule is drawn in the middle of the column gap") · 공간을 차지하지 않음("Column rules do not take up space.") · `||` 의 뜻과 순서 바꿔 쓰기(`CSS.supports('column-rule', 'solid #3b82f6 2px')` 참) · 기본값 `medium` · `none` · `currentcolor` · 스타일을 빼면 `none`(계산값) · 색을 빼면 글자색(`color: #334155` 에서 `rgb(51, 65, 85)`) · 상속 안 됨 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 이 영역의 다음 묶음이 알아야 할 것(묶음 08 에서 더한 것)

- **값 문법의 경계(`0` 을 받는가)** — 원본 데이터가 "양수만"이라 적은 길이 속성도 명세의 문법은 `[0,∞]` 일 수 있다(`column-width`). 속성 정의의 "Value" 줄을 그대로 대조하고 `CSS.supports()` 로 한 번 더 본다. 질문이 "0 이나 음수"처럼 둘을 묶었으면 정답과 어긋난다.
- **다단 속성이 다른 초안으로 넓어졌다** — `column-rule` 계열은 CSS Gap Decorations 에서 그리드 · 플렉스에도 적용되고 값이 목록이 됐다. 38 ~ 40(`column-rule-width` · `-style` · `-color`)의 "다단에서만" · "값은 하나" 같은 문장을 그 초안과 대조한다. `medium` 의 px 도 같은 대목이다(3px).
- 같은 속성을 다루는 이웃 주제끼리 풀이가 어긋난다(34 의 "열은 200px 이상"과 35 의 "최소 너비가 아니다"). 짝 주제를 함께 읽는다.
- 구분선처럼 그려지는 것은 화면 그림의 픽셀로 잴 수 있다(선의 색을 한 가지로 두고 그 색이 놓인 x 범위를 읽는다).

## 묶음 09 (layout 38 ~ 42) — 기준 `8b7156e8d`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 · sync 테스트 통과, 생성 문서 `--check` 통과.

재는 법: 명세의 속성 정의와 대조한 뒤, 작은 페이지를 Chrome 159(화면 없는 모드)로 열어 계산값 · `CSS.supports()` · 글 조각의 상자(`getClientRects()`) · 화면 그림의 픽셀을 읽었다. 글의 데모와 실습 코드는 창 폭 240 ~ 1280px 일곱 가지로 넣어 몇 열에 글이 놓이는지 쟀다. 받아 둔 원문과 재는 페이지는 저장소에 싣지 않았다.

### layout/38-column-rule-width

본 것: `2-summary.md` 240줄 · `1-question.md` 119줄 · `3-answer.md` 162줄(521줄).

대조한 출처: CSS Multi-column Layout 1 편집자 초안 <https://drafts.csswg.org/css-multicol-1/> 「Column Gaps and Rules」 · `column-rule-width` · `column-rule-style` 의 정의와 바뀐 내력 · CSS Backgrounds and Borders 3 의 `<line-width>` · CSS 2 「Box model」 §8.5.1 · CSS Gap Decorations 1 <https://drafts.csswg.org/css-gaps-1/> 「Gap decoration width」.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:98 · 189 ~ 190 · 199 · 241, `3-answer.md`:44 | 낡음 | "키워드 셋은 「얇다 ≤ 보통 ≤ 두껍다」의 순서만 정한다" · "각 키워드가 정확히 몇 px 인가 — 브라우저 · 명세 판에 따라 다를 수 있음 (확인 필요)" → 지금의 명세로는 `thin` 1px · `medium` 3px · `thick` 5px, 순서만 정한 것은 옛 CSS 2 | css-backgrounds-3 "`<line-width> = <length [0,∞]> \| thin \| medium \| thick`" · "The thin, medium, and thick keywords are equivalent to 1px, 3px, and 5px, respectively." · CSS 2 "The interpretation of the first three values depends on the user agent. … 'thin' <='medium' <= 'thick'." · Chrome 159 의 계산값(1px · 3px · 5px) | 고침 |
| `2-summary.md`:242 | 낡음 | "`none` 이나 `hidden` 이면 계산된 두께 자체가 0 이 된다는 규칙이 있다 (확인 필요)" → 그 특례는 2024-05 후보 권고까지 있었고 그 뒤의 편집자 초안에서 빠졌다. 쓰이는 두께만 0 이다 | 2024-05-16 후보 권고 "absolute length, snapped as a border width; 0 if the column rule style is none or hidden" · 편집자 초안의 바뀐 내력 "Changes from the Candidate Recommendation (CR) of 16 May 2024 — Removed the special case of column-rule-width having a computed value of 0 when column-rule-style is none or hidden. (Issue 11494)" · "The none and hidden values force the used value of column-rule-width to be 0." · "Computed value: absolute length, snapped as a border width" · Chrome 159 의 계산값(스타일 없이 `3px` — `3px`, `hidden` 도 `3px`) | 고침 |
| `2-summary.md`:67 · 127 · 216, `1-question.md`:113(실습의 확인 방법), `3-answer.md`:25 · 152 | 사실 | "열이 N 개면 선은 N−1 개" · 데모와 실습의 "열 사이 두 곳에 선" → 선은 양쪽 열에 내용이 있을 때만 그려진다 — 글이 짧고 상자가 넓으면 한두 열만 차서 선이 하나이거나 없다 | "Column rules are only drawn between two columns that both have content." · Chrome 159 에서 잰 값 — 실습 코드를 창 폭 600px 로 열면 파란 선이 둘(x 203 ~ 205 · 394 ~ 396), 900px 에 하나, 1280px 에 없음. 데모의 글은 상자 폭 464px 에서 세 열, 624 ~ 1008px 에서 두 열, 1264px 에서 한 열 | 고침 |
| `2-summary.md`:82 · 240 · 243 | 사실 | 스타일의 기본값 `none` · 선이 간격 가운데에 그려지고 넘치면 겹침 · 백분율은 받지 않음의 (확인 필요) → 확인 표시를 뗌(겹칠 때 선이 내용 아래에 깔린다는 것과 `em` 은 받는다는 것을 덧붙임) | `column-rule-style` "Initial: none" · "A column rule is drawn in the middle of the column gap" · "If a column rule is wider than its gap, the adjacent column boxes will overlap the rule" · "Percentages: N/A" · `CSS.supports('column-rule-width', '10%')` 거짓 · `'1em'` 참 · `'-2px'` 거짓 | 고침 |
| `2-summary.md`:175 · 244 | 낡음 | "다단이 아닌 요소에 주면 아무것도 보이지 않는다"에 새 초안이 그리드 · 플렉스의 간격에도 이 선을 그리게 넓혔다는 것과, 값이 쉼표 목록이 됐다는 것을 덧붙임 | css-gaps-1 "Value: `<line-width-list> \| <auto-line-width-list>`" · "Applies to: grid containers, flex containers, multicol containers, and grid lanes containers" · `CSS.supports('column-rule-width', '1px, 2px')` 참(Chrome 159) · 그리드 · 플렉스에 그려지는 것은 묶음 08 에서 잰 값 | 고침 |
| `2-summary.md`:186 | 구조(제안) | 「어디서 틀리나 5」의 제목 "키워드의 정확한 px 을 가정한다" — 지금의 명세는 px 을 못 박았으므로 "틀리는 곳"이 아니게 됐다. "키워드 대신 길이를 써야 할 때"로 바꾸는 안 | 위의 `<line-width>` 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 `medium` · 상속 안 됨(부모 8px 아래의 자식 계산값 3px) · 음수는 선언이 무시됨(`7px` 뒤의 `-2px` — 계산값 `7px`, 앞선 값이 없으면 `3px`) · 두께는 서서히 바뀜("Animation type: by computed value type" · 전환이 `column-rule-width` 로 시작됨) · 질문 1 · 3 · 4 · 6 ~ 8 의 답.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(그리드 · 플렉스의 구분선과 값 목록을 다른 브라우저가 받는지 — 글에도 그렇게 적었다).

### layout/39-column-rule-style

본 것: `2-summary.md` 242줄 · `1-question.md` 111줄 · `3-answer.md` 161줄(514줄).

대조한 출처: CSS Multi-column Layout 1 `column-rule-style` · CSS Backgrounds and Borders 3 「Line Patterns」 · CSS 2 「Tables」의 테두리 스타일 · Web Animations 1 의 「discrete」 · CSS Gap Decorations 1 「Gap decoration style」.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:105 · 111 · 145 ~ 146 | 사실 | "`inset` / `outset` → 안쪽 / 바깥쪽 그림자처럼 보이는 입체 선" → 구분선에서는 `inset` 이 `ridge` 와, `outset` 이 `groove` 와 같게 그려진다 | css-multicol-1 "The `<line-style>` values are interpreted as in the collapsing border model." · css-backgrounds-3 `inset` "Treated as ridge in the collapsing border model." · `outset` "Treated as groove in the collapsing border model." · CSS 2 "In the collapsing border model, drawn the same as 'ridge'." · Chrome 159 의 화면 그림(폭 40px · 색 `#808080` 의 구분선 — `inset` 과 `ridge` 는 왼쪽 절반 `rgb(212, 212, 212)` · 오른쪽 `rgb(44, 44, 44)`, `outset` 과 `groove` 는 그 반대. 같은 값의 테두리는 한 색) | 고침 |
| `2-summary.md`:244, `3-answer.md`:55 | 사실 | "`transition` 을 걸어도 값이 단번에 바뀐다 (확인 필요 — 바뀌는 시점은 …)" · 정답 6 의 "바뀌는 정확한 시점은 원본에 없다 (추론)" → `transition` 만 걸면 전환이 시작되지 않아 곧바로 바뀌고, `transition-behavior: allow-discrete` 를 주면 진행의 절반에서 한 번에 바뀐다 | "Animation type: discrete" · web-animations-1 "discrete — The property's values cannot be meaningfully combined … Interpolation swaps from Va to Vb at 50% (p=0.5)" · Chrome 159 에서 잰 값(`transition: column-rule-style 1s` — 전환 0개 · 값은 곧 `dotted`. `allow-discrete` 를 더하면 전환 1개. `animate()` 의 49.9% 에 `solid` · 50.1% 에 `dotted`) | 고침 |
| `2-summary.md`:239 | 낡음 | "`none` 이나 `hidden` 이면 `column-rule-width` 의 계산값이 0이 된다고 알려져 있다 (확인 필요)" → 쓰이는 두께가 0 이고, 계산값의 특례는 빠졌다 | 38 의 둘째 줄과 같음 | 고침 |
| `2-summary.md`:195 ~ 197 · 238 · 240 ~ 242 | 사실 | `hidden` 의 명세 문구 · 입체 효과의 색 · 점과 대시의 길이 · 단축 속성 · 선의 자리 · 표에서의 `hidden` · 얇을 때의 입체 효과의 (확인 필요) → 확인 표시를 뗌(잰 값을 덧붙임) | css-backgrounds-3 `hidden` "Same as none, but has different behavior in the border conflict resolution rules for border-collapsed tables" · `groove` "This is typically achieved by creating a “shadow” from two colors that are slightly lighter and darker than the specified border-color." · "Note: There is no control over the spacing of the dots and dashes, nor over the length of the dashes." · css-multicol-1 "The none and hidden values force the used value of column-rule-width to be 0." · Chrome 159 의 화면 그림(1px 의 `groove` · `inset` 은 `solid` 와 같은 한 색 `rgb(128, 128, 128)`, 2px 부터 두 색) | 고침 |
| `2-summary.md`:74, `1-question.md`:105(실습의 확인 방법), `3-answer.md`:14 · 151 | 사실 | 데모 · 실습 · 정답 1 의 "선이 두 줄" → 양쪽 열에 내용이 있을 때만이라는 조건과 넓은 상자에서 잰 값을 덧붙임 | 38 의 셋째 줄과 같음(데모의 글 — 상자 폭 464px 에서 세 열, 624 ~ 1008px 에서 두 열, 1264px 에서 한 열) | 고침 |
| `2-summary.md`:245 | 낡음 | 새 초안이 값을 쉼표 목록으로 넓히고 그리드 · 플렉스에도 적용한다는 줄을 더함 | css-gaps-1 "Value: `<line-style-list> \| <auto-line-style-list>`" · `CSS.supports('column-rule-style', 'solid, dashed')` 참(Chrome 159) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 열 가지(`<line-style>`) · 기본값 `none` · 상속 안 됨 · `hidden` 과 `none` 모두 선이 없음(화면 그림) · `dashed` 는 대시("A series of square-ended dashes") · `dotted` 는 점("A series of round dots") · `double`(40px 가운데 13px 씩 두 줄) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### layout/40-column-rule-color

본 것: `2-summary.md` 246줄 · `1-question.md` 110줄 · `3-answer.md` 168줄(524줄).

대조한 출처: CSS Multi-column Layout 1 `column-rule-color` · CSS Color 4 「Color Space for Interpolation」 · CSS Backgrounds and Borders 3 `border-color` · CSS Gap Decorations 1 「Gap decoration color」 · MDN 호환 자료 `css/properties/column-rule-color.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:139 | 이해 | 데모의 "1px 점선(dashed)" → "1px 대시선(`dashed`)" — 이웃 주제 39 가 `dotted` 는 점선 · `dashed` 는 대시선으로 가르고 원본 주석의 「점선」을 틀린 곳으로 든다. 넓은 상자에서 잰 값도 덧붙임 | 39 의 「어디서 틀리나 2」 · css-backgrounds-3 `dashed` "A series of square-ended dashes." · Chrome 159(데모의 글 — 상자 폭 464px 에서 세 열, 624 ~ 784px 에서 두 열, 1008px 부터 한 열) | 고침 |
| `2-summary.md`:167 | 이해 | "선이 안 보이면 색보다 먼저 스타일과 두께가 정해져 있는지 본다" → 스타일만 본다 — 두께는 기본값 `medium` 이 있어 빼도 보인다(질문 3 의 코드가 `column-rule: solid` 로 두께 없이 선을 그린다) | `column-rule-width` "Initial: medium" · `column-rule-style` "Initial: none" · Chrome 159 의 계산값(`column-rule: solid` — 두께 3px) | 고침 |
| `2-summary.md`:198, `3-answer.md`:42 | 사실 | "중간 색이 정확히 어떻게 섞이나 — 명세의 색 보간 규칙 · 브라우저 구현 (확인 필요)" → 옛 꼴의 색끼리는 sRGB 공간에서 섞이고 `gray` → `red` 의 한가운데는 `rgb(192, 64, 64)`, 새 꼴의 색이 끼면 Oklab | css-color-4 "If the host syntax does not define what color space interpolation should take place in, it defaults to Oklab. However, user agents must handle interpolation between two sRGB-interpolating colors in gamma-encoded sRGB space. … legacy sRGB content interpolates in the sRGB space by default." · Chrome 159 에서 잰 값(`gray` → `red` 50% 에 `rgb(192, 64, 64)` · `oklch(0.6 0.2 30)` → `red` 50% 에 `oklab(…)`) | 고침 |
| `2-summary.md`:242 ~ 246 | 사실 | 스타일의 기본값 · 선의 자리와 겹침 · 단축 속성 · `border-color` 의 기본값 · 반투명 색의 (확인 필요) → 확인 표시를 뗌("흔히 쓴다"는 "쓸 수 있다"로) | 38 의 넷째 줄 · css-backgrounds-3 `border-*-color` "Initial: currentColor" · `column-rule-color` "Value: `<color>`" · Chrome 159(`rgb(0 0 0 / 0)` → `red` 의 전환이 `rgba(255, 0, 0, 0.5)` 를 거침) | 고침 |
| `1-question.md`:104(실습의 확인 방법), `3-answer.md`:72 | 사실 | "빨간 실선 두 줄" · "열이 3개면 구분선도 2줄" → 양쪽 열에 내용이 있을 때라는 조건을 덧붙임 | 38 의 셋째 줄과 같음(실습의 글과 상자가 38 과 같다) | 고침 |
| `2-summary.md`:247 | 낡음 | 새 초안이 색을 쉼표 목록으로 넓히고 그리드 · 플렉스에도 적용한다는 줄을 더함 | css-gaps-1 "Value: `<line-color-list> \| <auto-line-color-list>`" · 호환 자료 `multiple_colors` — chrome 149(플래그 없음. 자료의 `experimental` 표시는 엔진 하나만 구현했다는 뜻이다) · firefox false · safari false | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 `currentcolor` · 상속 안 됨 · 질문 1(`color: blue` — 계산값 `rgb(0, 0, 255)`) · 질문 2(바깥 `color: green; column-rule-color: red` 안의 다단 — `rgb(0, 128, 0)`) · `hsl(220 70% 50%)` 는 파란 계열(`rgb(38, 98, 217)`) · 색은 서서히 바뀜("Animation type: by computed value type") · 질문 4 ~ 7 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### layout/41-column-span

본 것: `2-summary.md` 226줄 · `1-question.md` 102줄 · `3-answer.md` 161줄(489줄).

대조한 출처: CSS Multi-column Layout 1 「Spanning Columns」 · 「Filling Columns」 · CSS Multi-column Layout 2 편집자 초안 <https://drafts.csswg.org/css-multicol-2/> 의 `column-span` · MDN 호환 자료 `css/properties/column-span.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:225 | 낡음 | "다음 단계에서 정수 값을 논의한 적이 있다고 하나, 현재 문법은 `none \| all` 이다 (확인 필요)" → Level 2 편집자 초안이 `none \| <integer [1,∞]> \| all \| auto` 로 넓혀 두었으나 초안 스스로 정의가 모자란다고 밝혔고 Chrome 159 는 받지 않는다 | css-multicol-2 "Value: none \| `<integer [1,∞]>` \| all \| auto" · "This definition is insufficient." · `CSS.supports('column-span', '2')` · `'auto'` 거짓(Chrome 159) | 고침 |
| `2-summary.md`:182 · 226 | 사실 | 지원 시점의 (확인 필요) → Chrome 50(접두사 꼴 6) · Safari 9(접두사 꼴 5.1) · Firefox 71 | 호환 자료 `column-span` 의 `version_added` | 고침 |
| `2-summary.md`:222 ~ 224 | 사실 | 적용 대상 · 직계 자식이 아니어도 됨 · 스패너 앞의 열 균형의 (확인 필요) → 확인 표시를 뗌("균형을 맞추는 경향"은 "늘 고르게 나뉜다 — `column-fill: auto` 여도"로, 줄 단위로만 끊긴다는 것을 덧붙임) | "Applies to: in-flow block-level elements" · "to span across all columns of the nearest multicol ancestor in the same block formatting context" · "Content in the normal flow that appears before the element is automatically balanced across all columns in the immediately preceding multi-column line" · `column-fill` "specifies whether content in a multi-column line that does not immediately precede a spanner is balanced across columns or not" · Chrome 159 에서 잰 값(`float` · `position: absolute` 의 제목은 가로지르지 않음 · 보통 `div` 안의 제목은 가로지름(600px) · `overflow: hidden` 인 `div` 안의 제목은 열 폭 187px · 스패너 앞의 다섯 줄은 2 · 2 · 1 줄) | 고침 |
| `2-summary.md`:167, `3-answer.md`:49 | 사실 | "(원본에 근거 없음 — 추론: 값이 즉시 바뀐다)" → 잰 값으로 바꿈 | "Animation type: discrete" · Chrome 159(`transition: column-span 1s` — 전환 0개 · 값은 곧 `all`) | 고침 |
| `2-summary.md`:106 · 227, `3-answer.md`:62 | 사실 | "다단 컨테이너 밖에서는 `all` 을 걸어도 보이는 변화가 없다" → 폭은 그대로지만 그 요소가 따로의 서식 맥락을 이루는 차이는 남는다(글자만 든 제목에서는 드러나지 않는다) | "The element establishes an independent formatting context. Note: Whether the element establishes a new formatting context does not depend on whether the element is a descendant of a multicol or not. When column-span is all, it always does." · Chrome 159 에서 잰 값(다단 밖 — 떠 있는 50px 자식을 둔 상자의 높이가 `all` 이면 50px · 없으면 0, 바깥 여백 20px 인 문단을 둔 상자를 감싼 부모의 높이가 64px · 없으면 24px) | 고침 |
| `2-summary.md`:116 | 사실 | 데모의 "첫 문단이 열들로 나뉘고" → 넓은 상자에서는 문단이 두 줄에 들어가 첫 열에만 놓인다는 것을 덧붙임 | Chrome 159(데모 — 상자 폭 464 ~ 624px 에서 첫 문단이 두 열, 784px 부터 한 열. 둘째 문단은 864px 까지 두 열, 884px 부터 한 열) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 `none \| all` · 기본값 · 상속 안 됨(스패너의 자식 계산값 `none`, 자식 블록의 폭은 600px) · 스패너 뒤의 문단이 띠 아래 첫 열에서 시작(잰 자리 x 0) · `column-span` 을 빼면 제목이 열 폭(187px) · `column-span: 2` 는 계산값 `none` 으로 열 안에 남음 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### layout/42-column-fill

본 것: `2-summary.md` 226줄 · `1-question.md` 103줄 · `3-answer.md` 161줄(490줄).

대조한 출처: CSS Multi-column Layout 1 「Filling Columns」 · 「Overflow」 · 2011-04-12 후보 권고 <https://www.w3.org/TR/2011/CR-css3-multicol-20110412/> 의 `column-fill` · CSSWG 이슈 4689 · 3064 · Chromium 의 `column_layout_algorithm.cc` · Firefox 저장소의 웹 플랫폼 시험 기대 결과(`column-fill-valid.html.ini`) · MDN 호환 자료 `css/properties/column-fill.json`.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:15 · 97 ~ 107 · 156 ~ 157 · 187 · 203, `3-answer.md`:20 ~ 26 · 43 | 낡음 | "높이가 없으면 `auto` 는 `balance` 와 같다"(원본 팁) → 옛 명세의 규칙이고 그 문장은 명세에서 빠졌다. 지금의 Chrome 은 높이 없는 `auto` 에서 글을 모두 첫 열에 넣는다 | 2011 후보 권고 "In continuous media, this property will only be consulted if the length of columns has been constrained. Otherwise, columns will automatically be balanced." — 지금의 초안에는 이 문장이 없다(`auto` 는 "fill columns sequentially" 뿐) · 이슈 4689 "This was commented out in the spec in 2012. Chrome and Webkit implemented column-fill as per this line … Firefox is consulting the column-fill property and because the container is unconstrained fills the first column with all content." · 2020-01-23 결의 "Confirm that we do indeed want (at least generally) Firefox's behavior" · Chromium 소스의 균형 조건이 `GetColumnFill() == EColumnFill::kBalance` 와 바깥 분절뿐(높이가 없다는 조건이 없다) · Chrome 159 에서 잰 값(폭 600px · 3단 · 여섯 줄 — `auto` 에 높이가 없으면 한 열에 144px, `height: 120px` 이면 첫 열 네 줄 · 둘째 열 두 줄(`widows` 2 라서 다섯 · 하나로 가르지 않는다), `balance` 는 2 · 2 · 2 줄) | 고침 |
| `1-question.md`:26 · 34, `3-answer.md`:20 ~ 26 · 43 | 질문정답 | 질문 2 "이 컨테이너의 열 채우기는 어느 값과 같은 모습이 되나?" → "원본 팁은 … 어느 값과 같은 모습이 된다고 했고, 지금의 Chrome 에서는 글이 실제로 어디에 놓이나?" · 질문 4 "왜 높이가 있어야 `balance` 와 다르게 동작하나?" → "글이 둘째 열로 넘어가려면 왜 높이가 있어야 하나?" — 앞의 꼴은 답("`balance` 와 같다")이 지금의 동작과 어긋난다. 정답의 본문도 맞춤(제목은 그대로) | 위와 같음 | 고침 |
| `2-summary.md`:58 · 66 · 89 · 168 ~ 170, `1-question.md`:97(실습의 확인 방법), `3-answer.md`:49 · 153 | 사실 | "`balance` 면 짧은 글도 세 열 모두에 놓인다" · 데모의 "한 문장이 세 열에 나뉘어" → 줄 단위로만 나뉘고 기본으로 두 줄은 가르지 않는다 — 상자가 넓어 문장이 두 줄 안에 들어가면 `balance` 여도 첫 열에만 놓인다 | "If columns are balanced, user agents should try to minimize variations in column height, while honoring forced breaks, widows and orphans, and other properties that may affect column heights." · Chrome 159 에서 잰 값(두 줄 — 한 열 · 세 줄 — 2 · 1 · 네 줄 — 2 · 2 · 다섯 줄 — 2 · 2 · 1 · `orphans: 1; widows: 1` 이면 세 줄이 1 · 1 · 1. 데모의 문장 — 상자 폭 224 ~ 424px 에서 세 열, 444 ~ 744px 에서 두 열, 764px 부터 한 열. `auto` 로 바꾸면 344px 이하에서 둘째 열로 넘치고 364px 부터 첫 열에만) | 고침 |
| `2-summary.md`:120 · 122 · 175 · 188, `3-answer.md`:57 | 사실 | "`balance` 는 분절된 곳에서 일부 조각만 맞출 수 있다" → "마지막 조각만" · `balance-all` 의 지원 범위 (확인 필요) → Chrome 159 와 Firefox 는 받지 않는다 | `balance` "In fragmented contexts, only the last fragment is balanced." · `balance-all` "In fragmented contexts, all fragments are balanced." · `CSS.supports('column-fill', 'balance-all')` 거짓 · `column-fill: balance-all` 의 계산값 `balance`(Chrome 159) · Firefox 의 기대 결과 "`e.style['column-fill'] = \"balance-all\" should set the property value` — expected: FAIL" · 호환 자료에는 `auto` · `balance` 만 있다 | 고침 |
| `2-summary.md`:142 · 229 ~ 231 | 사실 | 넘침 열 · `max-height` · 인쇄에서의 `balance` 의 (확인 필요) → 확인 표시를 뗌(잰 값을 덧붙임) | "In continuous contexts, this property does not have any effect when there are overflow columns." · Chrome 159 에서 잰 값(높이 48px · 3단 · 열 줄 — `auto` 도 `balance` 도 두 줄씩 다섯 열 · 넘친 폭 1013px. `max-height: 120px` — `auto` 는 120px 까지 채우고 다음 열, `balance` 는 48px 로 줄어듦. `min-height: 120px` 의 `auto` — 한 열 144px) | 고침 |
| `2-summary.md`:91 · 152, `3-answer.md`:18 | 구조(제안) | 소절 제목 "(3) 높이가 없을 때 — `auto` 가 `balance` 처럼 된다" · "1. `auto` 를 줬는데 고르게 나뉜다" · 정답 2 의 제목 "`balance` 와 같은 모습이 된다"는 옛 동작을 말한다 — 제목은 고치지 못해 본문에서 "제목과 원본 팁이 말하는 모습"이라 밝혔다. "(3) 높이가 없을 때 — 첫 열이 글을 다 받는다" · "1. 높이 없이 `auto` 를 준다" · "2. 팁은 `balance` 와 같다고 했으나 지금은 첫 열에 다 놓인다"로 바꾸는 안 | 첫 줄과 같음 | 제안 |
| `1-question.md`:38 | 구조(제안) | 질문 5 "문장이 말하는 모습이 화면에 나오지 않는 까닭"은 문장이 다섯 줄 이상으로 접히는 좁은 상자에서만 참이다(넓으면 `balance` 여도 뒤쪽 열이 빈다) — 정답에 조건을 적었다. 질문에 "문장이 다섯 줄 이상으로 접히는 좁은 상자에서"를 넣는 안 | 셋째 줄과 같음 | 제안 |
| `1-question.md`:53 ~ 62 | 구조(제안) | 실습 1 "짧은 글을 세 열에 고르게 펼치기"의 문장(영어 56자)은 창 폭 약 440px 이하에서만 세 열에 놓인다 — 문장을 여섯 줄쯤으로 늘리거나 상자에 `width` 를 주는 안(실습 폴더의 코드와 함께 바꿔야 한다) | 셋째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 문법 `auto \| balance \| balance-all` · 기본값 `balance` · 상속 안 됨 · 불연속("Animation type: discrete" · 전환 0개) · `balance` 는 높이가 있어도 고르게 나눈 높이에서 멈춤(상자 120px · 열의 글 48px) · 높이가 있는 `auto` 의 짧은 문장은 첫 열에만(상자 폭 364px 부터) · 질문 1 · 3 · 6 · 7 의 답.

갈래별 수: 사실 3 · 질문정답 1(질문 둘) · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 3 · 확인하지 못함 2(Safari 가 높이 없는 `auto` 를 어느 쪽으로 그리는지 · Safari 의 `balance-all`).

### 이 영역의 다음 묶음이 알아야 할 것(묶음 09 에서 더한 것)

- **「코드에서 읽은」 데모와 실습의 모습이 창 폭에 달려 있다** — 다단 주제의 예는 글이 짧아(한 문장), 넓은 창에서는 한두 줄에 다 들어가 한 열에만 놓인다. Chrome 은 기본으로 두 줄을 가르지 않으므로(`orphans` · `widows` 2) "세 열로 나뉜다" · "선이 두 줄" · "두 열에 나뉘어"가 성립하는 폭을 재서 조건을 적는다. 43 ~ 47(`break-*` · `orphans` · `widows`)의 예도 같은 문장을 쓴다.
- **원본 팁이 옛 명세의 문장일 수 있다** — 지금의 초안에 없는 규칙이면 옛 후보 권고와 CSSWG 이슈의 결의를 열어 본다(`column-fill: auto` 의 「높이가 없으면 `balance`」가 그랬다). 제목에 그 문장이 박혀 있으면 본문에서 "제목이 말하는 것은 옛 동작"이라 밝히고 제목은 제안으로 남긴다.
- 불연속 속성의 "`transition` 을 걸면" — 전환이 시작되지 않고 곧바로 바뀐다(`allow-discrete` 가 있어야 절반 지점). 「추론」 표시가 붙은 줄은 `getAnimations()` 로 잴 수 있다.
- `(확인 필요)` 가운데 "계산값이 0 이 된다" 꼴은 38 · 39 처럼 명세의 바뀐 내력에서 빠진 특례일 수 있다.

## 묶음 10 (layout 43 ~ 47) — 기준 `577546241`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 387 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록은 손대지 않았다. 고친 문장과 질문의 답을 확인하려고 작은 페이지를 Chrome 159 에서 열어 쟀다 — 화면의 것은 요소 조각의 자리(`getClientRects`) · 줄이 놓인 열 · 계산값 · `CSS.supports` · `getAnimations()`, 인쇄의 것은 PDF 로 뽑아 쪽 수와 쪽마다의 글. 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 다른 브라우저는 재지 않았고 Firefox 는 저장소의 소스와 호환 자료로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

다섯 주제에 공통인 출처: CSS Fragmentation Module Level 3 편집자 초안(2025-10-22 판) <https://drafts.csswg.org/css-break-3/> · Level 4 편집자 초안 <https://drafts.csswg.org/css-break-4/> · CSS Multi-column Layout 1 「Overflow」 · CSS Paged Media 3 · Firefox 저장소 `servo/components/style/values/specified/box.rs` 의 `BreakBetween` · `BreakWithin` · MDN 호환 자료 `css/properties/{break-before,break-after,break-inside,orphans,widows,page-break-before}.json`.

### layout/43-break-before

본 것: `2-summary.md` 250줄 · `1-question.md` 112줄 · `3-answer.md` 190줄(552줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:71 · 153(새 줄) · 205 · 207 | 사실 | `always` 를 다른 값과 나란히 쓸 수 있는 값으로 적음 → Level 4 초안의 값이고(가장 가까운 흐름의 나누기를 강제) Chrome 159 는 받지 않는다. Firefox 는 거꾸로 `column` · `avoid-column` · `avoid-page` 를 받지 않는다 | Level 3 의 값 `auto \| avoid \| avoid-page \| page \| left \| right \| recto \| verso \| avoid-column \| column \| avoid-region \| region`(`always` 없음) · Level 4 "always — Always force a break before/after the principal box. The type of this break is that of the immediately-containing fragmentation context." · Chrome 159 `CSS.supports('break-before','always')` 거짓(인쇄에서도 쪽이 넘어가지 않음) · Firefox `pub enum BreakBetween { Always, Auto, Page, Avoid, Left, Right }` · 호환 자료 `always` chrome false · firefox 65, `column` firefox false, `avoid` 의 firefox · safari 덧말 "The value is recognized, but has no effect." | 고침 |
| `2-summary.md`:90 · 193 · 206, `3-answer.md`:67 | 사실 | 피하기 값이 요청이라는 줄의 "(원본에 근거 없음 — 추론)" · "(확인 필요)" → 명세의 규칙으로 적음 | "avoid — Avoid a break before/after the principal box." · 4.4 "If the above doesn’t provide enough break points to keep content from overflowing the fragmentainer, then rule 3 is dropped … then rules 1, 2 and 4 are dropped in order to find additional breakpoints." | 고침 |
| `2-summary.md`:177 · 208 ~ 209 · 253, `3-answer.md`:44 | 사실 | 화면에서 `page` · `left` · `right` 가 변화 없음 (확인 필요) → 명세의 규칙. `left` · `right` 는 명세로는 쪽을 맞추지만 Chrome 159 의 PDF 인쇄는 `page` 처럼 한 번만 넘긴다(표에 한 줄 · 「더 들어가면」에 한 줄 · 정답 3 에 한 줄 — 정답의 제목 「매번 오른쪽 페이지에서 시작한다」는 명세의 동작이다) | "Page Break Values — These values only have an effect in paginated contexts; if the flow is not paginated, they have no effect." · "right — Force one or two page breaks before/after the principal box so that the next page is formatted as a right page." · Chrome 159 에서 잰 값(화면의 2단 상자 안 제목에 `page` · `left` — `auto` 와 같은 자리. PDF 인쇄 — `h2 { break-before: right }` 둘이 든 글이 3쪽, `@page :left` 의 머리글이 찍힌 2쪽에 첫 제목. `left` · `recto` · `verso` · `page` 도 같은 3쪽) | 고침 |
| `2-summary.md`:167 · 250 ~ 252 · 254 | 사실 | 「더 들어가면」의 (확인 필요) 넷 → 확인 표시를 뗌(`recto` · `verso` · `region` · `avoid-region` · `page-break-before` 의 옮김 · 넘침 열) | 위의 값 목록 · 3.4 "UAs that conform to [CSS2] must alias the page-break-before, page-break-after, and page-break-inside properties to break-before, break-after, and break-inside by treating the page-break-* properties as legacy shorthands" · 옮김 표 `always` → `page` · Chrome 159(`page-break-before: always` 뒤 `style.breakBefore` 가 `page` · `recto` · `verso` 는 받고 `region` · `avoid-region` 은 받지 않음 · 2단 상자의 문단 넷에 `break-before: column` — `scrollWidth` 1220px(상자 600px), 열 넷) · multicol "Columns that appear outside the multicol container in continuous contexts are called overflow columns." | 고침 |
| `2-summary.md`:137 ~ 138, `1-question.md`:107(실습의 확인 방법) | 이해 | 데모와 실습이 `break-before` 줄 없이도 같은 모습이라 줄이 먹었는지 가릴 수 없다 → 잰 값과 가리는 법(마지막 문단을 두 번 더 넣는다)을 덧붙임. 퀴즈 질문의 글은 그대로다 | Chrome 159 에서 잰 값(데모 — 창 폭 320 ~ 1600px 여덟 곳 모두 `auto` 와 같은 자리. 실습 — 480px 에서만 다름. 문단을 둘 더하면 여덟 곳 모두 다름 — `auto` 는 제목이 왼쪽 열) | 고침 |
| `2-summary.md`:156 · 205 | 사실 | "애니메이션되지 않는다"의 근거 → 명세의 유형 `discrete` 를 적음 | "Animation type: discrete" · Chrome 159(`transition: break-before 1s` — 전환 0개, 값은 곧바로 `column`) | 고침 |
| `2-summary.md`:217, `1-question.md`:29 ~ 38 | 구조(제안) | 「책처럼 새 장을 오른쪽 페이지에서 — `break-before: right`」와 질문 3 은 Chrome 에서 보이지 않는 동작이다 — 질문 3 에 "명세대로라면"을 넣거나 `page` 의 질문으로 바꾸는 안 | 셋째 줄과 같음 | 제안 |
| `2-summary.md`:140 ~ 150 | 구조(제안) | 값 표에 "받는 브라우저" 칸을 더하는 안(지금은 표 아래 한 줄로 적었다) | 첫 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 `auto` · 상속 안 됨 · 컨테이너에 준 값은 안쪽에 닿지 않음(잰 값) · 다단이 아닌 블록에서는 변화 없음(잰 값) · 질문 1 · 2 · 4 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 2(Safari 가 다단 안의 `column` 을 따르는지 — 호환 자료의 `column` 과 `multicol_context` 줄이 서로 다르다 · Firefox 의 실제 화면).

### layout/44-break-after

본 것: `2-summary.md` 261줄 · `1-question.md` 107줄 · `3-answer.md` 175줄(543줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:81 · 162(새 줄) · 217 · 263 · 265 | 사실 | `always` 의 "(원본에 근거 없음 — 추론)" → Level 4 초안의 값 · Chrome 159 는 받지 않음. 값 목록의 `all` 도 Level 4 의 것으로 가름. Firefox 는 `column` 을 받지 않고 다단 안의 `always` 는 인쇄에서만 | 43 의 첫 줄과 같은 대목 · Level 4 "all — Always force a break before/after the principal box. This value breaks through all containing fragmentation contexts." · 호환 자료 `break-after.multicol_context.always` firefox 65 "Only supported in print mode." | 고침 |
| `2-summary.md`:57 · 116 · 196 ~ 198 · 216, `3-answer.md`:52 ~ 53 | 사실 | 방지는 보장이 아니라는 줄의 "(추론)" · "세부는 확인 필요" → 명세의 규칙과 지켜지는 예 | 43 의 둘째 줄과 같은 대목 · "Column Break Values — These values only have an effect in multi-column contexts" · Chrome 159 에서 잰 값(2단 상자에 세 줄 문단 · 제목 · 네 줄 문단 — 제목이 왼쪽 열 끝. 제목에 `break-after: avoid` — 제목이 오른쪽 열 맨 위) | 고침 |
| `2-summary.md`:202 ~ 203 · 207 · 218 · 264, `3-answer.md`:65 | 사실 | 화면의 다단에서 `page` "기대와 다를 수 있다 (확인 필요)" → 열이 끊기지 않는다 · `page-break-after` 가 열을 못 다룸 "(추론)" → 값 목록 · `left` · `right` 의 빈 페이지 (확인 필요) → 명세는 하나 또는 둘을 넘기고 Chrome 159 는 끼우지 않음 | 43 의 셋째 · 넷째 줄과 같은 대목 · Chrome 159 에서 잰 값(화면 2단의 제목에 `break-after: page` — `auto` 와 같은 자리) | 고침 |
| `2-summary.md`:261 ~ 262 | 사실 | 강제가 방지보다 앞선다 (확인 필요) → 확인 표시를 뗌 | 4.3 "A forced break occurs at a class A break point if, among the break-after properties specified on or propagated to the earlier sibling box and the break-before properties specified on or propagated to the later sibling box there is at least one with a forced break value. (Thus a forced break value effectively overrides any avoid break value that also applies at that break point.)" | 고침 |
| `2-summary.md`:92 ~ 93, `1-question.md`:102(실습의 확인 방법) | 이해 | 데모와 실습이 `break-after` 줄 없이도 같은 모습 → 잰 값과 가리는 법을 덧붙임. 퀴즈 질문의 글은 그대로다 | Chrome 159 에서 잰 값(데모 — 여덟 폭 모두 같음. 실습 — 400px 에서만 다름. 문단을 둘 더하면 여덟 폭 모두 다름 — `auto` 는 첫 문단이 왼쪽 열) | 고침 |
| `2-summary.md`:21 ~ 28 | 구조(제안) | 머리의 그림 「표시 없음 — 제목 · 문단 1 \| 문단 2」는 이 예의 글 길이에서 Chrome 이 그리는 모습(제목 \| 문단 1 · 문단 2)과 다르다 — 그림의 문단을 넷으로 늘리는 안 | 위 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1 · 2 의 자리(잰 값 — 제목 \| 문단 둘, 제목 · 첫 문단 \| 둘째 문단) · 컨테이너에 건 값은 안의 배치를 바꾸지 않음(잰 값) · 기본값 · 상속 · 질문 3 ~ 5 · 7 · 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(Safari 의 열 나누기 값).

### layout/45-break-inside

본 것: `2-summary.md` 255줄 · `1-question.md` 98줄 · `3-answer.md` 163줄(516줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:103(새 줄) · 217 · 259 | 사실 | `avoid-region` 의 지원 "확인 필요" → Chrome 159 와 Firefox 는 값 자체를 받지 않는다 | `CSS.supports('break-inside','avoid-region')` 거짓 · Firefox `pub enum BreakWithin { Auto, Avoid, AvoidPage, AvoidColumn }` · 호환 자료에 `avoid-region` 줄이 없음 | 고침 |
| `2-summary.md`:126 ~ 127(새 줄), `3-answer.md`:34(새 줄) | 이해 | 컨테이너에 걸어도 안 되는 까닭을 "상속되지 않아서"로만 설명 → 상속과 「안쪽 전체를 지킨다」를 가름: 다단 컨테이너에 건 값은 그 컨테이너가 만든 열 사이에 닿지 않고, 다단 안의 감싸는 요소에 건 값은 상속 없이도 안의 카드들을 묶는다 | "avoid — Avoid breaks within the box." · Rule 4 "breaking at class B or class C break points is allowed only if the break-inside property of all ancestors is auto" · Chrome 159 에서 잰 값(`.multicol` 에만 `avoid` — 여섯 줄 카드가 네 줄 · 두 줄로 갈림. 다단 안의 `div` 에 `avoid` 를 걸고 카드 둘을 넣음 — 두 카드가 왼쪽 열에 통째로. 그 `div` 의 자식의 계산값은 `auto`) | 고침 |
| `2-summary.md`:207 ~ 208 · 214 ~ 216 | 사실 | 열보다 긴 `avoid` 요소 (확인 필요) · 표의 (확인 필요) 셋 → 명세의 규칙과 잰 값 | 43 의 둘째 줄과 같은 대목 · "Animation type: discrete" · 4.5 "it does not define whether content breaks at a particular allowed break. However, it is recommended … Make all fragmentainers that don’t end with a forced break appear to be equally filled with content." · Chrome 159 에서 잰 값(높이 72px 열 · 여섯 줄 `avoid` 카드 — 72px 씩 두 열) | 고침 |
| `2-summary.md`:256 ~ 260 | 사실 | 「더 들어가면」의 (확인 필요) 다섯 → 확인 표시를 뗌 | 3.4 의 옮김 표(`page-break-inside` 는 `auto \| avoid`) · 3.3 · Chrome 159 에서 잰 값(`page-break-inside: avoid` 뒤 `style.breakInside` 가 `avoid`. 두 줄 · 네 줄 · 세 줄 카드 — `auto` 는 상자 높이 120px, `avoid` 는 왼쪽 열 144px · 오른쪽 열 72px) | 고침 |
| `2-summary.md`:101 · 150 ~ 151, `1-question.md`:93(실습의 확인 방법), `3-answer.md`:155 | 이해 | 실습의 카드는 `break-inside` 줄이 없어도 갈리지 않는다 — "창 너비를 줄여 본다"로는 가릴 수 없다 → 잰 값과 가리는 법(카드 1 의 문장을 네 번 넣고 600px 이하로)을 덧붙임. 데모에는 줄을 지웠을 때의 모습을 적음 | Chrome 159 에서 잰 값(실습 — 여덟 폭 모두 `auto` 와 같음. 문장을 네 번 넣으면 600px 이하에서 `auto` 만 갈림. 데모 — `avoid` 는 여덟 폭 모두 갈리지 않고, `auto` 는 1000px 이하에서 둘째 카드가 갈림. `avoid-page` 는 화면에서 `auto` 와 같음) | 고침 |
| `1-question.md`:22 ~ 24, `3-answer.md`:31 | 구조(제안) | 질문 3 의 정답 제목 「막을 수 없다 — `break-inside` 는 상속되지 않는다」는 까닭의 절반이다 — 「막을 수 없다 — 컨테이너의 값은 자기가 만든 열에 닿지 않는다」로 바꾸는 안 | 둘째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 문법 `auto | avoid | avoid-page | avoid-column | avoid-region`(명세) · 기본값 · 상속 · `avoid` 와 `avoid-column` 이 카드를 한 열에 둠(잰 값) · 전환이 시작되지 않고 곧바로 바뀜(잰 값) · 질문 1 · 2 · 4 ~ 7 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(다단 컨테이너에 건 `avoid` 가 인쇄에서 컨테이너를 한 쪽에 묶는지).

### layout/46-orphans

본 것: `2-summary.md` 226줄 · `1-question.md` 102줄 · `3-answer.md` 164줄(492줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:144 · 182 · 200 | 사실 | "애니메이션할 수 없다(원본 재료) — `transition` 을 걸어도 중간 값을 거치지 않는다" → 명세의 유형은 「계산값의 유형대로」(정수)이고 사이의 정수를 거친다 | 3.3 `orphans, widows` "Animation type: by computed value type" · Chrome 159 에서 잰 값(`transition: orphans 1s linear` 로 2 → 5 — 계산값이 0.2초에 3, 0.5초에 4, 0.85초에 5. 기본 타이밍 함수에서도 2 · 4 · 5 를 거침) | 고침 |
| `3-answer.md`:32 ~ 40 | 질문정답 | 정답 3 「아니다 — 차례로 바뀌지 않는다」의 본문 → "위 제목은 원본 재료를 따른 답이고 틀렸다 — 차례로 바뀐다"와 까닭. 질문의 글과 제목은 그대로다 | 위와 같음 | 고침 |
| `2-summary.md`:183 · 222 ~ 225 | 사실 | 「더 들어가면」의 (확인 필요) 넷과 표의 하나 → 확인 표시를 뗌(짝 `widows` · 명세의 자리 · 지킬 자리가 없으면 규칙을 푼다 · Firefox 는 지원하지 않음) | "The widows property specifies the minimum number of line boxes of a block container that must be left in a fragment after a break." · 4.4 "then rule 3 is dropped to provide more break points" · 호환 자료 `orphans` firefox false · chrome 25 · safari 1.3 · Chrome 159 에서 잰 값(두 줄 열 · `orphans: 3` · 일곱 줄 단락 — 2 · 2 · 2 · 1) | 고침 |
| `2-summary.md`:132 ~ 133 · 158, `3-answer.md`:67 · 156 | 이해 | 데모와 실습에서 값의 차이가 보이는지가 "(추론)"으로만 적힘 → 잰 값을 덧붙임 | Chrome 159 에서 잰 값(데모 — 여덟 폭 모두 `orphans` 3 과 2 가 같은 모습. 실습 — 400 · 1000 · 1280px 에서만 다름. 다섯 줄 열에 한 줄 단락 + 여섯 줄 단락 — `orphans` 2 · 3 모두 4 · 2) | 고침 |
| `1-question.md`:23 ~ 31, `3-answer.md`:30 | 구조(제안) | 정답 3 의 제목을 「그렇다 — 2 · 3 · 4 · 5 를 차례로 거친다」로 바꾸는 안(지금은 제목이 본문과 반대다) | 첫 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 값 `<integer [1,∞]>` · 기본값 2 · 상속 · `orphans: 0` · `3px` 는 버려져 계산값 2(잰 값) · 질문 1(0줄 · 5줄) · 2(2줄 · 3줄)의 자리(잰 값 — 다섯 줄 열 · 세 줄 단락 뒤의 다섯 줄 단락) · 질문 4 ~ 8 의 답.

이어서 본 것(2026-12-31 — 위의 고침을 출처 원문과 Chrome 159 로 다시 대조했다. 명세의 대목 · 호환 자료 · Firefox 의 값 열거형 · 전환이 거치는 값 · 값마다의 `CSS.supports` 는 위 표와 같았다):

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:158 | 이해 | "차이를 보려면 … 만들어야 한다 — 한 줄 단락과 여섯 줄 단락을 넣으면 2 든 3 이든 넷 · 둘로 갈린다" → 차이가 나는 예(세 줄 단락 + 다섯 줄 단락 — 2 는 2 · 3, 3 은 0 · 5)를 앞에 두고, 차이가 없는 예에는 조건(`column-fill: auto`)을 적음. 앞 문장은 차이를 보는 법을 말하는데 붙은 예는 차이가 없는 예였고, 그 수(넷 · 둘)는 열을 위에서부터 채울 때만 나온다 | Chrome 159 에서 잰 값(높이 다섯 줄 · 2단. 한 줄 + 여섯 줄 단락 — 기본 `column-fill: balance` 에서는 `orphans` 2 · 3 모두 3 · 3, `column-fill: auto` 에서는 모두 4 · 2. 세 줄 + 다섯 줄 단락 — 두 채움 모두 `orphans: 2` 는 2 · 3, `orphans: 3` 은 0 · 5) | 고침 |

갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(「orphan 과 widow 의 뜻을 반대로 쓰는 전통」— 1차 출처를 찾지 못해 표시를 그대로 둠).

### layout/47-widows

본 것: `2-summary.md` 248줄 · `1-question.md` 101줄 · `3-answer.md` 161줄(510줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:159 · 224 | 사실 | "애니메이션이 되지 않는다. `transition` 으로 값을 바꿔도 사이 값을 거치지 않는다" → 사이의 정수를 거친다 | 46 의 첫 줄과 같은 대목 · Chrome 159 에서 잰 값(`widows` 2 → 5 의 전환이 2 · 4 · 5 를 거침) | 고침 |
| `3-answer.md`:52 ~ 55 | 질문정답 | 정답 6 「서서히 바뀌지 않는다 — 애니메이션 불가 속성이다」의 본문 → "위 제목은 원본 재료를 따른 답이고 틀렸다 — 3, 4 를 거쳐 바뀐다"와 까닭. 질문의 글과 제목은 그대로다 | 위와 같음 | 고침 |
| `2-summary.md`:109 ~ 110 · 207, `3-answer.md`:69 ~ 70 | 사실 | 두 조건을 다 못 지킬 때 (확인 필요) → 명세의 말과 Chrome 159 의 선택 | 4.4 Rule 3 과 "rule 3 is dropped" · Chrome 159 에서 잰 값(세 줄 열 · `orphans: 2; widows: 2` · 세 줄 문단 — 앞에 두 줄 문단이 있어 자리가 한 줄이면 0 · 3, 앞에 한 줄 문단이 있어 자리가 두 줄이면 2 · 1. 네 줄 문단에 `widows: 3` — 2 · 2. 다섯 줄 문단에 `widows: 4` — 2 · 3) | 고침 |
| `2-summary.md`:192 ~ 193 · 208 · 248 ~ 252 | 사실 | `height` 와 넘침 · 지원 브라우저 · 명세의 자리 · `break-inside: avoid` 의 (확인 필요) → 확인 표시를 뗌. 줄 수가 값보다 적은 문단의 규칙을 한 줄 더함 | "If a block contains fewer lines than the value of widows or orphans, the rule simply becomes that all lines in the block must be kept together." · 호환 자료 `widows` firefox false · Chrome 159 에서 잰 값(원본 예제 — 창 폭 480px 이하에서 `scrollWidth` 가 상자보다 208 ~ 416px 큼) | 고침 |
| `2-summary.md`:151 ~ 152, `1-question.md`:96(실습의 확인 방법) | 이해 | 데모는 `widows` 를 바꿔도 같은 모습이고, 실습의 "3 · 4 로 바꿔 비교"는 창 폭에 따라 차이가 없다 → 잰 값을 덧붙임 | Chrome 159 에서 잰 값(데모 — 열한 줄이 6 · 5 로, `widows` 1 · 2 · 3 · 5 모두 같음. 실습 — 800px 에서 `widows: 2` 는 3 · 2, `widows: 3` 은 2 · 3. 1000px 이상에서는 2 ~ 4 가 모두 같음) | 고침 |
| `1-question.md`:38 ~ 40, `3-answer.md`:50 | 구조(제안) | 정답 6 의 제목을 「3 · 4 를 차례로 거친다」로 바꾸는 안(지금은 제목이 본문과 반대다) | 첫 줄과 같음 | 제안 |
| `2-summary.md`:133 ~ 152 | 구조(제안) | 데모의 글을 줄이거나 `height` 를 주어 `widows: 3` 이 실제로 줄을 옮기는 예로 바꾸는 안(지금은 값이 아무 일도 하지 않는 예다) | 다섯째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 2 · 상속 · `widows: 0` · `-1` 은 버려져 계산값 2(잰 값) · (1)절의 그림(세 줄 열 · 네 줄 문단 — `widows: 2` 는 2 · 2, `widows: 1` 은 3 · 1 — 잰 값) · 높이가 없어도 두 열로 나뉨(잰 값) · 질문 1 ~ 5 · 7 의 답.

이어서 본 것(2026-12-31): 위의 고침을 다시 대조했고 본문은 더 고치지 않았다. 위 「맞다고 확인한 것」의 (1)절 그림의 수(`widows: 1` 은 3 · 1)는 열을 위에서부터 채울 때(`column-fill: auto`)의 값이다 — 기본 `column-fill: balance` 에서는 높이 세 줄 · 네 줄 문단이 `widows` 1 · 2 모두 2 · 2 로 나뉜다(Chrome 159 에서 잰 값).

| 파일:줄 | 갈래 | 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:21 ~ 29 · 44 ~ 60 | 구조(제안) | (1)절의 입력에 `column-fill: auto` 를 더하거나 인쇄 페이지의 예로 바꾸는 안 — 지금의 입력(`column-count: 2; widows: 2`)은 다단의 기본 균형 채움에서 `widows` 없이도 2 · 2 로 나뉘어, "먼저 공간이 허락하는 데까지 채운다"는 설명과 그림의 3 · 1 이 나오지 않는다 | 위의 잰 값 | 제안 |

갈래별 수: 사실 3 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 3 · 확인하지 못함 0.

### 묶음 10 을 출처와 다시 대조하며 바로잡은 것(2026-12-31)

명세 두 판 · 호환 자료 · Firefox 의 값 열거형을 새로 받아 맞춰 봤고, 위 표의 잰 값을 Chrome 159 에서 새로 쟀다. 명세의 대목과 잰 값은 모두 같았다. 틀린 것은 폭의 범위다 — 위의 값은 창 폭 여덟 곳(320 · 400 · 480 · 600 · 800 · 1000 · 1280 · 1600px)에서만 잰 것인데, 본문은 320 ~ 1600px 전체를 잰 것처럼 적었다. 같은 범위를 1px 간격으로 재서 고쳤다(기본 글꼴 — 글꼴이 다르면 경계가 조금 옮겨 간다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거(1px 간격으로 잰 값) | 판정 |
|---|---|---|---|---|
| `43-break-before/1-question.md`:107(실습의 확인 방법) | 사실 | "480px 에서만 달랐다" → 약 465 ~ 510px 에서만 | 464 ~ 509px 에서 다름 | 고침 |
| `44-break-after/1-question.md`:102(실습의 확인 방법) | 사실 | "400px 에서만 달랐다" → 약 350 ~ 430px 에서만 | 348 ~ 433px 에서 다름 | 고침 |
| `45-break-inside/2-summary.md`:151 | 사실 | "1000px 이하에서" 갈린다 → 약 1060px 이하 | 1063px 이하에서 갈림 | 고침 |
| `46-orphans/2-summary.md`:133 | 사실 | "400 ~ 1600px" 에서 통째로 놓이고 "320px 에서는" 갈린다 → 약 365px 를 경계로 | 362px 이하에서 넘친 열이 생김 | 고침 |
| `46-orphans/3-answer.md`:156 | 사실 | "400 · 1000 · 1280px 에서만" 달랐다 → 약 820 ~ 1475px 와, 열이 넘치는 약 560px 이하의 군데군데 | 337 ~ 362 · 380 ~ 400 · 505 ~ 563 · 817 ~ 1477px 에서 다름 | 고침 |
| `47-widows/1-question.md`:96(실습의 확인 방법) | 이해 | "800px 에서 차이가 보였다" → 약 680 ~ 815px | `widows` 2 와 3 — 676 ~ 816px(넘친 열이 있는 좁은 폭에서는 320 ~ 336 · 367 ~ 379 · 476 ~ 504px) | 고침 |
| `47-widows/2-summary.md`:193 | 사실 | 셋째 열이 상자 밖에 놓이는 폭 "480px 이하" → 약 560px 이하 | 563px 이하에서 `scrollWidth` 가 상자보다 큼 | 고침 |

### 이 영역의 다음 묶음이 알아야 할 것(묶음 10 에서 더한 것)
- **창 폭 몇 곳에서 잰 값을 범위로 적지 않는다** — "320 ~ 1600px 가운데 480px 에서만" 같은 말은 그 사이를 촘촘히 재야 쓸 수 있다. 경계를 적을 때는 1px 간격으로 잰다.

- **원본 재료의 "애니메이션: 아니다"는 정수 속성에서 틀릴 수 있다** — 명세의 「Animation type」이 `by computed value type` 이면 `transition` 이 사이 값을 거친다(`orphans` · `widows` 가 그랬다). `discrete` 인 속성만 "곧바로 바뀐다"가 맞다. 정답의 제목이 그 답이면 제목은 두고 본문 첫 줄에서 바로잡는다.
- **원본의 「구문」 줄에 든 값이 브라우저에서 올바른 값이 아닐 수 있다** — `CSS.supports` 로 값마다 재고, Firefox 는 저장소의 값 열거형으로 대조한다(`break-*` 의 `always` · `column` · `avoid-region` 이 그랬다).
- **「코드에서 읽은」 데모가 그 속성 줄 없이도 같은 모습일 수 있다** — 속성 줄을 뺀 것과 나란히 재서, 같으면 가리는 법(글을 얼마나 늘리면 달라지는지)을 잰 값으로 적는다.
- 인쇄의 동작은 `--print-to-pdf` 로 뽑아 쪽 수와 쪽마다의 글로 잴 수 있다(`@page :left` 의 머리글로 왼쪽 · 오른쪽 쪽도 가려진다).

## 묶음 11 (responsive 01 · 05 · 06 · 08 · 09) — 기준 `728cff29e`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 · sync 테스트 · 생성 문서 `--check` 통과.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록은 손대지 않았다. 고친 문장과 질문의 답을 확인하려고 작은 페이지를 Chrome 159 에서 열어 쟀다 — 계산값(`getComputedStyle`) · `innerWidth` · `matchMedia` · 요소의 자리 · 요청의 우선순위. 모바일의 것은 Chrome 의 모바일 흉내(화면 390px)로 쟀고 실제 기기에서는 재지 않았다. 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 받아 둔 원문은 저장소에 싣지 않았다.

다섯 주제에 공통인 출처: CSS Values and Units 4 편집자 초안 <https://drafts.csswg.org/css-values-4/> · Media Queries 4 편집자 초안 <https://drafts.csswg.org/mediaqueries-4/> · MDN 호환 자료 `mdn/browser-compat-data`.

### responsive/01-viewport-meta

본 것: `2-summary.md` 297줄 · `1-question.md` 152줄 · `3-answer.md` 322줄(771줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:248 · 297, `3-answer.md`:54 | 사실 | 980px 가 구현 관례라는 줄의 (확인 필요) → 출처를 적음(초안은 「대개 980 ~ 1024px」 · 980 은 iOS Safari 의 기본값) | CSS Viewport Module 1 편집자 초안 <https://drafts.csswg.org/css-viewport/> "mobile browsers generally use a fixed initial containing block width that mimics common desktop browser window size (typically 980-1024px). The resulting layout is then scaled down to fit in the available screen space." · Apple 「Configuring the Viewport」 "The default width is 980 pixels." · Chrome 159 에서 잰 값(모바일 흉내 390px · 메타 태그 없음 — `innerWidth` 980, 배율 0.398) | 고침 |
| `2-summary.md`:149, `3-answer.md`:69 | 사실 | 메타 태그가 없으면 작은 화면용 규칙이 맞지 않는다는 줄의 "(원본에 근거 없음 — 추론)" → 잰 값으로 적음 | MDN `meta name="viewport"` "if the virtual viewport is 980px for example, media queries that kick in at 640px or 480px or less will never be used" · Chrome 159 에서 잰 값(모바일 흉내 390px — 태그 없음: `(max-width: 600px)` 거짓 · `width=device-width, initial-scale=1`: `innerWidth` 390, 참) | 고침 |
| `2-summary.md`:249 | 사실 | 데스크톱 브라우저에서의 효과는 "다를 수 있다 (확인 필요)" → 데스크톱 Chrome 은 태그를 따르지 않는다 | Chrome 159 에서 잰 값(모바일 흉내를 끈 창 390px · 1200px — 태그 없음 · `width=device-width` · `width=400` 모두 `innerWidth` 가 창 너비 그대로. 모바일 흉내에서는 `width=400` 이 400 이 된다) | 고침 |
| `2-summary.md`:293 ~ 294 | 사실 | 레이아웃 뷰포트 · 비주얼 뷰포트 · `minimum-scale` 의 (확인 필요) → 확인 표시를 뗌 | CSS Viewport 1 "layout viewport — This is the viewport you get after processing the viewport `<meta>` tag." · "visual viewport — This is the portion of the layout viewport that is currently visible … does not cause reflow of the page’s contents" · 「Properties」 목록의 `minimum-scale` | 고침 |
| `2-summary.md`:295 | 사실 | "일부 브라우저는 … 무시한다고 알려져 있다 (확인 필요)" → iOS Safari 는 10 판부터 무시 | Apple 「What's New in Safari 10.0」 "The viewport setting for user-scalable is ignored." · MDN "Browser settings can ignore this rule, and iOS10+ ignores it by default." | 고침 |
| `2-summary.md`:296 | 사실 | `initial-scale=1` 과 가로 방향의 (확인 필요) → Apple 의 옛 문서가 적는 범위로 좁힘 | Apple 「Configuring the Viewport」 "if you set the scale to 1.0, Safari assumes the width is device-width in portrait and device-height in landscape orientation." · Chrome 159 에서 잰 값(모바일 흉내 — `initial-scale=1` 만 적어도 `innerWidth` 390) | 고침 |
| `2-summary.md`:113 ~ 131 | 구조(제안) | 「(4) 확대를 막는 값」에 "iOS Safari 는 이 값을 무시한다"를 한 줄 넣는 안(지금은 「더 들어가면」에만 있다 — "핀치줌 자체를 끈다"가 모든 브라우저의 동작처럼 읽힌다) | 다섯째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 2 의 20px · 15px(`transform` 은 자리 크기를 바꾸지 않음) · `width=device-width` · `initial-scale` · `maximum-scale` · `user-scalable` 의 뜻(초안의 속성 목록 · MDN) · 확대를 막으면 안 되는 까닭(WCAG 2.2 1.4.4 "text can be resized without assistive technology up to 200 percent") · 질문 1 · 3 ~ 7 의 답.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(지금의 iOS 기기에서 `initial-scale=1` 이 가로 방향의 너비를 바꾸는지 — 기기가 없어 재지 못했다).

### responsive/05-fluid-typography

본 것: `2-summary.md` 285줄 · `1-question.md` 128줄 · `3-answer.md` 230줄(643줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:223 | 낡음 | "나눗셈의 오른쪽이 단위 없는 수여야 오래된 규칙에서도 통한다(확인 필요)" → 앞선 판의 제한이고 Values 4 가 풀었다 | CSS Values 3 <https://www.w3.org/TR/css-values-3/> "At /, check that the right side is `<number>`." · Values 4 "In previous versions of this specification, multiplication and division were limited in what arguments they could take … This version now relaxes those restrictions." · Chrome 159 에서 잰 값(`calc(16px + 24px * (100vw - 400px) / 1200px)` 과 수로 나눈 식이 모든 폭에서 같은 값) | 고침 |
| `2-summary.md`:242 | 사실 | `clamp()` 의 지원 범위 "원본에 없음 (확인 필요)" → Chrome 79 · Firefox 75 · Safari 13.1 | 호환 자료 `css/types/clamp.json` | 고침 |
| `2-summary.md`:281 | 사실 | `clamp()` 의 정의 "알려져 있다 … (확인 필요)" → 명세의 정의 | Values 4 "favoring the min calculation if it conflicts with the max. (That is, given clamp(MIN, VAL, MAX), it represents exactly the same value as max(MIN, min(VAL, MAX)))." · Chrome 159(`clamp(30px, 20px, 10px)` → 30px) | 고침 |
| `2-summary.md`:282 | 사실 | 확대와 `vw` 의 "지적이 있다 (확인 필요)" → WCAG 의 실패 사례 F94 | <https://www.w3.org/WAI/WCAG22/Techniques/failures/F94> "viewport units applied to text (generally via font-size in CSS) prevent most available methods. Attempts to use browser controls to zoom or adjust text-size will not work." · "Some uses of viewport units may not prevent text-size adjustments, but if they are used as the primary method for defining text-size, they are likely to cause a failure of Success Criterion 1.4.4" | 고침 |
| `2-summary.md`:283 | 사실 | `100vw` 와 스크롤바 "브라우저와 운영체제에 따라 다를 수 있다 (확인 필요)" → 명세의 규칙과 잰 값 | Values 4 "if the value of overflow or scrollbar-gutter on the root element in either axis would cause scrollbars to appear (or space to be reserved for them) unconditionally (for example, overflow: scroll, but not overflow: auto), the computed values of the viewport-percentage lengths in that axis are reduced … Otherwise, and always in the case of media queries, the viewport-percentage lengths are sized assuming that scrollbars do not exist" · Chrome 159 에서 잰 값(창 1000px · 자리를 차지하는 스크롤바 — `overflow` 기본값: `100vw` 1000px · `100%` 985px. `overflow-y: scroll` · `scrollbar-gutter: stable`: `100vw` 985px) | 고침 |
| `2-summary.md`:284 ~ 285 | 사실 | 간격의 유동 값 · `cqi` 의 (확인 필요) → 확인 표시를 뗌 | CSS Conditional 5 <https://drafts.csswg.org/css-conditional-5/> "cqi — 1% of a query container’s inline size" · 같은 영역의 「Fluid Spacing」 | 고침 |
| `2-summary.md`:203 ~ 205 | 구조(제안) | 「어디서 틀리나 1」에 "최소 · 최대는 `rem` 이라 양 끝은 따라 커진다"를 넣는 안(잰 값 — 루트 20px 에서 `clamp(1rem, 3vw, 2.5rem)` 은 800px 에서 24px 그대로, 200px 에서는 20px) | Chrome 159 에서 잰 값 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 세 글자 단계의 구간(잰 값 — 제목 200 · 1200px, 본문 400 · 1200px, 캡션 533 ~ 534 · 1333 ~ 1334px 에서 멈춤) · 질문 1(22px) · 2(14px · 18px) · 3(`0.8rem + 1vw` — 320px 에서 16px, 1120px 에서 24px) · (3)의 `0.5rem + 2vw`(400px 16px · 1600px 40px) · 루트 20px 일 때 25px ~ 50px · 고정 12px 은 그대로 · 질문 4 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(브라우저 확대에서 CSS 기준 뷰포트 너비가 줄어드는 것 — 자동으로 확대를 걸 수 없어 재지 못했고 F94 의 글로 대조했다).

### responsive/06-fluid-spacing

본 것: `2-summary.md` 309줄 · `1-question.md` 166줄 · `3-answer.md` 246줄(721줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:177 | 이해 | 카드가 "120px 아래로 줄어야 할 상황"에 줄을 바꾼다 — 카드에 `padding` 이 있어 바깥 폭의 하한은 120px 이 아니다 → 한 줄 덧붙임(`min-width` 는 내용 폭의 하한 · 잰 줄 수) | Chrome 159 에서 잰 값(정답 코드 — 창 400 ~ 470px 에서 카드 2개 + 1개, 320px 이하에서 한 줄에 하나, 1000px 에서 한 줄. 470px 에서 내용 폭 419px 인데 120 × 3 + 간격 30px = 390px 보다 넓어도 줄이 바뀐다 — 카드의 좌우 `padding` 25px 씩이 더해진다) | 고침 |
| `2-summary.md`:149 | 이해 | 그림의 "(중간 지점이 없다)" → "(뛰는 지점이 없다)" — 아래 풀이의 말과 맞춤 | 같은 절의 "`clamp()` 는 모든 폭에서 값이 조금씩 바뀌므로 뛰는 지점이 없다" | 고침 |
| `2-summary.md`:272 · 308 | 사실 | 상자 자신의 폭에 맞출 때 "(확인 필요 — 이 항목의 범위 밖)" → 컨테이너 쿼리 단위 | CSS Conditional 5 "cqi — 1% of a query container’s inline size" | 고침 |
| `2-summary.md`:307 | 사실 | `100vw` 와 스크롤바의 (확인 필요) → 명세의 규칙과 잰 값 | 05 의 다섯째 줄과 같음 | 고침 |
| `2-summary.md`:309 | 사실 | 확대와 `vw` — "접근성 지침에서는 `rem` 을 섞으라고 권하는 글이 많다 (확인 필요)" → WCAG 의 F94 는 글자 크기의 것이고 여백은 그 기준의 대상이 아니다 | F94 의 제목 "Failure of Success Criterion 1.4.4 due to incorrect use of viewport units to resize text" | 고침 |
| `2-summary.md`:306 · 310 | 사실 | fluid typography · `clamp()` 의 지원 범위의 (확인 필요) → 확인 표시를 뗌 · 지원 판을 적음 | 호환 자료 `css/types/clamp.json`(Chrome 79 · Firefox 75 · Safari 13.1) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 여백 넷의 범위와 닿는 폭(잰 값 — `gap` 266 ~ 268px 에서 12px 를 벗어남, 나머지 셋 400 ~ 401px, 넷 다 1600px 에서 최대) · 스케일 셋이 320px 에서 최솟값(잰 값 — 321px 에서 8.01 · 16.015 · 24.025px) · 질문 1(12px) · 2(32px) · 3(26.2px) · `+` 양옆의 공백(`0.5rem+1.5vw` 를 넣은 선언은 버려진다 — 잰 값) · `var()` 로 꺼낸 자리에서 계산됨 · 질문 4 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### responsive/08-mobile-first-vs-desktop-first

본 것: `2-summary.md` 285줄 · `1-question.md` 150줄 · `3-answer.md` 303줄(738줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:281 | 사실 | 우아한 성능 저하가 "desktop-first 의 반대말 격" → 점진적 향상의 반대 방향이고 desktop-first 가 이쪽에 가깝다 | MDN 용어집 「Graceful degradation」 "build a modern website/application that will work in the newest browsers, but falls back to an experience that while not as good still delivers essential content and functionality in older browsers" · "Progressive enhancement is related but different — often seen as going in the opposite direction to graceful degradation." | 고침 |
| `2-summary.md`:282 | 낡음 | Tailwind 의 `md:` 가 "`min-width` 쿼리로 감싸진다고 알려져 있다 (확인 필요)" → 지금의 문서는 범위 표기로 적는다 | Tailwind 문서 저장소 `responsive-design.mdx` "unprefixed utilities (like `uppercase`) take effect on all screen sizes, while prefixed utilities (like `md:uppercase`) only take effect at the specified breakpoint _and above_." · 표의 `md` 48rem (768px) `@media (width >= 48rem) { ... }` | 고침 |
| `2-summary.md`:283 | 사실 | 소수 너비의 틈 "지적이 있다 (확인 필요)" → 명세가 적는 문제 | Media Queries 4 "it does not take into account the possibility of fractional viewport sizes which can occur as a result of non-integer pixel densities (e.g. on high-dpi displays or as a result of zooming/scaling). Any viewport widths that fall between 320px and 321px will result in none of the styles being applied." | 고침 |
| `2-summary.md`:284 | 사실 | 범위 표기의 (확인 필요 — 지원 범위도) → 지원 판을 적음 | Media Queries 4 "range context queries (which are not limited to “>=” and “<=” comparisons) offer a more appropriate solution" · 호환 자료 `css/at-rules/media.json` 의 `range_syntax`(Chrome 104 · Firefox 102[63 ~ 101 은 일부] · Safari 16.4) | 고침 |
| `2-summary.md`:285 | 사실 | `<link media>` 의 "알려져 있다 … 한다 (확인 필요)" → 잰 값 | Chrome 159 에서 잰 값(조건이 참인 파일 `VeryHigh`, `(min-width: 5000px)` · `print` 는 `VeryLow` 로 요청됨. 거짓인 파일을 1.5초 늦게 보내도 첫 그리기는 44ms) | 고침 |
| `2-summary.md`:225 · 234 | 낡음 | 모바일 트래픽 "50% 이상"의 (확인 필요) → 한 출처의 지금 수치를 적음 | StatCounter 「Desktop vs Mobile vs Tablet Market Share Worldwide - November 2026」 Mobile 60.92% · Desktop 37.5% · Tablet 1.58% <https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet> | 고침 |
| `1-question.md`:43 | 구조(제안) | 질문 7 의 "`max-width: 768px` 대신 `max-width: 767px` 을 쓰지 않았다면"은 부정이 겹쳐 읽기 어렵다 — "`max-width: 767px` 대신 `max-width: 768px` 을 썼다면"으로 바꾸는 안(뜻은 같아 고치지 않았다) | 불변식 2 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 두 예의 구간별 결과(잰 값 — 767px: `column`/간격 없음 · `column`/12px, 768px: `row` · `row`/12px, 1023px 같음, 1024px: `row`/24px 둘 다) · 경계값을 포함함(768px 에서 `(max-width: 768px)` 과 `(min-width: 768px)` 이 함께 참) · 순서를 뒤집으면 작은 기준의 값이 이김(잰 값 — 1024px 에서 8px) · `gap` 을 적지 않으면 `normal` · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0(소수 너비의 틈은 767.5px 폭의 `iframe` 으로는 `innerWidth` 가 768 로 잡혀 만들지 못했고, 뒤에 화면 배율을 바꿔 쟀다 — 아래 「묶음 11 을 출처와 다시 대조하며 바로잡은 것」).

### responsive/09-breakpoint-strategy

본 것: `2-summary.md` 249줄 · `1-question.md` 165줄 · `3-answer.md` 321줄(735줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:209 · 252 | 사실 | `@custom-media` 를 브라우저가 "그대로 읽는다고 기대하지 않는다(확인 필요)" · "지원은 아직 넓지 않아(확인 필요)" → 지원 상태를 적음 | Media Queries 5 <https://drafts.csswg.org/mediaqueries-5/> "A custom media query is defined with the @custom-media rule" · 호환 자료 `css/at-rules/custom-media.json`(chrome false · safari false · firefox 148 은 `layout.css.custom-media.enabled`) · Chrome 159 에서 잰 값(`@custom-media --md (min-width: 768px); @media (--md) { … }` — 창 900px 에서 안의 규칙이 적용되지 않음) | 고침 |
| `2-summary.md`:208 | 낡음 | Tailwind 기본값 "버전에 따라 다를 수 있다(확인 필요)" → 지금의 문서는 `rem` 으로 적는다 | Tailwind 문서 저장소 `responsive-design.mdx` 의 표 — `sm` 40rem (640px) · `md` 48rem (768px) · `lg` 64rem (1024px) · `xl` 80rem · `2xl` 96rem | 고침 |
| `2-summary.md`:254 | 사실 | `em` 브레이크포인트 "주장이 있다(확인 필요)" → 명세의 규칙과 잰 값 | Media Queries 4 "Relative length units in media queries are based on the initial value, which means that units are never based on results of declarations. For example, in HTML, the em unit is relative to the initial value of font-size, defined by the user agent or the user’s preferences, not any styling on the page." · Chrome 159 에서 잰 값(`html { font-size: 32px }` · 창 900px — `(min-width: 48em)` 참) | 고침 |
| `2-summary.md`:253 · 255 | 사실 | 컨테이너 쿼리 · `clamp()` 의 (확인 필요) → 확인 표시를 뗌 · 지원 판 | 호환 자료 `css/at-rules/container.json`(Chrome 105 · Firefox 110 · Safari 16) · CSS Conditional 5 | 고침 |
| `2-summary.md`:165 ~ 170 | 이해 | "값을 모아 두는 두 꼴"이라 적고 PostCSS 꼴 하나만 보임 → Sass 꼴을 더함(「동작 방식 (3)」의 `@media (min-width: $bp-md)` 와 같은 꼴) | 같은 글의 「동작 방식 (3)」 · 정답 코드의 `$bp-sm: 640px;` | 고침 |
| `2-summary.md`:198, `3-answer.md`:35 · 311 | 사실 | 마커와 구간 경계가 어긋난다는 줄의 "(코드에서 읽은 것 — 렌더 실측 아님)" · "(원본에 근거 없음 — 추론)" → 잰 값 | Chrome 159 에서 잰 값(정답 코드 — 구간 27.27 · 18.18 × 4 %, 마커의 가운데 0 · 24 · 40 · 56 · 72 · 88 %) | 고침 |
| `2-summary.md`:146 ~ 155 | 구조(제안) | Tailwind 표의 값 칸에 `rem` 값을 함께 적는 안(지금은 「구현 세부사항 대 언어 보장」에만 적었다 — 사용자가 기본 글꼴을 키우면 px 값이 달라진다) | 둘째 · 셋째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1 의 200px(잰 값 — `translateX(-50%)` 가 있으면 가운데, 없으면 왼쪽 끝이 200px) · 미디어 쿼리 조건에 `var()` 를 쓸 수 없음(CSS Values 5 "arbitrary substitution functions can be used in place of any part of any property’s value …; and are not valid in any other context." · 잰 값 — `@media (min-width: var(--bp))` 안의 규칙이 적용되지 않음) · `min-width` 가 경계값을 포함함 · 질문 2 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1("창을 줄여 가며 깨지는 지점을 잡으라"가 Ethan Marcotte 의 말인지 — 그의 2010년 글 「Responsive Web Design」에는 이 문장이 없고 "thinking content-out instead of canvas-in"이라는 말만 있다. 책은 열지 못했다).

### 묶음 11 을 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(명세 여섯 · Apple 문서 둘 · WCAG F94 · MDN 과 호환 자료 · Tailwind 문서 · StatCounter)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 에서 새로 쟀다. 인용한 대목과 잰 값은 모두 같았다. 틀린 사실은 없었고, 잘못 읽힐 두 줄과 재지 못했던 한 줄을 손봤다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `01-viewport-meta/2-summary.md`:296 | 이해 | 가로에서 너비를 "`device-height` 로 잡는다" → 이 문서의 `device-height` 는 세로로 들었을 때의 높이(긴 쪽)임을 덧붙임. 지금의 뜻으로 읽으면 가로에서 짧은 쪽에 맞춘다는 말이 된다 | Apple 「Configuring the Viewport」 "Use device-width for the width of the device and device-height for the height in portrait orientation." · 모바일 흉내 844 × 390 에서 `initial-scale=1` 만 적으면 `innerWidth` 844 | 고침 |
| `01-viewport-meta/2-summary.md`:149 | 이해 | "늘 980px 로" → "기기와 상관없이 980px 쯤으로" — 같은 글 248 · 297줄의 "브라우저마다 다를 수 있다"와 맞춤 | CSS Viewport 1 "typically 980-1024px" | 고침 |
| `08-mobile-first-vs-desktop-first/2-summary.md`:283 | 사실 | 소수 너비의 틈 — 명세의 글에 잰 값을 덧붙임 | 창 너비를 1px 씩 바꿔 잼 — 배율 1.1 의 767.27px · 1.25 의 767.2px · 1.75 의 767.43px 에서 `(max-width: 767px)` 과 `(min-width: 768px)` 이 모두 거짓이고 `(width < 768px)` 은 참. 배율 1.5 에서는 소수 너비가 나오지 않아 틈도 없음 | 고침 |

### 묶음 11 의 합계와 다음 묶음에 알릴 것

다섯 주제 3,608줄. 고침 — 사실 23 · 질문정답 0 · 낡음 4 · 이해 3 · 문장 0. 구조 제안 4. 확인하지 못함 3. 퀴즈 질문의 글은 고치지 않았다.

- **이 묶음의 글은 계산과 질문의 답이 모두 맞았다** — 틀린 곳은 거의 「더 들어가면」과 「구현 세부사항 대 언어 보장」의 (확인 필요) 줄이었다. 그 줄은 "알려져 있다 · 지적이 있다"로 흐려 적혀 있어, 출처를 열면 명세의 규칙이거나 지금의 판 번호로 바뀐다.
- **`clamp()` · `vw` · 미디어 쿼리의 글은 창 폭을 바꿔 가며 계산값을 재면 한꺼번에 대조된다** — 경계의 바로 아래 · 위 1px 를 함께 잰다.
- **모바일의 동작은 Chrome 의 모바일 흉내로 잴 수 있다**(메타 태그가 없을 때의 980px · `width=` 값) — 데스크톱 창은 viewport 메타 태그를 따르지 않으므로 흉내를 켜지 않으면 아무것도 달라지지 않는다.
- **프레임워크의 기본값은 판에 따라 꼴이 바뀐다** — Tailwind 4 는 브레이크포인트를 `rem` 과 범위 표기(`width >= 48rem`)로 적는다. responsive 의 남은 주제에도 Tailwind 를 든 줄이 있으면 같은 문서로 대조한다.

## 묶음 12 (responsive 10 · 11 · 12 · 13 · 14) — 기준 `2f2963844`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 · sync 테스트 35 · 생성 문서 `--check` 통과.

글의 예제는 "실행하지 않음"이라 밝힌 것이라 글의 실행 기록(「예상」 머리의 "실행하지 않음" · 「실행 검증」 표)은 손대지 않았다. 고친 문장과 질문의 답을 확인하려고 작은 페이지와 정답 코드를 Chrome 159 에서 열어 쟀다 — 요소의 크기(`getBoundingClientRect`) · 계산값 · `CSS.supports` · 접근성 트리. 아래 표의 "Chrome 159 에서 잰 값"이 그것이다. 모바일의 주소창은 Chrome 의 모바일 흉내에 없어(흉내에서 `100vh` · `100svh` · `100dvh` 가 모두 같다) 13 의 주소창 동작은 재지 못하고 명세의 글로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

다섯 주제에 공통인 출처: CSS Grid 2 <https://drafts.csswg.org/css-grid-2/> · CSS Flexbox 1 <https://drafts.csswg.org/css-flexbox-1/> · CSS Box Sizing 4 <https://drafts.csswg.org/css-sizing-4/> · CSS Values and Units 4 <https://drafts.csswg.org/css-values-4/> · MDN 호환 자료 `mdn/browser-compat-data`.

### responsive/10-responsive-grid

본 것: `2-summary.md` 243줄 · `1-question.md` 131줄 · `3-answer.md` 249줄(623줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:164 · 200, `3-answer.md`:59 | 사실 | "반복 횟수는 각 열을 최소값으로 쳐서 센다" · "CSS Grid 명세(원본에 근거 없음 — 추론)" → 최대값이 `1fr` 일 때의 규칙임을 적고 명세의 규칙을 옮김 | Grid 2 「Repeat-to-fill」 "the number of repetitions is the largest possible positive integer that does not cause the grid to overflow the content box of its grid container taking gap into account; if any number of repetitions would overflow, then 1 repetition." · "each track is treated as its max track sizing function if that is definite or else its min track sizing function if that is definite." · Chrome 159 에서 잰 값(400px · `gap` 8px — `minmax(80px, 1fr)` 4열, `minmax(80px, 200px)` 1열(200px), `minmax(80px, 120px)` 3열. 431px 는 4열, 432px 는 5열) | 고침 |
| `2-summary.md`:109 | 사실 | 데모의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | Chrome 159 에서 잰 값(안쪽 너비 984px · 아이템 둘 — `auto-fill` 은 열 11개에 82.17px 쯤, `auto-fit` 은 488px 둘과 0px 아홉) | 고침 |
| `2-summary.md`:201 | 사실 | `min()` 의 브라우저 범위 "원본에 없음 (확인 필요)" → 지원 판 | 호환 자료 `css/types/min.json`(Chrome 79 · Firefox 75 · Safari 11.1) · Chrome 159 `CSS.supports('grid-template-columns', 'repeat(auto-fit, minmax(min(150px, 100%), 1fr))')` 참 | 고침 |
| `2-summary.md`:241 | 사실 | `repeat(auto-fill, 1fr)` 가 무효 "라고 알려져 있다 (확인 필요)" → 문법의 규칙으로 적음(`auto` 만 적은 것도 무효) | Grid 2 `<auto-repeat> = repeat( [ auto-fill \| auto-fit ] , [ <line-names>? <fixed-size> ]+ <line-names>? )` · `<fixed-size> = <fixed-breadth> \| minmax( <fixed-breadth> , <track-breadth> ) \| minmax( <inflexible-breadth> , <fixed-breadth> )` · Chrome 159 `CSS.supports`(`repeat(auto-fill, 1fr)` · `repeat(auto-fill, auto)` · `repeat(auto-fill, minmax(1fr, 2fr))` 거짓, `minmax(auto, 100px)` · `minmax(100px, auto)` 참) | 고침 |
| `2-summary.md`:242 | 사실 | 자동 반복은 하나만 "알려져 있다 (확인 필요)" → 확인 표시를 떼고 곁의 트랙도 길이가 정해져야 함을 덧붙임 | Grid 2 `<auto-track-list> = [ <line-names>? [ <fixed-size> \| <fixed-repeat> ] ]* <line-names>? <auto-repeat> [ <line-names>? [ <fixed-size> \| <fixed-repeat> ] ]* <line-names>?` · Chrome 159 `CSS.supports`(자동 반복 둘 거짓 · `1fr repeat(auto-fill, 100px)` 거짓 · `200px repeat(auto-fill, 100px) 50px` 참) | 고침 |
| `2-summary.md`:243 | 이해 | "컨테이너 너비 대신 컨테이너 쿼리로"(이 방식도 컨테이너 너비를 본다 — 무엇의 대신인지 맞지 않음) → "열 개수 말고 다른 스타일도 상자 크기에 따라 바꾸려면" · 지원 판 | 호환 자료 `css/at-rules/container.json`(Chrome 105 · Firefox 110 · Safari 16) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1(4열 · 94px) · 2(128px · 계산값 `128px 128px 128px 0px`) · 3(둘 다 94px 4열 세 줄) · 6(80px 열이 60px 상자를 20px 넘침 · `min(80px, 100%)` 는 60px) · 접힌 트랙의 틈(Grid 2 "A collapsed grid track is treated as having a fixed track sizing function of 0px, and the gutters on either side of it … collapse.") · 빈 트랙의 뜻("An empty track is one with no in-flow grid items placed into or spanning across it.") · 질문 4 · 5 · 7 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### responsive/11-responsive-flexbox

본 것: `2-summary.md` 313줄 · `1-question.md` 170줄 · `3-answer.md` 283줄(766줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:64 | 사실 | 줄에 담는 기준이 basis 인 조건 "(`min-width` · `max-width` 가 없을 때)" → `padding` 이 없고 내용이 basis 보다 좁을 때까지 넣음 | Flexbox 1 「9.3 Main Size Determination」 "collect consecutive items one by one until the first time that the next collected item would not fit into the flex container’s inner main size … For this step, the size of a flex item is its outer hypothetical main size." · Chrome 159 에서 잰 값(아래 두 줄) | 고침 |
| `2-summary.md`:309 | 사실 | `padding` 이 basis 밖에 더해진다는 줄의 (확인 필요) → 잰 값 | Flexbox 1 "flex-basis determines the size of the content box, unless otherwise specified such as by box-sizing" · Chrome 159 에서 잰 값(`padding: 16px` 인 150px · 250px 아이템 — 컨테이너 472px 에서 한 줄(182 · 282px), 471px 에서 두 줄. `box-sizing: border-box` 면 408px 에서 한 줄) | 고침 |
| `2-summary.md`:310 | 사실 | 자동 최소 크기의 (확인 필요) → 잰 값 · 줄을 나눌 때도 쓰임을 덧붙임 | Flexbox 1 「4.5 Automatic Minimum Size of Flex Items」 "the used value of a main axis automatic minimum size on a flex item whose computed overflow value is non-scrollable is its content-based minimum size" · Chrome 159 에서 잰 값(120px 컨테이너 · 272px 한 단어 — 아이템 272px, `min-width: 0` 이면 120px. 300px 컨테이너에 그 아이템과 basis 100px 아이템을 넣으면 두 줄) | 고침 |
| `2-summary.md`:311 | 사실 | `flex: 1` 의 basis 가 `0%` "(확인 필요)" → 명세의 값과 Chrome 의 계산값을 가름 · 비율이 그대로인 조건 | Flexbox 1 "When omitted from the flex shorthand, its specified value is 0." · Chrome 159 에서 잰 값(계산값 `1 1 0%`. 600px 에서 `flex: 1` · `flex: 2` 는 200 · 400px, 첫 아이템에 좌우 `padding` 30px 를 주면 240 · 360px) | 고침 |
| `2-summary.md`:265 | 사실 | flex 의 `gap` "지원 시점이 달랐다 (확인 필요)" → 지원 판 | 호환 자료 `css/properties/gap.json` 의 `flex_context`(Chrome 84 · Firefox 63 · Safari 14.1) | 고침 |
| `2-summary.md`:266 | 사실 | 소수 너비의 반올림 "(확인 필요)" → 잰 값 | Chrome 159 에서 잰 값(330px 의 카드 셋 — 104.65625 · 104.671875 · 104.671875px) | 고침 |
| `2-summary.md`:182 | 사실 | 데모의 "창이 약 408px 보다 좁으면 … (렌더 실측 아님)" → 기준은 창이 아니라 컨테이너 · 잰 값 | Chrome 159 에서 잰 값(컨테이너 408px 한 줄 150 · 250px, 407px 두 줄 407px 씩) | 고침 |
| `2-summary.md`:194 | 사실 | 카드 데모의 "(렌더 실측 아님)" → 잰 값 | Chrome 159 에서 잰 값(330px — 104.67px 쯤 셋 · 330px 하나) | 고침 |
| `2-summary.md`:312 | 사실 | 외톨이를 피하려면 Grid "쓰는 경우가 많다 (확인 필요)" → 그리드에서는 마지막 줄도 같은 열 너비임을 적음 | Chrome 159 에서 잰 값(responsive 10 의 질문 3 — 아이템 10개의 마지막 줄 둘도 94px) | 고침 |
| `2-summary.md`:313 | 사실 | `align-content` 의 (확인 필요) → 확인 표시를 떼고 한 줄 컨테이너에서는 효과가 없음을 덧붙임 | CSS Box Alignment 3 <https://drafts.csswg.org/css-align-3/> 「5.1.3 Flex Containers」 "For align-content, the flex lines. Note, this only has an effect on multi-line flex containers." · Chrome 159 에서 잰 값(높이 200px · `align-content: center` — `nowrap` 은 아이템이 맨 위, `wrap` 은 90px 아래) | 고침 |
| `2-summary.md`:42 ~ 66 | 구조(제안) | 「동작 방식 (1)」에 "원본 데모의 아이템은 `padding: 16px` 라 경계가 408px 이 아니라 472px 이다"를 한 줄 넣는 안(질문은 "padding 없음"이라 밝혔지만 정리 글의 수는 모두 `padding` 없는 값이고, 정답 코드를 열어 재면 다르다) | 둘째 줄과 같음 | 제안 |

문장 다듬기: 1줄 — `2-summary.md`:46 "줄이도록 하지 않고 다음 줄로" → "아이템을 줄이지 않고 다음 줄로".

맞다고 확인한 것(고치지 않음): 질문 1(214 · 378px) · 2(두 줄 380px 씩) · 3(셋과 하나 · 330px) · 5(200px 컨테이너의 `flex: 2 1 250px` 는 200px, `flex-shrink: 0` 이나 `min-width: 250px` 면 250px 로 넘침) · 6(`nowrap` 380px — 139.5 · 232.5px) · `flex-grow: 0` 이면 넷 다 100px · `margin-right` 로 띄우면 316px 에 셋이 들어가지 않음(`gap` 은 들어감) · `flex: 1 1 0` 과 `2 1 0` 은 200 · 400px · 질문 4 · 7 · 8 의 답.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### responsive/12-responsive--aspect-ratio

본 것: `2-summary.md` 249줄 · `1-question.md` 136줄 · `3-answer.md` 264줄(649줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:94 ~ 96 · 162 ~ 163 · 193, `3-answer.md`:70 | 사실 | "제약이 높이를 자르면 폭은 그대로라 비율이 깨진다"를 모든 박스의 일처럼 적음 → 폭을 직접 정한 박스의 일이고, 폭이 `auto` 면 상한이 폭으로 옮겨져 비율이 지켜짐을 적음 | Box Sizing 4 「4.4 Min/Max Size Transfers」 "any definite maximum size is converted and transferred from the origin to destination. … Note: Thus, any definite sizes are completely unaffected by a transferred constraint" · Chrome 159 에서 잰 값(16 / 9 · `max-height: 150px` — `width: 400px` 400 × 150, `width: 100%` 600 × 150, `flex: 1` 800 × 150, 폭 `auto` 인 블록 266.66 × 150(부모 600px), 그리드 칸 266.66 × 150(칸 400px). `min-height: 400px` 에 폭 `auto` 면 711.11 × 400(부모 600px)) | 고침 |
| `2-summary.md`:135 · 143 · 250 | 사실 | 데모의 "같은 폭의 두 칸 … (렌더 실측 아님)" — 적힌 코드로는 왼쪽 박스가 273.77 × 153.98px 로 늘어나 열을 넓힌다 → 예의 `.wrap` 에 `align-items: start` 를 넣고 잰 값을 적음 · 「더 들어가면」에 그 동작을 한 줄 | Chrome 159 에서 잰 값(320px · `1fr 1fr` · 16 / 9 와 1 — 고치기 전 273.77 × 153.98 과 154 × 154(계산값 `273.766px 154px`), `align-items: start` · `minmax(0, 1fr)` · `repeat(auto-fit, minmax(120px, 1fr))` · `overflow: hidden` 에서는 154 × 86.63 과 154 × 154). 원본 예제는 `minmax(120px, 1fr)` 과 `overflow: hidden` 이라 늘어나지 않는다 | 고침 |
| `2-summary.md`:195 | 사실 | 지원 "구체 버전은 (확인 필요)" → 지원 판 | 호환 자료 `css/properties/aspect-ratio.json`(Chrome 88 · Firefox 89 · Safari 15) | 고침 |
| `2-summary.md`:245 | 사실 | 내용이 크면 늘어난다 "(확인 필요)" → 규칙과 잰 값 · 원본 예제는 `overflow: hidden` 이라 해당 없음 | Box Sizing 4 「4.3 Automatic Content-based Minimum Sizes」 "the automatic minimum size in the ratio-dependent axis of a box with a preferred aspect ratio that is neither a replaced element, nor a scroll container in that axis, is its min-content size capped by its maximum size." · Chrome 159 에서 잰 값(100 × 250 · `overflow: hidden` 100 × 100 · `min-height: 0` 100 × 100) | 고침 |
| `2-summary.md`:246 | 사실 | `auto 16 / 9` 의 (확인 필요) → 잰 값 | Box Sizing 4 "the preferred aspect ratio is the specified ratio of width / height unless it is a replaced element with a natural aspect ratio, in which case that aspect ratio is used instead." · Chrome 159 에서 잰 값(2:1 그림 · 폭 100px — `auto 16 / 9` 100 × 50, `16 / 9` 100 × 56.25) | 고침 |
| `2-summary.md`:247 | 사실 | `img` 의 `width` · `height` 속성 "알려져 있다 (확인 필요)" → HTML 표준의 규칙 | HTML 표준 「15.4.3 Attributes for embedded content and images」 "the user agent is expected to use the parsed dimensions as a presentational hint for the 'aspect-ratio' property of the form auto w / h." · Chrome 159(계산값 `auto 400 / 300`, 그림이 없어도 폭 100px 에 높이 75px) | 고침 |
| `2-summary.md`:248 | 사실 | 소수 px 의 반올림 "(확인 필요)" → Chrome 의 잰 값(다른 엔진은 재지 않았다고 적음) | Chrome 159 에서 잰 값(폭 100px — `7 / 3` 42.84375px, `3` 33.328125px) | 고침 |
| `3-answer.md`:44 | 사실 | 퍼센트 패딩이 폭 기준 "(원본에 근거 없음 — 추론)" → 명세의 규칙 | CSS Box 4 <https://drafts.csswg.org/css-box-4/> `padding` "Percentages: refer to logical width of containing block" · Chrome 159 에서 잰 값(부모 320px — `padding-top: 56.25%` 180px, `75%` 240px. 자기 폭이 160px 여도 180px) | 고침 |
| `3-answer.md`:51 | 사실 | 둘 다 정하면 비율이 영향 없음 "(원본에 근거 없음 — 추론)" → 잰 값 | Chrome 159 에서 잰 값(`width: 300px; height: 100px; aspect-ratio: 1` — 300 × 100) | 고침 |
| `3-answer.md`:71 · 256 | 사실 | "(원본에 근거 없음 — 추론)" · "(렌더 실측 아님)" → 잰 값 | Chrome 159 에서 잰 값(`width: 400px; max-width: 200px` 16 / 9 — 200 × 112.5. 정답 코드 — 창 300 · 420 · 700 · 1000px 에서 네 박스의 폭 ÷ 높이 1.778 · 1.333 · 1 · 2.33) | 고침 |
| `2-summary.md`:158 | 구조(제안) | 「어디서 틀리나 1」의 제목 "`max-height` · `min-height` 같은 제약을 함께 걸면 비율이 깨진다"를 "폭을 정한 박스에 … 걸면"으로 좁히는 안(본문은 고쳤고 제목은 그대로 두었다) | 첫 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1(180px) · 2(400 × 150 — 질문의 박스는 `width: 400px` 를 직접 정했다) · 3(높이만 정한 블록 `div` 의 폭 120px) · `aspect-ratio: 16:9` 는 버려짐(계산값 `auto`) · 숫자 하나는 `1 / 1`(Values 4 "The second <number> is optional, defaulting to 1.") · 안쪽 `height: 100%` 가 비율이 정한 높이를 따름(180px) · 질문 4 ~ 8 의 답.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0(`1fr` 열에서 낮은 비율 박스가 늘어나는 것은 Chrome 159 에서만 쟀다 — 글에도 Chrome 의 값이라고 적었다).

### responsive/13-viewport-units-fullscreen

본 것: `2-summary.md` 268줄 · `1-question.md` 168줄 · `3-answer.md` 384줄(820줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:209, `3-answer.md`:75 | 사실 | "뱃지는 … 폰 모형 아래쪽에서 `overflow: hidden` 으로 잘린다" → 잘리는 것은 콘텐츠 상자의 아래 20px 이고 뱃지는 다 보인다 | Chrome 159 에서 잰 값(정답 코드 — 보이는 영역 32 ~ 172px, 콘텐츠 32 ~ 192px, 뱃지 106.5 ~ 140.5px, 주소창 모형 11 ~ 32px) | 고침 |
| `2-summary.md`:217 · 263 | 사실 | `100vh` 가 주소창을 빼지 않는 것이 "브라우저 구현 … 다를 수 있다 (확인 필요)" · "`100lvh` 와 같다고 알려져 있다 (확인 필요)" → 명세가 `vh` 를 큰 뷰포트 기준으로 정함 | Values 4 「6.1.2.1」 "The large viewport-percentage units (lv*) and default viewport-percentage units (v*) are defined with respect to the large viewport size: the viewport sized assuming any UA interfaces that are dynamically expanded and retracted to be retracted." · Chrome 159 에서 잰 값(높이 700px 창 — `100vh` · `100svh` · `100lvh` · `100dvh` 모두 700px) | 고침 |
| `2-summary.md`:218 · 230 | 사실 | 세 기준 "(확인 필요)" · `svh` 가 넘치지 않음 "정의에서 추론" → 명세의 글 | Values 4 "The small viewport-percentage units (sv*) are defined with respect to the small viewport size: … to be expanded." · "An element that is sized as height: 100svh, for example, will fill the screen perfectly, without any of its content being obscured, when all the dynamic UI elements of the UA are shown." · "The dynamic viewport-percentage units (dv*) are defined with respect to the dynamic viewport size" | 고침 |
| `2-summary.md`:221 | 사실 | 구형 브라우저의 범위 "원본에 없다 (확인 필요)" → 지원 판 | 호환 자료 `css/types/length.json` 의 `viewport_percentage_units_dynamic` · `_small` · `_large`(Chrome 108 · Firefox 101 · Safari 15.4) | 고침 |
| `2-summary.md`:264 | 사실 | `dvh` 의 흔들림 "(확인 필요)" → 명세의 글 | Values 4 "The sizes of the dynamic viewport-percentage units are not stable even while the viewport itself is unchanged. Using these units can cause content to resize e.g. while the user scrolls the page. Depending on usage, this can be disturbing to the user and/or costly in terms of performance." | 고침 |
| `2-summary.md`:265 | 사실 | 화면 키보드 "브라우저마다 다를 수 있다 (확인 필요)" → 기본은 값을 바꾸지 않고 메타 태그의 값으로 바꿀 수 있음 | Values 4 "UAs may have some dynamically-shown interfaces that intentionally overlay content and do not cause any shifts in layout — and therefore have no effect on any of the viewport-percentage lengths. (Typically on-screen keyboards will fit into this category.)" · CSS Viewport 1 「3.4 interactive-widget」 "resizes-content — Interactive UI widgets MUST resize the initial viewport by the interactive widget." · "If no value, or an invalid value, is set for interactive-widget, the behavior implied by resizes-visual is used as the default." | 고침 |
| `2-summary.md`:266 | 사실 | `@supports` 의 (확인 필요) → 잰 값 | Chrome 159 `CSS.supports('height', '100dvh')` 참 | 고침 |
| `2-summary.md`:268 | 사실 | `svmin` · `dvmax` 의 (확인 필요) → 여섯 단위마다 세 짝이 있음 | Values 4 「6.1.2.2」의 단위 목록(`svw` `lvw` `dvw` · `svh` … · `svi` · `svb` · `svmin` · `svmax` …) · Chrome 159 `CSS.supports`(`1svmin` · `1dvmax` · `1dvi` · `1lvb` 참) | 고침 |
| `2-summary.md`:210 ~ 211, `3-answer.md`:376 | 사실 | 되풀이 규칙 · 쓸모없는 `position: relative` 의 "(원본에 근거 없음 — 추론)" → 잰 값 | Chrome 159 에서 잰 값(두 선언을 지워도 폰 모형 · 보이는 영역 · 콘텐츠 · 뱃지의 자리와 크기가 같다. `.vu-viewport` 아래에 `position` 이 `static` 이 아닌 요소는 0개) | 고침 |
| `2-summary.md`:71 ~ 88 | 구조(제안) | 「동작 방식 (2)」에 "`vh` 는 `lvh` 와 같은 기준이다"를 한 줄 넣는 안(지금은 「구현 세부사항 대 언어 보장」과 「더 들어가면」에만 있다 — 질문 3 · 4 를 잇는 다리가 된다) | 둘째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1(나중 선언 — Chrome 159 에서 `height: 100dvh; height: 100vh` 의 `style.height` 는 `100vh`) · 2(모르는 단위의 선언은 버려짐 — `height: 100vh; height: 100xyz` 는 `100vh` 로 남고, `height: 100xyz` 만 적으면 높이가 지정되지 않은 것과 같다) · 3(Chrome 의 글 「The large, small, and dynamic viewport units」 "When the dynamic toolbars are retracted, the dynamic viewport is equal to the size of the large viewport.") · 캐스케이드의 차례(CSS Cascading 5 "The last declaration in document order wins.") · 질문 4 ~ 8 의 답.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(새 단위 전에 JS 로 `window.innerHeight` 를 읽어 `--vh` 에 넣는 우회법을 "많이 썼다"는 줄 — 1차 출처를 찾지 못해 (확인 필요)를 그대로 두었다. 모바일 주소창이 있는 기기에서의 값도 재지 못했다).

### responsive/14-responsive-table

본 것: `2-summary.md` 365줄 · `1-question.md` 185줄 · `3-answer.md` 431줄(981줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:101 ~ 102 · 117 · 224 ~ 230 | 사실 | 힌트 층을 스크롤 래퍼 자신에 붙인 예(`.table-wrap { overflow-x: auto; position: relative; }` · `.table-wrap::after`) — 층이 내용과 함께 밀린다 → 스크롤하지 않는 바깥 상자(`.table-hint`)에 붙이는 꼴로 고치고 까닭을 한 줄 | Chrome 159 에서 잰 값(260px 래퍼 · 400px 표 — 래퍼에 붙인 층은 처음 236 ~ 260px, 100px 민 뒤 136 ~ 160px. 바깥 상자에 붙인 층은 민 뒤에도 236 ~ 260px) | 고침 |
| `2-summary.md`:212 ~ 213 | 사실 | "한쪽만 숨기면 남은 쪽이 칸 하나를 덜 갖게 되어 헤더와 값이 한 칸씩 어긋난다"(덜 갖는 쪽이 뒤바뀌었고, 마지막 열이면 어긋나지 않는다) → 가운데 열과 마지막 열을 가름 | Chrome 159 에서 잰 값(다섯 열 — 다섯째 `th` 만 숨기면 앞 네 열의 헤더와 값은 왼쪽 자리가 같고(0 · 52 · 104 · 142px) 이메일 값만 헤더 없이 남는다. 셋째 `th` 만 숨기면 「입사일」 헤더가 「개발」 위(104px)로 온다) | 고침 |
| `3-answer.md`:58 ~ 59 | 질문정답 | 질문 6 은 "다섯째 열"(이 표의 마지막 열)을 묻는데 정답은 "숨긴 열 뒤쪽의 값은 엉뚱한 헤더 아래에 놓이거나"로 가운데 열의 일을 답함 → 이 표에서 일어나는 일(앞 네 열은 맞고 이메일 값이 헤더 없이 남음)과 가운데 열일 때를 가름 | 둘째 줄과 같음 | 고침 |
| `2-summary.md`:278 | 사실 | 「테이블에 `overflow-x` 를 준다」에 까닭이 없음 → 테이블의 `overflow: auto` 는 무시됨을 한 줄 | CSS Tables 3 <https://drafts.csswg.org/css-tables-3/> "The overflow property on the table-root and table-wrapper box, when its value is not either visible, clip or hidden, is ignored and treated as if its value was visible." · Chrome 159 에서 잰 값(`overflow-x: auto` 를 준 `table` 의 계산값 `visible`) | 고침 |
| `2-summary.md`:312 | 사실 | 스크롤바가 늘 보이는지 "(확인 필요)" → 명세가 브라우저의 몫으로 둠 · 겹쳐 그리는 스크롤바의 풀이 | CSS Overflow 3 <https://drafts.csswg.org/css-overflow-3/> "Scrollbars which by default are placed over the content box and do not cause scrollbar gutters to be created are called overlay scrollbars. … Their appearance and size may vary based on whether and how the user is interacting with them." · "Whether classic scrollbars or overlay scrollbars are used … is UA defined." | 고침 |
| `2-summary.md`:313 | 낡음 | `-webkit-overflow-scrolling` "최신 iOS 에서는 … 효과가 없다는 말이 있다 (확인 필요)" → iOS 13 의 Safari 부터 | Apple 「Safari 13 Release Notes」 "Added support for one-finger accelerated scrolling to all frames and overflow:scroll elements eliminating the need to set -webkit-overflow-scrolling: touch." | 고침 |
| `2-summary.md`:315 | 사실 | `attr()` 의 빈 문자열 "(확인 필요)" → 명세의 규칙 | Values 5 <https://drafts.csswg.org/css-values-5/> "If the <attr-type> argument is omitted, the fallback defaults to the empty string if omitted" · Chrome 159 에서 잰 값(`data-label` 이 없는 `td` 의 `::before` 계산값 `""`) | 고침 |
| `2-summary.md`:361 | 사실 | `display: block` 과 표의 의미 "(확인 필요)" → Chrome 의 잰 값을 덧붙임(다른 브라우저는 재지 못해 확인 표시를 남김) | Chrome 159 의 접근성 트리(`table, thead, tbody, th, td, tr { display: block }` 뒤에도 table · rowgroup · row · columnheader · cell) | 고침 |
| `2-summary.md`:362 | 사실 | 「시각적 숨김」의 (확인 필요) → 잰 값 | Chrome 159 의 접근성 트리(`thead { display: none }` 이면 columnheader 가 없고, 1px 상자로 자르면 columnheader 「이름」 · 「직급」이 남는다) | 고침 |
| `2-summary.md`:363 | 사실 | `background-attachment: local` 의 (확인 필요) → 값의 뜻을 덧붙이고 확인 표시를 뗌 | CSS Backgrounds 3 <https://drafts.csswg.org/css-backgrounds-3/> "this property specifies whether they are fixed with regard to the viewport (fixed) or scroll along with the box (scroll) or its contents (local)." | 고침 |
| `2-summary.md`:364 · 365 | 사실 | 첫 열 고정 · 컨테이너 쿼리의 (확인 필요) → 잰 값 · 지원 판 | Chrome 159 에서 잰 값(200px 래퍼를 150px 밀어도 `position: sticky; left: 0` 인 첫 칸의 왼쪽은 0px) · 호환 자료 `css/at-rules/container.json` | 고침 |
| `2-summary.md`:92 | 사실 | 데모의 "(렌더 실측 아님)" → 잰 값 | Chrome 159 에서 잰 값(상자 260px · 표 400px) | 고침 |
| `3-answer.md`:55 | 구조(제안) | 정답 6 의 제목 "헤더와 값이 한 칸씩 어긋난다"를 "헤더 줄이 한 칸 모자라 이메일 값이 헤더 없이 남는다"로 바꾸는 안(제목은 그대로 두고 본문만 고쳤다) | 둘째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1(표 400px · 래퍼 안에서만 넘침 — 문서의 `scrollWidth` 는 그대로) · 2(800px · 넘침 없음) · 3(375px 에서 첫 칸의 `::before` 는 굵은 「이름」, 둘째 칸은 빈 문자열. 1000px 에서는 규칙이 꺼짐) · 8(`th` 가 블록으로 위에서 아래로 쌓임) · 줄어들 수 있는 표는 래퍼에 맞춰 줄바꿈됨(두 열 표가 150px 로) · `pointer-events: none` 이면 층 아래의 링크가 눌림 · 질문 4 · 5 · 7 · 9 의 답.

갈래별 수: 사실 10 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(`display: block` 뒤 표의 의미가 Chrome 밖의 브라우저 · 스크린리더에서 어떻게 되는지).

### 묶음 12 를 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(명세 열하나 · HTML 표준 · 호환 자료 다섯 · Safari 13 릴리스 노트)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 에서 새로 쟀다(크기와 `CSS.supports` 는 Firefox 162 에서도 쟀다). 인용한 대목과 새로 잰 Chrome 의 값은 모두 같았다. 넓게 적힌 두 줄과, 고친 글과 어긋난 채 남아 있던 실습의 한 줄을 손봤다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `12-responsive--aspect-ratio/2-summary.md`:163 | 사실 | "폭이 `auto` 인 박스는 비율을 지키지만" → 블록 박스와 그리드 아이템으로 좁히고, `flex-direction: column` 에서 늘어난 아이템은 브라우저마다 다름을 덧붙임 | 잰 값(600px 컨테이너 · 16 / 9 · `max-height: 150px` · 폭 `auto` — Chrome 159 600 × 150, Firefox 162 266.67 × 150) | 고침 |
| `10-responsive-grid/2-summary.md`:242 | 이해 | 자동 반복 곁의 트랙이 "길이가 정해진 것이어야" → "최소나 최대 가운데 한쪽이 정해진 길이여야"(앞 문장대로면 `minmax(100px, 1fr)` 도 안 되는 것으로 읽힌다) | Grid 2 `<fixed-size>` 의 `minmax( <fixed-breadth> , <track-breadth> )` · Chrome 159 와 Firefox 162 의 `CSS.supports`(`minmax(100px, 1fr) repeat(auto-fill, 100px)` 참) | 고침 |
| `13-viewport-units-fullscreen/1-question.md`:162 | 질문정답 | 실습의 확인 방법 "경고 뱃지 쪽이 덜 보이고" → "라벨과 경고 뱃지가 보이는 영역의 한가운데보다 조금 아래로 치우치고"(뱃지는 잘리지 않아, 적힌 대로는 확인할 수 없다. 퀴즈 질문은 그대로) | 정답 코드를 Chrome 159 와 Firefox 162 에서 잰 값(보이는 영역의 위 끝에서 — 영역 0 ~ 140px, 콘텐츠 0 ~ 160px, 뱃지 74.5 ~ 108.5px) | 고침 |

### 묶음 12 의 합계와 다음 묶음에 알릴 것

다섯 주제 3,839줄. 고침 — 사실 44 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 1. 구조 제안 4. 확인하지 못함 2. 퀴즈 질문의 글은 고치지 않았다.

- **글이 직접 쓴 예(```` ```html demo ```` · "직접 쓴 것이다")는 돌려 본다** — 이 묶음의 큰 고침 둘이 여기서 나왔다. 12 의 `1fr 1fr` 데모는 적힌 대로면 16 / 9 박스가 줄 높이만큼 늘어났고, 14 의 힌트 층은 스크롤 래퍼에 붙어 내용과 함께 밀렸다. 원본 예제(정답 코드)는 둘 다 문제가 없었다.
- **"늘 ~ 다"로 적힌 규칙은 폭이 `auto` 일 때와 직접 정했을 때를 나눠 잰다** — `aspect-ratio` 와 `max-height` 는 폭이 `auto` 면 비율이 지켜지고 폭이 바뀐다.
- **질문의 "몇째 열" 같은 자리는 예제의 표에서 세어 본다** — 14 의 질문 6 은 마지막 열이라 정답의 "한 칸씩 어긋난다"가 일어나지 않았다.
- **모바일 주소창의 동작은 이 PC 에서 잴 수 없다**(Chrome 의 모바일 흉내에는 접히는 주소창이 없다) — 명세의 글로 대조한다. responsive 15(print) 는 `page.emulateMedia({ media: 'print' })` 와 PDF 내보내기로 잴 수 있다.
- headless Chrome 은 겹쳐 그리는 스크롤바를 써서 스크롤바의 폭이 0 으로 잡힌다 — 스크롤바가 자리를 차지하는 값은 이 설정으로는 재지 못한다.

## 묶음 13 (responsive 15 · selectors 35 · 36 · 37 · 38) — 기준 `d2788ddb1`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

어떻게: 명세(CSSWG 편집자 초안 — Selectors 4 · 5, Fragmentation 4, Paged Media 3, Color Adjustment 1, Cascading 5, Backgrounds 3, Conditional 4, Media Queries 4 · W3C 에 실린 Selectors 4 의 2022-11-11 판과 2026-01-22 판 · HTML 표준의 미디어 요소와 의사 클래스 절)와 MDN 호환 자료, Chromium · Firefox 의 기본 스타일 시트 소스를 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 잰 값은 Chrome 159 와 Firefox 162 에서 쟀다 — 인쇄는 Chrome 의 인쇄 매체 흉내와 두 브라우저의 PDF 내보내기(쪽마다의 글자를 뽑아 대조)로, 미디어는 20초짜리 소리 파일을 만들어 재생 · 멈춤을 오가며, 자동완성은 Chrome 의 개발자 도구 프로토콜(`Autofill.trigger`)로 카드 정보 칸을 채워 쟀다. Firefox 의 자동완성과 Safari 는 재지 못했다.

### responsive/15-print-styles

본 것: `2-summary.md` 322줄 · `1-question.md` 149줄 · `3-answer.md` 307줄(778줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:131 · 134 | 사실 | "화면 규칙이 아무리 구체적이어도 `!important` 가 붙은 인쇄 규칙이 이긴다" → 화면 규칙에 `!important` 가 없을 때로 좁히고, 화면 규칙 · 인라인 스타일에도 `!important` 가 있으면 통하지 않음을 한 줄 | CSS Cascading 5 <https://drafts.csswg.org/css-cascade-5/> "An important declaration takes precedence over a normal declaration." · "Separately for normal and important declarations, declarations that are attached directly to an element (such as the contents of a style attribute) … take precedence over declarations the same importance that are mapped via style rule." · Chrome 159 에서 잰 값(인쇄 매체에서 `div { background: none !important }` 는 `style="background: yellow"` 를 이기고, `style="background: yellow !important"` 와 더 구체적인 선택자의 `!important` 에는 진다) | 고침 |
| `2-summary.md`:137 · 263 | 사실 | `!important` 가 "인라인 스타일을 이긴다" → "중요 표시가 없는 인라인 스타일" | 첫 줄과 같음 | 고침 |
| `2-summary.md`:210 | 이해 | "쪽 나눔 속성(`break-*`)은 강제가 아니라 요청이다" → "`avoid` 값은"(같은 속성의 `page` 값은 강제다 — 「더 들어가면」과 어긋났다) | CSS Fragmentation 4 <https://drafts.csswg.org/css-break-4/> "avoid — Avoid a break before/after the principal box." · "page — Always force a page break before/after the principal box." | 고침 |
| `2-summary.md`:244 · 264 · `3-answer.md`:48 | 사실 | `avoid` 가 얼마나 지켜지나 "(확인 필요)" → Chrome 은 지키고 Firefox · Safari 는 `break-after: avoid` 를 받기만 함 · 명세가 접는 차례 | 호환 자료 `css/properties/break-after.json` 의 `avoid`(Chrome 50 · Firefox 와 Safari 는 "The value is recognized, but has no effect.") · Fragmentation 4 「4.4 Unforced Breaks」 "then rule 3 is dropped to provide more break points. If that still does not lead to sufficient break points, then rules 1, 2 and 4 are dropped" · 잰 값(쪽 끝에 `h2` 한 줄만 들어가고 뒤의 표가 넘칠 때 — Chrome 159 는 `h2` 가 표와 함께 둘째 쪽으로, Firefox 162 는 `h2` 가 첫 쪽에 남는다. `break-inside: avoid` 는 둘 다 지킨다) | 고침 |
| `2-summary.md`:265 | 사실 | `orphans` / `widows` 지원 "(확인 필요)" → Chrome 25 · Safari 1.3 · Firefox 는 지원하지 않음 | 호환 자료 `css/properties/orphans.json` · `widows.json` · Firefox 162 의 `CSS.supports('orphans: 3')` 거짓 · 잰 값(Chrome 159 는 `orphans: 3` 에서 문단을 통째로 넘기고 Firefox 162 는 한 줄을 남긴다) | 고침 |
| `2-summary.md`:192 · 219 · `3-answer.md`:70 | 사실 | 데모와 정답 코드의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | Chrome 159 의 인쇄 매체 흉내(글의 데모 — `nav` 의 `display` 가 `none`, 링크의 `::after` 가 `" (https://example.com)"` · 12.8px. 정답 코드 — `.no-print` 두 요소의 `display` 는 `block`, 스타일시트의 `@media` 규칙 0개) | 고침 |
| `2-summary.md`:317 ~ 318 | 사실 | 배경을 기본으로 찍지 않음 · `print-color-adjust: exact` 의 (확인 필요) → 명세의 글 · 지원 판 · 잰 값 | CSS Color Adjustment 1 <https://drafts.csswg.org/css-color-adjust-1/> "economy — … if the document is being printed, a user agent might ignore any backgrounds and adjust text color to be sufficiently dark, to minimize ink usage." · 호환 자료 `css/properties/print-color-adjust.json`(Chrome 136 · Firefox 97 · Safari 15.4, `-webkit-` 는 Chrome 17 · Safari 6) · 잰 값(PDF 의 배경 자리 — 기본 흰색, `exact` 면 `#1e293b`. Firefox 162 는 `-webkit-print-color-adjust` 를 받지 않는다) | 고침 |
| `2-summary.md`:319 ~ 320 | 사실 | `break-before: page` · `page-break-*` 의 (확인 필요) → 강제 나눔 · 별칭 | Fragmentation 4 "page — Always force a page break" · 「3.4 Page Break Aliases」 "UAs that conform to [CSS2] must alias the page-break-before, page-break-after, and page-break-inside properties to break-before, break-after, and break-inside … always → page" · Chrome 159 에서 `page-break-before: always` 의 `style.breakBefore` 는 `page` | 고침 |
| `2-summary.md`:321 | 사실 | 개발자 도구의 인쇄 매체 흉내 "(확인 필요)" → 자리 | Chrome DevTools 문서 「Emulate CSS media type (Enable print preview)」 "Open the Rendering tab and under Emulate CSS media type select print." | 고침 |
| `2-summary.md`:322 | 사실 | `a[href^="#"]` 의 (확인 필요) → `attr(href)` 는 적힌 글자 그대로 | Chrome 159 에서 잰 값(`href="#top"` 의 `::after` 는 `" (#top)"`, `href="/about"` 은 `" (/about)"`) | 고침 |
| `2-summary.md`:323 | 사실 | 한 쪽보다 긴 요소의 (확인 필요) → 잰 값 | Fragmentation 4 "rules 1, 2 and 4 are dropped in order to find additional breakpoints" · 잰 값(80줄짜리 `break-inside: avoid` 상자 — 두 브라우저 모두 다음 쪽 맨 위로 넘긴 뒤 쪽마다 나눈다) | 고침 |
| `2-summary.md`:324 | 사실 | `@page` 를 `@media print` 안에 두는 것 "(확인 필요)" → 명세의 예 · 잰 값 | CSS Paged Media 3 <https://drafts.csswg.org/css-page-3/> "@media print and (width: 21cm) and (height: 29.7cm) { @page { margin: 3cm; } }" · 잰 값(PDF 의 첫 글자 자리 — 안에 둔 것과 밖에 둔 것이 Chrome 159 에서 57pt, Firefox 162 에서 56.7pt 로 같다) | 고침 |
| `1-question.md`:89 | 구조(제안) | 실습의 코드 상자(요구 7)는 숨길 목록에 `button` 이 없고 정리 글 「동작 방식 (2)」와 규칙 목록에는 있다 — 요구 7 의 목록에 `button` 을 넣거나 까닭을 한 줄 적는 안(원본 예제가 그렇게 되어 있어 그대로 두었다) | 정답 코드의 `<code>` 와 `.print-rule` 첫 줄 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1(화면 `color` 빨강 · 인쇄 매체에서 `display: none`, 「본문」이 위로 올라옴) · 2(첫 링크만 `::after` 가 붙음) · 3(Chrome 159 의 PDF — `h2` 와 표가 둘째 쪽) · 6 · 7(인쇄 매체에서 배경의 계산값 `rgba(0, 0, 0, 0)`) · 인쇄 매체의 뜻(Media Queries 4 "print — Matches printers, and devices intended to reproduce a printed display, such as a web browser showing a document in “Print Preview”.") · `orphans` / `widows` 의 뜻(Fragmentation 4) · 질문 4 · 5 · 8 의 답.

갈래별 수: 사실 11 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(Safari 에서 `@page` 를 `@media print` 안에 둔 결과와 `break-after: avoid` 의 동작 — 호환 자료로만 봤다).

### selectors/35-local-link

본 것: `2-summary.md` 206줄 · `1-question.md` 112줄 · `3-answer.md` 152줄(470줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:147 ~ 151 · `3-answer.md`:15 ~ 16 · 49 ~ 51 · 146 | 낡음 | "Selectors Level 4 초안은 … 프래그먼트까지 같아야 한다고 적는 것으로 보인다 (확인 필요)" → 그것은 예전 Level 4 초안(2022-11-11 판)의 글이고, 지금은 Level 5 초안으로 옮겨져 프래그먼트를 떼고 비교한다고 적는다 | W3C 의 Selectors 4 2022-11-11 판 "If the hyperlink’s target includes a fragment URL, then the fragment URL of the current URL must also match; if it does not, then the fragment URL portion of the current URL is not taken into account in the comparison." · 2026-01-22 판의 바뀐 점 "Deferred the :local-link pseudo-class to Level 5." · Selectors 5 편집자 초안(2026-12-22) <https://drafts.csswg.org/selectors-5/> "Any fragment identifiers are stripped before matching the document’s URL against the link’s URL; otherwise all portions of the URL are considered." | 고침 |
| `2-summary.md`:167 ~ 169 | 낡음 | 보장의 표 — "Level 4 초안의 정의 (… 확인 필요)" · 지원 "범위는 확인 필요" · 프래그먼트 "확인 필요" → Level 5 초안 · 잰 값 · 두 초안의 글 | 위와 같음 · 아래 줄 | 고침 |
| `2-summary.md`:123 · 134 ~ 135 · `3-answer.md`:11 · `1-question.md`:106 | 사실 | 지원 범위 "(확인 필요)" → 확인한 범위에서는 지원하는 브라우저가 없음 | Chrome 159 · Firefox 162 의 `CSS.supports('selector(:local-link)')` 거짓, `document.querySelector(':local-link')` 는 `SyntaxError`, 두 링크의 배경 모두 `rgb(243, 244, 246)` · 호환 자료 `css/selectors/` 에 `local-link.json` 이 없음(404) | 고침 |
| `3-answer.md`:22 | 사실 | 쉼표로 묶은 규칙의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | Selectors 4 <https://drafts.csswg.org/selectors-4/> "a selector list containing an invalid selector is invalid." · 잰 값(두 브라우저에서 `.ll-link:hover, .ll-link:local-link { … }` 는 `cssRules` 에 없고 호버한 링크의 `font-weight` 는 400) | 고침 |
| `2-summary.md`:206 | 낡음 | 함수형이 "있었다가 빠진 것으로 알려져 있다 (확인 필요)" → Level 4 에서 빠졌다가 Level 5 초안에 다시 실림 | Selectors 4 의 바뀐 점 "Removed the functional form of the :local-link() pseudo-class and reference combinator for lack of interest." · Selectors 5 "As a functional pseudo-class, :local-link() can also accept a non-negative integer as its sole argument" · ":local-link(0) represents a link element whose target is in the same origin as the document’s URL" | 고침 |
| `2-summary.md`:207 ~ 209 | 사실 | `:is()` 의 관대한 목록 · `@supports selector()` · `:any-link` 의 (확인 필요) → 명세의 글 · 잰 값 | Selectors 4 "Any items in a <forgiving-selector-list> that are invalid …" · "<forgiving-selector-list> is used in :is() and :where() only." · "The :any-link pseudo-class represents an element that acts as the source anchor of a hyperlink." · CSS Conditional 4 <https://drafts.csswg.org/css-conditional-4/> "<supports-selector-fn> = selector( <complex-selector> )" · 잰 값(두 브라우저에서 `.ll-link:is(:hover, :local-link)` 규칙은 남고, `@supports not selector(:local-link)` 쪽이 걸린다) | 고침 |
| `2-summary.md`:193 | 이해 | 「용어 풀이」 제목 앞에 빈 줄이 없어 앞 목록에 붙어 있음 → 빈 줄 | 다른 주제의 꼴 | 고침 |
| `3-answer.md`:47 | 구조(제안) | 정답 6 의 제목 "초안이 프래그먼트까지 같아야 한다고 적는 것으로 보이기 때문이다"를 "예전 Level 4 초안이 프래그먼트까지 같아야 한다고 적었기 때문이다"로 바꾸는 안(제목은 두고 본문만 고쳤다) | 첫 줄과 같음 | 제안 |
| `1-question.md`:47 | 구조(제안) | 질문 6("원본의 주장은 어디서 의심을 받는가")은 지금의 초안에서는 원본의 주장이 맞으므로, "예전 초안과 지금 초안은 이 링크를 어떻게 다르게 다루는가"로 바꾸는 안(답이 틀리지는 않아 질문은 그대로 두었다) | 첫 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `href` 없는 `a` 는 링크가 아님(두 브라우저에서 `:any-link` 에 맞지 않는다) · `:target` 의 뜻 · 질문 2 ~ 5 · 7 · 8 의 답.

갈래별 수: 사실 3 · 질문정답 0 · 낡음 3 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1(Safari 의 지원 — 재지 못했고 호환 자료에 항목이 없다).

### selectors/36-playing

본 것: `2-summary.md` 238줄 · `1-question.md` 105줄 · `3-answer.md` 148줄(491줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:178 ~ 180 · 219 · `3-answer.md`:35 ~ 36 | 사실 | "소스가 비어 있으면 영영 걸리지 않는다" · "`:playing` 은 실제 재생 상태를 따른다" → `:playing` 이 보는 것은 `paused` 값이고, 빈 소스에도 스크립트가 `play()` 를 부르면 걸림(재생 막대로는 걸리지 않음) | HTML 표준 <https://html.spec.whatwg.org/multipage/semantics-other.html> "The :playing pseudo-class must match all media elements whose paused attribute is false." · 잰 값(두 브라우저 — `<source src="">` 인 비디오의 재생 막대를 눌러도 `paused` 참 · 회색. `play()` 를 부르면 약속은 끝나지 않은 채 `paused` 거짓 · `:playing` 참 · 테두리 `rgb(34, 197, 94)`, `readyState` 0) | 고침 |
| `2-summary.md`:186 ~ 187 · `3-answer.md`:61 · 139 | 사실 | "`controls` 를 빼면 … 재생을 시작할 방법이 없으면" 에 다른 길이 빠짐 → `autoplay` · `play()` · 브라우저가 따로 두는 수단 | HTML 표준 <https://html.spec.whatwg.org/multipage/media.html> "Even when the attribute is absent, however, user agents may provide controls to affect playback of the media resource … For example, such features could be exposed in the media element's context menu, platform media keys, or a remote control." · 잰 값(두 브라우저 — `controls` 없는 비디오는 눌러도 `paused` 참, `autoplay muted` 는 열자마자 `:playing`) | 고침 |
| `2-summary.md`:130 | 사실 | 데모의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | 첫 줄과 같음 | 고침 |
| `2-summary.md`:199 ~ 200 · 244 | 낡음 | 지원 "브라우저마다 다르다 — 확인 필요" · "비교적 최근에 … 지원이 고르지 않다 (확인 필요)" → Safari 15.4 · Firefox 150 · Chrome 158 | 호환 자료 `css/selectors/playing.json`(Chrome 158 · Firefox 150 · Safari 15.4) · 두 브라우저의 `CSS.supports('selector(:playing)')` 참 | 고침 |
| `2-summary.md`:241 ~ 243 | 사실 | 「리소스 상태」 묶음 · 같은 묶음의 다섯 · 버퍼링 중의 `:playing` 의 (확인 필요) → 명세의 글 | Selectors 4 「10. Resource State Pseudo-classes」 · "Note that the element is still considered to be “playing” when it is “buffering”. Whenever :buffering matches an element, :playing also matches the element." · 두 브라우저의 `CSS.supports`(`:seeking` · `:buffering` · `:stalled` · `:muted` · `:volume-locked` 참) | 고침 |
| `1-question.md`:48 | 구조(제안) | 질문 7("`controls` 를 빼면 사용자가 `:playing` 상태를 만들어 낼 수 있는가")에 "페이지가 `autoplay` 도 스크립트도 쓰지 않는다면"을 넣는 안(답이 틀리지는 않아 질문은 그대로 두고 정답에 예외를 적었다) | 둘째 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 질문 1 · 2(재생하면 녹색, 멈추면 회색 — 두 브라우저) · 4(재생을 시작한 뒤 50ms — 테두리 색 네 변만 전환 중이고 `box-shadow` 는 이미 끝 값) · 5(두께 3px · 모서리 12px 유지) · 6(`div` 는 `:playing` 에도 `:paused` 에도 맞지 않는다) · 끝까지 재생하면 `paused` 가 참으로 돌아가 `:playing` 이 풀림 · 질문 3 · 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(`controls` 없는 비디오의 문맥 메뉴에 재생 항목이 있는지 — 화면 없는 실행으로는 메뉴를 열지 못했다).

### selectors/37-paused

본 것: `2-summary.md` 201줄 · `1-question.md` 98줄 · `3-answer.md` 144줄(443줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:163 | 사실 | 재생한 적 없는 영상의 멈춤 "초기 상태에 기댄 추론 (확인 필요)" → 표준의 글 · 잰 값 | HTML 표준 "The paused attribute represents whether the media element is paused or not. The attribute must initially be true." · "The :paused pseudo-class must match all media elements whose paused attribute is true." · Selectors 4 "This includes both an explicit “paused” state, and other non-playing states like “loaded, hasn’t been activated yet”, etc." · 잰 값(두 브라우저 — 소스 없는 `video` 가 열자마자 `:paused`, `opacity` 0.7) | 고침 |
| `2-summary.md`:105 | 사실 | 데모의 "멈춤 상태로 인식되면 … (렌더 실측 아님)" → 소스가 없어 처음부터 멈춤 상태임을 밝힘 · 잰 값 | 첫 줄과 같음(테두리 `rgb(245, 158, 11)`) | 고침 |
| `2-summary.md`:160 · 200 | 낡음 | 지원 "확인 필요 — 브라우저마다 다를 수 있다" · "무시될 것이다 (확인 필요)" → Safari 15.4 · Firefox 150 · Chrome 158 | 호환 자료 `css/selectors/paused.json` · 두 브라우저의 `CSS.supports('selector(:paused)')` 참 | 고침 |
| `2-summary.md`:199 | 사실 | 같은 무리의 의사 클래스 "(확인 필요)" → 이름 다섯 | Selectors 4 「10. Resource State Pseudo-classes」 | 고침 |
| `2-summary.md`:145 · 201 · `3-answer.md`:62 | 사실 | 전이를 상태 규칙에만 둔 때 · 빈 경로 · `border` 를 통째로 다시 적은 때의 추론 → 잰 값 | 잰 값(두 브라우저 — `transition` 을 `:paused` 규칙에만 두면 재생을 시작한 뒤 60ms 에 `opacity` 가 이미 1 이고 전환이 없다. 멈출 때는 `opacity` 전환이 돈다 · 빈 경로는 재생 막대를 눌러도 `paused` 참 · `border: orange` 만 적으면 선 모양 `none`, 두께 0px) | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 명시도(클래스 하나와 의사 클래스 하나) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 4 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### selectors/38-autofill

본 것: `2-summary.md` 262줄 · `1-question.md` 103줄 · `3-answer.md` 153줄(518줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:82 · 189 · 213 ~ 214 · 260 · `3-answer.md`:33 · 144 | 사실 | 원본 예제의 `background: #fef3c7 !important` 가 "보이지 않을 수 있다 (확인 필요)" · 까닭 "으로 짐작된다 (확인 필요)" → Chrome 159 에서 보이지 않음 · 브라우저의 `!important` 가 작성자의 `!important` 보다 앞섬 | Chromium 의 기본 스타일 시트 `html.css`(`input:-internal-autofill-selected, … { background-image:none !important; background-color: light-dark(#E8F0FE, rgba(70,90,126,0.4)) !important; color: FieldText !important; }`) · Firefox 의 `forms.css`(`input:autofill, select:autofill, textarea:autofill { background-color: -moz-autofill-background !important; … }`) · CSS Cascading 5 의 차례 "Transition declarations · Important user agent declarations · Important user declarations · Important author declarations · …" · 잰 값(Chrome 159 — 정답 코드의 규칙을 준 칸의 배경 계산값 `rgb(232, 240, 254)`, 화면의 색도 같다. 테두리 `rgb(245, 158, 11)` · 고리 1px) | 고침 |
| `2-summary.md`:140 | 이해 | `!important` 의 풀이 "일반 선언끼리의 싸움에서는 거의 언제나 이긴다" → "중요 표시가 없는 선언과의 싸움에서는"(중요 선언이 다투는 상대가 일반 선언이라는 뜻이 앞 문장으로는 읽히지 않았다) | Cascading 5 "An important declaration takes precedence over a normal declaration." | 고침 |
| `2-summary.md`:65 · 97 · 127 · 161 · `3-answer.md`:11 · 21 · 72 | 사실 | "(코드에서 읽은 것 — 렌더 실측 아님)" · 두 상태가 함께 걸린다는 "추론" → 잰 값 | 잰 값(Chrome 159 — 「kim」 을 친 칸은 `:autofill` 에 맞지 않고 회색. 채운 직후 50ms 에 `background-color` · 테두리 색 · `box-shadow` 가 전환 중. `inset 0 0 0 1000px #eff6ff` 를 준 칸의 안쪽 화면 색 `rgb(239, 246, 255)` · 채운 칸은 `:focus:autofill` 에 맞는다) · CSS Backgrounds 3 "the inner shadows of an element are drawn immediately above the background of that element (below the borders and border image, if any)." | 고침 |
| `2-summary.md`:212 | 사실 | 보장의 표 "선택자의 정의(원본 설명)" → 명세 | Selectors 4 "The :autofill pseudo-class represents input elements that have been automatically filled by the user agent, and have not been subsequently altered by the user." · HTML 표준 "The :autofill and :-webkit-autofill pseudo-classes must match input elements which have been autofilled by user agent." | 고침 |
| `2-summary.md`:258 ~ 259 | 낡음 | `:-webkit-autofill` "오래된 … 계열에서는 … (확인 필요)" → 접두사 없는 이름의 지원 판 · 옛 별칭 · Firefox 는 아이디 · 비밀번호 칸만 | 호환 자료 `css/selectors/autofill.json`(Chrome 110 · Firefox 86 · Safari 15, `-webkit-` 는 Chrome 1 · Safari 3. Firefox 의 주 "matches autofilled username and password fields, but not other autocompleted fields") · Selectors 4 ":-webkit-autofill must be treated as a legacy selector alias of :autofill." | 고침 |
| `2-summary.md`:261 | 사실 | `-webkit-text-fill-color` 의 (확인 필요) → 브라우저가 `color` 도 `!important` 로 둠 · 잰 값 | Chromium `html.css` 의 `color: FieldText !important` · 잰 값(Chrome 159 — `:autofill` 에 `color: red` 를 준 칸의 글자에 빨간 화소 0개, `-webkit-text-fill-color: red` 를 준 칸은 690개) | 고침 |
| `2-summary.md`:262 | 사실 | 긴 `transition` 지연 "알려져 있다 (확인 필요)" → 전환 중인 값이 브라우저의 `!important` 보다 앞섬 · 잰 값 | Cascading 5 의 차례(맨 앞이 "Transition declarations") · 잰 값(Chrome 159 — `transition: background-color 600000s` 를 준 칸의 배경 `rgb(255, 255, 255)`) | 고침 |
| `2-summary.md`:263 | 사실 | 고쳐 쓰면 풀림 "일반적인 동작이다 (확인 필요)" → 표준 · 잰 값 | HTML 표준 "These pseudo-classes must stop matching if the user edits the autofilled field." · 잰 값(Chrome 159 — 채운 칸에 한 글자를 더 치면 `:autofill` 이 풀리고 테두리가 회색으로) | 고침 |
| `2-summary.md`:264 | 사실 | `select` · `textarea` "브라우저마다 다를 수 있다 (확인 필요)" → 표준은 `input` 만 · 두 브라우저의 기본 스타일 시트에는 규칙이 있음 · 실제로 붙는지는 재지 못함(확인 표시를 남김) | 위의 두 스타일 시트 · HTML 표준 | 고침 |
| `1-question.md`:56 · 62 | 구조(제안) | 실습의 「만들 것」과 요구 4 가 "배경"이 바뀐다고 적는데 Chrome 159 에서는 배경이 바뀌지 않는다 — "배경"을 빼거나 "브라우저가 막으면 보이지 않는다"를 넣는 안(확인 방법은 테두리 색만 보게 되어 있어 그대로 두었다) | 첫 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 바깥 그림자는 배경에 닿지 않음(Backgrounds 3 "the outer box-shadows of an element are drawn immediately below the background of that element") · 명시도 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 2(`select` · `textarea` 에 `:autofill` 이 붙는지 — 채워지게 만들지 못했다 · 사용자 이름 칸의 자동완성 — 카드 정보 칸으로 쟀고 저장된 아이디로는 재지 못했다. Firefox 에서도 재지 못했다).

### 묶음 13 을 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(명세 일곱 · W3C 에 실린 Selectors 4 의 2013 · 2018 · 2022 · 2026년 판 · HTML 표준 · 호환 자료 · 두 브라우저의 기본 스타일 시트)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 와 Firefox 162 에서 새로 쟀다. 인용한 대목은 모두 있었다. 아래 다섯 곳은 넓거나 사실과 달라 고쳤다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `15-print-styles/2-summary.md`:264 | 사실 | `break-after: avoid` 는 "Chrome 50 부터 지켜지고" → 인쇄에서 지키는 것은 108 부터, 50 은 값을 받기만 한 판 | Chrome 108 베타 발표 글 <https://developer.chrome.com/blog/chrome-108-beta> "Support for the avoid value of the CSS fragmentation properties break-before, break-after, and break-inside when printing." · Chrome Platform Status 의 같은 기능 "without LayoutNG, Blink didn't support the 'avoid' value on the break-before and break-after properties"(108). 호환 자료의 `avoid` 는 50 이라고만 적는다 | 고침 |
| `35-local-link/2-summary.md`:151 · 169 | 사실 | "초안의 글이 한 번 뒤집혔고" → 두 번(떼고 비교 → 함께 비교 → 다시 떼고 비교) · "구현은 없다" → 찾지 못했다(Safari 는 재지 못했다) | Selectors 4 의 2013-05-02 판 "Any fragment identifiers are stripped before matching the document’s URL against the link’s URL" · 2018-11-21 판과 2022-11-11 판 "the fragment URL of the current URL must also match" | 고침 |
| `36-playing/2-summary.md`:130 · 178 ~ 182 · 221 · `3-answer.md`:36 | 사실 | 빈 소스에서 `:playing` 이 걸리는 길이 `play()` 뿐인 것처럼 적힘 · "사용자는 `:playing` 상태를 만들 수 없다" → 마우스로 누를 때로 좁히고, Firefox 의 스페이스 키와 `<video src="">` 의 다른 결과를 덧붙임 | 잰 값(글의 데모 — 마우스로 누르면 두 브라우저 모두 `paused` 참. Tab 으로 초점을 옮겨 스페이스 키를 누르면 Firefox 162 는 `paused` 거짓 · 테두리 `rgb(34, 197, 94)`, Chrome 159 는 참. `<video src="">` 의 `play()` 는 두 브라우저 모두 `NotSupportedError` 이고 `paused` 참) | 고침 |
| `37-paused/2-summary.md`:201 | 사실 | "재생 막대를 눌러도 멈춤 상태 그대로다" → 마우스로 누를 때로 좁히고, Firefox 에서 풀리는 두 경우를 덧붙임 | 잰 값(Firefox 162 — 정답 코드에서 스페이스 키, 소스가 없는 데모에서 재생 버튼을 누르면 `paused` 거짓. Chrome 159 는 둘 다 참) | 고침 |
| `38-autofill/2-summary.md`:264 | 사실 | `select` · `textarea` 에 붙는지 "재지 못했다 (확인 필요)" → Chrome 159 에서는 붙음 | 잰 값(Chrome 159 의 `Autofill.trigger` — 카드 정보로 채운 만료 월 · 연도의 `select`, 주소로 채운 `textarea` 와 `select` 가 `:autofill` 에 맞고 배경 `rgb(232, 240, 254)`) | 고침 |

### 묶음 13 의 합계와 다음 묶음에 알릴 것

다섯 주제 2,700줄. 고침 — 사실 29 · 낡음 6 · 이해 3. 구조 제안 5. 확인하지 못함 5(38 의 `select` · `textarea` 는 다시 대조하며 Chrome 에서 확인했다). 퀴즈 질문의 글은 고치지 않았다(35 의 실습 「확인 방법」 한 줄의 "지원 여부는 확인 필요"만 잰 값으로 바꿨다).

- **초안의 단계가 바뀐 선택자가 있다** — `:local-link` 는 Level 4 에서 Level 5 로 미뤄졌고 규칙(프래그먼트 비교)도 뒤집혔다. 글이 "Level 4 초안은 … 적는 것으로 보인다"라고 적은 자리는 지금의 편집자 초안과 W3C 에 실린 옛 판을 둘 다 받아 본다. Level 4 의 「바뀐 점」 목록에 "Deferred … to Level 5"로 적힌 것이 여럿이다(`:blank` · 격자 열 선택자 · 시간 차원 의사 클래스 · `:interest-source`).
- **"영영 ~ 않는다" · "~ 방법이 없다"는 스크립트의 길을 따로 본다** — 36 의 "소스가 비면 영영 걸리지 않는다"는 재생 막대를 마우스로 누를 때는 맞고 `play()` 와 Firefox 의 스페이스 키로는 틀렸다. 의사 클래스가 보는 것이 화면의 일이 아니라 요소의 값(`paused`)이기 때문이다.
- **미디어 상태 의사 클래스는 2026년에 세 엔진이 다 받게 됐다**(Chrome 158 · Firefox 150) — "지원이 제한적"이라 적힌 자리는 호환 자료로 다시 본다.
- **자동완성은 Chrome 의 개발자 도구 프로토콜 `Autofill.trigger` 로 화면 없이 일으킬 수 있다**(카드 정보 칸 · `localhost` 로 연 쪽). 인쇄는 인쇄 매체 흉내와 PDF 내보내기(쪽마다 글자를 뽑아 대조)로 잰다 — Firefox 도 PDF 는 내보낼 수 있다.
- 소스가 빈 미디어에서 `play()` 가 돌려주는 약속은 끝나지 않는다 — 재는 스크립트가 그것을 기다리면 멈춘다.

## 묶음 14 (selectors 41 · 50 · 55 · 56 · 57) — 기준 `7dc988e10`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

어떻게: 명세(Fullscreen 표준 · CSSWG 편집자 초안 — Selectors 4, Pseudo-Elements 4, Positioned Layout 4, Lists 3 · W3C 의 Selectors Level 3 권고안과 CSS 2 의 선택자 장 · HTML 표준의 렌더링 절)와 MDN 호환 자료, Chromium · Firefox 의 기본 스타일 시트 소스, CSSWG 저장소의 변경 기록 둘을 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 잰 값은 Chrome 159 와 Firefox 162 에서 쟀다(화면 없이 띄워 계산값 · 선택자로 찾은 요소 · 찍은 화면의 색을 봤다). Safari 는 재지 못했다. 스크립트로 띄운 브라우저는 사용자 동작이 없어도 `requestFullscreen()` 을 받아 줘서, "사용자 동작 직후에만"은 명세의 글로만 확인했다.

### selectors/41-fullscreen

본 것: `2-summary.md` 287줄 · `1-question.md` 111줄 · `3-answer.md` 162줄(560줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:113 · 120 · `3-answer.md`:154 | 사실 | "배경·모서리만 바뀌고 나머지는 평소 값이 그대로 남는다" → 작성자가 쓴 선언 가운데서만 그렇고, 크기와 자리는 브라우저 기본 스타일이 바꾼다는 한 줄 | Fullscreen 표준 <https://fullscreen.spec.whatwg.org/> 「5.2 User-agent level style sheet defaults」 "*\|*:not(:root):fullscreen { position:fixed !important; inset:0 !important; … width:100% !important; height:100% !important; …" · 잰 값(800 × 600 창의 Chrome 159 — 평소 200 × 120 · `position: static` 인 `.fs-demo` 가 전체 화면 중에는 800 × 600 · `fixed`. `:fullscreen` 규칙에 `width: 300px` 를 적어도 800 × 600. Firefox 162 도 화면 크기) | 고침 |
| `2-summary.md`:178 ~ 179 · 222 ~ 224 · `3-answer.md`:59 | 사실 | (6)의 그림과 「어디서 틀리나 2」가 요소 바깥에 배경막이 둘러 보이는 것처럼 적음 → 요소가 화면을 가득 채우므로 배경막은 투명한 자리에서만 보임 · 기본은 검은색 | 위의 기본 스타일 · 같은 절 "*\|*:not(:root):fullscreen::backdrop { background:black; }" · 잰 값(두 브라우저 — 배경이 없는 요소를 전체 화면으로 띄우고 `::backdrop` 을 빨강으로 두면 찍은 화면의 가운데와 구석이 `rgb(255, 0, 0)`. `.fs-demo` 의 `::backdrop` 계산값은 `rgb(0, 0, 0)`) | 고침 |
| `2-summary.md`:197 · `3-answer.md`:17 · 28 · 52 | 사실 | 데모와 정답 1 · 2 · 5 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | 두 브라우저에서 잰 값(글에 적은 그대로 — 누르기 전 · 누른 뒤 · `exitFullscreen()` 뒤의 계산값, `#a` 가 전체 화면인 동안 `#b` 는 `:fullscreen` 에 맞지 않음) | 고침 |
| `2-summary.md`:247 | 사실 | `::backdrop` 의 보장 "웹 표준(확인 필요 — 원본은 팁으로만 언급)" → Positioned Layout 4 초안의 정의 | CSS Positioned Layout 4 <https://drafts.csswg.org/css-position-4/> 「3.2 The ::backdrop Pseudo-Element」 "Each element rendered in the top layer has a ::backdrop pseudo-element … rendered as a separate item in the top layer, below their originating element." · Fullscreen 표준 "This specification previously hosted the definitions of ::backdrop and the concept of the document’s top layer." | 고침 |
| `2-summary.md`:286 ~ 287 | 사실 | `exitFullscreen()` · `fullscreenElement` 의 (확인 필요) → 명세의 글 · 잰 값 | Fullscreen 표준 "document . exitFullscreen() — Stops document’s fullscreen element from being displayed fullscreen" · "document . fullscreenElement — Returns document’s fullscreen element." · 잰 값(전체 화면 중 `fullscreenElement.id` 는 `a`, 나온 뒤 `null`) | 고침 |
| `2-summary.md`:288 | 사실 | 사용자 동작 직후에만 "(확인 필요)" → 명세의 조건 | Fullscreen 표준 `requestFullscreen()` 의 단계 "This’s relevant global object has transient activation or the algorithm is triggered by a user generated orientation change." | 고침 |
| `2-summary.md`:289 | 사실 | 기본 스타일시트의 `width: 100%` "(확인 필요)" → `!important` 로 주는 값들 · 잰 값 | 첫 줄과 같음 | 고침 |
| `2-summary.md`:290 | 낡음 | "예전 브라우저에는 `:-webkit-full-screen` 같은 접두사 붙은 이름이 있었다 (확인 필요)" → 접두사 없는 이름의 지원 판 · 지금도 받는 접두사 이름 · iPhone | 호환 자료 `css/selectors/fullscreen.json`(Chrome 71 · 접두사 이름 15, Firefox 64 · `:-moz-full-screen` 9, Safari 16.4 · 접두사 이름 6, iOS Safari "Only available on iPad, not on iPhone.") · 잰 값(전체 화면 중 Chrome 159 는 `:-webkit-full-screen` 에, Firefox 162 는 `:-moz-full-screen` 에 맞는다) | 고침 |
| `2-summary.md`:291 | 사실 | "`iframe` 안의 요소를 … 허용 속성이 필요하다 (확인 필요)" → 다른 출처일 때로 좁힘 | Fullscreen 표준 「7. Permissions Policy Integration」 "Its default allowlist is 'self'." · "setting allowfullscreen on an iframe is equivalent to <iframe allow="fullscreen *">" · 잰 값(두 브라우저 — 속성 없는 `srcdoc` `iframe` 안의 버튼이 전체 화면이 됨) | 고침 |
| `2-summary.md`:160 ~ 180 | 구조(제안) | (6)의 그림을 「요소가 화면을 가득 채우고 배경막은 그 아래 층」으로 다시 그리는 안(옆에서 본 층 그림) — 지금은 그림 아래에 한 줄을 달았다 | 위의 기본 스타일 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `:fullscreen` 의 뜻(Fullscreen 표준 "The :fullscreen pseudo-class must match any element element for which … element’s fullscreen flag is set.") · CSS 규칙만으로는 전체 화면이 되지 않음(누르면 아무 일도 하지 않는 상자는 `:fullscreen` 에 맞지 않는다) · 명시도(Selectors 4 — 클래스와 의사 클래스를 같은 자리에 센다) · 질문 1 ~ 8 의 답.

갈래별 수: 사실 8 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2(사용자 동작 없이 부른 `requestFullscreen()` 의 거절 — 스크립트로 띄운 브라우저가 받아 줘서 명세의 글로만 봤다 · 다른 출처의 `iframe` 에서 속성이 없을 때의 거절 — 같은 출처만 쟀다).

### selectors/50-file-selector-button

본 것: `2-summary.md` 211줄 · `1-question.md` 111줄 · `3-answer.md` 151줄(473줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:75 · `3-answer.md`:48 ~ 49 | 사실 | `font-size` 를 두 군데 쓰는 까닭을 "두 규칙이 맡는 부분이 다르기 때문"으로만 적음 → 버튼은 입력 요소의 글자 크기를 물려받아, 같은 값을 적은 이 예제에서는 버튼 쪽 줄을 지워도 같다는 덧말 | Chromium 의 기본 스타일 시트 `html.css` "input[type="file" i]::-webkit-file-upload-button { … font-size: inherit; }" · CSS Pseudo-Elements 4 <https://drafts.csswg.org/css-pseudo-4/> 「5. Element-backed Pseudo-Elements」 "Unless otherwise specified, they are fully styleable and inherit from their originating element" · 잰 값(두 브라우저 — 버튼 규칙 없이 입력 요소에만 `font-size: 24px` 를 주면 버튼의 계산값도 `24px` 이고 찍은 화면에서도 버튼 글자가 커진다) | 고침 |
| `2-summary.md`:109 · `3-answer.md`:12 · 21 · 31 · 53 · 58 | 사실 | 데모와 정답 1 · 2 · 3 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 · 정답 6 · 7 에 잰 값 | 잰 값(글에 적은 그대로. Firefox 162 는 `getComputedStyle` 이 버튼의 `:hover` 를 비추지 않아 찍은 화면의 색으로 봤다 — 올린 뒤 버튼 자리 `rgb(29, 78, 216)`) | 고침 |
| `2-summary.md`:174 | 사실 | 문구의 글귀 "(확인 필요)" → 잰 값 | 한국어로 띄운 Chrome 159 의 화면 「파일 선택」 · 「선택된 파일 없음」, 영어로 띄운 Firefox 162 의 화면 「Browse…」 · 「No file selected.」 | 고침 |
| `2-summary.md`:209 | 낡음 | "예전 WebKit 계열 브라우저는 … 접두사 이름으로 불렀다 (확인 필요)" → 표준 이름의 지원 판 · 지금도 받는 브라우저 | 호환 자료 `css/selectors/file-selector-button.json`(Chrome 89 · `::-webkit-file-upload-button` 1, Firefox 82, Safari 14.1 · 접두사 이름 3) · 잰 값(`CSS.supports('selector(::-webkit-file-upload-button)')` — Chrome 159 참 · Firefox 162 거짓) | 고침 |
| `2-summary.md`:210 | 사실 | 콜론 하나 "쓰는 것이 안전하다 (확인 필요)" → 콜론 둘로만 쓸 수 있다 | Selectors 4 <https://drafts.csswg.org/selectors-4/> "user agents must also accept the previous one-colon notation for the Level 1 & 2 pseudo-elements (::before, ::after, ::first-line, and ::first-letter). This compatibility notation is not allowed for any other pseudo-elements." · 잰 값(두 브라우저에서 `#one:file-selector-button { … }` 는 `cssRules` 에 없다) | 고침 |
| `2-summary.md`:211 | 사실 | 뒤에 붙는 의사 클래스 "사용자 동작 계열로 한정된다 (확인 필요)" → 사용자 동작 계열과 논리 조합 계열 · 잰 값 | Selectors 4 "This specification allows any pseudo-element to be followed by any combination of the logical combination pseudo-classes and the user action pseudo-classes." · 잰 값(두 브라우저 — `:hover` · `:focus` 는 받고 `:disabled` · `:first-child` · `:checked` 는 규칙째 버린다) | 고침 |
| `2-summary.md`:212 | 사실 | `<label>` 로 대신하는 방법 "널리 쓰인다 (확인 필요)" → MDN 의 예제 · 숨기는 법 | MDN `<input type="file">` 원문 "it is better to visually hide the input and style the label like a button" · "opacity is used to hide the file input instead of visibility: hidden or display: none, because assistive technology interprets the latter two styles to mean the file input isn't interactive." | 고침 |
| `3-answer.md`:66 | 사실 | 정답 8 에 두 브라우저의 기본 버튼이 어떻게 다른지 잰 값을 덧붙임 | 잰 값(기본 버튼 — Chrome 159 `2px outset` · `rgb(239, 239, 239)` · 좌우 `6px` · 오른쪽 여백 `4px`, Firefox 162 `2px outset` · `rgb(233, 233, 237)` · `4px` · `5px`) | 고침 |
| `2-summary.md`:211 | 구조(제안) | Pseudo-Elements 4 초안은 요소 기반 의사 요소 뒤에 모든 의사 클래스를 문법으로 허용한다고 적는데("All pseudo-classes and pseudo-elements are syntactically allowed after an element-backed pseudo-element") 두 브라우저는 `:disabled` 를 버린다 — 초안이 굳으면 「더 들어가면」의 이 줄을 다시 보는 안 | 위의 대목 · 잰 값 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `::file-selector-button` 의 뜻(Pseudo-Elements 4 "targets the <button> inside an <input> element with type=file, if the UA renders such a button") · 입력 요소의 `background` 는 버튼이 아니라 입력 상자를 칠함(잰 값) · `border: none` 을 빼면 기본 테두리 `2px outset` 이 남음(잰 값) · 질문 1 ~ 4 · 6 ~ 8 의 답.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1(Safari 에서 버튼이 글자 크기를 물려받는지).

### selectors/55-combinator-descendant

본 것: `2-summary.md` 237줄 · `1-question.md` 115줄 · `3-answer.md` 160줄(512줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:99 · `3-answer.md`:11 · 21 · 32 · 50 | 사실 | 데모와 정답 1 · 2 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 · 정답 3 · 5 에 잰 값 | 두 브라우저에서 잰 값(글에 적은 그대로) | 고침 |
| `2-summary.md`:193 | 사실 | 줄바꿈·여러 칸 "(확인 필요)" → 명세의 정의 | Selectors 4 「14.1 Descendant combinator」 "A descendant combinator is whitespace that separates two compound selectors." · 잰 값(두 브라우저 — 여러 칸, 줄바꿈과 탭으로 가른 선택자가 같은 세 `p` 를 고른다) | 고침 |
| `2-summary.md`:195 | 사실 | 오른쪽부터 맞춰 보는 것은 "명세가 정한 것 아님 (확인 필요)" → 명세도 절차를 오른쪽부터 적음(엔진의 속 계산은 구현) | Selectors 4 「17.3 Match a Selector Against an Element」 "To match a complex selector against an element, process it compound selector at a time, in right-to-left order." | 고침 |
| `2-summary.md`:234 | 사실 | 명시도 "올리지 않는다고 알려져 있다 … (확인 필요)" → 명세의 계산 | Selectors 4 「15. Calculating a selector’s specificity」 "count the number of ID selectors … class selectors, attributes selectors, and pseudo-classes … type selectors and pseudo-elements … ignore the universal selector" | 고침 |
| `2-summary.md`:236 | 낡음 | "`>>` 로도 적을 수 있게 하자는 논의가 있었으나 브라우저 지원은 불분명하다 (확인 필요)" → 2014년 12월에 초안에 들어갔다가 2018년 1월에 빠짐 · 두 브라우저는 받지 않음 | CSSWG 저장소의 변경 `969aa5ad81`(2014-12-17 "[selectors] Add >> form of descendant combinator per WG resolution") · `f96f613207`(2018-01-04 "[selectors] Single form for descendant combinator — CSS Selectors 4 previously allowed >> as an alternative for whitespace. This has been removed.") · 잰 값(`querySelectorAll('.parent-d >> p')` 가 `SyntaxError`, `CSS.supports('selector(a >> b)')` 거짓) | 고침 |
| `2-summary.md`:237 | 사실 | `:has()` 의 (확인 필요) → 예 · 지원 판 | 호환 자료 `css/selectors/has.json`(Chrome 105 · Firefox 121 · Safari 15.4) · 잰 값(`div:has(p)` 가 안에 `p` 를 가진 `div` 들을 고른다) | 고침 |
| `2-summary.md`:235 | 확인하지 못함 | 맨 오른쪽이 `*` 인 긴 자손 선택자의 비용 — 재 보지 않아 표시를 남겼다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `A B` 의 뜻(Selectors 4 "represents an element B that is an arbitrary descendant of some ancestor element A") · `.parent-d.p` 와 `p .parent-d` 는 질문의 HTML 에서 0개 · `color` 는 상속되고 `padding` · `background` 는 아님 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### selectors/56-combinator-child

본 것: `2-summary.md` 243줄 · `1-question.md` 131줄 · `3-answer.md` 169줄(543줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:182 ~ 185 · `3-answer.md`:66 ~ 69 · 163 | 사실 | "`list-style` 은 상속되는 속성이라 안쪽 목록의 마커도 사라진다" → 바깥 `li` 의 마커만 사라지고, 안쪽 `ul` 에는 브라우저 기본 스타일의 `circle` 이 직접 걸려 손자의 마커(빈 동그라미)는 남는다 · 없애는 법 | HTML 표준 렌더링 절 <https://html.spec.whatwg.org/multipage/rendering.html> ":is(dir, menu, ol, ul) :is(dir, menu, ul) { list-style-type: circle; }" · Chromium `html.css` ":is(dir, menu, ol, ul) ul { list-style-type: circle }" · Firefox `html.css` 의 같은 규칙 · 잰 값(두 브라우저 — 정답 코드에서 바깥 `li` 는 `none`, 안쪽 `ul` 과 손자 `li` 는 `circle` 이고 찍은 화면에 빈 동그라미가 보인다. `.child-demo ul { list-style: none }` 을 더하면 둘 다 `none`) | 고침 |
| `1-question.md`:64 | 질문정답 | 질문 8 "… 은 안쪽 `ul` 에도 효과가 있나?" → "… 가운데 상속으로 아래 요소에 닿는 것은 어느 쪽이며, 그 값은 안쪽 목록의 마커까지 없애나?" — 앞의 물음대로면 바른 답이 "둘 다 없다"가 되어 정답의 제목("`list-style` 은 닿고 `padding` 은 닿지 않는다" — 바꾸지 못하는 자리)이 틀린 답이 된다. 질문의 제목 줄 · 번호는 그대로 | 첫 줄과 같음 | 고침 |
| `1-question.md`:125 | 사실 | 실습의 확인 방법 "목록 마커가 하나도 없어야 한다" → 바깥 항목에는 없어야 하고 손자 앞의 빈 동그라미는 남는다 | 첫 줄과 같음(정답 코드를 그대로 띄운 화면) | 고침 |
| `2-summary.md`:138 · `3-answer.md`:12 · 17 · 24 | 사실 | 데모와 정답 1 · 2 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 · 데모의 「보이는 것」에 남는 마커를 적음 | 두 브라우저에서 잰 값(글에 적은 그대로) | 고침 |
| `2-summary.md`:194 ~ 195 | 사실 | 안쪽 `ul` 의 들여쓰기 "브라우저마다 값이 다를 수 있다 (확인 필요)" → 표준이 권하는 값과 두 브라우저의 값 · 마커의 줄을 표에 더함 | HTML 표준 렌더링 절 "dir, menu, ol, ul { padding-inline-start: 40px; }" · 잰 값(두 브라우저 — 안쪽 `ul` 의 왼쪽 안쪽 여백 `40px`) | 고침 |
| `2-summary.md`:244 ~ 245 · 247 | 사실 | 명시도 · 오른쪽에서 왼쪽 · `:has(> img)` 의 (확인 필요) → 명세의 글 · 지원 판 | 55 의 표와 같은 대목(Selectors 4 「15」 · 「17.3」) · 호환 자료 `css/selectors/has.json` · 잰 값(`CSS.supports('selector(:has(> img))')` 참) | 고침 |
| `3-answer.md`:85 | 이해 | "네 선택자 모두 `>` 로만 이어짐" → "결합자가 든 세 선택자 모두"(`.child-demo` 에는 결합자가 없다) | 정답 코드의 네 규칙 | 고침 |
| `3-answer.md`:64 · `2-summary.md`:179 | 구조(제안) | 정답 8 의 제목 "`list-style` 은 닿고 `padding` 은 닿지 않는다"와 「어디서 틀리나 5」의 제목은 안쪽 마커가 사라진다는 옛 풀이에 맞춘 말이다 — 제목은 고치지 못해 본문에서 풀었다. 제목을 "`list-style` 은 바깥 항목까지만 닿는다" 쪽으로 바꾸고, 정답 코드에 `.child-demo ul { list-style: none }` 을 더할지 정하는 안 | 첫 줄과 같음 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `>` 의 뜻(Selectors 4 「14.2」) · `A>B` 와 `A > B` 가 같음("the optional white space around the ">" combinator") · `font-weight` 는 상속되어 손자가 굵고 `background` 는 투명이라 부모의 연녹색이 비침(잰 값) · `list-style-type` 은 상속되는 속성(CSS Lists 3 "Inherited: yes") · 질문 1 ~ 7 의 답.

갈래별 수: 사실 5 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### selectors/57-combinator-adjacent-sibling

본 것: `2-summary.md` 222줄 · `1-question.md` 123줄 · `3-answer.md` 161줄(506줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:81 · 182 | 사실 | 줄바꿈 · 주석만 적혀 있던 자리에 태그 없는 글자도 칸을 차지하지 않음을 더하고, 보장의 칸에 명세의 글 | Selectors 4 「14.3 Next-sibling combinator」 "Non-element nodes (e.g. text between elements) are ignored when considering the adjacency of elements." · 잰 값(두 브라우저 — `<h3>` 와 `<p>` 사이에 글자만 있을 때, 줄바꿈과 주석만 있을 때 모두 `h3 + p` 가 그 `p` 를 고른다) | 고침 |
| `2-summary.md`:134 · 183 · `3-answer.md`:11 · 21 · 32 | 사실 | 데모 · 보장의 칸 · 정답 1 · 2 · 3 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | 두 브라우저에서 잰 값(글에 적은 그대로) | 고침 |
| `2-summary.md`:219 | 사실 | 명시도의 (확인 필요) → 명세의 계산 | Selectors 4 「15」(55 의 표와 같은 대목) | 고침 |
| `2-summary.md`:220 | 사실 | `A:has(+ B)` 의 지원 범위 "(확인 필요)" → 지원 판 | 호환 자료 `css/selectors/has.json` · 잰 값(`h3:has(+ p)` 가 바로 뒤에 `p` 가 오는 `h3` 를 고른다) | 고침 |
| `2-summary.md`:221 | 사실 | `* + *` 기법 "널리 쓰인다 (확인 필요)" → 소개한 글 · 고르는 것 | A List Apart 「Axiomatic CSS and Lobotomized Owls」(2014-10-21) 의 `* + * { margin-top: 1.5em; }` · 잰 값(형제 셋에서 둘째 · 셋째) | 고침 |
| `2-summary.md`:222 | 낡음 | "명세의 새 판에서는 … 「next-sibling combinator」라고도 부른다 (확인 필요)" → Level 3 권고안(2018)부터 그 이름이고 「인접 형제」는 CSS 2 의 이름 | W3C Selectors Level 3(2018-11-06 권고안) 「8.3.1 Next-sibling combinator」(절의 주소는 `#adjacent-sibling-combinators`) · CSS 2 「5.7 Adjacent sibling selectors」 · Selectors 4 「14.3」 · 「14.4 Subsequent-sibling combinator」 | 고침 |
| `2-summary.md`:96 | 문장 | 아래 「문장 다듬기」 | — | 고침 |
| 주제의 제목 · 용어 풀이 | 구조(제안) | 주제의 이름 「인접 형제 결합자」는 CSS 2 의 말이다 — 용어 풀이에 "지금의 명세는 next-sibling(바로 다음 형제) 결합자라 부른다"를 올리는 안(제목은 바꾸지 못하는 자리라 「더 들어가면」에만 적었다) | 위의 이름 대목 | 제안 |

문장 다듬기: 1줄 — "「바로 앞 형제」를 고르는 뜻이 없다" → "「바로 앞 형제」를 고르는 쓰임은 없다".

맞다고 확인한 것(고치지 않음): `+` 의 뜻(Selectors 4 "share the same parent in the document tree and the element represented by the first compound selector immediately precedes the element represented by the second one") · `<label>` 안의 `input` 은 `label + input` 에 맞지 않고 `label > input` 에 맞음 · `h3 ~ p` 는 두 단락 모두 · `h3+p` 와 `h3 + p` 가 같음 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 14 를 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(Fullscreen 표준 · Selectors 4 · Pseudo-Elements 4 · Positioned Layout 4 · Lists 3 · Selectors Level 3 권고안 · CSS 2 · HTML 표준 렌더링 절 · 호환 자료 셋 · MDN · A List Apart 의 글 · CSSWG 저장소의 변경 기록 둘 · Chromium · Firefox · WebKit 의 기본 스타일 시트)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 와 Firefox 162 에서 새로 쟀다. 인용한 대목과 잰 값은 모두 맞았다. 아래는 넓거나 빠진 데가 있어 고쳤다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `41-fullscreen/2-summary.md`:178 · 224 · `3-answer.md`:59 | 사실 | 배경막은 "요소의 배경이 투명한 자리에서만" 보인다 → 요소가 다 덮지 않은 자리(투명한 배경 · 둥근 모서리의 바깥 · 반투명한 요소의 뒤) | 잰 값(두 브라우저 — 배경이 `#0f172a` 인 요소를 전체 화면으로 띄우고 `::backdrop` 을 빨강으로 두면, `border-radius: 80px` 일 때 구석이 `rgb(255, 0, 0)`, `opacity: .5` 일 때 화면이 두 색의 섞임 `rgb(134, 11, 21)`). 기본 스타일은 `border-radius` 와 `opacity` 를 되돌리지 않는다 | 고침 |
| `41-fullscreen/2-summary.md`:288 · 291 | 사실 | 명세의 글로만 적은 두 거절에 잰 값을 덧붙임 | 잰 값(페이지의 타이머가 스스로 부른 `requestFullscreen()` — Chrome 159 "Permissions check failed", Firefox 162 "Fullscreen request denied", 둘 다 `TypeError`. 다른 출처의 `iframe` 안의 버튼 — 속성이 없으면 두 브라우저 모두 `TypeError`, `allow="fullscreen"` 이면 전체 화면이 됨) | 고침 |
| `50-file-selector-button/2-summary.md`:75 · `3-answer.md`:48 | 사실 | 버튼 쪽 `font-size` 는 "다르게 하고 싶을 때에야 꼭 필요하다" → 데스크톱 브라우저로 좁히고, iPhone · iPad 의 Safari 는 버튼에 `11px` 을 직접 준다는 것을 더함 | WebKit 의 기본 스타일 시트 `Source/WebCore/css/html.css` — `input[type="file"]::file-selector-button { … font-size: inherit; }` 뒤에 iOS 갈래의 `font: 11px system-ui;` 가 같은 버튼에 걸린다(소스로만 봤고 재지 않았다) | 고침 |
| `50-file-selector-button/2-summary.md`:211 | 사실 | `:disabled` 가 버려지는 것을 Selectors 4 만으로 풀이함 → Pseudo-Elements 4 초안은 문법으로 허용한다는 것과 브라우저가 아직 다르다는 것을 덧붙임 | Pseudo-Elements 4 「5」 "All pseudo-classes and pseudo-elements are syntactically allowed after an element-backed pseudo-element … but some are disallowed from matching: The structural pseudo-classes, …" | 고침 |
| `56-combinator-child/2-summary.md`:184 | 이해 | "그 요소에 걸린 선언이 하나도 없을 때에만" → "그 속성을 정한 선언이"(안쪽 `ul` 에는 다른 속성의 선언이 여럿 걸려 있다) | 정답 코드의 `.child-demo > li > ul { margin-top: 8px; }` | 고침 |
| `56-combinator-child/2-summary.md`:195 | 사실 | "목록 안의 `ul` 은 마커가 `circle`" → 목록 둘 이상에 싸이면 `square` | HTML 표준 렌더링 절 ":is(dir, menu, ol, ul) :is(dir, menu, ol, ul) :is(dir, menu, ul) { list-style-type: square; }" · 세 엔진의 기본 스타일 시트 · 잰 값(두 브라우저 — 세 겹째 `ul` 은 `square`) | 고침 |

### 묶음 14 의 합계와 다음 묶음에 알릴 것

다섯 주제 2,594줄. 고침 — 사실 30 · 질문정답 1 · 낡음 4 · 이해 1 · 문장 1. 구조 제안 4. 확인하지 못함 4(41 의 두 거절은 다시 대조하며 두 브라우저에서 확인했다). 퀴즈 질문의 글은 한 곳(56 의 질문 8)을 고쳤다.

- **"상속되니 안쪽까지 닿는다"는 브라우저 기본 스타일을 따로 본다** — 56 의 `list-style: none` 은 상속되는 속성이 맞지만, 기본 스타일시트가 안쪽 `ul` 을 직접 골라 `circle` 을 주어 물려받은 값이 쓰이지 않았다. 상속으로 풀이한 자리는 HTML 표준 렌더링 절의 기본 규칙(목록 · 표 · 폼 컨트롤 · 제목)에 그 요소를 직접 고르는 줄이 있는지 본다.
- **"규칙에 없는 속성은 평소 값 그대로"도 같다** — 41 의 전체 화면 요소는 기본 스타일의 `!important` 가 크기와 자리를 바꾼다. 맨 위 층에 오르는 것(`dialog` · 팝오버)의 글에서 같은 꼴이 나올 수 있다.
- **「어디서 틀리나」가 말한 것이 화면에서 실제로 보이는지 잰다** — 41 의 배경막은 요소가 화면을 가득 채워, 글의 그림처럼 요소 둘레에 보이지 않았다.
- 밖에서 넣어 실행한 스크립트는 사용자 동작이 있는 것으로 쳐서 `requestFullscreen()` 을 받아 준다 — 동작 조건은 페이지에 적힌 스크립트(타이머)가 스스로 부르게 해서 잰다. Firefox 의 `getComputedStyle(요소, '::file-selector-button')` 은 버튼의 `:hover` 를 비추지 않는다 — 찍은 화면의 색으로 본다.
- Selectors Level 3 의 지금 권고안(2018)은 결합자의 이름을 이미 Level 4 의 것(next-sibling · subsequent-sibling)으로 쓴다 — "새 판에서 이름이 바뀌었다"는 줄은 CSS 2 와 견준다.

## 묶음 15 (selectors 58 · 59 · typography 18 · 32 · 33) — 기준 `28978b233`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

어떻게: 명세(CSSWG 편집자 초안 — Selectors 4 · Selectors 5(2026-12-22) · Text 3(2026-12-29) · Text Decoration 3 · 4(2026-08-17) · Pseudo-Elements 4 · Transitions 2 · W3C 의 CSS 2 표 장 · Selectors Level 3 의 2011년 · 2018년 권고안 · Backgrounds 3 · HTML 표준의 렌더링 절과 `details` 절 · HTML-AAM)와 MDN 호환 자료를 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 잰 값은 Chrome 159 와 Firefox 162 에서 쟀다(화면 없이 띄워 계산값 · 선택자로 찾은 요소 · 글자마다의 자리 · 찍은 화면의 픽셀을 봤다 — 화면 배율 1). 밑줄의 두께와 모양은 공백 문자만 든 줄에 선을 긋고 찍은 화면에서 선이 차지한 픽셀 줄 수를 셌다. 브라우저 사이의 두께 비교는 같은 글꼴 파일(DejaVu Sans)을 페이지에 넣어 쟀다. Safari 는 재지 못했다.

### selectors/58-combinator-general-sibling

본 것: `2-summary.md` 245줄 · `1-question.md` 131줄 · `3-answer.md` 170줄(546줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `1-question.md`:59 | 질문정답 | 질문 5 "원본 예제의 두 규칙이 같은 `p` 에 걸릴 때 `.gen-demo h3 ~ p` 의 `color` 가 적용되는 까닭" → "원본 예제의 `.gen-demo p` 에 `color` 를 적어 넣어도 … 적용된다. 그 까닭은" — 원본 예제의 `.gen-demo p` 는 `margin` · `padding` · `border-radius` 만 정해 `color` 를 다투지 않는다. 앞의 물음대로면 바른 답은 "다른 규칙이 `color` 를 정하지 않아서"이고 정답의 제목("명시도가 더 높기 때문이다")이 틀린 답이 된다. 질문의 제목 줄 · 번호는 그대로 | 정답 코드의 네 규칙 · 잰 값(두 브라우저 — `.gen-demo p { color: red }` 를 앞에 넣든 뒤에 넣든 두 단락의 색은 `rgb(91, 33, 182)`) | 고침 |
| `2-summary.md`:141 · `3-answer.md`:49 · 53 · 162 | 질문정답 | 정리 글 「동작 방식 (4)」 · 정답 5 · 풀이 요점이 원본 예제에 `color` 다툼이 있는 듯 적음("`color` 다툼에서 이긴다") → 원본은 다투지 않고, `color` 를 적어 넣으면 명시도로 이긴다 | 위와 같음 | 고침 |
| `2-summary.md`:123 · `3-answer.md`:11 · 22 · 32 | 사실 | 데모와 정답 1 · 2 · 3 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | 잰 값(두 브라우저 — 체크하면 `.panel` 이 `none` → `block`, 정답 코드에서 두 `p` 의 배경 `rgb(237, 233, 254)`, `h3 ~ p` 로 찾은 요소가 글에 적은 그대로) | 고침 |
| `2-summary.md`:243 | 사실 | `:has()` "지원 범위 확인 필요" → 지원 판 | 호환 자료 `css/selectors/has.json`(Chrome 105 · Firefox 121 · Safari 15.4) · 잰 값(`h3:has(~ p)` 가 뒤에 `p` 형제가 있는 `h3` 을 고른다) | 고침 |
| `2-summary.md`:244 | 사실 | 오른쪽부터 맞춰 보는 것은 "엔진 구현의 이야기이고 명세가 정한 순서가 아니다(확인 필요)" → 명세도 맞춰 보는 절차를 오른쪽에서 왼쪽으로 적는다(55 의 표와 같은 말로) | Selectors 4 「17.3 Match a Selector Against an Element」 "To match a complex selector against an element, process it compound selector at a time, in right-to-left order." | 고침 |
| `2-summary.md`:245 | 사실 | 체크박스 트릭은 "키보드 접근성 · 스크린 리더 안내가 부족해질 수 있어 (확인 필요)" → 체크박스는 보조 기술에 체크 상태로 전해지고, 펼침 위젯에는 `<details>` 가 있고, 키보드로는 열린다 | HTML-AAM 「input (type attribute in the Checkbox state)」 "checkbox role, with the aria-checked state set to …" · HTML 표준 「The details element」 "represents a disclosure widget" · 잰 값(두 브라우저 — 체크박스에 초점을 두고 스페이스를 누르면 `.panel` 이 `block`) | 고침 |
| `2-summary.md`:246 | 사실 | "둘 다 Selectors Level 3 에 들어 있다(확인 필요)" → `+` 는 CSS 2 에도 있고 `~` 는 없다 · 2011년 권고안의 이름은 general sibling, 지금은 subsequent-sibling | CSS 2 선택자 장(「5.7 Adjacent sibling selectors」뿐) · Selectors Level 3 2011-09-29 권고안 「8.3.2 General sibling combinator」 · 2018 권고안과 Selectors 4 「14.4 Subsequent-sibling combinator」 | 고침 |
| 주제의 제목 · 용어 풀이 | 구조(제안) | 주제의 이름 「일반 형제 결합자」는 2011년 권고안의 말이다 — 용어 풀이에 "지금의 명세는 subsequent-sibling(뒤따르는 형제) 결합자라 부른다"를 올리는 안(57 의 제안과 짝) | 위의 이름 대목 | 제안 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `~` 의 뜻(Selectors 4 "share the same parent in the document tree and the element represented by the first compound selector precedes (not necessarily immediately) the element represented by the second one") · 앞쪽 형제 · 형제의 자식 · 다른 부모의 `p` 는 고르지 않음(잰 값) · `h3 + p` 는 원본 예제에서 0개 · 체크박스가 패널 뒤에 있거나 다른 `div` 에 싸이면 열리지 않음(잰 값) · 명시도 (0,1,1) 과 (0,1,2) · 질문 1 ~ 4 · 6 ~ 8 의 답.

갈래별 수: 사실 5 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### selectors/59-combinator-column

본 것: `2-summary.md` 240줄 · `1-question.md` 107줄 · `3-answer.md` 157줄(504줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:202 · 241 | 낡음 | "열 결합자는 CSS Selectors Level 4 초안에 들어 있다 (확인 필요)" → Level 4 에서 Level 5 초안으로 옮겨졌다 · 보장의 칸도 Level 5 로 | Selectors 4 편집자 초안의 변경 기록 "Deferred the grid-structural (column) selectors to Level 5." · "Moved the column combinator to Selectors 5" · Selectors 5 편집자 초안(2026-12-22) 「9. Grid-Structural Selectors」 「9.1 Column combinator (\|\|)」 | 고침 |
| `2-summary.md`:85 · 203 | 사실 | 지원 "범위는 (확인 필요)" → 두 브라우저는 받지 않는다 | 잰 값(두 브라우저 — `CSS.supports('selector(col \|\| td)')` 가 `false`, `querySelectorAll('col \|\| td')` 는 `SyntaxError`) | 고침 |
| `2-summary.md`:118 · 135 · `3-answer.md`:12 · 38 | 사실 | 데모 · 정답 1 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 · 「동작 방식 (4)」와 정답 4 에 잰 값을 덧붙임 | 잰 값(두 브라우저 — 정답 코드에서 A1 · A2 자리의 화면 색 `rgb(219, 234, 254)`, B1 · B2 는 흰색, `td` 의 배경 계산값은 투명. `col.x \|\| td, .note { … }` 는 규칙 목록에 남지 않고 `.note` 의 색이 그대로) | 고침 |
| `2-summary.md`:194 ~ 196 · 205 | 사실 | 「어디서 틀리나 6」 "위에 그려진다고 알려져 있다" · 보장의 칸 "(확인 필요)" → CSS 2 의 층 규칙과 잰 값 | CSS 2 「17.5.1 Table layers and transparency」 "The background set on an element in one of the layers will only be visible if the layers above it have a transparent background." · 「17.3」 "The background properties set the background for cells in the column, but only if both the cell and row have transparent backgrounds." · 잰 값(두 브라우저 — 열에 노랑, 그 열의 셀 하나에 초록을 주면 그 셀만 초록) | 고침 |
| `2-summary.md`:242 | 사실 | `colspan` 셀 "(확인 필요)" → 명세의 글 | Selectors 5 「9.1」 "If a cell element belongs to more than one column, it is represented by a selector indicating membership in any of those columns." | 고침 |
| `2-summary.md`:243 | 사실 | `<col>` 에 적용되는 속성 "정도로 제한된다 (확인 필요)" → 넷 · `border` 와 `visibility` 의 조건 | CSS 2 「17.3 Columns」 "The following properties apply to column and column-group elements: 'border' … only if 'border-collapse' is set to 'collapse' … 'background' … 'width' … 'visibility' … Other values for 'visibility' have no effect." | 고침 |
| `2-summary.md`:244 | 사실 | `:nth-col()` · `:nth-last-col()` "(확인 필요)" → 초안의 자리 · 두 브라우저는 받지 않음 | Selectors 5 「9.2」 · 「9.3」 · 잰 값(`CSS.supports('selector(:nth-col(1))')` 가 `false`) | 고침 |
| `2-summary.md`:245 | 사실 | 「하나가 무효면 목록 전체가 무효」에 `:is()` · `:where()` 안의 예외를 덧붙임(한 줄) | Selectors 4 「16.1」 "Note: Style rules still use the normal, unforgiving selector list behavior. `<forgiving-selector-list>` is used in :is() and :where() only." · 잰 값(두 브라우저 — `:is(col.x \|\| td, .note) { color: red }` 가 `.note` 를 빨갛게) | 고침 |
| `2-summary.md`:103 | 이해 | "`.col-demo .highlight-col` 은 자손 결합자다" → "자손 결합자(공백)를 쓴 선택자다"(선택자와 결합자를 가름) | 글의 용어 풀이 | 고침 |
| `2-summary.md`:158 | 이해 | "(4절)" → "(「동작 방식 (4)」)" — 「문법」 절에는 4절이 없다 | 글의 절 이름 | 고침 |
| `2-summary.md`:192 | 구조(제안) | 「어디서 틀리나 6」의 제목에 "(확인 필요)"가 남아 있다 — 본문은 출처와 잰 값으로 풀었고 제목은 바꾸지 못하는 자리다. 제목에서 표시를 떼는 안 | 위의 층 규칙 | 제안 |
| `2-summary.md`:85 | 사실 | Safari 가 `\|\|` 를 받는지 | 재지 못했다 · MDN 호환 자료에는 열 결합자의 항목이 없다(`css/selectors/column.json` 은 다단의 `::column` 의사 요소다) — 글에는 "Safari 는 재지 못했다"고 적었다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): `col.highlight-col td` 는 0개 · `.col-demo .highlight-col` 이 고르는 것은 `COL` · `<col>` 에 `color: red` 를 줘도 셀의 글자색은 검정(잰 값) · `colspan="2"` 뒤의 `td:nth-child(2)` 는 셋째 열의 셀(잰 값) · 무효인 선택자가 든 목록은 무효(Selectors 4 「3.9」 "a selector list containing an invalid selector is invalid") · 질문 1 ~ 7 의 답.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### typography/18-text-align-last

본 것: `2-summary.md` 247줄 · `1-question.md` 102줄 · `3-answer.md` 141줄(490줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:185 ~ 186 | 사실 | 「어디서 틀리나 4」 "마지막 줄이 몇 글자뿐이면 그 몇 글자가 상자 폭 전체로 벌어져 (원본에 근거 없음 — 추론)" → 낱말 사이가 벌어지고, 띄어쓰기 없는 낱말 하나뿐이면 벌어지지 않는다 | 잰 값(두 브라우저 — 폭 `300px`, `text-align-last: justify` 에서 「끝 줄」은 띄어쓰기 자리가 `270.6px`, 「끝이다」 · `end` 는 왼쪽에 붙고 오른쪽 빈자리 `255.8px` · `271.5px`) | 고침 |
| `3-answer.md`:54 ~ 56 | 질문정답 | 정답 6 의 본문 "짧은 마지막 줄의 글자 사이가 크게 벌어질 수 있다 (추론)" → 위와 같은 잰 값으로(제목은 그대로 — 질문은 "어떤 모양이 될 수 있나"라 띄어쓰기가 든 끝줄에서는 맞다) | 위와 같음 | 고침 |
| `2-summary.md`:60 · 206 · 238 | 사실 | 양쪽 정렬의 풀이 "글자 사이 간격을 늘려" · 보장의 칸 "(확인 필요)" → 줄 안의 간격 · 두 브라우저는 한국어 줄에서 띄어쓰기 자리만 벌림 | CSS Text 3 「text-justify」 "auto: The UA determines the justification algorithm to follow" · "inter-word … This behavior is typical for languages that separate words using spaces, like English or Korean." · 잰 값(두 브라우저 — 같은 문단을 왼쪽 정렬과 양쪽 정렬로 띄우면 음절의 폭은 `14.7px` 그대로, 띄어쓰기는 `4.5px` → `5.1px`. `text-justify: inter-character` 면 음절이 `14.9px`) | 고침 |
| `2-summary.md`:58 · `3-answer.md`:11 · 22 · 32 · 63 · 69 | 사실 | 데모와 정답 1 · 2 · 3 · 8 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 · 정답 7 에 계산값 | 잰 값(두 브라우저 — 줄마다 첫 글자와 끝 글자의 자리. 데모의 끝줄은 양쪽 빈자리 `26.2px`, `justify` 만 준 문단의 끝줄은 왼쪽 `0`, `<br>` 앞 줄과 끝줄은 오른쪽 `0`, 한 줄 문단은 양쪽 `175.7px`, 물려받은 `<p>` 의 계산값 `center`) | 고침 |
| `2-summary.md`:158 · 197 · 203 | 사실 | "애니메이션 안 됨"의 근거 "(원본 재료)" → 명세의 표기(`discrete`)와 잰 값 | CSS Text 3 「text-align-last」 "Initial: auto · Inherited: yes · Animation type: discrete" · 잰 값(두 브라우저 — `transition: all .3s` 를 건 문단에 마우스를 올리면 전환이 생기지 않고 끝줄이 곧바로 가운데) | 고침 |
| `2-summary.md`:207 | 사실 | 지원 "(확인 필요)" → 지원 판 | 호환 자료 `css/properties/text-align-last.json`(Chrome 47 · Firefox 49 · Safari 16) | 고침 |
| `2-summary.md`:246 | 사실 | `direction` · `dir` "(확인 필요)" → 잰 값 | 잰 값(두 브라우저 — `dir="rtl"` · `direction: rtl` 의 문단에서 `start` 는 오른쪽, `left` 는 왼쪽) | 고침 |
| `2-summary.md`:247 | 사실 | `text-justify` "명세가 있다 (확인 필요)" → 값 넷 · 지원 판 | CSS Text 3 「text-justify」 "Value: auto \| none \| inter-word \| inter-character" · 호환 자료 `css/properties/text-justify.json`(Firefox 55 · Chrome 145 · Safari 없음) | 고침 |
| `2-summary.md`:248 | 사실 | 세로쓰기 "(확인 필요)" → 잰 값 | 잰 값(두 브라우저 — `writing-mode: vertical-rl` 에서 `start` 는 위, `end` 는 아래) | 고침 |
| `2-summary.md`:249 | 사실 | 접두사 "기록이 있다 (확인 필요)" → Firefox 의 판 · Internet Explorer 의 제한 | 호환 자료(Firefox `-moz-` 12 ~ 53 · 접두사 없이 49 · IE "only supports `text-align-last` when `text-align` is set to `justify`") | 고침 |
| `2-summary.md`:250 | 사실 | 명세의 여덟째 값 `match-parent` 를 덧붙임 | CSS Text 3 "Value: auto \| start \| end \| left \| right \| center \| justify \| match-parent" · 호환 자료(Safari 16 뿐) · 잰 값(두 브라우저 — `CSS.supports('text-align-last', 'match-parent')` 가 `false`) | 고침 |
| `2-summary.md`:251 | 사실 | 명세의 `text-align` 은 단축 속성이고 브라우저는 그렇게 하지 않는다는 것을 덧붙임 | CSS Text 3 「text-align」 "This shorthand property sets the text-align-all and text-align-last properties … Values other than justify-all or match-parent are assigned to text-align-all and reset text-align-last to auto." · 잰 값(두 브라우저 — `text-align-last: center; text-align: justify` 의 계산값이 `center`, `text-align-all` 은 받지 않음) | 고침 |
| `2-summary.md`:252 | 사실 | `allow-discrete` 와 `@keyframes` 에서의 동작을 덧붙임 | CSS Transitions 2 "When values with a discrete animation type are transitioned, they flip at 50% progress." · 호환 자료 `transition-behavior`(Chrome 117 · Firefox 129 · Safari 17.4) · 잰 값(두 브라우저 — 1초 전환의 0.3초에는 앞 값, 0.6초에는 뒤 값. 애니메이션의 40% 와 60% 도 같다) | 고침 |
| `2-summary.md`:36 · 142 | 구조(제안) | 「이 주제가 답하려는 질문 4」와 문법 블록은 값을 일곱으로 적는다 — 명세의 여덟째 값 `match-parent` 는 「더 들어가면」에만 적었다. 두 브라우저가 받지 않는 값이라 본문에 올릴지는 정하는 안 | 위의 문법 대목 | 제안 |
| `2-summary.md`:60 · 250 | 사실 | Safari 의 한국어 양쪽 정렬 방식 · `match-parent` 의 동작 | Safari 는 재지 못했다 — 글에는 두 브라우저의 이름을 적어 범위를 좁혔다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 끝줄과 강제 줄바꿈 직전 줄이 대상(CSS Text 3 "how the last line of a block or a line right before a forced line break is aligned") · `auto` 는 `justify` 일 때 `start`("unless text-align-all is set to justify, in which case it is start-aligned") · 한 줄 문단은 `text-align-last` 를 따름(잰 값) · 상속(Inherited: yes) · 질문 1 ~ 5 · 7 · 8 의 답.

갈래별 수: 사실 12 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### typography/32-text-decoration-style

본 것: `2-summary.md` 226줄 · `1-question.md` 117줄 · `3-answer.md` 172줄(515줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:126 · `3-answer.md`:11 · 21 · 31 · 50 | 사실 | 데모와 정답 1 · 2 · 3 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 · 정답 5 에 잰 값 | 잰 값(두 브라우저 — 다섯 모양의 찍은 화면 · 모양만 준 단락은 `text-decoration-line: none` 에 선 없음 · 질문 2 · 3 의 계산값 `solid` · `transition: all .3s` 에 전환이 생기지 않고 곧바로 `wavy`) | 고침 |
| `2-summary.md`:180 ~ 181 | 사실 | 보장의 칸 "CSS 명세" 둘에 명세의 이름과 글을 적음 | CSS Text Decoration 3 · 4 "Value: solid \| double \| dotted \| dashed \| wavy · Initial: solid" · 「text-decoration」 "Omitted values are set to their initial values." | 고침 |
| `2-summary.md`:182 | 사실 | 세부 모양 "명세가 정하지 않는다 (확인 필요)" → 명세의 글과 잰 값 | CSS Text Decoration 4 "Values have the same meaning as for the border-style properties. wavy indicates a wavy line." · Backgrounds 3 "Note: There is no control over the spacing of the dots and dashes, nor over the length of the dashes." · 잰 값(18px 글자 — 점선은 Chrome 2px 점 · 2px 틈, Firefox 1px 점 · 1px 틈. 물결선의 높이는 7px 과 3px) | 고침 |
| `2-summary.md`:183 · `3-answer.md`:45 | 사실 | `wavy` 가 오류 표시의 관례라는 줄에 명세의 글을 덧붙임(정답 4 의 "추론" 표시는 「한눈에 구별된다」는 풀이에 그대로 둠) | CSS Text Decoration 4 「spelling-error」 "It is often rendered as a red wavy underline." | 고침 |
| `2-summary.md`:222 | 사실 | 부모의 선 "자식이 지우지는 못한다 (확인 필요)" → 잰 값 · 전해지지 않는 상자 | CSS Text Decoration 4 "text decorations are not propagated to any out-of-flow descendants, nor to the contents of atomic inline-level descendants such as inline blocks and inline tables." · 「text-decoration-style」 "affects all decorations originating from this element even if descendant boxes specify a different style." · 잰 값(두 브라우저 — 안쪽 `<span>` 에 `text-decoration: none` 이나 `solid` 를 줘도 물결선이 남고, `inline-block` 이면 선이 없다) | 고침 |
| `2-summary.md`:223 | 사실 | 선 여럿에 모양 하나 "(확인 필요)" → 잰 값 | 잰 값(두 브라우저 — `underline overline wavy` 의 찍은 화면에 물결선 둘) | 고침 |
| `2-summary.md`:224 ~ 225 | 사실 | 두께 · 색 · 밑줄의 거리 "(확인 필요)" → 명세의 자리와 지원 판 | CSS Text Decoration 4 「text-decoration」 "Value: `<'text-decoration-line'>` \|\| `<'text-decoration-thickness'>` \|\| `<'text-decoration-style'>` \|\| `<'text-decoration-color'>`" · 「text-underline-offset」 "which is not a sub-property of the text-decoration shorthand" · 호환 자료 `text-underline-offset`(Chrome 87 · Firefox 70 · Safari 12.1) | 고침 |
| `2-summary.md`:226 | 낡음 | 맞춤법 선은 "페이지의 CSS 가 아니라 브라우저가 따로 그린다 (확인 필요)" → 기본은 그렇고, 지금은 `::spelling-error` 로 페이지가 바꿀 수 있다 | CSS Text Decoration 4 「spelling-error」 "Its appearance is UA-defined, and may be platform-dependent." · Pseudo-Elements 4 "The ::spelling-error pseudo-element represents a portion of text that has been flagged by the user agent as misspelled." · 호환 자료 `css/selectors/spelling-error.json`(Chrome 121 · Safari 17.4 · Firefox 없음) · 잰 값(`CSS.supports('selector(::spelling-error)')` 가 Chrome 참 · Firefox 거짓) | 고침 |
| `2-summary.md`:227 | 사실 | 명세의 표기(`discrete`)와 `allow-discrete` 를 덧붙임 | CSS Text Decoration 4 "Animation type: discrete" · CSS Transitions 2(18 의 표와 같은 대목) · 잰 값(두 브라우저 — 1초 전환의 0.3초에는 `solid`, 0.6초에는 `wavy`) | 고침 |
| `2-summary.md`:228 | 사실 | 기본 스타일의 점선 밑줄을 덧붙임(「문법」 표의 "약어 · 용어 풀이"의 근거) | HTML 표준 렌더링 절 "abbr[title], acronym[title] { text-decoration: dotted underline; }" | 고침 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 상속되지 않음(Inherited: no) · 모양만으로는 선이 없음 · 뒤에 온 단축 속성이 모양을 `solid` 로 되돌림 · 부모의 모양은 자식의 값이 되지 않음(잰 값) · 질문 1 ~ 7 의 답.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### typography/33-text-decoration-thickness

본 것: `2-summary.md` 252줄 · `1-question.md` 112줄 · `3-answer.md` 169줄(533줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:105 · 207 · `3-answer.md`:23 | 사실 | 소수 두께 "반올림 방식은 구현마다 다를 수 있다 (확인 필요)" → 명세의 권고와 잰 값 · 「동작 방식 (3)」과 정답 1 에 "1.8px · 3.6px 은 계산한 값이고 화면에는 정수 픽셀"을 덧붙임 | CSS Text Decoration 4 「text-decoration-thickness」 "The UA should round the actual value to the nearest integer device pixel, and ensure it is at least one device pixel." · 잰 값(배율 1 — Chrome: `1.4px` → 1, `1.5px` · `1.8px` → 2, `3.6px` → 4. Firefox: `1.5px` · `1.8px` → 1, `3.6px` → 3. `0.4px` 은 둘 다 1) | 고침 |
| `2-summary.md`:205 | 사실 | `auto` 의 두께 "브라우저마다 다를 수 있다 (확인 필요)" → 명세의 글과 잰 값 | 같은 절 "auto: The UA chooses an appropriate thickness for text decoration lines" · 잰 값(같은 글꼴 DejaVu Sans, 18 · 36 · 72px — Chrome 1 · 3 · 7px, Firefox 1 · 1 · 3px) | 고침 |
| `2-summary.md`:206 | 사실 | `from-font` 에 값이 없을 때 "브라우저에 달렸다 (확인 필요)" → `auto` 처럼 동작 | 같은 절 "from-font: If the first available font has metrics indicating a preferred underline width, use that width, otherwise behaves as auto." · 잰 값(DejaVu Sans 72px — 두 브라우저 모두 3px) | 고침 |
| `2-summary.md`:61 · 68 · 124 · 138 · `3-answer.md`:29 · 39 · 162 | 사실 | 데모 둘 · 정답 2 · 3 · 풀이 요점의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | 잰 값(두 브라우저 — 두께만 준 줄은 선 없음 · 1 · 3 · 5px 의 찍은 화면 높이 · 호버 뒤 80ms 마다의 계산값이 Chrome `1px` · `1.833px` · `2.666px` · `3.499px` · `4px`, Firefox `1px` · `1.788px` · `2.615px` · `3.622px` · `4px`, 떼면 거꾸로) | 고침 |
| `2-summary.md`:249 | 사실 | 장식 전파의 두께 "(확인 필요)" → 명세의 글과 잰 값 · `em` · `%` 도 부모의 글자 크기로 | 같은 절 "affects all decorations originating from this element even if descendant boxes specify a different thickness" · 잰 값(두 브라우저 — 부모 5px, 안쪽 `<span>` 1px 이어도 그 아래 5px. 부모 20px 글자에 `0.1em` · `10%`, 안쪽 40px 글자 아래 2px) | 고침 |
| `2-summary.md`:250 | 사실 | 단축 속성이 두께를 포함 "한다고 알려져 있다 … 되돌아갈 수 있다 (확인 필요)" → 포함한다 · 되돌아간다 · 지원 판 | CSS Text Decoration 4 「text-decoration」(32 의 표와 같은 대목) · 호환 자료 `text-decoration` 의 `includes_thickness`(Chrome 87 · Firefox 70 · Safari 26.2) · 잰 값(두 브라우저 — `text-decoration-thickness: 5px; text-decoration: underline` 의 계산값 `auto`, `text-decoration: underline 3px` 은 3px) | 고침 |
| `2-summary.md`:251 | 사실 | 키워드와 길이 사이의 전환 "한 번에 바뀔 수 있다 (확인 필요)" → 잰 값 | 같은 절 "Animation type: by computed value" · 잰 값(두 브라우저 — `auto` 에서 `4px` 로는 전환이 생기지 않고 곧바로 `4px`) | 고침 |
| `2-summary.md`:252 | 사실 | 위치 · 색 · 모양의 속성 "(확인 필요)" → 명세의 자리 | CSS Text Decoration 4 의 세 속성 정의 | 고침 |
| `2-summary.md`:253 | 사실 | `text-decoration-skip-ink` "(확인 필요)" → 기본값의 뜻과 지원 판 | CSS Text Decoration 4 「text-decoration-skip-ink」 "Initial: auto" · "auto: UAs may interrupt underlines and overlines where the line would cross glyph ink" · 호환 자료(Chrome 64 · Firefox 70 · Safari 15.4) | 고침 |
| `2-summary.md`:254 | 사실 | 지원 판을 덧붙임 | 호환 자료 `css/properties/text-decoration-thickness.json`(Chrome 89 — 87 · 88 은 "has no effect unless `text-underline-offset`, `text-decoration-color`, or `text-decoration-style` are set to a non-initial value" · Firefox 70 · Safari 12.1 · `%` 는 Firefox 74 · Safari 17.4) | 고침 |
| `2-summary.md`:172 ~ 196 | 구조(제안) | 「어디서 틀리나」에 "두께를 먼저 쓰고 `text-decoration` 단축 속성을 뒤에 쓰면 두께가 `auto` 로 되돌아간다"를 올리는 안 — 32 의 「어디서 틀리나 2」(모양이 `solid` 로 돌아감)와 같은 꼴의 실수인데 여기서는 「더 들어가면」에만 있다 | 위의 단축 속성 대목과 잰 값 | 제안 |
| `2-summary.md`:152 | 사실 | 명세의 문법에 새로 든 `<line-width>`(thin · medium · thick) 값 — 글에는 적지 않았다 | CSS Text Decoration 4 "Value: auto \| from-font \| `<length-percentage>` \| `<line-width>`" · 잰 값(두 브라우저 — `CSS.supports('text-decoration-thickness', 'thin')` 가 `false`). 초안에만 있고 받는 브라우저를 찾지 못해 글은 그대로 두었다 | 확인하지 못함 |

문장 다듬기: 0줄.

맞다고 확인한 것(고치지 않음): 기본값 `auto` · 상속되지 않음 · `%` 는 `font-size` 기준("as a percentage of the used font-size") · `2px` · `0.1em` · `10%` 의 계산(18px 과 36px 에서 계산값 `2px` · `1.8px` / `3.6px` · `10%`) · 길이 사이의 전환은 사이 값을 거침 · 질문 1 ~ 8 의 답.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 15 를 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(명세와 MDN 호환 자료)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 와 Firefox 162 에서 새로 쟀다. 인용한 대목은 모두 있었다. 아래 네 가지는 넓거나 잰 조건이 글의 코드와 달라 고쳤다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `18-text-align-last/2-summary.md`:252 · `32-text-decoration-style/2-summary.md`:227 | 사실 | `allow-discrete` 를 주면 "전환 시간의 절반이 지날 때" 바뀐다 → 진행이 절반에 이를 때(`linear` 면 시간의 절반, 기본값 `ease` 면 0.3 쯤) | CSS Transitions 2 "they flip at 50% progress" — 시간이 아니라 진행이다 · 잰 값(두 브라우저 — 1초 전환과 1초 `@keyframes` 를 5ms 마다 봤을 때 바뀐 자리가 `linear` 500ms · `ease` 295ms · `ease-in` 660ms · `ease-out` 345ms). 앞의 잰 값은 `linear` 로만 잰 것이었다 | 고침 |
| `18-text-align-last/2-summary.md`:60 · 186 · 206 · `3-answer.md`:56 | 사실 | "한국어 줄에서" 띄어쓰기 자리만 벌린다 → 한글과 띄어쓰기로 된 줄로 좁히고, 한자가 섞인 줄의 차이를 덧붙임 | 잰 값(폭 `300px`, `text-align-last: justify` 의 「끝漢字다」 — Chrome 159 는 한자 둘레가 벌어져 오른쪽 빈자리 `0`, Firefox 162 는 벌어지지 않고 `238.6px`. `lang="ko"` 를 줘도 같다) | 고침 |
| `33-text-decoration-thickness/2-summary.md`:124 | 사실 | 호버 동안의 계산값 `1.8px` · `2.6px` · `3.5px` 안팎 → `2.2px` · `3.4px` · `3.9px`(뗄 때 `2.8px` · `1.6px` · `1.1px`) | 앞의 값은 `linear` 로 잰 것인데 글의 코드는 속도 곡선을 적지 않아 `ease` 다. 글의 데모를 그대로 띄워 0 · 75 · 150 · 225 · 300ms 에서 새로 쟀다(두 브라우저가 같다) | 고침 |
| `59-combinator-column/2-summary.md`:205 | 사실 | 열의 배경은 "셀과 행의 배경이" 투명할 때에만 보인다 → 행 묶음도 더함 | CSS 2 「17.5.1」의 층(열 위에 행 묶음 · 행 · 셀) · 잰 값(두 브라우저 — `tbody` 에 초록을 주면 열의 노랑이 가려진다) | 고침 |
| `32-text-decoration-style/2-summary.md`:88 | 구조(제안) | 단축 속성에 모양을 함께 적는 꼴(`text-decoration: underline wavy`)을 Safari 는 접두사 없이 26.2 부터 받는다는 줄을 「더 들어가면」에 더하는 안 | 호환 자료 `text-decoration` 의 `includes_color-and-style`(Chrome 57 · Firefox 6 · Safari 26.2, `-webkit-` 는 8) | 제안 |

이 묶음 밖에서 본 것(고치지 않음): `box-model/37-border-bottom-style/3-answer.md`:27 의 "1초의 절반(0.5초) 지점에서"도 같은 까닭으로 맞지 않는다 — 그 질문의 `transition: all 1s` 는 `ease` 라 0.3초쯤이다.

### 묶음 15 의 합계와 다음 묶음에 알릴 것

다섯 주제 2,588줄. 고침 — 사실 43 · 질문정답 3 · 낡음 2 · 이해 2 · 문장 0. 구조 제안 4. 확인하지 못함 3(모두 Safari 나 초안에만 있는 값이라 글에는 범위를 좁혀 적었다). 퀴즈 질문의 글은 한 곳(58 의 질문 5)을 고쳤다.

- **"원본 예제의 두 규칙이 다툰다"는 풀이는 두 규칙이 같은 속성을 정하는지 본다** — 58 의 `.gen-demo p` 는 `color` 를 정하지 않아 명시도로 이길 다툼이 없었다. 결합자 · 선택자 글의 "명시도로 이긴다"는 질문은 정답 코드의 선언을 나란히 놓고 본다.
- **"몇 글자가 폭 전체로 벌어진다"는 양쪽 정렬의 풀이는 띄어쓰기가 있는지에 달렸다** — Chrome · Firefox 는 한글로 된 줄에서 띄어쓰기 자리만 벌려(한자가 섞이면 Chrome 은 한자 옆도 벌린다), 낱말 하나뿐인 줄은 `justify` 여도 벌어지지 않는다. `text-align` · `text-justify` · `letter-spacing` 의 글에서 같은 풀이가 나올 수 있다.
- **"애니메이션 가능: False"는 명세의 `discrete` 다** — 전환은 기본으로는 시작되지 않고, `transition-behavior: allow-discrete` 나 `@keyframes` 에서는 진행의 절반에서 한 번에 바뀐다(시간의 절반이 아니다 — 기본값 `ease` 면 시간의 0.3 쯤이다). 원본 데이터의 `False` 를 "어떤 방법으로도 움직이지 않는다"로 넓혀 쓴 줄이 있는지 본다.
- **명세의 단축 속성과 브라우저의 단축 속성이 다를 수 있다** — 명세의 `text-align` 은 `text-align-last` 를 되돌리지만 두 브라우저는 되돌리지 않고, `text-decoration` 은 명세대로 두께를 `auto` 로 되돌린다. "단축 속성이 되돌린다 · 되돌리지 않는다"는 줄은 계산값으로 잰다.
- 길이의 계산값과 화면에 그려진 픽셀은 다르다 — 밑줄의 소수 두께를 Chrome 은 반올림에 가깝게, Firefox 는 내림에 가깝게 그렸다(잰 몇 값에서). 선의 두께 · 모양은 공백 문자만 든 줄을 찍어 픽셀 줄 수를 세면 글자의 획과 섞이지 않는다. 브라우저 사이를 견줄 때는 글꼴 파일을 페이지에 넣어 같은 글꼴로 맞춘다(기본 글꼴이 서로 달랐다).
- Selectors 4 초안에서 Level 5 로 옮겨진 것이 더 있다 — 열 결합자와 `:nth-col()` 말고도 `:blank` · 시간 차원 의사 클래스(`:current` · `:past` · `:future`) · `:local-link`. "Level 4 초안에 있다"는 줄은 두 초안의 변경 기록과 견준다.

## 묶음 16 (typography 36 · 37 · 39 · 43 · 45) — 기준 `a7337ca9d`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 통과, sync 테스트 35 는 첫 번에 한 건이 떨어지고 이어서 세 번 돌려 모두 통과(글과 무관한 시간 재는 시험). 생성 문서 `--check` 통과.

어떻게: 명세(CSSWG 편집자 초안 — Text Decoration 3(2025-12-16) · 4(2026-08-17) · Text 3(2026-12-29) · Inline Layout 3(2026-12-18) · Backgrounds 3(2026-12-30) · HTML 표준의 렌더링 절)와 MDN 호환 자료, PEP 8 · Google JavaScript 스타일 가이드 · Effective Go 를 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 잰 값은 Chrome 159 와 Firefox 162 에서 쟀다(화면 없이 띄워 계산값 · `CSS.supports` · 글자마다의 자리 · 찍은 화면의 픽셀을 봤다 — 화면 배율 1). 강조 마크와 그림자는 같은 글을 값만 바꿔 나란히 찍고 마크 · 그림자가 있는 자리의 픽셀을 견줬다. `initial-letter` 는 Firefox 가 받지 않아 Chrome 에서만 쟀다. Safari 는 재지 못했다. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 봤다.

### typography/36-text-emphasis-style

본 것: `2-summary.md` 254줄 · `1-question.md` 109줄 · `3-answer.md` 159줄(522줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:24 · 74 · 143 · 165 · `1-question.md`:103 | 사실 | 채워진 점(`filled dot`)의 마크를 `●` 로 그림 → `•`(작은 점). `●` 는 `circle` 이다. 문법 절에 두 모양의 차이를 한 줄 덧붙임. 실습의 확인 방법도 `•(작은 점)` 으로 | CSS Text Decoration 3 「text-emphasis-style」 "The filled dot is U+2022 '•' … The filled circle is U+25CF '●'" · 잰 값(두 브라우저 — 20px 글자에서 `dot` 의 폭 3px 안팎, `filled circle` 9px 안팎) | 고침 |
| `2-summary.md`:253 | 사실 | "마크가 위쪽에 붙으면 줄 간격이 좁을 때 윗줄과 겹쳐 보일 수 있어 (확인 필요)" → 마크가 붙은 줄이 높아진다(겹치지 않고 줄 간격이 들쭉날쭉해진다) | 같은 명세 "The effect of emphasis marks on the line height is the same as for ruby text" · 잰 값(두 브라우저 — `line-height: 1` · 20px, 둘째 줄의 두 글자에만 마크 → 첫 줄과 둘째 줄 사이 20px → 30px. `line-height: 2` 는 그대로) | 고침 |
| `2-summary.md`:92 · 93 · 206 · `3-answer.md`:21 · 26 | 사실 | "문자열은 첫 문자만 쓰인다 — 명세가 「잘라야 한다」인지 확인 필요" → 명세는 잘라 쓰거나 무시해도 된다고만 적고, 두 브라우저는 첫 글자만 쓴다 | 같은 절 "Authors should not specify more than one character in <string>. The UA may truncate or ignore strings consisting of more than one grapheme cluster." · 잰 값(두 브라우저 — `'★☆'` 와 `'★'` 의 마크가 픽셀까지 같음 · Firefox 는 계산값도 `"★"`) | 고침 |
| `2-summary.md`:130 ~ 132 · 207 · 254 · `3-answer.md`:41 · 43 | 사실 | "애니메이션 가능 여부가 `False`" → 명세의 `discrete` 를 덧붙이고, `transition: all 1s` 에서 전환이 시작되지 않음을 잰 값으로. `allow-discrete` · `@keyframes` 에서는 진행의 절반에서 한 번에 바뀐다는 줄을 「더 들어가면」에 더함 | 같은 절 "Animation type: discrete" · 잰 값(두 브라우저 — 전환 0개 · 계산값 곧바로 `circle`. `allow-discrete` 는 전환 1개, `@keyframes` 는 490ms 에 `dot` · 510ms 에 `circle`) · 호환 자료 `transition-behavior`(Chrome 117 · Firefox 129 · Safari 17.4) | 고침 |
| `2-summary.md`:249 | 사실 | 채움만 적으면 "가로쓰기에서는 `circle` … 알려져 있다 (확인 필요)" → 명세와 Firefox 는 그렇고 Chrome 은 가로쓰기에서 `open dot` | 같은 절 "If only filled or open is specified, the shape keyword computes to circle in horizontal typographic modes and sesame in vertical typographic modes" · 잰 값(Firefox `open` → `open circle`, Chrome `open` → `open dot` 이고 찍은 마크도 `open dot` 과 같음. 세로쓰기는 둘 다 `open sesame`) | 고침 |
| `2-summary.md`:200 · 218 | 사실 | "다른 속성(예: 색이나 투명도 쪽)으로 꾸며야 한다 (원본에 근거 없음 — 추론)" → `text-emphasis-color` 를 `transparent` 에서 색으로 | CSS Text Decoration 3 「text-emphasis-color」 "Animation type: by computed value type" · 잰 값(두 브라우저 — 1초 전환의 250 · 500ms 에서 `rgba(255, 0, 0, 0.25)` · `rgba(255, 0, 0, 0.5)`) | 고침 |
| `2-summary.md`:205 · 208 | 사실 | 표의 "CSS 명세의 규칙으로 보인다 (확인 필요)" · "렌더 실측 아님" → 명세의 글과 잰 크기 | 같은 절 "If a shape keyword is specified but neither of filled nor open is specified, filled is assumed" · "The marks should be drawn using the element's font settings … and the size scaled down 50%. … the UA may opt to use a font known to be good for emphasis marks, or the marks may instead be synthesized by the UA" | 고침 |
| `2-summary.md`:250 | 사실 | 단축 속성 "(확인 필요)" → 위치는 단축 속성에 들지 않음 | 「text-emphasis」 "Note that text-emphasis-position is not reset in this shorthand" · 잰 값(두 브라우저 — `text-emphasis-position: under right` 뒤에 `text-emphasis: dot` 을 써도 위치의 계산값이 `under` 그대로) | 고침 |
| `2-summary.md`:251 | 사실 | 공백 · 문장부호 "(확인 필요)" → 명세의 규칙과 잰 값 | 같은 절 "emphasis marks are not drawn for: Word separators … Punctuation — specifically, any characters that belong to the Unicode P* general category and do not NFKD normalize to any of the following symbols: # % … & @ …" · 잰 값(두 브라우저 — `가 나,다.라!마#바` 에서 마크 일곱 개 — 한글 여섯 자와 `#`) | 고침 |
| `2-summary.md`:252 | 낡음 | 접두어 "필요했던 때가 있다 (확인 필요)" → 판 번호 | 호환 자료 `text-emphasis-style`(Chrome 25 `-webkit-` · 99 접두어 없이, Firefox 46, Safari 7) | 고침 |
| `2-summary.md`:78 · `3-answer.md`:11 · 32 · 49 · 56 | 사실 | 「동작 방식 (2)」 · 정답 1 · 3 · 5 · 6 의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — `dot` · `filled dot` 의 계산값 모두 `dot` 이고 마크가 픽셀까지 같음 · `span` 의 계산값 `open circle` · `open '★'` · `filled open dot` · `dot circle` 은 `CSS.supports` 가 `false` · `circle open` 의 계산값 `open circle`) | 고침 |
| `2-summary.md`:21 | 이해 | 비유 표 "위 문단에서 찍은 도장이 아래 줄에도 이어짐 = 상속" → "문단에 찍기로 한 도장이 그 안의 낱말에도 이어짐" — 상속은 다음 줄 · 다음 문단이 아니라 안쪽 요소로 간다 | 글의 「동작 방식 (4)」와 맞춤 | 고침 |
| `2-summary.md`:118 | 구조(제안) | 「(5) 애니메이션 불가 — 모양은 한순간에 바뀐다」의 제목을 "중간 모양이 없다"는 뜻으로 바꾸는 안 — `@keyframes` · `allow-discrete` 로는 (끊겨서) 바뀌므로 "불가"가 넓다 | 위 `discrete` 의 대목 | 제안 |
| — | — | Safari 가 여러 글자 문자열을 자르는지 · 채움만 적었을 때 무슨 모양인지 | Safari 를 재지 못함 — 글에는 Chrome · Firefox 로 좁혀 적었다 | 확인하지 못함 |

갈래별 수: 사실 10 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### typography/37-text-emphasis-color

본 것: `2-summary.md` 255줄 · `1-question.md` 110줄 · `3-answer.md` 154줄(519줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:93 · 103 · 105 · 106 · `1-question.md`:50 · `3-answer.md`:55 | 질문정답 | 「동작 방식 (3)」의 예가 안쪽 `span` 에 단축 속성 `text-emphasis: filled circle` 로 모양을 주고 "부모의 파랑을 물려받는다"고 적음 → `text-emphasis-style: filled circle` 로 바꾸고, 단축 속성으로 주면 색이 `currentcolor` 로 되돌려져 물려받지 못함을 덧붙임. 질문 6 의 "모양만 주면"도 "`text-emphasis-style` 로 모양만 주면"으로 — 앞의 글대로면 답이 주는 방법에 따라 둘로 갈리고, 글의 「어디서 틀리나 2」와도 어긋난다 | CSS Text Decoration 3 「text-emphasis」 "Omitted values are set to their initial values" · 잰 값(두 브라우저 — 부모 `text-emphasis-color: #3b82f6`, `span` 에 `text-emphasis: filled circle` → 계산값 `rgb(17, 24, 39)`(글자색) 이고 찍은 화면에 파랑 없음 · `text-emphasis-style: filled circle` → `rgb(59, 130, 246)` 이고 파란 마크) | 고침 |
| `2-summary.md`:159 · 172 · `3-answer.md`:36 · 71 | 이해 | 모양은 "`text-emphasis` 로 줘야" · "반드시 `text-emphasis` 와 짝으로" → `text-emphasis-style` 로도 된다는 것을 덧붙임(36 의 글 · 위 고침과 맞춤) | 잰 값(위와 같음) | 고침 |
| `2-summary.md`:254 | 사실 | `currentcolor` 의 상속 "…따른다고 알려져 있다 (확인 필요)" → 명세의 글과 잰 값 | 「text-emphasis-color」 "currentcolor keyword computes to itself and is resolved to the value of color after inheritance is performed" · 잰 값(두 브라우저 — 빨간 글자의 부모에 마크, 안쪽 `span` 의 글자색만 파랑 → `span` 의 계산값 `rgb(0, 0, 255)` 이고 찍은 마크도 파랑) | 고침 |
| `2-summary.md`:253 · 255 | 사실 | 위치 · 한중일 관습의 "(확인 필요)" → 명세의 글 | 「text-emphasis-position」 "Initial: over right" · 「Emphasis Marks」 "East Asian documents traditionally use small symbols next to each glyph to emphasize a run of text" · 관습의 표(일본어 · 한국어 over, 중국어 under) | 고침 |
| `2-summary.md`:210 ~ 213 | 사실 | 표의 "(원본 재료 기준)" · "(확인 필요)" → 명세의 속성 정의 표와 글 | 「text-emphasis-color」 "Initial: currentcolor · Inherited: yes · Animation type: by computed value type" | 고침 |
| `2-summary.md`:252 | 낡음 | 접두사 "먼저 지원되었다 (확인 필요)" → 판 번호 | 호환 자료 `text-emphasis-color`(Chrome 25 `-webkit-` · 99, Firefox 46, Safari 7) | 고침 |
| `2-summary.md`:123 · 137 · 185 · `3-answer.md`:11 · 21 · 32 · 62 | 사실 | 데모 · 정답 1 · 2 · 3 · 7 의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 잰 값 | 잰 값(두 브라우저 — 데모 둘째 줄의 마크 `rgb(59, 130, 246)` · 색 뒤의 단축 속성 → 계산값이 글자색 · 색만 준 줄은 모양 `none` · 0.3초 전환의 75 · 150ms 에서 `rgb(190, 124, 131)` · `rgb(223, 87, 89)`) | 고침 |

갈래별 수: 사실 4 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### typography/39-tab-size

본 것: `2-summary.md` 240줄 · `1-question.md` 109줄 · `3-answer.md` 169줄(518줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:57 · 174 · 175 · 192 · 235 | 사실 | 탭 위치 "…건너뛴다는 설명이 흔하다 (확인 필요)" → 명세의 규칙과 잰 값. 「동작 방식 (1)」에 "줄 맨 앞의 탭 이야기"라는 다리를 한 줄 더함 | CSS Text 3 「White Space Processing」 "each preserved tab is rendered as a horizontal shift that lines up the start edge of the next glyph with the next tab stop. If this distance is less than 0.5ch, then the subsequent tab stop is used instead. Tab stops occur at points that are multiples of the tab size from the starting content edge of the preserved tab's nearest block container ancestor" · 잰 값(두 브라우저 — `tab-size: 4` 에서 `ab` · `abc` 뒤 글자는 공백 4개 자리, `abcd` · `abcde` 뒤는 8개 자리 · `padding-left: 10px` 이면 10px 만큼 밀림 · `tab-size: 20px` · 글자 10px 에서 18px 자리의 탭 뒤 글자는 40px 자리) | 고침 |
| `2-summary.md`:141 · 190 | 사실 | 값을 `<integer>` 로만 적음 → 지금의 명세는 `<number>`(소수도 받음) · 음수 무효를 한 줄 더함 | 「tab-size」 "Value: <number [0,∞]> \| <length [0,∞]>" · 잰 값(두 브라우저 — `2.5` 의 계산값 `2.5`, 탭이 공백 2.5개 너비) | 고침 |
| `2-summary.md`:238 | 사실 | `letter-spacing` · `word-spacing` "명세 세부를 봐야 한다 (확인 필요)" → 더해진다 | 같은 절 "as a multiple of the advance width of the space character (U+0020) … including its associated letter-spacing and word-spacing" · 잰 값(두 브라우저 — `tab-size: 4` 에 `letter-spacing: 3px` → +12px, `word-spacing: 5px` → +20px) | 고침 |
| `2-summary.md`:182 | 사실 | "언어마다 관례가 다르다 (확인 필요)" → 세 언어의 글 | PEP 8 "Use 4 spaces per indentation level" · Google JavaScript Style Guide "+2 spaces" · Effective Go "We use tabs for indentation and gofmt emits them by default" | 고침 |
| `2-summary.md`:188 · 189 · 191 | 사실 | 표의 "(원본 재료)" · "(확인 필요)" → 명세의 표와 HTML 표준 | 「tab-size」 "Initial: 8 · Inherited: yes · Animation type: by computed value type" · HTML 표준 렌더링 절 "listing, plaintext, pre, xmp { font-family: monospace; white-space: pre; }" | 고침 |
| `2-summary.md`:236 | 사실 | 음수 "(확인 필요)" → 무효 | 같은 절 "Negative values are not allowed" · 잰 값(두 브라우저 — `-1` · `-4px` · `50%` 는 `CSS.supports` 가 `false`) | 고침 |
| `2-summary.md`:237 | 낡음 | `-moz-tab-size` "이야기가 있다 (확인 필요)" → 판 번호 | 호환 자료 `tab-size`(Firefox 4 `-moz-` · 91 접두사 없이, Chrome 21, Safari 7 · 길이 값 Chrome 42 · Firefox 53 · Safari 13.1) · 잰 값(Firefox 162 는 `-moz-tab-size` 도 받음) | 고침 |
| `2-summary.md`:239 · 240 | 사실 | `pre-line` · `<textarea>` 의 "(확인 필요)" → 잰 값 | CSS Text 3 의 `white-space` 표(`pre-line` 은 공백과 탭 Collapse) · HTML 표준 "textarea { white-space: pre-wrap; }" · 잰 값(두 브라우저 — `pre-line` · `nowrap` 은 탭이 접힘, `pre-wrap` · `break-spaces` 는 남음 · 입력 칸의 내용 폭이 `tab-size` 2 · 4 · 8 에 20 · 33 · 59px) | 고침 |
| `2-summary.md`:71 · 90 · 108 · 129 · 143 · `3-answer.md`:11 · 21 · 31 | 사실 | 데모 · 정답 1 · 2 · 3 의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — 데모의 줄이 공백 2 · 4개 자리와 32 · 64px 자리에서 시작 · 정답 1 의 `b` 는 공백 8개 자리 · `<div>` 의 `x	y` 는 `x y` 와 같은 자리 · `tab-size: 4` 는 14px → 28px 에서 28px → 56px, `56px` 은 그대로 · `2` → `8` 전환의 절반에서 계산값 `5`) | 고침 |
| `3-answer.md`:159 · 161 | 사실 | 풀이 요점의 "(원본에 근거 없음 — 추론)" 둘 → 잰 값. `<pre>` 안의 주석은 "공백 처리가 엉킬 수 있다" → 주석 줄의 앞뒤 줄바꿈이 남아 빈 줄이 하나 생긴다 | 잰 값(두 브라우저 — 값을 주지 않은 `<pre>` 의 계산값 `8` · 두 줄짜리 `<pre>` 의 가운데에 주석 한 줄을 넣으면 세 줄 높이) | 고침 |
| `2-summary.md`:131 | 구조(제안) | 문법 블록의 `<integer> \| <length>` 를 명세의 `<number> \| <length>` 로 바꾸고 「(1) 정수 값」의 제목을 "수 값"으로 바꾸는 안 — 질문과 정답이 "정수"로 묻고 있어 본문은 한 줄만 덧붙였다 | 위 `<number>` 의 대목 | 제안 |

갈래별 수: 사실 9 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

호환 자료와 다르게 잰 곳: 호환 자료의 `tab-size.is_animatable` 은 Chrome 을 `false` 로 적지만, Chrome 159 에서 `tab-size` 의 전환은 중간값(`3.5` · `5` · `6.5`)을 거쳤다 — 글의 "애니메이션 가능"은 그대로 두었다.

### typography/43-text-shadow

본 것: `2-summary.md` 261줄 · `1-question.md` 123줄 · `3-answer.md` 182줄(566줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:116 · 185 ~ 187 · `3-answer.md`:63 · 64 | 사실 | 오프셋 0 에 흐림 없는 그림자가 "완전히 숨는다" · "아무것도 보이지 않는다" → 그림자로 보이는 것은 없지만 글자 가장자리의 반투명한 픽셀에 색이 옅게 비친다 | 잰 값(두 브라우저 — 100px 굵은 `I` 에 `text-shadow: 0 0 red` 를 준 것과 안 준 것을 견주면 Chrome 146 · Firefox 163 픽셀이 다르고 색 차이는 채널 값 44 · 50 까지) | 고침 |
| `2-summary.md`:257 | 낡음 | "`text-shadow` 에는 spread 와 `inset` 이 없다 (확인 필요)" → Level 3 은 없고 Level 4 초안은 둘을 더했으며 두 브라우저는 받지 않는다 | CSS Text Decoration 3 "(But note that spread values and the inset keyword are not allowed.)" · Level 4 편집자 초안(2026-08-17) "Value: none \| <shadow>#" 와 변경 기록 "Added spread distance and inset to text-shadow" · 잰 값(두 브라우저 — `2px 2px 2px 2px red` · `inset 2px 2px red` 는 `CSS.supports` 가 `false`) | 고침 |
| `2-summary.md`:215 · 259 | 사실 | 흐림 "명세는 근사만 정하고 … (확인 필요)" · "표준편차를 흐림 반경의 절반쯤 (확인 필요)" → 명세의 글과 잰 범위 | CSS Backgrounds 3 「Blurring Shadow Edges」 "The exact algorithm is not defined; however the resulting shadow must approximate (with each pixel being within 5% of its expected value) the image that would be generated by applying to the shadow a Gaussian blur with a standard deviation equal to half the blur radius" · 잰 값(두 브라우저가 같음 — 100px 굵은 `I` 의 그림자 가장자리 밖으로 색이 남는 범위가 흐림 `10px` 에 11px, `20px` 에 24px) | 고침 |
| `2-summary.md`:256 · 258 | 사실 | 색의 자리 · 음수 흐림의 "(확인 필요)" → 명세와 잰 값 | CSS Text Decoration 3 "Value: none \| [ <color>? && [ <length>{2} <length [0,∞]>? ] ]#" · CSS Backgrounds 3 "Specifies the blur radius. Negative values are invalid." · 잰 값(두 브라우저 — `#000 2px 2px` 는 받고 `2px #000 2px` · `2px 2px -1px red` 는 받지 않음) | 고침 |
| `2-summary.md`:260 | 사실 | 개수가 다른 목록의 보간 "(확인 필요)" → 명세의 규칙과 잰 값 | CSS Backgrounds 3 "treating none as a zero-item list and appending blank shadows (transparent 0 0 0 0) … to match the longer list" · 잰 값(두 브라우저 — `none` → `4px 8px 12px red` 의 절반에서 `rgba(255, 0, 0, 0.5) 2px 4px 6px` · 한 장 → 두 장의 절반에서 둘째 장 `rgba(0, 0, 255, 0.5) 5px 10px 4px`) | 고침 |
| `2-summary.md`:261 | 사실 | 그리는 비용 "(확인 필요)" → Firefox 의 흐림 상한과 잰 값. 버벅임은 재지 않았다고 적음 | 호환 자료 `text-shadow` 의 주석 "From Firefox 4, the blur radius is capped at 300 for performance reasons." · 잰 값(두 브라우저 — 흐림 `300px` 과 `600px` 을 찍은 화면이 픽셀까지 같음) | 고침 |
| `2-summary.md`:98 · 206 · 207 · 212 ~ 214 · `3-answer.md`:32 · 71 | 사실 | "CSS 명세의 규칙 — 원본에는 없는 서술" · "CSS 명세 기준" 으로만 적은 곳에 명세의 이름과 글 · 잰 값을 붙임 | CSS Text Decoration 3 「text-shadow」 "The shadow effects are applied front-to-back: the first shadow is on top. … they never overlay the text itself" · "Like box-shadow, text shadows do not influence layout, and do not trigger scrolling" · "Note: The painting order of shadows defined here is the opposite of that defined in the 1998 CSS2 Recommendation" · CSS Backgrounds 3 "omitted colors default to currentColor" · 잰 값(두 브라우저 — 그림자를 줘도 요소의 폭 · 높이가 같음 · 60px 박스 밖 100px 자리에 그림자가 그려지고 `overflow: hidden` 이면 그려지지 않음) | 고침 |
| `2-summary.md`:99 · 125 · 140 · 179 · `3-answer.md`:13 · 26 · 38 | 사실 | 데모 · 정답 1 · 2 · 3 의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — `3px 3px` 의 계산값 `rgb(0, 0, 128) 3px 3px 0px` · 세 색 그림자는 `I` 의 오른쪽 옆 세 픽셀이 빨강 · 파랑 · 초록(오프셋 10 · 20 · 30px 이면 10px 띠 셋) · 두 `p` 는 `rgb(128, 128, 128) 1px 1px 0px`, `span` 은 `none` · 쉼표 없는 목록은 `CSS.supports` 가 `false`) | 고침 |
| `3-answer.md`:60 | 구조(제안) | 정답 6 의 제목 「아무것도 보이지 않는다」를 "그림자로 보이는 것이 없다"로 바꾸는 안 — 본문에는 가장자리에 옅게 비친다는 줄을 더했다 | 위 첫 줄의 잰 값 | 제안 |
| `2-summary.md`:164 | — | 색을 뺀 그림자가 Safari 에서도 글자색인지 — 호환 자료의 Safari 주석 "any shadows that do not explicitly specify a color are transparent" 는 판 번호가 없다 | Safari 를 재지 못함 — 글은 그대로 두었다 | 확인하지 못함 |
| `2-summary.md`:261 | — | 그림자가 많을 때 애니메이션이 버벅이는 정도 | 재지 않음 — 글에 그렇게 적었다 | 확인하지 못함 |

갈래별 수: 사실 7 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### typography/45-initial-letter

본 것: `2-summary.md` 216줄 · `1-question.md` 98줄 · `3-answer.md` 148줄(462줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:104 · 105 · `3-answer.md`:51 | 사실 | "「3줄 높이」 = 그 줄 높이 3개" 로만 읽히던 크기 → 글자의 위 끝은 첫 줄 대문자의 위 끝, 아래 끝은 셋째 줄의 기준선이고, 줄 셋보다 작다는 줄을 더함. 첫 글자에 `font-size` 를 줘도 거의 그대로라는 것도 | CSS Inline Layout 3 「Font Sizing of Initial Letters」 "For an N-line drop initial in a Western script, the cap-height of the letter needs to be (N – 1) times the line-height, plus the cap-height of the surrounding text" · 잰 값(Chrome 159 — 16px · `line-height: 1.6`(25.6px) 에서 3줄 `L` 의 높이 61px(본문 `L` 은 12px), `line-height: 2.4` 에서 86px, 2줄은 36px · `::first-letter` 에 `font-size: 40px` → 61px, `10px` → 58px) | 고침 |
| `2-summary.md`:115 · 162 · 164 · 177 · 212 · `3-answer.md`:12 · 63 | 낡음 | 지원 "브라우저 지원 확인 필요" · "엔진마다 다름 (확인 필요)" · 접두사 "시기가 있다 (확인 필요)" → Chrome · Edge 110 부터, Firefox 는 지원하지 않음, Safari 는 9 부터 지금까지 `-webkit-` 로만 | 호환 자료 `initial-letter`(Chrome 110 · Firefox `false` · Safari 9 `-webkit-`, 주석 "See bug 229090 for the unprefixed property") · 잰 값(Firefox 162 — `CSS.supports('initial-letter', '3')` 이 `false`, 정답 코드의 첫 글자는 굵고 여백만 있는 보통 크기 · Chrome 159 는 `-webkit-initial-letter` 를 받지 않음) | 고침 |
| `2-summary.md`:141 · 158 · 176 · `3-answer.md`:57 | 사실 | "애니메이션할 수 없다" → 원본 데이터의 값임을 밝히고, 명세 초안의 표는 다르게 적으며 Chrome 에서는 `::first-letter` 에 건 전환이 시작되지 않음을 덧붙임 | 「initial-letter」 "Animation type: by computed value type" · 잰 값(Chrome 159 — `::first-letter` 에 `transition: initial-letter 1s` 를 걸고 `1` → `3` 으로 바꾸면 전환 0개 · 계산값 곧바로 `3`) | 고침 |
| `2-summary.md`:81 · `3-answer.md`:23 · 27 | 사실 | `3 2` 의 "…올라간다고 읽을 수 있다(원본에 근거 없음 — 추론)" → 명세의 글과 잰 값 | 같은 절 "initial-letter: 3 2 — Represents a sunken initial 3 lines high, 2 lines deep" · 잰 값(Chrome 159 — 본문 첫 줄 위에 한 줄 자리가 생기고, 본문 2줄만 글자 옆으로 밀림) | 고침 |
| `2-summary.md`:138 | 사실 | 값의 범위가 없던 것 → 두 숫자 모두 1 이상 · 싱크는 정수만 | 같은 절 "Value: normal \| <number [1,∞]> <integer [1,∞]> \| <number [1,∞]> && [ drop \| raise ]?" · 잰 값(Chrome 159 — `0.5` · `3 0` · `3 2.5` 는 `false`, `2.5` 는 `true`) | 고침 |
| `2-summary.md`:168 | 사실 | 짧은 단락 "모양이 어색해진다(원본에 근거 없음 — 추론)" → 다음 블록의 글줄이 글자를 비켜 흐른다 | 「Short paragraphs with initial letters」 "the initial letter's top alignment is still honored, and its exclusion area continues into any subsequent blocks" · 잰 값(Chrome 159 — 한 줄짜리 단락 뒤 단락의 첫 두 줄이 글자 폭만큼 들어간 자리에서 시작) | 고침 |
| `2-summary.md`:210 · 211 | 사실 | 싱크의 생략 · `drop` · `raise` 의 "(확인 필요)" → 명세의 글과 잰 값 | 같은 절 "If the initial letter sink value is omitted, drop is assumed" · "drop: Computes to an initial letter sink equal to the initial letter size floored to the nearest positive whole number" · "raise: Computes to an initial letter sink of 1" · 잰 값(Chrome 159 — `2.5` 는 본문 2줄이 밀림 · `3 drop` · `3 raise` · `drop 3` 모두 받음) | 고침 |
| `2-summary.md`:213 | 사실 | `@supports` "(확인 필요)" → Firefox 는 건너뜀 · Safari 까지 넣는 조건 | 잰 값(Firefox 162 — 조건이 거짓) · 호환 자료의 Safari 접두사 | 고침 |
| `2-summary.md`:214 | 사실 | 첫 인라인 자식 "(확인 필요)" → 명세에는 있고 Chrome 은 그리지 않음 | 「Applicability」 "the initial-letter property applies not just to the CSS-defined ::first-letter pseudo-element, but also to inside-positioned ::marker pseudo-elements and to inline-level boxes that are placed at the start of the first line" · 잰 값(Chrome 159 — 단락 맨 앞 `<span>` 에 `initial-letter: 3` 을 줘도 글줄이 밀리지 않음) | 고침 |
| `2-summary.md`:174 · 175 · `3-answer.md`:33 | 사실 | 표의 "CSS 명세" 에 명세의 이름과 초안임을 붙이고, 정답 3 의 "(렌더 실측 아님)" → 잰 값 | CSS Inline Layout 3(2026-12-18 편집자 초안) "Initial: normal · Inherited: no" · 잰 값(Chrome 159 — 단락에 적으면 단락의 계산값은 `3`, `::first-letter` 는 `normal`) | 고침 |
| `2-summary.md`:136 | 구조(제안) | 문법 줄 `normal \| <number> [<integer>]` 를 지금 초안의 꼴(`drop` · `raise` 포함)로 바꾸고, 「문법」 절의 "애니메이션할 수 없다"를 초안의 표에 맞춰 다시 쓰는 안 — 초안이 아직 바뀌는 중이라 본문은 덧붙이는 데 그쳤다 | 위 값의 대목 | 제안 |
| — | — | Safari 의 `-webkit-initial-letter` 가 소수 크기 · `drop` · `raise` 를 받는지 | Safari 를 재지 못함 — 호환 자료의 판 번호만 옮겼다 | 확인하지 못함 |

갈래별 수: 사실 9 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 16 을 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(명세 · HTML 표준 · MDN 호환 자료 · 세 스타일 글)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 와 Firefox 162 에서 새로 쟀다. 인용한 대목은 모두 있었다. 아래는 넓거나, 잰 조건이 빠졌거나, 같은 글 안에서 어긋나 고쳤다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `36-text-emphasis-style/2-summary.md`:253 | 사실 | 마크가 붙은 둘째 줄의 위쪽 사이"만" 30px 로 벌어진다 → Firefox 는 둘째 줄과 셋째 줄 사이도 25px 로 벌어진다 | 잰 값(`line-height: 1` · 20px — Chrome 의 줄 사이 30 · 20px, Firefox 30 · 25px. 문단 높이도 130px 와 135px) | 고침 |
| `36-text-emphasis-style/2-summary.md`:254 | 사실 | `allow-discrete` 는 진행이 "절반을 넘는 때" → 절반에 이를 때. `ease` 면 1초 가운데 0.3초쯤임을 덧붙임(18 · 32 의 글과 맞춤) | 잰 값(두 브라우저 — `linear` 1초의 490ms 에 `dot`, 500ms 에 `circle`) | 고침 |
| `37-text-emphasis-color/2-summary.md`:123 | 사실 | "전환의 4분의 1 · 절반 지점"의 색 → 시작하고 0.075초 · 0.15초 뒤의 색 | 글의 코드는 속도 곡선을 적지 않아 `ease` 다. 적힌 값은 시간의 4분의 1 · 절반에서 잰 것이고, 진행의 절반이면 두 색의 가운데여야 한다 | 고침 |
| `39-tab-size/2-summary.md`:143 · `43-text-shadow/2-summary.md`:140 · 260 | 사실 | "전환의 절반 지점" → 진행이 절반일 때(`linear` 면 시간의 절반) | 잰 값(두 브라우저 — `2` → `8` 은 시간의 절반에서 `linear` 면 `5`, `ease` 면 `6.81`. 그림자도 `ease` 면 `3.2px 6.4px 9.6px`) | 고침 |
| `39-tab-size/2-summary.md`:57 · 175 | 사실 | 앞에 글자가 있는 탭은 N칸보다 "좁다" → 좁을 수 있다 | 같은 줄의 예 `abcd` 뒤의 탭이 4칸을 다 차지한다 | 고침 |
| `45-initial-letter/2-summary.md`:95 · 105 | 사실 | 그림의 "「3줄 높이」 = 그 줄 높이 3개"가 ④ 와 어긋남 → "그 줄 3개에 맞춘 높이". ④ 의 식은 서양 문자의 것이라고 좁힘 | CSS Inline Layout 3 "For an N-line drop initial in a Western script, …" · 같은 명세의 기본 스타일은 한국어 · 일본어 · 중국어에 `initial-letter-align: ideographic` 을 준다 | 고침 |
| `45-initial-letter/2-summary.md`:104 · 105 · 115 · `3-answer.md`:51 | 사실 | 글꼴을 적지 않은 45 · 61 · 58 · 86px → 본문 글꼴이 DejaVu Sans 일 때의 값임을 적음 | 잰 값(Chrome 159 — 데모의 들어간 폭이 DejaVu Sans 45px · Noto Sans CJK KR 40px · Liberation Serif 58px, 굵은 `L` 의 높이가 61 · 64 · 61px) | 고침 |
| `45-initial-letter/2-summary.md`:141 · 158 · `3-answer.md`:57 | 사실 | 애니메이션 불가의 근거가 `::first-letter` 에 건 전환뿐 → 단락에 직접 걸어 잰 값을 더함 | 잰 값(`::first-letter` 에는 `color` 의 전환도 시작되지 않아 근거가 되지 못한다. 단락에 `color` 와 함께 걸면 `color` 만 전환이 시작된다. `@keyframes` 로 단락에 걸면 진행의 절반에서 `1` 이 `3` 으로 한 번에 바뀐다) | 고침 |
| `45-initial-letter/2-summary.md`:213 | 문장 | `drop` 은 "크기와 같은 싱크" → 소수면 내림한 싱크(앞 줄의 풀이와 맞춤) | "floored to the nearest positive whole number" | 고침 |
| `36-text-emphasis-style/1-question.md`:96 · `3-answer.md`:126 | 구조(제안) | 실습 코드의 단락 글 `Filled dot ●` 의 글자를 `•` 로 바꾸는 안 — 마크가 아니라 견본의 글이라 그대로 두었다 | `filled dot` 은 U+2022 | 제안 |

질문 글이 바뀐 곳은 둘이다. 37 의 질문 6 은 고치기 전 글로는 모양을 주는 방법(단축 속성 · `text-emphasis-style`)에 따라 답이 둘이어서 고칠 까닭이 있다(두 브라우저에서 단축 속성은 글자색, `text-emphasis-style` 은 부모의 파랑). 36 의 실습 확인 방법은 마크의 글자가 틀려 고칠 까닭이 있다.

### 묶음 16 의 합계와 다음 묶음에 알릴 것

다섯 주제 2,587줄. 고침 — 사실 39 · 질문정답 1 · 낡음 5 · 이해 2 · 문장 0. 구조 제안 4. 확인하지 못함 4(Safari 를 재지 못한 것 셋 · 버벅임 하나). 퀴즈 질문의 글은 한 곳(37 의 질문 6)을 고쳤고, 36 의 실습 확인 방법에서 마크의 글자 하나(`●` → `•`)를 고쳤다.

- **"부모의 값을 물려받는다"는 예는 자식에 단축 속성이 있는지 본다** — 37 의 예는 자식에 `text-emphasis`(단축 속성)로 모양을 줘서, 물려받는다던 색이 그 자리에서 기본값으로 되돌려졌다. 상속을 보이는 예의 자식에는 개별 속성만 쓴다.
- **"N줄 높이" · "N칸 너비"는 꽉 채운다는 뜻이 아닐 수 있다** — 3줄 드롭캡의 글자는 줄 높이 둘에 대문자 높이를 더한 만큼이고, 줄 중간의 탭은 다음 탭 위치까지만 간다. 크기를 말하는 줄은 줄 맨 앞 · 첫 글자 같은 가장 단순한 경우만 맞는지 본다.
- **"완전히 가려진다" · "픽셀까지 같다"는 찍은 화면을 견줘 본다** — 글자 가장자리는 반투명하게 그려져 뒤의 색이 비친다(오프셋 0 · 흐림 0 의 그림자).
- **마크 · 도형을 글자로 옮겨 적은 것(`●` · `○`)은 명세가 정한 문자와 견준다** — `dot` 은 `•` · `◦`, `circle` 이 `●` · `○` 다.
- **"겹쳐 보일 수 있다"는 줄 높이의 추측은 잰다** — 강조 마크는 루비처럼 줄을 키워 겹치지 않는다. 그 대신 줄 간격이 고르지 않게 된다.
- 한 브라우저만 받는 속성(`initial-letter` — Firefox 는 받지 않는다)은 잰 값에 브라우저 이름을 하나만 적는다. `::first-letter` 에는 `transition` · `animation` 이 걸리지 않아, 그 의사 요소에만 쓰이는 속성의 전환은 시작되지 않는다(Chrome 159).
- 호환 자료의 `is_animatable` 같은 낱칸은 낡았을 수 있다 — `tab-size` 는 Chrome `false` 로 적혀 있지만 Chrome 159 에서 중간값을 거쳤다.
- 이 묶음 밖에서 본 것(고치지 않음): `visual/02-visual--text-shadow/2-summary.md`:195 · `3-answer.md`:54 의 "`spread-radius` 는 없다"는 Level 3 으로는 맞고, Level 4 초안은 `text-shadow` 에 spread 와 `inset` 을 더했다(두 브라우저는 받지 않는다) — 그 주제를 볼 때 한 줄 덧붙일 만하다.

## 묶음 17 (units-values 04 · 18 · 26 · visual 02 · 04) — 기준 `769b248be`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

어떻게: 명세(CSSWG 편집자 초안 — Environment Variables 1(2026-11-03) · UI 4(2026-12-29) · Color 4(2026-12-26) · Text Decoration 3 · 4(2026-08-17) · Backgrounds 3 · Sizing 3(2026-12-29) · Box 4(2026-08-06) · Writing Modes 4 · Flexbox 1 · Transforms 1, W3C 의 CSS 2 「Visual formatting model details」 · 「Box model」, WHATWG 의 Quirks Mode · Compatibility 표준, WCAG 2.2)와 MDN 호환 자료, WebKit 의 안내 글 「Designing Websites for iPhone X」 <https://webkit.org/blog/7929/designing-websites-for-iphone-x/>, WebKit 저장소의 `Source/WebKit/UIProcess/API/ios/WKWebViewIOS.mm` 을 받아 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 잰 값은 Chrome 159 와 Firefox 162 에서 쟀다(화면 없이 띄워 계산값 · `CSS.supports` · 상자의 크기 · 찍은 화면의 픽셀을 봤다 — 화면 배율 1 · 글꼴 DejaVu Sans). 재는 문서에는 `<!DOCTYPE html>` 을 넣었다 — 빼면 쿼크 모드가 되어 높이의 `%` 가 다르게 계산된다(04 의 표). 캐럿은 Chrome 만 화면 없이도 그려서 찍은 화면의 픽셀로 색을 봤고, Firefox 는 계산값만 봤다. Safari 와 노치가 있는 실제 기기는 재지 못했다. 대비는 WCAG 2.2 의 식을 작은 스크립트로 옮겨 계산했다. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 봤다.

### units-values/04-percent

본 것: `2-summary.md` 260줄 · `1-question.md` 137줄 · `3-answer.md` 204줄(601줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:253 | 사실 | 절대 위치 요소는 부모 높이가 `auto` 여도 `height: %` 가 "계산될 수 있다 (확인 필요)" → 계산된다 · 잰 값 | CSS 2 「10.5」 "If the height of the containing block is not specified explicitly (i.e., it depends on content height), and this element is not absolutely positioned, the value computes to 'auto'" · 잰 값(두 브라우저 — 내용 80px + 위아래 padding 10px 인 `position: relative` 부모 안의 절대 위치 자식 `height: 50%` 가 50px, 같은 자리의 보통 흐름 자식은 글자 한 줄 24px) | 고침 |
| `2-summary.md`:254 | 사실 | 세로쓰기의 "(확인 필요)" → 명세의 글과 잰 값. 따르는 것이 포함 블록의 글 방향이라는 줄을 더함 | CSS Writing Modes 4 "percentages on the margin and padding properties, which are always calculated with respect to the containing block width in CSS2.1, are calculated with respect to the inline size of the containing block in CSS3" · 잰 값(두 브라우저 — `vertical-rl` · 400×200px 부모 안의 `padding-top: 10%` 는 20px, 가로쓰기 400px 부모 안에서 자식에만 세로쓰기를 주면 40px) | 고침 |
| `2-summary.md`:255 | 사실 | `line-height` 의 `%` "(확인 필요)" → 명세와 잰 값. 계산된 길이가 상속된다는 것도 | CSS 2 `line-height` 의 표 "Percentages: refer to the font size of the element itself" · 잰 값(두 브라우저 — 20px 에 `150%` 는 30px, 글자 40px 인 자식의 줄 높이도 30px. `1.5` 면 자식은 60px) | 고침 |
| `2-summary.md`:256 | 사실 | `translate` 의 `%` "(확인 필요)" → 명세와 잰 값 | CSS Transforms 1 "A percentage for horizontal translations is relative to the width of the reference box." · 잰 값(두 브라우저 — 너비 120px · 높이 40px 요소의 `translate(50%, 50%)` 가 `matrix(1, 0, 0, 1, 60, 20)`) | 고침 |
| `2-summary.md`:257 | 사실 | 음수 `%` "(확인 필요)" → 명세와 잰 값 | CSS 2 "Negative values for margin properties are allowed" · "Negative values for 'width' are illegal." · CSS Box 4 "Negative values for padding properties are invalid." · 잰 값(두 브라우저의 `CSS.supports` — `margin-left: -10%` 만 `true`, `width` · `padding-left` 의 `-10%` 는 `false`) | 고침 |
| `2-summary.md`:258 | 낡음 | `aspect-ratio` "요즘은 … (확인 필요)" → 지원 판과 잰 값 | 호환 자료 `aspect-ratio`(Chrome 88 · Firefox 89 · Safari 15) · 잰 값(두 브라우저 — 너비 320px 에서 `padding-top: 56.25%` 와 `aspect-ratio: 16 / 9` 가 모두 높이 180px) | 고침 |
| `2-summary.md`:259 | 사실 | flex · grid "명시적인 것으로 볼 때가 있어 … 다르게 보일 수 있다 (확인 필요)" → 늘어난 아이템의 자식은 `%` 가 계산되고, 늘어나지 않게 하면 다시 `auto` 다 | CSS Flexbox 1 「9.8 Definite and Indefinite Sizes」 "Once the cross size of a flex line has been determined, the cross sizes of items in auto-sized flex containers are also considered definite for the purpose of layout" · CSS Sizing 3 "Note: Grid items in both axes, flex items in the main axis, and children of flex items in both axes do allow percentages to resolve in this case." · 잰 값(두 브라우저 — 옆 아이템이 100px 인 가로 flex 의 늘어난 아이템의 자식 `height: 100%` 가 100px, `align-items: flex-start` 면 24px, grid 아이템의 자식도 100px) | 고침 |
| `2-summary.md`:260(새 줄) · `3-answer.md`:27 | 사실 | DOCTYPE 이 없는 문서에서는 질문 2 의 답이 달라진다는 줄을 더함(정답 2 의 "(렌더 실측 아님)" 도 잰 값으로) | Quirks Mode 표준 「3.5 The percentage height calculation quirk」 "Let element be the nearest ancestor containing block of element, if there is one. Otherwise, return the initial containing block. … If element has a computed value of the height property that is not auto, then return element." · 잰 값(두 브라우저 — DOCTYPE 이 있으면 `.box` 24px, 없으면 높이 800px 화면에서 800px) | 고침 |
| `2-summary.md`:212 | 사실 | 소수 픽셀 "브라우저 구현 (확인 필요)" → 두 브라우저가 다르게 계산한 값 | 잰 값(100px 의 `33.333%` — Chrome 159 는 33.328125px(2133/64), Firefox 162 는 33.3167px(1999/60)) | 고침 |
| `2-summary.md`:178 | 사실 | `min-height` 만 준 부모는 높이를 정한 것이 아니라는 줄을 더함 | 위 CSS 2 의 대목 · 잰 값(두 브라우저 — `min-height: 200px` 부모 안의 `height: 100%` 가 24px) | 고침 |
| `2-summary.md`:93 · `3-answer.md`:54 | 이해 | "블록의 높이는 … 내용 높이에 `padding` 이 들어가므로" — 누구의 높이에 누구의 여백이 드는지 없어 고리가 읽히지 않는다 → "부모의 높이 … 자식의 `padding`" | 논리(자식의 여백이 부모의 내용 높이에 들고, 그 부모 높이가 다시 여백의 기준이 된다) | 고침 |
| `2-summary.md`:112 · 152 · `3-answer.md`:43 · 194 | 사실 | 데모 · 정답 3 · 풀이의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 수 → 잰 값 | 잰 값(두 브라우저 — 데모의 두 막대 100 · 200px · 글자 19.2px, 세 막대 174 · 249 · 324px, `.parent` 의 오른쪽 끝 324px · `.child-100` 336px, `box-sizing: border-box` 면 300px) | 고침 |
| `1-question.md`:37 | 구조(제안) | 질문 3 의 코드 주석 "질문용 발척" 은 "발췌" 의 오타다 — 답에는 영향이 없어 질문의 글은 두었다 | 다른 질문의 주석은 모두 "질문용 발췌" | 제안 |
| `2-summary.md`:91 | — | 위아래 여백의 `%` 가 너비를 따르는 까닭 둘(글은 "원본에 근거 없음 — 추론" 이라 밝힌다) — 명세는 규칙만 적고 까닭을 적지 않는다 | CSS 2 · Box 4 · Writing Modes 4 에서 찾지 못함 — 글의 표시를 그대로 두었다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 질문 1(100px · 40px · `margin-bottom: 5%` 는 20px) · 질문 6(30px · 45px) · `50 %` 는 무효(`CSS.supports` 가 `false`) · 부모의 `padding` 은 기준에 들지 않음.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### units-values/18-named-colors

본 것: `2-summary.md` 252줄 · `1-question.md` 146줄 · `3-answer.md` 207줄(605줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:105 · 176 ~ 178 · `3-answer.md`:44 | 사실 | "진한 배경(`tomato` · `slateblue` 등)에는 흰 글자가 잘 보인다" · "나머지 다섯 색은 진해서 흰 글자가 잘 보인다" → 흰 글자와의 대비가 넉넉한 것은 `slateblue` 뿐이다. 여섯 색의 대비를 적음 | WCAG 2.2 「1.4.3」 "contrast ratio of at least 4.5:1" 과 상대 휘도의 식으로 계산(흰 글자 — `papayawhip` 1.13 · `coral` 2.50 · `mediumseagreen` 2.67 · `tomato` 2.95 · `cornflowerblue` 2.97 · `slateblue` 5.31. `#1e293b` — 12.93 · 5.85 · 5.49 · 4.97 · 4.92 · 2.76) | 고침 |
| `2-summary.md`:153 · 199 · 248 | 사실 | 148개 "원본의 주장 … 세는 방식에 따라 다르게 적히기도 한다 (확인 필요)" → 명세의 표가 148개, 서로 다른 색은 139개(같은 색 아홉 쌍) | CSS Color 4 「6.1 Named Colors」의 표를 센 값(이름 148 · 색 139 — `gray` · `grey` 꼴 일곱 쌍과 `aqua` · `cyan`, `fuchsia` · `magenta`) · 잰 값(두 브라우저가 148개를 모두 표의 값으로 받음) | 고침 |
| `2-summary.md`:245 | 사실 | 16진수 값 "대략 이렇다 … (확인 필요)" → 표의 값 | 같은 표(`tomato` `#ff6347` · `cornflowerblue` `#6495ed` · `mediumseagreen` `#3cb371` · `slateblue` `#6a5acd` · `coral` `#ff7f50` · `papayawhip` `#ffefd5`) | 고침 |
| `2-summary.md`:246 · 247 · `3-answer.md`:58 | 사실 | 대소문자 · 목록에 없는 이름의 "(확인 필요)" → 명세와 잰 값 | CSS Color 4 "As usual for CSS-defined <ident>s, all of these keywords are ASCII case-insensitive." · 잰 값(두 브라우저 — `Tomato` · `TOMATO` 가 `rgb(255, 99, 71)`, `background-color: gray; background-color: banana;` 는 `rgb(128, 128, 128)`, `CSS.supports('color', 'banana')` 는 `false`) | 고침 |
| `2-summary.md`:249 · 250 | 사실 | `transparent` · `currentColor` · `rebeccapurple` 의 "(확인 필요)" → 명세의 문법과 변경 기록 | CSS Color 4 "<color> = <color-base> \| currentColor \| <system-color>" · "<color-base> = <hex-color> \| <color-function> \| <named-color> \| transparent" · 「Changes from Colors 3」 "Addition of named color rebeccapurple." | 고침 |
| `2-summary.md`:152 | 사실 | 문법의 이름 `<color-name>` 은 원본의 표기이고 명세는 `<named-color>` 라고 부른다는 것을 덧붙임 | 위 문법 | 고침 |
| `2-summary.md`:84 | 사실 | "인라인 스타일은 클래스 선택자 규칙보다 우선한다" — `!important` 의 예외가 없다 → 한 구절 더함 | 잰 값(두 브라우저 — `.imp { background: gray !important }` 에 인라인 `coral` 을 주면 `rgb(128, 128, 128)`) | 고침 |
| `2-summary.md`:188 | 사실 | 「이름 하나로 미세한 색」에 이름을 재료로 섞는 `color-mix()` 를 한 줄 더함 | 잰 값(두 브라우저 — `color-mix(in srgb, coral, black 10%)` 의 계산값 `color(srgb 0.9 0.448235 0.282353)`) | 고침 |
| `2-summary.md`:251 · 252(새 줄) · `3-answer.md`:23 | 사실 | 명세가 이 이름들을 권하지 않는다는 것 · `flex: 1` 인 칸도 좁은 줄에서는 너비가 달라진다는 것을 더함 | CSS Color 4 "these color names are standardized here, not because they are good, but because their use and implementation has been widespread for decades … (darkgray is lighter than gray …) … Thus, their use is not encouraged." · 잰 값(두 브라우저 — 정답 코드의 첫 줄이 568px 이면 184px 씩, 298px 이면 69 · 126 · 143px) | 고침 |
| `2-summary.md`:137 · `3-answer.md`:12 · 34 | 사실 | 데모 · 정답 1 · 3 의 "(렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — 데모의 두 칸 196px 씩 · `papayawhip` 칸의 계산값 `rgb(30, 41, 59)` · `none` · `600` · 질문 3 의 배경 `rgb(255, 127, 80)`) | 고침 |
| `1-question.md`:43 · `3-answer.md`:42 | 구조(제안) | 질문 4 "다른 다섯 칸은 흰 글자인데 왜 `papayawhip` 칸만" 은 다섯 칸의 흰 글자가 알맞다는 것을 깔고 있다 — 대비로 보면 넷은 어두운 글자가 더 낫다. 질문을 "여섯 칸 가운데 흰 글자가 가장 안 읽히는 칸은"으로 바꾸는 안(답은 그대로 `papayawhip` 이라 질문은 두었다) | 위 대비의 수 | 제안 |

맞다고 확인한 것(고치지 않음): 질문 2 · 5 ~ 8 의 답 · `.row:last-child` 의 아래 여백 0 · `var(--color-accent)` 의 배경 · `class="dark"` 만으로는 `.swatch.dark` 에 걸리지 않음.

갈래별 수: 사실 10 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### units-values/26-env

본 것: `2-summary.md` 237줄 · `1-question.md` 125줄 · `3-answer.md` 175줄(537줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:93 · 156 · `3-answer.md`:33 ~ 35 | 사실 | "`env()` 는 이 meta 태그와 함께 써야 동작한다 … (원본에 근거 없음 — 추론)" → 함수는 meta 태그 없이도 값을 돌려주고, 기본값 `auto` 에서는 브라우저가 페이지를 스스로 들여 놓아 밀어 줄 것이 없다 | WebKit 의 안내 글 "The default value of viewport-fit is auto, which results in the automatic insetting behavior seen above." · 잰 값(두 브라우저의 데스크톱 화면 — meta 태그와 무관하게 `env(safe-area-inset-top, 44px)` 가 `0px`) | 고침 |
| `2-summary.md`:167 · 168 · 190 · `3-answer.md`:11 · 165 | 사실 | 사각형 화면의 0 "설명이 있다(확인 필요)" · "0일 수 있다" → 명세의 규칙과 잰 값 | CSS Environment Variables 1 「2.1」 "For rectangular displays, these must all be zero" · 잰 값(두 브라우저 — 정답 코드의 네 padding 이 모두 `0px`, 데모는 `0px 16px 12px 16px`) | 고침 |
| `2-summary.md`:175 ~ 177 · `3-answer.md`:49 | 낡음 | 옛 브라우저의 대비 "(확인 필요)" → 출처와 잰 값 · 지원 판 | WebKit 의 안내 글 "For browsers that do not support env(), the style rule that includes it will be ignored; for this reason, it is important to continue to separately specify fallback rules for any declarations using env()." · 잰 값(두 브라우저 — `padding-top: 10px; padding-top: foo(1px);` 는 `10px`) · 호환 자료 `env`(Chrome 69 · Firefox 65 · Safari 11.1) | 고침 |
| `2-summary.md`:234 | 사실 | fallback 없는 `env()` "`unset` 처럼 처리된다(확인 필요)" → 명세와 잰 값. 이때는 앞 선언이 살아나지 않는다는 것을 더함 | 같은 명세 「3」 "Otherwise, the property or descriptor containing the env() function is invalid at computed-value time." · 잰 값(두 브라우저 — `padding-top: 10px; padding-top: env(없는 이름);` 은 `0px`, `color` 는 부모의 색) | 고침 |
| `2-summary.md`:231 | 낡음 | 다른 환경 변수 "제안 · 추가돼 왔다(확인 필요)" → 지금 초안의 변수와 지원 | 같은 명세의 목차(2.1 ~ 2.4) · 호환 자료 `env`(`keyboard-inset-*` Chrome 94 · `titlebar-area-*` Chrome 93 · `viewport-segment-*` · `preferred-text-scale` Chrome 138, Firefox · Safari 없음) · 잰 값(Firefox 162 는 `safe-area-inset-*` 만 정의, Chrome 159 는 `safe-area-max-inset-top` · `keyboard-inset-height` · `preferred-text-scale` 도 정의) | 고침 |
| `2-summary.md`:232 | 사실 | 전역 "(확인 필요)" → 명세의 글 | 같은 명세 「1」 "an environment variable is \"global\" to a particular document — its value is the same everywhere" | 고침 |
| `2-summary.md`:233 | 낡음 | 미디어 쿼리 "지원은 제한적일 수 있다(확인 필요)" → 초안의 숙제이고 두 브라우저는 받지 않는다 | 같은 명세 "they can be used in places where there is no obvious element to draw from, such as in @media rules" · 숙제 "Define the full set of places env() can be used. Should be able to replace any subset of MQ syntax, for example." · 잰 값(두 브라우저 — `@media (min-width: env(safe-area-inset-left, 100px))` 안의 규칙이 1000px 화면에서 적용되지 않음) | 고침 |
| `2-summary.md`:235 | 사실 | `constant()` "(확인 필요)" → 판 | WebKit 의 안내 글 "The env() function shipped in iOS 11 with the name constant(). Beginning with Safari Technology Preview 41 and the iOS 11.2 beta, constant() has been removed and replaced with env()." | 고침 |
| `2-summary.md`:236 · 237(새 줄) · `3-answer.md`:54 | 낡음 | 이름이 대소문자를 가린다는 것 · 지금 초안이 작성자 정의 환경 변수의 자리를 마련했다는 것(만드는 길은 링크 매개변수뿐)을 더함. 정답 6 에 잰 값 | 같은 명세 「2.6 Author-Defined Variables」 "authors can define custom environment variables. The name of a custom environment variable must conform to the <custom-property-name> grammar. Currently, the only way to create a custom environment variable is via CSS link parameters" · 잰 값(두 브라우저 — `env(SAFE-AREA-INSET-TOP, 44px)` 는 `44px`, `--notch-gap: 30px` 을 정의해도 `env(--notch-gap, 7px)` 는 `7px`) | 고침 |
| `2-summary.md`:134 | 사실 | 데모의 "(렌더 실측 아님)" → 잰 값 | 위 데모의 계산값 | 고침 |
| `2-summary.md`:216 | 이해 | 「용어 풀이」 제목 앞에 빈 줄이 없어 앞 목록에 붙어 있다 → 빈 줄 | 다른 절은 모두 제목 앞에 빈 줄이 있다 | 고침 |
| `2-summary.md`:146 | 구조(제안) | "변수 이름은 브라우저가 정한다 — 작성자가 새 이름을 만들어 쓰는 함수가 아니다" 는 지금의 브라우저로는 맞지만 초안의 「2.6」과는 어긋나기 시작했다 — "지금의 브라우저에서는"을 넣어 다시 쓰는 안(질문 6 · 7 의 답이 걸려 있어 「더 들어가면」에만 적었다) | 위 「2.6」의 대목 | 제안 |
| `2-summary.md`:93 | — | `viewport-fit=cover` 가 없는 실제 노치 기기에서 `env(safe-area-inset-*)` 가 0 을 돌려주는지, 0 이 아닌 값을 돌려주는지 | 노치가 있는 기기와 Safari 를 재지 못함. Chrome 159 의 기기 흉내(안전 영역 값을 덮어쓰는 개발자 도구 기능)는 meta 태그와 무관하게 준 값을 돌려줘 근거로 쓰지 않았다 — 글은 WebKit 의 안내 글이 적은 데까지만 적었다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 질문 1 · 2 · 4 · 5 · 7 의 답 · `max(16px, env(safe-area-inset-left))` 는 16px · `calc(env(safe-area-inset-bottom, 0px) + 12px)` 는 12px · 문법 `env( <custom-ident> <integer [0,∞]>*, <declaration-value>? )`.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 4 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### visual/02-visual--text-shadow

본 것: `2-summary.md` 288줄 · `1-question.md` 130줄 · `3-answer.md` 188줄(606줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:195 · 237 · 288(새 줄) · `3-answer.md`:55 | 낡음 | "`spread-radius` 는 없다" 에 Level 3 의 문법임을 밝히고, Level 4 초안이 퍼짐 값과 `inset` 을 더했으나 두 브라우저는 받지 않는다는 것을 더함 | CSS Text Decoration 3 "(But note that spread values and the inset keyword are not allowed.)" · Level 4 편집자 초안(2026-08-17) "Value: none \| <shadow>#" 와 변경 기록 "Added spread distance and inset to text-shadow." · 잰 값(두 브라우저 — `2px 2px 2px 2px red` · `inset 2px 2px red` 는 `CSS.supports` 가 `false`) | 고침 |
| `2-summary.md`:227 · 228 | 사실 | 오프셋을 키운 외곽선의 틈 "(원본에 근거 없음 — 추론)" → 틈이 생기는 조건(획이 오프셋의 두 배보다 가늘 때)과 잰 값 | 잰 값(두 브라우저 — 획의 폭 14px 인 80px 굵은 `I` 에 대각선 8px 오프셋 넷을 주면 획 위 4px 자리의 줄에 파란 픽셀 14 · 틈 2 · 파란 픽셀 14, 1px 오프셋에서는 위쪽 가운데도 파랑) · 논리(네 복사본의 가로 범위는 `[-d, W-d]` 와 `[d, W+d]` 라 `W < 2d` 이면 사이가 빈다) | 고침 |
| `2-summary.md`:238 | 사실 | 흐림의 모양 "브라우저의 그리기 방식에 따른다 (확인 필요)" → 명세가 정한 범위 | CSS Backgrounds 3 "The exact algorithm is not defined; however the resulting shadow must approximate (with each pixel being within 5% of its expected value) the image that would be generated by applying to the shadow a Gaussian blur with a standard deviation equal to half the blur radius." | 고침 |
| `2-summary.md`:282 ~ 284 · 287 | 사실 | 쌓이는 차례 · 빠진 색 · 색의 자리 · 음수 흐림의 "알려져 있다 (확인 필요)" → 명세와 잰 값 | CSS Text Decoration 3 "the first shadow is on top" · "Value: none \| [ <color>? && [ <length>{2} <length [0,∞]>? ] ]#" · CSS Backgrounds 3 "omitted colors default to currentColor" · "Negative values are invalid." · 잰 값(두 브라우저 — `6px 6px red, 6px 6px blue` 의 그림자만 있는 자리가 `rgb(255, 0, 0)` · 글자색 `green` 에 `20px 0` 의 계산값 `rgb(0, 128, 0) 20px 0px 0px` · `black 2px 2px 4px` 는 받고 `2px black 2px` · `2px 2px -1px red` 는 받지 않음) | 고침 |
| `2-summary.md`:285 | 낡음 | `-webkit-text-stroke` "지원 범위와 표준화 상태는 (확인 필요)" → 표준의 이름과 지원 판 | Compatibility 표준 "The -webkit-text-stroke property is a shorthand property for the -webkit-text-stroke-width and -webkit-text-stroke-color properties" · 호환 자료(Chrome 4 · Edge 15 · Firefox 49 · Safari 3) · 잰 값(두 브라우저 — `-webkit-text-stroke: 1px red` 는 받고 `text-stroke` 는 받지 않음) | 고침 |
| `2-summary.md`:286 | 사실 | 그리기 비용 "실제 성능 차이는 (확인 필요)" → Firefox 의 흐림 상한. 재지 않았다고 적음 | 호환 자료 `text-shadow` 의 주석 "From Firefox 4, the blur radius is capped at 300 for performance reasons." | 고침 |
| `2-summary.md`:235 · 236 | 사실 | 표의 "CSS 사양" 에 명세의 이름을 붙임 | CSS Text Decoration 3 「text-shadow」 "Initial: none · Inherited: yes" | 고침 |
| `2-summary.md`:136 · 152 · 194 · `3-answer.md`:12 · 22 · 32 · 61 | 사실 | 데모 · 정답 1 · 2 · 3 · 7 의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(Chrome 159 — 80px 굵은 `I` 의 오른쪽 2px 자리가 세 겹 `rgb(175, 8, 182)` · 60px 한 겹 `rgb(56, 22, 73)`, 60px 자리는 둘 다 `rgb(28, 25, 48)`. Firefox 162 는 채널 값 2 안에서 같음 · 두 브라우저 — 1px 외곽선은 가장자리 밖 1px 이 `rgb(55, 119, 225)` 안팎이고 그 밖은 바탕색 · 「첫째」 `rgb(128, 128, 128) 2px 2px 0px` · 「둘째」 `none` · 흐림 0 → 20px 의 `linear` 전환 절반에서 `0px 0px 10px` · 데모의 구역에 핑크빛 픽셀 1,297개 · 파란 픽셀 132개(Chrome)) | 고침 |
| `2-summary.md`:222 | — | 엠보스가 솟아 보이는지 파여 보이는지(글의 "(확인 필요)") | 보는 사람의 지각에 달린 것이라 출처도 잰 값도 댈 수 없다 — 글의 표시를 그대로 두었다 | 확인하지 못함 |
| `2-summary.md`:283 | — | 색을 뺀 그림자가 Safari 에서도 글자색인지 — 호환 자료의 Safari 주석 "any shadows that do not explicitly specify a color are transparent" 는 판 번호가 없다 | Safari 를 재지 못함 — 글에 그렇게 적었다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 초기값 `none` · 상속됨 · 질문 4 · 5 · 8 의 답 · 그림자는 글자 위를 덮지 않음("they never overlay the text itself").

갈래별 수: 사실 6 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### visual/04-visual--caret-color

본 것: `2-summary.md` 242줄 · `1-question.md` 110줄 · `3-answer.md` 164줄(516줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:241 · 196 | 낡음 | "깜빡임 주기를 CSS 로 조절할 수 있는 것은 아니다 … (확인 필요)" → `caret-color` 만으로는 못 하지만 `caret-animation: manual` 로 브라우저의 깜빡임을 끄고 직접 만들 수 있다(Chrome · Edge 140 부터) | CSS UI 4 「caret-animation」 "manual — The UA must not animate the caret." · "It is recommended for authors to stop the caret from blinking or fading using caret-animation: manual when applying custom animations" · 호환 자료 `caret-animation`(Chrome 140 · Firefox · Safari 없음) · 잰 값(`CSS.supports('caret-animation', 'manual')` — Chrome 159 `true`, Firefox 162 `false`) | 고침 |
| `2-summary.md`:238 · 239 | 낡음 | `caret-shape` · `caret` "제안되어 있다는 이야기가 있다 (확인 필요)" → 초안의 값과 지원 판. `caret-color` 의 둘째 값도 한 줄 | CSS UI 4(2026-12-29 편집자 초안) `caret-shape` "Value: auto \| bar \| block \| underscore" · `caret-color` "Value: auto \| <color> [auto \| <color>]?" · 목차 「5.2.4 Insertion caret shorthand: caret」 · 호환 자료(`caret-shape` Chrome 144) · 잰 값(Chrome 159 — `caret-shape: block` 은 받고 `caret: red` · `caret-color: black yellow` 는 받지 않음. Firefox 162 는 셋 다 받지 않음) | 고침 |
| `2-summary.md`:186 · 197 | 사실 | 16px 의 확대 "특정 모바일 브라우저의 동작에 대한 주장 … 원본 주석의 주장일 뿐이다 (확인 필요)" → iOS 의 WebKit 코드에 있는 동작(명세가 아니라는 말은 그대로) | WebKit 저장소 `Source/WebKit/UIProcess/API/ios/WKWebViewIOS.mm` 의 `_zoomToFocusRect` "const double webViewStandardFontSize = 16; scale = clampTo<double>(webViewStandardFontSize / fontSize, minimumScale, maximumScale);" · "Don't bother zooming if the change would be too subtle … const double minimumRelativeScaleChangeToRevealFocusedElement = 0.1;" | 고침 |
| `2-summary.md`:60 · 195 · `3-answer.md`:67 | 사실 | `auto` 의 색 "정확한 색은 브라우저가 고른다 (확인 필요)" → 명세의 글 | CSS UI 4 「caret-color」 "auto — User agents should use currentColor. User agents may automatically adjust the color of caret to ensure good visibility and contrast with the surrounding content" | 고침 |
| `2-summary.md`:240 | 사실 | 대비 "따로 따져 볼 만하다 (확인 필요)" → 예제 두 색의 대비 | WCAG 2.2 「1.4.11」 "contrast ratio of at least 3:1 against adjacent color(s)" 와 상대 휘도의 식으로 계산(흰 배경 — `#f43f5e` 3.67 · `#0ea5e9` 2.77) | 고침 |
| `2-summary.md`:242 | 사실 | `transparent` "쓰인다고 알려져 있다 (확인 필요)" → 잰 값 | 호환 자료 `caret-color.transparent`(Chrome 57 · Firefox 53 · Safari 11.1) · 잰 값(Chrome 159 — 포커스를 준 칸을 찍은 화면에 캐럿의 픽셀이 없음) | 고침 |
| `2-summary.md`:137 | 사실 | 애니메이션에 잰 값을 붙이고, `auto` 에서 색으로는 전환이 시작되지 않는다는 것을 더함 | CSS UI 4 "Animation type: by computed value" · "The computed value for auto is auto." · 잰 값(두 브라우저 — `red` → `blue` 의 `linear` 전환 절반에서 `rgb(128, 0, 128)`, 값을 주지 않은 칸을 `rgb(255, 0, 0)` 으로 바꾸면 전환 0개) | 고침 |
| `2-summary.md`:59 · 79 · 127 · 138 · `3-answer.md`:11 · 23 · 35 · 156 | 사실 | 데모 · 정답 1 · 2 · 3 · 풀이의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(Chrome 159 의 찍은 화면 — 캐럿의 색이 `auto` 면 글자색(`rgb(51, 65, 85)` · `rgb(0, 0, 255)` · 검은 바탕의 흰색), `.form` 안은 `rgb(0, 128, 128)`, 데모 둘째 · 셋째는 `rgb(244, 63, 94)` · `rgb(14, 165, 233)`, `contenteditable` 은 캐럿 `rgb(244, 63, 94)` · 글자 `rgb(17, 17, 17)`, 안내 문구는 `rgb(117, 117, 117)` 그대로 · 두 브라우저 — 포커스 뒤 테두리의 계산값 `rgb(244, 63, 94)`) | 고침 |
| `2-summary.md`:133 | 구조(제안) | 문법 줄 `caret-color: auto \| <color>` 를 지금 초안의 꼴(둘째 값 포함)로 바꾸는 안 — 두 브라우저가 둘째 값을 받지 않아 「더 들어가면」에만 적었다 | 위 `caret-color` 의 문법 | 제안 |
| — | — | iOS Safari 에서 16px 보다 작은 입력 칸이 실제로 확대되는지 · Safari 의 캐럿 색 | 기기를 재지 못함 — 코드의 줄만 옮겼다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 초기값 `auto` · 상속됨("Inherited: yes") · 질문 4 ~ 6 · 8 의 답 · 비밀번호 · 숫자 입력 칸의 캐럿도 지정한 색(Chrome 159 의 찍은 화면).

갈래별 수: 사실 6 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 17 을 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(명세 · Quirks Mode · Compatibility 표준 · WCAG 2.2 · MDN 호환 자료 · WebKit 의 안내 글과 코드)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 와 Firefox 162 에서 새로 쟀다. 인용한 대목은 모두 있었고, 이름 색상 148개 · 139개와 대비의 수도 새로 계산해 같았다. 아래 셋은 잰 값이 어긋났거나 문장이 넓어 고쳤다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `visual/02-visual--text-shadow/2-summary.md`:228 | 사실 | 획의 폭 14px · 오프셋 8px 에 "2px 폭의 틈" → 획의 폭 15px 쯤 · 오프셋 12px 에 바탕색이 8px 폭으로 드러남 | 잰 값(두 브라우저 — 획은 흰 픽셀 14개에 양쪽의 반투명한 픽셀이 더해져 15px 쯤이다. 오프셋 8px 에서는 가운데 두 픽셀이 파랑과 바탕색의 섞인 색일 뿐 바탕색은 드러나지 않고, 9px 에서 2px · 12px 에서 8px 이 바탕색이다. 7px 에서는 없다). "획이 오프셋의 두 배보다 가늘 때" 라는 조건은 200px 글자(획 36px 남짓 — 8px 은 틈 없음 · 20px 은 틈)로도 맞았다 | 고침 |
| `units-values/18-named-colors/2-summary.md`:84 | 사실 | 스타일시트 쪽 선언에 `!important` 가 붙으면 그쪽이 이긴다 → 스타일시트 쪽 선언에"만" 붙으면 | 잰 값(두 브라우저 — 인라인에도 `!important` 를 붙인 `coral` 은 `rgb(255, 127, 80)` 으로 인라인이 이긴다) | 고침 |
| `visual/04-visual--caret-color/2-summary.md`:186 · 197 | 사실 | iOS 라면 늘 확대되는 것처럼 적힘 → 화면이 작은 기기(iPhone)이고 확대를 막지 않은 페이지일 때. "16px 이면 1배라 확대가 없다" 는 1배로 보이던 페이지의 이야기임을 적음 | WebKit 저장소 `Source/WebKit/UIProcess/ios/WKContentViewInteraction.mm` "allowScaling:_focusedElementInformation.allowsUserScalingIgnoringAlwaysScalable && self._allowScalingToRevealFocusedElement" · 그 함수의 첫 줄 "if (!PAL::currentUserInterfaceIdiomIsSmallScreen()) return NO;" · `_zoomToFocusRect` 는 지금 배율과 견준다("std::abs(scale / currentScale - 1)") | 고침 |

질문의 글은 바뀐 곳이 없다.

### 묶음 17 의 합계와 다음 묶음에 알릴 것

다섯 주제 2,865줄. 고침 — 사실 38 · 질문정답 0 · 낡음 9 · 이해 2 · 문장 0. 구조 제안 4. 확인하지 못함 5(Safari · 실제 기기를 재지 못한 것 셋 · 명세에 까닭이 없는 것 하나 · 지각의 문제 하나). 질문의 글은 고치지 않았다.

- **"잘 보인다" · "읽기 어렵다"는 대비를 계산해 본다** — 18 의 글은 흰 글자가 다섯 색 위에서 잘 보인다고 적었지만, WCAG 의 식으로는 넷이 4.5 에 못 미쳤다. 색의 16진수 값이 있으면 식 하나로 확인된다.
- **재는 문서에 `<!DOCTYPE html>` 을 넣는다** — 빼면 쿼크 모드가 되어 `height: %` 가 화면 기준으로 계산된다(04 의 질문 2 가 800px 로 나왔다). 앞 묶음들의 재는 문서 가운데 DOCTYPE 이 없는 것이 있다(묶음 16 의 글자 그림자 · 강조 마크) — 높이의 `%` 와 줄 높이를 잰 값이 있으면 대조할 때 DOCTYPE 을 넣고 다시 잰다.
- **"함께 써야 동작한다"는 함수가 값을 못 돌려준다는 뜻인지, 효과가 안 보인다는 뜻인지 가른다** — `env()` 는 meta 태그 없이도 값을 돌려준다.
- **fallback 이 구해 주는 경우를 나눠 적는다** — 모르는 함수는 선언이 버려져 앞 선언이 남고, 아는 함수의 없는 변수는 계산 시점에 무효가 되어 앞 선언도 살아나지 않는다.
- **"CSS 로는 할 수 없다" · "브라우저가 다룬다"는 초안에 새 속성이 생겼는지 본다** — 캐럿의 깜빡임(`caret-animation`) · 모양(`caret-shape`) · 글자 그림자의 퍼짐(Level 4)이 그랬다.
- 원본 주석의 브라우저 동작 주장(16px 의 확대)은 엔진의 공개 저장소에서 코드의 줄로 확인되는 것이 있다.
- 캐럿은 Chrome 만 화면 없이도 그린다(약 0.5초마다 깜빡여 여러 장을 찍어야 잡힌다). Firefox 는 계산값만 볼 수 있다. 두 브라우저 모두 `caret-color: auto` 의 계산값을 `auto` 가 아니라 글자색으로 돌려준다.

## 묶음 18 (visual 12 · 14 · 16 · 17) — 기준 `03eaad19d`

검사: `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤 901 PASS / 0 FAIL(WARN 290 그대로). `check_question_form.py --all` 통과(playground 243 PASS). 검사기 테스트 450 · sync 테스트 35 통과, 생성 문서 `--check` 통과.

출처: CSS Scroll Snap 1(2026-12-02 편집자 초안) · CSS Overscroll Behavior 1(2026-06-30 편집자 초안) · MDN 호환 자료(`scroll-snap-stop` · `scroll-margin` · `scroll-margin-top` · `scroll-padding` · `overscroll-behavior` · `-x` · `-y` · `-block`) · Chromium 저장소의 `style_resolver.cc` 와 `runtime_enabled_features.json5`. 받아 둔 원문은 저장소에 싣지 않았다. 잰 값은 화면 없이 띄운 Chrome 159 · Firefox 162 에서 `<!DOCTYPE html>` 을 넣은 문서로 쟀다(스크롤 위치 · 계산값 · `getAnimations()`). 스크롤은 `scrollBy()` · `scrollTo()` 와 만들어 넣은 휠 입력으로 움직였다 — 손가락 스와이프 · 튕김 · 뒤로가기 제스처 · 당겨서 새로고침은 재지 못했다. **Firefox 162 는 만들어 넣은 휠 입력이 `overscroll-behavior` 를 아예 따르지 않아**(넘치는 상자의 평범한 `contain` 도 바깥 스크롤을 막지 못했다) 체이닝은 Chrome 에서만 쟀다.

### visual/12-scroll-snap-stop

본 것: `2-summary.md` 228줄 · `1-question.md` 110줄 · `3-answer.md` 182줄(520줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:112 ~ 113 · 170 ~ 172, `3-answer.md`:71 · 73 · 172 | 사실 | "`flex-shrink: 0` 과 `min-width` 는 하나만 있어도 줄지 않는다 · 둘 중 하나만 있어도 넘침은 생긴다" → 넘침을 만드는 것은 `min-width` 다. `flex-shrink: 0` 만 남기면 카드가 글자 폭에 머물러 넘치지 않는다. `flex-shrink: 0` 이 일을 하는 것은 폭을 `width` 로 줬을 때다 | 잰 값(두 브라우저 — 180px 컨테이너에 숫자 카드 셋. 둘 다 · `min-width` 만: 내용 너비 540px. `flex-shrink: 0` 만 · 둘 다 없음: 카드 폭 약 20px, 내용 너비 180px. `width: 180px` 만: 카드 60px. `width` 와 `flex-shrink: 0`: 540px) | 고침 |
| `2-summary.md`:186 ~ 189 | 사실 | 보장 표의 "원본 재료 기준" · "(확인 필요)" → 명세의 값 정의와 속성 정의. `always` 가 듣는 스크롤의 줄을 더함 | CSS Scroll Snap 1 「scroll-snap-stop」 "normal — The scroll container may pass over a snap position defined by this element" · "always — The scroll container must not pass over a snap position defined by this element during the execution of a scrolling operation; it must instead snap to the first of this element's snap positions." · "This property has no effect on non-relative scrolling operations" · "Initial: normal · Inherited: no · Animation type: discrete" · 「6. Snapping Mechanics」 "The precise model algorithm to select a snap position to snap to is intentionally left mostly undefined" | 고침 |
| `2-summary.md`:149 · 154 · 180 | 사실 | "애니메이션되지 않음" → 중간값 없음(명세의 분류는 `discrete`). 전환이 시작되지 않는다는 잰 값 | 위 "Animation type: discrete" · 잰 값(두 브라우저 — `transition: scroll-snap-stop 1s linear` 에서 값을 바꾸면 `getAnimations()` 0개 · 계산값이 곧바로 `always`. `allow-discrete` 를 붙이면 1개이고 25% 에서 `normal`, 75% 에서 `always`) | 고침 |
| `2-summary.md`:228 | 사실 | `proximity` "가까이서 멈췄을 때만 맞춰진다 (확인 필요)" → 맞출지 말지는 브라우저의 재량. 엄격함을 적지 않으면 `proximity` | "proximity — … the scroll container may snap to a snap position at the termination of a scroll, at the discretion of the UA given the parameters of the scroll." · "If no strictness value is specified, proximity is assumed." | 고침 |
| `2-summary.md`:229 | 사실 | `proximity` 와 `always` "브라우저마다 다를 수 있다 (확인 필요)" → 잰 값 | 잰 값(`x proximity` 컨테이너의 `always` 카드 다섯에 `scrollBy({left: 400})` — Chrome 360px · Firefox 400px) | 고침 |
| `2-summary.md`:230 ~ 231 | 사실 | 키보드 · `scrollBy` 에도 적용되는지 "(확인 필요)" → 명세의 규칙과 잰 값, 휠에서 두 브라우저가 갈린다는 것 | 위 "no effect on non-relative scrolling operations" · 「6.1」 "relative scroll … programmatically scrolling via APIs such as scrollBy() · paging operations such as the PgUp/PgDn keys · pressing an arrow key" · "absolute scroll … programmatically scrolling via APIs such as scrollTo() · manipulating the scrollbar thumb explicitly · Home/End keys" · 잰 값(두 브라우저 — `always` 카드 다섯에 `scrollBy(700)` 180px · `scrollTo(700)` 720px. 휠 400px 한 번 — Firefox 180px · Chrome 360px) | 고침 |
| `2-summary.md`:232 | 사실 | 아이템 일부에만 `always` "(확인 필요)" → 명세로는 그렇고, Firefox 는 바로 다음 카드일 때만 멈춘다 | 위 값 정의("defined by this element") · 잰 값(카드 다섯 가운데 셋째에만 — `scrollBy(700)` 이 Chrome 360px · Firefox 720px. 둘째에만 — 두 브라우저 180px) | 고침 |
| `2-summary.md`:95, `3-answer.md`:12 · 22 · 36 · 48 · 56 | 사실 | 정답 1 · 2 · 3 · 5 · 6 의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — 카드 셋 `always` 에 `scrollBy(400)` 180px · `normal` 360px · 값을 쓰지 않은 카드의 계산값 `normal` · 컨테이너에만 `always` 면 자식의 계산값 `normal` 이고 `scrollBy(700)` 720px · 스냅 설정 없이 `always` 만 걸면 400px 그대로) | 고침 |
| `2-summary.md`:233 | 낡음 | 지원 범위 "(확인 필요)" → 지원 판 | 호환 자료 `scroll-snap-stop`(Chrome 75 · Firefox 103 · Safari 15) | 고침 |
| `2-summary.md`:114 | 이해 | "그러면 넘침이 없어" — 앞 줄을 고치면서 가리킴말이 가리키는 것이 없어짐 → "카드가 컨테이너 안에 다 들어가면" | 논리 | 고침 |
| — | — | 손가락 스와이프에서 `always` 가 한 장씩 멈추는지 · Chrome 의 휠이 `always` 를 지나친 것이 실제 휠에서도 그런지 | 터치 입력을 만들지 못했다(CDP 의 터치 스크롤 제스처는 화면 없는 실행에서 스크롤 위치가 0 그대로였다). 글에는 "화면 없이 띄운 브라우저에 휠 입력을 만들어 넣어 잰 것" 이라 적었다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 문법 `normal | always` · 기본값 · 상속 안 됨 · 아이템에 단다 · 질문 4 · 7 의 답 · 화살표 키 한 번은 `always` · `normal` 모두 다음 카드(180px)에 멈춤.

갈래별 수: 사실 8 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### visual/14-scroll-margin

본 것: `2-summary.md` 244줄 · `1-question.md` 113줄 · `3-answer.md` 176줄(533줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:147 · 200 | 사실 | "음수 불가 — 원본 자료의 주장 … (확인 필요)" → 틀렸다. 명세의 값에 범위 제한이 없고 두 브라우저도 음수를 받는다 | CSS Scroll Snap 1 「scroll-margin」 "Value: <length>{1,4}" · 「scroll-padding」 "<length-percentage [0,∞]>" · 잰 값(두 브라우저 — `CSS.supports('scroll-margin', '-16px')` `true`, `0 -16px` 이면 카드 2 가 스크롤 위치 196px 에 멈춤) | 고침 |
| `2-summary.md`:140 · 201 | 사실 | "애니메이션 가능 — 원본 자료의 주장 (확인 필요)" → 명세의 분류와 두 브라우저의 차이 | "Animation type: by computed value type" · 잰 값(`scroll-margin-top` 0px → 100px 의 1초 `linear` 전환 — Firefox 는 전환 1개이고 절반에서 50px. Chrome 은 전환 0개. 스크립트 애니메이션은 Chrome 이 25% 0px · 50% 100px, Firefox 가 50% 50px) | 고침 |
| `2-summary.md`:198 | 사실 | 스냅 영역의 정의 "(확인 필요)" → 명세의 글 | "The scroll snap area is determined by taking the transformed border box, finding its rectangular bounding box (axis-aligned in the scroll container's coordinate space), then adding the specified outsets." | 고침 |
| `2-summary.md`:199 | 사실 | `mandatory` "(확인 필요)" → 명세의 글 | "mandatory — … If a valid snap position exists then the scroll container must snap at the termination of a scroll" · "The precise model algorithm … is intentionally left mostly undefined" | 고침 |
| `2-summary.md`:118 ~ 119 · 136, `3-answer.md`:11 · 23 · 34 · 42 · 169 | 사실 | 수치 · 데모 · 정답 1 ~ 4 · 풀이의 "(코드에서 읽은 것 — 렌더 실측 아님)" → 명세의 규칙과 잰 값 | 「Unreachable Snap Positions」 "the used snap position for this snap area is the position resulting from scrolling as much as possible in each relevant axis toward the desired snap position" · 잰 값(두 브라우저 — 200px 컨테이너 · 180px 카드 셋 · `0 16px`: 멈추는 스크롤 위치 0 · 164 · 340, 카드 2 는 16px · 카드 3 은 20px 안쪽, 카드 사이 0px. `0 0 0 16px` 도 164, `0 16px 0 0` 은 180) | 고침 |
| `2-summary.md`:243 | 사실 | `#id` 이동 · `scrollIntoView()` "알려져 있다 (확인 필요)" → 명세와 잰 값 · Safari 의 판 | "If a page is navigated to a fragment that defines a target element (one that would be matched by :target, or the target of scrollIntoView()), the UA should use the element's scroll snap area, rather than just its border box, … even when snapping is off" · 잰 값(두 브라우저 — 스냅 없는 스크롤 상자에서 `scroll-margin-top: 50px` 인 제목이 위 끝에서 50px, 없으면 0px) · 호환 자료의 Safari 주석 "Before version 14.1, scroll margin is not applied for scrolls to fragment target or scrollIntoView()" | 고침 |
| `2-summary.md`:244 | 사실 | 개별 · 논리 속성 "(확인 필요)" → 명세의 이름과 잰 값 | 「Physical Longhands」 · 「Flow-relative Longhands」의 이름들 · 잰 값(두 브라우저 — `scroll-margin-inline-start: 16px` 이 164px) | 고침 |
| `2-summary.md`:245 | 사실 | 퍼센트 "설명이 있다 (확인 필요)" → 받지 않는다 | "Percentages: n/a" · 잰 값(두 브라우저 — `CSS.supports('scroll-margin', '10%')` · `'auto'` 가 `false`, `0 10%` 면 180px) | 고침 |
| `2-summary.md`:102, `3-answer.md`:167 | 사실 | "`flex-shrink: 0` 이라 카드가 줄어들지 않는다 · `flex-shrink: 0` 으로 카드 너비를 지킨다" → 너비를 지키는 것은 `min-width: 180px` 이다 | 12 의 첫 줄과 같은 잰 값(`flex-shrink: 0` 만으로는 카드가 글자 폭) | 고침 |
| `2-summary.md`:246 | 낡음 | 지원 판을 한 줄 더함 | 호환 자료 `scroll-margin`(Chrome 69 · Firefox 90 · Safari 14.1) | 고침 |
| — | — | `end` 정렬에서 Chrome 이 멈추는 자리 — `scroll-snap-align: end` · `0 16px` 에서 명세로 계산한 자리는 0 · 176 · 340 인데 Chrome 159 는 100 ~ 150px 에서 164px 에, 200px 에서 176px 에 멈췄다(Firefox 는 176px) | 까닭을 찾지 못했다 — 글은 "오른쪽 마진은 `end` 정렬일 때 멈출 자리를 바꾼다" 까지만 적고 있고 그것은 두 브라우저에서 맞다(왼쪽만 16px 이면 160px) | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 문법 `<length>{1,4}` · 기본값 0 · 상속 안 됨(컨테이너에 달면 자식의 계산값 0px 이고 카드 2 가 180px) · 컨테이너의 `scroll-padding-left: 16px` 과 카드 하나의 `scroll-margin-left` 가 같은 자리(164px) · 스냅포트의 정의("its scrollport, as reduced by scroll-padding") · 질문 5 ~ 8 의 답.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### visual/16-overscroll-behavior-x

본 것: `2-summary.md` 251줄 · `1-question.md` 118줄 · `3-answer.md` 169줄(538줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:129 ~ 130 · 183 ~ 185, `3-answer.md`:47 | 사실 | "콘텐츠가 상자보다 좁으면 … 이 속성이 다룰 상황도 없다" → 스크롤 컨테이너가 아니면 값이 무시되고, 스크롤 컨테이너이면 넘치지 않아도 Chrome 144 · Firefox 150 부터 체이닝을 막는다 | CSS Overscroll Behavior 1 "An element that is not scroll container must accept but ignore the values of this property." · "If a scroll container has no potential to scroll, because it does not overflow in the direction of the scroll, the element is always considered to be at the scroll boundary." · 호환 자료(Chrome 63 ~ 144 · Firefox 59 ~ 150 · Safari 16 의 주석 "The property has no effect on scroll containers that have no scrollable overflow.") · 잰 값(Chrome 159 — 넘치지 않는 `overflow-x: auto` · `contain` 상자 위의 가로 휠 200px 에 바깥 0px, `contain` 을 빼면 200px) | 고침 |
| `2-summary.md`:211 ~ 212 | 사실 | 보장 표의 "원본 값 설명 · 원본 재료" → 명세의 값 정의와 속성 정의 | "contain — … must not perform non-local boundary default actions such as scroll chaining or navigation. … This value must not modify the behavior of how local boundary default actions should behave, such as showing any overscroll affordances." · "none — This value implies the same behavior as contain and in addition this element must also not perform local boundary default actions" · "Initial: auto · Inherited: no · Animation type: discrete" | 고침 |
| `2-summary.md`:178 ~ 179 · 213 · 255, `3-answer.md`:40 | 사실 | 뒤로가기 제스처 "브라우저마다 다를 수 있다 (확인 필요)" · "`none` 이 필요하다는 설명도 있다 (확인 필요)" → 명세는 `contain` 이 탐색도 막는다고 적는다. 기기에서 재지 못했다는 표시는 남김 | 위 `contain` 의 정의("or navigation") | 고침 |
| `2-summary.md`:214 | 사실 | 바운스의 모양 "(확인 필요)" → 명세가 정하지 않는다 | "This specification does not mandate if and how scroll chaining or overscroll affordances be implemented. This specification only allows the content author to disable them if any are implemented." | 고침 |
| `2-summary.md`:252 | 사실 | 단축 속성 "(확인 필요)" → 값의 차례와 잰 값 | "a shorthand property that sets the specified values of overscroll-behavior-x and overscroll-behavior-y in that order" · 잰 값(두 브라우저 — `contain none` 의 계산값 가로 `contain` · 세로 `none`) | 고침 |
| `2-summary.md`:253 | 사실 | 논리 속성 "알려져 있다 (확인 필요)" → 명세의 이름과 잰 값 | 「4.4. Flow-relative Longhands」 "overscroll-behavior-inline, overscroll-behavior-block" · 잰 값(두 브라우저 — 가로쓰기에서 `-inline: none` 의 계산값이 가로 `none`) | 고침 |
| `2-summary.md`:254 | 사실 | 루트 스크롤러 "어느 요소에 걸어야 하는지는 브라우저마다 … (확인 필요)" → 루트 요소 `html` | 명세의 예 "html { /* only disable pull-to-refresh but allow swipe navigations */ overscroll-behavior-y: contain; }" · Chromium `style_resolver.cc` "RuntimeEnabledFeatures::PropagateOverscrollBehaviorFromRootEnabled() ? document_element_style : overflow_style" · `runtime_enabled_features.json5` "name: \"PropagateOverscrollBehaviorFromRoot\", status: \"stable\"" · 잰 값(Chrome 159 — 끝까지 내린 `iframe` 위의 휠 200px 에 바깥 페이지가 값 없음 200px · `html` 에 `contain` 0px · `body` 에 `contain` 200px) | 고침 |
| `2-summary.md`:133 · 168 · 205, `3-answer.md`:66 · 69 | 사실 | "애니메이션되지 않는다" → 중간값이 없다(명세의 분류는 `discrete`). 전환이 시작되지 않는다는 잰 값 | 위 "Animation type: discrete" · 잰 값(두 브라우저 — `transition: overscroll-behavior-x 1s linear` 에서 값을 바꾸면 전환 0개 · 계산값이 곧바로 `none`) | 고침 |
| `2-summary.md`:154, `3-answer.md`:12 · 22 ~ 23 · 59 | 사실 | 데모 · 정답 1 · 2 · 7 의 "(코드에서 읽은 것 — 렌더 실측 아님)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — 데모의 안쪽 너비 224px · 콘텐츠 466px. Chrome 159 — 끝에 닿은 `.strip` 위의 가로 휠 200px 에 `.page` 가 값 없음 200px · `contain` 0px · `none` 0px, `overscroll-behavior-x: none` 인 세로 스크롤 상자의 아래 끝에서 세로 휠 200px 에 페이지 200px) | 고침 |
| `2-summary.md`:256 | 낡음 | 값이 셋이라는 글에 지금 초안의 넷째 값 `chain` 을 더함 | 2026-06-30 편집자 초안 "Value: contain \| none \| auto \| chain" · "chain — This value indicates that the element may perform non-local boundary default actions such as scroll chaining or navigation. However, the element must not perform local boundary default actions" · 호환 자료 `overscroll-behavior-x.chain`(Chrome 150 · Firefox 157 · Safari 없음) · 잰 값(두 브라우저 — `CSS.supports('overscroll-behavior-y', 'chain')` `true`) | 고침 |
| `2-summary.md`:257 | 낡음 | 지원 판을 한 줄 더함 | 호환 자료 `overscroll-behavior-x`(Chrome 63 · Firefox 59 · Safari 16) | 고침 |
| `3-answer.md`:161 | 이해 | "자식 `.content` 에 걸어도 상속 구조상 의미가 없다" → 스크롤 컨테이너가 아니라서 값이 무시된다(상속과는 관계없는 까닭이다) | 첫 줄의 "must accept but ignore" | 고침 |
| `2-summary.md`:155 ~ 162 | 구조(제안) | 문법 줄 `auto \| contain \| none` 과 값 표에 `chain` 을 넣는 안 — Safari 가 받지 않고 원본 재료의 값이 셋이라 「더 들어가면」에만 적었다 | 위 `chain` 의 줄 | 제안 |
| — | — | 뒤로가기 스와이프가 `contain` 으로 막히는지(기기) · `contain` 에서 튕김이 남는지 · Firefox 의 체이닝 | 제스처 · 튕김은 화면 없는 실행에서 볼 수 없었고, Firefox 는 만들어 넣은 휠이 이 속성을 따르지 않았다 — 글의 표시를 남겼다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 기본값 `auto` · 상속 안 됨 · 가로만 다룸 · 질문 3 · 5 · 6 의 답.

갈래별 수: 사실 9 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 3.

### visual/17-overscroll-behavior-y

본 것: `2-summary.md` 275줄 · `1-question.md` 115줄 · `3-answer.md` 168줄(558줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안의 안) | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:34 ~ 41 | 질문정답 | 정답 3 「생기지 않는다 — 상자 안에 스크롤 자체가 없다」의 본문 "휠은 처음부터 바깥 페이지를 움직인다고 보는 것이 자연스럽다 (추론)" → Chrome 144 · Firefox 150 부터는 `contain` 이 휠을 막아 페이지가 움직이지 않는다. 그 전의 판과 Safari 에서만 페이지가 움직인다. 질문의 글과 제목은 그대로다 | 16 의 첫 줄과 같은 명세의 두 대목 · 호환 자료 · 잰 값(Chrome 159 — 높이 제한 없는 `overflow-y: auto` · `contain` 상자 위의 휠 200px 에 페이지 0px, `contain` 을 빼면 200px, `overflow` 를 주지 않고 `contain` 만 걸면 200px) | 고침 |
| `2-summary.md`:111 ~ 113 · 191 ~ 192 · 280 | 사실 | "스크롤 자체가 없는 상자에는 정할 「끝 너머」가 없다 · 상자 안에 스크롤이 없고 끝도 없다 · 브라우저마다 다를 수 있다 (확인 필요)" → 위와 같은 규칙으로 | 위와 같음 | 고침 |
| `2-summary.md`:165 ~ 166 · 219 ~ 222 · 237 · 246 · 257, `3-answer.md`:77 | 사실 | 당겨서 새로고침을 막으려고 `body` 에 건다(원본 팁 · 예제 코드) "브라우저에 따라 … `html` 일 수 있어 (확인 필요)" → 루트 요소 `html` 에 건다. 지금의 Chrome 은 `body` 의 값을 뷰포트로 옮기지 않는다. 예제 코드의 선택자도 `html` 로 | 16 의 루트 요소 줄과 같은 출처와 잰 값 | 고침 |
| `2-summary.md`:80 · 176, `3-answer.md`:48 | 사실 | `contain` 의 바운스 "막지는 않는 값으로 읽힌다 · 원본은 막는다고 하지 않는다" → 명세가 막지 않는다고 적는다 | 16 의 둘째 줄과 같은 `contain` 의 정의 | 고침 |
| `2-summary.md`:234 ~ 236 · 238 | 사실 | 보장 표의 "원본 값 설명 · (확인 필요)" → 명세의 글 | 위 값 정의 · "does not mandate if and how scroll chaining or overscroll affordances be implemented" · 「5. Security Considerations」 "overscroll navigations (e.g., pull-to-refresh, swipe navigations)" · "Initial: auto · Inherited: no · Animation type: discrete" | 고침 |
| `2-summary.md`:277 ~ 278 | 사실 | 짝 속성 · 축약 속성 · 값의 차례 "(확인 필요)" → 명세와 잰 값 | 16 의 단축 속성 줄 · "If only one value is specified, the second value defaults to the same value." · 잰 값(두 브라우저 — `contain` 하나면 두 방향 모두 `contain`) | 고침 |
| `2-summary.md`:279 | 사실 | 논리 속성 "(확인 필요)" → 잰 값 | "The mapping depends on the element's writing-mode." · 잰 값(두 브라우저 — `writing-mode: vertical-rl` 에서 `-block: contain; -inline: none` 의 계산값이 가로 `contain` · 세로 `none`) | 고침 |
| `2-summary.md`:281 | 사실 | 예전의 JavaScript 방법 "(확인 필요)" → 명세의 머리말 | 「1. Introduction」 "a content author will install event listeners without the passive flag set and will use preventDefault() when there is a risk that scroll chaining will occur. This is detrimental … The user agent may in the future introduce new input methods for scrolling that are not supported by the content author's event listeners. · A non passive event listener will delay scrolling" | 고침 |
| `2-summary.md`:181 | 사실 | "애니메이션되지 않는다" → 중간값이 없다(`discrete`) 와 잰 값 | 16 의 같은 줄(세로 속성으로도 전환 0개. `allow-discrete` 를 붙이면 25% `auto` · 75% `none`) | 고침 |
| `2-summary.md`:153, `3-answer.md`:12 · 23 · 64 · 70 · 164 | 사실 | 데모 · 정답 1 · 2 · 6 · 7 · 풀이의 "(코드에서 읽은 것 — 렌더 실측 아님)" · "(추론)" 과 근거 없는 단정 → 잰 값 | 잰 값(두 브라우저 — 데모의 상자 높이 100px · 내용 176px, 원본 예제만 든 문서의 높이가 600px 창에서 600px. Chrome 159 — 끝에 닿은 `.list` 위의 휠 200px 에 페이지가 `contain` 0px · `none` 0px · 값 없음 200px · `chain` 200px. 바깥 `div` 에만 `contain`: 안쪽 끝의 휠 150px 에 바깥 `div` 150px · 페이지 0px, 바깥 `div` 도 끝이면 페이지 0px. `overscroll-behavior-y: none` 인 가로 스크롤 상자의 오른쪽 끝에서 가로 휠 200px 에 바깥 상자 200px) | 고침 |
| `2-summary.md`:182 · 282 | 낡음 | "값은 키워드 셋뿐이다" → 지금 초안은 `chain` 을 더해 넷 | 16 의 `chain` 줄 | 고침 |
| `2-summary.md`:283 | 낡음 | 지원 판을 한 줄 더함 | 호환 자료 `overscroll-behavior-y`(Chrome 63 · Firefox 59 · Safari 16) | 고침 |
| `3-answer.md`:30 | 구조(제안) | 정답 3 의 제목 「생기지 않는다 — 상자 안에 스크롤 자체가 없다」를 「판에 따라 다르다 — 지금의 Chrome · Firefox 는 `contain` 이 막는다」로 바꾸는 안(지금은 제목이 본문의 앞 절반만 말한다). 질문의 물음도 "바깥 페이지는 움직이나" 로 바꾸면 답이 또렷하다 | 첫 줄과 같음 | 제안 |
| `2-summary.md`:171 ~ 177 | 구조(제안) | 문법 줄과 값 표에 `chain` 을 넣는 안 | 16 의 제안과 같음 | 제안 |
| — | — | 휴대폰에서 당겨서 새로고침이 `html` 의 값으로 막히는지 · Firefox 의 체이닝 | 휴대폰을 재지 못했고(글에 그렇게 적었다) Firefox 는 만들어 넣은 휠이 이 속성을 따르지 않았다 | 확인하지 못함 |

맞다고 확인한 것(고치지 않음): 기본값 `auto` · 상속 안 됨(자식의 계산값 `auto`) · 세로만 다룸 · 질문 4 · 5 · 8 의 답(8 의 "원본 팁은 `body` 에 걸라고 한다" 는 팁의 내용을 묻는 것이라 그대로 맞다 — 본문에 팁이 듣지 않는다는 것을 더했다).

갈래별 수: 사실 9 · 질문정답 1 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### 묶음 18 을 출처와 다시 대조하며 바로잡은 것(2026-12-31)

위 표의 출처(CSS Scroll Snap 1 · CSS Overscroll Behavior 1 · MDN 호환 자료 · Chromium 코드)를 새로 받아 맞춰 봤고, 잰 값을 Chrome 159 와 Firefox 162 에서 새로 쟀다. 인용한 대목은 모두 있었고 다시 잰 값도 같았다. 뷰포트의 값을 루트 요소에서 읽는 것은 WebKit 코드도 같다(`LocalFrameView.cpp` 의 `verticalOverscrollBehavior()` 가 `documentElement()` 의 값을 돌려준다). 아래는 문장이 넓거나 앞뒤가 어긋나 고친 것이다. 받아 둔 원문은 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `visual/16-overscroll-behavior-x/2-summary.md`:129 | 사실 | 스크롤 컨테이너는 "`overflow` 가 `visible` 이 아닌 상자" → `visible` 도 `clip` 도 아닌 상자 | 잰 값(Chrome 159 — `overflow-x: clip` · `contain` 상자 위의 가로 휠 200px 에 바깥 상자 200px. 세로도 `overflow: clip` 이면 페이지 200px, `overflow: hidden` 이면 0px) | 고침 |
| `visual/16-overscroll-behavior-x/2-summary.md`:183, `visual/17-overscroll-behavior-y/2-summary.md`:191 | 사실 | "`overflow-x`(`overflow-y`)가 없으면 스크롤 컨테이너가 아니다" → `overflow` 를 어느 방향으로도 주지 않으면 | 잰 값(두 브라우저 — `overflow-x: auto` 만 준 상자의 `overflow-y` 계산값이 `auto`. Chrome 159 — 그 상자에 `overscroll-behavior-y: contain` 을 걸면 세로 휠 200px 에 페이지 0px) | 고침 |
| `visual/17-overscroll-behavior-y/3-answer.md`:35 ~ 36 | 질문정답 | 정답 3 의 본문이 제목 「생기지 않는다」를 "여기까지다"로 감싸면서 바로 아래에서는 "처음부터 끝 너머의 스크롤"이라 적어 어긋남 → 제목이 그대로 맞는 것은 예전 판과 Safari 이고, 명세로는 끝 너머의 스크롤로 친다고 밝힘. 제목은 그대로 두었다(위 제안이 남는다) | "the element is always considered to be at the scroll boundary" · 호환 자료의 판 | 고침 |
| `visual/17-overscroll-behavior-y/2-summary.md`:226 | 이해 | "애니메이션 가능하지 않은 속성이다" 가 남아 같은 글의 181줄("중간값이 없다")과 말이 다름 → "중간값이 없는 속성이다(명세의 분류는 `discrete`)" | "Animation type: discrete" | 고침 |

질문의 글은 바뀐 곳이 없다.

### 묶음 18 의 합계와 다음 묶음에 알릴 것

네 주제 2,149줄. 고침 — 사실 35 · 질문정답 1 · 낡음 6 · 이해 2 · 문장 0. 구조 제안 3. 확인하지 못함 7(터치 · 제스처 · 튕김 · 휴대폰을 재지 못한 것 넷 · Firefox 의 체이닝 둘 · Chrome 의 `end` 정렬 자리 하나). 질문의 글은 고치지 않았다.

- **"스크롤되지 않는 상자에는 효과가 없다"는 스크롤 컨테이너인지와 넘치는지를 가른다** — `overflow` 가 `visible` 이면 값이 무시되고, 스크롤 컨테이너이면 넘치지 않아도 지금의 Chrome · Firefox 는 `overscroll-behavior` 를 따른다(호환 자료에 판이 둘로 나뉘어 있다 — 배열의 첫 항목만 읽으면 놓친다).
- **"`body` 에 건다"는 팁은 뷰포트로 옮겨지는 값인지 본다** — `overscroll-behavior` 는 루트 요소의 값만 옮겨진다. `iframe` 안 문서의 끝에서 바깥 페이지로 넘어가는지로 화면 없이도 잴 수 있다.
- **flex 카드의 "줄지 않는다"는 폭을 무엇이 만드는지부터 본다** — `min-width` 로 준 폭은 `flex-shrink` 와 관계없이 지켜지고, `flex-shrink: 0` 만으로는 폭이 생기지 않는다.
- **원본 재료의 "애니메이션: False"는 명세의 `discrete` 다** — "한 번에 바뀐다"는 맞지만 까닭은 "중간값이 없다"이다. 반대로 명세가 보간한다고 적어도 브라우저가 따르지 않는 속성이 있다(`scroll-margin` — Chrome 159).
- **Chrome 은 `setContent` 로 문서를 갈아도 페이지의 스크롤 위치가 남는다** — 휠을 넣기 전에 `scrollTo(0, 0)` 을 하지 않으면 마우스가 화면 밖의 요소를 가리켜 모든 값이 "체이닝됨"으로 나온다(이 묶음에서 처음에 그렇게 잘못 쟀다가 다시 쟀다).
- Firefox 는 화면 없는 실행에서 만들어 넣은 휠이 `overscroll-behavior` 를 따르지 않는다 — 체이닝은 Chrome 에서만 잴 수 있다. 스크롤 스냅은 두 브라우저 모두 `scrollBy()` · `scrollTo()` 로 잴 수 있다.
