# distributed/37-membership-gossip-and-failure-detection — 멤버십·가십·장애 감지: 누가 살아 있는지를 여럿이 함께 아는 법 — 정리 (힌트)

## 해결하는 문제

[02번](../02-system-and-failure-models/2-summary.md)은 한 노드가 다른 한 노드를 볼 때 느린 것과 죽은 것을 구분하지 못한다는 데까지 갔고, [03번](../03-partial-failure-and-timeouts/2-summary.md)은 그 판단을 타임아웃으로 내리는 법을 다뤘다. 이 글은 그 판단을 **노드 수백 대가 서로에 대해** 내리고, 그 결과를 모두가 알게 하는 법을 다룬다. 여기서 만든 "살아 있는 노드의 목록"을 [09번](../09-quorums/2-summary.md)의 정족수 저장소가 요청을 보낼 곳을 고르는 데 쓰고, [10번](../10-leader-election/2-summary.md)의 리더 선출은 같은 문제를 더 강한 보장으로 다시 푼다.

- *멤버십(membership)*: 지금 이 무리에 속해 있고 고장 나지 않은 노드가 누구인지. 노드마다 자기 메모리에 이 목록을 들고 있고, 가입·떠남·고장이 생기면 목록이 바뀐다(SWIM 1절).
- *멤버십 프로토콜*: 그 목록을 노드마다 최신으로 유지해 주는 규약. 중앙 서버 없이 노드끼리 주고받는 방식을 이 글에서 다룬다.

쉬운 예: 동아리 회원 300명이 "지금 활동 중인 사람" 명단을 각자 수첩에 적어 둔다.
- 총무 한 명에게 모두가 매일 출석 문자를 보내면 총무가 바쁘고, 총무가 아프면 명단이 멈춘다.
- 모두가 모두에게 매일 문자를 보내면 하루 문자가 300 × 299통이다(예시).
- 각자 하루에 한 명에게만 안부를 묻고, 그때 "누구는 요즘 안 보이더라"는 소식을 함께 전하면 문자는 하루 수백 통이고 소식은 한두 주면 다 돈다(아래 4절 · 7절 실험에서 비슷한 크기의 무리가 6 ~ 18라운드였다). 대신 수첩마다 내용이 잠깐씩 다르다.

똑같은 구조다. 누가 누구를 확인하는가(감지), 확인한 결과를 어떻게 나머지에게 알리는가(전파), 수첩끼리 내용이 달라도 되는가(일치의 정도) — 세 가지를 정해야 한다.

실무 예:
- Cassandra는 읽기·쓰기를 어느 복제본으로 보낼지 정하려고 살아 있는 노드를 알아야 하고, 이 정보를 가십으로 나눈다(Cassandra 문서 "Cluster Membership and Failure Detection").
- Consul 에이전트는 데이터센터 안의 모든 노드와 LAN 가십 풀을 이뤄 멤버십을 나누고 장애 감지를 클러스터 전체에 나눠 맡긴다(Consul 문서 "Gossip").
- Redis Cluster는 마스터가 죽었다고 판단되면 레플리카를 승격한다. 그 판단을 노드들이 주고받는 하트비트 패킷으로 모은다(Redis Cluster 명세 "Failure detection").

## 동작·원리

### 1. 두 가지 일 — 감지와 전파

멤버십 프로토콜이 하는 일은 둘로 나뉜다(SWIM 1절).

```text
  ① 장애 감지(failure detection)        ② 전파(dissemination)
     "저 노드가 응답하지 않는다"            "그 사실(가입·떠남·고장)을 나머지에게 알린다"
     한 노드가 알아챈다                     모두가 알게 된다
```

감지의 품질은 네 가지로 잰다(SWIM 2절).

| 성질 | 뜻 |
|---|---|
| 강한 완전성(strong completeness) | 죽은 멤버는 고장 나지 않은 모든 멤버에게 결국 감지된다 |
| 감지 속도 | 고장부터 누군가 처음 감지할 때까지의 시간 |
| 정확성(accuracy) | 살아 있는 멤버를 죽었다고 하는 오탐의 비율 |
| 메시지 부하 | 프로토콜이 만드는 초당 바이트 |

- 비동기 네트워크에서는 "오탐이 없음"과 "강한 완전성"을 둘 다 갖는 감지기를 만들 수 없다(SWIM 2절이 Chandra–Toueg 1996을 들어 적는다. 감지기의 등급은 [25번](../25-impossibility-results/2-summary.md)).
- 그래서 실제 프로토콜은 완전성을 지키고 오탐을 낮추는 쪽을 고른다. 응용이 목록을 최신으로 유지하려면 죽은 노드가 빠지는 것이 먼저이기 때문이다(SWIM 2절).

### 2. 모두가 모두에게 하트비트 — 부하가 n²으로 는다

가장 단순한 방법은 감지와 전파를 한 메시지로 하는 것이다. 모든 멤버가 주기마다 하트비트를 나머지 모두에게 보내고, 몇 주기 동안 하트비트가 오지 않은 멤버를 죽었다고 본다(SWIM 2절).

```text
  모두 → 모두              중앙 서버로                  링
   A ⇄ B                   A ↘                        A → B
   ⇅ ✕ ⇅                   B → S (한곳에 몰림)          ↑   ↓
   C ⇄ D                   C ↗                        D ← C
  주기당 n(n−1)통          서버가 병목·단일 장애점       동시 고장 때 감지 시간을 알 수 없음
```

- 모두에게 보내면 주기당 메시지가 n(n−1)통이다. 100대면 9,900통, 1,000대면 999,000통이다(직접 계산). SWIM 논문은 이 방식의 네트워크 부하가 무리 크기의 제곱으로 는다고 적는다.
- 중앙 서버 한 대로 모으면 그 서버에 부하가 몰린다. 링을 따라 옆 노드만 확인하면 여러 대가 함께 죽었을 때 감지 시간을 예측할 수 없다(SWIM 1절).
- 원인은 감지와 전파를 한데 묶은 데 있다. 고장은 드문데, "아무 일 없다"는 소식을 매 주기 모두에게 보내고 있다. 둘을 떼면 멤버십이 바뀌었을 때(가입·떠남·고장)만 전파하면 된다(SWIM 1절).

Redis Cluster는 이 비용을 문서에 그대로 적어 둔다. 노드는 평소 초마다 무작위 몇 대에만 ping을 보내지만, `NODE_TIMEOUT`의 절반 동안 소식이 없던 노드에는 따로 ping을 보낸다. 100대에 `NODE_TIMEOUT` 60초면 노드 하나가 30초마다 99통, 클러스터 전체로 초당 330통이다(Redis Cluster 명세 "Heartbeat and gossip messages").

