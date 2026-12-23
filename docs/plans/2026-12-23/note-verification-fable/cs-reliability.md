# cs/reliability — 학습 글 검증 기록

- 무엇을: `cs/reliability/` 의 주제를 다섯씩 묶어, 주제마다 세 파일(`2-summary.md` · `1-question.md` · `3-answer.md` — 이 영역의 첫 다섯 주제에는 `4-study.md` 가 없다)을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다.
- 어떻게: 사실은 글이 단 1차 출처의 원문을 직접 받아(`curl` · GitHub 는 `gh api`) 글자로 대조했다. 받은 원문은 저장소에 싣지 않았다. 결정적 모델의 실험은 작은 스크립트로 다시 계산했고, JDK 21 · PostgreSQL 실험은 다시 돌리지 못해 출력과 풀이를 읽어 대조했다.
- 고친 범위: 틀린 사실 · 정리 글과 정답의 어긋남 · 뜻이 통하지 않는 문장 · 풀이 없는 낱말 · 어색한 문장만 고쳤다. 절의 제목 · 질문의 번호와 수는 그대로다. 질문의 글은 49 의 질문 2 한 곳만 고쳤다(읽히는 뜻이 실험과 달랐다). 절의 차례 · 제목에 걸린 것은 제안으로 남겼다.

## 묶음 01 (01 ~ 05) — 기준 `a6b11ef7`

### 01-fault-error-failure-availability

본 것: `2-summary.md` 282줄 · `1-question.md` 18줄 · `3-answer.md` 62줄.

대조한 출처: Avižienis 외(2004) 열람본(2.2 · 2.3 · 2.4 · 3.3.1 · 3.4 · 3.5절과 색인의 절 번호 · 그림 3.9 의 이름 "The fundamental chain of dependability and security threats") · SRE 책 3장(두 식 · "Each additional nine corresponds to an order of magnitude improvement toward 100% availability" · "may cost 100x more than the previous increment" · 절 이름 Managing Risk) · 부록 A 표(다섯 줄 스무 값 전부) · AWS 가용성 백서("An important period of time in the MTTR is the mean time to detection (MTTD)"). 공식 출력의 값(0.999⁵ · 0.999¹⁰ · 병렬 · RBD 99.9498% · MTTF/MTTR 두 쌍 · 1 − 1/3600)은 다시 계산해 같았다. 몬테카를로 출력은 다시 돌리지 못했다(코드가 저장소에 없다) — 출력과 관찰 줄의 수가 서로 맞는지만 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:108 | 이해 | "즉 **고장을 반으로 줄이는 것과 복구를 두 배 빠르게 하는 것은 가용성에서 같은 값**이다." → "식을 MTTF로 나누면 1 / (1 + MTTR/MTTF)라서, 가용성은 두 값의 비(MTTR/MTTF)만으로 정해진다. 그래서 **고장을 반으로 줄이는 것(MTTF 두 배)과 …**" | 앞 줄의 예(999/1 과 499.5/0.5)는 "둘을 함께 반으로"이고 결론은 "한쪽만 바꾸기"라 다리가 빠져 있었다. 식의 변형 MTTF/(MTTF+MTTR) = 1/(1+MTTR/MTTF) 는 항등식이다(장애 5 의 999/0.5 와 1998/1 이 같은 값인 것과도 맞는다). "고장을 반으로"를 달력 시간당 횟수로 읽으면 값이 달라지므로(MTTF = MTTR = 1 이면 66.7% 와 75%) 괄호로 뜻을 정했다 | 고침 |
| `2-summary.md`:280 | 사실 | Treynor 외 "The Calculus of Service Availability"(ACM Queue 2017) — 글이 이미 `[?]` 로 표시 | `queue.acm.org` 가 자동 요청을 막아(차단 화면) 이번에도 원문을 열지 못했다. 표시를 그대로 둔다 | 확인하지 못함 |

- 문장 다듬기: 1줄. 대표 — :44 "이 구분이 주는 것은 대처의 위치다." → "이렇게 구분하면 어느 칸에 대처할지가 보인다."
- 질문과 정답: 아홉 질문 모두 정리 글만으로 풀 수 있고 정답의 수가 정리 글 · 실험 출력과 같다. 문제 없음.
- 낡음: 시간이 지나 틀릴 문장을 찾지 못했다(SRE 책 · 백서의 따온 문장이 오늘의 원문과 같다).

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1줄 · 구조 제안 0 · 확인하지 못함 1.

### 02-slo-sli-error-budget

본 것: `2-summary.md` 268줄 · `1-question.md` 19줄 · `3-answer.md` 58줄.

대조한 출처: SRE 책 3장(평가 지표가 다른 두 팀 · "Hope is not a strategy" · "both a minimum and a maximum") · 4장(SLI · SLO · SLA 의 정의 · "SLI ≤ target, or lower bound ≤ SLI ≤ upper bound" · 각주 16 · 평균 대신 백분위수) · Workbook 2장(good/total · 300만 건과 3,000건 · 1,500건 = 50% · 같은 꼴의 SLI 와 도구 · 4주 롤링 윈도와 주말의 수 · 세 쪽의 합의 · 현재 성능은 출발점) · Workbook 5장(네 가지 속성 · 표 5-6 · 표 5-8 · 짧은 윈도 1/12 · 여섯째 방식의 규칙 넷 · 저트래픽 예 "10 requests per hour … 1,000x burn rate") · Prometheus "Histograms and summaries"(고전 버킷의 경계 · "an incomplete result is returned, but without any warning" · NHCB · `histogram_fraction`) · Micrometer 저장소의 `Timer.java`. 실험 B 의 출력은 다시 돌리지 못했다 — 소모율(11.6% · 22.4% · 26.6%)과 경보 시각(0 · 3 · 41 · 168 · 872분 · 34분)을 식으로 어림해 출력과 어긋나지 않음을 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:58 | 이해 | 그림의 "평균 = 143ms (300ms보다 낮다 → "평균 < 200ms" SLO 통과)" → "(200ms보다 낮다 → …)" | 통과를 가르는 기준은 200ms 다(같은 줄 · 실험 A 의 머리 줄). 300ms 는 다음 줄의 비율 SLO 의 임계값이다 | 고침 |
| `2-summary.md`:44 | 질문정답 | (없음) → "SLI가 모두 같은 꼴(분자·분모·임계값)이면 경보 로직·SLO 분석·버짓 계산·보고서 도구를 하나로 쓸 수 있다(Workbook 2장)." | 정답 2 에만 있던 답이다. 원문: "making all of your SLIs follow a consistent style allows you to take better advantage of tooling: you can write alerting logic, SLO analysis tools, error budget calculation, and reports to expect the same inputs: numerator, denominator, and threshold" — <https://sre.google/workbook/implementing-slos/> | 고침 |
| `2-summary.md`:94 | 질문정답 | (없음) → "Workbook 2장은 사용자가 서비스가 실제로 내는 성능을 기대하게 된다는 점도 적는다 — 99.999%·10ms로 돌던 서비스가 눈에 띄게 나빠지면 사용자는 불만을 가질 수 있다." · `3-answer.md`:58 의 "크게 나빠지면 사용자가 불만을 갖는다"도 "눈에 띄게 나빠지면 사용자가 불만을 가질 수 있다"로 | 정답 10 에만 있던 답이다. 원문이 "may" 라 단정하지 않는다. 원문: "if your service returns successful requests 99.999% of the time in less than 10 ms, any significant regression from that baseline may make them unhappy" — 같은 장 | 고침 |
| `2-summary.md`:243 | 사실 | "Workbook 5장이 권하는 셋 — …" 뒤에 "같은 절은 이어서 넷째 길도 다룬다 — 한 건 실패에 사람을 바로 깨울 일이 아니라면 SLO를 낮추거나 경보 윈도를 늘린다." 를 덧붙임 | 목록("a few key options")은 셋이 맞지만 같은 절의 넷째 소절 "Lowering the SLO or Increasing the Window" 가 빠져 한 줄 요약이 원문보다 좁았다. 늘리는 것은 SLO 기간이 아니라 "the time window used for the alerting logic"이다 — <https://sre.google/workbook/alerting-on-slos/> | 고침 |

- 문장 다듬기: 1줄. 대표 — :173 "그것에 묶이지 말라고 적는다" → "그것에 얽매이지 말라고 적는다".
- 낡음: Prometheus 문서의 고전 버킷 · NHCB 대목은 오늘의 원문과 같다. Micrometer `serviceLevelObjectives(Duration...)` 는 지금도 `Timer.Builder` 에 있다.
- 질문의 글은 고치지 않았다. 정답 5 의 "표 5-6" 과 정리 글의 "표 5-8" 은 둘 다 맞다(5-6 = 소모율 · 윈도 · 번 레이트, 5-8 = 긴 · 짧은 윈도까지의 권장값).

갈래별 수 — 사실 1 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 1줄 · 구조 제안 0 · 확인하지 못함 0.

### 03-failure-at-scale

본 것: `2-summary.md` 276줄 · `1-question.md` 19줄 · `3-answer.md` 66줄.

대조한 출처: SRE 책 22장(10,000 QPS 의 예 · "64 attempts (4^3)" · "only allow 60 retries per minute" · 과부하 상태 코드 · 맺음 절의 네 변경 · 각주 110 · 111) · 21장("Handling Overload Errors" · "Deciding to Retry") · Dean · Barroso(2013) (63% · "almost one in five" · 표 1 의 10ms · 70ms · 140ms · "responsible for half of the total 99%-percentile latency") · Bronson 외(HotOS 2021) (계기 · 유지 효과 · goodput · "denial-of-service attack …, limplock, or livelock, are not metastable" · 뿌리 원인은 유지 효과) · RFC 의 절 번호(9110 §15.5.9 = 408 · 6585 §4 = 429). 실험 A 는 글에 적힌 모델(성공 = (C − 0.3A)/0.7 · 거절은 다음 초에 재시도 · 시도 4번까지 · 예산은 신규의 10%)을 작은 스크립트로 옮겨 다시 계산했다 — 출력에 실린 열여섯 줄이 전부 같았고, 출력에 없는 17초의 성공도 0 이라 관찰 2 의 "15~17초는 성공 0" 이 맞다. 실험 C 의 공식 값과 실험 B 의 "가장 인기 있는 키 하나의 몫"(1/H₁₀₀₀₀₀,₁.₁ ≈ 13.5%)도 다시 계산해 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:28 · `2-summary.md`:200 | 질문정답 | 정답 "한 층(대개 가장 바깥 또는 가장 안쪽 하나)에서만 재시도한다." → "한 층에서만 재시도한다(SRE 21장은 거절한 층의 바로 위 층을 든다)." · 정리 글 :200 끝에 "여러 층이 쌓인 구조에서는 거절한 층의 **바로 위 층에서만** 재시도한다(같은 장 "Deciding to Retry")." 를 덧붙임 | "가장 바깥 또는 가장 안쪽"은 정리 글에도 출처에도 없었다. 원문: "requests should only be retried at the layer immediately above the layer that is rejecting them" — <https://sre.google/sre-book/handling-overload/> | 고침 |
| `2-summary.md`:61 | 구조 | 「2. ① 부분 실패와 꼬리」의 맺음 불릿("그래서 규모가 크면 … 실패율·p99를 SLO로 본다")이 `### 실험 C` 절의 끝에 놓여 있다 — 실험 C 절의 앞(:45 뒤)으로 올리는 안 | 사이트가 절마다 따로 그리므로 2절의 결론이 실험 절에서 읽힌다. 불릿을 절 사이로 옮기는 일이라 제안으로 둔다 | 제안 |
| `2-summary.md`:47 · 80 · 137 | 구조 | 실험의 이름이 글의 차례로 C → A → B 다 — 차례대로 A · B · C 로 다시 붙이는 안 | 제목(`### 실험 C: …`)과 질문 2 · 5 · 7 의 글에 이름이 들어 있어 바꾸면 불변식 1 · 2 에 걸린다 | 제안 |

- 문장 다듬기: 3줄. 대표 셋 — :125 "성공은 914 → 43으로 무너졌다" → "급락했다" · :126 "재시도를 신규의 10%로 묶으면" → "제한하면" · :45 뒤에 빈 줄(불릿 바로 아래에 제목이 붙어 있었다).
- 사실: 고칠 것을 찾지 못했다. :74 의 "10,000 QPS 한계에서 100 QPS가 실패해 … 10,200 QPS" 는 원문(10,100 QPS 를 보내 100 QPS 가 넘침 → 재시도가 더해져 10,200 QPS)을 줄인 것으로 틀리지 않다.
- 낡음: 문제 없음.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 3줄 · 구조 제안 2 · 확인하지 못함 0.

### 04-failure-modes-catalog

본 것: `2-summary.md` 294줄 · `1-question.md` 19줄 · `3-answer.md` 63줄.

대조한 출처: Jepsen "MySQL 8.0.34"(2023-12-19 · "Out of 9,048 successful transactions in this test, our new checker found 446 distinct transactions involved in 198 instances of lost update" · list-append 워크로드) · SEC 명령서 34-70694(1 · 13 · 15 · 16 · 17 · 27항 — `sec.gov` 가 자동 요청을 막아 인터넷 아카이브에 보관된 같은 PDF 로 읽었다) · GitHub 2018-10-21 사후 분석(43초 · 24시간 11분 · "prioritize data integrity over site usability" · 954) · Kubernetes "CronJob"("approximately once per execution time" · "two Jobs might be created, or no Job might be created" · "should be idempotent") · Stripe 멱등 요청 문서(같은 키의 재시도는 저장된 응답을 받는다 — API v1) · Lamport · Lynch "Distributed Computing: Models and Methods" 의 차례(4.2.1 The Two-Generals Problem). PostgreSQL 실험은 다시 돌리지 못했다 — 출력의 네 모드와 관찰 · 정답 3 의 표가 서로 같음을 보았고, 분류 그림의 번호가 스물다섯을 빠짐없이 한 번씩 덮는지 세었다(13 + 8 + 4).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:289 | 사실 | "원문에서 "가장 바쁜 클러스터 하나에서 954건"이다" → "원문에서 "가장 바쁜 클러스터들 가운데 하나에서 954건"(one of our busiest clusters)이다" | 원문: "For example, one of our busiest clusters had 954 writes in the affected window." — <https://github.blog/news-insights/company-news/oct21-post-incident-analysis/> | 고침 |
| `2-summary.md`:141 | 질문정답 | 관찰 3 의 "(판단을 … 같은 문장에 넣어야 한다)" → "(… 같은 문장에 넣거나, 버전 조건부 UPDATE나 행 락 `SELECT ... FOR UPDATE` 등으로 판단과 저장 사이를 막아야 한다)" | 정답 4 의 보완 셋 가운데 둘(버전 조건부 UPDATE · 행 락)이 이 자리에 없었다. 버전 조건부 UPDATE 는 같은 글의 실험과 「장치를 코드로」 절에 이미 있다 | 고침 |
| `2-summary.md`:44 | 이해 | "메시지·응답 유실이 낀 항목(F-10·F-11·F-20 등)에 맞는다" → "(F-10·F-11 등, 그리고 C 묶음의 F-20)" | B 묶음(F-09~F-19)의 공통점을 말하면서 C 묶음의 F-20 을 B 의 항목처럼 들었다(같은 글의 표 :40~42) | 고침 |
| `2-summary.md`:259 | 구조 | 장애 4 의 "원인" 줄 하나에 Knight Capital 사례(날짜 · 배포 경과 · 손실 · 되돌림)가 다 들어 있다 — "원인"은 한 문장으로 두고 사례를 따로 불릿으로 나누는 안 | 현상 → 보이는 형태 → 원인 → 대처의 네 줄 꼴에서 이 줄만 다섯 문장이다. 줄의 짜임을 바꾸는 일이라 제안으로 둔다 | 제안 |

- 문장 다듬기: 1줄. 대표 — :41 "프로세스·네트워크가 갈릴 때" → "나뉠 때".
- 낡음: Kubernetes · Stripe 문서의 따온 대목이 오늘의 원문과 같다(Stripe 는 API v2 의 동작을 따로 적기 시작했지만 글의 문장은 v1 의 동작으로 여전히 맞다).
- 글이 스스로 `[?]` 로 남긴 "원본의 다른 실사건" 줄(:291)은 이 글의 주장이 아니라 원본을 다시 확인하지 않았다는 표시라 그대로 두었다.

갈래별 수 — 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1줄 · 구조 제안 1 · 확인하지 못함 0.

### 05-timeouts-and-deadline-propagation

본 것: `2-summary.md` 310줄 · `1-question.md` 18줄 · `3-answer.md` 67줄.

대조한 출처: gRPC "Deadlines" 가이드(기본 데드라인 없음 · 자동 취소와 애플리케이션의 책임 · "elapsed time is already deducted … shields your system from any clock skew" · C++ 은 명시 · Java 와 Go 는 기본 · 13:00:00 의 그림) · PROTOCOL-HTTP2.md("at most 8 digits" · 단위 여섯 · "If Timeout is omitted a server should assume an infinite timeout") · SRE 책 22장(Missing deadlines · 30 → 23 → 19초 · "a few hundred milliseconds" · 체크포인트 예외 · Bimodal latency 의 19.6% · 80.4% · "several orders of magnitude") · Go `context` 문서(`WithDeadline` — "semantically equivalent to parent") · Envoy router filter 문서와 `v1.39.1` 태그의 `router.cc` `setTimeoutHeaders` · grpcurl 의 `format.go` · `invoke.go` · JDK 21 `HttpRequest.Builder.timeout`("block forever") · AWS Builders' Library(오탐률 0.1% → p99.9). 실험은 다시 돌리지 못했다 — 세 방식의 출력에서 "포기 뒤 단계"의 수(22 · 21 · 1)와 관찰 4 의 25ms · 약 20ms 를 출력의 시각으로 다시 계산해 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:8 | 질문정답 | "A가 B를 부르기 전 1.8초를 썼다면, 게이트웨이 기준으로 남은 것은 1.2초 남짓인데 B는 2.0초를 기다린다. 그 차이만큼 …" → "… A에게 남은 것은 0.7초(2.5 − 1.8)인데 B에게는 고정값 2.0초를 준다. 그 차이(최대 1.3초)만큼 … 헛일이 생길 수 있다" | 같은 예를 정리 글 :46 은 "B에게 2.0초를 주는 것은 거짓말이다. 남은 것은 0.7초다"라고 푼다. 정답은 같은 그림의 수를 다르게 읽어(게이트웨이의 3.0 에서 뺌) 다른 값을 냈다 — 정리 글의 읽기(수 = 그 홉이 받은 시간)에 맞췄다 | 고침 |
| `2-summary.md`:29 | 이해 | "gRPC가 데드라인을 **선로에 싣는 방식**" → 뒤에 "(선로 = wire, 네트워크로 실제 오가는 헤더·바이트)" 를 붙임 | "선로"는 wire 의 직역인데 풀이 없이 처음 나오고 정리 글에서만 여덟 번 쓰인다 | 고침 |
| `2-summary.md`:49 · `1-question.md`:6 | 구조 | 낱말 "선로"를 "전송 형식" · "헤더에 싣는 값"처럼 풀어 쓰는 안 | 절의 제목(「2. 전파 — … 선로에는 남은 시간을 싣는다」)과 질문 2 의 글에 들어 있어 바꾸면 불변식 1 · 2 에 걸린다. 풀이를 한 번 붙이는 데서 멈췄다 | 제안 |

- 문장 다듬기: 0줄(고칠 만큼 어색한 문장을 찾지 못했다).
- 낡음: gRPC 가이드 · Envoy 문서 · JDK 문서의 대목이 오늘의 원문과 같다. Envoy 는 글이 판(1.39.1)을 밝혀 적었고 그 태그의 소스가 글의 풀이와 같다.
- 사실: 고칠 것을 찾지 못했다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합

- 읽은 줄: 1,839줄(다섯 주제 × 세 파일).
- 고친 것: 사실 2 · 질문정답 5 · 낡음 0 · 이해 4 · 문장 6줄. 제안 4 · 확인하지 못함 1. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다.
- 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(9 · 10 · 10 · 10 · 9)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 출처를 꼼꼼히 달아 사실은 거의 맞는다. 결함은 **정답에만 있고 정리 글에 없는 답**(02 · 03 · 04 에서 네 곳)과 **같은 예를 정리 글과 정답이 다른 수로 푸는 곳**에서 나왔다 — 정답의 불릿을 하나씩 정리 글에서 찾아 본다.
- 결정적 모델의 실험(03 의 재시도 모델처럼 식이 글에 있는 것)은 스크립트로 옮기면 출력 전체가 다시 나온다. 난수 실험과 DB · 컨테이너 실험은 출력과 관찰 줄의 수를 손으로 맞춰 보는 데까지다.
- `sec.gov` 와 `queue.acm.org` 는 자동 요청을 막는다 — SEC 문서는 인터넷 아카이브의 보관본으로 읽을 수 있었고, ACM Queue 는 열지 못했다.

### 다른 영역에 알릴 것

- `cs/systems/server-design/06-resilience.md` §1: "각 계층이 3회씩 재시도하면 3계층에서 27배" — SRE 22장의 셈은 시도 4번(첫 시도 + 재시도 3)의 곱 4³ = 64 다(`cs/reliability/03` 이 이 수를 쓴다).
- `cs/systems/server-design/05-ha-topology.md` §1: "9가 하나 늘 때마다 비용은 대략 한 자릿수씩 는다" — SRE 3장의 "order of magnitude"는 비가용성의 이야기다(`cs/reliability/01` :93 이 이미 적어 두었다).
- `cs/ops-patterns/failure-modes/2-summary.md`: F-18 의 "954건 미복제"(원문은 가장 바쁜 클러스터들 가운데 하나의 수) · F-01 의 Jepsen 인용 "9,048 트랜잭션 중 198건"(원문은 446개 트랜잭션이 198건에 관여)과 "load-modify-save" 문구 — `cs/reliability/04` 가 참고 줄로 적어 둔 것과 같다.

## 묶음 02 (06 ~ 10) — 기준 `44aa52af`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 실험은 JDK 21 · Go · 컨테이너에서 돌린 것이라 다시 돌리지 못했고, 출력의 수를 식과 손 계산으로 맞춰 보았다(주제마다 적는다).

### 06-retry-backoff-jitter

본 것: `2-summary.md` 377줄 · `1-question.md` 19줄 · `3-answer.md` 98줄.

대조한 출처: AWS 시뮬레이터 `src/backoff_simulator.py`(식 넷 · `abs(random.normalvariate(mean, sd))`) · Brooker "Exponential Backoff And Jitter"(2015-03-04 · "reduced our call count by more than half" · "“Equal Jitter” is the loser" · N² 대목) · Builders' Library "Timeouts, retries, and backoff with jitter"(243x · "retry at a single point in the stack" · 토큰 버킷과 "retry at a fixed rate" · 2016 · 호스트마다 같은 지터) · SRE 21장(시도 3번 · 10% · "just 1.1x") · 22장(4³ = 64 · 재시도 비율 그래프의 함정 · "usually requiring a code push") · gRFC A6(Last updated 2024-08-23 · `random(0.8, 1.2)` · `maxAttempts` 5 · `token_count` 규칙 · `(0, 1000]` · 실패로 세는 것) · grpc-java master `RetriableStream.intervalWithJitter`(플래그 `GRPC_EXPERIMENTAL_XDS_RLS_LB`, 기본 true) · `ManagedChannelBuilder.maxRetryAttempts` 의 Javadoc · Finagle `RetryBudget.scala`(`DefaultTtl = 10.seconds` · `DefaultMinRetriesPerSec = 10` · 0.2 · TTL 1 ~ 60초)와 블로그(6.31) · Envoy `circuit_breaker.proto` 문서(`budget_percent` 20% · `min_retry_concurrency` 3 · `max_retries` 3) · AWS SDK 참조 가이드 "Retry behavior"(standard 모드의 토큰 소진 · HTTP 400 + `RequestTimeout`) · Resilience4j master `IntervalFunction.java` · `RetryConfig.java`(0.5 · 1.5 · 500ms · 3). 실험 D 는 손으로 다시 세었다 — p = 1.0 의 gRPC 1003(4 + 999) · Finagle식 1200(1000 + 1000 × 0.2) · 기대 시도 수(p = 0.1 → 1111 · p = 0.3 → 1417 근처)가 출력과 어긋나지 않는다. Resilience4j 표본(83 · 109 · 448 · 598)은 네 값 모두 `100 × 2^(n-1) × (1 ± 0.5)` 의 범위 안이다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:316 | 이해 | "실험 C: 3계층 × 시도 4 = 64." → "실험 C: 3계층이 저마다 시도 4번이면 4 × 4 × 4 = 64번이다." | "3 × 4"로 읽히는 식이 64 와 맞지 않는다. 같은 글의 그림(:145)과 실험 C 의 출력은 4 × 4 × 4 다 | 고침 |
| `2-summary.md`:289 | 이해 | "(… — 같은 파일 Javadoc)" → "(… — `ManagedChannelBuilder.java`의 Javadoc)" | 글에서 앞서 나온 파일은 `RetriableStream.java` 뿐이라 "같은 파일"이 가리키는 곳이 없었다. 원문: "If the service config specifies a larger value it will be reduced to this value." — grpc-java `api/src/main/java/io/grpc/ManagedChannelBuilder.java` | 고침 |

- 문장 다듬기: 0줄.
- 질문과 정답: 열 질문 모두 정리 글만으로 풀 수 있고 정답의 수가 정리 글 · 실험 출력과 같다. 문제 없음.
- 낡음: 문제 없음. Envoy 문서의 `RetryBudget` 에 `budget_interval`(기본 0ms)이 있다 — 글이 적은 규칙은 그 칸을 주지 않았을 때의 기본 동작으로 여전히 맞아 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 07-timeout-taxonomy-by-layer

본 것: `2-summary.md` 301줄 · `1-question.md` 17줄 · `3-answer.md` 64줄.

대조한 출처: 리눅스 master `net/ipv4/tcp_timer.c`(`tcp_write_timeout` — `max_retransmits = retry_until (+ syn_linear_timeouts)` 와 `retransmits_timed_out(sk, retry_until, …)` · `tcp_model_timeout` 의 `((2 << boundary) - 1) * rto_base`) · `ip-sysctl.rst`("67seconds (with tcp_syn_linear_timeouts = 4) till the last retransmission" · "after 131seconds" · "1, 1, 1, 1, 1, 2, 4, ...") · OkHttp 4.12.0 `OkHttpClient.kt`(0 · 10_000 셋 · callTimeout 의 범위) · `RealConnection.kt`(`rawSocket.soTimeout = readTimeout` 뒤 connect · `startHandshake()`) · undici main `docs/api/Client.md`(300e3 · 300e3 · 10e3 · 4e3) · `lib/core/connect.js`(`secureConnect`) · Envoy FAQ "How do I configure timeouts?"(글이 바뀌었지만 값은 같다 — 5초 · TLS 포함 · 15초 · "It only starts once Envoy has received the whole request" · 5분 · 1시간 · 없음) · HikariCP dev `README.md`(30000 · 600000 · 1800000 · idleTimeout 의 조건 · "An in-use connection will never be retired") · `HikariPool.java` 의 예외 글 · JDK 21 · 25 · 26 `HttpRequest.Builder.timeout` · Builders' Library(`SO_RCVTIMEO` · DNS · TLS · 20 milliseconds 사례). 실험 A 의 포기 시각은 타이머 시각(1 · 2 · 3 · 4 · 5 · 7 · 11 · 19 · 35 · 67 · 131)에 두 조건을 손으로 대어 2 → 7 · 3 → 19 · 5 → 67 · 6 → 131 이 나옴을 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:150 · `3-answer.md`:65 | 낡음 | 관찰 2 끝에 "판에 따라 다르다 — JDK 26의 API 문서는 같은 메서드에 구현 노트를 더해, 내장 구현이 요청 실행을 시작한 때부터 응답 본문을 다 소비할 때까지 timeout을 적용한다고 적는다(JDK 25 문서에는 이 노트가 없다)." 와 JDK 25.0.1 · 26.0.2 로 잰 값을 덧붙임 · 정답 8 에 같은 뜻의 불릿 하나 | 글의 "요청 timeout 은 헤더까지"는 JDK 21 의 실험이다. JDK 26 문서: "The JDK built-in implementation applies timeout over the duration measured from the instant the request execution starts to the instant the response body is consumed, if present." — <https://docs.oracle.com/en/java/javase/26/docs/api/java.net.http/java/net/http/HttpRequest.Builder.html> (JDK 25 의 같은 쪽에는 이 대목이 없다). 교차 대조에서 같은 꼴의 서버(헤더 즉시 · 본문 20바이트를 300ms마다)에 요청 timeout 1초로 직접 쟀다 — `ofString` 은 JDK 21.0.5 6.16초 · 25.0.1 6.18초에 끝까지 받았고 26.0.2 는 1.03초에 `HttpTimeoutException`, `ofInputStream` 은 21.0.5 · 25.0.1 이 6.01초에 끝까지 · 26.0.2 는 1.00초에 `IOException`(원인 `HttpTimeoutException`) | 고침 |
| `1-question.md`:12 · `2-summary.md`:194 | 구조 | 질문 8("JDK `HttpClient`로 … 전체 3초를 보장하려면")과 제목 「3. 코드 — JDK `HttpClient`(전체 상한이 없으므로 직접)」에 판(JDK 21)을 밝히는 안 | JDK 26 부터는 전제가 달라진다. 질문의 글과 제목이라 불변식 1 · 2 에 걸려 고치지 않았다(JDK 21 로는 지금도 맞다) | 제안 |

- 문장 다듬기: 0줄.
- 사실: 고칠 것을 찾지 못했다. 관찰 2 의 두 포기 조건은 커널 소스와 같다.
- 질문과 정답: 정답 5 의 "스트리밍 응답에는 … 0으로 끄고 idle 타임아웃을 쓴다"는 정리 글에 없지만 질문이 묻는 것(시작 · 범위 · 기본값) 밖의 덧붙임이고 FAQ 와 같다 — 그대로 두었다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 08-time-budget-allocation

본 것: `2-summary.md` 253줄 · `1-question.md` 18줄 · `3-answer.md` 63줄.

