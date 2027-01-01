# testing/24-testing-async-and-event-driven-systems — 비동기 · 이벤트 구동 시스템의 테스트: 언제 끝났는지 모르는 코드와 두 번 · 뒤바뀌어 오는 메시지 — 정리 (힌트)

## 해결하는 문제

이 주제는 [10 시간 · 동시성 테스트](../10-testing-time-and-concurrency/2-summary.md)에서 이어진다(읽는 자리: 10 뒤). 10은 한 프로세스 안의 시계와 스레드 순서를 테스트가 통제하는 법을 다뤘고, [08](../08-integration-tests-real-dependencies/2-summary.md)은 실제 브로커를 테스트에 띄우는 법을, [distributed/17](../../distributed/17-queues-logs-and-delivery-semantics/2-summary.md)은 브로커가 메시지를 몇 번, 어떤 순서로 전달하는지를 다뤘다. 그 사이가 빈다. 메시지를 **받아서 처리하는 코드**(소비자)를 어떻게 테스트하나. 여기서는 셋을 다룬다 — 소비자를 어느 층에서 잘라 테스트하나, 끝난 시점을 모르는 처리를 어떻게 기다려 확인하나, 브로커가 낼 수 있는 중복과 순서 바뀜을 어떻게 테스트에 넣나. 뒤로는 메시지의 꼴을 지키는 [13 계약 테스트](../13-contract-testing/2-summary.md)와 소비자의 실패 처리인 [distributed/18](../../distributed/18-consumer-failure-handling/2-summary.md)로 넘어간다.

```text
  동기 호출                              메시지로 넘긴 일
  result = service.pay(order)            broker.send(OrderPaid)   ← 여기서 돌아온다
  assert result == OK                    assert points == 10      ← 소비자는 아직 처리 전일 수 있다
  (돌아온 때 = 끝난 때)                    (돌아온 때 ≠ 끝난 때)

  테스트가 넣는 것                         운영에서 브로커가 내는 것
  e1 → e2 → e3  (한 번씩, 차례대로)        e1 → e2 → e1 → e3   (다시 전달)
                                          e1 → e3 → e2        (순서 바뀜)
```

- 문제는 셋이다. 테스트는 처리가 **언제 끝났는지** 모른다. "중복은 아무것도 바꾸지 않는다"처럼 **일어나지 않은 일**을 확인해야 한다. 그리고 테스트가 넣는 메시지는 한 번씩 차례대로인데 운영의 브로커는 그렇게만 주지 않는다.

쉬운 예: 편지다.
- 우체통에 편지를 넣자마자 답장함을 열어 보면 비어 있다. 답장이 오지 않은 것인지 아직 안 온 것인지 알 수 없다. 같은 편지가 두 통 올 수도 있고, 나중에 부친 편지가 먼저 올 수도 있다.

똑같은 구조다.\
편지를 넣는 것이 발행, 답장함을 여는 것이 단언, 두 통과 뒤바뀜이 재전달과 순서 바뀜이다.

실무 예:
- 주문 이벤트를 받아 포인트를 적립하는 소비자의 테스트가 `Thread.sleep(2000)` 뒤에 단언한다([09](../09-flaky-tests/2-summary.md)의 비동기 대기).
- "같은 이벤트가 두 번 와도 한 번만 적립한다"는 테스트가 초록인데 운영에서 두 번 적립된다.
- 배송 완료까지 반영된 주문의 상태가 재전달된 결제 이벤트 하나로 "결제됨"으로 되돌아간다.

## 동작·원리

### 1. 소비자를 어디서 잘라 테스트하나 — 세 층

```text
  [브로커] ──▶ [어댑터: 꺼내기 · 역직렬화 · 확인(ack) · 재시도] ──▶ [핸들러: 업무 판단] ──▶ [DB]
     └──────── ③ 실제 브로커 ─────────┘
               └──── ② 메모리 안의 대역 ────┘
                                              └── ① 핸들러를 직접 부른다 ──┘
```

| 층 | 진짜인 것 | 테스트가 정할 수 있는 것 | 보지 못하는 것 |
|---|---|---|---|
| ① 핸들러를 직접 부른다 | 업무 판단 | 메시지의 내용 · 횟수 · 차례를 전부. 호출이 돌아오면 끝난 것이다 | 직렬화, 확인과 커밋의 순서, 설정 |
| ② 메모리 안의 대역 | ① + 어댑터의 일부 | 넣는 차례와 시계. 대역마다 다르다 | 실제 브로커의 전달 · 재분배 |
| ③ 실제 브로커 | 전부 | 넣는 메시지뿐. 전달의 시각과 차례는 브로커가 정한다 | (가장 느리고, 기다림이 필요하다) |

- ①의 근거: Pact 문서는 메시지 테스트에서 프로토콜을 다루는 코드(어댑터)와 내용을 처리하는 코드(포트)를 나누라고 권하고, Pact 가 브로커의 자리를 대신해 소비자가 그 메시지를 처리할 수 있는지를 확인한다고 적는다. 메시지의 꼴에 대한 계약은 [13](../13-contract-testing/2-summary.md)이 다룬다.
- Fowler("Eradicating Non-Determinism in Tests")도 비동기를 아예 피해 갈 수 있는 경우가 많다고 적는다. 테스트하기 어려운 환경에서 논리를 떼어 내 동기로 테스트할 수 있는 곳에 두라는 것이다(Meszaros 의 Humble Object).
- ②의 예: Kafka Streams 의 `TopologyTestDriver` 는 입력 토픽에서 레코드를 가져와 토폴로지를 따라 처리하는 런타임을 흉내 낸다. 문서의 예는 `pipeInput` 바로 다음 줄에서 출력을 읽고, 벽시계는 드라이버가 가짜로 들고 있어 `advanceWallClockTime` 으로 돌린다. `MockConsumer` 는 `Consumer` 인터페이스의 가짜이고 `addRecord` · `rebalance` 로 레코드와 재분배를 넣는다(javadoc 은 스레드 안전하지 않다고 적는다). 손으로 짠 가짜 큐도 이 층이다 — 가짜가 실제와 달라지는 위험은 [03](../03-test-doubles/2-summary.md).
- ③은 [08](../08-integration-tests-real-dependencies/2-summary.md)의 방식(Testcontainers)이다. 이 층에서만 볼 수 있는 것(직렬화 설정, 커밋 순서, 구독 시점)이 있으므로 없애지 않되, 경우의 수가 많은 검증(중복 · 순서)은 ①에 둔다.