### 3. 가십 — 소식을 무작위 상대에게 넘긴다

- *가십(gossip, epidemic)*: 소식을 가진 노드가 주기마다 무작위로 고른 상대 몇에게 그 소식을 넘기는 전파 방식. 사회에서 소문이 돌거나 전염병이 퍼지는 모양과 같아서 이렇게 부른다(SWIM 4.1절).

Xerox의 Clearinghouse 팀은 복제 데이터베이스의 갱신을 퍼뜨리는 방법 셋을 견줬다(Demers 외 1987).

| 방법 | 하는 일 | 약점 |
|---|---|---|
| direct mail | 갱신이 생긴 곳이 나머지 모두에게 바로 보낸다 | 보내는 쪽이 전체 목록을 모르거나 메시지가 유실되면 빠지는 곳이 생긴다 |
| anti-entropy | 주기마다 무작위 상대 하나와 전체 내용을 견줘 차이를 없앤다 | 확실하지만 전체를 견주므로 비싸서 자주 못 돈다 |
| rumor mongering | 새 갱신을 받은 곳이 한동안 무작위 상대에게 그 갱신만 넘긴다 | 싸서 자주 돌 수 있지만, 모든 곳에 닿지 못할 확률이 조금 남는다 |

- anti-entropy에는 미는 쪽(push), 당기는 쪽(pull), 둘 다(push-pull)가 있다. 한 곳에서 시작한 갱신이 모두에게 닿는 데 걸리는 기대 주기 수는 무리 크기의 로그에 비례하고, push의 경우 큰 n에서 log₂(n) + ln(n) + O(1)이다(Demers 외 1.3절).
- 논문은 rumor mongering을 anti-entropy로 받쳐야 모든 곳에 닿는 것이 보장된다고 적는다(Demers 외 3절). 싼 방법으로 퍼뜨리고 확실한 방법으로 빠진 곳을 메우는 짜임이다. 정족수 저장소의 anti-entropy는 [09번](../09-quorums/2-summary.md)에서 다뤘다.

가십으로 하트비트를 나르는 감지기가 먼저 나왔다(van Renesse 외 1998).

```text
  노드마다 표:  멤버 | 하트비트 카운터 | 그 카운터가 마지막으로 오른 내 시각
  T_gossip 마다: 내 카운터 +1 → 무작위 상대 하나에게 표 전체를 보낸다
  받은 쪽:      멤버마다 더 큰 카운터를 고른다(max로 병합)
  T_fail 동안 카운터가 오르지 않은 멤버 → 고장으로 본다
```

- 한 노드가 직접 듣지 못해도 다른 노드를 거쳐 카운터가 온다. 그래서 적은 비율의 메시지 유실이나 지연은 오탐으로 이어지지 않는다(van Renesse 외 1절).
- 대가는 크기다. 메시지 하나가 멤버 수만큼 길고, 감지 시간은 O(n log n)으로 는다(van Renesse 외 1절). SWIM 논문은 이 방식도 요구되는 감지 시간을 맞추려면 부하가 제곱으로 는다고 본다(SWIM 2절).
- Cassandra가 이 계열이다. 노드는 1초마다 자기 하트비트 버전을 올리고 무작위 노드 하나와 가십 상태를 주고받는다. 상태에는 (generation, version) 쌍이 붙어 있어 옛 상태를 버릴 수 있다. 하트비트가 도착한 간격으로 노드마다 φ accrual 감지기가 UP·DOWN을 정한다(Cassandra 문서 "Gossip"·"Ring Membership and Failure Detection". φ accrual은 [02번](../02-system-and-failure-models/2-summary.md) 실험 B).

### 4. 실험: 가십은 몇 라운드에 다 퍼지나

한 노드만 아는 소식을, 라운드마다 "아는 노드가 무작위 상대에게 민다"로 퍼뜨린다. 모두가 알 때까지의 라운드 수를 200회 평균으로 쟀다.

(실험, Java 21.0.5 Temurin 시뮬레이션 · 시드 고정 · Linux 7.0, 2026-12-31)

```text
== [A] 한 노드가 아는 소식을 모두가 알 때까지의 라운드 수 (라운드마다 아는 노드가 무작위 상대에게 민다, 200회 평균)
       n | 상대 1명 | log2(n)+ln(n) | 상대 3명
     100 |     12.5 |          11.2 |      5.7
    1000 |     18.2 |          16.9 |      8.2
   10000 |     23.7 |          22.5 |     10.6
  100000 |     29.4 |          28.1 |     13.1
```

- 노드가 1,000배 늘어도(100 → 100,000) 라운드는 12.5에서 29.4로 2.4배만 늘었다. 논문의 식 log₂(n) + ln(n)과는 네 줄 모두 1.2~1.3 차이였다(식의 O(1) 항).
- 상대를 3명으로 늘리면 라운드가 절반 아래로 줄고, 라운드당 메시지는 3배가 된다. 가십의 조절 값은 이 둘(주기와 상대 수)이다.
- 앞쪽 라운드에서는 아는 노드가 두 배씩 늘고, 뒤쪽에서는 이미 아는 노드에게 또 보내는 일이 많아진다. log₂(n)이 앞쪽, ln(n)이 뒤쪽 몫이다.

### 5. SWIM — 하트비트 대신 probe, 전파는 probe에 얹는다

SWIM(Scalable Weakly-consistent Infection-style Process Group Membership, Das 외 2002)은 감지와 전파를 뗐다. 감지는 하트비트를 기다리지 않고 **물어본다**.

```text
  프로토콜 주기 T′ 하나 (Mi의 시계로)

  Mi ── ping ──────────────▶ Mj          ① 목록에서 하나(Mj)를 골라 ping
  Mi ◀───────────── ack ──── Mj             ack가 오면 이번 주기는 끝

      (타임아웃까지 ack가 없으면)
  Mi ── ping-req(Mj) ──▶ 다른 멤버 k명    ② k명에게 "Mj를 대신 찔러 달라"
              k명 ── ping ──▶ Mj
              k명 ◀── ack ─── Mj
  Mi ◀── ack 전달 ───── k명               ③ 하나라도 돌아오면 Mj는 살아 있다

      (주기 끝까지 아무 ack도 없으면)  → Mj를 고장으로 본다
```

