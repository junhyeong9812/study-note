# distributed/38-object-storage-and-erasure-coding — 객체 저장소와 소거 부호: 키 하나에 통째로 쓰는 모델, 복제 대신 조각과 패리티, 메타데이터와 데이터 나누기 — 정리 (힌트)

## 해결하는 문제

[06번](../06-replication-strategies/2-summary.md)은 같은 데이터를 여러 대에 통째로 두는 복제를, [09번](../09-quorums/2-summary.md)은 그 사본 가운데 몇 대의 응답을 기다릴지를 다뤘다. [27번](../27-chain-replication-and-striping/2-summary.md)은 한 로그의 엔트리를 여러 노드에 돌려 가며 나눠 썼지만, 엔트리마다 온전한 사본을 Qw벌 두는 것은 그대로였다. 이 글은 사진 · 백업 · 로그 파일처럼 크고 한번 쓰면 바뀌지 않는 데이터를 수십 억 개 담는 저장소가 **무엇을 약속하고(모델과 일관성), 사본 세 벌의 값을 어떻게 줄이며(소거 부호), 그 둘을 어떤 구조로 받치는지(메타데이터와 데이터 나누기)**를 다룬다. 여기서 나온 "키 하나의 조건부 쓰기"를 [data-engineering/14](../../data-engineering/14-lakehouse-table-formats/2-summary.md)의 테이블 포맷이 커밋에 쓰고, [network/42](../../network/42-large-file-upload-patterns/2-summary.md)의 멀티파트 업로드와 [database/20](../../database/20-backup-and-pitr/2-summary.md)의 백업이 이 저장소에 내려앉는다.

- *객체 저장소(object storage)*: 데이터를 "키 → 객체"의 쌍으로 담는 저장소. 객체는 바이트 덩어리와 그것을 설명하는 메타데이터로 이뤄진다(S3 문서 "Objects").
- *버킷(bucket)*: 객체를 담는 그릇. 키는 버킷 안에서 객체를 가리키는 하나뿐인 이름이다(S3 문서 "How Amazon S3 works").
- *소거 부호(erasure code)*: 데이터를 k조각으로 나누고 패리티 조각을 더 만들어, 일부 조각을 잃어도 남은 조각으로 원본을 되살리는 부호. *소거*는 "어느 조각이 없는지 아는" 손실이다. 어디가 틀렸는지 모르는 오류의 정정은 [math/14](../../math/14-information-theory-basics/2-summary.md)가 다룬다.

쉬운 예: 물품 보관소.
- 가방을 맡기면 번호표를 준다. 번호표로 가방을 통째로 찾고, 내용물을 바꾸려면 새 가방을 같은 번호로 다시 맡긴다. 보관소 안에서 가방을 열어 양말 한 켤레만 바꿔 주지는 않는다.
- 어느 선반에 무엇이 있는지는 접수대의 장부가 안다. 장부는 작고 자주 바뀌며, 장부가 없으면 선반이 멀쩡해도 가방을 찾지 못한다.
- 귀한 서류를 잃지 않으려고 세 부를 복사해 세 창고에 두면 종이가 세 배 든다. 여섯 장으로 나누고 "검산 쪽지" 석 장을 더해 아홉 창고에 두면 종이는 1.5배이고, 아홉 장 가운데 어느 석 장을 잃어도 되살린다. 대신 한 장을 되살리려면 다른 여섯 장을 모두 가져와야 한다.

똑같은 구조다. 통째로 맡기고 찾는 단순한 약속(모델), 작고 중요한 장부와 크고 많은 짐의 분리(메타데이터와 데이터), 사본 대신 검산 쪽지(소거 부호)와 그 값(복구 때 읽는 양) — 이 셋이 서로를 받친다.

실무 예:
- Amazon S3의 Standard 저장 클래스는 객체를 한 리전의 가용 영역 셋 이상에 걸친 여러 장치에 중복해 두고, 한 해 동안 객체의 내구성 99.999999999%를 목표로 설계했다고 적는다. 가용 영역 하나에만 두는 저장 클래스(One Zone-IA)도 있다(S3 문서 "Data protection in Amazon S3").
- HDFS는 3벌 복제의 저장 오버헤드가 200%이고 소거 부호를 쓰면 흔한 설정에서 50%를 넘지 않는다고 적는다(Hadoop 3.5.0 문서 "HDFS Erasure Coding"). Windows Azure Storage는 소거 부호로 저장 비용을 원본의 1.33배까지 낮췄다(Huang 외 2012, 1절).

## 동작·원리

### 1. 객체 저장소의 모델 — 키 하나에 객체를 통째로

```text
  버킷 amzn-s3-demo-bucket
    키(1,024바이트까지의 UTF-8 문자열)          객체 = 데이터 + 메타데이터
    ─────────────────────────────────────    ─────────────────────────────
    Development/Projects.xlsx            →   (바이트 덩어리, Content-Type, 수정 시각, ETag …)
    Finance/statement1.pdf               →   …
    s3-dg.pdf                            →   …
       └ "폴더"는 없다. 키 이름의 앞머리(접두사)와 구분자 "/"로 콘솔이 폴더처럼 보여 줄 뿐이다
```

- 데이터 모델은 평평하다. 버킷을 만들고 버킷이 객체를 담는다. 하위 버킷이나 하위 폴더의 계층은 없고, 콘솔과 SDK가 키 이름의 접두사와 구분자로 계층을 **추론해** 보여 준다. 콘솔의 "폴더 만들기"는 접두사와 구분자를 키로 하는 0바이트 객체를 만드는 것이다(S3 문서 "Naming Amazon S3 objects"). 이 글의 S3 이야기는 대부분의 쓰임에 권하는 일반 버킷(general purpose bucket)의 것이다. 지연을 줄이려고 따로 둔 디렉터리 버킷은 객체를 계층 디렉터리로 두고 접두사 한도도 없다(S3 문서 "What is Amazon S3?"의 Buckets).
- 객체는 버킷 안에서 키(버전 관리를 켰으면 키와 버전 ID)로 식별된다(S3 문서 "Objects"). 키는 UTF-8로 최대 1,024바이트이고, 접두사와 구분자도 이 길이에 든다("Naming Amazon S3 objects").
- 쓰기의 단위는 객체 하나다. 같은 키에 다시 PUT하면 객체가 통째로 바뀐다. 버전 관리를 켠 버킷에서는 덮어쓰기가 새 버전을 만들고, 버전 하나하나는 앞 버전과의 차이가 아니라 **온전한 객체**다(S3 문서 "Retaining multiple versions of objects with S3 Versioning").
- 요청 처리량은 접두사 단위로 는다. S3는 파티션된 접두사 하나에 초당 3,500건 이상의 PUT · COPY · POST · DELETE, 11,000건 이상의 GET · HEAD를 받고, 트래픽이 늘면 접두사에 파티션을 붙여 가며 늘린다. 늘리는 동안은 503(Slow Down)이 날 수 있다(S3 문서 "Best practices design patterns: optimizing Amazon S3 performance").
  - *파티션(여기서의 뜻)*: 더 높은 요청 속도를 받으려고 S3가 접두사에 붙이는 자원의 단위.
  - S3는 `/`를 특별한 글자로 다루지 않는다. 그래서 키를 폴더 모양으로 나누는 것만으로는 처리량이 늘지 않고, 요청이 여러 접두사에 고르게 퍼져야 한다. 문서는 키 이름의 해시에서 한 글자를 앞에 붙이는 방법을 예로 든다(같은 문서).

파일 시스템과 견주면 빠진 것이 눈에 띈다. 디렉터리 트리가 없고, 여러 키를 한 번에 바꾸는 연산이 없다(2절). 빠진 덕에 저장소가 할 일이 "키 하나를 객체 하나로 바꾼다"로 줄고, 그 단순함이 4절의 구조와 9절의 소거 부호를 가능하게 한다.

