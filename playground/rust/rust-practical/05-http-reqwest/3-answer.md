# rust/rust-practical/05 — HTTP with Reqwest — 정답

> 복습 때 이 파일은 **맨 마지막에만** 연다.\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).

## 퀴즈 정답

### 1. `Get` 과 이어 붙은 URL, 그리고 200 OK 와 유저 배열

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)

```text
  -> Get https://api.example.com/v1/users
  <- 200 OK
  응답: [{"id":1,"name":"Alice"},{"id":2,"name":"Bob"}]
```

**왜 그런가**
메서드는 `{:?}` 로 찍히므로 `derive(Debug)` 의 변형 이름 `Get` 이 나온다.
URL 은 `full_url` 이 `base_url` 뒤에 `/users` 를 이어 붙인 것이다.
GET 요청이라 바디가 `None` 이므로 `Body:` 줄은 없다.
(Get, `/users` 포함) 팔이 200 과 유저 배열을 주고, 200 은 2xx 라 `OK` 가 찍힌다.
근거: 2-summary 「동작 방식 (2)」 · 「동작 방식 (3)」.

### 2. `<- 404 FAIL` 이 찍히지만 패닉하지 않는다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)

```text
  -> Put https://api.example.com/v1/users
     Body: {"name":"Dan"}
  <- 404 FAIL
404
```

**왜 그런가**
매칭 팔은 Get · Post · Delete 만 따로 다루므로 `Put` 은 마지막 팔로 가 404 를 받는다.
404 는 2xx 가 아니라 `FAIL` 이 찍힌다.
그래도 시뮬레이션의 `send` 는 늘 `Ok(response)` 를 돌려주므로 `unwrap()` 은 패닉하지 않고, 뒤의 `println!` 이 상태 404 를 찍는다.
`json(..)` 으로 바디를 채웠으므로 `Body:` 줄도 나온다.
근거: 2-summary 「동작 방식 (3)」 · 「어디서 틀리나 2」.

### 3. 두 URL 이 그대로 이어 붙고, 404 팔로 간다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)
`rb.url` 은 `https://api.example.com/v1https://other.example.com/ping` 이다.
`send` 하면 메서드는 `Get` 이지만 URL 에 `/users` 가 없으므로 첫 팔의 가드가 거짓이고, 404 팔로 간다(`<- 404 FAIL`).

**왜 그런가**
`full_url` 은 `base_url` 이 비어 있는지만 보고, 비어 있지 않으면 `format!("{}{}", ..)` 로 붙인다.
원본 주석의 「절대 URL이면 그대로 사용」은 코드가 하는 일과 맞지 않는다.
근거: 2-summary 「동작 방식 (2)」 · 「어디서 틀리나 3」.

### 4. 하나씩 `{` · `}` 로 찍힌다 — 포맷 문자열의 이스케이프다

**예상** (실행하지 않음 — 코드를 읽어 추론한 것이다)
`async fn main() -> Result<(), reqwest::Error> {{` 는 `{` 하나로, `json!({{"name": "Alice"}})` 는 `json!({"name": "Alice"})` 로 찍힌다.

**왜 그런가**
`println!` 의 첫 인자는 원시 문자열이어도 포맷 문자열로 읽힌다.
포맷 문자열에서 `{` 는 자리표시자의 시작이므로, 글자 그대로의 중괄호는 `{{` · `}}` 로 겹쳐 써야 한다.
원시 문자열 `r#"..."#` 은 `"` 를 이스케이프하지 않게 해 줄 뿐, 중괄호 규칙은 그대로다.
근거: 2-summary 「동작 방식 (5)」 · 「문법 — 형태와 규칙」.

### 5. 커넥션 풀을 다시 쓰기 위해서다 — 시뮬레이션에는 풀이 없다

`reqwest::Client` 는 내부에 커넥션 풀을 가진다.
같은 `Client` 를 쓰면 앞서 맺은 연결을 다시 쓸 수 있고, 요청마다 새로 만들면 그 기회를 버린다.
시뮬레이션의 `Client` 는 기본 URL · 기본 헤더 · 타임아웃만 들고 있어 풀이 없다.
그 주석은 실제 reqwest 에 대한 설명이며, 예제는 재사용하는 「습관」만 보여 준다.
근거: 2-summary 「동작 방식 (1)」 · 「어디서 틀리나 1 · 7」.

### 6. 점으로 이어 부르기와, 빌려 쓰기라서 남는 클라이언트

