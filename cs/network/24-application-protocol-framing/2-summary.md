# network/24-application-protocol-framing — 바이트 스트림에서 메시지를 잘라 내는 법, 프레이밍 — 정리 (힌트)

## 해결하는 문제

[23-socket-api](../23-socket-api/2-summary.md)는 "`send` 한 번이 `recv` 한 번이 되지 않는다"에서 끝났다.\
이 주제는 그다음을 다룬다. 경계가 없는 바이트열에서 **메시지 하나가 어디서 끝나는지**를 누가 어떻게 정하는가.\
여기서 정한 약속 위에 HTTP/1.1의 본문 길이([40](../40-chunked-and-streaming-responses/2-summary.md)), HTTP/2 프레임([36](../36-http2-multiplexing/2-summary.md)), WebSocket 프레임([38](../38-websocket-sse-long-lived/2-summary.md)), gRPC 메시지가 선다.

TCP는 바이트의 순서만 지킨다([16](../16-tcp-reliability-retransmission/2-summary.md)).\
보낸 쪽이 `write`를 몇 번에 나눠 불렀는지는 받는 쪽에 전해지지 않는다.\
그래서 응용 프로토콜이 바이트열 안에 경계를 직접 적어 넣어야 한다.\
그 약속이 **프레이밍**이다.

- *프레이밍(framing)*: 바이트 스트림 안에서 메시지의 시작과 끝을 알 수 있게 적는 규칙이다. 예: "앞 4바이트는 뒤따르는 본문의 길이다".
- *프레임(frame)*: 그 규칙으로 잘라 낸 한 덩어리다. 프로토콜에 따라 프레임 하나가 메시지 하나일 수도 있고, 메시지 하나가 프레임 여러 개일 수도 있다.

쉬운 예: 띄어쓰기도 줄바꿈도 없이 이어 붙인 긴 종이띠에 여러 사람의 쪽지를 적어 보낸다.\
받는 사람은 종이띠를 손에 잡히는 만큼씩 끊어 받는다.\
쪽지가 어디서 끝나는지 알려면 두 가지 가운데 하나가 필요하다.\
쪽지 끝마다 약속한 표시를 넣거나, 쪽지 앞에 "이 쪽지는 37자"라고 적는다.

똑같은 구조다.\
종이띠가 TCP 연결, 손에 잡힌 만큼이 `recv()` 한 번의 결과, 끝 표시가 구분자, 앞에 적은 글자 수가 길이 접두다.

실무 예:
- "부하가 높을 때만 JSON 파싱 오류가 난다", "응답이 한 칸씩 밀려서 온다"는 프레이밍 없이(또는 틀리게) 읽은 코드의 대표 증상이다.
- Kafka 브로커 로그의 `Invalid receive (size = 1195725856 larger than 104857600)`는 길이 자리에 다른 프로토콜의 글자가 들어온 것이다(아래 장애 2).

## 동작·원리

### 1. 받는 쪽이 보는 것 — 경계 없는 바이트열

```text
  보낸 쪽 앱:   write("HELLO")   write("WORLD")          <- 쓰기 경계 2개
                     |               |
                     v               v
  TCP:          H E L L O W O R L D                      <- 순서 있는 바이트열. 경계 없음
                     |
                     v
  받는 쪽 앱:   read -> "HELLOWORLD"                     (붙은 읽기)
        또는    read -> "HEL"   read -> "LOWORLD"        (부분 읽기 + 붙은 읽기)
        또는    read -> "HELLO" read -> "WORLD"          (우연히 맞음)
```

- TCP 명세는 세그먼트 경계와 앱의 읽기·쓰기 버퍼 경계 사이에 **아무 대응도 보장하지 않는다**고 적는다("TCP guarantees no correlation between the boundaries of TCP segments sent and received and the boundaries of the read or write buffers of user application data", RFC 9293 §3.7).
- 리눅스 `recv()`는 보통 요청한 양이 다 올 때까지 기다리지 않고, 지금 있는 만큼을 요청 크기 이하로 돌려준다(recv(2) "normally return any data available, up to the requested amount". 다 모일 때까지 기다리게 하는 `MSG_WAITALL` 플래그는 따로 있다).
- 그래서 받는 쪽이 한 번의 읽기로 얻는 것은 세 가지 가운데 하나다.
  - *부분 읽기(partial read)*: 메시지 하나의 앞부분만 왔다.
  - *붙은 읽기*: 메시지 둘 이상이 한 번에 왔다. 마지막 것은 반쪽일 수 있다.
  - 우연히 메시지 하나가 딱 맞게 왔다.
- 셋째 경우가 로컬·저부하 테스트에서 자주 나온다. 그래서 틀린 코드가 테스트를 통과한다.
- "다 쓸 때까지 쓰기"·"n바이트가 모일 때까지 읽기" 루프는 23번에서 만들었다. 여기서는 그 n을 **어디서 알아내는지**를 다룬다.

### 실험: 쓰기 경계와 읽기 경계는 맞지 않는다

같은 PC의 루프백 TCP 연결에서 Node `net` 소켓으로 세 가지를 보냈다.\
서버는 `'data'` 이벤트마다 받은 바이트 수를 적는다.

```js
await run('A write 2번(연달아)   ', (c) => { c.write('HELLO'); c.write('WORLD'); c.end(); });
await run('B write 2번(50ms 간격)', async (c) => { c.write('HELLO'); await sleep(50); c.write('WORLD'); c.end(); });
await run('C write 1번(300000B)  ', (c) => { c.write(Buffer.alloc(300000, 0x61)); c.end(); });
```

(실험, Node v18.19.1 · Linux 7.0.0 루프백, 2026-12-23 — 10번 돌린 가운데 한 번의 출력)

```text
A write 2번(연달아)   : data 이벤트 1번, 합 10바이트, 크기 [10]
B write 2번(50ms 간격): data 이벤트 2번, 합 10바이트, 크기 [5,5]
C write 1번(300000B)  : data 이벤트 6번, 합 300000바이트, 크기 [65536,65536,64485,65536,29696,9211]
```

