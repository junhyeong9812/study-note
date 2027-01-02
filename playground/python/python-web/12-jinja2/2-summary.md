# python/python-web/12 — Jinja2 템플릿 엔진 — 정리 (힌트)

> 출처 — study-site 항목 `python/jinja2`(항목 데이터 `data/python/web-frameworks.json`) · 정답 코드 study-practice `python/python-web/reference/jinja2.py`\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).\
> 실행 — 실행하지 않음 — 외부 라이브러리 `jinja2` 가 있어야 도는 예제다 — 그것 없이 만들어 실행하지 않았다.

## 한눈에 — 쉽게 말하면

**Jinja2 는 「빈칸이 뚫린 서식 용지」에 값을 채워 완성본을 찍어 내는 인쇄기다.**
서식 용지에는 고정 문구와 빈칸(`{{ name }}`)이 있고, 「이 칸은 목록 길이만큼 반복」 같은 지시문(`{% for %}`)도 적혀 있다.
인쇄기에 값 묶음(컨텍스트)을 넣으면 빈칸이 채워진 완성 문서(문자열)가 나온다.
Jinja2 도 똑같은 구조다.
템플릿 문자열이 서식 용지이고, `render(...)` 에 넘긴 키워드 인자가 값 묶음이며, 돌려받는 문자열이 완성본이다.

> **템플릿** — 고정 텍스트와 빈칸 · 지시문을 섞어 쓴 틀 문자열이다.\
> 예: `'Hello, {{ name }}!'`.

> **렌더링** — 템플릿에 값을 채워 최종 문자열을 만드는 일이다.\
> 예: `template.render(name='World')` 가 `Hello, World!` 를 돌려준다.

| 비유 | 실체 |
|---|---|
| 서식 용지 | 템플릿 문자열 · 템플릿 파일 |
| 빈칸 | `{{ 표현식 }}` |
| 「반복하라 · 조건에 따라 고르라」 지시문 | `{% for %}` · `{% if %}` |
| 용지 여백의 메모(인쇄되지 않음) | `{# 주석 #}` |
| 값 묶음 | `render()` 의 키워드 인자(컨텍스트) |
| 인쇄소 전체 설정(용지 보관함 · 규칙) | `Environment` |
| 공용 부품 도장 | 매크로 |
| 공통 레이아웃 원판 | 부모 템플릿(`base.html`) |

```text
 템플릿 문자열                컨텍스트
 'Hello, {{ name }}!'   +   name='World'
            │                  │
            └──── render() ────┘
                     │
                     ▼
              'Hello, World!'
```

## 이 주제가 답하려는 질문

1. 템플릿에 값을 어떻게 넣고, 반복 · 조건은 어떻게 쓰나?
2. 값을 가공(대문자로 · 정렬 · 자르기)하거나 같은 HTML 조각을 여러 번 찍으려면 어떻게 하나?
3. 여러 페이지가 같은 레이아웃을 나눠 쓰려면 어떻게 하나?
4. 사용자 입력을 HTML 에 넣을 때 공격 코드가 실행되지 않게 하려면 어떻게 하나?

## 동작 방식

### (1) 기본 렌더링 — `Template` 과 `render`

**언제 쓰나** — 문자열 하나짜리 템플릿을 바로 만들어 써 볼 때 쓴다.
파일 여러 개를 관리하지 않는 작은 실험용이다.

```text
Template('Hello, {{ name }}!')        ← 틀을 읽어 템플릿 객체를 만든다
        │
        │ .render(name='World')       ← 컨텍스트: name → 'World'
        ▼
{{ name }} 자리를 'World' 로 바꿈
        ▼
'Hello, World!'  (문자열을 돌려줌)
```

- `Template(...)` 이 템플릿 문자열을 읽어 객체를 만든다.
- `render` 가 키워드 인자를 이름표 붙은 값 묶음으로 받는다.
- `{{ name }}` 자리에 `name` 의 값이 들어간다.
- 결과는 화면에 찍히는 게 아니라 문자열로 돌아온다 — 찍으려면 `print` 를 따로 부른다.

