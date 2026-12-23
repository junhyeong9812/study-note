# network/56-container-and-cluster-networking — 컨테이너는 어떻게 네트워크에 붙나: 호스트 한 대 안의 veth · 브리지 · NAT · DNS — 정리 (힌트)

## 해결하는 문제

[os/28](../../os/28-containers-namespaces-cgroups/2-summary.md)은 "컨테이너는 보이는 것을 줄인 보통 프로세스"라고 했고, 줄이는 것 가운데 하나가 네트워크였다.\
네트워크 영역은 스위치([06](../06-switching-and-vlan/2-summary.md)), 라우팅([08](../08-routing-and-longest-prefix-match/2-summary.md)), NAT([11](../11-nat-and-conntrack/2-summary.md)), DNS 캐시([28](../28-dns-caching-and-ttl/2-summary.md)), 방화벽([48](../48-firewalls-and-network-policy/2-summary.md))을 하나씩 다뤘다.\
이 주제는 그 부품들이 **호스트 한 대 안에서** 어떻게 조립돼 컨테이너의 네트워크가 되는지를 다룬다. 읽는 자리는 48 뒤, [49](../49-what-happens-when-url/2-summary.md) 앞이다.\
여러 호스트에 걸친 클러스터(오버레이, 쿠버네티스의 Pod · Service · Ingress)는 이 글의 뒤 편(58번)이 맡는다.

네트워크 네임스페이스를 새로 만들면 그 안에는 꺼진 루프백 하나뿐이다.\
그대로는 옆 컨테이너와도, 호스트와도, 인터넷과도 말할 수 없다.\
풀어야 할 것은 넷이다. 격리된 스택을 호스트와 **잇고**, 호스트 밖에서 모르는 주소를 가진 컨테이너가 **밖으로 나가게** 하고, 밖에서 컨테이너의 서비스로 **들어오게** 하고, 뜰 때마다 바뀌는 주소 대신 **이름**으로 서로를 찾게 한다.

쉬운 예: 건물 안의 방마다 내선 전화가 있다. 내선 번호는 건물 안에서만 통하고, 방들은 교환기 하나에 물려 있다.\
밖으로 걸 때는 교환기가 건물의 대표 번호로 바꿔서 건다. 밖에서 걸려 온 전화는 "대표 번호의 8080번은 2번 방으로"라는 약속이 있는 것만 방으로 넘어간다.\
방 이름으로 걸 수 있게 건물 안에 전화번호부도 하나 둔다.

똑같은 구조다.\
방이 네트워크 네임스페이스, 전화선이 veth 쌍, 교환기가 브리지, 대표 번호로 바꿔 거는 일이 masquerade, 넘겨주는 약속이 포트 게시(DNAT), 전화번호부가 컨테이너 DNS다.

실무 예:
- 컨테이너 안의 앱이 `localhost:5432`로 호스트의 DB에 붙으려다 `Connection refused`를 받는다(장애 1).
- 호스트 방화벽에서 막아 둔 포트가 `-p`로 게시하자 밖에서 열린다(장애 2).
- Compose로 띄우면 `db`라는 이름으로 붙는데, `docker run`으로 따로 띄운 컨테이너에서는 이름이 풀리지 않는다(장애 3).

## 동작·원리

이 글은 리눅스 커널의 부품을 먼저 보고, Docker Engine(29.10 문서와 소스 기준)이 그 부품으로 무엇을 만드는지를 옆에 적는다.\
다른 컨테이너 런타임도 같은 부품을 쓰지만 규칙의 세부는 다르다.

### 1. 네트워크 네임스페이스 — 컨테이너마다 네트워크 스택 한 벌

- 네임스페이스의 뜻은 os/28에 있다. 네트워크 네임스페이스가 따로 갖는 것은 네트워크 장치, IPv4 · IPv6 스택, 라우팅 표, 방화벽 규칙, **포트 번호(소켓)** 등이다(network_namespaces(7)).
- 그래서 컨테이너마다 다음이 따로다.
  - 인터페이스 · 주소 · 라우팅 표 · 방화벽 규칙 — 컨테이너 안의 `eth0`은 호스트의 `eth0`이 아니다.
  - 포트 번호 — 컨테이너 둘이 저마다 80번을 들어도 부딪히지 않는다.
  - 루프백 — 컨테이너 안의 `127.0.0.1`은 그 컨테이너 자신이다. 호스트가 아니다.
- 새 네임스페이스에는 루프백 장치만 있고 꺼져 있다(아래 조립 실험의 1번). 바깥과 이을 장치를 넣어 줘야 한다.
- 물리 장치 하나는 한 네임스페이스에만 있을 수 있다(network_namespaces(7)). 호스트의 랜카드를 컨테이너마다 나눠 줄 수는 없으므로 가상 장치를 쓴다.

### 2. veth 쌍 — 네임스페이스 둘을 잇는 가상 랜선

  - *veth(virtual Ethernet)*: 둘이 한 쌍으로 만들어지는 가상 이더넷 장치다. 한쪽으로 보낸 패킷은 곧바로 반대쪽에서 받는다(veth(4)).
- 쌍의 한쪽을 다른 네임스페이스로 옮기면 두 네임스페이스 사이에 랜선 하나가 생긴다. 둘 가운데 한쪽이 내려가면 쌍 전체의 링크가 내려간다(veth(4)).
- 네임스페이스가 없어지면 그 안의 veth 장치는 없어진다(network_namespaces(7)). 아래 실험과 같은 환경에서 컨테이너 쪽 끝이 든 네임스페이스를 지우자 호스트 쪽 끝(`veth-c1`)도 함께 없어졌다. 컨테이너가 끝나면 호스트 쪽 끝도 사라지는 까닭이다.
- Docker의 브리지 드라이버는 컨테이너마다 쌍을 하나 만든다. 호스트 쪽 끝은 `veth`로 시작하는 이름을 받고, 컨테이너 쪽 끝은 `eth0` 같은 이름이 된다(moby `bridge_linux.go`의 `vethPrefix` · `defaultContainerVethPrefix`, 드라이버 옵션 `container_iface_prefix`의 기본값 `eth`).

### 3. 브리지 — 호스트 안의 스위치이자 게이트웨이

컨테이너가 여럿이면 호스트 쪽 끝들을 한데 물릴 스위치가 필요하다.\
리눅스 브리지가 그 스위치다(06의 "소프트웨어로 만든 스위치").

