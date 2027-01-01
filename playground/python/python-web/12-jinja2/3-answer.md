# python/python-web/12 — Jinja2 템플릿 엔진 — 정답

> 복습 때 이 파일은 **맨 마지막에만** 연다.\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 퀴즈 정답

### 1. 번호는 1·2·3, 첫 표시는 노트북 · 마지막 표시는 키보드, 개수는 3

**결과** (Jinja2 3.1.6 에서 돌렸다)

```text
  1. 노트북 - 1200000원 (첫 번째!)
  2. 마우스 - 35000원
  3. 키보드 - 89000원 (마지막!)
총 3개 상품
```

맨 앞에 빈 줄이 하나 더 찍힌다(템플릿 문자열이 줄바꿈으로 시작한다). 그 밖의 줄바꿈과 들여쓰기는 위와 같다.

**왜 그런가**
- `loop.index` 는 1 부터 센다 — 2-summary 「동작 방식 (4)」.
- `loop.first` 는 첫 바퀴, `loop.last` 는 마지막 바퀴에서만 참이다.
- `{%- if ... %}` 의 `-` 가 태그 앞 줄바꿈을 지워 표시가 같은 줄에 붙는다.
- 가격에는 필터가 없으므로 쉼표 없이 `1200000` 그대로 들어간다.
- `items | length` 는 원소 셋이라 3 이다.

### 2. Alice · 사과 · 없음 · 성인

**결과** (Jinja2 3.1.6 에서 돌렸다)

```text
변수: Alice
리스트: 사과
기본값: 없음
삼항: 성인
```

**왜 그런가**
- `user` 는 딕셔너리지만 점 접근 `user.name` 으로 값을 꺼낼 수 있다 — 2-summary 「동작 방식 (3)」.
- `items[0]` 은 첫 원소다.
- `missing` 은 컨텍스트에 넘기지 않았으므로 `default('없음')` 이 기본값을 내놓는다.
- `age` 가 25 라 `age >= 18` 이 참이 되어 `'성인'` 이다.

### 3. B 만 꺾쇠가 남고, A · C 는 엔티티로 바뀐다

**결과** (Jinja2 3.1.6 · MarkupSafe 3.0.4 에서 돌렸다)

```text
A: &lt;script&gt;alert(&#34;XSS&#34;)&lt;/script&gt;
B: <strong>굵은 글씨</strong>
C: &lt;em&gt;이탤릭&lt;/em&gt;
```

따옴표 `"` 는 `&#34;` 로 바뀐다 — `markupsafe` 가 그렇게 바꾼다.

**왜 그런가**
- `autoescape=True` 라 `{{ user_input }}` 은 자동으로 `<` → `&lt;`, `>` → `&gt;` 로 바뀐다 — 2-summary 「동작 방식 (8)」.
- `| safe` 는 이스케이프를 건너뛰므로 B 는 태그 그대로다.
- `| e` 는 명시적 이스케이프라 C 도 바뀐다.

### 4. 사용자 입력이 스크립트로 실행될 수 있기 때문이다

자동 이스케이프가 꺼져 있으면 사용자가 넣은 `<script>...</script>` 가 HTML 에 그대로 들어가 다른 사용자의 브라우저에서 실행된다(XSS).
자동 이스케이프는 특수 문자를 엔티티로 바꿔 글자로만 보이게 해서 이를 막는다.
`| safe` 는 이 이스케이프를 끄는 선언이므로, 사용자 입력에 붙이면 방어를 스스로 해제하는 셈이다 — 그래서 신뢰할 수 있는 HTML 에만 쓴다.
근거: 2-summary 「동작 방식 (8)」 · 「어디서 틀리나 1 · 2」.

### 5. 모양을 한 곳에서 정하고, 바뀌는 값만 인자로 넘긴다

매크로는 템플릿 안의 함수라서, 라벨 · input 구조는 매크로 한 곳에만 있고 이름 · 라벨 · 타입 · 필수 여부만 호출마다 바뀐다.
모양을 고칠 때 한 곳만 고치면 되고, 필수 표시(` *` 와 `required`) 같은 규칙이 필드마다 어긋날 일이 없다.
근거: 2-summary 「동작 방식 (6)」 · 「어디서 틀리나 4」.

