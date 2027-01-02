# spring/04 — MVC 요청의 수명 — 정리 (힌트)

## 이 갈래가 쓰는 세 층

[01번](../01-bean-lifecycle-and-scopes/2-summary.md) ~ [03번](../03-proxy-based-aop-and-self-invocation/2-summary.md)은 컨테이너가 **내 객체에** 하는 일이었다 — 만들고, 넣고, 감싼다. 여기는 목록의 둘째 축이다 — **HTTP 요청 하나가 들어와 응답으로 나갈 때까지 어느 단을 어떤 차례로 지나고, 내 메서드는 그 가운데 어디서 불리는가**. 뒤의 05번(트랜잭션 관리의 실제)은 이 길 위에서 트랜잭션이 열리고 닫히는 자리를 다룬다([목록](../README.md)).

이웃한 글이 이미 다룬 것은 다시 돌리지 않고 가리킨다. 필터와 인터셉터가 **여럿일 때의 차례**와 `preHandle` 이 `false` 를 돌려줄 때는 [`cs/software-design/34`](../../../cs/software-design/34-middleware-filter-interceptor-chains/2-summary.md), 예외를 어느 경계에서 응답으로 바꿀 것인가 하는 **설계**는 [`cs/software-design/15`](../../../cs/software-design/15-error-handling-design/2-summary.md), 이 길을 **소스로** 따라가는 것은 [`opensource/spring-framework` 의 MVC 요청 처리](../../../opensource/spring-framework/architecture/webmvc-request-processing/README.md), 상태 코드의 뜻은 [`cs/network/33`](../../../cs/network/33-http-semantics/2-summary.md)이다. 이 글이 맡는 것은 **쓰는 쪽에 보이는 것**이다 — 요청이 어느 단에서 떨어지면 어떤 상태 코드가 되고, 그때 내 코드(컨트롤러 · 예외 처리 메서드 · 인터셉터)는 불리는가.

사실은 01번과 같은 세 층 — 「문서의 보장」(참조 문서와 Javadoc 의 문장) · 「구현(이 판)」(이 판의 소스가 그렇게 할 뿐인 것) · 「이 PC의 관찰」 — 에 넣는다.
이 글에는 **문서의 문장과 이 판의 동작이 어긋난 곳이 하나** 있다((7)절의 "`postHandle` 때는 응답이 이미 나갔다"). 문서와 동작을 나란히 적었다.

## 이 판

```text
Spring Framework 7.1.1 (spring-webmvc · spring-web · spring-context · spring-aop · spring-beans · spring-core · spring-expression)
Apache Tomcat 11.0.30 (tomcat-embed-core — 서블릿 컨테이너) · Jackson 3.3.1 (jackson-databind — JSON 변환기)
openjdk version "21.0.5" 2024-10-15 LTS (Temurin-21.0.5+11)
Ubuntu 24.04.5 LTS
```

Spring Boot 없이 `main` 에서 내장 Tomcat 을 띄우고 `DispatcherServlet` 하나를 `/` 에 올렸다. 설정은 `@EnableWebMvc` 다. 요청은 같은 프로세스에서 JDK 의 `HttpClient` 로 이 PC 안(루프백 주소)의 빈 포트에 보냈다. 소스는 `javac -parameters` 로 엮었다. Spring Boot 의 기본값은 Boot 4.2.1 로 따로 띄워 확인하고 그 자리에 적었다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 스레드의 번호(`exec-1`) · 객체의 번호(`controller@29414a1f`) | 실행마다 다를 수 있다 | Tomcat 과 JVM 이 붙인다. 번호에 뜻이 없다 |
| 오류 응답의 **본문** | **환경에 따라 다르다** | Framework 는 상태 코드만 정한다. 본문은 컨테이너(Tomcat 의 HTML)나 Spring Boot(`/error` 의 JSON)가 만든다((6)절) |
| 작은 본문에서 `postHandle` 이 단 헤더가 나가는가 | **판과 본문 크기에 따라 다르다** | 7.0.6 부터 변환기의 `flush` 가 버퍼를 비우지 않는다((7)절) |

출력은 표준 출력만 실었다(`2>/dev/null`). Tomcat 이 만든 HTML 오류 쪽은 길어서 `<h1>` 의 글자만 `(Tomcat 의 HTML 오류 쪽: …)` 꼴로 줄여 찍었다.

## 한눈에 — 쉽게 말하면

**요청 하나는 병원에 온 환자처럼 창구를 차례로 지난다 — 어느 창구에서 돌려보내졌는가가 상태 코드이고, 의사(내 메서드)는 그 가운데 한 칸일 뿐이다.**

| 비유 | 실체 |
|---|---|
| 건물 입구의 경비 | 서블릿 필터 — Spring MVC 밖, 서블릿 컨테이너의 것 |
| 안내 데스크 | `DispatcherServlet` — 모든 요청을 받아 아래 일을 차례로 시킨다 |
| 진료과 안내판 | 핸들러 매핑 — 이 요청을 맡을 컨트롤러 메서드(핸들러)를 찾는다 |
| 진료실 앞 간호사 | 인터셉터 — 핸들러의 앞(`preHandle`) · 뒤(`postHandle`) · 다 끝난 뒤(`afterCompletion`) |
| 접수 서류를 차트로 옮겨 적기 / 처방전 쓰기 | 인자 풀기 / 반환값 쓰기 — 메시지 변환기가 본문을 객체로, 객체를 본문으로 바꾼다 |
| 사고 창구 | 예외 해석기 — 길 위에서 난 예외를 응답으로 바꾼다 |

```text
 요청 ─▶ [필터] ─▶ DispatcherServlet
                      ├ ① 핸들러 찾기 ─────────── 못 찾으면 404 · 405 · 415 · 406 · 400
                      ├ ② 인터셉터 preHandle
                      ├ ③ 인자 풀기 ──────────── 못 풀면 400 · 415
                      ├ ④ 내 컨트롤러 메서드
                      ├ ⑤ 반환값 쓰기 ─────────── 못 쓰면 406 · 500
                      ├ ⑥ 인터셉터 postHandle        (예외가 났으면 건너뛴다)
                      ├    ①~⑥ 에서 난 예외 ─▶ 예외 해석기 ─▶ @ExceptionHandler · 상태 코드
                      └ ⑦ 인터셉터 afterCompletion
 응답 ◀─ [필터] ◀──── (해석기가 풀지 못한 예외는 여기로 나가 컨테이너가 500 을 만든다)
```

> **핸들러(handler)** — 요청 하나를 맡아 처리하는 것. 애너테이션 컨트롤러에서는 `@GetMapping` 같은 것이 붙은 **메서드 하나**다.\
> 예: `GET /orders/7` 의 핸들러는 `OrderController` 의 `@GetMapping("/orders/{id}")` 가 붙은 메서드다.

## 이 주제가 답하려는 질문

1. 요청 하나는 **어느 단을 어떤 차례로** 지나고, 단마다 실패하면 **어떤 상태 코드**가 되는가.
2. 길 위에서 난 예외는 **누가 응답으로 바꾸고**, 내 `@ExceptionHandler` 가 보지 못하는 예외는 어디서 나는가.
3. 인터셉터와 컨트롤러는 **응답이 나간 뒤 · 여러 요청이 겹칠 때** 무엇을 할 수 없는가.

## 동작 방식

### (1) ★ 요청 하나가 지나는 단