```text
  호스트의 네트워크 네임스페이스
 +--------------------------------------------------------------------+
 |   eth0 203.0.113.1  <---- 라우팅 · NAT(netfilter) ---->  br0        |
 |   (바깥 망)                                           192.0.2.1/24  |
 |                                                      (브리지)       |
 |                                              +---------+---------+ |
 |                                           veth-c1             veth-c2
 +---------------------------------------------||-----------------||--+
                                               ||                 ||
                                        +------++------+   +------++------+
                                        | eth0         |   | eth0         |
                                        | 192.0.2.2/24 |   | 192.0.2.3/24 |
                                        | 컨테이너 c1    |   | 컨테이너 c2    |
                                        +--------------+   +--------------+
```

- 브리지 장치는 두 가지 일을 한다.
  - **스위치** — veth의 호스트 쪽 끝들이 브리지의 포트다. 같은 브리지의 컨테이너끼리는 2계층에서 바로 오간다. MAC 학습은 06과 같다.
  - **게이트웨이** — 브리지 장치 자체에 주소를 준다. Docker는 브리지에 그 네트워크의 게이트웨이 주소를 주고, 이것이 브리지 망에서 다른 망으로 가는 기본 경로가 된다(Docker 문서 bridge 드라이버 "Skip Bridge IP address configuration").
- 컨테이너의 라우팅 표는 두 줄이다. 같은 서브넷은 `eth0`으로 직접, 나머지는 게이트웨이(브리지의 주소)로 보낸다. 08의 "직접 보낼까, 게이트웨이에게 줄까"가 그대로다.
- 컨테이너에서 호스트 밖으로 가는 패킷은 브리지에서 호스트의 IP 계층으로 올라가 **라우팅**된다. 호스트가 컨테이너들의 라우터가 되는 셈이다.
- Docker의 이름
  - 처음 띄우면 "default bridge" 네트워크가 하나 있고, `--network` 없이 띄운 컨테이너가 거기 붙는다(Docker 문서 Networking overview). 그 브리지 장치의 기본 이름이 `docker0`이다(dockerd 레퍼런스 `--bridge`).
  - 사용자가 만든 브리지 네트워크의 장치 이름은 기본으로 `br-`로 시작한다(Docker 문서 "Docker with nftables"의 예).
  - 서브넷은 따로 주지 않으면 데몬의 기본 주소 풀에서 고른다(Networking overview "Automatic subnet allocation"). 이 대역이 사내 대역과 겹칠 때의 증상은 [07](../07-ip-addressing-cidr/2-summary.md)의 장애 절에 있다.
- 서로 다른 브리지 네트워크의 컨테이너는 기본 설정에서 게시한 포트로만 서로 닿는다(Docker 문서 bridge 드라이버).

### 실험: 네임스페이스 · veth · 브리지를 손으로 조립한다

Docker 없이 `ip` 명령으로 위 그림을 만들었다.\
`unshare -Urnm`으로 연 사용자 · 네트워크 · 마운트 네임스페이스 하나가 "호스트" 노릇을 하고, 그 안에 `c1` · `c2` · `outside` 세 네트워크 네임스페이스를 만들었다.\
`outside`는 호스트 밖의 다른 기계 노릇을 한다. 주소는 문서용 예시 대역이다.

```bash
ip netns add c1                                         # 네임스페이스를 만든다
ip netns exec c1 ip -br link                            # (가) 처음에 무엇이 있나
ip link add br0 type bridge                             # 호스트 안의 스위치
ip addr add 192.0.2.1/24 dev br0                        # 브리지 주소 = 게이트웨이
ip link add veth-c1 type veth peer name eth0 netns c1   # veth 쌍. 한쪽 끝은 c1 안의 eth0
ip link set veth-c1 master br0                          # 호스트 쪽 끝을 브리지의 포트로
ip netns exec c1 ip addr add 192.0.2.2/24 dev eth0
ip netns exec c1 ip route add default via 192.0.2.1     # 기본 경로 = 브리지 주소
```

장치를 올리는 `ip link set … up` 줄은 줄였다.

(실험, Linux 7.0.0 · iproute2 6.1.0 · Ubuntu 24.04의 사용자 네임스페이스 안, 2026-12-23 — 6번 돌려 같은 출력. 아래 실험들도 같은 스크립트의 한 실행이다)

```text
--- 1. 새 네트워크 네임스페이스에 있는 것 ---
lo               DOWN           00:00:00:00:00:00 <LOOPBACK> 
(경로 표 끝 — 줄이 없다)
ping: connect: 네트워크가 접근 불가능합니다

--- 2. veth 쌍과 브리지로 잇는다 ---
[호스트]
  lo UNKNOWN 127.0.0.1/8
  br0 UP 192.0.2.1/24
  veth-out UP 203.0.113.1/24
[c1]
  lo UNKNOWN 127.0.0.1/8
  eth0 UP 192.0.2.2/24
[c1 경로 표]
  default via 192.0.2.1 dev eth0 
  192.0.2.0/24 dev eth0 proto kernel scope link src 192.0.2.2 
64 bytes from 192.0.2.3: icmp_seq=1 ttl=64 time=…
[브리지의 포트]
  veth-c1 master br0 state forwarding
  veth-c2 master br0 state forwarding
[브리지가 배운 MAC 수 — 포트마다]
  veth-c1: 1
  veth-c2: 1
```

- 1번: 새 네임스페이스에는 꺼진 `lo`뿐이고 경로가 한 줄도 없다. 그래서 `ping`이 패킷을 보내 보기도 전에 "Network is unreachable"(한글 로캘의 문구)로 끝난다.
- 2번: `c1`의 경로 표는 두 줄이다. `c1`에서 `c2`(192.0.2.3)로 가는 ping이 브리지를 건너 돌아왔고(스크립트가 시간 값을 `…`로 가렸다), 브리지는 포트마다 MAC을 하나씩 배웠다.
- 주소 목록은 `ip -4 -br addr`로 IPv4 주소가 있는 장치만 적었다. 호스트 쪽 veth 둘(`veth-c1` · `veth-c2`)은 목록에 없다. 주소 없이 브리지의 포트로만 쓰이기 때문이다.

### 4. 밖으로 나가기 — 전달과 masquerade

컨테이너에서 나온 패킷이 호스트 밖으로 가려면 두 가지가 더 필요하다. 호스트가 그 패킷을 다른 인터페이스로 **전달**해야 하고, 나가기 직전(POSTROUTING)에 **출발지를 호스트의 주소로** 바꿔야 한다.

- **전달(IP forwarding)** — 리눅스는 기본으로 인터페이스 사이의 전달을 하지 않는다. `net.ipv4.ip_forward`의 기본값이 0이다(커널 문서 ip-sysctl).
  - Docker는 기본 방화벽 백엔드(iptables)에서 이 값이 꺼져 있으면 시작할 때 켠다. 그렇게 켰을 때는 명시적으로 허용한 것 말고는 전달하는 패킷을 버리도록 방화벽도 함께 설정한다(Docker 문서 "Packet filtering and firewalls").
