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

## 56-configuration-change-safety — 설정 변경의 안전

### 범위

- 설정 변경이 코드 변경과 같은 힘을 갖는데 지나는 길이 짧다는 것, 안전한 반영의 세 성질(단계적 · 되돌리기 · 조종을 잃지 않기)과 밀폐(hermetic).
- 변경이 지나는 게이트 넷(정적 검증 · 리뷰와 판 기록 · 단계적 반영 · 받는 쪽 검사)과 설정 사고의 세 종류(흔한 오류 · 미묘한 오류 · 올바른 설정이 코드 버그를 드러냄), 게이트마다 잡는 것과 못 잡는 것.
- 받는 쪽의 방어(검사 → 통째로 교체 → 직전 정상본), 설정이 실제로 적용되는 때(Kubernetes ConfigMap 의 환경 변수 · 볼륨 · `subPath` · `immutable`), 단계와 bake 정하기, 긴급 경로.
- 장애 여섯: 전역 즉시 반영 · 카나리 통과 뒤 전체에서 실패 · 되돌렸는데 복구 안 됨 · 일부만 새 값 · 받는 쪽의 조용한 거절 · 설정과 코드의 판 불일치.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 10 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 24(피처 플래그의 수명) 뒤, 25(고가용성 토폴로지) 앞. 폴더 번호는 56 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.5 절의 24 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다 — 생성기는 표에서 이 줄을 11.5 절의 끝에 놓는다).

### 이미 있어 뺀 것과 가리킨 글

- 설정의 정의 · 빌드와 릴리스의 분리 · 기동 때의 검증은 `software-design/48` — 다시 쓰지 않고 가리켰다(48 의 장애 5 "설정 변경도 새 릴리스로"가 이 주제의 출발점이다).
- 롤링 · 카나리 · 되돌릴 수 있는 변경의 판정 · 같은 시각의 대조군과 견주는 카나리 판정은 `reliability/23`, 플래그의 유형 · 기본값 · 제거 순서 · 결정적 해시 버킷은 `reliability/24` — 정의하지 않고 절 번호로 가리켰다.
- 사건의 복원은 기존 실사건 주제에 있다: CrowdStrike 채널 파일 291 은 `reliability/53`, Knight Capital 과 Cloudflare WAF(2019)는 `engineering-practice/20`. 이 주제는 그 둘을 다시 쓰지 않고, 거기에 없는 사건 셋(Cloudflare 2025-11-18 · 2025-12-05, Google Cloud 2025-06-12)만 장애 시나리오의 근거로 짧게 썼다.
- `rename` 의 원자성과 크래시 때의 조건은 `os/24`, fail-open · fail-closed 의 정의는 `security/01`, 셀 단위의 피해 범위는 `reliability/51`, 메시 설정 오류는 `reliability/50` 장애 4, 재시도의 백오프는 `reliability/06`, 호환 규칙은 `api-design/07` — 한 줄로 가리켰다.
- 설정 언어의 설계(Workbook 14장 앞부분과 15장의 Jsonnet)와 코드형 인프라 · GitOps 는 뺐다(뒤쪽은 `engineering-practice` 의 새 주제 몫).
- 낱말 검색(설정 변경 · 설정 반영 · last-known-good · 직전 정상 · config push): `cs/` 에서 걸린 글은 위에 든 것과 사건을 한 줄로 드는 글들뿐이었고, 반영 절차 자체를 다루는 글은 없었다. `languages/` · `playground/` 에는 이 범위를 다루는 글이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-23)