```java
// record OrderRequest(item, quantity) 는 만들어질 때 "[본문 읽기]" 를, record OrderResponse(id, item) 는 id() 가 읽힐 때 "[본문 쓰기]" 를 찍는다
@RestController class OrderController {
    @PostMapping("/orders") @ResponseStatus(HttpStatus.CREATED)
    OrderResponse create(@RequestBody OrderRequest request) {
        … "[컨트롤러]" 를 찍는다 …
        if (request.quantity() <= 0) throw new IllegalArgumentException("수량은 1 이상");
        return new OrderResponse(1L, request.item());
    }
    @ExceptionHandler(IllegalArgumentException.class) @ResponseStatus(HttpStatus.BAD_REQUEST)
    String badRequest(IllegalArgumentException failure) { … "[예외 처리]" 를 찍고 "bad: " + 메시지를 돌려준다 … }
}   // TraceFilter(서블릿 필터) · TraceInterceptor(HandlerInterceptor) 는 제 자리에서 한 줄씩 찍는다
```

```text
===== 명령: java e1.E1Trace 2>/dev/null =====
-- POST /orders {"item":"pen","quantity":2}
[필터] 앞
  [인터셉터] preHandle · 핸들러 = e1.OrderController#create[1 args]
    [본문 읽기] JSON → OrderRequest
      [컨트롤러] create(pen, 2)
    [본문 쓰기] OrderResponse → JSON
  [인터셉터] postHandle · 응답이 이미 나갔는가 false
  [인터셉터] afterCompletion · 예외 인자 = null
[필터] 뒤 · 상태 201
받은 응답: 201 · application/json · {"id":1,"item":"pen"}
-- POST /orders {"item":"pen","quantity":0}
[필터] 앞
  [인터셉터] preHandle · 핸들러 = e1.OrderController#create[1 args]
    [본문 읽기] JSON → OrderRequest
      [컨트롤러] create(pen, 0)
    [예외 처리] @ExceptionHandler — 수량은 1 이상
  [인터셉터] afterCompletion · 예외 인자 = null
[필터] 뒤 · 상태 400
받은 응답: 400 · text/plain;charset=ISO-8859-1 · bad: ??? 1 ??
```

- `DispatcherServlet` 은 서블릿 하나다. 스스로 일하지 않고 **특별한 빈**들에 시킨다. 핸들러 매핑은 "Map a request to a handler along with a list of interceptors for pre- and post-processing", 핸들러 어댑터는 "Help the DispatcherServlet to invoke a handler mapped to a request, regardless of how the handler is actually invoked" 다(문서 「Special Bean Types」). `@EnableWebMvc` 가 이 빈들을 등록한다.
- **핸들러가 정해진 뒤에** 인터셉터가 돈다. `preHandle` 이 받은 `handler` 가 이미 `OrderController#create` 다. Javadoc: "Called after HandlerMapping determined an appropriate handler object, but before HandlerAdapter invokes the handler". 그래서 맞는 핸들러가 없는 요청(404)에는 인터셉터가 돌지 않는다((6)절).
- **본문을 객체로 바꾸는 일은 `preHandle` 과 내 메서드 사이**다. 인자를 푸는 일과 반환값을 쓰는 일은 둘 다 핸들러 어댑터 안에서 일어난다. 문서: "for annotated controllers, the response can be rendered (within the HandlerAdapter) instead of returning a view"(「Processing」). `postHandle` 이 불릴 때 JSON 은 이미 써진 뒤다.
- 둘째 요청 — 내 메서드가 예외를 던지면 **`postHandle` 은 건너뛰고** 예외 해석기가 `@ExceptionHandler` 를 부른 다음 `afterCompletion` 이 돈다. `postHandle` 의 Javadoc 은 "after successful execution of a handler" 이고, `afterCompletion` 은 "Will be called on any outcome of handler execution" 이다.
- **필터는 이 길의 바깥**이다. 필터가 본 상태 코드(201 · 400)는 안에서 다 정해진 뒤의 것이다. 필터는 핸들러가 무엇인지 모르고, 인터셉터는 안다. Javadoc: "a filter gets configured in web.xml, a HandlerInterceptor in the application context". (둘째 응답의 한글이 `?` 로 깨진 것은 (4)절에서 다룬다.)

### (2) 핸들러 찾기 — 이 요청을 맡을 메서드가 있는가

```java
@RestController @RequestMapping("/items") class ItemController {
    @GetMapping("/{id}")                                       Item one(@PathVariable long id) { … }
    @GetMapping("/new")                                        Item blank() { … }
    @PutMapping("/{id}")                                       Item replace(@PathVariable long id) { … }
    @PostMapping(consumes = "application/json")                Item create(@RequestBody Item item) { … }
    @GetMapping(path = "/{id}/label", produces = "text/plain") String label(@PathVariable long id) { … }
    @GetMapping(path = "/search", params = "name") Item byName() { … }    @GetMapping(path = "/search", params = "tag") Item byTag() { … }
}
```

```text
===== 명령: java e2.E2Mapping 2>/dev/null (열다섯 줄 가운데 열둘) =====
  GET /items/42                                → 200 · {"id":42,"name":"by id"}
  GET /items/new                               → 200 · {"id":0,"name":"blank form"}
  GET /items/42/                               → 404 · (Tomcat 의 HTML 오류 쪽: HTTP Status 404 – Not Found)
  GET /products/42                             → 404 · (Tomcat 의 HTML 오류 쪽: HTTP Status 404 – Not Found)
  DELETE /items/42                             → 405 · Allow: GET, PUT · (Tomcat 의 HTML 오류 쪽: HTTP Status 405 – Method Not Allowed)
  POST /items (Content-Type: text/plain)       → 415 · Accept: application/json · (Tomcat 의 HTML 오류 쪽: HTTP Status 415 – Unsupported Media Type)
  GET /items/42/label (Accept: application/json) → 406 · Accept: text/plain · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)
  GET /items/search?name=pen                   → 200 · {"id":7,"name":"by name"}
  GET /items/search?color=red                  → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)
  GET /items/search?name=pen&tag=a             → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)
  HEAD /items/42                               → 200 · (본문 없음)
  OPTIONS /items/42                            → 200 · Allow: GET,HEAD,PUT,OPTIONS · (본문 없음)
```

