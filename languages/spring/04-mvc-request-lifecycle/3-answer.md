# spring/04 — MVC 요청의 수명 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 첫 요청 E G A C B H I(null) F(200) · 둘째 요청 E G A C D I(null) F(409) — 예외가 나면 B 와 H 가 빠진다

**출력**

```text
===== 명령: java q1.Q1Trace 2>/dev/null =====
-- 첫 요청 amount=300
E
G
A
C
B
H
I null
F 200
응답: 200 · application/json · {"account":"kim","balance":700}
-- 둘째 요청 amount=5000
E
G
A
C
D
I null
F 409
응답: 409 · text/plain;charset=ISO-8859-1 · over the limit
```

(질문의 소스에 요청을 보내고 받은 응답을 찍는 `main` 을 더해 돌렸다.)

**왜 그런가**

- 차례는 **필터(E) → 핸들러 찾기 → `preHandle`(G) → 인자 풀기(A) → 내 메서드(C) → 반환값 쓰기(B) → `postHandle`(H) → `afterCompletion`(I) → 필터의 뒤(F)** 다.
- G 가 A 보다 먼저다. 인터셉터는 핸들러가 정해지면 바로 돌고, 본문을 `PayRequest` 로 바꾸는 일은 그 뒤 핸들러 어댑터 안에서 일어난다. B 가 H 보다 먼저인 것도 같다 — JSON 을 쓰는 일이 핸들러 어댑터 안이라 `postHandle` 보다 앞이다.
- 둘째 요청에서 빠지는 것은 **B 와 H** 다. 메서드가 예외로 끝났으므로 쓸 반환값이 없고(B), `postHandle` 은 핸들러가 성공했을 때만 불린다(H). 그 자리에 예외 해석기가 어드바이스의 메서드를 부른다(D).
- `I` 뒤는 **두 번 다 `null`** 이다. 둘째 요청에서 예외가 났지만 해석기가 그것을 풀었다. `afterCompletion` 의 예외 인자는 해석기가 푼 예외를 담지 않는다. 이 인자만 보는 인터셉터는 409 를 성공으로 센다.
- `F` 뒤는 200 과 409 다. 필터가 `chain.doFilter` 에서 돌아왔을 때는 상태 코드가 이미 정해져 있다. 필터는 예외를 보지 못했다 — `DispatcherServlet` 안에서 응답으로 바뀌었기 때문이다.
- 둘째 응답의 `Content-Type` 이 `text/plain;charset=ISO-8859-1` 인 것은 어드바이스의 메서드가 `String` 을 돌려줬기 때문이다(4번).

### 2. (가) 200 (나) 404 (다) 405 (라) 415 (마) 406 (바) 404 — 메서드가 불리는 것은 (가)뿐이다

**출력**

```text
===== 명령: java q2.Q2Mapping 2>/dev/null =====
  (가) GET /members/me                              → 200 · me
  (나) GET /members/kim/                            → 404 · (Tomcat 의 HTML 오류 쪽: HTTP Status 404 – Not Found)
  (다) PUT /members/kim                             → 405 · Allow: GET, DELETE · (Tomcat 의 HTML 오류 쪽: HTTP Status 405 – Method Not Allowed)
  (라) POST /members (Content-Type: text/plain)     → 415 · (Tomcat 의 HTML 오류 쪽: HTTP Status 415 – Unsupported Media Type)
  (마) GET /members/kim/card (Accept: text/plain)   → 406 · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)
  (바) GET /member/kim                              → 404 · (Tomcat 의 HTML 오류 쪽: HTTP Status 404 – Not Found)
```

(질문의 컨트롤러에 여섯 요청을 보내고 상태 코드 · `Allow` 헤더 · 본문을 찍는 `main` 을 더해 돌렸다. 본문의 HTML 은 `<h1>` 의 글자만 남겼다.)

**왜 그런가**

