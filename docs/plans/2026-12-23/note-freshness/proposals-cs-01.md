# 글의 최신성 점검 — cs 첫 열 주제의 제안 목록 (proposals-cs-01)

글의 본문은 고치지 않았다. 아래 제안마다 "받는다 / 안 받는다"를 고르면, 받은 것만 따로 반영한다.

## 무엇을 어떻게 점검했나

- **기준일**: 2026-12-23. 모든 출처를 이날 직접 열었다(`curl` 로 원문을 받거나 GitHub 은 `gh api`). 요약 도구로만 본 출처는 없다 — 한 곳(Figma 의 현재 동작)은 1차 출처를 찾지 못해 "확인하지 못함"으로 두었다.
- **고른 법**: `cs/**/2-summary.md` 에서 때가 박힌 문장을 아래 무늬로 찾았다.
  `20[0-9]{2}(년|-[0-9]{2}(-[0-9]{2})?)? ?(기준|현재|확인 시)|현재 최신|최신 (릴리스|안정|정식)|아직 (RFC|초안|표준이 아니|정식|실험)|as of 20`
  처음 무늬(`최신 버전` 포함)는 "레코드의 최신 버전"(MVCC·쿼럼·LWW) 같은 뜻에 걸려 거짓 양성이 많아 `최신 버전` 을 뺐다. 걸린 주제를 `metadata.md` 의 「초안」 날짜가 오래된 순 · 같은 날이면 경로 차례로 세우고, 걸린 문장이 역사적 사실이나 옛 글의 서술을 옮긴 출처 메모뿐인 주제는 뺐다.
- **본 문장**: 열 주제의 `2-summary.md` 를 끝까지 읽고 시간이 지나면 틀릴 수 있는 문장(지금의 최신 판 · "아직 ~ 않다" · 기본값 · 한도 수치 · 제품의 상태)을 뽑았다. 도입 판 표기와 역사적 사실(사고 경과 · 옛 논문의 서술)은 뽑지 않았다.
- **결과**: 본 문장 **56**개 — 그대로 맞음 **40** · 낡음 **14** · 틀림 **0** · 확인하지 못함 **2**. 제안 **7**개(P-01 ~ P-07). 낡은 14개는 모두 IETF 초안의 판이 바뀌었거나(세 초안) 명세의 새 판이 나온 것(GraphQL)이다 — 기본값 · 한도 수치 · 제품 문서는 모두 맞았다.
- **출처 대조**(같은 날, 쓴 사람과 다른 작업자): 제안 일곱의 판 번호 · 날짜 · 매개변수 이름 · 절 번호와 주제마다 한 줄씩 고른 "그대로 맞음" 열 줄을 원문을 새로 받아 맞춰 보았다 — 모두 같았다. 빠졌던 `api-design/14` 의 126행(클라이언트 흐름도의 `r·t`)을 표와 P-03 에 더했다.
- **받아 둔 원문**: `/home/jun/.cache/claude-worktrees/deploy-study-note/review/nf-src/`(저장소 밖 — 아래 표의 "원문 파일"이 그 안의 이름).

### 고른 열 주제

| 차례 | 주제 | 초안 | 걸린 문장 수 | 넣음 · 뺌 |
|---|---|---|---|---|
| 1 | `cs/ops-patterns/06-idempotency-store` | 2026-09-14 | 1 | 넣음 |
| 2 | `cs/network/42-large-file-upload-patterns` | 2026-09-30 | 1 | 넣음 |
| 3 | `cs/network/45-adaptive-media-streaming` | 2026-09-30 | 1 | 넣음 |
| 4 | `cs/os/25-io-models` | 2026-09-30 | 2 | 넣음 |
| — | `cs/os/34-zero-copy-and-io-uring` | 2026-09-30 | 1 | 뺌 — 걸린 줄(328)은 2003년 글이 무엇이라 적었는지를 옮긴 출처 메모(역사적) |
| 5 | `cs/distributed/03-partial-failure-and-timeouts` | 2026-10-01 | 1 | 넣음 |
| 6 | `cs/distributed/04-physical-clocks-and-ntp` | 2026-10-01 | 1 | 넣음 |
| 7 | `cs/distributed/33-collaborative-editing-ot-and-sequence-crdt` | 2026-10-01 | 1 | 넣음 |
| — | `cs/software-design/56-design-incidents` | 2026-10-02 | 1 | 뺌 — 걸린 줄(197)은 2014년 계약 금액(역사적 사실) |
| 8 | `cs/testing/21-test-incidents` | 2026-10-03 | 1 | 넣음 |
| 9 | `cs/api-design/14-rate-limit-and-quota-contracts` | 2026-10-04 | 1 | 넣음 |
| 10 | `cs/api-design/17-graphql` | 2026-10-04 | 1 | 넣음 |

열 밖에 남은 후보(다음 묶음): `api-design/29-api-incidents`(10-04, 2) · `engineering-practice/09-dora-metrics` · `15-security-standards` · `16-operational-standards`(10-05) · `architecture/13-latency-numbers` · `data-engineering/09-data-contracts-and-schema-registry` · `14-lakehouse-table-formats`(10-07) · `ai-engineering/21-mcp-protocol` · `23-llm-observability-and-cost`(10-08). `ai-engineering/19-llm-evaluation`(10-08)은 "n=2000 기준"이라 거짓 양성이다.