### 6. 원본에서는 아무것도 더하지 않는다 — 부모 블록에 기본 내용이 있어야 보인다

`super()` 는 부모 블록의 내용을 끼울 뿐이다.
원본 부모의 `content` 블록은 `{% block content %}{% endblock %}` 로 비어 있어서 끼울 내용이 없다.
`title`(「기본 제목」)이나 `footer`(「© 2024」)처럼 부모 블록에 기본 내용이 있을 때 `super()` 가 그 내용을 자식 블록 안에 보여 준다.
근거: 2-summary 「동작 방식 (7)」 · 「어디서 틀리나 5」.

### 7. 상속은 부모를 찾을 로더가 없어 안 되고, 커스텀 필터도 쓸 수 없다

`extends` 는 `"base.html"` 이라는 이름으로 부모를 찾는데, 로더가 없는 단독 `Template` 에는 이름으로 찾을 곳이 없다 — `render()` 에서 `TypeError: no loader for this environment specified` 가 난다.
그래서 원본도 상속 예제는 문자열만 두고 렌더하지 않는다.
커스텀 필터는 등록한 `Environment`(`env`)에 딸린 것이라, `env` 와 상관없이 만든 단독 `Template` 에서는 `| currency` 를 찾지 못한다 — 템플릿을 만드는 줄에서 `TemplateAssertionError: No filter named 'currency'.` 가 난다.
`env` 로 템플릿을 만들어야 쓸 수 있다.
근거: 2-summary 「동작 방식 (5) · (7)」 · 「어디서 틀리나 7 · 9」.

### 8. `join(sort(nums), ', ')` 순서다

필터는 첫 인자로 값을 받는 함수이고 왼쪽부터 차례로 적용된다.
먼저 `sort(nums)` 가 `[1, 1, 3, 4, 5]` 를 만들고, 그 결과가 `join(그 결과, ', ')` 의 첫 인자로 들어가 `'1, 1, 3, 4, 5'` 가 된다.
파이썬으로 치면 함수를 안쪽부터 감싸 부르는 것과 같다.
근거: 2-summary 「동작 방식 (5)」.

### 9. `loop.index` 는 `enumerate(items, start=1)`, `loop.index0` 는 `enumerate(items)` 의 번호다

`loop.index` 는 1 부터, `loop.index0` 는 0 부터 센다.
`enumerate` 는 기본으로 0 부터 세므로 `loop.index0` 와 같고, `start=1` 을 주면 `loop.index` 와 같다.
근거: 2-summary 「동작 방식 (4)」 · 「어디서 틀리나 3」.

## 실습 정답

### 실습 1. Jinja2 기능 여덟 가지를 한 파일에서 써 보기

**요구 조건 → 정답 코드의 자리**

| 요구 조건 | 정답 코드 |
|---|---|
| 1. 인사말 템플릿을 `name='World'` 로 렌더해 찍기 | `Template('Hello, {{ name }}!')` · `template.render(name='World')` |
| 2. 실전 환경 설정 | `Environment(loader=FileSystemLoader('templates'), autoescape=select_autoescape(['html']), trim_blocks=True, lstrip_blocks=True)` |
| 3. 점 · 대괄호 · 인덱스 · 기본값 · 조건 표현식 | `tpl_vars` 의 `user.name` · `config['debug']` · `items[0]` · `missing \| default('없음')` · `'성인' if age >= 18 else '미성년'` |
| 4. 주석 · 번호 · 첫/마지막 표시 · 개수 | `tpl_control` 의 `{# … #}` · `{%- for item in items %}` · `loop.index` · `loop.first` · `loop.last` · `items \| length` |
| 5. 역할별 메뉴 | `{% if user.role == 'admin' %}` · `{% elif user.role == 'editor' %}` · `{% else %}` |
| 6. 기본 필터 열세 가지 | `tpl_filters` 의 `upper` · `lower` · `title` · `length` · `first` · `last` · `sort \| join(', ')` · `reverse \| list` · `unique \| list` · `sum` · `truncate(20)` · `replace('\\n', '<br>')` · `urlencode` |
| 7. 커스텀 필터 두 개와 등록 | `format_currency` · `timeago` · `env.filters['currency']` · `env.filters['timeago']` |
| 8. 폼 필드 매크로와 세 번 호출 | `tpl_macro` 의 `{% macro input_field(...) %}` · `{{ input_field('username', ...) }}` 외 둘 |
| 9. 부모 블록 여섯 개와 자식 상속 | `base_html` 의 `{% block ... %}` · `child_html` 의 `{% extends "base.html" %}` · `{{ super() }}` |
| 10. 이스케이프 세 방식 · `Markup` · 핵심 정리 | `tpl_escape`(`autoescape=True`) · `\| safe` · `\| e` · `Markup('<b>안전한 HTML</b>')` · 끝의 `print` 일곱 줄 |