- **masquerade** — 컨테이너의 주소는 호스트 밖에서는 돌아올 길이 없는 주소다. 호스트를 떠날 때 출발지를 호스트의 주소로 바꾼다. SNAT · MASQUERADE의 뜻과 변환표는 11번에 있다.
  - Docker 문서는 이렇게 적는다. 브리지 네트워크는 기본으로 NAT가 켜져 있고, 호스트를 떠나는 패킷의 출발지는 그 패킷이 나가는 호스트 인터페이스의 주소로 바뀐다(Port publishing "Masquerade or SNAT for outgoing packets").
  - moby 저장소가 실제 데몬에서 떠 둔 규칙은 다음과 같다(iptablesdoc `usernet-portmap.md`, 서브넷 192.0.2.0/24 · 브리지 `bridge1`).

```text
-A POSTROUTING -s 192.0.2.0/24 ! -o bridge1 -j MASQUERADE
```

- 읽는 법: 출발지가 이 브리지의 서브넷이고 **그 브리지로 나가는 것이 아닌** 패킷의 출발지를 바꾼다. 같은 브리지 안의 통신은 바꾸지 않는다.
- 따라오는 결과
  - 바깥 서버가 보는 클라이언트 주소는 컨테이너가 아니라 **호스트**의 주소다(Docker 문서 bridge 드라이버 "Devices on the host's external networks only see the IP address of the Docker host").
  - 나가는 연결마다 호스트의 conntrack 표에 항목이 생긴다. 표가 차거나 항목이 지워질 때의 증상은 11번 그대로다.

### 실험: 전달을 켜고, 출발지를 바꾼다

`c1`에서 `outside`(203.0.113.2)의 HTTP 서버로 요청을 보냈다.\
서버는 자기가 본 출발지 주소를 본문으로 돌려준다.\
`outside`에는 192.0.2.0/24로 돌아가는 경로를 주지 않았다. 실제 인터넷이 컨테이너 대역을 모르는 것과 같다.\
전달은 `sysctl -w net.ipv4.ip_forward=1`로 켰고, 출발지 바꾸기는 nftables의 postrouting 갈고리에 `ip saddr 192.0.2.0/24 oifname != "br0" counter masquerade` 규칙으로 넣었다.

(실험, 위와 같은 실행 · nftables 1.0.9 · curl 8.9.1 · Python 3.12.7, 2026-12-23)

```text
--- 4. 밖으로 나가기 — 전달(ip_forward)과 출발지 바꾸기 ---
ip_forward=0, NAT 없음:    c1 -> outside  실패 (curl exit 28)
   outside 에 출발지 192.0.2.x 로 도착한 패킷 수(누적): 0
ip_forward=1, NAT 없음:    c1 -> outside  실패 (curl exit 28)
   outside 에 출발지 192.0.2.x 로 도착한 패킷 수(누적): 2
ip_forward=1, masquerade:  c1 -> outside  outside 가 본 출발지 = 203.0.113.1
```

- 1행: 전달이 꺼져 있으면 패킷이 호스트를 넘지 못한다. `outside`에 도착한 것이 0개다. curl의 종료 코드 28은 시간 초과다(curl(1) "Operation timeout").
- 2행: 전달만 켜면 패킷은 **도착한다**(SYN과 재전송, 2개). 그런데 출발지가 192.0.2.2라서 `outside`가 답을 돌려보낼 길이 없다. 클라이언트에게는 1행과 똑같은 시간 초과로 보인다.
- 3행: 출발지를 바꾸자 연결이 됐다. `outside`가 본 출발지는 호스트의 주소 203.0.113.1이다.

### 5. 포트 게시 — 들어오는 길은 DNAT

밖에서 보면 컨테이너의 주소는 없는 주소다.\
그래서 **호스트의 주소와 포트**를 컨테이너의 주소와 포트로 넘겨주는 약속을 만든다.

  - *포트 게시(publish)*: 호스트의 한 포트로 들어온 연결을 컨테이너의 한 포트로 넘기는 것이다. `docker run -p 8080:80`은 호스트의 8080을 컨테이너의 80에 잇는다(Docker 문서 "Port publishing and mapping").

```text
  밖의 클라이언트                호스트                                   컨테이너 c1
  203.0.113.2:40000 --> eth0 --> PREROUTING --> 라우팅 --> FORWARD --> br0 --> eth0
      dst=203.0.113.1:8080        (DNAT)        "c1 로"    (허용 검사)        dst=192.0.2.2:80
                                  목적지를 192.0.2.2:80 으로 바꾼다
  응답은 같은 길을 거꾸로 가고, conntrack 이 출발지를 203.0.113.1:8080 으로 되돌린다
```

- 게시하지 않은 포트는 호스트 밖에서 닿지 않는다. 같은 브리지의 컨테이너와 호스트에서는 게시하지 않아도 컨테이너의 모든 포트에 닿는다(Docker 문서 "Published ports").
- Docker는 게시를 방화벽 규칙으로 만든다. moby 저장소가 떠 둔 규칙이다(iptablesdoc `usernet-portmap.md`, `-p 8080:80` · 컨테이너 주소 192.0.2.2).

```text
-A PREROUTING -m addrtype --dst-type LOCAL -j DOCKER
-A DOCKER ! -i bridge1 -p tcp -m tcp --dport 8080 -j DNAT --to-destination 192.0.2.2:80
```

- 읽는 법: 목적지가 **호스트 자신의 주소**(`LOCAL`)인 패킷 가운데 TCP 8080으로 온 것의 목적지를 192.0.2.2:80으로 바꾼다. DNAT가 PREROUTING에 있는 까닭은 11번과 48번의 갈고리 그림에 있다. 라우팅 결정 **전에** 목적지를 바꿔야 "나에게 온 것"이 "지나가는 것"으로 바뀐다.
- 여기서 세 가지가 따라온다.
  - **컨테이너는 진짜 클라이언트 주소를 본다.** DNAT는 목적지만 바꾼다(아래 실험).
  - **패킷은 INPUT이 아니라 FORWARD를 지난다.** moby 문서는 Docker가 filter 테이블의 INPUT 체인을 쓰지 않으며, 호스트의 물리 망에서 온 패킷은 브리지 망으로 라우팅되면서 FORWARD 체인을 지난다고 적는다(iptablesdoc `index.md`). 호스트의 "들어오는 연결" 규칙이 게시한 포트에 듣지 않는 까닭이다(장애 2).
  - **기본은 모든 주소에 연다.** 호스트 주소를 주지 않으면 `0.0.0.0`과 `[::]`에 게시한다. Docker 문서는 이것을 "insecure by default"라고 적고, 호스트에서만 쓸 포트는 `-p 127.0.0.1:8080:80`처럼 루프백 주소를 붙이라고 한다(Port publishing).