## 제안 한눈에

| 번호 | 주제 | 한 줄 |
|---|---|---|
| P-01 | distributed/03 | Idempotency-Key 초안: "-07 · Expired" → -09(2026-11-21) · Active |
| P-02 | network/42 | Resumable Uploads 초안: "draft-12" → draft-16(2026-11-22) · WG Last Call |
| P-03 | api-design/14 | RateLimit 헤더의 매개변수 이름이 -12 에서 `r`→`a`, `t`→`w` 로 바뀜(그림 · 풀이 · 클라이언트 흐름도 · 질문 5 · 정답 5) |
| P-04 | api-design/14 | 초안 판 -11 → -12 와 바뀐 절 번호(5·6·8절, 4.1.2) · 질문 6 · 정답 5·6 |
| P-05 | api-design/14 | 서버 필터 예시 코드의 헤더 값을 -12 꼴로 |
| P-06 | api-design/14 | 핵심 문장 · 근거 목록의 "-11" |
| P-07 | api-design/17 | GraphQL 명세의 최신 릴리스: September 2025 → September 2026 |

## 주제마다

### 1. cs/ops-patterns/06-idempotency-store

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:104` | 스트라이프는 **409 Conflict**를 즉시 준다 | 그대로 맞음 | 같은 키의 동시 요청 충돌은 409 | <https://docs.stripe.com/api/errors> "409 Conflict The request conflicts with another request (perhaps due to using the same idempotent key)." (원문 파일 `stripe-errors.html`) | 2026-12-23 |
| `2-summary.md:117` | Stripe `Idempotency-Key` 헤더(TTL 24시간·409 Conflict) | 그대로 맞음 | API v1 에서 24시간 | <https://docs.stripe.com/api/idempotent_requests> "For API v1, Stripe automatically removes keys after they're at least 24 hours old." (`stripe-idempotent.html`) | 2026-12-23 |
| `2-summary.md:226` | 스트라이프의 TTL은 24시간 | 그대로 맞음 | 위와 같음(v1 한정 — 글의 뜻과 어긋나지 않는다) | 위와 같음 | 2026-12-23 |
| `2-summary.md:274` | IETF draft `draft-ietf-httpapi-idempotency-key-header`(초안 — 아직 RFC 아님) | 그대로 맞음 | -09, Active Internet-Draft, RFC 아님 | datatracker API `rev: 09`, `rfc: None` (`idem-draft-api.json`) | 2026-12-23 |

제안 없음.

### 2. cs/network/42-large-file-upload-patterns

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:69` · `:81` | Spring Boot 기본값: `max-file-size` 1MB, `max-request-size` 10MB, `file-size-threshold` 0B | 그대로 맞음 | 같음 | <https://docs.spring.io/spring-boot/appendix/application-properties/index.html> "spring.servlet.multipart.max-file-size Max file size. 1MB … max-request-size Max request size. 10MB" · "file-size-threshold … 0B" (`spring-boot-props.html`) | 2026-12-23 |
| `2-summary.md:71` | multer README가 메모리 바닥을 직접 경고 | 그대로 맞음 | 같음 | `gh api repos/expressjs/multer/readme` "**WARNING**: Uploading very large files, or relatively small files in large numbers very quickly, can cause your application to run out of memory when memory storage is used." (`multer-README.md`) | 2026-12-23 |
| `2-summary.md:77-79` | nginx `client_max_body_size` (1m) · `proxy_request_buffering` (on) · `client_body_timeout` (60s) | 그대로 맞음 | 같음 | nginx 문서 "Default: client_max_body_size 1m;" · "Default: proxy_request_buffering on;" · "Default: client_body_timeout 60s;" (`nginx-core.html` · `nginx-proxy.html`) | 2026-12-23 |
| `2-summary.md:80` | AWS ALB idle timeout (60s) | 그대로 맞음 | 같음 | ALB 문서 "By default, Elastic Load Balancing sets the idle timeout value for your load balancer to 60 seconds." (`alb-attributes.html`) | 2026-12-23 |
| `2-summary.md:87` | ALB 문서는 긴 작업은 idle timeout 안에 최소 1바이트를 보내라고 권한다 | 그대로 맞음 | 같음 | "send at least 1 byte of data before each idle timeout period elapses and increase the length of the idle timeout period as needed" | 2026-12-23 |
| `2-summary.md:136` | … 2026-07 기준 draft-12, 아직 RFC가 아니다(IETF datatracker). | **낡음** | 2026-11-22 에 draft-16. 2026-11-30 부터 WG Last Call. 헤더 넷과 104 는 그대로. RFC 아님 | datatracker 이력 "2026-11-30 16 Tommy Pauly IETF WG state changed to In WG Last Call from WG Document" · "2026-11-22 … New version available: draft-ietf-httpbis-resumable-upload-16.txt" (`resumable-upload-history.html`) · draft-16 본문에 `Upload-Offset` · `Upload-Complete` · `Upload-Length` · `Upload-Limit` · "12. Status Code 104 (Upload Resumption Supported)" (`resumable-upload-16.txt`) | 2026-12-23 |
| `2-summary.md:153-156` | S3 최대 객체 48.8 TiB · 파트 최대 10,000 · 5 MiB ~ 5 GiB · 100 MB 이상이면 멀티파트 | 그대로 맞음 | 같음 | <https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html> "Maximum object size 48.8 TiB Maximum number of parts per upload 10,000 … Part size 5 MiB to 5 GiB." · mpuoverview "best practice to use multipart upload for objects that are 100 MB or larger" (`s3-qfacts.html` · `s3-mpuoverview.html`) | 2026-12-23 |
| `2-summary.md:161-162` | 완료·중단 전까지 조각은 저장·과금 · `AbortIncompleteMultipartUpload` 권고 | 그대로 맞음 | 같음 | "Amazon S3 retains all the parts until you either complete or stop the upload. Throughout its lifetime, you are billed …" · "we recommend that you configure a lifecycle rule … AbortIncompleteMultipartUpload" | 2026-12-23 |
| `2-summary.md:180` | SigV4 + IAM 사용자 자격 증명으로 최대 7일 | 그대로 맞음 | 같음 | presigned URL 문서 "IAM user – Valid up to 7 days when you're using AWS Signature Version 4." (`s3-presigned.html`) | 2026-12-23 |
| `2-summary.md:209` | nginx `sendfile` 지시어(기본 `off`) | 그대로 맞음 | 같음 | "Default: sendfile off;" (`nginx-core.html`) | 2026-12-23 |
| `2-summary.md:393` | IETF draft-ietf-httpbis-resumable-upload(Resumable Uploads for HTTP, draft-12) | **낡음** | draft-16 | 위 `:136` 과 같음 | 2026-12-23 |