### (2) 실전 설정 — `Environment`

**언제 쓰나** — 템플릿 파일이 여러 개이고, 공통 필터 · 이스케이프 규칙 · 공백 규칙을 한곳에서 정하고 싶을 때 쓴다.

```text
Environment(
  loader = FileSystemLoader('templates')   → 'templates' 폴더에서 파일을 이름으로 찾는다
  autoescape = select_autoescape(['html']) → 확장자가 html 인 템플릿은 자동 이스케이프
  trim_blocks = True                       → 블록 태그 뒤의 줄바꿈을 지운다
  lstrip_blocks = True                     → 블록 태그 앞의 공백을 지운다
)
        │
        ▼
env.filters[...] 에 필터 등록 · env 로 템플릿을 불러와 렌더
```

- `loader` 는 「템플릿을 이름으로 어디서 찾나」를 정한다.
- `select_autoescape(['html'])` 는 파일 확장자를 보고 이스케이프를 켤지 정하는 규칙이다.
- `trim_blocks` · `lstrip_blocks` 는 `{% %}` 태그가 남기는 빈 줄 · 들여쓰기를 줄여 결과를 깔끔하게 만든다.
- `Environment` 는 여러 템플릿 · 필터 · 설정을 담는 그릇이다.

> **로더** — 템플릿 이름을 받아 그 내용을 찾아 주는 부품이다.\
> 예: `FileSystemLoader('templates')` 는 `templates/base.html` 을 `"base.html"` 이라는 이름으로 찾는다.

### (3) 변수와 표현식 — `{{ }}` 안에서 되는 것

**언제 쓰나** — 컨텍스트 값을 꺼내거나 간단히 계산해 넣을 때 쓴다.

```text
컨텍스트: user={'name':'Alice'}, config={'debug':True}, items=['사과','바나나'], age=25

{{ user.name }}                      → Alice     (딕셔너리에도 점 접근이 된다)
{{ config['debug'] }}                → True      (대괄호 키 접근)
{{ items[0] }}                       → 사과      (인덱스)
{{ missing | default('없음') }}      → 없음      (넘기지 않은 이름 → 기본값)
{{ '성인' if age >= 18 else '미성년' }} → 성인   (조건 표현식)
```

- 점(`.`)과 대괄호(`[]`) 둘 다 값을 꺼낸다 — 원본 예제는 딕셔너리 `user` 에 `user.name` 을 쓴다.
- 컨텍스트에 없는 이름(`missing`)은 `default` 필터를 거치면 지정한 기본값이 된다.
- 파이썬의 조건 표현식 `A if 조건 else B` 꼴을 그대로 쓸 수 있다.

### (4) 제어문 — `{% for %}` · `{% if %}` · 주석과 `loop` 변수

**언제 쓰나** — 목록을 반복해 찍거나, 조건에 따라 다른 내용을 찍을 때 쓴다.

```text
items = [노트북, 마우스, 키보드]

{% for item in items %}            ← 3번 돈다
  {{ loop.index }}. {{ item.name }}   loop.index : 1, 2, 3
  {% if loop.first %}...{% endif %}   loop.first : 첫 바퀴만 참
  {% if loop.last %}...{% endif %}    loop.last  : 마지막 바퀴만 참
{% endfor %}

{{ items | length }}               ← 3

{% if role == 'admin' %} … {% elif role == 'editor' %} … {% else %} … {% endif %}
     └ 위에서부터 처음 참인 갈래 하나만 찍힌다
```

