# 학습 글 검증 기록 — cs/distributed

- 무엇을: `cs/distributed/` 의 주제를 다섯씩 묶어 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다. 고칠 것은 고치고, 절의 차례 · 제목처럼 학습 기록이 붙는 자리는 손대지 않고 제안으로 남겼다.
- 어떻게: 글이 근거로 든 1차 출처(RFC · 논문 · 공식 문서 · 공식 저장소)를 2026-12-23 에 `curl` 로 직접 받아 글의 문장과 맞춰 보았다. 요약 도구로 본 출처는 없다. 받아 둔 원문은 저장소에 싣지 않았다. 실험 기록은 다시 돌리지 않았고(컨테이너를 쓰지 않았고, 기본 경로의 Java 는 8 이다 — `22` 의 Jackson 재생만 따로 있던 JDK 21 로 돌렸다) 출력의 수를 손으로 다시 계산해 "관찰" 줄과 맞춰 보았다.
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

## 묶음 02 (06 ~ 10)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 출처는 모두 2026-12-23 에 `curl` 로 직접 받았고(요약 도구로 본 것 없음) 받아 둔 원문은 저장소에 싣지 않았다. 실험은 다시 돌리지 못했다(컨테이너 · Java 21 없음) — 출력의 수는 손으로, 시뮬레이션 둘은 작은 스크립트로 다시 계산해 맞춰 보았다.

### 06-replication-strategies

본 것: `2-summary.md` 342줄 · `1-question.md` 18줄 · `3-answer.md` 106줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:119` · `:337` · `3-answer.md:100` | 사실 | "가장 바쁜 클러스터 하나에서 … 954건" → "가장 바쁜 클러스터들 가운데 하나에서 … 954건"(119행에는 원문 대목도 붙임) | GitHub 사고 보고서 "For example, one of our busiest clusters had 954 writes in the affected window." <https://github.blog/news-insights/company-news/oct21-post-incident-analysis/> — 원문은 "가장 바쁜 축에 드는 한 클러스터"인데 글은 "가장 바쁜 그 한 클러스터"로 읽혀 원문보다 좁았다. 한 사실 · 세 곳 | 고침 |
| `2-summary.md:185` | 구조 | "*버전*"의 뜻풀이 줄이 "페일오버 없이 계속 쓰고 읽는다" 항목 아래에 매달려 있다 — "버전"이 처음 나오는 183행(읽을 때 옛 판을 버린다) 아래로 옮기는 안 | 뜻풀이가 그 낱말을 쓰는 항목 아래에 있어야 읽는 차례가 맞다(논리) | 제안 |

출처로 맞춰 본 것(모두 글과 같음): Redis replication 문서("it does not turn a set of Redis instances into a CP system with strong consistency: acknowledged writes can still be lost during a failover" · "dramatically reduces the probability of losing a write" · `min-replicas-to-write` 의 "If there are at least N replicas, with a lag less than M seconds, then the write will be accepted" · "best effort data safety mechanism") · `WAIT` 명령 문서("both Sentinel and Redis Cluster will do a best-effort attempt to promote the best replica" · "possible to still lose a write synchronously replicated to multiple replicas") · Cassandra 5.0 Dynamo 절("Write operations are always sent to all replicas, regardless of consistency level" · 읽기 복구와 hinted handoff 는 "only best-effort" · 보장은 Merkle 트리 repair) · Hints("max_hint_window … defaults to 3 h") · Repair("With a default gc grace period of 10 days, repairing every node in your cluster at least once every 7 days") · Dynamo 논문(§4.4 · §4.5 · §4.6 · §4.7 Merkle · §5 read repair · §6 장바구니 병합과 "last write wins") · GitHub 보고서(22:52 UTC · 43초 · Orchestrator 의 서부 승격 · binlog 로 가려내는 중).

다시 계산한 것(모두 글과 같음): LWW 실험의 수(182 − 28 = 154 · 182 − 82 = 100) · 읽기 복구 실험의 어림(R=2 에서 두 곳 다 놓칠 확률 약 1% → 34 / 3000 · 셋째 복제본을 고를 1/3 × 놓칠 10% → 약 100, 출력 108).

열지 않은 출처(의심은 없다): DDIA 1판 5장(책).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 07-consistency-models

본 것: `2-summary.md` 335줄 · `1-question.md` 19줄 · `3-answer.md` 97줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:230` | 이해 | 코드 블록의 주석 "`-consistency=s` 는 직렬화(로컬) 읽기" → "`--consistency=s`"(줄표 둘) | 바로 아래 232행의 명령과 실험 출력은 `--consistency=s` 다. 이 줄은 코드 블록 안의 `# ` 로 시작하는 주석이라 고치면 제목 줄의 기계 확인(`^[-+]#{1,6} `)에 걸린다 — 제목이 아니지만 확인을 비워 두려고 고치지 않았다 | 제안 |

출처로 맞춰 본 것(모두 글과 같음): MIT 6.5840 2026 L8 노트(`put("result", 27)` 예 · 히스토리의 정의 · 예 1 의 점 순서 `Wx1 Rx1 Wx2 Rx2` · 예 3 · 최종 일관성의 이상 목록 · "Amazon's Dynamo; Cassandra" · 서 · 동 해안의 지연 하한) · Jepsen(Sequential 의 Lamport 1979 인용과 "may read arbitrarily stale state. However, once a process A has observed some operation from process B, it can never observe a state prior to B" · Causal 의 점심 예와 "sticky available" · Read Your Writes 의 "does not apply to operations performed by different processes") · Terry 외 1994(§3.1 "Reads within the session may see other Writes that are performed outside the session" · §3.3 "in the ordering of Writes at all servers" · §3.4 "relevant both to the user of a session as well as to users outside the session") · etcd v3.6 API guarantees("etcd ensures durability and strict serializability for all KV api calls" · "serializable, which may access stale data with respect to quorum") · etcd v3.6.5 `server/etcdserver/v3_server.go` 의 로그 문자열 `timed out waiting for read index response (local node might have slow network)` · ZooKeeper 3.9.3 Programmer's Guide(Sequential Consistency · Single System Image · Timeliness "on the order of tens of seconds" · Simultaneously Consistent Cross-Client Views 와 `/a` 의 0 → 1 예 · `sync()`) · Internals("sync is not currently a quorum operation" · "two servers simultaneously think they are the leader" · "an actual quorum operation (e.g., a write) is performed before a read") · Kleppmann 2015("PostgreSQL's SSI provides serializability but not linearizability" · "ZooKeeper by default does not provide linearizable reads").

읽어서 맞춘 것: 판정기 출력 다섯 줄을 정의에 넣어 손으로 다시 판정했다(예 3 은 Rx2 가 끝난 뒤 Rx1 이 시작해 선형화 아님 · 프로세스 순서만 보면 `Wx1 Rx1 Wx2 Rx2` 가 성립). jetcd 예의 API(`Cmp` · `CmpTarget.modRevision` · `Op.put`)는 이름만 대조했고 돌리지 않았다.

열지 않은 출처(의심은 없다): DDIA 1판 9장(책) · Herlihy–Wing 1990 은 받아 두었으나 정의와 지역성은 L8 노트와 맞춰 보는 데 그쳤다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 그 밖의 제안 1(이해) · 확인하지 못함 0.

### 08-cap-and-pacelc

본 것: `2-summary.md` 284줄 · `1-question.md` 19줄 · `3-answer.md` 99줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:38` | 질문정답 | C 의 정의 줄 끝에 덧붙임: "ACID의 C와는 다른 말이다. ACID의 일관성은 트랜잭션에 대한 것이고, 원자적 일관성은 요청/응답 연산 하나하나의 순서에 대한 성질이다(같은 논문 각주 3)." | 질문 1 이 "CAP의 C는 ACID의 C와 같은가?"를 묻는데 정리 글에는 ACID 가 한 번도 나오지 않고 정답(`3-answer.md:10`)에만 있었다. Gilbert–Lynch 2002 각주 3 "database consistency refers to transactions, while atomic consistency refers only to a property of a single request/response operation sequence" <https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf> | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Gilbert–Lynch 2002(§2.2 "every request received by a non-failing node in the system must result in a response" · §2.3 "lose arbitrarily many messages sent from one node to another" · §3.1 정리 1 "in all fair executions (including those in which messages are lost)" · 비동기 모델 "there is no clock, and nodes must make decisions based only on the messages received and local computation" · §4.2 정리 2) · Abadi 2012("The default versions of Dynamo, Cassandra, and Riak are PA/EL" · "cannot achieve full consistency as defined by Gilbert and Lynch, even if R + W > N" · VoltDB/H-Store · Megastore · BigTable/HBase 는 PC/EC · MongoDB 는 PA/EC · PNUTS 는 PC/EL 이고 "PC does not indicate that the system is fully consistent" · 평시 선택은 "applies to systems that replicate data") · Kleppmann 2015(CAP 의 범위 · "neither CP nor AP" · ZooKeeper 사례) · Redis replication 문서 · Kafka 4.1 Broker configs(`unclean.leader.election.enable` 기본 false · `min.insync.replicas` 기본 1 · "NotEnoughReplicas or NotEnoughReplicasAfterAppend") · Kafka 4.1 Eligible Leader Replicas("ELR is enabled by default on new clusters starting 4.1") · GitHub 보고서("30+ minutes of data written to the US West Coast" · "unusable for many users" · "the extended degradation of service was worth ensuring the consistency of our users' data" · "2018 October 22 11:12 UTC All database primaries established in US East Coast again" · 24시간 11분 · 리전 경계를 넘는 승격 금지).

다시 계산한 것(모두 글과 같음): etcd 지연 실험의 p50 차이(0.76 · 0.49 · 0.73 ms → "0.5~0.8ms") · Redis 실험의 거절 시점(`min-replicas-max-lag 10` 에서 t=+12s 부터 거절 · 그 앞의 OK 네 건).

곁: Kafka 문서 사이트는 4.1 쪽에 "older version" 띠를 띄운다 — 글은 판을 "4.1"로 못박아 적었으니 틀린 문장은 없다.

열지 않은 출처(의심은 없다): DDIA 1판 9장(책).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 09-quorums

본 것: `2-summary.md` 283줄 · `1-question.md` 19줄 · `3-answer.md` 107줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:80` | 이해 | "이 가운데 하나를 막는 장치로" → "이 가운데 하나(W 미만에서 실패한 쓰기가 보였다 안 보였다 하는 것)를 막는 장치로" | 위 목록의 다섯 가운데 어느 것인지 적혀 있지 않았다. Cassandra 5.0 Read repair "in 2 successive quorum reads, it's guaranteed the 2nd one won't get something older than the 1st one, and this even if a failed quorum write made a write of the most up to date value only to a minority of replicas" <https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/read_repair.html> | 고침 |
| `2-summary.md:75` | 문장 | "어느 쪽이 이길지 정해야 한다" → "어느 쪽을 남길지 정해야 한다" | 낱말 표(win 의 직역) | 고침 |
| `2-summary.md:136` | 구조 | "[B] … 그 뒤 R=1 읽기를 두 바퀴 돈다"가 읽기 복구 줄(첫 바퀴 R=2)과 어긋나 보인다 — "첫 바퀴는 읽기 복구 줄만 R=2, 둘째 바퀴는 모두 R=1"을 이 줄에 적는 안 | 149행이 뒤에서 풀어 주지만 출력을 읽기 전에 조건이 다 나와야 한다. 실험 코드를 보지 못해 "복구 없음 · anti-entropy 줄의 첫 바퀴가 R=1"은 수(274 / 3000 ≈ 9%)로만 짐작했다 | 제안 |

출처로 맞춰 본 것(모두 글과 같음): Dynamo 논문(§4.5 "R + W > N yields a quorum-like system" · "dictated by the slowest of the R (or W) replicas" · §4.6 "the first N healthy nodes" · §6 "(3,2,2)" · §5 읽기 복구 "at an opportunistic time") · Cassandra 5.0 Dynamo 절(`ANY` "only accepted for write operations") · Read repair(BLOCKING 기본 · NONE 은 "not monotonic quorum reads" · "it may be visible in one read, and then disappear in a subsequent read") · Hints(3시간 · `write_request_timeout: 2000ms`) · Repair(증분 1 ~ 3일 · 전체 1 ~ 3주 · 10일과 7일) · Cassandra Auto Repair("introduced in Cassandra 6.0 via CEP-37 and backported to 5.0.8" · `-Dcassandra.autorepair.enable=true` · 그 뒤에도 스케줄을 따로 켠다) · DataStax Java Driver 4.17 Retries(Unavailable 은 "a maximum of one retry, to the next node in the query plan" · 쓰기 타임아웃은 "only invoked for idempotent statements") · 드라이버 소스 `UnavailableException` 의 형식 문자열 · Kleppmann 2015("sloppy quorums and read repair can lead to tricky edge cases in which deleted data is resurrected") · Abadi 2012.

다시 계산한 것: [D] Merkle 비교 — 다른 잎 17 · 500 · 1000 의 경로가 지나는 안쪽 노드는 27개이고 루트 1 + 2 × 27 = 55 로 출력과 같다. [A] 는 글의 모델(지연 1 ms + 평균 5 ms 지수분포 · W번째 확인에서 읽기 시작 · 먼저 온 R개)을 작은 스크립트로 옮겨 2만 번 돌렸다 — R+W>N 인 셋은 0%, 나머지는 16.5% · 5.7% · 1.8% 로 글의 17.93% · 6.30% · 1.94% 와 차례와 크기가 같다(난수와 시각의 정수 처리가 달라 값은 같지 않다 — 글의 수는 그때의 실행 기록이라 고치지 않았다).

열지 않은 출처(의심은 없다): DDIA 1판 5장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 10-leader-election

