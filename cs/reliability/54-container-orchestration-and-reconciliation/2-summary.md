# reliability/54-container-orchestration-and-reconciliation — 컨테이너 오케스트레이션과 조정 루프: 원하는 상태를 선언하고 컨트롤러가 맞춘다 — 정리 (힌트)

## 해결하는 문제

[os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md)는 컨테이너 하나가 커널에서 무엇인지를, [21-scaling-principles](../21-scaling-principles/2-summary.md)는 서버를 여러 대로 늘릴 때의 원리를 다룬다. 그런데 이 영역의 뒤쪽 글들은 그 여러 대를 굴리는 장치를 이미 아는 것으로 놓고 쓴다. [23-deployment-strategies](../23-deployment-strategies/2-summary.md)는 Deployment의 롤링을, [41-autoscaling](../41-autoscaling/2-summary.md)은 HPA를, [14-graceful-shutdown](../14-graceful-shutdown/2-summary.md)은 파드의 종료 순서를 말한다.\
이 노트는 그 사이의 빈자리를 채운다. 컨테이너 수백 개를 서버 수십 대에 올려 두고 "몇 개가 돌아야 한다"를 누가, 어떤 방식으로 지키는가. 답은 조정 루프 하나다. 여기서 세운 모델 위에 23의 롤링 교체와 41의 자동 확장이 놓이고, 파드·probe·자원 요청 같은 워크로드의 세부는 이 노트의 뒤 편(오케스트레이션의 워크로드·probe·자원 편)이 맡는다.

```text
 명령형 (절차를 적는다)                          선언형 (결과를 적는다)
 "서버 3번에 컨테이너를 하나 더 띄워라"           "이 컨테이너가 5개 돌고 있어야 한다"
 실행하는 순간에만 맞다                           누군가 계속 지켜보며 맞춘다
 서버 3번이 죽으면 → 사람이 다시 명령            하나가 죽으면 → 5와 4의 차이를 보고 하나를 만든다
```

- *오케스트레이션(container orchestration)*: 컨테이너를 여러 서버에 배치하고, 죽으면 다시 띄우고, 수를 맞추고, 교체하는 일을 사람 대신 맡는 것. 이 노트는 Kubernetes를 예로 든다.
  - 흔한 오해: 오케스트레이터가 "A 다음에 B"라는 절차를 실행한다고 생각하기 쉽다. Kubernetes 문서는 자신을 "단순한 오케스트레이션 시스템이 아니다"라고 적는다. 정해진 작업 흐름을 실행하는 대신, 독립된 제어 프로세스들이 지금 상태를 원하는 상태 쪽으로 계속 민다(Kubernetes 문서 "Overview").
- *원하는 상태(desired state)*: 사용자가 적어 둔 결과. "이 이미지로 5개".
- *실제 상태(current state)*: 지금 관측되는 상태. "4개가 돌고 있다".
- *조정 루프(reconciliation loop)*: 원하는 상태와 실제 상태를 견줘 차이를 메우는 일을 끝없이 되풀이하는 루프. 이 일을 하는 프로세스를 *컨트롤러*라 부른다. [distributed/12-coordination-and-fencing](../../distributed/12-coordination-and-fencing/2-summary.md)의 "조정 서비스"는 coordination이라 다른 말이다.

쉬운 예: 방의 온도 조절기다(Kubernetes 문서 "Controllers"가 드는 예). 사람은 "22도"만 정한다. 조절기는 지금 온도를 재고, 22도보다 낮으면 난방을 켜고 높으면 끈다. 창문이 열렸는지, 왜 식었는지는 묻지 않는다.\
똑같은 구조다.\
실무 예: "결제 API 5개"라고 적어 두면, 서버 한 대가 죽어 3개가 됐을 때 컨트롤러가 5와 3의 차이를 보고 다른 서버에 2개를 만든다. 새벽에 사람을 깨우지 않는다.

## 동작·원리

### 1. 명령형과 선언형 — 객체에 적는 두 가지, spec과 status

Kubernetes에서 운영자가 다루는 것은 서버가 아니라 **객체**다. 문서는 객체를 "의도의 기록(record of intent)"이라 부른다. 객체를 만들면 시스템은 그 객체가 있도록 계속 일한다(Kubernetes 문서 "Objects In Kubernetes").

```text
 Deployment "pay-api"
 ├─ metadata   이름, 레이블, resourceVersion, generation
 ├─ spec       원하는 상태 — 사람이나 자동화가 쓴다        replicas: 5
 └─ status     실제 상태  — 시스템이 쓴다                 readyReplicas: 4
```

- *spec*: 그 객체의 원하는 상태. 만들 때 적는다.
- *status*: 그 객체의 실제 상태. 시스템과 그 구성 요소가 채우고 고친다.
- 문서의 예: Deployment의 spec에 복제본 3개를 적으면 시스템이 3개를 띄우고 status를 맞춘다. 그 가운데 하나가 실패하면(status의 변화) 시스템이 spec과 status의 차이에 반응해 대체 인스턴스를 띄운다.
- 두 칸은 쓰는 주체가 다르다. API 규약은 사용자에게 spec 쓰기와 status 읽기를, 컨트롤러에게 spec 읽기와 status 쓰기를 주도록 권한을 나눌 수 있게 하라고 적는다. PUT·POST는 status 값을 무시하고, status는 `/status` 하위 자원으로만 고친다(Kubernetes API Conventions "Spec and Status").
- 객체를 다루는 방법은 셋이다(Kubernetes 문서 "Kubernetes Object Management").

| 방법 | 무엇을 주나 | 문서의 평 |
|---|---|---|
| 명령형 명령(`kubectl scale` 등) | 할 동작 | 시작할 때나 한 번 하는 작업에 권장. 이전 설정의 이력이 남지 않는다 |
| 명령형 객체 설정(`create -f`·`replace -f`) | 파일 + 할 동작 | 파일 하나를 통째로 바꾼다 |
| 선언형 객체 설정(`apply -f`) | 파일만 | 만들기·고치기·지우기를 객체마다 `kubectl`이 알아서 찾아낸다 |

### 2. 조정 루프 — 관찰하고, 견주고, 차이를 메운다

컨트롤러를 쓰는 법을 적은 Kubernetes 개발 문서는 가장 단순한 구현을 세 줄로 적는다. watch 같은 장치는 "이 논리의 최적화일 뿐"이라고 덧붙인다(kubernetes/community "Writing Controllers").

```text
 for {
   desired := getDesiredState()      ① 원하는 상태를 읽는다
   current := getCurrentState()      ② 실제 상태를 읽는다
   makeChanges(desired, current)     ③ 차이만큼 바꾼다
 }
```

