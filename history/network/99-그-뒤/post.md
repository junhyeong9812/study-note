# 네트워크 — 그 뒤 (2026-12-22 기준)

> 이 편은 2026-09-20 에 처음 썼고 2026-12-10 · 2026-12-22 에 이어 썼다.\
> 2026-12-22 에 이은 자리는 **「2026-12-10 뒤」** 라고 표시했다 — 그 표시가 없는 문장은 2026-12-10 판 그대로다.\
> 이어 쓴 자리는 소제목·표의 열·문단 머리에 **「2026-09-20 뒤」** 라고 표시했다. 표시가 없는 문장은 2026-09-20 판 그대로이고, 그 뒤 사실이 바뀐 문장과 기준일·간격·이어 읽을 자리를 말하는 문장만 고쳤다.\
> 「**정정(2026-12-10)**」은 그날 이미 틀렸거나 낡은 문장을 고친 자리, 「**보충(2026-12-10)**」은 틀리지 않았지만 빠뜨린 사실을 더한 자리다.

## 원본이 멈춘 자리

원본 6편에서 **연도가 붙은 마지막 사건**은 06편의 이 줄이다.

> 2021년 5월 QUIC 전송(RFC 9000), **2022년 6월 HTTP/3(RFC 9114)·QPACK 표준화**.
> — `~/project/network-history/06-현대-네트워킹.md` 5절

다른 편의 마지막 사건도 그보다 앞이다.

| 편 | 원문이 다루는 마지막 사건 |
|----|--------------------------|
| 02 프로토콜 스택 | TCP 혼잡 제어 계보(Reno → CUBIC → BBR) |
| 03 주소·DNS·라우팅 | IPv4 고갈(2011) 이후의 IPv6 전환·BGP·애니캐스트 |
| 04 네트워크 보안 | NIST SP 800-207 제로트러스트 아키텍처(2020) |
| 05 응용 프로토콜 | gRPC(2015) · JSON RFC 8259(2017) |
| 06 현대 네트워킹 | **HTTP/3 RFC 9114(2022-06)**, 그리고 "다음 진화"로만 언급된 eBPF 기반 사이드카리스 메시 |

그래서 이 문서가 메우는 간격은 **2022년 6월 ~ 2026년 12월 10일, 약 4년 6개월**이다(첫 판은 2026-09-20 까지를 다뤘고, 9절부터가 그 뒤를 이어 쓴 부분이다).

한 가지 미리 못 박아 둘 것이 있다.\
아래에 나오는 **RFC가 발행됐다는 말은 "널리 쓰인다"는 뜻이 아니다.**\
IETF의 RFC 발행은 *명세가 합의됐다*는 사건이고, 실제 배포는 별개로 측정해야 하는 문제다.\
이 문서는 둘을 나눠 적었다 — 명세는 RFC 번호와 상태로, 배포는 그 수치를 잰 출처와 조건으로.\
그리고 RFC의 **상태**는 rfc-editor의 info 페이지가 표시하는 성숙도 등급(**Proposed Standard** · **Internet Standard** · **Best Current Practice**)으로 통일해 적는다.\
RFC 본문에 적힌 "Internet Standards Track"과 이 등급은 서로 다른 층위의 이름이다 — 앞은 **트랙 이름**, 뒤는 **그 트랙 안에서의 성숙도 단계**다.\
두 말이 섞이면 초보자는 다른 등급으로 읽게 되므로, 이 문서는 **성숙도 쪽으로 통일**한다.

## 그 뒤 무슨 일이 있었나

### 1. TCP가 41년 만에 문서를 갈아입었다 (2022-08)

원본 02편은 TCP를 **RFC 793(1981)** 기준으로 설명한다.\
그 RFC 793이 **2022년 8월 RFC 9293으로 대체**됐다.

- 상태: **Internet Standard (STD 7)** — 표준 등급 자체는 그대로다.
- RFC 9293은 RFC 793과 그 뒤 40년간 793을 고쳐 온 RFC들(879·2873·6093·6429·6528·6691)을 **한 문서로 합쳤다**.
- 1절(Purpose and Scope)의 표현: *"The purpose of this document is to bring together all of the IETF Standards Track changes and other clarifications that have been made to the base TCP functional specification (RFC 793) and to unify them into an updated version of the specification."*

> **주의해서 읽을 것.**\
> 이것은 **TCP가 바뀐 사건이 아니라, TCP를 적어 둔 종이가 정리된 사건**이다.\
> 3-way 핸드셰이크도 혼잡 제어도 달라지지 않았다.\
> 「보충(2026-12-10)」 혼잡 제어에 대해서는 RFC 793에 없던 구현 설명이 RFC 9293 본문(3.8.2절)에 새로 들어갔다. 5절은 그 설명을 이 주제의 IETF BCP · 표준 트랙 문서들과 흔한 구현의 현재 상태를 바탕으로 더했다고 적고, 3.8.2절은 slow start · congestion avoidance 같은 알고리즘의 구현을 RFC 1122가 이미 요구했으며 RFC 5681 · 6298이 표준 트랙의 기본 알고리즘을 적는다고 밝힌다 — 이미 요구되던 것을 TCP의 정본에 함께 적은 것이다.\
> 초록은 또 SYN-RECEIVED 상태에서 리셋(RST)을 처리하는 법에 작은 명확화를 더했다고 적는다(RFC 5961 갱신) — 세 번 오가는 연결 수립 절차 자체는 그대로다.\
> 그래도 "TCP의 정본이 무엇이냐"를 물을 때 오늘의 답은 RFC 793이 아니라 **RFC 9293**이다.

### 2. QUIC 계열이 가족을 늘렸다

원본 06편은 QUIC을 RFC 9000 하나로 다룬다.\
그 뒤 QUIC 위에 얹히는 명세들이 줄줄이 나왔다.

| RFC | 제목 | 상태 | 발행 |
|-----|------|------|------|
| RFC 9369 | QUIC Version 2 | Proposed Standard | 2023-05 |
| RFC 9484 | Proxying IP in HTTP | Proposed Standard | 2023-10 |

- **RFC 9369(QUIC v2)** 는 기능을 더한 버전이 아니다.\
  버전 협상이 실제로 동작하는지 확인하고, 중간 장비가 "QUIC v1의 바이트 모양"에 굳어 버리는 것(**ossification**)을 막으려고 만든 **거의 같은 내용의 다른 버전**이다.
- **RFC 9484(Proxying IP in HTTP)** 는 HTTP 위로 **임의의 IP 패킷**을 터널링한다.\
  초록의 표현: UDP 프록시와 비슷하지만 *"allows transmitting arbitrary IP packets"*.\
  1절은 **기존 방식의 한계**를 이렇게 적는다 — CONNECT는 TCP 터널을, 그와 비슷한 UDP용 방식(RFC 9484가 참조하는 RFC 9298)은 UDP를 만들지만, *"these mechanisms cannot tunnel other IP protocols [IANA-PN] nor convey fields of the IP header."*\
  1절은 또 *"This protocol supports all existing versions of HTTP by using HTTP Datagrams"* 라고 적는다 — HTTP/2·HTTP/3·HTTP/1.x에서 모두 동작한다.