### 2. "언젠가 참" — 폴링과 상한

③(과 ②의 일부)에서는 테스트 스레드와 소비자 스레드가 따로 돈다. 고정 `sleep` 이 왜 느리고 불안정한지는 [09](../09-flaky-tests/2-summary.md)의 3절과 실험 B 에 있다. Fowler 는 기다리는 방법을 둘로 든다 — 끝났을 때 불러 주는 **콜백**, 그리고 답을 **폴링**하는 것.

```text
  폴링:   발행 ─ 조건? ✘ ─ 간격 ─ 조건? ✘ ─ 간격 ─ 조건? ✔ → 통과          (참이 되는 대로 끝난다)
                                                    … 상한까지 ✘ → 실패     (상한만큼 걸린다)
```

- *언젠가 참(eventually)*: "지금은 아닐 수 있지만 상한 안에 조건이 참이 된다"는 단언. 조건을 간격마다 다시 평가한다.
- 상한은 **실패할 때 드는 시간**이다. 통과할 때는 조건이 참이 되는 대로 끝난다. Fowler 는 그래서 간격은 작게, 상한은 넉넉하게 두라고 한다. 시간 값은 글자로 박지 말고 한꺼번에 바꿀 수 있게 두라고도 적는다.

| 도구 | 쓰는 법 | 기본값(문서) |
|---|---|---|
| Awaitility(Java) | `await().atMost(…).until(조건)` | 상한 10초, 간격 100ms, 첫 평가까지의 지연(poll delay)도 100ms |
| Gomega(Go) | `Eventually(함수).Should(매처)` | 상한 1초, 간격 10ms |
| testify(Go) | `assert.Eventually(t, 조건, waitFor, tick)` | 기본값 없음 — 둘 다 인자로 준다 |

- 폴링은 **표본**이다. 조건을 평가한 순간의 값만 본다. Awaitility 문서도 폴링으로 확인하므로 정밀한 성능 측정에 쓰는 것은 권하지 않는다고 적는다. 두 평가 사이에 지나간 상태(`처리 중` 같은 중간 상태)는 보지 못할 수 있다(해석). 그런 상태를 확인해야 하면 머무는 마지막 상태를 기다리거나, 소비자가 남긴 기록(상태의 이력)을 본다.
- 실패 메시지에 그때의 상태를 싣는다. 이름 없는 타임아웃은 "5초 안에 참이 되지 않았다"만 말한다. Awaitility 는 await 에 이름(alias)을 붙일 수 있고, 4.4.0 부터 `timeoutMessage` 로 실패한 순간의 상태를 덧붙일 수 있다.

### 3. "일어나지 않았다"를 확인하기

"언젠가 참"은 일어날 일을 기다린다. 중복을 버리는지, 걸러 낸 메시지에 알림을 보내지 않는지는 **일어나지 않을 일**이다. 이 단언은 조건이 처음부터 참이라서, 기다릴 것이 없어 보인다.

```text
  잔액 100 ── 중복 발행 ──┬── (1) 곧바로 단언: 100 ✔        ← 소비자가 아직 안 꺼냈다
                         ├── (2) 언젠가 100: 첫 평가에 ✔     ← 이미 참인 조건
                         │           …… 300ms 뒤 소비자가 처리: 200 (결함) ← 아무도 안 본다
                         ├── (3) 한동안 100 인지 지켜본다     ← 창 안에 처리되면 잡는다
                         └── (4) "중복을 처리했다"는 신호를 기다린 뒤 단언
```

| 방법 | 도구의 이름 | 잡는 조건 | 드는 것 |
|---|---|---|---|
| 한동안 지켜보기 | Awaitility `during` · Gomega `Consistently` · testify `Never` | 지켜보는 동안에 일이 일어날 때만 | 통과할 때마다 그 시간을 다 쓴다 |
| 처리 신호 뒤에 단언 | 처리한 수 · 커밋된 위치 · 뒤에 보낸 표시 메시지의 결과 | 신호가 "그 메시지를 처리했다"를 뜻할 때 | 신호를 낼 자리가 있어야 한다 |
| 모두 멈춘 것을 런타임이 알려 줌 | Go `synctest.Wait` | 버블 안의 고루틴이 다 멈췄을 때 | 한 프로세스 안, 가짜 시계 위에서만 |

- 지켜보기는 길이를 정한 `sleep` 과 같다. Gomega 문서가 스스로 그렇게 적는다 — `Consistently` 는 "does not eventually" 를 담으려는 것이고, 사실상 테스트에 `time.Sleep()` 을 넣는 것과 같지만 동시성 세계의 부정 단언에서는 그것이 할 수 있는 최선일 때가 있다는 것이다. 기본 길이는 100ms 다.
- Awaitility 의 `during` 은 조건이 그 시간 동안 끊기지 않고 참이어야 통과한다(4.0.2 부터). 문서는 "끊기지 않고"가 그 시간 안의 평가마다라는 뜻임을 밝힌다. 여기서도 표본이다.
- 처리 신호: Fowler 는 응답이 없는 명령이 가장 까다롭다고 적는다. 실패를 알아챌 방법이 타임아웃뿐이기 때문이다. 처방은 끝났음을 알리는 수단을 만드는 것이고, 테스트 코드만 쓰더라도 그럴 값어치가 있다고 한다.
- 흔한 신호는 넷이다. 소비자가 세는 "처리한 수", 커밋된 오프셋, 처리 결과로 생기는 행(인박스 · 처리 기록), 그리고 확인하려는 메시지 **뒤에** 보낸 표시 메시지의 결과다. 마지막 것은 같은 키(같은 파티션)라서 차례가 지켜질 때에만 "앞의 것도 처리됐다"를 뜻한다.

