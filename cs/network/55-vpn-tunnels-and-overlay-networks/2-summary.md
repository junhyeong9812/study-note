# network/55-vpn-tunnels-and-overlay-networks — 터널과 VPN: 패킷을 한 겹 더 감싸 남의 망을 건너는 법, WireGuard, NAT 통과와 메시 — 정리 (힌트)

## 해결하는 문제

[02](../02-encapsulation/2-summary.md)는 헤더가 층마다 붙는 캡슐화를 다루면서 "패킷을 통째로 또 감싸는" 터널을 한 절로 소개했다. [08](../08-routing-and-longest-prefix-match/2-summary.md)은 경로 표, [10](../10-fragmentation-mtu-pmtud/2-summary.md)은 MTU, [11](../11-nat-and-conntrack/2-summary.md)은 NAT, [13](../13-routing-protocols-ospf-bgp/2-summary.md)은 경로를 서로 알리는 법이었다.\
이 주제는 그 넷을 한자리에 모은다. 터널은 **경로 표의 한 줄**로 들어가고, **헤더 한 겹**만큼 MTU를 줄이고, 인터넷을 건너려면 **NAT를 지나야** 한다.\
읽는 자리는 13 뒤, [14](../14-udp/2-summary.md) 앞이다. VXLAN과 WireGuard가 UDP 위에 실리므로 14를 읽을 때 이 글의 까닭이 다시 쓰인다.\
뒤의 [58](../58-cluster-networking-overlay-pod-service-ingress/2-summary.md)은 이 글의 VXLAN을 클러스터의 노드 사이에 놓고, [54](../54-ssh-protocol-and-tunnels/2-summary.md)의 포트 포워딩은 패킷이 아니라 TCP 연결 하나를 싣는 다른 종류의 터널이다.

풀려는 문제는 이렇다.\
서울 지점의 망(192.0.2.0/26)과 부산 지점의 망(192.0.2.128/26)을 한 망처럼 쓰고 싶다. 두 지점 사이에는 인터넷뿐이다.\
인터넷의 라우터는 지점 안쪽의 대역으로 가는 길을 모르고, 알려 줄 수도 없다(사설 주소가 밖에서 라우팅되지 않는 까닭은 11). 길이 있다 해도 내용이 남의 망을 그대로 지나간다.\
집이나 카페의 노트북은 주소가 날마다 바뀌고 NAT 뒤에 있는데, 그 노트북도 지점의 망에 든 것처럼 써야 한다.

쉬운 예: 회사에는 지사끼리 쓰는 사내 우편이 있다. 봉투에는 "부산 3층 재무팀"처럼 회사 안에서만 통하는 주소를 적는다.\
택배 회사는 이 주소를 모른다. 그래서 서울 우편실이 봉투를 **택배 상자에 넣고**, 상자에는 부산 지사의 도로명 주소를 적는다.\
택배 회사는 상자의 주소만 보고 나른다. 부산 우편실이 상자를 열어 안의 봉투를 사내 우편으로 돌린다.\
상자를 자물쇠로 잠그고 열쇠를 두 우편실만 가지면, 택배 회사는 안을 볼 수도 바꿔 넣을 수도 없다.

똑같은 구조다.\
사내 봉투가 안쪽 패킷, 택배 상자가 바깥 헤더, 두 우편실이 터널의 끝점, 택배 회사가 인터넷이다. 상자에 넣는 것까지가 터널이고, 자물쇠까지 채운 것이 VPN(Virtual Private Network, 가상 사설망)이다.

실무 예:
- VPN을 켜면 접속은 되는데 큰 파일이나 큰 응답에서만 멈춘다(장애 5).
- WireGuard 설정을 넣었는데 아무 오류도 없이 통신만 안 된다(장애 1).
- 사무실에서는 되던 원격 접속이 한동안 가만히 둔 뒤에는 밖에서 걸리지 않는다(장애 3).

## 동작·원리

감싸는 꼴은 RFC 2003(IPIP) · 2784(GRE) · 7348(VXLAN)을, WireGuard는 프로젝트의 문서와 백서, 리눅스 커널 v7.4의 소스(`drivers/net/wireguard`)를 따라 적는다.\
이 PC에서는 터널 장치를 만들 권한이 없어, 실험은 사용자 권한으로 되는 것 둘만 돌렸다. 장치를 만들어야 보이는 값은 소스와 문서에서 옮기고 그렇게 적었다.

### 1. 터널 — 가상 인터페이스, 경로 한 줄, 헤더 한 겹

```text
  지점 A 192.0.2.0/26                                              지점 B 192.0.2.128/26
  [호스트 192.0.2.10] -- [게이트웨이 GA] ====== 인터넷 ====== [게이트웨이 GB] -- [호스트 192.0.2.130]
                          바깥 198.51.100.1                   바깥 203.0.113.1

  (1) 호스트가 보낸 패킷              [IP 192.0.2.10 -> 192.0.2.130][본문]
  (2) GA 의 경로 표                   192.0.2.128/26 dev tun0          <- 터널이 경로 표의 한 줄이다
  (3) tun0 이 바깥 헤더를 붙인다       [IP 198.51.100.1 -> 203.0.113.1][터널 헤더][IP 192.0.2.10 -> 192.0.2.130][본문]
  (4) GA 가 경로 표를 한 번 더 본다    203.0.113.1 은 기본 경로로        <- 인터넷은 바깥 헤더만 본다
  (5) GB 가 바깥 헤더를 벗긴다         [IP 192.0.2.10 -> 192.0.2.130][본문]  -> 자기 경로 표대로 호스트에게
```

  - *터널(tunnel)*: 패킷 전체를 다른 패킷의 본문으로 넣어 나르는 것이다. 감싸는 쪽과 푸는 쪽이 터널의 두 끝점이다.
  - *언더레이(underlay)*: 바깥 헤더로 패킷을 나르는 아래쪽 망이다. 위 그림에서는 인터넷이다. 그 위에 얹힌 안쪽 망이 오버레이이고, 뜻은 58에 있다.
- 터널은 운영체제에 **가상 인터페이스**로 보인다. 경로 표에 "이 대역은 이 인터페이스로"를 적으면 그 대역의 패킷이 터널로 들어간다. 08의 가장 긴 접두사 일치가 그대로 쓰인다.
- 경로 조회가 **두 번** 일어난다. 안쪽 목적지로 터널 인터페이스를 고르고(2), 바깥 헤더를 붙인 뒤 바깥 목적지로 실제 나갈 인터페이스를 고른다(4).
- 안쪽 패킷은 터널 전체를 **한 홉**으로 지난다. 감싸는 쪽이 전달의 일부로 터널에 넣을 때 안쪽 TTL을 1 줄이고, 바깥 헤더의 TTL은 출구까지 갈 수 있는 값으로 따로 정한다(RFC 2003 §3.1). 인터넷의 라우터 열 대를 지나도 안쪽의 `traceroute`([09](../09-icmp-ping-traceroute/2-summary.md))에는 한 줄로 보인다(해석).
- 안쪽 패킷에 DF(조각내지 말 것)가 켜져 있으면 바깥 헤더에도 켜야 한다(RFC 2003 §3.1). 경로 MTU 탐색이 터널 너머로 이어지게 하려는 것이다(6절).
- 두 번째 조회가 다시 터널을 고르면 안 된다. **끝점으로 가는 길이 터널 자신**이 되면 감싼 패킷이 또 감싸진다. RFC 2003 §3.2는 터널 안의 경로 루프를 특히 위험하다고 적는다(장애 4).