- 이 글이 보는 매핑의 조건은 여섯이다 — 경로 · HTTP 메서드 · 요청 파라미터(`params`) · 헤더(`headers`) · 받는 본문의 타입(`consumes`) · 내놓는 본문의 타입(`produces`). 문서: "to match by URL, HTTP method, request parameters, headers, and media types"(「Mapping Requests」). 7.0 부터는 API 의 판(`version`)도 조건이 된다 — 여기서는 쓰지 않는다.
- **어느 조건에서 떨어졌는가가 상태 코드를 가른다.** 경로가 맞는 메서드가 없으면 404, 경로는 맞는데 HTTP 메서드가 다르면 405(쓸 수 있는 것을 `Allow` 에 싣는다), `consumes` 가 요청의 `Content-Type` 과 다르면 415, `produces` 가 `Accept` 와 다르면 406, `params` 가 맞지 않으면 400 이었다. `headers` 가 맞지 않으면 따로 가리지 않고 404 다(`RequestMappingInfoHandlerMapping.handleNoMatch` 의 소스 · 돌려 확인). 내 메서드는 하나도 불리지 않았다.
- 경로 둘이 함께 맞으면 **더 구체적인 것**이 이긴다. `/items/new` 는 `/{id}` 에도 맞지만 `blank()` 가 불렸다. 문서: "A pattern is more specific if it has a lower count of URI variables (counted as 1), single wildcards (counted as 1), and double wildcards (counted as 2)"(「Pattern Comparison」). 적은 차례와는 상관없다.
- 끝의 `/` 는 다른 경로다. 문서: "Historically Spring MVC supported trailing slash matching of URL paths. This capability was deprecated in 6.0 for security reasons and removed in 7.0"(「Filters」). 대소문자도 가린다(`/ITEMS/42` 는 404 — 같은 실행 · 이 PC의 관찰).
- `@GetMapping` 은 HEAD 도 받는다 — "support HTTP HEAD transparently for request mapping". OPTIONS 는 기본으로 `Allow` 헤더만 채워 답한다(같은 문서 「HTTP HEAD, OPTIONS」).
- **똑같은 매핑 둘은 기동 때, 겹치는 매핑 둘은 요청 때 터진다.** 두 컨트롤러에 같은 `@GetMapping("/items/{id}")` 를 두자 기동이 `IllegalStateException: Ambiguous mapping` 으로 실패했다. 한 컨트롤러에 `/books/{id}` 와 `/books/{isbn}` 을 두자 기동은 성공하고 `GET /books/1` 이 500 이었다(`Ambiguous handler methods mapped for '/books/1'` — 같은 폴더의 `E2Ambiguous`). 위의 `search?name=pen&tag=a` 가 500 인 것도 같은 까닭이다 — 두 메서드가 똑같이 맞았다.

### (3) 인자 풀기 — 요청의 글자가 메서드의 인자가 된다

```java
@GetMapping("/books/{id}") String one(@PathVariable long id)
@GetMapping("/books")      String list(@RequestParam int page, @RequestParam(defaultValue = "20") int size,
                                       @RequestParam(required = false) String sort)
@GetMapping("/plain")      String plain(String keyword, Long limit)          // 애너테이션이 없다
@GetMapping("/primitive")  String primitive(int limit)                       // 애너테이션이 없다
@PostMapping("/books")     String create(@RequestBody NewBook book)          // record NewBook(String title, int pages)
```

```text
===== 명령: java e3.E3Arguments 2>/dev/null (스물두 줄 가운데 열여섯) =====
-- @PathVariable long id
  GET /books/42                      → 200 · id=42
  GET /books/abc                     → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)  ← MethodArgumentTypeMismatchException
-- @RequestParam int page · (defaultValue="20") int size · (required=false) String sort
  GET /books?page=1                  → 200 · page=1 size=20 sort=null
  GET /books                         → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)  ← MissingServletRequestParameterException
  GET /books?page=one                → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)  ← MethodArgumentTypeMismatchException
-- 애너테이션 없는 인자: String keyword, Long limit / int limit / Filter filter
  GET /plain                         → 200 · keyword=null limit=null
  GET /primitive                     → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)  ← IllegalStateException
-- @RequestBody NewBook book
  POST {"title":"go","pages":300}    → 200 · created NewBook[title=go, pages=300]
  POST {"title":"go"                 → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)  ← HttpMessageNotReadableException
  POST {"title":"go","price":10}     → 200 · created NewBook[title=go, pages=0]
  POST (본문 없음)                       → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)  ← HttpMessageNotReadableException
  POST (Content-Type 없음)             → 415 · (Tomcat 의 HTML 오류 쪽: HTTP Status 415 – Unsupported Media Type)  ← HttpMediaTypeNotSupportedException
```

(`←` 뒤는 어느 예외가 그 상태 코드가 됐는지 보려고 예외 해석기를 하나 끼워 이름만 적은 것이다.)

- 인자를 푸는 단은 **내 메서드보다 앞**이다. 풀지 못하면 메서드는 불리지 않고 예외가 난다. 그 예외를 (5)절의 해석기가 상태 코드로 바꾼다.
- `@RequestParam` 은 **기본이 필수**다. 문서: "By default, method parameters that use this annotation are required". 없으면 400 이다. `defaultValue` 를 주거나 `required = false` 로 적으면 없어도 된다. 글자를 타입으로 바꾸지 못해도(`page=one`) 400 이다.
- **애너테이션이 없는 단순 타입 인자는 필수가 아닌 `@RequestParam` 으로 다뤄진다.** 문서: "any argument that is a simple value type … is treated as if it were annotated with @RequestParam". 없으면 `null` 이 들어온다(`/plain`). 그 인자가 기본형 `int` 면 `null` 을 넣을 수 없어 **400 이 아니라 500** 이다(`Optional int parameter 'limit' is present but cannot be translated into a null value …`). 입력이 빠진 것은 클라이언트의 잘못인데 서버 오류로 보인다. `Integer` 로 받거나 `@RequestParam` 을 적는다.
- 단순 타입이 아닌 애너테이션 없는 인자는 `@ModelAttribute` 로 다뤄진다(문서 「Method Arguments」의 "Any other argument"). `record Filter(String keyword, int limit)` 을 그렇게 받자 쿼리 파라미터로 채워졌고, 파라미터가 없으면 400 이었다(같은 실행의 `/filter` 두 줄).
- `@RequestBody` 는 본문을 메시지 변환기로 읽는다((4)절). 깨진 JSON · 빈 본문은 400 이고(타입이 다른 값 `"pages":"many"` 도 400 이었다 — 같은 실행), `Content-Type` 이 없거나 읽을 변환기가 없는 타입이면 415 다. **모르는 필드(`price`)는 조용히 버려졌고 빠진 `int` 필드는 `0` 이 됐다** — 오류가 아니다(Jackson 3.3.1 의 기본값 · 이 PC의 관찰). 빠진 값을 잡으려면 검증을 따로 건다(`@Valid` — 「더 들어가면」).
- 인자 이름으로 요청의 값을 찾으므로 **`-parameters` 로 엮어야** 한다. 빼고 엮자 `GET /books/42` 가 500 이었다 — `Name for argument of type [long] not specified, and parameter name information not available via reflection. Ensure that the compiler uses the '-parameters' flag`(돌려 확인). `@PathVariable("id")` 처럼 이름을 적으면 그 플래그가 없어도 된다.

### (4) ★ 본문을 읽고 쓰는 변환기

```java
@GetMapping("/record")  Price record() { return new Price("펜", 1200); }              // record Price(String item, int amount)
@GetMapping("/string")  String string() { return "펜 1200"; }
@GetMapping(path = "/string-utf8", produces = "text/plain;charset=UTF-8") String stringUtf8() { return "펜 1200"; }
@GetMapping("/entity")  ResponseEntity<Price> entity() { return ResponseEntity.status(202).header("X-Trace", "t1").body(new Price("펜", 1200)); }
@GetMapping("/nothing") Price nothing() { return null; }
@GetMapping("/broken")  Broken broken() { return new Broken(); }                      // getName() 이 예외를 던진다
```