> RFC 9484가 서 있는 자리를 원본 06편의 말로 옮기면 이렇다.\
> 4절의 VPN·오버레이가 하던 일(IP 패킷을 남의 망 위로 실어 나르기)을 **HTTP 연결 위에서** 한다.\
> 즉 HTTP가 응용 프로토콜에서 **터널 전송 수단**으로도 쓰이게 됐다.

### 3. TLS의 정본이 RFC 8446에서 RFC 9846으로 옮겼다 (2026-07)

원본 04편은 TLS 1.3을 **RFC 8446(2018)** 으로 적는다.\
그 자리가 2026년에 바뀌었다.

- **RFC 9846 — The Transport Layer Security (TLS) Protocol Version 1.3**, **Proposed Standard**, **2026년 7월**.
- 헤더의 `Obsoletes:` 줄: **5077, 5246, 6961, 7627, 8422, 8446**.
- 즉 TLS 1.3의 원래 명세(8446)뿐 아니라 **TLS 1.2의 명세(RFC 5246)까지 함께 obsolete 처리**됐다.

> **여기서 흔한 오해 하나를 끊어 두자.**\
> "RFC 5246이 obsolete 됐다"는 **TLS 1.2가 금지됐다는 뜻이 아니다.**\
> obsolete 는 *그 문서가 더 이상 최신 정본이 아니다*라는 문서 상태 표시다.\
> 실제로 TLS 1.0·1.1을 **금지**한 것은 별도의 **RFC 8996**(Best Current Practice, BCP 195, 2021년 3월)이고, 그것은 원본이 멈춘 시점 이전의 일이다.\
> RFC 8996은 4절 *"TLS 1.0 MUST NOT be used."* · 5절 *"TLS 1.1 MUST NOT be used."* 라고 적는다.

### 4. 포스트 양자 암호가 초안에서 RFC가 됐다 (2026-08)

원본 04편의 공개키 이야기는 Diffie–Hellman·RSA·타원곡선에서 끝난다.\
그 뒤 양자 컴퓨터를 가정한 **키 합의 방식**이 TLS 표준 트랙에 들어왔다.

- **RFC 10024 — Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3**, **Proposed Standard**, **2026년 8월**.
- 정의한 것은 세 가지 **하이브리드** 방식 — `X25519MLKEM768` · `SecP256r1MLKEM768` · `SecP384r1MLKEM1024`.
- 초록의 표현: 격자 기반 **ML-KEM**(Module-Lattice-Based Key Encapsulation Mechanism)을 **ECDHE**(기존 타원곡선 키 교환)와 **결합**한다.

> **"하이브리드"가 핵심이다.**\
> 새 방식이 기존 방식을 *대체*한 것이 아니라, 둘을 **같이** 써서 **어느 한쪽이 깨져도 나머지가 버티게** 한 설계다.\
> 명세가 그렇게 적고 있으므로(post-quantum **과** ECDHE의 결합), "이제 TLS가 양자내성이 됐다"로 읽으면 안 된다.

### 5. ECH — SNI 평문 노출이 표준으로 막혔다 (2026-03)

원본 04편은 TLS 핸드셰이크에서 무엇이 감춰지고 무엇이 드러나는지를 다루지만, **SNI**(어느 호스트에 접속하는지 알려 주는 평문 필드) 문제의 해법까지는 가지 않는다.

- **RFC 9849 — TLS Encrypted Client Hello**, **Proposed Standard**, **2026년 3월**.
- 하는 일: 클라이언트가 **ClientHello 자체를 서버의 공개키로 암호화**해서, **SNI·ALPN** 같은 필드를 망 관찰자로부터 가린다.
- **1절(Introduction)** 이 밝히는 한계: 같은 TLS 설정을 공유하는 서버들이 하나의 **익명 집합(anonymity set)** 을 이룬다.\
  1절의 표현 — *"Usage of this mechanism reveals that a client is connecting to a particular service provider, but does not reveal which server from the anonymity set terminates the connection."*

> 이 절은 원본 06편 5절의 "미들박스의 실명(失明)"과 같은 방향의 사건이다.\
> QUIC이 전송 헤더를 가렸다면, ECH는 **TLS 핸드셰이크에 마지막으로 남아 있던 평문 단서**를 가린다.\
> 다만 익명 집합이 작으면 가려지는 정도도 작다 — **10.1절**이 직접 그렇게 적는다.\
> 10.1절의 예: 서버가 이름마다 다른 ECHConfig를 쓰면 *"each anonymity set has size k = 1"* 이 된다.

### 6. DNS가 "접속 방법"까지 알려 주기 시작했다 (2023-11)

원본 03편의 DNS는 **이름 → 주소** 변환기다.\
RFC 9460은 여기에 **접속 조건**을 얹었다.

- **RFC 9460 — Service Binding and Parameter Specification via the DNS (SVCB and HTTPS Resource Records)**, **Proposed Standard**, **2023년 11월**.
- 새 레코드 종류 **SVCB**·**HTTPS** 를 정의한다.
- 클라이언트가 연결을 맺기 **전에** 어떤 프로토콜(예: HTTP/2·HTTP/3)로 붙을 수 있는지, 어떤 포트를 쓰는지를 **DNS 조회 한 번으로** 알 수 있게 한다.
- **암호화 키는 RFC 9460이 정의하지 않았다.** 초록은 이를 확장 여지로만 적고(*"extensible to support future uses (such as keys for encrypting the TLS ClientHello)"*), `ech` SvcParamKey는 레지스트리에 **RESERVED**로만 올려 두었다.
- 두 모드 — **AliasMode**(다른 엔드포인트로 위임)와 **ServiceMode**(엔드포인트별 파라미터 제공).

> 이 레코드가 5절의 ECH와 맞물린다.\
> ECH가 쓰려면 클라이언트가 **접속 전에** 서버의 공개키를 알아야 하는데, 그 키를 나르는 자리가 HTTPS 레코드다.\
> 다만 **그 자리를 실제로 정의한 것은 RFC 9460이 아니라 RFC 9848**(Bootstrapping TLS Encrypted ClientHello with DNS Service Bindings, Proposed Standard, 2026년 3월)이다.\
> RFC 9848은 1절에서 이 SvcParam이 *"intended to serve as the primary bootstrap mechanism for ECH"* 라고 적는다.\
> 3절(SvcParam for ECH Configuration)은 *"SvcParamKey conveys the ECH configuration of an alternative endpoint"* 라고 정의한다.\
> 원본 03편이 "DNS는 전화번호부"라고 설명한 그 전화번호부가, **번호와 함께 통화 조건까지 적은 장부**가 된 셈이다.

### 7. HTTP/2의 다중화가 공격 표면이 됐다 — Rapid Reset (2023-10)