### 실험: 중복이 "아무것도 바꾸지 않는다"를 확인하는 네 방법

메모리 안의 큐와 소비자 스레드 하나를 두었다. 첫 메시지(+100)가 반영된 뒤 **같은 메시지를 한 번 더** 넣고, 잔액이 100 그대로인지를 네 방법으로 확인한다. 소비자는 둘이다 — 온 대로 더하는 결함 있는 판과, 처리한 ID 를 기억하는 바른 판. 중복이 처리되기까지의 시간을 30 · 300 · 800ms 로 바꿨다.

```java
// 1 곧바로 단언
assertEquals(100, ledger.balance());
// 2 언젠가 100 (Awaitility 의 기본 간격 · 지연 100ms)
await().atMost(Duration.ofMillis(1500)).until(() -> ledger.balance() == 100);
// 3 500ms 동안 100
await().during(Duration.ofMillis(500)).atMost(Duration.ofMillis(1500))
       .pollInterval(Duration.ofMillis(20)).pollDelay(Duration.ofMillis(20))
       .until(() -> ledger.balance() == 100);
// 4 처리 신호 뒤 단언 — 소비자가 센 "처리한 수"가 2가 되기를 5ms 마다 본다
await().atMost(Duration.ofSeconds(5))
       .pollInterval(Duration.ofMillis(5)).pollDelay(Duration.ofMillis(5))
       .until(() -> consumer.handled.get() == 2);
assertEquals(100, ledger.balance());
```

(실험, JDK 21.0.5 temurin · Awaitility 4.3.0 · Linux 7.0 · 24코어, 2026-12-31) 조건마다 10번씩, 전체를 세 번 돌렸다. 잡은 횟수는 세 번 모두 같았고 평균 시간은 1 ~ 2ms 안에서 달랐다.

```text
확인하는 법            중복 처리     결함 있는 소비자를 잡음   바른 소비자가 통과(평균 ms)
1 곧바로 단언            30ms 뒤      0/10                 10/10 (0 ms)
1 곧바로 단언           300ms 뒤      0/10                 10/10 (0 ms)
1 곧바로 단언           800ms 뒤      0/10                 10/10 (0 ms)
2 언젠가 100            30ms 뒤     10/10                 10/10 (100 ms)
2 언젠가 100           300ms 뒤      0/10                 10/10 (100 ms)
2 언젠가 100           800ms 뒤      0/10                 10/10 (101 ms)
3 500ms 동안 100        30ms 뒤     10/10                 10/10 (528 ms)
3 500ms 동안 100       300ms 뒤     10/10                 10/10 (527 ms)
3 500ms 동안 100       800ms 뒤      0/10                 10/10 (528 ms)
4 처리 신호 뒤 단언       30ms 뒤     10/10                 10/10 (31 ms)
4 처리 신호 뒤 단언      300ms 뒤     10/10                 10/10 (302 ms)
4 처리 신호 뒤 단언      800ms 뒤     10/10                 10/10 (803 ms)
```

- 1은 결함을 한 번도 잡지 못했다. 소비자가 중복을 꺼내기 전에 단언이 끝난다. **바른 소비자에서도 결함 있는 소비자에서도 똑같이 초록**이다.
- 2는 처리가 30ms 뒤일 때만 잡았다. 첫 평가가 100ms 에 있어서 그때 이미 200이었기 때문이다. 처리가 300ms 뒤면 첫 평가에서 100을 보고 통과한다. 이미 참인 조건을 "언젠가 참"으로 기다리면 첫 평가의 시각이 결과를 정한다.
- 3은 지켜보는 500ms 안에 처리가 끝날 때만 잡았고, 통과할 때마다 0.5초를 썼다. 800ms 뒤의 처리는 놓쳤다.
- 4는 세 조건 모두에서 잡았고, 통과에 든 시간은 처리가 끝날 때까지에 폴링 간격(5ms)쯤을 더한 것뿐이다. 간격을 기본값(100ms)으로 두면 30ms 뒤의 처리도 첫 평가인 100ms 에야 통과한다(다시 돌려 확인 — 100 · 301 · 802ms). 기다리는 대상을 "잔액"이 아니라 "중복을 처리했다는 사실"로 바꿨기 때문이다.

### 실험: 가짜 시간과 "모두 멈췄다"는 신호 — Go 의 `testing/synctest`

D. Neil(Go 블로그, 2025)은 실제 시간을 쓰는 테스트는 느리거나 불안정하고 대개 둘 다라고 적는다. 필요보다 오래 기다리면 느리고, 덜 기다리면 불안정하다. Go 1.25 에서 정식이 된 `testing/synctest` 는 테스트를 *버블* 안에서 돌린다. 버블 안의 시계는 가짜이고, 버블의 고루틴이 모두 *durably blocked*(같은 버블의 다른 고루틴만이 깨울 수 있게 멈춤) 일 때에만 시간이 간다. `synctest.Wait` 는 그 상태가 될 때까지 기다린다(`go doc testing/synctest`). 누수 탐지에 쓰는 법은 [languages/go 31](../../../languages/go/syntax/31-goroutine-leaks/2-summary.md)에 있다.

