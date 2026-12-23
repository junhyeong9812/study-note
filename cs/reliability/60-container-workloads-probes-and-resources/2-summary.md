# reliability/60-container-workloads-probes-and-resources — 워크로드·probe·자원: 파드에 무엇을 적어야 스케줄러와 kubelet이 옳게 움직이나 — 정리 (힌트)

## 해결하는 문제

[54-container-orchestration-and-reconciliation](../54-container-orchestration-and-reconciliation/2-summary.md)은 "원하는 상태를 적으면 컨트롤러가 맞춘다"는 모델을 세웠다. 그 글은 파드와 Service를 한 줄씩만 풀고 넘어갔다. 이 노트는 그 뒤 편이다. 컨트롤러·스케줄러·kubelet이 맞추는 대상인 **파드에 무엇을 적는가**를 다룬다.\
적는 것은 셋이다. 어떤 종류의 워크로드인가, 살아 있고 준비됐는지를 어떻게 물어볼 것인가(probe), 자원을 얼마나 쓰겠다고 말할 것인가(요청과 한도). 이 셋이 빠지거나 틀리면 조정 루프는 틀린 정보로 옳게 일한다. 여기서 세운 것 위에 [23-deployment-strategies](../23-deployment-strategies/2-summary.md)의 롤링 값, [41-autoscaling](../41-autoscaling/2-summary.md)의 HPA, [50-sidecar-ambassador-and-service-mesh](../50-sidecar-ambassador-and-service-mesh/2-summary.md)의 사이드카가 놓인다.

```text
 파드에 적는 것              읽는 쪽                 그 정보로 하는 일
 ───────────────────────────────────────────────────────────────────────────────
 워크로드 종류               워크로드 컨트롤러        몇 개를, 어떤 차례로, 어떤 이름으로 만들까
 자원 요청(requests)         스케줄러                어느 노드에 놓을까
 자원 한도(limits)           kubelet → 커널(cgroup)  얼마에서 막을까
 readiness probe            kubelet → EndpointSlice 트래픽을 보낼까 · 롤링 교체를 계속할까
 liveness probe             kubelet                 컨테이너를 죽이고 다시 띄울까
```

쉬운 예: 이삿짐 센터에 짐을 맡길 때 상자에 "무게 20kg, 깨지는 물건"이라고 적는다. 일꾼은 상자를 열어 보지 않는다. 적힌 무게로 트럭을 고르고, 적힌 주의 사항으로 쌓는 자리를 정한다. 무게를 안 적으면 일꾼은 0kg으로 계산하고, 트럭은 가다가 주저앉는다.\
똑같은 구조다.\
실무 예: 자원 요청을 적지 않은 파드 14개가 걸러지지 않고 다 놓여 노드 두 대의 메모리가 모자라고, readiness probe가 없는 Deployment는 새 판이 요청을 받을 수 있기도 전에 옛 판을 다 내린다(동작·원리 9절·적용 2절의 실험).

## 동작·원리

### 1. 파드 — 함께 놓이고 함께 사라지는 단위

Kubernetes가 놓고, 세고, 지우는 단위는 컨테이너가 아니라 파드다. 파드는 컨테이너 하나 이상의 묶음이고, 저장소와 네트워크 자원을 함께 쓴다. 문서는 파드의 내용이 "늘 같은 곳에 놓이고 함께 스케줄된다"고 적는다(Kubernetes 문서 "Pods").

```text
 Pod (IP 하나, 한 노드에 통째로 놓인다)
 ├─ init 컨테이너 ①→②   차례로 하나씩, 끝까지 돌고 끝난다
 ├─ 사이드카              init 컨테이너인데 restartPolicy: Always — 파드가 사는 동안 계속 돈다
 ├─ 앱 컨테이너 A ─┐      같은 네트워크 namespace — 서로 localhost 로 부른다
 ├─ 앱 컨테이너 B ─┘      같은 볼륨을 마운트해 파일을 나눈다
 └─ 볼륨
```

- 파드 안의 컨테이너는 네트워크 namespace를 함께 쓴다. IP 주소와 포트 공간이 하나이고 서로를 `localhost`로 찾는다. 다른 파드의 컨테이너는 IP가 다르다. namespace와 cgroup 자체는 [os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md).
- 가장 흔한 꼴은 파드 하나에 컨테이너 하나다. 여러 컨테이너를 한 파드에 넣는 것은 서로 단단히 얽힌 경우에만 쓰라고 문서는 적는다. 복제본을 늘리려고 컨테이너를 여럿 넣지는 않는다. 복제는 파드를 여럿 만드는 일이다.
- *init 컨테이너*: 앱 컨테이너보다 먼저 도는 컨테이너. 하나가 성공해야 다음 것이 시작하고, 모두 끝나야 앱 컨테이너가 뜬다(문서 "Init Containers").
- *사이드카 컨테이너*: `initContainers`에 적되 컨테이너 수준의 `restartPolicy`를 `Always`로 둔 것. 파드가 사는 동안 계속 돌고, 끝날 때는 앱 컨테이너보다 뒤에 내려간다(문서 "Sidecar Containers" — v1.29부터 기본으로 켜져 있다). 쓰임은 [50-sidecar-ambassador-and-service-mesh](../50-sidecar-ambassador-and-service-mesh/2-summary.md).
- 파드는 한 번만 스케줄된다. 노드에 묶인 파드는 멈추거나 지워질 때까지 그 노드에 있다. 노드가 죽으면 그 파드는 끝이고, 노드가 되살아나도 새 파드를 만들어야 한다(문서 "Pod Lifecycle"·"Workloads"). "파드가 다른 노드로 옮겨 갔다"는 말은 실제로는 옛 파드가 지워지고 새 파드가 만들어졌다는 뜻이다. 새 파드는 UID가 다르다. 이름은 같을 수도 있다(StatefulSet — 2절).
- 컨테이너의 재시작은 파드의 재시작이 아니다. 문서는 "파드는 프로세스가 아니라 컨테이너가 도는 환경"이라고 적는다. 컨테이너가 죽으면 그 노드의 kubelet이 파드의 `restartPolicy`대로 같은 파드 안에서 다시 시작한다.
  - 다시 시작하는 간격은 지수 백오프다. 10초, 20초, 40초로 늘고 300초(5분)에서 멈춘다. 컨테이너가 10분 동안 문제없이 돌면 간격이 처음으로 돌아간다. 그 기다리는 상태가 `kubectl`에 `CrashLoopBackOff`로 보인다(문서 "Pod Lifecycle"). 백오프 일반은 [06-retry-backoff-jitter](../06-retry-backoff-jitter/2-summary.md).
- *phase*: 파드가 생애의 어디쯤인지를 요약한 값. `Pending`·`Running`·`Succeeded`·`Failed`·`Unknown` 다섯이다. `Pending`은 스케줄을 기다리는 시간과 이미지를 받는 시간을 다 포함한다.
  - 흔한 오해: `Running`이면 요청을 받는다고 읽기 쉽다. `Running`은 컨테이너가 만들어졌고 하나 이상이 돌거나 시작하는 중이라는 뜻뿐이다. 트래픽을 받는지는 파드의 `Ready` 조건이 정한다(4절).

### 2. 워크로드의 종류 — 파드에게 무엇을 지켜 주느냐로 고른다

파드를 직접 만드는 일은 드물다. 워크로드 자원을 만들면 그 컨트롤러가 파드를 만든다(54의 7절). 종류마다 지켜 주는 것이 다르다(문서 "Workloads"와 각 종류의 문서).