- `{% for %}` 는 `{% endfor %}` 까지를 목록 원소마다 한 번씩 찍는다.
- 반복 안에서는 `loop` 라는 내장 변수가 생긴다.
- `loop.index` 는 1 부터, `loop.index0` 는 0 부터 센다.
- `loop.first` · `loop.last` 는 첫 · 마지막 바퀴인지 알려 준다.
- 파이썬으로 치면 `loop.index` 는 `enumerate(items, start=1)` 의 번호, `loop.index0` 는 `enumerate(items)` 의 번호와 닮았다.
- `{% if %}` · `{% elif %}` · `{% else %}` 는 파이썬의 `if` · `elif` · `else` 와 같은 뜻이고 `{% endif %}` 로 닫는다.
- `{# … #}` 는 주석이라 결과 문자열에 남지 않는다.
- 태그를 `{%-` 처럼 여는 쪽에 `-` 를 붙이면 그 태그 앞의 공백 · 줄바꿈을 지운다 — 원본 예제는 이것으로 `(첫 번째!)` 를 이름과 같은 줄에 붙인다.

> **`loop` 변수** — `for` 블록 안에서 자동으로 생기는, 반복 상태를 담은 객체다.\
> 예: `loop.index`, `loop.index0`, `loop.first`, `loop.last`.

### (5) 필터 — `|` 파이프와 커스텀 필터

**언제 쓰나** — 값을 찍기 전에 가공할 때 쓴다(대문자로 · 정렬 · 자르기 · 인코딩).
자주 쓰는 가공이 기본 필터에 없으면 파이썬 함수를 필터로 등록한다.

```text
{{ nums | sort | join(', ') }}

nums = [3,1,4,1,5]
   │  sort        → [1,1,3,4,5]
   │  join(', ')  → '1, 1, 3, 4, 5'
   ▼
왼쪽 값이 다음 필터의 첫 인자로 흘러간다

커스텀:  def format_currency(value, symbol='₩'): ...
         env.filters['currency'] = format_currency
         {{ price | currency }}  ≈  format_currency(price)
```

- 필터는 「첫 인자로 값을 받는 함수」다 — `값 | f(x)` 는 `f(값, x)` 꼴로 불린다.
- 필터는 이어 붙일 수 있고 왼쪽부터 차례로 적용된다.
- 커스텀 필터는 `env.filters['이름'] = 함수` 로 등록하고, 그 `Environment` 로 만든 템플릿에서 `| 이름` 으로 쓴다.
- 원본의 `format_currency` 는 `f"{symbol}{value:,.0f}"` 로 천 단위 쉼표를 넣고 소수점을 없앤다 — 1200000 은 `₩1,200,000` 이 된다.
- 원본의 `timeago` 는 지금 시각과의 차이를 「N일 전 → N시간 전 → N분 전」 순서로 따진다.

원본이 쓰는 기본 필터는 아래와 같다.

| 필터 | 하는 일 |
|---|---|
| `upper` · `lower` | 대문자 · 소문자로 |
| `title` | 단어마다 첫 글자를 대문자로 |
| `length` | 길이 |
| `first` · `last` | 첫 · 마지막 원소 |
| `sort` | 정렬 |
| `join(', ')` | 구분자로 이어 붙인 문자열 |
| `reverse` | 뒤집기(목록으로 보려면 `\| list`) |
| `unique` | 중복 제거(목록으로 보려면 `\| list`) |
| `sum` | 합계 |
| `truncate(20)` | 길이에 맞춰 자르기 — 20자를 5자 안쪽으로만 넘는 문자열은 자르지 않는다(「더 들어가면」) |
| `replace(a, b)` | 문자열 바꾸기 |
| `urlencode` | URL 인코딩 |
| `default(v)` | 값이 없으면 `v` |
| `safe` · `e` | 이스케이프 건너뛰기 · 명시적 이스케이프 — (8) 참조 |

> **필터** — `|` 뒤에 붙여 값을 가공하는 함수다.\
> 예: `{{ name | upper }}` 는 `hello` 를 `HELLO` 로.

### (6) 매크로 — 템플릿 안의 함수

**언제 쓰나** — 폼 필드처럼 모양은 같고 값만 다른 HTML 조각을 여러 번 찍을 때 쓴다.

