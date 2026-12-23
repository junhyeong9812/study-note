# network/57-ipv6-operations — IPv6 운영: 이웃 탐색(NDP)과 주소 자동 설정, 듀얼 스택과 Happy Eyeballs, NAT 없는 방화벽 — 정리 (힌트)

## 해결하는 문제

[07](../07-ip-addressing-cidr/2-summary.md)은 IPv6 주소의 표기와 종류까지를 다뤘다. [05](../05-arp/2-summary.md)는 IPv4 주소를 MAC으로 바꾸는 ARP, [12](../12-dhcp/2-summary.md)는 서버가 주소를 빌려주는 DHCP였다.\
이 주제는 그 셋의 IPv6 쪽이다. IPv6에서는 ARP가 없고, 주소와 기본 게이트웨이를 받는 길이 DHCP와 다르며, [11](../11-nat-and-conntrack/2-summary.md)의 NAT가 사이에 없다.\
읽는 자리는 12 뒤, [13](../13-routing-protocols-ospf-bgp/2-summary.md) 앞이다. 뒤로는 [27](../27-dns-resolution/2-summary.md)의 AAAA 레코드, [48](../48-firewalls-and-network-policy/2-summary.md)의 방화벽, [49](../49-what-happens-when-url/2-summary.md)가 두 줄로 지나간 Happy Eyeballs가 이 글에 기댄다.\
구글이 재는 IPv6 사용 비율이 2026년에 처음 50%에 닿았다(APNIC 블로그 2026-04-28). 서버를 운영하면 IPv6는 "언젠가"가 아니라 이미 들어오는 트래픽이다.

풀려는 문제는 이렇다.\
서버의 인터페이스를 보니 아무도 넣지 않은 IPv6 주소가 두세 개 붙어 있다. 누가 주었고, 기본 게이트웨이는 어디서 왔나.\
방화벽은 IPv4 규칙만 손봤는데, 이 서버는 IPv6로도 닿는다. 사설 주소도 NAT도 없다면 무엇이 밖에서 오는 연결을 막아 주나.\
도메인에 AAAA 레코드를 더했더니 대부분은 멀쩡한데 몇몇 클라이언트만 접속이 수십 초씩 걸린다.

쉬운 예: 새 아파트 단지에 입주한다.\
옛 단지에서는 관리사무소가 동·호수를 정해 주고 장부에 적었다. 장부가 꽉 차면 새 집은 번호를 받지 못했다.\
새 단지는 입구 게시판에 "이 단지의 주소 앞부분은 이것, 택배는 정문 경비실로"라고만 붙여 둔다. 집마다 뒷부분을 스스로 짓고, "이 번호 쓰는 집 있습니까"를 한 번 물어본 뒤 쓴다. 장부는 없다.\
앞부분이 온 세상에서 통하는 주소라, 대문을 잠그는 일은 주소 체계가 아니라 대문(방화벽)이 따로 맡는다.

똑같은 구조다.\
관리사무소와 장부가 DHCP 서버와 리스 표, 게시판이 라우터 광고(RA), 스스로 지은 뒷부분이 인터페이스 ID, 한 번 물어보는 일이 주소 중복 검사(DAD)다.

실무 예:
- IPv4 방화벽은 닫아 두었는데 DB 포트가 IPv6 주소로 열려 있다(장애 3).
- AAAA를 달자 일부 클라이언트만 느려지거나 타임아웃이 난다(장애 1).
- 방화벽에서 ICMPv6를 통째로 막았더니 IPv6만 아예 안 된다(장애 2).

## 동작·원리

NDP는 RFC 4861, 주소 자동 설정은 RFC 4862, 주소 고르기는 RFC 6724, Happy Eyeballs는 RFC 8305를 따라 적는다. 리눅스의 값은 커널 v7.0의 `ip-sysctl.rst`에서 옮겼다.\
이 PC에서는 네트워크 네임스페이스를 만들 권한이 없어 실제 링크에서 NDP를 주고받지는 못했다. 실험은 사용자 권한으로 되는 것 셋을 돌렸다.

### 1. NDP — ARP · 라우터 찾기 · 리다이렉트를 ICMPv6 하나로

  - *NDP(Neighbor Discovery Protocol, 이웃 탐색)*: 같은 링크의 노드끼리 서로의 링크 계층 주소와 라우터를 찾는 프로토콜이다. ICMPv6 메시지 다섯 가지로 이루어진다(RFC 4861 §4).

아래 표는 그 다섯 메시지가 누구에게서 누구에게 가고 무슨 일을 하는지 견준 것이다.

| 메시지 | ICMPv6 타입 | 보내는 쪽 → 받는 쪽 | 하는 일 |
|---|---|---|---|
| RS(Router Solicitation) | 133 | 호스트 → 모든 라우터(`ff02::2`) | "라우터 있으면 지금 광고해 달라" |
| RA(Router Advertisement) | 134 | 라우터 → 모든 노드(`ff02::1`) 또는 물은 호스트 | 기본 게이트웨이 · 접두사 · MTU를 알린다 |
| NS(Neighbor Solicitation) | 135 | 노드 → 목표의 요청 노드 멀티캐스트 | "이 주소의 MAC은?" (ARP 요청의 자리) |
| NA(Neighbor Advertisement) | 136 | 목표 → 물은 노드 | "내 MAC은 이것" (ARP 응답의 자리) |
| Redirect | 137 | 라우터 → 호스트 | "그 목적지는 저 다음 홉이 더 낫다" |

- RFC 4861 §3.1은 NDP가 IPv4의 ARP, ICMP 라우터 찾기, ICMP 리다이렉트를 합친 것에 해당한다고 적는다. IPv4에서는 따로 놀던 셋이 한 프로토콜이 됐다.
- NDP는 IP 위의 ICMPv6에 실린다. ARP는 IP가 아닌 별도의 이더넷 종류였다(05). 그래서 **ICMPv6를 막는 방화벽 규칙은 주소 풀이까지 막는다**(8절).
- 받는 쪽은 Hop Limit이 255가 아닌 NDP 메시지를 버린다(RFC 4861 §6.1.1 · §6.1.2 · §7.1.1 · §7.1.2 · §8.1). 라우터를 하나라도 지나면 255보다 작아지므로, 255는 "같은 링크에서 보냈다"는 증거다. 링크 밖의 누군가가 가짜 RA나 리다이렉트를 보내는 길이 이것으로 막힌다(§3.1).
- RA와 Redirect의 출발지는 라우터의 **링크 로컬 주소**여야 한다(§6.1.2 · §8.1). 그래서 IPv6 호스트의 기본 경로는 `default via fe80::…` 꼴이다. 망의 글로벌 접두사가 바뀌어도 라우터를 가리키는 주소는 그대로다(§3.1).

### 2. 주소 풀이 — 브로드캐스트 대신 요청 노드 멀티캐스트

```text
  목표 주소                2001:db8:1:1:0:ff00:42:8329
  아래 24비트                                  42:8329
  요청 노드 멀티캐스트     ff02::1:ff42:8329              (ff02::1:ff00:0/104 + 아래 24비트)
  이더넷 목적지 MAC        33:33:ff:42:83:29              (33:33 + 멀티캐스트 주소의 아래 32비트)

  [호스트 A] -- NS: "2001:db8:1:1:0:ff00:42:8329 의 MAC 은?" --> 33:33:ff:42:83:29 를 듣는 노드만 받는다
  [호스트 A] <-- NA: "00:00:5e:00:53:42" (유니캐스트) ---------- [목표 B]
```

  - *요청 노드 멀티캐스트 주소(solicited-node multicast address)*: 유니캐스트 주소의 아래 24비트를 `ff02::1:ff00:0/104` 뒤에 붙여 만든 멀티캐스트 주소다(RFC 4291 §2.7.1). 노드는 자기 유니캐스트 주소마다 이 주소를 듣는다(§2.8).