- 루프는 끝나지 않는다. 문서는 제어 루프를 "시스템의 상태를 조절하는, 끝나지 않는 루프"로 푼다. 클러스터는 계속 바뀌므로 안정된 상태에 영영 닿지 않을 수도 있고, 컨트롤러가 돌며 쓸모 있는 변경을 할 수 있는 한 그것은 문제가 아니라고 적는다(Kubernetes 문서 "Controllers").
- 컨트롤러는 "왜 달라졌나"를 묻지 않는다. 노드가 죽어 파드를 잃었든, 사람이 파드를 지웠든 같은 한 줄로 처리한다: 5개여야 하는데 4개다.
  - 파드 안의 컨테이너만 죽은 것은 다른 일이다. 파드는 그대로 있고, 그 노드의 kubelet이 `restartPolicy`(기본 `Always`)에 따라 컨테이너를 다시 시작한다(Kubernetes 문서 "Pod Lifecycle"). 파드 수는 줄지 않는다.
- 컨트롤러 하나는 한 가지만 본다. 문서는 서로 얽힌 큰 제어 루프 하나보다 단순한 컨트롤러 여럿이 쓸모 있고, 컨트롤러는 실패할 수 있으므로 그것을 견디게 설계한다고 적는다.
- 이 구조는 Kubernetes가 처음 만든 것이 아니다. Google의 세 시스템을 돌아본 글은 조정 컨트롤러 루프가 Borg·Omega·Kubernetes에 공통이라고 적고, 까닭을 이렇게 든다. 동작이 상태 다이어그램이 아니라 **관찰**에 바탕을 두므로, 컨트롤러가 실패하거나 다시 떠도 멈췄던 자리에서 그냥 이어 간다(Burns 외, "Borg, Omega, and Kubernetes", ACM Queue 2016).

### 3. 레벨 방식과 엣지 방식 — 변화가 아니라 지금 값에 반응한다

조정 루프가 장애에 강한 까닭은 반응하는 대상에 있다.

```text
 엣지 방식(edge-driven)                    레벨 방식(level-driven)
 "하나 죽었다" 이벤트 → 하나 만든다          이벤트 = "다시 보라"는 신호
 이벤트를 하나 놓치면 영영 하나가 모자란다    지금 몇 개인지 세어 차이를 메운다
 내가 본 변화의 합이 맞아야 한다              놓친 이벤트는 다음에 볼 때 함께 메워진다
```

- *엣지 방식*: 값이 바뀌는 순간(변화)에 반응하는 방식.
- *레벨 방식*: 지금의 값(수준)에 반응하는 방식. 같은 구분이 `epoll`의 엣지 트리거·레벨 트리거에도 있다([os/26-io-multiplexing-epoll](../../os/26-io-multiplexing-epoll/2-summary.md)).
- API 규약의 문장: 값이 PUT 한 번으로 2에서 5로, 다음 PUT으로 3으로 바뀌면 시스템은 5를 거쳐 갈 의무가 없다. 시스템의 동작은 "level-based rather than edge-based"이고, 이것이 중간 변화를 놓쳐도 견디는 동작을 가능하게 한다.
- 개발 문서의 지침도 같다. "Level driven, not edge driven." 컨트롤러는 늘 떠 있지는 않은 셸 스크립트처럼 얼마 동안 꺼져 있다 다시 돌 수 있다. 어떤 표시가 `true`인 것을 봤다면 `false`에서 `true`로 바뀌는 것을 봤다고 기대할 수 없고, 지금 `true`라는 것만 안다.
- 그래서 spec의 필드 이름도 동작이 아니라 상태다. 규약은 필드가 "원하는 상태를 얻으려는 동작이 아니라 원하는 상태"를 나타내야 한다고 적는다. `replicas: 5`이지 `addReplicas: 2`가 아니다.
- 조정 함수는 몇 번 불려도 결과가 같아야 한다. 같은 키로 두 번 불리는 일이 정상 동작이기 때문이다(멱등의 정의는 [13-idempotency](../13-idempotency/2-summary.md)).

### 4. 실험: 이벤트를 놓친 컨트롤러 — 엣지 방식과 레벨 방식

3절의 차이를 세어 보는 모형을 Python으로 돌렸다. 실제 Kubernetes를 돌린 것이 아니다. 시간은 가상 시간(1틱 = 1초)이다.

- 원하는 복제본 수: 0초에 5, 200초에 8, 400초에 3. 복제본 하나는 1초마다 0.4%의 확률로 죽는다.
- 컨트롤러는 250초부터 300초까지 죽어 있고(그동안의 이벤트를 받지 못한다), 그 밖의 시간에도 이벤트의 10%가 전달되지 않는다.
- 컨트롤러 셋: 엣지(이벤트가 말하는 변화만큼만 만들고 지운다) / 레벨(이벤트가 오면 지금 수를 세어 차이를 메운다) / 레벨 + 30초마다 이벤트 없이도 다시 센다.

```python
# 컨트롤러가 살아 있는 틱에만 돈다
if kind == "edge":               # 이벤트가 말하는 변화만큼만 움직인다
    for name, old, new in delivered:
        delta = 1 if name == "died" else new - old
        actual += delta
else:                            # 이벤트는 "다시 보라"는 신호일 뿐 — 지금 상태를 읽어 차이를 메운다
    if delivered or (resync and t % resync == 0):
        delta = desired_at(t) - actual
        actual += delta
```

(실험, Python 3.12.3 · Linux 7.0, 2026-12-23 — 난수 씨앗 고정, 두 번 돌려 출력이 같았다)

```text
환경: 600초, 원하는 수 [(0, 5), (200, 8), (400, 3)], 컨트롤러 정지 250~300초, 이벤트 유실 10%, 복제본 죽음 초당 0.004
시각(초)            |  100  199  249  300  301  330  399  401  500  599 | 불일치한 초 | 만들기·지우기
원하는 수           |    5    5    8    8    8    8    8    3    3    3 |
엣지(이벤트의 변화만큼)  |    5    5    8    6    6    6    6    1    1    1 |      347 |     29
레벨 · 주기 재확인 없음 |    5    5    8    6    6    8    8    3    3    3 |       66 |     30
레벨 · 30초마다 재확인 |    5    5    8    8    8    8    8    3    3    3 |       47 |     32
```

- 엣지 컨트롤러는 정지 중에 죽은 2개를 영영 메우지 못했다. 300초에 다시 떴지만 "죽었다" 이벤트는 이미 지나갔다. 400초에 원하는 수가 8에서 3으로 바뀌자 변화량 −5만 적용해 1개가 됐다. 한 번 틀어진 수가 그 뒤의 모든 계산에 실린다. 600초 가운데 347초가 원하는 수와 달랐다.
- 레벨 컨트롤러는 다시 뜬 뒤 첫 이벤트가 온 319초에 지금 수(6)를 세어 8로 메웠다. 400초의 변경도 3으로 맞았다. 놓친 이벤트가 몇 개였는지는 알 필요가 없었다.
- 주기 재확인은 "다음 이벤트가 올 때까지"의 틈을 줄인다. 300초에 다시 뜨자마자 재확인이 돌아 8이 됐다(30초 주기가 정지의 끝과 맞아떨어졌다 — 어긋나면 길어야 30초 안이다). 불일치한 시간이 66초에서 47초로 줄었고, 남은 47초는 전부 컨트롤러가 죽어 있던 구간이다(정지 중 첫 복제본이 죽은 253초부터 299초까지). 컨트롤러가 죽어 있는 동안에는 어느 방식도 고치지 못한다(9절).
- 만들기·지우기 호출 수는 셋이 비슷하다(29·30·32). 레벨 방식이 강한 것은 일을 더 해서가 아니라, 일의 양을 지금 상태에서 다시 계산하기 때문이다.

