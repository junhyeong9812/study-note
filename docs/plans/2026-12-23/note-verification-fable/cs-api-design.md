# cs/api-design — 학습 글 검증 기록

- 무엇을: `cs/api-design/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다.
- 어떻게: 사실은 1차 출처의 원문을 `curl` 로 받아 글자 그대로 대조했다(받은 원문은 작업 저장소 밖 `review/vf-src/api-design/` 에 둠). 고친 것은 아래 표에 앞 → 뒤와 근거를 적었다.
- 지킨 것: 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름은 그대로다. 절의 차례 · 제목을 바꾸는 일은 고치지 않고 제안으로 남겼다.

## 묶음 01 (2026-12-23 · 기준 `bc4f44ba`)

공통: 이 다섯 주제에는 `4-study.md` 가 없다(볼 것 없음). 실험 출력(JDK 21 · Jackson · nginx · Spring Boot · PostgreSQL)은 다시 돌리지 못했다 — 이 기계에는 JDK 1.8 실행기만 있고(`javac` 없음) Docker 는 쓰지 않기로 돼 있다. 실험이 기대는 소스(jdk21u · jackson-databind 3.0 · spring-framework)는 원문으로 대조했다.

### 01-api-as-contract

본 것: `2-summary.md` 326줄 · `1-question.md` 18줄 · `3-answer.md` 78줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:61 | 사실 | "Google에서 대규모 인프라 이전을 하며" → "Google에서 저수준 인프라 이전(low-level infrastructure migrations)을 하며" | <https://www.hyrumslaw.com/> "Over the past couple years of doing low-level infrastructure migrations in one of the most complex software systems on the planet" · 정답 3번은 이미 "저수준"이라 정리 글과 어긋나 있었다 | 고침 |
| 2-summary.md:64 | 이해 | "고친 버그에 기대던 소비자가 있어 버그를 못 고친다." → "버그에 기대는 소비자가 있어 그 버그를 고치지 못한다." | "고친 버그"와 "못 고친다"가 한 문장에서 부딪친다 | 고침 |
| 2-summary.md:101~182 | 구조 | `### 실험` 절 안의 "추가 관찰 — `Map.of`" 를 따로 `### 실험: …` 절로 나누는 안. 한 절에 실험 둘(서버 변경 셋 · `Map.of` 순서)이 들어 있어 길다 | 절을 나누면 절의 식별자가 바뀐다 | 제안 |
| 2-summary.md:137~176 · 189~195 | 사실 | 실험 출력(네 클라이언트 · `Map.of` 6:4 · ConcurrentHashMap 버킷) | 다시 돌리지 못함. 기대는 사실은 대조함 — jdk21u `ImmutableCollections.java` `SALT32L`(`System.nanoTime()` · `REVERSE`) · `Map.java` "iteration order of mappings is unspecified and is subject to change" · `"u-1010".hashCode() - "u-1009".hashCode() = 31 − 9 = 22` | 확인하지 못함 |

대조해 맞은 것: Hyrum 의 법칙 원문 · "Given enough use, there is no such thing as a private implementation" · 이름 붙인 이(Titus Winters) · SWE@G 1장 "Example: Hash Ordering"(해시 플러딩 · 값싼 난수) · AIP-180(세 호환 · "Semantic changes" · "Serializing defaults" · 전제의 Note) · AIP-193 "Changing error messages" · AIP-121 "Strong Consistency" · Stripe 블로그(`verified` → `status`, 2014) · RFC 9457 §3.1.4 · §3.2 · RFC 8259 §1 · §4 · Fowler "TolerantReader"(2011-05-09) · Jackson 3.0 의 두 기본값(`SORT_PROPERTIES_ALPHABETICALLY(true)` · `FAIL_ON_UNKNOWN_PROPERTIES(false)`).

문장 다듬기: 2줄. (1) :99 "…검사하는 장치(계약 테스트, testing/13)가 필요하다." → "…장치(계약 테스트, testing/13)를 둬야 한다."(앞의 "적고 · 명시하고"와 서술어를 맞춤) (2) :235 "Jackson 2.x 기본값 그대로 쓴" → "Jackson 2.x 기본값을 그대로 쓴".

### 02-rest-and-resource-modeling

