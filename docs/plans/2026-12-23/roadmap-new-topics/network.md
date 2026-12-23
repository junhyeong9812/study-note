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

## 56-container-and-cluster-networking — 컨테이너와 클러스터 네트워크 (앞 편 — 호스트 한 대)

### 범위

- 호스트 한 대 안에서 컨테이너의 네트워크가 조립되는 길: 네트워크 네임스페이스(스택 한 벌 · 포트와 루프백이 따로) → veth 쌍 → 브리지(스위치이자 게이트웨이) → 밖으로 나가기(전달 · masquerade) → 포트 게시(PREROUTING 의 DNAT · FORWARD 를 지난다) → 같은 게시 포트로 들어오는 여러 길(OUTPUT 규칙 · 사용자 공간 프록시 · hairpin) → 컨테이너 DNS(default bridge 와 사용자 네트워크 · 내장 DNS · Compose 의 서비스 이름).
- 커널의 부품을 먼저 쓰고 Docker Engine(29.10 의 문서와 `docker-v29.10.2` 소스)이 만드는 것을 옆에 적었다.
- 장애 다섯: 컨테이너의 `localhost` · 방화벽을 지나친 게시 포트 · 풀리지 않는 컨테이너 이름 · 나가지 못함과 FORWARD `DROP` · 다시 만든 컨테이너의 주소.
- 파일: 정리 글(455줄 — 실험 출력 블록 다섯이 들어 상한 450을 조금 넘는다) · 질문 10 · 정답 10 · 단계 학습(절 12 · 통합 1) · `metadata.md`.
- 읽는 자리: 48(방화벽) 뒤, 49(종합) 앞. 뒤 편(58번 — 클러스터: 오버레이 · Pod · Service · Ingress)은 아직 없어 글자로만 가리켰다.
- 영역 목록: 커리큘럼 정본(`docs/plans/2026-09-27/cs-fundamentals-roadmap/curriculum.md`)의 7.9 절에 56번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `필수`로 적었다(분석의 S 등급을 이 영역의 세 등급 가운데 가장 가까운 것으로 옮긴 것 — 바꿔도 된다).

### 이미 있어 뺀 것과 가리킨 글

- namespace 의 뜻과 종류는 `os/28` — 다시 정의하지 않고 가리켰다.
- 스위치의 자가 학습 · 리눅스 브리지 명령은 `network/06`, "직접 보낼까 게이트웨이에게 줄까"는 `network/08`, SNAT · DNAT · MASQUERADE 의 뜻과 변환표 · conntrack 표가 찼을 때는 `network/11`, netfilter 의 갈고리 그림과 INPUT · FORWARD 는 `network/48` — 모두 가리키기만 했다.
- `ndots` 와 검색 목록 · 쿠버네티스의 `ndots:5` · 런타임의 DNS 캐시는 `network/28` — 내장 DNS 가 (호스트 설정에 `ndots` 가 없을 때) `ndots:0` 을 넣는다는 사실만 적고 가리켰다.
- Docker 대역과 사내 대역의 겹침은 `network/07` 의 장애 절에 있다 — 한 줄로 가리켰다.
- `nsenter -n` 은 `network/50`, 네트워크 네임스페이스를 나눠 쓰는 사이드카는 `reliability/50` — 가리키기만 했다.
- 쿠버네티스의 NetworkPolicy(`network/48` 7절) · Pod · Service · 오버레이는 뒤 편의 몫이라 쓰지 않았다.
- `languages/` · `playground/` 에는 이 범위를 다루는 글이 없었다(낱말 검색: veth · docker0 · 네트워크 네임스페이스 · netns · 포트 게시 · MASQUERADE · ndots).

### 연 출처(원문을 받아 대조한 것)

- network_namespaces(7) — 네임스페이스가 따로 갖는 것 · 물리 장치와 veth 의 수명. <https://man7.org/linux/man-pages/man7/network_namespaces.7.html>
- veth(4) — 쌍으로 만든다 · 한쪽에 보낸 것은 곧바로 반대쪽에서 받는다 · 한쪽이 내려가면 쌍이 내려간다 · `peer_ifindex`. <https://man7.org/linux/man-pages/man4/veth.4.html>
- ip-netns(8) · bridge(8)(`hairpin`) · iptables-extensions(8)(DNAT · MASQUERADE · addrtype) · curl(1)(종료 코드 7 · 28).
- 커널 문서 `Documentation/networking/ip-sysctl.rst`(`ip_forward` 기본 0 · `route_localnet`) · `bridge.rst`(`br_netfilter`) — torvalds/linux 의 master 에서 받았다.
- Docker Engine 문서(docker/docs 저장소 main 의 원문): Networking overview · Bridge network driver · Port publishing and mapping · Packet filtering and firewalls · Docker with iptables · Docker with nftables · Networking in Compose. <https://docs.docker.com/engine/network/>
- docker/cli `docs/reference/commandline/container_run.md` — `--add-host` 와 `host-gateway`.
- moby/moby 태그 `docker-v29.10.2`(받은 날의 가장 새 릴리스 — 2026-12-10)
  - `integration/network/bridge/iptablesdoc/index.md` · `generated/usernet-portmap.md` · `usernet-portmap-noproxy.md` — 실제 데몬에서 떠 둔 iptables 규칙(글에 옮긴 규칙 다섯 줄의 출처).
  - `daemon/libnetwork/drivers/bridge/bridge_linux.go` · `port_mapping_linux.go` · `daemon/libnetwork/portmapper/proxy_linux.go` · `cmd/docker-proxy/main_linux.go` — veth 이름 · `EnableProxy` 주석 · hairpin · `br_netfilter` 주석 · `docker-proxy` 를 띄우는 인자.
  - `daemon/libnetwork/resolver.go` · `resolver_unix.go` · `sandbox_dns_unix.go` · `internal/resolvconf/resolvconf.go` · `resolvconf_path.go` 와 테스트 자료 — `127.0.0.11` · `ndots:0` · `respTTL = 600` · 컨테이너 네임스페이스 안의 NAT · 호스트 네임스페이스에서 보내는 질의 · 루프백 서버를 걸러 내기.
  - `docs/reference/dockerd.md` — `--userland-proxy` · `--bridge` · "Configure host gateway IP".

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 손으로 조립한 컨테이너 네트워크. 사용자 네임스페이스 안(`unshare -Urnm`, 루트 권한 없이)에서 네트워크 네임스페이스 셋 · veth · 브리지 · nftables 의 masquerade 와 DNAT 를 만들고 여섯 가지를 봤다: 새 네임스페이스의 처음 상태 / 브리지로 이은 뒤의 주소 · 경로 · ping / 포트 번호와 루프백의 분리 / 전달과 masquerade 의 세 경우 / DNAT 앞뒤의 같은 패킷(tcpdump 두 곳) / 호스트 자신과 같은 브리지의 컨테이너가 게시 포트로 들어올 때(`bridge-nf-call-iptables` 1 과 0). Linux 7.0.0 · Ubuntu 24.04 · iproute2 6.1.0 · nftables 1.0.9 · tcpdump 4.99.4 · curl 8.9.1 · Python 3.12.7. 6회 같은 출력(링크 로컬 IPv6 주소만 달랐고 글에는 IPv4 목록만 실었다).
- 글의 출력 블록은 그 실행의 출력을 절에 맞춰 나눈 것이다. 스크립트가 ping 의 시간 값을 `…` 로 가리고 tcpdump 줄의 시각과 `seq` 뒤를 잘라 낸다. 글의 명령 블록은 스크립트의 줄을 추린 것이다(장치를 올리는 줄 · 테이블과 체인을 만드는 줄은 줄였다고 글에 밝혔다).
- 돌리지 않았다 — Docker 데몬(쓰지 않기로 한 도구). Docker 가 만드는 규칙 · 내장 DNS · 사용자 공간 프록시 · Compose 는 문서와 소스의 인용이고 글에 그렇게 밝혔다.
- 돌리지 않았다 — 사용자 공간 프록시의 흉내. "프록시가 받는다"는 두 길(호스트의 `127.0.0.1` · 같은 브리지의 컨테이너)은 규칙이 빼는 것과 프록시가 듣는 자리에서 읽어 낸 것이라고 글과 정답에 밝혔다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/os/28-containers-namespaces-cgroups/2-summary.md` "관련 주제·근거"의 후속 · 연결에 한 줄 — 네트워크 네임스페이스가 실제 망에 붙는 길은 `[network/56-container-and-cluster-networking](../../network/56-container-and-cluster-networking/2-summary.md)`.
- `cs/network/48-firewalls-and-network-policy/2-summary.md` "관련 주제·근거"의 후속에 한 줄 — 게시한 포트가 INPUT 을 지나치는 까닭과 `DOCKER-USER`.
- `cs/network/11-nat-and-conntrack/2-summary.md` "관련 주제·근거"의 후속 · 연결에 한 줄 — masquerade 와 DNAT 가 컨테이너 네트워크에서 쓰이는 자리.
- `cs/network/06-switching-and-vlan/2-summary.md` 의 "리눅스 호스트 안의 브리지(`docker0` …)" 줄 — 이 글로 가는 링크.
- `cs/network/28-dns-caching-and-ttl/2-summary.md` "관련 주제·근거"에 한 줄 — Docker 내장 DNS(`ndots:0` · TTL 600초).
- `cs/network/50-network-diagnostics/2-summary.md` 의 `nsenter -n` 줄과 `cs/network/07-ip-addressing-cidr/2-summary.md` 의 Docker 대역 장애 — 이 글로 가는 링크.
- `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` 의 선행에 한 줄.
- 뒤 편(58번)이 쓰이면 이 글 "해결하는 문제"와 "관련 주제·근거"의 "58번" 글자를 링크로 바꾼다(그때는 이 글이 기존 글이므로 링크 한 줄로).

### 확인하지 못한 것

- Docker 데몬을 띄우지 않았다. 규칙은 moby 저장소가 떠 둔 문서(`iptablesdoc`)의 것이고, 그 문서 스스로 규칙의 꼴이 릴리스마다 바뀐다고 적는다. nftables 백엔드의 규칙 꼴은 옮기지 않았다.
- 같은 브리지의 컨테이너가 호스트 주소의 게시 포트로 들어올 때 Docker 에서 프록시가 받는다는 것은 규칙에서 읽은 추론이다.
- 실험의 `bridge-nf-call-iptables` 는 이 PC 에 `br_netfilter` 모듈이 이미 올라 있어 처음 값이 1이었다. 모듈이 없는 호스트에서는 처음부터 "0으로 바꾼 뒤"의 결과가 나올 것이다(돌려 보지 않았다).
- `ip_forward` 는 실험에서 0과 1을 직접 써 넣었다. 새 네임스페이스의 처음 값이 어디서 오는지는 다루지 않았다.
- Docker 문서는 main 가지의 오늘 판이다. 특정 릴리스의 문서와 견주지 않았다. 커널 문서도 master 의 오늘 판이다.
- 글에 문서용 예시 대역이 아닌 주소가 둘 있다: Docker 내장 DNS 의 `127.0.0.11`(범위의 사실이라 뺄 수 없다)과 Docker 규칙 속의 `127.0.0.0/8`. Docker 의 기본 주소 풀과 기본 외부 DNS 서버의 주소는 적지 않았다.
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.
- 다른 영역의 작업 트리도 같은 커리큘럼 정본에 줄을 더하면 병합할 때 그 파일에서 겹칠 수 있다(절이 달라 줄은 겹치지 않을 것이다).

### 출처 대조

다른 워커가 출처를 새로 받아(network_namespaces(7) · veth(4) · bridge(8) · curl(1) 종료 코드 · 커널 문서 ip-sysctl · bridge, Docker 문서 일곱 쪽의 main 원문, docker/cli `container_run.md`, moby 태그 `docker-v29.10.2` 의 iptablesdoc 셋 · `bridge_linux.go` · `port_mapping_linux.go` · `proxy_linux.go` · `resolver.go` · `resolver_unix.go` · `sandbox_dns_unix.go` · `resolvconf.go` · `dockerd.md`) 정리 글의 사실 문장 약 70개와 옮긴 규칙 다섯 줄, 정답 · 단계 학습의 대응 문장을 견주었다. 조립 실험 스크립트를 같은 환경(`unshare -Urnm`, 루트 권한 없이)에서 다시 돌려 글의 출력 블록 다섯이 글자까지 같음을 봤고, 네임스페이스를 지우면 호스트 쪽 veth 끝도 없어지는 것을 따로 돌려 확인했다. 고친 것은 6곳이다 — 내장 DNS 가 `ndots:0` 을 늘 넣는다고 한 문장을 "호스트 설정에 올바른 `ndots` 가 없을 때만 더하고 있으면 두고 바꾸지 않는다"로(`TransformForIntNS` 주석), 컨테이너가 끝나면 호스트 쪽 veth 끝도 사라진다는 문장에 출처(man 페이지는 네임스페이스 안의 장치만 말한다) 대신 돌려 본 관찰을 붙임, 적용 3 실험의 차례를 스크립트대로(output 규칙을 더한 뒤 `bridge-nf-call-iptables` 를 0 으로) 바로잡음, default bridge 에서 이름으로 못 찾는다는 근거 절을 "DNS services" 에서 "User-defined networks" 까지로 넓힘, `iptables -I DOCKER-USER -i src_if -o dst_if -j ACCEPT` 의 출처를 "Docker on a router" 에서 "Docker with iptables" 로 바로잡음, iptablesdoc 이 "호스트 자신에서 온 패킷도 FORWARD 를 지난다"고 적은 대목은 호스트가 만든 패킷이 OUTPUT 에서 시작한다는 6절과 어긋나 보여 물리 망에서 온 패킷만 옮김. 남은 약한 곳: 같은 브리지의 컨테이너 · 호스트의 `127.0.0.1` 길을 프록시가 받는다는 것과 내장 DNS 가 호스트 네임스페이스에서 질의한다는 것은 소스 주석의 인용이고 데몬으로 확인하지 않았다. nftables 백엔드에서 "재부팅 뒤 데몬이 뜨지 못한다"는 문서의 옮겨 가기 절 경고다.

## 58-cluster-networking-overlay-pod-service-ingress — 컨테이너와 클러스터 네트워크 (뒤 편 — 클러스터)

### 범위

- 호스트가 여럿일 때 패킷이 가는 길: 쿠버네티스의 네트워크 모델(Pod마다 주소 하나 · NAT 없이 직접) → 노드 안의 조립을 맡는 CNI → 노드 사이의 길 둘(경로만 적기 · VXLAN 오버레이) → Service(ClusterIP · EndpointSlice · kube-proxy 의 DNAT · 연결 단위의 고르기 · 끝점이 없을 때) → Service 의 DNS 와 헤드리스 → 밖에서 들어오기(NodePort · LoadBalancer · `externalTrafficPolicy` 와 클라이언트의 주소) → Ingress 와 Gateway API(컨트롤러가 따로 있어야 한다 · Ingress API 의 동결 · Ingress NGINX 의 은퇴).
- "패킷이 어디로 가나"에 필요한 만큼만 Pod · Service 를 정의했다. 조정 루프 · 스케줄러 · 롤링 교체는 쓰지 않았다(reliability 영역의 오케스트레이션 주제의 몫 — 아직 없어 글자로만 가리켰다).
- 쿠버네티스 v1.38 의 문서와 `v1.38.0` 태그의 소스 기준(받은 날의 가장 새 릴리스 — 2026-12-16).
- 장애 다섯: 끝점이 빈 Service 의 연결 거부 · 다른 노드의 Pod 으로만 안 됨(오버레이 포트 · 2계층 조건 · MTU) · 자기 Service 를 부르는 Pod 의 hairpin · 노드 주소로 찍히는 클라이언트 · 연결 단위 분산의 쏠림.
- 파일: 정리 글(457줄 — 실험 출력 블록 넷이 들어 상한 450을 조금 넘는다) · 질문 10 · 정답 10 · 단계 학습(절 11 · 통합 1) · `metadata.md`.
- 읽는 자리: 56 바로 뒤, 49 앞.
- 영역 목록: 커리큘럼 정본의 7.9 절 56번 줄 아래에 58번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 앞 편과 같게 `필수`로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 네임스페이스 · veth · 브리지 · masquerade · DNAT · hairpin 의 뜻은 `network/56`(앞 편) — 다시 정의하지 않고 가리켰다.
- 캡슐화와 VXLAN 헤더의 50바이트 계산 · 안쪽 MTU · VTEP 의 조각내기 금지는 `network/02` 와 `network/10` 이 다룬다(오버레이의 MTU 장애도 두 글에 있다) — 한 줄로 줄이고 가리켰다. 이 글은 "노드의 경로 표와 바깥 망의 패킷이 어떻게 다른가"만 썼다.
- kube-proxy 의 iptables · nftables 백엔드의 조회 비용 차이와 NetworkPolicy 는 `network/48` — 가리키기만 했다.
- `ndots:5` 와 검색 목록의 조회 증폭은 `network/28` — Pod 의 `resolv.conf` 꼴만 적고 가리켰다.
- readiness 실패와 EndpointSlice · 4계층과 7계층 · `X-Forwarded-For` 는 `network/46`, Pod 이 내려갈 때 끝점에서 빠지는 차례는 `reliability/14`, 사이드카는 `reliability/50`, gRPC 와 연결 단위 분산 · 헤드리스로 클라이언트 쪽 분산은 `api-design/15` — 가리키기만 했다.
- 라우팅 프로토콜로 Pod 대역을 알리는 방식(BGP)은 `network/13` 을 가리키는 한 줄만 두었다.
- `languages/` · `playground/` 에는 이 범위를 다루는 글이 없었다(낱말 검색: VXLAN · kube-proxy · ClusterIP · Ingress · EndpointSlice · CNI · 오버레이 네트워크).

### 연 출처(원문을 받아 대조한 것)

- 쿠버네티스 문서(kubernetes/website 저장소 main 의 원문 — `hugo.toml` 의 `latest = "v1.38"` 로 판을 확인): Services, Load Balancing, and Networking · Cluster Networking · Pods · Network Plugins · Container Runtime Interface · Service · EndpointSlices · Virtual IPs and Service Proxies · Service Internal Traffic Policy · DNS for Services and Pods · Using Source IP · Debug Services · Ingress · Ingress Controllers · Gateway API. <https://kubernetes.io/docs/concepts/services-networking/>
- 쿠버네티스 블로그 "Ingress NGINX Retirement: What You Need to Know"(2025-11-11) 와 같은 주제의 성명 글 · GitHub API 로 본 `kubernetes/ingress-nginx` 저장소의 상태(`archived: true`).
- kubernetes/kubernetes 태그 `v1.38.0` — `pkg/proxy/iptables/proxier.go`(Service 사슬의 `statistic` 무작위 · 끝점 사슬의 DNAT · "Handle traffic that loops back to the originator with SNAT" · "has no endpoints" 의 `REJECT` · 노드를 건널 때의 masquerade 주석) · `pkg/proxy/nftables/proxier.go`(`numgen random mod`) · `pkg/proxy/nftables/README.md`. 릴리스 목록은 GitHub API 로 봤다(v1.38.0 — 2026-12-16).
- CNI 명세(containernetworking/cni 의 `SPEC.md`, main — spec 1.1.0): Overview · Section 2 Execution Protocol.
- RFC 7348(VXLAN) §4 · §4.3 · §5. <https://www.rfc-editor.org/rfc/rfc7348>
- 커널 문서 `Documentation/networking/vxlan.rst`(1대 N · 전달 항목 · 리눅스의 기본 포트).
- flannel `Documentation/backends.md`(master) — `vxlan` 의 옵션과 리눅스 기본 포트 8472 · `host-gw` 의 2계층 조건 · "Security considerations".
- 받았으나 글에 쓰지 않은 것: `build/pause/linux/pause.c`(Pod 의 네임스페이스를 쥐는 컨테이너 이야기는 뒷받침할 문서를 열지 못해 뺐다).

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 손으로 조립한 노드 둘짜리 클러스터. 사용자 네임스페이스 안(`unshare -Urnm`, 루트 권한 없이)에서 네트워크 네임스페이스 여섯(노드 둘 · Pod 셋 · 밖의 클라이언트) · 노드마다 브리지 · 경로와 VXLAN · nftables 로 흉내 낸 가상 주소와 노드 포트를 만들고 여섯 가지를 봤다: 노드 사이에 길이 없을 때 / 경로만 적었을 때의 바깥 망 패킷 / VXLAN 으로 감쌌을 때의 바깥 망 패킷과 MTU / 가상 주소를 끝점 둘로 나누기(새 연결 40번과 연결 하나로 40번) / 자기 자신이 끝점인 가상 주소(hairpin 과 출발지 바꾸기의 네 조합) / 노드 포트와 출발지(목적지만 · 출발지도 · 끝점 있는 노드만).
- 세 번의 완전한 실행이 있다. 무작위로 나뉜 수(15 · 18 · 22)와 "연결 하나"가 간 끝점 말고는 출력이 같았다. 글의 출력 블록 넷은 첫 실행의 출력을 절에 맞춰 나눈 것이고, 블록의 줄이 그 실행의 출력에 글자 그대로 있는지 스크립트로 대조했다. `ip` 의 안내 줄(`info: Using default fan map value (33)`)과 끝의 규칙 목록은 싣지 않았다고 글에 밝혔다.
- 이 실행들은 작업이 끊기기 전에 돌린 것이다. 이어받은 뒤에는 실험 스크립트 · 서버 · 클라이언트 코드를 전부 읽고 세 출력을 서로 견주었으나 **다시 돌리지는 못했다**(이어받은 세션에서는 사용자 네임스페이스를 만드는 것이 막혀 있었다 — `uid_map` 쓰기 거부).
- 돌리지 않았다 — 쿠버네티스 클러스터 · kube-proxy · CNI 플러그인 · Ingress 컨트롤러(Docker 를 쓰지 않는다). 그 동작은 문서와 소스의 인용이고 글에 그렇게 밝혔다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/56-container-and-cluster-networking/2-summary.md` — "해결하는 문제"의 "뒤 편(58번)"과 "관련 주제·근거" 후속 · 연결의 "58번(뒤 편)" 글자를 `[58-cluster-networking-overlay-pod-service-ingress](../58-cluster-networking-overlay-pod-service-ingress/2-summary.md)` 로.
- `cs/network/48-firewalls-and-network-policy/2-summary.md` — "쿠버네티스 kube-proxy 사례" 줄과 7절 NetworkPolicy 에 한 줄(Service 의 가상 주소와 Pod 망의 모델은 이 글).
- `cs/network/28-dns-caching-and-ttl/2-summary.md` — "쿠버네티스 조회 증폭 줄이기" 절에 한 줄(Service 의 이름과 Pod 의 `resolv.conf`).
- `cs/network/02-encapsulation/2-summary.md` 와 `cs/network/10-fragmentation-mtu-pmtud/2-summary.md` — 오버레이의 MTU 장애 절에 한 줄(노드 사이의 길 둘과 실험).
- `cs/network/46-load-balancers-and-proxies/2-summary.md` — "Kubernetes Service(ClusterIP·NodePort)" 줄에 한 줄(끝점이 없을 때의 거절 규칙 · 출발지 주소).
- `cs/reliability/14-graceful-shutdown/2-summary.md` 와 `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` 의 선행에 한 줄씩.
- `cs/api-design/15-rpc-and-grpc/2-summary.md` — "로드 밸런싱 — 연결 단위 vs 요청 단위" 절에 한 줄(연결 단위가 되는 까닭과 실험).
- reliability 영역의 오케스트레이션 주제가 쓰이면 그 글의 선행에 이 글을 더하고, 이 글의 "해결하는 문제" · "관련 주제·근거"의 글자를 링크로 바꾼다.