- *probe*: 상대가 살아 있는지 알아보려고 보내는 확인 메시지. 여기서는 ping이다.
- *간접 probe*: 내가 못 닿은 상대를 다른 멤버가 대신 찔러 보는 것. Mi와 Mj 사이의 길만 막힌 경우를 걸러 낸다(SWIM 3.1절).
- ping이 제때 답을 받는 동안 멤버 하나가 주기마다 보내는 것은 ping 하나와 (받은 ping에 대한) ack뿐이다. 자기가 대상으로 뽑히는 것도 기대값으로 주기에 한 번이다. 메시지 크기도 무리 크기와 무관하다. 그래서 멤버당 부하가 무리 크기에 따라 변하지 않는다(SWIM 3.1절). 논문의 실험에서 55대까지 멤버당 주기당 메시지는 평균 2.0 근처였다(SWIM 5.1절).
- 어떤 멤버가 죽은 뒤 **누군가 처음** 알아챌 때까지의 기대 시간도 무리 크기와 무관하다. 멤버가 늘면 뽑는 쪽도 같이 늘어서, 한 멤버가 한 주기에 누군가의 대상으로 뽑힐 확률은 n이 커져도 1 − e^(−q_f)로 수렴한다(q_f는 살아 있는 비율). 그래서 기대 시간은 T′ · 1/(1 − e^(−q_f)) 이하이고(SWIM 3.1절), 거의 다 살아 있으면 e/(e−1) ≈ 1.58주기다(SWIM 그림 3(a)의 해석선).
- 주기 T′는 왕복 시간 추정의 세 배 이상이어야 한다(SWIM 3.1절). ack를 기다리는 타임아웃은 왕복 시간의 평균이나 99퍼센타일 같은 추정으로 정한다.

전파는 따로 메시지를 만들지 않는다. "누가 가입했다·의심된다·죽었다"는 소식을 ping · ping-req · ack에 얹어 보낸다(piggyback). 이것이 감염 방식(infection-style) 전파다(SWIM 4.1절).

- 소식 하나는 멤버마다 최대 λ·log n번 얹는다. 덜 보낸 소식을 먼저 얹는다. 그렇게 λ·log n 주기가 지나면 소식을 받는 멤버 수의 기대값이 n − n^(−(2λ−2))에 가까워진다(SWIM 4.1절). 논문의 실험은 3⌈log(N+1)⌉번을 썼다(SWIM 5절).
- probe 대상을 무작위로만 고르면 죽은 멤버가 오랫동안 한 번도 뽑히지 않을 수 있다. 그래서 목록을 섞어 놓고 차례로 돌며, 한 바퀴가 끝나면 다시 섞는다. 그러면 목록이 n_i개일 때 같은 대상을 다시 뽑기까지 최대 2·n_i − 1주기다(SWIM 4.3절).

### 6. 의심과 incarnation — 틀린 판정을 되돌릴 시간

기본 SWIM에서는 probe 한 번이 실패하면 그 멤버가 무리에서 빠진다. 패킷 몇 개를 잃었거나 잠깐 바빴던 멀쩡한 멤버에게는 지나친 벌이다. 그래서 고장으로 보기 전에 **의심** 단계를 둔다(SWIM 4.2절).

```text
            probe 실패                    의심 시간 만료
   Alive ───────────────▶ Suspect ───────────────────▶ Confirm(고장 확정)
     ▲                       │
     └───────────────────────┘
       당사자가 incarnation을 올린 Alive를 퍼뜨림(반박)
```

- *incarnation 번호*: 멤버마다 하나씩 있는 번호. 가입할 때 0이고, **그 멤버 자신만** 올릴 수 있다. 자기가 의심받고 있다는 소식을 들으면 번호를 하나 올린 Alive를 퍼뜨린다(SWIM 4.2절).
- 의심받는 멤버는 목록에 남아 있고 probe 대상으로도 계속 뽑힌다.
- 같은 멤버에 대한 소식이 여럿 돌 때 무엇이 무엇을 덮는지는 번호로 정한다(SWIM 4.2절).

| 새로 받은 소식 | 덮을 수 있는 것 |
|---|---|
| Alive, inc = i | Suspect inc = j (i > j) · Alive inc = j (i > j) |
| Suspect, inc = i | Suspect inc = j (i > j) · Alive inc = j (i ≥ j) |
| Confirm | 어떤 inc의 Alive · Suspect든 |

- 같은 번호에서는 Suspect가 Alive를 덮는다. 그래서 다른 멤버가 "내가 보니 살아 있더라"고 해도 의심이 풀리지 않고, 당사자가 번호를 올려야 풀린다. 번호가 같으면 그 Alive가 의심보다 먼저 나온 옛 소식인지 뒤에 나온 새 소식인지 받는 쪽이 가릴 수 없다. 번호는 당사자가 의심 소식을 들은 뒤에만 오르므로, 번호가 오른 Alive는 그 의심보다 뒤에 나온 소식이다.
- SWIM 4.2절의 앞쪽에는 의심받는 멤버에게 ping이 닿은 다른 멤버도 Alive를 퍼뜨려 의심을 푼다는 설명이 있다. 그러나 그 멤버는 번호를 올릴 수 없어서 위 표대로면 그 Alive는 의심을 덮지 못한다. Lifeguard 논문도 실제로는 당사자가 Alive를 내야 반박이 된다고 적는다(Lifeguard 논문 III절). 이 글은 표를 따른다.
- 의심 시간은 맞바꿈이다. 길면 반박이 닿을 시간이 생겨 오탐이 줄고, 진짜 고장을 확정하는 시간이 그만큼 늦어진다. 오탐을 줄일 뿐 없애지는 못한다(SWIM 4.2절).

### 7. 실험: 간접 probe · 의심 시간과 거짓 확정

위 규칙을 그대로 옮긴 시뮬레이션이다. 한 틱이 한 주기이고, 메시지마다 독립으로 유실된다. 소식은 멤버마다 3·⌈log₁₀(n+1)⌉번, 메시지 하나에 6개까지 얹는다(6개는 SWIM 5절의 값). 덮는 규칙은 6절의 표다.

```java
        boolean overrides = switch (u.state()) {
            case ALIVE -> cur != DEAD && u.inc() > curInc;
            case SUSPECT -> cur != DEAD && (u.inc() > curInc || (cur == ALIVE && u.inc() == curInc));
            default -> cur != DEAD;                             // confirm 은 alive · suspect 를 모두 덮는다
        };
```

먼저 **죽은 노드가 하나도 없는** 100대를 600주기 돌려, 유실만으로 살아 있는 노드가 몇이나 고장으로 확정되는지 봤다.