#### 고칠 제안

**P-01 은 아래 distributed/03 에 있다. 이 주제의 제안은 P-02.**

**P-02** — `cs/network/42-large-file-upload-patterns/2-summary.md`

- 136행 지금: `… 2026-07 기준 draft-12, 아직 RFC가 아니다(IETF datatracker).`
- 136행 안: `- IETF에서 tus를 바탕으로 한 "Resumable Uploads for HTTP"를 표준화하고 있다. \`Upload-Offset\`·\`Upload-Complete\`·\`Upload-Length\`·\`Upload-Limit\` 헤더와 \`104 (Upload Resumption Supported)\` 상태 코드를 쓴다. 2026-12-23 기준 draft-16(2026-11-22)이고 2026-11-30부터 작업반 최종 검토(WG Last Call) 중이다. 아직 RFC가 아니다(IETF datatracker).`
- 393행 안: `- IETF draft-ietf-httpbis-resumable-upload(Resumable Uploads for HTTP, draft-16) <https://datatracker.ietf.org/doc/draft-ietf-httpbis-resumable-upload/>`
- 함께 고칠 질문 · 정답: 없음(`1-question.md` · `3-answer.md` 는 tus 1.0 만 묻는다).

### 3. cs/network/45-adaptive-media-streaming

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:142` · `:291` | 저지연 HLS는 … `draft-pantos-hls-rfc8216bis`에 있다. 아직 RFC가 아니다. | 그대로 맞음 | 아직 RFC 아님. 다만 -22 가 RFC Editor 처리 중("Sent to the RFC Editor", 2026-12-15 "In Final Review") — 곧 RFC 번호가 붙을 수 있다 | datatracker 이력 "2026-12-15 22 (System) RPC status changed to In Final Review from In Progress (Second Edit)" (`hls-bis-history.html`) · API `rfc: None` (`hls-bis-api.json`) | 2026-12-23 |
| `2-summary.md:160` · `:258` | Shaka Player는 반감기 2초 · 5초 EWMA 두 개의 최솟값 | 그대로 맞음 | 같음 | `lib/abr/ewma_bandwidth_estimator.js`(main) `this.fast_ = new shaka.abr.Ewma(2);` · `this.slow_ = new shaka.abr.Ewma(5);` · `return Math.min(this.fast_.getEstimate(), this.slow_.getEstimate());` (`shaka-ewma_bandwidth_estimator.js`) | 2026-12-23 |
| `2-summary.md:164` | dash.js는 기본으로 `ThroughputRule` 과 `BolaRule` 을 함께 켜고 버퍼 수준에 따라 바꾼다 | 그대로 맞음 | 같음 | <https://dashif.org/dash.js/pages/usage/abr/settings.html> "Per default, dash.js combines a throughput based ABR rule ( throughputRule ) with a buffer based ABR rule ( bolaRule )." · "dash.js dynamically switches between those two rules based on the current buffer level" (`dashjs-abr-settings.html`) | 2026-12-23 |
| `2-summary.md:275` | CloudFront Origin Shield는 같은 객체 요청을 합쳐 원점 요청을 줄인다 | 그대로 맞음 | 같음 | "Requests for content that is not in Origin Shield's cache are consolidated with other requests for the same object" (`cloudfront-origin-shield.html`) | 2026-12-23 |

제안 없음. 다음 점검 때 142행을 먼저 본다(RFC 발행 가능성).

### 4. cs/os/25-io-models

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:34` · `:322` | 톰캣 기본 스레드 200개(`maxThreads`) | 그대로 맞음 | Tomcat 11.0 문서도 200 | <https://tomcat.apache.org/tomcat-11.0-doc/config/http.html> "If not specified, this attribute is set to 200." (`tomcat11-http.html`) | 2026-12-23 |
| `2-summary.md:132` | libuv 1.49부터 파일 작업용 io_uring(SQPOLL 링)이 기본 꺼짐 | 그대로 맞음 | 최신 1.53.0(2026-09-24)에서도 SQPOLL 링은 루프 플래그를 켠 때만 만든다 | `src/unix/linux.c`(v1.x) "By default, the SQPOLL is not created. Enable only if the loop is configured with UV_LOOP_USE_IO_URING_SQPOLL …" · ChangeLog 머리 "2026.09.24, Version 1.53.0 (Stable)" (`libuv-linux.c` · `libuv-ChangeLog`) | 2026-12-23 |
| `2-summary.md:137` | POSIX AIO는 glibc가 사용자 공간 스레드로 구현, 확장이 나쁘다 (aio(7)) | 그대로 맞음 | 같음 | aio(7) "The current Linux POSIX AIO implementation is provided in user space by glibc. … maintaining multiple threads to perform I/O operations is expensive and scales poorly." (`man-aio.7.html`) | 2026-12-23 |
| `2-summary.md:138` | 리눅스 native aio는 O_DIRECT에서만 제대로 비동기. 버퍼드 I/O는 동기처럼 동작 (Axboe 2019 기준) | 확인하지 못함 | — | io_submit(2) · io_uring(7) man 페이지에 이 서술이 없다. 지금 커널에서의 동작을 말하는 1차 출처를 찾지 못했다(글은 "2019 기준"이라 적어 두었다) | 2026-12-23 |

