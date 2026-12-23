# network/58-cluster-networking-overlay-pod-service-ingress — 클러스터에서 패킷은 어디로 가나: Pod 주소 · 오버레이 · Service · Ingress — 정리 (힌트)

## 해결하는 문제

[56](../56-container-and-cluster-networking/2-summary.md)은 호스트 한 대 안에서 컨테이너를 네트워크에 붙였다. veth 쌍과 브리지로 잇고, 나갈 때는 masquerade, 들어올 때는 포트 게시(DNAT)를 썼다.\
이 주제는 그 뒤 편이다. 호스트가 **여러 대**가 되면 같은 방법이 어디서 막히는지, 쿠버네티스가 그것을 어떤 약속으로 푸는지를 다룬다. 읽는 자리는 56 바로 뒤, [49](../49-what-happens-when-url/2-summary.md) 앞이다.\
[48](../48-firewalls-and-network-policy/2-summary.md)의 NetworkPolicy, [28](../28-dns-caching-and-ttl/2-summary.md)의 쿠버네티스 조회 증폭, [reliability/14](../../reliability/14-graceful-shutdown/2-summary.md)와 [reliability/50](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md)은 이 글의 모델을 안다고 놓고 쓴다.\
여기서는 "패킷이 어디로 가나"에 필요한 만큼만 Pod과 Service를 정의한다. Pod을 누가 어느 노드에 띄우고 갈아 끼우는지(조정 루프, 스케줄러, 롤링 교체)는 reliability 영역의 오케스트레이션 주제가 맡는다.

호스트가 여럿이 되면 세 가지가 새로 막힌다.

- 다른 호스트의 컨테이너 주소는 내 호스트의 브리지에 없다. 56의 방법으로 닿으려면 상대 호스트의 **게시한 포트**를 알아야 하고, 포트를 호스트마다 나눠 써야 한다.
- 컨테이너는 죽고 다시 뜨면서 주소가 바뀌고, 같은 일을 하는 복제본이 여럿이다. 부르는 쪽이 그 목록을 따라갈 수 없다.
- 밖에서 들어오는 연결은 어느 호스트로 와야 하는지 알 수 없다. 컨테이너가 어느 호스트에 떠 있는지는 그때그때 다르다.

쉬운 예: 지점이 여럿인 회사가 있다. 56의 방식은 지점마다 대표 번호를 두고 "3번 지점 대표 번호의 8080번"으로 거는 것이다.\
직원이 지점을 옮기면 번호가 바뀐다. 그래서 회사는 세 가지를 한다.\
직원마다 **전사에서 하나뿐인 내선 번호**를 주고 지점 사이를 전용선으로 잇는다. "고객 상담"처럼 **부서의 대표 내선**을 만들어 그때 자리에 있는 사람에게 돌린다. 회사 밖에서 오는 전화는 **안내 데스크**가 용건을 듣고 부서로 넘긴다.

똑같은 구조다.\
직원이 Pod, 전사 내선 번호가 Pod 주소, 전용선이 오버레이(또는 경로), 부서의 대표 내선이 Service의 가상 주소, 안내 데스크가 Ingress(또는 Gateway)다.

실무 예:
- Service를 만들었는데 클러스터 안에서 그 이름으로 붙으면 바로 거절된다(장애 1).
- 같은 노드의 Pod끼리는 되는데 다른 노드의 Pod으로 가는 연결만 시간 초과된다(장애 2).
- 앱 로그에 찍힌 클라이언트 주소가 전부 노드의 주소다(장애 4).

## 동작·원리

쿠버네티스 문서(v1.38, 2026-12-23에 받은 판)는 네트워크에서 풀 문제를 넷으로 나눈다. 한 Pod 안의 컨테이너끼리, Pod과 Pod, Pod과 Service, 클러스터 밖과 Service다(Cluster Networking).\
아래 절은 이 차례를 따른다. 각 절의 부품은 56에서 본 것(네임스페이스, veth, 브리지, 경로, DNAT, masquerade)이고, 새로운 것은 그것을 **여러 노드에 같은 모양으로 깔아 두는 약속**이다.

```text
  클러스터 밖의 클라이언트
        |
        v  (7절) Ingress · Gateway — HTTP 의 호스트 이름과 경로를 보고 Service 를 고른다
        v  (6절) NodePort · LoadBalancer — 노드의 포트나 바깥 로드 밸런서로 들어온다
  +------------------- 노드 n1 -------------------+      +---------- 노드 n2 ----------+
  |  (4절) Service 의 가상 주소 -> DNAT -> Pod 주소  |      |  같은 규칙이 여기에도 있다     |
  |  (2절) 브리지 -- veth -- Pod a , Pod b          |      |  브리지 -- veth -- Pod c     |
  +-----------------------+-----------------------+      +-------------+--------------+
                          |      (3절) 경로 또는 오버레이         |
                          +------------ 노드들을 잇는 바깥 망 ----+
```

### 1. 네트워크 모델 — Pod마다 주소 하나, NAT 없이 서로 닿는다

  - *Pod*: 네트워크 네임스페이스 하나를 나눠 쓰는 컨테이너 묶음이다. 같은 Pod의 컨테이너들은 주소와 포트 공간을 함께 쓰고 `localhost`로 서로를 부른다(쿠버네티스 문서 Pods "Pod networking").
  - *노드*: Pod을 돌리는 기계(호스트) 한 대다. 56의 "호스트"가 클러스터에서는 노드다.
- 쿠버네티스 문서가 적는 모델은 다음과 같다("The Kubernetes network model").
  - Pod마다 클러스터 전체에서 하나뿐인 주소를 받는다.
  - 모든 Pod은 같은 노드에 있든 다른 노드에 있든 다른 모든 Pod과 통신할 수 있다. 프록시나 주소 변환(NAT) 없이 **직접** 한다.
  - 노드의 에이전트(시스템 데몬, kubelet)는 그 노드의 모든 Pod과 통신할 수 있다.
  - 예외도 적혀 있다. 일부러 망을 나눈 경우는 빼고 하는 말이다. 1.38에 알파로 들어온 `podNetwork: Isolated`를 켠 Pod은 Pod 망에 붙지 않고 주소도 없다.
- 문서는 이 모델의 까닭도 적는다. 옛 컨테이너 시스템에서는 다른 호스트의 컨테이너에 닿으려고 컨테이너 사이의 링크를 직접 만들거나 컨테이너 포트를 호스트 포트에 매핑해야 하는 일이 잦았다. 쿠버네티스에서는 그럴 필요가 없고, Pod을 포트 할당 · 이름 · 서비스 찾기 · 부하 분산의 관점에서 가상 머신이나 물리 호스트처럼 다룰 수 있다.
- 56과 견주면 이렇다.

| 견줄 것 | 56 (호스트 한 대의 Docker 브리지) | 이 글 (쿠버네티스의 Pod 망) |
|---|---|---|
| 컨테이너 주소가 통하는 범위 | 그 호스트 안 | 클러스터 전체 |
| 다른 호스트의 컨테이너에 닿기 | 상대 호스트의 게시한 포트로 | Pod 주소와 Pod의 포트로 바로 |
| 상대가 보는 출발지 | 호스트의 주소(masquerade) | 보낸 Pod의 주소 |

- 주소 대역은 셋이고 서로 겹치지 않아야 한다. Pod 주소는 네트워크 플러그인이, Service 주소는 kube-apiserver가, 노드 주소는 kubelet이나 cloud-controller-manager가 할당하도록 설정된다(Cluster Networking "Kubernetes IP address ranges").
- 쿠버네티스가 직접 구현하는 것은 이 모델의 일부뿐이다. Pod의 네임스페이스를 차리는 일은 컨테이너 런타임이, Pod 망은 네트워크 플러그인이 한다. 쿠버네티스는 API만 정한다(같은 문서).

