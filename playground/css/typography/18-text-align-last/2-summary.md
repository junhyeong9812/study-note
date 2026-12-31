# css/typography/18 — text-align-last — 정리 (힌트)

> 출처 — study-site 항목 `css/text-align-last`(항목 데이터 `data/css/typography.json`) · 정답 코드 study-practice `css/typography/reference/text-align-last.html`\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).\
> 실행 — 실행하지 않음 — 브라우저 화면에서 결과를 보는 예제다 — 글로 옮길 출력이 없다.

## 한눈에 — 쉽게 말하면

**`text-align-last` 는 「책장 마지막 칸만 따로 정리하는 규칙」이다.**
책장의 꽉 찬 칸은 책을 양 끝 벽에 딱 맞게 벌려 꽂는다.
마지막 칸은 책이 모자라 벌려 꽂으면 휑하다.
그래서 마지막 칸만은 왼쪽에 몰아 둘지, 가운데에 둘지, 오른쪽에 둘지 따로 정한다.
문단의 줄도 똑같은 구조다.

| 비유 | 실체 |
|---|---|
| 책장 | 블록 요소(문단) |
| 꽉 찬 칸 | 마지막이 아닌 줄 |
| 마지막 칸 | 문단의 마지막 줄, 또는 강제 줄바꿈 바로 앞 줄 |
| 꽉 찬 칸을 꽂는 규칙 | `text-align` |
| 마지막 칸을 꽂는 규칙 | `text-align-last` |

```text
┌──────────────────────────┐
│이것은  양쪽  정렬된  긴  │  ← text-align: justify
│문단  텍스트입니다.  마지 │  ← text-align: justify
│     막 줄입니다.         │  ← text-align-last: center
└──────────────────────────┘
```

## 이 주제가 답하려는 질문

1. 블록의 「마지막 줄」은 어떤 줄이고, 그 줄만 정렬을 따로 줄 수 있나?
2. 아무것도 주지 않으면(`auto`) 마지막 줄은 어떻게 놓이나?
3. 강제 줄바꿈이 끼면 어느 줄이 「마지막 줄」 대접을 받나?
4. 일곱 값은 각각 무엇을 기준으로 줄을 놓나?

## 동작 방식

### (1) 마지막 줄만 따로 정렬한다

**언제 쓰나** — 본문은 `text-align: justify` 로 양쪽을 맞추고, 끝줄만 가운데나 오른쪽에 두고 싶을 때 쓴다.

```text
입력 코드                         무엇이 일어나나                    결과
text-align: justify;        →  마지막이 아닌 줄은 양 끝에 맞춤    줄 1·2: 양쪽 정렬
text-align-last: center;    →  마지막 줄만 이 규칙으로 놓음       줄 3 : 가운데
```

- 브라우저가 문단을 폭에 맞춰 여러 줄로 나눈다.
- 마지막이 아닌 줄은 `text-align` 규칙을 따른다.
- 마지막 줄은 `text-align-last` 규칙을 따른다.

```html demo
<p style="text-align: justify; text-align-last: center; max-width: 300px; background: #e2e8f0; padding: 12px;">이것은 양쪽 정렬된 긴 문단 텍스트입니다. 마지막 줄의 정렬 방식을 별도로 지정할 수 있습니다. 충분히 긴 텍스트가 필요합니다.</p>
```

> **보이는 것** — 위쪽 줄들은 양 끝이 상자 가장자리에 맞고, 마지막 줄만 가운데에 놓인다. (Chrome 159 · Firefox 162 에서 확인 — 세 줄로 나뉘어 위 두 줄은 양 끝에 빈자리가 없고, 마지막 줄은 양쪽에 같은 빈자리가 남는다)

> **양쪽 정렬(justify)** — 줄 안의 간격을 늘려 줄의 왼쪽 끝과 오른쪽 끝을 모두 상자 가장자리에 맞추는 정렬. 한글과 띄어쓰기로 된 줄에서 Chrome 159 · Firefox 162 는 띄어쓰기 자리만 늘린다.\
> 예: 신문 기사 단의 양 끝이 반듯한 것.

### (2) `auto` 는 `text-align` 을 따른다 — 단, `justify` 면 `start`

**언제 쓰나** — 아무것도 주지 않을 때의 기본 동작이다.

```text
text-align 값      text-align-last: auto 일 때 마지막 줄
left           →   left
center         →   center
right          →   right
justify        →   start   ← 예외
```

