# cs/reliability — 학습 글 검증 기록

- 무엇을: `cs/reliability/` 의 주제를 다섯씩 묶어, 주제마다 세 파일(`2-summary.md` · `1-question.md` · `3-answer.md` — 이 영역의 첫 다섯 주제에는 `4-study.md` 가 없다)을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다.
- 어떻게: 사실은 글이 단 1차 출처의 원문을 직접 받아(`curl` · GitHub 는 `gh api`) 글자로 대조했다. 받은 원문은 저장소에 싣지 않았다. 결정적 모델의 실험은 작은 스크립트로 다시 계산했고, JDK 21 · PostgreSQL 실험은 다시 돌리지 못해 출력과 풀이를 읽어 대조했다.
- 고친 범위: 틀린 사실 · 정리 글과 정답의 어긋남 · 뜻이 통하지 않는 문장 · 풀이 없는 낱말 · 어색한 문장만 고쳤다. 절의 제목 · 질문의 번호와 수 · 질문의 글은 그대로다. 절의 차례 · 제목에 걸린 것은 제안으로 남겼다.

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
