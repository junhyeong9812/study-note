# reliability/55-telemetry-pipeline-and-log-storage — 텔레메트리 파이프라인과 로그 저장: 수집기·버퍼와 역압·두 색인 방식·보존 — 정리 (힌트)

## 해결하는 문제

[15-logging](../15-logging/2-summary.md)의 그림은 로그 한 줄의 길을 "stdout / 파일 → ③ 수집기가 읽어 보낸다 → 저장·검색"으로 그리고 ③ 아래를 한 줄로 넘긴다. [16](../16-metrics-and-golden-signals/2-summary.md)·[17](../17-distributed-tracing/2-summary.md)도 앱이 신호를 내보내는 데까지를 다룬다.\
이 노트는 그 한 줄을 편다. 앱 밖으로 나온 로그를 누가 모으고, 막히면 어디에 쌓이고, 어떤 색인으로 저장하고, 언제 지우는가. 유계 큐와 넘침 정책은 [12-backpressure-and-load-shedding](../12-backpressure-and-load-shedding/2-summary.md)에서 가져오고, 여기서 정한 유실·지연의 성질은 [43-alerting-and-on-call](../43-alerting-and-on-call/2-summary.md)의 경보가 믿을 수 있는 범위를 정한다.

```text
 파이프라인을 설계하지 않았을 때                    설계했을 때
 로그 저장소가 10분 멈췄다                          로그 저장소가 10분 멈췄다
 → 수집기 큐가 1분 만에 찼다                        → 수집기가 읽기를 멈추고 파일에 쌓아 둔다
 → 그 뒤 9분의 로그는 조용히 버려졌다               → 복구 뒤 밀린 줄을 따라잡는다(늦게 도착)
 → 장애 조사: "하필 그 시각 로그가 없다"            → 버린 줄 수가 지표로 남아 구멍의 크기를 안다
```

- *텔레메트리(telemetry)*: 시스템이 자기 상태를 밖으로 내보내는 신호. 로그·지표·트레이스가 여기에 든다(구분은 [18](../18-logs-traces-audit-roles/2-summary.md)).
- *텔레메트리 파이프라인*: 신호를 만든 곳에서 저장소까지 옮기는 경로 전체. 수집 → 가공 → 전송 → 저장 → 삭제.
- *수집기(collector)*: 신호를 받아서 가공하고 다른 곳으로 보내는 프로그램. OpenTelemetry Collector·Fluent Bit·Vector가 그 예다.

쉬운 예: 우편이다. 동네 우체통(파일)에 편지가 쌓이고, 집배원(수집기)이 걷어서 집중국(게이트웨이)으로 보내고, 집중국이 분류해 보관소(저장소)에 넣는다. 집중국이 멈추면 우체통이 차고, 우체통이 넘치면 편지를 잃는다.\
똑같은 구조다.\
실무 예: 컨테이너가 stdout에 쓴 줄을 노드의 수집기가 파일에서 읽어 중앙 수집기로 보내고, 중앙 수집기가 로그 저장소에 넣는다. 저장소가 느려지면 그 앞의 큐가 차고, 큐의 넘침 정책이 "기다린다"와 "버린다" 가운데 하나를 고른다.

## 동작·원리

### 1. 네 구간 — 구간마다 버퍼가 있고, 버퍼마다 한도가 있다

```text
 ① 만드는 곳          ② 에이전트(노드마다)        ③ 게이트웨이(중앙)         ④ 저장소
 앱 ─ stdout ─▶ 파일 ─▶ 읽기 → 가공 → [큐] ─OTLP─▶ 받기 → 가공 → [큐] ─────▶ 색인 + 본문
      (회전: 크기 × 개수)        메모리/디스크              메모리/디스크        보존 기한 뒤 삭제
 버퍼:  파일                    큐                         큐                  저장소 자체
 한도:  회전이 지운다           큐 크기                    큐 크기             수집 속도 제한·디스크
```

- 어느 구간이 막히면 그 앞 구간의 버퍼가 찬다. 버퍼가 다 차면 남는 선택은 둘이다. 위로 "그만 보내라"고 알리거나(역압), 버린다.
- 맨 앞의 버퍼는 로그 파일 자체다. 쿠버네티스에서는 kubelet이 컨테이너 로그를 회전하며, 기본값은 파일 하나 `containerLogMaxSize` 10Mi · 컨테이너마다 `containerLogMaxFiles` 5개다(Kubernetes 문서 "Logging Architecture"). 수집기가 그만큼보다 더 밀리면 읽기 전에 파일이 지워진다.
  - 호스트 한 대의 저널·logrotate 설정은 이 노트의 범위가 아니다. Docker `json-file` 드라이버의 회전 기본값은 [15](../15-logging/2-summary.md) 1절에 있다.
- SRE Workbook 4장은 로그를 "append-only record of events"라 부르고, 사건이 일어난 때와 로그에서 보이는 때 사이에 지연이 있다고 적는다. 그 지연이 이 그림의 구간들을 지나는 시간이다.

### 2. 수집기 한 대의 안 — 받는 부품·가공 부품·보내는 부품

```text
 receiver ──▶ processor ──▶ processor ──▶ exporter ──▶ 다음 구간
 (file_log·otlp)  (memory_limiter)  (필터·속성)   [sending_queue] + 재시도
                    │ 메모리가 한도를 넘으면 앞 부품에 오류를 돌려준다
```

OpenTelemetry Collector의 pipeline은 receiver 묶음 → processor 줄 → exporter 묶음이다(Collector 문서 "Architecture"). 신호 종류(traces·metrics·logs)마다 pipeline을 따로 둔다.

- *receiver*: 신호를 받아들이는 부품. 포트를 열고 기다리거나(`otlp`), 스스로 읽으러 간다(`file_log`).
- *processor*: 중간에서 걸러 내거나 바꾸는 부품. 샘플링·필터 processor는 데이터를 버릴 수 있다.
- *exporter*: 밖으로 보내는 부품. exporter마다 사본을 하나씩 받는다.
- `memory_limiter` processor는 메모리 사용량이 soft limit을 넘으면 앞 부품에 **영구적이지 않은 오류**를 돌려준다. receiver는 같은 데이터를 다시 보내야 하고, 자기 출처에 역압을 걸 수도 있다(README). 그래서 pipeline의 첫 processor로 두라고 권한다.
  - README는 경고도 적는다. 앞 부품이 거절된 데이터를 다시 보내지 않으면 그 데이터는 영구히 사라진다.