### 2. 노드 안 — 56의 조립을 플러그인이 대신한다

노드 한 대 안의 모습은 56 그대로다. Pod의 네임스페이스에 veth 한쪽 끝이 들어가고, 주소와 기본 경로를 받는다.\
달라지는 것은 **누가** 조립하느냐다.

  - *CNI(Container Network Interface)*: 컨테이너 런타임이 네트워크 플러그인을 부르는 약속이다. 명세는 런타임과 플러그인 사이의 인터페이스를 정한다(CNI 명세 1.1.0 "Overview").
- 플러그인은 런타임이 실행하는 **실행 파일**이다. 런타임은 매개변수를 환경 변수로 넘기고 설정을 표준 입력으로 준다. 플러그인은 결과를 표준 출력에 JSON으로 돌려준다(CNI 명세 "Section 2: Execution Protocol").
  - `CNI_COMMAND` — 할 일. `ADD`는 컨테이너를 망에 붙이고 `DEL`은 뗀다.
  - `CNI_NETNS` — 컨테이너의 네트워크 네임스페이스 경로(예: `/run/netns/[nsname]`).
  - `CNI_IFNAME` — 컨테이너 안에 만들 인터페이스의 이름.
- 런타임은 플러그인을 런타임의 네트워크 영역에서 실행한다. 대부분은 루트 네트워크 네임스페이스다(같은 절). 56의 실험에서 호스트 쪽에서 `ip link add … netns c1`을 친 것과 같은 자리다.
- 쿠버네티스는 CNI 명세 v0.4.0 이상과 호환되는 플러그인을 요구하고 v1.0.0 호환을 권한다. 플러그인을 싣는 일은 컨테이너 런타임의 몫이고, 1.24부터 kubelet은 CNI를 관리하지 않는다(쿠버네티스 문서 Network Plugins).
- 플러그인마다 노드 안의 조립은 다르다(브리지를 쓰지 않는 것도 있다). 이 글의 실험은 56을 잇기 쉬운 **노드마다 브리지 하나**의 꼴로 한다.

### 3. 노드 사이의 길 — 경로를 적거나, 감싼다

"NAT 없이 직접"이 되려면 노드 n1이 **n2에 있는 Pod의 주소**로 가는 길을 알아야 한다.\
노드마다 Pod 대역을 하나씩 나눠 주면(예: n1은 192.0.2.0/25, n2는 192.0.2.128/25) 문제는 "저 대역은 어느 노드 뒤에 있나"로 줄어든다. 길은 크게 둘이다.

```text
  (가) 경로만 — 감싸지 않는다
  n1 의 경로 표: 192.0.2.128/25 via <n2 의 바깥 주소>
  바깥 망을 지나는 패킷:  [IP  192.0.2.2 -> 192.0.2.130][본문]         <- Pod 주소가 그대로 보인다

  (나) 오버레이 — 감싼다
  n1 의 경로 표: 192.0.2.128/25 via <터널 장치>
  바깥 망을 지나는 패킷:  [IP  n1 -> n2][UDP][VXLAN][안쪽 이더넷][IP  192.0.2.2 -> 192.0.2.130][본문]
                          바깥 망이 보는 것은 노드의 주소뿐이다
```

  - *오버레이 네트워크*: Pod의 패킷을 노드 사이의 다른 패킷 **안에 넣어** 나르는 망이다. 바깥 망(언더레이)은 노드의 주소만 알면 된다. 캡슐화의 뜻은 [02](../02-encapsulation/2-summary.md)에 있다.
- **(가) 경로만 쓰는 길** — 노드의 경로 표에 "상대 노드의 Pod 대역은 상대 노드를 거쳐"를 적는다.
  - 조건이 있다. 다음 홉이 상대 노드이려면 두 노드가 같은 2계층 망에 있어야 한다. flannel의 `host-gw` 백엔드 문서는 호스트 사이의 직접적인 2계층 연결을 요구하고, 보통 클라우드 환경에서는 쓸 수 없다고 적는다(flannel Backends).
  - 노드 사이에 라우터가 있으면 그 라우터도 Pod 대역을 알아야 한다. 라우팅 프로토콜로 알리는 방법은 [13](../13-routing-protocols-ospf-bgp/2-summary.md)의 범위다.
- **(나) 오버레이** — Pod의 패킷을 노드 주소끼리의 패킷으로 감싼다. 바깥 망은 Pod 대역을 몰라도 된다.
  - *VXLAN*: 이더넷 프레임 전체를 UDP 안에 넣는 터널 규격이다(RFC 7348). 망을 가르는 식별자(VNI)가 24비트라 약 1600만 개의 구획을 둘 수 있다(RFC 7348 §4).
  - *VTEP*: 감싸고 푸는 터널의 끝점이다. 여기서는 노드마다 하나씩 있는 VXLAN 장치다.
  - 리눅스의 VXLAN 장치는 1대 N 망이다. 상대 끝점의 주소를 학습으로 알거나 **미리 넣어 둔 전달 항목**으로 안다(커널 문서 vxlan). flannel의 `vxlan` 백엔드는 커널의 VXLAN으로 감싸고, 장치의 MAC 학습은 기본으로 끈다(`Learning` 기본 `false`).
  - 포트가 둘이다. IANA가 정한 목적지 포트는 4789인데, 리눅스 구현은 그 결정보다 먼저 나와서 따로 고른 값을 기본으로 쓴다(커널 문서 vxlan). flannel 문서는 리눅스의 기본을 8472로 적는다. 노드 사이의 방화벽은 **실제로 쓰는 포트**를 열어야 한다(장애 2).
  - 감싼 만큼 패킷이 커진다. 안쪽 MTU를 줄여야 하는 까닭과 50바이트의 계산은 02와 [10](../10-fragmentation-mtu-pmtud/2-summary.md)에 있다. RFC 7348 §4.3은 VTEP이 VXLAN 패킷을 조각내면 안 된다고 정한다.
  - flannel 문서는 `vxlan` · `host-gw` 백엔드가 노드 사이의 트래픽을 **인증하지도 암호화하지도 않는다**고 적는다. 노드의 백엔드 포트로 패킷을 보낼 수 있는 호스트는 오버레이 안으로 패킷을 넣을 수 있으므로, 그 포트는 노드끼리만 닿게 막으라고 한다("Security considerations").
- 맞바꿈은 이렇다. 경로만 쓰는 길은 덧붙는 헤더가 없고 바깥 망에서 Pod 주소가 그대로 보이지만, 노드들이 같은 2계층 망에 있거나 사이의 라우터가 Pod 대역을 알아야 한다. 오버레이는 바깥 망을 가리지 않지만 MTU가 줄고 감싸고 푸는 일이 든다. flannel은 같은 서브넷의 호스트끼리는 직접 경로를 쓰고 다른 서브넷으로만 VXLAN을 쓰는 옵션(`DirectRouting`)도 둔다.

### 실험: 노드 둘 사이의 길 둘 — 경로와 VXLAN

56의 조립을 노드 둘로 늘렸다. 사용자 네임스페이스 하나가 노드들을 잇는 바깥 망(스위치 하나) 노릇을 하고, 그 안에 네트워크 네임스페이스 여섯을 만들었다.\
`n1` · `n2`가 노드(바깥 주소 198.51.100.1 · 198.51.100.2), `a` · `b`가 n1의 Pod(192.0.2.2 · 192.0.2.3), `c`가 n2의 Pod(192.0.2.130), `ext`가 클러스터 밖의 클라이언트(198.51.100.9)다.\
노드마다 브리지 `cni0`을 두고 Pod을 veth로 물렸다. 주소는 문서용 예시 대역이다.

