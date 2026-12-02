# python/python-web/12 — Jinja2 템플릿 엔진 — 질문

> 맨기억으로 먼저 답한다. 막히면 [2-summary.md](2-summary.md), 그래도 막히면 [3-answer.md](3-answer.md).\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 퀴즈

### 1. 상품 셋을 `for` 로 돌리면 (예측)

```python
# 질문용 발췌
tpl = Template("""
{%- for item in items %}
  {{ loop.index }}. {{ item.name }} - {{ item.price }}원
  {%- if loop.first %} (첫 번째!){% endif %}
  {%- if loop.last %} (마지막!){% endif %}
{%- endfor %}
총 {{ items | length }}개 상품
""")
print(tpl.render(items=[{'name': '노트북', 'price': 1200000},
                        {'name': '마우스', 'price': 35000},
                        {'name': '키보드', 'price': 89000}]))
```

- 각 줄 앞 번호는 무엇이고, `(첫 번째!)` 와 `(마지막!)` 은 어느 상품 줄에 붙나?
- 마지막 줄의 개수는 얼마로 찍히나?

### 2. 변수 표현식 다섯 줄을 렌더하면 (예측)

```python
# 질문용 발췌
tpl = Template("""
변수: {{ user.name }}
리스트: {{ items[0] }}
기본값: {{ missing | default('없음') }}
삼항: {{ '성인' if age >= 18 else '미성년' }}
""")
print(tpl.render(user={'name': 'Alice'}, items=['사과', '바나나'], age=25))
```

- 네 줄의 콜론 뒤에는 각각 무엇이 들어가나?

### 3. `autoescape=True` 에서 세 값을 찍으면 (예측)

```python
# 질문용 발췌
tpl = Template("""
A: {{ user_input }}
B: {{ safe_html | safe }}
C: {{ raw_html | e }}
""", autoescape=True)
print(tpl.render(user_input='<script>alert("XSS")</script>',
                 safe_html='<strong>굵은 글씨</strong>',
                 raw_html='<em>이탤릭</em>'))
```

- A · B · C 중 꺾쇠(`<` `>`)가 그대로 남는 줄은 어느 것이고, 나머지는 어떻게 바뀌나?

### 4. 자동 이스케이프를 켜 두어야 하는 까닭 (왜)

- 사용자 입력을 HTML 에 찍을 때 자동 이스케이프가 꺼져 있으면 무엇이 위험한가?
- 그렇다면 `| safe` 를 사용자 입력에 붙이면 왜 안 되나?

### 5. 폼 필드를 매크로로 뽑는 까닭 (왜)

- 입력 필드 HTML 을 세 번 복사하는 대신 매크로 하나를 세 번 부르면 무엇이 나아지나?

### 6. 부모 블록이 비어 있을 때의 `super()` (경계)

- 원본 자식 템플릿의 `content` 블록 끝에 있는 `{{ super() }}` 는 실제로 무엇을 더하나?
- `super()` 가 눈에 보이는 내용을 더하려면 부모 블록이 어떤 상태여야 하나?

### 7. 단독 `Template` 과 `extends` · 커스텀 필터 (경계)

- `Template("{% extends 'base.html' %}...")` 처럼 로더 없는 문자열 템플릿에서 상속은 왜 동작하지 않나?
- `env.filters['currency']` 로 등록한 필터를 단독 `Template(...)` 안에서 `| currency` 로 쓸 수 있나?

### 8. 필터 체인을 파이썬 함수 호출로 읽기 (연결)

- `{{ nums | sort | join(', ') }}` 를 「첫 인자로 값을 받는 함수」의 호출 순서로 풀어 말하면 어떻게 되나?

### 9. `loop.index` · `loop.index0` 와 파이썬 `enumerate` (연결)

- 파이썬의 `enumerate` 로 같은 번호를 만들려면 `loop.index` 와 `loop.index0` 는 각각 어떤 호출에 대응하나?

## 실습

### 실습 1. Jinja2 기능 여덟 가지를 한 파일에서 써 보기