- Google, The Site Reliability Workbook 14장 "Configuration Design and Best Practices" — 설정과 코드의 차이, "Safe Configuration Change Application"의 세 성질 · 밀폐 · 화면 해상도와 방화벽의 예, "Semantic validation", "Ownership and Change Tracking". <https://sre.google/workbook/configuration-design/>
- 같은 책 부록 C "Results of Postmortem Analysis" — 표 C-1(2010–2017, Binary push 37% · Configuration push 31%). <https://sre.google/workbook/postmortem-analysis/>
- Tang 외, "Holistic Configuration Management at Facebook"(SOSP 2015) — 3.1 · 3.3절(validator · 오류 방지의 다섯 수단 · canary spec 의 단계), 3.4절(프록시의 디스크 캐시), 6.3절(카나리 약 10분 · 베이스라인 지연 약 14.5초), 6.4절(세 사례 · 석 달의 16% · 42% · 36% · 22%). PDF 를 `pdftotext` 로 풀어 읽었다. <https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/008-tang.pdf>
- Cloudflare 블로그 — "Cloudflare outage on November 18, 2025"(feature file · 5분마다 생성 · 한도 200 과 약 60 · 시각 · 후속 조치), "Cloudflare outage on December 5, 2025"(두 변경이 나간 두 길 · 킬 스위치 · fail-open 계획), "Code Orange: Fail Small"(2025-12-19 — 설정과 소프트웨어 배포의 차이 · "rarely necessary" · break glass). <https://blog.cloudflare.com/18-november-2025-outage/> · <https://blog.cloudflare.com/5-december-2025-outage/> · <https://blog.cloudflare.com/fail-small-resilience-plan/>
- Google Cloud 사고 보고서 2025-06-12 — 정책 변경과 전역 복제 · 플래그 보호 없음 · red-button 40분 · us-central-1 약 2시간 40분 · 백오프 없음 · 조치. <https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW>
- AWS AppConfig 사용자 안내서 — 배포 전략(Linear · Exponential 의 `G*(2^N)` · bake time), 미리 정의된 전략 넷, validator(JSON Schema · Lambda). <https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-deployment-strategy.html>
- AWS Builders' Library "Automating safe, hands-off deployments" — 설정 전용 파이프라인과 자동 되돌리기. <https://aws.amazon.com/builders-library/automating-safe-hands-off-deployments/>
- Kubernetes — 문서 "ConfigMaps"(website 저장소 main 의 원문: 마운트한 ConfigMap 의 갱신 · 환경 변수 · `subPath` · Immutable ConfigMaps v1.21 stable), kubernetes 저장소 master 의 `pkg/volume/util/atomic_writer.go`(Write 의 주석 열두 단계), kubectl 참조 "kubectl rollout restart". <https://kubernetes.io/docs/concepts/configuration/configmap/>
- Helm 문서 "Chart Development Tips and Tricks" — Automatically Roll Deployments(helm-www 저장소 main 의 원문). <https://helm.sh/docs/howto/charts_tips_and_tricks/>
- nginx 문서 "Controlling nginx"(Changing Configuration) · "Command-line parameters"(`-t`). <https://nginx.org/en/docs/control.html>
- 받았지만 글에 쓰지 않은 것: Workbook 15장 · 16장, SRE 책 8장(설정 패키지의 네 방식).

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 반영 방식 × 결함 모형(인스턴스 1000대 · 가상 시간 · Python 3.12.7 · Linux 7.0). 세 번 돌려 출력이 글자까지 같았다. 정리 글의 코드 여덟 줄은 돌린 소스와 같다. 단계 학습의 바꾼 질문 둘(알아채기 20초 · 임계 5%)의 답도 값을 바꿔 돌려 확인했다.
- 돌렸다 — 읽는 중에 바뀌는 설정 파일(실제 파일 · 실제 스레드 · ext4). 세 번 돌렸고 덮어쓰기의 수는 실행마다 달라 범위로 적었다. "판이 섞인" 읽기는 따로 돌려 앞쪽과 뒤쪽이 이웃한 두 판인 것을 확인했다.
- 돌렸다 — 설정 보관함(Java, JDK 21.0.5 temurin). 정리 글의 코드는 돌린 소스에서 `main` 을 뺀 것이다.
- 돌리지 않았다 — nginx · Kubernetes · Helm · AWS AppConfig 자체(Docker 를 쓰지 않는다). 동작과 수치는 문서에서 옮겼고 글에 그렇게 밝혔다. 적용 5절의 명령도 돌리지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/software-design/48-configuration-and-12factor/2-summary.md` — 장애 5 "설정 변경이 릴리스 없이 일어나 되돌릴 수 없다"의 대처 줄 끝이나 "관련 주제·근거"의 후속에 한 줄: 설정 변경의 반영 절차는 `[reliability/56-configuration-change-safety](../../reliability/56-configuration-change-safety/2-summary.md)`.
- `cs/reliability/24-feature-flag-lifecycle/2-summary.md` "관련 주제·근거"의 후속 — 플래그 값을 포함한 설정 변경의 단계적 반영.
- `cs/reliability/23-deployment-strategies/2-summary.md` "관련 주제·근거"의 후속 — 코드가 아닌 설정의 배포.
- `cs/reliability/53-reliability-incidents/2-summary.md` — 장애 5 "'설정이라서' 한 번에 내보낸다"의 대처 줄이나 적용 2절 점검 목록의 CrowdStrike 줄.
- `cs/engineering-practice/20-practice-incidents/2-summary.md` — 적용 3절 "규칙·설정 변경의 배포 파이프라인"이나 "관련 주제·근거".
- `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` 장애 4 "메시 설정 오류 하나가 전 서비스 장애"의 대처 줄, `cs/reliability/51-cells-stamps-and-blast-radius/2-summary.md` 의 "배포·설정 변경은 셀 웨이브로" 줄.

### 확인하지 못한 것

- Kubernetes · Helm 의 문서와 소스는 main · master 가지의 지금 글을 받았다. 어느 판의 것인지는 가리지 않았다(`immutable` 의 v1.21 stable 만 문서의 표기다).
- AWS AppConfig · nginx 의 문서는 판이 붙지 않은 지금의 문서다.
- Facebook 논문의 수치(16% · 42 · 36 · 22% · 14.5초 · 약 10분)는 2015년의 것이다. 지금의 값은 알 수 없다.
- 동작·원리 4절 표의 "주로 잡는 게이트" 열은 논문의 문장을 이 글의 게이트 넷에 놓은 해석이다(글에 그렇게 적었다). 논문에 그 표는 없다.
- Cloudflare 의 "Code Orange" 계획은 계획이다. 그 뒤 실제로 무엇이 바뀌었는지는 찾아보지 않았다.
- 실험 6절은 모형이다. 알아채는 시간 60초 · 전파 5초 · 단계의 비율은 내가 정한 값이고 실제 시스템의 수치가 아니다.
- 적용 5절의 지표 이름(`app_config_version_info` · `app_config_rejected_total`)은 예시다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 90여 개(수치 · 비율 · 날짜 · 시각 · 판 번호 · 기본값 · 인용 · 코드 예 · 실험 출력)를 출처를 새로 받아 대조했다(2026-12-23 — Workbook 14장과 부록 C, Facebook 논문 PDF, Cloudflare 글 셋, Google Cloud 보고서, AppConfig 안내서 셋, Builders' Library, Kubernetes 문서와 `atomic_writer.go`(master), Helm · nginx 문서, kubectl 참조). 수치 · 비율 · 시각 · 절 번호 · 영문 인용은 모두 출처와 같았다. 실험 셋을 다시 돌렸다. 반영 모형은 출력이 글자까지 같았고 단계 학습의 바꾼 질문 둘(알아채기 20초 → 10대 · 임계 5% → 100대)도 맞았다. Java 설정 보관함은 출력이 같았다. 읽는 중에 바뀌는 파일은 세 가지 깨진 모습과 이름 바꾸기의 0은 같았으나 수는 글의 세 번의 범위 밖으로 나왔다. 고친 것은 넷이다. ① 5절의 AtomicWriter 를 "`..data` 심볼릭 링크를 새 디렉터리로 rename"이라 했으나, 소스 주석의 단계는 새 디렉터리를 가리키는 임시 링크 `..data_tmp`를 만들어 `..data`로 rename 하는 것이다 — 정리 글 5절과 정답 7을 바로잡았다. ② Google Cloud 의 red-button 롤아웃이 "시작 40분 안에" 끝났다는 말은 보고서의 "Within 40 minutes of the incident"이므로 "사고 시작 뒤 40분 안에"로 고쳤다(정리 글 장애 3 · 정답 10). ③ 단계 학습 Q10 힌트의 "재시도에 백오프가 없었다"는 보고서가 다시 뜨는 작업의 몰림(herd)에 대해 말한 것이라 "다시 뜰 때"로 고쳤다. ④ 실험 7절에 따로 세 번 더 돌린 수(덮어쓰기 읽기 4328~5132번 · 판이 섞임 2~5)와 수가 부하에 따라 달라진다는 것을 덧붙였다. 남은 약한 곳: 실험 6절은 정한 값의 모형이고, "판이 섞인" 읽기가 두 판의 길이가 같을 때 나온다는 조건은 따로 반증하지 않았으며, nginx · Kubernetes · Helm · AppConfig 의 동작은 문서로만 확인했다.

## 54-container-orchestration-and-reconciliation — 컨테이너 오케스트레이션과 조정 루프 (앞 편 — 조정 모델)

### 범위

- 명령형과 선언형, 객체의 spec(원하는 상태)과 status(실제 상태), 조정 루프의 세 걸음과 그것이 장애에 강한 까닭.
- 레벨 방식과 엣지 방식, 필드가 동작이 아니라 상태여야 하는 까닭, 조정 함수의 멱등.
- 컨트롤 플레인의 구성(API 서버 · etcd · 컨트롤러 매니저 · 스케줄러 · kubelet)과 "모든 대화는 API 서버를 거친다", Borg · Omega 와의 차이.
- watch 와 `resourceVersion`(목록 뒤 watch · `410 Gone` · `409 Conflict`), 컨트롤러의 사슬(Deployment → ReplicaSet → 스케줄러 → kubelet), 레이블 · 소유자 참조 · finalizer, 리더 선출과 컨트롤 플레인이 멈췄을 때.
- 장애 여섯: 손으로 고친 것이 되돌아감 · 한 필드의 두 주인 · 수렴하지 않는 선언 · 지워지지 않는 객체 · 컨트롤 플레인 장애 · 응답 없는 노드.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 11 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 21(확장의 원리) 뒤, 23(배포 전략) 앞. 폴더 번호는 54 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.5 절의 23 줄 위에 줄을 더하고 README 는 생성기로 다시 만들었다).
- 두 편 가운데 앞 편이다. 파드의 안 · 워크로드 종류(StatefulSet · DaemonSet · Job) · probe · 자원의 요청과 한도 · 스케줄링 제약은 뒤 편(60)의 몫이라 쓰지 않았다. 파드와 Service 는 이 글을 읽는 데 필요한 한 줄씩만 풀었다.

### 이미 있어 뺀 것과 가리킨 글

- HPA 의 식 · 주기 · 안정화 창은 `reliability/41`(그 1절이 "제어 루프"를 HPA 에 한해 푼다) — 다시 쓰지 않고, 자동 확장기가 `replicas` 한 필드만 고친다는 것과 두 주인의 충돌만 썼다.
- Deployment 의 롤링 값(maxSurge · maxUnavailable · progressDeadlineSeconds)과 멈춘 배포의 판정은 `reliability/23` 2절, 파드의 종료 순서는 `reliability/14`, probe 의 기본값과 존 분산은 `reliability/25` — 가리키기만 했다.
- etcd 와 Raft · 과반을 잃었을 때의 실험은 `distributed/11`, 리스와 리더 선출은 `distributed/10`, fencing 은 `distributed/12`, 오케스트레이션과 코레오그래피의 맞바꿈은 `distributed/23`, 부분 실패는 `distributed/03` — 정의하지 않고 가리켰다.
- 낙관적 동시성 제어는 `database/17`, 멱등은 `reliability/13`, 백오프는 `reliability/06`, 토큰 버킷은 `reliability/11`, 진동은 `reliability/33`, 자동화의 속도 상한은 `reliability/49` 5절, 정적 안정성은 `reliability/51`, 엣지 · 레벨 트리거의 `epoll` 쪽은 `os/26`, 컨테이너 자체는 `os/28`.
- ConfigMap 이 적용되는 때는 같은 묶음의 `reliability/56` 8절이 다뤘다 — 가리키기만 했다.
- 낱말 검색(조정 루프 · reconcil · 원하는 상태 · desired state · 레벨 트리거 · control loop · kube-apiserver · ownerReference · resourceVersion): `cs/` 에서 조정 모델 자체를 설명하는 글은 없었다. 걸린 글은 HPA 의 루프(`reliability/41` · `33`), 데이터 대사의 뜻으로 쓴 reconcile(`database/48` · `api-design` 사례들), etcd 를 저장소로 다루는 `distributed` 글들이었다. `languages/` · `playground/` · `history/` 에서는 Kubernetes 를 이름만 드는 글뿐이었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-23)

- Kubernetes 문서(website 저장소 main 가지의 원문) — "Overview"(What Kubernetes is not · Self-healing), "Objects In Kubernetes"(record of intent · spec 과 status), "Kubernetes Object Management"(세 방법의 표와 평), "Controllers"(온도 조절기 · Job 컨트롤러 · 설계), "Cluster Architecture"와 용어집 여덟 항목(구성 요소의 정의), "Communication between Nodes and the Control Plane"(hub-and-spoke). <https://kubernetes.io/docs/concepts/>
- 같은 문서 — "Kubernetes API Concepts"(Efficient detection of changes · etcd 3 의 5분 · 410 Gone · 409 Conflict · Reflector), "Server-Side Apply"(Field management · Conflicts · Transferring ownership · `--show-managed-fields`), "Horizontal Pod Autoscaling"(Migrating Deployments and StatefulSets to horizontal autoscaling). <https://kubernetes.io/docs/reference/using-api/api-concepts/>
- 같은 문서 — "Deployments"(controlled rate · stalled Deployment), "ReplicaSet"(ownerReferences · 파드 거두기), "Kubernetes Scheduler"(filtering · scoring · binding), "Owners and Dependents", "Garbage Collection"(background 가 기본), "Finalizers"(deletionTimestamp · 202 · pv-protection · 손으로 빼지 말라는 주의).
- 같은 문서 — "Leases"(노드 하트비트 · 리더 선출), "Nodes"(노드 컨트롤러 · 5초 · 축출 속도 0.1 · 0.55 · 50), "Taints and Tolerations"(`tolerationSeconds=300` · 끊긴 노드에서 계속 도는 파드), `kube-controller-manager` 참조(leader-elect 15초 · 10초 · 2초, node-monitor-grace-period 50초), "Troubleshooting Clusters"(Specific scenarios · Mitigations), "Kubernetes API health endpoints", "Declarative Management of Kubernetes Objects Using Configuration Files"(`kubectl diff`).
- kubernetes/community(master) — "Writing Controllers"(세 줄 루프 · Level driven, not edge driven · SharedInformers · 리더 선출의 한계 · 오류를 돌려주어 다시 넣기), "API Conventions"(Spec and Status · level-based · generation 과 observedGeneration). <https://github.com/kubernetes/community/tree/master/contributors/devel>
- kubernetes 저장소 v1.38.0 태그(최신 릴리스가 v1.38.0, 2026-12-16 임을 릴리스 API 로 확인) — client-go `util/workqueue` 의 `doc.go` · `queue.go`(dirty · processing) · `default_rate_limiters.go`(5ms ~ 1000s · 10 qps · 버킷 100), `pkg/controller/controller_utils.go`(expectations 의 주석 · `ExpectationsTimeout` 5분), `pkg/controller/replicaset/replica_set.go`(`manageReplicas`), `api/apps/v1/types.go`(`observedGeneration`). <https://github.com/kubernetes/kubernetes/tree/v1.38.0>
- Burns · Grant · Oppenheimer · Brewer · Wilkes, "Borg, Omega, and Kubernetes", ACM Queue 2016년 1–2월호 — spec 과 status · 조정 컨트롤러 루프 · 코레오그래피 · 레이블 · 세 시스템의 API 구조. 글의 웹 쪽은 403 이라 PDF 를 `pdftotext` 로 풀어 읽었다. <https://queue.acm.org/detail.cfm?id=2898444>
- 받았지만 글에 쓰지 않은 것: "Operator pattern" · "API Priority and Fairness"(flow-control) · "The Kubernetes API" · client-go `reflector.go` · `go.mod`.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 이벤트를 놓친 컨트롤러 모형(엣지 / 레벨 / 레벨 + 30초 재확인, Python 3.12.3 · Linux 7.0 · 가상 시간 · 난수 씨앗 고정). 두 번 돌려 출력이 글자까지 같았다. 정리 글의 코드는 돌린 소스에서 호출 수를 세는 줄과 정지 구간을 거르는 바깥 조건(`if up`)을 뺀 것이고, 그 조건은 주석 한 줄로 적었다. 불일치한 47초가 전부 정지 구간(253 ~ 299초)이고 레벨 방식이 319초에 메웠다는 것은 불일치한 틱을 따로 뽑아 확인했다.
- 돌렸다 — 키만 담는 큐와 조정 함수(Java, JDK 21.0.5 temurin · 난수 씨앗 고정). 정리 글의 코드는 돌린 소스의 `add` · `done` · `reconcile` 이다. 단계 학습의 바꾼 질문(이벤트 100개에 조정 한 번)은 값을 바꿔 돌려 12번임을 확인했다.
- 돌렸다 — 한 필드에 주인 둘 모형(Python 3.12.3 · 가상 시간). 두 번 돌려 출력이 같았다.
- 돌리지 않았다 — Kubernetes 자체(Docker 를 쓰지 않는다). 동작과 기본값은 문서와 소스에서 옮겼고 글에 그렇게 밝혔다. 적용 4절의 `kubectl` 명령도 돌리지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/21-scaling-principles/2-summary.md` "관련 주제·근거"의 후속 — 여러 대를 굴리는 장치의 모델은 `[54-container-orchestration-and-reconciliation](../54-container-orchestration-and-reconciliation/2-summary.md)`.
- `cs/reliability/23-deployment-strategies/2-summary.md` — 동작·원리 2절 "Kubernetes Deployment에서의 롤링"의 첫머리나 "관련 주제·근거"의 선행에 한 줄: Deployment · ReplicaSet · 컨트롤러가 무엇인지는 54.
- `cs/reliability/41-autoscaling/2-summary.md` — 1절 "제어 루프"의 용어 풀이 아래나 "관련 주제·근거"의 선행: 조정 루프 일반과 `replicas` 의 두 주인(54 적용 3절).
- `cs/reliability/14-graceful-shutdown/2-summary.md` "관련 주제·근거" — 파드를 지우는 주체(컨트롤러 · kubelet)의 모델.
- `cs/reliability/25-high-availability-topology/2-summary.md` 적용 3절 "Kubernetes 예"나 "관련 주제·근거" — 컨트롤 플레인 장애와 응답 없는 노드(54 장애 5 · 6).
- `cs/os/28-containers-namespaces-cgroups/2-summary.md` "관련 주제·근거"의 후속 — 컨테이너 여러 개를 여러 서버에서 굴리는 쪽.
- `cs/distributed/11-consensus-raft/2-summary.md` 해결하는 문제의 "etcd(Kubernetes의 저장소)" 줄이나 "관련 주제·근거" — etcd 위에 놓이는 조정 모델. `cs/distributed/23-orchestration-vs-choreography/2-summary.md` "관련 주제·근거" — 코레오그래피의 실례.
- 이 글 쪽에 나중에 넣을 링크: 뒤 편 `60-container-workloads-probes-and-resources` 가 쓰이면 해결하는 문제의 "뒤 편"과 파드 · Service 의 용어 풀이에 링크를 단다. 선수로 잡힌 `network/56` · `network/58` 은 이 가지에 아직 없어 링크하지 않았다 — 생기면 "관련 주제·근거"의 선행에 더한다.