### 2. 일관성 — 키 하나는 강하게, 키 여럿은 응용이

S3 문서 "Amazon S3 data consistency model"이 약속하는 것과 약속하지 않는 것이다.

| 약속 | 내용 |
|---|---|
| 쓰고 바로 읽기 | 성공한 PUT 응답을 받은 뒤에 시작한 읽기(GET · LIST)는 그 쓰기를 본다. 새 객체, 덮어쓰기, DELETE 모두, 모든 리전에서 |
| 키 하나의 원자성 | 한 스레드가 PUT하는 동안 다른 스레드가 GET하면 옛 데이터나 새 데이터를 받는다. 반쯤 쓰인 데이터는 받지 않는다 |
| 동시 쓰기 | 잠금이 없다. 같은 키에 PUT 둘이 동시에 오면 타임스탬프가 늦은 쪽이 남는다(last-writer-wins) |
| 여러 키 | 키를 넘는 원자적 갱신은 없다. 한 키의 갱신을 다른 키의 갱신에 매이게 하려면 응용이 만들어야 한다 |
| 버킷 설정 | 최종 일관성이다. 버킷을 지운 직후의 버킷 목록에 그 버킷이 남아 보일 수 있다 |

- "쓰고 바로 읽기"는 [07번](../07-consistency-models/2-summary.md)의 강한 일관성 쪽이다. 문서의 예: 새 객체를 쓰고 바로 목록을 보면 그 객체가 있고, 지우고 바로 읽으면 없다.
- 동시 쓰기에서 어느 쪽이 남는지는 예측하지 못한다. S3가 요청을 받는 차례와 응용이 확인 응답을 받는 차례가 네트워크 지연에 따라 달라지기 때문이다. 문서는 두 쓰기가 모두 확인된 뒤에 읽어 보라고 적는다(같은 문서 "Concurrent applications").

잠금이 없는 대신 **조건부 쓰기**가 있다(S3 문서 "How to prevent object overwrites with conditional writes").

```text
  If-None-Match: *          같은 키의 객체가 없을 때만 쓴다      있으면 412 Precondition Failed
  If-Match: <ETag>          지금 객체의 ETag가 이 값일 때만 쓴다   다르면 412, 객체가 없으면 404
```

- *ETag*: 객체의 내용이 바뀌면 달라지는 문자열. 읽을 때 받아 두었다가 쓸 때 조건으로 낸다.
- 같은 이름에 조건부 쓰기가 여럿 오면 먼저 끝난 쓰기 하나가 성공하고 나머지는 412를 받는다. 동시에 온 요청에는 409 Conflict가 날 수도 있다(같은 문서 "Conditional write behavior").
- `PutObject` · `CompleteMultipartUpload` · `CopyObject`에 쓸 수 있다. 진행 중인 멀티파트 업로드는 아직 객체가 아니어서 조건 판정에 들지 않는다.
- 이것은 키 하나에 대한 compare-and-swap이다. "읽고, 고치고, 읽은 그대로일 때만 쓴다"를 되풀이하면 잠금 없이 갱신을 잃지 않는다. 테이블 포맷이 커밋 파일을 "없을 때만 쓰기"로 만드는 것도 이 연산이다([data-engineering/14](../../data-engineering/14-lakehouse-table-formats/2-summary.md)). 한 순간에 주인이 하나여야 하는 일에 쓰는 펜싱 토큰은 [12번](../12-coordination-and-fencing/2-summary.md)에 있다.

### 3. 실험: 키 하나에 여럿이 동시에 쓰면

2절의 규칙만 옮긴 인메모리 모형이다(실제 S3를 부르지 않았다). 키 하나의 교체는 원자적이고, 조건 헤더가 없으면 나중 쓰기가 덮는다.

```java
        int put(String key, byte[] body, String ifMatch, boolean ifNoneMatchAny) {
            StoredObject next = new StoredObject("etag-" + sequence.incrementAndGet(), body);
            if (ifNoneMatchAny) return objects.putIfAbsent(key, next) == null ? 200 : 412;
            if (ifMatch == null) { objects.put(key, next); return 200; }
            while (true) {
                StoredObject current = objects.get(key);
                if (current == null) return 404;
                if (!current.entityTag().equals(ifMatch)) return 412;
                if (objects.replace(key, current, next)) return 200;
            }
        }
```

객체 하나에 숫자를 담아 두고, 스레드 8개가 저마다 2,000번씩 "읽고 1을 더해 다시 PUT"한다.

(실험, Java 21.0.5 Temurin 인메모리 모형 · Linux 7.0 · 스레드 8개, 2026-12-31)

```text
== [D] 객체 하나에 든 카운터를 스레드 8개가 2,000번씩 읽고 +1 해서 다시 PUT (인메모리 모형)
  쓰는 법                         | 기대 16000 | 끝의 값 | 사라진 증가 | 412 응답
  조건 없는 PUT (나중 쓰기가 이김)        |      16000 |    2724 |       13276 | 0
  If-Match: <읽은 ETag> + 재시도    |      16000 |   16000 |           0 | 58774
  같은 새 키에 8개가 If-None-Match: * 로 PUT → 200 응답 1개, 412 응답 7개
```

- 조건 없는 PUT은 모두 200을 받았는데 증가의 83%가 사라졌다. 세 번 돌려 끝의 값이 2724 · 3042 · 2911이었다. 저장소는 약속을 어기지 않았다. PUT마다 원자적이었고 읽기마다 최신 값을 줬다. 사라진 것은 "읽기와 쓰기 사이"에 끼어든 남의 쓰기다.
- If-Match를 붙이면 끝의 값이 세 번 모두 16000이었다. 값은 412 응답이다(55817에서 65855번). 한 키에 쓰기가 몰리면 실패하고 다시 하는 일이 성공보다 세 배 넘게 많았다. 조건부 쓰기는 다툼이 드문 키에 맞는다.
- 같은 새 키에 "없을 때만 쓰기" 8개를 보내면 하나만 성공했다. 여럿 가운데 하나를 뽑는 데 쓸 수 있다.

### 4. 메타데이터와 데이터를 나눈다

객체 저장소 안쪽은 두 층으로 갈린다. "이 키의 바이트가 어디에 있나"를 아는 층과 바이트를 들고 있는 층이다.

```text
                   ① 키 → 위치를 묻는다 / 새 자리를 받는다
   클라이언트 ───────────────────────────────▶  메타데이터 층
       │                                       (키 → 조각들의 위치, 크기, 체크섬, 버전)
       │                                        작다 · 자주 바뀐다 · 차례가 중요하다
       │                                        → 복제 + 로그, 합의로 지킨다
       │
       │           ② 바이트는 데이터 노드와 직접 주고받는다
       └─────────────────────────────────────▶  데이터 층
                                               (바뀌지 않는 큰 바이트 덩어리)
                                                크다 · 많다 · 쓰고 나면 그대로다
                                                → 복제나 소거 부호로 지킨다
```

이 나눔이 또렷이 보이는 예가 Google File System이다(Ghemawat 외 2003).