### 2. 감싸는 꼴 — 무엇을 어디에 싣나

| 이름 | 바깥에서 실리는 자리 | 안에 싣는 것 | 덧붙는 바이트(바깥 IPv4) | 한 터널 안을 가르는 표시 | 암호화 |
|---|---|---|---|---|---|
| IPIP | IP 프로토콜 번호 4 | IPv4 패킷 | 20 | 없음 | 없음 |
| GRE | IP 프로토콜 번호 47 | 종류 칸에 적은 무엇이든 | 24 (key를 쓰면 28) | key 4옥텟(선택) | 없음 |
| VXLAN | UDP 목적지 포트 4789 | 이더넷 프레임 | 50 | VNI 24비트 | 없음 |
| WireGuard | UDP(포트는 설정으로 정한다) | IPv4 · IPv6 패킷 | 60 + 채움 0 ~ 15 | 수신자 색인 | 있음 |

- **IPIP** — 바깥 IP 헤더 하나만 붙인다. 바깥 헤더의 프로토콜 칸이 4이고(RFC 2003 §3.1, IANA 프로토콜 번호 표), 본문이 곧 안쪽 IPv4 패킷이다. 가장 얇지만 IPv4만 싣는다.
- **GRE**(Generic Routing Encapsulation) — 바깥 IP 헤더 뒤에 4바이트 헤더를 둔다. 헤더의 Protocol Type 칸에 본문의 종류를 이더넷의 종류 번호로 적으므로(RFC 2784 §2.4) IPv4가 아닌 것도 싣는다. 선택 사항인 Key 4옥텟은 한 터널 안의 흐름을 가르는 데 쓴다(RFC 2890 §2.1).
- **VXLAN** — 이더넷 프레임째로 UDP에 싣는다. 8바이트 헤더의 VNI(VXLAN Network Identifier) 24비트가 겹쳐 놓은 망들을 가른다(RFC 7348 §5). 헤더의 꼴과 50바이트의 계산은 02와 10에, 노드 사이에서 쓰는 모습은 58에 있어 여기서는 견줄 만큼만 적는다. 같은 생각에 길이가 바뀌는 옵션을 더한 것이 Geneve(UDP 6081, RFC 8926)다.
- **3계층 터널과 2계층 터널** — IPIP · WireGuard는 IP 패킷을 싣는다. 두 끝은 서로 다른 서브넷이고 사이는 라우팅이다. VXLAN은 프레임을 싣는다. 두 끝이 같은 2계층 망처럼 보여 ARP와 브로드캐스트까지 건너간다([05](../05-arp/2-summary.md) · [06](../06-switching-and-vlan/2-summary.md)).
- **왜 UDP에 싣나** — 프로토콜 번호 4 · 47의 패킷에는 포트가 없다. 포트를 바꿔 여러 호스트를 한 주소 뒤에 숨기는 NAT(11)는 이런 패킷을 포트로 가를 수 없다. IPsec도 같은 문제를 만나, IPsec의 암호화된 패킷(ESP, Encapsulating Security Payload)을 UDP에 넣어 NAT를 지나는 방법을 따로 정했다(RFC 3948 §1). UDP에 실으면 NAT와 방화벽이 아는 꼴이 되고, VXLAN처럼 출발 포트를 안쪽 헤더의 해시로 정해 여러 경로에 흐름을 흩을 수도 있다(RFC 7348 §5).
- **왜 TCP에는 싣지 않나** — WireGuard 문서는 TCP 위의 터널을 지원하지 않는다고 적고, 까닭으로 "TCP 위에 TCP를 싣는 것의 고전적으로 나쁜 성능"을 든다(Known Limitations "TCP Mode"). 바깥 TCP가 손실을 재전송으로 메우는 동안 안쪽 TCP는 그것을 지연으로만 보고 자기 타이머로 또 재전송한다([16](../16-tcp-reliability-retransmission/2-summary.md) · [18](../18-tcp-congestion-control/2-summary.md) — 해석).
- **터널은 암호화가 아니다** — 표의 위 셋은 내용을 가리지도, 보낸 쪽을 확인하지도 않는다. RFC 2784 §6은 GRE를 쓰는 망의 보안이 보통의 IPv4 망과 비슷하다고 적고, 패킷을 거르려면 방화벽이 GRE 안을 들여다보거나 터널의 끝점에서 걸러야 한다고 한다.
  - *VPN*: 터널에 **상대 확인과 암호화**를 더해, 남의 망 위에 사설 망처럼 쓸 수 있는 길을 만든 것이다. 믿을 수 있는 망 안에서 주소 공간만 이으면 될 때는 위 셋으로 충분하고, 인터넷을 건널 때는 모자란다.

### 실험: 같은 패킷을 다섯 가지 꼴로 감싼다

안쪽 패킷 하나(192.0.2.10 → 192.0.2.130의 ping, 84바이트)를 RFC의 헤더 꼴대로 **손으로 이어 붙여** 파일에 쓰고 `tcpdump`로 읽었다.\
커널의 터널 장치가 만든 패킷이 아니다. 바깥 주소는 1절 그림의 두 게이트웨이다.\
WireGuard 줄의 본문은 임의의 키로 ChaCha20-Poly1305 암호화를 한 것이라 길이와 겉모습만 실제와 같다.

(실험, Python 3.12.3 · cryptography 41.0.7 · tcpdump 4.99.4 · Ubuntu 24.04, 2026-12-24 — 3번 돌려 같은 출력)

```text
감싼 꼴                   전체    덧붙음
안쪽 패킷 그대로              84      0
IPIP                  104     20
GRE                   108     24
GRE + key             112     28
VXLAN                 134     50
WireGuard             156     72
--- tcpdump -n -t -r - < out.pcap ---
IP 192.0.2.10 > 192.0.2.130: ICMP echo request, id 1, seq 1, length 64
IP 198.51.100.1 > 203.0.113.1: IP 192.0.2.10 > 192.0.2.130: ICMP echo request, id 1, seq 1, length 64
IP 198.51.100.1 > 203.0.113.1: GREv0, length 88: IP 192.0.2.10 > 192.0.2.130: ICMP echo request, id 1, seq 1, length 64
IP 198.51.100.1 > 203.0.113.1: GREv0, key=0x7, length 92: IP 192.0.2.10 > 192.0.2.130: ICMP echo request, id 1, seq 1, length 64
IP 198.51.100.1.50000 > 203.0.113.1.4789: VXLAN, flags [I] (0x08), vni 42
IP 192.0.2.10 > 192.0.2.130: ICMP echo request, id 1, seq 1, length 64
IP 198.51.100.1.51820 > 203.0.113.1.51820: UDP, length 128
```

