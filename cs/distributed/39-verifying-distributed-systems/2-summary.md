# distributed/39-verifying-distributed-systems — 분산 시스템의 검증: 모델 검사, 결정적 시뮬레이션, 이력으로 선형성 검사 — 정리 (힌트)

## 해결하는 문제

[07번](../07-consistency-models/2-summary.md)은 선형화를 "히스토리가 허용되는가"로 정의했고 연산 몇 개짜리 판정기를 돌렸다. [11번](../11-consensus-raft/2-summary.md)은 Raft의 안전성이 "재시작 뒤에도 `votedFor`가 남는다"는 가정 위에 선다고 적었다. 그런데 그 글들은 "내가 만든 시스템이 정말 그 약속을 지키는지 어떻게 확인하나"는 다루지 않았다. 이 글은 그 확인의 도구 셋을 다룬다. **설계를 전부 훑는 모델 검사(TLA+), 진짜 코드를 가짜 세상에서 돌리는 결정적 시뮬레이션, 돌아가는 시스템의 이력을 밖에서 판정하는 검사(Jepsen 방식)**다. 셋이 무엇을 잡고 무엇을 못 잡는지를 같은 결함 하나로 견준다. 여기서 쓴 "불변식을 먼저 적는다"는 [testing/14](../../testing/14-property-based-testing/2-summary.md)의 성질 찾기에서 이어지고, 운영 중인 시스템에 고장을 넣는 쪽은 [reliability/45](../../reliability/45-chaos-and-resilience-testing/2-summary.md)로 넘어간다.

- 분산 시스템의 결함은 "메시지 지연 + 재시작 + 재시도"처럼 드문 사건이 겹칠 때에야 드러나는 것이 많다. 보통의 테스트는 그 겹침을 만들기 어렵고, 만들어도 다시 만들기 어렵다.
- *안전성(safety)* · *활성(liveness)*: "나쁜 일은 일어나지 않는다"와 "좋은 일은 언젠가 일어난다". 정의는 [02번](../02-system-and-failure-models/2-summary.md)에 있다.
- *이력(history)*: 클라이언트가 본 연산의 시작 · 끝 · 결과의 기록. 07번의 "히스토리"와 같은 것이다.

쉬운 예: 다리를 짓는다.
- 설계도를 놓고 "이 하중 조합에서 버티는가"를 계산으로 전부 따져 본다. 설계의 잘못은 여기서 잡힌다. 용접이 설계대로 됐는지는 이 계산이 알려 주지 않는다.
- 실제 부재를 시험대에 올려 바람과 진동을 마음대로 걸어 본다. 같은 조건을 몇 번이든 다시 걸 수 있다. 시험대가 흉내 내지 못한 조건은 빠진다.
- 완공한 다리에 트럭을 올려 놓고 처짐을 잰다. 진짜 다리를 보지만 잰 날의 조건만 본다. 이상이 나오면 같은 조건을 다시 만들기 어렵다.

똑같은 구조다. 설계를 전부 훑는 것(모델 검사), 진짜 물건을 통제된 세상에서 흔드는 것(결정적 시뮬레이션), 완성품을 밖에서 재는 것(이력 검사)은 보는 대상과 놓치는 것이 서로 다르다.

실무 예:
- Amazon Web Services는 2011년부터 TLA+로 설계를 검사했다. DynamoDB의 복제와 멤버십 설계에서 모델 검사기가 찾은 결함은 가장 짧은 재현 자취가 35단계였고, 설계 리뷰 · 코드 리뷰 · 테스트를 모두 지나친 것이었다(Newcombe 외 2014).
- FoundationDB는 데이터베이스 전체를 한 스레드의 결정적 시뮬레이션 안에서 돌리며 고장을 넣는다. 논문은 이 방식으로 찾은 결함은 모두 다시 만들 수 있다고 적는다(Zhou 외 2021, 4절).
- Jepsen은 etcd 3.4.3을 시험해 키-값 연산은 strict serializable로 보이지만 잠금은 건강한 클러스터에서도 두 클라이언트가 동시에 쥘 수 있음을 이력으로 보였다(Kingsbury 2020).

## 동작·원리

### 1. 무엇을 검사하나 — 설계, 코드, 돌아가는 시스템

```text
  보는 대상            도구                     결함이 들어오는 곳
  ─────────────────────────────────────────────────────────────────────
  설계(모델)           모델 검사 (TLA+ · TLC)    알고리즘이 틀렸다
        │ 사람이 코드로 옮긴다                    ← 옮기다 틀린다
  코드                 결정적 시뮬레이션          구현이 설계와 다르다
        │ 진짜 OS · 디스크 · 네트워크에 올린다     ← 가짜 세상과 진짜가 다르다
  돌아가는 시스템      이력 검사 (Jepsen 방식)    설정 · 의존성 · 환경
```

- 세 도구는 서로를 대신하지 않는다. 아래로 갈수록 진짜에 가깝고, 훑는 범위는 좁아지며, 찾은 결함을 다시 만들기가 어려워진다.
- 셋 모두 "무엇이 옳은가"를 먼저 적어야 돈다. 모델 검사는 불변식을, 시뮬레이션은 단언과 검사기를, 이력 검사는 순차 명세(한 대짜리 모형)를 받는다.
- Newcombe 외 2014는 "무엇이 잘못될 수 있나"를 떠올리는 대신 "무엇이 옳아야 하나"를 먼저 적는 쪽이 덜 틀린다고 적는다. 사람이 떠올리지 못한 사건의 겹침을 도구가 대신 만들기 때문이다.

### 2. 모델 검사 — 설계의 상태를 전부 훑는다

TLA+는 시스템을 **상태**와 **상태를 바꾸는 행동**으로 적는 언어다. 명세 하나는 그 시스템이 할 수 있는 모든 실행(상태의 열)의 집합을 뜻한다(Newcombe 외 2014).

- *상태(state)*: 변수 전부에 값을 하나씩 매긴 것. 아래 명세에서는 노드마다의 임기 · 투표 기록 · 역할 · 받은 표다.
- *행동(action)*: "지금 상태"와 "다음 상태"의 관계식. 프라임(`'`)이 붙은 변수가 다음 상태의 값이다.
- *불변식(invariant)*: 닿을 수 있는 상태마다 참이어야 하는 식. 루프의 불변식([math/02](../../math/02-induction-and-invariants/2-summary.md))을 시스템 전체의 상태로 넓힌 것이다.
- *TLC*: TLA+ 명세를 받아 가능한 실행 전부에 걸쳐 성질을 검사하는 모델 검사기(Newcombe 외 2014).

```text
  처음 상태 ──행동──▶ 상태들 ──행동──▶ 상태들 ──▶ …      (너비 우선)
     │                  │                 │
     └ 불변식 검사       └ 검사            └ 깨진 상태를 만나면 멈추고,
                                             처음 상태에서 거기까지의 길(반례)을 보여 준다
```

