# 로드맵의 새 주제 — reliability

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 55-telemetry-pipeline-and-log-storage — 텔레메트리 파이프라인과 로그 저장

### 범위

- 로그 한 줄이 앱 밖으로 나온 뒤의 길: 네 구간(만드는 곳 · 에이전트 · 게이트웨이 · 저장소)과 구간마다의 버퍼 · 한도.
- 수집기 한 대의 안(receiver · processor · exporter, `memory_limiter`, `sending_queue` 와 재시도의 기본값), 에이전트와 게이트웨이의 배치와 맞바꿈.
- 버퍼가 찼을 때의 세 길(기다림 · 버림 · 디스크 큐)을 OpenTelemetry Collector · Vector · Fluent Bit 의 설정으로, 구간 사이의 신호(OTLP 의 429 · 503 · `Retry-After`).
- 파일을 따라 읽기: fingerprint 와 offset, 읽은 자리를 디스크에 둘 때의 at-least-once.
- 로그 저장의 두 방식(전문 색인 — Elasticsearch, 레이블 색인 — Grafana Loki), 레이블 카디널리티와 저장소의 한도, 보존과 비용(ILM 의 rollover 와 단계 · Loki Compactor 의 보존).
- 장애 여섯: 저장소 장애와 큐 넘침 · 폭증과 회전 · 재시작 뒤의 구멍과 중복 · 레이블 폭발과 429 · 보존 설정 · 조용히 죽은 파이프라인.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 9 · 새 질문 1 · 통합 1) · `metadata.md`.
- 읽는 자리: 18(네 기록의 역할) 뒤, 19(성능 측정) 앞. 폴더 번호는 55 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.4 절에 줄을 더하고 README 는 생성기로 다시 만들었다).

### 이미 있어 뺀 것과 가리킨 글

- 역압 · 셰딩의 정의와 큐 정책 실험은 `reliability/12` 가 다룬다 — 다시 정의하지 않고, 수집기들이 그 선택을 어떤 설정으로 드러내는지만 썼다.
- 앱 안의 로깅(구조화 로그 · 비동기 appender · 요청 단위 샘플링 · Docker `json-file` 의 회전 기본값)은 `reliability/15` — 가리키기만 했다.
- 카디널리티의 정의와 시계열 저장은 `reliability/16` 6 · 7절 — 정의는 가리키고 "스트림 수 = 레이블 조합 수"만 더했다.
- 네 기록의 구분과 감사 기록의 경로는 `reliability/18`, 경보 경로의 감시(dead man's switch)는 `reliability/43`, sidecar 배치 일반은 `reliability/50`, 재시도는 `reliability/06`.
- 전달 보장의 정의는 `distributed/17`, 역색인의 구조는 `data-structure/32`, 분석기는 `database/46`, WAL 은 `database/19`, 파티션 삭제는 `database/29` · `database/33`, 개인정보의 보존 · 삭제는 `data-engineering/12` — 모두 한 줄로 가리켰다.
- 호스트 한 대의 저널과 logrotate 설정은 `os` 쪽 새 주제의 몫이라 뺐다(쿠버네티스 kubelet 의 회전 기본값만 버퍼의 한도로 썼다).
- 낱말 검색(Loki · filelog · Fluent Bit · sending_queue · 수집기): `cs/` 에서 걸린 글은 `reliability/15`(수집기를 한 줄로 넘김)와 `reliability/50`(sidecar 의 예)뿐이었고, `languages/` · `playground/` 에는 이 범위를 다루는 글이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-23)

