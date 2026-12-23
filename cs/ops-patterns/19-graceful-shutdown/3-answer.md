# ops-patterns/19-graceful-shutdown — 정답

## 정답

<!-- 1-question.md 의 번호·문구와 1:1 대응. -->

**A. 문제 (AbruptServer · GracefulServer 의 TODO)**

### 1. TODO 1 — AbruptServer.stop

정답 코드 (impl/AbruptServer.java):

```java
int abandoned;
synchronized (this) {
    phase = Phase.STOPPED;
    abandoned = inFlight.size();
    inFlight.clear();
}
// 기다린 시간 0. 남은 것은 그냥 버렸다.
return ShutdownReport.timedOut(0, 0, abandoned, rejected.get());
```

- "틀린 곳이 없다": **예외도 안 나고 로그도 안 남는다.**\
  코드를 읽어서는 결함을 지목할 수 없다 — 시키는 대로 멈췄을 뿐이다.\
  사고는 코드가 아니라 **안 한 일**(기다리지 않은 것)에 있다.
- 클라이언트 쪽: **타임아웃이나 연결 끊김**으로만 보인다.\
  그래서 원인을 서버가 아니라 **네트워크에서** 찾게 된다 — "배포하면 가끔 오류가 난다"로 몇 달을 보내는 이유다.
- 진짜 문제: **버리는 것이 아니라 보고하지 않는 것**이다.\
  잃은 것을 안 세면 잃는지도 모른다.
- 세는 이유: 즉시 종료를 **관측 가능**하게 만들기 위해서다.\
  이 클래스도 `abandoned` 는 센다 — 그래서 우아한 종료와의 차이가 "기다림"뿐임이 드러난다.

> **즉시 종료(abrupt stop)** — 하던 일을 안 기다리고 그냥 멈추는 것. 처리 중 요청이 조용히 사라진다.\
> 예: 보고가 `0ms 기다렸는데 10건이 남았다` 로 나온다.

- 보고 문장: **`0ms 기다렸는데 10건이 남았다`** (ShutdownReport.toString 의 timedOut 형식).

### 2. TODO 2 — GracefulServer.accept

정답 코드 (impl/GracefulServer.java):

```java
AbruptServer.requireId(requestId);
if (phase != Phase.RUNNING) {
    // DRAINING 이든 STOPPED 든 새 요청은 안 받는다.
    rejected.incrementAndGet();
    return false;
}
if (!inFlight.add(requestId)) {
    throw new IllegalArgumentException("이미 처리 중이다: " + requestId);
}
accepted.incrementAndGet();
return true;
```

- 받으면 안 끝나는 이유: 배수는 `inFlight == 0` 을 기다리는데, 기다리는 동안 계속 받으면 **0 이 되지 않는다.**\
  바쁜 서비스에서는 **영원히 안 끝난다** — 기한이 있어도 매번 timedOut 으로 끝난다.

> **드레이닝(draining, 배수)** — 새 요청은 거절하고 처리 중인 것만 끝내는 단계.\
> 예: DRAINING 이면 새 요청을 rejected 로 세어 거절하고 남은 것이 0 이 되기를 기다린다.

- 세는 것: **rejected**(거절 수).\
  보고에 실려서 "배수 중에 몇 건이 튕겼나" = **로드밸런서에 제때 알렸는가**를 판단하는 근거가 된다.
- 두 번 받으면 던지는 이유: `inFlight` 는 **처리 중인 것을 세는 집합**이다.\
  중복을 조용히 무시하면 나중에 `complete` 가 한 번만 와서 집합이 어긋나고, **배수가 0 이 되는 시점이 틀어진다.**

> **in-flight(처리 중)** — 받았지만 아직 응답을 못 준 요청. 이 수가 0이 되기를 기다리는 것이 배수다.\
> 예: 처리 중 10건이 남은 채로 멈추면 그 10건이 조용히 사라진다.

### 3. TODO 3 — GracefulServer.shutdown

정답 코드:

```java
long startedAt = ticker.nowMillis();
int alreadyCompleted;
synchronized (this) {
    // 먼저 막는다. 이 순서가 계약이다.
    phase = Phase.DRAINING;
    alreadyCompleted = (int) completed.get();
}

while (true) {
    long waited = ticker.nowMillis() - startedAt;
    int remaining;
    synchronized (this) { remaining = inFlight.size(); }

    if (remaining == 0) {
        synchronized (this) { phase = Phase.STOPPED; }
        return ShutdownReport.clean(waited,
                (int) completed.get() - alreadyCompleted, rejected.get());
    }
    if (waited >= timeoutMillis) {          // 이상이다. 초과면 주기만큼 더 기다린다
        int abandoned;
        synchronized (this) {
            phase = Phase.STOPPED;
            abandoned = inFlight.size();
            inFlight.clear();
        }
        // 버리는 것은 같은데 몇 개를 버렸는지 아는 것이 다르다.
        return ShutdownReport.timedOut(waited,
                (int) completed.get() - alreadyCompleted, abandoned, rejected.get());
    }
    ticker.sleep(pollMillis);
}
```

- 한 단계로 하면: **새 요청을 막는 것**과 **하던 일을 끝내는 것**이 섞인다 — 그러면 **둘 중 하나를 반드시 잘못한다**(안 막고 기다리거나, 막으면서 하던 일도 버리거나).

> **우아한 종료(graceful shutdown)** — 새 요청을 막고, 하던 일을 끝내고, 기한이 지나면 세어서 버리고 끝내는 종료.\
> 예: RUNNING → DRAINING → STOPPED 세 단계로 나눠서 한다.

- 막는 것이 먼저인 이유: 안 막고 기다리면 **기다리는 동안 계속 들어와 처리 중인 것이 0 이 되지 않는다.**
- 기한이 없으면: 하나가 안 끝날 때 **영원히 기다린다** → 오케스트레이터가 **SIGKILL** 을 보내고, 그때는 **보고할 기회도 없이** 죽는다.

> **기한(deadline/timeout)** — 배수를 기다려주는 최대 시간. 최악 요청 기준으로 잡는다 — 평균이면 절반이 잘린다.\
> 예: 요청이 500ms 걸리면 기한 400ms 에서 3건을 잃고 600ms 에서 0건이 된다.

> **오케스트레이터(orchestrator)** — 컨테이너를 배포·재시작하는 관리자(쿠버네티스 등). SIGTERM을 보내고, 종료를 시작한 때부터 잰 유예 시간이 지나면 SIGKILL을 보낸다.\
> 예: 영원히 안 끝나는 프로세스에 SIGKILL 을 보내 보고 없이 죽인다.

- `>` 로 쓰면: 기한에 정확히 도달한 순간에 안 끝내고 **확인 주기(pollMillis)만큼 더 기다린다** — 기한이 기한이 아니게 된다.
- 누적 보고의 손실: 종료와 상관없는 숫자가 되어 **기한이 맞는지 판단할 근거가 사라진다**(평소 처리량이 섞인다).\
  그래서 종료 시작 시점의 **`completed` 누적값을 기억해 두고**(`alreadyCompleted`) 보고할 때 빼준다.
- 즉시 종료와의 같음/다름: 버리는 것은 **같다.**\
  다른 것은 **몇 개를 버렸는지 아는 것**(`abandoned` 를 세어 timedOut 으로 보고).

> **abandoned(버린 건수)** — 기한이 지나 버린 처리 중 요청의 수. 세어서 보고하는 것이 즉시 종료와의 차이다.\
> 예: 남은 것을 세고 비운 뒤 timedOut 으로 보고한다.

- `ticker.sleep` 인 이유: 시간을 주입받았기 때문이다 — 테스트가 **10초를 실제로 안 기다린다.**\
  그리고 "시계를 주입하기로 한 이상 **일도 시계에 태워야** 한다"(README 생각해볼 것 7).