| 종류 | 지켜 주는 것 | 파드의 정체 | 맞는 일 |
|---|---|---|---|
| Deployment | "이 틀로 N개" · 판을 바꿀 때 통제된 교체 | 서로 바꿔 써도 된다 | 무상태 API·웹 |
| StatefulSet | 파드마다 고정된 이름·순번·저장소 | `web-0`, `web-1` — 다시 만들어도 같은 이름과 볼륨 | 복제하는 DB, 합의 클러스터 |
| DaemonSet | 조건에 맞는 노드마다 한 개 | 노드에 딸린다 | 로그 수집기, 네트워크 플러그인 |
| Job | 정해진 수만큼 성공으로 끝날 때까지 | 끝나면 다시 띄우지 않는다 | 한 번 도는 배치 |
| CronJob | 일정에 맞춰 Job을 만든다 | Job마다 새로 | 주기 배치 |

- StatefulSet의 파드는 `<이름>-<순번>` 꼴의 호스트 이름을 갖고, 기본 설정(`OrderedReady`)에서는 0번부터 차례로 만들어지며 큰 번호부터 지워진다. 앞 번호가 Running이고 Ready여야 다음 번호를 만든다. 파드나 StatefulSet을 지워도 그 파드의 PersistentVolumeClaim은 기본으로는 지워지지 않는다(문서 "StatefulSets").
- DaemonSet 파드에는 `node.kubernetes.io/unschedulable:NoSchedule` 같은 toleration이 자동으로 붙어, 스케줄을 막아 둔 노드에도 놓인다(문서 "DaemonSet"). 노드의 수집기가 그 예다([55-telemetry-pipeline-and-log-storage](../55-telemetry-pipeline-and-log-storage/2-summary.md)).
- Job은 실패한 파드를 다시 만들되 `backoffLimit`(기본 6)까지만 한다. CronJob의 `concurrencyPolicy`는 기본이 `Allow`라 앞 회차가 끝나지 않아도 다음 회차를 띄운다. 문서는 CronJob이 만드는 Job이 멱등이어야 한다고 적는다(문서 "Jobs"·"CronJob"). 주기 작업의 겹침과 누락은 [30-scheduler-and-cron-ha](../30-scheduler-and-cron-ha/2-summary.md).
- 고르는 기준은 "이 파드 하나가 사라졌을 때 아무 파드로나 바꿔도 되는가"다. 되면 Deployment다. 이름·순번·자기 디스크가 따라와야 하면 StatefulSet이다.

### 3. Service — 바뀌는 파드 앞의 고정된 이름

파드는 죽고 새로 생기며 그때마다 IP가 바뀐다. 문서의 예: 이미지 처리 백엔드가 복제본 3개로 돈다. 프런트엔드는 어느 백엔드를 쓰든 상관없고, 백엔드 파드의 집합이 바뀌는 것을 알 필요도 추적할 필요도 없어야 한다. Service가 이 떼어 놓기를 한다(Kubernetes 문서 "Service").

```text
 클라이언트 ──▶ Service "pay" (고정된 이름 · cluster IP)
                   │ selector: app=pay
                   ▼
              EndpointSlice ── 10.x 파드 A  ready: true
              (컨트롤러가 채운다)  파드 B  ready: true
                                  파드 C  ready: false   ← 트래픽을 받지 않는다
```

- Service는 레이블 셀렉터로 파드의 묶음을 고른다(레이블과 셀렉터는 54의 8절). 컨트롤러가 셀렉터에 맞는 파드를 계속 찾아 그 Service의 EndpointSlice를 고친다.
- *EndpointSlice*: Service 뒤에 있는 엔드포인트(보통 파드 IP)의 목록을 담는 객체. 엔드포인트마다 조건이 셋 있다. `serving`은 파드의 `Ready` 조건을 따르고, `terminating`은 지워지는 중임을, `ready`는 "`serving`이고 `terminating`이 아님"을 줄여 말한다(문서 "EndpointSlices").
  - 예외가 둘 있다. Service에 `publishNotReadyAddresses`를 켜면 `ready`가 늘 true다. 남은 엔드포인트가 모두 `terminating`이면 프록시가 그 가운데 `serving`인 것에 트래픽을 보낼 수 있다(같은 문서).
- 그래서 보통은 Service가 누구에게 트래픽을 보내는지는 셀렉터와 파드의 `Ready` 조건, 이 둘이 정한다. `Ready`를 정하는 것이 다음 절의 readiness probe다.
- cluster IP가 노드에서 실제로 어떻게 파드 IP로 바뀌는지와 파드 사이의 네트워크는 이 노트의 범위가 아니다. 앞단에서 트래픽을 나누는 쪽의 일반론은 [network/46-load-balancers-and-proxies](../../network/46-load-balancers-and-proxies/2-summary.md).

### 4. probe 셋 — 실패했을 때 누가 무엇을 하나

probe는 kubelet이 컨테이너에 주기적으로 하는 진단이다. 종류가 셋이고, 실패했을 때 일어나는 일이 다르다(Kubernetes 문서 "Liveness, Readiness, and Startup Probes").

| probe | 묻는 것 | 실패하면 | 없으면 |
|---|---|---|---|
| startup | 앱이 시작을 마쳤나 | kubelet이 컨테이너를 죽인다 → `restartPolicy`대로 | 결과를 Success로 본다 |
| liveness | 다시 시작해야 하나 | kubelet이 컨테이너를 죽인다 → `restartPolicy`대로 | 결과를 Success로 본다 |
| readiness | 트래픽을 받을 수 있나 | 파드의 `Ready`가 false → EndpointSlice 컨트롤러가 그 파드 IP를 Service에서 뺀다 | 결과를 Success로 본다 |

- startup probe가 있으면 그것이 성공할 때까지 liveness와 readiness는 돌지 않는다. 시작이 느린 앱을 liveness가 죽이지 않게 하는 장치다([42-cold-start-and-scale-from-zero](../42-cold-start-and-scale-from-zero/2-summary.md)).
- liveness가 실패해도 파드는 그대로다. 같은 파드 안에서 컨테이너만 다시 시작한다(1절의 백오프를 탄다). readiness가 실패하면 컨테이너는 계속 돌고 트래픽만 끊긴다.
- 문서는 liveness에 주의를 붙인다. liveness는 교착처럼 **되살릴 수 없는 실패**만 가리키게 해야 하고, 잘못 만들면 연쇄 장애가 된다. 부하가 높을 때 컨테이너가 다시 시작하고, 남은 파드에 부하가 더 실린다. 의존성을 보는 헬스체크의 위험은 [47-server-design-antipatterns](../47-server-design-antipatterns/2-summary.md) 장애 2.
- 프로세스가 문제를 만나면 스스로 죽는 앱이라면 liveness가 꼭 필요하지는 않다고 문서는 적는다. kubelet이 `restartPolicy`대로 처리하기 때문이다.
- "없으면 Success"가 이 표의 함정이다. readiness probe를 적지 않은 컨테이너는 뜨자마자 Ready다. 앱이 포트를 열었는지와 무관하다.
- 주기·타임아웃·연속 실패 횟수의 기본값(10초·1초·3번)과 그것으로 셈하는 탐지 시간은 [25-high-availability-topology](../25-high-availability-topology/2-summary.md) 3절, 연속 N번이라는 장치의 뜻은 [33-hysteresis-and-flapping](../33-hysteresis-and-flapping/2-summary.md).

### 5. 요청과 한도 — 스케줄러에게 하는 말과 커널에게 하는 말

컨테이너마다 자원에 두 숫자를 적을 수 있다. 둘은 읽는 쪽이 다르다(Kubernetes 문서 "Resource Management for Pods and Containers").