제안 없음.

### 5. cs/distributed/03-partial-failure-and-timeouts

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:72` | Stripe: 첫 요청의 상태 코드와 본문 저장 · 성공·실패와 무관 · 키 최대 255자 · 24시간 · 파라미터가 다르면 오류 · 실행 시작 뒤에만 저장, 동시 실행 충돌은 저장 안 함 | 그대로 맞음 | 같음(문서는 모두 "For API v1" 로 한정) | "Retries with the same key return the saved response, including 500 errors." · "Idempotency keys are up to 255 characters long." · "If incoming parameters fail validation, or the request conflicts with another request that's executing concurrently, we don't save the idempotent result" (`stripe-idempotent.html`) | 2026-12-23 |
| `2-summary.md:73` | 2026-10-01 기준 마지막 판은 -07이고 datatracker 상태는 "Expired"(2026-04 만료)다. RFC가 되지 않았다. | **낡음** | -08(2026-10-22) · -09(2026-11-21)가 나와 Active Internet-Draft(WG Document). RFC 아님 | datatracker 이력 "2026-11-21 09 Dmitrii Tishkin New version available: draft-ietf-httpapi-idempotency-key-header-09" · "2026-10-22 08 … -08" · "2026-04-18 07 (System) Document has expired" · 문서 쪽 "Document Type Active Internet-Draft ( httpapi WG ) … Last updated 2026-11-21" (`idem-draft-history.html` · `idem-draft-datatracker.html`) | 2026-12-23 |
| `2-summary.md:266` | Stripe는 24시간 이상 지난 키를 지울 수 있다고 명시한다 | 그대로 맞음 | 같음 | 위 `:72` 와 같음 | 2026-12-23 |
| `2-summary.md:294` | draft-ietf-httpapi-idempotency-key-header-07(Expired) | **낡음** | -09, Active | 위 `:73` 과 같음 | 2026-12-23 |

#### 고칠 제안

**P-01** — `cs/distributed/03-partial-failure-and-timeouts/2-summary.md`

- 73행 지금: `- HTTP 헤더 표준화는 IETF httpapi WG 초안 \`draft-ietf-httpapi-idempotency-key-header\`로 시도됐다. 2026-10-01 기준 마지막 판은 -07이고 datatracker 상태는 "Expired"(2026-04 만료)다. RFC가 되지 않았다.`
- 73행 안: `- HTTP 헤더 표준화는 IETF httpapi WG 초안 \`draft-ietf-httpapi-idempotency-key-header\`로 진행 중이다. -07이 2026-04에 만료된 뒤 -08(2026-10-22)·-09(2026-11-21)가 나와, 2026-12-23 기준 datatracker 상태는 "Active Internet-Draft"(WG Document)다. 아직 RFC가 아니다.`
- 294행 안: `  - IETF 초안 "The Idempotency-Key HTTP Header Field", draft-ietf-httpapi-idempotency-key-header-09(2026-11-21, Active) <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/>`
- 함께 고칠 질문 · 정답: 없음(질문 · 정답이 초안의 판을 묻지 않는다).
- 곁: 같은 초안을 적은 글이 열 밖에 셋 있다 — `api-design/05-idempotency-keys`(2 · 3) · `reliability/13-idempotency`(2). `ops-patterns/06` 의 274행("초안 — 아직 RFC 아님")은 판을 적지 않아 지금도 맞다.