- 07이 적었듯 IPv6에는 브로드캐스트가 없다. ARP는 "이 주소 누구냐"를 링크의 전원에게 뿌렸지만, NS는 **목표의 요청 노드 멀티캐스트**로 간다(RFC 4861 §7.2.2).
- 이더넷에서는 멀티캐스트 주소의 아래 32비트 앞에 `33:33`을 붙인 MAC으로 보낸다(RFC 2464 §7). 네트워크 카드는 가입한 멀티캐스트의 프레임만 받으므로([04](../04-ethernet-and-mac/2-summary.md)), 그 MAC을 듣지 않는 노드는 이 물음을 보지도 않는다.
- RFC 4861 §3.1은 이 방식이 주소 풀이의 멀티캐스트를 1,600만(2^24) 개 주소에 흩어, 목표가 아닌 노드가 받는 인터럽트를 크게 줄인다고 적는다.
- NS에는 묻는 쪽의 MAC이 옵션으로 실려 있어(§7.2.2), 목표는 답을 유니캐스트로 돌려준다. 출발지가 `::`인 물음(4절의 DAD)에는 돌려줄 주소가 없어 모든 노드(`ff02::1`)에게 답한다(§7.2.4). NA의 플래그 셋은 R(보낸 쪽이 라우터) · S(물음에 대한 답) · O(기존 캐시를 덮어쓰라)다(§4.4).
- 답을 받아 채운 이웃 캐시와 그 상태(REACHABLE · STALE · PROBE · FAILED)는 ARP와 같은 기계다. 리눅스가 ARP에도 NDP의 상태 기계를 쓰기 때문이고, 상태의 뜻과 타이머는 05에 있다.
- 다음 홉을 정하는 법도 05와 같은 물음이다. 호스트는 목적지를 **접두사 목록**에서 찾아 같은 링크인지 본다. 같은 링크면 목적지가 곧 다음 홉이고, 아니면 기본 라우터 목록에서 라우터를 고른다(§5.2).

### 실험: NS · NA · RS · RA를 손으로 만들어 tcpdump로 읽는다

네 메시지를 RFC 4861의 헤더 꼴대로 **손으로 이어 붙여** 파일에 쓰고 `tcpdump`로 읽었다. 커널이 주고받은 패킷이 아니다.\
MAC은 문서용 대역(`00:00:5e:00:53:xx`)이고, 체크섬은 직접 계산해 넣었다. `tcpdump`가 찍은 "reading from file" 한 줄은 옮기지 않았다.

(실험, Python 3.12.3 · tcpdump 4.99.4(libpcap 1.10.4) · Ubuntu 24.04, 2026-12-24 — 3번 돌려 같은 출력)

```text
목표 주소           2001:db8:1:1:0:ff00:42:8329
요청 노드 멀티캐스트 ff02::1:ff42:8329
이더넷 목적지 MAC    33:33:ff:42:83:29
--- tcpdump -n -t -e -v -r - < out.pcap ---
00:00:5e:00:53:0a > 33:33:ff:42:83:29, ethertype IPv6 (0x86dd), length 86: (hlim 255, next-header ICMPv6 (58) payload length: 32) 2001:db8:1:1::a > ff02::1:ff42:8329: [icmp6 sum ok] ICMP6, neighbor solicitation, length 32, who has 2001:db8:1:1:0:ff00:42:8329
	  source link-address option (1), length 8 (1): 00:00:5e:00:53:0a
00:00:5e:00:53:42 > 00:00:5e:00:53:0a, ethertype IPv6 (0x86dd), length 86: (hlim 255, next-header ICMPv6 (58) payload length: 32) 2001:db8:1:1:0:ff00:42:8329 > 2001:db8:1:1::a: [icmp6 sum ok] ICMP6, neighbor advertisement, length 32, tgt is 2001:db8:1:1:0:ff00:42:8329, Flags [solicited, override]
	  destination link-address option (2), length 8 (1): 00:00:5e:00:53:42
00:00:5e:00:53:0a > 33:33:00:00:00:02, ethertype IPv6 (0x86dd), length 70: (hlim 255, next-header ICMPv6 (58) payload length: 16) fe80::200:5eff:fe00:530a > ff02::2: [icmp6 sum ok] ICMP6, router solicitation, length 16
	  source link-address option (1), length 8 (1): 00:00:5e:00:53:0a
00:00:5e:00:53:01 > 33:33:00:00:00:01, ethertype IPv6 (0x86dd), length 142: (hlim 255, next-header ICMPv6 (58) payload length: 88) fe80::1 > ff02::1: [icmp6 sum ok] ICMP6, router advertisement, length 88
	hop limit 64, Flags [none], pref medium, router lifetime 1800s, reachable time 0ms, retrans timer 0ms
	  source link-address option (1), length 8 (1): 00:00:5e:00:53:01
	  mtu option (5), length 8 (1):  1500
	  prefix info option (3), length 32 (4): 2001:db8:1:1::/64, Flags [onlink, auto], valid time 2592000s, pref. time 604800s
	  rdnss option (25), length 24 (3):  lifetime 1800s, addr: 2001:db8:1:1::53
```

- 첫 줄(NS): IPv6 목적지가 목표의 요청 노드 멀티캐스트이고, 이더넷 목적지가 `33:33:ff:42:83:29`다. 브로드캐스트 `ff:ff:ff:ff:ff:ff`가 아니다. 넷 다 `hlim 255`이고, 받는 쪽은 이 값이 아니면 버린다(1절).
- 둘째 줄(NA): 목적지가 물은 호스트의 MAC이다. 플래그는 `solicited, override`다.
- 넷째 줄(RA): 출발지가 링크 로컬 `fe80::1`이다. 호스트의 기본 게이트웨이가 되는 주소가 이것이다. 옵션의 뜻은 3절에서 읽는다.

### 3. 라우터 광고(RA) — 기본 게이트웨이와 접두사는 여기서 온다

RA 한 장이 DHCP의 "서브넷 마스크 · 게이트웨이 · DNS"에 해당하는 것을 싣는다. 위 실험의 넷째 줄을 칸마다 읽으면 이렇다(RFC 4861 §4.2 · §4.6).

- **router lifetime 1800s** — 이 라우터를 기본 라우터로 쓸 수 있는 시간이다. 0이면 "나는 기본 라우터가 아니다"이고 호스트는 기본 라우터 목록에 넣지 않는다. 기본값은 광고 간격 최댓값의 세 배다(§6.2.1).
- **Flags [none]** — M과 O 플래그가 둘 다 꺼져 있다. DHCPv6로 받을 것이 없다는 뜻이다(5절).
- **prefix info … Flags [onlink, auto]** — 접두사 하나와 플래그 둘이다.
  - L(on-link): 이 접두사의 주소는 같은 링크에 있다. 호스트가 접두사 목록에 넣어 2절의 "같은 링크인가"에 쓴다.
  - A(autonomous): 이 접두사로 주소를 스스로 만들어도 된다(4절).
  - valid time · pref. time: 그렇게 만든 주소의 수명이다. 기본값은 30일과 7일이다(§6.2.1).
- **mtu option** — 링크의 MTU를 라우터가 알려 준다. 링크의 노드들이 같은 값을 쓰게 하려는 것이다(§3.1).
- **rdnss option** — 재귀 DNS 서버의 주소다. RFC 4861에는 없는 옵션으로 RFC 8106이 정한다(타입 25, 검색 도메인 목록은 타입 31).

RA는 두 경우에 나온다.\
라우터가 주기적으로 모든 노드에게 보낸다. 간격은 최솟값과 최댓값 사이의 무작위 값이고 최댓값의 기본은 600초다(§6.2.1 · §6.2.4).\
막 켜진 호스트는 그때까지 기다리지 않고 RS를 보내 재촉한다. RFC 4861은 4초 간격으로 세 번까지라고 적는다(§6.3.7 · §10). 이것을 고친 RFC 7559는 기본 경로를 주는 RA가 올 때까지 간격을 늘려 가며 계속 보내게 한다(§2 · §2.1).

- RA는 인증이 없다. 링크에 붙은 누구라도 RA를 보낼 수 있고, 호스트는 그것으로 기본 경로와 주소를 바꾼다. 실수로 켜진 것이든 공격이든 가짜 RA는 링크의 호스트를 부분적으로 또는 통째로 못 쓰게 만든다(RFC 9099 §2.3.2.1 — 장애 4).
- 리눅스는 **패킷을 전달하는 장비(라우터)이면 RA를 듣지 않는다**. `accept_ra`의 기본 동작이 "전달이 꺼져 있으면 받고, 켜져 있으면 받지 않는다"다. 컨테이너나 VPN 때문에 전달을 켠 호스트가 IPv6 기본 경로를 잃는 까닭이 이것이다. 전달을 켜는 순간 커널은 RA로 배운 기본 경로를 지운다(커널 v7.0 `rt6_purge_dflt_routers`). RA로 만든 주소는 더 갱신되지 않아 수명이 끝나면 사라진다(해석). 전달을 켠 채로 RA를 받으려면 `accept_ra=2`로 둔다(`ip-sysctl.rst`). 이 값이면 기본 경로도 지우지 않는다.
- 커널이 아니라 **네트워크 관리 데몬이 RA를 처리하는 호스트도 있다.** systemd-networkd는 커널의 RA 처리를 늘 끄고 스스로 처리한다(systemd.network(5) `IPv6AcceptRA=`). NetworkManager도 기본(`ipv6.method auto`)에서 RA를 스스로 쓴다(nm-settings-nmcli(5)). 그런 호스트에서는 `accept_ra`가 0이어도 RA로 주소와 경로를 받는다. NetworkManager를 쓰는 이 PC의 유선 인터페이스도 `accept_ra`가 0이었다.