- exporter의 `sending_queue`(v0.167.0 시점 `exporterhelper` README의 기본값): `enabled` true · `queue_size` 1000 · 단위(`sizer`)는 requests(들어온 배치 수) · `num_consumers` 10 · `block_on_overflow` false.
  - 큐에 못 넣은 데이터는 보통 버려지고, `otelcol_exporter_enqueue_failed_*` 지표에 잡힌다. `block_on_overflow`를 켜면 자리가 날 때까지 기다린다.
- 재시도 `retry_on_failure`의 기본값: 첫 간격 5s · 배수 1.5 · 간격 상한 30s · `max_elapsed_time` 300s. 한 배치를 300초 동안 못 보내면 그 배치를 버린다(0이면 끝없이 재시도).
- 묶어 보내기(batch)는 압축률을 높이고 연결 수를 줄인다. `batch` processor는 2026-11-24에 deprecated가 됐고, README는 exporter의 `sending_queue.batch`로 옮기라고 안내한다(2026-12-23 열람).

### 3. 에이전트와 게이트웨이 — 수집기를 어디에 두나

| | 에이전트 | 게이트웨이 |
|---|---|---|
| 자리 | 앱 옆·같은 호스트(sidecar · DaemonSet) | 독립 서비스. 클러스터·데이터센터·리전마다 엔드포인트 하나 |
| 맡는 일 | 그 호스트의 파일·신호를 걷는다 | 인증 정보·필터·샘플링 같은 정책을 한곳에서 |
| 문서가 적은 단점 | 팀·인프라가 커지면 확장과 변경이 어렵다 | 관리할 것이 하나 늘고 그것도 죽을 수 있다 · 지연이 더해진다 · 자원을 더 쓴다 |

- 표는 Collector 문서 "Agent deployment pattern"·"Gateway deployment pattern"의 Trade-offs를 옮긴 것이다.
- 쿠버네티스 문서는 클러스터 수준 로깅의 선택지로 셋을 든다. 노드마다 도는 로깅 에이전트, 파드 안의 sidecar 컨테이너, 앱이 저장소로 직접 밀어 넣기. 노드 에이전트는 노드마다 하나만 돌고 앱을 고칠 필요가 없으며, DaemonSet으로 돌리라고 권한다.
- 둘을 함께 쓰는 꼴이 흔하다. Collector 문서 "Resiliency"는 에이전트가 걷고 게이트웨이가 가공·묶기·내구성 있는 전송을 맡는 구성을 권하고, 큐·디스크 큐 같은 장치는 네트워크를 건너는 구간(에이전트 → 게이트웨이, 게이트웨이 → 저장소)에 집중하라고 적는다.
  - 까닭도 함께 적는다. 앱(SDK)과 같은 호스트의 에이전트(sidecar · DaemonSet) 사이는 로컬 네트워크라 믿을 만해서 덜 중요하고, 거기에 큐를 더하면 에이전트가 없을 때 오히려 앱에 해가 될 수 있다.
- sidecar와 서비스 메시의 배치 일반은 [50-sidecar-ambassador-and-service-mesh](../50-sidecar-ambassador-and-service-mesh/2-summary.md).

### 4. 버퍼가 찼을 때 — 기다린다, 버린다, 디스크로 넘긴다

역압과 셰딩의 정의·큐 정책 실험은 [12](../12-backpressure-and-load-shedding/2-summary.md)에 있다. 여기서는 수집기들이 그 선택을 어떤 설정으로 드러내는지만 본다.

| 도구 | 기본 동작 | 바꾸는 설정 |
|---|---|---|
| OTel Collector exporter | 큐가 차면 새 데이터를 거절(버림) | `block_on_overflow: true`(기다림) · `sending_queue.storage`(디스크 큐) |
| Vector sink | `block` — 자리가 날 때까지 기다린다. 역압이 source까지 올라간다 | `drop_newest`(새 이벤트를 버림) · disk buffer |
| Fluent Bit input(메모리 버퍼) | `mem_buf_limit`에 닿으면 그 input을 멈춘다(pause) | `storage.type filesystem`(디스크 청크) · `memrb`(가장 오래된 청크를 버림) |

- 표의 근거: `exporterhelper` README, Vector 문서 "Buffering model", Fluent Bit 문서 "Buffering"·"Backpressure"(2026-12-23 열람).
- 기다림(역압)이 안전한지는 **맨 앞이 무엇인가**에 달렸다.
  - 맨 앞이 파일이면: 수집기가 읽기를 멈춰도 앱은 계속 쓴다. 파일이 버퍼 노릇을 하고, 한도는 회전이 정한다(실험 6절).
  - 맨 앞이 밀어 넣는 앱이면(OTLP·HTTP): 역압이 앱까지 올라간다. Vector 문서는 클라이언트를 기다리게 할 수 없는 경우에는 `block`이 맞지 않을 수 있다고 적는다. Fluent Bit의 HTTP 계열 input은 멈춘 동안 들어온 연결을 받자마자 닫으며, 다시 보내는 것은 클라이언트의 책임이다.
- 디스크 큐는 수집기가 죽어도 남는다. 다만 한도가 없어지지는 않는다.
  - Collector 문서 "Resiliency"가 꼽는 유실 조건: 재시도 시간 초과 · 큐 넘침(메모리든 디스크든) · 메모리 큐뿐인 채로 죽음 · 디스크 고장이나 공간 부족.
  - Fluent Bit output의 `storage.total_limit_size`에 닿으면 그 output 큐의 **가장 오래된 청크**를 버린다.
  - Vector의 disk buffer는 쓰기 I/O 오류(공간 부족 포함)가 나면 스스로 프로세스를 끝낸다. 문서는 남은 디스크 공간을 감시하라고 요구한다.
- 구간 사이의 신호는 프로토콜이 정한다. OTLP/HTTP 서버는 과부하일 때 `429 Too Many Requests`나 `503 Service Unavailable`로 답하고 `Retry-After` 헤더를 붙일 수 있다. 클라이언트는 그 값을 따르고, 헤더가 없으면 지수 백오프를 쓴다(OTLP 명세 "OTLP/HTTP Throttling"). 재시도 일반은 [06-retry-backoff-jitter](../06-retry-backoff-jitter/2-summary.md).

### 5. 파일을 따라 읽기 — 어디까지 읽었는지를 어디에 두나