### 확인하지 못한 것

- 실험을 이어받은 세션에서 다시 돌리지 못했다(위). 실험 라벨의 커널 · iproute2 · nftables · tcpdump 판은 같은 PC 에서 오늘 확인한 값이고, curl 과 Python 의 정확한 판은 앞 실행의 환경을 알 수 없어 `Python 3.12` 까지만 적었다.
- 실험의 hairpin 조합에서 "hairpin 만 켰을 때" 연결이 되지 않는 까닭(자기 주소가 출발지인 패킷을 커널이 어떻게 다루나)은 패킷을 잡아 가르지 않았다. 글에는 관찰(시간 초과)과 "출발지가 자기 주소인 패킷을 받는다"까지만 적었다.
- 실험은 `br_netfilter` 가 올라 있고 `bridge-nf-call-iptables=1` 인 상태에서만 돌렸다.
- kube-proxy 의 규칙은 `iptables` 모드의 소스에서 읽었다. 실제 클러스터에서 떠 본 규칙과 견주지 않았고 `nftables` 모드는 끝점 고르기 한 줄만 봤다.
- 장애 1의 "끝점이 없으면 연결 거부"는 `iptables` 모드 소스의 `REJECT` 에서 읽은 것이다. 다른 서비스 프록시(플러그인이 스스로 구현한 것)의 동작은 보지 않았다.
- 쿠버네티스 문서 · CNI 명세 · flannel 문서 · 커널 문서는 기본 가지의 오늘 판이다. flannel 의 특정 릴리스와 견주지 않았다.
- `externalTrafficPolicy` 의 기본값 `Cluster` 는 Virtual IPs and Service Proxies 의 "Interaction with Traffic Policies" 절("is set to `Cluster` (the default)" — 두 정책을 함께 말한다)에서 확인했다. 처음에 근거로 적었던 Service Internal Traffic Policy 문서의 같은 말은 `internalTrafficPolicy` 이야기다.
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 워커가 출처를 새로 받아(쿠버네티스 문서 열세 쪽의 main 원문 · 기능 게이트 `NetworkIsolatedPods` 쪽 · 블로그 "Ingress NGINX Retirement" · GitHub API 의 저장소 상태와 릴리스 목록, kubernetes 태그 `v1.38.0` 의 소스 전체, CNI 명세와 bridge 플러그인 문서, RFC 7348, 커널 문서 vxlan 과 커널 소스 `vxlan_core.c` · `br_netfilter_hooks.c`, flannel Backends, iptables(8)) 정리 글의 사실 문장 약 90개와 정답 · 단계 학습의 대응 문장을 견주었다. 정리 글에서 고친 것은 10곳이다 — kubelet 의 `hairpin-mode` 를 맞추면 된다는 문장(문서에는 그렇게 적혀 있으나 v1.38.0 소스에서 이 값은 설정의 정의 · 기본값 · 검증에만 나온다)을 브리지 포트의 hairpin 은 네트워크 플러그인이 켠다로(bridge 플러그인의 `hairpinMode`), hairpin 실험의 결과가 `br_netfilter` 가 켜진 상태의 것임을 해석에도 밝힘, 경로만 쓰는 길이면 바깥 망이 늘 Pod 대역을 알아야 하는 것처럼 읽히던 맞바꿈을 "같은 2계층 망이거나 사이의 라우터가 알아야 한다"로(장애 2 의 원인도), 네트워크 모델의 예외(일부러 나눈 망 · 1.38 알파 `podNetwork: Isolated`)를 더함, 옛 컨테이너 시스템의 설명 · 낮은 TTL 의 부하 · 리눅스 노드의 모드 셋 · Service 종류의 쌓임에 문서의 단서를 되살림, ClusterIP 로 부를 때 출발지가 그대로라는 문장에 자기 자신을 고른 때의 예외를 붙임, DNAT 가 첫 패킷에서만 평가된다는 근거를 그 문장이 없는 11번 대신 iptables(8) 로. 정답 두 줄과 단계 학습 두 줄도 같게 맞췄다. 남은 약한 곳: 실험은 이번에도 다시 돌리지 못했다(사용자 네임스페이스의 `uid_map` 쓰기가 거부된다) — 스크립트를 읽고 남아 있는 세 실행의 출력을 서로 견주었으며, 글의 출력 블록이 첫 실행의 출력과 줄마다 같은지까지만 봤다. kubelet 의 `hairpin-mode` 는 소스를 낱말로 찾은 결과이고 실제 클러스터에서 확인하지 않았다.

## 54-ssh-protocol-and-tunnels — SSH 프로토콜과 터널

### 범위

- SSH 의 세 층(전송 · 사용자 인증 · 연결)과 차례 → 전송 층(버전 줄 · 알고리즘 협상 · 교환 해시와 호스트 키의 서명 · 세션 식별자 · 키 다시 교환 · OpenSSH 의 지금 기본값) → 호스트 키와 첫 접속의 신뢰(RFC 의 두 신뢰 모델 · `known_hosts` · `StrictHostKeyChecking` 의 네 값 · 첫 접속을 확인하는 길) → 사용자 인증(서버가 이끈다 · 비밀번호와 공개키 · 서명에 든 세션 식별자 · `authorized_keys` 의 옵션 · 키의 종류) → 에이전트와 에이전트 포워딩 → 채널(종류 · 채널마다의 윈도우) → 포트 포워딩(`-L` · `-R` · `-D`)과 점프 호스트(`ProxyJump`) → 클라이언트 설정과 서버 설정 굳히기.
- 프로토콜은 RFC 4251 ~ 4254, 구현의 기본값은 OpenSSH 10.6(받은 날의 가장 새 릴리스 — 포터블 10.6p2, 2026-11-05)의 매뉴얼과 릴리스 노트 기준. 실험은 이 PC 의 9.6p1.
- 장애 넷: 바뀐 호스트 키의 경고 · 키를 올렸는데 `Permission denied (publickey)` · `Too many authentication failures`(+ 출발지별 벌점) · 점프 호스트에 넘긴 에이전트.
- 파일: 정리 글(482줄 — 실험 출력 블록 다섯과 그림 넷이 들어 상한 450을 넘는다. 장애 둘과 설정 예 하나를 줄이고도 남은 길이다) · 질문 10 · 정답 10 · 단계 학습(절 11 · 통합 1) · `metadata.md`.
- 읽는 자리: 32(mTLS) 뒤, 33(HTTP 의미) 앞.
- 영역 목록: 커리큘럼 정본의 7.9 절 50번 줄 아래(56번 줄 위)에 54번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `권장`으로 적었다(분석의 A 등급을 옮긴 것 — 바꿔도 된다).

### 이미 있어 뺀 것과 가리킨 글

- 서명과 Ed25519 · RSA 는 `security/06`, Diffie-Hellman · 전방 비밀성 · 인증 없는 키 합의의 중간자는 `security/07` — 다시 정의하지 않고 가리켰다. passphrase 의 KDF 는 `security/08`, 해시는 `security/04`.
- 인증서 사슬로 서버를 믿는 쪽은 `network/29` ~ `32` — 견주는 세 문장만 쓰고 가리켰다.
- 길이 접두 프레이밍은 `network/24`, 윈도우 방식의 흐름 제어는 `network/17` · `36`, NAT 의 idle timeout 은 `network/11`, TCP keepalive 와 앱 heartbeat 의 구별은 `network/21`, 방화벽은 `network/48`, 시도 한도는 `security/28`, xz 백도어는 `security/30` — 모두 가리키기만 했다.
- 프로그램에서 SSH 를 쓰는 법(Python paramiko 의 `SSHClient` · `exec_command` · SFTP · 터널)은 `playground/python/python-networking/07-ssh-remote` 에 있다 — 쓰지 않고 가리켰다. 그 글은 라이브러리의 쓰임이고 프로토콜 · 호스트 키의 신뢰 · 서버 설정은 다루지 않는다.
- `languages/` 에는 이 범위를 다루는 글이 없었다(낱말 검색: ssh · known_hosts · ssh-agent · ProxyJump · 포트 포워딩). `cs/` 에서 SSH 가 가장 많이 나오는 곳은 `security/30`(xz 사건)이고 프로토콜의 설명은 없다.
- SFTP · scp 의 프로토콜, X11 포워딩, `tun` 장치로 하는 VPN(`PermitTunnel`), 연결 공유(`ControlMaster`), FIDO 키, 사용자 인증서의 발급 운영은 쓰지 않았다(범위 밖 — VPN 은 55번의 몫).

### 연 출처(원문을 받아 대조한 것)

