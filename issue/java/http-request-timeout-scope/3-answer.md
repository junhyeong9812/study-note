# issue/java/http-request-timeout-scope — 정답

태그: `resource-bounding`

## 정답
<!-- 질문 1:1 대응 -->

1. **끝나지 않는다.**\
   `send` 는 머리글을 받은 뒤 본문 처리기(`discarding()` 도 본문을 끝까지 읽어 버린다)가 본문의 끝을 볼 때까지 돌아오지 않는다.\
   서버가 본문에서 멈추고 연결도 닫지 않으면 끝이 오지 않는다 — 요청 시간 제한 2초는 이미 머리글에서 "응답을 받았다"로 끝났다.\
   실제 사건에서 머리글 뒤 멈추는 시험 서버를 두자 8초가 지나도 확인이 끝나지 않았다(실행 환경 JDK 21, 언어 Kotlin).
   > **머리글(headers)** — HTTP 응답의 상태 줄과 헤더 묶음. 본문보다 먼저 오고, 이것만 받아도 상태 코드를 알 수 있다.
   > **본문 처리기(BodyHandler)** — 받은 본문을 무엇으로 바꿀지 정하는 객체. `discarding()` 은 본문을 버리지만, 버리려면 끝까지 읽어야 한다.

2. **연결부터 응답의 머리글을 받을 때까지다 — 본문은 들어가지 않는다.**\
   JDK 21 설명서의 `HttpRequest.Builder.timeout` 은 "지정한 시간 안에 응답을 받지 못하면 `HttpTimeoutException` 이 난다(`sendAsync` 는 그 예외로 끝난다), 걸지 않으면 무한히 막힌다"고만 쓴다 — "응답을 받는다"가 머리글까지인지 본문까지인지는 이 문장으로 알 수 없다.\
   OpenJDK 의 변경 제안(JDK-8208693, "HttpClient: Extend the request timeout's scope to cover the response body")이 이것을 밝힌다 — "Currently `HttpRequest::timeout` only applies until the response headers are received."\
   그 변경은 시간 제한을 본문 소비까지 넓힌다 — 어느 JDK 판부터 들어갔는지는 확인하지 못했다. JDK 21 에서는 위 재현대로 본문을 재지 않았다.\
   교훈: 시간 제한의 이름이 아니라 **재는 구간**을 확인한다 — 설명서가 모호하면 머리글 뒤 멈추는 서버로 직접 재 본다.

3. **꺼짐에 갇힌다. 프로세스를 다시 띄우는 것 말고는 풀어 줄 것이 없다.**\
   fixed delay 는 앞 실행이 **끝난 시각**에서 N초 뒤에 다음 실행을 예약한다 — 앞 실행이 끝나지 않으면 다음 실행은 예약조차 되지 않는다.\
   그사이 요청 경로가 연결 실패를 만나 상태를 꺼짐으로 적으면, 꺼짐 → 켜짐을 적을 수 있는 유일한 주체(주기 확인)가 멈춰 있으므로 아무도 켜짐을 적지 않는다.\
   그래서 뒤쪽 서버가 곧 살아나도 재시작 전까지 모든 요청이 대체 경로로 간다. 재현에서 완료된 확인 수 0 · 상태 꺼짐이었다.\
   이 환경에서는 스케줄러가 작업마다 가상 스레드를 쓰고 있어, 멈춘 확인이 **다른** 주기 작업을 막지는 않았다(3초 막히는 작업 동안 다른 fixed delay 작업이 15번 도는 것을 실행으로 보았다) — 막힌 것은 그 확인 자신의 다음 차례다.
   > **fixed delay** — "앞 실행이 끝난 뒤 N초 쉬고 다음 실행". 실행 시간과 상관없이 간격을 지키는 대신, 끝나지 않는 실행 하나가 뒤의 실행 전부를 막는다.

4. **`sendAsync` 로 보내고 future 를 `get(제한, 단위)` 로 기다린다 — 한 번의 교환 전체에 제한이 걸린다.**\
   `TimeoutException` — 제한 안에 future 가 끝나지 않았다. 머리글 뒤 본문에서 멈춘 경우가 여기로 온다 → 실패.\
   `ExecutionException` — 교환이 예외로 끝났다. 연결 거절 · 연결 시간 초과 · 응답 시간 초과 · 끊김 · 주소를 풀지 못함이 원인 예외로 감싸여 온다 → 실패.\
   고치기 전에는 `send` 가 직접 던지는 `IOException` 과, 감싸이지 않고 올라오는 주소 해석 예외를 따로 잡았다 — `get` 으로 기다리면 둘 다 `ExecutionException` 하나로 모인다.\
   `finally` 의 `cancel(true)` — 제한을 넘겨 포기한 교환이 뒤에서 계속 본문을 기다리지 않게 거둔다. 이미 끝난 future 에는 아무 일도 하지 않으므로 늘 불러도 된다.\
   사건의 테스트는 취소 뒤 서버 쪽 연결이 닫히는 것을 값으로 보았다(JDK 21). 오래 돌렸을 때의 스레드 수는 확인하지 못했다.
   > **future** — 아직 끝나지 않은 비동기 결과를 가리키는 객체. `get(제한, 단위)` 는 제한까지만 기다리고 `TimeoutException` 을 던진다.