- 수집기는 파일마다 "어디까지 읽었나"를 기억한다. OTel `file_log` receiver는 파일 앞부분의 **fingerprint**(기본 `fingerprint_size` 1000바이트)와 읽은 **바이트 위치(offset)** 를 짝으로 둔다. 파일 이름이 회전으로 바뀌어도 fingerprint로 같은 파일임을 안다.
- 그 기록을 메모리에만 두면 재시작 때 사라진다. `file_log`는 `storage` 설정이 없으면 offset을 메모리에만 두고, 재시작 뒤에는 `start_at`(기본 `end`)을 따른다. 그러면 수집기가 내려가 있던 동안 쓰인 줄을 건너뛴다. `beginning`으로 두면 처음부터 다시 읽는다(README).
- 기록을 디스크에 두면 이어 읽는다. 대신 "보냈지만 기록은 아직 안 된" 줄을 다시 보낸다.
  - *적어도 한 번(at-least-once)*: 잃지 않는 대신 같은 것이 두 번 갈 수 있는 전달. 정의와 비교는 [distributed/17-queues-logs-and-delivery-semantics](../../distributed/17-queues-logs-and-delivery-semantics/2-summary.md).
  - Fluent Bit `tail` 문서: 비정상 종료에서는 at-least-once를 보장하고, DB의 offset이 실제 처리 위치보다 조금 뒤에 있을 수 있어 재시작 뒤 적은 양이 중복될 수 있다.
  - OTLP 명세 "Duplicate Data": 응답을 못 받은 데이터를 클라이언트가 다시 보내면 서버 쪽에 중복이 생길 수 있고, 이것은 텔레메트리에 맞는 의도된 맞바꿈이라고 적는다.
- `file_log` README는 한계도 적는다. `storage`는 파일을 정확히 읽게 해 줄 뿐이고, 그 뒤 부품을 지나는 동안 로그가 버려질 수는 있다. 끝까지 지키려면 exporter의 큐도 디스크에 둔다(4절).

### 6. 실험: 회전하는 파일, 막힌 목적지, 죽는 수집기

파일을 따라 읽는 수집기의 뼈대를 Python으로 만들어 돌렸다. 실제 수집기를 돌린 것이 아니라 4·5절의 선택이 낳는 결과를 세어 보는 모형이다. 파일 쓰기·이름 바꾸기·삭제는 실제 파일로 하고, 시간은 가상 시간(1틱 = 1초)이다.

- 앱: 초당 100줄 × 300초(줄 하나 100바이트). 회전: 100KB를 넘으면 이름을 바꾸고 5개까지 보관.
- 수집기: 메모리 큐 1000줄, 한 틱에 500줄까지 읽음. 목적지: 초당 300줄. 파일은 첫 줄을 fingerprint로 삼아 알아본다.

```python
if policy == "block" and len(q) >= QUEUE: budget = 0; break   # 큐가 차면 읽기를 멈춘다(파일이 버퍼)
ln = f.readline()
if not ln.endswith(b"\n"): break
budget -= 1
read_off[fp] = f.tell()
if len(q) >= QUEUE: dropped_q += 1; continue                  # policy == "drop": 읽고 나서 버린다
q.append((int(ln[4:12]), int(ln[15:19]), fp, f.tell()))
```

(실험, Python 3.12.3 · Linux 7.0 · ext4, 2026-12-23 — 세 번 돌려 출력이 같았다)

```text
환경: 앱 100줄/초 × 300초, 줄 100바이트, 회전 100KB × 5개 보관, 큐 1000줄, 목적지 300줄/초
A 읽고 버림 · 장애 30초                   쓴 줄  30000 | 도착  27900 | 잃음  2100 | 큐에서 버림  2100 | 중복    0 | 가장 늦은 도착  30초
B 읽기를 멈춤 · 장애 30초                  쓴 줄  30000 | 도착  30000 | 잃음     0 | 큐에서 버림     0 | 중복    0 | 가장 늦은 도착  30초
C 읽기를 멈춤 · 장애 120초                 쓴 줄  30000 | 도착  24000 | 잃음  6000 | 큐에서 버림     0 | 중복    0 | 가장 늦은 도착 120초
D 재시작 5초 · 자리 저장 없음                쓴 줄  30000 | 도착  29400 | 잃음   600 | 큐에서 버림     0 | 중복    0 | 가장 늦은 도착   0초
E 재시작 5초 · 자리 저장 있음                쓴 줄  30000 | 도착  30000 | 잃음     0 | 큐에서 버림     0 | 중복  400 | 가장 늦은 도착   9초
```

- 관찰 1 — A: 큐 1000줄은 초당 100줄에서 10초 분량이다. 장애 30초 가운데 큐가 받아 준 10초 뒤의 줄은 읽자마자 버려졌다. 어림으로는 20초 × 100줄 = 2000줄이고, 이 모형은 한 틱 안에서 읽기가 보내기보다 먼저라 복구되는 틱의 100줄이 더 버려졌다.
- 관찰 2 — B: 같은 장애에서 읽기를 멈추자 한 줄도 잃지 않았다. 밀린 3000줄은 파일에 있었고, 복구 뒤 따라잡았다. 값은 지연이다(가장 늦은 줄이 30초 늦게 도착).
- 관찰 3 — C: 장애가 120초면 밀린 양이 12000줄(1.2MB)이다. 파일이 붙들 수 있는 양은 회전 100KB × 5개쯤이라, 수집기가 읽기 전에 회전이 6000줄을 지웠다. **큐에서 버린 줄은 0인데 잃은 줄은 6000**이다. 수집기의 드롭 지표만 보면 이 유실이 보이지 않는다.
- 관찰 4 — D: 읽은 자리를 저장하지 않으면 죽은 틱부터 다시 뜬 틱까지(150~155초, 6틱) 쓰인 줄을 잃었다(600줄). 다시 뜬 틱에도 앱이 먼저 쓰고 수집기는 파일의 끝에서 시작하기 때문이다. 이 실험에서는 죽을 때 메모리 큐가 비어 있었다. 큐에 줄이 남아 있었다면 그것도 함께 잃는다.
- 관찰 5 — E: 자리를 5초마다 저장하면 잃지 않는다. 대신 "보냈지만 아직 저장 안 된" 400줄이 한 번 더 갔다. 5절의 at-least-once가 이 모양이다.

### 7. 로그 저장의 두 방식 — 전문 색인과 레이블 색인

```text
 (가) 전문 색인                                   (나) 레이블 색인
 줄의 낱말마다 색인에 올린다                       줄의 내용은 색인하지 않는다
   "req-7f3a" → [줄 3, 줄 9]                        {service="order", level="ERROR"} → 청크 12, 13
   "timeout"  → [줄 9, 줄 41, …]                     청크 = 그 스트림의 줄을 시간순으로 모아 압축한 것
 질의: 낱말로 바로 줄을 찾는다                     질의: 레이블 + 시간으로 청크를 고르고, 풀어서 스캔한다
 값: 색인이 크다(쓸 때마다 색인을 고친다)          값: 레이블로 못 좁히는 질의는 많이 스캔한다
```