대조한 출처: Builders' Library(오탐률 0.1% → p99.9 · 두 예외 · "Setting the timeout too low has two risks" 의 두 줄) · Envoy `route_components.proto` 문서("spans between the point at which the entire downstream request … has been processed" · "This timeout includes all retries") · router filter 문서(504 는 재시도하지 않음 · per-try 헤더는 전체보다 작아야 함 · `reset-before-request`) · Envoy FAQ(`per_try_timeout` — "It only applies until the response starts") · SRE 22장(Missing deadlines · Picking a deadline). 실험은 다시 돌리지 못했다 — 모델의 식으로 어림해 출력과 맞춰 보았다: per-try = p50 은 0.5³ = 12.5% · 시도 1.75, p90 은 0.1³ = 0.1% · 시도 1.11, p99 는 둘째 시도의 상한 414ms 로 실패 약 0.03%, 최소치 규칙은 넷째 시도의 상한 48ms 로 잘린 시도 약 0.0855회/100요청(출력 0.087).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:128 | 질문정답 | 관찰 5 에 "이 조건에서 남은 예산이 p50(83ms) 아래로 내려가는 것은 세 번 연속 실패한 뒤(600 − 3 × 184 = 48ms)뿐이고, 그런 요청은 약 0.1 × 0.1 × 0.1 = 0.1%라 규칙이 걸릴 일이 드물었다." 를 넣음 | 질문 6 이 "효과가 작게 나온 이유"를 묻는데 그 까닭이 정답 6 에만 있었다. 수는 같은 실험의 값(p90 = 184ms · 단계 예산 600ms · 시도마다 실패 10%)으로 계산했다 — 두 번 실패한 뒤에는 232ms 가 남아 규칙에 걸리지 않는다 | 고침 |
| `2-summary.md`:86 | 이해 | "남은 시간으로 시작한 시도는 …" → "남은 시간이 짧을수록 그 시도가 하류에서 끝나지 못하고 끊길 가능성이 커진다(p50보다 짧으면 절반 넘게 끊긴다). 끊기면 하류는 …" | 어떤 남은 시간인지가 빠져, 남은 시간으로 시작한 시도는 다 끊긴다는 말로 읽혔다. 처음에는 "최소치에 못 미치는 …"으로 고쳤으나 교차 대조에서 다시 고쳤다 — 최소치가 p90 이면 그보다 조금 짧은 시간으로도 끊기는 것은 약 10%다(같은 모델로 180ms 에서 10.4%) | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 09-cancellation-propagation

본 것: `2-summary.md` 307줄 · `1-question.md` 18줄 · `3-answer.md` 81줄.

대조한 출처: OpenJDK 의 JDK 27 · JDK 28 프로젝트 쪽 · JEP 505(Release 25 · 정적 팩토리 `open` · `Joiner`) · JEP 525(Release 26) · JEP 533(Release 27 · Seventh Preview) · JEP 543(Release 28 · Status Integrated) · gRPC "Cancellation" 가이드("does not have a mechanism to interrupt the application-provided server handler" · "must periodically check") · Resilience4j master `TimeLimiterImpl.java`(Future 경로의 `future.cancel(true)` · CompletionStage 경로의 `completeExceptionally`) · `TimeLimiterConfig.java`(1초 · true) · SRE 22장의 "Cancellation propagation" 절. Java · Go 실험은 다시 돌리지 못했다 — 출력의 "포기 뒤 n단계"가 앞뒤 단계 수의 차와 같은지(15 · 15 · 0 · 16 · 16 · 1 · 0 · 0), 관찰 · 정답 · 핵심 문장의 수가 출력과 같은지를 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:54 · :300 · `3-answer.md`:58 | 낡음 | "JDK 25·26도 preview이고 API가 바뀌었다" → "JDK 25·26·27도 preview이고 API가 바뀌었다(…). 정식 기능으로 올리는 JEP 543은 JDK 28(2027-03 출시 예정)에 통합돼 있다(2026-12-23 확인)" · 근거 줄에 JEP 533 · 543 을 더함 · 정답 6 의 괄호도 같게 | JDK 27 은 2026-09-15 에 나왔고 JEP 533 "Structured Concurrency (Seventh Preview)"(Release 27 · Closed / Delivered)를 담았다. JEP 543 "Structured Concurrency"는 Release 28 · Status Integrated 이고 "We here propose to finalize Structured Concurrency in JDK 28, without further change." 라 적는다. JDK 28 의 일정은 2027/03/09 General Availability — <https://openjdk.org/projects/jdk/27/> · <https://openjdk.org/projects/jdk/28/> · <https://openjdk.org/jeps/533> · <https://openjdk.org/jeps/543> | 고침 |
| `1-question.md`:10 | 구조 | 질문 6("JDK 21과 JDK 25에서 API는 어떻게 다른가")을 JDK 28 이 나온 뒤 "preview 때의 API 와 정식 API"로 다시 쓰는 안 | 지금은 틀리지 않다(둘 다 preview 의 API 다). JDK 28 이 나오면 정답 6 의 "둘 다 preview다"와 함께 다시 볼 자리다 | 제안 |

- 문장 다듬기: 0줄.
- 사실 · 질문과 정답: 고칠 것을 찾지 못했다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 10-circuit-breaker

본 것: `2-summary.md` 302줄 · `1-question.md` 19줄 · `3-answer.md` 107줄.

대조한 출처: Resilience4j CircuitBreaker 문서(보통 상태 셋과 특수 상태 셋 · Subtract-on-Evict · "epoch second" · 부분 집계의 정수 셋과 long 하나 · "equal or greater" · "If only 9 calls have been evaluated …" · "until all permitted calls have completed" · "By default all exceptions count as a failure" · `AtomicReference` · "does not synchronize the function call" · 감시 스레드 · 특수 상태에서 나오는 법) · Spring Boot 문서(애스펙트 순서와 `*AspectOrder`) · TimeLimiter 문서 · Envoy "Circuit breaking"(워커 스레드가 한도를 공유 · "eventually consistent" · 1024 · `x-envoy-overloaded`) · `circuit_breaker.proto` 문서(1024 셋 · 3) · cluster statistics 문서(`upstream_rq_active_overflow` 와 `skip_pending_overflow_count_on_active_rq` · `upstream_rq_retry_overflow`) · Envoy main `runtime_features.cc`(그 플래그가 기본으로 켜져 있다) · Builders' Library(modal behavior · 회복 시간 · 토큰 버킷 · 2016). 실험은 다시 돌리지 못했다 — 실험 A 의 전이 줄과 관찰 · 정답 3 · 5 가 서로 같은지, 실험 D 의 두 줄(314 + 2174 · 2604 + 0)이 3초 동안의 호출 수로 말이 되는지를 보았다. Fowler 의 글과 『Release It!』은 다시 열지 않았다(글이 날짜와 요지만 든다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:118 | 사실 | "9건째까지 실패가 5건(55%)이어도" → "… 5건(5/9 ≈ 56%)이어도" | 5/9 = 0.5556 이라 반올림하면 56% 다 | 고침 |
| `2-summary.md`:231 | 이해 | "… 가 초 단위로 반복." → "… 가 짧은 주기로 반복(한 주기는 열림 대기 시간보다 짧을 수 없다 — 실험 D는 대기 50ms라 수십 ms마다 되풀이됐고, 대기가 1초면 아무리 빨라도 1초에 한 번이다)." | 바로 윗줄(현상)과 질문 8 은 "수십 ms마다"인데 이 줄만 "초 단위"였다. 실험 D 는 3초에 53 ~ 54번(약 57ms 에 한 번)이다. 열림이 한 번에 대기 시간만큼은 이어지므로 주기의 아래 끝이 대기 시간이다. 처음 고친 "대기가 초 단위면 초마다"는 대기 30초에서 틀리므로 교차 대조에서 바로잡았다 | 고침 |
| `2-summary.md`:294 | 이해 | 근거 줄의 "AtomicReference·호출 비동기화" → "상태는 AtomicReference에 두고 함수 호출은 동기화하지 않음" | "비동기화"는 비동기로 만든다는 뜻으로 읽힌다. 원문: "the CircuitBreaker does not synchronize the function call" — <https://resilience4j.readme.io/docs/circuitbreaker> | 고침 |

- 문장 다듬기: 0줄.
- 질문과 정답: 정답 9 의 한도마다의 결과(대기 · 요청 한도는 버림 · 연결 한도는 새 연결만 막음 · 재시도 한도는 재시도만 막음)는 정리 글보다 자세하지만 질문이 묻는 것(무엇이 다른가 · 기능의 이름)은 정리 글에 다 있다 — 그대로 두었다.
- 낡음: Resilience4j 문서 · Envoy 문서의 따온 대목이 오늘의 원문과 같다.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 02 의 합

- 읽은 줄: 2,044줄(다섯 주제 × 세 파일).
- 고친 것: 사실 1 · 질문정답 1 · 낡음 2 · 이해 5 · 문장 0줄. 제안 2 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다.
- 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 8 · 9 · 9 · 10)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- 이 묶음에서도 사실은 거의 맞았다. 결함은 **판이 올라가며 바뀐 동작**(JDK 26 의 `HttpRequest.timeout` · JDK 27 · 28 의 구조적 동시성)에서 나왔다 — 글이 "JDK 21" · "preview" 라고 적은 자리는 지금의 JDK(27 이 나와 있고 28 이 2027-03 예정) 문서와 JEP 의 상태를 열어 본다.
- 문장은 다듬을 곳이 거의 없었다(다섯 주제 0줄). 대신 **가리킴말이 가리킬 곳이 없는 곳**("같은 파일") · **식처럼 적은 줄이 다르게 읽히는 곳**("3계층 × 시도 4 = 64") · **근거 줄의 줄임말**("호출 비동기화")을 본다.
- 실험이 확률 모델이면 식으로 어림한 값(0.5³ · 0.1³ · 남은 예산의 뺄셈)을 출력과 맞춰 보면 관찰 줄과 정답의 까닭까지 함께 확인된다.
- Envoy FAQ "How do I configure timeouts?" 는 글이 통째로 바뀌었다(값은 같다) — 이 쪽의 문장을 따옴표로 옮긴 글이 있으면 다시 대조한다. `openjdk.org` · `docs.oracle.com` · `resilience4j.readme.io` · `envoyproxy.io` 는 `curl` 로 열린다.

### 다른 영역에 알릴 것 (묶음 02)

- `languages/java/syntax/README.md` :110: "구조적 동시성(JEP 505) … 25 기준으로도 프리뷰다" — 틀리지 않지만, JDK 27 도 preview(JEP 533)이고 JDK 28 에서 정식이 되도록 JEP 543 이 통합돼 있다(2026-12-23 확인). JDK 28 이 나오면 다시 볼 자리다.
- JDK `HttpClient` 의 요청 timeout 을 "응답 헤더까지"로 적은 다른 영역의 글이 있으면 판을 밝혀야 한다 — JDK 26 문서부터 내장 구현은 응답 본문을 다 소비할 때까지 적용한다(이번에 `cs/` 의 정리 글을 낱말로 찾아서는 `reliability/07` 밖에서 나오지 않았다).

## 묶음 03 (11 ~ 15) — 기준 `f8f3f603`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 11 은 앞선 작업이 고친 커밋(`d1198d65`) 하나를 남기고 끊겨 있었다 — 그 커밋의 고침 셋을 출처로 하나씩 다시 대조해 그대로 두고, 세 파일을 처음부터 다시 읽어 하나를 더 고쳤다. JDK 21 · Redis · PostgreSQL · 컨테이너 실험은 다시 돌리지 못해 출력의 수를 손 계산과 작은 스크립트로 맞춰 보았다(주제마다 적는다).

### 11-rate-limiter

본 것: `2-summary.md` 348줄 · `1-question.md` 19줄 · `3-answer.md` 98줄.

대조한 출처: RFC 6585 §4("MAY include a Retry-After header") · RFC 9110 §10.2.3(절 번호) · IETF datatracker 의 `draft-ietf-httpapi-ratelimit-headers`(지금 판 -12 · 2026-11-20 · "Expires: 24 May 2027" · 헤더 이름 `RateLimit-Policy` · `RateLimit`) · nginx `ngx_http_limit_req_module`("leaky bucket" · "By default, the maximum burst size is equal to zero" · `limit_req_status 503`) · NGINX 블로그 "Rate Limiting with NGINX" · Resilience4j RateLimiter 문서(기본값 셋 · 주기 · `AtomicRateLimiter` · `SemaphoreBasedRateLimiter`) · Stripe "Scaling your API with rate limiters"(March 30, 2017 · 네 종류 · 토큰 버킷 · Redis · "catching exceptions at all levels … fail open" · kill switch · feature flag · alerts) · Redis `INCR` 문서의 「Pattern: rate limiter」 · Redis "Scripting with Lua"("Redis guarantees the script's atomic execution"). 실험 A · B 는 글의 코드(고정 창 · 토큰 버킷)와 슬라이딩 로그 · 카운터를 작은 스크립트로 옮겨 다시 계산했다 — A 의 고정 창 200 · 나머지 100, B 의 고정 창 200 · 로그 100 · 토큰 버킷 199 가 같았다. 슬라이딩 카운터는 판정식을 어떻게 적느냐(`추정 < 한도` 인가 `추정 + 1 ≤ 한도` 인가)에 따라 190 과 189 로 갈려, 글의 189 는 틀렸다고 볼 수 없다. 토큰 버킷 코드의 수(가득 차는 시간 10초 · 오버플로까지 약 10.7일 · 150µs 간격의 충전 초당 약 6.7개 → 100초에 약 767)는 손으로 계산해 출력(766 · 1099)과 맞았다. 실험 C · D · F 는 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:177 · 336 · `3-answer.md`:86 | 낡음 | "draft-ietf-httpapi-ratelimit-headers-11, 2026-11-24 만료 예정의 초안" → "-12, 2026-11-20 게시 · 2027-05-24 만료의 초안 — 2026-12-23 확인" (앞선 커밋 `d1198d65`) | datatracker 의 지금 판이 -12 이고 "Expires: 24 May 2027" 이다. 헤더 이름 둘은 -12 에서도 같다 — <https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/> | 고침 |
| `2-summary.md`:41 | 질문정답 | (없음) → "키마다 저장하는 것: 고정 창은 (창 번호, count), … 리키 버킷은 (줄 길이, 마지막 시각)이다." (앞선 커밋) | 질문 2 가 "무엇을 저장하는지 써라"인데 저장하는 것이 정답 2 에만 있었다. 덧붙인 줄은 정답 2 의 다섯 줄과 같다 | 고침 |
| `2-summary.md`:22 | 이해 | "원본 … 「동작·원리」에 있다" → "「동작·원리」와 「적용」(측정 표)에 있다" (앞선 커밋) | 원본 `ops-patterns/04-rate-limiter` 에서 다섯 구현은 「동작·원리」 아래, 측정 표(`### 측정 — 다섯 구현 비교`)는 「적용 — 풀어나가는 법」 아래에 있다 | 고침 |
| `2-summary.md`:98 · 339 | 질문정답 | 표의 "`nodelay`면 줄 선 요청을 지연 없이 처리" 뒤에 "(차지한 줄 자리는 속도대로 비워진다 — NGINX 블로그)" · 근거 목록에 NGINX 블로그 한 줄 | 정답 7 의 "줄 자리는 속도대로 비워진다"가 정리 글에도 모듈 문서에도 없었다. 원문: "It marks that slot as "taken" and does not free it for use by another request until the appropriate time has passed" — <https://blog.nginx.org/blog/rate-limiting-nginx> | 고침 |

- 문장 다듬기: 0줄.
- 사실: 고칠 것을 찾지 못했다. 실험 C 의 "경계는 리미터 생성 시점부터 센 1초"는 문서의 "splits all nanoseconds from the start of epoch into cycles" 와 표현이 다르지만 글이 "이 실험에서"로 한정한 관찰이라 그대로 둔다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 2 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 12-backpressure-and-load-shedding

본 것: `2-summary.md` 376줄 · `1-question.md` 18줄 · `3-answer.md` 84줄.

대조한 출처: SRE 책 22장("you don't get credit for late assignments with RPCs" · 큐가 스레드의 10배 · 100ms → 1.1초 · "50% or less" · "Gmail often uses queueless servers" · 로드 셰딩의 정의 · 10,000 / 11,000 / 9,000 QPS 의 예 · 헬스체크 실패는 "very similar to crashing") · SRE 책 21장(지난 2분의 `requests` · `accepts` · 1.1 이면 "one request will be rejected by the backend for every 10 requests accepted" · 중요도 네 단계와 기본값 · "orthogonal to its latency requirements" · "propagate criticality automatically" · executor load average 의 지수 감쇠 · "just below 3X" → "just 1.1x") · RFC 8289(§4.2 INTERVAL 100 ms · §4.3 "TARGET SHOULD be set to 5 ms" · §5.6 의 `t + INTERVAL / sqrt(count)`) · Maurer "Fail at Scale" 의 인터넷 아카이브 보관본("a value of 5 milliseconds for M and 100 ms for N tends to work well" · `onNewRequest`) · JDK 21 API(`newFixedThreadPool` "operating off a shared unbounded queue" · `CallerRunsPolicy` "unless the executor has been shut down, in which case the task is discarded"). 실험은 다시 돌리지 못했다 — 출력의 수를 손으로 맞춰 보았다: 여섯 정책 모두 입장거절 + 폐기 + 처리 = 1500 · 중요 + 일반 = goodput · 초당 goodput 의 합 = goodput · 괄호의 %(11 · 69 · 11 · 69 · 66 · 67) · 리틀의 여섯 줄(λ × W 가 L 과 0.1 안) · 관찰 2 의 "6배"(1028 / 162 ≈ 6.3) · 근거 줄의 40 / 195.5 ≈ 205ms. 정답 2 의 셈(320/s · 0.5초 · 144 · 8 · 25ms)도 맞다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:98 | 질문정답 | (없음) → "둘이 잘 맞는 까닭도 같은 글이 적는다: CoDel이 짧은 타임아웃으로 긴 큐가 쌓이지 않게 하고, 적응형 LIFO가 새 요청을 큐 앞에 두어 그 타임아웃 안에 끝날 가능성을 높인다." | 질문 6 의 뒷부분("적응형 LIFO는 왜 CoDel과 잘 맞나")의 답이 정답 6 에만 있었다. 원문: "CoDel sets short timeouts, preventing long queues from building up, and adaptive LIFO places new requests at the front of the queue, maximizing the chance that they will meet the deadline set by CoDel" — <https://queue.acm.org/detail.cfm?id=2839461>(보관본으로 확인) | 고침 |
| `2-summary.md`:111 | 질문정답 | (없음) → "중요도는 사용자와 가까운 곳(대개 HTTP 프런트엔드)에서 정한다. 서비스는 예상되는 `CRITICAL`·`CRITICAL_PLUS` 트래픽을 모두 처리할 용량을 미리 확보해 둔다(같은 장)." | 정답 7 의 두 불릿(프런트엔드에서 정함 · 용량 확보)이 정리 글에 없었다. 원문: "set the criticality as close as possible to the browsers or mobile clients—typically in the HTTP frontends" · "Services are expected to provision enough capacity for all expected CRITICAL and CRITICAL_PLUS traffic" — <https://sre.google/sre-book/handling-overload/> | 고침 |
| `2-summary.md`:59 | 이해 | "이것은 리틀의 법칙(평균끼리의 관계)이 아니라 처리율이 일정하다는 가정의 근사다. …" → "이 셈은 처리율이 일정하다고 본 근사다. 리틀의 법칙은 평균끼리의 관계라서, 과부하가 이어져 큐가 계속 가득 차 있을 때(평균 L ≈ 한도, 거절된 것을 뺀 큐에 들어가는 비율 λ ≈ 처리율) 같은 값을 **평균** 대기로 준다. … 개별 요청의 대기는 이보다 길어질 수 있다." | 이 줄은 "한도 ÷ 처리율"이 리틀의 법칙이 아니라고 하는데, 같은 글의 「적용」 1 의 3번 · 장애 1 의 대처 · 근거 줄은 같은 셈을 "리틀의 법칙"이라 부르고 정답 2 도 L = λW 로 푼다. 정답 2 가 적은 조건(큐가 계속 가득 차 평균 L ≈ 한도)을 옮겨 두 쪽을 이었다. 식: 큐가 늘 K 로 차 있고 나가는 비율이 μ 면 W = L/λ = K/μ. λ 는 제안된 도착률이 아니라 거절을 뺀 비율이다(300/s 를 넣고 200/s 로 처리하면 200/s). 처리 시간이 흔들리면 짧게 기다리는 요청도 있어 "길어진다"를 정답 2 와 같은 "길어질 수 있다"로 맞췄다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다. SRE 두 장 · RFC 8289 · JDK 21 문서의 따온 문장이 오늘의 원문과 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 13-idempotency

본 것: `2-summary.md` 301줄 · `1-question.md` 18줄 · `3-answer.md` 77줄.

대조한 출처: IETF datatracker 의 `draft-ietf-httpapi-idempotency-key-header`(지금 판 -09 · "21 November 2026" · "Expires: 25 May 2027" · §2.6 Idempotency Enforcement · §2.7 Error Handling 의 400 · 422 · 409 가 모두 SHOULD) · Stripe API 문서 "Idempotent requests" · Stripe "Advanced error handling"(400 은 같은 키에 같은 오류 · 500 은 "indeterminate" · "Don't retry with a new idempotency key until you've resolved the original outcome" · 실행 전 오류(잘못된 파라미터 · 속도 제한)는 저장하지 않음 · 409 Conflict 의 뜻 · `Idempotent-Replayed: true` · 장바구니 ID 에서 키를 파생) · Brandur Leach 의 글("Oct 27, 2017" · `started` · `ride_created` · `charge_created` · foreign state mutations · completer · reaper "about 72 hours") · RFC 9110 §9.2.2. 실험은 다시 돌리지 못했다 — 출력의 수를 맞춰 보았다: 응답 수의 합이 방식마다 100(17 + 83 · 22 + 5 + 73 · 5 + 95) · "라운드당 1.8 ~ 3.4" = 9 ~ 17 ÷ 5 · `170011` = 17.11.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:55 · 297 | 낡음 | "draft-ietf-httpapi-idempotency-key-header-07, 2025-10-15 게시, 2026-04-18 만료" → "-09, 2026-11-21 게시 · 2027-05-25 만료 — RFC 아님. 2026-12-23 확인" | datatracker 의 지금 판이 -09 이고 살아 있는 초안이다("Active Internet-Draft"). 글이 쓰는 대목(§2.6 · §2.7 의 400 · 422 · 409)은 -09 에서도 같은 절 번호 · 같은 상태 코드다 — <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/> | 고침 |
| `2-summary.md`:37 · 66 · 295 · `3-answer.md`:24 | 낡음 | "Stripe는 키를 24시간 이상 지나면 지울 수 있고" → "Stripe(API v1)는 만든 지 24시간이 넘은 키를 자동으로 지우고" · 저장 정책 표 아래에 "이 표는 Stripe API v1의 동작이다. 지금 문서는 API v2를 따로 적는다 — …" 한 줄 · 근거 줄과 정답 2 도 같게 | 문서의 문장이 바뀌었다. 지금 원문: "For API v1, Stripe automatically removes keys after they're at least 24 hours old. If you reuse a key after Stripe removes it, Stripe treats the request as new." · "With API v2, retries don't repeat successful operations. Stripe retries failed or partially failed work to completion when possible and returns an updated response." — <https://docs.stripe.com/api/idempotent_requests> | 고침 |
| `2-summary.md`:301 | 이해 | 실험 목록의 "2회 실행" → "집필 2회 + 점검 3회 실행" | 같은 글의 실험 머리 줄(:126)이 "집필 2회·점검 3회 실행에서 naive 5라운드 합 9~17개"라고 적고, 관찰과 정답의 범위(9 ~ 17 · 6 ~ 57)도 다섯 번의 것이다 | 고침 |
| `2-summary.md`:107 ~ 110 · `3-answer.md`:47 | 구조 | 실험의 이름이 A · B · C 다음에 E 다(D 가 없다) — E1 · E2 를 D1 · D2 로 당기거나, D 가 빠진 까닭을 한 줄 적는 안 | 정답 5 의 "(실험 E)"와 장애 2 · 정답 8 의 "실험 E1 · E2"가 함께 바뀌어야 해 제안으로 둔다 | 제안 |

- 문장 다듬기: 0줄.
- 사실: 고칠 것을 찾지 못했다. 저장 정책 표의 네 줄은 오늘의 Stripe 문서 두 쪽과 맞는다(API v1 기준).
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 14-graceful-shutdown

본 것: `2-summary.md` 342줄 · `1-question.md` 17줄 · `3-answer.md` 71줄.

대조한 출처: `kubernetes/website` 저장소의 `pod-lifecycle.md` 와 `pod-termination.md`(아래 표) · 기능 게이트 `PodLifecycleSleepAction` 의 쪽(alpha 1.29 · beta 1.30 ~ 1.33 · stable 1.34) · "Container Lifecycle Hooks"(Sleep 핸들러 · "`sleep` are executed by the kubelet process") · Spring Boot 소스 `ServerProperties.java`(v3.3.0 `Shutdown.IMMEDIATE` · v3.4.0 `Shutdown.GRACEFUL`) · `LifecycleProperties.java` v3.4.0(`Duration.ofSeconds(30)`) · Spring Boot 문서 "Graceful Shutdown"("Jetty, Reactor Netty, and Tomcat will stop accepting new requests at the network layer" · "The use of persistent connections can also change the way that requests stop being accepted") · Docker `container stop` 문서("10 seconds for Linux containers") · Dockerfile reference("will not receive Unix signals") · pid_namespaces(7)("Only signals for which the "init" process has established a signal handler …" · "SIGKILL or SIGSTOP are treated exceptionally") · JDK 21 `HttpServer.stop`("closing the listening socket and disallowing any new exchanges from being processed"). `sh -c "sleep …"` 에서 셸이 부모로 남는지는 이 PC 의 dash 0.5.12 로 직접 보았다 — 글의 관찰과 같았다(`sh` 가 남고 `sleep` 은 자식). 컨테이너 실험은 다시 돌리지 못했다 — 로그와 표의 수를 맞춰 보았다: 실패 = 보낸 요청 − HTTP 200(56 · 0 · 34 · 26 · 16) · `graceful3` 의 시각(5899 → 6901 → 9922ms = 전파 1초 + 기한 3초) · 1 + 5 = 6초와 실측 5.6초.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:54 · 335 | 낡음 | "쿠버네티스 문서 "Pod Lifecycle — Termination of Pods"의 순서다." → "쿠버네티스 문서 "Termination of Pods"의 순서다(전에는 "Pod Lifecycle" 쪽의 한 절이었고, 2026-11부터 따로 떨어진 쪽이다 — 2026-12-23 확인)." · 근거 줄의 주소를 새 쪽으로 바꾸고 전의 자리에는 요약과 링크만 남았다고 적음 | 종료 순서(2초 연장 · "At the same time as the kubelet is starting graceful shutdown of the Pod, …" · "Terminating endpoints always have their `ready` status as `false`")가 새 쪽 `pod-termination.md` 로 옮겨졌다(PR #56041 "Simplify Pod Lifecycle page and add dedicated Pod termination page" 이 2026-11-15 에 `main` 으로 병합됐다. 커밋 "Add pod termination concept page"의 날짜 2026-06-06 은 PR 가지에서 쓴 날이라 공개된 때가 아니다 — 처음에 2026-06 으로 적었던 것을 바로잡았다). `pod-lifecycle.md` 의 그 절에는 지금 요약과 "see Termination of Pods" 만 있고 글이 따온 문장이 없다 — <https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/> | 고침 |
| `2-summary.md`:183 | 질문정답 | "기한은 … 종료 시작 시각 + N으로 정한다." 뒤에 "길이는 가장 긴 정상 요청 시간을 기준으로 잡는다 — 평균으로 잡으면 그보다 오래 걸리는 요청이 잘릴 수 있다(원본 ops-patterns/19의 측정)." | 정답 7 의 "드레이닝 기한: 가장 긴 정상 요청 시간 기준"이 정리 글에 없었다. 원본 `ops-patterns/19-graceful-shutdown` 이 "최악 요청 기준으로 잡는다 — 평균이면 절반이 잘린다"고 적는다. "절반"은 원본의 측정 조건에서 나온 수라 옮기지 않고 "잘릴 수 있다"로만 적었다 | 고침 |

- 문장 다듬기: 0줄.
- 사실: 고칠 것을 찾지 못했다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 15-logging

본 것: `2-summary.md` 328줄 · `1-question.md` 19줄 · `3-answer.md` 94줄.

대조한 출처: The Twelve-Factor App XI("never concerns itself with routing or storage of its output stream" · "writes its event stream, unbuffered, to `stdout`") · OpenTelemetry Logs Data Model("Status: Stable" · 필드 열둘의 이름과 차례 · SeverityNumber 범위 여섯 줄) · Logback v_1.5.18 소스 `AsyncAppenderBase.java`(`DEFAULT_QUEUE_SIZE = 256` · `discardingThreshold = queueSize / 5` · `remainingCapacity() < discardingThreshold` · `neverBlock` 이면 `offer` · `take()` 뒤 `drainTo` · `DEFAULT_MAX_FLUSH_TIME = 1000`) · `AsyncAppender.java`(`level.toInt() <= Level.INFO_INT`) · Log4j 2 "Asynchronous loggers"("256 × 1024 (GC-free mode: 4 × 1024)" · Trade-offs 의 "Lower sustainable throughput") · Spring Boot 문서 Logging(`logging.structured.format.console` · `CONSOLE_LOG_STRUCTURED_FORMAT` · ECS · GELF · Logstash) · Docker "JSON File logging driver"("Defaults to -1 (unlimited)") · OWASP Logging Cheat Sheet "Data to exclude". 실험은 다시 돌리지 못했다 — 수를 맞춰 보았다: 256 ÷ 5 = 51 · 256 × 2ms = 512ms 와 최댓값 약 530ms · 타임스탬프 1790834459352 = 2026-10-01 · 줄 단위 샘플의 "일부만 남은 요청 373"(남은 줄 452 ÷ 5000 ≈ 9% 일 때 1 − 0.91⁵ ≈ 38%) · 정답 6 의 0.1⁵.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:46 | 질문정답 | "**stdout에 이벤트 스트림으로** 쓰라고 한다" → "**stdout에 이벤트 스트림으로**, 버퍼 없이(unbuffered) 쓰라고 한다" | 정답 7 의 "stdout에 버퍼 없이"가 정리 글에 없었다. 원문: "each running process writes its event stream, unbuffered, to `stdout`" — <https://12factor.net/logs> | 고침 |
| `2-summary.md`:293 | 질문정답 | 장애 5 의 대처 끝에 "이미 남은 토큰은 폐기하고 다시 발급하며, 로그 저장소의 그 기간 데이터를 어떻게 처리할지 절차를 정한다." | 정답 10 의 둘째 불릿("이미 남은 것: 해당 토큰 폐기(재발급), 로그 저장소의 해당 기간 데이터 처리 절차")이 정리 글에 없었다. 정답의 글을 그대로 옮긴 것이다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다. 판을 박아 둔 자리(Logback 1.5.18 · Spring Boot 3.4 · JDK 21)는 그 판의 소스 · 문서와 같고, OTel 데이터 모델 · Log4j 2 · Docker 문서의 값도 오늘의 원문과 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합

- 읽은 줄: 2,210줄(다섯 주제 × 세 파일).
- 고친 것: 사실 0 · 질문정답 7 · 낡음 4 · 이해 3 · 문장 0줄. 제안 1 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다. 11 의 수에는 앞선 커밋 `d1198d65` 의 셋(낡음 1 · 질문정답 1 · 이해 1)이 들어 있다.
- 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 9 · 9 · 8 · 10)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 03 뒤)

