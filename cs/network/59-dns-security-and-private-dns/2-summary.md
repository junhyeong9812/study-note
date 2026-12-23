# network/59-dns-security-and-private-dns — DNS 보안과 사설 DNS: DNSSEC의 신뢰 사슬, 암호화된 질의(DoT · DoH), 안팎이 다른 답과 내부 이름, mDNS — 정리 (힌트)

## 해결하는 문제

[27](../27-dns-resolution/2-summary.md)은 이름이 주소가 되는 길을, [28](../28-dns-caching-and-ttl/2-summary.md)은 그 답이 캐시되는 방식과 검색 도메인 · ndots를 다뤘다. 두 글의 DNS는 하나의 가정 위에 있다. 답은 누가 물어도 같고, 받은 답은 믿는다는 가정이다.\
이 주제는 그 가정이 깨지는 네 곳을 다룬다. 답이 위조될 수 있다(DNSSEC). 질의가 평문이라 길목의 누구나 본다(DoT · DoH). 회사 안과 밖에서 같은 이름의 답이 다르다(split-horizon과 내부 영역). DNS 서버가 아예 없는 링크에서도 이름을 풀고 싶다(mDNS).\
읽는 자리는 28 뒤, [29](../29-tls-handshake/2-summary.md) 앞이다. 27은 DNSSEC을 "검증 실패도 SERVFAIL이 된다"는 한 줄로만 지나갔고, 리졸버 설정(`resolv.conf` · ndots)은 28에 있으므로 여기서 다시 적지 않는다. 뒤로는 29의 TLS(DoT와 DoH가 그 위에 얹힌다)와 [56](../56-container-and-cluster-networking/2-summary.md)의 컨테이너 DNS가 이 글과 이어진다.

풀려는 문제는 이렇다.\
어제까지 멀쩡하던 도메인이 어떤 리졸버에서는 `SERVFAIL`이고 다른 리졸버에서는 풀린다. 서버는 살아 있다.\
사내 위키의 이름이 `curl`로는 풀리는데 브라우저에서만 "찾을 수 없음"이다.\
사내 도메인을 `.local`로 지었더니 리눅스 장비에서 사내 이름이 풀리지 않는다. `dig`로 사내 DNS에 직접 물으면 답이 온다.

쉬운 예: 회사 대표 번호로 전화를 건다.\
안내원이 불러 주는 내선 번호가 맞는지는 회사가 도장을 찍은 내선 목록과 견줘야 안다. 도장은 내용이 진짜임을 보일 뿐 통화를 가려 주지 않는다. 엿듣기를 막으려면 전화선을 암호화해야 한다.\
회사 안에서 "회의실"을 물으면 내선 번호를, 밖에서 물으면 "그런 번호 없음"을 듣는다. 안내 데스크가 없는 작은 사무실에서는 방 전체에 소리쳐 묻는다.

똑같은 구조다.\
도장 찍힌 목록이 DNSSEC의 서명, 암호화한 전화선이 DoT · DoH, 안팎이 다른 안내 데스크가 split-horizon, 방 전체에 소리쳐 묻기가 mDNS다.

실무 예:
- 서명이 만료되거나 부모 영역의 DS가 어긋나, 검증하는 리졸버에서만 도메인 전체가 `SERVFAIL`이다(장애 1).
- 브라우저가 DoH로 바깥 리졸버에 물어, 사내 이름이 브라우저에서만 풀리지 않는다(장애 2).
- 안쪽 DNS에 공개 영역과 같은 이름의 영역을 만들었더니 공개 사이트가 사내에서만 `NXDOMAIN`이다(장애 3).

## 동작·원리

DNSSEC은 RFC 4033 · 4034 · 4035(묶어서 BCP 237, RFC 9364), DoT는 RFC 7858, DoH는 RFC 8484, mDNS는 RFC 6762를 따라 적는다. 낱말의 뜻은 RFC 9499(DNS 용어)를 따른다.\
스텁 리졸버 · 재귀 리졸버 · 권한 서버 · 영역 · 위임은 27이 정의했다(27은 리졸버를 "해석기"라고 적었다. 같은 것이다).

### 1. 두 가지 다른 문제 — 답이 진짜인가, 질의를 누가 보는가

```text
  [앱] -> [스텁 리졸버] ====(가)====> [재귀 리졸버] ----(나)----> [권한 서버]
                                          |
              (가) 구간을 가린다: DoT · DoH · DoQ        길목에서 질의를 보거나 바꾸지 못하게
              데이터에 서명한다:  DNSSEC                 권한 서버가 낸 레코드 그대로임을 누구든 확인하게
```

- 평문 DNS(UDP · TCP 53)는 두 가지가 없다. 답이 권한 서버가 낸 그대로인지 확인할 방법이 없고, 질의와 답을 길목에서 누구나 읽는다.
- **DNSSEC은 데이터에 서명한다.** RFC 4033 §3은 DNSSEC이 주는 것을 출처 인증과 무결성, 그리고 "없다"는 답의 인증이라고 적는다. 서명은 레코드와 함께 다니므로 어느 서버 · 어느 캐시를 거쳐 왔든 확인할 수 있다.
- **DNSSEC은 가려 주지 않는다.** RFC 4033 §4는 기밀성 · 접근 제어 · 묻는 사람에 따라 답을 달리하는 수단을 주도록 설계되지 않았다고 적는다. 서명된 답도 평문으로 지나간다.
- **DoT · DoH는 구간을 가린다.** 스텁과 재귀 리졸버 사이의 연결을 암호화하고 리졸버를 인증한다. 리졸버가 준 답이 참인지는 말해 주지 않는다. 리졸버 자신은 질의를 그대로 본다.
- RFC 4033 §3.1의 표현으로는 DNSSEC은 DNS 데이터의 "object security"이고 "channel security"가 아니다. 둘은 서로를 대신하지 못한다.

### 2. DNSSEC — 레코드에 서명을 붙인다

DNSSEC은 레코드 종류 넷(RRSIG · DNSKEY · DS · NSEC)과 헤더 비트 둘(AD · CD)을 더하고, EDNS의 DO 비트를 쓴다(RFC 4033 §3). NSEC3는 뒤에 RFC 5155가 더했다.

| 더한 것 | 하는 일 |
|---|---|
| `RRSIG` | 한 RRset(이름 · 종류가 같은 레코드 묶음)에 대한 서명 |
| `DNSKEY` | 영역의 공개키. 영역의 꼭대기(apex)에 둔다 |
| `DS` | 자식 영역 DNSKEY의 해시. **부모 영역**이 위임 지점에 둔다 |
| `NSEC` · `NSEC3` | "이 이름 · 이 종류는 없다"의 증거(5절) |
| DO 비트(EDNS) | 질의자가 "DNSSEC 레코드도 같이 달라"고 알린다 |
| AD 비트 | 리졸버가 "검증에 성공했다"고 알린다 |
| CD 비트 | 질의자가 "검증하지 말고 그대로 달라"고 알린다 |

  - *RRset*: 이름 · 클래스 · 종류가 같은 레코드의 묶음이다. 서명은 레코드 하나가 아니라 RRset 단위로 붙는다.

- 서명하는 키는 영역의 것이지 네임 서버의 것이 아니다(RFC 4033 §3.1). 그래서 보조 서버나 캐시가 답을 전해도 서명이 유효하다.
- 운영에서는 흔히 키를 둘로 나눈다(RFC 6781 §3.1). 한 키로 다 서명하는 방식(Single-Type Signing Scheme)도 있다.
  - *KSK(Key Signing Key)*: 영역 꼭대기의 DNSKEY RRset만 서명한다. 부모의 DS가 이 키를 가리킨다.
  - *ZSK(Zone Signing Key)*: 나머지 RRset을 서명한다.
  - 나누는 까닭은 바꾸는 비용이 달라서다. ZSK는 영역 안에서 바꾸면 끝난다. DS가 가리키는 키를 바꾸려면 부모와 주고받고 새 DS가 퍼질 때까지 기다려야 한다(§3.1).
  - DNSKEY의 flags 값 257은 KSK, 256은 ZSK로 읽는다. 다만 검증기는 이 구분으로 동작을 바꾸지 않는다. 구분은 운영을 위한 표시다(RFC 4034 §2.1.1, RFC 6781 §3.1).
- RRSIG에는 **유효 기간**이 들어 있다. 시작(inception) 전과 만료(expiration) 뒤에는 그 서명을 인증에 쓰면 안 된다(RFC 4034 §3.1.5).

아래는 `dig +dnssec example.com A`가 돌려준 RRSIG 한 줄이다(4절의 실험에서 받은 것, 서명 값은 줄였다).

```text
example.com.  300  IN  RRSIG  A 13 2 300 20261224173045 20261222153045 34505 example.com. NUn7a4…
                              |  | |  |        |              |           |        |
               덮는 종류 -----+  | |  |        만료(UTC)      시작(UTC)   키 태그   서명한 영역
               알고리즘 13 ------+ |  +-- 원래 TTL
               이름의 라벨 수 -----+
```