- 마스터 한 대가 메타데이터 세 가지(파일 · 청크 이름공간, 파일에서 청크로의 매핑, 청크 사본들의 위치)를 메모리에 둔다. 앞의 둘은 연산 로그에 남기고 그 로그를 다른 기계에도 복제한다(2.6절).
- 클라이언트는 파일 데이터를 마스터를 거쳐 읽거나 쓰지 않는다. 어느 청크 서버에 물어야 하는지만 마스터에게 묻고, 답을 한동안 캐시한 뒤 청크 서버와 직접 주고받는다. 마스터가 병목이 되지 않게 하려는 것이다(2.4절).
- 청크는 64 MB이고, 마스터는 청크 하나에 64바이트 미만의 메타데이터를 둔다(2.5 · 2.6.1절). 1 PiB면 청크가 2^50 ÷ 2^26 = 2^24개(약 1,678만 개)이고, 메타데이터는 2^24 × 64바이트 = 1 GiB를 넘지 않는다(직접 계산). 데이터와 메타데이터의 크기가 백만 배쯤 다르다.
- 청크의 위치는 마스터가 디스크에 남기지 않는다. 시작할 때와 청크 서버가 들어올 때 청크 서버에게 물어서 안다(2.6.2절). 어느 디스크에 무엇이 있는지의 최종 답은 그 디스크를 가진 쪽에 있기 때문이다.

같은 모양이 뒤의 시스템에도 있다.

- HDFS의 NameNode는 모든 메타데이터의 중재자이자 저장소이고, 사용자 데이터가 NameNode를 거쳐 흐르지 않게 설계돼 있다(Hadoop 3.5.0 문서 "HDFS Architecture").
- S3에는 리전의 모든 객체의 메타데이터와 위치 정보를 맡는 색인 서브시스템과, 새 저장 공간을 배정하는 배치 서브시스템이 있다. 색인은 GET · LIST · PUT · DELETE 모두에 필요하고, 배치는 PUT에 쓰이며 색인이 돌아야 돈다(AWS "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region").
- Windows Azure Storage의 스트림 층은 Paxos로 복제한 스트림 관리자가 메타데이터를, 익스텐트 노드가 데이터를 맡는다(Huang 외 2012, 4.1절).
- Ceph에서 CephFS는 소거 부호 풀을 메타데이터 풀로 받지 않는다. RBD도 데이터는 소거 부호 풀에, 메타데이터는 복제 풀에 두게 한다(Ceph 문서 "Setting Up Erasure-Coded Pools").

나누는 까닭은 두 층이 바라는 것이 다르기 때문이다. 메타데이터는 작지만 "이 키는 지금 이 객체다"를 모두에게 같은 차례로 보여 줘야 하므로 로그와 합의([11번](../11-consensus-raft/2-summary.md))의 일이다. 데이터는 크지만 쓰고 나면 바뀌지 않으므로, 차례를 따질 일이 없고 싸게 오래 지키는 것이 일이다. 2절의 "키 하나의 원자성"은 큰 바이트를 원자적으로 쓰는 것이 아니라, 바이트를 다 써 놓은 뒤 메타데이터의 한 항목을 새 위치로 바꾸는 것으로 만들 수 있다(이 한 문장은 위 구조에서 내가 이끈 풀이다. S3 안쪽이 이렇게 되어 있는지는 확인하지 못했다).

### 5. 복제 대신 소거 부호 — 데이터 k조각에 패리티 m조각

```text
  복제 3벌                       소거 부호 (k = 6, m = 3)
  [ D ] [ D ] [ D ]              [d0][d1][d2][d3][d4][d5] + [p0][p1][p2]
  원본의 3배를 쓴다                원본의 (6+3)/6 = 1.5배를 쓴다
  사본 2개를 잃어도 된다            9조각 가운데 어느 3조각을 잃어도 된다
```

- *데이터 조각 · 패리티 조각*: 원본을 같은 크기로 자른 k개와, 그것들로 계산해 만든 m개. 시스템마다 shard · fragment · chunk · block이라 부른다. 이 글은 조각이라 한다.
- 저장 배수는 (k + m) / k다. Ceph 문서는 4+2면 1.5배, 3벌 복제면 3.0배라고 적는다("Erasure-coded pool overhead"). HDFS 문서의 예로는 블록 6개짜리 파일이 3벌 복제에서 18블록, 6+3 부호에서 9블록을 쓴다.
- [os/32](../../os/32-raid/2-summary.md)의 RAID 5는 m = 1(XOR 패리티 하나), RAID 6은 m = 2인 소거 부호다. HDFS 문서도 저장 시스템에서 소거 부호의 가장 대표적인 쓰임으로 RAID를 든다. 달라진 것은 조각을 한 기계의 디스크들이 아니라 **서로 다른 기계 · 랙**에 둔다는 것이다.
- 바라는 성질은 "n = k + m조각 가운데 **어느 k개만** 있으면 원본이 나온다"이다. 이 성질을 가진 부호가 6절의 리드-솔로몬이다.

실제로 쓰이는 값이다.

| 곳 | 부호 | 근거 |
|---|---|---|
| HDFS | 내장 정책 `RS-3-2-1024k` · `RS-6-3-1024k` · `RS-10-4-1024k` · `XOR-2-1-1024k` 등. 기본은 RS(6,3) | Hadoop 3.5.0 문서 |
| Ceph | 기본 프로파일 k = 2, m = 2. 잘 모르겠으면 4+2나 6+3 | Ceph 문서 |
| Backblaze Vault | 데이터 17 + 패리티 3, 스토리지 팟 20대에 하나씩 | Backblaze 2015 · 2019 |
| Windows Azure Storage | LRC(12,2,2) — 8절 | Huang 외 2012 |

### 6. 리드-솔로몬 — 행렬 곱 한 번, 역행렬 한 번

조각을 숫자의 줄로 보고 연립방정식을 세운다. 미지수는 데이터 조각 k개이고, 남아 있는 조각 하나가 식 하나다. 식 k개가 서로 독립이면 풀린다.

```text
  부호 행렬(n × k)       데이터          조각
  ┌ 1 0 0 0 ┐          ┌ d0 ┐        ┌ d0 ┐   위 k행이 단위행렬이라
  │ 0 1 0 0 │          │ d1 │        │ d1 │   데이터 조각은 원본 그대로다
  │ 0 0 1 0 │    ×     │ d2 │   =    │ d2 │
  │ 0 0 0 1 │          └ d3 ┘        │ d3 │
  │ a b c d │                        │ p0 │   아래 m행이 패리티를 만든다
  └ e f g h ┘                        └ p1 ┘

  d1과 d3을 잃었다 → 그 두 행을 지운다 → 남은 4행이 4×4 행렬
  그 역행렬 × 남은 네 조각 = 원본 d0..d3
```

- 부호 행렬에 데이터를 곱하면 조각이 나온다. 조각을 잃으면 그 행을 지우고, 남은 행으로 만든 k × k 행렬의 역행렬을 남은 조각에 곱해 원본을 얻는다(Backblaze 2015 "Reed-Solomon Encoding Matrix Example").
- 그러려면 행렬이 "**어느 m행을 지워도** 남은 k × k가 역행렬을 가진다"는 성질을 가져야 한다(Plank · Ding 2003, 3절).
- 계산은 정수가 아니라 갈루아 체 GF(2⁸)에서 한다. 원소가 0부터 255까지라 바이트 하나가 원소 하나이고, 덧셈은 XOR이며, 곱셈은 다항식 곱을 x⁸ + x⁴ + x³ + x² + 1로 나눈 나머지다(Anvin "The mathematics of RAID-6" 1절. Backblaze 구현의 `GENERATING_POLYNOMIAL = 29`가 같은 다항식의 아래 여덟 비트다).
  - GF(2⁸)로는 조각을 모두 합쳐 256개까지 쓸 수 있다(Backblaze 2015).
  - *체(field)*: 0이 아닌 원소마다 곱셈의 역원이 있는 수 체계. 역행렬을 구하려면 나눗셈이 되어야 한다. 0부터 255까지의 정수를 256으로 나눈 나머지로 계산하면 짝수에 역원이 없어서 쓸 수 없다(역원의 조건은 [math/11](../../math/11-modular-arithmetic/2-summary.md), 나머지 세계에서 역원을 구하는 코드는 [algorithm/28](../../algorithm/28-number-theory/2-summary.md). 그 글의 '체'는 소수를 거르는 에라토스테네스의 체로, 여기의 체와 다른 말이다).
