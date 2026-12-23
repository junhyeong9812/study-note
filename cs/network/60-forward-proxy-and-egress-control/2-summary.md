# network/60-forward-proxy-and-egress-control — 나가는 쪽 프록시와 나가는 연결 통제: CONNECT 터널, 프록시가 보는 것, 가로채기, 허용 목록 — 정리 (힌트)

## 해결하는 문제

[46](../46-load-balancers-and-proxies/2-summary.md)의 프록시는 서버 앞에 서서 들어오는 요청을 나눠 줬다. [48](../48-firewalls-and-network-policy/2-summary.md)의 방화벽은 패킷의 주소와 포트를 보고 통과를 정했다.\
이 주제는 그 둘 사이의 빈 자리를 다룬다. 프록시가 **클라이언트 쪽**에 서서 밖으로 나가는 요청을 대신 보내는 구성이다. 이것을 포워드 프록시(forward proxy, 나가는 쪽 프록시)라고 부른다. [33](../33-http-semantics/2-summary.md)의 메서드 표에 "터널"이라는 한마디로만 적힌 `CONNECT`가 여기서 쓰인다.\
읽는 자리는 46 뒤, [47](../47-cdn-and-edge/2-summary.md) 앞이다. 46이 정한 "프록시에는 연결이 둘이다"와 48이 정한 drop · reject는 다시 정의하지 않고 쓴다. 뒤로는 [security/22](../../security/22-ssrf/2-summary.md)의 "전용 egress 프록시가 해석·검사·연결을 한 번에"와 [ai-engineering/32](../../ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md)의 "나가는 연결 = 허용한 호스트(프록시 경유)"가 이 글의 장치를 쓴다.
  - *egress*: 내 쪽에서 밖으로 나가는 트래픽. 반대는 ingress(밖에서 들어오는 트래픽)다.

풀려는 문제는 이렇다.\
서버가 밖으로 나가도 되는 곳을 "결제 API와 패키지 저장소뿐"으로 제한하고 싶다. 그런데 그 서비스들의 IP는 수시로 바뀐다. 방화벽은 IP만 본다.\
프록시 환경 변수를 넣었더니 `curl`은 프록시를 타는데 Node 앱은 타지 않는다. 같은 컨테이너, 같은 변수다.\
HTTPS 요청이 프록시를 지나는데, 프록시는 무엇을 보고 허용과 거절을 정하는가. 내용은 암호화돼 있다.

쉬운 예: 회사 건물에서 택배를 부친다.\
직원은 물건을 직접 들고 나가지 못하고 1층 발송 데스크에 맡긴다. 데스크는 송장의 받는 곳을 보고 허용된 거래처인지 확인한 뒤 대신 부친다. 건물의 다른 문은 잠겨 있다.\
봉인된 상자는 데스크가 열어 보지 못한다. 송장에 적힌 받는 곳만 보고 정한다.

똑같은 구조다.\
발송 데스크가 포워드 프록시, 송장의 받는 곳이 요청에 적힌 호스트 이름, 봉인된 상자가 `CONNECT` 터널 속의 TLS, 잠긴 다른 문이 "프록시만 밖으로 나갈 수 있다"는 방화벽 규칙이다.

실무 예:
- 프록시 변수는 넣었는데 `NO_PROXY`를 빠뜨려, 사내 서비스 호출까지 프록시로 가서 `403`이 된다(장애 1).
- 프록시를 모르는 런타임이 직접 나가려다 방화벽에 막혀 연결 타임아웃이 난다(장애 2).
- 포트 제한이 없는 `CONNECT`가 내부망으로 들어가는 발판이 된다(장애 4).

## 동작·원리

낱말과 규칙은 RFC 9110(HTTP 의미)과 RFC 9112(HTTP/1.1)를 따라 적는다. 실험의 프록시와 원 서버는 Python 3.12.3으로 짠 최소 구현이고, 주소는 루프백이다.

### 1. 프록시가 서는 자리 — 누가 골랐는가

```text
  포워드 프록시 (이 글)                         리버스 프록시 (46)
  [클라이언트] -> [프록시] -> 인터넷 -> [서버]     [클라이언트] -> 인터넷 -> [프록시] -> [서버]
       ^ 클라이언트가 프록시를 안다                                    ^ 클라이언트는 서버라고 믿는다
         (설정으로 골랐다)                                             (서버 쪽이 세웠다)

  가로채는 프록시 (5절)
  [클라이언트] ---(서버로 보낸 패킷)---> [라우터가 방향을 바꾼다] -> [프록시] -> [서버]
       ^ 클라이언트는 프록시를 모른다
```

RFC 9110 §3.7은 HTTP의 중개자를 셋으로 나눈다.

- **프록시(proxy)** — 클라이언트가 고른 중개자다. 표준의 표현은 "chosen by the client, usually via local configuration rules"다. 이 글의 포워드 프록시가 이것이다.
- **게이트웨이(gateway)** — 표준이 `a.k.a. "reverse proxy"`라고 적는 것이다. 클라이언트에게는 원 서버처럼 보인다. 46이 다뤘다.
- **터널(tunnel)** — 두 연결 사이에서 메시지를 바꾸지 않고 옮기기만 한다("a blind relay"). 터널이 된 뒤에는 HTTP 통신의 당사자로 치지 않는다.
  - *원 서버(origin server)*: 요청한 자원을 실제로 가진 서버. 중개자가 아닌 마지막 수신자다.

같은 절은 넷째를 따로 적는다. **가로채는 프록시(interception proxy)**다. 흔히 투명 프록시(transparent proxy)라고 부른다. 클라이언트가 고르지 않았다는 점이 프록시와 다르다. 표준은 이런 중개자가 프로토콜 수준에서 경로 위의 공격자와 구별되지 않는다고 적는다("indistinguishable (at a protocol level) from an on-path attacker").
  - 흔한 오해: "투명 프록시는 요청을 고치지 않는 프록시다" — RFC 3040 §2.1 · §2.5는 그 뜻(의미상 투명)과 섞이지 않게 "interception proxy"라는 말을 새로 들였다. 운영에서 말하는 투명 프록시는 클라이언트 설정이 없다는 뜻이다.

정리하면 셋을 가르는 물음은 하나다. **누가 이 중개자를 골랐는가.** 클라이언트가 골랐으면 포워드 프록시, 서버 쪽이 세웠으면 리버스 프록시, 망이 끼워 넣었으면 가로채는 프록시다.

### 2. 평문 HTTP — 요청 줄에 목적지를 통째로 적는다

원 서버에 직접 보낼 때 요청 줄은 경로만 가진다(`GET /v1/items HTTP/1.1`). 프록시에 보낼 때는 다르다.