- A: 쓰기 2번이 읽기 1번으로 **붙었다**. 10번 모두 같았다.
- B: 간격을 두니 2번으로 왔다. 10번 모두 같았다. 느리게 보내는 테스트가 "경계가 지켜진다"는 착각을 만드는 까닭이다.
- C: 쓰기 1번이 읽기 5\~6번으로 **쪼개졌다**. 10번 가운데 이벤트 수는 5번이 1회, 6번이 9회였고 조각 크기도 실행마다 달랐다.

### 2. 경계를 적는 네 가지 방법

```text
  (가) 고정 길이      [ 16바이트 ][ 16바이트 ][ 16바이트 ]            칸 크기를 미리 약속
  (나) 구분자         P I N G \n  P O N G \n                        끝 표시가 나올 때까지
  (다) 길이 접두      [00 00 00 04] P I N G [00 00 00 04] P O N G   앞에 적힌 수만큼
  (라) 연결 닫기      . . . . . . . . . <FIN>                       연결이 끝날 때까지
```

아래 표는 네 방법을 같은 기준으로 견준다.

| 방법 | 끝을 아는 법 | 본문에 아무 바이트나 실을 수 있나 | 보내기 전에 전체 길이를 알아야 하나 |
|---|---|---|---|
| 고정 길이 | 약속한 바이트 수를 채우면 끝 | 된다 | 길이가 늘 같다 |
| 구분자 | 끝 표시를 찾으면 끝 | 끝 표시와 같은 바이트는 따로 처리해야 한다 | 몰라도 된다 |
| 길이 접두 | 앞에 적힌 수만큼 읽으면 끝 | 된다 | 알아야 한다 |
| 연결 닫기 | 상대가 연결을 닫으면 끝 | 된다 | 몰라도 된다 |

- 고정 길이는 메시지 전체보다 **헤더**에 주로 쓰인다. HTTP/2 프레임은 9옥텟 고정 헤더로 시작하고 그 안에 뒤따르는 페이로드의 길이가 있다(RFC 9113 §4.1).
- 연결 닫기는 한 연결에 메시지를 하나밖에 못 싣는다. 또 정상 종료와 도중 끊김을 구별하지 못한다. RFC 9112 §6.3은 이 까닭으로 서버가 가능하면 길이나 전송 코딩으로 끝을 적으라고 권한다(SHOULD). 연결 종료가 "메시지 완결"을 뜻하지 않는다는 점은 [19](../19-tcp-termination-fin-rst-half-open/2-summary.md)에 있다.
- 실제 프로토콜은 이 방법들을 **섞어** 쓴다. HTTP/1.1 메시지 하나가 그 예다. 시작 줄과 헤더 줄은 CRLF 구분자로, 헤더의 끝은 빈 줄로, 본문은 `Content-Length`(길이)나 chunked(길이 접두의 반복)로 끝을 정한다(RFC 9112 §2.2, §6.3). 본문 쪽 상세는 40번의 몫이다.

### 3. 구분자 — 본문에 끝 표시가 나오면

구분자 방식은 사람이 읽고 손으로 칠 수 있다는 장점이 있다.\
대신 "본문에 끝 표시와 같은 바이트가 들어 있으면 어떻게 하나"를 정해야 한다.\
프로토콜들은 세 가지 길 가운데 하나를 고른다.

- **금지한다** — 본문에 구분자를 넣지 못하게 한다.
  - RESP(Redis의 직렬화 프로토콜)의 단순 문자열(`+OK\r\n`)은 CR이나 LF를 담을 수 없다(Redis 프로토콜 명세 "Simple strings").
  - MCP(Model Context Protocol)의 stdio 전송은 메시지를 줄바꿈으로 나누고, 메시지 안에 줄바꿈을 넣으면 안 된다고 정한다("Messages are delimited by newlines, and MUST NOT contain embedded newlines", MCP 명세 2026-07-28 stdio). JSON 문자열 안의 제어 문자는 이스케이프해야 하므로(RFC 8259 §7) 값 속의 줄바꿈은 `\n` 두 글자로 실린다. 다만 JSON은 토큰 사이의 줄바꿈을 허용하므로(RFC 8259 §2) 보내는 쪽이 한 줄로 직렬화해야 이 약속이 지켜진다.
- **바꿔 적는다** — 본문 속의 끝 표시를 다른 꼴로 고쳐 보내고 받는 쪽이 되돌린다.
  - SMTP는 메일 본문의 끝을 `<CRLF>.<CRLF>`로 표시한다. 본문에 점으로 시작하는 줄이 있으면 보내는 쪽이 점을 하나 더 붙이고, 받는 쪽이 줄 머리의 점 하나를 지운다(RFC 5321 §4.5.2 "Transparency").
  - *투명성(transparency)*: 본문에 어떤 바이트가 들어 있어도 그대로 전달되는 성질이다.
- **그 부분만 길이로 바꾼다** — 임의의 바이트를 싣는 자리는 길이 접두로 적는다.
  - RESP의 벌크 문자열은 `$5\r\nhello\r\n`처럼 길이를 먼저 적는다. 명세는 이 덕분에 바이너리를 그대로 실을 수 있다고 설명한다("RESP is binary-safe and uses prefixed length to transfer bulk data"). RESP 한 가지의 상세는 [systems/resp-protocol](../../systems/resp-protocol/2-summary.md)에 있다.

구분자 방식은 받는 쪽 비용도 다르다.\
끝 표시를 찾으려면 도착한 바이트를 하나씩 봐야 한다.\
끝 표시가 오지 않는 입력에 대비해 **줄 길이 상한**도 따로 둬야 한다. SMTP는 명령 줄을 CRLF 포함 512옥텟, 본문 줄을 1000옥텟으로 정한다(RFC 5321 §4.5.3.1.4, §4.5.3.1.6).

### 4. 길이 접두 — 길이 자리를 어떻게 적나

