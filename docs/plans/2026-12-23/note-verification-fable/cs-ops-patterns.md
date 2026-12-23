# cs/ops-patterns — 학습 글 검증 기록

- 무엇을: `cs/ops-patterns/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 본다.
- 어떻게: 의심되는 사실은 1차 출처(공식 문서 · RFC · 공식 저장소의 소스)를 직접 받아 글자 그대로 대조하고, 수치는 작은 스크립트(Node)로 다시 센다. 원본 과제의 주석 · 테스트를 옮긴 풀이는 그 코드와 맞대어 읽는다. 글을 고칠 때는 원본 과제의 테스트를 다시 돌리지 않았다(묶음 03 의 다섯 주제만 고친 뒤 JDK 21 로 돌렸다 — 그 절에 적음) — 테스트가 단언하는 수와 글의 수가 맞는지 읽어서 대조하고, 단순한 모형은 스크립트로 옮겨 다시 계산했다.
- 지킨 것: 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름은 그대로다. 질문의 글은 한 곳(02 의 12번 — 사실이 틀림)만 고쳤다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

## 묶음 01 (2026-12-23)

기준 `origin/main` a6b11ef7. 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 다섯 주제 모두 제목 줄의 diff 가 비어 있고, 질문 · 정답의 번호와 수 · 파일 목록이 `origin/main` 과 같다.

### 01-retry-backoff

본 것: `2-summary.md` 323줄 · `1-question.md` 185줄 · `3-answer.md` 453줄 = 961줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:178, 3-answer.md:375 | 사실 | 재시도 예산을 쓰는 실무 예 "Hystrix, 구글 SRE 책, gRPC retry throttling" → "Finagle 의 `RetryBudget`, 구글 SRE 책의 클라이언트별 재시도 예산(재시도 비율 10% 미만), gRPC retry throttling" | Hystrix 위키의 How it Works · Configuration 에는 재시도 예산이 없다 — "retry" 는 감싼 클라이언트 라이브러리나 네트워크 타임아웃 뒤의 재시도를 말하는 대목에만 나온다(<https://github.com/Netflix/Hystrix/wiki/How-it-Works>, <https://github.com/Netflix/Hystrix/wiki/Configuration>). Finagle `RetryBudget.scala`: "Represents a budget for retrying requests. A retry budget is useful for attenuating the amplifying effects of many clients within a process retrying requests multiple times." · "if `0.1` is used, then for every 10 calls to `deposit()`, 1 retry will be allowed"(<https://github.com/twitter/finagle/blob/develop/finagle-core/src/main/scala/com/twitter/finagle/service/RetryBudget.scala>). SRE 책 21장: "we implement a per-client retry budget. Each client keeps track of the ratio of requests that correspond to retries. A request will only be retried as long as this ratio is below 10%."(<https://sre.google/sre-book/handling-overload/>). gRPC A6: "Every failed RPC will decrement the `token_count` by 1. Every successful RPC will increment the `token_count` by `tokenRatio`."(<https://github.com/grpc/proposal/blob/master/A6-client-retries.md>). 정리 글의 다른 절은 이미 Finagle 을 들고 있었다 | 고침 |
| 2-summary.md:290 | 사실 | 근거 줄 "SRE 책 22장(재시도 예산·지터)" → "21장 Handling Overload(클라이언트별 재시도 예산 — 재시도 비율 10% 미만) · 22장 Addressing Cascading Failures(프로세스 단위 재시도 예산 · 무작위를 섞은 지수 백오프)" | 이 글이 쓰는 "전체 대비 10%" 는 21장의 문장이다(위 인용). 22장은 "Consider having a server-wide retry budget. For example, only allow 60 retries per minute in a process" · "Always use randomized exponential backoff when scheduling retries."(<https://sre.google/sre-book/addressing-cascading-failures/>) | 고침 |
| 3-answer.md:367 | 사실 | `tokens += 0.1` 을 100번 한 값 "9.999999999999998" → "9.99999999999998" | 스크립트로 100번 더하면 `9.99999999999998` 이다(9 가 하나 적다). 그 값에서 1 씩 빼면 9번만 통과한다 — "10번이 9번이 된다" 는 풀이는 맞다 | 고침 |
| 2-summary.md:137 | 질문정답 | 멈추는 이유 4 "다음 대기가 남은 시간보다 길면" → "길거나 같으면" | 정답 4번과 그 코드가 `deadlineMillis - ticker.nowMillis() <= delay` 이고, 질문의 TODO 주석도 "남은 시간이 그 대기보다 짧거나 같으면 포기한다" 이다 | 고침 |
| 2-summary.md:105 · 107 | 질문정답 | Fixed 줄에 "그런데도 먼저 만드는 까닭" 한 문장, Exponential 줄에 "선형이 아니라 2배씩 늘리는 까닭" 한 문장을 더함 | 질문 1 의 넷째 · 질문 2 의 첫째 물음의 답이 정답에만 있고 정리 글에 없었다. 더한 문장은 정답의 문장 그대로다 | 고침 |
| 2-summary.md:149 | 이해 | "'데드라인 없음'은 `NO_DEADLINE = Long.MAX_VALUE` 센티널을 만나면 검사 자체를 건너뛴다." → "'데드라인 없음'은 `NO_DEADLINE = Long.MAX_VALUE` 센티널로 나타내고, 이 값을 만나면 검사 자체를 건너뛴다." | 주어와 서술어가 맞지 않았다 | 고침 |
| 2-summary.md:267 | 문장 | "오버플로가 정확히 막으려던 것(폭풍)을 만든다" → "백오프가 막으려던 바로 그것(폭풍)을 오버플로가 만든다" | 앞 문장은 막으려던 주체가 오버플로로 읽힌다 | 고침 |
| 2-summary.md:291 · 294–298, 3-answer.md:453 | 구조 | "myway 원본" · "관련 자료" · "실행 환경" 의 저장소 밖 절대 경로를 과제 이름과 상대 경로만 남기는 안 | 공개 저장소의 글에 개인 PC 의 경로가 실려 있다. 이 묶음의 다섯 주제가 모두 같은 꼴이다 | 제안 |
| 2-summary.md:22–23 · 36–37 · 144–145 · 270–271 | 구조 | 용어 카드의 둘째 줄이 예가 아닌데 "예:" 로 시작한다("예: 공짜가 아니다 — 지연과 부하를 산다") → "예:" 를 떼거나 진짜 예로 바꾸는 안 | 용어 풀이의 둘째 문장을 카드로 옮기며 "예:" 를 붙인 꼴로 보인다. 이 영역의 다른 주제에도 같은 꼴이 있어 한 주제만 고치지 않았다 | 제안 |
| 3-answer.md:424–444 | — | 「실사용 사례」 절의 llm 래퍼 코드(`_disabled_until` · 30초) | 다른 저장소의 코드라 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): AWS Architecture Blog "Exponential Backoff And Jitter"(Marc Brooker, 2015-03-04 — Full Jitter · Equal Jitter 의 뜻: "it prevents very short sleeps, always keeping some of the slow down from the backoff") · `System.nanoTime` 의 원점("some fixed but arbitrary origin time (perhaps in the future, so values may be negative)") · 100 << 9 = 51,200ms, 100 << 19 ≈ 14.6시간 · 원본 과제의 `Ticker.sleep`(0 이하면 바로 돌아옴) · `RetryStormTest` 의 단언(고정 · 지수 1000, FULL 200 미만, EQUAL 500 미만이고 FULL 보다 큼, FULL 의 총합이 순수 백오프보다 작음) · 테스트 수 61 / 41.
- 갈래별 수: 사실 3 · 질문정답 3(더한 문장 둘은 한 줄에 적음) · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 2 · 확인하지 못함 1.

### 02-circuit-breaker

본 것: `2-summary.md` 300줄 · `1-question.md` 211줄 · `3-answer.md` 497줄 = 1,008줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:222 · 227–228 | 사실 | 측정 표의 열 이름 "타임아웃에 붙들린 시간"(1,100,000ms · 129,000ms) → "1000건을 다 처리하는 데 걸린 시간", 그 아래에 "걸린 시간에는 도착 간격 100,000ms 가 들어 있다 — 타임아웃에 붙들린 시간만 떼면 1,000,000ms → 29,000ms" 를 더함 | 원본 과제의 `CircuitBreakerReliefTest` 는 이 수를 `elapsedMillis`("1000건을 처리하는 데 걸린 시각")로 재고, 요청마다 도착 간격 100ms 를 먼저 감는다. 단언의 글도 "타임아웃에 붙들린 시간이 1,000,000ms 에서 29,000ms 로 준다" 이다. 다시 계산: 1000 × (100 + 1000) = 1,100,000 · 1000 × 100 + 29 × 1000 = 129,000 | 고침 |
| 2-summary.md:248–249, 3-answer.md:429 | 사실 | "브레이커 안쪽에 재시도를 두면 시도 하나하나가 창에 들어가" → "재시도가 브레이커를 감싸면(재시도 바깥·브레이커 안쪽 — 시도마다 브레이커를 통과한다) …", 거꾸로일 때의 한 문장을 더함 | 원본 과제의 `ResilienceStrategy` 주석: "브레이커 바깥, 재시도 안쪽: 재시도 3번을 한 번의 결과로 회로에 보고한다 / 재시도 바깥, 브레이커 안쪽: 재시도가 회로의 거절까지 재시도한다". 측정 코드도 시도마다 `cb.execute(...)` 를 부른다(재시도가 바깥). 같은 정리 글이 "브레이커 안쪽에 짧은 타임아웃" 처럼 "안쪽 = 감싸인 쪽" 으로 쓰므로, 앞 문장대로면 창에는 요청마다 결과 하나만 들어간다 | 고침 |
| 1-question.md:188 | 질문정답 | 질문 12 의 첫 물음 "브레이커 안쪽에 재시도를 두면 회로가 왜 세 배 빨리 열리는가?" → "재시도가 브레이커를 감싸면(시도마다 브레이커를 통과하면) 회로가 왜 세 배 빨리 열리는가?" | 위 줄과 같은 근거 — 물음의 전제가 거꾸로였다. 번호와 수는 그대로다 | 고침 |
| 3-answer.md:210 | 이해 | "그것을 우회하면 회로가 영영 안 열린다(HALF_OPEN으로 못 간다)" → "회로가 영영 OPEN에서 벗어나지 못한다(HALF_OPEN으로 못 간다)" | 이 글에서 "열린다" 는 OPEN 이 된다는 뜻이다 — 바로 앞 문장이 "계속 OPEN으로 보인다" 라서 서로 반대로 읽혔다 | 고침 |
| 1-question.md:202 | 구조 | 질문 16 "정하는 네 가지의 순서는 무엇이고, 왜 숫자가 마지막인가" — 정답과 정리 글에서 숫자는 셋째이고 넷째는 겹치는 순서다 → "왜 숫자가 술어와 창보다 뒤인가" 로 바꾸는 안 | 답은 정리 글로 풀 수 있어 질문의 글은 고치지 않았다 | 제안 |
| 2-summary.md:266 · 269–273, 3-answer.md:497 | 구조 | 저장소 밖 절대 경로(01 과 같은 안) | 01 과 같음 | 제안 |
| 2-summary.md:265 | — | Nygard 『Release It!』 2판 5장 "Stability Patterns" 의 장 번호 | 책 본문을 열지 못했다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 29건 = 10 + 19 · 전이 39회(테스트의 단언) · 테스트 수 71 / 58 · 변종 24 가운데 2 · Resilience4j 의 `COUNT_BASED` / `TIME_BASED` · `slowCallRateThreshold` / `slowCallDurationThreshold`(공식 저장소 `CircuitBreakerConfig.java`) · Hystrix README "is currently in maintenance mode" · Envoy 문서(circuit breaking 은 연결 · 요청 수의 상한, outlier detection 은 "removing them from the healthy load balancing set") · Fowler "CircuitBreaker" 의 날짜(6 March 2014) · `-1/1000` 과 `0/1000` 이 둘 다 0.
- 갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 03-bulkhead

본 것: `2-summary.md` 286줄 · `1-question.md` 161줄 · `3-answer.md` 405줄 = 852줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:51–52 | 사실 | "Semaphore에 0을 주면 안 기다리지만, 음수를 주면 구현에 따라 동작이 달라진다" → "계약을 이 클래스의 경계에서 직접 지키기 위해서다. `java.util.concurrent.Semaphore` 의 시간 제한 `tryAcquire` 도 0 이하면 기다리지 않는다고 문서에 적혀 있지만, 그 동작에 기대면 안쪽 구현을 바꾸는 순간 계약이 함께 흔들린다" | JDK 21 `Semaphore.tryAcquire(long, TimeUnit)` Javadoc: "If the time is less than or equal to zero, the method will not wait at all."(<https://github.com/openjdk/jdk21u/blob/master/src/java.base/share/classes/java/util/concurrent/Semaphore.java>) — 음수의 동작은 정해져 있다. 원본 과제의 주석("음수를 주면 구현에 따라 동작이 갈린다")을 옮긴 문장이었다 | 고침 |
| 3-answer.md:40 | 이해 | "'추천이 물면 결제가 죽는다'는 마지막 줄의 사고가 실감되고" → "'추천이 20칸을 다 물면 결제가 죽는다'는 사고가 실감되고" | "마지막 줄" 이 가리키는 것(원본 과제의 주석 속 표의 마지막 줄)이 이 글에는 없다 | 고침 |
| 2-summary.md:6 | 문장 | "'먼저 느려진 쪽'이 이긴다" → "'먼저 느려진 쪽'이 풀을 차지한다" | 직역한 은유를 풀어 씀(낱말 표의 "이긴다") | 고침 |
| 2-summary.md:255 · 258–261, 3-answer.md:405 | 구조 | 저장소 밖 절대 경로(01 과 같은 안) | 01 과 같음 | 제안 |
| 2-summary.md:254 | — | Nygard 『Release It!』 2판 5장의 Bulkheads | 책 본문을 열지 못했다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): `Semaphore.release` — "There is no requirement that a thread that releases a permit must have acquired that permit" · 표의 0/20 · 10/10 · 6/14 와 측정 3 의 16(원본 과제의 `IsolationTest`) · 테스트 수 82 / 73 · 계약 테스트 71 · 쿠버네티스 문서("`cpu` limits are enforced by CPU throttling", "`memory` limits are enforced by the kernel with out of memory (OOM) kills") · Resilience4j 의 `SemaphoreBulkhead` · `ThreadPoolBulkhead`(공식 저장소에 두 파일이 있다).
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 04-rate-limiter

본 것: `2-summary.md` 313줄 · `1-question.md` 272줄 · `3-answer.md` 600줄 = 1,185줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:316–317 · 386 | 사실 | 하루 쉰 버킷에서 "`elapsed * refillPerSecond` 가 long 범위를 넘어 음수가 된다" → "넘으면 음수가 된다. 하루(86,400,000ms)를 쉰 버킷이라면 충전 속도가 초당 약 1,067억 개를 넘을 때다 — 흔한 속도에서는 안 넘지만, 쉰 시간에는 상한이 없으니 곱은 언젠가 넘칠 수 있다". 누출 버킷의 "하루를 쉬어 곱하기가 넘쳐도" 도 "오래 쉰 뒤의 곱하기가 넘쳐 음수가 되어도" 로 | 다시 계산: (2^63 − 1) ÷ 86,400,000 = 106,751,991,167. 이 구현의 눈금에서 곱은 `경과 ms × 초당 충전 수` 라 초당 10개짜리 버킷은 하루를 쉬어도 8.64 × 10^8 이다. 원본 과제의 주석은 "넘칠 수 있다" 인데 정답이 "넘어 … 된다" 로 단정했다 | 고침 |
| 3-answer.md:96 | 사실 | "`System.nanoTime` 은 실제로 음수를 준다" → "`System.nanoTime` 의 값은 음수일 수 있다" | JDK 21 `System.nanoTime` Javadoc: "some fixed but arbitrary origin time (perhaps in the future, so values may be negative)" | 고침 |
| 3-answer.md:535–536 | 이해 | b 를 r 과 같게 두면 "몰림 허용이 사라진다 — … 사실상 고른 속도 제한이 된다" → "1초치를 넘는 몰림 허용이 사라진다 — 모아둘 수 있는 양이 1초치뿐이다. 다만 그 1초치는 여전히 한순간에 나갈 수 있다(지속 부하 측정의 버킷이 b = r = 100인데 한 구간에 199가 나갔다) — 출력을 정말 고르게 하려면 누출 버킷이다" | 같은 글의 지속 부하 측정이 `TokenBucketLimiter(100, 100)` 으로 199 를 낸다(원본 과제의 `SustainedLoadTest` 단언). 같은 모형을 스크립트로 옮기면 통과 999 · 가장 붐비는 1초 199 이고, 가득 찬 버킷은 같은 밀리초에 100개를 내보낸다 | 고침 |
| 2-summary.md:229 | 질문정답 | 시계가 뒤로 가는 원인 "(NTP 보정, 컨테이너 이주)" → "(NTP 보정, 컨테이너 이주, 가상화 계층의 시계 재설정)" | 질문 11 이 "원인 셋" 을 묻고 정답이 셋을 드는데 정리 글에는 둘뿐이었다 | 고침 |
| 2-summary.md:124 | 질문정답 | 토큰 버킷 절에 "b를 충전 속도 r과 같게 두면 모아둘 수 있는 양이 1초치뿐이고, b를 크게 두면 모아둔 b개가 한순간에 나가 상대가 받는 순간 부하가 그만큼 커진다" 를 더함 | 질문 14 의 둘째 · 셋째 물음의 답이 정리 글에 없었다 | 고침 |
| 1-question.md:159 | 구조 | 질문 5 의 "채울 양을 먼저 곱한 뒤 상한과 비교하면 하루 쉰 버킷에 무슨 일이 생기는가" — 흔한 충전 속도에서는 하루로는 넘치지 않는다 → "오래 쉰 버킷" 으로 바꾸는 안 | 정답에 조건을 적어 두어 지금 글로도 풀 수 있다 — 질문의 글은 고치지 않았다 | 제안 |
| 2-summary.md:280 · 283–287, 3-answer.md:600 | 구조 | 저장소 밖 절대 경로(01 과 같은 안) | 01 과 같음 | 제안 |
| 3-answer.md:316–318 | 사실 | (위 첫 줄의 수정을 다시 바로잡음) "넘으면 음수가 된다" → "넘으면 값이 되감겨 음수가 될 수 있다", "쉰 시간에는 상한이 없으니 곱은 언젠가 넘칠 수 있다" → "초당 100만 개라도 약 292년을 쉬어야 넘는다. 그래도 충전 속도와 쉰 시간의 상한을 이 코드가 정해 두지 않았으니 막아 둔다" | 64비트로 다시 계산: 86,400,000 × 2,000억은 −1.17 × 10^18 이지만 86,400,000 × 2,200억은 2^64 를 넘어 다시 양수(5.6 × 10^17)다. (2^63 − 1) ÷ 10^6 ms ≈ 292년 | 고침 |
| 3-answer.md:387 | 사실 | (위 첫 줄의 수정을 다시 바로잡음) 누출 버킷 "곱하기가 넘쳐 음수가 되어도 결과는 같다" → "방향이 반대다 — 음수를 빼면 큐가 오히려 크게 불어나 새 요청이 줄줄이 거절된다" | 정답의 코드가 `queuedScaled -= elapsed * leakPerSecond` 라, 곱이 음수면 큐가 늘고 `queuedScaled + cost > capacityScaled` 에 걸린다. 원본 과제의 주석("결과는 같다")을 옮긴 문장이었다 | 고침 |
| 3-answer.md:537–538 | 이해 | (위 b = r 줄의 수정을 다시 바로잡음) "버킷이 … 199가 나갔다 — 고르게 하려면 누출 버킷" → "토큰 버킷이 … 199가 나갔다. 누출 버킷도 받아준 수는 199로 같지만 줄을 세워 일정한 속도로 내보낸다" | `SustainedLoadTest` 는 누출 버킷도 199 로 단언하고 같은 글이 "버킷 둘은 199" 라고 쓴다. 스크립트: 누출 버킷이 받아준 수의 최대 199, 나가는 시각으로 세면 100 | 고침 |

- 대조만 하고 고치지 않은 것(맞음): 경계 측정 표(200 · 100 · 101 · 100 · 100)와 지속 부하(100 · 101 · 104 · 199 — `SustainedLoadTest` 의 단언) · 슬라이딩 카운터가 "최근 1초가 비었는데도 10개를 막는다"(t = 1900 에서 추정 100 × 100 / 1000 = 10) · 테스트 수 129 / 110 · 변종 24 가운데 4 · RFC 6585 4절("MAY include a Retry-After header") · nginx `limit_req`("the limitation is done using the “leaky bucket” method") · Guava `SmoothBursty`("we can save up to 2 * 10 = 20 permits") · Resilience4j `RateLimiterConfig` 의 `limitRefreshPeriod` · `limitForPeriod` · Redis 문서("Redis guarantees the script's atomic execution") · Stripe 블로그 "Scaling your API with rate limiters"(Paul Tarjan, 2017-03-30).
- 갈래별 수: 사실 2 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0(다시 바로잡은 세 줄은 같은 자리라 따로 세지 않음).

### 05-backpressure

본 것: `2-summary.md` 286줄 · `1-question.md` 175줄 · `3-answer.md` 429줄 = 890줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:258–259 | 이해 | 정원 50 과 100 의 대기가 같은 까닭 "두 경우 모두 소비자가 한 주기에 못 빼고 남기는 양이 정원보다 크기 때문에, 큐는 늘 꽉 찬 채로 돌고 …" → "두 경우 모두 정원이 소비자의 한 주기 처리량(100) 이하라, 소비자가 매 주기 큐를 다 비운다 — 못 빼고 남기는 양이 0이다. 들어온 항목은 바로 다음 주기에 나가므로 최대 대기가 한 주기(1,000ms)에 머문다. 정원이 100을 넘는 200부터 남는 것이 생겨 대기가 자란다" | 원본 과제의 `LatencyTest` 주석: "정원이 소비자의 한 주기 처리량(100)을 넘는 순간부터 지연이 자란다. 그 아래에서는 매 주기 큐가 비므로 대기가 한 주기(1000ms)에 머문다" — 단언의 글도 "정원 50: 매 주기 다 뺀다". 같은 모형을 스크립트로 옮기면 한 주기 뒤 남는 수가 정원 50 · 100 에서 0, 200 에서 100 이다. 앞 풀이는 바로 다음 물음의 답("그 양이 0이면 …")과도 어긋났다 | 고침 |
| 2-summary.md:91 | 이해 | "정원에 비례하지 않는다" 아래에 "이 측정은 소비자가 1초에 한 번 100개를 빼는 모형이라, 표의 다섯 정원에서 최대 대기는 `정원 / 처리율` 을 주기(1초) 단위로 올림한 값이 된다(50 → 1초, 100 → 1초, 200 → 2초, 800 → 8초) — 리틀의 법칙과 어긋나는 것이 아니라 한 주기가 바닥인 것이다" 를 더함 | 같은 절이 몇 줄 위에서 `대기 시간 = 큐 길이 / 처리율` 을 내세우고 바로 "정원에 비례하지 않는다" 고 해 서로 맞지 않게 읽혔다. 스크립트: 정원 10 · 99 · 100 → 1,000ms, 101 · 150 → 2,000ms, 250 · 300 → 3,000ms. 10초 측정에서는 정원 1,000 을 넘으면 10,000ms 에서 멈추므로(1,500 · 5,000 → 10,000ms) 문장을 표의 다섯 정원으로 한정했다 | 고침 |
| 3-answer.md:41 | 사실 | `new LinkedBlockingQueue<>()` — "이름은 Bounded 계열인데 사실상 무한 큐" → "이름에 Blocking 이 있어 막아줄 것 같지만 사실상 무한 큐" | 이름에 Bounded 가 없다. JDK 21 Javadoc: "An optionally-bounded blocking queue based on linked nodes" · 인자 없는 생성자는 `this(Integer.MAX_VALUE)`. 같은 정답의 10번은 이미 "이름에 Blocking 이 있어서" 라고 쓴다 | 고침 |
| 2-summary.md:183 | 사실 | TCP 흐름 제어 "네트워크 계층의 BLOCK 정책" → "전송 계층의 BLOCK 정책" | RFC 9293: "TCP is an important transport-layer protocol in the Internet protocol stack"(<https://www.rfc-editor.org/rfc/rfc9293>) | 고침 |
| 2-summary.md:185 | 사실 | CoDel "머문 시간이 목표를 넘으면 버리는" → "머문 시간이 목표를 넘은 채로 한 구간(기본 100ms) 이어지면 버리기 시작하는", 출처에 RFC 8289 를 더함 | RFC 8289: "Using this RTT gives a minimum TARGET of 5 ms and INTERVAL of 100 ms." · "When the estimator finds a persistent delay above TARGET, the controller enters the drop state"(<https://www.rfc-editor.org/rfc/rfc8289>) — 목표를 한 번 넘었다고 버리지는 않는다 | 고침 |
| 2-summary.md:256 · 259–262, 3-answer.md:429 | 구조 | 저장소 밖 절대 경로(01 과 같은 안) | 01 과 같음 | 제안 |
| 2-summary.md:185 · 255 | — | CoDel 의 ACM Queue 글(2012)과 Little(1961) 논문의 원문 | ACM Queue 는 403 으로 막혔고 논문은 열지 못했다 — 5ms · 100ms 는 RFC 8289 로 대조했다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 스크립트로 다시 센 측정 전부 — 정원 50 · 100 · 200 · 400 · 800 의 버림 9,500 · 9,000 · 8,900 · 8,700 · 8,300 과 최대 대기 1,000 · 1,000 · 2,000 · 4,000 · 8,000ms, 네 정책의 받음 · 버림 · 거절, 정원 1 의 버림 9,990, 무한 큐의 10초 9,000 / 10초 · 20초 18,000 / 19초 · 30초 27,000 / 28초 · 테스트 수 84 / 73 · `Object.wait` 의 가짜 깨어남("so-called spurious wakeup") · Reactive Streams README("asynchronous stream processing with non-blocking backpressure") · Netty `WriteBufferWaterMark`(고수위를 넘으면 `Channel#isWritable()` 이 false) · RFC 9293 의 zero window.
- 갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 01 의 합과 다음 묶음이 알아야 할 것