### 4. SLAAC — 호스트가 스스로 주소를 만든다

  - *SLAAC(Stateless Address Autoconfiguration, 상태 없는 주소 자동 설정)*: 호스트가 RA의 접두사에 자기가 정한 인터페이스 ID를 붙여 주소를 만드는 방식이다(RFC 4862). 누가 어느 주소를 쓰는지 적어 두는 서버가 없어서 "상태 없는"이다.

```text
  (1) 링크 로컬 주소를 만든다        fe80::/64 + 인터페이스 ID          상태: tentative
  (2) DAD                           NS(출발지 ::, 목표 = 그 주소) -> 요청 노드 멀티캐스트
                                    1초 동안 NA 가 없으면 내 것                 -> preferred
  (3) RS 를 보낸다                   -> ff02::2
  (4) RA 를 받는다                   접두사 2001:db8:1:1::/64, A 플래그
  (5) 글로벌 주소를 만든다           접두사 + 인터페이스 ID                     tentative -> DAD -> preferred
  (6) 기본 경로를 넣는다             default via <RA 의 출발지(링크 로컬)>
```

- **링크 로컬 주소가 먼저다.** RA를 받기 전에도 인터페이스마다 `fe80::/64`의 주소를 하나 만든다(RFC 4862 §5.3). 라우터가 없어도 같은 링크 안에서 통하고, 이웃 탐색에 쓰라고 둔 주소다. 이 주소는 라우터를 넘지 못한다(RFC 4291 §2.5.6).
- **DAD(Duplicate Address Detection, 주소 중복 검사)** — 주소를 쓰기 전에 그 주소를 목표로 NS를 보낸다. 출발지는 지정 안 됨 주소 `::`다. 아직 그 주소가 내 것이 아니기 때문이다(§5.4.2). 누군가 NA로 답하면 그 주소를 쓰지 못한다.
  - 검사 중인 주소는 tentative(잠정) 상태이고, 그 주소로 온 다른 패킷은 버린다(§2 · §5.4). 기본은 NS 한 번에 1초 기다림이다(`DupAddrDetectTransmits` 1 · RFC 4861 `RETRANS_TIMER` 1,000 ms). 그래서 검사를 시작한 뒤 주소를 쓸 수 있기까지 1초쯤 걸린다(계산). 시작하기 전에 0~1초의 무작위 지연이 더 붙기도 한다(§5.4.2).
  - 손으로 넣은 주소와 DHCPv6로 받은 주소도 DAD를 거친다(§5.4). 05의 ARP Probe가 IPv4에서 하는 일이다.
- **접두사는 /64여야 한다.** 접두사 길이와 인터페이스 ID 길이의 합이 128이 아니면 호스트는 그 접두사 옵션을 무시한다(§5.5.3). 이더넷의 인터페이스 ID가 64비트이므로(07), /64가 아닌 접두사를 광고하면 SLAAC가 조용히 일어나지 않는다.
- **인터페이스 ID를 무엇으로 짓나** — 세 가지가 있다.
  - MAC에서 만든다(modified EUI-64): MAC 가운데에 `ff:fe`를 끼우고 한 비트를 뒤집는다(RFC 2464 §4). 위 실험의 `fe80::200:5eff:fe00:530a`가 MAC `00:00:5e:00:53:0a`에서 나온 것이다. 어느 망에 가도 뒷부분이 같아 기기를 추적할 수 있고, 제조사 번호가 드러나 주소 탐색의 범위를 좁혀 준다(RFC 7217 §1).
  - 안정적이되 속이 보이지 않게(RFC 7217): 접두사와 비밀값을 섞어 만든다. 같은 망에서는 같은 주소이고 망을 옮기면 달라진다. RFC 8064는 이것을 기본으로 쓰고 MAC을 넣는 방식은 기본으로 쓰지 말라고 권한다(§3).
  - 임시 주소(RFC 8981): 무작위 인터페이스 ID로 주소를 **하나 더** 만들어 나가는 연결에 쓰고 주기적으로 바꾼다. 기본 수명은 선호 1일 · 유효 2일이다(§3.8).
- 그래서 한 인터페이스에 주소가 셋 이상 붙는 것이 보통이다. 링크 로컬 하나, 안정 주소 하나, 임시 주소 하나 이상이다.
- **수명이 둘이다** — 선호 수명이 끝나면 주소는 deprecated(쓰지 말 것)가 된다. 새 연결의 출발지로는 쓰지 않지만 그 주소로 오가던 패킷은 그대로 전달된다. 유효 수명이 끝나면 주소가 사라진다(RFC 4862 §2). 망의 접두사를 바꿀 때 기존 연결을 끊지 않고 옮겨 가게 하는 장치다.
  - RA가 유효 수명을 2시간보다 짧게 줄이려 하면 호스트는 2시간으로만 줄인다. 남은 수명이 이미 2시간 아래면 그대로 둔다. 가짜 RA 한 장이 링크의 모든 주소를 곧바로 없애는 공격을 막으려는 것이다. 선호 수명은 받은 값으로 곧바로 바뀐다(§5.5.3 e).
- 리눅스에서는 `addr_gen_mode`(0 = EUI-64, 2 · 3 = RFC 7217)와 `use_tempaddr`(0 이하 = 끔, 1 = 만들되 안정 주소를 먼저 씀, 2 이상 = 임시 주소를 먼저 씀)가 이것을 정한다. 커널의 기본은 둘 다 0이고(`ip-sysctl.rst`), 이 PC(Ubuntu 24.04)는 `use_tempaddr`가 2였다.

### 5. DHCPv6와 RA의 M · O 플래그 — 누가 무엇을 주나

IPv6에는 DHCP도 있다. 다만 맡는 범위가 IPv4와 다르다. 아래 표는 RA의 플래그 조합마다 무엇이 어디서 오는지를 견준 것이다(RFC 4861 §4.2, RFC 8504 §8).

| 구성 | RA의 플래그 | 주소 | 기본 게이트웨이 | DNS 서버 |
|---|---|---|---|---|
| SLAAC만 | M=0, O=0, 접두사 A=1 | 호스트가 만든다 | RA | RA의 RDNSS 옵션 |
| SLAAC + 상태 없는 DHCPv6 | M=0, O=1, 접두사 A=1 | 호스트가 만든다 | RA | DHCPv6 |
| 상태 있는 DHCPv6 | M=1 | DHCPv6 서버가 준다 | RA | DHCPv6 |

- **기본 게이트웨이는 어느 구성에서도 RA에서 온다.** RFC 8504 §8.2는 정의된 DHCPv6 게이트웨이 옵션이 없다고 적고, DHCPv6를 쓰는 노드도 기본 라우터와 같은 링크의 접두사는 RA에서 알아낸다고 한다. DHCPv4가 주소 · 마스크 · 게이트웨이 · DNS를 한 번에 주던 것(12)과 다르다.
  - 그래서 "DHCPv6 서버는 살아 있는데 IPv6만 밖으로 안 나간다"면 RA부터 본다.
- M 플래그는 "주소를 DHCPv6로 받을 수 있다", O 플래그는 "주소 밖의 설정을 DHCPv6로 받을 수 있다"다(RFC 4861 §4.2).
- 상태 없는 DHCPv6는 주소를 빌리지 않고 설정만 묻는다. 메시지는 Information-request와 Reply 둘뿐이다(RFC 9915 §6.1).
- DHCPv6의 규격은 2026년 1월에 RFC 9915로 새로 나와 RFC 8415를 대체했다. 클라이언트는 UDP 546, 서버와 릴레이는 547을 듣는다(§7.2). 클라이언트를 MAC이 아니라 DUID(DHCP Unique Identifier)로 식별한다(§11). DHCPv4의 예약을 MAC으로 옮겨 적으면 맞지 않는다.
- DHCPv6는 주소 하나가 아니라 **접두사를 통째로** 넘겨줄 수도 있다(IA_PD, 접두사 위임). 가정의 공유기가 통신사에서 접두사를 받아 안쪽 링크에 /64씩 광고하는 데 쓰인다(RFC 9915 §6.3).

### 6. 듀얼 스택 — 주소가 둘이면 어느 쪽으로 가나

  - *듀얼 스택(dual stack)*: 한 호스트가 IPv4와 IPv6를 함께 쓰는 구성이다. 인터페이스에 두 주소 체계(address family)의 주소가 다 있고, 이름 하나에 A와 AAAA 레코드가 다 있다.

