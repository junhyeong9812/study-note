# rust/rust-practical/05 — HTTP with Reqwest — 질문

> 맨기억으로 먼저 답한다. 막히면 [2-summary.md](2-summary.md), 그래도 막히면 [3-answer.md](3-answer.md).\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 퀴즈

### 1. main 의 GET 요청이 찍는 줄 (예측)

```rust
// 질문용 발췌 — client 는 base_url "https://api.example.com/v1" 로 만들었다
let resp = client.get("/users")
    .header("Accept", "application/json")
    .bearer_auth("my-token-123")
    .send()
    .unwrap();
println!("  응답: {}", resp.body);
```

- `send` 가 찍는 첫 줄에서 메서드와 URL 은 어떤 글자로 나오나?
- 그 뒤로 찍히는 두 줄은 무엇인가?

### 2. PUT 으로 `/users` 를 보내면 (예측)

```rust
// 질문용 발췌 — 같은 client
let resp = client.put("/users").json(r#"{"name":"Dan"}"#).send().unwrap();
println!("{}", resp.status);
```

- `send` 가 찍는 상태 줄은 무엇인가?
- 이때 `unwrap()` 은 패닉하나?

### 3. 기본 URL 이 있는 클라이언트에 전체 URL 을 넘기면 (예측)

```rust
// 질문용 발췌 — base_url 은 "https://api.example.com/v1"
let rb = client.get("https://other.example.com/ping");
```

- `rb.url` 에는 어떤 문자열이 들어가나?
- 이 빌더로 `send` 하면 어느 응답 팔로 가나?

### 4. main 끝의 겹친 중괄호 (예측)

- `println!(r#"..."#)` 안에 적힌 `{{` 와 `}}` 는 화면에 어떤 글자로 찍히나?
- 원본은 왜 중괄호를 겹쳐 썼나?

### 5. `Client` 를 한 번만 만들라는 까닭 (왜)

- `reqwest::Client` 를 요청마다 새로 만들지 말고 재사용하라는 까닭은 무엇인가?
- 이 시뮬레이션의 `Client` 에도 그 까닭이 실제로 들어 있나?

### 6. 빌더는 `mut self` 를, `get` 은 `&self` 를 받는 까닭 (왜)

- 설정 메서드가 `self` 를 값으로 받아 다시 돌려주는 꼴은 무엇을 가능하게 하나?
- `Client::get` 이 `&self` 를 빌리는 것은 클라이언트 재사용과 어떻게 이어지나?

### 7. 같은 헤더 키가 두 번 들어오면 (경계)

- 기본 헤더 `User-Agent: rust-app/1.0` 을 가진 클라이언트에서 한 요청이 `.header("User-Agent", "other")` 를 부르면, 그 요청과 다음 요청의 `User-Agent` 는 각각 무엇인가?
- `.json(..)` 다음에 `.header("Content-Type", "text/plain")` 을 부르면 어느 값이 남나?

### 8. `ApiError` 세 갈래가 생기는 자리 (경계)

- `fetch_users` 에서 `Network` · `Status` · `Parse` 는 각각 어느 단계에서 생기나?
- 이 시뮬레이션에서 끝내 생길 수 없는 갈래는 무엇인가?

### 9. `map_err` 와 `?` 의 짝 (연결)

- `send()` 의 `Result<Response, String>` 에 `map_err` 없이 `?` 만 붙이면 왜 `fetch_users` 가 컴파일되지 않나?
- 상태 코드 검사는 왜 `?` 가 아니라 `if` 로 따로 하나?

### 10. 시뮬레이션에서 실제 reqwest 로 (연결)

- 실제 reqwest 코드에서 `.await` 는 체인의 어느 두 자리에 붙나?
- 시뮬레이션의 `json::<String>()` 이 실제에서 `Vec<User>` 를 돌려줄 때 그 변환은 누가 맡나?

## 실습

### 실습 1. reqwest 꼴을 흉내 낸 HTTP 클라이언트 시뮬레이션