- 이 묶음에서 틀린 사실은 하나도 나오지 않았다. 결함은 두 꼴이다 — **정답에만 있고 정리 글에 없는 답**(다섯 주제에서 일곱 곳)과 **출처가 그 사이 바뀐 자리**(IETF 초안 둘의 판 · Stripe 문서의 문장 · 쿠버네티스 문서의 쪽이 갈라짐).
- 글이 따옴표로 옮긴 문장을 출처에서 찾지 못하면 틀렸다고 보기 전에 **쪽이 갈라졌는지** 본다 — 쿠버네티스 문서는 2026-11 에 파드 종료를 따로의 쪽으로 옮겼다(전의 주소와 닻은 살아 있어 링크 검사로는 드러나지 않는다). 언제 옮겼는지는 문서 저장소에서 그 파일을 더한 PR 의 병합 날짜로 확인한다(커밋 날짜는 가지에서 쓴 날이라 몇 달 앞설 수 있다).
- Stripe 문서는 이제 API v1 과 v2 를 나눠 적는다. Stripe 의 멱등 키 · 재시도 동작을 적은 글은 어느 쪽 이야기인지 밝혀야 한다.
- `blog.nginx.org` · `docs.stripe.com` · `brandur.org` · `12factor.net` · `logging.apache.org` · `man7.org` 는 `curl` 로 열린다. 쿠버네티스 · Docker · OWASP · OTel 문서는 저장소의 원본 마크다운을 받는 편이 글자 대조에 낫다.

### 다른 영역에 알릴 것 (묶음 03)

- `cs/api-design/05-idempotency-keys`(`2-summary.md` :128 · :346 · `3-answer.md` :81) · `cs/distributed/03-partial-failure-and-timeouts/2-summary.md` :294: 멱등 키 초안을 "-07 · 2026-04-18 만료 · 만료된 Internet-Draft"로 적는다 — 지금 판은 -09(2026-11-21 게시 · 2027-05-25 만료)이고 살아 있는 초안이다(2026-12-23 확인).
- `cs/api-design/05-idempotency-keys/2-summary.md` :134 · `cs/distributed/03-partial-failure-and-timeouts`(`2-summary.md` :266 · `3-answer.md` :72): "Stripe 는 24시간 이상 지난 키를 지울 수 있다" — 지금 문서는 "For API v1, Stripe automatically removes keys after they're at least 24 hours old" 다.
- `cs/api-design/14-rate-limit-and-quota-contracts`(`2-summary.md` :85 · :315 · `3-answer.md` :39): 한도 헤더 초안을 "-11 · 2026-11-24 만료"로 적는다 — 지금 판은 -12(2026-11-20 게시 · 2027-05-24 만료)다.
- `cs/os/06-signals/2-summary.md` :384 · `cs/ops-patterns/19-graceful-shutdown/2-summary.md` :279: 쿠버네티스 문서 "Pod Lifecycle — Termination of Pods" 를 근거로 든다 — 종료 순서의 본문은 2026-11 부터 따로의 쪽 "Termination of Pods"(`/docs/concepts/workloads/pods/pod-termination/`)에 있다.

## 묶음 04 (16 ~ 20) — 기준 `bcaaef1c`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 시작할 때 잰 `check_notes.py --all` 은 873 PASS / 0 FAIL 이다.

### 16-metrics-and-golden-signals

본 것: `2-summary.md` 311줄 · `1-question.md` 19줄 · `3-answer.md` 81줄.

대조한 출처: Google SRE 책 6장("If you can only measure four metrics of your user-facing system, focus on these four" · 빠른 500 · "a slow error is even worse than a fast error" · explicitly / implicitly / by policy · "many systems degrade in performance before they achieve 100% utilization" · "average latency of 100 ms … 1% of requests might easily take 5 seconds" · "by factors of roughly 3") · Gregg "The USE Method"(세 정의 · "Does Low Utilization Mean No Saturation?") · Grafana 블로그 RED(쪽의 날짜 2018-08-03 · "RED Method is about caring about your users … USE Method is about caring about your machines") · Gorilla 논문(16 bytes → 1.37 bytes · 12x · "about 96% of all time stamps" · "Roughly 51% of all values") · Prometheus 문서 저장소의 `metric_types.md`("Do not use a counter to expose a value that can decrease") · `histograms.md`(분위수는 집계할 수 없음 · 220ms 예의 295ms) · `naming.md`(높은 카디널리티 금지) · Prometheus 저장소 `docs/querying/functions.md`(선형 · 지수 보간 · "the upper bound of the second highest bucket is returned" · rate 먼저) · `docs/querying/api.md`(`seriesCountByMetricName` · `labelValueCountByLabelName`) · `tsdb/chunkenc/xor.go`(go-tsz · "Gorilla has a max resolution of seconds, Prometheus milliseconds") · `promql/functions.go`("Counter reset: model as starting from zero") · Prometheus 릴리스 목록(v3.15.0 = 2026-09-25 — 실험 날의 최신). 실험은 다시 돌리지 못했다 — 분포(97% 20~80ms · 3% 1.5~2.5s)에서 평균 0.1085 · coarse p50 0.0515 · fine p50 0.0515 · coarse p99 1 + 9 × 0.667 = 7.0 · fine p99 2.167 을 손으로 계산해 출력과 맞춰 보았고, 버킷 누적 수 · 요청 수의 합(46290 + 251 = 46541) · 시계열 수(5000 + 11 + 4 + 2 와 나머지 10)도 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:140 | 이해 | "이 분포에서 0~0.1s 버킷 안 관측이 고르게 퍼져 있어 선형 보간이 잘 맞았다(우연에 가깝다)." → "선형 보간은 버킷 안 관측이 고르게 퍼져 있다고 본다. 이 분포의 관측(20~80ms)은 0~0.1s 버킷의 가운데(0.05s)를 중심으로 대칭이라 coarse의 추정이 맞았고, fine에서는 p50이 경계 0.05 바로 위에 있어 보간할 거리가 짧았다(우연에 가깝다)." | 관측은 20~80ms 에만 있어 0~0.1s 버킷 안에 고르게 퍼져 있지 않다(같은 절의 실험 조건). 맞은 까닭은 계산으로 드러난다 — coarse: 0.5 ÷ 0.97 × 0.1 = 0.0515(대칭이라 가운데가 맞음) · fine: 0.05 + 0.05 × (0.5 − 0.485) ÷ 0.485 = 0.0515(경계 바로 위) | 고침 |
| `2-summary.md`:247 | 질문정답 | 장애 1 의 "보이는 형태"에 "같은 응답의 `labelValueCountByLabelName`(레이블 이름별 값의 수) 상위에 그 레이블이 보인다." 를 더함 | 정답 9 의 "볼 것"에 있는 `labelValueCountByLabelName` 이 정리 글에 없었다. 원문: "labelValueCountByLabelName: This will provide a list of the label names and their value count." — Prometheus 저장소 `docs/querying/api.md` | 고침 |

- 문장 다듬기: 2줄. :182 "상대 오차를 해상도만큼으로 묶는다" → "상대 오차가 해상도가 정한 범위를 넘지 않게 한다" · :141 "간격이 컨테이너 CPU 제한에서 흔들린 탓이다" → "간격이 컨테이너 CPU 제한 아래에서 일정하지 않았던 탓이다".
- 사실 · 낡음: 고칠 것을 찾지 못했다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 2줄 · 구조 제안 0 · 확인하지 못함 0.

### 17-distributed-tracing

본 것: `2-summary.md` 298줄 · `1-question.md` 19줄 · `3-answer.md` 82줄.

대조한 출처: W3C Trace Context("W3C Recommendation 23 November 2021") · Trace Context Level 2("W3C Candidate Recommendation Draft 28 March 2024" — 오늘도 이 판이다 · "The second least significant bit of the trace-flags field denotes the random-trace-id flag" · "at least the right-most 7 bytes") · W3C Baggage("W3C Candidate Recommendation Snapshot 30 May 2024" — 오늘도 이 판이다 · 3.3.2 Limits 의 MUST · 64 · 8192 · MAY drop · "minimum requirements" · 5절 "Systems MUST assess the risk of header abuse") · OTel 의미 규약 `messaging-spans.md`("Status: Development" · "SHOULD link to the message's creation context" · "the only option to correlate producer and consumer(s) in batch scenarios" · 메시지가 하나일 때의 MAY) · `http-spans.md` "HTTP client span duration" · OTel 명세 `trace/sdk.md`("The default sampler is `ParentBased(root=AlwaysOn)`" · "The exact algorithm was never specified") · `sdk-environment-variables.md`(`OTEL_TRACES_SAMPLER` 기본 "parentbased_always_on") · Collector contrib `tailsamplingprocessor/README.md`(`decision_wait` 30s · `num_traces` 50000 · 같은 인스턴스 · loadbalancing) · Dapper 논문(2.2 Instrumentation points · 4.4 Adaptive sampling) · OTel Java 릴리스 목록(v1.66.0 = 2026-09-11). 실험은 다시 돌리지 못했다 — 수를 맞춰 보았다: 25 ÷ 212 ≈ 12% · 20 ~ 26개가 남으면 87.7 ~ 90.6% 가 사라짐.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:147 | 낡음 | "명세 main은 이것을 `ProbabilitySampler`로 대체 예정(deprecated)이라고 적는다(2026-10-01 열람)." → "명세 main은 이것을 폐기 예정(deprecated)으로 두고 `ProbabilitySampler`를 대신 쓰라고 적는다. SDK 구현은 적어도 2027-01-01까지 원래 `TraceIdRatioBased`를 없애거나 동작을 바꾸지 않아야 하고, 그 뒤에는 같은 설정의 `ProbabilitySampler`로 조용히 바꾸기를 권한다(2026-12-23 열람)." | 원문: "The `TraceIdRatioBased` sampler is deprecated in favor of the composable `ProbabilitySampler`. … OpenTelemetry SDK implementors SHALL NOT remove or modify the behavior of the original `TraceIdRatioBased` sampler until at least January 1, 2027. At that time, SDK implementors are encouraged to silently replace TraceIdRatioBased configuration with an equally-configured `ProbabilitySampler`." — <https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/trace/sdk.md>. 기한이 아흐레 뒤라 날짜를 글에 적어 두었다 | 고침 |
| `2-summary.md`:148 | 사실 | "원하는 초당 트레이스 수로 확률을 조절하는" → "원하는 단위 시간당 트레이스 수로 확률을 조절하는" | 원문(4.4): "parameterized not by a uniform sampling probability, but by a desired rate of sampled traces per unit time" — 논문은 "초"라고 적지 않는다 | 고침 |
| `2-summary.md`:136 ~ 150 | 구조 | §6 에 `ProbabilitySampler`(tracestate 의 `th` · `rv` 로 결정을 맞추는 일관 확률 샘플링)를 한 항목으로 더하고, 2027-01-01 뒤에 `TraceIdRatioBased` 의 설명을 그쪽으로 옮길지 | 명세가 대체를 적었고 기한이 가깝다. 절의 줄기가 바뀌는 일이라 고치지 않았다 | 제안 |

- 문장 다듬기: 0줄.
- 질문의 글은 고치지 않았다. 정답 7 의 `TraceIdRatioBased` 풀이는 지금의 명세와 어긋나지 않는다.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 18-logs-traces-audit-roles

본 것: `2-summary.md` 275줄 · `1-question.md` 19줄 · `3-answer.md` 103줄.

대조한 출처: OTel 문서 저장소 "Signals"("OpenTelemetry currently supports: Traces · Metrics · Logs · Baggage" · "Also under development or at the proposal stage: Events · Profiles" — 오늘도 같다) · Log4j 2 "Asynchronous loggers"("If logging is part of your business logic, e.g. you are using Log4j as an audit logging framework, we would recommend to synchronously log those audit messages") · OWASP Logging Cheat Sheet("Audit trails" · "Business process monitoring" · "Build in tamper detection so you know if a record has been modified or deleted" · "must not be destroyed before the duration of the required data retention period, and must not be kept beyond this time") · PostgreSQL 17 문서 TRUNCATE("TRUNCATE will not fire any ON DELETE triggers … But it will fire ON TRUNCATE triggers") · SELECT("The use of … FOR UPDATE … requires UPDATE privilege as well") · Explicit Locking 의 자문 잠금 · 삭제권 17조 3항 (b)("for compliance with a legal obligation which requires processing" — 영국 법령 사이트의 같은 조문으로 읽었다). 실험(Logback · PostgreSQL · 해시 체인)은 다시 돌리지 못했다 — 출력과 풀이를 읽어 맞춰 보았고, 17 의 수(212개 중 25개 · 20 ~ 26개)를 옮긴 두 곳도 17 과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:231 | 질문정답 | "트레이스에는 감사 행의 ID를 속성으로 달아 서로 찾아가게만 한다." → "트레이스에는 감사 행의 ID(또는 업무 ID)를 속성으로 달고 감사 행에는 trace ID 칸을 두어, 서로 찾아가게만 한다." | 정답 8 의 "감사 행에 trace ID를 칸으로 둔다"가 정리 글에 없었다(정리 글은 한쪽 방향만 적고 "서로"라고 했다). 정답의 글을 옮긴 것이다 | 고침 |
| `2-summary.md`:153 | 사실 | 영국 ICO 삭제권 지침의 백업 항목("쓰지 못하게 묶어 두었다가 정해진 주기에 덮어쓴다") | ICO 사이트가 `curl` 을 막아(자바스크립트 확인 쪽) 원문을 열지 못했다. 보관소 사이트도 닫혀 있었다. 글의 문장은 그대로 두었다 | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 1.

### 19-performance-measurement

본 것: `2-summary.md` 255줄 · `1-question.md` 18줄 · `3-answer.md` 79줄.

대조한 출처: wrk2 README("from the sending of the first byte of the request to the time the complete response was received" · "coordinating with the server to avoid measurement during high latency periods" · "from the time the transmission *should* have occurred" · `--u_latency` · "runs shorter than 10-20 seconds may not present useful information" · 예의 `-t2 -c100 -d30s -R2000`) · HdrHistogram README("between 0 and 3,600,000,000 while maintaining a value precision of 3 significant digits" · "(or 0.1%)" · `recordValueWithExpectedInterval()` 의 "linearly decreasing in steps of expectedIntervalBetweenValueSamples") · k6 문서 저장소의 `open-vs-closed.md`("In some testing literature, this problem is known as coordinated omission") · `dropped-iterations.md` · `constant-arrival-rate.md`(`maxVUs` "If unset, same as `preAllocatedVUs`") · `metrics/reference.md`(`http_req_duration` · `dropped_iterations`) · Prometheus `histograms.md` · Gregg 의 methodology 쪽("Passive Benchmarking Anti-Method" · "Active Benchmarking") · 책 쪽의 목차("12. Benchmarking"). 실험은 다시 돌리지 못했다 — 모델로 다시 계산해 출력과 맞춰 보았다: A 평균 (999 + 1599 × 1.2) ÷ 1600 ≈ 1.8ms · A′ 의 더해진 표본 ⌊(999.3 − 5) ÷ 5⌋ = 198 · A′ 평균 ≈ 56.9ms · A′ p99(위에서 18째) 999 − 17 × 5 = 914ms · B p99(위에서 16째, 한 건에 3.8ms 씩 따라잡음) ≈ 942ms · B 평균 ≈ 83.5ms.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:12 | 이해 | 첫 표의 줄 이름 "계획 시각부터 잼(도착률 고정)" → "계획 시각부터 잼(wrk2 방식)" | 그 줄의 수(84ms · 939ms)는 실험의 B(closed · 계획 시각부터)의 것이다. 도착률을 고정한 것은 C(open — 81.2ms · 935.3ms)다. 같은 글의 실험 출력과 맞췄다. 줄 이름의 폭이 달라져 수의 칸 자리도 윗줄에 맞췄다 | 고침 |
| `2-summary.md`:167 | 사실 | 코드 주석 "(k6 문서 constant-arrival-rate 예)" → "(꼴은 k6 문서 constant-arrival-rate 예, 수치는 예시)" | k6 문서의 예는 `rate: 30` · `duration: '30s'` · `preAllocatedVUs: 2` · `maxVUs: 50` 이고 글의 수(200 · 1m · 50 · 300)와 다르다 — <https://grafana.com/docs/k6/latest/using-k6/scenarios/executors/constant-arrival-rate/> | 고침 |

- 문장 다듬기: 1줄. :81 "도착률이 응답 시간에 묶인다" → "도착률이 응답 시간에 따라 정해진다".
- 낡음: 고칠 것을 찾지 못했다. 글이 스스로 `[?]` 로 둔 둘(Gil Tene 의 강연 · 책 12장의 본문)은 이번에도 열지 않았고 표시를 그대로 두었다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1줄 · 구조 제안 0 · 확인하지 못함 0.

### 20-performance-method-and-amdahl

본 것: `2-summary.md` 296줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

대조한 출처: Gregg 의 methodology 쪽(Problem Statement Method 의 질문 여섯 · Scientific Method 의 다섯 단계 · 안티 방법론 여섯의 단계 — Streetlight "familiar · found on the Internet · found at random" · Random Change "Measure a performance baseline … Goto step 1" · Blame-Someone-Else "When proven wrong, go to 1" · Passive Benchmarking "Make a slide deck of the results" · Traffic Light "All green? Assume everything is good.") · 책 쪽의 목차 · Amdahl 1967 의 재수록본(IEEE SSCS News Summer 2007 — "data management housekeeping" · "accounts for 40% of the executed instructions" · 편집자 주 "Interestingly, it has no equations and only a single figure" · "pp. 483–485") · perfdynamics.com 의 USL 쪽(α · β · "contention effects or coherency effects") · HikariCP 소스 `MicrometerMetricsTracker.java`(`hikaricp.connections.acquire` 는 `Timer.builder(...).description(...).tags(...).register(...)` — 히스토그램 설정이 없다 · `hikaricp.connections.pending` 은 Gauge). 실험은 다시 돌리지 못했다(JDK 21 · 코어 고정) — 수를 다시 계산했다: 524 ÷ 271 = 1.93 · 554 ÷ 295 = 1.88 · 518 ÷ 383 = 1.35 · 예측 1 ÷ (0.1 + 0.45) = 1.82 · 1 ÷ 0.75 = 1.33 · 워커 2 · 4 의 W ÷ 15ms(133 · 267) · 4 ÷ 10ms = 400 · 32 ÷ 403 = 79.4ms · 풀 대기 = 평균 − 15.3 · 적용 3 의 56.0 · 6.7 · 3.3%.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:68 | 사실 | "지금 쓰는 식은 그 논증을 후대에 식으로 정리한 것이다 [?] — 원문 PDF를 열지 못해 "원문에 식이 없다"는 점은 2차 출처로만 확인했다." → "지금 쓰는 식은 그 논증을 후대에 식으로 정리한 것이다. 본문은 IEEE SSCS News(Summer 2007)의 재수록본으로 읽었다 — 식이 없고, 재수록본의 편집자 주도 "it has no equations and only a single figure"라고 적는다(2026-12-23 열람)." | 재수록본의 본문을 받아 읽었다(저장소에 싣지 않았다). 본문에 등호가 든 식이 없고 편집자 주가 같은 말을 적는다. 글이 `[?]` 로 미뤄 둔 것을 확인해 표시를 뗀 것이다 | 고침 |
| `2-summary.md`:217 | 사실 | "위 HikariCP 지표 이름은 Micrometer 연동 기준의 예다. 히스토그램 버킷 노출 여부는 설정에 따른다 [?]." → "위 HikariCP 지표 이름은 Micrometer 연동 기준이다. HikariCP는 획득 시간(`hikaricp.connections.acquire`)을 히스토그램 설정 없는 Timer로 등록한다(HikariCP 소스 `MicrometerMetricsTracker`, 2026-12-23 열람). 그래서 `_bucket` 시계열은 기본으로 나오지 않고, 레지스트리 쪽에서 백분위 히스토그램이나 SLO 버킷을 켜야 나온다(16 「적용」 3의 Spring Boot 설정과 같은 방식)." | <https://github.com/brettwooldridge/HikariCP/blob/dev/src/main/java/com/zaxxer/hikari/metrics/micrometer/MicrometerMetricsTracker.java> 의 `connectionObtainTimer` 는 `publishPercentileHistogram` 을 부르지 않는다. 같은 영역 16 의 「적용」 3 이 Spring Boot 의 `percentiles-histogram` "(또는 SLO 버킷 설정)"을 적는다. Micrometer 의 `DistributionStatisticConfig.isPublishingHistogram()` 도 백분위 히스토그램이 켜졌거나 `serviceLevelObjectives` 가 있으면 참이다 — 처음에 백분위 히스토그램만 적었던 것을 바로잡았다 | 고침 |
| `2-summary.md`:73 | 이해 | 실험 1 의 첫 줄 끝에 "이 실험의 s는 §3 식의 배율 s가 아니라 직렬 비율이다 — §3의 기호로는 p = 1 − (직렬 비율), 배율 = P다." | 바로 앞 절(§3)은 s 를 "그 부분을 몇 배 빠르게 했나"로 정의하는데 실험 1 의 글 · 코드 · 출력은 s 를 직렬 비율로 쓴다. 출력은 실험 기록이라 글자를 바꾸지 않고 풀이를 덧붙였다 | 고침 |

- 문장 다듬기: 3줄. "기준선"(baseline 의 뜻) → "베이스라인" 세 곳 — :31 그림의 "② 측정(기준선)"(늘어난 폭만큼 아래 두 줄의 세로줄 자리를 맞췄다) · :189 "기준선: k6 open 200 rps" · :194 "기준선 범위". 같은 글의 :170 과 정답 7 · 8 · 9 가 이미 "베이스라인"이라 적는다.
- 낡음: 고칠 것을 찾지 못했다. 글이 `[?]` 로 둔 "책 2장의 절 번호"는 그대로 두었다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 3줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 합

- 읽은 줄: 1,941줄(다섯 주제 × 세 파일).
- 고친 것: 사실 4 · 질문정답 2 · 낡음 1 · 이해 3 · 문장 6줄. 제안 1 · 확인하지 못함 1. 질문의 글(`1-question.md`)과 정답의 글(`3-answer.md`)은 한 곳도 고치지 않았다 — 고친 것은 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 10 · 10 · 9 · 9)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 04 뒤)

- 이 묶음에서도 틀린 수치는 나오지 않았다. 나온 꼴은 넷이다 — **글이 `[?]` 로 미뤄 둔 것을 출처에서 확인할 수 있는 경우**(Amdahl 의 재수록본 · HikariCP 소스), **절마다 같은 글자를 다른 뜻으로 쓴 기호**(식의 s 와 실험의 s), **머리의 요약 표가 실험의 다른 줄 이름을 단 것**, **"문서의 예"라고 적었는데 수치는 글이 고친 것**.
- 실험이 결정적 모델이면 출력의 평균 · 분위수를 손으로 다시 계산할 수 있다(19 의 멈춤 1초 · 16 의 두 구간 균등 분포 · 20 의 Amdahl 과 리틀의 법칙). 다시 돌리지 못해도 수는 맞춰 볼 수 있다.
- OTel 명세의 `TraceIdRatioBased` 는 2027-01-01 을 기한으로 적는다. `cs/` 에서 이 샘플러를 적은 글은 17 하나뿐이다(낱말로 찾아 확인). 기한 뒤에 17 을 다시 볼 때 `ProbabilitySampler` 로 바뀌었는지 본다.
- `ico.org.uk` 는 `curl` 로 열리지 않는다(자바스크립트 확인). `sre.google` · `brendangregg.com` · `www.w3.org/TR` · `www.postgresql.org` · `perfdynamics.com` 은 열린다. Prometheus · k6 · OTel 문서는 저장소의 원본 마크다운이 글자 대조에 낫다.

### 다른 영역에 알릴 것 (묶음 04)

- 없다. `TraceIdRatioBased` 를 적은 글을 `cs/` 전체에서 낱말로 찾았고 `reliability/17` 뿐이었다.

## 묶음 05 (21 ~ 25) — 기준 `82632162`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 시작할 때 잰 `check_notes.py --all` 은 873 PASS / 0 FAIL 이다.

### 21-scaling-principles

본 것: `2-summary.md` 293줄 · `1-question.md` 19줄 · `3-answer.md` 96줄.