**나가는 쪽** — 이름을 풀면 주소가 여럿 나온다. 어느 것부터 시도할지는 `getaddrinfo`가 돌려주는 차례가 정하고, 그 정렬 규칙을 정한 표준이 RFC 6724다.

```text
  접두사           우선순위   라벨
  ::1/128              50      0     루프백
  ::/0                 40      1     그 밖의 IPv6 (글로벌 주소)
  ::ffff:0:0/96        35      4     IPv4 (IPv4-mapped 로 바꿔 찾는다)
  fc00::/7              3     13     ULA
```

- 위 표가 RFC 6724가 정한 기본 정책 표의 일부다(§2.1). 목적지 후보마다 가장 길게 맞는 줄을 찾아 우선순위가 높은 것을 앞에 둔다(§6의 규칙 6).
- 글로벌 IPv6(40)가 IPv4(35)보다 높다. RFC 6724 §10.3은 이 표가 두 쪽이 똑같이 쓸 만할 때 IPv6를 먼저 쓰게 만든다고 적는다. 우선순위보다 앞선 규칙도 있다. 호스트의 IPv6 주소가 링크 로컬뿐이면 주소의 범위가 맞는 IPv4 목적지가 앞에 온다(규칙 2, §10.3의 둘째 예).
- ULA(`fc00::/7`, 07)의 우선순위는 3으로 IPv4보다 낮다. 안쪽 이름에 ULA의 AAAA와 사설 IPv4의 A를 함께 달면 이 표로는 IPv4가 먼저 시도된다(표에서 따라 나오는 결과 — 해석).
- **ULA와 IPv4의 차례는 표준과 구현이 갈린다.** 쓰는 시스템에서 확인할 일이다.
  - 2026년 11월에 나온 RFC 10076이 RFC 6724의 이 표를 고쳤다. `fc00::/7`은 30, IPv4는 20이 되어 차례가 뒤집힌다. 자기 망의 것으로 확인된 ULA 접두사는 45로 글로벌 IPv6보다도 앞선다(§3.1 · §3.3).
  - glibc는 2.39와 2026-12-24의 최신 소스 모두 더 옛 RFC 3484의 값을 쓴다. IPv4가 10이고 ULA의 줄이 따로 없어 `::/0`의 40에 맞으므로, 기본 설정으로는 ULA가 앞선다(소스 `nss/getaddrinfo.c`에서 읽은 것 — 돌려 보지 않았다). 표는 `/etc/gai.conf`로 바꾼다(gai.conf(5)).
  - 글로벌 IPv6가 IPv4보다 앞서는 것은 세 표가 모두 같다.
- 런타임이 차례를 바꾸기도 한다. Java는 기본값이 IPv4 주소를 먼저 쓰는 것이다(`java.net.preferIPv6Addresses`의 기본 false — JDK 21 Networking Properties). 같은 호스트에서 `curl`과 JVM이 다른 주소 체계로 나가는 까닭이다.

**받는 쪽** — IPv6 소켓 하나가 IPv4 연결도 받을 수 있다.

- `AF_INET6` 소켓은 `IPV6_V6ONLY`를 켜지 않으면 IPv4 통신에도 쓰인다. 이 옵션은 기본이 꺼짐이다(RFC 3493 §5.3). 리눅스에서는 `net.ipv6.bindv6only`가 그 기본값을 정하고 기본은 0이다(`ip-sysctl.rst`).
- 그런 소켓에 들어온 IPv4 상대는 IPv4-mapped 주소 `::ffff:a.b.c.d`로 보인다(07). 로그의 클라이언트 주소, IP 허용 목록, 요청 한도의 키가 이 꼴로 바뀐다(장애 5).
- `ss -ltn`은 둘을 다르게 찍는다. 두 주소 체계를 다 받는 소켓은 `*:포트`, IPv6만 받는 소켓은 `[::]:포트`다(아래 실험과 같은 날 이 PC에서 확인, iproute2 6.1.0).
- IPv4를 아예 없앤 망도 있다. 그런 망의 클라이언트는 NAT64(RFC 6146)가 IPv4 서버로 바꿔 이어 주고, DNS64(RFC 6147)가 A 레코드에서 AAAA를 지어 준다. 이 길은 이름을 거쳐야 하므로, 코드에 IPv4 주소를 글자로 박아 두면 따로 처리가 필요하다(RFC 8305 §7.1).

### 실험: 소켓 하나로 IPv4 손님도 받는다

`AF_INET6` 소켓을 `::`에 묶고 루프백의 두 주소로 접속했다. 한 번은 옵션을 건드리지 않고, 한 번은 `IPV6_V6ONLY`를 켰다.

(실험, Python 3.12.3 · Linux 7.0.0 · `net.ipv6.bindv6only = 0`, 2026-12-24 — 5번 돌려 같은 출력)

```text
[기본값 그대로] bind [::]  getsockopt(IPV6_V6ONLY) = 0
  ::1       -> connected  서버가 본 상대 주소: ::1
  127.0.0.1 -> connected  서버가 본 상대 주소: ::ffff:127.0.0.1
  같은 포트에 0.0.0.0 으로 따로 bind: OSError (errno 98)
[IPV6_V6ONLY=1] bind [::]  getsockopt(IPV6_V6ONLY) = 1
  ::1       -> connected  서버가 본 상대 주소: ::1
  127.0.0.1 -> ConnectionRefusedError
  같은 포트에 0.0.0.0 으로 따로 bind: 성공
```

- 기본값: IPv4로 온 연결이 받아들여지고 상대 주소가 `::ffff:127.0.0.1`로 보인다. 같은 포트의 IPv4 자리를 이 소켓이 이미 차지하고 있어, `0.0.0.0`에 따로 묶으려 하면 errno 98(`EADDRINUSE`)이다.
- `IPV6_V6ONLY=1`: IPv4 접속은 거절되고, 같은 포트에 IPv4 소켓을 따로 열 수 있다. RFC 3493 §5.3이 드는 쓰임(같은 포트에 IPv4용과 IPv6용 프로세스를 따로 띄운다)이 이것이다.

### 7. Happy Eyeballs — 한쪽이 고장 나도 기다리지 않는다

듀얼 스택의 약점은 "주소는 있는데 길이 없는" IPv6다. 호스트에 글로벌 IPv6 주소가 있지만 어딘가에서 패킷이 조용히 버려지면, IPv6를 먼저 시도한 클라이언트는 SYN의 재전송이 다 끝날 때까지 기다린다.\
리눅스의 기본값으로는 그 시간이 131초다(`tcp_syn_retries` 6 — `ip-sysctl.rst`). RFC 6724 §10.3.1도 IPv6를 먼저 쓰는 기본 정책이 이런 호스트에서 원치 않는 타임아웃을 만든다고 적는다.

  - *Happy Eyeballs*: 두 주소 체계의 주소로 **시차를 두고 나란히** 연결을 시도해 먼저 붙은 쪽을 쓰는 알고리즘이다(RFC 8305).

```text
  t=0        AAAA 질의, 곧바로 A 질의            (답을 둘 다 기다리지 않는다)
  AAAA 도착   IPv6 주소로 첫 연결 시도
  +250 ms    아직 안 붙었으면 IPv4 주소로 둘째 시도   (첫 시도는 그대로 둔다)
  +250 ms    다음 주소 ...
  먼저 붙은 연결을 쓰고 나머지 시도는 취소한다
```

- **이름 풀이도 나란히** — AAAA를 먼저, A를 바로 이어 보내고 둘 다 오기를 기다리지 않는다. A가 먼저 오면 AAAA를 50 ms만 더 기다린다(RFC 8305 §3). IPv6에 먼저 기회를 주되 느린 AAAA 답에 붙잡히지 않으려는 것이다.
- **주소를 섞는다** — RFC 6724로 정렬한 뒤 주소 체계를 번갈아 놓는다. 첫 주소가 IPv6면 둘째는 IPv4다(§4). IPv6 주소가 열 개여도 둘째 시도는 IPv4다.
- **시도 사이의 간격** — 권장 기본은 250 ms다. 최소 100 ms를 권하고 10 ms보다 짧아서는 안 되며, 최대는 2초를 권한다(§5 · §8). 하한이 있는 까닭은 손실이 많은 망에서 시도가 몰려 혼잡을 키우지 않게 하려는 것이다(§5).
- **동시에 다 보내지 않는다** — §5는 망의 부하를 까닭으로 연결 시도를 한꺼번에 시작하지 말라고 적는다. IPv6가 간격 안에 붙으면 IPv4 쪽은 시도조차 하지 않는다. 멀쩡해도 왕복이 간격보다 길면 IPv4 시도도 나간다.