- **전문 색인(full-text index)** — Elasticsearch가 이 방식이다. 역색인의 구조는 [data-structure/32-inverted-index](../../data-structure/32-inverted-index/2-summary.md), 분석기는 [database/46-full-text-search-and-analyzers](../../database/46-full-text-search-and-analyzers/2-summary.md)가 다룬다.
  - 필드의 매핑 옵션 `index`는 기본값이 `true`다. 색인하면 그 필드를 빠르게 질의하는 자료구조가 생긴다(Elasticsearch 문서 "index").
  - `text` 필드는 분석기를 거쳐 낱말 목록으로 바뀐 뒤 색인된다. 그래서 긴 글 **안의** 낱말 하나로 찾을 수 있다("Text field type").
  - 새 필드가 든 문서가 오면 동적 매핑이 그 필드를 매핑에 더한다. 필드가 끝없이 늘면 매핑 폭발(mapping explosion)이 되고, 기본 한도는 인덱스 하나에 1000 필드(`index.mapping.total_fields.limit`)다.
- **레이블 색인(label index)** — Grafana Loki가 이 방식이다.
  - Loki 문서 "Loki overview": 로그의 내용은 색인하지 않고, 스트림마다 붙은 레이블 묶음만 색인한다.
  - *스트림(stream)*: 레이블이 전부 같은 로그의 묶음. 레이블 값이 하나라도 다르면 다른 스트림이다.
  - *청크(chunk)*: 한 스트림의 줄을 모아 압축한 덩어리. 객체 저장소(S3 등)에 둔다.
  - 질의는 레이블로 스트림을 고른 뒤, 그 스트림의 줄을 병렬로 스캔해 문자열을 찾는다("Understand labels").
- 지표의 저장([16](../16-metrics-and-golden-signals/2-summary.md) 7절)과 견주면, 레이블 색인은 "시계열 = 레이블 조합" 모델을 로그에 옮긴 것이다. Loki 문서도 Prometheus에서 착안했다고 적는다.

### 8. 실험: 같은 로그 20만 줄을 두 방식으로 저장하고 요청 ID 하나를 찾는다

두 방식의 뼈대만 Python으로 만들었다. Elasticsearch와 Loki를 돌린 것이 아니고, 수치는 방식의 방향을 보이는 모형의 값이다.

- 데이터: 24시간에 걸친 200,000줄(21.5 MB). 서비스 8개 × 레벨 3개, 요청 하나가 5줄, 요청 ID 40,000개.
- (가) 낱말 → 줄 번호 목록(차이값을 가변 길이 정수로). 본문은 1000줄 블록으로 zlib 압축.
- (나) 스트림 = (service, level). 스트림마다 256KB쯤 모이면 zlib으로 압축해 청크로 만든다. 색인 = (스트림, 시작·끝 시각, 청크 번호).
- (다) (나)와 같되 요청 ID를 레이블에 넣었다.

(실험, Python 3.12.3 · zlib 1.3 · Core i7-13700HX, 2026-12-23 — 여섯 번 돌려 크기·줄 수는 같고 시간만 달랐다. 아래 출력은 첫 실행)

```text
원본 200000줄, 21.5 MB, 요청 ID 40000개
(가) 전문 색인      낱말 146435개 | 색인  4.74 MB | 본문(압축)  2.62 MB | 합  7.35 MB
(나) 레이블 색인    스트림   24개 | 색인   2.1 KB | 청크    95개(압축)  2.64 MB | 합  2.64 MB
(다) 요청 ID 를 레이블로  스트림  57443개 | 색인  2.04 MB | 청크  57443개(압축)  9.14 MB | 합 11.18 MB
질의 requestId=req-4b7a7c6f (정답 5줄)
  (가) 전문 색인: 찾은 줄 5 | 푼 블록(1000줄) 1 | 게시 목록에서 고른 줄 5 |    1.21 ms
  (나) service=notify · 앞뒤 30분 : 찾은 줄 5 | 푼 청크   3 | 스캔한 줄   4840 |    5.89 ms
  (나) service=notify · 24시간   : 찾은 줄 5 | 푼 청크  12 | 스캔한 줄  24685 |   26.39 ms
  (나) 레이블 조건 없음 · 24시간        : 찾은 줄 5 | 푼 청크  95 | 스캔한 줄 200000 |  221.14 ms
```

- 관찰 1 — 크기: (가)는 색인이 4.74 MB로 압축한 본문(2.62 MB)보다 크다. (나)의 색인은 2.1 KB다. 낱말 146,435개의 거의 전부가 값이 계속 바뀌는 칸에서 나온다 — 초 단위 시각 86,400개 · 요청 ID 40,000개 · 사용자 ID 20,000개(데이터를 만든 규칙에서 센 수).
- 관찰 2 — 질의: (가)는 색인에서 줄 5개를 바로 집는다. (나)는 레이블과 시간으로 좁힌 만큼만 빠르다. 서비스와 30분 범위를 주면 4,840줄, 아무 조건이 없으면 200,000줄 전부를 스캔했다(시간은 실행마다 달랐다 — 여섯 번 실행에서 5.89~8.30 ms 대 221~304 ms).
- 관찰 3 — (다): 요청 ID를 레이블로 넣자 스트림이 24개에서 57,443개가 됐다. 청크마다 줄이 몇 개뿐이라 압축이 듣지 않아 본문이 2.64 MB에서 9.14 MB로 늘었고, 색인도 2.1 KB에서 2.04 MB가 됐다. 합이 (가)보다 크다.
  - 요청 ID가 40,000개인데 스트림이 57,443개인 까닭: 한 요청의 5줄에 레벨이 섞여 있으면 (service, level, 요청 ID) 조합이 둘 이상 생긴다.

### 9. 레이블 카디널리티 — 레이블 색인이 깨지는 곳

- 카디널리티의 정의는 [16](../16-metrics-and-golden-signals/2-summary.md) 6절과 같다. Loki에서는 레이블 조합의 수 = 스트림의 수다.
- Loki 문서 "Cardinality": 높은 카디널리티는 Loki가 거대한 색인을 만들고 작은 청크 수천 개를 객체 저장소로 내보내게 한다. Loki는 수명이 긴 스트림과 낮은 카디널리티를 전제로 만들어졌다. 8절 (다)가 그 모양이다.
  - 문서가 드는 높은 카디널리티의 예: timestamp · IP 주소 · 쿠버네티스 파드 이름 · 사용자 ID · 고객 ID · 트레이스 ID.
  - 레이블은 출처를 가리키는 고정된 값(application · namespace · environment)으로 둔다. 자주 찾는 높은 카디널리티 값은 레이블이 아니라 *structured metadata*(색인에 넣지 않고 줄과 함께 두는 메타데이터)에 둔다.