> **시계 주입(Ticker)** — 시간과 대기를 인터페이스로 받아 테스트가 가짜 시계로 시간을 감게 하는 것.\
> 예: 테스트가 10초를 실제로 안 기다리고 시계만 감으면 된다.

- 두 종료 조건: **① 남은 것이 0 인가**(→ clean) **② 기다린 시간이 기한 이상인가**(→ timedOut).\
  **0 인지를 먼저 본다** — 기한에 딱 맞춰 다 끝났으면 clean 이어야지 실패로 보고하면 안 된다.

### 4. TODO 4 — GracefulServer.isHealthy

정답 코드:

```java
return phase == Phase.RUNNING;
```

- 안 알리면: 로드밸런서가 **계속 요청을 보내고 그 요청들이 전부 거절된다.**\
  서버는 우아하게 종료했는데 **사용자는 오류를 본다.**

> **헬스체크(health check)** — 로드밸런서가 주기적으로 "건강하냐"고 묻는 것. DRAINING이면 false를 줘야 트래픽이 빠진다.\
> 예: `phase == Phase.RUNNING` 이 아니면 false 를 준다.

- 그림:
  ```text
  안 알리면:                              알리면:
  LB ──요청──> [DRAINING] → 전부 거절       LB: isHealthy()=false 를 보고
  사용자가 오류를 본다                      트래픽을 다른 서버로 뺀다
  ```
- 판정식: **`phase == Phase.RUNNING`** — DRAINING 도 STOPPED 도 건강하지 않다.

**B. 개념**

### 5. 잃은 것을 세는 것

- 지표: **배포 직후 오류율**로만 나타난다.\
  서버에는 아무 흔적이 없으니 **원인을 엉뚱한 데서 찾게 된다**(네트워크·클라이언트).
- clean / timedOut 을 나누는 이유: **깨끗하게 끝났는지가 이 record 의 요점**이다 — 시간 안에 못 끝낸 일이 있으면 그것을 숨기면 안 된다.
- 숨기면: **배포할 때마다 조용히 요청이 사라지고 아무도 그것을 모른다.**

### 6. 기한을 얼마로 잡나

- 손실(README 실측, 요청 500ms): 기한 **100ms → 3건** / **400ms → 3건** / **600ms → 0건**.
- 평균으로 잡으면: **절반이 잘린다**(평균보다 오래 걸리는 요청이 대략 절반이니까 — 분포가 한쪽으로 치우치면 그 비율은 달라진다).\
  이 측정은 요청 셋이 모두 500ms 라, 그보다 짧은 400ms 에서는 3건을 전부 잃는다.
- 기준: **"제일 오래 걸리는 요청"** — 최악 케이스보다 길게 잡아야 0 이 된다.
- 기한 0: **안 기다린다** = 즉시 종료와 같다.\
  다른 것은 **세어서 보고한다**는 점뿐이다.

### 7. 한계

- 시작점: 이 상자는 **"신호를 받았다"부터** 시작한다.\
  실제로는 **그 앞이 더 자주 문제**다.
- 신호를 못 받는 경우 셋: ① **SIGTERM 핸들러를 안 걸었다** ② **컨테이너가 PID 1 이라 기본 핸들러가 없다** ③ **프로세스 매니저가 SIGKILL 을 먼저 보낸다.**\
  그러면 아무리 잘 만든 `shutdown` 도 안 불리고, **증상이 즉시 종료와 똑같다.**

> **SIGTERM** — "정리하고 끝내라"는 신호. 핸들러를 걸어야 shutdown이 불린다.\
> 예: 핸들러를 안 걸면 증상이 즉시 종료와 똑같아진다.

> **SIGKILL** — "그냥 죽어라"는 신호. 잡을 수 없어서 보고할 기회도 없다.\
> 예: 프로세스 매니저가 이것을 먼저 보내면 shutdown 이 아예 안 불린다.