구현마다 기본값이 다르다. 아래 표는 이 글을 쓰며 문서로 확인한 것이다.

| 클라이언트 | Happy Eyeballs | 기다림의 기본값 | 근거 |
|---|---|---|---|
| curl | 켜져 있다 | 200 ms | `--happy-eyeballs-timeout-ms`의 설명(8.5.0) |
| Node.js | v20부터 기본으로 켜져 있다. 나란히가 아니라, 기다림이 지나면 그 시도를 끝내고 다음 주소로 간다 | v24까지 250 ms, v26은 500 ms | `net` 문서의 `autoSelectFamily`, 소스 `src/node_options.h` |
| Python `asyncio` | `happy_eyeballs_delay`를 줘야 켜진다 | 없음(문서가 0.25를 권한다) | `loop.create_connection` 문서(3.12) |
| Python `socket.create_connection` | 없다 — 주소를 차례로 시도한다 | 해당 없음 | `socket` 문서(3.12) |

- **대가는 고장이 숨는다는 것이다.** RFC 8305 §9.3은 설정 실수로 IPv6가 계속 실패해도 IPv4가 되면 운영자가 문제를 알아채기 어렵다고 적고, 두 주소 체계를 따로 살피는 바깥의 감시를 권한다. 브라우저 사용자는 멀쩡한데 Happy Eyeballs가 없는 배치 작업만 느린 일이 그래서 생긴다(장애 1).
- 다음 버전(v3)은 SVCB · HTTPS 레코드를 함께 물어 HTTP/3 같은 프로토콜의 지원 여부까지 경주에 넣는다. 2026-12-24에 확인한 상태는 IETF 작업 그룹의 마지막 의견 수렴 단계의 초안(`draft-ietf-happy-happyeyeballs-v3-06`)이고 아직 RFC가 아니다.

### 실험: IPv6가 조용히 버려질 때 — 차례로 시도하는 쪽과 Happy Eyeballs

루프백에 서버 둘을 띄웠다. `127.0.0.1`의 포트는 정상이다. `::1`의 같은 포트는 `listen(0)`으로 열고 받지 않은 채 대기열을 채워, 그 뒤의 SYN이 **답 없이 버려지게** 했다([15](../15-tcp-handshake-and-backlog/2-summary.md)의 accept 큐가 찬 상태).\
이름 풀이의 결과는 `[::1, 127.0.0.1]`로 고정했다(curl은 `--resolve`, Python은 이벤트 루프의 `getaddrinfo`를 바꿔치기).

(실험, curl 8.5.0 · Linux 7.0.0 · 루프백, 2026-12-24 — 5번 돌린 범위. 연결까지의 시간과 붙은 주소. (가) `::1`이 SYN을 버린다 (나) `::1`의 포트가 닫혀 곧바로 거절한다 (다) `::1`도 정상이다)

```text
(가) 기본값              0.200658 ~ 0.201769s -> 127.0.0.1
(가) 기다림 1000 ms      1.000623 ~ 1.001527s -> 127.0.0.1
(가) IPv6 만(-6), 3초 한도 3.002256 ~ 3.002886s -> 실패(exit 28)
(나) 기본값              0.000388 ~ 0.000667s -> 127.0.0.1
(다) 기본값              0.000254 ~ 0.000354s -> ::1
```

(실험, Python 3.12.3 `asyncio.open_connection` · 같은 서버 (가), 2026-12-24 — `happy`는 `happy_eyeballs_delay=0.25`로 3번 같은 값. `sequential`은 옵션 없이, 첫 줄은 5초에서 끊었고 둘째 줄은 끊지 않고 1번)

```text
happy        0.25 s  연결됨 -> 127.0.0.1
sequential   5.01 s  기다리다 그만둠(아직 첫 주소를 시도하는 중)
sequential 135.95 s  연결됨 -> 127.0.0.1
```

- (가): curl은 200 ms 뒤 IPv4를 시도해 붙는다. 기다림을 1000 ms로 늘리면 그만큼 늦어진다. 사용자가 느끼는 값은 "기다림 + IPv4 연결 시간"이다.
- (나): IPv6가 **거절**(RST)을 돌려주면 기다림 없이 곧바로 다음 주소로 간다. 느려지는 것은 조용히 버려질 때뿐이다. 48의 drop과 reject의 차이가 여기서 200 ms 대 0 ms로 보인다.
- (다): IPv6가 멀쩡하면 IPv6로 붙는다. IPv4는 시도하지 않는다.
- `sequential`: 옵션 없는 `asyncio`는 첫 주소가 실패할 때까지 다음 주소로 가지 않는다. 끊지 않고 두니 135.95초 뒤에야 IPv4로 붙었다. 커널 문서가 적은 131초보다 조금 길었다.

### 8. NAT 없는 방화벽 — 주소가 공인이어도 닫혀 있게

IPv4의 사설망에서는 "밖에서 안으로 먼저 걸 수 없다"가 공짜로 따라왔다. 그것이 NAT 덕이라고 여기기 쉽다.\
RFC 4864 §2.2는 그렇지 않다고 적는다. 헤더의 주소 비트를 바꾸는 일 자체는 보안을 주지 않는다. 막아 주던 것은 NAT가 **안에서 나간 흐름만 기억한다**는 점이고, 그만큼의 보호는 기본적인 상태 방화벽으로도 얻는다.

- IPv6 호스트는 글로벌 주소를 가진다. 사이에 주소를 바꾸는 장비가 없으므로, 라우터가 전달만 하면 밖에서 온 SYN이 호스트의 포트까지 그대로 닿는다. 그래서 **상태 방화벽이 NAT의 자리를 맡는다.** RFC 6092는 가정용 IPv6 게이트웨이의 목표로 "안쪽 노드에서 시작한 트래픽이 필터의 상태를 만들게 해, 믿지 못할 바깥의 영향을 막는 것"을 든다(§2). 나간 흐름의 답만 들이고 밖에서 시작한 것은 버린다. 원리는 48의 상태 추적과 같다.
- 방화벽 규칙은 **주소 체계마다 따로** 있다. `iptables`의 규칙은 IPv4 패킷만, `ip6tables`의 규칙은 IPv6 패킷만 본다. nftables의 `inet` 테이블은 IPv4와 IPv6를 함께 다룬다(nft(8) "ADDRESS FAMILIES"). IPv4 쪽만 닫으면 IPv6 쪽은 열린 채다(장애 3).
- **ICMPv6를 통째로 막으면 안 된다.** IPv4에서는 ICMP를 다 막아도 ARP는 살아 있었다. IPv6에서는 주소 풀이와 라우터 찾기가 ICMPv6다. RFC 4890은 버려서는 안 되는 것을 이렇게 적는다.
  - 지나가는 트래픽(§4.3.1): Destination Unreachable(1), Packet Too Big(2), Time Exceeded(3)의 코드 0, Parameter Problem(4)의 코드 1 · 2, Echo Request · Reply(128 · 129).
  - 그 노드가 직접 받는 트래픽(§4.4.1): 위의 것에 더해 RS · RA · NS · NA(133부터 136까지)와 멀티캐스트 수신자 보고(130 · 131 · 132 · 143) 등.
  - Packet Too Big이 막히면 IPv6에서는 길이 없다. 라우터가 쪼개 주지 않기 때문이다([10](../10-fragmentation-mtu-pmtud/2-summary.md)).
- **스캔이 어렵다는 것은 방화벽을 대신하지 못한다.** /64 서브넷 하나에 주소가 2^64개라 IPv4처럼 대역을 차례로 두드려 호스트를 찾기는 어렵다(RFC 4864 §4.2). 그러나 같은 글이 인터페이스 ID가 규칙적으로 놓여 있으면 그 보호가 사라진다고 적는다. 서버의 주소는 AAAA 레코드로 공개돼 있기도 하다(해석).
- **링크 안쪽의 위협은 따로 있다.**
  - 가짜 RA: 3절. 스위치가 허락된 포트 밖에서 온 RA를 버리게 하는 RA-Guard가 대책이다(RFC 6105).
  - 이웃 캐시 고갈: 누군가 /64 안의 없는 주소들로 패킷을 쏟아부으면 라우터가 그 주소마다 주소 풀이를 시도한다. 단순한 구현은 새 이웃을 등록하지 못하게 된다(RFC 6583). IPv4의 작은 서브넷에서는 없던 문제다.

## 쓰이는 자료구조·알고리즘