5. **새 테스트가 "끝나지 않음"을 실제로 잡는지 확인하려는 것이다.**\
   테스트는 머리글 뒤 멈추는 시험 서버를 두고 "정해진 시간 안에 확인이 끝났고, 결과가 실패다"를 단언한다 — 시간 안에 끝나지 않으면 "5초가 지나도 헬스 확인이 끝나지 않았다"로 실패하게 했다.\
   고치기 전 코드에서 새 테스트 둘이 바로 그 문장으로 실패했고, 고친 뒤 통과했다.\
   고친 줄 `get(제한, 단위)` 를 `get()` 으로 되돌리자 그 테스트 묶음 9개 가운데 2개가 실패했다 → 되돌린 뒤 전체 통과.\
   단언이 "결과가 실패다"만 보고 시간을 보지 않으면 테스트 자체가 끝나지 않거나 테스트 도구의 시간 제한에 기대게 된다 — 기다림의 상한을 테스트 안에 둔다.

6. **이름이 아니라 구간을 확인한다 — 설명서·변경 기록을 읽고, 모호하면 멈추는 서버로 잰다.**\
   같은 "시간 제한"도 연결만 재는 것, 머리글까지 재는 것, 두 번의 읽기 사이 간격을 재는 것(조금씩 꾸준히 보내면 넘지 않는다), 교환 전체를 재는 것이 다르다.\
   확인 방법은 구간마다 멈추는 시험 서버다 — 연결을 받지 않는 서버 · 머리글을 보내지 않는 서버 · 머리글 뒤 본문에서 멈추는 서버 · 아주 천천히 흘리는 서버.\
   전체 기한이 필요하면 시작 시각 하나를 기준으로 호출하는 쪽이 건다(이 사례의 `get(제한, 단위)`).
   > **읽기 시간 제한(read timeout)** — 보통 "한 번의 읽기가 기다리는 최대 시간"이라 읽기 사이 간격을 잰다. 전체 기한이 아니다.

## 문제 구조 (추상화 코드)

### 증상

운영에서 겪기 전에, 상태 관리 코드를 새로 붙이며 코드를 따라 읽다가 찾고 시험 서버로 재현한 결함이다.\
재현에서 드러난 증상은 이렇다.

- 머리글 뒤 본문에서 멈추는 서버를 상대로, 주기 헬스 확인 하나가 8초가 지나도 끝나지 않았다 — 예외도 실패 결과도 나오지 않았다.
- 완료된 확인 수가 0 에서 늘지 않았고, 상태는 꺼짐에 머물렀다.
- 이 상태에서는 뒤쪽 서버가 살아나도 켜짐을 적을 확인이 돌지 않으므로, 프로세스를 다시 띄울 때까지 모든 요청이 대체 경로로 간다.

### 진단의 차례

1. 확인이 "끝나지 않을 수 있는가"를 의심했다 — 확인은 `send` 한 번이고 요청 시간 제한이 걸려 있어 "반드시 끝난다"고 가정하고 있었다.
2. 그 가정을 시험 서버로 깼다 — 상태 줄과 머리글을 곧바로 보내고 본문에서 멈추는 서버.\
   → 8초 뒤에도 확인이 끝나지 않음 · 완료된 확인 수 0 · 상태 꺼짐.
3. 끝나지 않는 확인이 왜 상태를 가두는지 따졌다 — 스케줄이 fixed delay 라 그 확인 뒤의 차례가 예약되지 않고, 꺼짐 → 켜짐을 적는 곳은 주기 확인뿐이며, 켜짐 → 꺼짐은 요청 경로의 연결 실패도 적는다.\
   반대 방향(늦게 끝난 확인의 성공이 방금의 연결 실패를 덮는 것)은 켜짐 쪽으로만 덮고 다음 요청이 실패하면 다시 꺼짐이 되므로 갇히지 않는다.
4. 다른 주기 작업까지 막는지 확인했다 — 스케줄러가 작업마다 가상 스레드를 써서 막지 않았다(실행으로 확인). 막힌 것은 그 확인 자신의 다음 차례다.
5. 원리를 JDK 쪽에서 확인했다 — 요청 시간 제한은 머리글까지(OpenJDK 변경 제안의 문장), 본문은 재지 않는다.

