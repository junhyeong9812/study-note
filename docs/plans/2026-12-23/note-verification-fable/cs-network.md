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
