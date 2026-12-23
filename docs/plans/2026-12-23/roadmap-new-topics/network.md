# 로드맵의 새 주제 — network

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 24-application-protocol-framing — 응용 프로토콜의 프레이밍

### 범위

- TCP 는 바이트의 순서만 전한다 — 부분 읽기 · 붙은 읽기 · 우연히 맞는 읽기.
- 경계를 적는 방법 넷(고정 길이 · 구분자 · 길이 접두 · 연결 닫기)과 맞바꿈, 본문 속 구분자를 다루는 세 길, 길이 자리의 설계(폭 · 바이트 순서 · 무엇을 세나 · 글자인가 이진수인가), TLV.
- 수신 파서(누적 버퍼와 상태 기계의 세 규칙), 최대 길이와 방어(상한을 검사하는 자리 · 넘었을 때 · 시간과 누적 버퍼의 상한), 층마다 따로 있는 프레이밍.
- 장애 다섯: 부하가 높을 때만 나는 파싱 오류 · 길이 자리에 들어온 다른 프로토콜의 바이트 · 상한 없는 길이와 메모리 고갈 · 밀린 경계 · 본문에 섞인 구분자.
- 파일: 정리 글 · 질문 10 · 정답 10 · 단계 학습(절 10 · 통합 1) · `metadata.md`.
- 읽는 자리: 23(소켓 API) 뒤, 25(커널 네트워크 스택) 앞. 영역 목록의 24번 줄은 커리큘럼에 이미 있었고, 생성기가 새 폴더를 그 줄의 노트 칸에 더했다(옛 연결 `systems/resp-protocol` 은 그대로 남는다).

### 이미 있어 뺀 것과 가리킨 글

- 부분 읽기 · 부분 쓰기의 반복 루프(`readFully` · "다 쓸 때까지 쓰기")는 `network/23-socket-api` 가 다룬다 — 다시 만들지 않고 가리켰다. 이 주제는 "그 n 을 어디서 아는가"부터 쓴다.
- HTTP/1.1 본문의 끝(`Content-Length` · chunked)과 요청 스머글링은 `network/40` 이 다룬다 — 한 문단으로 줄이고 가리켰다.
- HTTP/2 프레임과 스트림은 `network/36`, WebSocket 프레임의 자세한 꼴은 `network/38`, gRPC 는 `api-design/15`, MCP 의 전송은 `ai-engineering/21`, varint 는 `api-design/08`, 바이트 순서는 `architecture/06`, 원형 버퍼는 `data-structure/25`, DER 은 `network/30`, 느린 요청 공격은 `security/28`, 연결 종료와 메시지 완결의 구별은 `network/19` — 모두 길이 자리 · 상한의 사례로만 들고 가리켰다.
- RESP 의 타입별 꼴과 손으로 짠 파서는 `systems/resp-protocol` 에 있다 — 구분자와 길이 접두를 섞는 사례로만 들었다.
- `languages/` · `playground/` 에는 프레이밍을 다루는 글이 없었다(낱말 검색: 프레이밍 · 길이 접두 · length-prefix).

### 연 출처(원문을 받아 대조한 것)