### 6. cs/distributed/04-physical-clocks-and-ntp

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:111` | Google 권장 스미어: 정오부터 정오까지 24시간 선형, 약 11.6 ppm, NTP의 500 ppm 한도 안 | 그대로 맞음 | 같음 | <https://developers.google.com/time/smear> "a 24-hour linear smear from noon to noon UTC" · "The change for the smear is about 11.6 ppm. … well under NTP's 500 ppm maximum slew rate." (`google-smear.html`) | 2026-12-23 |
| `2-summary.md:112` | 1972년 이후 윤초는 27번, 마지막은 2016-12-31 (위키백과, 2026 기준) | 그대로 맞음 | 같음. 2026년 12월 말에도 윤초 없음 | IERS Bulletin C 72(2026-07-06) "NO leap second will be introduced at the end of December 2026." · "from 2017 January 1, 0h UTC, until further notice : UTC-TAI = -37 s"(10 s + 27) (`iers-bulletinc.dat`) · IANA `leap-seconds.list` 마지막 줄 "3692217600 37 # 1 Jan 2017" (`leap-seconds.list`) | 2026-12-23 |
| `2-summary.md:186` | `systemd-timesyncd`는 SNTP만 구현한다 | 그대로 맞음 | 같음 | freedesktop man(latest) "The systemd-timesyncd.service service implements SNTP only." (`man-systemd-timesyncd.html`) | 2026-12-23 |
| `2-summary.md:257` · `:286` | node_exporter `node_timex_offset_seconds` · `node_timex_sync_status` · `node_timex_maxerror_seconds` | 그대로 맞음 | 같음 | `collector/timex.go`(master) `"offset_seconds"` · `"maxerror_seconds"` · `"sync_status"` (`node_exporter-timex.go`) | 2026-12-23 |

제안 없음. (112행의 근거가 위키백과다 — 낡은 것은 아니나, 고칠 때가 오면 IERS Bulletin C 를 근거로 바꿀 수 있다.)

### 7. cs/distributed/33-collaborative-editing-ot-and-sequence-crdt

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:30` · `:173` | Figma: 같은 텍스트 값을 동시에 고치면 글자 단위로 합치지 않고 한쪽 값만 남는다(블로그 2019-10-16 기준) | 확인하지 못함 | 2019 글은 지금도 같은 문장을 싣는다. 지금의 Figma 동작을 적은 1차 출처는 찾지 못했다 | 2019 글 "This is why simultaneous editing of the same text value doesn't work in Figma. … the end result will be either AB or BC but never ABC." (`figma-multiplayer-2019.html`). figma.com 검색에서 더 새 공식 글은 나오지 않았다 | 2026-12-23 |
| `2-summary.md:76` | GC를 켜면(기본) 지운 글자의 내용은 버리고 구조체는 남긴다 | 그대로 맞음 | 같음(yjs 최신 v13.6.33) | Yjs README "Whether garbage collection is enabled on this doc instance. Set `doc.gc = false` in order to disable gc" · "can't garbage collect deleted structs (tombstones) while ensuring a unique …" (`yjs-README.md`) | 2026-12-23 |
| `2-summary.md:160` | Yjs는 최근 위치 80개를 캐시한다(INTERNALS.md) | 그대로 맞음 | 같음 | INTERNALS.md "Yjs stores a cache of the 80 most recently looked up …" (`yjs-INTERNALS.md`) | 2026-12-23 |
| `2-summary.md:199` · `:253` | y-protocols awareness는 30초 동안 갱신이 없으면 로컬에서 지운다 | 그대로 맞음 | 같음 | y-protocols README "… not been refreshed for 30 seconds is dropped locally." (`y-protocols-README.md`) | 2026-12-23 |

제안 없음.

### 8. cs/testing/21-test-incidents

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:38` | `https://support.apple.com/kb/HT205762`(2026-10-03 현재 `https://support.apple.com/en-us/101445`로 넘어감) | 그대로 맞음 | 같은 곳으로 넘어간다 | `curl -L` 의 마지막 주소 `https://support.apple.com/en-us/101445`(200) | 2026-12-23 |
| `2-summary.md:51` | NVD 점수(2026-10-03 조회): CVSS v3.1 7.4(HIGH), v2 5.8(MEDIUM) | 그대로 맞음 | 같음(NVD 마지막 수정 2026-06-17) | NVD API 2.0 `cvssMetricV31 … 7.4 HIGH` · `cvssMetricV2 … 5.8 MEDIUM` (`nvd-CVE-2014-1266.json`) | 2026-12-23 |

제안 없음.

