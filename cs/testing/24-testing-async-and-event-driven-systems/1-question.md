# testing/24-testing-async-and-event-driven-systems — 질문

## 질문

1. (왜) 주문 결제 이벤트를 받아 포인트 10점을 적립하는 소비자가 있고, 테스트는 아래처럼 쓰여 있다. 소비자의 코드가 옳아도 이 테스트가 실패할 수 있는 까닭은 무엇인가? 두 줄 사이에 `Thread.sleep(2000)` 을 넣으면 무엇을 얻고 무엇을 잃나? 메시지를 받아 처리하는 코드의 테스트가, 메서드를 불러 결과를 받는 코드의 테스트와 달리 풀어야 하는 문제 셋을 말하라.

```java
broker.send(new OrderPaid("e-2", "order-7"));
assertEquals(10, points.of("order-7"));
```

2. (경계) 소비자는 "브로커에서 꺼내기 · 역직렬화 · 확인(ack) · 재시도"를 하는 어댑터와 "업무 판단"을 하는 핸들러로 나뉘어 있다. 테스트를 둘 수 있는 층은 셋이다 — 핸들러를 직접 부르는 테스트, 메모리 안의 가짜 브로커(또는 도구가 주는 테스트용 드라이버)를 쓰는 테스트, 실제 브로커를 띄우는 테스트. 아래 검증 넷을 각각 어느 층에 두겠는가? 까닭을 말하고, 핸들러를 직접 부르는 층이 보지 못하는 것과 실제 브로커 층에서 테스트가 정하지 못하는 것을 하나씩 들어라.

```text
㉠ 같은 주문의 이벤트 셋이 두 번 오거나 뒤바뀌어 와도 마지막 상태가 같다 (전달 차례 수백 가지)
㉡ 발행하는 쪽이 보낸 JSON 을 소비자의 설정으로 실제로 읽어 낼 수 있다
㉢ 처리에 실패한 메시지는 확인(ack)되지 않아 다시 전달된다
㉣ 실패하면 1초 · 2초 · 4초를 쉬고 다시 시도한다
```

3. (왜) 주문의 상태는 소비자가 메시지를 받으면 `RECEIVED → PROCESSING → DONE` 으로 바뀌고, `PROCESSING` 에 머무는 시간은 20ms 쯤이다. 아래 단언은 소비자가 옳아도 실패할 수 있다. 왜 그런가? 어떻게 고치겠는가? 그리고 "상한이 30초면 테스트가 30초씩 걸린다"는 걱정에 답하라 — 상한은 어떤 실행의 시간을 정하고, 간격과 상한을 각각 어떤 크기로 두라고 하나?

```java
orders.receive("order-7");
await().atMost(Duration.ofSeconds(30)).pollInterval(Duration.ofMillis(100))
       .until(() -> orders.statusOf("order-7") == Status.PROCESSING);
```

4. (왜) "걸러 낸 메시지에는 알림을 보내지 않는다"를 실제 브로커가 낀 테스트에서 확인하려 한다. 한 사람은 아래처럼 쓰자고 한다. 이 방법은 어떤 경우에만 결함을 잡고, 통과할 때마다 무엇을 치르나? 이 방법이 고정 `sleep` 과 어떤 점에서 같은가? 지켜보는 대신 쓸 수 있는 방법을 말하고, 그 방법에 쓰는 신호의 예를 둘 이상 들어라. 확인하려는 메시지 뒤에 "표시 메시지"를 하나 더 보내 그 결과를 기다리는 방법은 어떤 조건에서만 믿을 수 있나?

```java
producer.send(filteredOut("e-9"));
await().during(Duration.ofSeconds(2)).atMost(Duration.ofSeconds(5))
       .until(() -> notifications.count() == 0);
```

5. (예측) 메모리 안의 큐와 소비자 스레드 하나가 있다. 첫 메시지(`m-1`, +100)가 반영돼 잔액이 100인 것을 확인한 뒤, 테스트가 **같은 `m-1` 을 한 번 더** 넣고 "잔액이 100 그대로"를 아래 네 방법 가운데 하나로 확인한다. 소비자는 두 번째 메시지를 넣은 때부터 D 밀리초 뒤에 그것을 처리한다. 소비자에 결함이 있어 같은 메시지를 또 더한다고 하자(처리 뒤 잔액 200). D 가 30 · 300 · 800 일 때 방법마다 이 결함을 잡는가(테스트가 실패하는가)? 소비자가 옳을 때 방법마다 통과에 걸리는 시간은 대략 얼마인가? Awaitility 는 따로 정하지 않으면 100ms 뒤에 조건을 처음 평가하고 그 뒤 100ms 마다 평가한다.