- 밖에서 컨테이너의 주소로 **직접** 보낸 패킷은 기본으로 버려진다. 위 문서의 raw 테이블에 `-A PREROUTING -d 192.0.2.2/32 ! -i bridge1 -j DROP`이 있다.

### 실험: DNAT 앞뒤의 같은 패킷을 본다

`outside`에서 호스트의 8080으로 요청했다.\
그리고 같은 연결의 SYN과 SYN-ACK를 호스트의 바깥쪽 인터페이스(`veth-out`)와 브리지(`br0`)에서 따로 잡았다.\
규칙은 nftables의 prerouting 갈고리에 넣은 `fib daddr type local tcp dport 8080 counter dnat to 192.0.2.2:80` 한 줄이다.

(실험, 위와 같은 실행 · tcpdump 4.99.4, 2026-12-23)

```text
--- 5. 포트 게시 — 호스트의 8080 을 c1 의 80 으로(DNAT) ---
규칙 전:  outside -> 203.0.113.1:8080  실패 (curl exit 7)
규칙 뒤:  outside -> 203.0.113.1:8080  c1 가 본 출발지 = 203.0.113.2
같은 연결의 SYN 과 SYN-ACK 를 두 인터페이스에서 잡았다:
  veth-out  IP 203.0.113.2.40000 > 203.0.113.1.8080: Flags [S]
  veth-out  IP 203.0.113.1.8080 > 203.0.113.2.40000: Flags [S.]
  br0       IP 203.0.113.2.40000 > 192.0.2.2.80: Flags [S]
  br0       IP 192.0.2.2.80 > 203.0.113.2.40000: Flags [S.]
```

- 규칙 전: 호스트의 8080을 듣는 소켓이 없으니 바로 거절된다(curl 종료 코드 7은 연결 실패다 — curl(1) "Failed to connect to host").
- 규칙 뒤: `c1`이 본 출발지는 `outside`의 주소 그대로다. 같은 SYN이 바깥쪽에서는 `203.0.113.1.8080`행이고 브리지에서는 `192.0.2.2.80`행이다. 출발지 `203.0.113.2.40000`은 두 곳에서 같다.
- 돌아가는 SYN-ACK는 브리지에서 `192.0.2.2.80`발이고 바깥쪽에서 `203.0.113.1.8080`발이다. 되돌리는 규칙은 쓰지 않았다. conntrack이 첫 패킷에서 만든 변환표로 되돌린다(11번 "한 연결에 두 방향").

### 6. 같은 게시 포트, 들어오는 길은 하나가 아니다

PREROUTING은 인터페이스로 **들어온** 패킷만 지난다.\
호스트 자신이 만든 패킷은 OUTPUT 갈고리에서 시작한다(48번의 그림).\
그래서 같은 `호스트:8080`이라도 어디서 부르느냐에 따라 길이 다르다.

| 부르는 곳 | 지나는 갈고리 | Docker가 하는 일 |
|---|---|---|
| 호스트 밖 | PREROUTING의 DNAT | 5절의 규칙 |
| 호스트 자신, 호스트의 바깥 주소로 | OUTPUT의 DNAT | `-A OUTPUT ! -d 127.0.0.0/8 -m addrtype --dst-type LOCAL -j DOCKER` |
| 호스트 자신, `127.0.0.1`로 | 위 규칙이 루프백 목적지를 뺀다 | 사용자 공간 프록시(`docker-proxy`)가 받는다 |
| 같은 브리지의 컨테이너, 호스트 주소로 | DNAT 규칙이 그 브리지에서 온 것을 뺀다(`! -i bridge1`) | 변환되지 않고 호스트의 그 포트로 간다 — 거기서 듣는 것이 프록시다 |

- 표의 규칙은 iptablesdoc `usernet-portmap.md`의 것이다(사용자 공간 프록시를 켠 기본 설정). 아래 두 줄의 "프록시가 받는다"는 규칙이 빼는 것과 프록시가 듣는 자리에서 읽어 낸 것이고, 데몬을 띄워 확인하지는 않았다.
  - *사용자 공간 프록시(userland proxy)*: 게시한 호스트 포트를 듣고 있다가 받은 연결을 컨테이너로 이어 주는 보통 프로세스다. dockerd의 `--userland-proxy`는 "Use userland proxy for loopback traffic"이고 기본값이 true다(dockerd 레퍼런스). 데몬은 포트를 게시할 때 필요하면 `docker-proxy`를 띄우면서 호스트 주소와 호스트 포트를 넘긴다(moby `port_mapping_linux.go`의 `addPortMappings` 주석, `portmapper/proxy_linux.go`의 `-host-ip` · `-host-port`). 소스는 이것을 "방화벽 규칙만으로 채울 수 없는 포트 매핑에 쓴다"고 적는다(`bridge_linux.go`의 `EnableProxy` 주석).
- 프록시를 끄면(`--userland-proxy=false`) Docker는 규칙을 더 만든다. OUTPUT의 예외가 사라지고, 컨테이너가 호스트 주소를 거쳐 자기 자신의 게시 포트로 돌아오는 경우를 위한 MASQUERADE 규칙이 생긴다(iptablesdoc `usernet-portmap-noproxy.md`). 브리지 포트에는 hairpin 모드를 켠다(`bridge_linux.go`의 `setHairpinMode`).
  - *hairpin*: 브리지가 프레임을 받은 포트로 그 프레임을 되돌려 보내는 것이다. 기본은 꺼져 있다(bridge(8) `hairpin`).
- 이때 Docker는 `br_netfilter` 모듈과 `bridge-nf-call-iptables`도 필요로 한다(`bridge_linux.go`의 주석). 브리지 **안에서만** 오가는 프레임은 원래 IP 계층의 netfilter 갈고리를 지나지 않는다. 이 모듈이 그런 프레임을 라우팅되는 것처럼 꾸며 갈고리를 부른다(커널 문서 bridge "br_netfilter"). 적용 3 아래 실험의 3행과 5행이 그 차이다.

## 쓰이는 자료구조·알고리즘

