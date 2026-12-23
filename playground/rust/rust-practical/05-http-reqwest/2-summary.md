# rust/rust-practical/05 — HTTP with Reqwest — 정리 (힌트)

> 출처 — study-site 항목 `rust/http-reqwest`(항목 데이터 `data/rust/practical.json`) · 정답 코드 study-practice `rust/rust-practical/reference/http-reqwest.rs`\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).\
> 실행 — 실행하지 않음 — Rust 예제는 이 문서를 만들 때 컴파일 · 실행하지 않았다(cargo 로 돌려 확인한다).

## 한눈에 — 쉽게 말하면

**reqwest 로 HTTP 요청을 보내는 일은 「단골 택배 창구에 소포 맡기기」와 같다.**
창구(클라이언트)는 한 번 등록해 두고 계속 쓴다.
소포마다 송장(요청 빌더)에 받는 주소 · 붙임표(헤더) · 내용물(바디)을 적어 창구에 낸다(`send`).
돌아온 영수증(응답)에는 처리 번호(상태 코드)와 회신 내용(바디)이 적혀 있다.
reqwest 의 `Client` → `RequestBuilder` → `Response` 도 똑같은 구조다.

| 비유 | 실체 |
|---|---|
| 단골 택배 창구 | `Client` (한 번 만들고 재사용) |
| 창구 등록 서류 | `HttpClient` 빌더 (기본 URL · 기본 헤더 · 타임아웃) |
| 송장 | `RequestBuilder` (메서드 · URL · 헤더 · 바디) |
| 붙임표 | 헤더 (`Accept` · `Authorization` · `Content-Type`) |
| 창구에 내기 | `.send()` |
| 영수증 | `Response` (상태 코드 · 바디) |
| 배송 사고의 종류 | `ApiError` (`Network` · `Status` · `Parse`) |

```text
HttpClient::new()
   .base_url(..) .default_header(..) .timeout(..)
   .build()  ─────────────▶ Client          (한 번 만들고 재사용)
                              │ .get("/users")
                              ▼
                        RequestBuilder      .header() .json() .bearer_auth()
                              │ .send()
                              ▼
                   Result<Response, String>
                              │ is_success() · json()
                              ▼
               값  또는  ApiError(Network | Status | Parse)
```

## 이 주제가 답하려는 질문

1. HTTP 클라이언트를 어떻게 만들고, 왜 하나를 계속 써야 하나?
2. 요청 하나에 메서드 · URL · 헤더 · JSON 바디 · 인증을 어떻게 붙이나?
3. 응답이 성공인지 어떻게 가리고, 실패를 어떤 갈래로 나누나?
4. 이 시뮬레이션이 실제 reqwest(비동기) 코드에서는 어떻게 바뀌나?

## 동작 방식

이 항목의 예제는 실제 네트워크를 쓰지 않는다.
reqwest 의 API 꼴을 흉내 낸 시뮬레이션이다.
표준 라이브러리의 `HashMap` 만 쓰고, 응답은 메서드와 URL 패턴에 따라 미리 정해 둔 값을 돌려준다.
실제 reqwest 를 쓰려면 원본 주석대로 `Cargo.toml` 에 `reqwest = { version = "0.12", features = ["json"] }` 와 `tokio = { version = "1", features = ["full"] }` 를 넣는다.

> **reqwest** — Rust 에서 HTTP 요청을 보내는 클라이언트 라이브러리(크레이트)다.\
> 예: `reqwest::Client::new().get(url).send().await`.

> **시뮬레이션** — 진짜 동작 없이 겉모양과 흐름만 흉내 낸 코드다.\
> 예: 이 항목의 `send` 는 서버에 접속하지 않고 미리 정한 `Response` 를 만든다.

### (1) 클라이언트 만들기 — 빌더 패턴

**언제 쓰나** — 프로그램 시작 때 한 번 쓴다.
모든 요청이 함께 쓸 기본 URL · 기본 헤더 · 타임아웃을 정할 때다.

```text
HttpClient::new()                               base_url=""  headers={}  timeout_ms=30000
  .base_url("https://api.example.com/v1")       base_url 채움
  .default_header("User-Agent","rust-app/1.0")  headers={User-Agent: rust-app/1.0}
  .timeout(5000)                                timeout_ms=5000
  .build()                                      → Client { 같은 세 값 }
```