- 그런 행렬을 만드는 법: n × k 방데르몽드 행렬(r행 c열이 r^c)을 만들고, 위쪽 k × k의 역행렬을 오른쪽에 곱한다. 위쪽이 단위행렬이 되면서 성질은 그대로 남는다(Backblaze `ReedSolomon.java`의 `buildMatrix`).
- 방데르몽드 행을 쓴다고 이 성질이 저절로 생기지는 않는다. 방데르몽드 행렬로 체크섬을 계산하던 1997년의 튜토리얼도, 거기 실린 행렬에는 위 성질이 없다는 정정을 2003년에 냈다(Plank · Ding 2003, 1절). 7절의 실험에서 단위행렬 아래에 방데르몽드 행을 그냥 붙인 행렬을 함께 돌려 본다.

### 7. 실험: 어떤 조각을 잃어도 되살아나는가

6절을 그대로 옮긴 구현이다. 조각마다 4,096바이트의 무작위 데이터를 넣고, 조각 f개를 지우는 **모든 조합**에 대해 되살린 결과를 원본과 견줬다.

```java
    static int[][] systematicFromVandermonde(Field field, int dataShards, int totalShards) {
        int[][] vandermonde = new int[totalShards][dataShards];
        for (int row = 0; row < totalShards; row++)
            for (int column = 0; column < dataShards; column++) vandermonde[row][column] = field.power(row, column);
        int[][] top = Arrays.copyOfRange(vandermonde, 0, dataShards);
        return multiply(field, vandermonde, invert(field, top));
    }
```

(실험, Java 21.0.5 Temurin · Linux 7.0 · 세 번 돌려 출력이 같음, 2026-12-31)

```text
== [A] RS(k,m): 조각을 f개 지운 모든 조합을 되살려 원본과 견줌 (GF(2^8), 조각 4096바이트)
  부호     | 행렬                     | f=1        | f=2        | f=m           | f=m+1
  RS( 4,2) | 방데르몽드 × 위쪽 역행렬         |     6/6    |    15/15   |    15/15   |     0/20   |
  RS( 4,2) | 단위행렬 + 방데르몽드 행         |     6/6    |    15/15   |    15/15   |     0/20   |
  RS( 6,3) | 방데르몽드 × 위쪽 역행렬         |     9/9    |    36/36   |    84/84   |     0/126  |
  RS( 6,3) | 단위행렬 + 방데르몽드 행         |     9/9    |    36/36   |    84/84   |     0/126  |
  RS(10,4) | 방데르몽드 × 위쪽 역행렬         |    14/14   |    91/91   |  1001/1001 |     0/2002 |
  RS(10,4) | 단위행렬 + 방데르몽드 행         |    14/14   |    91/91   |   989/1001 |     0/2002 |
  RS(17,3) | 방데르몽드 × 위쪽 역행렬         |    20/20   |   190/190  |  1140/1140 |     0/4845 |
  RS(17,3) | 단위행렬 + 방데르몽드 행         |    20/20   |   190/190  |  1140/1140 |     0/4845 |
```

- 위쪽 역행렬을 곱한 행렬은 네 부호 모두에서 m개까지의 모든 조합을 되살렸다. RS(17,3)이면 1,140가지 전부다.
- m + 1개를 잃으면 하나도 되살리지 못했다. 남은 조각이 k − 1개라 미지수 k개에 식이 k − 1개다. 행렬을 어떻게 골라도 넘지 못하는 선이다.
- 단위행렬에 방데르몽드 행을 그냥 붙인 행렬은 나머지 세 부호에서는 통과했지만 RS(10,4)에서 1,001가지 가운데 12가지를 되살리지 못했다. 그 12가지에서는 남은 행들이 독립이 아니어서 역행렬이 없다. 몇 가지 경우를 시험해 통과했다고 부호가 옳은 것이 아니다. 조합을 다 세어 보거나 증명된 구성을 쓴다.

### 8. 소거 부호의 값 — 조각 하나를 고치려고 k조각을 읽는다

저장 공간에서 아낀 것을 다른 데서 치른다.

- **복구 때 읽는 양**: 복제에서는 잃은 사본을 다른 사본 하나에서 베끼면 된다. RS(6,3)에서는 데이터 조각 하나가 없을 때 어느 조각들을 쓰든 여섯 조각이 든다(Huang 외 2012, 2.1절). 논문은 이것을 복구 비용(reconstruction cost)이라 부른다.
- **느린 한 대에 묶인다**: 복구는 읽어야 하는 조각 가운데 가장 느리게 답하는 노드만큼 느리다. 읽는 조각이 많을수록 바쁜(hot) 노드를 만날 확률이 크게 는다(같은 논문 1절. 느린 한 대의 문제는 [systems/straggler](../../systems/straggler/2-summary.md)).
- **장애가 아니어도 복구한다**: 업그레이드로 노드가 몇 초에서 몇 분 내려가 있는 동안 그 조각에 읽기가 오면, 다른 조각들을 읽어 그 자리에서 되살려 답한다. 읽기가 너무 오래 걸릴 것 같으면 원래 조각 읽기와 복구를 함께 걸고 먼저 오는 쪽을 쓴다(같은 논문 1절).
- **CPU와 네트워크**: 부호화와 복호화는 클라이언트와 데이터 노드의 CPU를 더 쓴다. 조각이 랙에 흩어져 있어서 읽기와 쓰기 대부분이 랙 밖으로 나간다(Hadoop 문서 "Cluster and hardware configuration"). Ceph 문서는 소거 부호가 공간을 아끼는 대신 성능에서 큰 값을 치르며, HDD를 쓸 때와 복구 · 백필 때 특히 그렇다고 적는다.

읽는 양을 줄이려고 Azure가 만든 것이 LRC(Local Reconstruction Codes)다.

```text
  LRC(6,2,2):   그룹 x                그룹 y
               x0  x1  x2            y0  y1  y2            p0  p1   ← 글로벌 패리티(여섯 조각 전부로 계산)
                  └─ px ─┘              └─ py ─┘                     ← 로컬 패리티(자기 그룹 세 조각으로 계산)

  x0 하나를 잃음 → x1 · x2 · px 세 조각만 읽는다 (RS(6,3)은 여섯 조각)
```

- (k, l, r) LRC는 데이터 k조각을 l개 그룹으로 나눠 그룹마다 로컬 패리티 하나를 두고, 전체로 글로벌 패리티 r개를 둔다. 저장 배수는 1 + (l + r)/k다(Huang 외 2012, 2.1절). 데이터 조각 하나는 자기 그룹에서 k/l조각을 읽어 되살리고, 임의의 손실은 r + 1개까지 견딘다(2.4절).
- 대가는 견디는 손실이다. LRC(6,2,2)는 패리티가 넷이지만 임의의 4개 손실을 견디지는 못한다. 임의의 3개는 견디고, 4개 손실은 86%를 견딘다(같은 논문 2.2절). x0 · x1 · x2 · px를 함께 잃으면 그 그룹의 데이터 셋을 글로벌 패리티 둘로 풀어야 해서 계수를 어떻게 골라도 풀 수 없다.
- 운영에 쓰는 LRC(12,2,2)는 저장 배수 1.33배에 복구 비용 6이다. 같은 1.33배인 RS(12,4)는 12조각을 읽어야 한다(같은 논문 1 · 3.3절).
- 논문의 신뢰도 모형에서 데이터를 잃기까지의 평균 시간은 3벌 복제 3.5 × 10⁹년, RS(6,3) 6.1 × 10¹¹년, LRC(6,2,2) 2.6 × 10¹²년이다(표 1. 노드 400대 · 노드당 16 TB · 1 Gbps 같은 논문의 가정에서의 값이다).