- TLC는 처음 상태에서 닿는 상태를 너비 우선으로 넓혀 간다(실행 로그의 `Running breadth-first search Model-Checking`). 그래서 안전성이 깨지면 가장 짧은 반례가 나온다(TLA+ Toolbox 도움말 "TLC Options"). 다만 워커(스레드)를 여럿 쓰면 층의 경계에서 차례가 조금 섞여 가장 짧지 않을 수 있다. 3절의 결함을 40번씩 돌리자 워커 1개는 모두 여덟 상태짜리 반례를 냈고, 워커 24개는 7번이 열 상태짜리였다.
- 고장도 행동으로 적는다. "노드가 재시작한다", "메시지가 사라진다"를 행동에 넣어야 검사기가 그 사건을 다른 행동 사이사이에 끼워 본다. 넣지 않은 사건은 일어나지 않는 세상을 검사한 것이다(3절의 마지막 줄).
- Raft에는 저자가 쓴 TLA+ 명세가 있다. 그 명세의 `Restart`에는 재시작한 서버가 `currentTerm` · `votedFor` · `log`만 남기고 나머지를 잃는다는 주석이 붙어 있다(ongardie/raft.tla).

### 3. 실험: 투표 기록을 잃는 선거를 TLC로

11번의 장애 5("영속 상태를 잃은 노드가 다시 투표")를 모델로 옮겼다. 선거만 남기고 로그 복제는 뺐고, 메시지 왕복은 행동 하나로 줄였다. `PersistVote`가 거짓이면 재시작이 투표 기록을 지운다.

```tla
Grant(v, c) ==                      \* v가 후보 c에게 표를 준다
    /\ v # c
    /\ role[c] = "candidate"
    /\ \/ /\ term[c] > term[v]      \* 더 높은 임기를 보면 따라간다
          /\ term' = [term EXCEPT ![v] = term[c]]
          /\ role' = [role EXCEPT ![v] = "follower"]
          /\ votes' = [votes EXCEPT ![v] = {}, ![c] = votes[c] \cup {v}]
       \/ /\ term[c] = term[v]      \* 같은 임기면 아직 표를 안 줬을 때만
          /\ votedFor[v] = Nil
          /\ UNCHANGED <<term, role>>
          /\ votes' = [votes EXCEPT ![c] = votes[c] \cup {v}]
    /\ votedFor' = [votedFor EXCEPT ![v] = c]

Restart(s) ==
    /\ AllowRestart
    /\ role'  = [role EXCEPT ![s] = "follower"]
    /\ votes' = [votes EXCEPT ![s] = {}]
    /\ votedFor' = [votedFor EXCEPT ![s] = IF PersistVote THEN votedFor[s] ELSE Nil]
    /\ UNCHANGED term

OneLeaderPerTerm ==
    \A a, b \in Server :
        (role[a] = "leader" /\ role[b] = "leader" /\ term[a] = term[b]) => a = b
```

(실험, TLC 2026.12.31 — TLA+ 도구 v1.8.0의 `tla2tools.jar` · Java 21.0.5 Temurin · Linux 7.0, 2026-12-31)

```text
== [A] 서버 3대, MaxTerm = 2, PersistVote = FALSE  (가운데 상태의 변수 값은 줄였다)
Error: Invariant OneLeaderPerTerm is violated.
State 1: <Initial predicate>
State 2: <Timeout(s1) line 15, col 5 to line 20, col 44 of module VoteOnce>
State 3: <Timeout(s2) line 15, col 5 to line 20, col 44 of module VoteOnce>
State 4: <Grant(s3,s1) line 23, col 5 to line 33, col 45 of module VoteOnce>
State 5: <BecomeLeader(s1) line 36, col 5 to line 39, col 42 of module VoteOnce>
State 6: <Restart(s3) line 42, col 5 to line 46, col 21 of module VoteOnce>
State 7: <Grant(s3,s2) line 23, col 5 to line 33, col 45 of module VoteOnce>
State 8: <BecomeLeader(s2) line 36, col 5 to line 39, col 42 of module VoteOnce>
/\ term = (s1 :> 1 @@ s2 :> 1 @@ s3 :> 1)
/\ role = (s1 :> "leader" @@ s2 :> "leader" @@ s3 :> "follower")
/\ votedFor = (s1 :> s1 @@ s2 :> s2 @@ s3 :> s2)
/\ votes = (s1 :> {s1, s3} @@ s2 :> {s2, s3} @@ s3 :> {})
3878 states generated, 950 distinct states found, 319 states left on queue.

== PersistVote = TRUE
Model checking completed. No error has been found.
3715 states generated, 701 distinct states found, 0 states left on queue.

== PersistVote = FALSE, AllowRestart = FALSE  (재시작 행동을 뺀 모델, -deadlock)
Model checking completed. No error has been found.
784 states generated, 282 distinct states found, 0 states left on queue.
```

- 반례는 여덟 상태(일곱 걸음)다. s1과 s2가 함께 후보가 되고, s3가 s1에게 표를 준 뒤 재시작해 기록을 잃고, 같은 임기에 s2에게 또 준다. 1초도 걸리지 않았다.
- 고친 모델은 701개 상태를 모두 봤고 깨진 상태가 없었다. 이것은 "서버 3대 · 임기 2까지"의 모델에 대한 증명이다. 범위 밖은 말하지 않는다.
- 마지막 줄이 2절의 경고다. 결함이 그대로인데 재시작 행동을 빼자 282개 상태가 모두 통과했다. 검사기는 적어 준 세상만 훑는다.

### 4. 모델 검사가 치르는 값 — 상태 폭발과 "모델은 코드가 아니다"

고친 모델의 닿을 수 있는 상태 수다(같은 환경, 워커 4개. TLC가 낸 `distinct states found` 값을 표로 모았다).

```text
  서버 수 | MaxTerm = 1 | MaxTerm = 2 | MaxTerm = 3
     3    |          90 |         701 |       2,434
     4    |             |       8,521 |      51,241
     5    |             |     179,475 |   2,173,822   (17초)
     7    |             | 4분에 2,600만 개를 넘기고도 끝나지 않아 멈췄다
```

- *상태 폭발(state explosion)*: 변수와 그 값의 가짓수가 늘면 상태 수가 곱으로 는다. 서버를 3대에서 5대로 늘리자 256배가 됐다. 로그 · 메시지 큐 · 클라이언트를 더하면 더 빨리 는다.
- 그래서 작은 범위로 돌린다. 작은 범위에서도 얻는 것이 있다. 위 결함은 서버 3대 · 임기 1에서 이미 드러난다. Newcombe 외 2014도 검사기가 "충분히 큰 사례"에서 설계를 확인해 높은 확신을 줬다고 적지, 모든 크기를 증명했다고 적지 않는다.
- **모델은 코드가 아니다.** 같은 글은 "실행 코드가 검증한 설계를 바르게 구현했는지 어떻게 아느냐"는 물음에 "모른다(we don't)"고 답한다. 그래도 설계가 틀리면 코드는 거의 틀림없이 틀리므로 설계부터 맞히는 것이 첫걸음이라고 적는다.
- 검사하지 않은 성질은 지켜진다고 말할 수 없다. 같은 글의 표에는 "활성을 검사하지 않아서 활성 결함을 찾지 못했다"는 사례가 있다. 위 명세도 안전성 하나만 봤다. "리더가 결국 뽑히는가"는 보지 않았다.
- 논리 결함이 아닌 것은 대상 밖이다. 같은 글은 재시도가 부하를 키워 응답이 오래 느려지는 꼴(sustained emergent performance degradation)을 형식 명세로 다루는 법을 모른다고 적는다. 그런 꼴은 [36번](../36-distributed-incidents/2-summary.md)의 metastable failure다.

