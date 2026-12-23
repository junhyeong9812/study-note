# 학습 글 검증 기록 — cs/distributed

- 무엇을: `cs/distributed/` 의 주제를 다섯씩 묶어 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다. 고칠 것은 고치고, 절의 차례 · 제목처럼 학습 기록이 붙는 자리는 손대지 않고 제안으로 남겼다.
- 어떻게: 글이 근거로 든 1차 출처(RFC · 논문 · 공식 문서 · 공식 저장소)를 2026-12-23 에 `curl` 로 직접 받아 글의 문장과 맞춰 보았다. 요약 도구로 본 출처는 없다. 받아 둔 원문은 저장소에 싣지 않았다. 실험 기록은 다시 돌리지 못했고(이 환경에는 Java 21 · 컨테이너가 없다) 출력의 수를 손으로 다시 계산해 "관찰" 줄과 맞춰 보았다.
- 지킨 것: 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록은 `origin/main` 과 같다(주제마다 기계로 확인). `metadata.md` 는 건드리지 않았다.

## 묶음 01 (01 ~ 05)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다.

### 01-why-distributed-and-fallacies

본 것: `2-summary.md` 262줄 · `1-question.md` 18줄 · `3-answer.md` 78줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:133` | 문장 | "절댓값은 호스트 부하에 따라 컸지만 순서와 수십 배 차이는 같았다). 순서(…)는 같았다." → "절댓값의 폭은 호스트 부하에 따라 더 컸지만 수십 배 차이는 같았다). 순서(…)는 여섯 번 모두 같았다." | "부하에 따라 컸지만"이 뜻이 통하지 않고 "순서는 같았다"가 한 줄에 두 번 나온다. 뒤에 돌린 값은 아래 끝이 비슷하고(`MGET` 1.4 → 1.3 ms) 위 끝이 커졌으니(1.9 → 3.6 ms) "폭"이 컸다고 적는다. 실행은 세 번씩 두 차례, 모두 여섯 번이다. 수는 그대로 | 고침 |
| `2-summary.md:140-147` | 구조 | 삼각형 그림에서 "캐시가 최신인지 물어봐야 한다"가 내결함성 – 성능 변에 붙어 있다. 강의 노트와 정답 8번은 이것을 일관성의 예로 든다 — 그림의 두 라벨을 "내결함성: 복제본에 보낸다 / 일관성: 캐시가 최신인지 묻는다"처럼 꼭짓점 곁으로 옮기는 안 | MIT 6.5840 L1 노트 "Fault tolerance and consistency require communication / e.g., send data to backup server / e.g., check if cached data is up-to-date" <https://pdos.csail.mit.edu/6.824/notes/l01.txt> | 제안 |

출처로 맞춰 본 것(모두 글과 같음): 6.5840 L1 노트(분산의 이유 넷 · 어려움 넷 · 세 목표) · L2 RPC 노트("Client never sees a response" · "does *not* know if the server saw the request") · nighthacks 의 여덟 목록 · 위키백과(1994 일곱 · "Around 1997" Gosling · Joy 와 Lyon 의 넷 · "stall or infinitely wait") · Java 21 `HttpRequest.Builder.timeout`("the same as setting an infinite Duration, i.e. block forever") · `HttpClient.Builder.connectTimeout`("In the case where a new connection needs to be established") · `URLConnection.setReadTimeout`("A timeout of zero is interpreted as an infinite timeout") · JDK 21 `java.security`(보안 관리자가 없으면 30초 · `networkaddress.cache.negative.ttl=10`) · etcd v3.6 Tuning("continental United States is 130ms … US and Japan is around 350-400ms"). 실험 출력의 계산(55.5 / 1.58 ≈ 35배)도 맞다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 02-system-and-failure-models

본 것: `2-summary.md` 315줄 · `1-question.md` 19줄 · `3-answer.md` 77줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md:28` | 질문정답 | "동기 모델은 현실에서 무한 지연·멈춤이 실제로 생기므로" → "상한을 넘는 지연·멈춤이 실제로 생기므로" | 정리 글 1절은 동기 모델을 "고정된 상한이 있고 … 넘지 않는다"로 정의한다. 동기 모델이 맞지 않는 까닭은 지연이 무한해서가 아니라 상한을 넘어서다 — 정답만 "무한"이라 적어 정리 글과 어긋났다 | 고침 |
| `2-summary.md:22` | 문장 | "락을 쥐었던 클라이언트" → "락을 잡았던 클라이언트" | 낱말 표(hold a lock → 잡는다) | 고침 |
| `2-summary.md:155` | 문장 | "과반의 결정이 본인 판단을 이긴다." → "과반의 결정이 본인 판단보다 앞선다." | 낱말 표(win 의 직역) | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Raft 논문 §5.6("safety must not depend on timing … availability … must inevitably depend on timing" · `broadcastTime ≪ electionTimeout ≪ MTBF`) · 그림 2("Updated on stable storage before responding to RPCs") · Paxos Made Simple §2.4("must use either randomness or real time … safety is ensured regardless of the success or failure of the election") · etcd v3.6 Tuning(100 ms · 1000 ms · "at least 10 times the round-trip time" · 디스크 지연 문단) · etcd v3.6 Runtime reconfiguration("etcd: this member has been permanently removed from the cluster. Exiting.") · etcd v3.6.5 `rafthttp/util.go` 의 `errMemberRemoved` 와 `server.go` 의 두 로그 줄 · `etcd-io/raft` `resetRandomizedElectionTimeout`(`electionTimeout + Intn(electionTimeout)`) · Docker `container pause`("freezer cgroup … the process is unaware") · Akka `PhiAccrualFailureDetector.scala` 의 근사식과 `reference.conf` 의 다섯 기본값 · Cassandra `cassandra.yaml` 의 `# phi_convict_threshold: 8`.