본 것: `2-summary.md` 329줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:115` | 사실 | "둘 다 각자의 무작위 타이머(옛 리더의 CheckQuorum 판정, 과반 쪽의 선거 타임아웃)에 달렸기 때문이다." → "두 시각이 서로 다른 타이머에 달렸기 때문이다. 옛 리더의 CheckQuorum 판정은 선거 타임아웃(기본 1초)마다 한 번 도는 고정 주기라 분할이 그 주기의 어디에 걸렸느냐에 달렸고, 과반 쪽의 선출은 무작위 선거 타임아웃에 달렸다(go.etcd.io/raft v3.6.0 `tickHeartbeat`·`resetRandomizedElectionTimeout`)." | 리더의 CheckQuorum 은 무작위가 아니다. `tickHeartbeat` 는 `if r.electionElapsed >= r.electionTimeout { r.electionElapsed = 0; if r.checkQuorum { … MsgCheckQuorum } }` 로 고정된 `electionTimeout` 을 쓰고, 무작위 값(`randomizedElectionTimeout`)은 팔로워 · 후보의 선거에만 쓰인다 <https://github.com/etcd-io/raft/blob/v3.6.0/raft.go>. 실험의 수(분할 02.415 → 물러남 03.936 = 1.52초)는 주기 하나와 둘 사이라 이 풀이와 맞다 | 고침 |
| `2-summary.md:177` | 문장 | "저장할 때 디스크에 남겨야 재시작 뒤에도 되돌아가지 않는다" → "바뀔 때마다 디스크에 남겨야 …" | "저장할 때 남겨야"가 같은 말의 되풀이라 뜻이 통하지 않았다. 같은 줄이 근거로 든 Raft 그림 2 의 영속 상태("Updated on stable storage before responding to RPCs")와 맞춘 말 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): go.etcd.io/raft v3.6.0 `raft.go`(`resetRandomizedElectionTimeout` = `electionTimeout + globalRand.Intn(electionTimeout)` · `becomePreCandidate` 는 term 을 올리지 않는다 · `becomeLeader` 의 `emptyEnt` · 로그 문자열 "stepped down to follower since quorum is not active" · `inLease := r.checkQuorum && …`) · etcd v3.6.5 `server/go.mod`(`go.etcd.io/raft/v3 v3.6.0`) · `server/etcdserver/bootstrap.go`(`CheckQuorum: true` · `PreVote: cfg.PreVote`) · `server/etcdserver/server.go`(`minTTL := time.Duration((3*cfg.ElectionTicks)/2) * heartbeat` · 초로 올림) · `client/v3/concurrency/election.go`(키 = 접두사 + lease ID 의 16진 · `CreateRevision == 0` 일 때만 만드는 txn · 더 작은 create_revision 의 키가 지워지기를 기다림) · etcd v3.6 Tuning("normally around 0.5-1.5x the round-trip time" · "at least 10 times the round-trip time" · "upper limit of election timeout is 50000ms (50s)" · "temporary leader loss" · `ionice` · "should be the same for all members in one cluster") · Kubernetes client-go `leaderelection.go` 의 패키지 주석(오늘의 master 에서도 "does not guarantee that only one client is acting as a leader (a.k.a. fencing)" · "tolerant to arbitrary clock skew, but is not tolerant to arbitrary clock skew rate" · `LeaseDuration` 대 `RenewDeadline` 의 비 — 글의 따옴표와 글자까지 같다) · Raft 논문(그림 3 Election Safety · §5.2 표 갈림 · §9.3 · 그림 2 의 영속 상태) · MIT 6.5840 2026 L4 노트("split brain" · "any two intersect") · L6 노트의 강의 번호 · 원본 `ops-patterns/12` 의 측정(하트비트 1000 ms · 임기 500 ms → 교체 19회).

다시 계산한 것(모두 글과 같음): 실험 A1 의 2회차(kill 47.924 → 리더 48.987 = 1.063초 · 후보 → 리더 6 ms) · 분할 실험의 겹침(03.574 → 03.936 = 0.362초) · 최소 TTL(15틱 × 100 ms = 1.5초 → 2초).

열지 않은 출처(의심은 없다): DDIA 1판 8 · 9장(책) · Hunt 외 2010 의 원문.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 02 의 합

사실 2 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 2 · 제안 3(구조 2 · 이해 1) · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다. 제목 줄 · 질문과 정답의 번호와 수(9 · 10 · 10 · 10 · 9) · 파일 목록은 다섯 주제 모두 `origin/main` 과 같다.

### 다른 영역에 알릴 것(묶음 02)

- GitHub 보고서의 "one of our busiest clusters had 954 writes"를 "가장 바쁜 클러스터 하나"로 옮긴 곳이 더 있다 — `cs/distributed/36-distributed-incidents/2-summary.md:79`(이 영역의 뒤 묶음) · `cs/reliability/25-high-availability-topology/2-summary.md:150` · `:259` · `3-answer.md:66` · `cs/database/57-db-incidents/2-summary.md:208`.

### 다음 묶음이 알아야 할 것(묶음 02)

- 이 다섯에서도 수치와 따옴표는 모두 출처와 맞았다. 나온 결함은 **원문보다 좁게 옮긴 한 줄 요약**("one of our busiest" → "가장 바쁜 하나") · **소스를 근거로 든 풀이가 소스와 다른 곳**(리더의 CheckQuorum 을 "무작위 타이머"라 적음 — 근거로 든 함수 곁의 함수까지 읽는다) · **질문이 묻는데 정리 글에 없는 것**(ACID 의 C)이었다. 질문마다 정리 글에서 답의 자리를 찾아본다.
- 코드 블록 안의 `# ` 로 시작하는 주석 줄을 고치면 제목 줄의 기계 확인에 걸린다(제목이 아니어도) — 그런 줄은 제안으로 남긴다.
- GitHub 2018 사고는 `36-distributed-incidents` 에도 나온다 — 받아 둔 보고서 원문으로 그 주제의 수와 인용을 다시 맞춘다.

## 묶음 03 (11 ~ 15)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 출처는 2026-12-23 에 `curl` · `gh api` 로 직접 받았고(요약 도구로 본 것 없음) 받아 둔 원문은 저장소에 싣지 않았다. 실험은 다시 돌리지 못했다(컨테이너 · Java 21 없음, 이 환경에는 `javac` 도 없다) — 출력의 수는 손과 작은 스크립트로 다시 계산해 맞춰 보았고, Java 코드 예는 읽어서 대조했다.

### 11-consensus-raft

본 것: `2-summary.md` 331줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:302` | 문장 | "(리스 기반 읽기는 시계 가정에 기대 예외)" → "(리스 기반 읽기는 예외인데, 시계 가정에 기댄다)" | "기대 예외"가 말이 끊겨 읽히지 않았다. 같은 글 「8. 로그 압축과 읽기」의 내용(리스 읽기는 클럭 스큐가 유한하다는 가정에 기댄다)과 같은 뜻으로 풀었다 | 고침 |

문장 다듬기: 1줄(위 한 곳이 전부).

출처로 맞춰 본 것(모두 글과 같음): Raft 논문(§5.3 일관성 검사와 term 단위 건너뛰기 · §5.4.1 · 그림 8 의 (a) ~ (e) · §6 "non-voting members" · §8 "commit a blank no-op entry into the log at the start of its term" · 리스 읽기의 "assumes bounded clock skew" · §9.3 "consistently took longer than 10 seconds" · "median downtime of 287ms" · "12–24ms, it takes only 35ms on average (the longest trial took 152ms)" · "conservative election timeout such as 150–300ms" · 그림 16 의 "broadcast time of roughly 15ms") · go.etcd.io/raft v3.6.0 `raft.go`("communicating with the quorum. It is the default and suggested option." · "It can be affected by clock drift." · "Never change our term in response to a PreVote" · 로그 문자열 "is starting a new election" · "became candidate") · etcd v3.6.5 `server/etcdserver/bootstrap.go` 의 `raftConfig`(`ReadOnlyOption` 을 주지 않는다 · `CheckQuorum: true`) · `server/etcdserver/server.go`(`raftpb.ConfChange` 하나씩) · `server/etcdmain/help.go`(`--snapshot-count '10000'` 과 "Deprecated in v3.6" · `--strict-reconfig-check` 의 "Reject reconfiguration requests that would cause quorum loss." · `--pre-vote 'true'` · `--max-learners '1'`) · etcd v3.6 API guarantees("may access stale data with respect to quorum") · MIT 6.5840 Spring 2026 Lab 3 안내("no more than ten times per second" · 예시 출력의 `TestFigure83C`) · 일정표(LEC 6 · 7 이 Raft (1)(2)). 바깥 링크 아홉은 모두 열렸다(Consul · CockroachDB · KIP-595 는 새 주소로 넘겨 준다).

다시 계산한 것(모두 글과 같음): 정답 2 의 `prevLogIndex` 5 → 4 → 3 · commitIndex 예(7, 7, 6, 4, 3 → 6) · 3대 과반 2 + 4대 과반 3 > 4 · 실험 관찰 4 의 과반(4대 가운데 3) · 왕복 6 ~ 14 ms.

열지 않은 출처(의심은 없다): DDIA 1판 9장(책) · Consul · CockroachDB · TiKV · KIP-595 의 본문(주소만 확인).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 12-coordination-and-fencing

본 것: `2-summary.md` 287줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:137` | 사실 | "안전성이 시간 가정(키 만료 시간·네트워크 지연·프로세스 멈춤이 TTL보다 짧다)에 기댄다." → "안전성이 시간 가정(노드마다 키를 거의 제 시간만큼 들고 있다가 만료시킨다·네트워크 지연이 TTL에 견줘 작다·프로세스 멈춤이 TTL보다 훨씬 짧다)에 기댄다." | Kleppmann 2016: "it assumes that all Redis nodes hold keys for approximately the right length of time before expiring; that the network delay is small compared to the expiry duration; and that process pauses are much shorter than the expiry duration." <https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html> — 앞의 글은 "키 만료 시간이 TTL 보다 짧다"로 읽혀 원문의 첫 가정과 달랐다 | 고침 |
| `2-summary.md:55` (새 줄) | 질문정답 | (없음) → "깨어난 쪽은 자식 목록을 다시 읽어 자기가 가장 작은지 확인한다. 사라진 앞 znode가 소유자가 아니라 기다리다 그만둔 대기자의 것일 수 있고, 그러면 더 작은 번호가 아직 남아 있기 때문이다(같은 절: "The previous lock request may have been abandoned")." | 질문 2 가 "왜 그 확인이 필요한가"를 묻는데 까닭이 정답에만 있었다. Hunt 외 2010 §2.4: "Once the znode being watched by the client goes away, the client must check if it now holds the lock. (The previous lock request may have been abandoned and there is a znode with a lower sequence number still waiting for or holding the lock.)" <https://www.usenix.org/legacy/event/atc10/tech/full_papers/Hunt.pdf> | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Hunt 외 2010(§2.1 "one-time triggers" · §2.2 `sync` 와 버전 인자 · §2.3 "Linearizable writes" · "FIFO client order" · §2.4 "Simple Locks without Herd Effect" 의 `create(l + "/lock-", EPHEMERAL|SEQUENTIAL)` · `exists(p, true)`) · Kleppmann 2016(효율 대 정확성 · HBase · 토큰 33 / 34 · "you can use the zxid or the znode version number as fencing token") · antirez "Is Redlock safe?"(고유 값으로 "Check and Set" · 토큰 순서가 작업 순서와 같지 않을 수 있다 · "switch to the monotonic time API … I'll implement this in the next weeks" · 과반을 얻은 뒤 "check again" · 자동 해제 락 모두의 문제라는 말) · redis.io Distributed Locks(오늘도 "You should implement fencing tokens." · "Redis is not using monotonic clock for TTL expiration mechanism." · "a wall-clock shift may result in a lock being acquired by more than one process" · `SET resource_name my_random_value NX PX 30000`) · etcd v3.6.5 `client/v3/concurrency/mutex.go`(`tryAcquire` 의 `Compare(CreateRevision(m.myKey), "=", 0)` · 이미 있으면 그 키의 `CreateRevision` 을 다시 씀 · `waitDeletes(ctx, client, m.pfx, m.myRev-1)` · `IsOwner` · `Unlock` 의 `Delete(ctx, m.myKey)`) · `session.go`(`defaultSessionTTL = 60`) · `etcdctl/README.md`(`ETCD_LOCK_KEY` · `ETCD_LOCK_REV`) · ZooKeeper 3.9.3 Programmer's Guide 의 Stat(`czxid` · `version` = "The number of changes to the data of this znode") · MIT 6.5840 Spring 2026 L9 노트("a ZK read may not see latest completed writes!" · 세션이 끝나면 "deletes session's ephemeral znodes *and* ignores further requests from that session") · 일정표(LEC 9 = Zookeeper).

다시 계산한 것(모두 글과 같음): 실험의 만료 시각(2672 − 142 = 2530 ms · 2238 − 142 = 2096 ms → "약 2 ~ 2.5초") · 멈춤 3.5초(151 → 3694 · 3664).

열지 않은 출처(의심은 없다): DDIA 1판 8 · 9장(책).

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 13-distributed-id-generation

본 것: `2-summary.md` 346줄 · `1-question.md` 19줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:17` | 사실 | "(k-sorted, 목표 1초 이내)" → "(k-sorted — 1초 안을 약속하고 수십 ms를 노린다고 적는다: "we're promising 1s, but shooting for 10's of ms")" | Snowflake README(snowflake-2010 브랜치): "k-sorted … within a reasonable bound (we're promising 1s, but shooting for 10's of ms)" <https://github.com/twitter-archive/snowflake/tree/snowflake-2010> — 1초는 약속한 범위이고 목표는 수십 ms 다 | 고침 |
| `2-summary.md:55` | 이해 | "재시작하면 -1로 돌아간다(실험 2)." → "…(실험 1의 2번 출력)." | "실험 2"는 PostgreSQL 인덱스 실험이다. 재시작 뒤의 역행은 실험 1 의 출력 "== 2. 시계 역행"에 있고, 같은 글의 다른 곳은 이것을 "실험 1-2"라 부른다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Snowflake README(Cassandra 에 순차 ID 기능이 없음 · "minimum 10k ids per second per process" · "Uncoordinated" · "Directly Sortable" · "under 64bits" · "custom epoch gives us 69 years" · "configured machine id - 10 bits - gives us up to 1024 machines" · NTP 와 "run in a mode where ntp won't move the clock backwards") · `IdWorker.scala`(`twepoch = 1288834974657L` · `workerIdBits = 5L` · `datacenterIdBits = 5L` · `sequenceBits = 12L` · `lastTimestamp = -1L` · `InvalidSystemClock("Clock moved backwards. …")` · `tilNextMillis`) · RFC 9562(§5.7 · §6.2 의 Method 1 ~ 3 과 "Monotonic Error Checking" 의 "MAY reuse the previous timestamp and increment the previous counter method" · §6.3 "stable storage … last known timestamp" · §6.4 "Implementations that choose to leverage an embedded node id SHOULD utilize UUIDv8" · "remaining 74 bits") · PostgreSQL `uuid.c`(REL_18_STABLE: "Replace Leftmost Random Bits with Increased Clock Precision (Method 3)" · "at least SUBMS_MINIMAL_STEP greater than the previous returned timestamp (on this backend)") · PostgreSQL 18 문서 9.14 UUID Functions · CREATE SEQUENCE 의 Notes("lost when that session ends, resulting in "holes"" · "might be generated out of sequence when all the sessions are considered") · jakartaee/persistence `SequenceGenerator`(`int allocationSize() default 50;`).

다시 계산한 것(모두 글과 같음): twepoch = 2010-11-04 01:42:54 UTC · 2^41 ms = 69.7년(365일 기준) · 소진 시각 2080-07-10 17:30:30 UTC · 실험 출력의 ID 넷(`2102038474650710016` · `…714112` · `2102038470456504320` · `2102038470447992832`) · 2^31 ms = 24.9일 · 블록 실험(A 가 1 ~ 100 · 201 ~ 300 · 401 ~ 450 을 쓰고 451 ~ 500 을 버림 · 재시작 뒤 601 · Redis 700 · 앞보다 작은 id 249 − 2 = 247) · Node 18 로 `JSON.parse` 의 끝자리(…017 → …000)를 다시 돌려 같음.

돌리지 못한 것: `UuidV7` Java 예(읽어서 대조 — 같은 ms 에서는 카운터가 늘고, 넘치면 시각을 한 칸 밀어 `msb` 가 늘 커진다) · `Snow.java` · `pk.sql`.

열지 않은 출처(의심은 없다): DDIA 1판 9장(책).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 14-two-phase-commit

본 것: `2-summary.md` 324줄 · `1-question.md` 19줄 · `3-answer.md` 82줄. 문제 없음(고친 곳 없음).

| 파일:줄 | 갈래 | 본 것 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:173` · `:319` | 사실 | MySQL 8.4 매뉴얼의 절 번호 "15.3.8.1" 과 `XA RECOVER` 의 설명 | 2026-12-23 에 <https://dev.mysql.com/doc/refman/8.4/en/xa-statements.html> 을 두 번 받았으나 두 번 다 "Technical Difficulties" 쪽만 왔다. 글을 의심할 까닭은 없다 | 확인하지 못함 |

