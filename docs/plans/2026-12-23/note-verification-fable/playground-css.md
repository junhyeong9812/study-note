# playground/css — 학습 글 검증 기록

- 무엇을: `playground/css/` 의 주제를 다섯씩 묶어, 주제마다 `2-summary.md` · `1-question.md` · `3-answer.md` 를 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(CSSWG 편집자 초안 · W3C CSS 2 · OpenType 명세 · MDN 원문과 호환 자료 `mdn/browser-compat-data`)를 `curl` 로 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 글의 예제는 브라우저 화면에서 보는 것이라 돌리지 않았고(글도 "실행하지 않음"이라 밝힌다), 명세의 문법 · 초기값 · 알고리즘과 대조했다.
- 지킨 것: 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록은 그대로다. 질문의 글은 한 곳도 고치지 않았다. 구조는 고치지 않고 제안으로 남겼다. 글이 `(확인 필요)` 로 남겨 둔 줄은 출처로 확인한 것만 표시를 떼고(틀린 곳은 고쳐), 열지 못한 것은 그대로 두었다.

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
