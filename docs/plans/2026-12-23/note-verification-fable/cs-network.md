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

## 묶음 02 (2026-12-23) — 06 ~ 10

기준: `origin/main` a6b11ef7(묶음 01 의 커밋 위에서 이어 함). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 교재(Kurose & Ross 8판)의 절 번호와 IEEE 802.1Q · 802.1D 원문은 열 수 없어 대조하지 못했다(글이 스스로 그렇게 적은 곳은 그대로 두었다). 질문의 글은 한 곳도 고치지 않았다.

### 06-switching-and-vlan

본 것: `2-summary.md` 354줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

대조한 출처: 커널 문서 "Ethernet Bridging" 과 그 문서가 끌어다 싣는 `include/uapi/linux/if_link.h` 의 주석(에이징 `300 * USER_HZ` · STP 기본 0 · forward_delay 15 · hello 2 · max_age 20 · VLAN 필터링 기본 0 · `0x8100(802.1Q) or 0x88A8(802.1AD)` · 기본 PVID 1 과 0 의 뜻 · "802.1D-2004 removed the original Spanning Tree Protocol" · `mstpd`), bridge(8)(STP 포트 상태 0 ~ 4 · `bcast_flood`), ip-link(8), pcap-filter(7)(`stp`), 리눅스 소스 `net/bridge/br_vlan.c` `nbp_vlan_init()` · `net/bridge/br_private.h`(`fdb_hash_tbl` · `net_bridge_fdb_key`), Cisco Catalyst 9200 문서 둘(기본 우선순위 32768 · "lowest MAC address" · PortFast "bypassing the listening and learning states" · BPDU guard "error-disabled state"), Cisco "Unicast Flooding in Switched Campus Networks", RFC 1812 §5.3.1, IANA "IEEE 802 Numbers" 등록부(88CC). Cisco 문서는 정한 User-Agent 로는 거절되어 브라우저 꼴의 머리말로 원문을 받았다(요약 도구는 쓰지 않음). 적용 1 의 TypeScript 는 `tsc --strict` 로 컴파일해 Node 18 에서 돌렸다 — 빈 테이블에서 A→B 는 플러딩, B→A 는 포워딩, 에이징 뒤 다시 플러딩, 같은 포트는 필터링이고, 스위치 둘을 링크 둘로 이으면 브로드캐스트 한 개가 천 번을 넘겨도 끝나지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:302, `3-answer.md`:77 | 질문정답 | 정답 9 의 둘째 원인("비대칭 트래픽이라 목적지가 계속 잊힌다 [?]")이 정리 글의 장애 2 에 없었다 → 정리 글의 원인에 "가는 길과 오는 길이 다르면(비대칭 라우팅) 스위치가 그 MAC 을 출발지로 한 프레임을 꾸준히 받지 못해, 배운 항목이 에이징으로 지워지고 플러딩이 되풀이된다" 를 더하고 정답의 `[?]` 를 근거로 바꿈 | Cisco "Unicast Flooding in Switched Campus Networks" Cause 1 "Since the switch is not receiving traffic constantly, this forwarding entry will eventually age out and flooding will resume" <https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6000-series-switches/23563-143.html> | 고침 |
| `2-summary.md`:304 · 355 | 사실 | "포트당 학습 MAC 수를 제한한다(port security 류) [?]" → `[?]` 를 근거로 바꾸고 근거 목록에 한 줄 더함 | 같은 문서 Cause 3 "Such attacks can be prevented by limiting the number of MAC addresses learned on untrusted ports by using the port security feature" | 고침 |
| `2-summary.md`:200 | 이해 | "MST 와 이름은 같지만 목적이 다르다. 같은 '사이클 없는 부분 그래프'라는 점만 공통이다" → "이름이 비슷하지만 … 라는 점만 같다" | 논리(스패닝 트리와 최소 스패닝 트리는 같은 이름이 아니다) | 고침 |
| `2-summary.md`:266 | 이해 | 명령의 주석 "LLDP·STP BPDU" 에서 LLDP 가 풀이 없이 나옴 → "LLDP(이웃 장비에 자기를 알리는 프로토콜, EtherType 0x88CC)" | IANA 등록부 "88CC … IEEE Std 802.1AB - Link Layer Discovery Protocol (LLDP)" <https://www.iana.org/assignments/ieee-802-numbers/> | 고침 |
| `2-summary.md`:295 | 구조 | 장애 2 의 제목 "스위치 테이블이 가득 차서 유니캐스트가 플러딩된다" 가 이제 본문(테이블 넘침 + 비대칭 경로)보다 좁다 — 제목이라 그대로 둠. 안: "유니캐스트가 플러딩된다 — 테이블 넘침 · 비대칭 경로" | 불변식 1 | 제안 |
| `2-summary.md`:203 | 사실 | "실제 장비 구현은 다양하다 [?]" — 글이 단 `[?]`. 장비마다 다른 구현이라 한 출처로 확정하지 못했다 | — | 확인하지 못함 |
| `2-summary.md`:287 | 사실 | 스위치 로그의 MAC flapping 경고 `[?]` — 벤더마다 다른 글귀라 이번에 열지 않았다 | — | 확인하지 못함 |
| `2-summary.md`:292 | 사실 | storm control `[?]` — 벤더 문서를 열지 않았다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 3.

### 07-ip-addressing-cidr

본 것: `2-summary.md` 323줄 · `1-question.md` 18줄 · `3-answer.md` 87줄.

대조한 출처: RFC 4632 §3.1 · §4, RFC 1918 §3, RFC 6598, RFC 6888 §2, RFC 3927 §2.1, RFC 6890(0.0.0.0/8 의 Source True · Destination False, 문서용 대역 둘), RFC 3021, RFC 4291 §2 · §2.2 · §2.4 · §2.5.1 · §2.5.5.2, RFC 4193, AWS 문서 넷("Subnet CIDR blocks" 의 예약 다섯 · `/28` ~ `/16` · `100.68.0.18/18` → `100.68.0.0/18` · `/25` 둘로 나누는 예, "How VPC peering connections work" 의 "Overlapping CIDR blocks", EC2 API "Error codes" 의 `InsufficientFreeAddressesInSubnet` 글귀, "Access instance metadata"), Docker "Networking overview"(기본 풀이 `172.17.0.0/16` 부터) · "Bridge network driver"(`bip` · `fixed-cidr`), Node.js `net.BlockList` 문서("IPv6 notation for IPv4 addresses works" · v15.0.0, v14.18.0), 리눅스 소스 `net/ipv4/route.c` `ip_route_output_key_hash_rcu()`. 적용 1 의 Java 는 JDK 21 에서 돌려 `true`(겹침) · `10.1.2.3/16` → 망 주소 정규화 · 나란한 `/25` 둘은 겹치지 않음 · `172.20.1.1` 포함과 `172.32.0.1` 불포함을 얻었다. 적용 2 의 Node 코드는 Node 18 에서 돌려 주석대로 `true` · `true` 가 나왔다. 계산(`10.20.30.200/26` · `203.0.112.0/22`)은 다시 셈해 맞았다. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:262 · 322 | 사실 | `bip` 와 `default-address-pools` 의 근거가 둘 다 "(Docker bridge 문서)" 였다 → "`bip` 는 'Bridge network driver', `default-address-pools` 는 'Networking overview'" 로 나누고 근거 목록의 줄에도 적음 | "Bridge network driver" 원문에는 `default-address-pools` 가 없고(`bip` · `fixed-cidr` 만) "Networking overview" 의 "Automatic subnet allocation" 에 "These pools can be configured in /etc/docker/daemon.json" 이 있다 <https://docs.docker.com/engine/network/> | 고침 |
| `2-summary.md`:124 · 309 | 이해 | 표의 "통신사 CGN용" 에서 CGN 이 풀이 없이 나옴 → 표 아래에 용어 풀이 한 줄과 근거 목록 한 줄을 더함 | RFC 6888 §2 "Carrier-Grade NAT (CGN): A NAT-based logical function used to share the same IPv4 address among several subscribers. A CGN is not managed by the subscribers" <https://www.rfc-editor.org/rfc/rfc6888> · RFC 6598 초록 "to number the interfaces that connect CGN devices to Customer Premises Equipment (CPE)" <https://www.rfc-editor.org/rfc/rfc6598> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 08-routing-and-longest-prefix-match

본 것: `2-summary.md` 337줄 · `1-question.md` 19줄 · `3-answer.md` 85줄.