- 합: 본 줄 4,896 · 사실 11 · 질문정답 6 · 낡음 0 · 이해 6 · 문장 2 · 구조 제안 8 · 확인하지 못함 4.
- 이 영역의 글은 원본 과제의 README · 주석 · 테스트를 옮긴 것이다. 수치는 테스트의 단언과 맞는데 **풀이와 표의 이름이 틀린 곳**이 주제마다 하나씩 나왔다(02 의 "타임아웃에 붙들린 시간", 03 의 세마포어 음수, 04 의 "하루 쉬면 넘친다", 05 의 정원 50 · 100). 주석의 문장을 믿지 말고 테스트의 단언 · 변수 이름과 맞대어 읽고, 단순한 모형은 스크립트로 옮겨 다시 센다.
- "안쪽 / 바깥" 으로 겹침의 방향을 말하는 문장은 원본 과제의 `ResilienceStrategy` 주석(감싸는 쪽이 바깥)에 맞춰 읽는다 — 06 뒤의 주제에도 같은 말이 나올 수 있다.
- 실무 예로 든 라이브러리 이름(Hystrix 처럼)은 그 기능이 정말 있는지 공식 문서로 본다.
- 정리 글 끝의 저장소 밖 절대 경로와 용어 카드의 "예:" 는 영역 전체의 꼴이라 고치지 않고 제안으로만 적는다(주제마다 되풀이해 적지 않아도 된다).

