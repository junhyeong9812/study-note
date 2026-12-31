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