### 9. cs/api-design/14-rate-limit-and-quota-contracts

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:30` | GitHub 인증 없음 시간당 60 · 인증 5,000. Stripe 라이브 초당 100 · 엔드포인트 25 · 읽기 거래당 평균 500, 30일 | 그대로 맞음 | 같음 | GitHub "The primary rate limit for unauthenticated requests is 60 requests per hour." · "personal rate limit of 5,000 requests per hour" (`github-rest-rate-limits.html`) · Stripe "Live mode : 100 requests per second Sandbox : 25 requests per second Individual API endpoints (unless otherwise noted) 25 requests per second" · "must not exceed an average of 500 per transaction. For example, if you process 100 transactions in 30 days …" (`stripe-rate-limits.html`) | 2026-12-23 |
| `2-summary.md:70` | nginx `limit_req_status` 기본 503 | 그대로 맞음 | 같음 | "Default: limit_req_status 503;" (`nginx-limit_req.html`) | 2026-12-23 |
| `2-summary.md:72` | GitHub: 403 또는 429 · 1차는 reset까지 · 2차는 retry-after → reset → 최소 1분 · 지수 · 차단 경고 | 그대로 맞음 | 같음 | "you will receive a 403 or 429 response" · "Otherwise, wait for at least one minute before retrying." · "Continuing to make requests while you are rate limited may result in the banning of your integration." | 2026-12-23 |
| `2-summary.md:73` | `Stripe-Rate-Limited-Reason`(`global-rate` … `resource-specific`) · 헤더 없는 429는 `lock_timeout` 일 수 있다 | 그대로 맞음 | 같음 | "Possible values for this header are: … global-rate … endpoint-rate … global-concurrency … endpoint-concurrency … resource-specific" · "errors with HTTP status 429 , code lock _ timeout" | 2026-12-23 |
| `2-summary.md:78-83` | `RateLimit: "burst";r=50;t=30` · 풀이 `r = remaining` · `t = 유효 창` | **낡음** | -12 에서 남은 양은 `a`, 유효 창은 `w`. 요청 비용 `c` 와 새 필드 `RateLimit-Partition` 이 더해졌다 | -12 §3 "RateLimit: default;a=50;w=30" · §3.1 "a: This REQUIRED parameter value conveys the available quota" · "w: This OPTIONAL parameter value conveys the effective window" · "c: … the cost of the corresponding request" · §4 "RateLimit-Partition Field". -11 §4.1.1 은 "The "r" parameter", §4.1.2 는 "The "t" parameter" (`ratelimit-headers-12.txt` · `ratelimit-headers-11.txt`) | 2026-12-23 |
| `2-summary.md:85` | `draft-ietf-httpapi-ratelimit-headers-11`(2026-05-23 게시, 2026-11-24 만료, 초안) 기준 | **낡음** | -12(2026-11-20 게시, 2027-05-24 만료). RFC 아님 | 이력 "2026-11-20 12 Darrel Miller New version available: draft-ietf-httpapi-ratelimit-headers-12.txt" (`ratelimit-headers-history.html`) · API `rev: 12`, `expires: 2027-05-24` (`ratelimit-headers-api.json`) | 2026-12-23 |
| `2-summary.md:88-91` | 클라이언트 쪽 규칙(초안 7절) · 서버 쪽 규칙(6절) · 문제 유형(5절) · 보안(8절) | **낡음**(규칙 내용은 맞고 절 번호가 바뀜) | -12 에서 클라이언트 7절(그대로) · 서버 5절 · 문제 유형 8절 · 보안 9절. 7절의 세 규칙(MUST NOT 가정 · 틀린 헤더 무시 · `Retry-After` 우선)과 문제 유형 셋 · `violated-policies` 는 그대로 | -12 목차 "5. Server Behavior" · "7. Client Behavior" · "8. Problem Types" · "9. Security Considerations". 7절 "A client receiving RateLimit header fields MUST NOT assume that future responses will contain the same RateLimit header fields" · "Malformed RateLimit header fields MUST be ignored." · "the Retry-After field MUST take precedence" | 2026-12-23 |
| `2-summary.md:106` | 초안의 `t`는 남은 초 … (4.1.2) | **낡음** | 이름이 `w`, 절은 3.1.2. 까닭(시계 동기화에 기대지 않음 · thundering herd)은 그대로 | -12 §3.1.2 "The "w" parameter indicates effective window … it does not rely on clock synchronization … it mitigates the risk related to thundering herd" | 2026-12-23 |
| `2-summary.md:126` | 클라이언트 흐름도 `├─ 2xx: RateLimit의 r·t를 보고 속도를 미리 줄인다(선택)` | **낡음** | -12 의 이름은 `a` · `w` | 위 `:78-83` 과 같음 | 2026-12-23 |
| `2-summary.md:133` | Stripe 문서는 … 클라이언트 쪽 토큰 버킷을 권한다 | 그대로 맞음 | 같음 | "A common technique for controlling API usage is to implement a client-side token bucket rate-limiting algorithm." | 2026-12-23 |
| `2-summary.md:205-206` | 예시 코드 주석 `"per-key";r=37;t=21` | **낡음** | -12 꼴은 `a=37;w=21` | 위 `:78-83` 과 같음 | 2026-12-23 |
| `2-summary.md:298` | `RateLimit` 헤더는 2026-10 현재 IETF 초안(-11)이다 | **낡음** | -12 | 위 `:85` 와 같음 | 2026-12-23 |
| `2-summary.md:315` | IETF draft-ietf-httpapi-ratelimit-headers-11 (2026-05-23, 초안, 2026-11-24 만료) | **낡음** | -12(2026-11-20, 2027-05-24 만료) | 위 `:85` 와 같음 | 2026-12-23 |

#### 고칠 제안

**P-03** — 매개변수 이름(`r`→`a`, `t`→`w`)

- `2-summary.md` 78-83행(그림) 안:

  ```text
    RateLimit-Policy: "burst";q=100;w=60,"daily";q=1000;w=86400     ← 정책: 60초에 100, 하루 1000
    RateLimit: "burst";a=50;w=30                                     ← 지금: 50 남음, 30초 안에

    RateLimit-Policy의 q = quota(할당량)   w = window(창, 초)
    RateLimit의        a = available(남은 양)   w = 유효 창(초)   c = 이 요청의 비용
    pk = partition key(어느 몫인가)
  ```

  (같은 `w` 가 두 필드에서 뜻이 조금 다르다 — 정책의 창 / 지금 남은 양을 쓸 초. -12 §2.1.3 · §3.1.2.)
- 87행 `- \`RateLimit\`: 지금 남은 양(\`r\`)과 그 양을 써야 하는 초(\`t\`).` → `- \`RateLimit\`: 지금 남은 양(\`a\`)과 그 양을 써야 하는 초(\`w\`). 요청 비용 \`c\`는 선택이다.`
- 88행 "양수 `r`이" → "양수 `a`가".
- 126행(클라이언트 흐름도) "RateLimit의 r·t를 보고" → "RateLimit의 a·w를 보고".
- 함께 고칠 질문: `1-question.md:9`(질문 5)의 `RateLimit: "burst";r=50;t=30` → `RateLimit: "burst";a=50;w=30`.
- 함께 고칠 정답: `3-answer.md:38` → `- \`RateLimit: "burst";a=50;w=30\` = burst 정책에서 지금 50 남았고, 30초 안에 그 이상 쓰지 말라.` · `3-answer.md:40` "양수 `r`이면" → "양수 `a`면".
- 고치지 않는 것: 실험 코드(148-149행)와 실험 출력(165행)의 `r=` · `t=` 는 -11 꼴로 돌린 **기록**이다. 바꾸지 않고, 실험 설명(138행)의 "초안 형식 `RateLimit` 헤더"를 "초안(-11) 형식 `RateLimit` 헤더"로 덧붙일지만 고른다(실험한 2026-10-04 에는 -11 이 지금 판이었다 — -11 게시 2026-05-23, -12 게시 2026-11-20).

