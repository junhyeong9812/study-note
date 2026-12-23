# network/61-control-plane-and-data-plane — 제어 평면과 데이터 평면: 표를 만드는 쪽과 표를 조회하는 쪽, 제어 평면이 멈췄을 때, SDN — 정리 (힌트)

## 해결하는 문제

[08](../08-routing-and-longest-prefix-match/2-summary.md)은 라우터가 패킷마다 표를 조회해 다음 홉을 고르는 일을 다뤘다. [13](../13-routing-protocols-ospf-bgp/2-summary.md)은 그 표를 라우팅 프로토콜이 채우는 일을 다뤘다.\
이 주제는 그 둘에 이름을 붙이고 사이의 경계를 본다. 표를 조회해 패킷을 넘기는 쪽이 **데이터 평면**(data plane)이고, 표를 만드는 쪽이 **제어 평면**(control plane)이다.\
읽는 자리는 13 뒤다. 08이 정한 FIB와 최장 접두사 매칭, 13이 정한 OSPF · BGP · RIB는 다시 정의하지 않고 쓴다. 뒤로는 [reliability/50](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md)의 메시, [reliability/51](../../reliability/51-cells-stamps-and-blast-radius/2-summary.md)의 정적 안정성, [reliability/54](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md)의 컨트롤 플레인이 같은 나눔을 쓴다. 그 글들은 낱말을 한 줄로만 풀고 쓴다. 낱말이 태어난 자리가 여기다.

풀려는 문제는 이렇다.\
라우팅 데몬이 죽었다. 그 라우터를 지나던 트래픽은 바로 끊기는가, 한동안 흐르는가? 답이 "한동안 흐른다"라면 언제까지인가?\
라우터에 `ping`을 보내면 지연이 들쭉날쭉한데, 그 라우터를 지나가는 트래픽은 멀쩡하다. 같은 장비인데 왜 다른가?\
"제어 평면을 장비에서 떼어 중앙에 둔다"(SDN)고 하면 무엇이 좋아지고, 중앙과 끊긴 장비는 어떻게 되는가?

쉬운 예: 택배 분류장이다.\
컨베이어 위의 분류기는 상자마다 송장의 우편번호를 읽고 **분류표**에서 나갈 문을 찾아 민다. 상자 하나에 걸리는 시간은 짧고, 하는 일은 표 조회 하나다.\
위층 배차실은 도로 사정과 차량 배정을 보고 그 분류표를 **만든다**. 도로가 막히거나 노선이 바뀔 때만 일하고, 계산은 복잡하다.\
배차실이 정전돼도 분류기는 마지막으로 받은 표로 계속 돈다. 그 사이에 도로가 막히면 표는 틀린 채로 남고, 상자는 막힌 길로 가는 문으로 계속 나간다.

똑같은 구조다.\
분류기가 데이터 평면, 분류표가 FIB, 배차실이 제어 평면이다. "배차실 없이 얼마나 버티나"와 "틀린 표를 받으면 어떻게 되나"가 이 주제의 두 물음이다.

실무 예:
- 라우팅 데몬을 재시작하는 동안에도 패킷이 흐르게 하는 graceful restart가 이 나눔 위에 서 있다(3절).
- 제어 평면이 멎고 몇 분 뒤에 망의 용량이 한꺼번에 사라진 사건이 있다(장애 1).
- 컨트롤러와 끊긴 스위치에서 "새 연결만 안 된다"는 증상이 난다(장애 4).

## 동작·원리

낱말은 RFC 7426(SDN의 계층과 용어)과 RFC 6192(라우터 제어 평면 보호)를 따라 적는다. 실험 둘은 Python 3.12.3으로 짠 모형이고 실제 라우터가 아니다. 이 PC에서는 망 네임스페이스를 만들 권한이 없어 커널의 전달 경로는 건드리지 못했다.

### 1. 두 가지 일 — 패킷마다 하는 일과 변화마다 하는 일

```text
            +------------------------------------------+
  제어 평면  |  OSPF · BGP 프로세스     RIB (후보 경로들)  |   <- 일반 CPU 위의 소프트웨어
            |  경로 계산 · 정책            |             |      이웃과 주고받는 메시지를 처리한다
            +-----------------------------|------------+
                 ^ 라우터 자신에게 온 패킷   | 가장 좋은 경로만 설치
                 | (느린 길, 4절)           v
            +------------------------------------------+
  데이터 평면 |  FIB 조회 -> 다음 홉 -> 내보낼 포트       |   <- 커널의 전달 경로나 전용 칩(ASIC)
 포트 X ====>|  (패킷마다, 08의 최장 접두사 매칭)        |====> 포트 Y
            +------------------------------------------+
```

- **데이터 평면** — 들어온 패킷을 받아 표를 조회하고, 다음 홉과 나갈 인터페이스를 정해 내보낸다(RFC 6192 §1의 forwarding plane). RFC 7426은 이쪽을 전달 평면(forwarding plane)이라 부르고 "트래픽을 전달하는 일을 맡은 자원의 모음"으로 정의한다. 이 글에서 데이터 평면과 전달 평면은 같은 것을 가리킨다.
- **제어 평면** — 장비에게 패킷을 어떻게 처리하고 전달할지 지시하는 기능의 모음이다(RFC 7426 §2). 주된 일은 망의 토폴로지나 바깥의 요청에 맞춰 전달 평면의 전달 표를 손보는 것이다(§3.1). 기능의 예로 드는 것은 토폴로지 발견, 경로 선택, 장애 때의 경로 전환이다(§3.3).
  - *평면(plane)*: 한 장비 안의 부품을 가리키는 말이 아니라, 같은 종류의 일을 하는 기능의 묶음을 가리키는 말이다. 한 장비 안에 함께 있을 수도, 다른 장비에 떨어져 있을 수도 있다(RFC 7426 §3).
- **관리 평면**(management plane) — 장비를 감시하고 설정하고 유지하는 기능이다(§2). 사람이나 자동화 도구가 장비의 설정을 바꾸는 쪽이다. RFC 6192는 이것을 따로 떼지 않고, 라우팅과 관리 기능을 함께 받치는 쪽을 통틀어 라우터 제어 평면이라 부른다(RFC 6192 §1). 제어 평면은 대략 밀리초 단위로 자주 고치고, 관리 평면은 분 · 시간 · 일 단위로 움직인다(RFC 7426 §3.5.1). 제어 평면의 상태(계산한 경로)는 대개 휘발성이고, 관리 평면의 상태(설정)는 대개 재부팅을 넘어 남는다(RFC 7426 §3.5.2).

두 평면은 요구가 정반대다.

