# css/units-values/18 — Named colors — 정리 (힌트)

> 출처 — study-site 항목 `css/named-colors`(항목 데이터 `data/css/units-values.json`) · 정답 코드 study-practice `css/units-values/reference/named-colors.html`\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).\
> 실행 — 실행하지 않음 — 브라우저 화면에서 결과를 보는 예제다 — 글로 옮길 출력이 없다.

## 한눈에 — 쉽게 말하면

**이름 색상(named color)은 「물감 상자에 미리 이름표가 붙은 물감」이다.**
물감을 섞지 않아도 「토마토」 칸을 집으면 늘 같은 빨강이 나온다.
CSS 도 똑같은 구조다.
`tomato` 라고 쓰면 브라우저가 미리 정해 둔 표에서 그 이름을 찾아 정해진 색 하나로 칠한다.

> **이름 색상(named color)** — CSS 가 미리 이름을 붙여 둔 색 키워드.\
> 예: `red` · `blue` · `tomato` · `cornflowerblue`.

| 비유 | 실체 |
|---|---|
| 물감 상자 | CSS 가 미리 정의한 148개 색 이름의 목록 |
| 이름표 | `tomato` · `coral` 같은 `<color-name>` 키워드 |
| 칸에서 물감을 꺼내 칠하기 | `background: tomato` 처럼 색이 들어갈 자리에 이름을 쓰기 |
| 상자에 없는 물감 | 목록에 없는 단어 — 색이 되지 않는다 |

```text
  background: tomato
              │
              ▼
  ┌───────────────────────────┐
  │ 미리 정의된 색 이름 목록    │
  │  tomato        → 색 하나   │
  │  cornflowerblue → 색 하나  │
  │  ... (148개)               │
  └───────────────────────────┘
              │
              ▼
     그 색으로 배경을 칠한다
```

## 이 주제가 답하려는 질문

1. 색 이름 하나를 쓰면 브라우저는 무엇을 하는가?
2. 이름 색상 위에 글자를 얹을 때, 배경이 옅으면 어떻게 읽히게 하는가?
3. 이름 색상은 어디에 편리하고, 실제 서비스(프로덕션)에서는 왜 다른 방식을 권하는가?

## 동작 방식

### (1) 이름이 색 하나로 바뀐다

**언제 쓰나** — 색 코드를 외우지 않고 빨리 색을 넣고 싶을 때 쓴다.
프로토타이핑이나 학습에 편하다.

```text
입력:  .swatch { background: mediumseagreen; }
         │
         ▼  브라우저가 「mediumseagreen」을 미리 정의된 목록에서 찾는다
         │
         ▼  목록에 있다 → 정해진 색 하나로 바꾼다
결과:  그 칸의 배경이 초록 계열 한 가지 색으로 칠해진다
```

- 이름은 색 값을 받는 자리(`<color>`)라면 어디에나 쓸 수 있다.
- 브라우저는 이름을 목록에서 찾는다.
- 찾은 이름은 늘 같은 색 하나에 대응한다.
- 그래서 같은 이름을 두 곳에 쓰면 두 곳이 같은 색이 된다.

> **프로토타이핑** — 완성품 전에 모양과 흐름을 빠르게 확인하려고 대충 만들어 보는 일.\
> 예: 색 코드를 고르기 전에 `tomato` · `coral` 로 칸만 칠해 보기.

### (2) 칸마다 인라인 `style` 로 다른 이름을 준다

**언제 쓰나** — 예제처럼 칸 하나하나에 서로 다른 색을 붙일 때 쓴다.

```text
입력:  <div class="swatch" style="background: tomato">tomato</div>
       <div class="swatch" style="background: coral">coral</div>
         │
         ▼  class="swatch" 는 공통 모양(여백·글자)을 준다
         ▼  style="background: …" 는 그 칸에만 배경색을 준다
결과:  모양은 같고 배경색만 다른 칸들이 생긴다
```

- `class` 는 여러 요소가 같이 쓰는 규칙을 고른다.
- `style` 속성(인라인 스타일)은 그 요소 하나에만 붙는다.
- 인라인 스타일은 클래스 선택자 규칙보다 우선한다(스타일시트 쪽 선언에만 `!important` 가 붙으면 그쪽이 이긴다).
- 그래서 `.swatch` 에 배경을 따로 적어도 인라인 `background` 가 이긴다.

> **인라인 스타일** — HTML 요소의 `style` 속성에 직접 적은 CSS 선언.\
> 예: `<div style="background: tomato">`.

### (3) 글자색 — 기본은 흰색, 옅은 배경은 `.dark` 가 덮는다

**언제 쓰나** — 배경색이 칸마다 다를 때 글자가 모든 칸에서 읽히게 하려고 쓴다.