(실험, Java 21.0.5 Temurin · Linux 7.0, 2026-12-31)

```text
== [B] 같은 원본 12 GiB를 담는 방식별 비용 (계산) — 조각 하나를 잃었을 때 읽는 조각 수는 데이터 조각 기준
  방식           | 조각 수 | 저장 배수 | 쓰는 용량 | 견디는 조각 손실 | 조각 하나 복구에 읽는 조각
  복제 3벌          |       3 |     3.00x |   36.0 GiB | 임의의 2개        | 1
  RS(6,3)        |       9 |     1.50x |   18.0 GiB | 임의의 3개        | 6
  RS(10,4)       |      14 |     1.40x |   16.8 GiB | 임의의 4개        | 10
  RS(12,4)       |      16 |     1.33x |   16.0 GiB | 임의의 4개        | 12
  RS(17,3)       |      20 |     1.18x |   14.1 GiB | 임의의 3개        | 17
  LRC(12,2,2)    |      16 |     1.33x |   16.0 GiB | 임의의 3개        | 6

== [B-2] LRC(6,2,2)를 GF(2^4)로 만들어 조각을 f개 지운 모든 조합의 되살릴 수 있음을 셈
  지운 수 f | 조합 수 | 남은 행의 계수(rank)가 6 = 되살림 | 논문의 세는 법으로 가능 | 비율
          1 |      10 |                                10 |                      10 | 100.0%
          2 |      45 |                                45 |                      45 | 100.0%
          3 |     120 |                               120 |                     120 | 100.0%
          4 |     210 |                               180 |                     180 |  85.7%
          5 |     252 |                                 0 |                       0 |   0.0%
  조각 하나 복구에 읽는 최소 조각 수: x0=3 x1=3 x2=3 y0=3 y1=3 y2=3 px=3 py=3 p0=6 p1=6 → 평균 3.6 (RS(6,3)은 모든 조각이 6)
```

- [B]는 식으로 계산한 표다. k를 키우면 저장 배수는 1에 가까워지고, 조각 하나를 고칠 때 읽는 양은 k에 비례해 는다. RS(17,3)은 3벌 복제의 40%쯤만 쓰지만 조각 하나에 17조각을 읽는다.
- [B-2]는 논문 2.2.1절의 계수(그룹 x는 GF(2⁴)에서 아래 두 비트가 0인 원소, 그룹 y는 위 두 비트가 0인 원소)로 LRC(6,2,2)를 만들어 세었다. 3개 손실은 120가지 모두, 4개 손실은 210가지 가운데 180가지(85.7%)를 되살릴 수 있었다. 논문의 86%와 맞고, 논문 2.2.3절의 세는 법과도 모든 줄에서 같았다. 조각 하나의 복구에 읽는 양은 데이터 조각과 로컬 패리티가 3, 글로벌 패리티가 6이어서 평균 3.6이고, 논문 3.1.1절의 값과 같다.

CPU 값도 쟀다. 표를 찾아 곱하는 순수 Java 구현이다.

(실험, Java 21.0.5 Temurin · Linux 7.0 · 스레드 1개, 2026-12-31)

```text
== [C] 표 찾기 방식의 순수 Java 구현으로 원본 64 MiB를 처리한 속도(스레드 1개, 5회 가운데 가장 빠른 값)
  방식       | 패리티 만들기 | 데이터 조각 하나 되살리기 | (비교) 같은 양의 바이트 복사
  RS( 6,3)  |      391 MiB/s |                 739 MiB/s |       5718 MiB/s
  RS(10,4)  |      290 MiB/s |                 733 MiB/s |       6023 MiB/s
  RS(17,3)  |      369 MiB/s |                 813 MiB/s |       6349 MiB/s
```

- 세 번 돌려 패리티 만들기는 290에서 415 MiB/s, 바이트 복사는 5,718에서 6,349 MiB/s였다. 이 구현에서 부호화는 복사보다 열 배 넘게 느리다. 패리티가 많을수록 느리다(RS(10,4)가 가장 느리다).
- 이 수치는 최적화하지 않은 구현의 것이다. HDFS의 기본 설정은 Intel ISA-L(AVX · AVX2 명령으로 최적화한 라이브러리)을 쓰는 네이티브 구현을 순수 Java 구현보다 먼저 고른다. ISA-L은 따로 빌드해 넣어야 켜진다(Hadoop 문서 "Enable Intel ISA-L"). Backblaze는 자기 Java 구현이 17+3에서 코어 하나로 초당 149 MB를 처리했다고 적었다(Backblaze 2015. 2015년의 하드웨어다).

### 9. 언제 부호로 바꾸나 — 바뀌지 않는 데이터라야 싸다

소거 부호의 조각들은 서로 묶여 있다. 데이터 조각의 한 바이트를 고치면 패리티 조각 m개의 같은 자리도 함께 고쳐야 하고, 그 사이에 죽으면 데이터와 패리티가 어긋난다. [os/32](../../os/32-raid/2-summary.md)의 작은 쓰기(읽기 둘 + 쓰기 둘)와 write hole이 바로 이것이다. 그래서 시스템들은 **더는 바뀌지 않는 데이터**에 부호를 건다.

```text
  Windows Azure Storage의 익스텐트 한살이 (Huang 외 2012, 1 · 4절)

  덧붙이는 중 ──────────▶ 봉인(sealed) ──────────▶ 소거 부호 ──────────▶ 사본 삭제
  3벌 복제                크기가 차면(1 GB에서 3 GB)    뒤에서 천천히,           원래의 3벌을 지운다
  쓰기마다 3대에 기록       더는 바뀌지 않는다          쓰기 경로 밖에서
```

- 쓰는 동안은 복제로, 봉인한 뒤에는 부호로 둔다. 크기가 차지 않아도 사본을 둔 노드에 장애가 나면 그 익스텐트를 봉인하고 새 익스텐트로 옮겨 간다(4.1절). 부호화는 클라이언트 쓰기의 경로 밖에서 비동기로 돈다(Huang 외 2012, 4.2절).
- GFS 논문도 2003년에 같은 판단을 적었다. 읽기 전용 저장이 늘어 패리티나 소거 부호를 살펴보고 있고, 트래픽이 작은 무작위 쓰기가 아니라 덧붙이기와 읽기 위주라서 해 볼 만하다고 봤다(5.1.2절).
- HDFS는 쓰면서 바로 부호화한다(striping). 대신 소거 부호 파일에는 `hflush` · `hsync` · `concat` · `setReplication` · `truncate` · `append`를 지원하지 않는다. `hflush()`와 `hsync()`는 아무 일도 하지 않아서, 불러도 데이터가 디스크에 남았다는 보장이 없다. `append`는 `NEW_BLOCK` 플래그를 켜고 닫힌 파일에 덧붙일 때만 된다(Hadoop 문서 "Limitations". flush의 보장이 필요하면 3벌 복제 파일로 만든다).
- Ceph의 소거 부호 풀은 기본으로 객체 전체 쓰기와 스트라이프 폭에 맞춘 덧붙이기만 받는다. 부분 쓰기는 풀마다 `allow_ec_overwrites`를 켜야 된다(Ceph 문서 "Erasure Coding with Overwrites"). Tentacle부터는 풀에 `allow_ec_optimizations`도 켤 수 있다. 켜면 작은 쓰기가 스트라이프 전체를 읽고 다시 쓰지 않고, 공간 낭비와 k를 키울 때의 성능 손해가 준다(같은 문서 "Erasure Coding Optimizations").

1절의 "객체는 통째로 바뀐다"가 여기서 값을 한다. 객체가 불변이면 부분 갱신이 없고, 부호화는 "새 객체의 조각을 다 쓴 뒤 메타데이터를 바꾼다"로 끝난다.

조각을 어디에 두느냐도 부호의 일부다.