대조한 출처: perfdynamics.com 의 USL 쪽("The Three Cs: Concurrency, Contention and Coherency" · "by virtue of point-to-point exchange of data between resources" · "NOTE: When β = 0 and γ = 1, eqn. (3) reduces to Amdahl's law" · "hardware and application scalability are two sides of the same coin" · "The objective of using eqn.(3) is NOT to produce a curve that passes through every data point" · N max = √((1 − α)/β) · β = 0 이면 "approaches a ceiling at 1/α") · JEP 444 의 Motivation("The scalability of server applications is governed by Little's Law" · 50ms · 200 → 2000 req/s · 10 → 100 concurrently). 실험은 다시 돌리지 못했다(코어 고정) — 출력의 수를 다시 계산했다: C(N) 열(953 ÷ 472 = 2.02 · 30832 ÷ 472 = 65.32) · λ×W 열(1493 × 44.36ms = 66.2) · 64 ÷ 5,016 = 12.76ms · 1,493 ÷ 4,412 = 0.34 · 글의 적합 식(절편 없는 두 변수 최소제곱)을 작은 스크립트로 옮겨 표의 처리량을 넣으니 α = 0.0271 · β = 0.00073 · N* = 36.4 와 α = −0.0566 · β = 0.00531 · N* = 14.1 이 그대로 나왔다. Erlang C 의 두 값(c = 210 → 7.51ms · c = 220 → 1.09ms)도 다시 계산해 맞았다. Little 1961 의 서지는 열지 않았다(글이 본문을 옮기지 않는다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:235 | 질문정답 | "원인: 경합(α)·일관성 비용(β). 노드끼리 상태를 맞추는 일이 N(N−1)로 는다." → "원인: 일관성 비용(β). 노드끼리 상태를 맞추는 일이 N(N−1)로 는다. USL에서는 경합(α)만 있으면 상대 처리량이 1/α 쪽으로 평평해질 뿐 줄지는 않는다(§3). 줄어드는 모양은 β > 0일 때 나온다." | 정답 9 는 원인을 "β(조율 비용)" 하나로 적는다. 같은 글의 §3 도 "β > 0이면 … 줄어든다"고 적고, 출처도 같다: "A non-zero value of β is associated with measured throughput that goes retrograde" · β = 0 이면 "the scalability curve simply approaches a ceiling at 1/α". β = 0 일 때 C(N) = N ÷ (1 + α(N − 1)) 은 α < 1 인 한 N 에 대해 늘기만 한다 | 고침 |
| `2-summary.md`:158 | 이해 | "coherence N=64 한 행을 빼면 λ×W와 측정 L이 소수 둘째 자리까지 거의 같다." → "… 거의 같다(contention과 coherence의 나머지 행은 차이 0.01 이하, parallel은 가장 큰 N=64에서 63.77 vs 63.93으로 0.16)." | 같은 절의 출력에서 parallel 의 N=64 는 63.77 과 63.93, N=32 는 31.92 와 31.95 다 — "소수 둘째 자리까지"는 parallel 줄에 맞지 않는다. 출력의 스물한 줄을 줄마다 빼 보았다 | 고침 |

- 문장 다듬기: 1줄. :56 "지연이 같다면 처리량을 10배 하려면" → "지연이 같을 때 처리량을 10배로 늘리려면".
- 사실 · 낡음: 고칠 것을 찾지 못했다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1줄 · 구조 제안 0 · 확인하지 못함 0.

### 22-capacity-and-load-testing

본 것: `2-summary.md` 253줄 · `1-question.md` 19줄 · `3-answer.md` 79줄.

대조한 출처: Google SRE 책 22장("if every cluster's breaking point is 5,000 QPS … peak load is 19,000 QPS, then approximately six clusters are needed to run the service at N + 2" · "healthy at 10,000 QPS, but started a cascading failure due to crashes at 11,000 QPS, dropping the load to 9,000 QPS will almost certainly not stop the crashes" · latency cache 와 capacity cache · 콜드 캐시가 되는 세 경우 · "When adding load to a cluster, slowly increase the load" · "Load test components until they break") · 18장(Auxon — "My service must be N + 2 per continent" · "Some services are load tested, while others infer their scaling based upon past performance") · k6 문서 저장소의 `ramping-arrival-rate.md` · `constant-arrival-rate.md`(`preAllocatedVUs` 필수 · `maxVUs` "If unset, same as `preAllocatedVUs`" · "Don't put sleep at the end of an iteration" · 선형으로 올림) · `dropped-iterations.md`("iterations drop if there are no free VUs") · `metrics/reference.md`(`http_req_duration` = sending + waiting + receiving · `http_req_blocked` "waiting for a free TCP connection slot"). 실험은 다시 돌리지 못했다 — 수를 다시 계산했다: 0.57 × 2 + 0.43 × 20 = 9.74ms · 16 ÷ 9.74ms ≈ 1,643/s · (1,800 − 1,629) × 4 = 684 · 200 ÷ 1,559 − 0.1 = 28.3ms · 0.85N ÷ (N − 1) 은 N = 6 에서 102% · N = 7 에서 99% · N = 10 에서 94.4% · 1,630 의 60 ~ 70% 는 978 ~ 1,141.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:205 · `3-answer.md`:73 | 질문정답 | "SRE 22장: 과부하로 서버가 죽기 시작하면, 부하를 장애 직전 수준 아래로 조금 내려서는 회복되지 않는다." 뒤에 "— 10,000 QPS에서 건강하던 서비스가 11,000 QPS에서 무너지기 시작했다면 9,000 QPS로 줄여도 거의 확실히 멈추지 않는다. 건강한 서버가 일부뿐이라, 줄어든 용량으로 그 부하를 받아야 하기 때문이다." 를 더함. 정답 10 에도 "거의 확실히"를 넣음 | 정답 10 의 예(10,000 · 11,000 · 9,000 QPS)와 까닭("건강한 서버가 일부뿐")이 정리 글에 없었다. 원문은 "will almost certainly not stop the crashes" 라 한정어를 살렸다. 까닭: "This is because the service will be handling increased demand with reduced capacity; only a small fraction of servers will usually be healthy enough to handle requests." — <https://sre.google/sre-book/addressing-cascading-failures/> | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 23-deployment-strategies

본 것: `2-summary.md` 282줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: Google SRE 책 1장("roughly 70% of outages are due to changes in a live system" · 세 관행) · SRE Workbook 16장("We define canarying as a partial and time-limited deployment of a change in a service and its evaluation" · "perhaps no more than a dozen" · 20% 오류를 5% 에 내면 "a 1% overall error rate" · "impact on the budget is directly proportional to the amount of traffic exposed to defects" · "canary deployment in time-space" · 두 요청의 예 · "uses twice as many resources" · "Time of day" · "make sure the canary duration at minimum spans the duration of a single work unit") · Fowler "BlueGreenDeployment"(1 March 2010) · Sato "CanaryRelease"(25 June 2014) · 쿠버네티스 문서 저장소의 `deployment.md`(25% · rounding down · rounding up · "This defaults to 600" · "Kubernetes takes no action on a stalled Deployment other than to report a status condition with `reason: ProgressDeadlineExceeded`" · "By default, 10 old ReplicaSets will be kept" · 0 이면 "cannot be undone" · "ready for at least MinReadySeconds") · nginx "Controlling nginx"("Old worker processes close listen sockets and continue to service old clients") · `ngx_http_upstream_module`("weighted round-robin" · weight "by default, 1") · SEC 명령 34-70694(앞 묶음에서 받아 둔 보관본 — ¶15 의 여덟 대 가운데 한 대 · "second technician" · ¶17 의 "4 million executions … in approximately 45 minutes" · "$460 million" · ¶26 · ¶27 의 "uninstalled the new RLP code from the seven servers … This action worsened the problem"). 실험은 다시 돌리지 못했다(nginx · 컨테이너) — 수를 맞춰 보았다: 2p(1 − p) 의 세 값 · 4 ÷ 80 = 5% · 첫 교체에서 마지막 교체까지 33.562 − 27.063 = 6.5초 · 옮겨 둔 집계 줄의 거절 비율(33 ÷ 98 · 84 ÷ 183 · 93 ÷ 227)이 관찰의 34% · 44% · 38% 와 같은 폭 안이다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:39 | 질문정답 | 그림의 카나리 단계 "5% ─(지표 비교)─> 10% → 50% → 100%" → "… 25% → 50% → 100%" | 같은 글의 「쓰이는 자료구조·알고리즘」(`카나리 5% → 25% → 50% → 100%`)과 정답 2 의 그림, 질문 3 의 세 비율(5 · 25 · 50%)이 모두 25% 다. 그림만 10% 였다 | 고침 |
| `2-summary.md`:153 | 질문정답 | §6 첫 줄 끝에 "같은 장은 카나리와 control이 백엔드·네트워크·저장소를 함께 쓰면 카나리의 나쁜 동작이 control까지 나쁘게 만들어 둘이 같이 움직일 수 있다고도 적는다. 그래서 둘의 비교에 더해 SLO 같은 고정 기준도 함께 본다." 를 더함 | 정답 8 의 "백엔드를 공유하면 서로 영향을 줄 수 있으니 SLO 같은 고정 기준도 함께 본다"가 정리 글에 없었다. 원문: "the canary and the control may share backends, frontends, networks, data stores, and other infrastructure" · "bad behavior of the canary deployment can also negatively impact the control … both A and B can change in tandem … It is important to also use absolute measures, such as defined SLOs" — <https://sre.google/workbook/canarying-releases/> | 고침 |
| `2-summary.md`:246 | 질문정답 | 장애 4 의 대처에 "비멱등 요청은 멱등 키를 붙여 재시도한다([13-idempotency])." 를 더함 | 정답 9 의 "비멱등 요청은 멱등 키를 붙여 재시도한다(13)"가 정리 글에 없었다. 정답의 글을 옮긴 것이다 | 고침 |
| `2-summary.md`:126 · :133 | 사실 | 카나리 실행의 합계는 badToken 176 인데 관찰 3 은 "카나리 구간 거절 174건"이고 "철회 뒤에는 0이다" — 나머지 2건이 어느 구간의 것인지 | 카나리 실행의 줄별 출력이 글에 없어(합계만 있다) 맞춰 볼 수 없었다. 실험 기록이라 글자를 그대로 두었다 | 확인하지 못함 |
| `2-summary.md`:118 · :282 (24 :248 · 25 :296 도 같다) | 구조 | 실험 출력의 "전체는 scratchpad `e23/out-rolling.txt`" 와 실험 목록의 "코드 scratchpad `rel/23/…`" — 읽는 사람이 갈 수 없는 자리를 가리킨다. 가리킴을 떼거나 `practice/` 로 옮길지 | 저장소에 그 파일이 없다. 실험 목록의 꼴에 걸린 것이고 세 주제에 같은 꼴이라 고치지 않았다 | 제안 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다. 쿠버네티스 Deployment 문서의 기본값과 따옴표로 옮긴 문장은 오늘의 문서와 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 3 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 1.

### 24-feature-flag-lifecycle

본 것: `2-summary.md` 248줄 · `1-question.md` 19줄 · `3-answer.md` 85줄.

대조한 출처: Hodgson "Feature Toggles (aka Feature Flags)"("should generally not stick around much longer than a week or two, although product-centric toggles may need to remain in place for a longer period" · "typically very static" · "a lifetime of hours or weeks" · "a small number of long-lived 'Kill Switches'" · Recommendations panel · "a manually-managed Circuit Breaker" · 제거 작업을 백로그에 · "expiration dates" · "time bombs" · 플래그 수의 상한 · 테스트할 세 설정 · 개정 목록의 "08 February 2016: final part" · "09 October 2017") · OpenFeature 명세 저장소의 `01-flag-evaluation.md`(Requirement 1.4.8 MUST · 1.4.9 SHOULD · 1.4.10 "MUST NOT throw exceptions … must always return the `default value` in the event of abnormal execution" — 번호가 오늘도 같다) · LaunchDarkly Java SDK `EvaluatorBucketing.java`(`DigestUtils.sha1Hex(prefix + "." + idHash).substring(0, 15)` · `prefix = flagOrSegmentKey + "." + salt` · `0xFFFFFFFFFFFFFFFL` 로 나눔) · SEC 명령 34-70694(¶13 의 "repurposed a flag" · "remained present and callable" · ¶14 의 2003 · 2005 · ¶19 의 "Power Peg disabled" · 97통 · "did not design these types of messages to be system alerts"). 실험은 원래 코드가 저장소에 없어 다시 돌리지 못했다 — 수를 다시 계산했다: 1 − (0.8¹⁰ + 0.2¹⁰) = 89.26% · 10,000 × 0.2 × 0.2 = 400 · 2,018 의 절반쯤인 1,054 · 2³⁰.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:163 | 사실 | 평가기 예의 `} catch (RuntimeException e) {` → `} catch (Exception e) {                                 // bucket(...)이 checked 예외를 선언하므로 Exception으로 받는다` | 예가 부르는 `bucket(...)` 은 「동작·원리」 4 에서 `throws Exception` 으로 선언돼 있다. 글의 두 조각을 이어 JDK 21 로 컴파일하니 앞의 꼴은 "unreported exception Exception; must be caught or declared to be thrown" 으로 실패하고 뒤의 꼴은 컴파일되고 돈다. 주석의 "오류여도 예외를 던지지 않고 기본값을 돌려준다"와도 뒤의 꼴이 맞는다 | 고침 |
| `2-summary.md`:110 | 질문정답 | 관찰 5 끝에 "근거는 대부분의 플래그가 서로 상호작용하지 않고, 한 릴리스에서 설정이 바뀌는 플래그가 대개 하나를 넘지 않는다는 것이다. 그리고 이 권고는 "꺼짐 = 기존 동작, 켜짐 = 새 동작" 관례(§3)를 지킬 때에만 뜻이 있다고 적는다 — 그래야 "전부 켬"이 앞으로 올 상태를 뜻한다." 를 더함 | 질문 9 의 "그 권고가 성립하려면 어떤 관례가 필요하나"의 답(정답 9 의 "전제 관례")과 "대부분의 플래그는 서로 상호작용하지 않고 …"가 정리 글에 없었다 — 관례는 §3 에 있지만 테스트 권고와 이어져 있지 않았다. 원문: "Most feature flags will not interact with each other, and most releases will not involve a change to the configuration of more than one feature flag." · "Note that this advice only makes sense if you stick to a convention of toggle semantics where existing or legacy behavior is enabled when a feature is Off and new or future behavior is enabled when a feature is On." — <https://martinfowler.com/articles/feature-toggles.html> | 고침 |
| `2-summary.md`:74 | 이해 | "(아래 넷째 줄)" → "(이 절의 넷째 줄)" | 이 문장은 절의 둘째 줄이고 가리키는 것은 절의 넷째 줄(로컬에 받아 둔 설정으로 평가)이다. "아래 넷째"는 네 줄 아래로 읽혀 절 밖을 가리킨다 | 고침 |

- 문장 다듬기: 0줄.
- 낡음: 고칠 것을 찾지 못했다. OpenFeature 의 요구 번호와 LaunchDarkly 소스의 식은 오늘도 글과 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 25-high-availability-topology

본 것: `2-summary.md` 296줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

대조한 출처: GitHub "October 21 post-incident analysis"(Jason Warner · October 30, 2018 · 22:52 UTC · "restored in 43 seconds" · "24 hours and 11 minutes" · Raft · "The US West Coast data center and US East Coast public cloud Orchestrator nodes were able to establish a quorum" · "one of our busiest clusters had 954 writes in the affected window" · "Orchestrator's actions behaved as configured, despite our application tier being unable to support this topology change") · 쿠버네티스 문서 "Liveness, Readiness, and Startup Probes"(v1.38 — `periodSeconds` "Default to 10 seconds" · `timeoutSeconds` "Defaults to 1 second" · `successThreshold` "Defaults to 1. Must be 1 for liveness and startup Probes" · `failureThreshold` 3) · AWS EC2 사용자 안내서("Availability Zones are multiple, isolated locations within each Region") · AWS 백서의 그림 6(그림을 받아 보았다 — Hours · 10s of minutes · Minutes · Real-time)과 "Detection" 쪽("Deep health checks … Use caution with this approach so that you do not trigger false alarms because failing over when there is no need to can in itself introduce availability risks") · 같은 영역 01 의 실험 수(99.9903% · 99.8856% · 99.8953%). 실험은 다시 돌리지 못했다(컨테이너) — 출력의 시각으로 다시 계산했다: 22.637 − 21.910 = 0.73초 · 23.639 − 21.910 = 1.73초 · 25.139 − 21.910 = 3.23초 · 임계값마다의 전이(연속 실패의 수 · 성공 두 번 뒤의 복귀)가 코드의 상태 기계와 맞는다 · 프로브 기본값의 20 ~ 30초(+1초).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:151 · `3-answer.md`:67 | 사실 | "서부에 이미 30분 넘는 쓰기가 쌓이자"(정답 7 도 같은 수)를 "40분 가까이"로 고쳤다가 처음 글로 되돌림 | 같은 원문이 두 수를 다 쓴다. 조사 시점의 서술은 "for nearly 40 minutes" 이고, 되돌리지 않기로 한 까닭을 적은 문장은 "the 30+ minutes of data written to the US West Coast data center prevented us from considering options other than failing-forward" 다. 글의 문장은 뒤의 것을 옮긴 것이라 틀리지 않았다 — <https://github.blog/news-insights/company-news/oct21-post-incident-analysis/> | 되돌림(고칠 것 없음) |
| `2-summary.md`:294 | 사실 | AWS 백서의 근거 줄에서 "Detection" 을 선택지 쪽의 절처럼 적은 것 → 그림 6 은 선택지 쪽의 주소로, "Detection" 은 같은 백서의 따로의 쪽 주소로 나눠 적음 | 깊은 헬스체크와 불필요한 페일오버의 문장은 `detection.html` 쪽에 있다. 글이 단 주소(선택지 쪽)에는 그 절이 없다 — <https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/detection.html> | 고침 |
| `2-summary.md`:267 | 질문정답 | 장애 5 의 원인에 "승격 직후 클라이언트가 한꺼번에 다시 붙는 커넥션 재수립 폭주." 를, 대처에 "재연결에는 지터·백오프를 둔다([06-retry-backoff-jitter])." 를 더함 | 정답 10 의 원인 "커넥션 재수립 폭주"와 고칠 것 "재연결에 지터·백오프(06)"가 장애 5 에 없었다(장애 1 의 "보이는 형태"에만 낱말이 있었다). 정답의 글을 옮긴 것이다 | 고침 |
| `2-summary.md`:185 | 이해 | "짝수 대수는 1:1 분할에서 아무도 과반이 못 된다" → "짝수 대수는 반반으로 갈리면(예: 4대가 2:2) 어느 쪽도 과반이 못 된다" | "1:1"은 한 대씩 갈린 것으로 읽힌다(두 대일 때만 맞다). 뜻은 반반으로 갈린 경우다 | 고침 |

- 문장 다듬기: 0줄.
- 낡음: 고칠 것을 찾지 못했다. 프로브의 기본값은 v1.38 문서에서도 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 05 의 합

- 읽은 줄: 1,903줄(다섯 주제 × 세 파일).
- 고친 것: 사실 2 · 질문정답 7 · 낡음 0 · 이해 3 · 문장 1줄. 제안 1 · 확인하지 못함 1. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다. 정답의 글은 22 의 한 줄("거의 확실히")만 고쳤고 나머지는 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과(처음 한 번은 하나가 실패했고, 글을 바꾸지 않은 채 다시 돌린 네 번은 모두 통과했다 — 이 묶음이 고친 파일과 무관한 테스트다) · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 10 · 10 · 10 · 10)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 05 뒤)

- 이 묶음에서도 틀린 수치는 찾지 못했다. 한 원문이 같은 일을 두 수로 적기도 한다(GitHub 사고의 "nearly 40 minutes" 와 "30+ minutes") — 수가 다르게 보이면 원문 전체에서 글의 수를 먼저 찾아본다. 가장 많이 나온 꼴은 여전히 **정답에만 있고 정리 글에 없는 답**(다섯 주제에서 일곱 곳)이다. 특히 장애 진단 질문의 정답이 "대처"에 한 줄을 더 얹는 일이 잦다(멱등 키 · 지터 · SRE 책의 예) — 정답의 마지막 불릿을 정리 글의 그 장애 절에서 찾아 본다.
- **글의 코드 조각 둘을 이어 컴파일해 본다**: 24 의 평가기는 다른 절의 `bucket(...)`(checked 예외 선언)을 부르는데 `RuntimeException` 만 잡아 컴파일되지 않았다. 이 PC 에는 SDKMAN 아래에 JDK 17 · 21 · 25 가 있다(`PATH` 에는 JDK 8 의 `java` 뿐이고 `javac` 는 없다) — 컨테이너 없이 되는 Java 조각은 컴파일하고 돌릴 수 있다.
- 새로 덧붙이는 문장에 "절대" · "항상" · "반드시"를 쓰면 검사기의 WARN 이 하나 는다 — 끝낸 뒤 WARN 수도 시작할 때와 맞춰 본다.
- 그림 속의 수(AWS 백서의 그림 6)는 그림 파일을 받아 눈으로 읽으면 확인된다. `docs.aws.amazon.com` · `martinfowler.com` · `nginx.org` · `openjdk.org` · `kubernetes.io` 는 `curl` 로 열린다. 쿠버네티스의 프로브 개념 쪽은 문서 저장소의 그 경로에 마크다운이 없어(404) 사이트의 HTML 로 읽었다.
- 23 · 24 · 25 의 실험 목록은 저장소에 없는 자리(scratchpad)를 가리킨다 — 원래 코드가 없어 난수 실험의 수는 다시 낼 수 없다.

### 다른 영역에 알릴 것 (묶음 05)

- 없음. (`cs/database/57-db-incidents/3-answer.md` :76 의 "30분 넘게"는 원문의 "30+ minutes of data" 와 맞는다 — 고치지 않는다.)

## 묶음 06 (26 ~ 30) — 기준 `1b581e5a`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 시작할 때 잰 `check_notes.py --all` 은 873 PASS / 0 FAIL · WARN 290 이다.

### 26-incident-response-and-postmortem

본 것: `2-summary.md` 304줄 · `1-question.md` 19줄 · `3-answer.md` 73줄.

대조한 출처: Google SRE 책 14장("Prioritize. Stop the bleeding, restore service, and preserve the evidence for root-causing." · 세 위험 Sharp Focus on the Technical Problem · Poor Communication · Freelancing · "The operations team should be the only group modifying the system during an incident" · Planning 의 "filing bugs, ordering dinner, arranging handoffs, and tracking how the system has diverged from the norm" · "The incident commander's most important responsibility is to keep a living incident document" · "Google Docs SRE use Google Sites" · "You're now the incident commander, okay?" · 선언 기준 셋 · "It is better to declare an incident early …") · 15장(포스트모템의 정의 · 작성 기준 다섯 · "You can't "fix" people, but you can fix systems and processes" · "swept under the rug" · "An unreviewed postmortem might as well never have existed" · Wheel of Misfortune · 4분 장애와 즉시 롤백) · 부록 C(Command Hierarchy · Exit Criteria 의 "SLOs for 30+ minutes" · "most recent first: times are in UTC") · SRE Workbook 9장("ICS was established in 1968 by firefighters as a way to manage wildfires" · 3Cs · IC · CL · OL · "the person who declares the incident typically steps into the IC role" · "Google always aims to first stop the impact of an incident, and then find the root cause" · GKE 사례의 7 a.m. · 9:56 · 10:59 · 11:59 · 12:11 · "6 hours and 40 minutes" · "would have been mitigated by 10 a.m." · "you only need to know the location of the root cause" · "blunt instruments and may cause other disruptions" · "Declare incidents early and often" · Google Home 사례 · "Browsing postmortems is a great way to discover mitigations") · Workbook 10장(Missing context · Key details omitted · "mostly mitigative" · "trying to change human behavior is less reliable" · "equal priority" · "Improve" · "Make better" · "Only one action item was assigned a tracking bug" · Missing ownership · Ben Treynor Sloss 의 P[01] 문장 · "Three years after this outage … dramatically reduced the blast radius and rate") · PagerDuty Incident Response 문서의 세 쪽("treat it as the higher one … review during a postmortem" · "Gather forensic data (heap dumps, etc), and consider doing a rolling restart" · "within 3 calendar days for a SEV-1 and 5 business days for a SEV-2" · Draft · In Review · Reviewed · Closed). 실험은 다시 돌리지 못했다(컨테이너) — 출력의 시각으로 다시 계산했다: 1370 − 1008 = 362 · 1871 − 1008 = 863 · 1871 − 1370 = 501 · 1248 − 1000 = 248 · 5251 − 1000 = 4251 · 5251 − 1248 = 4003 · 실패 수의 비(5 대 25)와 완화까지의 시간의 비(863 대 4251)가 같은 폭이다 · 1초 창에 19건이면 실패 1건이 5.3%(20건이면 5.0% 라 넘지 않는다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:137 | 이해 | "탐지 규칙도 TTM의 일부다." → "탐지 규칙도 피해 구간(TTD + TTM)의 길이를 정한다." | 같은 글의 시간축 그림(§1)과 :134 가 TTM 을 "탐지 → 완화"로 정한다. 탐지 규칙이 흔드는 것은 그 앞의 TTD 다(이 관찰이 말하는 것도 TTD 의 46 ~ 378ms). 그림의 "사용자가 피해를 보는 구간"이 TTD + TTM 이다 | 고침 |
| `2-summary.md`:288 | 이해 | "— "사용자 가시 저하"의 베이스라인" → "— "사용자 가시 저하"를 가르는 기준(SLO)" | SLO 는 비교해 볼 앞선 측정값(베이스라인)이 아니라 저하를 판정하는 기준이다. 낱말 바꾸기(기준선 → 베이스라인)가 뜻이 다른 자리에 남긴 것으로 보인다 | 고침 |
| `2-summary.md`:64 | 질문정답 | "무딘 도구라 다른 방해를 낳을 수 있다" → "무딘 도구라 정밀한 수정보다 영향이 넓을 수 있고, 다른 방해를 낳을 수 있다" | 정답 4 의 대가 "정밀한 수정보다 영향이 넓다"가 정리 글에 없었다. 원문도 "may" 로 적는다: "generic mitigations are blunt instruments and may cause other disruptions to the service. However, while they may have broader impact than a precise solution, …" — <https://sre.google/workbook/incident-response/> | 고침 |
| `2-summary.md`:170 | 질문정답 | "… (UTC·출처)를 적는다." → "… (UTC·출처)를 적고, 몇 초 차이의 순서는 단정하지 않는다." | 정답 10 의 "몇 초 차이의 순서는 단정하지 않는다"가 정리 글에 없었다. 정답의 글을 옮긴 것이다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다. PagerDuty 문서의 기한과 상태값은 오늘의 문서와 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 2 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 27-failure-point-checklist

본 것: `2-summary.md` 228줄(고치기 전 225줄) · `1-question.md` 19줄 · `3-answer.md` 68줄.

대조한 출처: Google SRE 책 27장("Checklists are used to reduce failure and ensure consistency and completeness … aviation preflight checklists and surgical checklists" · Question / Action item 의 예 · "adding new questions to Google's launch checklist required approval from a vice president" · "Every question's importance must be substantiated, ideally by a previous launch disaster" · "Once or twice a year a team member reviews the entire checklist" · "Implement rate limiting using system X." · "engineers are likely to sidestep processes that they consider too burdensome") · 부록 E("circa 2005, slightly abridged" · "What happens when: Machine dies, rack fails …" · "Load balancing, rate-limiting, timeout, retry and error handling behavior") · Kafka 4.1 설정 문서의 네 쪽(`acks` Default all · `enable.idempotence` Default true 와 "If conflicting configurations are set and idempotence is not explicitly enabled, idempotence is disabled" · `min.insync.replicas` Default 1 · `unclean.leader.election.enable` Default false · `retention.ms` Default 604800000 (7 days) 와 "This represents an SLA on how soon consumers must read their data" · `enable.auto.commit` Default true) · Kafka 4.1 브랜치의 `KafkaConsumer.java` Javadoc("Using automatic offset commits can also give you "at-least-once" delivery, but the requirement is that you must consume all data returned from each call to poll(Duration) before any subsequent calls, or before closing the consumer. … committed offset to get ahead of the consumed position, which results in missing records") · 같은 브랜치의 `docs/design/design.md`("if a topic is configured with only two replicas and one fails …, then writes that specify acks=all will succeed. However, these writes could be lost if the remaining replica also fails" · unclean 선출 금지 · 최소 ISR) · 같은 영역 04 의 카탈로그 번호(F-03 · F-09 · F-10 · F-11 · F-12 · F-16 · F-19 · F-20 · F-21 · F-25 의 이름이 표 · 정답 3 과 같다). 실험은 원래 코드가 저장소에 없어 다시 돌리지 못했다 — 출력의 수를 맞춰 보았다: 10000 − 9913 = 87 · 10089 − 10000 = 89 · 단계마다 1% 면 1만 건에서 100건 안팎.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:58 ~ 59(새 줄) | 질문정답 | 5칸 그림 아래에 "그림에 다 적지 못한 장치(원본 5칸 표): 칸 2의 멱등 프로듀서, 칸 3의 unclean 선출 금지와 "보존 기간 vs 소비자 최대 지연", 칸 4의 DLQ(…)" 와 "보존 기간을 묻는 까닭: Kafka 설정 문서는 `retention.ms`를 소비자가 데이터를 얼마나 빨리 읽어야 하는지의 SLA라고 적는다. 소비자가 그보다 오래 밀리면 읽기 전에 메시지가 지워질 수 있다." 를 더함 | 정답 7 의 "보존 기간 vs 소비자 최대 지연"과 정답 10 의 "DLQ"가 정리 글에 없었다(그림에는 칸마다 장치 하나씩만 있다). 원본 `engineering/failure-point-checklist` 의 5칸 표에 같은 장치가 있다(칸 4 는 DLT 라고 적는다 — Spring Kafka 의 낱말이다. Kafka 4.1 의 Connect 설정 문서는 "dead letter queue (DLQ)" 라 적으므로 "Kafka 에서는 DLT" 라고 하지 않는다). 보존 기간의 까닭은 Kafka 4.1 Topic Configs 의 `retention.ms`: "This represents an SLA on how soon consumers must read their data." — <https://kafka.apache.org/41/configuration/topic-configs/> | 고침 |
| `2-summary.md`:116 | 이해 | "이것이 ⚠ 칸("점검 없이 출시 → 알려진 실패 모드 재발")과 이어지는 고리다." → "이것이 장애 시나리오 1(⚠ "점검 없이 출시 → …")과 이어지는 고리다." | 이 글에서 "칸"은 메시지 파이프라인의 다섯 칸을 뜻한다. 따옴표 안의 글은 「장애 시나리오와 대처」 1 의 제목이다 | 고침 |
| `2-summary.md`:104 | 사실 | 본 실행의 아웃박스 중복은 89 인데 "seed 1~5로 다시 돌리면 … 아웃박스 중복 90~107" — 본 실행의 seed 가 1 ~ 5 밖이면 어긋나지 않는다 | 원래 코드(`Pipeline.java`)가 저장소에 없어 본 실행의 seed 를 볼 수 없었다. 실험 기록이라 글자를 그대로 두었다 | 확인하지 못함 |
| `2-summary.md`:73 · :228 (28 :47 · :229 도 같다) | 구조 | 코드와 실험 목록의 "scratchpad/rel/01/e27/Pipeline.java" · "scratchpad `rel/06/e28/Bh.java`" — 읽는 사람이 갈 수 없는 자리를 가리킨다(묶음 05 의 23 · 24 · 25 와 같은 꼴) | 저장소에 그 파일이 없다. 실험 목록의 꼴에 걸린 것이라 고치지 않았다 | 제안 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다. Kafka 는 글이 4.1 로 판을 박아 적었고, 4.1 문서의 기본값이 글과 같다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 1.

### 28-bulkhead

본 것: `2-summary.md` 231줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

대조한 출처: Resilience4j 저장소의 v2.4.0 소스(오늘도 가장 새 태그다) — `BulkheadConfig.java`(`DEFAULT_MAX_CONCURRENT_CALLS = 25` · `DEFAULT_MAX_WAIT_DURATION = Duration.ofSeconds(0)` · fair call handling true) · `ThreadPoolBulkheadConfig.java`(`DEFAULT_QUEUE_CAPACITY = 100` · `Duration.ofMillis(20)` · 코어 = `availableProcessors() > 1 ? availableProcessors() − 1 : 1` · 최대 = `availableProcessors()`) · `SemaphoreBulkhead.java`(`semaphore.tryAcquire(timeout, TimeUnit.MILLISECONDS)`) · `CircuitBreakerConfig.java`(`DEFAULT_RECORD_EXCEPTION_PREDICATE = throwable -> true` · slow call 100% · 60초) · `BulkheadMetricNames.java`(`resilience4j.bulkhead.available.concurrent.calls` · `.max.allowed.concurrent.calls`) · Resilience4j Bulkhead 문서("a SemaphoreBulkhead which uses Semaphores" · "a FixedThreadPoolBulkhead which uses a bounded queue and a fixed thread pool" · "unlike Hystrix, does not provide "shadow" thread pool option. It is up to the client to ensure correct thread pool sizing" · 기본값 표) · Hystrix 위키 "How it Works"("the caller may "walk away" from a dependency call that is taking too long" · "queueing, scheduling, and context switching" · "there's no way to force the latent thread to stop work - the best Hystrix can do on the JVM is to throw it an InterruptedException" · "Most Java HTTP client libraries do not interpret InterruptedExceptions. So make sure to correctly configure connection and read/write timeouts") · Hystrix README("no longer in active development, and is currently in maintenance mode") · Apache HttpClient 5.6 `RequestConfig.Builder`(`setConnectionRequestTimeout` "Default: 3 minutes." · `setConnectTimeout` 은 `ConnectionConfig.Builder` 쪽으로 옮겨져 Deprecated) · Envoy `circuit_breaker.proto` 문서(앞 묶음에서 받아 둔 것 — 세 상한 모두 "If not specified, the default is 1024"). 실험은 다시 돌리지 못했다(컨테이너 · 2.4.0 라이브러리) — 수를 맞춰 보았다: 추천 100건 × 1초 ÷ 스레드 20 = 5초(전체 5138ms) · 대기 2초에서 성공 52건 × 1초 ÷ 4칸 = 13초(전체 13017ms) · 4 + 96 = 100 · 14 + 86 = 100 · 50건/초 × 0.2초 = 10칸.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:123 | 질문정답 | "… 받은 예외를 모두 실패로 센다. 그래서 `ignoreExceptions(…)`로 빼거나" 사이에 "이 예외까지 세면 우리 쪽 칸이 찼을 뿐인데 하류 장애로 오인해, 거절이 쌓여 실패율이 임계를 넘을 때 멀쩡한 하류의 회로를 연다." 를 더함 | 질문 8("실패로 세면 어떤 일이 생기나")의 답 "멀쩡한 하류의 회로를 연다"가 정리 글에 없었다 — 빼라는 대처만 있었다. 정답의 글에 여는 조건을 붙여 옮겼다 — 거절 몇 건으로 바로 열리지는 않는다(`CircuitBreakerConfig.java` 의 기본값: 실패율 임계 50% · 최소 호출 100) | 고침 |
| `2-summary.md`:16 | 이해 | "*벌크헤드(bulkhead)*: 배의 칸막이벽." → "… 배의 칸막이벽(격벽 — 아래 그림과 실험 출력의 "격벽"이 이것이다)." | 그림 · 코드 주석 · 실험 출력은 "격벽"이라 적고 본문은 "벌크헤드"라 적는데, 둘이 같은 것이라는 풀이가 없었다. 실험 출력의 글자는 바꿀 수 없어 풀이를 더했다 | 고침 |
| `2-summary.md`:90 | 이해 | 관찰 3 끝에 "출력에서 `3)` 줄 바로 위의 괄호 줄이 이 변형의 것이다." 를 더함 | 출력에서 "(호출자 200ms 포기 14건, …)" 줄이 `2)` 줄과 `3)` 줄 사이에 있어 변형 2 의 것으로 읽힌다. 포기 14건 · 전용 풀 · 큐 10 은 변형 3 의 조건이다(정답 5 도 그 줄을 `3)` 줄과 묶어 옮긴다) | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 고칠 것을 찾지 못했다. Resilience4j 의 가장 새 태그가 2.4.0 이라 기본값은 지금도 같다. 『Release It!』 본문은 글이 스스로 `[?]` 로 표시해 두었다.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 0(27 의 제안에 함께 적었다) · 확인하지 못함 0.

### 29-cache-stampede

본 것: `2-summary.md` 286줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

대조한 출처: Vattani · Chierichetti · Lowenstein 의 논문 PDF("Proceedings of the VLDB Endowment, Vol. 8, No. 8" · Figure 3 의 `function XFetch(key, ttl; β = 1)` 과 `if !value or Time() − ∆β log(rand()) ≥ expiry` · "The parameter β defaults to 1" · 5절 IMPLEMENTATION NOTES 의 "this time ∆ can be recorded upon recomputation of the item and stored as part of the cache value. The scaled gap −∆β log(rand()) corresponds to sampling from D = Exp(1/β) and scaling by a factor ∆") · Nishtala 외의 논문 PDF 3.2.1절("The lease is a 64-bit token" · "return a token only once every 10 seconds per key" · "a special notification telling the client to wait a short amount of time. Typically, the client with the lease will have successfully set the data within a few milliseconds" · 17K/s · 1.3K/s) · Caffeine 위키 "Refresh"("The old value (if any) is still returned while the key is being refreshed" · "a refresh will only be actually initiated when the entry is queried" · "If an entry isn't queried after it comes eligible for refreshing, it is allowed to expire" · "the old value is kept and the exception is logged … and swallowed") · "Population"("or null if not computable") · Redis 문서 "Distributed Locks with Redis"("the mutual exclusion guarantee, which is only limited to a given window of time from the moment the lock is acquired" · 소유자를 확인하는 해제 스크립트). 실험은 원래 코드가 저장소에 없어 다시 돌리지 못했다 — 수를 맞춰 보았다: 1/ms × 100ms = 100(동시 최대 101) · 154 ÷ 3 ≈ 51 · 2000/s × 0.05s = 100 · 2000/s × 0.2s = 400 · 키마다 읽기가 평균 200ms 에 한 번이면 첫 100ms 구간에 1000 × (1 − e^−0.5) ≈ 393(출력 398) · p99(3500건의 위에서 35번째)가 기다림 100 · 99 · … 가 세 번 되풀이되는 분포에서 89ms 안팎.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:100 | 질문정답 | 부정 캐시의 풀이 끝에 "데이터를 만들 때 그 키의 부정 캐시 항목을 지우는 방법도 있다." 를 더함 | 정답 9 의 "짧게 두거나 생성 시 부정 캐시 항목을 지운다"의 뒤쪽이 정리 글에 없었다. 정답의 글을 옮긴 것이다 | 고침 |

- 문장 다듬기: 1줄. :175 "줄 옛 값이 남아 있는 동안은" → "돌려줄 옛 값이 남아 있는 동안은".
- 사실 · 낡음: 고칠 것을 찾지 못했다. Redis 분산 락 문서의 주소는 오늘도 그대로 열린다(해제에 쓸 수 있는 `DELEX` 명령이 문서에 더해졌으나 글이 옮긴 문장과는 상관없다).
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1줄 · 구조 제안 0 · 확인하지 못함 0.

### 30-scheduler-and-cron-ha

본 것: `2-summary.md` 278줄 · `1-question.md` 18줄 · `3-answer.md` 66줄.

대조한 출처: 쿠버네티스 문서 "CronJob"(사이트의 오늘 글과 문서 저장소의 `cron-jobs.md` — "A CronJob creates a Job object approximately once per execution time of its schedule" · "the Jobs that you define should be idempotent" · "Starting with Kubernetes v1.32, CronJobs apply an annotation batch.kubernetes.io/cronjob-scheduled-timestamp" · Allow (default) · Forbid · Replace · "concurrency policy only applies to the Jobs created by the same CronJob" · "less than 10 seconds, the CronJob may not be scheduled … checks things every 10 seconds" · `CRON_TZ` · `TZ` 는 "validation error") · 쿠버네티스 v1.34.0 과 master 의 `pkg/controller/cronjob/utils.go`(`nextScheduleTime` 이 `manyMissed` 일 때 `TooManyMissedTimes` 경고와 로그만 남기고 `mostRecentTime` 을 돌려준다) · ShedLock README("executed at most once at the same time" · "execution on other nodes does not wait, it is simply skipped" · "ShedLock is not a distributed scheduler" · "assumes that clocks on the nodes are synchronized" · "You have to set lockAtMostFor to a value which is much longer than normal execution time … more than one process will effectively hold the lock" · lockAtLeastFor 의 "really short tasks and clock difference between the nodes" — 가장 새 태그는 7.13.0 이고 글이 옮긴 문장은 그대로다) · Spring Batch 문서 "Advanced Meta-Data Usage"(6.1.1 — "You have to tell it manually that you know that the execution either failed or should be considered aborted (change its status to FAILED or ABANDONED)" · "Recovering a job" 절의 `jobOperator.recover(jobExecution)`) · Netty 4.1 `HashedWheelTimer` Javadoc("the default tick duration is 100 milliseconds" · "The default number of ticks per wheel … is 512" · Varghese 와 Lauck 의 논문 · "approximated I/O timeout scheduling") · PostgreSQL 17 문서 9.9.2(`date_trunc(field, source [, time_zone ])` · "By default, truncation is done with respect to the current TimeZone setting"). 실험은 다시 돌리지 못했다(PostgreSQL 컨테이너) — 출력을 시간표로 따라가 보았다: 끝나자마자 풀면 A 가 50ms 에 풀고 B 가 150ms 에 다시 잡아 회차마다 둘(12회) · 최소 보유 400ms 면 B 의 150ms 가 막혀 6회 · lease 400ms 에서 A 의 2번 회차(500 ~ 1200ms)가 도는 동안 900ms 에 락이 만료되고 B 가 1150ms 에 잡아 1150 ~ 1200ms 가 겹친다(동시 최대 2) · 놓친 4 ~ 9 에서 정책마다 6 · 1 · 2개 · 타이머 휠의 (3 + 12) mod 8 = 7 · 12 div 8 = 1.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:68 · :74 · :241 · :272 · `3-answer.md`:42 | 낡음 | "문서: … 놓친 회차가 100개를 넘으면 Job을 시작하지 않고 오류를 남긴다 … 단 v1.34.0 컨트롤러 소스는 경고만 남기고 가장 최근 회차를 그대로 돌려준다" → "문서: … 100개를 넘으면 `TooManyMissedTimes` 경고 이벤트를 남기고, 가장 최근에 놓친 회차 하나는 그래도 시작한다. 그보다 앞서 놓친 회차들은 시작하지 않는다 … v1.34.0 컨트롤러 소스도 같다 … 2026-10-31에 고쳐지기 전의 문서는 "Job을 시작하지 않고 오류를 남긴다"고 적었다". 장애 4 의 "문서는 Job을 시작하지 않는다고 적지만, v1.34.0 소스는 …" 와 정답 6 의 괄호도 같은 뜻으로 고침. 표 머리의 열람 날짜에 "2026-12-23 다시 확인"을 더하고 근거 줄의 요약도 맞춤 | 글이 문서를 본 날(2026-10-01) 뒤에 문서가 고쳐졌다 — 문서 저장소의 2026-10-31 커밋 "docs: fix CronJob missed-schedule and unsuspend wording". 오늘의 문서: "If there are more than 100 missed schedules, it records a `TooManyMissedTimes` Warning Event with the message below, and still starts a Job for the most recent missed schedule. Jobs for the earlier missed schedules are never started, however many there are." · 예의 끝도 "it records the warning above and starts one Job, for the most recent schedule" — <https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/>. 소스(v1.34.0 · master)는 글이 적은 대로다 | 고침 |
| `2-summary.md`:92 | 낡음 · 사실 | "(Spring Batch도 JVM이 갑자기 죽은 실행은 사람이 FAILED·ABANDONED로 바꿔 줘야 재시작할 수 있다고 적는다 — [31])" → "(… 사람이 상태를 FAILED(재시작)나 ABANDONED(포기 — 재시작할 수 없다)로 바꿔 줘야 한다고 적는다. 6.x 문서는 그런 실행을 재시작할 수 있게 만드는 `JobOperator.recover(…)`도 함께 적는다 — [31])" | ABANDONED 로 바꾸면 재시작할 수 없다: "A job execution whose status is ABANDONED cannot be restarted by the framework." 손으로 상태를 바꾸라는 문장은 그대로 있고, 그 앞에 "Recovering a job" 절이 있다: "the job execution will stay in a `STARTED` state which is not restartable. In this case, it is possible to recover such a job execution with the JobOperator API: … jobOperator.recover(jobExecution); jobOperator.restart(jobExecution);" — <https://docs.spring.io/spring-batch/reference/job/advanced-meta-data.html>. `JobOperator.java` 의 Javadoc 도 `recover` 가 실행을 FAILED 로 표시해 재시작할 수 있게 한다고 적는다(`@since 6.0`) | 고침 |
| `2-summary.md`:43 | 질문정답 | ① 의 풀이 끝에 "리더가 바뀌는 사이에 걸린 회차는 아무도 돌리지 않을 수 있어 보정(4절)도 필요하다." 를 더함 | 정답 2 의 표가 리더 방식의 빈틈으로 "리더가 둘이 되는 순간"과 "리더 교체 사이의 회차" 둘을 적는데, 정리 글에는 앞의 것만 있었다 | 고침 |

- 문장 다듬기: 0줄.
- 사실: 위 :92 의 ABANDONED 하나.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 1(낡음과 같은 줄) · 질문정답 1 · 낡음 2 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 06 의 합

- 읽은 줄: 1,795줄(다섯 주제 × 세 파일).
- 고친 것: 사실 1(30 의 낡음 하나와 같은 줄) · 질문정답 6 · 낡음 2 · 이해 5 · 문장 1줄. 제안 1 · 확인하지 못함 1. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다. 정답의 글은 30 의 한 줄(정답 6 의 괄호)만 고쳤고 나머지는 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과(처음 몇 번은 `test_실제_요청_연결이_안_되면_열_번_뒤_실패한다` 가 실패했고, 글을 바꾸지 않은 채 다시 돌린 네 번은 모두 통과했다 — "아무도 듣지 않는 포트"를 고르는 테스트라 같은 PC 에서 나란히 도는 다른 작업 트리의 테스트와 포트가 겹칠 때 실패한다. 이 묶음이 고친 파일과 무관하다) · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 10 · 10 · 10 · 9)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 06 뒤)