길이 접두는 받는 쪽이 본문을 들여다보지 않고 끝을 안다.\
대신 "길이를 몇 바이트로, 어떤 순서로, 무엇을 세어 적는가"를 정해야 한다.\
아래 표는 실제 프로토콜이 길이 자리를 적는 방식이다.

| 프로토콜 | 길이 자리 | 근거 |
|---|---|---|
| Kafka | 4바이트 정수(big-endian). 뒤따르는 요청·응답의 바이트 수 | Kafka 4.4 Protocol Guide |
| gRPC | 압축 표시 1바이트 + 길이 4바이트(big-endian) | gRPC over HTTP2 |
| HTTP/2 | 9옥텟 헤더 안의 24비트. 헤더 9옥텟은 세지 않는다 | RFC 9113 §4.1 |
| WebSocket | 7비트. 값이 126이면 뒤 2바이트, 127이면 뒤 8바이트가 길이 | RFC 6455 §5.2 |
| TLS 1.3 레코드 | 2바이트(`uint16 length`) | RFC 8446 §5.1 |
| RESP 벌크 문자열 | `$` + 10진수 글자 + CRLF | Redis 프로토콜 명세 |
| LSP(Language Server Protocol) | `Content-Length: <수>` 헤더 줄 + 빈 줄 | LSP 3.17 Base Protocol |

- **폭** — 폭이 곧 한 프레임의 최대 크기다. 부호 없는 정수로 2바이트면 65,535, 4바이트면 약 4 GiB다(직접 계산). WebSocket처럼 작은 값은 짧게, 큰 값은 길게 적는 가변 폭도 있다. Protobuf의 varint([api-design/08](../../api-design/08-schema-and-serialization/2-summary.md))도 같은 생각이다.
- **바이트 순서** — 여러 바이트 정수는 양쪽이 같은 순서로 읽어야 한다. 표의 이진 프로토콜들은 big-endian(네트워크 바이트 순서)을 쓴다. 순서를 거꾸로 읽으면 길이 4가 67,108,864가 된다(0x00000004 → 0x04000000, 직접 계산). 바이트 순서 자체는 [architecture/06](../../architecture/06-byte-order-and-alignment/2-summary.md)의 몫이다.
- **무엇을 세나** — 길이가 본문만 세는지 헤더까지 세는지가 프로토콜마다 다르다. HTTP/2는 헤더를 빼고 센다. 이 약속이 한쪽에서 어긋나면 프레임마다 헤더 크기만큼 밀린다.
- **글자인가 이진수인가** — RESP와 LSP는 길이를 10진수 글자로 적고 구분자로 끝낸다. 길이 자리 자체를 구분자 방식으로 읽는 셈이다.

길이 접두의 대가는 **보내기 전에 길이를 알아야 한다**는 점이다.\
끝을 모르는 채 만들어 내는 데이터는 조각으로 나누고 조각마다 길이를 적는다.\
WebSocket의 fragmentation이 이 목적이라고 명세가 적는다. 쪼갤 수 없다면 보내는 쪽이 첫 바이트를 보내기 전에 메시지 전체를 버퍼에 담아 길이를 세어야 한다(RFC 6455 §5.4).\
HTTP/1.1 chunked도 같은 구조다(40번).

### 5. TLV — 종류를 함께 적는다

```text
  [ 종류 T ][ 길이 L ][ 값 V : L바이트 ]   [ T ][ L ][ V ]   ...
       |        |
       |        +-- 값을 해석하지 않고도 다음 덩어리의 시작을 안다
       +----------- 값을 어떻게 해석할지 정한다. 모르는 종류면 L만큼 건너뛴다
```

- *TLV(Type-Length-Value)*: 길이 앞에 종류를 하나 더 적는 형식이다. 길이 접두에 "이 덩어리가 무엇인가"를 붙인 것이다.
- 얻는 것은 **모르는 것을 건너뛸 수 있다**는 점이다.
  - HTTP/2 프레임 헤더에는 Type이 있고, 구현은 모르는 종류의 프레임을 무시하고 버려야 한다(RFC 9113 §4.1).
  - Protobuf는 필드마다 번호와 wire type을 적는다. 문서는 이것이 옛 파서가 모르는 새 필드를 건너뛰게 해 준다고 설명한다(protobuf.dev Encoding).
- TLV는 겹쳐 쓸 수 있다. 값 안에 다시 TLV가 든다. 인증서의 DER이 그런 형식이다([30](../30-x509-and-chain-validation/2-summary.md)).
- 메시지 **안**의 TLV와 메시지 **사이**의 프레이밍은 다른 층이다. Protobuf 문서는 wire format이 스스로 끝을 표시하지 않으므로("not self-delimiting") 메시지 여러 개를 한 스트림에 쓰려면 메시지마다 크기를 먼저 적으라고 한다(protobuf.dev Techniques "Streaming Multiple Messages"). gRPC의 5바이트 접두가 그 일을 한다([api-design/15](../../api-design/15-rpc-and-grpc/2-summary.md)).

### 6. 수신 파서 — 누적 버퍼와 상태 기계

읽기 한 번의 결과는 메시지 단위가 아니다.\
그래서 수신 코드는 읽은 조각을 **누적 버퍼**에 붙이고, 버퍼에서 완성된 프레임을 꺼내는 일을 따로 한다.

```text
            조각 도착 -> 누적 버퍼 뒤에 붙인다
                              |
                              v
      +------------- [헤더 대기] <------------------------------+
      |  버퍼 < 헤더 크기         버퍼 >= 헤더 크기               |
      |  : 다음 조각을 기다린다    : 길이 n을 읽는다              |
      |                          n이 상한을 넘으면 -> 연결 종료   |
      |                               |                         |
      |                               v                         |
      |                         [본문 대기]                      |
      |                    버퍼 < 헤더 + n      버퍼 >= 헤더 + n  |
      |                    : 다음 조각을         : 프레임 하나를  |
      +<-------------------  기다린다              꺼내 넘긴다 ---+
                                              (버퍼에 남은 것으로 다시 돈다)
```

