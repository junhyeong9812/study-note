# java/java-data-processing/07 — Template Engine (템플릿 엔진) — 정답

> 복습 때 이 파일은 **맨 마지막에만** 연다.\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 퀴즈 정답

### 1. 「할인 적용: 10%」 · 빈 줄 · 「총 금액」 — 「할인 없음」은 사라진다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)

```text
할인 적용: 10%

총 금액: 1,479,000원
```

(마지막 줄 뒤에 개행이 하나 더 붙는다.)

**왜 그런가**
1패스가 `{{#hasDiscount}}` 부터 가장 가까운 `{{/hasDiscount}}` 까지를 잡는다.
값이 `true` 이므로 안쪽 글 `할인 적용: {{discountRate}}%\n` 이 한 번 렌더링되어 `할인 적용: 10%\n` 이 된다.
2패스가 `{{^hasDiscount}}할인 없음\n{{/hasDiscount}}` 를 잡지만, 값이 `true` 라 `null` · `false` · 빈 `List` 어느 것도 아니므로 빈 문자열이 된다.
그 뒤에 남은 `\n` 하나가 빈 줄을 만들고, 3패스가 `{{totalAmount}}` 를 채운다.
근거: 2-summary 「동작 방식 (2)」 · 「동작 방식 (3)」.

### 2. `<ul><li>{{.}}</li><li>{{.}}</li></ul>` — 의도와 다르다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)

```text
<ul><li>{{.}}</li><li>{{.}}</li></ul>
```

**왜 그런가**
1패스는 `tags` 가 `List` 이고 항목이 문자열이므로, 항목마다 바깥 컨텍스트를 복사해 `"."` 에 `"Java"` · `"Spring"` 을 넣고 `<li>{{.}}</li>` 를 렌더링한다.
그런데 3패스의 `VAR_PATTERN` 은 `{{` 뒤에 단어 문자(`\w`)가 하나 이상 있어야 매치되고, `.` 은 단어 문자가 아니다.
그래서 `{{.}}` 는 안쪽 `render` 에서도, 바깥 `render` 에서도 바뀌지 않고 글자 그대로 남는다.
원본 주석의 의도(`<li>Java</li><li>Spring</li>`)와 다르다.
근거: 2-summary 「어디서 틀리나 2」 · 「동작 방식 (4)」.

### 3. `": 노트북"` — 바깥 키는 빈 문자열이 된다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)

```text
: 노트북
```

**왜 그런가**
항목이 `Map` 이므로 `render(inner, item)` 으로 그 항목 `Map` 만 컨텍스트가 된다.
`{{customerName}}` 은 항목 `Map` 에 없어 `resolveValue` 가 `null` 을 돌려주고, 빈 문자열로 바뀐다.
`{{productName}}` 은 항목 `Map` 에 있어 `노트북` 이 된다.
근거: 2-summary 「어디서 틀리나 3」 · 「동작 방식 (2)」.

### 4. `<ul>` · `</ul>` 은 빈 채로 남고 「태그 없음」도 나온다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)

```text
<div class="card">
  <h2>빈 카드</h2>
  <p>태그가 없는 카드</p>
  <ul>
  </ul>
    <p>태그 없음</p>
</div>
```

**왜 그런가**
`<ul>` 과 `</ul>` 은 섹션 바깥에 적힌 글이라 늘 남는다.
1패스의 `{{#tags}}…{{/tags}}` 는 빈 `List` 를 돌므로 항목이 없어 빈 문자열이 된다.
2패스의 `{{^tags}}…{{/tags}}` 는 빈 `List` 를 「없다」로 보므로 `    <p>태그 없음</p>\n` 이 남는다.
근거: 2-summary 「동작 방식 (2)」 · 「동작 방식 (3)」.

### 5. 섹션 안 변수는 항목마다 다른 컨텍스트로 채워야 하기 때문이다