- **브리지의 MAC 학습 표** — 포트마다 어떤 MAC이 있는지를 프레임에서 배워 해시 표에 둔다. 06과 같은 자가 학습이다. 구조는 [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md) 참고. Docker 문서는 브리지 네트워크 하나에 컨테이너가 1000개 이상 붙으면 리눅스 커널의 한계 때문에 불안정해진다고 적는다(bridge 드라이버 "Connection limit for bridge networks").
- **최장 접두사 매칭** — 컨테이너의 두 줄짜리 경로 표와 호스트의 경로 표에서 다음 홉을 고른다(08, [data-structure/20-radix-trie](../../data-structure/20-radix-trie/2-summary.md)).
- **갈고리의 규칙 사슬과 conntrack 변환표** — PREROUTING · FORWARD · OUTPUT · POSTROUTING에 걸린 규칙을 차례로 본다(48). DNAT · masquerade 규칙은 연결의 첫 패킷에서만 평가되고, 그 뒤 패킷과 응답은 변환표의 항목으로 바뀐다(11).
- **이름 표와 전달자** — 컨테이너 DNS는 "이름 → 지금의 주소" 표에서 먼저 찾고, 없으면 위쪽 서버에 넘긴다(아래 적용 4).

## 적용 — 풀어나가는 법

### 1. 지금 어떻게 이어져 있는지 본다

```bash
ip -br addr                          # 호스트: 브리지(docker0, br-…)와 veth 끝들
bridge link                          # 어느 veth 가 어느 브리지의 포트인가
ip route                             # 컨테이너 대역이 어느 브리지로 가나
docker network inspect <네트워크>      # 서브넷 · 게이트웨이 · 붙은 컨테이너와 주소
docker port <컨테이너>                 # 게시한 포트
nsenter -t <PID> -n ip route         # 컨테이너의 네임스페이스에서 호스트의 도구를 쓴다
```

- 컨테이너 안에는 `ip`가 없을 때가 많다. `nsenter -n`은 [50](../50-network-diagnostics/2-summary.md)에 있다.
- 컨테이너 안의 `eth0@if28`처럼 `@if` 뒤에 붙은 수는 짝의 인터페이스 번호다(Docker 문서 bridge 드라이버의 예 출력 `eth0@if28`). 짝을 찾는 다른 길은 `ethtool -S`의 `peer_ifindex`다(veth(4)).
- 순서는 안에서 밖으로다. 컨테이너의 주소와 경로 → 브리지의 포트 → 호스트의 전달 설정 → NAT 규칙과 카운터.

### 2. 컨테이너에서 호스트의 서비스에 붙는다

컨테이너 안의 `localhost`는 호스트가 아니다.\
호스트에 닿으려면 두 가지가 맞아야 한다. 컨테이너에서 갈 수 있는 호스트의 주소로 가야 하고, 호스트의 서비스가 그 주소를 듣고 있어야 한다.\
바로 아래 실험이 둘을 차례로 보인다.

### 실험: 포트 번호와 루프백은 네임스페이스마다 따로다

호스트에서 서버 둘을 띄웠다. 하나는 `127.0.0.1:9000`만, 하나는 `0.0.0.0:80`을 듣는다.\
`c1`과 `c2`에서도 저마다 `0.0.0.0:80`을 듣는 서버를 띄웠다.

(실험, 위와 같은 실행, 2026-12-23)

```text
--- 3. 포트 번호와 루프백은 네임스페이스마다 따로다 ---
80번을 듣는 서버 셋(호스트 · c1 · c2)이 함께 떴다:
  c1: 0.0.0.0:80
  c2: 0.0.0.0:80
  호스트: 0.0.0.0:80 127.0.0.1:9000 
호스트에서 127.0.0.1:9000   -> host 가 본 출발지 = 127.0.0.1
c1 에서    127.0.0.1:9000   -> 실패 (curl exit 7)
c1 에서    192.0.2.1:9000   -> 실패 (curl exit 7)
c1 에서    192.0.2.1:80     -> host 가 본 출발지 = 192.0.2.2
```

- 80번을 듣는 서버 셋이 부딪히지 않고 떴다. 포트 번호가 네임스페이스마다 따로이기 때문이다.
- `c1`의 `127.0.0.1`은 `c1` 자신이다. 거기에는 9000을 듣는 것이 없으므로 거절된다. 호스트에 닿으려면 호스트가 가진 주소 가운데 컨테이너에서 갈 수 있는 것, 곧 **브리지의 주소**(192.0.2.1)로 가야 한다.
- 그것만으로는 모자란다. 호스트의 서비스가 `127.0.0.1`만 듣고 있으면 브리지 주소로 온 연결도 거절된다(셋째 줄). 호스트의 서비스가 브리지 주소나 `0.0.0.0`을 들어야 한다(넷째 줄).

Docker에서는 브리지의 주소를 외우지 않고 `docker run --add-host host.docker.internal=host-gateway`로 이름을 붙여 쓴다.

- `host-gateway`는 기본으로 default bridge의 IPv4 주소로 풀린다(dockerd 레퍼런스 "Configure host gateway IP"). `host.docker.internal`은 그 값을 가리키는 관례적인 이름이다(`docker container run` 레퍼런스 `--add-host`).
- 호스트 쪽 서비스가 어느 주소를 듣는지는 `ss -ltn`으로 본다. `127.0.0.1:5432`면 컨테이너에서 닿지 않는다.

### 3. 게시한 포트가 어디까지 열리는지 정한다

- 호스트에서만 쓸 포트는 `-p 127.0.0.1:8080:80`으로 게시한다. 28.0.0보다 옛 판에서는 같은 2계층 망의 다른 호스트가 루프백에 게시한 포트에 닿을 수 있었다는 경고가 문서에 있다(Port publishing).
- 밖에서 오는 출발지를 좁히려면 Docker의 규칙보다 **먼저** 평가되는 자리에 규칙을 둔다. iptables 백엔드에서는 `DOCKER-USER` 체인이다(Docker 문서 "Docker with iptables").
- `DOCKER-USER`에 닿은 패킷은 이미 DNAT를 지났다. 목적지가 컨테이너의 주소와 포트로 바뀌어 있으므로, 원래의 호스트 포트로 고르려면 conntrack의 `--ctorigdstport`를 쓴다(같은 문서 "Match the original IP and ports for requests").
- nftables 백엔드(Docker 29.0.0에서 들어온 실험 기능)에는 `DOCKER-USER`가 없다. 같은 갈고리에 우선순위를 준 자기 테이블을 따로 만든다(Docker 문서 "Docker with nftables").

### 실험: 호스트 자신과 같은 브리지의 컨테이너가 게시 포트로 들어온다

5절의 PREROUTING 규칙만 있는 상태에서, 호스트 자신과 `c2`가 호스트의 8080을 불렀다.\
그다음 output 갈고리에 `ip daddr != 127.0.0.0/8 fib daddr type local tcp dport 8080 counter dnat to 192.0.2.2:80` 규칙을 더하고 `sysctl -w net.bridge.bridge-nf-call-iptables=0`으로 값을 바꿔 `c2`가 다시 부른 뒤, 값을 1로 되돌리고 호스트 자신이 다시 불렀다(`c2`의 패킷은 output 갈고리를 지나지 않는다).