파서가 지킬 것은 세 가지다.

1. **모자라면 건드리지 않고 기다린다.** 헤더나 본문이 덜 왔으면 버퍼를 그대로 두고 돌아간다. 덜 온 헤더를 먼저 소비해 버리면 다음 조각이 왔을 때 프레임의 머리가 없다. Netty의 `ByteToMessageDecoder` 문서도 같은 것을 요구한다. 프레임이 완성될 만큼 바이트가 없으면 읽기 위치를 바꾸지 말고 돌아가라고 적는다.
2. **완성된 것이 없을 때까지 돈다.** 조각 하나에 프레임이 여러 개 들어 있을 수 있다. 하나만 꺼내고 돌아가면 나머지는 다음 조각이 올 때까지 버퍼에 남아 처리되지 않는다. 그 메시지의 처리가 그만큼 늦어진다.
3. **남은 반쪽을 버리지 않는다.** 마지막 프레임이 반만 왔으면 다음 조각과 이어 붙여야 한다. 버리면 다음 조각의 중간부터 길이를 읽게 되어 그 뒤가 전부 어긋난다. 버퍼는 연결마다 하나씩 둔다.

구분자 방식의 파서도 같은 틀이다. "헤더 대기 → 본문 대기"가 "구분자를 찾을 때까지 대기" 한 상태로 줄어들 뿐이다.

### 7. 최대 길이 — 길이는 상대의 주장이다

길이 자리에 적힌 값은 상대가 **보내겠다고 말한** 양이다.\
받는 쪽이 그 말만 믿고 버퍼를 잡으면, 4바이트짜리 헤더 하나가 기가바이트 단위의 메모리를 요구한다.\
WebSocket 명세는 이 공격을 직접 적는다. 악의적인 상대가 2^60 크기의 프레임 하나를 보내거나 작은 조각을 길게 이어 보내 메모리를 고갈시킬 수 있으므로, 구현은 프레임 크기와 조립한 메시지 크기에 상한을 두라고 한다(RFC 6455 §10.4, SHOULD).

아래 표는 프로토콜과 구현이 실제로 두는 상한이다.

| 대상 | 상한 | 근거 |
|---|---|---|
| HTTP/2 프레임 페이로드 | 처음 값 2^14(16,384)옥텟. 받는 쪽이 `SETTINGS_MAX_FRAME_SIZE`로 2^24-1까지 올릴 수 있다 | RFC 9113 §4.2 |
| TLS 1.3 평문 레코드(`TLSPlaintext`)의 fragment | 2^14바이트 | RFC 8446 §5.1 |
| Kafka 요청 | `socket.request.max.bytes` 기본 104857600(100 MiB) | Kafka 4.4 Broker Configs |
| Redis 벌크 문자열 | `proto-max-bulk-len` 기본 512mb | redis.conf |
| gRPC 수신 메시지(C 코어) | `grpc.max_receive_message_length` 기본 4MB | `channel_arg_names.h` |

넘었을 때의 반응도 명세가 정한다. HTTP/2는 `FRAME_SIZE_ERROR`를 보내고, TLS는 `record_overflow` 경보로 연결을 끝낸다. Kafka는 `Invalid receive (size = … larger than …)` 예외를 낸다(`NetworkReceive.java`).

- **검사하는 자리** — 길이를 읽은 직후, 본문을 기다리거나 버퍼를 잡기 **전**이다. 부호 있는 정수로 읽어 음수가 된 값도 여기서 거른다.
- **넘었을 때** — 길이 접두 방식에서는 그 프레임을 건너뛰려 해도 적힌 길이만큼을 읽어 버려야 한다. 길이 자체를 믿을 수 없으면(다른 프로토콜의 바이트였다면) 다음 프레임의 시작을 찾을 방법이 없다. 그래서 대개 연결을 닫는다. TLS 명세가 그렇게 정한다. Netty의 `LengthFieldBasedFrameDecoder`는 넘친 프레임의 바이트를 버리면서 `TooLongFrameException`을 낸다. 예외를 길이를 본 즉시 낼지 프레임을 다 버린 뒤 낼지는 `failFast`가 정한다(Netty 4.1 소스의 생성자 주석).
- **크기만이 아니다** — 길이는 맞게 적고 본문을 아주 천천히 보내도 버퍼와 연결을 계속 차지한다. 프레임 하나를 다 받는 데 걸리는 시간에도 상한을 둔다. RFC 9112 §7.1.1은 청크 확장의 길이를 제한하라고 하면서, 메시지의 다른 부분에 길이 제한과 타임아웃을 적용하는 것과 같은 방식이라고 적는다. 느린 요청 공격은 [security/28](../../security/28-dos-and-abuse/2-summary.md)의 몫이다.
- **누적 버퍼 전체에도** — Redis는 클라이언트별 질의 버퍼를 기본 1gb로 제한한다. 설정 주석은 클라이언트 버그 같은 까닭으로 프로토콜이 어긋났을 때 버퍼가 끝없이 커지는 것을 막기 위해서라고 적는다(redis.conf `client-query-buffer-limit`).

### 8. 프레이밍은 층마다 따로 있다

```text
  gRPC 메시지        [플래그 1][길이 4][ protobuf 본문 .................. ]
  HTTP/2 DATA 프레임 [9옥텟 헤더][ 페이로드 ...... ][9옥텟 헤더][ 페이로드 ...... ]
  TLS 레코드         [헤더][ 평문 2^14바이트 이하 ][헤더][ ............ ][헤더][ ..... ]
  TCP                바이트 스트림 (세그먼트 경계는 위 어느 것과도 무관)
```

- 층마다 자기 프레이밍이 있고, 한 층의 경계는 위층의 경계와 맞지 않는다. gRPC 명세는 DATA 프레임의 경계가 메시지 경계와 관계가 없으니 구현이 둘이 맞는다고 가정하지 말라고 적는다(gRPC over HTTP2 "Data Frames").
- 그래서 **층마다 누적 버퍼가 따로** 필요하다. HTTP/2 프레임을 다 모았다고 gRPC 메시지가 다 온 것이 아니다.
- WebSocket도 같다. 프레임을 다 받았어도 메시지는 조각(fragment) 여러 개에 걸쳐 있을 수 있다(RFC 6455 §5.4).