```text
입력:  .swatch       { color: white;   text-shadow: …; }
       .swatch.dark  { color: #1e293b; text-shadow: none; }
       <div class="swatch dark" style="background: papayawhip">
         │
         ▼  이 칸은 두 규칙에 모두 걸린다
         ▼  .swatch.dark(클래스 둘)가 .swatch(클래스 하나)보다 구체적이다
         ▼  color 와 text-shadow 는 .swatch.dark 값으로 덮인다
결과:  papayawhip 칸만 어두운 글자 · 그림자 없음, 나머지는 흰 글자 · 그림자
```

- 진한 배경(`slateblue` 등)에는 흰 글자가 잘 보인다. `tomato` · `coral` 같은 중간 밝기의 색은 흰 글자가 읽히기는 해도 대비가 넉넉하지 않다(「어디서 틀리나 2」의 수치).
- `papayawhip` 은 매우 옅은 색이라 흰 글자를 얹으면 읽기 어렵다.
- 그래서 그 칸에만 `dark` 클래스를 붙여 어두운 글자로 바꾼다.
- 선택자가 더 구체적인 규칙이 같은 속성을 덮어쓴다.
- 덮어쓰지 않은 속성(`font-weight` 등)은 `.swatch` 값이 그대로 남는다.

> **명시도(specificity)** — 같은 요소에 걸린 규칙이 부딪칠 때 어느 쪽이 이기는지 정하는 선택자의 「구체적인 정도」.\
> 예: `.swatch.dark` 는 `.swatch` 보다 명시도가 높다.

### (4) 칸 배치 — 줄마다 같은 너비로 나눈다

**언제 쓰나** — 색 견본을 한 줄에 고르게 늘어놓을 때 쓴다.

```text
입력:  .row { display: flex; gap: 8px; margin-bottom: 8px; }
       .row:last-child { margin-bottom: 0; }
       .swatch { flex: 1; }
         │
         ▼  .row 안의 칸들이 가로로 놓인다
         ▼  flex: 1 이라 남는 너비를 칸끼리 똑같이 나눈다
         ▼  gap 은 칸 사이에만 간격을 둔다
         ▼  마지막 줄은 아래 여백이 0 이다
결과:  3칸짜리 줄 두 개, 칸 너비는 줄마다 같다
```

```html demo
<div style="display:flex; gap:8px;">
  <div style="flex:1; background:tomato; color:white; padding:12px;">tomato</div>
  <div style="flex:1; background:papayawhip; color:#1e293b; padding:12px;">papayawhip</div>
</div>
```

> **보이는 것** — 같은 너비의 두 칸이 나란히 놓이고, 왼쪽은 빨강 계열 바탕에 흰 글자, 오른쪽은 매우 옅은 바탕에 어두운 글자다 (Chrome 159 · Firefox 162 에서 확인 — 너비 400px 인 상자에서 두 칸이 196px 씩이다).

## 문법 — 형태와 규칙

```css
/* 이름 색상은 색이 들어가는 어느 자리에나 쓴다 */
.a { color: tomato; }
.b { background: cornflowerblue; }
.c { border: 2px solid slateblue; }

/* 프로덕션 쪽 방식: 이름(또는 다른 표기)을 변수 한 곳에 두고 가져다 쓴다 */
:root { --color-accent: coral; }
.button { background: var(--color-accent); }
```

- 문법은 `<color-name>` — 따옴표 없이 이름 키워드 하나를 쓴다(원본의 표기다. CSS Color Level 4 는 이 자리를 `<named-color>` 라고 부른다).
- CSS 에는 148개의 미리 정의된 이름이 있다(원본 설명 — CSS Color Level 4 의 이름 표를 세어도 148개이고, Chrome 159 · Firefox 162 가 148개를 모두 표의 값대로 받는다).
- 예: `red` · `blue` · `tomato` · `cornflowerblue` · `mediumseagreen` · `slateblue` · `coral` · `papayawhip`.
- 이름 하나는 고정된 색 하나다 — 이름으로 「조금 더 밝게」를 줄 수는 없다.
- 목록에 없는 단어는 색 값이 아니다.
- 이름은 CSS 변수(디자인 토큰)의 값으로도 넣을 수 있다.

> **디자인 토큰** — 색 · 간격 같은 디자인 값에 이름을 붙여 한 곳에서 관리하는 것. CSS 에서는 주로 사용자 정의 속성(변수)으로 둔다.\
> 예: `--color-accent: coral;` 을 정의하고 `var(--color-accent)` 로 쓴다.

## 어디서 틀리나

### 1. 프로덕션 코드 곳곳에 이름을 직접 흩뿌린다

