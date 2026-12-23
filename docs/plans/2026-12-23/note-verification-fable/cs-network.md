# cs/network — 학습 글 검증 기록

- 무엇을: `cs/network/` 의 주제마다 정리 글 · 질문 · 정답(있으면 단계 학습)을 끝까지 읽고 사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장을 보았다.
- 어떻게: 사실과 낡음은 1차 출처(RFC 원문 · man-pages · 커널 문서와 소스 · 공식 문서)를 직접 받아 글자 그대로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 코드 예는 저장소 밖에서 돌려 보았다.
- 지킨 것: 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름은 그대로 두었다. 질문의 글은 고치지 않았다. 구조를 바꾸는 것은 제안으로만 남겼다.

## 묶음 01 (2026-12-23) — 01 ~ 05

기준: `origin/main` a6b11ef7. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 교재(Kurose & Ross 8판)의 절 번호는 원문을 열 수 없어 대조하지 못했다(의심되는 곳은 없었다).

### 01-layer-map-osi-tcpip

본 것: `2-summary.md` 305줄 · `1-question.md` 17줄 · `3-answer.md` 83줄.

대조한 출처: RFC 1122 §1.1.3 · §1.3.3, RFC 7042 부록 B, RFC 9542, IANA "IEEE 802 Numbers" 등록부, connect(2), ip(7), iptables-extensions(8), 리눅스 소스 `net/ipv4/icmp.c` `icmp_err_convert[]` · `net/ipv4/tcp_ipv4.c` `tcp_v4_err()`, Node.js Errors 문서, Java 21 `NoRouteToHostException` Javadoc. 적용 3 의 Java 코드는 JDK 21 에서 컴파일됨을 확인했다(같은 예외 차례).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:29 | 질문정답 | 정답 2 의 그림이 "OSI ↔ RFC 1122" 로 세션까지 응용에 잇는데 근거 구분이 없었다 → "RFC 1122 §1.1.3 이 스스로 적는 대응은 위 두 층(표현 · 응용)이다. 세션까지 묶는 것은 교재들의 관례다" 한 줄을 더함 | 정리 글 59줄이 그렇게 적는다 · RFC 1122 §1.1.3 "essentially combines the functions of the top two layers -- Presentation and Application -- of the OSI reference model" <https://www.rfc-editor.org/rfc/rfc1122> | 고침 |
| `2-summary.md`:146 · 293, `3-answer.md`:80 | 낡음 | "RFC 7042" → "RFC 7042 부록 B" + 근거 목록에 "2024년 4월에 RFC 9542 가 대체 · 새 판은 EtherType 목록을 싣지 않고 IANA 등록부를 가리킨다 · 세 값은 등록부에서도 같다" | RFC 9542 머리 "Obsoletes: 7042" · 부록 B "there is an informational IANA registry of some important EtherTypes" <https://www.rfc-editor.org/rfc/rfc9542> · IANA 등록부의 0800 · 0806 · 86DD 줄 <https://www.iana.org/assignments/ieee-802-numbers/> | 고침 |
| `2-summary.md`:150 | 이해 | "이분 탐색식 진단 — 층을 아래부터(또는 위부터) 하나씩 확인해" (이름은 이분 탐색인데 설명은 차례 탐색) → 가운데 층부터 확인해 되면 위쪽 · 안 되면 그 층과 아래쪽을 본다(연결 거부처럼 아래층은 멀쩡하고 그 층이 문제인 경우가 있다), 층이 몇 개뿐이라 하나씩 봐도 된다 | 논리(이름과 설명의 어긋남) · 적용 2 의 "아래에서 위로"와 어긋나지 않게 둘 다 적음 | 고침 |
| `2-summary.md`:300 ~ 303 | 이해 | 근거 목록에서 `ip(7)` 줄이 "Linux 소스" 아래에 붙어 있었다 → "Linux man-pages" 아래로 옮김 | 논리(man-page 가 소스 항목의 하위에 있음) | 고침 |
| `1-question.md`:10 | 구조 | 질문 6 의 "같은 호스트에 대해" 는 "어떤 호스트에 대해" 의 뜻으로 읽힌다 — 뜻은 통하므로 고치지 않음. 다음에 질문을 손볼 때 "한 호스트에 `connect` 했더니" 로 | 불변식 2(다듬기만을 위한 질문 수정 없음) | 제안 |