- 이 서명은 12월 22일 15:30에 시작해 24일 17:30에 끝난다. 이틀 남짓이다. 영역은 만료 전에 서명을 새로 만들어야 한다.
- **TTL과 서명의 유효 기간은 다른 시계다.** TTL은 캐시가 레코드를 얼마나 들고 있을지를, 유효 기간은 서명을 검증에 쓸 수 있는 때를 정한다. TTL로 서명의 유효 기간을 늘릴 수 없다(RFC 4033 §8.1). 검증한 리졸버는 캐시에 둘 시간을 만료까지 남은 시간보다 길게 잡으면 안 된다(MUST, RFC 4035 §5.3.3).
- 서명된 영역에는 서명 없는 DNS에 없던 시간 의존이 생긴다. RRset마다 유효한 RRSIG가 있게 주기적으로 다시 서명해야 한다(RFC 4033 §8.2). 다시 서명하는 일이 멎으면 레코드는 그대로인데 영역이 통째로 검증에 실패한다(장애 1).
- 알고리즘 번호의 권고는 2025년 11월의 RFC 9904부터 RFC가 아니라 IANA 등록부가 정본이다. 2026-12-24의 등록부에서 서명에 쓰기를 권고(RECOMMENDED)하는 것은 8(RSASHA256) · 13(ECDSAP256SHA256) · 15(Ed25519)이고, 5 · 7(RSA/SHA-1)은 서명에 쓰면 안 된다(MUST NOT).

### 3. 신뢰 사슬 — 부모가 자식의 키를 보증한다

서명을 확인하려면 공개키가 진짜여야 한다. DNSSEC은 그 보증을 위임의 나무를 따라 위로 올린다.

```text
  신뢰 앵커(리졸버에 미리 넣은 루트 KSK의 해시)
     |  해시가 같다
  [.]  DNSKEY(KSK) --서명--> DNSKEY RRset(ZSK 포함) --서명--> DS(com)
                                                              |  해시가 같다
  [com]  DNSKEY(KSK) --서명--> DNSKEY RRset --서명--> DS(example.com)
                                                       |  해시가 같다
  [example.com]  DNSKEY(KSK) --서명--> DNSKEY RRset(ZSK) --서명--> A · AAAA · MX …
```

- DS는 부모 영역에 있고 부모의 키로 서명된다. 내용은 자식의 DNSKEY 하나의 해시다. 계산식은 `해시(DNSKEY의 이름 | DNSKEY RDATA)`다(RFC 4034 §5.1.4).
- 그래서 사슬은 `DNSKEY -> [DS -> DNSKEY]* -> RRset` 꼴이 된다(RFC 4033 §3.1).
  - *신뢰 앵커(trust anchor)*: 검증하는 쪽이 미리 믿기로 하고 넣어 둔 키나 그 해시다. 사슬의 출발점이다. 보통은 루트 영역의 KSK다.
- 루트의 신뢰 앵커는 IANA가 `root-anchors.xml`로 낸다. 2026-12-24에 받은 파일에는 지금 유효한 것이 둘이다. 키 태그 20326(2017년부터)과 38696(2024-07-18부터)이다. 같은 날 루트 서버에 물으니 루트의 DNSKEY RRset은 38696으로 서명돼 있었다.
- **부모에 DS가 없는 위임**은 고장이 아니다. 부모가 "DS가 없다"를 서명으로 증명하면 그 아래는 "서명하지 않는 영역"으로 확정되고, 검증 없이 쓴다. 검증기가 가르는 상태는 넷이다(RFC 4033 §5, RFC 4035 §4.3).

| 상태 | 뜻 | 리졸버가 돌려주는 것 |
|---|---|---|
| Secure | 앵커부터 사슬이 이어지고 서명이 다 맞다 | 답 + AD 비트 |
| Insecure | 어느 위임에 DS가 없음이 증명됐다 | 답(AD 없음) |
| Bogus | 서명돼 있어야 하는데 검증이 안 된다 | `SERVFAIL` |
| Indeterminate | 그 가지에 맞는 앵커가 없다 | 답(AD 없음) |

- 여기서 운영의 급소가 나온다. **DS를 올리는 순간 "서명 안 함"이라는 도피처가 사라진다.** DS가 있는데 맞는 DNSKEY나 유효한 서명이 없으면 Insecure가 아니라 Bogus다. 예외는 검증기가 DS에 적힌 알고리즘을 하나도 지원하지 않을 때다. 그때는 서명하지 않은 영역처럼 다룬다(RFC 4035 §5.2).
- 표의 Indeterminate는 RFC 4033의 뜻이다. RFC 4035 §4.3은 같은 낱말을 "서명돼 있어야 하는지를 정할 레코드를 얻지 못했다"는 뜻으로 쓴다. RFC 9499 §11이 두 정의를 나란히 싣는다.

### 실험: 부모의 DS를 자식의 DNSKEY에서 직접 계산한다

`example.com`의 DS(부모 `com`이 가진 것)와 DNSKEY를 받아, DNSKEY마다 `SHA-256(이름의 와이어 꼴 | RDATA)`를 Python으로 계산해 DS와 견줬다. 키 태그도 RFC 4034 부록 B의 식으로 직접 계산했다.

(실험, Python 3.12.3 `hashlib` · dig 9.18.39 · 공용 리졸버에 질의, 2026-12-24 — 3번 돌려 같은 값, 줄의 차례만 달랐다)

```text
부모가 가진 DS   : key tag 2371, 알고리즘 13, 다이제스트 종류 2
                   c988ec423e3880eb8dd8a46fe06ca230ee23f35b578d64e78b29c3e1c83d245a
자식의 DNSKEY    : flags 257, key tag  2371  SHA-256(이름|RDATA) = c988ec423e3880eb…  DS 와 같다
자식의 DNSKEY    : flags 256, key tag 34505  SHA-256(이름|RDATA) = 02e97923dc6a4894…  DS 와 다르다
자식의 DNSKEY    : flags 256, key tag  9776  SHA-256(이름|RDATA) = 16fa7ea5ebbc4de9…  DS 와 다르다
자식의 DNSKEY    : flags 256, key tag 36315  SHA-256(이름|RDATA) = 8bfb580e619b109c…  DS 와 다르다
```

- DS와 해시가 같은 것은 flags 257인 키 하나다. 이 영역에서 부모가 가리키는 것은 자식의 KSK다.
- 2절의 RRSIG에서 A 레코드를 서명한 키 태그는 34505였다. 위 표에서 그것은 flags 256인 ZSK다. 사슬은 `DS -> 2371(KSK) -> DNSKEY RRset -> 34505(ZSK) -> A`로 이어진다.
- 자식이 KSK를 새것으로 갈면 이 해시가 달라진다. 부모의 DS를 함께 바꾸지 않으면 사슬이 끊긴다(장애 1).

### 4. 검증은 누가 하고 실패는 어떻게 보이나

- 검증은 대개 **재귀 리졸버**가 한다. 스텁은 결과만 받는다. 성공이면 AD 비트가 켜진 답을, Bogus면 `SERVFAIL`을 받는다(RFC 4035 §3.2.3 · §5.5).
- 스텁이 AD 비트를 믿으려면 조건이 둘이다. 그 재귀 리졸버를 믿어야 하고, 리졸버까지의 **통신 구간**도 믿어야 한다(RFC 4033 §7). 평문 구간에서는 길목의 누군가가 AD 비트를 켠 가짜 답을 만들 수 있다. 6절의 암호화가 이 구간을 메운다.
- 리졸버를 믿지 않으려면 스텁이 스스로 검증한다. CD 비트를 켜 서명까지 받아 온 뒤 직접 사슬을 따진다(RFC 4033 §7). `delv`는 내장한 루트 신뢰 앵커로 직접 검증하므로, 리졸버를 믿을 수 없는 환경에서 답의 유효성을 확인하는 데 쓴다. 다만 CD 비트는 `+cd`를 붙여야 켠다(delv(1)).
- 실패의 까닭은 RCODE로는 알 수 없다. `SERVFAIL` 하나뿐이다. 까닭은 확장 오류 코드(EDE, RFC 8914)에 실린다. 6은 DNSSEC Bogus, 7은 Signature Expired, 9는 DNSKEY Missing이다(§4.7 · §4.8 · §4.10).

일부러 깨 둔 시험용 영역 `dnssec-failed.org`와 `example.com`을 같은 공용 리졸버에 물었다.

(실험, dig · delv 9.18.39 · 검증하는 공용 리졸버, 2026-12-24 — 각 2회 같은 결과. 주소 칸은 뺐다)

```text
dig example.com A               status: NOERROR   flags: qr rd ra ad
dig dnssec-failed.org A         status: SERVFAIL  flags: qr rd ra      EDE: 9 (DNSKEY Missing): (No DNSKEY matches DS RRs of dnssec-failed.org)
dig +cd dnssec-failed.org A     status: NOERROR   flags: qr rd ra cd   A 레코드 1개
delv example.com A              ; fully validated
delv google.com A               ; unsigned answer
delv dnssec-failed.org A        ;; resolution failed: failure
```