## 쓰이는 자료구조·알고리즘

- **누적 버퍼** — 읽은 조각을 뒤에 붙이고 앞에서 프레임을 떼어 낸다. 떼어 낸 뒤 남은 반쪽을 앞으로 당기는 복사가 든다. Beej는 이 복사를 피하는 방법으로 원형 버퍼를 든다(Beej §7.6). 구조는 [data-structure/25-ring-buffer](../../data-structure/25-ring-buffer/2-summary.md) 참고.
- **상태 기계** — "헤더 대기 / 본문 대기"처럼 지금 무엇을 기다리는지를 상태로 든다. 조각이 어디서 끊겨도 같은 결과를 내려면 상태와 버퍼가 호출 사이에 남아 있어야 한다. WebSocket 프레임 파서(38번)와 chunked 파서(40번)도 같은 꼴이다.
- **고정 폭 정수의 바이트 순서** — 길이 4바이트를 big-endian으로 읽는다. Java의 `DataInput.readInt()`는 첫 바이트를 가장 높은 자리에 놓는 식을 문서에 적어 두었고, `ByteBuffer`의 처음 순서도 `BIG_ENDIAN`이다(Java 21 API).
- **가변 길이 정수** — 작은 길이를 짧게 적는다. WebSocket의 7비트 / 7+16비트 / 7+64비트, Protobuf의 varint.
- **선형 탐색** — 구분자 방식은 버퍼에서 구분자를 찾는다. 조각이 올 때마다 버퍼 처음부터 다시 찾으면 같은 바이트를 여러 번 본다. 어디까지 봤는지를 기억해 두면 한 번씩만 본다.

## 적용 — 풀어나가는 법

### 1. 어떤 프레이밍을 쓸지 고른다

```text
  본문이 임의의 바이트(이진·사용자 입력)인가?
     예  -> 길이 접두. 종류가 여럿이거나 늘어날 예정이면 TLV(종류 + 길이)
     아니오 -> 사람이 읽고 칠 일이 많은가?
                예 -> 구분자(줄 단위). 본문에 구분자가 못 들어가게 하는 규칙을 함께 정한다
                아니오 -> 길이 접두
  보내기 시작할 때 전체 길이를 모르는가?
     예  -> 조각마다 길이를 적고, 끝을 알리는 조각을 약속한다(chunked · fragmentation)
```

- 어느 쪽이든 **상한**(프레임 크기 · 누적 버퍼 크기 · 프레임 하나를 기다리는 시간)을 처음부터 정한다.
- 새로 만들기 전에 이미 있는 것을 쓸 수 있는지 본다. HTTP 위에 올리면 본문 길이는 HTTP가 맡고, gRPC를 쓰면 메시지 경계는 gRPC가 맡는다.

### 2. Java — 길이 접두 디코더

`[길이 4바이트, big-endian][본문]` 형식의 디코더다.\
읽은 조각을 `feed`에 넣으면 완성된 메시지를 0개 이상 돌려준다.

```java
/** 길이 접두 프레임 디코더: [길이 4바이트, big-endian][본문]. 연결 하나에 인스턴스 하나를 둔다. */
final class LengthPrefixedDecoder {
    private final int maxFrameLength;
    private ByteBuffer acc = ByteBuffer.allocate(64);    // 누적 버퍼(쓰기 모드로 둔다)

    LengthPrefixedDecoder(int maxFrameLength) { this.maxFrameLength = maxFrameLength; }

    /** 방금 읽은 조각을 넣는다. 완성된 메시지를 0개 이상 돌려준다. */
    List<byte[]> feed(byte[] chunk, int off, int len) {
        if (acc.remaining() < len) {                     // 자리가 모자라면 늘린다
            ByteBuffer bigger = ByteBuffer.allocate(Math.max(acc.capacity() * 2, acc.position() + len));
            acc.flip();
            bigger.put(acc);
            acc = bigger;
        }
        acc.put(chunk, off, len);
        acc.flip();                                      // 읽기 모드
        List<byte[]> out = new ArrayList<>();
        while (acc.remaining() >= 4) {                   // 1) 길이 4바이트가 다 왔나
            int n = acc.getInt(acc.position());          //    소비하지 않고 길이만 본다
            if (n < 0 || n > maxFrameLength)             // 2) 본문을 기다리기 전에 상한 검사
                throw new IllegalStateException("frame length " + n + " exceeds limit " + maxFrameLength);
            if (acc.remaining() < 4 + n) break;          // 3) 본문이 덜 왔다: 다음 조각을 기다린다
            acc.position(acc.position() + 4);
            byte[] body = new byte[n];
            acc.get(body);
            out.add(body);                               // 4) 한 조각에 여러 메시지면 계속 돈다
        }
        acc.compact();                                   // 남은 반쪽을 앞으로 당기고 쓰기 모드로
        return out;
    }
}
```

- `new byte[n]`은 상한 검사와 "본문이 다 왔나" 검사를 **지난 뒤**에만 실행된다.
- 예외가 나면 호출한 쪽이 연결을 닫는다. 이 디코더 인스턴스를 다시 쓰지 않는다.
- 블로킹 소켓에서 메시지를 하나씩 순서대로 읽는 코드라면 `DataInputStream.readInt()` + `readFully()`로 같은 일을 할 수 있다(23번의 Java 예). 그때도 `readInt()`가 돌려준 값을 상한과 견준 뒤에 배열을 잡는다.

### 실험: 같은 바이트열을 다르게 잘라 넣는다