```text
            requests (요청)                         limits (한도)
 읽는 쪽    스케줄러                                 kubelet → 컨테이너 런타임 → 커널 cgroup
 뜻         "적어도 이만큼은 필요하다"                 "이것을 넘지 못한다"
 CPU        놓을 노드를 고른다 · 경쟁할 때의 비중       넘으려 하면 기다리게 한다(throttling)
 메모리      놓을 노드를 고른다                        넘으면 커널이 프로세스를 죽인다(OOM kill)
```

- CPU의 단위는 코어이고 `500m`(밀리 CPU)처럼 적는다. `0.5`와 같다. 상대 비율이 아니라 정해진 양이다.
- CPU 한도는 "정해진 주기 안에 쓸 수 있는 CPU 시간"이 된다. kubelet의 환산은 `quota = 밀리CPU × 주기 ÷ 1000`이고 주기는 100000마이크로초다. 한도 `500m`은 "100ms마다 50ms"다(kubernetes v1.38.0 `pkg/kubelet/cm/helpers_linux.go`의 `MilliCPUToQuota`). 다 쓰면 다음 주기까지 멈춘다 — 그 동작과 `cpu.stat`은 os/28 4절.
- CPU 요청은 경쟁할 때의 비중이 된다. 환산은 `shares = 밀리CPU × 1024 ÷ 1000`이고 최솟값은 2다(같은 파일의 `MilliCPUToShares`). 요청이 없는 컨테이너는 2를 받는다. cgroup v2 노드에서는 이 값이 `cpu.weight`로 한 번 더 바뀐다(os/28 3절). CPU가 남을 때는 비중과 상관없이 쓴다.
- 메모리 한도는 그 cgroup의 메모리 한도가 된다. 넘게 할당하려 하면 커널의 OOM 처리가 나선다. cgroup v2 노드에서 kubelet은 기본으로 `memory.oom.group`을 1로 두어 그 컨테이너의 프로세스를 모두 함께 죽인다(v1.38.0 `kuberuntime_container_linux.go` · kubelet 설정 `singleProcessOOMKill`). cgroup v1이거나 그 설정을 켜면 프로세스 하나만 죽고, 그것이 PID 1일 때 컨테이너가 끝난다. 끝난 컨테이너가 재시작 대상이면 Kubernetes가 다시 시작한다. `kubectl describe pod`에 `OOMKilled`로 남는다. 커널 쪽의 세부는 [os/13-oom-and-memory-limits](../../os/13-oom-and-memory-limits/2-summary.md) 4절.
- 그래서 두 자원은 모자랄 때의 결과가 다르다. CPU가 모자라면 느려지고, 메모리가 모자라면 죽는다. CPU는 나중에 돌려줄 수 있지만 이미 쓴 메모리는 프로세스를 죽이지 않고는 돌려받지 못한다.
- 한도만 적고 요청을 적지 않으면 Kubernetes가 한도 값을 요청으로 복사한다(같은 문서의 주).
- 요청과 한도의 관계로 파드의 **QoS 클래스**가 정해진다(문서 "Pod Quality of Service Classes").

| QoS 클래스 | 조건 | 뜻 |
|---|---|---|
| `Guaranteed` | 모든 컨테이너에 CPU·메모리의 요청과 한도가 있고 요청 = 한도 | 한도를 넘지 못하고, 축출될 가능성이 가장 낮다 |
| `Burstable` | `Guaranteed`가 아니고, 요청이나 한도가 하나라도 있다 | 요청만큼은 받고 남으면 더 쓴다 |
| `BestEffort` | 어느 컨테이너에도 CPU·메모리의 요청과 한도가 없다 | 다른 클래스에 배정되지 않은 자원을 쓴다. 노드가 모자라면 먼저 나간다 |

- 표는 컨테이너마다 적을 때의 조건이다. 파드 수준(`spec.resources`)에 CPU·메모리를 적으면 그 값이 클래스를 정한다(같은 문서).

### 6. 스케줄러 — 요청의 합으로 거르고 점수를 매긴다

스케줄러는 노드가 정해지지 않은 파드를 지켜보다 노드를 골라 묶는 조정 루프다(54의 7절). 고르는 일은 두 걸음이다(Kubernetes 문서 "Kubernetes Scheduler").

```text
 노드가 빈 파드 ──▶ ① 거르기(filtering)   조건에 맞지 않는 노드를 뺀다 → 남은 것이 feasible 노드
                   ② 점수(scoring)        남은 노드에 점수를 매긴다
                   ③ 묶기(binding)        가장 높은 노드에 묶는다 (같은 점수면 그 가운데 무작위)
                   남은 노드가 0개 ──▶ 놓을 수 있게 될 때까지 스케줄되지 않은 채 남는다(Pending)
```

- 거르기의 자원 검사는 **요청의 합**으로 한다. 문서의 문장: 노드의 실제 메모리·CPU 사용량이 아주 낮아도, 용량 검사에 걸리면 스케줄러는 그 노드에 파드를 놓지 않는다. 사용량이 나중에 오를 때(하루 중 피크)의 자원 부족을 막으려는 것이다.
- 견주는 용량은 노드의 전부가 아니라 *allocatable*이다. kubelet이 노드의 capacity에서 kubelet·시스템 몫(`kubeReserved`·`systemReserved`)과 축출 임계값을 뺀 값이고, 스케줄러는 이것을 넘겨 놓지 않는다(문서 "Reserve Compute Resources for System Daemons").
- 점수의 기본 전략은 `LeastAllocated`다. 요청의 합이 allocatable에서 차지하는 몫이 작은 노드에 높은 점수를 준다(문서 "Scheduler Configuration", 소스 `noderesources/least_allocated.go`). 요청이 덜 찬 노드를 고르는 쪽이다.
  - 점수를 셈할 때만은 요청을 적지 않은 컨테이너를 CPU 100m · 메모리 200Mi를 요청한 것으로 친다. 요청이 0인 파드가 한 노드에 몰리지 않게 하려는 것이다(소스 `pkg/scheduler/util/pod_resources.go`의 주석). 거르기에서는 그대로 0이다.
- 자원 말고도 거르는 조건이 있다. 정해진 레이블의 노드에만 놓기(`nodeSelector`·노드 affinity), 특정 파드와 같은 곳에 놓지 않기(파드 anti-affinity), 노드가 내건 taint를 견디는 파드만 받기, 존마다 고르게 퍼뜨리기. affinity에는 지키지 못하면 놓지 않는 `required…`와 되도록 지키는 `preferred…` 두 종류가 있다(문서 "Assigning Pods to Nodes"). 존 분산의 예는 25 적용 3절.
- 맞는 노드가 없으면 선점(preemption)이 돈다. 스케줄러는 우선순위가 더 낮은 파드를 내보내면 이 파드를 놓을 수 있는 노드를 찾고, 있으면 그 파드들을 내보낸다(문서 "Pod Priority and Preemption").
- 스케줄러가 보는 것은 묶는 순간의 요청뿐이다. 묶은 뒤 그 파드가 실제로 얼마를 쓰는지는 보지 않고, 놓인 파드를 다시 옮기지도 않는다(1절 — 파드는 한 번만 스케줄된다).

### 7. 노드의 자원이 모자랄 때 — 축출과 OOM, 누가 먼저 나가나

요청보다 더 쓰는 파드가 많으면 요청의 합은 allocatable 안인데 노드의 실제 메모리가 바닥난다. 이때 두 장치가 차례로 선다(Kubernetes 문서 "Node-pressure Eviction").