```text
                  데이터 평면                     제어 평면
  언제 일하나      패킷마다                        토폴로지 · 정책이 바뀔 때
  하는 일          표 조회 한 번, 헤더 고치기        이웃과 대화, 최단 경로 계산, 정책 평가
  구현             ASIC, 커널의 전달 경로           일반 CPU 위의 프로세스
  가진 것          FIB (목적지 -> 다음 홉)          RIB, 이웃 상태, 망의 지도(LSDB)
  멈추면           그 장비를 지나는 트래픽이 끊긴다   표가 더는 바뀌지 않는다
```

RFC 6192 §1은 이 나눔의 구현을 이렇게 적는다. 전달 평면은 보통 아주 높은 패킷 속도를 감당하는 ASIC으로 만들고, 제어 평면은 범용 프로세서 위의 소프트웨어로 만든다. 그리고 제어 평면이 전달 평면의 내용을 써 넣는다("the router control plane is what drives the programming of the forwarding plane").

### 2. RIB에서 FIB로 — 제어 평면의 출력이 데이터 평면의 입력이다

두 평면을 잇는 것은 표 하나를 써 넣는 통로다.

```text
  bgpd    ospfd    static          <- 프로토콜마다 프로세스 (제어 평면)
     \      |      /
      v     v     v
       zebra (RIB)                 <- 후보를 모아 목적지마다 하나를 고른다
          |
          |  netlink: RTM_NEWROUTE / RTM_DELROUTE
          v
     커널의 FIB                     <- 패킷마다 조회 (데이터 평면)
          |
          v  (스위치 칩이 있으면 한 번 더 내려 쓴다)
        ASIC
```

- 리눅스에서 라우터 소프트웨어 FRR은 이 구조 그대로다. 프로토콜마다 데몬이 따로 있고, 가운데의 `zebra`가 경로 결정을 조율하고 데이터 평면과 말한다(FRR 문서 "About FRR"). zebra는 커널의 라우팅 표를 고친다(같은 문서 "Zebra"). 문서는 가장 흔한 구성을 "FRR이 경로 결정을 OS 커널에 설치하고, 커널의 네트워크 스택이 그에 따라 전달을 정한다"고 적는다.
- FRR의 `show ip route` 출력에서 `>`는 고른 경로, `*`는 FIB에 들어간 경로다. 문서는 `*`를 "데이터 평면, 곧 FIB에 설치됐다"는 뜻이라고 적는다. 고른 것과 설치된 것을 따로 표시한다는 것은 둘이 어긋날 수 있다는 뜻이다(적용 1).
- 커널은 경로마다 **누가 넣었는지**를 적어 둔다. 경로 메시지의 `rtm_protocol` 칸이다(rtnetlink(7)). 커널 헤더는 `RTPROT_KERNEL`(2) · `RTPROT_BOOT`(3) · `RTPROT_STATIC`(4)을 정하고, 4 이상의 값은 커널이 해석하지 않고 사용자 공간이 준 대로 돌려준다고 적는다. 그 위에 `RTPROT_ZEBRA`(11) · `RTPROT_DHCP`(16) · `RTPROT_BGP`(186) · `RTPROT_OSPF`(188) 같은 값이 있다(`include/uapi/linux/rtnetlink.h`).
- `proto`는 꼬리표일 뿐이다. 커널은 그 경로를 넣은 프로세스가 아직 살아 있는지를 따지지 않는다(해석). 경로를 거두는 것은 데몬이 끝나면서 스스로 하는 일이다. zebra의 `-r`(`--retain`) 옵션이 "끝날 때 zebra가 넣은 경로를 커널에서 지우지 않는다"인 것이 이것을 보인다(FRR 문서 "Zebra"). 데몬이 정리할 틈 없이 죽으면 표는 그대로 남는다(해석). zebra의 `-K`(`--graceful_restart`) 옵션도 이것을 전제한다. 시작할 때 커널의 경로를 읽어 들여, 자기가 넣었던 것을 정한 시간 뒤에 쓸어 낸다(같은 문서).

이 PC의 커널 표에서 `proto` 칸을 세면 아래와 같다. 라우팅 데몬이 없는 PC라서 넣은 쪽은 커널 자신과 DHCP 클라이언트 둘뿐이다.

```bash
ip route show table local | grep 'dev lo'            # 루프백 줄만 (다른 줄에는 이 PC 의 주소가 있다)
ip route show | grep -o 'proto [a-z]*' | sort | uniq -c
```

(실험, iproute2 6.1.0 · Linux 7.0.0, 2026-12-24)

```text
local 127.0.0.0/8 dev lo proto kernel scope host src 127.0.0.1
local 127.0.0.1 dev lo proto kernel scope host src 127.0.0.1
broadcast 127.255.255.255 dev lo proto kernel scope link src 127.0.0.1
      1 proto dhcp
     19 proto kernel
```

### 실험: 제어 평면을 꺼도 전달은 계속된다 — 그러다 링크가 끊기면

라우터 넷(A · B · C · D)과 링크 넷이 있다. 목적지 `203.0.113.0/24`는 D에 붙어 있다. 제어 평면은 링크 비용으로 최단 경로를 셈해 라우터마다 FIB 한 줄을 넣는다. 데이터 평면은 패킷마다 자기 FIB 한 줄과 그 링크가 살아 있는지만 본다. A에서 패킷 1000개씩 보낸다.

```text
   A --1-- B --1-- D        (숫자는 링크 비용)
   |               |
   +--1-- C --3----+
```

(실험, Python 3.12.3으로 짠 모형 · Linux 7.0.0, 2026-12-24 — 3번 돌려 같은 출력)

```text
(1) 시작 — 제어 평면이 표를 채운다
  control plane: FIB 설치 -> {'A': 'B', 'B': 'D', 'C': 'D'}
  data plane: 1000 packets  A-B-D : delivered
(2) 제어 평면을 끈다 (토폴로지는 그대로)
  control plane: (꺼져 있음 — 다시 계산하지 않는다)
  data plane: 1000 packets  A-B-D : delivered
(3) 제어 평면이 꺼진 채로 B-D 링크가 끊긴다
  control plane: (꺼져 있음 — 다시 계산하지 않는다)
  data plane: 1000 packets  A-B : drop at B (next hop D 로 가는 링크가 죽음)
(4) 제어 평면을 다시 켠다
  control plane: FIB 설치 -> {'A': 'C', 'B': 'A', 'C': 'D'}
  data plane: 1000 packets  A-C-D : delivered
최단 경로 계산 6회, FIB 조회 8000회
```

- (2): 제어 평면이 없어도 전달은 그대로다. 데이터 평면은 이미 받은 표만 있으면 일한다.
- (3): 우회로 A-C-D가 살아 있는데도 패킷은 전부 버려진다. 우회로를 **아는** 쪽이 제어 평면이기 때문이다. 데이터 평면은 틀린 표를 충실히 따른다.
- (4): 제어 평면이 돌아오자 계산 한 번으로 길이 바뀐다.
- 마지막 줄이 두 평면의 일의 양을 보인다. 계산은 제어 평면이 뜰 때만(라우터 셋이 두 번), 조회는 패킷이 홉을 지날 때마다 일어났다.