출처로 맞춰 본 것(모두 글과 같음): MIT 6.5840 Spring 2026 L11 노트("strong strict two-phase locking" · TID · "Neither A nor B can commit unless they both agreed." · PREPARE 전의 크래시는 잊어도 됨 · YES 뒤에는 디스크에 락과 임시 변경까지 · "TC must write COMMIT to disk before sending COMMIT msgs" · "Participants must filter out duplicate COMMITs (using TID)" · TC 의 타임아웃 중단 · "if B voted YES, it must "block": wait for TC decision." · "usually used only in a single small domain / not between banks, not between airlines, not over wide area" · "Raft and two-phase commit solve different problems!" · "2PC does not help availability" · "The TC and servers should each be replicated with Raft" · "Spanner uses this arrangement") · 일정표(LEC 11 = Distributed Transactions · LEC 12 = Spanner) · PostgreSQL 17 `PREPARE TRANSACTION` 의 Caution(VACUUM · wraparound · 락 유지 · `max_prepared_transactions` 를 0 으로) · 19.4 Resource Consumption("zero (which is the default)" · "at least as large as max_connections") · KIP-939(오늘도 `Current state: "Accepted"`) · kafka-clients 4.1.0 `KafkaProducer.java`(공개 트랜잭션 메서드 다섯뿐) · `ProducerConfig.java`(`transaction.two.phase.commit.enable`) · `PreparedTxnState.java` 가 4.1.0 에 있음. 오늘의 최신 태그 4.4.0 의 `KafkaProducer.java` 에도 `prepareTransaction()` 이 없어, 4.1 을 기준으로 적은 글의 말이 지금도 뒤집히지 않는다.

다시 계산한 것(모두 글과 같음): 잔액의 흐름(tx-1 뒤 900 / 1100 → tx-2 중단으로 그대로 → tx-3 커밋으로 800 / 1200).

열지 않은 출처(의심은 없다): DDIA 1판 9장(책) · Mohan 외 1986 의 원문.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 15-saga

본 것: `2-summary.md` 251줄 · `1-question.md` 18줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:38` (새 줄) | 질문정답 | (없음) → "Azure "Saga" 패턴은 이때 생기는 이상 현상을 lost update(한 사가가 다른 사가의 변경을 덮어씀)·dirty read(다른 사가가 아직 끝내지 않은 변경을 읽음) 등으로 부르고, 대응책으로 semantic lock·commutative updates·pessimistic view(값 갱신이 재시도 트랜잭션에서 일어나도록 걸음 순서를 바꾼다)·reread values 등을 든다." | 질문 9 가 이상 현상 둘과 대응책의 짝을 묻는데 "dirty read"와 "pessimistic view"가 정답과 근거 목록에만 있었다. Azure "Saga" 패턴: "Lost updates: When one saga modifies data without considering changes made by another saga" · "Dirty reads: When a saga or transaction reads data that another saga has modified, but the modification isn't complete." · "Pessimistic view: Reorder the sequence of the saga so that data updates occur in retryable transactions to eliminate dirty reads." <https://learn.microsoft.com/en-us/azure/architecture/patterns/saga> | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Garcia-Molina · Salem 1987(초록의 LLT 와 "interleaved" · 1절의 좌석 예 "C_i cannot simply store in the database the number of seats that existed when T_i ran because other transactions could have run between …" · 보장 `T1..Tn` 또는 `T1..Tj, Cj..C1` · 순방향 복구의 "a reliable copy of the code for all missing transactions plus a save-point" · 6절 "OTHER ERRORS" 의 "the system is stuck it cannot abort the transaction nor can it complete it") · microservices.io Saga("Lack of automatic rollback" · "Lack of isolation (the "I" in ACID)") · Azure "Compensating Transaction"("this approach can overwrite changes from other concurrent application instances" · "might not need to undo the work in the exact reverse order" · "perform some undo steps in parallel" · "can fail") · Azure "Saga"(compensable · pivot · retryable 의 뜻 · 이상 현상 셋 · 대응책 여섯 — 글은 그 가운데 넷을 "등"으로 든다) · 원본 `ops-patterns/08-saga` 의 「설계 — 걸음과 보상이 지켜야 할 계약」과 장애 2번 · `23-orchestration-vs-choreography` 의 주문 100건 실험.

다시 계산한 것(모두 글과 같음): 재고의 기대값(1000 − 140 = 860) · 보상 없음(1000 − 200 = 800 · `CAPTURED` 200) · 중복 보상(860 + 60 = 920) · 실패 비율(끝자리 0 · 1 · 2 → 200 가운데 60).

열지 않은 출처(의심은 없다): Richardson 『Microservices Patterns』 4장(책).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합

사실 2 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 1 · 제안 0 · 확인하지 못함 1. 질문의 글(`1-question.md`)과 정답 글은 고치지 않았다(고친 여섯 곳은 모두 정리 글). 제목 줄 · 질문과 정답의 번호와 수(10 · 10 · 10 · 10 · 9) · 파일 목록은 다섯 주제 모두 `origin/main` 과 같다.

### 다른 영역에 알릴 것(묶음 03)

- 없다. Snowflake README 의 k-sorted 범위는 `cs/api-design/29-api-incidents` 에도 나오는데 거기는 원문 그대로("we're promising 1s, but shooting for 10's of ms") 적혀 있다.

### 다음 묶음이 알아야 할 것(묶음 03)

- 이 다섯에서도 따옴표와 수는 거의 다 출처와 맞았다. 나온 결함은 **여러 가정을 한 괄호에 줄이다 뜻이 틀어진 요약**(Redlock 의 시간 가정) · **약속과 목표를 뒤섞은 한 낱말**("목표 1초") · **질문이 까닭이나 이름을 묻는데 정답과 근거 목록에만 있는 것**(둘) · **실험 번호의 가리킴**("실험 2" ↔ "실험 1 의 2번 출력")이었다. 질문마다 정리 글의 본문(근거 목록 말고)에서 답의 자리를 찾아본다.
- `dev.mysql.com` 은 이날 `curl` 에 "Technical Difficulties" 쪽만 돌려주었다 — MySQL 매뉴얼을 근거로 든 주제는 다시 받아 본다. 이 환경에는 `javac` 가 없어 Java 예는 읽어서만 대조한다.
- 받아 둔 원문에 더한 것: ZooKeeper 논문 · Kleppmann 과 antirez 의 락 글 · redis.io 의 락 문서 · RFC 9562 · Snowflake README 와 `IdWorker.scala` · PostgreSQL `uuid.c` · 6.5840 의 2PC · ZooKeeper 노트와 일정표 · Sagas 논문 · Azure 의 두 패턴 · Kafka 4.1.0 / 4.4.0 `KafkaProducer.java` — 뒤 묶음(16 outbox · 23 · 28)에서 다시 쓸 수 있다.

## 묶음 04 (16 ~ 20)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 출처는 2026-12-23 에 `curl` · `gh api` 로 직접 받았고(요약 도구로 본 것 없음) 받아 둔 원문은 저장소에 싣지 않았다. Kafka · PostgreSQL · Java 21 실험은 다시 돌리지 못했다(컨테이너 · Java 21 없음) — 출력의 수는 손과 작은 스크립트로 다시 계산해 맞춰 보았고, Java 코드 예는 읽어서 대조했다.

### 16-outbox-and-dual-write

본 것: `2-summary.md` 298줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:166` | 질문정답 | "여러 릴레이가 같은 행을 잡지 않게 한다. 중복은 줄지만 …" → "여러 릴레이가 같은 행을 잡지 않게 한다. 릴레이를 늘려 발행을 나눠 맡기면 처리량을 늘릴 수 있다. 중복은 줄지만 …" | 질문 6 이 릴레이를 둘로 늘리면 "무엇이 좋아지고"를 묻는데 정답의 "처리량"이 정리 글 어디에도 없었다(깨지는 쪽만 있었다). 브로커나 DB 가 병목이면 늘지 않으므로 "늘릴 수 있다"로 한정했다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): microservices.io "Transactional outbox"("The database and/or the message broker might not support 2PC. Also, it's often undesirable to couple the service to both the database and the message broker." · "Messages are guaranteed to be sent if and only if the database transaction commits" · "Messages are sent to the message broker in the order they were sent by the application" · "The Message relay might publish a message more than once." · "a message consumer must be idempotent") · "Polling publisher"("Tricky to publish events in order") · "Transaction log tailing"("MySQL binlog" · "Postgres WAL" · "AWS DynamoDB table streams" · "Tricky to avoid duplicate publishing") · Debezium "Outbox Event Router"(오늘의 stable 은 3.8 — `aggregateid` 의 "This is important for maintaining correct order in Kafka partitions." · `id` 의 "You can use this ID, for example, to remove duplicate messages." · `route.topic.replacement` 기본 `outbox.event.${routedByValue}`) · Kafka 4.1 Producer Configs(`enable.idempotence` 의 "Default: true" · "with message ordering preserved for any allowable value") · PostgreSQL 17 47.2("Replication slots persist across crashes and know nothing about the state of their consumer(s). They will prevent removal of required resources even when there is no connection using them.") · 19.6(`max_slot_wal_keep_size` 의 "-1 (the default)" · "the standby using the slot may no longer be able to continue replication due to removal of required WAL files").

다시 계산한 것(모두 글과 같음): 실험 A(200건 · 10건마다 죽음 → 20번 · 180건) · 실험 B 를 작은 계산으로 따라감(1 ~ 200 의 9의 배수 22개 · 배치 10 · 배치 끝 커밋 → 다시 나간 행 9+8+7+6+5+4+3+2+11 을 두 번 더하고 9+8 = 127 · 릴레이 실행 23회 · 127 ÷ 22 ≈ 5.8) · 재발행 폭주(94 × 7 = 658).

열지 않은 출처(의심은 없다): Richardson 『Microservices Patterns』 3장(책).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 17-queues-logs-and-delivery-semantics

본 것: `2-summary.md` 316줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:53` | 낡음 | "기본으로는 꺼져 있고 `share.version=1`로 켠다." → "4.1에서는 기본으로 꺼져 있고 `share.version=1`로 켠다. Kafka 4.2 업그레이드 노트는 이 기능을 정식(production-ready)이라고 적는다." | "경계가 흐려지고 있다"의 예로 든 미리보기 기능이 그 사이 정식이 됐다. Kafka 4.2 Upgrade "Notable changes in 4.2.0": "Queues for Kafka (KIP-932) is production-ready in Apache Kafka 4.2." <https://kafka.apache.org/42/getting-started/upgrade/> · 4.1 쪽 문장("ships with a preview of Queues for Kafka" · "use the kafka-features.sh tool to upgrade to share.version=1")은 글과 같다 | 고침 |
| `2-summary.md:178` | 사실 | 상한이 5인 까닭의 근거를 설정 문서에서 브로커 소스(`ProducerStateEntry.NUM_BATCHES_TO_RETAIN`)로 바꿨다가 원래 문장으로 되돌렸다 | 설정 문서에 그 까닭이 적혀 있다. Kafka 4.1 Producer Configs 의 `max.in.flight.requests.per.connection`: "because broker only retains at most 5 batches for each producer" <https://kafka.apache.org/41/configuration/producer-configs/> · 4.1.0 소스 `ProducerConfig.java` 의 같은 글. 원래의 근거 가리킴이 맞았다 | 되돌림 |

출처로 맞춰 본 것(모두 글과 같음): Kafka 4.1 Design 4.6("it is important to read the fine print" · 소비자 · 발행자 장애 · 소비자 여럿 · 디스크 유실의 세 경우 · "letting the consumer store its offset in the same place as its output") · "A write to a Kafka partition is not considered committed until all in-sync replicas have received the write." · 4.1 Upgrade(share group 의 "per-record acknowledgement and counting of delivery attempts" · "rather than as part of an ordered stream") · Producer Configs(`enable.idempotence` 의 "If conflicting configurations are set and idempotence is not explicitly enabled, idempotence is disabled." · `max.in.flight.requests.per.connection` 의 재시도 순서 뒤바뀜) · KIP-98("we can only guarantee idempotent production within a single producer session") · Kreps 외 2011(3.2 의 컨슈머 그룹 · 3.3 의 "In general, Kafka only guarantees at-least-once delivery.").

다시 계산한 것(모두 글과 같음): `murmur2` 를 작은 스크립트로 옮겨 키 A · D · F 의 파티션(1 · 0 · 2) · 커밋 순서 실험(처리 전 커밋 85회 · 유실 15 / 처리 후 커밋 105회 · 중복 5) · 트랜잭션 실험의 빈 오프셋(5 · 11).

열지 않은 출처(의심은 없다): DDIA 1판 11장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 18-consumer-failure-handling

본 것: `2-summary.md` 297줄 · `1-question.md` 19줄 · `3-answer.md` 78줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:243` | 이해 | "전문은 §2 실험 출력" → "전문은 §3 실험 출력" | `CommitFailedException` 의 전문이 찍힌 실험은 「3. 리밸런스」의 "처리 시간 > max.poll.interval.ms"다. 「2. 실패를 나누고 다르게 다룬다」의 실험은 poison pill 이라 그 문구가 없다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): KafkaConsumer javadoc 4.1("Using automatic offset commits can also give you "at-least-once" delivery, but the requirement is that you must consume all data returned from each call to poll(Duration) before any subsequent calls, or before closing the consumer." · "livelock" · "the client will proactively leave the group" · `CommitFailedException`) · kafka-clients 4.1.0 `ConsumerCoordinator.java`("consumer is not part of an active group for auto partition assignment; it is likely that the consumer …" · `UNKNOWN_MEMBER_ID` · `ILLEGAL_GENERATION` 갈래) · `CommitFailedException.java` 의 기본 생성자 문구 · Consumer Configs 4.1(`max.poll.interval.ms` 의 "For consumers using a non-null group.instance.id which reach this timeout, partitions will not be immediately reassigned." · 기본 300000 · `max.poll.records` 500 · `group.protocol` 기본 classic · `group.instance.id` 의 "in combination with a larger session timeout") · 4.1 Upgrade(KIP-848 "is now Generally Available (GA) in Apache Kafka 4.0") · Design 의 Static Membership 절 · Spring for Apache Kafka "Handling Exceptions"(기본 `FixedBackOff(0L, 9)` · fatal 예외 여섯) · "Non-Blocking Retries › Features"("The default back off is a FixedBackOff with 1000ms intervals, with a maximum of 3 attempts." · "The first attempt counts against maxAttempts") · spring-kafka `RetryableTopic.java`(오늘의 main: `String attempts() default "3"` · `BackOff backOff()` — 글의 예와 같은 철자. 3.3 대에서는 `Backoff backoff()` 였다).