- **kubelet의 축출(eviction)**: kubelet이 노드의 메모리·디스크를 지켜보다 임계값에 닿으면 파드를 골라 실패시킨다. 파드의 phase를 `Failed`로 두고 끝낸다. 리눅스 노드의 기본 hard 임계값은 `memory.available<100Mi`, `nodefs.available<10%`다.
- 메모리가 모자랄 때 고르는 차례는 셋으로 정한다. 사용량이 요청을 넘었나, 파드의 우선순위, 요청 대비 사용량. 그래서 요청을 넘겨 쓰는 `BestEffort`·`Burstable` 파드가 먼저 나가고, `Guaranteed` 파드와 요청보다 덜 쓰는 `Burstable` 파드가 맨 뒤다.
  - 요청이 0인 `BestEffort` 파드는 조금만 써도 "요청을 넘은" 파드다.
- 이 축출은 PodDisruptionBudget도 파드의 `terminationGracePeriodSeconds`도 지키지 않는다. hard 임계값이면 유예가 0초다(문서의 문장 — 정상 종료 절차는 [14-graceful-shutdown](../14-graceful-shutdown/2-summary.md)).
- **커널의 OOM killer**: kubelet이 알아채기 전에 메모리가 바닥나면 커널이 고른다. kubelet은 그때를 위해 컨테이너마다 `oom_score_adj`를 미리 적어 둔다. `Guaranteed`는 −997, `BestEffort`는 1000, `Burstable`은 메모리 요청이 클수록 낮은 값이다. 문서의 요약: 스케줄링 요청에 견줘 메모리를 많이 쓰는, QoS가 낮은 파드의 컨테이너가 먼저 죽는다. `oom_score_adj`가 점수에 더해지는 방식은 os/13 3절.
- 축출된 파드는 그 노드에서 되살아나지 않는다. 워크로드 컨트롤러가 수가 모자란 것을 보고 새 파드를 만들고, 스케줄러가 노드를 고른다. 자원을 바르게 적지 않으면 그 새 파드가 같은 일을 되풀이한다.

### 8. 롤링 교체 — 두 ReplicaSet을 번갈아 움직이는 두 식

Deployment의 파드 틀을 바꾸면 Deployment 컨트롤러가 새 ReplicaSet을 만들고, 새것을 늘리고 옛것을 줄이기를 되풀이한다(54의 7절). 한 번의 조정에서 하는 셈의 뼈대는 둘이다(kubernetes v1.38.0 `pkg/controller/deployment/util/deployment_util.go`의 `NewRSNewReplicas`, `rolling.go`의 `reconcileOldReplicaSets`·`scaleDownOldReplicaSetsForRollingUpdate`).

```text
 늘리기:  새 ReplicaSet 을 (replicas + maxSurge) − (지금의 파드 수) 만큼 늘린다      ← 가용 여부를 보지 않는다
 줄이기:  옛 ReplicaSet 을 (가용한 파드 수) − (replicas − maxUnavailable) 만큼 줄인다  ← 가용한 파드만 센다
 한 번의 조정은 늘릴 수 있으면 늘리고 끝낸다. 늘릴 것이 없을 때 줄인다.
```

- 줄이기에 앞서, 옛 파드 가운데 가용하지 않은 것부터 치운다(`cleanupUnhealthyReplicas`). 이미 가용하지 않으므로 치워도 가용한 수는 줄지 않는다. 옛 파드가 모두 건강하면 두 식만 남는다.

- *가용(available)*: Ready인 상태를 `minReadySeconds`(기본 0초) 동안 유지한 파드. 기본값에서는 Ready가 곧 가용이다(문서 "Deployments").
- 두 식에서 새 판의 건강을 보는 곳은 "가용한 파드 수" 하나다. 새 파드가 Ready가 되지 않으면 가용한 수가 `replicas − maxUnavailable`에 머물러 옛 파드를 더 줄이지 못하고, 파드 수가 상한에 차 있어 새 파드도 더 만들지 못한다. 문서는 이것을 "Deployment 컨트롤러가 나쁜 롤아웃을 자동으로 멈춘다"고 적고, 그것이 `maxUnavailable`에 달렸다고 덧붙인다.
- 멈춘 뒤 되돌리지는 않는다. 값(25%·25%)과 `progressDeadlineSeconds`, 멈춘 배포의 판정은 23의 2절.
- 그러므로 롤링 교체가 안전한지는 readiness probe가 "요청을 받을 수 있다"를 바르게 말하느냐에 달려 있다. 4절의 "없으면 Success"와 만나면 어떻게 되는지를 다음 절에서 세어 본다.

### 9. 실험: 롤링 교체의 판정은 readiness probe에 달렸다

8절의 두 식을 Python으로 옮겨 네 경우를 돌렸다. 실제 Kubernetes를 돌린 것이 아니다. 시간은 가상 시간(1틱 = 1초)이고 값은 정한 것이다.

- `replicas` 8, `maxSurge` 25%(올림 → 2), `maxUnavailable` 25%(내림 → 2). 컨테이너가 뜨는 데 2초, 뜬 뒤 앱이 요청을 받을 수 있게 되는 데 20초, probe 주기 5초.
- 새 판이 정상인 경우와 영영 요청을 받지 못하는 경우, 각각 readiness probe가 있을 때와 없을 때.

```python
if total < max_total and new_spec < REPLICAS:              # NewRSNewReplicas
    up = min(max_total - total, REPLICAS - new_spec)
    new += [Pod("new", t, new_healthy, has_probe) for _ in range(up)]
    new_spec += up
    continue
min_avail = REPLICAS - MAX_UNAVAILABLE                     # reconcileOldReplicaSets
max_scaled_down = total - min_avail - (new_spec - new_available)
if max_scaled_down > 0 and available > min_avail and old_spec > 0:
    down = min(old_spec, available - min_avail)            # scaleDownOldReplicaSetsForRollingUpdate
    del old[:down]
    old_spec -= down
```

(실험, Python 3.12.3 · Linux 7.0, 2026-12-23 — 두 번 돌려 출력이 같았다)

```text
환경: replicas 8, maxSurge 2(25% 올림), maxUnavailable 2(25% 내림), 컨테이너 시작 2초, 앱 준비 20초, probe 주기 5초
요약
  경우 | 교체 | 가용의 최저 | 처리할 수 있는 파드의 최저 | Ready인데 처리 못 하는 파드의 최고
  가. 정상인 새 판 + readiness probe | 53초에 끝남 | 6 | 6 | 0
  나. 영영 준비되지 않는 새 판 + readiness probe | 끝나지 않음(300초까지) | 6 | 6 | 0
  다. 정상인 새 판, readiness probe 없음 | 8초에 끝남 | 8 | 0 | 8
  라. 영영 준비되지 않는 새 판, readiness probe 없음 | 8초에 끝남 | 8 | 0 | 8
```

- 가: 요청을 처리할 수 있는 파드가 6개(= 8 − 2) 밑으로 내려가지 않았다. 새 파드가 Ready가 되는 만큼만 옛 파드가 내려갔다.
- 나: 옛 파드 6개와 준비되지 않은 새 파드 4개에서 멈춰 300초까지 그대로였다. 처리할 수 있는 파드는 줄곧 6개다. 나쁜 판이 받은 트래픽은 없다(Ready가 아니므로 EndpointSlice에 `ready`로 실리지 않는다).
- 다: 새 판은 정상인데도 처리할 수 있는 파드가 0개가 됐다. 컨테이너가 뜨자마자(2초) Ready로 보여 8초 만에 옛 파드가 다 내려갔고, 그때 새 파드는 아직 요청을 받지 못한다. 컨트롤러가 보는 가용 수는 내내 8이다.
- 라: 교체가 8초에 "성공"으로 끝났고 처리할 수 있는 파드는 끝까지 0개다. 컨트롤러의 눈에는 가와 구별되지 않는다.
- probe가 없어도 멈추는 판은 있다. 이미지를 받지 못해 컨테이너가 뜨지 못하면 Ready가 되지 않아 나처럼 멈춘다(문서 "Deployments"의 예). probe가 없으면 놓치는 것은 "떴지만 요청을 받지 못하는" 판이다.
- 네 경우의 컨트롤러는 같은 코드로 같은 식을 돌았다. 달라진 것은 `Ready`라는 입력 하나다. 조정 루프는 선언을 실현하려 할 뿐이고, 판정에 쓰는 신호가 옳은지는 모른다.
- 모형이 줄인 것: 지워지는 파드의 종료 시간(14), `minReadySeconds`, probe의 연속 실패 횟수, 스케줄에 걸리는 시간.

