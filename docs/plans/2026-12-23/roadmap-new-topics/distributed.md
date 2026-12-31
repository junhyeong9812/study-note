# 로드맵의 새 주제 — distributed

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 37-membership-gossip-and-failure-detection — 멤버십 · 가십 · 장애 감지

### 범위

- 멤버십 프로토콜의 두 일(감지 · 전파)과 감지기의 네 성질, 모두에게 하트비트를 보내는 방식의 부하(n²) · 중앙 서버 · 링의 한계.
- 가십: direct mail · anti-entropy · rumor mongering, push 가십의 전파 라운드 수, 가십으로 나르는 하트비트(van Renesse 외)와 Cassandra의 가십.
- SWIM: ping · ping-req · ack, 멤버당 부하와 첫 감지 시간이 무리 크기와 무관한 까닭, probe에 얹는 전파(λ log n), 라운드로빈, 의심 단계와 incarnation 번호의 덮는 규칙.
- 적응형 감지: Lifeguard의 세 부품(자기 건강 점수 · 줄어드는 의심 시간 · Buddy System)과 memberlist 기본값.
- 약한 멤버십과 강한 멤버십의 구분, Redis Cluster의 `PFAIL` → `FAIL`, Cassandra의 UP · DOWN.
- 장애 여섯: 바쁜 노드의 flapping · 손상된 가십의 전파(S3 2008) · 죽은 노드의 재등장 · 분할 뒤 갈라진 무리 · 가십 목록으로 주인 정하기 · 전파보다 짧은 의심 시간.
- 파일: 정리 글(409줄) · 질문 10 · 정답 10 · 단계 학습(절 9 · 새 질문 1 · 통합 1) · `metadata.md`.
- 읽는 자리: 09(정족수) 뒤, 10(리더 선출) 앞. 폴더 번호는 37이고 커리큘럼 정본 10.4절의 첫 줄에 더하면서 요지에 읽는 자리를 적었다. README는 생성기로 다시 만들었다. "권장 학습 순서" 줄은 고치지 않았다(읽는 차례의 설정은 이 작업 밖).

### 이미 있어 뺀 것과 가리킨 글