**만들 것** — 네트워크 없이 reqwest 의 `Client` · `RequestBuilder` · `Response` 꼴을 흉내 내는 프로그램을 만든다.
GET · POST · DELETE 요청과 에러 갈래 처리를 시연하고, 끝에 실제 reqwest 코드의 꼴을 문자열로 찍는다.

**준비물** — 외부 크레이트는 필요 없다(표준 라이브러리 `HashMap` 만 쓴다).
reqwest 를 흉내 낸 것이며, 실제 reqwest 를 쓰려면 `reqwest = { version = "0.12", features = ["json"] }` 와 `tokio = { version = "1", features = ["full"] }` 가 필요하다.

**요구 조건**

1단계 — 자료형

1. `Method`(Get · Post · Put · Delete) · `Request`(메서드 · URL · 헤더 · `Option` 바디) · `Response`(`u16` 상태 · 헤더 · 바디) 를 `#[derive(Debug)]` 로 둔다.
2. `Response::is_success` 는 상태가 200 이상 300 미만이면 참을 돌려준다.
3. `Response::json<T>` 는 바디가 `{` 나 `[` 로 시작하면 바디 복사본을 `Ok` 로, 아니면 `Err("JSON 파싱 실패")` 를 돌려준다.

2단계 — 클라이언트 빌더

4. `HttpClient::new` 는 빈 기본 URL · 빈 기본 헤더 · 타임아웃 30000ms 로 시작한다.
5. `base_url` · `default_header` · `timeout` 은 `mut self` 를 받아 값을 고치고 `self` 를 돌려준다.
6. `build` 는 세 값을 옮겨 `Client` 를 만든다.
7. `Client` 의 `get` · `post` · `put` · `delete` 는 `full_url(path)` 와 기본 헤더로 해당 메서드의 `RequestBuilder` 를 만든다.
8. `full_url` 은 기본 URL 이 비면 `path` 를 그대로, 아니면 기본 URL 뒤에 `path` 를 이어 붙인다.

3단계 — 요청 빌더

9. `RequestBuilder::new` 는 기본 헤더를 복제해 시작하고 바디는 `None` 이다.
10. `header` 는 헤더 하나를 넣고, `json` 은 `Content-Type: application/json` 을 넣고 바디를 채우며, `bearer_auth` 는 `Authorization: Bearer <토큰>` 을 넣는다 — 셋 다 `self` 를 돌려준다.
11. `send` 는 `Request` 를 만들고 `  -> <메서드 Debug> <URL>` 줄을, 바디가 있으면 `     Body: <바디>` 줄을 찍는다.
12. `send` 는 (Get, URL 에 `/users`) → 200 과 유저 둘의 JSON 배열, (Post, URL 에 `/users`) → 201 과 Charlie 를 만든 JSON 객체, (Delete, 아무 URL) → 204 와 빈 바디, 그 밖 → 404 와 `{"error":"Not Found"}` 로 응답을 정한다.
13. `send` 는 `  <- <상태> OK|FAIL` 줄을 찍고(`is_success` 로 고른다) 응답을 `Ok` 로 돌려준다.

4단계 — 에러 처리

14. `ApiError` 는 `Network(String)` · `Status(u16, String)` · `Parse(String)` 셋이고, `Display` 로 `네트워크 에러: ..` · `HTTP <코드>: ..` · `파싱 에러: ..` 를 만든다.
15. `fetch_users` 는 `Accept: application/json` 을 붙인 GET `/users` 를 보내, `send` 실패는 `Network`, 성공이 아닌 상태는 `Status(상태, 바디)`, `json` 실패는 `Parse` 로 바꿔 돌려준다.

5단계 — main