- **해시 표** — 이웃 캐시(IPv6 주소 → MAC과 상태). 구조와 넘침은 05와 같다. [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md). 방화벽이 나간 흐름을 기억하는 상태 추적 표도 해시 표다(11 · 48의 conntrack).
- **가장 긴 접두사 일치** — 접두사 목록으로 "같은 링크인가"를 정하고(RFC 4861 §5.2), 주소 정책 표에서 우선순위와 라벨을 찾는다. RFC 6724 §2.1은 정책 표를 "라우팅 표와 비슷한, 가장 길게 맞는 접두사를 찾는 표"라고 부른다. [08](../08-routing-and-longest-prefix-match/2-summary.md) · [data-structure/09-trie](../../data-structure/09-trie/2-summary.md).
- **수명이 달린 표와 타이머** — 기본 라우터 목록, 접두사 목록, 주소마다의 선호 · 유효 수명. RA가 올 때마다 타이머를 다시 맞추고, 끝나면 항목을 지운다(RFC 4861 §6.3.5).
- **무작위 지연** — RA의 간격을 무작위로 해 라우터들의 광고가 같은 때에 몰리지 않게 하고, 첫 RS와 DAD 앞에 무작위 지연을 넣어 정전 뒤 한꺼번에 켜진 노드들이 같은 순간에 보내지 않게 한다(RFC 4861 §6.2.4 · §6.3.7, RFC 4862 §5.4.2).
- **시차를 둔 경주** — Happy Eyeballs. 후보를 정렬하고, 일정 간격으로 하나씩 출발시키고, 먼저 끝난 것을 쓰고 나머지를 취소한다.

## 적용 — 풀어나가는 법

### 1. 내 호스트의 IPv6 상태를 읽는다

쉬운 예부터. 새 집에 들어가면 먼저 문패(내 주소), 정문(나가는 길), 이웃집 목록을 본다. 호스트에서도 같은 셋을 본다.

아래 명령은 iproute2 · `sysctl` · `tcpdump`의 것이다. 이 PC에서는 `sysctl`(인터페이스 이름 자리에 `default`)과 `ss`를 돌렸고 `tcpdump`의 필터는 실험의 파일로 확인했다. 이 PC에 글로벌 IPv6가 없어 **출력은 싣지 않았다**.

```bash
ip -6 addr show dev eth0        # 주소마다 scope(link · global)와 표시: tentative · dadfailed · deprecated · temporary
ip -6 route show                # default via fe80::… dev eth0 proto ra  <- RA 로 배운 기본 경로
ip -6 neigh show                # 이웃 캐시와 상태 (05 의 ip neigh 와 같은 꼴)
sysctl net.ipv6.conf.eth0.accept_ra net.ipv6.conf.all.forwarding net.ipv6.conf.eth0.use_tempaddr
tcpdump -ni eth0 'icmp6 and ip6[40] >= 133 and ip6[40] <= 137'   # NDP 다섯 가지만
ss -ltn                         # *:포트 = 두 주소 체계 다, [::]:포트 = IPv6 만, 0.0.0.0:포트 = IPv4 만
```

- `ip -6 addr`의 표시가 4절의 상태다. `tentative`는 DAD 중, `dadfailed`는 DAD에 실패한 주소, `deprecated`는 선호 수명이 끝난 주소, `temporary`는 임시 주소다(ip-address(8)).
- 기본 경로가 없으면 RA를 받지 못한 것이다. `accept_ra`와 `forwarding`을 먼저 보고(3절 — 관리 데몬이 RA를 처리하는 호스트면 그 데몬의 설정을 본다), `tcpdump`로 RA가 링크에 오는지 본다.
- 링크 로컬 주소는 링크마다 같은 대역이라, 쓸 때 **어느 인터페이스인지**를 함께 적는다. 표기는 `fe80::1%eth0`처럼 `%` 뒤에 영역 이름을 붙인다(RFC 4007 §11). 이 PC에서 영역 없이 `fe80::1`에 `connect`하니 `OSError [Errno 22] Invalid argument`였다(Python 3.12.3).

### 2. 서비스에 IPv6를 연다 — AAAA는 맨 마지막에

쉬운 예: 가게에 뒷문을 새로 낼 때, 간판에 "뒷문 있음"을 먼저 써 붙이지 않는다. 문을 달고, 잠금장치를 확인하고, 직접 드나들어 본 뒤에 써 붙인다.

똑같은 구조다. AAAA 레코드가 간판이다. 달리는 순간 IPv6를 먼저 쓰는 클라이언트가 그 주소로 온다(6절).

1. **서버가 듣는가** — `ss -ltn`에 `*:443`이나 `[::]:443`이 있는지 본다. `0.0.0.0:443`뿐이면 IPv4만 듣는다.
2. **방화벽이 두 주소 체계를 다 보는가** — 48의 `inet` 뼈대에 ICMPv6 줄을 더한다. 아래 규칙은 RFC 4890 §4.4.1의 목록에서 고른 것이고(역방향 이웃 탐색 141 · 142, 서명을 붙이는 보안 이웃 탐색(SEND) 148 · 149, 멀티캐스트 라우터 찾기 151~153은 뺐다. Hop Limit 조건은 1절의 검사를 옮긴 것이다) **이 PC에서 적용하지 않았다**(규칙을 넣을 권한이 없다. 타입 이름만 `nft describe icmpv6 type`으로 확인했다).

```nft
table inet filter {
  chain input {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    iif "lo" accept
    icmpv6 type { destination-unreachable, packet-too-big, time-exceeded, parameter-problem, echo-request, echo-reply } accept
    icmpv6 type { nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert } ip6 hoplimit 255 accept
    icmpv6 type { mld-listener-query, mld-listener-report, mld-listener-done, mld2-listener-report } accept
    tcp dport { 22, 443 } accept
  }
}
```

3. **바깥에서 IPv6로 직접 확인한다** — AAAA를 달기 전에 주소를 적어 `curl -6 -v https://[2001:db8:1:1::10]/`로 본다. 클라우드라면 보안 그룹에 IPv6 대역의 규칙이 따로 있는지도 본다. `0.0.0.0/0`은 IPv4의 전부일 뿐이다.
4. **AAAA를 단다.** TTL은 처음에 짧게 둔다([28](../28-dns-caching-and-ttl/2-summary.md)).
5. **두 주소 체계를 따로 감시한다** — `curl -4`와 `curl -6`을 각각 재는 점검을 둔다. Happy Eyeballs가 고장을 숨기므로 합친 성공률만으로는 보이지 않는다(7절).
6. **주소를 키로 쓰는 곳을 고친다** — 로그 파서, 허용 목록, 요청 한도. IPv4-mapped 꼴을 IPv4로 풀어 견주고(6절), IPv6 클라이언트는 주소 하나가 아니라 /64를 한 단위로 본다. 한 호스트가 /64 안에서 주소를 여러 개 쓰고 날마다 바꾸기 때문이다(4절 — 해석).

### 3. IPv6가 의심될 때 — 주소 체계를 하나씩 강제해 잰다

증상은 대개 "가끔 느리다"다. 원리는 두 주소 체계의 길이 따로라는 것이다. 한쪽씩 강제해 본다.

```bash
dig +short example.com A; dig +short example.com AAAA     # 두 레코드가 다 있는가
curl -4 -s -o /dev/null -w '%{time_connect} %{remote_ip}\n' https://example.com/
curl -6 -s -o /dev/null -w '%{time_connect} %{remote_ip}\n' https://example.com/
curl -v https://example.com/ 2>&1 | grep -E 'Trying|Connected'   # 어느 주소를 차례로 시도했나
```

- `-6`만 타임아웃이면 IPv6 길이 조용히 끊긴 것이다. 방화벽 규칙(8절), 기본 경로(적용 1), Packet Too Big(10)의 차례로 본다.
- `-6`이 곧바로 `Connection refused`면 서버가 IPv6로 듣지 않는 것이다. 이 경우 클라이언트는 느려지지 않는다(7절의 실험 (나)). 둘 다 빠른데 애플리케이션만 느리면 그 런타임이 주소를 차례로 시도하는지 본다(7절의 표).

## 장애 시나리오와 대처

### 1. AAAA를 달자 일부 클라이언트만 느려지거나 타임아웃이 난다

- **현상**: 도메인에 AAAA를 더했다. 브라우저와 `curl`은 멀쩡한데 몇몇 배치 작업과 다른 회사의 연동 서버만 접속에 수십 초가 걸리거나 실패한다.
- **보이는 형태**: 연결 타임아웃. 끊지 않고 두면 2분 남짓 뒤에 붙는다(7절의 실험 `sequential`). 서버의 접속 로그에는 IPv6로 온 요청이 하나도 없다.
- **원인**: 서버 앞의 방화벽이나 보안 그룹에 IPv6 허용 규칙이 없어 SYN이 조용히 버려진다. Happy Eyeballs가 있는 클라이언트는 수백 ms 뒤 IPv4로 넘어가 티가 나지 않고, 주소를 차례로 시도하는 클라이언트만 재전송이 끝날 때까지 기다린다.
- **대처**
  - 바깥에서 `curl -6`으로 직접 확인한다. 안 되면 AAAA를 내리거나 IPv6 길을 연다.
  - 두 주소 체계를 따로 재는 점검을 둔다(적용 2의 5).
  - 내가 만드는 클라이언트에는 연결 타임아웃을 짧게 두거나 Happy Eyeballs를 켠다.