실험 B 의 출력은 근사식에 값을 넣어 다시 계산했다 — 경과 1000 → 0.30 · 1500 → 7.30 · 2000 → 37.6 으로 출력(0.30 · 7.29 · 37.55)과 맞는다. 실험 A 의 관찰(01:01:58.343 → 59.361 = 약 1.0초 · 6 ms 뒤 리더)도 출력과 맞는다.

열지 않은 출처(의심은 없다): DDIA 1판(책) · Dwork 외 1988 · Hayashibara 외 2004 의 원문.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 03-partial-failure-and-timeouts

본 것: `2-summary.md` 299줄 · `1-question.md` 18줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:178` | 문장 | "원자적 삽입(`putIfAbsent`, DB 유일 제약) 하나만 이기게 한다." → "…유일 제약)으로 하나만 성공하게 한다." | 낱말 표(win 의 직역) | 고침 |
| `2-summary.md:73` · `:294` | 낡음 | Idempotency-Key 초안 "마지막 판은 -07 · Expired" → 지금은 -09(2026-11-21) · Active(WG Document) · RFC 아님 | datatracker API `rev: 09` · `expires: 2027-05-25` · 상태 `active` · 새 판 기록 -08(2026-10-22) · -09(2026-11-21) <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/>. **이 두 줄은 `docs/plans/2026-12-23/note-freshness/proposals-cs-01.md` 의 P-01 이 가리키는 줄이라 여기서는 고치지 않았다**(그 제안이 반영된 뒤에 본다) | 제안 |
| `2-summary.md:72` · `:266` · `3-answer.md:72` | 낡음 | Stripe 의 서술을 "API v1 기준"으로 한정하고 "24시간 이상 지난 키는 지울 수 있다" → "자동으로 지운다"로 맞추는 안 | Stripe 문서가 지금은 문장마다 "For API v1"을 붙이고 v2 는 다르게 동작한다고 적는다 — "For API v1, Stripe saves the status code and body of the first request … With API v2, retries don't repeat successful operations." · "For API v1, Stripe automatically removes keys after they're at least 24 hours old." <https://docs.stripe.com/api/idempotent_requests>. 글의 문장이 틀린 것은 아니고(v1 에는 그대로 맞다), 72행이 위 P-01 의 73행과 붙어 있어 병합이 부딪히지 않게 제안으로 남겼다 | 제안 |

출처로 맞춰 본 것(모두 글과 같음): Stripe(255자 · 파라미터가 다르면 오류 · 실행이 시작된 뒤에만 저장 · 동시 실행 충돌은 저장하지 않음) · GitHub 사고 보고서(22:52 UTC · "restored in 43 seconds" · "24 hours and 11 minutes" · "behaved as configured, despite our application tier being unable to support this topology change" · "prevent the promotion of database primaries across regional boundaries") · RFC 9110 §15.5.9(408 "MAY repeat that request") · §15.5.10(409 "resolve the conflict and resubmit") · 6.5840 L2 노트. 실험 B 의 관찰(2182 / 28 ≈ 78배 · 800 / 20000 = 4.00%)은 출력과 맞다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 그 밖의 제안 2(낡음 — 다른 작업의 줄) · 확인하지 못함 0.

### 04-physical-clocks-and-ntp

본 것: `2-summary.md` 327줄 · `1-question.md` 19줄 · `3-answer.md` 76줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:215` | 이해 | "추정 오차는 표마다 정확히 (가는 길 − 오는 길)/2다." → "추정 오차는 표본마다 정확히 …" | 바로 위 실험 출력의 줄은 "표본"이고 표는 하나뿐이다. 여덟 줄 모두 (가는 길 − 오는 길)/2 와 같다(다시 계산) | 고침 |

출처로 맞춰 본 것(모두 글과 같음): RFC 5905 §8 · §10(`NSTAGE 8`) · §11.2.1("originally proposed by Marzullo … but modified") · §11.2.3("PANICT (1000 s) and SHOULD cause the program to exit with a diagnostic message" · "STEPT (125 ms)") · 그림 28 의 풀이("only after the stepout threshold WATCH (900 s)") · 그림 9 · RFC 7519 §4.1.4 – 4.1.5("some small leeway, usually no more than a few minutes") · Cloudflare 보고서(0.2% · 1% 미만 · 102 데이터센터 · 90분 · 06:45 UTC · "does not guarantee monotonicity" · "after a few measurements the smoothed value would eventually become negative" · "forget about current upstream performance") · `clock_gettime(2)` 의 네 시계 · Java 21 `System.nanoTime` · `currentTimeMillis` · Go 1.9 릴리스 노트 · Google Leap Smear(정오 ~ 정오 · 11.6 ppm) · Linux `include/linux/timex.h`(`MAXFREQ 500000` ns/s · `NTP_PHASE_LIMIT` = 16 s) 와 `kernel/time/ntp.c`(초마다 `time_maxerror += MAXFREQ / NSEC_PER_USEC`).