(실험, 위와 같은 실행 · `br_netfilter` 모듈이 이미 올라 있는 호스트, 2026-12-23)

```text
bridge-nf-call-iptables = 1

--- 6. 같은 게시 포트로 호스트 자신과 같은 브리지의 컨테이너가 들어올 때 ---
호스트 -> 127.0.0.1:8080    실패 (curl exit 7)
호스트 -> 203.0.113.1:8080  실패 (curl exit 7)
c2     -> 203.0.113.1:8080  c1 가 본 출발지 = 192.0.2.3
bridge-nf-call-iptables=0 으로 바꾼 뒤:
c2     -> 203.0.113.1:8080  실패 (curl exit 28)
output 갈고리에 같은 DNAT 을 더한 뒤:
호스트 -> 203.0.113.1:8080  c1 가 본 출발지 = 203.0.113.1
호스트 -> 127.0.0.1:8080    실패 (curl exit 7)
```

- 1 · 2행: 호스트가 만든 패킷은 PREROUTING을 지나지 않는다. 밖에서는 되던 주소가 호스트 자신에게는 거절된다.
- 3 · 5행: `c2`의 패킷은 브리지로 들어와 PREROUTING에서 DNAT됐고 `c1`에 닿았다. `c1`의 답은 같은 브리지의 `c2`에게 **2계층으로 바로** 간다. `bridge-nf-call-iptables`가 1일 때는 연결이 됐고, 0으로 바꾸자 시간 초과가 났다. 커널 문서의 설명과 맞는다. 1이면 브리지 안의 프레임도 netfilter 갈고리를 지나므로 답의 출발지가 되돌려지고, 0이면 `c2`는 자기가 부른 적 없는 주소(192.0.2.2)에서 온 답을 받는다.
- 7행: OUTPUT 갈고리에 같은 DNAT를 두자 호스트의 바깥 주소로는 됐다.
- 8행: 루프백 목적지는 규칙에서 뺐으므로 여전히 거절된다. Docker가 이 길에 사용자 공간 프록시를 두는 자리다. 프록시 자체는 띄워 보지 않았다.

### 4. 주소 대신 이름으로 부른다

```text
  컨테이너 안                                        호스트
  앱 --> /etc/resolv.conf: nameserver 127.0.0.11
            |
            v
     내장 DNS 서버 ----- 같은 네트워크의 컨테이너 이름 · 별칭이면 --> 바로 답한다
            |
            +---------- 아니면 ------------------------------> 호스트에 설정된 DNS 서버로 넘긴다
```

- 컨테이너의 DNS 설정은 붙은 네트워크에 따라 다르다(Docker 문서 Networking overview "DNS services" · "User-defined networks").
  - **default bridge** — 호스트의 `/etc/resolv.conf`를 복사해 받는다. 컨테이너끼리는 주소로만 닿고 **이름으로는 서로를 찾지 못한다**.
  - **사용자가 만든 네트워크** — Docker의 내장 DNS 서버를 쓴다. 주소는 `127.0.0.11`이다. 같은 네트워크의 컨테이너를 이름이나 별칭으로 찾을 수 있고, 그 밖의 이름은 호스트에 설정된 DNS 서버로 넘긴다.
- `127.0.0.11`은 컨테이너의 루프백 대역이다. Docker는 컨테이너의 네임스페이스 **안에** DNS용 NAT 규칙을 만들어(Docker 문서 "Docker with iptables" 첫 문단), 이 주소의 53번으로 가는 질의를 내장 서버가 실제로 듣는 주소로 돌린다(moby `resolver_unix.go`의 `setupIptablesNAT`).
- 내장 DNS를 쓰는 컨테이너의 `resolv.conf`에는 `nameserver 127.0.0.11`이 들어가고, 호스트 설정에 올바른 `ndots` 옵션이 없으면 `options ndots:0`이 더해진다. 이미 있으면 그 값을 두고 바꾸지 않는다(moby `resolver.go`의 `ResolverOptions`, `resolvconf.go` `TransformForIntNS`의 주석). `ndots`와 검색 목록의 뜻은 28번에 있다.
- 호스트의 DNS 서버가 호스트의 루프백 주소여도(예: 로컬 캐시 해석기) 내장 DNS는 그 서버에 물을 수 있다. 호스트 설정에서 읽은 서버에는 **호스트의 네임스페이스에서** 질의를 보낸다(moby `resolvconf.go` `TransformForIntNS`의 주석). default bridge 쪽은 복사본에서 루프백 서버를 걸러 내고, 남는 것이 없으면 기본 외부 서버를 넣는다(같은 파일 `TransformForLegacyNw`).
- 내장 DNS가 컨테이너 이름에 주는 답의 TTL은 600초다(moby `resolver.go`의 `respTTL`).
- Compose는 프로젝트마다 `<프로젝트 이름>_default` 네트워크를 만들고 서비스를 거기 붙인다. 서비스 이름이 내장 DNS에 올라가므로 `db:5432`처럼 부른다(Docker 문서 "Networking in Compose").
  - 서비스끼리는 **컨테이너의 포트**로 부른다. 게시한 호스트 포트는 그 네트워크 밖에서 들어올 때만 쓴다(같은 문서).
  - 컨테이너를 다시 만들면 주소가 바뀐다. 이름은 그대로다(같은 문서, 장애 5).

## 장애 시나리오와 대처

### 1. 컨테이너에서 `localhost`로 호스트의 서비스에 붙지 못한다

- **현상**: 호스트에서 잘 되던 앱을 컨테이너로 옮겼더니 DB · 캐시 연결이 안 된다.
- **보이는 형태**: `Connection refused`(`ECONNREFUSED`). 대상은 `127.0.0.1:5432`나 `localhost:6379`다. 호스트에서 같은 주소로 붙으면 된다.
- **원인**: 컨테이너의 루프백은 컨테이너 자신이다(동작·원리 1절, 적용 2의 실험). 거기에는 그 포트를 듣는 것이 없다.
- **대처**
  - 대상이 컨테이너면 같은 네트워크에 붙이고 이름으로 부른다(적용 4).
  - 대상이 호스트의 프로세스면 `host-gateway`로 브리지의 주소를 쓴다. 그리고 호스트의 서비스가 그 주소(또는 `0.0.0.0`)를 듣게 한다. `127.0.0.1`만 들으면 여전히 거절된다.
  - 호스트의 서비스를 `0.0.0.0`에 열었으면 바깥 인터페이스로도 열린 것이다. 방화벽으로 좁힌다(48).

### 2. 호스트 방화벽에서 막은 포트가 게시하자 밖에서 열린다

