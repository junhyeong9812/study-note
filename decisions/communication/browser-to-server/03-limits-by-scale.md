# 규모가 커지면 브라우저 통신 방식마다 무엇이 달라지나

동시 연결 수, 화면 하나가 보내는 요청 수, 응답과 메시지 크기, 서버에서 보내는 빈도가 커질 때 방식마다 무엇이 유리해지고 무엇이 문제가 되는지 보는 물음이다.\
방향만 적는다 — 경계값은 적지 않고 "아직 재지 않음"으로 둔다.\
연결 수의 숫자 가운데 6개는 브라우저의 한도이고, 기본 100은 HTTP/2에서 서버와 클라이언트가 협상하는 동시 stream 수의 기본값이라고 MDN이 적은 것이다.\
"CPU가 100%"는 MDN이 적은 증상이다.\
확인한 날: 2026-11-22.

## 동시 연결 수

- **HTTP + JSON**: 방향도 아직 재지 않음 — 웹 통신 실험에서, 동시 사용자 수별 서버 메모리와 처리량.
- **GraphQL**: query와 mutation은 HTTP 요청이다([Serving over HTTP](https://graphql.org/learn/serving-over-http/)) — 방향도 아직 재지 않음 — 웹 통신 실험: 동시 사용자 수별 서버 메모리.\
  subscription은 구독한 클라이언트마다 인스턴스 하나에 고정돼야 해 수평 확장이 어렵다고 문서가 적는다([Subscriptions](https://graphql.org/learn/subscriptions/)) — 아직 재지 않음 — 웹 통신 실험: 구독 수별 서버 메모리.
- **SSE**: 브라우저 쪽 — HTTP/2가 아니면 브라우저와 도메인마다 6개(브라우저의 한도), HTTP/2면 동시 stream 수를 서버와 클라이언트가 협상하고 기본은 100이다([MDN Using SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)).\
  서버 쪽은 방향도 아직 재지 않음 — 웹 통신 실험: 연결 수별 서버 메모리.
- **WebSocket**: 클라이언트가 한 호스트에 여는 연결 수에 표준의 한도가 없고, 서버는 연결이 지나치게 많은 곳의 연결을 거절할 수 있다([RFC 6455 4.1](https://www.rfc-editor.org/rfc/rfc6455#section-4.1)).\
  서버 쪽은 방향도 아직 재지 않음 — 웹 통신 실험: 연결 수별 서버 메모리.

## 화면 하나가 보내는 요청 수

- **HTTP + JSON**: 자원이 늘면 왕복이 는다([Queries](https://graphql.org/learn/queries/)) — 아직 재지 않음 — 웹 통신 실험: 웹 통신 실험에서, 화면 하나의 왕복 횟수와 다 그려지기까지의 시간.
- **GraphQL**: 관련 객체를 한 요청으로 받는다([Queries](https://graphql.org/learn/queries/)).\
  서버 안에서는 N+1 조회가 생길 수 있다([Performance](https://graphql.org/learn/performance/)) — 아직 재지 않음 — 웹 통신 실험: 서버의 조회 횟수(batching 전후).
- **SSE**: 연결 하나가 열린 채로 이벤트를 받는다([MDN EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)).\
  브라우저가 보내는 것은 따로 된 요청이다([기능 표](02-feature-comparison.md)).
- **WebSocket**: 연결 하나로 주고받는다([MDN WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)).

## 응답과 메시지 크기

- **HTTP + JSON**: 방향도 아직 재지 않음 — 웹 통신 실험에서, 응답 크기별 처리량.\
  ([HTTP인가 gRPC인가](../service-to-service/03-http-or-grpc.md)의 크기 실측은 서버 사이에서 잰 것이라 여기에 쓰지 않는다.)
- **GraphQL**: 응답이 질의와 같은 모양이다([Queries](https://graphql.org/learn/queries/)).\
  무거운 질의는 데이터 원본에 지나친 부하를 줄 수 있다([Performance](https://graphql.org/learn/performance/)) — 아직 재지 않음 — 웹 통신 실험: 질의 깊이별 응답 크기와 서버 시간.
- **SSE**: 스트림은 UTF-8로 읽힌다([WHATWG SSE](https://html.spec.whatwg.org/multipage/server-sent-events.html)) — 방향도 아직 재지 않음 — 웹 통신 실험: 바이너리를 텍스트로 담을 때의 크기.
- **WebSocket**: 구현은 메시지 크기에 한도를 둬야 한다([RFC 6455 10.4](https://www.rfc-editor.org/rfc/rfc6455#section-10.4)) — 방향도 아직 재지 않음 — 웹 통신 실험: 메시지 크기별 처리량.

## 서버에서 보내는 빈도

- **HTTP + JSON**: 해당 없음 — 서버가 먼저 보내지 않는다([기능 표](02-feature-comparison.md)).
- **GraphQL**: subscription은 그 전송 방식의 항목을 본다.
- **SSE**: 방향도 아직 재지 않음 — 웹 통신 실험에서, 초당 이벤트 수별 서버 CPU, 프록시 버퍼링이 더하는 지연.
- **WebSocket**: 처리보다 빨리 오면 브라우저의 메모리를 채우거나 CPU가 100%가 된다([MDN WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)) — 아직 재지 않음 — 웹 통신 실험: 초당 메시지 수별 브라우저 메모리.

## 아직 정하지 않은 것

- 모든 경계값(어느 규모부터 어느 방식이 유리한가).\
  웹 통신 실험이 잰 뒤에 정한다.

## 관련 cs 주제

- [network/38-websocket-sse-long-lived](../../../cs/network/38-websocket-sse-long-lived/)
- [network/36-http2-multiplexing](../../../cs/network/36-http2-multiplexing/)
- [api-design/17-graphql](../../../cs/api-design/17-graphql/)
- [reliability/12-backpressure-and-load-shedding](../../../cs/reliability/12-backpressure-and-load-shedding/)

## 관련 실험

- 없음.\
  위의 "아직 재지 않음"이 웹 통신 실험(아직 하지 않음)의 측정 목록이다.