```text
{% macro input_field(name, label, type='text', value='', required=false) %}
   <div> <label>{{ label }}{% if required %} *{% endif %}</label>
         <input type="{{ type }}" name="{{ name }}" ... {% if required %}required{% endif %}>
   </div>
{% endmacro %}
        │
        │ 호출 3번
        ▼
{{ input_field('username', '사용자명', required=true) }}   → type=text,  * 표시 + required
{{ input_field('email', '이메일', type='email', required=true) }} → type=email, * + required
{{ input_field('website', '웹사이트', type='url') }}         → type=url,   표시 없음
```

- `{% macro 이름(인자들) %}` … `{% endmacro %}` 가 함수 정의다.
- 인자에 파이썬처럼 기본값을 줄 수 있고, 호출할 때 키워드로 넘길 수 있다.
- `{{ 매크로(...) }}` 로 부르면 그 자리에 매크로 본문이 값을 채워 찍힌다.
- 같은 조각을 복사해 붙이지 않으니, 모양을 고칠 때 매크로 한 곳만 고치면 된다.

### (7) 템플릿 상속 — `extends` · `block` · `super()`

**언제 쓰나** — 여러 페이지가 머리말 · 내비게이션 · 꼬리말 같은 공통 뼈대를 나눠 쓰고, 가운데만 바꿀 때 쓴다.

```text
base.html (부모)                        page.html (자식)
┌──────────────────────────┐            {% extends "base.html" %}
│ title  : 기본 제목         │  ← 덮어씀 ─  {% block title %}게시글 목록{% endblock %}
│ nav    : 기본 네비게이션    │  ← 그대로
│ content: (비어 있음)       │  ← 덮어씀 ─  {% block content %} <h1>…</h1> 글 목록 {{ super() }} {% endblock %}
│ footer : © 2024           │  ← 그대로
└──────────────────────────┘
결과: 부모 뼈대 + 자식이 덮어쓴 블록 + 덮어쓰지 않은 블록은 부모 기본 내용
```

- 부모는 `{% block 이름 %}기본 내용{% endblock %}` 으로 「바꿔 끼울 수 있는 자리」를 연다.
- 자식은 첫머리에 `{% extends "부모 이름" %}` 를 쓰고, 같은 이름의 블록을 다시 정의해 덮어쓴다.
- 자식이 정의하지 않은 블록은 부모의 기본 내용이 그대로 남는다.
- 자식 블록 안의 `{{ super() }}` 는 그 자리에 부모 블록의 내용을 끼워 넣는다 — 덮어쓰되 부모 내용도 살리고 싶을 때 쓴다.
- `extends` 는 부모를 이름으로 찾으므로, 로더가 달린 `Environment` 에서 불러온 템플릿이어야 동작한다 — 원본은 `base_html` · `child_html` 을 문자열로 적어 두기만 하고 렌더하지 않는다.

> **블록** — 부모 템플릿에서 자식이 덮어쓸 수 있게 이름 붙인 영역이다.\
> 예: `{% block title %}기본 제목{% endblock %}`.

### (8) 자동 이스케이프 — `autoescape` · `| safe` · `| e` · `Markup`

**언제 쓰나** — 사용자 입력을 HTML 에 넣을 때 언제나 쓴다.
입력에 `<script>` 가 들어 있어도 브라우저가 코드로 실행하지 않고 글자로 보이게 만든다.

```text
Template(..., autoescape=True)

user_input = '<script>alert("XSS")</script>'
   {{ user_input }}        → < 를 &lt;, > 를 &gt; 로 바꿈 → 글자로만 보인다
safe_html = '<strong>굵은 글씨</strong>'
   {{ safe_html | safe }}  → 바꾸지 않음 → 태그로 동작한다
raw_html = '<em>이탤릭</em>'
   {{ raw_html | e }}      → 명시적으로 바꿈 → 글자로만 보인다

Markup('<b>안전한 HTML</b>')  → 「이미 안전하다」고 표시된 문자열 → 이스케이프하지 않음
```

