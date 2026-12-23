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