### 확인하지 못한 것

- Kubernetes 문서는 website 저장소 main 가지의 지금 글을 받았다. 그것이 v1.38 의 문서인지는 대조하지 않았다(기본값은 아래 "출처 대조"에서 v1.38.0 소스와 맞춰 보았다).
- kubernetes/community 의 두 문서는 master 가지의 지금 글이다. "Writing Controllers"의 코드 예는 옛 이름(`DefaultControllerRateLimiter`)을 쓰는데, v1.38.0 소스에서는 그 이름이 deprecated 이고 `DefaultTypedControllerRateLimiter` 가 같은 값을 준다 — 글에는 값만 적었다.
- 장애 6의 시간(50초 + 5분)은 기본값을 차례로 든 것이다. 노드가 끊긴 뒤 파드가 실제로 다른 노드에서 뜨기까지의 합계를 돌려 재지는 않았다.
- "etcd 3 을 쓰는 클러스터는 기본으로 최근 5분의 변화를 보존한다"는 API Concepts 문서의 문장이다. API 서버의 watch 캐시가 따로 갖는 이력의 크기는 찾아보지 않았다.
- 실험 셋은 모형이다. 이벤트 유실 10% · 죽음 확률 0.4% · 정지 50초 · 준비 20초 · 주기 15초와 120초는 내가 정한 값이고 실제 클러스터의 수치가 아니다. 실제 watch 는 이벤트를 임의로 잃지 않는다(끊기면 판부터 다시 받는다) — 모형의 "유실"은 컨트롤러가 그 변화를 처리하지 못한 모든 경우를 뭉뚱그린 것이다.
- Burns 외의 글은 2016년의 것이다. ReplicationController 를 예로 들며, 지금의 ReplicaSet 으로 바꿔 읽었다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 100여 개(수치 · 기본값 · 판 번호 · 날짜 · 인용 · 코드 예 · 실험 출력)를 출처를 새로 받아 대조했다(2026-12-23 — Kubernetes 문서와 용어집은 main, kubernetes/community 두 문서는 master, 소스는 v1.38.0 태그, Burns 외의 글은 PDF). 수치 · 날짜 · 영문 인용은 모두 출처와 같았고, 기본값(node-monitor 5초 · 50초, 리더 선출 15초 · 10초 · 2초, toleration 300초, etcd 이력 5분)은 v1.38.0 소스의 값과도 같았다. 실험 셋을 다시 돌려 출력이 글자까지 같았고, 단계 학습의 바꾼 질문(이벤트 100개에 조정 한 번 → 12번)도 맞았다. 고친 것은 열이다. ① 2절이 "프로세스가 메모리 부족으로 죽은 것"도 파드 수의 차이로 처리한다고 했으나, 컨테이너만 죽으면 파드는 남고 kubelet 이 다시 시작한다 — 2절 · 9절과 정답 10 · 단계 학습 Q10 을 바로잡고 "Pod Lifecycle"을 근거에 더했다. ② 6절의 expectations 는 "그 객체를 조정하지 않는다"가 아니라 파드를 만들고 지우는 일만 미루고 status 는 고친다(`syncReplicaSet`). ③ 소유자 참조를 "누가 만들었나"로 풀었으나 ReplicaSet 은 남이 만든 파드도 거두므로 "어느 객체에 딸렸나"로 고쳤다. ④ 단계 학습 Q9 의 바꾼 질문에서 손으로 만든 같은 레이블의 파드가 남는다는 상황은 8절(셀렉터에 맞으면 바로 거둔다)과 어긋나 "다른 Job 이 만든 파드"로 바꿨다. ⑤ 정답 2 의 "하나의 실패가 나머지를 멈추지 않는다"는 출처에 없고 5절(컨트롤러들이 한 프로세스)과도 어긋나 문서의 말로 줄였다(힌트도). ⑥ 9절과 정답 10 이 `resourceVersion` 검사를 두 컨트롤러가 동시에 일할 때의 방어라고만 했으나 새로 만들기는 이 검사에 걸리지 않는다 — 막는 것과 다음 조정이 맞추는 것을 나눠 적었다. ⑦ 장애 4 의 예에서 네임스페이스를 뺐다(네임스페이스의 finalizer 는 `metadata.finalizers` 가 아니라 `spec.finalizers` 에 있어 "보이는 형태"와 맞지 않는다). ⑧ 4절의 재확인이 300초에 바로 돈 것은 주기가 정지의 끝과 맞아떨어진 까닭임을 밝혔고, 코드에 빠진 조건을 주석으로 적었다. ⑨ 7절의 "컨트롤러 넷"을 질문 5 와 같이 "구성 요소 넷"으로, 적용 2절의 "재확인이 싸다"를 "쓰기를 내지 않는다"로 고쳤다. ⑩ 온도 조절기의 출처 표시를 문서가 드는 예에만 걸리게 옮기고, `distributed/12` 의 "조정 서비스"(coordination)와 다른 말임을 적었다. 남은 약한 곳: 실험 셋은 정한 값의 모형이고, 장애 여섯의 "보이는 형태"와 `kubectl` 명령은 클러스터에서 보지 않았으며, 장애 6 의 시간은 기본값을 더한 것이다.

## 60-container-workloads-probes-and-resources — 워크로드 · probe · 자원 (오케스트레이션 뒤 편)

### 범위

- 파드: 함께 놓이는 단위(네트워크 namespace · 볼륨), init 컨테이너와 사이드카, 한 번만 스케줄된다는 것, 컨테이너 재시작과 `CrashLoopBackOff`, phase 와 `Ready` 조건.
- 워크로드의 종류(Deployment · StatefulSet · DaemonSet · Job · CronJob)가 파드에게 지켜 주는 것과 고르는 기준.
- Service 와 EndpointSlice 의 조건(`serving` · `terminating` · `ready`) — 누가 트래픽을 받는지를 셀렉터와 `Ready` 가 정한다는 데까지.
- probe 셋과 실패의 결과, "적지 않으면 Success", liveness 의 주의.
- 자원의 요청과 한도: 읽는 쪽, CPU 와 메모리의 차이, kubelet 의 환산식(quota · shares), QoS 클래스 셋.
- 스케줄러: 거르기와 점수(요청의 합 · allocatable · `LeastAllocated`), 그 밖의 제약 한 문단, 선점.
- 노드 자원이 모자랄 때: kubelet 의 축출 차례와 기본 임계값, `oom_score_adj`.
- 롤링 교체의 두 식(늘리기 · 줄이기)과 가용, 자발적 · 비자발적 중단과 PodDisruptionBudget · Eviction API.
- 장애 여섯: 한가한 노드의 Pending · liveness 가 시작 중인 앱을 죽임 · readiness 가 없는 롤링 교체 · OOMKilled 와 축출의 구분 · CPU 한도가 probe 를 실패시킴 · drain 과 PDB.
- 파일: 정리 글(434줄) · 질문 10 · 정답 10 · 단계 학습(절 11 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 54(앞 편) 바로 뒤 — 21 뒤, 23 앞. 폴더 번호는 60 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.5 절의 54 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다).

### 이미 있어 뺀 것과 가리킨 글

- probe 의 기본값(10초 · 1초 · 3번 · 1번)과 탐지 시간의 셈은 `reliability/25` 3절(`network/46` · `reliability/33` 에도 있다) — 값을 다시 표로 쓰지 않고 가리켰다. startup probe 의 `failureThreshold × periodSeconds` 와 워밍업은 `reliability/42`, 의존성을 보는 헬스체크는 `reliability/47` 장애 2.
- Deployment 의 롤링 값(25% · `progressDeadlineSeconds` · `revisionHistoryLimit`)과 멈춘 배포의 판정은 `reliability/23` 2절 — 여기서는 컨트롤러가 조정 한 번에 하는 두 셈만 소스에서 옮겼다. 파드의 종료 순서(preStop · SIGTERM · 유예)는 `reliability/14`.
- cgroup v2 의 `cpu.max` · `cpu.weight` · `memory.max`, CPU 쿼터와 throttling 의 동작, `OOMKilled` 의 커널 쪽은 `os/28` 3 · 4절과 `os/13` 3 · 4 · 5절 — 여기서는 요청과 한도가 그 값으로 바뀌는 환산과 Kubernetes 쪽의 결과만 썼다.
- HPA 가 요청을 기준으로 삼는 것과 그 식은 `reliability/41`, 존 분산(`topologySpreadConstraints`)의 예는 `reliability/25` 적용 3절, 사이드카의 쓰임은 `reliability/50`, 주기 작업의 겹침은 `reliability/30`, 노드의 수집기는 `reliability/55`.
- 조정 루프 · 컨트롤러의 사슬 · 레이블과 셀렉터 · 소유자 참조 · `replicas` 의 두 주인은 앞 편 `reliability/54` — 정의하지 않고 가리켰다.
- 경계(종합 2절 나): 파드와 Service 의 네트워크 쪽(cluster IP 가 파드 IP 로 바뀌는 길 · 파드 사이의 네트워크 · 인그레스)은 `network/56` · `network/58` 의 몫이라 쓰지 않았다. 그 두 글은 이 가지에 아직 없어 링크하지 않았다.
- 낱말 검색(readinessProbe · liveness · startupProbe · requests · limits · QoS · OOMKilled · throttl · PodDisruptionBudget · maxSurge · StatefulSet · DaemonSet · affinity · taint · EndpointSlice · terminationGracePeriod): `cs/` 에서 워크로드 종류 · QoS 클래스 · 스케줄러의 거르기 · 노드 축출 · PDB 를 설명하는 글은 없었다(PDB 와 QoS 는 `cs/` 에서 0건, StatefulSet · DaemonSet 은 `reliability/55` 가 이름만 든다). `languages/` · `playground/` · `history/` 에서는 걸린 것이 다른 뜻(네트워크 QoS · CORS 의 taint 등)이었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-23)

