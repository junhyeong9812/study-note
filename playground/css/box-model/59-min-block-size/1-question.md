# css/box-model/59 — min-block-size — 질문

> 맨기억으로 먼저 답한다. 막히면 [2-summary.md](2-summary.md), 그래도 막히면 [3-answer.md](3-answer.md).\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 질문

1. 짧은 글에 최소 크기와 안쪽 여백을 함께 주면 (예측)

```css
/* 질문용 발췌 — box-sizing 은 기본값, 가로 쓰기 */
.box { min-block-size: 100px; padding: 16px; }
/* .box 안에는 글 한 줄뿐이다 */
```

- 이 박스의 테두리까지의 세로 크기는 몇 px 로 잡히는가?

2. 최소 크기를 훌쩍 넘는 긴 글을 넣으면 (예측)

```css
/* 질문용 발췌 — 가로 쓰기, 안에 글 20줄 */
.box { min-block-size: 100px; }
```

- 글 20줄이 100px 보다 길 때 박스의 세로 크기는 어떻게 되는가?

3. `min-height` 가 있는데 논리적 이름을 따로 두는 까닭 (왜)

- 같은 일을 하는 `min-height` 가 있는데 왜 `min-block-size` 라는 속성이 따로 필요한가?

4. 세로 쓰기에서 막는 방향 (경계)

```css
/* 질문용 발췌 */
.box { writing-mode: vertical-rl; min-block-size: 200px; }
```

- 이 박스에서 200px 의 바닥이 걸리는 쪽은 높이인가 너비인가?

5. 부모에만 준 최소 크기 (경계)

- 부모 요소에만 `min-block-size: 100px` 을 주면 자식 요소의 `min-block-size` 는 어떤 값을 쓰는가?

6. 원본 예제에서 글자가 세로 가운데에 오는 까닭 (연결)

- 원본 예제의 박스에서 `display: flex` 와 `align-items: center` 는 최소 크기로 생긴 빈 공간과 어떻게 이어지는가?

7. 원본 재료의 기본값 (왜)

- 원본 재료에 적힌 기본값을 그대로 믿기 어려운 까닭은 무엇인가?

8. 고정 크기 · 상한과의 차이 (연결)

- 박스 크기를 딱 고정하거나 위쪽 한도를 두려 할 때 `min-block-size` 대신 무엇을 써야 하는가?

## 실습

### 실습 1. 최소 블록 크기를 가진 파란 박스 만들기

**만들 것** — 글 한 줄짜리 박스가 블록 방향으로 일정 크기 아래로 줄지 않고, 그 안에서 글자가 세로 가운데에 놓이게 한다.

**요구 조건**

1. `box` 클래스를 가진 `div` 하나에 글 `min-block-size` 를 넣는다.
2. 논리적 속성으로 박스의 블록 방향 최소 크기를 100px 로 정한다.
3. 박스를 flex 컨테이너로 만든다.
4. 교차축 정렬로 글자를 박스의 세로 가운데에 놓는다.

**시작 코드**

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>min-block-size 연습</title>
<style>
.box {
  /* TODO: 블록 방향 최소 크기를 논리적 속성으로 정한다 */
  background: #3b82f6;
  padding: 16px;
  color: white;
  border-radius: 4px;
  /* TODO: flex 컨테이너로 만든다 */
  /* TODO: 교차축 가운데 정렬 */
}
</style>
</head>
<body>
<!-- TODO: box 클래스를 가진 div 에 글 min-block-size 를 넣는다 -->
</body>
</html>
```

**확인 방법** — 파일을 브라우저로 열어 박스가 글 한 줄보다 훨씬 높은지, 글자가 박스 세로 가운데에 있는지 본다. 개발자 도구에서 `min-block-size` 를 지워 박스가 글 높이로 줄어드는지도 본다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