- 자동 이스케이프가 켜지면 `{{ }}` 로 찍는 값의 HTML 특수문자(`<` · `>` · `&` · 따옴표)가 엔티티로 바뀐다.
- `| safe` 는 「이 값은 믿을 수 있다」고 선언해 이스케이프를 건너뛴다 — 신뢰할 수 있는 HTML 에만 쓴다.
- `| e` 는 이스케이프를 손으로 거는 필터다.
- `Markup` 으로 감싼 문자열은 이미 안전하다고 표시된 것이라 이스케이프되지 않는다.
- `Template(...)` 을 그냥 만들면 자동 이스케이프가 꺼진 채다 — 원본은 (8) 에서만 `autoescape=True` 를 넘긴다.
- 따옴표는 `"` 가 `&#34;`, `'` 가 `&#39;` 로 바뀐다 — 이름 붙은 엔티티(`&quot;`)가 아니라 숫자 꼴이다.

> **이스케이프** — 특수한 뜻을 가진 글자를, 그 뜻 없이 글자로만 보이는 표기로 바꾸는 일이다.\
> 예: `<` → `&lt;`.

> **XSS** — 남이 넣은 스크립트가 다른 사용자의 브라우저에서 실행되게 하는 공격이다.\
> 예: 댓글에 `<script>alert("XSS")</script>` 를 넣는 것.

## 문법 — 형태와 규칙

```python
from jinja2 import Template

tpl = Template("""
{# 인사말 목록 #}
{%- for n in names %}
{{ loop.index }}. {{ n | upper }}{% if loop.last %} (끝){% endif %}
{%- endfor %}
{{ title | default('제목 없음') }}
""", autoescape=True)

print(tpl.render(names=['kim', 'lee']))
```

- `{{ 표현식 }}` — 값을 찍는다.
- `{% 문 %}` — 제어문(`if` · `for` · `block` · `macro` · `extends`)이다. 블록 문은 `{% endif %}` · `{% endfor %}` · `{% endblock %}` · `{% endmacro %}` 로 닫는다.
- `{# 주석 #}` — 결과에 남지 않는다.
- `값 | 필터` · `값 | 필터(인자)` — 필터는 이어 붙일 수 있다.
- `{%-` · `-%}` — 태그 앞 · 뒤의 공백을 지운다.
- `True` · `False` 대신 소문자 `true` · `false` 도 쓴다 — 원본 매크로는 `required=false` 로 적는다.
- 커스텀 필터: `env.filters['이름'] = 함수`(함수의 첫 인자가 값).
- 상속: 자식 첫머리 `{% extends "부모" %}` + 같은 이름의 `{% block %}`, 부모 내용 끼우기는 `{{ super() }}`.
- 이스케이프: `Template(..., autoescape=True)` 또는 `Environment(autoescape=select_autoescape(['html']))`.

## 어디서 틀리나

### 1. 자동 이스케이프를 켜지 않은 채 사용자 입력을 찍는다

`Template(...)` 을 인자 없이 만들면 자동 이스케이프가 꺼져 있다.
이때 사용자 입력에 든 `<script>` 는 그대로 HTML 에 들어가 XSS 가 된다.
팁대로 `autoescape=True`(또는 `select_autoescape(['html'])`)를 켜 두어야 막힌다.

### 2. `| safe` 를 아무 값에나 붙인다

`| safe` 는 이스케이프를 끄는 스위치다.
사용자가 쓴 글에 붙이면 자동 이스케이프를 켠 의미가 사라진다.
팁대로 개발자가 만든 · 검증한 HTML 에만 쓴다.

### 3. `loop.index` 와 `loop.index0` 를 헷갈린다

`loop.index` 는 1 부터, `loop.index0` 는 0 부터 센다.
화면에 「1번, 2번」으로 보일 번호는 `loop.index`, 파이썬 리스트 인덱스와 맞출 번호는 `loop.index0` 다.