본 것: `2-summary.md` 342줄 · `1-question.md` 19줄 · `3-answer.md` 96줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:97(새 줄) | 질문정답 | (없음) → "Fowler는 RMM을 평가 기준으로 쓰지 말고, REST의 생각을 한 단계씩 이해하는 **학습 도구**로 쓰라고 적는다(글의 "The Meaning of the Levels" 절)." | 질문 4 "Fowler는 RMM을 무엇으로 쓰라고 하나?"의 답(정답 4의 "학습 도구")이 정리 글에 없었다. <https://martinfowler.com/articles/richardsonMaturityModel.html> "I see it as tool to help us learn about the concepts and not something that should be used in some kind of assessment mechanism." | 고침 |
| 2-summary.md:167 | 이해 | "명시적 신선도 + 같은 `Content-Location`이 있을 때만" → "명시적 신선도 정보가 있고 `Content-Location` 값이 POST의 대상 URI와 같을 때만" | "같은"이 무엇과 같은지 없었다. RFC 9110 §9.3.3 "a Content-Location header field that has the same value as the POST's target URI" | 고침 |
| 2-summary.md:281 | 이해 | "이전 기간에는 두 경로를 함께 두고 사용량을 보며 폐기한다" → "옮기는 기간에는 두 경로를 함께 두고, 사용량을 보며 옛 경로를 폐기한다" | "이전"이 "앞선"으로도 읽힌다 · 무엇을 폐기하는지 없었다 | 고침 |
| 2-summary.md:214 | 구조 | `### 본문이 필요한 조회 — QUERY 메서드` 만 번호가 없다(앞 절은 1~5). 번호 `6.` 을 다는 안 | 제목을 바꾸는 일 | 제안 |
| 2-summary.md:207~212 | 구조 | 실험 B 끝의 "계층을 나눠 보면"(프로토콜 · 라이브러리 · 애플리케이션)이 05 의 `### 1. 재시도 안전성은 세 층에서 정해진다` · 실험 A 와 겹친다. 02 에는 결과 한 줄과 05 로 가는 링크만 두는 안 | 큰 줄기를 바꾸는 일 | 제안 |
| 2-summary.md:152~162 · 172~201 | 사실 | 실험 A · B 의 출력, nginx 1.31.6 | 다시 돌리지 못함. 기대는 사실은 대조함 — nginx 문서 "Default: proxy_cache_methods GET HEAD;" · jdk21u `MultiExchange.java`(`isIdempotentRequest` 가 `"GET", "HEAD"` 만 · `canRetryRequest` · `retryPostValue` · `disableRetryConnect` · `isUnprocessedByPeer` · `retriedOnce`) | 확인하지 못함 |

대조해 맞은 것: RFC 10008(2026-06 · Standards Track · "The cache key for a QUERY request … MUST incorporate the request content", §2.7) · Fielding 5장(네 인터페이스 제약 · MR(t) · "authors' preferred version" 예 · 표현의 정의) · Fielding 2008 블로그 · Fowler RMM(2010-03-18 · "strong separation between safe … and non-safe operations") · AIP-121(Get 필수 · 안티패턴 · DAG · stateless) · AIP-122(복수형 · camelCase) · AIP-136(GET must · POST must · may) · RFC 9110 §9.2.1 · §9.2.2 · RFC 9111 캐시 키.

문장 다듬기: 2줄. (1) :83 "Fowler(2010, …)가 Leonard Richardson의 모델을 설명한 글이다." → "Leonard Richardson이 만든 모델이다. Fowler가 글(2010, …)로 설명했다."(주어 "RMM"과 서술어 "글이다"가 맞지 않았다) (2) :102 "이 노트의 설계 판단 대부분(…)은 Level 2에서 이미 얻는다." → "이 노트가 다루는 이득 대부분(…)은 Level 2에서 이미 얻는다."

### 03-status-codes-for-apis