## 묶음 02 (2026-12-23)

기준 `origin/main` a6b11ef7(묶음 01 의 커밋 89c3e9ce 위에서 이었다). 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 다섯 주제 모두 제목 줄의 diff 가 비어 있고, 질문 · 정답의 번호와 수 · 파일 목록이 `origin/main` 과 같다. 질문의 글(`1-question.md`)은 한 줄도 고치지 않았다. 원본 과제의 Java 21 테스트는 다시 돌리지 못했다 — 테스트의 단언 · impl 코드와 글을 읽어서 맞대고, 단순한 산수(릴레이를 죽이는 주기별 중복 수 · 고정 지연의 실행 시각 · `*/7` 의 간격 · 건너뛴 칸 수)는 Node 스크립트로 다시 셌다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 06-idempotency-store

본 것: `2-summary.md` 313줄 · `1-question.md` 205줄 · `3-answer.md` 503줄 = 1,021줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:107 · 305, 3-answer.md:272 | 사실 | 용어 카드 "409 Conflict — '지금 처리 중이니 나중에 다시 와라'는 HTTP 응답 코드" → "요청이 자원의 지금 상태와 부딪쳐 끝낼 수 없다는 HTTP 응답 코드. 여기서는 '같은 키가 지금 처리 중이니 나중에 다시 와라'는 뜻으로 쓴다" | 카드가 코드의 뜻을 이 글의 쓰임 하나로 좁혀 적었다. RFC 9110 15.5.10: "The 409 (Conflict) status code indicates that the request could not be completed due to a conflict with the current state of the target resource."(<https://www.rfc-editor.org/rfc/rfc9110>). Stripe 의 쓰임은 그대로다 — "409 Conflict: The request conflicts with another request (perhaps due to using the same idempotent key)."(<https://docs.stripe.com/api/errors>) | 고침 |
| 2-summary.md:118 | 낡음 | "Stripe `Idempotency-Key` 헤더(TTL 24시간·409 Conflict)" → "(API v1 기준 키 보관 최소 24시간·409 Conflict)" | Stripe 문서가 지금은 판을 갈라 적는다: "For API v1, Stripe automatically removes keys after they're at least 24 hours old." · "Idempotency keys are up to 255 characters long."(<https://docs.stripe.com/api/idempotent_requests>, 2026-12-23 에 받음) | 고침 |
| 3-answer.md:105 | 질문정답 | "키마다 잠금을 잡고 람다를 부르기 때문에 …" → "그 키가 든 버킷에 잠금을 잡고 람다를 부르기 때문에 … 같은 키의 다른 호출은 그동안 기다리므로 사이에 끼어들 틈이 없다" | 정리 글(111줄)은 "그 키가 든 버킷의 첫 노드에 `synchronized`" 라고 쓰는데 정답은 "키마다 잠금" 이라 어긋났다. OpenJDK 21 `ConcurrentHashMap.compute`: 빈 버킷이면 `ReservationNode` 를 만들어 `synchronized (r)`, 아니면 버킷의 첫 노드 `f` 에 `synchronized (f)`(<https://github.com/openjdk/jdk21u/blob/master/src/java.base/share/classes/java/util/concurrent/ConcurrentHashMap.java>). 질문의 TODO 주석("키마다 잠금을 잡고")은 원본 과제의 글이라 그대로 두었다 | 고침 |
| 2-summary.md:105 | 질문정답 | 「처리 중일 때 또 오면」 절에 "05번의 FAIL 정책·03번의 `BulkheadFullException`과 같은 모양이다 — 기다리게 하지 않고 즉시 알려서, 무엇을 할지(재시도·폴백·포기)는 호출자가 고르게 한다" 를 더함 | 질문 9 의 넷째 물음의 답이 정답에만 있었다. 더한 문장은 정답의 문장이다 | 고침 |
| 2-summary.md:247–248 | 질문정답 | 「특히 생각해볼 것」 의 키 항목 아래에 값 객체로 둔 까닭 둘(타입이 같으면 인자 순서를 바꿔도 컴파일된다 · 검증이 한 군데로 모인다)과 길이 상한 255 의 까닭을 더함 | 질문 7 의 다섯째 · 여섯째 물음의 답이 정답에만 있었다. 원본 과제의 `IdempotencyKey`: `MAX_LENGTH = 255`("스트라이프가 255 다") · 공백뿐인 값 거절. 255 는 위 Stripe 문서로 대조 | 고침 |
| 2-summary.md:260–261 | 질문정답 | 「한계」 에 셋째 "변종 23개 중 2개가 안 잡혔다 — 만료 시각을 반복문 밖에서 계산하는 것과 `compute` 람다 안에서 `now` 를 읽는 것. 둘 다 동치 변환" 을 더함 | 질문 12 의 셋째 물음이 "README 한계 3" 을 묻는데 정리 글의 한계는 둘뿐이었다. 원본 과제 README 의 한계 3 그대로다 | 고침 |
| 2-summary.md:277 | 이해 | 링크의 이름 "api-design/06-refund" → "api-design/27-case-refund" | 링크가 가리키는 폴더는 `api-design/27-case-refund` 다 — 이름과 가는 곳이 달랐다 | 고침 |
| 2-summary.md:148 | 문장 | "위 「문제」절의 TODO는 ③을 일부러 틀린 판부터 만들어 깨지는 것을 본 뒤 고친 판을 만든다." → "… 깨지는 것을 보게 한 뒤 고친 판을 만들게 한다." | 주어(TODO)와 서술어(본다 · 만든다)가 맞지 않았다 | 고침 |
| 1-question.md:121–131, 2-summary.md:59–107 | 구조 | A 5번(`IdempotentExecutor.execute`)의 물음 가운데 `executions` 를 먼저 세는 까닭 · 예외를 감싸지 않는 까닭 · 응답 null · `replays` · 시도 횟수 2 · `expiresAt()` 의 넘침은 정리 글에 없고 TODO 주석과 정답 코드에 기대어 푼다 → 「동작·원리」 에 실행기 절을 하나 더하는 안 | 절을 더하는 일이라 고치지 않았다(B 갈래의 빠진 답 셋만 문장으로 더했다) | 제안 |
| 2-summary.md:56, 3-answer.md:453–455 | — | "토스페이먼츠, GoCardless, AWS의 client token — 전부 이 모양" | Stripe 문서만 열었다. 나머지 셋의 문서는 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 500회 경주의 17 ~ 53회 = 3.4 ~ 10.6% · 보관 10,000 / 유효 99 / 최대 198(`StoreGrowthTest` 의 단언)과 "50배"(10,000 / 198) · 2,000회(`PURGE_ROUNDS`) · 잔액 9000 / 8000(`AtLeastOnceTest`) · `MAX_SLOT_ATTEMPTS = 2` · `expiresAt()` 의 넘침 검사(`now > Long.MAX_VALUE - ttlMillis`) · `isExpired` 의 `>=` · 테스트 수 81 / 71 · IETF 초안 `draft-ietf-httpapi-idempotency-key-header` 는 오늘도 RFC 가 아니다(datatracker: 09 판 2026-11-21, 상태 "I-D Exists") · Kafka 의 멱등 프로듀서(KIP-98 — 시퀀스 번호) · 다른 주제로 가는 링크 다섯.
- 갈래별 수: 사실 1 · 질문정답 4 · 낡음 1 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 07-outbox

본 것: `2-summary.md` 293줄 · `1-question.md` 140줄 · `3-answer.md` 278줄 = 711줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:151 · 206–207, 3-answer.md:268 | 이해 | 릴레이를 여럿 돌릴 때 "`SELECT … FOR UPDATE SKIP LOCKED`로 행을 나눠 잡고, 같은 주문의 이벤트는 같은 파티션 키로 보내 주문 단위 순서만 지킨다" → "행을 주문 id(파티션 키)의 해시로 나눠 릴레이마다 한 몫만 맡게 하고, 브로커에도 같은 키로 보낸다 — 같은 주문의 행은 늘 한 릴레이가 넣은 순서대로 내보내므로 주문 단위 순서는 지켜진다. `SKIP LOCKED`로 나눠 잡는 것은 같은 행을 둘이 집는 중복만 막는다 — 같은 주문의 앞뒤 행이 서로 다른 릴레이로 갈릴 수 있어 순서는 지키지 못한다" | 앞 글대로 하면 같은 주문의 앞 행(seq 1)을 릴레이 A 가, 뒤 행(seq 2)을 릴레이 B 가 잡을 수 있고 B 가 먼저 내보내면 같은 파티션 안에서도 순서가 뒤집힌다 — 파티션 키는 브로커에 들어온 순서만 지킨다. PostgreSQL 문서: "With SKIP LOCKED, any selected rows that cannot be immediately locked are skipped. Skipping locked rows provides an inconsistent view of the data, … but can be used to avoid lock contention with multiple consumers accessing a queue-like table."(<https://www.postgresql.org/docs/current/sql-select.html>). 같은 저장소의 `distributed/16-outbox-and-dual-write` 도 "중복은 줄지만 순서는 깨질 수 있다" 고 적는다. 새로 쓴 문장은 릴레이의 몫이 바뀌지 않는 동안에만 성립한다(해시를 릴레이 수로 나누면 2 → 3 으로 늘릴 때 같은 주문의 맡은 릴레이가 바뀐다) — 그래서 "릴레이 수를 바꿀 때는 앞 릴레이가 맡던 행을 다 내보낸 뒤에 넘긴다" 는 조건을 두 글에 적었다 | 고침 |
| 3-answer.md:236 | 사실 | CDC "발행-표시 사이 창(중복)은 여전히 남는다" → "중복은 여전히 남는다 — CDC에는 표시가 없는 대신 '어디까지 읽었나'(변경 로그의 위치)를 발행 뒤에 기록하므로, 그 사이에서 죽으면 같은 변경을 다시 보낸다" | CDC 에는 "표시" 가 없다. PostgreSQL 문서(Logical Decoding Concepts): "in the case of a crash the slot might return to an earlier LSN, which will then cause recent changes to be sent again when the server restarts. Logical decoding clients are responsible for avoiding ill effects from handling the same message more than once."(<https://www.postgresql.org/docs/current/logicaldecoding-explanation.html>) | 고침 |
| 2-summary.md:90 | 문장 | "정상 경로도 앞·뒤에서 죽어도 결과가 똑같아 보인다" → "정상 경로에서도, 앞이나 뒤에서 죽어도 결과가 똑같아 보인다" | 세 경우가 한 덩어리로 읽혔다 | 고침 |
| 2-summary.md:16 · 60 | 구조 | 「해결하는 문제」 의 "실무 예" 와 「한눈에」 끝의 "실무 예" 가 같은 예를 두 번 든다 → 한쪽을 빼는 안 | 06 · 08 · 09 · 10 도 같은 꼴이다(영역의 꼴) | 제안 |
| 2-summary.md:152 | — | "Kafka Connect JDBC source(폴링)" | Confluent 의 문서는 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 릴레이를 2 · 3 · 10개마다 죽일 때의 시도 199 · 149 · 111 과 중복 99 · 49 · 11(impl 의 `done >= crashAfter` 를 스크립트로 옮겨 다시 셈) · 직접 발행 67 / 33 · 독이 든 메시지의 "50번 · 나머지 넷"(`DeliveryTest`) · `CrashPoint` 의 주입 지점 셋 · "잃을 것이 없는 것이 아니라 …"(impl 주석) · 커밋 횟수 단언(`CrashTest`) · 테스트 수 29 / 20 · microservices.io "Pattern: Transactional outbox"("The Message relay might publish a message more than once … a message consumer must be idempotent" · 릴레이의 두 꼴 Transaction log tailing / Polling publisher) · Debezium 문서 "Outbox Event Router"("outbox event router single message transformation (SMT)") · 복제 슬롯("They will prevent removal of required resources even when there is no connection using them").
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 08-saga

본 것: `2-summary.md` 275줄 · `1-question.md` 135줄 · `3-answer.md` 263줄 = 673줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:202 | 사실 | "(승인 보류는 카드사에 따라 잠시 보일 수 있다 [?])" → "(다만 승인 보류는 카드사에 따라 명세서에서 확정 결제와 구별되지 않게 보일 수 있다 — Stripe 문서 "Place a hold on a payment method")" | `[?]` 로 남아 있던 주장을 출처로 확인했다: "Card statements from some issuers and interfaces from payment methods don't always distinguish between authorizations and captured (settled) payments, which can sometimes confuse customers."(<https://docs.stripe.com/payments/place-a-hold-on-a-payment-method>) | 고침 |
| 2-summary.md:242 | 이해 | 링크의 이름 "api-design/06-refund" → "api-design/27-case-refund" | 06 과 같음 | 고침 |
| 2-summary.md:15 · 26 · 255, 3-answer.md:32 | 문장 | "실패하면 한 걸음들을 거꾸로 보상" → "실패하면 이미 한 걸음들을 거꾸로 보상"(네 줄) | "한 걸음" 이 "걸음 하나" 로도 읽혔다 | 고침 |
| 2-summary.md:148 · 244 | — | Temporal · Camunda · Axon 의 사가 지원, Garcia-Molina & Salem "Sagas"(SIGMOD 1987) | 열지 않았다. Richardson 책 4장은 저자의 사이트로만 대조했다("See Chapter 4/section 4.3 of my book Microservices Patterns" — 격리 부족의 대책) | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 셋이 impl(`NaiveRunner` · `Saga`)과 같다 · `needsHumanHelp()` 는 `!compensationFailures.isEmpty()` · 테스트 수 14 · AWS Step Functions 의 오류 처리가 `Catch` · `Retry` 뿐이다(<https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html>) · 오케스트레이션과 코레오그래피의 뜻(microservices.io "Pattern: Saga") · 승인이 만료되면 풀린다("If the authorization expires before you capture the funds, the funds are released").
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1(네 줄) · 구조 제안 0 · 확인하지 못함 1.

### 09-stampede

본 것: `2-summary.md` 287줄 · `1-question.md` 153줄 · `3-answer.md` 271줄 = 711줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:138–139, 3-answer.md:133 · 173 | 사실 | 미리 갱신의 "아무도 안 기다린다" 아래에 "다만 이 impl은 갱신을 다른 스레드에 넘기지 않는다 — 갱신 자리를 잡은 요청 하나는 loader가 끝난 뒤에야 옛 값을 들고 돌아가고, 기다리지 않는 것은 나머지 요청이다. 그 하나까지 안 기다리게 하려면 갱신을 실행기(Executor)에 넘긴다(Caffeine의 `refreshAfterWrite`가 그렇게 한다)" 를 더함. 정답 3 의 "(아무도 안 기다린다)" → "(새 값을 기다렸다 받는 요청이 없다)" | 원본 과제의 `RefreshAheadCache.triggerRefresh` 는 자리를 잡은 스레드가 그 자리에서 `loader.load(key)` 를 부르고, `get` 은 그것이 돌아온 뒤에야 `found.value()` 를 준다 — 정답 4 의 코드도 같다. "뒤에서 갱신" 은 원본 주석의 말이고 코드는 한 요청이 loader 를 기다린다. Caffeine 위키 "Refresh": "Refresh operations are executed asynchronously using an Executor."(<https://github.com/ben-manes/caffeine/wiki/Refresh>) | 고침 |
| 2-summary.md:146–147, 3-answer.md:216 | 이해 | "값이 최대 200ms(수명의 20%) 낡을 수 있다" → "갱신 시작점(800ms)을 지난 옛 값을 최대 200ms(수명의 20%) 동안 더 준다. 갱신이 도는 동안, 그리고 갱신이 실패하면 만료될 때까지 옛 값이 나간다" | 값의 나이는 수명(1000ms) 가까이까지 간다 — 200ms 는 갱신 시작점(800ms)부터 만료(1000ms)까지의 창이다. impl: `age >= ttlMillis * refreshAt` 이면 옛 값을 주고, 갱신이 실패하면 자리만 비워 다음 읽기가 다시 건다 | 고침 |
| 3-answer.md:214 | 질문정답 | "미리 갱신은 옛 값을 즉시 주므로 (만료 전이면) 아무도 안 기다린다" → "미리 갱신은 (만료 전이면) 갱신을 맡은 하나 말고는 옛 값을 즉시 받고 기다리지 않는다" | 위의 첫 줄에서 바로잡은 사실(갱신 자리를 잡은 요청은 loader 를 기다린다 — `RefreshAheadCache.triggerRefresh`)과 어긋났다 | 고침 |
| 2-summary.md:80 | 문장 | "`ConcurrentHashMap`을 쓰는 것"으로는" 안 되고" → "쓰는 것만으로는 안 되고" | 따옴표가 낱말 중간에 걸려 있었다 | 고침 |
| 2-summary.md:104 · 215 · 283 | 구조 | "부정 캐시 사고(실패를 캐시)"(나쁜 것)와 "부정 캐시(negative cache)"(관통의 대처)가 한 글에 같이 나온다 → 앞의 것을 "실패가 캐시되는 사고" 처럼 다른 이름으로 바꾸는 안 | 용어 카드와 용어 풀이의 이름이라 고치지 않았다 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 골자 셋이 impl 과 같다 · 테스트 수 13 · `computeIfAbsent`("The entire method invocation is performed atomically. The supplied function is invoked exactly once per invocation of this method if the key is absent" — OpenJDK 21) · Go `singleflight`("making sure that only one execution is in-flight for a given key at a time") · Guava `LoadingCache`("If another call to get or getUnchecked is currently loading the value for key, simply waits for that thread to finish") · Caffeine `refreshAfterWrite`("The old value (if any) is still returned while the key is being refreshed" · "a refresh will only be actually initiated when the entry is queried") · Caffeine 이 null 결과를 담지 않는다("enters it into this cache unless null") · Vattani · Chierichetti · Lowenstein "Optimal Probabilistic Cache Stampede Prevention"(PVLDB 8권 — 첫 쪽으로 제목과 지은이 대조).
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 10-scheduler

본 것: `2-summary.md` 289줄 · `1-question.md` 162줄 · `3-answer.md` 261줄 = 712줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:11 | 사실 | 머리 그림의 건너뛰기 "조용히 10회분이 사라짐" → "9회분" | 밀린 슬롯 열 가운데 하나는 돈다. 원본 과제의 `SchedulerTest`: `assertEquals(1, runs)` · `assertEquals(9, trigger.skipped(), "아홉 번을 조용히 버렸다")`. impl 의 식을 스크립트로 옮기면 `skips = (600000 − 120000) / 60000 + 1 = 9` | 고침 |
| 2-summary.md:116 | 사실 | "실무 스케줄러 대부분이 이 방식이고 …" 아래에 "(전부는 아니다 — 자바 `ScheduledThreadPoolExecutor.scheduleAtFixedRate`는 다음 시각을 앞 예정 시각 + 주기로 잡으므로 밀린 회차를 이어서 몰아 돈다. 쓰는 스케줄러가 어느 쪽인지는 문서로 확인한다.)" 를 더함 | 같은 글이 `scheduleAtFixedRate` 를 고정 주기(몰아서)의 실무 예로 든다 — "대부분이 건너뛴다" 와 나란히 읽으면 어긋난다. OpenJDK 21 `ScheduledFutureTask.setNextRunTime`: `if (p > 0) time += p;`(앞 예정 시각에 주기를 더한다 — 지금 시각을 보지 않는다) · API 문서: "If any execution of this task takes longer than its period, then subsequent executions may start late, but will not concurrently execute."(<https://github.com/openjdk/jdk21u/blob/master/src/java.base/share/classes/java/util/concurrent/ScheduledThreadPoolExecutor.java>) | 고침 |
| 2-summary.md:131–132 | 질문정답 | "한 칸씩 더하며 찾으면 안 된다 — 10분 밀렸을 때 열 번 돌게 되고 …" → "한 칸씩만 밀면 안 된다 — 부를 때마다 다음 한 슬롯만 주면 10분 밀렸을 때 열 번 돌게 되고, 그건 고정 주기와 같은 동작이다. `now`를 넘는 첫 슬롯으로 한 번에 건너뛴다" | 정답 2 는 "찾는 과정 자체는 값만 늦게 나올 뿐" 이고 문제는 "매 호출마다 다음 한 슬롯만 주면" 이라고 푼다 — 정리 글은 앞의 뜻으로 읽혔다. 원본 README: "건너뛸 때 한 칸씩 밀면 안 됩니다" | 고침 |
| 2-summary.md:107, 3-answer.md:195 | 이해 | "하루 1440번이면 두 시간이 어긋난다" → "1440번(정각대로면 하루치)을 돌면 1440 × 5초 = 두 시간이 어긋난다" | 고정 지연은 한 바퀴가 65초라 24시간에 1,329번 돈다(스크립트) — "하루에 1440번" 이 아니라 "1440번을 돌면" 이 맞다 | 고침 |
| 2-summary.md:108 · 111 | 구조 | "'매일 자정 작업'이 어느새 새벽 2시에 돈다" 는 분마다 도는 작업의 수(1440 × 5초)를 하루 한 번 도는 작업에 붙인 예다(하루 한 번이면 5초씩 밀려 두 시간까지 1,440일) → 예를 "매분 도는 작업이 하루 뒤에는 정각에서 두 시간 가까이 벗어난다" 로 바꾸는 안 | 원본 README 의 문장이고 용어 카드에도 실려 있어 고치지 않았다 | 제안 |
| 2-summary.md:115 · 118 · 211 · 272 | — | "실무 스케줄러 대부분이 이 방식(건너뛰기)" · "실무 기본값" | 원본 과제의 주석에서 온 말이다. cron · Kubernetes `CronJob`("a Job for the most recent missed schedule is started immediately. Jobs for the earlier missed schedules are not started")은 건너뛰고 자바의 `scheduleAtFixedRate` 는 몰아서 돈다 — "대부분" 을 댈 출처는 찾지 못했다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 살아난 뒤의 실행 수 10 / 1 / 1 / 1 · 고정 지연의 실행 시각 60, 125, 190, 255, 320(스크립트) · `*/7` 의 분과 간격 7 × 7, 4, 7, 7 · 60 을 나누지 않는 수(7 · 8 · 9 · 11)에서만 시 경계의 간격이 짧아진다(스크립트) · 정답의 코드 넷이 impl 과 같다(10만 상한 · 이틀 상한 · 예정 시각 기록) · 테스트 수 27 / 22 · `DelayedWorkQueue`("based on a heap-based data structure") · Netty `HashedWheelTimer` · 리눅스 `hrtimer` 의 rbtree(커널 문서 `timers/hrtimers.rst`) · Quartz `MISFIRE_INSTRUCTION_FIRE_NOW` · Kubernetes `CronJob` 의 `startingDeadlineSeconds`("If the difference is higher than that limit, it will skip this execution") · cronie `cron(8)` 의 서머타임 보정("Local time changes of less than three hours … If time was adjusted one hour forward, those jobs that would have run in the interval that has been skipped will be run immediately. Conversely, if time was adjusted backward, running the same job twice is avoided.").
- 갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 02 의 합과 다음 묶음이 알아야 할 것

- 합: 본 줄 3,828 · 사실 6 · 질문정답 6 · 낡음 1 · 이해 5 · 문장 4 · 구조 제안 4 · 확인하지 못함 4.
- 원본 과제의 **주석이 코드보다 좋게 말하는 곳**이 또 나왔다(09 의 "뒤에서 갱신 · 아무도 안 기다린다" — 코드는 한 요청이 loader 를 기다린다 · 10 의 그림 "10회분" — 테스트의 단언은 9). 주석의 말은 impl 의 흐름과 테스트의 단언으로 다시 본다.
- 「장애 시나리오와 대처」 · C 갈래(통일 골격)는 원본 과제에 없는 덧붙인 글이라 대처의 논리를 따로 따져 본다(07 의 "SKIP LOCKED + 파티션 키면 순서가 지켜진다").
- 링크의 이름 "api-design/06-refund" 가 `27-case-refund` 로 가는 꼴이 06 · 08 에 있었다 — 11 뒤의 주제에도 있으면 이름만 고친다. 정리 글에 남은 `[?]` 는 출처를 열어 근거로 바꾼다.
- "이 상자" 는 원본 과제가 챕터를 부르는 말이다(영역 전체) — 깨진 낱말이 아니니 고치지 않는다.

## 묶음 03 (2026-12-23)

기준 `origin/main` a6b11ef7(앞 묶음들의 커밋 위에서 이어 함). 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 다섯 주제 모두 제목 줄의 diff 가 비어 있고, 질문 · 정답의 번호와 수(16 · 16 · 16 · 11 · 12) · 파일 목록이 `origin/main` 과 같다. `1-question.md` 는 다섯 주제 모두 고치지 않았다. 글을 고칠 때는 impl 과 테스트를 읽어 대조하고 수는 Node 스크립트로 옮겨 다시 셌다. 그 뒤 원본 과제의 impl 과 테스트를 따로 복사해 JDK 21.0.5 로 돌려 다섯 주제 모두 통과를 확인했다(11 ~ 15 차례로 19 · 20 · 22 · 17 · 21, 실패 · 건너뜀 0) — 뒤집힘 506 · 교체 19 / 0 / 0 · 칸 3 / 51 / 201 · 태그 200 이 그 출력과 같다. 받아 둔 출처 원문과 스크립트는 저장소에 싣지 않았다.

### 11-distributed-lock

본 것: `2-summary.md` 313줄 · `1-question.md` 155줄 · `3-answer.md` 271줄 = 739줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:137, 2-summary.md:135 | 사실 | 갱신이 토큰을 올리면 "낡은 놈의 토큰보다 커져버리면, 펜싱이 막아야 할 '락 잃은 놈의 쓰기'가 통과할 수 있다" → "한 점유에 번호가 둘이 되어, 갱신 전의 번호를 들고 있던 그 점유 자신의 쓰기(다른 스레드·이미 보낸 요청)가 '낡은 쓰기'로 거절되고, 거절 목록도 더는 '둘이 같이 일했다'의 증거가 못 된다". 정리 글의 "펜싱이 무너진다" 도 같은 뜻으로 풀어 씀 | impl 의 `renew` 는 만료된 증서를 되살리지 않는다 — 그러니 낡은 소유자의 마지막 토큰은 늘 그 뒤에 잡은 소유자의 토큰보다 작다(갱신이 번호를 올려도 같다). `LeaseLock` · `FencedStore` 를 스크립트로 옮겨 갱신이 번호를 올리는 변형을 돌리면: 낡은 A 의 쓰기는 두 경우 모두 거절(A 2 · B 3), 달라지는 것은 같은 점유가 갱신 전 번호로 보낸 쓰기가 거절되는 것(거절 목록 `A-inflight@1`). 원본 README · TODO 의 "새 점유와 구별이 안 된다" 는 그대로 두었다 | 고침 |
| 2-summary.md:107–117 | 구조 | "전 상태 — A가 잡고 죽었다. 시계가 10초 흘렀다:" 와 그 그림 사이에 용어 카드(ttl)가 끼어 있다 → 카드를 그림 아래로 내리는 안 | 12 의 「LeaseElection」 "전 상태" 도 같은 꼴이다(심장 박동 카드) | 제안 |
| 2-summary.md:281 | — | Hunt 외 "ZooKeeper: Wait-free coordination for Internet-scale systems"(USENIX ATC 2010) | 논문은 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 다섯이 impl(`NaiveLock` · `LeaseLock` · `FencedStore`)과 같다 · 테스트 수 19 · 동시 잡기 500라운드 × 8스레드(`rounds = 500` · `threads = 8`) · 만료 5회 뒤 낡은 증서 넷의 거절 4회와 최종 값 `w4 의 값` · 24시간 뒤에도 A · `FencedStore.write` 가 동기화 없는 단일 스레드 모델 · Kleppmann "How to do distributed locking"("if you are using ZooKeeper as lock service, you can use the zxid or the znode version number as fencing token" · "it does not have any facility for generating fencing tokens" — <https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html>) · antirez "Is Redlock safe?"(<http://antirez.com/news/101>) · Redis 문서 "Distributed Locks with Redis"(`SET resource_name my_random_value NX PX 30000` · "Redis replication is asynchronous" · "You should implement fencing tokens" — <https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/>) · etcd 문서 "etcd versus other key-value stores"("fencing token is revision number in the case of etcd" — <https://etcd.io/docs/v3.5/learning/why/>) · ZooKeeper `czxid`("The zxid of the change that caused this znode to be created") · `distributed/README.md` 의 `12-coordination-and-fencing` · 06 의 "한계 1".
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 12-leader-election

본 것: `2-summary.md` 282줄 · `1-question.md` 144줄 · `3-answer.md` 256줄 = 682줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:215–216 | 사실 | "Kubernetes leader election 의 lease = 이 구현의 임대(lease) 구조 그대로다" → "… 임대(lease)와 같은 꼴이다. 다만 client-go 는 만료를 저장소가 아니라 각 후보가 '갱신을 마지막으로 본 때'부터 자기 시계로 재고, 리더가 하나뿐임(펜싱)은 보장하지 않는다고 소스 주석에 적어 둔다" | client-go `tools/leaderelection/leaderelection.go` 의 패키지 주석: "This implementation does not guarantee that only one client is acting as a leader (a.k.a. fencing). A client only acts on timestamps captured locally to infer the state of the leader election. The client does not consider timestamps in the leader election record to be accurate …" · "LeaseDuration is the duration that non-leader candidates will wait to force acquire leadership. This is measured against time of last observed ack."(<https://github.com/kubernetes/client-go/blob/master/tools/leaderelection/leaderelection.go>) | 고침 |
| 2-summary.md:80 | 질문정답 | 임대 카드의 예 "임대 5초면 심장 박동이 5초 넘게 끊긴 순간 남이 가져간다" → "임대 5초면 마지막 심장 박동에서 5초가 된 순간부터 남이 가져갈 수 있다" | 정답 5 와 impl: `isStale` 은 `now - lastHeartbeatAt >= leaseMillis` — 정확히 임대만큼 지난 순간이 이미 끊긴 것이다(질문 5 가 묻는 경계) | 고침 |
| 2-summary.md:126 | 이해 | 교체 횟수 카드의 예 "임기 500ms면 19회, 1500ms면 0회다" → 앞에 "심장 박동을 1000ms마다 보낼 때" 를 더함 | 박동 주기가 없으면 수가 뜻을 잃는다. 원본 테스트 `shortLeasesFlap`(1000ms 씩 20번) — 스크립트 없이 손으로 따라가도 19 · 0 · 0, 저장된 테스트 출력도 같다 | 고침 |
| 3-answer.md:245 | 이해 | "노드 간 클럭 스큐 때문이다" → "노드 간 시계가 어긋나 있기 때문이다(클럭 스큐)" | 정리 글은 "시계가 어긋나" 로만 쓴다 — 풀이 없이 나온 낱말 | 고침 |
| 2-summary.md:23 | 문장 | "…"내가 반장인데?"\ (줄바꿈) 하면 임기 번호로 가려낸다" → 한 줄로 이음 | 물음표 뒤에서 문장이 둘로 잘려 있었다 | 고침 |
| 2-summary.md 여러 곳 | 구조 | "임기" 가 번호(term)와 기간(임대의 길이 — "임기 500ms" · "임기 길이")의 두 뜻으로 쓰인다 → 기간은 "임대 길이" 로 통일하는 안 | 원본 과제의 낱말이고 용어 카드 · 질문(8번)에도 실려 있어 고치지 않았다 | 제안 |
| 2-summary.md:245 | — | Ongaro & Ousterhout(USENIX ATC 2014) · Kleppmann 『DDIA』 8장의 절 이름 · Kafka 컨트롤러 선출 | 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 다섯이 impl(`NaiveElection` · `LeaseElection`)과 같다 · 테스트 수 20 · 임기 500 / 1500 / 5000ms 의 교체 19 / 0 / 0 · 동시 입후보 300라운드 × 8노드 · 나이브에서 A 가 옛 번호로 B 를 물러나게 하는 테스트(`naiveCannotTellThemApart`) · client-go 의 `RenewDeadline`("the duration that the acting master will retry refreshing leadership before giving up") · ZooKeeper 리더 선출 레시피("use the SEQUENCE\|EPHEMERAL flags when creating znodes" — <https://zookeeper.apache.org/doc/r3.9.3/recipes.html>) · `distributed/README.md` 의 `10-leader-election`.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 13-snowflake

본 것: `2-summary.md` 299줄 · `1-question.md` 134줄 · `3-answer.md` 260줄 = 693줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:11 · 47 · 50 · 206 · 253, 3-answer.md:33 · 36 · 170 · 223 | 사실 | 무작위 id 1,000개 가운데 앞의 것보다 작은 것 "496개" → "506개"(정리 글 47줄에는 "원본 README에는 496으로 적혀 있다" 를 남김) | 원본 테스트 `randomHasNoOrder` 는 `new RandomIdGenerator(42)` 로 1,000개를 뽑아 센다 — 씨앗이 고정이라 수가 정해진다. `java.util.Random`(48비트 LCG)과 `nextLong() >>> 1` 을 스크립트로 옮기면 506(첫 `nextInt` 가 −1170105035 로 자바와 같음을 확인) · 원본 과제에 남아 있는 테스트 출력도 "무작위 1000개 중 앞의 것보다 작은 것 506개" 다. 496 은 README 에만 있다(씨앗 0 ~ 199 로 돌리면 475 ~ 521 사이) | 고침 |
| 2-summary.md:94–95, 3-answer.md:94–95 · 194 | 사실 | 41비트를 넘기면 "시각이 노드 자리를 침범해 다른 노드의 id와 겹치기 시작한다" → "시각이 비워 둔 맨 앞(부호) 비트로 넘쳐 id가 음수가 된다 … 한 비트 더 넘치면 윗자리가 잘려 같은 노드가 옛날에 만든 id와 겹친다" + 원본 주석과 다른 까닭 한 줄 | 식이 `(elapsed << 22) \| (node << 12) \| sequence` 라 시각은 노드보다 윗자리다. 64비트 정수로 옮겨 계산: 경과 2^41 → id −9223372036854747133(노드 7 · 일련번호 3 은 그대로) · 경과 2^42 + 5 → 경과 5 의 id 와 같다. 노드 범위를 넘긴 쪽(노드 1030 → 시각 +1 · 노드 6)이 "자리 침범" 이다. 원본 README(생각해볼 것 4) · TODO 5 의 주석이 틀린 곳 — 질문 글의 TODO 인용은 원문이라 그대로 두고 정답에서 바로잡았다 | 고침 |
| 2-summary.md:115 | 사실 | "`System.currentTimeMillis`는 뒤로 갈 수 있다는 것이 계약이다" → "벽시계 시각이라 시스템 시계가 보정되면 뒤로 갈 수 있다 — 자바 문서도 단조 증가를 약속하지 않는다(경과 시간을 재는 용도로는 `System.nanoTime`을 따로 둔다)" | OpenJDK 21 `System.java`: `currentTimeMillis` 의 문서는 "the difference, measured in milliseconds, between the current time and midnight, January 1, 1970 UTC" 뿐이고 뒤로 간다는 말이 없다 · `nanoTime`: "This method can only be used to measure elapsed time and is not related to any other notion of system or wall-clock time."(<https://github.com/openjdk/jdk21u/blob/master/src/java.base/share/classes/java/lang/System.java>) | 고침 |
| 3-answer.md:214 | 질문정답 | "임기 번호는 한 곳(합의 과정)에서 나왔다" → "한 곳(선출 장치)" | 12 의 정리 글 · 정답은 "한 곳(선출 장치)" · "합의 없이 리스 저장소 하나에 기대는 단순판" 이라 적는다 | 고침 |
| 3-answer.md:217–218 | 질문정답 | ObjectId "시각 + 머신/프로세스 식별 + 카운터 … (바이트 구성 세부는 내 추론)" → "시각(4바이트) + 프로세스마다 한 번 뽑는 무작위 값(5바이트) + 카운터(3바이트) … (바이트 구성은 MongoDB 문서의 ObjectId 설명)" | 정리 글 176줄 · 정답 12 와 어긋났다. MongoDB 문서: "A 4-byte timestamp … A 5-byte random value generated once per client-side process. … A 3-byte incrementing counter per client-side process, initialized to a random value."(<https://www.mongodb.com/docs/manual/reference/bson-types/>) | 고침 |
| 3-answer.md:32 · 38 · 153 | 이해 | "15번 B-트리" · "12번 스킵 리스트" · "11번 블룸 필터" → 앞에 "data-structure" 를 붙임 | 이 영역의 11 · 12 · 15번은 분산 락 · 리더 선출 · CRDT 다 — 원본 과제의 다른 상자를 가리키는 번호가 그대로 옮겨졌다(`cs/data-structure/` 의 11 · 12 · 15 가 그 주제) | 고침 |
| 2-summary.md:40–42 · 186–187 · 283–284 | 구조 | "⚠ 정정" 상자는 "샤딩하면 못 쓴다" 가 과한 일반화라고 적는데, 용어 카드와 용어 풀이는 여전히 "샤딩하면 … 못 쓴다" 고 적는다 → 카드의 예를 "조각마다 1부터 세면 겹치므로 간격 · 구간 배정이 따로 필요하다" 로 맞추는 안 | 카드와 용어 풀이의 글이라 고치지 않았다 | 제안 |
| 1-question.md:126 | 구조 | 14번(C4) "두 id의 무엇을 비교해 원인을 확인하고" — 정답은 "id만으로는 원인을 못 가린다 … 발급 로그의 인스턴스 식별자로" 라 질문의 전제와 조금 어긋난다 → "무엇으로 원인을 확인하고" 로 바꾸는 안 | 질문의 글은 틀린 사실이 아니라 고치지 않았다 | 제안 |
| 2-summary.md:176 · 237 · 262 | — | Instagram 글의 해(2012) · 트위터의 `id_str` · "Announcing Snowflake"(2010) | Instagram 글(403 · 시간 초과)과 트위터 블로그(403)는 받지 못했고, X 개발자 문서는 본문이 스크립트로 그려져 대목을 찾지 못했다. 비트 배분 41 · 10 · 12 와 "69 years" 는 트위터의 보관 저장소 README 로 확인("time - 41 bits (millisecond precision w/ a custom epoch gives us 69 years)" — <https://github.com/twitter-archive/snowflake/tree/snowflake-2010>) | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 넷이 impl(`RandomIdGenerator` · `Snowflake`)과 같다 · 테스트 수 22 · 10만 개에 기다림 24번(`waited >= 24` · 저장된 출력 24) · 10노드 × 1000라운드 · 16스레드 × 500개 · 2^41 ms ≈ 69.7년 · `JSON.parse("1234567890123456789")` 가 1234567890123456800(Node) · `Number.MAX_SAFE_INTEGER` = 2^53 − 1 · Discord 문서(Timestamp 42 bits · Internal worker ID 5 · Internal process ID 5 · Increment 12 · "they are always returned as strings in the HTTP API to prevent integer overflows in some languages" — <https://github.com/discord/discord-api-docs/blob/main/developers/reference.mdx>) · RFC 9562 의 UUIDv7(`unix_ts_ms` 가 맨 앞 · "Fixed Bit-Length Dedicated Counter (Method 1)" 이 `rand_a` 를 카운터로 쓴다).
- 갈래별 수: 사실 3 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 14-logical-clock

본 것: `2-summary.md` 293줄 · `1-question.md` 114줄 · `3-answer.md` 244줄 = 651줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:50 | 사실 · 문장 | "실무 예: DynamoDB/Riak의 버전 벡터(충돌 감지), Kafka 같은 이벤트 순서 논쟁의 근본 이론(램포트 1978)" → "Amazon Dynamo(2007 논문)·Riak의 버전 벡터(충돌 감지 — AWS의 DynamoDB 서비스는 아니다), Kafka 같은 시스템에서 이벤트 순서를 따질 때 바탕이 되는 이론(램포트 1978)" | 같은 글의 16줄 · 171줄과 어긋났다. Dynamo 논문: "Dynamo uses vector clocks [12] in order to capture causality between different versions of the same object."(<https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf>) · DynamoDB 문서(전역 테이블): "MREC asynchronously replicates writes between Regions and uses last-writer-wins conflict resolution for concurrent updates to an item."(<https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html>) · Riak 문서: "Causal context comes in two forms in Riak: vector clocks and dotted version vectors"(<https://docs.riak.com/riak/kv/latest/learn/concepts/causal-context/index.html>) | 고침 |
| 2-summary.md:248 | 이해 | "순서를 바꾸면 재기동·복구 때 시계가 뒤로 간다" → "… 새 사건이 받은 것과 같은 타임스탬프를 갖는다(시계가 앞으로 나아가지 못한다)" | 정답 2 의 그림과 TODO 5 의 주석: 올리고 합치면 `{A=1}` merge `{A=5,B=2}` = `{A=5,B=2}` — 받은 값과 같아질 뿐 작아지지는 않는다(merge 가 칸마다 max) | 고침 |
| 2-summary.md:233 | 이해 | 측정 표 아래에 "칸이 노드 수보다 하나 많은 것은 측정의 꼴 때문이다 — 허브 하나가 노드 n대에게서 한 번씩 받으므로 허브 자신의 칸까지 n + 1칸이다" 를 더함 | 표가 "노드 2 → 칸 3" 인 까닭이 정리 글에 없었다(정답 4 에는 있다). 원본 테스트 `widthGrowsWithNodes`: `hub` 가 `n0 … n(size−1)` 에게서 받고 `assertEquals(size + 1, hub.width())` | 고침 |
| 2-summary.md:172 · 257 | — | Lamport(CACM 1978) · Fidge(1988) · Mattern(1989) · Kulkarni 외 "Logical Physical Clocks"(2014) | 논문은 열지 않았다. CockroachDB 가 HLC 를 쓴다는 것은 문서로 확인("CockroachDB implements hybrid-logical clocks (HLC) which are composed of a physical component … and a logical component" — <https://www.cockroachlabs.com/docs/stable/architecture/transaction-layer>) | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 둘이 impl(`LamportClock` · `VectorClock`)과 같다 · 테스트 수 17 · 칸 수 3 / 51 / 201 · 워커 다섯 뒤 칸 6 · 재기동한 A 가 `{A=5,B=2}` 를 되받으면 `{A=6,B=2}`(`assertEquals(6L, after.get("A"))`) · `VersionVector.equals` 가 합집합을 돌며 0 칸을 무시한다 · `deadline-propagation` 링크 · `distributed/README.md` 의 `05-logical-clocks`.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 15-crdt

본 것: `2-summary.md` 314줄 · `1-question.md` 132줄 · `3-answer.md` 306줄 = 752줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:42 | 사실 | "협업 문서 편집(Figma/Notion류)" → "협업 문서 편집(Yjs·Automerge 같은 CRDT 라이브러리 — Figma는 CRDT에서 착안했지만 중앙 서버가 최종 상태를 정하므로 '진짜 CRDT는 아니다'라고 밝힌다)" | Figma 블로그 "How Figma's multiplayer technology works": "Figma's tech is instead inspired by something called CRDTs" · "Figma isn't using true CRDTs though. CRDTs are designed for decentralized systems where there is no single central authority to decide what the final state should be."(<https://www.figma.com/blog/how-figmas-multiplayer-technology-works/>) · Yjs README: "Yjs is a CRDT implementation" · Automerge README: "a library which provides fast implementations of several different CRDTs". Notion 은 출처를 열지 않아 뺐다 | 고침 |
| 2-summary.md:81 · 85 | 질문정답 | 그물의 경로 "B를 거쳐서도 오고 C를 거쳐서도 와서 B에서 2가 된다" → "B에게 바로도 오고 C를 거쳐서도 와서 B에서 2가 된다" | 정답 1 의 그림과 원본 테스트 `meshTopologyGivesDifferentAnswers`: `viaB = b.merge(a)`(B 가 A 를 바로 받음) · `viaC = c.merge(a)` · `atB = viaB.merge(viaC)` — B 에 닿는 두 경로는 A → B 와 A → C → B 다. 테스트의 주석 문장이 그대로 옮겨져 있었다 | 고침 |
| 2-summary.md:162 | 이해 | 태그 번호를 안 맞추면 "합친 뒤 넣기가 상대가 이미 쓴 번호를 재사용해서" → 앞에 "같은 노드 이름의 상태가 두 벌(오래된 것과 최신 것) 돌 때, 오래된 쪽이" 를 더함 | 태그가 `노드:번호` 라 노드가 다르면 번호가 같아도 겹치지 않는다 — 겹치는 전제가 빠져 있었다. 원본 테스트 `tagsMustNotBeReusedAfterMerging` 의 주석: "같은 노드 이름의 상태가 두 벌 돌아다니는 상황이다. 한 벌은 오래됐고 한 벌은 최신인데, 오래된 쪽에 최신 것을 합친다." | 고침 |
| 2-summary.md:215, 3-answer.md:264 | 이해 | "34번 의존성 해석기" → "data-structure 34번 의존성 해석기" | 13 과 같은 꼴 — 이 영역에는 34번이 없다 | 고침 |
| 2-summary.md:235, 1-question.md:125 | 구조 | 장애 2 의 제목 "복제본을 복제했더니 카운트가 줄어든다" 와 질문 11 "좋아요 수가 줄어드는 이유" — `GCounter` 의 값은 내려가지 않고, 일어나는 일은 "한쪽의 증가가 사라져 실제보다 적게 보인다" 다(현상 줄은 그렇게 적는다) → 제목과 질문을 "실제보다 적다" 로 맞추는 안 | 질문의 글이라 고치지 않았다 | 제안 |
| 2-summary.md:194 · 196 | — | LSM 의 툼스톤을 맨 아래 단계에서 버린다 · Automerge "JSON 문서 CRDT" · Akka Distributed Data | 열지 않았거나(RocksDB · Akka) 받은 README 에 그 대목이 없었다(Automerge) | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 셋이 impl(`NaiveCounter` · `GCounter` · `OrSet`)과 같다 · 테스트 수 21 · 한 번 8 · 두 번 13 · 그물에서 2 · 무작위 100회의 답 55 · 넣고 빼기 100번에 태그 200(`tagCount()` — 넣은 태그 100 + 지운 태그 100) · Redis 문서("Active-Active databases only use conflict-free replicated data types (CRDTs)" — <https://redis.io/docs/latest/operate/rs/databases/active-active/>) · Almeida · Shoker · Baquero "Delta State Replicated Data Types"(<https://arxiv.org/abs/1603.01529>) · Shapiro 외 "Conflict-free Replicated Data Types"(Inria HAL 의 서지로 제목 대조) · Yjs 가 YATA 를 구현한다(README).
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 03 의 합과 다음 묶음이 알아야 할 것

- 합: 본 줄 3,517 · 사실 7 · 질문정답 4 · 낡음 0 · 이해 7 · 문장 2 · 구조 제안 5 · 확인하지 못함 5.
- **원본 README 의 수가 테스트의 수와 다른 곳**이 나왔다(13 의 496 — 테스트는 씨앗 고정이라 506). 원본 과제 폴더에 남아 있는 테스트 출력과, 씨앗이 고정된 난수는 스크립트로 옮겨 다시 센 값을 README 의 수와 맞대어 본다.
- **원본 주석의 풀이가 식과 어긋나는 곳**이 또 나왔다(13 의 "41비트를 넘기면 노드 자리를 침범" — 시각은 윗자리라 부호 비트로 넘친다 · 11 의 "갱신이 토큰을 올리면 낡은 쓰기가 통과" — 거절되는 것은 같은 점유의 쓰기다). 비트 식 · 토큰 비교는 작은 스크립트로 옮겨 극단 값을 넣어 본다.
- **다른 상자를 가리키는 번호**("15번 B-트리" · "12번 스킵 리스트" · "34번 의존성 해석기")는 원본 과제의 data-structure 상자 번호다 — 이 영역의 번호와 겹치면 "data-structure" 를 앞에 붙인다. 16 뒤의 주제에도 있을 것이다.
- 다른 영역에 알릴 것: `cs/distributed/05-logical-clocks/2-summary.md` 273줄의 "참고" 가 14 의 "실무 예: DynamoDB/Riak의 버전 벡터" 를 어긋난 원본으로 인용한다 — 이번에 그 줄을 바로잡았으니 그 참고도 맞춰야 한다.

## 묶음 04 (2026-12-23)

기준 `origin/main` a6b11ef7(앞 묶음들의 커밋 위에서 이어 함). 주제는 넷(16 ~ 19 — 이 영역의 마지막 번호 주제)이고, 넷 모두 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 네 주제 모두 제목 줄의 diff 가 비어 있고, 질문 · 정답의 번호와 수(13 · 12 · 11 · 15) · 파일 목록이 `origin/main` 과 같다. `1-question.md` 는 네 주제 모두 고치지 않았다. 원본 과제의 impl 과 테스트를 따로 복사해 JDK 21.0.5 로 돌렸다(16 ~ 19 차례로 19 · 18 · 17 · 15, 실패 · 건너뜀 0) — 글의 수는 그 출력과 맞대었고, 원본 주석의 풀이가 의심스러운 곳은 impl 을 한 줄만 바꾼 변형을 만들어 돌려 보았다. 뼈대(TODO 상태)의 "N개 중 M개가 실패한다" 는 돌리지 않았다. 받아 둔 출처 원문과 스크립트는 저장소에 싣지 않았다.

### 16-event-sourcing

본 것: `2-summary.md` 348줄 · `1-question.md` 146줄 · `3-answer.md` 300줄 = 794줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:215 · 218, 3-answer.md:42 · 244 | 사실 | 스레드 8개 × 50번에 "성공 400건·충돌로 거절 146건이 나온다" → "146건 나왔다(README의 측정 — 충돌 수는 돌릴 때마다 다르다)" + 정리 글에 "같은 테스트를 JDK 21.0.5로 열한 번 다시 돌리니 59\~129건" 한 줄 | 테스트 `concurrentAppendsNeverLoseEvents` 는 실제 스레드 8개가 겨루므로 충돌 수가 정해져 있지 않다(단언은 성공 400 · 잔액 400 · 버전 401 뿐). 다시 돌린 열한 번: 59 · 64 · 70 · 78 · 78 · 84 · 92 · 99 · 105 · 129 · 129, 성공은 늘 400. 원본 과제에 남아 있는 예전 출력은 119, README 는 146 | 고침 |
| 2-summary.md:106 | 질문정답 | 버전 검사 없이 붙이면 "순서가 뒤엉킬 뿐이고, 접은 상태가 틀린다" 뒤에 예 한 줄을 더함 — "둘이 똑같이 잔액 1000을 보고, 한쪽이 900 출금을 붙인 뒤 다른 쪽이 1000 출금을 그대로 붙이면 접은 잔액이 -900" | 질문 1 의 "정확히 무엇이 잘못되는가" 의 답(검증을 통과한 적 없는 상태)이 정답에만 있었다. 같은 차례로 `EventStore.append` 를 "지금 버전" 으로 두 번 부르면 사건 넷이 그대로 남고 접은 잔액이 -900(스크립트로 확인) | 고침 |
| 2-summary.md:145 | 이해 | "계좌를 닫고 같은 번호로 다시 열면(… 스트림이 실제로 생긴다)" 뒤에 "이 구현의 `open`은 닫힌 계좌도 '이미 있는 계좌'로 거절하므로, 이런 스트림은 서비스를 거치지 않고 저장소에 바로 붙이는 경로(스트림 이름을 다시 쓰는 마이그레이션 등)에서 생긴다" 를 더함 | 같은 글의 "같은 계좌를 두 번 열면 거절해야 한다" 와 맞부딪혀 보였다. `AccountService.open` 은 `state.exists()`(계좌 id 가 있음)면 거절한다 — 열고 · 넣고 · 닫은 뒤 `open` 을 부르면 "이미 있는 계좌다"(돌려 확인). 테스트 `openedResetsTheState` 도 저장소에 직접 붙이고, 주석이 "스트림 이름을 재사용하는 마이그레이션" 을 든다 | 고침 |
| 2-summary.md:248 | 낡음 | "실제 시스템 — EventStoreDB" → "KurrentDB(옛 이름 EventStoreDB)" | 공식 저장소 README: "Event Store – the company and the product – are rebranding as Kurrent." · "EventStoreDB will be referred to as KurrentDB"(<https://github.com/kurrent-io/KurrentDB>) | 고침 |
| 2-summary.md:286 | 구조 | 장애 3 의 "(정답 6번 참고)" — 정리 글이 정답 파일을 가리킨다 → 같은 글의 「동작 — 낙관적 잠금」 절을 가리키는 안 | 규칙 글은 세 파일을 섞지 않게 한다. 가리킴말만이라 고치지 않았다 | 제안 |
| 2-summary.md:16 · 49 · 51 · 248 | 구조 | git 비유가 네 곳에 나오고 그 가운데 한 곳(49줄 "현재 코드는 재생 결과")만 틀린 채 남아 아래의 "⚠ 정정" 상자가 바로잡는다 → 49줄을 16줄의 말로 맞추고 상자를 없애는 안 | 글의 큰 줄기와 상자의 꼴이라 고치지 않았다 | 제안 |
| 2-summary.md:321 | — | Kleppmann 『DDIA』 1판 11장 "Stream Processing" · Axon Framework | 책과 Axon 문서는 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 셋이 impl(`EventStore` · `AccountProjection` · `AccountService`)과 같다 · 테스트 수 19 · 재생 결과 −4000 · 사건 4개 · "기대 1, 실제 2" · 접기 횟수 10 / 100 / 1,000 / 10,000 · 스냅샷 뒤 501개 · Fowler "Event Sourcing" 의 날짜("12 December 2005" — <https://martinfowler.com/eaaDev/EventSourcing.html>) · Pro Git 의 "Git Objects" 절(<https://git-scm.com/book/en/v2/Git-Internals-Git-Objects>).
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 17-timeseries

본 것: `2-summary.md` 330줄 · `1-question.md` 135줄 · `3-answer.md` 271줄 = 736줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:114–115, 3-answer.md:100–101 | 사실 | 이미 접힌 구간의 값을 넣으면 "같은 값이 두 번 세어지거나 요약이 두 갈래로 나뉜다" → "이미 접힌 자리에 가는 버킷이 다시 생겨 같은 구간의 요약이 두 갈래로 나뉘고, 이미 접어 둔 구간의 답이 뒤늦게 달라진다" + "원본의 '두 번 세어진다' 는 이 구현에서 일어나지 않는다" | `record` 의 버리는 줄만 뺀 변형을 돌림: `record(0,1)` → 3시간 뒤 `rollUp` → `record(0,999)` 뒤 `summarize(0,1h)` 는 2개(값 1 과 999 가 한 번씩), 가는 `{0: 1개}` · 굵은 `{0: 1개}`, 다시 `rollUp` 하면 굵은 `{0: 2개}`. `summarize` 는 가는 쪽과 굵은 쪽을 한 번씩만 더하고 `rollUp` 은 합친 뒤 가는 쪽에서 지우므로 한 값이 두 번 들어갈 길이 없다. 질문 글의 TODO 인용은 원문이라 그대로 두었다 | 고침 |
| 2-summary.md:163–164, 3-answer.md:114–115 | 사실 | 컷오프에 걸린 버킷을 접으면 "그 버킷으로 늦게 도착하는 값이 버려지기 시작한다(lateDrops 증가)" → "README 는 그렇게 적지만, 이 구현의 `record` 는 시각만 보므로 아직 보존 기간 안의 값은 버려지지 않고 방금 접힌 자리에 가는 버킷을 다시 만든다" | `headMap(cutoff, true)` 로 바꾼 변형: 지금 = 1시간 1분에 `rollUp` 하면 1분 버킷까지 접힘 → `record(1분 30초, 7)` 뒤 `lateDrops` 0, 가는 `{60000: 1개}` 가 새로 생김. `record` 의 버리는 조건은 `at < now − retention` 하나뿐이다 | 고침 |
| 2-summary.md:116–117 | 이해 | "버릴지는 시각만으로 정한다(`at < 지금 - 보존기간`) — 그 구간이 실제로 접혔는지는 보지 않는다 … 컷오프에 걸려 아직 안 접힌 버킷의 값도 이 선보다 앞이면 버려진다" 를 더함 | 전체 흐름의 "at 이 이미 접힌 구간이면 버림" 과 코드의 조건이 다르다. 원래 impl 로 지금 = 1시간 1분 30초에 `record(1분 10초, 9)` 를 넣으면 1분 버킷이 아직 가는 쪽에 있는데도 `lateDrops` 1 | 고침 |
| 2-summary.md:170 | 사실 | 배수가 아니면 "굵은 버킷 하나가 가는 버킷 여럿에 걸쳐, 접을 때 값이 두 굵은 버킷에 나뉘어 들어가 합계가 틀린다" → "가는 버킷 하나가 굵은 버킷 둘의 경계에 걸친다 — 버킷은 통째로만 합칠 수 있어 그 값이 한쪽 굵은 버킷에 몰려 들어가고, 굵은 버킷마다의 합계가 틀린다" | 굵은 버킷이 가는 버킷 여럿을 담는 것은 배수일 때도 같다. `rollUp` 은 `bucketStart(start, coarse)` 한 곳에 통째로 합친다 — 가는 60초 · 굵은 90초면 가는 `[60,120)` 이 굵은 `[0,90)` 에 통째로 들어가 90 ~ 119초의 값이 옆 칸에 실린다(전체 합은 그대로). 정답 2 의 풀이와 같은 뜻으로 맞춤 | 고침 |
| 2-summary.md:45 | 사실 | "실무 예: Prometheus·InfluxDB의 다운샘플링/보존 정책" → "InfluxDB의 다운샘플링·보존 정책, Prometheus의 보존 기간(다운샘플링은 Thanos 같은 바깥 구성요소가 한다)" | 같은 글 16줄과 어긋났다. Prometheus 의 storage 문서에는 보존(`--storage.tsdb.retention.time` · `.size`)만 있고 "downsampl" 이 한 번도 없다(<https://github.com/prometheus/prometheus/blob/main/docs/storage.md>) · Thanos: "Compactor is also responsible for downsampling of data."(<https://github.com/thanos-io/thanos/blob/main/docs/components/compact.md>) · InfluxDB v2 문서: "In previous versions of InfluxDB, continuous queries filled this role."(<https://github.com/influxdata/docs-v2/blob/master/content/influxdb/v2/process-data/common-tasks/downsample-data.md>) | 고침 |
| 3-answer.md:225 | 질문정답 | "원본의 '19번 확률적 집계' 는 … 현재 저장소의 19번은 graceful-shutdown 이다 — 원본의 낡은 참조로 보인다" → "이 영역의 19번이 아니라 data-structure 상자의 19번 — `data-structure/19-probabilistic-counting` 이다" | 낡은 참조가 아니라 다른 상자의 번호다 — 원본 과제의 data-structure 19번이 `19-probabilistic-counting`, 32번이 `32-inverted-index` 이고 이 저장소에도 같은 폴더가 있다 | 고침 |
| 2-summary.md:207 · 269 · 306, 3-answer.md:46 · 232 | 이해 | "32번 역색인" · "19번 확률적 집계" · "32-inverted-index" → 앞에 "data-structure" 를 붙임 | 이 영역의 19번은 graceful-shutdown 이고 32번은 없다 | 고침 |
| 2-summary.md:100 | 이해 | "지금이 3시간째. [0,1h)는 이미 접혔다" → "[0,2h)는 이미 접혔다" | 바로 아래 그림의 굵은 버킷이 `[0h] [1h]` 둘이다. 보존 1시간에 지금이 3시간이면 컷오프는 2시간 | 고침 |
| 2-summary.md:246, 3-answer.md:268 | 이해 | "버킷 수 = 시계열 수 × 버킷 수" → "전체 버킷 수 = 시계열 수 × 시계열 하나의 버킷 수" | 같은 낱말이 양쪽에 있어 뜻이 통하지 않았다 | 고침 |
| 2-summary.md:207 | 이해 | "버킷은 TreeMap에서 시각으로 바로 찾는다" 뒤에 "(가는 버킷 쪽 — 이 구현은 굵은 버킷을 전부 돌며 겹치는지 본다)" 를 더함 | `summarize`: 가는 쪽은 `fine.subMap(from, true, to, false)`, 굵은 쪽은 `coarse.entrySet()` 을 전부 돈다 | 고침 |
| 1-question.md:6번(둘째 줄) | 구조 | "전부 훑는 베이스라인은 32번 역색인의 무엇과 같은 자리인가?" → "data-structure 32번 역색인" 으로 적는 안 | 질문의 글은 틀린 사실이 아니라 고치지 않았다(정답에서 상자를 밝혔다) | 제안 |
| 2-summary.md:273 | 구조 | 분위수 카드의 "인덱스를 한 칸 틀리면 1분위가 한 바퀴 돌아 최소가 나온다" — `q × 개수` 로 잡으면 먼저 범위를 벗어나고, 나머지 연산으로 감쌌을 때에만 한 바퀴 돈다(정답 1 에만 있다) → 카드에 그 전제를 한 마디 넣는 안 | 원본 TODO 의 문장이고 질문 1 이 묻는 대목이라 카드는 그대로 두었다 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 넷이 impl(`RawSeries` · `RollingSeries`)과 같다 · 테스트 수 18 · 86,400점 대 24버킷(가는 0 · 굵은 24) · `60개 평균 100.0 (0.0 ~ 6000.0)` · 원본의 중앙값 0 · 중앙값 1 / 100 / 전체 1 · 두 중앙값의 평균 50.5 · 평균 100(1개) + 평균 0(4개) = 20 · 앞 10분을 물으면 60개 · 600점을 훑음 · `bucketStart(-1, 1분) = -1분` · Graphite whisper("Whisper allows for higher resolution (seconds per point) of recent data to degrade into lower resolutions for long-term retention" — <https://github.com/graphite-project/whisper>) · RRDtool("New values are written to the Round Robin Archive in, you guessed it, a round robin manner." — <https://oss.oetiker.ch/rrdtool/doc/rrdtool.en.html>) · t-digest("can be used with map-reduce very easily because digests can be merged" — <https://github.com/tdunning/t-digest>) · HdrHistogram `add`("Add the contents of another histogram to this one." — <https://github.com/HdrHistogram/HdrHistogram>).
- 갈래별 수: 사실 4 · 질문정답 1 · 낡음 0 · 이해 5 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 18-blockchain

본 것: `2-summary.md` 305줄 · `1-question.md` 132줄 · `3-answer.md` 270줄 = 707줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:10–11 · 41, 3-answer.md:39–40 | 사실 | 맨 위 그림 "#1 의 내용을 고치면 … '#2 부터 깨짐'" · "블록 5 의 내용을 고친다 … 검사하면 '#6 부터 깨짐'" → "저장된 해시를 그대로 뒀으면 그 칸부터(#1 · #5), 해시까지 고쳤으면 다음 칸부터(#2 · #6)". 정답 1 에도 같은 말을 한 줄 더함 | 같은 글의 「검사」 절과 어긋났다("3번 칸의 내용만 고쳤다: #3 부터 깨짐"). `verify` 는 칸마다 앞 해시보다 먼저 `sha256(payload)` 와 저장된 해시를 견준다. 다시 돌린 출력: "3번 칸을 고쳤더니: #3 부터 깨짐: 내용과 해시가 안 맞는다" · "3번 칸의 해시까지 고쳤더니: #4 부터 깨짐: 앞 해시가 안 맞는다" | 고침 |
| 2-summary.md:198–199, 3-answer.md:187–189 | 사실 | nonce 넘침 "난이도가 높으면 실제로 도달할 수 있다" · "long 이 오버플로하면 음수로 돌아 같은 nonce 들을 다시 도는 무한 루프" → "이 구현의 nonce 는 `long` 이고 난이도 상한이 6(평균 16^6 ≈ 1,678만 번)이라 2^63 에는 닿지 않는 방어 코드다 — 원본 TODO 의 말은 nonce 가 32비트일 때의 이야기(난이도 8 의 평균 16^8 = 2^32 번이 `int` 의 끝 2^31 을 넘는다)" | impl: `long nonce` · 생성자가 `difficulty > 6` 이면 던진다 · 넘치면 `Long.MIN_VALUE` 부터 음수를 지나가므로 "같은 nonce 를 다시 돈다" 도 2^64 번 뒤의 일이다. 16^6 = 16,777,216 · 16^8 = 4,294,967,296 = 2^32 | 고침 |
| 2-summary.md:186 · 189 · 193, 3-answer.md:180 · 221 | 사실 | 측정 표 옆 "한 단계마다 약 16배" · "대략 16배씩 자란다" → "기대값으로 한 단계마다 16배" + "이 측정의 비는 약 19.6배·9.2배·11.9배 — 10칸뿐이라 운에 따라 흔들린다. 200칸으로 늘려도 칸의 내용에 따라 13.4\~20.5배" | 12 → 235 → 2,173 → 25,807 의 비가 19.6 · 9.2 · 11.9 다(다시 돌린 출력이 글의 수와 같다 — 입력이 정해져 있어 매번 같다). 같은 impl 로 200칸: 202 · 3,174 · 49,573 · 778,491 · 12,668,743(비 15.7 · 15.6 · 15.7 · 16.3). 이 한 벌만 보고 처음에는 "200칸이면 15.6\~16.3배로 16에 붙는다" 고 적었으나, 칸의 내용을 스무 가지로 바꿔 200칸씩(난이도 0 ~ 3) 만들면 비가 13.4 ~ 20.5 로 흔들려 그 문장을 바로잡았다 | 고침 |
| 3-answer.md:253 | 낡음 | "(RFC 6962 — Merkle audit proof·consistency proof)" 뒤에 "2021년의 RFC 9162가 6962를 대체했고 audit proof를 inclusion proof라 부른다" 를 더함 | RFC 9162(December 2021): "This document obsoletes RFC 6962." · 2.1.3 "Merkle Inclusion Proofs" · 2.1.4 "Merkle Consistency Proofs"(<https://www.rfc-editor.org/rfc/rfc9162.txt>) · RFC 6962 의 2.1.1 "Merkle Audit Paths" · 2.1.2 "Merkle Consistency Proofs" | 고침 |
| 2-summary.md:16 | 낡음 | "작업 증명이 그 비용을 키운다. 실무 예: … 비트코인·이더리움" → "이더리움(이더리움은 2022년 9월부터 작업 증명 대신 지분 증명을 쓴다 — 칸이 앞 칸의 해시를 담는 구조는 그대로다)" | ethereum.org: "The Merge was executed on September 15, 2022. This completed Ethereum's transition to proof-of-stake consensus, officially deprecating proof-of-work" · 블록 문서의 `parent_hash`("hash of the parent block")(<https://github.com/ethereum/ethereum-org-website/tree/dev/public/content>) | 고침 |
| 2-summary.md:183 | 이해 | "난이도 0: 12회" 옆에 "10칸 + 제네시스 2회(부모 생성자에서 한 번, 난이도를 넣어 다시 한 번)" 를 더함 | 10칸에 12회인 까닭이 정리 글에 없었다. 테스트 `zeroDifficultyMeansNoWork`: `assertEquals(chain.size() + 1, chain.hashCalls())` 와 그 주석 | 고침 |
| 2-summary.md:166 | 이해 | 작업 증명 그림(nonce=2 에서 "00c…") 앞에 "(아래의 nonce와 해시 값은 설명용 예시)" 를 더함 | 규칙 글: 설명용으로 든 수치는 "(예시)" 를 붙인다. 난이도 2 는 평균 256번이 든다 | 고침 |
| 2-summary.md:101 · 286, 3-answer.md:57 · 63 | 이해 | "05번 해시맵" · "27번 머클 트리" → 앞에 "data-structure" 를 붙임 | 이 영역의 05번은 backpressure 이고 27번은 없다 | 고침 |
| 1-question.md:1번(둘째 줄) | 구조 | "블록 5의 내용을 고치면 왜 블록 6에서 티가 나는가?" — 이 구현의 검사는 5번에서 먼저 잡는다 → "블록 5의 내용과 해시를 고치면 왜 블록 6에서 티가 나는가?" 로 바꾸는 안 | 사슬의 원리를 묻는 질문으로는 통하고 정답에서 풀었으므로 질문의 글은 그대로 두었다 | 제안 |
| 1-question.md:5번(둘째 줄) · 1번(여섯째 줄) | 구조 | "27번 머클 트리" · "05번 해시맵" → "data-structure" 를 붙이는 안 | 질문의 글이라 고치지 않았다 | 제안 |
| 2-summary.md:275 | — | Haber & Stornetta(Journal of Cryptology, 1991)가 "해시 사슬로 문서 시점을 증명한 원형" | 논문은 열지 않았다. 비트코인 백서가 인용한다는 것은 확인("[3] S. Haber, W.S. Stornetta, "How to time-stamp a digital document," In Journal of Cryptology, vol 3, no 2, pages 99-111, 1991." — <https://bitcoin.org/bitcoin.pdf>) | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 넷이 impl(`HashChain` · `ProofOfWorkChain`)과 같다 · 테스트 수 17 · 1000칸에 1,001회 · 500번부터 501회 · 12 / 235 / 2,173 / 25,807 · "번호만 99 로 바꿨더니: #2 부터 깨짐" · 검사의 차례(번호 → 내용과 해시 → 앞 해시 → 작업 증명) · 비트코인의 난이도 조정("Every 2,016 blocks … The ideal value is 1,209,600 seconds (two weeks)." — <https://developer.bitcoin.org/devguide/block_chain.html>) · CloudTrail 다이제스트("Each digest file contains … the digital signature of the previous digest file." — <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-digest-file-structure.html>).
- 갈래별 수: 사실 3 · 질문정답 0 · 낡음 2 · 이해 3 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 19-graceful-shutdown

본 것: `2-summary.md` 315줄 · `1-question.md` 140줄 · `3-answer.md` 259줄 = 714줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:126 · 130 · 169 · 309, 3-answer.md:120 · 227–228 | 사실 | "`terminationGracePeriodSeconds`는 SIGTERM 뒤 SIGKILL까지의 유예" → "종료가 시작된 때부터 SIGKILL까지의 유예다 — `preStop`이 돌기 전부터 센다". 정리 글의 실제 시스템 줄 · SIGTERM 카드에도 같은 뜻을 넣고, readiness 풀이에 "삭제로 종료가 시작된 Pod는 probe와 상관없이 EndpointSlice에서 `ready`가 false로 바뀐다 — Service에 `publishNotReadyAddresses`를 켠 경우는 예외" 를 더함. 오케스트레이터 풀이 셋(2-summary.md:130 · 309, 3-answer.md:120)의 "SIGTERM 뒤 유예 시간이 지나면" 도 같은 뜻으로 맞춤 | Kubernetes 문서(Container Lifecycle Hooks): "The Pod's termination grace period countdown begins before the `PreStop` hook is executed" · "This grace period applies to the total time it takes for both the `PreStop` hook to execute and for the Container to stop normally."(<https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/>) · Termination of Pods: "Terminating endpoints always have their `ready` status as `false`"(<https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/>) · 예외는 EndpointSlice API 의 `ready` 주석: "this can be overridden in some cases, such as when the associated Service has set the publishNotReadyAddresses flag"(<https://github.com/kubernetes/api/blob/master/discovery/v1/types.go>). 같은 글의 장애 2("유예 시간 ≥ 전파 대기 + 배수 기한 + 여유")는 이미 이 뜻이다 | 고침 |
| 2-summary.md:199, 3-answer.md:175–176 | 사실 | 기한 표의 "400ms -> 3건 잃음 <- 평균쯤으로 잡아도 잘린다" → "요청 시간(500ms)보다 짧으면 셋 다 잘린다". 정답 6 의 "400ms 에서도 3건을 그대로 잃는 것이 그 증거다" → "이 측정은 요청 셋이 모두 500ms 라, 그보다 짧은 400ms 에서는 3건을 전부 잃는다" + "평균보다 오래 걸리는 요청이 대략 절반(분포가 치우치면 달라진다)" | 테스트 `aGenerousDeadlineLosesNothing`: 요청 셋이 모두 500ms 시점에 끝난다 — 400ms 는 평균(500ms)이 아니라 그보다 짧은 값이고, 잃는 것은 절반이 아니라 전부다. "평균이면 절반" 은 README 의 일반론이라 한정어만 더했다 | 고침 |
| 2-summary.md:169 | 낡음 | "Spring Boot `server.shutdown=graceful`" 뒤에 "(3.4부터는 이 값이 기본이고 끄려면 `immediate`)" 를 더함 | Spring Boot 문서: "Graceful shutdown is enabled by default with all three embedded web servers" · "To disable graceful shutdown, configure the `server.shutdown` property … `immediate`"(<https://github.com/spring-projects/spring-boot/blob/main/documentation/spring-boot-docs/src/docs/antora/modules/reference/pages/web/graceful-shutdown.adoc>) · 3.4 릴리스 노트: "Graceful shutdown of the embedded web server … is now enabled by default."(<https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.4-Release-Notes>) | 고침 |
| 2-summary.md:114–115 | 이해 | 「우아한 종료」 절의 전 상태는 처리 중 3건(`r1, r2, r3`)인데 후 상태의 보고가 "300ms 기다려 10건 완료" → "…ms 기다려 3건 완료 (거절 n)" + "(처리 중 10건으로 잰 README 의 측정에서는 '300ms 기다려 10건 완료')" | 한 걸음씩 따라가는 그림의 앞뒤 건수가 달랐다. 10건 · 300ms 는 다른 테스트(나란히 비교)의 출력이다 | 고침 |
| 2-summary.md:240 | 구조 | 장애 2 의 "증상은 정답 7번의 '신호를 못 받은 경우'와 같다" — 정리 글이 정답 파일을 가리킨다 → 같은 글의 「한계」 절을 가리키는 안 | 16 의 "정답 6번 참고" 와 같은 꼴 | 제안 |
| 네 주제의 2-summary.md 끝 「관련 주제·근거」 · 「관련 자료」, 19 의 3-answer.md 끝 | 구조 | 원본 과제의 절대 경로(개인 PC 의 홈 폴더)가 본문에 적혀 있다 → 저장소 이름과 상대 경로만 남기는 안 | 이 저장소는 공개다. 01 ~ 15 에도 같은 줄이 있고 영역 전체의 꼴이라 이번에 손대지 않았다 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 코드 넷이 impl(`AbruptServer` · `GracefulServer`)과 같다 · 테스트 수 15 · "0ms 기다렸는데 10건이 남았다" · "300ms 기다려 10건 완료" · 기한 100 / 400 / 600ms 에 3 / 3 / 0건 · 누적 완료 5 에 보고된 완료 3 · 배수 중 100건 거절 · 처리 중 집합이 `LinkedHashSet` + `synchronized` · 쿠버네티스 유예의 기본 30초("The default `terminationGracePeriodSeconds` setting is 30 seconds.") · `preStop` 이 SIGTERM 보다 먼저("the hook must complete before the TERM signal to stop the container can be sent") · PID 1("A process running as PID 1 inside a container is treated specially by Linux: it ignores any signal with the default action." — <https://github.com/docker/cli/blob/master/docs/reference/commandline/container_run.md>) · Go `http.Server.Shutdown`("Shutdown gracefully shuts down the server without interrupting any active connections. Shutdown works by first closing all open listeners, then closing all idle connections") · Java `ExecutorService.shutdown`("This method does not wait for previously submitted tasks to complete execution. Use `awaitTermination` to do that.") · `reliability/14-graceful-shutdown` 의 Spring Boot 3.3 / 3.4 기본값 풀이와 어긋나지 않음.
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 묶음 04 의 합과 다음 묶음이 알아야 할 것

- 합: 본 줄 2,951 · 사실 10 · 질문정답 2 · 낡음 4 · 이해 10 · 문장 0 · 구조 제안 8 · 확인하지 못함 2.
- **원본 주석이 "이렇게 하면 이런 일이 난다" 고 적은 곳은 impl 을 그 한 줄만 바꿔 돌려 본다.** 17 의 둘(늦은 값을 안 버리면 "두 번 세어진다" · 일찍 접으면 "버려지기 시작한다")은 돌려 보니 일어나지 않았다 — 변종 실험의 결과(테스트가 잡는다)와 주석의 풀이(왜 잡히나)는 다른 것이다.
- **스레드가 겨루는 측정의 수는 한 번의 값이다**(16 의 충돌 146 — 다시 돌리면 59 ~ 129). 입력이 정해진 측정(18 의 해시 횟수 · 17 의 버킷 수)은 다시 돌려도 같다. 글이 "나온다" 고 단정한 수가 어느 쪽인지 테스트를 읽어 가른다.
- **작은 표본의 비를 이론값으로 적은 곳**(18 의 "약 16배" — 10칸의 비는 9.2 ~ 19.6)은 표본을 키우고 입력도 여러 벌로 바꿔 돌려 얼마나 흔들리는지 보고(200칸 한 벌은 우연히 16 에 붙었지만 스무 벌은 13.4 ~ 20.5 였다), 글에는 "기대값" 과 "이 측정의 비" 를 갈라 적는다.
- 이 영역의 번호 주제는 19 로 끝난다. 남은 것은 번호 없는 셋(`deadline-propagation` · `failure-at-scale` · `failure-modes`)이다.
- 다른 영역에 알릴 것: `cs/systems/event-sourcing/2-summary.md` 350줄의 "EventStoreDB, Axon 등" — 제품 이름이 KurrentDB 로 바뀌었다(16 과 같은 사실).