원본 06편은 HTTP/2의 다중화를 **문제(HoL 블로킹)를 가진 해법**으로 설명한다.\
2023년 가을, 그 다중화가 **가용성 공격의 도구**로 쓰였다.

- Cloudflare가 **2023년 10월 10일** 기술 분석을 공개했다(CVE-2023-44487, 통칭 **HTTP/2 Rapid Reset**).
- 메커니즘: 클라이언트는 `RST_STREAM` 프레임으로 스트림 하나를 취소할 수 있다.\
  Cloudflare의 설명 — *"When a client cancels a stream, it instantly gets the ability to open another stream in its place and can send another request immediately."*
- 공격은 **요청을 보내자마자 즉시 취소하기를 반복**해, 서버가 취소 처리를 따라잡지 못하게 만든다.\
  Cloudflare의 표현 — 서버가 `RST_STREAM`을 *"tear down state quickly enough"* 하지 못하고 *"any kind of delay or lag in tidying up"* 이 생길 때 문제가 된다.
- 규모: Cloudflare가 자사 네트워크에서 관측한 정점이 **초당 약 2억 100만 요청(201 million requests per second)**, 이전 자사 최고 기록의 약 3배였다고 적는다.

> **수치를 읽을 때의 조건.**\
> 이 숫자는 **Cloudflare가 자사 네트워크에서 관측해 2023년 10월 10일에 공개한 값**이고, "인터넷 전체"의 값이 아니다.\
> 다른 사업자가 같은 공격에 대해 내놓은 수치가 있다면, 그것은 **그 사업자의 망에서 잰 별개의 값**이다 — 서로 더하거나 곧바로 비교할 수 있는 값이 아니다.

> 원본 04편의 DDoS 절과 이어 읽을 자리다.\
> 04편이 다룬 DDoS는 주로 **대역폭**을 채우는 공격이었는데, Rapid Reset은 대역폭이 아니라 **요청 처리 상태**를 고갈시킨다.\
> Cloudflare는 이 공격에 쓰인 봇넷이 *"merely 20,000 machines"* 규모였다고 적는다 — 적은 자원으로 큰 부하를 만드는 **비대칭**이 이 공격의 성격이다.

### 8. 사이드카가 선택 사항이 됐다 — 서비스 메시의 데이터 평면 교체

원본 06편 6절은 서비스 메시를 **"Pod마다 Envoy 사이드카"** 모델로 설명하고, 그 비용(메모리·지연 홉) 때문에 *"eBPF·사이드카리스(ambient) 메시로의 다음 진화"* 가 올 것이라고 적는다.\
그 "다음"이 실제로 왔다.

| 사건 | 날짜 | 무엇 |
|------|------|------|
| Cilium, CNCF **Graduated** 승격 | 2023-10-11 | eBPF 기반 네트워킹·보안·관측 프로젝트가 인큐베이팅을 졸업 |
| Kubernetes **Gateway API v1.0** GA | 2023-10-31 | `Gateway`·`GatewayClass`·`HTTPRoute`가 v1으로 승격 |
| Istio **ambient 모드** GA | 2024-11-07 | Istio v1.24에서 `ztunnel`·waypoint·API가 **Stable** 선언 |

- CNCF는 Cilium을 *"an eBPF-powered open source, cloud native solution for providing, securing, and observing network connectivity between workloads"* 로 소개하며, 이 프로젝트가 *"pioneered sidecarless service mesh"* 했다고 적는다.
- Istio 측 표현: *"Istio's ambient data plane mode has reached General Availability, with the ztunnel, waypoints and APIs being marked as Stable by the Istio TOC."* — 그리고 *"Stable status in 1.24 indicates the features of ambient mode are now fully ready for broad production workloads."*
- Gateway API v1.0 발표문의 표현: *"This API version denotes a high level of confidence in the API surface and provides guarantees of backwards compatibility."*

> **"사이드카가 없어졌다"로 읽으면 안 된다.**\
> Istio가 GA 선언한 것은 **ambient 라는 또 하나의 데이터 평면 모드**이고, 사이드카 모드는 그대로 남아 있다.\
> 「보충(2026-12-10)」 이 말의 근거는 2024-11-07 발표의 문장이다 — *"You can continue to use sidecars, and they will remain fully supported."*\
> 출처가 말하는 것은 *"ambient 모드가 프로덕션에 쓸 만큼 안정됐다"* 까지다.

### 9. 2026-09-20 뒤 — QUIC 멀티패스가 RFC가 됐다 (2026-11)

2026-09-20 판의 「아직 안 끝난 것」 표 첫 줄(RFC Editor 큐에 있던 `draft-ietf-quic-multipath-21`)이 RFC로 나왔다.

- **RFC 10069 — Managing Multiple Paths for a QUIC Connection**, **Proposed Standard**, **2026년 11월**(rfc-editor 의 표기는 월까지다).\
  데이터트래커의 이 RFC 기록(history) 페이지에는 2026-11-07 에 *"RFC published"* 로 올라 있다.
- 초록의 표현: *"This document specifies a multipath extension for the QUIC protocol to enable the simultaneous usage of multiple paths for a single connection."*
- 1절은 원래의 QUIC(RFC 9000)과 무엇이 다른지를 이렇게 적는다.\
  RFC 9000 9절의 연결 이전(connection migration)은 새 경로로 *옮겨 가고* 옛 경로의 자원을 놓는 방식이다.\
  멀티패스 확장은 그 위에 **경로 식별자(path ID)** 를 두어, 경로마다 connection ID와 패킷 번호 공간을 따로 관리하며 *"enabling the use of multiple paths simultaneously"* 를 가능하게 한다.

> **이 RFC가 정하지 않은 것도 초록이 직접 적는다.**\
> *"This document does not specify address discovery or management, nor how applications using QUIC schedule traffic over multiple paths."*\
> 즉 여러 경로를 **동시에 열고 관리하는 방법**까지가 이 RFC이고, 어느 경로로 얼마를 보낼지(스케줄링)는 정하지 않았다.\
> 1절은 *"There are currently no IETF specifications that define scheduling algorithms for simultaneously (i.e., concurrently) using multiple paths."* 라고 적는다.\
> 「보충(2026-12-10)」 이 "currently" 는 RFC가 나온 2026년 11월의 서술이다 — 그 뒤 그런 명세가 나왔는지는 확인하지 않았다.

### 10. 2026-09-20 뒤 — 양자 내성 서명이 X.509 인증서에 들어왔다 (2026-11)

4절의 RFC 10024는 TLS의 **키 합의**에 양자 내성 방식을 넣었다.\
2026년 11월에는 인증서(X.509)의 **서명**에 같은 "하이브리드" 방식을 쓰는 RFC가 나왔다.

