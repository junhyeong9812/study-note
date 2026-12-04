# issue/testing/reconcile-across-vantage-points — 정답

태그: `silent-failure` · `test-reliability`

## 정답
<!-- 질문 1:1 대응 -->

1. **닿지 않는다 — "받은 수"에서 큐에서 취소된 호출이 빠진다.**\
grpc-java(1.84.1)의 서버는 들어온 스트림마다 호출 시작을 실행기에 넣고, unary 호출의 처리 코드는 요청을 다 받은 뒤(halfClose)에 부른다.\
실행기 큐에서 기다리는 동안 부른 쪽이 끊거나 받은 기한이 지나 호출이 취소되면, halfClose 처리에서 "이미 취소됨"을 보고 처리 코드를 부르지 않고 돌아간다(`ServerCallImpl.ServerStreamListenerImpl.halfClosed`).\
그래서 처리 코드 입구의 기록으로 센 "받은 수"는 서버에 온 호출보다 적다 — 빠진 호출은 시각 기록도, 처리 코드 안에서 넣는 장애의 셈도 남기지 않는다.

2. **처리 코드 밖에서 온 수와 견줬기 때문에 343건이 드러났다.**\
"온 호출 3000"은 전송 대조의 수였고, "넣을 지연 1200"은 부하 쪽 정답(어떤 요청에 장애를 넣으라고 지시했는지)에서 나온 수였다 — 둘 다 처리 코드 밖의 관찰이다.\
처리 코드의 기록 2657·장애 셈 857과 어긋나 실행이 불일치로 끝났고, 차이 343건이 "실행기 큐에서 기다리다 위가 끊은 호출"이었다.\
만약 기대 수까지 처리 코드의 기록에서 만들었다면(예: "기록된 호출 가운데 장애 지시가 있는 것"), 두 수는 같은 343건을 함께 빠뜨려 맞았을 것이다.\
고친 것: 서버가 처리 코드 전에 취소된 호출을 따로 세고(취소 통지는 오는데 halfClose 없이 끝난 호출), 대조 규칙을 "받은 수 = 기록 수 + 처리 전 취소 수"로 바꿨으며, 가라앉기(끝났다고 판정하기)가 큐에서 기다리는 호출까지 기다리게 했다.

3. **런타임 소스로 빠짐 경로를 확인했고, 전송 층의 거절은 남는다.**\
"들어온 수"와 "처리 전 취소 수"를 같은 서버 인터셉터에서 세면, 런타임이 큐에서 취소된 호출에 인터셉터를 부르지 않을 때 두 수에서 함께 빠져 대조가 조용히 맞는다 — 리뷰에서 나온 걱정이다.\
grpc-core 1.84.1 소스에서 확인한 것: 서버는 들어온 스트림마다 메서드 찾기와 호출 시작을 **어떤 콜백보다 먼저** 직렬 실행기에 넣고, 호출 시작은 문맥이 이미 취소됐는지 보지 않고 `startCall`(인터셉터의 `interceptCall`)을 부른다. 건너뛰는 것은 메서드를 찾지 못했을 때뿐이다. 그 뒤 취소는 `onCancel`로 온다 — 그래서 큐에서 취소된 호출도 두 수를 모두 거친다.\
그래도 함께 빠지는 것: 스트림이 서버의 호출 처리에 닿기 전에 전송 층이 거절한 스트림(HTTP/2 동시 스트림 상한 등)과 압축 해제기를 찾지 못해 바로 닫힌 스트림이다 — 서버의 어느 수에도 없다.\
이것은 "부른 쪽의 나간 수 = 불린 쪽의 들어온 수"를 견줘야 보이는데, 이 대조는 서비스마다 자기 기록과만 견주므로 잡지 못한다 — 고치지 않고 한계로 적었다.

4. **아무것도 말하지 않는다.**\
"끊기로 정한 수"와 "끊은 수"는 같은 서비스 안에서, 같은 코드가 끊는 함수를 부를 때 세는 수다.\
끊는 함수가 연결을 닫는 데 실패해 응답이 그대로 나가도(이 장애를 처음 만들 때 실제로 그랬다 — [close-without-response-fault](../../../java/tomcat/close-without-response-fault/)) 두 수는 맞는다.\
고친 대조: 끊은 수를 **위 층이 본 결과**와 늘 견준다 — 위 서비스의 호출 기록에서 "응답 없음·입출력 오류로 결과 모름"인 시도 수, 가장 앞 층이면 클라이언트가 응답을 받지 못한 요청 수다. 응답이 나가 버리면 위 층은 성공을 보므로 차이가 생긴다.

5. **선의 양 끝을 견준다.**\
사례 A: 서버 처리 코드의 기록 ↔ 처리 코드 밖의 수(전송 대조의 들어온 수, 부하 쪽 정답의 장애 지시). 같은 인터셉터 안의 두 수는 런타임 소스로 빠짐 경로를 확인한 뒤에만 믿었다.\
사례 B: 장애를 넣은 쪽(아래 서비스)의 셈 ↔ 장애를 겪은 쪽(위 서비스·클라이언트)의 관찰.\
같은 지점에서 센 두 수는 "그 지점에 닿았다"는 조건을 공유한다 — 그 지점에 닿지 않은 것, 그 지점의 코드가 잘못 믿은 것은 두 수에서 똑같이 빠진다. 다른 지점의 수만이 그 공유된 가정 밖에 있다.
   > **관찰 지점(vantage point)** — 사건을 세는 자리. 같은 사건이 지나는 경로의 서로 다른 자리에서 세어야 한 자리의 빠짐이 차이로 드러난다.