설정 메서드가 `mut self` 를 받아 고친 뒤 `self` 를 돌려주므로, 돌려받은 값에 곧바로 다음 메서드를 부를 수 있다 — 그래서 `.base_url(..).default_header(..).timeout(..).build()` 처럼 한 줄로 잇는다.
`build(self)` · `send(self)` 는 빌더를 소비해 완성품을 만든다.
반면 `Client::get(&self, ..)` 은 클라이언트를 빌리기만 하므로, 요청을 만든 뒤에도 클라이언트의 소유권이 그대로 남는다.
그래서 같은 `client` 로 GET · POST · DELETE · `fetch_users(&client)` 를 잇달아 부를 수 있다.
근거: 2-summary 「동작 방식 (1)」 · 「동작 방식 (2)」 · 「문법 — 형태와 규칙」.

### 7. 그 요청만 `other`, 다음 요청은 `rust-app/1.0` · `text/plain` 이 남는다

그 요청의 `User-Agent` 는 `other` 다 — `insert` 가 같은 키를 나중 값으로 덮는다.
다음 요청은 다시 `rust-app/1.0` 이다 — `RequestBuilder::new` 가 기본 헤더의 `clone()` 에서 시작하므로 앞 요청의 변경이 클라이언트에 닿지 않는다.
`.json(..)` 뒤에 `.header("Content-Type", "text/plain")` 을 부르면 `text/plain` 이 남는다(바디는 그대로다).
근거: 2-summary 「동작 방식 (2)」 · 「어디서 틀리나 4」.

### 8. 보내기 · 상태 검사 · 파싱 단계 — `Network` 는 생기지 않는다

`Network` 는 `send()` 가 `Err` 를 줄 때 `map_err` 로 바뀌어 생긴다.
`Status` 는 `send` 가 `Ok` 를 줬지만 `is_success()` 가 거짓일 때 `if` 에서 생긴다.
`Parse` 는 `json::<String>()` 이 `Err` 를 줄 때 `map_err` 로 바뀌어 생긴다.
시뮬레이션의 `send` 는 늘 `Ok` 이므로 `Network` 는 끝내 생기지 않는다.
덧붙여 `fetch_users` 가 부르는 GET `/users` 는 늘 200 과 `[` 로 시작하는 바디를 받으므로, 이 함수는 시뮬레이션 안에서 늘 `Ok` 다.
근거: 2-summary 「동작 방식 (4)」.

### 9. `String` → `ApiError` 변환이 없고, 404 도 `Ok` 로 오기 때문이다

`?` 는 `Err` 를 함수 밖으로 돌려줄 때 그 에러를 함수의 에러 타입으로 `From` 변환해 보려 한다.
`fetch_users` 의 에러 타입은 `ApiError` 인데 `String` 에서 `ApiError` 로 가는 변환은 정의돼 있지 않아 컴파일되지 않는다.
`map_err(|e| ApiError::Network(e))` 가 그 변환을 손으로 해 준다.
상태 코드는 `send` 의 `Err` 로 오지 않는다 — 404 도 `Ok(response)` 안에 담겨 오므로, `?` 로는 잡히지 않고 `is_success()` 를 `if` 로 따로 봐야 한다.
원본 팁처럼 `match` 로 갈래를 나눠도 같은 일을 할 수 있다.
근거: 2-summary 「동작 방식 (4)」 · 「어디서 틀리나 2」.

### 10. `send()` 뒤와 `json()` 뒤 — 변환은 serde 가 맡는다

실제 코드는 `.send().await?.json().await?` 꼴이다.
응답을 받는 `send()` 가 비동기이고, 바디를 다 받아 읽어야 하는 `json()` 도 비동기이기 때문이다.
`Vec<User>` 로 바꾸는 일은 reqwest 의 `json` feature 가 serde 로 자동 역직렬화해 처리한다.
시뮬레이션의 `json<T>` 는 `T` 를 쓰지 않고 바디 문자열만 복사하므로 그 변환이 없다.
근거: 2-summary 「동작 방식 (5)」 · 「어디서 틀리나 6」.

## 실습 정답

### 실습 1. reqwest 꼴을 흉내 낸 HTTP 클라이언트 시뮬레이션

**요구 조건 → 정답 코드의 자리**