- **RFC 10073 — Composite Module-Lattice-Based Digital Signature Algorithm (ML-DSA) for Use in X.509 Public Key Infrastructure**, **Proposed Standard**, **2026년 11월**(rfc-editor 표기 · 데이터트래커 기록 페이지의 "RFC published" 는 2026-11-06).
- 초록의 표현: *"This document defines a PQ/T hybrid scheme with concrete instantiations that combine the US NIST Module-Lattice-Based Digital Signature Algorithm (ML-DSA) with traditional algorithms"* — 기존 쪽으로 RSASSA-PKCS1-v1_5 · RSASSA-PSS · ECDSA · Ed25519 · Ed448 을 든다.
- 어디에 쓰는지도 초록이 한정한다 — ML-DSA를 받는 X.509·PKIX 환경에서, 운영자가 *"extra protection against breaks or catastrophic bugs in ML-DSA"* 를 원할 때다.
- 하루 뒤 같은 방식을 CMS(Cryptographic Message Syntax)에 쓰는 **RFC 10082** 도 Proposed Standard로 나왔다(2026년 11월 · 데이터트래커 기록 페이지의 "RFC published" 는 2026-11-07).

> 4절의 주의가 여기에도 그대로 걸린다.\
> 이 RFC는 ML-DSA로 **기존 서명을 바꾼** 것이 아니라 둘을 **묶은** 방식을 정의했다.\
> 그리고 RFC가 나왔다는 것은 명세가 합의됐다는 뜻이지, 웹 인증서가 이 방식으로 발급되고 있다는 뜻이 아니다(머리말의 구분).

### 11. 2026-09-20 뒤 — 인증 기관의 중간 인증서 키가 새어 나갔다 — eMudhra (2026-10)

원본 04편 「신뢰 사슬(Chain of Trust)」 절은 이렇게 적는다 — "서버 인증서는 보통 중간 CA가 서명하고, 중간 CA 인증서는 루트 CA가 서명한다."\
2026년 10월, 그 사슬의 가운데 고리인 **중간 CA 인증서**(이하 중간 인증서)의 개인키를 누구나 계산해 낼 수 있었다는 사실이 드러났다.

**무슨 일이었나.**\
Mozilla가 연 사고 기록(Bugzilla 2083449)의 첫 글이 경위를 적는다.\
2026-10-17 20:06 UTC에 Mozilla는 Chrome Root Program을 거쳐, 한 연구자가 *"the private key of 8 eMudhra Intermediate certificates have been compromised"* 라고 알린 보고를 받았다.\
같은 글은 8개 가운데 6개가 TLS용(Chrome · Mozilla · Microsoft · Apple 루트 프로그램이 신뢰), 2개가 코드 서명용(Microsoft가 신뢰)이라고 적는다.\
Google의 Chrome Security 블로그(2026-10-20)는 같은 보고를 Chrome Root Program이 **2026-10-17 18:05 UTC** 에 받았다고 적는다 — 두 시각은 받은 곳이 다르다(Mozilla 쪽 20:06 은 Chrome Root Program이 전달한 보고를 받은 시각이다).

**왜 계산해 낼 수 있었나.**\
Mozilla의 분석(같은 기록의 5번 글)에 따르면 키 자체가 잘못 만들어졌다.\
P-384 개인키는 1부터 군의 위수(order)까지에서 무작위로 골라야 하는데, 영향받은 8개는 *"all used integers less than 256"* — 마지막 한 바이트를 빼면 전부 0이었다.\
같은 글은 이 키들이 **2025년 4월 30일** 한 번의 키 생성 의식(key ceremony)에서 나온 중간 인증서 24개 가운데 B·C 계열의 P-384 키 8개라고 적는다.\
eMudhra가 같은 기록에 올린 사고 보고서(82번 글, 2026-11-10)는 원인을 HSM 키의 wrap/unwrap 왕복 처리에 쓴 자체 Python 스크립트의 import 코드 결함으로 적는다 — 그 결함이 *"truncated the private value"* 했다는 것이다.

**어떻게 막았나.** 아래 표는 1차 출처가 적은 조치만 날짜순으로 모은 것이다.

| 날짜 (UTC 기준은 원문대로) | 누가 | 무엇 | 출처 |
|---|---|---|---|
| 2026-10-17 19:45 UTC | Chrome | 영향받은 중간 인증서의 SPKI 해시를 막는 **CRLSet** 갱신 | Google 블로그 |
| 2026-10-17 22:59 UTC | Mozilla | **OneCRL** 로 Firefox에서 해당 인증서 신뢰 철회 완료 | Bugzilla 0번 글 |
| 2026-10-18 09:38 UTC | eMudhra | 8개를 폐기(사유 `caCompromise`) | Bugzilla 1번 글 |
| 2026-10-20 | Mozilla | 루트 **emSign ECC Root CA - G3** 의 신뢰를 긴급 철회하기로 결정 | Bugzilla 18번 글 |
| 2026-10-20 | Microsoft | Windows의 Disallowed CTL을 비정기 갱신해 8개 키를 SPKI로 차단 | Microsoft 공지 |
| 2026-10-26 (Edge 는 10-27) | Microsoft | eMudhra G3 루트 6개와 AAA Certificate Services 교차 서명 1개를 Windows(10-26) · Edge(10-27) 신뢰 목록에서 제거 | Microsoft 공지 |
| 2026-10-27 (PDT, 예정으로 공지 — 「보충(2026-12-10)」 실제 반영은 1차 출처로 확인하지 못했다) | Chrome | emSign ECC Root CA - G3 를 Chrome Root Store에서 제거 | Google 블로그 |
| 2026-11-07 | eMudhra | 같은 의식에서 만든 RSA-4096 중간 인증서 8개도 폐기(사유 `cessationOfOperation`) | Bugzilla 82번 글 |
| 2026-11-16 (「보충(2026-12-10)」 11-10 공지가 정한 시행일) | Microsoft | 공지의 표현으로 "the remaining ten eMudhra root certificates" 를 Windows · Edge 신뢰 목록에서 제거 | Microsoft 공지 |

- Google 블로그의 2026-11-04 갱신: **emSign Root CA - G1** 으로 이어지는 TLS 인증서 가운데 가장 이른 SCT가 2026-11-16 23:59:59 UTC 뒤인 것은 *"will no longer be trusted by default in Chrome 153 and higher."*
- 「정정(2026-12-10)」 Google 블로그는 피해 가능성의 범위도 적는다 — 차단 전에 블로그가 *"these six intermediate CAs"* 라 부른 중간 인증서 6개로 이어지는 TLS 인증서가 CT(Certificate Transparency)에 기록된 것이 없어서, CT를 강제하는 클라이언트(기본 설정의 Chrome 포함)에는 위조 인증서가 쓰일 수 없었다.\
  블로그는 이 6개가 8개 가운데 어느 것인지 적지 않는다 — 수는 위 Mozilla 기록 첫 글이 8개 가운데 TLS용이라 적은 6개와 같다.
- eMudhra는 같은 기록에서 공개 TLS 사업을 접는다고 적었다(43번 글, 2026-10-25) — *"We have taken the decision to exit the public TLS business"*.