6. **대조를 일부러 어긋나게 만들어 실패하는지 본다.**\
대조 규칙마다 "한쪽에서만 빠진 입력"(기록 하나 지우기, 위 층 관찰 하나 바꾸기)으로 불일치가 나는지 테스트로 고정하고, 규칙의 줄을 고장 내 테스트가 빨강이 되는지 본다.\
사례 A의 대조는 실제 실행에서 343건 어긋남으로 한 번 실패해 이빨이 있음을 보였다.\
사례 B의 고친 대조는 위 층 관찰의 세 출처(위 서비스의 시도 기록·클라이언트의 응답 없음 등)마다 단위 테스트로 고정했다. 다만 "응답이 실제로 나간" 실제 실행으로 새 대조가 실패하는지는 돌려 보지 않았다 — 그런 일이 실제로 있었다는 것(장애를 처음 만들 때 응답 201과 본문이 왔다)이 이 대조가 필요한 근거다.

## 문제 구조 (추상화 코드)

### 변형 A — 처리 코드 입구에서 "받은 수"를 센다
① 문제 코드
```kotlin
class Handler : ServiceImplBase() {
    override fun call(req: Req, out: StreamObserver<Res>) {
        records.add(Timing(req.id, startUs = nowUs()))      // 받은 수 = 이 기록의 수
        faults.applyIfDirected(req)                         // 장애 셈도 여기서
        // ...
    }
}
// 대조: 기록 수 == 서버에 온 호출 수 ?   → 큐에서 취소된 호출은 여기 오지 않는다
```
② 고친 코드
```kotlin
class InboundCounter : ServerInterceptor {
    override fun <Q, S> interceptCall(call: ServerCall<Q, S>, h: Metadata, next: ServerCallHandler<Q, S>): ServerCall.Listener<Q> {
        inbound.incrementAndGet()                            // 큐에 들어가기 전, 취소 여부와 상관없이 불린다(런타임 소스로 확인)
        var halfClosed = false
        return object : SimpleForwardingServerCallListener<Q>(next.startCall(call, h)) {
            override fun onHalfClose() { halfClosed = true; super.onHalfClose() }
            override fun onCancel() { if (!halfClosed) cancelledBeforeHandler.incrementAndGet(); super.onCancel() }
        }
    }
}
// 대조: inbound == records + cancelledBeforeHandler
// 남은 빠짐(한계): 전송 층이 거절한 스트림 — 부른 쪽의 나간 수와 견줘야 보인다
```
무엇이 깨졌나: "서버가 받은 일"을 "처리 코드가 본 일"로 셌고, 런타임은 큐에서 취소된 일을 처리 코드에 넘기지 않았다.

### 변형 B — 장애를 넣은 쪽이 자기 셈으로 장애를 확인한다
① 문제 코드
```kotlin
if (dropDecider.decide(req.id, directive)) {
    closeWithoutResponse(response)       // 실패해도 예외 없이 지나갈 수 있다(응답이 나감)
    dropped.incrementAndGet()
}
// 대조: decided == dropped  → 같은 서비스 안의 두 수 — 응답이 나가도 통과
```
② 고친 코드
```kotlin
// 분석: 끊은 수를 위 층이 본 결과와 견준다
val observedAbove = if (layer.isFirst) clientAnswers.count { it.status == 0 }
                    else upstreamAttempts.count { it.outcome == Unknown.IO && it.target == layer }
check(dropped[layer] == observedAbove) { "끊었다고 센 수와 위 층이 응답 없음으로 본 수가 다르다" }
```
무엇이 깨졌나: 장애가 "일어났다"를 장애를 넣는 코드의 셈으로 확인해, 넣기가 실패한 경우를 볼 자리가 없었다.

## 관련 카드
- [silent-failure-vs-artifact](../../reliability/silent-failure-vs-artifact/) — 성공 표시는 산출물이 아니다. 여기서는 "맞는 대조"가 성공 표시 노릇을 했다.
- [green-masking](../green-masking/) — 초록불은 실패할 수 있었을 때만 증거다. 같은 자리 대조는 실패할 수 없는 단언과 같은 꼴이다.
- [close-without-response-fault](../../../java/tomcat/close-without-response-fault/) — 변형 B의 장애를 넣는 쪽의 기전.

## 검증 기록
- 2026-12-04: 사건 기록·측정 규칙 문서·결과 문서 대조·추상화. 큐에서 취소된 호출이 처리 코드에 닿지 않는 것은 한 번의 스모크(3000 = 2657 + 343)와 grpc-core 1.84.1 소스로, 인터셉터가 취소 여부와 상관없이 불리는 것은 소스로만 확인했다. 전송 층이 거절한 스트림의 몫은 재지 않았다.