- RFC 4251 §1 · §4.1 — 세 구성 요소, 호스트 키와 두 신뢰 모델, 첫 접속을 확인하지 않을 때의 약점. <https://www.rfc-editor.org/rfc/rfc4251.html>
- RFC 4253 §4.1 · §4.2 · §6 · §7.1 · §7.2 · §8 · §9 · §10 — 포트 22, 버전 줄, 패킷의 꼴, 알고리즘 고르기, 세션 식별자와 키 유도, 교환 해시와 서명, 키 다시 교환, 서비스 요청. <https://www.rfc-editor.org/rfc/rfc4253.html>
- RFC 4252 §4 · §5 · §5.2 · §7 · §8 — 서버가 이끄는 인증, 서비스 이름, `none`, 공개키 인증의 두 메시지와 서명 데이터, 비밀번호. <https://www.rfc-editor.org/rfc/rfc4252.html>
- RFC 4254 §5.1 · §5.2 · §6.5 · §6.10 · §7.1 · §7.2 — 채널 열기, 윈도우, 셸 · 명령 · 하위 시스템, 종료 코드, `tcpip-forward`, `direct-tcpip` · `forwarded-tcpip`. <https://www.rfc-editor.org/rfc/rfc4254.html>
- RFC 9987(2026-05) §1 · §5.6 · §10 — 에이전트 프로토콜, 서명 요청, 보안 고려. OpenSSH 의 `PROTOCOL.agent` 가 이 RFC 를 가리키는 것을 보고 받았다. <https://www.rfc-editor.org/rfc/rfc9987.html>
- RFC 8332(RSA 의 SHA-2 서명) · RFC 4255(SSHFP) — 이름과 요지만 확인했다.
- openssh-portable 저장소의 태그 `V_10_6_P2`(받은 날의 가장 새 태그) — `ssh.1` · `ssh_config.5` · `sshd_config.5` · `sshd.8` · `ssh-keygen.1` · `ssh-agent.1` · `ssh-add.1` · `ssh-keyscan.1` · `PROTOCOL` · `PROTOCOL.agent` · `version.h`. 매뉴얼은 `man -l` 로 글로 바꿔 읽었다. <https://github.com/openssh/openssh-portable/tree/V_10_6_P2>
- OpenSSH 릴리스 노트(한 쪽에 모인 것) — 10.6 · 10.6p2 · 10.1 · 10.0 · 9.9 · 9.8 · 9.6 · 9.5 · 8.8. <https://www.openssh.com/releasenotes.html>
- Debian 패키지의 `user-group-modes.patch`(salsa 의 master) — 실험에서 775 폴더가 통과한 까닭. <https://salsa.debian.org/ssh-team/openssh/-/blob/master/debian/patches/user-group-modes.patch>
- curl(1) 의 종료 코드 56 — 이 PC 의 curl 8.5.0 매뉴얼.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 루프백의 `sshd` 둘(22022 · 22023)과 `ssh` · `ssh-keygen` · `ssh-keyscan` · `ssh-agent` · `ssh-add` 로 일곱 가지: 처음 보는 호스트 키(`yes` · `accept-new`)와 지문 견주기 / `ssh -v` 의 세 층 / 바뀐 호스트 키 / 키 인증이 거절되는 세 경우(목록에 없는 키 · `StrictModes` · 에이전트의 키 일곱)와 `IdentitiesOnly` / 포트 포워딩(`-L` · `-R` 의 듣는 주소 · `AllowTcpForwarding no`) / 점프 호스트(명령줄 `-i` 만 준 경우와 설정 파일에 적은 경우 · 두 서버의 로그) / `sshd -T` 의 기본값과 비밀번호를 끈 서버. OpenSSH 9.6p1 Ubuntu-3ubuntu13.20 · Ubuntu 24.04 · Linux 7.0.0 · curl 8.5.0 · Python 3.12.3. 5회 돌려 지문과 키 값만 달랐다.
- `sshd` 는 이 PC 에 깔려 있지 않아 배포판 패키지 `openssh-server`(클라이언트와 같은 판)를 `apt-get download` 로 받아 저장소 밖의 임시 자리에 풀고 일반 사용자로 띄웠다(sudo 없이 · 설치하지 않음 · `UsePAM no` · `StrictModes no`, 둘째 경우만 `yes`). 클라이언트는 `-F` 로 실험용 설정만 읽게 해 사용자의 `~/.ssh` 를 건드리지 않았다.
- 글의 출력 블록 다섯은 마지막 실행의 출력을 절에 맞춰 나눈 것이다(스크립트가 사용자 이름 · 실험 폴더 경로 · 출발 포트를 가린다). 바뀐 호스트 키의 경고에서 다섯 줄, `yes` 의 경우, `known_hosts` 의 줄, `sshd -T` 의 목록은 글에 싣지 않았고 그렇게 적었다.
- 돌리지 못했다 — 네트워크 네임스페이스로 "내 PC 에서 닿지 않는 안쪽 망"을 만드는 것(사용자 네임스페이스의 `uid_map` 쓰기가 거부된다). 그래서 포워딩과 점프 호스트는 한 PC 의 루프백에서 "누가 연결을 맺나"만 보였고 글에 그렇게 밝혔다.
- 출처 대조 때 더 돌렸다 — OpenSSH 10.6p2 를 공식 소스 묶음에서 빌드(sudo 없이 · 저장소 밖의 임시 자리 · 설치하지 않음)해 기본 키 교환, 에이전트의 키 수, `PerSourcePenalties`, 에이전트 포워딩, 호스트 인증서를 루프백에서 확인했다.
- 돌리지 않았다 — 10.1 부터의 약한 키 교환 경고(인용), SSHFP, `ServerAliveInterval` 의 끊김.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/32-mtls-and-cert-operations/2-summary.md` "관련 주제·근거"의 후속 · 연결에 한 줄 — 인증 기관 없이 서버와 클라이언트를 인증하는 쪽은 `[54-ssh-protocol-and-tunnels](../54-ssh-protocol-and-tunnels/2-summary.md)`.
- `cs/network/29-tls-handshake/2-summary.md` "관련 주제·근거"의 후속 · 연결에 한 줄 — 같은 키 교환 + 서명의 구조를 쓰는 다른 프로토콜.
- `cs/security/07-key-exchange-forward-secrecy/2-summary.md` 의 "인증이 없는 DH는 중간자에 열려 있다" 절이나 "관련 주제·근거" — SSH 의 교환 해시와 호스트 키 서명이 그 인증의 한 예.
- `cs/security/06-public-key-and-signatures/2-summary.md` "관련 주제·근거"의 후속에 한 줄 — 서명으로 하는 로그인(공개키 인증).
- `cs/security/30-security-incidents/2-summary.md` 의 xz 절 — `sshd` 와 인증 과정의 설명은 이 글.
- `cs/network/50-network-diagnostics/2-summary.md` "관련 주제·근거" — `ssh -v` 로 층을 가르는 법.
- `playground/python/python-networking/07-ssh-remote/2-summary.md` — 호스트 키 정책(`AutoAddPolicy`)과 터널의 원리는 이 글.
- `cs/network/21-tcp-keepalive-and-user-timeout/2-summary.md` 의 앱 heartbeat 절 — `ServerAliveInterval` 이 그 한 예.

### 확인하지 못한 것

- 정리 글이 상한(450줄)을 32줄 넘는다.
- 글의 `(해석)` 표시 여섯 곳(채널마다의 윈도우가 메모리를 지킨다 · 협상 목록을 고치면 교환 해시가 달라진다 · 가짜 서버에 비밀번호가 간다 · 서명이 다른 연결에 맞지 않는다 · 점프 호스트는 암호화된 바이트만 나른다 · PAM 에서 둘을 함께 꺼야 한다)은 출처의 문장을 이은 추론이다.
- "한 연결의 인증 시도가 `MaxAuthTries` 에 이르면 끊는다"에서 서버가 무엇을 한 번의 시도로 세는지(키를 묻는 요청마다인지)는 소스로 확인했다 — 9.6 의 실험에서는 거절된 물음도 실패로 세어졌고, `V_10_6_P2` 의 `auth2-pubkey.c` 는 거절된 물음 여섯 번(`max-pk-ok`)을 따로 센 뒤부터 `MaxAuthTries` 에 넣는다. 10.6p2 를 빌드해 돌린 결과도 같았다(틀린 키 여섯 · 열하나 뒤의 맞는 키는 통과, 열둘은 끊김).
- 10.6 의 매뉴얼은 `MaxStartups` 의 기본값을 `10:30:100` 이라 적고 바로 아래 설명의 괄호에는 60 을 적는다(예시 `10:30:60` 의 수가 남은 것으로 보인다). 글에는 기본값 `10:30:100` 과 "100개에서 전부 거절"로 적었다.
- 매뉴얼의 링크는 man.openbsd.org 로 적었지만 읽은 것은 포터블 저장소의 태그 `V_10_6_P2` 의 파일이다. 두 곳의 글이 같은지는 견주지 않았다.
- Debian 패치는 master 의 오늘 판이다. 이 PC 의 패키지(9.6p1-3ubuntu13.20)에 같은 패치가 들어 있는지는 실험의 결과(775 통과 · 777 거절)로만 봤다.
- 글에 문서용 예시 대역이 아닌 주소는 루프백(`127.0.0.1` · `[::1]`)과 포워딩 인자의 `0.0.0.0` 뿐이다. 호스트 이름은 `example.com` 과 지어낸 `*.internal` 만 썼다.
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 워커가 출처를 새로 받아(RFC 4251 ~ 4255 · 8332 · 9987, openssh-portable 태그 `V_10_6_P2` 의 매뉴얼 일곱과 `auth2.c` · `auth2-pubkey.c` · `version.h`, OpenSSH 릴리스 노트, Debian `user-group-modes.patch`, xz 백도어의 첫 공개 글, 이 PC 의 curl(1)) 정리 글의 사실 문장 약 110개와 정답 · 단계 학습의 대응 문장을 견주었다. 9.6p1 실험 스크립트를 다른 폴더에서 다시 돌려 지문 · 키 값과 싣지 않은 경로 줄 하나만 다름을 봤고, 폴더 권한 700 · 775 통과와 777 거절, SIGHUP 뒤의 열린 세션, 설정 예의 `ssh -G` 결과도 따로 돌려 확인했다. 10.6p2 를 소스에서 빌드해 기본 키 교환(`mlkem768x25519-sha256`), `max-pk-ok`(틀린 키 여섯 · 열하나 뒤의 맞는 키는 통과, 열둘은 끊김), 벌점(실패 네 번 뒤 새 연결 거절), 에이전트 포워딩, 호스트 인증서도 돌려 봤다.

정리 글에서 고친 것은 15가지다 — telnet · rlogin 이 "셋 다 하지 않았다"는 근거 없는 문장을 RFC 4251 §4.1 의 말로, 에이전트 소켓의 권한이 "보호의 전부"라는 문장을 RFC 9987 §10 의 말로, 벌점이 주소 "대역"에 쌓인다는 말을 기본값(주소 하나씩)으로 두 곳, `command=` 이 포워딩은 막지 않는다는 단서, `restrict` 가 끄는 것에 `~/.ssh/rc`, `AllowAgentForwarding no` 에도 같은 한계가 있다는 매뉴얼의 말을 두 곳에, `ProxyJump` 의 "위험 없이"를 에이전트를 넘기는 위험으로 좁힘, `ssh-add` 의 근거, `[?]` 이던 "열린 세션은 이어진다"를 SIGHUP 실험으로, 키 수로 끊기는 장애에 10.6 의 바뀐 셈을 두 곳에 더함, 10.x 의 키 교환을 인용에서 실행 결과로, 문구 표의 첫 줄이 실험에서 본 것이 아님을 밝힘, 채널 윈도우의 까닭에 `(해석)` 표시. 정답은 두 줄(6번 · 8번)을 단정을 줄여 고쳤고 단계 학습은 고칠 것이 없었다. 남은 약한 곳: 정리 글이 상한보다 길다. SSHFP 와 10.1 부터의 경고는 돌리지 않았다. 모든 실험이 한 PC 의 루프백이다.

## 55-vpn-tunnels-and-overlay-networks — VPN · 터널 · 오버레이 네트워크

### 범위

- 터널의 뼈대(가상 인터페이스 · 경로 표의 한 줄 · 헤더 한 겹 · 두 번의 경로 조회 · 안쪽 TTL · 끝점으로 가는 길의 루프), 감싸는 꼴의 견줌(IPIP · GRE · VXLAN · WireGuard — 실리는 자리 · 싣는 것 · 덧붙는 바이트 · 2계층과 3계층 · 왜 UDP 이고 왜 TCP 가 아닌가), "터널은 암호화가 아니다".
- WireGuard: 공개키가 신원 · 허용 대역이 보낼 때의 라우팅 표이자 받을 때의 출발지 검사 · 1왕복 핸드셰이크와 답하지 않는 설계 · 끝점 따라가기와 `PersistentKeepalive` · 덧붙는 60 / 80바이트와 MTU 1420.
- MTU 의 계산(겹마다 뺀다 · 터널 위의 터널), NAT 뒤의 두 피어(동시 전송으로 구멍 뚫기 · STUN · 안 되는 NAT · 중계), 허브-스포크와 메시, 조정 서버(제어)와 데이터의 나눔.
- 적용 셋(어떤 터널을 고르나 — IPsec 은 여기서 몇 줄로 · WireGuard 설정 · 바깥에서 안쪽으로 좁히는 진단), 장애 다섯(조용한 핸드셰이크 실패 · 허용 대역 · NAT 매핑 만료 · 전체 터널의 경로 루프 · 터널 위의 터널의 MTU).
- 파일: 정리 글(397줄) · 질문 10 · 정답 10 · 단계 학습(절 11 · 통합 1) · `metadata.md`.
- 읽는 자리: 13(라우팅 프로토콜) 뒤, 14(UDP) 앞. 영역 목록: 커리큘럼 정본의 7.9 절 54번 줄 아래(56번 줄 위)에 55번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `권장`으로 적었다(분석의 A 등급을 옮긴 것 — 바꿔도 된다).

### 이미 있어 뺀 것과 가리킨 글

- VXLAN 의 헤더 꼴 · 50바이트의 계산 · VTEP 의 조각 금지는 `network/02` 와 `network/10` 이, 리눅스 VXLAN 장치 · 전달 표 · 노드 사이의 실험(장치 MTU 1450 · UDP 4789 로 감싼 패킷)은 `network/58` 이 다룬다 — 견줌표의 한 줄과 두 문장으로 줄이고 가리켰다. "오버레이 네트워크" · "VTEP" 의 정의도 58 의 것을 가리켰다.
- PMTUD 블랙홀 · MSS 클램핑 · 조각이 나쁜 까닭은 `network/10` — 다시 쓰지 않고, 이 글은 "터널 인터페이스의 MTU 가 얼마여야 하나"와 "터널 위의 터널"만 썼다.
- NAT 의 매핑 종류(목적지와 무관한 매핑을 RFC 가 요구하는 까닭) · idle timeout 은 `network/11` — 가리켰다. 이 글은 그 위에서 "양쪽이 NAT 뒤일 때 길을 여는 절차"만 썼다.
- SSH 의 포트 포워딩과 점프 호스트는 `network/54` — "TCP 연결 하나를 싣는 다른 종류의 터널"로만 들고 가리켰다. drop 과 reject 는 `network/48`, AEAD 는 `security/03`, 키 합의와 전방 비밀성은 `security/07`, 트라이는 `data-structure/09` · `20`, 가장 긴 접두사 일치는 `network/08`.
- `languages/` · `playground/` 에는 이 범위의 글이 없었다(낱말 검색: wireguard · ipsec · vpn · gre · ipip · geneve · 터널). `playground/python/python-networking/07-ssh-remote` 의 "터널"은 SSH 포트 포워딩이다.
- 쓰지 않은 것: IPsec 의 자세한 동작(SA · SPD · IKEv2 의 교환 — 고르는 기준의 몇 줄만), OpenVPN · L2TP, Geneve 의 옵션, GRE over UDP, IPv6 터널(6in4 · `sit`), TURN 과 ICE 의 절차, 포트 매핑 프로토콜(UPnP · NAT-PMP), 제로 트러스트 접근 제어, WireGuard 핸드셰이크의 키 유도 단계.

### 연 출처(원문을 받아 대조한 것)

- RFC 2003 §3.1 · §3.2 · §5.1 — 바깥 헤더의 칸(Protocol 4 · TTL · DF 를 옮긴다), 경로 루프, 터널의 MTU 와 "너무 크다"를 돌려주는 일. <https://www.rfc-editor.org/rfc/rfc2003.html>
- RFC 2784 §2 · §2.4 · §6 — GRE 헤더 4바이트, Protocol Type, 보안 고려의 문장. RFC 2890 §2.1 — Key 4옥텟의 쓰임. <https://www.rfc-editor.org/rfc/rfc2784.html>
- RFC 7348 §5 — 헤더 8바이트 · VNI 24비트 · 포트 4789 · 출발 포트를 안쪽 헤더의 해시로. RFC 8926 §3 · §3.3 — Geneve 의 포트 6081 과 길이가 바뀌는 옵션. <https://www.rfc-editor.org/rfc/rfc7348.html>
- IANA 프로토콜 번호 표(CSV) — 4 · 47 · 50. <https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml>
- RFC 4301 §3.2 · §4.1 — ESP 가 주는 것, 전송 모드와 터널 모드, 보안 게이트웨이가 끝이면 터널 모드(예외 둘). RFC 7296 §2 · §2.23 — UDP 500 과 4500. RFC 3948 §1 — ESP 를 UDP 에 넣어 NAT 를 지나는 까닭. <https://www.rfc-editor.org/rfc/rfc4301.html>
- RFC 8489 §1 · §2 — STUN 이 하는 일과 reflexive transport address. RFC 8445 §2.1 — 후보의 세 종류. RFC 4787 은 받아서 REQ-1 의 자리만 확인했고 글에서는 11번 주제를 가리켰다. <https://www.rfc-editor.org/rfc/rfc8489.html>
- WireGuard 프로젝트 문서 다섯 쪽 — 첫 화면(Conceptual Overview · Cryptokey Routing · Built-in Roaming) · Protocol & Cryptography(메시지의 꼴 · 타이머 · DoS Mitigation) · Quick Start(키 만들기 · 살려 두기의 25초) · Known Limitations(TCP Mode · Roaming Mischief · Routing Loops) · Routing & Network Namespaces(끝점으로 가는 경로를 따로 두는 옛 방법). <https://www.wireguard.com/>
- WireGuard 백서(PDF 를 받아 글자로 바꿔 읽음) §1 · §2 · §2.1 · §3 · §4 · §5.3 · §6.5 — 알고리즘을 협상하지 않는다 · 32바이트 공개키 · 끝점 배우기 · 보내고 받는 흐름(`ENOKEY` · ICMP) · 예의 `mtu 1420` · `mac1` 과 조용함. <https://www.wireguard.com/papers/wireguard.pdf>
- 리눅스 커널 태그 `v7.4`(받은 날 GitHub 의 가장 새 태그)의 `drivers/net/wireguard/` — `messages.h`(메시지 구조 · `REKEY_AFTER_TIME` 120 · `REJECT_AFTER_TIME` 180 · 채움 16 · 카운터 창) · `device.c`(`ENOKEY` 와 ICMP · MTU = 1500 − 80) · `allowedips.c`(트라이 · 같은 접두사는 새 피어로 옮김) · `receive.c`(출발지 검사와 수신 오류 카운터) · `send.c`(채움) · `socket.c`(바깥 패킷의 df 인자 0 · 보낸 바이트) · `peer.c`. `net/ipv4/ip_tunnel.c` 의 `ip_tunnel_bind_dev`(MTU 의 식). <https://github.com/torvalds/linux/tree/v7.4/drivers/net/wireguard>
- wireguard-tools v1.0.20210914 — 이 PC 의 wg(8) · wg-quick(8) 매뉴얼과 `wg-quick` 스크립트(`set_mtu_up` · `add_default`), 같은 태그의 `src/show.c`(`latest handshake` 줄은 핸드셰이크가 있을 때만 찍는다) · `src/config.c`. <https://git.zx2c4.com/wireguard-tools/>
- ip-tunnel(8) — 이 PC 의 iproute2 6.1.0 매뉴얼(모드의 목록 · `ttl` · `nopmtudisc`). 글에는 인용하지 않았다.
- Tailscale 의 글 둘(만든 쪽이 쓴 것) — Avery Pennarun "How Tailscale works"(2020-03-20: 허브-스포크와 메시 · 10 × 9 = 90 · 조정 서버 · DERP 가 내용을 못 보는 까닭), David Anderson "How NAT traversal works"(2020-08-21: 상태 방화벽의 규칙 · 동시 전송 · STUN · 쉬운 NAT 와 어려운 NAT · 중계 · 먼저 중계로 시작해 직접 길로 옮기기). <https://tailscale.com/blog/how-nat-traversal-works>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 같은 안쪽 패킷(84바이트 ping)을 IPIP · GRE · GRE + key · VXLAN · WireGuard 꼴로 **손으로 이어 붙여** pcap 파일에 쓰고 `tcpdump` 로 읽음(Python 3.12.3 · cryptography 41.0.7 · tcpdump 4.99.4). 길이 104 · 108 · 112 · 134 · 156 과, 앞의 넷은 안쪽이 읽히고 WireGuard 꼴은 `UDP, length 128` 만 찍히는 것을 봤다. 3회 같은 출력. 커널의 터널 장치가 만든 패킷이 아니라는 것을 글에 적었다. WireGuard 꼴의 본문은 임의의 키로 한 ChaCha20-Poly1305 암호문이다(핸드셰이크를 거친 세션 키가 아니다).
- 돌렸다 — `mac1` 규칙 하나만 옮긴 Python 모형 수신기에 UDP 패킷 넷(닫힌 포트 · 아무 바이트 · 다른 공개키의 MAC · 맞는 MAC). `ECONNREFUSED` / 무응답 / 무응답 / 92바이트. 5회 같은 출력. WireGuard 자체가 아니고, 실제는 MAC 이 맞아도 설정된 피어가 아니면 답하지 않는다는 것을 글에 적었다.
- 돌렸다 — `wg genkey` · `wg pubkey`(키 32바이트 · base64 44글자 · 같은 개인키에서 같은 공개키).
- 돌리지 못했다 — 터널 장치(IPIP · GRE · VXLAN · WireGuard)를 만들어 패킷을 실제로 주고받는 일. 이 세션에서는 사용자 네임스페이스를 만드는 것이 막혀 있었고(`unshare -Urnm` 의 `uid_map` 쓰기 거부) sudo 는 쓰지 않았다. 그래서 인터페이스의 기본 MTU(1480 · 1476 · 1420), `ENOKEY` 와 ping 의 오류 문구, 끝점 갱신, `wg show` 의 출력, 적용 2 · 3 의 명령, 장애 4 의 모습은 소스와 문서에서 옮긴 것이고 글에 그렇게 적었다.
- 돌리지 않았다 — NAT 를 사이에 둔 구멍 뚫기, IPsec, 메시 VPN 제품.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/02-encapsulation/2-summary.md` "터널 — 패킷을 통째로 또 캡슐화" 절의 마지막 줄("IPsec·WireGuard·GRE 같은 다른 터널도 구조는 같다") 뒤나 "관련 주제·근거"의 후속에 한 줄 — 터널의 종류와 WireGuard 는 `[55-vpn-tunnels-and-overlay-networks](../55-vpn-tunnels-and-overlay-networks/2-summary.md)`.
- `cs/network/10-fragmentation-mtu-pmtud/2-summary.md` "관련 주제·근거"의 후속에 한 줄 — 터널마다의 덧붙는 바이트와 터널 위의 터널.
- `cs/network/11-nat-and-conntrack/2-summary.md` "매핑 동작 — RFC가 요구하는 것" 절의 STUN 을 말하는 줄이나 "관련 주제·근거"의 후속 — NAT 뒤의 두 피어가 직접 붙는 절차.
- `cs/network/13-routing-protocols-ospf-bgp/2-summary.md` "관련 주제·근거"의 후속 — 읽는 차례의 다음. `cs/network/14-udp/2-summary.md` 의 선행이나 장애 절("오래 쉬던 UDP 세션(VoIP, VPN, 게임)") — VPN 이 UDP 에 실리는 까닭과 살려 두기.
- `cs/network/58-cluster-networking-overlay-pod-service-ingress/2-summary.md` "3. 노드 사이의 길" 절이나 "관련 주제·근거"의 선행 — 터널 일반과 암호화 없는 오버레이의 한계. `cs/network/54-ssh-protocol-and-tunnels/2-summary.md` "관련 주제·근거"의 후속·연결 — 패킷을 싣는 터널.
- `cs/network/08-routing-and-longest-prefix-match/2-summary.md` · `09-icmp-ping-traceroute` · `07-ip-addressing-cidr` · `26-packet-journey` · `37-http3-quic` · `56-container-and-cluster-networking` 과 `cs/security/09-randomness-and-key-management` 가 VPN · WireGuard · IPsec 을 예로 든다 — 그 자리에 링크를 걸 수 있다(자리마다의 문장은 확인하지 않았다).