```text
  클라이언트 -> 프록시                                   프록시 -> 원 서버
  GET http://api.allowed.example/v1/items HTTP/1.1      GET /v1/items HTTP/1.1
  Host: api.allowed.example                             Host: api.allowed.example
                                                        Via: 1.1 proxy1
```

- 클라이언트는 프록시에 보내는 요청(뒤의 `CONNECT`와 서버 전체를 묻는 `OPTIONS *`는 예외)의 대상을 **absolute-form**, 곧 완전한 URI로 적어야 한다(RFC 9112 §3.2.2, MUST). 프록시는 이것을 읽어 어디로 보낼지 안다.
- 프록시는 받은 `Host` 헤더를 무시하고 요청 줄의 호스트로 `Host`를 새로 만든다(같은 절, MUST). 둘이 다르면 요청 줄이 이긴다.
- 프록시는 자기가 거쳤음을 `Via` 헤더에 남긴다(RFC 9110 §7.6.3).
- **이름 풀이가 프록시로 옮겨 간다.** 클라이언트는 프록시의 주소로만 연결하고, 목적지 이름은 글자 그대로 프록시에 넘긴다. 아래 실험의 (0)과 (1)이 이것을 보인다.
- 평문이므로 프록시는 URL · 헤더 · 본문을 전부 읽는다. 캐시도 할 수 있고([34](../34-http-caching/2-summary.md)의 공유 캐시), 경로 단위로 허용과 거절을 정할 수도 있다.

### 3. HTTPS — CONNECT로 터널을 판다

HTTPS는 클라이언트와 원 서버가 끝에서 끝까지 TLS를 맺어야 한다. 프록시가 요청을 읽어 다시 보내는 방식은 쓸 수 없다. 그래서 클라이언트는 프록시에 "이 호스트의 이 포트까지 TCP를 이어 달라"고만 부탁한다.

```text
  클라이언트                      프록시                       원 서버
     | CONNECT api.allowed.example:443 HTTP/1.1                  |
     | Host: api.allowed.example:443                             |
     |---------------------------->|                             |
     |                             |---- TCP 연결(SYN ...) ----->|
     |<--- HTTP/1.1 200 -----------|                             |
     |=== 이 뒤로 프록시는 바이트만 옮긴다 ========================|
     | TLS ClientHello ------------+---------------------------->|
     |<----------------------------+------- ServerHello ... -----|
     | (암호화된 HTTP 요청 · 응답)                                 |
```

- `CONNECT`의 요청 대상은 호스트와 포트뿐이다(authority-form). 기본 포트가 없어서 클라이언트는 포트를 빼지 못한다(RFC 9110 §9.3.6의 MUST, RFC 9112 §3.2.3).
- 2xx 응답은 "응답 헤더 바로 뒤부터 터널"이라는 뜻이다. 그 뒤의 데이터는 요청 대상의 서버에서 온 것이다. 2xx가 아니면 터널은 만들어지지 않았다(RFC 9110 §9.3.6).
- 터널이 된 프록시가 하는 일은 양방향으로 바이트를 옮기는 것뿐이다. 한쪽이 닫으면 남은 데이터를 보내고 양쪽을 닫는다(같은 절).
- **`CONNECT`는 TLS 전용이 아니다.** 요청하는 것은 TCP 연결이다. 표준은 `example.com:25`로의 `CONNECT`가 프록시를 스팸 중계에 쓰게 만들 수 있다고 적고, 프록시가 알려진 포트나 안전한 대상 목록으로 제한하라고 권한다(같은 절, SHOULD). Squid의 문서화된 기본 설정이 `http_access deny CONNECT !SSL_ports`이고 `SSL_ports`는 443 하나다(Squid `cf.data.pre`).
- 프록시 인증은 `407 Proxy Authentication Required`와 `Proxy-Authenticate` · `Proxy-Authorization` 헤더로 한다. 원 서버에 하는 인증의 `Authorization`과 다른 헤더다. `Proxy-Authorization`은 인증을 요구한 다음 프록시에만 적용되고, 프록시가 여럿이면 자격 증명을 기다리던 첫 프록시가 소비한다. 프록시끼리 함께 인증하는 구성에서는 다음 프록시로 넘길 수 있다(RFC 9110 §11.7 · §15.5.8).
- HTTP/2와 HTTP/3에서는 연결 전체가 아니라 **스트림 하나**가 터널이 된다. `:method`가 `CONNECT`이고 `:scheme`과 `:path`는 뺀다(RFC 9113 §8.5, RFC 9114 §4.4). UDP를 옮기는 확장은 RFC 9298(`connect-udp`)이 정한다.
- SOCKS 5(RFC 1928)는 같은 일을 HTTP가 아닌 전용 프로토콜로 한다. 요청의 목적지 칸(`ATYP`)에 IP 대신 도메인 이름을 넣을 수 있어, 이름 풀이를 프록시에 맡기는 것도 같다(§4). SSH의 `-D`가 여는 것이 이 SOCKS다([54](../54-ssh-protocol-and-tunnels/2-summary.md)).

### 실험: 프록시가 보는 것 — 평문 요청과 CONNECT 터널

프록시(127.0.0.1:13128)는 허용 목록에 `api.allowed.example` 하나, 허용 포트에 18080 · 18443(80 · 443의 자리)을 둔다. 이름은 프록시 안의 표로 푼다. 이 PC의 DNS에는 그 이름이 없다. 원 서버는 받은 요청 줄 · `Host` · SNI를 본문에 그대로 적어 돌려준다.

```bash
curl -sS http://api.allowed.example:18080/v1/items?id=7                                      # (0) 프록시 없이
curl -sS -x http://127.0.0.1:13128 "http://api.allowed.example:18080/v1/items?id=7" \
     -H 'Authorization: Bearer abc123'                                                       # (1) HTTP
curl -sS -x http://127.0.0.1:13128 --cacert ca.pem \
     "https://api.allowed.example:18443/v1/secret?token=abc123" -H 'Authorization: Bearer abc123'   # (2) HTTPS
curl -sS -x http://127.0.0.1:13128 -o /dev/null -w 'status=%{http_code}\n' http://evil.example:18080/   # (3)
curl -sS -x http://127.0.0.1:13128 --cacert ca.pem -o /dev/null \
     -w 'status=%{http_code} connect_code=%{http_connect}\n' https://evil.example:18443/              # (4)
```

(실험, curl 8.5.0 · Python 3.12.3으로 짠 프록시와 원 서버 · Linux 7.0.0 루프백, 2026-12-24 — 3번 돌려 같은 출력. 달라진 것은 `peer-port`와 서버 쪽에서 온 바이트 수(1550 ~ 1601)뿐이다. 출력의 줄을 요청 번호 옆으로 모아 적었고, (3)의 `header seen: Host` 줄은 뺐다)