### 2. 방화벽에서 ICMPv6를 막았더니 IPv6만 안 된다

- **현상**: "ICMP는 막는다"는 IPv4의 습관대로 호스트 방화벽에 ICMPv6 차단 규칙을 넣었다. IPv4는 그대로인데 IPv6 통신이 통째로 멎거나, 작은 요청은 되고 큰 응답만 멈춘다.
- **보이는 형태**: 통째로 멎을 때는 이웃 캐시에서 게이트웨이의 주소 풀이가 끝나지 않아(05의 `FAILED`) 연결이 타임아웃 난다. 큰 응답만 멈출 때는 10의 블랙홀과 같은 모습이다(둘 다 해석 — 돌려 보지 않았다).
- **원인**: NS · NA가 막혀 이웃의 MAC을 알아내지 못한다. 또는 Packet Too Big이 막혀 보낸 쪽이 크기를 줄이지 못한다(8절).
- **대처**
  - RFC 4890의 목록을 허용한다(적용 2의 규칙).
  - 정책이 기본 거부인 방화벽을 IPv6 호스트에 넣을 때는 NDP 줄이 있는지부터 본다.

### 3. IPv4 방화벽은 닫아 두었는데 포트가 IPv6로 열려 있다

- **현상**: `iptables`로 관리 포트와 DB 포트를 안쪽 대역에만 열어 두었다. 어느 날 그 포트가 인터넷에서 닿는다는 보고를 받는다.
- **보이는 형태**: `ss -ltn`에 그 포트가 `*:5432`나 `[::]:5432`로 보인다. `ip6tables -S`는 정책이 ACCEPT이고 규칙이 없다. 접속 로그의 상대 주소가 글로벌 IPv6 주소다.
- **원인**: 서비스는 두 주소 체계로 듣는데 방화벽은 IPv4 규칙만 있다. 호스트는 RA로 글로벌 주소와 기본 경로를 받았고, 사이에 NAT가 없으므로 밖에서 그대로 닿는다(4절 · 8절).
- **대처**
  - 두 주소 체계를 한 규칙 집합으로 다룬다(`inet`).
  - 밖에 열 까닭이 없는 서비스는 묶는 주소부터 좁힌다(`127.0.0.1`과 `::1`, 또는 안쪽 주소).
  - IPv6를 쓰지 않는 호스트라면 켜진 채로 내버려 두지 말고 인터페이스에서 끈다(`disable_ipv6` — `ip-sysctl.rst`). 쓸 거라면 IPv4와 같은 규칙을 준다.

### 4. 링크에 가짜 RA가 돈다

- **현상**: 같은 링크의 호스트들이 IPv6로만 간헐적으로 실패한다. IPv4는 멀쩡하다.
- **보이는 형태**: `ip -6 route`의 기본 경로가 둘이거나 처음 보는 링크 로컬 주소를 가리킨다. 인터페이스에 모르는 접두사의 주소가 하나 더 붙어 있다.
- **원인**: 링크의 어떤 기기가 RA를 보낸다. 인터넷 공유를 켠 노트북, 잘못 설정한 가상화 호스트, 공격자일 수 있다. RA는 인증이 없어 호스트가 그대로 받아들인다(3절).
- **대처**
  - `tcpdump`로 RA의 출발 MAC을 찾아 그 기기를 고친다(적용 1).
  - 스위치의 RA-Guard로 라우터가 붙은 포트에서 온 RA만 통과시킨다(RFC 6105). 12의 가짜 DHCP 서버와 DHCP snooping의 관계와 같다.
  - 주소를 손으로 넣는 서버는 `accept_ra=0`으로 RA를 받지 않게 한다(관리 데몬이 RA를 처리하면 그 데몬의 설정에서 끈다 — 3절).

### 5. 허용 목록에 넣은 주소가 다음 날 맞지 않는다

- **현상**: 협력사의 요청으로 그쪽 서버의 IPv6 주소 하나를 허용 목록에 넣었다. 하루쯤 뒤 다시 거절된다. 또는 IPv4 주소를 넣어 둔 목록이 듀얼 스택 소켓으로 바꾼 뒤 맞지 않는다.
- **보이는 형태**: 거절 로그의 상대 주소가 같은 /64 안의 다른 주소다. 둘째 경우에는 `::ffff:192.0.2.10` 꼴로 찍혀 있다.
- **원인**: 상대 호스트가 나가는 연결에 임시 주소를 쓰고 그 주소는 주기적으로 바뀐다(4절). 둘째 경우는 IPv4 상대가 IPv4-mapped 주소로 보이는 것이다(6절).
- **대처**
  - 상대가 서버라면 임시 주소를 끄거나 고정 주소를 출발지로 쓰게 하고, 목록에는 그 주소나 상대의 접두사를 넣는다.
  - 주소를 견주기 전에 IPv4-mapped 꼴을 IPv4로 푼다. 07의 `net.BlockList` 예가 그렇게 판정한다.

## 핵심 문장

- IPv6에는 ARP가 없다. 주소 풀이 · 라우터 찾기 · 리다이렉트를 ICMPv6 위의 NDP가 하고, 브로드캐스트 대신 요청 노드 멀티캐스트로 묻는다.
- 호스트는 RA의 접두사에 스스로 정한 인터페이스 ID를 붙여 주소를 만들고, DAD로 겹치는지 물어본 뒤 쓴다. 한 인터페이스에 주소가 여럿인 것이 보통이다.
- 기본 게이트웨이는 DHCPv6가 아니라 RA에서 온다. RA의 M · O 플래그가 DHCPv6를 주소에 쓸지 설정에만 쓸지를 알린다.
- 듀얼 스택에서 나가는 쪽의 주소 체계는 주소 정렬(RFC 6724)과 런타임이 정하고, 받는 쪽은 IPv6 소켓 하나가 IPv4 상대를 `::ffff:` 꼴로 받는다.
- Happy Eyeballs는 시차를 두고 두 주소 체계를 나란히 시도해 고장 난 쪽을 기다리지 않게 한다. 그 대가로 고장이 숨으므로 두 주소 체계를 따로 감시한다.
- 밖에서 오는 연결을 막아 주던 것은 NAT가 아니라 상태 추적이다. IPv6에서는 방화벽이 그 일을 드러내 놓고 맡고, ICMPv6는 골라서 열어 둔다.

## 관련 주제·근거

- 선행
  - [05-arp](../05-arp/2-summary.md) — IPv4의 주소 풀이, 이웃 캐시의 상태 기계(NDP와 같은 것), ARP Probe.
  - [07-ip-addressing-cidr](../07-ip-addressing-cidr/2-summary.md) — IPv6 표기와 주소의 종류, 인터페이스 ID, IPv4-mapped 주소.
  - [12-dhcp](../12-dhcp/2-summary.md) — DHCPv4가 한 번에 주는 것, 가짜 DHCP 서버.
  - [09-icmp-ping-traceroute](../09-icmp-ping-traceroute/2-summary.md) — ICMPv6의 타입. [10-fragmentation-mtu-pmtud](../10-fragmentation-mtu-pmtud/2-summary.md) — Packet Too Big과 블랙홀. [11-nat-and-conntrack](../11-nat-and-conntrack/2-summary.md) — NAT와 상태 추적.
- 후속·연결
  - [13-routing-protocols-ospf-bgp](../13-routing-protocols-ospf-bgp/2-summary.md) — 읽는 차례의 다음.
  - [15-tcp-handshake-and-backlog](../15-tcp-handshake-and-backlog/2-summary.md) — SYN 재전송과 accept 큐. [23-socket-api](../23-socket-api/2-summary.md) — 소켓과 주소 체계.
  - [27-dns-resolution](../27-dns-resolution/2-summary.md) — AAAA 레코드. [28-dns-caching-and-ttl](../28-dns-caching-and-ttl/2-summary.md) — A와 AAAA를 따로 묻는 비용.
  - [48-firewalls-and-network-policy](../48-firewalls-and-network-policy/2-summary.md) — 상태 추적, drop과 reject, `inet` 뼈대. [49-what-happens-when-url](../49-what-happens-when-url/2-summary.md) — 접속 전체 흐름 속의 Happy Eyeballs. [50-network-diagnostics](../50-network-diagnostics/2-summary.md) — `tcpdump` · `ss` · `dig`.