### 5. 컨트롤 플레인 — API 서버를 가운데 둔 구성

```text
                  ┌──────────── 컨트롤 플레인 ────────────┐
 kubectl ──────▶  │  kube-apiserver ◀────▶ etcd          │
 (사람·자동화)     │     ▲        ▲                        │
                  │     │        │                        │
                  │  kube-controller-manager  kube-scheduler │
                  └─────┼──────────────────────────────────┘
                        │ (모든 대화는 API 서버를 거친다)
          ┌─────────────┴─────────────┐
       노드 1: kubelet → 컨테이너 런타임   노드 2: kubelet → 컨테이너 런타임
```

| 구성 요소 | 하는 일 (Kubernetes 문서 "Cluster Architecture"·용어집) |
|---|---|
| kube-apiserver | Kubernetes API를 내보이는 컨트롤 플레인의 앞단. 수평으로 늘리게 설계됐다 |
| etcd | 클러스터의 모든 데이터를 두는, 일관되고 가용성 높은 키-값 저장소 |
| kube-controller-manager | 컨트롤러 프로세스들을 돌린다. 논리로는 컨트롤러마다 따로인 프로세스지만 한 바이너리, 한 프로세스로 묶었다 |
| kube-scheduler | 노드가 정해지지 않은 새 파드를 지켜보다 돌릴 노드를 고른다 |
| kubelet | 노드마다 도는 에이전트. 받은 PodSpec대로 컨테이너가 돌고 건강한지 확인한다 |

- *파드(Pod)*: 가장 작고 단순한 Kubernetes 객체. 클러스터에서 도는 컨테이너의 묶음 하나를 나타낸다(용어집 — 세부는 뒤 편).
- 구성 요소끼리 직접 부르지 않는다. 문서는 API 구조를 "hub-and-spoke"라 부른다. 노드에서 나오는 API 사용은 전부 API 서버에서 끝나고, 다른 컨트롤 플레인 구성 요소는 원격 서비스를 내보이도록 설계되지 않았다(Kubernetes 문서 "Communication between Nodes and the Control Plane").
- 저장소를 직접 읽지도 않는다. Burns 외의 글은 세 시스템의 차이를 이렇게 적는다. Borg는 모든 API 연산의 뜻을 아는 한 덩어리 master였고, Omega는 저장소만 가운데 두고 논리를 전부 클라이언트로 밀었다. Kubernetes는 가운데 길을 골라 **저장소 접근을 전부 API 서버로 지나게** 했다. 구성 요소는 서로 떨어져 따로 바뀔 수 있고, 검증·기본값·버전 처리는 한곳에서 강제된다.
- etcd가 여러 대에서 같은 값을 갖게 하는 방법(Raft)은 [distributed/11-consensus-raft](../../distributed/11-consensus-raft/2-summary.md).

### 6. watch와 resourceVersion — 변화를 듣는 법과 겹쳐 쓰기를 막는 법

2절의 루프를 글자 그대로 돌리면 컨트롤러마다 전체 목록을 계속 다시 읽어야 한다. watch가 이 비용을 줄인다(Kubernetes 문서 "Kubernetes API Concepts").

```text
 ① GET /api/v1/namespaces/test/pods                         목록 + resourceVersion "10245"
 ② GET /api/v1/namespaces/test/pods?watch=1&resourceVersion=10245
      ◀── {"type":"ADDED",    "object":{... "resourceVersion":"10596"}}
      ◀── {"type":"MODIFIED", "object":{... "resourceVersion":"11020"}}
 ③ 끊기면 마지막으로 받은 resourceVersion부터 다시 watch
 ④ 그 판이 너무 오래됐으면 410 Gone → 캐시를 비우고 ①부터
```

- *resourceVersion*: 객체가 저장 계층에 저장된 판을 나타내는 값. 객체마다 있다.
- 목록을 읽고 그 판부터 watch하면 그 뒤의 변화를 빠짐없이 받는다. 문서는 이 방식으로 이벤트를 놓치지 않고 지금 상태를 가져온 뒤 변화를 구독할 수 있다고 적는다.
- 서버는 변화의 이력을 한정된 시간만 둔다. etcd 3을 쓰는 클러스터는 기본으로 최근 5분의 변화를 보존한다. 요청한 판이 없으면 `410 Gone`이 오고, 클라이언트는 캐시를 비우고 목록부터 다시 읽는다. 4절의 "다시 뜬 컨트롤러"가 실제로 하는 일이 이것이다.
- 클라이언트 라이브러리는 이 목록-뒤-watch를 도구로 준다. Go에서는 `Reflector`이고, 컨트롤러는 그 위의 공유 캐시(`SharedInformer`)를 쓴다. 개발 문서는 공유 캐시가 API 서버로의 연결과 직렬화·캐시 비용을 줄인다고 적는다.
- 쓰기에도 같은 값을 쓴다. PUT으로 덮어쓸 때 클라이언트는 읽었던 `resourceVersion`을 실어 보낸다. 그사이 객체가 바뀌었으면 API 서버가 `409 Conflict`로 거절한다. 문서는 이것으로 "잃어버린 갱신(lost update)"을 찾아낸다고 적는다. 거절당한 쪽은 다시 읽어 다시 시도한다. 낙관적 동시성 제어 일반은 [database/17-occ-and-timestamp-ordering](../../database/17-occ-and-timestamp-ordering/2-summary.md).
- 캐시는 늦을 수 있다. 개발 문서는 ReplicaSet의 파드 수 같은 것을 오래된 정보로 계산하면 thrashing이 된다고 적는다. ReplicaSet 컨트롤러는 "만들기 N개가 보이기를 기다린다"를 따로 적어 두고(expectations), 그것이 채워지거나 만료될 때까지 파드를 더 만들거나 지우지 않는다(status는 그동안에도 고친다). 만료 시간은 5분이다(kubernetes v1.38.0 `pkg/controller/controller_utils.go`의 `ExpectationsTimeout`, `pkg/controller/replicaset/replica_set.go`의 `syncReplicaSet`).

### 7. 컨트롤러의 사슬 — Deployment에서 컨테이너까지

`replicas: 3`짜리 Deployment 하나를 만들면 구성 요소 넷이 차례로 움직인다. 누구도 다음 구성 요소를 부르지 않는다. 각자 자기가 보는 객체가 바뀐 것을 watch로 알고 자기 일을 한다.