- Kubernetes 문서(website 저장소 main 가지의 원문) — "Pods"(함께 놓임 · 네트워크와 저장소의 공유 · 파드는 프로세스가 아니다), "Pod Lifecycle"(한 번만 스케줄 · phase 표 · 재시작 백오프 10초 ~ 300초 · 10분 뒤 초기화 · Pod conditions), "Init Containers", "Sidecar Containers"(v1.29 · 종료 순서), "Workloads"(종류의 요약 · 노드 장애는 final). <https://kubernetes.io/docs/concepts/workloads/>
- 같은 문서 — "StatefulSets"(이름 · 순번 · 차례 · PVC 가 남음), "DaemonSet"(자동 toleration), "Jobs"(`backoffLimit` 6), "CronJob"(`concurrencyPolicy` · 멱등), "Deployments"(75% · 125% · 나쁜 롤아웃을 멈춘다는 주 · Max Unavailable · Max Surge · Min Ready Seconds).
- 같은 문서 — "Service"(이미지 처리 백엔드의 예 · 셀렉터 · 컨트롤러가 EndpointSlice 를 고침), "EndpointSlices"(조건 셋).
- 같은 문서 — "Liveness, Readiness, and Startup Probes"(종류 · 실패의 결과 · caution · Probe results · 설정 필드 · 매니페스트의 예). 이 글의 자리는 `concepts/workloads/pods/probes` 다(기존 글들이 적은 `concepts/configuration/…` 주소의 원문은 저장소에 없었다).
- 같은 문서 — "Resource Management for Pods and Containers"(요청과 한도 · CPU 단위 · 요청으로 하는 스케줄링 · cgroup 으로의 적용 · `FailedScheduling` 의 예와 점검 목록), "Pod Quality of Service Classes"(세 클래스의 조건), "Reserve Compute Resources for System Daemons"(Node Allocatable).
- 같은 문서 — "Kubernetes Scheduler"(filtering · scoring · binding · 같은 점수는 무작위), "Scheduler Configuration"(`NodeResourcesFit` 의 기본 전략), "Assigning Pods to Nodes"(affinity 두 종류), "Pod Priority and Preemption"(선점 · PDB 는 best effort).
- 같은 문서 — "Node-pressure Eviction"(기본 hard 임계값 · 축출의 차례 · PDB 와 유예를 지키지 않음 · `oom_score_adj` 표), "Disruptions"(자발적 · 비자발적 · PDB 의 한계), "API-initiated Eviction"(200 · 429 · 500), "Specifying a Disruption Budget for your Application"(0개를 허락하는 예산과 drain).
- kubernetes 저장소 v1.38.0 태그(최신 릴리스가 v1.38.0, 2026-12-16 임을 릴리스 API 로 확인) — `pkg/controller/deployment/rolling.go`(`reconcileOldReplicaSets` · `scaleDownOldReplicaSetsForRollingUpdate`), `pkg/controller/deployment/util/deployment_util.go`(`NewRSNewReplicas` · `ResolveFenceposts` 의 올림과 내림), `pkg/kubelet/cm/helpers_linux.go`(`MilliCPUToQuota` · `MilliCPUToShares` · 주기 100000 · 최소 shares 2), `pkg/kubelet/qos/policy.go`(−997 · 1000), `pkg/scheduler/util/pod_resources.go`(점수용 기본 요청), `kuberuntime_container_linux.go`(`memory.oom.group`), `pkg/scheduler/framework/plugins/helper/resource_fit.go`(거르기의 비교), `noderesources/least_allocated.go`(점수의 식), `pkg/scheduler/apis/config/v1/defaults.go`(기본 전략), `pkg/apis/core/v1/defaults.go`(probe 기본값), `pkg/apis/apps/v1/defaults.go`(25%), `pkg/kubelet/eviction/defaults_linux.go`(100Mi · 10%). <https://github.com/kubernetes/kubernetes/tree/v1.38.0>
- 받았지만 글에 쓰지 않은 것: "Scheduling Framework" · "Scheduler Performance Tuning" · "Resource Bin Packing" · "Pod Topology Spread Constraints" · "Safely Drain a Node" · "About cgroup v2" · "Configure Quality of Service for Pods" · "Configure Liveness, Readiness and Startup Probes"(task) · 용어집 열한 항목 · `kubelet.go` · `prober/worker.go` · `eviction/helpers.go` · `disruption.go` · `eviction.go`.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 롤링 교체의 네 경우(Python 3.12.3 · Linux 7.0 · 가상 시간). v1.38.0 의 늘리기 · 줄이기 식을 옮긴 모형이다. 두 번 돌려 출력이 글자까지 같았다. 정리 글의 코드는 돌린 소스의 조정 부분이고, 출력은 환경 줄과 끝의 요약 표를 실었다(경우마다의 시각별 표는 싣지 않았다). 단계 학습의 바꾼 질문(`replicas` 4 → 옛 3 · 새 2 에서 멈춤)은 값을 바꿔 돌려 확인했다.
- 돌렸다 — 요청으로 거르고 점수 매기기(Java, JDK 21.0.5 temurin · 난수 씨앗 고정). 두 번 돌려 출력이 같았다. 정리 글의 코드는 돌린 소스의 `fits` · `score` · `orDefault` · `qos` 다.
- 돌리지 않았다 — Kubernetes 자체(Docker 를 쓰지 않는다). 동작과 기본값은 문서와 소스에서 옮겼고 글에 그렇게 밝혔다. 적용 3절의 매니페스트와 4절의 `kubectl` 명령, 실제 cgroup 에서의 throttling 과 OOM kill(sudo 가 필요하다 — `os/28` · `os/13` 에 실험이 있다)도 돌리지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/54-container-orchestration-and-reconciliation/2-summary.md` — 해결하는 문제의 "이 노트의 뒤 편(오케스트레이션의 워크로드·probe·자원 편)"과 5절의 파드 풀이 "(용어집 — 세부는 뒤 편)", 8절의 Service 풀이 "(세부는 뒤 편)"에 `[60-container-workloads-probes-and-resources](../60-container-workloads-probes-and-resources/2-summary.md)`. "관련 주제·근거"의 후속에도 한 줄.
- `cs/reliability/23-deployment-strategies/2-summary.md` — 동작·원리 2절의 끝("롤링은 새 파드가 가용한지만 본다")에: 컨트롤러의 두 식과 readiness 가 없을 때의 실험은 60 의 8 · 9절.
- `cs/reliability/41-autoscaling/2-summary.md` "관련 주제·근거"의 선행 — 요청(requests)이 무엇이고 누가 읽는지는 60 의 5 · 6절.
- `cs/reliability/25-high-availability-topology/2-summary.md` 3절의 probe 기본값 줄이나 적용 3절 "Kubernetes 예" — probe 셋의 실패 결과와 PDB 는 60 의 4 · 10절.
- `cs/reliability/14-graceful-shutdown/2-summary.md` "관련 주제·근거" — 유예를 지키지 않는 종료(노드 자원 부족 축출)는 60 의 7절.
- `cs/reliability/42-cold-start-and-scale-from-zero/2-summary.md` 2절의 파드 시작 순서 그림 아래 — 스케줄과 Pending 은 60 의 6절.
- `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` "관련 주제·근거" — 파드와 사이드카 컨테이너의 정의는 60 의 1절.
- `cs/os/28-containers-namespaces-cgroups/2-summary.md` 4절(CPU 한도)과 `cs/os/13-oom-and-memory-limits/2-summary.md` 4절의 끝(`resources.limits.memory`) — 요청과 한도가 이 값으로 바뀌는 환산과 QoS · 축출은 60 의 5 · 7절.
- `cs/reliability/47-server-design-antipatterns/2-summary.md` 장애 2 — probe 셋의 실패 결과가 다른 까닭은 60 의 4절.
- 이 글 쪽에 나중에 넣을 링크: `network/56` · `network/58` 이 생기면 3절의 끝("이 노트의 범위가 아니다")과 "관련 주제·근거"에 더한다.

### 확인하지 못한 것

- Kubernetes 문서는 website 저장소 main 가지의 지금 글을 받았다. 그것이 v1.38 의 문서인지는 대조하지 않았다. 수치 가운데 소스와 맞춰 본 것은 probe 기본값 · 롤링의 25% 와 올림 · 내림 · 축출의 기본 임계값 · `oom_score_adj` · CPU 환산식이고, 재시작 백오프(10초 ~ 300초 · 10분) · `backoffLimit` 6 · 사이드카의 v1.29 는 문서의 문장만 봤다.
- cgroup v2 노드에서 CPU 요청은 shares 가 아니라 `cpu.weight` 로 적힌다. 그 변환은 컨테이너 런타임의 몫이다. 글에는 opencontainers/cgroups main 가지의 환산식으로 셈한 값(shares 2 → 1 · 256 → 35)을 적었고, 런타임의 판마다 어느 식을 쓰는지는 확인하지 않았다.
- 자원 문서는 "요청의 합이 노드의 용량보다 작다(less than)"고 적지만 소스의 비교는 파드의 요청이 남은 자리보다 클 때만 거른다(꼭 맞으면 놓인다). 실험의 모형은 소스를 따랐고(노드마다 4000m 을 꽉 채운다), 글에는 "넘겨 놓지 않는다"로 적었다.
- 스케줄러의 점수는 `LeastAllocated` 하나만 모형에 넣었다. 실제 기본 구성에는 다른 점수 플러그인(`NodeResourcesBalancedAllocation` · `PodTopologySpread` · `ImageLocality` 등)이 함께 돌아, 요청이 없는 파드 14개가 실제로 꼭 5 · 5 · 4 로 놓인다는 뜻은 아니다. 글의 주장은 "요청이 0이면 거르기가 막지 못한다"까지다. 요청이 없는 컨테이너에 점수용 기본 요청(100m · 200Mi)을 넣는 것은 v1.38.0 소스에서 확인해 모형에 넣었다.
- 롤링 교체의 모형은 지워지는 파드가 바로 사라진다고 놓았고 `minReadySeconds` · probe 의 연속 실패 횟수 · 스케줄 시간을 뺐다. 컨테이너 시작 2초 · 앱 준비 20초 · probe 주기 5초는 내가 정한 값이다. 실제 컨트롤러는 ReplicaSet 의 status 를 watch 로 받아 움직이므로 1초마다 한 번 조정한다는 것도 모형의 가정이다.
- 장애 5(CPU 한도 → probe 타임아웃 → 재시작)는 probe 문서의 주의와 `os/28` 의 throttling 동작을 이은 추론이다. 한 출처가 이 사슬을 통째로 적은 것은 아니고, 돌려 재현하지도 않았다.
- 장애 여섯의 "보이는 형태"와 `kubectl` 의 출력은 클러스터에서 보지 않았다. `kubectl logs --previous` 는 받은 문서에 나오지 않아 `kubectl` 의 보통 쓰임으로 적었다.
- 축출 문서는 "kubelet 은 QoS 클래스를 축출의 차례에 쓰지 않는다"고 따로 적는다(차례는 요청 초과 · 우선순위 · 요청 대비 사용량이고, QoS 는 그 결과를 어림하는 데 쓸 수 있다). 글은 이 차례를 따랐고 QoS 표의 "먼저 나간다"는 QoS 문서의 문장이다 — 두 문서의 말투가 다르다는 것을 적어 둔다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 130개쯤(수치 · 기본값 · 판 번호 · 인용 · 코드 예 · 실험 출력)을 출처를 새로 받아 대조했다(2026-12-23 — Kubernetes 문서는 main, 소스는 v1.38.0 태그). 기본값과 문서에서 옮긴 수치는 모두 같았고, 롤링 교체의 실험은 다시 돌려 출력이 글자까지 같았다. 고친 것은 열이다. ① 스케줄러 모형이 틀렸다. "요청이 0이면 점수도 전부 같아 무작위로 6 · 6 · 2 로 몰린다"고 했으나, 스케줄러는 점수를 셈할 때 요청이 없는 컨테이너를 CPU 100m · 메모리 200Mi 로 친다(`pkg/scheduler/util/pod_resources.go`). 모형을 고쳐 다시 돌렸고(5 · 5 · 4 · 메모리 122%), 6절 · 적용 2절의 코드와 출력 · 정답 6 · 힌트 · 핵심 문장을 바로잡았다. "요청이 0이면 거르기가 막지 못한다"는 결론은 그대로다. ② 메모리 한도를 넘으면 프로세스 하나가 죽는다고 했으나, cgroup v2 노드의 기본은 컨테이너의 프로세스를 모두 함께 죽이는 것이다(`memory.oom.group`). ③ shares 의 128분의 1이 cgroup v2 의 `cpu.weight` 에서는 그대로 남지 않음을 적었다. ④ 9절의 제목 "유일한 판정"은 컨테이너가 뜨지 못하는 판이 반례라 고쳤다(단계 학습의 절 이름도). ⑤ 8절에 옛 파드 가운데 가용하지 않은 것을 먼저 치우는 걸음을 더했다. ⑥ 새 파드는 "이름이 다르다"고 했으나 StatefulSet 이면 이름이 같다 — 다른 것은 UID 다. ⑦ StatefulSet 의 차례와 PVC 가 남는 것은 기본 설정일 때임을 밝혔다. ⑧ EndpointSlice 조건의 예외 둘(`publishNotReadyAddresses` · 모두 `terminating` 일 때)을 더했다. ⑨ 파드 수준 자원이 QoS 클래스를 정하는 경우와, 축출의 차례 셋이 메모리가 모자랄 때의 것임을 적었다. ⑩ 선점의 대상을 우선순위 큐로 고른다는 말은 근거가 없어 지웠다. 남은 약한 곳: 실험 둘은 정한 값의 모형이고, 장애 5 의 사슬은 두 출처를 이은 추론이며, 매니페스트와 `kubectl` 명령은 클러스터에서 돌려 보지 않았다.

## 57-dependencies-and-graceful-degradation — 의존과 단계적 저하

### 범위

- 의존의 두 종류(꼭 필요한 의존 · 없어도 되는 의존)와 가르는 물음, 가용성의 곱에서 항을 빼는 산수.
- 느린 의존이 없어도 되는 의존을 다시 필수로 만드는 길과 기다리는 상한을 정하는 부등식.
- 단계적 저하(저하된 응답의 보기 · 셰딩과의 차이 · 정할 것 셋 · 평소에 쓰이지 않는 경로의 위험), 폴백의 함정(전략 넷 · 문제 넷 · Amazon 의 2001년쯤 사례 · 폴백과 저하의 차이), 정적 안정성(제어 플레인과 데이터 플레인 · 미리 둔 용량 · 두 모드 동작 · 값 둘).
- 장애 여섯: 느린 의존 하나로 전체가 멈춤 · 폴백이 장애를 키움 · 저하 경로가 장애 때 처음 돎 · 조용한 저하 · 갱신 실패에 비우기와 낡은 값 · 회복 조작이 같은 장애에 걸림.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 10 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 12(역압과 셰딩) 뒤, 13 앞. 폴더 번호는 57 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.2 절의 12 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다). 분석의 등급은 B 이고 커리큘럼의 등급 칸은 `권장`으로 적었다(칸의 값이 필수 · 권장 · 심화 셋뿐이다).

### 이미 있어 뺀 것과 가리킨 글

- 서킷 브레이커의 상태 기계 · 열렸을 때의 폴백 · `FORCED_OPEN` 은 `reliability/10`, 셰딩과 요청의 중요도 네 단계는 `reliability/12` — 다시 정의하지 않고 절 번호로 가리켰다. 폴백이라는 낱말의 정의도 10 의 것을 쓰고, 여기서는 AWS 글의 좁은 정의(다른 장치로 같은 결과)만 더했다.
- 직렬 · 병렬의 가용성 계산(신뢰도 블록 다이어그램)은 `reliability/01` — 곱의 까닭은 가리키고 "항을 빼는 법"만 썼다.
- 정적 안정성은 `reliability/51`(셀 라우터) 5절에 석 줄로 나온다 — 그 글은 셀 라우터의 보기만 들므로 겹치지 않는다. 여기서 정의 · 제어 플레인과 데이터 플레인 · 두 모드 동작 · 미리 둔 용량을 다뤘다.
- 타임아웃의 층과 전파는 `reliability/05`, 폴백에 쓸 시간의 예약은 `reliability/08`, 취소는 `reliability/09`, 벌크헤드는 `reliability/28`, 지연 캐시와 용량 캐시 · N + 2 는 `reliability/22`, 이중화 모델과 (N−1)/N 은 `reliability/25`, 직전 정상본과 참조의 통째 교체는 `reliability/56`, `stale-if-error` 는 `network/34`, fail-closed 는 `security/01` — 한 줄로 가리켰다.
- LLM 제공자 · 모델의 폴백은 `ai-engineering/13` 이 깊게 다룬다 — 연결로만 걸었다.
- 낱말 검색(단계적 저하 · graceful degradation · 정적 안정성 · static stability · 폴백 · hard/soft dependency · bimodal · constant work): `cs/` 에서 걸린 글은 위에 든 것뿐이었다. `languages/` · `playground/` 에서 걸린 것은 CSS 의 fallback 값 · 언어 문법의 기본값 같은 다른 뜻이었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- AWS Well-Architected 신뢰성 기둥 "Availability" — 꼭 필요한 의존과 없어도 되는 의존의 정의, 99.99% 셋의 곱 99.97%, 목표가 높을수록 고를 의존이 준다는 대목. <https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html>
- 같은 기둥 REL05-BP01 — 바라는 결과 · 안티패턴 다섯 · 사업 논의라는 대목 · 보기(쇼핑몰 첫 화면 · 설정 저장소의 기본값 · 감시 의존) · "significantly simpler than the primary pathway" · 폴백을 피하라는 줄. <https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_graceful_degradation.html>
- 같은 기둥 REL11-BP05(두 모드 동작 · 일정한 주기의 갱신과 캐시한 값 · 캐시를 건너뛰는 보기 · 영역을 늘리면 여분이 준다) · REL11-BP04(회복 때 제어 플레인 조작을 줄이기 · Route 53 의 두 플레인 · 남은 용량에 한도 걸기). <https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html> · <https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_avoid_control_plane.html>
- AWS Builders' Library, Jacob Gabrielson, "Avoiding fallback in distributed systems"(쪽의 표기: Published Dec 5, 2019) — 전략 넷의 정의 · 폴백의 문제 · 2001년쯤의 배송 속도 사례 · 대안 · IAM 역할 자격 증명 · 폴백을 계속 돌리면 페일오버라는 대목. <https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/>
- AWS Builders' Library, "Static stability using Availability Zones"(Published Dec 5, 2019) — 정의 · 제어 플레인과 데이터 플레인 · EC2 의 보기 · 나누는 까닭 셋 · 50% 와 66% · 새 인스턴스의 의존. <https://aws.amazon.com/builders-library/static-stability-using-availability-zones/>
- Google SRE 책 21장 "Handling Overload"(저하된 응답의 정의와 보기 둘) · 22장 "Addressing Cascading Failures"(Load Shedding and Graceful Degradation · 나가는 데드라인의 상한 · Test Noncritical Backends · 부하 시험의 물음 · Enter Degraded Modes · 예시 서비스의 사진과 지도). <https://sre.google/sre-book/handling-overload/> · <https://sre.google/sre-book/addressing-cascading-failures/>
- 받았지만 글에 쓰지 않은 것: Builders' Library "Dependency isolation", SRE Workbook 12장(비추상 대규모 시스템 설계).

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 의존 넷인 쪽(요청 200만 건 · 난수 씨앗 셋 · Python 3.12.3 · Linux 7.0). 출력은 씨앗이 정해져 있어 다시 돌려도 같다.
- 돌렸다 — 응답하지 않는 추천 서비스(스레드 20개 · 가상 시간). 세 번 돌려 출력이 글자까지 같았다. 단계 학습의 바꾼 질문(스레드 40개)의 답도 값을 바꿔 돌려 확인했다(실패 2763건).
- 돌렸다 — 캐시가 죽으면 DB 로 가는 폴백 · 존 하나를 잃었을 때. 둘 다 난수가 없는 계산이다. 수치(서버 50대 · 적중률 95% · 한도 초당 1000건 · 준비 180초)는 이 글이 정한 값이고 글에 그렇게 밝혔다.
- 돌렸다 — 쪽 그리기(Java, JDK 21.0.5 temurin · 가상 스레드). 세 번 돌려 출력이 같았다(걸린 시간은 구간으로만 찍는다). 정리 글의 코드는 돌린 소스에서 보조 함수와 `main` 을 뺀 것이다. `orTimeout` 뒤에도 작업이 끝까지 도는 것을 따로 돌려 확인했다.
- 돌리지 않았다 — 적용 5절의 지표 질의와 `jcmd`, AWS 의 서비스 자체(Docker 를 쓰지 않는다). 동작과 수치는 문서에서 옮겼다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/10-circuit-breaker/2-summary.md` — 적용 1절의 5번 "열림 시 무엇을 줄지(폴백)" 줄 끝이나 장애 2 의 대처 줄, 또는 "관련 주제·근거"의 후속에 한 줄: 대신 줄 값을 고르는 법과 폴백의 함정은 `[57-dependencies-and-graceful-degradation](../57-dependencies-and-graceful-degradation/2-summary.md)`.
- `cs/reliability/12-backpressure-and-load-shedding/2-summary.md` "관련 주제·근거"의 후속 — 버리는 대신 할 일을 줄이는 단계적 저하.
- `cs/reliability/51-cells-stamps-and-blast-radius/2-summary.md` 동작·원리 5절의 "정적 안정성(static stability)" 줄 — 정의와 값은 57 의 6절.
- `cs/reliability/28-bulkhead/2-summary.md` · `cs/reliability/08-time-budget-allocation/2-summary.md` 장애 5 의 대처 줄 — 폴백으로 무엇을 줄지.
- `cs/reliability/25-high-availability-topology/2-summary.md` 장애 5 "대기 노드·여분 용량이 실제로는 없다"의 대처 줄 — 미리 둔 용량과 제어 플레인에 기대지 않는 회복.
- `cs/reliability/22-capacity-and-load-testing/2-summary.md` 의 용량 캐시 풀이 줄 — 용량 캐시가 죽었을 때 DB 로 가는 폴백의 실험.