**만들 것** — 기본 렌더링부터 자동 이스케이프까지, Jinja2 의 여덟 가지 기능을 차례로 써 보는 파이썬 스크립트 하나.

**준비물** — `pip install Jinja2` 로 Jinja2 를 설치한다. 시작 코드의 `from jinja2 import ... Markup` 줄은 Jinja2 3.1.0 이후에서는 실패한다(`jinja2.Markup` 이 빠졌다 — 3.1.2 에서 확인) — `Markup` 을 `from markupsafe import Markup` 으로 가져온다. 상속 예제는 문자열로 적기만 하고 렌더하지 않는다.

**요구 조건**

1. 1단계 기본 — `Template` 으로 `name` 빈칸이 있는 인사말 템플릿을 만들고 `name='World'` 로 렌더한 문자열을 찍는다.
2. 1단계 환경 — `Environment` 를 `templates` 폴더 로더, html 확장자 자동 이스케이프, 블록 태그 뒤 빈 줄 제거, 블록 태그 앞 공백 제거로 만든다.
3. 2단계 변수 — 한 템플릿에서 점 접근(`user` 의 이름), 대괄호 키 접근(`config` 의 `debug`), 인덱스(`items` 첫 원소), 없는 이름에 기본값 `'없음'`, 나이 18 이상이면 `'성인'` 아니면 `'미성년'` 인 조건 표현식을 찍는다.
4. 3단계 반복 — 렌더되지 않는 주석을 하나 두고, 상품 목록을 돌며 1부터 센 번호 · 이름 · 가격을 찍되 첫 상품에 `(첫 번째!)`, 마지막 상품에 `(마지막!)` 을 같은 줄에 붙인다. 이어서 상품 개수를 찍는다.
5. 3단계 조건 — `user.role` 이 `admin` · `editor` · 그 밖일 때 각각 다른 메뉴 문구를 찍는다.
6. 4단계 필터 — 대문자 · 소문자 · 타이틀 · 길이 · 첫째 · 마지막 · 정렬 후 쉼표로 잇기 · 역순 목록 · 중복 제거 목록 · 합계 · 20자로 자르기 · 줄바꿈을 `<br>` 로 바꾸기 · URL 인코딩을 한 템플릿에서 찍는다.
7. 5단계 커스텀 필터 — 값과 기호(기본 `₩`)를 받아 천 단위 쉼표 · 소수점 없는 금액 문자열을 돌려주는 `format_currency`, 지금과의 차이를 날 → 시간 → 분 순서로 따져 「N일 전 · N시간 전 · N분 전」을 돌려주는 `timeago` 를 만들고, `env` 에 `currency` · `timeago` 이름으로 등록한다.
8. 6단계 매크로 — 이름 · 라벨 · 타입(기본 text) · 값(기본 빈 문자열) · 필수 여부(기본 거짓)를 받는 `input_field` 매크로를 만든다. 필수면 라벨 뒤에 ` *` 를, input 에 `required` 속성을 붙인다. username(필수) · email(email 타입, 필수) · website(url 타입) 세 번 부른다.
9. 7단계 상속 — 부모 문자열에 `title`(기본 「기본 제목」) · `extra_css` · `nav`(기본 「기본 네비게이션」) · `content` · `footer`(기본 「© 2024」) · `extra_js` 블록을 연다. 자식 문자열은 부모를 상속해 `title` 을 「게시글 목록」으로 덮고, `content` 에서 `posts` 를 돌며 제목을 찍은 뒤 부모 블록 내용을 끼운다.
10. 8단계 이스케이프 — 자동 이스케이프를 켠 템플릿에서 사용자 입력은 그대로(자동 이스케이프), 신뢰된 HTML 은 이스케이프 없이, 다른 HTML 은 명시적 이스케이프로 찍는다. `Markup` 으로 안전 표시한 문자열을 하나 만든다. 끝으로 핵심 정리 일곱 줄을 찍는다.

**시작 코드**