### 10. 자발적 중단과 PodDisruptionBudget

파드가 사라지는 까닭을 문서는 둘로 나눈다(Kubernetes 문서 "Disruptions").

| | 예 | 막을 수 있나 |
|---|---|---|
| 비자발적 중단 | 하드웨어 고장, 커널 패닉, 네트워크 분할로 노드가 사라짐, 자원 부족으로 인한 축출(7절) | 못 막는다. 복제본과 분산으로 견딘다 |
| 자발적 중단 | 노드를 비우기(drain), 노드 수를 줄이는 자동화, Deployment의 틀 바꾸기, 파드를 직접 지우기 | 일부는 예산으로 속도를 제한할 수 있다 |

- *PodDisruptionBudget(PDB)*: 복제된 애플리케이션에서 자발적 중단으로 동시에 내려가 있을 수 있는 파드 수를 제한하는 객체. `minAvailable`이나 `maxUnavailable`로 적는다.
- PDB를 지키는 것은 **Eviction API**를 거치는 요청뿐이다. `kubectl drain`은 노드의 파드를 이 API로 내보낸다. API 서버는 예산이 허락하면 `200 OK`로 파드를 지우고, 허락하지 않으면 `429 Too Many Requests`로 거절한다. drain은 거절된 요청을 되풀이해 시도한다(문서 "API-initiated Eviction").
- PDB가 막지 못하는 것이 셋 있다. 파드나 Deployment를 직접 지우는 것은 PDB를 지나친다. Deployment·StatefulSet의 롤링 교체는 PDB의 제한을 받지 않고 자기 spec의 값(8절)을 따른다. kubelet의 자원 부족 축출도 PDB를 지키지 않는다(7절). 다만 비자발적 중단과 롤링 교체로 내려간 파드도 예산에서는 셈한다.
- 스케줄러의 선점은 PDB를 지키려 하지만 보장하지 않는다(best effort — 6절의 문서).

## 쓰이는 자료구조·알고리즘

- **거르고 점수 매기기(탐욕)** — 스케줄러는 파드를 하나씩 꺼내 그 순간 가장 점수가 높은 노드에 놓는다. 전체를 최적으로 채우는 문제(빈 패킹)를 풀지 않는다. [algorithm/23-greedy](../../algorithm/23-greedy/2-summary.md) · 빈 패킹이 어려운 문제인 까닭은 [algorithm/40-complexity-p-np](../../algorithm/40-complexity-p-np/2-summary.md).
- **우선순위 큐** — 스케줄을 기다리는 파드를 우선순위가 높은 것부터 꺼낸다. [data-structure/07-heap](../../data-structure/07-heap/2-summary.md).
- **지수 백오프** — 컨테이너 재시작 간격 10초 → 300초. [06-retry-backoff-jitter](../06-retry-backoff-jitter/2-summary.md).
- **연속 N번의 상태 기계** — probe의 `failureThreshold`·`successThreshold`. [33-hysteresis-and-flapping](../33-hysteresis-and-flapping/2-summary.md) · [25](../25-high-availability-topology/2-summary.md) 3절.
- **비중과 쿼터(CPU 스케줄링)** — 요청은 경쟁할 때의 비중, 한도는 주기마다의 시간. [os/08-cpu-scheduling](../../os/08-cpu-scheduling/2-summary.md) · os/28 4절.

## 적용 — 풀어나가는 법

### 1. 순서

1. **워크로드 종류를 먼저 고른다.** 파드 하나를 아무 파드로나 바꿔도 되는가(동작·원리 2절). 되면 Deployment로 두고 상태는 밖에 둔다([21-scaling-principles](../21-scaling-principles/2-summary.md)).
2. **자원 요청은 재서 적는다.** 요청은 스케줄러에게 하는 말이다. 평소 쓰는 양에 가깝게 적는다. 너무 크면 노드가 비어 있는데 Pending이 되고, 없으면 노드가 넘친다(2절의 실험). 재는 법은 [22-capacity-and-load-testing](../22-capacity-and-load-testing/2-summary.md).
3. **메모리 한도는 적고, 요청과의 틈을 작게 둔다.** 메모리는 넘으면 죽는다. 요청과 한도의 틈이 곧 노드가 넘칠 수 있는 양이다. 잃으면 안 되는 워크로드는 요청 = 한도로 둔다.
4. **CPU 한도는 지연을 보고 정한다.** 한도에 닿으면 죽지 않고 멈춘다. 평균 사용량이 낮아도 지연이 길어질 수 있다(os/28 장애 2). 걸었으면 throttling 지표를 함께 본다.
5. **readiness probe는 "지금 요청을 받을 수 있나"만 답하게 한다.** 롤링 교체와 Service가 이 답 하나로 움직인다(동작·원리 9절).
6. **liveness probe는 되살릴 수 없는 멈춤만 잡게 하고, 시작이 느리면 startup probe를 따로 둔다.** 의존성을 보지 않는다.
7. **자발적 중단의 예산(PDB)을 둔다.** 0개를 허락하는 예산은 노드 작업을 막는다(장애 6).

### 2. 코드 — 요청으로 거르고 점수 매기기 (Java)

스케줄러의 두 걸음을 Java로 옮겼다. 거르기는 소스의 비교(파드의 요청 > allocatable − 이미 놓인 요청의 합이면 뺀다), 점수는 `LeastAllocated`의 식이다. 요청이 없으면 점수에서만 100m · 200Mi로 친다(동작·원리 6절). 실제 kube-scheduler 코드가 아니고, 다른 점수 플러그인은 넣지 않았다.

```java
boolean fits(Pod p) {                             // 실제 사용량(cpuUsed)은 보지 않는다
    return p.cpuRequest() <= cpu - cpuRequested && p.memRequest() <= mem - memRequested;
}
long score(Pod p) {
    // cpuScored·memScored: 이미 놓인 파드의 합 — 요청이 없는 파드는 기본값으로 더해 둔 것
    long c = Math.max(0, cpu - (cpuScored + orDefault(p.cpuRequest(), 100))) * 100 / cpu;
    long m = Math.max(0, mem - (memScored + orDefault(p.memRequest(), 200))) * 100 / mem;
    return (c + m) / 2;
}
static long orDefault(long request, long value) { return request == 0 ? value : request; }  // 점수에서만 쓴다

static String qos(long cpuReq, long cpuLim, long memReq, long memLim) {   // 컨테이너 하나짜리 파드
    if (cpuReq == 0 && cpuLim == 0 && memReq == 0 && memLim == 0) return "BestEffort";
    if (cpuReq > 0 && cpuReq == cpuLim && memReq > 0 && memReq == memLim) return "Guaranteed";
    return "Burstable";
}
```