| 요구 조건 | 정답 코드 |
|---|---|
| 1. 자료형 셋 | `enum Method` · `struct Request` · `struct Response` (`#[derive(Debug)]`) |
| 2. 2xx 판정 | `Response::is_success` — `(200..300).contains(&self.status)` |
| 3. JSON 흉내 파싱 | `Response::json<T>` — `starts_with('{') \|\| starts_with('[')` |
| 4. 빌더 시작값 | `HttpClient::new` — `timeout_ms: 30000` |
| 5. 설정 체이닝 | `HttpClient::base_url` · `default_header` · `timeout` (`mut self` → `self`) |
| 6. 완성 | `HttpClient::build` → `Client` |
| 7. 메서드별 요청 시작 | `Client::get` · `post` · `put` · `delete` → `RequestBuilder::new(..)` |
| 8. URL 결합 | `Client::full_url` — `is_empty()` 검사 · `format!("{}{}", ..)` |
| 9. 기본 헤더 복제 | `RequestBuilder::new` — `default_headers.clone()` · `body: None` |
| 10. 헤더 · JSON · 인증 | `RequestBuilder::header` · `json` · `bearer_auth` |
| 11. 보내는 줄 찍기 | `send` — `println!("  -> {:?} {}", ..)` · `if let Some(ref body)` |
| 12. 응답 매칭 | `send` 안의 `match (&request.method, request.url.as_str())` 네 팔 |
| 13. 상태 줄 · `Ok` | `send` — `println!("  <- {} {}", ..)` · `Ok(response)` |
| 14. 에러 갈래 · 문장 | `enum ApiError` · `impl std::fmt::Display for ApiError` |
| 15. 감싼 호출 | `fetch_users` — `map_err(\|e\| ApiError::Network(e))?` · `ApiError::Status` · `map_err(\|e\| ApiError::Parse(e))` |
| 16. 클라이언트 한 번 만들기 | `main` 의 `HttpClient::new().base_url(..).default_header(..).timeout(5000).build()` |
| 17. GET · POST · DELETE 시연 | `main` 의 `--- GET 요청 ---` · `--- POST 요청 ---` · `--- DELETE 요청 ---` 구간 |
| 18. 에러 처리 시연 | `main` 의 `match fetch_users(&client)` |
| 19. 실제 reqwest 꼴 | `main` 끝의 `println!(r#"..."#)` (`{{` · `}}`) |

**정답 코드** — study-practice 의 줄 단위 주석판이다(코드 동작은 원본 예제와 같다).

`rust/rust-practical/reference/http-reqwest.rs`