```bash
# (가) 경로만: 노드의 경로 표에 상대 노드의 Pod 대역을 적는다
ip netns exec n1 ip route add 192.0.2.128/25 via 198.51.100.2
ip netns exec n2 ip route add 192.0.2.0/25   via 198.51.100.1

# (나) VXLAN: n1 쪽. 학습을 끄고 상대 끝점을 손으로 넣는다
ip link add vx0 type vxlan id 1 dstport 4789 local 198.51.100.1 dev eth0 nolearning
ip route add 192.0.2.128/25 via 192.0.2.128 dev vx0 onlink        # 상대 대역은 터널 장치로
ip neigh add 192.0.2.128 lladdr 02:00:00:00:00:02 dev vx0         # 상대 터널 장치의 MAC
bridge fdb add 02:00:00:00:00:02 dev vx0 dst 198.51.100.2         # 그 MAC 은 n2 의 바깥 주소 뒤에 있다
```

(나)의 네 줄은 `n1`의 네임스페이스 안에서 친 것이고, 주소를 주고 장치를 올리는 줄은 줄였다.

(실험, Linux 7.0.0 · iproute2 6.1.0 · tcpdump 4.99.4 · Ubuntu 24.04의 사용자 네임스페이스 안, 2026-12-23 — 3번 돌려 같은 출력. 아래 실험들도 같은 스크립트의 한 실행이다)

```text
--- 1. 노드 사이에 Pod 대역으로 가는 길이 없다 ---
[n1 경로 표]
  192.0.2.0/25 dev cni0 proto kernel scope link src 192.0.2.1 
  198.51.100.0/24 dev eth0 proto kernel scope link src 198.51.100.1 
a -> b (같은 노드)   1 개 응답
a -> c (다른 노드)   From 192.0.2.1 icmp_seq=1 Destination Net Unreachable

--- 2. 길 하나 — 노드의 경로 표에 상대 노드의 Pod 대역을 적는다(캡슐화 없음) ---
a -> c ping          1 개 응답
[바깥 망에서 잡은 패킷]
  IP 192.0.2.2 > 192.0.2.130: ICMP echo request
  IP 192.0.2.130 > 192.0.2.2: ICMP echo reply

--- 3. 길 둘 — VXLAN 으로 감싼다(오버레이) ---
[n1 경로 표]
  192.0.2.0/25 dev cni0 proto kernel scope link src 192.0.2.1 
  192.0.2.128/25 via 192.0.2.128 dev vx0 onlink 
  198.51.100.0/24 dev eth0 proto kernel scope link src 198.51.100.1 
[n1 의 vx0]  mtu 1450 · vxlan id 1 · dstport 4789   (eth0 은 mtu 1500)
[n1 의 전달 표]  02:00:00:00:00:02 dst 198.51.100.2
a -> c ping          1 개 응답
[바깥 망에서 잡은 패킷]
  IP 198.51.100.1.(포트) > 198.51.100.2.4789: VXLAN, flags [I] (0x08), vni 1
      안쪽: IP 192.0.2.2 > 192.0.2.130: ICMP echo request
  IP 198.51.100.2.(포트) > 198.51.100.1.4789: VXLAN, flags [I] (0x08), vni 1
      안쪽: IP 192.0.2.130 > 192.0.2.2: ICMP echo reply
a -> c:8080 (HTTP)   c 가 본 출발지 = 192.0.2.2
```

- 1번: 노드의 경로 표에 자기 Pod 대역과 바깥 망뿐이다. 같은 노드의 `b`로는 되고, 다른 노드의 `c`로 가는 ping은 `a`의 게이트웨이(192.0.2.1)가 "Destination Net Unreachable"로 돌려보낸다.
- 2번: 경로 한 줄씩을 적자 닿는다. 바깥 망에서 잡은 패킷의 주소가 **Pod 주소 그대로**다.
- 3번: 같은 ping이 바깥 망에서는 노드 주소끼리의 UDP 4789 패킷이다. Pod 주소는 그 안쪽에 있다. `vx0`의 MTU는 1450으로 잡혔다(`eth0`의 1500보다 50 작다).
- 마지막 줄: `c`의 서버가 본 출발지는 `a`의 주소 192.0.2.2다. 노드를 둘 건넜는데도 주소가 바뀌지 않았다. 1절의 "NAT 없이 직접"이 이것이다. (`ip`가 낸 안내 줄 `info: Using default fan map value (33)` 셋은 옮기지 않았다.)

### 4. Service — 바뀌는 Pod 묶음 앞의 고정된 가상 주소

Pod 주소는 서로 닿지만 오래가지 않는다. Pod이 다시 뜨면 주소가 바뀌고 복제본은 여럿이다.

  - *Service*: Pod 묶음 하나에 오래가는 주소(또는 이름) 하나를 주는 API 객체다. 묶음을 이루는 Pod은 시간이 지나며 바뀔 수 있다(쿠버네티스 문서 "The Kubernetes network model").
  - *ClusterIP*: Service가 받는 클러스터 안쪽의 가상 주소다. 따로 적지 않으면 Service의 종류는 `ClusterIP`다(Service "Service type").
  - *EndpointSlice*: 지금 그 Service 뒤에 있는 끝점(보통 Pod의 주소와 포트)의 목록을 담는 객체다. 컨트롤러가 Service의 셀렉터에 맞는 Pod을 계속 찾아 이 목록을 고친다(Service "Defining a Service").
- Service는 `port`로 받은 것을 끝점의 `targetPort`로 넘긴다. 적지 않으면 둘은 같은 값이다(같은 절).
- 가상 주소를 실제 Pod으로 바꾸는 것은 노드마다 도는 서비스 프록시다. 기본 구현이 kube-proxy다(쿠버네티스 문서 Virtual IPs and Service Proxies).
  - kube-proxy는 Service와 EndpointSlice가 더해지고 빠지는 것을 지켜본다.
  - Service마다 그 노드가 ClusterIP와 포트로 가는 트래픽을 **잡아서** 끝점 가운데 하나로 돌리게 설정한다.
  - 리눅스 노드의 모드는 셋이다. `iptables`가 1.38의 기본이고, 문서는 앞으로 기본이 `nftables`로 바뀔 것이라고 적는다. `nftables` 모드는 커널 5.13 이상이 필요하다. `ipvs` 모드는 1.35에서 사용 중단(deprecated)됐고 1.40부터 기본으로 꺼지며 1.43에서 없어진다(같은 문서 "Proxy modes"). 두 백엔드의 조회 비용 차이는 48의 kube-proxy 사례에 있다.
- `iptables` 모드의 흐름은 문서가 이렇게 적는다. 가상 주소에서 Service별 규칙으로, 거기서 끝점별 규칙으로 가고, 끝점별 규칙이 **목적지 NAT**로 패킷을 끝점에 보낸다. 끝점은 세션 고정이 없으면 무작위로 고른다. 이때 클라이언트의 주소는 바꾸지 않는다("iptables proxy mode").
  - 소스에서는 Service 사슬(`KUBE-SVC-…`)의 규칙마다 `-m statistic --mode random --probability …`를 붙이고 마지막 규칙은 조건 없이 맞게 한다. 끝점 사슬(`KUBE-SEP-…`)의 끝이 `-j DNAT --to-destination <끝점>`이다(kubernetes v1.38.0 `pkg/proxy/iptables/proxier.go`).