(실험, Java 21.0.5 Temurin 시뮬레이션 · 시드 고정 · Linux 7.0, 2026-12-31)

```text
== [B] 죽은 노드가 없는 100대, 600주기: 메시지 유실만으로 생긴 거짓 확정
  유실 | 방식            | 거짓 확정된 노드 | 끝의 평균 목록 크기 | 노드당 주기당 메시지 | 만료 때 반박이 늦음 / 의심을 못 들음
    1% | 직접 probe만      |              100 |                 1.0 |                 0.39 | 0 / 0
    1% | + 간접 probe k=3 |                0 |               100.0 |                 2.23 | 0 / 0
    1% | + 의심 3주기       |                0 |               100.0 |                 2.23 | 0 / 0
    1% | + 의심 9주기       |                0 |               100.0 |                 2.23 | 0 / 0
    1% | + 의심 18주기      |                0 |               100.0 |                 2.23 | 0 / 0
    5% | 직접 probe만      |              100 |                 1.0 |                 0.20 | 0 / 0
    5% | + 간접 probe k=3 |               36 |                64.6 |                 3.03 | 0 / 0
    5% | + 의심 3주기       |               42 |                58.6 |                 3.03 | 434 / 8
    5% | + 의심 9주기       |                0 |               100.0 |                 3.01 | 0 / 0
    5% | + 의심 18주기      |                0 |               100.0 |                 3.01 | 0 / 0
   10% | 직접 probe만      |              100 |                 1.0 |                 0.16 | 0 / 0
   10% | + 간접 probe k=3 |              100 |                 2.0 |                 1.82 | 0 / 0
   10% | + 의심 3주기       |              100 |                 1.8 |                 2.02 | 685 / 92
   10% | + 의심 9주기       |              100 |                 3.2 |                 3.27 | 307 / 32
   10% | + 의심 18주기      |               98 |                 5.9 |                 3.80 | 215 / 19
  (비교) 모두가 모두에게 하트비트: 노드당 주기당 메시지 99.00
```

- 직접 probe만 쓰면 유실 1%에서도 100대가 모두 서로를 지웠다. ping과 ack 둘 중 하나만 잃어도 실패라서 probe 한 번의 실패 확률이 약 2%이고(1 − 0.99², 직접 계산), 600주기 동안 누구나 한 번은 걸린다.
- 간접 probe를 더하면 유실 1%에서 거짓 확정이 0이 됐다. 유실 5%에서는 36대가 지워졌다. 간접 경로는 메시지 넷이 모두 닿아야 해서, 유실이 커지면 세 경로가 함께 실패하는 일이 생긴다.
- 의심 3주기는 의심이 없는 것과 차이가 없었다(42대). 살아 있는 노드에 대한 의심 시계가 만료된 442번 가운데 434번은, 당사자가 이미 번호를 올렸는데 그 Alive가 의심한 노드에 닿기 전에 시계가 끝난 경우였다. 의심 시간은 소식이 당사자에게 갔다가 반박이 돌아오는 시간보다 길어야 한다.
- 의심 9주기부터는 유실 5%에서 거짓 확정이 0이다. 0이 보장되는 것은 아니다. 시드를 넷 더 바꿔 돌리면 의심 9주기에서 0 · 0 · 1 · 1대였다(간접 probe만은 25 ~ 43대, 의심 3주기는 24 ~ 40대). 유실 10%에서는 18주기로도 98대가 지워졌다. 의심이 주기마다 새로 생기는데 소식을 얹을 자리와 횟수는 정해져 있어서, 반박이 제때 닿지 못한 것이 대부분이다(만료 215번 대 19번). 이 조건의 결과이고, 값을 바꾸면 달라진다.
- 메시지는 어느 줄에서도 노드당 주기당 4통 아래였다. 모두에게 하트비트를 보내면 99통이다.

다음은 한 대를 실제로 죽이고 감지와 전파에 걸린 시간을 쟀다.

```text
== [C] 유실 1%, 10주기에 한 대 크래시: 첫 감지 · 모두가 죽음으로 확정할 때까지(주기, 100회 평균)
     n | 방식            | 첫 감지(의심 또는 확정) | 모두 확정 | 그 사이 거짓 확정
    50 | 간접 probe만    |                    1.4 |       6.7 | 0
    50 | + 의심 9주기     |                    1.4 |      12.6 | 0
   200 | 간접 probe만    |                    1.5 |       6.0 | 0
   200 | + 의심 9주기     |                    1.5 |      13.4 | 0
   800 | 간접 probe만    |                    1.5 |       7.3 | 3
   800 | + 의심 9주기     |                    1.5 |      14.4 | 0
```

- 첫 감지는 50대든 800대든 1.4~1.5주기였다. 논문의 해석값 e/(e−1) ≈ 1.58과 가깝다.
- 모두가 확정하기까지는 50대 6.7, 200대 6.0, 800대 7.3주기였다. 무리가 16배가 돼도 한 주기 남짓 안에서 움직였다.
- 의심을 두면 모두 확정이 5.9~7.4주기 늦어졌다. 의심 시간(9주기)이 오탐을 줄이는 대신 진짜 고장의 확정을 늦춘다는 맞바꿈이 숫자로 보인다. 의심이 없는 800대에서는 100회 가운데 거짓 확정이 3건 나왔다.

### 8. 내 쪽이 느린 것일 수도 있다 — 적응형 감지

고정된 값은 두 방향으로 틀린다. 평소 지연이 들쭉날쭉한 상대에게는 너무 짧고, 조용한 망에서는 쓸데없이 길다. 두 가지 적응이 쓰인다.

- **상대의 분포에 맞춘다**: φ accrual 감지기는 하트비트 도착 간격의 분포로 의심 정도를 연속값으로 낸다. 정의와 고정 타임아웃과의 비교 실험은 [02번](../02-system-and-failure-models/2-summary.md)에 있다. Cassandra는 이 값이 `phi_convict_threshold`(주석의 기본값 8)를 넘으면 그 노드를 DOWN으로 본다(`conf/cassandra.yaml`).
- **나 자신의 상태에 맞춘다**: SWIM은 probe를 보내는 쪽이 패킷을 제때 처리할 만큼 멀쩡하다고 가정한다(Serf 문서 "Lifeguard Enhancements"). 보내는 쪽이 CPU나 네트워크에 쫓겨 ack를 늦게 처리하면, 멀쩡한 상대를 의심하게 된다. 의심 단계가 있어도 반박을 제때 처리하지 못하면 소용이 없다(Lifeguard 논문 IV절).