- 여섯 가운데 다섯은 **핸들러를 찾는 단**에서 떨어진다. 핸들러가 정해지지 않았으므로 컨트롤러의 어떤 메서드도 불리지 않는다. 어느 조건에서 떨어졌는가가 상태 코드다.
- (가) 200 — `/members/me` 는 `/{name}` 에도 `/me` 에도 맞는다. **더 구체적인 경로**가 이긴다. 경로 변수와 와일드카드가 적을수록 구체적이고, `/me` 에는 변수가 없다. 메서드를 적은 차례와는 상관없다.
- (나) 404 — 끝에 `/` 가 붙은 경로는 다른 경로다. 끝의 `/` 를 맞춰 주던 기능은 6.0 에서 쓰지 말라고 했고 7.0 에서 없어졌다.
- (다) 405 — 경로는 맞는데 그 경로의 메서드가 `GET` 과 `DELETE` 뿐이다. 쓸 수 있는 HTTP 메서드가 **`Allow` 헤더**에 실린다(`GET, DELETE`).
- (라) 415 — 경로와 `POST` 는 맞지만 `consumes = "application/json"` 이 요청의 `Content-Type: text/plain` 과 다르다. 본문이 JSON 꼴인지는 보지 않는다 — 헤더를 본다.
- (마) 406 — `produces = "application/json"` 이 `Accept: text/plain` 과 다르다. `card` 메서드는 불리지 않았다.
- (바) 404 — `/member/…` 로 시작하는 매핑이 없다.
- 오류 응답의 본문은 내 코드가 쓴 것이 아니다. Framework 는 상태 코드만 정했고, 본문은 Tomcat 의 HTML 오류 쪽이다.

### 3. (가) 200 `page=2 size=10` (나) 400 (다) 400 (라) 200 `count=null` (마) 500 (바) 200 `stars=0` (사) 400 — 애너테이션 없는 `int` 는 값이 빠지면 서버 오류다

**출력**

```text
===== 명령: java q3.Q3Arguments 2>/dev/null =====
  (가) GET /reviews?page=2              → 200 · page=2 size=10
  (나) GET /reviews?size=5              → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)
  (다) GET /reviews?page=two            → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)
  (라) GET /top                         → 200 · count=null
  (마) GET /recent                      → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)
  (바) POST /reviews {"text":"good"}    → 200 · stars=0
  (사) POST /reviews {"text":"good",    → 400 · (Tomcat 의 HTML 오류 쪽: HTTP Status 400 – Bad Request)
```

(질문의 컨트롤러에 일곱 요청을 보내는 `main` 을 더해 돌렸다.)

**왜 그런가**

- 일곱 모두 핸들러는 찾았다. 갈리는 곳은 **인자를 푸는 단**이다. 풀지 못하면 메서드는 불리지 않는다.
- (가) `size` 는 없지만 `defaultValue` 가 있어 10 이 들어온다. (나) `@RequestParam` 은 기본이 필수이므로 `page` 가 없으면 400 이다. (다) 글자 `two` 를 `int` 로 바꾸지 못해 400 이다.
- (라) 와 (마) — **애너테이션이 없는 단순 타입 인자는 필수가 아닌 `@RequestParam` 으로 다뤄진다.** 값이 없으면 `null` 을 넣는다. `Integer` 는 `null` 을 받을 수 있어 200 이고 `count=null` 이다. 기본형 `int` 는 `null` 을 받을 수 없어 예외(`IllegalStateException`)가 나고, 그것은 클라이언트의 잘못으로 분류되지 않아 **500** 이 된다.
- (나)와 (마)가 다른 까닭이 이것이다. (나)는 "필수인 값이 없다"는 예외라 400 으로 바뀌고, (마)는 "필수가 아닌데 넣을 수 없다"는 예외라 500 이다. (마)는 `@RequestParam int count` 로 적어 400 이 되게 하거나(필수), `Integer` 나 `@RequestParam(defaultValue = "…")` 로 받는다.
- (바) 200 이고 `stars` 에는 **0** 이 들어온다. JSON 에 없는 `int` 필드는 오류가 아니라 기본값이 됐다(Jackson 3.3.1 에서 본 것). 빠진 값을 거절하려면 검증을 따로 건다.
- (사) 닫히지 않은 JSON 은 읽다가 실패해 400 이다(`HttpMessageNotReadableException`).