- 여기서 세 가지가 따라온다.
  - **가상 주소는 어느 인터페이스에도 없다.** 규칙이 잡아채는 목적지일 뿐이다. 규칙이 없는 곳(클러스터 밖, 프록시가 죽은 노드)에서는 그 주소로 가는 길이 없다.
  - **고르는 단위는 연결이다.** DNAT 규칙이 든 `nat` 표는 새 연결을 만드는 패킷에서만 본다(iptables(8) "nat"). 그 뒤 패킷은 conntrack의 변환표가 바꾼다([11](../11-nat-and-conntrack/2-summary.md)). 한 연결로 보낸 요청은 모두 같은 Pod으로 간다(장애 5).
  - **끝점이 하나도 없으면 거절한다.** `iptables` 모드는 그런 Service의 주소로 오는 패킷에 `REJECT` 규칙을 건다(같은 소스의 "has no endpoints"). 클라이언트는 시간 초과가 아니라 연결 거부를 본다(장애 1). drop과 reject의 증상 차이는 48에 있다.
- 문서는 DNS에 Pod 주소 여럿을 넣고 돌려쓰는 대신 프록시를 쓰는 까닭을 셋 든다. DNS 구현들이 TTL을 지키지 않아 온 역사가 길다. 어떤 앱은 이름을 한 번만 풀고 끝없이 쥔다. TTL을 낮거나 0으로 두면 DNS의 부하가 커질 수 있다(Virtual IPs and Service Proxies). 28번과 56의 장애 5가 겪은 그 문제다.
- 같은 클라이언트의 연결을 같은 Pod으로 보내려면 `.spec.sessionAffinity`를 `ClientIP`로 둔다. 기본은 `None`이고 고정이 유지되는 시간의 기본값은 10800초다("Session affinity").

### 실험: 가상 주소를 끝점 둘로 나눈다

어느 인터페이스에도 주지 않은 주소 203.0.113.10의 80번을 `b`와 `c`의 8080으로 나누는 규칙을 두 노드에 똑같이 넣었다. kube-proxy가 하는 일을 nftables 규칙 몇 줄로 흉내 낸 것이다.

```text
chain services { ip daddr 203.0.113.10 tcp dport 80 counter goto svc-web }
chain svc-web  { numgen random mod 2 vmap { 0 : goto ep-b, 1 : goto ep-c } }
chain ep-b     { meta l4proto tcp counter dnat to 192.0.2.3:8080 }
chain ep-c     { meta l4proto tcp counter dnat to 192.0.2.130:8080 }
```

`services` 사슬은 prerouting과 output 갈고리에서 부른다. kube-proxy의 `nftables` 모드도 끝점을 `numgen random mod <끝점 수>`로 고른다(v1.38.0 `pkg/proxy/nftables/proxier.go`).

(실험, 위와 같은 실행 · nftables 1.0.9 · Python 3.12의 `http.server`와 `http.client`, 2026-12-23 — 나뉜 수는 실행마다 달랐다)

```text
--- 4. Service — 어느 인터페이스에도 없는 주소 203.0.113.10:80 을 b 와 c 로 나눈다 ---
203.0.113.10 을 가진 인터페이스 수(모든 네임스페이스): 0
a -> 203.0.113.10 ping     From 192.0.2.1 icmp_seq=1 Destination Net Unreachable
a -> 203.0.113.10:80       b 가 본 출발지 = 192.0.2.2
a: 새 연결 40번            b=18 c=22
a: 연결 하나로 요청 40번   b=40
[n1 의 끝점 규칙 카운터]   ep-b: 20 패킷 · ep-c: 22 패킷
```

- 그 주소를 가진 인터페이스는 없다. 규칙이 TCP 80만 잡으므로 ping은 길이 없다는 답을 받는다. 그런데 TCP 80으로는 붙는다.
- 서버가 본 출발지는 `a`의 주소 그대로다. 규칙이 바꾼 것은 목적지뿐이다.
- 새 연결 40번은 18과 22로 나뉘었다. 세 번의 실행에서 `b`가 받은 수는 15 · 18 · 22였다. 무작위라 고르게 반반이 되지는 않는다.
- **연결 하나로 보낸 요청 40번은 한 서버가 다 받았다**(세 실행에서 `b` · `c` · `b`). 끝점 규칙의 카운터는 보낸 요청 수(1 + 40 + 40 = 81)가 아니라 연결 수(1 + 40 + 1 = 42)만큼만 올랐다. 규칙은 연결마다 한 번만 평가됐다.

### 5. 이름 — Service의 DNS

Service의 가상 주소도 외울 것은 아니다. 클러스터의 DNS가 Service마다 이름을 준다.

- 보통의 Service는 `<서비스>.<네임스페이스>.svc.<클러스터 도메인>` 꼴의 A · AAAA 레코드를 받고, 이것은 **ClusterIP**로 풀린다(쿠버네티스 문서 DNS for Services and Pods "A/AAAA records").
  - *헤드리스(headless) Service*: `.spec.clusterIP`를 `None`으로 둔 Service다. 가상 주소를 받지 않고 kube-proxy도 다루지 않는다. 같은 꼴의 이름이 그 Service가 고른 **Pod들의 주소 집합**으로 풀린다(Service "Headless Services"). 고르는 일은 클라이언트의 몫이 된다.
- kubelet은 Pod의 `/etc/resolv.conf`에 클러스터의 DNS 서버와 검색 목록을 넣는다. 문서의 예는 `search <namespace>.svc.cluster.local svc.cluster.local cluster.local`과 `options ndots:5`다.
  - 그래서 같은 네임스페이스에서는 `data`만으로, 다른 네임스페이스의 것은 `data.prod`로 부른다. 문서의 예에서 `test` 네임스페이스의 Pod이 `prod`의 Service를 `data`로 찾으면 결과가 없다("Namespaces of Services").
  - `ndots:5`와 검색 목록이 바깥 이름의 질의를 불리는 문제는 28번에 있다.
- 이름이 가리키는 것이 Pod이 아니라 **바뀌지 않는 가상 주소**라는 점이 56의 컨테이너 DNS와 다르다. Pod이 갈려도 이름의 답은 그대로이고, 바뀌는 것은 노드의 규칙이다.

### 6. 밖에서 들어오기 — NodePort · LoadBalancer와 클라이언트의 주소

ClusterIP는 클러스터 안에서만 닿는다. 밖에서 들어오는 길은 Service의 종류로 연다. 종류는 앞의 것 위에 뒤의 것을 쌓는 꼴이다. 예외로 LoadBalancer는 노드 포트 할당을 끌 수 있다(Service "Service type").

- **NodePort** — 컨트롤 플레인이 포트 하나를 할당하고(기본 범위 30000-32767), **모든 노드**가 그 포트로 온 것을 Service로 넘긴다. Pod이 없는 노드로 와도 된다.
- **LoadBalancer** — 바깥 로드 밸런서로 Service를 연다. 쿠버네티스는 로드 밸런서를 직접 주지 않는다. 클라우드 제공자와 엮거나 따로 마련해야 한다.
- 56의 포트 게시와 같은 DNAT이지만 하나가 다르다. 받은 노드에 끝점이 없으면 패킷이 **다른 노드로** 넘어간다. 여기서 클라이언트의 주소가 문제가 된다. 정책은 `.spec.externalTrafficPolicy`로 고른다(쿠버네티스 문서 Using Source IP, Virtual IPs "External traffic policy").

| 값 | 받는 노드가 하는 일 | Pod이 보는 출발지 | 끝점이 없는 노드로 오면 |
|---|---|---|---|
| `Cluster`(기본) | 준비된 모든 끝점 가운데 고르고 출발지를 노드의 주소로 바꾼다 | 노드의 주소 | 다른 노드의 Pod으로 넘긴다 |
| `Local` | 그 노드에 있는 끝점으로만 보내고 출발지를 그대로 둔다 | 클라이언트의 주소 | 버린다 |