- `new()` 는 빈 기본 URL · 빈 헤더 · 타임아웃 30000ms 로 시작한다.
- 설정 메서드는 `mut self` 를 값으로 받아 필드를 고친 뒤 `self` 를 돌려준다.
- 돌려받은 값에 다시 점을 찍을 수 있으므로 설정을 한 줄로 이어 부른다.
- `build(self)` 는 빌더를 소비하고 세 값을 옮겨 `Client` 를 만든다.
- 원본 주석은 이 빌더가 `reqwest::ClientBuilder` 를 흉내 냈다고 적는다.
- 원본 팁은 `reqwest::Client` 가 내부에 커넥션 풀을 가지므로 재사용하라고(매번 만들지 말라고) 한다.
- 시뮬레이션의 `Client` 에는 풀이 없다 — 재사용 권장 주석은 실제 reqwest 를 두고 한 말이다.
- `timeout_ms` 는 저장만 되고 어디서도 읽히지 않는다.

> **빌더 패턴** — 설정 메서드를 점으로 이어 부른 뒤 마지막에 완성품을 만드는 방식이다.\
> 예: `HttpClient::new().base_url("..").build()`.

> **커넥션 풀** — 서버와 맺은 연결을 버리지 않고 모아 두었다가 다음 요청에 다시 쓰는 저장소다.\
> 예: 같은 `Client` 로 두 번 요청하면 앞서 맺은 연결을 다시 쓸 수 있다.

### (2) 요청 꾸리기 — RequestBuilder

**언제 쓰나** — 요청마다 쓴다.
메서드 · 경로를 고르고 헤더 · 바디 · 인증을 덧붙일 때다.

```text
client.get("/users")
   │ full_url: base_url + path  → "https://api.example.com/v1/users"
   │ headers = default_headers.clone()           {User-Agent}
   ▼
.header("Accept","application/json")   headers += Accept
.bearer_auth("my-token-123")           headers += Authorization: Bearer my-token-123
.json(r#"{..}"#)   (POST 에서)          headers += Content-Type: application/json
                                        body = Some("{..}")
```

- `get` · `post` · `put` · `delete` 는 `&self` 를 빌린다.
- 그래서 요청을 만든 뒤에도 클라이언트는 그대로 남아 다음 요청에 또 쓰인다.
- `full_url` 은 `base_url` 이 비어 있으면 `path` 를 그대로 쓰고, 아니면 `format!("{}{}", base_url, path)` 로 이어 붙인다.
- 이어 붙일 때 `path` 가 절대 URL 인지 검사하지 않고, 이음새의 `/` 도 손보지 않는다.
- `RequestBuilder::new` 는 기본 헤더를 `clone()` 해 시작하고 바디는 `None` 이다.
- 복제본에서 시작하므로 요청에서 헤더를 바꿔도 클라이언트의 기본 헤더는 바뀌지 않는다.
- `header` · `json` · `bearer_auth` 는 모두 `HashMap::insert` 를 쓴다.
- `insert` 는 같은 키가 이미 있으면 나중 값으로 덮어쓴다 — 그래서 부르는 차례가 결과를 정한다.
- `json(body)` 는 `Content-Type: application/json` 을 자동으로 넣고 바디를 채운다.
- 원본 주석은 이것이 reqwest 의 `.json(&body)` 와 같다고 적는다 — 실제 쪽은 문자열이 아니라 serde 로 직렬화할 값을 받는다는 점이 다르다.
- `bearer_auth(token)` 은 `Authorization: Bearer <token>` 헤더 하나를 넣는 편의 메서드다.

> **헤더** — 요청 · 응답에 붙는 「이름: 값」 꼴의 부가 정보다.\
> 예: `Accept: application/json` 은 JSON 으로 답해 달라는 뜻이다.

> **Bearer 인증** — `Authorization` 헤더에 `Bearer` 와 토큰을 실어 자신을 증명하는 방식이다.\
> 예: `Authorization: Bearer my-token-123`.

### (3) 보내기와 응답 — send 와 is_success

**언제 쓰나** — 요청을 다 꾸린 뒤 한 번 부른다.
돌아온 응답이 성공인지 가려 바디를 꺼낼 때다.