- `delv`의 세 줄은 3절의 Secure · Insecure · Bogus에 맞는다. 셋째 줄은 `delv`가 물은 리졸버가 먼저 `SERVFAIL`을 준 것이라 까닭이 없다. `delv +cd`로 물으면 레코드를 받아 와 스스로 검증하고 `broken trust chain`이라고 적는다. `dig`의 둘째와 셋째 줄이 진단의 열쇠다. 그냥 물으면 `SERVFAIL`인데 `+cd`를 붙이면 답이 온다. 권한 서버는 살아 있고 검증에서 떨어진 것이다. 이 진단법은 27과 [50](../50-network-diagnostics/2-summary.md)이 먼저 적었다.
- 그래서 같은 도메인이 **검증하지 않는 리졸버에서는 풀리고 검증하는 리졸버에서만 실패**한다. 사용자에게는 "어떤 통신사에서만 안 된다"로 보인다(RFC 7646 §1).

### 5. "없다"를 증명한다 — NSEC와 NSEC3

없는 이름에는 서명할 레코드가 없다. 그런데 "없다"는 답을 서명 없이 두면 공격자가 있는 이름을 없다고 속일 수 있다. DNSSEC은 **이웃한 두 이름 사이가 비어 있다**는 레코드에 서명한다.

- `NSEC` 레코드는 영역의 이름을 정해진 차례로 늘어놓았을 때의 **다음 이름**과, 그 이름에 있는 **레코드 종류의 목록**을 담는다(RFC 4034 §4).

(실험, dig 9.18.39 · 루트 서버에 `+dnssec`으로 없는 최상위 이름 `nosuch-tld-zz.`를 질의, 2026-12-24 · 1회 — RRSIG 줄은 뺐다)

```text
status: NXDOMAIN
norton.   86400  IN  NSEC  now.  NS DS RRSIG NSEC
.         86400  IN  NSEC  aaa.  NS SOA RRSIG NSEC DNSKEY ZONEMD
```

- 첫 줄은 "`norton.` 다음 이름은 `now.`다"라는 서명된 말이다. `nosuch-tld-zz`는 그 사이에 놓이므로 없다. 둘째 줄은 영역의 꼭대기 바로 다음 이름이 `aaa.`임을 보여, 이 질의에 맞을 와일드카드(`*`)도 없음을 증명한다. 이름 없음의 답에는 이 두 증명이 다 실려야 한다(RFC 4035 §3.1.3.2).
- NSEC은 서명할 때 영역에 있는 이름마다 하나씩 미리 만들어 둔다. 없는 이름마다 서명을 만드는 것이 아니라, 있는 이름 사이의 **틈**에 서명한다.
- 대가가 있다. 답이 이웃 이름을 알려 주므로, 없는 이름을 차례로 물으면 영역의 이름을 전부 훑을 수 있다(zone enumeration). 질의가 올 때마다 묻는 이름의 바로 앞뒤만 덮는 NSEC을 만들어 서명하면 이것을 막지만, 비밀키를 서버에 두어야 한다(RFC 4470). `NSEC3`는 이름 대신 **이름의 해시**를 늘어놓아 이것을 어렵게 한다(RFC 5155 §1).
- 같은 날 `com` 서버에 없는 이름 `nosuch-name-zz-1234.com`을 물었다. 받은 NSEC3 레코드의 임자 해시는 `DPRO4LCU…`, 다음 해시는 `DPRO6RDN…`였고, RFC 5155 §5의 식으로 Python에서 직접 계산한 내 이름의 해시는 `DPRO4R7N…`였다. 내 해시가 그 사이에 든다. 다만 이 레코드의 flags는 1(Opt-Out)이었다. 이때 증명되는 것은 "그 사이에 **서명된** 위임이 없다"까지이고, DS 없는 위임은 있을 수도 있다(RFC 5155 §6). flags가 0이면 그 사이가 비었다는 증거가 된다. `com`의 `NSEC3PARAM`은 `1 0 0 -`였다.
- `1 0 0 -`는 해시 알고리즘 1(SHA-1), 추가 반복 0, 솔트 없음이다. RFC 9276 §3.1이 권하는 값 그대로다. 같은 절은 NSEC3의 기능이 필요 없으면 NSEC을 쓰라고 하고, 반복 횟수는 0이어야 한다(MUST)고 적는다. 반복은 권한 서버와 검증기의 계산만 늘려 서비스 거부 공격의 표면이 된다.
- 해시는 이름을 숨기는 것이 아니라 훑기를 비싸게 할 뿐이다. 짧고 흔한 이름은 사전 대입으로 되찾을 수 있다(해석). 내부 호스트 이름을 공개 영역에 두지 않는 까닭 하나가 여기 있다(8절).

### 6. 암호화된 질의 — DoT · DoH · DoQ

세 방식은 실어 나르는 것이 같고(DNS 메시지 그대로) 싣는 길만 다르다.

| 방식 | 싣는 길 | 포트 | 근거 |
|---|---|---|---|
| Do53(평문) | UDP · TCP | 53 | RFC 1035 |
| DoT | TCP 위의 TLS | TCP 853 | RFC 7858 §3.1 |
| DoH | HTTPS(HTTP/2 이상을 권한다) | 443 | RFC 8484 §5.2 |
| DoQ | QUIC | UDP 853, ALPN `doq` | RFC 9250 §4.1 · §4.1.1 |

- **DoT**: 전용 포트 853으로 TLS 연결을 맺고 그 안에 DNS 메시지를 보낸다. 853에 평문 DNS를 보내면 안 된다(RFC 7858 §3.1). 전용 포트라서 망 관리자가 알아보고 막기 쉽다(해석).
- **DoH**: DNS 질의 하나를 HTTP 요청 하나에 싣는다. `GET …/dns-query?dns=<base64url>`이나 `POST`이고, 몸의 종류는 `application/dns-message`다(RFC 8484 §4.1). 포트로는 여느 HTTPS와 구별되지 않는다(해석).
  - DoH 클라이언트는 DNS 메시지의 ID를 0으로 두라고 권한다. 요청과 응답의 짝은 HTTP가 맞추고, ID가 같아야 HTTP 캐시가 같은 질의를 알아본다(§4.1).
  - HTTP 캐시의 수명은 답에 든 가장 짧은 TTL보다 길면 안 된다(§5.1). 28의 TTL이 HTTP 층으로 그대로 옮겨 온다.
- **인증의 두 방식**(RFC 8310 §5): 엄격(Strict)은 암호화와 서버 인증이 다 되어야 하고 안 되면 실패한다. 기회적(Opportunistic)은 되는 만큼만 한다. 평문이나 인증 없는 암호화로 내려갈 수도 있으므로 능동적인 공격자를 막는다는 보장이 없다.
  - `systemd-resolved`의 `DNSOverTLS=`가 이 둘에 맞는다. `yes`는 서버가 DoT를 못 하면 질의가 전부 실패하고, `opportunistic`은 평문으로 내려가며 문서가 다운그레이드 공격에 약하다고 적는다. 기본값은 `no`다(resolved.conf(5)).
- 암호화된 리졸버를 **찾는 법**도 표준이 있다. 흔한 설정처럼 리졸버의 IP만 알 때는 클라이언트가 그 리졸버에 `_dns.resolver.arpa`의 SVCB 레코드를 물어 같은 운영자의 DoT · DoH 끝점을 알아낸다(DDR, RFC 9462 §4). DHCP와 RA의 새 옵션으로 이름까지 바로 알려 주는 방법도 있다(DNR, RFC 9463).
- **가려지는 구간은 스텁과 재귀 리졸버 사이뿐이다.** 재귀 리졸버는 질의를 그대로 보고, 재귀 리졸버가 권한 서버에 묻는 구간은 이 설정과 무관하다. 암호화된 DNS는 "누구에게 질의를 보여 줄지"를 통신사에서 리졸버 운영자로 **옮기는** 선택이다(해석). 질의를 가려도 이어지는 TLS 접속의 SNI에는 같은 이름이 평문으로 실린다(29).
- 앱이 직접 DoH를 쓰면 OS의 리졸버 설정을 건너뛴다. 사내 리졸버만 아는 이름, 사내 리졸버가 거는 차단 목록이 그 앱에는 적용되지 않는다(7절 · 장애 2).
  - 이름이 풀리느냐는 실패했을 때 어떻게 하느냐에도 달렸다. Firefox에는 두 방식이 있다. DoH를 먼저 쓰는 방식은 `NXDOMAIN` 등으로 실패하면 OS의 길로 다시 묻고, DoH만 쓰는 방식은 거기서 실패한다. `local`로 끝나는 이름과 그 망의 DNS 접미사 아래 이름은 처음부터 DoH로 묻지 않는다(같은 Firefox 문서). 앞의 방식에서도 사내 이름은 바깥 리졸버에 먼저 보인다.
  - Firefox는 이것을 피하는 신호를 둔다. 자동으로 DoH를 켜기 전에 OS의 리졸버로 `use-application-dns.net`을 풀어 보고, `NXDOMAIN`이거나 주소가 없으면 DoH를 켜지 않는다(Firefox 소스 `DoHHeuristics.sys.mjs`의 `globalCanary`). 사용자가 DoH를 직접 설정했으면 이 판단을 하지 않는다(Firefox 문서 "DNS over HTTPS (Trusted Recursive Resolver)").

