# 브라우저 통신 방식마다 무엇을 해 주고 무엇을 직접 만드나

[무엇으로 통신할까](01-which-method.md)에서 고른 방식(또는 운영하는 방식)이 필요한 기능을 채우는지, 그 대가와 직접 만들어야 하는 것이 무엇인지 확인하는 물음이다.\
선택이 없는 사실만 모은 두 표를 방식마다의 목록으로 풀었다.\
확인한 날: 2026-11-22(두 표 모두 — 기능 표의 WebSocket 다시 붙기 칸과 장단점 표의 SSE 주석 줄 링크는 2026-11-23).\
근거는 모두 표준과 공식 문서(일반 지식)이고, 링크가 그 출처다.

## 기능 표 — 필요한 기능을 채우나

칸의 값은 다섯 가운데 하나다.

- **지원**
- **조건부** — 조건을 적었다.
- **확인하지 않았다** — 지원하지 않는다는 뜻이 아니다.
- **안 된다** — 출처가 그렇게 적었다.
- **해당 없음** — 그 방식에서는 물음이 성립하지 않는다.

### HTTP + JSON

- **서버가 먼저 보내기 — 해당 없음**: 서버는 요청에 응답을 보낸다([RFC 9110 3.3](https://www.rfc-editor.org/rfc/rfc9110#section-3.3)).
- **브라우저가 그 연결로 계속 보내기 — 해당 없음**: 요청마다 따로 보낸다([RFC 9110 3.3](https://www.rfc-editor.org/rfc/rfc9110#section-3.3)).
- **다시 붙기와 이어 받기 — 해당 없음**: 요청마다 새로 보낸다([RFC 9110 3.3](https://www.rfc-editor.org/rfc/rfc9110#section-3.3)).
- **HTTP 캐시 — 지원**: 흔히 쓰는 HTTP 캐시는 GET 응답을 URI를 키로 둔다([RFC 9111](https://www.rfc-editor.org/rfc/rfc9111)).\
  공유 캐시는 `Authorization`이 실린 요청의 응답을 허락하는 지시가 있을 때만 다시 쓴다([RFC 9111 3.5](https://www.rfc-editor.org/rfc/rfc9111#section-3.5), [MDN HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)).
- **인증 헤더 — 지원**: fetch의 `headers`([MDN Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)).\
  다른 출처면 preflight가 먼저 간다([MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)).

### GraphQL

- **서버가 먼저 보내기 — 조건부**: subscription.\
  전송은 GraphQL이 정하지 않고 보통 WebSocket이나 SSE를 쓴다([Subscriptions](https://graphql.org/learn/subscriptions/)) — 그 방식의 항목을 본다.
- **브라우저가 그 연결로 계속 보내기 — 확인하지 않았다.**
- **다시 붙기와 이어 받기 — 조건부**: subscription은 끊기면 클라이언트 라이브러리가 다시 구독하는 로직이 필요하다([Subscriptions](https://graphql.org/learn/subscriptions/)).\
  이어 받기는 확인하지 않았다.
- **HTTP 캐시 — 조건부**: 기본은 한 엔드포인트의 POST다([Serving over HTTP](https://graphql.org/learn/serving-over-http/), POST 응답의 캐시 조건은 [RFC 9110 9.3.3](https://www.rfc-editor.org/rfc/rfc9110#section-9.3.3)).\
  query를 GET으로 받고 캐시 헤더를 주면 HTTP 캐시와 CDN을 쓰지만, URL 길이 한도 때문에 persisted query가 필요할 수 있다([Performance](https://graphql.org/learn/performance/)).
- **인증 헤더 — 지원**: query와 mutation은 HTTP POST라([Serving over HTTP](https://graphql.org/learn/serving-over-http/)) fetch의 `headers`로 싣는다([MDN Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)).\
  subscription은 그 전송 방식의 항목을 본다.

### SSE

- **서버가 먼저 보내기 — 지원**([MDN EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)).
- **브라우저가 그 연결로 계속 보내기 — 안 된다**: 서버에서 브라우저로만 가는 단방향이다([MDN EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)).
- **다시 붙기와 이어 받기 — 조건부**: 브라우저 — 다시 붙고 `Last-Event-ID`를 보낸다.\
  서버 — 그 id 뒤의 것을 보내는 것은 서버 코드가 만든다.\
  응답이 200이 아니거나 `Content-Type`이 `text/event-stream`이 아니면 다시 붙지 않는다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)).
- **HTTP 캐시 — 안 된다**: EventSource의 요청은 cache mode가 `no-store`다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)).
- **인증 헤더 — 안 된다**: 생성자가 받는 것은 URL과 `withCredentials`뿐이라 헤더를 넘길 곳이 없다.\
  헤더가 아닌 자격 증명(쿠키)은 `withCredentials`를 켜면 다른 출처에도 싣는다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html), [MDN EventSource()](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/EventSource)).

### WebSocket

- **서버가 먼저 보내기 — 지원**([MDN WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)).
- **브라우저가 그 연결로 계속 보내기 — 지원**([MDN WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)).
- **다시 붙기와 이어 받기 — 조건부**: 화면 코드가 직접 만든다.\
  표준은 닫히면 CLOSED로 두고 close 이벤트를 낸다([WHATWG WebSockets](https://websockets.spec.whatwg.org/)).\
  다시 붙을 때 첫 시도를 무작위로 늦추고 backoff를 쓰라고 적는다([RFC 6455 7.2.3](https://www.rfc-editor.org/rfc/rfc6455#section-7.2.3)).\
  다시 붙는 동작과 이어 받기(놓친 메시지를 다시 보내기, 마지막으로 받은 위치)는 두 표준에 적혀 있지 않다(화면 코드와 서버 코드가 직접 만든다).
- **HTTP 캐시 — 해당 없음**: 여는 핸드셰이크 뒤로는 TCP 위의 메시지 프레임이다([RFC 6455](https://www.rfc-editor.org/rfc/rfc6455)).
- **인증 헤더 — 안 된다**: 생성자는 URL과 하위 프로토콜만 받아 헤더를 넘길 곳이 없다([WHATWG WebSockets](https://websockets.spec.whatwg.org/), [MDN WebSocket()](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/WebSocket)).\
  서버는 쿠키, HTTP 인증, TLS 인증 같은 HTTP 서버의 인증 수단을 쓸 수 있다([RFC 6455 10.5](https://www.rfc-editor.org/rfc/rfc6455#section-10.5)).

## 장단점 표 — 얻는 것, 내주는 것, 해 주는 것과 직접 만드는 것

기능 표에 적은 것은 되풀이하지 않고 "기능 표"로 가리킨다.

### HTTP + JSON

- **얻는 것**: 자원마다 URL이 있고 그 URL로 캐시를 만든다([GraphQL Caching](https://graphql.org/learn/caching/)의 endpoint 방식 설명).\
  프록시, 게이트웨이, 터널이 HTTP의 중개자로 정의돼 있다([RFC 9110 3.7](https://www.rfc-editor.org/rfc/rfc9110#section-3.7)).\
  기능 표의 HTTP 캐시와 인증 헤더.
- **내주는 것**: 서버가 먼저 보내지 못한다(기능 표).\
  여러 자원을 보이는 화면은 자원마다 왕복한다([Queries](https://graphql.org/learn/queries/)) — 아직 재지 않음: 웹 통신 실험에서, 화면 하나의 왕복 횟수.
- **해 주는 것과 직접 만드는 것**: 브라우저 — 캐시, fetch로 헤더 싣기(기능 표).\
  화면 코드 — 화면이 보일 자원마다 요청을 보내고 모은다.

### GraphQL

- **얻는 것**: 응답이 질의와 같은 모양이고, 관련 객체를 한 요청으로 받고, 한 화면의 요약 보기와 자세히 보기를 같은 질의의 필드 차이로 둔다([Queries](https://graphql.org/learn/queries/)).
- **내주는 것**: 기능 표의 HTTP 캐시.\
  URL 같은 전역 식별자가 없어 객체마다 전역 ID를 낸다([Caching](https://graphql.org/learn/caching/)).\
  파일 올리기를 염두에 두지 않았고 signed URL을 권한다([File Uploads](https://graphql.org/learn/file-uploads/)).\
  subscription은 구독 내내 질의와 변수와 맥락을 들고 있어야 해 query보다 만들기 어렵고, 구독한 클라이언트마다 서버 인스턴스 하나에 고정돼야 해 수평 확장이 어렵고, 아키텍처가 복잡해진다([Subscriptions](https://graphql.org/learn/subscriptions/)).
- **해 주는 것과 직접 만드는 것**: 서버 코드 — N+1을 막는 batching(DataLoader 등)과 무거운 질의를 막는 demand control([Performance](https://graphql.org/learn/performance/)).\
  화면 코드 — 필요한 필드를 질의로 적는다([Queries](https://graphql.org/learn/queries/)).

### SSE

- **얻는 것**: 기능 표의 다시 붙기.\
  보통의 HTTP 응답(`text/event-stream`)이다([MDN EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)).\
  여러 페이지가 shared worker로 EventSource 하나를 나눠 쓰면 연결 한도를 피할 수 있다고 표준이 적는다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)).
- **내주는 것**: 단방향, 인증 헤더(기능 표).\
  스트림은 UTF-8로 읽힌다.\
  오래된 프록시는 짧은 시간 뒤 연결을 끊는다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)).\
  HTTP/2가 아니면 브라우저와 도메인마다 6개 연결(브라우저의 한도, [MDN Using SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)).\
  nginx는 응답을 모아 보내는 `proxy_buffering`이 기본으로 켜져 있다(제품의 기본값, [nginx proxy](http://nginx.org/en/docs/http/ngx_http_proxy_module.html)).
- **해 주는 것과 직접 만드는 것**:
  - 브라우저 — 다시 붙기, `retry`로 받은 시간만큼 기다리기, `Last-Event-ID` 보내기([MDN Using SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events), [WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)).
  - 서버 코드 — 이벤트에 id를 매기고 그 뒤의 것을 보낸다.\
    프록시 버퍼링을 끈다(nginx는 응답 헤더 `X-Accel-Buffering`으로도 끈다).\
    오래된 프록시가 연결을 끊지 않게 주석 줄을 보낸다 — 간격은 표준의 권고로 15초쯤이다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)의 작성자 주의(Authoring notes)). 잰 값도 설계 기준도 아니다.
  - 화면 코드 — 다시 붙지 않고 멈춘 경우(200이 아닌 응답)를 알아채고 다시 연다.

### WebSocket

- **얻는 것**: 한 연결로 양방향, 텍스트와 바이너리([RFC 6455 1.2](https://www.rfc-editor.org/rfc/rfc6455#section-1.2)).\
  포트 80·443과 HTTP 프록시를 지나도록 설계됐다([RFC 6455 1.1](https://www.rfc-editor.org/rfc/rfc6455#section-1.1)).
- **내주는 것**: 기능 표의 다시 붙기와 인증 헤더.\
  backpressure가 없어 처리보다 빨리 오면 메모리를 채우거나 CPU가 100%가 된다고 MDN이 적고, 그 경우 WebTransport를 쓰라고 적는다([MDN WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)).\
  Upgrade는 hop-by-hop 헤더라 리버스 프록시에 따로 설정하고, nginx는 60초 동안 데이터가 없으면 끊는다(제품의 기본값, [nginx WebSocket proxying](http://nginx.org/en/docs/http/websocket.html)).
- **해 주는 것과 직접 만드는 것**:
  - 브라우저 — 연결을 열고 메시지를 주고받고, 닫히면 close 이벤트를 낸다([WHATWG WebSockets](https://websockets.spec.whatwg.org/)).
  - 서버 코드 — 인증(쿠키 등, [RFC 6455 10.5](https://www.rfc-editor.org/rfc/rfc6455#section-10.5)), 프레임과 메시지 크기의 한도([RFC 6455 10.4](https://www.rfc-editor.org/rfc/rfc6455#section-10.4)), 프록시가 끊지 않게 ping을 보낸다([nginx WebSocket proxying](http://nginx.org/en/docs/http/websocket.html)).
  - 화면 코드 — 다시 붙기(backoff)와 이어 받기, 빨리 오는 메시지를 처리하는 속도 맞추기.

### gRPC-Web (쓰지 않는다 — [무엇으로 통신할까](01-which-method.md)의 gRPC 줄)

- **얻는 것**: 브라우저에서 `.proto`로 만든 클라이언트를 쓴다([grpc-web README](https://github.com/grpc/grpc-web)).
- **내주는 것**: gRPC-Web 요청을 gRPC로 옮기는 프록시가 반드시 있어야 한다(기본은 Envoy).\
  서버 스트림은 `grpcwebtext` 모드에서만 되고, 그 모드는 본문을 base64로 담는다.\
  클라이언트 스트림과 양방향 스트림은 지원하지 않는다([grpc-web README](https://github.com/grpc/grpc-web)).\
  브라우저가 HTTP/2 gRPC를 직접 쓰지 못하는 까닭은, 요청을 세밀하게 다루는 브라우저 API가 없고 HTTP/2 프레임을 다룰 수 없어서다([The state of gRPC in the browser](https://grpc.io/blog/state-of-grpc-web/), 2019년 글).
- **해 주는 것과 직접 만드는 것**: 해당 없음(쓰지 않는다).

## 아직 정하지 않은 것

- 기능 표의 "확인하지 않았다" 칸은 공식 문서에서 확인하면 그 칸을 고친다.

## 관련 cs 주제

- [network/38-websocket-sse-long-lived](../../../cs/network/38-websocket-sse-long-lived/)
- [network/34-http-caching](../../../cs/network/34-http-caching/)
- [network/46-load-balancers-and-proxies](../../../cs/network/46-load-balancers-and-proxies/)
- [api-design/17-graphql](../../../cs/api-design/17-graphql/)
- [api-design/15-rpc-and-grpc](../../../cs/api-design/15-rpc-and-grpc/)

## 관련 실험

- 없음.\
  웹 통신 실험(아직 하지 않음)이 이 표의 크기 있는 대가를 잴 것이다.