```text
.send(self)
  ├─ "  -> {:?} {}" 를 찍는다           예: "  -> Get https://api.example.com/v1/users"
  ├─ body 가 Some 이면 "     Body: {}" 를 찍는다
  ├─ (메서드, URL) 매칭 — 위에서부터
  │     (Get,    URL 에 "/users")  → 200, [{"id":1,"name":"Alice"},{"id":2,"name":"Bob"}]
  │     (Post,   URL 에 "/users")  → 201, {"id":3,"name":"Charlie","created":true}
  │     (Delete, 아무 URL)          → 204, 빈 바디
  │     그 밖                       → 404, {"error":"Not Found"}
  ├─ "  <- 상태 OK|FAIL" 을 찍는다      (is_success 로 OK / FAIL 을 고른다)
  └─ Ok(response)                      ← 404 여도 Ok
```

- `send(self)` 는 빌더를 소비한다 — 같은 빌더로 두 번 보낼 수 없다.
- 메서드는 `{:?}` 로 찍히므로 `#[derive(Debug)]` 의 변형 이름 그대로 `Get` · `Post` · `Put` · `Delete` 로 나온다.
- 매칭 팔의 `if url.contains("/users")` 는 가드다 — 패턴이 맞고 가드도 참이어야 그 팔이 고른다.
- `Put` 은 어느 앞 팔에도 맞지 않으므로 마지막 팔(404)로 간다.
- `is_success` 는 `(200..300).contains(&self.status)` 다 — 200 이상 300 미만이면 참이고, 300 은 들지 않는다.
- 201 · 204 도 2xx 이므로 성공이다.
- 원본 주석은 이것이 reqwest 의 `status().is_success()` 와 같다고 적는다.
- 시뮬레이션의 `send` 는 언제나 `Ok(response)` 를 돌려준다.
- 그래서 404 응답에서도 `send().unwrap()` 은 패닉하지 않는다 — 상태 검사는 부른 쪽의 몫이다.
- `Response::json<T>` 는 바디가 `{` 나 `[` 로 시작하면 바디 복사본을 `Ok` 로, 아니면 `Err("JSON 파싱 실패")` 를 돌려준다.
- 타입 매개변수 `T` 는 본문에서 쓰이지 않는다 — 실제 `.json::<T>()` 의 꼴만 흉내 냈다.
- `T` 를 추론할 단서가 없으므로 부를 때 `json::<String>()` 처럼 터보피시로 정해 줘야 한다.
- 어떤 `T` 를 줘도 돌아오는 것은 `String` 이다.

> **상태 코드** — 응답이 어떻게 처리됐는지 알리는 세 자리 수다.\
> 예: 200 성공 · 201 만들어짐 · 204 내용 없음 · 404 찾을 수 없음.

> **매치 가드** — `match` 팔의 패턴 뒤에 붙는 `if 조건` 이다.\
> 예: `(Method::Get, url) if url.contains("/users") => ..`.

### (4) 에러 세 갈래 — ApiError 와 map_err

**언제 쓰나** — API 호출을 함수 하나로 감쌀 때 쓴다.
부르는 쪽이 「왜 실패했는지」를 갈래별로 다루게 할 때다.

```text
fetch_users(&client)
  get("/users").header("Accept",..).send()
     │ Err(String) ──map_err──▶ ApiError::Network ──?──▶ 곧바로 반환
     │ Ok(response)
  !response.is_success() ── 참 ──▶ Err(ApiError::Status(status, body))
     │ 거짓
  response.json::<String>()
     │ Err(String) ──map_err──▶ ApiError::Parse
     │ Ok(text)
  Ok(text)
```

- `ApiError` 는 세 갈래다 — `Network`(연결 실패 · DNS 실패 등) · `Status`(4xx/5xx 응답) · `Parse`(JSON 디시리얼라이즈 실패).
- 원본 팁은 `match` 나 `map_err` 로 HTTP 에러 · 네트워크 에러 · 파싱 에러를 가르라고 한다.
- `map_err(|e| ApiError::Network(e))` 는 `Err` 안의 값만 바꾸고 `Ok` 는 그대로 둔다.
- `?` 는 `Ok` 면 안의 값을 꺼내고, `Err` 면 그 에러를 함수 밖으로 곧바로 돌려준다.
- `?` 는 에러 타입을 함수의 에러 타입으로 `From` 변환해 보는데, `String` → `ApiError` 변환은 정의돼 있지 않다.
- 그래서 `map_err` 없이 `?` 만 붙이면 컴파일되지 않는다 — `map_err` 가 그 변환을 손으로 해 준다.
- 상태 검사는 `?` 가 아니라 `if !response.is_success()` 로 따로 한다 — `send` 가 404 에도 `Ok` 를 주기 때문이다.
- `Display` 구현이 갈래마다 다른 문장을 만든다: `네트워크 에러: ..` · `HTTP <코드>: ..` · `파싱 에러: ..`.
- 원본 주석은 이 에러 열거형을 `thiserror` 로 자동화할 수 있다고 적는다.
- 시뮬레이션의 `send` 는 늘 `Ok` 이므로 `Network` 갈래는 실제로 생기지 않는다.
- `fetch_users` 가 부르는 GET `/users` 는 늘 200 과 `[` 로 시작하는 바디를 받으므로, 이 함수는 시뮬레이션 안에서 늘 `Ok` 다.
- `main` 은 `match fetch_users(&client)` 로 `Ok` 면 `유저 목록: ..`, `Err` 면 `에러: ..` 를 찍는다.