**정답 코드** — study-practice 의 줄 단위 주석판이다(코드 동작은 원본 예제와 같다).

`python/python-web/reference/jinja2.py`

```python
# [웹 프레임워크] Jinja2 템플릿 엔진
# 설명: Jinja2 템플릿 문법, 필터, 매크로, 상속, 자동 이스케이프
# 팁: autoescape=True로 XSS 공격을 방지한다. |safe 필터는 신뢰할 수 있는 HTML에만 사용한다. loop.index는 1부터, loop.index0는 0부터 시작한다. 매크로로 폼 필드 같은 반복 컴포넌트를 추출한다. super()로 부모 블록의 내용을 포함할 수 있다.

# Jinja2 템플릿 엔진
# pip install Jinja2

# Jinja2 핵심 모듈들
# Environment: 템플릿 환경 / FileSystemLoader: 파일에서 로드 / select_autoescape: 자동 이스케이프 정책 / Markup: 안전한 HTML 표시
from jinja2 import (
    Environment, FileSystemLoader, PackageLoader,
    select_autoescape, Markup
)
from datetime import datetime


# === 1. 기본 사용 ===
# Template: 단일 문자열 템플릿
from jinja2 import Template

# 문자열 템플릿
# {{ }}: 변수 출력 표현식
template = Template('Hello, {{ name }}!')
# render: 컨텍스트 변수를 대입해 최종 문자열 생성
result = template.render(name='World')
print(result)  # Hello, World!

# 환경 설정 (실전용)
# Environment: 다중 템플릿/필터/설정을 관리하는 컨테이너
env = Environment(
    # 템플릿 파일을 디스크에서 로드
    loader=FileSystemLoader('templates'),   # 템플릿 디렉토리
    # 확장자 기반 자동 이스케이프 (XSS 방지)
    autoescape=select_autoescape(['html']),  # HTML 자동 이스케이프
    trim_blocks=True,                        # 블록 태그 뒤 빈줄 제거
    lstrip_blocks=True,                      # 블록 태그 앞 공백 제거
)


# === 2. 변수와 표현식 ===
tpl_vars = Template("""
변수: {{ user.name }}
딕셔너리: {{ config['debug'] }}
리스트: {{ items[0] }}
기본값: {{ missing | default('없음') }}
삼항: {{ '성인' if age >= 18 else '미성년' }}
""")
# 렌더링 컨텍스트 전달
print(tpl_vars.render(
    user={'name': 'Alice'},
    config={'debug': True},
    items=['사과', '바나나'],
    age=25
))


# === 3. 제어문 ===
# {% %}: 제어문 (if, for, block 등)
tpl_control = Template("""
{# 주석: 렌더링되지 않음 #}

{%- for item in items %}
  {{ loop.index }}. {{ item.name }} - {{ item.price }}원
  {%- if loop.first %} (첫 번째!){% endif %}
  {%- if loop.last %} (마지막!){% endif %}
{%- endfor %}

총 {{ items | length }}개 상품

{% if user.role == 'admin' %}
  관리자 메뉴 표시
{% elif user.role == 'editor' %}
  편집자 메뉴 표시
{% else %}
  일반 메뉴 표시
{% endif %}
""")
# loop.index/first/last: 루프 내장 변수
print(tpl_control.render(
    items=[
        {'name': '노트북', 'price': 1200000},
        {'name': '마우스', 'price': 35000},
        {'name': '키보드', 'price': 89000},
    ],
    user={'role': 'admin'}
))


# === 4. 필터 ===
# |filter: 값에 함수 적용 (파이프 문법)
tpl_filters = Template("""
대문자: {{ name | upper }}
소문자: {{ name | lower }}
타이틀: {{ 'hello world' | title }}
길이: {{ items | length }}
첫번째: {{ items | first }}
마지막: {{ items | last }}
정렬: {{ nums | sort | join(', ') }}
역순: {{ items | reverse | list }}
고유값: {{ [1,2,2,3] | unique | list }}
합계: {{ nums | sum }}
자르기: {{ long_text | truncate(20) }}
줄바꿈: {{ text_with_newlines | replace('\\n', '<br>') }}
URL 인코딩: {{ url_str | urlencode }}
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
# 필터는 첫 인자로 값을 받는 함수
def format_currency(value, symbol='₩'):
    return f"{symbol}{value:,.0f}"

# 상대시간 포맷터
def timeago(dt):
    diff = datetime.now() - dt
    if diff.days > 0:
        return f"{diff.days}일 전"
    hours = diff.seconds // 3600
    if hours > 0:
        return f"{hours}시간 전"
    return f"{diff.seconds // 60}분 전"

# env.filters에 등록 - 템플릿에서 |currency, |timeago 사용 가능
env.filters['currency'] = format_currency
env.filters['timeago'] = timeago

# 사용: {{ price | currency }} -> ₩1,200,000
# 사용: {{ created_at | timeago }} -> 3시간 전


# === 6. 매크로 (재사용 컴포넌트) ===
# {% macro %}: 함수처럼 호출 가능한 재사용 블록
tpl_macro = Template("""
{% macro input_field(name, label, type='text', value='', required=false) %}
<div class="form-group">
    <label for="{{ name }}">{{ label }}{% if required %} *{% endif %}</label>
    <input type="{{ type }}" id="{{ name }}" name="{{ name }}"
           value="{{ value }}" {% if required %}required{% endif %}>
</div>
{% endmacro %}

{{ input_field('username', '사용자명', required=true) }}
{{ input_field('email', '이메일', type='email', required=true) }}
{{ input_field('website', '웹사이트', type='url') }}
""")
print(tpl_macro.render())


# === 7. 템플릿 상속 ===
# base.html - 부모 레이아웃
# {% block %}: 자식이 오버라이드할 영역
base_html = """
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}기본 제목{% endblock %} - 사이트</title>
    {% block extra_css %}{% endblock %}
</head>
<body>
    <nav>{% block nav %}기본 네비게이션{% endblock %}</nav>
    <main>
        {% block content %}{% endblock %}
    </main>
    <footer>{% block footer %}© 2024{% endblock %}</footer>
    {% block extra_js %}{% endblock %}
</body>
</html>
"""

# page.html (상속)
# {% extends %}: 부모 템플릿 상속
child_html = """
{% extends "base.html" %}

{% block title %}게시글 목록{% endblock %}

{% block content %}
<h1>게시글</h1>
{% for post in posts %}
    <article>{{ post.title }}</article>
{% endfor %}
{{ super() }}  {# 부모 블록 내용 포함 #}
{% endblock %}
"""


# === 8. 자동 이스케이프 ===
# autoescape=True: XSS 방지 - HTML 특수문자 자동 변환
tpl_escape = Template("""
자동 이스케이프: {{ user_input }}
안전한 HTML: {{ safe_html | safe }}
수동 이스케이프: {{ raw_html | e }}
""", autoescape=True)

# |safe: 이스케이프 건너뛰기 (신뢰된 데이터에만)
# |e: 명시적 이스케이프
print(tpl_escape.render(
    user_input='<script>alert("XSS")</script>',   # 이스케이프됨
    safe_html='<strong>굵은 글씨</strong>',         # 그대로 출력
    raw_html='<em>이탤릭</em>'                      # 이스케이프됨
))

# Markup으로 안전한 문자열 표시
# Markup: 이미 안전하다고 표시된 문자열 (이스케이프 안 됨)
safe_string = Markup('<b>안전한 HTML</b>')


print("Jinja2 핵심 정리")
print("="*50)
print("{{ 변수 }}: 변수 출력")
print("{% 제어문 %}: if, for, block, macro 등")
print("{# 주석 #}: 렌더링되지 않는 주석")
print("필터: upper, lower, default, truncate, join 등")
print("매크로: 재사용 가능한 템플릿 함수")
print("상속: extends + block으로 레이아웃 관리")
print("autoescape: XSS 방지 자동 이스케이프")
```