### 3. 제어 평면이 멈췄을 때 — 마지막 표로 계속 간다

2절과 실험이 보인 성질을 프로토콜이 일부러 쓴다. 제어 소프트웨어를 재시작하는 동안 전달을 멈추지 않는 것이다.

- RFC 3623 §1은 이렇게 시작한다. 많은 라우터가 제어와 전달을 나눠 구현하고, 이 나눔 덕에 제어 소프트웨어를 재시작하는 동안 전달 능력을 유지할 수 있다. 이것을 "graceful restart" 또는 "non-stop forwarding"이라 부른다.
- 걸림돌은 이웃이다. 이웃은 라우팅 세션이 끊긴 것을 보고 그 라우터를 피해 가려 한다. 그래서 재시작 전에 이웃과 약속을 해 둔다.
  - OSPF: 재시작하는 라우터가 유예 기간(grace period)을 알리고, 이웃은 그동안 이 라우터가 정상인 것처럼 계속 알린다. 조건이 둘 붙는다. 망의 토폴로지가 그대로이고, 재시작하는 라우터가 전달 표를 재시작 너머로 지킬 수 있어야 한다. 토폴로지 변화가 보이면 보통의 재시작으로 되돌아간다(RFC 3623 §1).
  - BGP: 13이 적은 예외가 이것이다. 재시작하는 쪽은 전달 상태를 지켰는지를 F 비트(Forwarding State)로 알리고(RFC 4724 §3), 이웃은 그 경로를 낡은 것(stale)으로 표시한 채 계속 쓴다. 약속한 Restart Time 안에 세션이 돌아오지 않으면 지운다(§4.2).
- 살아 있음을 확인하는 일도 평면을 가려서 한다. BFD는 전달 평면의 다음 홉과 통신이 되는지를 보려고 만든 프로토콜이고, 전달 쪽에 구현하면 라우팅 프로토콜 프로세스의 운명과 떨어진다(RFC 5880 §2). BFD 패킷에는 "이 구현은 제어 평면과 운명을 같이하지 않는다"를 알리는 C 비트가 있다(§4.1). RFC 4724 §4.2는 이웃의 전달 상태가 아직 쓸 만한지를 BFD 같은 수단으로 알아내 낡은 경로를 일찍 지워도 된다고 적는다.

대가는 실험의 (3)이다. 낡은 표로 가는 동안 망이 바뀌면 블랙홀이나 루프가 생긴다. 그래서 "제어 평면 없이 가는 시간"에는 상한이 붙는다. OSPF의 유예 기간이 그 상한이다. BGP의 Restart Time은 세션이 다시 맺힐 때까지의 상한이고, 낡은 경로를 붙드는 시간 전체의 상한은 구현이 타이머로 따로 둘 수 있다(RFC 4724 §4.2).

같은 성질을 AWS는 **정적 안정성**(static stability)이라고 부른다.