> **map_err** — `Result` 의 `Err` 쪽 값만 다른 값으로 바꾸는 메서드다.\
> 예: `r.map_err(|e| ApiError::Parse(e))`.

> **`?` 연산자** — `Result` 가 `Err` 면 함수에서 바로 돌아가고 `Ok` 면 안의 값을 꺼내는 연산자다.\
> 예: `let resp = client.get("/u").send().map_err(..)?;`.

### (5) 실제 reqwest 로 옮기면 — async

**언제 쓰나** — 진짜 서버에 요청할 때 쓴다.
`main` 맨 끝은 그 꼴을 문자열로 찍어 보인다.

```rust
#[tokio::main]
async fn main() -> Result<(), reqwest::Error> {
    let client = reqwest::Client::new();
    let users: Vec<User> = client.get("https://api.example.com/users")
        .bearer_auth("token")
        .send()
        .await?
        .json()
        .await?;
    let new_user = client.post("https://api.example.com/users")
        .json(&serde_json::json!({"name": "Alice"}))
        .send()
        .await?;
    Ok(())
}
```

- 실제 `send()` 는 비동기라 `.await` 해야 응답이 나온다.
- 실제 `.json()` 도 바디를 다 받아 읽어야 하므로 비동기다 — 그래서 `.await?` 가 두 번 붙는다.
- `.json()` 은 serde 로 바디를 `Vec<User>` 같은 타입으로 자동 역직렬화한다 — 원본 팁의 「serde 직렬화/역직렬화가 자동」이 이것이다.
- POST 의 `.json(&값)` 은 반대로 값을 JSON 으로 직렬화해 바디로 싣는다.
- `#[tokio::main]` 이 비동기 `main` 을 돌릴 런타임을 마련한다.
- 예제의 `main` 은 이 코드를 `println!(r#"..."#)` 로 찍는다.
- `r#"..."#` 는 원시 문자열이라 안의 `"` 를 이스케이프하지 않아도 된다.
- 그러나 `println!` 의 첫 인자는 포맷 문자열이라 `{` 가 자리표시자의 시작으로 읽힌다.
- 그래서 원본은 중괄호를 `{{` · `}}` 로 겹쳐 썼고, 찍힐 때는 하나씩 `{` · `}` 로 나온다.

| 시뮬레이션 | 실제 reqwest |
|---|---|
| `HttpClient` 빌더 | `reqwest::ClientBuilder` (원본 주석: 모방) |
| `Method` 열거형 | `reqwest::Method` |
| `send()` — 동기, 늘 `Ok` | `send().await` |
| `json(&str)` — 문자열 그대로 | `.json(&값)` — serde 직렬화 |
| `json::<String>()` — 바디 복사 | `.json::<T>().await` — serde 역직렬화 |
| `is_success()` | `status().is_success()` |

> **async / await** — 기다리는 동안 다른 일을 할 수 있게 하는 비동기 함수와, 그 결과를 기다리는 표시다.\
> 예: `client.get(url).send().await?`.

> **serde** — Rust 값과 JSON 같은 형식 사이를 오가는 직렬화 라이브러리다.\
> 예: JSON 배열을 `Vec<User>` 로 바꾼다.

## 문법 — 형태와 규칙