### 확인하지 못한 것

- Treynor 외 "The Calculus of Service Availability"(ACM Queue, 2017)는 열지 못했다(받으려던 주소가 403 · 404 를 돌려줬다). 글에 쓰지 않았다. 꼭 필요한 의존의 가용성 계산은 AWS 문서의 것만 썼다.
- AWS Well-Architected 의 네 쪽은 신뢰성 기둥 백서의 주소에서 받았다. 쪽마다 "이 백서는 참고용으로만 남아 있고 갱신되는 안내는 Well-Architected Framework 백서에 있다"는 알림이 붙어 있다. Framework 쪽의 같은 이름 주소는 404 였고, 지금의 Framework 글과 글자가 같은지는 대조하지 못했다(정리 글에 알림을 적었다).
- Builders' Library 의 두 글은 2019년의 것이다. 50% · 66% 와 IAM 자격 증명의 "여러 시간"은 그때 글의 표기이고 지금의 값은 알 수 없다. "Static stability" 글의 글쓴이는 지금 쪽에 "Furr, Mike"로 적혀 있어 그대로 적었다. 처음 실린 2019년 쪽의 글쓴이 표기와 같은지는 확인하지 못했다.
- 동작·원리 4절의 사다리와 5절의 "폴백과 단계적 저하" 표는 두 문서를 이은 이 글의 풀이다(글에 그렇게 적었다). 문서에 그 표는 없다. 존이 넷이면 약 33% 라는 값도 같은 셈법으로 계산한 것이다.
- 실험 넷 가운데 셋은 모형이다. 실제 서버 · DB · 클라우드의 수치가 아니다.
- 적용 5절의 지표 이름(`app_degraded_responses_total` 등)은 예시다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 120개쯤(수치 · 인용 · 코드 예 · 실험 출력 · 다른 주제를 가리킨 줄)을 출처를 새로 받아 대조했다(2026-12-31). AWS 의 여섯 쪽과 SRE 책 두 장에서 옮긴 수치는 모두 같았다. 실험 다섯과 `orTimeout` 확인을 다시 돌려 출력이 글자까지 같았다. 고친 것은 열둘이다. ① 폴백 실험의 5.30배 · 0.30배는 DB **한도**에 견준 값인데 평소보다 5.30배로 는 것처럼 적은 곳(장애 2 · 핵심 문장 · 정답 6)을 바로잡았다(평소 550건에 견주면 약 9.6배). ② 적용 5절의 첫 PromQL 은 두 쪽의 라벨이 달라 결과가 비므로 `ignoring (dependency) group_left` 를 넣었다(Prometheus 문서로 확인, 돌리지는 않았다). ③ 함께 죽는 집합은 의존 그래프의 변을 거꾸로 따라가야 나온다. ④ 10 의 인용이 원문과 글자가 달라 고쳤다. ⑤ 10 의 "폴백"(대신 주는 값까지 모두)과 이 글의 좁은 뜻이 다름을 5절에 밝혔다. ⑥ 폴백의 문제는 글의 목록이 다섯이라, 넷은 묶은 것임을 적었다. ⑦ 두 모드 동작의 보기는 둘이 아니라 셋이다(새 인스턴스를 띄우는 것이 첫 보기). ⑧ 가용성의 곱에 부르는 쪽 자신의 값이 들고 독립을 가정함을 적었다. ⑨ 타임아웃의 부등식에 아래쪽 한계(의존의 평소 지연)를 더했다. ⑩ 사다리의 보기 가운데 문서에 없는 것이 있음을, 무응답 모형은 호출자가 포기하면 스레드가 풀린다고 가정함을 밝혔다. ⑪ Java 예의 상품 호출에는 상한이 없음을 밝혔다. ⑫ 근거 없는 "가장" 둘을 지우고, 원문에 없는 말을 따옴표로 묶은 곳을 풀었다. 질문 6 에는 계산에 필요한 가정(넘는 몫은 고르게 실패)을 넣고, 같은 질문의 힌트가 답을 모두 말하던 것을 줄였다. 이미 있는 글 가운데 데이터 플레인과 제어 플레인을 다룬 `reliability/46` · `reliability/50` 을 관련 주제에 더했다(정의는 서로 맞는다). 남은 약한 곳: 실험 넷은 정한 값의 모형이고(앞의 "셋"은 의존 넷인 쪽의 난수 모형을 뺀 수다), AWS 의 네 쪽은 갱신이 멈춘 백서이며, 적용 5절의 질의와 명령은 돌려 보지 않았다.