```text
 사람: Deployment 생성 (spec.replicas: 3)
   ▼ Deployment 컨트롤러   ReplicaSet이 없다 → ReplicaSet을 만든다
   ▼ ReplicaSet 컨트롤러   셀렉터에 맞는 파드 0개, 원하는 수 3 → Pod 객체 3개를 만든다
   ▼ 스케줄러              노드가 빈 파드 3개 → 노드를 골라 묶는다(binding)
   ▼ kubelet (각 노드)     내 노드에 묶인 파드 → 컨테이너 런타임으로 컨테이너를 띄운다
   ▲ kubelet이 파드의 status를 쓴다 → ReplicaSet·Deployment의 status가 차례로 갱신된다
```

- Deployment에 원하는 상태를 적으면 Deployment 컨트롤러가 실제 상태를 통제된 속도로 원하는 상태로 바꾼다. Deployment가 ReplicaSet을 만들고 ReplicaSet이 파드를 만든다(Kubernetes 문서 "Deployments"). 이미지를 바꾸면 새 ReplicaSet을 만들어 늘리고 옛것을 줄인다 — 그 속도와 판정은 [23](../23-deployment-strategies/2-summary.md) 2절.
- 컨트롤러는 컨테이너를 직접 돌리지 않는다. 문서의 예에서 Job 컨트롤러는 파드나 컨테이너를 스스로 돌리지 않고 API 서버에 파드를 만들거나 지우라고 말한다. 일단 스케줄되면 Pod 객체가 그 노드 kubelet의 원하는 상태가 된다("Controllers").
- 스케줄러도 같은 꼴의 루프다. 아직 노드가 없는 파드를 지켜보다, 조건에 맞는 노드를 거르고(filtering) 점수를 매겨(scoring) 가장 높은 노드에 묶는다. 맞는 노드가 없으면 그 파드는 놓을 수 있게 될 때까지 스케줄되지 않은 채 남는다(Kubernetes 문서 "Kubernetes Scheduler").
- Burns 외의 글은 이 설계를 **코레오그래피**라 부른다. 따로 움직이는 자율적인 것들의 효과를 합쳐 원하는 동작을 얻는다. 가운데서 지휘하는 오케스트레이션은 처음에는 만들기 쉽지만, 예상하지 못한 오류나 상태 변화 앞에서 시간이 갈수록 깨지기 쉽고 굳는다고 적는다. 두 방식의 맞바꿈 일반은 [distributed/23-orchestration-vs-choreography](../../distributed/23-orchestration-vs-choreography/2-summary.md).
- 자동 확장기가 이 사슬에 끼는 방식이 그 이점을 보인다. 같은 글의 예에서 자동 확장기는 원하는 파드 수만 고치고, 파드를 어떻게 만들고 지우는지는 신경 쓰지 않는다. 수를 맞추는 일은 복제 컨트롤러의 몫이다([41](../41-autoscaling/2-summary.md)의 HPA가 쓰는 자리다).

### 8. 소유와 삭제 — 레이블, ownerReferences, finalizer

컨트롤러가 "내가 맡은 것"을 알아보는 장치가 둘이고, 지울 때 쓰는 장치가 하나 더 있다.

| 장치 | 어디에 적나 | 무엇에 쓰나 |
|---|---|---|
| 레이블과 셀렉터 | `metadata.labels` · `spec.selector` | 묶음을 고른다. ReplicaSet이 셀 파드, Service가 트래픽을 보낼 파드 |
| 소유자 참조 | 딸린 객체의 `metadata.ownerReferences` | 어느 객체에 딸렸나. 소유자가 지워지면 딸린 객체도 지운다 |
| finalizer | `metadata.finalizers` | 지우기 전에 할 정리가 끝날 때까지 삭제를 미룬다 |

- *Service*: 레이블 셀렉터로 고른 파드 묶음으로 트래픽을 보내는 객체(세부는 뒤 편).
- 레이블은 키-값 쌍이고, 객체의 묶음은 셀렉터라는 질의로 정해진다. 묶음은 겹칠 수 있다. Burns 외의 글이 드는 쓰임: 이상한 파드에서 레이블을 떼면 Service가 그 파드로 트래픽을 보내지 않게 되고, 파드는 떠 있어 그 자리에서 디버깅할 수 있다. 그사이 복제 컨트롤러는 대체 파드를 만든다.
- ReplicaSet은 `ownerReferences`로 자기 파드와 이어진다. 소유자 참조가 없는 파드가 셀렉터에 맞으면 ReplicaSet이 그 파드를 바로 거둔다(Kubernetes 문서 "ReplicaSet"). 그래서 같은 레이블의 파드를 손으로 만들면 ReplicaSet이 수가 넘쳤다고 보고 지울 수 있다.
- 소유자를 지우면 딸린 객체도 지워진다(cascading deletion). 기본은 background 방식이다. API 서버가 소유자를 바로 지우고 가비지 컬렉터 컨트롤러가 뒤에서 딸린 객체를 치운다(Kubernetes 문서 "Garbage Collection"). 소유자 참조는 네임스페이스를 넘지 못한다.
- finalizer가 있는 객체를 지우라고 하면 API 서버는 지우지 않는다. `metadata.deletionTimestamp`를 적고 202를 돌려준다. 그 finalizer를 맡은 컨트롤러가 정리를 끝내고 키를 뺀다. 목록이 비면 그때 객체가 지워진다(Kubernetes 문서 "Finalizers"). 삭제도 "지워져야 한다"는 원하는 상태를 적고 컨트롤러가 맞추는 조정이다.

### 9. 컨트롤러 자신의 장애 — 리더 선출, 그리고 컨트롤 플레인이 멈췄을 때

컨트롤러가 둘 동시에 돌면 같은 파드를 두 번 만들 수 있다. 그래서 여러 벌을 띄우되 하나만 일한다.

- kube-controller-manager와 kube-scheduler는 고가용 구성에서 Lease 객체로 리더를 뽑는다. 한 인스턴스만 일하고 나머지는 대기한다(Kubernetes 문서 "Leases"). kube-controller-manager의 기본값은 `--leader-elect=true`, lease 기간 15초, 갱신 기한 10초, 재시도 주기 2초다(Kubernetes 문서 `kube-controller-manager` 참조).
- 이 선출도 완전하지 않다. 개발 문서는 리더 선출을 써도 여러 벌이 동시에 활성일 수 있다고("매우 드물지만") 적는다. 리스가 시계에 기대는 까닭과 fencing은 [distributed/10-leader-election](../../distributed/10-leader-election/2-summary.md) · [distributed/12-coordination-and-fencing](../../distributed/12-coordination-and-fencing/2-summary.md). 여기서도 방어가 되는 것은 앞의 두 장치다. 옛 판을 읽고 덮어쓰는 쓰기는 `resourceVersion` 검사가 거절하고, 새로 만들기는 이 검사에 걸리지 않지만 수가 넘치면 다음 조정이 지금 수를 세어 다시 맞춘다.
- 컨트롤 플레인이 멈춰도 돌던 것은 돈다. 문서는 API 서버가 내려갔을 때의 결과를 둘로 적는다. 새 파드·서비스를 멈추거나 고치거나 띄울 수 없다. 기존 파드와 서비스는 Kubernetes API에 기대지 않는 한 평소대로 계속 일한다(Kubernetes 문서 "Troubleshooting Clusters").
- 그 대신 그동안 조정이 멈춘다. 4절의 정지 구간이 이것이다. 사라진 파드는 메워지지 않고 수는 맞춰지지 않는다(살아 있는 노드에서 컨테이너만 죽었다면 그 노드의 kubelet이 다시 시작한다 — 2절). "서비스가 떠 있다"와 "스스로 고쳐진다"는 다른 성질이고, 컨트롤 플레인 장애는 둘째만 가져간다.