**P-04** — 판(-11 → -12)과 절 번호

- 85행 안: `- IETF \`draft-ietf-httpapi-ratelimit-headers-12\`(2026-11-20 게시, 2027-05-24 만료, **초안**) 기준. RFC가 아니다. -11에서 -12로 오며 매개변수 이름이 바뀌었다(\`r\`→\`a\`, \`t\`→\`w\`). 판이 바뀌면 이름·문법이 바뀔 수 있다.`
- 88행 "(초안 7절)" 그대로. 89행 "(6절)" → "(5절)". 90행 "(5절)" → "(8절)". 91행 "(8절)" → "(9절)".
- 106행 안: `- \`x-ratelimit-reset\`은 **시각**(유닉스 초)이고, 초안의 \`w\`는 **남은 초**다. 초안은 시계 동기화에 기대지 않고 많은 클라이언트가 같은 시각에 몰리는 것을 줄이려고 초를 택했다고 설명한다(3.1.2).`
- 함께 고칠 질문: `1-question.md:10`(질문 6) "초안의 `t`" → "초안의 `w`(유효 창)".
- 함께 고칠 정답: `3-answer.md:39` → `- 정의 문서: IETF \`draft-ietf-httpapi-ratelimit-headers-12\`(2026-11, 초안). RFC가 아니다.` · `3-answer.md:46` "초안 `t`" → "초안 `w`" · `3-answer.md:47` "(4.1.2)" → "(3.1.2)".

**P-05** — 예시 코드(205-206행)

- 안: `res.setHeader("RateLimit-Policy", d.policyHeader());          // 예: "per-key";q=100;w=60` 은 그대로, 206행 주석 `// 예: "per-key";r=37;t=21` → `// 예: "per-key";a=37;w=21`.

**P-06** — 핵심 문장 · 근거 목록

- 298행 안: `- \`RateLimit\` 헤더는 2026-12 현재 IETF 초안(-12)이다. 쓰면 판 번호를 적고, 클라이언트는 남은 양을 보장으로 읽지 않는다.`
- 315행 안: `  - IETF draft-ietf-httpapi-ratelimit-headers-12 (2026-11-20, 초안, 2027-05-24 만료) <https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/>`
- 곁: 같은 초안을 `reliability/11-rate-limiter`(2 · 3)도 적는다 — 열 밖이라 이번에 보지 않았다.

### 10. cs/api-design/17-graphql