## 58-toil-and-automation — 토일과 자동화

### 범위

- 토일의 정의(성질 여섯)와 오버헤드 · 엔지니어링 일의 구분, 상한 50%와 온콜이 만드는 바닥(6명 33% · 8명 25%), 분기 설문의 평균과 이상치.
- 토일을 재는 법(알아보기 · 단위 · 앞뒤로 재기)과 간접 이득, 줄이는 순서(원인을 없애기 · 거절하기 · SLO · 사람이 뒤에 있는 인터페이스 · 셀프서비스 · 대응의 자동화).
- 자동화의 값 다섯과 다섯 단계, 바깥에서 돌보는 자동화가 썩는 까닭, 광고 DB(MySQL on Borg · Decider) 사례, 자동화와 자율의 차이, 멱등한 고침.
- 자동화가 만든 사고의 다섯 꼴(Bigtable 의 암묵적 안전 신호 · Diskerase · DynamoDB DNS 의 낡은 검사 · S3 · NLB 헬스 체크)과 Workbook 의 권고 넷 · 수리 자동화의 둘째 검사, 자동화의 아이러니(Bainbridge 1983).
- 장애 여섯: 조용히 쌓이는 토일 · 증상을 가리는 스크립트 · 드물게 도는 자동화의 실패 · 한 번에 전부를 건드림 · 자동화가 못 고치는 상태와 서툰 손 · 자동화가 만든 새 토일.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 10 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 44(런북과 운영 준비도) 뒤, 45 앞. 폴더 번호는 58 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.5 절의 44 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다). 분석의 등급은 B 이고 커리큘럼의 등급 칸은 `권장`으로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 토일의 정의와 50% 상한은 `cs/engineering/development-standards/operational-standards` 3.3절에 열 줄쯤 있다(성질의 나열 · 토일인 것과 아닌 것의 표). 깊지 않아 다시 쓰되, 그 글을 선행으로 걸고 재는 법 · 줄이는 순서 · 자동화의 실패에 무게를 뒀다. `engineering-practice/16` 은 낱말만 든다.
- Governor(자동화의 속도 상한)와 Diskerase 사례의 경과는 `reliability/49` 5절 · 적용 4절이 코드와 실험까지 다룬다. S3 2017-02-28 의 경과와 용량 제거 도구 앞의 검사(최소 용량 하한 · 창마다 상한)는 `reliability/53` 사건 1 과 "실행 확인"에 있다 — 두 사례는 표의 한 줄로만 적고 가리켰다. 처음에 짰던 "서버를 빼는 도구의 실행 전 검사" 실험은 이 둘과 겹쳐 뺐다.
- DynamoDB 2025-10 사건은 `api-design/26` 이 순서 뒤바뀜의 보기로 두 줄 든다 — 여기서는 자동화의 관점(시작할 때 한 번 본 검사 · 자동화가 스스로 못 고침 · 자동화를 끔)으로 쓰고 그 글을 걸었다. Facebook 2021-10-04 는 `network/53` 이 다뤄 쓰지 않았다.
- 런북을 스크립트로 옮기는 기준은 `reliability/44` 적용 3절(두 줄), 행동 없는 호출 경보는 `reliability/43`, 멱등은 `reliability/13`, 조정 루프는 `reliability/54`, 게임 데이는 `reliability/45`, Wheel of Misfortune 은 `reliability/26`, 오탐 페일오버는 `reliability/25` · `33` — 한 줄로 가리켰다.
- 낱말 검색(토일 · toil · 자동화 · automation · Governor · 자동 복구 · Bainbridge · ironies): `cs/` 에서 걸린 글은 위에 든 것과 `foundations/three-virtues`(게으름의 미덕 — 다른 갈래라 걸지 않았다)였다. `languages/` · `playground/` · `history/` 에서는 걸린 것이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Google SRE 책 5장 "Eliminating Toil" — 정의와 성질 여섯 · 오버헤드 · 50% · 온콜의 바닥(2/6 · 2/8) · 분기 설문(평균 약 33% · 0% 와 80%) · 토일의 원천 차례 · 엔지니어링의 갈래 · 토일이 많을 때의 해 · 각주 21(판단이 필요한 경보 대응). <https://sre.google/sre-book/eliminating-toil/>
- Google SRE 책 7장 "The Evolution of Automation at Google" — 첫 문단(force multiplier) · 자동화의 값 다섯 · 다섯 단계 · bit rot 과 드물게 도는 자동화 · MySQL on Borg 와 Decider 의 수치 · Prodtest 와 멱등한 고침 · 돌보는 팀이 바뀐 뒤의 품질 · Bigtable 사례 · Borg 와 자율 · "Reliability Is the Fundamental Feature" · Diskerase. <https://sre.google/sre-book/automation-at-google/>
- Google SRE Workbook 6장 "Eliminating Toil" — 성질마다의 보기 · Looney 의 회고 · 재는 법 세 걸음과 간접 이득 · 토일의 갈래(ticket toil) · 전략(Reject the Toil · Human-Backed Interfaces · Self-Service · Increase Uniformity · Assess Risk Within Automation · Automate Toil Response) · 사례 1 의 교훈 · 맺음 · 각주 1 · 4. <https://sre.google/workbook/eliminating-toil/>
- Lisanne Bainbridge, "Ironies of Automation", Automatica 19(6), 775–779, 1983 — 1절(남는 일 · 손 기술 · 작업 기억 · 감시와 경계 연구) · 2절(고장을 가리는 자동 제어 · "fail obviously" · 마지막 모순). 학술지의 쪽이 아니라 공개된 사본(PDF)을 받아 글자를 뽑아 읽었다. <https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf>
- AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region" — DNS Planner 와 Enactor 의 짜임 · 경쟁 조건의 경과 · 시각(11:48 PM · 12:38 AM · 2:25 AM · 2:40 AM PDT) · NLB 헬스 체크와 9:36 AM 의 조치 · 사후 조치. <https://aws.amazon.com/message/101925/>
- AWS, "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region"(2017) — 잘못 넣은 입력과 도구의 조치 대목만. <https://aws.amazon.com/message/41926/>
- 받았지만 글에 쓰지 않은 것: 두 책의 차례 쪽.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 토일 장부(6명 × 4주 · 일감 아홉 · Python 3.12.3 · Linux 7.0). 난수가 없는 계산이고 두 번 돌려 출력이 같았다. 건수 · 분 · "성질 넷 이상이면 토일"이라는 기준은 이 글이 정한 예시 값이고 글에 그렇게 밝혔다.
- 돌렸다 — 줄이는 길마다 아끼는 시간과 본전(같은 스크립트의 뒷부분). 줄어드는 비율 · 만드는 시간 · 돌보는 시간도 예시 값이다.
- 돌렸다 — 덧붙이는 고침과 맞추는 고침(Node 18.19.1). 임시 폴더의 실제 파일에 고침 둘을 세 번씩, 그리고 첫 실행이 끊긴 뒤 다시 돌렸다. 세 번 돌려 출력이 글자까지 같았다. 정리 글의 코드는 돌린 소스의 두 함수 그대로다. 질문 7 의 코드는 같은 함수에서 이름과 주석만 바꾼 것이다.
- 단계 학습의 바꾼 질문의 답(재시작이 60분이면 381.8시간 · 39.8%, 본전 8주, 순이익 0)은 손으로 셈했다.
- 돌리지 않았다 — Google 과 AWS 의 시스템 자체. 경과와 수치는 문서에서 옮겼다. 적용 4절의 검사 목록은 코드로 돌리지 않았다(같은 검사의 코드는 49 · 53 에 있다).

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/44-runbooks-and-operational-readiness/2-summary.md` 적용 "3. 자동화로 옮기는 기준"의 끝이나 "관련 주제·근거"의 후속에 한 줄: 무엇을 줄일 일로 보고 어떤 순서로 자동화하나는 `[58-toil-and-automation](../58-toil-and-automation/2-summary.md)`.
- `cs/reliability/43-alerting-and-on-call/2-summary.md` 동작·원리 1절의 "기계적인 대응만 필요하면 page가 아니다(자동화 대상)" 줄 — 토일의 정의와 재는 법.
- `cs/reliability/49-steady-state-fail-fast-and-supervision/2-summary.md` 동작·원리 5절 Governor 의 사례 줄 끝 — 자동화가 틀리는 다른 꼴(암묵적 안전 신호 · 낡은 검사)과 사람에게 남는 일은 58 의 6 · 7절.
- `cs/reliability/53-reliability-incidents/2-summary.md` 장애 시나리오 1("사람 실수"로 닫는다)의 대처 줄 — 도구의 실행 전 검사 목록은 58 적용 4절.
- `cs/engineering/development-standards/operational-standards/2-summary.md` 3.3절 끝과 `cs/engineering-practice/16-operational-standards/2-summary.md` "관련 주제·근거" — 토일을 재고 줄이는 법.
- `cs/reliability/54-container-orchestration-and-reconciliation/2-summary.md` 동작·원리 2절 — 조정 루프가 자동화의 다섯 단계 가운데 어디인가.

### 확인하지 못한 것

- Bainbridge 의 논문은 학술지(Automatica)의 쪽을 열지 않고 공개된 사본을 받았다. 권 · 호 · 쪽(19(6), 775–779)은 그 사본의 머리글에서 옮겼다. 글자를 뽑는 과정에서 낱말이 깨진 곳이 있어(`h u m a n` 등) 인용은 깨지지 않은 짧은 구절 하나만 영문으로 실었다.
- SRE 책 5장의 설문 수치(평균 약 33% · 0% 와 80%)와 7장의 광고 DB 수치는 책이 쓰인 때(2016년 출간)의 것이다. 지금의 값은 알 수 없다.
- 동작·원리 4절의 "줄이는 순서" 그림은 Workbook 의 전략을 이 글이 순서로 놓은 것이다. Workbook 은 "원천에서 없애는 것이 최선", "거절이 가장 먼저 따져 볼 선택", "사람이 뒤에 있는 인터페이스 다음에 셀프서비스"까지는 적지만 여섯을 한 줄로 세우지는 않는다(글에 풀이라고 적었다). 6절의 표(틀린 꼴 다섯)와 적용 4절의 검사 목록도 이 글이 묶은 것이다.
- AWS 의 DynamoDB 요약에서 NLB 대목의 시각(9:36 AM)은 날짜가 10월 20일이라는 것을 글의 앞뒤로 읽었다. 요약은 그 줄에 날짜를 따로 적지 않는다.
- 실험 셋은 모두 이 글이 만든 작은 모형과 파일이다. 실제 팀의 측정이나 실제 설정 관리 도구의 동작이 아니다.
- 7장이 각주로 드는 xkcd 1205 와 Workbook 의 그림 6-1(xkcd 1319)은 열지 않았고 글에 쓰지 않았다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 110개쯤(수치 · 인용 · 시각 · 실험 출력 · 다른 주제를 가리킨 줄)을 출처 여섯을 새로 받아 대조했다(2026-12-31). SRE 책 두 장 · Workbook 6장 · Bainbridge 의 논문 · AWS 의 요약 둘에서 옮긴 수치와 시각은 모두 같았다. 실험 셋을 다시 돌려 출력이 글자까지 같았고, 질문 7 의 코드도 따로 돌려 정답과 같음을 확인했다. 정리 글에서 고친 것은 열일곱 곳이다. ① 광고 DB 를 "4단계에서 5단계로 넘어간 보기"라 한 것은 7장에 없어 지웠고, 2008년 말의 것은 시험 삼아 올린 것이며 "주에 한두 번"은 잦을 때의 값임을 적었다. ② Diskerase 가 지우기로 보낸 것은 "거의 모든 콜로"가 아니라 모든 콜로에 둔 기계 거의 전부다. ③ NLB 는 오가는 검사 결과가 헬스 체크 시스템의 부하를 늘려 늦어진 끝에 자동 페일오버가 걸린 것이라, 빠진 가운데 걸음을 넣었다(표와 본문). ④ "작게 시작해 넓힌다"는 급한 것 몇 개를 먼저 하라는 말이고, 본전이 빠른 차례는 이 글의 풀이임을 밝혔다(정답 5 도). ⑤ 논문의 단정을 원문의 세기로 낮췄다(숙련자가 비숙련자가 "돼 있을 수 있다" · 자동 제어가 고장을 가릴 "수 있다" · 이상 때 더 숙련된 운영자를 부르는 길도 있다 — 정답 10 도). ⑥ AWS 의 요약은 운영자의 손이 서툴렀다고 적지 않으므로 그 대목이 이 글의 풀이임을 세 곳(7절 · 장애 5 · 정답 8)에 밝혔다. ⑦ 적용 4절의 검사 목록이 어디서 왔는지를 바로 적었다. ⑧ 나머지는 뜻이 둘로 읽히던 문장(도구를 쓰는 사람이 만든다 · 절의 교훈을 장의 맺음이라 한 곳)과 처음 나온 약어의 풀이다. 질문 5 의 표가 질문 3 의 답(일감마다의 시간)을 미리 보여 주어 건수와 건당 분으로 바꿨고, "토일 넷"은 셋이라 고쳤다. 단계 학습에는 빠져 있던 "토일을 재는 법" 절을 더하고 질문 3 의 힌트를 줄였다. 남은 약한 곳: 장부와 본전의 수는 모두 정한 예시 값이고, 줄이는 여섯 길의 차례와 사고의 다섯 꼴은 이 글이 묶은 것이며, 적용 4절의 검사는 돌려 보지 않았다.

## 59-continuous-profiling — 연속 프로파일링

### 범위

- 필요할 때 뜨는 프로파일이 답하지 못하는 물음 셋(지나간 시각 · 배포 앞뒤 · 서버 전체)과 연속 프로파일링의 구성(수집 · 심볼화 · 저장 · 질의, push와 pull).
- 비용의 구조: 사건 수 × 사건 하나의 값. 타이머가 만드는 사건(빈도가 상한)과 일이 만드는 사건(건너뛰며 적기). 문서마다 적힌 오버헤드 수치와 그 조건.
- 두 방향의 샘플링(한 대의 빈도, 켜 두는 시간과 대수), 소수 빈도(19Hz), 커널의 `perf_cpu_time_max_percent`, 표본 수와 오차(√N).
- 스택을 얻는 두 자리(런타임 안 · eBPF 에이전트)의 맞바꿈, 프레임 포인터와 `.eh_frame`, 나중에 하는 심볼화.
- pprof `profile.proto`의 꼴과 더하기 · 빼기, 레이블, OpenTelemetry의 프로파일 신호(Alpha)와 다른 신호에 잇는 두 축.
- 장애 여섯: 전부 적는 설정 · 잘린 스택과 주소뿐인 프로파일 · 과부하 시각의 빈 구간 · 구간 비교의 오독 · 열린 프로파일 엔드포인트 · 레이블 카디널리티.
- 파일: 정리 글(432줄) · 질문 10 · 정답 10 · 단계 학습(절 10 · 새 질문 없음 · 통합 1) · `metadata.md`.
- 읽는 자리: 36(profiling) 뒤. 폴더 번호는 59 이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 11.3 절의 36 줄 아래에 줄을 더하고 README 는 생성기로 다시 만들었다).

### 이미 있어 뺀 것과 가리킨 글

- 프로파일의 종류(CPU · wall · lock · alloc), 플레임 그래프 읽기, 세이프포인트 편향, 컨테이너의 `perf_event_open` 차단은 `reliability/36` — 다시 정의하지 않았다. 36 은 이 주제를 장애 시나리오 4 의 한 줄("지속 프로파일링")로만 남긴다. 같은 것을 이 글은 "연속 프로파일링"이라 부르고 첫머리에서 두 이름이 같음을 밝혔다.
- eBPF 의 장치(적재 · 검증 · 훅 · 맵 · 권한)는 `os/42-ebpf-and-dynamic-tracing` 의 몫이라 뺐다. 이 작업 브랜치에는 그 폴더가 아직 없어(다른 브랜치에서 main 에 들어갔다) 링크가 아니라 코드 글자로 가리켰다.
- `perf` 와 스택 표본은 `os/31`, 프레임 포인터의 정의는 `architecture/10`, 카디널리티는 `reliability/16` · `55`, 트레이스는 `reliability/17`, 표본 오차의 배경은 `data-analysis/07`, `go tool pprof -top` 읽기는 `languages/go/syntax/50` — 모두 한 줄로 가리켰다.
- 힙 누수를 시간에 따라 보는 법은 `reliability/37` 의 몫이라 다루지 않았다.
- 낱말 검색(연속 · 지속 · 상시 프로파일링 · continuous profiling · Pyroscope · Parca · Google-Wide Profiling · pprof): `cs/` 에서 이 범위에 걸린 글은 `reliability/36`(한 줄)과 `reliability/52`(증상 색인의 한 줄)뿐이었고, `languages/go` 의 글들은 `pprof` 로 프로파일 하나를 읽는 법만 다룬다. `playground/` 에는 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Ren 외, "Google-Wide Profiling: A Continuous Profiling Infrastructure for Data Centers", IEEE Micro 2010년 7·8월호(PDF 를 받아 글자로 바꿔 읽었다) — 두 방향의 샘플링, 0.01% 미만과 그 세 조건, 수집기의 무작위 선택, 심볼화, 차원과 키, √N 추세선. <https://research.google.com/pubs/archive/36575.pdf>
- Go 1.27.1(이 PC 에 깔린 것) — `runtime/pprof/pprof.go` 의 100Hz 주석, `go doc` 의 `MemProfileRate` · `SetBlockProfileRate` · `SetMutexProfileFraction` · `SetCPUProfileRate` · `pprof.Do` · `pprof.Profile`, `net/http/pprof` 패키지 문서. Go 문서 "Diagnostics"(운영에서의 프로파일링). <https://go.dev/doc/diagnostics>
- pprof 저장소 `proto/README.md` · `profile.proto` — 형식의 다섯 요소, 같은 스택의 합치기, string_table. <https://github.com/google/pprof/tree/main/proto>
- JEP 328(Success Metrics 의 1%) · JEP 509(JDK 25 · 실험 · `throttle` 기본 500/s · 연속 프로파일링 문단) · JDK 21 `java` 매뉴얼(`-XX:StartFlightRecording` 의 `maxage` · `settings`, `default.jfc` 와 `profile.jfc`). <https://openjdk.org/jeps/328> · <https://openjdk.org/jeps/509>
- async-profiler v4.6(2026-10-19 — 릴리스 API 로 확인) `docs/ProfilerOptions.md` 의 `--loop`. <https://github.com/async-profiler/async-profiler/blob/v4.6/docs/ProfilerOptions.md>
- OpenTelemetry "Profiles"(상태 Alpha · 네 번째 신호 · 두 축 · 수집 방식), 명세 상태 페이지(Profiles 의 Protocol: development), 블로그 2024-03-19 "OpenTelemetry announces support for profiling" · 2024-06-07 "Elastic Contributes its Continuous Profiling Agent to OpenTelemetry". `opentelemetry-ebpf-profiler` 의 README(1% · 250MB · `.eh_frame` · 커널 5.10 이상)와 `cmd/otelcol-ebpf-profiler/local.example.yaml`(권한 · `samples_per_second: 20`). <https://opentelemetry.io/docs/concepts/signals/profiles/>
- Parca "Overview" · "Parca Agent Design"(19Hz 와 그 까닭 · 10초마다 읽기 · 맵 둘 · 심볼화). <https://www.parca.dev/docs/parca-agent-design/>
- Grafana Pyroscope "What is continuous profiling?"(정의 · 약 2\~5%). <https://grafana.com/docs/pyroscope/latest/introduction/continuous-profiling/>
- Google Cloud Profiler "Cloud Profiler overview"(5% · 0.5% · 30일) · "Profiling concepts"(1분에 하나 · 10초). <https://cloud.google.com/profiler/docs/about-profiler>
- Brendan Gregg "The Return of the Frame Pointers"(2024-03-17) · Fedora "Changes/fno-omit-frame-pointer" · Ubuntu 블로그(24.04 LTS 의 프레임 포인터). <https://www.brendangregg.com/blog/2024-03-17/the-return-of-the-frame-pointers.html>
- Linux 커널 문서 `admin-guide/sysctl/kernel.rst` 의 `perf_cpu_time_max_percent`(master 가지의 원문).

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — CPU 프로파일의 표본 빈도와 비용(Go 1.27.1 · Linux 7.0 · `GOMAXPROCS=4`): 깊이 16 · 256 × 끔/100/1000/10000Hz × 7번 반복을 두 번씩. 글의 출력은 첫 번째 것이고 범위는 두 번의 값이다. 깊이 256 의 두 번째는 다른 실행과 겹쳐 돈 것을 버리고 다시 돌렸다.
- 돌렸다 — 사건마다 적는 프로파일의 비용(`MemProfileRate` · `SetBlockProfileRate` 각 네 값 × 7번 반복을 두 번씩).
- 돌렸다 — 표본 수와 오차의 모형(Python 3.12.3 · 씨앗 고정 · 한 번).
- 돌렸다 — 구간 넷을 남기는 수집기와 `go tool pprof -tags` · `-diff_base`(CPU 둘에 고정 · 세 번). 처음 짠 꼴(2ms 간격으로 두 끝점을 번갈아 부르는 부하 · 1\~2초 구간)은 구간마다 값이 크게 달라 버렸고, 도착 간격과 끝점을 무작위로 바꾸고 구간을 4초로 늘린 것을 글에 실었다. 버린 꼴의 출력은 남기지 않았다.
- 돌리지 않았다 — eBPF 에이전트(root 권한이 필요하다), JFR 의 연속 기록과 async-profiler `--loop`, 프로파일 저장소(Parca · Pyroscope). 적용 2절의 명령 넷도 돌려 보지 않았고 글에 그렇게 밝혔다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/36-profiling/2-summary.md` — 장애 시나리오 4 의 대처("지속 프로파일링…") 끝이나 "관련 주제·근거"의 후속에 한 줄: `[59-continuous-profiling](../59-continuous-profiling/2-summary.md)` — 늘 켜 두는 프로파일의 비용과 저장.
- `cs/reliability/52-reliability-symptom-index/2-summary.md` — "장애 때 느렸는데 다음 날 프로파일은 깨끗" 줄의 가리킴에 59 를 더한다.
- `cs/reliability/55-telemetry-pipeline-and-log-storage/2-summary.md` "관련 주제·근거" — 네 번째 신호(프로파일).
- `cs/reliability/37-memory-leak-and-heap-analysis/2-summary.md` "관련 주제·근거"의 선행 — 힙 프로파일을 시간에 따라 남기기.
- `cs/os/42-ebpf-and-dynamic-tracing/2-summary.md`(main 에 있다) — 들머리의 "운영에서 늘 켜 두는 프로파일링의 설계는 범위 밖이다" 문장 옆이나 "관련 주제·근거"에 59 로 가는 링크. 이 글 쪽에서도 두 브랜치가 합쳐진 뒤 `os/42` 를 가리키는 코드 글자 두 곳(들머리 · 관련 주제의 선행)을 링크로 바꾸면 좋다.
- `cs/os/31-os-observability-tools/2-summary.md` "관련 주제·근거"의 후속.

