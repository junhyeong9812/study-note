# java/java-data-processing/07 — Template Engine (템플릿 엔진) — 질문

> 맨기억으로 먼저 답한다. 막히면 [2-summary.md](2-summary.md), 그래도 막히면 [3-answer.md](3-answer.md).\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 퀴즈

### 1. 할인 여부가 `true` 인 주문 메일의 아랫부분 (예측)

```java
// 질문용 발췌
String t = """
    {{#hasDiscount}}할인 적용: {{discountRate}}%
    {{/hasDiscount}}{{^hasDiscount}}할인 없음
    {{/hasDiscount}}
    총 금액: {{totalAmount}}원
    """;
Map<String, Object> ctx = new HashMap<>();
ctx.put("hasDiscount", true);
ctx.put("discountRate", "10");
ctx.put("totalAmount", "1,479,000");
String out = engine.render(t, ctx);
```

- `out` 에 「할인 없음」 글자가 들어가나?
- `out` 을 줄 단위로 적으면 어떤 줄들이 어떤 차례로 놓이나?

### 2. 문자열 목록을 `{{.}}` 로 늘어놓으면 (예측)

```java
// 질문용 발췌
Map<String, Object> ctx = new HashMap<>();
ctx.put("tags", List.of("Java", "Spring"));
String out = engine.render("<ul>{{#tags}}<li>{{.}}</li>{{/tags}}</ul>", ctx);
```

- `out` 은 어떤 문자열인가?
- 그 결과는 원본 주석이 말한 의도와 같은가?

### 3. 반복 섹션 안에서 바깥 키를 부르면 (예측)

```java
// 질문용 발췌
Map<String, Object> ctx = new HashMap<>();
ctx.put("customerName", "김영희");
ctx.put("items", List.of(Map.of("productName", "노트북")));
String out = engine.render("{{#items}}{{customerName}}: {{productName}}{{/items}}", ctx);
```

- `out` 은 어떤 문자열인가?

### 4. 태그 목록이 비어 있는 카드 (예측)

- 원본 HTML 카드 템플릿에 `tags` 를 `List.of()` 로 넣으면 `<ul>` · `</ul>` 줄과 「태그 없음」 줄 가운데 무엇이 남나?

### 5. 섹션을 변수보다 먼저 처리하는 까닭 (왜)

- `render` 가 변수 치환을 맨 마지막에 하는 것은 왜인가?

### 6. 값을 `quoteReplacement` 로 감싸는 까닭 (왜)

- 바꿀 글을 `appendReplacement` 에 바로 넘기지 않고 `Matcher.quoteReplacement` 를 거치는 것은 왜인가?

### 7. 섹션 안에 섹션을 넣었을 때 (경계)

- `{{#a}}X{{#b}}Y{{/b}}Z{{/a}}` 처럼 섹션을 겹치면 이 엔진은 어디서 깨지나?

### 8. 값이 `List` 도 `Boolean` 도 아닐 때의 두 섹션 (경계)

- 키 `k` 의 값이 문자열 `"yes"` 이면 `{{#k}}…{{/k}}` 와 `{{^k}}…{{/k}}` 는 각각 무엇을 남기나?

### 9. XSS 를 막을 자리 (연결)

- 사용자가 `title` 에 `<script>` 를 넣었을 때, 이 엔진의 어느 단계에서 무엇을 해야 막을 수 있나?

### 10. 다 계산된 금액을 넘기는 까닭과 logic-less (연결)

- 이메일 예제가 `totalAmount` 를 `"1,479,000"` 이라는 완성된 문자열로 넘기는 것은 Mustache 의 「로직 없는」 성격과 어떻게 이어지나?

## 실습

### 실습 1. Mustache 스타일 템플릿 엔진을 정규식으로 만들고 인사 · 메일 · 카드를 렌더링하기

**만들 것** — 변수 · 반복 섹션 · 반전 섹션을 지원하는 `SimpleTemplateEngine` 을 만들고, `main` 에서 인사말 · 주문 확인 메일 · HTML 카드 두 장을 렌더링해 찍는다.

**요구 조건**

1단계 — 패턴
1. `VAR_PATTERN` 은 `{{name}}` · `{{ name }}` · `{{user.name}}` 을 잡고, 키(점 표기 포함)를 그룹 1 로 꺼낸다.
2. `SECTION_PATTERN` 은 `{{#키}}` 부터 가장 가까운 `{{/키}}` 까지를 개행을 넘어 잡고, 그룹 1 = 키, 그룹 2 = 안쪽 글이다.
3. `INVERTED_PATTERN` 은 같은 꼴로 `{{^키}}…{{/키}}` 를 잡는다.