메시지 4개(`PING` · 줄바꿈이 든 한글 문장 · 70,000바이트 · 빈 메시지)를 위 형식으로 이어 붙여 70,038바이트 스트림을 만들었다.\
이 스트림을 여러 방식으로 잘라, 위 디코더와 "읽기 한 번 = 메시지 하나"로 믿는 틀린 수신기에 똑같이 넣었다.\
상한은 1 MiB(예시)로 뒀다.

(실험, JDK 21.0.5 temurin · `-Xmx64m`, 2026-12-23 — 두 번 돌려 같은 출력)

```text
메시지 4개, 스트림 70038바이트
경계가 맞음   조각     4개 | 틀린 수신기 4/4 | 누적 디코더 4/4
전부 붙음    조각     1개 | 틀린 수신기 0/4 | 누적 디코더 4/4
1바이트씩    조각 70038개 | 틀린 수신기 0/4 | 누적 디코더 4/4
무작위 분할 1000가지: 틀린 수신기가 4개 다 맞힌 횟수 0, 누적 디코더가 4개 다 맞힌 횟수 1000
구분자 프레이밍: 보낸 메시지 3개 -> 받은 줄 4개 [PING, 첫 줄, 둘째 줄, END]
거절: frame length 1195725856 exceeds limit 1048576
거절: frame length -1 exceeds limit 1048576
상한 없이 new byte[2147483632] -> OutOfMemoryError: Java heap space
```

- 1\~4행: 틀린 수신기는 경계가 우연히 맞을 때만 통과한다. 누적 디코더는 어떻게 잘라도 같은 4개를 낸다.
- 5행: `PING` · 줄바꿈이 든 한글 문장 · `END` 세 메시지를 이스케이프 없이 줄바꿈 구분자로 이어 붙인 뒤 줄로 나누면, 본문 속 줄바꿈 때문에 3개가 4개로 읽힌다(3절).
- 6행: 디코더에 `GET / HTTP/1.1`을 넣었다. 앞 4바이트 `GET `이 길이 1195725856으로 읽혀 상한에 걸렸다.
- 7행: `FF FF FF FF`는 부호 있는 정수로 -1이다. `n > 상한`만 검사하면 -1은 그대로 지나간다. 그래서 `n < 0`을 함께 본다.
- 8행: 상한 검사 없이 헤더 `7F FF FF F0`만 믿고 배열을 잡으면, 본문이 1바이트도 오기 전에 힙이 모자란다.

### 3. 라이브러리의 디코더를 쓴다

직접 짜기 전에 프레임워크가 주는 디코더를 먼저 본다.

- Netty는 프레임을 찾는 일을 파이프라인 앞쪽의 디코더에 맡기라고 안내한다. `LengthFieldBasedFrameDecoder`(길이 자리) · `DelimiterBasedFrameDecoder`와 `LineBasedFrameDecoder`(구분자) · `FixedLengthFrameDecoder`(고정 길이)가 있다(`ByteToMessageDecoder` 클래스 주석).
- `LengthFieldBasedFrameDecoder`의 인자가 곧 4절의 설계 질문이다. `maxFrameLength`(상한), `lengthFieldOffset`·`lengthFieldLength`(길이 자리의 위치와 폭), `lengthAdjustment`(길이가 무엇을 세는지 보정), `initialBytesToStrip`(넘겨줄 때 헤더를 뗄지), 바이트 순서.
- 구분자 디코더에도 최대 길이 인자가 있다. `LineBasedFrameDecoder(maxLength)`는 넘으면 `TooLongFrameException`을 낸다.
- Node는 23번의 `'data'` 누적 패턴을 쓴다. `'data'` 조각 하나를 메시지 하나로 다루지 않는다.

### 4. 진단 — 길이 자리를 글자로 읽어 본다

말이 안 되게 큰 길이가 로그에 찍혔으면, 그 수를 4바이트 글자로 바꿔 본다.

```bash
python3 -c "print((1195725856).to_bytes(4, 'big'))"   # b'GET '
printf 'GET ' | xxd                                    # 00000000: 4745 5420
```

- 글자로 읽히면 다른 프로토콜의 클라이언트가 붙은 것이다. `GET `·`POST`·`HTTP`는 HTTP가 이진 프로토콜 포트에 들어온 것이다.
- 글자가 아니면 바이트 순서를 뒤집어 본다. 작은 수가 나오면 big-endian과 little-endian이 섞인 것이다.
- 둘 다 아니면 경계가 밀린 것이다. 그 연결에서 직전에 실패한 읽기·쓰기(타임아웃 뒤 재사용 등)를 찾는다(장애 4).
- 선 위의 바이트는 `tcpdump -X`나 Wireshark의 "Follow TCP Stream"으로 본다([50-network-diagnostics](../50-network-diagnostics/2-summary.md)).

## 장애 시나리오와 대처

### 1. 부하가 높을 때만 파싱 오류가 난다

- **현상**: 로컬과 저부하 테스트는 통과한다. 운영에서 가끔 메시지가 깨지거나 두 개가 하나로 처리된다.
- **보이는 형태**: JSON 파싱 오류, "unexpected end of input", 메시지 수가 보낸 것과 다르다. 재현이 잘 안 된다.
- **원인**: 읽기 한 번을 메시지 하나로 다뤘다. 간격을 두고 작은 메시지를 보내면 경계가 우연히 맞는다(위 Node 실험의 B). 연달아 보내거나 크게 보내면 붙거나 쪼개진다(A · C).
- **대처**
  - 누적 버퍼와 프레이밍으로 읽는다(동작·원리 6절).
  - 테스트에서 자르는 자리를 일부러 바꾼다. 같은 스트림을 1바이트씩, 전부 붙여서, 무작위로 잘라 넣어 결과가 같은지 본다(위 Java 실험의 방식).

### 2. 길이 자리에 다른 프로토콜의 바이트가 들어온다