### 4. (가) 200 JSON (나) 200 `text/plain;charset=ISO-8859-1` 에 `?? ??` (다) 200 `application/json` 인데 따옴표 없는 글자 (라) 406 — 변환기는 반환 타입과 `Accept` 로 골라진다

**출력**

```text
===== 명령: java q4.Q4Converters 2>/dev/null =====
  (가) GET /notice                              → 200 · application/json · {"title":"점검 안내"}
  (나) GET /notice/title                        → 200 · text/plain;charset=ISO-8859-1 · ?? ??
  (다) GET /notice/title (Accept: application/json) → 200 · application/json · 점검 안내
  (라) GET /notice (Accept: text/plain)         → 406 · text/html;charset=utf-8 · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)
===== 명령: 같은 클래스를 Jackson 의 jar 없이 =====
  (가) GET /notice                              → 406 · text/html;charset=utf-8 · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)
  (나) GET /notice/title                        → 200 · text/plain;charset=ISO-8859-1 · ?? ??
  (다) GET /notice/title (Accept: application/json) → 200 · application/json · 점검 안내
  (라) GET /notice (Accept: text/plain)         → 406 · text/html;charset=utf-8 · (Tomcat 의 HTML 오류 쪽: HTTP Status 406 – Not Acceptable)
```

(질문의 컨트롤러에 네 요청을 보내는 `main` 을 더해 돌렸다. 둘째 실행은 클래스패스에서 Jackson 의 jar 셋만 뺐다.)

**왜 그런가**

- `@RestController` 의 반환값은 메시지 변환기가 본문으로 쓴다. 변환기는 여럿이 줄을 서 있고, **반환값의 타입과 `Accept`** 를 보고 쓸 수 있는 것이 골라진다. 객체(`Notice`)는 JSON 변환기가, `String` 은 글자 변환기가 맡는다.
- (나) — Framework 의 글자 변환기는 기본 문자 집합이 **ISO-8859-1** 이다. 한글은 그 집합에 없어 `?` 가 된다. 고침은 `@GetMapping(path = "/notice/title", produces = "text/plain;charset=UTF-8")` 처럼 문자 집합을 적거나, 글자를 객체에 담아 JSON 으로 내보내는 것이다. Spring Boot 는 이 기본값을 UTF-8 로 바꿔 두므로 Boot 에서는 이 문제가 보이지 않는다.
- (다) — `Accept: application/json` 으로 불러도 맡는 것은 여전히 글자 변환기다. `Content-Type` 만 `application/json` 이 되고 본문은 따옴표 없는 `점검 안내` 다. **JSON 으로 읽을 수 없다.** `String` 을 돌려주는 메서드는 JSON 을 만들지 않는다.
- (라) 406 — `Notice` 를 `text/plain` 으로 쓸 수 있는 변환기가 없다. 이때 `notice()` 메서드는 이미 돌았다. 반환값을 쓰는 단에서 떨어진 것이다.
- Jackson 을 빼면 — **기동은 성공한다.** JSON 변환기는 클래스패스에 Jackson 이 있을 때만 등록되므로 목록에서 빠질 뿐이다. (가)는 `Notice` 를 쓸 변환기가 없어 406 이 된다. 글자 변환기가 맡는 (나) · (다)는 그대로다.

### 5. `/card/declined` 402 P · `/wallet/declined` 409 Q · `/wallet/failed` 400 R · `/card/locked` 423 · `/card/bug` 500 — 컨트롤러 안의 것이 어드바이스보다 먼저다

**출력**