변수를 먼저 바꾸면 `{{productName}}` 같은 섹션 안 변수가 바깥 컨텍스트에서 찾아지고, 그곳에는 그 키가 없어 빈 문자열이 된다.
그 뒤 섹션을 펼쳐도 채울 자리가 이미 사라져, 상품 줄마다 이름 · 수량 · 가격 자리가 빈 채로 찍힌다(`  -  x 개 (원)`).
섹션을 먼저 펼치면, 섹션 안쪽은 재귀 `render` 에서 항목 `Map`(또는 `"."` 을 넣은 복사본)을 컨텍스트로 삼아 채워진다.
바깥에 남은 변수만 마지막 3패스에서 바깥 컨텍스트로 채운다.
근거: 2-summary 「동작 방식 (1)」.

### 6. 바꿀 글 안의 `$` · `\` 가 특수 문자로 읽히지 않게 하려고

`appendReplacement` 는 바꿀 글의 `$` 를 그룹 참조(`$1` 등)로, `\` 를 이스케이프 문자로 읽는다.
가격이나 사용자 입력에 `$` · `\` 가 섞이면 예외가 나거나 엉뚱한 글자가 들어갈 수 있다.
`Matcher.quoteReplacement` 가 그 문자들을 이스케이프해 값이 글자 그대로 들어가게 한다.
이것은 정규식 치환용 이스케이프이지 HTML 이스케이프가 아니다.
근거: 2-summary 「동작 방식 (5)」 · 「어디서 틀리나 1」.

### 7. 바깥 섹션이 안쪽 닫는 태그에서 끝나 버린다

섹션 정규식은 비탐욕 `.*?` 라서 `{{#a}}` 뒤 가장 가까운 `{{/b}}` 에서 섹션을 끝낸다.
그래서 안쪽 글은 `X{{#b}}Y` 가 되고, `{{#b}}` 는 닫는 짝이 없어 매치되지 않는다.
뒤쪽 `Z{{/a}}` 는 아무 섹션에도 속하지 않는다.
`{{#b}}` · `{{/a}}` 는 `#` · `/` 가 단어 문자가 아니라 변수 패턴에도 걸리지 않으므로 글자 그대로 결과에 남는다.
닫는 태그 이름도 비교하지 않으므로 `{{#a}}…{{/zzz}}` 같은 잘못도 오류 없이 지나간다.
근거: 2-summary 「어디서 틀리나 4」 · 「문법 — 형태와 규칙」.

### 8. 둘 다 빈 문자열이 된다

`{{#k}}` 는 값이 `List` 이거나 `Boolean` `true` 일 때만 펼치므로, 문자열이면 빈 문자열이 된다.
`{{^k}}` 는 값이 `null` · `false` · 빈 `List` 일 때만 펼치므로, `null` 이 아닌 문자열이면 역시 빈 문자열이 된다.
그래서 조건 섹션에는 `Boolean` 을 넣어야 `if / else` 짝이 제대로 갈린다.
근거: 2-summary 「어디서 틀리나 5」.

### 9. 3단계(변수 치환)에서 값을 HTML 이스케이프한다

이 엔진은 값을 HTML 이스케이프하지 않으므로 `<script>` 가 그대로 HTML 에 박힌다.
3단계에서 `value.toString()` 을 `quoteReplacement` 에 넘기기 전에 `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`, `'` → `&#39;` 로 바꾼다.
`&` 를 맨 먼저 바꿔야 새로 만든 `&lt;` 의 `&` 가 다시 바뀌지 않는다.
`quoteReplacement` 는 정규식용이라 이 일을 대신하지 못한다.
섹션 안 변수도 재귀 `render` 의 3단계를 지나므로 같은 자리에서 함께 막힌다(원본에 근거 없음 — 추론).
근거: 2-summary 「어디서 틀리나 1」, 원본 팁 「XSS 방지를 위해 HTML 출력 시 반드시 이스케이프」.

### 10. 계산은 Java 가, 템플릿은 「어디에 놓나」만 맡는다

logic-less 템플릿에는 더하기 · 비교 · 숫자 형식 지정 같은 식이 없다.
이 엔진도 값의 유무(`{{#}}` · `{{^}}`)와 목록 반복만 안다.
그래서 합계 · 천 단위 쉼표는 Java 코드에서 미리 만들어 `"1,479,000"` 으로 넘기고, 할인 여부도 미리 정한 `Boolean` 으로 넘긴다.
원본 팁은 이런 간단한 템플릿에 Mustache 가 맞고, Spring MVC 의 화면에는 Thymeleaf 가 기본이라고 대비한다.
근거: 2-summary 「어디서 틀리나 7」.

## 실습 정답

### 실습 1. Mustache 스타일 템플릿 엔진을 정규식으로 만들고 인사 · 메일 · 카드를 렌더링하기

**요구 조건 → 정답 코드의 자리**

| 요구 조건 | 정답 코드 |
|---|---|
| 1. 변수 패턴 | `VAR_PATTERN` (`\\{\\{\\s*(\\w+(?:\\.\\w+)*)\\s*\\}\\}`) |
| 2. 섹션 패턴 | `SECTION_PATTERN` (`Pattern.DOTALL`, `(.*?)`) |
| 3. 반전 섹션 패턴 | `INVERTED_PATTERN` |
| 4. 섹션의 값 꺼내기 | `sectionMatcher.group(1)` · `context.get(key)` |
| 5. `List` 반복, `Map` 항목 / `"."` 항목 | `value instanceof List<?> list` · `item instanceof Map` · `itemCtx.put(".", item)` |
| 6. `Boolean` `true` 한 번 | `value instanceof Boolean bool && bool` |
| 7. 그 밖은 `""` | 빈 `StringBuilder replacement` 를 그대로 씀 |
| 8. 이스케이프 후 붙이기 · 꼬리 | `Matcher.quoteReplacement` · `appendReplacement` · `appendTail` |
| 9. 반전 섹션 판단 | `value == null \|\| (… !bool) \|\| (… list.isEmpty())` |
| 10. 변수 치환 · `null` → `""` | `varMatcher` 루프 · `value != null ? value.toString() : ""` |
| 11. `"."` 키 | `resolveValue` 의 `".".equals(key)` |
| 12. 점 표기법 | `key.split("\\.")` · `current instanceof Map<?, ?> map` · `return null` |
| 13. 인사말 | `main` 의 `Map.of("name", "홍길동", "company", "테크컴퍼니")` |
| 14. 주문 메일 | `emailCtx` (`HashMap`) · `items` |
| 15. 카드 두 장 | `cardCtx` · `noTagCtx` |

**정답 코드** — study-practice 의 줄 단위 주석판이다(코드 동작은 원본 예제와 같다).

`java/java-data-processing/reference/template-engine.java`

```java
// [데이터 처리 & 유틸] Template Engine (템플릿 엔진)
// 설명: 동적 문자열 생성을 위한 템플릿 엔진 패턴. 직접 구현, Mustache/Thymeleaf 개념
// 팁: Thymeleaf는 Spring MVC의 기본 템플릿 엔진이고, Mustache는 로직이 없는(logic-less) 간단한 템플릿에 적합하다. 이메일 발송, PDF 생성, 코드 생성 등에 템플릿 엔진을 활용할 수 있다. XSS 방지를 위해 HTML 출력 시 반드시 이스케이프 처리해야 한다.

// === Template Engine: 간단한 템플릿 엔진 직접 구현 ===

// Map / List 등 표준 컬렉션
import java.util.*;
// 정규식 (Pattern, Matcher)으로 템플릿 파싱
import java.util.regex.*;
// 함수형 인터페이스 (확장 시 사용 가능)
import java.util.function.Function;

// 간단한 Mustache 스타일 템플릿 엔진
// 지원 문법: {{var}}, {{#section}}...{{/section}}, {{^inverted}}...{{/inverted}}
class SimpleTemplateEngine {
    // 변수 패턴: {{name}} 또는 {{user.name}} (점 표기법 지원)
    private static final Pattern VAR_PATTERN = Pattern.compile("\\{\\{\\s*(\\w+(?:\\.\\w+)*)\\s*\\}\\}");
    // 반복 섹션 패턴: {{#items}}...{{/items}}
    // DOTALL: 점(.)이 개행문자도 매칭하도록
    private static final Pattern SECTION_PATTERN = Pattern.compile(
        "\\{\\{#(\\w+)\\}\\}(.*?)\\{\\{/(\\w+)\\}\\}", Pattern.DOTALL);
    // 반전 섹션 패턴: {{^empty}}...{{/empty}} (값이 없거나 false일 때만 출력)
    private static final Pattern INVERTED_PATTERN = Pattern.compile(
        "\\{\\{\\^(\\w+)\\}\\}(.*?)\\{\\{/(\\w+)\\}\\}", Pattern.DOTALL);

    // 템플릿 + 컨텍스트(변수 맵) → 결과 문자열
    @SuppressWarnings("unchecked")
    public String render(String template, Map<String, Object> context) {
        String result = template;

        // 1. 반복 섹션 처리: {{#items}}...{{/items}}
        // List면 항목마다 반복, Boolean true면 한 번만 렌더링
        Matcher sectionMatcher = SECTION_PATTERN.matcher(result);
        StringBuffer sb = new StringBuffer();
        while (sectionMatcher.find()) {
            String key = sectionMatcher.group(1);
            String inner = sectionMatcher.group(2);
            Object value = context.get(key);

            StringBuilder replacement = new StringBuilder();
            // Java 16+ 패턴 매칭: instanceof + 변수 바인딩 동시
            if (value instanceof List<?> list) {
                for (Object item : list) {
                    if (item instanceof Map) {
                        // 항목이 Map이면 그 자체를 새 컨텍스트로 사용
                        replacement.append(render(inner, (Map<String, Object>) item));
                    } else {
                        // 단순 값(문자열 등)은 "."으로 참조
                        Map<String, Object> itemCtx = new HashMap<>(context);
                        itemCtx.put(".", item);
                        replacement.append(render(inner, itemCtx));
                    }
                }
            } else if (value instanceof Boolean bool && bool) {
                // Boolean true면 한 번만 출력
                replacement.append(render(inner, context));
            }
            // appendReplacement는 $와 \를 특수 처리하므로 quoteReplacement로 이스케이프
            sectionMatcher.appendReplacement(sb, Matcher.quoteReplacement(replacement.toString()));
        }
        sectionMatcher.appendTail(sb);
        result = sb.toString();

        // 2. 반전 섹션: {{^empty}}...{{/empty}} (값이 없거나 false일 때)
        // 빈 컬렉션, false, null일 때만 출력 (빈 상태 메시지 등에 유용)
        Matcher invertedMatcher = INVERTED_PATTERN.matcher(result);
        sb = new StringBuffer();
        while (invertedMatcher.find()) {
            String key = invertedMatcher.group(1);
            String inner = invertedMatcher.group(2);
            Object value = context.get(key);

            String replacement = "";
            // null / Boolean false / 빈 List만 truthy 아님으로 판단
            if (value == null || (value instanceof Boolean bool && !bool)
                || (value instanceof List<?> list && list.isEmpty())) {
                replacement = render(inner, context);
            }
            invertedMatcher.appendReplacement(sb, Matcher.quoteReplacement(replacement));
        }
        invertedMatcher.appendTail(sb);
        result = sb.toString();

        // 3. 변수 치환: {{name}}, {{user.name}}
        // 함정: HTML 출력 시 이 단계에서 이스케이프 처리해야 XSS 방지
        Matcher varMatcher = VAR_PATTERN.matcher(result);
        sb = new StringBuffer();
        while (varMatcher.find()) {
            String key = varMatcher.group(1);
            Object value = resolveValue(key, context);
            varMatcher.appendReplacement(sb, Matcher.quoteReplacement(
                value != null ? value.toString() : ""));
        }
        varMatcher.appendTail(sb);
        return sb.toString();
    }

    // 점 표기법 해석: "user.name" → context.get("user").get("name")
    @SuppressWarnings("unchecked")
    private Object resolveValue(String key, Map<String, Object> context) {
        // "."은 현재 항목을 의미 (반복 섹션 내부에서 사용)
        if (".".equals(key)) return context.get(".");

        String[] parts = key.split("\\.");
        Object current = context;
        for (String part : parts) {
            if (current instanceof Map<?, ?> map) {
                current = map.get(part);
            } else {
                // 중간에 Map이 아니면 해석 불가 → null
                return null;
            }
        }
        return current;
    }
}

public class TemplateEngineDemo {
    public static void main(String[] args) {
        SimpleTemplateEngine engine = new SimpleTemplateEngine();

        // 1. 기본 변수 치환
        System.out.println("=== 기본 템플릿 ===");
        // Map.of: 불변 Map 생성 (Java 9+)
        String greeting = engine.render(
            "안녕하세요, {{name}}님! {{company}}에 오신 것을 환영합니다.",
            Map.of("name", "홍길동", "company", "테크컴퍼니")
        );
        System.out.println(greeting);

        // 2. 이메일 템플릿 (반복 + 조건)
        // 실제 이메일 발송 시 자주 쓰이는 패턴
        System.out.println("\n=== 이메일 템플릿 ===");
        String emailTemplate = """
            주문 확인 메일
            ==============
            고객명: {{customerName}}
            주문번호: {{orderId}}

            주문 상품:
            {{#items}}  - {{productName}} x {{quantity}}개 ({{price}}원)
            {{/items}}
            {{#hasDiscount}}할인 적용: {{discountRate}}%
            {{/hasDiscount}}{{^hasDiscount}}할인 없음
            {{/hasDiscount}}
            총 금액: {{totalAmount}}원
            감사합니다!
            """;

        // 반복 항목 데이터: List<Map>
        List<Map<String, Object>> items = List.of(
            Map.of("productName", "노트북", "quantity", 1, "price", "1500000"),
            Map.of("productName", "마우스", "quantity", 2, "price", "35000"),
            Map.of("productName", "키보드", "quantity", 1, "price", "89000")
        );

        // LinkedHashMap 대신 HashMap 사용 (put으로 채워나감)
        Map<String, Object> emailCtx = new HashMap<>();
        emailCtx.put("customerName", "김영희");
        emailCtx.put("orderId", "ORD-2024-0042");
        emailCtx.put("items", items);
        emailCtx.put("hasDiscount", true);
        emailCtx.put("discountRate", "10");
        emailCtx.put("totalAmount", "1,479,000");

        System.out.println(engine.render(emailTemplate, emailCtx));

        // 3. HTML 템플릿
        // 함정: 실제 HTML 렌더링 시 사용자 입력은 반드시 HTML 이스케이프해야 XSS 방지
        System.out.println("=== HTML 템플릿 ===");
        String htmlTemplate = """
            <div class="card">
              <h2>{{title}}</h2>
              <p>{{description}}</p>
              <ul>
            {{#tags}}    <li>{{.}}</li>
            {{/tags}}  </ul>
            {{^tags}}    <p>태그 없음</p>
            {{/tags}}</div>
            """;

        Map<String, Object> cardCtx = new HashMap<>();
        cardCtx.put("title", "Spring Boot 3.0");
        cardCtx.put("description", "최신 스프링 부트 가이드");
        cardCtx.put("tags", List.of("Java", "Spring", "Backend"));
        System.out.println(engine.render(htmlTemplate, cardCtx));

        // 태그 없는 경우 → 반전 섹션({{^tags}}) 활성화
        Map<String, Object> noTagCtx = new HashMap<>();
        noTagCtx.put("title", "빈 카드");
        noTagCtx.put("description", "태그가 없는 카드");
        noTagCtx.put("tags", List.of());
        System.out.println(engine.render(htmlTemplate, noTagCtx));
    }
}
```

원본 예제의 조각(study-site 항목 데이터) — 위 정답 코드가 원본의 줄 · 주석을 고쳐 써서 원본의 줄 가운데 글에 없는 것이 있다. 원본 그대로 싣는다:

```java
// === Template Engine: 간단한 템플릿 엔진 직접 구현 ===

import java.util.*;
import java.util.regex.*;
import java.util.function.Function;

// 간단한 Mustache 스타일 템플릿 엔진
class SimpleTemplateEngine {
    private static final Pattern VAR_PATTERN = Pattern.compile("\\{\\{\\s*(\\w+(?:\\.\\w+)*)\\s*\\}\\}");
    private static final Pattern SECTION_PATTERN = Pattern.compile(
        "\\{\\{#(\\w+)\\}\\}(.*?)\\{\\{/(\\w+)\\}\\}", Pattern.DOTALL);
    private static final Pattern INVERTED_PATTERN = Pattern.compile(
        "\\{\\{\\^(\\w+)\\}\\}(.*?)\\{\\{/(\\w+)\\}\\}", Pattern.DOTALL);

    @SuppressWarnings("unchecked")
    public String render(String template, Map<String, Object> context) {
        String result = template;

        // 1. 반복 섹션 처리: {{#items}}...{{/items}}
        Matcher sectionMatcher = SECTION_PATTERN.matcher(result);
        StringBuffer sb = new StringBuffer();
        while (sectionMatcher.find()) {
            String key = sectionMatcher.group(1);
            String inner = sectionMatcher.group(2);
            Object value = context.get(key);

            StringBuilder replacement = new StringBuilder();
            if (value instanceof List<?> list) {
                for (Object item : list) {
                    if (item instanceof Map) {
                        replacement.append(render(inner, (Map<String, Object>) item));
                    } else {
                        Map<String, Object> itemCtx = new HashMap<>(context);
                        itemCtx.put(".", item);
                        replacement.append(render(inner, itemCtx));
                    }
                }
            } else if (value instanceof Boolean bool && bool) {
                replacement.append(render(inner, context));
            }
            sectionMatcher.appendReplacement(sb, Matcher.quoteReplacement(replacement.toString()));
        }
        sectionMatcher.appendTail(sb);
        result = sb.toString();

        // 2. 반전 섹션: {{^empty}}...{{/empty}} (값이 없거나 false일 때)
        Matcher invertedMatcher = INVERTED_PATTERN.matcher(result);
        sb = new StringBuffer();
        while (invertedMatcher.find()) {
            String key = invertedMatcher.group(1);
            String inner = invertedMatcher.group(2);
            Object value = context.get(key);

            String replacement = "";
            if (value == null || (value instanceof Boolean bool && !bool)
                || (value instanceof List<?> list && list.isEmpty())) {
                replacement = render(inner, context);
            }
            invertedMatcher.appendReplacement(sb, Matcher.quoteReplacement(replacement));
        }
        invertedMatcher.appendTail(sb);
        result = sb.toString();

        // 3. 변수 치환: {{name}}, {{user.name}}
        Matcher varMatcher = VAR_PATTERN.matcher(result);
        sb = new StringBuffer();
        while (varMatcher.find()) {
            String key = varMatcher.group(1);
            Object value = resolveValue(key, context);
            varMatcher.appendReplacement(sb, Matcher.quoteReplacement(
                value != null ? value.toString() : ""));
        }
        varMatcher.appendTail(sb);
        return sb.toString();
    }

    @SuppressWarnings("unchecked")
    private Object resolveValue(String key, Map<String, Object> context) {
        if (".".equals(key)) return context.get(".");

        String[] parts = key.split("\\.");
        Object current = context;
        for (String part : parts) {
            if (current instanceof Map<?, ?> map) {
                current = map.get(part);
            } else {
                return null;
            }
        }
        return current;
    }
}

public class TemplateEngineDemo {
    public static void main(String[] args) {
        SimpleTemplateEngine engine = new SimpleTemplateEngine();

        // 1. 기본 변수 치환
        System.out.println("=== 기본 템플릿 ===");
        String greeting = engine.render(
            "안녕하세요, {{name}}님! {{company}}에 오신 것을 환영합니다.",
            Map.of("name", "홍길동", "company", "테크컴퍼니")
        );
        System.out.println(greeting);

        // 2. 이메일 템플릿 (반복 + 조건)
        System.out.println("\n=== 이메일 템플릿 ===");
        String emailTemplate = """
            주문 확인 메일
            ==============
            고객명: {{customerName}}
            주문번호: {{orderId}}
            
            주문 상품:
            {{#items}}  - {{productName}} x {{quantity}}개 ({{price}}원)
            {{/items}}
            {{#hasDiscount}}할인 적용: {{discountRate}}%
            {{/hasDiscount}}{{^hasDiscount}}할인 없음
            {{/hasDiscount}}
            총 금액: {{totalAmount}}원
            감사합니다!
            """;

        List<Map<String, Object>> items = List.of(
            Map.of("productName", "노트북", "quantity", 1, "price", "1500000"),
            Map.of("productName", "마우스", "quantity", 2, "price", "35000"),
            Map.of("productName", "키보드", "quantity", 1, "price", "89000")
        );

        Map<String, Object> emailCtx = new HashMap<>();
        emailCtx.put("customerName", "김영희");
        emailCtx.put("orderId", "ORD-2024-0042");
        emailCtx.put("items", items);
        emailCtx.put("hasDiscount", true);
        emailCtx.put("discountRate", "10");
        emailCtx.put("totalAmount", "1,479,000");

        System.out.println(engine.render(emailTemplate, emailCtx));

        // 3. HTML 템플릿
        System.out.println("=== HTML 템플릿 ===");
        String htmlTemplate = """
            <div class="card">
              <h2>{{title}}</h2>
              <p>{{description}}</p>
              <ul>
            {{#tags}}    <li>{{.}}</li>
            {{/tags}}  </ul>
            {{^tags}}    <p>태그 없음</p>
            {{/tags}}</div>
            """;

        Map<String, Object> cardCtx = new HashMap<>();
        cardCtx.put("title", "Spring Boot 3.0");
        cardCtx.put("description", "최신 스프링 부트 가이드");
        cardCtx.put("tags", List.of("Java", "Spring", "Backend"));
        System.out.println(engine.render(htmlTemplate, cardCtx));

        // 태그 없는 경우
        Map<String, Object> noTagCtx = new HashMap<>();
        noTagCtx.put("title", "빈 카드");
        noTagCtx.put("description", "태그가 없는 카드");
        noTagCtx.put("tags", List.of());
        System.out.println(engine.render(htmlTemplate, noTagCtx));
    }
}
```

**실행 결과** — 실행하지 않음 — Java 예제는 이 문서를 만들 때 컴파일 · 실행하지 않았다(JDK 로 돌려 확인한다).

**풀이 요점**
- 세 패스는 각각 `find` → `appendReplacement` → `appendTail` 의 같은 꼴을 되풀이하고, 다음 패스는 앞 패스의 결과 위에서 돈다.
- 섹션 안쪽은 `render` 를 재귀로 불러 같은 세 패스를 거치므로, 항목 컨텍스트로 변수가 채워진다.
- `{{#k}}…{{/k}}{{^k}}…{{/k}}` 짝이 `if / else` 노릇을 한다 — 메일의 할인 줄과 카드의 「태그 없음」이 그 예다.
- 태그 3개 카드의 `<li>{{.}}</li>` 는 `VAR_PATTERN` 이 `.` 을 잡지 못해 `{{.}}` 가 그대로 남는다고 읽힌다(코드를 읽어 추론한 것이다) — 원본 주석의 의도와 어긋나는 자리다.
- 이 엔진은 HTML 이스케이프를 하지 않으므로, 카드처럼 HTML 로 나갈 때는 3패스에 이스케이프를 더해야 한다.

## 실행 검증

| 무엇을 | 결과 |
|---|---|
| 예제 실행 | 실행하지 않음 — Java 예제는 이 문서를 만들 때 컴파일 · 실행하지 않았다(JDK 로 돌려 확인한다) |
| 퀴즈 · 정리 · 실습의 서술 | `claude-opus-5-5` 가 원본 재료에서 쓴 것 — **사람 검수 전** |
| 다시 볼 것 | 언어 · 라이브러리 버전이 바뀌면 「예제 실행」 |