```text
===== 명령: java e4.E4Converters 2>/dev/null (변환기 목록과 /map · /void 줄을 뺀 나머지) =====
-- 반환 타입마다
  GET /record                            → 200 · application/json              · {"item":"펜","amount":1200}
  GET /string                            → 200 · text/plain;charset=ISO-8859-1 · ? 1200
  GET /string-utf8                       → 200 · text/plain;charset=UTF-8      · 펜 1200
  GET /entity                            → 202 · application/json              · {"item":"펜","amount":1200}
  GET /nothing                           → 200 · (Content-Type 없음)             · (본문 없음)
-- Accept 를 바꾸면
  GET /record (Accept: application/json) → 200 · application/json              · {"item":"펜","amount":1200}
  GET /record (Accept: text/plain)       → 406 · text/html;charset=utf-8       · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)  ← HttpMediaTypeNotAcceptableException
  GET /record (Accept: application/xml)  → 406 · text/html;charset=utf-8       · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)  ← HttpMediaTypeNotAcceptableException
  GET /string (Accept: application/json) → 200 · application/json              · 펜 1200
-- 변환기가 쓰지 못하는 객체
  GET /broken                            → 500 · text/html;charset=utf-8       · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)  ← HttpMessageNotWritableException
```

- `@ResponseBody` 가 붙은 메서드의 반환값은 뷰 이름이 아니라 **본문**이다. 문서: "to have the return serialized to the response body through an HttpMessageConverter". `@RestController` 는 "nothing more than a meta-annotation marked with @Controller and @ResponseBody" 다. `ResponseEntity` 는 본문에 상태 코드와 헤더를 함께 싣는다.
- 변환기는 **목록**이고, 반환값의 타입과 `Accept` 를 보고 쓸 수 있는 변환기가 골라진다. 이 실행에 등록된 것은 일곱이었다(`ByteArray…` · `String…` · `Form…` · `Resource…` · `ResourceRegion…` · `Multipart…` · `JacksonJson…` — 같은 실행의 앞부분). `String` 은 글자 변환기가, 그 밖의 객체는 JSON 변환기가 맡았다.
- **`String` 을 돌려주면 JSON 이 아니다.** `Accept: application/json` 으로 불러도 본문은 따옴표 없는 `펜 1200` 이고 `Content-Type` 만 `application/json` 이 됐다 — JSON 으로 읽으면 깨진다. 글자를 JSON 으로 내보내려면 객체(record · `Map`)에 담는다.
- **Framework 의 글자 변환기는 기본 문자 집합이 ISO-8859-1 이다**(`StringHttpMessageConverter` 의 Javadoc). 한글이 `?` 가 된다. `produces = "text/plain;charset=UTF-8"` 로 적으면 맞게 나간다. Spring Boot 는 이 기본값을 바꾼다 — Boot 문서: "By default, strings are encoded in `UTF-8`". Boot 4.2.1 로 띄우자 같은 메서드가 `text/plain;charset=UTF-8 · 펜 1200` 이었다.
- 클라이언트가 받겠다는 타입으로 쓸 변환기가 없으면 **406** 이다. 이때 내 메서드는 **이미 돌았다** — 핸들러 찾기의 406((2)절의 `produces`)과 달리 이쪽은 반환값을 쓰다가 난다.
- **JSON 변환기는 클래스패스에 Jackson 이 있을 때만 등록된다.** 문서: "adapts to dependencies available on the classpath (for example, payload converters for JSON, XML, and others)"(「Enable MVC Configuration」). Jackson 의 jar 를 빼고 같은 클래스를 돌리자 변환기가 여섯이었고 `/record` 는 406 이었다(돌려 확인). 기동은 성공한다.
- 쓰는 도중의 예외(`/broken`)는 `HttpMessageNotWritableException` 으로 500 이다. `null` 을 돌려주면 본문 없는 200 이다.

### (5) ★ 예외가 응답이 되는 길

```java
class StockException extends RuntimeException { … }    class SoldOutException extends StockException { … }
@ResponseStatus(HttpStatus.GONE) class DiscontinuedException extends RuntimeException { }

@RestController class ShopController {                            // /shop/…
    @ExceptionHandler String local(StockException failure) { return "local StockException handler <- " + failure.getClass().getSimpleName(); }
}   // OtherController(/other/…) 에는 예외 처리 메서드가 없다
@RestControllerAdvice class GlobalAdvice {
    @ExceptionHandler @ResponseStatus(HttpStatus.CONFLICT)    String soldOut(SoldOutException failure) { return "advice SoldOutException handler"; }
    @ExceptionHandler @ResponseStatus(HttpStatus.BAD_REQUEST) String stock(StockException failure)     { return "advice StockException handler"; }
}
```

```text
===== 명령: java e5.E5Exceptions 2>/dev/null (첫 두 묶음) =====
-- 누가 고르나: 컨트롤러 안의 것 · 어드바이스 · 예외의 깊이
  GET /shop/sold-out         → 200 · local StockException handler <- SoldOutException
      afterCompletion(ex=null) | filter: returned normally
  GET /other/sold-out        → 409 · advice SoldOutException handler
      afterCompletion(ex=null) | filter: returned normally
  GET /other/stock           → 400 · advice StockException handler
      afterCompletion(ex=null) | filter: returned normally
  GET /shop/wrapped          → 200 · local StockException handler <- SoldOutException
      afterCompletion(ex=null) | filter: returned normally
-- @ExceptionHandler 가 없는 예외
  GET /shop/gone             → 410 · (Tomcat 의 HTML 오류 쪽: HTTP Status 410 – Gone)
      afterCompletion(ex=null) | filter: returned normally
  GET /shop/teapot           → 418 · (Tomcat 의 HTML 오류 쪽: HTTP Status 418 – Unknown Reason)
      afterCompletion(ex=null) | filter: returned normally
  GET /shop/unknown          → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)
      afterCompletion(ex=UnsupportedOperationException) | filter: caught ServletException(UnsupportedOperationException)
```

- 예외는 `DispatcherServlet` 이 잡아 **예외 해석기의 줄**에 차례로 넘긴다. 문서: "the DispatcherServlet delegates to a chain of HandlerExceptionResolver beans to resolve the exception and provide alternative handling, which is typically an error response". `@EnableWebMvc` 가 셋을 이 차례로 둔다 — `@ExceptionHandler` 를 찾는 것 · `@ResponseStatus` 를 읽는 것 · Spring MVC 자신의 예외를 상태 코드로 바꾸는 것(`WebMvcConfigurationSupport` 의 Javadoc 이 적은 "this chain of exception resolvers" 의 차례. 소스도 그 차례로 더한다).
- **컨트롤러 안의 것이 어드바이스보다 먼저다.** `/shop/sold-out` 의 예외는 `SoldOutException` 이고 어드바이스에 꼭 맞는 메서드가 있는데도, 그 컨트롤러 안의 상위 타입(`StockException`) 메서드가 골라졌다. 문서: "Global @ExceptionHandler methods, from an @ControllerAdvice, are applied after local ones, from the @Controller". "더 꼭 맞는 타입"은 **한 클래스 안에서만** 견준다. 예외 처리 메서드가 없는 `OtherController` 에서는 어드바이스 안에서 가까운 타입이 골라졌다(409 와 400).
- **감싸인 예외도 맞는다.** `/shop/wrapped` 는 `IllegalStateException` 안에 `SoldOutException` 을 넣어 던진 것인데 `StockException` 메서드가 불렸고, 인자로는 안쪽의 예외가 들어왔다. 문서: "As of 5.3, this can match at arbitrary cause levels".
- `@ExceptionHandler` 가 없으면 다음 해석기로 간다. 예외 클래스에 단 `@ResponseStatus` 와 `ResponseStatusException` 은 그 상태 코드가 된다(410 · 418). 본문은 Spring 이 만들지 않았다 — Tomcat 의 HTML 이다.
- **아무 해석기도 풀지 못한 예외는 서블릿 밖으로 나간다.** 문서: "if the exception remains at the end, it is allowed to bubble up to the Servlet container". 필터가 `ServletException` 에 싸인 그 예외를 받았고, 컨테이너가 500 을 만들었다.
- **`afterCompletion` 의 예외 인자는 해석기가 푼 예외면 `null` 이다.** Javadoc: "this does not include exceptions that have been handled through an exception resolver". 위에서 값이 들어온 것은 `/shop/unknown` 하나다. "인자가 `null` 이면 성공"으로 세는 인터셉터는 400 · 409 를 성공으로 센다. 실패를 세려면 `response.getStatus()` 를 본다.
- 예외 처리 메서드가 **스스로 예외를 던지면** 그 해석기는 못 푼 것으로 치고 넘어가, 처음의 예외가 그대로 밖으로 나갔다(500 · `afterCompletion(ex=ArithmeticException)` — 같은 실행의 마지막 묶음).