- `Cluster`에서 출발지를 바꾸는 까닭은 돌아오는 길이다. 소스의 주석이 "노드를 건널 수 있으므로 masquerade한다"고 적는다(`iptables/proxier.go`의 "If we are using non-local endpoints we need to masquerade, in case we cross nodes"). 바꾸지 않으면 Pod의 답이 받은 노드를 거치지 않고 가서 conntrack이 주소를 되돌릴 수 없다(아래 실험의 (가)).
- `Local`이면 로드 밸런서의 헬스 체크가 노드를 가른다. kube-proxy의 헬스 체크 응답은 그 노드에 끝점이 있을 때만 200이다(Virtual IPs "External traffic policy"). 트래픽은 Pod이 있는 노드로만 오고, Pod이 노드마다 고르게 있지 않으면 분산도 고르지 않다.
- 클라우드의 로드 밸런서가 연결을 끊고 새로 여는 프록시면 정책과 상관없이 노드가 보는 출발지는 로드 밸런서의 주소다. 문서는 그런 종류가 진짜 주소를 전하려면 로드 밸런서와 백엔드 사이에 약속된 프로토콜이 있어야 한다고 적는다(Using Source IP "Cross-platform support"). `X-Forwarded-For`는 [46](../46-load-balancers-and-proxies/2-summary.md)에 있다.

### 실험: 노드의 포트로 들어온 연결과 출발지

노드의 30080을 `c`(n2에 있다)의 8080으로 넘기는 규칙을 세 가지로 바꿔 가며 `ext`에서 불렀다.

(실험, 위와 같은 실행, 2026-12-23)

```text
--- 6. 밖에서 들어오기 — 노드의 30080 포트를 c(n2 에 있다)로 ---
(가) DNAT 만:
ext -> n1:30080            실패 (curl exit 28)
   ext 에 출발지 192.0.2.x 로 도착한 패킷 수: 3
(나) 노드가 출발지도 바꾼다(모든 노드가 받아 넘긴다):
ext -> n1:30080            c 가 본 출발지 = 192.0.2.0
ext -> n2:30080            c 가 본 출발지 = 192.0.2.129
(다) 끝점이 있는 노드만 받고 출발지를 바꾸지 않는다:
ext -> n1:30080            실패 (curl exit 28)
ext -> n2:30080            c 가 본 출발지 = 198.51.100.9
```

- (가): n1이 목적지만 바꿔 n2의 `c`로 넘겼다. `c`의 답은 n2에서 곧바로 `ext`로 나갔다. `ext`에는 자기가 부른 적 없는 주소(192.0.2.x)에서 온 패킷이 3개 도착했고 연결은 시간 초과됐다(curl의 종료 코드 28).
- (나): 받은 노드가 출발지도 자기 주소로 바꾸자 어느 노드로 와도 된다. 대신 `c`가 본 출발지는 클라이언트가 아니라 **노드의 주소**다(n1을 거치면 n1 터널 장치의 주소 192.0.2.0, n2로 오면 n2 브리지의 주소 192.0.2.129). `Cluster` 정책의 모습이다.
- (다): 끝점이 있는 n2만 받고 n1은 버리게 하자 `c`가 **클라이언트의 주소** 198.51.100.9를 본다. n1로 온 연결은 시간 초과된다. `Local` 정책의 모습이다.

### 7. Ingress와 Gateway — HTTP를 보고 가르는 들머리

NodePort와 LoadBalancer는 4계층에서 Service 하나를 연다. 호스트 이름과 경로를 보고 여러 Service로 가르려면 7계층의 들머리가 필요하다.

  - *Ingress*: 클러스터 밖에서 안의 Service로 가는 HTTP · HTTPS 경로를 적는 API 객체다. 규칙은 호스트(선택)와 경로 목록이고, 경로마다 백엔드 Service와 포트를 적는다(쿠버네티스 문서 Ingress "Ingress rules").
  - *Ingress 컨트롤러*: Ingress 객체를 읽어 실제로 트래픽을 처리하게 만드는 구성 요소다. 보통 로드 밸런서로 구현한다(Ingress "What is Ingress?").
- **객체만 만들어서는 아무 일도 일어나지 않는다.** 문서는 Ingress를 채우려면 컨트롤러가 있어야 하고, Ingress 리소스만 만드는 것은 효과가 없다고 적는다("Prerequisites"). NetworkPolicy가 플러그인 없이는 효과가 없는 것(48)과 같은 꼴이다. API와 그것을 실행하는 것이 따로다.
- 경로마다 `pathType`을 적어야 한다. `Exact`는 경로 전체가 같아야 하고, `Prefix`는 `/`로 나눈 조각 단위의 접두사가 맞아야 하며, `ImplementationSpecific`은 구현에 맡긴다("Path types"). 컨트롤러마다 동작이 조금씩 다르다고 문서가 적는다.
- Ingress는 HTTP · HTTPS 말고 다른 포트나 프로토콜을 열지 않는다. 그런 것은 NodePort나 LoadBalancer로 연다("What is Ingress?").
- 지금의 권장은 **Gateway API**다. 쿠버네티스 문서는 Ingress 대신 Gateway를 쓰라고 권하고, Ingress API는 동결됐다고 적는다. 없애지는 않지만 더 바꾸지도 않는다는 뜻이다(Ingress 문서 머리의 알림).
  - Gateway API는 클러스터에 따로 더하는 애드온이고 종류를 나눈다. `GatewayClass`(어느 컨트롤러가 구현하나), `Gateway`(트래픽을 받는 설비 하나), `HTTPRoute`(Gateway의 리스너에서 백엔드로 가는 HTTP 규칙) 등이다(쿠버네티스 문서 Gateway API "Resource model"). 헤더로 고르기나 가중치처럼 Ingress에서는 주석(annotation)으로만 되던 것을 API가 직접 표현한다.
  - Gateway를 리버스 프록시로 구현한 경우의 흐름을 문서가 적는다. 클라이언트가 이름을 풀어 Gateway의 주소를 얻는다. 프록시가 요청을 받아 `Host` 헤더로 설정을 고르고, 필요하면 헤더와 경로로 더 고른 뒤 백엔드로 넘긴다("Request flow").
- 컨트롤러 가운데 널리 쓰이던 Ingress NGINX(`kubernetes/ingress-nginx`)는 물러났다. 쿠버네티스 블로그(2025-11-11)가 2026년 3월에 유지 보수를 멈춘다고 알렸고, 그 뒤로는 릴리스도 버그 수정도 보안 수정도 없다. 이미 깔린 것은 계속 돌아간다. 저장소는 오늘 읽기 전용(archived)이다.
- 프록시가 연결을 새로 열어 Pod에 붙으므로 Pod이 보는 출발지는 프록시의 주소다. 클라이언트의 주소는 헤더로 전한다(46의 `X-Forwarded-For`와 신뢰 경계).

## 쓰이는 자료구조·알고리즘