```text
===== 명령: java q5.Q5Exceptions 2>/dev/null =====
  GET /card/declined   → 402 · P                                                        afterCompletion 의 예외 인자: null
  GET /wallet/declined → 409 · Q                                                        afterCompletion 의 예외 인자: null
  GET /wallet/failed   → 400 · R                                                        afterCompletion 의 예외 인자: null
  GET /card/locked     → 423 · (Tomcat 의 HTML 오류 쪽: HTTP Status 423 – Locked)           afterCompletion 의 예외 인자: null
  GET /card/bug        → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error) afterCompletion 의 예외 인자: NullPointerException
```

(질문의 소스에 `afterCompletion` 의 예외 인자를 적어 두는 인터셉터와 다섯 요청을 보내는 `main` 을 더해 돌렸다.)

**왜 그런가**

- 예외 해석기는 줄을 서 있다 — `@ExceptionHandler` 를 찾는 것, `@ResponseStatus` 를 읽는 것, Spring MVC 자신의 예외를 바꾸는 것. 앞의 것이 못 풀면 다음으로 간다.
- `/card/declined` — 예외는 `CardDeclinedException` 이고 어드바이스에 꼭 맞는 메서드(Q)가 있다. 그런데 **그 컨트롤러 안의 `@ExceptionHandler` 를 먼저 본다.** `CardController` 안에 상위 타입 `PaymentException` 을 받는 메서드가 있으므로 그것이 불린다(402 · P). "더 꼭 맞는 타입"은 한 클래스 안에서만 견주고, 컨트롤러와 어드바이스 사이에서는 컨트롤러가 이긴다.
- `/wallet/declined` 와 `/wallet/failed` — `WalletController` 에는 예외 처리 메서드가 없으므로 어드바이스로 간다. 어드바이스 안에서는 던져진 타입에 가까운 메서드가 골라진다(Q 와 R).
- `/card/locked` — 맞는 `@ExceptionHandler` 가 없다(`AccountLockedException` 은 `PaymentException` 이 아니다). 둘째 해석기가 클래스의 `@ResponseStatus` 를 읽어 423 으로 답한다. 본문은 내 코드가 쓰지 않았다.
- `/card/bug` — 세 해석기 모두 풀지 못한다. 예외가 서블릿 밖으로 나가고 컨테이너가 500 을 만든다.
- `afterCompletion` 의 예외 인자가 `null` 이 아닌 것은 **`/card/bug` 하나**다. 나머지 넷은 해석기가 풀었으므로 `null` 이다 — 402 · 409 · 400 · 423 이 모두 그렇다.

### 6. (가) (나) (다) (라)는 418, (마)만 500 — 필터의 예외는 `@ExceptionHandler` 에 닿지 않는다

**출력**

```text
===== 명령: java q6.Q6Outside 2>/dev/null =====
  (가) GET /profile/boom              → 418 · advice caught IllegalStateException
  (나) GET /profile/admin             → 418 · advice caught IllegalStateException
  (다) GET /nothing                   → 418 · advice caught NoHandlerFoundException
  (라) GET /profile                   → 418 · advice caught HttpMessageNotWritableException
  (마) GET /profile/boom (X-Token: bad) → 500 · (Tomcat 의 HTML 오류 쪽: HTTP Status 500 – Internal Server Error)
```

(질문의 소스에 다섯 요청을 보내는 `main` 을 더해 돌렸다.)

**왜 그런가**