### (6) 컨트롤러 메서드 밖에서 난 예외와 마지막 오류 쪽

(5)절과 같은 실행이다. 어드바이스에는 `SecurityException` · `NoHandlerFoundException` · `HttpRequestMethodNotSupportedException` 을 받는 메서드도 있다.

```text
===== 명령: java e5.E5Exceptions 2>/dev/null (셋째 묶음) =====
-- 컨트롤러 메서드 밖에서 난 예외
  GET /nowhere               → 404 · advice 404 handler <- /nowhere
      | filter: returned normally
  DELETE /shop/stock         → 405 · advice 405 handler <- DELETE
      | filter: returned normally
  GET /shop/blocked          → 403 · advice SecurityException handler <- from preHandle
      | filter: returned normally
  GET /shop/broken           → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)
      afterCompletion(ex=null) | filter: returned normally
  GET /filter-fails          → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)
```

- `@ExceptionHandler` 는 **`DispatcherServlet` 안에서 난 예외면** 컨트롤러 메서드 밖의 것도 받는다. 핸들러를 찾지 못한 404 · 405, 인터셉터의 `preHandle` 이 던진 예외, 인자를 풀다 난 예외, 반환값을 쓰다 난 예외가 모두 같은 해석기의 줄로 간다. `afterCompletion` 이 던진 예외만은 줄로 가지 않고 로그로 남고 끝난다(`HandlerExecutionChain.triggerAfterCompletion` 의 소스). 문서: "If an exception occurs during request mapping or is thrown from a request handler". 어드바이스는 "any @Controller or any other handler" 의 예외를 받는다(5.3부터).
- 404 가 예외로 오는 것은 6.1 부터의 기본값이다. 문서: "As of 6.1, this property is set to true and deprecated"(`throwExceptionIfNoHandlerFound`). 이때는 핸들러가 없으므로 **인터셉터가 한 줄도 돌지 않았다**(첫 두 요청의 둘째 줄에 `afterCompletion` 이 없다). 인터셉터에 둔 기록이나 인증은 이런 404 에 걸리지 않는다. **Spring Boot 의 기본값에서는 다르다** — 정적 파일을 찾는 핸들러가 나머지 경로를 모두 맡으므로(`ResourceHttpRequestHandler`), 없는 경로의 요청에도 인터셉터가 돌고 404 는 그 핸들러 안에서 났다(Boot 4.2.1 로 돌려 확인. `spring.web.resources.add-mappings=false` 를 주자 돌지 않았다).
- `preHandle` 이 예외를 던진 인터셉터의 `afterCompletion` 은 불리지 않는다. Javadoc: "Will only be called if this interceptor's preHandle method has successfully completed and returned true".
- `/shop/broken` 은 JSON 을 쓰다 난 예외다. 이 어드바이스에는 맞는 메서드가 없어 셋째 해석기가 500 으로 바꿨다. 해석기가 풀었으므로 `afterCompletion` 의 인자는 `null` 이다. `Exception` 을 받는 메서드를 두면 이것도 어드바이스가 받는다(질문 6번의 소스).
- **필터에서 난 예외는 `@ExceptionHandler` 가 보지 못한다**(`/filter-fails`). 필터는 `DispatcherServlet` 보다 바깥이다. 필터에서 인증 · 토큰을 검사하다 던진 예외는 어드바이스의 응답 꼴을 따르지 않는다. 필터 안에서 직접 응답을 쓰거나, 필터가 잡아 해석기에 넘기게 한다.

해석기가 상태 코드만 정하고 본문을 쓰지 않은 응답, 그리고 끝까지 풀리지 않은 예외의 **본문은 누가 만드는가**.

```text
===== 명령: java e8.E8Boot 2>/dev/null (첫 실행 — Spring Boot 4.2.1 의 기본값. /record · /string 줄을 뺐다) =====
  GET /page     → 400 · application/json · {"timestamp":"…","status":400,"error":"Bad Request","path":"/page"}
  GET /nowhere  → 404 · application/json · {"timestamp":"…","status":404,"error":"Not Found","path":"/nowhere"}
  GET /unknown  → 500 · application/json · {"timestamp":"…","status":500,"error":"Internal Server Error","path":"/unknown"}
  GET /unknown  (Accept: text/html) → 500 · text/html;charset=UTF-8 · <html><body><h1>Whitelabel Error Page</h1><p>This application has no explicit mapping for /error, so you are seeing this as a fallback.</p><div id='created'>Sat Jan 02 15…
```

- Framework 만으로는 **컨테이너의 오류 쪽**이다. 문서: "Servlet containers can render a default error page in HTML"(「Container Error Page」). 위의 모든 `(Tomcat 의 HTML 오류 쪽 …)` 이 그것이다. JSON API 에 HTML 이 섞여 나간다.
- Spring Boot 는 `/error` 를 컨테이너의 오류 쪽으로 등록해 둔다. Boot 문서: "Spring Boot provides an `/error` mapping that handles all errors in a sensible way" — 그리고 그것을 서블릿 컨테이너의 전역 오류 쪽으로 등록한다고 적는다. 컨테이너가 그 경로로 **요청을 한 번 더** 보내고, 그 답이 위의 JSON(브라우저에는 HTML)이다. 흔히 보는 `timestamp` · `status` · `error` · `path` 의 꼴은 Framework 가 아니라 Boot 의 것이다(`timestamp` 의 값은 `…` 로 가렸다).
- 내 오류 꼴로 통일하려면 어드바이스에 `Exception` 을 받는 메서드를 두거나 `ResponseEntityExceptionHandler` 를 상속한다. 뒤쪽은 Spring MVC 자신의 예외를 RFC 9457 의 꼴로 내보낸다(문서 「Error Responses」). Boot 에서 `spring.mvc.problemdetails.enabled=true` 를 주자 `/page` 가 `application/problem+json · {"detail":"Required parameter 'page' is not present.","status":400,"title":"Bad Request"}` 이 됐고, `/unknown`(내 예외)은 그대로 `/error` 의 JSON 이었다(같은 실행의 둘째).

### (7) 인터셉터의 세 자리와 이미 나간 응답