- φ accrual 감지기의 정의 · 식 · Akka와 Cassandra의 임계값 · 고정 타임아웃과의 비교 실험은 `distributed/02` 실험 B가 이미 다룬다. 이 글은 다시 정의하지 않고 "상대의 분포에 맞추는 적응"으로 한 줄만 쓰고 가리켰다. 제안 범위의 "적응형 장애 감지"는 그래서 Lifeguard(자기 상태에 맞추는 적응) 쪽으로 좁혔다.
- 타임아웃을 분포로 고르는 법은 `distributed/03` — 가리키기만 했다.
- 하트비트 + 선거 타임아웃으로 리더의 고장을 아는 것, 임기, 리더 둘은 `distributed/10` · `distributed/11` — "하나뿐이어야 하는 것은 합의로"의 근거로 가리켰다. Raft의 멤버십 변경(한 번에 한 대 · learner)도 `distributed/11` 6절에 있어 쓰지 않았다.
- 조정 서비스의 세션 · 임시 노드 · 펜싱 토큰은 `distributed/12`, 감지기의 등급(◇W)과 FLP는 `distributed/25` — 가리켰다.
- 저장소 데이터의 anti-entropy(Merkle 트리) · hinted handoff는 `distributed/09` — 가리켰다. 이 글의 anti-entropy는 멤버십 상태의 전체 맞춤만 다룬다.
- 컨슈머 그룹의 하트비트와 세션 타임아웃은 `distributed/18` — 관련 주제에 한 줄.
- 낱말 검색(gossip · 가십 · SWIM · accrual · failure detector · 멤버십 · memberlist): `cs/` 에서 걸린 글은 위의 것과 `ops-patterns/15-crdt`(전파 모양을 한 줄로 부름)뿐이었다. `languages/` · `playground/` 에는 이 범위를 다루는 글이 없었다(걸린 것은 `membership` 연산자 같은 다른 뜻).

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Das · Gupta · Motivala, "SWIM" — PDF 전문. 수식이 글자로 뽑히지 않아 3 · 4 · 6 · 7 · 8쪽은 그림으로 바꿔 읽었다(기대 감지 시간 · 전염 식 · 덮는 규칙 · 2·n_i − 1 · K = 1과 3⌈log(N+1)⌉). <https://www.cs.cornell.edu/projects/Quicksilver/public_pdfs/SWIM.pdf>
- Demers 외, "Epidemic Algorithms for Replicated Database Maintenance" — Xerox PARC CSL-89-1 판(스캔본의 글자 인식). 초록의 세 방법 · 1.2 ~ 1.3절(push의 log₂(n) + ln(n) + O(1)). <https://bitsavers.org/pdf/xerox/parc/techReports/CSL-89-1_Epidemic_Algorithms_for_Replicated_Database_Maintenance.pdf>
- van Renesse · Minsky · Hayden, "A Gossip-Style Failure Detection Service" — 1 · 2절(성질 다섯 · 하트비트 카운터 표 · T_fail · T_cleanup). <https://www.cs.cornell.edu/home/rvr/papers/GossipFD.pdf>
- Dadgar · Phillips · Currey, "Lifeguard" arXiv:1707.00788v2 — I · II · IV · V절(LHM의 증감 · nack 80% · 의심 시간의 식 · 오탐 50배 넘게 감소 · α와 β). <https://arxiv.org/abs/1707.00788>
- hashicorp/memberlist v0.7.0(릴리스 API로 2026-09-16 확인) — `config.go`(설정 주석과 LAN · WAN 기본값) · `util.go`(`suspicionTimeout` · `retransmitLimit`) · `state.go`(의심 시간의 하한 · 상한 · 자기 건강 점수) · README. <https://github.com/hashicorp/memberlist/tree/v0.7.0>
- hashicorp/serf master — `docs/internals/gossip.html.markdown`(SWIM과 다른 점 셋 · Lifeguard · leave intent) · `docs/agent/options.html.markdown`(`reconnect_interval` · `reconnect_timeout` · `tombstone_timeout`). <https://github.com/hashicorp/serf/tree/master/docs>
- Consul 문서 "Gossip"(LAN · WAN 풀) · "consul members"(상태 셋 · `-wan`). <https://developer.hashicorp.com/consul/docs/concept/gossip>
- Apache Cassandra 문서 "Dynamo"의 "Cluster Membership and Failure Detection" · nodetool `gossipinfo` · `status`. 소스 trunk의 `gms/Gossiper.java` · `gms/FailureDetector.java` · `conf/cassandra.yaml`. <https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html>
- Redis Cluster 명세 "Heartbeat and gossip messages" · "Failure detection" · `CLUSTER NODES` 명령 문서 · `redis.conf` 8.12.2(릴리스 API로 2026-12-08 확인). <https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/>
- AWS, "Amazon S3 Availability Event: July 20, 2008" — 원래 주소는 404였고 Internet Archive의 보존본을 받았다. <https://web.archive.org/web/2020/http://status.aws.amazon.com/s3-20080720.html>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — `Membership.java` 한 파일(Java 21.0.5 Temurin · Linux 7.0 · 가상 시간 · 시드 고정). [A] push 가십의 전파 라운드 수, [B] 죽은 노드 없는 100대에서 유실 1 · 5 · 10%와 다섯 방식의 거짓 확정, [C] 한 대 크래시 뒤 첫 감지와 모두 확정. 두 번 돌려 출력이 글자까지 같았고, 정리 글의 출력 블록과 코드 넉 줄은 돌린 출력 · 소스에서 옮겼다.
- 실험을 만들면서 고친 것 하나: 처음 판은 간접 probe를 부탁할 노드를 죽은 노드가 섞인 목록에서 뽑아 빈 자리가 생겼고, 그래서 유실 5%에서 거짓 확정이 89대로 부풀었다. 살아 있다고 보는 노드에서만 뽑게 고친 뒤 36대가 됐다(probe 한 번의 실패 확률로 직접 계산한 기대 건수 약 37과 맞는다). 글에는 고친 뒤의 출력만 실었다.
- 시뮬레이션의 단순화: 메시지 왕복을 한 주기 안에서 끝난 것으로 치고(타임아웃을 시간으로 재지 않는다), 소식은 probe 메시지에만 얹는다(따로 도는 가십 층 · 전체 상태 맞춤 없음). 덮는 규칙은 논문 4.2절의 표를 따랐다. 논문 본문에는 "의심받는 멤버에게 ping이 되면 다른 멤버가 Alive를 퍼뜨린다"는 문장도 있는데, 같은 번호의 Alive는 Suspect를 덮지 못한다는 표와 맞지 않아 당사자의 반박만 구현했다.
- 돌리지 않았다 — Consul · Serf · Cassandra · Redis Cluster 자체(Docker를 쓰지 않는다). 기본값과 진단 명령은 문서와 소스에서 옮겼고 글에 "돌려 보지 않았다"고 밝혔다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/distributed/02-system-and-failure-models/2-summary.md` — 실험 B(φ accrual) 끝이나 "관련 주제·근거"의 후속에 한 줄: 여러 노드가 서로를 감지하고 결과를 나누는 법은 `[37-membership-gossip-and-failure-detection](../37-membership-gossip-and-failure-detection/2-summary.md)`.
- `cs/distributed/03-partial-failure-and-timeouts/2-summary.md` "관련 주제·근거"의 후속 — 타임아웃 판정을 무리 전체로 넓힌 것.
- `cs/distributed/09-quorums/2-summary.md` "관련 주제·근거" — 살아 있는 복제본의 목록이 어디서 오는가(가십 멤버십).
- `cs/distributed/10-leader-election/2-summary.md` — "쓰이는 자료구조·알고리즘"의 장애 탐지기 줄이나 "관련 주제·근거"의 선행에 한 줄: 약한 멤버십으로는 리더를 정하지 못하는 까닭.
- `cs/distributed/12-coordination-and-fencing/2-summary.md` "관련 주제·근거" — 조정 서비스의 멤버십과 가십 멤버십의 차이.
- `cs/distributed/36-distributed-incidents/2-summary.md` "관련 주제·근거" — S3 2008 가십 장애(이 글의 장애 2).
- `cs/ops-patterns/15-crdt/2-summary.md` — "그물 전파(mesh/gossip)" 풀이 옆에 한 줄.

### 확인하지 못한 것

- SWIM 논문과 van Renesse 외 논문이 실린 학회 · 쪽수는 받은 PDF에 없어 적지 않았다(연도만 PDF의 작성일과 본문에서 확인). Demers 외는 PODC 1987에 실렸다는 표기가 받은 판에 있다.
- SWIM의 "주기는 왕복 시간 추정의 세 배 이상"의 까닭은 논문에 없어 글에 적지 않았다.
- memberlist `config.go`의 주석(10,000대에서 상한 120초)과 `util.go`의 식으로 계산한 값(96초)이 다르다. 글에는 둘을 함께 적고 코드를 기준으로 삼았다. 실제 라이브러리를 돌려 재지는 않았다.
- Cassandra 문서는 판이 붙지 않은 latest(받은 날 기준 prerelease 표시가 있는 쪽도 있었다)를, 소스는 trunk를 받았다. 어느 릴리스부터의 값인지는 가리지 않았다.
- Redis Cluster 명세는 판이 붙지 않은 지금의 문서다. `cluster-node-timeout` 기본값만 8.12.2 태그의 `redis.conf`로 확인했다.
- 실험 A의 "앞쪽은 두 배씩, 뒤쪽은 천천히"라는 풀이는 식의 두 항을 내가 읽은 것이다. Demers 외 1.3절은 식과 "push는 남은 곳이 적을 때 느리다"까지만 적는다.
- Lifeguard 논문의 수치(오탐 2% 아래 · 50배)는 논문의 실험 조건(α = 5 · β = 6)에서의 값이다. 다른 조건의 값은 확인하지 않았다.

### 출처 대조

- 출처를 모두 새로 받아 정리 글 · 정답의 사실 문장 약 170개를 대조했고, 실험은 다시 돌려 출력이 글자까지 같았다. 고친 곳은 정리 글 16 · 질문 1 · 정답 3 · 단계 학습 2곳이다. 출처보다 더 말한 것(S3 장애의 "서버 대부분" → "많은 서버", Cassandra가 "주기마다" 씨앗과 가십한다 → 일정한 확률로), 코드와 다른 것(memberlist `AwarenessMaxMultiplier`는 점수가 아니라 배수의 상한), 까닭이 틀린 것(상한 120초 주석과 코드의 차이는 log(N+1)이 아니라 올림에서 난다), 실험보다 넓게 단정한 것(유실 10%에서 "어떤 값으로도 버티지 못했다" → 의심 300주기면 2대), 논문 안의 엇갈림을 글에 밝힌 것(의심받는 멤버에게 ping이 닿은 다른 멤버의 Alive)이 주된 것이다. 지운 문장은 없다.
- 남은 약한 곳: 실험 B는 시드 하나의 출력이다. 시드를 넷 더 바꾸면 유실 5% · 의심 9주기의 거짓 확정이 0 · 0 · 1 · 1대여서 글에 함께 적었다. Consul · Cassandra · Redis의 진단 명령은 돌려 보지 않았다.