> **원본 04편과 이어 읽을 자리.**\
> 04편 「신뢰 사슬」 절의 "서버 인증서 ← 중간 CA ← 루트 CA" 구조에서, 이번 사고는 **중간 고리**가 깨진 경우다.\
> 위 표에서 보듯 브라우저·OS가 쓴 수단은 두 층이었다 — 깨진 중간 인증서만 막는 **폐기·차단 목록**(CRLSet · OneCRL · Disallowed CTL)과, 그 위의 **루트를 신뢰 목록에서 빼는 것**.\
> Mozilla는 루트까지 뺀 이유를 *"This will protect clients which do not use revocation information or lack a mechanism to withdraw trust in specific intermediates."* 라고 적는다.

### 12. 2026-09-20 뒤 — BGP 경로 검증 결과를 바깥으로 흘리지 말라는 지침 (2026-11)

「아직 안 끝난 것」의 ASPA와 같은 갈래(RPKI 기반 BGP 보안)에서 운영 지침 하나가 RFC가 됐다.

- **RFC 10102 — Guidance to Avoid Carrying Resource Public Key Infrastructure (RPKI) Validation States in BGP Path Attributes**, **Best Current Practice (BCP 250)**, **2026년 11월**(rfc-editor 표기 · 데이터트래커 기록 페이지의 "RFC published" 는 2026-11-30).
- 1절이 짚는 관행: 라우터가 RPKI로 경로를 검증한 결과를 **BGP Community** 에 붙여 이웃에게 알리는 것.\
  그렇게 하면 검증 결과가 바뀔 때마다(ROA를 새로 내거나 폐기할 때 등) 해당 경로 전부에 대해 BGP UPDATE를 다시 보내야 하고, 초록의 표현으로 *"may cause needless flooding of BGP UPDATE messages through the global Internet routing system"*.
- 그래서 초록의 결론: *"operators should not associate BGP Prefix Origin Validation state with BGP routes using any form of BGP Communities carried across EBGP sessions."*
- 3절은 이 지침이 ROA 검증만이 아니라 ASPA·BGPsec 같은 다른 RPKI 기반 검증에도 적용된다고 적는다.

### 13. 2026-12-10 뒤 — ASPA 검증 문서가 IESG 심사를 거쳤고, 개정본을 요구받았다 (2026-12-17)

「아직 안 끝난 것」 표가 2026-12-10 에 "2026-12-17 IESG telechat 안건 · DISCUSS 1건" 이라 적은 문서다.\
데이터트래커의 기록(history)이 그 telechat 앞뒤를 이렇게 적는다.

- **2026-12-14** — IESG 위원 한 사람이 두 번째 **DISCUSS** 를 냈다. 2026-12-22 의 ballot 페이지 요약은 "Has 2 DISCUSSes. Needs 2 more YES or NO OBJECTION positions to pass." 다.
- **2026-12-17** — IESG state 가 "IESG Evaluation::Revised I-D Needed" 로 바뀌었다 — 승인하지 않고 **개정본을 요구한** 것이다.
- **같은 날** — 개정 -34 가 올라왔고, 하위 상태가 "AD Followup" 으로 바뀌었다 — 기록은 같은 날 action holder 를 Mohamed Boucadair 로 바꿨다(12-02 에 이 문서를 telechat 안건에 올린 사람이다).

⚠️ **2026-12-22 현재 ASPA 검증 문서는 승인 전이고 RFC가 아니다** — IESG state 는 여전히 IESG Evaluation 이고, DISCUSS 둘이 걸려 있다.\
같은 표의 나머지 둘은 바뀌지 않았다 — DELEG 는 개정 -13(마지막 변경 2026-10-29) · In WG Last Call, BBR 은 개정 -07 · 목표 상태 Experimental 이다.

이 열이틀(2026-12-10 \~ 12-22)에 RFC 는 일곱 편이 나왔다(데이터트래커의 "RFC published" 기록 — RFC 10085 · 10092 · 10093 · 10095 · 10096 · 10101 · 10107).\
BGP 쪽 셋(10085 · 10093 · 10101)과 *OAuth Identity and Authorization Chaining Across Domains* · *Protecting Credentials with HTTP APIs* · VRRP 의 YANG 모델 · *Text in RFCs* 다 — 이 편이 따라가는 줄기(TCP · QUIC · TLS · DNS · RPKI 기반 경로 검증)에 닿는 것은 없어 더 다루지 않는다.

## 원문이 「예정」이라 한 것은 어떻게 됐나

원본 6편이 앞날에 대해 적은 문장은 많지 않다.\
확인된 것만 적는다.

| 원문의 표현 | 어디 | 그 뒤 |
|------------|------|-------|
| *"이 오버헤드가 7절 eBPF·사이드카리스(ambient) 메시로의 다음 진화를 낳는다"* | 06편 6절 | **왔다.** Cilium이 CNCF Graduated(2023-10-11), Istio ambient가 v1.24에서 GA(2024-11-07). |
| *"다음 세대(eBPF 기반 사이드카리스 메시, AI 트래픽을 위한 엣지 추론)는 이 유연성과 가시성·효율의 균형을 다시 맞추는 작업이 될 것이다"* | 06편 영향과 의의 | 앞쪽(사이드카리스 메시)은 위와 같다. **뒤쪽(AI 트래픽을 위한 엣지 추론)의 진행은 1차 출처로 확인하지 못해 적지 않는다.** |

2026-09-20 뒤 — 2026-12-10 에 이어 쓸 때 이 두 줄은 다시 찾아보지 않았다. 이 절의 표는 2026-09-20 판 그대로다.\
2026-09-20 판이 「아직 안 끝난 것」에 올린 문서들의 결과는 바로 아래 표의 오른쪽 열에 있다.

## 아직 안 끝난 것

아래 네 문서는 2026-09-20 에 **RFC가 아니었다.** 가운데 열은 그날 IETF 데이터트래커에 올라 있던 상태, 오른쪽 열은 2026-12-10 에 다시 연 상태다.\
2026-12-10 기준으로 RFC가 된 것은 첫 줄(QUIC 멀티패스 → RFC 10069, 9절) 하나뿐이고, 나머지 셋은 **여전히 RFC가 아니다.**