실패하면 1초 · 2초 · 4초를 쉬고 다시 부르는 소비자를 두 방식으로 테스트했다. 핸들러는 처음 두 번 실패하고 세 번째에 성공한다.

```go
synctest.Test(t, func(t *testing.T) {
	queue, dead := make(chan string, 1), make(chan string, 1)
	var calls []time.Duration
	start := time.Now()
	go Consume(queue, flaky(&calls, start), dead, 5)

	queue <- "m-1"
	synctest.Wait() // 소비자가 첫 실패 뒤 Sleep 에 들어가 멈췄다
	t.Logf("Wait 직후: 부른 횟수 %d, 가짜 시계 %v", len(calls), time.Since(start))

	time.Sleep(time.Hour) // 가짜 시계로 한 시간
	synctest.Wait()
	t.Logf("한 시간 뒤: 부른 시각 %v, dead=%d", calls, len(dead))
	close(queue)
})
```

(실험, Go 1.27.1 linux/amd64, 2026-12-31 — `go test -v -count=1`)

```text
=== RUN   TestRetryRealTime
    consumer_test.go:41: 부른 시각 [6.671µs 1.000539961s 3.001597712s], 걸린 시간 3.002s
--- PASS: TestRetryRealTime (3.00s)
=== RUN   TestRetrySynctest
    consumer_test.go:56: Wait 직후: 부른 횟수 1, 가짜 시계 0s
    consumer_test.go:60: 한 시간 뒤: 부른 시각 [0s 1s 3s], dead=0
    consumer_test.go:66: 실제로 걸린 시간 0s
--- PASS: TestRetrySynctest (0.00s)
```

- 실제 시간 판은 3초가 걸렸고 부른 시각에 오차가 붙었다. 버블 판은 0초에 끝났고 부른 시각이 정확히 0 · 1 · 3초다.
- "세 번 뒤로는 더 부르지 않는다"를 버블 판은 한 시간을 지켜보고 확인했다. 실제 시간 판에서 같은 것을 확인하려면 얼마를 더 기다릴지 정해야 하고, 그만큼 테스트가 길어진다.
- 한계: 버블 밖에서 깨울 수 있는 멈춤(뮤텍스 잠금 · 네트워크 I/O · 시스템 콜)은 durably blocked 가 아니다. 문서는 네트워크를 쓰지 말고 가짜 구현을 쓰라고 한다. 그래서 이 방법은 ① · ②의 층에서만 쓸 수 있다. 실제 브로커가 끼면 2 · 3절의 방법으로 돌아간다.

### 4. 중복과 순서 바뀜을 일부러 넣기

채널이 무엇을 낼 수 있는지는 채널의 계약이 정한다. 전달 보장의 뜻은 [distributed/17](../../distributed/17-queues-logs-and-delivery-semantics/2-summary.md)에 있다.

| 채널 | 중복 | 순서 | 근거 |
|---|---|---|---|
| Kafka(처리 후 커밋) | 재시작 · 재분배 뒤 마지막 커밋부터 다시 온다 | 파티션 안에서만 지켜진다. 재시도 토픽으로 넘기면 같은 키 안에서도 바뀐다 | distributed/17 · 18 |
| Amazon SQS 표준 큐 | 한 메시지의 사본이 둘 이상 전달될 수 있다 | 가끔 순서가 바뀌어 도착한다(순서는 최선 노력) | SQS 개발자 안내서 |
| RabbitMQ 큐 | 확인되지 않은 전달은 채널이 닫히면 다시 큐에 들어간다(`redelivered` 표시) | 큐는 FIFO 지만 재전달이 순서를 바꿀 수 있다 | Consumer Acknowledgements · Queues |

- RabbitMQ 문서는 그래서 소비자가 재전달을 다룰 준비를 하고 멱등성을 염두에 두고 구현해야 한다고 적는다. CloudEvents 명세는 `source` + `id` 가 같은 이벤트를 소비자가 중복으로 보아도 된다고 정한다. 중복을 넣는 테스트가 "같은 ID 로 한 번 더"인 까닭이다.
- **재전달은 그 자체로 순서를 바꾼다.** 다시 오는 메시지는 처음 온 자리가 아니라 그 뒤의 어딘가에 온다. e1 · e2 를 처리한 뒤 e1 이 다시 오면 소비자가 본 차례는 e1 → e2 → e1 이다.
- 다시 오는 모양은 채널마다 다르다. Kafka 처럼 위치를 커밋하는 로그는 마지막 커밋부터 **이어서** 다시 읽으므로 e1 뒤에 e2 · e3 도 다시 온다. 온 대로 덮어쓰는 핸들러의 상태는 되돌아갔다가 다시 앞으로 가고, 더하는 값(포인트)은 틀린 채로 남는다. 메시지 하나만 따로 다시 오는 것은 메시지마다 확인하는 큐나, 발행하는 쪽이 같은 이벤트를 다시 발행했을 때다. 이때는 되돌아간 상태가 그대로 남는다.

넣는 자리는 층마다 다르다.

- ①에서: 핸들러를 같은 메시지로 두 번 부르고, 차례를 바꿔 부른다. 경우가 적으면 전부 넣고, 많으면 무작위로 뽑는다([14 속성 기반 테스트](../14-property-based-testing/2-summary.md)). 단언은 한 줄이다 — **어떤 차례로 넣어도 마지막 상태가 "한 번씩 차례대로" 넣은 것과 같다.**
- ②에서: 가짜 큐가 전달 차례를 섞거나 같은 것을 두 번 내게 한다. `MockConsumer` 라면 같은 이벤트를 **다음 오프셋**의 레코드로 `addRecord` 하거나, `seek` 로 위치를 되돌린 뒤 같은 레코드를 다시 넣는다. 이미 읽은 오프셋의 레코드를 그대로 다시 넣으면 `poll` 이 건네주지 않아 중복이 들어가지 않는다(kafka-clients 4.1.2 에서 돌려 확인).
- ③에서: 테스트는 브로커의 전달 차례를 정하지 못한다. 할 수 있는 것은 같은 ID 의 메시지를 두 번 발행하는 것과, 소비자를 처리 도중에 죽여 재전달을 일으키는 것 정도다([distributed/18](../../distributed/18-consumer-failure-handling/2-summary.md)의 실험).