### 확인하지 못한 것

- 장치를 만들어야 보이는 것 전부(위 "돌리지 못했다"). 특히 `ping: sendmsg: Required key not available` 이라는 문구는 `ENOKEY` 의 오류 글자(이 PC 의 Python 으로 확인)와 ping 이 오류를 찍는 꼴을 이은 것이고 실제 출력을 본 것이 아니다. IPIP 1480 · GRE 1476 은 `ip_tunnel_bind_dev` 의 식으로 계산한 값이다.
- 장애 4 의 "언더레이에 끝점으로 가는 UDP 가 보이지 않는다"는 경로 조회의 차례에서 끌어낸 해석이다. WireGuard 문서는 경로 루프의 감지에 "몇 가지 문제가 있다"고만 적는다.
- 글의 `해석` 표시 여덟 곳(터널이 `traceroute` 에 한 줄로 보인다 · TCP 위의 TCP 가 나쁜 까닭의 풀이 · 인터페이스 MTU 를 크게 잡으면 바깥이 조각난다 · 조정 서버가 멈춰도 맺은 터널은 간다 · 조정 서버를 믿는다는 전제 · IPsec 은 설정이 맞지 않아 붙지 않는 일이 잦다 · 폐기 목록이 따로 없다 · 장애 4 의 모습)는 출처의 문장이 아니라 출처에서 끌어낸 것이다.
- TCP 위의 TCP 를 다룬 원래의 글(Olaf Titz)은 받지 못했다(주소가 옮겨져 있었다). WireGuard 문서의 한 문장만 근거로 썼다.
- 리눅스에 WireGuard 가 들어온 판 번호는 적지 않았다(저장소의 첫 커밋 날짜 2019-12-08 만 봤다).
- Tailscale 의 두 글은 2020년의 것이다. 제품의 지금 동작과 같은지는 보지 않았고, 글에서는 원리(동시 전송 · STUN · 중계 · 제어와 데이터의 나눔)만 옮겼다. 글의 예시 주소는 문서용 대역이 아니라서 옮기지 않았다.
- 매뉴얼의 링크는 man7.org 로 적었지만 읽은 것은 이 PC 의 wireguard-tools v1.0.20210914 매뉴얼이다. 두 곳의 글이 같은지는 견주지 않았다.
- 글에 문서용 예시 대역이 아닌 주소는 허용 대역의 `0.0.0.0/0` 뿐이다. 키는 모두 자리 표시(`<…의 공개키>`)다.
- `metadata.md` 의 초안 칸과 실험의 날짜는 실제로 쓴 날인 2026-12-24 로 적었다(기록 글의 폴더는 2026-12-23).
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 워커가 출처를 새로 받아(RFC 2003 · 2784 · 2890 · 7348 · 8926 · 4301 · 7296 · 3948 · 8489 · 8445, IANA 프로토콜 번호 표, WireGuard 문서 다섯 쪽과 백서, 커널 `v7.4` 의 `drivers/net/wireguard/` 와 `ip_tunnel.c`, wireguard-tools v1.0.20210914 의 `wg-quick` · `show.c`, wg(8) · wg-quick(8), Tailscale 의 글 둘) 정리 글의 사실 문장 약 120개와 정답 · 단계 학습의 대응 문장을 견주었다. 두 실험(감싼 길이와 `tcpdump` 출력 · 답하지 않는 수신기)은 다른 폴더에서 다시 돌려 같은 출력을 봤다.

정리 글에서 고친 것은 11가지다 — 노트북 설정에 든 `PersistentKeepalive` 를 뺌(먼저 거는 쪽에는 필요 없다는 본문과 어긋났다), "닫힌 포트와 틀린 키는 구별되지 않는다"를 실험대로 "조용히 버린 것과 틀린 키"로, 조용한 포트가 전혀 드러나지 않는다는 단정을 줄임, 120초에 키를 바꾸는 조건(핸드셰이크를 시작했던 쪽이 데이터를 보낼 때), 채움이 MTU 를 넘지 않게 잘린다는 것, 부하가 높을 때의 쿠키 응답이라는 예외, 포트 없는 패킷을 NAT 가 "포트로" 가를 수 없다는 범위, 답이 없는 터널에서도 빈 패킷만큼은 받은 바이트가 는다는 것, 핸드셰이크 실패의 까닭에 시계, `wg-quick` 이 끝점을 모를 때의 MTU, 키 만들기의 `umask 077`. 약어 여섯(ESP · VNI · MAC · STUN · TURN · ICE)은 처음 나오는 자리에서 풀었다. 정답은 세 곳(2번 한 곳 · 7번 두 곳), 단계 학습은 두 곳(7번의 요소와 바꾼 질문)을 같은 뜻으로 맞췄고, 질문 7번에는 MAC 의 풀이만 더했다. 남은 약한 곳: 터널 장치를 만들어 돌린 것이 하나도 없어 `ENOKEY` 의 화면 · 기본 MTU · 장애 넷째의 모습은 소스에서 끌어낸 값이다. 메시와 구멍 뚫기는 2020년의 제품 글 둘에 기댄다.

## 57-ipv6-operations — IPv6 운영

### 범위

- 이웃 탐색(NDP): 다섯 메시지(RS · RA · NS · NA · Redirect)와 IPv4 의 세 프로토콜과의 대응, ICMPv6 에 실린다는 것의 뜻, Hop Limit 255 검사, 요청 노드 멀티캐스트와 `33:33` MAC 으로 하는 주소 풀이.
- 라우터 광고와 주소 자동 설정: RA 의 칸(Router Lifetime · M / O · 접두사의 L / A · 수명 · MTU · RDNSS), SLAAC 의 차례(링크 로컬 → DAD → RS → RA → 글로벌 주소), 인터페이스 ID 를 짓는 세 방식(EUI-64 · RFC 7217 · 임시 주소), 선호 수명과 유효 수명 · 2시간 규칙 · /64 조건, 리눅스의 `accept_ra` · `forwarding` · `addr_gen_mode` · `use_tempaddr`.
- DHCPv6 와 M · O 플래그(무엇이 어디서 오나의 표 · 기본 게이트웨이는 RA 에서만 · DUID · 접두사 위임 · RFC 9915).
- 듀얼 스택: 주소 정렬(RFC 6724 의 정책 표 · ULA · Java 의 기본값), `IPV6_V6ONLY` 와 IPv4-mapped 주소, NAT64 · DNS64 는 한 줄.
- Happy Eyeballs(RFC 8305 의 차례 · 50 ms · 250 ms · 하한 · 구현마다의 기본값 · 고장을 숨기는 대가 · v3 초안의 상태).
- NAT 없는 방화벽: 막아 주던 것은 상태 추적(RFC 4864) · 주소 체계마다 따로인 규칙 · RFC 4890 의 ICMPv6 목록 · 스캔과 /64 · 가짜 RA 와 이웃 캐시 고갈.
- 적용 셋(호스트의 상태 읽기 · 서비스에 IPv6 를 여는 차례 · 주소 체계를 하나씩 강제해 재기), 장애 다섯(AAAA 와 조용히 버려지는 SYN · ICMPv6 차단 · IPv4 만 닫은 방화벽 · 가짜 RA · 허용 목록과 임시 주소 / IPv4-mapped).
- 파일: 정리 글(449줄) · 질문 10 · 정답 10 · 단계 학습(절 11 · 통합 1) · `metadata.md`.
- 읽는 자리: 12(DHCP) 뒤, 13(라우팅 프로토콜) 앞. 영역 목록: 커리큘럼 정본의 56번 줄 아래(58번 줄 위)에 57번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `권장`으로 적었다(분석의 A 등급을 옮긴 것 — 바꿔도 된다).

### 이미 있어 뺀 것과 가리킨 글