대조한 출처: RFC 1812 §5.2.4.3(Basic Match · Longest Match 와 그 뒤의 규칙) · §5.2.4.4 · §5.2.7.1 · §5.3.1, RFC 1122 §3.3.1.1, RFC 3704 §2.2 · §2.4, ip-route(8)(`unreachable` · `blackhole` · `prohibit` 의 에러 · "routes with lower values are preferred"), connect(2), 커널 문서 ip-sysctl(`ip_default_ttl` 64 · `rp_filter` 0/1/2 와 "some distributions enable it in startup scripts") · "LC-trie implementation notes"(경로 압축 · 레벨 압축 · backtrack), 리눅스 소스 `net/ipv4/route.c`(`ip_error()` 의 `IN_DEV_FORWARD` 갈래) · `net/ipv4/icmp.c` `icmp_err_convert[]` · `net/ipv4/arp.c`, OpenJDK `Net.c`(`EHOSTUNREACH` → `NoRouteToHostException` · `EACCES` → `BindException` · 그 밖은 `SocketException`), AWS "How route priority works"(`10.10.2.15/32 has priority over 10.10.2.0/24`). 적용 1 의 TypeScript 는 모듈로 컴파일해 Node 18 에서 돌려 `r3` · `r2` · `r1` · `isp` 를 얻었다(질문 1 의 네 답과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:237 | 사실 | `EHOSTUNREACH` 의 세 원인에 붙은 `[?]` → 근거(ip-route(8) · `icmp_err_convert[]` · `arp_error_report()` → `ipv4_link_failure()`)로 바꿈 | ip-route(8) "unreachable … The local senders get an EHOSTUNREACH error" <https://man7.org/linux/man-pages/man8/ip-route.8.html> · `net/ipv4/icmp.c` `.errno = EHOSTUNREACH, /* ICMP_HOST_UNREACH */` · ARP 실패의 길은 묶음 01 의 05 에서 대조한 것과 같다 | 고침 |
| `2-summary.md`:65 | 사실 | "RFC 1812 §5.2.4.3의 예를 그대로 옮긴다" → "Basic Match 와 Longest Match 에서 든 예를 한 표에 모았다". 원문은 두 규칙에 나눠 든 예이고 표 하나가 아니다 | RFC 1812 §5.2.4.3 (1) "would discard a route to net 128.12.0.0/16 but would retain any routes to the network prefixes 10.0.0.0/8 and 10.144.0.0/16, and any default routes" · (2) "10.144.2.0/24, 10.144.0.0/16, and 10.0.0.0/8" <https://www.rfc-editor.org/rfc/rfc1812> | 고침 |
| `2-summary.md`:160 | 이해 | "리눅스 FIB" 의 FIB 가 풀이 없이 나옴(질문 6 도 이 낱말을 쓴다) → 용어 풀이 한 줄 | RFC 1812 §5.2.4.3 "examine the entries in the router's Forwarding Information Base (FIB) and select the best route" | 고침 |
| `3-answer.md`:46 | 이해 | "한 조회가 보는 노드는 경로 하나만큼(최대 32개)이다" — "경로"가 라우팅 경로인지 트리의 길인지 흐림 → "뿌리에서 내려가는 한 줄기뿐이다(최대 32단계)" | 논리 · 정리 글 157줄 "조회 비용은 … 주소 길이에 비례한다" | 고침 |
| `2-summary.md`:173 | 구조 | 적용 1 의 `class Node` 는 파일을 모듈이 아닌 스크립트로 컴파일하면 DOM 의 `Node` 와 이름이 겹쳐 오류가 난다(모듈로는 컴파일되고 결과도 맞다). 안: `TrieNode` 로 바꾸거나 "모듈 파일로 둔다"를 한 줄 적는다 | 돌려 봄(`tsc --strict`: 스크립트 꼴 TS2300 · 모듈 꼴 통과) | 제안 |
| `2-summary.md`:313 | 구조 | 근거 목록의 "(커리큘럼 선행 표기 `data-structure/13-radix-trie`는 현재 20번 노트다)" 는 지식의 근거가 아니라 진행 기록이다. 안: 이 괄호를 뺀다 | `cs/README.md` §1(cs 문서에는 지식의 근거만) | 제안 |
| `2-summary.md`:164 | 사실 | TCAM `[?]` — 글이 단 `[?]`. 1차 출처를 이번에 열지 않았다 | — | 확인하지 못함 |
| `2-summary.md`:285 | 사실 | 방화벽 로그의 글귀 `[?]` — 제품마다 다른 글귀다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### 09-icmp-ping-traceroute

본 것: `2-summary.md` 305줄 · `1-question.md` 18줄 · `3-answer.md` 88줄.

대조한 출처: RFC 792, RFC 1122 §3.2.2 · §3.2.2.6, RFC 1812 §4.3.2.3 · §4.3.2.4 · §4.3.2.8 · §5.3.1, RFC 9293 §3.9.2.2(MUST-54 ~ 56 · SHLD-25 · 26 · "widespread implementation behavior that treats soft errors as hard errors during connection establishment"), RFC 6633, RFC 4443, RFC 4890 §4.3.1, ping(8), traceroute(8)(33434 · 3 probe · 30홉 · `-T` 의 half-open · `!H` `!N` `!X` `!F`), tracepath(8), icmp(7)(`icmp_ratelimit` 1000 · `ping_group_range` "1 0"), 커널 문서 ip-sysctl 의 v6.15 ~ v6.19 · v7.0 · v7.1 · v7.4 · master 판, 리눅스 커밋 64db5933c7ad, Java 21 `InetAddress.isReachable` Javadoc, OpenJDK `Inet4AddressImpl.c` `tcp_ping4()`(`connect_rv == 0 || errno == ECONNREFUSED`), AWS "Network MTU"("a network access control list entry that denies ICMP traffic"). 적용 3 의 Java 조각은 JDK 21 에서 컴파일해 돌렸다. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:162 · 301 | 낡음 | "`icmp_msgs_per_sec`(기본 10000) … `icmp_msgs_burst`(기본 10000)" 가 판을 적지 않았다 → "기본값은 리눅스 7.1부터 둘 다 10000이다. 7.0까지는 1000과 50이었다" | ip-sysctl.rst v7.0 "Default: 1000" · "Default: 50" · v7.1 과 master "Default: 10000" 둘 <https://docs.kernel.org/networking/ip-sysctl.html> · 커밋 "icmp: increase net.ipv4.icmp_msgs_{per_sec,burst}" "This patch sets both sysctls to 10000" <https://github.com/torvalds/linux/commit/64db5933c7ad> · 7.0 커널의 호스트에서 `sysctl` 로 1000 · 50 을 봄 | 고침 |
| `2-summary.md`:48 | 이해 | "라우터는 터널링 때문에 이것으로는 부족하다고 보고, … 담아야 한다" — 부족하다고 보는 주체가 라우터로 읽힘 → "RFC 1812는 터널링 때문에 8바이트로는 부족하다고 본다. 그래서 라우터는 … 원래 패킷을 가능한 한 많이 담아야 한다" | RFC 1812 §4.3.2.3 "This is no longer adequate, due to the use of IP-in-IP tunneling and other technologies. Therefore, the ICMP datagram SHOULD contain as much of the original datagram as possible" | 고침 |
| `2-summary.md`:103 | 이해 | 본문에서 처음 나오는 PMTUD 에 풀이가 없었다 → "PMTUD(경로 MTU 탐색)" | 10 의 정리 글이 쓰는 풀이와 같다 | 고침 |
| `2-summary.md`:156 | 사실 | probe 마다 포트가 달라 부하 분산이 경로를 섞는다는 설명 `[?]` — 글이 단 `[?]`. 1차 출처를 이번에 열지 않았다 | — | 확인하지 못함 |

문장 다듬기: 2줄. `2-summary.md`:186 "# ICMP Echo 탐침" → "# ICMP Echo probe" · `2-summary.md`:187 "# TCP SYN 443 탐침" → "# TCP SYN 443 probe"(같은 글의 낱말 "probe" 와 낱말 표에 맞춤).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 2 · 구조 제안 0 · 확인하지 못함 1.

### 10-fragmentation-mtu-pmtud

본 것: `2-summary.md` 327줄 · `1-question.md` 19줄 · `3-answer.md` 99줄.

대조한 출처: RFC 791 §3.1 · §3.2(68 옥텟 · DF), RFC 6864 §4.1, RFC 792, RFC 1191 §3 · §4 · §6.3, RFC 8200 §4.5 · §5("IPv6 minimum link MTU"), RFC 8201, RFC 4821, RFC 8899 §2, RFC 7348 §4.3 · §5, RFC 9000 §14 · §14.3, IP_MTU_DISCOVER(2const), IP_MTU(2const), tcp(7), ping(8) `-M`, iptables-extensions(8) TCPMSS(세 증상 · `--set-mss` 의 2.6.25), 커널 문서 ip-sysctl(`min_pmtu` 552 · `mtu_expires` · `tcp_mtu_probing` · `tcp_base_mss`), 리눅스 소스 `net/ipv4/route.c` `__ip_rt_update_pmtu()` · `include/net/ip.h` `ip_dont_fragment()`, Cloudflare "Broken packets: IP fragmentation is flawed"(6% · 10% · 30 ~ 55% · ECMP 가 ICMP 를 다른 서버로), AWS "Network MTU"(9001 · 1500 · 8500). 단편화 예(1480 · 1480 · 1020, offset 0 · 185 · 370)와 MSS(1460 · 1440 · 1448) · VXLAN(50 · 1450)은 다시 셈해 맞았다. 적용 3 의 C 조각은 gcc 로 컴파일해 루프백에서 돌렸고, 큰 데이터그램에 `EMSGSIZE` 가 나고 `IP_MTU` 가 읽혔다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:30 | 질문정답 | 정답 3 의 "조각이 빠졌다고 알릴 방법도 없다" 가 정리 글 86줄(재조립 시간 초과 ICMP 11/1 을 보낼 수 있다)과 어긋났다 → "빠진 조각만 다시 보내게 할 방법이 IP에는 없다(재조립 시간 초과 ICMP 11/1이 올 수는 있지만, 원본을 통째로 다시 보내야 한다)" | 정리 글 86 · 103줄 · RFC 792 Time Exceeded code 1 "fragment reassembly time exceeded" <https://www.rfc-editor.org/rfc/rfc792> | 고침 |
| `2-summary.md`:134 | 이해 | "PTB" 가 풀이(146줄)보다 먼저 나옴 → 처음 나오는 134줄에서 "PTB('너무 크다' 메시지 — IPv4는 ICMP 3/4, IPv6는 Packet Too Big)" 로 풂 | 논리(용어는 처음 나오는 자리에서) | 고침 |
| `2-summary.md`:168 | 사실 | PLPMTUD 의 probe 크기 고르기가 구현마다 다르다 `[?]` — 글이 단 `[?]` | — | 확인하지 못함 |
| `2-summary.md`:184 | 사실 | `ip route get` 이 캐시된 PMTU 를 보여 준다 `[?]` — 이 PC 에서 PMTU 예외를 만들어 볼 수 없었다 | — | 확인하지 못함 |
| `2-summary.md`:327 | 사실 | 교재의 단편화 절 번호 `[?]` — 교재 원문을 열 수 없다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 3.

### 묶음 02 의 합과 검사

- 합: 사실 4 · 질문정답 2 · 낡음 1 · 이해 8 · 문장 2 · 구조 제안 3 · 확인하지 못함 9. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(10 · 9 · 10 · 9 · 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 커널 문서(`docs.kernel.org`)의 기본값은 master 의 값이다. 글이 판을 적지 않고 master 의 값을 옮긴 곳이 또 나왔다(09 의 `icmp_msgs_per_sec` — 7.1 에서 바뀜). 기본값이 나오면 태그별 `ip-sysctl.rst`(받아 둔 원문에 v6.15 ~ v7.4 가 있다)로 언제 바뀌었는지 본다.
- 정답에만 있고 정리 글에 없는 답이 `[?]` 를 단 채 남아 있었다(06 의 정답 9). 정답의 `[?]` 는 정리 글에 같은 내용이 있는지부터 본다.
- 글이 단 `[?]` 가운데 벤더 문서 한 편으로 확정되는 것이 있다(06 의 port security). Cisco 문서는 브라우저 꼴의 머리말(User-Agent · Accept · Accept-Language)을 함께 보내야 받아진다.
- 약어가 풀이 없이 처음 나오는 곳이 주제마다 하나씩 있었다(LLDP · CGN · FIB · PMTUD · PTB) — 코드 블록의 주석과 표 안도 본다.
- 다른 주제에 알릴 것: `cs/network/26-packet-journey` · `52-network-symptom-index` 에 낱말 "탐침"이 남아 있다(이 묶음 밖이라 고치지 않았다).

## 묶음 03 (2026-12-23) — 11 ~ 15

기준: `origin/main` a6b11ef7(묶음 01 · 02 의 커밋 위에서 이어 함). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 교재(Kurose & Ross 8판 · Stevens 2판)의 절 번호는 원문을 열 수 없어 대조하지 못했다(의심되는 곳은 없었다). 질문의 글은 한 곳도 고치지 않았다. 리눅스 소스는 master 와 필요한 태그(v6.4 · v6.5 · v6.12 · v6.13)를 받아 대조했고, 이 PC(리눅스 7.0)에서 볼 수 있는 값은 직접 보았다.

### 11-nat-and-conntrack

본 것: `2-summary.md` 372줄 · `1-question.md` 19줄 · `3-answer.md` 84줄.

대조한 출처: RFC 1918 §3, RFC 3022 §2.2 · §4.2, RFC 4787 §4.1 · REQ-1(Justification "will force the use of a UDP relay") · REQ-3 · REQ-5(5a · 5c), RFC 5382 REQ-1 · REQ-5, RFC 8085 §3.5, RFC 9293 §3.5.1, iptables-extensions(8)(`--ctstate` 다섯 · SNAT 는 "POSTROUTING and INPUT" · DNAT 는 "PREROUTING and OUTPUT" · `-j CT --notrack`), 커널 문서 nf_conntrack-sysctl(`nf_conntrack_max` 는 "set to nf_conntrack_buckets by default" · established 432000 · time_wait 120 · udp 30 · udp_stream 120), 리눅스 소스 `net/netfilter/nf_conntrack_core.c`(`NF_CT_EVICTION_RANGE` 8 · `early_drop()` · `table full, dropping packet` 두 꼴 · `nf_conntrack_init_start()` 의 262144) · `nf_conntrack_proto_tcp.c`(SYN_RECV → ESTABLISHED 에서 ASSURED) · `nf_nat_core.c` `nf_nat_used_tuple()` · `include/net/netfilter/nf_conntrack.h`("These are my tuples; original and reply"), AWS "NAT gateway basics"(55,000 · 8개 · 탄력적 IP 2개) · "Troubleshoot NAT gateways"(350초 · RST) · "NAT gateway metrics and dimensions", tcp(7)(`tcp_keepalive_time` 7200), Java 21 `ExtendedSocketOptions` Javadoc. 적용 2 의 Java 조각은 JDK 21 에서 컴파일해 돌렸고 `TCP_KEEPIDLE` 300 이 읽혔다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:164 ~ 166, `3-answer.md`:82 | 질문정답 | 정답 10("보낼 게 없으면 아무 패킷도 오가지 않는다. `read()`는 타임아웃이 없으면 영원히 블록한다")이 정리 글에 없었다 → "이쪽이 보낼 것 없이 상대의 데이터만 기다리고 있으면, 상대가 보내는 것도 NAT에서 버려져 이쪽에는 아무것도 오지 않는다. 읽기 타임아웃도 keepalive도 없으면 읽기 호출이 끝없이 기다린다" 를 조용히 버리는 장비의 줄 아래에 더함. 정답 10 의 둘째 줄도 같은 조건으로 맞춤(상대는 보낼 수 있고, keepalive 를 켰으면 probe 가 답을 못 받아 `read()` 가 에러로 끝난다) | 정답 10 의 첫 줄(상대가 보내는 데이터는 NAT 에서 버려진다)과 넷째 줄(대처에 keepalive) · tcp(7) `tcp_keepalive_probes` <https://man7.org/linux/man-pages/man7/tcp.7.html> | 고침 |
| `2-summary.md`:165 · 362 | 이해 | "half-open" 이 풀이 없이 나옴(질문 10 이 이 개념을 묻는다) → 용어 풀이 한 줄과 근거 목록 한 줄 | RFC 9293 §3.5.1 "An established connection is said to be "half-open" if one of the TCP peers has closed or aborted the connection at its end without the knowledge of the other" <https://www.rfc-editor.org/rfc/rfc9293> | 고침 |
| `2-summary.md`:137 | 이해 | "이유: STUN 같은 …" — 바로 앞 줄이 "리눅스는 EIM 을 보장하지 않는다" 라서 "이유" 가 그 줄의 이유로 읽힘 → "RFC가 EIM을 요구하는 이유: …" | RFC 4787 REQ-1 Justification "In order for UNSAF methods to work, REQ-1 needs to be met. Failure to meet REQ-1 will force the use of a UDP relay" <https://www.rfc-editor.org/rfc/rfc4787> | 고침 |
| `1-question.md`:14 | 구조 | 질문 10 "클라이언트가 보내기만 기다리고 있으면" 은 누가 보내는지가 빠져 "보낼 차례만 기다린다"로도 읽힌다(정답의 제목은 "read만 기다리면"). 질문의 글이라 그대로 둠. 안: "클라이언트가 상대의 데이터만 기다리고(읽기만 하고) 있으면" | 불변식 2 | 제안 |
| `2-summary.md`:164 | 사실 | RST 없이 조용히 버리는 장비 `[?]` — 글이 단 `[?]`. 장비마다 다른 동작이라 한 출처로 확정하지 못했다 | — | 확인하지 못함 |
| `2-summary.md`:324 | 사실 | 닫힌 연결도 TIME_WAIT 동안 매핑을 잡는다 `[?]` — 리눅스 conntrack 은 `nf_conntrack_tcp_timeout_time_wait` 120초 동안 항목을 두지만, 이 줄이 말하는 AWS NAT 게이트웨이의 동작은 문서에서 찾지 못했다 | — | 확인하지 못함 |

문장 다듬기: 1줄. `2-summary.md`:99 "방화벽도 그 연결을 모르는 것이 된다" → "방화벽도 그 연결을 모르게 된다".

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 1 · 확인하지 못함 2.

### 12-dhcp

본 것: `2-summary.md` 324줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: RFC 2131 §2.2("the least recently assigned address") · §3.1(Figure 3 · Table 2 · 서버의 ICMP 확인 SHOULD · 클라이언트의 ARP 확인 SHOULD 와 DECLINE MUST) · §3.2 · §4.1(67 · 68 · giaddr) · §4.3.1("SHOULD be chosen as follows" 의 네 차례) · §4.3.2 · §4.4.1("e.g., the first DHCPOFFER message") · §4.4.4 · §4.4.5(0.5 · 0.875 · fuzz · "down to a minimum of 60 seconds" · xid · "MUST immediately stop") · §7("quite insecure"), RFC 2132 §3.3 · §3.5 · §3.8 · §9.2 · §9.7 · §9.11 · §9.12(코드 51 · 54 · 58 · 59), RFC 3118 §2(코드 90), RFC 1542 §4.1.1, RFC 1122 §3.3.1.1, RFC 3927 §2.1 · §2.2(`PROBE_NUM` 3) · §2.7 · §2.11, ISC DHCP `server/dhcp.c`(`network %s: no free leases`), AWS "DHCP option sets in Amazon VPC". 리스 테이블의 TypeScript 는 `tsc --strict` 로 컴파일해 Node 18 에서 돌렸고(같은 기기에 같은 주소 · 풀이 비면 `null` · 만료 뒤 회수) 글의 설명과 같았다. 질문 4 · 7 의 셈(4시간 · 7시간 · 8시간, 21시 ~ 다음 날 9시)은 다시 셈해 맞았다. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

본 것 · 문제 없음(고친 곳 없음).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:281 | 사실 | 벤더의 DHCP snooping 기능 `[?]` — 글이 단 `[?]`. 벤더 문서 둘을 열어 보았으나 받아지지 않았다(접근 거부 · 스크립트로 그리는 쪽) | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 13-routing-protocols-ospf-bgp

본 것: `2-summary.md` 327줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

대조한 출처: RFC 2328 §3.1 · §8.2 · §10.5 · §10.6("larger than the router can accept on the receiving interface without fragmentation") · §13 · §16.1 · 부록 C.3(LAN 10초 · "some multiple of the HelloInterval (say 4)"), RFC 2453 §3.1 · §3.2 · §3.4 · §3.4.1 · §3.4.2 · §3.4.3 · §3.4.4 · §3.8, RFC 1812 §5.2.4.3, RFC 4271 §1.1 · §3 · §3.1 · §3.2 · §4.4 · §5.1.2 · §6.5 · §8.2.1 · §8.2.2 · §9.1.1 · §9.1.2 · §9.1.2.2 · §10(HoldTime 90 · KeepaliveTime 1/3 · ConnectRetryTime 120), RFC 4724 §4.2, RFC 8538 초록, RFC 6811 §2, RFC 7454 §6 · §8 · §9, RFC 1035 §4.1.1, RIPE NCC 사례 연구(18:47 · 20:07 · 20:18 · 21:01 과 접두사 · AS 번호), Meta 엔지니어링 블로그("a command was issued with the intention to assess the availability of global backbone capacity" · "a bug in that audit tool" · "our DNS servers disable those BGP advertisements"), Cloudflare 블로그(15:40 UTC · "30x more queries than usual" · 21:00 UTC). TypeScript 두 함수는 `tsc --strict` 로 컴파일해 Node 18 에서 돌렸다 — `linkState` 는 A · B · C · N 에 0 · 1 · 2 · 3 을, `distanceVectorStep` 을 A 와 B 사이에 되풀이하면 4 · 5 · 6 … 15 뒤에 항목이 사라졌다(16 = 도달 불가). 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:94 · 156 · 312 | 사실(근거 자리) | RIP 의 30초 업데이트와 벨만-포드 식의 근거가 둘 다 "RFC 2453 §3.1" 이었다 → 30초는 §3.8, 식은 §3.4 로. 근거 목록의 줄도 "§3.1 벨만-포드 기반, §3.4 거리 벡터의 식, §3.8 30초 업데이트" 로 | 문장의 사실은 맞았고 근거의 자리를 더 정확히 했다. §3.1 은 알고리즘의 이름("based on the Bellman-Ford (or distance vector) algorithm")과 routed 의 내력("routing updates limited to one every 30 seconds")을 적을 뿐 식과 타이머의 규정은 없다 · 식은 §3.4 "D(i,j) = min [d(i,k) + D(k,j)]" · §3.8 "Every 30 seconds, the RIP process is awakened to send an unsolicited Response message" <https://www.rfc-editor.org/rfc/rfc2453> | 고침 |
| `2-summary.md`:160 | 사실(근거 자리) | RIB 셋의 근거 "RFC 4271 §1.1·§3.1" → "§1.1·§3.2" | §3.1 "Routes are stored in the Routing Information Bases (RIBs): namely, the Adj-RIBs-In, the Loc-RIB, and the Adj-RIBs-Out, as described in Section 3.2" · §3.2 의 제목이 "Routing Information Base" <https://www.rfc-editor.org/rfc/rfc4271> | 고침 |
| `2-summary.md`:160 | 이해 | "RIB 단계" 의 RIB 가 풀이 없이 나옴 → "RIB(Routing Information Base)는 라우터가 가진 경로 정보의 모음이다" 를 앞에 더함 | RFC 4271 §3.2 | 고침 |
| `2-summary.md`:249 | 이해 | "SERVFAIL" 이 풀이 없이 나옴(질문 7 의 정답도 쓴다) → "SERVFAIL(이름 서버 쪽 문제로 질의를 처리하지 못했다는 DNS 응답 코드, RFC 1035 §4.1.1)" | RFC 1035 §4.1.1 RCODE 2 "Server failure - The name server was unable to process this query due to a problem with the name server" <https://www.rfc-editor.org/rfc/rfc1035> | 고침 |
| `2-summary.md`:264 | 사실 | 링크 혼잡 · CPU 과부하 · MTU 문제로 BGP 메시지가 늦거나 사라진다 `[?]` — 글이 단 `[?]`. 운영 경험의 일반화라 1차 출처를 찾지 못했다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 14-udp

본 것: `2-summary.md` 344줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

대조한 출처: RFC 768, RFC 1122 §4.1.3.1 · §4.1.3.4, RFC 8200 §8.1, RFC 8085 §3.1 · §3.2 · §3.5("SHOULD NOT transmit them more frequently than once every 15 seconds" · "NOT RECOMMENDED for general use") · §6, RFC 4787 REQ-5, RFC 1035 §4.2.1, RFC 9000 §8 · §8.1 · §14.1, RFC 2827, udp(7), IP_MTU_DISCOVER(2const), ip(7), socket(7), ss(8), tcpdump(1), 리눅스 소스 `include/net/udp.h`(master · v6.12 · v6.13) · `net/ipv4/udp.c`(`udp_err()` · `__udp_queue_rcv_skb()`) · `net/ipv4/ip_output.c`, kernelnewbies "Linux_6.13"("udp: Introduces 4-tuple hash for connected udp sockets"), Node.js `dgram` 문서. 이 PC 에서 돌려 본 것: 기본 UDP 소켓(`IP_PMTUDISC_WANT`)으로 3000바이트를 보내면 에러 없이 나가고 `IP_PMTUDISC_DO` 로는 `EMSGSIZE` · 100 · 300 · 50바이트를 200바이트 버퍼로 받으면 100 · 200(`MSG_TRUNC`) · 50 · 닫힌 포트에 연결하지 않은 소켓은 두 번 다 성공, 연결한 소켓은 둘째 보내기에서 `ECONNREFUSED` · Java 조각은 JDK 21 에서 수신 버퍼가 `rmem_max` 로 깎이고 1500바이트 버퍼에 3000바이트가 잘려 들어옴 · Node 18 에서 연결한 `dgram` 소켓의 `'error'` 이벤트로 `ECONNREFUSED`. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:295 · 296 · 339 | 낡음 | `IP_MTU_DISCOVER` 의 근거가 "ip(7)" 과 그 주소였다 → "IP_MTU_DISCOVER(2const)" 와 그 주소로. 근거 목록에 "예전에는 ip(7) 안에 있던 설명이고, 지금 ip(7)은 이 페이지를 가리키기만 한다" 를 적음 | 지금의 ip(7) 에는 이 옵션의 설명이 없고 SEE ALSO 에 "IP_MTU_DISCOVER(2const)" 만 있다 · IP_MTU_DISCOVER(2const) "IP_PMTUDISC_WANT will fragment a datagram if needed according to the path MTU" · "The kernel will reject (with EMSGSIZE) datagrams that are bigger than the known path MTU" <https://man7.org/linux/man-pages/man2/IP_MTU_DISCOVER.2const.html> · 같은 영역의 10 은 이미 이 이름으로 적는다 | 고침 |
| `2-summary.md`:276 · 335 | 이해 | "BCP 38" 이 풀이도 근거 목록의 줄도 없이 나옴(정답 7 도 쓴다) → "BCP 38 = RFC 2827. ISP가 고객 쪽에서 들어오는 패킷의 출발지 주소가 그 고객에게 준 대역 안인지 보고, 아니면 버린다" 와 근거 목록 한 줄 | RFC 2827 머리 "BCP: 38" · §3 "IF packet's source address from within 204.69.207.0/24 THEN forward as appropriate IF packet's source address is anything else THEN deny packet" <https://www.rfc-editor.org/rfc/rfc2827> | 고침 |
| `2-summary.md`:271, `3-answer.md`:60 | 사실 | CISA 표의 증폭 배율(DNS 28 ~ 54 · NTP 556.9 · Memcached 10,000 ~ 51,000) — 원문이 접근 거부로 받아지지 않았다. 의심해서가 아니라 대조하지 못한 것 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 15-tcp-handshake-and-backlog

본 것: `2-summary.md` 377줄 · `1-question.md` 19줄 · `3-answer.md` 85줄.

대조한 출처: RFC 9293 §3.4.1(MUST-8 · SHLD-1 · MUST-9 · 4.55시간) · §3.5(Figure 6 · 7 · 8 · "The principal reason for the three-way handshake") · §3.5.2 · §3.7.1(SHLD-5), RFC 7323 §2.1, RFC 6298 (2.1) · (5.5), RFC 4987 §3.6, listen(2), connect(2), tcp(7)(`tcp_syn_retries` "approximately 127 seconds" · `tcp_max_syn_backlog` 128 · 256 · 1024 와 `TCP_SYNQ_HSIZE` · `tcp_syncookies` · `tcp_abort_on_overflow`), 커널 문서 ip-sysctl 의 master · v6.4 · v6.5(`tcp_syn_linear_timeouts` 는 v6.5 에 처음 있다 · "67seconds" · "131seconds" · "This has no effect on SYNACK at the passive TCP side" · `somaxconn` 4096), 리눅스 소스 master `net/ipv4/tcp_input.c`(`tcp_conn_request()` · `tcp_syn_flood_action()` · `tcp_reset()`) · `tcp_minisocks.c`(`listen_overflow:`) · `inet_connection_sock.c`(`reqsk_queue_hash_req()` → `inet_ehash_insert()`) · `tcp_timer.c`(`max_retransmits += sysctl_tcp_syn_linear_timeouts`) · `include/net/inet_connection_sock.h` · `net/core/sock.c`("request_sock_%s"), iptables-extensions(8) REJECT, Java 21 `ServerSocket` Javadoc, Node.js `net` 문서, nginx `listen` 문서, Tomcat 10.1 HTTP Connector 문서, Cloudflare "SYN packet handling in the wild". 재전송 시각은 다시 셈했다(6.5 이전 1 + 2 + … + 64 = 127 · 6.5 부터 마지막 재전송 67초 · 포기 131초 · 재전송 10번). 이 PC(리눅스 7.0)의 `tcp_max_syn_backlog` 4096 · `tcp_syn_linear_timeouts` 4 · `somaxconn` 4096 을 보았다. Java 조각은 JDK 21 에서 닫힌 포트에 `ConnectException`, 답 없는 주소에 `SocketTimeoutException` 을 냈고, Node 조각은 Node 18 에서 `ECONNREFUSED` 와 `connect timeout` 을 냈다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:163 | 질문정답 | 질문 9 "tcp(7)은 왜 튜닝 수단으로 쓰지 말라고 하나" 의 답(프로토콜 위반 · TCP 확장과 충돌 · 대안 셋)이 정답에만 있었다 → 정리 글의 그 줄에 "까닭으로 TCP 프로토콜 위반이고 TCP 확장 같은 다른 부분과 충돌한다는 점을 든다. 대안으로는 `tcp_max_syn_backlog`·`tcp_synack_retries`·`tcp_abort_on_overflow`를 보라고 한다" 를 더함 | tcp(7) `tcp_syncookies` "This is a violation of the TCP protocol, and conflicts with other areas of TCP such as TCP extensions. … For recommended alternatives see tcp_max_syn_backlog, tcp_synack_retries, and tcp_abort_on_overflow" <https://man7.org/linux/man-pages/man7/tcp.7.html> | 고침 |
| `2-summary.md`:174 | 사실 | 표의 `Java ConnectException "timed out"` → `"Connection timed out"`(같은 글 294줄과 맞춤) | OpenJDK `Net.c` 가 `ETIMEDOUT` 을 `ConnectException` 으로 바꾸고 글귀는 OS 의 것이다("Connection timed out") | 고침 |
| `2-summary.md`:31 | 이해 | "(리눅스 6.5+ 클라이언트 기준, 아래 표)" — 간격을 푸는 곳은 표가 아니라 뒤의 절이다 → "간격은 아래 "클라이언트 쪽 — connect가 끝나는 세 가지 방법"에서 푼다" | 논리(가리키는 자리) | 고침 |
| `2-summary.md`:322 | 이해 | "request sock 슬랩 이름" — 슬랩과 request sock 이 풀이 없이 나옴 → 뒤에 "슬랩은 커널이 같은 종류의 객체를 모아 두는 할당 캐시이고, request sock은 SYN 큐의 요청 하나를 담는 객체다" 를 더함 | 리눅스 소스 `net/core/sock.c` `rsk_prot->slab_name = kasprintf(GFP_KERNEL, "request_sock_%s", prot->name)` | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합과 검사

- 합: 사실 3 · 질문정답 2 · 낡음 1 · 이해 7 · 문장 1 · 구조 제안 1 · 확인하지 못함 5. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(다섯 모두 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 이 다섯 주제는 버전에 달린 값(6.5 의 `tcp_syn_linear_timeouts` · 6.13 의 hash4 · 5.4 의 `somaxconn`)을 이미 판과 함께 적고 있었고, 태그별 소스로 대조해 모두 맞았다. 뒤의 TCP 주제도 같은 식으로 태그별 `ip-sysctl.rst` 와 소스를 본다(받아 둔 원문에 v6.4 · v6.5 · v6.12 · v6.13 이 더해졌다).
- man7.org 는 소켓 옵션의 설명을 ip(7) · tcp(7) 에서 따로의 `…(2const)` 페이지로 옮기고 있다. 글이 "ip(7) `IP_…`" 로 적은 근거는 지금의 ip(7) 에 그 설명이 남아 있는지 본다(14 에서 하나).
- 정답에만 있는 답이 또 둘 나왔다(11 의 정답 10 · 15 의 정답 9). "왜 ~ 라고 하나" 꼴의 질문은 정리 글이 그 까닭까지 적는지 본다.
- RFC 의 근거가 내용을 규정하는 절이 아니라 소개하는 절을 가리키는 곳이 있었다(13 의 RFC 2453 §3.1 → §3.4 · §3.8, RFC 4271 §3.1 → §3.2). 근거 목록의 절 번호는 원문의 목차로 본다.
- CISA(cisa.gov)와 Cisco 문서는 이 PC 에서 접근 거부로 받아지지 않았다. 같은 출처가 뒤 주제에 나오면 다른 길이 있는지부터 본다.

## 묶음 04 (2026-12-23) — 16 ~ 20

기준: `origin/main` a6b11ef7(작업 트리의 시작 0f3fdfb3). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 교재(Kurose & Ross 8판 · Stevens 2판)의 절 · 장 번호는 원문을 열 수 없어 대조하지 못했다(의심되는 곳은 없었다).

### 16-tcp-reliability-retransmission

본 것: `2-summary.md` 386줄 · `1-question.md` 19줄 · `3-answer.md` 92줄.

대조한 출처: RFC 9293 §3.3.1 · §3.4 · §3.4.1 · §3.8.1(MUST-18) · §3.8.2(MUST-19) · §3.8.3(SHLD-10 · SHLD-11), RFC 6298 (2.1) ~ (2.5) · §3 · (5.3) ~ (5.5) · §5 끝의 Note, RFC 5681 §3.2 · §4.2, RFC 2018 §2 · §3 · §4 · §8, RFC 8985 §1 · §3.1 · §3.3.2 · §4 · §7.2("PTO = 2 * SRTT"), RFC 2991 §2 · §6, tcp(7)(`tcp_retries2` · `tcp_reordering` · `tcp_sack` · `tcp_dsack`), 커널 문서 ip-sysctl master(`tcp_retries2` 924.6초 · `tcp_rto_min_us` 200000 · `tcp_rto_max_ms` 120,000 · `tcp_recovery` · `tcp_early_retrans` 3 · `tcp_syn_linear_timeouts` 4), 리눅스 소스 master `include/net/tcp.h`(`TCP_RTO_MIN` · `TCP_RTO_MAX_SEC 120` · `TCP_TIMEOUT_INIT`) · `net/ipv4/tcp_timer.c`(`icsk->icsk_rto = min(icsk->icsk_rto << 1, tcp_rto_max(sk))`) · `net/ipv4/tcp.c`(`tcpi_retrans = tp->retrans_out`) · `net/ipv4/inet_diag.c` · `include/linux/tcp.h`(`out_of_order_queue`), iproute2 `misc/ss.c`, ss(8), 커널 문서 snmp_counter, LWN 735881, kernelnewbies "Linux_4.15". RTO 추정기의 Java 코드는 JDK 21 에서 컴파일해 돌렸다. 924.6초는 다시 셈했다(0.2 + 0.4 + … + 102.4 = 204.6 과 120 × 6 = 720). 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:246 | 사실 | "RTT가 100ms와 400ms를 오가면 RTTVAR가 커져 RTO가 1초를 넘는다" → "그러다 RTT가 100ms와 400ms를 오가면 RTTVAR가 커져 계산값(SRTT + 4·RTTVAR)이 약 0.1초에서 약 0.9초로 뛴다. 아직 하한 아래라 RTO는 1초 그대로다. 100ms와 600ms를 오가면 계산값이 약 1.4초가 되어 RTO가 1초를 넘는다" | 글의 코드를 그대로 돌린 결과: 100ms 표본 열 번 뒤 100 · 400ms 를 번갈아 넣으면 `rto()` 는 줄곧 1.0(하한을 뺀 계산값은 0.88 ~ 0.90 으로 모인다), 100 · 600ms 는 최대 1.433. 100 · 500ms 는 1.17, 50 · 400ms 는 0.98 이었다. 다만 첫 표본이 400ms 이면 RTO 가 1.2 로 시작하므로, 문장을 "100ms 로 고르다가" 로 한정했다 | 고침 |
| `2-summary.md`:210 | 사실 | "연결마다 재전송·TLP·지연 ACK 타이머가 붙는다. 리눅스는 이를 하나의 "on" 타이머로 보여 준다" → "`ss -o`는 이 가운데 재전송 계열(재전송·TLP 등)을 "on" 하나로 묶어 보여 준다. 지연 ACK 타이머는 "on"에 들지 않고, 지금의 ss(8)는 `delack`이라는 따로의 이름으로 적는다" | ss(8) "on : means one of these timers: TCP retrans timer, TCP early retrans timer and tail loss probe timer … delack : delayed ACK timer" <https://man7.org/linux/man-pages/man8/ss.8.html> · 리눅스 `net/ipv4/inet_diag.c` 가 `ICSK_TIME_RETRANS` · `ICSK_TIME_REO_TIMEOUT` · `ICSK_TIME_LOSS_PROBE` 에만 `IDIAG_TIMER_ON` 을, 지연 ACK 에는 `IDIAG_TIMER_DELACK` 을 준다 | 고침 |
| `2-summary.md`:26 | 사실 | "재전송이 수십 번 반복되다가 약 15분 뒤에야" → "재전송이 열 번 넘게 반복되다가 약 15분 뒤에야 …(리눅스 기본값 기준)" | ip-sysctl `tcp_retries2` "would retransmit N times before killing the connection at the (N+1)th RTO" · 기본 15 <https://docs.kernel.org/networking/ip-sysctl.html>. RTO 가 1초에서 시작하면 1 + 2 + … + 64 = 127초 뒤 120초씩이라 967초의 만료에서 끊고, 그때까지 재전송은 13번이다(200ms 에서 시작하면 15번) — 수십 번이 아니다 | 고침 |
| `2-summary.md`:286 | 사실 | 멱등한 요청을 다른 연결로 다시 보내면 테일 레이턴시가 준다(hedged request `[?]`) — 글이 단 `[?]`. 1차 출처를 찾지 않았다 | — | 확인하지 못함 |
| `2-summary.md`:330 | 사실 | Java `SocketException: Connection timed out` `[?]` — 글이 단 `[?]`. 재전송 한도 끝의 읽기 · 쓰기에서 나는 글귀는 이 PC 에서 다시 만들지 못했다 | — | 확인하지 못함 |

문장 다듬기: 1줄. `2-summary.md`:201 "왼쪽 끝(SND.UNA)이 오른쪽으로 민다" → "왼쪽 끝(SND.UNA)이 오른쪽으로 밀린다".

갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 2.

### 17-tcp-flow-control

본 것: `2-summary.md` 336줄 · `1-question.md` 19줄 · `3-answer.md` 86줄.

대조한 출처: RFC 9293 §3.3.1 · §3.8.4(MUST-26) · §3.8.6(SHLD-14 · MUST-34) · §3.8.6.1(MUST-36 · MAY-8 · MUST-37 · SHLD-29 · SHLD-30 · "printer ran out of paper") · §3.8.6.2.1(MUST-38 · 보내는 조건 넷 · Fs = 1/2) · §3.8.6.2.2(MUST-39 · `min( Fr * RCV.BUFF, Eff.snd.MSS )` · 버퍼의 세 부분), RFC 7323 §2.1 · §2.2 · §2.3, RFC 5681 §3.1, tcp(7)(`tcp_moderate_rcvbuf` · `tcp_adv_win_scale` · `tcp_window_scaling` · "prior to the listen(2) or connect(2) calls" · `TCP_USER_TIMEOUT`), socket(7)(`SO_RCVBUF` 두 배), ip-sysctl master · v6.4 · v6.5 · v6.15 · v6.16 · v6.17(`tcp_rmem` · `tcp_adv_win_scale` "Obsolete since linux-6.6"), snmp_counter(`TcpExtTCPToZeroWindowAdv` · `TcpExtTCPFromZeroWindowAdv`), ss(8)(`persist` · `rcv_space` · `skmem`), 리눅스 소스 master `net/ipv4/tcp_timer.c` `tcp_keepalive_timer`(`if (tp->packets_out || !tcp_write_queue_empty(sk)) goto resched;`) · `include/net/sock.h` · `include/linux/tcp.h`, Node.js `net` 문서("socket.write() always works … memory may grow"), Java 21 `WritableByteChannel.write` · `java.net.Socket`(`setSoTimeout` · `setReceiveBufferSize`), Cloudflare "When TCP sockets refuse to die", LWN 92727. 셈은 다시 했다(65,535 × 8 / 0.1 ≈ 5.2 Mbit/s · 1 Gbit/s × 100ms = 12.5MB · 200 Mbit/s × 150ms = 3.75MB · 512 << 7 = 65,536). 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:135 · 326 | 낡음 | `tcp_rmem` 의 max 기본값 "RAM에 따라 131072 ~ 32MB" 에 판이 없었다 → 그림 아래에 "위 그림의 max 기본값 상한 32MB는 리눅스 6.16부터의 값이다. 6.15까지의 커널 문서는 6MB로 적는다" 를 더하고, 근거 목록의 줄에도 같은 판을 적음 | ip-sysctl 의 v6.4 · v6.5 · v6.15 "Default: between 131072 and 6MB, depending on RAM size" · v6.16 · v6.17 · master "between 131072 and 32MB" <https://docs.kernel.org/networking/ip-sysctl.html>. 같은 영역의 03 이 이미 이렇게 적는다 | 고침 |
| `2-summary.md`:247 | 이해 | "`tcp[14:2] = 0` 필터는 SYN이 아닌 세그먼트의 스케일 전 필드값이다. 스케일이 있어도 0은 0이다" (필터가 값이라고 읽히고, 필터는 SYN 도 가리지 않는다) → "`tcp[14:2]`는 스케일을 곱하기 전의 헤더 필드값이다. 스케일이 있어도 0은 0이므로 이 필터로 zero window를 잡을 수 있다" | 논리 · RFC 7323 §2.3(윈도 필드는 스케일 전의 값) | 고침 |
| `2-summary.md`:282 | 사실 | 장비의 TCP 옵션 정규화 · "TCP 정리" 기능을 끈다 `[?]` — 글이 단 `[?]`. 장비마다 이름이 달라 한 출처로 확정하지 못했다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 18-tcp-congestion-control

본 것: `2-summary.md` 362줄 · `1-question.md` 19줄 · `3-answer.md` 94줄.

대조한 출처: RFC 5681 §3 · §3.1(IW · `cwnd += min (N, SMSS)` · "ACK Division" · LW · 식 (4)) · §3.2(단계 2 ~ 6 · Note) · §4.1(RW = min(IW,cwnd) · 버스트) · §4.2 · §4.3, RFC 6298 (5.3), RFC 9293 §3.8.2(MUST-19) · 부록의 SHLD-8, RFC 6928(식 (1) · Experimental), RFC 2001 §1, RFC 9438 §1 · §3.3 · §4.2 · §4.3 · §4.6 · §4.8 · §4.10 · §5.1 · §5.4, RFC 9406(Standards Track), RFC 8289 · RFC 8290(Experimental), draft-ietf-ccwg-bbr-07(2026-11-02 · 지금도 Active Internet-Draft · Intended status Experimental · "This document specifies version 3 of the BBR algorithm"), 리눅스 소스 master `include/net/tcp.h`(`TCP_INIT_CWND 10`) · `net/ipv4/tcp_cong.c` `tcp_slow_start` · `net/ipv4/tcp_output.c` `tcp_cwnd_restart` · `net/ipv4/Kconfig`(`DEFAULT_CUBIC` · `TCP_CONG_BBR` "It requires the fq ("Fair Queue") pacing packet scheduler") · `include/uapi/linux/tcp.h`, ip-sysctl(`tcp_congestion_control` · `tcp_slow_start_after_idle` · `tcp_min_rtt_wlen` 300), 커널 문서 sysctl/net(`default_qdisc`), systemd `sysctl.d/50-default.conf`, ss(8), bufferbloat.net "Introduction", HPBN "Building Blocks of TCP". TypeScript 모델의 세 값(1 · 3 · 7)은 다시 셈해 맞았다(685 세그먼트 · 10 + 20 + … + 320 = 630).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:111 | 질문정답 | 질문 5 가 "ACK 클럭으로 설명하라"고 묻는데, ACK 클럭이 무엇인지는 정답에만 있었다(정리 글은 표와 6절에서 풀이 없이 썼다) → 표 아래에 "*ACK 클럭(ACK clock)*: 수신자에 세그먼트가 도착할 때마다 ACK가 돌아오고, 송신자가 그 ACK에 맞춰 새 세그먼트를 내보내는 박자다. cwnd가 그대로면 망을 떠난 만큼만 새로 들여보내게 된다. slow start처럼 cwnd를 키우는 동안에는 떠난 것보다 조금씩 더 들여보낸다" 를 더함(처음에는 "망을 떠난 만큼만" 이라고만 적었는데, 같은 글 3절의 slow start 는 ACK 마다 cwnd 를 늘려 떠난 것보다 더 보내므로 조건을 붙였다) | 정답 5 의 첫 줄 · RFC 5681 §3.1 "the "ACK clock" used by the TCP sender to release data into the network" · §4.1 "TCP cannot use the ACK clock to strobe new segments into the network, as all the ACKs have drained from the network" <https://www.rfc-editor.org/rfc/rfc5681> | 고침 |
| `2-summary.md`:96 | 사실(근거 자리) | "이 방식을 **손실 기반**이라 한다(§3)" — 앞 문장들의 흐름으로는 RFC 5681 §3 인데, 그 문서에는 이 이름이 없다 → "(loss-based)이라 한다(RFC 9438 §5.4가 Reno와 CUBIC을 그렇게 부른다)" | RFC 5681 에는 "loss-based" 가 한 번도 나오지 않는다 · RFC 9438 §5.4 "Same as Reno, CUBIC is a loss-based congestion control algorithm" <https://www.rfc-editor.org/rfc/rfc9438> | 고침 |
| `1-question.md`:13 | 구조 | 질문 9 "BBR은 손실 기반 알고리즘과 무엇을 신호로 쓰는가?" 는 조사가 어색하다("~ 과 달리" 의 뜻). 뜻은 통하므로 고치지 않음. 안: "BBR과 손실 기반 알고리즘은 각각 무엇을 신호로 쓰는가?" | 불변식 2 | 제안 |
| `2-summary.md`:199 | 사실 | 앱 수준의 적응형 동시성 제한 `[?]` — 글이 단 `[?]` | — | 확인하지 못함 |
| `2-summary.md`:304 | 사실 | 병목보다 조금 낮게 쉐이핑해 큐를 내 쪽으로 가져온다 `[?]` — 글이 단 `[?]` | — | 확인하지 못함 |
| `2-summary.md`:323 | 사실 | 다른 알고리즘끼리는 버퍼 크기에 따라 한쪽이 더 가져간다 `[?]` — 글이 단 `[?]`. 초안의 본문에서 이 문장을 받치는 대목을 찾지 못했다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 3.

### 19-tcp-termination-fin-rst-half-open

본 것: `2-summary.md` 516줄 · `1-question.md` 19줄 · `3-answer.md` 122줄.

대조한 출처: RFC 9293 §3.3.2(Figure 5 · Note 3) · §3.4.2("the MSL is taken to be 2 minutes") · §3.5.1(Figure 10) · §3.5.2(세 그룹 · "should enter the TIME-WAIT state") · §3.5.3 · §3.6(Figure 12 의 SEQ · ACK 값 · Figure 13 · MUST-12) · §3.6.1(MAY-1 · SHLD-3 · MUST-13) · §3.8.4(MUST-25 · MUST-28) · §3.10.7.4(challenge ACK · "All segment queues should be flushed"), RFC 1122 §4.2.2.13, RFC 2525 §2.17, 리눅스 소스 master `net/ipv4/tcp_input.c`(`tcp_reset()` 의 `TCP_CLOSE_WAIT` → `EPIPE` · "RFC 1122 says we MUST send a reset") · `net/core/stream.c` `sk_stream_error()` · `net/ipv4/tcp.c` `__tcp_close()`("As outlined in RFC 2525, section 2.17") · `net/ipv4/tcp_timer.c` `tcp_orphan_retries()` · `include/net/tcp.h`(`TCP_TIMEWAIT_LEN (60*HZ)`) · `include/net/inet_hashtables.h`, recv(2), send(2), signal(7), tcp(7)(`tcp_fin_timeout` 60 · `tcp_orphan_retries` 8 · keepalive 7200 · 75 · 9 · `TCP_USER_TIMEOUT`), ss(8), Bash 매뉴얼 "Exit Status", Oracle "Orderly Versus Abortive Connection Release in Java", OpenJDK `signals_posix.cpp`("Ignore SIGPIPE and SIGXFSZ"), Node.js `net` 문서(`allowHalfOpen` · `resetAndDestroy()` "Added in: v18.3.0, v16.17.0") · `process` 문서("'SIGPIPE' is ignored by default"), Go `os/signal` 문서, Cloudflare "When TCP sockets refuse to die"("they will remain in that state forever, even if the communication is broken" · "The connection indeed died at ~940 seconds"). 이 PC(리눅스 7.0)의 `tcp_orphan_retries` 가 0 임을 보았다. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:59 | 이해 | "2번과 3번 사이에 B는 아직 데이터를 보낼 수 있다" — 글의 패킷 교환도에는 번호가 없다(RFC 의 Figure 12 에는 줄 번호가 있고, 거기서는 3번과 4번 사이다) → "둘째 세그먼트(B의 ACK)와 셋째 세그먼트(B의 FIN) 사이에" | 글의 그림 · RFC 9293 Figure 12(2 = A 의 FIN, 3 = B 의 ACK, 4 = B 의 FIN) <https://www.rfc-editor.org/rfc/rfc9293> | 고침 |
| `2-summary.md`:449 | 사실 | "대략 `KEEPIDLE + KEEPINTVL × KEEPCNT`로 맞추라는 권고가 있다(Cloudflare)" → "user timeout을 `KEEPIDLE + KEEPINTVL × KEEPCNT`보다 조금 작게 두라는 권고가 있다" | 원문 "the only sensible USER_TIMEOUT value is slightly smaller than: TCP_KEEPIDLE + TCP_KEEPINTVL * TCP_KEEPCNT" <https://blog.cloudflare.com/when-tcp-sockets-refuse-to-die/> | 고침 |
| `2-summary.md`:296 | 낡음 | `ss -o` 의 타이머 이름이 "`on`·`keepalive`·`timewait`·`persist`다" → "…·`persist`(제로 윈도 probe)·`delack`(지연 ACK)이고, 어느 것도 아니면 `unknown`이다" | 지금의 ss(8) "there are six kinds of timer names: on … keepalive … timewait … persist … delack : delayed ACK timer … unknown : none of the above timers" <https://man7.org/linux/man-pages/man8/ss.8.html> | 고침 |
| `2-summary.md`:441 | 사실 | Java `SocketException: Connection timed out` `[?]` — 글이 단 `[?]`(16 의 같은 줄과 같은 것) | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 20-time-wait-and-close-wait

본 것: `2-summary.md` 337줄 · `1-question.md` 19줄 · `3-answer.md` 96줄.

대조한 출처: RFC 9293 §3.4.2 · §3.5.2 · §3.6(Case 2) · §3.6.1(MUST-13 · MAY-2 의 두 조건 · SHLD-4), RFC 6191(BCP 159), tcp(7)(`tcp_max_tw_buckets` · `tcp_tw_reuse` "Boolean; default: disabled" — 지금의 man-pages 6.20 도 그렇게 적는다 · `tcp_tw_recycle` "Linux 2.4 to Linux 4.11" · `tcp_rfc1337` · `tcp_fin_timeout`), ip-sysctl master(`tcp_tw_reuse` 0 · 1 · 2 와 "Default: 2" · `tcp_tw_reuse_delay` 1000 · `tcp_max_tw_buckets` "you _must_ not lower the limit artificially" · `tcp_fin_timeout` · `ip_local_port_range` 32768 · 60999), 리눅스 소스 master `include/net/tcp.h` · `net/ipv4/inet_timewait_sock.c`(`tw_timer` · ehash) · `net/ipv4/tcp_timer.c` `tcp_keepalive_timer`(CLOSE · SYN_SENT 만 뺀다), connect(2)(`EADDRNOTAVAIL`), accept(2)(`EMFILE`), getrlimit(2)("one greater than the maximum file descriptor number"), socket(7)(`SO_REUSEADDR`), IP_BIND_ADDRESS_NO_PORT(2const)("Linux 4.2"), ss(8)(`bucket`), OpenJDK `src/java.base/unix/native/libnio/ch/Net.c`(`EADDRNOTAVAIL` → `BindException`), Node.js `net` 문서, Bernat 2014("less than 10 MiB" · "2.5 MiB of additional memory" · "this duration is not tunable" · "useless for incoming connections" · "do not let clients close first"). 셈은 다시 했다(60999 − 32768 + 1 = 28,232 · ÷ 60 ≈ 470). 이 PC(리눅스 7.0)의 `tcp_tw_reuse` 2 · `ip_local_port_range` 32768 60999 를 보았다. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

본 것 · 문제 없음(고친 곳 없음).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:134 | 사실 | 대부분의 서버 프레임워크는 `SO_REUSEADDR` 를 기본으로 켠다 `[?]` — 글이 단 `[?]`. 프레임워크마다의 일이라 한 출처로 확정하지 못했다 | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 04 의 합과 검사

- 합: 사실 5 · 질문정답 1 · 낡음 2 · 이해 2 · 문장 1 · 구조 제안 1 · 확인하지 못함 8. 질문의 글은 한 곳도 고치지 않았다. 정답 파일도 고친 곳이 없다(고친 열한 곳이 모두 `2-summary.md`).
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(다섯 모두 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 21 의 정리 글 132줄 · 225줄과 정답 61줄 · 81줄이 Cloudflare 의 권고를 "`KEEPIDLE + KEEPINTVL × KEEPCNT`로 맞춘다" 로 적는다. 원문은 "slightly smaller than" 이다(19 에서 고친 것과 같은 문장) — 21 을 볼 때 맞춘다.
- `ss -o` 의 타이머 이름은 지금 여섯이다(`delack` 이 더해졌다). "on" 은 재전송 · early retransmit · TLP 만 뜻한다. 뒤 주제(21 · 22)가 타이머 이름을 늘어놓거나 지연 ACK 를 "on" 에 넣으면 같은 식으로 본다.
- 글이 "돌려 보면 ~ 가 보인다"고 적은 예시의 수는 글의 코드를 그대로 돌려 본다(16 의 RTO 예시는 코드가 내는 값과 어긋났다). 받아 둔 JDK 21 로 컴파일된다.
- 판에 달린 기본값이 판 없이 적힌 곳이 하나 더 나왔다(17 의 `tcp_rmem` — 6.16 에서 6MB → 32MB). 태그별 `ip-sysctl.rst`(v6.4 · v6.5 · v6.15 ~ v6.19 · v7.0 · master)가 받아 둔 원문에 있다.
- 근거의 "(§3)" 처럼 문서 이름 없이 절 번호만 적힌 곳은 앞 문장의 문서로 읽힌다. 그 문서에 그 낱말이 있는지 원문에서 찾아본다(18 에서 하나).
- 이 다섯 주제의 `[?]` 여덟은 모두 글이 스스로 단 것이고, 운영 경험의 일반화이거나 런타임의 글귀라 1차 출처로 확정하지 못했다.

## 묶음 05 (2026-12-23) — 21 ~ 26 (24 는 주제가 없다)

기준: `origin/main` a6b11ef7(작업 트리의 앞선 커밋 c1775c45 위에서). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 교재(Stevens 2판 · CS:APP 3판 · Kurose & Ross)의 장 · 절 번호는 원문을 열 수 없어 대조하지 못했다.

### 21-tcp-keepalive-and-user-timeout

본 것: `2-summary.md` 340줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

대조한 출처: RFC 9293 §3.8.4(MAY-5 · MUST-24 ~ 29 · SHLD-12 · MAY-6 · "SEG.SEQ = SND.NXT-1"), RFC 1122 §4.2.3.6(DISCUSSION 의 세 까닭), RFC 5482 §1 · §3.2("an advisory TCP option") · §3.3(Kind = 28) · §4.2("the keep-alive timer MUST be set to a value larger than that of the adopted USER TIMEOUT"), RFC 5382 REQ-5("MUST NOT be less than 2 hours 4 minutes"), RFC 9113 §6.7, RFC 6455 §5.5.2, tcp(7)(`tcp_keepalive_time` 7200 · `intvl` 75 · `probes` 9 · "approximately an additional 11 minutes" · `TCP_USER_TIMEOUT` 의 문단 전체 · `tcp_retries2` "between 13 to 30 minutes"), 커널 문서 nf_conntrack-sysctl("default 432000 (5 days)") · snmp_counter(`TcpExtTCPKeepAlive` · `TcpExtTCPAbortOnTimeout`), 리눅스 소스 master `net/ipv4/inet_diag.c`(타이머를 고르는 차례 — on · persist · keepalive · delack) · `include/net/inet_connection_sock.h` · `include/net/sock.h`, AWS NLB 문서("350 seconds" · "60-6000 seconds" · "the client receives a TCP RST packet" · "TCP keepalive packets to restart the idle timeout"), gRPC keepalive 가이드(표의 기본값 — `INT_MAX (Disabled)` · `7200000 (2 hours)` · `20000 (20 seconds)` · `300000 (5 minutes)` · `too_many_pings`), Node.js `net` 문서(v26.15.1 — "v26.4.0 Added the interval and count arguments" · "v13.12.0, v12.17.0 New defaults for TCP_KEEPCNT and TCP_KEEPINTVL" · "divided by 1000 and rounded down"), Java SE 21 `ExtendedSocketOptions`(`TCP_USER_TIMEOUT` 없음), Netty `EpollChannelOption.TCP_USER_TIMEOUT`, FreeBSD tcp(4), Cloudflare "When TCP sockets refuse to die". 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

앞 묶음이 남긴 일(Cloudflare 의 권고 문장을 "조금 작게"로 맞출 것)은 원문을 다시 읽고 **고치지 않았다**. 원문에는 두 문장이 다 있다 — 실험 절의 "the only sensible USER_TIMEOUT value is slightly smaller than: TCP_KEEPIDLE + TCP_KEEPINTVL * TCP_KEEPCNT" 와, 끝의 권고 목록의 "Set TCP_USER_TIMEOUT to TCP_KEEPIDLE + TCP_KEEPINTVL * TCP_KEEPCNT". 21 의 "≈ … 로 맞춘다 · 그래야 KEEPCNT 가 의미를 가진다"는 뒤 문장을 옮긴 것이라 틀리지 않다(19 의 "조금 작게"도 앞 문장을 옮긴 것이라 틀리지 않다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:76 | 사실 | "`TCP_KEEPIDLE`·`TCP_KEEPINTVL`·`TCP_KEEPCNT`는 리눅스 전용이다" → "모든 운영체제에 있는 옵션이 아니다(FreeBSD에는 같은 이름이 있다 — FreeBSD tcp(4)). tcp(7)는 이식성 있는 코드에서는 쓰지 말라고 적는다" · 근거 목록에 FreeBSD tcp(4) 한 줄 | FreeBSD tcp(4) 에 `TCP_KEEPIDLE` · `TCP_KEEPINTVL` · `TCP_KEEPCNT` 가 같은 이름으로 있다 <https://man.freebsd.org/cgi/man.cgi?query=tcp&sektion=4> · OpenBSD tcp(4) 에는 셋이 없다 <https://man.openbsd.org/tcp.4> · tcp(7) 의 문장은 "should not be used in code intended to be portable" 까지다 | 고침 |
| `2-summary.md`:169 | 낡음 | 재전송 타이머 `icsk_retransmit_timer` · keepalive 타이머 `icsk_keepalive_timer`(`include/net/inet_connection_sock.h`) → "6.18까지는 재전송이 `icsk_retransmit_timer`, keepalive가 `struct sock`의 `sk_timer`였다. 6.19부터는 재전송이 `struct sock`의 `tcp_retransmit_timer`, keepalive가 `icsk_keepalive_timer`다" | 태그별 `inet_connection_sock.h` 에서 `icsk_retransmit_timer` 가 나오는 줄 수 — v6.17 5 · v6.18 5 · v6.19 0 · v7.0 0. `icsk_keepalive_timer` 는 거꾸로 v6.18 에 없고 v6.19 에 있다. keepalive 를 찍는 `net/ipv4/inet_diag.c` 도 v6.18 은 `timer_pending(&sk->sk_timer)`, v6.19 는 `timer_pending(&icsk->icsk_keepalive_timer)` 다. master `include/net/sock.h` 에 `struct timer_list tcp_retransmit_timer;` <https://github.com/torvalds/linux/blob/master/include/net/sock.h> | 고침 |
| `2-summary.md`:85 ~ 86 | 이해 | 그림의 시간 줄이 t=350s → t=7200s → t=1000s 의 차례였다 → t=1000s 줄을 t=7200s 줄 앞으로, t=7200s 줄에 "(그 요청이 없었다면)" 을 더함 | 시간이 흐르는 차례. 1000초에 데이터를 보내면 idle 시간이 거기서 끊기므로 7200초의 probe 는 그 요청이 없을 때의 일이다 | 고침 |

문장 다듬기: 1줄 — "…'idle → probing → dead' 작은 상태 기계가 keepalive를 돈다" → "keepalive에는 'idle → probing → dead'라는 작은 상태 기계가 따로 돈다".

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 22-nagle-and-delayed-ack

본 것: `2-summary.md` 361줄 · `1-question.md` 19줄 · `3-answer.md` 78줄.

대조한 출처: RFC 896("41 byte packets (one byte of data, 40 bytes of header)" · "This 4000% overhead" · "the small-packet problem"), RFC 9293 §3.7.4(SHLD-7 · MUST-17 · "regardless of the PSH bit" · "Eff.snd.MSS bytes") · §3.8.6.3(SHLD-18 · MUST-40 · SHLD-19) · 부록 A.3("The TCP standard has not been updated to include this Nagle modification" · 참고 문헌 [68] draft-minshall-nagle-01), RFC 1122 §4.2.3.2("by a factor of 3"), 리눅스 소스 master `include/net/tcp.h`(`TCP_DELACK_MAX (HZ/5)` · `TCP_DELACK_MIN (HZ/25)` · `TCP_ATO_MIN`) · `net/ipv4/tcp_output.c`(`tcp_nagle_check()` 의 주석 "With Minshall's modification: all sent small packets are ACKed" · `tcp_minshall_check()` · `tcp_send_delayed_ack()`) · `net/ipv4/tcp_input.c`(`tcp_event_data_recv()`), tcp(7)(`TCP_NODELAY` · `TCP_CORK` "200 millisecond ceiling" · `TCP_QUICKACK` "This flag is not permanent" · `tcp_autocorking` "default: enabled; since Linux 3.14"), send(2)(`MSG_MORE`), ss(8)(`ato:`), Java SE 21 `StandardSocketOptions.TCP_NODELAY`("The default value of this socket option is FALSE"), Node.js `net` · `http` 문서("v18.0.0 The noDelay option now defaults to true"), Go `net` 문서("The default is true (no delay)"). 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

돌려 본 것: 이 PC(리눅스 7.0)의 loopback 에서 요청을 50바이트 + 30바이트 두 번에 쓰고 응답을 읽는 클라이언트를 서른 번 돌렸다. 첫 요청은 0.4ms, 둘째부터는 40.5 ~ 42.0ms 였다. 한 번에 쓰거나 `TCP_NODELAY` 를 켜면 모두 1ms 아래였다 — 글의 "리눅스 최소 40ms" · "연결 초반은 quickack" 과 맞는다(이 한 PC · loopback 에서 본 것).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:237 | 이해 | "(아래 표의 Go, Node `http` 서버)" → "(위 「런타임별 기본값」 표의 Go, Node `http` 서버)" | 그 표는 앞 절(「런타임별 기본값」)에 있고 이 줄 아래에는 표가 없다 | 고침 |
| `2-summary.md`:361 | 사실 | Stevens 2판의 장 번호 `[?]` — 글이 단 `[?]` | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 23-socket-api

본 것: `2-summary.md` 356줄 · `1-question.md` 19줄 · `3-answer.md` 86줄.

대조한 출처: socket(2)("the lowest-numbered file descriptor not currently open"), listen(2)("silently capped" · "Since Linux 5.4, the default in this file is 4096; in earlier kernels, the default value is 128" · "ECONNREFUSED or … the request may be ignored"), accept(2), connect(2), send(2), recv(2)("any data available, up to the requested amount"), write(2)(partial write), socket(7)(`SO_SNDBUF` · `SO_RCVBUF` "The kernel doubles this value" · `SO_REUSEADDR` "except when there is an active listening socket" · `SO_REUSEPORT` "since Linux 3.9" · NOTES 의 "set both in the previous program … and in the program that wants to reuse the port" · 타임아웃 뒤 "the amount of data transferred"), ip(7)("unavailable for some time after closing, unless the SO_REUSEADDR flag has been set" · 자동 bind), epoll(7), 커널 문서 snmp_counter(`TcpExtListenOverflows` · `TcpExtListenDrops`), 리눅스 소스 master `net/socket.c`(`__sys_accept4_file()` 의 `FD_ADD(flags, do_accept(…))`) · `include/linux/file.h`("This allocates a new fd and only evaluates @_file_owned if the allocation succeeded") · `net/ipv4/tcp_diag.c`(`sk_ack_backlog` · `sk_max_ack_backlog`) · `include/net/sock.h`(`sk_receive_queue` · `sk_write_queue` · `tcp_rtx_queue`) · `include/linux/tcp.h`(`out_of_order_queue`), libuv v1.x `src/unix/stream.c`(`uv__emfile_trick`) · `src/unix/tcp.c`(`SO_REUSEADDR`), Java SE 21 `ServerSocket`("the initial setting of SO_REUSEADDR is not defined") · `WritableByteChannel`, Node.js `net` 문서("Returns false if all or part of the data was queued in user memory"). 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

돌려 본 것(이 PC · 리눅스 7.0): ① 서버가 먼저 닫아 TIME-WAIT 가 남은 포트에 다시 bind — 앞 프로그램과 새 프로그램이 `SO_REUSEADDR` 를 (안 켬 · 안 켬) (안 켬 · 켬) (켬 · 안 켬) 이면 `Address already in use`, (켬 · 켬) 일 때만 성공했다. ② 살아 있는 리슨 소켓이 있으면 둘 다 켜도 실패했다. ③ fd 한도를 낮춰 `accept()` 가 `Too many open files` 로 실패한 뒤 한도를 되돌리면 같은 연결이 큐에서 나왔다. 셋 다 글과 맞는다.

본 것 · 사실 · 질문정답 · 낡음에 문제 없음.

문장 다듬기: 1줄 — "도착 세그먼트를 연결 소켓에 연결할 때 (…)로 찾는다" → "도착한 세그먼트가 어느 연결 소켓의 것인지를 (…)로 찾는다"(`2-summary.md`:150).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 25-kernel-network-stack

본 것: `2-summary.md` 314줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

대조한 출처: packagecloud "Receiving Data"("The default value on Linux 3.13.0 is 300" · "will, for most drivers, take the interface down and then bring it back up" · "unrealistically large incoming packet sizes … GRO enabled" · `__netif_receive_skb_core` 와 `AF_PACKET` 탭 · "not labeled and could change between kernel releases" · "you could very easily lock yourself out" · "a sample sysctl.conf … probably not the best way") · "Sending Data"(`pfifo_fast` · `mq` · `dev_hard_start_xmit` 의 `dev_queue_xmit_nit` · `txqueuelen`), 커널 문서 master `napi.rst`("Drivers should keep the interrupts masked after scheduling" · "skb Tx processing should happen regardless of the budget" · threaded · busy polling) · `scaling.rst`("low order bits of the computed hash … (usually a Toeplitz hash)" · "helps even out the traffic distribution when queue count is not a power of two" · irqbalance · `rps_cpus` "RPS is disabled when it is zero") · `driver.rst`("Stop queues in advance") · `sysctl/net.rst`(`netdev_budget` · `netdev_budget_usecs` · `default_qdisc` "physical multiqueue interfaces still use mq as root qdisc") · `ip-sysctl.rst`(`unres_qlen_bytes` "added in linux 3.3" · `unres_qlen` "deprecated in linux 3.3") · `kapi.rst`, 리눅스 소스 master `include/uapi/linux/if_link.h`(`rx_dropped` · `rx_missed_errors` 의 주석 — "since procfs folds those two counters together" · "Folded into the "drop" counter in /proc/net/dev") · `include/linux/skbuff.h`(`struct sk_buff_head` — `next` · `prev` · `qlen` · `lock` · `skb_cow_head` · `pskb_expand_head`), iproute2 `ip/ipaddress.c`(RX 줄의 `dropped` · `missed`), send(2). 이 PC 의 `ip -s link` 가 RX 줄에 `dropped` 와 `missed` 를 따로 찍는 것 · `netdev_budget` 300 을 보았다. 질문과 정답은 정리 글과 어긋나는 곳이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:312 ~ 314 | 이해 | 근거 목록에서 `include/linux/skbuff.h` 줄이 iproute2 줄 아래에 들여 써져 iproute2 의 파일처럼 읽혔다 → "Linux 커널 소스" 아래(`if_link.h` 줄 다음)로 옮김 | `skbuff.h` 는 커널의 파일이다(그 줄의 링크도 torvalds/linux) | 고침 |

문장 다듬기: 1줄 — "드라이버는 NAPI를 예약하고, 폴링이 끝날 때까지 인터럽트를 가려 두라고 권고된다" → "드라이버는 NAPI를 예약한다. 폴링이 끝날 때까지 인터럽트를 가려 두라는 것이 커널 문서의 권고다"(`2-summary.md`:74).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 26-packet-journey

본 것: `2-summary.md` 345줄 · `1-question.md` 19줄 · `3-answer.md` 92줄.

대조한 출처: RFC 1812 §5.3.1(아래 표의 대목), RFC 1624, RFC 5737, 커널 문서 ip-sysctl(`ip_default_ttl` "Default: 64" · `rp_filter` 의 0 · 1 · 2 와 "If using asymmetric routing or other complicated routing, then loose mode is recommended"), 리눅스 소스 `net/ipv4/arp.c`(`arp_error_report`) · `net/ipv4/route.c`(`ipv4_link_failure` → `ipv4_send_dest_unreach`) · `net/ipv4/tcp_ipv4.c`(`EHOSTUNREACH`), connect(2), traceroute(8)(`-T` · 다른 방식에만 붙은 "This method is allowed for unprivileged users"), mtr 의 도움말(`-r` · `-w` · `-z` · `-c` · `-T`). 이 PC 에는 `traceroute` 가 없어 `-T` 가 root 를 요구하는지는 돌려 보지 못했다(글의 말은 man 페이지의 풀이로 읽었다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:126 | 질문정답 | 질문 5 가 "RFC 1812의 규범 수준(MUST/MAY)"을 묻고 정답이 MAY(1초 넘게 붙잡으면 초마다 1씩 더) · 멀티캐스트 조건 · Code 0 을 적는데 정리 글에는 MUST 둘뿐이었다 → 정리 글에 "패킷을 1초 넘게 붙잡았다면 초마다 1씩 더 줄여도 된다(MAY)" · "목적지가 멀티캐스트가 아니면" · "(Code 0)" 을 더함 | RFC 1812 §5.3.1 "If it holds a packet for more than one second, it MAY decrement the TTL by one for each second. If the TTL is reduced to zero (or less), the packet MUST be discarded, and if the destination is not a multicast address the router MUST send an ICMP Time Exceeded message, Code 0 (TTL Exceeded in Transit) message to the source." <https://www.rfc-editor.org/rfc/rfc1812> | 고침 |
| `2-summary.md`:186 | 이해 | "(아래 4번)" → "(아래 장애 시나리오 4)" | "적용" 절에도 번호가 있어(1 ~ 3) 어느 4번인지 바로 읽히지 않았다. NAT 상태 만료는 「장애 시나리오와 대처」의 4 다 | 고침 |
| `2-summary.md`:302 | 이해 | "수신 호스트의 역경로 필터" → "SYN-ACK를 받는 쪽(클라이언트나 중간 라우터)의 역경로 필터" | 이 시나리오에는 받는 쪽이 둘이다(SYN 을 받는 서버 · SYN-ACK 를 받는 클라이언트). 정답 9 는 "클라이언트 쪽(또는 중간) 호스트"라고 적는다 | 고침 |
| `2-summary.md`:343 | 사실 | Kurose & Ross 8판의 절 번호 `[?]` — 글이 단 `[?]` | — | 확인하지 못함 |
| `2-summary.md`:345 | 사실 | 『성공과 실패를 결정하는 1%의 네트워크 원리』가 커리큘럼 지정 교재인지 `[?]` — 글이 단 `[?]` | — | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 05 의 합과 검사

- 합: 사실 1 · 질문정답 1 · 낡음 1 · 이해 5 · 문장 3 · 구조 제안 0 · 확인하지 못함 3. 질문의 글은 한 곳도 고치지 않았다. 정답 파일도 고친 곳이 없다(고친 열한 곳이 모두 `2-summary.md`).
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(다섯 모두 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과(처음 한 번은 1개가 실패했고 곧바로 다시 돌린 네 번은 모두 통과했다 — 이 묶음은 스크립트를 건드리지 않았고, 같은 PC 에서 다른 작업이 함께 돌던 때다. 어느 테스트였는지는 출력을 끝 세 줄만 받아 남기지 못했다) · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 앞 묶음이 남긴 "고칠 것"도 원문을 다시 열어 본다. 21 의 Cloudflare 권고는 원문에 두 문장("slightly smaller than" · "Set TCP_USER_TIMEOUT to …")이 다 있어 고치지 않았다.
- "리눅스 전용"이라는 말은 옵션마다 본다. tcp(7) 의 문장은 "이식성 있는 코드에서는 쓰지 말라"까지이고, keepalive 세부 옵션 셋은 FreeBSD 에도 같은 이름으로 있다. `TCP_CORK` · `MSG_MORE` · `TCP_QUICKACK` 은 이번에 다른 운영체제의 문서를 열어 보지 않았다(22 는 그대로 두었다).
- 커널 구조체의 필드 이름은 판에 따라 바뀐다(6.19 에서 재전송 타이머는 `struct sock` 으로, keepalive 타이머는 `struct inet_connection_sock` 으로 옮겨 갔다). 글이 필드 이름과 파일을 함께 적으면 master 와 태그를 둘 다 본다. `gh api` 로 태그별 파일을 받을 수 있다.
- "아래 표" · "아래 4번" 같은 가리킴말이 이 영역에서 계속 나온다(22 · 26). 가리키는 것이 정말 그 방향에 있는지, 번호가 둘 이상의 절에 있는지 본다.
- 질문이 "MUST/MAY" 처럼 갈래를 이름으로 묻는데 정리 글에 한쪽만 있는 꼴이 나왔다(26 의 질문 5). 질문의 괄호 안 낱말을 정리 글에서 하나씩 찾아본다.
- 받아 둔 원문에 packagecloud 두 글 · 커널 문서 `napi` · `scaling` · `driver` · `kapi` · gRPC keepalive · AWS NLB · Node `net` · `http`(v26.15.1) · libuv `stream.c` · `tcp.c` · iproute2 `ipaddress.c` 가 더해졌다.

## 묶음 06 (2026-12-23) — 27 ~ 31

기준: `origin/main` a6b11ef7(작업 트리의 앞선 커밋 ab3bb961 위에서). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 교재(Kurose & Ross)의 절 번호는 원문을 열 수 없어 대조하지 못했다. 이 묶음에서 가장 큰 것은 둘이다 — TLS 1.3 의 정본이 2026년 7월에 RFC 8446 에서 RFC 9846 으로 옮겨 가 4장의 절 번호가 달라진 것(29 · 30 · 31), JDK 24 부터 보안 관리자를 켤 수 없어 JVM 이름 캐시의 "영원히" 기본값이 없어진 것(28).

### 27-dns-resolution

본 것: `2-summary.md` 319줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

대조한 출처: RFC 1034 §3.6.2("If a CNAME RR is present at a node, no other data should be present") · §4.2.1(glue — "only necessary if the name server's name is "below" the cut") · §4.3.1("All name servers must implement non-recursive queries" · "RA bit, is set or cleared by a name server in all responses … RA signals availability rather than use"), RFC 2181 §10.1("may have no other data"), RFC 7766 §4("it takes the TC flag as an indication that it should retry over TCP instead") · §5("MUST support both UDP and TCP transport"), RFC 8914 §4.7 · §4.23, RFC 4035 §3.2.2 · §5.5("MUST return RCODE 2"), IANA "Root Servers"("a network of hundreds of servers … 13 named authorities"), resolv.conf(5)(MAXNS 3 · `timeout` 5 · `attempts` 2 · "If no nameserver entries are present, the default is to use the name server on the local machine"), Node `dns` 문서(`ENOTFOUND` 와 "no available file descriptors" · 스레드풀) · `lib/internal/errors.js`(`UV_EAI_NODATA` · `UV_EAI_NONAME` 만 `ENOTFOUND`), JEP 418("By default, InetAddress uses the operating system's native resolver"), BIND 9 dig 매뉴얼("+cd is equivalent to +cdflag" · "Recursion is automatically disabled when the +nssearch or +trace query option is used") · `bin/dig/dighost.c`("Truncated, retrying in TCP mode." · "no servers could be reached"), glibc `resolv/res_query.c`(`SERVFAIL` → `TRY_AGAIN`) · `nss/getaddrinfo.c`(`TRY_AGAIN` → `EAI_AGAIN`).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:239 | 질문정답 | 질문 8 이 "`dig`로 좁히는 순서"를 묻고 정답의 넷째 걸음이 `dig +cd` 인데 정리 글에는 `+cd` 가 없었다(근거 목록에 RFC 4035 §3.2.2 만 있었다) → 「장애 시나리오 1」의 대처에 "DNSSEC이 의심되면 `dig +cd <이름>`으로 검증을 끈 결과와 비교한다 … CD 없이는 SERVFAIL인데 `+cd`를 주었을 때 답이 온다면 DNSSEC 검증 실패다" 한 줄을 더함 | RFC 4035 §5.5 "the name server MUST return RCODE 2 to the originating client. However, it MUST return the full response if and only if the original query had the CD bit set" <https://www.rfc-editor.org/rfc/rfc4035> · dig 매뉴얼 "+cd is equivalent to +cdflag" <https://bind9.readthedocs.io/en/latest/manpages.html> | 고침 |
| `2-summary.md`:89 | 이해 | "NS 서버의 이름이 그 영역 안에 있을 때" → "NS 서버의 이름이 위임되는 영역 안에 있을 때(예: `example.com`의 NS가 `ns1.example.com`), 부모가 …" | "그 영역"이 앞 줄의 어느 영역인지 읽히지 않았다. 정답 4 는 "위임되는 영역 안"이라고 적는다 · RFC 1034 §4.2.1 "below the cut" | 고침 |

문장 다듬기: 1줄 — "별명 이름에는 DNSSEC 레코드 외에 다른 데이터가 "may have no other data"라고 명확히 했다" → "별명 이름은 DNSSEC 레코드 말고는 다른 데이터를 가질 수 없다("may have no other data")고 분명히 했다"(`2-summary.md`:145).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 28-dns-caching-and-ttl

본 것: `2-summary.md` 311줄 · `1-question.md` 18줄 · `3-answer.md` 88줄.

대조한 출처: RFC 2181 §5.2 · §8(0 ~ 2147483647), RFC 2308 §3("the minimum of the MINIMUM field of the SOA record and the TTL of the SOA itself") · §5("Values of one to three hours … Values exceeding one day have been found to be problematic"), RFC 8767 §4("SHOULD be capped on the order of days to weeks, with a recommended cap of 604,800 seconds (7 days)" · "MUST set the TTL of each expired record … to a value greater than 0, with a RECOMMENDED value of 30 seconds") · §5("The suggested value is between 1 and 3 days"), resolv.conf(5)(`ndots` 기본 1), Kubernetes "DNS for Services and Pods"(파드 resolv.conf 의 예 · `dnsConfig`), CoreDNS `cache`(3600 · 1800 · `serve_stale` · `prefetch`), nginx upstream 문서("Prior to version 1.27.3, this parameter was available only as part of our commercial subscription"), Unbound `cache-min-ttl`("longer than the domain owner intended"), nscd.conf(5), AWS SDK for Java("a TTL value of 5 seconds" · "cannot be set with the -D command-line flag"), Node `dns` 문서(`ttl` 옵션), Oracle Java Networking 문서(21 ~ 25 판), OpenJDK `java.security` · `InetAddressCachePolicy.java`(jdk-21-ga 와 master), JEP 486. 이 PC 의 JDK 21.0.5 와 25.0.1 로 `InetAddressCachePolicy.get()` 을 찍어 둘 다 30 임을 보았고, 25 는 `-Djava.security.manager` 를 주면 시작하지 못함을 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:97 ~ 99 · 308 ~ 309 | 낡음 | "Oracle 문서: … 보안 관리자가 설치돼 있으면 −1(영원히)" → "Oracle 문서(Java 21): …" + "JDK 24부터는 보안 관리자를 켤 수 없다(JEP 486). 그래서 "영원히"가 기본이 되는 경우가 없어졌고, Oracle 문서의 표도 Java 24부터 기본값을 30으로 적는다" · 근거 목록에 Java 25 판과 JEP 486 을 더함 | Oracle 문서의 표: 21 ~ 23 판은 기본값 "-1" 과 "The default value is -1 (forever) if a security manager is installed and implementation-specific if no security manager is installed", 24 · 25 판은 "30" <https://docs.oracle.com/en/java/javase/25/core/java-networking.html> · OpenJDK master `InetAddressCachePolicy.java` 는 `cachePolicy = DEFAULT_POSITIVE`(30)이고 jdk-21-ga 는 `cachePolicy = FOREVER` 뒤 `System.getSecurityManager() == null` 이면 30 · JEP 486(Release 24) <https://openjdk.org/jeps/486> | 고침 |
| `2-summary.md`:225 | 낡음 | "보안 관리자가 설치된 환경이면 기본값이 "영원히"(−1)다(Oracle 문서)" → "JDK 23까지는 … (Oracle 문서, Java 21). JDK 24부터는 보안 관리자를 켤 수 없어 이 경우가 없다" | 위와 같다 | 고침 |
| `2-summary.md`:210 | 사실 | 끝에 점이 붙은 이름이 `Host` 헤더 · SNI 에 그대로 들어가는지 `[?]` — 글이 단 `[?]` | 클라이언트마다 다른 동작이라 한 출처로 가릴 수 없었다 | 확인하지 못함 |

문장 다듬기: 1줄 — "만료된 답을 TTL 30초(권장)로 붙여 돌려준다" → "만료된 답에 TTL 30초(권장)를 붙여 돌려준다"(`2-summary.md`:138).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 29-tls-handshake

본 것: `2-summary.md` 530줄 · `1-question.md` 19줄 · `3-answer.md` 131줄.

대조한 출처: RFC 8446 과 RFC 9846 의 원문을 나란히 놓고 보았다 — §1.2("all public-key based key exchange mechanisms now provide forward secrecy") · §4.1.2("version intolerance" · `legacy_version` 0x0303) · §4.1.3(하향 표식 `44 4F 57 4E 47 52 44 01`) · §4.1.4("a second HelloRetryRequest … MUST abort the handshake with an "unexpected_message" alert") · §4.4.2.2("clients SHOULD send this extension, when applicable") · §6 의 alert 번호 · §8("would accept 0-RTT for the same 0-RTT handshake at most once" · "MUST only send early data which they deem safe to be replayed" · "The second class of attack cannot be prevented at the TLS layer") · §8.2("MUST respond to apparent replay by rejecting 0-RTT but MUST NOT abort the handshake") · §9.2("Servers MAY require clients to send a valid "server_name" extension …") · 부록 A · B.4(암호군 다섯). 이 문장들은 RFC 9846 에도 거의 같은 글자로 있다(다른 곳: SNI 를 보내라는 문장의 끝이 "when applicable" 에서 "when the server is identified by name" 으로 바뀌었다). RFC 5246 §7.3 · §7.4.7.1, RFC 6066 §3("SHOULD take one of two actions" · "Literal IPv4 and IPv6 addresses are not permitted"), RFC 7301 §3.2, RFC 8470 §3 · §4("MUST NOT send unsafe methods (or methods whose safety is not known) in early data") · §5.1 · §5.2, RFC 5869, RFC 9849(2026년 3월), nginx `ngx_http_ssl_module`(`ssl_protocols` 기본 "TLSv1.2 TLSv1.3" · "used by default since 1.23.4" · `ssl_early_data off` · `ssl_reject_handshake`) · "Configuring HTTPS servers", OpenSSL `s_client` 문서(3.0 과 master — "Note on Non-Interactive Use" · "This is the default since OpenSSL 1.1.1") · `apps/lib/s_cb.c`(3.0 과 master 모두 ALPN 을 찍는 줄이 없다), curl `lib/vtls/openssl.c`("SSL: no alternative certificate subject name matches target %s '%s'"). Java · Node 의 코드 예는 조각이라 돌리지 않고 API 이름만 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:38 · 514 ~ 515 | 낡음 | 글 전체가 RFC 8446 의 절 번호로 근거를 단다 → 첫 그림 바로 위에 "다른 RFC를 밝히지 않은 절 번호는 RFC 8446의 것이다. 2026년 7월에 이를 대체한 RFC 9846은 내용은 거의 같지만 4장의 절 번호가 다르다" 한 줄(이 글은 RFC 8470 · 7301 · 6066 의 절도 달아서 "다른 RFC를 밝히지 않은"으로 좁혔다) · 근거 목록에 대체된 사실과 번호 대응(§1.2 → §1.3 · §4.1.x → §4.2.x · §4.2.x → §4.3.x · §4.4.1 → §4.1 · §4.4.2.2 → §4.5.1.2 · §4.4.3 → §4.5.2 · §4.4.4 → §4.5.3 · §4.6.1 → §4.7.1 · D.4 → E.4 · 이름 Master Secret → Main Secret, `resumption_master_secret` → `resumption_secret`)을 더함 | RFC 9846 머리 "Obsoletes: 5077, 5246, 6961, 7627, 8422, 8446 … July 2026" · §1.2 "a minor update to TLS 1.3 that retains the same version number and is backward compatible … removes the use of the term "master" as applied to secrets in favor of the term "main"" <https://www.rfc-editor.org/rfc/rfc9846> · 두 문서의 절 제목을 줄 단위로 맞대어 보았다(§5 ~ §9 는 번호가 같다) | 고침 |
| `2-summary.md`(절 번호가 든 줄 47) · `3-answer.md`(24) | 구조 | 본문의 절 번호를 RFC 9846 의 것으로 모두 옮기는 안. 옮길 곳이 많고 정답 글 · 다른 주제(30 · 31 · 32 · 43 · 52 · security/06 · 07 · 29)와 함께 바꿔야 해서 이번에는 대응 표만 달았다 | 위와 같다 | 제안 |
| `2-summary.md`:260 | 이해 | "치명 `unrecognized_name`(112)로 끊거나" → "치명(fatal — 연결을 끝내는 등급) alert `unrecognized_name`(112)를 보내 끊거나" | "치명"이 풀이 없이 처음 나왔다(뒤의 "치명 alert"보다 앞) · RFC 6066 §3 "sending a fatal-level unrecognized_name(112) alert" | 고침 |
| `2-summary.md`:305 | 이해 | "Extract는 엔트로피를 고른 키로 압축한다" → "Extract는 입력 키 재료에 흩어져 있는 엔트로피를 짧은 의사 난수 키 하나로 모은다" | "고른"이 "골라낸"으로도 "균일한"으로도 읽혔다 · RFC 5869 §1 "to "concentrate" the possibly dispersed entropy of the input keying material into a short, but cryptographically strong, pseudorandom key" <https://www.rfc-editor.org/rfc/rfc5869> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 30-x509-and-chain-validation

본 것: `2-summary.md` 377줄 · `1-question.md` 19줄 · `3-answer.md` 109줄.

대조한 출처: RFC 5280 §4.1.2.5("from notBefore through notAfter, inclusive") · §4.2("MUST reject the certificate if it encounters a critical extension it does not recognize") · §6.1("certificate 1 is issued by the trust anchor" · "A certificate MUST NOT appear more than once in a prospective certification path" · "The procedure performed to obtain this sequence of certificates is outside the scope of this specification"), RFC 9525 §6.3("The wildcard character appears only as the complete content of the left-most label" · "can only match one label") · §6.4 · 부록 A, RFC 8446 §4.4.2("a certificate that specifies a trust anchor MAY be omitted"), OpenSSL `crypto/x509/x509_txt.c`(3.5 는 "certificate is not yet valid", 3.6 과 master 는 "… or the system clock is incorrect") · `X509_check_host(3)`("the default is to use the subject DN when no corresponding subject alternative names are present"), Oracle JSSE 가이드("do not automatically verify that the host name in a URL matches" · "Since JDK 7, the HTTPS endpoint identification is enforced during handshaking for HttpsURLConnection by default" · `jssecacerts` → `cacerts`) · PKI 가이드(`com.sun.security.enableAIAcaIssuers` "disabled by default"), Node `tls` 문서("the default list would be completely replaced") · CLI 문서("Neither the well known nor extra certificates are used when the ca options property is explicitly specified" · `--use-system-ca`), Let's Encrypt DST 문서("In OpenSSL 1.0.x, a quirk in certificate verification"), NVD CVE-2011-0228. 이 PC 의 OpenSSL 3.0.13 으로 `x509 -ext subjectAltName,basicConstraints` 와 `verify -verify_hostname` 을 돌려 SAN `*.example.com` 에 `api.example.com` 은 통과, `a.b.example.com` 과 `example.com` 은 "error 62 … hostname mismatch" 임을 보았다. Java 예는 JDK 17 에서 컴파일됨을 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:113 | 이해 | "호스트명 검증(§5)이 한다" → "호스트명 검증(이 글의 5번 절)이 한다" | 바로 앞 문장이 "RFC 5280은 …"이고 이 절의 다른 `§` 는 모두 RFC 의 절이라 RFC 5280 §5(CRL)로 읽혔다 | 고침 |
| `2-summary.md`:114 | 사실 | "(iOS 4.3.5 이전, CVE-2011-0228)" → "(iOS 4.2.10 이전과 4.3.x의 4.3.5 이전, CVE-2011-0228)" | NVD "Apple iOS before 4.2.10 and 4.3.x before 4.3.5 does not check the basicConstraints parameter" <https://nvd.nist.gov/vuln/detail/CVE-2011-0228> | 고침 |
| `2-summary.md`:365 | 낡음 | 근거 목록의 RFC 8446 줄에 "2026년 7월에 RFC 9846이 대체했다. 새 판에서는 §4.4.2가 §4.5.1, §4.4.2.4가 §4.5.1.3이고 §6.2는 그대로다"를 더함 | RFC 9846 의 절 제목("4.5.1. Certificate" · "4.5.1.3. Receiving a Certificate Message" · "6.2. Error Alerts") <https://www.rfc-editor.org/rfc/rfc9846> | 고침 |
| `1-question.md`:6 | 구조 | 질문 2 가 "호스트명 검증에 쓰이는 확장을 두 개 이상"이라 묻는데 정리 글에서 호스트명 검증에 쓰이는 확장은 `subjectAltName` 하나다(정답은 "넓게 보면 `extKeyUsage`"로 채운다). "체인 검증에 쓰이는 확장 둘 이상과 호스트명 검증에 쓰이는 확장"으로 바꾸는 안 | 정리 글 「5. 호스트명 검증」 · 정답 2 | 제안 |
| `2-summary.md`:144 | 사실 | "OpenSSL·Node·curl: 보통 AIA를 따라가지 않는다 `[?]`" — 글이 단 `[?]` | curl 의 `docs/SSLCERTS.md` · `TODO.md` · `KNOWN_BUGS.md` 를 받아 보았으나 AIA 를 적은 줄이 없었다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 31-revocation-ocsp-ct

본 것: `2-summary.md` 333줄 · `1-question.md` 19줄 · `3-answer.md` 108줄.

대조한 출처: RFC 5280 §4.2.1.13 · §5.1.2.5("Conforming CRL issuers MUST include the nextUpdate field in all CRLs" · "The next CRL could be issued before the indicated date") · §5.3.1(사유 코드의 번호), RFC 6960 §2.2("does not necessarily mean that the certificate was ever issued" · "This state MAY also be returned if the associated CA has no record of ever having issued" · Trusted Responder) · §2.3("These messages are not signed") · §4.2.2.1("If nextUpdate is not set, the responder is indicating that newer revocation information is available all the time"), RFC 6066 §8, RFC 8446 §4.4.2.1, RFC 7633 §4.2.3.1, RFC 6962 §3.1("a special critical poison extension"), RFC 9162 §1("The logs do not themselves prevent misissuance") · §2.1.1(`HASH(0x00 || d[0])` · `HASH(0x01 || …)`) · §4.8 · §6, Let's Encrypt "Ending OCSP Support in 2025"(세 날짜) · "Decreasing Certificate Lifetimes to 45 Days"(2026-05-13 · 2027-02-10 · 2028-02-16) · "Profiles"(`classic` 90일 · `tlsserver` 45일 · `shortlived` "6ish days"), CA/Browser Forum SC-081v3 · DigiCert 의 일정 표(200일 2026-03-15 · 100일 2027-03-15 · 47일 2029-03-15), Chromium "CRLSets"("Online (i.e. OCSP and CRL) checks are not generally performed by Chrome"), Chrome CT 정책("<= 180 days 2 · > 180 days 3" · "at least two SCTs must be issued from distinct CT log operators"), Mozilla Hacks CRLite 글, nginx `ssl_stapling` 들(기본 `off` · `resolver`), Oracle JSSE · PKI 가이드(`com.sun.net.ssl.checkRevocation` · `ocsp.enable` · `com.sun.security.enableCRLDP`), OpenJDK `RevocationChecker.java`("Unable to determine revocation status due to network error"), Chromium `net_error_list.h`(`CERTIFICATE_TRANSPARENCY_REQUIRED, -214`). 이 PC 의 OpenSSL 3.0.13 으로 `x509 -ext crlDistributionPoints,ct_precert_scts` · `-ocsp_uri` 가 받아들여짐을 보았고, Java 예는 JDK 17 에서 컴파일됨을 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:28 | 낡음 | "공인 인증서 최대 수명이 2026년부터 단계적으로 줄어든다" → "공인 인증서 최대 수명은 2026년 3월에 200일로 줄었고, 2029년 47일까지 단계적으로 더 줄어든다" | 오늘(2026-12-23)은 첫 단계가 지난 뒤다 · DigiCert 표 "200 days Between March 15, 2026, and March 15, 2027 … 47 days After of March 15, 2029" <https://knowledge.digicert.com/alerts/public-tls-certificates-199-day-validity> | 고침 |
| `2-summary.md`:137 · 327 | 낡음 | "`tlsserver` 프로필은 2026-05-13부터 45일 인증서" → "`tlsserver` 프로필은 2026-05-13에 45일 인증서로 바꾼다고 했고, 프로필 문서의 지금 값도 45일이다" · 근거 목록에 "Profiles" 문서를 더함 | 공지 "May 13, 2026: Let's Encrypt will switch our tlsserver ACME profile to issue 45-day certificates" · 프로필 문서의 `tlsserver` 표 "Validity Period 45 days"(`classic` 은 아직 90 days) <https://letsencrypt.org/docs/profiles/> | 고침 |
| `2-summary.md`:322 | 낡음 | 근거 목록의 RFC 8446 §4.4.2.1 에 "(2026년 7월에 RFC 9846이 대체 — 새 판의 §4.5.1.1)"을 더함 | RFC 9846 "4.5.1.1. OCSP Status and SCT Extensions" <https://www.rfc-editor.org/rfc/rfc9846> | 고침 |
| `2-summary.md`:117 | 사실 | "Firefox는 137 버전부터 CRLite를 쓴다" → "Firefox는 데스크톱 137 버전부터 CRLite를 쓴다" | Mozilla Hacks "We enabled CRLite for all Firefox desktop (Windows, Linux, MacOS) users starting in Firefox 137 … We are hopeful that we can replicate our success in other, more constrained, environments as well" <https://hacks.mozilla.org/2025/08/crlite-fast-private-and-comprehensive-certificate-revocation-checking-in-firefox/> | 고침 |
| `2-summary.md`:81 | 이해 | "soft-fail 대 hard-fail(§4)" → "soft-fail 대 hard-fail(아래 4번 절)" | 이 절의 다른 `§` 는 모두 RFC 6960 의 절이라 RFC 의 §4 로 읽혔다 | 고침 |
| `2-summary.md`:260 | 사실 | "nginx는 첫 요청 때 응답을 가져오기 시작한다 `[?]`" — 글이 단 `[?]` | nginx 문서에는 이 동작을 적은 문장이 없다. 소스는 이번에 열어 보지 않았다 | 확인하지 못함 |

문장 다듬기: 1줄 — "RFC 9162(CT 2.0, Experimental)가 6962를 대체 문서로 냈다" → "RFC 9162(CT 2.0, Experimental)가 6962를 대체하는 문서로 나와 있다"(`2-summary.md`:161).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 3 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 06 의 합과 검사

- 합: 사실 2 · 질문정답 1 · 낡음 7 · 이해 5 · 문장 3 · 구조 제안 2 · 확인하지 못함 3. 질문의 글은 한 곳도 고치지 않았다. 정답 파일도 고친 곳이 없다(고친 곳이 모두 `2-summary.md`).
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(27 · 29 · 30 · 31 은 10, 28 은 9)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- **RFC 8446 을 드는 주제가 더 있다**(32 · 43 · 52). 2026년 7월의 RFC 9846 이 대체했고 4장의 절 번호가 다르다 — 29 의 근거 목록에 적은 대응 표를 그대로 쓰면 된다. 문장은 두 판이 거의 같아서(이번에 본 열 몇 곳은 글자까지 같았다) 고칠 것은 번호와 "대체됐다"는 한 줄이다. RFC 5246 · 5077 · 6961 · 7627 · 8422 도 같은 문서가 obsolete 로 돌렸다.
- 근거가 "RFC … §n" 으로 줄지어 나오는 절 안에서 `(§4)` · `(§5)` 가 **이 글의 절**을 가리키는 꼴이 두 번 나왔다(30 · 31). `§` 가 붙은 번호는 어느 문서의 것인지 하나씩 본다.
- 날짜가 박힌 일정(인증서 수명 단축 · Let's Encrypt 의 프로필)은 오늘 기준으로 지난 날짜가 "~부터" · "예정"의 말투로 남아 있는지 본다. 32 가 같은 일정(ARI · 45일)을 다룬다.
- Java 의 기본값은 판을 적는다. 보안 관리자에 기대는 문장은 JDK 24 부터 성립하지 않는다(JEP 486).
- 이 PC 에는 sdkman 아래에 JDK 17 · 21 · 25 가 있다(`PATH` 에는 없다). Java 21 의 예를 컴파일하고 돌려 볼 수 있다.
- 받아 둔 원문에 RFC 1034 · 2181 · 2308 · 4035 · 5246 · 5280 · 5869 · 6066 · 6960 · 6962 · 7301 · 7633 · 8446 · 8470 · 8767 · 8914 · 9162 · 9525 · 9608 · 9773 · 9846 · 9849, OpenSSL `x509_txt.c`(3.5 · 3.6 · master) · `s_cb.c` · `s_client` 문서, nginx ssl · upstream 문서, Oracle JSSE · PKI · Networking(21 ~ 25), Node `dns` · `tls` · `cli`, Let's Encrypt 글 넷, Chrome CT 정책, CoreDNS `cache`, Kubernetes DNS 문서가 더해졌다.

## 묶음 07 (2026-12-23) — 32 ~ 36

기준: `origin/main` a6b11ef7(작업 브랜치의 앞 커밋 9487c7aa 위에서 시작). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 이 PC 에서 돌려 본 코드는 없다(조각 예라 API 이름과 설정 이름을 문서 · 소스와 대조했다).

### 32-mtls-and-cert-operations

본 것: `2-summary.md` 365줄 · `1-question.md` 19줄 · `3-answer.md` 118줄.

대조한 출처: RFC 8446 과 RFC 9846 을 나란히 — §4.3.2("This message, if sent, MUST follow EncryptedExtensions") · §4.4.2("the client MUST send a Certificate message containing no certificates … A Finished message MUST be sent regardless") · §4.4.2.4("the server MAY at its discretion either continue the handshake without client authentication, or abort the handshake with a "certificate_required" alert … (considering the client unauthenticated) or abort the handshake") · §6.2(`certificate_required(116)` "Sent by servers when a client certificate is desired but none was provided by the client"), RFC 8555 §8.3("This request MUST be sent to TCP port 80"), RFC 9773("Select a uniform random time within the suggested window" · 부하 분산), SPIFFE X.509-SVID("MUST contain exactly one URI SAN" · "Leaf SVIDs SHOULD include this extension … fields `id-kp-serverAuth` and `id-kp-clientAuth` MUST be set" · `digitalSignature`), Let's Encrypt "Challenge Types"(머리의 "Last updated: February 12, 2026" 이 지금도 같다 · HTTP-01 과 TLS-ALPN-01 은 와일드카드 불가 · DNS-01 은 가능) · "Ending TLS Client Authentication Certificate Support in 2026"(2026-02-11 · 2026-07-08 · "impose a June 2026 deadline to split TLS Client and Server Authentication into separate PKIs"), Chrome Root Program Policy 1.8, cert-manager "Certificate resource"("Default value for spec.duration is 90 days" · "By default this will be 2/3 through the X.509 certificate's duration" · `renewBeforePercentage`), nginx `ngx_http_ssl_module`(`ssl_verify_depth 1` · "The list of certificates will be sent to clients") · `ngx_http_special_response.c`("400 No required SSL certificate was sent" · "400 The SSL certificate error"), OpenSSL `SSL_CTX_set_verify(3)`("a limit on the number of certificates between the end-entity and trust-anchor certificates. Neither the end-entity nor the trust-anchor certificates count against depth") · `apps/lib/s_cb.c`("Acceptable %s certificate CA names") · `x509_txt.c`("unsuitable certificate purpose" · "certificate has expired").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:49 · 356 | 낡음 | 글 전체가 RFC 8446 의 절 번호로 근거를 단다 → 첫 인용 바로 아래에 "이 글에서 다른 RFC를 밝히지 않은 `§4.x`·`§6.2`는 RFC 8446의 절 번호다. 2026년 7월에 이를 대체한 RFC 9846은 이 글이 옮긴 규칙은 같고 4장의 절 번호가 다르다"(RFC 9846 전체의 규칙이 같다는 뜻이 아니다 — `general_error`(117) alert 처럼 새로 든 것이 있다) 한 줄 · 근거 목록에 번호 대응(§4.3.2 → §4.4.2 · §4.4.2 → §4.5.1 · §4.4.2.3 → §4.5.1.2 · §4.4.2.4 → §4.5.1.3 · §4.6.2 → §4.7.2 · §6.2 그대로) | RFC 9846 의 절 제목("4.4.2. Certificate Request" · "4.5.1. Certificate" · "4.5.1.2. Certificate Selection"(첫 문장 "The following rules apply to the certificates sent by the client or server") · "4.5.1.3. Receiving a Certificate Message" · "4.7.2. Post-Handshake Authentication") · 빈 Certificate · 서버 재량 · 116 의 문장이 새 판에도 같은 글로 있다 <https://www.rfc-editor.org/rfc/rfc9846> | 고침 |
| `2-summary.md`:101 · 362 | 낡음 | 그림의 "Chrome 루트 프로그램: 2026-06 까지 … 분리 요구" 아래에 "(정책 1.8: 2026-06-15 부터 어긴 계층을 내보내고, 2027-03-15 부터 발급하는 서버 인증서는 EKU 가 serverAuth 하나뿐)" 한 줄 · 근거 목록에 정책 문서를 더함 | Chrome Root Program Policy 1.8(Last updated: 2026-02-05) "Beginning June 15, 2026, the Chrome Root Program will phase-out PKI hierarchies found in violation of the below requirements" · "All corresponding subscriber certificates issued on or after March 15, 2027, MUST include the extendedKeyUsage extension and only assert an extendedKeyUsage purpose of id-kp-serverAuth" <https://googlechrome.github.io/chromerootprogram/crp/policy> · Let's Encrypt 글의 2026-03-16 갱신("Thanks to some timeline changes in the root program requirements …")이 이 일정 변경을 가리킨다 | 고침 |
| `3-answer.md`:98 ~ 102 | 구조 | 정답 8 이 `ssl_trusted_certificate` 를 드는데 정리 글의 장애 4 는 "서버 신뢰 파일"이라고만 적는다. 정리 글 장애 4 의 대처에 지시어 이름 둘(`ssl_client_certificate` · `ssl_trusted_certificate`)을 적는 안 | nginx 문서 "If this is not desired, the ssl_trusted_certificate directive can be used" — 사실은 맞고, 정리 글에 이름만 없다 | 제안 |
| `2-summary.md`:59 · 298 | 사실 | "클라이언트 쪽 에러가 … 첫 읽기·쓰기에서 드러나는 구현이 있다 `[?]`" — 글이 단 `[?]` | 구현마다 다른 동작이라 한 출처로 가릴 수 없었다(OpenSSL · JSSE 의 문서에서 이 동작을 적은 문장을 찾지 못했다) | 확인하지 못함 |

문장 다듬기: 1줄 — "모든 클라이언트가 동시에 TLS 실패다" → "모든 클라이언트가 동시에 TLS 연결에 실패한다"(`2-summary.md`:263).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 33-http-semantics

본 것: `2-summary.md` 371줄 · `1-question.md` 19줄 · `3-answer.md` 105줄.

대조한 출처: RFC 9110 — 머리("Obsoletes: 2818, 7230, 7231, 7232, 7233, 7235, 7538, 7615, 7694") · §5.1 ~ §5.3("a proxy MUST NOT change the order of these field line values") · §7.2 · §9.2.1 ~ §9.2.3("the overwhelming majority of cache implementations only support GET and HEAD") · §9.3.3("Responses to POST requests are only cacheable when they include explicit freshness information … and a Content-Location header field that has the same value as the POST's target URI") · §15("treat an unrecognized status code as being equivalent to the x00 status code of that class") · §15.1("only recommendations") · §15.4(리다이렉트 뒤 걸음 5 "If the request method has been changed to GET or HEAD, remove content-specific header fields") · §15.4.2 · §15.4.3 · §15.4.8 · §15.5.2 · §15.5.4 · §15.5.6 · §15.6.3 ~ §15.6.5, RFC 5789 §2, RFC 6585 §4, RFC 6265 §4.1.2 · §5.3 · §5.4, `draft-ietf-httpbis-rfc6265bis-22`(datatracker — 아직 RFC 가 아니다. IESG 상태 "RFC Ed Queue", RFC Editor 상태 "In Final Review". §5.6.7.2 "Lax-Allowing-Unsafe" · "a cookie age of 2 minutes or less"), MDN `Set-Cookie`(저장소의 원문 — "Some browsers use `Lax` as the default value" · "no more than two minutes" · "The `Secure` attribute must also be set"), WHATWG Fetch("redirect count is 20, then return a network error"), Node `http` 문서(`message.headers` 의 중복 처리), nginx `proxy_next_upstream`("are not passed to the next server if a request has been sent to an upstream server (1.9.13)") · `ngx_http_upstream.c`, AWS ALB 문제 해결.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:144 · 291, `3-answer.md`:42 | 사실 | "LB가 "살아 있는 대상이 없다"를 503으로"(AWS ALB 문서) · "LB에 건강한 대상이 없다" · 정답의 "건강한 대상 없음" → "요청을 넘길 대상이 없다 … (AWS ALB 문서: 대상 그룹에 등록된 대상이 없거나, 등록된 대상이 모두 쓰이지 않는(unused) 상태일 때 등)" | AWS ALB 문제 해결 "HTTP 503: Service unavailable — The target groups for the load balancer have no registered targets, or all of the registered targets are in an unused state" <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-troubleshooting.html>. 글이 근거로 든 문서는 "건강한 대상 없음"을 503 의 원인으로 적지 않는다. 같은 문서가 503 의 원인을 하나 더 들어(target optimizer 를 켠 대상 그룹에 받을 준비가 된 대상이 없을 때) "등"을 붙였다. 등록된 대상이 모두 unhealthy 면 ALB 는 503 이 아니라 모든 대상으로 보낸다("If a target group contains only unhealthy registered targets, the load balancer routes requests to all those targets") <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html> | 고침 |
| `2-summary.md`:360 | 낡음 | 근거 목록의 "RFC 7538 308 Permanent Redirect" 에 "RFC 9110이 대체했다(308의 지금 정의는 RFC 9110 §15.4.9)"를 더함 | RFC 9110 머리 "Obsoletes: … 7538 …" <https://www.rfc-editor.org/rfc/rfc9110> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 34-http-caching

본 것: `2-summary.md` 345줄 · `1-question.md` 19줄 · `3-answer.md` 110줄.

대조한 출처: RFC 9111 — §3 · §3.5 · §4("MUST generate an Age header field" · 요청 합치기) · §4.1 · §4.2.1("this calculation is intended to reduce clock skew" · "the most restrictive directive should be honored") · §4.2.2 · §4.2.3 · §4.4 · §5.2.2.1 ~ §5.2.2.10(지시어의 절 번호 열 개) · §7.3, RFC 9110 §8.8 · §12.5.5 · §13.1.2 · §15.1(휴리스틱 캐시 가능 코드 열둘) · §15.4.5, RFC 8246 §2, RFC 5861 §3 · §4. Spring 의 예는 돌리지 않고 API 이름만 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:99, `3-answer.md`:34 ~ 35 | 사실 | "`Last-Modified` 이후 경과 시간의 일정 비율을 권하고" → "… 일정 비율을 넘지 않는 값을 권하고, 그 비율의 흔한 값으로 10%를 든다" · 정답 3 의 "경과 시간의 일부를 권하고" 도 같이 · "100일 × 10% = 약 10일(예시)" → "길어야 약 10일(예시)" | RFC 9111 §4.2.2 "caches are encouraged to use a heuristic expiration value that is no more than some fraction of the interval since that time. A typical setting of this fraction might be 10%" <https://www.rfc-editor.org/rfc/rfc9111> — 원문은 상한을 권한다 | 고침 |

문장 다듬기: 1줄 — "모두 일치할 때만 검증 없이 재사용한다(MUST NOT otherwise, RFC 9111 §4.1)" → "…(일치하지 않으면 검증 없는 재사용 금지 — MUST NOT, RFC 9111 §4.1)"(`2-summary.md`:139 · 원문 "MUST NOT use that stored response without revalidation unless …").

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 35-http-connection-management

본 것: `2-summary.md` 376줄 · `1-question.md` 19줄 · `3-answer.md` 111줄.

대조한 출처: RFC 9112 §9.2 ~ §9.6 · §9.8, Node `http` 문서(v26.15.1 — `server.keepAliveTimeout` "Default: 5000 (5 seconds)" · `http.Agent` 의 `keepAlive` · `maxSockets` · `scheduling`("Change the default scheduling from 'fifo' to 'lifo'" v15.6.0 · v14.17.0) · `agentKeepAliveTimeoutBuffer` 기본 1000 · `http.globalAgent`) 과 Node 저장소 `main` 의 `doc/api/http.md`, nginx `ngx_http_core_module`(`keepalive_timeout 75s` · `keepalive_time 1h` · `keepalive_requests 1000`) · `ngx_http_upstream_module`("Since 1.29.7, keepalive connections are enabled by default, with a default limit of 32 connections per each worker process" · "the least recently used connections are closed") · `ngx_http_proxy_module`("Since 1.29.7, version 1.1 is used by default. Before 1.29.7, version 1.0 was used by default") · CHANGES(1.29.7 은 2026-03-24), AWS ALB 속성("sets the idle timeout value for your load balancer to 60 seconds" · "configure the idle timeout of your application to be larger than the idle timeout configured for the load balancer") · 문제 해결(502), OkHttp `ConnectionPool.kt`(`maxIdleConnections: Int = 5` · `keepAliveDuration: Long = 5`), Apache HttpClient 5 `PoolingHttpClientConnectionManager.java`(`DEFAULT_MAX_TOTAL_CONNECTIONS = 25` · `DEFAULT_MAX_CONNECTIONS_PER_ROUTE = 5`), JDK 21 `java.net.http` 모듈 문서("jdk.httpclient.keepalive.timeout (default: 30)").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:145 · 154 · 158 · 220 · 349 · 370, `3-answer.md`:47 | 낡음 | "Node `server.keepAliveTimeout` 기본 5초" 에 판을 적음("Node 26까지") + "개발 중인 27(알파)에서는 기본값이 65초로 바뀌었다" 한 줄 · 근거 목록에 개발 판의 문서를 더함. 질문 4("기본값 그대로면 어느 구간이 역전되나")는 지금 나와 있는 판(26 LTS 까지)에서 그대로 성립해 고치지 않았다 | Node 저장소 `doc/api/http.md` 의 변경 기록 "version: v27.0.0-alpha.0.0.0 … the default value for `http.Server.keepAliveTimeout` is changed from 5 to 65 seconds" · "Default: `65000` (65 seconds)" <https://github.com/nodejs/node/blob/main/doc/api/http.md> · 그 PR(62782)은 2026-04-26 에 병합 · 배포된 문서(v26.15.1)는 아직 "Default: 5000" <https://nodejs.org/api/http.html> | 고침 |
| `2-summary.md`:158, `3-answer.md`:48 | 낡음 | 같은 줄에 "요즘 Node 서버는 `keepAliveTimeout`에 여유 1초를 더한 시간이 지나야 소켓을 닫는다(20.18·22.9부터). 22.19·24.6부터는 이 여유를 `keepAliveTimeoutBuffer`(기본 1초)로 바꿀 수 있다"를 더함 · 정답 4 의 "Node가 5초에 닫는 순간" → "Node가 idle 연결을 먼저 닫는 순간"(실제로는 약 6초에 닫는다) | Node 문서 "`server.keepAliveTimeoutBuffer` Added in: v24.6.0, v22.19.0 … Default: 1000 (1 second)" · "socketTimeout = keepAliveTimeout + keepAliveTimeoutBuffer" · Node 소스 `lib/_http_server.js` 를 판마다 대조 — 20.17.0 · 22.8.0 에는 여유가 없고, 20.18.0 · 22.9.0 부터 상수 `HTTP_SERVER_KEEP_ALIVE_TIMEOUT_BUFFER = 1000` 을 더하며, 22.19.0 · 24.6.0 에서 옵션이 되었다 <https://github.com/nodejs/node/blob/v22.18.0/lib/_http_server.js> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 36-http2-multiplexing

본 것: `2-summary.md` 371줄 · `1-question.md` 19줄 · `3-answer.md` 108줄.

대조한 출처: RFC 9113 — §3.1 ~ §3.4 · §4.1 · §4.2 · §5.1 · §5.1.1 · §5.1.2("MUST treat this as a stream error … of type PROTOCOL_ERROR or REFUSED_STREAM") · §5.2.1 ~ §5.2.3("Endpoints MUST read and process HTTP/2 frames from the TCP receive buffer as soon as data is available") · §5.3.1 · §5.3.2 · §6.5.2("no smaller than 100") · §6.8("Endpoints SHOULD always send a GOAWAY frame before closing a connection") · §6.9.2 · §8.2.1 · §8.2.2 · §8.3 · §8.7, RFC 7541 §1 · §2.3.2 · §4.1 · §7.1 · 부록 A(1 · 2 · 3 · 8 · 61번 줄), RFC 9218 §10("Non-incremental responses of the same urgency SHOULD be served by prioritizing bandwidth allocation in ascending order of the stream ID" · "Incremental responses of the same urgency SHOULD be served by sharing bandwidth among them"), nginx `ngx_http_v2_module`(`http2 off` · "appeared in version 1.25.1" · `http2_max_concurrent_streams 128`), AWS ALB 문제 해결("exceeds 10,000, the load balancer sends a GOAWAY frame and closes the connection with a TCP FIN").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:360 | 사실 | 근거 목록의 "§3.1 `h2`·`h2c` 폐기" → "§3.1 버전 식별자 `h2`·`h2c`(폐기된 것은 `Upgrade: h2c`로 올라가는 방식)" — `h2` 까지 폐기된 것으로 읽혔다(본문 58줄은 바르게 적는다) | RFC 9113 §3.1 "The string "h2" identifies the protocol where HTTP/2 uses Transport Layer Security" · "The "h2c" string was previously used as a token for use in the HTTP Upgrade mechanism's Upgrade header field … This usage was never widely deployed and is deprecated by this document" <https://www.rfc-editor.org/rfc/rfc9113> | 고침 |

문장 다듬기: 2줄 — "두 가지를 짚는다. TCP 수준 HoL이 남는다. 손실 시 혼잡 윈도가 줄어 …" → "두 가지를 짚는다. 하나는 TCP 수준 HoL이 남는다는 것이고, 다른 하나는 손실 시 혼잡 윈도가 줄어 … 떨어진다는 것이다"(`2-summary.md`:187) · "대부분의 라이브러리가 하지만, 커스텀 풀·프록시는 확인한다" → "대부분의 라이브러리는 이렇게 하지만, 직접 만든 풀·프록시는 확인한다"(`2-summary.md`:311).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 07 의 합과 검사

- 합: 사실 3 · 질문정답 0 · 낡음 5 · 이해 0 · 문장 4 · 구조 제안 1 · 확인하지 못함 1. 질문의 글은 한 곳도 고치지 않았다.
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(다섯 주제 모두 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- **Node 의 `server.keepAliveTimeout` 기본 5초**는 26 까지의 값이다(27 알파부터 65초). 같은 값을 적은 글이 더 있다 — `cs/network/46` · `52` 를 볼 때 판을 적는다. `cs/reliability/07-timeout-taxonomy-by-layer` 도 이 값을 쓴다(다른 영역).
- **"LB에 건강한 대상이 없으면 503"** 을 AWS ALB 문서의 말로 적은 곳은 원문과 다르다(원문은 "등록된 대상이 없거나 모두 unused 상태" 등이고, 모두 unhealthy 면 ALB 는 모든 대상으로 보낸다). `cs/network/52-network-symptom-index` 의 251 · 262줄과 정답 74줄이 같은 말을 쓴다 — 52 를 볼 때 출처를 무엇으로 달았는지 본다. 46 의 318줄은 일반 정책(`reject` / `failopen`)을 적은 것이라 다른 이야기다.
- 근거 목록의 한 줄 요약이 본문보다 넓게 줄어든 꼴(36 의 "`h2`·`h2c` 폐기") · RFC 가 "~ 이하"로 권한 값을 "~ 를 권한다"로 옮긴 꼴(34 의 휴리스틱 10%)이 나왔다. 근거 목록의 요약은 본문의 문장과 맞대어 본다.
- RFC 6265bis 는 오늘도 초안이다(22판 · RFC Editor "In Final Review"). 곧 RFC 번호가 붙을 수 있다 — 쿠키를 다루는 뒤 주제(security/11 등)에서 다시 확인한다.
- 받아 둔 원문에 RFC 5789 · 5861 · 6265 · 6585 · 7538 · 7541 · 8246 · 8555 · 8737 · 8740 · 9110 · 9111 · 9112 · 9113 · 9114 · 9204 · 9218 · 9220, 6265bis 22판(datatracker), Chrome Root Program Policy 1.8, Let's Encrypt 글 둘, cert-manager 문서, SPIFFE X.509-SVID, nginx 의 proxy · upstream · v2 문서와 CHANGES · `ngx_http_upstream.c` · `ngx_http_special_response.c`, OpenSSL `SSL_CTX_set_verify(3)`, AWS ALB 문제 해결 · 속성, MDN `Set-Cookie`, WHATWG Fetch, Node `doc/api/http.md`(main), OkHttp `ConnectionPool.kt`, HttpClient 5 `PoolingHttpClientConnectionManager.java`, JDK 21 `java.net.http` 모듈 문서가 더해졌다.

## 묶음 08 (2026-12-23) — 37 ~ 41

기준: `origin/main` a6b11ef7(작업 브랜치의 앞 커밋 10b85079 위에서 시작). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 돌려 본 것은 40 의 curl `(18)` 출력 둘이다(저장소 밖에서 작은 소켓 서버로 — curl 8.5.0 에서 글의 두 줄과 글자까지 같았다). 나머지 코드 예는 조각이라 API 이름과 설정 이름을 문서 · 소스와 대조했다.

### 37-http3-quic

본 것: `2-summary.md` 366줄 · `1-question.md` 19줄 · `3-answer.md` 127줄.

대조한 출처: RFC 9000 — §2.1 · §2.2 · §5.1 · §5.2.3("SHOULD indicate that migration is not supported by using the disable_active_migration transport parameter") · §7(Figure 5 · 6) · §8.1("servers MUST NOT send more than three times as many bytes" · "A client that sends padded datagrams allows the server to send more data prior to completing address validation") · §9("MUST NOT initiate connection migration before the handshake is confirmed" · "MUST perform path validation … unless it has previously validated that address" · "MUST either drop the incoming packets on that path without generating a Stateless Reset or proceed with path validation") · §9.3 · §14("QUIC MUST NOT be used if the network path cannot support a maximum datagram size of at least 1200 bytes" · "UDP datagrams MUST NOT be fragmented at the IP layer") · §14.1("ensures that the network path supports a reasonable Path Maximum Transmission Unit (PMTU), in both directions"), RFC 9001 §5("these packets are not considered to have confidentiality or integrity protection") · §5.2 · §9.2, RFC 9002 §4.1("Separate packet number spaces ensures that the acknowledgment of packets sent with one level of encryption will not cause spurious retransmission of packets sent with a different encryption level") · §4.2 · §4.7 · §5.3 · §6.1.1(`kPacketThreshold` 3) · §6.1.2(9/8 · 1ms), RFC 9114 §1.2 · §3.1("A client MAY attempt access to a resource with an "https" URI by resolving the host identifier to an IP address, establishing a QUIC connection" · "clients SHOULD attempt to use TCP-based versions of HTTP in this case") · §3.1.1 · §6.2.1 · §10.9, RFC 9204 §2.1.2 · §5(두 설정의 "The default value is zero"), RFC 7838 §3 · §3.1("considered fresh for 24 hours"), RFC 9308 §2("between 3% [Trammell16] and 5% [Swett16] of networks block all UDP traffic" · "permits traversal of network middleboxes (including NAT) without requiring updates to existing network infrastructure") · §3.2, RFC 9312 §3.4.1 · §4.2("purged either through timers or least-recently-used eviction" · "30 to 60 seconds" · "at least two minutes is recommended"), nginx `ngx_http_v3_module`(지금도 "(1.25.0) provides experimental support" · `--with-http_v3_module`).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:132 | 질문정답 | 질문 6("패킷 번호 공간은 왜 셋으로 나뉘나")의 답이 정답에만 있었다 → 5절에 "번호 공간을 암호화 수준마다 나눈 까닭: 한 수준의 패킷에 대한 ACK가 다른 수준으로 보낸 패킷의 불필요한 재전송을 일으키지 않게 하려는 것이다(RFC 9002 §4.1). 0-RTT와 1-RTT는 같은 Application 공간을 쓴다" 한 줄 | RFC 9002 §4.1 의 위 문장 <https://www.rfc-editor.org/rfc/rfc9002> | 고침 |
| `2-summary.md`:173 | 질문정답 | 질문 10("클라이언트 Initial은 왜 1,200바이트 이상이어야 하나")의 까닭이 정답에만 있었다 → 7절에 "채우는 까닭은 둘이다. 경로가 이 크기를 양방향으로 나를 수 있는지 처음부터 확인한다(§14.1). 그리고 클라이언트가 크게 보낸 만큼, 서버가 주소 검증 전에 보낼 수 있는 양(받은 바이트의 3배)도 커진다(§8.1)" 한 줄 | RFC 9000 §14.1 · §8.1 의 위 문장 <https://www.rfc-editor.org/rfc/rfc9000> | 고침 |
| `2-summary.md`:87 | 질문정답 | 질문 4("처음 방문한 사이트에 HTTP/3로 바로 접속할 수 있나")의 정답이 드는 "바로 시도해도 된다(MAY)"가 정리 글에 없었다 → 3절에 한 줄 | RFC 9114 §3.1 의 위 문장 <https://www.rfc-editor.org/rfc/rfc9114> | 고침 |
| `2-summary.md`:164 | 이해 | "첫 비행에 요청이 실린다" → "첫 비행(flight — 한쪽이 한 번에 보내는 패킷 묶음)에 요청이 실린다" | 풀이 없이 나온 직역 낱말 | 고침 |
| `2-summary.md`:168 | 이해 | "재전송 위험" → "재전송(replay) 위험 … 여기서 재전송은 5절의 손실 복구가 아니라, 누군가 엿들은 패킷을 그대로 다시 보내는 것이다" | 5절은 같은 낱말을 손실 복구(retransmission)의 뜻으로 쓴다. 29번은 "재전송(replay)"으로 적는다 | 고침 |
| `2-summary.md` 장애 5 의 제목 | 구조 | 제목 "0-RTT 재전송으로 요청이 두 번 처리된다"의 "재전송"을 "다시 보내기 공격(replay)"처럼 손실 복구와 다른 낱말로 바꾸는 안 | 제목은 불변식 1 의 자리라 고치지 않았다 | 제안 |
| `2-summary.md`:200 | 사실 | "보안 장비가 … UDP 443을 막고 TCP로 강제하는 운영도 흔하다 `[?]`" — 글이 단 `[?]` | "흔하다"를 가릴 1차 출처가 없다(RFC 9312 는 SNI 를 읽는 법만 적는다) | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 3 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 38-websocket-sse-long-lived

본 것: `2-summary.md` 441줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

대조한 출처: RFC 6455 — §4.2.2(403) · §5.1("a client MUST mask all frames … The server MUST close the connection upon receiving a frame that is not masked. In this case, a server MAY send a Close frame with a status code of 1002 … A server MUST NOT mask any frames … A client MUST close a connection if it detects a masked frame") · §5.5("125 bytes or less") · §5.5.2 · §5.5.3("must have identical "Application data"") · §7.1.1("SHOULD be closed first by the server, so that it holds the TIME_WAIT state") · §7.2.3("between 0 and 5 seconds" · "truncated binary exponential backoff") · §7.4.1("1006 is a reserved value and MUST NOT be set as a status code in a Close control frame") · §10.2("SHOULD verify the |Origin| field") · §10.3, IANA WebSocket Close Code Number Registry(1012 Service Restart · 1013 Try Again Later), RFC 8441, RFC 6202 §2.2("the maximal latency is over three network transits") · §5.5("408 Request Timeout … 504 Gateway Timeout" · "timeouts as high as 120 seconds, but generally 30 seconds is a safer value"), WHATWG HTML §9.2(오늘의 판 — 절 번호 9.2.3 · 9.2.4 · 9.2.6 · 9.2.7 이 글과 같다. "every 15 seconds or so" · "can be told to stop reconnecting using the HTTP 204 No Content response code" · "user agents might introduce an exponential backoff delay" · "probably in the region of a few seconds" · "status is not 200, or if response's `Content-Type` is not `text/event-stream`, then fail the connection"), MDN `EventSource`(저장소의 원문 — "set to a very low number (6)"), nginx "WebSocket proxying"("# proxy_http_version 1.1; # before version 1.29.7" · "does not transmit any data within 60 seconds" · "periodically send WebSocket ping frames"), AWS ALB 속성("60 seconds" · "1 through 4000 seconds" · "do not support HTTP/2 PING frames. These do not reset the connection idle timeout").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:172 | 질문정답 | 질문 3("규칙을 어기면 받는 쪽은 어떻게 해야 하나")의 답이 정답에만 있었다 → 마스킹 항목의 이유 줄 다음에 "규칙을 어긴 프레임을 받은 쪽은 연결을 닫아야 한다(MUST, §5.1). 서버는 마스킹 안 된 프레임을, 클라이언트는 마스킹된 프레임을 받았을 때다. 이때 close 코드 1002를 쓸 수 있다(MAY)" 한 줄 | RFC 6455 §5.1 의 위 문장 <https://www.rfc-editor.org/rfc/rfc6455> | 고침 |

문장 다듬기: 1줄 — "(예: 25초 (예시))" → "(25초 (예시))"(`2-summary.md`:272).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 39-http-content-encoding

본 것: `2-summary.md` 322줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: RFC 9110 — §8.4("MUST generate a Content-Encoding header field that lists the content codings in the order in which they were applied" · "without losing the identity of its underlying media type" · "all other metadata about the representation is about the coded form" · "that encoding would not be restated in Content-Encoding") · §8.4.1.1 ~ §8.4.1.3("Some non-conformant implementations send the "deflate" compressed data without the zlib wrapper") · §8.8.3.3(`"123-a"` 70 · `"123-b"` 43 · Note) · §12.5.3(판정 규칙 셋 · "the acceptable content coding with the highest non-zero qvalue is preferred" · "SHOULD send a response without any content coding unless the identity coding is indicated as unacceptable" · "ought to respond with a 415") · §14.1.2("calculated with respect to the encoded sequence of bytes"), RFC 9659("decoders MUST support a Window_Size of up to and including 8 MB, and encoders MUST NOT generate frames requiring a Window_Size larger than 8 MB" · "Some browsers and user agents limit window sizes"), RFC 9842(2025년 9월 · `dcb` · `dcz`), nginx `ngx_http_gzip_module`("by half or even more" · "may be subject to BREACH attacks" · `gzip_comp_level 1` · `gzip_min_length 20` · `gzip_proxied off` · `gzip_vary off` · "Responses with the "text/html" type are always compressed") · CHANGES 1.7.3("weak entity tags are now preserved on response modifications, and strong ones are changed to weak") · 소스 `ngx_http_core_module.c` 의 `ngx_http_gzip_ok`, Spring Boot `Compression.java`(`minResponseSize = DataSize.ofKilobytes(2)`), Node `zlib` 문서의 Flushing 절.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:68 | 사실 | "흔한 서버 구현은 요청이 해당 코딩을 받는다고 밝힐 때만 압축한다 `[?]`" → "nginx의 gzip 모듈은 요청에 `Accept-Encoding` 헤더가 없으면 압축하지 않는다(소스의 `ngx_http_gzip_ok`). 다른 서버도 대개 … 밝힐 때만 압축한다 `[?]`" — 확인된 한 구현을 적고, 일반화에는 `[?]` 를 남겼다 | nginx 소스 `ae = r->headers_in.accept_encoding; if (ae == NULL) { return NGX_DECLINED; }` <https://github.com/nginx/nginx/blob/master/src/http/ngx_http_core_module.c> | 고침 |
| `2-summary.md`:210 | 이해 | 코드 주석 "(q=0은 무시하지 않음 — 실무는 파서 사용)" → "(q=0을 걸러 내지 못함 — 실무는 파서 사용)" | 바로 아래 222줄이 "`gzip;q=0`도 허용으로 읽는 버그가 있다"고 적는다 — 주석은 반대로 읽혔다 | 고침 |
| `2-summary.md`:68 · 150 | 사실 | "다른 서버도 대개 … `[?]`" · "실무 캐시는 `Accept-Encoding` 값을 몇 가지 버킷으로 정규화 `[?]`" — 글이 단 `[?]` 둘 | 구현 · 사업자마다 다른 동작이라 한 출처로 가릴 수 없었다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 40-chunked-and-streaming-responses

본 것: `2-summary.md` 344줄 · `1-question.md` 19줄 · `3-answer.md` 95줄.

대조한 출처: RFC 9112 §6.3("ought to be handled as an error" · "MUST first remove the received Content-Length field" · "some existing services respond to chunked with a 411") · §7.1 · §7.1.1 · §8, RFC 9113 §5.2 · §6.9.2 · §7(`INTERNAL_ERROR` 0x02) · §8.1 · §8.2.2, RFC 9110 §6.5.1("in most cases, the trailers are simply discarded" · "Because of the potential for trailer fields to be discarded in transit"), gRPC `PROTOCOL-HTTP2.md`("Trailers-Only is permitted for calls that produce an immediate error. Status must be sent in Trailers even if the status code is OK"), Node `stream` 문서(`getDefaultHighWaterMark` — "`65536` (64 KiB) on non-Windows platforms and `16384` (16 KiB) on Windows" · v22.0.0 "bump default highWaterMark" · "may lead to a remotely exploitable vulnerability"), nginx proxy · core 문서(`proxy_buffering on` · `proxy_max_temp_file_size 1024m` · `send_timeout 60s`). 그림의 청크 크기는 세어 보았다(31바이트 = `1f` · 16바이트 = `10`).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:68 | 사실 | "RFC 9112 §7.1.1도 청크 확장은 중계자가 지우거나 다시 쓸 수 있다고 적는다" → "RFC 9112 §7.1.1도 chunked 코딩은 연결마다 따로 적용되고, 받는 쪽(중계자 포함)이 풀거나 다시 짤 가능성이 크다고 적는다. 그래서 청크 확장도 앱까지 전달된다고 기대할 수 없다" — 원문이 지우거나 다시 짠다고 한 것은 청크 확장이 아니라 chunked 코딩이고, 그래야 윗줄("프록시는 청크 경계를 바꿀 수 있다")의 근거가 된다. 정답 9 는 바르게 적혀 있다 | RFC 9112 §7.1.1 "The chunked coding is specific to each connection and is likely to be removed or recoded by each recipient (including intermediaries) before any higher-level application would have a chance to inspect the extensions" <https://www.rfc-editor.org/rfc/rfc9112> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 41-range-requests-and-resume

본 것: `2-summary.md` 299줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: RFC 9110 — §13.1.5(약한 태그 MUST NOT · 날짜의 조건 · "MUST ignore the Range header field if the If-Range condition evaluates to false" · "by exact match") · §14.1.2 · §14.2("A server MAY ignore the Range header field" · "GET is the only method for which range handling is defined" · "Range is ignored when a conditional GET would result in a 304") · §14.3("A client MAY generate range requests regardless of having received an Accept-Ranges field. The information only provides advice" · "MUST NOT assume") · §14.4 · §15.3.7("A client MUST inspect a 206 response's Content-Type and Content-Range field(s)") · §15.3.7.2 · §15.3.7.3 · §15.5.17 의 Note · §17.15, nginx `max_ranges`("processed as if there were no byte ranges specified"), GNU Wget 매뉴얼("Wget has no way of verifying that the local file is really a valid prefix of the remote file" · "garbled file"), WHATWG Fetch(`range` 의 판정 — "If rangeValue[0] is null, then return false" · CORS-safelisted response-header 일곱에 `Content-Range` 없음), Amazon S3 presigned URL 문서의 FAQ("When Range is included in X-Amz-SignedHeaders, Amazon S3 requires that If-Range also be signed if present in the request"). Java 예의 `cr.substring(6, cr.indexOf('-'))` 는 손으로 따라가 보았다(`"bytes 6000-9999/10000"` → `6000`).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:20 | 이해 | "큰 파일의 앞부분만 읽기: ZIP의 끝(중앙 디렉터리)이나 …" → "큰 파일의 일부만 읽기: …" | "앞부분만"이라 하고 바로 "ZIP의 끝"을 예로 든다 | 고침 |

문장 다듬기: 1줄 — "이 리소스는 바이트 범위 요청을 지원한다는 **권고**다" → "이 리소스가 바이트 범위 요청을 지원한다고 알리는 **참고용 정보**다. 보장이 아니다"(`2-summary.md`:50 · 원문 "The information only provides advice").

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 08 의 합과 검사

- 합: 사실 2 · 질문정답 4 · 낡음 0 · 이해 4 · 문장 2 · 구조 제안 1 · 확인하지 못함 3. 질문의 글은 한 곳도 고치지 않았다. 정답 파일도 고친 곳이 없다(고친 곳이 모두 `2-summary.md`).
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(다섯 주제 모두 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 이 다섯 주제는 RFC 의 절 번호 · MUST/SHOULD · 기본값이 거의 다 원문과 맞았다. 틀린 곳보다 **정답에만 있는 답**이 많았다(넷) — "왜"를 묻는 질문의 까닭이 정리 글에 한 줄로라도 있는지 질문마다 맞대어 본다.
- "재전송"이 손실 복구(retransmission)와 다시 보내기 공격(replay) 두 뜻으로 쓰인다(37 · 29). 0-RTT 를 다루는 뒤 주제(43 · 52)에서 같은 낱말이 나오면 어느 뜻인지 한 번 풀어 준다. "첫 비행"(flight)은 29 의 174줄에도 풀이 없이 있다(이번 묶음 밖이라 두었다).
- 글이 단 `[?]` 가운데 nginx 의 동작은 소스 한 줄로 가려지는 것이 있다(39 의 `ngx_http_gzip_ok`). "흔하다" · "대개" 같은 일반화는 그대로 `[?]` 로 둔다.
- 받아 둔 원문에 RFC 6202 · 7692 · 7838 · 7932 · 8878 · 9000 · 9001 · 9002 · 9204 · 9308 · 9312 · 9659 · 9842, WHATWG HTML 의 server-sent events 장, IANA WebSocket 등록부 · HTTP 매개변수 등록부, MDN `EventSource`, nginx 의 v3 · websocket · gzip 문서와 CHANGES · `ngx_http_core_module.c`, Node `zlib` · `stream` 문서(main), gRPC `PROTOCOL-HTTP2.md`, Spring Boot `Compression.java`, GNU Wget 매뉴얼, Amazon S3 presigned URL 문서가 더해졌다.

## 묶음 09 (2026-12-23) — 42 ~ 46

기준: `origin/main` a6b11ef7(작업 트리의 앞선 커밋 feca15ab 위에서). 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 사실로 고친 곳은 하나다(46 의 재시작 조건) — 이 묶음에서 나온 것은 거의 낡음이다(인터넷 초안의 판 둘 · TLS 1.3 의 정본 · 그 사이 고쳐진 원고를 가리키던 줄 · 옮겨 간 문서 주소). 46 의 실험 일곱은 Docker 와 JDK 21 이 필요해 다시 돌리지 못했고, 출력과 "관찰" 줄 · 정답의 수를 맞대어 읽었다.

### 42-large-file-upload-patterns

본 것: `2-summary.md` 405줄 · `1-question.md` 19줄 · `3-answer.md` 111줄.

대조한 출처: RFC 7578 — §4.1("the boundary delimiter MUST NOT appear inside any of the encapsulated parts") · §4.2("Each part MUST contain a Content-Disposition header field" · "a name for the file SHOULD be supplied as well") · §4.4("defaults to "text/plain"" · "SHOULD be labeled with an appropriate media type, if known, or "application/octet-stream""), tus 1.0.x 원문("MUST respond with the 409 Conflict status without modifying" · "SHOULD always attempt to store as much of the received data as possible" · "Cache-Control: no-store" · "460 Checksum Mismatch" · "400 Bad Request if the checksum algorithm is not supported" · "MUST support at least the SHA1 checksum algorithm" · `Upload-Concat: final;/files/a /files/b`), IETF datatracker 의 `draft-ietf-httpbis-resumable-upload`(16판 · 2026-11-23 · IESG state "I-D Exists" · 4.1.1 Upload-Offset · 4.2.1 Upload-Complete · 4.3.1 Upload-Length · 5.1 Upload-Limit · "Status Code 104 (Upload Resumption Supported)"), Amazon S3 — 멀티파트 한도("48.8 TiB" · "10,000" · "5 MiB to 5 GiB. There is no minimum size limit on the last part") · 멀티파트 개요("100 MB or larger" · "stop the multipart upload to stop incurring charges" · "maintain your own list of the part numbers" · `BadDigest`) · 객체 무결성(composite 체크섬 · "the entity tag (ETag) for the object is not an MD5 digest of the entire object") · presigned URL("multiple times, up to the expiration date and time" · "bearer tokens" · "Valid up to 7 days" · "expires when the role session expires" · "checks the expiration date and time of a signed URL at the time of the HTTP request"), nginx core · proxy 모듈(`client_max_body_size 1m` · 413 · `client_body_timeout 60s` "only for a period between two successive read operations" · 408 · `proxy_request_buffering on`) · CHANGES 1.21.4("support for SSL_sendfile() when using OpenSSL 3.0"), ALB 속성 문서("send at least 1 byte of data before each idle timeout period elapses" · 60초), Spring Boot 공통 속성(`max-file-size` 1MB · `max-request-size` 10MB · `file-size-threshold` 0B), multer README("can cause your application to run out of memory when memory storage is used"), `sendfile(2)`("at most 0x7ffff000 (2,147,479,552) bytes" · "since Linux 5.12 and if out_fd is a pipe"), RFC 9110 §10.1.1 · §15.5.14(앞 묶음이 받아 둔 원문).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:136 · 393 | 낡음 | "2026-07 기준 draft-12, 아직 RFC가 아니다" → "2026-12 기준 draft-16(2026-11-23)이고 아직 RFC가 아니다" · 근거 목록의 "draft-12" → "draft-16". 글이 든 헤더 넷과 104 상태 코드는 16판에도 그대로 있다 | datatracker 의 문서 기록(rev 16 · rfc_number 없음)과 16판 본문 머리("draft-ietf-httpbis-resumable-upload-16" · "23 November 2026") <https://datatracker.ietf.org/doc/draft-ietf-httpbis-resumable-upload/> | 고침 |
| `2-summary.md`:33 | 이해 | "HTML 폼 파일 업로드의 와이어 형식이다" → "… 와이어 형식(연결 위로 실제 오가는 바이트의 꼴)이다" | 풀이 없이 나온 직역 낱말 | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 43-compression-side-channels

본 것: `2-summary.md` 319줄 · `1-question.md` 18줄 · `3-answer.md` 84줄.

대조한 출처: RFC 7457 §2.6(CRIME CVE-2012-4929 · "We are not aware of mitigations at the TLS protocol level to the BREACH attack, and so application-level mitigations are needed" · "will need to randomize them"), RFC 8446 §1.2("the removal of compression") · §4.1.2("MUST contain exactly one byte, set to zero" · "MUST abort the handshake with an "illegal_parameter" alert")와 RFC 9846 의 같은 대목(§1.3 · §4.2.2), RFC 7541 §7.1("it only provides a limited amount of protection for the length of that content" · "reducing an exponential-time attack into a linear-time attack") · §7.1.1("by forcing a guess to match an entire header field value" · "values with low entropy remain vulnerable") · §7.1.3("An intermediary MUST NOT re-encode a value that uses the never-indexed literal representation with another representation that would index it"), RFC 9110 §17.6, RFC 9113 §10.6(MUST NOT 둘) · §10.7("disabling or limiting compression might be preferable to padding" · "At best, padding only makes it more difficult"), RFC 1951(32K), breachattack.com(조건 셋 · "agnostic to the version of TLS/SSL" · "just a few thousand requests, and can be executed in under a minute" · "CRIME was mitigated by disabling TLS/SPDY compression" · 대처 일곱의 차례 "ordered by effectiveness" · HTB), Spring Security `CsrfFilter.java` 5.8.0 태그(`new CsrfTokenRequestAttributeHandler()`)와 6.0.0 태그(`new XorCsrfTokenRequestAttributeHandler()`) · CSRF 문서("includes randomness on every request by default"), Django CSRF 문서("The mask is generated randomly on every call to get_token()"), OpenSSL 3.0 `s_client`("TLS compression is not recommended and is off by default as of OpenSSL 1.1.0"), nginx gzip 모듈(`gzip off` · "Responses with the "text/html" type are always compressed"), MDN `Set-Cookie`(`SameSite`). 1절의 길이 표는 Node 18 에서 다시 돌렸다 — 비밀이 든 짧은 HTML 하나를 지어 네 추측을 넣자 121 · 120 · 121 · 120 바이트로 글과 같았다(글이 쓴 HTML 은 남아 있지 않아 같은 입력인지는 알 수 없다. 다른 HTML 로도 "한 글자 더 맞으면 1바이트 준다"는 꼴은 같았다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:307 | 낡음 | 근거 목록의 RFC 8446 줄 아래에 "2026년 7월에 RFC 9846이 대체했다. 두 규칙은 그대로이고 절 번호만 §1.2 → §1.3 · §4.1.2 → §4.2.2로 바뀌었다"를 더함(29 ~ 32 에서 한 것과 같은 꼴) | RFC 9846 머리 "Obsoletes: … 8446" · §1.3 "the removal of compression" · §4.2.2 "this list MUST contain exactly one byte, set to zero … MUST abort the handshake with an "illegal_parameter" alert" <https://www.rfc-editor.org/rfc/rfc9846> | 고침 |
| `2-summary.md`:186 | 이해 | "6.0+는 기본 핸들러로 BREACH를 막는다. 5.x의 기본은 마스킹 없는 …다. 토큰에 무작위성을 섞어 요청마다 다른 값을 내보낸다." — 셋째 문장이 5.x 의 핸들러를 말하는 것처럼 읽혔다 → 셋째 문장을 "이 핸들러는 …"으로 바꿔 둘째 자리로 옮김 | Spring Security 문서 "By default, the XorCsrfTokenRequestAttributeHandler is used for providing BREACH protection" — 무작위성을 섞는 것은 6.0+ 의 기본 핸들러다 | 고침 |
| `2-summary.md`:81 | 사실 | CRIME 발표가 "2012년 9월"이라는 달 | 연 출처(RFC 7457 · breachattack.com "At ekoparty 2012")에는 해만 있다 | 확인하지 못함 |
| `2-summary.md`:126 · `3-answer.md`:65 | 사실 | 글이 단 `[?]` 둘(Brotli · zstd 의 실측 공격 난이도 · 빌드에 따라 `-comp` 로도 압축을 제시하지 못할 수 있음) | 한 출처로 가릴 수 없었다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 3.

### 44-websocket-compression

본 것: `2-summary.md` 301줄 · `1-question.md` 18줄 · `3-answer.md` 87줄.

대조한 출처: RFC 7692 — §6(첫 조각의 "Per-Message Compressed" 비트) · §7("A client MUST _Fail the WebSocket Connection_ if the peer server accepted … with an extension negotiation response meeting any of the following conditions") · §7.1.2.1 · §7.1.2.2("between 8 to 15" · "up to 32,768 bytes" · "MUST NOT include the "client_max_window_bits" extension parameter") · §7.2.1("MUST start compressing each new message with an empty LZ77 sliding window. Otherwise, the client MAY take over") · §7.2.2 · §7.2.3.1 · §7.2.3.2(`f2 48 cd c9 c9 07 00` · `f2 00 11 00 00` · "they don't affect the LZ77 sliding window") · §7.3(`Z_SYNC_FLUSH` · "1,024 or more is RECOMMENDED") · §8, Node `zlib` 문서의 Memory usage tuning(`(1 << (windowBits + 2)) + (1 << (memLevel + 9))` · "128K for windowBits = 15 + 128K for memLevel = 8"), `ws` — `doc/ws.md`(`maxPayload` "Defaults to 104857600 (100 MiB)" · `threshold` "will not be compressed if context takeover is disabled. Defaults to 1024 bytes" · `concurrencyLimit` "Default 10") · README("disabled by default on the server and enabled by default on the client" · "catastrophic memory fragmentation") · `lib/permessage-deflate.js`(`this._inflate.reset()` · `this._deflate.reset()` · `WS_ERR_UNSUPPORTED_MESSAGE_LENGTH` · 1009), zlib manual(`deflateReset` · `inflateReset` "does not free and reallocate the internal compression state"), RFC 9842(`Use-As-Dictionary` · `Available-Dictionary`). 5절의 셈은 다시 했다(288KB · 68KB + 1KB).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:127 | 질문정답 | "연결 1만개 : ≈ 2.8GB" → "≈ 2.9GB" | 정답 5 는 같은 288KB 로 "20,000 × 288KB ≈ 5.8GB"라고 센다(1GB = 100만 KB). 같은 셈이면 10,000 × 288KB = 2,880,000KB ≈ 2.9GB 다. 정리 글의 2.8 을 두 배 하면 5.6 이 되어 정답과 어긋났다 | 고침 |
| `2-summary.md`:266 | 사실 | 글이 단 `[?]`(`no_context_takeover` 에서 압축 결과를 한 번 만들어 다시 쓰는 구현이 있는가) | 구현마다 달라 한 출처로 가릴 수 없었다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 45-adaptive-media-streaming

본 것: `2-summary.md` 346줄 · `1-question.md` 19줄 · `3-answer.md` 91줄.

대조한 출처: RFC 8216 — §3("SHOULD contain an Instantaneous Decoding Refresh (IDR)") · §4.3.3.1 · §4.3.4.2("peak segment bit rate" · "MUST be the largest sum of peak segment bit rates that is produced by any playable combination of Renditions" · "An inaccurate value can cause playback stalls" · "Every EXT-X-STREAM-INF tag MUST include the BANDWIDTH attribute") · §6.2.2("less than three times the target duration" · "the duration of the segment plus the duration of the longest Playlist file" · "SHOULD ensure that the HTTP response contains an Expires header") · §6.2.4("MUST have matching timestamps" · "MUST have the same target duration. The only exceptions are SUBTITLES Renditions and Media Playlists containing an EXT-X-I-FRAMES-ONLY tag") · §6.3.3("SHOULD NOT choose a segment that starts less than three target durations from the end") · §6.3.4("MUST NOT attempt to reload the Playlist file more frequently" · "MUST wait for at least the target duration" · "one-half the target duration") · §8.2 · §8.4, datatracker 의 `draft-pantos-hls-rfc8216bis`(22판 · 2026-05-01 · "Obsoletes: 8216 (if approved)" · `EXT-X-PART` · "Blocking Playlist Reload"), Shaka Player `ewma_bandwidth_estimator.js`("adapting down quickly, but up more slowly") · `ewma.js` · `player_configuration.js`(`fastHalfLife: 2` · `slowHalfLife: 5`), dash.js ABR 설정 문서("If both throughputRule and bolaRule are enabled dash.js dynamically switches between those two rules based on the current buffer level"), Huang 외 SIGCOMM 2014 의 저자 공개본("capacity estimation is unnecessary in steady state" · "reduce the rebuffer rate by 10–20% compared to Netflix's then-default ABR algorithm" — ACM 의 주소는 자동 요청을 막아 열지 못했다), CloudFront Origin Shield 문서("consolidated with other requests for the same object"), DASH-IF IOP 4.2("The update frequency is controlled by MPD based on the attribute MPD@minimumUpdatePeriod"). 4절 코드의 EWMA 는 Shaka 의 `sample` 과 식이 같음을 읽어 맞대었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:142 | 낡음 | "… `draft-pantos-hls-rfc8216bis`에 있다. 아직 RFC가 아니다." → "… 2026-12 기준 22판(2026-05)이 마지막이고 아직 RFC가 아니다(IETF datatracker)." — "아직"에 때를 붙였다 | datatracker 의 문서 기록(rev 22 · rfc_number 없음)과 22판 머리("1 May 2026" · "Expires: 2 November 2026") <https://datatracker.ietf.org/doc/draft-pantos-hls-rfc8216bis/> | 고침 |
| `2-summary.md`:168 | 이해 | "처리량 추정의 평활." → "처리량 추정의 평활(들쭉날쭉한 샘플을 고르게 펴는 일)." | "평활"이 풀이 없이 다섯 번 나온다 | 고침 |
| `2-summary.md`:342 | 사실 | ISO/IEC 23009-1 원문 | 유료라 글도 "직접 확인하지 못했다"고 적었다. 이번에도 열지 못했다 | 확인하지 못함 |

문장 다듬기: 2줄 — "창이 앞으로 민다" → "창이 앞으로 밀린다"(`2-summary.md`:88) · "평활이 약하거나 표본이 짧은 세그먼트 하나다." → "평활이 약하거나, 추정에 쓰는 표본이 짧은 세그먼트 하나뿐이어서다."(`2-summary.md`:298).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 2 · 구조 제안 0 · 확인하지 못함 1.

### 46-load-balancers-and-proxies

본 것: `2-summary.md` 755줄 · `1-question.md` 18줄 · `3-answer.md` 109줄.

대조한 출처: nginx upstream 모듈(`max_fails` 1 · `fail_timeout` 10초 · `slow_start` "commercial subscription" · "cannot be used along with the hash, ip_hash, and random" · "If there is only a single server in a group … will never be considered unavailable" · ketama · "The first three octets of the client IPv4 address, or the entire IPv6 address" · sticky "Prior to version 1.29.6") · proxy 모듈("error, timeout and invalid_header are always considered unsuccessful attempts" · "http_403 and http_404 are never considered unsuccessful attempts" · `non_idempotent` 1.9.13 · "only possible if nothing has been sent to a client yet" · `proxy_next_upstream_tries 0` · `$proxy_add_x_forwarded_for`) · realip 모듈 · 1.27.5 소스 `ngx_http_upstream_round_robin.c`(`peer->current_weight += peer->effective_weight` · `best->current_weight -= total` · `peer->effective_weight -= peer->weight / peer->max_fails` · `effective_weight++`), HAProxy 3.0 설정 문서(지금은 3.0.33 — `leastconn` "recommended where very long sessions are expected, such as LDAP, SQL, TSE, etc... but is not very well suited for protocols using short sessions such as HTTP" · `random` "The default value is 2" · `inter` 2000ms · `fall` 3 · `rise` 2 · "If "timeout check" is not set HAProxy uses "inter"" · `slowstart` "linearly from 0 to 100%"), Envoy 문서(지금은 1.41.0-dev — P2C "nearly as good as an O(N) full scan" · Maglev "fixed table size of 65537" · "approximately 10x and 5x respectively when using a large ring size of 256K entries" · "approximately double the keys will move" · `table_size` "prime number limited to 5000011" · `ROUND_ROBIN (DEFAULT)` · "The default panic threshold is 50%" · `use_remote_address` "false (the default)"), AWS — ALB 헬스체크(30초 · 5초 · 2 · 5 · "fails open") · 대상 그룹 속성(300초 · "500-level error response" · 라우팅 알고리즘 셋 · slow start 와 함께 못 쓰는 둘 · 스티키) · X-Forwarded 헤더(`append` 기본) · ELB 동작 문서("The TCP sequence number") · NLB 리스너("passes encrypted traffic through to the targets without decrypting it"), Kubernetes probe 문서(EndpointSlice · "When your app has a strict dependency on back-end services" · 기본값 10초 · 1초 · 3 · 1), Spring Boot Actuator 문서("might restart all application instances and create cascading failures" · "you have to make a judgement call" · "does not accept any incoming connections"), MDN `X-Forwarded-For`("must only use IP addresses added by a trusted proxy" · "must be treated as a single list"), RFC 7239 §7.5 · §8.1, Maglev 논문(§3.3 · §3.4 "relatively prime" · "larger than 100 × N" · O(M log M) · O(M²) · §5.3 "1.8ms to 22.9ms"). 실험 2 의 ① 은 글의 `populate` 를 작은 스크립트로 옮겨 다시 돌렸다 — before `B2 B1 B2 B1 B3 B3 B1` · after `B1 B1 B1 B1 B3 B3 B3` 로 글 · 논문과 같았다. 나머지 실험은 다시 돌리지 못해 출력과 관찰 줄 · 정답의 수를 읽어 맞대었다(실험 1 의 범위 · 실험 2 의 표와 "1.4 ~ 1.8배" · 실험 3 의 89건 = 3 + 20 × 4 + 6 · 실험 4 ~ 7 의 건수 — 어긋난 곳 없음).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:129 | 낡음 | "원고 §3 분배 표의 Least Connections '함정' 칸에 있는 "일반적으로 가장 무난한 기본값"은 함정이 아니라 평가이고, 근거도 없다. … 원고가 다음 줄에 쓴 "새로 뜬 서버로 쏠림"…" → "… 칸에는 예전에 "…"이라고 적혀 있었다. 함정이 아니라 평가였고 근거도 없어서 지금은 고쳐져 있다. … 원고가 지금 그 칸에 적은 "새로 뜬 서버로 쏠림"…" | 원고 `cs/systems/server-design/02-request-path.md` 의 그 칸은 지금 "새로 뜬 서버로 쏠림(아래) · 짧은 HTTP 세션엔 잘 맞지 않음(HAProxy 문서) · 동시 처리 수가 적으면 차이를 못 냄"이다 — 그 낱말은 저장소의 기록에서 한 번 들어왔다가 고침 커밋에서 빠졌다. 정리 글은 없는 글귀를 "있는"이라고 가리키고 있었다 | 고침 |
| `2-summary.md`:303 | 질문정답 | "liveness·readiness·startup의 뜻은 원고 §3 표를 본다." 뒤에 "startup probe는 기동이 오래 걸리는 앱에 둔다. 이것이 성공할 때까지 liveness·readiness 검사는 시작되지 않는다(probe 문서)."를 더함 | 질문 9 가 셋에 각각 무엇을 넣는지 묻고 정답이 startup 을 이렇게 답하는데, 정리 글에는 startup 의 뜻이 없었다. Kubernetes 문서 "If a startup probe is configured, Kubernetes does not execute liveness or readiness probes until the startup probe succeeds" · "useful for Pods that have containers that take a long time to come into service" | 고침 |
| `2-summary.md`:304 | 사실 | "재시작은 liveness 실패 때 일어난다" → "재시작은 liveness나 startup이 실패할 때 일어난다" — 윗줄에 startup 의 뜻을 더하고 나니 startup 의 실패는 재시작을 부르지 않는 것처럼 읽혔다 | Kubernetes 문서 "If the startup probe fails, the kubelet kills the container, and the container is subjected to its restart policy" <https://kubernetes.io/docs/concepts/workloads/pods/probes/> | 고침 |
| `2-summary.md`:744 | 낡음 | 근거 목록의 Kubernetes 주소 `…/docs/concepts/configuration/liveness-readiness-startup-probes/` → `…/docs/concepts/workloads/pods/probes/` | 옛 주소가 301 로 새 주소에 넘긴다. 글의 제목과 글이 옮긴 대목은 새 자리에 그대로 있다 <https://kubernetes.io/docs/concepts/workloads/pods/probes/> | 고침 |
| `2-summary.md`:335 · 750 | 이해 | 실험 3 의 관찰은 "합계를 확인한 4회 모두 89건", 실험 목록은 "deep·reject 3회"라고 적는다 | 어느 수가 맞는지 실험을 다시 돌려야 알 수 있다(Docker · JDK 21). 실험 기록이라 고치지 않았다 — 다른 실험처럼 "3회 + 점검 재실행 1회"일 수 있다 | 확인하지 못함 |
| `2-summary.md`:128 · 735 | 사실 | 글이 단 `[?]`(Mitzenmacher 의 원 논문 서지 · Karger 외 STOC 1997 원문) | 글도 열지 못했다고 적었다. 이번에도 Envoy · HAProxy 문서의 인용까지만 확인했다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 09 의 합과 검사

- 합: 사실 1 · 질문정답 2 · 낡음 5 · 이해 3 · 문장 2 · 구조 제안 0 · 확인하지 못함 7. 질문의 글은 한 곳도 고치지 않았다. 정답 파일도 고친 곳이 없다(고친 곳이 모두 `2-summary.md`).
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(42 · 45 는 10, 43 · 44 · 46 은 9)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- 이 다섯 주제는 수치 · 절 번호 · MUST/SHOULD · 제품 기본값이 모두 원문과 맞았다. 나온 것은 **때가 지나 달라진 것**이다 — 초안의 판 번호 옆에 "~ 기준"이 있으면 datatracker 의 문서 기록(`/api/v1/doc/document/<이름>/?format=json` 의 `rev` · `rfc_number`)으로 지금의 판을 본다. "아직 RFC가 아니다"처럼 때가 없는 문장에는 때를 붙인다.
- 정리 글이 **저장소의 다른 글(원고)을 따옴표로 옮겨 비판하는 줄**은 그 글이 그 사이 고쳐졌는지 연다(46 의 129줄). 47 · 49 · 52 도 원고 `systems/server-design/` 을 가리킨다.
- 제품 문서의 판을 적은 곳(46 의 "HAProxy 3.0.29" · "Envoy 1.40-dev")은 확인한 때의 기록이라 그대로 두었다. 지금의 판(3.0.33 · 1.41.0-dev)에서도 글이 옮긴 대목은 같다.
- 문서 주소가 옮겨 간 곳이 있다(Kubernetes probe 문서). 근거 목록의 주소는 301 이 나는지 한 번 본다.
- 받아 둔 원문에 RFC 3749 · 7239 · 7457 · 7578 · 8216, `draft-ietf-httpbis-resumable-upload-16` · `draft-pantos-hls-rfc8216bis-22` 와 두 초안의 datatracker 기록, tus 1.0 원문, S3 의 멀티파트 · 한도 · 무결성 · 수명 주기 문서, ALB 의 헬스체크 · 대상 그룹 속성 · X-Forwarded 문서와 ELB 동작 · NLB 리스너 문서, nginx 의 core · proxy · upstream · realip 문서와 1.27.5 `ngx_http_upstream_round_robin.c`, HAProxy 3.0 설정 문서, Envoy 문서 넷, Kubernetes probe 문서(개념 · 과제), Spring Boot 공통 속성 · Actuator 문서, Spring Security CSRF 문서와 `CsrfFilter.java` 두 태그, Django CSRF 문서, OpenSSL 3.0 `s_client`, breachattack.com, `ws` 의 README · `doc/ws.md` · `permessage-deflate.js`, zlib manual, multer README, `sendfile(2)`, kernel TLS 문서, Shaka Player 소스 셋, dash.js ABR 문서, CloudFront Origin Shield 문서, DASH-IF IOP 4.2, Huang 외 SIGCOMM 2014 · Maglev NSDI 2016 논문, MDN `Set-Cookie` · `X-Forwarded-For` 가 더해졌다.

## 묶음 10 (2026-12-23) — 47 ~ 53

기준: 작업 브랜치 d8c53a09(`origin/main` 에서 갈라진 뒤 묶음 09 까지 쌓인 자리). 일곱 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다.

### 47-cdn-and-edge

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 83줄.

대조한 출처: RFC 9111 — §2("at a minimum, the request method and target URI" · "many HTTP caches in common use today only cache GET responses") · §4.2.2("A typical setting of this fraction might be 10%") · §4.4("A cache MUST invalidate the target URI … when it receives a non-error status code in response to an unsafe request method") · §5.1 · §7.3("does not inhibit caching"), RFC 5861("caches MAY serve the response in which it appears after it becomes stale"), RFC 9213(`CDN-Cache-Control`), Cloudflare 문서 — Cache keys(기본 키: "Full URL" · "Origin header sent by client" · 쿠키는 따로 넣어야 한다) · Tiered Cache("only the upper-tier can ask the origin for content") · Default cache behavior("does not cache … The Set-Cookie header exists") · Cache responses(`EXPIRED` · `STALE` · `UPDATING` · `BYPASS` · `DYNAMIC` 의 뜻) · Cache behavior("Interaction of Set-Cookie response header with Cache"), CloudFront Origin Shield 문서("All requests from all regional edge caches go through Origin Shield" · "consolidated with other requests for the same object, resulting in as few as one request going to your origin"), Fastly — surrogate keys("all of the objects associated with that key will be purged") · soft purges("mark content as outdated (stale)"), nginx proxy 모듈(`proxy_cache_key` 기본값 · `proxy_cache_lock` "only one request at a time will be allowed to populate a new cache element" · "If the header includes the “Set-Cookie” field, such a response will not be cached"), PortSwigger "Web cache deception"("discrepancies between how the cache server and origin server handle requests"). 원고 `cs/systems/server-design/02-request-path.md` 에 「2. CDN / 엣지」 절이 있는 것도 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:48 | 이해 | "Origin Shield를 켜면 그 앞에 한 층을 더 둔다." → "… 지역 엣지 캐시와 원점 사이에 한 층을 더 둔다." — "그 앞"이 사용자 쪽으로도 읽혔다 | CloudFront 문서 "an additional layer of caching between the regional edge caches and your origin" <https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html> | 고침 |
| `2-summary.md`:218 | 사실 | "이 기본값에 기대면, 규칙 하나로 깨진다." → "… 설정 하나로 깨진다. 예: Cloudflare에서 "모든 것을 캐시" 규칙에 원점 헤더를 무시하는 엣지 TTL까지 정하면, `Set-Cookie`를 떼어 내고 응답을 캐시한다(Cloudflare 문서)." | Cloudflare 문서는 "모든 것을 캐시" 규칙만으로는 `Set-Cookie` 응답을 캐시하지 않는다고 적는다 — "Cloudflare preserves the Set-Cookie but does not cache the asset". 캐시되는 것은 엣지 TTL 을 따로 준 때다 — "edge cache TTL is explicitly set using either the "Ignore cache-control header and use this TTL" … In this case, Cloudflare removes the Set-Cookie and the asset is cached" <https://developers.cloudflare.com/cache/concepts/cache-behavior/> | 고침 |
| `2-summary.md`:272 | 질문정답 | 핵심 문장 "규칙 하나로 교차 노출 사고가 난다" → "설정 하나로 …" — 218줄과 맞춤 | nginx 는 `proxy_ignore_headers` 에 "Set-Cookie" 를 적는 설정 하나로 기본값이 꺼진다 <https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ignore_headers> | 고침(출처 대조) |
| `3-answer.md`:31 | 사실 | ""모든 것을 캐시" 같은 CDN 규칙이나 헤더 무시 설정 하나로 이 기본값이 사라진다." → "CDN 설정으로 이 기본값이 사라진다. 예: Cloudflare에서 "모든 것을 캐시" 규칙에 원점 헤더를 무시하는 엣지 TTL까지 정하면 `Set-Cookie`를 떼어 내고 캐시한다." | 윗줄과 같은 대목 — 규칙 "하나"가 아니라 둘의 조합이다 | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 48-firewalls-and-network-policy

본 것: `2-summary.md` 353줄 · `1-question.md` 18줄 · `3-answer.md` 88줄.

대조한 출처: `iptables-extensions(8)`(conntrack 상태 다섯의 풀이 · REJECT 의 "You should not indiscriminately apply the REJECT target to packets whose connection state is classified as INVALID; instead, you should only DROP these"), `nft(8)`(`reject` 기본 `port-unreachable` · `auto-merge`), 커널 `net/ipv4/icmp.c` 의 `icmp_err_convert`(`ICMP_PORT_UNREACH` → `ECONNREFUSED` · `ICMP_HOST_ANO` · `ICMP_PKT_FILTERED` → `EHOSTUNREACH`), 커널 문서 `ip-sysctl`(`tcp_syn_retries` 의 67초 · 131초), OpenJDK `Net.c`(`ECONNREFUSED` · `ETIMEDOUT` → `ConnectException` · `EHOSTUNREACH` → `NoRouteToHostException`), AWS — 보안 그룹 연결 추적("its tracked connections are not immediately interrupted" · "permits TCP or UDP flows for all traffic (0.0.0.0/0 or ::/0) and there is a corresponding rule in the other direction … then that flow of traffic is not tracked, unless it is part of an automatically tracked connection" · "Default: 350 seconds for Nitro v6 instance types …; 432000 seconds for all other instance types" · `conntrack_allowance_exceeded` · "Avoid asymmetric routing topologies, if possible") · VPC Infrastructure security(상태 · 무상태 표), Kubernetes — Network Policies("implemented by the network plugin" · "non-isolated" · "they are additive" · "Reply traffic for those allowed connections will also be implicitly allowed" · "both the egress policy on the source pod and the ingress policy on the destination pod need to allow the connection") · 블로그 2025-02-28("O(n) in the number of Services" · "roughly O(1) map lookup" · 3만 서비스에서 nftables 의 p99 가 iptables 의 p01 보다 낮음).

본 것 · 문제 없음. 근거 목록에 `nf_conntrack-sysctl` 문서가 두 줄(346 · 349)로 겹쳐 있으나 틀린 것은 아니라 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 49-what-happens-when-url

본 것: `2-summary.md` 432줄 · `1-question.md` 19줄 · `3-answer.md` 99줄.

대조한 출처: RFC 6797 — §8.3("The UA MUST replace the URI scheme with "https"" · "explicit port component of "80", then the UA MUST convert the port component to be "443"") · §8.4 · §12.1("the user should not be presented with a dialog giving her the option to proceed"), RFC 8305 — §3("Both queries SHOULD be made as soon after one another as possible, with the AAAA query made first and immediately followed by the A query") · §5("One recommended value for a default delay is 250 milliseconds"), curl(1)(`--connect-to` "only used to establish the network connection. It does NOT affect the hostname/port number that is used for TLS/SSL (e.g. SNI, certificate verification) or for the application protocols"), MDN "Critical rendering path"("CSS is render blocking because rules can be overwritten, so the content can't be rendered until the CSSOM is complete") · MDN "Populating the page: how browsers work"("`<script>` elements — particularly those without an async or defer attribute — block rendering and pause the parsing of HTML"), Chrome DevTools Network reference 의 "Timing breakdown phases explained". 5절 · 장애 지도의 131초 · 127초는 48 에서 본 `ip-sysctl` 과 같다. 9절의 RTT 셈과 정답 3 · 6 의 셈은 다시 했다(4 · 3 · 2 · 1 RTT · 33 · 39 · 38ms).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:123 | 이해 | "구현하지 않은 런타임은 주소 목록을 순서대로 시도하기도 한다. AAAA 질의를 먼저 보내고 곧바로 A 질의를 보내야 한다(SHOULD). … 250ms다(RFC 8305 §3, §5)." → "… RFC 8305는 AAAA 질의를 먼저 보내고 곧바로 A 질의를 보내라고 한다(SHOULD, §3). … 250ms다(§5)." — 주어가 없어, 바로 앞 문장의 "구현하지 않은 런타임"이 그래야 한다는 말로 읽혔다 | RFC 8305 §3 · §5 의 위 대목 <https://www.rfc-editor.org/rfc/rfc8305> | 고침 |
| `2-summary.md`:183 · 428 | 사실 | 파서 차단의 근거 "(MDN 같은 문서)" → "(MDN "Populating the page: how browsers work")" · 근거 목록의 MDN 줄을 둘로 나눔(Critical rendering path = CSS 렌더 차단 · Populating the page = 스크립트의 파서 차단) | "Critical rendering path" 글에는 `async` · `defer` 와 파싱 멈춤을 잇는 문장이 없다("Some requests are blocking, which means the parsing of the rest of the HTML is halted until the imported asset is handled"까지만). 그 문장은 "Populating the page" 글에 있다 <https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work> | 고침 |
| `2-summary.md`:276 | 낡음 | 개발자 도구의 단계 이름 "DNS Lookup, … Waiting (TTFB), Content Download" → "DNS lookup, … Waiting for server response(TTFB), Content download" | 지금의 문서 "Waiting for server response. The browser is waiting for the first byte of a response, also known as Time To First Byte (TTFB)" · "Content download" <https://developer.chrome.com/docs/devtools/network/reference> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 50-network-diagnostics

본 것: `2-summary.md` 427줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: dig(1)(BIND 문서 — `+cd` "sets [or does not set] the CD (checking disabled) bit in the query. This requests the server to not perform DNSSEC validation" · "The search list is not used by default"), tcpdump(1)("default of 262144 bytes" · "dropped by kernel … due to a lack of buffer space, by the packet capture mechanism" · "Reading a saved packet file doesn't require special privileges"), pcap-filter(7) 의 지금 판(libpcap 1.11 계열 — "the tcp, udp, icmp, … above do not match IPv6 packets (this may be fixed for some of these protocols in future)" — 글이 쓴 1.10 계열의 "only apply to IPv4, not IPv6"와 뜻이 같다), ss(8) · ip-route(8) · tracepath(8)(앞선 묶음에서 받아 둔 것), OpenSSL 3.0 `s_client`, curl(1)(`--connect-timeout` "The connection phase is usually considered complete when the DNS lookup and requested TCP, TLS or QUIC handshakes are done"), undici `Client` 문서(`connectTimeout` "Default: 10e3"). 7절의 `tcpdump -d 'tcp dst port 443'` 은 이 PC(tcpdump 4.99.4 · libpcap 1.10.4)에서 다시 돌렸다 — 열여섯 줄이 글과 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:73 | 질문정답 | "멈춘 마지막 줄 다음 구간이 멈춘 구간이다." → "마지막으로 찍힌 줄이 속한 구간이 멈춘 구간이다. 예: `Trying …`에서 멈추면 TCP, `Client hello` 뒤에 멈추면 TLS다." | 정리 글 9절은 "멈춘 줄이 멈춘 구간이다"라고 적고, 같은 정답의 표는 `Trying …` 을 TCP 줄로 든다. "다음 구간"이라는 규칙대로면 `Trying …` 에서 멈춘 것(SYN 무응답)이 TLS 가 되어 정리 글 · 표와 어긋났다 | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 51-email-delivery-and-authentication

본 것: `2-summary.md` 328줄 · `1-question.md` 18줄 · `3-answer.md` 95줄.

대조한 출처: RFC 5321 — §4.2.1("The SMTP client SHOULD NOT repeat the exact request") · §4.5.4.1("the give-up time generally needs to be at least 4-5 days") · §5.1("implicit MX"), RFC 7208 — §4.6.4("the "include", "a", "mx", "ptr", and "exists" mechanisms, and the "redirect" modifier. SPF implementations MUST limit the total number of those terms to 10" · "SHOULD limit "void lookups" to two" · "Exceeding the limit produces a "permerror" result") · 부록 D.2, RFC 6376 — §3.3("Signers MUST implement and SHOULD sign using rsa-sha256") · §3.4(기본 "simple/simple") · §3.5("This list MUST NOT be empty") · §3.6.1("An empty value means that this public key has been revoked"), RFC 8058 — §3.1("The POST request MUST NOT include cookies, HTTP authorization, or any other context information" · "The mail sender MUST NOT return an HTTPS redirect") · §3.2("SHOULD be sent as 'multipart/form-data' … or MAY be sent as 'application/x-www-form-urlencoded'") · §4, RFC 3463(X.1.XXX · X.7.XXX), RFC 9989(머리 "Obsoletes: 7489, 9091" · "Category: Standards Track" · "May 2026" · 차례의 §4.1 · §4.4 · §4.10 DNS Tree Walk · §5.3.5 · A.6 "Removal of the "pct" Tag" · C.3 · `t` 태그 "DMARC policy test mode"), Google "Email sender guidelines"(5,000통 · "SPF or DKIM" · "SPF and DKIM" · "Your DMARC enforcement policy can be set to none" · 0.3% · "below 0.10% and avoid ever reaching a spam rate of 0.30% or higher"), Google Workspace "Gmail SMTP errors and codes"(`4.7.27` · `5.7.27` SPF · `4.7.30` · `5.7.30` DKIM · `5.7.26` · `5.1.1`), Yahoo Sender Best Practices("Honor unsubscribes within 2 days").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:103 | 질문정답 | "… 전달(forwarding)을 거쳐도 본문·서명 헤더가 안 바뀌면 살아남는다." 뒤에 "반대로 SPF는 접속 IP를 본다. 전달 서버가 봉투 `MAIL FROM`을 그대로 둔 채 다시 보내면, 원래 도메인의 SPF에 전달 서버 IP가 없어 실패한다(RFC 7208 부록 D.2 — 전달 서버가 `MAIL FROM`을 자기 도메인으로 고쳐 쓰는 것이 해법 하나)."를 더함 | 질문 8 이 전달에서 SPF 가 깨지는 까닭을 묻는데 정리 글에는 DKIM 이 살아남는 쪽만 있었다. RFC 7208 부록 D.2 "The middle, when email is forwarded: Mediators can solve the problem by rewriting the "MAIL FROM" to be in their own domain" <https://www.rfc-editor.org/rfc/rfc7208> | 고침 |
| `2-summary.md`:326 | 낡음 | 근거 목록의 Google 주소 `support.google.com/a/answer/81126` → `support.google.com/mail/answer/81126` | 옛 주소가 301 로 새 주소에 넘긴다(쪽의 canonical 도 새 주소). 글이 옮긴 요건은 새 자리에 그대로 있다 <https://support.google.com/mail/answer/81126> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 52-network-symptom-index

본 것: `2-summary.md` 509줄 · `1-question.md` 19줄 · `3-answer.md` 105줄.

대조한 출처: 앞선 묶음에서 받아 둔 man-pages(connect(2) · bind(2) · listen(2) · send(2) · tcp(7) · socket(7) · ip(7)) · 커널 소스(`icmp.c` · `tcp_input.c` · `tcp_minisocks.c`) · `ip-sysctl` · OpenJDK `Net.c` · nginx `ngx_http_upstream.c` · Node `errors` 문서 · RFC 2308 · 8914 · 9110 · ALB 문제 해결 문서에 더해, RFC 9846 §6(alert 이름과 번호 — `handshake_failure(40)` · `bad_certificate(42)` · `unsupported_certificate(43)` · `certificate_expired(45)` · `unknown_ca(48)` · `protocol_version(70)` · `unrecognized_name(112)` · `certificate_required(116)` · `no_application_protocol(120)`), jdk8u 의 `PlainSocketImpl.c`. 1절의 errno 번호와 keepalive 의 셈(7200 + 9 × 75 = 7875초 ≈ 2시간 11분) · SYN 재전송의 때(6.5+ 에서 1 · 2 · 3 · 4 · 5 · 7초 … 마지막 67초 · 포기 131초)는 다시 셈했다. 글의 실험(작성 환경의 재현)은 다시 돌리지 않고 읽어 맞대었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:85 · 504 | 사실 | "JDK 8 같은 옛 구현은 매핑이 다를 수 있다 [?]." → "JDK 8의 옛 구현은 connect의 매핑이 일부 다르다. `EADDRNOTAVAIL`을 `BindException`이 아니라 `NoRouteToHostException`으로 올린다. `EADDRINUSE`·`EACCES`는 따로 가르지 않아 `SocketException`이 된다(jdk8u `PlainSocketImpl.c` `socketConnect`). `ECONNREFUSED`·`ETIMEDOUT`·`EHOSTUNREACH`는 같다." · 근거 목록에 그 파일을 더함 | jdk8u `jdk/src/solaris/native/java/net/PlainSocketImpl.c` — `else if (errno == EADDRNOTAVAIL) { NET_ThrowByNameWithLastError(env, JNU_JAVANETPKG "NoRouteToHostException", "Address not available");` · `ECONNREFUSED` · `ETIMEDOUT` → `ConnectException` · `EHOSTUNREACH` → `NoRouteToHostException` · `EADDRINUSE` · `EACCES` 는 가지가 없어 마지막 `else` 의 `SocketException`("connect failed")으로 간다(지금 판 `Net.c` 는 둘 다 `BindException`) — 처음에 "한 곳 다르다"로 적은 것을 출처 대조에서 바로잡음 <https://github.com/openjdk/jdk8u/blob/master/jdk/src/solaris/native/java/net/PlainSocketImpl.c> | 고침 |
| `3-answer.md`:29 | 사실 | "옛 구현(JDK 8 등)의 매핑은 다를 수 있다. 확인하지 못했다." → "JDK 8의 옛 구현은 connect의 `EADDRNOTAVAIL`을 `NoRouteToHostException`으로 올린다(jdk8u `PlainSocketImpl.c`). 표의 나머지 셋은 같다." | 윗줄과 같은 소스 | 고침 |
| `2-summary.md`:508 | 낡음 | 근거 목록의 RFC 8446 줄 아래에 "2026년 7월에 RFC 9846이 대체했다. 이 노트가 쓴 alert의 이름·번호와 절 번호(§6)는 그대로다"를 더함(29 ~ 32 · 43 에서 한 것과 같은 꼴) | RFC 9846 머리 "Obsoletes: … 8446" · §6 "Alert Protocol" 의 위 번호 <https://www.rfc-editor.org/rfc/rfc9846> | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 53-network-incidents

본 것: `2-summary.md` 370줄 · `1-question.md` 19줄 · `3-answer.md` 97줄.

대조한 출처: Cloudflare 2021-10-04 글(15:40 "a peak of routing changes" · 15:51 사고 개설 · 15:58 "stopped announcing the routes to their DNS prefixes" · `185.89.218.0/23` · `129.134.30.0/23` · "30x more queries than usual" · 21:00 · 21:17 · 21:20 · 21:28 · "increased DNS queries to Twitter, Signal"), Meta 의 두 글(10-04 "configuration changes on the backbone routers that coordinate network traffic between our data centers" · 10-05 "a bug in that audit tool prevented it from properly stopping the command" · "our DNS servers disable those BGP advertisements if they themselves can not speak to our data centers" · "the total loss of DNS broke many of the internal tools" · "Our primary and out-of-band network access was down" · "tens of megawatts" · "storm" · "tens of thousands of miles of fiber-optic cables" · "I believe a tradeoff like this is worth it"), Let's Encrypt — DST Root CA X3 만료 글("In OpenSSL 1.0.x, a quirk in certificate verification means that even clients that trust ISRG Root X1 will fail" · "version 1.1.0 or later" · "an iPhone 4 or an HTC Dream") · 2020-12-21 글("Android has intentionally chosen not to use the notAfter field of trust anchors" · "prior to 7.1.1") · 2023-07-10 글("Feb 8th, 2024" · "September 30th, 2024" · "from 66% to 93.9%"), OpenSSL 2021-09-13 글("always prefers the untrusted chain" · "1.0.2zb - available to premium support customers only" · `-DOPENSSL_TRUSTED_FIRST_DEFAULT`), openssl-verification-options(1)("As of OpenSSL 1.1.0 this option is on by default and cannot be disabled"), RIPE NCC 사례 연구(18:47 · 20:07 · 20:18 · 20:51 · 21:01 · "every router that receives these announcements" · 112 · 105 · 21 피어 · "youtube.com has three IP numbers in the DNS" · "can be prevented from spreading throughout the Internet by appropriate routing configuration"), RFC 2308 §7.1("MAY cache a server failure response … MUST NOT cache it for longer than five (5) minutes"), RFC 8767(§4 MAY · §5 "between 1 and 3 days").

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:369 | 낡음 | 근거 목록의 RIPE 주소 `…/publications/news/industry-developments/youtube-hijacking-a-ripe-ncc-ris-case-study` → `…/about-us/news/youtube-hijacking-a-ripe-ncc-ris-case-study/` | 옛 주소가 301 로 새 주소에 넘긴다. 글이 옮긴 타임라인과 수는 새 자리에 그대로 있다 <https://www.ripe.net/about-us/news/youtube-hijacking-a-ripe-ncc-ris-case-study/> | 고침 |
| `2-summary.md`:187 | 사실 | 글이 단 `[?]`(차단용 경로가 파키스탄 밖으로 나간 경위) | RIPE 글에 없고, 당사자가 쓴 다른 1차 글을 찾지 못했다 | 확인하지 못함 |
| `2-summary.md`:207 · `3-answer.md`:75 | 사실 | 글이 단 `[?]`(/25 가 덜 퍼진 까닭 — /24 보다 긴 접두사를 거르는 관행) | RIPE 글에 없다. 망마다 다른 운영 관행이라 한 출처로 가릴 수 없었다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 10 의 합과 검사

- 합: 사실 5 · 질문정답 3 · 낡음 4 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 2. 질문의 글은 한 곳도 고치지 않았다. 정답 파일은 세 곳(47 · 50 · 52)을 고쳤다.
- 불변식 1: 주제마다 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다 · 질문 수(47 · 48 · 51 은 9, 49 · 50 · 52 · 53 은 10)와 정답 제목 수가 `origin/main` 과 같다 · `1-question.md` 의 diff 가 없다 · 파일 목록이 같다.
- 검사: 검사기 테스트 335개 통과 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전에도 873) · `gen_area_readme.py --check` 같음.

### 다음 묶음이 알아야 할 것

- `cs/network/` 의 53 주제가 이 묶음으로 끝났다.
- 이 묶음 밖의 글에 남은 것: `13-routing-protocols-ospf-bgp/2-summary.md`:324 가 RIPE 사례 연구의 옛 주소를 쓴다(301 — 53 에서 고친 것과 같은 주소). 이 묶음의 주제가 아니라 손대지 않았다.
- `rfc-editor.org/rfc/rfcNNNN` 꼴의 주소는 모두 `…/info/rfcNNNN/` 으로 301 이 난다. 저장소 전체가 같은 꼴로 쓰고 원문에 닿으므로 그대로 두었다.
- 글이 단 `[?]` 가운데 소스 한 파일로 가려지는 것(52 의 JDK 8 매핑)은 열어서 풀었다. 관행 · 경위처럼 당사자의 글이 없는 것(53 의 둘)은 그대로 두었다.
- 받아 둔 원문에 RFC 3463 · 5321 · 6376 · 6797 · 7208 · 7489 · 8058 · 8305 · 8463 · 8601 · 9091 · 9989, Cloudflare 캐시 문서 다섯, Fastly 퍼지 문서 둘, PortSwigger 글, AWS 보안 그룹 연결 추적 · VPC Infrastructure security 문서, Kubernetes Network Policies 문서와 2025-02-28 블로그, `nft(8)` · `iptables(8)`, 지금 판의 pcap-filter(7) · tcpdump(1), curl(1), undici `Client` 문서, MDN 글 둘, Chrome DevTools Network reference, Google 발송자 안내와 SMTP 오류 표, Yahoo 발송자 안내, Meta 의 두 글, Let's Encrypt 글 둘, OpenSSL 2021-09-13 글과 verification-options, jdk8u `PlainSocketImpl.c` 가 더해졌다.