다시 계산한 것(모두 글과 같음): 자동 커밋 실험(동기 처리 → 커밋 없음 · 중복 35 / 스레드풀 → 커밋 100 · 유실 50) · poison pill(커밋 10 · lag 10 / 19건 + DLT 1건).

열지 않은 출처(의심은 없다): DDIA 1판 11장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 19-message-types-channels-and-endpoints

본 것: `2-summary.md` 421줄 · `1-question.md` 18줄 · `3-answer.md` 97줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:155` | 낡음 | "`share.version=1`로 켜야 한다." → "4.1에서는 `share.version=1`로 켜야 한다. Kafka 4.2 업그레이드 노트는 이 기능을 정식(production-ready)이라고 적는다." | `17` 의 53행과 같은 근거(Kafka 4.2 Upgrade: "Queues for Kafka (KIP-932) is production-ready in Apache Kafka 4.2.") | 고침 |
| `2-summary.md:111` | 이해 | "응답자가 둘 이상이면 응답 순서는 요청 순서와 달라진다." → "… 달라질 수 있다." | 실험은 "순서가 실행마다 섞였다"를 보였을 뿐 늘 달라진다는 것은 아니다. 같은 글의 핵심 문장("응답 순서는 요청 순서와 다를 수 있다")과도 맞춘다 | 고침 |
| `2-summary.md:336` · `:408` | 구조 | 멱등성 노트를 "reliability/13 멱등성 노트" · "reliability `13-idempotency`"라고 글자로만 가리킨다 — 지금은 `cs/reliability/13-idempotency` 가 있으니 링크로 바꾸는 안 | 폴더가 있음을 확인했다. 링크를 더하는 일은 바로 고치는 갈래에 들지 않아 남긴다 | 제안 |

출처로 맞춰 본 것(모두 글과 같음): EIP 사이트의 패턴 요약 — Command Message("There is no specific message type for commands; a Command Message is simply a regular message that happens to contain a command.") · Event Message("a matter of timing and content" · "Many events are empty" · "Message Expiration can be very helpful") · Document Message("Guaranteed Delivery may be a consideration; Message Expiration probably is not.") · Request-Reply("almost always point-to-point" · Asynchronous Callback 의 "multiple outstanding requests to share a single reply channel") · Return Address("put in the header of a message") · Correlation Identifier(응답자가 request ID 를 correlation ID 로) · Message Expiration("as if it where never sent in the first place" · Azure 예의 "expire at the earliest of") · Point-to-Point("do not have to coordinate with each other") · Datatype Channel · Dead Letter Channel("cannot or should not deliver" · SQS 의 receive count · Kafka Connect 의 `errors.deadletterqueue.topic.name`) · Invalid Message Channel · Competing Consumers(Kafka 예의 "consumers don't actually compete" · "there can't be more competing consumers in a consumer group than there are partitions") · Selective Consumer("until Message Expiration occurrs") · Azure Competing Consumers("isn't guaranteed" · "Tasks must run in a specific sequence.") · Queue-Based Load Leveling("If your average producer rate exceeds the consumer rate, the queue continues to grow and latency increases." · "Autoscaling without bounding consumers' aggregate downstream rate only moves the overload to downstream dependencies.") · Priority Queue("lower-priority messages being continually delayed and potentially never processed" · "dynamically increase the priority of old messages") · Sequential Convoy(오늘의 판 — `SessionId` · "too coarse … too fine" · "Out-of-order message delivery" · "Poison message handling") · RabbitMQ `docs/ttl.md`("the lower value between the two will be chosen" · "the `expiration` field must be a string" · 클래식 큐의 두 경우 · "The server **guarantees** that expired messages will not be delivered" · "written to the socket but before it has reached a consumer") · Microsoft Learn "Message expiration"("The expiration doesn't affect messages that are currently locked for delivery." · "If the lock expires or the message is abandoned, the expiration takes immediate effect.") · Kafka 4.1 Design("consumed by exactly one consumer within each subscribing consumer group at any given time") · `BuiltInPartitioner.partitionForKey`(`Utils.toPositive(Utils.murmur2(serializedKey)) % numPartitions`) · Broker Configs(`log.retention.hours` 기본 168).

다시 계산한 것(모두 글과 같음): `murmur2` 로 `order-1` ~ `order-6` 의 파티션(1 · 0 · 0 · 2 · 2 · 0 — 출력의 3 : 1 : 2 와 같다) · 우선순위 시뮬레이션을 작은 스크립트로 옮겨 다시 돌림(엄격 1000 / 0 / 200 · 에이징 863 / 137 / 63 · 평균 대기 248틱 — 출력과 같다) · 도착률 1 + 1/5 = 1.2.

열지 않은 출처(의심은 없다): Hohpe · Woolf 의 책 본문(사이트의 요약 쪽만 열었다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 20-data-ownership-and-cross-service-queries

본 것: `2-summary.md` 297줄 · `1-question.md` 19줄 · `3-answer.md` 62줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:280` · `:282` | 구조 | "domain-modeling `21-cqrs`" · "reliability `47-server-design-antipatterns`"를 글자로만 가리키고 원고로 돌려 보낸다 — 지금은 두 주제 폴더가 있으니 링크로 바꾸는 안 | 두 폴더가 있음을 확인했다. 링크를 더하는 일은 바로 고치는 갈래에 들지 않아 남긴다 | 제안 |

고친 곳 없음.

출처로 맞춰 본 것(모두 글과 같음): microservices.io "Shared database"("Each service freely accesses data owned by other services using local ACID transactions." · "Development time coupling" · "Runtime coupling … if long running CustomerService transaction holds a lock on the ORDER table then the OrderService will be blocked.") · "Database per service"(Private-tables-per-service · Schema-per-service · Database-server-per-service · "assign a different database user id to each service and use a database access control mechanism such as grants" · "developers will always be tempted to bypass a service's API") · "API Composition"("performs an in-memory join of the results" · "An API Gateway often does API composition." · "inefficient, in-memory joins of large datasets") · "Command-side replica"("a read-only replica of the data from the provider service" · "the replica is potentially stale" · 제공자의 이벤트 발행 · 설계 시점 결합) · Azure "Materialized View"("completely disposable because they can be entirely rebuilt from the source data stores" · "Query consumers don't update the view directly." · "the view silently serves stale results. Monitor refresh recency and alert when the view age exceeds the acceptable staleness window.") · Azure "Index Table"(세 구성 · "design the application around an eventual consistency model" · "consume a database change feed, use the Transactional Outbox pattern") · OpenJDK 21u `ServerConfig.java`(`noDelay = Boolean.getBoolean("sun.net.httpserver.nodelay");`) · 원고 `server-design/11-antipatterns` 의 1절 · 3절 제목과 `03-data-layer` 의 3절(CQRS).

다시 계산한 것(모두 글과 같음): 1 + 2 × 20 = 41 · 0.95^20 ≈ 0.358 · 14 / 200 = 7%.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 04 의 합

사실 0 · 질문정답 1 · 낡음 2 · 이해 2 · 문장 0 · 제안 2 · 확인하지 못함 0. 질문의 글(`1-question.md`)과 정답 글은 고치지 않았다(고친 다섯 곳은 모두 정리 글). 제목 줄 · 질문과 정답의 번호와 수(9 · 9 · 10 · 9 · 10) · 파일 목록은 다섯 주제 모두 `origin/main` 과 같다.

### 다른 영역에 알릴 것(묶음 04)

- 없다. share group(KIP-932)을 "미리보기"로 적은 곳은 `cs/` 에서 이 두 주제(`17` · `19`)뿐이었다.

### 다음 묶음이 알아야 할 것(묶음 04)

- 이 다섯에서도 따옴표와 수는 모두 출처와 맞았다(Azure 의 패턴 문서는 2026 년에 고쳐 쓰였지만 글이 옮긴 대목은 그대로다). 나온 결함은 **그 사이 판이 올라 상태가 바뀐 기능**(Kafka 4.1 의 미리보기 → 4.2 의 정식) · **절 번호의 가리킴**("§2 실험" ↔ 3절의 실험) · **질문이 묻는데 정답에만 있는 것**(하나)이었다.
- Kafka 4.1 을 기준으로 "preview" · "early access" · "기본 classic"이라 적은 문장은 4.2 이후의 업그레이드 노트와 맞춰 본다 — `21-kafka-internals` 에서 다시 나올 수 있다. 글이 "4.1 에서는"이라고 판을 못 박았으면 틀린 것은 아니니 지금 상태를 한 문장 덧붙이는 데서 멈춘다.
- 받아 둔 원문에 더한 것: microservices.io 의 패턴 일곱 · EIP 요약 쪽 열넷 · Azure 패턴 여섯 · RabbitMQ `ttl.md` · Service Bus 만료 · Kafka 4.1 의 Producer / Consumer Configs · KafkaConsumer javadoc · 4.1 / 4.2 Upgrade · `ConsumerCoordinator` · `ProducerStateEntry` · `BuiltInPartitioner` · KIP-98 · Kreps 2011 · Spring Kafka 의 두 쪽과 `RetryableTopic.java` · PostgreSQL 17 의 두 쪽 · Debezium Outbox Event Router — 뒤 묶음(21 · 22 · 23 · 29 · 34)에서 다시 쓸 수 있다.

## 묶음 05 (21 ~ 25)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 출처는 2026-12-23 에 `curl` · `gh api` 로 직접 받았고(요약 도구로 본 것 없음) 받아 둔 원문은 저장소에 싣지 않았다. Kafka · PostgreSQL · Java 21 실험은 다시 돌리지 않았다(컨테이너를 쓰지 않았다. `22` 의 Jackson 재생만 기본 경로 밖에 있던 JDK 21 로 돌렸다) — 출력의 수는 손과 작은 스크립트로 다시 계산해 맞춰 보았고, Java 코드 예는 읽어서 대조했다.

### 21-kafka-internals

본 것: `2-summary.md` 328줄 · `1-question.md` 19줄 · `3-answer.md` 71줄. 문제 없음(고친 곳 없음).

출처로 맞춰 본 것(모두 글과 같음): Kafka 4.1.0 `docs/toc.html` 의 절 번호(4.2 Persistence · 4.3 Efficiency · 4.6 Message Delivery Semantics · 4.9 Replication · 5.4 Log — 4.1 에서 Share Groups 가 4.8 로 들어와 Replication 이 4.9 다) · `docs/design.html`("in-kernel SSL_sendfile is currently not supported by Kafka" · "sendfile is not used when SSL is enabled" · "you will see no read activity on the disks whatsoever" · ISR 의 두 조건과 `broker.session.timeout.ms` · `replica.lag.time.max.ms` · "Regardless of the acks setting, the messages will not be visible to the consumers until all the following conditions are met" 의 두 조건 · "a committed message will not be lost, as long as there is at least one in sync replica alive, at all times" · 복제본 둘의 예 · `min.insync.replicas` 의 "This setting only takes effect if the producer uses acks=all") · `docs/implementation.html`("Each log file is named with the offset of the first message it contains.") · `docs/upgrade.html`("The minimum segment.bytes/log.segment.bytes has changed from 14 bytes to 1MB." — KIP-1030 · "The KIP-966 part 1: Eligible Leader Replicas(ELR) will be enabled by default on the new clusters.") · 4.1 Operations "Eligible Leader Replicas"("If ISR is not empty, select one of them. If ELR is not empty, select one that is not fenced. Select the last known leader if it is unfenced.") · 4.1 Broker Configs 의 기본값(`log.segment.bytes` 1073741824 · `log.index.interval.bytes` 4096 · `log.index.size.max.bytes` 10485760 · `log.flush.interval.messages` 9223372036854775807 · `log.flush.interval.ms` null · `log.retention.check.interval.ms` 300000 · `log.retention.hours` 168 · `log.retention.bytes` -1 · `log.roll.hours` 168 · `replica.lag.time.max.ms` 30000 · `broker.session.timeout.ms` 9000 · `min.insync.replicas` 1 · `unclean.leader.election.enable` false) · 4.1.0 `KafkaProducer.java` 의 클래스 주석("it is imperative to avoid application level re-sends since these cannot be de-duplicated" · "the producer can only guarantee idempotence for messages sent within a single session") · 4.1.0 `LogSegment.java`("@param baseOffset A lower bound on the offsets in this segment") · Kreps 외 2011 3.1("our message ids are increasing but not consecutive" · "A message is only exposed to the consumers after it is flushed." · "Each broker keeps in memory a sorted list of offsets"). 글이 단 주소 셋은 오늘 열린다.

다시 계산한 것(모두 글과 같음): 1024건 ÷ 16건 = 64배치 · 64 × 16205 = 1,037,120바이트 · 인덱스 504 ÷ 63 = 8바이트(첫 배치에는 항목이 없어 63) · 멈춤 10:03:51 → 종료 10:03:59 는 8초로 세션 타임아웃 9초 안 · LAG 3000 − 10 = 2990.

낡음으로 본 것: 글은 판을 "Kafka 4.1" · "kafka-clients 4.1.0"으로 못 박아 적었고, 4.2 업그레이드 노트에 이 글의 문장(세그먼트 최소 크기 · ELR 기본 · `acks` 기본 · 보존)을 뒤집는 줄은 없었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 22-event-sourcing