원본 예제의 조각(study-site 항목 데이터) — 위 정답 코드가 원본의 줄 · 주석을 고쳐 써서 원본의 줄 가운데 글에 없는 것이 있다. 원본 그대로 싣는다:

```python
# Jinja2 템플릿 엔진
# pip install Jinja2

from jinja2 import (
    Environment, FileSystemLoader, PackageLoader,
    select_autoescape, Markup
)
from datetime import datetime


# === 1. 기본 사용 ===
from jinja2 import Template

# 문자열 템플릿
template = Template('Hello, {{ name }}!')
result = template.render(name='World')
print(result)  # Hello, World!

# 환경 설정 (실전용)
env = Environment(
    loader=FileSystemLoader('templates'),   # 템플릿 디렉토리
    autoescape=select_autoescape(['html']),  # HTML 자동 이스케이프
    trim_blocks=True,                        # 블록 태그 뒤 빈줄 제거
    lstrip_blocks=True,                      # 블록 태그 앞 공백 제거
)


# === 2. 변수와 표현식 ===
tpl_vars = Template("""
변수: {{ user.name }}
딕셔너리: {{ config['debug'] }}
리스트: {{ items[0] }}
기본값: {{ missing | default('없음') }}
삼항: {{ '성인' if age >= 18 else '미성년' }}
""")
print(tpl_vars.render(
    user={'name': 'Alice'},
    config={'debug': True},
    items=['사과', '바나나'],
    age=25
))


# === 3. 제어문 ===
tpl_control = Template("""
{# 주석: 렌더링되지 않음 #}

{%- for item in items %}
  {{ loop.index }}. {{ item.name }} - {{ item.price }}원
  {%- if loop.first %} (첫 번째!){% endif %}
  {%- if loop.last %} (마지막!){% endif %}
{%- endfor %}

총 {{ items | length }}개 상품

{% if user.role == 'admin' %}
  관리자 메뉴 표시
{% elif user.role == 'editor' %}
  편집자 메뉴 표시
{% else %}
  일반 메뉴 표시
{% endif %}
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
대문자: {{ name | upper }}
소문자: {{ name | lower }}
타이틀: {{ 'hello world' | title }}
길이: {{ items | length }}
첫번째: {{ items | first }}
마지막: {{ items | last }}
정렬: {{ nums | sort | join(', ') }}
역순: {{ items | reverse | list }}
고유값: {{ [1,2,2,3] | unique | list }}
합계: {{ nums | sum }}
자르기: {{ long_text | truncate(20) }}
줄바꿈: {{ text_with_newlines | replace('\\n', '<br>') }}
URL 인코딩: {{ url_str | urlencode }}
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
    return f"{symbol}{value:,.0f}"

def timeago(dt):
    diff = datetime.now() - dt
    if diff.days > 0:
        return f"{diff.days}일 전"
    hours = diff.seconds // 3600
    if hours > 0:
        return f"{hours}시간 전"
    return f"{diff.seconds // 60}분 전"

env.filters['currency'] = format_currency
env.filters['timeago'] = timeago

# 사용: {{ price | currency }} -> ₩1,200,000
# 사용: {{ created_at | timeago }} -> 3시간 전


# === 6. 매크로 (재사용 컴포넌트) ===
tpl_macro = Template("""
{% macro input_field(name, label, type='text', value='', required=false) %}
<div class="form-group">
    <label for="{{ name }}">{{ label }}{% if required %} *{% endif %}</label>
    <input type="{{ type }}" id="{{ name }}" name="{{ name }}"
           value="{{ value }}" {% if required %}required{% endif %}>
</div>
{% endmacro %}

{{ input_field('username', '사용자명', required=true) }}
{{ input_field('email', '이메일', type='email', required=true) }}
{{ input_field('website', '웹사이트', type='url') }}
""")
print(tpl_macro.render())


# === 7. 템플릿 상속 ===
# base.html
base_html = """
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}기본 제목{% endblock %} - 사이트</title>
    {% block extra_css %}{% endblock %}
</head>
<body>
    <nav>{% block nav %}기본 네비게이션{% endblock %}</nav>
    <main>
        {% block content %}{% endblock %}
    </main>
    <footer>{% block footer %}© 2024{% endblock %}</footer>
    {% block extra_js %}{% endblock %}
</body>
</html>
"""

# page.html (상속)
child_html = """
{% extends "base.html" %}

{% block title %}게시글 목록{% endblock %}

{% block content %}
<h1>게시글</h1>
{% for post in posts %}
    <article>{{ post.title }}</article>
{% endfor %}
{{ super() }}  {# 부모 블록 내용 포함 #}
{% endblock %}
"""


# === 8. 자동 이스케이프 ===
tpl_escape = Template("""
자동 이스케이프: {{ user_input }}
안전한 HTML: {{ safe_html | safe }}
수동 이스케이프: {{ raw_html | e }}
""", autoescape=True)

print(tpl_escape.render(
    user_input='<script>alert("XSS")</script>',   # 이스케이프됨
    safe_html='<strong>굵은 글씨</strong>',         # 그대로 출력
    raw_html='<em>이탤릭</em>'                      # 이스케이프됨
))

# Markup으로 안전한 문자열 표시
safe_string = Markup('<b>안전한 HTML</b>')


print("Jinja2 핵심 정리")
print("="*50)
print("{{ 변수 }}: 변수 출력")
print("{% 제어문 %}: if, for, block, macro 등")
print("{# 주석 #}: 렌더링되지 않는 주석")
print("필터: upper, lower, default, truncate, join 등")
print("매크로: 재사용 가능한 템플릿 함수")
print("상속: extends + block으로 레이아웃 관리")
print("autoescape: XSS 방지 자동 이스케이프")
```

