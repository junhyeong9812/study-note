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

## 38-object-storage-and-erasure-coding — 객체 저장소와 소거 부호

### 범위

- 객체 저장소의 모델: 평평한 키 공간(접두사와 구분자로 추론하는 폴더) · 객체는 통째로 바뀐다 · 접두사 단위의 요청 처리량.
- 일관성: S3의 쓰고 바로 읽기(GET · LIST) · 키 하나의 원자성 · 동시 쓰기는 늦은 타임스탬프가 남는다 · 키를 넘는 원자적 갱신 없음 · 버킷 설정은 최종 일관성 · 조건부 쓰기(`If-None-Match: *` · `If-Match`)와 412 · 409 · 404.
- 메타데이터와 데이터 나누기: GFS의 마스터(메타데이터 세 가지 · 청크당 64바이트 미만 · 데이터는 마스터를 거치지 않는다 · 위치는 남기지 않는다) · HDFS NameNode · S3의 색인 · 배치 서브시스템 · Azure의 스트림 관리자와 익스텐트 노드 · Ceph의 메타데이터 풀.
- 소거 부호: (k, m)과 저장 배수 · 리드-솔로몬(GF(2⁸) · 부호 행렬 · 역행렬 · 방데르몽드 행렬에서 만드는 법) · 복구 비용 · LRC(로컬 · 글로벌 패리티, 86%) · 신뢰도 표 · 봉인 뒤 부호화와 부분 쓰기의 제약(HDFS · Ceph) · 장애 도메인과 조각 수.
- 장애 여섯: 조건 없는 PUT의 갱신 유실 · 메타데이터 층 정지(S3 2017) · 복구가 읽기와 네트워크를 잡아먹음 · 랙 하나에 여유를 다 씀 · m = 1과 겹친 고장 · 지웠는데 용량이 줄지 않음.
- 파일: 정리 글(450줄) · 질문 10 · 정답 10 · 단계 학습(절 11 · 새 질문 1 · 통합 1) · `metadata.md`.
- 읽는 자리: 27(체인 복제와 스트라이핑) 뒤. 폴더 번호는 38이고 커리큘럼 정본 10.3절의 27 줄 아래에 더하면서 요지에 읽는 자리를 적었다. README는 생성기로 다시 만들었다.
- 종합 2절 (마)대로 `algorithm/36-erasure-coding-reed-solomon`을 합쳤다. 부호의 수학은 6 · 7절 둘(행렬의 성질과 실험)로 끝났고, 유한체의 구성 · 다항식으로 본 리드-솔로몬 · 오류 정정(소거가 아닌)은 넣지 않았다. 따로 떼어 낼 만큼 늘지 않았다.

### 이미 있어 뺀 것과 가리킨 글