본 것: `2-summary.md` 323줄 · `1-question.md` 18줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:57` | 질문정답 | (없던 줄) → "검증은 ③에서 한 번만 하고, 이벤트를 접는(재생하는) 코드에는 넣지 않는다. 이벤트는 그때의 규칙으로 이미 승인된 사실이다. 접는 코드에 오늘의 규칙(`잔액 < 0`이면 예외)을 넣으면, 규칙이 바뀌기 전에 승인된 옛 이벤트에서 예외가 나 그 스트림을 더 접지 못한다(원본 ops-patterns/16 「동작 — 접기」)." | 질문 3 이 "재생 중에는 왜 검증하지 않나 · 넣으면 무엇이 깨지나"를 묻는데 정리 글에는 "검증은 여기 한 번"이라는 그림의 표시와 원본을 가리키는 한 줄뿐이었다. 까닭은 정답과 원본 `ops-patterns/16-event-sourcing` 의 「동작 — 접기」("재생하면서 검증하면 안 된다 … 과거를 부정하는 것")에만 있었다 | 고침 |
| `2-summary.md:160` · `:320` · `3-answer.md:40` · `:43` | 낡음 | "Jackson 기본 설정(`FAIL_ON_UNKNOWN_PROPERTIES` 켜짐)에서는 …" → "Jackson 2.19 기본 설정(…)에서는 …. Jackson 3.0부터는 이 기능의 기본값이 꺼짐으로 바뀌었다(3.x 소스의 `DeserializationFeature` 주석). 3.x에서 모르는 필드를 실패로 드러내려면 직접 켜야 한다." + 같은 재생의 3.x 결과(3.2.0 ~ 3.3.1 은 예외 없이 `amountMinor=0` · 3.0.0 ~ 3.1.10 은 값이 없는 `long` 때문에 `MismatchedInputException`) · 근거 목록과 정답 5 에도 같은 사실을 한 줄씩 | jackson-databind `3.x` 가지의 `DeserializationFeature.java`: "Feature is disabled by default as of Jackson 3.0 (in 2.x it was enabled)." · `FAIL_ON_UNKNOWN_PROPERTIES(false)` <https://github.com/FasterXML/jackson-databind/blob/3.x/src/main/java/tools/jackson/databind/DeserializationFeature.java> · 2.19.0 의 같은 파일은 `FAIL_ON_UNKNOWN_PROPERTIES(true)`. 글의 실험은 2.19 라 출력은 그대로 맞다. 3.x 는 JDK 21 에서 `Deposited(long amountMinor, String currency)` 로 `{"amount":100}` 을 3.0.0 ~ 3.3.1 의 정식 판 모두로 읽어 확인했다. 2.19.0 은 글의 두 출력과 같았다. 처음 고친 정답의 "3.x에서는 실패로 드러내려면 이 기능을 직접 켜야 한다"는 3.0 ~ 3.1 의 이 예에서 틀려(기본 설정으로도 실패한다 — `FAIL_ON_NULL_FOR_PRIMITIVES(true)`, "Feature is enabled by default as of Jackson 3.0 (in 2.x it was disabled).") 바로잡았다 | 고침 |
| `1-question.md:9` | 구조 | 질문 5 의 "Jackson 기본 설정으로"를 "Jackson 2.x 기본 설정으로"로 판을 못 박는 안 | 3.0 부터 기본값이 달라 판에 따라 답이 갈린다. 정리 글의 실험이 2.19 로 못 박혀 있어 정리 글만 읽고 풀 수는 있으므로 질문의 글은 그대로 두었다(고치면 이미 푼 기록이 풀린다) | 제안 |

출처로 맞춰 본 것(모두 글과 같음): Fowler "Event Sourcing"(2005-12-12 — "Capture all changes to an application state as a sequence of events." · Complete Rebuild · Temporal Query · Event Replay · "could be started at the beginning of the day from an overnight snapshot" · "The official system of record can either be the event logs or the current application state" · External Updates 의 게이트웨이 · External Queries 의 "If I ask for an exchange rate on December 5th and replay that event on December 20th, I will need the exchange rate on Dec 5 not the later one." · "design the gateway to the external system so that it remembers the responses to its queries and uses them during replay") · PostgreSQL 17 "62.5. Index Uniqueness Checks"("the would-be inserter must wait to see if that transaction commits. If it rolls back then there is no conflict. If it commits without deleting the conflicting row again, there is a uniqueness violation.") · Kafka 4.1 Design("Log compaction ensures that Kafka will always retain at least the last known value for each message key") · 원본 두 편의 절 이름(「재생 비용과 스냅샷」 · 「판별 기준 — 언제 쓰나」 · ops-patterns/16 의 재생 중 검증 금지와 잔액 −4000 의 예).

다시 계산한 것(모두 글과 같음): 1000 − 700 − 700 = −400(이벤트 3 + 2 = 5) · 1000 − 700 = 300(이벤트 4) · 999,863 + 137 = 1,000,000 · 코드의 `for (int i = snapV; …)` 는 0 부터 세는 목록에서 스냅샷 다음 이벤트부터 읽어 `version > snapshot.version` 과 맞는다.

열지 않은 출처(의심은 없다): DDIA 1판 11장(책).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 23-orchestration-vs-choreography

본 것: `2-summary.md` 245줄 · `1-question.md` 18줄 · `3-answer.md` 67줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:135` | 이해 | "결제 90건이 사라졌는데 LAG는 0이다." → "주문 90건은 결제조차 되지 않았는데 LAG는 0이다." | 바로 위 출력은 `결제 행 10` 이다. 11 ~ 100번은 처리된 적이 없으므로 있던 결제가 사라진 것이 아니라 결제가 일어나지 않았다(같은 글의 장애 3 도 "결제조차 안 됐다"고 적는다) | 고침 |

출처로 맞춰 본 것(모두 글과 같음): microservices.io "Saga"("Choreography - each local transaction publishes domain events that trigger local transactions in other services" · "Orchestration - an orchestrator (object) tells the participants what local transactions to execute" · 두 예의 걸음 — `PENDING` 주문 · `Reserve Credit` 명령) · Azure "Choreography"(오늘의 판 — "Under load, it can introduce performance bottlenecks and be the single point of failure (SPoF). When the orchestrator fails or becomes overloaded, the failure can propagate …" · "Without a central orchestrator holding the full transaction state, no single component has a complete view of an in-flight business operation. You must consistently use distributed tracing and correlation identifiers to maintain observability." · "Event schema evolution.") · Azure "Saga"("Pessimistic view: Reorder the sequence of the saga so that data updates occur in retryable transactions to eliminate dirty reads." · "Semantic lock") · KafkaConsumer javadoc 4.1(`commitSync()` 의 "Commit offsets returned on the last poll() for all the subscribed list of topics and partitions.") · 원본 `systems/orchestration-choreography` 의 「격리성 부재에 대한 대응」 표("비관적 뷰 — 조회 시 최악을 가정해 보여준다") · 비교표의 "긴 흐름 (3단계 이상)" · 판단 문장.

다시 계산한 것(모두 글과 같음): skip-dup 100 − 10 = 90(결과 이벤트 90) · 버그 실행에서 결제 10 · COMPLETED 9 · PENDING 91 · 결과 이벤트 9 · 결제되지 않은 주문 90 · 조정자가 id 50 에서 멈춘 동안 `DONE 49` · `PAYMENT_REQUESTED 1`.

열지 않은 출처(의심은 없다): Richardson 『Microservices Patterns』 4장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 24-conflict-resolution-and-crdt

본 것: `2-summary.md` 266줄 · `1-question.md` 19줄 · `3-answer.md` 58줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:59` | 이해 | "문서는 `true`를 권하고, 2.0부터 …" → "문서는 `allow_mult=true`를 권하고, 2.0부터 …" | 바로 앞 문장이 `last_write_wins=true` 라서 `true` 가 어느 설정인지 읽히지 않았다(LWW 를 권한다고 읽힌다). Riak KV "Causal Context": "In general, we recommend always setting allow_mult to true." <https://docs.riak.com/riak/kv/latest/learn/concepts/causal-context/index.html> · "Conflict Resolution" 은 LWW 를 "we advise against LWW as a general conflict resolution strategy"라고 적는다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Cassandra 5.0 "Dynamo"("every mutation is timestamped (including deletes)" · "LWW-Element-Set CRDT" · "from the coordinator node's clock" · "Cassandra's correctness does depend on these clocks, so make sure a proper time synchronization process is running such as NTP." · "separate mutation timestamps to every column") · Cassandra "Tombstones"(`latest` 는 오늘 5.0 쪽을 연다 — "Its default value is 864000 seconds (ten days)" · "This kind of deleted but persistent object is called a zombie.") · CQL DML 의 `WRITETIME` · Riak KV 2.2 "Conflict Resolution"(`allow_mult` 가 `false` 면 "does not return siblings to the client" · `last_write_wins` 가 `true` 면 "foregoes the use of all internal conflict resolution strategies when making writes, effectively disregarding all previous writes") · Riak "Causal Context"("In Riak versions 2.0 and later, we recommend using dotted version vectors instead" · "reducing the likelihood of sibling explosion") · Dynamo 2007(4.4 의 "an "add to cart" operation is never lost. However, deleted items can resurface." · 6.3 의 "99.94% of requests saw exactly one version") · Shapiro 외 RR-7687(2.2 의 Strong Convergence · Theorem 2.1 "Assuming eventual delivery and termination" · Theorem 2.2 "Assuming causal delivery of updates and method termination" · 3.2 "CvRDTs and CmRDTs are equivalent") · RR-7506(3.3.5 Observed-Remove Set — 연산 기반 명세) · arXiv 1503.09052 와 1210.3368 의 제목 · 저자 · 해.

다시 계산한 것(모두 글과 같음): 1050 − 100 = 950 < 1000 · 3 + 5 + 2 = 10 · 3 + 5 + 2 + 5 + 3 = 18 · max(4, 6) = 6 · (10 + 2) − (3 + 4) = 5 · 100 − 70 − 70 = −40 · 태그 1000 + 툼스톤 1000 = 2000 · 그림의 `vM {A:2, B:2}` 는 칸별 max `{A:2, B:1}` 에 쓰는 쪽 칸 +1 로 정답 4 의 context 와 맞는다.

열지 않은 출처(의심은 없다): DDIA 1판 5장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-impossibility-results

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 81줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:48` · `:285` | 사실 | "The Generals Paradox"(466쪽) · Two Phase Commit Protocol(467쪽) → (465쪽) · (466쪽) | 글이 단 PDF <https://jimgray.azurewebsites.net/papers/dbos.pdf> 에서 "5.8.3.3.1. THE GENERALS PARADOX"는 머리에 465 가 찍힌 쪽에 있고(증명의 끝 "This contradiction proves that no such protocol P exists."도 같은 쪽), "5.8.3.3.2. THE TWO PHASE COMMIT PROTOCOL"은 466 이 찍힌 쪽에서 시작한다. 쪽 번호는 쪽의 맨 위에 있다(첫 쪽이 393). 위키백과 "Two Generals' Problem"도 "starting on page 465"라고 적는다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Gray 1978("no fixed length protocol exists: Let P be the shortest such protocol. Suppose the last messenger in P gets lost. Then either this messenger is useless or one of the generals doesn't get a needed message. By the minimality of P, the last message is not useless …" · 도쿄의 컴퓨터와 독일 Fuessen 의 현금 지급기 · "If however, the restriction that the protocol have some finite fixed maximum length is relaxed then a solution is possible. The protocol about to be described may require arbitrarily many messages.") · 위키백과 원문(Akkoyunlu · Ekanadham · Huber 1975 가 처음 발표 · Gray 1978 이 이름을 붙임) · FLP 1985(서론의 "no completely asynchronous consensus protocol can tolerate even a single unannounced process death" · "delivers all messages correctly and exactly once" · 시계와 죽음 감지의 두 가정 · 2절 Consensus Protocols · "totally correct in spite of one fault" · Lemma 2 · Lemma 3 · Theorem 1 의 단계 구성("A queue of processes is maintained … earliest first") · 4절 Theorem 2 "a strict majority of the processes are alive initially" · 5절 "These results do not show that such problems cannot be "solved" in practice" · "termination might be required only with probability 1") · Ben-Or 1983(Theorem 1 의 N > 2t · 그 아래 Remark 의 "network partition") · Chandra · Toueg 1996(eventual weak accuracy "There is a time after which some correct process is never suspected by any correct process" · 정상 과반) · Raft 5.6 의 부등식 · Paxos Made Simple 2.4("must use either randomness or real time—for example, by using timeouts") · Kafka `4.1` 가지의 `docs/design/design.md`("it is important to read the fine print" · "Since 0.11.0.0, the Kafka producer also supports an idempotent delivery option" · "Exactly-once delivery for other destination systems generally requires cooperation with such systems" · Kafka Streams 와 `read_committed`).

다시 계산한 것(모두 글과 같음): 실험 A 의 코드를 작은 스크립트로 옮겨 k = 1 ~ 8 을 다시 돌렸다 — 실행 수 · 규칙 수(4 · 6 · 9 · 12 · 16 · 20 · 25 · 30) · 일치 1 · 공격 0 · 불일치 규칙 수가 출력과 같다. 실험 B 는 시드를 알 수 없어 기댓값으로만 보았다(유실 약 10% · 전송 1 ÷ 0.81 ≈ 1.23배 · 중복 약 10% · 크래시 5% — 출력의 993 · 12277 · 949 · 489 가 그 둘레다).

열지 않은 출처(의심은 없다): DDIA 1판 8 · 9장(책) · Dwork · Lynch · Stockmeyer 1988(글이 주소를 달지 않았고 한 줄 요약만 쓴다).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 05 의 합

사실 1 · 질문정답 1 · 낡음 1 · 이해 2 · 문장 0 · 제안 1 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다. 정답 글은 `22` 의 정답 5 에 두 줄(판을 못 박음 · 3.0 의 기본값). 제목 줄 · 질문과 정답의 번호와 수(10 · 9 · 9 · 10 · 9) · 파일 목록은 다섯 주제 모두 `origin/main` 과 같다.

### 다른 영역에 알릴 것(묶음 05)

- `cs/database/31-cache-key-versioning-and-serialization` 의 `2-summary.md:60` · `3-answer.md:29` 가 Jackson `FAIL_ON_UNKNOWN_PROPERTIES` 의 기본값을 판 없이 "`true`다"라고 적는다 — Jackson 3.0 부터는 `false` 다(`cs/api-design` 의 `01` · `07` · `28` 은 이미 두 판을 나눠 적었다).

### 다음 묶음이 알아야 할 것(묶음 05)

- 이 다섯에서도 따옴표와 수는 거의 모두 출처와 맞았다. 나온 결함은 **인용한 문서의 쪽 번호**(PDF 의 쪽 머리 숫자와 한 쪽 어긋남) · **라이브러리의 큰 판이 올라 뒤집힌 기본값**(Jackson 2 → 3) · **질문이 묻는데 정리 글에는 원본을 가리키는 한 줄뿐인 것** · **바로 앞 문장 때문에 어느 설정인지 흐려진 `true`** 였다.
- 글이 "원본 ○○에 있다"고만 하고 넘긴 내용을 질문이 묻는지 본다 — 이 영역의 뒤쪽 주제는 원본 글(`systems/` · `ops-patterns/`)을 가리키며 줄인 곳이 많다.
- Kafka 4.1 문서의 절 번호는 4.1.0 태그의 `docs/toc.html` 로 맞춘다(4.1 에서 Share Groups 가 들어와 Replication 이 4.9 · Log Compaction 이 4.10). 누리집의 새 꼴에는 절 번호가 없다.
- 받아 둔 원문에 더한 것: Kafka 4.1.0 `docs/` 의 design · implementation · upgrade · toc · ops 와 `LogSegment.java` · `4.1` 가지의 `design.md` · Fowler "Event Sourcing" · PostgreSQL 17 62.5 · jackson-databind 의 `DeserializationFeature.java` 두 판 · Azure "Choreography" · Cassandra Tombstones · DML · Riak 의 두 쪽 · Shapiro 의 보고서 둘 · FLP 1985 · Gray 1978 · Ben-Or 1983 · Chandra · Toueg 1996 · 위키백과 "Two Generals' Problem" — 뒤 묶음(26 · 28 · 29 · 33)에서 다시 쓸 수 있다.

## 묶음 06 (26 ~ 30)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다(모두 1,808줄). 실험은 다시 돌리지 않았고(컨테이너를 쓰지 않았다) 출력의 수를 손으로 다시 계산해 "관찰" 줄 · 정답과 맞춰 보았다.

### 26-hybrid-clocks-and-truetime