```java
// HeaderInterceptor — preHandle 이 X-Pre 를, postHandle 이 X-Post 를, afterCompletion 이 X-After 를 단다(뒤의 둘은 isCommitted 도 찍는다)
// HeaderAdvice implements ResponseBodyAdvice<Object> (@ControllerAdvice) — beforeBodyWrite 가 본문을 쓰기 직전에 X-Advice 를 단다
// /small 은 본문 28자, /large 는 2만 자쯤, /fail 은 예외를 던진다(예외 처리 메서드는 없다)
```

```text
===== 명령: java e6.E6PostHandle 2>/dev/null =====
-- GET /small
    postHandle · isCommitted=false · modelAndView=null
    afterCompletion · isCommitted=false · status=200
  200 · 본문 28자 · X-Pre=set  X-Advice=set  X-Post=set  X-After=set
-- GET /large
    postHandle · isCommitted=true · modelAndView=null
    afterCompletion · isCommitted=true · status=200
  200 · 본문 20027자 · X-Pre=set  X-Advice=set  X-Post=없음  X-After=없음
-- GET /fail
    afterCompletion · isCommitted=false · status=200
  500 · 본문 2987자 · X-Pre=set  X-Advice=없음  X-Post=없음  X-After=set
```

- 응답의 헤더는 **본문의 첫 바이트가 나가기 전까지만** 바꿀 수 있다. 나간 뒤의 `setHeader` 는 오류 없이 무시된다(`/large` 의 `X-Post` · `X-After`).
- 문서는 `postHandle` 이 늘 늦다고 적는다: "For @ResponseBody and ResponseEntity controller methods, the response is written and committed within the HandlerAdapter, before postHandle is called. That means it is too late to change the response, such as to add an extra header"(「Interception」).
- **문서와 이 판이 어긋난 곳** — 본문이 작은 `/small` 에서는 `postHandle` 때 응답이 아직 나가지 않았고, 거기서 단 헤더가 클라이언트에 닿았다. 이 판의 `ServletServerHttpResponse` 가 변환기의 `flush()` 를 기본으로 무시하기 때문이다 — "By default, flushing the output stream has no effect"(`getBody` 의 Javadoc. 7.0.6 에 들어온 `spring.http.response.flush.enabled` 를 켜야 옛 동작이다). 본문은 컨테이너의 버퍼에 남고, 버퍼를 넘는 본문(`/large`)만 쓰는 도중에 나간다.
- 그래서 `postHandle` 의 헤더는 **작은 응답에서만 붙는다**. 테스트의 작은 응답에서는 보이고 운영의 큰 응답에서는 사라진다. 어느 쪽에도 기대지 않는다. 본문과 함께 나갈 것은 문서가 권하는 대로 `ResponseBodyAdvice` 에서 단다 — `X-Advice` 는 두 크기 모두에 붙었다. 본문과 상관없는 헤더는 `preHandle` 에서 단다.
- `ResponseBodyAdvice` 는 변환기가 골라져 반환값을 쓰기 직전에 불린다. 쓸 반환값 없이 예외로 끝난 `/fail` 에는 `X-Advice` 가 없다(예외 처리 메서드가 본문을 돌려주면 그때도 불린다 — 돌려 확인). `modelAndView` 는 `@ResponseBody` 메서드에서 늘 `null` 이다 — `postHandle` 로 뷰의 모델을 손보는 쓰임은 JSON API 에 없다.
- `/fail` 의 `afterCompletion` 이 본 상태는 **200** 인데 클라이언트는 500 을 받았다. 풀리지 않은 예외의 500 은 서블릿 밖에서 컨테이너가 정한다. 이 경우에는 예외 인자가 `null` 이 아니므로 그것으로 가린다((5)절과 합치면: 상태 코드와 예외 인자를 둘 다 본다).
- 인터셉터가 여럿일 때의 차례(`preHandle` 은 등록한 차례, 나머지 둘은 거꾸로)와 인터셉터를 보안 단으로 쓰지 말라는 문서의 경고("Interceptors are not ideally suited as a security layer")는 [`cs/software-design/34`](../../../cs/software-design/34-middleware-filter-interceptor-chains/2-summary.md) 의 실험 A 와 장애 4 에 있다.

### (8) 컨트롤러는 하나, 스레드는 요청마다

```java
@RestController class GreetingController {
    private String currentUser;                                   // 컨트롤러의 필드
    @GetMapping("/hello") String hello(@RequestParam String user) throws InterruptedException {
        this.currentUser = user;                                  // user 가 kim 이면 여기서 lee 의 요청이 끝날 때까지 기다린다
        return "hello " + this.currentUser + " (controller@…, thread=…)";   // 스레드 이름은 끝의 exec-N 만 찍는다
    }
}
```

```text
===== 명령: java e7.E7Singleton 2>/dev/null =====
  user=kim 이 받은 것: hello lee (controller@29414a1f, thread=exec-1)
  user=lee 가 받은 것: hello lee (controller@29414a1f, thread=exec-2)
  request thread: bound / other thread: null
  필터 앞 · preHandle · 컨트롤러 · afterCompletion · 필터 뒤 를 돈 스레드의 수: 1 (기록 5개)
```

- 컨트롤러는 빈이고 빈의 기본 범위는 싱글턴이다([01번 (7)절](../01-bean-lifecycle-and-scopes/2-summary.md)). 두 요청이 **같은 객체**(`@29414a1f`)를 **다른 스레드**(`exec-1` · `exec-2`)에서 썼다. 필드에 둔 요청의 값은 다른 요청이 덮어쓴다 — `kim` 이 `hello lee` 를 받았다.
- 요청마다 다른 값은 **메서드의 인자와 지역 변수**에 둔다. 요청 하나는 필터부터 `afterCompletion` 까지 한 스레드에서 돌았으므로(넷째 줄) 지역 변수는 요청끼리 섞이지 않는다. 필드에는 주입받은 다른 빈처럼 바뀌지 않는 것만 둔다.
- Spring 이 "지금의 요청"을 찾는 것도 스레드에 붙어 있다. 요청 스레드에서는 `RequestContextHolder.getRequestAttributes()` 가 값을 줬고, 그 안에서 `CompletableFuture.supplyAsync` 로 넘긴 다른 스레드에서는 `null` 이었다(셋째 줄). 요청 범위의 빈이나 현재 요청을 쓰는 코드를 다른 스레드로 넘기면 그 요청을 찾지 못한다(이 PC의 관찰).

## 문법 — 형태와 규칙

| 하려는 일 | 쓰는 것 | 규칙 |
|---|---|---|
| MVC 를 켠다 | `@EnableWebMvc`(Boot 는 자동 설정) | Boot 에서는 둘을 함께 쓰지 않는다 — "the two cannot be used together" |
| 요청을 메서드에 잇는다 | `@GetMapping` · `@PostMapping` … + `consumes` · `produces` · `params` | 더 구체적인 경로가 이긴다. 끝의 `/` 는 다른 경로다 |
| 경로 · 쿼리의 값을 받는다 | `@PathVariable` · `@RequestParam` | `@RequestParam` 은 기본이 필수. 애너테이션 없는 단순 타입은 필수가 아니다 |
| 본문을 받는다 / 내보낸다 | `@RequestBody` / `@ResponseBody`(`@RestController`) · `ResponseEntity` | 변환기가 `Content-Type` · `Accept` 로 골라진다 |
| 예외를 응답으로 바꾼다 | `@ExceptionHandler`(컨트롤러 안 › `@RestControllerAdvice`) · `@ResponseStatus` · `ResponseStatusException` | 필터의 예외는 받지 못한다 |
| 핸들러 앞뒤에 끼운다 | `HandlerInterceptor` + `WebMvcConfigurer.addInterceptors` | 핸들러가 있을 때만 돈다. `postHandle` 은 성공했을 때만. 본문을 쓰기 직전에 손대려면 `ResponseBodyAdvice` |