```rust
// [실전 Rust] HTTP with Reqwest
// 설명: reqwest로 HTTP 요청. GET/POST, JSON 바디, 헤더, 에러 처리 패턴
// 팁: reqwest::Client는 내부에 커넥션 풀을 가지므로 재사용한다(매번 생성하지 않는다). .json() 메서드로 serde 직렬화/역직렬화가 자동으로 된다. 에러 처리는 match나 map_err로 HTTP 에러, 네트워크 에러, 파싱 에러를 구분한다.

// === HTTP 클라이언트 패턴: reqwest 스타일 시뮬레이션 ===
// Cargo.toml:
//   reqwest = { version = "0.12", features = ["json"] }
//   tokio = { version = "1", features = ["full"] }

// 헤더 저장용
use std::collections::HashMap;

// ===== HTTP 클라이언트 시뮬레이션 =====

// HTTP 메서드 - 실제 reqwest::Method 대응
#[derive(Debug)]
enum Method {
    Get,
    Post,
    Put,
    Delete,
}

// 요청 - URL, 메서드, 헤더, 바디
#[derive(Debug)]
struct Request {
    method: Method,
    url: String,
    headers: HashMap<String, String>,
    body: Option<String>,
}

// 응답 - 상태 코드, 헤더, 바디
#[derive(Debug)]
struct Response {
    status: u16,
    headers: HashMap<String, String>,
    body: String,
}

impl Response {
    // 2xx 상태 검사 - reqwest의 status().is_success()와 동일
    fn is_success(&self) -> bool {
        (200..300).contains(&self.status)
    }

    // JSON 파싱 (시뮬레이션) - 실제로는 .json::<T>().await
    fn json<T>(&self) -> Result<String, String> {
        // 실제로는 serde_json::from_str 사용
        if self.body.starts_with('{') || self.body.starts_with('[') {
            Ok(self.body.clone())
        } else {
            Err("JSON 파싱 실패".to_string())
        }
    }
}

// 빌더 패턴의 HTTP 클라이언트 - reqwest::ClientBuilder 모방
struct HttpClient {
    base_url: String,
    default_headers: HashMap<String, String>,
    // 타임아웃 (밀리초)
    timeout_ms: u64,
}

impl HttpClient {
    // 빌더 시작
    fn new() -> Self {
        HttpClient {
            base_url: String::new(),
            default_headers: HashMap::new(),
            timeout_ms: 30000,
        }
    }

    // 기본 URL 설정 (모든 요청 앞에 prepend)
    fn base_url(mut self, url: &str) -> Self {
        self.base_url = url.to_string();
        self
    }

    // 모든 요청에 자동 추가될 헤더 (User-Agent, Auth 등)
    fn default_header(mut self, key: &str, value: &str) -> Self {
        self.default_headers.insert(key.to_string(), value.to_string());
        self
    }

    // 타임아웃 설정
    fn timeout(mut self, ms: u64) -> Self {
        self.timeout_ms = ms;
        self
    }

    // 빌드 - 사용 가능한 Client 반환
    fn build(self) -> Client {
        Client {
            base_url: self.base_url,
            default_headers: self.default_headers,
            timeout_ms: self.timeout_ms,
        }
    }
}

// 실제 요청을 발행하는 클라이언트 (재사용 권장 - 내부 커넥션 풀)
struct Client {
    base_url: String,
    default_headers: HashMap<String, String>,
    timeout_ms: u64,
}

impl Client {
    // GET 요청 시작
    fn get(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Get, &self.full_url(path), &self.default_headers)
    }

    // POST 요청 시작
    fn post(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Post, &self.full_url(path), &self.default_headers)
    }

    // PUT 요청 시작
    fn put(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Put, &self.full_url(path), &self.default_headers)
    }

    // DELETE 요청 시작
    fn delete(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Delete, &self.full_url(path), &self.default_headers)
    }

    // base_url과 path 결합 - 절대 URL이면 그대로 사용
    fn full_url(&self, path: &str) -> String {
        if self.base_url.is_empty() {
            path.to_string()
        } else {
            format!("{}{}", self.base_url, path)
        }
    }
}

// 요청 빌더 - 헤더/바디/인증을 체이닝으로 추가
struct RequestBuilder {
    method: Method,
    url: String,
    headers: HashMap<String, String>,
    body: Option<String>,
}

impl RequestBuilder {
    // 기본 헤더를 복제하여 시작
    fn new(method: Method, url: &str, default_headers: &HashMap<String, String>) -> Self {
        RequestBuilder {
            method,
            url: url.to_string(),
            headers: default_headers.clone(),
            body: None,
        }
    }

    // 추가 헤더 설정
    fn header(mut self, key: &str, value: &str) -> Self {
        self.headers.insert(key.to_string(), value.to_string());
        self
    }

    // JSON 바디 설정 - Content-Type 자동 추가 (reqwest의 .json(&body)와 동일)
    fn json(mut self, body: &str) -> Self {
        self.headers.insert("Content-Type".to_string(), "application/json".to_string());
        self.body = Some(body.to_string());
        self
    }

    // Bearer 토큰 인증 - Authorization: Bearer <token>
    fn bearer_auth(mut self, token: &str) -> Self {
        self.headers.insert("Authorization".to_string(), format!("Bearer {}", token));
        self
    }

    // 요청 전송 - 실제 reqwest는 async .send().await
    fn send(self) -> Result<Response, String> {
        let request = Request {
            method: self.method,
            url: self.url.clone(),
            headers: self.headers,
            body: self.body,
        };

        // 디버그 출력
        println!("  -> {:?} {}", request.method, request.url);
        if let Some(ref body) = request.body {
            println!("     Body: {}", body);
        }

        // 시뮬레이션된 응답 - URL 패턴별 응답 매칭
        let response = match (&request.method, request.url.as_str()) {
            // GET /users -> 유저 목록
            (Method::Get, url) if url.contains("/users") => Response {
                status: 200,
                headers: HashMap::from([
                    ("Content-Type".to_string(), "application/json".to_string()),
                ]),
                body: r#"[{"id":1,"name":"Alice"},{"id":2,"name":"Bob"}]"#.to_string(),
            },
            // POST /users -> 201 Created
            (Method::Post, url) if url.contains("/users") => Response {
                status: 201,
                headers: HashMap::new(),
                body: r#"{"id":3,"name":"Charlie","created":true}"#.to_string(),
            },
            // DELETE -> 204 No Content
            (Method::Delete, _) => Response {
                status: 204,
                headers: HashMap::new(),
                body: String::new(),
            },
            // 기타 -> 404
            _ => Response {
                status: 404,
                headers: HashMap::new(),
                body: r#"{"error":"Not Found"}"#.to_string(),
            },
        };

        println!("  <- {} {}", response.status, if response.is_success() { "OK" } else { "FAIL" });
        Ok(response)
    }
}

// ===== 에러 처리 패턴 =====

// API 호출에서 발생하는 3가지 에러 카테고리 - thiserror로 자동화 가능
#[derive(Debug)]
enum ApiError {
    // 연결 실패, DNS 실패 등
    Network(String),
    // 4xx/5xx 응답
    Status(u16, String),
    // JSON 디시리얼라이즈 실패
    Parse(String),
}

// 에러 메시지 포맷팅
impl std::fmt::Display for ApiError {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        match self {
            ApiError::Network(msg) => write!(f, "네트워크 에러: {}", msg),
            ApiError::Status(code, msg) => write!(f, "HTTP {}: {}", code, msg),
            ApiError::Parse(msg) => write!(f, "파싱 에러: {}", msg),
        }
    }
}

// 실제 API 호출 함수 - 에러 카테고리별로 매핑
fn fetch_users(client: &Client) -> Result<String, ApiError> {
    // 네트워크 에러는 ApiError::Network로 변환
    let response = client.get("/users")
        .header("Accept", "application/json")
        .send()
        .map_err(|e| ApiError::Network(e))?;

    // HTTP 상태 코드 검사
    if !response.is_success() {
        return Err(ApiError::Status(response.status, response.body));
    }

    // JSON 파싱 에러는 ApiError::Parse로 변환
    response.json::<String>()
        .map_err(|e| ApiError::Parse(e))
}

fn main() {
    println!("=== HTTP 클라이언트 패턴 ===");

    // 클라이언트 생성 (빌더 패턴) - 한 번 만들고 재사용
    let client = HttpClient::new()
        .base_url("https://api.example.com/v1")
        .default_header("User-Agent", "rust-app/1.0")
        .timeout(5000)
        .build();

    println!("\n--- GET 요청 ---");
    // GET + Accept 헤더 + Bearer 인증
    let resp = client.get("/users")
        .header("Accept", "application/json")
        .bearer_auth("my-token-123")
        .send()
        .unwrap();
    println!("  응답: {}", resp.body);

    println!("\n--- POST 요청 ---");
    // POST + JSON 바디
    let resp = client.post("/users")
        .json(r#"{"name":"Charlie","email":"charlie@example.com"}"#)
        .bearer_auth("my-token-123")
        .send()
        .unwrap();
    println!("  응답: {}", resp.body);

    println!("\n--- DELETE 요청 ---");
    // DELETE - 204 No Content
    let resp = client.delete("/users/3")
        .bearer_auth("my-token-123")
        .send()
        .unwrap();
    println!("  상태: {} (No Content)", resp.status);

    println!("\n--- 에러 처리 ---");
    // 카테고리별 에러 처리 시연
    match fetch_users(&client) {
        Ok(users) => println!("  유저 목록: {}", users),
        Err(e) => println!("  에러: {}", e),
    }

    // 실제 reqwest 코드 패턴
    println!("\n=== 실제 reqwest 사용 코드 ===");
    println!(r#"
// #[tokio::main]
// async fn main() -> Result<(), reqwest::Error> {{
//     let client = reqwest::Client::new();
//
//     // GET
//     let users: Vec<User> = client.get("https://api.example.com/users")
//         .bearer_auth("token")
//         .send()
//         .await?
//         .json()
//         .await?;
//
//     // POST
//     let new_user = client.post("https://api.example.com/users")
//         .json(&serde_json::json!({{"name": "Alice"}}))
//         .send()
//         .await?;
//
//     Ok(())
// }}
"#);
}
```