노드 셋(각 allocatable 4000m · 8192Mi)에 파드 14개를 두 번 놓았다. 한 번은 요청을 크게 적고 조금 쓰는 파드, 한 번은 요청을 적지 않고 많이 쓰려는 파드다.

(실험, JDK 21.0.5 temurin, 2026-12-23 — 난수 씨앗 고정, 두 번 돌려 출력이 같았다)

```text
[가. 요청 1000m · 1024Mi, 쓰는 양 100m · 300Mi] 파드 14개
  node-1: 파드  4개 | CPU 요청 합 4000m / 4000m (100%) | 쓰려는 CPU   400m ( 10%) | 메모리 요청 합 4096Mi / 8192Mi | 쓰려는 메모리  1200Mi ( 14%)
  node-2: 파드  4개 | CPU 요청 합 4000m / 4000m (100%) | 쓰려는 CPU   400m ( 10%) | 메모리 요청 합 4096Mi / 8192Mi | 쓰려는 메모리  1200Mi ( 14%)
  node-3: 파드  4개 | CPU 요청 합 4000m / 4000m (100%) | 쓰려는 CPU   400m ( 10%) | 메모리 요청 합 4096Mi / 8192Mi | 쓰려는 메모리  1200Mi ( 14%)
  Pending 2개 (처음 걸린 파드: api-13)
[나. 요청 없음, 쓰려는 양 900m · 2000Mi] 파드 14개
  node-1: 파드  5개 | CPU 요청 합    0m / 4000m (  0%) | 쓰려는 CPU  4500m (112%) | 메모리 요청 합    0Mi / 8192Mi | 쓰려는 메모리 10000Mi (122%)
  node-2: 파드  5개 | CPU 요청 합    0m / 4000m (  0%) | 쓰려는 CPU  4500m (112%) | 메모리 요청 합    0Mi / 8192Mi | 쓰려는 메모리 10000Mi (122%)
  node-3: 파드  4개 | CPU 요청 합    0m / 4000m (  0%) | 쓰려는 CPU  3600m ( 90%) | 메모리 요청 합    0Mi / 8192Mi | 쓰려는 메모리  8000Mi ( 97%)
  Pending 0개
QoS: Guaranteed / Burstable / BestEffort  (요청=한도 / CPU 요청<한도 / 아무것도 없음)
cgroup 값: cpu 요청 250m → shares 256 | cpu 한도 500m → quota 50000 / period 100000 | 요청 없음 → shares 2
```

- 가: 노드 셋의 CPU가 10%만 쓰이는데 13번째 파드부터 놓을 곳이 없다. 스케줄러가 본 것은 요청의 합 100%다. 요청을 실제의 10배로 적으면 노드의 90%를 비워 두고 노드를 더 사게 된다.
- 나: 14개가 전부 놓였다. 요청이 0이라 어느 노드도 걸러지지 않는다. 점수에 넣는 기본값 덕분에 5 · 5 · 4로 고르게 퍼졌지만, 5개가 놓인 두 노드에서 쓰려는 메모리가 allocatable의 122%다. 기본값 100m · 200Mi는 실제로 쓰려는 900m · 2000Mi를 모른다. 그 뒤는 동작·원리 7절이다 — 축출과 OOM kill이고, 이 파드들은 `BestEffort`라 맨 먼저 나간다.
- 두 경우 모두 스케줄러는 옳게 일했다. 틀린 것은 적힌 숫자다.
- 마지막 줄은 동작·원리 5절의 환산을 같은 식으로 셈한 것이다. 요청이 없는 컨테이너의 shares 2는 `250m`짜리의 128분의 1이다. cgroup v2 노드에서는 런타임이 이 값을 `cpu.weight`로 바꾸므로 비율이 그대로 남지는 않는다. opencontainers/cgroups의 지금 환산식으로는 1과 35다. 어느 쪽이든 CPU를 다툴 때 요청이 없는 쪽의 몫이 훨씬 작다.

### 3. 매니페스트 — 세 가지를 적은 Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata: { name: pay-api }
spec:
  selector: { matchLabels: { app: pay-api } }
  template:
    metadata: { labels: { app: pay-api } }
    spec:
      containers:
        - name: app
          image: registry.example/pay-api:1.4.2
          resources:
            requests: { cpu: 250m, memory: 512Mi }   # 스케줄러에게: 평소 쓰는 양 (예시)
            limits:   { memory: 512Mi }              # 커널에게: 메모리는 요청과 같게, CPU 한도는 두지 않았다
          startupProbe:                              # 시작이 끝날 때까지 liveness·readiness 를 미룬다
            httpGet: { path: /healthz, port: 8080 }
            failureThreshold: 30
            periodSeconds: 10
          readinessProbe:                            # 트래픽과 롤링 교체의 판정
            httpGet: { path: /readyz, port: 8080 }
            periodSeconds: 5
          livenessProbe:                             # 되살릴 수 없는 멈춤만 — 의존성을 보지 않는다
            httpGet: { path: /healthz, port: 8080 }
            periodSeconds: 10
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata: { name: pay-api }
spec:
  maxUnavailable: 1
  selector: { matchLabels: { app: pay-api } }