- **현상**: 서버가 터무니없이 큰 길이를 읽었다는 오류를 낸다.
- **보이는 형태**: Kafka의 `InvalidReceiveException`, 문구는 `Invalid receive (size = 1195725856 larger than 104857600)`. 104857600은 `socket.request.max.bytes`의 기본값이다. 브로커를 띄워 재현하지는 않았다. 문구는 Kafka 소스(`NetworkReceive.java`)에서, 1195725856은 아래 계산에서 왔다.
- **원인**: Kafka는 앞 4바이트를 요청의 크기로 읽는다(Protocol Guide). HTTP 클라이언트(헬스체크 · 브라우저 · 잘못 설정한 모니터링)가 그 포트에 `GET `으로 시작하는 요청을 보냈고, 그 4바이트가 1195725856으로 읽혔다. 평문 포트에 TLS로 붙어도 같은 종류의 일이 생긴다. 첫 ClientHello 레코드는 대개 `16 03 01`로 시작하므로(RFC 8446 §5.1의 `handshake(22)`와, 첫 ClientHello에 권하는(SHOULD) 버전 0x0301) 앞 4바이트가 3억 6천만이 넘는 수로 읽힌다(넷째 바이트가 0이어도 0x16030100 = 369,295,616, 직접 계산).
- **대처**
  - 수를 글자로 바꿔 누가 붙었는지 확인하고(적용 4), 그 클라이언트의 포트·프로토콜 설정을 고친다.
  - 서버 쪽은 상한 검사가 이미 막았다. 상한이 없었다면 그만큼 버퍼를 잡으려 했을 것이다(장애 3).

### 3. 상한 없는 길이를 믿어 메모리가 고갈된다

- **현상**: 연결 몇 개만으로 프로세스 메모리가 치솟거나 OOM으로 죽는다.
- **보이는 형태**: Java `OutOfMemoryError: Java heap space`(위 Java 실험 8행), 컨테이너 `OOMKilled`. 보낸 쪽은 몇 바이트밖에 보내지 않았다.
- **원인**: 길이를 읽자마자 그 크기의 버퍼를 잡았다. 또는 프레임 상한은 있는데 조각을 모은 메시지 전체나 누적 버퍼에는 상한이 없다(RFC 6455 §10.4의 두 번째 경우).
- **대처**
  - 길이를 읽은 직후에 상한과 견준다. 넘으면 버퍼를 잡지 않고 연결을 닫는다.
  - 프레임 · 조립한 메시지 · 누적 버퍼에 각각 상한을 둔다.
  - 프레임 하나를 다 받는 시간에도 상한을 둔다.

### 4. 한 번 밀린 경계는 저절로 돌아오지 않는다

- **현상**: 어느 시점부터 그 연결의 응답이 전부 이상하다. 요청 A의 응답 자리에 요청 B의 응답이 오거나, 길이가 엉뚱한 값으로 읽힌다.
- **보이는 형태**: 커넥션 풀에서 꺼낸 **특정 연결**에서만 난다. 연결을 새로 맺으면 사라진다.
- **원인**: 프레임 하나를 쓰거나 읽다가 도중에 그만뒀다. 예를 들어 읽기 타임아웃이 나서 응답의 앞부분만 읽은 연결을 풀에 돌려줬다. 남은 뒷부분이 다음 응답의 머리로 읽힌다. 길이 접두 방식은 스트림 중간에서 프레임의 시작을 다시 찾을 표시가 없다.
- **대처**
  - 프레임을 다 쓰지 못했거나 다 읽지 못한 연결은 재사용하지 않고 닫는다. HTTP도 같은 판단이다. `Content-Length`가 유효하지 않아 프레이밍이 깨진 메시지는 복구할 수 없는 오류로 다루고 연결을 닫으라고 정한다(RFC 9112 §6.3).
  - 요청과 응답을 짝짓는 ID를 프레임에 넣으면 밀린 것을 바로 알아챈다.

### 5. 본문에 구분자가 섞여 메시지가 둘로 나뉜다

- **현상**: 특정 입력이 들어간 메시지만 두 개로 읽히거나, 뒤따르는 줄이 명령으로 해석된다.
- **보이는 형태**: 줄 단위 프로토콜에서 받은 줄 수가 보낸 메시지 수보다 많다(위 Java 실험 5행). 사용자 입력에 줄바꿈이 있을 때만 난다.
- **원인**: 구분자 방식인데 본문 속 구분자를 금지하지도 바꿔 적지도 않았다. 줄 끝을 한쪽은 `\n`으로, 다른 쪽은 `\r\n`으로만 인정하는 경우도 같은 틈이 된다. Netty의 `LineBasedFrameDecoder` 주석은 `\n` 하나도 줄 끝으로 받는 느슨한 처리가 SMTP처럼 `\r\n`을 요구하는 프로토콜에서 파서 간 해석 차이를 만들 수 있다고 경고한다.
- **대처**
  - 본문을 싣는 자리는 길이 접두로 바꾸거나, 이스케이프 규칙을 양쪽에 구현한다.
  - 사용자 입력을 줄 단위 프로토콜에 실을 때는 구분자 바이트를 검사해 거절한다.
  - 앞단 프록시와 뒷단 서버가 HTTP 본문의 끝을 다르게 읽는 요청 스머글링도 원인이 같다. 그 내용은 40번에 있다.

## 핵심 문장

- TCP는 바이트의 순서만 전한다. 쓰기 경계는 전해지지 않으므로 메시지의 끝은 응용 프로토콜이 바이트열 안에 적어야 한다.
- 경계를 적는 방법은 고정 길이 · 구분자 · 길이 접두 · 연결 닫기다. 구분자는 본문 속 구분자를, 길이 접두는 "보내기 전에 길이를 알아야 한다"를 풀어야 한다.
- 받는 쪽은 읽은 조각을 누적 버퍼에 붙이고, 완성된 프레임이 없을 때까지 꺼내고, 남은 반쪽을 다음 조각과 잇는다.
- 길이는 상대의 주장이다. 버퍼를 잡기 전에 상한과 견주고, 넘으면 연결을 닫는다.
- 경계가 한 번 밀리면 그 연결은 복구되지 않는다. 프레임을 끝까지 쓰지도 읽지도 못한 연결은 재사용하지 않는다.