```java
// 방법 1
assertEquals(100, ledger.balance());

// 방법 2
await().atMost(Duration.ofMillis(1500)).until(() -> ledger.balance() == 100);

// 방법 3 — 20ms 뒤 처음 평가하고 20ms 마다 평가한다
await().during(Duration.ofMillis(500)).atMost(Duration.ofMillis(1500))
       .pollInterval(Duration.ofMillis(20)).pollDelay(Duration.ofMillis(20))
       .until(() -> ledger.balance() == 100);

// 방법 4 — handled 는 소비자가 메시지 하나를 처리할 때마다 1씩 올리는 수다. 5ms 마다 평가한다
await().atMost(Duration.ofSeconds(5))
       .pollInterval(Duration.ofMillis(5)).pollDelay(Duration.ofMillis(5))
       .until(() -> consumer.handled.get() == 2);
assertEquals(100, ledger.balance());
```

6. (예측) Go 의 `testing/synctest` 는 테스트를 버블 안에서 돌린다. 버블 안의 시계는 가짜이고, 버블의 고루틴이 모두 "같은 버블의 다른 고루틴만이 깨울 수 있게" 멈췄을 때에만 시간이 간다. `synctest.Wait()` 는 다른 고루틴이 모두 그렇게 멈출 때까지 기다린다. 아래 테스트에서 ⓐ 와 ⓑ 의 로그에는 무엇이 찍히겠는가? 이 테스트가 실제로 걸리는 시간은 얼마쯤인가? 같은 소비자를 버블 없이 실제 시간으로 테스트하면 얼마가 걸리고, "세 번 뒤로는 더 부르지 않는다"를 확인하기가 왜 어려운가? 이 방법을 실제 브로커에 붙은 소비자의 테스트에는 쓸 수 없는 까닭을 말하라.

```go
// 실패하면 1초, 2초, 4초 … 를 쉬고 다시 부른다. maxAttempts 번 실패하면 dead 로 보낸다.
func Consume(queue <-chan string, handle func(string) error, dead chan<- string, maxAttempts int) {
	for msg := range queue {
		backoff := time.Second
		for attempt := 1; ; attempt++ {
			if handle(msg) == nil {
				break
			}
			if attempt == maxAttempts {
				dead <- msg
				break
			}
			time.Sleep(backoff)
			backoff *= 2
		}
	}
}

// flaky 가 돌려주는 핸들러는 불릴 때마다 start 로부터 지난 시간을 calls 에 적고,
// 처음 두 번은 오류를, 세 번째부터는 nil 을 돌려준다.
func TestRetry(t *testing.T) {
	synctest.Test(t, func(t *testing.T) {
		queue, dead := make(chan string, 1), make(chan string, 1)
		var calls []time.Duration
		start := time.Now()
		go Consume(queue, flaky(&calls, start), dead, 5)

		queue <- "m-1"
		synctest.Wait()
		t.Logf("ⓐ 부른 횟수 %d, 지난 시간 %v", len(calls), time.Since(start))

		time.Sleep(time.Hour)
		synctest.Wait()
		t.Logf("ⓑ 부른 시각 %v, dead=%d", calls, len(dead))
		close(queue)
	})
}
```

7. (경계) 두 팀이 같은 핸들러(주문 이벤트를 받아 조회용 상태를 만든다)를 쓴다. A 팀의 채널은 같은 주문의 이벤트가 한 파티션에 차례대로 쌓이는 로그이고, 소비자는 처리한 뒤에 위치를 커밋한다. B 팀의 채널은 "사본이 둘 이상 전달될 수 있고 가끔 순서가 바뀌어 도착한다"고 문서에 적힌 큐다. 핸들러 테스트에 넣을 전달 차례는 팀마다 어디까지인가? A 팀의 채널에서 e1 · e2 를 처리한 뒤 소비자가 죽었다 살아나 e1 부터 다시 받는다면 핸들러가 본 차례는 무엇이고, 이것은 중복인가 순서 바뀜인가? A 팀이 임의의 순서 바뀜까지 전부 넣으면 무엇이 문제이고, 반대로 "우리 채널은 순서가 지켜진다"는 믿음은 어떤 때에 깨지나?