### 확인하지 못한 것

- 10000Hz 를 청해도 표본이 스레드마다 초당 약 1,000개에서 멈춘 까닭(글에 `[?]` 로 적었다).
- 구간 실험에서 부하가 오른 뒤 같은 일이 더 빨리 끝난 까닭. CPU 주파수 조절(`intel_pstate` · `powersave`)로 짐작하고 글에 `[?]` 로 적었다. 주파수를 재지 않았다.
- 문서마다의 오버헤드 수치(JEP 328 의 1% · eBPF profiler 의 1% · Cloud Profiler 의 5%와 0.5% · Pyroscope 의 2\~5%)는 그 문서가 적은 값을 옮긴 것이다. 이 PC 에서 재지 않았다.
- Parca · Pyroscope · Cloud Profiler · OpenTelemetry 의 문서는 버전이 붙지 않은 지금의 문서를 받았다. OpenTelemetry 프로파일 신호의 상태(Alpha)는 2026-12-31 의 문서 표기다.
- Fedora 의 프레임 포인터 변경이 38 뒤의 버전에서도 유지되는지, Ubuntu 가 예고한 상세 벤치마크는 열지 않았다.
- IEEE Micro 의 권 · 호 번호와 끝 쪽수는 받은 PDF 에서 확인하지 못해 적지 않았다(2010년 7·8월호 · 65쪽에서 시작함만 확인).
- `kernel.perf_cpu_time_max_percent` 의 기본값을 문서에서 확인하지 않았다(이 PC 에서 읽은 값 25 만 적었다).