- 멀티파트 업로드 · presigned URL · 조각 체크섬 · 끝내지 않은 업로드의 누적은 `network/42`가 깊게 다룬다. 이 글은 조건부 쓰기가 `CompleteMultipartUpload`에도 걸린다는 한 줄과 장애 6의 가리킴만 뒀다.
- XOR 패리티 · RAID 5의 작은 쓰기 · write hole · RAID 6의 P와 Q는 `os/32`에 있다. 다시 풀지 않고 "m = 1 · m = 2인 소거 부호"로 잇고 9절에서 가리켰다.
- 객체 저장소 위의 원자적 커밋(포인터 교체 · PUT-if-absent · rename이 안전하지 않은 까닭)은 `data-engineering/14`에 있다. 조건부 쓰기의 쓰임으로 가리켰다.
- 오류 검출과 정정 부호(해밍 · CRC) · GF(2)는 `math/14`, 모듈러 역원은 `math/11`, 역원을 구하는 코드는 `algorithm/28` — 가리켰다(`algorithm/28`의 '체'는 에라토스테네스의 체라 갈루아 체와 다르다).
- 설정 서버와 데이터 복제의 분리 · 스트라이핑은 `distributed/27`, 정족수는 `09`, 펜싱 토큰은 `12`, 합의는 `11` — 가리켰다.
- S3 2017-02-28 사건의 전말은 `reliability/53`에 있다. 이 글은 "색인이 모든 요청에 필요하다"는 메타데이터 쪽의 각도만 썼다.
- 체크섬과 scrub은 `os/33` — "틀린 조각을 없는 조각으로 바꾼다"는 한 줄만 쓰고 가리켰다.
- 낱말 검색(erasure · 소거 부호 · Reed-Solomon · 객체 저장소 · object storage · MinIO · multipart · GFS · HDFS): `cs/`에서 이 범위를 정면으로 다루는 글은 없었다(`math/14`에 소거가 한 번, `os/32`에 GF(2⁸)가 한 줄). `languages/` · `playground/`에서 걸린 것은 타입 소거(type erasure)와 브라우저의 `multipart/form-data`로 다른 뜻이었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Amazon S3 User Guide — "What is Amazon S3?"(Objects · Keys · data consistency model · Concurrent applications) · "How to prevent object overwrites with conditional writes" · "Naming Amazon S3 objects" · "Best practices design patterns: optimizing Amazon S3 performance"(3,500 · 11,000 · 503) · "Data protection in Amazon S3"(가용 영역 셋 · 99.999999999% · 99.99%) · "Retaining multiple versions of objects with S3 Versioning" · "Working with delete markers". <https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html>
- AWS, "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region"(2017). <https://aws.amazon.com/message/41926/>
- Ghemawat 외, "The Google File System", SOSP 2003 — PDF 전문에서 2.4 · 2.5 · 2.6 · 5.1.2절. <https://static.googleusercontent.com/media/research.google.com/en//archive/gfs-sosp2003.pdf>
- Huang 외, "Erasure Coding in Windows Azure Storage", USENIX ATC 2012 — PDF에서 1 · 2 · 3 · 4절(LRC의 정의 · 계수 · 86% · 세는 법 · 신뢰도 표 · 익스텐트의 봉인과 부호화). <https://www.usenix.org/system/files/conference/atc12/atc12-final181_0.pdf>
- Apache Hadoop 3.5.0 "HDFS Erasure Coding" · "HDFS Architecture"(`current` 주소가 3.5.0 · 2026-03-24 발행분을 가리켰다. `stable` 주소는 3.3.5라 쓰지 않았다). <https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSErasureCoding.html>
- Ceph `doc/rados/operations/erasure-code.rst` · `erasure-code-profile.rst`(main 가지의 원문). <https://github.com/ceph/ceph/blob/main/doc/rados/operations/erasure-code.rst>
- Plank · Ding, "Note: Correction to the 1997 Tutorial on Reed-Solomon Coding"(UT-CS-03-504, 2003) — 1 · 3절. 1997년 튜토리얼(CS-96-332)도 받았다. <https://web.eecs.utk.edu/~jplank/plank/papers/CS-03-504.pdf>
- Anvin, "The mathematics of RAID-6" — 1절. <https://www.kernel.org/pub/linux/kernel/people/hpa/raid6.pdf>
- Backblaze, "Erasure Coding: Backblaze Open Sources Reed-Solomon Code"(2015-06-16) · "Backblaze Vaults"(2019-06-18) · `Backblaze/JavaReedSolomon`의 `ReedSolomon.java`(`buildMatrix` · `vandermonde`) · `Galois.java`(`GENERATING_POLYNOMIAL`). <https://www.backblaze.com/blog/reed-solomon/>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — `ObjectStoreEc.java` 한 파일(Java 21.0.5 Temurin · Linux 7.0 · 세 번). [A] RS(4,2) · RS(6,3) · RS(10,4) · RS(17,3)에서 조각 1 · 2 · m · m+1개를 지운 모든 조합을 두 가지 행렬로 되살려 원본과 견줌, [B] 방식별 저장 배수와 복구 때 읽는 조각 수(식으로 계산), [B-2] 논문의 계수로 만든 LRC(6,2,2)의 손실 조합별 복구 가능 수(계수 계산과 논문의 세는 법 두 가지)와 조각별 최소 읽기 수, [C] 순수 Java 구현의 부호화 · 복구 · 복사 속도, [D] 인메모리 객체 저장소 모형에서 조건 없는 PUT · `If-Match` · `If-None-Match`.
- [A] · [B] · [B-2]는 세 번의 출력이 글자까지 같다. [C] · [D]는 돌릴 때마다 달라 글에 첫 번째 출력을 싣고 세 번의 범위를 함께 적었다. 정리 글 · 정답의 출력 블록과 코드 블록은 돌린 출력 · 소스와 줄 단위로 대조했다.
- [B-2]는 논문의 86%(실험 180/210 = 85.7%)와 평균 복구 비용 3.6을 그대로 재현했다.
- [D]는 S3 문서의 규칙을 옮긴 모형이다. 실제 S3를 부르지 않았고 글에 그렇게 밝혔다. 409와 타임스탬프 기준의 last-writer-wins는 모형에 없다(모형은 도착 차례로 덮는다).
- 돌리지 않았다 — 실제 S3 · HDFS · Ceph와 적용 3 · 4절의 명령(Docker를 쓰지 않는다). 문서에서 옮겼고 글에 "돌려 보지 않았다"고 밝혔다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/distributed/27-chain-replication-and-striping/2-summary.md` "관련 주제·근거"의 후속·연결 — 온전한 사본 대신 조각과 패리티로 두는 길은 `[38-object-storage-and-erasure-coding](../38-object-storage-and-erasure-coding/2-summary.md)`.
- `cs/distributed/06-replication-strategies/2-summary.md` · `cs/distributed/09-quorums/2-summary.md` "관련 주제·근거"의 후속 — 복제의 저장 비용을 줄이는 소거 부호.
- `cs/os/32-raid/2-summary.md` — "두 개까지 견디기 — RAID 6" 끝이나 "관련 주제·근거": 같은 부호를 기계 · 랙에 걸쳐 쓰는 것.
- `cs/math/14-information-theory-basics/2-summary.md` — 소거가 나오는 자리: 위치를 아는 손실을 고치는 부호의 쓰임.
- `cs/network/42-large-file-upload-patterns/2-summary.md` "관련 주제·근거" — 올린 객체가 저장소 안에서 어떻게 놓이고 `CompleteMultipartUpload`에 조건을 거는 법.
- `cs/data-engineering/14-lakehouse-table-formats/2-summary.md` — "커밋 = 포인터 하나의 원자적 교체" 절의 PUT-if-absent 옆: 객체 저장소의 일관성 모델과 조건부 쓰기.
- `cs/database/20-backup-and-pitr/2-summary.md` "관련 주제·근거" — 백업이 내려앉는 저장소의 내구성과 버전 · 삭제 표시.
- `cs/reliability/53-reliability-incidents/2-summary.md` 사건 1 — 색인 · 배치 서브시스템이 무엇인지(이 글 4절).

### 확인하지 못한 것

- S3 안쪽의 부호 · 조각 배치 · PUT의 커밋 순서는 연 문서에서 찾지 못했다. 4절의 "바이트를 다 쓴 뒤 메타데이터의 한 항목을 바꾼다"는 GFS · Azure의 구조에서 이끈 풀이이고 글에 그렇게 밝혔다.
- Plank의 1997년 튜토리얼 PDF는 수식 글자가 뽑히지 않아, 실험의 둘째 행렬(단위행렬 + 방데르몽드 행)이 그 튜토리얼의 행렬과 글자까지 같은지는 대조하지 못했다. 글에는 "방데르몽드 행렬로 체크섬을 계산하던 튜토리얼의 행렬에 그 성질이 없다는 정정"까지만 적고, 실험의 행렬은 따로 정의했다.
- 실험 A에서 둘째 행렬이 RS(10,4)의 어느 12가지에서 실패하는지는 적지 않았다(수만 셌다).
- Hadoop 문서는 랙 수의 식으로 RS(6,3)에 최소 3개를 주면서, 다른 문단에서는 랙 9개인 클러스터에 `RS-10-4-1024k`가 랙 수준의 내결함성을 지키지 못한다고 적는다(식대로면 4개면 된다). 두 문장이 맞물리지 않아 글에는 식과 "9개 이상 권장"만 썼다.
- Ceph 문서는 릴리스가 아니라 main 가지의 원문이다(Tentacle 이후의 내용이 섞여 있다). 어느 릴리스부터의 값인지는 가리지 않았다.
- Azure 논문의 신뢰도 수치는 논문의 가정(노드 400대 · 16 TB · 1 Gbps · 감지 30분)에서의 값이다. 다른 조건의 값은 확인하지 않았다.
- HDFS의 3벌 복제 배치(두 랙에 나눠 둔다)는 문서에서 확인했지만 글에는 쓰지 않았다. 장애 4의 "복제로 둔다"가 랙 장애에서 얼마나 남기는지는 배치 정책에 달려 있다.
- GFS의 "청크당 64바이트 미만"으로 한 1 PiB 계산은 상한의 어림이다. 파일 이름공간의 메타데이터(파일당 64바이트 미만)는 넣지 않았다.

### 출처 대조

- 출처를 모두 새로 받아 정리 글 · 정답의 사실 문장 약 160개를 대조했고, 실험 소스를 두 번 다시 돌려 [A] · [B] · [B-2]의 출력이 글자까지 같음을 봤다([C] · [D]는 값이 달라지고 방향은 같았다. 조건 없는 PUT의 끝 값 2875 · 2563, 412 응답 49575 · 66164번). 고친 곳은 정리 글 14 · 정답 3곳이다. 출처보다 더 말한 것(S3 모든 저장 클래스가 가용 영역 셋 이상 → Standard, 평평한 키 공간 → 일반 버킷에 한한 이야기, GFS가 "처음 널리 알렸다"는 근거 없는 말을 뺌, S3 안쪽은 "공개 문서에 없다" → 확인하지 못했다), 가리킨 글의 뜻이 다른 것(`algorithm/28`의 체는 에라토스테네스의 체), 실험과 다른 말(붙인 행렬이 "작은 부호"에서만 통과했다 → RS(17,3)도 통과했다), 빠진 조건(소거 부호 파일의 `append`는 `NEW_BLOCK`이면 된다, 익스텐트는 사본 쪽 장애로도 봉인된다, Ceph Tentacle의 최적화가 작은 쓰기와 큰 k의 손해를 줄인다), 정리 글에 없어 정답을 받치지 못하던 LRC의 r + 1 규칙을 더한 것이 주된 것이다. 근거 없는 말 하나("처음 널리")를 지웠다.
- 남은 약한 곳: 실제 S3 · HDFS · Ceph에서 돌린 것이 없다. Ceph의 수치와 권고는 릴리스가 아니라 main 가지의 문서다. 노드 장애 때의 p99와 랙 링크 증상은 구조에서 이끈 장면이지 잰 값이 아니다.

## 39-verifying-distributed-systems — 분산 시스템의 검증

### 범위

- 검증의 대상 셋(설계 · 코드 · 돌아가는 시스템)과 도구 셋의 짝, 셋 모두 "무엇이 옳은가"를 먼저 적어야 한다는 것.
- 모델 검사: TLA+의 상태 · 행동 · 불변식, TLC의 너비 우선 탐색과 가장 짧은 반례, 고장을 행동으로 적기, 상태 폭발, "모델은 코드가 아니다", 검사하지 않은 성질(활성)과 성능은 대상 밖.
- 결정적 시뮬레이션: 비결정의 네 원천과 이음매, 한 스레드 · 시드 하나, 가상 시간, 고장 주입과 buggification, 단언과 검사기, 응용 수준과 하이퍼바이저 수준.
- 이력 검사(Jepsen 방식): 제어 노드 · 프로세스 · 생성기 · 네메시스 · 검사기, 연산의 네 종류와 모르는 연산(`info`), 크래시한 프로세스, 탐색의 값(NP-완전 · 겹침에 지수적)과 줄이는 법, Wing–Gong 탐색과 본 상태의 기억, 트랜잭션 쪽의 Elle(한 문단).
- 셋을 나란히 놓은 표와 그 사이를 메우는 가벼운 방법(S3 ShardStore의 참조 모델) 한 문단.
- 장애 여섯: 모델은 통과했는데 리더 둘 · 고장률이 낮은 초록 · 재현되지 않는 시드 · 가짜 세상이 진짜보다 착함 · 타임아웃을 실패로 적은 거짓 경보 · 끝나지 않는 검사기.
- 파일: 정리 글(445줄) · 질문 10 · 정답 10 · 단계 학습(절 11 · 새 질문 1 · 통합 1) · `metadata.md`.
- 읽는 자리: 34 뒤, 35(증상 색인) 앞. 폴더 번호는 39이고 커리큘럼 정본 10.5b절 표의 끝(35가 시작되는 10.6절 바로 앞)에 줄을 더하면서 요지에 읽는 자리를 적었다. README는 생성기로 다시 만들었다.
- 분석이 합쳐 둔 `math/23-formal-specification-and-model-checking`의 몫(형식 명세와 모델 검사)은 이 글의 2 ~ 4절이 맡는다. 시제 논리의 문법 · 정제(refinement) · 증명 보조기는 다루지 않았다.

### 이미 있어 뺀 것과 가리킨 글

- 히스토리와 선형화의 정의, 선형화와 순차 일관성의 차이, 연산 몇 개짜리 전수 판정기는 `distributed/07`이 이미 다룬다. 이 글은 다시 정의하지 않고 가리켰고, 07에 없는 것(모르는 연산의 다루기 · 본 상태를 기억하는 탐색 · 검사의 값 · Jepsen의 구조)만 썼다.
- 가짜 시계와 결정적 스케줄러(가상 시간 위의 이산 사건 실행기)는 `testing/10` 4절에 있다. 이 글은 그것을 네트워크 · 디스크 · 여러 노드로 넓힌 쪽만 쓰고 스케줄러의 구현은 다시 싣지 않았다.
- "영속 상태를 잃은 노드가 다시 투표"는 `distributed/11`의 장애 5다. 실험 A · B의 결함으로 그대로 가져와 세 도구가 어떻게 만나는지를 보였고, Raft의 규칙은 다시 설명하지 않았다.
- 성질 · 생성기 · 축소 · 모델 기반 테스트는 `testing/14`, 운영 환경의 고장 주입과 게임 데이는 `reliability/45`, 안전성과 활성의 정의는 `distributed/02`, 작은 프로토콜의 전수 탐색은 `distributed/25` 실험 A, 격리 수준의 이상 현상은 `database/14` — 모두 가리키기만 했다.
- 낱말 검색(TLA+ · Jepsen · Knossos · Porcupine · 모델 검사 · 결정적 시뮬레이션 · FoundationDB): `cs/`에서 걸린 것은 `distributed/07`(Jepsen의 일관성 모델 글을 정의의 출처로 인용) · `distributed/25`("모델 검사" 한 낱말) · `algorithm/41`(한 낱말) · `reliability/04`와 `ops-patterns/failure-modes`(Jepsen의 MySQL 분석 인용)뿐이었고 방법을 다룬 글은 없었다. `languages/` · `playground/`에는 이 범위의 글이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Newcombe 외, "Use of Formal Methods at Amazon Web Services"(2014-09-29 판) — PDF 전문. TLA+를 고른 까닭 · TLC의 설명 · 시스템별 표 · DynamoDB의 35단계 · 안전성과 활성 · "we don't" · 형식 명세가 맞지 않는 곳. <https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf>
- Lamport, "My TLA+ Home Page"(2025-10-13 고침) — TLA+의 한 문단 소개. <https://lamport.azurewebsites.net/tla/tla.html>
- TLA+ Toolbox 도움말 "TLC Options"와 `TLCTrace.java`의 주석 — 너비 우선 탐색과 가장 짧은 반례, 워커가 여럿일 때. <https://github.com/tlaplus/tlaplus>
- ongardie/raft.tla — 머리 주석과 `Restart`의 주석. <https://github.com/ongardie/raft.tla>
- tlaplus/tlaplus 릴리스 API — v1.8.0(2026-12-31 게시)과 그 `tla2tools.jar`. <https://github.com/tlaplus/tlaplus/releases/tag/v1.8.0>
- Zhou 외, "FoundationDB: A Distributed Unbundled Transactional Key Value Store"(SIGMOD 2021) — 4절 · 6.2절 · 7절. <https://www.foundationdb.org/files/fdb-paper.pdf>
- FoundationDB 8.0.1 문서 "Simulation and Testing". <https://apple.github.io/foundationdb/testing.html>
- TigerBeetle `docs/internals/vopr.md` · `docs/internals/testing.md` · `docs/concepts/safety.md`(main 가지). <https://github.com/tigerbeetle/tigerbeetle/tree/main/docs>
- Joshi, "Deterministic Simulation Testing"(2026-11-17) — "Sources of Nondeterminism" · "Correctness Checking" · "Trade-offs" · "Strict Coding Rules" · 하이퍼바이저 수준의 곁글. <https://martinfowler.com/articles/deterministic-simulation-testing.html>
- Jepsen README "Design Overview" · 튜토리얼 `04-checker.md` · `05-nemesis.md` · `06-refining.md`. <https://github.com/jepsen-io/jepsen>
- Knossos README(연산의 종류 · 크래시한 프로세스 · 답 셋 · 예 이력 · 명령). <https://github.com/jepsen-io/knossos>
- Kingsbury, "Jepsen: etcd 3.4.3"(2020-01-30) — 요약 · 2절의 시험 설계 · 3.2절(잠금). <https://jepsen.io/analyses/etcd-3.4.3>
- Athalye, "Testing Distributed Systems for Linearizability"(2017-06-04) — 전문. Porcupine README도 받았다(글에는 쓰지 않았다). <https://anishathalye.com/testing-distributed-systems-for-linearizability/>
- Lowe, "Testing for Linearizability" — 1절(Gibbons–Korach) · 3절(Wing–Gong 탐색과 그래프 탐색). <https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabiltyTesting/paper.pdf>
- Horn–Kroening arXiv:1504.00204 · Kingsbury–Alvaro arXiv:2003.10554 — 초록만. <https://arxiv.org/abs/1504.00204> · <https://arxiv.org/abs/2003.10554>
- Bornholt 외, "Using Lightweight Formal Methods to Validate a Key-Value Storage Node in Amazon S3"(SOSP 2021) — 초록 · 1절. <https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3>
- MIT 6.5840 Spring 2026 일정(LEC 8 · LEC 15의 제목). <https://pdos.csail.mit.edu/6.824/schedule.html>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — `VoteOnce.tla`를 TLC 2026.12.31(TLA+ 도구 v1.8.0의 `tla2tools.jar`, Java 21.0.5 Temurin, Linux 7.0)로. [A] 서버 3대 · 임기 2까지에서 투표 기록을 잃는 모델의 반례(여덟 상태), 고친 모델(701개 상태), 재시작 행동을 뺀 모델(282개 상태, `-deadlock`), 서버 3 · 4 · 5대와 임기 상한 1 · 2 · 3의 상태 수. 반례와 3대의 상태 수는 워커 1개로 두 번 돌려 같았다. 결함은 임기 상한 1에서도 같은 자취로 나왔다.
- 돌렸다 — `VerifyDist.java` 한 파일(Java 21.0.5 Temurin · 한 스레드 · 시드 고정). [B] 3대 선거의 결정적 시뮬레이션(시계를 1틱씩 올린다)에서 크래시 확률별로 위반을 찾은 시드 수와 같은 시드의 재현, [C-1] 손으로 만든 이력 셋, [C-2] 주 · 복제본 저장소의 이력 300개씩의 판정, [C-3] 검사기가 훑은 상태 수. 두 번 돌려 실행 시간 한 줄 말고는 글자까지 같았다. 정리 글 · 정답의 출력 블록과 코드 조각은 돌린 출력과 소스에서 옮겼고 스크립트로 줄마다 대조했다.
- 7대 · 임기 2의 TLC 실행은 4분에 distinct 상태 2,602만 개를 넘기고 끝나지 않아 멈췄다. 이 실행은 명세에 `AllowRestart` 상수를 더하기 전의 판으로 돌렸다(상수가 참일 때 두 판의 행동은 같다).
- 실험의 단순화: 모델은 선거만 남기고 메시지 왕복을 행동 하나로 줄였다(로그 · 메시지 유실 없음). 시뮬레이션의 선거도 로그가 없고, 리더가 가끔 스스로 물러나게 해 선거가 되풀이되게 했다. 저장소 모형은 레지스터 하나이고, 복제본은 주의 쓰기를 차례대로 늦게 적용한다. [C-3]은 가능한 길을 모두 훑게 하려고 이력 끝에 "읽을 수 없는 값"의 읽기를 붙였다 — 통과하는 이력의 검사 시간이 아니라 끝까지 훑는 경우의 값이다.
- 돌리지 않았다 — Jepsen · Knossos · Porcupine · FoundationDB · TigerBeetle 자체(Docker를 쓰지 않고, 클러스터가 필요하다). Knossos의 명령은 README에서 옮겼고 글에 "돌려 보지 않았다"고 밝혔다. 적용 3절의 클라이언트 코드는 꼴을 보이는 뼈대이고 돌린 코드가 아니다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/distributed/07-consistency-models/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "히스토리 + 선형화 검사(탐색)" 줄 끝이나 "관련 주제·근거"의 후속에 한 줄: 큰 이력의 검사와 타임아웃 난 연산의 다루기는 `[39-verifying-distributed-systems](../39-verifying-distributed-systems/2-summary.md)`.
- `cs/distributed/11-consensus-raft/2-summary.md` — 장애 5("영속 상태를 잃은 노드가 다시 투표")의 대처 끝이나 "관련 주제·근거": 이 결함을 모델 검사와 시뮬레이션으로 찾는 실험.
- `cs/distributed/25-impossibility-results/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "(모델 검사, 실험 A의 축소판)" 옆에 한 줄.
- `cs/distributed/12-coordination-and-fencing/2-summary.md` "관련 주제·근거" — etcd 잠금을 이력으로 시험한 Jepsen 분석.
- `cs/testing/10-testing-time-and-concurrency/2-summary.md` — 4절(결정적 스케줄러) 끝이나 "관련 주제·근거"의 후속: 같은 생각을 네트워크 · 디스크 · 여러 노드로 넓힌 결정적 시뮬레이션.
- `cs/testing/14-property-based-testing/2-summary.md` "관련 주제·근거"의 후속 — 성질을 분산 시스템의 불변식과 이력 검사로 넓힌 것.
- `cs/reliability/45-chaos-and-resilience-testing/2-summary.md` "관련 주제·근거" — 운영 전 단계의 고장 주입(시뮬레이션 · 이력 검사).
- `cs/algorithm/41-computability-and-halting/2-summary.md` — "모델 검사의 상한 없는 탐색" 낱말 옆에 한 줄.