넣는 범위는 채널의 계약만큼으로 한다. 같은 키의 순서가 지켜지는 채널에서 임의의 순서 바뀜까지 넣으면, 일어날 수 없는 차례 때문에 테스트가 실패하고 그 실패를 막으려고 필요 없는 코드를 쓰게 된다. 반대로 순서가 지켜진다고 믿었는데 재시도 토픽이나 파티션 수 변경으로 깨지는 경우가 있다(17의 5절). 어느 쪽인지를 적어 두고 그만큼만 넣는다.

### 실험: 전달 차례를 전부 넣어 보기 — 핸들러 셋

주문 하나의 이벤트 셋(`e-1` 생성 · `e-2` 결제 · `e-3` 배송, 순서 번호 1 · 2 · 3)을 받아 조회용 상태(마지막 상태와 포인트)를 만드는 핸들러 셋을 견줬다. 결제 이벤트는 포인트 10을 더한다. 전달 차례를 네 묶음으로 만들어 핸들러를 직접 불렀고, 마지막 상태가 `SHIPPED` · 10점과 같은지 보았다.

```java
// H2: 처리한 이벤트 ID 를 기억해 두 번째부터 버린다
public void on(Event e) {
  if (!seen.add(e.id())) return;
  status = e.type(); if (e.type() == Type.PAID) points += 10;
}
// H3: ID 로 중복을 버리고, 상태는 순서 번호가 더 클 때만 덮어쓴다
public void on(Event e) {
  if (!seen.add(e.id())) return;
  if (e.type() == Type.PAID) points += 10;
  if (e.seq() > lastSeq) { lastSeq = e.seq(); status = e.type(); }
}
```

(실험, JDK 21.0.5 temurin, 2026-12-31) 네 번 돌려 개수가 같았고 걸린 시간은 21.8 ~ 23.2ms 였다. 줄 끝의 `1231` 은 전달된 순서 번호의 차례다.

```text
기대하는 마지막 상태: View[status=SHIPPED, points=10]
H1 온 대로
  차례대로 한 번                    전달 차례   1개 가운데 기대와 다름   0
  중복만(다시 오는 것은 뒤 어디든)    전달 차례  36개 가운데 기대와 다름  30   예: 1231 → View[status=CREATED, points=10]
  순서 바뀜만                       전달 차례   6개 가운데 기대와 다름   4   예: 132 → View[status=PAID, points=10]
  중복 + 순서 바뀜                  전달 차례 222개 가운데 기대와 다름 199   예: 132 → View[status=PAID, points=10]
H2 ID 로 중복 버림
  차례대로 한 번                    전달 차례   1개 가운데 기대와 다름   0
  중복만(다시 오는 것은 뒤 어디든)    전달 차례  36개 가운데 기대와 다름   0
  순서 바뀜만                       전달 차례   6개 가운데 기대와 다름   4   예: 132 → View[status=PAID, points=10]
  중복 + 순서 바뀜                  전달 차례 222개 가운데 기대와 다름 148   예: 132 → View[status=PAID, points=10]
H3 ID + 순서 번호
  차례대로 한 번                    전달 차례   1개 가운데 기대와 다름   0
  중복만(다시 오는 것은 뒤 어디든)    전달 차례  36개 가운데 기대와 다름   0
  순서 바뀜만                       전달 차례   6개 가운데 기대와 다름   0
  중복 + 순서 바뀜                  전달 차례 222개 가운데 기대와 다름   0
전부 도는 데 21.8 ms
```

- "차례대로 한 번"은 세 핸들러를 구분하지 못한다. 셋 다 0이다. 흔한 테스트가 넣는 것이 이 한 줄이다.
- H1 은 중복만 넣어도 36개 가운데 30개에서 틀렸다. 예 `1231` 은 배송까지 반영된 뒤 생성 이벤트가 다시 와서 상태가 `CREATED` 로 돌아간 것이다. 포인트는 맞는데 상태가 틀리다 — 중복의 결과가 "두 번 더해짐"만은 아니다.
- 36개에는 이벤트 하나만 따로 다시 오는 차례가 들어 있다. 로그를 마지막 커밋부터 이어서 다시 읽는 차례만 따로 만들면(재시작 두 번까지, 32개) H1 의 마지막 상태는 모두 `SHIPPED` 였고 포인트만 26개에서 틀렸다.
- H2 는 중복 36개를 모두 통과했고 순서 바뀜에서 틀렸다. H3 은 265개 전부를 통과했다. 어느 핸들러까지 필요한지는 채널이 순서를 지켜 주는지에 달려 있다.
- 265개를 다 넣는 데 0.02초쯤이다. 브로커 없이 핸들러를 직접 부르기 때문에 가능한 수다. 같은 것을 ③에서 하려면 차례마다 발행하고 기다려야 하고, 차례를 테스트가 정할 수도 없다.

## 쓰이는 자료구조·알고리즘