- AWS는 낱말을 이렇게 넓힌다. 제어 평면은 시스템에 변경을 가하고(자원을 더하고 지우고 고치고) 그 변경을 필요한 곳까지 퍼뜨리는 장치이고, 데이터 평면은 그 자원들이 하는 일상의 일이다(AWS Builders' Library "Static stability using Availability Zones", 2019). 같은 글은 이 낱말이 네트워킹에서 온 말이라고 밝힌다.
- 같은 글은 EC2의 데이터 평면이 제어 평면의 장애에 정적으로 안정되게 설계됐다고 적는다. 인스턴스가 도는 물리 서버가 패킷을 보내는 데 필요한 정보를 **로컬에** 갖고 있어서, 제어 평면이 고장 나면 새 변경(새 인스턴스, 새 보안 그룹 규칙)만 반영되지 않고 이미 되던 통신은 계속 된다.
- 같은 글은 데이터 평면이 대개 제어 평면보다 훨씬 단순하고, 그래서 더 높은 가용성을 목표로 잡는다고 적는다.

### 4. 제어 평면으로 올라가는 패킷 — 느린 길과 그 보호

제어 평면도 패킷을 받는다. 이웃과 주고받는 BGP · OSPF 메시지가 데이터 평면과 같은 포트로 들어오기 때문이다.

```text
  들어온 패킷
     |
     +-- 목적지가 다른 곳 ----------------> FIB 조회 -> 내보냄          (빠른 길: ASIC)
     |
     +-- 목적지가 이 라우터 자신 --[필터 · 속도 제한]--> 제어 평면 CPU   (느린 길: 소프트웨어)
          (BGP · OSPF · SSH · SNMP · ICMP ...)
```

- 제어 평면은 "장비 자신을 목적지로 하는 패킷을 처리하고 장비가 스스로 만드는 패킷을 내보내는" 쪽이다(RFC 6192 §1). 라우팅 프로토콜 메시지는 보통 데이터와 같은 길로(in-band) 오고, 전달 평면이 그것을 제어 평면으로 돌려 올린다(RFC 7426 §3.3).
- 두 길의 처리 능력이 크게 다르다. 제어 평면의 하드웨어는 고속 패킷 처리에 맞춰져 있지 않아서, 전달 평면의 ASIC보다 서비스 거부 공격에 쉽게 압도된다(RFC 6192 §1).
- 그래서 제어 평면으로 올라가는 길목에 필터와 속도 제한을 둔다. 이것을 제어 평면 보호라고 한다. 필터가 전달 평면의 하드웨어에 가까울수록 효과가 크다(같은 절). RFC 6192 §3.1의 본보기 정책은 OSPF · BGP · SSH를 아는 상대에게서만 받고, ICMP는 받되 500 kbps로 제한한다.
- 이 필터는 라우터 **자신에게 온** 트래픽에만 걸린다. 라우터를 지나가는 트래픽에는 걸리지 않는다(RFC 6192 §1).
- 목적지가 라우터 자신이 아닌데 올라가는 패킷도 있다. TTL이 다한 패킷이다. ICMP 오류를 만들어 돌려줘야 해서 제어 평면으로 갈 수 있고, 이것에도 속도 제한을 둔다(RFC 6192 §4). traceroute의 탐침이 중간 홉에서 이 길을 탄다([09](../09-icmp-ping-traceroute/2-summary.md)).

여기서 진단의 규칙 하나가 나온다(해석). 라우터가 `ping`이나 traceroute에 답하는 일은 느린 길의 일이다. 그 답이 느리거나 빠진다고 해서 그 라우터의 빠른 길이 느린 것은 아니다. [50](../50-network-diagnostics/2-summary.md)이 "중간 홉만 손실이고 목적지는 멀쩡하면 경로에는 문제가 없다"고 적은 까닭이 이것이다. 거꾸로 손실이 그 홉부터 목적지까지 이어지면 지나가는 트래픽이 실제로 버려지는 것이다(같은 글).

### 5. SDN — 제어 평면을 장비 밖으로 꺼낸다

1 ~ 4절의 제어 평면은 장비마다 하나씩 있고, 서로 프로토콜로 말해 망 전체의 길을 맞춘다. RFC 7426 §3.1은 이것을 대개 장비와 단단히 묶어 구현돼 왔고, 통째로 보면 망 전체에 분산된 제어 평면이라고 적는다.\
SDN(Software-Defined Networking)은 그 묶음을 푼다. RFC 7426 §2의 정의는 "표준화된 인터페이스를 통해 제어 평면과 전달 평면의 분리를 지원하는, 프로그래밍할 수 있는 네트워크 접근법"이다.

```text
  장비마다 제어 평면 (13)                    제어 평면을 밖으로 (SDN)

  [제어] <-OSPF-> [제어] <-OSPF-> [제어]            [ 컨트롤러 ]   <- 망 전체의 지도와 정책이 한 곳에
  [전달] -------- [전달] -------- [전달]           /     |     \      아래로 내려가는 인터페이스
                                             [전달]--[전달]--[전달]   (OpenFlow 등)
```

- 컨트롤러와 장비 사이의 인터페이스가 핵심이다. RFC 7426은 이것을 제어 평면의 남쪽 인터페이스(CPSI)라 부르고, 예로 OpenFlow와 ForCES를 든다(§3.3). 두 평면이 한 장비 안에 있으면 이 인터페이스는 API나 프로세스 간 통신이어도 되지만, 떨어져 있으면 프로토콜이어야 한다(§3.1). 2절의 netlink가 앞의 경우이고 OpenFlow가 뒤의 경우다.
- OpenFlow는 2008년 논문에서 나왔다. 착안은 이렇다. 요즘의 이더넷 스위치와 라우터 대부분에는 이미 흐름 표(flow table)가 있고 제조사마다 다르지만 공통된 기능이 있다. 그 표를 밖에서 채우는 열린 프로토콜을 정하면, 제조사는 내부를 열지 않고도 스위치를 프로그래밍할 수 있게 해 줄 수 있다(McKeown 외 2008 초록 · §2). 역사의 흐름은 변천사 `history/network/06-현대-네트워킹`의 3절이 다룬다.
- OpenFlow 스위치의 데이터 평면은 **맞으면 한다**(match-action)의 표다. 흐름 항목 하나는 맞춰 볼 칸(들어온 포트와 패킷 헤더), 우선순위, 카운터, 할 일(instructions), 만료 시간에 컨트롤러가 붙이는 값(cookie)과 관리용 플래그로 이뤄진다(OpenFlow 1.5.1 §5.2). 08의 FIB가 "목적지 접두사 → 다음 홉" 하나만 보는 표라면, 이것은 그 일반형이다.
- 표에 맞는 항목이 없는 패킷이 **table miss**다. 어떻게 할지는 table-miss 항목이 정한다. 컨트롤러로 올려 보내거나, 버리거나, 다음 표로 넘긴다. 그 항목이 없으면 기본은 버림이다(§5.4).
- 컨트롤러가 표를 채우는 때는 둘이다. 패킷을 보고 나서 채우는 것(reactive)과 미리 채워 두는 것(proactive)이다(§2). 2008년 논문은 앞의 것을 "새 흐름의 첫 패킷을 컨트롤러로 보내고, 컨트롤러가 흐름 항목을 더하면 뒤의 패킷은 흐름 표가 회선 속도로 처리한다"고 적는다(§2 · §3).
- 흐름 항목에는 만료가 있다. `idle_timeout`은 그 시간 동안 맞은 패킷이 없으면, `hard_timeout`은 맞은 패킷 수와 상관없이 그 시간이 지나면 항목을 지운다. 만료는 스위치가 컨트롤러 없이 스스로 돌린다(§6.5).
- 컨트롤러와 끊겼을 때의 동작도 표준이 정한다(§6.3.5). 스위치는 둘 가운데 한 방식으로 들어간다.
  - **fail secure** — 달라지는 것은 컨트롤러로 가려던 패킷과 메시지가 버려진다는 것뿐이다. 이미 있는 흐름 항목은 계속 쓰이고 만료도 계속 된다.
  - **fail standalone** — 스위치가 모든 패킷을 OpenFlow가 아닌 보통의 스위치 · 라우터처럼 처리한다. 흐름 표의 항목은 스위치가 마음대로 지우거나 고쳐도 된다. 대개 보통의 전달 기능을 함께 가진 스위치에서만 쓸 수 있다.
- Open vSwitch의 `fail_mode`가 이 둘이다. 문서는 컨트롤러가 흐름을 전부 세우는 구성에서 연결이 끊기면 새 연결을 맺을 수 없고, 끊긴 채로 충분히 오래 지나면 어떤 패킷도 지나가지 못한다고 적는다. 값을 정하지 않았을 때의 기본은 `standalone`이다. 이 방식은 업링크가 둘 이상인 브리지에서 STP 없이는 전달 루프를 만들 수 있다고도 적는다(`vswitch.xml`의 `fail_mode`).
- 같은 나눔은 호스트 한 대 안에도 있다. Open vSwitch의 커널 모듈은 흐름 표를 갖고, 맞는 흐름이 없는 패킷은 사용자 공간으로 올린다. 사용자 공간은 대개 같은 종류의 뒤따르는 패킷을 커널 안에서 처리하도록 흐름을 세운다(리눅스 `Documentation/networking/openvswitch.rst`).

RFC 7426 §3.5.4는 중앙 집중의 값을 CAP으로 적는다([distributed/08](../../distributed/08-cap-and-pacelc/2-summary.md)). 중앙 컨트롤러는 일관된 전역 데이터베이스처럼 동작한다. 그 대신 컨트롤러에 닿지 못하는 스위치에서는 연결이 돌아올 때까지 흐름을 쓸 수 없다. 떨어진 곳에 컨트롤러를 여럿 두면 분할에 강해질 수 있지만 완전한 일관성을 잃는다.

### 실험: 흐름 표의 빠른 길과 느린 길 — 제어 평면 프로세스를 죽이면

스위치(데이터 평면)와 컨트롤러(제어 평면)를 **서로 다른 프로세스**로 띄우고 루프백 TCP로 잇는다. 스위치는 `(출발, 도착)`으로 흐름 표를 찾는다. 없으면 컨트롤러에 묻고(packet-in), 컨트롤러는 정책 표를 보고 흐름 항목을 내려 준다(flow-mod). 정책은 "h2는 포트 2, h3은 포트 3, 나머지는 버림"이다. 항목의 `idle_timeout`은 1초다. OpenFlow의 실제 메시지 형식이 아니라 같은 뼈대를 JSON 한 줄로 흉내 낸 것이다.

(실험, Python 3.12.3으로 짠 스위치와 컨트롤러 · 루프백 · Linux 7.0.0, 2026-12-24 — fail secure로 5번, fail standalone으로 3번 돌려 각각 같은 출력)

```text
[fail_mode=secure, idle_timeout=1.0s]
(1) 첫 패킷                 h1->h2  miss  packet-in -> flow-mod 설치 -> output:2
(2) 둘째 패킷               h1->h2  hit   output:2
(3) 정책에 없는 목적지       h1->h9  miss  packet-in -> flow-mod 설치 -> drop
--- 제어 평면 프로세스를 죽였다 (SIGKILL) ---
(4) 이미 표에 있는 흐름      h1->h2  hit   output:2
(5) 새 흐름                 h1->h3  miss  controller unreachable -> drop
--- 1.3초 동안 패킷이 없었다 ---
(6) 아까 표에 있던 흐름      h1->h2  miss  controller unreachable -> drop
--- 제어 평면 프로세스를 다시 띄웠다 ---
(7) 새 흐름                 h1->h3  miss  packet-in -> flow-mod 설치 -> output:3
(8) 아까 표에 있던 흐름      h1->h2  miss  packet-in -> flow-mod 설치 -> output:2
표 조회 hit=100002 miss=6
```

fail standalone으로 바꾸면 (5)와 (6) 두 줄만 달라진다.

```text
(5) 새 흐름                 h1->h3  miss  controller unreachable -> NORMAL (flood, 정책 없이 전달)
(6) 아까 표에 있던 흐름      h1->h2  miss  controller unreachable -> NORMAL (flood, 정책 없이 전달)
```

- (1)과 (2): 첫 패킷만 제어 평면에 다녀온다. (2)와 (3) 사이에 같은 흐름을 10만 번 더 보냈고 전부 표에서 끝났다(`hit=100002`).
- 걸린 시간(8번의 범위): 표에서 끝난 패킷은 하나에 0.94 ~ 1.11 µs였다. 이미 열린 연결로 컨트롤러에 다녀온 (3)은 657 ~ 807 µs, 연결부터 맺은 (1)은 1973 ~ 2613 µs였다. Python과 루프백의 수치라서 크기 자체에는 뜻이 없다. 느린 길이 빠른 길보다 수백 배 넘게 느리다는 방향만 본다.
- (4)와 (5): 제어 평면이 죽은 직후의 증상은 "되던 것은 되고 새것만 안 된다"다.
- (6): 시간이 지나면 되던 것도 안 된다. 항목이 만료됐는데 다시 채워 줄 쪽이 없다. Open vSwitch 문서의 "충분히 오래 끊기면 아무 패킷도 못 지나간다"가 이것이다.
- fail standalone의 (5) · (6): 끊기지는 않는다. 그 대신 정책 없이 전달한다. h9로 가는 패킷이었다면 (3)의 "버림"이 지켜지지 않았을 것이다. 두 방식은 **가용성과 정책** 가운데 무엇을 내주느냐의 선택이다. 이 모형은 표에 없는 패킷만 보통의 스위치처럼 넘긴다. 표준의 fail standalone은 표에 있던 흐름까지 모든 패킷을 그렇게 처리한다(5절).

### 6. 같은 나눔이 다른 계층에서 되풀이된다

```text
  어디서             데이터 평면 (요청마다)            제어 평면 (변화마다)          둘 사이의 통로
  라우터             FIB 조회 (ASIC · 커널)           OSPF · BGP 프로세스           RIB -> FIB 설치
  리눅스 + FRR       커널의 전달 경로                  bgpd · ospfd · zebra          netlink
  OpenFlow 망        스위치의 흐름 표                  컨트롤러                      OpenFlow
  쿠버네티스          노드의 전달 규칙                 API 서버 · 컨트롤러들          API 서버의 watch
  서비스 메시         파드 옆의 프록시                  설정 · 인증서를 나눠 주는 서버   설정 배포
  클라우드 (EC2)      서버가 로컬 정보로 패킷 전달       인스턴스 생성 · 규칙 변경 API   설정 전파
```

- 쿠버네티스 줄은 [reliability/54](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md)의 5절과 9절("컨트롤 플레인이 멈춰도 돌던 것은 돈다"), [58](../58-cluster-networking-overlay-pod-service-ingress/2-summary.md)이 다룬다. 메시 줄은 [reliability/50](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md), 클라우드 줄은 3절의 AWS 글과 [reliability/51](../../reliability/51-cells-stamps-and-blast-radius/2-summary.md)이 다룬다.
- 줄마다 같은 물음 셋이 성립한다. 요청을 처리하는 길이 제어 평면을 부르는가. 제어 평면이 멎으면 데이터 평면은 무엇으로 얼마나 버티는가. 제어 평면이 틀린 것을 내려 주면 누가 막는가.

## 쓰이는 자료구조·알고리즘

- **트라이(최장 접두사 매칭)** — FIB의 조회다. 데이터 평면이 패킷마다 하는 조회라 구조가 조회 속도에 맞춰져 있다. [08](../08-routing-and-longest-prefix-match/2-summary.md), [data-structure/20-radix-trie](../../data-structure/20-radix-trie/2-summary.md).
- **최단 경로(다익스트라) · 경로 선택** — 제어 평면의 계산이다. 토폴로지가 바뀔 때만 돈다. 첫 실험의 제어 평면이 다익스트라다. [algorithm/14-dijkstra](../../algorithm/14-dijkstra/2-summary.md), [13](../13-routing-protocols-ospf-bgp/2-summary.md).
- **우선순위가 있는 맞춤 표** — OpenFlow의 흐름 표는 항목을 우선순위 순으로 맞춰 보고 처음 맞는 것을 쓴다(OpenFlow 1.5.1 §2). 하드웨어에서는 흔히 TCAM으로 만든다(McKeown 외 2008 §2).
- **해시 표 + 만료 시각** — 정확히 일치하는 흐름을 캐시하는 꼴이다. 둘째 실험의 흐름 표가 `(출발, 도착)`을 키로 하는 해시 표이고 항목마다 마지막으로 맞은 시각을 둔다. [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **스냅샷 통째 교체** — 데이터 평면이 읽는 표를 한 번에 바꾼다. 읽는 쪽은 옛 표나 새 표 가운데 하나를 통째로 본다(적용 4의 `volatile` 참조).

## 적용 — 풀어나가는 법

### 1. 증상을 두 평면으로 가른다

| 증상 | 어느 평면 | 먼저 볼 곳 |
|---|---|---|
| 되던 통신은 되는데 새 경로 · 새 연결 · 새 설정만 반영되지 않는다 | 제어 평면이 멎었다 | 라우팅 데몬 · 컨트롤러의 생사, 세션 상태 |
| 라우터로 보낸 `ping`은 느리거나 빠지는데 지나가는 트래픽은 멀쩡하다 | 느린 길의 속도 제한 | 문제 아님(4절). 끝에서 끝까지의 손실을 본다 |
| 제어 평면은 "경로 있음"인데 패킷이 안 간다 | 둘이 어긋났다 | 고른 경로와 설치된 경로(`>`와 `*`), 커널의 표 |
| 링크가 끊겼는데 우회하지 않는다 | 제어 평면이 계산을 못 했다 | 재시작 중인가(3절), 이웃 관계 |
| 한 장비에서 라우팅 세션이 끊겼다 붙었다 한다 | 제어 평면 CPU가 굶는다 | 장비 자신에게 오는 트래픽의 양(장애 3) |
| 모든 장비가 동시에 같은 틀린 길로 보낸다 | 제어 평면이 틀린 표를 내렸다 | 마지막 설정 변경(장애 5) |

### 2. 명령으로 확인 — 표가 어디서 왔고 지금 무엇인가

```bash
ip route show proto bgp                 # 커널 FIB 에서 BGP 데몬이 넣은 줄만 (proto 칸으로 거른다)
ip route get 203.0.113.7                # 데이터 평면이 이 목적지에 실제로 쓰는 줄 (08, 50)
ip monitor route                        # 표가 바뀌는 순간을 본다. 바뀌는 것이 없으면 조용하다
vtysh -c 'show ip route 203.0.113.0/24' # FRR 의 RIB. 줄 머리의 > 는 고름, * 는 FIB 에 설치됨
ovs-vsctl get-fail-mode br0             # Open vSwitch: 컨트롤러와 끊기면 어떻게 할지
ovs-ofctl dump-flows br0                # 지금 흐름 표에 무엇이 있나
```

- 앞의 셋은 이 PC의 매뉴얼(ip-route(8) · ip-monitor(8))로 문법을 확인했다. 뒤의 셋은 FRR과 Open vSwitch가 깔려 있지 않아 돌리지 않았고, 각 문서의 표기를 옮겼다.
- 순서는 "데이터 평면이 실제로 무엇을 하나"가 먼저다. `ip route get`의 답이 기대와 다르면 그다음에 "누가 그 줄을 넣었나"(`proto`)를 본다.

### 3. 설계할 때 묻는 것 — 제어 평면 없이 얼마나 가나

쉬운 예부터. 분류장을 지을 때 "배차실이 정전되면 분류기는 어떻게 하나"를 먼저 정한다. 내 서비스에 대입하면 아래 물음이 된다.

1. **요청을 처리하는 길이 제어 평면을 부르는가.** 요청마다 설정 서버 · 서비스 발견 서버 · 권한 서버를 동기로 부르면, 그 서버가 데이터 평면의 일부가 된다. 부르지 않게 하려면 표를 미리 받아 로컬에 둔다(3절의 EC2).
2. **마지막 표를 어디에 갖고 있나.** 메모리에만 있으면 프로세스가 재시작할 때 제어 평면이 살아 있어야 뜬다. 디스크에도 두면 제어 평면 없이 뜬다(장애 1의 재발 방지).
3. **표가 얼마나 낡아도 되는가.** 상한을 정하고, 넘으면 경보를 낸다. 상한을 넘겼을 때 계속 쓸지 멈출지는 실험의 fail standalone과 fail secure의 선택과 같다. 가용성이 먼저면 계속 쓰고, 정책이 먼저면 멈춘다.
4. **틀린 표를 받으면 누가 막는가.** 빈 표나 평소의 절반도 안 되는 표는 "전부 지워라"라는 뜻일 수도, 제어 평면의 고장일 수도 있다. 데이터 평면이 받는 쪽에서 한 번 거른다.

### 4. 코드 — 마지막으로 받은 표로 버틴다 (Java 21)

아래는 데이터 평면 쪽 코드의 뼈대다(생성자는 줄였다). 요청을 처리하는 길(`route`)은 메모리의 스냅샷만 읽는다. 제어 평면을 부르는 것은 배경의 `refresh`뿐이다.

```java
public class LastKnownGood {
    record Snapshot(Map<String, String> routes, Instant fetchedAt) {}

    private volatile Snapshot snapshot;                       // 요청 경로는 이것만 읽는다
    private final Supplier<Map<String, String>> controlPlane;  // 느리고 실패할 수 있는 호출
    private final Duration maxStaleness;

    /** 배경 스레드가 주기적으로 부른다. 실패하면 옛 표를 그대로 둔다. */
    void refresh() {
        try {
            Map<String, String> fresh = controlPlane.get();
            if (fresh.isEmpty()) {                             // 빈 표는 "전부 지워라"가 아니라 고장으로 본다
                log.warn("refresh: empty table rejected, keeping last known good");
                return;
            }
            snapshot = new Snapshot(Map.copyOf(fresh), Instant.now());
        } catch (RuntimeException e) {
            Duration age = Duration.between(snapshot.fetchedAt(), Instant.now());
            log.warn("refresh failed, table age={}s{}", age.toSeconds(),
                    age.compareTo(maxStaleness) > 0 ? " > limit: ALERT" : "", e);
        }
    }

    /** 요청 경로. 제어 평면을 부르지 않는다. */
    String route(String tenant) {
        return snapshot.routes().get(tenant);
    }
}
```

로그를 표준 출력으로 바꾼 같은 코드에, 제어 평면을 끊고(2 · 3) 빈 표를 돌려주게(4) 해서 돌렸다.

(실험, JDK 21.0.5 temurin, 2026-12-24 — 1회)

```text
(1) cell-1
WARN refresh failed (control plane unreachable), table age=0s
(2) cell-1
WARN refresh failed (control plane unreachable), table age=1s > limit: ALERT
(3) cell-1
WARN refresh: empty table rejected, keeping last known good
(4) cell-2
```

- (2)와 (3): 제어 평면이 죽어도 요청은 같은 답을 받는다. 달라지는 것은 경보뿐이다.
- (4): 빈 표를 그대로 받았다면 `tenant-b`의 답은 `null`이 됐을 것이다.
- 이 코드는 상한을 넘겨도 옛 표를 계속 쓴다(가용성을 고른 쪽). 권한 표처럼 낡으면 위험한 표라면 상한에서 거절로 바꾼다.

## 장애 시나리오와 대처

### 1. 제어 평면이 멎었는데 몇 분 뒤에야 한꺼번에 끊긴다

- **현상**: 제어 평면 작업이 내려갔다. 처음 몇 분은 아무 일도 없다. 그 뒤 여러 곳의 연결이 동시에 사라진다.
- **보이는 형태**: 패킷 손실과 지연 급증, 일부 리전에 닿지 않음. 원인 변경과 증상 사이에 시간 차가 있어 둘을 잇기 어렵다.
- **원인**: 데이터 평면이 마지막 표로 버티는 시간에는 상한이 있다. Google Cloud의 2019-06-02 사건 보고가 이 꼴이다. 유지보수 자동화가 여러 곳의 네트워크 제어 평면 작업을 한꺼번에 내렸다. 망은 제어 평면 없이 얼마간 도는 "fail static"으로 설계돼 있었고 실제로 몇 분("several minutes")은 정상으로 돌았다. 그 뒤 해당 위치들 사이의 BGP 경로가 철회되면서 망 용량이 크게 줄었다. 복구도 길어졌다. 제어 평면의 인스턴스가 전부 내려간 곳에서는 설정 데이터가 사라져 다시 만들고 나눠 줘야 했다.
- **대처**
  - 제어 평면의 생사를 데이터 평면의 지표와 따로 감시한다. 사용자 지표가 멀쩡한 동안이 고칠 수 있는 시간이다.
  - 버티는 시간을 복구에 걸리는 시간보다 길게 잡는다. 같은 보고의 재발 방지가 "fail static으로 더 오래 가게 한다"다.
  - 제어 평면이 자기 설정을 잃지 않게 저장해 둔다. 같은 보고는 이것으로 복구 시간이 10분의 1쯤으로(by an order of magnitude) 줄어든다고 적는다.
  - 제어 평면의 사본들이 한 번의 조작으로 함께 내려가지 않게 한다([reliability/51](../../reliability/51-cells-stamps-and-blast-radius/2-summary.md)).

### 2. 재시작 중인 라우터가 낡은 표로 패킷을 삼킨다

- **현상**: 라우팅 데몬을 무중단으로 재시작했다. 그 사이에 다른 링크가 끊겼고, 일부 목적지의 트래픽이 사라진다.
- **보이는 형태**: 특정 목적지만 타임아웃. traceroute가 재시작 중인 라우터에서 끊기거나 같은 구간을 돈다. 이웃 라우터의 라우팅 표에는 그 경로가 정상으로 남아 있다.
- **원인**: graceful restart 동안 이웃은 이 라우터를 정상처럼 다루고, 이 라우터는 재시작 전의 표로 전달한다. 실험 1의 (3)과 같은 상태다. RFC 4724 §1은 재시작이 일으키는 경로 출렁임이 일시적인 블랙홀과 루프를 만들 수 있다고 적는데, 그것을 피하려고 표를 붙들면 표가 낡는 위험을 대신 진다.
- **대처**
  - Restart Time과 유예 기간을 재시작에 실제로 걸리는 시간에 맞춰 짧게 잡는다.
  - 전달 평면이 살아 있는지를 BFD로 따로 본다(3절). 죽었으면 이웃이 낡은 경로를 일찍 지운다.
  - 망이 바뀌는 작업(다른 링크의 점검)과 제어 평면 재시작을 같은 시간에 하지 않는다.

### 3. 라우터 자신에게 몰린 트래픽이 제어 평면을 굶긴다

- **현상**: 라우터의 주소로 패킷이 쏟아진다(공격이거나 잘못 설정된 감시 도구). 그 라우터를 지나던 무관한 트래픽이 끊긴다.
- **보이는 형태**: 라우팅 세션이 끊겼다 붙었다 한다. 세션이 끊길 때마다 그 이웃에게서 배운 경로가 사라졌다가 돌아온다. 전달 하드웨어의 부하는 높지 않다.
- **원인**: 장비 자신에게 온 패킷은 느린 길로 제어 평면 CPU에 올라간다(4절). RFC 6192 §1은 제어 평면의 하드웨어가 이런 부하에 압도되기 쉽다고 적는다. CPU가 그것을 처리하느라 이웃의 keepalive를 제때 처리하지 못하면 세션이 끊기고, 세션이 끊기면 경로가 거둬진다(13). 제어 평면이 굶어서 데이터 평면의 표가 비는 것이다(사슬의 뒤쪽은 해석).
- **대처**
  - 제어 평면으로 올라가는 길목에 필터와 속도 제한을 건다. 라우팅 프로토콜은 아는 이웃에게서만 받는다(RFC 6192 §3.1).
  - 제한에 걸려 버려진 수를 감시한다. RFC 6192 §4는 속도 제한기를 명시적으로 두면 그것이 동작했음을 감시 도구가 알 수 있다고 적는다.
  - 장비의 관리 주소를 바깥에서 닿지 않는 대역에 둔다.

### 4. 컨트롤러와 끊긴 스위치 — 새 연결부터 안 되다가 전부 안 된다

- **현상**: 컨트롤러가 죽었거나 컨트롤러로 가는 길이 끊겼다. 이미 맺은 연결은 되는데 새로 맺는 연결이 안 된다. 시간이 지나자 기존 연결도 끊긴다.
- **보이는 형태**: 새 연결의 타임아웃. 오래 쉬었다가 다시 쓰는 연결의 타임아웃. 스위치의 흐름 표 항목 수가 줄어든다.
- **원인**: 흐름을 패킷을 보고 나서 채우는 구성에서 table miss를 받아 줄 쪽이 없다. 항목은 만료되는데 다시 채워지지 않는다(실험 2의 5 · 6).
- **대처**
  - 끊겼을 때의 방식을 일부러 고른다. 정책이 중요하면 fail secure, 통신이 중요하면 fail standalone이다. 뒤의 것은 루프 조건을 확인한다(5절).
  - 오래 가야 하는 흐름은 미리 채워 두고 만료를 길게 잡는다. 미리 채운 표는 컨트롤러 없이도 남는다.
  - 컨트롤러를 여럿 두되, 서로 조율하게 설계된 것만 둔다(Open vSwitch 문서의 주의).

### 5. 제어 평면이 틀린 표를 내려 주고 데이터 평면은 그대로 따른다

- **현상**: 설정 변경이나 자동화의 버그로 제어 평면이 경로를 거두거나 틀린 경로를 낸다. 서버와 링크는 전부 살아 있다.
- **보이는 형태**: 장비 고장 경보는 없다. 여러 장비가 동시에 같은 틀린 동작을 한다. 바깥에서는 "그 주소로 가는 길이 없다"로 보인다.
- **원인**: 데이터 평면은 표가 옳은지 판단하지 않는다(실험 1의 3). 제어 평면이 중앙에 모일수록 틀린 결정 하나가 닿는 범위가 넓다. [53](../53-network-incidents/2-summary.md)의 Facebook 2021 사건이 이 꼴이다. 백본이 끊기자 DNS 서버들이 자기 대역의 BGP 광고를 스스로 거둬, 서버는 살아 있는데 가는 길이 사라졌다.
- **대처**
  - 변경을 한 번에 전부가 아니라 일부부터 내린다. 내리기 전에 결과로 생길 표를 지금의 표와 견준다.
  - 받는 쪽에서 거른다. 표가 통째로 비거나 크게 줄면 적용하지 않고 경보를 낸다(적용 3의 넷째).
  - 복구에 쓰는 길을 그 제어 평면이 관리하는 망 밖에 둔다(장애 1의 보고도 복구 도구가 막힌 망 때문에 늦어졌다고 적는다).

## 핵심 문장

- 데이터 평면은 패킷마다 표를 조회해 넘기고, 제어 평면은 변화가 있을 때 그 표를 만든다. 둘은 빈도 · 구현 · 실패의 꼴이 다르다.
- 제어 평면의 출력은 데이터 평면의 표다. 제어 평면이 멎어도 표는 남으므로 전달은 계속되고, 그 대신 표가 더는 바뀌지 않는다.
- 낡은 표로 가는 시간에는 상한이 필요하다. 그 사이에 망이 바뀌면 데이터 평면은 틀린 표를 충실히 따른다.
- 라우터 자신에게 온 패킷은 느린 길로 제어 평면에 올라간다. 그 길은 좁아서 필터와 속도 제한으로 지키고, 그 길의 응답으로 빠른 길의 상태를 재지 않는다.
- SDN은 제어 평면을 장비 밖으로 꺼내 표준 인터페이스로 표를 채운다. 얻는 것은 한 곳의 일관된 결정이고, 내주는 것은 컨트롤러와 끊겼을 때의 동작이다.
- 끊겼을 때 계속 전달할지(가용성) 멈출지(정책)는 미리 고르는 것이다. 고르지 않으면 기본값이 고른다.

## 관련 주제·근거

- 선행
  - [08-routing-and-longest-prefix-match](../08-routing-and-longest-prefix-match/2-summary.md) — FIB, 최장 접두사 매칭, 블랙홀.
  - [13-routing-protocols-ospf-bgp](../13-routing-protocols-ospf-bgp/2-summary.md) — 표를 채우는 프로토콜, RIB, BGP 세션과 Graceful Restart.
- 후속·연결
  - [50-network-diagnostics](../50-network-diagnostics/2-summary.md) — 중간 홉의 응답과 경로의 손실을 가르기. [53-network-incidents](../53-network-incidents/2-summary.md) — 경로를 스스로 거둔 사건. [58-cluster-networking-overlay-pod-service-ingress](../58-cluster-networking-overlay-pod-service-ingress/2-summary.md) — 클러스터에서 전달 규칙을 채우는 쪽.
  - [reliability/50-sidecar-ambassador-and-service-mesh](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md) — 메시의 두 평면. [reliability/51-cells-stamps-and-blast-radius](../../reliability/51-cells-stamps-and-blast-radius/2-summary.md) — 정적 안정성. [reliability/54-container-orchestration-and-reconciliation](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md) — 컨트롤 플레인이 멈췄을 때.
  - [distributed/08-cap-and-pacelc](../../distributed/08-cap-and-pacelc/2-summary.md) — 중앙 컨트롤러의 일관성과 분할. [distributed/36-distributed-incidents](../../distributed/36-distributed-incidents/2-summary.md) — 제어 평면의 스레드 풀이 고갈된 사건.
  - 변천사 `history/network/06-현대-네트워킹` 3절 — SDN과 OpenFlow가 나온 흐름.
- 표준
  - RFC 7426 "Software-Defined Networking (SDN): Layers and Architecture Terminology"(2015, IRTF) §2 · §3.1 · §3.3 · §3.5 <https://www.rfc-editor.org/rfc/rfc7426.html>
  - RFC 6192 "Protecting the Router Control Plane"(2011) §1 · §3.1 · §4 <https://www.rfc-editor.org/rfc/rfc6192.html>
  - RFC 3623 "Graceful OSPF Restart" §1 <https://www.rfc-editor.org/rfc/rfc3623.html> · RFC 4724 "Graceful Restart Mechanism for BGP" §1 · §3 · §4.2 <https://www.rfc-editor.org/rfc/rfc4724.html> · RFC 5880 "Bidirectional Forwarding Detection (BFD)" §2 · §4.1 <https://www.rfc-editor.org/rfc/rfc5880.html>
  - OpenFlow Switch Specification 1.5.1(ONF, 2015) §2 · §5.2 · §5.4 · §6.3.5 · §6.5 <https://opennetworking.org/wp-content/uploads/2014/10/openflow-switch-v1.5.1.pdf>
- 논문 · 사건 보고 · 사업자의 글
  - McKeown 외, "OpenFlow: Enabling Innovation in Campus Networks"(2008-03-14) §2 — 흐름 표, 기본 동작 셋, 첫 패킷을 컨트롤러로.
  - Google Cloud Networking Incident #19009(2019-06-02) <https://status.cloud.google.com/incident/cloud-networking/19009>
  - AWS Builders' Library, "Static stability using Availability Zones"(2019-12-05) <https://aws.amazon.com/builders-library/static-stability-using-availability-zones/>
- 구현의 문서 · 소스(2026-12-24에 받은 것)
  - FRR 문서 "About FRR" <https://github.com/FRRouting/frr/blob/master/doc/user/about.rst> · "Zebra"(`-r` · `-K` · `show ip route`의 `>` · `*`) <https://github.com/FRRouting/frr/blob/master/doc/user/zebra.rst>
  - 리눅스 `include/uapi/linux/rtnetlink.h`(`RTPROT_*`) <https://github.com/torvalds/linux/blob/master/include/uapi/linux/rtnetlink.h> · `Documentation/networking/openvswitch.rst` <https://github.com/torvalds/linux/blob/master/Documentation/networking/openvswitch.rst> · rtnetlink(7) · ip-route(8) · ip-monitor(8)(이 PC의 매뉴얼)
  - Open vSwitch `vswitchd/vswitch.xml`(`fail_mode`) <https://github.com/openvswitch/ovs/blob/main/vswitchd/vswitch.xml> · ovs-vsctl(8) `get-fail-mode` · ovs-ofctl(8) `dump-flows` <https://github.com/openvswitch/ovs/tree/main/utilities>
- 교재
  - Kurose · Ross, 『Computer Networking: A Top-Down Approach』 4장(데이터 평면) · 5장(제어 평면) [?] — 장 번호는 확인하지 못했다.
- 실험 목록
  - 이 PC의 커널 라우팅 표에서 `proto` 칸을 셈 — iproute2 6.1.0, Linux 7.0.0(2026-12-24).
  - 라우터 넷의 모형에서 제어 평면을 끄고 링크를 끊음 — Python 3.12.3, 3회 같은 출력(2026-12-24).
  - 스위치와 컨트롤러를 두 프로세스로 띄우고 컨트롤러를 `SIGKILL`로 죽임 — Python 3.12.3 · 루프백, fail secure 5회 · fail standalone 3회 각각 같은 출력. 시간은 8회의 범위(2026-12-24).
  - 마지막 표로 버티는 Java 코드 — JDK 21.0.5, 1회(2026-12-24).
  - 돌리지 않은 것: 실제 라우팅 데몬(FRR)과 커널 FIB 사이의 설치 · 유지, graceful restart, BFD, 제어 평면 보호 필터, OpenFlow 스위치와 Open vSwitch. 망 네임스페이스를 만들 권한이 없었다. 이 부분은 표준과 구현의 문서 · 소스에서 옮겼다.