```text
--- (0)  curl: (6) Could not resolve host: api.allowed.example
--- (1)  origin saw: request-line=[GET /v1/items?id=7 HTTP/1.1] host=[api.allowed.example:18080] sni=[-] peer-port=44560
--- (2)  origin saw: request-line=[GET /v1/secret?token=abc123 HTTP/1.1] host=[api.allowed.example:18443] sni=[api.allowed.example] peer-port=39256
--- (3)  status=403                                           exit=0
--- (4)  curl: (56) CONNECT tunnel failed, response 403
         status=000 connect_code=403                          exit=56

[프록시의 기록]
proxy: GET http://api.allowed.example:18080/v1/items?id=7 -> forward
proxy:   header seen: Host: api.allowed.example:18080
proxy:   header seen: Authorization: Bearer abc123
proxy: CONNECT api.allowed.example:18443 -> 200
proxy:   tunnel first bytes: 517 B, SNI=api.allowed.example
proxy:   tunnel closed: client->server 783 B, server->client 1601 B (내용은 보지 못함)
proxy: GET http://evil.example:18080/ -> 403 host not in allowlist
proxy: CONNECT evil.example:18443 -> 403 host not in allowlist
```

- (0)과 (1): 클라이언트는 이 이름을 풀지 못한다. 그런데 프록시를 거치면 된다. 이름을 푸는 쪽이 프록시이기 때문이다.
- (1)의 프록시 기록에는 URL 전체와 `Authorization` 헤더가 보인다. (2)에는 `CONNECT` 한 줄과 바이트 수뿐이다. 경로 `/v1/secret`도, 쿼리의 토큰도, 헤더도 없다.
- (3)과 (4): 거절이 클라이언트에 닿는 꼴이 다르다. HTTP는 프록시가 만든 `403`이 여느 응답처럼 돌아온다(종료 코드 0). HTTPS는 터널이 만들어지지 않았으므로 요청 자체를 보내지 못한다. curl은 종료 코드 56을 내고, 원 서버의 상태 코드는 없다(`000`).
- 같은 프록시에 JDK 21의 `HttpClient`로 보내면 (4)는 `java.io.IOException: Tunnel failed, got: 403`, (3)은 상태 코드 403인 응답이다(같은 날 1회).

### 4. 터널 안을 얼마나 볼 수 있나 — 이름이 적힌 세 곳

HTTPS 요청 하나에는 목적지 이름이 세 번 적힌다. 프록시가 볼 수 있는 깊이가 곧 통제의 정밀도다.

```text
  적힌 곳                     누가 읽나                         무엇으로 암호화되나
  (가) CONNECT 의 요청 대상    프록시                            없음 (프록시까지 평문)
  (나) TLS ClientHello 의 SNI  프록시, 길목의 누구나             없음 (ECH 를 쓰면 가려진다)
  (다) HTTP 의 Host 헤더       원 서버만                         TLS
```

- **(가)만 본다** — 프록시는 호스트 이름과 포트로 허용을 정하고 그 뒤로는 바이트만 옮긴다. Squid의 `ssl_bump` 기본 동작이 이것이다(`splice` — "Become a TCP tunnel without decrypting proxied traffic").
- **(나)까지 본다** — SNI는 TLS 확장 `server_name`이고(RFC 6066 §3) ClientHello에 평문으로 실린다. RFC 9849 §1은 이것을 TLS 1.3에서 암호화되지 않고 남은 정보 가운데 "아마도 가장 민감한(perhaps the most sensitive)" 것이라고 적는다. 프록시는 복호화 없이 터널의 첫 레코드에서 SNI를 읽어 (가)와 견줄 수 있다. Squid는 `peek` 동작으로 터널을 그대로 이을 길을 남긴 채 TLS의 첫 메시지를 받고, 서버 이름을 `CONNECT`의 대상 · SNI · 서버 인증서의 이름에서 셈한다. 정보가 늘면 SNI가 `CONNECT`의 대상을, 인증서의 이름이 SNI를 대신한다(`ssl_bump` · `ssl::server_name`의 설명).
- **(다)까지 본다** — 프록시가 TLS를 끊어 읽는다. 원 서버와 TLS를 맺고, 그 인증서를 흉내 낸 인증서로 클라이언트와 따로 TLS를 맺는다(Squid `bump` — "using a mimicked server certificate"). 클라이언트가 그 인증서를 발급한 CA를 신뢰 목록에 넣어 둬야 성립한다. 넣지 않은 클라이언트는 인증서 검증에서 실패한다([30](../30-x509-and-chain-validation/2-summary.md), 장애 3).
- (나)는 오래가지 않을 수 있다. ECH(Encrypted Client Hello, RFC 9849, 2026-03)는 진짜 SNI가 든 ClientHello를 암호화해 바깥 ClientHello 안에 싣는다. 바깥의 SNI에는 그 사이트가 아니라 앞단 서비스의 공개 이름(`public_name`)을 넣는 것이 권장이다(§6.1, SHOULD). 그래서 길목에서는 어느 서비스 제공자로 가는지까지만 보인다. 같은 문서 §8.2는 평문 SNI에 기대던 쓰임이 다른 방법을 찾아야 한다고 적는다. 관리되는 기업 환경의 방법으로 드는 것은 둘이다. 정책으로 ECH를 끄는 것과, 클라이언트의 TLS를 가로채 복호화하는 것이다.

### 실험: 이름이 세 군데 적힌다 — CONNECT · SNI · Host

앞 실험과 같은 프록시와 원 서버다. 원 서버의 인증서는 `api.allowed.example`과 `other.example` 두 이름을 가진다(한 서버가 여러 이름을 받는 구성).

```bash
sleep 1 | nc -w 3 -X connect -x 127.0.0.1:13128 api.allowed.example 18022          # (5) 허용된 호스트, 다른 포트
curl -sS -x http://127.0.0.1:13128 --cacert ca.pem https://api.allowed.example:18443/ \
     -H 'Host: other.example'                                                       # (6) Host 만 바꾼다
curl -sS -x http://127.0.0.1:13128 --cacert ca.pem \
     --connect-to other.example:18443:api.allowed.example:18443 https://other.example:18443/   # (7) SNI 를 바꾼다
```

(실험, curl 8.5.0 · OpenBSD netcat · 위와 같은 프록시와 원 서버, 2026-12-24 — (5) ~ (7)은 3번, 프록시의 설정을 바꾼 (5') · (6') · (7')은 2번 돌려 같은 결과. (5')는 포트 검사를 끈 프록시, (6') · (7')는 SNI가 `CONNECT`의 호스트와 다르면 끊는 프록시다)