### 7. 안팎이 다른 답 — split-horizon

  - *split-horizon DNS(split DNS)*: 같은 도메인에 대해 질의가 **어디서 왔느냐에 따라** 일부 또는 전부 다른 답을 주는 구성이다(RFC 9499 §6). 온 세상에서 하나뿐이어야 할 이름이 사용자에 따라 다른 뜻을 갖게 된다.

만드는 방법은 셋으로 나뉜다.

| 방법 | 가르는 기준 | 예 |
|---|---|---|
| 한 서버의 view | 질의의 출발지 주소 | BIND의 `view`와 `match-clients`(BIND 9 관리자 문서) |
| 안팎에 따로 둔 영역 | 어느 리졸버에 물었나 | 같은 이름의 공개 영역과 사설 영역(AWS Route 53 문서의 "split-view DNS") |
| 리졸버의 조건부 전달 | 이름의 접미사 | dnsmasq `--server=/도메인/서버`, `systemd-resolved`의 라우팅 도메인 |

- 조건부 전달은 "이 접미사의 이름은 저 서버에 묻는다"는 규칙이다. dnsmasq는 더 구체적인 도메인이 덜 구체적인 것보다 앞선다(dnsmasq(8) `--server`). `systemd-resolved`도 이름에 맞는 라우팅 도메인 가운데 라벨이 가장 많은 것의 서버로 보낸다(systemd-resolved(8)). 라우팅 테이블의 가장 긴 접두사 일치([08](../08-routing-and-longest-prefix-match/2-summary.md))와 같은 생각이다.
- VPN이 이 규칙을 넣는 흔한 주체다. VPN 인터페이스에 "사내 도메인은 이 링크의 DNS로"를 달면, 사내 이름만 터널 안의 리졸버로 가고 나머지는 평소의 리졸버로 간다(systemd-resolved(8)의 링크별 라우팅 도메인에서 따라 나오는 구성 — 돌려 보지 않았다).

split-horizon이 깨뜨리는 것은 넷이다.

1. **가려짐** — 안쪽 영역이 공개 영역과 이름이 같으면, 안쪽 리졸버는 그 영역의 질의를 전부 안쪽 영역에서 답한다. 안쪽 영역에 없는 이름은 공개 영역에 있어도 `NXDOMAIN`이다. Route 53 문서도 맞는 사설 영역에 그 이름이 없으면 `NXDOMAIN`을 돌려주고 공개 DNS에 다시 묻지 않는다고 적는다(공개 DNS로 되묻는 설정을 영역마다 켤 수 있다). 두 영역을 손으로 맞춰야 한다(아래 실험 · 장애 3).
2. **캐시** — 답이 위치에 따라 다른데 캐시는 위치를 모른다. 노트북이 사내에서 받은 안쪽 주소를 들고 밖으로 나가면 TTL이 다할 때까지 닿지 않는 주소를 쓴다. 밖에서 받은 `NXDOMAIN`은 부정 캐시(28)로 남는다.
3. **DNSSEC** — DNS는 누가 물어도 답이 같다는 가정으로 설계됐고, DNSSEC은 묻는 사람에 따라 답을 달리하는 수단을 주지 않는다(RFC 4033 §4). 공개 영역이 서명돼 있고 부모에 DS가 있으면, 서명 없는 안쪽 답은 검증하는 쪽에서 Bogus가 된다(장애 5).
4. **암호화된 DNS** — 앱이 바깥의 DoH 리졸버에 직접 물으면 안쪽 답을 받지 못한다(장애 2).

### 실험: 같은 이름에 안팎이 다른 답, 그리고 가려지는 이름

dnsmasq 넷을 루프백의 높은 포트에 띄웠다. "바깥"은 공개 영역의 권한 서버 노릇, "안 — 가"는 `example.com` 전체를 안쪽 영역 서버로 보내는 사내 리졸버, "안 — 나"는 안쪽 전용 하위 영역 `corp.example.com`만 스스로 답하고 나머지는 바깥으로 보내는 사내 리졸버다.

```bash
dnsmasq --port=5301 --local=/example.com/ --host-record=www.example.com,203.0.113.10 --host-record=app.example.com,203.0.113.20   # 바깥
dnsmasq --port=5302 --local=/example.com/ --host-record=app.example.com,192.0.2.20 --host-record=db.example.com,192.0.2.30        # 안쪽 영역 서버
dnsmasq --port=5303 --server=/example.com/127.0.0.1#5302 --server=127.0.0.1#5301                                                  # 안 - 가
dnsmasq --port=5304 --local=/corp.example.com/ --host-record=app.corp.example.com,192.0.2.20 --host-record=db.corp.example.com,192.0.2.30 --server=127.0.0.1#5301   # 안 - 나
```

(실험, dnsmasq 2.91 · dig 9.18.39 · Linux 7.0.0 루프백, 2026-12-24 — 3번 돌려 같은 출력. 공통 옵션 `--no-resolv --no-hosts --cache-size=0 --listen-address=127.0.0.1`은 줄였다)

```text
[바깥]     www.example.com        NOERROR   203.0.113.10
[바깥]     app.example.com        NOERROR   203.0.113.20
[바깥]     db.example.com         NXDOMAIN
[안 - 가]  www.example.com        NXDOMAIN
[안 - 가]  app.example.com        NOERROR   192.0.2.20
[안 - 가]  db.example.com         NOERROR   192.0.2.30
[안 - 나]  www.example.com        NOERROR   203.0.113.10
[안 - 나]  app.example.com        NOERROR   203.0.113.20
[안 - 나]  app.corp.example.com   NOERROR   192.0.2.20
[안 - 나]  db.corp.example.com    NOERROR   192.0.2.30
[바깥]     db.corp.example.com    NXDOMAIN
```

- "안 — 가"가 split-horizon이다. `app`은 안팎의 답이 다르고, `db`는 안에서만 있다. 그리고 **`www`가 안에서 사라졌다.** 안쪽 영역에 `www`를 옮겨 적지 않았기 때문이다.
- "안 — 나"는 같은 이름에 두 답을 두지 않는다. 안쪽 것은 이름부터 다르다(`app.corp.example.com`). 공개 이름은 어디서 물어도 같은 답이다.
- 맞바꿈: "가"는 사용자가 안팎에서 같은 주소 줄을 쓸 수 있다. 그 대신 두 영역을 맞추는 일과 위 네 가지 깨짐을 떠안는다. "나"는 이름이 하나 더 길어지고, 안쪽 이름을 밖에서 물으면 `NXDOMAIN`이다.

### 8. 내부 이름을 어디에 둘까 — 쓸 수 있는 이름과 피할 이름

내부 전용 이름을 지을 때의 선택지는 아래와 같다.

| 이름 | 상태 | 판단 |
|---|---|---|
| 가진 도메인의 하위(`corp.example.com`) | 내 것으로 등록된 공간 | 겹칠 일이 없다. 7절 실험의 "나" |
| `.internal` | ICANN 이사회가 2024-07-29에 루트 영역에 위임하지 않기로 영구 예약(결의 2024.07.29.06) | 사설 용도. 공개 DNS에는 없다 |
| `home.arpa` | 가정망용 특수 이름(RFC 8375) | 가정 · 소규모 망 |
| `.local` | mDNS 전용으로 예약(RFC 6762 §22.1) | 유니캐스트 DNS의 내부 도메인으로 쓰지 않는다(9절 · 장애 4) |
| `.test` · `.invalid` · `.example` · `.localhost` | 시험 · 문서용 특수 이름(RFC 6761) | 운영 이름으로 쓰지 않는다 |
| 등록하지 않은 최상위 이름(`.corp` · `.lan` 등) | 아무 보증 없음 | RFC 6762 부록 G는 등록하지 않은 최상위 도메인을 아예 권하지 않는다 |

- 예약된 이름이 필요한 까닭은 **새는 질의** 때문이다. 내부 이름의 질의는 설정이 어긋난 장비에서 공개 DNS로 나간다. RFC 8375 §1은 `.home`의 질의가 자주 새어 루트 서버에 닿는다는 증거가 있다고 적고 `home.arpa`로 바꿨다.
- **검증하는 리졸버와의 충돌** — 루트 영역은 서명돼 있고 `.internal`이라는 최상위 이름이 없음을 NSEC으로 증명한다(2026-12-24에 루트 서버에 물어 `int. NSEC international.`을 받았다). 그래서 공개 DNS의 눈으로 보면 `x.internal`은 "없음이 증명된 이름"이다. 안쪽 서버가 주는 답을 검증하는 쪽이 받아들이게 하려면 그 영역을 검증에서 빼 주어야 한다.
  - *부정 신뢰 앵커(NTA, negative trust anchor)*: 검증하는 리졸버에 "이 영역은 서명하지 않은 것으로 다뤄라"고 넣는 설정이다(RFC 7646 §1.1). Unbound의 `domain-insecure`, dnsmasq 2.92부터의 이름만 적은 `--trust-anchor`, `systemd-resolved`의 링크마다 넣는 `resolvectl nta`가 이것이다(unbound.conf(5), dnsmasq(8), resolvectl(1)).
  - 구현이 이미 빼 둔 이름도 있다. `systemd-resolved`는 앵커를 따로 넣지 않으면 `internal` · `corp` · `home` · `lan` · `local` · `home.arpa` 등을 부정 신뢰 앵커로 내장한다(소스 `resolved-dns-trust-anchor.c`). dnsmasq 2.91은 `--dnssec`을 켜고 `--server=/internal/서버`로 전달받은 서명 없는 답을 그대로 내주었다(2026-12-24, 2회). 가진 도메인의 하위(`corp.example.com`)는 `systemd-resolved`의 내장 목록에 없다.
  - `home.arpa`는 이 문제를 위임으로 푼다. `.arpa`에 **DS 없는 위임**을 두어 사슬을 일부러 끊는다. 검증하는 스텁이 가정망의 이름을 거절하지 않게 하려는 것이다(RFC 8375 §7).
  - `systemd-resolved` 문서도 사이트 전용 영역은 부정 또는 긍정 신뢰 앵커를 넣지 않으면 DNSSEC과 충돌한다고 적는다(resolved.conf(5) `DNSSEC=`).