```rust
use std::collections::HashMap;

struct Req { headers: HashMap<String, String> }

impl Req {
    fn header(mut self, k: &str, v: &str) -> Self {   // 값으로 받고
        self.headers.insert(k.to_string(), v.to_string());
        self                                           // 값으로 돌려준다
    }
}

let r = Req { headers: HashMap::new() }
    .header("Accept", "application/json")
    .header("Accept", "text/plain");                   // 같은 키 → 나중 값이 남는다
```

- 빌더 설정 메서드: `fn 이름(mut self, ..) -> Self { ..; self }`.
- 완성 메서드는 `self` 를 소비한다: `fn build(self) -> Client` · `fn send(self) -> Result<Response, String>`.
- 재사용할 객체의 메서드는 `&self` 를 빌린다: `fn get(&self, path: &str) -> RequestBuilder`.
- 요청 하나의 꼴: `client.메서드(path).header(..).bearer_auth(..).json(..).send()`.
- 성공 판정: `(200..300).contains(&status)` — `a..b` 는 `b` 를 넣지 않는다.
- 에러 갈래 나누기: `결과.map_err(|e| ApiError::갈래(e))?`.
- 터보피시: 추론되지 않는 타입 매개변수는 `json::<String>()` 처럼 부를 때 정한다.
- 포맷 문자열 안의 글자 그대로의 중괄호는 `{{` · `}}` 로 쓴다.

## 어디서 틀리나

### 1. 요청마다 `Client` 를 새로 만든다

원본 팁은 `reqwest::Client` 가 내부에 커넥션 풀을 가지므로 재사용하라고 한다.
요청마다 새로 만들면 풀에 모아 둔 연결을 다시 쓸 기회를 버린다.
예제의 `main` 도 클라이언트를 한 번 만들고 GET · POST · DELETE · `fetch_users` 에 모두 그것을 쓴다.

### 2. `send` 가 `Ok` 면 성공이라 믿는다

시뮬레이션의 `send` 는 404 응답도 `Ok` 로 돌려준다.
`unwrap()` 이 지나갔다고 서버가 요청을 받아들인 것이 아니다.
상태 코드는 `is_success()` 로 따로 검사해야 한다 — `fetch_users` 가 그렇게 한다.

### 3. `full_url` 의 주석을 믿는다

원본 주석: 「base_url과 path 결합 - 절대 URL이면 그대로 사용」.
왜 의심스러운가: 코드는 `base_url` 이 비어 있는지만 보고, `path` 가 `https://` 로 시작하는지는 보지 않는다.
기본 URL 이 있는 클라이언트에 전체 URL 을 넘기면 두 문자열이 그냥 이어 붙는다.
`/` 이음새도 손보지 않으므로 `base_url` 끝과 `path` 앞의 `/` 는 부르는 쪽이 맞춰야 한다.

### 4. 헤더를 부르는 차례를 무시한다

헤더는 `HashMap::insert` 로 들어가므로 같은 키는 나중 값이 이긴다.
`.json(..)` 뒤에 `.header("Content-Type", ..)` 을 부르면 자동으로 넣은 `application/json` 이 덮인다.
요청에서 기본 헤더 키를 다시 넣으면 그 요청에서만 바뀐다 — 빌더가 기본 헤더의 복제본에서 시작하기 때문이다.

### 5. 빈 바디에 `json` 을 부른다

DELETE 응답(204)의 바디는 빈 문자열이다.
빈 문자열은 `{` 나 `[` 로 시작하지 않으므로 `json::<String>()` 은 `Err("JSON 파싱 실패")` 를 돌려준다.
`fetch_users` 꼴로 감쌌다면 `ApiError::Parse` 가 된다.
「내용 없음」 응답에는 바디를 읽지 않는다.

### 6. `json<T>` 의 `T` 가 무언가 바꾼다고 여긴다

시뮬레이션의 `T` 는 쓰이지 않는 장식이다.
`json::<Vec<i32>>()` 를 불러도 나오는 것은 `Result<String, String>` 이다.
실제 reqwest 에서 `T` 로 바꾸는 일은 serde 가 한다.

### 7. 원본 주석의 「동일」을 그대로 믿는다

원본 주석: `RequestBuilder::json` 이 「reqwest의 .json(&body)와 동일」하다.
왜 의심스러운가: 시뮬레이션은 이미 만든 JSON 문자열을 받지만, 실제 쪽은 serde 로 직렬화할 값을 받는다.
`Content-Type` 을 자동으로 넣는 점만 같다.
원본 주석: 시뮬레이션 `Client` 에 「재사용 권장 - 내부 커넥션 풀」.
왜 의심스러운가: 시뮬레이션 `Client` 에는 풀 필드가 없다 — 실제 reqwest 에 대한 설명이다.

