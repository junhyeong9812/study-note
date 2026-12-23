# cs/api-design — 학습 글 검증 기록

- 무엇을: `cs/api-design/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다.
- 어떻게: 사실은 1차 출처의 원문을 `curl` 로 받아 글자 그대로 대조했다(받아 둔 원문은 저장소에 싣지 않았다). 고친 것은 아래 표에 앞 → 뒤와 근거를 적었다.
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

## 묶음 02 (2026-12-23 · 기준 `156b8e8e` — 묶음 01 의 끝)

공통: 이 다섯 주제에도 `4-study.md` 가 없다. 실험 출력(PostgreSQL 17 · JDK 21 · Jackson · protobuf-java · Avro)은 다시 돌리지 못했다. 이 기계에서 돌려 본 것은 셋이다 — JDK 1.8 의 `jjs` 로 `DateTimeFormatter.RFC_1123_DATE_TIME`(07) · Node 18 로 `JSON.parse` 의 큰 정수(08) · `openssl` 로 Standard Webhooks 의 시험 벡터(09). 받아 둔 원문은 저장소에 싣지 않았다.

### 06-pagination

본 것: `2-summary.md` 306줄 · `1-question.md` 19줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:67 | 질문정답 | "첫 페이지 조회(0.1~0.3ms)의 수백~천 배다." → "첫 페이지 조회(실험 A의 깊이 0: 0.092~0.130ms)의 수백~천여 배다." | 정리 글의 표에서 깊이 0 은 0.092 ~ 0.130ms 다. 0.3ms 대는 keyset 의 깊이 10,000(0.323ms)이지 첫 페이지가 아니다. 62 ~ 139ms ÷ 0.092 ~ 0.130ms ≈ 477 ~ 1,511배 | 고침 |
| 2-summary.md:126 | 이해 | "`page_size`는 바꿔도 되지만(존중해야 함), 다른 인자가 바뀌면 …" → "`page_size`는 바꿔도 되고 서버는 새 값을 따라야 한다(must). 다른 인자가 바뀌면 …" | "존중해야 함"의 주어(서버)와 강도가 없었다. AIP-158 "If the user changes the `page_size` in a request for subsequent pages, the service **must** honor the new page size." | 고침 |
| 2-summary.md:163 | 이해 | "(20쪽 × 순증 2)" → "(쪽을 넘긴 20번 × 순증 2)" | 바로 위 출력은 "페이지 21개"다. 밀리는 것은 쪽 사이(21쪽이면 20번)이고 정답 3 도 "20번 × 2"로 적는다 | 고침 |
| 2-summary.md:139~182 | 구조 | `### 실험 B` 안에 실험 둘(순회 중 쓰기 · 토큰 계약)이 있다. "토큰 계약 출력"을 `### 3. 페이지 토큰 계약` 바로 아래의 따로 된 실험 절로 나누는 안 | 절을 나누는 일 | 제안 |
| 2-summary.md:64~88 · 157~178 | 사실 | 실험 A · B 의 출력 | 다시 돌리지 못함. 읽어서 대조한 것 — 관찰 줄의 범위(0.09 ~ 0.33ms · 380 ~ 450ms)가 표와 맞음 · 토큰 앞부분을 base64 로 풀면 `2026-01-01 01:39:00+00\|998\|status=open` · 서명 12바이트 = base64url 16자 | 확인하지 못함 |