- **최장 접두사 매칭** — 노드의 경로 표에서 "내 Pod 대역은 브리지로, 상대 노드의 대역은 상대 노드나 터널 장치로"를 고른다([08](../08-routing-and-longest-prefix-match/2-summary.md), [data-structure/20-radix-trie](../../data-structure/20-radix-trie/2-summary.md)).
- **터널 장치의 전달 표** — "안쪽 MAC → 바깥 노드 주소"의 표다. 학습으로 채우거나 미리 넣는다. 브리지의 MAC 표([06](../06-switching-and-vlan/2-summary.md))와 같은 해시 표다([data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)).
- **가상 주소 → 끝점의 두 단 조회와 무작위 고르기** — Service의 주소와 포트로 Service 사슬을 찾고, 거기서 끝점 하나를 무작위로 고른다. `iptables` 모드는 규칙을 차례로 보고 `nftables` 모드는 판정 사상으로 한 번에 찾는다(48). 분산 알고리즘 일반은 46에 있다.
- **conntrack 변환표** — 연결의 첫 패킷에서 정한 DNAT · masquerade를 그 뒤 패킷과 응답에 적용한다(11). Service가 "연결 단위"로 나뉘는 까닭이다.
- **경로 조각 단위의 접두사 매칭** — Ingress의 `Prefix`는 글자가 아니라 `/`로 나눈 조각으로 맞춘다. 접두사로 찾는 구조는 [data-structure/20-radix-trie](../../data-structure/20-radix-trie/2-summary.md) 참고.

## 적용 — 풀어나가는 법

### 1. 어디서 멈췄는지 층으로 좁힌다

Service에 붙지 못할 때 쿠버네티스 문서 Debug Services는 바깥에서 안으로가 아니라 **이름에서 Pod까지** 차례로 본다. 층마다 물음이 하나다.

```bash
kubectl get svc <이름>                                         # Service 가 있나. 주소와 포트는 무엇인가
nslookup <이름>.<네임스페이스>                                   # (Pod 안에서) 이름이 풀리나
kubectl get endpointslices -l kubernetes.io/service-name=<이름>  # 끝점이 있나
kubectl get pods -l <셀렉터> -o wide                            # 그 Pod 들이 떠 있고 준비됐나. 주소와 노드는
curl <Pod 주소>:<targetPort>                                   # (다른 Pod 에서) Pod 에 직접 붙으면 되나
```

- 이름이 풀리지 않으면 DNS 쪽이다. 네임스페이스를 빠뜨렸는지부터 본다(동작·원리 5절).
- 이름은 풀리는데 끝점 칸이 비었으면 Service의 셀렉터가 Pod의 레이블과 맞지 않거나 준비된 Pod이 없다(장애 1).
- 끝점은 있는데 Pod 주소로 직접 붙어도 안 되면 Service의 문제가 아니다. 같은 노드의 Pod에서는 되고 다른 노드에서만 안 되면 노드 사이의 길이다(장애 2).
- Pod 주소로는 되는데 가상 주소로만 안 되면 그 노드의 서비스 프록시와 규칙을 본다. Service의 `targetPort`가 Pod이 실제로 듣는 포트와 맞는지도 본다.
- 노드에서는 56의 도구가 그대로 쓰인다. `ip route`로 상대 노드의 Pod 대역이 어디로 가는지, `ip -d link show <터널 장치>`로 VNI · 포트 · MTU를, `bridge fdb show dev <터널 장치>`로 상대 끝점을 본다. 바깥 인터페이스에서 `tcpdump -n udp port <VXLAN 포트>`로 감싼 패킷이 나가고 들어오는지 본다([50](../50-network-diagnostics/2-summary.md)).

### 2. 밖에 여는 방법을 고른다

표는 밖에서 들어오는 길 넷을 견준다.

| 방법 | 보는 층 | 맞는 자리 | 치르는 값 |
|---|---|---|---|
| NodePort | 4계층 | 앞에 로드 밸런서를 스스로 두는 환경 | 높은 번호의 포트, 노드 주소를 클라이언트가 알아야 한다 |
| LoadBalancer | 4계층 | HTTP가 아닌 프로토콜, Service 하나를 그대로 열 때 | 쿠버네티스 밖의 로드 밸런서가 있어야 한다 |
| Ingress | 7계층(HTTP · HTTPS) | 이미 Ingress로 도는 곳 | 동결된 API, 컨트롤러마다 다른 동작 |
| Gateway API | 7계층(HTTP · gRPC 등) | 새로 짜는 곳(문서의 권장) | 애드온과 구현을 골라 깔아야 한다 |

- Ingress와 Gateway의 들머리 자신도 밖에서 닿아야 한다. Ingress 문서는 컨트롤러가 보통 로드 밸런서로 Ingress를 채운다고 적는다.

### 3. 클라이언트의 주소가 필요할 때

- 먼저 어느 층에서 주소가 바뀌는지 가른다. 4계층이면 노드의 masquerade이고(동작·원리 6절), 7계층 프록시를 지나면 프록시가 새 연결을 연 것이다.
- 4계층에서 주소를 지키려면 `externalTrafficPolicy: Local`로 둔다. 치르는 값은 둘이다. Pod이 없는 노드로 온 패킷은 버려지므로 앞단이 헬스 체크로 그런 노드를 빼야 하고, Pod이 한 노드에 몰려 있으면 분산이 고르지 않다.
- 7계층 프록시 뒤에서는 헤더를 읽되, 어느 프록시가 쓴 값까지 믿을지를 정한다(46).
- 클러스터 **안**에서 ClusterIP로 부를 때는 `iptables` 모드에서 출발지가 바뀌지 않는다. Pod은 부른 Pod의 주소를 본다(Using Source IP, 위 실험 4). 끝점 고르기가 부른 Pod 자신을 고른 때는 다르다(아래 4).

### 4. Pod이 자기 자신이 끝점인 Service를 부를 때

Service의 끝점인 Pod이 그 Service의 가상 주소를 부르면, 끝점 고르기가 **자기 자신**을 고를 수 있다.\
쿠버네티스 문서는 이것이 드물어 보여도 실제로 일어나고 되어야 하는 일이라고 적는다(Debug Services "A Pod fails to reach itself via the Service IP").

### 실험: 자기 자신에게 돌아오는 연결

끝점이 `b` 하나뿐인 가상 주소 203.0.113.11:80을 만들고 `b` 자신이 불렀다.

(실험, 위와 같은 실행 · `br_netfilter` 모듈이 올라 있고 `bridge-nf-call-iptables=1`인 상태, 2026-12-23)

```text
--- 5. Pod 이 자기 자신이 끝점인 Service 를 부른다 (203.0.113.11:80 -> b 하나) ---
a -> 203.0.113.11:80       b 가 본 출발지 = 192.0.2.2
b -> 203.0.113.11:80       실패 (curl exit 28)
   veth-b 의 hairpin: hairpin off
(가) 끝점 사슬에 '출발지가 끝점 자신이면 출발지를 바꾼다'만 넣었다:
b -> 203.0.113.11:80       실패 (curl exit 28)
(나) 그 규칙을 빼고 브리지 포트 veth-b 의 hairpin 만 켰다:
b -> 203.0.113.11:80       실패 (curl exit 28)
(다) 둘 다:
b -> 203.0.113.11:80       b 가 본 출발지 = 192.0.2.1
```

- 다른 Pod `a`가 부르면 된다. `b` 자신이 부르면 시간 초과된다.
- 풀려면 **둘 다** 있어야 했다.
  - 브리지 포트의 hairpin. `b`의 패킷은 `veth-b`로 브리지에 들어와 목적지가 `b`로 바뀐 뒤 **같은 포트로** 나가야 한다. 브리지는 기본으로 받은 포트에 프레임을 되돌려 보내지 않는다(56의 hairpin).
  - 출발지 바꾸기. hairpin만 켜면 `b`는 출발지가 자기 주소인 패킷을 받는다. 출발지를 노드의 주소로 바꾸자 연결이 됐고, `b`가 본 출발지는 브리지의 주소 192.0.2.1이다.