### 8. 설정한 타임아웃이 적용된다고 여긴다

`timeout(5000)` 은 `timeout_ms` 에 저장만 된다.
`send` 는 그 값을 읽지 않는다.

### 9. 메서드가 `GET` 으로 찍힐 거라 여긴다

`send` 는 메서드를 `{:?}` 로 찍는다.
`#[derive(Debug)]` 는 변형 이름을 그대로 쓰므로 `Get` · `Post` · `Delete` 로 나온다.

## 구현 세부사항 대 언어 보장

| 이 문서의 서술 | 누가 보장하나 |
|---|---|
| `reqwest::Client` 는 내부에 커넥션 풀을 가진다 | reqwest 라이브러리의 설계 — 언어가 보장하지 않는다 |
| `.json()` 으로 serde 직렬화 · 역직렬화가 자동이다 | reqwest 의 `json` feature 와 serde — 언어가 아니다 |
| reqwest 0.12 · tokio 1 | 원본 `Cargo.toml` 주석에 적힌 버전이다. reqwest 는 2025-12 에 0.13 이 나왔다(이 글을 확인한 2026-12 의 최신은 0.13.5). 「동작 방식 (5)」 꼴의 코드는 0.13.5 에서도 `json` feature 만 켜면 그대로 컴파일되고 돈다. 0.13 에서 달라진 것은 기본 TLS 구현이 rustls 로 바뀐 것과 `query` · `form` 이 따로 켜는 feature 가 된 것 등이다 |
| 시뮬레이션 `send` 는 404 에도 `Ok` 다 | 이 예제 코드의 설계 |
| `HashMap::insert` 는 같은 키의 값을 덮어쓴다 | Rust 표준 라이브러리 |
| `{{` · `}}` 가 `{` · `}` 로 찍힌다 | Rust 의 포맷 매크로 규칙(언어 · 표준 라이브러리) |
| `#[derive(Debug)]` 가 변형 이름 `Get` 을 찍는다 | Rust 의 `derive(Debug)` |
| `?` 가 `From` 으로 에러 타입을 바꾼다 | Rust 언어 |
| 2xx 가 성공이라는 뜻 | HTTP 규약 — 코드에서는 `is_success` 가 그 범위를 직접 적는다 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓸 것 | 쓰지 말 것 |
|---|---|---|
| 같은 서버에 요청을 여러 번 | 한 번 만든 `Client` 재사용 | 요청마다 `Client::new()` |
| 모든 요청에 같은 헤더 | 빌더의 `default_header` | 요청마다 같은 `.header(..)` 반복 |
| JSON 바디 보내기 | `.json(..)` (Content-Type 자동) | `Content-Type` 을 빼먹은 손 바디 |
| 토큰 인증 | `.bearer_auth(token)` | `Authorization` 문자열 손조립 |
| 성공 판정 | `is_success()` 로 상태 검사 | `send` 의 `Ok` 만 보기 |
| 실패를 갈래별로 다루기 | `ApiError` + `map_err` + `?` 또는 `match` | 모든 실패를 `String` 하나로 뭉치기 |
| 204 같은 빈 응답 | 상태만 확인 | 바디를 `json` 으로 파싱 |

## 핵심 문장

1. **`Client` 는 한 번 만들어 재사용한다** — 실제 reqwest 의 `Client` 는 커넥션 풀을 품고 있다.
2. **요청은 빌더로 꾸린다** — 메서드 · URL 을 고르고 헤더 · JSON 바디 · Bearer 인증을 체이닝으로 붙인 뒤 `send` 한다.
3. **`send` 의 `Ok` 는 성공이 아니다** — 상태 코드를 `is_success()` 로 따로 본다.
4. **실패는 세 갈래로 가른다** — 네트워크 · HTTP 상태 · 파싱을 `map_err` 나 `match` 로 나눈다.
5. **실제 reqwest 는 비동기다** — `send().await?` 와 `json().await?`, 그리고 타입 변환은 serde 몫이다.

## 관련 자료

- `serde-json` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- `web-actix` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- `web-axum` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- 원본: study-site 항목 데이터 `data/rust/practical.json` 의 `http-reqwest`

## 용어 풀이