```python
# Jinja2 템플릿 엔진 연습
from jinja2 import (
    Environment, FileSystemLoader, PackageLoader,
    select_autoescape, Markup
)
from datetime import datetime
from jinja2 import Template

# === 1. 기본 사용 ===
template = Template('Hello, ___!')          # TODO: name 빈칸
result = None                                # TODO: name='World' 로 렌더
print(result)

env = Environment(
    # TODO: 로더 · 자동 이스케이프 · trim_blocks · lstrip_blocks
)

# === 2. 변수와 표현식 ===
tpl_vars = Template("""
변수: TODO
딕셔너리: TODO
리스트: TODO
기본값: TODO
삼항: TODO
""")
print(tpl_vars.render(
    user={'name': 'Alice'},
    config={'debug': True},
    items=['사과', '바나나'],
    age=25
))

# === 3. 제어문 ===
tpl_control = Template("""
TODO: 주석

TODO: for 시작
  TODO: 번호. 이름 - 가격원
  TODO: 첫 번째 표시
  TODO: 마지막 표시
TODO: for 끝

총 TODO개 상품

TODO: role 에 따라 관리자 메뉴 표시 / 편집자 메뉴 표시 / 일반 메뉴 표시
""")
print(tpl_control.render(
    items=[
        {'name': '노트북', 'price': 1200000},
        {'name': '마우스', 'price': 35000},
        {'name': '키보드', 'price': 89000},
    ],
    user={'role': 'admin'}
))

# === 4. 필터 ===
tpl_filters = Template("""
대문자: TODO
소문자: TODO
타이틀: TODO
길이: TODO
첫번째: TODO
마지막: TODO
정렬: TODO
역순: TODO
고유값: TODO
합계: TODO
자르기: TODO
줄바꿈: TODO
URL 인코딩: TODO
""")
print(tpl_filters.render(
    name='hello',
    items=['a', 'b', 'c'],
    nums=[3, 1, 4, 1, 5],
    long_text='이것은 매우 긴 텍스트입니다. 잘려야 합니다.',
    text_with_newlines='첫줄\n둘째줄',
    url_str='hello world'
))

# === 5. 커스텀 필터 ===
def format_currency(value, symbol='₩'):
    pass  # TODO

def timeago(dt):
    pass  # TODO

# TODO: env 에 currency · timeago 로 등록

# === 6. 매크로 ===
tpl_macro = Template("""
TODO: input_field 매크로 정의 (div.form-group 안에 label 과 input)

TODO: username / email / website 호출
""")
print(tpl_macro.render())

# === 7. 템플릿 상속 ===
base_html = """
<!DOCTYPE html>
<html>
<head>
    <title>TODO: title 블록 - 사이트</title>
    TODO: extra_css 블록
</head>
<body>
    <nav>TODO: nav 블록</nav>
    <main>
        TODO: content 블록
    </main>
    <footer>TODO: footer 블록</footer>
    TODO: extra_js 블록
</body>
</html>
"""

child_html = """
TODO: 상속

TODO: title 블록

TODO: content 블록 (<h1>게시글</h1>, posts 반복 <article>, 부모 내용)
"""

# === 8. 자동 이스케이프 ===
tpl_escape = Template("""
자동 이스케이프: TODO
안전한 HTML: TODO
수동 이스케이프: TODO
""")  # TODO: 자동 이스케이프 켜기

print(tpl_escape.render(
    user_input='<script>alert("XSS")</script>',
    safe_html='<strong>굵은 글씨</strong>',
    raw_html='<em>이탤릭</em>'
))

safe_string = None  # TODO: Markup 으로 '<b>안전한 HTML</b>'

# TODO: 핵심 정리 일곱 줄 출력 (제목, '=' 50개, 문법 · 필터 · 매크로 · 상속 · autoescape)
```

**확인 방법** — 모듈과 같은 이름(`jinja2.py`)으로 저장하지 않는다 — 그러면 `from jinja2 import …` 가 자기 자신을 가져와 실패한다. `jinja2_demo.py` 처럼 다른 이름으로 저장해 `python jinja2_demo.py` 로 돌려, 인사말 · 변수 · 반복(번호와 첫 · 마지막 표시) · 필터 결과 · 매크로 HTML 세 개 · 이스케이프된 `&lt;script&gt;` · 핵심 정리가 차례로 찍히는지 본다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