## 어디서 틀리나

### 1. ★ 필터에서 던진 예외가 `@ExceptionHandler` 로 갈 줄 안다

- 필터는 `DispatcherServlet` 밖이다((6)절). 인증 필터의 예외가 어드바이스의 JSON 이 아니라 컨테이너의 500 쪽으로 나간다(Boot 에서는 `/error` 의 JSON — 돌려 확인). 필터 안에서 응답을 직접 쓴다.

### 2. ★ `afterCompletion` 의 예외 인자가 `null` 이면 성공이라고 센다

- 해석기가 푼 예외는 `null` 로 온다((5)절). 400 · 409 · 해석기가 만든 500 이 모두 성공으로 세진다. 상태 코드를 함께 본다.

### 3. 컨트롤러의 필드에 요청의 값을 둔다

- 혼자 부르는 테스트에서는 맞고, 요청이 겹치면 남의 값을 돌려준다((8)절). 지역 변수로 옮긴다.

### 4. `String` 을 돌려주고 JSON 이라고 믿는다 · 한글이 `?` 로 나간다

- 글자 변환기는 따옴표를 붙이지 않고, Framework 만 쓰면 ISO-8859-1 로 쓴다((4)절). 객체에 담아 돌려주거나 `produces` 에 문자 집합을 적는다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 핸들러를 찾은 뒤 인터셉터가 돌고, 본문은 핸들러 어댑터 안에서 읽히고 써진다 | 문서의 보장 | 「Processing」 · 「Special Bean Types」 · `HandlerInterceptor` 의 Javadoc |
| 더 구체적인 경로가 이긴다 · 끝의 `/` 맞추기는 7.0 에서 없어졌다 · `@GetMapping` 은 HEAD 를 받는다 | 문서의 보장 | 「Mapping Requests」 · 「Filters」 |
| 경로가 같고 다른 조건이 맞지 않을 때의 405 · 415 · 406 · 400 | 이 PC의 관찰 | (2)절. 예외마다의 상태 코드는 `DefaultHandlerExceptionResolver` 의 Javadoc 표에 있다 |
| 애너테이션 없는 단순 타입 인자는 `@RequestParam` 으로 다뤄진다(필수가 아니고 기본형이면 500 인 것은 이 PC의 관찰) | 문서의 보장 | 「@RequestParam」 · 「Method Arguments」 |
| 글자 변환기(`StringHttpMessageConverter`)의 기본 문자 집합은 ISO-8859-1 이다 | 문서의 보장 | 인자 없는 생성자의 Javadoc — "A default constructor that uses "ISO-8859-1" as the default charset" |
| 컨트롤러 안의 `@ExceptionHandler` 가 어드바이스보다 먼저다 · 감싸인 예외도 맞는다 · 풀리지 않은 예외는 컨테이너로 나간다 | 문서의 보장 | 「Controller Advice」 · 「Exceptions」 |
| 해석기의 차례는 `@ExceptionHandler` › `@ResponseStatus` › Spring MVC 의 예외다(`@EnableWebMvc`) | 문서의 보장 | `WebMvcConfigurationSupport` 의 Javadoc — "this chain of exception resolvers" |
| `afterCompletion` 의 예외 인자는 해석기가 푼 예외를 담지 않는다 | 문서의 보장 | `HandlerInterceptor.afterCompletion` 의 Javadoc |
| 필터의 예외는 `@ExceptionHandler` 에 닿지 않는다 | 이 PC의 관찰 | (6)절. 문서는 해석기가 요청 매핑과 핸들러의 예외를 맡는다고 적는다 |
| `postHandle` 때 응답이 이미 나갔다 | **문서와 구현이 다르다** | 문서는 "written and committed". 이 판은 변환기의 `flush` 를 무시해 작은 본문은 나가지 않는다(`ServletServerHttpResponse`) |
| 오류 응답의 JSON(`timestamp` · `status` · `error` · `path`)은 Spring Boot 의 `/error` 가 만든다 | 문서의 보장(Boot) | Boot 참조 문서 「Error Handling」 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 쓰지 않는다 |
|---|---|---|
| 모든 요청에 걸리는 일(인증 · 요청 기록 · 본문 압축) — 404 에도 | 서블릿 필터 | 인터셉터 — 핸들러가 없으면 돌지 않는다(404 에 도는가가 설정에 달렸다) |
| "어느 컨트롤러 메서드인가"를 알아야 하는 일(메서드의 애너테이션 보기) | 인터셉터 | 필터 — 핸들러를 모른다 |
| 컨트롤러가 던진 업무 예외를 응답으로 | `@RestControllerAdvice` 의 `@ExceptionHandler` | 컨트롤러마다 `try` – `catch` |
| 응답 본문에 공통 헤더 · 감싸기 | `ResponseBodyAdvice` | `postHandle` |

## 핵심 문장

- 요청은 필터 → 핸들러 찾기 → `preHandle` → 인자 풀기 → 내 메서드 → 반환값 쓰기 → `postHandle` → `afterCompletion` 의 차례로 지난다. 내 메서드 앞의 단에서 떨어지면 메서드는 불리지 않고 **떨어진 단이 상태 코드**(404 · 405 · 415 · 406 · 400)가 된다.
- 본문은 변환기가 `Content-Type` 과 `Accept` 로 골라 읽고 쓴다. `String` 은 JSON 이 아니고, Framework 의 글자 변환기는 기본이 ISO-8859-1 이다.
- `DispatcherServlet` 안에서 난 예외는 해석기의 줄이 맡는다 — 컨트롤러 안의 `@ExceptionHandler` › 어드바이스 › `@ResponseStatus` › Spring MVC 의 예외. 풀리지 않으면 컨테이너로 나가고, **필터의 예외는 처음부터 그 줄에 들지 않는다**.
- 인터셉터는 핸들러가 있을 때만 돌고, `postHandle` 은 성공했을 때만 돌며, `afterCompletion` 의 예외 인자는 해석기가 푼 예외면 `null` 이다. 나간 응답의 헤더는 바꿀 수 없다.
- 컨트롤러는 하나이고 스레드는 요청마다다. 요청의 값은 필드가 아니라 지역 변수에 둔다. 오류 응답의 본문은 Framework 가 아니라 컨테이너나 Spring Boot 가 만든다.

## 관련 자료