- **큐** — 가짜 브로커의 몸통은 FIFO 큐 하나다([data-structure/04](../../data-structure/04-queue-deque/2-summary.md)). 전달 차례를 섞는 가짜는 꺼내는 자리만 바꾼 것이다.
- **처리한 ID 의 집합** — 중복을 버리는 핸들러의 `seen`. 운영에서는 유니크 인덱스가 같은 일을 한다(distributed/17 의 인박스 · [reliability/13](../../reliability/13-idempotency/2-summary.md)).
- **순열의 열거** — 전달 차례를 전부 만드는 것은 되추적이다([algorithm/13](../../algorithm/13-backtracking/2-summary.md)). 이벤트 n 개의 순서 바뀜은 n! 개라서 n 이 커지면 전부 넣지 못하고 무작위로 뽑는다([14](../14-property-based-testing/2-summary.md)).
- **폴링 루프와 상한** — 조건 · 간격 · 상한 셋으로 된 반복. 간격을 점점 늘리는 변형(피보나치 · 지수 증가)은 Awaitility 의 poll interval 문서에 있다.
- **가짜 시계와 사건 대기열** — `synctest` 의 버블과 `TopologyTestDriver` 의 벽시계는 [10](../10-testing-time-and-concurrency/2-summary.md)의 수동 스케줄러와 같은 생각이다. 시간이 스스로 흐르지 않고, 다음 사건의 시각으로 건너뛴다.

## 적용 — 풀어나가는 법

### 1. 차례

1. 소비자를 어댑터와 핸들러로 나눈다. 핸들러는 메시지를 인자로 받는 보통의 메서드로 둔다.
2. 채널의 계약을 한 줄로 적는다 — 중복이 오나, 어느 범위에서 순서가 지켜지나.
3. 핸들러 테스트(①)에 그 계약만큼의 전달 차례를 넣는다. 단언은 "마지막 상태가 같다".
4. 실제 브로커 테스트(③)는 적게 둔다. 직렬화 · 설정 · 커밋 순서처럼 ①이 보지 못하는 것을 한두 흐름으로 확인한다.
5. ③의 단언은 "처리했다는 신호를 기다린다 → 상태를 단언한다"의 두 걸음으로 쓴다.

### 2. 핸들러 테스트 — 중복과 순서를 넣는다 (Java)

```java
@Test
void anyDeliveryOrderGivesSameView() {
  List<Event> canon = List.of(created("e-1", 1), paid("e-2", 2), shipped("e-3", 3));
  for (List<Event> schedule : Schedules.duplicatesAndReorders(canon)) {   // 실험의 222개
    OrderProjection handler = new OrderProjection();
    schedule.forEach(handler::on);
    assertEquals(new View(SHIPPED, 10), handler.view(), "전달 차례 " + schedule);
  }
}
```

- 실패 메시지에 전달 차례를 싣는다. 어느 차례에서 틀렸는지가 곧 재현 방법이다.

### 3. 실제 브로커 테스트 — 신호를 기다린 뒤 단언한다 (Java)

```java
producer.send(record("orders", "order-7", paid("e-2")));
producer.send(record("orders", "order-7", paid("e-2")));        // 같은 ID 로 한 번 더
producer.send(record("orders", "order-7", marker("m-1")));      // 같은 키의 표시 메시지

await("표시 메시지까지 처리").atMost(Duration.ofSeconds(30))
    .until(() -> processedIds.contains("m-1"));                 // 일어날 일을 기다린다
assertEquals(10, points.of("order-7"));                         // 그다음에 "두 번 더해지지 않았다"
```

- 이 예는 꼴을 보이려는 것이고 실행하지 않았다. 같은 구조를 메모리 안의 큐로 돌린 것이 위의 첫 실험이다.
- Spring for Apache Kafka 문서의 주의 둘. `KafkaTestUtils.consumerProps` 는 2.5 부터 `auto.offset.reset` 을 `earliest` 로 둔다. 소비자 설정의 기본값은 `latest` 라서, 소비자가 시작하기 전에 테스트가 보낸 메시지를 받지 못하기 때문이다. 이 설정은 그룹에 커밋된 위치가 없을 때에만 쓰인다(Kafka 소비자 설정 문서). 커밋된 위치가 있으면 거기서부터 읽는다. 그리고 테스트끼리 메시지가 섞이지 않게 테스트마다 다른 토픽을 쓰라고 권한다. 같은 문서의 예는 발행하기 전에 `ContainerTestUtils.waitForAssignment` 로 파티션이 배정되기를 기다린다.

### 4. 상한과 간격

| 정할 것 | 기준 |
|---|---|
| 상한 | 통과할 때의 시간이 아니라 실패할 때의 비용이다. CI 의 가장 느린 날에도 넘지 않을 만큼 넉넉히 두고, 한 곳에서 바꿀 수 있게 둔다(Fowler) |
| 간격 | 조건을 평가하는 비용에 맞춘다. 메모리의 값이면 수 ms, DB 조회면 수십 ms 이상(어림) |
| 지켜보는 길이 | 짧게 두고, 신호를 낼 수 있으면 신호로 바꾼다. 길이를 늘릴수록 통과할 때마다 그만큼 든다 |
| 전부 타임아웃일 때 | 비동기 쪽이 아예 응답하지 않으면 테스트마다 상한을 다 쓴다. 먼저 응답하는지를 보는 테스트 하나를 두고, 실패하면 실행을 멈춘다(Fowler) |

## 장애 시나리오와 대처

### 1. 중복 테스트가 초록인데 운영에서 두 번 적립된다

- **현상**: "같은 이벤트가 두 번 와도 한 번만 적립" 테스트가 통과하는데, 운영에서 재전달이 있던 날 포인트가 두 번 들어갔다.
- **보이는 형태**: 테스트가 중복을 발행한 직후에 값을 단언하거나, 이미 참인 값을 `await` 로 기다린다. 중복 제거 코드를 지워도 테스트가 통과한다.
- **원인**: 단언이 소비자가 중복을 처리하기 전에 끝났다. 실험에서 곧바로 단언은 30번 가운데 한 번도, "언젠가 100"은 처리가 300ms 뒤일 때 한 번도 결함을 잡지 못했다.
- **대처**: 중복을 처리했다는 신호를 기다린 뒤 단언한다. 테스트를 쓴 뒤 중복 제거를 한 번 지워 실패하는지 본다([15 변이 테스트](../15-mutation-testing/2-summary.md)의 생각).