- 위 표: 덧붙은 바이트가 2절의 표와 같다. WireGuard만 72다. 84바이트를 16의 배수인 96으로 채운 12바이트가 60에 더해졌다(4절).
- IPIP · GRE · VXLAN 줄: `tcpdump`가 바깥 헤더 뒤의 **안쪽 패킷을 그대로 읽어 낸다**. 경로 위의 누구라도 같은 것을 볼 수 있다. (`tcpdump`가 찍은 "reading from file" 한 줄은 옮기지 않았다.)
- WireGuard 줄: 보이는 것은 두 끝점의 주소와 포트, 길이 128뿐이다. 안쪽의 주소도 ping이라는 사실도 보이지 않는다.

### 3. WireGuard — 키가 곧 신원, 허용 대역이 곧 라우팅

WireGuard는 IP 패킷을 암호화해 UDP에 싣는 3계층 터널이다.\
`wg0` 같은 인터페이스를 더하고, 자기 개인키와 **피어들의 공개키**를 넣으면 그 인터페이스로 패킷을 보낼 수 있다. 키를 나누는 일과 설정을 내려 주는 일은 일부러 범위 밖에 두었다(프로젝트 문서 "Conceptual Overview").

  - *피어(peer)*: 터널의 상대다. WireGuard에서 피어는 32바이트 Curve25519 공개키 하나로만 식별된다(백서 §2). 사용자 이름도 인증서도 없다.

지점 B의 게이트웨이 GB가 지점 A와 노트북 한 대를 받는 설정은 이렇다(키는 자리만 적었다).

```ini
[Interface]
PrivateKey = <GB의 개인키>
ListenPort = 51820

[Peer]
PublicKey = <GA의 공개키>
AllowedIPs = 192.0.2.0/26

[Peer]
PublicKey = <노트북의 공개키>
AllowedIPs = 192.0.2.201/32
```

  - *허용 대역(AllowedIPs)*: 피어마다 적는, 터널 안에서 그 피어가 써도 되는 주소의 목록이다. 공개키와 허용 대역을 이은 표를 문서는 cryptokey routing 표라고 부른다.
- **보낼 때** — `wg0`으로 나가는 패킷의 **목적지**를 허용 대역에서 찾아 피어를 고른다. 그 피어의 키로 암호화해, 그 피어의 가장 최근 끝점으로 UDP에 실어 보낸다.
- **받을 때** — 복호화에 성공한 키가 피어를 정한다. 그다음 풀린 패킷의 **출발지**가 그 피어의 허용 대역에 드는지 본다. 들면 인터페이스로 올리고 아니면 버린다.
- 문서의 말로는 허용 대역이 "보낼 때는 라우팅 표처럼, 받을 때는 접근 제어 목록처럼" 동작한다(같은 문서 "Cryptokey Routing").
  - 노트북이 출발지를 192.0.2.10(지점 A의 주소)으로 적은 패킷을 보내도 GB는 버린다. 노트북의 키에 허용된 출발지는 192.0.2.201뿐이다.
  - 그래서 `wg0`으로 들어온 패킷의 출발지 주소는 **어느 키가 보냈는지**를 뜻한다. 방화벽 규칙을 "이 인터페이스로 온 이 주소"로만 써도 된다(같은 문서).
- 경로 표와 허용 대역은 **따로**다. 커널의 경로 표가 패킷을 `wg0`으로 보내고, 그다음 허용 대역이 피어를 고른다. 둘 가운데 하나라도 빠지면 가지 않는다.
  - 어느 피어의 허용 대역에도 없는 목적지는 버려지고, 보낸 쪽에 ICMP "no route to host"와 `ENOKEY` 오류가 돌아간다(백서 §3, `device.c`).
  - 같은 대역을 두 피어에 넣을 수 없다. 뒤에 넣은 피어가 그 대역을 가져간다(`allowedips.c` — 같은 접두사의 노드가 새 피어로 옮겨진다). 넓은 대역과 좁은 대역이 겹치면 더 긴 접두사의 피어가 고른다(장애 2).
- 피어의 허용 대역을 `0.0.0.0/0`으로 적으면 모든 목적지가 그 피어로 간다. 보조 도구 `wg-quick`은 허용 대역대로 경로를 넣어 주고, 그 안에 기본 경로가 있으면 기본 게이트웨이를 터널로 바꾸는 처리까지 한다(wg-quick(8)).
- 암호 알고리즘을 협상하지 않는다. 백서는 알고리즘을 고르는 여지를 일부러 뺐다고 적고, 기본 요소에 구멍이 생기면 모든 끝점이 갱신해야 한다고 한다(백서 §1).

### 4. WireGuard의 핸드셰이크 — 한 번 오가고, 모르는 상대에게는 답하지 않는다

```text
  시작하는 쪽                                              받는 쪽
     | -- 핸드셰이크 시작(종류 1, 148바이트) ---------------> |   받는 쪽의 공개키를 이미 알아야 만들 수 있다
     | <- 핸드셰이크 응답(종류 2, 92바이트) ----------------- |   양쪽이 세션 키를 얻는다
     | == 데이터(종류 4): [헤더 16][암호문][인증 태그 16] ==> |   첫 데이터가 키를 확인해 준다
```

- **1왕복이다** — 메시지 둘로 대칭 키를 만든다(Noise 프레임워크의 IK 꼴, 프로토콜 문서). 148 · 92는 문서에 적힌 필드의 길이를 더한 값이다.
  - 시작하는 쪽은 받는 쪽의 공개키를 **미리 알고** 있어야 첫 메시지를 만들 수 있다. 자기 공개키는 암호화해 싣는다.
  - 키 합의와 전방 비밀성의 원리는 [security/07](../../security/07-key-exchange-forward-secrecy/2-summary.md)에 있다. 데이터가 오가는 동안 핸드셰이크는 몇 분마다 다시 일어나 키를 바꾼다. 리눅스 구현에서는 핸드셰이크를 시작했던 쪽이 데이터를 보낼 때 세션 키가 120초를 넘었으면 새로 맺고, 180초가 넘은 키로는 받지 않는다(`send.c` · `receive.c`, 상수는 `messages.h`의 `REKEY_AFTER_TIME` · `REJECT_AFTER_TIME`).
- **데이터 메시지** — 종류 · 수신자 색인 · 64비트 카운터의 16바이트 헤더 뒤에 암호문이 온다. 안쪽 패킷은 16의 배수가 되게 0으로 채운 뒤 ChaCha20-Poly1305로 암호화하고, 16바이트 인증 태그가 붙는다(프로토콜 문서). 리눅스 구현은 채운 길이가 인터페이스의 MTU를 넘지 않게 자르므로, MTU를 꽉 채운 패킷에는 채움이 붙지 않을 수 있다(`send.c`의 `calculate_skb_padding`). AEAD의 뜻은 [security/03](../../security/03-symmetric-encryption-and-aead/2-summary.md)에 있다.
  - 바깥 IPv4 20 + UDP 8 + 헤더 16 + 태그 16 = 60바이트가 덧붙는다. 바깥이 IPv6이면 80이다.