16. 클라이언트를 기본 URL `https://api.example.com/v1` · 기본 헤더 `User-Agent: rust-app/1.0` · 타임아웃 5000 으로 한 번 만든다.
17. 같은 클라이언트로 GET `/users`(Accept 헤더 · Bearer 인증) 의 응답 바디를, POST `/users`(JSON 바디 · Bearer 인증) 의 응답 바디를, DELETE `/users/3`(Bearer 인증) 의 상태를 `(No Content)` 와 함께 찍는다 — 각 구간 앞에 `--- GET 요청 ---` 같은 제목 줄을 둔다.
18. `fetch_users` 의 결과를 `match` 로 `  유저 목록: ..` 또는 `  에러: ..` 로 찍는다.
19. 마지막에 `=== 실제 reqwest 사용 코드 ===` 제목과 함께 `#[tokio::main]` 비동기 `main` 의 GET · POST 꼴을 원시 문자열 `println!` 으로 찍는다(중괄호는 겹쳐 쓴다).

**시작 코드**

```rust
use std::collections::HashMap;

#[derive(Debug)]
enum Method {
    // TODO: Get · Post · Put · Delete
}

#[derive(Debug)]
struct Request {
    method: Method,
    url: String,
    headers: HashMap<String, String>,
    body: Option<String>,
}

#[derive(Debug)]
struct Response {
    status: u16,
    headers: HashMap<String, String>,
    body: String,
}

impl Response {
    fn is_success(&self) -> bool {
        todo!() // TODO: 2xx 인가
    }

    fn json<T>(&self) -> Result<String, String> {
        todo!() // TODO: '{' 나 '[' 로 시작하면 Ok
    }
}

struct HttpClient {
    base_url: String,
    default_headers: HashMap<String, String>,
    timeout_ms: u64,
}

impl HttpClient {
    fn new() -> Self { todo!() }
    fn base_url(mut self, url: &str) -> Self { todo!() }
    fn default_header(mut self, key: &str, value: &str) -> Self { todo!() }
    fn timeout(mut self, ms: u64) -> Self { todo!() }
    fn build(self) -> Client { todo!() }
}

struct Client {
    base_url: String,
    default_headers: HashMap<String, String>,
    timeout_ms: u64,
}

impl Client {
    fn get(&self, path: &str) -> RequestBuilder { todo!() }
    // TODO: post · put · delete
    fn full_url(&self, path: &str) -> String { todo!() }
}

struct RequestBuilder {
    method: Method,
    url: String,
    headers: HashMap<String, String>,
    body: Option<String>,
}

impl RequestBuilder {
    fn new(method: Method, url: &str, default_headers: &HashMap<String, String>) -> Self { todo!() }
    fn header(mut self, key: &str, value: &str) -> Self { todo!() }
    fn json(mut self, body: &str) -> Self { todo!() }
    fn bearer_auth(mut self, token: &str) -> Self { todo!() }

    fn send(self) -> Result<Response, String> {
        // TODO: Request 만들기 → "  -> .." 줄 → Body 줄 → (메서드, URL) 매칭 → "  <- .." 줄 → Ok
        todo!()
    }
}

#[derive(Debug)]
enum ApiError {
    // TODO: Network · Status · Parse
}

impl std::fmt::Display for ApiError {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        todo!() // TODO: 갈래마다 다른 문장
    }
}

fn fetch_users(client: &Client) -> Result<String, ApiError> {
    todo!() // TODO: send → map_err ? → is_success 검사 → json map_err
}

fn main() {
    println!("=== HTTP 클라이언트 패턴 ===");
    // TODO: 클라이언트 한 번 만들기
    // TODO: GET · POST · DELETE · 에러 처리 · 실제 reqwest 코드 꼴 찍기
}
```

**확인 방법** — `rustc http-reqwest.rs && ./http-reqwest` 로 돌린다.
GET 구간에 `<- 200 OK`, POST 구간에 `Body:` 줄과 `<- 201 OK`, DELETE 구간에 `<- 204 OK` 와 `상태: 204 (No Content)`, 에러 처리 구간에 `유저 목록:` 줄이 나오는지 본다.
마지막 블록의 중괄호가 하나씩 찍히는지도 본다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