- IPv6 주소의 표기 · 종류(링크 로컬 · ULA · 멀티캐스트) · 인터페이스 ID 64비트 · IPv4-mapped 주소의 정의는 `network/07` — 다시 정의하지 않고 가리켰다.
- 이웃 캐시의 상태 기계(REACHABLE · STALE · DELAY · PROBE · FAILED)와 타이머 · 이웃 표 넘침 · ARP Probe 는 `network/05` 가 RFC 4861 §7.3 을 근거로 이미 적었다 — "같은 기계"라고만 쓰고 가리켰다. NUD 는 다시 풀지 않았다.
- ICMPv6 의 타입 목록 · Packet Too Big 과 PMTUD 블랙홀 · IPv6 라우터가 쪼개지 않는다는 것은 `network/09` · `network/10` — 가리켰다. 상태 추적 · drop 과 reject · nftables 의 뼈대는 `network/48`, NAT 와 conntrack 은 `network/11`, SYN 재전송과 accept 큐는 `network/15`, AAAA 레코드는 `network/27`, DHCPv4 와 가짜 DHCP 서버는 `network/12`.
- Happy Eyeballs 는 `network/49` 의 "DNS" 절에 두 줄(RFC 8305 §3 · §5 의 AAAA 먼저 · 250 ms)이 있다 — 겹치는 것은 그 두 사실뿐이라 이 글에서 풀어 썼다.
- `languages/` · `playground/` 에는 이 범위의 글이 없었다(낱말 검색: NDP · 이웃 탐색 · SLAAC · Happy Eyeballs · 듀얼 스택 · ICMPv6 · DHCPv6 · V6ONLY · RFC 4861 / 4862 / 6724 / 8305).
- 쓰지 않은 것: NUD 의 세부, MLD 와 MLD 스누핑, SEND, 확장 헤더와 그 필터링, IPv6 라우팅 프로토콜(OSPFv3 · BGP 의 IPv6), 464XLAT · 옵션 108(RFC 8925) · PREF64, 6to4 · Teredo 같은 전환용 터널, 접두사 계획(/48 · /56), 클라우드 사업자마다의 IPv6 설정, 쿠버네티스의 듀얼 스택, 기본 라우터 우선순위(RFC 4191), RA-Guard 를 피하는 수법(RFC 7113).

### 연 출처(원문을 받아 대조한 것)

- RFC 4861 §3.1 · §4.1 – §4.6 · §5.2 · §6.1.1 · §6.1.2 · §6.2.1 · §6.2.4 · §6.3.7 · §7.2.2 · §10 — IPv4 와의 비교(2^24 · 255 · 링크 로컬), 메시지와 옵션의 칸, 다음 홉 정하기, 검증 규칙, 라우터 변수의 기본값(600초 · 3배 · 30일 · 7일), RS 의 횟수와 간격, NS 의 목적지와 옵션, 상수. <https://www.rfc-editor.org/rfc/rfc4861.html>
- RFC 4862 §2 · §5.1 · §5.3 · §5.4 · §5.4.2 · §5.5.3 — 주소의 상태와 수명의 뜻, `DupAddrDetectTransmits` 1, 링크 로컬 주소, DAD 의 NS(출발지 `::`), 길이의 합 128 · 2시간 규칙. <https://www.rfc-editor.org/rfc/rfc4862.html>
- RFC 4291 §2.5.6 · §2.7.1 · §2.8 — 링크 로컬은 전달하지 않는다, 요청 노드 멀티캐스트 · 모든 노드 · 모든 라우터 주소, 노드가 듣는 주소. RFC 2464 §4 · §7 — EUI-64 로 만든 인터페이스 ID, 멀티캐스트의 `33:33` MAC. RFC 4007 §11 — `%` 표기.
- RFC 7217 초록 · §1, RFC 8064 §3, RFC 8981 초록 · §3.8 — 안정 주소와 임시 주소, 기본 수명 1일 · 2일. RFC 8106 §5.1 · §5.2 — RDNSS 25 · DNSSL 31.
- RFC 9915(2026-01 · STD 102 · RFC 8415 대체) 첫 장 · §6.1 · §6.3 · §7.2 · §11 — 상태 없는 DHCP 의 두 메시지, 접두사 위임, 포트 546 / 547, DUID. RFC 8504 §6.5 · §8.2 — "There is no defined DHCPv6 Gateway option."
- RFC 6724 §2.1 · §3.2 · §6 · §10.3 · §10.3.1 · §10.6 — 정책 표, IPv4 를 IPv4-mapped 로 찾는다, 목적지 정렬 규칙의 이름, IPv6 를 먼저 쓰게 되는 까닭과 "broken IPv6", ULA 의 예. RFC 3493 §5.3 — `IPV6_V6ONLY` 의 기본 꺼짐.
- RFC 8305 §2 · §3 · §4 · §5 · §7.1 · §8 · §9.3 — 차례, 50 ms, 섞기, 250 ms · 100 ms · 10 ms · 2초, IPv4 주소를 글자로 쓴 경우, 고장을 숨긴다. `draft-ietf-happy-happyeyeballs-v3-06` 의 머리와 §1, datatracker API 의 상태 셋(Active · I-D Exists · In WG Last Call — 2026-12-24).
- RFC 4864 §2.2 · §4.2, RFC 6092 §2, RFC 4890 §4.3.1 · §4.4.1, RFC 6105 초록, RFC 6583 초록, RFC 9099 §2.3.2.1, RFC 6146 · 6147 초록, RFC 6052 의 `64:ff9b::/96`(글에는 쓰지 않았다).
- 리눅스 커널 태그 `v7.0` 의 `Documentation/networking/ip-sysctl.rst` — `accept_ra` · `forwarding` · `addr_gen_mode` · `use_tempaddr` · `temp_valid_lft` · `temp_prefered_lft` · `bindv6only` · `dad_transmits` · `disable_ipv6` · `tcp_syn_retries`(131초). 이 PC 의 커널이 7.0.0 이라 그 태그를 받았다.
- ip-address(8)(man7.org) — 주소의 표시. gai.conf(5)(man7.org). nft(8) 과 ip-route(8) 은 이 PC 의 매뉴얼(nftables v1.0.9 · iproute2 6.1.0)을 읽었다.
- curl 태그 `curl-8_5_0` 의 `docs/cmdline-opts/happy-eyeballs-timeout-ms.d` · `resolve.d`. CPython 태그 `v3.12.3` 의 `Doc/library/asyncio-eventloop.rst` · `socket.rst`. Node.js `v18.19.1` 과 `v24.x` 가지의 `doc/api/net.md`. JDK 21 "Networking Properties".
- APNIC 블로그 "Google hits 50% IPv6"(2026-04-28) — 첫 문단만 썼다.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — NS · NA · RS · RA 를 RFC 4861 의 꼴대로 **손으로 이어 붙여**(ICMPv6 체크섬 포함) pcap 파일에 쓰고 `tcpdump -n -t -e -v` 로 읽음(Python 3.12.3 · tcpdump 4.99.4). 요청 노드 멀티캐스트와 `33:33` MAC 의 계산, `hlim 255`, RA 의 칸이 읽히는 것. 3회 같은 출력. 커널이 주고받은 패킷이 아니다. 질문 3 의 RA(O 플래그만 켠 것)도 같은 스크립트로 만들어 `tcpdump` 의 실제 출력을 옮겼다.
- 돌렸다 — `AF_INET6` 소켓을 `::` 에 묶고 `::1` 과 `127.0.0.1` 로 접속, `IPV6_V6ONLY` 를 기본값과 1 로. 5회 같은 출력. `ss -ltn` 이 두 소켓을 `*:포트` 와 `[::]:포트` 로 찍는 것(1회).
- 돌렸다 — `::1` 의 포트를 `listen(0)` 으로 열고 대기열을 채워 SYN 이 답 없이 버려지게 한 뒤, curl 8.5.0(`--resolve` 로 주소 둘을 고정 · 기본값 / 1000 ms / `-6` / 닫힌 포트 / 정상)을 5회, Python `asyncio.open_connection`(`getaddrinfo` 를 바꿔치기 · `happy_eyeballs_delay=0.25` 3회 · 옵션 없이 5초 한도 1회 · 한도 없이 1회 135.95초).
- 돌렸다 — 영역 없는 `fe80::1` 로의 `connect`(`EINVAL`), `nft describe icmpv6 type`(타입 이름), `sysctl` 로 이 PC 의 `bindv6only` · `use_tempaddr` · `tcp_syn_retries` 값.
- 돌리지 못했다 — 실제 링크에서의 NDP · RA · SLAAC · DAD · DHCPv6. 이 세션에서는 사용자 네임스페이스를 만드는 것이 막혀 있었고(`unshare -Urn` 의 `uid_map` 쓰기 거부) sudo 는 쓰지 않았다. `nft -c` 로 규칙의 문법을 확인하는 것도 권한이 없어 실패했다. 그래서 `ip -6` 명령의 출력, `accept_ra` 와 `forwarding` 의 동작, 적용 2 의 nftables 규칙은 표준과 문서에서 옮긴 것이다.
- 돌리지 않았다 — Node.js 와 Java 의 주소 고르기(문서만 봤다), NAT64 · DNS64.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/07-ip-addressing-cidr/2-summary.md` "IPv6 — 128비트, 표기 규칙부터" 절의 끝이나 "관련 주제·근거"의 후속에 한 줄 — 주소가 어떻게 생기고(RA · SLAAC) 운영에서 무엇이 달라지는지는 `[57-ipv6-operations](../57-ipv6-operations/2-summary.md)`.
- `cs/network/05-arp/2-summary.md` "해결하는 문제"의 용어 풀이("IPv6는 같은 일을 NDP(RFC 4861)로 한다") 뒤나 "관련 주제·근거"의 후속 — NDP 의 메시지와 요청 노드 멀티캐스트.
- `cs/network/12-dhcp/2-summary.md` "관련 주제·근거"의 후속 — 읽는 차례의 다음. DHCPv6 가 맡는 범위와 RA 의 M · O 플래그.
- `cs/network/13-routing-protocols-ospf-bgp/2-summary.md` "관련 주제·근거"의 선행 — 읽는 차례의 앞.
- `cs/network/49-what-happens-when-url/2-summary.md` 의 Happy Eyeballs 를 말하는 두 줄(122 – 123째 줄 언저리) 뒤 — 알고리즘의 차례와 실험.
- `cs/network/48-firewalls-and-network-policy/2-summary.md` "3. 호스트 방화벽 기본 뼈대 (nftables)" 절 — IPv6 호스트에서 열어 둘 ICMPv6 의 목록. `cs/network/09-icmp-ping-traceroute/2-summary.md` 의 RFC 4890 을 말하는 줄 · `cs/network/10-fragmentation-mtu-pmtud/2-summary.md` "IPv6 — 라우터는 쪼개지 않는다" 절 · `cs/network/11-nat-and-conntrack/2-summary.md` "관련 주제·근거"의 후속(NAT 가 없을 때 같은 보호를 주는 것) · `cs/network/27-dns-resolution/2-summary.md` 의 AAAA 줄에도 한 줄씩 넣을 만하다.

### 확인하지 못한 것

- **기존 글과 어긋나 보이는 곳 하나**: `network/48` 의 nftables 뼈대는 `table inet` 에 `policy drop` 인데 ICMPv6 를 허용하는 줄이 없다. IPv6 를 쓰는 호스트에 그대로 넣으면 NDP 가 버려진다(RFC 4890 §4.4.1). 이 글은 "48 의 뼈대에 ICMPv6 줄을 더한다"고만 적었고 48 은 고치지 않았다 — 그 글을 확인하는 쪽에서 볼 것.
- 실제 링크에서 봐야 하는 것 전부(위 "돌리지 못했다"). 특히 `ip -6 route` 의 `proto ra` 는 ip-route(8) 의 설명에서, 주소의 표시(`tentative` · `dadfailed` · `temporary`)는 ip-address(8) 에서 옮긴 것이고 실제 출력을 본 것이 아니다.
- 글의 `해석` 표시 다섯 곳(전달을 켠 호스트가 기본 경로를 잃는 까닭 · ULA 와 사설 IPv4 를 함께 달면 IPv4 가 먼저 · 서버의 주소는 AAAA 로 공개돼 있다 · IPv6 클라이언트는 /64 를 한 단위로 본다 · ICMPv6 를 막았을 때 보이는 모습)과 "DAD 때문에 1초쯤"(`DupAddrDetectTransmits` 1 × `RETRANS_TIMER` 1,000 ms 의 계산)은 출처의 문장이 아니라 출처에서 끌어낸 것이다.
- 장애 3 · 4 의 "보이는 형태"와 질문 9 의 `ss` · `iptables -S` · `ip6tables -S` 출력은 상황을 설명하려고 적은 것이고 실제 서버에서 본 것이 아니다(`ss` 의 `*` · `[::]` · `0.0.0.0` 꼴만 이 PC 에서 봤다).
- 차례로 시도하는 클라이언트의 135.95초는 1회 값이다. 커널 문서는 131초라고 적는다. 5초쯤의 차이가 어디서 오는지는 보지 않았다.
- `tcpdump` 가 RA 의 M · O 플래그를 `managed` · `other stateful` 로 찍는다는 것은 플래그 값을 바꿔 만든 pcap 셋으로 확인했다(소스는 읽지 않았다).
- Node.js 의 `autoSelectFamily` 가 v20.0.0 부터 기본 true 라는 것은 `v24.x` 가지의 문서에서 읽었다. 그 문서의 변경 이력은 v18.18.0 도 함께 적는데 `v18.19.1` 의 문서에는 그런 줄이 없어, 글에는 "v20부터"만 적었다.
- Happy Eyeballs v3 초안의 상태는 2026-12-24 의 것이다. RFC 로 나오면 7절의 마지막 줄을 고쳐야 한다.
- 구글의 IPv6 50% 는 APNIC 블로그의 글만 봤고 구글의 통계 쪽은 열지 않았다.
- ip-address(8) · gai.conf(5) 의 링크는 man7.org 로 적었고 그 쪽을 읽었다. nft(8) 은 이 PC 의 v1.0.9 매뉴얼이라 링크를 달지 않았다.
- 글의 주소는 문서용 대역(`2001:db8::/32` · `192.0.2.0/24`)과 루프백 · 링크 로컬 · 멀티캐스트(`ff02::…`) · 정책 표의 접두사뿐이다. MAC 은 문서용 대역 `00:00:5e:00:53:xx` 다.
- `metadata.md` 의 초안 칸과 실험의 날짜는 실제로 쓴 날인 2026-12-24 로 적었다(기록 글의 폴더는 2026-12-23).
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 워커가 출처를 새로 받아(위에 적은 RFC 스물둘과 v3 초안, 커널 `v7.0` 의 `ip-sysctl.rst` · `net/ipv6/addrconf.c` · `route.c`, curl · CPython · Node.js 의 문서, JDK 21, man7.org, APNIC 글. 더 연 것은 RFC 7559 · RFC 10076 · glibc 2.39 와 최신의 `nss/getaddrinfo.c` · Node.js 태그마다의 `node_options.h` · systemd.network(5) · nm-settings-nmcli(5)) 정리 글의 사실 문장 약 140개와 정답 · 단계 학습의 대응 문장을 견주었다. 실험 셋은 다른 폴더에서 다시 돌렸다. pcap 과 소켓은 글과 같은 출력이고, curl 과 `asyncio` 는 같은 모습에 시간만 조금 달랐다(기본값 0.201 ~ 0.204초 · `happy` 0.26 ~ 0.27초 · 끊지 않은 `sequential` 134.25초).

정리 글에서 고친 것은 15가지다 — ULA 와 IPv4 의 차례(RFC 6724 의 표만 적어 "기본 정책으로는 IPv4 가 먼저"라고 했으나, 2026-11 의 RFC 10076 이 그 표를 고쳤고 glibc 는 RFC 3484 의 값을 써서 둘 다 ULA 가 앞선다), 전달을 켜면 커널이 RA 로 배운 기본 경로를 바로 지운다는 것(수명이 끝나서가 아니다), RA 를 관리 데몬이 처리하는 호스트의 `accept_ra`(본문 · 적용 1 · 장애 4), Node.js 의 기다림(v26 은 500 ms)과 나란히 시도하지 않는다는 것, RS 의 횟수(RFC 7559), `::` 에서 온 물음의 답은 모든 노드에게 간다는 것, 링크 로컬 주소가 먼저인 까닭, DAD 앞의 무작위 지연, 2시간 규칙의 남은 경우, "IPv6 가 멀쩡하면 IPv4 는 시도하지 않는다"의 범위, RA 간격을 무작위로 하는 까닭, RDNSS 를 "더했다"는 표현, 출처가 없던 "목적지 캐시는 해시 표"(뺐다), nftables 규칙이 RFC 4890 목록의 일부라는 것, Hop Limit 검사와 출발지 규칙의 절 번호. 정답은 세 곳(1 · 7 · 10번), 질문 7번과 단계 학습 7번의 요소 하나를 같은 뜻으로 맞췄다.

남은 약한 곳: 실제 링크에서 본 것이 하나도 없다. glibc 에서 ULA 가 앞선다는 것과 전달을 켤 때 기본 경로가 지워진다는 것은 소스에서 읽은 것이고 돌려 보지 않았다. 배포판이 RFC 10076 의 표를 언제 받아들이는지는 보지 않았다. 장애 2 ~ 5 의 화면은 상황을 설명하려고 적은 것이다.

## 59-dns-security-and-private-dns — DNS 보안과 사설 DNS

### 범위

- DNSSEC: 데이터 서명과 구간 암호화의 구분, 더한 레코드와 비트, KSK · ZSK, RRSIG 의 유효 기간과 TTL 이 다른 시계라는 것, 신뢰 사슬(DS = 자식 DNSKEY 의 해시)과 신뢰 앵커, 네 상태(Secure · Insecure · Bogus · Indeterminate), 검증의 주체와 AD · CD 비트, 확장 오류 코드, NSEC · NSEC3 와 영역 훑기.
- 암호화된 질의: DoT · DoH · DoQ 의 싣는 길과 포트, 엄격 · 기회적 방식, DDR, 가려지는 구간과 리졸버 건너뛰기, Firefox 의 카나리아 도메인.
- 안팎이 다른 답(split-horizon): 정의(RFC 9499), 만드는 세 방법, 깨지는 네 곳(가려짐 · 캐시 · DNSSEC · 암호화된 DNS), 전용 하위 영역과의 맞바꿈.
- 내부 이름: 가진 도메인의 하위 · `.internal` · `home.arpa` · `.local` · 시험용 이름 · 등록하지 않은 최상위 이름, 검증하는 리졸버와의 충돌과 부정 신뢰 앵커, 리바인딩 방어와의 충돌.
- mDNS: 멀티캐스트 주소와 포트, `.local`, 탐침, TTL, "없다"가 기다림이 되는 까닭, 인증 없음, 리눅스의 두 길(`nss-mdns` · `systemd-resolved`).
- 적용 셋(서명과 검증 확인 · 내부 이름 설계 · 암호화된 DNS 를 켜기 전), 장애 다섯(서명 만료와 DS 불일치 · 브라우저 DoH · 가려진 공개 이름 · `.local` 사내 도메인 · 검증을 켠 뒤 내부 영역 실패).
- 파일: 정리 글(467줄 — 권장 줄 수 450 을 조금 넘는다. 실험 블록 다섯과 근거 목록 때문이고 같은 영역의 54 · 56 · 58 과 비슷하다) · 질문 10 · 정답 10 · 단계 학습(절 14 · 통합 1) · `metadata.md`.
- 읽는 자리: 28(DNS 캐시와 TTL) 뒤, 29(TLS 핸드셰이크) 앞. 영역 목록: 커리큘럼 정본의 58번 줄 아래에 59번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `권장`으로 적었다(분석의 등급 B).

### 이미 있어 뺀 것과 가리킨 글

- 스텁 · 재귀 리졸버 · 권한 서버 · 영역 · 위임 · RCODE 의 정의는 `network/27` — 다시 정의하지 않고 가리켰다.
- "DNSSEC 검증 실패도 SERVFAIL 이 된다"와 `dig +cd` 로 가르는 법은 `network/27`(장애 1) · `network/50`(dig 옵션) · `network/52`(증상 사전 — `dnssec-failed.org` 의 EDE 9 실측)에 이미 있다. 이 글은 그 까닭(사슬 · 상태)을 풀고 진단법은 한 줄로 가리켰다. 같은 시험 영역을 다시 물은 실험은 `delv` 의 세 결과와 나란히 두려고 실었다.
- TTL · 부정 캐시 · 검색 도메인 · ndots · `resolv.conf` 는 `network/28` — 쓰지 않고 가리켰다(작업 목록의 메모대로).
- 컨테이너 DNS(내장 DNS · `resolv.conf` 의 물려받기)는 `network/56`, 클러스터 DNS 는 `network/58` 과 `network/28` 의 ndots 절 — 쓰지 않았다. `cluster.local` 도 다루지 않았다.
- 인증서 사슬과 신뢰 앵커(`network/30`), TLS(`network/29`), 가장 긴 접두사 일치(`network/08`), 주소 중복 검사와 Hop Limit 255(`network/57`)는 견줌으로만 가리켰다.
- `cs/security` · `languages/` · `playground/` · `history/` 에는 이 범위의 글이 없었다(낱말 검색: DNSSEC · DoH · DNS over · split-horizon · mDNS · multicast DNS — 걸린 것은 `security/09` 의 Debian 2008 사건 한 줄과 `math/17` 뿐).
- 쓰지 않은 것: 영역을 서명하는 도구와 키 교체의 단계(Pre-Publish · Double-Signature), CDS · CDNSKEY 자동화, 루트 KSK 교체의 경과, TSIG · 영역 전송의 보호, DANE · TLSA, ECH 와 HTTPS 레코드, Oblivious DoH, DNS 리바인딩 공격의 원리(방어 설정과의 충돌만 한 문단), LLMNR · NetBIOS, DNS-SD 의 레코드 꼴(한 줄만), 캐시 오염 공격(Kaminsky)의 내용.

### 연 출처(원문을 받아 대조한 것)

- RFC 4033 §3 · §3.1 · §4 · §5 · §7 · §8.1 · §8.2 — DNSSEC 이 주는 것과 주지 않는 것, 네 상태, 스텁과 AD · CD, TTL 과 서명 유효 기간. <https://www.rfc-editor.org/rfc/rfc4033.html>
- RFC 4034 §2.1.1 · §3.1 · §3.1.5 · §4 · §5.1.4 · 부록 B — DNSKEY flags, RRSIG 의 칸과 유효 기간, NSEC, DS 다이제스트의 식, 키 태그 계산. RFC 4035 §3.1.3.2 · §3.2.3 · §4.3 · §5.5 — 이름 없음의 NSEC 둘, AD 비트, 네 상태, RCODE 2.
- RFC 9364(BCP 237) 머리, RFC 6781 §3.1 · §4.1.2 — KSK · ZSK 를 나누는 까닭, KSK 교체는 부모와 주고받는다. RFC 5155 §1 · §5, RFC 9276 §3.1 — NSEC3 와 권고 값.
- RFC 9904(2025-11 · RFC 8624 대체) 머리와 초록, IANA "DNS Security Algorithm Numbers" 의 CSV — 8 · 13 · 15 가 서명에 RECOMMENDED, 5 · 7 은 MUST NOT. IANA `root-anchors.xml` — 키 태그 20326 · 38696.
- RFC 8914 §4.7 · §4.8 · §4.10, RFC 7646 §1 · §1.1, RFC 6840 §5.7 · §5.8(글에는 쓰지 않았다).
- RFC 7858 §3.1, RFC 8310 §5, RFC 8484 §4.1 · §5.1 · §5.2, RFC 9250 §4.1 · §4.1.1, RFC 9462 §1 · §4.
- RFC 9499 §2(mDNS · 사설 DNS) · §6(Split DNS · View), RFC 9704 초록 · §7.
- RFC 6762 §3 · §5.4 · §6.1 · §8.1 · §10 · §11 · §18.1 · §21 · §22.1 · 부록 G, RFC 6763 초록. RFC 6761 §6.2, RFC 8375 §1 · §7, IANA "Special-Use Domain Names" CSV.
- ICANN 이사회 2024-07-29 특별 회의의 결의문 — 결의 2024.07.29.06(`.INTERNAL` 을 루트 영역에 위임하지 않도록 영구 예약).
- resolved.conf(5) · systemd-resolved.service(8)(freedesktop.org 의 latest) — `DNSSEC=` · `DNSOverTLS=` 의 값과 기본, `.local` 과 라우팅 도메인. resolvectl(1) 과 delv(1) 은 이 PC 의 매뉴얼(systemd 255 · BIND 9.18.39).
- dnsmasq 매뉴얼(thekelleys.org.uk) — `--server` · `--stop-dns-rebind` · `--rebind-domain-ok` · `--dnssec` · `--trust-anchor`. Unbound `doc/unbound.conf.rst`(master) — `domain-insecure` · `private-address` · `private-domain`. BIND 9 `doc/arm/reference.rst`(main) — `view` · `match-clients`.
- nss-mdns 태그 `v0.15.1` 의 `README.md` · `src/nss.c` · `src/util.c` — `mdns4_minimal`, 두 라벨 제한, SOA 확인, 물러날 때의 반환값.
- AWS Route 53 개발자 안내서 "Considerations when working with a private hosted zone" — Split-view DNS, 사설 영역에 없는 이름은 NXDOMAIN.
- Firefox 저장소(main)의 `toolkit/components/doh/DoHHeuristics.sys.mjs`(`globalCanary`) · `netwerk/docs/dns/dns-over-https-trr.md`. curl 저장소(master)의 `docs/cmdline-opts/doh-url.md`.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — `example.com` 의 DS 와 DNSKEY 를 받아 DNSKEY 마다 SHA-256 다이제스트와 키 태그를 Python 으로 계산해 DS 와 견줌(3회 같은 값). 같은 이름의 `dig +dnssec` 에서 RRSIG 한 줄을 옮겼다.
- 돌렸다 — 검증하는 공용 리졸버에 `dig` · `dig +cd` · `delv` 로 서명된 영역 · 서명 없는 영역 · `dnssec-failed.org` 를 질의(각 2회). 루트 서버에 루트 DNSKEY 의 서명 키 태그, 없는 최상위 이름과 `internal.` 의 NSEC 답, `com` 서버에 없는 이름의 NSEC3 답과 `NSEC3PARAM` 을 물음. NSEC3 해시는 Python 으로 직접 계산해 받은 레코드의 범위에 드는지 봤다.
- 돌렸다 — 같은 리졸버에 평문 · `+tls` · `+https` 로 질의, curl 8.5.0 의 `--doh-url`(각 1회).
- 돌렸다 — dnsmasq 2.91 넷을 루프백의 높은 포트에 띄워 안팎이 다른 답 · 가려지는 이름 · 전용 하위 영역을 견줌(3회 같은 출력).
- 돌렸다 — mDNS 질의 하나와 응답 하나를 바이트 단위로 만들어 pcap 에 쓰고 tcpdump 4.99.4 로 읽음(3회). 실제 링크에는 질의를 뿌리지 않았다.
- 돌렸다 — `getent hosts` 로 없는 `.local` 이름(라벨 둘 · 셋)과 `.example` 이름의 풀이 시간, `resolvectl query` · `resolvectl status`, `nsswitch.conf` 의 `hosts:` 줄.
- 돌리지 못했다 — 영역을 서명하고 키를 가는 일(이 PC 에 서명 도구가 없다), 검증하는 리졸버에 부정 신뢰 앵커를 넣는 일, BIND 의 view, VPN 의 링크별 라우팅 도메인, 브라우저의 DoH 와 카나리아 도메인, 실제 링크에서의 mDNS 탐침과 이름 충돌. 표준과 구현의 문서 · 소스에서 옮겼다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/27-dns-resolution/2-summary.md` 장애 1 "권한 서버 장애 → `SERVFAIL`"의 "DNSSEC 검증 실패도 SERVFAIL이 된다" 줄 뒤나 "관련 주제·근거"의 후속 — 검증이 왜 실패하는지(서명 만료 · DS 불일치)와 신뢰 사슬은 `[59-dns-security-and-private-dns](../59-dns-security-and-private-dns/2-summary.md)`.
- `cs/network/28-dns-caching-and-ttl/2-summary.md` "관련 주제·근거"의 후속 — 읽는 차례의 다음. 답이 위치에 따라 다를 때의 캐시, `.local` 이름의 길.
- `cs/network/29-tls-handshake/2-summary.md` "관련 주제·근거"의 선행 — 읽는 차례의 앞. DoT 와 DoH 가 TLS 위에 얹힌다.
- `cs/network/50-network-diagnostics/2-summary.md` 의 `dig +cd` 를 말하는 줄(72 · 79째 줄 언저리) — `delv`, `dig +tls` · `+https`, DS 와 DNSKEY 를 견주는 차례.
- `cs/network/52-network-symptom-index/2-summary.md` 의 `SERVFAIL` 줄(193째 줄 언저리)의 원인 leaf 칸에 59 를 더한다.
- `cs/network/56-container-and-cluster-networking/2-summary.md` 의 컨테이너 DNS 절 — 조건부 전달과 내부 이름의 선택.
- `cs/network/55-vpn-tunnels-and-overlay-networks/2-summary.md` "관련 주제·근거"의 후속 — VPN 이 넣는 DNS 라우팅 도메인과 split-horizon.