- **리바인딩 방어와의 충돌** — 재귀 리졸버나 공유기는 바깥에서 온 답에 사설 대역 주소가 있으면 버리는 방어를 켜 둘 수 있다(dnsmasq `--stop-dns-rebind`, Unbound `private-address`). 사내 이름을 조건부 전달로 받는 구성에서는 그 도메인을 예외로 적어야 한다(`--rebind-domain-ok`, `private-domain`). 안 적으면 내부 이름의 답만 사라진다.

### 9. mDNS — 서버 없이 링크 안에서 이름을 푼다

  - *mDNS(Multicast DNS)*: DNS 서버 없이 같은 링크의 호스트끼리 DNS와 비슷한 질의를 멀티캐스트로 주고받는 프로토콜이다(RFC 6762). 메시지 형식은 DNS와 호환되지만 엄밀히는 DNS와 다른 프로토콜이고, 그 이름은 DNS에서 찾으라고 있는 것이 아니다(RFC 9499 §2).

```text
  유니캐스트 DNS                               mDNS
  묻는 곳   설정된 리졸버 하나                  링크의 모두: 224.0.0.251 · ff02::fb, UDP 5353
  답하는 쪽 권한 서버(위임으로 정해진다)         그 이름을 쓰는 호스트 자신
  이름      위임받은 공간                       <라벨 하나>.local — 먼저 쓴 쪽이 임자
  "없다"    NXDOMAIN                           아무도 답하지 않는다 -> 기다리다 시간 초과
  범위      온 세상                             한 링크(라우터를 넘지 않는다)
```

- 이름은 `이름.local` 꼴이고 누구나 자기 컴퓨터에 붙일 수 있다. 조건은 그 링크에서 아직 아무도 쓰지 않는다는 것뿐이다(RFC 6762 §3).
- 쓰기 전에 겹치는지 묻는다. 그 이름을 묻는 탐침(probe) 질의를 250 ms 간격으로 세 번 보내고, 마지막 탐침 뒤 250 ms까지 충돌하는 답이 없으면 쓴다(§8.1). 이름이 겹쳐 밀린 쪽은 그 이름을 쓰지 않고 새 이름을 고른다(§3). [57](../57-ipv6-operations/2-summary.md)의 주소 중복 검사(DAD)와 같은 생각이다.
- 호스트 이름 레코드의 권장 TTL은 120초다(§10).
- "없다"를 알리는 길이 좁다. 처음 설계는 물어보고 아무도 답하지 않으면 없는 것으로 보는 것이었다. 이름의 임자가 "이 이름에 그 종류의 레코드는 없다"고 답하는 길만 뒤에 더해졌다(§6.1). 임자가 없는 이름은 여전히 아무도 답하지 않는다. 그래서 없는 `.local` 이름의 풀이는 빠른 실패가 아니라 **기다림**이 된다(아래 실험).
- 서비스 찾기(DNS-SD, RFC 6763)가 그 위에 얹힌다. 프린터나 화면 공유 대상을 목록으로 보여 주는 기능이 PTR · SRV · TXT 레코드를 mDNS로 묻는 것이다.
- **인증이 없다.** 충돌을 푸는 알고리즘은 참여자가 협력한다는 전제 위에 있다(§21). 링크의 누구나 어떤 `.local` 이름이든 자기 것이라 답할 수 있으므로, 믿을 수 없는 망에서는 `.local` 이름이 기대한 상대라는 보장이 없다(§22.1). 신원은 그 위의 층(SSH 호스트 키, TLS 인증서)이 확인해야 한다.
- 응답이 같은 링크에서 왔는지는 받는 쪽이 가린다. 목적지가 mDNS의 멀티캐스트 주소인 응답은 같은 링크의 것으로 보고, 유니캐스트로 온 응답은 출발지가 내 서브넷의 주소일 때만 받는다(§11).
- 이름 풀이 라이브러리는 `.local` 질의를 **유니캐스트 DNS 서버로 보내지 말아야 한다**(SHOULD NOT, §22.1의 3). 리눅스에서는 두 곳이 이 규칙을 맡는다.
  - `nss-mdns`: `/etc/nsswitch.conf`의 `hosts:` 줄에 `mdns4_minimal [NOTFOUND=return]`을 `dns` 앞에 둔다. `.local`로 끝나는 이름은 mDNS가 맡고, 못 찾으면 DNS로 넘어가지 않고 거기서 끝난다. 다만 라벨이 둘을 넘는 이름(`a.b.local`)과, 유니캐스트 DNS가 `local`의 SOA를 돌려주는 망에서는 mDNS가 물러난다(nss-mdns README).
  - `systemd-resolved`: 기본으로 `.local` 이름을 DNS 서버로 보내지 않는다. 사이트의 DNS가 `.local`을 정의한 망에서는 그 도메인을 검색 · 라우팅 도메인으로 명시해야 풀린다. 문서는 `.local`을 DNS 서버에 정의하지 말라고 권한다(systemd-resolved(8)).

### 실험: mDNS 메시지를 손으로 만들어 읽고, `.local` 이름이 어디로 가는지 본다

실제 링크에 질의를 뿌리지 않으려고, mDNS 질의 하나와 응답 하나를 Python으로 바이트 단위로 만들어 pcap에 쓰고 `tcpdump`로 읽었다.

(실험, Python 3.12.3 · tcpdump 4.99.4(libpcap 1.10.4), 2026-12-24 — 3번 읽어 같은 출력)

```text
IP (tos 0x0, ttl 255, id 0, offset 0, flags [none], proto UDP (17), length 59)
    192.0.2.5.5353 > 224.0.0.251.5353: 0 A (QU)? printer.local. (31)
IP (tos 0x0, ttl 255, id 0, offset 0, flags [none], proto UDP (17), length 69)
    192.0.2.9.5353 > 224.0.0.251.5353: 0*- [0q] 1/0/0 printer.local. (Cache flush) A 192.0.2.9 (41)
```

- 질의 ID가 `0`이다. 멀티캐스트 질의는 ID를 0으로 둔다(§18.1). 받는 쪽은 ID로 짝을 맞추지 않고, 들리는 응답에서 쓸 만한 답을 다 가져간다.
- `(QU)`는 질문의 클래스 칸 맨 윗비트다. "답을 유니캐스트로 달라"는 뜻이다(§5.4 · §18.12). 막 링크에 붙은 호스트가 모두의 캐시를 흔들지 않고 답만 받으려고 쓴다.
- 응답은 질문 절이 없고(`[0q]`) AA 비트가 켜져 있으며(`*`), 목적지가 멀티캐스트 주소다. 링크의 모두가 듣고 자기 캐시를 고치고, 이름이 겹치면 드러난다. 질문이 `QU`였어도 응답하는 쪽이 그 레코드를 최근(TTL의 4분의 1 안)에 멀티캐스트로 알린 적이 없으면 멀티캐스트로 답한다(§5.4). `(Cache flush)`는 레코드의 클래스 칸 맨 윗비트로, "이 이름 · 종류의 레코드는 이것이 전부이니, 1초보다 오래된 것은 버려라"는 뜻이다(§10.2 · §18.13).
- IP의 TTL이 255다. 응답은 255로 보내라고 권한다(§11). 까닭은 옛 초안을 따른 질의자와의 호환이다. 그런 질의자는 57의 NDP처럼 TTL이 255가 아닌 패킷을 버린다. 지금의 규칙은 TTL이 아니라 위에 적은 목적지와 출발지 주소로 가린다.

이어서 이 PC에서 없는 이름 셋을 풀어 걸리는 시간을 쟀다. `hosts:` 줄은 `files mdns4_minimal [NOTFOUND=return] dns`이고, avahi-daemon이 떠 있으며, `resolv.conf`는 `systemd-resolved`의 스텁을 가리킨다.

(실험, Ubuntu 24.04 · glibc `getent hosts` · libnss-mdns 0.15.1 · systemd 255, 2026-12-24 — 첫 줄 3회, 나머지 2회씩 같은 값)

```text
getent hosts nosuch-host-zz.local        5.00 s  (exit 2)
getent hosts nosuch-zz.corp.local        0.00 s  (exit 2)
getent hosts nosuch-host-zz.example      0.02 s  (exit 2)
resolvectl query nosuch-zz.corp.local    resolve call failed: No appropriate name servers or networks for name found
```