- OpenTelemetry Collector 문서 "Architecture" · "Agent deployment pattern" · "Gateway deployment pattern" · "Resiliency" — pipeline 의 꼴 · 두 배치의 Trade-offs · 유실 조건 · WAL · 권하는 자체 지표. <https://opentelemetry.io/docs/collector/>
- opentelemetry-collector 저장소 — `exporter/exporterhelper/README.md`(`sending_queue` · `retry_on_failure` 기본값 · 넘침 때의 동작 · Persistent Queue · graceful shutdown), `exporter/exporterhelper/documentation.md`(자체 지표 이름), `processor/memorylimiterprocessor/README.md`(영구적이지 않은 오류 · 첫 processor · 20%), `processor/batchprocessor/README.md`(deprecated 2026-11-24). 최신 릴리스가 v0.167.0(2026-12-09)임을 릴리스 API 로 확인했다. <https://github.com/open-telemetry/opentelemetry-collector>
- opentelemetry-collector-contrib — `receiver/filelogreceiver/README.md`(`storage` · `start_at` 기본 `end` · `fingerprint_size` 1000 · 뒤 부품에서 버려질 수 있다는 한계), `extension/storage/filestorage/README.md`(유지되는 볼륨), `examples/fault-tolerant-logs-collection/`(설정 예). <https://github.com/open-telemetry/opentelemetry-collector-contrib>
- OTLP 명세 — "OTLP/HTTP Throttling" · "Retryable Response Codes" · "Duplicate Data". <https://github.com/open-telemetry/opentelemetry-proto/blob/main/docs/specification.md>
- Grafana Loki 문서 — "Loki overview" · "Understand labels" · "Cardinality"(높은 카디널리티의 예 여섯 · `logcli series --analyze-labels`) · "Loki architecture". v3.7.11(2026-11-27 — 릴리스 API 로 확인) 태그의 "Log retention" · 설정 문서(limits 와 compactor 기본값) · "Enforce rate limits and push request validation"(429 · `rate_limited` · `stream_limit`). main 가지의 "Log retention"(기간을 줄이면 기존 데이터에도 적용 · 되돌릴 수 없음). <https://github.com/grafana/loki/tree/v3.7.11/docs/sources>
- Elasticsearch 문서 — "index"(기본 `true`) · "Text field type" · "Mapping limit settings"(1000) · "Mapping explosion" · "Dynamic mapping" · "Data streams" · "Index lifecycle management"(50GB · 7일 · 30일의 예) · "Data tiers" · "Near real-time search" · "Text analysis" · "Index basics". <https://www.elastic.co/docs/>
- Fluent Bit 문서 — "Buffering"(`memrb` · `storage.total_limit_size`) · "Backpressure"(`mem_buf_limit` 과 pause · HTTP 계열 input 의 동작) · "Tail"(at-least-once) · "Scheduling and retries". <https://docs.fluentbit.io/manual/>
- Vector 문서 — "Buffering model"(`block` 이 기본 · `drop_newest` · disk buffer 의 I/O 오류) · "End-to-end acknowledgements". <https://vector.dev/docs/architecture/buffering-model/>
- Kubernetes 문서 "Logging Architecture" — `containerLogMaxSize` 10Mi · `containerLogMaxFiles` 5 · `kubectl logs` 의 예 · 노드 로깅 에이전트. <https://kubernetes.io/docs/concepts/cluster-administration/logging/>
- Google, The Site Reliability Workbook 4장 "Monitoring" — "append-only record of events" 와 지연의 문장. <https://sre.google/workbook/monitoring/>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 회전하는 파일을 따라 읽는 수집기 모형 A ~ E(Python 3.12.3 · Linux 7.0 · ext4 · 가상 시간). 끊긴 작업을 이으면서 다시 돌려 글의 출력과 글자까지 같음을 봤다. 정리 글의 코드 여덟 줄은 돌린 소스와 같다.
- 돌렸다 — 로그 200,000줄을 전문 색인 / 레이블 색인 / 요청 ID 를 레이블로 넣은 색인으로 저장한 크기와 질의(Python 3.12.3 · zlib 1.3). 앞선 세 번에 세 번을 더 돌렸다. 크기 · 줄 수 · 청크 수는 여섯 번 모두 같았고 시간만 달라서, 글의 시간 범위를 여섯 번의 값으로 고쳤다.
- 돌리지 않았다 — OpenTelemetry Collector · Fluent Bit · Vector · Loki · Elasticsearch 자체(Docker 를 쓰지 않는다). 설정 예와 기본값은 문서에서 옮겼고 글에 "돌려 보지 않았다"고 밝혔다. `logcli` 명령도 문서의 것을 옮겼다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/15-logging/2-summary.md` — 동작·원리 1절의 "③ 수집기가 읽어 보낸다" 그림 아래나 "관련 주제·근거"의 후속에 한 줄: 수집기 아래의 길은 `[55-telemetry-pipeline-and-log-storage](../55-telemetry-pipeline-and-log-storage/2-summary.md)`.
- `cs/reliability/18-logs-traces-audit-roles/2-summary.md` "관련 주제·근거"의 후속 — 운영 로그가 지나는 경로와 보존.
- `cs/reliability/12-backpressure-and-load-shedding/2-summary.md` "관련 주제·근거" — 수집기에서의 넘침 정책의 사례.
- `cs/reliability/16-metrics-and-golden-signals/2-summary.md` — 6절(카디널리티)이나 "관련 주제·근거"에 한 줄: 로그 저장소의 레이블 카디널리티.
- `cs/reliability/43-alerting-and-on-call/2-summary.md` 장애 5 근처나 "관련 주제·근거" — 로그 기반 경보가 조용할 때(파이프라인이 죽은 경우).
- `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` "관련 주제·근거" — 수집기의 에이전트 · 게이트웨이 배치.

### 확인하지 못한 것

- Collector 두 저장소의 README 를 어느 가지 · 태그에서 받았는지는 받은 파일에 남아 있지 않다(끊긴 작업을 이으면서 다시 받지 않았다). 부품 이름 `file_log` · `otlp_grpc` 와 기본값이 v0.167.0 태그의 파일과 글자까지 같은지는 대조하지 않았다(글에 "쓰는 판의 문서로 확인한다"고 적었다).
- Elasticsearch · Fluent Bit · Vector 의 문서는 판이 붙지 않은 지금의 문서를 받았다. 어느 판부터의 동작인지는 가리지 않았다.
- Loki 의 "기간을 줄이면 기존 데이터에도 적용된다"는 경고는 main 가지 문서에만 있고 v3.7.11 문서에는 없다. v3.7.11 의 실제 동작을 돌려 확인하지는 않았다.
- 적용 2절의 Collector 설정은 예와 문서를 합쳐 만든 것이고 돌려 보지 않았다.
- 실험 둘은 모형이다. 실제 수집기와 저장소의 수치(색인 대 본문의 비, 스캔 시간)를 뜻하지 않는다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 70여 개(수치 · 기본값 · 판 번호 · 날짜 · 인용 · 코드 예 · 실험 출력)를 출처를 새로 받아 대조했다(2026-12-23 — Collector · contrib 는 v0.167.0 태그와 main, Loki 는 v3.7.11 태그와 main, 나머지는 지금의 문서). 기본값 · 판 · 날짜 · 영문 인용은 모두 출처와 같았고, v0.167.0 태그의 `filelogreceiver` README 와 contrib 예도 `file_log` · `otlp_grpc` 표기임을 확인했다(위 "확인하지 못한 것"의 첫 항목은 이로써 풀렸다). 실험 둘은 다시 돌려 크기 · 줄 수 · 유실 · 중복이 글과 같았다. 고친 것은 넷이다. ① 실험 D 의 600줄을 "재시작 5초 동안 쓰인 줄과 죽을 때 큐에 있던 줄"이라 했으나, 모형을 다시 돌려 보니 죽을 때 큐는 비어 있었고 600줄은 죽은 틱부터 다시 뜬 틱까지 6틱 동안 쓰인 줄이다 — 정리 글 관찰 4 · 정답 5 · 단계 학습 Q5 의 힌트와 정답의 요소를 바로잡았다. ② 질문 2 가 묻는 "큐를 네트워크를 건너는 구간에 집중하는 까닭"이 정리 글에 없었다 — Collector 문서 "Resiliency"의 까닭(앱과 로컬 에이전트 사이는 로컬 네트워크라 덜 중요하고, 큐를 두면 에이전트가 없을 때 앱에 해가 될 수 있다)을 정리 글 3절에 더하고 정답 2 · 정답의 요소를 그에 맞췄다. ③ 적용 5절이 `otelcol_exporter_enqueue_failed_*`까지 "Resiliency 가 권하는 것"이라 했으나 그 문서가 권하는 것은 queue_size · queue_capacity · send_failed 이고, enqueue_failed 는 exporterhelper README 에 있다 — 지표마다 출처를 나눠 적었다. 남은 약한 곳: 실험 둘은 모형이라 실제 도구의 수치를 뜻하지 않고, 적용 2절의 Collector 설정과 Loki "기존 데이터에도 적용"(main 문서에만 있는 경고)의 v3.7.11 동작은 돌려 보지 않았다.