```

- probe의 꼴(`startupProbe`의 30 × 10초, `/healthz`와 `/readyz`를 나눈 것)은 probe 문서의 예를 따랐다. 자원의 수치와 이미지 이름은 예시다. 이 매니페스트는 클러스터에 적용해 보지 않았다.
- `replicas`를 적지 않았다. 자동 확장기가 그 필드의 주인이 될 때를 위해서다(54 적용 3절).
- 이 파드는 CPU 한도가 없어 `Burstable`이다. `Guaranteed`로 두려면 CPU에도 요청과 같은 한도를 적는다. 그 대신 한도에 닿으면 멈춘다(순서 4).

### 4. 진단 — 어느 단계에서 멈췄나

```bash
# 1) 파드가 어디까지 갔나: phase 와 조건(PodScheduled · Initialized · ContainersReady · Ready), 이벤트
kubectl describe pod <파드>
# 2) Pending 이면: 이벤트의 FailedScheduling 과 노드마다의 요청 합
kubectl describe nodes            # Allocatable 과 Allocated resources
# 3) 다시 시작하나: 재시작 횟수 · 직전 종료의 까닭(OOMKilled) · 죽기 전의 로그
kubectl get pod <파드> -o yaml    # status.containerStatuses[].lastState · status.qosClass
kubectl logs <파드> --previous
# 4) 트래픽을 받나: Service 뒤의 엔드포인트와 ready 조건
kubectl get endpointslices -l kubernetes.io/service-name=<서비스> -o yaml
# 5) 롤링 교체가 어디서 멈췄나
kubectl rollout status deployment/<이름>
# 6) 노드를 비울 수 있나: 지금 허락되는 중단의 수
kubectl get poddisruptionbudgets
```

- `kubectl describe nodes`·`rollout status`·`get poddisruptionbudgets`와 `kubernetes.io/service-name` 레이블은 각각 자원 관리·Deployment·PDB·EndpointSlice 문서의 것이다. 나머지는 `kubectl`의 보통 쓰임이다. 이 명령들은 돌려 보지 않았다(Kubernetes 클러스터를 쓰지 않았다).
- 보는 차례는 파드가 지나는 길이다: 스케줄 → 컨테이너 시작 → Ready → EndpointSlice. 조건 넷이 그 차례대로 어디까지 `True`인지를 말해 준다.

## 장애 시나리오와 대처

### 1. 노드는 한가한데 파드가 Pending이다

- 현상: 배포하거나 확장했는데 새 파드가 몇 분째 뜨지 않는다. 노드의 CPU 사용률은 낮다.
- 보이는 형태: 파드의 phase가 `Pending`. 이벤트에 `FailedScheduling … 0/42 nodes available: insufficient cpu` 꼴의 줄(자원 관리 문서의 예).
- 원인: 스케줄러는 사용량이 아니라 요청의 합을 본다(적용 2절 실험 가). 요청을 실제보다 크게 적었거나, 파드 하나의 요청이 어느 노드의 allocatable보다 크거나, taint·affinity가 놓을 수 있는 노드를 좁혔다.
- 대처: 문서의 점검 목록대로 본다. 노드를 더한다. 필요 없는 파드를 끝낸다. 파드가 가장 큰 노드보다 크지 않은지 본다. taint를 확인한다. 뿌리는 요청을 재서 다시 적는 것이다. 롤링 교체 중이면 `maxSurge`만큼의 여유가 있어야 새 파드가 놓인다는 것도 본다.

### 2. 재시작이 끝나지 않는다 — liveness가 시작 중인 앱을 죽인다

- 현상: 파드가 떴다 죽기를 되풀이한다. 간격이 점점 길어진다.
- 보이는 형태: `kubectl get pods`에 `CrashLoopBackOff`와 늘어나는 재시작 횟수. 로그는 앱이 시작하다 끊긴 모습이다.
- 원인: liveness probe의 허용 시간(`initialDelaySeconds + failureThreshold × periodSeconds`)이 앱의 시작 시간보다 짧다. 앱이 다 뜨기 전에 kubelet이 죽이고, 다시 떠도 같은 자리에서 죽는다. 재시작 간격은 300초까지 늘어난다(동작·원리 1절).
- 대처: startup probe를 따로 두어 시작이 끝날 때까지 liveness를 미룬다(문서의 권고 — liveness의 값은 그대로 둔다). 시작 자체가 실패하는 것이면 `kubectl logs --previous`로 직전 컨테이너의 로그를 본다.

### 3. 배포할 때마다 오류가 난다 — readiness가 없거나 너무 얕다

- 현상: 롤링 교체는 빨리 "성공"으로 끝나는데 그 직후 몇십 초 동안 연결 거부와 5xx가 난다. 나쁜 판을 올렸을 때는 전부 실패다.
- 보이는 형태: 동작·원리 9절의 다·라. 교체가 8초에 끝나고, 처리할 수 있는 파드가 0개인데 컨트롤러가 보는 가용 수는 8이다.
- 원인: readiness probe가 없으면 kubelet이 결과를 Success로 본다. 컨테이너가 뜬 순간 Ready가 되고, Deployment 컨트롤러는 그것을 가용으로 세어 옛 파드를 내린다. probe가 있어도 프로세스가 떴는지만 보면 같은 일이 난다.
- 대처: readiness probe를 적고, 요청을 실제로 받을 수 있을 때 성공하게 만든다(워밍업은 42). `minReadySeconds`로 Ready가 얼마간 유지돼야 가용으로 보게 할 수 있다. 준비 검사를 통과하면서 오류를 내는 판은 이 장치로 막지 못한다 — 오류율의 판정은 23의 2절·6절.

### 4. 파드가 죽었다 — 한도를 넘은 것인가, 노드가 모자란 것인가

- 현상: 메모리와 관련해 파드가 사라지거나 다시 시작한다. 둘은 겉이 비슷하고 처방이 다르다.
- 보이는 형태: (가) 컨테이너의 직전 종료 까닭이 `OOMKilled`이고 재시작 횟수가 오른다. 파드는 그대로다. (나) 파드의 phase가 `Failed`이고 축출됐다고 나오며, 다른 노드에 새 파드가 생긴다.
- 원인: (가)는 그 컨테이너가 자기 메모리 한도를 넘었다(동작·원리 5절). (나)는 노드 전체가 모자라 kubelet이 골라 내보냈다(7절). (나)의 희생자는 원인을 만든 파드가 아닐 수 있다. 요청을 넘겨 쓰는 파드가 먼저 나가고, 요청이 0인 파드는 조금만 써도 대상이다.
- 대처: (가)는 한도와 앱의 실제 사용량(JVM이면 힙 밖의 메모리까지 — os/13 5절)을 맞춘다. (나)는 요청을 실제 사용량에 맞게 올려 스케줄러가 노드를 넘치게 채우지 않게 한다. 잃으면 안 되는 워크로드는 요청 = 한도(`Guaranteed`)로 둔다.

### 5. CPU 한도가 probe를 실패시켜 재시작이 번진다

- 현상: 부하가 오른 때에 파드들이 차례로 다시 시작한다. 남은 파드에 부하가 몰려 더 많이 죽는다.
- 보이는 형태: liveness probe 실패 이벤트와 재시작 횟수의 증가. 평균 CPU 사용률은 한도보다 낮아 보인다. cgroup의 `cpu.stat`에서 `nr_throttled`가 오른다(os/28 적용 3절).
- 원인: CPU 한도에 닿은 컨테이너는 다음 주기까지 멈춘다. 그사이 온 probe가 타임아웃(기본 1초 — 25의 3절) 안에 답하지 못한다. 연속으로 실패하면 kubelet이 살아 있는 컨테이너를 죽인다. probe 문서가 적은 연쇄 장애의 길이다: 부하가 높을 때 재시작하고, 남은 파드의 부하가 는다.
- 대처: liveness의 타임아웃과 `failureThreshold`를 readiness보다 넉넉히 둔다(문서의 흔한 꼴: 같은 엔드포인트에 더 큰 `failureThreshold`). CPU 한도를 올리거나 없애는 것을 지연 지표로 판단한다. 과부하일 때는 죽이지 말고 덜 받게 한다([12-backpressure-and-load-shedding](../12-backpressure-and-load-shedding/2-summary.md)).

### 6. 노드 작업이 서비스를 내리거나, 영영 끝나지 않는다

- 현상: 노드 풀을 올리려고 노드를 차례로 비우는데 (가) 한 서비스의 파드가 한꺼번에 내려가거나 (나) drain이 한 노드에서 끝나지 않는다.
- 보이는 형태: (가) 짧은 전면 장애. (나) drain이 같은 파드에 대한 축출을 되풀이하고 `429`를 받는다.
- 원인: (가) PDB가 없으면 Eviction API는 요청을 `200 OK`로 받아들인다. 복제본이 같은 노드에 몰려 있으면 함께 나간다. (나) `maxUnavailable: 0`이거나 `minAvailable`이 복제본 수와 같으면 자발적 축출을 0개 허락하는 것이고, 문서는 그런 파드가 있는 노드의 drain이 끝나지 않는다고 적는다. 복제본이 1개인 워크로드에 `minAvailable: 1`을 건 것도 같다.
- 대처: 복제본을 2개 이상 두고 한 번에 하나를 내릴 수 있는 예산을 건다. 복제본을 노드와 존에 퍼뜨린다(25 적용 3절). 문서는 건강하지 않은 파드가 drain을 막지 않게 PDB의 `unhealthyPodEvictionPolicy`를 `AlwaysAllow`로 두기를 권한다. PDB는 직접 지우기와 롤링 교체, 자원 부족 축출은 막지 못한다는 것도 기억한다(동작·원리 10절).

## 핵심 문장

- Kubernetes가 놓고 세고 지우는 단위는 파드다. 파드는 한 번만 스케줄되고, "옮겨 갔다"는 옛 파드가 지워지고 새 파드가 만들어졌다는 뜻이다.
- 워크로드 종류는 파드에게 무엇을 지켜 주느냐로 고른다. 아무 파드로나 바꿔도 되면 Deployment, 이름·순번·디스크가 따라와야 하면 StatefulSet이다.
- probe 셋은 실패했을 때의 결과가 다르다. liveness와 startup은 컨테이너를 죽이고, readiness는 트래픽만 끊는다. 적지 않으면 셋 다 Success다.
- 요청은 스케줄러에게, 한도는 커널에게 하는 말이다. 스케줄러는 사용량이 아니라 요청의 합을 본다. 실험에서 CPU 10%를 쓰는 노드에 파드를 놓지 못했고, 요청이 0인 파드는 걸러지지 않고 allocatable의 122%까지 놓였다.
- CPU가 모자라면 느려지고 메모리가 모자라면 죽는다. 노드가 모자랄 때는 요청을 넘겨 쓰는 파드가 먼저 나간다.
- 롤링 교체가 새 판의 건강을 보는 곳은 가용한 파드 수 하나이고, 그것은 readiness가 정한다. 실험에서 readiness probe가 없자 교체는 8초에 "성공"했고 처리할 수 있는 파드는 0개였다.

## 관련 주제·근거

- 선행
  - [54-container-orchestration-and-reconciliation](../54-container-orchestration-and-reconciliation/2-summary.md) — 조정 루프, 컨트롤러의 사슬, 레이블과 소유 (이 노트의 앞 편)
  - [os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md) — namespace, cgroup v2, CPU 쿼터와 throttling · [os/13-oom-and-memory-limits](../../os/13-oom-and-memory-limits/2-summary.md) — OOM killer와 메모리 한도
- 후속·연결
  - [23-deployment-strategies](../23-deployment-strategies/2-summary.md) — 롤링의 값과 판정, 카나리 · [41-autoscaling](../41-autoscaling/2-summary.md) — 요청을 기준으로 하는 HPA · [42-cold-start-and-scale-from-zero](../42-cold-start-and-scale-from-zero/2-summary.md) — startup probe와 워밍업
  - [14-graceful-shutdown](../14-graceful-shutdown/2-summary.md) — 파드가 지워질 때의 순서 · [25-high-availability-topology](../25-high-availability-topology/2-summary.md) — probe 기본값과 탐지 시간, 존 분산 · [33-hysteresis-and-flapping](../33-hysteresis-and-flapping/2-summary.md)
  - [47-server-design-antipatterns](../47-server-design-antipatterns/2-summary.md) — 깊은 헬스체크 · [50-sidecar-ambassador-and-service-mesh](../50-sidecar-ambassador-and-service-mesh/2-summary.md) — 사이드카 · [30-scheduler-and-cron-ha](../30-scheduler-and-cron-ha/2-summary.md) — 주기 작업 · [55-telemetry-pipeline-and-log-storage](../55-telemetry-pipeline-and-log-storage/2-summary.md) — 노드마다 도는 수집기
  - [22-capacity-and-load-testing](../22-capacity-and-load-testing/2-summary.md) — 요청에 적을 값을 재는 법 · [12-backpressure-and-load-shedding](../12-backpressure-and-load-shedding/2-summary.md) · [network/46-load-balancers-and-proxies](../../network/46-load-balancers-and-proxies/2-summary.md)
- 문서·소스 (모두 2026-12-23 열람. Kubernetes 문서는 website 저장소 main 가지의 원문, 소스는 v1.38.0 태그 — 최신 릴리스 v1.38.0, 2026-12-16)
  - Kubernetes 문서 "Pods" <https://kubernetes.io/docs/concepts/workloads/pods/> · "Pod Lifecycle"(Pod lifetime · Pod phase · Container restart policy · Pod conditions) <https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/> · "Init Containers" <https://kubernetes.io/docs/concepts/workloads/pods/init-containers/> · "Sidecar Containers" <https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/>
  - Kubernetes 문서 "Workloads" <https://kubernetes.io/docs/concepts/workloads/> · "Deployments"(Updating a Deployment · Rolling Update Deployment · Min Ready Seconds) <https://kubernetes.io/docs/concepts/workloads/controllers/deployment/> · "StatefulSets" <https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/> · "DaemonSet" <https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/> · "Jobs" <https://kubernetes.io/docs/concepts/workloads/controllers/job/> · "CronJob" <https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/>
  - Kubernetes 문서 "Service" <https://kubernetes.io/docs/concepts/services-networking/service/> · "EndpointSlices"(Conditions) <https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/>
  - Kubernetes 문서 "Liveness, Readiness, and Startup Probes" <https://kubernetes.io/docs/concepts/workloads/pods/probes/>
  - Kubernetes 문서 "Resource Management for Pods and Containers" <https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/> · "Pod Quality of Service Classes" <https://kubernetes.io/docs/concepts/workloads/pods/pod-qos/> · "Reserve Compute Resources for System Daemons"(Node Allocatable) <https://kubernetes.io/docs/tasks/administer-cluster/reserve-compute-resources/>
  - Kubernetes 문서 "Kubernetes Scheduler" <https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/> · "Scheduler Configuration"(Scheduling plugins) <https://kubernetes.io/docs/reference/scheduling/config/> · "Assigning Pods to Nodes" <https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/> · "Pod Priority and Preemption" <https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/>
  - Kubernetes 문서 "Node-pressure Eviction" <https://kubernetes.io/docs/concepts/scheduling-eviction/node-pressure-eviction/> · "Disruptions" <https://kubernetes.io/docs/concepts/workloads/pods/disruptions/> · "API-initiated Eviction" <https://kubernetes.io/docs/concepts/scheduling-eviction/api-eviction/> · "Specifying a Disruption Budget for your Application" <https://kubernetes.io/docs/tasks/run-application/configure-pdb/>
  - kubernetes 저장소 v1.38.0 — `pkg/controller/deployment/rolling.go`, `pkg/controller/deployment/util/deployment_util.go`(`NewRSNewReplicas`·`ResolveFenceposts`), `pkg/kubelet/cm/helpers_linux.go`(`MilliCPUToQuota`·`MilliCPUToShares`), `pkg/kubelet/qos/policy.go`, `pkg/scheduler/framework/plugins/helper/resource_fit.go`, `pkg/scheduler/framework/plugins/noderesources/least_allocated.go`·`resource_allocation.go`, `pkg/scheduler/util/pod_resources.go`(점수용 기본 요청), `pkg/kubelet/kuberuntime/kuberuntime_container_linux.go`(`memory.oom.group`), `pkg/kubelet/eviction/defaults_linux.go` <https://github.com/kubernetes/kubernetes/tree/v1.38.0>
  - Kubernetes 문서 "Kubelet Configuration (v1beta1)"(`singleProcessOOMKill`) <https://kubernetes.io/docs/reference/config-api/kubelet-config.v1beta1/> · opencontainers/cgroups `utils.go`(`ConvertCPUSharesToCgroupV2Value`, main 가지) <https://github.com/opencontainers/cgroups/blob/main/utils.go>
- 실험 목록
  - 롤링 교체의 네 경우(동작·원리 9절): `replicas` 8 · `maxSurge`·`maxUnavailable` 25% · readiness probe 있음/없음 × 새 판 정상/비정상. Python 3.12.3, Linux 7.0, 가상 시간.
  - 요청으로 거르고 점수 매기기(적용 2절): 노드 3 · 파드 14 × 2, QoS 분류, cgroup 값 환산. JDK 21.0.5 temurin, 난수 씨앗 고정.
  - 돌리지 않은 것: Kubernetes 자체(클러스터를 쓰지 않았다 — 동작과 기본값은 문서와 소스에서 옮겼다). 적용 3절의 매니페스트와 4절의 명령. 실제 cgroup에서의 throttling과 OOM kill(os/28·os/13의 실험이 있다).