- 기본값은 `auto` 다.
- `auto` 는 마지막 줄에도 `text-align` 값을 그대로 쓴다.
- 다만 `text-align` 이 `justify` 이면 마지막 줄은 `start` 로 놓인다.
- 그래서 `justify` 만 준 문단의 마지막 줄은 양쪽으로 벌어지지 않고 쓰기 방향의 시작 쪽에 붙는다.

### (3) 강제 줄바꿈 직전 줄도 「마지막 줄」이다

**언제 쓰나** — 문단 안에 `<br>` 같은 강제 줄바꿈이 있을 때 이 규칙이 작동한다.

```text
<p>…긴 글…<br>…긴 글…</p>

줄 1  ─ 일반 줄          → text-align
줄 2  ─ <br> 바로 앞 줄  → text-align-last
줄 3  ─ 일반 줄          → text-align
줄 4  ─ 문단 끝 줄       → text-align-last
```

- 강제 줄바꿈은 그 자리에서 줄을 끊는다.
- 끊기기 직전의 줄은 마지막 줄과 같은 대접을 받는다.
- 그래서 `<br>` 이 하나 있는 문단에는 `text-align-last` 가 적용되는 줄이 둘 생긴다.

> **강제 줄바꿈** — 폭이 남아도 그 자리에서 줄을 끊으라는 지시.\
> 예: HTML 의 `<br>`.

### (4) 줄이 하나뿐이면 그 줄이 곧 마지막 줄이다

**언제 쓰나** — 짧은 제목이나 한 줄 문단에 두 속성이 함께 걸려 있을 때 생각할 경우다.

```text
<p>짧은 한 줄</p>   →  줄 1 = 첫 줄이자 마지막 줄  →  text-align-last 규칙을 따름
```

- 줄이 하나면 「마지막이 아닌 줄」이 없다.
- 그 한 줄은 `text-align-last` 로 놓인다.
- 이때 `text-align` 은 눈에 보이는 효과가 없다.

### (5) `start` · `end` 는 쓰기 방향을, `left` · `right` 는 화면을 기준으로 한다

**언제 쓰나** — 왼쪽에서 오른쪽으로 쓰는 글과 그 반대 방향의 글을 함께 다룰 때 고른다.

```text
쓰기 방향          start     end
왼→오 (한국어)     왼쪽      오른쪽
오→왼             오른쪽    왼쪽
left / right 는 방향과 상관없이 언제나 화면의 왼쪽 / 오른쪽
```

- `start` 는 글이 시작되는 쪽이다.
- `end` 는 글이 끝나는 쪽이다.
- 한국어처럼 왼쪽에서 오른쪽으로 쓰는 글에서는 `start` 와 `left` 가 같은 자리다.
- 쓰기 방향이 바뀌면 `start` 는 따라 바뀌고 `left` 는 바뀌지 않는다.

> **쓰기 방향** — 한 줄 안에서 글자가 나아가는 방향.\
> 예: 한국어는 왼쪽에서 오른쪽, 아랍어는 오른쪽에서 왼쪽.

## 문법 — 형태와 규칙

```css
.text {
  text-align: justify;       /* 마지막이 아닌 줄 */
  text-align-last: center;   /* 마지막 줄, 강제 줄바꿈 직전 줄 */
  max-width: 300px;          /* 폭을 좁혀 여러 줄을 만든다 */
}
```

```text
text-align-last: auto | start | end | left | right | center | justify
```

| 값 | 마지막 줄의 놓임 |
|---|---|
| `auto` | `text-align` 값을 따름 (`justify` 인 경우 `start`) |
| `start` | 쓰기 방향의 시작 쪽 |
| `end` | 쓰기 방향의 끝 쪽 |
| `left` | 왼쪽 |
| `right` | 오른쪽 |
| `center` | 가운데 |
| `justify` | 양쪽 정렬 — 마지막 줄도 양 끝에 맞춤 |

- 블록 요소에 준다.
- 기본값은 `auto` 다.
- **상속된다** — 부모에 주면 그 안의 문단들이 물려받는다.
- **애니메이션되지 않는다** — 값과 값 사이에 중간 단계가 없어, 바뀔 때는 한 번에 바뀐다(명세의 표기로는 animation type 이 `discrete`).
- 여러 줄이 생겨야 차이가 보인다 — 예제가 `max-width` 로 폭을 좁히는 까닭이다.

> **상속** — 부모 요소에 준 값을 자식 요소가 따로 지정하지 않으면 그대로 물려받는 것.\
> 예: `body` 에 준 글자색이 안쪽 문단에도 들어가는 것.

## 어디서 틀리나

### 1. `justify` 만 주고 마지막 줄도 맞춰질 거라 기대한다