### 5. 결정적 시뮬레이션 — 진짜 코드를 가짜 세상에서

모델 검사가 "모델만 본다"는 틈을 메우려면 진짜 코드를 돌려야 한다. 진짜 코드를 돌리되 **같은 입력에 같은 실행**이 나오게 만든 것이 결정적 시뮬레이션 테스트(DST, deterministic simulation testing)다.

```text
        ┌────────────── 프로세스 하나 · 스레드 하나 ──────────────┐
        │  노드 A 코드     노드 B 코드     노드 C 코드   ← 운영과 같은 코드
        │      │               │               │
        │  ────┴───────────────┴───────────────┴────  이음매(seam)
        │   가짜 시계      가짜 네트워크      가짜 디스크
        │        └──────────── 시드 하나짜리 난수 ────────────┘
        │   지연 · 유실 · 순서 바뀜 · 분할 · 크래시 · 디스크 오류를 난수로 넣는다
        └──────────────────────────────────────────────────────────┘
        운영에서는 이음매 뒤에 진짜 시계 · 소켓 · 파일을 꽂는다
```

- 실행을 흔드는 것은 넷이다. 시계, 스레드 스케줄링, 네트워크의 타이밍, 디스크의 타이밍(Joshi 2026 "Sources of Nondeterminism"). 이 넷을 인터페이스 뒤로 밀고 테스트에서는 가짜를 꽂는다. 시계와 스케줄러를 가짜로 바꾸는 법은 [testing/10](../../testing/10-testing-time-and-concurrency/2-summary.md)의 결정적 스케줄러와 같고, 여기서는 그것을 네트워크 · 디스크 · 여러 노드로 넓힌다.
- FoundationDB의 시뮬레이터는 클러스터 전체를 한 스레드의 프로세스 안에서 결정적으로 돌린다. 네트워크 · 디스크 · 시간 · 난수 생성기가 모두 추상화돼 있고, 운영 구현은 시스템 콜을 부르는 얇은 층이다(FoundationDB 문서 "Simulation" · Zhou 외 2021, 4절).
- **시드가 곧 재현 방법이다.** TigerBeetle 문서는 시드와 Git 커밋 해시로 실패한 시뮬레이션을 그대로 다시 돌린다고 적는다. Zhou 외 2021은 로그를 더 넣어도 대체로 사건의 차례가 바뀌지 않아 정확한 재현이 보장된다고 적는다(6.2절).
- **시간을 건너뛴다.** 이산 사건 시뮬레이션은 다음 사건까지 시계를 한 번에 넘긴다. 그래서 타임아웃이 길어도 기다리지 않고, 시뮬레이션 안에서 CPU를 쓸 일이 적으면 실제 시간보다 훨씬 빨리 돈다(Zhou 외 2021 "Latency to bug discovery").
- **드문 일을 흔하게 만든다.** FoundationDB는 기계 · 랙 · 데이터센터 단위의 고장과 재부팅, 네트워크 분할과 지연, 재부팅 때 동기화되지 않은 쓰기의 손상을 넣는다. 코드 곳곳에는 "약속은 어기지 않지만 드문 행동"을 시뮬레이션이 끼워 넣을 자리를 둔다. 보통 성공하는 연산이 오류를 돌려주거나 빠른 연산이 늦어지는 식이다. 이것을 buggification이라 부른다(같은 논문 "Fault injection").
- 고장률은 높을수록 좋은 것이 아니다. 같은 논문은 고장률이 지나치면 시스템이 좁은 상태 공간에 갇히므로 분포를 조심스럽게 맞춘다고 적는다.
- 옳고 그름은 코드 안의 단언과 바깥의 검사기가 본다. TigerBeetle은 단언 수천 개를 운영에서도 켜 두고, 시뮬레이터에는 따라잡은 복제본끼리 데이터 파일이 바이트까지 같은지 보는 검사기를 따로 둔다(TigerBeetle 문서 "Assertions and Checkers").
- 코드를 고치지 못하면 한 층 아래에서 한다. 결정적 하이퍼바이저가 시스템 콜을 가로채고 시간을 가상화하고 스레드를 한 코어에서 차례로 돌리면, 고치지 않은 프로그램도 결정적으로 시험할 수 있다(Joshi 2026 "Application-Level vs. Hypervisor-Level Simulation").

### 6. 실험: 같은 결함을 시드 1,000개로

3절의 결함을 이번에는 코드로 짰다. 노드 3대, 선거 타이머, 지연(1 ~ 8틱)과 5% 유실이 있는 가짜 네트워크, 틱마다 확률로 일어나는 크래시가 한 스레드의 루프 안에서 돈다. 이 루프는 다음 사건으로 건너뛰지 않고 시계를 1틱씩 올린다. 리더는 틱마다 1/200의 확률로 스스로 물러나 선거가 되풀이되게 했다. 검사는 "임기 하나에 리더로 뽑힌 노드는 하나"다.

```java
        void restart(Node node) {
            node.up = true;
            node.role = Role.FOLLOWER;
            node.votes.clear();
            if (!persistVote) node.votedFor = -1;                                  // 결함: 투표 기록을 디스크에 남기지 않았다
            resetElectionTimer(node);
        }
```

(실험, Java 21.0.5 Temurin · Linux 7.0 · 한 스레드 · 가상 시간, 2026-12-31)

```text
== [B] 결정적 시뮬레이션: 3대 선거, 시드 1~1000, 시드마다 가상 20,000틱 (검사: 임기 하나에 리더 하나)
  투표 기록 | 틱당 크래시 확률 | 선거 타임아웃(틱) | 위반을 찾은 시드 | 찾은 시드의 틱 중앙값 | 시드당 재시작 평균
  안 남긴다     |         0.0000% |         30~60    |           0/1000 |                    - |          0.0
  안 남긴다     |         0.0001% |         30~60    |           8/1000 |                 9017 |          0.1
  안 남긴다     |         0.0100% |         30~60    |         352/1000 |                 8944 |          4.8
  안 남긴다     |         0.1000% |         30~60    |         981/1000 |                 2934 |         13.2
  안 남긴다     |         1.0000% |         30~60    |        1000/1000 |                  959 |         38.6
  남긴다       |         1.0000% |         30~60    |           0/1000 |                    - |        558.6
  처음 걸린 시드 1: 틱 3136에 임기 69의 리더가 둘 (노드 2, 노드 0)
  같은 시드를 두 번: 시드 1 → 위반 틱 3136 / 3136, 자취 해시 a728dfa5a5c2457f / a728dfa5a5c2457f
  같은 시드에 고친 코드: 위반 없음 (재시작 61번, 선거 542번)
  가상 20,000,000틱(1틱을 10 ms로 치면 55.6시간)을 실제 2.22초에 돌렸다
```