- **31 에 30 과 같은 낡은 문장이 있다**: `31-batch-job-restart-and-checkpoint` 의 `2-summary.md` :278 ~ 279 · `3-answer.md` :68("문서는 놓친 회차가 100번을 넘으면 시작하지 않는다고 적는다 … 단, 소스는 다르다") — 쿠버네티스 CronJob 문서가 2026-10-31 에 고쳐져 지금은 문서와 소스가 같다(경고 이벤트를 남기고 가장 최근 회차 하나를 시작한다). 받아 둔 오늘의 문서와 v1.34.0 · master 소스를 그대로 쓰면 된다. 31 은 Spring Batch 6 문서의 "Recovering a job"(`JobOperator.recover`)도 함께 본다.
- **글이 "문서는 A 라 적지만 소스는 B 다"라고 적은 곳은 문서부터 다시 연다** — 문서가 소스에 맞춰 고쳐졌을 수 있다. 문서 저장소의 그 파일 커밋 목록(`gh api 'repos/…/commits?path=…'`)을 보면 언제 고쳐졌는지 나온다.
- 이 묶음에서도 틀린 수치는 찾지 못했다. 가장 많은 꼴은 여전히 **정답에만 있고 정리 글에 없는 답**(여섯 곳)이고, 원본 글(`engineering/…` · `ops-patterns/…`)에서 온 장치가 정답에만 실린 경우가 많다(27 의 DLQ · 보존 기간) — 정리 글이 "기초는 원본에 있다"고 넘긴 주제는 정답의 장치 이름을 정리 글에서 하나씩 찾아본다.
- 낱말 바꾸기가 남긴 것: "베이스라인"이 "기준"의 자리에 박힌 곳(26) · 그림과 실험 출력은 "격벽"인데 본문은 "벌크헤드"인 곳(28 — 출력의 글자는 바꾸지 못하니 풀이를 더한다).
- `sre.google` · `response.pagerduty.com` · `kafka.apache.org/41/…`(설정은 `producer-configs/` 같은 아래 쪽에 있다) · `resilience4j.readme.io` · `hc.apache.org` · `netty.io` · `docs.spring.io` · `www.vldb.org` · `www.usenix.org` 는 `curl` 로 열린다. GitHub 위키는 `raw.githubusercontent.com/wiki/<소유자>/<저장소>/<쪽>.md` 로 받는다.
- 동기화 스크립트 테스트의 한 건은 다른 작업 트리와 나란히 돌 때 포트가 겹쳐 실패할 수 있다 — 몇 번 다시 돌려 본다.

### 다른 영역에 알릴 것 (묶음 06)

- 없음. (CronJob 의 "100개 초과" 문장을 `cs/` 전체에서 찾아보았다 — reliability 의 30 · 31 에만 있다. 52 의 :176 은 이벤트 이름과 조건만 적어 낡지 않았다.)

## 묶음 07 (31 ~ 35) — 기준 `4f4e056f`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 시작할 때 잰 `check_notes.py --all` 은 873 PASS / 0 FAIL · WARN 290 이다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 31-batch-job-restart-and-checkpoint

본 것: `2-summary.md` 368줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

대조한 출처: 쿠버네티스 문서 "CronJob"(문서 저장소의 `cron-jobs.md` — 묶음 06 이 받아 둔 오늘의 글. 그 파일의 커밋 목록에서 2026-10-31 의 "docs: fix CronJob missed-schedule and unsuspend wording" 을 다시 확인했다) · 쿠버네티스 v1.34.0 · master 의 `pkg/controller/cronjob/utils.go`(robfig/cron/v3 import) 와 `go.mod`(v3.0.1) · Spring Batch 문서 6.1.1 의 "Advanced Metadata Usage"("As of v6.0+, Spring Batch provides a JobExecutionShutdownHook" · "Recovering a job" · "This is a business decision, and there is no way to automate it. Change the status to FAILED only if it is restartable and you know that the restart data is valid") · "Configuring Skip Logic"("the eleventh skip triggers the exception" 대목 · `LimitCheckingExceptionHierarchySkipPolicy(skippableExceptions, skipLimit)` 예 · XML 예의 `org.springframework.batch.infrastructure.item.file.FlatFileParseException`) · "Controlling Step Flow"(`getSkipCount() > 0` 이면 `COMPLETED WITH SKIPS`) · "ItemStream"("This method is called before committing") · "The Domain Language of Batch"("JobInstance = Job + identifying JobParameters" · "saved at every commit point") · "Configuring a Step for Restart" · "The Commit Interval"(`chunk(10).transactionManager(transactionManager)`) · spring-batch v6.0.5 소스 여섯(`JobExecutionShutdownHook.run` 이 `jobOperator.stop` 을 한 번 부르고 끝남 · `JobOperator.stop` Javadoc "The only way to be sure of that is to poll the job execution status" · `SimpleJobOperator.stop` 의 STOPPING + `setEndTime` · `SimpleJobRepository.update` 의 "Upgrading job execution status from STOPPING to STOPPED" · `TaskExecutorJobLauncher` 의 `COMPLETED || ABANDONED` 거절 · `LimitCheckingExceptionHierarchySkipPolicy` 의 `Assert.isTrue(skipLimit > 0, …)` 와 `package org.springframework.batch.core.step.skip`) · robfig/cron v3.0.1 `doc.go`("jobs scheduled during daylight-savings leap-ahead transitions will not be run!") 와 `spec.go`("increment the field until it matches") · cron(8) man page("Local time changes of less than three hours … This only applies to jobs that run at a specific time and jobs that run with a granularity greater than one hour … those jobs that would have run in the interval that has been skipped will be run immediately … running the same job twice is avoided"). 실험 E31a · E31b 는 다시 돌리지 못했다(PostgreSQL 컨테이너 · Go 컨테이너) — 수를 손으로 다시 셌다: `id % 7 + 1` 의 1 ~ 1000 합 4003 · 1 ~ 549 합 2193 · 1 ~ 500 합 1997 · 4003 + 2193 = 6196 · 137 · 444 · 901 의 금액 5 + 4 + 6 = 15 를 빼면 3988. 2026-03-08 은 3월 둘째 일요일, 2026-11-01 은 11월 첫째 일요일이다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:278 ~ 279 · :362 · `3-answer.md`:68 | 낡음 | "문서는 놓친 회차가 100번을 넘으면 잡을 시작하지 않고 오류를 남긴다고 적는다 … 단, 컨트롤러 소스는 다르다 … 문서와 구현이 다르므로 이벤트를 보고 판단한다" → "문서는 … 100번을 넘으면 `TooManyMissedTimes` 경고 이벤트를 남기고, 가장 최근에 놓친 회차 하나는 그래도 시작한다고 적는다. 그보다 앞서 놓친 회차들은 시작하지 않는다 … 컨트롤러 소스도 같다 … 2026-10-31에 고쳐지기 전의 문서는 "잡을 시작하지 않고 오류를 남긴다"고 적어 구현과 달랐다". 근거 줄의 요약과 정답 8 의 괄호도 같은 뜻으로 고침 | 묶음 06 의 30 과 같은 낡음. 오늘의 문서: "If there are more than 100 missed schedules, it records a `TooManyMissedTimes` Warning Event with the message below, and still starts a Job for the most recent missed schedule. Jobs for the earlier missed schedules are never started, however many there are." — <https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/>. 소스(v1.34.0 · master)는 글이 적은 대로다 | 고침 |
| `2-summary.md`:255 | 사실 | "스킵 정책 클래스는 … 예 그대로다. 6.x에서 패키지가 `org.springframework.batch.infrastructure.*`로 옮겨졌다(같은 문서 XML 예의 클래스 이름)" → "… 이 클래스의 패키지는 `org.springframework.batch.core.step.skip`이다(v6.0.5 소스). 6.x에서 `…infrastructure.*`로 옮겨진 것은 `spring-batch-infrastructure` 모듈의 클래스다. 리더·라이터가 든 `item`과 `repeat`·`support` 등이다(6.0 마이그레이션 안내. 같은 문서 XML 예의 `…infrastructure.item.file.FlatFileParseException`)" | 앞 문장에 이어 읽으면 스킵 정책 클래스가 `infrastructure` 로 옮겨진 것으로 읽힌다. v6.0.5 의 `LimitCheckingExceptionHierarchySkipPolicy.java` 는 `package org.springframework.batch.core.step.skip;` 이고, 문서 XML 예에서 `infrastructure` 가 붙은 것은 `FlatFileParseException` 뿐이다. 처음에는 옮겨진 것을 item 쪽만으로 적었다가 출처 대조에서 넓혔다 — 6.0 마이그레이션 안내 "All APIs defined in the `spring-batch-infrastructure` module were moved from `org.springframework.batch.*` to `org.springframework.batch.infrastructure.*`"(v6.0.5 소스에도 item · repeat · support · poller 가 있다) — <https://docs.spring.io/spring-batch/reference/step/chunk-oriented-processing/configuring-skip.html> | 고침 |
| `2-summary.md`:63 | 질문정답 | "외부 호출 쪽 멱등 키는 [13-idempotency] 참고." → "외부 호출에는 행마다 멱등 키(예: 정산일 + 원천 ID)를 실어 상대가 두 번째 요청을 무시하게 한다. 상대가 멱등 키를 받지 않으면 "요청함" 기록을 먼저 남기고, 결과를 상대의 기록과 맞춰 보는(대사) 경로를 둔다. 자세한 것은 [13-idempotency] 참고." | 정답 4 의 셋째 줄(행마다 멱등 키 · 지원하지 않으면 "요청함" 기록과 대사)이 정리 글에는 없었다 | 고침 |

- 문장 다듬기: 0줄.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 1 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 32-batch-and-job-time-bounds

본 것: `2-summary.md` 336줄 · `1-question.md` 18줄 · `3-answer.md` 56줄.

대조한 출처: 쿠버네티스 문서 "Jobs"(문서 저장소의 `job.md` — "The `activeDeadlineSeconds` applies to the duration of the job, no matter how many Pods are created. Once a Job reaches `activeDeadlineSeconds`, all of its running Pods are terminated and the Job status will become `type: Failed` with `reason: DeadlineExceeded`" · "takes precedence over its `.spec.backoffLimit`" · "timer will be stopped and reset when a Job is suspended and resumed") · "CronJob"(시작 마감 · 10초 · Allow · Forbid · Replace · "only applies to the Jobs created by the same CronJob") · Airflow 안정판 문서(오늘은 3.4.1 이 열린다) Tasks("If execution_timeout is breached, the task times out and AirflowTaskTimeout is raised" · "The SLA feature from Airflow 2 has been removed in 3.0 and was replaced in Airflow 3.1 with Deadlines Alerts" · "Such tasks were formerly known as zombie tasks") · "Deadline Alerts"("new in Airflow 3.1 and should be considered experimental" · reference · interval · callback · `DAGRUN_QUEUED_AT` · `DAGRUN_LOGICAL_DATE` · `FIXED_DATETIME` · `AVERAGE_RUNTIME` · "The import path for AsyncCallback was changed in Airflow 3.2") · 설정 문서(`max_active_runs_per_dag` Default 16) · Airflow main 의 `task-sdk/src/airflow/sdk/definitions/dag.py`("Task instances that are running when a DagRun is timed out will be marked as skipped" · `schedule: ScheduleArg = None`) · JDK 21 `PrintWriter` Javadoc("Methods in this class never throw I/O exceptions … checkError()") · GNU coreutils 매뉴얼 "timeout invocation"("124 if command times out" · "137 if command or timeout is sent the KILL(9) signal (128+9)") · SRE 책 22장("periodically checkpoints the progress of the catchup, it would be a good idea to check the deadline only after writing the checkpoint"). 실험 A · B 는 다시 돌리지 못했다(JDK 21 컨테이너) — 출력을 시간표로 따라가 보았다: A 는 회차 7 · 완료 6 · 동시 최대 2 · B 는 run#3 ~ 7 다섯이 건너뜀 · C 는 1001ms 에 잡은 리스가 2501ms 에 만료되고 run#3(2001ms) 하나만 건너뛰어 완료 5.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:330 | 낡음 | 근거 줄 "Airflow 3.3 문서 Tasks … <…/stable/core-concepts/tasks.html>" 끝에 "— 이 주소는 늘 가장 새 안정판을 보여 준다. 2026-12-23에는 3.4.1 문서가 열리고, 이 글이 옮긴 대목(아래 Deadline Alerts의 "실험적" 표시 포함)은 그대로다" 를 더함 | 글은 "3.3 문서"라 적는데 `stable` 주소는 오늘 3.4.1 을 연다(문서의 첫 쪽에 "Airflow 3.4.1"). 글이 옮긴 문장들은 위에 적은 대로 그대로다 — <https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html> | 고침 |

- 문장 다듬기: 0줄.
- 질문과 정답은 정리 글과 어긋난 곳이 없다. 질문의 글은 고치지 않았다.
- 적어 둘 것(고치지 않음): 3.4.1 의 Tasks 문서에는 `execution_timeout` 뒤에 감독 프로세스가 바깥에서 SIGTERM · SIGKILL 로 강제한다는 문장이 더 있다. 글의 문장은 틀리지 않아 그대로 두었다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 33-hysteresis-and-flapping

본 것: `2-summary.md` 269줄 · `1-question.md` 18줄 · `3-answer.md` 80줄.

대조한 출처: 쿠버네티스 문서 "Horizontal Pod Autoscaling"(문서 저장소의 `horizontal-pod-autoscale.md` — 식 · "0.1 by default" · "This is sometimes referred to as thrashing, or flapping. It's similar to the concept of hysteresis in cybernetics" · "`--horizontal-pod-autoscaler-downscale-stabilization` … defaults to 5 minutes" · "For scaling up there is no stabilization window" · `--horizontal-pod-autoscaler-tolerance`) · 기능 게이트 `HPAConfigurableTolerance` 의 문서(alpha 1.33 ~ 1.34 · beta 1.35 ~ 1.36 `defaultValue: false` · stable 1.37 `locked: true`) · 쿠버네티스의 가장 새 판(v1.38.0, 2026-12-16) · Prometheus 문서 "Alerting rules"(`for` · pending · "keep_firing_for … This can be used to prevent situations such as flapping alerts, false resolutions due to lack of data loss" · `ALERTS{alertname=…, alertstate=…}`) · Prometheus main 의 `rules/alerting.go`(`ts.Sub(a.ActiveAt) >= r.holdDuration` · 조건이 거짓인 평가에서 `KeepFiringSince` 가 비었으면 그때로 두고 `ts.Sub(a.KeepFiringSince) < r.keepFiringFor` 동안 유지 · 조건이 다시 참이면 "The alert is firing, reset keepFiringSince") · Alertmanager 문서 "Configuration"(`group_wait` default 30s · `repeat_interval` default 4h) · Resilience4j v2.4.0(가장 새 판) `CircuitBreakerConfig.java`(50 · 60 · 10 · 100 · 100) · 쿠버네티스 API `core/v1/types.go` 의 `Probe`("Defaults to 1. Must be 1 for liveness and startup" · "Defaults to 3"). 실험은 다시 돌리지 못했다(전체 코드가 글에 없다) — 관찰의 범위가 시드 1 의 출력을 품는지 대조했다(58 ∈ 57 ~ 65 · 7 ∈ 7 ~ 11 · 4.31 ∈ 4.30 ~ 4.36 · 4.67 ∈ 4.65 ~ 4.75 · 113 ∈ 110 ~ 115 · 373 ∈ 266 ~ 429). 50 × 4/3 = 66.7 · 45 × 4/3 = 60.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:81 | 낡음 · 사실 | "HPA 객체별 `tolerance` 필드는 기능 게이트 `HPAConfigurableTolerance`(알파 1.33, 베타 1.35 — 기본 꺼짐, GA 1.37) 뒤에 있다." → "…(알파 1.33 — 기본 꺼짐, 베타 1.35 — 기본 켜짐, GA 1.37) 뒤에 있었다. 1.35부터는 따로 켜지 않아도 쓸 수 있고, 1.37부터는 켜진 채 고정이다. 1.33·1.34에서는 게이트를 켜야 하고, 그 전 판에는 이 게이트가 없다(소스로 확인. 지금의 게이트 문서는 베타를 "기본 꺼짐"으로 적어 소스와 다르다)" | 게이트 문서의 `stage: stable · defaultValue: true · locked: true · fromVersion: "1.37"`. 가장 새 판이 1.38 이라 "뒤에 있다"는 지금의 클러스터에 맞지 않는다. 처음에는 게이트 문서의 베타 `defaultValue: false` 를 따라 "1.36까지는 켜야 한다"고 적었다가 출처 대조에서 바로잡았다: v1.35.0 · v1.36.0 의 `pkg/features/kube_features.go` 는 1.35 베타가 `Default: true` 이고, `CHANGELOG-1.35.md` 는 "The `HPAConfigurableTolerance` feature gate is now enabled by default", 문서 저장소의 `release-1.35` · `release-1.36` 도 `defaultValue: true` 다(`main` 만 false) — <https://github.com/kubernetes/kubernetes/blob/v1.35.0/pkg/features/kube_features.go> · <https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/> | 고침 |
| `2-summary.md`:104 | 사실 | "`keep_firing_for: 5m`은 첫 거짓 평가 뒤 300초가 지나면 해소된다." → "… 첫 거짓 평가 뒤 거짓이 300초 동안 이어져야 해소된다. 그 사이 한 번이라도 참이 되면 처음부터 다시 센다." | `rules/alerting.go`: 조건이 다시 참인 평가에서 `a.KeepFiringSince = time.Time{}`("reset keepFiringSince"). 정답 7 도 "해소 조건(5분 연속 거짓)"이라 적고, 관찰 4("해소가 계속 미뤄진다")도 이 동작이어야 맞는다 — <https://github.com/prometheus/prometheus/blob/main/rules/alerting.go> | 고침 |
| `2-summary.md`:139 | 질문정답 | 관찰 4 의 발화 수 옆에 firing 표본의 범위를 더함 — "발화 110~115회(firing 표본 174~200)" · "1~5회(firing 표본 1~8)" | 질문 7 이 "발화 수와 firing 시간"을 묻고 정답 7 의 표가 세 시드의 범위를 적는데, 정리 글에는 앞 두 설정의 firing 표본이 시드 1 의 값(186 · 3)뿐이었다. 더한 수는 정답의 표에서 옮겼다(186 · 3 이 그 범위 안이다) | 고침 |
| `2-summary.md`:241 | 질문정답 | 장애 5 의 대처 끝에 "헬스체크 요청이 일반 요청의 대기 줄에 밀려 늦지 않게 따로 받는다." 를 더함 | 정답 9 의 "헬스체크를 일반 요청 큐와 분리한다"가 정리 글에 없었다 | 고침 |

- 문장 다듬기: 0줄.
- 질문의 글은 고치지 않았다.

갈래별 수 — 사실 2(하나는 :81 의 베타 기본값 — 낡음과 같은 줄) · 질문정답 2 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 34-tail-latency-and-stragglers

본 것: `2-summary.md` 270줄 · `1-question.md` 19줄 · `3-answer.md` 66줄.