**실행 결과** — 실행하지 않음 — 외부 라이브러리 `jinja2` 가 있어야 도는 예제다 — 그것 없이 만들어 실행하지 않았다.

**풀이 요점**
- `render` 는 문자열을 돌려줄 뿐이라 `print` 로 감싸야 보인다.
- 반복 표시를 같은 줄에 붙이는 비결은 `{%-` 의 공백 제거다.
- 커스텀 필터는 `env` 에 등록되므로, 원본처럼 단독 `Template` 으로 만든 템플릿에서는 쓸 수 없다 — 쓰려면 `env` 로 템플릿을 만든다.
- 상속 예제의 `{{ super() }}` 는 부모 `content` 가 비어 있어 실제로 더하는 내용이 없다.
- 첫 `import` 의 `Markup` 은 Jinja2 3.1.0 이후에서는 실패한다(3.1.2 · 3.1.6 에서 확인) — `from markupsafe import Markup` 으로 가져온다. 그 한 줄만 고치면 3.1.6 에서 끝까지 돈다.
- 그렇게 돌린 출력에서 「자르기」 줄은 잘리지 않는다 — `long_text` 가 25자이고 `truncate(20)` 은 기본 여유 폭 5자까지는 그대로 둔다.

## 실행 검증

| 무엇을 | 결과 |
|---|---|
| 예제 실행 | 실행하지 않음 — 외부 라이브러리 `jinja2` 가 있어야 도는 예제다 — 그것 없이 만들어 실행하지 않았다 |
| 퀴즈 · 정리 · 실습의 서술 | `claude-opus-5-5` 가 원본 재료에서 쓴 것 — **사람 검수 전** |
| 다시 볼 것 | 언어 · 라이브러리 버전이 바뀌면 「예제 실행」 |