- 결함은 그대로인데 찾는 비율이 크래시 확률을 따라 0에서 1000으로 움직였다. 크래시가 없으면 한 번도 못 찾고, 틱당 0.0001%면 1,000개 가운데 8개만 찾는다. 드문 사건을 흔하게 만드는 것(5절)이 왜 필요한지가 이 표다.
- 같은 시드는 같은 틱에 같은 위반을 냈고 자취 해시도 같았다. 그 시드에 고친 코드를 돌려 "이 실행에서는 고쳐졌다"를 확인할 수 있다.
- 마지막 두 줄을 겹쳐 읽지 않는다. 고친 코드가 시드 1,000개를 통과한 것은 "이 1,000개의 실행에서 못 찾았다"이다. 3절의 701개 상태처럼 "없다"는 뜻이 아니다. 대신 여기서 돈 것은 모델이 아니라 타이머 · 재전송 · 유실 처리가 든 코드다.
- 가상 시간 덕에 2,000만 틱을 2초 남짓에 돌렸다(세 번 돌려 2.22 ~ 2.26초). 재시작 평균이 고친 코드에서 큰 것은 결함 있는 코드가 위반을 만난 틱에서 멈추기 때문이다.

### 7. 이력으로 검사 — 돌아가는 시스템을 밖에서 본다

시뮬레이션은 가짜 세상이 진짜와 같다고 믿는다. 진짜 바이너리를 진짜 OS와 네트워크에 띄우고 밖에서 보는 것이 Jepsen 방식이다.

```text
  제어 노드 ──SSH──▶ DB 노드 n1 … n5 (진짜 바이너리)
      │
      ├─ 프로세스 0 … k : 생성기가 준 연산을 클라이언트로 보낸다 ─┐
      ├─ 네메시스       : 분할 · 일시정지 · 크래시를 건다           ├─▶ 이력
      │                                                            ─┘
      └─ 끝난 뒤: 검사기가 이력을 순차 명세(모형)와 견준다 → 옳다 / 그르다 / 모른다
```

- Jepsen의 테스트는 제어 노드에서 돈다. SSH로 DB 노드들에 시스템을 깔고, 논리적으로 단일 스레드인 *프로세스* 여럿이 저마다 클라이언트를 들고 *생성기*가 만든 연산을 보낸다. 연산의 시작과 끝이 *이력*에 남는다. 그 사이 *네메시스*가 고장을 건다. 끝나면 *검사기*가 이력을 분석한다(Jepsen README "Design Overview").
- 이력의 한 줄은 넷 가운데 하나다. 시작(`invoke`), 일어났다(`ok`), 일어나지 않았다(`fail`), **모른다(`info`)** — 타임아웃이 대표다(Knossos README "Concepts").
- `info`를 받은 프로세스는 *크래시*한 것으로 치고 다시는 연산을 하지 않는다(같은 문서). 그 연산은 아직 날아가는 중일 수 있고 나중에 실행될 수 있다. 그래서 **이력이 끝날 때까지 다른 모든 연산과 겹친 것**으로 다룬다(Jepsen 튜토리얼 "Refining Tests").
- 검사기 Knossos는 겹친 연산의 가능한 차례를 뒤져 모형의 규칙을 따르는 차례가 있는지 찾는다. 답은 셋이다. 선형화 가능(`true`), 불가(`false`), 메모리가 모자라 끝내지 못함(`:unknown`)(Knossos README).
- 한 이력의 선형성 판정은 일반적으로 NP-완전이다(Gibbons–Korach의 결과 — Lowe의 논문 1절과 Athalye 2017에서 확인). 모든 경우가 그런 것은 아니다. 프로세스 수가 고정된 레지스터의 이력에는 O(n log n) 알고리즘이 있다(Lowe 1절). 튜토리얼은 탐색이 "어느 한 시점에 겹친 연산 수"에 지수적이라고 적는다. 크래시한 연산이 쌓이면 겹침이 늘고 검사 시간이 지수로 는다.
- 값을 줄이는 길 둘. 읽기처럼 상태를 바꾸지 않는 연산은 타임아웃을 `fail`로 바꿔도 된다. 그리고 키마다 따로 검사한다 — 선형화의 지역성(07번) 덕에 서로 다른 키의 연산은 따로 줄 세워도 된다(튜토리얼 "Independent keys"). Horn–Kroening 2015는 이 생각을 한 자료형 안의 연산으로 넓혀(P-compositionality) 동시 집합 구현들로 잰 실험에서 검사기가 10배 규모(one order of magnitude)로 빠르거나 메모리를 덜 썼다고 적는다.
- Wing–Gong의 탐색은 "지금 맨 앞에 올 수 있는 연산"을 하나 골라 모형에 넣어 보고 막히면 되돌아간다. 같은 "줄 세운 연산의 집합 + 모형의 상태"를 다시 만나면 건너뛰게 하면 나무 탐색이 그래프 탐색이 된다(Lowe 3절). 07번의 판정기는 앞의 것이고, 8절의 실험이 그 차이를 잰다.
- 선형성은 객체 하나의 성질이다. 여러 키를 묶는 트랜잭션의 격리는 다른 검사기가 본다. Elle은 읽은 값에서 버전의 차례가 드러나도록 연산을 골라 내고, 트랜잭션 사이의 의존 그래프에서 이상 현상을 찾는다(Kingsbury–Alvaro 2020 초록). 격리 수준과 이상 현상은 [database/14](../../database/14-isolation-levels-and-anomalies/2-summary.md)에 있다.

### 8. 실험: 타임아웃 난 쓰기를 어떻게 다루나

레지스터 하나를 주(primary)와 복제본에 둔 저장소를 시뮬레이션해 이력을 만들고 검사기에 넣었다. 검사기의 핵심은 두 줄이다.

```java
                if (operation.invoked() > earliestReturn) continue;                   // 먼저 끝난 연산을 건너뛰지 못한다
                if (!operation.isWrite() && operation.value() != registerValue) continue; // 읽기는 지금 값만 볼 수 있다
```

(실험, Java 21.0.5 Temurin · Linux 7.0 · 시드 고정, 2026-12-31)