- **현상**: 호스트 방화벽에 "들어오는 연결은 22와 443만"으로 해 뒀는데, `-p 5432:5432`로 띄운 DB가 인터넷에서 닿는다.
- **보이는 형태**: 호스트의 방화벽 상태 출력에는 그 포트가 없다. 밖에서 `nc -vz <호스트> 5432`가 성공한다.
- **원인**: 게시한 포트로 온 패킷은 PREROUTING에서 목적지가 컨테이너로 바뀌어 **FORWARD**를 지난다. INPUT 체인의 규칙은 보지 않는다(동작·원리 5절). Docker 문서는 ufw를 두고 같은 말을 한다. 패킷이 ufw가 쓰는 INPUT · OUTPUT 체인에 닿기 전에 nat 테이블에서 돌려지므로 방화벽 설정이 사실상 무시된다("Docker and ufw").
- **대처**
  - 밖에 열 필요가 없는 포트는 게시하지 않는다. 같은 네트워크의 컨테이너끼리는 게시 없이 닿는다.
  - 호스트에서만 쓸 것은 `127.0.0.1:`을 붙여 게시한다.
  - 출발지를 좁혀야 하면 `DOCKER-USER`(iptables) 또는 자기 테이블(nftables)에 규칙을 둔다(적용 3). 클라우드라면 보안 그룹이 호스트 앞에서 한 번 더 막는다(48).

### 3. 컨테이너 이름이 풀리지 않는다

- **현상**: `web` 컨테이너에서 `db`로 붙으려는데 이름을 찾지 못한다. 주소로는 된다.
- **보이는 형태**: `Name or service not known`, Java `UnknownHostException: db`, `getaddrinfo ENOTFOUND db`.
- **원인**: 둘 가운데 하나다.
  - 두 컨테이너가 default bridge에 있다. 거기서는 이름으로 서로를 찾지 못한다(적용 4).
  - 두 컨테이너가 **서로 다른** 사용자 네트워크에 있다. 내장 DNS는 같은 네트워크의 이름만 답한다. Compose 프로젝트가 다르면 네트워크도 다르다.
- **대처**
  - `docker network inspect`로 두 컨테이너가 같은 네트워크에 있는지 본다.
  - 사용자 네트워크를 만들어 둘 다 붙인다(`docker network connect`는 떠 있는 컨테이너에도 된다 — Docker 문서 bridge 드라이버).
  - 컨테이너 안에서 `cat /etc/resolv.conf`로 `127.0.0.11`인지 본다. 호스트의 설정이 복사돼 있으면 default bridge다.

### 4. 컨테이너가 밖으로 나가지 못하거나, 호스트를 지나던 다른 트래픽이 끊긴다

- **현상**: (가) 컨테이너에서 바깥 주소로의 연결이 시간 초과된다. (나) Docker를 깔고 나서 이 호스트를 라우터로 쓰던 다른 망(가상 머신, VPN)의 트래픽이 끊겼다.
- **보이는 형태**: (가) `curl`이 시간 초과(종료 코드 28)로 끝난다. 같은 브리지의 컨테이너끼리는 된다. (나) 호스트에서는 되는데 호스트를 **거쳐 가는** 것만 안 된다.
- **원인**
  - (가) 전달이 꺼졌거나(`net.ipv4.ip_forward=0`), 전달은 되는데 masquerade 규칙이 없다. 둘은 클라이언트에게 같은 시간 초과로 보인다(동작·원리의 "전달을 켜고, 출발지를 바꾼다" 실험). nftables 백엔드에서는 Docker가 전달을 스스로 켜지 않는다. 재부팅 뒤 아무도 켜지 않으면 데몬이 뜨지 못한다(Docker 문서 "Docker with nftables").
  - (나) Docker가 전달을 켜면서 filter 테이블 FORWARD 체인의 기본 정책을 `DROP`으로 바꿨다. 문서는 이것이 호스트가 라우터로 동작하는 것을 막는다고 적는다("Docker on a router").
- **대처**
  - (가) `sysctl net.ipv4.ip_forward`와 NAT 규칙의 카운터를 본다. 밖의 상대에서 패킷을 잡아 출발지가 컨테이너 주소 그대로인지 확인한다.
  - (나) 지나가야 하는 트래픽을 `DOCKER-USER`에서 허용한다(`iptables -I DOCKER-USER -i src_if -o dst_if -j ACCEPT` — Docker 문서 "Docker with iptables" "Allow forwarding between host interfaces"). 또는 데몬 설정 `ip-forward-no-drop`으로 정책을 바꾸지 않게 한다("Docker on a router").

### 5. 컨테이너를 다시 만든 뒤 옛 주소로 계속 붙으려 한다

- **현상**: `db` 컨테이너를 다시 만들었더니 `web`이 한동안, 또는 재시작할 때까지 DB에 붙지 못한다.
- **보이는 형태**: 풀에 있던 연결이 끊긴 뒤 새 연결도 계속 실패한다. `web`을 재시작하면 된다.
- **원인**: 다시 만든 컨테이너는 같은 이름에 **다른 주소**를 받는다. Compose 문서는 옛 주소가 더는 동작하지 않고, 열려 있던 연결은 닫히며, 이것을 알아채고 이름을 다시 찾아 재연결하는 것은 각 컨테이너의 책임이라고 적는다. 앱이나 런타임이 이름을 한 번 풀고 주소를 오래 쥐고 있으면 옛 주소로 계속 간다. 내장 DNS의 답도 TTL이 600초다.
- **대처**
  - 설정에 주소를 적지 않고 이름을 적는다.
  - 연결이 실패하면 이름을 다시 풀게 한다. JVM의 DNS 캐시 같은 런타임별 캐시는 28번에 있다.
  - 의존하는 쪽에 재연결 로직(풀의 유효성 검사, 재시도)을 둔다.

## 핵심 문장

- 컨테이너의 네트워크는 네임스페이스 하나에 든 스택 한 벌이다. 인터페이스 · 경로 표 · 포트 번호 · 루프백이 컨테이너마다 따로다.
- veth 쌍이 네임스페이스를 호스트의 브리지에 잇는다. 브리지는 컨테이너들의 스위치이고, 브리지의 주소가 컨테이너의 게이트웨이다.
- 나가는 길은 호스트의 전달과 masquerade다. 바깥은 컨테이너가 아니라 호스트의 주소를 본다.
- 들어오는 길은 호스트 포트를 컨테이너로 돌리는 DNAT다. 게시한 포트의 패킷은 FORWARD를 지나므로 호스트의 INPUT 규칙이 듣지 않는다.
- 같은 게시 포트라도 밖 · 호스트 자신 · 같은 브리지의 컨테이너는 서로 다른 길로 들어온다.
- 이름으로 서로를 찾는 것은 사용자가 만든 네트워크의 내장 DNS가 한다. default bridge에는 없다.