- 30초 배치: **어떤 기한으로도 못 지킨다** — 기한을 30초로 잡으면 배포가 30초씩 멈추고, 짧게 잡으면 그 배치를 잃는다.
- 한 문장: **우아한 종료는 짧은 요청을 지키는 것이지 긴 작업을 지키는 것이 아니다.**
- 긴 작업: **07번 아웃박스처럼 저장해두고 따로 도는 구조로 옮겨야 한다** — 요청 처리 안에 두지 않는다.

### 8. 만들면서 배운 것

- 안 잡힌 변종: `complete` 의 **`notifyAll`** 이다.\
  이 구현의 대기 루프는 `wait` 가 아니라 **주기적으로 확인하는 방식**(폴링)이라 **부를 사람이 없었다** — 즉 **죽은 코드**였고, 없애도 아무 테스트가 안 깨진다.

> **폴링(polling, 주기 확인)** — wait/notify 대신 일정 간격으로 조건을 다시 확인하는 대기 방식.\
> 예: 이 구현의 대기 루프가 이 방식이라 notifyAll 은 죽은 코드였다.

- 대신 한 일: **그 줄을 지웠다.**\
  근거는 "안 쓰는 장치를 두면 읽는 사람이 **'누군가 wait 하고 있다'고 잘못 읽는다**" — 테스트를 억지로 만드는 것보다 오해의 씨앗을 없애는 쪽이 낫다.
- 가짜 시계 + 실제 스레드: **시계가 순식간에 감기는 동안 스레드가 못 따라와서 결과가 매번 달랐다**(플레이키 테스트).
- 규칙: **시계를 주입하기로 한 이상 일도 시계에 태워야 한다** — 그래서 `shutdown` 이 `ticker.sleep` 으로 기다리고, 테스트는 시계만 감으면 된다.

### 9. 연결

- 마지막인 이유: **앞의 열여덟 상자가 만든 것들이 종료 순간에 어떻게 무너지는지**가 이 상자의 내용이기 때문이다 — 다른 모든 패턴의 전제(프로세스가 하던 일을 끝낸다)를 다룬다.
- 무력해지는 이유: **재시도도 아웃박스도 사가도, 프로세스가 하던 일을 버리고 죽으면 소용이 없다.**\
  그 장치들은 전부 "살아서 다음 단계를 밟는 것"을 전제로 한다.
- 07번의 보완: 긴 작업을 **요청 처리 안이 아니라 DB(아웃박스)에 저장**해두면, 프로세스가 죽어도 상태가 남고 다음 프로세스가 이어서 한다 — 종료 기한 안에 끝낼 필요 자체가 없어진다.
- 결론 한 문장: **실패는 없앨 수 없고, 무엇을 잃을지 고를 수 있을 뿐이다. 그리고 고르지 않으면 제일 나쁜 것을 잃는다 — 대개 조용히.**

**C. 통일 골격 (Claude 초안 2026-09-28)**

### 10. (C1) 가게 문 닫기의 "팻말 걸기·손님 끝까지 대접·마감 정리"는 각각 어느 상태·동작이고, 팻말을 밖에서 못 보면 무슨 일이 생기는가?
A: 팻말 걸기 = DRAINING으로 바꾸고 새 요청을 거절하기(막는 것이 먼저), 손님 끝까지 대접 = 처리 중이 0이 될 때까지 기다리기, 마감 정리 = 기한이 되면 남은 것을 세어서 버리고 STOPPED.\
팻말을 밖(로드밸런서)에서 못 보면 — `isHealthy()`가 계속 true면 — 트래픽이 계속 들어와 전부 거절된다. 서버는 우아하게 종료했는데 사용자는 오류를 본다.