- 라벨이 둘인 `.local` 이름은 mDNS 모듈이 맡아 5초를 기다린 뒤 실패했고, `[NOTFOUND=return]` 때문에 DNS로 넘어가지 않았다. `nss-mdns`는 avahi-daemon에 묻고, avahi는 이름 하나를 푸는 제한 시간을 5,000 ms로 둔다(avahi 0.8 소스 `resolve-host-name.c`의 `TIMEOUT_MSEC`).
- 라벨이 셋인 `.local` 이름은 mDNS 모듈이 물러나 `dns`로 넘어갔다. 그런데 스텁인 `systemd-resolved`가 `.local`을 DNS 서버로 보내지 않아 곧바로 실패했다.
- 사내 도메인이 `.local`이면 이 장비에서 사내 이름이 이 두 길 가운데 하나로 빠진다(장애 4).

## 쓰이는 자료구조·알고리즘

- **해시 사슬과 전자 서명** — DS는 자식 키의 해시이고, 그 DS를 부모가 서명한다. 인증서 사슬([30](../30-x509-and-chain-validation/2-summary.md))과 같은 꼴이되, 믿음의 뿌리가 인증 기관 여럿이 아니라 루트 영역 하나이고 사슬이 도메인의 위임을 그대로 따른다.
- **정렬된 목록으로 "없음"을 증명** — NSEC은 이름을 정해진 차례로 늘어놓은 연결 리스트다. 찾는 값이 이웃한 두 항목 사이에 있음을 보이면 없음이 증명된다. NSEC3는 같은 일을 해시값의 차례 위에서 한다.
- **가장 긴 접미사 일치** — 조건부 전달과 라우팅 도메인은 이름의 접미사가 가장 길게 맞는 규칙을 고른다. [08](../08-routing-and-longest-prefix-match/2-summary.md)의 가장 긴 접두사 일치를 라벨 단위로 뒤에서부터 한 것이다.

## 적용 — 풀어나가는 법

### 1. 이 이름이 서명됐는지, 내 리졸버가 검증하는지 본다

증상은 "어떤 리졸버에서만 `SERVFAIL`"이다. 원리는 검증하는 리졸버만 Bogus를 실패로 돌린다는 것이다. 아래 차례로 확인한다.

```bash
dig example.com A | grep -E 'status|flags'       # flags 에 ad 가 있으면 내 리졸버가 검증했다
dig +cd example.com A                            # SERVFAIL 이 사라지면 원인은 DNSSEC 검증
dig example.com A | grep EDE                     # 6 Bogus · 7 Signature Expired · 9 DNSKEY Missing
dig +cd +dnssec +multi example.com DNSKEY        # 키 태그와 flags(257/256), RRSIG 의 만료 시각
dig +cd +dnssec example.com A                    # 그 이름의 RRSIG 만료 시각(레코드 묶음마다 다르다)
dig example.com DS                               # 부모가 가진 DS 의 키 태그가 위의 257 키와 같은가
delv +cd example.com A                           # 리졸버를 믿지 않고 직접 검증
resolvectl status | grep -E 'DNSSEC|DNSOverTLS'  # 이 호스트의 스텁이 검증 · 암호화를 하는가
```

- 서명을 들여다볼 때도 `+cd`를 붙인다. 검증하는 리졸버는 Bogus인 영역의 DNSKEY도 `SERVFAIL`로만 답한다(`dnssec-failed.org`로 확인).
- `ad`가 없다고 서명이 없는 것은 아니다. 내 리졸버가 검증하지 않는 것일 수 있다. 서명 여부는 DS와 DNSKEY로 본다.
- 이 PC(Ubuntu 24.04, systemd 255)의 `resolvectl status`는 링크마다 `-DNSOverTLS DNSSEC=no/unsupported`였다. 문서의 기본값은 `DNSSEC=allow-downgrade`이지만 배포판이 다르게 빌드할 수 있다. 문서가 아니라 `resolvectl`로 확인한다.
- 내 영역에 DNSSEC을 켜는 차례는 한 방향이다. 영역을 서명하고, 바깥에서 DNSKEY와 RRSIG가 보이는지 확인한 **다음에** 부모(등록 대행자)에 DS를 올린다. 끌 때는 거꾸로 DS부터 내리고 캐시가 비기를 기다린다. 차례가 바뀌면 그 사이가 Bogus다(3절에서 따라 나오는 차례 — 해석).
- 감시할 것은 가장 이른 RRSIG 만료 시각이다. 인증서 만료 감시([32](../32-mtls-and-cert-operations/2-summary.md))와 같은 종류의 일이다.

### 2. 내부 이름을 설계한다

쉬운 기준 하나: **같은 이름이 안팎에서 다른 뜻을 갖지 않게 한다.** 그러면 7절의 네 가지 깨짐이 함께 사라진다.

1. 가진 도메인 아래에 내부 전용 하위 영역을 둔다(`corp.example.com`). 가진 도메인이 없으면 `.internal`을 쓴다.
2. 그 영역은 안쪽 권한 서버에만 두고, 사내 리졸버 · VPN에 조건부 전달 한 줄을 넣는다.
3. 검증하는 리졸버나 스텁이 있으면 그 영역이 검증에서 빠져 있는지 보고, 아니면 부정 신뢰 앵커를 넣는다(8절).
4. 리바인딩 방어를 켠 리졸버에는 그 도메인을 예외로 적는다(8절).
5. `.local`과 등록하지 않은 최상위 이름은 쓰지 않는다.

### 3. 암호화된 DNS를 켜기 전에 확인할 것

```bash
dig +tls   @<리졸버> example.com A     # DoT 가 되는가 (TCP 853)
dig +https @<리졸버> example.com A     # DoH 가 되는가
curl --doh-url https://<리졸버>/dns-query -sv https://example.com/ -o /dev/null 2>&1 | grep -i doh
```

- 2026-12-24에 이 PC(dig 9.18.39 · curl 8.5.0)에서 공용 리졸버 하나에 돌렸다. `dig`의 `SERVER:` 줄 끝이 평문은 `#53 … (UDP)`, `+tls`는 `#853 … (TLS)`, `+https`는 `#443 … (HTTPS)`였고 셋 다 `NOERROR`였다. `curl`은 A와 AAAA의 DoH 요청 둘을 보낸 뒤 접속했다(`a DoH request is completed`가 두 줄).
- 켜기 전에 답할 물음은 셋이다. 질의를 누구에게 보여 줄 것인가(6절). 리졸버를 인증할 정보가 있는가(엄격 방식은 이것이 없으면 실패한다. `systemd-resolved`의 `DNSOverTLS=yes`는 이름을 적어 두면 이름으로, 없으면 서버의 IP로 인증서를 견준다 — resolved.conf(5)). 사내 이름과 사내 차단 정책이 그 길로도 통하는가(7절).
- 사내망을 운영하는 쪽이라면 브라우저의 자동 DoH가 사내 리졸버를 건너뛰지 않게 한다. 사내 리졸버가 `use-application-dns.net`에 `NXDOMAIN`을 답하게 하거나(6절), 관리되는 기기에는 브라우저 정책으로 정한다(해석).

## 장애 시나리오와 대처

### 1. 서버는 멀쩡한데 도메인 전체가 일부 사용자에게만 SERVFAIL이다

- **현상**: 어느 시각부터 특정 통신사 · 공용 리졸버를 쓰는 사용자만 도메인의 모든 이름에 접속하지 못한다. 권한 서버와 웹 서버는 정상이다.
- **보이는 형태**: 그 리졸버에서 `status: SERVFAIL`. `dig +cd`로는 답이 온다. EDE를 지원하는 리졸버면 응답에 `EDE: 7 (Signature Expired)`이나 `EDE: 9 (DNSKEY Missing)`이 붙는다. 애플리케이션에서 보이는 꼴은 27의 장애 1과 같다(`UnknownHostException`, `EAI_AGAIN`).
- **원인**: 둘 가운데 하나가 흔하다. 다시 서명하는 작업이 멎어 RRSIG가 만료됐다(2절). 또는 KSK를 갈거나 DNS 사업자를 옮기면서 부모의 DS가 지금의 DNSKEY와 맞지 않게 됐다(3절). 검증하지 않는 리졸버는 영향이 없어 "일부만" 안 된다.
- **대처**
  - `dig +cd +dnssec DNSKEY`와 `dig DS`로 키 태그를 견주고 RRSIG의 만료 시각을 본다(적용 1).
  - 서명 만료면 다시 서명한다. DS 불일치면 부모의 DS를 지금의 KSK에 맞추거나, 급하면 DS를 내려 Insecure로 돌린다. 부모 쪽 TTL만큼은 기다려야 한다.
  - 리졸버 운영자는 그 영역에 임시로 부정 신뢰 앵커를 넣을 수 있다. RFC 7646은 이것이 임시 수단이라고 적는다.

### 2. 사내 이름이 브라우저에서만(또는 VPN을 켠 뒤에만) 풀리지 않는다