- **인증되지 않은 패킷에는 답하지 않는다** — 문서는 서버가 허가받지 않은 클라이언트에게 "전혀 응답하지 않는다"고 적는다. 인증되지 않은 패킷 때문에 상태를 만들지 않으려는 것이다(프로토콜 문서 "DoS Mitigation").
  - 모든 핸드셰이크 메시지에는 받는 쪽의 **공개키로 만든** 메시지 인증 코드(MAC, 필드 이름 `mac1`)가 든다. 받는 쪽이 누구인지조차 모르는 쪽은 어떤 응답도 끌어낼 수 없다(백서 §5.3).
  - 부하가 높을 때는 보낸 주소를 확인하는 쿠키를 돌려주고, 그 쿠키로 만든 둘째 MAC이 있는 메시지만 처리한다(같은 문서).
- **연결이 없다** — 붙고 끊는 명령이 없다. 인터페이스를 올려 두면 보낼 패킷이 생길 때 핸드셰이크가 저절로 일어난다(프로토콜 문서 "Connection-less Protocol"). "붙어 있나"를 말해 주는 것은 마지막 핸드셰이크의 시각뿐이다.

### 실험: 키를 모르는 쪽에는 아무것도 돌아오지 않는다

"답하지 않는다"가 밖에서 어떻게 보이는지를 루프백의 UDP로 봤다.\
수신기는 WireGuard가 아니다. 프로토콜 문서의 `mac1` 규칙 하나만 옮긴 Python 모형이다. 148바이트 메시지의 `mac1`이 맞으면 92바이트를 돌려주고, 틀리면 아무것도 보내지 않는다.\
실제 WireGuard는 `mac1`이 맞아도 보낸 쪽이 설정된 피어가 아니면 핸드셰이크 응답을 보내지 않는다(부하가 높을 때의 쿠키 응답은 `mac1`만 맞으면 나간다 — `receive.c`). 이 모형은 그 앞 단계만 본다.

(실험, Python 3.12.3 · Linux 7.0.0 · 루프백, 2026-12-24 — 5번 돌려 같은 출력)

```text
(가) 듣는 이 없는 포트 · 아무 바이트 148개                 -> ECONNREFUSED (ICMP port unreachable 이 돌아왔다)
(나) 수신기 · 아무 바이트 148개                        -> 1초 동안 아무것도 오지 않음
(다) 수신기 · 다른 공개키로 만든 mac1                    -> 1초 동안 아무것도 오지 않음
(라) 수신기 · 수신자의 공개키로 만든 mac1                  -> 응답 92바이트
```

- (가)와 (나): 닫힌 UDP 포트는 ICMP로 "없다"를 알려 주지만, 답하지 않는 수신기는 그것조차 주지 않는다. 밖에서는 방화벽이 조용히 버린 것([48](../48-firewalls-and-network-policy/2-summary.md)의 drop)과 **구별되지 않는다**.
- (다): 꼴이 맞아도 받는 쪽의 공개키를 모르면 같은 결과다. 포트를 하나씩 두드려 봐도 무엇이 듣는지 확인할 수 없다. 다만 다른 닫힌 포트들이 (가)처럼 ICMP로 답하는 호스트라면, 혼자 조용한 포트는 "듣는 이가 있거나 방화벽이 버린다"는 것까지는 드러낸다.
- 대가가 있다. 키를 잘못 넣은 정상 사용자에게도 **똑같이 조용하다**. 오류 메시지가 오지 않으므로 진단은 양쪽의 카운터와 패킷 캡처로 한다(장애 1).

### 5. 끝점 따라가기와 살려 두기

- **끝점은 배운다** — 3절의 GB 설정에는 피어의 `Endpoint`가 없다. 인증에 성공한 패킷이 온 바깥 주소와 포트를 그 피어의 끝점으로 기억하고, 답은 그리로 보낸다(프로젝트 문서 "Built-in Roaming"). 먼저 말을 거는 쪽(노트북 · GA)만 상대의 끝점을 미리 안다.
- **주소가 바뀌어도 이어진다** — 노트북이 와이파이에서 휴대망으로 옮기면 바깥 주소가 바뀐다. 다음 패킷이 새 주소에서 오고 인증에 성공하면 GB는 끝점을 새 주소로 바꾼다. 피어를 가리키는 것이 주소가 아니라 키이기 때문이다(백서 §2.1).
  - 이 갱신에는 왕복도 다른 확인도 없다. 그래서 경로 중간에 낀 공격자가 바깥 출발지를 바꿔 끝점을 엉뚱한 곳으로 돌릴 수 있다. 내용은 여전히 풀 수 없다(Known Limitations "Roaming Mischief").
- **말이 없다** — 보낼 것이 없으면 아무것도 보내지 않는다. NAT 뒤의 피어가 조용히 있으면 NAT의 매핑이 지워지고(11의 idle timeout), 그 뒤에는 밖에서 그 피어에게 **먼저** 보낼 수 없다.
- **살려 두기** — `PersistentKeepalive`를 켜면 그 간격마다 인증된 빈 패킷을 보내 매핑을 지킨다. 기본은 꺼져 있고, 문서는 여러 방화벽에 맞는 값으로 25초를 든다(Quick Start "NAT and Firewall Traversal Persistence", wg(8)).
  - 맞바꿈: 켜면 밖에서 언제든 닿지만 조용함을 잃는다. 문서는 필요하지 않으면 켜지 말라고 적는다. 밖에서 먼저 걸 일이 없는 쪽에는 필요 없다.

### 6. MTU — 한 겹마다 줄어든다

감싼 뒤의 패킷이 언더레이의 MTU에 들어가야 한다. 그래서 터널 인터페이스의 MTU는 **언더레이의 MTU에서 덧붙는 바이트를 뺀 값**이다.

| 터널 | 언더레이 1500일 때 인터페이스 MTU | 근거 |
|---|---|---|
| IPIP | 1480 | 바깥 IP 20을 뺀다(`ip_tunnel.c`의 식으로 계산 — 돌려 보지 않음) |
| GRE | 1476 | 바깥 IP 20 + GRE 4(같음) |
| VXLAN | 1450 | 50을 뺀다(58의 실험에서 장치가 1450으로 잡혔다) |
| WireGuard | 1420 | 80을 뺀다(`device.c`, 백서 §4의 예) |

- WireGuard가 60이 아니라 80을 빼는 것은 바깥이 IPv6일 때(40 + 8 + 16 + 16)에 맞춘 것이다. 리눅스 구현은 IPv4와 IPv6 헤더 가운데 큰 쪽으로 계산한다(`device.c`).
- 언더레이가 1500보다 작으면 그만큼 더 줄여야 한다. `wg-quick`은 끝점으로 가는 경로(끝점을 모르면 기본 경로)의 MTU에서 80을 빼서 정한다(`wg-quick`의 `set_mtu_up`).
- **터널 위의 터널**은 두 번 줄어든다. WireGuard(1420) 위에 VXLAN 오버레이를 올리면 안쪽은 1420 − 50 = 1370까지다. 클러스터의 노드를 VPN으로 이을 때 이 계산을 빠뜨리기 쉽다(장애 5).
- MTU를 맞추지 못했을 때의 일은 10에 있다. 감싸는 쪽은 터널의 MTU를 기억해 두었다가 원래 보낸 쪽에 "너무 크다"를 돌려줄 수 있어야 한다(RFC 2003 §5.1). 그 알림이 막히면 10의 PMTUD 블랙홀이고, 급한 우회는 MSS 클램핑이다.
- 리눅스의 WireGuard는 바깥 패킷에 DF를 켜지 않고 보낸다(`socket.c`의 `udp_tunnel_xmit_skb` 호출). 인터페이스 MTU를 언더레이보다 크게 잡으면 바깥 패킷이 조각날 수 있고, 조각이 왜 나쁜지는 10에 있다(해석).