| 문서 | 무엇 | 상태 (2026-09-20 기준) | 2026-09-20 뒤 — 상태 (2026-12-10 기준) |
|------|------|------------------------|----------------------------------------|
| `draft-ietf-quic-multipath-21` | Managing multiple paths for a QUIC connection | **RFC Editor 큐**(IESG 통과, 발행 대기) · Proposed Standard 목표 | **RFC 10069** 로 발행(2026년 11월 · 데이터트래커 기록 2026-11-07) · Proposed Standard |
| `draft-ietf-deleg-11` | Extensible Delegation for DNS (DELEG·DELEGPARAM 레코드) | **WG Last Call** · Standards Track 목표 · 개정 2026-07-23 | 여전히 **In WG Last Call** · 개정 -13(2026-10-28) · 태그 "Waiting for Referenced Document" |
| `draft-ietf-sidrops-aspa-verification` | ASPA 객체 기반 BGP AS_PATH 검증 | **Active Internet-Draft**(RFC 아님) · Proposed Standard 목표 · 개정 2026-08-24 · IESG state "I-D Exists" | **IESG Evaluation**(RFC 아님) · 개정 -33(2026-12-06) · 2026-12-17 IESG telechat 안건 · DISCUSS 1건 |
| `draft-ietf-ccwg-bbr-06` | BBR Congestion Control | **Active Internet-Draft** · 목표 상태 **Experimental** · 개정 2026-07-06 | 여전히 **Active Internet-Draft**(WG Document) · 목표 상태 Experimental · 개정 -07(2026-11-02) |

2026-09-20 뒤 — 줄마다 데이터트래커의 기록이 적는 경과는 이렇다.

- **ASPA** 가 가장 많이 움직였다. 2026-11-04 WG가 IESG에 발행을 요청했고(WG state "Submitted to IESG for Publication"), 2026-11-17 IETF Last Call 이 시작돼 2026-12-01 에 끝났다. 2026-12-02 IESG state가 **IESG Evaluation** 으로 바뀌고 2026-12-17 telechat 안건에 올랐다. 2026-12-09 IESG 위원 한 사람이 **DISCUSS** 를 냈다.
- 같은 문서의 제목도 바뀌었다 — 개정 -31(2026-11-17)까지는 "BGP AS_PATH **Verification** Based on Autonomous System Provider Authorization (ASPA) Objects" 였고, -32(2026-12-01)부터 "BGP AS_PATH **Validation** Based on …" 이다(문서 이름 `draft-ietf-sidrops-aspa-verification` 은 그대로).
- **DELEG** 는 2026-10-29 WG state가 잠시 WG Document 로 돌아갔다가 같은 날 다시 In WG Last Call 이 됐고, 그때 "Waiting for Referenced Document" 태그가 붙었다.
- **BBR** 은 2026-11-18 데이터트래커의 Intended Status 칸이 Experimental 로 적혔고, IETF 127(샌프란시스코, 2026-11-14 시작) ccwg 세션 안건에 올랐다.
- 2026-12-10 뒤 — 2026-12-22 에 다시 열었다. **ASPA** 는 2026-12-17 telechat 에서 개정본을 요구받았고(IESG Evaluation::Revised I-D Needed → 개정 -34 · AD Followup), DISCUSS 가 둘이 됐다 — 여전히 RFC가 아니다(13절). **DELEG** · **BBR** 은 위 표의 오른쪽 열 그대로다.

> **BBR 항목을 특히 조심해서 읽을 것.**\
> 원본 02편은 혼잡 제어 계보를 "Reno → CUBIC → BBR"로 적는다.\
> 「정정(2026-12-10)」 그런데 BBR은 2026-09-20 기준으로 **RFC가 아니었고**, IETF에서의 목표 상태도 표준 트랙이 아니라 **Experimental**이었다.\
> 2026-09-20 뒤 — 2026-12-10 에도 그대로다(위 표).\
> "널리 배포된 것"과 "표준이 된 것"이 다르다는 것을 보여 주는 자리다 — 이 문서 머리말이 미리 못 박은 그 구분이다.

DELEG도 같은 종류의 주의가 필요하다.\
자료에 따라 "DNS에 DELEG 레코드가 생겼다"고 적힌 것을 볼 수 있지만, **2026-09-20 기준 DELEG는 WG Last Call 단계의 인터넷 드래프트**이고 RFC로 발행되지 않았다.\
2026-09-20 뒤 — **2026-12-10 기준으로도 마찬가지다**(In WG Last Call, 개정 -13).

### 이 문서가 싣지 않은 것 — 배포율 수치

HTTP/3·IPv6·RPKI의 **실제 배포 비율**은 이 문서에 적지 않았다.\
측정 조건(기간·표본·관측 지점)까지 함께 확인할 수 있는 1차 수치를 확보하지 못했기 때문이다.\
어떤 수치를 보든 **누가·언제·어느 망에서 쟀는지**를 같이 보라 — CDN 한 곳의 트래픽 비율과 전 세계 사이트 수 비율은 서로 다른 것을 재는 값이다.

## 용어 풀이

> **ossification(경화)** — 중간 장비가 프로토콜의 특정 바이트 모양에 맞춰 굳어, 프로토콜을 바꾸기 어려워지는 현상.\
> 예: RFC 9369이 QUIC v2를 만든 이유 — *"there is the potential for middleboxes to ossify on the version bytes that are usually 0x00000001."*

> **ML-KEM** — Module-Lattice-Based Key Encapsulation Mechanism.\
> 격자 문제에 기반한 키 캡슐화 방식으로, 양자 컴퓨터를 가정한 공격에 견디도록 설계됐다.\
> 예: RFC 10024가 정의한 `X25519MLKEM768`은 ML-KEM-768과 X25519(기존 타원곡선 키 교환)를 **함께** 쓴다.

> **하이브리드 키 합의(PQ/T hybrid)** — 포스트 양자 방식과 기존(traditional) 방식을 결합해, 둘 중 하나가 깨져도 남은 하나가 보호하도록 한 키 합의.\
> 예: RFC 10024의 제목 자체가 "Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3"이다.

> **ECH(Encrypted Client Hello)** — TLS 핸드셰이크의 첫 메시지인 ClientHello를 서버 공개키로 암호화해 SNI·ALPN을 가리는 확장.\
> 예: RFC 9849가 정의한다.\
> 같은 설정을 공유하는 서버들이 **익명 집합**을 이루고, 관찰자는 그 집합까지만 알게 된다.

> **SVCB / HTTPS 레코드** — 이름에 대해 주소뿐 아니라 **접속 파라미터**(프로토콜·포트·암호화 키 등)를 실어 주는 DNS 레코드.\
> 예: RFC 9460이 레코드 자체와 AliasMode(위임)·ServiceMode(파라미터 제공) 두 모드를 정의하고, ECH 공개키를 싣는 `ech` 파라미터는 RFC 9848이 정의한다.

> **RST_STREAM** — HTTP/2에서 스트림 하나를 취소하라고 알리는 프레임.\
> 예: Rapid Reset 공격은 요청 직후 이 프레임을 반복해 보내 서버의 상태 정리를 밀어붙인다.

> **ambient 모드 / ztunnel** — Istio가 사이드카 프록시 대신 노드 단위 구성 요소로 트래픽을 처리하는 데이터 평면 모드와 그 구성 요소.\
> 예: Istio v1.24에서 ztunnel·waypoints·API가 Stable로 선언됐다(2024-11-07).