- 표준
  - RFC 4861 "Neighbor Discovery for IP version 6" §3.1 IPv4와의 비교, §4 메시지와 옵션, §5.2 다음 홉 정하기, §6.1 · §7.1 · §8.1 검증(Hop Limit 255), §6.2.1 라우터의 설정 변수와 기본값, §6.3.7 RS, §7.2 주소 풀이, §10 상수 <https://www.rfc-editor.org/rfc/rfc4861.html> · RFC 7559 §2 RS의 재전송 <https://www.rfc-editor.org/rfc/rfc7559.html>
  - RFC 4862 "IPv6 Stateless Address Autoconfiguration" §2 주소의 상태와 수명, §5.3 링크 로컬 주소, §5.4 DAD, §5.5.3 RA 처리(길이의 합 128 · 2시간 규칙) <https://www.rfc-editor.org/rfc/rfc4862.html>
  - RFC 4291 "IP Version 6 Addressing Architecture" §2.5.6 링크 로컬, §2.7.1 요청 노드 멀티캐스트 · 모든 노드 · 모든 라우터, §2.8 노드가 듣는 주소 <https://www.rfc-editor.org/rfc/rfc4291.html> · RFC 2464 "Transmission of IPv6 Packets over Ethernet Networks" §4 인터페이스 ID, §7 멀티캐스트의 MAC <https://www.rfc-editor.org/rfc/rfc2464.html> · RFC 4007 §11 영역을 적는 표기 <https://www.rfc-editor.org/rfc/rfc4007.html>
  - RFC 7217 §1(MAC을 넣은 주소의 문제) <https://www.rfc-editor.org/rfc/rfc7217.html> · RFC 8064 §3 <https://www.rfc-editor.org/rfc/rfc8064.html> · RFC 8981 "Temporary Address Extensions" §3.8 <https://www.rfc-editor.org/rfc/rfc8981.html> · RFC 8106 "IPv6 Router Advertisement Options for DNS Configuration" §5.1 · §5.2(옵션 타입 25 · 31) <https://www.rfc-editor.org/rfc/rfc8106.html>
  - RFC 9915 "Dynamic Host Configuration Protocol for IPv6 (DHCPv6)"(2026-01, RFC 8415 대체) §6.1 · §6.3 · §7.2 · §11 <https://www.rfc-editor.org/rfc/rfc9915.html> · RFC 8504 "IPv6 Node Requirements" §8.2 <https://www.rfc-editor.org/rfc/rfc8504.html>
  - RFC 6724 "Default Address Selection for IPv6" §2.1 정책 표, §6 목적지 정렬 규칙, §10.3 · §10.3.1 <https://www.rfc-editor.org/rfc/rfc6724.html> · RFC 10076 "Prioritizing Known-Local IPv6 ULAs Through Address Selection Policy"(2026-11, RFC 6724를 고침) §3.1 · §3.3 <https://www.rfc-editor.org/rfc/rfc10076.html> · RFC 3493 §5.3 `IPV6_V6ONLY` <https://www.rfc-editor.org/rfc/rfc3493.html>
  - RFC 8305 "Happy Eyeballs Version 2" §3 · §4 · §5 · §7.1 · §8 · §9.3 <https://www.rfc-editor.org/rfc/rfc8305.html> · `draft-ietf-happy-happyeyeballs-v3-06`(2026-11-27, 초안) <https://datatracker.ietf.org/doc/draft-ietf-happy-happyeyeballs-v3/> · RFC 6146(NAT64) <https://www.rfc-editor.org/rfc/rfc6146.html> · RFC 6147(DNS64) <https://www.rfc-editor.org/rfc/rfc6147.html>
  - RFC 4864 "Local Network Protection for IPv6" §2.2 · §4.2 <https://www.rfc-editor.org/rfc/rfc4864.html> · RFC 6092 "Simple Security in IPv6 Gateway CPE" §2 <https://www.rfc-editor.org/rfc/rfc6092.html> · RFC 4890 "ICMPv6 Filtering Recommendations" §4.3.1 · §4.4.1 <https://www.rfc-editor.org/rfc/rfc4890.html> · RFC 6105 "IPv6 Router Advertisement Guard" <https://www.rfc-editor.org/rfc/rfc6105.html> · RFC 6583 "Operational Neighbor Discovery Problems" <https://www.rfc-editor.org/rfc/rfc6583.html> · RFC 9099 "Operational Security Considerations for IPv6 Networks" §2.3.2.1 <https://www.rfc-editor.org/rfc/rfc9099.html>
- 구현의 문서(2026-12-24에 받은 것)
  - 리눅스 커널 v7.0 `Documentation/networking/ip-sysctl.rst` — `accept_ra` · `forwarding` · `addr_gen_mode` · `use_tempaddr` · `bindv6only` · `disable_ipv6` · `tcp_syn_retries` <https://github.com/torvalds/linux/blob/v7.0/Documentation/networking/ip-sysctl.rst> · ip-address(8) — 주소의 표시 <https://man7.org/linux/man-pages/man8/ip-address.8.html> · gai.conf(5) <https://man7.org/linux/man-pages/man5/gai.conf.5.html> · glibc 2.39 `nss/getaddrinfo.c`의 `default_precedence` <https://sourceware.org/git/?p=glibc.git;a=blob;f=nss/getaddrinfo.c;hb=refs/tags/glibc-2.39> · 커널 v7.0 `net/ipv6/addrconf.c` · `net/ipv6/route.c`(`rt6_purge_dflt_routers`) <https://github.com/torvalds/linux/blob/v7.0/net/ipv6/route.c> · systemd.network(5) <https://www.freedesktop.org/software/systemd/man/latest/systemd.network.html> · nm-settings-nmcli(5) — 이 PC의 NetworkManager 1.46.0 · nft(8) — 이 PC의 nftables v1.0.9
  - curl 8.5.0 `--happy-eyeballs-timeout-ms` · `--resolve`의 설명 <https://github.com/curl/curl/blob/curl-8_5_0/docs/cmdline-opts/happy-eyeballs-timeout-ms.d> · Python 3.12 `loop.create_connection`(`happy_eyeballs_delay` · `interleave`) <https://docs.python.org/3.12/library/asyncio-eventloop.html> · `socket.create_connection` <https://docs.python.org/3.12/library/socket.html>
  - Node.js `net` 문서 — `autoSelectFamily`(v20.0.0부터 기본 true), 시도마다의 한도는 태그 v24.12.0과 v26.8.0의 `src/node_options.h` <https://nodejs.org/api/net.html> <https://github.com/nodejs/node/blob/v26.8.0/src/node_options.h> · JDK 21 "Networking Properties" — `java.net.preferIPv4Stack` · `java.net.preferIPv6Addresses` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/doc-files/net-properties.html>
  - APNIC 블로그 "Google hits 50% IPv6"(2026-04-28) <https://blog.apnic.net/2026/04/28/google-hits-50-ipv6/>
- 실험 목록
  - NDP 메시지 넷(NS · NA · RS · RA)을 손으로 만든 pcap을 `tcpdump -v`로 읽음 — Python 3.12.3, tcpdump 4.99.4(libpcap 1.10.4), Ubuntu 24.04. 3회 같은 출력(2026-12-24).
  - `AF_INET6` 소켓과 `IPV6_V6ONLY` — Python 3.12.3, Linux 7.0.0, 루프백. 5회 같은 출력(2026-12-24). 같은 날 `ss -ltn`(iproute2 6.1.0)이 두 소켓을 `*:포트`와 `[::]:포트`로 찍는 것, 영역 없는 링크 로컬 주소로의 `connect`가 `EINVAL`인 것도 봤다(각 1회).
  - 조용히 버리는 `::1`과 정상인 `127.0.0.1`에 대한 curl 8.5.0(5회)과 Python `asyncio`(Happy Eyeballs 3회, 차례로 시도 1회 135.95초) — Linux 7.0.0, `tcp_syn_retries` 6, 루프백(2026-12-24).
  - 돌리지 않은 것: 실제 링크에서의 NDP · RA · SLAAC · DAD · DHCPv6. 이 PC의 작업 환경에서는 네트워크 네임스페이스를 만들 수 없었고 sudo를 쓰지 않았다. 그래서 주소가 만들어지는 차례, `ip -6` 명령의 출력, `accept_ra`와 `forwarding`의 동작, nftables 규칙의 적용은 표준과 커널 문서에서 옮긴 것이다. Node.js와 Java의 동작도 문서만 봤다.