2단계 — `render` 1패스: 섹션
4. 섹션마다 `context.get(키)` 를 본다.
5. 값이 `List` 면 항목마다 안쪽 글을 `render` 로 다시 렌더링해 이어 붙인다 — 항목이 `Map` 이면 그 `Map` 을 컨텍스트로, 아니면 바깥 컨텍스트를 복사한 `HashMap` 에 키 `"."` 로 항목을 넣어 컨텍스트로 쓴다.
6. 값이 `Boolean` `true` 면 안쪽 글을 바깥 컨텍스트로 한 번 렌더링한다.
7. 그 밖의 값이면 섹션을 빈 문자열로 바꾼다.
8. 바꿀 글은 `Matcher.quoteReplacement` 로 감싸 `appendReplacement` 로 붙이고, 끝에 `appendTail` 로 남은 글을 붙인다.

3단계 — `render` 2패스: 반전 섹션
9. 1패스의 결과 위에서, 값이 `null` · `Boolean` `false` · 빈 `List` 일 때만 안쪽 글을 렌더링하고, 아니면 빈 문자열로 바꾼다.

4단계 — `render` 3패스: 변수와 `resolveValue`
10. 2패스의 결과 위에서 변수 자리를 `resolveValue` 의 값으로 바꾸되, 값이 `null` 이면 빈 문자열, 아니면 `toString()` 을 넣는다.
11. `resolveValue` 는 키가 `"."` 이면 `context.get(".")` 을 돌려준다.
12. 그 밖에는 키를 점으로 쪼개 `Map` 을 따라 내려가고, 중간에 `Map` 이 아니면 `null` 을 돌려준다.

5단계 — `main`
13. 「=== 기본 템플릿 ===」 아래에 인사말 템플릿을 `Map.of` 컨텍스트(이름 · 회사)로 렌더링해 찍는다.
14. 「=== 이메일 템플릿 ===」 아래에 주문 메일 템플릿을 고객명 · 주문번호 · 상품 3개 `List<Map>` · 할인 여부 `true` · 할인율 · 총 금액을 담은 `HashMap` 으로 렌더링해 찍는다.
15. 「=== HTML 템플릿 ===」 아래에 카드 템플릿을 태그 3개짜리 컨텍스트로 한 번, 태그가 빈 목록인 컨텍스트로 한 번 렌더링해 찍는다.

**시작 코드**

```java
import java.util.*;
import java.util.regex.*;
import java.util.function.Function;

class SimpleTemplateEngine {
    // TODO: {{name}} · {{ name }} · {{user.name}} 을 잡는 패턴 (그룹 1 = 키)
    private static final Pattern VAR_PATTERN = null;
    // TODO: {{#키}}…{{/키}} — 개행 포함, 가장 가까운 닫는 태그까지
    private static final Pattern SECTION_PATTERN = null;
    // TODO: {{^키}}…{{/키}}
    private static final Pattern INVERTED_PATTERN = null;

    @SuppressWarnings("unchecked")
    public String render(String template, Map<String, Object> context) {
        String result = template;

        // TODO 1패스: 섹션 — List 는 항목마다, Boolean true 는 한 번, 그 밖은 ""

        // TODO 2패스: 반전 섹션 — null · false · 빈 List 일 때만 안쪽 글

        // TODO 3패스: 변수 치환 — resolveValue, null 이면 ""

        return result;
    }

    @SuppressWarnings("unchecked")
    private Object resolveValue(String key, Map<String, Object> context) {
        // TODO: "." 처리, 점으로 쪼개 Map 을 따라 내려가기
        return null;
    }
}

public class TemplateEngineDemo {
    public static void main(String[] args) {
        SimpleTemplateEngine engine = new SimpleTemplateEngine();

        System.out.println("=== 기본 템플릿 ===");
        // TODO: "안녕하세요, {{name}}님! {{company}}에 오신 것을 환영합니다." 를
        //       name=홍길동, company=테크컴퍼니 로 렌더링해 찍는다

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
        // TODO: emailCtx (HashMap) 에 customerName=김영희, orderId=ORD-2024-0042, items,
        //       hasDiscount=true, discountRate="10", totalAmount="1,479,000" 를 넣고 렌더링해 찍는다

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
        // TODO: cardCtx — title="Spring Boot 3.0", description="최신 스프링 부트 가이드",
        //       tags=List.of("Java", "Spring", "Backend") 로 렌더링해 찍는다
        // TODO: noTagCtx — title="빈 카드", description="태그가 없는 카드",
        //       tags=List.of() 로 렌더링해 찍는다
    }
}
```

**확인 방법** — 파일 이름을 `TemplateEngineDemo.java` 로 두고 `javac TemplateEngineDemo.java` 다음 `java TemplateEngineDemo` 로 돌린다(JDK 16 이상 — 원본 주석의 패턴 매칭 기준).
인사말에 이름과 회사가 들어갔는지, 메일에 상품 세 줄과 「할인 적용: 10%」가 있고 「할인 없음」이 없는지, 빈 태그 카드에 「태그 없음」이 있는지 본다.
태그 3개 카드의 `<li>` 줄에 무엇이 찍히는지도 보고, 「어디서 틀리나」 2번과 견준다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