### 4. 같은 폼 조각을 복사해 붙인다

입력 필드 HTML 을 세 번 복사하면 클래스 하나 바꿀 때 세 곳을 고쳐야 한다.
팁대로 매크로로 뽑아 두면 한 곳만 고친다.

### 5. `super()` 가 늘 무언가를 붙여 준다고 믿는다

`{{ super() }}` 는 부모 블록의 내용을 끼울 뿐이다.
원본의 부모 `content` 블록은 `{% block content %}{% endblock %}` 로 비어 있다.
그래서 원본 자식의 `{{ super() }}` 는 실제로는 아무것도 더하지 않는다 — 원본 주석 「부모 블록 내용 포함」은 맞지만 이 경우 포함될 내용이 없다.
부모 블록에 기본 내용이 있을 때(`title` 의 「기본 제목」처럼) 비로소 효과가 보인다.

### 6. `from jinja2 import Markup` — 원본의 주장 → 왜 의심스러운가

원본은 `Markup` 을 `jinja2` 에서 가져온다.
그런데 Jinja2 3.1.0 부터 `jinja2.Markup` 이 빠져 `markupsafe` 패키지에서 가져와야 한다(변경 기록 3.1.0 「Markup and escape should be imported from MarkupSafe」 · 3.1.2 에서 `ImportError` 확인).
그렇다면 원본의 첫 `import` 줄에서 바로 `ImportError` 가 나고 아래 예제가 하나도 돌지 않는다.
설치된 Jinja2 버전을 확인하고, 안 되면 `from markupsafe import Markup` 으로 가져온다.
같은 줄의 `PackageLoader` 는 가져오기만 하고 쓰지 않는다.

### 7. 커스텀 필터를 다른 환경에서 쓰려 한다

원본은 `env.filters` 에 `currency` · `timeago` 를 등록한다.
하지만 원본의 예제 템플릿들은 `Template(...)` 으로 따로 만든 것이라 `env` 의 필터를 쓰지 않는다.
필터는 등록한 `Environment` 에 딸린 것이므로, 쓰려면 그 `env` 로 템플릿을 만들어야 한다(`env.from_string(...)` · `env.get_template(...)`).
단독 `Template('{{ price | currency }}')` 는 렌더까지 가지도 못한다 — 템플릿을 만드는 줄에서 `TemplateAssertionError: No filter named 'currency'.` 가 난다.

### 8. `reverse` · `unique` 결과를 바로 찍는다

원본은 `items | reverse | list`, `[1,2,2,3] | unique | list` 처럼 끝에 `| list` 를 붙인다.
두 필터는 목록이 아니라 차례로 꺼내는 객체를 돌려주므로, 목록 꼴로 보려면 `list` 로 바꿔야 한다.

### 9. 문자열 템플릿에서 `extends` 를 쓴다

`{% extends "base.html" %}` 는 이름으로 부모를 찾는다.
로더가 없는 단독 `Template` 에서는 찾을 곳이 없다 — 템플릿을 만들 때는 조용하다가 `render()` 에서 `TypeError: no loader for this environment specified` 가 난다.
원본도 상속 예제는 문자열만 두고 렌더하지 않는다 — 실제로는 `templates/` 폴더에 파일로 두고 `env` 로 불러온다.

### 10. `timeago` 의 `diff.seconds` 를 전체 초로 읽는다

`timedelta.seconds` 는 날 수를 뺀 나머지 초(0 이상 하루 미만)다.
원본은 `diff.days > 0` 을 먼저 걸러서 이 문제를 피한다.
순서를 바꾸면 이틀 전도 「몇 시간 전」으로 나올 수 있다.
같은 까닭으로 미래 시각은 걸러지지 않는다 — 1분 뒤의 시각을 넣으면 차이가 `days=-1, seconds=86340` 이 되어 `diff.days > 0` 을 지나치고 「23시간 전」이 나온다. 1분이 안 된 시각은 「0분 전」이다.