- `@ExceptionHandler` 가 받는 것은 "컨트롤러 메서드가 던진 예외"가 아니라 **`DispatcherServlet` 안에서 난 예외**다. 핸들러 찾기부터 `postHandle` 까지 어느 단에서 났든 같은 해석기의 줄로 간다.
- (가) 컨트롤러 메서드가 던졌다. (나) **인터셉터**의 `preHandle` 이 던졌다 — 컨트롤러 메서드는 불리지 않았다. (다) **핸들러 찾기**가 실패했다 — 맞는 핸들러가 없다는 것이 예외(`NoHandlerFoundException`)로 온다(6.1 부터의 기본값). (라) **반환값 쓰기**에서 났다 — `getName()` 이 JSON 을 만드는 도중에 던졌고, 변환기가 그것을 `HttpMessageNotWritableException` 으로 감쌌다. 네 경우 모두 어드바이스가 받았다.
- (마) 500 — **필터는 `DispatcherServlet` 보다 바깥**이다. 필터가 던진 예외는 해석기의 줄에 들어가 본 적이 없다. 컨테이너가 500 을 만들고, 본문은 Tomcat 의 HTML 오류 쪽이다. 경로가 (가)와 같은 `/profile/boom` 인데도 컨트롤러까지 가지 못했다.
- (마)를 같은 꼴로 만들려면 **필터를 고친다.** 필터 안에서 예외를 잡아 상태 코드와 본문을 직접 쓰거나, 필터가 잡은 예외를 예외 해석기에 넘기게 한다. 어드바이스에 메서드를 더하는 것으로는 풀리지 않는다.

### 7. `/export/one` 은 둘 다 있고, `/export/all` 은 `X-Started` 만, `/export/fail` 은 500 에 `X-Started` 만 — 나간 응답의 헤더는 바꿀 수 없다

**출력**

```text
===== 명령: java q7.Q7Headers 2>/dev/null =====
  GET /export/one   → 200 · X-Started=yes · X-Elapsed=measured
  GET /export/all   → 200 · X-Started=yes · X-Elapsed=없음
  GET /export/fail  → 500 · X-Started=yes · X-Elapsed=없음
```

(질문의 소스에 세 요청을 보내고 두 헤더가 있는지 찍는 `main` 을 더해 돌렸다.)

**왜 그런가**

- `X-Started` 는 `preHandle` 에서 단다. 아직 아무것도 쓰기 전이므로 늘 붙는다.
- `X-Elapsed` 는 `postHandle` 에서 단다. `@RestController` 의 본문은 그보다 **앞에서** 핸들러 어댑터가 쓴다. 헤더는 본문의 첫 바이트가 나가기 전까지만 바꿀 수 있고, 나간 뒤의 `setHeader` 는 오류 없이 무시된다.
- `/export/all` — 5만 글자는 컨테이너의 버퍼를 넘어, 쓰는 도중에 응답이 나갔다. `postHandle` 은 늦었다.
- `/export/one` — 열몇 글자는 버퍼에 남아 있었다. 이 판(7.0.6 부터)은 변환기가 부르는 `flush()` 를 기본으로 무시하므로 `postHandle` 때 응답이 아직 나가지 않았고, 헤더가 붙었다.
- 참조 문서는 이 자리를 **"늘 늦다"**고 적는다 — `@ResponseBody` 메서드에서는 응답이 `postHandle` 전에 써지고 나가므로 헤더를 더하기에 너무 늦다고. 이 판의 동작은 작은 본문에서 문서와 다르다. 그래서 **어느 쪽에도 기대지 않는다** — 작은 응답의 테스트에서 붙던 헤더가 큰 응답에서 사라진다.
- 본문과 함께 나가야 하는 헤더는 문서가 권하는 대로 **`ResponseBodyAdvice`**(`@ControllerAdvice` 빈)의 `beforeBodyWrite` 에서 단다. 본문을 쓰기 직전에 불리므로 크기와 상관없이 붙는다. 걸린 시간처럼 끝나야 아는 값은 헤더가 아니라 로그나 지표로 남긴다.
- `/export/fail` — 예외로 끝났으므로 `postHandle` 은 불리지 않았다. 풀 해석기가 없어 500 이다.

### 8. 둘 다 `choi's cart (request #2)` 를 받는다 — 컨트롤러는 하나이고 스레드는 둘이다

**출력**

```text
===== 명령: java q8.Q8Field 2>/dev/null =====
  park 이 받은 것: choi's cart (request #2)
  choi 가 받은 것: choi's cart (request #2)
```

(질문의 컨트롤러에 두 요청을 질문의 차례로 겹쳐 보내는 `main` 을 더해 돌렸다.)

**왜 그런가**