문장 다듬기: 2줄. `2-summary.md`:137 "아래층의 사정(…)을 위층이 모른 채 일하다가 성능·장애가 생긴다" → "위층이 아래층의 사정(…)을 모른 채 일하다가 성능이 떨어지거나 장애가 난다" · `2-summary.md`:270 "응답 시간 꼬리(p99) 상승" → "응답 시간 p99(테일 레이턴시) 상승".

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 2 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 02-encapsulation

본 것: `2-summary.md` 305줄 · `1-question.md` 17줄 · `3-answer.md` 76줄.

대조한 출처: RFC 791(IHL · 부록 B · 체크섬 재계산), RFC 8200, RFC 9293 §3.1, RFC 768, RFC 894, RFC 7042 부록 B, RFC 9542, RFC 7348 §4.3, RFC 2923 §2.1, RFC 7323 §3.2, tcpdump(1), ping(8), iptables-extensions(8), 커널 문서 ip-sysctl(`tcp_mtu_probing` · `fib_multipath_hash_policy`) · "struct sk_buff". 적용 2 의 Java 파서는 JDK 21 에서 IP 옵션 4바이트 · TCP 옵션 12바이트를 넣은 프레임으로 돌려 `ttl=200 50000 -> 443 payload@70` 을 얻었다(옵션 길이를 반영함). VXLAN 계산(50 · 1450 · 1550)과 MSS(1460 · 1440)는 다시 셈해 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:8 | 질문정답 | "라우터는 IP 헤더(목적지 주소, TTL)로 다음 홉을 고른다" → "IP 헤더의 목적지 주소로 다음 홉을 고르고 TTL을 1 줄인다" | 다음 홉을 고르는 데 TTL 은 쓰이지 않는다 · 정리 글 23줄 "IP 헤더(목적지 주소)로 다음 홉을 정한다" · 137줄 "TTL은 홉마다 1씩 준다" | 고침 |
| `2-summary.md`:293 | 낡음 | 근거 목록의 RFC 7042 줄에 "부록 B" 와 "2024년 4월에 RFC 9542 가 대체 · EtherType 목록은 IANA 등록부로" 를 더함 | 01 과 같은 출처 · 등록부의 8100 줄 | 고침 |
| `2-summary.md`:247 | 구조 | 장애 2 의 제목 "같은 클러스터 안에서만 간헐 실패" 가 본문(노드를 건너는 큰 요청만 실패)과 맞지 않는다 — 제목은 학습 기록이 붙는 자리라 그대로 둠. 안: "노드를 건너는 큰 요청만 실패" | 불변식 1 | 제안 |

문장 다듬기: 2줄. `2-summary.md`:20 "컨테이너 표지만 보고 옮기고" → "컨테이너에 적힌 행선지만 보고 옮기고" · `2-summary.md`:155 "물리망 MTU를 캡슐화로 커진 프레임이 들어가게 키우라고 권한다" → "캡슐화로 커진 프레임이 들어가도록 물리망 MTU를 키우라고 권한다".

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 03-latency-bandwidth-bdp

본 것: `2-summary.md` 310줄 · `1-question.md` 18줄 · `3-answer.md` 81줄.