- 저장소는 한도로 자신을 지킨다. Loki v3.7.11 설정 문서의 기본값: 스트림 하나에 레이블 이름 15개(`max_label_names_per_series`) · 테넌트 하나에 활성 스트림 5000개(`max_global_streams_per_user`) · 수집 속도 초당 4 MB(`ingestion_rate_mb`, 버스트 6 MB). 속도 한도와 스트림 한도를 넘은 요청은 `429 Too Many Requests`로 거절한다("Enforce rate limits and push request validation").
  - 이 429가 4절의 역압 신호다. 수집기는 재시도하고, 그 사이 수집기의 큐가 찬다.

### 10. 보존과 비용 — 언제, 무엇을 단위로 지우나

- 로그는 계속 늘기만 하므로 지우는 규칙이 저장 설계의 절반이다. 지우는 단위가 클수록 싸다. 줄 하나를 찾아 지우는 것이 아니라 **시간으로 자른 덩어리를 통째로** 버린다([database/29-soft-delete-and-data-lifecycle](../../database/29-soft-delete-and-data-lifecycle/2-summary.md)의 파티션 삭제와 같은 생각).
- Elasticsearch: 로그는 *data stream*(여러 backing index를 한 이름으로 묶은 것)에 넣고, ILM(Index Lifecycle Management) 정책이 관리한다.
  - *rollover*: 지금 쓰는 인덱스가 정한 크기·문서 수·나이에 닿으면 새 인덱스를 만들어 쓰기를 넘긴다.
  - 인덱스는 hot → warm → cold → frozen → delete 단계를 지난다. 뒤 단계일수록 싼 하드웨어로 옮긴다("Data tiers"). 삭제는 인덱스 단위다.
  - 문서의 예: 프라이머리 샤드 합이 50GB가 되면 rollover, 7일 뒤 cold, 30일 뒤 삭제.
- Loki: 보존은 Compactor가 적용한다. `compactor.retention-enabled`의 기본값은 false이고, 그러면 로그가 **끝없이 남는다**. 켜도 `retention_period`의 기본값 `0s`는 "무기한"이다(v3.7.11 "Log retention").
  - 스트림 선택자마다 기간을 달리 줄 수 있다(`retention_stream` — 예: `{namespace="dev"}`는 24h). 이 규칙의 기간은 24h 이상이어야 한다.
  - 색인에서 청크 참조를 먼저 지우고, 청크 자체는 `retention_delete_delay`(기본 2h) 뒤에 지운다. 설정 실수를 되돌릴 짧은 시간을 준다.
  - 보존 기간을 줄이면 **이미 저장된 데이터에도** 적용된다. 삭제는 되돌릴 수 없고, 기간을 다시 늘려도 지워진 로그는 돌아오지 않는다(main 브랜치 문서의 경고, 2026-12-23 열람 — v3.7.11 문서에는 이 경고 문단이 없다).
- 비용을 정하는 것은 넷이다: 들어오는 양 × 색인하는 정도 × 보존 기간 × 저장 등급. 앞쪽에서 줄일수록 뒤가 다 준다.
  - 양: 수집기에서 걸러 낸다(필터·샘플링 — 요청 단위 샘플링은 [15](../15-logging/2-summary.md) 8절). 색인: 7절의 선택. 기간·등급: 위 설정.
- 운영 로그의 보존은 이렇게 비용으로 정해도 된다. 감사·업무 기록의 보존은 규정이 정하며 이 경로에 섞지 않는다([18](../18-logs-traces-audit-roles/2-summary.md)). 개인정보의 보존·삭제는 [data-engineering/12-data-retention-and-erasure](../../data-engineering/12-data-retention-and-erasure/2-summary.md).

## 쓰이는 자료구조·알고리즘