### 2. 테스트가 보낸 메시지를 소비자가 받지 못한다

- **현상**: 실제 브로커 테스트가 가끔 상한까지 기다리다 실패한다. 혼자 돌리면 통과한다.
- **보이는 형태**: `ConditionTimeoutException`. 소비자의 로그에 그 메시지를 받은 흔적이 없다.
- **원인**: 소비자가 구독을 마치기 전에 테스트가 발행했고, 커밋된 위치가 없는 그룹이라 소비자가 "가장 최근부터"(`latest`) 읽기 시작했다.
- **대처**: 파티션 배정을 기다린 뒤 발행하거나 테스트의 소비자를 `earliest` 로 둔다(Spring for Apache Kafka 문서). 상한을 늘려서는 고쳐지지 않는다 — 메시지가 오지 않기 때문이다.

### 3. 앞 테스트의 메시지가 뒤 테스트에 들어온다

- **현상**: 테스트를 하나씩 돌리면 통과하고, 함께 돌리면 개수 단언이 실패한다.
- **보이는 형태**: 기대 1건인데 2건. 실패하는 테스트가 실행 순서에 따라 바뀐다.
- **원인**: 토픽과 소비자 그룹을 테스트끼리 같이 쓴다. 앞 테스트가 남긴 메시지나 늦게 도착한 재전달이 뒤 테스트의 소비자에게 간다. [09](../09-flaky-tests/2-summary.md)의 순서 의존과 같은 꼴이다.
- **대처**: 테스트마다 토픽(또는 키)과 그룹을 따로 쓴다. 단언을 "전체 개수"가 아니라 "이 테스트가 만든 ID 의 결과"로 쓴다.

### 4. 차례대로 한 번만 넣는 테스트 — 재전달로 상태가 되돌아간다

- **현상**: 배송 완료였던 주문이 조회 화면에서 "결제됨"으로 보인다.
- **보이는 형태**: 소비자의 처리 로그에 같은 ID 가 두 번 있고, 마지막에 처리한 것이 배송이 아니라 결제다.
- **원인**: 결제 이벤트 하나가 배송 뒤에 따로 다시 왔고(확인되지 않은 메시지의 재전달 · 발행하는 쪽의 재발행), 핸들러가 온 대로 상태를 덮어쓴다. 테스트는 한 번씩 차례대로만 넣었고, 그 한 줄은 실험의 세 핸들러를 구분하지 못했다.
- **대처**: 채널의 계약만큼의 전달 차례를 핸들러 테스트에 넣는다. 핸들러는 ID 로 중복을 버리고, 순서가 지켜지지 않는 채널이면 순서 번호로 늦은 것을 버린다.

### 5. 한 번 실패하면 테스트 묶음 전체가 느려진다

- **현상**: 평소 3분이던 통합 테스트가 어느 날 40분 걸리고 대부분 실패한다.
- **보이는 형태**: 실패가 모두 타임아웃이고, 테스트마다 걸린 시간이 상한과 같다.
- **원인**: 브로커나 소비자가 아예 뜨지 않았다. 통과할 때는 쓰이지 않던 상한이 테스트 수만큼 더해졌다.
- **대처**: 비동기 쪽이 응답하는지를 먼저 보는 테스트를 두고 실패하면 실행을 멈춘다. 타임아웃 예외를 다른 실패와 구분되게 하고 그때의 상태를 메시지에 싣는다(Fowler · Awaitility 의 alias).

## 핵심 문장

- 메시지로 넘긴 일은 호출이 돌아온 때와 끝난 때가 다르다. 테스트는 끝났다는 사실을 기다려야 한다.
- 경우의 수가 많은 검증(중복 · 순서)은 핸들러를 직접 부르는 층에 두고, 실제 브로커 테스트는 그 층이 보지 못하는 것만 확인한다.
- "언젠가 참"의 상한은 실패할 때의 비용이다. 폴링은 표본이라 평가 사이의 상태는 보지 못한다.
- "일어나지 않았다"는 이미 참인 조건이다. 한동안 지켜보는 것은 길이를 정한 sleep 이고, 처리했다는 신호를 기다린 뒤 단언하는 것이 빠르고 놓치지 않는다.
- 재전달은 중복이면서 순서 바뀜이다. 한 번씩 차례대로 넣는 테스트는 중복을 버리는 핸들러와 그렇지 않은 핸들러를 구분하지 못한다.
- 넣는 중복과 순서 바뀜의 범위는 채널의 계약만큼이다.

## 관련 주제·근거

- 선행
  - [08-integration-tests-real-dependencies](../08-integration-tests-real-dependencies/2-summary.md) — 실제 브로커를 테스트에 띄우는 법
  - [10-testing-time-and-concurrency](../10-testing-time-and-concurrency/2-summary.md) — 시계 주입 · 수동 스케줄러 · 한 프로세스 안의 동시성 테스트
  - [distributed/17-queues-logs-and-delivery-semantics](../../distributed/17-queues-logs-and-delivery-semantics/2-summary.md) — 전달 보장, 멱등 소비(인박스), 파티션 안의 순서