```text
--- (5)   nc: Proxy error: "HTTP/1.1 403 Forbidden"
--- (5')  SSH-2.0-fake_banner_for_test
--- (6)   origin saw: request-line=[GET / HTTP/1.1] host=[other.example] sni=[api.allowed.example] peer-port=39270
--- (7)   origin saw: request-line=[GET / HTTP/1.1] host=[other.example:18443] sni=[other.example] peer-port=39280
--- (7')  curl: (35) OpenSSL SSL_connect: SSL_ERROR_SYSCALL in connection to other.example:18443
--- (6')  origin saw: request-line=[GET / HTTP/1.1] host=[other.example] sni=[api.allowed.example] peer-port=39198

[프록시의 기록 — 앞의 요청 번호는 덧붙인 것이다]
(5)   proxy: CONNECT api.allowed.example:18022 -> 403 port not allowed
(5')  proxy: CONNECT api.allowed.example:18022 -> 200
      proxy:   tunnel closed: client->server 0 B, server->client 30 B (내용은 보지 못함)
(6)   proxy: CONNECT api.allowed.example:18443 -> 200
      proxy:   tunnel first bytes: 517 B, SNI=api.allowed.example
(7)   proxy: CONNECT api.allowed.example:18443 -> 200
      proxy:   tunnel first bytes: 517 B, SNI=other.example
(7')  proxy:   tunnel first bytes: 517 B, SNI=other.example
      proxy:   SNI differs from CONNECT host -> close
```