- RFC 9293 §3.7 — 세그먼트 경계와 읽기 · 쓰기 버퍼 경계 사이의 대응을 보장하지 않는다는 문장. <https://www.rfc-editor.org/rfc/rfc9293.html>
- recv(2) — 있는 만큼을 요청 크기 이하로 돌려준다. <https://man7.org/linux/man-pages/man2/recv.2.html>
- RFC 9112 §2.2 · §6.3 · §7.1.1 — 메시지의 꼴, 연결 닫기로 끝나는 응답의 약점(SHOULD), 유효하지 않은 `Content-Length` 는 복구할 수 없는 오류, 길이 제한과 타임아웃. <https://www.rfc-editor.org/rfc/rfc9112.html>
- RFC 9113 §4.1 · §4.2 — 9옥텟 헤더 · 24비트 길이 · 모르는 종류의 프레임 무시 · 2^14 와 2^24-1 · `FRAME_SIZE_ERROR`. <https://www.rfc-editor.org/rfc/rfc9113.html>
- RFC 6455 §5.2 · §5.4 · §10.4 — 7 / 7+16 / 7+64 비트 길이 · fragmentation 의 목적 · 프레임과 조립한 메시지의 상한. <https://www.rfc-editor.org/rfc/rfc6455.html>
- RFC 8446 §5.1 — `uint16 length` · 2^14 · `record_overflow` · 첫 ClientHello 레코드의 버전 0x0301. <https://www.rfc-editor.org/rfc/rfc8446.html>
- RFC 5321 §4.5.2 · §4.5.3.1.4 · §4.5.3.1.6 — 점 덧붙이기(투명성) · 명령 줄 512옥텟 · 본문 줄 1000옥텟. <https://www.rfc-editor.org/rfc/rfc5321.html>
- RFC 8259 §2 · §7 — 토큰 사이의 공백 · 문자열 안 제어 문자의 이스케이프. <https://www.rfc-editor.org/rfc/rfc8259.html>
- Redis 프로토콜 명세와 `redis.conf`(unstable 가지) — 단순 문자열의 CR · LF 금지 · "binary-safe" 문장 · `proto-max-bulk-len 512mb` · `client-query-buffer-limit 1gb` 와 그 주석. <https://redis.io/docs/latest/develop/reference/protocol-spec/>
- Apache Kafka 4.4 Protocol Guide · Broker Configs · `NetworkReceive.java`(trunk) — "size delimited" · INT32 의 big-endian · `socket.request.max.bytes` 기본 104857600 · 예외 문구. <https://kafka.apache.org/44/design/protocol/>
- gRPC over HTTP2(`PROTOCOL-HTTP2.md`) · `channel_arg_names.h` — Length-Prefixed-Message 의 꼴 · DATA 프레임 경계와 무관 · 수신 4MB 기본. <https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-HTTP2.md>
- Protocol Buffers Encoding · Techniques — 옛 파서가 새 필드를 건너뛴다 · "not self-delimiting". <https://protobuf.dev/programming-guides/encoding/>
- Model Context Protocol 명세 2026-07-28 stdio — 줄바꿈으로 나누고 메시지 안의 줄바꿈 금지. 명세 첫 화면에서 지금의 판이 2026-07-28 임을 확인했다. <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio>
- Language Server Protocol 3.17 Base Protocol — `Content-Length` 헤더와 `\r\n\r\n`. <https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/>
- Netty 4.1 소스의 클래스 주석(`ByteToMessageDecoder` · `LengthFieldBasedFrameDecoder` · `DelimiterBasedFrameDecoder` · `LineBasedFrameDecoder`) — 읽기 위치를 바꾸지 말고 돌아가라 · `failFast` · 줄 끝을 느슨하게 받을 때의 경고. <https://github.com/netty/netty/tree/4.1/codec/src/main/java/io/netty/handler/codec>
- Java 21 API(`DataInput` · `DataInputStream` · `ByteBuffer`) — `readInt` 의 식 · 처음 순서 `BIG_ENDIAN`. <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/DataInput.html>
- Beej's Guide to Network Programming §7.6 — 길이를 앞에 붙인 패킷 · 작업 버퍼 · 원형 버퍼 언급. <https://beej.us/guide/bgnet/html/split/slightly-advanced-techniques.html>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 쓰기 경계와 `'data'` 경계(Node v18.19.1 · 루프백 TCP · 10회). 끊긴 작업을 이으면서 10회를 다시 돌려 같은 결과를 봤다(A 는 모두 1번 · B 는 모두 2번 · C 는 5 ~ 6번).
- 돌렸다 — 길이 접두 디코더와 틀린 수신기(JDK 21.0.5 temurin · `-Xmx64m` · 무작위 분할 1000가지). 다시 돌려 글의 출력과 글자까지 같음을 봤다. 정리 글의 디코더 코드는 돌린 소스와 같다.
- 돌렸다 — 진단 명령 두 줄(`to_bytes` · `xxd`)과 글의 계산값(1195725856 = `GET ` · 0x04000000 · 0x16030100 · `POST` = 1347375956).
- 돌리지 않았다 — Kafka 브로커를 띄워 `Invalid receive` 를 재현하는 일(Docker 를 쓰지 않는다). 문구는 소스에서 인용했고 글에 그렇게 밝혔다.
- 돌리지 않았다 — Netty 디코더의 동작(새 의존성을 받지 않았다). 클래스 주석만 인용했다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/23-socket-api/2-summary.md` "관련 주제·근거"의 후속 · 연결 첫 줄 — 지금은 `24-application-protocol-framing` 이 글자뿐이고 `systems/resp-protocol` 로 이어져 있다. `[24-application-protocol-framing](../24-application-protocol-framing/2-summary.md)` 로 바꾸면 좋다. 본문의 "(24번 프레이밍)" · "(24번)" 두 곳도 같은 링크를 걸 수 있다.
- `cs/network/40-chunked-and-streaming-responses/2-summary.md` "관련 주제·근거"의 선행 첫 줄 — `24 application-protocol-framing — 연결 노트 systems/resp-protocol` 을 새 글의 링크로.
- `cs/network/36-http2-multiplexing/2-summary.md` 와 `cs/network/38-websocket-sse-long-lived/2-summary.md` "관련 주제·근거"의 선행에 한 줄 — 프레임의 길이 자리와 상한의 일반론.
- `cs/api-design/15-rpc-and-grpc/2-summary.md` 의 선행 줄 · `cs/ai-engineering/21-mcp-protocol/2-summary.md` 의 선행에 한 줄 — 길이 접두 메시지 · stdio 의 줄 단위 프레이밍.
- `cs/systems/resp-protocol/2-summary.md` — 프레이밍 일반은 이 글이라는 한 줄.
- 커리큘럼 정본의 24번 줄 "근거" 칸은 `Beej 7.5 [?]` 로 적혀 있다. 받은 원문에서는 §7.6 "Son of Data Encapsulation" 이다(커리큘럼은 고치지 않았다).

### 확인하지 못한 것

- Node 실험의 조각 수와 크기는 이 PC 의 커널 버퍼 설정에 달렸다. 다른 환경에서는 수가 다르게 나온다(글에는 "실행마다 달랐다"까지만 적었다).
- `redis.conf` · `NetworkReceive.java` · `channel_arg_names.h` · `PROTOCOL-HTTP2.md` 는 기본 가지의 오늘 판을 받았다. 특정 릴리스 태그의 값과 견주지는 않았다.
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.
- `metadata.md` 의 초안 칸은 `2026-12-23 (claude-fable-5-2)` 로 적었다. 이 영역의 기존 글은 `(Claude)` 로 적는다.

### 출처 대조

다른 워커가 출처 25가지(RFC 9293 · 9112 · 9113 · 6455 · 8446 · 5321 · 8259, recv(2), Beej, Redis 명세와 `redis.conf`, Kafka 4.4 Protocol Guide · Broker Configs · `NetworkReceive.java`, gRPC `PROTOCOL-HTTP2.md` · `channel_arg_names.h`, Protobuf 두 쪽, MCP 2026-07-28 stdio, LSP 3.17, Netty 4.1 소스 셋, Java 21 `DataInput` · `ByteBuffer`)를 새로 받아 정리 글의 사실 문장 약 75개와 정답 · 단계 학습의 대응 문장을 견주었다. 두 실험(Node v18.19.1 쓰기 경계 · JDK 21.0.5 디코더)과 진단 명령 두 줄 · 계산값(1195725856 · 1347375956 · 67,108,864 · 0x16030100)도 다시 돌려 글의 출력과 같음을 봤다(Node C 의 이벤트 수는 다시 돌린 10회에서 5번 5회 · 6번 5회로, 글의 "5 ~ 6번"과 맞는다). 고친 것은 8곳이다 — recv(2)가 "normally" 라고 한 것을 "보통"으로 살리고 `MSG_WAITALL` 예외를 밝힘(정리 글 · 정답 · 단계 학습의 같은 문장), RFC 6455 §10.4 의 "a long stream of small frames"를 "끝없이"에서 "길게 이어"로, TLS 의 2^14 상한이 평문 레코드(`TLSPlaintext`)의 것임을 표와 층 그림에 밝힘, 첫 ClientHello 의 버전 0x0301 이 권고(SHOULD)이고 넷째 바이트가 길이의 높은 바이트임을 밝힘, Netty `failFast` 의 근거가 클래스 주석이 아니라 생성자 주석임, Java 실험 5행이 디코더에 넣은 네 메시지가 아니라 `PING` · 한글 문장 · `END` 세 메시지를 문자열로 나눈 것임. 남은 약한 곳: 23번은 "붙어 읽기", 이 글은 "붙은 읽기"라고 써 낱말이 조금 다르다(23번은 고치지 않았다). Node 실험의 조각 수는 환경에 달린 관찰이다. Kafka 브로커와 Netty 디코더의 동작은 소스 인용만이고 돌려 보지 않았다.