- 이 결과는 `br_netfilter`가 브리지 안의 프레임에도 DNAT를 거는 상태의 것이다. 커널은 DNAT된 목적지가 들어온 그 브리지에 있으면 라우팅하지 않고 브리지로 넘긴다(`br_netfilter_hooks.c`의 주석). 이 값을 끈 상태는 돌려 보지 않았다.
- 쿠버네티스에서도 둘을 나눠 맡는다. kube-proxy의 `iptables` 모드는 끝점 사슬마다 "출발지가 그 끝점 자신이면 masquerade 표시를 한다"는 규칙을 둔다(소스의 주석 "Handle traffic that loops back to the originator with SNAT"). 브리지 포트 쪽은 네트워크 플러그인의 몫이다. CNI의 bridge 플러그인은 `hairpinMode`가 `true`면 포트의 hairpin을 켜고 기본은 `false`다.
  - Debug Services 문서는 kubelet의 `hairpin-mode`를 `hairpin-veth`나 `promiscuous-bridge`로 두라고 적는다. 그런데 v1.38.0 소스에서 이 값은 설정의 정의 · 기본값 · 검증에만 나오고 망을 고치는 코드에서는 읽지 않는다. kubelet이 CNI를 관리하지 않게 된 것(2절)과 맞는다.

## 장애 시나리오와 대처

### 1. Service의 이름으로 붙으면 바로 거절된다 — 끝점이 비었다

- **현상**: Service도 Pod도 떠 있는데 클러스터 안에서 Service로 붙지 못한다.
- **보이는 형태**: `Connection refused`(`ECONNREFUSED`)가 곧바로 난다. 이름은 풀리고, Pod의 주소로 직접 붙으면 된다.
- **원인**: Service의 끝점 목록이 비었다. 셀렉터가 Pod의 레이블과 맞지 않거나(문서는 Service가 `app=hostnames`를 고르는데 Deployment는 `run=hostnames`를 붙인 오타를 흔한 실수로 든다), Pod이 준비되지 않아 끝점에서 빠졌다. kube-proxy는 끝점이 없는 Service의 주소에 거절 규칙을 건다(동작·원리 4절).
- **대처**
  - `kubectl get endpointslices -l kubernetes.io/service-name=<이름>`으로 끝점 칸을 본다.
  - 비었으면 Service의 `spec.selector`와 Pod의 레이블을 견준다.
  - 레이블이 맞으면 Pod의 준비 상태를 본다(readiness와 끝점은 46).

### 2. 같은 노드의 Pod끼리는 되는데 다른 노드의 Pod으로만 안 된다

- **현상**: Pod이 어느 노드에 뜨느냐에 따라 연결이 되기도 하고 안 되기도 한다.
- **보이는 형태**: 시간 초과. 또는 연결과 작은 요청은 되는데 큰 응답에서만 멈춘다. 재시작해 Pod이 같은 노드에 뜨면 사라진다.
- **원인**: 노드 사이의 길이 끊겼다.
  - 노드 사이의 방화벽이나 보안 그룹이 오버레이의 포트를 막았다. 리눅스의 flannel은 기본으로 UDP 8472를 쓰고 표준 포트는 4789다. 연 포트와 쓰는 포트가 다를 수 있다(동작·원리 3절).
  - 경로만 쓰는 방식인데 노드가 서로 다른 2계층 망에 있고 사이의 라우터가 Pod 대역을 모른다.
  - 큰 응답에서만 멈추면 안쪽 MTU가 감싼 크기를 넘는 것이다(02, 10의 오버레이 장애).
- **대처**
  - 다른 노드의 **Pod 주소로 직접** ping과 TCP 연결을 해 본다. Service를 빼고 길만 본다.
  - 두 노드의 바깥 인터페이스에서 감싼 패킷을 잡는다. 보낸 쪽에서는 나가는데 받는 쪽에 없으면 사이에서 막힌 것이다.
  - 크기를 바꿔 가며 `ping -M do -s <크기>`로 MTU를 잰다(10).

### 3. Pod이 자기 Service를 부르면 가끔 시간 초과된다

- **현상**: 복제본이 셋인 앱이 자기 Service의 이름으로 자신을 부른다. 요청의 일부만 시간 초과된다.
- **보이는 형태**: 일부만 실패한다(끝점을 무작위로 고르므로 자기 자신이 뽑힌 연결만이다). 복제본을 하나로 줄이면 전부 실패한다. 다른 Pod에서 같은 Service를 부르면 된다.
- **원인**: 끝점 고르기가 부른 Pod 자신을 골랐고, 그 노드의 망이 되돌아오는 트래픽(hairpin)에 맞게 설정되지 않았다(적용 4의 실험).
- **대처**
  - 브리지 포트의 hairpin 값을 노드에서 직접 본다(`bridge -d link`).
  - 꺼져 있으면 네트워크 플러그인의 설정을 본다(bridge 플러그인이면 `hairpinMode`). kubelet의 `hairpin-mode`만 고쳐서는 v1.38에서 포트의 값이 바뀌지 않는다(적용 4).

### 4. 앱이 보는 클라이언트 주소가 전부 노드의 주소다

- **현상**: 접속 로그와 주소 기반의 차단 · 한도 계산이 맞지 않는다. 모든 요청이 주소 몇 개에서 온 것으로 찍힌다.
- **보이는 형태**: 찍힌 주소가 노드의 주소(또는 Pod 대역의 게이트웨이 주소)다. 주소 기반 속도 제한이 모든 사용자를 한꺼번에 막는다.
- **원인**: `externalTrafficPolicy: Cluster`(기본)에서 받은 노드가 출발지를 자기 주소로 바꿨다(동작·원리 6절). 또는 앞단의 프록시가 연결을 새로 열었다.
- **대처**
  - 4계층으로 받는 Service면 `Local`로 바꾸고, 앞단이 Pod 없는 노드를 헬스 체크로 빼는지 확인한다.
  - 7계층 프록시를 지나면 헤더에서 읽는다. 믿을 프록시의 범위를 정한다(46).

### 5. 복제본을 늘려도 한 Pod에만 요청이 몰린다

- **현상**: Pod을 셋에서 여섯으로 늘렸는데 옛 Pod 몇 개의 CPU만 높고 새 Pod은 논다.
- **보이는 형태**: Pod별 요청 수가 크게 다르다. 클라이언트를 재시작하면 잠깐 고르게 된다.
- **원인**: Service는 **연결**을 나눈다(위 실험 4의 "연결 하나로 요청 40번"). 클라이언트가 연결을 오래 쥐고 그 위로 요청을 여럿 보내면(HTTP keep-alive, HTTP/2, gRPC, DB 커넥션 풀) 이미 열린 연결은 새 Pod으로 옮겨 가지 않는다.
- **대처**
  - 요청 단위로 나누는 층을 둔다. 7계층 프록시(Ingress · Gateway · 서비스 메시)나 클라이언트 쪽 분산이다. 클라이언트가 직접 고르게 하려면 헤드리스 Service로 Pod 주소 목록을 받는다.
  - 서버가 연결의 수명에 상한을 두어 주기적으로 다시 맺게 한다. gRPC의 경우는 [api-design/15](../../api-design/15-rpc-and-grpc/2-summary.md)에 있다.

## 핵심 문장