원본 예제의 조각(study-site 항목 데이터) — 위 정답 코드가 원본의 줄 · 주석을 고쳐 써서 원본의 줄 가운데 글에 없는 것이 있다. 원본 그대로 싣는다:

```rust
// === HTTP 클라이언트 패턴: reqwest 스타일 시뮬레이션 ===
// Cargo.toml:
//   reqwest = { version = "0.12", features = ["json"] }
//   tokio = { version = "1", features = ["full"] }

use std::collections::HashMap;

// ===== HTTP 클라이언트 시뮬레이션 =====

#[derive(Debug)]
enum Method {
    Get,
    Post,
    Put,
    Delete,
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
        (200..300).contains(&self.status)
    }

    fn json<T>(&self) -> Result<String, String> {
        // 실제로는 serde_json::from_str 사용
        if self.body.starts_with('{') || self.body.starts_with('[') {
            Ok(self.body.clone())
        } else {
            Err("JSON 파싱 실패".to_string())
        }
    }
}

// 빌더 패턴의 HTTP 클라이언트
struct HttpClient {
    base_url: String,
    default_headers: HashMap<String, String>,
    timeout_ms: u64,
}

impl HttpClient {
    fn new() -> Self {
        HttpClient {
            base_url: String::new(),
            default_headers: HashMap::new(),
            timeout_ms: 30000,
        }
    }

    fn base_url(mut self, url: &str) -> Self {
        self.base_url = url.to_string();
        self
    }

    fn default_header(mut self, key: &str, value: &str) -> Self {
        self.default_headers.insert(key.to_string(), value.to_string());
        self
    }

    fn timeout(mut self, ms: u64) -> Self {
        self.timeout_ms = ms;
        self
    }

    fn build(self) -> Client {
        Client {
            base_url: self.base_url,
            default_headers: self.default_headers,
            timeout_ms: self.timeout_ms,
        }
    }
}

struct Client {
    base_url: String,
    default_headers: HashMap<String, String>,
    timeout_ms: u64,
}

impl Client {
    fn get(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Get, &self.full_url(path), &self.default_headers)
    }

    fn post(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Post, &self.full_url(path), &self.default_headers)
    }

    fn put(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Put, &self.full_url(path), &self.default_headers)
    }

    fn delete(&self, path: &str) -> RequestBuilder {
        RequestBuilder::new(Method::Delete, &self.full_url(path), &self.default_headers)
    }

    fn full_url(&self, path: &str) -> String {
        if self.base_url.is_empty() {
            path.to_string()
        } else {
            format!("{}{}", self.base_url, path)
        }
    }
}

struct RequestBuilder {
    method: Method,
    url: String,
    headers: HashMap<String, String>,
    body: Option<String>,
}

impl RequestBuilder {
    fn new(method: Method, url: &str, default_headers: &HashMap<String, String>) -> Self {
        RequestBuilder {
            method,
            url: url.to_string(),
            headers: default_headers.clone(),
            body: None,
        }
    }

    fn header(mut self, key: &str, value: &str) -> Self {
        self.headers.insert(key.to_string(), value.to_string());
        self
    }

    fn json(mut self, body: &str) -> Self {
        self.headers.insert("Content-Type".to_string(), "application/json".to_string());
        self.body = Some(body.to_string());
        self
    }

    fn bearer_auth(mut self, token: &str) -> Self {
        self.headers.insert("Authorization".to_string(), format!("Bearer {}", token));
        self
    }

    fn send(self) -> Result<Response, String> {
        let request = Request {
            method: self.method,
            url: self.url.clone(),
            headers: self.headers,
            body: self.body,
        };

        println!("  -> {:?} {}", request.method, request.url);
        if let Some(ref body) = request.body {
            println!("     Body: {}", body);
        }

        // 시뮬레이션된 응답
        let response = match (&request.method, request.url.as_str()) {
            (Method::Get, url) if url.contains("/users") => Response {
                status: 200,
                headers: HashMap::from([
                    ("Content-Type".to_string(), "application/json".to_string()),
                ]),
                body: r#"[{"id":1,"name":"Alice"},{"id":2,"name":"Bob"}]"#.to_string(),
            },
            (Method::Post, url) if url.contains("/users") => Response {
                status: 201,
                headers: HashMap::new(),
                body: r#"{"id":3,"name":"Charlie","created":true}"#.to_string(),
            },
            (Method::Delete, _) => Response {
                status: 204,
                headers: HashMap::new(),
                body: String::new(),
            },
            _ => Response {
                status: 404,
                headers: HashMap::new(),
                body: r#"{"error":"Not Found"}"#.to_string(),
            },
        };

        println!("  <- {} {}", response.status, if response.is_success() { "OK" } else { "FAIL" });
        Ok(response)
    }
}

// ===== 에러 처리 패턴 =====

#[derive(Debug)]
enum ApiError {
    Network(String),
    Status(u16, String),
    Parse(String),
}

impl std::fmt::Display for ApiError {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        match self {
            ApiError::Network(msg) => write!(f, "네트워크 에러: {}", msg),
            ApiError::Status(code, msg) => write!(f, "HTTP {}: {}", code, msg),
            ApiError::Parse(msg) => write!(f, "파싱 에러: {}", msg),
        }
    }
}

fn fetch_users(client: &Client) -> Result<String, ApiError> {
    let response = client.get("/users")
        .header("Accept", "application/json")
        .send()
        .map_err(|e| ApiError::Network(e))?;

    if !response.is_success() {
        return Err(ApiError::Status(response.status, response.body));
    }

    response.json::<String>()
        .map_err(|e| ApiError::Parse(e))
}

fn main() {
    println!("=== HTTP 클라이언트 패턴 ===");

    // 클라이언트 생성 (빌더 패턴)
    let client = HttpClient::new()
        .base_url("https://api.example.com/v1")
        .default_header("User-Agent", "rust-app/1.0")
        .timeout(5000)
        .build();

    println!("\n--- GET 요청 ---");
    let resp = client.get("/users")
        .header("Accept", "application/json")
        .bearer_auth("my-token-123")
        .send()
        .unwrap();
    println!("  응답: {}", resp.body);

    println!("\n--- POST 요청 ---");
    let resp = client.post("/users")
        .json(r#"{"name":"Charlie","email":"charlie@example.com"}"#)
        .bearer_auth("my-token-123")
        .send()
        .unwrap();
    println!("  응답: {}", resp.body);

    println!("\n--- DELETE 요청 ---");
    let resp = client.delete("/users/3")
        .bearer_auth("my-token-123")
        .send()
        .unwrap();
    println!("  상태: {} (No Content)", resp.status);

    println!("\n--- 에러 처리 ---");
    match fetch_users(&client) {
        Ok(users) => println!("  유저 목록: {}", users),
        Err(e) => println!("  에러: {}", e),
    }

    println!("\n=== 실제 reqwest 사용 코드 ===");
    println!(r#"
// #[tokio::main]
// async fn main() -> Result<(), reqwest::Error> {{
//     let client = reqwest::Client::new();
//
//     // GET
//     let users: Vec<User> = client.get("https://api.example.com/users")
//         .bearer_auth("token")
//         .send()
//         .await?
//         .json()
//         .await?;
//
//     // POST
//     let new_user = client.post("https://api.example.com/users")
//         .json(&serde_json::json!({{"name": "Alice"}}))
//         .send()
//         .await?;
//
//     Ok(())
// }}
"#);
}
```