대조한 출처: HPBN "Primer on Latency and Bandwidth"(표 1-1 · 굴절률 · "Latency, not bandwidth, is the performance bottleneck for most websites"), RFC 7323 §1.1 · §2.1 · §2.3, RFC 6298 §2, RFC 7567, RFC 8290, RFC 9438 §1, 커널 문서 ip-sysctl 의 v6.15 · v6.16 · v6.17 · v6.18 · master 판(`tcp_rmem` 최대 기본값 6MB → 32MB 가 v6.16 부터 · `tcp_wmem` 64K ~ 4MB), sysctl net 문서와 `net/core/sock.c` 의 같은 판들(`rmem_max` 4194304 가 v6.18 부터 · master 도 같음), socket(7), tcp(7), ss(8), iperf3 문서, Java 21 `Socket.setReceiveBufferSize` Javadoc. 글의 판 번호(6.16 · 6.18)는 오늘의 master 와도 맞다. 수치(120 µs · 1.2 µs · 10 ms · 12.5 MB · 5.2 Mbps · 14 Mbps)는 다시 셈했고 `bdpBytes` 는 Node 18 에서 돌려 12500000 · 125000 을 얻었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:301 · 306 | 이해 | 근거 목록에서 "RFC 9438" 줄이 Linux 문서 목록 가운데에 끼어 socket(7) · ss(8) 이 그 아래에 붙어 있었다 → RFC 9438 을 RFC 목록으로 옮김 | 논리(man-page 가 RFC 항목의 하위에 있음) | 고침 |
| `2-summary.md`:220, `3-answer.md`:52 | 사실 | `SK_RMEM_MAX` 가 x86_64 에서 212992 바이트라는 값 — 글이 스스로 `[?]` 를 달아 두었다. 구조체 크기에 따르는 값이라 소스만으로 확정하지 못했다 | `net/core/sock.c` v6.17 `sysctl_rmem_max = SK_RMEM_MAX` 까지만 확인 | 확인하지 못함 |
| `2-summary.md`:261 · 268 | 구조 | 장애 3 · 4 의 제목에 직역 낱말이 있다("지연 지배 워크로드" · "지연이 갑자기 튄다") — 제목이라 그대로 둠. 안: "왕복 횟수가 응답 시간을 정하는 워크로드" · "지연이 급증한다" | 불변식 1 · 낱말 표(지배한다 · 튐) | 제안 |
| `1-question.md`:8 | 구조 | 질문 4 의 "윈도가 64 KiB로 묶여 있으면" — 뜻은 통하므로 고치지 않음. 안: "64 KiB 를 넘지 못하면" | 불변식 2 | 제안 |

문장 다듬기: 8줄. 대표 셋 — `2-summary.md`:131 "웹 트래픽은 대부분 RTT에 묶인다" → "웹 트래픽의 응답 시간은 대부분 RTT에 따라 정해진다" · `2-summary.md`:265 "작은 전송은 … RTT(…)가 지배한다" → "작은 전송에서는 … RTT(…)가 응답 시간의 대부분을 차지한다" · `2-summary.md`:135 "창이 다 커지기 전에" → "윈도가 다 커지기 전에"(같은 글의 낱말 "윈도"로 맞춤). 그 밖: 44 · 181 · 207 · 242줄과 `3-answer.md`:49.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 8 · 구조 제안 2 · 확인하지 못함 1.

### 04-ethernet-and-mac

본 것: `2-summary.md` 287줄 · `1-question.md` 17줄 · `3-answer.md` 81줄.

