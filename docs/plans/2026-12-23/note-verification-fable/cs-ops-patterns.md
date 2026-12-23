# cs/ops-patterns — 학습 글 검증 기록

- 무엇을: `cs/ops-patterns/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 본다.
- 어떻게: 의심되는 사실은 1차 출처(공식 문서 · RFC · 공식 저장소의 소스)를 직접 받아 글자 그대로 대조하고, 수치는 작은 스크립트(Node)로 다시 센다. 원본 과제의 주석 · 테스트를 옮긴 풀이는 그 코드와 맞대어 읽는다. 이 PC 에는 JDK 21 이 없어 원본 과제의 테스트는 다시 돌리지 못했다 — 테스트가 단언하는 수와 글의 수가 맞는지 읽어서 대조하고, 단순한 모형은 스크립트로 옮겨 다시 계산했다.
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
