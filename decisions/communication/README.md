# communication — 통신을 정할 때

서비스와 서비스, 브라우저와 서버가 무엇으로 통신할지, 그리고 그 통신이 실패하거나 두 번 일어날 때 무엇을 할지 정할 때 읽는 갈래다.\
대체로 위에서 아래 차례로 읽는다 — 함께 성공해야 하나 → 동기 호출인가 메시지인가 → (메시지면) 어느 브로커 → 중요도 등급과 장애 대응.

정하려는 것마다 읽을 문서를 번호 차례로 적었다.

### 우리가 만든 서비스들이 서로 어떻게 통신하나

폴더 [service-to-service/](service-to-service/).\
일관성, 동기 호출인가 메시지인가, HTTP인가 gRPC인가(본문 형식·큰 바이트·스트림 포함), 암호화를 정한다.\
우리가 배포하지 않는 시스템(남이 만든 웹 화면 포함)이 우리를 부르는 방식도 여기에 있다.

1. [01 일관성](service-to-service/01-consistency.md)
2. [02 동기 호출인가 메시지인가](service-to-service/02-sync-call-or-message.md)
3. [03 HTTP인가 gRPC인가](service-to-service/03-http-or-grpc.md)
4. [04 암호화](service-to-service/04-encryption.md)

### 메시지를 골랐을 때 어느 브로커를 쓰나

폴더 [messaging/](messaging/).

1. [01 어느 브로커](messaging/01-which-broker.md)
2. [02 기능 비교](messaging/02-feature-comparison.md)
3. [03 규모별 한계](messaging/03-limits-by-scale.md)

### 우리가 만들어 배포하는 화면이 브라우저에서 서버와 어떻게 통신하나

폴더 [browser-to-server/](browser-to-server/).\
HTTP + JSON, GraphQL, SSE, WebSocket 가운데 무엇을 쓸지 정한다.

1. [01 무엇으로 통신할까](browser-to-server/01-which-method.md)
2. [02 기능 비교](browser-to-server/02-feature-comparison.md)
3. [03 규모별 한계](browser-to-server/03-limits-by-scale.md)

### 호출과 메시지가 실패하거나 두 번 처리될 때

폴더 [failure-handling/](failure-handling/).\
중요도 등급, 동기 호출의 타임아웃·재시도·멱등 키, 메시지의 Outbox·Inbox·다시 받기, 순서를 정한다.

1. [01 중요도 등급](failure-handling/01-criticality.md)
2. 동기 호출이면
   1. [02 타임아웃](failure-handling/02-sync-timeouts.md)
   2. [03 재시도와 멱등 키](failure-handling/03-sync-retries-and-idempotency-keys.md)
   3. [04 모은 응답의 일부 실패](failure-handling/04-aggregated-response.md)
3. 메시지면
   1. [05 메시지의 전달 보장](failure-handling/05-messages.md)
   2. [06 메시지의 순서](failure-handling/06-message-ordering.md)

아직 쓰지 않은 것: 파일 전송(올리기, 내려받기)과 미디어 스트리밍 · 모바일 앱과 서버의 통신 · 외부 시스템과 붙는 법(외부 연계) · 여러 인스턴스에 나누는 법(부하 분산).

문서를 읽는 법(줄의 칸, 근거의 종류)은 [decisions/README.md](../README.md)에 있다.