### 7. NAT 뒤의 두 피어 — 구멍 뚫기, 중계, 메시

지금까지는 한쪽(GB)이 공인 주소를 가졌다. 그 꼴이 **허브-스포크**다. 스포크들은 NAT 뒤에서 허브로 먼저 나가기만 하면 되고, 이것은 보통의 클라이언트-서버와 같다.\
대가는 모든 트래픽이 허브를 거친다는 것이다. 서로 옆에 있는 두 스포크도 먼 허브를 돌아간다.

모든 노드를 서로 직접 잇는 것이 **메시**다. 풀 일이 셋 생긴다.

- **설정의 수** — 노드 10대를 모두 이으면 노드마다 상대 9대를 알아야 해서 터널 끝점 설정이 10 × 9 = 90개다(Tailscale "How Tailscale works"). 키를 바꾸거나 노드를 더할 때마다 모든 노드를 고쳐야 한다.
- **주소를 모른다** — 노트북의 주소는 고정이 아니다.
- **양쪽이 NAT 뒤다** — 아무도 먼저 받을 수 없다.

```text
  피어 P (NAT-P 뒤)                 조정 서버 · STUN 서버                 피어 Q (NAT-Q 뒤)
     | -- "내 주소가 어떻게 보이나?" --------> |                                |
     | <- "P:p 로 보인다" ------------------- |  <------- 같은 일 ("Q:q") ---- |
     | <- "상대는 Q:q, 공개키는 …" ---------- |  -- "상대는 P:p, 공개키는 …" -> |     조정 서버가 양쪽에 알려 준다
     | == UDP: P:p -> Q:q ====================== X  NAT-Q 가 버린다(처음 보는 출발지)
     |          그러나 NAT-P 는 "Q:q 로 나간 적 있음"을 기억한다
     | <======================= UDP: Q:q -> P:p == |     NAT-P 가 "답"으로 보고 통과시킨다
     | == UDP: P:p -> Q:q =======================> |     이제 NAT-Q 도 통과시킨다
```

- **상태 방화벽의 규칙을 거꾸로 쓴다** — 방화벽과 NAT는 "나간 패킷과 맞는 들어오는 패킷"만 통과시킨다. 그 판단은 주소와 포트가 맞는지만 본다. 그래서 **양쪽이 거의 같은 때에 서로에게 보내면** 양쪽 NAT가 모두 상대의 패킷을 답으로 본다(Tailscale "How NAT traversal works"). 구멍 뚫기(hole punching)다.
- **자기 바깥 주소를 알아낸다** — NAT 뒤에서는 자기가 밖에서 어떤 주소와 포트로 보이는지 모른다. 공인 주소의 서버에 물으면 서버가 본 주소를 돌려준다. 이 일을 하는 프로토콜이 STUN(Session Traversal Utilities for NAT)이고, 그렇게 알아낸 주소를 reflexive transport address라 한다(RFC 8489 §1 · §2). 통신에 쓸 **그 소켓으로** 물어야 한다. 소켓마다 NAT의 매핑이 다르다(Tailscale 같은 글).
- **때와 주소를 맞출 길이 따로 있어야 한다** — 서로의 주소와 공개키를 주고받고 시작할 때를 맞추려면 이미 닿는 다른 길이 필요하다. 메시 VPN에서는 조정 서버가 그 일을 한다.
- **안 되는 NAT가 있다** — 목적지마다 다른 포트를 주는 NAT에서는 STUN 서버에 보인 포트와 피어에게 보일 포트가 다르다. 알아낸 주소가 쓸모없어진다. 매핑의 종류와 RFC가 목적지와 무관한 매핑을 요구하는 까닭은 11에 있다. UDP를 통째로 막는 망도 있다.
- **그래서 중계가 있다** — 직접 길이 안 열리면 양쪽이 모두 닿는 서버가 패킷을 옮긴다. 표준의 이름은 TURN(Traversal Using Relays around NAT)이고, 후보 주소(인터페이스의 주소 · STUN으로 얻은 주소 · 중계의 주소)를 모아 되는 길을 고르는 절차가 ICE(Interactive Connectivity Establishment)다(RFC 8445 §2.1). Tailscale은 HTTPS 위에서 도는 자체 중계(DERP)를 쓴다.
  - 중계는 내용을 못 본다. 암호화의 두 끝이 피어이고 개인키는 노드를 떠나지 않으므로, 중계는 이미 암호화된 패킷을 옮길 뿐이다(Tailscale "How Tailscale works").
  - 중계는 느리다. 먼저 중계로 통신을 시작하고 직접 길이 열리면 그리로 옮기는 식으로 쓴다(Tailscale "How NAT traversal works").
- **제어와 데이터를 가른다** — 조정 서버는 공개키와 끝점과 정책을 나눠 주기만 하고 트래픽은 지나가지 않는다. 같은 글의 말로는 제어 쪽은 허브-스포크이고 데이터 쪽이 메시다. 조정 서버가 멈춰도 이미 맺은 터널로 가는 데이터는 조정 서버를 지나지 않는다(해석). 반대로 조정 서버는 누구에게 어느 공개키를 줄지 정하므로, 그 서버를 믿는다는 전제가 깔린다(해석).

## 쓰이는 자료구조·알고리즘