> **WG Last Call / RFC Editor 큐** — IETF 문서가 RFC가 되기까지 거치는 단계 이름.\
> 예: 「정정(2026-12-10)」 2026-09-20 기준 DELEG는 WG Last Call, QUIC 멀티패스는 RFC Editor 큐에 있었다 — **그날은 둘 다 RFC가 아니었다.**\
> 2026-09-20 뒤 — QUIC 멀티패스는 2026-11-07 RFC 10069 가 됐고, DELEG는 2026-12-10 에도 WG Last Call 이다.

> **IESG Evaluation / DISCUSS** — IETF Last Call 을 마친 문서를 IESG(IETF의 운영 위원회)가 심사하는 단계와, 그 심사에서 위원이 "이 점이 풀리기 전에는 승인할 수 없다"고 거는 반대 입장.\
> 예: 2026-12-10 기준 ASPA 검증 문서가 IESG Evaluation 에 있고 DISCUSS 가 1건 걸려 있다 — **승인 전이고 RFC가 아니다.**

> **중간 인증서(intermediate CA certificate)** — 04편의 「중간 CA 인증서」. 루트 CA가 서명해 주고, 그 CA가 다시 서버 인증서에 서명한다. 브라우저는 루트만 미리 내장하고, 중간 인증서는 사슬을 거슬러 올라가 믿는다.\
> 예: 2026-10 eMudhra 사고에서 개인키가 드러난 것은 루트가 아니라 중간 인증서 8개였다(11절).

> **CRLSet / OneCRL** — Chrome(CRLSet)과 Firefox(OneCRL)가 브라우저 업데이트 없이 내려받는 인증서 차단 목록.\
> 예: eMudhra 사고 때 Chrome은 CRLSet 으로, Mozilla는 OneCRL 로 해당 중간 인증서를 2026-10-17 안에 막았다(11절 표).

> **ML-DSA / composite 서명** — ML-DSA는 NIST가 표준화한 격자 기반 서명 방식이고, composite 서명은 ML-DSA와 기존 서명(RSA · ECDSA · Ed25519 등)을 **한 묶음**으로 쓰는 방식.\
> 예: RFC 10073이 X.509 인증서에 쓰는 composite ML-DSA를 정의한다(10절).

> **RPKI / BGP Community** — RPKI(Resource Public Key Infrastructure)는 받은 BGP 경로를 검증할 수 있게 해 주는 인증서 기반 체계이고, BGP Community는 경로에 붙여 이웃에게 넘기는 꼬리표다.\
> 예: RFC 10102(BCP 250)는 RPKI 검증 결과를 EBGP로 넘어가는 BGP Community에 붙이지 말라고 한다(12절).

## 출처

이 문서는 **재서술이 아니라 새로 쓴 것**이다.\
앞의 여섯 편은 `~/project/network-history/`를 정본으로 두고 옮긴 것이지만, 이 편에는 대조할 원본이 없다.\
그래서 문장마다 원문 대신 **출처**를 근거로 둔다 — 출처로 확인하지 못한 것은 적지 않았다.\
기준일은 **2026-12-22**이고(첫 판 2026-09-20, 둘째 판 2026-12-10), 다루는 범위는 **원본이 멈춘 2022년 6월 이후**다.