`text-align: justify` 만 주면 마지막 줄은 `auto` 규칙에 따라 `start` 로 놓인다.
마지막 줄을 따로 놓고 싶다면 `text-align-last` 를 직접 준다.
원본 팁 — `text-align: justify` 와 함께 써서 마지막 줄만 가운데나 오른쪽에 둘 수 있다.

### 2. 마지막 줄이 하나뿐이라고 생각한다

`<br>` 이 있으면 그 직전 줄도 마지막 줄 대접을 받는다.
`text-align-last: center` 를 준 문단에 `<br>` 을 넣으면 `<br>` 앞 줄도 가운데에 놓인다.

### 3. 한 줄짜리 요소에서 `text-align` 이 안 먹는다고 헷갈린다

줄이 하나면 그 줄이 마지막 줄이다.
`text-align-last` 가 따로 지정되어 있으면 그 값이 이긴다.

### 4. 짧은 마지막 줄에 `justify` 를 준다

`text-align-last: justify` 는 마지막 줄도 양 끝에 맞춘다.
마지막 줄이 짧은 낱말 두셋뿐이면 그 낱말들이 양 끝으로 갈라져 사이가 크게 벌어진다 — 폭 `300px` 문단의 마지막 줄이 「끝 줄」이면 띄어쓰기 자리 하나가 `270px` 로 벌어진다(Chrome 159 · Firefox 162 에서 확인).
마지막 줄이 띄어쓰기 없는 낱말 하나(「끝이다」)면 두 브라우저에서는 벌어지지 않고 시작 쪽에 붙는다 — 한글로 된 줄에서는 띄어쓰기 자리만 벌리는데 벌릴 자리가 없기 때문이다.

### 5. 폭이 넓어 한 줄로 끝나는 예제로 시험한다

글이 한 줄에 다 들어가면 「마지막이 아닌 줄」이 없어 `text-align` 과의 차이가 보이지 않는다.
폭을 좁히거나 글을 길게 해서 여러 줄을 만든다.

### 6. `transition` 으로 정렬이 미끄러지게 하려 한다

이 속성은 애니메이션되지 않는다.
값을 바꾸면 줄이 새 자리로 한 번에 옮겨진다.
Chrome 159 · Firefox 162 에서 `transition` 을 건 문단에 마우스를 올리면 전환이 시작되지 않고 마지막 줄이 곧바로 새 자리에 놓인다.

## 구현 세부사항 대 언어 보장

| 이 문서의 서술 | 누가 보장하나 |
|---|---|
| 기본값 `auto`, 상속됨, 애니메이션 안 됨 | CSS Text Level 3 초안의 속성 정의 — Initial `auto` · Inherited yes · Animation type `discrete`(사이 값이 없다) |
| `auto` 는 `text-align` 을 따르고 `justify` 면 `start` | CSS 속성 정의 (원본 재료) |
| 강제 줄바꿈 직전 줄도 대상 | CSS 속성 정의 (원본 재료) |
| 양쪽 정렬 때 글자 사이 간격을 어떻게 나누나(한글 음절 사이를 벌리나, 띄어쓰기만 벌리나) | 브라우저 구현 — CSS Text Level 3 초안은 `text-justify: auto` 일 때의 방식을 브라우저에 맡긴다. Chrome 159 · Firefox 162 는 한글과 띄어쓰기로 된 줄에서 띄어쓰기 자리만 벌린다(잰 문단에서 음절의 폭은 `14.7px` 그대로, 띄어쓰기는 `4.5px` 에서 `5.1px` 로). 한자가 섞이면 둘이 갈린다 — 「끝漢字다」 한 낱말뿐인 줄에 `text-align-last: justify` 를 주면 Chrome 159 는 한자 옆을 벌려 양 끝에 맞추고, Firefox 162 는 벌리지 않는다 |
| 어느 브라우저가 이 속성을 지원하나 | 브라우저 구현 — Chrome 47 · Firefox 49 · Safari 16 부터(MDN 호환 자료) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓸 것 | 쓰지 말 것 |
|---|---|---|
| 양쪽 정렬 본문의 끝줄만 가운데 | `text-align: justify` + `text-align-last: center` | `text-align: center` (모든 줄이 가운데로 감) |
| 양쪽 정렬 본문의 끝줄을 오른쪽에 | `text-align-last: right` 또는 `end` | 끝줄만 따로 감싼 `<span>` 에 정렬 주기 |
| 여러 쓰기 방향을 함께 다루는 글 | `start` · `end` | `left` · `right` |
| 마지막 줄이 아주 짧을 수 있는 문단 | `auto` · `start` · `center` | `justify` |
| 정렬을 부드럽게 바꾸는 효과 | (다른 기법) | `text-align-last` 에 `transition` |