### 확인하지 못한 것

- Newcombe 외의 글은 Lamport의 사이트에 있는 2014-09-29 판을 받았다. Communications of the ACM에 실린 판은 열지 못했고(ACM 쪽 주소가 자동 요청을 막았다) 두 판의 차이를 대조하지 않았다. 같은 까닭으로 AWS의 2025년 글("Systems Correctness Practices at AWS")도 열지 못해 쓰지 않았다.
- Gibbons–Korach의 원논문과 Wing–Gong의 원논문은 열지 않았다. NP-완전이라는 결과와 탐색의 얼개는 Lowe의 논문과 Athalye의 글에 적힌 대로 옮겼다. Lowe의 논문은 받은 PDF에 발행 연도가 없어 연도를 적지 않았다.
- 워커가 여럿일 때 반례가 얼마나 길어질 수 있는지는 이 모형으로만 봤다(워커 24개로 40번 가운데 7번이 두 상태 더 길었다). 본문의 반례는 워커 1개의 것이다.
- 결정적 하이퍼바이저(Antithesis)는 Joshi의 글에 적힌 설명만 옮겼고 그 제품의 문서는 열지 않았다.
- Horn–Kroening과 Elle은 초록만 읽었다. P-compositionality의 정의와 Elle의 알고리즘은 글에 적지 않았다.
- FoundationDB 문서의 수치(밤마다 수만 번의 시뮬레이션 · 1조 CPU 시간에 맞먹는 양)는 문서의 자기 서술이라 글에 싣지 않았다. TigerBeetle의 "1,024코어에서 24시간"도 같은 까닭으로 싣지 않았다.
- 실험 B의 수치는 이 모형과 이 설정(유실 5% · 지연 1 ~ 8틱 · 선거 타임아웃 30 ~ 60틱)에서의 값이다. 실제 시스템에서 고장률과 찾는 비율의 관계가 같은 모양이라는 근거는 아니다.
- 실험 C-2에서 복제 지연 0 ~ 3틱의 이력 300개가 모두 통과한 까닭(쓰기가 주에 들어간 뒤 다음 읽기가 복제본에 닿기까지 가장 빨라도 3틱)은 시뮬레이션의 사건 차례를 따져 낸 풀이다. 상한을 바꿔 돌린 결과(4틱 13 · 5틱 25 · 6틱 77 · 7틱 128 · 8틱 185개, 3틱은 시드 20,000개에서도 0개)와 맞는다.