## 쓰이는 자료구조·알고리즘

- **키만 담는 작업 큐(집합 + FIFO)** — client-go의 workqueue는 처리할 키의 집합(`dirty`)과 처리 중인 키의 집합(`processing`)을 큐와 함께 둔다. 같은 키가 처리 전에 여러 번 들어오면 한 번만 처리하고, 한 키를 두 작업자가 동시에 처리하지 않는다(v1.38.0 `util/workqueue/doc.go`·`queue.go`). 큐는 [data-structure/04-queue-deque](../../data-structure/04-queue-deque/2-summary.md), 집합은 [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **낙관적 동시성 제어(판 번호 비교)** — `resourceVersion`을 실어 쓰고 다르면 409. [database/17-occ-and-timestamp-ordering](../../database/17-occ-and-timestamp-ordering/2-summary.md).
- **지수 백오프 + 토큰 버킷** — 실패한 키는 기다렸다 다시 넣는다. 기본 제한기는 키마다 5밀리초에서 1000초까지의 지수 백오프와, 전체에 초당 10개·버킷 100의 토큰 버킷 가운데 더 긴 쪽을 쓴다(`default_rate_limiters.go`). [06-retry-backoff-jitter](../06-retry-backoff-jitter/2-summary.md) · [11-rate-limiter](../11-rate-limiter/2-summary.md).
- **리스(임대)로 하는 리더 선출** — [distributed/10-leader-election](../../distributed/10-leader-election/2-summary.md) 4절.
- **제어 루프(되먹임)** — 측정 → 비교 → 조정. 지연이 긴 루프의 진동은 [33-hysteresis-and-flapping](../33-hysteresis-and-flapping/2-summary.md) · [41](../41-autoscaling/2-summary.md) 1절.

## 적용 — 풀어나가는 법

### 1. 순서

1. **원하는 상태를 파일로 적고 버전 관리에 둔다.** 명령형 명령은 이력을 남기지 않는다(동작·원리 1절). 무엇이 돌아야 하는지가 사람의 기억이 아니라 파일에 있어야 한다.
2. **반영 전에 차이를 본다.** `kubectl diff -f`는 적용하면 달라질 것을 미리 보인다(Kubernetes 문서 "Declarative Management of Kubernetes Objects Using Configuration Files").
3. **필드마다 주인을 하나로 정한다.** 자동 확장기가 쓰는 `replicas`를 선언 파일에도 적으면 둘이 번갈아 쓴다(3절).
4. **"적용됐다"와 "수렴했다"를 따로 확인한다.** `apply`의 성공은 spec이 저장됐다는 뜻뿐이다. status가 따라왔는지를 본다(4절).
5. **조정이 멈춘 것을 알아챌 경보를 둔다.** 컨트롤 플레인이 죽어도 서비스는 돌므로 사용자 지표에는 보이지 않는다. API 서버의 준비 상태와 "원하는 수 ≠ 준비된 수가 N분째"를 따로 본다([43-alerting-and-on-call](../43-alerting-and-on-call/2-summary.md)).

### 2. 코드 — 키만 담는 큐와 멱등한 조정 함수 (Java)

컨트롤러의 뼈대를 Java로 옮겼다. client-go의 workqueue가 문서로 적은 두 성질(같은 키는 합친다 · 처리 중에 또 들어오면 끝난 뒤 다시 처리한다)을 흉내 낸 것이고, 실제 client-go 코드가 아니다.

```java
void add(String key) {
    if (!dirty.add(key)) return;                         // 이미 기다리는 키 — 합쳐진다
    if (!processing.contains(key)) queue.addLast(key);   // 처리 중이면 끝난 뒤에 다시 넣는다
}
void done(String key) {
    processing.remove(key);
    if (dirty.contains(key)) queue.addLast(key);         // 처리하는 동안 또 바뀌었다
}

/** 조정 함수: 키만 받는다. 지금의 원하는 상태와 실제 상태를 읽어 차이를 메운다. 몇 번 불러도 결과가 같다. */
static void reconcile(String key) {
    calls++;
    int want = desired.getOrDefault(key, 0);
    int have = actual.getOrDefault(key, 0);
    if (want == have) return;                                // 할 일이 없다
    actual.put(key, want);
    changes++;
}
```

키 셋(`web`·`api`·`worker`)의 spec을 1000번 바꾸면서, 이벤트 10개가 오는 동안 조정이 한 번만 돌게 했다.

(실험, JDK 21.0.5 temurin, 2026-12-23 — 난수 씨앗 고정)

```text
이벤트 1000개 | 키 3개
키 큐: 조정 호출 102번(이벤트가 오는 동안 100번 + 끝난 뒤 2번) | 실제로 바꾼 것 93번 | 남은 큐 0
이벤트 큐였다면: 이벤트가 끝난 시점에 밀린 칸 900개 — 조정이 같은 빠르기면 따라잡지 못한다
끝 상태: 원하는 {api=7, web=2, worker=4} | 실제 {api=7, web=2, worker=4} | 같음=true
다시 부름: 조정 호출 3번 | 바꾼 것 0번
```

- 큐에 넣는 것은 이벤트가 아니라 키다. 이벤트 1000개가 조정 102번으로 줄었고 끝 상태는 같다. 조정 함수가 이벤트의 내용이 아니라 지금 상태를 읽으므로, 사이의 이벤트 898개는 처리할 까닭이 없다.
- 이벤트마다 한 칸을 쓰는 큐였다면 같은 시점에 900칸이 밀려 있다. 그 칸들은 이미 지나간 값에 대한 일이다.
- 마지막 줄이 멱등이다. 다시 불러도 바뀌는 것이 없다. 주기 재확인(동작·원리 4절)이 맞춰진 키에 쓰기를 내지 않는 것은 이 때문이다.
- 실제 조정은 실패할 수 있다. 개발 문서는 조정 함수가 다시 넣어야 할 때 오류를 돌려주고, 큐가 백오프를 두고 다시 넣게 하라고 적는다. 실패를 삼키고 다시 넣지 않으면 그 키는 다음 변화가 올 때까지 잊힌다.

### 3. 한 필드에 주인은 하나 — 실험

HPA 문서는 HPA를 켜면 Deployment의 선언 파일에서 `spec.replicas`를 빼라고 권한다. 빼지 않으면 그 파일을 적용할 때마다 파드 수가 파일의 값으로 돌아가고, HPA가 켜져 있을 때 thrashing이나 flapping이 될 수 있다고 적는다. 이것을 모형으로 세어 봤다.

- 선언 파일의 `replicas`는 3. 부하는 200초부터 초당 300에서 800으로 오른다(복제본 하나가 초당 100을 받는다 — 예시).
- 자동 확장기는 15초마다 필요한 수로 고친다. 파이프라인은 120초마다 선언 파일을 다시 적용한다. 새 복제본이 준비되는 데 20초가 걸린다.

(실험, Python 3.12.3 · Linux 7.0, 2026-12-23 — 두 번 돌려 출력이 같았다)

```text
선언 파일에 replicas: 3 이 있다 | replicas 를 쓴 횟수 7 | 준비된 복제본이 모자랐던 시간 120초
  210초 자동 확장기 3→8 · 245초 파이프라인 8→3 · 255초 자동 확장기 3→8 · 365초 파이프라인 8→3 · 375초 자동 확장기 3→8 · 485초 파이프라인 8→3 · 495초 자동 확장기 3→8
선언 파일에서 replicas 를 뺐다 | replicas 를 쓴 횟수 1 | 준비된 복제본이 모자랐던 시간 30초
  210초 자동 확장기 3→8
```

- 두 주인 모두 자기 일을 옳게 했다. 파이프라인은 파일대로, 자동 확장기는 부하대로 썼다. 그런데 합치면 2분마다 복제본 5개가 지워졌다 다시 뜨고, 모자란 시간이 30초에서 120초가 됐다.
- 레벨 방식의 뒷면이다. 주인이 둘이면 둘 다 "지금 값이 내가 원하는 값이 아니다"를 보고 끝없이 고친다. 오류는 어디에도 나지 않는다.
- Server-Side Apply는 이것을 오류로 드러낸다. API 서버가 필드마다 관리자(field manager)를 기록하고, 다른 관리자가 가진 필드를 다른 값으로 적용하려 하면 conflict로 거절한다(강제하면 덮어쓰고 소유가 넘어간다). 문서는 `replicas`의 소유를 사용자에서 HPA로 넘기는 절차를 따로 적는다(Kubernetes 문서 "Server-Side Apply").

### 4. 진단 — 선언과 실제가 다를 때 어디를 보나

```bash
# 1) 컨트롤러가 내 spec 을 봤나: generation(원하는 상태의 판)과 status.observedGeneration 을 견준다
kubectl get deployment <이름> -o yaml
# 2) 사슬의 어느 고리에서 멈췄나: Deployment → ReplicaSet → Pod 차례로 status 와 이벤트를 본다
kubectl describe deployment <이름>
kubectl get replicaset,pod -l app=<레이블>
# 3) 이 파드는 누구 것인가 / 이 필드는 누가 쓰나
kubectl get pod <파드> -o yaml                      # metadata.ownerReferences
kubectl get deployment <이름> -o yaml --show-managed-fields
# 4) 지워지지 않는 객체: deletionTimestamp 와 남은 finalizers
kubectl get <종류> <이름> -o yaml
# 5) 컨트롤 플레인이 살아 있나
kubectl get --raw='/readyz?verbose'
# 6) 파일과 클러스터의 차이
kubectl diff -f <파일>
```

- *generation*: 원하는 상태의 판을 나타내는 순번. 시스템이 정하고 단조 증가한다. `observedGeneration`은 그 자원을 맡은 구성 요소가 가장 최근에 본 generation이다. 둘이 다르면 status는 아직 옛 spec에 대한 것이다(API Conventions).
- `--show-managed-fields`는 문서 "Server-Side Apply", `/readyz?verbose`는 "Kubernetes API health endpoints", `kubectl diff`는 선언형 관리 문서의 것이고, 나머지는 `kubectl get`·`describe`의 보통 쓰임이다. 이 명령들은 돌려 보지 않았다(Kubernetes 클러스터를 쓰지 않았다).
- 보는 순서는 사슬의 위에서 아래다(동작·원리 7절). 위 고리의 status가 아래 고리의 무엇이 모자란지를 말해 준다.

## 장애 시나리오와 대처

### 1. 손으로 고친 것이 되돌아간다

- 현상: 문제 있는 파드를 지웠는데 바로 새 파드가 생긴다. 급해서 `kubectl scale`로 늘렸는데 다음 배포에서 원래 수로 돌아갔다.
- 보이는 형태: 지운 파드와 이름만 다른 파드가 몇 초 안에 뜬다. 배포 직후 파드 수가 줄며 지연이 오른다.
- 원인: 고친 곳이 원하는 상태가 아니라 실제 상태다. ReplicaSet 컨트롤러는 파드가 지워진 것을 "5개여야 하는데 4개"로 본다. 명령형으로 고친 spec은 선언 파일에 없으므로 다음 `apply`가 파일의 값으로 되돌린다.
- 대처: 원하는 상태를 고친다. 수를 바꾸려면 선언 파일(또는 그 필드의 주인)을 고친다. 파드 하나를 조사하려고 떼어 낼 때는 지우지 않고 레이블을 뗀다(동작·원리 8절). 급한 명령형 수정은 끝난 뒤 파일에 옮긴다.

### 2. 두 주인이 같은 필드를 번갈아 쓴다

- 현상: 파드 수가 일정한 간격으로 줄었다 늘기를 되풀이한다. 부하는 그대로다.
- 보이는 형태: 적용 3절의 실험 — 2분마다 8 → 3 → 8. 오류 로그는 없고, 줄어든 직후마다 지연과 5xx가 짧게 오른다.
- 원인: 자동 확장기와 배포 파이프라인(또는 저장소의 선언을 주기적으로 적용하는 도구)이 같은 `spec.replicas`를 쓴다. 둘 다 레벨 방식이라 서로의 값을 불일치로 보고 고친다.
- 대처: 필드의 주인을 하나로 한다. HPA를 쓰면 선언 파일에서 `spec.replicas`를 뺀다. 뺄 때 기본값 1로 떨어지지 않게 문서의 절차를 따른다(HPA 문서 "Migrating Deployments and StatefulSets to horizontal autoscaling"). Server-Side Apply를 쓰면 충돌이 conflict로 드러난다. 진동 일반의 방어는 [33-hysteresis-and-flapping](../33-hysteresis-and-flapping/2-summary.md).

### 3. 선언은 받아들여졌는데 수렴하지 않는다

- 현상: `apply`는 성공했다. 몇 분이 지나도 새 파드가 준비되지 않는다.
- 보이는 형태: 파드가 스케줄되지 않은 채 남아 있거나, 떴다 죽기를 되풀이한다. Deployment의 status가 원하는 수에 닿지 않는다.
- 원인: 조정 루프는 선언을 실현하려 할 뿐, 선언이 실현할 수 있는지를 보장하지 않는다. 맞는 노드가 없으면 스케줄러는 그 파드를 놓을 수 있을 때까지 그대로 둔다(동작·원리 7절). 컨테이너가 뜨자마자 죽으면 다시 시작하기를 되풀이할 뿐이다(문서 "Overview": 실패한 컨테이너를 다시 시작한다). Deployment 문서는 멈춘 배포에 대해 Kubernetes가 상태 조건을 보고하는 것 말고는 아무 조치도 하지 않는다고 적는다.
- 대처: "적용 성공"을 끝으로 보지 않는다. 파이프라인이 status가 수렴할 때까지 기다리고 기한을 둔다. 기한이 지나면 사슬을 위에서 아래로 본다(적용 4절). 자동으로 되돌리는 판정은 그 위의 도구가 맡는다([23](../23-deployment-strategies/2-summary.md) 2절).

### 4. 지워지지 않는 객체

- 현상: 볼륨이나 확장 컨트롤러가 맡은 객체를 지웠는데 몇 시간째 `Terminating`이다.
- 보이는 형태: 객체에 `deletionTimestamp`가 있고 `metadata.finalizers`에 키가 남아 있다.
- 원인: 그 finalizer를 맡은 컨트롤러가 정리를 끝내지 못했다. 정리할 바깥 자원에 닿지 못하거나, 그 컨트롤러 자체가 내려갔거나 이미 지워졌다. 문서의 예: 파드가 쓰고 있는 PersistentVolume은 `kubernetes.io/pv-protection` finalizer 때문에 파드가 쓰기를 멈출 때까지 지워지지 않는다.
- 대처: finalizer를 맡은 컨트롤러가 살아 있는지, 무엇을 기다리는지를 먼저 본다. 문서는 삭제에 걸린 객체의 finalizer를 손으로 빼지 말라고 적는다. finalizer는 까닭이 있어 붙은 것이고, 그 목적을 알고 다른 방법으로 이뤘을 때만(예: 딸린 객체를 손으로 정리) 뺀다. 확장 컨트롤러를 지울 때는 그것이 맡은 객체를 먼저 지운다.

### 5. 컨트롤 플레인 장애 — 돌던 것은 돌지만 고쳐지지 않는다

- 현상: 서비스는 응답하는데 배포가 안 되고 `kubectl`이 시간 초과다. 그사이 사라진 파드가 메워지지 않는다.
- 보이는 형태: 사용자 지표는 한동안 정상이다. 시간이 가면서 준비된 파드 수가 줄고, 부하가 올라도 수가 늘지 않는다. 동작·원리 4절의 정지 구간(250~300초)과 같다.
- 원인: API 서버나 etcd가 내려가면 조정 루프 전체가 멈춘다. 컨트롤러·스케줄러는 읽지도 쓰지도 못한다. etcd가 과반을 잃으면 쓰기가 멈춘다([distributed/11](../../distributed/11-consensus-raft/2-summary.md) 실험).
- 대처: 컨트롤 플레인을 여러 대로 두고 etcd를 백업한다(문서의 완화 목록: 고가용 구성, 저장소 스냅숏). 조정이 멈춘 것을 서비스 지표와 따로 경보한다(적용 1절 5). 복구 중에는 컨트롤 플레인이 없이도 버틸 만큼의 여유 용량이 있는지를 본다 — 죽는 파드를 메울 수 없기 때문이다. 제어 플레인이 내려가도 데이터 플레인이 버티게 하는 정적 안정성은 [51-cells-stamps-and-blast-radius](../51-cells-stamps-and-blast-radius/2-summary.md).

### 6. 노드가 응답하지 않는다 — 기다림과 두 벌 실행 사이

- 현상: 노드 하나가 네트워크에서 끊겼다. 그 위의 파드가 몇 분 동안 다른 노드로 옮겨지지 않는다. 또는 옮겨졌는데 끊긴 노드에서도 여전히 돌고 있었다.
- 보이는 형태: 노드의 `Ready` 조건이 `Unknown`이다. 그 노드의 파드는 한동안 그대로 표시된다.
- 원인: 컨트롤 플레인은 "죽었다"와 "소식이 안 온다"를 구분하지 못한다([distributed/03-partial-failure-and-timeouts](../../distributed/03-partial-failure-and-timeouts/2-summary.md)). 그래서 기다린다. kubelet은 Lease 객체를 갱신해 살아 있음을 알리고, 노드 컨트롤러는 기본 5초마다 노드를 본다. 응답 없는 노드를 unhealthy로 표시하기까지의 유예는 기본 50초다(`--node-monitor-grace-period`). 그 뒤 파드는 자동으로 붙는 toleration(`tolerationSeconds=300`) 때문에 5분 더 그 노드에 묶여 있다. 그리고 끊긴 노드의 kubelet에는 삭제 결정이 전달되지 않으므로, 지우기로 한 파드가 그 노드에서 계속 돌 수 있다(Kubernetes 문서 "Nodes"·"Taints and Tolerations").
- 대처: 기다리는 시간을 줄이면 잠깐의 끊김에도 파드를 옮기게 되고, 늘리면 복구가 늦는다. 워크로드마다 `tolerationSeconds`로 고른다. 한 번에 하나만 돌아야 하는 일은 두 벌이 도는 순간을 전제로 fencing을 둔다([distributed/12](../../distributed/12-coordination-and-fencing/2-summary.md)). 여러 노드가 한꺼번에 끊겼을 때를 위해 노드 컨트롤러 자신도 속도 상한을 둔다. 축출은 기본 초당 0.1노드이고, 한 존의 55% 이상이 unhealthy면 속도를 줄이거나(노드 50대 이하의 작은 클러스터는 멈춘다), 모든 존이 전부 unhealthy면 컨트롤 플레인과 노드 사이의 연결 문제로 보고 축출하지 않는다. 자동화에 속도 상한을 두는 까닭은 [49-steady-state-fail-fast-and-supervision](../49-steady-state-fail-fast-and-supervision/2-summary.md) 5절.

## 핵심 문장

- 오케스트레이터에는 절차가 아니라 결과를 적는다. 객체의 spec이 원하는 상태, status가 실제 상태이고, 컨트롤러가 둘의 차이를 메우는 루프를 끝없이 돈다.
- 조정 루프는 변화가 아니라 지금 값에 반응한다(레벨 방식). 실험에서 이벤트를 놓친 엣지 컨트롤러는 600초 가운데 347초가 틀렸고, 레벨 컨트롤러는 다시 뜨자 지금 수를 세어 메웠다.
- 구성 요소는 서로를 부르지 않고 API 서버의 객체만 읽고 쓴다. Deployment → ReplicaSet → 스케줄러 → kubelet의 사슬은 각자의 watch로 이어진다.
- 큐에 넣는 것은 이벤트가 아니라 키이고, 조정 함수는 멱등이다. 실험에서 이벤트 1000개가 조정 102번으로 줄었고 끝 상태는 같았다.
- 한 필드에 주인이 둘이면 둘 다 옳게 일하면서 끝없이 서로를 고친다. 실험에서 `replicas`를 쓴 횟수가 1번에서 7번이 되고 모자란 시간이 30초에서 120초가 됐다.
- 조정 루프는 선언을 실현하려 할 뿐 선언이 옳은지는 모른다. 그리고 컨트롤 플레인이 멈추면 돌던 것은 돌지만 아무것도 고쳐지지 않는다.

## 관련 주제·근거

- 선행
  - [os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md) — 컨테이너 하나가 커널에서 무엇인가
  - [21-scaling-principles](../21-scaling-principles/2-summary.md) — 여러 대로 늘리는 원리, 무상태화
  - [distributed/11-consensus-raft](../../distributed/11-consensus-raft/2-summary.md) — etcd가 기대는 합의
  - [network/46-load-balancers-and-proxies](../../network/46-load-balancers-and-proxies/2-summary.md) — 파드 앞에서 트래픽을 나누는 쪽
- 후속·연결
  - [23-deployment-strategies](../23-deployment-strategies/2-summary.md) — Deployment의 롤링과 판정 · [41-autoscaling](../41-autoscaling/2-summary.md) — `replicas`를 쓰는 또 하나의 루프
  - [14-graceful-shutdown](../14-graceful-shutdown/2-summary.md) — 파드가 지워질 때의 순서 · [25-high-availability-topology](../25-high-availability-topology/2-summary.md) — probe와 존 분산
  - [33-hysteresis-and-flapping](../33-hysteresis-and-flapping/2-summary.md) — 루프의 진동 · [49-steady-state-fail-fast-and-supervision](../49-steady-state-fail-fast-and-supervision/2-summary.md) — 감독과 자동화의 속도 상한
  - [56-configuration-change-safety](../56-configuration-change-safety/2-summary.md) — 선언을 바꾸는 일의 안전(ConfigMap이 적용되는 때)
  - [distributed/10-leader-election](../../distributed/10-leader-election/2-summary.md) · [distributed/12-coordination-and-fencing](../../distributed/12-coordination-and-fencing/2-summary.md) · [distributed/23-orchestration-vs-choreography](../../distributed/23-orchestration-vs-choreography/2-summary.md)
  - [database/17-occ-and-timestamp-ordering](../../database/17-occ-and-timestamp-ordering/2-summary.md) — 판 번호로 하는 조건부 쓰기 · [13-idempotency](../13-idempotency/2-summary.md)
- 문서·글·소스 (모두 2026-12-23 열람. Kubernetes 문서는 website 저장소 main 가지의 원문, 소스는 v1.38.0 태그 — 최신 릴리스 v1.38.0, 2026-12-16)
  - Kubernetes 문서 "Overview"(What Kubernetes is not) <https://kubernetes.io/docs/concepts/overview/> · "Objects In Kubernetes"(Object spec and status) <https://kubernetes.io/docs/concepts/overview/working-with-objects/> · "Kubernetes Object Management" <https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/>
  - Kubernetes 문서 "Controllers" <https://kubernetes.io/docs/concepts/architecture/controller/> · "Cluster Architecture" <https://kubernetes.io/docs/concepts/architecture/> · "Communication between Nodes and the Control Plane" <https://kubernetes.io/docs/concepts/architecture/control-plane-node-communication/>
  - Kubernetes 문서 "Kubernetes API Concepts"(Efficient detection of changes · 410 Gone · 409 Conflict) <https://kubernetes.io/docs/reference/using-api/api-concepts/> · "Server-Side Apply"(Field management · Conflicts · Transferring ownership) <https://kubernetes.io/docs/reference/using-api/server-side-apply/>
  - Kubernetes 문서 "Deployments" <https://kubernetes.io/docs/concepts/workloads/controllers/deployment/> · "ReplicaSet" <https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/> · "Kubernetes Scheduler" <https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/> · "Horizontal Pod Autoscaling"(Migrating Deployments and StatefulSets to horizontal autoscaling) <https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/>
  - Kubernetes 문서 "Pod Lifecycle"(How Pods handle problems with containers) <https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/>
  - Kubernetes 문서 "Owners and Dependents" <https://kubernetes.io/docs/concepts/overview/working-with-objects/owners-dependents/> · "Garbage Collection" <https://kubernetes.io/docs/concepts/architecture/garbage-collection/> · "Finalizers" <https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/>
  - Kubernetes 문서 "Leases" <https://kubernetes.io/docs/concepts/architecture/leases/> · "Nodes"(Node heartbeats · Node controller · Rate limits on eviction) <https://kubernetes.io/docs/concepts/architecture/nodes/> · "Taints and Tolerations" <https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/> · `kube-controller-manager` 참조(leader-elect·node-monitor 플래그의 기본값) <https://kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/>
  - Kubernetes 문서 "Troubleshooting Clusters"(Specific scenarios · Mitigations) <https://kubernetes.io/docs/tasks/debug/debug-cluster/> · "Kubernetes API health endpoints" <https://kubernetes.io/docs/reference/using-api/health-checks/> · "Declarative Management of Kubernetes Objects Using Configuration Files" <https://kubernetes.io/docs/tasks/manage-kubernetes-objects/declarative-config/>
  - kubernetes/community "Writing Controllers" <https://github.com/kubernetes/community/blob/master/contributors/devel/sig-api-machinery/controllers.md> · "API Conventions"(Spec and Status · Metadata) <https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md>
  - kubernetes 저장소 v1.38.0 — `staging/src/k8s.io/client-go/util/workqueue/doc.go`·`queue.go`·`default_rate_limiters.go`, `pkg/controller/controller_utils.go`(`ExpectationsTimeout`), `pkg/controller/replicaset/replica_set.go` <https://github.com/kubernetes/kubernetes/tree/v1.38.0>
  - Burns, Grant, Oppenheimer, Brewer, Wilkes, "Borg, Omega, and Kubernetes", ACM Queue 2016년 1–2월호 <https://queue.acm.org/detail.cfm?id=2898444>
- 실험 목록
  - 이벤트를 놓친 컨트롤러(동작·원리 4절): 엣지 / 레벨 / 레벨 + 30초 재확인, 600초, 정지 50초 · 이벤트 유실 10%. Python 3.12.3, Linux 7.0, 가상 시간, 난수 씨앗 고정.
  - 키만 담는 큐와 조정 함수(적용 2절): 이벤트 1000개 · 키 3개. JDK 21.0.5 temurin.
  - 한 필드에 주인 둘(적용 3절): 자동 확장기 15초 주기 · 파이프라인 120초 주기 · 준비 20초. Python 3.12.3, 가상 시간.
  - 돌리지 않은 것: Kubernetes 자체(클러스터를 쓰지 않았다 — 동작과 기본값은 문서와 소스에서 옮겼다). 적용 4절의 명령.