HashiCorp의 Lifeguard(Dadgar 외 2018)는 SWIM에 세 가지를 더했다. memberlist 라이브러리에 들어 있고, 그 위의 Consul · Nomad가 쓴다(Lifeguard 논문 I절). Serf는 0.8에서 넣었다(Serf 문서 "Lifeguard Enhancements").

| 부품 | 하는 일 |
|---|---|
| Local Health Aware Probe | 자기 건강 점수(LHM, 0~S의 포화 카운터)를 둔다. probe 성공에 −1, 실패 · 자기에 대한 의심을 반박함 · 와야 할 nack가 안 옴에 +1. probe 간격과 타임아웃을 (LHM + 1)배로 늘린다 |
| Local Health Aware Suspicion | 의심 시간을 긴 값(Max)에서 시작해, 다른 멤버들의 독립된 의심이 들어올수록 짧은 값(Min)으로 줄인다 |
| Buddy System | 의심받는 당사자에게 가는 메시지에 그 의심 소식을 먼저 얹는다. 반박이 빨리 시작된다 |

- *nack*: ping-req를 받은 멤버가 대상에게서 ack를 못 받았을 때 요청한 쪽에 돌려주는 "나는 받았고 대신 찔러 봤다"는 답. 대상이 죽었어도 nack는 와야 하므로, nack까지 오지 않으면 내 쪽이 느린 것일 수 있다. 타임아웃의 80% 시점까지 ack를 못 받으면 보낸다(Lifeguard 논문 IV절 각주 5).
- 논문의 측정에서 Lifeguard를 모두 켜면 멀쩡한 노드에서 생긴 오탐이 SWIM의 2% 아래로 줄었다(50배 넘게). 중앙값 감지 시간은 그대로였다(Lifeguard 논문 V-F절, α = 5 · β = 6일 때).

### 9. 약한 멤버십과 강한 멤버십

가십 멤버십은 **약하게 일관된** 목록을 준다. 같은 순간에 노드마다 목록이 다를 수 있고, 결국 같아진다는 것만 기대한다(SWIM 1절 "weakly-consistent"). memberlist도 자신을 "eventually consistent but converges quickly on average"라고 적는다(memberlist README).

| | 약한 멤버십(가십) | 강한 멤버십(합의) |
|---|---|---|
| 목록 | 노드마다 다를 수 있다 | 모두가 같은 순서로 같은 변경을 본다 |
| 규모 | 수천 대까지(Lifeguard 논문은 한 무리 6,000대 넘는 배포를 든다) | 합의 멤버는 몇 대. 나머지는 그 서비스의 클라이언트 |
| 분할 때 | 양쪽 다 계속 돈다. 서로를 죽었다고 본다 | 과반이 없는 쪽은 멈춘다 |
| 예 | SWIM · memberlist · Cassandra 가십 | Raft 멤버십 변경([11번](../11-consensus-raft/2-summary.md)) · ZooKeeper 임시 노드([12번](../12-coordination-and-fencing/2-summary.md)) |

- 노드마다 답이 달라도 되는 일(요청을 보낼 곳 고르기, 힌트 남기기, 부하 나누기)은 약한 멤버십으로 충분하다. 틀려도 요청 하나가 느려지거나 다시 시도될 뿐이다.
- 한 순간에 하나뿐이어야 하는 것(리더, 락의 주인, 샤드의 주인)은 약한 멤버십으로 정하면 안 된다. 두 노드가 서로 다른 목록을 보고 각자 "내가 주인"이라고 판단할 수 있다([10번](../10-leader-election/2-summary.md)).
- Redis Cluster는 그 사이에 있다. 노드가 혼자 내린 판단은 `PFAIL`이고, 마스터 과반이 `NODE_TIMEOUT`의 두 배 안에 같은 신고를 해야 `FAIL`로 올라가 페일오버가 시작된다. 다만 문서 스스로 이 합의가 약하다고 적는다. 서로 다른 시각에 모은 신고를 세는 것이지, 어느 한 순간에 과반이 동의했음을 보장하지 않는다(Redis Cluster 명세 "Failure detection").
- Cassandra는 UP·DOWN 판단을 가십으로 퍼뜨리지 않는다. 노드마다 따로 내리는 판단이다. 그리고 운영자가 명령하기 전에는 노드를 가십 상태에서 빼지 않는다. 잠깐 죽은 노드 때문에 데이터를 옮기지 않으려는 선택이다(Cassandra 문서 "Ring Membership and Failure Detection").

## 쓰이는 자료구조·알고리즘