### 출처 대조

- 출처를 새로 받아(S3 ShardStore 논문의 PDF만 받아 둔 것을 썼다) 정리 글 · 정답의 사실 문장 약 150개를 대조했고, TLC와 `VerifyDist.java`를 다시 돌려 상태 수 · 반례 · [B] · [C]의 출력이 실행 시간 한 줄 말고는 같음을 봤다(7대의 실행도 4분 안에 끝나지 않았다). 고친 곳은 정리 글 21 · 정답 7 · 질문 4 · 단계 학습 7곳이다. 실제와 다른 말(TLC의 첫 반례는 늘 가장 짧다 → 워커가 하나일 때만이고, 워커 24개로 40번 가운데 7번은 더 길었다. 복제 지연이 "왕복보다 짧으면" 숨는다 → 왕복 2 ~ 8틱에서 지연 상한 4틱이면 이미 걸리고, 경계는 3틱이다. 실험 B는 "이산 사건 루프"다 → 1틱씩 세는 루프다. "검사하지 않은 성질은 지켜지지 않는다" → 지켜진다고 말할 수 없다), 출처보다 더 말한 것(선형성 판정은 NP-완전 → 일반적으로 그렇고 프로세스 수가 고정된 레지스터는 다항 시간, "한 자릿수 빠르다" → 10배 규모, 로그를 더해도 차례가 안 바뀐다 → 대체로, "많은 결함이 작은 범위에서 드러난다" → 드러날 수 있다)이 주된 것이다. 질문에는 빠진 조건(임기 상한, 리더가 스스로 물러남, 같은 틱의 겹침)을 더했다.
- 남은 약한 곳: Jepsen · Knossos · FoundationDB · TigerBeetle은 돌리지 않고 문서로만 확인했다. 실험의 수치는 이 글을 위해 짠 작은 모형의 값이고, 장애 1 ~ 6의 장면은 실제 사고 기록이 아니라 구조에서 이끈 것이다.