- **트라이와 가장 긴 접두사 일치** — 허용 대역은 접두사의 트라이에 들어 있고, 목적지(보낼 때) · 출발지(받을 때)로 찾는다(`allowedips.c`). 경로 표와 같은 구조다. [08](../08-routing-and-longest-prefix-match/2-summary.md) · [data-structure/09-trie](../../data-structure/09-trie/2-summary.md) · [20-radix-trie](../../data-structure/20-radix-trie/2-summary.md).
- **해시 표** — 받은 데이터 메시지의 수신자 색인으로 세션을, 핸드셰이크의 공개키로 피어를 찾는다(`peer.c`의 색인 표와 공개키 표). VXLAN의 "안쪽 MAC → 상대 끝점" 전달 표도 해시 표다(58). [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **카운터와 창** — 데이터 메시지의 64비트 카운터로 이미 받은 패킷이 다시 오는 것을 거른다. UDP는 차례가 바뀌어 오므로 "지금까지의 가장 큰 값"만 보지 않고 최근 범위를 비트 묶음으로 기억한다(`messages.h`의 `COUNTER_BITS_TOTAL`).
- **AEAD와 키 합의** — ChaCha20-Poly1305, Curve25519. [security/03](../../security/03-symmetric-encryption-and-aead/2-summary.md) · [security/07](../../security/07-key-exchange-forward-secrecy/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 어떤 터널을 고르나

쉬운 예부터. 같은 건물의 두 층을 잇는 사내 우편에는 자물쇠가 필요 없다. 택배 회사에 맡길 때는 필요하다. "누구의 망을 지나는가"가 첫 물음이다.

- **믿는 망 안에서 주소 공간만 잇는다** — 암호화 없는 터널로 충분하다. IP만 실으면 IPIP, 여러 종류나 흐름의 구분이 필요하면 GRE, 같은 2계층 망처럼 보여야 하거나 겹친 망이 많으면 VXLAN이다(58).
- **인터넷을 건넌다** — 상대 확인과 암호화가 있어야 한다. 양쪽을 내가 정할 수 있으면 WireGuard가 설정이 가장 적다.
- **상대가 IPsec만 한다** — 클라우드의 VPN 게이트웨이나 다른 회사의 장비와 이을 때는 표준인 IPsec을 쓴다.
  - IPsec은 ESP(IP 프로토콜 번호 50)로 암호화와 무결성을 준다. 전송 모드는 IP 헤더 뒤의 상위 프로토콜만 보호하고, 터널 모드는 IP 패킷 전체를 감싼다. 한쪽 끝이 보안 게이트웨이면 두 가지 예외를 빼고 터널 모드여야 한다(RFC 4301 §3.2 · §4.1).
  - 키와 알고리즘은 IKEv2가 협상한다. UDP 500을 쓰고, NAT가 있으면 IKE와 UDP로 감싼 ESP가 모두 UDP 4500으로 간다(RFC 7296 §2 · §2.23, RFC 3948). WireGuard와 달리 고를 것이 많고, 그만큼 양쪽 설정이 맞지 않아 붙지 않는 일이 잦다(해석).
- **포트 하나만 필요하다** — 안쪽 DB 하나에 내 PC의 도구로 붙는 정도면 SSH의 포트 포워딩이 더 작다(54). 서비스끼리의 상호 인증이 목적이면 망을 잇지 않고 mTLS를 쓴다([32](../32-mtls-and-cert-operations/2-summary.md)).

### 2. WireGuard로 두 지점과 노트북을 잇는다

3절의 GB 설정에 맞는 반대쪽이다. 아래 설정과 명령은 프로젝트의 문서와 매뉴얼에서 옮긴 것이고 **이 PC에서 돌리지 않았다**.

```ini
# 노트북
[Interface]
PrivateKey = <노트북의 개인키>
Address = 192.0.2.201/32

[Peer]
PublicKey = <GB의 공개키>
Endpoint = 203.0.113.1:51820
AllowedIPs = 192.0.2.0/24
```

```bash
umask 077                                            # 개인키 파일을 나만 읽게
wg genkey | tee privatekey | wg pubkey > publickey   # 키 쌍 만들기 (Quick Start)
wg-quick up wg0                                      # 인터페이스 · 주소 · MTU · 경로를 한 번에
wg show wg0                                          # 피어마다 endpoint · allowed ips · latest handshake · transfer
ip route get 192.0.2.130                             # 이 목적지가 wg0 으로 나가는가
```

- 노트북의 허용 대역 `192.0.2.0/24`는 "이 대역으로 가는 것은 GB에게"다. 두 지점의 대역이 모두 이 안에 있다. 인터넷 트래픽은 터널에 넣지 않는다. 노트북은 늘 먼저 거는 쪽이라 `PersistentKeepalive`를 적지 않았다(5절).
- 노트북에서 지점 A(192.0.2.10)까지 가려면 **세 곳**이 맞아야 한다. 노트북의 허용 대역, GB가 받은 패킷을 GA로 넘기는 전달 설정과 GA 피어의 허용 대역, 그리고 GA의 설정에 노트북의 주소(192.0.2.201)가 GB 피어의 허용 대역으로 들어 있어야 답이 돌아온다.
- 게이트웨이 뒤의 호스트는 터널을 모른다. 호스트의 기본 게이트웨이가 GA · GB가 아니면 답이 터널로 돌아오지 않는다. 그때는 호스트나 망의 라우터에 상대 대역의 경로를 넣는다(08).
- `wg genkey | wg pubkey`는 이 PC에서 돌려 봤다. 키는 32바이트이고 base64로 44글자다. 같은 개인키에서는 같은 공개키가 나온다.
- 개인키는 그 기기 밖으로 내보내지 않는다. 기기를 잃으면 상대 쪽 설정에서 그 피어를 지운다(`wg set … peer … remove`, wg(8)). 인증서의 폐기 목록 같은 장치는 따로 없다(해석).

### 3. 터널이 안 될 때 — 바깥에서 안쪽으로 좁힌다

증상은 대개 "ping이 안 간다" 하나다. 원리는 겹이 둘이라는 것이다. 바깥 겹부터 확인한다.

```bash
# (1) 바깥: 암호화된 UDP 가 언더레이로 나가고 들어오는가
tcpdump -ni eth0 udp port 51820
# (2) 핸드셰이크: latest handshake 가 있는가, transfer 의 받은 쪽이 느는가
wg show wg0
# (3) 안쪽 경로: 목적지가 터널 인터페이스로 가는가, 허용 대역에 드는가
ip route get 192.0.2.130
wg show wg0 allowed-ips
# (4) 크기: 작은 것은 되고 큰 것만 안 되는가 (DF 켠 ping — 10)
ping -M do -s 1392 -c 2 192.0.2.130      # 1392 + 8 + 20 = 1420
```

- (1)에서 나가는 패킷만 보이고 들어오는 것이 없다 → 상대의 UDP 포트가 막혔거나, 끝점 주소가 틀렸거나, 키가 틀렸다. 방화벽이 조용히 버린 것과 틀린 키는 밖에서 구별되지 않으므로(4절의 실험) **받는 쪽에서도** 캡처한다. 듣는 이가 없는 포트라면 ICMP port unreachable이 돌아오는데, 위의 필터로는 보이지 않으니 `or icmp`를 더해 본다.
- (2)에서 핸드셰이크 시각이 없다 → 키가 서로 맞지 않거나 바깥 길이 막혔다(장애 1). 시각은 있는데 받은 바이트가 거의 늘지 않는다(상대는 받기만 해도 32바이트의 빈 패킷은 보낸다) → 상대가 답을 터널로 보내지 못한다(상대의 허용 대역 · 경로).
- (3)에서 다른 인터페이스가 나온다 → 경로 표의 문제다. `wg0`이 나오는데 ping이 `Required key not available`로 실패한다 → 허용 대역에 없다(장애 2).
- (4)에서 큰 것만 실패한다 → MTU다(6절 · 장애 5).

## 장애 시나리오와 대처

### 1. 핸드셰이크가 생기지 않는다 — 어디에도 오류가 없다

- **현상**: 설정을 넣고 인터페이스를 올렸는데 통신이 안 된다. 명령은 모두 성공했다.
- **보이는 형태**: 터널 너머로 가는 ping이 응답 없이 멈춘다. `wg show`에 `latest handshake` 줄이 없고 보낸 바이트만 조금씩 는다(핸드셰이크 시작 메시지가 나간 만큼 — `show.c` · `socket.c`). 애플리케이션에서는 연결 타임아웃이다.
- **원인**: 공개키를 잘못 넣었거나(자기 공개키를 상대 자리에 넣는 일이 흔하다), 상대의 UDP 포트가 방화벽에 막혔거나, 끝점 주소가 틀렸다. WireGuard는 인증되지 않은 패킷에 답하지 않으므로 셋이 **같은 모습**이다(4절).
- **대처**
  - 양쪽에서 `wg show`의 `public key`와 상대 설정의 `PublicKey`를 글자대로 견준다.
  - 받는 쪽의 언더레이에서 캡처한다. 패킷이 도착하지 않으면 길의 문제, 도착하는데 답이 없으면 먼저 키를 의심한다. 보낸 쪽의 시계가 뒤로 돌아간 경우에도 핸드셰이크가 되지 않는다(Known Limitations "Unreliable Monotonic Counter").
  - 리눅스 커널 모듈은 동적 디버그를 켜면 버린 까닭을 커널 로그에 남긴다(wg(8) "DEBUGGING INFORMATION").

### 2. 터널은 살아 있는데 한 대역만 가지 않는다

- **현상**: 지점 B의 서버에는 닿는데, 새로 더한 대역이나 다른 지점으로만 안 간다. 피어를 하나 더하자 멀쩡하던 대역이 끊기기도 한다.
- **보이는 형태**: `ping: sendmsg: Required key not available`(`ENOKEY`) 또는 "Destination Host Unreachable". 받는 쪽에서는 오류 없이 인터페이스의 수신 오류 카운터만 는다.
- **원인**: 그 목적지가 어느 피어의 허용 대역에도 없다. 또는 같은 대역을 두 피어에 적어 뒤의 피어가 가져갔다. 받는 쪽이라면 풀린 패킷의 출발지가 그 피어의 허용 대역 밖이라 버려진 것이다(3절).
- **대처**
  - `wg show wg0 allowed-ips`로 대역마다 **한 피어**에만 있는지 본다.
  - 경로 표와 허용 대역을 함께 고친다. 경로만 넣으면 `ENOKEY`, 허용 대역만 넣으면 패킷이 터널로 들어오지 않는다.
  - 돌아오는 길을 본다. 상대 쪽 설정에 **내 출발지 주소**가 허용 대역으로 들어 있어야 한다.

### 3. 가만히 둔 뒤에는 밖에서 안으로 걸리지 않는다

- **현상**: 집의 서버를 WireGuard로 이어 두었다. 서버에서 먼저 무언가를 보낸 직후에는 밖에서 접속되는데, 한동안 지나면 안 된다.
- **보이는 형태**: 밖에서 터널 주소로 거는 SSH나 HTTP가 타임아웃이다. 안쪽에서 ping 한 번을 보내면 다시 된다.
- **원인**: 서버는 NAT 뒤에 있고 보낼 것이 없어 조용했다. NAT가 매핑을 지웠고, 허브가 기억하는 끝점으로 보낸 패킷은 NAT에서 버려진다(5절, 11의 idle timeout).
- **대처**
  - NAT 뒤에 있으면서 **밖에서 먼저 닿아야 하는** 피어에 `PersistentKeepalive = 25`를 넣는다.
  - 모든 피어에 넣지는 않는다. 늘 먼저 거는 쪽(노트북)에는 필요 없고, 배터리를 쓰는 기기에서는 비용이다.

### 4. 전체 터널을 켜자 터널이 멎는다 — 끝점으로 가는 길이 터널 안으로 들어갔다

- **현상**: 모든 트래픽을 터널로 보내려고 기본 경로를 터널 인터페이스로 바꿨다. 그 순간 터널을 포함해 모든 통신이 멈춘다.
- **보이는 형태**: 언더레이의 캡처에 끝점으로 가는 UDP가 보이지 않는다. 기본 경로를 되돌리면 곧바로 살아난다(해석 — 돌려 보지 않았다).
- **원인**: 감싼 패킷의 목적지(상대의 끝점)도 기본 경로를 따른다. 그 기본 경로가 터널이므로 감싼 패킷이 다시 터널로 들어간다(1절의 두 번째 조회).
- **대처**
  - 끝점의 주소로 가는 경로 하나를 원래 게이트웨이로 **따로** 적는다(WireGuard 문서 "Routing All Your Traffic"의 옛 방법).
  - `wg-quick`에 맡긴다. WireGuard가 내보내는 바깥 패킷에 표시(fwmark)를 달고, 표시가 **없는** 패킷만 터널용 경로 표를 보게 하는 규칙을 넣는다(`wg-quick`의 `add_default`).
  - 터널을 내렸을 때 평문이 원래 길로 새는 것이 걱정이면, 터널 밖으로 나가는 표시 없는 패킷을 막는 규칙을 더한다(wg-quick(8)의 예).

### 5. 터널 위에 터널 — 작은 요청은 되고 큰 응답만 멈춘다

- **현상**: 노드들을 VPN으로 이은 클러스터에서, 또는 VPN 안에서 다른 VPN을 쓸 때, 접속과 작은 요청은 되는데 큰 응답 · 파일 전송 · TLS 핸드셰이크가 멈춘다.
- **보이는 형태**: `curl`이 연결된 뒤 멈춰 있다가 타임아웃 난다. 캡처에는 같은 크기의 큰 세그먼트가 되풀이해 재전송된다.
- **원인**: 안쪽 터널의 MTU를 **언더레이가 1500이라고 보고** 잡았다. 실제 언더레이는 바깥 터널의 1420이라, 감싼 패킷이 넘친다. "너무 크다"는 알림이 터널의 겹을 지나 돌아오지 못하면 보낸 쪽은 크기를 줄이지 않는다(6절, 10의 블랙홀).
- **대처**
  - 겹마다 빼서 계산한다. 1500 − 80(WireGuard) − 50(VXLAN) = 1370.
  - DF를 켠 ping으로 실제로 지나가는 크기를 잰다(적용 3의 (4)).
  - 당장은 터널의 게이트웨이에서 TCP의 MSS를 줄인다(10의 클램핑). UDP 트래픽은 이것으로 고쳐지지 않으므로 MTU를 바로잡는 것이 끝이다.

## 핵심 문장

- 터널은 패킷 전체를 다른 패킷의 본문으로 넣는 것이다. 운영체제에는 가상 인터페이스이고 경로 표의 한 줄이며, 경로 조회가 안쪽과 바깥으로 두 번 일어난다.
- 터널은 암호화가 아니다. IPIP · GRE · VXLAN은 안쪽이 그대로 보인다. 상대 확인과 암호화를 더한 것이 VPN이다.
- WireGuard에서 피어는 공개키 하나다. 허용 대역은 보낼 때는 피어를 고르는 라우팅 표이고 받을 때는 출발지를 거르는 목록이다.
- WireGuard는 인증되지 않은 패킷에 답하지 않는다. 밖에서 보이지 않는 대신, 잘못 넣은 키도 막힌 포트와 똑같이 조용하다.
- 한 겹마다 MTU가 줄어든다. 터널 위에 터널을 올리면 두 번 빼야 한다.
- NAT 뒤의 두 피어는 양쪽이 동시에 보내 길을 연다. 안 되는 NAT에서는 중계로 가고, 조정 서버는 키와 주소만 나를 뿐 트래픽은 지나가지 않는다.

## 관련 주제·근거

- 선행
  - [02-encapsulation](../02-encapsulation/2-summary.md) — 헤더가 쌓이는 구조, VXLAN의 헤더와 50바이트.
  - [08-routing-and-longest-prefix-match](../08-routing-and-longest-prefix-match/2-summary.md) — 경로 표와 가장 긴 접두사 일치.
  - [10-fragmentation-mtu-pmtud](../10-fragmentation-mtu-pmtud/2-summary.md) — MTU · PMTUD 블랙홀 · MSS 클램핑.
  - [11-nat-and-conntrack](../11-nat-and-conntrack/2-summary.md) — 매핑의 종류와 idle timeout.
  - [13-routing-protocols-ospf-bgp](../13-routing-protocols-ospf-bgp/2-summary.md) — 읽는 차례의 앞. 터널 너머의 대역을 라우팅 프로토콜로 알릴 때.
- 후속·연결
  - [14-udp](../14-udp/2-summary.md) — 읽는 차례의 다음. 터널이 올라타는 UDP.
  - [58-cluster-networking-overlay-pod-service-ingress](../58-cluster-networking-overlay-pod-service-ingress/2-summary.md) — 노드 사이의 VXLAN 오버레이와 실험.
  - [54-ssh-protocol-and-tunnels](../54-ssh-protocol-and-tunnels/2-summary.md) — TCP 연결 하나를 싣는 포트 포워딩. [32-mtls-and-cert-operations](../32-mtls-and-cert-operations/2-summary.md) — 망을 잇지 않고 서비스끼리 인증하는 쪽.
  - [48-firewalls-and-network-policy](../48-firewalls-and-network-policy/2-summary.md) — drop과 reject. [50-network-diagnostics](../50-network-diagnostics/2-summary.md) — `tcpdump` · `ip route`.
  - [security/03-symmetric-encryption-and-aead](../../security/03-symmetric-encryption-and-aead/2-summary.md) · [security/07-key-exchange-forward-secrecy](../../security/07-key-exchange-forward-secrecy/2-summary.md) — AEAD와 키 합의.
- 표준
  - RFC 2003 "IP Encapsulation within IP" §3.1 바깥 헤더의 칸(Protocol 4 · TTL · DF), §3.2 경로 루프, §5.1 터널의 MTU <https://www.rfc-editor.org/rfc/rfc2003.html>
  - RFC 2784 "Generic Routing Encapsulation (GRE)" §2 헤더, §2.4 Protocol Type, §6 보안 고려 <https://www.rfc-editor.org/rfc/rfc2784.html> · RFC 2890 §2.1 Key <https://www.rfc-editor.org/rfc/rfc2890.html>
  - RFC 7348 "VXLAN" §5 헤더 · VNI · UDP 포트 <https://www.rfc-editor.org/rfc/rfc7348.html> · RFC 8926 "Geneve" §3 <https://www.rfc-editor.org/rfc/rfc8926.html>
  - IANA "Assigned Internet Protocol Numbers" — 4 · 47 · 50 <https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml>
  - RFC 4301 "Security Architecture for the Internet Protocol" §3.2 · §4.1 <https://www.rfc-editor.org/rfc/rfc4301.html> · RFC 7296 "IKEv2" §2 · §2.23 <https://www.rfc-editor.org/rfc/rfc7296.html> · RFC 3948 "UDP Encapsulation of IPsec ESP Packets" §1 <https://www.rfc-editor.org/rfc/rfc3948.html>
  - RFC 8489 "STUN" §1 · §2 <https://www.rfc-editor.org/rfc/rfc8489.html> · RFC 8445 "ICE" §2.1 후보의 종류 <https://www.rfc-editor.org/rfc/rfc8445.html>
- WireGuard(2026-12-24에 받은 것)
  - 프로젝트 문서 — "Conceptual Overview"(Cryptokey Routing · Built-in Roaming) <https://www.wireguard.com/> · "Protocol & Cryptography"(메시지의 꼴 · 타이머 · DoS Mitigation) <https://www.wireguard.com/protocol/> · "Quick Start"(키 만들기 · 살려 두기) <https://www.wireguard.com/quickstart/> · "Known Limitations"(TCP Mode · Roaming Mischief · Unreliable Monotonic Counter) <https://www.wireguard.com/known-limitations/> · "Routing & Network Namespaces" <https://www.wireguard.com/netns/>
  - Jason A. Donenfeld, "WireGuard: Next Generation Kernel Network Tunnel"(백서) §1 · §2 · §2.1 · §3 · §4 · §5.3 <https://www.wireguard.com/papers/wireguard.pdf>
  - 리눅스 커널 v7.4 `drivers/net/wireguard/` — `messages.h`(메시지의 구조와 상수) · `device.c`(MTU · `ENOKEY`) · `allowedips.c` · `receive.c`(출발지 검사) · `send.c`(채움 · 키 바꾸기) · `socket.c` · `peer.c` <https://github.com/torvalds/linux/tree/v7.4/drivers/net/wireguard> · `net/ipv4/ip_tunnel.c`(`ip_tunnel_bind_dev`의 MTU)
  - wg(8) · wg-quick(8)과 `wg-quick` 스크립트 — 이 PC의 wireguard-tools v1.0.20210914 <https://man7.org/linux/man-pages/man8/wg.8.html> · 같은 태그의 `src/show.c`(`wg show`가 찍는 줄) <https://git.zx2c4.com/wireguard-tools/tree/src/show.c?h=v1.0.20210914>
- 메시 VPN(만든 쪽의 글)
  - Avery Pennarun, "How Tailscale works"(2020-03-20) — 허브-스포크와 메시, 조정 서버, DERP <https://tailscale.com/blog/how-tailscale-works>
  - David Anderson, "How NAT traversal works"(2020-08-21) — 상태 방화벽, 동시 전송, STUN, 어려운 NAT, 중계 <https://tailscale.com/blog/how-nat-traversal-works>
- 실험 목록
  - 손으로 감싼 패킷 여섯 개를 pcap 파일로 쓰고 `tcpdump`로 읽음 — Python 3.12.3, cryptography 41.0.7, tcpdump 4.99.4(libpcap 1.10.4), Ubuntu 24.04. 3회 같은 출력(2026-12-24).
  - `mac1` 규칙의 모형 수신기와 UDP 패킷 넷 — Python 3.12.3(표준 라이브러리의 `hashlib.blake2s`), Linux 7.0.0, 루프백. 5회 같은 출력(2026-12-24).
  - `wg genkey` · `wg pubkey` — wireguard-tools v1.0.20210914. 키의 길이와 같은 개인키에서 같은 공개키가 나오는 것만 봤다.
  - 돌리지 않은 것: 터널 장치(IPIP · GRE · VXLAN · WireGuard)를 만들어 실제로 패킷을 주고받는 일. 이 PC의 작업 환경에서는 네트워크 네임스페이스를 만들 수 없었고 sudo를 쓰지 않았다. 그래서 인터페이스의 MTU, `ENOKEY`, 끝점 갱신, `wg show`의 출력, 적용 2 · 3의 명령은 소스와 문서에서 옮긴 것이다. NAT를 사이에 둔 구멍 뚫기와 IPsec도 돌리지 않았다.