### 확인하지 못한 것

- `getent hosts` 가 없는 `.local` 이름에 5.00초를 기다리는 까닭은 avahi 0.8 소스의 상수(`TIMEOUT_MSEC` 5000)와 값이 같다는 것으로 적었다. 배포판의 패치나 실행 중의 추적으로 확인하지는 않았다.
- 글의 `해석` 표시 여섯 곳(NSEC3 해시의 사전 대입 · DoT 는 전용 포트라 막기 쉽다 · DoH 는 여느 HTTPS 와 구별되지 않는다 · 암호화된 DNS 는 보는 주체를 옮긴다 · DNSSEC 을 켜고 끄는 차례 · 관리되는 기기는 브라우저 정책으로)은 출처의 글자가 아니라 따라 나오는 결과로 적은 것이다.
- 장애 1 · 2 · 3 · 5 의 "보이는 형태"와 질문 5 · 8 · 10 의 출력은 상황을 설명하려고 적은 것이고 실제 장애에서 본 것이 아니다. 질문 10 의 `0.00s` · `5.00s` · `resolvectl` 의 문장은 이 PC 에서 없는 이름으로 본 값을 옮겼다(사내 DNS 가 `.local` 을 갖고 있는 망에서 본 것은 아니다).
- `systemd-resolved` 의 `DNSSEC=` 기본값: 문서는 `allow-downgrade` 라고 적고 이 PC(Ubuntu 24.04)는 `no` 로 떠 있다. 배포판의 빌드 설정은 읽지 않았다.
- Firefox 의 카나리아 도메인은 소스의 함수 하나와 문서 한 편에서 옮겼다. Mozilla 의 사용자 안내 글은 자동 요청이 막혀 열지 못했다. Chrome 등 다른 브라우저의 동작은 쓰지 않았다.
- 루트 영역의 DNSKEY 가 키 태그 38696 으로 서명돼 있다는 것은 2026-12-24(한국 시각)의 질의 한 번으로 본 것이다. 교체의 일정과 경과 문서는 열지 않았다.
- Route 53 · BIND · Unbound · dnsmasq 의 문서는 가지의 최신 판(master · main · latest)을 받았다. 판을 고정하지 않았으므로 뒤에 옵션의 설명이 달라질 수 있다.
- 실험 출력의 주소 칸은 뺐거나 `<주소>` 로 바꿨다(공개 이름의 실제 주소를 글에 적지 않으려고). 글의 주소는 문서용 대역과 mDNS 의 멀티캐스트 주소(`224.0.0.251` · `ff02::fb`)뿐이다. `example.com` · `dnssec-failed.org` · `use-application-dns.net` 은 공개된 서비스 · 시험용 이름이다.
- `metadata.md` 의 초안 칸과 실험의 날짜는 실제로 쓴 날인 2026-12-24(한국 시각)로 적었다(기록 글의 폴더는 2026-12-23).
- 학습 콘텐츠(`4-study.md`)는 검사기만 통과시켰다. 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 워커가 출처를 새로 받아(위에 적은 RFC 와 IANA · ICANN · systemd · dnsmasq · Unbound · BIND · nss-mdns · Route 53 · Firefox · curl 의 문서. 더 연 것은 RFC 4470 · RFC 9463 · RFC 4035 §5.2 · §5.3.3 · RFC 5155 §6 · avahi 0.8 의 `resolve-host-name.c` · systemd 255 의 `resolved-dns-trust-anchor.c` · dnsmasq 2.91 과 2.92 의 매뉴얼) 정리 글의 사실 문장 약 150개와 정답 · 단계 학습의 대응 문장을 견주었다. 실험은 모두 다시 돌렸다. DS 와 키 태그 · dnsmasq 넷 · pcap · 루트와 `com` 의 답 · `getent` 의 시간은 글과 같았고, `example.com` 의 RRSIG 는 그사이 새로 서명돼 시각만 달랐다. EDE 의 덧붙인 문장은 리졸버마다 다르다.