대조해 맞은 것: AIP-158(<https://google.aip.dev/158> — `page_size` 의 must not be required · 0 또는 생략은 기본값 · "coerce down" · 음수 `INVALID_ARGUMENT`(must) · "This is the _only_ way to communicate "end-of-collection"" · 끝이 아니어도 0개 포함 적게 줄 수 있음(may) · "must be opaque (but URL-safe) strings, and must not be user-parseable" · Base-64 경고 문장 · 권한 부여 금지 · 만료(may) · `total_size`(may) · `skip`) · Winand "Paging Through Results"("the pages drift" · "seek method" · "uses the values of the previous page as a delimiter" · "Paging requires a deterministic sort order" · "cannot fetch arbitrary pages" · "reverse all comparison and sort operations") · Stripe "Pagination"(`limit` 기본 10 · 1 ~ 100 · 객체 ID · `has_more` · 역시간순) · GitHub Docs(`link` 헤더의 네 rel · "For most endpoints, the maximum value of `per_page` is `100`" · 넘기면 오류 없이 줄임 · `page` · `before`/`after` · `since`) · Kubernetes "API Concepts"("a `continue` token will expire after a short amount of time (by default 5 minutes) and return a `410 Gone`" · 토큰이 `resourceVersion` 과 마지막 위치를 담음).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 07-versioning-and-compatibility

본 것: `2-summary.md` 325줄 · `1-question.md` 18줄 · `3-answer.md` 79줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:152(새 줄) | 질문정답 | (없음) → "비용이 생기는 자리는 다르다. 경로 버전은 메이저 버전마다 코드 경로와 테스트가 겹치고, 날짜 버전은 변환 모듈이 계속 쌓여 그것을 유지해야 한다." | 질문 5 "각각 비용은 어디서 생기나"의 답(정답 5 의 표 "비용" 줄)이 정리 글에는 "유지·테스트할 조합이 는다" 한마디뿐이었다. 정답의 말을 그대로 옮김(새 사실 없음) | 고침 |
| 2-summary.md:304 | 이해 | "`Sunset`(RFC 8594)은 응답하지 않게 될 시각이다." → "…은 그 뒤로 응답하지 않게 될 가능성이 높은 시각이다." | 같은 글 :173 은 "가능성이 높다", 그림은 "응답하지 않을 수 있음"이라 핵심 문장만 단정이었다. RFC 8594 "indicates that a URI is likely to become unresponsive at a specified point in the future" | 고침 |
| 2-summary.md:89~121 | 사실 | Jackson 2.19.2 · 3.0.0 실험 출력 | 다시 돌리지 못함. 기대는 사실은 대조함 — jackson-databind 3.0.0 `DeserializationFeature`: `FAIL_ON_UNKNOWN_PROPERTIES(false)` "disabled by default as of Jackson 3.0 (in 2.x it was enabled)" · `FAIL_ON_NULL_FOR_PRIMITIVES(true)` · 3.0 릴리스 노트 #493 | 확인하지 못함 |
| 2-summary.md:45~47 · 318 | 사실 | DDIA 4장의 backward · forward 호환 정의 | 책 본문을 열 수 없다(글도 "본문을 인용한 요약으로 확인"이라 적는다) | 확인하지 못함 |

돌려 본 것: `DateTimeFormatter.RFC_1123_DATE_TIME` 으로 2027-04-01T00:00Z 를 찍으면 `Thu, 1 Apr 2027 00:00:00 GMT`(JDK 1.8 `jjs`) — 글의 "날짜를 한 자리로 냈다"와 같다. `@1688169599` = 2023-06-30 23:59:59 UTC.

대조해 맞은 것: AIP-180(세 호환 · 추가 허용 목록 · "Changing string length" · "Changing value format or construction" · "Default values must not change" · 요청 전용 enum 은 자유롭게 · 응답 enum 의 경고) · AIP-185(<https://google.aip.dev/185> — "must not expose minor or patch version numbers" · "updated in place" · "must not depend on a previous major version" · 베타 "we recommend 180 days") · RFC 9745(2025-03 · Standards Track · `Deprecation: @1688169599` · "does not change any behavior of the resource" · `rel="deprecation"` · Sunset 은 Deprecation 보다 이르면 안 됨(MUST NOT) · "for historical reasons the Sunset HTTP header field uses a different data format for date") · RFC 8594(2019-05 · Informational · `Sunset: Sat, 31 Dec 2018 23:59:59 GMT`) · RFC 9110 §5.6.7("the sender MUST generate those timestamps in the IMF-fixdate format") · Stripe 블로그(2017-08-05 · Brandur Leach · "Fields that were present before should stay present, and fields should always preserve their same type and name" · 첫 요청 때 계정을 고정 · "version change module" · 거꾸로 적용) · Stripe "Upgrade your integration"(Java · Go · .NET 은 SDK 출시 때의 버전에 고정) · spring-framework v7.0.0 `Jackson2ObjectMapperBuilder`(`@Deprecated(since = "7.0", forRemoval = true)` · `FAIL_ON_UNKNOWN_PROPERTIES` is disabled).

문장 다듬기: 2줄. (1) :45 "DDIA 4장의 정의(1판, 인용 요약 경유로 확인)" → "DDIA 4장의 정의(1판 — 책 본문이 아니라 본문을 인용한 요약으로 확인)" (2) :196 "…이 헤더를 지표로 올리는 것이 실무 포인트다." → "그래서 실무에서는 클라이언트 SDK·게이트웨이 로그가 이 헤더를 지표로 올리게 한다."

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 2 · 구조 제안 0 · 확인하지 못함 2.

### 08-schema-and-serialization

본 것: `2-summary.md` 344줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

사실 · 질문과 정답 · 최신성에서 고칠 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:24~25 | 구조 | "똑같은 구조다." 바로 뒤가 "실무 예"다. 다른 주제처럼 비유와 대상을 잇는 한 줄(칸 이름 = JSON 의 필드 이름 · 칸 번호 = Protobuf 의 필드 번호 · 쓴 사람의 양식 = Avro 의 writer 스키마)을 넣는 안 | 새 줄을 더하는 다리 — 글의 줄기에 닿아 제안으로 | 제안 |
| 2-summary.md:34 · 117~124 · 148~150 · 168~170 · 177~179 · 210~214 · 82 | 사실 | protobuf-java · Avro · protoc 실험 출력, Node 22 의 `context.source` | 다시 돌리지 못함. 손으로 셈해 맞은 것 — JSON 22바이트 · `08 01 10 88 27`(5000 = `88 27`) · Avro `02 90 4e`(zigzag 10000 = `90 4e`) · 300 = `ac 02` · int32 −1 = 값 10바이트 + 태그 · 필드 16 의 태그 `80 01` · v1 바이트 12개. Node 18 로 돌려 맞은 것 — `…993` → `…992` · `1234567890123456789` → `1234567890123456800` · `=== ` 가 true · 다시 직렬화한 글. `context.source` 는 Node 18 에 없어 못 봄 | 확인하지 못함 |

대조해 맞은 것: RFC 8259 §6 · proto3 가이드("field numbers in the range 1 through 15 take one byte to encode. Field numbers in the range 16 through 2047 take two bytes" · "Reusing a field number makes decoding wire-format messages ambiguous" · "A parse/merge error (best case scenario)" · "Leaked PII/SPII" · "Data corruption" · `reserved` 번호와 이름 · "Proto3 messages preserve unknown fields" · 잃는 두 경우 "Serialize a proto to JSON" · "Iterate over all of the fields in a message to populate a new message" · "`int32`, `uint32`, `int64`, `uint64`, and `bool` are all compatible") · Field Presence("at least v3.15, or v3.12 using `--experimental_allow_proto3_optional`") · ProtoJSON(int64 · fixed64 · uint64 는 "decimal string") · protobuf `CHANGES.txt`("2017-11-09 version 3.5.0" · "Unknown fields are now preserved in proto3 for most of the language implementations") · Avro 1.12.0 명세의 Schema Resolution(이름으로 짝지음 · writer 에만 있으면 무시 · reader 의 기본값 · 없으면 오류 · 승격 넷 · enum 기본값) · Node 22.23.2 가 실제 판인 것(nodejs.org 의 배포 목록).

문장 다듬기: 1줄. :22 "대신 쓴 사람이 쓴 양식을 같이 받아야 읽는다." → "대신 쓴 사람이 사용한 양식을 함께 받아야 읽을 수 있다."

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 09-async-apis-and-webhooks

본 것: `2-summary.md` 383줄 · `1-question.md` 18줄 · `3-answer.md` 84줄.

근거(낡음 가운데 앞의 셋): Standard Webhooks 명세 파일의 커밋 내력(GitHub API) — `bece768d` 2025-02-16 · `ab684414` 2026-10-30(끝점 확인 확장) · `3d65b182` 2026-11-18 "Introduce a new HSM-friendly asymmetric signature scheme". 지금의 명세 <https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md>: "Symmetric signatures are prefixed with `v1` and asymmetric with `v2a`" · 서명 대상 "Asymmetric signatures: `endpoint_id.msg_id.timestamp.payload`" · "`ed25519` over the SHA-256 hash of the content" · 각주 "Earlier versions of this specification defined `v1a`, which signed the content itself (without an endpoint ID) and required a unique key pair per endpoint. It has been deprecated in favor of `v2a`".

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:102~106 | 낡음 | 그림의 "비대칭(v1a): ed25519 개인키로 서명, 받는 쪽은 공개키로 검증" → "비대칭(v2a): 엔드포인트 ID + "." + 서명 대상 → SHA-256 해시 → ed25519 개인키로 서명 / 받는 쪽은 공개키로 검증" + 그림 아래에 `v1a` 가 폐기된 것과 `v2a` 의 차이를 적은 줄 하나 | 위 | 고침 |
| 2-summary.md:72 | 낡음 | "명세 파일 마지막 커밋 2025-02-16 확인" → "2026-12-23에 본 명세 파일의 마지막 커밋은 2026-11-18" | 위 | 고침 |
| 2-summary.md:379 | 낡음 | 근거 줄 "(2026-10-04 열람, 명세 파일 마지막 커밋 2025-02-16) — … v1/v1a …" → "(2026-12-23 다시 열람, 명세 파일 마지막 커밋 2026-11-18 — 비대칭 서명이 v1a에서 v2a로 바뀐 판) — … v1/v2a …" | 위 | 고침 |
| 2-summary.md:207 | 낡음 | "(Stripe는 최대 24시간 동안 옛 비밀을 유지할 수 있다)" → "(Stripe는 옛 비밀의 만료를 최대 7일까지 미룰 수 있다 — 2026-12-23 문서 확인)" | <https://docs.stripe.com/webhooks> "Roll endpoint signing secrets periodically": "You can choose to immediately expire the current secret or delay its expiration for up to 7 days" | 고침 |
| 2-summary.md:381 | 낡음 | 근거 줄 "비밀 회전 최대 24시간" → "비밀 회전 때 옛 비밀의 만료를 최대 7일까지 미룸"(+ "비밀 회전 기간은 2026-12-23 다시 확인") | 위 | 고침 |
| 2-summary.md:256~290 | 구조 | 실험 D · E 가 `## 적용` 의 `### 2. 받는 쪽 엔드포인트` 안에 라벨만 달고 들어 있다. 규칙 글의 꼴(`### 실험: …` 절)에 맞춰 따로 절로 빼는 안 | 절을 더하는 일 | 제안 |
| 2-summary.md:150~161 · 279~283 | 사실 | 실험 B · C · D · E 의 출력 | 다시 돌리지 못함. A 의 시험 벡터는 다시 돌려 맞음 — 글의 `openssl` 줄에 `msg_p5jXN8AQM9LWM0D4loKWxJek` · `1614265330` · `{"test": 2432232314}` 를 넣어 `g0hM9SsE+OTPJTGt/tmIKtSyZlE3uFJELVlNIOLJ1OE=` | 확인하지 못함 |

바뀐 명세에서도 글의 말이 그대로 맞는 것: 헤더 셋 · 대칭 서명 대상 `msg_id.timestamp.payload` · `whsec_` · `whsk_` · `whpk_` · "Prefer asymmetric signature schemes over symmetric ones" · 상수 시간 비교 · "save the IDs in redis for 5 minutes" · 재전송 예시 일정(누적 75:35:05) · 2xx 만 성공 · 3xx · `410 Gone` · `429` · `502` · `504` · `retry-after` · 타임아웃 "between 15 and 30s" · "usually smaller than 20kb" · "This is a very common failure mode" · smokescreen · thin · full. 실험의 대칭 서명(v1)은 바뀌지 않았다.

대조해 맞은 것: Standard Webhooks Java 라이브러리 `WebhookBase.java`(`TOLERANCE_IN_SECONDS = 5 * 60` · `now - TOLERANCE` 보다 이르거나 `now + TOLERANCE` 보다 늦으면 거부) · Stripe 문서(라이브 3일 · 지수 백오프 · 샌드박스 "three times over the course of a few hours" · 대시보드 15일 · CLI 30일 · "Snapshot events record `created` in seconds" · 이벤트 ID 로 중복 가리기 · "two separate Event objects" · `fetchRelatedObject()` · raw body · 기본 허용 오차 5분 · NTP · "Don't use a tolerance value of `0`" · IP allowlisting · 2xx 를 빨리 · 비동기 큐) · RFC 9110 §10.2.3.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 5 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 10-notification-delivery-pipeline

본 것: `2-summary.md` 328줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:175 | 이해 | "응답만 두 번 잃자 재시도 세 번이 그대로 세 통이 됐다." → "…시도 세 번이 그대로 세 통이 됐다." | 바로 위 출력은 "시도 3회, 도착 3통"이다. 응답을 두 번 잃었으니 재시도는 두 번이다 | 고침 |
| 2-summary.md:155~170 | 사실 | 실험 A ~ E 의 출력 | 다시 돌리지 못함. 야간 창의 네 경우는 글의 규칙(21:00 이상 또는 08:00 미만이면 다음 08:00)으로 셈해 맞음 | 확인하지 못함 |

그대로 둔 것: FCM 문서 둘의 "갱신판" 날짜(ErrorCode 2026-02-03 · 등록 관리 2026-10-01)는 글이 읽은 판의 기록이다. 2026-12-23 의 판(ErrorCode "Last updated 2026-11-09" · 등록 관리 "Last updated 2026-12-18")에서도 글이 옮긴 내용은 모두 그대로다.

대조해 맞은 것: 정보통신망법 제50조 ② · ③ · ④(국가법령정보센터 — "[시행 2026. 10. 2.] [법률 제21988호, 2026. 9. 29., 일부개정]" · ③ 의 조문이 글의 인용과 글자까지 같음) · 시행령 제61조 ②("[대통령령 제36728호 …]" · "법 제50조 제3항 단서에서 “대통령령으로 정하는 매체”란 전자우편을 말한다.") · FCM ErrorCode(코드별 HTTP 상태 일곱 · "4096 bytes for most messages, or 2048 bytes in the case of messages to topics" · "remove this registration token from the app server and stop using it" · "Honor the Retry-After header" · "Senders that cause problems risk being denylisted" · "minimum initial delay of 1 minute" · invalid data key · invalid TTL) · FCM 등록 관리(한 달 · stale · "inactive for 270 days" · "once per month" · "no benefit to doing the refresh more frequently than weekly" · "it signals an invalid registration only if the payload is completely valid") · FCM collapsible("a message that may be replaced by a new message if it has yet to be delivered to the device") · APNs(410 "The device token is no longer active for the topic" · `Unregistered` · `ExpiredToken` · `timestamp` 는 밀리초).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 02 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK
- `python3 -m unittest discover -s scripts/sync/tests` — 35 OK
- `python3 scripts/notes/check_notes.py --all` — 869 PASS / 0 FAIL
- `python3 scripts/notes/gen_area_readme.py --check` — 생성 문서 전부 같음
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다. 질문의 수(10 · 9 · 9 · 9 · 9) · 정답의 수 · 번호 · 파일 목록이 `origin/main` 과 같다. `1-question.md` 는 다섯 모두 손대지 않았다.
- 묶음의 합: 사실 0 · 질문정답 2 · 낡음 5 · 이해 4 · 문장 3 · 구조 제안 3 · 확인하지 못함 6. 본 줄 수 2,169.

### 다음 묶음이 알아둘 것

- **커뮤니티 명세와 회사 문서의 날짜 달린 문장**: "마지막 커밋 ○○ 확인" · "○○ 열람"이 붙은 출처는 그 뒤 바뀌었을 수 있다. Standard Webhooks 명세는 2026-11-18 에 비대칭 서명이 `v1a` → `v2a` 로 바뀌었다 — `26-case-delivery-webhook` 과 뒤 주제가 `v1a` · 서명 대상을 적으면 같은 근거로 본다. GitHub 의 파일은 `gh api 'repos/<저장소>/commits?path=<파일>'` 로 마지막 커밋을 본다.
- **Stripe 문서의 수치**는 조용히 바뀐다(비밀 회전 24시간 → 7일). 재시도 3일 · 수동 재전송 15일 · 30일 · 허용 오차 5분은 2026-12-23 에도 그대로다.
- **실험 출력 아래 관찰 줄의 셈**(쪽 수와 넘긴 횟수 · 시도와 재시도)이 출력과 한 칸 어긋나는 꼴이 둘 나왔다.
- 법령은 국가법령정보센터의 조문 화면이 본문을 따로 불러온다 — 화면의 `lsiSeq` 값으로 본문(`lsInfoR.do`)을 받아야 글자가 보인다.

## 묶음 03 (2026-12-23 · 기준 `f68908e2` — 묶음 02 의 끝)

공통: 이 다섯 주제에도 `4-study.md` 가 없다. 실험 출력(JDK 21 · PostgreSQL 17 · nginx · grpc-java 1.72.0 — 모두 컨테이너)은 다시 돌리지 못했다. 출력과 그 아래 관찰 줄 · 표 · 핵심 문장 · 정답의 수는 서로 손으로 대조했고, 실험이 기대는 소스와 문서는 원문으로 대조했다. `1-question.md` 와 `3-answer.md` 는 다섯 모두 손대지 않았다.

### 11-concurrency-control-in-apis

본 것: `2-summary.md` 265줄 · `1-question.md` 19줄 · `3-answer.md` 83줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:60 | 질문정답 | (없음) → 줄 하나를 더함: "반대로 `If-None-Match`는 약한 비교라 `W/"3"`과 현재 `"3"`이 일치한다. 일치하면 조건이 거짓이 되어 서버는 메서드를 실행하지 않고, GET·HEAD에는 304 Not Modified를, 그 밖의 메서드에는 412를 준다(§13.1.2)." | 질문 4 의 뒤 절반("`If-None-Match: W/"3"`으로 GET하면?")의 답 304 가 정답에만 있고 정리 글에는 관련 주제 줄의 낱말뿐이었다. RFC 9110 §13.1.2 <https://www.rfc-editor.org/rfc/rfc9110#section-13.1.2>: "the origin server MUST respond with either a) the 304 (Not Modified) status code if the request method is GET or HEAD or b) the 412 (Precondition Failed) status code for all other request methods" | 고침 |
| 2-summary.md:109~142 | 사실 | 실험 L1 ~ L5 의 출력 | 다시 돌리지 못함. 관찰 줄 · 장애 4 · 핵심 문장 · 정답 6 의 수(7회 1~14개 · 점검 4회 1·4·15·3 · atomic 매번 1)는 서로 맞는다 | 확인하지 못함 |

대조해 맞은 것: RFC 9110 §13.1.1("MUST NOT perform the requested method if the condition evaluates to false" · "MAY indicate that the conditional request failed by responding with a 412" · "appears to have already been applied … MAY respond with a 2xx" · "(e.g., a nonatomic increment) are likely to collide" · `*` 는 "has a current representation") · §13.1.2(`*` 는 현재 표현이 있으면 거짓 · "lost update" 의 변형) · §13.2.1 · §13.2.2 · RFC 6585 §3 · AIP-154(`etag` 는 문자열 must · 서버가 출력에 must · 불일치 "**must** send an `ABORTED` error response" · 안 보내면 "**should** permit" · "**may** require … `INVALID_ARGUMENT`" · 변경 기록 "2021-03-05: Changed the etag error from `FAILED_PRECONDITION` (which becomes HTTP 400) to `ABORTED` (409)") · `google/rpc/code.proto`("(b) Use `ABORTED` if the client should retry at a higher level. For example, when a client-specified test-and-set fails, indicating the client should restart a read-modify-write sequence" · "HTTP Mapping: 409 Conflict") · Kubernetes API Concepts("the API server returns a `409 Conflict` error response") · nginx CHANGES("Changes with nginx 1.7.3 08 Jul 2014" · "weak entity tags are now preserved on response modifications, and strong ones are changed to weak").

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 12-filtering-sorting-search

본 것: `2-summary.md` 399줄 · `1-question.md` 19줄 · `3-answer.md` 83줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:39 | 이해 | ""스키마에 안 맞는다"의 정의가 없는 필드·타입이 다른 값·enum 밖의 값 등이다." → ""스키마에 안 맞는다"는 스키마에 없는 필드, 필드의 타입과 다른 값, enum 밖의 값 같은 것을 말한다." | 앞 문장은 "정의가 없는 필드"로도 읽혀 뜻이 갈린다. AIP-160 §Validation <https://google.aip.dev/160>: "Schematic validation refers, but is not limited to, the following: Fields referenced in the `filter` **must** exist on the filtered schema · Field values … **must** align to the type of the field · Field values for bounded data types e.g. `enum` … **must** be a valid value in the set" | 고침 |
| 2-summary.md:82~119 · 129~139 · 146~165 · 177~191 · 198~213 · 231~241 · 258~270 | 사실 | 실험 A · B · C · Q6 의 출력 | 다시 돌리지 못함. 셈은 맞다 — 366.446 ÷ 0.139 ≈ 2,636(약 2,600배) · 2,979.7 ÷ 2.481 ≈ 1,201(약 1,200배) · 3,518 ÷ 2.97 ≈ 1,184 · 16,880 + 17,312 + 15,760 = 49,952kB(약 50MB) · 6.554 ÷ 1.150 ≈ 5.7 · 3,480 ÷ 610 ≈ 5.7(약 6분의 1) | 확인하지 못함 |

대조해 맞은 것: AIP-132 §Ordering("comma separated list of fields" · "The default sorting order is ascending" · "`" desc"` suffix" · "Redundant space characters in the syntax are insignificant" · "Subfields are specified with a `.` character") · AIP-160(이항 · 비교 · `NOT` 과 `-` · `.` 은 should · "**must** provide the `:` operator, which means "has"" · "the API **should** error with `INVALID_ARGUMENT`. Wherever validation is relaxed for `filter`, the API **must** document the difference" · "(to avoid "queries of death" or other performance concerns)" · "Further structure or limitations **must** be clearly documented" · 홀로 쓴 리터럴의 대상 필드 "**must** document which fields it considers") · JSON:API 1.1("The sort order for each sort field **MUST** be ascending unless it is prefixed with a minus" · "it **MUST** return `400 Bad Request`" · "The `filter` query parameter family is reserved" · "JSON API is agnostic about the strategies supported by a server") · PostgreSQL 17 `tuplesort.c` 의 `puttuple_common`(`state->memtupcount > state->bound * 2 || (state->memtupcount > state->bound && LACKMEM(state))`) · PostgreSQL 17 문서 "F.33. pg_trgm"("the search string need not be left-anchored" · "a pattern with no extractable trigrams will degenerate to a full-index scan").

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 13-long-running-operations

본 것: `2-summary.md` 326줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:221 | 낡음 | "IETF Idempotency-Key 초안(-07, 만료)은 `422`를 쓴다" → "IETF Idempotency-Key 초안(-09, 2026-11-21 — 2026-12-23 확인)은 `422`를 쓴다" | datatracker `doc.json` <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/>: rev 09 · 2026-11-21 · Active(2027-05-25 만료). -09 §2.7: "If there is an attempt to reuse an idempotency key with a different request payload, the resource SHOULD reply with an HTTP 422 status code". 묶음 01 이 `05-idempotency-keys` 를 -09 로 고친 것과 맞춘다 | 고침 |
| 2-summary.md:79 | 질문정답 | "성공은 보장하지 않는다. 취소에 성공하면…" → "성공은 보장하지 않는다. 서버가 이 메서드를 지원하지 않으면 `UNIMPLEMENTED`를 돌려준다. 취소에 성공하면…" | 정답 7 의 "지원하지 않으면 `UNIMPLEMENTED`"가 정리 글에 없었다. `google/longrunning/operations.proto` <https://github.com/googleapis/googleapis/blob/master/google/longrunning/operations.proto>: "If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`" | 고침 |
| 2-summary.md:135~153 | 사실 | 실험 출력(504 둘 · 리포트 수 · 폴링) · nginx 1.31.6 | 다시 돌리지 못함. 관찰 줄의 셈(폴링 네 번 · 약 6초 뒤 완료)과 정답 3 은 출력과 맞는다 | 확인하지 못함 |

그대로 둔 것: Azure REST API Guidelines 는 글이 읽은 뒤(2026-10-22) 파일이 한 번 바뀌었다(서비스 버전 가이드를 가리키는 줄). 글이 옮긴 LRO 절의 내용은 2026-12-23 의 판에서도 모두 그대로다.

대조해 맞은 것: RFC 9110 §15.3.3("There is no facility in HTTP for re-sending a status code from an asynchronous operation" · "intentionally noncommittal" · "ought to describe the request's current status and point to (or embed) a status monitor") · §15.4.4 · §15.6.5 · AIP-151(머리 `created: 2019-07-25` · 변경 기록의 맨 위 2025-02-04 · "A good rule of thumb is 10 seconds" · `operation_info` must · "the resource **should** indicate that it is not usable, generally with a state enum" · "**must** return `ABORTED` if a user attempts a parallel operation" · "A good rule of thumb for operation expiry is 30 days" · 시작을 막는 오류와 실행 중 실패 must · "is a breaking change") · `operations.proto`(Cancel 의 "success is not guaranteed" · "the operation is not deleted" · "`1`, corresponding to `Code.CANCELLED`" · Wait 의 "on a best-effort basis … even an immediate response is no guarantee that the operation is done") · Azure Guidelines("if the 99th percentile response time is greater than 1 second" · PUT 은 "`201-Created` status code for create or `200-OK` for replace" · DELETE · POST 액션 `202 Accepted` · 자원 없는 액션 `PUT <operation-endpoint>/<operation-id>` → `201 Created` · "**DO NOT** use a long-running POST to create a resource" · "`409-Conflict` if the `Operation-Id` header matches an existing operation unless the request is identical" · status 다섯 · `result` 는 "`status`=="Succeeded" && Action LRO" · "**DO NOT** include a `result` property … that is not an action-type" · `retry-after` 는 초 · "at least 24 hours") · nginx `proxy_read_timeout`(기본 `60s` · "only between two successive read operations") · AWS ALB 문서("sets the idle timeout value for your load balancer to 60 seconds" · "1 to 4000 seconds").

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 15-rpc-and-grpc

본 것: `2-summary.md` 337줄 · `1-question.md` 19줄 · `3-answer.md` 76줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:69 · 275 | 질문정답 | "정상 gRPC 응답의 HTTP 상태는 200이다." → :69 "gRPC 서버가 낸 응답은 `grpc-status`가 오류여도 HTTP 상태가 200이다." · :275 "gRPC 서버가 낸 응답은 오류여도 HTTP 상태가 200이다." | 질문 2 는 "오류가 났을 때 HTTP 상태는 무엇인가"를 묻고 정답은 "gRPC 오류여도 200"이다. 정리 글의 "정상 gRPC 응답"은 "성공한 응답"으로 읽혀 답이 나오지 않는다. `PROTOCOL-HTTP2.md` <https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-HTTP2.md>: "a gRPC error response, which uses status 200 (OK)" · "**HTTP-Status** → ":status 200"" | 고침 |
| 2-summary.md:274 | 이해 | (없음) → 진단 코드 아래에 줄 하나를 더함: "위 지표 식의 `grpc_code!="OK"`는 오류로 끝난 RPC만 센다. 연결 편중을 볼 때는 이 조건을 빼고 Pod별 전체 RPC 수를 비교한다." | 코드의 주석은 "서버별 RPC 수를 Pod별로 비교"인데 그 아래 식은 오류만 고른다 — 편중은 전체 수로 봐야 보인다. 코드 줄은 그대로 뒀다(`# ` 로 시작하는 줄이라 제목 줄의 기계 확인에 걸린다) | 고침 |
| 2-summary.md:108~122 · 154~158 · 187~189 · 237~238 | 사실 | 실험 출력(데드라인 · 전파 · 상태 코드 · LB 정책 · 서비스 설정) | 다시 돌리지 못함. 696ms ≈ 1000 − 300 − 왕복 · 관찰 줄과 정답의 수는 출력과 맞는다 | 확인하지 못함 |

대조해 맞은 것: gRPC Core concepts("both the client and server make independent and local determinations of the success of the call, and their conclusions may not match" · "Changes made before a cancellation are not rolled back") · Deadlines 가이드("By default, gRPC does not set a deadline which means it is possible for a client to end up waiting for a response effectively forever" · "is supported by some gRPC implementations. In some languages this behavior needs to be explicitly enabled (e.g. C++) and in others it is enabled by default (e.g. Java and Go)" · "the server application is responsible for stopping any activity it has spawned" · "This shields your system from any clock skew issues") · Status codes 가이드(코드 번호 열일곱 · `FAILED_PRECONDITION` 줄의 (a) (b) (c) 지침) · Retry 가이드("Jitter of plus or minus 20%" · "unlimited transparent retry when RPC never leaves the client" · "a single transparent retry when RPC reaches the gRPC server library, but has never been seen by the server application logic" · "disable retries entirely … which disables transparent retries and any configured retry policies") · Keepalive 가이드(`MAX_CONNECTION_AGE` "INT_MAX (Infinite)" · `KEEPALIVE_TIME` 클라이언트 "INT_MAX (Disabled)") · `PROTOCOL-HTTP2.md`("at most 8 digits" · 단위 여섯 · "Compressed-Flag … 1 byte" · "Message-Length … 4 byte unsigned integer (big endian)") · `http-grpc-status-mapping.md`(표의 여덟 줄 · "to be used _only_ for clients that received a response that did not include grpc-status" · "Servers _must not_ use this table … neither symmetric nor 1-to-1") · gRPC 블로그의 날짜 2017-06-15 · Kubernetes 블로그(2018-11-07 · William Morgan) · grpc-java v1.72.0 `GrpcUtil.java`(`DEFAULT_MAX_MESSAGE_SIZE = 4 * 1024 * 1024`).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 16-grpc-streaming-modes

본 것: `2-summary.md` 328줄 · `1-question.md` 18줄 · `3-answer.md` 71줄.

사실 · 질문과 정답 · 최신성에서 고칠 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:26~27 | 구조 | "똑같은 구조다." 바로 뒤가 "실무 예"다. 다른 주제처럼 비유와 대상을 잇는 한 줄(물 = 메시지 · 꼭지를 잠그기 = 흐름 제어 · 넘친 물 = 버퍼에 쌓인 메시지 · 물이 끊김 = 끝 상태가 OK 가 아닌 종료)을 넣는 안 | 새 줄을 더하는 다리 — 글의 줄기에 닿아 제안으로(08 과 같은 꼴) | 제안 |
| 2-summary.md:50~51 · 84~87 · 114~123 · 173~177 · 180~186 | 사실 | 실험 출력(절단 · 데드라인 · 느린 소비자) | 다시 돌리지 못함. 셈은 맞다 — 373 − 307 = 66 · 373 − 281 = 92(10KB 씩 약 0.7 ~ 0.9MB) · 292 − 83 = 209MB(약 210MB) · 6,186 − 6,174 = 12ms | 확인하지 못함 |

대조해 맞은 것: gRPC Core concepts("gRPC guarantees message ordering within an individual RPC call" · "The two streams operate independently, so clients and servers can read and write in whatever order they like") · Flow Control 가이드("It applies to streaming RPCs and is not relevant for unary RPCs" · "the gRPC framework will wait before returning from a write call" · "that does not mean that it has gone out over the network" · 교착 경고) · RFC 9113 §5.2.1("operates between the endpoints of a single hop" · "The initial value for the flow-control window is 65,535 octets" · "only DATA frames are subject to flow control") · §6.8("the highest-numbered stream identifier for which the sender of the GOAWAY frame might have taken some action on or might yet take action on") · grpc-java v1.72.0 `NettyChannelBuilder.java`(`DEFAULT_FLOW_CONTROL_WINDOW = 1024 * 1024` · `GRPC_EXPERIMENTAL_AUTOFLOWCONTROL` 이 없으면 `"true"`) · `NettyServerBuilder.java`(`autoFlowControl = true`).

문장 다듬기: 1줄. :148 "쓰기 호출이 돌아오기 전에 멈출 수도 있고, 쓴 데이터는 곧장 선으로 가지 않고 프레임워크 버퍼에 들어간다." → "필요하면 프레임워크가 쓰기 호출에서 돌아오기 전에 기다린다. 쓴 데이터는 곧장 선으로 가지 않고 프레임워크 버퍼에 들어간다."(무엇이 멈추는지가 빠져 있었다 — 원문 "the gRPC framework will wait before returning from a write call")

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 03 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK
- `python3 -m unittest discover -s scripts/sync/tests` — 35 OK
- `python3 scripts/notes/check_notes.py --all` — 869 PASS / 0 FAIL
- `python3 scripts/notes/gen_area_readme.py --check` — 생성 문서 전부 같음
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다. 질문의 수(10 · 10 · 10 · 10 · 9) · 정답의 수 · 번호 · 파일 목록이 `origin/main` 과 같다(바뀐 파일은 다섯 주제의 `2-summary.md` 뿐).
- 15 는 커밋이 둘이다 — 처음에 진단 코드의 주석 줄(`# ` 로 시작)을 고쳤다가 제목 줄의 기계 확인에 걸려, 그 줄을 되돌리고 코드 아래에 풀이를 더했다.
- 묶음의 합: 사실 0 · 질문정답 3 · 낡음 1 · 이해 2 · 문장 1 · 구조 제안 1 · 확인하지 못함 5. 본 줄 수 2,155.

### 다음 묶음이 알아둘 것

- **정답에만 있는 답**이 이 묶음에서 가장 많이 나왔다(셋). 질문이 "~ 하면?" 을 둘 묻는 꼴에서 뒤 절반의 답(304 · `UNIMPLEMENTED` · 오류 때의 HTTP 상태)이 정리 글에 없다 — 질문마다 답의 낱말을 정리 글에서 찾아본다.
- **코드 블록 안의 `# ` 로 시작하는 주석 줄**(bash · PromQL)은 고치면 제목 줄의 기계 확인(`^[-+]#{1,6} `)에 걸린다. 그런 줄은 그대로 두고 코드 아래에 풀이를 더한다.
- **Idempotency-Key 초안**은 -09(2026-11-21)다. 뒤 주제(14 · 22 ~ 27)가 -07 · "만료"로 적으면 같은 근거로 고친다. gRPC 문서(grpc.io 의 가이드 · `PROTOCOL-HTTP2.md`)는 `grpc/grpc.io` 저장소의 `content/en/docs/…` 원문으로 받으면 글자가 그대로 보인다.

## 묶음 04 (2026-12-23 · 기준 `bc4f44ba`)

공통: 이 다섯 주제에도 `4-study.md` 가 없다. 컨테이너 실험(nginx · Kafka · JDK 21)은 다시 돌리지 못했다. 21 의 실험만 Node 18 에 같은 판의 패키지를 깔아 다시 돌렸다.

### 18-api-style-selection

본 것: `2-summary.md` 195줄 · `1-question.md` 18줄 · `3-answer.md` 85줄.

사실 · 질문과 정답 · 최신성 · 문장에서 고칠 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:85~90 | 사실 | 실험 출력(REST GET · GraphQL POST · GraphQL GET 의 캐시 상태와 백엔드 도달 횟수) | 다시 돌리지 못함. 관찰 줄 · 장애 2 · 핵심 문장 · 정답 3 · 8 의 수(GET 1번 · POST 5번)는 출력과 맞는다 | 확인하지 못함 |

대조해 맞은 것: Fielding 2000 5.1.5("REST is defined by four interface constraints: identification of resources; manipulation of resources through representations; self-descriptive messages; and, hypermedia as the engine of application state" · "The trade-off, though, is that a uniform interface degrades efficiency, since information is transferred in a standardized form rather than one which is specific to an application's needs" · "designed to be efficient for large-grain hypermedia data transfer, optimizing for the common case of the Web") · RFC 9110 §9.2.3("This specification defines caching semantics for GET, HEAD, and POST, although the overwhelming majority of cache implementations only support GET and HEAD") · §9.3.3("Responses to POST requests are only cacheable when they include explicit freshness information … and a Content-Location header field that has the same value as the POST's target URI. A cached POST response can be reused to satisfy a later GET or HEAD request. In contrast, a POST request cannot be satisfied by a cached POST response because POST is potentially unsafe") · grpc-web README <https://github.com/grpc/grpc-web>("gRPC-web clients connect to gRPC services via a special proxy; by default, gRPC-web uses Envoy" · "Server-side Streaming RPCs … (NOTE: Only when `grpcwebtext` mode is used.)" · "Client-side and Bi-directional streaming is not currently supported") · grpc `doc/PROTOCOL-WEB.md`("Due to browser limitation") · graphql.org "Performance"("requests made with this HTTP method are typically considered cacheable by default and can help facilitate HTTP caching or the use of a content delivery network (CDN)" · "Using persisted queries … will allow the client to send a hash of the query instead") · GraphQL over HTTP 초안 <https://http-spec.graphql.org/draft/>("GET requests MUST NOT be used for executing mutation operations … status code 405 (Method Not Allowed) is RECOMMENDED") · nginx `proxy_cache_methods`(기본 `GET HEAD`) · `proxy_cache_key`(기본 `$scheme$proxy_host$request_uri`).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 19-api-gateway-and-bff

본 것: `2-summary.md` 244줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:53 | 낡음 | "정규식이 일치하지 않으면 기억해 둔 접두사 location을 쓴다." → 같은 문장 뒤에 "(nginx 1.31.5부터는 그 사이에, 변수 값이 비어 있지 않고 `0`이 아니면 일치하는 술어(predicate) location을 설정 순서대로 한 번 더 본다)" | nginx `location` 문서 <https://nginx.org/en/docs/http/ngx_http_core_module.html#location>(2026-12-23 에 받음): "A location can be defined by a prefix string, a regular expression, or a predicate (1.31.5)" · "A predicate location matches if the variable value is not empty and is not equal to "0"" · "If no match with a regular expression is found, predicate locations are checked in the order of their appearance in the configuration file. If no predicate location matches, the configuration of the prefix location remembered earlier is used". 글의 실험은 1.31.6 으로 돌렸다 | 고침 |
| 2-summary.md:138 | 질문정답 | (없음) → Azure BFF 줄 아래에 "맞는 경우: 범용 백엔드 하나를 유지하는 개발 부담이 클 때, 특정 클라이언트 인터페이스의 요구에 맞춰 백엔드를 최적화하려 할 때." | 질문 7 이 "맞는 경우와 맞지 않는 경우를 둘씩" 묻는데 정리 글에는 "맞지 않는 경우"만 있었다. Azure "Backends for Frontends" <https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends>: "Use this pattern when: A shared or general-purpose backend service requires substantial development overhead to maintain. You want to optimize the backend for the requirements of specific client interfaces" | 고침 |
| 2-summary.md:71~76 · 117~121 | 사실 | 실험 1(nginx 게이트웨이) · 실험 2(집계 A · B · C)의 출력 | 다시 돌리지 못함. 관찰 줄의 셈은 출력과 맞는다 — 연속 6건 가운데 통과 셋(`/orders/0` · `1` · `2`) · 50 + 80 + 3000 = 3130ms(순차 약 3.1초) · 예산 300ms 에 307ms | 확인하지 못함 |

그대로 둔 것: 정답 8 의 "예제는 약 3분" · "HTTPS만"은 정리 글에 없는 덧붙임이지만 질문이 묻는 답(제한 · 위험)은 정리 글에 있다. Azure "Valet Key" 원문과는 맞는다("A short, window of operation, such as three minutes" · "Always use HTTPS to deliver the key").

대조해 맞은 것: Azure "Gateway Offloading"("Never offload business logic to the gateway" · "Configure backend services to accept requests only through the intended gateway path. Otherwise, clients can connect directly to a backend and bypass authentication, throttling, request inspection, and logging" · "Don't treat unverified forwarded headers as proof of identity" · "Use connection draining or graceful shutdown mechanisms" · 맞지 않는 경우 "service-specific logic or routing rules that tightly couple backend service changes to gateway configuration changes") · "Gateway Aggregation"("it might be acceptable to time out and return a partial set of data" · "Rather than build aggregation into the gateway, consider placing an aggregation service behind the gateway" · "it might return a partial response when missing data is acceptable, or it might fail the entire request when complete and consistent order data is required. Make this decision explicit in the policy design") · "Gateway Routing"("Use application Layer 7 routing" · "blue green deployments") · "Gatekeeper"("The gatekeeper runs in a limited privilege mode" · "doesn't access the credentials or keys") · "Backends for Frontends"("Code duplication is a probable outcome" · "should only handle client-specific logic" · "if your organization uses GraphQL with frontend specific resolvers, BFF services might not add value") · "Valet Key"("it's usually not possible to create a key that limits the size of the data" · "The URL containing the key might be recorded in server log files") · Sam Newman "Backends For Frontends"("Written on Nov 18 2015" · "as (ex-SoundClouder) Phil Calçado called it a Backend For Frontend (BFF)" · "from Stewart Gleadow … 'one experience, one BFF'") · microservices.io "API Gateway"("the single entry point for all clients" · "simply proxied/routed" · "fanning out to multiple services") · nginx `limit_req`("“leaky bucket” method" · "Requests with an empty key value are not accounted" · `limit_req_status` 기본 503) · JDK 21 `HttpRequest.Builder.timeout` Javadoc("The effect of not setting a timeout is the same as setting an infinite Duration, i.e. block forever").

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 20-messaging-protocols

본 것: `2-summary.md` 242줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

사실 · 질문과 정답 · 최신성 · 문장에서 고칠 것 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:79~101 | 사실 | 실험 출력(`g-manual` · `g-auto` 의 두 번 읽기 · `--describe`) | 다시 돌리지 못함. 관찰 줄 · 정답 4 의 수(2회차 m1~m3 / m4~m6 · `CURRENT-OFFSET 6` · `LAG 4` = 10 − 6)는 출력과 맞는다 | 확인하지 못함 |

대조해 맞은 것: MQTT 5.0 OASIS Standard("07 March 2019" · §4.3.1 "The message is delivered according to the capabilities of the underlying network. No response is sent by the receiver and no retry is performed by the sender" · 개요 "Message loss can occur. This level could be used, for example, with ambient sensor data" · "MUST be the minimum of the QoS of the originally published message and the Maximum QoS granted by the Server [MQTT-3.8.4-8]" · "The server is permitted to send duplicate copies … published with QoS 1 and the maximum QoS granted was QoS 0" · "within one and a half times the Keep Alive time period, it MUST close the Network Connection … [MQTT-3.1.2-22]") · RabbitMQ "AMQP 0-9-1 Model Explained"("Polling ("pull API"): this way is highly inefficient and should be avoided in most cases" · "connections are multiplexed with channels") · "Consumer Acknowledgements and Publisher Confirms"(""fire-and-forget"" · "should be considered unsafe" · "Values in the 100 through 300 range usually offer" · "automatically requeued" · "`redeliver`, set to `true`" · "`basic.ack` for a persistent message routed to a durable queue will be sent after persisting the message to disk") · "Heartbeats"("about 11 minutes with default configuration on Linux" · "default value suggested by RabbitMQ is `60`" · "Values within the 5 to 20 seconds range are optimal for most environments" · "about every `heartbeat timeout / 2` seconds" · "After two missed heartbeats") · Kafka 4.1 Protocol("Kafka uses a binary protocol over TCP. The protocol defines all APIs as request response message pairs" · "on a single TCP connection, requests will be processed in the order they are sent") · Kafka 4.1 설정 표(`acks` all · `enable.idempotence` true · `retries` 2147483647 · `delivery.timeout.ms` 120000 · `enable.auto.commit` true · `auto.commit.interval.ms` 5000 · `auto.offset.reset` latest · `session.timeout.ms` 45000 · `heartbeat.interval.ms` 3000).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 21-api-documentation-openapi

본 것: `2-summary.md` 231줄 · `1-question.md` 18줄 · `3-answer.md` 75줄.

본 것 · 문제 없음.

다시 돌린 것: 실험을 Node 18.19.1 · @apidevtools/swagger-parser 12.1.0 · ajv 8.20.0 · ajv-formats 3.0.1 로 다시 돌렸다(글은 node 22.23.2 — 판이 다르다. 구현 응답은 HTTP 서버 없이 같은 객체를 바로 검증기에 넣었다). `Missing $ref pointer "#/components/schemas/Ordr". Token "Ordr" does not exist.` · 예제 PASS · 구현 응답의 오류 넷(필수 `createdAt` · 추가 속성 `created_at` · `/id must be string` · `/status must be equal to one of the allowed values`) · 엄격 모드의 `strict mode: unknown keyword: "discriminator"` 가 글과 글자까지 같았다.

대조해 맞은 것: spec.openapis.org 각 판의 발행일(`dt-published` — 3.1.0 2021-02-15 · 3.1.1 2024-10-24 · 3.1.2 와 3.2.0 2025-09-19 · 3.2.1 2026-09-10. 2026-12-23 의 목록에서 3.2.1 이 가장 새 판이다) · OpenAPI 3.1.1("the Schema Object, which is a superset of the JSON Schema Specification Draft 2020-12" · `jsonSchemaDialect` "The default value for the `$schema` keyword within Schema Objects" · "The id MUST be unique among all operations described in the API … Tools and libraries MAY use the operationId to uniquely identify an operation" · "The version of the OpenAPI Document (which is distinct from the OpenAPI Specification version or the version of the API being described or the version of the OpenAPI Description)" · "the example SHOULD match the specified schema" · "Deprecated: The example field has been deprecated in favor of the JSON Schema examples keyword") · OpenAPI 3.0.3("an extended subset of JSON Schema Specification Wright Draft 00" · "null is not supported as a type (see nullable for an alternative solution)").

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 22-case-order-point

본 것: `2-summary.md` 328줄 · `1-question.md` 110줄 · `3-answer.md` 350줄. 원본 과제의 체크리스트 · 근거 모음과 대조했고, 근거 모음이 든 바깥 글은 원문을 받아 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:261 · 3-answer.md:280 · 286 | 사실 | "잔액을 읽거나 쓸 수 없으면 (카드를) 청구하지도, (계정을) 정지하지도 않는다" → "잔액 데이터가 없거나 잔액을 쓸 수 없으면 …" (따옴표 안의 문장 셋) | Twilio "Billing Incident Post-Mortem" <https://twilio.com/en-us/blog/billing-incident-post-mortem-breakdown-analysis-and-root-cause-html>: "We are now introducing robust fail-safes, so that if billing balances don’t exist or cannot be written, the system will not suspend accounts or charge credit cards". 원문의 조건은 "읽을 수 없으면"이 아니라 "없거나(don't exist)"다 — 사고에서도 잔액이 읽히기는 했다(0 으로). 질문 8 의 글에는 이 문장이 없어 그대로다 | 고침 |
| 2-summary.md:139 · 3-answer.md:130 | 사실 | 정리 글 "토스페이먼츠는 body 다르면 422/진행 중이면 409" → "토스페이먼츠는 진행 중이면 409(body가 다르면 422라는 구분은 그 회사 글이 IETF 초안의 제안으로 소개한다)" · 정답 "토스페이먼츠가 실제로 이 구분을 쓴다: …" → "토스페이먼츠의 글이 이 구분을 IETF 초안의 제안으로 소개한다: body 다르면 422, 진행 중이면 409(그 회사 API 문서에 실린 멱등키 에러는 진행 중의 409와 키 길이 초과의 400이다)." | 토스페이먼츠 "멱등성이 뭔가요?" <https://docs.tosspayments.com/blog/what-is-idempotency>: "IETF 명세를 살펴보면 아래 세 가지 시나리오에 대응하는 방법을 제안하고 있어요 … 422 Unprocessable Entity 재시도 된 요청 본문(payload)이 처음 요청과 다른데 같은 멱등키를 또 사용했을 때". 같은 회사의 API 문서 "인증 및 기타 헤더 설정" <https://docs.tosspayments.com/reference/using-api/idempotency-key>: "멱등키 헤더를 사용할 때 발생할 수 있는 에러는 두 가지가 있습니다 … HTTP 400 - INVALID_IDEMPOTENCY_KEY … HTTP 409 - IDEMPOTENT_REQUEST_PROCESSING". 422 를 그 회사 API 가 준다는 근거는 찾지 못했다 | 고침 |
| 2-summary.md:214~216 | 질문정답 | (없음) → "나머지 축 — 짧게"에 "**동시 요청(F)**" 항목 세 줄을 더함: UNIQUE 가 한쪽만 통과시키고 진 쪽은 "이미 적용됨" 응답 · 앱 안의 락(`synchronized`)은 인스턴스 하나 안에서만 통한다 · DB 의 제약이 최종 방어선 | 질문 4 가 "`synchronized` 가 방어가 아닌 이유"와 "최종 방어선이 DB 제약이어야 하는 이유"를 묻는데 정리 글에 `synchronized` 도, 서버 여러 대 이야기도 없었다. 질문 1 의 "대략 10개 구획"도 정리 글에는 F 가 빠져 아홉뿐이었다. 원본 체크리스트 F: "인스턴스 하나에서만 동작하는 `synchronized` 는 방어가 아닙니다" · "DB 제약이 최종 방어선" | 고침 |
| 2-summary.md:141 · 256 · 3-answer.md:144~148 | 사실 | Airbnb 의 "오직 master DB에서만" · 3단계(Pre-RPC / RPC / Post-RPC) · Orpheus | 원문(medium.com)이 403 으로 막혀 받지 못했다(요약 도구도 403). 원본 과제의 근거 모음과는 맞는다 | 확인하지 못함 |
| 2-summary.md:22~48 | 구조 | "한눈에 — 쉽게 말하면" 절이 "해결하는 문제"의 앞 그림(동시 차감 그림)과 풀이를 거의 그대로 되풀이한다. 용어 풀이도 본문의 인용 상자 · 끝의 "용어 풀이" 절 · 정답의 인용 상자에 세 번 나온다. "한눈에" 절을 "해결하는 문제"에 합치고 본문의 인용 상자를 처음 나오는 곳 하나로 줄이는 안 | 절을 합치면 절의 식별자가 바뀐다. 과제 이식 글의 공통 꼴이라 23 ~ 27 과 함께 정해야 한다 | 제안 |

그대로 둔 것: 정리 글 끝의 "관련 자료" · "myway 원본" 줄은 저장소 밖의 절대 경로를 적는다. 과제 이식 글 전체가 같은 꼴이라(이 영역의 22 ~ 27 과 다른 영역의 이식 글) 이 묶음에서 고치지 않았다 — 공개 저장소이니 한꺼번에 정할 일로 남긴다. "고아 승인"은 우아한형제들 글의 낱말이 아니라 이 글이 붙인 이름이다(따옴표는 글의 용어 표시로 읽힌다).

요약 도구로 본 것(원문이 curl 에 막힘): 우아한형제들 "결제는 계속된다" — "현재는 장애 등으로 발생한 결제실패 건들의 실시간 결제 상태를 조회하여 1시간 이내에 취소가 될 수 있도록 기능을 구성하여" · "실제로 돈이 출금되는 경우도 발생합니다". MySQL 8.0 Reference Manual "CHECK Constraints" — "Prior to MySQL 8.0.16, CREATE TABLE permits only the following limited version of table CHECK constraint syntax, which is parsed and ignored" · "As of MySQL 8.0.16, CREATE TABLE permits the core features of table and column CHECK constraints, for all storage engines".

대조해 맞은 것: 올리브영 "올영세일 선착순 쿠폰"("2025년 6월 올영세일" · "평균 미발급률 : 약 0.014% (10,000건당 약 1.4건 수준)" · "Redis GET/INCR 원자성(Atomicity) 부재" · "미발급/과발급 건은 모두 0건으로 해소되었지만, 기존 대비 약 21% 정도의 성능 저하" · "발급 수량 선차감(1번)과 이중 카운터 전략(3번)을 조합") · Stripe "Idempotent requests"("Retries with the same key return the saved response, including 500 errors" · "automatically removes keys after they’re at least 24 hours old" — 두 문장 모두 지금은 "For API v1"이 앞에 붙는다) · GoCardless "Idempotency keys"("HTTP/1.1 409 (Conflict)" · `"reason": "idempotent_creation_conflict"` · `"conflicting_resource_id"`) · AWS Builders' Library "Making retries safe with idempotent APIs"("deliver a semantically equivalent response") · Twilio(사고일 "July 18, 2013" · "redis-master dropped all balance data" · "putting it in read-only mode" · "With all account balances at zero and read-only … triggered the billing system to attempt a recharge" · "affected 1.4% of Twilio’s customers") · 토스 "은행 최초 코어뱅킹 MSA 전환기"("계좌 단위 현재 잔액 데이터에 대해서만 고유하게 Row Locking이 걸리도록" · "갱신하는 데이터에 대해서만 Lock을 획득해야 데드락과 시스템 성능 저하를 예방") · Mercari "デッドロックおじさん戦記"("idなどの絶対値でsortして、書き込み順を揃える") · 원본 체크리스트의 구획 열(A ~ J) · 변별점 표시(D · E · G) · 글이 "CHECKLIST 원문"으로 옮긴 문장 셋.

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 04 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK
- `python3 -m unittest discover -s scripts/sync/tests` — 35 OK
- `python3 scripts/notes/check_notes.py --all` — 869 PASS / 0 FAIL
- `python3 scripts/notes/gen_area_readme.py --check` — 생성 문서 전부 같음
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다. 질문의 수(9 · 10 · 9 · 9 · 14 — 22 는 그 아래 물음표 줄 39) · 정답의 수 · 번호 · 파일 목록이 `origin/main` 과 같다. 바뀐 파일은 19 의 `2-summary.md` 와 22 의 `2-summary.md` · `3-answer.md` 다. 질문의 글은 고치지 않았다.
- 묶음의 합: 사실 2 · 질문정답 2 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 4. 본 줄 수 2,096.

### 다음 묶음이 알아둘 것

- **과제 이식 글(22 ~ 27)은 회사 사례를 원본 과제의 근거 모음에서 옮겼다.** 옮기면서 따옴표 안의 문장이 원문과 달라지거나("없거나" → "읽거나") 원문보다 넓어진 곳("글이 소개한다" → "그 회사가 쓴다")이 나왔다. `27-case-refund` 의 정리 글과 정답에 같은 Twilio 문장 · 같은 토스페이먼츠 422 가 있다 — 같은 근거로 고친다.
- 과제 이식 글은 **체크리스트의 구획(A ~ J) 가운데 정리 글에 빠진 것**이 없는지 질문의 절 이름과 맞춰 본다(22 는 F 가 빠져 있었다).
- medium.com 과 dev.mysql.com · techblog.woowahan.com 은 `curl` 이 막힌다. 뒤의 둘은 요약 도구로 열렸고 medium 은 그것도 막혔다. Azure 아키텍처 센터는 `learn.microsoft.com` 의 HTML 을 그대로 받으면 된다(GitHub 의 원고 저장소는 열리지 않았다).