아래 2026-09-20 판의 출처는 모두 2026-09-20에 직접 열어 본문 주장과 대조했다.\
2026-09-20 뒤를 이어 쓴 9\~12절과 「아직 안 끝난 것」의 오른쪽 열 출처는 맨 아래 「2026-09-20 뒤」 소제목들에 따로 모았고, 모두 2026-12-10에 직접 열었다.\
RFC의 발행 시기는 rfc-editor 가 RFC 머리에 적는 **월**로 적고, 날짜까지 적은 것은 데이터트래커 기록(history) 페이지의 "RFC published" 날짜다.\
데이터트래커의 날짜는 그 페이지가 보여 주는 날짜(미국 태평양 시각)다 — UTC 로는 하루 뒤일 수 있다.\
RFC의 상태 등급은 각 RFC의 [rfc-editor info 페이지](https://www.rfc-editor.org/info/rfc9460/)가 표시하는 값을 그대로 옮겼다.

### 1차 출처 — 표준 문서 (IETF)

- [RFC 9293 — Transmission Control Protocol (TCP)](https://www.rfc-editor.org/rfc/rfc9293.txt) · Internet Standard (STD 7) · 2022-08
- [RFC 9369 — QUIC Version 2](https://www.rfc-editor.org/rfc/rfc9369.txt) · Proposed Standard · 2023-05
- [RFC 9460 — Service Binding and Parameter Specification via the DNS (SVCB and HTTPS RRs)](https://www.rfc-editor.org/rfc/rfc9460.txt) · Proposed Standard · 2023-11
- [RFC 9484 — Proxying IP in HTTP](https://www.rfc-editor.org/rfc/rfc9484.txt) · Proposed Standard · 2023-10
- [RFC 9298 — Proxying UDP in HTTP](https://www.rfc-editor.org/rfc/rfc9298.txt) · Proposed Standard · 2022-08 · RFC 9484 1절이 "기존 방식"으로 가리키는 UDP 프록시 명세
- [RFC 9846 — The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc9846.txt) · Proposed Standard · 2026-07 · Obsoletes 5077, 5246, 6961, 7627, 8422, 8446
- [RFC 9848 — Bootstrapping TLS Encrypted ClientHello with DNS Service Bindings](https://www.rfc-editor.org/rfc/rfc9848.txt) · Proposed Standard · 2026-03 · `ech` SvcParamKey 정의
- [RFC 9849 — TLS Encrypted Client Hello](https://www.rfc-editor.org/rfc/rfc9849.txt) · Proposed Standard · 2026-03
- [RFC 8996 — Deprecating TLS 1.0 and TLS 1.1](https://www.rfc-editor.org/rfc/rfc8996.txt) · Best Current Practice (BCP 195) · 2021-03
- [RFC 10024 — Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024.txt) · Proposed Standard · 2026-08

### 1차 출처 — IETF 데이터트래커 (진행 중 문서의 상태)

- [draft-ietf-quic-multipath — Managing multiple paths for a QUIC connection](https://datatracker.ietf.org/doc/draft-ietf-quic-multipath/) · 확인일 2026-09-20
- [draft-ietf-deleg — Extensible Delegation for DNS](https://datatracker.ietf.org/doc/draft-ietf-deleg/) · 확인일 2026-09-20
- [draft-ietf-sidrops-aspa-verification — BGP AS_PATH Verification Based on ASPA Objects](https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/) · 확인일 2026-09-20
- [draft-ietf-ccwg-bbr — BBR Congestion Control](https://datatracker.ietf.org/doc/draft-ietf-ccwg-bbr/) · 확인일 2026-09-20
- [draft-ietf-tls-ecdhe-mlkem (→ RFC 10024)](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/) · 확인일 2026-09-20
- [draft-ietf-tls-esni (→ RFC 9849)](https://datatracker.ietf.org/doc/draft-ietf-tls-esni/) · 확인일 2026-09-20

### 1차 출처 — 벤더·재단 발표

- [HTTP/2 Rapid Reset: deconstructing the record-breaking attack — Cloudflare Blog](https://blog.cloudflare.com/technical-breakdown-http2-rapid-reset-ddos-attack/) · 2023-10-10
- [Cloud Native Computing Foundation Announces Cilium Graduation — CNCF](https://www.cncf.io/announcements/2023/10/11/cloud-native-computing-foundation-announces-cilium-graduation/) · 2023-10-11
- [Gateway API v1.0: GA Release — Kubernetes Blog](https://kubernetes.io/blog/2023/10/31/gateway-api-ga/) · 2023-10-31
- [Fast, Secure, and Simple: Istio's Ambient Mode Reaches General Availability in v1.24 — Istio Blog](https://istio.io/latest/blog/2024/ambient-reaches-ga/) · 2024-11-07

### 2026-09-20 뒤 — 1차 출처 — 표준 문서 (IETF, 열람일 2026-12-10)

- [RFC 10069 — Managing Multiple Paths for a QUIC Connection](https://www.rfc-editor.org/rfc/rfc10069.txt) · Proposed Standard · 2026-11 · [데이터트래커 기록](https://datatracker.ietf.org/doc/rfc10069/history/) "RFC published" 2026-11-07
- [RFC 10073 — Composite Module-Lattice-Based Digital Signature Algorithm (ML-DSA) for Use in X.509 Public Key Infrastructure](https://www.rfc-editor.org/rfc/rfc10073.txt) · Proposed Standard · 2026-11 · [데이터트래커 기록](https://datatracker.ietf.org/doc/rfc10073/history/) "RFC published" 2026-11-06
- [RFC 10082 — Composite Module-Lattice-Based Digital Signature Algorithm (ML-DSA) for Use in the Cryptographic Message Syntax (CMS)](https://www.rfc-editor.org/rfc/rfc10082.txt) · Proposed Standard · 2026-11 · [데이터트래커 기록](https://datatracker.ietf.org/doc/rfc10082/history/) "RFC published" 2026-11-07
- [RFC 10102 — Guidance to Avoid Carrying Resource Public Key Infrastructure (RPKI) Validation States in BGP Path Attributes](https://www.rfc-editor.org/rfc/rfc10102.txt) · Best Current Practice (BCP 250) · 2026-11 · [데이터트래커 기록](https://datatracker.ietf.org/doc/rfc10102/history/) "RFC published" 2026-11-30
- [RFC Index (rfc-index.xml)](https://www.rfc-editor.org/rfc-index.xml) · 2026-09 \~ 2026-12 에 발행된 RFC 목록을 훑은 곳

### 2026-09-20 뒤 — 1차 출처 — IETF 데이터트래커 (열람일 2026-12-10)

- [draft-ietf-quic-multipath (→ RFC 10069)](https://datatracker.ietf.org/doc/draft-ietf-quic-multipath/) · 상태 "RFC - Proposed Standard (November 2026)"
- [draft-ietf-deleg](https://datatracker.ietf.org/doc/draft-ietf-deleg/) · WG state "In WG Last Call" · 개정 -13
- [draft-ietf-sidrops-aspa-verification](https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/) · IESG state "IESG Evaluation" · 개정 -33 · 이력은 [문서 기록(history)](https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/history/) · 제목 비교는 [-31](https://www.ietf.org/archive/id/draft-ietf-sidrops-aspa-verification-31.txt) · [-32](https://www.ietf.org/archive/id/draft-ietf-sidrops-aspa-verification-32.txt)
- [draft-ietf-ccwg-bbr](https://datatracker.ietf.org/doc/draft-ietf-ccwg-bbr/) · "Active Internet-Draft" · Intended RFC status Experimental · 개정 -07
- [IETF 127 회의 정보 (데이터트래커 API)](https://datatracker.ietf.org/api/v1/meeting/meeting/?number=127) · San Francisco · 시작일 2026-11-14

### 2026-09-20 뒤 — 1차 출처 — 인증서 사고 (루트 프로그램 · CA, 열람일 2026-12-10)

- [Bug 2083449 — eMudhra: Private key compromise of Intermediate Certificates — Mozilla Bugzilla](https://bugzilla.mozilla.org/show_bug.cgi?id=2083449) · 0번 글(경위, Mozilla) · 1번 글(폐기 시각) · 5번 글(키 분석, Mozilla) · 18번 글(G3 루트 신뢰 철회 결정, Mozilla) · 43번 글(TLS 사업 철수, eMudhra) · 82번 글(사고 보고서, eMudhra)
- [Protecting Chrome and Android Users from Compromised eMudhra Intermediate CA Certificates — Google Blog (Chrome Security)](https://blog.google/security/protecting-chrome-and-android-users-from-compromised-emudhra-intermediate-ca-certificates/) · 2026-10-20 · 2026-11-04 갱신 포함
- [Microsoft Trusted Root Program — Announcements](https://github.com/TrustedRootProgram/Program-Requirements/blob/87e1355dc6acae4fae4f161d218a90cfe4410739/Announcements.md) · 2026-10-26 · 2026-11-10 공지

### 2026-12-10 뒤 — 1차 출처 — IETF 데이터트래커 (열람일 2026-12-22)

- [draft-ietf-sidrops-aspa-verification — 문서 기록(history)](https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/history/) · 2026-12-14 DISCUSS · 2026-12-17 "IESG Evaluation::Revised I-D Needed" · 개정 -34 · "AD Followup" · [ballot 페이지](https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/ballot/) "Has 2 DISCUSSes"
- [draft-ietf-deleg](https://datatracker.ietf.org/doc/draft-ietf-deleg/) · 개정 -13 그대로 · [draft-ietf-ccwg-bbr](https://datatracker.ietf.org/doc/draft-ietf-ccwg-bbr/) · 개정 -07 그대로
- [데이터트래커 API — 2026-12-10 뒤의 "RFC published" 기록](https://datatracker.ietf.org/api/v1/doc/docevent/?type=published_rfc&time__gte=2026-12-10) · 일곱 건

### 2차 출처

없음.\
본문의 사실 주장은 모두 위의 1차 출처에서 확인했다.\
(검색 결과·뉴스 요약은 1차 출처를 찾아가는 길잡이로만 썼고, 본문 근거로 쓰지 않았다.)

## 이어서 읽기

- [06 현대 네트워킹](06-현대-네트워킹.md) — 이 문서의 2·7·8절, 그리고 2026-09-20 뒤의 9절(QUIC 멀티패스)이 이어지는 자리
- [04 네트워크 보안](04-네트워크-보안.md) — 3·4·5절, 그리고 2026-09-20 뒤의 10·11절(인증서·PKI)이 이어지는 자리
- [03 주소·DNS·라우팅](03-주소-DNS-라우팅.md) — 6절과 DELEG 항목, 그리고 2026-09-20 뒤의 12절(BGP·RPKI)과 ASPA 항목이 이어지는 자리