정리 글에서 고친 것은 20가지다 — 받은 `com` 의 NSEC3 는 Opt-Out 이라 "사이가 비었다"의 증거가 아니라는 것, `dig +dnssec DNSKEY` 는 검증하는 리졸버에서 `SERVFAIL` 만 오므로 `+cd` 가 있어야 한다는 것(적용 1 · 장애 1), `delv` 는 CD 비트를 스스로 켜지 않는다는 것, 5초의 출처(`[?]` 를 없앴다), mDNS 의 IP TTL 255 는 옛 질의자와의 호환이고 지금의 규칙은 주소로 가린다는 것, dnsmasq 의 이름만 적은 `--trust-anchor` 는 2.92부터라는 것(2.91 은 거절), `.internal` 을 이미 검증에서 뺀 구현(`systemd-resolved` 의 내장 목록), Firefox 는 방식에 따라 OS 의 길로 되묻는다는 것(6절 · 장애 2), DHCP · RA 도 암호화된 리졸버를 알려 줄 수 있다는 것(RFC 9463), 엄격 방식에 이름이 꼭 필요하다는 말, 기회적 방식이 공격자를 "막지 못한다"는 단정, DS 가 있어도 Insecure 가 되는 예외, Indeterminate 의 두 정의, 캐시 TTL 의 상한(MUST), 한 키로 서명하는 방식, 부모가 "KSK 만" 가리킨다는 단정, NSEC 훑기를 막는 즉석 서명(RFC 4470), Route 53 의 되묻는 설정, cache-flush 의 1초, SNI 로 이름이 보인다는 것. 정답은 일곱 곳(1 · 3 · 5 · 7 · 8 · 9번), 질문은 두 곳(3번의 시각이 UTC 라는 것, 8번의 브라우저 설정), 단계 학습은 세 곳을 같은 뜻으로 맞췄다.

남은 약한 곳: 검증하는 리졸버가 내부 영역을 거절하는 모습(장애 5)은 문서에서 끌어낸 것이고 재현하지 못했다. 오히려 dnsmasq 2.91 은 조건부 전달로 받은 서명 없는 `.internal` · `corp.example.com` 의 답을 그대로 내주었다. 브라우저의 DoH 와 되묻기, 실제 링크의 mDNS 충돌은 돌려 보지 않았다.

## 60-forward-proxy-and-egress-control — 나가는 쪽 프록시와 나가는 연결 통제

### 범위

- 중개자의 구분: 프록시(포워드) · 게이트웨이(리버스) · 터널 · 가로채는 프록시(RFC 9110 §3.7), "투명 프록시"의 두 뜻.
- 평문 HTTP 의 absolute-form 과 `Host` 교체 · `Via`, 이름 풀이가 프록시로 옮겨 가는 것.
- `CONNECT` 터널: authority-form, 2xx 뒤의 터널, 임의의 TCP 라는 점과 포트 제한, 프록시 인증(407), HTTP/2 · HTTP/3 의 스트림 하나, `connect-udp` 와 SOCKS 5 는 한 줄씩.
- 프록시가 보는 깊이: `CONNECT` 의 대상 · SNI · `Host` 세 곳, Squid 의 `splice` · `peek` · `bump`, ECH(RFC 9849).
- 프록시를 쓰게 만드는 두 길: 환경 변수(curl · Go · Python · Node.js · JDK 가 읽는 법의 차이)와 가로채기(`REDIRECT` · `SO_ORIGINAL_DST` · `TPROXY`).
- 허용 목록의 두 겹: 방화벽이 프록시 밖의 길을 막고 프록시가 이름으로 고른다. DNS 에 기댄 IP 규칙(Cilium `toFQDNs`), NetworkPolicy 의 한계, 프록시 자신의 통제, DNS 의 나가는 길.
- 적용 넷(증상 표 · 확인 명령 · 허용 목록으로 바꾸는 차례 · Java 코드), 장애 다섯(`NO_PROXY` 누락 · 변수를 읽지 않는 런타임 · 끊어 읽는 프록시 뒤의 인증서 오류 · 열린 `CONNECT` · 허용한 이름 뒤의 다른 곳).
- 파일: 정리 글(429줄) · 질문 9 · 정답 9 · 단계 학습(절 10 · 통합 1) · `metadata.md`.
- 읽는 자리: 46(로드밸런서와 리버스 프록시) 뒤, 47(CDN) 앞. 영역 목록: 커리큘럼 정본의 59번 줄 아래에 60번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `권장`으로 적었다(분석의 등급 B — 정본의 등급 칸에 쓰이는 값은 필수 · 권장 · 심화 셋이다).

### 이미 있어 뺀 것과 가리킨 글

- 리버스 프록시 · "프록시에는 연결이 둘" · `X-Forwarded-For` 는 `network/46` — 다시 쓰지 않고 가리켰다.
- 기본 거부 · drop 과 reject · NetworkPolicy 의 egress · DNS egress 를 먼저 허용하는 일은 `network/48` — 가리켰다. 이 글은 "프록시만 나가게 한다"는 한 겹으로만 썼다.
- SSRF 의 방어(푼 주소의 검사 · DNS 리바인딩 · 리다이렉트 · 메타데이터 주소)는 `security/22` — 프록시 쪽에서 같은 검사가 필요하다는 것만 적고 가리켰다. `security/22` 는 "전용 egress 프록시가 해석 · 검사 · 연결을 한 번에"를 한 줄로만 적는다.
- 에이전트의 나가는 길을 호스트 허용 목록(프록시 경유)으로 막는 설계는 `ai-engineering/32` 3절 — 가리켰다. 이 글이 그 네트워크 쪽 바탕이다.
- `network/33` 은 `CONNECT` 를 메서드 표의 "터널" 한마디로만 적는다. `network/54` 의 `-D`(SOCKS), `network/11` 의 NAT 와 conntrack, `network/30` 의 신뢰 목록, `network/34` 의 공유 캐시는 가리키기만 했다.
- `languages/` · `playground/` 에는 이 범위의 글이 없었다(낱말 검색: 포워드 프록시 · forward proxy · CONNECT · 투명 프록시 · egress · HTTPS_PROXY · NO_PROXY · squid — `cs/security` 의 egress 몇 줄과 `network/48` 밖에는 걸린 것이 없다).
- 쓰지 않은 것: PAC 파일과 WPAD, 프록시 인증의 방식(Basic · Negotiate), 캐시하는 프록시의 운영, PROXY protocol, HTTP/2 의 확장 CONNECT(RFC 8441)와 MASQUE 의 세부, 서비스 메시의 egress 게이트웨이, 클라우드의 NAT 게이트웨이와 관리형 방화벽 제품.

### 연 출처(원문을 받아 대조한 것)

