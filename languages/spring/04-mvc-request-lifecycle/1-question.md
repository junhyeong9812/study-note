# spring/04 — MVC 요청의 수명 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 질문이 쓰는 소스는 그 질문의 몸 안에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 소스를 `@EnableWebMvc` 설정으로 띄웠다. `LogFilter` 는 서블릿 필터로, `LogInterceptor` 는 인터셉터로 등록했고 컨트롤러와 어드바이스는 빈이다. `POST /pay` 에 본문 `{"account":"kim","amount":300}` 을, 이어서 `{"account":"kim","amount":5000}` 을 `Content-Type: application/json` 으로 보낸다. 요청마다 찍히는 글자(A ~ I)를 차례대로 적어라. `F` 뒤에 찍히는 상태 코드와 `I` 뒤에 찍히는 것(`null` 인가 예외의 이름인가)도 적어라. 둘째 요청에서 찍히지 않는 글자는 무엇이고 왜인가?

```java
record PayRequest(String account, int amount) {
    PayRequest { System.out.println("A"); }
}
record PayResult(String account, int balance) {
    @Override public int balance() { System.out.println("B"); return balance; }
}

@RestController class PayController {
    @PostMapping("/pay")
    PayResult pay(@RequestBody PayRequest request) {
        System.out.println("C");
        if (request.amount() > 1000) throw new IllegalStateException("limit");
        return new PayResult(request.account(), 1000 - request.amount());
    }
}
@RestControllerAdvice class PayAdvice {
    @ExceptionHandler @ResponseStatus(HttpStatus.CONFLICT)
    String limit(IllegalStateException failure) { System.out.println("D"); return "over the limit"; }
}

class LogFilter implements Filter {
    @Override public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {
        System.out.println("E");
        chain.doFilter(request, response);
        System.out.println("F " + ((HttpServletResponse) response).getStatus());
    }
}
class LogInterceptor implements HandlerInterceptor {
    @Override public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        System.out.println("G"); return true;
    }
    @Override public void postHandle(HttpServletRequest request, HttpServletResponse response, Object handler, ModelAndView modelAndView) {
        System.out.println("H");
    }
    @Override public void afterCompletion(HttpServletRequest request, HttpServletResponse response, Object handler, Exception failure) {
        System.out.println("I " + (failure == null ? "null" : failure.getClass().getSimpleName()));
    }
}
```

2. (예측) 아래 컨트롤러만 있는 애플리케이션(Spring Framework 7.1 · `@EnableWebMvc` · 예외 처리 메서드는 없다)에 여섯 요청을 보낸다. 요청마다 상태 코드를 적고, 컨트롤러의 메서드가 **불리는** 요청이 어느 것인지 말하라. (다)의 응답에 함께 실리는 헤더는 무엇인가? (가)에서 두 메서드가 모두 맞는데 하나가 골라지는 규칙은 무엇인가?

```java
record Member(String name) { }

@RestController @RequestMapping("/members") class MemberController {
    @GetMapping("/{name}")    String one(@PathVariable String name) { return "one:" + name; }
    @GetMapping("/me")        String me() { return "me"; }
    @DeleteMapping("/{name}") String remove(@PathVariable String name) { return "removed:" + name; }
    @PostMapping(consumes = "application/json") String join(@RequestBody Member member) { return "joined:" + member.name(); }
    @GetMapping(path = "/{name}/card", produces = "application/json") Member card(@PathVariable String name) { return new Member(name); }
}

// (가) GET  /members/me
// (나) GET  /members/kim/
// (다) PUT  /members/kim
// (라) POST /members             Content-Type: text/plain      본문 {"name":"kim"}
// (마) GET  /members/kim/card    Accept: text/plain
// (바) GET  /member/kim
```

3. (예측) 아래 컨트롤러에 일곱 요청을 보낸다(`-parameters` 로 엮었고 예외 처리 메서드는 없다). 요청마다 상태 코드와, 200 이면 본문을 적어라. (나)와 (마)는 둘 다 "값이 빠진 요청"인데 상태 코드가 다르다. 왜 다르고, (마)를 어떻게 고쳐야 하는가? (바)에서 `stars` 에는 무엇이 들어오는가?

```java
record Review(String text, int stars) { }

@RestController class ReviewController {
    @GetMapping("/reviews")
    String list(@RequestParam int page, @RequestParam(defaultValue = "10") int size) { return "page=" + page + " size=" + size; }

    @GetMapping("/top")
    String top(Integer count) { return "count=" + count; }

    @GetMapping("/recent")
    String recent(int count) { return "count=" + count; }

    @PostMapping("/reviews")
    String write(@RequestBody Review review) { return "stars=" + review.stars(); }
}

// (가) GET  /reviews?page=2
// (나) GET  /reviews?size=5
// (다) GET  /reviews?page=two
// (라) GET  /top
// (마) GET  /recent
// (바) POST /reviews    Content-Type: application/json    본문 {"text":"good"}
// (사) POST /reviews    Content-Type: application/json    본문 {"text":"good",
```