## 구현 세부사항 대 언어 보장

| 이 문서의 서술 | 누가 보장하나 |
|---|---|
| `{{ }}` · `{% %}` · `{# #}` 문법, `loop.index` 가 1 부터 | Jinja2 의 템플릿 언어 정의(라이브러리 문서) |
| 딕셔너리에도 `user.name` 점 접근이 된다 | Jinja2 의 값 꺼내기 규칙 — 파이썬 언어가 아니다 |
| `Template(...)` 의 자동 이스케이프 기본값이 꺼짐 | Jinja2 API 의 기본값(3.1.6 에서도 꺼짐) — 문서는 「앞으로의 판에서는 기본으로 켤 수도 있으니 기본값에 기대지 말고 명시하라」고 적는다 |
| `Markup` 을 `jinja2` 에서 가져올 수 있다 | Jinja2 3.0 까지만 된다 — 3.1.0 부터는 `markupsafe` 에서 가져온다 |
| 따옴표가 어떤 엔티티로 바뀌나(`&#34;` 등) | `markupsafe` 의 구현 — `&` → `&amp;`, `>` → `&gt;`, `<` → `&lt;`, `'` → `&#39;`, `"` → `&#34;` 다섯 글자를 바꾼다 |
| `f"{value:,.0f}"` 가 천 단위 쉼표를 넣는다 | 파이썬 언어(서식 지정 미니 언어) |
| `timedelta.seconds` 가 날을 뺀 나머지 초 | 파이썬 표준 라이브러리 `datetime` |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓸 것 | 쓰지 말 것 |
|---|---|---|
| 한 줄짜리 실험 · 간단한 문자열 만들기 | `Template('...').render(...)` | 파일 로더까지 갖춘 설정 |
| 웹 앱의 HTML 페이지 여러 개 | `Environment` + `FileSystemLoader` + `select_autoescape` | 단독 `Template` 을 여기저기 만들기 |
| 사용자 입력을 HTML 에 넣기 | 자동 이스케이프(켠 채로 `{{ 값 }}`) | `\| safe` |
| 개발자가 만든 신뢰된 HTML 조각 | `\| safe` 또는 `Markup` | 사용자 입력에 `\| safe` |
| 같은 모양 조각을 여러 번 | 매크로 | 복사 · 붙여넣기 |
| 여러 페이지의 공통 뼈대 | `extends` + `block` (+ `super()`) | 페이지마다 뼈대 복사 |
| 반복되는 값 가공 | 커스텀 필터(`env.filters`) | 템플릿마다 같은 계산식 |

## 핵심 문장

1. **템플릿은 틀이고 `render` 가 값을 채운 문자열을 돌려준다** — `{{ }}` 는 값, `{% %}` 는 제어, `{# #}` 는 주석이다.
2. **필터는 첫 인자로 값을 받는 함수다** — `|` 로 이어 붙이고, 없으면 `env.filters` 에 등록한다.
3. **매크로는 템플릿 안의 함수, 상속은 블록 바꿔 끼우기다** — `super()` 는 부모 블록 내용을 끼운다.
4. **자동 이스케이프가 XSS 를 막는다** — `| safe` · `Markup` 은 그 방어를 끄는 것이라 신뢰된 HTML 에만 쓴다.
5. **`loop.index` 는 1 부터, `loop.index0` 는 0 부터** 센다.

## 관련 자료

- [flask-basics](../06-flask-basics/2-summary.md)
- [django-views](../02-django-views/2-summary.md)
- 원본: study-site 항목 데이터 `data/python/web-frameworks.json` 의 `jinja2`

## 용어 풀이