대조한 출처: Dean · Barroso "The Tail at Scale"(앞 묶음이 받아 둔 PDF 의 글 — "63% of user requests will take more than one second" · "one in 10,000 … almost one in five" · Table 1 의 10 · 70 · 140ms · "95th-percentile expected latency … approximately 5%" · "from 1,800ms to 74ms while sending just 2% more requests" · "two times the average network message delay (1ms or less …)" · Table 2 의 −16% · "nearly 40%" · "less than 1%" · "tagging them as lower priority") · gRPC 제안서 A6("Values greater than 5 are treated as 5" · "by default, a client-side maximum value of 5 … channel arguments" · "Only one of retryPolicy or hedgingPolicy may be set" · "gRPC call deadlines apply to the entire chain of hedged requests" · "Throttling also applies to hedged RPCs" · "The only RPCs that are counted as failures for the throttling policy are RPCs that fail with a status code that qualifies as a retryable or non-fatal status code, or that receive a pushback response" · "gRPC retries do not provide a mechanism to specifically mark a method as idempotent") · Envoy `HedgePolicy` 문서("a retry will be issued without resetting the original request, leaving multiple upstream requests in flight" · "you must have a RetryPolicy"). 식을 다시 계산했다: 1 − 0.99^10 = 9.6% · 1 − 0.99^100 = 63.4% · 1 − 0.9999^2000 = 18.1% · 0.99^100 = 36.6%(단체 사진의 "약 37%") · 0.99 × 2 + 0.01 × 60 = 2.58ms · 200 × 2.58ms = 52% · 300 × 2.58ms = 77% · 77 × 1.63 = 125%. 실험 2 는 다시 돌리지 못했다(JDK 21 컨테이너) — 관찰의 수가 출력의 줄과 맞는지 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:169(새 줄) | 질문정답 | 적용 1 의 끝에 "트레이스에서 "가장 늦게 끝난 리프"가 요청마다 다르면 무작위 straggler이고, 늘 같은 리프면 그 노드나 그 리프가 맡은 파티션의 문제를 의심한다." 를 더함 | 정답 9 의 "측정"이 적는 트레이스 확인(매번 다른지 같은지)이 정리 글에 없었다. 처음에는 "그 노드의 문제다"로 단정했다가 출처 대조에서 넓혔다 — 뜨거운 파티션을 맡은 리프는 노드를 바꿔도 늦다(같은 글의 selective replication 줄) | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 찾지 못했다. 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 35-timeout-design-worksheet

본 것: `2-summary.md` 315줄 · `1-question.md` 18줄 · `3-answer.md` 77줄.

대조한 출처: Envoy FAQ "How do I configure timeouts?"("The route timeout defaults to 15 seconds" · per_try_timeout · "idle_timeout Overrides the connection manager's stream_idle_timeout for the route" · stream_idle_timeout "Defaults to 5 minutes" · "The cluster connect_timeout, 5 seconds by default, includes the TLS handshake") · Envoy router filter 문서(오늘 다시 받음 — `5xx` 의 "does not respond at all (disconnect/reset/read timeout)" · "Envoy will not retry when a request exceeds …" · `x-envoy-expected-rq-timeout-ms` 의 "is either taken from the x-envoy-upstream-rq-timeout-ms header or the route timeout, in that order" — 글이 적은 대로 문서는 지금도 per-try 를 말하지 않는다) · Envoy v1.39.1 `router.cc` 의 `setTimeoutHeaders`(per-try 가 있으면 per-try · 헤징이거나 0 이면 전체 · `std::min(expected_timeout, global_timeout - elapsed_time)`) 와 그 앞의 "If it's >= global we just ignore it" · `route_components` 문서의 `include_request_attempt_count`("Defaults to false") · Resilience4j 문서 "Aspect order"(`Retry ( CircuitBreaker ( RateLimiter ( TimeLimiter ( Bulkhead ( Function ) ) ) ) )`) · Resilience4j v2.4.0 `CircuitBreakerConfig.java`(가장 새 판도 2.4.0). 실험 A · B 는 다시 돌리지 못했다(Envoy · JDK 21 컨테이너) — 출력을 따라가 보았다: 예산표의 0.65 + 0.3 + 1.5 = 2.45 · 0.1 + 2.45 + 0.2 = 2.75 · `/retry/` 의 도착 11328 · 12350 · 13354ms 와 승인 12829 · 13851 · 14855ms(각 1.5초 뒤) · 키가 있을 때 20682ms 도착 → 22187ms 승인(클라이언트 1.51초) · 세 번째 시도의 3.5 − 2 = 1.5초 > 1초 · A 의 #1(45 → 1039) · #2(1147 → 2147) · #3(2247 → 2348).

- 본 것 · 문제 없음. 사실 · 질문과 정답 · 낡은 문장 · 뜻이 통하지 않는 문장을 찾지 못했다(Envoy 의 가장 새 판은 1.40.2 지만 글은 실험과 소스를 1.39.1 로 못 박아 적어 낡지 않았다).

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 07 의 합

- 읽은 줄: 2,004줄(다섯 주제 × 세 파일).
- 고친 것: 사실 3(하나는 33 의 낡음과 같은 줄) · 질문정답 4 · 낡음 3 · 이해 0 · 문장 0줄. 제안 0 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다. 정답의 글은 31 의 한 줄(정답 8 의 괄호)만 고쳤고 나머지는 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(9 · 9 · 9 · 10 · 9)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 07 뒤)

- 이 묶음도 틀린 수치는 없었다. 낡음은 모두 **글을 쓴 뒤(2026-10)에 판이 올라간 것**이다: 쿠버네티스 1.38(기능 게이트의 "뒤에 있다"는 GA 판을 넘겼는지 본다. 기본값은 게이트 문서만 보지 말고 그 판의 `kube_features.go` 로도 본다 — `HPAConfigurableTolerance` 는 둘이 다르다) · Airflow 안정판 3.4.1(`stable` 주소를 "3.3 문서"라 적은 곳) · Envoy 1.40.2 · Spring Batch 문서 6.1.1. 판을 못 박아 적은 실험 · 소스(Envoy 1.39.1 · spring-batch v6.0.5 · Resilience4j 2.4.0)는 낡지 않는다.
- 글이 Prometheus 의 `keep_firing_for` · `for` 를 한 줄로 풀어 쓴 곳은 `rules/alerting.go` 로 대조한다(조건이 다시 참이면 `KeepFiringSince` 를 지운다 — "거짓이 이어져야" 해소). 43-alerting-and-on-call 에 같은 풀이가 있을 수 있다.
- `airflow.apache.org` · `www.gnu.org` · `man7.org` · `docs.oracle.com` · `www.envoyproxy.io` 는 `curl` 로 열린다. Spring Batch 문서의 쪽 주소는 `docs.spring.io/spring-batch/reference/step/chunk-oriented-processing/<쪽>.html` 꼴이다.
- 41-autoscaling 은 33 과 같은 HPA 문서 · 게이트를 쓴다 — 받아 둔 `horizontal-pod-autoscale.md` 와 게이트 문서를 그대로 쓰면 된다.

### 다른 영역에 알릴 것 (묶음 07)

- 없음. (`HPAConfigurableTolerance` 와 "Airflow 3.3"을 `cs/` 전체에서 찾아보았다 — reliability 의 33 · 32 에만 있다. `keep_firing_for` 는 같은 영역의 43 · 52 에도 나온다 — 그 묶음이 본다.)

## 묶음 08 (36 ~ 40) — 기준 `6361a7ac`

이 다섯 주제에도 `4-study.md` 가 없다 — 주제마다 세 파일을 보았다. 실험(JDK 21 · JDK 25 · PostgreSQL · Redis 컨테이너)은 다시 돌리지 못해 출력의 합 · 비율 · 풀이를 다시 계산해 대조했다. 받은 원문은 저장소에 싣지 않았다.

### 36-profiling

본 것: `2-summary.md` 259줄 · `1-question.md` 18줄 · `3-answer.md` 61줄.

대조한 출처: async-profiler v4.5 의 `README.md`("does not suffer from the Safepoint bias problem") · `docs/ProfilingModes.md`("sample all threads equally every given period of time regardless of thread status: Running, Sleeping or Blocked" · "Wall-clock profiler is most useful in per-thread mode" · `perf_events` 와 `AsyncGetCallTrace` 의 결합 · `nativemem`) · `StackWalkingModes.md`("Since async-profiler 4.2, this is the default mode when running on the HotSpot JVM" · AGCT 의 "random crashes and missing stack traces") · `CpuSamplingEngines.md`("transparently falls back to `ctimer` mode" · ctimer "does not allow collecting kernel stacks") · `ProfilingInContainer.md`(선택지 셋) · `ProfilerOptions.md`(`ann` 의 `_[j]` · `_[i]` · `_[0]` · `_[1]` · `--loop` · `--all` 의 "not recommended for production") · brendangregg.com "Flame Graphs"("sorted alphabetically (it is not the passage of time)" · "flame charts put the passage of time on the x-axis") · "Off-CPU Analysis"("complementary to CPU analysis, so that 100% of thread time can be understood" · "involuntary context switching") · Wakart 2016-02("VisualVM, NB Profiler(same thing), YourKit and JProfiler all provide a sampling CPU profiler which samples at a safepoint" · "biased towards the next available safepoint poll location") · Wakart 2016-06("This is different from safepoint bias, since you actually can sample anywhere, but the translation from PC to BCI kills you") · JDK 21 `jfrThreadSampler.cpp`(`JfrGetCallTrace`) · JDK 21 `jcmd` 문서(`Thread.print` · `JFR.start`). async-profiler 의 가장 새 판은 4.6(2026-10-19)이지만 글은 "4.5 문서 기준"으로 못 박아 적어 낡지 않았다. 출력의 합을 다시 셌다: 595 + 592 + 3 + 2 + 1 = 1193 · 434 + 156 + 2 = 592 · 351 + 131 = 482 · 434 : 156 = 2.78 · 355 : 72 = 4.93 · 407 : 48 = 8.48 · 351 : 131 = 2.68.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:166(새 줄) | 질문정답 | 적용 1 의 2번에 "전체 평균이 낮아도 스레드 하나·코어 하나만 꽉 찬 것일 수 있다. 코어별·스레드별 사용률(`mpstat -P ALL`, `top -H`)도 본다." 를 더함 | 정답 7 의 "단일 스레드·한 코어만 포화돼도 전체 평균은 낮게 보이므로 …"가 정리 글에 없었다 | 고침 |
| `2-summary.md`:185(새 줄) | 질문정답 | 명령 블록에 `jcmd <pid> Thread.print` 한 줄을 더함 | 질문 7 이 "명령도 적어라"고 하고 정답 7 이 `Thread.print` 를 적는데 정리 글에는 근거 목록에만 있었다. JDK 21 `jcmd` 문서 "Thread.print … Prints all threads with stacktraces. Impact: Medium" — <https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html> | 고침 |
| `2-summary.md`:216 ~ 219 | 문장 | 장애 2 의 대처 한 줄(줄표 셋으로 이은 한 문장)을 네 줄로 나눔 — 프로파일러의 갈래 / `DebugNonSafepoints` 가 꺼졌을 때 / JDK 21 의 기본값 | 뜻 · 수치 · `[?]` 표시는 그대로. "디버그 정보 해상도 때문에"를 "해상도가 거칠기 때문이다"로 풀었다 | 고침 |

- 문장 다듬기: 1줄(위 표의 것). 대표: "세이프포인트 밖에서 찍는 다른 프로파일러 — AsyncGetCallTrace 기반 프로파일러, 그리고 … JFR(JMC) — 도 … 흐려진다 — Wakart … 적는다." → "세이프포인트 밖에서 찍는 프로파일러는 더 있다. AsyncGetCallTrace 기반 프로파일러가 그렇고, JFR(JMC)도 그렇다. …"
- 사실 · 낡음: 찾지 못했다. 질문의 글은 고치지 않았다.
- 고치지 않고 둔 것: 실험 목록의 E2 는 "기본 플래그 3회"라 적고 본문은 "집필 3회 + 재실행 2회"라 적는다(재실행을 목록에 넣지 않은 것으로 읽힌다 — 실험 기록이라 손대지 않았다).

갈래별 수 — 사실 0 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 1줄 · 구조 제안 0 · 확인하지 못함 0.

### 37-memory-leak-and-heap-analysis

본 것: `2-summary.md` 336줄 · `1-question.md` 19줄 · `3-answer.md` 72줄.

대조한 출처: Eclipse MAT 도움말 "Dominator Tree"("every path in the object graph from the start (or the root) node to y must go through x" · "The objects belonging to the sub-tree of x … represent the retained set of x" · "The edges in the dominator tree do not directly correspond to object references") · "Shallow vs. Retained Heap" · "Garbage Collection Roots"("System Class — Class loaded by bootstrap/system class loader" · JNI Global · Thread · Busy Monitor · Java Local) · MAT 소스 `DominatorTree.java`(`semi` · `bucket`) · Cooper · Harvey · Kennedy 의 초록("an O(N²) algorithm that runs faster, in practice, than the classic Lengauer-Tarjan algorithm, which has a timebound of O(E ∗ log(N))") · JDK 21 `jcmd` 문서(`GC.heap_info` Impact: Medium · `GC.class_histogram` Impact: High · `GC.heap_dump` "Impact: High … Request a full GC unless the -all option is specified" · `VM.native_memory`) · async-profiler v4.5 `ProfilingModes.md` "Native memory leaks"("ignores tail allocations made in the last 10% of the profiling period" · `jfrconv --total --nativemem --leak`). 실험 B 의 수를 다시 더했다: 2064 + 24 = 2088 · + 32 = 2120 · × 3 + 80 = 6440 · + 48 = 6488 · + 16 = 6504 · + 120 + 40 = 6664 · 히스토그램 3 × 2064 = 6192. 실험 C: 99622912 = 95 MiB + 8 KiB · 한도 100663296 = 96 MiB(남은 1040384 < 1048576 이라 1 MiB 할당이 실패한다) · 65546KB ≈ 64 MiB. 실험 A: 74980681바이트 = 75.0 MB · 10 MiB ÷ 5000 ≈ 2.1 KiB.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:8 | 질문정답 | "static 필드를 가진 시스템 클래스(System Class)" → "부트스트랩·시스템 클래스로더가 올린 클래스(System Class — 그 클래스의 static 필드가 가리키는 객체가 여기서 닿는다)" | 정리 글 1절과 MAT 문서는 System Class 를 "Class loaded by bootstrap/system class loader"로 정의한다. 정답의 풀이는 그 정의가 아니었다 — <https://help.eclipse.org/latest/topic/org.eclipse.mat.ui.help/concepts/gcroots.html> | 고침 |
| `2-summary.md`:223 | 질문정답 | 적용 1 의 4번에 "NMT 합계와 RSS는 집계 기준이 달라 차이가 보통 있다. 그 차이가 계속 벌어지면 NMT가 못 보는 메모리를 의심하고 매핑(`/proc/<pid>/smaps`)을 본다." 를 더함(이어지는 문장의 머리는 원래대로 "그래도 설명 안 되는 RSS는" — "그렇게"로 바뀐 것을 교차 대조에서 되돌렸다) | 정답 8 의 3번(차이가 벌어지는지 · smaps)이 정리 글에 없었다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 찾지 못했다. 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 38-microbenchmarking

본 것: `2-summary.md` 269줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

대조한 출처: JMH 1.37 `Defaults.java`(`WARMUP_ITERATIONS = 5` · `WARMUP_TIME = 10초` · `MEASUREMENT_ITERATIONS = 5` · `MEASUREMENT_FORKS = 5` · `THREADS = 1` · `Mode.Throughput`) · `Level.java`("HERE BE DRAGONS" · "only usable for benchmarks taking more than a millisecond" · "(coordinated) omission") · `ProfilerFactory.java`(`perfasm`) · `BaseRunner.java`("Use non-forked runs only for debugging purposes") · jmh-samples 의 08 · 09("You will see measureWrong() running on-par with baseline()") · 10 · 11("the loop is heavily unrolled/pipelined") · 12("different tests can mix their profiles together") · 그 저장소의 커밋 기록. JMH 의 가장 새 태그는 지금도 1.37 이다. 다시 계산: 37.475 ± 16.724 = [20.751, 54.199] · 16.724 ÷ 37.475 = 45% · √(17² + 5²) = 17.7.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:52 | 이해 | "실제로는 아무 일도 안 하는 것처럼 보이도록 비용이 작게 설계됐다." → "실제로 하는 일은 거의 없어서 비용이 작다." | Blackhole 은 "쓰이는 것처럼" 보이게 하는 물건인데 문장은 "아무 일도 안 하는 것처럼 보이도록"이라 앞 문장과 거꾸로 읽혔다 | 고침 |
| `2-summary.md`:169 | 이해 | "JIT가 값의 사용을 증명할 수 없게 설계된다." → "JIT가 "이 값은 안 쓰인다"고 증명할 수 없게 설계된다." | DCE 는 "쓰이지 않음"을 증명해야 지운다 — 막아야 하는 것은 그 증명이다. 앞의 문장은 방향이 뒤집혀 있었다 | 고침 |
| `2-summary.md`:66 | 낡음 | 코드의 주석 "(샘플은 double·Math.PI, 여기서는 int·42)" → "(JMH 1.37의 샘플은 double·Math.PI, 여기서는 int·42 — master의 샘플도 2024-12부터 int·42)" | 근거 목록이 가리키는 `master` 의 `JMHSample_08` · `_10` 은 2024-12-13 의 커밋 "7903641: JMH: Rework samples to avoid excess double and volatile cases"부터 `int x = 42` · `d * d / 42` 다. 태그 1.37 의 샘플은 `double x = Math.PI` 그대로다 — <https://github.com/openjdk/jmh/blob/master/jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_10_ConstantFold.java> | 고침 |

- 문장 다듬기: 0줄.
- 사실: 찾지 못했다. 질문의 글은 고치지 않았다.
- 알아 둘 것: `master` 의 `JMHSample_10` 은 주석의 차례가 바뀌어 "this field could be final"이 먼저 온다(1.37 은 "convert this field to local variable"이 먼저) — 정답 3 이 둘을 다 적어 어긋나지 않는다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 39-async-io-gains-and-limits

본 것: `2-summary.md` 287줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

대조한 출처: JEP 444("The scalability of server applications is governed by Little's Law" · "They exist to provide scale (higher throughput), not speed (lower latency)" · 이득 조건 둘 · 고정의 두 경우 "inside a synchronized block or method" · "a native method or a foreign function" · "The scheduler does not compensate for pinning by expanding its parallelism" · "compensate for the capture of the OS thread by temporarily expanding the parallelism of the scheduler" · "work-stealing ForkJoinPool that operates in FIFO mode" · "stack chunk objects" · `jdk.VirtualThreadPinned` "enabled by default, with a threshold of 20ms" · `jdk.tracePinnedThreads`) · JEP 491(Release 24 · 네이티브 코드를 거친 블로킹은 여전히 고정) · HikariCP `dev` 의 README(`connectionTimeout` "Default: 30000" · "Lowest acceptable connection timeout is 250 ms" · `maximumPoolSize` "Default: 10") · `HikariPool.java`(`" - Connection is not available, request timed out after "` … `"(total=" … ", active=" … ", idle=" … ", waiting="`) · `MicrometerMetricsTracker.java`(`hikaricp`) · Reactor Netty `LoopResources.java`(`Math.max(Runtime.getRuntime().availableProcessors(), 4)`). 다시 계산: 10000 ÷ 5.10 = 1961 · 15944 ÷ 1962 = 8.1 · 13375 ÷ 1962 = 6.8 · 20878 ÷ 1962 = 10.6 · 10 × (300 ÷ 20) = 150 · 100 × 50ms ÷ 2 = 2.5초 · 3706 × 64KB ≈ 232MB · 6000 × 0.2 ÷ 200 = 6초.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:262 | 이해 | "줄던 대기 시간은 사라질 수 있다." → "줄 서서 기다리던 시간은 사라질 수 있다." | "줄던"은 뜻이 통하지 않는다. 같은 글의 6줄 · 99줄이 "줄 서서 기다리던 시간이 사라지면" · "줄 서서 기다린 시간이 없어졌기 때문"이라 적는다 | 고침 |
| `2-summary.md`:237 | 질문정답 | 장애 2 의 대처에 "풀부터 키우지 않는다 — DB가 그 동시성을 감당하지 못하면 병목이 DB의 CPU·락으로 다시 옮겨 갈 뿐이고, 인스턴스 수 × 풀 크기가 DB의 연결 한도를 넘을 수도 있다." 를 더함 | 질문 10 이 "풀 크기를 키우는 것이 왜 첫 대처가 아닌가"를 묻고 정답 10 이 이 둘을 답하는데, 정리 글에는 "풀을 키우기 전에 DB가 그 동시성을 감당하는지 본다"(199줄)와 "풀 크기는 DB가 감당하는 동시성으로 정한다"(237줄)만 있었다. 처음 더한 문장은 정답의 조건("DB가 그 동시성을 감당하지 못하면")을 빠뜨려, DB에 여유가 있어도 풀을 키우면 늘 병목만 옮겨 간다고 읽혔다 — 교차 대조에서 조건을 되살렸다 | 고침 |
| `3-answer.md`:84 ~ 87 | 구조 | 정답 파일의 끝에 빈 `## 복습 기록` 표가 있다(복습 기록은 질문 파일의 것이다). 지우는 안 | 제목 줄을 지우는 일이라 고치지 않았다. 같은 영역의 21 · 22 · 41 · 42 의 정답 파일에도 같은 절이 있다 | 제안 |
| `2-summary.md`:101 · `3-answer.md`:33 | 질문정답 | 실험 C 의 실패 수의 범위를 정리 글은 "3회 1,840~1,850", 정답은 "4회 1,840~1,850"으로 적는다 | 실험 기록이라 어느 쪽이 맞는지 알 수 없다(같은 글의 A · B 는 "4회", 실험 목록은 "3회") | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 찾지 못했다(가상 스레드의 고정을 "JDK 21"로 못 박아 적었고, `jdk.tracePinnedThreads` 의 명령에도 "JDK 21:" 이 붙어 있다 — JEP 491 은 이 속성이 더는 필요 없다고 적는다). 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 1.

### 40-batching-and-round-trips

본 것: `2-summary.md` 364줄 · `1-question.md` 19줄 · `3-answer.md` 86줄.

대조한 출처: Redis 문서 "Redis pipelining"("if the RTT time is 250 milliseconds … even if the server is able to process 100k requests per second, we'll be able to process at max four requests per second" · "many commands are usually read with a single read() system call, and multiple replies are delivered with a single write() system call" · "eventually reaches 10 times the baseline" · "for instance 10k commands") · PostgreSQL 17 문서 14.4("COPY is almost always faster than using INSERT, even if PREPARE is used and multiple insertions are batched into a single transaction") · 28.4 "Asynchronous Commit"("the most recent transactions may be lost if the database should crash" · "for short transactions this delay is a major component of the total transaction time") · pgjdbc 문서(`reWriteBatchedInserts` "Default false … this provides 2-3x performance improvement" · "With the extended query protocol a statement is limited to 65535 bind parameters") · MySQL 8.4 문서 "Packet Too Large"(원문이 `curl` 에 403 이라 요약 도구로 받았다 — "issues an ER_NET_PACKET_TOO_LARGE error and closes the connection" · "default … 64MB" · mysql 클라이언트 "16MB" · "1GB") · DataLoader README("a single frame of execution (a single tick" · "The Array of values must be the same length as the Array of keys" · `maxBatchSize` `Infinity` · `batchScheduleFn: callback => setTimeout(callback, 100)`) · Kafka 4.1 `ProducerConfig.java`(`BATCH_SIZE_CONFIG … 16384` · `LINGER_MS_CONFIG … 5`) · MySQL Connector/J `PropertyDefinitions.java`. 다시 계산: 16567 ÷ 5000 = 3.313 · 14461 ÷ 5000 = 2.892 · 14461 ÷ 812 = 17.8 · 14441 ÷ 966 = 14.9 · 98425.20 ÷ 11504.83 = 8.6 · 222717.16 ÷ 11504.83 = 19.4 · 143062 ÷ 15676 = 9.1 · 218341 ÷ 15676 = 13.9 · 150 ÷ 75 = 2.0 · 1500 ÷ 137 = 10.9 · 100 ÷ 5000 = 20ms · 3 ~ 4ms × 10만 = 5 ~ 6.7분.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:189 | 사실 | "다른 드라이버(예: MySQL Connector/J)는 설정에 따라 실패 뒤에도 계속 실행할 수 있다 [?]" → "다른 드라이버는 다르게 움직일 수 있다. 예를 들어 MySQL Connector/J에는 한 문장이 실패해도 배치의 나머지를 계속 처리할지 정하는 `continueBatchOnError` 설정이 있고 기본값이 `true`다(Connector/J 소스 `PropertyDefinitions.java`)" | 글이 `[?]` 로 남긴 것을 소스로 확인했다: `new BooleanPropertyDefinition(PropertyKey.continueBatchOnError, DEFAULT_VALUE_TRUE, …)` · 풀이 "Should the driver continue processing batch commands if one statement fails. The JDBC spec allows either way." — <https://github.com/mysql/mysql-connector-j/blob/trunk/src/main/core-api/java/com/mysql/cj/conf/PropertyDefinitions.java> | 고침 |

- 문장 다듬기: 0줄.
- 질문정답 · 낡음: 찾지 못했다(Kafka 는 "4.1", PostgreSQL 은 "17", MySQL 은 "8.4"로 못 박아 적었다). 질문의 글은 고치지 않았다.
- 알아 둘 것: pgjdbc 문서에 `reWriteBatchedInsertsSize`(한 문장으로 합치는 행 수의 상한 — 기본은 min(65535 ÷ 행의 파라미터 수, 32768))가 새로 생겼다. 글의 65535 한도와 어긋나지 않아 더하지 않았다.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 08 의 합

- 읽은 줄: 1,995줄(다섯 주제 × 세 파일).
- 고친 것: 사실 1 · 질문정답 5 · 낡음 1 · 이해 3 · 문장 1줄. 제안 1 · 확인하지 못함 1. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다. 정답의 글은 37 의 한 줄만 고쳤고 나머지는 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(9 · 10 · 10 · 10 · 10)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 08 뒤)

- 이 묶음도 틀린 수치는 없었다. 찾은 것은 거의 **정답에만 있는 답**(넷)과 **방향이 뒤집힌 풀이 문장**(38 의 Blackhole 둘 · 39 의 "줄던")이다. 용어를 한 줄로 푼 문장은 "무엇이 무엇을 못 하게 하는가"의 방향을 따로 읽어 본다.
- 코드 블록에 `# ` 로 시작하는 주석 줄을 새로 더하면 불변식 1 의 기계 확인(`^[-+]#{1,6} `)에 걸린다 — 명령의 뒤에 붙여 쓴다.
- 21 · 22 · 39 · 41 · 42 의 `3-answer.md` 끝에 빈 `## 복습 기록` 절이 있다(제목 줄이라 지우지 않고 제안으로 남긴다).
- `dev.mysql.com` 은 `curl` 에 403 이다(요약 도구로는 열린다 · Connector/J 의 설정은 GitHub 의 `mysql/mysql-connector-j` 소스로 대조할 수 있다). `help.eclipse.org` · `openjdk.org` · `redis.io` · `jdbc.postgresql.org` · `www.postgresql.org` · `www.brendangregg.com` 은 `curl` 로 열린다.
- 판이 올라간 것: async-profiler 4.6(글은 4.5 로 못 박음) · JMH 는 여전히 1.37 이지만 `master` 의 샘플 코드는 2024-12 에 바뀌었다(샘플을 "그대로" 옮겼다는 문장은 태그와 `master` 를 둘 다 본다). 42-cold-start 가 JIT 워밍업 · JMH 를 다시 다루면 받아 둔 JMH 파일을 쓰면 된다.

### 다른 영역에 알릴 것 (묶음 08)

- 없음. (`continueBatchOnError` 와 `JMHSample` 을 `cs/` · `languages/` · `playground/` 에서 찾아보았다 — 앞의 것은 40 에만 있고, 뒤의 것은 38 과 `cs/language/22-ir-and-optimization` 의 정답 한 줄(`JMHSample_10_ConstantFold` 의 이름만 — 바뀐 샘플 코드에 기대지 않는다)에 있다.)

## 묶음 09 (41 ~ 45) — 기준 `b1132c30`

이 다섯 주제에도 `4-study.md` 가 없다 — 주제마다 세 파일을 보았다. 컨테이너에서 돌린 실험(JDK 21 · JDK 25 · PostgreSQL 17 · Redis · promtool)은 다시 돌리지 못해 출력의 합 · 비율 · 풀이를 다시 계산해 대조했다. 43 의 경보 규칙 시뮬레이션만은 글에 규칙과 창 계산식이 다 있어 작은 스크립트로 옮겨 다시 돌렸다(다섯 줄 모두 글의 표와 같다). 받은 원문은 저장소에 싣지 않았다.

### 41-autoscaling

본 것: `2-summary.md` 293줄 · `1-question.md` 19줄 · `3-answer.md` 85줄.