## 관련 주제·근거

- 선행
  - [23-socket-api](../23-socket-api/2-summary.md) — 부분 읽기·부분 쓰기와 반복 루프.
  - [16-tcp-reliability-retransmission](../16-tcp-reliability-retransmission/2-summary.md) — TCP가 보장하는 것은 순서와 신뢰성이다.
- 후속·연결
  - [36-http2-multiplexing](../36-http2-multiplexing/2-summary.md) — 9옥텟 헤더의 프레임과 스트림.
  - [38-websocket-sse-long-lived](../38-websocket-sse-long-lived/2-summary.md) — WebSocket 프레임.
  - [40-chunked-and-streaming-responses](../40-chunked-and-streaming-responses/2-summary.md) — HTTP/1.1 본문의 끝, chunked, 요청 스머글링.
  - [api-design/15-rpc-and-grpc](../../api-design/15-rpc-and-grpc/2-summary.md) — gRPC의 길이 접두 메시지.
  - [ai-engineering/21-mcp-protocol](../../ai-engineering/21-mcp-protocol/2-summary.md) — stdio의 줄 단위 프레이밍.
  - [systems/resp-protocol](../../systems/resp-protocol/2-summary.md) — RESP 한 가지를 손으로 짠 기록.
  - [os/30-ipc](../../os/30-ipc/2-summary.md) — 파이프도 바이트 스트림이라 같은 문제가 있다.
- TCP와 소켓
  - RFC 9293 §3.7 "Segmentation" — 세그먼트 경계와 읽기·쓰기 버퍼 경계 사이에 대응을 보장하지 않는다 <https://www.rfc-editor.org/rfc/rfc9293.html#section-3.7>
  - recv(2) — 있는 만큼, 요청 크기 이하로 돌려준다 <https://man7.org/linux/man-pages/man2/recv.2.html>
  - Beej's Guide to Network Programming §7.6 "Son of Data Encapsulation" — 길이를 앞에 붙인 패킷, 반쪽 패킷과 작업 버퍼 <https://beej.us/guide/bgnet/html/split/slightly-advanced-techniques.html>
- 프로토콜 명세
  - RFC 9112 §2.2(메시지 파싱) · §6.3(본문 길이, 복구할 수 없는 오류) · §7.1.1(길이 제한과 타임아웃) <https://www.rfc-editor.org/rfc/rfc9112.html>
  - RFC 9113 §4.1(프레임 형식, 모르는 종류 무시) · §4.2(프레임 크기, `FRAME_SIZE_ERROR`) <https://www.rfc-editor.org/rfc/rfc9113.html>
  - RFC 6455 §5.2(길이 7 / 7+16 / 7+64비트) · §5.4(fragmentation) · §10.4(구현별 상한) <https://www.rfc-editor.org/rfc/rfc6455.html>
  - RFC 8446 §5.1 — `uint16 length`, 2^14 초과 시 `record_overflow` <https://www.rfc-editor.org/rfc/rfc8446.html#section-5.1>
  - RFC 5321 §4.5.2(Transparency) · §4.5.3.1(크기 제한) <https://www.rfc-editor.org/rfc/rfc5321.html>
  - RFC 8259 §2(토큰 사이 공백) · §7(문자열의 이스케이프) <https://www.rfc-editor.org/rfc/rfc8259.html>
  - Redis serialization protocol specification — 단순 문자열, 벌크 문자열, binary-safe <https://redis.io/docs/latest/develop/reference/protocol-spec/> · `redis.conf`(`proto-max-bulk-len` · `client-query-buffer-limit`) <https://github.com/redis/redis/blob/unstable/redis.conf>
  - Apache Kafka 4.4 Protocol Guide — "size delimited", `RequestOrResponse => Size (...)`, INT32는 big-endian <https://kafka.apache.org/44/design/protocol/> · Broker Configs `socket.request.max.bytes` <https://kafka.apache.org/44/configuration/broker-configs/> · `NetworkReceive.java`의 예외 문구 <https://github.com/apache/kafka/blob/trunk/clients/src/main/java/org/apache/kafka/common/network/NetworkReceive.java>
  - gRPC over HTTP2 — Length-Prefixed-Message, DATA 프레임 경계와 무관 <https://github.com/grpc/grpc/blob/master/doc/PROTOCOL-HTTP2.md> · `channel_arg_names.h`(수신 4MB 기본) <https://github.com/grpc/grpc/blob/master/include/grpc/impl/channel_arg_names.h>
  - Protocol Buffers — Encoding(TLV, 모르는 필드 건너뛰기) <https://protobuf.dev/programming-guides/encoding/> · Techniques "Streaming Multiple Messages" <https://protobuf.dev/programming-guides/techniques/#streaming>
  - Model Context Protocol 명세 2026-07-28, stdio 전송 <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio>
  - Language Server Protocol 3.17 Base Protocol — `Content-Length` 헤더 <https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#baseProtocol>
- 구현
  - Netty 4.1 `ByteToMessageDecoder` · `LengthFieldBasedFrameDecoder` · `LineBasedFrameDecoder` 소스의 클래스·생성자 주석 <https://github.com/netty/netty/tree/4.1/codec/src/main/java/io/netty/handler/codec>
  - Java 21 `DataInput.readInt`·`readFully` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/DataInput.html> · `ByteBuffer`(처음 순서 `BIG_ENDIAN`) <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/ByteBuffer.html>
- 실험 목록
  - 쓰기 경계와 `'data'` 경계 — Node v18.19.1, Linux 7.0.0, 같은 PC의 루프백 TCP, 10회(2026-12-23). A는 10회 모두 1번, B는 10회 모두 2번, C는 5\~6번.
  - 길이 접두 디코더와 틀린 수신기 — JDK 21.0.5 temurin, `-Xmx64m`, 무작위 분할의 시드 24, 2회 같은 출력(2026-12-23). 진단 명령 두 줄도 같은 PC에서 돌렸다(Python 3.12.3, xxd).