본 것: `2-summary.md` 280줄 · `1-question.md` 19줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:221` | 사실 | "상한을 키우면 안전해지지만 commit wait·읽기 재시작이 늘어난다(CockroachDB `--max-offset` 문서)." → "상한을 키우면 안전해지지만 대가가 따른다. Spanner에서는 commit wait(약 2ε)가 길어진다. CockroachDB에서는 장애에서 복구하는 시간이 길어지고, 불확실성 때문에 읽기를 다시 시작하는 일도 잦아진다(`--max-offset` 문서)." | 근거로 든 문서가 말하는 대가는 둘이고 commit wait 는 없다 — `cockroach start` 의 `--max-offset`: "Increasing this value will increase the time to recovery of failures as well as the frequency of uncertainty-based read restarts." <https://www.cockroachlabs.com/docs/stable/cockroach-start>. commit wait 가 ε 에 비례하는 것은 Spanner 쪽이다(논문 4.2.1 "the expected wait is at least 2 ∗ ε̄") | 고침 |
| `2-summary.md:47` · `:255` | 사실 | "pt에서 ε 이상 벗어나지 않는다" · "ε 이상 벗어나지 않게 한다" → "ε보다 멀리 벗어나지 않는다" · "ε보다 멀리 벗어나지 않게 한다" | 같은 줄에 적힌 식이 `|l.f − pt.f| ≤ ε` 이다 — 차이가 꼭 ε 인 경우는 허용된다. "ε 이상 벗어나지 않는다"는 `< ε` 로 읽힌다. Kulkarni 외 2014 "Corollary 1. For any event f, |l.f − pt.f| ≤ ε" <https://cse.buffalo.edu/tech-reports/2014-04.pdf> | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Kulkarni 외 2014(Figure 5 의 보내기 · 받기 규칙 네 갈래 · Theorem 1 · 2 · Corollary 1 · Corollary 3 "c.f ≤ N ∗ (ε + 1)" 과 그 증명의 "physical clock of a node is incremented by at least one between any two events on that node" · 3.4 의 "HLC only reads the physical clock but does not update it" · 6 Discussion 의 "most significant 48 bits" · "microsecond granularity" · "16 bits remain for c and allows it room to grow up to 65536") · Spanner 2012(3 의 `TT.now()` · `TT.after` · `TT.before` · "analogous to UNIX time with leap-second smearing" · "The majority of masters have GPS receivers" · Armageddon masters · "a variant of Marzullo's algorithm" · "varying from about 1 to 7 ms over each poll interval. ε̄ is therefore 4 ms most of the time" · 30초 · 200 microseconds/second · "sawtooth bounds from 0 to 6 ms. The remaining 1 ms comes from the communication delay to the time masters" · 주파수가 벗어난 기계의 축출 · 4.1.2 의 Start · Commit Wait 와 네 줄 증명 · 4.2.1 "at least 2 ∗ ε̄ … typically overlapped with Paxos communication" · 5.1 "commit wait is about 5ms") · CockroachDB `cockroach start`(`--max-offset` "Default: 500ms") · Transaction Layer("out of sync with at least half of the other nodes in the cluster by 80% of the maximum offset allowed, it crashes immediately" · "violations of single-key linearizability between causally dependent transactions" · non-blocking 범위의 "commit-wait" · read refreshing) · Operational FAQs(vMotion · `server.clock.forward_jump_check_enabled` · `--clock-device` 와 "you should not enable … because forward jumps will be expected and harmless" · "Google and Amazon have time sources that are compatible with each other … incompatible with the default NTP pool") · MIT 6.5840 일정("mar 31 LEC 12: Spanner — Read Spanner (2012)").

다시 계산한 것(모두 글과 같음): 실험 1 의 네 줄(A +40ms — 1040 · 받기 (1040,1) · 보내기 (1040,2) · A 받기 pt 1051 → (1051,0)) · 2b 의 다섯 줄(15000 − 5001 = 9999 · 8999 · 4999 · 1 · 0) · 실험 3 의 평균 대기 2ε + 1(8001 · 14001) 과 위반 비율의 기댓값(끔: 두 균등 어긋남의 차가 0 ~ 0.5ms 를 넘을 확률 약 0.47 · ±7000µs: (14000 − 8250)² ÷ (2 × 14000²) ≈ 0.084 · ±10000µs: ≈ 0.173 — 출력 46940 · 8432 · 17063 이 그 둘레다) · 정답 2 의 계산.

낡음으로 본 것: 글은 `cockroach start` 문서의 판을 "v26.3"으로 적었고, 글이 단 `stable` 주소는 오늘 v26.4 를 연다. `--max-offset` 의 기본값(500ms) · 80% 규칙 · FAQ 의 문장은 v26.4 에서도 같아 고치지 않았다.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 27-chain-replication-and-striping

본 것: `2-summary.md` 298줄 · `1-question.md` 19줄 · `3-answer.md` 92줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:154` | 이해 | "핫 원장 0이 놓인 bookie 0·1·2에 9000씩 더 얹혔다." → "핫 원장 0의 9000개가 bookie 0·1·2에 놓여, 이 세 대가 나머지 두 대보다 8000씩 많다(20000 대 12000)." | 바로 위 출력은 `[20000, 20000, 20000, 12000, 12000]` 이다. 순환 배치에서 bookie 마다 원장 12개가 놓이고, 0 · 1 · 2 는 그 가운데 하나가 9000개짜리라 11 × 1000 + 9000 = 20000, 3 · 4 는 12 × 1000 = 12000 — 차이는 8000 이다. "9000씩 더"는 출력과 맞지 않는다 | 고침 |
| `2-summary.md:194` | 문장 | "bookie의 `journalSyncData`(기본 true)는 저널을 fsync한 뒤 확인한다." → "`journalSyncData`(기본 true)가 켜져 있으면 bookie는 저널을 fsync한 뒤 확인한다." | 설정 이름이 "확인한다"의 주어로 읽혔다. 뜻은 그대로다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): MIT 6.5840 2026 L13 노트(두 접근 · "must handle split-brain syndrome … often uses paxos/raft" · ROWA · "N replicas can survive N-1 failures" · 헤드 · 테일 · 중간 장애와 체인 늘리기 · The Question · "p/b slow if even one server slow, quorum tolerates temporary slow minority" · 장애 탐지기의 딜레마 · "a terabyte at a gigabit/second takes two hours!" · rndpar 와 서버 셋이 함께 죽는 경우) · CR FAQ("Raft, for example, is not good at for replicating large amounts of data" · 분할 때 "safe (linearizable), but not very live" · "the paper doesn't explain how to avoid it" · 테일의 리스) · van Renesse · Schneider 2004("Servers are assumed to be fail-stop" · "at most t − 1 of the servers" · "reliable FIFO link" · Update Propagation Invariant 의 `Hist^j ⪯ Hist^i`) · BookKeeper 4.17.3 "The BookKeeper protocol"(메타데이터의 칸 · "E >= Qw >= Qa … the ledger creation operation will fail" · write quorum 의 `(entryid % E)` 와 표의 여섯 줄 · "There are only E distinct write quorums" · "The system can tolerate Qa – 1 failures without data loss." · "only if all entries with lower entry ids in the ledger have already been acknowledged" · 새 fragment 와 CAS · "(Qw - Qa)+1 bookies from each write quorum" · "LedgerFenced should be treated like a timeout" · "BookKeeper does not provide leader election") · BookKeeper 설정 참조(`journalSyncData` — "By default, data sync is enabled" · AutoRecovery 의 `ensemblePlacementPolicy` 기본 `RackawareEnsemblePlacementPolicy`) · "BookKeeper administration"("Ideally, the directories specified journalDirectory and ledgerDirectories should be on difference devices.") · concepts 의 striping · 원본 `systems/striping` 의 세 대목("2대까지 죽어도 안전" · "(확인 필요)" · 정답 3 의 "6ms 수준"). Kafka 4.1 의 `acks=all` 과 `replica.lag.time.max.ms` 30000 은 묶음 05 에서 받아 둔 원문으로 보았다.

다시 계산한 것(모두 글과 같음): [A] · [B] 의 합(2 + 2 + 2 · 2 + 20 + 2) · 프라이머리 + 가장 느린 백업(2 + 2 · 2 + 20) · 느린 노드에 남은 일(200 × 20ms = 4000ms 에서 쓰기에 든 약 420ms 를 뺀 값이 3593ms 둘레) · [C] 의 5 × 6000 = 10000 × 3 · 세 배치의 합이 모두 84000 · 최대/평균 28000 ÷ 16800 = 1.67 · 23000 ÷ 16800 = 1.37 · 20000 ÷ 16800 = 1.19 · 펜싱 (3 − 2) + 1 = 2.

남긴 것: `2-summary.md:252` 의 `[?]`(랙마다 bookie 수가 다를 때의 쏠림)는 글이 스스로 확인하지 못했다고 표시한 문장이라 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 28-consensus-paxos

본 것: `2-summary.md` 294줄 · `1-question.md` 18줄 · `3-answer.md` 76줄. 문제 없음.

출처로 맞춰 본 것(모두 글과 같음): Lamport "Paxos Made Simple"(2.1 의 안전성 조건 셋 · "customary asynchronous, non-Byzantine model" · 2.2 의 "There is an obvious generalization of a majority" · P1a 와 "assuming unique proposal numbers" · 2.3 "a value could be chosen with no learner ever finding out" · 2.4 의 distinguished proposer 와 "must use either randomness or real time" · 2.5 "each process plays the role of proposer, acceptor, and learner" · "An acceptor records its intended response in stable storage before actually sending the response" · "disjoint sets of numbers" · "Each proposer remembers (in stable storage) the highest-numbered proposal it has tried to issue" · 3 의 135 ~ 140 예와 no-op) · MIT 6.5840 2026 L4 노트("tricky b/c "chosen" is system-wide property" · "protocol will not change its mind" · "note: majority is out of all servers, not just out of live ones" · "2f+1 servers can tolerate f failed servers" · "no majority -> cannot proceed" · "if there's evidence that agreement *might* have been reached already, must act as if it had been." · "n=12 sees both vA and vB, but must choose vB" · "why does accept handler check n >= n_p?" · "oops, for a while A was chosen, then changed to B!" · "if lost, do not re-join!") · Raft 논문 10절("The algorithms for Chubby and Spanner have not been published in detail, though both claim to be based on Paxos.") · 5.4.1 의 선거 제한.

다시 계산한 것(모두 글과 같음): 실험 1 ~ 4′ 의 다섯 흐름을 규칙대로 손으로 따라가 선택된 값의 목록이 출력과 같음을 보았다(3 은 세 대가 모두 `p2` 까지 받은 뒤 `a1A` 가 S1 · S2 에, `a2B` 가 S2 · S3 에 · 4 는 S2 가 `np` 를 잃고 `a10X` 를 받아 X 가 S1 · S2 로) · 실험 6 의 C(5,2) = 10 · C(10,2) = 45 · 서로소 쌍 10 × C(3,2) ÷ 2 = 15 · 크기 3 은 0.

열지 않은 출처(의심은 없다): DDIA 1판 9장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 29-outbox-vs-dispatch-log

본 것: `2-summary.md` 201줄 · `1-question.md` 17줄 · `3-answer.md` 52줄. 문제 없음.

출처로 맞춰 본 것(모두 글과 같음): microservices.io "Pattern: Transactional outbox"("Messages are guaranteed to be sent if and only if the database transaction commits" · "The Message relay might publish a message more than once. It might, for example, crash after publishing a message but before recording the fact that it has done so." · "a message consumer must be idempotent") · 같은 영역 `16-outbox-and-dual-write` 의 실험 기록("94회 재시작 후 수동 중단" · "전체 658, 서로 다른 7" · 배치 10 · 7번째 발행 직후 halt · 미발행 200 · 실험 A · B · `halt` 로 진짜 프로세스를 죽임) · 원본 `systems/outbox-vs-dispatch-log` 의 절(비교표 · 상태형 · 사건형의 예 · 성립 조건 둘 · 「현장에서 만나는 상황」 · 전량 스캔의 비용 · 다른 저장소에 두면 안 되는 이유 · 폴링 vs CDC).

다시 계산한 것(모두 글과 같음): 100 × 3 = 300 · 실시간 경로에서 빠진 20(끝자리 0 의 `APPROVED` 10 + 끝자리 3 의 `SHIPPED` 10) → 280 · 상태형 소비자의 틀린 주문 10(끝자리 3) · `APPROVED` 90 · 배치 1회차의 대상 20(현재 상태 `SHIPPED` 에 로그가 없는 끝자리 3 과 5) · 300 − 290 = 중복 10 · 2회차 0.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 30-batch-and-stream-processing