- **전염 모델** — 감염자 수 x가 dx/dt = β·x·(n − x)를 따른다고 보면 x = n / (1 + (n−1)·e^(−βnt))로, 앞에서는 지수로 늘고 끝에서 느려진다(SWIM 4.1절이 Bailey 1975를 인용). 실험 A의 전파도 앞에서 빠르고 끝에서 느려지는 같은 꼴이다.
- **incarnation 번호 = 멤버마다의 논리 시계** — 당사자만 올리는 단조 증가 번호로 옛 소식과 새 소식을 가린다. Cassandra의 (generation, version)도 같은 구실이다. [05-logical-clocks](../05-logical-clocks/2-summary.md)
- **max 병합** — 가십 하트비트는 멤버마다 더 큰 카운터를 고른다. 순서를 바꿔 합쳐도 결과가 같은 병합이다. [24-conflict-resolution-and-crdt](../24-conflict-resolution-and-crdt/2-summary.md)
- **섞은 목록의 라운드로빈** — probe 대상을 차례로 돌아 최악 감지 시간에 상한을 둔다(SWIM 4.3절).
- **전송 횟수를 센 버퍼** — 소식마다 몇 번 얹었는지를 세고, 덜 보낸 것부터 얹고, 한도에 닿으면 버린다(SWIM 4.1절).
- **φ accrual의 링 버퍼** — 최근 도착 간격 표본. Cassandra `FailureDetector`의 `SAMPLE_SIZE`는 1000이다. [02-system-and-failure-models](../02-system-and-failure-models/2-summary.md)
- **anti-entropy** — 전체 상태를 주기적으로 맞추는 뒷받침. 저장소 데이터에는 Merkle 트리를 쓴다. [09-quorums](../09-quorums/2-summary.md) · [data-structure/27-merkle-tree](../../data-structure/27-merkle-tree/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 목록을 무엇에 쓰는지부터 정한다

| 쓰는 곳 | 목록이 틀리면 | 필요한 멤버십 |
|---|---|---|
| 요청을 보낼 노드 고르기 · 서비스 디스커버리 | 죽은 노드에 한 번 보내고 실패 → 재시도 | 약한 멤버십 |
| 복제본이 죽었을 때 힌트 남기기 | 힌트가 필요 없이 쌓이거나 늦게 쌓임 | 약한 멤버십 |
| 리더 · 락 · 샤드의 주인 정하기 | 주인이 둘 | 강한 멤버십 + 펜싱 토큰([12번](../12-coordination-and-fencing/2-summary.md)) |
| 죽은 노드의 데이터를 다른 노드로 옮기기 | 잠깐 느렸던 노드 때문에 대량 이동 | 사람의 명령이나 긴 유예 |

### 2. 값을 고른다 — 감지 시간을 먼저 계산한다

memberlist v0.7.0의 기본값이다(`config.go`의 `DefaultLANConfig` · `DefaultWANConfig`).

| 설정 | LAN | WAN | 뜻 |
|---|---|---|---|
| `ProbeInterval` | 1초 | 5초 | 프로토콜 주기 |
| `ProbeTimeout` | 500ms | 3초 | ack를 기다리는 시간. 주석은 망 RTT의 99퍼센타일로 두라고 한다 |
| `IndirectChecks` | 3 | 3 | 간접 probe를 부탁할 노드 수(k) |
| `SuspicionMult` | 4 | 6 | 의심 시간의 배수 |
| `SuspicionMaxTimeoutMult` | 6 | 6 | 의심 시간 상한의 배수 |
| `RetransmitMult` | 4 | 4 | 소식을 얹는 횟수의 배수 |
| `GossipInterval` / `GossipNodes` | 200ms / 3 | 500ms / 4 | probe에 얹지 못한 소식을 따로 보내는 주기와 상대 수 |
| `PushPullInterval` | 30초 | 60초 | TCP로 전체 상태를 맞추는 주기(anti-entropy) |
| `AwarenessMaxMultiplier` | 8 | 8 | 자기 건강 점수가 probe 간격 · 타임아웃을 늘리는 배수의 상한. 코드에서 점수는 0 ~ 7이고 배수는 점수 + 1이다(`awareness.go`) |

- 의심 시간의 하한은 `SuspicionMult × max(1, log10(n)) × ProbeInterval`이고 상한은 그 `SuspicionMaxTimeoutMult`배다(`util.go`의 `suspicionTimeout`, `state.go`).
- 100대 LAN이면 하한 4 × 2 × 1초 = 8초, 상한 48초다(직접 계산). 죽은 노드가 목록에서 빠지기까지는 "probe에 뽑힐 때까지 + 의심 시간 + 전파"이므로 어림으로 10초 안팎에서 수십 초다.
- 같은 식으로 10,000대는 하한 16초 · 상한 96초다(직접 계산). `config.go`의 주석은 10,000대에서 상한이 120초라고 적어 코드와 다르다. log10(10,001)을 5로 올림하면 4 × 5 × 6 = 120초가 되지만(직접 계산), 지금 코드는 올림하지 않는다. 여기서는 코드를 기준으로 삼았다.
- SWIM과 다른 점 셋: 주기적인 전체 상태 맞춤(TCP), probe와 따로 도는 가십 층, 죽은 노드의 상태를 한동안 보관(Serf 문서 "SWIM Modifications").

Redis Cluster는 값 하나로 정한다. `cluster-node-timeout`의 기본값은 15000ms이고(`redis.conf` 8.12.2), 노드가 그 시간 동안 닿지 않으면 `PFAIL`이 된다. 문서는 이 값이 망의 왕복 시간보다 충분히 커야 한다고 적는다.

### 3. 지금 목록이 어떤지 본다

아래 명령은 문서에서 옮겼고 이 PC에서 돌려 보지 않았다.

```bash
# Consul: 에이전트가 아는 멤버와 상태(alive · left · failed)
consul members
consul members -wan          # 서버에서 WAN 풀의 멤버

# Cassandra: 노드마다의 가십 상태(generation · heartbeat 등)와 UP/DOWN
nodetool gossipinfo
nodetool status

# Redis Cluster: 노드 목록과 플래그(fail? = PFAIL, fail = FAIL)
redis-cli cluster nodes
```

- 약한 멤버십의 목록은 **물어본 그 노드의 생각**이다. 두 노드에서 같은 명령을 쳐서 결과가 다르면 이상한 것이 아니라 아직 수렴 중이거나 둘 사이가 끊긴 것이다. 장애 때는 여러 노드에서 본다.
- Consul은 `failed` 상태의 노드를 한동안 목록에 남긴다. 고장이 실은 분할일 수 있어서 다시 붙기를 시도하기 때문이다(Consul 문서 "Members").

### 4. 가입과 떠남을 설계한다

- **가입**: 새 노드는 기존 멤버 하나 이상의 주소를 알아야 한다. Serf는 그 멤버와 TCP로 전체 상태를 맞춘 뒤 자기 존재를 가십으로 알린다(Serf 문서 "SWIM Protocol Overview"). Cassandra는 그 주소를 씨앗(seed) 노드로 설정하고, 앞 단계에서 씨앗과 가십하지 않았으면 씨앗 하나와도 주고받는다(Cassandra 문서 "Gossip"). 무리가 씨앗의 일부하고만 가십하며 갈라지는 것을 막으려는 것이다(`Gossiper.java` 주석).
- **떠남**: 스스로 내려가는 노드는 떠난다는 뜻(leave intent)을 먼저 퍼뜨린다. 가십 층은 떠남과 고장을 구분하지 않으므로, 이 메시지가 있어야 위층이 "고장이 아니라 떠났다"를 안다(Serf 문서 "Serf-Specific Messages"). 배포 때 이 절차를 건너뛰면 재배포마다 고장 경보가 뜬다.

## 장애 시나리오와 대처

### 1. 바쁜 노드 하나가 멀쩡한 노드들을 죽었다고 퍼뜨린다

- **현상**: 노드 몇 대의 상태가 failed와 alive를 오간다(flapping). 실제로 죽은 노드는 없다.
- **보이는 형태**: 서비스 디스커버리에서 인스턴스가 빠졌다 들어온다. 고장 경보가 울렸다 꺼진다. 페일오버나 데이터 재배치가 되풀이된다.
- **원인**: CPU나 네트워크가 포화된 노드는 ack와 반박(Alive)을 제때 처리하지 못한다. 그 노드가 낸 의심은 반박이 와도 늦게 읽혀 확정된다. Lifeguard 논문의 측정에서는 100대 가운데 과부하 노드가 한 대만 있어도 오탐이 생겼고, 4대면 멀쩡한 노드에서 수백 건이 생겼다(Lifeguard 논문 II절 그림 1).
- **대처**: 자기 상태를 반영하는 감지기를 쓴다(Lifeguard는 memberlist에 들어 있고 따로 설정이 없다 — Serf 문서 "Lifeguard Enhancements"). 가십 에이전트에 CPU를 보장한다. 오탐이 곧바로 비싼 동작(데이터 이동)을 부르지 않게 유예를 둔다.

### 2. 잘못된 소식 하나가 전체로 퍼진다

- **현상**: 많은 서버가 가십에 시간을 거의 다 쓰고 요청을 처리하지 못한다.
- **보이는 형태**: 전 지역에서 오류율이 급등한다. 부하를 줄여도 회복되지 않는다.
- **원인**: 2008년 7월 20일 Amazon S3 장애다. 한 비트가 뒤집힌 메시지 몇 개가 여전히 읽을 수는 있지만 내용이 틀린 상태로 들어왔다. 객체 데이터에는 MD5 체크섬을 쓰고 있었지만 이 내부 상태 정보에는 같은 보호가 없어서, 걸러지지 않은 채 가십으로 전체에 퍼졌다. 복구하려고 서버 사이 통신을 모두 끊고 상태를 지운 뒤 다시 켰다(AWS "Amazon S3 Availability Event: July 20, 2008").
- **대처**: AWS가 적은 조치는 넷이다. 전체 상태 복구 시간 단축, 고장 난 서버에 대한 가십의 양 줄이기, 가십 비율과 실패의 모니터링 · 경보, 상태 메시지에 체크섬. 가십은 좋은 소식과 틀린 소식을 같은 속도로 퍼뜨리므로 받는 쪽에서 검증한다.

### 3. 죽은 노드가 목록에 다시 나타난다

- **현상**: 지운 노드가 얼마 뒤 다시 멤버로 보인다.
- **보이는 형태**: 없는 주소로 요청이 가서 타임아웃이 난다. 목록 크기가 실제보다 크다.
- **원인**: 노드 A가 B를 고장으로 보고 바로 잊었는데, 아직 B를 지우지 않은 다른 노드의 가십이 뒤늦게 온다. A는 B를 처음 보는 멤버로 여기고 다시 넣는다(van Renesse 외 2절).
- **대처**: 고장으로 본 뒤에도 한동안 기록을 남긴다. van Renesse 외는 지우는 시각 T_cleanup을 2 × T_fail로 둔다. Serf도 죽은 노드의 상태를 일정 시간 보관하고, 스스로 떠난 노드는 `tombstone_timeout`(기본 24시간) 동안 기억한다(Serf 설정 문서).

### 4. 분할이 풀렸는데 무리가 둘로 남는다

- **현상**: 네트워크가 회복됐는데 양쪽이 서로를 failed로 본다.
- **보이는 형태**: 어느 노드에서 보느냐에 따라 멤버 수가 다르다.
- **원인**: 분할 동안 양쪽이 상대편을 모두 고장으로 확정했다. 고장으로 확정한 노드에는 probe도 가십도 보내지 않으면 다시 만날 길이 없다.
- **대처**: 죽었다고 본 노드에도 다시 연락하는 길을 둔다. memberlist는 죽은 지 `GossipToTheDeadTime`(LAN 30초) 안의 노드에는 가십을 계속 보낸다. Serf는 failed 노드에 `reconnect_interval`(기본 30초)마다 다시 붙기를 시도하고 `reconnect_timeout`(기본 24시간)이 지나면 지운다(Serf 설정 문서). Cassandra는 그 주기의 가십이 씨앗 노드에 닿지 않았으면 일정한 확률로 씨앗 노드에도 가십해 갈라진 무리가 다시 만나게 한다(`Gossiper.java`의 `maybeGossipToSeed`).

### 5. 약한 멤버십으로 주인을 정해 주인이 둘이 된다

- **현상**: 같은 작업을 두 노드가 동시에 한다.
- **보이는 형태**: 중복 실행, 같은 키에 대한 엇갈린 쓰기.
- **원인**: "목록에서 이름이 가장 앞선 노드가 리더" 같은 규칙을 가십 목록 위에 얹었다. 두 노드의 목록이 다른 순간에 둘 다 자기가 맨 앞이라고 본다.
- **대처**: 하나뿐이어야 하는 것은 합의로 정하고([10번](../10-leader-election/2-summary.md) · [11번](../11-consensus-raft/2-summary.md)), 결과를 쓰는 쪽에서 펜싱 토큰으로 막는다([12번](../12-coordination-and-fencing/2-summary.md)). 가십 목록은 "누구에게 물어볼까"에만 쓴다.

### 6. 의심 시간이 전파보다 짧아 멀쩡한 노드가 줄줄이 빠진다

- **현상**: 패킷 유실이 늘자 멤버 수가 계속 준다.
- **보이는 형태**: 목록이 노드마다 다르고 점점 작아진다. 빠진 노드의 프로세스는 살아 있다.
- **원인**: 의심 소식이 당사자에게 닿고 반박이 돌아오는 데 걸리는 시간보다 의심 시간이 짧다. 실험 B에서 유실 5% · 의심 3주기일 때 의심 시계 만료 442번 중 434번이 이 경우였다.
- **대처**: 의심 시간을 전파 시간(log n에 비례)에 맞춰 늘린다. memberlist의 식이 log10(n)을 곱하는 까닭이다. 가십 주기를 probe 주기보다 짧게 둬 전파를 빠르게 한다. 유실 자체를 고친다 — 실험 B의 유실 10%에서는 의심 18주기로도 98대가 지워졌다. 더 늘려 돌리면 120주기에서 20대, 300주기에서 2대로 줄지만, 진짜 고장의 확정도 그만큼 늦어진다.

## 핵심 문장

- 멤버십 프로토콜은 감지와 전파 두 일을 한다. 둘을 한 메시지(모두에게 하트비트)로 하면 부하가 n²으로 늘고, 떼면 멤버십이 바뀌었을 때만 전파하면 된다.
- 가십은 소식을 무작위 상대에게 넘겨 log n 라운드에 모두에게 닿게 한다. 주기마다 고르는 상대 수와 메시지 크기를 묶어 두면 노드당 부하는 무리 크기와 무관하고, 대가는 노드마다 목록이 잠깐 다르다는 것이다.
- SWIM은 하트비트를 기다리지 않고 probe로 묻는다. 직접 실패하면 다른 멤버 k명에게 대신 묻게 해서, 내 쪽 길만 막힌 경우를 걸러 낸다.
- 의심 단계와 incarnation 번호는 틀린 판정을 당사자가 되돌릴 시간을 준다. 의심 시간은 오탐과 확정 지연의 맞바꿈이고, 전파 시간보다 짧으면 쓸모가 없다.
- 감지기는 상대뿐 아니라 자기 자신도 의심해야 한다. 바쁜 노드가 낸 판정이 오탐의 큰 몫이다.
- 가십 멤버십은 약하게 일관된다. 요청 보낼 곳 고르기에는 충분하고, 하나뿐이어야 하는 주인을 정하는 데는 쓰지 못한다.

## 관련 주제·근거

- 선행
  - [02-system-and-failure-models](../02-system-and-failure-models/2-summary.md) — 느린 것과 죽은 것, φ accrual 감지기와 실험
  - [03-partial-failure-and-timeouts](../03-partial-failure-and-timeouts/2-summary.md) — 타임아웃을 분포로 고르기
- 후속·연결
  - [10-leader-election](../10-leader-election/2-summary.md) — 하나뿐인 리더는 과반과 임기로
  - [11-consensus-raft](../11-consensus-raft/2-summary.md) — 합의로 바꾸는 멤버십 · [12-coordination-and-fencing](../12-coordination-and-fencing/2-summary.md) — 조정 서비스의 세션과 펜싱 토큰
  - [09-quorums](../09-quorums/2-summary.md) — 살아 있는 복제본 고르기, hinted handoff, anti-entropy
  - [25-impossibility-results](../25-impossibility-results/2-summary.md) — 장애 감지기의 등급과 FLP
  - [05-logical-clocks](../05-logical-clocks/2-summary.md) · [24-conflict-resolution-and-crdt](../24-conflict-resolution-and-crdt/2-summary.md) · [18-consumer-failure-handling](../18-consumer-failure-handling/2-summary.md)(컨슈머 그룹의 하트비트와 세션 타임아웃)
- 논문
  - Das, Gupta, Motivala, "SWIM: Scalable Weakly-consistent Infection-style Process Group Membership Protocol", 2002(받은 PDF의 작성 연도. 실린 학회는 확인하지 않았다) — 1절(두 기능의 분리), 2절(네 성질 · 하트비트의 부하), 3.1절(probe · 기대 감지 시간), 4.1절(감염 방식 전파 · λ log n), 4.2절(의심 · incarnation · 덮는 규칙), 4.3절(라운드로빈 · 2n−1), 5절(K = 1 · 주기 2초 · 3⌈log(N+1)⌉ · 메시지 2.0 · 유실 10% 실험) <https://www.cs.cornell.edu/projects/Quicksilver/public_pdfs/SWIM.pdf>
  - Demers 외, "Epidemic Algorithms for Replicated Database Maintenance", PODC 1987(Xerox PARC CSL-89-1로 재간행한 판을 읽었다) — direct mail · anti-entropy · rumor mongering, push의 log₂(n) + ln(n) + O(1) <https://bitsavers.org/pdf/xerox/parc/techReports/CSL-89-1_Epidemic_Algorithms_for_Replicated_Database_Maintenance.pdf>
  - van Renesse, Minsky, Hayden, "A Gossip-Style Failure Detection Service", 1998 — 하트비트 카운터 표 · T_fail · T_cleanup = 2 × T_fail · 감지 시간 O(n log n) <https://www.cs.cornell.edu/home/rvr/papers/GossipFD.pdf>
  - Dadgar, Phillips, Currey, "Lifeguard: Local Health Awareness for More Accurate Failure Detection", arXiv:1707.00788v2, 2018 — II절(과부하 노드와 오탐), III절(반박은 당사자의 Alive로), IV절(LHM · nack · 의심 시간 · Buddy System), V절(오탐 50배 넘게 감소) <https://arxiv.org/abs/1707.00788>
- 제품 문서·소스(2026-12-31에 받아 확인)
  - hashicorp/memberlist v0.7.0(2026-09-16) — `config.go`(기본값), `util.go`(`suspicionTimeout` · `retransmitLimit`), `state.go`, `awareness.go`, README <https://github.com/hashicorp/memberlist/tree/v0.7.0>
  - Serf 문서 "Gossip Protocol"(SWIM과 다른 점 · Lifeguard · leave intent), 설정 문서(`reconnect_interval` · `reconnect_timeout` · `tombstone_timeout`) <https://github.com/hashicorp/serf/tree/master/docs>
  - Consul 문서 "Gossip"(LAN · WAN 풀), "consul members" <https://developer.hashicorp.com/consul/docs/concept/gossip>
  - Apache Cassandra 문서 "Dynamo" 절의 "Cluster Membership and Failure Detection" <https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html> · 소스 trunk의 `gms/Gossiper.java`(`intervalInMillis = 1000` · 씨앗 가십 주석), `gms/FailureDetector.java`(`SAMPLE_SIZE = 1000`), `conf/cassandra.yaml`(`phi_convict_threshold: 8` 주석) · nodetool `gossipinfo` · `status`
  - Redis Cluster 명세 "Heartbeat and gossip messages" · "Failure detection" <https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/> · `redis.conf` 8.12.2(`cluster-node-timeout 15000`) · `CLUSTER NODES` 명령 문서
  - AWS, "Amazon S3 Availability Event: July 20, 2008" — 원래 주소 `status.aws.amazon.com/s3-20080720.html`은 지금 404라서 Internet Archive의 보존본으로 읽었다 <https://web.archive.org/web/2020/http://status.aws.amazon.com/s3-20080720.html>
- 실험 목록
  - `Membership.java`(Java 21.0.5 Temurin, 한 파일, 시드 고정, 두 번 돌려 출력이 같음을 확인): [A] push 가십의 전파 라운드 수(n = 100 ~ 100,000, 200회 평균), [B] 죽은 노드 없는 100대 · 600주기에서 유실 1 · 5 · 10%와 다섯 방식의 거짓 확정, [C] 한 대 크래시 뒤 첫 감지와 모두 확정까지의 주기(n = 50 · 200 · 800, 100회 평균)
  - 덧붙여 돌린 것(같은 코드): [B]의 유실 5 · 10%를 시드 넷으로 더, 의심 시간을 300주기까지 늘려서
  - 돌리지 않은 것: Consul · Cassandra · Redis Cluster 실제 클러스터와 적용 3절의 진단 명령(문서에서 옮겼다)