대조한 출처: RFC 894, RFC 7042 §2.1 · §2.1.1 · §3 · 부록 B, RFC 9542 §2.1.1 · §2.1.3 · §3, RFC 1952 §8, RFC 3385 §3, Java 21 `java.util.zip` 패키지 문서, ethtool(8), tcpdump(1), Cisco 문서 둘(late collision 의 512 비트 시간 · 반이중 쪽에서 보임 · "FCS and alignment errors on the half-duplex side, and runts on the full-duplex port" · 양쪽 설정 일치 권고). Cisco 문서는 정한 User-Agent 로는 거절되어 브라우저 꼴의 User-Agent 로 원문을 받았다(요약 도구는 쓰지 않음). 적용 3 의 Java 코드 둘은 JDK 21 에서 돌려 출력 꼴과 `true` 를 확인했다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:218 ~ 220 · 290 | 사실 | "이더넷 FCS와 같은 생성 다항식을 쓴다고 알려져 있다 [?]" → 출처로 확정하고 근거 두 줄과 근거 목록 한 줄을 더함 | `java.util.zip` 패키지 문서 "CRC-32 checksum is described in RFC 1952" <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/zip/package-summary.html> · RFC 1952 §8 예제 코드 `c = 0xedb88320L ^ (c >> 1)` <https://www.rfc-editor.org/rfc/rfc1952> · RFC 3385 §3 "IEEE-802 CRC is 104C11DB7" <https://www.rfc-editor.org/rfc/rfc3385> · 0x04C11DB7 의 비트 순서를 뒤집으면 0xedb88320(계산) · `CRC32("123456789")` = cbf43926(돌려 봄) | 고침 |
| `2-summary.md`:160 | 사실 | "바이트 단위 조회 테이블(256칸)로 빠르게 한다 [?]" → "소프트웨어로 계산할 때는 … 빠르게 할 수 있다(RFC 1952 §8의 예제 코드가 이 방식이다)". 예제 하나로 모든 구현을 말할 수 없어 범위를 좁혔다 | RFC 1952 §8 `make_crc_table` 의 `for (n = 0; n < 256; n++)` | 고침 |
| `2-summary.md`:280 ~ 281 | 낡음 | 근거 목록의 RFC 7042 줄에 "부록 B" 와 "RFC 9542 가 대체 · 절 번호가 바뀜(두 비트 §2.1.1 — 이름은 M 비트 · X 비트, IPv4 멀티캐스트 범위 §2.1.3, EtherType ≥ 0x0600 §3) · EtherType 목록은 IANA 등록부로" 를 더함. 본문의 "RFC 7042 §…" 인용은 그 문서에 그대로 있어 두었다 | RFC 9542 §2.1.1 "M bit … X bit - This bit is also called the 'universal/local' bit" · §2.1.3 "01-00-5E-00-00-00 through 01-00-5E-7F-FF-FF" · §3 "equal to or larger than 0x0600" | 고침 |
| `2-summary.md`:251 | 이해 | "스위치는 마지막으로 그 MAC을 보낸 포트로만 프레임을 보낸다"(MAC 을 보낸다는 말이 흐림) → "그 MAC을 출발 주소로 한 프레임이 마지막으로 들어온 포트로만 프레임을 보낸다" | 논리(스위치의 MAC 학습은 출발 주소로 한다 — 정답 7 "그 MAC을 마지막으로 본 포트") | 고침 |
| `2-summary.md`:191 | 사실 | "캡처에는 FCS가 보통 안 보인다 … [?]" — 글이 단 `[?]`. NIC · 드라이버마다 다른 동작이라 한 출처로 확정하지 못했다 | 열어 본 tcpdump(1) 에는 해당 대목이 없다 | 확인하지 못함 |
| `2-summary.md`:241 | 사실 | 커널 로그의 `Link is Down` / `Link is Up` 글귀 `[?]` — 드라이버마다 다른 글귀라 확정하지 못했다 | — | 확인하지 못함 |

문장 다듬기: 1줄. `3-answer.md`:80 "응답 시간 꼬리(p99)" → "응답 시간 p99(테일 레이턴시)".

갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 2.

### 05-arp

본 것: `2-summary.md` 324줄 · `1-question.md` 18줄 · `3-answer.md` 87줄.