- **reqwest** — Rust 의 HTTP 클라이언트 라이브러리.
- **HTTP 메서드** — 요청의 종류(GET 읽기 · POST 만들기 · PUT 바꾸기 · DELETE 지우기).
- **REST API** — URL 과 HTTP 메서드로 자원을 다루는 서버 인터페이스.
- **시뮬레이션** — 진짜 동작 없이 흐름만 흉내 낸 코드.
- **빌더 패턴** — 설정 메서드를 이어 부르고 마지막에 완성품을 만드는 방식.
- **커넥션 풀** — 맺은 연결을 모아 두고 다시 쓰는 저장소.
- **헤더** — 요청 · 응답에 붙는 「이름: 값」 부가 정보.
- **바디** — 요청 · 응답에 실려 가는 본문.
- **Content-Type** — 바디가 어떤 형식인지 알리는 헤더.
- **Bearer 인증** — `Authorization: Bearer <토큰>` 으로 자신을 증명하는 방식.
- **상태 코드** — 처리 결과를 알리는 세 자리 수.
- **매치 가드** — `match` 팔 패턴 뒤의 `if 조건`.
- **터보피시** — `함수::<타입>()` 처럼 부를 때 타입 매개변수를 정하는 문법.
- **map_err** — `Result` 의 `Err` 값만 바꾸는 메서드.
- **`?` 연산자** — `Err` 면 곧바로 돌아가고 `Ok` 면 값을 꺼내는 연산자.
- **원시 문자열** — `r#"..."#` 꼴, 안의 `"` 와 `\` 를 이스케이프 없이 쓰는 문자열.
- **포맷 문자열** — `println!` 의 첫 인자, `{}` 를 자리표시자로 읽는다.
- **async / await** — 비동기 함수와 그 결과를 기다리는 표시.
- **tokio** — 비동기 코드를 돌리는 런타임 크레이트.
- **serde** — Rust 값과 JSON 등 형식 사이의 직렬화 라이브러리.
- **직렬화 / 역직렬화** — 값을 JSON 같은 글로 바꾸기 / 글을 값으로 되돌리기.
- **thiserror** — 에러 열거형 정의를 줄여 주는 크레이트.

## 더 들어가면

- HTTP 헤더 이름은 대소문자를 가리지 않는다; 시뮬레이션의 `HashMap<String, String>` 은 `content-type` 과 `Content-Type` 을 다른 키로 본다; reqwest 는 이름을 소문자로 맞춰 담는 전용 `HeaderMap` 을 쓴다. 또 실제 `RequestBuilder::header` 는 같은 이름을 두 번 부르면 덮어쓰지 않고 값을 하나 더 붙인다 — 이 시뮬레이션의 `header` 처럼 「나중 값이 이긴다」가 아니다. 덮어쓰려면 `HeaderMap` 을 통째로 받는 `headers(..)` 를 쓴다.
- 실제 reqwest 의 `send()` 도 4xx/5xx 응답을 `Err` 로 바꾸지 않는다(404 를 주는 서버에 보내면 `Ok` 다); 상태를 에러로 바꾸려면 `Response::error_for_status()` 를 쓴다.
- 실제 타임아웃은 `reqwest::Client::builder().timeout(Duration::from_secs(5)).build()?` 꼴로 정한다.
- `reqwest::Client` 는 내부에서 이미 `Arc` 를 쓴다 — 문서는 재사용하려고 `Rc` 나 `Arc` 로 다시 감쌀 필요가 없다고 적는다. 여러 태스크에 나눠 줄 때는 `clone()` 해 쓴다.
- 비동기가 필요 없으면 `blocking` feature 의 `reqwest::blocking::Client` 가 있다.
- `Vec<User>` 로 받으려면 `User` 에 `#[derive(serde::Deserialize)]` 가 있어야 한다 — 실제 `json<T>` 는 `T: DeserializeOwned` 를 요구한다.
- 이 예제는 `Put` 변형 · `Client::put` · `Client` 의 `timeout_ms` · `Request.headers` · `Response.headers` 를 쓰지 않으므로 컴파일 때 dead_code 경고가 다섯 개 난다(rustc 1.92 — 실행에는 지장이 없다).
- `thiserror` 를 쓰면 `#[error("네트워크 에러: {0}")]` 같은 속성으로 `Display` 구현을, `#[from]` 으로 `From` 변환을 만들어 `map_err` 를 줄일 수 있다.