- (5)와 (5'): 포트 검사를 끄면 같은 `CONNECT`로 SSH 배너를 내는 포트에 닿는다. 프록시는 TLS인지 아닌지 묻지 않고 잇는다.
- (7)과 (7'): `CONNECT`에는 허용된 이름을 적고 TLS는 다른 이름으로 맺을 수 있다. (가)만 보는 프록시는 통과시키고, (나)를 견주는 프록시는 끊는다.
- (6)과 (6'): 터널 안의 `Host`를 바꾸는 것은 (나)를 견줘도 보이지 않는다. 원 서버가 `Host`대로 다른 사이트를 내주는 구성이면, 허용된 이름의 터널로 허용하지 않은 사이트에 닿는다. RFC 6066 §11.1은 SNI와 응용 프로토콜의 이름이 같기를 바라는 서버가 그것을 스스로 확인해야 한다고 적는다(MUST). 프록시 쪽에서 막으려면 (다)까지 봐야 한다.

### 5. 프록시를 쓰게 만드는 두 길 — 클라이언트 설정과 가로채기

프록시를 세워도 클라이언트가 그리로 보내지 않으면 소용없다. 길은 둘이다.

**(가) 클라이언트에 알려 준다.** 흔한 수단이 환경 변수 `http_proxy` · `HTTPS_PROXY` · `NO_PROXY`다. 이것은 표준이 아니라 관례이고, 프로그램마다 읽는 법이 다르다.

- curl: 소문자가 대문자보다 앞선다. 예외로 `http_proxy`는 **소문자만** 읽는다. `NO_PROXY`의 이름은 그 이름 자신이나 그 이름을 포함하는 도메인과 맞고, 7.86.0부터 CIDR 표기도 받는다(curl(1) ENVIRONMENT).
- Go `net/http`: 기본 Transport가 `HTTP_PROXY` · `HTTPS_PROXY` · `NO_PROXY`(또는 소문자)를 읽는다. 호스트가 `localhost`나 루프백 주소인 요청은 프록시를 쓰지 않는다(`ProxyFromEnvironment`와 `httpproxy`의 `ProxyFunc`의 문서 주석).
- Python `urllib.request`: `<scheme>_proxy`를 대소문자 가리지 않고 찾고, 둘 다 있으면 소문자를 고른다. `REQUEST_METHOD`가 설정된 환경(CGI)에서는 대문자 `HTTP_PROXY`를 무시한다. 클라이언트가 `Proxy:` 요청 헤더로 그 변수를 끼워 넣을 수 있기 때문이다(urllib.request 문서의 `getproxies`).
- Node.js: `NODE_USE_ENV_PROXY=1`이나 실행 옵션 `--use-env-proxy`를 줘야 이 변수들을 읽는다. 앞의 것은 v24.0.0과 v22.21.0에, 뒤의 것은 v24.5.0과 v22.21.0에 들어왔다(Node.js CLI 문서). 그 앞의 판은 내장 `fetch`가 변수를 읽지 않는다.
- JDK: 환경 변수가 아니라 시스템 속성 `http.proxyHost` · `https.proxyHost` · `http.nonProxyHosts`를 읽는다. `nonProxyHosts`의 기본값은 `localhost|127.*|[::1]`이다(JDK 21 "Networking Properties").

**(나) 망이 가로챈다.** 클라이언트는 원 서버로 보낸다고 믿는데, 라우터나 호스트의 netfilter가 패킷을 프록시로 돌린다.

- `REDIRECT` 타깃은 목적지 주소를 그 장비 자신의 주소로 바꾼다. NAT의 한 꼴이다(iptables-extensions(8), [11](../11-nat-and-conntrack/2-summary.md)). 프록시는 바뀌기 전의 목적지를 소켓 옵션 `SO_ORIGINAL_DST`로 되찾는다(리눅스 `netfilter_ipv4.h`).
- `TPROXY` 타깃은 주소를 바꾸지 않고 패킷을 로컬 소켓에 넘긴다. 프록시는 듣는 소켓에 `IP_TRANSPARENT`를 켠다(리눅스 `Documentation/networking/tproxy.rst`).
- 가로챈 연결에는 `CONNECT`가 없다. TLS라면 프록시가 클라이언트에게서 받는 것은 원래의 목적지 IP와 SNI다(4절의 "나"). TLS 1.2까지는 서버 인증서도 평문으로 지나가지만 1.3에서는 암호화된다([29](../29-tls-handshake/2-summary.md)). 평문 HTTP라면 `Host` 헤더가 더 있다. ECH로 진짜 SNI가 가려지면 IP와 바깥 SNI의 공개 이름만 남는다. 한 주소가 여러 이름을 받는 서버가 많고(RFC 9849 §1), 공개 이름은 그 뒤의 여러 사이트가 함께 쓰므로, 둘 다 사이트를 가리지 못한다.
- 클라이언트가 프록시의 존재를 모르므로 프록시 인증을 요구할 수 없다. Squid는 `intercept` · `tproxy` 방식의 포트에서 인증이 꺼진다고 적는다(`http_port`의 설명).

### 실험: 같은 환경 변수를 클라이언트마다 다르게 읽는다

앞의 프록시를 띄워 둔다. 대상은 `http://api.allowed.example:18080/`이다. 프록시를 타면 200, 직접 나가면 이름 풀이 실패가 난다. 변수 하나씩만 준다.

(실험, curl 8.5.0 · Python 3.12.3 `urllib.request` · Go 1.27.1 `net/http` · Node.js 18.19.1 `fetch`, 2026-12-24 — 3번 돌려 같은 출력. Go의 오류 문구는 가운데를 `…`로 줄였다)

```text
--- (가) 대문자 HTTP_PROXY 만
curl: (6) Could not resolve host: api.allowed.example
python: 200 via proxy
go: 200 via proxy
node: error: ENOTFOUND
--- (나) 소문자 http_proxy 만
curl: 200 via proxy
python: 200 via proxy
go: 200 via proxy
node: error: ENOTFOUND
--- (다) 소문자 http_proxy + NO_PROXY=allowed.example
curl: (6) Could not resolve host: api.allowed.example
python: error: <urlopen error [Errno -2] Name or service not known>
go: error: Get "http://api.allowed.example:18080/": dial tcp: lookup …: no such host
node: error: ENOTFOUND
--- (라) 대문자 HTTP_PROXY + REQUEST_METHOD=GET (CGI 로 보이는 환경)
curl: (6) Could not resolve host: api.allowed.example
python: error: <urlopen error [Errno -2] Name or service not known>
go: error: Get "http://api.allowed.example:18080/": refusing to use HTTP_PROXY value in CGI environment; see golang.org/s/cgihttpproxy
```

- (가): 같은 변수를 curl과 Node 18은 무시하고 Python과 Go는 따른다. "변수를 넣었다"가 "프록시를 탄다"를 뜻하지 않는다.
- (다): `NO_PROXY`에 도메인을 적으면 그 하위 이름도 직접 나간다. 셋 모두 프록시를 건너뛰어 이름 풀이 실패가 났다.
- (라): Python과 Go는 CGI로 보이는 환경에서 대문자 변수를 따르지 않는다. Go는 조용히 직접 나가지 않고 요청을 거절한다. 이때 소문자 `http_proxy`로 바꿔 줘도 Python은 따르지만 Go는 똑같이 거절했다(1회).
- JDK 21의 `HttpClient`는 두 변수를 다 줘도 프록시를 타지 않았다(`java.net.ConnectException`). `-Dhttp.proxyHost=127.0.0.1 -Dhttp.proxyPort=13128`을 주면 탔고, 그 상태에서 `https://` 요청은 타지 않았다(`https.proxyHost`가 따로다). 같은 날 1회씩.

### 6. 나가는 연결을 허용 목록으로 제한한다 — 두 겹

"밖으로는 허용한 곳만"을 강제하려면 두 겹이 함께 있어야 한다. 한 겹만으로는 성립하지 않는다.

```text
  [앱 프로세스] --(1) 직접 나가는 연결: 방화벽이 막는다 --X--> 인터넷
        |
        +------(2) 프록시로 가는 연결만 허용 ---> [프록시] --(3) 이름 · 포트가 허용 목록에 있으면 ---> 인터넷
                                                            없으면 403
```

- **바깥 겹(네트워크)** — 프록시가 아닌 모든 것의 나가는 연결을 막는다. 48의 기본 거부 정책이다. 이것이 없으면 5절의 실험 (가)처럼 변수를 무시하는 프로그램이 프록시를 그냥 지나친다. 프록시 설정은 부탁이고 방화벽이 강제다.
- **안쪽 겹(프록시)** — 이름과 포트로 허용을 정한다. 방화벽은 IP와 포트만 보는데, 허용하려는 대상은 보통 이름으로 주어지고 그 IP는 바뀐다. 이름이 평문으로 지나가는 자리가 프록시다(4절의 "가").
- 이름을 IP 규칙으로 옮겨 주는 장치도 있다. Cilium의 `toFQDNs`는 DNS 프록시가 본 DNS 응답의 IP를 허용 규칙에 넣는다(Cilium 문서 "DNS based"). 표준 쿠버네티스 NetworkPolicy에는 이름으로 서비스를 가리키는 기능과 TLS에 관한 기능이 없다(쿠버네티스 문서 "What you can't do with network policies").
- 프록시 자신도 통제 대상이다. 프록시는 안쪽 망에 있으므로, 허용 목록에 든 이름이 내부 주소로 풀리면 프록시가 내부로 가는 발판이 된다. 이름을 푼 **뒤의 주소**를 다시 검사해 사설 · 루프백 · 링크 로컬 대역을 거절해야 한다. 이 검사의 까닭과 꼴은 [security/22](../../security/22-ssrf/2-summary.md)의 3절이 다룬다.
- DNS도 나가는 길이다. 앱이 바깥 리졸버에 직접 묻게 두면 질의의 이름에 데이터를 실어 내보낼 수 있다. 앱의 53번 포트는 지정한 리졸버로만 열고, 프록시를 쓰는 앱이라면 이름 풀이가 프록시에서 일어나므로(2절) 앱에는 바깥 DNS가 필요 없다(해석).

## 쓰이는 자료구조·알고리즘

- **이름의 접미사 일치** — 허용 목록과 `NO_PROXY`는 호스트 이름을 점으로 나눈 라벨의 뒤쪽부터 견준다(`allowed.example`이 `api.allowed.example`과 맞는다). 글자 단위로 견주면 `notallowed.example`까지 맞는 구멍이 생긴다. 라벨을 거꾸로 넣은 트라이로 만들 수 있다([08](../08-routing-and-longest-prefix-match/2-summary.md)의 가장 긴 일치와 같은 꼴).
- **연결 추적 표** — `REDIRECT`의 원래 목적지는 conntrack 항목에 남는다. `SO_ORIGINAL_DST`는 소켓의 주소 넷으로 그 항목을 찾아 원래 목적지를 돌려준다(리눅스 `nf_conntrack_proto.c`의 `getorigdst`, [11](../11-nat-and-conntrack/2-summary.md)).
- **처음 맞는 규칙** — Squid의 `ssl_bump`는 규칙을 차례로 보고 처음 맞는 동작을 쓴다("The first matching ssl_bump action wins"). 48의 규칙 평가와 같은 꼴이다.

## 적용 — 풀어나가는 법

### 1. 증상에서 프록시 원인으로

아래 표는 프록시가 낀 환경에서 보이는 증상과 먼저 볼 곳을 잇는다.

| 증상 | 뜻 | 볼 곳 |
|---|---|---|
| `curl: (56) CONNECT tunnel failed, response 403` | 프록시가 터널을 거절했다 | 프록시의 허용 목록(이름 · 포트) |
| 응답이 `407` | 프록시 인증이 필요하다 | `Proxy-Authorization`, 프록시 URL의 계정 |
| `http://`만 `403`인데 본문이 프록시의 것이다 | 프록시가 만든 응답이다 | 응답의 `Via` · 본문 · 프록시 로그 |
| 어떤 프로그램만 연결 타임아웃 | 그 프로그램이 프록시를 타지 않는다 | 5절의 변수 읽는 법, 방화벽의 drop(48) |
| 사내 이름만 프록시의 오류 응답 | 사내 호출이 프록시로 갔다 | `NO_PROXY` |
| 인증서 검증 실패, 발급자가 낯설다 | TLS를 끊어 읽는 프록시가 있다 | 신뢰 목록의 사내 CA(4절 "다") |

### 2. 명령으로 확인

```bash
env | grep -i _proxy                                   # 이 프로세스가 물려받은 변수 (대소문자 둘 다 본다)
curl -sv -x http://proxy.example:3128 https://example.com/ -o /dev/null 2>&1 | grep -E 'CONNECT|< HTTP|issuer'
                                                       # CONNECT 의 응답 줄과, 인증서 발급자(사내 CA 면 TLS 를 끊어 읽는다)
curl -s -o /dev/null -w '%{http_connect} %{http_code}\n' -x http://proxy.example:3128 https://example.com/
                                                       # 앞 = 프록시의 CONNECT 응답, 뒤 = 원 서버의 응답
curl -s --noproxy '*' -m 5 https://example.com/ -o /dev/null; echo $?   # 프록시 없이 직접 나가지는가 (막혀 있어야 한다)
ss -tnp | grep 3128                                    # 프록시로 가는 연결이 실제로 있는가
```

- 통제를 확인할 때는 "프록시로 되는가"보다 "프록시 없이 안 되는가"를 먼저 본다. 넷째 줄이 성공하면 바깥 겹이 없는 것이다.
- `%{http_connect}`와 `%{http_code}`를 나눠 보면 거절한 쪽이 프록시인지 원 서버인지 갈린다(3절 실험의 (4): `connect_code=403`, `status=000`).

### 3. 나가는 길을 허용 목록으로 바꾸는 차례

쉬운 예부터. 지금 어디로 나가는지 모르는 채로 문을 잠그면 서비스가 멎는다. 그래서 차례는 "먼저 본다, 그다음 막는다"다.

1. 프록시를 세우고 **모두 허용 + 기록**으로 둔다. 앱이 프록시를 타게 한다(5절의 "가").
2. 프록시 로그에서 나가는 호스트 · 포트의 목록을 모은다. 직접 나가는 연결은 방화벽의 로그 규칙으로 따로 센다. 프록시를 타지 않는 프로그램이 여기서 드러난다.
3. 프록시의 허용 목록을 그 목록으로 채우고 나머지를 `403`으로 돌린다. `CONNECT`는 포트 443으로 제한한다.
4. 방화벽에서 프록시가 아닌 것의 나가는 연결을 막는다. drop보다 reject가 낫다. 빠뜨린 호출이 타임아웃이 아니라 즉시 실패로 드러난다(48의 4절).
5. 프록시가 푼 주소가 내부 대역이면 거절하게 한다(6절).

같은 호스트 안에서 바깥 겹을 만드는 nftables 뼈대는 아래와 같다. 프록시가 `proxy` 계정으로 돈다고 둔다. 이 PC에서 돌리지 않았다(권한이 필요하다). nft(8)의 문법을 따라 적은 것이다. 그대로 쓰면 빠지는 것이 있다. 프록시가 이름 풀이를 같은 호스트의 리졸버 프로세스에 맡기면 그 계정이 밖으로 묻는 것도 막히고, IPv6에서는 커널이 보내는 이웃 탐색도 막힌다([57](../57-ipv6-operations/2-summary.md)). 필요한 것을 따로 연다(해석).

```text
table inet egress {
  chain out {
    type filter hook output priority 0; policy drop;
    oif "lo" accept                           # 앱 -> 같은 호스트의 프록시
    ct state established,related accept
    meta skuid "proxy" accept                 # 프록시 프로세스만 밖으로 나간다
    reject
  }
}
```

### 4. 코드 — 프록시를 명시한다 (Java 21)

환경 변수에 기대지 않고 코드나 실행 옵션으로 프록시를 정하면 5절의 차이가 사라진다. 아래는 3절 실험의 끝에 쓴 JDK 코드에서 뼈대만 옮긴 것이다(로그 줄은 덧붙였다).

```java
HttpClient client = HttpClient.newBuilder()
        .connectTimeout(Duration.ofSeconds(5))
        .proxy(ProxySelector.of(new InetSocketAddress("127.0.0.1", 13128)))   // http · https 모두 이 프록시로
        .build();
try {
    HttpResponse<String> response = client.send(
            HttpRequest.newBuilder(URI.create("https://evil.example:18443/")).build(),
            HttpResponse.BodyHandlers.ofString());
    log.info("status={}", response.statusCode());      // http:// 의 거절은 여기로 온다 (403)
} catch (IOException e) {
    log.warn("프록시가 터널을 거절했거나 연결이 끊겼다: {}", e.getMessage(), e);   // "Tunnel failed, got: 403"
}
```

- 프록시의 거절이 `http://`에서는 응답으로, `https://`에서는 예외로 온다. 둘을 같은 "나가는 호출 거절"로 기록하게 맞춘다.
- 사내 호출까지 이 클라이언트로 보내면 프록시로 간다. 사내용 클라이언트를 따로 두거나 `ProxySelector`를 직접 구현해 가른다.

## 장애 시나리오와 대처

### 1. 프록시 변수를 넣은 뒤 사내 호출이 깨진다

- **현상**: 바깥 호출을 프록시로 돌리려고 컨테이너에 `HTTPS_PROXY`를 넣었다. 그 뒤 같은 망의 다른 서비스나 메타데이터 주소로 가는 호출이 실패한다.
- **보이는 형태**: 사내 이름에 프록시가 만든 오류 응답이 온다. 허용 목록에 없으면 `403`이고, 프록시가 그 이름을 풀지 못하거나 닿지 못하면 프록시가 정한 5xx다. HTTPS면 `CONNECT tunnel failed, response 403` 꼴이다. 프록시 로그에 사내 이름이 찍힌다.
- **원인**: `NO_PROXY`가 비어 있어 모든 요청이 프록시로 간다. 5절 실험 (다)의 반대 경우다. `NO_PROXY`의 표기도 구현마다 다르다. curl은 7.86.0부터 CIDR을 받고, Go는 점으로 시작하는 이름을 하위 도메인에만 맞춘다(`httpproxy`의 주석).
- **대처**
  - `NO_PROXY`에 사내 도메인 · 클러스터 내부 이름 · `localhost`를 적는다. 대소문자 두 이름으로 같은 값을 넣는다.
  - CIDR 표기에만 기대지 않는다. 받지 않는 판이 있다(curl 7.86.0 앞). 이름으로도 적는다.
  - 프록시 로그에 사내 이름이 보이면 이 장애다(적용 1).

### 2. 어떤 프로그램만 바깥 호출이 타임아웃이다

- **현상**: 방화벽으로 직접 나가는 길을 막고 프록시 변수를 넣었다. `curl`로는 되는데 앱의 바깥 호출은 수 초에서 수 분 뒤 실패한다.
- **보이는 형태**: 연결 타임아웃(`ETIMEDOUT` · `Connect timed out`). 프록시 로그에는 그 호출이 없다. 방화벽이 reject면 즉시 `ECONNREFUSED`류다.
- **원인**: 그 런타임이 변수를 읽지 않는다(5절 실험: Node 18의 `fetch`, JDK). 또는 대문자 `HTTP_PROXY`만 넣었다(curl). 직접 나가려던 연결을 방화벽이 버린다.
- **대처**
  - 런타임의 방식으로 프록시를 준다(JDK는 `-Dhttps.proxyHost`, Node는 지원하는 판에서 `NODE_USE_ENV_PROXY=1`, 아니면 코드에서 명시 — 적용 4).
  - 변수는 대소문자 둘 다 넣는다.
  - 방화벽을 reject로 두면 이 장애가 타임아웃이 아니라 즉시 실패로 드러난다.

### 3. 프록시 뒤에서 인증서 검증이 실패한다

- **현상**: 사무실 망이나 CI 러너에서만 HTTPS 호출이 인증서 오류로 실패한다. 같은 호출이 다른 망에서는 된다.
- **보이는 형태**: Java는 `SSLHandshakeException: PKIX path building failed … unable to find valid certification path to requested target`(이 PC에서 신뢰 목록에 없는 CA가 발급한 인증서를 만났을 때 받은 문구다). curl은 종료 코드 60(`SSL certificate problem: unable to get local issuer certificate`). 인증서의 발급자가 공인 CA가 아니라 사내 CA다.
- **원인**: 프록시가 TLS를 끊어 읽으며 흉내 낸 인증서를 내민다(4절의 "다"). OS의 신뢰 목록에는 사내 CA가 있어도, 런타임이나 컨테이너 이미지가 자기 신뢰 목록을 따로 쓰면 거기에는 없다.
- **대처**
  - 발급자를 먼저 본다(적용 2의 둘째 줄). 사내 CA면 이 장애다.
  - 그 런타임의 신뢰 목록에 사내 CA를 넣는다. 검증을 끄지 않는다. 끄면 프록시가 아닌 공격자의 인증서도 받는다.
  - 인증서를 고정(pinning)한 클라이언트는 넣어도 실패한다. 그 대상은 프록시에서 끊어 읽지 않게 뺀다(`splice`).

### 4. 프록시의 CONNECT가 내부망으로 가는 발판이 된다

- **현상**: 바깥용으로 세운 프록시를 거쳐 내부 관리 포트나 메타데이터 주소에 닿은 기록이 나온다. 또는 프록시가 메일을 중계한 것으로 신고된다.
- **보이는 형태**: 프록시 로그에 `CONNECT <내부 주소>:22`나 `:25` 같은 줄이 `200`으로 남아 있다.
- **원인**: `CONNECT`의 대상과 포트를 제한하지 않았다. `CONNECT`는 임의의 TCP를 잇는다(4절 실험의 5'). 프록시는 안쪽 망에 있으므로 클라이언트가 직접 닿지 못하는 주소에도 닿는다. 이름 허용 목록만 두고 푼 주소를 검사하지 않으면, 허용된 이름이 내부 주소로 풀릴 때 같은 일이 생긴다.
- **대처**
  - `CONNECT`를 443으로 제한한다(Squid의 기본 설정이 이것이다). 이름 허용 목록을 둔다.
  - 푼 주소가 사설 · 루프백 · 링크 로컬이면 거절한다(security/22).
  - 프록시를 듣는 주소와 접속을 허용할 출발지를 좁힌다. 인터넷에서 닿는 프록시는 열린 중계기가 된다.

### 5. 허용한 이름의 터널로 허용하지 않은 곳에 닿는다

- **현상**: 허용 목록에는 공용 클라우드 저장소의 이름 하나뿐인데, 그 길로 데이터가 낯선 계정으로 나갔다.
- **보이는 형태**: 프록시 로그는 허용된 이름으로의 `CONNECT`뿐이라 정상으로 보인다. 바이트 수만 평소보다 크다.
- **원인**: 프록시는 이름까지만 본다(4절의 "가"). 그 이름 뒤에 여러 사용자의 공간이 있으면, 이름이 같아도 가는 곳은 경로나 `Host`가 정한다. 4절 실험의 (6)이 같은 원리다.
- **대처**
  - 허용 목록을 좁은 이름으로 적는다. 사용자마다 따로 주는 하위 도메인이 있으면 그것으로, 와일드카드는 피한다.
  - 경로까지 가려야 하는 대상만 TLS를 끊어 읽는다. 끊어 읽는 범위가 넓을수록 장애 3과 프록시가 갖는 평문이 함께 커진다.
  - 터널마다의 바이트 수를 기록해 평소와 견준다. 내용은 못 봐도 양은 보인다(3절 실험의 프록시 기록).

## 핵심 문장

- 포워드 프록시는 클라이언트가 고른 중개자다. 리버스 프록시는 서버 쪽이 세웠고, 가로채는 프록시는 클라이언트가 모른다.
- 평문 HTTP는 요청 줄에 완전한 URI를 적어 보내고 프록시가 전부 읽는다. HTTPS는 `CONNECT host:port`로 터널을 파고, 프록시는 그 한 줄과 바이트 수만 본다.
- `CONNECT`는 임의의 TCP를 잇는다. 포트와 대상을 제한하지 않은 프록시는 내부망으로 가는 발판이다.
- HTTPS의 목적지 이름은 `CONNECT` · SNI · `Host` 세 곳에 적히고, 프록시가 어디까지 보느냐가 통제의 정밀도와 비용을 함께 정한다.
- 프록시 환경 변수는 표준이 아니라 관례다. 프로그램마다 읽는 법이 달라, 변수를 넣은 것과 프록시를 타는 것은 다르다.
- 나가는 연결의 허용 목록은 두 겹이다. 방화벽이 프록시 밖의 길을 막고, 프록시가 이름으로 고른다. 한 겹만으로는 강제되지 않는다.

## 관련 주제·근거

- 선행
  - [33-http-semantics](../33-http-semantics/2-summary.md) — 메서드 표의 `CONNECT`, `Host`, 상태 코드.
  - [46-load-balancers-and-proxies](../46-load-balancers-and-proxies/2-summary.md) — 리버스 프록시, 프록시의 두 연결, `X-Forwarded-For`.
- 후속·연결
  - [47-cdn-and-edge](../47-cdn-and-edge/2-summary.md) — 읽는 차례의 다음. [48-firewalls-and-network-policy](../48-firewalls-and-network-policy/2-summary.md) — 기본 거부, drop과 reject, NetworkPolicy의 egress.
  - [11-nat-and-conntrack](../11-nat-and-conntrack/2-summary.md) — `REDIRECT`와 연결 추적. [29-tls-handshake](../29-tls-handshake/2-summary.md) — ClientHello. [30-x509-and-chain-validation](../30-x509-and-chain-validation/2-summary.md) — 신뢰 목록. [34-http-caching](../34-http-caching/2-summary.md) — 공유 캐시. [54-ssh-protocol-and-tunnels](../54-ssh-protocol-and-tunnels/2-summary.md) — SOCKS를 여는 `-D`. [59-dns-security-and-private-dns](../59-dns-security-and-private-dns/2-summary.md) — 리졸버를 건너뛰는 DNS.
  - [security/22-ssrf](../../security/22-ssrf/2-summary.md) — 푼 주소의 검사, 메타데이터 주소. [ai-engineering/32-agent-sandboxing-permissions-and-identity](../../ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md) — 에이전트의 나가는 길을 프록시로 묶기.
- 표준
  - RFC 9110 "HTTP Semantics" §3.7(중개자 · 가로채는 프록시) · §7.6.3(Via) · §9.3.6(CONNECT) · §11.7(프록시 인증) · §15.5.8(407) <https://www.rfc-editor.org/rfc/rfc9110.html>
  - RFC 9112 "HTTP/1.1" §3.2.2(absolute-form) · §3.2.3(authority-form) <https://www.rfc-editor.org/rfc/rfc9112.html> · RFC 9113 "HTTP/2" §8.5 <https://www.rfc-editor.org/rfc/rfc9113.html> · RFC 9114 "HTTP/3" §4.4 <https://www.rfc-editor.org/rfc/rfc9114.html> · RFC 9298 "Proxying UDP in HTTP" 초록 <https://www.rfc-editor.org/rfc/rfc9298.html>
  - RFC 3040 "Internet Web Replication and Caching Taxonomy" §2.1 · §2.5(interception proxy) <https://www.rfc-editor.org/rfc/rfc3040.html> · RFC 1928 "SOCKS Protocol Version 5" §4 <https://www.rfc-editor.org/rfc/rfc1928.html>
  - RFC 6066 "TLS Extensions: Extension Definitions" §3 · §11.1 <https://www.rfc-editor.org/rfc/rfc6066.html> · RFC 9849 "TLS Encrypted Client Hello"(2026-03) §1 · §6.1 · §8.2 <https://www.rfc-editor.org/rfc/rfc9849.html>
- 구현의 문서 · 소스(2026-12-24에 받은 것)
  - curl(1) ENVIRONMENT · `--proxy` · `--noproxy` · `--proxytunnel` <https://github.com/curl/curl/tree/master/docs/cmdline-opts> · libcurl-env(3) <https://github.com/curl/curl/blob/master/docs/libcurl/libcurl-env.md>
  - Go 1.27.1 `net/http` `ProxyFromEnvironment`의 문서 주석 <https://github.com/golang/go/blob/go1.27.1/src/net/http/transport.go> · `golang.org/x/net/http/httpproxy` <https://github.com/golang/net/blob/master/http/httpproxy/proxy.go>
  - Python 3.12 `urllib.request` — `getproxies` · `ProxyHandler` <https://docs.python.org/3.12/library/urllib.request.html> · Node.js CLI 문서 `NODE_USE_ENV_PROXY=1` · `--use-env-proxy`(main, v18.19.1의 같은 문서에는 없다) <https://github.com/nodejs/node/blob/main/doc/api/cli.md> · JDK 21 "Networking Properties" <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/doc-files/net-properties.html>
  - Squid `cf.data.pre`(설정 문서의 원본, master) — `acl SSL_ports` · `http_access deny CONNECT !SSL_ports` · `ssl_bump`의 `splice` · `peek` · `bump` · `ssl::server_name` · `http_port`의 `intercept` · `tproxy` <https://github.com/squid-cache/squid/blob/master/src/cf.data.pre>
  - 리눅스 `Documentation/networking/tproxy.rst` <https://github.com/torvalds/linux/blob/master/Documentation/networking/tproxy.rst> · `include/uapi/linux/netfilter_ipv4.h`(`SO_ORIGINAL_DST`) <https://github.com/torvalds/linux/blob/master/include/uapi/linux/netfilter_ipv4.h> · `net/netfilter/nf_conntrack_proto.c`(`getorigdst`) <https://github.com/torvalds/linux/blob/master/net/netfilter/nf_conntrack_proto.c> · iptables-extensions(8) `REDIRECT` · nft(8) `meta skuid`(이 PC의 매뉴얼)
  - Cilium 문서 "DNS based"(`toFQDNs`) <https://github.com/cilium/cilium/blob/main/Documentation/security/policy/layer3.rst> · 쿠버네티스 문서 "Network Policies"의 "What you can't do with network policies" <https://kubernetes.io/docs/concepts/services-networking/network-policies/>
- 실험 목록
  - Python으로 짠 포워드 프록시(허용 목록 · `CONNECT` · SNI 읽기)와 원 서버(HTTP · HTTPS · 배너 포트)를 루프백에 띄우고 curl 8.5.0과 OpenBSD netcat으로 일곱 가지 요청을 보냄 — Linux 7.0.0, 3회 같은 출력(2026-12-24). 프록시의 포트 검사를 끈 것과 SNI를 견주게 한 것은 2회.
  - 같은 프록시에 curl · Python 3.12.3 · Go 1.27.1 · Node.js 18.19.1로 환경 변수 네 조합을 줌 — 3회 같은 출력(2026-12-24). JDK 21.0.5 `HttpClient`로 환경 변수 · 시스템 속성 · 코드의 세 방식과 거절 두 가지를 봄 — 1회.
  - 돌리지 않은 것: `REDIRECT` · `TPROXY`로 가로채는 구성과 `SO_ORIGINAL_DST`, nftables로 프록시 밖의 길을 막는 규칙(권한이 필요하다), Squid와 그 `ssl_bump`, TLS를 끊어 읽는 프록시, ECH를 쓰는 클라이언트, HTTP/2 · HTTP/3의 `CONNECT`, SOCKS, Cilium의 `toFQDNs`. 이 부분은 표준과 구현의 문서 · 소스에서 옮겼다.