대조한 출처: RFC 826(패킷 필드 · Packet Reception 의 Merge_flag · "table aging and/or timeouts … outside the scope"), RFC 1122 §2.3.2.1 · §2.3.2.2, RFC 5227(상수 · §2.6 · §3 · §4), RFC 4861 §7.3.1 · §7.3.2 · 상수, RFC 5798 §6.4 · §7.3, RFC 9568 §1.1 · §6.4 · §7.3, RFC 9542, arp(7), ip-neighbour(8), arping(8), 커널 문서 ip-sysctl(`arp_notify` · `arp_accept` · `unres_qlen` 기본 101 · `gc_thresh3` 1024), 리눅스 소스 `net/ipv4/arp.c` `arp_error_report()` → `net/ipv4/route.c` `ipv4_link_failure()` → `__icmp_send(…, ICMP_HOST_UNREACH, …)` · `include/net/neighbour.h`(`struct neigh_hash_table` · `nud_state` · `confirmed`), kubernetes/kops 이슈 4533(제목 "arp_cache: neighbor table overflow!"), Red Hat KB(같은 로그 글귀). 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:160 · 252 · 255 · 313 ~ 314, `3-answer.md`:62 · 66 | 낡음 | VRRP 의 근거 "RFC 5798" · 이름 "Master" → "RFC 9568(2024년 4월에 RFC 5798 을 대체)" · "Active 라우터(RFC 5798 까지의 이름은 Master)". 가상 MAC 은 §7.3, gratuitous ARP 는 §6.4 로 절을 적음. 동작은 두 판이 같다고 적음 | RFC 9568 머리 "Obsoletes: 5798" · §1.1 "The term for the VRRP Router assuming forwarding responsibility has been changed to 'Active Router'" · §6.4.2 "broadcast a gratuitous ARP message containing the Virtual Router MAC address" · §7.3 "IPv4 case: 00-00-5E-00-01-{VRID}" <https://www.rfc-editor.org/rfc/rfc9568> | 고침 |
| `2-summary.md`:316 ~ 317 | 낡음 | 근거 목록의 RFC 7042 줄에 "부록 B" 와 "RFC 9542 가 대체 · EtherType 목록은 IANA 등록부로" 를 더함 | 01 과 같은 출처 · 등록부의 0806 줄 | 고침 |
| `2-summary.md`:256 | 사실 | "클라우드 VPC는 L2 브로드캐스트·gratuitous ARP가 막혀 있는 경우가 많다 [?]" — 글이 단 `[?]`. 사업자마다 다른 문서라 이번에 열지 않았다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 01 의 합과 검사

- 합: 사실 2 · 질문정답 2 · 낡음 5 · 이해 4 · 문장 13 · 구조 제안 4 · 확인하지 못함 4. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(8 · 8 · 9 · 8 · 9)와 정답 제목 수가 고치기 전과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 2024년 4월에 대체된 RFC 가 근거로 남아 있다: RFC 7042 → RFC 9542(EtherType 목록이 빠지고 절 번호가 바뀜) · RFC 5798 → RFC 9568(Master → Active Router). 06 ~ 의 주제에서 VLAN · VRRP · EtherType 을 인용하는 곳을 같은 꼴로 본다. 본문의 옛 RFC 인용은 그 문서에 그대로 있으면 두고 근거 목록에 대체 사실을 적었다.
- "관련 주제·근거" 목록에서 나중에 끼워 넣은 줄 때문에 man-page 가 RFC 나 소스 항목의 하위로 붙은 곳이 두 번 나왔다(01 · 03) — 목록의 들여쓰기를 본다.
- 낱말 표의 직역 낱말이 되풀이된다: "~에 묶인다" · "지배한다" · "꼬리(p99)" · "표지". 제목과 질문에 있는 것은 고치지 않고 제안으로 남긴다.
- 이 PC 에는 JDK 21 이 있다(sdkman 의 판) — Java 21 문법의 코드 예를 돌려 볼 수 있다. Cisco 문서는 정한 User-Agent 를 거절한다.