원본 팁: 이름 색상은 프로토타이핑이나 학습용으로 편리하지만, 프로덕션에서는 디자인 토큰(변수)을 쓰는 편이 유지보수에 유리하다.
`tomato` 를 스무 군데에 적어 두면, 브랜드 색을 바꿀 때 스무 군데를 고쳐야 한다.
변수 한 곳에 두면 한 줄만 바꾸면 된다.
또 `tomato` 라는 이름은 「무슨 색인가」만 말하고 「무엇에 쓰는 색인가」(강조색 · 경고색)는 말하지 않는다.

### 2. 옅은 이름 색 위에 흰 글자를 얹는다

`papayawhip` 처럼 매우 옅은 색에 흰 글자를 쓰면 글자가 배경에 묻힌다.
예제는 그 칸에만 `.dark` 를 붙여 어두운 글자로 바꾸고 그림자를 없앤다.
이름만 보고는 밝기를 짐작하기 어렵다 — 실제로 칠해 보고 글자 대비를 확인해야 한다.
WCAG 의 식으로 흰 글자와의 대비를 계산하면 `papayawhip` 1.13, `coral` 2.50, `mediumseagreen` 2.67, `tomato` 2.95, `cornflowerblue` 2.97, `slateblue` 5.31 이다 — WCAG 가 보통 크기의 글자에 요구하는 4.5 를 넘는 것은 `slateblue` 뿐이다.
예제의 어두운 글자색 `#1e293b` 로 계산하면 반대로 `slateblue`(2.76)만 4.5 에 못 미친다 — 예제의 다섯 칸이 흰 글자인 것은 대비의 기준을 맞춘 결과가 아니다.

### 3. 목록에 없는 이름을 지어낸다

이름 색상은 미리 정의된 목록에서만 고른다.
`banana` 처럼 그럴듯한 단어라도 목록에 없으면 색이 되지 않는다.

### 4. 이름 하나로 미세한 색을 맞추려 한다

이름 하나는 고정된 색 하나다.
「`coral` 보다 살짝 어둡게」가 필요하면 다른 이름을 찾거나 다른 색 표기로 바꿔야 한다.
이름을 재료로 섞는 `color-mix(in srgb, coral, black 10%)` 도 그런 표기의 하나다(Chrome 159 · Firefox 162 에서 계산값이 `color(srgb 0.9 0.448235 0.282353)` — `coral` 의 세 값에 0.9 를 곱한 색이다).

### 5. `.dark` 를 `.swatch` 없이 쓴다

예제의 규칙은 `.swatch.dark` — 두 클래스를 모두 가진 요소만 고른다.
`class="dark"` 만 붙이면 이 규칙에 걸리지 않는다.

## 구현 세부사항 대 언어 보장

| 이 문서의 서술 | 누가 보장하나 |
|---|---|
| 미리 정의된 이름은 148개다 | CSS 명세 — CSS Color Level 4 의 이름 표에 148개가 있다. 같은 색을 가리키는 이름 아홉 쌍(철자만 다른 `gray` · `grey` 꼴 일곱 쌍과 `aqua` · `cyan`, `fuchsia` · `magenta`)을 하나로 세면 서로 다른 색은 139개다 |
| 이름 하나는 정해진 색 하나에 대응한다 | CSS 명세(색 관련 모듈)가 정한다 |
| 인라인 스타일과 더 구체적인 선택자가 이긴다 | CSS 명세의 캐스케이드 규칙이 정한다 |
| `papayawhip` 은 매우 옅게 보인다 | 색 값 자체는 명세가 정하지만, 눈에 보이는 밝기는 화면 · 색 설정에 따라 다를 수 있다 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓸 것 | 쓰지 말 것 |
|---|---|---|
| 레이아웃을 빠르게 확인하는 시제품 | 이름 색상 (`tomato` · `coral`) | 색 코드를 하나하나 고르느라 시간 쓰기 |
| CSS 를 배우며 예제 만들기 | 이름 색상 — 읽기 쉽다 | — |
| 실제 서비스의 브랜드 · 상태 색 | 디자인 토큰(변수) | 이름을 곳곳에 직접 적기 |
| 디자이너가 준 정확한 색 맞추기 | 다른 색 표기를 담은 변수 | 비슷해 보이는 이름으로 때우기 |
| 옅은 배경 위 글자 | 어두운 글자색으로 덮어쓰기 (`.dark`) | 모든 칸에 흰 글자 고정 |

## 핵심 문장

1. **이름 색상은 CSS 가 미리 정의한 색 키워드다** — 이름 하나가 정해진 색 하나로 바뀐다.
2. **목록 밖의 이름은 색이 아니다** — 이름은 지어내는 것이 아니라 고르는 것이다.
3. **배경 밝기에 따라 글자색을 덮어쓴다** — 예제는 옅은 `papayawhip` 칸에만 `.swatch.dark` 를 건다.
4. **프로토타입에는 이름, 프로덕션에는 토큰** — 값을 한 곳에 모아야 고치기 쉽다.