- 쿠버네티스의 Pod은 클러스터에서 하나뿐인 주소를 받고, 다른 노드의 Pod과도 NAT 없이 그 주소로 직접 통한다.
- 노드 사이의 길은 Pod 대역을 경로로 적거나 오버레이로 감싸서 만든다. 감싸면 바깥 망은 노드 주소만 보고, 대신 MTU가 줄고 노드 사이의 포트가 열려 있어야 한다.
- Service의 가상 주소는 어느 인터페이스에도 없다. 노드마다 깔린 규칙이 연결의 첫 패킷에서 끝점 하나를 골라 목적지를 바꾼다.
- 그래서 Service는 요청이 아니라 연결을 나누고, 끝점이 비면 곧바로 거절한다.
- 밖에서 노드를 거쳐 들어온 연결은 노드를 건널 수 있어서 출발지가 노드의 주소로 바뀐다. 클라이언트의 주소를 지키면 Pod이 있는 노드만 받을 수 있다.
- Ingress와 Gateway는 규칙을 적는 API일 뿐이고, 실제로 트래픽을 받는 것은 따로 깔아야 하는 컨트롤러다.

## 관련 주제·근거

- 선행
  - [56-container-and-cluster-networking](../56-container-and-cluster-networking/2-summary.md) — 앞 편. 네임스페이스 · veth · 브리지 · masquerade · DNAT · hairpin.
  - [02-encapsulation](../02-encapsulation/2-summary.md) · [10-fragmentation-mtu-pmtud](../10-fragmentation-mtu-pmtud/2-summary.md) — 캡슐화, VXLAN의 50바이트와 MTU.
  - [08-routing-and-longest-prefix-match](../08-routing-and-longest-prefix-match/2-summary.md) · [11-nat-and-conntrack](../11-nat-and-conntrack/2-summary.md) — 경로 고르기, 변환표.
  - [28-dns-caching-and-ttl](../28-dns-caching-and-ttl/2-summary.md) — `ndots:5`와 검색 목록의 조회 증폭.
  - [46-load-balancers-and-proxies](../46-load-balancers-and-proxies/2-summary.md) — 4계층과 7계층, 헬스 체크, `X-Forwarded-For`.
  - [48-firewalls-and-network-policy](../48-firewalls-and-network-policy/2-summary.md) — drop과 reject, kube-proxy의 두 백엔드, NetworkPolicy.
- 후속·연결
  - [49-what-happens-when-url](../49-what-happens-when-url/2-summary.md) — 종합 경로. [50-network-diagnostics](../50-network-diagnostics/2-summary.md) — `tcpdump`, `ip route`.
  - [reliability/14-graceful-shutdown](../../reliability/14-graceful-shutdown/2-summary.md) — Pod이 내려갈 때 끝점에서 빠지는 차례. [reliability/50-sidecar-ambassador-and-service-mesh](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md) — 요청 단위로 나누는 사이드카.
  - [api-design/15-rpc-and-grpc](../../api-design/15-rpc-and-grpc/2-summary.md) — 연결 단위 분산과 gRPC.
  - Pod을 띄우고 갈아 끼우는 쪽(조정 루프, 스케줄러, 롤링 교체)은 reliability 영역의 오케스트레이션 주제가 맡는다.
- 쿠버네티스 문서(kubernetes/website 저장소의 main, v1.38 — 2026-12-23에 받은 판)
  - Services, Load Balancing, and Networking — 네트워크 모델, 누가 무엇을 구현하나 <https://kubernetes.io/docs/concepts/services-networking/> · Cluster Networking — 문제 넷, 주소 대역 셋 <https://kubernetes.io/docs/concepts/cluster-administration/networking/>
  - Pods "Pod networking" <https://kubernetes.io/docs/concepts/workloads/pods/#pod-networking> · Network Plugins — CNI v0.4.0 이상, 1.24 <https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/>
  - Service — 종류, `targetPort`, NodePort 범위, 헤드리스 <https://kubernetes.io/docs/concepts/services-networking/service/> · Virtual IPs and Service Proxies — kube-proxy의 모드, 프록시를 쓰는 까닭, 세션 고정, 트래픽 정책 <https://kubernetes.io/docs/reference/networking/virtual-ips/>
  - DNS for Services and Pods <https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/> · Using Source IP <https://kubernetes.io/docs/tutorials/services/source-ip/> · Debug Services — 점검 차례, hairpin <https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/>
  - Ingress — 규칙, `pathType`, 동결 알림 <https://kubernetes.io/docs/concepts/services-networking/ingress/> · Gateway API — 종류, 요청 흐름 <https://kubernetes.io/docs/concepts/services-networking/gateway/>
  - 블로그 "Ingress NGINX Retirement: What You Need to Know"(2025-11-11) <https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/> · 저장소 `kubernetes/ingress-nginx`(archived) <https://github.com/kubernetes/ingress-nginx>
- kubernetes 소스(태그 `v1.38.0`)
  - `pkg/proxy/iptables/proxier.go` — Service 사슬의 무작위 고르기, 끝점 사슬의 DNAT, 되돌아오는 트래픽의 masquerade 표시, 끝점 없는 Service의 `REJECT`, 노드를 건널 때의 masquerade <https://github.com/kubernetes/kubernetes/blob/v1.38.0/pkg/proxy/iptables/proxier.go>
  - `pkg/proxy/nftables/proxier.go` — `numgen random mod` <https://github.com/kubernetes/kubernetes/blob/v1.38.0/pkg/proxy/nftables/proxier.go>
  - `pkg/kubelet/apis/config` · `cmd/kubelet/app/options/options.go` — `HairpinMode`가 나오는 자리 <https://github.com/kubernetes/kubernetes/tree/v1.38.0/pkg/kubelet/apis/config>
- 그 밖의 규격과 구현
  - CNI 명세 1.1.0(containernetworking/cni 저장소의 `SPEC.md`) — 실행 파일과 환경 변수, `ADD` · `DEL` <https://github.com/containernetworking/cni/blob/main/SPEC.md> · bridge 플러그인 문서 — `hairpinMode` <https://www.cni.dev/plugins/current/main/bridge/>
  - RFC 7348 — VXLAN. §4 24비트 VNI, §4.3 조각내기 금지, §5 포트 4789 <https://www.rfc-editor.org/rfc/rfc7348>
  - 커널 문서 vxlan — 1대 N, 전달 항목, 리눅스의 기본 포트 <https://docs.kernel.org/networking/vxlan.html> · 커널 소스 `net/bridge/br_netfilter_hooks.c` — 브리지에서 DNAT된 패킷 <https://github.com/torvalds/linux/blob/master/net/bridge/br_netfilter_hooks.c> · iptables(8) — `nat` 표 <https://man7.org/linux/man-pages/man8/iptables.8.html>
  - flannel Backends — `vxlan`(리눅스 기본 포트 8472, `Learning`, `DirectRouting`), `host-gw`의 2계층 조건, "Security considerations" <https://github.com/flannel-io/flannel/blob/master/Documentation/backends.md>
- 실험 목록
  - 손으로 조립한 노드 둘짜리 클러스터(네임스페이스 여섯 · 노드마다 브리지 · 경로와 VXLAN · nftables로 흉내 낸 가상 주소와 노드 포트) — Linux 7.0.0, Ubuntu 24.04, iproute2 6.1.0, nftables 1.0.9, tcpdump 4.99.4, Python 3.12. `unshare -Urnm`으로 연 사용자 네임스페이스 안에서 돌렸다(루트 권한 없이). 3회 실행에서 무작위로 나뉜 수 말고는 같은 출력(2026-12-23). 글의 출력 블록 넷은 그 가운데 한 실행의 출력을 절에 맞춰 나눈 것이다(끝의 규칙 목록과 `ip`의 안내 줄은 싣지 않았다).
  - 쿠버네티스 클러스터는 띄우지 않았다. kube-proxy · kubelet · CNI 플러그인 · Ingress 컨트롤러의 동작은 문서와 소스의 인용이고, 실험의 규칙은 그 얼개를 손으로 흉내 낸 것이다.