**실행 결과** — 실행하지 않음 — Rust 예제는 이 문서를 만들 때 컴파일 · 실행하지 않았다(cargo 로 돌려 확인한다).

**풀이 요점**
- 빌더 메서드는 `mut self` → `self`, 완성 메서드(`build` · `send`)는 `self` 를 소비하고, 재사용할 `Client` 의 메서드는 `&self` 를 빌린다.
- `RequestBuilder::new` 가 기본 헤더를 `clone()` 하므로 요청별 헤더 변경이 클라이언트에 새지 않는다.
- `send` 는 404 에도 `Ok` 를 돌려주므로 성공 판정은 `is_success()` 로 따로 한다.
- `fetch_users` 는 `map_err` 로 `String` 에러를 `ApiError` 갈래로 바꿔 `?` 와 반환 타입을 맞춘다.
- `json<T>` 의 `T` 는 실제 reqwest 의 꼴을 흉내 낸 장식이라 `json::<String>()` 처럼 터보피시로 정해 부른다.
- 포맷 문자열 안에서 글자 그대로의 중괄호를 찍으려면 원시 문자열이어도 `{{` · `}}` 로 쓴다.

## 실행 검증

| 무엇을 | 결과 |
|---|---|
| 예제 실행 | 실행하지 않음 — Rust 예제는 이 문서를 만들 때 컴파일 · 실행하지 않았다(cargo 로 돌려 확인한다) |
| 퀴즈 · 정리 · 실습의 서술 | `claude-opus-5-5` 가 원본 재료에서 쓴 것 — **사람 검수 전** |
| 다시 볼 것 | 언어 · 라이브러리 버전이 바뀌면 「예제 실행」 |