```text
== [C-1] 손으로 만든 이력 셋 (레지스터, 처음 값 0)
  (가) 읽기 3 이 도는 동안 쓰기 3 이 타임아웃          : 모르는 연산으로 두면 선형화 가능 | 실패로 치고 빼면 선형화 불가
  (나) 쓰기 1, 쓰기 2 가 끝난 뒤 시작한 읽기가 1       : 선형화 불가
  (다) 타임아웃 난 쓰기 1 이 한참 뒤(쓰기 2 뒤)에 보임  : 모르는 연산으로 두면 선형화 가능 | 실패로 치고 빼면 선형화 불가
== [C-2] 시뮬레이션한 저장소의 이력 300개씩 (클라이언트 4 × 연산 8, 쓰기의 10%가 타임아웃)
  저장소                         | 타임아웃 다루기   | 선형화 불가 판정
  바른 저장소(주에서 읽기)             | 모르는 연산       |   0/300
  바른 저장소(주에서 읽기)             | 실패로 침        |  88/300  ← 거짓 경보
  복제본에서 읽기(지연 0~0틱)          | 모르는 연산       |   0/300
  복제본에서 읽기(지연 0~3틱)          | 모르는 연산       |   0/300
  복제본에서 읽기(지연 0~10틱)         | 모르는 연산       | 244/300
  복제본에서 읽기(지연 0~30틱)         | 모르는 연산       | 300/300
  복제본에서 읽기(지연 0~10틱)         | 모르는 연산       | 181/300  ← 클라이언트 1 × 연산 32
== [C-3] 검사의 값: 바른 저장소의 이력 끝에 '읽을 수 없는 값'의 읽기를 붙여 끝까지 훑게 했다 (클라이언트 4, 시드 20개)
  (a) 타임아웃 없음, 이력의 길이에 따라 — 훑은 상태의 중앙값
  연산 수 | 본 상태를 기억 | 기억하지 않음
       12 |             70 | 646
       20 |            139 | 11,482
       28 |            202 | 1,005,970
       36 |            260 | 5,000,000 넘음(멈춤)
  (b) 연산 36개, 쓰기가 타임아웃 나는 비율에 따라 — 본 상태를 기억하는 검사기
  쓰기의 타임아웃 % | 응답 없는 쓰기(중앙값) | 훑은 상태 중앙값 | 최댓값
                0% |                    0 |             260 |        384
               10% |                    1 |             388 |      1,873
               30% |                    5 |           1,460 |     17,850
               60% |                    9 |          11,368 |    372,301
```

- **타임아웃은 실패가 아니다**(C-1 · C-2). 바른 저장소인데도 타임아웃 난 쓰기를 "안 일어났다"로 치면 이력 300개 가운데 88개가 선형화 불가로 나왔다. 응답만 사라지고 쓰기는 들어간 경우를 다른 읽기가 봤기 때문이다. (다)처럼 한참 뒤에 효과가 보이는 것도 허용해야 한다.
- **드러나지 않은 결함은 이력에 없다**(C-2). 복제본에서 읽는 저장소는 지연이 0 ~ 3틱일 때 300개 모두 통과했다. 이 시뮬레이션에서 쓰기가 주에 들어간 뒤, 그 쓰기가 끝난 다음에 시작한 읽기가 복제본에 닿기까지는 가장 빨라도 3틱이다(응답 1틱 + 다음 틱에 시작 + 요청 1틱. 같은 틱에 끝나고 시작한 둘은 겹친 것으로 본다). 뒤처짐이 그 안이면 옛 값을 본 읽기는 모두 그 쓰기와 "겹친 연산"이다. 그 이력들은 실제로 선형화 가능하다. 검사기가 틀린 것이 아니고 결함이 관찰되지 않은 것이다. 상한을 4틱으로 올리자 13개, 8틱이면 185개가 걸렸고(위 표 밖에서 따로 돌렸다), 0 ~ 30틱으로 늘리자 300개가 모두 걸렸다. 네메시스가 하는 일이 이것이다.
- **검사의 값은 겹침에서 나온다**(C-3). 본 상태를 기억하지 않는 탐색은 연산 36개에서 500만 상태를 넘겼고, 기억하면 260이었다. 기억하는 검사기도 응답 없는 쓰기가 0개에서 9개로 늘자 중앙값이 44배, 최댓값은 970배가 됐다. 응답 없는 쓰기는 끝까지 열려 있어서 "넣을까 말까"가 뒤의 모든 자리에서 갈린다.

### 9. 셋을 나란히 — 무엇을 어느 것으로 잡나

| | 모델 검사 | 결정적 시뮬레이션 | 이력 검사 |
|---|---|---|---|
| 보는 것 | 설계를 옮긴 모델 | 운영과 같은 코드 + 가짜 환경 | 진짜 바이너리 + 진짜 환경 |
| 훑는 법 | 범위 안의 상태 전부 | 시드마다 실행 하나(무작위) | 테스트마다 실행 하나(무작위) |
| "통과"의 뜻 | 그 범위의 모델에는 없다 | 돌린 실행들에서는 못 찾았다 | 돌린 실행들에서는 못 찾았다 |
| 다시 만들기 | 반례가 짧은 자취로 나온다(워커 하나면 가장 짧다) | 시드와 커밋으로 그대로 | 어렵다(Zhou 외 2021은 Jepsen류에 결정적 재현이 없다고 적는다) |
| 잘 잡는 것 | 알고리즘의 잘못, 빠뜨린 경우 | 구현의 잘못, 드문 겹침, 복구 경로 | 설정 · 기본값 · 문서와 다른 동작 |
| 못 보는 것 | 코드 · 성능 · 적지 않은 사건 | 가짜가 흉내 내지 못한 것, 외부 의존성 | 그 실행에서 드러나지 않은 것 |
| 먼저 치르는 값 | 명세를 쓰는 법을 배운다 | 처음부터 이음매를 둔 구조 | 클러스터와 긴 실행 시간 |

- 실험 셋은 같은 종류의 결함을 다른 깊이로 잡았다. TLC는 일곱 걸음의 반례를 곧바로 줬지만 모델만 봤다. 시뮬레이션은 코드를 봤지만 고장률에 따라 0%에서 100%까지 갈렸다. 이력 검사는 약속(선형성)을 직접 봤지만 뒤처짐이 짧으면 300번을 돌려도 못 봤다.
- 사이를 메우는 방법도 있다. Amazon S3의 ShardStore는 구현의 1%쯤 되는 실행 가능한 참조 모델을 명세로 두고, 속성 기반 테스트와 상태 없는 모델 검사(stateless model checking — 프로그램에서 스레드가 끼어드는 차례를 훑는다)로 구현이 그 모델을 따르는지 본다. 논문은 완전한 형식 검증을 노리지 않는다고 밝히고, 이 방법으로 결함 16건이 운영에 닿기 전에 막혔다고 적는다(Bornholt 외 2021).

## 쓰이는 자료구조·알고리즘