본 것: `2-summary.md` 272줄 · `1-question.md` 18줄 · `3-answer.md` 86줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:43(새 줄) | 질문정답 | (없음) → "100~599 밖의 값은 무효다. 라이브러리 오류 같은 HTTP 밖의 상태를 내부에서 600~999로 나타내는 구현이 있다. 무효한 코드를 받은 클라이언트는 5xx처럼 처리해야 한다(SHOULD, §15)." | 질문 2 "600~999 같은 범위 밖 값은?"의 답이 정리 글에 없었다(정답 2에만 있음). RFC 9110 §15 "Values outside the range 100..599 are invalid. Implementations often use three-digit integer values outside of that range (i.e., 600..999) for internal communication of non-HTTP status (e.g., library errors). A client that receives a response with an invalid status code SHOULD process the response as if it had a 5xx (Server Error) status code." | 고침 |
| 2-summary.md:102~104 | 구조 | `### 5. 502·504는 게이트웨이의 말` 은 본문이 한 문단이다. 2절 결정 흐름 아래의 불릿으로 합치는 안 | 절을 합치는 일 | 제안 |
| 2-summary.md:130~136 | 사실 | 실험 출력(도착 13 · 10 · 19) | 다시 돌리지 못함. 셈은 맞다 — 10 + 3 = 13 · 10 + 3 + 2×3 = 19 · 5xx 3 + 2×4 = 11 | 확인하지 못함 |

대조해 맞은 것: RFC 9110 §15(첫 자리 MUST · x00) · §15.5(표현 SHOULD) · 401 · 402("reserved for future use") · 403 → 404(MAY, §15.5.4) · 409 · 422(§15.5.21 · 부록 B.3 "previously defined in Section 11.2 of [WEBDAV]") · 503 · §10.2.3 · RFC 6585 §4 · `google/rpc/code.proto` 의 HTTP 매핑 일곱과 (a)(b)(c) 지침 · AIP-193 "Permission Denied" · Stripe "HTTP Status Code Summary"(400 · 402 · 409 · 424 · 429 · 5xx) · Cloud Storage "Retry strategy"(408 · 429 · 5xx · 소켓 타임아웃 · 멱등성) · spring-framework 의 `CannotGetJdbcConnectionException` → `DataAccessResourceFailureException` → `NonTransientDataAccessResourceException`.

문장 다듬기: 1줄. :93 "경계는 "4xx냐 5xx냐"와 "재시도 의미"를 틀리지 않는 것이다." → "어느 쪽을 고르든 틀리면 안 되는 것은 "4xx냐 5xx냐"와 "재시도 의미"다."

### 04-error-format-problem-details

본 것: `2-summary.md` 363줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

사실 · 질문과 정답 · 최신성에서 고칠 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:155~197 | 구조 | 실험 출력에서 "옛 이름 `server.error.*`" 묶음 아홉 줄은 "기본값" 묶음과 타임스탬프만 다르다. "기본값과 같음" 한 줄로 줄이는 안 | 글이 스스로 단 실험 기록이라 손대지 않음 | 제안 |
| 2-summary.md:361 | 사실 | Spring Boot 4.1.1 메타데이터의 `spring.mvc.problemdetails.enabled`(기본 false) · `spring.web.error.include-stacktrace` · `include-message`(기본 never) | 4.1.1 의 jar 메타데이터는 열지 못함. 연 것: spring-boot `v4.0.0` 태그의 `module/spring-boot-web-server/…/additional-spring-configuration-metadata.json` — `server.error.include-stacktrace` 의 `"level": "error"` · `"replacement": "spring.web.error.include-stacktrace"` · `"since": "4.0.0"` · `"defaultValue": "never"` (이름이 바뀐 것은 확인됨) | 확인하지 못함 |
| 2-summary.md:154~197 · 279~282 | 사실 | 실험 출력(Spring Boot 4.1.1 설정 넷 · Jackson 2.19.2 로 읽은 두 본문) | 다시 돌리지 못함 | 확인하지 못함 |

대조해 맞은 것: RFC 9457 — §3 의 두 예시(원문 예시에 `status` 가 없다는 글의 말 포함) · §3 여러 문제(RECOMMENDED · "batch") · §3.1 타입이 다르면 무시(MUST) · §3.1.1(주 식별자 MUST · 자동 역참조 SHOULD NOT · `tag:` 와 깨는 변경) · §3.1.2(advisory · 생성자 MUST) · §3.1.3 · §3.1.4 · §3.2 · §4(문서화 MUST 셋 · 디버깅 도구 아님 · 확장 이름의 SHOULD 셋) · §4.1 · §4.2(등록할 수 없는 값) · §4.2.1 · §5(우선순위는 분명하지 않다) · 부록 D. AIP-193(`message` 는 영어 개발자용 · `BadRequest` · `Help` · `LocalizedMessage`) · Stripe 오류 객체(`code` · `decline_code` · `doc_url` · `param`) · spring-framework `HttpStatus`(v7.0.0 에 `UNPROCESSABLE_CONTENT` · `@Deprecated(since = "7.0") UNPROCESSABLE_ENTITY` / v6.2.12 에는 `UNPROCESSABLE_ENTITY` 만) · Spring 문서 "The `instance` property of `ProblemDetail` is set from the current URL path".