- 컨트롤러는 빈이고 기본 범위가 싱글턴이다. **객체는 하나**다. 요청은 저마다 컨테이너의 다른 스레드가 맡는다 — **스레드는 둘**이다.
- `park` 의 요청이 `this.owner = "park"` 를 적고 기다리는 동안 `choi` 의 요청이 같은 필드에 `"choi"` 를 적었다. `park` 의 요청이 이어졌을 때 읽은 것은 `choi` 다. `requests` 도 같다 — 둘이 함께 올린 2 를 둘 다 읽었다.
- `park` 은 **남의 장바구니**를 받았다. 오류도 경고도 없고, 요청을 하나씩 보내는 테스트에서는 언제나 맞게 보인다.
- 고침: 요청마다 다른 값은 필드에 두지 않는다. `owner` 는 이미 메서드의 인자로 들어와 있으니 그것을 그대로 쓴다(`owner + "'s cart"`). 요청 수를 세는 것처럼 여러 요청이 함께 쓰는 값이 꼭 필요하면 `AtomicInteger` 같은 스레드에 안전한 것에 두고, 올린 결과를 지역 변수로 받아 쓴다.
- 컨트롤러의 필드에 둬도 되는 것은 주입받은 다른 빈처럼 **만든 뒤에 바뀌지 않는 것**이다.

### 9. ① ③ ④ 는 문서의 보장, ② 는 구현(이 판 — 문서와 다르다), ⑤ 는 이 PC의 관찰

**왜 그런가**

- ① **문서의 보장** — 참조 문서 「Controller Advice」가 어드바이스의 `@ExceptionHandler` 는 컨트롤러 안의 것 뒤에 쓰인다고 적는다.
- ② **구현(이 판) — 문서와 다르다** — 참조 문서 「Interception」은 그렇게 적는다. 그런데 이 판(7.1.1)은 변환기의 `flush()` 를 기본으로 무시해(`ServletServerHttpResponse` — 7.0.6 부터), 작은 본문에서는 `postHandle` 때 응답이 나가지 않았고 헤더가 붙었다. 큰 본문에서만 문서대로다. 둘이 다르므로 어느 쪽에도 기대지 않고 `ResponseBodyAdvice` 를 쓴다.
- ③ **문서의 보장** — `HandlerInterceptor.afterCompletion` 의 Javadoc 이 그 인자가 해석기로 처리된 예외를 담지 않는다고 적는다.
- ④ **문서의 보장** — `StringHttpMessageConverter` 의 인자 없는 생성자의 Javadoc 이 ISO-8859-1 을 기본 문자 집합으로 쓴다고 적는다. Javadoc 도 문서다. (Spring Boot 는 이 기본값을 UTF-8 로 바꾼다 — 그것은 Boot 문서의 문장이다.)
- ⑤ **이 PC의 관찰** — 문서는 해석기가 "요청 매핑 중이나 핸들러가 던진 예외"를 맡는다고 적을 뿐, 필터의 예외가 닿지 않는다는 문장은 없다. 필터가 `DispatcherServlet` 바깥이라는 구조에서 따라 나오고, 돌려서 확인했다.
- 나누는 기준은 01번과 같다 — 문서의 문장을 댈 수 있는가, 소스의 자리와 출력만 댈 수 있는가. ② 처럼 둘이 다르면 그 사실 자체를 적어 둔다.

## 실행 환경

출력은 Spring Framework 7.1.1 · Tomcat 11.0.30 · Jackson 3.3.1 · JDK 21(Temurin 21.0.5) · Ubuntu 24.04.5 LTS 에서 Spring Boot 없이 실제로 돌려 받은 것이다. 표준 출력만 실었고 글자는 고치지 않았다. Tomcat 이 만든 HTML 오류 쪽은 `<h1>` 의 글자만 남겨 찍게 했다. 질문의 소스에 찍는 줄을 더해 돌린 곳은 그 자리에 적었다. 9번은 돌린 것이 아니라 정리 글의 「구현 세부사항 대 언어 보장」 표에서 온다.