8. (예측) 주문 하나의 이벤트 셋이 있다 — `e-1`(생성, 순서 번호 1) · `e-2`(결제, 2) · `e-3`(배송, 3). 핸들러는 마지막 상태(`status`)와 포인트(`points`)를 만든다. 아래 세 핸들러에 전달 차례 넷을 각각 넣었을 때 마지막 `status` 와 `points` 를 예측하라. 전달 차례는 순서 번호로 적었다(`1231` = e-1, e-2, e-3, e-1). 바른 결과는 `SHIPPED` · 10 이다. 테스트가 `123` 하나만 넣는다면 세 핸들러 가운데 어느 것이 걸러지나?

```java
// H1
public void on(Event e) {
  status = e.type(); if (e.type() == Type.PAID) points += 10;
}

// H2 — seen 은 Set<String>
public void on(Event e) {
  if (!seen.add(e.id())) return;
  status = e.type(); if (e.type() == Type.PAID) points += 10;
}

// H3 — lastSeq 는 0에서 시작한다
public void on(Event e) {
  if (!seen.add(e.id())) return;
  if (e.type() == Type.PAID) points += 10;
  if (e.seq() > lastSeq) { lastSeq = e.seq(); status = e.type(); }
}
```

```text
전달 차례:  123    1231    132    1223
```

9. (장애 진단) 실제 브로커를 띄우는 통합 테스트 하나가 CI 에서 가끔 실패한다. 아래가 테스트의 뼈대와 실패 기록이다. 소비자 애플리케이션의 로그에는 `e-2` 를 받은 흔적이 없고, 실패한 실행에서는 소비자가 파티션을 배정받았다는 로그가 테스트의 발행보다 0.4초 **뒤에** 찍혀 있다. 소비자 그룹의 이름은 실행할 때마다 새로 만들고, 소비자의 나머지 설정은 손대지 않은 기본값이다. 원인은 무엇인가? "상한을 60초로 늘리자"는 제안에 무엇이라 답하겠는가? 고치는 방법 둘을 말하라.

```java
startConsumerApplication();                       // 소비자를 띄운다(구독은 뒤에서 비동기로 끝난다)
producer.send(record("orders", "order-7", paid("e-2")));
await().atMost(Duration.ofSeconds(30)).until(() -> points.of("order-7") == 10);
```

```text
org.awaitility.core.ConditionTimeoutException: Condition with lambda expression in OrderPointsIT
was not fulfilled within 30 seconds.
```

10. (연결) 아래는 한 팀의 소비자 테스트 전부다. 셋 다 실제 브로커를 띄워 돌고 늘 초록인데, 운영에서는 재전달이 있던 날 포인트가 두 번 적립되고 배송 완료였던 주문이 "결제됨"으로 되돌아갔다. 테스트마다 무엇을 확인하지 못하고 있는지 짚고, 이 테스트들을 어떻게 다시 짜겠는지 말하라 — 무엇을 어느 층으로 옮기고, 실제 브로커 테스트에는 무엇을 남기며, 남긴 테스트의 단언은 어떤 꼴로 쓰는가.

```java
@Test void paidEventAddsPoints() throws Exception {
  producer.send(record("orders", "order-7", paid("e-2")));
  Thread.sleep(2000);
  assertEquals(10, points.of("order-7"));
}

@Test void duplicateIsIgnored() throws Exception {
  producer.send(record("orders", "order-8", paid("e-5")));
  await().atMost(Duration.ofSeconds(30)).until(() -> points.of("order-8") == 10);
  producer.send(record("orders", "order-8", paid("e-5")));     // 같은 이벤트를 한 번 더
  assertEquals(10, points.of("order-8"));
}

@Test void statusFollowsEvents() {
  producer.send(record("orders", "order-9", created("e-1")));
  producer.send(record("orders", "order-9", paid("e-2")));
  producer.send(record("orders", "order-9", shipped("e-3")));
  await().atMost(Duration.ofSeconds(30)).until(() -> orders.statusOf("order-9") == SHIPPED);
}
```