## 40-durable-execution-and-workflow-engines — 지속 실행과 워크플로 엔진

### 범위

- 손으로 짠 사가 표(걸음 번호를 저장)와 지속 실행(일어난 일을 이력에 쌓고 코드를 재실행)의 차이, 실행 상태를 통째로 저장하지 못하는 까닭.
- 이력과 재실행의 얼개: 명령 · 사건 · 워크플로 태스크, 캐시와 전용 큐(sticky), 저장되는 타이머.
- 액티비티의 at-least-once(완료 보고 전의 틈) · 이력에는 한 벌로 보인다는 것 · 멱등 키 · 기본 재시도 정책.
- 결정적 재실행의 제약: 맞춰 보는 것(명령의 종류와 정체), 깨는 변경과 깨지 않는 변경, 워크플로 코드에서 하지 않는 것과 엔진이 주는 대체물.
- 판 다루기 셋(패치 · 워커 버전 고정 · 새 실행으로 넘기기)과 재실행 테스트.
- 이력의 한도와 continue-as-new, 이력의 길이에 따른 재실행 시간.
- 엔진의 갈래 표(Temporal · Azure Durable Functions · AWS Lambda durable functions · DBOS · Step Functions) — 코드로 쓰는가 선언으로 쓰는가.
- 장애 다섯: 배포 뒤 조용히 멈춤 · 결제 두 번 · 한도에서 종료 · 가끔만 나는 비결정 오류 · 끝없는 재시도.
- 파일: 정리 글(440줄) · 질문 10 · 정답 10 · 단계 학습(절 11 · 새 질문 1 · 통합 1) · `metadata.md`.
- 읽는 자리: 23 뒤. 폴더 번호는 40이고 커리큘럼 정본 10.5절 표의 23 줄 바로 아래에 줄을 더하면서 요지에 읽는 자리를 적었다. 등급은 작업 목록의 B를 `심화`로 옮겼다. README는 생성기로 다시 만들었다.