## 관련 자료

- `hex` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- `rgb-rgba` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- `currentcolor` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- 원본: study-site 항목 데이터 `data/css/units-values.json` 의 `named-colors`

## 용어 풀이

- **이름 색상(named color)** — CSS 가 미리 이름을 붙여 둔 색 키워드.
- **`<color-name>`** — 이름 색상이 들어가는 자리를 가리키는 문법 표기.
- **프로토타이핑** — 완성 전에 빠르게 만들어 모양과 흐름을 확인하는 일.
- **프로덕션** — 실제 사용자가 쓰는 서비스 환경.
- **디자인 토큰** — 디자인 값에 이름을 붙여 한 곳에서 관리하는 것.
- **CSS 변수(사용자 정의 속성)** — `--이름: 값;` 으로 정의하고 `var(--이름)` 으로 쓰는 값.
- **인라인 스타일** — 요소의 `style` 속성에 직접 쓴 CSS.
- **명시도(specificity)** — 부딪치는 규칙 중 어느 쪽이 이길지 정하는 선택자의 구체적인 정도.
- **스와치(swatch)** — 색 하나를 보여 주는 견본 칸.
- **`flex: 1`** — flex 아이템이 남는 공간을 다른 아이템과 같은 비율로 나눠 갖게 하는 값.
- **`gap`** — flex 아이템 사이에만 두는 간격.
- **`:last-child`** — 부모의 마지막 자식인 요소를 고르는 의사 클래스.

## 더 들어가면

- 예제에 나온 이름의 16진수 값은 이렇다: `tomato` = `#ff6347`, `cornflowerblue` = `#6495ed`, `mediumseagreen` = `#3cb371`, `slateblue` = `#6a5acd`, `coral` = `#ff7f50`, `papayawhip` = `#ffefd5` (CSS Color Level 4 의 이름 표 — Chrome 159 · Firefox 162 의 계산값도 같다).
- 이름 색상은 대소문자를 가리지 않는다 — `Tomato` 와 `tomato` 는 같은 색이다 (CSS Color Level 4 가 이 키워드들이 ASCII 대소문자를 가리지 않는다고 적는다 — Chrome 159 · Firefox 162 에서 `Tomato` · `TOMATO` 의 계산값이 모두 `rgb(255, 99, 71)` 이다).
- 목록에 없는 이름을 쓰면 브라우저는 그 선언을 무효로 보고 버린다 — 앞서 적용된 값이 그대로 남는다 (Chrome 159 · Firefox 162 에서 확인 — `background-color: gray; background-color: banana;` 의 계산값이 `gray` 의 `rgb(128, 128, 128)` 이다. 따옴표를 두른 `"tomato"` 도 색이 아니다).
- `gray` 와 `grey` 처럼 철자만 다른 같은 색이 일곱 쌍(`gray` · `darkgray` · `dimgray` · `lightgray` · `slategray` · `darkslategray` · `lightslategray` 와 그 `grey` 꼴) 있고, `aqua` 와 `cyan`, `fuchsia` 와 `magenta` 도 같은 색이다. 그래서 이름은 148개, 서로 다른 색은 139개다(CSS Color Level 4 의 이름 표를 센 값).
- `transparent` · `currentColor` 도 색 키워드지만 148개 이름 목록에는 들지 않는다 — CSS Color Level 4 의 문법이 `<named-color>` 와 나란히 `transparent` · `currentColor` 를 따로 적는다.
- `rebeccapurple`(`#663399`)은 나중에 목록에 추가된 이름이다 — CSS Color Level 4 가 Level 3 에서 바뀐 것으로 「이름 색상 rebeccapurple 의 추가」를 든다.
- CSS Color Level 4 는 이 이름들을 좋아서가 아니라 수십 년 널리 쓰여 왔기 때문에 표준에 둔다고 적는다. 이름끼리도 맞지 않아(`darkgray` `#a9a9a9` 가 `gray` `#808080` 보다 밝다) 쓰기를 권하지 않는다고 한다.
- `flex: 1` 인 칸도 안의 낱말보다 좁아지지는 못한다. 견본판이 좁아지면 `mediumseagreen` 처럼 이름이 긴 칸이 더 넓게 남아 한 줄의 칸 너비가 달라진다(Chrome 159 · Firefox 162 — 정답 코드의 첫 줄이 너비 568px 일 때는 세 칸이 184px 씩, 298px 일 때는 69 · 126 · 143px 로 줄 밖으로 넘친다. 글꼴은 DejaVu Sans).