문장 다듬기: 2줄. (1) :28 "확장 멤버가 보험사가 필요한 추가 칸이다." → "확장 멤버가 보험사에 필요한 추가 칸이다." (2) :76 "영문자로 시작하고 영문자·숫자·`_`로, 3자 이상이 좋다(SHOULD)." → "영문자로 시작하고, 영문자·숫자·`_`만 쓰고, 3자 이상인 것이 좋다(SHOULD)."

### 05-idempotency-keys

본 것: `2-summary.md` 355줄 · `1-question.md` 19줄 · `3-answer.md` 104줄.

근거(낡음 넷 모두): datatracker <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/> 와 그 `doc.json` — `"rev": "09"` · `"state": "Active"` · `"time": "2026-11-21 10:57:55"` · `"expires": "2027-05-25 10:57:55"`. 판의 내력: -07 2025-10-15 · -08 2026-10-22 · -09 2026-11-21. -09 원문 머리 "Expires: 25 May 2027 … 21 November 2026".

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:128 | 낡음 | 표 머리 "…-header-07 (초안, 2025-10-15, 만료 2026-04-18)" → "…-header-09 (초안, 2026-11-21, 2027-05-25에 만료)" | 위 | 고침 |
| 2-summary.md:130 | 낡음 | "만료된 Internet-Draft — RFC 아님" → "작업 중인 Internet-Draft(2026-12-23 확인: Active) — RFC 아님" | 위 | 고침 |
| 2-summary.md:135 | 낡음 | IETF 칸 "완료된 결과는 성공이든 에러든 재생" → "끝난 요청의 재시도에는 "사용자 의도대로 요청이 끝난 것과 맞는 응답"(SHOULD, §2.6). -07의 "성공이든 에러든 앞 결과로 응답"은 -08에서 빠졌다. 그 밖의 4xx·5xx는 자원의 문서를 따른다(§2.7)" | -07 §2.6 "The resource SHOULD respond with the result of the previously completed operation, success or an error." → -08 · -09 §2.6 "The resource SHOULD respond with a response consistent with the request being completed according to the user's intent." · -09 §2.7 "For other 4xx/5xx errors … the client SHOULD act appropriately by following the resource's documentation." | 고침 |
| 2-summary.md:346 | 낡음 | 근거 줄의 판 · 날짜 · 절 이름("§2.1 Item Structured Header String" → "…Header Field String" · "§2.6 재생·409" → "§2.6 끝난 요청의 재시도·처리 중 재요청") | -09 §2.1 "Idempotency-Key is an Item Structured Header Field [RFC9651]. Its value MUST be a String" · §2.6 위 | 고침 |
| 3-answer.md:64 | 낡음 | "초안 -07 권고" → "초안 -09 권고" | -09 §2.7 은 400 · 422 · 409 와 "Clients MUST correct the requests (with the exception of 409 …)"를 그대로 둔다 | 고침 |
| 3-answer.md:76 | 낡음 | 표의 "IETF 초안 -07 … 완료된 결과는 성공이든 에러든 재생(SHOULD)" → "-09 … 사용자 의도대로 요청이 끝난 것과 맞는 응답(SHOULD, §2.6) …" | 2-summary.md:135 와 같음 | 고침 |
| 3-answer.md:81 | 낡음 | "…-07(2025-10-15 게시, 2026-04-18 만료)은 만료된 Internet-Draft다." → "…-09(2026-11-21 게시, 2027-05-25 만료 예정)는 작업 중인 Internet-Draft다(2026-12-23 확인: Active)." | 위 | 고침 |
| 1-question.md:11 | 질문정답 | 질문 7 "IETF 초안 -07, Stripe v1, …" → "IETF 초안 -09, Stripe v1, …" (글자 둘만) | 정리 글과 정답이 -09 로 바뀌어, 그대로 두면 질문이 정리 글에 없는 판을 묻는다(-07 의 "성공이든 에러든"은 정리 글에서 지난 판의 말이 됐다). **질문의 글이 바뀌므로 이 질문의 끝냄이 풀린다 — 되돌릴지는 회수 때 판단할 것** | 고침 |
| 2-summary.md:136~137 | 사실 | Stripe v2 의 "다른 본문" · "처리 중 재요청" 칸의 `[?]` | <https://docs.stripe.com/api-v2-overview> §Idempotency 는 두 경우를 적지 않는다("In the rare event that it's no longer possible for an idempotent replay to succeed, the API returns an error explaining why"뿐). `[?]` 를 그대로 둠 | 확인하지 못함 |
| 2-summary.md:58~91 | 구조 | `### 실험 A` 는 02 의 `### 실험 B`(같은 장치 · 같은 소스 근거)와 겹친다. 05 에는 PUT · DELETE 가 더해진 표만 두고 장치 설명은 02 로 링크하는 안 | 큰 줄기를 바꾸는 일 | 제안 |
| 2-summary.md:74~84 · 186~213 | 사실 | 실험 A · B 의 출력 · PostgreSQL 17.11 | 다시 돌리지 못함 | 확인하지 못함 |