### 이미 있어 뺀 것과 가리킨 글

- 사가의 보상 · 피벗 · 상태 기계는 `distributed/15`, "조정자는 영속 상태 기계다"와 손으로 짠 사가 표 · 재시작 복구는 `distributed/23`이 다룬다. 이 글은 다시 설명하지 않고 23의 표와 견주는 데서 시작했다. 두 글은 워크플로 엔진을 "상태 저장 · 재시도 · 타이머를 엔진이 맡는다"는 한 줄로만 적고 있어 엔진의 얼개(이력 · 재실행 · 결정성)는 겹치지 않는다.
- 스케줄러의 이중화 · 중복 실행 방지 · 놓친 회차는 `reliability/30`, 배치의 청크 커밋과 체크포인트는 `reliability/31`이 다룬다. 고르는 표에서 가리키기만 했다.
- 멱등성과 멱등 키의 설계는 `reliability/13` · `api-design/05`, 재시도 간격은 `reliability/06`, 이벤트 소싱의 접기와 스냅샷은 `distributed/22` — 모두 가리키기만 했다.
- 작업 목록이 경계로 든 `data-engineering/18`(DAG 스케줄러)은 이 작업 트리에 아직 없다. 링크하지 않고 9절에 경계를 한 문장으로 적었다.
- 낱말 검색(Temporal · durable execution · 지속 실행 · 워크플로 엔진 · Cadence · Step Functions · 결정적 재실행): `cs/`에서 걸린 것은 `distributed/15` · `distributed/23` · `ops-patterns/08-saga` · `systems/orchestration-choreography`의 한 줄 언급뿐이었다(Temporal · Camunda · Step Functions의 이름). 나머지 걸린 글은 "temporal"이 다른 뜻(시간 타입 · temporal table)이었다. `languages/` · `playground/`에는 이 범위의 글이 없었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- Temporal 문서 저장소(temporalio/documentation main 가지, 2026-12-30 커밋 2e888d2)의 원문 `.mdx` — `durable-execution` · `workflow-definition`(Deterministic constraints · Changing Activity arguments and options · Intrinsic non-deterministic logic · Versioning) · `tasks` · `workflow-execution`(Replays · Commands) · `event`(Activity Events · Event History limits · Side Effect) · `limits` · `sticky-execution` · `timers-delays` · `activity-definition`(Idempotency) · `retry-policies`(기본값) · `continue-as-new` · `worker-versioning` · Java `basics`(Workflow logic requirements) · Java `versioning` · Java `side-effects`. <https://github.com/temporalio/documentation>
- Burckhardt 외, "Durable Functions: Semantics for Stateful Serverless"(OOPSLA 2021) — PDF 전문을 받아 1절 · 2.3절 · 3.5절 · 6절을 읽었다. <https://www.microsoft.com/en-us/research/uploads/prod/2021/10/DF-Semantics-Final.pdf>
- Microsoft Learn "Durable Orchestrations Overview" · "Durable orchestrator code constraints"(2026-10-12 판) · "Versioning in Durable Functions". <https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-orchestrations>
- AWS Lambda 개발자 안내서 "Lambda durable functions" · "Best practices for Lambda durable functions". <https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html>
- AWS Step Functions 개발자 안내서 "Choosing workflow type in Step Functions" · "Step Functions service quotas". <https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html>
- DBOS 문서 "DBOS Architecture" · Java 워크플로 안내(Determinism 절). <https://docs.dbos.dev/architecture>
- Restate 문서 "Key Concepts"(Durable Execution 대목). <https://docs.restate.dev/foundations/key-concepts>
- GitHub 릴리스 API — temporalio/cli v1.11.0(2026-12-17) · temporalio/temporal v1.33.0(2026-12-17) · temporalio/sdk-java v1.42.0(2026-12-08). Maven Central의 `temporal-sdk` 메타데이터(최신 1.42.0).
- arXiv:2103.00033(Burckhardt 외, "Netherite")의 초록도 받았으나 글에는 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — Temporal CLI 1.11.0의 개발 서버(Server 1.33.0, 메모리 저장, Docker 없이 실행 파일 하나)와 Java SDK 1.42.0 · Java 21.0.5 Temurin · Linux 7.0. `Durable.java` 한 파일과 셸 스크립트 셋.
- [A] 액티비티 도중 워커를 `Runtime.halt`로 죽임: 효과 전(A-1) · 효과 뒤 완료 보고 전(A-2) · 멱등 키를 보는 액티비티(A-3). 두 번 돌려 꼴이 같았고 본문은 둘째 실행의 출력이다.
- [B] 타이머를 기다리는 동안 워커를 `kill -9` 하고 워크플로 정의를 바꿈: 비결정 오류로 워크플로 태스크가 실패하고 실행은 `Running`(B-2) · `getVersion`을 넣은 정의로 이어 감(B-3) · `WorkflowReplayer`로 받아 둔 이력을 재실행(B-4) · 난수 갈래의 재실행 200번(B-5 — 96번 실패, 다시 돌려 92번). B-1 ~ B-4는 세 번 돌려 같았다. 타이머만 바꾼 정의 · `ship`을 지운 정의 · 타이머 뒤 두 걸음을 맞바꾼 정의의 재실행은 같은 이력으로 따로 돌렸다.
- [C] 액티비티를 N번 부르는 워크플로: N = 10 · 100 · 1,000 · 5,000의 사건 수(6N + 5)와 재실행 시간, 9,000번을 한 실행으로 돌려 51,201번째 사건에서 종료(427초), 1,000번마다 continue-as-new로 아홉 실행(451초). C-2 · C-3은 한 번씩 돌렸다.
- 정리 글 · 정답의 출력 블록은 돌린 출력에서 옮겼고 스크립트로 줄마다 대조했다. 줄이거나 덧붙인 자리(`…` · `←` · 모은 표)는 블록 앞의 라벨에 적었다.
- 실험의 단순화: 바깥의 효과는 "장부 파일에 한 줄"이다. A-3의 멱등 검사는 파일을 찾아보고 쓰는 것이라 동시에 두 시도가 도는 경우를 막지 못한다(본문에 밝혔다). 재실행 시간은 메모리에 올린 이력만 잰 값이고 서버에서 이력을 받는 시간은 들어 있지 않다.
- 돌리지 않았다 — Azure Durable Functions · AWS Lambda durable functions · Step Functions · DBOS · Restate(문서로만). Temporal의 워커 버전 고정(Worker Versioning)과 운영용 저장소(PostgreSQL · Cassandra 등)도 돌리지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/distributed/23-orchestration-vs-choreography/2-summary.md` — 동작·원리 2절 "조정자는 영속 상태 기계다"의 마지막 줄("Temporal·Camunda 같은 워크플로 엔진은…") 끝이나 "관련 주제·근거"의 연결에 한 줄: 엔진이 상태를 어떻게 맡는지는 `[40-durable-execution-and-workflow-engines](../40-durable-execution-and-workflow-engines/2-summary.md)`.
- `cs/distributed/15-saga/2-summary.md` — "Temporal·Camunda 같은 워크플로 엔진, AWS Step Functions…" 줄 끝이나 "관련 주제·근거".
- `cs/distributed/22-event-sourcing/2-summary.md` "관련 주제·근거" — 이력을 재실행해 실행 상태를 되살리는 쓰임.
- `cs/reliability/30-scheduler-and-cron-ha/2-summary.md` "관련 주제·근거"의 후속 — 시작한 실행을 끝까지 이어 가는 쪽.
- `cs/reliability/31-batch-job-restart-and-checkpoint/2-summary.md` "관련 주제·근거" — 걸음 단위의 이어 가기와 그 한도.
- `cs/reliability/13-idempotency/2-summary.md` · `cs/api-design/05-idempotency-keys/2-summary.md` "관련 주제·근거" — 워크플로 엔진의 액티비티 재시도와 멱등 키.
- `cs/ops-patterns/08-saga/2-summary.md` — "실제 시스템" 줄 옆에 한 줄.

### 확인하지 못한 것

- 작업 목록이 "기준 출처를 열지 못하고 넣은 B"라고 적은 주제다. 교과서나 강의 계획서 같은 기준 문서는 찾지 못했고, 엔진의 공식 문서와 논문 하나를 근거로 삼았다.
- 실험은 Temporal 하나로만 돌렸다. 9절 표의 다른 엔진은 문서의 서술만 옮겼고, 엔진마다 어긋남을 알아채는 정도와 오류의 꼴은 확인하지 않았다.
- A-1의 이력 20 ~ 21번(`WorkflowTaskScheduled` 뒤의 `WorkflowTaskTimedOut`)을 "죽은 워커의 전용 큐로 간 태스크가 시간 초과된 자국"으로 읽은 것은 Sticky Execution 문서의 설명(기본 5초)과 사건의 시각 차(5초)를 맞춰 본 풀이다. 받아 둔 이력에 적힌 타임아웃의 종류는 `SCHEDULE_TO_START`였다(출처 대조 때 확인). 전용 큐로 간 태스크였다는 것은 여전히 풀이다.
- B-2에서 `fetchHistory`가 돌려준 목록에는 15번 뒤에 16 · 17번(`WorkflowTaskScheduled` · `Started`)이 더 있었고 `describe`의 이력 길이는 15였다. 다시 시도 중인 태스크가 임시로 보인 것으로 짐작했고 본문에는 15번까지만 실었다.
- `getVersion`이 "이력에 표시가 없으면 기본 판을 돌려준다"는 것은 실험 B-3의 결과(`no-check`)와 Java 문서의 예로 확인했다. 표시를 남기는 정확한 시점과 여러 번 부를 때의 동작은 문서의 서술만 옮겼다.
- Temporal의 이력 한도 가운데 사건 수(51,200)는 실험으로 봤다. 크기 한도(50 MB)와 경고(10 MB)는 문서의 값만 옮겼다. 실험에서 종료된 실행의 이력 크기는 `describe`가 6,569,903바이트로 보였다.
- 종료된 실행의 이력(사건 51,201개)은 재실행 시간을 재지 못했다(재실행 명령이 결과를 내지 않고 끝났고 까닭을 캐지 않았다).
- 워커 버전 고정의 값("옛 빌드의 워커를 실행이 끝날 때까지 띄워 둔다")은 문서의 "Pinned 워크플로는 한 배포 판에서 끝난다"에서 이끈 것이다.
- Step Functions의 "exactly-once 모델"은 AWS 문서의 표현을 그대로 옮겼다. 그 보장의 안쪽(서비스가 태스크 호출을 어떻게 한 번으로 만드는지)은 열어 보지 않았다.
- 장애 3의 "하루 3,168개, 16일쯤"은 한 바퀴의 사건을 액티비티 쪽 여섯과 타이머 쪽 다섯으로 센 직접 계산이다(실험 B의 이력에서 타이머 한 번에 붙는 사건 다섯을 셌다). 루프를 실제로 돌려 재지는 않았다.
- 장애 1 ~ 5의 장면은 실제 사고 기록이 아니라 실험과 문서에서 이끈 것이다.

### 출처 대조

- 출처를 새로 받아 정리 글의 문장 약 270개(실험의 풀이와 이끈 말 포함)와 정답 · 단계 학습을 대조했고, 실험 A · B · C를 처음부터 다시 돌려 장부 · 이력의 꼴 · 사건 수 · 종료 자리(51,201번째)와 걸린 시간(427초 · 451초)이 같음을 봤다(난수 갈래의 어긋남은 200번 가운데 106번, 재실행 시간은 사건 605개에서 17 ms, 30,005개에서 208 ms로 본문의 범위를 조금 벗어났다). 고친 곳은 정리 글 19 · 정답 7 · 질문 3 · 단계 학습 4곳이다. 틀린 것은 장애 3의 셈(타이머의 사건을 빼고 "한 달쯤" → 한 바퀴에 11개라 16일쯤)이다. 출처보다 넓게 말한 것은 Temporal의 규칙을 엔진 전체의 것처럼 적은 자리(기본 재시도가 무한 — Durable Functions는 액티비티의 예외를 저절로 다시 시도하지 않는다, 인자와 형의 변경 — Azure 문서는 형의 변경도 깨는 변경으로 든다), Step Functions Express의 at-least-once(동기는 at-most-once), 실행이 열려 있는 끝, continue-as-new로 판을 줄인다는 말(Pinned는 판을 물려받는다)이다. 멱등 키는 워크플로 ID를 쓴 실험 코드를 그대로 따르면 실행 사이에 겹칠 수 있는 SDK가 있어 Run ID를 쓰라고 더했다. 단계 학습에 빠져 있던 9절을 넣었다.
- 새로 연 출처: AWS Durable Execution SDK 개발자 안내서 "Determinism during replay", temporalio/sdk-java v1.42.0 `WorkflowStateMachines.java`, temporalio/sdk-go `internal_event_handlers.go`(main 가지).
- 남은 약한 곳: 돌려 본 엔진은 Temporal 하나이고, 9절 표의 나머지와 워커 버전 고정은 문서로만 확인했다. 액티비티 ID가 겹치는 경우는 SDK의 소스만 읽었고 돌려 보지 않았다.