4. (왜) ★ 아래 컨트롤러를 Spring Boot 없이 `@EnableWebMvc` 로 띄웠다(클래스패스에 Jackson 이 있다). 네 요청마다 상태 코드 · 응답의 `Content-Type` · 본문을 적어라. (나)의 본문은 왜 그렇게 되는가, 고치는 법 하나를 대라. (다)의 본문은 JSON 으로 읽을 수 있는가? 클래스패스에서 Jackson 의 jar 만 빼고 다시 띄우면 (가)는 어떻게 되는가 — 기동은 성공하는가?

```java
record Notice(String title) { }

@RestController class NoticeController {
    @GetMapping("/notice")       Notice notice() { return new Notice("점검 안내"); }
    @GetMapping("/notice/title") String title() { return "점검 안내"; }
}

// (가) GET /notice
// (나) GET /notice/title
// (다) GET /notice/title    Accept: application/json
// (라) GET /notice          Accept: text/plain
```

5. (예측) ★ 아래 소스에서 다섯 요청마다 상태 코드와 본문에 실리는 글자(P · Q · R 가운데 하나이거나, 내 코드가 쓴 본문이 없거나)를 적어라. 인터셉터의 `afterCompletion` 이 받는 예외 인자가 `null` 이 **아닌** 요청은 어느 것인가? `/card/declined` 의 예외에 가장 꼭 맞는 메서드는 어드바이스에 있는데 왜 그것이 불리지 않는가?

```java
class PaymentException extends RuntimeException { }
class CardDeclinedException extends PaymentException { }
@ResponseStatus(HttpStatus.LOCKED) class AccountLockedException extends RuntimeException { }   // LOCKED = 423

@RestController class CardController {
    @GetMapping("/card/declined") String declined() { throw new CardDeclinedException(); }
    @GetMapping("/card/locked")   String locked() { throw new AccountLockedException(); }
    @GetMapping("/card/bug")      String bug() { throw new NullPointerException(); }
    @ExceptionHandler @ResponseStatus(HttpStatus.PAYMENT_REQUIRED)                             // 402
    String inController(PaymentException failure) { return "P"; }
}
@RestController class WalletController {
    @GetMapping("/wallet/declined") String declined() { throw new CardDeclinedException(); }
    @GetMapping("/wallet/failed")   String failed() { throw new PaymentException(); }
}
@RestControllerAdvice class ShopAdvice {
    @ExceptionHandler @ResponseStatus(HttpStatus.CONFLICT)                                     // 409
    String declined(CardDeclinedException failure) { return "Q"; }
    @ExceptionHandler @ResponseStatus(HttpStatus.BAD_REQUEST)                                  // 400
    String payment(PaymentException failure) { return "R"; }
}

// GET /card/declined · GET /wallet/declined · GET /wallet/failed · GET /card/locked · GET /card/bug
```

6. (경계) 아래 애플리케이션을 Spring Boot 없이 `@EnableWebMvc` 로 내장 Tomcat 에 띄웠다. 어드바이스는 `Exception` 을 통째로 받아 418 로 답한다. `TokenFilter` 는 서블릿 필터로, `AdminInterceptor` 는 인터셉터로 등록했다. 다섯 요청 가운데 응답이 418 인 것과 아닌 것을 가르고, 아닌 것은 상태 코드가 무엇이며 본문을 누가 만드는지 말하라. 418 인 것마다 예외가 난 자리(컨트롤러 메서드 · 핸들러 찾기 · 인터셉터 · 반환값 쓰기)를 짝지어라. 어드바이스가 받지 못한 요청을 같은 꼴의 응답으로 만들려면 어디를 고쳐야 하는가?

```java
class Profile { public String getName() { throw new IllegalStateException("lazy"); } }

@RestController class ProfileController {
    @GetMapping("/profile")       Profile profile() { return new Profile(); }
    @GetMapping("/profile/admin") String admin() { return "admin"; }
    @GetMapping("/profile/boom")  String boom() { throw new IllegalStateException("boom"); }
}
@RestControllerAdvice class CatchAllAdvice {
    @ExceptionHandler @ResponseStatus(HttpStatus.I_AM_A_TEAPOT)                                // 418
    String anything(Exception failure) { return "advice caught " + failure.getClass().getSimpleName(); }
}
class TokenFilter implements Filter {
    @Override public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain) throws IOException, ServletException {
        if ("bad".equals(((HttpServletRequest) request).getHeader("X-Token"))) throw new IllegalStateException("bad token");
        chain.doFilter(request, response);
    }
}
class AdminInterceptor implements HandlerInterceptor {
    @Override public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        if (request.getRequestURI().endsWith("/admin")) throw new IllegalStateException("not admin");
        return true;
    }
}

// (가) GET /profile/boom
// (나) GET /profile/admin
// (다) GET /nothing
// (라) GET /profile
// (마) GET /profile/boom    X-Token: bad
```