## 핵심 문장

1. **`text-align-last` 는 마지막 줄과 강제 줄바꿈 직전 줄만 놓는다** — 나머지 줄은 `text-align` 이 놓는다.
2. **기본값 `auto` 는 `text-align` 을 따르되 `justify` 면 `start`** — 그래서 양쪽 정렬 문단의 끝줄은 시작 쪽에 붙는다.
3. **`justify` 와 짝지어 끝줄만 가운데·오른쪽에 둘 수 있다** — 원본이 꼽는 대표 쓰임이다.
4. **`start` · `end` 는 쓰기 방향을, `left` · `right` 는 화면을 기준으로 한다.**
5. **상속되고, 애니메이션되지 않는다.**

## 관련 자료

- `text-align` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- `text-justify` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- 원본: study-site 항목 데이터 `data/css/typography.json` 의 `text-align-last`

## 용어 풀이

- **블록 요소** — 한 줄을 통째로 차지하며 위아래로 쌓이는 상자. 예: `<p>`.
- **마지막 줄** — 블록 안 글의 맨 끝 줄. 줄이 하나면 그 줄.
- **강제 줄바꿈** — 폭이 남아도 그 자리에서 줄을 끊는 지시. 예: `<br>`.
- **양쪽 정렬(justify)** — 줄 안의 간격을 늘려 줄의 양 끝을 상자 가장자리에 맞추는 정렬.
- **쓰기 방향** — 한 줄 안에서 글자가 나아가는 방향.
- **`start` / `end`** — 쓰기 방향의 시작 쪽 / 끝 쪽.
- **상속** — 자식이 따로 지정하지 않으면 부모의 값을 물려받는 것.
- **애니메이션 가능** — 두 값 사이를 중간 단계로 부드럽게 옮겨 갈 수 있는 성질.

## 더 들어가면

- 쓰기 방향은 `direction` 속성(`ltr` · `rtl`)이나 HTML 의 `dir` 속성으로 정한다 — `dir="rtl"` 을 준 문단과 `direction: rtl` 을 준 문단 모두 `text-align-last: start` 인 줄이 오른쪽에 놓이고, `left` 인 줄은 왼쪽에 놓인다(Chrome 159 · Firefox 162 에서 확인).
- 양쪽 정렬에서 간격을 어디에 나누는지는 `text-justify` 속성(`auto` · `none` · `inter-word` · `inter-character`)으로 조절한다 — CSS Text Level 3 초안에 있고, Firefox 55 · Chrome 145 부터 지원하며 Safari 는 지원하지 않는다(MDN 호환 자료). `inter-character` 를 주면 Chrome 159 · Firefox 162 는 한글 음절 사이도 벌린다.
- 세로쓰기(`writing-mode: vertical-rl`)에서는 `start` 가 위쪽, `end` 가 아래쪽이 된다(Chrome 159 · Firefox 162 에서 확인).
- Firefox 는 12 부터 48 까지 접두사가 붙은 `-moz-text-align-last` 로만 지원했고, 49 에서 접두사 없는 이름을 받았다(접두사 이름은 53 에서 뺐다). Internet Explorer 는 `text-align` 이 `justify` 일 때에만 이 속성이 동작했다(MDN 호환 자료).
- 명세(CSS Text Level 3 초안)의 문법에는 여덟째 값 `match-parent` 도 있다 — Safari 16 부터만 받고, Chrome 159 · Firefox 162 는 받지 않는다(MDN 호환 자료 · `CSS.supports` 로 확인).
- 같은 초안은 `text-align` 을 단축 속성으로 정하고, `text-align` 을 적으면 `text-align-last` 가 `auto` 로 되돌아간다고 적는다. Chrome 159 · Firefox 162 는 그렇게 하지 않는다 — `text-align-last: center` 뒤에 `text-align: justify` 를 적어도 `text-align-last` 의 계산값은 `center` 로 남는다. 순서에 기대지 않으려면 `text-align` 을 먼저, `text-align-last` 를 뒤에 적는다.
- `transition-behavior: allow-discrete`(Chrome 117 · Firefox 129 · Safari 17.4 부터)를 함께 주면 전환이 시작되고, 진행이 절반에 이를 때 값이 한 번에 바뀐다. 진행의 절반은 시간의 절반과 다를 수 있다 — 1초 전환에서 `linear` 면 0.5초쯤, 기본 속도 곡선 `ease` 면 0.3초쯤에 바뀐다. `@keyframes` 애니메이션에서도 같다(Chrome 159 · Firefox 162 에서 확인).