- **현상**: `wiki.corp.example.com`이 `curl`과 `getent hosts`로는 풀리는데 브라우저는 "사이트를 찾을 수 없음"이다. 또는 VPN을 붙인 뒤 사내 이름만 풀리지 않는다.
- **보이는 형태**: 브라우저의 이름 풀이 실패 화면. 같은 이름을 OS의 길로 풀면 안쪽 주소가 나온다. split-horizon(7절의 "가")이면 브라우저만 공개 주소로 가서 다른 화면을 본다.
- **원인**: 브라우저가 DoH로 바깥 리졸버에 직접 묻는다. 그 리졸버는 안쪽 영역을 모른다(6절 · 7절). 실패하면 OS의 길로 되묻는 방식의 브라우저에서는 드러나지 않고, DoH만 쓰게 둔 브라우저에서 드러난다. VPN의 경우는 사내 도메인을 터널의 DNS로 보내는 라우팅 도메인이 빠졌거나, 반대로 터널의 DNS가 모든 질의를 받게 돼 있는 것이다.
- **대처**
  - 브라우저의 보안 DNS 설정을 꺼 본다. 꺼서 풀리면 원인이 확정된다. 그 뒤 사내 리졸버가 `use-application-dns.net`에 `NXDOMAIN`을 답하게 하거나 브라우저 정책으로 DoH를 사내 리졸버에 맞춘다(적용 3).
  - VPN은 `resolvectl status`로 링크마다의 DNS 서버와 도메인을 보고, 사내 도메인이 터널 링크에 달려 있는지 확인한다.

### 3. 안쪽 DNS에 영역을 만든 뒤 공개 사이트가 사내에서만 사라졌다

- **현상**: 내부 서비스 몇 개를 `example.com` 아래 이름으로 안쪽 DNS에 올렸다. 그 뒤 사내에서만 회사 홈페이지와 메일이 안 된다.
- **보이는 형태**: 사내 리졸버에서 `www.example.com`이 `NXDOMAIN`, 바깥 리졸버에서는 정상(7절 실험의 "안 — 가"). 메일은 MX 조회가 실패해 발송이 밀린다.
- **원인**: 안쪽 영역이 공개 영역과 이름이 같아 영역 전체를 가린다. 안쪽 영역에 옮겨 적지 않은 레코드는 사내에서 없는 이름이 된다. 공개 쪽에 레코드를 더할 때마다 같은 일이 되풀이된다.
- **대처**
  - 급한 불은 빠진 레코드를 안쪽 영역에 더해 끈다. `NXDOMAIN`은 부정 캐시에 남으므로 SOA의 값만큼 기다리거나 캐시를 비운다(28).
  - 근본은 이름을 가르는 것이다. 내부 서비스를 `corp.example.com` 같은 전용 하위 영역으로 옮기고 조건부 전달을 그 영역으로 좁힌다(적용 2).
  - 같은 이름을 유지해야 하면 안쪽 영역을 공개 영역에서 생성해 맞춘다.

### 4. 사내 도메인이 `.local`인데 리눅스 장비에서 사내 이름이 풀리지 않는다

- **현상**: 디렉터리 서비스의 도메인이 `corp.local`이다. 리눅스 서버와 개발자 노트북에서 사내 이름이 풀리지 않거나 몇 초씩 걸린다. `dig`로 사내 DNS에 직접 물으면 답이 온다.
- **보이는 형태**: `getent hosts db1.corp.local`이 곧바로 실패하고, `resolvectl query`는 "No appropriate name servers or networks for name found"를 낸다. 라벨이 둘인 이름(`db1.local`)은 몇 초를 기다린 뒤 실패한다(9절 실험에서는 5.00초). 애플리케이션은 연결 타임아웃이 아니라 이름 풀이 실패를 낸다.
- **원인**: `.local`은 mDNS 전용 이름이라 이름 풀이의 앞단이 DNS 서버로 보내지 않는다. 라벨이 둘이면 `mdns4_minimal [NOTFOUND=return]`이 mDNS에서 끝내고, 그 밖에는 `systemd-resolved`가 `.local`을 DNS 서버로 보내지 않는다(9절). `dig @서버`는 이 길을 거치지 않으므로 멀쩡해 보인다(27의 "앱과 같은 경로로 먼저").
- **대처**
  - `systemd-resolved`를 쓰면 그 도메인을 링크의 검색 · 라우팅 도메인으로 명시한다(systemd-resolved(8)).
  - 라벨이 둘인 이름까지 DNS로 보내야 하면, 유니캐스트 DNS가 `local`의 SOA를 답하는지 본다. 답하면 `nss-mdns`가 물러나게 돼 있다(nss-mdns README).
  - 근본은 도메인을 옮기는 것이다. 새로 짓는 망에는 `.local`을 쓰지 않는다(RFC 6762 부록 G).

### 5. 검증을 켠 뒤 내부 영역만 SERVFAIL이다

- **현상**: 사내 재귀 리졸버나 호스트의 스텁에 DNSSEC 검증을 켰다. 공개 이름은 잘 풀리는데 내부 이름만 전부 실패한다.
- **보이는 형태**: 내부 이름에 `SERVFAIL`, `+cd`를 붙이면 답이 온다. 리졸버 로그에 그 영역의 검증 실패가 남는다.
- **원인**: 내부 영역의 답에는 서명이 없는데, 공개 DNS의 사슬은 그 이름이 서명돼 있어야 한다거나(부모에 DS가 있는 도메인의 안쪽 판) 아예 없다고(`.internal`, 등록하지 않은 최상위 이름) 증명한다. 검증기에게는 위조된 답과 구별되지 않는다(7절의 3 · 8절). 그 이름을 이미 검증에서 빼 둔 구현에서는 생기지 않는다(8절).
- **대처**
  - 그 영역에 부정 신뢰 앵커를 넣는다(Unbound `domain-insecure`, dnsmasq 2.92부터의 이름만 적은 `--trust-anchor`). 범위는 내부 영역으로만 좁힌다.
  - 가진 도메인의 하위 영역을 쓰는 구성이면 길이 둘이다. 공개 부모 영역에 그 하위로 가는 위임을 DS 없이 두면 그 아래가 Insecure로 확정된다(3절). 또는 내부 영역도 서명하고 부모에 DS를 올린다(RFC 9704 §7의 첫 문단).

## 핵심 문장

- DNSSEC은 데이터에 서명해 답이 진짜임을 보이고, DoT · DoH는 스텁과 리졸버 사이의 길을 가린다. 한쪽이 다른 쪽을 대신하지 못한다.
- 신뢰 사슬은 위임을 따라 내려간다. 부모의 DS가 자식 KSK의 해시이고, DS를 올린 뒤에는 서명이 만료되거나 키가 어긋나면 "서명 안 함"이 아니라 Bogus, 곧 `SERVFAIL`이다.
- 검증하는 리졸버만 실패를 돌려주므로 DNSSEC 고장은 "일부 사용자만 안 된다"로 보인다. `+cd`로 답이 오면 검증 실패다.
- 암호화된 DNS는 질의를 보는 주체를 길목에서 리졸버 운영자로 옮긴다. 앱이 직접 쓰면 OS의 리졸버와 사내 이름을 건너뛴다.
- 같은 이름에 안팎이 다른 답을 주면 가려짐 · 캐시 · DNSSEC · 암호화된 DNS의 네 곳이 깨진다. 내부 이름은 전용 하위 영역이나 `.internal`로 이름부터 가른다.
- mDNS는 링크의 모두에게 물어 `.local` 이름을 푼다. 인증이 없고 링크를 넘지 않으며, `.local` 이름은 유니캐스트 DNS로 가지 않는다.

## 관련 주제·근거

- 선행
  - [27-dns-resolution](../27-dns-resolution/2-summary.md) — 스텁 · 재귀 리졸버 · 권한 서버, 위임, RCODE, `SERVFAIL`과 `+cd`.
  - [28-dns-caching-and-ttl](../28-dns-caching-and-ttl/2-summary.md) — TTL, 부정 캐시, 검색 도메인과 ndots, `resolv.conf`.
- 후속·연결
  - [29-tls-handshake](../29-tls-handshake/2-summary.md) — 읽는 차례의 다음. DoT와 DoH가 얹히는 TLS. [30-x509-and-chain-validation](../30-x509-and-chain-validation/2-summary.md) — 인증서 사슬과 신뢰 앵커. [32-mtls-and-cert-operations](../32-mtls-and-cert-operations/2-summary.md) — 만료 감시.
  - [08-routing-and-longest-prefix-match](../08-routing-and-longest-prefix-match/2-summary.md) — 가장 긴 일치. [57-ipv6-operations](../57-ipv6-operations/2-summary.md) — 주소 중복 검사, Hop Limit 255.
  - [50-network-diagnostics](../50-network-diagnostics/2-summary.md) — `dig`의 옵션. [52-network-symptom-index](../52-network-symptom-index/2-summary.md) — `SERVFAIL` · `NXDOMAIN`에서 원인으로. [56-container-and-cluster-networking](../56-container-and-cluster-networking/2-summary.md) — 컨테이너 DNS. [55-vpn-tunnels-and-overlay-networks](../55-vpn-tunnels-and-overlay-networks/2-summary.md) — VPN.