7. (예측) 아래 인터셉터는 응답에 헤더 둘을 달려고 한다. Spring Framework 7.1.1 과 내장 Tomcat 으로 띄우고 세 요청을 보낸다(`/export/one` 의 JSON 은 열몇 글자, `/export/all` 의 JSON 은 5만 글자쯤이다. 예외 처리 메서드는 없다). 요청마다 상태 코드와, 클라이언트가 받은 응답에 `X-Started` 와 `X-Elapsed` 가 있는지 적어라. `/export/one` 과 `/export/all` 이 다르다면 까닭은 무엇인가? 참조 문서는 이 자리를 어떻게 적고 있으며, 본문과 함께 나가야 하는 헤더는 어디서 달아야 하는가?

```java
record Export(String rows) { }

@RestController class ExportController {
    @GetMapping("/export/one")  Export one() { return new Export("r"); }
    @GetMapping("/export/all")  Export all() { return new Export("r".repeat(50_000)); }
    @GetMapping("/export/fail") Export fail() { throw new IllegalStateException("fail"); }
}
class TimingInterceptor implements HandlerInterceptor {
    @Override public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        request.setAttribute("startedAt", System.nanoTime());
        response.setHeader("X-Started", "yes");
        return true;
    }
    @Override public void postHandle(HttpServletRequest request, HttpServletResponse response, Object handler, ModelAndView modelAndView) {
        response.setHeader("X-Elapsed", "measured");
    }
}
```

8. (예측) 아래 컨트롤러에 요청 둘을 겹치게 보낸다. 먼저 `GET /cart?owner=park&slow=true` 를 보내고, 그 요청이 `slowStarted.countDown()` 까지 간 것을 확인한 뒤 `GET /cart?owner=choi` 를 보낸다. `park` 의 요청은 `choi` 의 요청이 끝난 뒤에야 이어진다. 두 요청이 받는 본문을 각각 적어라. 두 요청을 처리한 컨트롤러 객체는 몇 개이고 스레드는 몇 개인가? 이 컨트롤러를 어떻게 고쳐야 하는가?

```java
@RestController class CartController {
    static final CountDownLatch slowStarted = new CountDownLatch(1);
    static final CountDownLatch fastDone = new CountDownLatch(1);
    private String owner;
    private int requests;

    @GetMapping("/cart")
    String cart(@RequestParam String owner, @RequestParam(defaultValue = "false") boolean slow) throws InterruptedException {
        this.owner = owner;
        this.requests++;
        if (slow) { slowStarted.countDown(); fastDone.await(5, TimeUnit.SECONDS); }
        String answer = this.owner + "'s cart (request #" + this.requests + ")";
        if (!slow) fastDone.countDown();
        return answer;
    }
}
```

9. (경계) 다음 다섯을 「문서의 보장」(참조 문서나 Javadoc 의 문장이 있다)과 그렇지 않은 것(「구현(이 판)」이거나 「이 PC의 관찰」 — 소스가 그렇게 할 뿐이거나, 돌려서 본 것이거나, 문서와 다르다)으로 나눠라 — ① 컨트롤러 안의 `@ExceptionHandler` 메서드가 `@ControllerAdvice` 의 것보다 먼저 쓰인다 ② `@ResponseBody` 메서드에서는 `postHandle` 이 불릴 때 응답이 이미 나가 있어 헤더를 더할 수 없다 ③ `afterCompletion` 이 받는 예외 인자에는 예외 해석기가 푼 예외가 들어오지 않는다 ④ Framework 의 글자 변환기(`StringHttpMessageConverter`)는 문자 집합을 정해 주지 않으면 ISO-8859-1 을 쓴다 ⑤ 서블릿 필터에서 던진 예외는 `@ExceptionHandler` 메서드에 닿지 않는다. 문서의 보장이 아닌 것마다 어느 층인지와 그렇게 본 까닭을 말하라.

## 실행 환경

★ **이 주제의 예측은 「이 메서드에 무엇이 붙어 있나」보다 「이 요청이 어느 단까지 갔나」다.** 요청마다 "핸들러를 찾았는가 → 인자를 풀었는가 → 내 메서드가 돌았는가 → 반환값을 썼는가"를 차례로 짚고, 떨어진 단과 그때 예외를 받는 쪽을 먼저 정하고 답한다.

정리 글의 출력은 Spring Framework 7.1.1 · Tomcat 11.0.30 · Jackson 3.3.1 을 JDK 21(Temurin 21.0.5)에서 Spring Boot 없이 내장 Tomcat 에 `DispatcherServlet` 하나를 올려 돌린 것이다. 소스의 `import` 줄과 설정 클래스는 줄였다. 오류 쪽의 글자나 예외의 문구는 판마다 다를 수 있으므로 외우지 말고, 상태 코드와 내 코드가 불리는가를 답한다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