- 후속·연결
  - [09-flaky-tests](../09-flaky-tests/2-summary.md) — 비동기 대기가 불안정 테스트의 가장 큰 원인이라는 것, 고정 sleep 의 실험
  - [13-contract-testing](../13-contract-testing/2-summary.md) — 메시지의 꼴을 소비자와 발행자가 맞추는 법
  - [14-property-based-testing](../14-property-based-testing/2-summary.md) — 전달 차례를 무작위로 뽑아 넣기
  - [03-test-doubles](../03-test-doubles/2-summary.md) — 가짜 브로커가 실제와 달라지는 위험
  - [distributed/18-consumer-failure-handling](../../distributed/18-consumer-failure-handling/2-summary.md) — 재시도 · DLT · 재분배
  - [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md) · [domain-modeling/09-domain-events](../../domain-modeling/09-domain-events/2-summary.md)
  - [languages/go 31-goroutine-leaks](../../../languages/go/syntax/31-goroutine-leaks/2-summary.md) — `testing/synctest` 로 누수를 잡는 법
- 원저자의 글
  - M. Fowler, "Eradicating Non-Determinism in Tests"(2011) — Asynchronous Behavior: 콜백 또는 폴링, 간격과 상한, 시간 값을 한곳에서, 응답 없는 명령과 끝남을 알리는 수단, 먼저 응답하는지 보는 테스트, Humble Object <https://martinfowler.com/articles/nonDeterminism.html>
  - D. Neil, "Testing Time (and other asynchronicities)"(The Go Blog, 2025-08-26) — 실제 시간을 쓰는 테스트는 느리거나 불안정하다, `synctest` 가 1.24 의 실험에서 1.25 의 정식으로 <https://go.dev/blog/testing-time>
- 문서(2026-12-31 확인)
  - Awaitility 문서 — Defaults(상한 10초 · 간격과 지연 100ms), Timeouts(`atMost` · alias · `timeoutMessage` 4.4.0 · `during` 4.0.2), Polling(정밀한 성능 측정에 쓰지 말 것 · 간격의 종류), Fail-fast(4.1.0) <https://www.awaitility.org/docs/usage/timeouts/> · <https://www.awaitility.org/docs/usage/defaults/>
  - Gomega 문서 "Making Asynchronous Assertions" — `Eventually`(1초 · 10ms) · `Consistently`(100ms · 10ms)와 부정 단언에 대한 설명 <https://onsi.github.io/gomega/#making-asynchronous-assertions>
  - testify `assert/assertions.go` — `Eventually` · `EventuallyWithT` · `Never` 의 주석 <https://github.com/stretchr/testify>
  - Go 1.27.1 `go doc testing/synctest` — 버블, 가짜 시계, durably blocked 의 정의와 그에 들지 않는 멈춤, `Wait`
  - Apache Kafka "Testing Kafka Streams"(`TopologyTestDriver` · `advanceWallClockTime`) <https://kafka.apache.org/41/streams/developer-guide/testing/> · `MockConsumer` javadoc(clients 4.1.2) <https://kafka.apache.org/41/javadoc/org/apache/kafka/clients/consumer/MockConsumer.html> · 소스 4.1.2(`poll` 이 현재 위치보다 앞선 오프셋의 레코드를 건너뛴다) <https://github.com/apache/kafka/blob/4.1.2/clients/src/main/java/org/apache/kafka/clients/consumer/MockConsumer.java> · 소비자 설정(`auto.offset.reset` — 커밋된 위치가 없을 때, 기본값 `latest`) <https://kafka.apache.org/41/generated/consumer_config.html>
  - Spring for Apache Kafka "Testing Applications" — `consumerProps` 의 `earliest`(2.5 부터), 테스트마다 다른 토픽, `ContainerTestUtils.waitForAssignment` <https://docs.spring.io/spring-kafka/reference/testing.html>
  - Amazon SQS 개발자 안내서 "Amazon SQS standard queues" — at-least-once, 사본이 둘 이상, 순서는 최선 노력 <https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html>
  - RabbitMQ "Consumer Acknowledgements and Publisher Confirms"(자동 재큐 · `redelivered` · 멱등성) · "Queues"(Message ordering) <https://www.rabbitmq.com/docs/confirms> · <https://www.rabbitmq.com/docs/queues>
  - CloudEvents 명세 — `id` 속성(`source` + `id` 가 같으면 중복으로 보아도 된다) <https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md>
  - Pact 문서 "How Pact works" — Non-HTTP testing (Message Pact): 어댑터와 포트를 나누기 <https://docs.pact.io/getting_started/how_pact_works>
- 실험 목록(리눅스 7.0 · Ubuntu 24.04 · 24코어, 2026-12-31. 실험 코드는 이 저장소에 싣지 않았다)
  - JDK 21.0.5 · Awaitility 4.3.0 — 메모리 안의 큐와 소비자 스레드 하나, 결함 있는 판과 바른 판, 중복 처리의 지연 30 · 300 · 800ms, 확인하는 법 넷, 조건마다 10번씩 세 번
  - Go 1.27.1 — 실패하면 1 · 2 · 4초를 쉬는 소비자를 실제 시간(3.00초)과 `synctest` 버블(0.00초)로
  - JDK 21.0.5 — 이벤트 셋의 전달 차례 265개(차례대로 1 · 중복 36 · 순서 바뀜 6 · 둘 다 222)를 핸들러 셋에 넣기, 네 번. 로그를 커밋 위치부터 이어서 다시 읽는 차례 32개는 따로 만들어 셌다
  - kafka-clients 4.1.2 — `MockConsumer` 에 같은 오프셋의 레코드를 다시 넣기, 다음 오프셋으로 넣기, `seek` 뒤에 넣기(브로커 없이)
  - 돌리지 않은 것: 실제 브로커(Kafka · RabbitMQ · SQS), `TopologyTestDriver` · Spring 의 테스트 도구, Gomega · testify(문서와 소스의 설명을 옮겼다). 적용 2 · 3절의 코드는 꼴을 보이는 예다