대조한 출처: 쿠버네티스 문서 "Horizontal Pod Autoscaling"(문서 저장소의 `horizontal-pod-autoscale.md` — "control loop that runs intermittently" · `--horizontal-pod-autoscaler-sync-period` · "0.1 by default" · 파드 수준 request 가 없고 request 없는 컨테이너가 있으면 "the autoscaler takes no action for that metric" · "assuming those pods were consuming 100% of the desired value in case of a scale down, and 0% in case of a scale up" · "If the new ratio reverses the scale direction, or is within the tolerance, the controller doesn't take any scaling action" · "the largest of the desired replica counts is chosen" · 일부 지표를 못 읽고 나머지가 축소를 가리키면 "scaling is skipped" · `cpu-initialization-period` "default: 5 minutes" · `initial-readiness-delay` "default: 30 seconds" · "This approximates a rolling maximum" · Default behavior 의 YAML 과 "4 pods or a 100% of the currently running replicas may at most be added every 15 seconds") · "HorizontalPodAutoscaler Walkthrough"(`AbleToScale` · `ScalingActive` · `ScalingLimited`) · SRE Workbook 11장 "Managing Load"("Using autoscaling to scale up is more important and less risky than using it to scale down" · "most autoscaler implementations are intentionally more sensitive to jumps in traffic than to drops" · Handling Unhealthy Machines 의 "autoscaling simply won't occur" 와 "Autoscale using a capacity metric as observed by the load balancer" · Setting Constraints 의 두 사례(CPU 를 헛쓰는 버그 · 막힌 의존성) · "Set a minimum and maximum bound for scaling, making sure that you have enough quota" · Kill Switches · "perform a detailed dependency analysis on your backend services before deploying your autoscaler" · "set your thresholds such that your system autoscales before load shedding kicks in") · kube-state-metrics `main` 의 `docs/metrics/workload/`(`kube_horizontalpodautoscaler_status_desired_replicas` · `kube_deployment_status_replicas_ready` 둘 다 STABLE). 다시 계산: 105 ÷ 70 = 1.5 → ceil(4 × 1.5) = 6 · 75 ÷ 70 = 1.07 · 121,180 ÷ 1,021,050 = 11.9% · 30,180 ÷ 121,180 = 24.9% · 379 ÷ 267 = 1.42 · 357 ÷ 257 = 1.39 · 1,200 ÷ 70 = 17.1 → 18 · 계단 7 → 10 → 15 → 22 는 ceil(n × 100 ÷ 70) 과 같다(5 → 7 은 급증이 창의 한가운데에서 시작돼 평균이 100% 에 못 미친 첫 계산이다 — 글에 시뮬레이터의 전체 코드가 없어 다시 돌리지는 못했다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:65(새 줄) | 질문정답 | 3절에 "줄이는 곳도 구간마다 다르다. 동기화 주기(`--horizontal-pod-autoscaler-sync-period`)와 스케일 업 정책·안정화는 HPA·클러스터 설정으로 줄이고, 스케줄 대기는 여유 노드를 두어 줄인다. 이미지 pull(이미지 크기)·런타임 시작·워밍업·readiness 통과는 애플리케이션과 이미지 쪽에서 줄인다." 를 더함 | 질문 2 가 "어느 구간이 HPA 설정으로, 어느 구간이 애플리케이션으로 줄일 수 있나"를 묻고 정답 2 가 이 갈래를 답하는데, 정리 글에는 구간의 그림만 있고 갈래가 없었다("여유 노드"는 정답에만 있었다) | 고침 |
| `2-summary.md`:161 | 이해 | "지연이 긴 루프에 큰 이득을 주면 진동한다." → "… 큰 이득(gain — 오차에 곱해 조정량을 정하는 배수)을 주면 진동한다." | 제어의 낱말 "이득"이 풀이 없이 한 번 나온다(읽는 사람은 "이익"으로 읽는다) | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 찾지 못했다(쿠버네티스 문서는 "v1.37 문서, 2026-10-01 열람"으로 못 박아 적었고, 가장 새 판 1.38 의 문서에서도 식 · 기본값 · Default behavior 가 그대로다. `tolerance` 필드의 "v1.33 도입 · v1.37 안정"은 묶음 07 이 33 에서 소스로 확인한 것과 같다). 질문의 글은 고치지 않았다.
- 알아 둘 것: 정답 파일 끝의 빈 `## 복습 기록` 절은 묶음 08 이 이미 제안으로 적었다(41 · 42 포함) — 다시 세지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 42-cold-start-and-scale-from-zero

본 것: `2-summary.md` 302줄 · `1-question.md` 19줄 · `3-answer.md` 86줄.

대조한 출처: AWS Lambda 문서 "Understanding the Lambda execution environment lifecycle"("In the Init phase, Lambda performs three tasks" · "The Init phase is limited to 10 seconds. If all three tasks do not complete within 10 seconds, Lambda retries the Init phase at the time of the first function invocation with the configured function timeout" · "The 10-second timeout doesn't apply to functions that are using provisioned concurrency, SnapStart, or Lambda Managed Instances … your initialization code can run for up to 15 minutes. The time limit is 130 seconds or the configured function timeout (maximum 900 seconds …), whichever is higher" · `INIT_REPORT Init Duration: … Phase: init Status: timeout` · "If the Init phase is successful, Lambda doesn't emit the INIT_REPORT log unless SnapStart or provisioned concurrency is enabled" · "the first two steps of downloading the code and setting up the environment are frequently referred to as a "cold start". You are charged for this time" · "Cold starts typically occur in under 1% of invocations. The duration of a cold start varies from under 100 ms to over 1 second" · after-restore 훅 "within the timeout limit (10 seconds). Otherwise, you'll get a SnapStartTimeoutException") · "Improving startup performance with Lambda SnapStart"("Firecracker MicroVM snapshot of the memory and disk state" · "Java 11 and later · Python 3.12 and later · .NET 8 and later" · "unique IDs, unique secrets, and entropy that's used to generate pseudorandomness" · "The state of connections … isn't guaranteed") · "Handling uniqueness"(Java 용 scanning tool) · "Understanding Lambda function scaling"("Concurrency = (average requests per second) * (average request duration in seconds)" · 100 req/s × 0.5초 = 50) · "Configuring provisioned concurrency"("incurs additional charges" · "Both of the Application Auto Scaling alarms use the average statistic by default. Functions that experience quick bursts of traffic might not trigger these alarms") · "Monitoring for Lambda SnapStart"(`@initDuration` 을 쓰는 예시 질의) · CloudWatch Logs "Supported logs and discovered fields"(Lambda 줄에 `@initDuration` 이 지금도 없다) · AWS Compute Blog 의 글("by Aakash Bhattacharya and Tian Wen on 07 AUG 2025") · 쿠버네티스 문서 "Images"("By default, the kubelet pulls images serially" · `serializeImagePulls` · `maxParallelImagePulls`) · "Configure Liveness, Readiness and Startup Probes"("a maximum of 5 minutes (30 * 10 = 300s)" · "the container is killed after 300s") · SRE 책 22장 "Slow Startup and Cold Caching"(초기화 · 첫 요청 때의 연결 · "Just-In-Time compilation, hotspot optimization, and deferred class loading") · JEP 483(Release 24 · "It starts in 4.486 seconds on JDK 23 and in 2.604 seconds on JDK 24 when using an AOT cache — also an improvement of 42%" · "All runs must use the same JDK release and be on the same hardware architecture … and operating system" · "A subsequent run may specify extra class-path entries, appended to the training class path" · "Class paths must contain only JAR files" · "All runs must have consistent module options on the command line" · "HotSpot, by default, issues a warning and ignores the cache") · JEP 514 · 515(둘 다 Release 25) · JEP 310(Release 10) · JEP 350(Release 13). 다시 계산: 73.621 ÷ 0.408 = 180 · 93.166 ÷ 0.388 = 240 · 79.3 ÷ 0.39 = 203 · 89.6 − 13.4 = 76 · (538 − 307) ÷ 538 = 43% · 200 × 0.25 = 50 · 80 × 0.25 = 20 · 30 × 2 = 60초.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:219 | 질문정답 | AOT 캐시의 조건에 "명령행의 모듈 옵션도 같아야 한다." 를 더함 | 질문 5 가 "훈련 실행과 운영 실행이 무엇을 맞춰야 하나"를 묻고 정답 5 가 "같은 모듈 옵션"까지 넷을 답하는데 정리 글에는 셋(JDK 릴리스 · 아키텍처와 OS · 클래스패스)만 있었다. JEP 483 "All runs must have consistent module options on the command line" — <https://openjdk.org/jeps/483> | 고침 |
| `2-summary.md`:147 | 이해 | "새 인스턴스가 필요한 비율 × 준비 시간 = 준비 중인 인스턴스 수다" → "새 인스턴스가 필요해지는 속도(초당 몇 대) × 준비 시간 = …" | Little's Law 의 도착률 자리인데 "비율"로 적혀 몫(ratio)으로 읽힌다. 같은 글 156줄이 "동시성 = 도착률 × 체류 시간"이라 적는다 | 고침 |
| `2-summary.md`:270 | 이해 | "캐시가 용량 캐시였다(22)" → "캐시가 용량 캐시(비면 예상 부하를 감당하지 못하는 캐시)였다(22)" | "용량 캐시"가 이 글에서 풀이 없이 한 번 나온다. 풀이는 22 의 정리 글 122줄("캐시가 비면 예상 부하를 감당하지 못한다")에서 옮겼다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 찾지 못했다. Lambda 문서는 그 사이 함수를 "Event Function"이라 부르기 시작했지만 글이 옮긴 수치 · 조건은 그대로다. 질문의 글은 고치지 않았다.
- 알아 둘 것: JEP 483 의 관련 JEP 목록에 "JEP 544: Ahead-of-Time Code Compilation"이 새로 달렸다(글은 483 · 514 · 515 만 다룬다 — 틀린 곳은 없어 더하지 않았다).

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 43-alerting-and-on-call

본 것: `2-summary.md` 311줄 · `1-question.md` 19줄 · `3-answer.md` 79줄.

대조한 출처: SRE 책 6장(표 6-1 의 세 줄 · "one person's symptom is another person's cause … Slow database reads are a symptom for the database SRE" · page 의 네 원칙 "Every time the pager goes off, I should be able to react with a sense of urgency … a few times a day" · "Every page should be actionable" · "If a page merely merits a robotic response, it shouldn't be a page" · "Pages should be about a novel problem or an event that hasn't been seen before" · "only worry about very definite, very imminent causes" · 각주 "Zero-redundancy (N + 0) situations count as imminent" · "When pages occur too frequently, employees second-guess, skim, or even ignore incoming alerts") · SRE 책 11장("Typical values are 5 minutes … and 30 minutes" · "at least 50% of SRE time into engineering: of the remainder, no more than 25% can be spent on-call" · "takes 6 hours. It follows that the maximum number of incidents per day is 2 per 12-hour on-call shift" · "a likely median value of 0" · 단일 사이트 "eight" · "number of daily tickets < 5, paging events per shift < 2" · "Misconfigured monitoring is a common cause of operational overload") · SRE Workbook 5장(표 5-4 "1,000 · 100% · 43 minutes" · 네 기준 · 방법 4 의 규칙 `> 36 * 0.001` 과 표 5-5 "Reset time: 58 minutes is still too long" · "make the short window 1/12 the duration of the long window" · 그림 5-6 의 풀이 · 표 5-8 · 방법 6 의 규칙(ticket 쪽 24h & 2h > 3 포함) · Low-Traffic Services 의 "if a system receives 10 requests per hour, then a single failed request results in an hourly error rate of 10%" 와 선택지 셋) · Prometheus 문서 "Alerting rules" · Alertmanager 문서 "Configuration"(`group_wait` 30s · `group_interval` 5m · `repeat_interval` 4h — 묶음 07 이 받아 둔 것). 다시 돌림: 글의 규칙 S1 · S4 · S6(page · ticket)과 창 계산식을 작은 스크립트로 옮겨 사건 다섯을 9일 구간 · 1분 해상도로 돌렸다 — 감지 · 해제 시각과 추가소모 · 총소모가 글의 표와 모두 같다(23.14% · 23.15% / 3.47% / 8.25% · 8.33% / 32.00% · 33.33% / 0.10%). promtool 실험은 다시 돌리지 못했다(읽어서 대조 — 10분 전면 장애 뒤 1시간 창이 1.44% 아래로 내려가는 때를 계산하면 끝난 뒤 약 59분이고, 글의 시뮬레이션 S4 는 +59m, promtool 은 3h8m 까지다). 30 ÷ 14.4 = 2.08일 · 14.4 × 1 ÷ 720 = 2%.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:58(새 줄) | 질문정답 | SRE 6장의 page 원칙에 "page는 새로운 문제, 곧 전에 본 적 없는 사건에 관한 것이어야 한다." 를 더함 | 질문 1 이 "SRE 6장이 page에 요구하는 성질"을 묻고 정답 1 이 넷("새로운 문제일 것" 포함)을 답하는데 정리 글에는 셋만 있었다. 원문 "Pages should be about a novel problem or an event that hasn't been seen before" — <https://sre.google/sre-book/monitoring-distributed-systems/> | 고침 |
| `2-summary.md`:162 · `3-answer.md`:63 | 사실 | "Workbook 표 5-5의 "Reset time: 58 minutes"와 같은 값이다." → "…와 같은 값이다(Workbook의 값은 번 36 규칙의 것이라 임계는 다르다)." (정답 7 에도 같은 괄호) | 표 5-5 는 방법 4 의 규칙 `job:slo_errors_per_request:ratio_rate1h{job="myjob"} > 36 * 0.001` 의 장단점 표다. 실험의 1h 단독 규칙은 14.4 라, 같은 조건의 값을 다시 얻은 것처럼 읽히던 것을 한정했다 — <https://sre.google/workbook/alerting-on-slos/> | 고침 |
| `2-summary.md`:199 | 이해 | "임박한 원인(디스크가 몇 시간 안에 참, N+0 중복도)" → "…(디스크가 몇 시간 안에 참, 여유가 0대인 N+0 상태 — 한 대만 더 빠져도 용량이 모자란다)" | "N+0 중복도"가 풀이 없이 한 번 나온다(영역의 다른 글에도 없다). SRE 6장 각주 "Zero-redundancy (N + 0) situations count as imminent" | 고침 |

- 문장 다듬기: 0줄.
- 낡음: 찾지 못했다(Prometheus 는 "3.15.0"으로 못 박은 실험이고, `keep_firing_for` 는 이름만 든다 — 묶음 07 이 33 에서 본 해소 조건과 어긋나는 문장이 없다). 질문의 글은 고치지 않았다.
- 알아 둘 것: Workbook 의 저트래픽 절은 실패 1건을 "1,000x burn rate"라 적는다(10% ÷ 0.1% 는 100 이다). 글은 이 수를 옮기지 않고 "바로 울린다"고만 적어 고칠 것이 없다.

갈래별 수 — 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 44-runbooks-and-operational-readiness

본 것: `2-summary.md` 246줄 · `1-question.md` 18줄 · `3-answer.md` 72줄.

대조한 출처: SRE 책 1장("recording the best practices ahead of time in a "playbook" produces roughly a 3x improvement in MTTR as compared to the strategy of "winging it."" · "the practiced on-call engineer armed with a playbook works much better") · SRE 책 32장("The objectives of the Production Readiness Review are as follows: Verify that a service meets accepted standards of production setup and operational readiness, and that service owners are prepared to work with SRE … Improve the reliability of the service in production, and minimize the number and severity of incidents that might be expected" · "Simple PRR Model, which is usually targeted at a service that is already launched" · 운영의 여섯 축 · 체크리스트 예 넷 · Early Engagement · Frameworks and SRE Platform) · SRE 책 부록 E("Monitoring the monitoring" · "How to detect when backends die, and what to do when they die") · SRE 책 15장("A monitoring failure (which usually implies manual incident discovery)") · SRE Workbook 8장("whenever an alert is created, a corresponding playbook entry is usually created" · "Details in playbooks go out of date at the same rate as production environment changes. For daily releases, playbooks might need an update on any given day" · "just one entry for all "RPC Errors High" alerts" · "at least decide with your team what minimal, structured details your playbooks must have, and try to notice when your playbooks have accumulated a lot of information beyond these structured details" · "If your playbooks are a deterministic list of commands … we recommend implementing automation" · "Just like new code, new alerts should be thoroughly and thoughtfully reviewed. Each alert should have a corresponding playbook entry" · 교대 시작 · 끝의 handoff · "After two months, Sara, Mike, and the SRE transfer shadowed … At three months, they became the primary on-call, with the Kirkland SREs as backup … Next, the Nooglers shadowed the more experienced, local SREs") · Alertmanager `template/default.tmpl`(`{{ define "slack.default.text" }}{{ end }}`) · kube-prometheus `manifests/kubernetesControlPlane-prometheusRule.yaml`(경보 63개에 `runbook_url` 63개) · PostgreSQL 10 릴리스 노트("Rename SQL functions, tools, and options that reference "xlog" to "wal"" · "Rename WAL-related functions and views to use lsn instead of location"). 실험(PostgreSQL 17.11 컨테이너)은 다시 돌리지 못했다 — 출력의 세 관찰(링크 없음 1 · 에스컬레이션 절 없음 1 · 실패한 SQL 2)을 출력 줄과 세어 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:112(새 문단) | 질문정답 | 5절의 머리에 "SRE 32장이 적는 PRR의 목표는 둘이다. (1) 서비스가 운영 설정·운영 준비의 기준을 만족하고, 서비스 소유자가 SRE와 함께 일할 준비가 됐는지 확인한다. (2) 운영에서 서비스의 신뢰성을 높이고, 예상되는 사고의 수와 심각도를 줄인다." 를 더함 | 질문 7 이 "PRR의 목표 두 가지"를 묻고 정답 7 이 이 둘을 답하는데, 정리 글에는 근거 목록의 "PRR 목표·단계"라는 말뿐이고 목표가 없었다. 원문은 위 "대조한 출처"의 32장 대목 — <https://sre.google/sre-book/evolving-sre-engagement-model/> | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음 · 이해: 찾지 못했다(PostgreSQL 은 "17.11"로 못 박은 실험이다). 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 45-chaos-and-resilience-testing

본 것: `2-summary.md` 219줄 · `1-question.md` 18줄 · `3-answer.md` 58줄.

대조한 출처: Principles of Chaos Engineering("Last Update: 2019 March" · "the discipline of experimenting on a system in order to build confidence in the system's capability to withstand turbulent conditions in production" · "Chaos verifies that the system does work, rather than trying to validate how it works" · "hardware failures like servers dying, software failures like malformed responses, and non-failure events like a spike in traffic or a scaling event" · 약점의 예 넷 "improper fallback settings … retry storms from improperly tuned timeouts … outages when a downstream dependency receives too much traffic … cascading failures when a single point of failure crashes") · Basiri 외 2016(arXiv 1702.05843 — "Chaos Monkey is only active during normal working hours so that engineers can respond quickly if a service fails due to an instance termination" · "we run Chaos Kong exercises at a cadence of once a month" · "Chaos Kong … simulate the failure of an entire Amazon EC2 region" · FIT · "We use SPS as our primary indicator of the overall health of the system" · "our confidence in the results of past experiments decreases over time") · AWS Well-Architected REL12-BP05 의 두 페이지(아래 표) · SRE 책 15장(Wheel of Misfortune) · kubectl `delete.go`("we convert --grace-period=0 into --grace-period=1. Users may provide --force to bypass this conversion"). 실험(Redis · JDK 컨테이너)은 다시 돌리지 못했다 — 뒤 절반의 합을 다시 더했다(727 · 0 / 721 · 723 — 글과 같다). 떨어진 두 구간의 값 여덟(15 · 44 · 17 · 43 · 27 · 31 · 33 · 24)은 "15~44" 안이다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:41 | 이해 | "*대조군·실험군*: 같은 조건에서 장애를 넣은 쪽과 넣지 않은 쪽." → "…장애를 넣지 않은 쪽(대조군)과 넣은 쪽(실험군)." | 낱말의 차례(대조군 · 실험군)와 풀이의 차례(넣은 쪽 · 넣지 않은 쪽)가 엇갈려, 차례대로 읽으면 대조군이 장애를 넣은 쪽이 된다. 같은 글 68줄이 "대조군: `redis-a`(장애 없음). 실험군: `redis-b`"라 적는다 | 고침 |
| `2-summary.md`:216 | 낡음 | REL12-BP05 의 근거 줄에 "이 백서 쪽 페이지에는 지금 "This whitepaper is for historical reference only"라는 안내가 붙어 있고, 같은 항목의 새 글은 Well-Architected Framework 쪽에 있다(안티패턴 둘은 새 글에도 그대로 있다) <https://docs.aws.amazon.com/wellarchitected/latest/framework/rel12-bp05.html>" 를 더함 | 글이 건 Reliability Pillar 쪽 주소는 아직 열리지만 머리에 "This whitepaper is for historical reference only and will be deprecated in the future. All updated guidance and best practices now live in the Well-Architected Framework whitepaper."가 붙었다. Framework 쪽 글의 안티패턴 "Teams document recovery procedures but never exercise them" · "Exercises exclude business decision-makers and involve only technical staff"는 글이 옮긴 둘과 같은 뜻이다. 게임 데이의 뜻풀이("a simulated failure in a production-like environment, using the same people and procedures")도 글과 어긋나지 않는다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 질문정답: 찾지 못했다. 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 09 의 합

- 읽은 줄: 1,844줄(다섯 주제 × 세 파일).
- 고친 것: 사실 1 · 질문정답 4 · 낡음 1 · 이해 5 · 문장 0줄. 제안 0 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 한 곳도 고치지 않았다. 정답의 글은 43 의 한 줄만 고쳤고 나머지는 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 10 · 10 · 9 · 9)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 09 뒤)

- 이 묶음도 틀린 수치는 없었다. 찾은 것은 **정답에만 있는 답**(넷 — "두 가지" · "네 성질"처럼 수를 세어 묻는 질문은 정리 글에서 그 수만큼 찾아 본다)과 **풀이 없이 한 번 나오는 낱말**(이득 · 용량 캐시 · N+0)이다.
- "외부 문서의 값과 같다"는 문장은 그 값이 나온 조건(규칙의 임계 · 창)까지 원문에서 본다 — 43 의 58분은 값은 같고 임계가 달랐다.
- 규칙과 계산식이 글에 다 있는 시뮬레이션은 작은 스크립트로 옮겨 다시 돌릴 수 있다(43 의 표는 그렇게 대조했다). 전체 코드가 없는 것(41 의 HPA 시뮬레이터)은 계단 · 비율만 다시 계산한다.
- AWS Well-Architected 의 `reliability-pillar/` 주소는 "historical reference only" 안내가 붙었다. 새 글은 `framework/` 아래에 있고 주소의 꼴이 다르다(`rel12-bp05.html` — 목차 `toc-contents.json` 에서 찾는다). 46-disaster-recovery 가 같은 백서를 걸었으면 같이 본다.
- `docs.aws.amazon.com` · `sre.google` · `openjdk.org` · `principlesofchaos.org` · `arxiv.org` 는 `curl` 로 열린다. Lambda 문서는 함수를 "Event Function"이라 부르기 시작했다(글의 낱말을 고칠 일은 아니다).

### 다른 영역에 알릴 것 (묶음 09)

- 없음. (`wellarchitected/latest/reliability-pillar` 주소를 `cs/` · `playground/` · `languages/` · `history/` 에서 찾아보았다 — reliability 의 45 에만 있다.)

## 묶음 10 (46 ~ 50) — 기준 `a2104013`

이 다섯 주제에도 `4-study.md` 가 없다 — 주제마다 세 파일을 보았다. 컨테이너에서 돌린 실험(PostgreSQL 17.11 · JDK 21 · Erlang/OTP 27 · Envoy 1.35.13)은 다시 돌리지 못해 출력의 합 · 차 · 풀이를 다시 계산해 대조했다. 50 의 레지스트리 TTL 시뮬레이션은 규칙이 글에 다 있어 손으로 다시 셌다. 받은 원문은 저장소에 싣지 않았다.

### 46-disaster-recovery

본 것: `2-summary.md` 285줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

대조한 출처: AWS 백서 "Disaster Recovery of Workloads on AWS"("Publication date: February 12, 2021" · "High availability … focuses on components of the workload, whereas disaster recovery focuses on discrete copies of the entire workload" 절의 "a point-in-time backup is also required as part of a DR strategy" · BCP 절의 RTO "the maximum acceptable delay between the interruption of service and restoration of service" · RPO "the maximum acceptable amount of time since the last data recovery point" · 급여 시스템 예 · "If the cost of the recovery strategy is higher than the cost of the failure or loss, the recovery option should not be put in place unless there is a secondary driver such as regulatory requirements" · "you should use only data plane operations as part of your failover operation. This is because the data planes typically have higher availability design goals than the control planes" · 가중치 변경 "be aware this is a control plane operation" · Detection 절의 "If your recovery time objective is one hour, then you need to detect the incident, notify appropriate personnel, engage your escalation processes, evaluate information …, declare a disaster and recover within an hour" 와 "failing over when there is no need to can in itself introduce availability risks" · Testing 절의 "the only error recovery that works is the path you test frequently" · "Manage configuration drift at the DR Region" · AWS Config · CloudFormation) · AWS 백서 "AWS Fault Isolation Boundaries"(아래 표) · AWS Well-Architected Framework "Definitions"("Workload: A set of components that together deliver business value") · PostgreSQL 17 문서 26.2.5("asynchronous by default" · "typically under one second") · 26.2.8("The amount of data loss is proportional to the replication delay at the time of failover" · "written to the write-ahead log on disk of both the primary and standby server") · 26.2.8.4("Such transaction commits may never be completed if any one of the synchronous standbys should crash") · 27.2 의 `SyncRep`("Waiting for confirmation from a remote server during synchronous replication") · `pg_stat_replication` 의 지연 열 풀이 · `wal_sender_timeout`("The default value is 60 seconds") · SRE 책 26장("No one really wants to make backups; what people really want are restores") · Fowler "BlueGreenDeployment"(1 March 2010 · "this allows you to test your disaster-recovery procedure on every release"). 다시 계산: 1,220 − 580 = 640 · 26.110 − 22.889 = 3.221초 · 0.5초당 +63 · +64(동기) 와 +73 ~ +109(비동기).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:176 · `3-answer.md`:71 | 낡음 | "(AWS 백서 "AWS Fault Isolation Boundaries" 부록 B)" → "(… 의 "Partitional services best practices" 절 — 2026-10-29 개정 전에는 부록 B <주소>)" (정답 7 에도 같은 가리킴) | 백서의 "Document revisions" 에 "Major revision … Restructured the global services best practices. October 29, 2026" 이 붙었고 지금 목차에 부록이 없다. 글이 옮긴 대목("A non-statically stable design would be to update the value of a Route 53 resource record using the ChangeResourceRecordSets API, change the weight of a weighted record, or create new records to perform failover. These approaches depend on the Route 53 control plane")은 지금 "Partitional services best practices" 쪽에 있다 — <https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/partitional-services-best-practices.html>. 개정 전 자리가 부록 B 였다는 것은 보존된 옛 페이지(2025-10 갈무리)의 같은 문장으로 확인했다 | 고침 |
| `2-summary.md`:15 | 이해 | "가용성은 작업의 **구성 요소**를" → "가용성은 작업(workload — 함께 하나의 서비스를 이루는 구성 요소의 묶음)의 **구성 요소**를" | 백서의 workload 를 옮긴 "작업"이 풀이 없이 나와 "일 하나"로 읽힌다(이 영역의 다른 글에는 이 뜻의 "작업"이 없다). Well-Architected "Definitions" 의 뜻풀이 — <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html> | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 질문정답: 찾지 못했다. 백서의 그림 6 은 그림 파일이라 글자로 대조하지 못했고 묶음 05 가 25 에서 그림으로 본 값(시간 · 수십 분 · 분 · 실시간)과 같다. 질문의 글은 고치지 않았다.
- 알아 둘 것: 개정된 Fault Isolation Boundaries 백서는 "In December 2025, we announced that Route 53 supports a standby control plane endpoint in us-west-2" 를 적는다. 글의 문장("레코드 값 · 가중치를 API 로 바꾸는 것은 제어 플레인 작업이다")은 그대로 맞아 더하지 않았다. 같은 백서는 ARC 에 "Region switch"를 더해 적는다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 47-server-design-antipatterns

본 것: `2-summary.md` 218줄 · `1-question.md` 19줄 · `3-answer.md` 75줄.

대조한 출처: 저장소의 원본 `cs/systems/server-design/11-antipatterns.md`(항목 29개의 번호와 이름 · 묶음의 수 4 · 5 · 7 · 5 · 8 · 17번의 그림 "DB 락 / 리더 선출") · PostgreSQL 17 문서 "System Administration Functions"(`pg_try_advisory_lock`: "Obtains an exclusive session-level advisory lock if available. This will either obtain the lock immediately and return true, or return false without waiting") · JDK 21 API `Executors.newFixedThreadPool`("a fixed number of threads operating off a shared unbounded queue") · `ThreadPoolExecutor.CallerRunsPolicy`("unless the executor has been shut down, in which case the task is discarded"). 다시 계산: 0.999^5 = 0.99501 · 3 × 3 × 3 = 27 · 2대 × 70% → 140% · (N−1)/N = 67% · 75%. 실험(PostgreSQL 17.11 · JDK 21)은 다시 돌리지 못했다 — 출력의 지급 행 수(3 · 3 / 1 · 3 / 1 · 1)를 관찰 · 정답 4 의 표와 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:96 | 질문정답 | 관찰 3 에 "단, 실행 기록과 지급이 한 트랜잭션일 때의 이야기다. 따로 커밋하면 기록만 남기고 지급 전에 죽은 회차는 다시 실행되지 않고(누락), 지급한 뒤 기록 전에 죽으면 다음 인스턴스가 또 지급한다(중복)." 를 더함 | 질문 6 이 "그렇지 않으면 무엇이 깨지나"를 묻고 정답 6 이 누락 · 중복 둘을 답하는데, 정리 글에는 "한 트랜잭션"이라는 말뿐이고 깨지는 것이 없었다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음 · 이해: 찾지 못했다. 질문의 글은 고치지 않았다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 48-performance-and-stability-antipatterns-in-code

본 것: `2-summary.md` 302줄 · `1-question.md` 17줄 · `3-answer.md` 59줄.

대조한 출처: Microsoft Learn "Performance antipatterns for cloud applications"(표의 열 항목과 한 줄 풀이 · "Last updated on 2026-02-03" 이 지금도 그대로) · "Improper Instantiation"("intended to be instantiated once and reused throughout the lifetime of an application" · "the web server might exhaust the number of available sockets") · "Extraneous Fetching"("This is often a result of overcompensating for the Chatty I/O antipattern" · "showing 20 at a time") · "Busy Front End"("asynchronous work on a large number of background threads can starve other concurrent foreground tasks of resources") · pragprog.com 의 책 목차(4장의 열두 항목이 글의 차례와 같다) · 출판사 발췌 PDF(P1.0 — "Integration points are the number-one killer of systems. … Every socket, process, pipe, or remote procedure call can and will hang" · 1968년의 "software crisis") · JDK 21 API `HttpClient`("An HttpClient instance typically manages its own pools of connections … Connection pools are typically not shared between HttpClient instances. Creating a new client for each operation, though possible, will usually prevent reusing such connections" · `close()` Since 21) · jdk21u `ServerConfig.java`(`DEFAULT_MAX_IDLE_CONNECTIONS = 200` · `sun.net.httpserver.nodelay`) · connect(2)("all port numbers in the ephemeral port range are currently in use"). 실험(JDK 21 컨테이너)은 다시 돌리지 못했다 — 출력의 합(ESTABLISHED + TIME_WAIT = 219 · 300)과 범위(스레드 513 ~ 900 · TIME_WAIT 19 ~ 140)를 관찰 · 정답 2 의 표와 대조했고, 300ms × 2 − 0.5초 = 0.1초를 다시 계산했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:174 | 이해 | "필요 스레드 ≈ 도착률 × 대기 시간" → "필요 스레드 ≈ 도착률 × 스레드 하나가 요청에 묶여 있는 시간(체류 시간)" | Little 의 법칙의 시간 항은 시스템 안에 머무는 시간 전체다. "대기 시간"으로 적으면 큐에서 기다린 시간만으로 읽힌다. 이 글이 가리키는 21 의 정리 글이 "동시 건수 = 도착률 × 체류 시간"이라 적는다 | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 질문정답 · 낡음: 찾지 못했다. 질문의 글은 고치지 않았다.
- 알아 둘 것: Slow Responses · Self-Denial · Dogpile 의 원문 정의는 글이 스스로 `[?]` 로 적어 두었다(책 본문은 발췌에 없다) — 새로 세지 않았다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 49-steady-state-fail-fast-and-supervision