- RFC 9110 §3.7 · §7.6.3 · §9.3.6 · §11.7.1 · §11.7.2 · §15.5.8 — 중개자의 정의와 가로채는 프록시, `Via`, `CONNECT`(포트 필수 · 2xx 뒤 터널 · 포트 25 의 예와 SHOULD), 프록시 인증. <https://www.rfc-editor.org/rfc/rfc9110.html>
- RFC 9112 §3.2.2 · §3.2.3 — absolute-form(`Host` 를 새로 만든다는 MUST), authority-form. RFC 9113 §8.5, RFC 9114 §4.4 — 스트림 하나의 터널. RFC 9298 초록.
- RFC 3040 §2.1 · §2.5 — interception proxy 라는 말을 들인 까닭. RFC 1928 §1 · §4 — SOCKS 5 요청의 `ATYP`.
- RFC 6066 §3 · §11.1 — `server_name`, 응용 프로토콜의 이름과의 견줌. RFC 9849(2026-03) §1 · §8.1 · §8.2 — 평문 SNI, 기업 환경에서 ECH 를 끄는 것과 TLS 를 가로채는 것.
- curl 저장소(master)의 `docs/cmdline-opts/_ENVIRONMENT.md` · `proxy.md` · `noproxy.md` · `proxytunnel.md`, `docs/libcurl/libcurl-env.md` — `http_proxy` 는 소문자만, `NO_PROXY` 의 맞춤과 CIDR(7.86.0).
- Go 태그 `go1.27.1` 의 `src/net/http/transport.go`(`ProxyFromEnvironment` 의 주석), `golang.org/x/net` 의 `http/httpproxy/proxy.go`(master) — `NoProxy` 의 표기, CGI 환경의 거절.
- CPython 3.12 의 `Doc/library/urllib.request.rst` — `getproxies` 와 `REQUEST_METHOD`. Node.js 의 `doc/api/cli.md`(main 과 태그 `v18.19.1`) — `NODE_USE_ENV_PROXY=1` 은 v24.0.0 · v22.21.0 에 더해졌고 18 의 문서에는 없다. JDK 21 "Networking Properties".
- Squid 저장소(master)의 `src/cf.data.pre` — `acl SSL_ports port 443`, `http_access deny CONNECT !SSL_ports`, `ssl_bump` 의 동작들, `ssl::server_name`, `http_port` 의 `intercept` · `tproxy`(인증이 꺼진다).
- 리눅스 저장소(master)의 `Documentation/networking/tproxy.rst`, `include/uapi/linux/netfilter_ipv4.h`, `net/netfilter/nf_conntrack_proto.c`(`getorigdst`). 이 PC 의 iptables-extensions(8) `REDIRECT` · `owner`, nft(8) `meta skuid` · `redirect`.
- Cilium 저장소(main)의 `Documentation/security/policy/layer3.rst` "DNS based". 쿠버네티스 website 저장소(main)의 `network-policies.md` "What you can't do with network policies".

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — Python 3.12.3 으로 짠 포워드 프록시(허용 목록 · `CONNECT` · 터널 첫 레코드의 SNI 읽기)와 원 서버(HTTP · HTTPS · 배너만 내는 포트)를 루프백에 띄우고 curl 8.5.0 · OpenBSD netcat 으로 요청 일곱 가지를 보냄(3회 같은 출력 — 포트 번호와 서버 쪽 바이트 수만 달랐다). 프록시의 포트 검사를 끈 것과 SNI 를 견주게 한 것은 2회.
- 돌렸다 — 같은 프록시에 curl · Python `urllib.request` · Go 1.27.1 `net/http` · Node.js 18.19.1 `fetch` 로 환경 변수 네 조합(대문자만 · 소문자만 · `NO_PROXY` · CGI 로 보이는 환경)을 줌(3회 같은 출력).
- 돌렸다 — JDK 21.0.5 `HttpClient` 로 환경 변수 · 시스템 속성 · 코드의 세 방식, `https.proxyHost` 가 따로인 것, 거절 두 가지의 꼴(각 1회). curl 종료 코드 60 의 문구(1회).
- 돌리지 못했다 — `REDIRECT` · `TPROXY` 로 가로채는 구성과 `SO_ORIGINAL_DST`, nftables 로 프록시 밖의 길을 막는 규칙(권한이 필요하다. 사용자 네임스페이스로 돌리는 길도 이 PC 에서는 막혀 있었다), Squid 와 `ssl_bump`, TLS 를 끊어 읽는 프록시, ECH, HTTP/2 · HTTP/3 의 `CONNECT`, SOCKS, Cilium 의 `toFQDNs`. 표준과 구현의 문서 · 소스에서 옮겼고 글에 그렇게 적었다.
- 실험의 이름은 예약된 `.example` 이고 프록시 안의 표로 풀었다. 포트 18080 · 18443 은 80 · 443 의 자리다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/46-load-balancers-and-proxies/2-summary.md` "관련 주제·근거"의 후속 — 읽는 차례의 다음. 클라이언트 쪽에 서는 프록시와 `CONNECT` 는 `[60-forward-proxy-and-egress-control](../60-forward-proxy-and-egress-control/2-summary.md)`.
- `cs/network/33-http-semantics/2-summary.md` 메서드 표 아래(82째 줄 언저리의 `CONNECT … 터널`)나 "관련 주제·근거"의 후속 — `CONNECT` 가 여는 터널과 absolute-form.
- `cs/network/47-cdn-and-edge/2-summary.md` "관련 주제·근거"의 선행 — 읽는 차례의 앞.
- `cs/network/48-firewalls-and-network-policy/2-summary.md` 적용 5 "클라우드·쿠버네티스 정책을 바꿀 때"나 "관련 주제·근거" — IP 가 바뀌는 대상을 이름으로 허용하려면 프록시와 두 겹으로.
- `cs/security/22-ssrf/2-summary.md` 3절의 "전용 egress 프록시가 해석·검사·연결을 한 번에" 줄(64째 줄 언저리)과 5절 "egress 방화벽" 줄 — 그 프록시의 동작은 `[network/60](../../network/60-forward-proxy-and-egress-control/2-summary.md)`.
- `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md` 3절의 "나가는 연결 = 허용한 호스트(프록시 경유)" 그림 아래(92째 줄 언저리) — 프록시가 이름을 보는 자리와 한계.
- `cs/network/52-network-symptom-index/2-summary.md` — `CONNECT tunnel failed` · `407` 을 증상 줄로 더할 때 원인 leaf 로 60.

### 확인하지 못한 것

- 가로채는 구성 전부(`REDIRECT` · `TPROXY` · `SO_ORIGINAL_DST`)는 문서와 소스의 글자만 봤다. 적용 3 의 nftables 뼈대는 문법 검사도 하지 못했다(`nft -c` 가 권한을 요구했다) — nft(8) 의 예를 따라 적었다.
- Squid 의 동작은 `cf.data.pre`(master)의 설명만 봤다. 배포판이 싣는 판의 기본 설정이 같은지, `peek` 뒤의 실제 흐름은 돌려 보지 않았다.
- `NO_PROXY` 의 맞춤 규칙은 curl 과 Go 의 문서만 대조했다. Python · Node.js · JDK(`nonProxyHosts`)의 세부(CIDR · 점으로 시작하는 이름 · 포트)는 견주지 않았다. 실험 (다)는 "도메인을 적으면 하위 이름이 맞는다" 하나만 본 것이다.
- Node.js 는 18.19.1 만 돌렸다. `NODE_USE_ENV_PROXY=1` 이 실제로 듣는 판(22.21 · 24)은 문서로만 확인했다.
- 장애 1 의 "프록시가 풀지 못하거나 닿지 못하면 5xx" 는 구현마다 다르므로 코드 번호를 적지 않았다. 실험의 프록시는 그 경우를 다루지 않는다.
- 장애 5(허용한 이름 뒤의 다른 계정)는 4절 실험 (6)의 원리에서 끌어낸 것이다. 특정 클라우드 서비스에서 재현하지 않았다.
- ECH 의 보급 정도(어느 브라우저 · 어느 서비스가 켜 두었나)는 확인하지 않아 글에 적지 않았다.
- 질문 6 의 표는 실험 출력을 본으로 이름과 포트를 바꿔 다시 적은 상황이다(실험 출력 그대로가 아니다).

### 출처 대조

다른 워커가 출처를 새로 받아(위에 적은 RFC 와 curl · Go · CPython · Node.js · JDK · Squid · 리눅스 · Cilium · 쿠버네티스의 문서와 소스, 이 PC 의 매뉴얼. 더 연 것은 RFC 9849 §6.1 · §8.1.2) 정리 글의 사실 문장 약 110개와 정답 · 단계 학습의 대응 문장을 견주었다. 실험은 모두 다시 돌렸다. 요청 일곱과 프록시의 설정을 바꾼 셋(2회), 환경 변수 네 조합과 JDK 의 여섯 경우, curl 종료 코드 60(1회)이 포트 번호와 서버 쪽 바이트 수 말고는 글과 같았다.

정리 글에서 고친 것은 14가지다 — ECH 를 써도 바깥 ClientHello 의 SNI 에 앞단 서비스의 공개 이름이 남는다는 것("IP 만 남는다"는 틀렸다), 가로챈 연결에서 이름이 보이는 곳이 SNI 뿐이라는 말은 TLS 1.3 의 이야기라는 것(1.2 까지는 서버 인증서도 평문), 평문 SNI 를 "가장 민감한 정보"라고 단정한 것(원문은 perhaps), `Proxy-Authorization` 이 "다음 프록시까지만 간다"는 단정(다음 프록시로 넘기는 것이 허용된다), absolute-form 의 예외에 `OPTIONS *` 를 더한 것, 근거 없이 "가장 흔한 구성"이라고 한 말을 지운 것, Squid 가 서버 이름을 셈할 때 뒤의 정보가 앞의 것을 대신한다는 것, Go 는 루프백 주소도 프록시를 쓰지 않는다는 것과 CGI 환경에서 소문자 변수도 거절한다는 것, Node.js 의 `--use-env-proxy`, 실험 출력에서 뺀 줄을 밝힌 것, nftables 뼈대에서 빠지는 것(리졸버 프로세스 · IPv6 이웃 탐색), 다른 글에서 옮긴 인용의 글자 두 곳. 질문은 세 곳(2번 ②가 답을 미리 말하던 것, 9번 ②의 조건과 ECH 의 설명), 정답은 세 곳(6번 · 9번), 단계 학습은 두 곳을 같은 뜻으로 맞췄다.

남은 약한 곳: 가로채기 · TLS 를 끊어 읽는 프록시 · ECH · nftables 규칙은 문서와 소스로만 확인했고 돌려 보지 못했다. nftables 뼈대에서 막히는 것 두 가지는 매뉴얼의 규칙에서 끌어낸 해석이다. 장애 5 는 4절 실험의 원리에서 끌어낸 것이다.

## 61-control-plane-and-data-plane — 제어 평면과 데이터 평면

### 범위

- 두 평면의 정의와 요구의 차이(패킷마다 · 변화마다, ASIC · 범용 CPU), 관리 평면과의 구분(RFC 7426 · RFC 6192).
- RIB 에서 FIB 로: FRR 의 `zebra` 와 netlink, `show ip route` 의 `>` · `*`, 커널 경로의 `proto` 꼬리표(`RTPROT_*`).
- 제어 평면이 멈췄을 때: graceful restart(OSPF 의 조건 둘 · BGP 의 F 비트와 Restart Time), BFD 의 C 비트, 낡은 표의 상한, 정적 안정성(AWS 의 낱말 풀이).
- 느린 길: 라우터 자신에게 온 패킷이 제어 평면으로 올라가는 것, 필터와 속도 제한, 중간 홉의 응답으로 빠른 길을 재지 않는다는 진단 규칙.
- SDN: RFC 7426 의 정의, 남쪽 인터페이스, OpenFlow 의 흐름 표 · table miss · 채우는 두 때 · 만료 · fail secure 와 fail standalone, Open vSwitch 의 `fail_mode` 와 커널 흐름 표, CAP 으로 본 중앙 집중.
- 같은 나눔의 되풀이(라우터 · 리눅스와 FRR · OpenFlow · 쿠버네티스 · 메시 · 클라우드)는 표 하나와 가리킴으로만.
- 적용 넷(증상을 평면으로 가르는 표 · 확인 명령 · 설계 물음 넷 · Java 코드), 장애 다섯(몇 분 뒤 한꺼번에 끊김 · 재시작 중의 낡은 표 · 제어 평면이 굶음 · 컨트롤러와 끊긴 스위치 · 틀린 표).
- 파일: 정리 글(442줄) · 질문 8 · 정답 8 · 단계 학습(절 10 · 통합 1) · `metadata.md`.
- 읽는 자리: 13(라우팅 프로토콜) 뒤. 영역 목록: 커리큘럼 정본의 60번 줄 아래에 61번 줄을 더하고 생성기로 `cs/network/README.md` 를 다시 만들었다. 등급 칸은 `권장`(분석의 등급 B).

### 이미 있어 뺀 것과 가리킨 글

- FIB 와 최장 접두사 매칭 · 블랙홀은 `network/08`, 라우팅 프로토콜 · RIB · BGP 세션과 Graceful Restart 의 수신 쪽 규칙은 `network/13` — 다시 정의하지 않고 가리켰다. 13 은 Graceful Restart 를 한 줄의 예외로만 적어, 이 글은 "왜 가능한가(평면의 나눔)"와 조건 · 상한 쪽을 썼다.
- SDN 과 OpenFlow 의 역사(2008 년 · ONF · NFV · 클라우드 VPC · 서비스 메시로 이어지는 흐름)는 변천사 `history/network/06-현대-네트워킹` 3절이 이미 다룬다 — 역사는 쓰지 않고 글자로 가리켰다(cs 글에서 변천사로 가는 링크의 전례가 없어 링크로 만들지 않았다). 이 글은 표의 꼴과 끊겼을 때의 동작을 표준에서 옮겼다.
- 서비스 메시의 두 평면은 `reliability/50`(낱말 풀이 두 줄), 정적 안정성은 `reliability/51`(한 줄), 쿠버네티스의 컨트롤 플레인과 "멈춰도 돌던 것은 돈다"는 `reliability/54` 5절 · 9절, kube-proxy 는 `network/58` — 표 한 줄씩으로만 적고 가리켰다.
- Facebook 2021 사건의 사슬은 `network/53` · `network/13` — 장애 5 에서 한 문장으로 가리켰다. 중간 홉의 ICMP 응답과 손실의 해석은 `network/50` — 까닭(느린 길) 쪽만 썼다. CAP 은 `distributed/08`.
- `languages/` · `playground/` 에는 이 범위의 글이 없었다(낱말 검색: 제어 평면 · 데이터 평면 · control plane · data plane · 컨트롤 플레인 · SDN · OpenFlow · FIB · RIB).
- 쓰지 않은 것: P4 와 프로그래밍할 수 있는 데이터 평면, eBPF · XDP, NFV, ForCES 의 세부(이름만), 세그먼트 라우팅 · PCE, 컨트롤러 제품(ONOS · OpenDaylight)과 그 합의, 클라우드 VPC 의 내부, 라우터의 이중 제어 모듈과 무중단 업그레이드(ISSU), 빠른 우회(LFA · FRR 의 backup 경로).

### 연 출처(원문을 받아 대조한 것)

- RFC 7426 §2 · §3 · §3.1 · §3.3 · §3.5.1 ~ §3.5.4 — 평면의 정의, SDN 의 정의, 남쪽 인터페이스, 시간 단위와 상태의 지속, CAP. <https://www.rfc-editor.org/rfc/rfc7426.txt>
- RFC 6192 §1 · §3.1 · §4 — 라우터 제어 평면과 전달 평면의 구현 차이, 보호의 뜻, 본보기 정책(ICMP 500 kbps), 명시적 속도 제한기와 감시.
- RFC 3623 §1(조건 둘 · 되돌아감), RFC 4724 §1 · §3 · §4.1 · §4.2(F 비트 · stale · Restart Time · BFD 언급), RFC 5880 §2 · §4.1(C 비트). RFC 3746 §1.2(CE · FE 의 정의 — 글에는 ForCES 의 이름만 썼다). RFC 1812 · RFC 4271 은 앞 주제의 낱말을 확인하는 데만 봤다.
- OpenFlow Switch Specification 1.5.1(ONF PDF 를 글자로 바꿔 봄) §2 · §5.2 · §5.4 · §6.3.5 · §6.5.
- McKeown 외 2008 "OpenFlow: Enabling Innovation in Campus Networks"(2008-03-14 판 PDF — 원 주소가 받아지지 않아 웹 아카이브의 사본을 받았다) 초록 · §2 · §3.
- Google Cloud Networking Incident #19009(사고 보고 전문). AWS Builders' Library "Static stability using Availability Zones"(2019-12-05).
- FRR 저장소(master)의 `doc/user/about.rst` · `doc/user/zebra.rst`. 리눅스 저장소(master)의 `include/uapi/linux/rtnetlink.h` · `Documentation/networking/openvswitch.rst`. Open vSwitch 저장소(main)의 `vswitchd/vswitch.xml` · `utilities/ovs-vsctl.8.in` · `utilities/ovs-ofctl.8.in`. 이 PC 의 rtnetlink(7) · ip-route(8) · ip-monitor(8).

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 이 PC 의 커널 라우팅 표에서 루프백 줄과 `proto` 칸의 수(iproute2 6.1.0, 1회). 주소가 든 줄은 글에 싣지 않았다.
- 돌렸다 — Python 3.12.3 으로 짠 라우터 넷의 모형(제어 평면 = 다익스트라, 데이터 평면 = 표 조회). 제어 평면을 끄고, 링크를 끊고, 다시 켬(3회 같은 출력).
- 돌렸다 — 스위치와 컨트롤러를 두 프로세스로 띄우고 루프백 TCP 로 이은 모형. 컨트롤러를 `SIGKILL` 로 죽이고 만료를 기다린 뒤 다시 띄움. fail secure 5회 · fail standalone 3회 각각 같은 출력. 시간은 8회의 범위.
- 돌렸다 — 마지막 표로 버티는 Java 코드(JDK 21.0.5, 1회). 글의 코드는 로그 호출을 로거로 바꾸고 생성자와 `main` 을 줄인 것이다.
- 돌리지 못했다 — 실제 라우팅 데몬과 커널 FIB(FRR 이 깔려 있지 않고, 경로를 넣는 데 권한이 필요하며, 사용자 네임스페이스로 망 네임스페이스를 만드는 길도 막혀 있었다), graceful restart, BFD, 제어 평면 보호 필터, OpenFlow 스위치와 Open vSwitch. 표준과 구현의 문서 · 소스에서 옮겼고 글에 그렇게 적었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/network/13-routing-protocols-ospf-bgp/2-summary.md` "관련 주제·근거"의 후속 — 읽는 차례의 다음. 표를 만드는 쪽과 조회하는 쪽의 나눔, Graceful Restart 가 가능한 까닭은 `[61-control-plane-and-data-plane](../61-control-plane-and-data-plane/2-summary.md)`. 같은 글의 Graceful Restart 예외 줄(121째 줄 언저리)에도 맞는다.
- `cs/network/08-routing-and-longest-prefix-match/2-summary.md` "관련 주제·근거"의 후속 — FIB 를 누가 채우고 채우는 쪽이 멎으면 어떻게 되나.
- `cs/network/50-network-diagnostics/2-summary.md` 의 "중간 홉만 100%이고 목적지는 0%" 줄(111째 줄 언저리) — 그 까닭(라우터 자신에게 온 패킷의 느린 길).
- `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` 의 데이터 플레인 · 컨트롤 플레인 낱말 풀이(62 ~ 63째 줄) — 낱말의 본래 자리는 `[network/61](../../network/61-control-plane-and-data-plane/2-summary.md)`.
- `cs/reliability/51-cells-stamps-and-blast-radius/2-summary.md` 의 정적 안정성 줄(120째 줄 언저리)과 `cs/reliability/54-container-orchestration-and-reconciliation/2-summary.md` 9절 "컨트롤 플레인이 멈춰도 돌던 것은 돈다" — 같은 성질의 네트워크 쪽 바탕.
- `cs/network/58-cluster-networking-overlay-pod-service-ingress/2-summary.md` "관련 주제·근거" — 전달 규칙을 채우는 쪽과 쓰는 쪽의 나눔.
- `cs/network/52-network-symptom-index/2-summary.md` — "되던 것은 되고 새 연결 · 새 경로만 안 된다"를 증상 줄로 더할 때 원인 leaf 로 61.

### 확인하지 못한 것

- 실험 둘은 모형이다. 커널과 라우팅 데몬, 실제 스위치에서 같은 일이 일어나는지는 문서로만 확인했다. 특히 "데몬이 정리할 틈 없이 죽으면 커널의 경로가 남는다"는 zebra 의 `-r` 옵션 설명과 `rtm_protocol` 의 뜻에서 끌어낸 해석이다.
- 둘째 실험의 시간(표에서 끝난 패킷 약 1 µs, 컨트롤러에 다녀온 패킷 수백 µs)은 Python 과 루프백의 값이다. 실제 장비의 빠른 길과 느린 길의 비율은 재지 않았다.
- 4절의 "중간 홉의 응답이 느린 것은 느린 길이라서"는 RFC 6192 의 구조 설명에서 끌어낸 해석이다. 장비마다 ICMP 응답을 어디서 만드는지는 확인하지 않았다.
- 장애 3 의 사슬(제어 평면 CPU 가 굶음 → keepalive 를 놓침 → 세션이 끊김 → 경로가 거둬짐)은 RFC 6192 §1 과 `network/13` 의 규칙을 이은 해석이다. 특정 사건으로 확인하지 않았다.
- 적용 2 의 `vtysh` · `ovs-vsctl` · `ovs-ofctl` 명령은 돌리지 않았다(문서의 표기만 확인).
- OpenFlow 는 1.5.1 판만 봤다. 그 뒤의 판이나 지금 얼마나 쓰이는지는 확인하지 않아 글에 적지 않았다. Open vSwitch 의 `fail_mode` 기본값은 main 가지의 문서 기준이다.
- K&R 교재의 장 번호(4장 · 5장)는 책을 열지 못해 `[?]` 로 적었다.
- 6절 표의 쿠버네티스 줄 "API 서버의 watch"와 메시 · 클라우드 줄은 `reliability/54` · `reliability/50` · AWS 글의 내용을 한마디로 줄인 것이다. 이 글에서 따로 출처를 열지 않았다.
- 질문 4 의 표와 질문 8 의 시각표는 정리 글의 내용을 본으로 만든 상황이다(8번은 사고 보고의 시각을 그대로 썼다).

### 출처 대조

정리 글의 사실 문장 약 100개를 출처를 새로 받아 맞춰 봤다(RFC 7426 · 6192 · 3623 · 4724 · 5880, OpenFlow 1.5.1 PDF, McKeown 외 2008, Google Cloud 사고 보고, AWS 글, FRR · 리눅스 · Open vSwitch 저장소의 문서와 소스). 실험 넷(커널 표의 `proto`, 라우터 넷의 모형, 스위치와 컨트롤러 두 프로세스, Java 코드)을 다시 돌려 같은 출력을 얻었다. 컨트롤러에 다녀온 시간만 이번 5회에서 559 ~ 624 µs 로 글의 범위(657 ~ 807 µs)보다 조금 짧았고, 글의 값은 처음 잰 8회의 것이라 그대로 두었다.

정리 글에서 고친 것 — traceroute 의 탐침은 라우터 자신에게 온 패킷이 아니라 TTL 이 다해 제어 평면으로 올라간다는 것(RFC 6192 §4)을 더함, 명시적 속도 제한기와 감시의 절 번호(§3.3 이 아니라 §4), BGP 의 Restart Time 은 세션이 다시 맺힐 때까지의 상한이고 낡은 경로 전체의 상한은 따로라는 것, 표준의 fail standalone 은 표에 있던 흐름까지 모든 패킷을 보통의 스위치처럼 처리한다는 것(모형과의 차이도 적음), 흐름 항목의 구성에서 빠진 cookie 와 플래그, Facebook 2021 에서 경로를 거둔 것은 DNS 서버 쪽이라는 것(`network/53` 과 맞춤), 쿠버네티스 줄의 데이터 평면에서 kubelet 을 뺌(요청마다 일하는 쪽이 아니다), "한 자릿수 줄어든다"를 10분의 1쯤으로, 실험 1의 계산은 토폴로지가 바뀔 때가 아니라 제어 평면이 뜰 때 돌았다는 것, "유일한 알고리즘" · "수백 배" · `ip monitor` 설명 · "클라우드 사업자"(출처는 AWS 하나) 같은 넘친 말, 출처가 "대개" · "~할 수 있다"로 적은 것을 단정한 곳, 어느 RFC 의 절인지 헷갈리던 표기. zebra 의 `-K` 옵션을 근거로 더했다. 질문은 두 곳(4번 ②의 탐침, 8번의 기록이 ①의 답을 미리 말하던 줄), 정답은 세 문항(1 · 4 · 6번), 단계 학습은 두 곳을 같은 뜻으로 맞췄다.

남은 약한 곳: 실제 라우팅 데몬 · graceful restart · BFD · Open vSwitch 는 문서로만 확인했다. 데몬이 갑자기 죽었을 때 커널에 경로가 남는다는 것과 장애 3 의 사슬은 해석이다. 교재의 장 번호는 여전히 `[?]` 다.