- **유계 큐 + 넘침 정책** — 수집기의 `sending_queue`·buffer. 기다림·버림·디스크로 넘김 가운데 하나. [12-backpressure-and-load-shedding](../12-backpressure-and-load-shedding/2-summary.md) · [data-structure/04-queue-deque](../../data-structure/04-queue-deque/2-summary.md). Fluent Bit `memrb`는 [data-structure/25-ring-buffer](../../data-structure/25-ring-buffer/2-summary.md).
- **WAL(write-ahead log)** — 디스크 큐. 보내기 전에 먼저 디스크에 적는다. Collector 문서와 Vector 문서 모두 이 낱말로 설명한다. [database/19-wal-and-logging](../../database/19-wal-and-logging/2-summary.md) · [os/24-fsync-and-durability](../../os/24-fsync-and-durability/2-summary.md).
- **fingerprint + offset 체크포인트** — 파일 앞부분의 바이트열로 파일을 알아보고, 읽은 바이트 위치를 저장한다. 이름·inode가 바뀌거나 재사용돼도 같은 파일인지 가린다.
- **역색인** — 전문 색인의 뼈대. 낱말 → 문서 목록. [data-structure/32-inverted-index](../../data-structure/32-inverted-index/2-summary.md).
- **레이블 → 청크 색인 + 압축** — 작은 색인으로 청크를 고르고, 청크는 무손실 압축한다. 줄이 많이 모일수록 압축이 잘 듣는다(실험 8절 (다)). [algorithm/33-lossless-compression-lz77-huffman](../../algorithm/33-lossless-compression-lz77-huffman/2-summary.md).
- **시간 구간 분할** — rollover한 인덱스·하루 단위 색인 테이블. 보존 삭제를 "구간 통째로 버리기"로 만든다. [database/33-partitioning-and-sharding](../../database/33-partitioning-and-sharding/2-summary.md).
- **지수 백오프 재시도** — exporter의 `retry_on_failure`. [06-retry-backoff-jitter](../06-retry-backoff-jitter/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 순서

1. 신호를 가른다. 잃어도 되는 운영 로그와 잃으면 안 되는 감사·업무 기록을 같은 파이프라인에 넣지 않는다([18](../18-logs-traces-audit-roles/2-summary.md)).
2. 구간을 그린다(동작·원리 1절의 그림). 구간마다 버퍼가 무엇이고 한도가 얼마인지 적는다.
3. 버틸 장애 시간을 정한다. "저장소가 N분 멈춰도 잃지 않는다"의 N을 정하고, 버퍼 크기를 거꾸로 계산한다(아래 3절).
4. 넘침 정책을 구간마다 고른다. 파일을 읽는 구간은 읽기를 멈추는 쪽, 앱이 직접 밀어 넣는 구간은 앱을 멈추게 할지 버릴지를 정한다.
5. 읽은 자리와 큐를 디스크에 둘지 정한다. 두면 중복을 받아들이는 것이다.
6. 저장 방식과 레이블·필드를 정한다(아래 4절). 보존 기간을 신호 종류·환경마다 정하고 설정에 적는다.
7. 파이프라인 자신의 지표와 경보를 건다(아래 5절).

### 2. 수집기 설정 — 읽은 자리와 큐를 디스크에 (OpenTelemetry Collector)

```yaml
extensions:
  file_storage/receiver:                 # 읽은 자리(fingerprint + offset)를 두는 곳
    directory: /var/lib/otelcol/file_storage/receiver
  file_storage/output:                   # exporter 의 큐를 두는 곳
    directory: /var/lib/otelcol/file_storage/output

receivers:
  file_log:
    include: [/var/log/pods/*/*/*.log]
    storage: file_storage/receiver       # 없으면 재시작 때 start_at(기본 end)부터 — 그 사이 줄을 건너뛴다

processors:
  memory_limiter:                        # 첫 processor 로 둔다
    check_interval: 1s
    limit_mib: 400                       # (예시 값)
    spike_limit_mib: 80                  # (예시 값) 권장 출발점은 limit 의 20%

exporters:
  otlp_grpc/gateway:
    endpoint: gateway.example.com:4317
    sending_queue:
      storage: file_storage/output       # 디스크 큐 — 설정하면 메모리 큐는 쓰지 않는다
      queue_size: 5000                   # (예시 값) 기본 1000, 단위는 sizer(기본 requests)
    retry_on_failure:
      max_elapsed_time: 10m              # (예시 값) 기본 300s. 이 시간이 지나면 그 배치를 버린다

service:
  extensions: [file_storage/receiver, file_storage/output]
  pipelines:
    logs:
      receivers: [file_log]
      processors: [memory_limiter]
      exporters: [otlp_grpc/gateway]
```

- contrib 저장소의 `examples/fault-tolerant-logs-collection/otel-col-config.yaml`과 Collector 문서 "Resiliency"의 예를 합쳐 주석을 단 것이다. **이 설정은 돌려 보지 않았다.** 부품 이름(`file_log`·`otlp_grpc`)은 2026-12-23의 main 브랜치 문서 표기이고, 쓰는 판의 문서로 확인한다.
- `file_storage`의 디렉터리가 컨테이너와 함께 사라지는 자리면 재시작 때 상태를 잃는다. 쿠버네티스에서는 유지되는 볼륨에 둔다(`filestorage` README).
- 디스크 큐를 쓰면 graceful shutdown은 큐를 비우지 않고, 남은 배치는 같은 저장소·같은 exporter 이름으로 다시 뜬 뒤에 보낸다(`exporterhelper` README).

### 3. 버퍼 크기 어림 — "몇 분을 버티나"

```text
 버티는 시간 = 버퍼 크기 ÷ 들어오는 속도

 파일 버퍼(쿠버네티스 기본):  10Mi × 5개 = 50Mi(컨테이너마다)
   평소 0.1 MiB/초로 쓰는 컨테이너      → 약 500초(8분쯤)를 버틴다          (속도는 예시)
   장애 중 5 MiB/초로 스택 트레이스 폭증 → 약 10초                          (속도는 예시)
```

- 직접 계산한 값이다(50 ÷ 0.1 = 500, 50 ÷ 5 = 10). 회전 기본값만 Kubernetes 문서의 값이다.
- 장애 때는 로그가 평소보다 훨씬 많이 나온다([15](../15-logging/2-summary.md) 장애 1). 버퍼는 평소 속도가 아니라 장애 때 속도로 잰다. 실험 6절의 C가 이 계산이 틀렸을 때의 모습이다.
- `kubectl logs`가 보여 주는 것은 가장 최근 파일 하나뿐이다(Kubernetes 문서: 40 MiB를 쓴 파드에서 최대 10 MiB). 회전으로 밀려난 줄은 저장소에 도착해 있어야 볼 수 있다.

### 4. 저장 방식 고르기

| 물음 | 전문 색인 쪽 | 레이블 색인 쪽 |
|---|---|---|
| 주로 무엇으로 찾나 | 줄 안의 임의의 낱말·필드 값으로, 레이블 조건 없이 | 서비스·환경 + 시간 범위를 먼저 주고 그 안에서 |
| 찾는 빈도 | 자주, 여러 사람이, 넓은 범위를 | 장애 때 가끔, 좁은 범위를 |
| 값을 치르는 곳 | 쓸 때와 저장(색인이 본문만큼 크다 — 실험 8절) | 읽을 때(스캔) |
| 깨지는 곳 | 필드가 끝없이 느는 로그(매핑 폭발) | 값이 끝없이 느는 레이블(카디널리티) |

- 요청 ID처럼 높은 카디널리티 값으로 자주 찾아야 하면: 레이블 색인에서는 레이블에 넣지 않고 structured metadata나 줄 본문에 두고, 시간 범위를 좁혀 찾는다. 요청의 시각을 모르면 느리다.
- 두 방식은 섞을 수 있다. 예: 최근 며칠은 빠르게 찾는 저장소에, 오래된 것은 싼 객체 저장소에. 이때 파이프라인의 게이트웨이가 갈라 보낸다.

### 5. 진단 — 파이프라인 자신의 신호

```bash
# 수집기 큐가 차는가 (OpenTelemetry Collector 자체 지표)
#   otelcol_exporter_queue_size / otelcol_exporter_queue_capacity   ← 1에 가까우면 곧 버린다 (Collector 문서 "Resiliency"가 권하는 것)
#   otelcol_exporter_send_failed_log_records                        ← 보내기에 실패한 수 (같은 문서가 권하는 것)
#   otelcol_exporter_enqueue_failed_log_records                     ← 큐에 못 넣어 버린 수 (exporterhelper README)
# Fluent Bit 로그에서 멈춤·재개
#   [warn] [input] <PLUGIN NAME> paused (mem buf overlimit)
# 레이블별 카디널리티 (Loki)
logcli series '{}' --since=1h --analyze-labels
# 끝에서 끝까지 걸리는 시간: 표식 줄을 하나 쓰고 저장소에서 보일 때까지를 잰다
echo "{\"msg\":\"pipeline-canary\",\"sentAt\":\"$(date -u +%FT%TZ)\"}"
```

- 지표 이름의 끝(`_log_records`)은 신호 종류에 따라 다르다(`_spans`·`_metric_points`). 이름은 v0.167.0의 `exporter/exporterhelper/documentation.md`에서 확인했다.
- 수집기의 드롭 지표가 0이어도 유실이 없다는 뜻은 아니다. 회전이 먼저 지운 줄은 어느 수집기 지표에도 없다(실험 6절 C). 앱이 쓴 줄 수(앱의 카운터 지표)와 저장소에 도착한 줄 수를 견줘야 보인다.

## 장애 시나리오와 대처

### 1. 저장소 장애 → 수집기 큐가 차고 그 뒤 로그가 조용히 사라진다

- 현상: 장애 조사 중 "하필 그 10분의 로그가 없다". 저장소가 복구된 뒤에도 그 구간은 비어 있다.
- 보이는 형태: 수집기 로그에 보내기 실패·재시도 줄. `otelcol_exporter_enqueue_failed_*`가 오른다. 실험 6절 A — 장애 30초에 2100줄 유실.
- 원인: 메모리 큐(기본 1000 배치)가 장애 시간보다 짧다. 넘침 정책이 "버린다"이고, 재시도는 300초 뒤 포기한다.
- 대처: 버틸 시간을 정하고 큐를 그만큼 키운다. 파일을 읽는 수집기는 읽기를 멈추는 쪽(`block_on_overflow`·`block`)으로 둔다. 네트워크를 건너는 구간에는 디스크 큐를 둔다. 큐 사용률에 경보를 건다.

### 2. 로그 폭증 → 수집기가 밀리는 동안 회전이 먼저 지운다

- 현상: 에러가 쏟아진 서비스의 로그만 군데군데 빈다. 수집기의 드롭 지표는 0이다.
- 보이는 형태: 실험 6절 C — 큐에서 버린 줄 0, 잃은 줄 6000. 앱의 로그 줄 수 카운터와 저장소의 줄 수가 맞지 않는다.
- 원인: 역압이 파일에서 끝난다. 앱은 멈추지 않고 쓰고, 회전은 수집기가 읽었는지 묻지 않고 오래된 파일을 지운다(쿠버네티스 기본 10Mi × 5).
- 대처: 장애 때 속도로 파일 버퍼를 계산해 회전 한도를 정한다. 같은 메시지 반복은 앱에서 비율 제한한다([15](../15-logging/2-summary.md) 장애 1). 수집기의 읽기 처리량과 저장소 수집 한도를 올린다. 쓴 줄 수와 도착한 줄 수를 견주는 지표를 둔다.

### 3. 수집기 재시작 뒤 구멍 또는 중복

- 현상: 수집기를 배포할 때마다 노드마다 몇 초씩 로그가 빈다. 또는 같은 줄이 두 번 보여 집계가 부풀려진다.
- 보이는 형태: 실험 6절 D(자리 저장 없음 — 600줄 유실)와 E(자리 저장 있음 — 400줄 중복).
- 원인: 읽은 자리를 메모리에만 두고 `start_at: end`로 다시 시작하면 그 사이 줄을 건너뛴다. 자리를 디스크에 두면 at-least-once라 중복이 생긴다.
- 대처: 자리와 큐를 유지되는 디스크에 둔다. 중복은 받아들이되, 로그 줄 수로 만든 집계는 정확한 수가 아님을 안다. 정확한 수가 필요한 것은 지표의 카운터로 센다([16](../16-metrics-and-golden-signals/2-summary.md)).

### 4. 레이블에 요청 ID·파드 이름을 넣었다 → 저장소가 429를 돌려주고 질의가 느려진다

- 현상: 새 서비스를 붙인 뒤 로그 수집이 간헐적으로 거절되고, 로그 질의가 전보다 훨씬 느리다. 객체 저장소에 작은 파일이 급격히 는다.
- 보이는 형태: 수집기 로그에 `429 Too Many Requests`(Loki의 `rate_limited`·`stream_limit`). 실험 8절 (다) — 스트림 24 → 57,443, 저장 2.64 MB → 11.18 MB.
- 원인: 값이 끝없이 느는 것을 레이블로 썼다. 스트림마다 청크가 따로 생겨 색인이 커지고 압축이 듣지 않는다.
- 대처: 레이블을 출처를 가리키는 고정 값으로 줄인다. 높은 카디널리티 값은 structured metadata나 본문으로 옮긴다. `logcli series --analyze-labels`로 레이블별 값 수를 본다. 전문 색인 쪽의 같은 사고는 매핑 폭발이며, 필드 수 한도(기본 1000)와 명시적 매핑으로 막는다.

### 5. 보존 설정이 없다 → 저장소가 찬다. 급히 줄였다 → 필요한 로그까지 지워졌다

- 현상: 로그 저장소의 디스크·청구액이 달마다 오른다. 또는 비용을 줄이려 보존 기간을 줄인 다음 날, 지난달 장애의 로그를 찾을 수 없다.
- 보이는 형태: Loki에서 보존을 켜지 않아 로그가 무기한 남아 있다. 줄인 뒤에는 Compactor가 새 기간 밖의 기존 청크를 지웠다.
- 원인: 기본값이 "지우지 않는다"이다. 보존 기간 변경은 앞으로 들어올 데이터가 아니라 이미 있는 데이터에 적용되고, 삭제는 되돌릴 수 없다.
- 대처: 보존 기간을 신호·환경마다 정해 설정에 적는다. 줄이기 전에 그 기간 밖에서 필요한 것(진행 중인 사후 분석 등)을 따로 빼 둔다. 삭제 지연(`retention_delete_delay`) 안에 설정을 다시 확인한다. 오래 남겨야 하는 기록은 처음부터 다른 경로에 둔다([18](../18-logs-traces-audit-roles/2-summary.md)).

### 6. 파이프라인이 죽었는데 아무도 모른다

- 현상: 로그 기반 경보가 며칠째 조용하다. 장애가 나고서야 로그가 사흘 전부터 들어오지 않았음을 안다.
- 보이는 형태: 저장소의 수집량 그래프가 0이거나 일부 노드만 0. "에러 줄 수 > N" 경보는 줄이 없으니 울리지 않는다.
- 원인: 수집기가 죽었거나 인증이 만료됐거나 설정이 잘못됐다. 신호가 없는 것과 문제가 없는 것을 경보가 가리지 못한다.
- 대처: 출처마다 "최근 N분 동안 줄이 0"에 경보를 건다. 표식 줄을 주기적으로 쓰고 끝에서 도착을 확인한다(적용 5절). 경보 경로 자체의 감시는 [43](../43-alerting-and-on-call/2-summary.md) 장애 5의 dead man's switch와 같다. 게이트웨이는 여러 대로 두고 앞에 로드 밸런서를 둔다.

## 핵심 문장

- 파이프라인은 버퍼의 사슬이다. 한 구간이 막히면 그 앞 버퍼가 차고, 다 차면 위로 역압을 걸거나 버린다. 어느 쪽인지는 설정이 정한다.
- 파일을 읽는 수집기는 읽기를 멈추면 파일이 버퍼가 된다. 그 한도는 회전이며, 회전이 지운 줄은 수집기의 드롭 지표에 없다(실험: 큐에서 버림 0, 유실 6000).
- 읽은 자리와 큐를 디스크에 두면 재시작에서 잃지 않는 대신 중복을 받는다(실험: 유실 600 → 0, 중복 0 → 400).
- 전문 색인은 쓸 때와 저장에서 값을 치르고 어떤 낱말로든 바로 찾는다. 레이블 색인은 색인이 거의 없고 읽을 때 스캔으로 값을 치른다(실험: 색인 4.74 MB 대 2.1 KB, 스캔 5줄 대 4,840~200,000줄).
- 레이블 색인은 레이블 값이 끝없이 늘면 깨진다. 요청 ID를 레이블로 넣자 저장이 2.64 MB에서 11.18 MB가 됐다(실험).
- 보존은 기본값이 "지우지 않는다"인 곳이 있고, 줄이는 것은 이미 있는 데이터에 적용되며 되돌릴 수 없다.

## 관련 주제·근거

- 선행
  - [12-backpressure-and-load-shedding](../12-backpressure-and-load-shedding/2-summary.md) — 역압·셰딩·큐 정책
  - [15-logging](../15-logging/2-summary.md) — 앱이 로그를 내보내는 데까지
  - [16-metrics-and-golden-signals](../16-metrics-and-golden-signals/2-summary.md) — 카디널리티, 시계열 저장
- 후속·연결
  - [17-distributed-tracing](../17-distributed-tracing/2-summary.md) — 같은 수집기를 지나는 다른 신호
  - [18-logs-traces-audit-roles](../18-logs-traces-audit-roles/2-summary.md) — 이 경로에 넣으면 안 되는 기록
  - [43-alerting-and-on-call](../43-alerting-and-on-call/2-summary.md) — 파이프라인 위에 서는 경보, 경보 경로의 감시
  - [50-sidecar-ambassador-and-service-mesh](../50-sidecar-ambassador-and-service-mesh/2-summary.md) — sidecar 배치
  - [distributed/17-queues-logs-and-delivery-semantics](../../distributed/17-queues-logs-and-delivery-semantics/2-summary.md) — 전달 보장 · [distributed/21-kafka-internals](../../distributed/21-kafka-internals/2-summary.md) — 구간 사이에 메시지 큐를 둘 때
  - [database/46-full-text-search-and-analyzers](../../database/46-full-text-search-and-analyzers/2-summary.md) · [data-structure/32-inverted-index](../../data-structure/32-inverted-index/2-summary.md) — 전문 색인의 안쪽
  - [data-engineering/12-data-retention-and-erasure](../../data-engineering/12-data-retention-and-erasure/2-summary.md) — 보존과 삭제 일반
- 문서·명세 (모두 2026-12-23 열람)
  - OpenTelemetry Collector 문서 "Architecture" <https://opentelemetry.io/docs/collector/architecture/> · "Agent deployment pattern" <https://opentelemetry.io/docs/collector/deploy/agent/> · "Gateway deployment pattern" <https://opentelemetry.io/docs/collector/deploy/gateway/> · "Resiliency" <https://opentelemetry.io/docs/collector/resiliency/>
  - OpenTelemetry Collector 저장소(최신 릴리스 v0.167.0, 2026-12-09) `exporter/exporterhelper/README.md`(sending_queue·retry_on_failure 기본값, Persistent Queue) · `processor/memorylimiterprocessor/README.md` · `processor/batchprocessor/README.md`(deprecated 2026-11-24) · `exporter/exporterhelper/documentation.md`(자체 지표 이름) <https://github.com/open-telemetry/opentelemetry-collector>
  - opentelemetry-collector-contrib `receiver/filelogreceiver/README.md`(storage · start_at · fingerprint_size) · `extension/storage/filestorage/README.md` · `examples/fault-tolerant-logs-collection/` <https://github.com/open-telemetry/opentelemetry-collector-contrib>
  - OTLP 명세 — "OTLP/HTTP Throttling" · "Retryable Response Codes" · "Duplicate Data" <https://github.com/open-telemetry/opentelemetry-proto/blob/main/docs/specification.md>
  - Grafana Loki 문서 "Loki overview" · "Understand labels" · "Cardinality" <https://grafana.com/docs/loki/latest/get-started/> · v3.7.11(2026-11-27) "Log retention"(`docs/sources/operations/storage/retention.md`) · 설정 문서(`docs/sources/shared/configuration.md` — limits 기본값) · "Enforce rate limits and push request validation"(`docs/sources/operations/request-validation-rate-limits.md`) <https://github.com/grafana/loki/tree/v3.7.11/docs/sources>
  - Elasticsearch 문서 "index"(매핑 옵션) · "Text field type" · "Mapping limit settings" <https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/mapping-index> · "Data streams" · "Index lifecycle management" · "Data tiers" · "Near real-time search" <https://www.elastic.co/docs/manage-data/lifecycle/index-lifecycle-management>
  - Fluent Bit 문서 "Buffering" · "Backpressure" · "Tail"(input) <https://docs.fluentbit.io/manual/administration/backpressure>
  - Vector 문서 "Buffering model" · "End-to-end acknowledgements" <https://vector.dev/docs/architecture/buffering-model/>
  - Kubernetes 문서 "Logging Architecture"(로그 회전 기본값, 노드 로깅 에이전트) <https://kubernetes.io/docs/concepts/cluster-administration/logging/>
  - Google, The Site Reliability Workbook 4장 "Monitoring" — Sources of Monitoring Data <https://sre.google/workbook/monitoring/>
- 실험 목록
  - A~E(동작·원리 6절): 회전하는 파일을 따라 읽는 수집기 모형 — 넘침 정책(읽고 버림 / 읽기를 멈춤) × 장애 30초·120초, 재시작 × 읽은 자리 저장 유무. Python 3.12.3, Linux 7.0, ext4, 가상 시간.
  - (가)(나)(다)(동작·원리 8절): 로그 200,000줄을 전문 색인 / 레이블 색인 / 요청 ID를 레이블로 넣은 레이블 색인으로 저장한 크기, 요청 ID 한 건 질의의 스캔 줄 수와 시간. Python 3.12.3, zlib 1.3, 여섯 번 실행.
  - 돌리지 않은 것: OpenTelemetry Collector · Fluent Bit · Vector · Loki · Elasticsearch 자체(설정 예와 기본값은 문서에서 옮겼다).