- **상태 그래프의 너비 우선 탐색** — 모델 검사는 상태를 노드, 행동을 간선으로 둔 그래프를 처음 상태부터 넓혀 간다. 가장 짧은 반례가 먼저 나오는 까닭이다. [algorithm/11-bfs](../../algorithm/11-bfs/2-summary.md). 작은 프로토콜의 전수 탐색은 [25번](../25-impossibility-results/2-summary.md) 실험 A에도 있다.
- **백트래킹 + 본 상태의 기억** — 선형성 검사는 겹친 연산의 차례를 되돌아가며 찾고, "줄 세운 집합 + 모형의 상태"를 기억해 같은 곳을 다시 훑지 않는다(8절). [algorithm/13-backtracking](../../algorithm/13-backtracking/2-summary.md) · [algorithm/21-dp-basics](../../algorithm/21-dp-basics/2-summary.md)
- **NP-완전** — 한 이력의 선형성 판정(일반적인 경우). 그래서 검사기에는 "모른다"는 답이 있다. [algorithm/40-complexity-p-np](../../algorithm/40-complexity-p-np/2-summary.md)
- **이산 사건 시뮬레이션과 우선순위 큐** — 사건을 시각 차례로 꺼내고 시계를 다음 사건으로 넘긴다. [testing/10-testing-time-and-concurrency](../../testing/10-testing-time-and-concurrency/2-summary.md)
- **시드 있는 의사 난수** — 같은 시드가 같은 수열을 낸다는 성질이 재현의 바탕이다. [math/12-randomness-and-prng](../../math/12-randomness-and-prng/2-summary.md)
- **불변식** — 세 도구 모두의 입력이다. [math/02-induction-and-invariants](../../math/02-induction-and-invariants/2-summary.md) · [testing/14-property-based-testing](../../testing/14-property-based-testing/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 물음에서 도구를 고른다

| 지금의 물음 | 먼저 쓸 것 | 까닭 |
|---|---|---|
| 새 프로토콜이나 최적화가 안전한가 | 모델 검사 | 코드를 쓰기 전에 설계의 잘못을 잡는다. 반례가 짧다 |
| 구현이 재시작 · 분할 · 디스크 오류를 견디는가 | 결정적 시뮬레이션 | 코드의 복구 경로를 수없이 돌리고 실패를 다시 만든다 |
| 남이 만든 저장소가 문서의 약속을 지키는가 | 이력 검사 | 코드를 고치지 못해도 밖에서 본다 |
| 이미 있는 코드에 이음매가 없다 | 이력 검사부터, 핵심 부품만 시뮬레이션 | 시뮬레이션은 나중에 덧붙이기 어렵다(Joshi 2026 "Trade-offs") |

### 2. 옳음을 한 줄씩 적는다

1. 안전성을 식으로 적는다. "임기 하나에 리더 하나", "응답한 쓰기는 사라지지 않는다".
2. 환경이 할 수 있는 일을 적는다. 재시작, 유실, 중복, 지연, 분할. 적지 않은 사건은 검사되지 않는다(실험 A의 마지막 줄).
3. 같은 식을 세 군데에 쓴다. 모델의 불변식, 코드의 단언, 이력 검사기의 모형. Newcombe 외 2014는 형식 명세가 좋은 불변식을 찾게 해 주고 그것이 코드의 단언을 낫게 한다고 적는다.
4. 활성은 따로 적는다. 안전성만 검사한 모델과 테스트는 "아무것도 하지 않는 시스템"도 통과시킨다.

### 3. 이력을 남기는 클라이언트 — 세 갈래로 적는다

아래는 꼴을 보이는 뼈대이고 돌린 코드가 아니다.

```java
history.invoke(process, operation);
try {
    Result result = client.call(operation);           // 타임아웃이 있는 호출
    history.ok(process, operation, result);           // 일어났다
} catch (DefiniteFailure failure) {                   // 서버가 "하지 않았다"고 답했다
    history.fail(process, operation);
} catch (TimeoutException | ConnectionLost unknown) { // 됐는지 모른다
    if (operation.isReadOnly()) history.fail(process, operation);
    else { history.info(process, operation); process = nextProcessId(); }
}
```

- 타임아웃을 `fail`로 적으면 거짓 경보가 난다(실험 C-2의 88/300). `ok`로 적으면 일어나지 않은 쓰기를 일어났다고 우기게 된다.
- 쓰는 값은 서로 다르게 만든다. 같은 값을 두 번 쓰면 읽기가 어느 쓰기를 본 것인지 가리지 못해 결함이 숨을 수 있다.
- 키를 여럿으로 나누고 키마다 연산 수에 상한을 둔다(7절).

### 4. 시뮬레이션이 되는 코드의 규칙

Joshi 2026 "Strict Coding Rules"가 드는 여섯이다.

1. 시스템 시계를 직접 부르지 않는다. 시간은 가짜로 바꿀 수 있는 시계나 틱에서 온다.
2. 시드 없는 난수를 쓰지 않는다. ID도 주입받은 생성기에서 만든다.
3. 스레드와 표준 퓨처를 핵심 코드에서 직접 쓰지 않는다.
4. 네트워크와 디스크를 직접 부르지 않는다. 인터페이스를 거친다.
5. 차례가 정해지지 않은 컬렉션을 훑지 않는다(`HashMap`의 순회).
6. 이음매 너머의 스레드가 핵심 쪽의 콜백을 직접 부르지 않는다. 결과를 큐에 넣고 핵심 루프가 꺼낸다.

글은 이 규칙을 사람의 주의에 맡기지 않고 빌드에서 검사하게 하라고 적는다. 한 군데의 `System.currentTimeMillis()`가 재현을 조용히 깬다. 앞의 다섯은 정적 검사로 막고, 여섯째는 정적 검사가 보지 못하므로 "만든 스레드가 아닌 곳에서 완료하면 예외"를 던지는 실행 중 검사로 막는다.

### 5. 돌려 본다

위는 이 PC에서 돌린 것이고, 아래는 문서에서 옮겼고 돌려 보지 않았다.

```bash
# TLC: 명세와 설정 파일을 주고 검사한다. 워커 1개면 가장 짧은 반례가 나온다. -deadlock 은 "더 갈 곳 없는 상태"를 오류로 치지 않게 한다
java -cp tla2tools.jar tlc2.TLC -workers 1 -config bad3.cfg VoteOnce.tla
java -cp tla2tools.jar tlc2.TLC -deadlock -config bad3norestart.cfg VoteOnce.tla

# Knossos: EDN 이력 파일을 compare-and-set 레지스터 모형으로 검사한다 (Knossos README)
lein run --model cas-register my-file.edn
```

## 장애 시나리오와 대처

### 1. 모델은 통과했는데 운영에서 리더가 둘이다

- **현상**: 설계는 모델 검사를 통과했고 문서에도 그렇게 적혀 있다. 운영에서 같은 임기에 두 노드가 쓰기를 받았다.
- **보이는 형태**: 두 클라이언트가 서로 다른 노드에서 성공 응답을 받았고 나중에 한쪽의 쓰기가 사라져 있다.
- **원인**: 모델의 `votedFor`는 재시작 뒤에도 남지만 코드는 그것을 fsync하지 않았다. 모델 검사는 모델만 본다(4절 — "we don't"). 또는 실험 A의 마지막 줄처럼 그 사건이 모델에 아예 없었다.
- **대처**: 모델의 불변식을 코드의 단언과 시뮬레이션의 검사기로 옮긴다(적용 2). 모델이 가정한 것("재시작해도 이 값은 남는다")을 목록으로 적고 하나씩 코드의 어디가 지키는지 짚는다. 디스크에 남기는 값은 [os/24](../../os/24-fsync-and-durability/2-summary.md).

### 2. 시뮬레이션이 초록인데 고장률이 낮았다

- **현상**: 밤마다 시드 수천 개가 통과한다. 운영에서 재시작이 겹친 날 결함이 나왔다.
- **보이는 형태**: 시뮬레이션 보고서는 실패 0건이다. 운영의 사후 분석이 가리킨 경로는 시뮬레이션에서 한 번도 지나가지 않았다.
- **원인**: 고장을 운영과 비슷한 빈도로 넣었다. 실험 B에서 틱당 0.0001%의 크래시는 1,000개 가운데 8개만 결함을 찾았고, 크래시가 없으면 0개였다.
- **대처**: 고장률을 운영보다 훨씬 높이고, "이 경로를 몇 개의 실행이 지나갔나"를 센다. FoundationDB는 코드에 조건 표시를 넣어 그 조건에 닿은 실행 수를 보고, 적으면 고장 주입이나 워크로드를 더한다(Zhou 외 2021, 4절). 지나치게 높여 좁은 상태에 갇히지 않게 분포를 본다.

### 3. 같은 시드인데 다시 돌리면 통과한다

- **현상**: 실패한 시드를 받아 로컬에서 돌렸는데 재현되지 않는다.
- **보이는 형태**: 같은 시드의 두 실행에서 사건의 차례가 다르다. 실험 B의 "자취 해시"가 서로 다르게 나오는 꼴이다.
- **원인**: 결정적이지 않은 것이 핵심 코드에 섞였다. 시스템 시계, 시드 없는 난수, 다른 스레드의 콜백, 순서가 정해지지 않은 컬렉션의 순회다(적용 4). 커밋이 다른 것도 같은 결과를 낸다 — 재현은 시드와 커밋 둘로 정해진다.
- **대처**: 같은 시드를 두 번 돌려 자취가 같은지 보는 테스트를 둔다. 규칙을 빌드에서 검사한다. 이런 비결정은 [testing/09](../../testing/09-flaky-tests/2-summary.md)의 flaky 테스트와 뿌리가 같다.

### 4. 가짜 세상이 진짜보다 착했다

- **현상**: 시뮬레이션과 모델을 모두 통과한 시스템이 특정 파일 시스템이나 커널에서 데이터를 잃었다.
- **보이는 형태**: 재부팅 뒤 "썼다고 응답한" 데이터가 없다. 시뮬레이션에서는 같은 시나리오가 통과한다.
- **원인**: 가짜 디스크가 진짜보다 강한 약속을 했다. Zhou 외 2021은 한계로, 시뮬레이션이 Flow로 짜지 않은 코드와 외부 의존성을 시험하지 못하고, 운영체제의 실제 약속이 믿은 것보다 약해서 생긴 결함이 여럿 있었다고 적는다. 성능 문제도 안정적으로 잡지 못한다.
- **대처**: 진짜 환경에서 도는 검사를 한 겹 둔다 — 이력 검사와 운영의 고장 주입([reliability/45](../../reliability/45-chaos-and-resilience-testing/2-summary.md)). 운영에서 처음 본 결함은 먼저 시뮬레이션이 그것을 재현하게 고친 뒤에 잡는다(같은 논문 6.2절).

### 5. 타임아웃을 실패로 적어 바른 시스템을 틀렸다고 한다

- **현상**: 이력 검사가 "선형화 불가"를 냈다. 따라가 보니 읽힌 값은 타임아웃 난 쓰기의 값이었다.
- **보이는 형태**: 검사기가 "아무도 쓴 적 없는 값을 읽었다"고 보고한다. 저장소의 로그에는 그 쓰기가 정상으로 적용돼 있다.
- **원인**: 클라이언트가 타임아웃을 `fail`로 적었다. 요청은 닿았고 응답만 사라졌다. 실험 C-2에서 바른 저장소의 이력 300개 가운데 88개가 이렇게 틀렸다.
- **대처**: 됐는지 모르는 연산은 `info`로 적고 그 프로세스는 버린다(적용 3). 반대로 서버가 확실히 거절한 것만 `fail`로 적는다. 타임아웃 뒤의 재시도가 왜 같은 문제를 낳는지는 [03번](../03-partial-failure-and-timeouts/2-summary.md).

### 6. 검사기가 끝나지 않는다

- **현상**: 테스트는 10분에 끝났는데 이력 검사가 몇 시간째 돌거나 메모리가 모자라 `:unknown`을 낸다.
- **보이는 형태**: 분할을 오래 건 실행일수록 검사가 길다. 결과가 "옳다"도 "그르다"도 아니다.
- **원인**: 타임아웃 난 연산이 쌓여 이력의 끝에서는 수십 개가 겹쳐 있다. 탐색은 겹친 연산 수에 지수적이다(7절). 실험 C-3에서 응답 없는 쓰기 9개가 훑은 상태의 최댓값을 384에서 372,301로 올렸다.
- **대처**: 읽기의 타임아웃은 `fail`로 바꾼다. 키를 나누고 키마다 연산 수를 묶는다. 클라이언트 타임아웃을 넉넉히 잡아 `info`를 줄인다. `:unknown`을 통과로 세지 않는다.

## 핵심 문장

- 검증의 도구는 보는 대상으로 갈린다. 모델 검사는 설계를, 결정적 시뮬레이션은 코드를, 이력 검사는 돌아가는 시스템을 본다. 아래로 갈수록 진짜에 가깝고 훑는 범위는 좁다.
- 모델 검사는 범위 안의 상태를 전부 훑어 짧은 반례를 준다. 통과는 "그 크기의 그 모델"에 대한 것이고, 모델에 적지 않은 사건과 코드는 보지 않는다.
- 결정적 시뮬레이션은 시계 · 스케줄링 · 네트워크 · 디스크를 가짜로 바꿔 한 스레드에서 돌린다. 시드가 재현이고, 드문 고장을 흔하게 넣어야 찾는다.
- 이력 검사는 클라이언트가 본 것만으로 약속을 판정한다. 됐는지 모르는 연산은 실패가 아니고, 끝까지 열린 채로 두어야 한다. 그 값으로 검사 시간이 지수로 는다.
- 무작위로 도는 둘의 "통과"는 "못 찾았다"이다. 드러나지 않은 결함은 이력에 없다.
- 셋 모두 "무엇이 옳은가"를 식으로 적는 데서 시작한다. 같은 불변식을 모델 · 단언 · 검사기에 쓴다.

## 관련 주제·근거

- 선행
  - [07-consistency-models](../07-consistency-models/2-summary.md) — 히스토리, 선형화의 정의, 작은 판정기
  - [11-consensus-raft](../11-consensus-raft/2-summary.md) — 영속 상태 셋과 장애 5(실험 A · B의 결함)
  - [testing/14-property-based-testing](../../testing/14-property-based-testing/2-summary.md) — 성질 · 생성기 · 모델 기반 테스트
- 후속·연결
  - [02-system-and-failure-models](../02-system-and-failure-models/2-summary.md) — 안전성과 활성 · [03-partial-failure-and-timeouts](../03-partial-failure-and-timeouts/2-summary.md) — 타임아웃은 "모른다"
  - [testing/10-testing-time-and-concurrency](../../testing/10-testing-time-and-concurrency/2-summary.md) — 가짜 시계와 결정적 스케줄러 · [testing/09-flaky-tests](../../testing/09-flaky-tests/2-summary.md)
  - [reliability/45-chaos-and-resilience-testing](../../reliability/45-chaos-and-resilience-testing/2-summary.md) — 운영 환경의 고장 주입 · [testing/19-testing-in-production](../../testing/19-testing-in-production/2-summary.md)
  - [25-impossibility-results](../25-impossibility-results/2-summary.md) — 작은 프로토콜의 전수 탐색 · [12-coordination-and-fencing](../12-coordination-and-fencing/2-summary.md) — 잠금이 안전하지 않은 까닭 · [36-distributed-incidents](../36-distributed-incidents/2-summary.md)
  - [database/14-isolation-levels-and-anomalies](../../database/14-isolation-levels-and-anomalies/2-summary.md) — 트랜잭션 쪽의 검사 대상 · [math/02-induction-and-invariants](../../math/02-induction-and-invariants/2-summary.md)
- 논문·원저자의 글
  - Newcombe, Rath, Zhang, Munteanu, Brooker, Deardeuff, "Use of Formal Methods at Amazon Web Services"(2014-09-29 판) — TLA+를 고른 까닭 · 시스템별 표 · DynamoDB의 35단계 · "we don't" · 형식 명세가 맞지 않는 곳 <https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf>
  - Lamport, "My TLA+ Home Page"(2025-10-13 고침) — TLA+가 무엇인가 <https://lamport.azurewebsites.net/tla/tla.html>
  - TLA+ Toolbox 도움말 "TLC Options" — 너비 우선 탐색과 가장 짧은 반례 · `TLCTrace.java`의 주석(워커가 여럿이면 "대략" 너비 우선이다) <https://github.com/tlaplus/tlaplus/blob/master/toolbox/org.lamport.tla.toolbox.doc/html/model/tlc-options-page.html>
  - Ongaro, `raft.tla`(2014) — Raft의 TLA+ 명세, `Restart`의 주석 <https://github.com/ongardie/raft.tla>
  - Zhou 외, "FoundationDB: A Distributed Unbundled Transactional Key Value Store", SIGMOD 2021 — 4절(시뮬레이터 · 검사 · 고장 주입 · buggification · 한계) · 6.2절 · 7절(모델 검사 · Jepsen과의 비교) <https://www.foundationdb.org/files/fdb-paper.pdf>
  - Joshi, "Deterministic Simulation Testing"(2026-11-17, martinfowler.com) — 비결정의 네 원천 · 여섯 규칙 · 응용 수준과 하이퍼바이저 수준 <https://martinfowler.com/articles/deterministic-simulation-testing.html>
  - Kingsbury, "Jepsen: etcd 3.4.3"(2020-01-30) — 레지스터 · 잠금 시험과 결과 <https://jepsen.io/analyses/etcd-3.4.3>
  - Athalye, "Testing Distributed Systems for Linearizability"(2017-06-04) — NP-완전의 증명 스케치 · Porcupine <https://anishathalye.com/testing-distributed-systems-for-linearizability/>
  - Lowe, "Testing for Linearizability"(Concurrency and Computation: Practice and Experience) — Gibbons–Korach의 결과 · Wing–Gong 탐색과 그래프 탐색 <https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabiltyTesting/paper.pdf>
  - Horn, Kroening, "Faster linearizability checking via P-compositionality", arXiv:1504.00204 — 초록 <https://arxiv.org/abs/1504.00204>
  - Kingsbury, Alvaro, "Elle: Inferring Isolation Anomalies from Experimental Observations", arXiv:2003.10554 — 초록 <https://arxiv.org/abs/2003.10554>
  - Bornholt 외, "Using Lightweight Formal Methods to Validate a Key-Value Storage Node in Amazon S3", SOSP 2021 — 초록 · 1절 <https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3>
- 도구 문서(2026-12-31에 받아 확인)
  - Jepsen README "Design Overview" · 튜토리얼 `04-checker.md` · `05-nemesis.md` · `06-refining.md`(main 가지. 받은 날 태그 목록의 맨 위는 v0.3.17) <https://github.com/jepsen-io/jepsen>
  - Knossos README "Concepts"(연산의 네 종류 · 크래시한 프로세스 · 답 셋 · 명령) <https://github.com/jepsen-io/knossos>
  - FoundationDB 8.0.1 문서 "Simulation and Testing" <https://apple.github.io/foundationdb/testing.html>
  - TigerBeetle 문서 `docs/internals/vopr.md`(main 가지) <https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/internals/vopr.md>
  - TLA+ 도구 v1.8.0(릴리스 API로 2026-12-31 게시 확인)의 `tla2tools.jar` <https://github.com/tlaplus/tlaplus/releases/tag/v1.8.0>
  - MIT 6.5840 Spring 2026 일정 — LEC 8 "Consistency and Linearizability" · LEC 15 "Verification of distributed systems" <https://pdos.csail.mit.edu/6.824/schedule.html>
- 실험 목록
  - `VoteOnce.tla`(TLC 2026.12.31, Java 21.0.5 Temurin, Linux 7.0): [A] 투표 기록을 잃는 선거의 반례, 고친 모델, 재시작 행동을 뺀 모델, 서버 수와 MaxTerm에 따른 상태 수. 반례와 상태 수는 워커 1개로 두 번 돌려 같았다. 반례의 길이는 워커 1 · 4 · 24개로 40번씩 더 돌려 셌다(1개와 4개는 모두 여덟 상태, 24개는 7번이 열 상태). 7대의 실행은 4분에서 멈췄다
  - `VerifyDist.java`(Java 21.0.5 Temurin, 한 파일, 한 스레드): [B] 3대 선거의 결정적 시뮬레이션 — 크래시 확률별 위반을 찾은 시드 수, 같은 시드의 재현, [C-1] 손으로 만든 이력 셋, [C-2] 시뮬레이션한 저장소의 이력 300개씩의 판정(지연 상한 4 ~ 8틱은 상한만 바꿔 따로 돌렸다), [C-3] 검사기가 훑은 상태 수. 두 번 돌려 실행 시간 한 줄 말고는 글자까지 같았다
  - 돌리지 않은 것: Jepsen · Knossos · Porcupine · FoundationDB · TigerBeetle 자체(문서와 논문에서 옮겼다). 실험의 저장소와 선거는 이 글을 위해 짠 작은 모형이다