### 11. (C2) 쿠버네티스의 `preStop`·`terminationGracePeriodSeconds`·readiness probe는 이 노트의 어느 단계에 대응하는가?
A: `preStop`은 SIGTERM 직전에 도는 훅 — DRAINING으로 바꾸고 로드밸런서가 알 때까지 잠깐 기다리는 자리(전파 대기).\
`terminationGracePeriodSeconds`는 종료가 시작된 때부터 SIGKILL까지의 유예다 — `preStop`이 돌기 전부터 세므로, 전파 대기와 이 노트의 배수 기한이 함께 그 안에 들어가야 보고할 기회가 있다.\
readiness probe는 `isHealthy()` — false를 주면 서비스 엔드포인트에서 빠져 트래픽이 안 온다(삭제로 종료가 시작된 Pod는 probe와 상관없이 EndpointSlice에서 `ready`가 false로 바뀐다 — Service에 `publishNotReadyAddresses`를 켠 경우는 예외).

### 12. (C3) 우아한 종료를 실제 시스템에 붙일 때 이 노트의 코드 밖에 있는데 사고가 가장 많이 나는 두 단계는 무엇인가?
A: ① 종료 신호를 받게 만드는 것 — SIGTERM 핸들러가 없거나 컨테이너 PID 1이라 신호가 무시되면 아무리 잘 만든 `shutdown`도 안 불리고 증상은 즉시 종료와 같다.\
③ 알린 뒤 로드밸런서가 알 때까지 기다리는 것 — 전파 시간을 안 기다리면 그 사이 들어온 요청이 전부 거절된다.\
둘 다 코드가 아니라 배포·인프라 설정의 문제라 테스트로 안 잡힌다.

### 13. (C4) `isHealthy()`를 false로 바꿨는데도 배포마다 502가 튄다면 무엇 사이의 시간이 문제이고, 대처는?
A: "알렸다"와 "로드밸런서가 알았다" 사이의 시간이다 — 헬스체크 주기 × 실패 임계만큼 로드밸런서는 계속 보내고 서버는 거절한다.\
DRAINING으로 바꾼 뒤 그 전파 시간만큼 기다렸다가 거절을 시작하고(`preStop`의 sleep), readiness 주기·임계를 그 시간에 맞춘다.\
DRAINING 중 거절 수가 0이 아니면 이 문제다.

### 14. (C5) `shutdown` 로그가 중간에 끊기고 `abandoned` 보고가 없다면 어떤 두 값의 관계가 잘못된 것인가?
A: 오케스트레이터의 유예 시간과 서버의 배수 기한이다 — 유예가 전파 대기 + 기한보다 짧으면 SIGKILL이 먼저 와서 보고할 기회 없이 죽는다.\
유예 시간 ≥ 전파 대기 + 배수 기한 + 여유로 잡고, 서버의 기한은 유예에서 역산한다.\
한쪽만 바꾸면 다시 어긋난다.

### 15. (C6) `accept`를 막았는데 DRAINING 중에도 요청이 들어온다면 무엇을 빠뜨린 것이고, 어떻게 닫는가?
A: 이미 열린 연결(HTTP keep-alive·HTTP/2)이다 — 새 연결만 막았고, 살아 있는 연결로 클라이언트가 다음 요청을 계속 실어 온다.\
DRAINING에 들어가면 열린 연결에 `Connection: close`(HTTP/1.1)나 GOAWAY(HTTP/2)를 보내 클라이언트가 다른 서버로 옮기게 하고, 유휴 연결은 닫는다.\
처리 중 요청의 연결은 응답을 준 뒤에 닫는다.

## 근거

- 기준 소스: `/home/jun/project/myway/ops-patterns/19-graceful-shutdown/impl/AbruptServer.java`, `impl/GracefulServer.java`
- TODO 없는 조각: `src/main/java/com/ops/shutdown/Phase.java`, `ShutdownReport.java`(clean/timedOut), `Ticker.java`
- 문제 원문: `src/main/java/com/ops/shutdown/` 의 TODO 1\~4, `README.md` "특히 생각해볼 것" 1\~7
- 테스트: `src/test/java/com/ops/shutdown/ShutdownTest.java`, `FakeTicker.java`, `ScriptedTicker.java`

## 실행 환경

기준 소스는 문서가 아니라 코드다 (`/home/jun/project/myway/ops-patterns/19-graceful-shutdown/impl/`).