다시 계산한 것(모두 글과 같음): 실험 A 의 이동 평균(−244.8 → −182.1 → −135.3 → −100.2 · `nextLong(-99)`) · 실험 C 의 단순 평균 24.1 · 정답 10번의 구간(−114 ~ +75 ms) · 200 ppm 의 6 ms 와 17초.

곁: RFC 5905 는 본문 표(그림 27)에서 `STEPT` 를 125 ms 로, 부록의 예시 코드에서 `.128` 로 적는다 — 글은 본문 값을 쓴다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 05-logical-clocks

본 것: `2-summary.md` 291줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:205` | 이해 | "재기동 시 저장된 최댓값부터 이어 간다(장애 1)." → "(장애 2)." | 재기동 뒤 시계가 0부터 다시 서는 것은 장애 2 다(장애 1 은 벽시계로 정렬). 같은 글 210행은 같은 일을 "(장애 2)"로 가리킨다 | 고침 |
| `2-summary.md:235` | 이해 | "1번의 진단 SQL에 행이 잡힌다." → "「적용」 3번의 진단 SQL에 행이 잡힌다." | 진단 SQL 은 「적용」의 3번(진단)에 있다. 장애 1 에도, 동작 · 원리 1 에도 SQL 이 없다 | 고침 |
| `2-summary.md:219` | 이해 | "벽클럭 스큐 자체는" → "벽시계의 클럭 스큐 자체는" | 낱말을 바꾸다 남은 깨진 말("벽시계 어긋남" → "벽클럭 스큐") | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Lamport 1978(Clock Condition · "we cannot expect the converse condition to hold" · IR2(b) "greater than or equal to its present value and greater than Tm" · Anomalous Behavior 의 전화 예와 두 방법 · Strong Clock Condition) · Mattern 1989("the structure of causality is represented in an isomorphic way") · Dynamo §4.4("threshold (say 10), the oldest pair is removed … descendant relationships cannot be derived accurately. However, this problem has not surfaced in production") · Riak 문서("In Riak versions 2.0 and later, we recommend using dotted version vectors").

다시 계산한 것(모두 글과 같음): 일곱 사건의 램포트 값 · 벡터 값 · 두 정렬 · 여덟 쌍의 판단 · 무작위 실험의 수(200 × 435 = 87000 · 43678 / 87000 = 50.2% · 39089 / 43678 = 89.5%).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 01 의 합

사실 0 · 질문정답 1 · 낡음 0 · 이해 4 · 문장 4 · 제안 3(구조 1 · 낡음 2) · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다.

### 다른 영역에 알릴 것

- `cs/reliability/13-idempotency/2-summary.md:55` · `:296` 와 `cs/api-design/05-idempotency-keys/2-summary.md:128` · `:346` · `3-answer.md:81` 이 같은 초안을 "-07 · 만료"로 적는다 — 지금은 -09(2026-11-21) · Active.
- `cs/api-design/05-idempotency-keys/3-answer.md:101` 의 "Stripe v1은 24시간 이상 지난 키를 정리할 수 있고" — 지금 문서는 "automatically removes keys after they're at least 24 hours old".
- `cs/ops-patterns/14-logical-clock/2-summary.md:50` 의 "DynamoDB/Riak의 버전 벡터"가 같은 글 16행 · 171행("AWS의 DynamoDB 서비스는 벡터 시계를 쓰지 않는다")과 어긋난다 — `distributed/05` 의 273행이 이 어긋남을 이미 적어 두었다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 근거를 꼼꼼히 달아 사실의 틀림이 드물었다(다섯 주제에서 0). 나온 결함은 **글 안의 가리킴 번호**("장애 1" · "1번의 SQL")와 **낱말을 바꾸다 남은 깨진 말**("벽클럭 스큐") · 정답만의 과장("무한 지연")이었다 — 가리킴말은 가리키는 곳을 하나씩 따라가 본다.
- `docs/plans/2026-12-23/note-freshness/proposals-cs-01.md` 가 `03` · `04` · `33` 의 줄을 가리킨다. 그 제안이 고칠 줄(`03` 의 73 · 294행 · `33` 의 제안 줄)과 바로 붙은 줄은 고치지 않고 제안으로 남긴다.
- 실험 출력은 다시 돌리지 못하니 식을 손으로 넣어 "관찰" 줄과 맞춘다(이번 묶음은 모두 맞았다). IETF 초안 · Stripe 처럼 판이 바뀌는 출처는 날마다 다시 연다.