- **템플릿** — 고정 텍스트와 빈칸 · 지시문을 섞은 틀 문자열.
- **렌더링** — 템플릿에 값을 채워 최종 문자열을 만드는 일.
- **컨텍스트** — `render` 에 넘기는 이름과 값의 묶음.
- **`Environment`** — 로더 · 필터 · 이스케이프 · 공백 규칙을 담는 Jinja2 의 설정 그릇.
- **로더** — 템플릿 이름으로 내용을 찾아 주는 부품(`FileSystemLoader` 등).
- **`select_autoescape`** — 템플릿 확장자를 보고 자동 이스케이프를 켤지 정하는 규칙 함수.
- **`trim_blocks` · `lstrip_blocks`** — 블록 태그 뒤 줄바꿈 · 앞 공백을 지우는 설정.
- **필터** — `|` 뒤에서 값을 가공하는 함수.
- **커스텀 필터** — 직접 만든 파이썬 함수를 `env.filters` 에 등록한 필터.
- **`loop` 변수** — `for` 안에서 생기는 반복 상태 객체(`index` · `index0` · `first` · `last`).
- **매크로** — 템플릿 안에서 인자를 받아 HTML 조각을 찍는 함수.
- **블록** — 부모 템플릿에서 자식이 덮어쓸 수 있는 이름 붙은 영역.
- **`extends`** — 부모 템플릿을 이어받는 문.
- **`super()`** — 자식 블록 안에서 부모 블록의 내용을 끼우는 호출.
- **이스케이프** — 특수 문자를 뜻 없는 글자 표기로 바꾸는 일.
- **XSS** — 남이 넣은 스크립트가 다른 사람 브라우저에서 실행되게 하는 공격.
- **`Markup`** — 이미 안전하다고 표시된 문자열 타입.

## 더 들어가면

- `truncate` 에는 길이 외에 여유 폭(leeway — 기본 5)이 있어서, 지정 길이를 그 폭 안에서만 넘는 문자열은 자르지 않고 그대로 둔다. 원본의 `long_text` 는 딱 25자라 `truncate(20)` 은 자르지 않는다 — 원본 출력의 「자르기」 줄에는 「잘려야 합니다.」까지 통째로 나온다. `truncate(19)` 면 `이것은 매우 긴...` 로 잘리고(기본은 낱말 단위로 끊는다), `truncate(20, leeway=0)` 이면 `이것은 매우 긴 텍스트입니다....` 가 된다.
- 컨텍스트에 없는 이름은 기본적으로 빈 문자열로 찍히는데, `Environment(undefined=StrictUndefined)` 로 바꾸면 `UndefinedError: 'missing' is undefined` 를 낸다. 기본 설정에서도 없는 이름의 속성을 꺼내면(`{{ missing.x }}`) 같은 오류다.
- `Environment` 로 문자열 템플릿을 만들려면 `env.from_string('...')` 를, 파일은 `env.get_template('page.html')` 을 쓴다. `select_autoescape(['html'])` 를 건 환경에서는 `from_string` 으로 만든 문자열 템플릿에도 자동 이스케이프가 켜지고(`default_for_string=True` 가 기본), 확장자가 `.txt` 인 파일에는 꺼진다.
- Flask 의 `render_template` 은 내부에서 Jinja2 환경을 쓰고, 이름이 `.html` · `.htm` · `.xml` · `.xhtml` · `.svg` 로 끝나는 템플릿에 자동 이스케이프를 켠다. `render_template_string` 으로 넘긴 문자열에도 켠다.
- 매크로를 다른 파일에 모아 두고 `{% import 'forms.html' as forms %}` 로 가져와 `{{ forms.input_field(...) }}` 처럼 쓸 수 있다. 가져온 템플릿은 기본으로 지금 템플릿의 컨텍스트 변수를 보지 못한다.
- `format_currency` 의 `:,.0f` 는 소수점 아래를 버리지 않고 반올림한다 — `1234.5` 는 `₩1,234`, `1.5` 와 `2.5` 는 둘 다 `₩2` 다(파이썬 서식의 반올림은 정확히 반일 때 짝수 쪽으로 간다). 숫자가 아닌 문자열 `'1200'` 을 넘기면 `ValueError` 다.