본 것: `2-summary.md` 278줄 · `1-question.md` 18줄 · `3-answer.md` 74줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:44` | 이해 | "`<the, 1>` 수천 개 → `<the, 3842>` 하나" → "… `<the, 3842>` 하나 — 3842는 예시" | 논문 4.3 에는 "hundreds or thousands of records of the form <the, 1>" 까지만 있고 3842 라는 수는 없다. 같은 줄이 "(§4.3)"을 근거로 달아 논문의 수로 읽힌다. `cs/README.md` 의 규칙("설명용으로 든 수치는 (예시)를 붙인다")대로 표시했다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Dean · Ghemawat 2004(3.1 의 "hash(key) mod R). The number of partitions (R) and the partitioning function are specified by the user" · "an external sort is used" · 3.3 의 끝난 map 의 재실행과 끝난 reduce · "We rely on the atomic rename operation" · 결정적 함수의 전제 · 3.5 "M = 200,000 and R = 5,000, using 2,000 worker machines" · 3.6 "takes 44% longer to complete when the backup task mechanism is disabled" · 4.3 "commutative and associative") · Flink 2.1 "Timely Stream Processing"(처리 시간 "the system clock of the machines that run the respective operator" · 이벤트 시간 "occurred on its producing device … the progress of time depends on the data, not on any wall clocks" · "A Watermark(t) declares that event time has reached time t in that stream, meaning that there should be no more elements from the stream with a timestamp t' <= t" · "Such an operator's current event time is the minimum of its input streams' event times." · late elements) · Kafka 4.1.0 `docs/streams/core-concepts.html`("stream time" · "a record is discarded if its timestamp dictates it belongs to a window, but the current stream time is greater than the end of the window plus the grace period" · "commits on the input topic offsets, updates on the state stores, and writes to the output topics will be completed atomically instead of treating Kafka as an external system that may have side-effects" · "requires brokers version 2.5 or newer") · 4.1.0 `StreamsConfig.java`(`processing.guarantee` 의 기본 `AT_LEAST_ONCE` · 허용 값 둘) · 4.1.0 `TimeWindows.java`("aligned to the epoch … the first window starts at timestamp zero" · `ofSizeWithNoGrace` 의 CAUTION) · 4.1.0 `KStreamWindowAggregate.java`(`windowCloseTime = observedStreamTime - windows.gracePeriodMs()` · `if (windowEnd > windowCloseTime)`) · 4.1.0 `AbstractKStreamTimeWindowAggregateProcessor.java`("Skipping record for expired window. topic=[{}] partition=[{}] offset=[{}] timestamp=[{}] window={} expiration=[{}] streamTime=[{}]" · `droppedRecordsSensor.record()`) · MIT 6.5840 일정(LEC 1 의 준비 읽기 MapReduce (2004) · Lab 1) · 같은 영역 `17` 의 4절 · `systems/straggler` 의 Speculative Execution.

다시 계산한 것(모두 글과 같음): 스큐의 합 62469 + 12468 + 12460 + 12603 = 100000 · 솔팅 1단계의 합 100000 · 2단계의 합 252 + 249 + 251 + 251 = 1003(= 소금을 붙인 키 4 + 다른 키 999) · 62469 ÷ 약 12500 ≈ 5배 · 윈도 실험의 일곱 줄을 소스의 식(`윈도 끝 > stream time − grace`)으로 따라감(`t=4s`: 10 > 12 − 5 · `t=5s`: 10 > 20 − 5 가 거짓이라 버려짐 · `t=13s`: 20 > 15) · 정답 7 의 표.

낡음으로 본 것: 글은 Kafka Streams 를 4.1.0, Flink 문서를 2.1 로 못 박아 적었다. 그 판의 원문과 맞아 고치지 않았다.

열지 않은 출처(의심은 없다): DDIA 1판 10 · 11장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 06 의 합

사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 제안 0 · 확인하지 못함 0. 질문의 글(`1-question.md`)과 정답 글(`3-answer.md`)은 고치지 않았다. 제목 줄 · 질문과 정답의 번호와 수(10 · 10 · 9 · 8 · 9) · 파일 목록은 다섯 주제 모두 `origin/main` 과 같다.

### 다음 묶음이 알아야 할 것(묶음 06)

- 이 다섯은 따옴표 · 절 번호 · 실험의 수가 거의 모두 출처와 맞았다(`28` · `29` 는 고친 곳이 없다). 나온 결함은 **근거로 든 문서가 말하지 않는 대가를 그 문서에 붙인 문장**(다른 제품의 대가와 한 줄에 섞임) · **`≤` 를 "이상 … 않는다"로 옮긴 경계 낱말** · **출력의 차이(8000)를 원장의 크기(9000)로 적은 관찰 줄** · **논문 절 번호 곁에 놓인 설명용 수** 였다.
- 실험의 "관찰" 줄은 출력의 수로 직접 빼 보아야 드러난다 — 합이 맞아도 "얼마나 더"가 틀릴 수 있다.
- CockroachDB 의 `stable` 주소는 오늘 v26.4 를 연다(글의 표기는 v26.3). 뒤 주제가 같은 문서를 가리키면 기본값이 그대로인지만 본다.
- 받아 둔 원문에 더한 것: Kulkarni 외 2014 · Spanner 2012 · CockroachDB 의 세 쪽 · 6.5840 L13 노트와 CR FAQ · van Renesse · Schneider 2004 · BookKeeper 의 protocol · 설정 참조 · administration · concepts · "Transactional outbox" · MapReduce 2004 · Flink 2.1 time · Kafka 4.1.0 의 `core-concepts.html` · `StreamsConfig.java` · `TimeWindows.java` · `KStreamWindowAggregate.java` · `AbstractKStreamTimeWindowAggregateProcessor.java` — 뒤 묶음(31 · 33 과 스트림 · 저장소 쪽)에서 다시 쓸 수 있다.

## 묶음 07 (31 ~ 36)

기준 `origin/main` = `a6b11ef7`. 검사기(`check_notes.py --all`)는 시작할 때 873 PASS / 0 FAIL, 끝난 뒤 873 PASS / 0 FAIL. 여섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 출처는 2026-12-23 에 `curl` · `gh api` 로 직접 받았고(요약 도구로 본 것 없음) 받아 둔 원문은 저장소에 싣지 않았다. Java 21 · Redis · Kafka 실험은 다시 돌리지 않았다(컨테이너를 쓰지 않았다) — 출력의 수는 손과 작은 스크립트로 다시 계산해 맞춰 보았다. Node 18 로 도는 둘(`33` 의 Yjs 13.6.33 · `36` 의 유체 모델)은 저장소 밖에서 다시 돌렸다.

### 31-byzantine-and-blockchain

본 것: `2-summary.md` 274줄 · `1-question.md` 19줄 · `3-answer.md` 97줄. 문제 없음.

출처로 맞춰 본 것(모두 글과 같음): Castro · Liskov 1999(초록과 1절의 "only 3% slower" · 1절 "an efficient authentication scheme based on message authentication codes during normal operation; public-key cryptography … is used only when there are faults" · 2절 "We assume independent node failures" 와 서로 다른 구현 · N-version · 3절의 `n − f` 논증과 "delay(t) does not grow faster than t indefinitely" · delay 의 정의("the time between the moment t when a message is sent for the first time and the moment when it is received by its destination (assuming the sender keeps retransmitting…)") · "it must rely on synchrony to provide liveness; otherwise it could be used to implement consensus in an asynchronous system, which is not possible" · 4절 "the additional replicas degrade performance (since more and bigger messages are being exchanged) without providing improved resiliency" · 주 = `v mod |R|` · 4.1 의 `f + 1` 응답 · 4.2 · 4.3 Garbage Collection · 4.4 View Changes · 5.2 Cryptography) · Nakamoto 2008(4절 "one-IP-address-one-vote … could be subverted by anyone able to allocate many IPs" · "one-CPU-one-vote" · "a moving average targeting an average number of blocks per hour" · 5절 가장 긴 사슬 · 11절의 표 값과 "P < 0.001" 의 z = 5 · 24 · "the attacker's potential progress will be a Poisson distribution") · MIT 6.5840 L20 노트(머리말 "6.5840 2026 Lecture 20: Bitcoin" · "appear, then disappear!" · "should wait for a few" 블록 · "51% attack" · "10 minutes * 1 MB blocks -> about 5 transactions/second") · L21 노트(머리말 "6.5840 2024 Lecture 22" — 글이 그렇게 적어 둠 · "BFT is not widely-used today / people rely on prevention and detection of compromised nodes" · "Stellar generalizes PBFT" · "IBM's hyperledger uses PBFT" · design 2 의 "f+1 matching replies might be f bad nodes and just 1 good" · "so all sets of 2f+1 overlap in at least one good node" · "is it OK to trigger a view change if just one replica asks? no: faulty replicas might cause constant view changes" · "primary is v mod n") · 6.5840 2026 일정표(LEC 20 Bitcoin · LEC 21 Byzantine Fault Tolerance) · Lamport "Paxos Made Simple" 2.1 · 2.3 의 두 문장 · 원본 `ops-patterns/18-blockchain` 의 측정(12 · 235 · 2,173 · 25,807회).

다시 계산한 것(모두 글과 같음): 이중 발언 표의 일곱 줄(`2q − n` · `≥ f + 1` · `q ≤ n − f`) · 11절의 식을 옮겨 q = 0.1 의 z = 1 · 2 · 5 · 10 과 q = 0.3 의 z = 5 · 10 · 24(0.0008106 — 논문 표에는 z = 24 가 없고 글은 "재계산"이라 적음) · 블록 경주의 정확한 값(음이항 분포로 q = 0.1, z = 5 는 0.0017818 · q = 0.3, z = 24 는 0.0040007 · z = 1 은 0.2) · 0.00001 × 200000 = 2회.

열지 않은 출처(의심은 없다): DDIA 1판 8장(책).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 32-distributed-cache-consistency

본 것: `2-summary.md` 373줄 · `1-question.md` 18줄 · `3-answer.md` 103줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:209` | 이해 | "Gutter는 어떤 키든 가질 수 있어서 모든 무효화를 Gutter에도 보내야 하고, 그러면 삭제 트래픽이 최소 두 배가 된다." → "…가질 수 있어서, 무효화를 보내려면 모든 무효화를 Gutter에도 보내야 하고 그러면 삭제 트래픽이 최소 두 배가 된다 — 그래서 보내지 않는다는 것이다." | L16 노트의 물음은 "why aren't invalidates (deletes) sent to Gutter servers?" 이고 추측은 그 까닭이다("so all invalidates would have to be sent to Gutter / this at least doubles delete traffic"). 앞 문장은 실제로 보낸다는 말로 읽혀 바로 윗줄("Gutter에 무효화를 보내지 않아도 되게 한다")과 어긋났다. 정답 7 은 처음부터 "무효화를 보내려면"으로 적혀 있다 | 고침 |

출처로 맞춰 본 것(모두 글과 같음): Nishtala 외 2013(2절 "deletes are idempotent" · 3.2.1 Leases 의 stale set · thundering herd 정의 · "64-bit token" · "load-link/store-conditional" · "only once every 10 seconds per key" · "within a few milliseconds" · 17K/s → 1.3K/s · stale values · 3.2.3 Replication Within Pools · 3.3 의 "approximately 1%" · "Entries in Gutter expire quickly to obviate Gutter invalidations" · "a single key can account for 20% of a server's requests" · "by 99% and converts 10%–25% of failures into hits each day" · "exceed 35% in under 4 minutes and often approach 50%" · 4.1 의 mcsqueal · "only 4% of all deletes issued" · "an 18× improvement in the median number of deletes per packet" · 웹 서버 방송의 두 문제와 "rolling restart" · 로그 재생 · 4.3 의 "a few hours instead of a few days" · "two second hold-off" · "The failure of the add indicates that newer data is available" · 5절 "best-effort eventual consistency" · remote marker 세 단계 · "one operation may delete a remote marker that should remain present" · "Databases and mcrouters buffer deletes" · 7.3 의 "one out of a million deletes" · 네 9 · 다섯 9 · 세 9 · 네 9) · MIT 6.5840 2026 L16 노트("performance vs consistency vs practicality" · look-aside · "a 1% decrease in hit rate *doubles* DB load" · "they mean how out-of-date a read might be" · "eventual consistency / *and* \"read-your-own-writes\"" · set 대신 delete 의 경합 · lease · "why not have only DB install values in mc" 의 두 답 · LRU) · Redis "Client-side caching"(저장소 원문과 누리집 둘 다 — "the server may evict an older entry by pretending that such key was modified (even if it was not)" · "if the connection is lost, the local cache is flushed" · BCAST 는 서버 메모리를 쓰지 않음 · OPTIN · NOLOOP).

다시 계산한 것(모두 글과 같음): 1,000 − 100 = 900 · 재실행 범위(고착 2 ~ 7 · 동시 miss 26 ~ 50)가 본문 · 장애 절 · 정답 · 실험 목록에서 서로 맞음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 33-collaborative-editing-ot-and-sequence-crdt

본 것: `2-summary.md` 285줄 · `1-question.md` 19줄 · `3-answer.md` 68줄. 문제 없음.

출처로 맞춰 본 것(모두 글과 같음): Wikipedia "Operational transformation"(원문 위키 글 — CP1/TP1 의 식과 "required only if the OT system allows any two operations to be executed in different orders" · CP2/TP2 와 그 전제 · "pioneered by C. Ellis and S. Gibbs in the GROVE … system in 1989. Several years later, some correctness issues were identified" · 상태 벡터 · 비교표의 Jupiter 와 Wave 줄 — 제어 알고리즘 CP2/TP2 · 변환 함수 CP1/TP1 · "Central transformation server + stop'n'wait propagation protocol") · Google Wave OT 백서("The starting point for Wave OT was the paper \"High-latency, low-bandwidth windowing in the Jupiter collaboration system\"" · "Wave OT modifies the basic theory of OT by requiring the client to wait for acknowledgement from the server before sending more operations" · "a client can infer the server's OT path") · Figma 블로그 2019("They're a great way of editing long text documents with low memory and performance overhead, but they are very complicated and hard to implement correctly" · "combinatorial explosion of possible states" · "similar to a last-writer-wins register … except we don't need a timestamp because the server can define the order of events" · "the end result will be either AB or BC but never ABC" · 오프라인 재적용 · fractional indexing · 클라이언트 id 로 만드는 객체 id) · Yjs `INTERNALS.md`(v13.6.33 태그와 지금의 기본 가지 둘 다 — YATA 2016 · `originRight` · `ID(clientID, clock)` 와 Lamport Timestamp · run 과 쪼개짐 · "a cache of the 80 most recently looked up insert positions" · "insertions are … a sequential operation based CRDT, but deletions are treated as a simpler state based CRDT" · sync step 1) · Yjs README("We can't garbage collect deleted structs (tombstones) while ensuring a unique order of the structs" · Relative Positions) · y-protocols README("a client whose state has not been refreshed for 30 seconds is dropped locally") · Kleppmann 외 2019(Logoot · LSEQ 의 끼워짐 · "We performed tests with open source implementations … and observed this interleaving anomaly occurring in practice" · RGA 의 약한 끼워짐과 거꾸로 입력) · Local-first 글(일곱 이상의 셋째 "The network is optional" · "store all history, including character-by-character text edits … someone might reconnect to your shared document after six months away").

다시 돌린 것: `yjs@13.6.33`(오늘도 npm 의 `latest` · 2026-09-23 배포) 을 Node 18 로 — 동시 삽입이 한 문서로 수렴(이번에는 `abYXcd` — 글이 "실행마다 다를 수 있다"고 적은 대로) · 오프라인 병합 "Hi Bob Alice!"(단어가 섞이지 않음) · 순차 1만 글자 10015 B → 다 지운 뒤 24 B · 무작위 1만 글자 약 168 KB → GC 뒤 약 158 KB(글의 "점검 때 다시 짠 코드"의 수와 같은 자리) · 상대 위치 3. OT 의 두 예와 `[변환 없음]` 줄 · 커서 예는 손으로 따라가 맞음. 기대값 1/4 × 1/7 × 1만 ≈ 357 맞음.

낡음으로 본 것: Yjs 의 기본 가지는 14 판 후보(`v14.0.0-rc`)로 넘어가 있고 y-protocols README 는 `@y/protocols` 로 이름을 바꿨다. 글은 실험을 13.6.33 으로 못 박았고 글이 옮긴 문장은 두 판에 다 있어 고치지 않았다 — 14 가 정식으로 나오면 적용 절의 TypeScript 예(`doc.getText` · `Y.createRelativePositionFromTypeIndex`)를 다시 본다.