-09 에서 바뀌었지만 글의 말은 그대로 맞는 것: §2.2(키는 불투명한 값 · UUID 는 여전히 RECOMMENDED) · §2.3(만료 정책 공개 SHOULD — 글의 "SHOULD"와 같음) · §2.4(지문은 MAY · 예시 다섯) · §2.5.2(문서화가 MUST → SHOULD 로 낮아짐 — 글은 이 절을 인용하지 않는다) · §5(복합 키 · "Data leaks").

대조해 맞은 것: RFC 9110 §9.2.2("A proxy MUST NOT automatically retry non-idempotent requests") · RFC 5789 §2("neither safe nor idempotent" · 멱등하게 보낼 수 있음) · Stripe "Idempotent requests"(실행이 시작된 뒤 저장 · 500 포함 · 255자 · V4 UUID · 24시간 · 파라미터 비교 · POST 만) · Stripe "Advanced error handling"(`Idempotent-Replayed: true` · 409 · 장바구니 ID · 고친 요청에는 새 키 · 500 뒤 새 키를 권하지 않음) · Stripe API v2(30일 · POST · DELETE · 실패한 요청 다시 실행 · 키를 안 주면 UUID 생성) · AIP-155(`request_id` · should · "any reasonable timeframe") · nginx `proxy_next_upstream` 의 `non_idempotent`(1.9.13) · jdk21u `MultiExchange.retryOnFailure`(`ConnectionExpiredException` · `ConnectException`).

문장 다듬기: 0줄.

### 묶음 01 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK
- `python3 -m unittest discover -s scripts/sync/tests` — 35 OK
- `python3 scripts/notes/check_notes.py --all` — 869 PASS / 0 FAIL
- `python3 scripts/notes/gen_area_readme.py --check` — 생성 문서 전부 같음
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다. 질문의 수(9 · 10 · 9 · 10 · 10) · 정답의 수 · 번호 · 파일 목록이 `origin/main` 과 같다.

### 다음 묶음이 알아둘 것

- **질문이 묻는데 정리 글에 없는 것**(02 의 질문 4 · 03 의 질문 2): 정답에만 있는 사실을 질문이 묻는다. 질문마다 답의 낱말이 정리 글에 있는지 찾아본다.
- **초안의 판**: IETF Idempotency-Key 초안을 -07 로 적은 글이 이 영역 밖에도 있다 — `cs/reliability/13-idempotency/2-summary.md`(:55 · :296) · `cs/distributed/03-partial-failure-and-timeouts/2-summary.md`(:294, "(Expired)"). `cs/ops-patterns/06-idempotency-store` 도 초안을 가리킨다. api-design 의 뒤 주제(09 · 13 · 14 · 22 ~ 27)에 같은 초안이나 다른 Internet-Draft(예: RateLimit 헤더)의 판이 적혀 있으면 datatracker 의 `doc.json` 으로 확인한다.
- **주어와 서술어가 어긋난 문장**("X가 … 설명한 글이다" · "… 장치가 필요하다")이 절의 첫 문장과 번호 붙인 나열에 드물게 있다. 일괄 치환이 남긴 깨진 문장은 이 다섯에서 보지 못했다.
- 실험 출력은 이 기계에서 다시 돌릴 수 없다(JDK 1.8 실행기뿐 · Docker 금지).