| 경로:줄 | 글의 문장 | 판정 | 지금의 사실 | 출처 · 원문 대목 | 확인한 날 |
|---|---|---|---|---|---|
| `2-summary.md:17` | 명세는 spec.graphql.org(최신 릴리스 September 2025판) | **낡음** | 최신 릴리스는 September 2026판(2026-11-12) | <https://spec.graphql.org/> "Latest Release September 2026 Thu, Nov 12, 2026 Release Notes September 2025 Wed, Sep 3, 2025" (`graphql-spec-index.html`) | 2026-12-23 |
| `2-summary.md:137` | graphql-js 16.14 기준 일반 깊이 제한 규칙은 내장돼 있지 않다. `specifiedRules`에는 `MaxIntrospectionDepthRule`만 | 그대로 맞음 | 16.15.0 · 17.1.0(최신, 2026-11-04)에서도 같다. 16.15 부터는 `recommendedRules` 로 묶여 `specifiedRules` 에 펼쳐 넣는다 | `src/validation/specifiedRules.ts`(v16.15.0) "export const recommendedRules = Object.freeze([MaxIntrospectionDepthRule]);" · "...recommendedRules," / v17.1.0 같은 꼴 (`graphql-js-v16.15.0-specifiedRules.ts` · `graphql-js-v17.1.0-specifiedRules.ts`) | 2026-12-23 |
| `2-summary.md:252` | graphql-js 16에는 일반 깊이 제한 규칙이 내장돼 있지 않다 | 그대로 맞음 | 위와 같음 | 위와 같음 | 2026-12-23 |
| `2-summary.md:158` | 파싱 실패 400, 검증 실패 422(SHOULD) · `data` 가 null 이 아니면 2xx(MUST) | 그대로 맞음 | 같음 | GraphQL over HTTP draft "If the GraphQL result contains the data entry and it is not null , then the server MUST reply with a 2xx status code." · "a status code of 422 (Unprocessable Content)" (`graphql-over-http-draft.html`) | 2026-12-23 |
| `2-summary.md:159` | `data` 와 `errors` 가 함께 있으면 294(SHOULD) · IANA 미등록 · 예시 절은 아직 200 | 그대로 맞음 | 같음 | "If the GraphQL result contains both the data entry (even if it is null ) and the errors entry, then the server SHOULD reply with a 294 status code." · "although it is not yet registered with IANA" · "the server SHOULD respond with a status code of 200 OK . This is the case even if a GraphQL execution error is raised" | 2026-12-23 |
| `2-summary.md:266` | GraphQL 명세 September 2025판(최신), October 2021판 7장 … | **낡음** | 최신은 September 2026판. 오류 형식 규칙(`message` 필수, `locations` should)은 September 2026판에도 그대로 | 위 `:17` 과 같음 · September 2026판 "Every error must contain an entry with the key "message" … it should contain an entry with the key "locations"" (`graphql-spec-September2026.html`) | 2026-12-23 |

#### 고칠 제안

**P-07** — `cs/api-design/17-graphql/2-summary.md`

- 17행: "(최신 릴리스 September 2025판)" → "(최신 릴리스 September 2026판, 2026-11-12)".
- 266행 안: `  - GraphQL 명세 September 2026판(최신, 2026-11-12), October 2021판 7장 Response(7.1.2 Errors: \`message\` 필수, 필드 오류면 \`path\` must, \`locations\` should, \`extensions\` 선택) <https://spec.graphql.org/>`
- 함께 고칠 질문 · 정답: 없음(`1-question.md` · `3-answer.md` 에 명세 판이 나오지 않는다).
- 덧붙일지 고를 것(제안 아님): 151-152행은 October 2021판 절 번호로 적혀 있어 그대로 맞다. September 2026판의 절 이름("Error Result Format")으로 옮길지는 따로 정한다.

## 확인하지 못한 것

- `cs/os/25-io-models/2-summary.md:138` — native aio 의 버퍼드 I/O 동작: 지금 커널을 말하는 1차 출처(man · 커널 문서)를 찾지 못함.
- `cs/distributed/33-collaborative-editing-ot-and-sequence-crdt/2-summary.md:30` · `:173` — Figma 의 지금 텍스트 동시 편집 동작: 2019 글 밖의 1차 출처를 찾지 못함.

## 다음 묶음을 고를 때

- 낡은 14개가 모두 **IETF 초안의 판**과 **명세의 새 판**에서 나왔다. 다음 묶음은 "draft-…-NN" · "판" · "최신 릴리스"를 적은 글을 앞에 두면 낡은 것을 더 많이 만난다. 같은 초안을 적은 열 밖 글: `api-design/05-idempotency-keys` · `reliability/13-idempotency`(Idempotency-Key 초안) · `reliability/11-rate-limiter`(RateLimit 초안).
- 기본값 · 한도 수치(nginx · Spring Boot · S3 · ALB · Tomcat · Stripe · GitHub)는 전부 맞았다 — 2026-10 의 글에서 두 달 사이에는 잘 안 바뀐다.
- `network/45` 의 `draft-pantos-hls-rfc8216bis` 는 RFC Editor 의 마지막 단계(In Final Review)에 있다. RFC 번호가 붙으면 142 · 291 · 340행이 낡는다.