## 관련 주제·근거

- 선행
  - [os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md) — namespace의 뜻과 종류.
  - [06-switching-and-vlan](../06-switching-and-vlan/2-summary.md) — 스위치의 자가 학습, 리눅스 브리지.
  - [08-routing-and-longest-prefix-match](../08-routing-and-longest-prefix-match/2-summary.md) — 직접 보낼까 게이트웨이에게 줄까.
  - [11-nat-and-conntrack](../11-nat-and-conntrack/2-summary.md) — SNAT · DNAT · MASQUERADE, 변환표.
  - [28-dns-caching-and-ttl](../28-dns-caching-and-ttl/2-summary.md) — `ndots`와 검색 목록, 런타임의 DNS 캐시.
  - [48-firewalls-and-network-policy](../48-firewalls-and-network-policy/2-summary.md) — netfilter의 갈고리, INPUT과 FORWARD.
- 후속·연결
  - 58번(뒤 편) — 여러 호스트에 걸친 클러스터: 오버레이, 쿠버네티스의 Pod · Service · Ingress.
  - [49-what-happens-when-url](../49-what-happens-when-url/2-summary.md) — 종합 경로. [50-network-diagnostics](../50-network-diagnostics/2-summary.md) — `nsenter -n`, `tcpdump`.
  - [07-ip-addressing-cidr](../07-ip-addressing-cidr/2-summary.md) — Docker 대역과 사내 대역의 겹침. [reliability/50-sidecar-ambassador-and-service-mesh](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md) — 네트워크 네임스페이스를 나눠 쓰는 사이드카.
- 커널
  - network_namespaces(7) — 네임스페이스가 따로 갖는 것, 물리 장치와 veth의 수명 <https://man7.org/linux/man-pages/man7/network_namespaces.7.html>
  - veth(4) — 쌍으로 만든다, 한쪽에 보낸 것은 곧바로 반대쪽에서 받는다, `peer_ifindex` <https://man7.org/linux/man-pages/man4/veth.4.html>
  - ip-netns(8) — 이름 붙은 네임스페이스 <https://man7.org/linux/man-pages/man8/ip-netns.8.html> · bridge(8) — `hairpin` <https://man7.org/linux/man-pages/man8/bridge.8.html> · curl(1) "EXIT CODES" — 7, 28 <https://curl.se/docs/manpage.html>
  - iptables-extensions(8) — DNAT(PREROUTING · OUTPUT), MASQUERADE(POSTROUTING), addrtype `LOCAL` <https://man7.org/linux/man-pages/man8/iptables-extensions.8.html>
  - 커널 문서 ip-sysctl — `ip_forward` 기본 0 <https://docs.kernel.org/networking/ip-sysctl.html> · bridge — `br_netfilter` <https://docs.kernel.org/networking/bridge.html>
- Docker Engine 문서(docker/docs 저장소의 main, 2026-12-23에 받은 판)
  - Networking overview — default bridge, 주소 풀, "DNS services"(`127.0.0.11`), "Published ports" <https://docs.docker.com/engine/network/> · Bridge network driver — default bridge와 사용자 브리지의 차이, 게이트웨이 주소, 컨테이너 1000개 <https://docs.docker.com/engine/network/drivers/bridge/>
  - Port publishing and mapping — `-p`, "insecure by default", masquerade <https://docs.docker.com/engine/network/port-publishing/> · Packet filtering and firewalls — 전달과 FORWARD `DROP`, "Docker and ufw" <https://docs.docker.com/engine/network/packet-filtering-firewalls/>
  - Docker with iptables — `DOCKER-USER`, `--ctorigdstport` <https://docs.docker.com/engine/network/firewall-iptables/> · Docker with nftables — 29.0.0의 실험 기능, 전달을 켜지 않는다 <https://docs.docker.com/engine/network/firewall-nftables/>
  - Networking in Compose — `<프로젝트>_default`, 서비스 이름, 다시 만든 컨테이너의 주소 <https://docs.docker.com/compose/how-tos/networking/> · `docker container run` 레퍼런스 `--add-host` <https://docs.docker.com/reference/cli/docker/container/run/#add-host>
- moby 소스(태그 `docker-v29.10.2`)
  - `integration/network/bridge/iptablesdoc/` — 실제 데몬에서 떠 둔 규칙(`index.md` · `generated/usernet-portmap.md` · `usernet-portmap-noproxy.md`) <https://github.com/moby/moby/tree/docker-v29.10.2/integration/network/bridge/iptablesdoc>
  - `daemon/libnetwork/drivers/bridge/bridge_linux.go` — veth 이름, `EnableProxy`, hairpin, `br_netfilter` 주석 <https://github.com/moby/moby/blob/docker-v29.10.2/daemon/libnetwork/drivers/bridge/bridge_linux.go> · `port_mapping_linux.go` · `daemon/libnetwork/portmapper/proxy_linux.go` — `docker-proxy`를 띄우는 자리
  - `daemon/libnetwork/resolver.go` · `resolver_unix.go` · `sandbox_dns_unix.go` — 내장 DNS(`127.0.0.11`, `ndots:0`, `respTTL`, 컨테이너 네임스페이스 안의 NAT) <https://github.com/moby/moby/tree/docker-v29.10.2/daemon/libnetwork>
  - `daemon/libnetwork/internal/resolvconf/resolvconf.go` — `TransformForIntNS` · `TransformForLegacyNw` <https://github.com/moby/moby/blob/docker-v29.10.2/daemon/libnetwork/internal/resolvconf/resolvconf.go>
  - `docs/reference/dockerd.md` — `--userland-proxy`, `--bridge`, "Configure host gateway IP" <https://github.com/moby/moby/blob/docker-v29.10.2/docs/reference/dockerd.md>
- 실험 목록
  - 손으로 조립한 컨테이너 네트워크(네임스페이스 셋 · veth · 브리지 · nftables의 masquerade와 DNAT) — Linux 7.0.0, Ubuntu 24.04, iproute2 6.1.0, nftables 1.0.9, tcpdump 4.99.4, curl 8.9.1, Python 3.12.7. `unshare -Urnm`으로 연 사용자 네임스페이스 안에서 돌렸다(루트 권한 없이). 6회 같은 출력(2026-12-23). 글의 출력 블록 다섯은 그 한 실행의 출력을 절에 맞춰 나눈 것이다(끝의 규칙 목록은 싣지 않았다).
  - Docker 데몬은 띄우지 않았다. Docker의 규칙 · 내장 DNS · 사용자 공간 프록시는 문서와 소스의 인용이다.