- 표준
  - RFC 4033 "DNS Security Introduction and Requirements" §3 · §3.1 · §4 · §5 · §7 · §8.1 · §8.2 <https://www.rfc-editor.org/rfc/rfc4033.html> · RFC 4034 "Resource Records for the DNS Security Extensions" §2.1.1 · §3.1 · §3.1.5 · §4 · §5.1.4 · 부록 B <https://www.rfc-editor.org/rfc/rfc4034.html> · RFC 4035 "Protocol Modifications for the DNS Security Extensions" §3.1.3.2 · §3.2.3 · §4.3 · §5.2 · §5.3.3 · §5.5 <https://www.rfc-editor.org/rfc/rfc4035.html>
  - RFC 9364 "DNS Security Extensions (DNSSEC)"(BCP 237) <https://www.rfc-editor.org/rfc/rfc9364.html> · RFC 6781 "DNSSEC Operational Practices, Version 2" §3.1 <https://www.rfc-editor.org/rfc/rfc6781.html> · RFC 5155 "DNSSEC Hashed Authenticated Denial of Existence" §1 · §5 · §6 <https://www.rfc-editor.org/rfc/rfc5155.html> · RFC 4470 "Minimally Covering NSEC Records and DNSSEC On-line Signing" §1 <https://www.rfc-editor.org/rfc/rfc4470.html> · RFC 9276 "Guidance for NSEC3 Parameter Settings" §3.1 <https://www.rfc-editor.org/rfc/rfc9276.html>
  - RFC 9904 "DNSSEC Cryptographic Algorithm Recommendation Update Process"(2025-11, RFC 8624 대체) <https://www.rfc-editor.org/rfc/rfc9904.html> · IANA "DNS Security Algorithm Numbers"(2026-12-24에 받은 표) <https://www.iana.org/assignments/dns-sec-alg-numbers/dns-sec-alg-numbers.xhtml> · IANA 루트 신뢰 앵커 <https://data.iana.org/root-anchors/root-anchors.xml>
  - RFC 8914 "Extended DNS Errors" §4.7 · §4.8 · §4.10 <https://www.rfc-editor.org/rfc/rfc8914.html> · RFC 7646 "Definition and Use of DNSSEC Negative Trust Anchors" §1 · §1.1 <https://www.rfc-editor.org/rfc/rfc7646.html>
  - RFC 7858 "Specification for DNS over Transport Layer Security (TLS)" §3.1 <https://www.rfc-editor.org/rfc/rfc7858.html> · RFC 8310 "Usage Profiles for DNS over TLS and DNS over DTLS" §5 <https://www.rfc-editor.org/rfc/rfc8310.html> · RFC 8484 "DNS Queries over HTTPS (DoH)" §4.1 · §5.1 <https://www.rfc-editor.org/rfc/rfc8484.html> · RFC 9250 "DNS over Dedicated QUIC Connections" §4.1 · §4.1.1 <https://www.rfc-editor.org/rfc/rfc9250.html> · RFC 9462 "Discovery of Designated Resolvers" §1 · §4 <https://www.rfc-editor.org/rfc/rfc9462.html> · RFC 9463 "DHCP and Router Advertisement Options for the Discovery of Network-designated Resolvers (DNR)" 초록 <https://www.rfc-editor.org/rfc/rfc9463.html>
  - RFC 9499 "DNS Terminology" §2(mDNS) · §6(Split DNS · View) · §11(검증 상태) <https://www.rfc-editor.org/rfc/rfc9499.html> · RFC 9704 "Establishing Local DNS Authority in Validated Split-Horizon Environments" §7 <https://www.rfc-editor.org/rfc/rfc9704.html>
  - RFC 6762 "Multicast DNS" §3 · §5.4 · §6.1 · §8.1 · §10 · §10.2 · §11 · §18.1 · §18.12 · §18.13 · §21 · §22.1 · 부록 G <https://www.rfc-editor.org/rfc/rfc6762.html> · RFC 6763 "DNS-Based Service Discovery" <https://www.rfc-editor.org/rfc/rfc6763.html>
  - RFC 6761 "Special-Use Domain Names" §6.2 <https://www.rfc-editor.org/rfc/rfc6761.html> · RFC 8375 "Special-Use Domain 'home.arpa.'" §1 · §7 <https://www.rfc-editor.org/rfc/rfc8375.html> · IANA "Special-Use Domain Names" 등록부 <https://www.iana.org/assignments/special-use-domain-names/special-use-domain-names.xhtml> · ICANN 이사회 결의 2024.07.29.06(`.INTERNAL`의 예약) <https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-special-meeting-of-the-icann-board-29-07-2024-en>
- 구현의 문서(2026-12-24에 받은 것)
  - resolved.conf(5) — `DNSSEC=` · `DNSOverTLS=` <https://www.freedesktop.org/software/systemd/man/latest/resolved.conf.html> · systemd-resolved.service(8) — `.local`과 라우팅 도메인 <https://www.freedesktop.org/software/systemd/man/latest/systemd-resolved.service.html> · 내장 부정 신뢰 앵커(systemd 255 소스) <https://github.com/systemd/systemd/blob/v255/src/resolve/resolved-dns-trust-anchor.c>
  - dnsmasq(8) — `--server` · `--stop-dns-rebind` · `--rebind-domain-ok` · `--dnssec` · `--trust-anchor` <https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html>(최신 판의 매뉴얼. 이름만 적은 `--trust-anchor`는 이 PC의 2.91이 받지 않는다) · unbound.conf(5) — `domain-insecure` · `private-address` · `private-domain` <https://github.com/NLnetLabs/unbound/blob/master/doc/unbound.conf.rst> · BIND 9 관리자 문서의 `view` · `match-clients` <https://gitlab.isc.org/isc-projects/bind9/-/blob/main/doc/arm/reference.rst> · delv(1) — 이 PC의 BIND 9.18.39
  - nss-mdns 0.15.1 README — `mdns4_minimal`, 두 라벨 제한, SOA 확인 <https://github.com/avahi/nss-mdns/blob/v0.15.1/README.md> · avahi 0.8 소스의 이름 풀이 제한 시간 <https://github.com/avahi/avahi/blob/v0.8/avahi-core/resolve-host-name.c> · resolvectl(1) — 이 PC의 systemd 255
  - AWS Route 53 개발자 안내서 "Considerations when working with a private hosted zone"(Split-view DNS) <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-considerations.html>
  - Firefox 소스 `toolkit/components/doh/DoHHeuristics.sys.mjs`(`globalCanary`) <https://github.com/mozilla-firefox/firefox/blob/main/toolkit/components/doh/DoHHeuristics.sys.mjs> · Firefox 문서 "DNS over HTTPS (Trusted Recursive Resolver)" <https://github.com/mozilla-firefox/firefox/blob/main/netwerk/docs/dns/dns-over-https-trr.md> · curl `--doh-url` <https://github.com/curl/curl/blob/master/docs/cmdline-opts/doh-url.md>
- 실험 목록
  - `example.com`의 DS와 DNSKEY를 받아 SHA-256 다이제스트와 키 태그를 직접 계산 — Python 3.12.3, dig 9.18.39. 3회 같은 값(2026-12-24).
  - `dig` · `dig +cd` · `delv`로 서명된 영역 · 서명 없는 영역 · 일부러 깨 둔 영역(`dnssec-failed.org`)을 질의 — 검증하는 공용 리졸버, 각 2회(2026-12-24). 같은 날 루트 서버에서 루트 DNSKEY의 서명 키 태그와 `internal.`의 NSEC 증명을 봤다(각 1회).
  - 루트 서버의 NSEC 답과 `com` 서버의 NSEC3 답을 받고 NSEC3 해시를 직접 계산해 견줌 — 1회(2026-12-24).
  - 같은 리졸버에 평문 · DoT · DoH로 질의(dig), curl 8.5.0의 `--doh-url` — 각 1회(2026-12-24).
  - dnsmasq 2.91 넷으로 안팎이 다른 답과 가려짐을 재현 — Linux 7.0.0 루프백, 3회 같은 출력(2026-12-24).
  - 손으로 만든 mDNS 질의 · 응답 pcap을 tcpdump 4.99.4로 읽음(3회), `getent hosts`로 없는 `.local` 이름 둘(라벨 둘 · 셋)과 `.example` 이름의 풀이 시간을 잼 — Ubuntu 24.04, libnss-mdns 0.15.1, systemd 255(2026-12-24).
  - 검증을 켠 dnsmasq 2.91에 서명 없는 `.internal` 영역을 조건부 전달로 붙여 질의 — 2회(2026-12-24). 이름만 적은 `--trust-anchor`는 `bad trust anchor`로 거절됐다.
  - 돌리지 않은 것: 영역을 직접 서명하고 키를 가는 일(서명 도구가 이 PC에 없다), 검증하는 리졸버에 부정 신뢰 앵커를 넣는 일, BIND의 view, VPN의 라우팅 도메인, 브라우저의 DoH와 카나리아 도메인의 동작, 실제 링크에서의 mDNS 탐침과 충돌. 이 부분은 표준과 구현의 문서 · 소스에서 옮겼다.