### 출처 대조

출처 21개(논문 · 문서 · 소스)를 새로 받아 정리 글의 사실 문장 약 95개를 대조했다. 영문 인용과 수치 · 날짜 · 버전은 출처와 같았다. 정리 글에서 고친 것은 여섯이다. ① wall 프로파일의 표본 수를 "빈도 × 실행 중인 스레드 수"로 적은 그림(wall 은 잠든 스레드까지 찍는다 — async-profiler 문서와 36) ② JEP 509 의 "충분히 낮은 `throttle`"(원문은 오버헤드가 충분히 낮은 설정이다) ③ 구간 실험의 도착 간격(2ms 는 워커마다의 값이고 합치면 1ms 에 하나다) ④ 바뀌지 않은 두 구간의 차이 ±0.12s(여섯 번 더 돌리니 ±0.27s, `encode` 의 증가는 +0.33\~+0.91s) ⑤ 장애 시나리오 4 의 같은 값 ⑥ `SetBlockProfileRate(1000000)` 이 "끈 것과 편차 안에서 같다"는 말(네 번 더 돌리니 중앙값이 2\~12% 길었다). 질문 9 의 도착 간격과, 정답 2 · 4 · 9 · 10(프로파일 안에 명령줄이 들어 있다는 말 포함), 단계 학습 Q4 의 두 줄도 맞췄다. 네 실험을 모두 다시 돌렸다. 모형은 출력이 글자까지 같았고, 표본 빈도와 할당의 비용은 거의 같게 나왔다. 남은 약한 곳: 4초 구간의 표본이 적어 차이 실험의 값은 돌릴 때마다 크게 달라진다. 10000Hz 에서 표본이 멈춘 까닭과 클럭의 영향은 여전히 `[?]` 다. eBPF 에이전트 · JFR · async-profiler `--loop` · 프로파일 저장소는 돌려 보지 않고 문서로만 대조했다.