본 것: `2-summary.md` 349줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

대조한 출처: pragprog.com 의 책 목차(5장의 열두 항목) · Armstrong 2003 박사 논문(목차 "4.3 Error handling philosophy · 4.3.1 Let some other process fix the error · 4.3.2 Workers and supervisors · 4.4 Let it crash") · Erlang/OTP `supervisor` 문서("if more than MaxR restarts occur within MaxT seconds, the supervisor terminates all child processes and then itself. The termination reason for the supervisor itself in that case will be shutdown. intensity defaults to 1 and period defaults to 5" · restart "defaults to permanent" · `rest_for_one` 의 뜻 — 지금 열리는 문서는 stdlib 8.1.3 이고 글이 못 박은 8.1 과 이 대목이 같다) · SRE 책 7장("the set of machines that still needed to be Diskerased was (correctly) empty. Unfortunately, the empty set was used as a special value, interpreted to mean "everything."" · "sent almost all the machines we have in all colos to Diskerase" · "Within minutes … wiped the disks on all machines in our CDN" · "the only effect visible externally was a slight increase in latency" · "the better part of two days reinstalling" · "adding more sanity checks—including rate limiting—into our automation, and making our decommission workflow idempotent") · 쿠버네티스 문서 "Pod Lifecycle"("exponential backoff delay (10s, 20s, 40s, …), that is capped at 300 seconds (5 minutes). Once a container has executed for 10 minutes without any problems, the kubelet resets the restart backoff timer" · 닻 `#restart-policy` 는 지금 제목 "Container restarts"에 그대로 붙어 있다). 다시 계산: swallow — 30 → −1,000,000 뒤 +10 × 6 = −999,940 · 음수로 나간 횟수 1 + 6 = 7 / crash — 30 + 6 × 10 = 90 / Governor 주석의 "10대 중 3대까지"(n − 1 < 0.7n 이 처음 참이 되는 n = 3). 실험 1(OTP 27)은 다시 돌리지 못했다 — pid 의 차례(84 → 87 · 93 그대로 · 98 → 100 → 102)를 관찰 · 정답과 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:171 · `1-question.md`:6 | 이해 | "요청 30만 건마다 기록 한 줄(을 남긴다)." → "요청 30만 건이 들어오고, 건마다 기록 한 줄을 남긴다." | 앞 문장은 "30만 건에 한 줄"로 읽힌다. 실험은 30만 건이 건마다 한 줄을 남겨 무한 리스트에 300,000건이 쌓인 것이다(출력 "요청 300000건 뒤 남은 기록 300000건"). 질문 2 는 글자대로 읽으면 요청의 수가 없어 "몇 건을 남기나"에 답할 수 없다 — 그래서 질문의 글도 같은 낱말만 고쳤다(묻는 것 · 번호는 그대로) | 고침 |
| `2-summary.md`:15 | 이해 | "… 노트에 있다." 뒤에 "남은 하나(Decoupling Middleware)는 이 노트에서 다루지 않는다." 를 더함 | 5장의 항목은 열둘인데 "이 노트의 여섯"과 "앞 노트의 다섯"을 더하면 열하나라 수가 맞지 않았다. Decoupling Middleware 는 `cs/` 의 어느 글에도 없다(찾아봄) | 고침 |
| `2-summary.md`:5 ~ 12 | 구조 | "해결하는 문제"의 머리가 "네 가지 습관"(Steady State · Fail Fast · Let It Crash · Governor)만 그리는데 글은 여섯(Handshaking · Test Harness 포함)을 다룬다. 머리 그림에 두 줄을 더하거나 "네 가지 습관과 그것을 시험 · 조율하는 둘"로 나누는 안 | 제목 줄과 첫 그림에 걸려 있어 고치지 않았다 | 제안 |

- 문장 다듬기: 0줄.
- 사실 · 질문정답 · 낡음: 찾지 못했다(쿠버네티스 문서에 `KubeletCrashLoopBackOffMax` · `ReduceDefaultCrashLoopBackOffDecay` 게이트 절이 있지만 기본 동작의 수 10s · 300s · 10분은 그대로다).

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 50-sidecar-ambassador-and-service-mesh

본 것: `2-summary.md` 357줄 · `1-question.md` 18줄 · `3-answer.md` 72줄.

대조한 출처: Burns · Oppenheimer 2016(사이드카의 "logsaver" 와 git 저장소에서 주기적으로 동기화하는 컨테이너 · 앰배서더의 twemproxy 와 "connecting to a single server on localhost" · 어댑터의 같은 감시 인터페이스 · "containers on the same machine share the same localhost") · Azure "Sidecar pattern"("Low latency: The sidecar's proximity to the primary application minimizes communication latency") · "Ambassador pattern"("an out-of-process proxy that's colocated with the client" · "the ambassador could handle retries, but that approach might not be safe unless all operations are idempotent" · "include HTTP request headers to opt out of retry or specify the maximum number of times to retry") · microservices.io 의 다섯 글(Eureka 와 Ribbon · "ELB also functions as a Service Registry" · "The client must typically periodically renew its registration" · Registrator · "Clustering frameworks such as Kubernetes and Marathon" · Service Template 의 "copy/paste programming") · 쿠버네티스 문서 "Sidecar Containers"("active by default since Kubernetes v1.29" · started 와 `startupProbe` · "shut down in the opposite order of their appearance in the Pod specification") · 기능 게이트 `SidecarContainers`(alpha 1.28 · beta 1.29 · stable 1.33) · "Termination of Pods"("the containers in the Pod receive the TERM signal at different times and in an arbitrary order") · Istio "Traffic Management"("The default retry behavior for HTTP requests is to retry twice" · "25ms+") · VirtualService 레퍼런스(기본 정책 · "If 0, retries will be disabled. The maximum possible number of requests made will be 1 + attempts") · MeshConfig 레퍼런스(`holdApplicationUntilProxyStarts` "Default value is 'false'") · Istio 소스 `pilot/pkg/networking/core/route/retry/retry.go` · Envoy `route_components`("num_retries … defaults to 1") · Envoy 라우터 필터 문서. 다시 셈: 실험 1 의 3 × 3 = 9(#7 ~ #15) · 실험 2 — B 로 가는 호출은 300ms 마다(t = 100 + 300k), B 가 죽은 t = 2000 뒤 TTL 3초면 t = 2200 ~ 4000 의 7건, TTL 10초면 t = 2200 ~ 10900 의 30건(글의 출력과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:69 | 사실 | 기본 정책 풀이 뒤에 "(MeshConfig 문서와 Istio 소스의 기본값에는 `retriable-status-codes`가 하나 더 붙어 있다. 재시도할 상태 코드를 정책이나 헤더로 따로 지정했을 때만 듣는 조건이다. 1.24부터는 기본 정책에 지정된 코드가 없어 이 조건이 더하는 재시도가 없다. 1.23까지는 503이 지정돼 있어 503 응답도 기본으로 재시도했다 — 1.24 변경 기록 <https://istio.io/latest/news/releases/1.24.x/announcing-1.24/change-notes/>.)" 를 더함 | 글이 옮긴 VirtualService 레퍼런스는 넷("connect-failure,refused-stream,unavailable,cancelled")만 적지만, MeshConfig 레퍼런스의 `defaultHttpRetryPolicy` 는 "connect-failure,refused-stream,unavailable,cancelled,retriable-status-codes" 라 적고 소스의 `defaultRetryOn` 도 그 다섯이다(1.24 부터 기본 정책에 `RetriableStatusCodes` 는 비어 있다. `release-1.23` 의 소스는 `RetriableStatusCodes: []uint32{http.StatusServiceUnavailable}` 이고, 1.24 변경 기록이 "Fixed default retry policy to exclude retries on 503 which is potentially unsafe for idempotent requests. This behavior can be temporarily reverted with EXCLUDE_UNSAFE_503_FROM_DEFAULT_RETRY=false" 라 적는다 — 처음 더한 문장은 판을 가리지 않아 1.23 까지의 동작과 어긋나서 판을 밝혔다). Envoy 문서: "retriable-status-codes: Envoy will attempt a retry if the upstream server responds with any response code matching one defined in either the retry policy or in the x-envoy-retriable-status-codes header" — <https://istio.io/latest/docs/reference/config/istio.mesh.v1alpha1/> | 고침 |

- 문장 다듬기: 0줄.
- 질문정답 · 낡음 · 이해: 찾지 못했다(Istio 의 지금 판은 1.32 이고 글은 "2026-10-01 latest 문서 기준"으로 못 박았다 — 옮긴 문장이 지금도 같다). 질문의 글은 고치지 않았다.
- 알아 둘 것: 쿠버네티스 문서는 파드 종료의 풀이를 "Pod Lifecycle"에서 따로의 글 "Termination of Pods"(`/docs/concepts/workloads/pods/pod-termination/`)로 옮겼다. 이 글은 문서의 이름만 들어 고칠 곳이 없다.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 10 의 합

- 읽은 줄: 1,964줄(다섯 주제 × 세 파일).
- 고친 것: 사실 1 · 질문정답 1 · 낡음 1 · 이해 4 · 문장 0줄. 제안 1 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 49 의 질문 2 한 곳만 고쳤다(읽히는 뜻이 실험과 달랐다). 정답의 글은 46 의 한 줄만 고쳤고 나머지는 모두 `2-summary.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 10 · 8 · 9 · 9)와 파일 목록이 그대로다.

### 다음 묶음이 알아야 할 것 (묶음 10 뒤)

- AWS 백서 "AWS Fault Isolation Boundaries"는 2026-10-29 에 크게 고쳐져 부록 A · B 가 없어졌다(내용은 "Global services best practices" 아래 세 절로). 51-cells-stamps-and-blast-radius 가 이 백서나 "static stability"를 걸었으면 절의 이름을 지금 목차(`toc-contents.json`)와 대조한다.
- 쿠버네티스 문서의 파드 종료 풀이는 "Termination of Pods"라는 따로의 글로 옮겨졌다(옛 닻 `#pod-termination` 을 건 글이 있으면 본다).
- 같은 제품의 문서 둘이 같은 기본값을 다르게 적는 일이 있다(Istio 의 VirtualService 와 MeshConfig) — 기본값은 소스의 상수까지 본다.
- "N 건마다 한 줄"처럼 수와 "마다"가 붙은 실험 조건 문장은 출력의 수와 맞는지 읽어 본다.
- `learn.microsoft.com` · `istio.io` · `envoyproxy.io` · `microservices.io` · `pragprog.com`(발췌 PDF 는 `media.pragprog.com`) · `erlang.org` · `usenix.org` 는 `curl` 로 열린다.

### 다른 영역에 알릴 것 (묶음 10)

- 없음. (Fault Isolation Boundaries 백서와 `retriable-status-codes` · `defaultHttpRetryPolicy` 를 `cs/` · `playground/` · `languages/` · `history/` 에서 찾아보았다 — reliability 의 46 과 50 에만 있다.)

## 묶음 11 (51 ~ 53) — 기준 `8777a3d8`

이 묶음의 세 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 이 영역의 마지막 묶음이다.

### 51-cells-stamps-and-blast-radius

본 것: `2-summary.md` 253줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

대조한 출처: AWS Well-Architected 백서 "Reducing the Scope of Impact with Cell-Based Architecture" — 지금 목차(`toc-contents.json`)의 절 이름이 글이 든 것(What is a cell-based architecture · Control plane and data plane · Cell partition · A warning for all mapping approaches · About resilience of the cell router · Cell sizing · Cell placement · Cell migration · Cell deployment · Best practices)과 같고, "Document history"는 "Initial publication … September 20, 2023" 한 줄뿐이다(고쳐지지 않았다). 본문의 "If a workload uses 10 cells to service 100 requests, when a failure occurs in one cell, 90% of the overall requests would be unaffected" · "the thinnest possible layer" · "it has the same 30 hosts" · "control planes are designed to fail rather than corrupt or provide incorrect information (CP in the CAP theorem), while data planes generally prefer AP" · "Routes to cells are loaded into memory from an S3 bucket" · "the only component that has the shared state of all cells is the cell router. It presents itself as a single point of failure" · Cell sizing 의 세 힘과 "with 100 each one has 1%" · Cell migration 의 네 단계(Clone · Flip · Redirect · Forget)와 "Cells should not share state or components between cells" · 재정의 표("except for full mapping, which natively provides this support") · 토큰 버킷 · "deploy in waves, cell by cell or set of cells" · Best practices 의 넷 · 서론의 "For more than a decade". Builders' Library "Workload isolation using shuffle-sharding"("everything and everyone" · 28 · "1/28th. That's 7 times better" · 2048 · four · "730 billion" · "no customer domain will ever share more than two virtual name servers" · "If the requestors are fault tolerant and can work around this (with retries for example)" · "special dedicated attack capacity" — 지금은 `builder.aws.com` 으로 넘어가고 `curl` 로 본문이 열린다). Azure "Deployment Stamps pattern"("stamp, or sometimes a service unit, scale unit, or cell" · deployment rings · "implicitly shard" · "deploy at least two stamps" · "proactively deploy more stamps to direct new tenants to them" · 리전 장애의 영향 · 라우팅 서비스를 여러 리전에) · "Geode pattern". 다시 셈: 실험 1 의 세 줄이 저마다 999 로 더해진다 · 셔플 2대의 기대 비율(전부 1/28 · 일부 12/28 = 42.9% · 무관 15/28 = 53.6%)과 16대 · 4대의 무관 C(12,4)/1820 = 27.2% 가 출력(43.5% · 54.0% · 26.1%)과 맞는다 · 모듈로 10 → 11 의 옮김 10/11 = 90.9% · Zipf(s=1.1) 1,000개의 1위 몫 약 17.9% · (100 − 17.9)/10 = 8.2%. JDK 21 실험은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:113 | 이해 | "작업자 수가 같다면 k가 클수록 '전부 겹칠 확률'은 줄고 …" → "작업자 수가 같다면 k가 작업자 수의 절반을 넘지 않는 범위에서 k가 클수록 '전부 겹칠 확률'은 줄고(조합의 수 C(n,k)는 k가 n의 절반일 때 가장 크고(n이 홀수면 절반 양옆의 두 정수에서 같다), 그보다 크면 다시 준다 — 8대면 C(8,4)=70, C(8,6)=28) …" | 전부 겹칠 확률은 1/C(n,k) 인데 C(8,k) 는 8 · 28 · 56 · 70 · 56 · 28 · 8 이다. k 가 절반을 넘으면 조합이 줄어 확률이 다시 는다 — "클수록 준다"는 절반까지만 맞다(셈) | 고침 |
| `2-summary.md`:128 | 질문정답 | "Best practices" 풀이 끝에 "백서의 'Best practices'는 넷이다. 나머지 둘은 지금의 스택을 '셀 0'으로 보고 그 앞에 라우터를 붙여 트래픽을 조금씩 나누라는 것과, 셀의 고장 모드 분석(failure mode analysis)을 하라는 것이다 — 셀을 이루는 구성 요소마다 부분·전체 고장의 영향을 적고 다른 셀에 번지지 않는지 확인한다." 를 더함 | 정답 10 의 넷째(고장 모드 분석)가 정리 글에 없었다. 백서 "Best practices": "Perform a failure mode analysis of your cell … analyze which services make up your cell and what is the effect of each component failing partially or completely and make sure that other cells are not impacted" — <https://docs.aws.amazon.com/wellarchitected/latest/reducing-scope-of-impact-with-cell-based-architecture/best-practices.html> | 고침 |

- 문장 다듬기: 0줄.
- 사실 · 낡음: 찾지 못했다. 근거 목록의 "(현재 builder.aws.com으로 이동, 본문은 web.archive.org 사본으로 확인)"은 글을 쓸 때 확인한 길을 적은 것이라 그대로 두었다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 52-reliability-symptom-index

본 것: `2-summary.md` 635줄 · `1-question.md` 19줄 · `3-answer.md` 102줄.

대조한 것: 표의 leaf 가리킴 `NN-k` 337곳을 하나씩 그 노트의 「장애 시나리오와 대처」 k번 제목과 나란히 놓고 읽었다 — 없는 번호가 없고, 줄의 증상과 제목이 모두 맞물린다. 문구의 출처: Envoy v1.35.0 `router.cc`("upstream request timeout" · "upstream connect error or disconnect/reset before headers. ") · Resilience4j v2.4.0 의 세 예외 문구 · HikariCP 6.3.0 `HikariPool.java`(" - Connection is not available, request timed out after ") · PostgreSQL REL_17_STABLE `proc.c`("sorry, too many clients already") · Connector/J release/9.x `PacketTooBigException.0` · jdk21u `Bits.java` · `universe.cpp`("Java heap space" · "Metaspace" · "GC overhead limit exceeded") · `ThreadPoolExecutor.java`(" rejected from ") · `ResponseTimerEvent.java`("request timed out" · "HTTP connect timed out") · Kubernetes v1.34.0 `cronjob/utils.go`(`TooManyMissedTimes`) · `prober.go`("%s probe failed: %s") · `kuberuntime_manager.go`. SRE 책 1장("roughly 70% of outages are due to changes in a live system") · 22장(스레드 고갈 · 파일 디스크립터 부족이 헬스체크 실패로). 원본 플레이북의 A-1 · A-5 · B-3 · D-1 · G 문장. 다시 셈: 4³ = 64 · 1 − 0.99¹⁰⁰ = 63% · 0.999⁵ = 99.5% · 5% 구간을 2배 빠르게 = 2.5%. JDK 21 실행 확인 둘은 다시 돌리지 못해 코드와 출력을 읽어 대조했다(`awk` 가 잡는 칸이 `Thread.print` 의 꼴과 맞는다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:256 | 이해 | "배포 직후 오류율이 꺾였는데 원인 분석만 한 시간" → "배포 직후 오류율이 올랐는데 원인 분석만 한 시간" | "꺾였는데"는 오류율이 내려갔다는 뜻으로 읽힌다. 가리키는 leaf 26-1 의 현상은 "배포 직후 오류율이 올랐는데 담당자가 로그를 한 시간째 읽고 있다"다 | 고침 |
| `2-summary.md`:421 | 이해 | "C-1·C-2 부하 쏠림·핫스팟 → §2 마지막 줄" → "§2 첫 표의 마지막 줄" | §2 에는 표가 넷이고 §2 의 마지막 줄은 마이크로벤치 줄이다. 핫스팟 줄(한 셀 · 한 샤드 · 한 파티션만 느림)은 첫 표의 마지막 줄이다 | 고침 |
| `2-summary.md`:584 | 질문정답 | 장애 3 의 대처 "참이면 RSS vs 힙, NMT diff. 거짓이면 종료 직전 로그와 `/proc/1/cmdline`." → 참일 때 `MaxDirectMemorySize` 를 다른 메모리의 몫을 남기고 컨테이너 한도 안쪽으로 두는 것 · 거짓일 때 exec 형식으로 바꾸는 것(`--init` 만으로는 모자란다) · 유예를 거꾸로 셈해 잡는 것(14-4)을 풀어 씀 | 질문 4 가 "각 경우의 원인 · 대처"를 묻고 정답이 이 셋을 답으로 드는데 정리 글의 대처에는 확인할 것만 있었다. 내용은 leaf 37-2 · 14-2 · 14-4 의 대처에서 왔다 | 고침 |
| `3-answer.md`:49 | 사실 | 정답 4 의 대처 "exec 형식 ENTRYPOINT·`exec java`·`--init`" → "… `exec java`(`--init`만으로는 `sh` 아래의 앱에 신호가 닿지 않음)" | 원인이 "`sh`가 PID 1"인 경우의 대처인데 init 은 바로 아래 자식(`sh`)에게만 신호를 넘긴다. tini README: "By default, Tini only kills its immediate child process" — <https://github.com/krallin/tini#process-group-killing>. Docker 는 `-g` 없이 `init -- 명령` 으로 띄운다(moby v28.0.0 `daemon/oci_linux.go`). 자식에게만 SIGTERM 을 넘기는 작은 init 으로 다시 해 보니 `sh -c 'app'` 의 앱은 신호를 받지 못했고 `sh -c 'exec app'` 은 받았다(dash) | 고침 |
| `2-summary.md`:254 | 구조 | "배포 직후 캐시 값 역직렬화 실패" 줄은 첫 진단 칸에 다른 영역의 색인으로 가는 링크만 있다. 첫 진단 한 가지(캐시에 든 값의 형식 판과 새 코드가 읽는 판)를 적고 링크는 leaf 칸으로 옮기는 안 | 표의 칸 뜻에 걸려 고치지 않았다 | 제안 |

- 문장 다듬기: 0줄.
- 문구 사전의 문구는 모두 판을 못 박은 소스의 글자와 같다. 낡음은 찾지 못했다.
- 알아 둘 것: 질문 8 의 "각 대처"는 정리 글의 표에 없고 leaf 에 있다. 정리 글이 "대처 · 재현 실험 · 진단 명령은 그쪽이 정본"(적용 5)이라 밝히고 표의 "흔한 원인" · "첫 진단" 칸에서 대처가 따라 나와 고치지 않았다. 정답 6 의 "+Inf 버킷이면 두 번째로 높은 경계값"은 정리 글에 없는 덧붙임이지만 질문의 답(원인과 첫 진단)은 정리 글에 다 있다.

갈래별 수 — 사실 1 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 53-reliability-incidents

본 것: `2-summary.md` 377줄 · `1-question.md` 19줄 · `3-answer.md` 99줄.

대조한 출처: AWS "Summary of the Amazon S3 Service Disruption …"(9:37AM · 12:26PM · 1:18PM · 1:54PM · 11:37AM PST · "we have not completely restarted the index subsystem or the placement subsystem in our larger regions for many years" · "the tool used allowed too much capacity to be removed too quickly" · "below its minimum required capacity level" · 셀 · SHD 의 다중 리전). Slack "Slack's Outage on January 4th 2021"(6.57am 99% · 7am 의 작은 피크 · 축소와 SSH 끊김 · "We attempted to add 1,200 servers to our web tier between 7:01am PST and 7:15am PST" · open files 한도와 AWS 할당량 · 8:15am · 9:15am "degraded, not down" · panic mode · 10:40am · 후속 조치). Roblox "Roblox Return to Service"(18,000 · 170,000 · voter 5 + non-voter 5 · 10-27 14:00 과 50% · 13:37 · 300ms → 2초 · 16:35 · 19:00 · 128코어와 NVMe · 02:00 ~ 04:00 과 iptables · "over 14 hours" · 60초 → 10분 · 16:00 "over 24 hours" · 64코어로 되돌림 · 15:51 · "54 hours" · "1B requests-per-second" · 05:00 "61 hours" · 약 10% 씩 · 16:45 "73 hours" · 4.2GB · 489MB · 3.8GB · 7.8MB · 16kB · bbolt 와 Q1 · 각주의 PST). CrowdStrike 예비 PIR("Updated 2024-07-25 1900 UTC" · 04:09 · 05:27 UTC · 2-28 · 3-05 · 4-08 ~ 4-24 · "written to disk on the host" · N · N-1 · N-2) · RCA(21 과 20 · 와일드카드 · "a static set of 12 test cases" · 7-19 · 7-27 · 7-25 · 8-09 · 8-19 · "As of July 29 at 5 p.m. PT … ~99%" · canary · ring · bake-in time · "loaded from an early phase of system boot") · Microsoft 글("8.5 million Windows devices, or less than one percent" · "manual remediation documentation and scripts") · TechTarget 기사("over 97% of Windows sensors are back online as of July 25" · "automatic recovery techniques" · 2024-07-26). 다시 셈: 09:37 → 13:54 = 4시간 17분 · 04:09 → 05:27 = 78분 · Roblox 의 경과 시간 일곱(14.4 · 26.4 · 54.4 · 63.4 · 75.1 · 72.2시간과 새로 적은 2일 2시간 14분) · Governor 의 다섯 줄(창이 [1분, 11분]일 때 남은 몫 20 − 16 = 4 — 코드를 손으로 따라가 출력과 같다. JDK 21 로는 다시 돌리지 못했다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:113 | 사실 | "오류율을 낮출 만큼 프로비저닝하는 데 한 시간 더(…)" → "… 한 시간이 걸렸다고 원문은 적는다(어느 시각부터의 한 시간인지는 밝히지 않는다. …)" | 원문: "by around 9:15am PST Slack was degraded, not down. It took an hour to provision enough instances to reduce our error rates to a low level for two reasons." — 09:15 뒤로 한 시간이 "더" 걸렸다는 말은 원문에 없다(08:15 ~ 09:15 의 한 시간으로도 읽힌다) — <https://slack.engineering/slacks-outage-on-january-4th-2021/> | 고침 |
| `2-summary.md`:376 | 사실 | "TechTarget(Dark Reading)" → "TechTarget(SearchSecurity)" | 기사의 주소가 `techtarget.com/searchsecurity/news/…` 이고 본문이 "TechTarget Editorial asked for additional information"이라 적는다. 2024-12-25 보관본의 쪽 설정에도 `"siteName":"searchSecurity"` 가 있다(지금은 `techtarget.com/news/…` 로 넘어간다). Dark Reading 은 지금 그 사이트의 머리에 걸린 자매 매체의 이름일 뿐이다 | 고침 |
| `2-summary.md`:157 | 질문정답 | "복귀 시도 2 (진단 3): 비필수 Consul 사용을 끄고 …" → "복귀 시도 2 (진단 3): 수천 개 컨테이너가 한꺼번에 다시 붙으려는 부하가 클러스터를 비정상 상태로 도로 밀어 넣는다고 의심해, 비필수 Consul 사용을 끄고 …" | 정답 7 의 표가 셋째 시도의 가설(재연결 폭주)을 답으로 드는데 타임라인의 줄에는 한 일만 있었다. 원문: "Was the cluster simply getting pushed back into an unhealthy state by the sheer volume of thousands of containers trying to reconnect?" | 고침 |
| `2-summary.md`:216 | 낡음 | "… 정식 배포 예정 / … 운영 투입 예정" 뒤에 "(둘 다 8-06자 RCA가 적은 계획이다)" | "예정"이 지금의 일로 읽힌다. RCA 는 "This release will be generally available by August 9, 2024" · "This fix will be released to production by August 19, 2024"라 적었고, 그 뒤의 결과를 적은 CrowdStrike 의 글은 열어 보지 않았다 — 그래서 계획임만 밝혔다 | 고침 |
| `2-summary.md`:289 | 이해 | "네 사건 모두 복구 구간이 길었다." 뒤에 "Roblox는 그 앞의 진단 구간도 길었다 — 10-28 13:37의 첫 징후에서 10-30 15:51에 streaming을 다 끄기까지 이틀이 넘었다(계산)." | 같은 글이 "진단이 네 번 빗나갔다"고 적고 표의 "복구를 늦춘 것"에도 "오진 네 번"을 든다. 73시간 가운데 50시간이 원인을 찾기까지였는데 "복구 구간"만 들면 앞뒤가 어긋난다(13:37 → 이틀 뒤 15:51 = 2일 2시간 14분) | 고침 |
| `2-summary.md`:111 | 구조 | Slack 타임라인의 "자원 한도 [49-1]"은 쌓이기만 하는 자원에 정리 장치가 없는 장애를 가리키는데, 이 줄의 일은 한꺼번에 몰린 프로비저닝이 open files 한도와 할당량에 걸린 것이다. 가리킴을 빼거나 22(용량 · 부하 시험) 쪽으로 바꾸는 안 | 표의 leaf 칸을 다시 짜는 일이라 고치지 않았다 | 제안 |

- 문장 다듬기: 0줄.
- 알아 둘 것: Roblox 글의 주소는 지금도 열린다. S3 글의 쪽 제목이 지금은 다른 글의 제목과 겹쳐 보이지만 본문은 그대로다.

갈래별 수 — 사실 2 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 11 의 합

- 읽은 줄: 1,603줄(세 주제 × 세 파일).
- 고친 것: 사실 3 · 질문정답 3 · 낡음 1 · 이해 4 · 문장 0줄. 제안 2 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다 — 고친 열한 곳 가운데 열이 `2-summary.md`, 하나가 52 의 `3-answer.md` 다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같다 · WARN 도 290 으로 같다) · `gen_area_readme.py --check` 통과.
- 불변식 1: 주제마다 `git diff origin/main` 에 바뀐 제목 줄이 없고, 질문 · 정답의 수(10 · 10 · 10)와 파일 목록이 그대로다.

### 다음에 이 영역을 보는 이가 알아야 할 것 (묶음 11 뒤)

- 색인 글(52)은 leaf 의 번호를 기계로 뽑아 제목과 나란히 놓고 읽으면 빨리 대조된다. 이번에는 337곳 모두 맞았다 — leaf 의 장애 절 번호를 바꾸면 이 글이 어긋난다.
- 사건 글(53)은 원문의 문장에 "더" · "뒤" 같은 낱말이 덧붙어 원문보다 넓어진 곳이 있었다. 시각과 길이를 옮긴 줄은 원문의 그 문장을 옆에 놓고 읽는다.
- `aws.amazon.com/message/…` · `slack.engineering` · `about.roblox.com` · `crowdstrike.com`(PDF 포함) · `blogs.microsoft.com` · `techtarget.com` · `builder.aws.com` 은 `curl` 로 열린다.

### 다른 영역에 알릴 것 (묶음 11)

- 없음. (CrowdStrike 를 다루는 `testing/21-test-incidents` · `engineering-practice/20-practice-incidents` 는 고치지 않았다 — "Dark Reading" 표기는 reliability 53 에만 있다.)