- 조각은 서로 다른 장애 도메인에 둔다. Azure는 한 부호 묶음의 조각을 서로 다른 장애 도메인에 두고, 스탬프의 장애 도메인이 20개까지라 조각 수의 상한을 20으로 잡았다(Huang 외 2012, 3.2 · 3.5절).
- HDFS는 RS(6,3)에 DataNode가 9대 이상 있어야 한다. 랙 장애를 견디려면 랙이 (데이터 + 패리티) ÷ 패리티를 올림한 수 이상이어야 한다. RS(6,3)이면 3개이고, 계획된 중단과 뜻밖의 중단을 함께 견디려면 9개 이상이 좋다(Hadoop 문서). Ceph는 대부분의 프로파일에서 장애 도메인이 k + m개 이상 있어야 하고, k + m + 1개면 운영이 편하다고 적는다(Ceph 문서 "Prerequisites").

## 쓰이는 자료구조·알고리즘

- **갈루아 체 GF(2⁸)와 로그 · 지수 표** — 곱셈을 "로그 둘을 더해 지수 표에서 찾기"로 바꾼다. 실험 코드와 Backblaze `Galois.java`가 이 방식이다. 역원이 있어야 나눗셈이 된다는 바탕은 [math/11-modular-arithmetic](../../math/11-modular-arithmetic/2-summary.md) · [algorithm/28-number-theory](../../algorithm/28-number-theory/2-summary.md)
- **방데르몽드 행렬과 가우스 소거** — 부호 행렬을 만들고, 잃은 행을 뺀 행렬의 역행렬을 구한다. [math/13-linear-algebra-essentials](../../math/13-linear-algebra-essentials/2-summary.md)
- **XOR 패리티와 스트라이핑** — XOR 패리티는 m = 1인 소거 부호이고 LRC의 로컬 패리티다. 데이터를 조각으로 나눠 여러 노드에 펼치는 것이 스트라이핑이다. [os/32-raid](../../os/32-raid/2-summary.md) · [27-chain-replication-and-striping](../27-chain-replication-and-striping/2-summary.md)
- **compare-and-swap** — 조건부 쓰기(`If-Match` · `If-None-Match`)는 키 하나에 대한 CAS다. [12-coordination-and-fencing](../12-coordination-and-fencing/2-summary.md)
- **연산 로그 + 체크포인트** — 메타데이터를 메모리에 두고 변경을 로그로 남긴다(GFS 2.6.3절). [11-consensus-raft](../11-consensus-raft/2-summary.md)
- **체크섬** — 조각이 조용히 썩으면 소거가 아니라 오류가 된다. 조각마다 체크섬을 두면 "틀린 조각"을 "없는 조각"으로 바꿔 소거 부호로 고칠 수 있다. S3는 체크섬으로 데이터 무결성을 주기적으로 검증한다고 적고, Azure는 블록마다 CRC를 두어 읽을 때마다 본다(Huang 외 2012, 4.1절). [os/33-data-integrity-checksums](../../os/33-data-integrity-checksums/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 복제로 둘 것과 부호로 둘 것을 가른다

| 데이터 | 고를 것 | 까닭 |
|---|---|---|
| 메타데이터 · 색인 · 자주 고치는 작은 것 | 복제(+ 합의) | 부분 갱신과 차례가 필요하다. Ceph도 메타데이터 풀은 복제로 둔다 |
| 지금 덧붙이고 있는 로그 · 열린 파일 | 복제 | `hflush` 같은 "여기까지 남았다"가 필요하다 |
| 봉인된 큰 덩어리 · 백업 · 오래된 로그 · 미디어 | 소거 부호 | 바뀌지 않고, 읽기가 드물수록 복구 비용이 덜 아프다 |
| 아주 작은 객체가 대부분 | 복제를 먼저 검토 | Ceph 문서는 아주 작은 객체가 많으면 소거 부호 풀의 공간 낭비가 꽤 커질 수 있다고 적는다 |

### 2. k와 m은 장애 도메인 수에서 거꾸로 정한다

1. 함께 잃을 수 있는 단위(디스크 · 호스트 · 랙 · 가용 영역)를 정하고 그 수를 센다.
2. 조각 수 k + m이 그 수를 넘지 않게 한다. 넘으면 한 도메인에 조각이 둘 이상 놓이고, 도메인 하나의 고장이 여유 m을 한꺼번에 깎는다.
3. m은 "복구가 끝나기 전에 겹쳐 고장 날 수 있는 수"로 정한다. Ceph 문서는 운영 데이터에 m = 1을 강하게 말리고, k가 4를 넘거나 m이 2를 넘는 프로파일은 영향을 다 이해한 뒤에 고르라고 한다. k가 8을 넘는 것은 대부분의 경우 말린다(최적화를 켠 풀에서는 k를 키우는 손해가 아주 작다고 따로 적는다).
4. 남은 자유도로 k를 정한다. k가 크면 공간을 아끼고 복구 때 읽는 양이 는다(실험 B).

### 3. 객체 저장소 위에서 "하나뿐"을 만든다

- 읽고 고쳐 쓰는 객체에는 `If-Match`를 붙이고, 412를 받으면 다시 읽어서 되풀이한다. 새로 만들기만 하는 객체(커밋 파일 · 잠금 표시)에는 `If-None-Match: *`를 쓴다.
- 여러 객체를 한 번에 바꿔야 하면, 새 객체들을 새 키로 먼저 다 쓰고 **"지금 것은 이것"을 가리키는 객체 하나**를 조건부 쓰기로 바꾼다. 원자성이 필요한 곳을 키 하나로 모으는 것이다([data-engineering/14](../../data-engineering/14-lakehouse-table-formats/2-summary.md)의 커밋이 이 꼴이다).
- 키 이름은 요청이 여러 접두사에 퍼지게 짓는다. 날짜나 순번으로 시작하는 키에 쓰기가 몰리면 한 접두사의 한도에 걸린다(1절).

아래 명령은 문서에서 옮겼고 이 PC에서 돌려 보지 않았다.

```bash
# 같은 키의 객체가 없을 때만 쓴다 (있으면 412)
aws s3api put-object --bucket amzn-s3-demo-bucket --key dir-1/my_images.tar.bz2 \
    --body my_images.tar.bz2 --if-none-match "*"

# 읽을 때 받은 ETag와 같을 때만 덮어쓴다 (다르면 412)
aws s3api put-object --bucket amzn-s3-demo-bucket --key dir-1/my_images.tar.bz2 \
    --body my_images.tar.bz2 --if-match "6805f2cfc46c0f04559748bb039d69ae"
```

### 4. 지금 상태를 본다

이 명령들도 문서에서 옮겼고 돌려 보지 않았다.

```bash
# HDFS: 경로의 소거 부호 정책, 등록된 정책, 클러스터가 그 정책을 받칠 수 있는지
hdfs ec -getPolicy -path /warehouse/cold
hdfs ec -listPolicies
hdfs ec -verifyClusterSetup -policy RS-6-3-1024k

# Ceph: 기본 프로파일(k=2, m=2, crush-failure-domain=host)
ceph osd erasure-code-profile get default
```

- 증상이 "느리다"면 지금 읽기가 조각을 그대로 읽는 중인지 되살려 읽는 중(degraded read)인지부터 가른다. 같은 객체라도 노드 하나가 내려가 있으면 읽는 조각 수가 달라진다(8절).
- 증상이 "용량이 안 맞는다"면 현재 버전만이 아니라 옛 버전과 삭제 표시, 끝나지 않은 멀티파트 업로드를 함께 센다(장애 6).

## 장애 시나리오와 대처

### 1. 조건 없는 PUT이 남의 갱신을 덮어쓴다

- **현상**: 두 작업이 같은 객체(목록 파일 · 상태 파일 · 카운터)를 읽고 고쳐 쓴 뒤 한쪽의 변경이 사라져 있다.
- **보이는 형태**: 에러가 없다. 두 PUT 모두 200이다. 나중에 건수가 맞지 않거나 항목이 빠져 있다.
- **원인**: 객체 저장소에는 동시 쓰기를 막는 잠금이 없고, 같은 키의 동시 PUT은 늦은 타임스탬프가 남는다. 실험 D에서 조건 없는 PUT은 증가의 83%를 잃었다.
- **대처**: `If-Match`로 읽은 ETag를 조건으로 건다. 다툼이 잦은 값이면 한 객체에 모으지 말고 쓰는 쪽마다 다른 키로 나눠 쓰고 읽을 때 합친다. 버전 관리를 켜 두면 덮인 버전을 되찾을 수는 있다(S3 문서 "S3 Versioning").

### 2. 메타데이터 계층이 멈추면 멀쩡한 데이터도 읽지 못한다

- **현상**: 저장된 바이트는 하나도 잃지 않았는데 읽기와 쓰기가 모두 실패한다.
- **보이는 형태**: 한 리전의 GET · LIST · PUT · DELETE가 몇 시간 동안 실패하고, 그 저장소에 기대는 다른 서비스가 함께 멈춘다.
- **원인**: 2017년 2월 28일 S3 us-east-1 장애다. 잘못 입력한 명령이 뜻한 것보다 많은 서버를 내렸는데, 그 서버들이 색인 서브시스템과 배치 서브시스템을 받치고 있어서 두 서브시스템을 통째로 다시 시작해야 했다. 색인은 모든 요청에 필요하다. 색인이 12:26(PST)에 GET · LIST · DELETE를 받기 시작해 13:18에 다 회복했고, 배치가 필요한 PUT은 13:54에 돌아왔다. 다시 시작과 메타데이터 무결성 검사가 예상보다 오래 걸렸다(AWS 2017. 사건의 전말은 [reliability/53](../../reliability/53-reliability-incidents/2-summary.md)).
- **대처**: 메타데이터 층을 작은 칸(cell)으로 나눠 한 번에 다시 시작하는 범위와 복구 시간을 줄인다(AWS가 적은 조치). 쓰는 쪽에서는 "데이터의 내구성"과 "서비스의 가용성"을 따로 본다. 내구성 99.999999999%는 지금 읽을 수 있다는 약속이 아니다. S3 문서도 내구성과 가용성(99.99%)을 따로 적는다.

### 3. 노드 하나의 복구가 읽기 지연과 네트워크를 잡아먹는다

- **현상**: 디스크나 노드 하나가 죽은 뒤 데이터 손실은 없는데 읽기 p99가 오르고 랙 사이 링크가 찬다.
- **보이는 형태**: 죽은 노드에 조각이 있던 객체의 읽기가 특히 느리다. 복구가 도는 동안 다른 읽기도 함께 느려진다.
- **원인**: 소거 부호에서는 조각 하나를 되살리려고 k조각을 읽는다. 16 TB 디스크 하나를 채우려면 RS(10,4)에서 160 TB를 읽고 옮겨야 한다. 복제라면 16 TB다(직접 계산, 디스크 크기는 예시). 그 조각에 온 읽기도 k조각을 모아 되살려야 답할 수 있다(8절).
- **대처**: 복구 속도에 상한을 둔다(HDFS는 소거 부호 복구 작업에 `dfs.datanode.ec.reconstruction.xmits.weight`로 가중치를 매겨 DataNode가 한꺼번에 맡는 양을 조절한다). 읽는 양이 적은 부호(LRC)를 쓴다. 자주 읽는 데이터는 복제로 둔다. 복구가 재시도와 겹쳐 스스로 커지는 꼴은 [36번](../36-distributed-incidents/2-summary.md)의 EBS 재미러링 사건과 같은 결이다.

### 4. 장애 도메인보다 조각이 많아 랙 하나에 여유를 다 쓴다

- **현상**: "조각 셋까지 잃어도 된다"던 저장소가 랙 하나의 전원 장애 뒤 디스크 하나가 더 죽자 일부 파일을 읽지 못한다.
- **보이는 형태**: 랙 장애 동안은 읽힌다. 그 사이에 다른 랙의 디스크 하나가 죽으면 특정 파일만 실패한다.
- **원인**: RS(6,3)의 아홉 조각을 랙 세 개에 두면 랙마다 세 조각이다. 랙 하나가 내려가면 세 조각을 한꺼번에 잃어 여유 m = 3을 다 쓴다. 그 상태에서 조각 하나를 더 잃으면 남은 것이 다섯이라 되살리지 못한다(직접 계산). Hadoop 문서의 식 (6 + 3) ÷ 3 = 3은 랙 하나를 견디는 **최소**이고, 문서는 9개 이상을 권한다.
- **대처**: 장애 도메인을 조각 수만큼 둔다(문서의 권고는 RS(6,3)에 랙 9개 이상). 모자란 동안은 랙 하나를 잃으면 여유가 0임을 알고 복구를 서두르고, 잃으면 안 되는 데이터는 복제로 둔다. 조각이 적은 `RS-3-2-1024k`도 랙 셋에서는 2 · 2 · 1로 놓여 같은 일이 생긴다(직접 계산). `hdfs ec -verifyClusterSetup`으로 켜 둔 정책을 클러스터가 받칠 수 있는지 본다.

### 5. 패리티 하나로 돌리다가 겹친 고장에 데이터를 잃는다

- **현상**: 디스크 하나가 죽어 복구하는 중에 다른 디스크가 죽었고 객체 일부가 사라졌다.
- **보이는 형태**: 첫 고장 뒤에도 쓰기가 평소처럼 성공했다. 두 번째 고장 뒤 일부 객체가 읽히지 않는다.
- **원인**: m = 1이면 조각 하나가 없는 동안 여유가 0이다. Ceph는 m = 1인 새 풀의 `min_size`를 k로 잡아, OSD 하나가 내려가 있어도 **중복 없이** 쓰기를 계속 받는다. 문서는 고장이 겹치면 데이터 손실을 예상하라고 적는다(Ceph 문서 "Erasure-coded pool overhead"의 표).
- **대처**: 운영 데이터에는 m을 2 이상으로 둔다. `min_size`를 k + 1로 올리면 손실 대신 점검 중 쓰기 불가를 받는다(같은 표). 어느 쪽을 받을지를 미리 정한다.

### 6. 지웠는데 용량이 줄지 않는다

- **현상**: 객체를 지우는 배치를 돌렸는데 버킷의 저장량과 요금이 그대로다.
- **보이는 형태**: 목록에는 객체가 없다. GET은 404이고 응답에 `x-amz-delete-marker: true`가 붙는다.
- **원인**: 버전 관리를 켠 버킷에서 버전 ID 없이 DELETE하면 객체는 지워지지 않고 삭제 표시(delete marker)가 현재 버전이 된다. 옛 버전은 남아 있고, 버전마다 온전한 객체로 요금이 붙는다. 버전이 셋이면 객체 셋의 값이다(S3 문서 "Working with delete markers" · "S3 Versioning"). 끝내지 않은 멀티파트 업로드의 조각도 같은 식으로 남는다([network/42](../../network/42-large-file-upload-patterns/2-summary.md)).
- **대처**: 수명 주기 규칙에 현재가 아닌 버전(noncurrent version)의 만료를 넣는다. S3 문서는 버전 관리를 켜기 전의 만료 규칙과 같은 "영구 삭제"를 유지하려면 이 설정을 더해야 한다고 적는다. 삭제 표시 자체도 버전이라서 따로 지울 수 있다.

## 핵심 문장

- 객체 저장소는 "키 하나를 객체 하나로 통째로 바꾼다"만 약속한다. 키 하나는 원자적이고 쓰고 바로 읽히지만, 동시 쓰기에는 잠금이 없고 키 여럿을 묶는 갱신도 없다.
- 잠금 대신 조건부 쓰기가 있다. "읽은 그대로일 때만" · "없을 때만" 쓰게 해서 원자성이 필요한 곳을 키 하나로 모은다.
- 저장소 안쪽은 작고 자주 바뀌는 메타데이터와 크고 바뀌지 않는 데이터로 갈린다. 앞쪽은 로그와 합의로, 뒤쪽은 복제나 소거 부호로 지킨다. 메타데이터 층이 멈추면 데이터가 멀쩡해도 읽지 못한다.
- 소거 부호 (k, m)은 (k + m)/k배의 공간으로 어느 m조각의 손실이든 견딘다. 리드-솔로몬은 "어느 m행을 지워도 역행렬이 있는 행렬"을 갈루아 체 위에서 쓴다.
- 아낀 공간의 값은 복구다. 조각 하나를 고치려고 k조각을 읽고, 느린 노드와 네트워크에 묶인다. LRC는 견디는 손실을 조금 내주고 읽는 양을 줄인다.
- 부호는 바뀌지 않는 데이터에 건다. 쓰는 동안은 복제로, 봉인한 뒤에 부호로 바꾸며, 조각 수는 장애 도메인 수를 넘지 않게 한다.

## 관련 주제·근거

- 선행
  - [06-replication-strategies](../06-replication-strategies/2-summary.md) — 통째로 두는 복제
  - [09-quorums](../09-quorums/2-summary.md) — 사본 가운데 몇을 기다리나
  - [27-chain-replication-and-striping](../27-chain-replication-and-striping/2-summary.md) — 설정 서버와 데이터 복제의 분리, 스트라이핑
- 후속·연결
  - [os/32-raid](../../os/32-raid/2-summary.md) — XOR 패리티 · RAID 6 · 작은 쓰기 · write hole · [os/33-data-integrity-checksums](../../os/33-data-integrity-checksums/2-summary.md)
  - [math/14-information-theory-basics](../../math/14-information-theory-basics/2-summary.md) — 오류 검출과 정정 부호 · [math/11-modular-arithmetic](../../math/11-modular-arithmetic/2-summary.md) · [math/13-linear-algebra-essentials](../../math/13-linear-algebra-essentials/2-summary.md) · [algorithm/28-number-theory](../../algorithm/28-number-theory/2-summary.md)
  - [data-engineering/14-lakehouse-table-formats](../../data-engineering/14-lakehouse-table-formats/2-summary.md) — 객체 저장소 위의 원자적 커밋
  - [network/42-large-file-upload-patterns](../../network/42-large-file-upload-patterns/2-summary.md) — 멀티파트 업로드 · presigned URL · [database/20-backup-and-pitr](../../database/20-backup-and-pitr/2-summary.md)
  - [07-consistency-models](../07-consistency-models/2-summary.md) · [11-consensus-raft](../11-consensus-raft/2-summary.md) · [12-coordination-and-fencing](../12-coordination-and-fencing/2-summary.md) · [36-distributed-incidents](../36-distributed-incidents/2-summary.md)
  - [reliability/53-reliability-incidents](../../reliability/53-reliability-incidents/2-summary.md) — S3 2017-02-28 사건의 전말 · [systems/straggler](../../systems/straggler/2-summary.md)
- 논문·원저자의 글
  - Ghemawat, Gobioff, Leung, "The Google File System", SOSP 2003 — 2.4절(마스터 하나, 데이터는 마스터를 거치지 않는다), 2.5절(청크 64 MB), 2.6절(메타데이터 세 가지 · 청크당 64바이트 미만 · 위치는 남기지 않는다), 5.1.2절(패리티 · 소거 부호 검토) <https://static.googleusercontent.com/media/research.google.com/en//archive/gfs-sosp2003.pdf>
  - Huang 외, "Erasure Coding in Windows Azure Storage", USENIX ATC 2012 — 1절(3벌에서 부호로 · 1.33배 · 복구가 느린 노드에 묶임), 2절(LRC의 정의 · (6,2,2) · 86% · 계수 고르기 · 세는 법), 3절(신뢰도 표 · LRC(12,2,2)와 RS(12,4)), 4절(스트림 관리자와 익스텐트 노드 · 봉인 뒤 부호화) <https://www.usenix.org/system/files/conference/atc12/atc12-final181_0.pdf>
  - Plank, Ding, "Note: Correction to the 1997 Tutorial on Reed-Solomon Coding", UT-CS-03-504, 2003 — 행렬이 가져야 하는 성질 셋, 1997년 행렬의 정정 <https://web.eecs.utk.edu/~jplank/plank/papers/CS-03-504.pdf>
  - Anvin, "The mathematics of RAID-6"(2004, 2011 고침) — GF(2⁸)의 덧셈과 곱셈, 기약 다항식 <https://www.kernel.org/pub/linux/kernel/people/hpa/raid6.pdf>
  - Backblaze, "Erasure Coding: Backblaze Open Sources Reed-Solomon Code"(2015-06-16) — 17+3, 행렬 곱과 역행렬, 256조각 상한, 초당 149 MB <https://www.backblaze.com/blog/reed-solomon/> · "Backblaze Vaults"(2019-06-18) — 팟 20대에 조각 하나씩 <https://www.backblaze.com/blog/vault-cloud-storage-architecture/> · 소스 `ReedSolomon.java`의 `buildMatrix`, `Galois.java` <https://github.com/Backblaze/JavaReedSolomon>
- 제품 문서(2026-12-31에 받아 확인)
  - Amazon S3 User Guide — "What is Amazon S3?"의 Objects · Keys · "Amazon S3 data consistency model" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html> · "How to prevent object overwrites with conditional writes" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html> · "Naming Amazon S3 objects" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html> · "Best practices design patterns: optimizing Amazon S3 performance" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html> · "Data protection in Amazon S3" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/DataDurability.html> · "S3 Versioning" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html> · "Working with delete markers" <https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html>
  - AWS, "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region"(2017) <https://aws.amazon.com/message/41926/>
  - Apache Hadoop 3.5.0 "HDFS Erasure Coding"(오버헤드 200% 대 50% · 내장 정책 · 기본 RS(6,3) · 랙 수의 식 · ISA-L · `hdfs ec` 명령 · Limitations) <https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSErasureCoding.html> · "HDFS Architecture" <https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html>
  - Ceph 문서 "Setting Up Erasure-Coded Pools"(main 가지의 `doc/rados/operations/erasure-code.rst` — 기본 프로파일 · 오버헤드 · k와 m을 고르는 표 · 부분 쓰기 · 메타데이터 풀) <https://github.com/ceph/ceph/blob/main/doc/rados/operations/erasure-code.rst>
- 실험 목록
  - `ObjectStoreEc.java`(Java 21.0.5 Temurin, 한 파일, Linux 7.0, 세 번 돌림): [A] RS(4,2) · RS(6,3) · RS(10,4) · RS(17,3)에서 조각 1 · 2 · m · m+1개를 지운 모든 조합의 복구(두 가지 행렬), [B] 방식별 저장 배수와 복구 때 읽는 조각 수(계산), [B-2] LRC(6,2,2)의 손실 조합별 복구 가능 수와 조각별 최소 읽기 수, [C] 순수 Java 구현의 부호화 · 복구 속도, [D] 인메모리 객체 저장소 모형에서 조건 없는 PUT과 조건부 쓰기의 갱신 유실
  - [A] · [B] · [B-2]는 세 번의 출력이 글자까지 같았다. [C] · [D]는 돌릴 때마다 달라 본문에 범위를 적었다. 돌리지 않은 것: 실제 S3 · HDFS · Ceph와 적용 3 · 4절의 명령(문서에서 옮겼다)