열지 않은 출처(의심은 없다): Ellis · Gibbs 1989(글은 위키 글이 옮긴 범위 — GROVE · 상태 벡터 · 우선순위 — 만 쓴다. "우선순위로 동률을 깼다"는 원 논문에서 확인하지 않았다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 34-message-routing-and-transformation

본 것: `2-summary.md` 324줄 · `1-question.md` 18줄 · `3-answer.md` 108줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:13` | 낡음 | "(Azure Pipes and Filters 문서의 \"monolithic module\" 문제)" → "(Azure Pipes and Filters 문서가 \"Context and problem\"에서 드는 문제 — 한 모듈이 순서 전체를 담으면 단계들이 서로 얽힌다)" | Azure 문서가 2026-11-16 에 고쳐 쓰였다(쪽의 `ms.date`). 지금 글에는 "monolithic module" 이라는 말이 없고 "If one module contains the whole sequence, tasks can become tightly coupled … Individual tasks can also become difficult to reuse … you can't scale or deploy them independently … harder to insert or reorder tasks" 로 적는다 <https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters> | 고침 |
| `2-summary.md:42` | 낡음 | "*Pipe*: 필터를 잇는 채널. 라우팅이나 다른 로직을 하지 않는다(Azure …)" → "…데이터를 나르기만 하고 처리 로직은 필터에 있다(Azure …)" | 같은 문서의 지금 문장은 "Pipes carry data between filters, while the filters contain the processing logic." — 라우팅을 따로 말하지 않는다 | 고침 |
| `2-summary.md:46` | 낡음 | "(Azure \"Idempotency\"·\"Repeated messages\")" → "(Azure \"Repeated messages and idempotency\")" | 지금 문서는 두 항목을 하나로 합쳤다: "Repeated messages and idempotency. A filter might send its result to the next step but fail before reporting that it finished. Retrying the work can then send the same result again. Design each filter to be idempotent" | 고침 |
| `2-summary.md:105` | 이해 | "10만 주문 중 5,872개가 미완성으로 남았다." → "10만 주문 중 5,872개 묶음이 미완성으로 버퍼에 남았다(완료되지 않은 주문은 100,000 − 94,125 = 5,875개다. 나머지 3개는 버퍼에도 없다 — 이 코드에서는 세 조각이 모두 유실돼 한 조각도 도착하지 않은 주문뿐이다)." | 출력의 `completed=94125` 와 `groups still buffered=5872` 를 빼 보면 3 이 남는다(타임아웃 쪽도 5719 + 153 = 5872). 글의 코드에서는 조각이 하나라도 오면 완료되거나 버퍼에 남으므로, 둘 어디에도 없는 주문은 조각이 하나도 오지 않은 것뿐이다(기댓값 0.02³ × 10만 = 0.8건) | 고침 |
| `3-answer.md:77` | 질문정답 | "두 경우 모두 오프셋은 늘지 않았다(`w34-orders:0:1` 그대로)." → "브로커가 거절한 이 전송에서도 오프셋은 늘지 않았다(`w34-orders:0:1` 그대로 — 1은 그 앞에 성공한 900,000바이트 한 건이다)." | 정리 글의 출력에서 `0:1` 은 900,000바이트가 들어간 **뒤**의 값이다("900KB는 들어가 오프셋 1까지 찼다"). 프로듀서가 거절한 첫 전송은 그보다 앞이어서 "`0:1` 그대로"일 수 없다 | 고침 |

고치지 않고 적어 두는 것: `2-summary.md:43` 과 정답 1 의 "처리량은 가장 느린 필터가 정한다(Azure)" — 지금 문서는 "The filter, pipe, or shared resource with the lowest capacity limits that rate"로 범위를 넓혀 적는다. 글의 문장이 틀린 것은 아니어서 두었다.

출처로 맞춰 본 것(모두 글과 같음): EIP 요약 쪽 열일곱(Pipes and Filters "add new filters, omit existing ones or rearrange them … without having to change the filters themselves" · Content-Based Router "existence of fields, specific field values" 와 "a point of frequent maintenance" · Message Filter "only a single output" · Recipient List 의 신용평가 예 · Splitter · Aggregator "Use a stateful filter" 와 완료 전략 다섯의 이름 · "if not all items are received within a certain time-out period an error condition should be raised" · Resequencer 와 "order-preserving" 출력 채널 · Scatter-Gather 의 두 방식과 "relinquishes control" · Routing Slip · Message Translator "the messaging equivalent of the Adapter pattern described in [GoF]" · Content Enricher 의 세 출처 · Claim Check · Normalizer "over 1700" · Canonical Data Model 의 2 / 4 · 6 / 6 · 30 / 12 · Messaging Bridge · Wire Tap "a fixed Recipient List with two output channels" · Message Store 의 "fire-and-forget" 과 핵심 필드) · Azure Claim Check(2026-08-31 판 — "aren't in one atomic transaction" · 고아 payload · "Publish the token only after the payload write succeeds" · Idempotent Consumer · "Payload lifecycle ownership" · "Broker resource pressure" · "Alternatives" 의 압축과 Splitter · Aggregator · 민감한 payload) · Azure Messaging Bridge("4 MB in MSMQ but only 64 KB in Azure Storage queues") · Azure Pipes and Filters 의 "typically stateless" · "Context and state" · Apache Camel Aggregate EIP("Completion is mandatory and must be configured on the aggregation." · "the first that triggers that wins" · `completionTimeout` 은 "an inactivity timeout") · Resequence EIP("by default, the batch size is 100, and the timeout is 1000 ms" · 스트림 모드의 간격 감지) · Kafka 4.1 설정 문서(`max.request.size` 1048576 · `message.max.bytes` 1048588).

다시 계산한 것(모두 글과 같음): 1 − 0.98³ = 5.88% · 5719 + 153 = 5872 · Resequencer 의 도착 열아홉 개에서 1 ~ 6 이 나가고 8 ~ 20 의 13개가 남음 · 오프셋 1 → 3(실패한 첫 참조 한 건 + 성공한 참조 한 건) · n(n − 1) 과 2n.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 3 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 35-distributed-symptom-index

본 것: `2-summary.md` 582줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md:79` | 이해 | "**누적·크기**(툼스톤, 슬롯, 버퍼)다. §8·§9에 둔다." → "…다. 둘 다 §9에 둔다." | 이 글의 절 번호는 0 부터다 — 8 은 「음수 시간·시계 증상」이고 두 무리의 표는 모두 9(「부하 증폭·폭주와 누적」)에 있다 | 고침 |
| `2-summary.md:149` | 이해 | "벽시계였다면 시계 문제(§7)다." → "…(§8)다." | 7 은 「블로킹·진행 없음」, 시계는 8 이다. 같은 글의 다른 가리킴(§0 · §2 · §3 · §4 · §5 · §6 · §11 · 적용 3 · 4)은 모두 맞았다 | 고침 |

leaf 가리킴의 전수 대조: 표 열 개의 `[NN §k]` 를 모두 뽑아(218 곳) 가리키는 주제의 「장애 시나리오와 대처」 k 번째 제목과 스크립트로 나란히 놓고 읽었다 — 번호가 없는 곳 · 주제와 링크가 어긋난 곳 · 증상과 제목이 맞지 않는 곳은 하나도 없었다. 정답의 표(2 · 8번)가 든 번호도 같다.

출처로 맞춰 본 것(모두 글과 같음): etcd v3.6.5 `errors.go`("etcdserver: request timed out" · "etcdserver: no leader" · "etcdserver: leader changed") · etcd raft v3.6.0 `raft.go`("%x became candidate at term %d" · "%x is starting a new election at term %d") 와 `node.go`("raft.node: %x lost leader %x at term %d") · Kafka 4.1.0 `Errors.java`(`NOT_ENOUGH_REPLICAS` 의 "Messages are rejected since there are fewer in-sync replicas than required.") · `ConsumerCoordinator.java`("Offset commit cannot be completed since the consumer is not part of an active group …") · `AbstractCoordinator.java`("consumer poll timeout has expired.") · `UnifiedLog.java`("Deleting segment {} due to log retention time {}ms breach …" · "Incremented log start offset to {} due to {}" · "Truncating to offset {}") · `AbstractFetcherThread.scala`("Truncating partition $tp with $truncationState …") · `ConsumerConfig.java`(`DEFAULT_ISOLATION_LEVEL` = `READ_UNCOMMITTED`) · Cassandra Java 드라이버 `UnavailableException.java`("Not enough replicas available for query at consistency %s (%d required but only %d alive)") · PostgreSQL REL_17_STABLE `postgres.c`("canceling statement due to lock timeout") · Redis 7.4 `server.c`("-NOREPLICAS Not enough good replicas to write.") · Go `math/rand`("invalid argument to Int63n") · OpenJDK 21 `RandomSupport.java`("bound must be positive") · ZooKeeper 3.9.3 Internals("This too does not strictly guarantee up-to-date data because sync is not currently a quorum operation") · etcd 3.6 의 `--pre-vote 'true'`.

다시 계산한 것(모두 글과 같음): `SymptomGuard` 의 여섯 도착을 코드대로 따라가 APPLY · APPLY · DUPLICATE · APPLY · STALE · APPLY 와 1 · 1.

돌리지 않은 것: 적용 3 의 SQL 셋(PostgreSQL 없음) — 읽어서 뜻만 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 36-distributed-incidents

본 것: `2-summary.md` 478줄 · `1-question.md` 19줄 · `3-answer.md` 98줄. 문제 없음.

출처로 맞춰 본 것(모두 글과 같음): GitHub "October 21 post-incident analysis"(43초 · "24 hours and 11 minutes" · "built on top of Raft for consensus" · "It's possible for Orchestrator to implement topologies that applications are unable to support" · 시각 22:52 · 22:54 · "By 23:02 UTC" · 23:13 · 23:19 · 06:51 · 11:12 · 13:15 · 16:24 · 16:45 · 23:03 · "nearly 40 minutes" 와 바로 다음 문단의 "30+ minutes of data written" · "linearly interpolated" · "a power decay function instead of a linear trajectory" · "over five million hook events and 80 thousand Pages builds" · "~200,000 webhook payloads that had outlived an internal TTL and were dropped" · "954 writes" · "Orchestrator's actions behaved as configured" · "Leader-election within a region is generally safe, but the sudden introduction of cross-country latency was a major contributing factor" · "emergent behavior" · active/active/active · "fault injection and chaos engineering tooling") · Cloudflare 윤초 글("the belief that time cannot go backwards" · "would always be, at worst, zero" · "does not guarantee monotonicity" · issue 12914 · `rand.Int63n()` · "caught using the recover feature" · "102 data centers" · "approximately 0.2% of DNS queries" · "less than 1% of all HTTP requests" · "patched in 90 minutes" · "allowed RRDNS to forget about current upstream performance" · "Restarting all the RRDNS servers" · 시각 열 줄) · AWS 2011 요약(12:47 AM PDT · "aggressively provisions new replicas" · "occurs in milliseconds" · "This is required for consistency of EBS volume data under all potential failure modes" · "re-mirroring storm" · 약 13% · "configured with a long time-out period" · "a regional pool of available threads" · 2:40 AM · 2:50 AM · "did not back off aggressively enough" · 경쟁 조건 · 5:30 AM · 8:20 AM · 11:30 AM 과 추가 5% · 12:04 PM · 04-22 02:00 AM · 12:30 PM 의 2.2% · 04-23 "shortly after 11:30 AM" · 3:35 PM · 6:15 PM · 04-24 12:30 PM 의 1.04% · 0.07% · "does not reuse the failed node until every data replica is successfully re-mirrored. This is a conscious decision" · RDS 의 45% 와 2.5% · "not safe for our monitoring agent to automatically fail over … without risking data loss" · "back off more aggressively and focus on re-establishing connectivity with previous replicas" · "three separate protections") · Bronson 외 2021(1절의 정의 · "a denial-of-service attack, limplock, or livelock, are not metastable" · 2.1 의 300 QPS · 100 ms · 1 s · 280 QPS · 10 s · 560 QPS · 150 QPS · "limiting retries to less than 20 QPS" · 3절 "We consider the root cause of a metastable failure to be the sustaining feedback loop, rather than the trigger" · 정책 바꾸기의 목록 · "the minimum queueing latency over a sliding window, as in Codel" · look-aside 와 read-through 의 우선순위 · 크기 제한 큐와 카운터 · 표본 · characteristic metric · 숨은 용량 3,000 / 300 QPS) · Huang 외 2022("22 metastable failures from 11 different organizations" · "We identify 21" · "at least 4 out of 15 major outages" · "1.5 to 73.53 hours, with 4 to 10 hours … (35%)" · 45% · 35% · 45% · 재시도 "more than 50%" · 부하 차단 "over 55%" · 표 1 의 AWS1 줄 — 04/21/11 · 66.7 · network config change · retry · load shedding · capacity increase · 방아쇠와 증폭의 두 종류씩 · `Lsys(t) < Csys(t)` · 4절 Twitter 의 GC) · Go 1.9 릴리스 노트 "Transparent Monotonic Time support" · orchestrator `configuration-recovery.md`(두 설정의 "defaults `false`").

다시 돌린 것: 본문의 유체 모델 코드를 그대로 옮겨 Node 18 로 — 세 경우의 goodput · 시도율 여섯 줄이 글의 출력과 글자까지 같다. "관찰"의 구간(120 ~ 140초 · 140 ~ 160초)도 출력의 칸과 맞다.

leaf 가리킴: 타임라인 표 둘과 해석 절의 `[NN §k]` 를 `35` 와 같은 식으로 대조 — 모두 맞음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 07 의 합

사실 0 · 질문정답 1 · 낡음 3 · 이해 4 · 문장 0 · 제안 0 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다. 정답 글은 `34` 의 한 줄만 고쳤다. 제목 줄 · 질문과 정답의 번호와 수(10 · 9 · 10 · 9 · 10 · 10) · 파일 목록은 여섯 주제 모두 `origin/main` 과 같다. 검사 넷(검사기 테스트 335 · 동기 스크립트 테스트 35 · `check_notes.py --all` 873 PASS / 0 FAIL · 생성 문서 대조)은 모두 통과했다.

### 다음 묶음이 알아야 할 것(묶음 07)

- 이 여섯은 따옴표 · 절 번호 · 실험의 수가 거의 모두 출처와 맞았다(`31` · `33` · `36` 은 고친 곳이 없다). 나온 결함은 **그 사이 고쳐 쓰인 외부 문서의 따옴표와 항목 이름**(Azure Pipes and Filters — 2026-11-16) · **0 부터 세는 절 번호의 가리킴**(§7 ↔ §8) · **출력의 두 수를 빼 보면 남는 차이를 뭉갠 관찰 줄**(94,125 + 5,872 ≠ 100,000) · **출력의 한 줄을 그보다 앞선 단계에도 붙인 정답** 이었다.
- Azure Architecture Center 의 패턴 문서는 2026 년에 여러 편이 고쳐 쓰였다. 따옴표로 옮긴 말과 항목 이름("Idempotency" 같은 소제목)은 지금 쪽에서 다시 찾아본다 — 쪽의 `ms.date` 로 글의 실험 날짜보다 뒤에 바뀌었는지 먼저 본다.
- 받아 둔 원문에 더한 것: PBFT 1999 · Nakamoto 2008 · 6.5840 의 Bitcoin · BFT · Memcache 노트 · Nishtala 외 2013 · Redis client-side caching · 위키 "Operational transformation" · Wave OT 백서 · Figma 블로그 · Yjs README · INTERNALS(두 판) · y-protocols README · Kleppmann 외 2019 · Local-first · EIP 요약 쪽 열일곱 · Azure 패턴 셋 · Camel 의 두 EIP · Kafka 4.1 설정 둘과 4.1.0 소스 다섯 · etcd v3.6.5 `errors.go` · raft v3.6.0 `node.go` · Redis 7.4 `server.c` · Go `math/rand` · `RandomSupport.java` · PostgreSQL 17 `postgres.c` · AWS 2011 요약 · Bronson 외 2021 · Huang 외 2022 · orchestrator `configuration-recovery.md`.