### 변형 A — 요청 시간 제한만 믿고 `send` 로 확인한다

① 문제 코드
```kotlin
class HealthProbe(private val client: HttpClient, private val healthUri: URI, private val timeout: Duration) {
    fun isUp(): Boolean {
        val request = HttpRequest.newBuilder(healthUri)
            .timeout(timeout)                                   // 머리글까지만 잰다
            .GET().build()
        return try {
            client.send(request, HttpResponse.BodyHandlers.discarding()).statusCode() == 200
                                                                // 머리글 뒤 본문에서 멈추면 여기서 끝나지 않는다
        } catch (_: IOException) {
            false
        } catch (_: UnresolvedAddressException) {
            false                                               // 감싸이지 않고 올라오는 주소 해석 실패
        }
    }
}

class ServerState(private val probe: HealthProbe) {
    @Volatile var up = true

    @Scheduled(fixedDelay = CHECK_INTERVAL)                     // 앞 확인이 끝난 뒤에야 다음 확인이 예약된다
    fun check() { up = probe.isUp() }                           // 꺼짐 → 켜짐을 적는 유일한 곳

    fun onConnectFailure() { up = false }                       // 요청 경로도 꺼짐을 적는다
}
```

② 고친 코드
```kotlin
class HealthProbe(private val client: HttpClient, private val healthUri: URI, private val timeout: Duration) {
    fun isUp(): Boolean {
        val request = HttpRequest.newBuilder(healthUri)
            .timeout(timeout)
            .GET().build()
        val response = client.sendAsync(request, HttpResponse.BodyHandlers.discarding())
        return try {
            response.get(timeout.toMillis(), TimeUnit.MILLISECONDS).statusCode() == 200
                                                                // 한 번의 교환 전체에 제한
        } catch (_: TimeoutException) {
            false                                               // 제한을 넘었다 — 머리글 뒤 본문에서 멈춤 포함
        } catch (_: ExecutionException) {
            false                                               // 연결 거절 · 연결/응답 시간 초과 · 끊김 · 주소를 풀지 못함
        } finally {
            response.cancel(true)                               // 끝난 것에는 영향 없음 · 남은 교환을 거둔다
        }
    }
}
```
무엇이 깨졌나: "시간 제한을 걸었으니 확인은 반드시 끝난다"는 가정 — 제한이 재는 구간이 교환 전체가 아니라 머리글까지였다.\
그 가정이 fixed delay 와 "꺼짐 → 켜짐을 적는 주체 하나"와 만나, 끝나지 않는 확인 하나가 상태를 꺼짐에 가두었다.

### 변형 B — 테스트가 "끝나지 않음"을 잡는지

① 문제 코드
```kotlin
@Test
fun stalledBodyIsDown() {
    val server = startServer { exchange -> exchange.sendHeaders(200); /* 본문에서 멈춤 */ }
    assertFalse(probeFor(server).isUp())                        // 끝나지 않으면 테스트도 끝나지 않는다
}
```
② 고친 코드
```kotlin
@Test
fun stalledBodyIsDownWithinLimit() {
    val server = startServer { exchange -> exchange.sendHeaders(200); /* 본문에서 멈춤 */ }
    val result = runAsync { probeFor(server, timeout = SHORT).isUp() }
    val finished = result.awaitAtMost(LIMIT)                    // 기다림의 상한을 테스트 안에 둔다
    assertTrue(finished, "LIMIT 이 지나도 헬스 확인이 끝나지 않았다")
    assertFalse(result.value)
}
```
무엇이 깨졌나: 시간을 보지 않는 단언은 "끝나지 않음"을 실패로 만들지 못한다.\
고친 줄을 `get()` 으로 되돌렸을 때 이 꼴의 테스트 둘이 실패하는 것을 보아, 테스트가 그 줄을 지킨다는 것을 확인했다.

## 검증 기록
- 2026-12-17: 사건 기록 대조·추상화. 재현 값(8초 뒤에도 끝나지 않음 · 완료된 확인 0 · 상태 꺼짐)과 고장 내기 결과(9개 가운데 2개 실패)는 사건 기록의 값이다.\
  원리는 JDK 21 `HttpRequest.Builder.timeout` 설명서(https://docs.oracle.com/en/java/javase/21/docs/api/java.net.http/java/net/http/HttpRequest.Builder.html)와 OpenJDK 변경 제안(https://github.com/openjdk/jdk/pull/27469 — JDK-8208693)의 문장으로 확인했다.\
  확인하지 못한 것: 본문까지 넓힌 변경이 들어간 JDK 판 · 취소를 오래 반복했을 때의 스레드 수.