- [`../README.md`](../README.md) — Spring 주제 목록(이 주제는 04번) · [01번 빈의 수명과 범위](../01-bean-lifecycle-and-scopes/2-summary.md)(싱글턴) · [03번 프록시 기반 AOP 와 자기 호출](../03-proxy-based-aop-and-self-invocation/2-summary.md)
- [`cs/software-design/34`](../../../cs/software-design/34-middleware-filter-interceptor-chains/2-summary.md) — 필터와 인터셉터 여럿의 차례 · [`cs/software-design/15`](../../../cs/software-design/15-error-handling-design/2-summary.md) — 예외를 경계에서 응답으로 바꾸는 설계 · [`cs/network/33`](../../../cs/network/33-http-semantics/2-summary.md) — 상태 코드와 헤더의 뜻
- [`opensource/spring-framework` 의 MVC 요청 처리](../../../opensource/spring-framework/architecture/webmvc-request-processing/README.md) — 같은 길을 소스로 · [`playground/java/java-project-structures/12`](../../../playground/java/java-project-structures/12-error-handling-global/2-summary.md) — 글로벌 예외 처리를 Spring 없이 손으로 · [`java/syntax/16`](../../java/syntax/16-annotations/2-summary.md) — 애너테이션
- Spring Framework 참조 문서(7.1.1) — [DispatcherServlet](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet.html) · [Special Bean Types](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/special-bean-types.html) · [Processing](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/sequence.html) · [Interception](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/handlermapping-interceptor.html) · [Exceptions](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/exceptionhandlers.html) · [Mapping Requests](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-requestmapping.html) · [Method Arguments](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-methods/arguments.html) · [@RequestParam](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-methods/requestparam.html) · [@RequestBody](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-methods/requestbody.html) · [@ResponseBody](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-methods/responsebody.html) · [Exceptions(@ExceptionHandler)](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-exceptionhandler.html) · [Controller Advice](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-advice.html) · [Error Responses](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) · [Enable MVC Configuration](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-config/enable.html) · [Filters](https://docs.spring.io/spring-framework/reference/web/webmvc/filters.html)
- 소스(태그 `v7.1.1`) — [`DispatcherServlet`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/DispatcherServlet.java) · [`HandlerInterceptor`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/HandlerInterceptor.java)(Javadoc) · [`HandlerExecutionChain`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/HandlerExecutionChain.java) · [`RequestMappingInfoHandlerMapping`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/mvc/method/RequestMappingInfoHandlerMapping.java) · [`WebMvcConfigurationSupport`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/config/annotation/WebMvcConfigurationSupport.java) · [`DefaultHandlerExceptionResolver`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/mvc/support/DefaultHandlerExceptionResolver.java) · [`StringHttpMessageConverter`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-web/src/main/java/org/springframework/http/converter/StringHttpMessageConverter.java) · [`ServletServerHttpResponse`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-web/src/main/java/org/springframework/http/server/ServletServerHttpResponse.java) · [`AbstractHandlerMethodMapping`](https://github.com/spring-projects/spring-framework/blob/v7.1.1/spring-webmvc/src/main/java/org/springframework/web/servlet/handler/AbstractHandlerMethodMapping.java)
- Spring Boot(태그 `v4.2.1`) — 참조 문서 원본 [`servlet.adoc`](https://github.com/spring-projects/spring-boot/blob/v4.2.1/documentation/spring-boot-docs/src/docs/antora/modules/reference/pages/web/servlet.adoc)(Spring MVC Auto-configuration · HttpMessageConverters · Error Handling)

## 용어 풀이

- **`DispatcherServlet`** — Spring MVC 의 들머리가 되는 서블릿 하나. 모든 요청을 받아 핸들러 찾기 · 부르기 · 예외 해석을 다른 빈들에 시킨다.
- **핸들러 매핑 / 핸들러 어댑터** — 앞의 것은 요청에 맞는 핸들러를 찾고, 뒤의 것은 그 핸들러를 부른다(인자를 풀고 반환값을 쓰는 일까지).
- **메시지 변환기(`HttpMessageConverter`)** — HTTP 본문의 바이트와 자바 객체를 서로 바꾸는 것. JSON · 글자 · 바이트마다 하나씩 있다.
- **예외 해석기(`HandlerExceptionResolver`)** — 요청을 처리하다 난 예외를 응답으로 바꾸는 것. 여럿이 줄을 서고 앞의 것이 못 풀면 다음으로 간다. `@ControllerAdvice` 는 여러 컨트롤러에 함께 걸리는 예외 처리 메서드를 모아 둔 빈이다.

## 더 들어가면

- **검증** — `@RequestBody` 인자에 `@Valid` 를 달면 본문을 객체로 바꾼 뒤 · 내 메서드를 부르기 전에 검증이 돈다. 문서: "By default, validation errors cause a MethodArgumentNotValidException, which is turned into a 400 (BAD_REQUEST) response". 검증 구현체의 jar 가 더 있어야 해서 여기서는 돌리지 않았다(돌리지 않음).
- 오류로 끝난 요청은 컨테이너가 오류 쪽 경로로 **한 번 더** `DispatcherServlet` 에 넣는다(문서: "the Servlet container makes an ERROR dispatch within the container to the configured URL"). Boot 의 `/error` 가 이 길이다. Boot 4.2.1 로 돌리자 이 둘째 요청(`/error`)에서 인터셉터는 **다시 돌았고**, 빈으로 등록한 평범한 `Filter` 는 첫 요청에서만 돌았다(돌려 확인). 요청 수를 세는 인터셉터는 오류 하나를 두 번 센다.

## 실행 환경

**기준 소스** — Spring Framework 참조 문서 7.1.1(쪽의 `version` 이 7.1.1 인 것을 확인했다)의 위 「관련 자료」 열다섯 쪽, 태그 `v7.1.1` 의 소스 파일 아홉(`DispatcherServlet` · `HandlerExecutionChain` · `RequestMappingInfoHandlerMapping` · `HandlerInterceptor` · `WebMvcConfigurationSupport` · `DefaultHandlerExceptionResolver` · `StringHttpMessageConverter` · `ServletServerHttpResponse` · `AbstractHandlerMethodMapping`), Spring Boot 태그 `v4.2.1` 의 참조 문서 원본 `servlet.adoc`. 같은 날 Maven Central 의 최신 판은 `spring-webmvc` 7.1.1 · `tomcat-embed-core` 11.0.30 · `jackson-databind` 3.3.1 · `spring-boot` 4.2.1 이었다.\
**실행 검증** — 출력은 전부 「이 판」에서 실제로 돌려 받은 것이다. 출력의 글자는 고치지 않았다. 다만 한 실행의 일부만 실은 곳이 있고 명령 줄에 그렇게 적었다 — (2)절은 석 줄(`/items/42/label` · `/ITEMS/42` · JSON 으로 보낸 `POST`)을, (3)절은 여섯 줄(`/filter` 의 둘 · `page=` · `size=` · `/plain?keyword=a&limit=3` · `"pages":"many"`)을, (4)절은 변환기 목록과 `/map` · `/void` 줄을 뺐고, (5)절과 (6)절은 한 실행을 묶음으로 나눠 실었으며(넷째 묶음은 글로 적었다), (6)절의 Boot 출력은 첫 실행에서 `/record` · `/string` 줄을 빼고 `timestamp` 의 값을 `…` 로 가렸다. 소스는 그 절이 쓰는 줄만 옮겼다(`…` 는 줄인 자리다). "돌려 확인"이라 적은 것은 출력을 싣지 않고 결과만 적은 실행이다. Boot 의 실행에는 Boot 4.2.1 이 고른 판(Jackson 3.1.9)이 쓰였다. "돌리지 않음"이라 적은 것(검증)은 문서나 소스의 문장만 옮겼다.\
**판** — 구현 층과 관찰 층에 넣은 것(「구현 세부사항 대 언어 보장」의 표)은 7.1.1 에서 본 것이다. 다른 판에서는 다시 확인한다.
