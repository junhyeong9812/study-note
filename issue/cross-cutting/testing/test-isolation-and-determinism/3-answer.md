# issue/testing/test-isolation-and-determinism — 정답

태그: `test-reliability`

## 정답
<!-- 질문 1:1 대응 -->

1. **재사용 픽스처의 대가.** reuse 컨테이너는 이전 실행과 **다른 브랜치**의 상태(마이그레이션 이력·잔여 데이터)를 그대로 들고 있다.\
다른 브랜치가 V38을 먼저 적용한 컨테이너를 재사용하면, 머지 브랜치의 V33~37은 "해결됐지만 적용되지 않은 마이그레이션"으로 검증 실패한다(가짜 실패).\
아직 배포 안 한 마이그레이션을 고치면 컨테이너에 남은 옛 체크섬과 어긋나 컨텍스트 로드가 실패하고 전 테스트가 에러가 난다.\
반대로 테스트 설정에서 필요한 옵션(자리표시자 치환 끄기)이 빠진 결함은 이미 마이그레이션이 적용된 reuse 컨테이너에선 **드러나지 않고** fresh 컨테이너에서만 파싱 실패로 표면화했다(가짜 성공).
   > **test fixture reuse** — 테스트 인프라(컨테이너 등)를 실행 사이에 살려 두고 다시 쓰는 것. 빠르지만 상태가 누적된다.

2. **전부 에러면 픽스처부터.** 통합 테스트가 한꺼번에 에러라면 코드 결함보다 **재사용 컨테이너의 누적 상태**를 먼저 의심하고, 재사용을 끄거나 컨테이너를 모두 지우고 fresh로 다시 돌려 본다.\
재사용은 설정 해시 **라벨**로 후보 컨테이너를 찾는다 — 정지된(exited) 컨테이너 하나를 지워도, 같은 해시 라벨로 **살아 있는** 컨테이너가 남아 있으면 그것이 계속 재사용돼 같은 에러가 이어진다(후보 조건의 세부는 라이브러리·버전마다 다를 수 있다).\
그래서 그 해시 라벨의 컨테이너를 `-a`(실행 중·정지 모두)로 **전부** 지워야 한다.\
컨테이너 기동 명령(옵션)을 바꾸면 해시가 바뀌어 새 컨테이너가 뜬다는 점도 알아 둔다.

3. **영속 경로 하나의 누수.** 소켓 경로만 분리하고 상태 디렉터리를 공유하면, 두 번째 인스턴스가 **하나뿐인 장부**를 함께 읽고 압축한다(실제 발생).\
새 인스턴스가 이전 인스턴스의 장부를 읽어 그 세션들을 자기 것으로 인수하면, 인수한 세션엔 실제 터미널이 없어 붙기(attach)가 거부된다 — 특정 e2e가 결정론적으로 실패한 유력 원인으로 기록됐다(확정은 아님).\
격리는 "주요 경로 몇 개"가 아니라 프로세스가 쓰는 **모든 영속 경로**여야 한다 — 테스트는 실행별 디렉터리 + 상태 디렉터리 환경변수 통째 교체로 격리했고, 테스트가 개발자의 실제 상태 디렉터리에 쓰면 안 된다는 규칙을 남겼다.

4. **happens-before 부재.** 테스트 스레드가 `close()`에서 `cancelled = true`를 쓰고 태스크 스레드가 `checkCancelled()`로 읽는데, 둘 사이에 동기화가 없으면 **어느 쪽이 먼저 보일지 보장이 없다**.\
submit 직후 바로 close하면 가끔 태스크가 먼저 게이트를 통과해 기대한 취소 예외가 나지 않는다(로컬 5만 회 중 4회, 부하 CI에선 더 잦음).\
`Thread.sleep` 마진은 확률을 낮출 뿐 여전히 타이밍 의존이고 느리다.\
테스트에서 스레드를 띄우는 지점(`doExecute`)을 오버라이드해 **태스크를 캡처만** 하고, close 후 테스트 스레드에서 직접 실행하면 순서가 구조적으로 고정된다 — 운영 취소 경로는 그대로 검증하면서 5만 회 0실패.
   > **happens-before** — 한 스레드의 쓰기가 다른 스레드의 읽기에 반드시 보이도록 보장하는 순서 관계. 락·volatile·스레드 시작/join 등이 만든다.

5. **경합을 못 만드는 하네스.** ① 작업을 `chunked()`로 나누면 충돌해야 할 **중복 쌍이 같은 스레드**에 몰려 순차 실행된다 → 인덱스 라운드로빈 배분(20/20 위반 재현).\
② 경합 창이 좁으면 적은 시도로는 안 걸린다 → 라운드 확대(500회), 배리어로 동시 출발.\
③ 가짜 시계는 순식간에 감기는데 실제 스레드가 따라오지 못해 결과가 매번 다르다.\
"시계를 주입했으면 일도 시계에 태워라" — 시계가 틱할 때 **그 틱이 작업을 촉발**하게 만들어(스크립트된 티커) 단일 스레드에서 결정적으로 진행시키라는 뜻이다.

6. **관측 시점 미확정.** 동시성 제한 1에서 같은 스레드가 두 작업을 제출하면 제한 로직이 **제출 스레드 자체를 블록**해 테스트가 멈춘다(7분 정지).\
"태스크 본문 실행됨" latch 뒤에 측정하면 permit 반납은 `finally`에 있어 아직 안 일어났을 수 있다 — 버그가 있어도 통과할 수 있다 → 태스크 스레드를 `join()`.\
`join(5000)`은 타임아웃이어도 예외 없이 반환하므로 반드시 뒤에 `isAlive() == false`를 단언한다.\
캐시의 쓰기 버퍼는 읽기 히트가 드레인을 보장하지 않으므로, 단언 전에 유계 예산 안에서 **완전 드레인**(크기가 한도 이하로 수렴할 때까지)시킨다.\
스레드 안의 예외는 `AtomicReference`로 캡처해 메인에서 단언한다 — 하네스도 검증 대상이다.

7. **시드·실데이터 결합.** 테스트가 시드 데이터의 ID·이름을 상수로 참조하면, 다른 작업의 재시드가 **컴파일 연결 없이** 그 테스트를 깬다 — 변경 범위만 도는 부분 스위트는 이 원격 결합을 보지 못한다.\
재시드 때는 시드 상수를 참조하는 테스트를 전수 grep하고, 초록 선언은 전체 스위트로 하며, 머지 후 실패는 베이스 브랜치 단독 실행으로 "우리 탓/원래 있던 탓"을 귀속한 뒤 고친다.\
시드 검증은 총 개수 대신 **결정적 노드의 존재·가시성·순서**로 단언하면 다른 시드 변경에 덜 깨진다.\
매일 갱신되는 실데이터에 정확한 개수를 단언하면 매일 실패한다 → "기대값 이상"·허용 범위 단언, 대형 쿼리에 맞춘 타임아웃, 세션 범위 클라이언트 재사용, 병렬 대신 순차 실행.\
다만 "재색인 중이면 500도 허용" 같은 완화는 그 자체가 그린 위장이 될 수 있다(일반론 — 원 기록엔 이 위험 언급이 없다).

## 문제 구조 (추상화 코드)

### 변형 A — 재사용 컨테이너가 실행 이력을 누적
① 문제 코드
```java
static final DbContainer DB = new DbContainer("db:8").withReuse(true);   // 실행·브랜치 간 공유
// 다른 브랜치가 V38 적용 → 이 브랜치의 V33~37 "not applied" 검증 실패
// 미배포 마이그레이션 수정 → 옛 체크섬 잔존 → 컨텍스트 로드 실패
// 테스트 설정 누락(placeholder 치환)은 이미 적용된 컨테이너에선 드러나지 않음
```
② 고친 코드
```sh
# 전부 에러면 먼저: 재사용 끄고 fresh 로 재현
REUSE_ENABLE=false ./run-it.sh
# 실행 중·정지 컨테이너를 해시 라벨로 전부 제거
docker ps -a --filter "label=org.testcontainers.hash=$HASH" -q | xargs -r docker rm -f
# IT 앞에 사전 정리 단계(잔여 데이터 제거)
```
무엇이 깨졌나: 테스트 결과가 코드가 아니라 컨테이너의 이력에 좌우됐다.

### 변형 B — 영속 경로 일부만 격리
① 문제 코드
```rust
fn state_dir() -> PathBuf { env_or("XDG_STATE_HOME", initial_state()) }   // override 는 이것뿐
// 테스트: 소켓만 임시 경로로, 상태 디렉터리는 공유 → 이전 인카네이션 장부 인수 → attach 거부
```
② 고친 코드
```sh
# e2e: 실행(pid)별 디렉터리 + 상태 디렉터리 환경변수를 통째 교체
tmp=$(mktemp -d); XDG_STATE_HOME="$tmp/state" SOCKET="$tmp/sock" run_daemon
# 규칙: 테스트는 개발자의 실제 상태 디렉터리에 쓰지 않는다
```
무엇이 깨졌나: 격리하지 않은 한 경로를 통해 인스턴스끼리 상태를 공유했다.

### 변형 C — 스레드 간 순서 미보장 → 테스트 seam으로 직렬화
① 문제 코드
```java
Future<?> future = executor.submit(task);
executor.close();                                   // 다른 스레드의 cancelled 읽기와 순서 보장 없음
assertThrows(CancellationException.class, future::get);   // 간헐 실패
```
② 고친 코드
```java
AtomicReference<Runnable> captured = new AtomicReference<>();
Executor executor = new Executor() {
    @Override protected void doExecute(Runnable r) { captured.set(r); }   // 스레드 대신 캡처
};
executor.submit(task);
executor.close();                                   // cancelled = true
assertThrows(CancellationException.class, captured.get()::run);   // 같은 스레드에서 실행 → 결정적
```
무엇이 깨졌나: 판정이 스케줄러의 선택에 달려 있었다.

### 변형 D — 경합 재현 하네스가 경합을 못 만듦
① 문제 코드
```kotlin
ops.chunked(ops.size / THREADS).forEach { chunk -> thread { chunk.forEach(::run) } }   // 중복 쌍이 한 스레드로
repeat(1) { runRound() }                                                              // 좁은 창엔 부족
fakeClock.advance(10.minutes)                   // 가짜 시계는 순식간, 실스레드는 못 따라감
```
② 고친 코드
```kotlin
ops.forEachIndexed { i, op -> queues[i % THREADS].add(op) }   // 라운드로빈 배분
repeat(500) { barrier.await(); runRound() }                   // 배리어 동시 출발 + 라운드 확대
val ticker = ScriptedTicker(); ticker.onTick { worker.step() } // 시계가 일을 촉발 (단일 스레드)
```
무엇이 깨졌나: 충돌해야 할 연산이 실제로 겹쳐 실행될 기회가 없었다.

### 변형 E — 관측 시점에 상태가 확정되지 않음
① 문제 코드
```java
started.await();                        // 본문 실행됨 — permit 반납(finally)은 아직일 수 있음
assertThat(limiter.available()).isEqualTo(1);
t.join(5000);                           // 타임아웃이어도 조용히 반환
```
② 고친 코드
```java
AtomicReference<Throwable> failure = new AtomicReference<>();
Thread t = new Thread(() -> { try { body(); } catch (Throwable e) { failure.set(e); } });
t.start();
t.join(5000);
assertThat(t.isAlive()).isFalse();      // 정말 끝났는가
assertThat(failure.get()).isNull();
drainFully(cache, budget);              // 비동기 쓰기 버퍼를 한도 이하로 수렴시킨 뒤 단언
assertThat(cache.size()).isLessThanOrEqualTo(capacity);
```
무엇이 깨졌나: 하네스의 타이밍을 결함 유무로 읽었다.\
같은 구조: 동시성 제한 1에서 제출 스레드가 블록돼 테스트 정지 → 리플렉션 폴링 대신 인라인 실행 seam으로 결정론 테스트.

### 변형 F — 외부 상태(시드·실데이터)에 결합한 단언
① 문제 코드
```java
static final String SEED_PARENT = "NODE_202";              // 다른 작업의 재시드가 소멸시킴
assertThat(repo.count()).isEqualTo(EXACT_COUNT);             // 매일 갱신되는 실데이터
```
```python
client = httpx.Client(base_url=BASE)                         # 기본 5초 — 대형 쿼리 초과
```
② 고친 코드
```java
assertThat(seedTree.find(SEED_PARENT_V2)).isPresent();       // 결정적 노드 존재·순서로 단언
assertThat(repo.count()).isGreaterThanOrEqualTo(BASELINE);   // 하한
// 재시드 체크리스트: 시드 상수 참조 테스트 전수 grep → 전체 스위트로 초록 선언
// 머지 후 실패: 베이스 브랜치 단독 실행으로 귀속 판정 후 수정
```
```python
@pytest.fixture(scope="session")
def client():
    with httpx.Client(base_url=BASE, timeout=60.0) as c:     # 세션 재사용 + 긴 타임아웃, 순차 실행
        yield c
```
무엇이 깨졌나: 테스트 입력이 고정되지 않아(다른 작업의 시드, 매일 바뀌는 데이터) 결과가 비결정적이었다.

## 검증 기록
- 2026-09-24: 사건 기록 대조·추상화(Claude 초안)

## 방안 비교 — 여러 스레드가 함께 쓰는 테스트 시계: 가시성과 두 필드의 원자성

같은 원리(4번 — 쓰기와 읽기 사이에 happens-before가 없으면 테스트 결과가 스케줄링에 달린다)가 **테스트 더블 자체**에 있었던 사례.\
DB 잠금 경합 테스트에서 보조 스레드(정리 트랜잭션)가 커밋 직전에 테스트 시계를 옮기고, 본 스레드(복구 경로)가 그 시계를 읽어 판정했다.\
시계는 "현재 시각" 필드와 "다음 한 번 읽은 뒤 바뀔 시각" 필드 둘을 가졌는데, 앞 필드는 일반 필드(volatile 아님)였고 읽기는 "값 읽기 → 예약이 있으면 두 필드를 차례로 바꿈"으로 나뉘어 있었다.\
리뷰 재점검에서 "보조 스레드가 옮긴 시각이 본 스레드에 보인다는 보장이 없다"는 지적을 받아 고쳤다(관측된 실패가 아니라 리뷰가 찾은 결함).

```text
보조 스레드: clock.now = closedAt   (일반 필드 쓰기)
본 스레드:   clock.instant()  →  옛 값을 읽어도 언어 규칙상 허용   → 판정이 "열림"
읽기 중:    read now ─┐ 사이에 set()이 끼면
            now = next ┘ 방금 옮긴 값을 예약값이 덮는다
```

### 방안 1 — 실행을 한 스레드로 직렬화 (위 변형 C)
스레드 생성 지점을 테스트 seam으로 바꿔 작업을 캡처한 뒤 테스트 스레드에서 직접 실행한다 — 공유 자체가 사라진다.

### 방안 2 — 공유 테스트 더블을 불변 상태 하나 + 원자 참조로 (이 사례에서 적용)
```kotlin
// ① 문제
class TestClock(private var now: Instant) : Clock() {
    @Volatile private var afterNextRead: Instant? = null
    fun set(t: Instant) { now = t }
    override fun instant(): Instant { val r = now; afterNextRead?.let { now = it; afterNextRead = null }; return r }
}

// ② 고친 코드
class TestClock(now: Instant) : Clock() {
    private data class State(val now: Instant, val afterNextRead: Instant? = null)
    private val state = AtomicReference(State(now))
    fun set(t: Instant) = state.set(State(t))
    fun advance(d: Duration) { state.updateAndGet { State(it.now.plus(d)) } }
    fun setForOneRead(first: Instant, then: Instant) = state.set(State(first, then))
    override fun instant(): Instant =
        state.getAndUpdate { s -> s.afterNextRead?.let { State(it) } ?: s }.now   // 읽기 + 예약 소비를 한 번에
}
```
> **원자 참조로 묶기** — 함께 바뀌어야 하는 필드들을 불변 객체 하나로 만들고 그 참조만 원자적으로 바꾸면, 가시성과 "두 필드가 엇갈린 중간 상태"를 함께 없앤다. `getAndUpdate`의 람다는 경합 시 다시 실행될 수 있으므로 부수효과가 없어야 한다(일반론).

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 한 스레드로 직렬화 | 동시성이 테스트 목적이 아니다 | seam 오버라이드 | 실제 동시성(DB 잠금 대기 등)을 검증할 수 없게 된다 | 순서만 고정하면 되는 취소·종료 테스트 |
| 2. 더블을 스레드 안전하게 | 공유 대상이 작고 상태를 불변 객체로 묶을 수 있다 | 더블 재작성 | 더블 밖의 공유 변수(보조 스레드가 쓰는 플래그 등)는 따로 동기화해야 한다 | 실제 경합을 일으켜야 하는 테스트 |

**결론**: 테스트의 목적이 **실제 경합**(DB 잠금 대기처럼 두 실행 흐름이 겹쳐야 드러나는 것)이면 실행을 직렬화(1)할 수 없으므로, 스레드가 함께 만지는 테스트 더블을 운영 코드와 같은 기준으로 스레드 안전하게 만든다(2).\
동시성이 부수적이면 1이 더 단순하고 결정적이다.\
어느 쪽이든 "테스트 도구도 동시성 코드다" — 운영 코드만 리뷰하고 더블을 빼면 그린의 근거가 스케줄러 운이 된다.

검증 기록: 2026-10-15 사건 기록·코드(수정 전후) 대조·추상화(Claude 초안).

## 방안 비교 — 순서가 정해진 두 사건 중 무엇을 기다리나, 그리고 실패한 테스트가 붙잡아 둔 요청

변형 E(관측 시점에 상태가 확정되지 않음)가 **비동기 단계 진행 검증**에서 나타나고, 그 실패가 정리 단계의 정지로 번진 사례(Go).\
배포 관리자는 단계마다 "상태 기록(cd_running) → 실행기에 HTTP 호출" 순서로 진행한다.\
상태 전이 테스트는 가짜 실행기(`httptest` 서버)가 단계별 채널이 닫힐 때까지 요청을 붙잡게 해 두고, 각 단계에서 상태와 호출 기록을 함께 확인했다.\
테스트가 간헐적으로 실패했다 — 상태가 cd_running이 될 때까지 기다린 뒤 **곧바로** "가짜 실행기에 교체 호출이 기록됐나"를 단언했는데, 관리자는 상태를 먼저 쓰고 그다음에 요청을 보내므로 상태가 보이는 순간 요청은 아직 도착 전일 수 있다.\
게다가 실패(`t.Fatalf`)로 테스트가 끝나면 붙잡힌 요청을 풀어 주는 `close(hold)`에 도달하지 않는다.\
정리 단계의 `httptest.Server.Close`는 진행 중인 요청이 끝나기를 기다리므로, 영영 안 닫히는 채널을 기다리는 핸들러 때문에 테스트 실행이 약 5분 멈췄다 — 실패 메시지 대신 정지가 먼저 보였다.

```
관리자 고루틴 :  store(state=cd_running) ─────────▶ POST /deliver ──▶ 가짜 실행기: calls += /deliver, <-hold 대기
테스트        :  poll state == cd_running ✓ ─▶ assert calls ∋ /deliver ✗ (아직 도착 전)
                                                   └─ t.Fatalf → close(hold) 에 도달 못 함
정리          :  server.Close() ── 진행 중 요청(<-hold) 이 끝나기를 기다림 ── 멈춤

고친 뒤       :  close(holdIntegrate)
                 poll calls == "/integrate,/deliver"  (뒤 사건을 기다림)
                 assert state == cd_running            (앞 사건은 그때 이미 참이어야 함)
                 t.Cleanup: 실패해도 hold 를 닫음 → Close 가 바로 끝남
```

### 방안 1 — 앞 사건을 기다리고 뒤 사건을 즉시 단언 + 해제는 정상 경로에만 (문제 코드)
```go
agent.holds = map[string]chan struct{}{"/integrate": holdIntegrate, "/deliver": holdDeliver}
// ...
close(holdIntegrate)
waitState(t, master, id, StateDelivering)                  // 앞 사건(상태 기록)
if !strings.Contains(agent.called(), "/deliver") {         // 뒤 사건(요청 도착)을 바로 단언 → 경합
    t.Fatalf("CD 호출 전")                                  // 여기서 끝나면 아래 close 에 못 온다
}
close(holdDeliver)
```

### 방안 2 — 뒤 사건을 유계 폴링으로 기다리고, 해제를 Cleanup에 둔다 (이 사례에서 적용)
```go
released := false
t.Cleanup(func() {            // 나중에 등록한 Cleanup 이 먼저 돈다 → 가짜 서버 Close 보다 앞서 해제
    if !released {
        agent.mutex.Lock(); agent.holds = nil; agent.mutex.Unlock()
        for _, hold := range []chan struct{}{holdIntegrate, holdDeliver} {
            select {
            case <-hold:      // 이미 닫힘
            default:
                close(hold)
            }
        }
    }
})
// ...
close(holdIntegrate)
deadline := time.Now().Add(5 * time.Second)
for agent.called() != "/integrate,/deliver" && time.Now().Before(deadline) {   // 뒤 사건을 기다린다
    time.Sleep(5 * time.Millisecond)
}
if agent.called() != "/integrate,/deliver" || lookup(t, master, id).State != StateDelivering {
    t.Fatalf("CD 진행 중 상태는 cd_running 이어야 한다")    // 이 시점엔 앞 사건이 반드시 참
}
close(holdDeliver)
released = true
```
고친 뒤 3회 연속 통과, 이후 `-race -count=3`도 통과했다.

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 앞 사건 확인 → 뒤 사건 즉시 단언 | 두 사건이 원자적으로 함께 보인다 | 없음 | 스케줄링에 따라 간헐 실패, 해제가 정상 경로에만 있으면 실패 한 번이 정리 정지로 번진다 | 두 값이 같은 임계구역에서 함께 바뀔 때 |
| sleep 마진 (선택하지 않은 방법, 변형 C) | 사건 간격이 마진보다 짧다 | 테스트마다 고정 대기 | 느린 환경에서 다시 깨진다, 테스트가 느려진다 | 없음 |
| 2. 뒤 사건을 유계 폴링 + Cleanup 해제 | 코드가 "앞 → 뒤" 순서를 보장한다 | 폴링 기한·해제 코드 | 뒤 사건이 영영 안 오면 기한까지 기다린 뒤 실패(명확한 메시지), 해제 순서(Cleanup LIFO)를 틀리면 다시 정지 | 비동기 단계 진행을 검증하고 테스트 더블이 요청을 붙잡는 테스트 |

**결론**: 순서가 정해진 두 사건을 함께 확인할 때는 **나중에 일어나는 사건을 기다리고, 그때 앞 사건이 이미 참인지**를 단언한다 — 앞 사건을 보고 뒤 사건을 단언하면 그 사이의 창이 간헐 실패가 된다(2).\
테스트 더블이 요청을 붙잡게 했다면 그 해제는 정상 경로가 아니라 `t.Cleanup`(또는 `defer`)에 두어, 실패한 테스트가 정리 단계를 멈추지 않게 한다 — 정리가 진행 중인 요청을 기다리는 도구(`httptest.Server.Close` 등)라면 더 그렇다([cleanup-on-every-exit-path](../../reliability/cleanup-on-every-exit-path/)의 원리가 테스트 하네스에도 적용된다).

검증 기록: 2026-11-20 사건 기록·코드(고친 테스트)·관리자 진행 코드 대조·추상화(Claude 초안) — 문제 코드는 커밋되지 않은 중간 상태라 사건 기록("상태 변경 직후 호출 기록을 바로 확인")에서 구조만 재구성했다.

## 방안 비교 — 검토 대상을 작업 트리로 두면, 다른 검증자의 고장 내기가 검토 결과가 된다

같은 원리(검증 결과는 대상 코드만의 함수여야 한다 — 프로세스가 읽는 경로 하나라도 격리되지 않으면 서로의 결과를 바꾼다, 변형 B)가 **테스트가 아니라 코드 검토**에서 나온 사례다.\
고친 커밋 하나를 두고 세 검증이 같은 시각에 돌았다.\
검증자 A 는 작업 트리에서 고장 내기(테스트가 지키는 줄을 일부러 지워 실패하는지 보는 것)를 하고 있었다.\
검토자 B 는 그 커밋을 검토하라는 요청을 받았지만 자기 실행 환경에서 `git diff` 와 테스트를 돌리지 못해, 브랜치의 HEAD 가 그 커밋인 것만 확인하고 작업 트리의 파일을 읽었다.\
검토자 C 는 그 커밋을 `git archive` 로 사본에 풀어 읽고 실행했다.

```text
시각      검증자 A (작업 트리)                 검토자 B (작업 트리를 읽음)          검토자 C (커밋의 사본)
03:1x     기억 호출 한 줄을 지움 (고장 내기)
03:13                                          그 파일을 읽음
                                               → 높음: "기억을 선언했지만 그 함수는
                                                  여전히 직접 읽는다 — 기억을 안 쓴다"
          테스트 15 가운데 6 실패 확인
          → 되돌림 (작업 트리 깨끗)
03:25                                                                              "병합을 막을 결함 없음"
판정      커밋의 그 줄은 기억 호출 그대로 → B 의 지적은 고장 낸 작업 트리를 읽은 거짓 지적 (선택하지 않음)
```

HEAD 가 그 커밋이라는 확인은 작업 트리의 파일이 그 커밋의 내용이라는 뜻이 아니다 — 커밋하지 않은 변경은 HEAD 를 바꾸지 않는다.\
그래서 B 는 "그 커밋을 읽었다"고 믿으면서 실제로는 A 가 잠시 고친 판을 읽었다.\
지적을 판정하면서 근거가 된 줄을 커밋에서 다시 읽고, B 가 읽은 시각에 A 의 고장 내기가 걸려 있었음을 맞춰 보고서야 거짓 지적임이 드러났다.

### 방안 1 — 검토자와 검증자가 같은 작업 트리를 읽고 쓴다 (이 사례에서 일어난 일)
```bash
# 검증자 A — 작업 트리에서 직접 고장 내기
apply_mutation src/Service.kt        # 기억 호출을 지움
run_tests                            # 6 실패 → 이빨 확인
git checkout -- src/Service.kt       # 되돌림 (그 사이 누가 읽었는지는 모른다)

# 검토자 B — 같은 트리를 읽음
git rev-parse HEAD                   # = 검토할 커밋  ← 작업 트리 내용은 확인하지 못함
cat src/Service.kt                   # 고장 난 판을 읽을 수 있다
```

### 방안 2 — 검토 입력은 커밋으로 고정하고, 고장 내기는 사본에서 (사건 기록이 남긴 교훈)
```bash
# 검토자 — 커밋의 내용만 읽는다
git archive "$sha" | tar -x -C "$review_dir"      # 또는 git worktree add "$review_dir" "$sha"
# (작업 트리를 꼭 읽어야 하면 먼저 깨끗한지 확인: git diff --quiet HEAD || stop)

# 검증자 — 고장 내기는 자기 사본에서
git worktree add "$mutation_dir" "$sha"
apply_mutation "$mutation_dir/src/Service.kt"; run_tests_in "$mutation_dir"
```
검토자 C 가 이 방식이었고, 같은 시각의 고장 내기에 영향을 받지 않았다.

| 방안 | 검토가 읽는 것 | 같은 시각의 고장 내기 | 비용 | 맞는 조건 |
|------|----------------|-----------------------|------|-----------|
| 1. 작업 트리를 함께 씀 | 그 순간의 작업 트리 | 검토 결과에 섞인다 | 없음 | 검증이 하나씩 차례로만 돌 때 |
| 2. 커밋 고정 + 사본에서 고장 내기 | 커밋의 내용 | 섞이지 않는다 | 사본마다 디스크·빌드 | 검토와 검증을 동시에 돌릴 때 |

**결론**: 여러 검증이 동시에 돈다면 각자의 입력을 불변인 것(커밋 SHA)으로 고정한다 — 작업 트리는 누군가 쓰는 공유 가변 상태다(2).\
고장 내기는 코드를 일부러 틀리게 만드는 일이므로 다른 누구도 읽지 않는 사본에서 한다.\
검토 결과를 받을 때는 지적의 근거가 된 줄을 커밋에서 다시 읽어 확인한다 — HEAD 의 SHA 만으로는 무엇을 읽었는지 알 수 없다.

검증 기록: 2026-12-10 — 사건 기록(재점검 회수 줄)·두 검토자의 보고 전문·커밋의 해당 줄 대조·추상화. 시각과 "15 가운데 6 실패"는 기록의 값이고, 명령은 일반 형태로 줄였다.

## 방안 비교 — 테스트가 띄운 고루틴이 테스트보다 오래 살면 `t.TempDir()` 정리와 겹친다, 그리고 따로 일어나는 두 사건 중 하나만 기다린 경합

같은 원리(변형 E — 관측하거나 정리하기 전에 대상 상태가 **확정됐음**을 보장한다, 그리고 위 "순서가 정해진 두 사건 중 무엇을 기다리나")가 Go 테스트의 **정리 차례**에서 나타난 사례다.\
주기 수집기는 tick 을 받을 때마다 주기 하나를 **따로 고루틴으로** 띄우고, 그 고루틴을 기다리지 않는다.\
앞 주기가 아직 돌고 있으면 새 주기를 건너뛰고 그 수를 센다.\
주기는 끝날 때 "어디까지 읽었나"를 적은 자리 파일을 쓴다 — 테스트에서는 그 파일이 `t.TempDir()` 아래에 있다.

테스트는 "읽기가 2초 붙잡히는 주기"를 하나 시작하고, 곧바로 tick 을 하나 더 보내 건너뜀이 세어지는 것을 본 뒤 로그 글을 단언하고 돌아왔다.\
맥락 취소는 `defer cancel()` 이었다.\
CI 러너에서 이 테스트가 든 검사를 두 번 돌려 두 번 모두 다음 글로 떨어졌다(같은 테스트가 다른 PR 의 실행에서도 함께 떨어졌다).

```text
testing.go:1617: TempDir RemoveAll cleanup: unlinkat <임시>: directory not empty
```

실패 글은 테스트 본문의 단언이 아니라 `testing` 패키지가 **테스트가 돌아온 뒤 임시 폴더를 지우는 정리**에서 나왔다.

### 진단의 차례

1. **추정** — 코드만 읽고 세운 가설: 테스트가 돌아오면 `defer cancel()` 로 붙잡힌 주기가 풀리고, 그 주기가 자리 파일을 쓰는 동안 `t.TempDir()` 의 정리가 폴더를 지운다 → 지우는 도중에 새 파일이 생겨 `directory not empty`.
2. **재현** — 같은 테스트만 되풀이해 돌렸다. 고치기 전 200번에 GOMAXPROCS=24 에서 12번, 2 에서 10번, 1 에서 21번 떨어졌고 글은 러너와 같았다. 테스트 본문은 0.16초쯤에 끝나는데 붙잡힌 주기는 2초 기한이라, 테스트가 끝날 때 주기가 늘 살아 있었다.
3. **첫 수정** — 정리 차례에서 `cancel()` 한 뒤 "주기가 도는 중" 표지(`inFlight`)가 풀리기를 기다리게 했다. 고친 쪽에서 600번 돌려 **0번** 실패였다.
4. **다시 돌리니 3/200** — 같은 커밋을 새 복사본에서 GOMAXPROCS=1 로 200번 돌리니 PASS 197 · FAIL 3 이었다(같은 글). 기다림을 뺀 것은 같은 조건에서 FAIL 14 — 기다림이 줄이긴 했지만 없애지는 못했다. 600번의 0 은 "드물다"를 "없다"로 읽은 것이었다.
5. **남은 실패 셋을 가름** — 실패를 하나씩 열어 보니 원인이 둘이었다.
   - 하나는 여전히 `directory not empty`. 수집 루프가 tick 을 **이미 받았지만 아직 주기를 띄우지 않은** 차례에 정리 차례가 `inFlight == false` 를 보고 지나갔고, 그 뒤 루프가 주기를 띄워 자리 파일을 썼다. 임시 진단을 넣어 세어 보니 이 차례가 첫 수정에서 1000번에 6번, 최종본에서 0번 나왔다. 루프의 반환을 기다리는 줄만 뺀 판에서는 "기다림이 끝난 **뒤에** 시작된 주기"가 1000번에 197번 있었다.
   - 둘은 **다른 경합**이었다 — 로그 글의 단언이 떨어졌다. 수집기는 건너뜀을 뮤텍스 안에서 센 뒤 **뮤텍스를 풀고** 로그를 적는다. 테스트는 센 값이 1이 되기를 기다리고 곧바로 로그를 읽었으므로, 그 사이에 로그가 아직 없을 수 있었다.
6. **최종 수정** — 정리 차례를 `cancel()` → 루프가 **돌아오기**를 기다림 → `inFlight` 가 풀리기를 기다림 으로 바꾸고, 건너뜀 로그가 적히기를 따로 기다린 뒤 글을 단언한다. 단언과 기한은 하나도 바꾸지 않았고 운영 코드도 바꾸지 않았다.
7. **확인** — 최종본을 GOMAXPROCS=1 과 24 에서 1000번씩: 둘 다 FAIL 0. `-race` 200번 경합 보고 0. 고장 내기로 `inFlight` 기다림만 빼면 500번에 37번 `directory not empty` 가 돌아온다. 러너에서 같은 실행을 두 번 돌려 두 번 초록.

```text
수집 루프        :  ← tick 받음 ─────────────────────────────┐ (아직 주기를 띄우지 않음)
테스트 본문      :  단언 통과 → return                        │
정리(LIFO)       :  cancel() → inFlight == false ? ✓ ──▶ 다음 정리로
                                                              ▼
수집 루프        :                                  startCycle() → go 주기 → 자리 파일 쓰기
t.TempDir 정리   :                          RemoveAll(<임시>) ──── 지우는 도중 파일이 생김 → directory not empty

고친 뒤          :  cancel() → 루프가 돌아옴(이제 새 주기가 생길 수 없다) → inFlight == false → RemoveAll
```

```text
startCycle (겹친 tick)   :  lock → skipped++ → unlock ───────────── log("cycle skipped …")
테스트                   :         poll skipped == 1 ✓ → 로그 읽기 ✗ (아직 없음)
고친 뒤                  :         poll skipped == 1 ✓ → poll 로그에 "cycle skipped" 있음 ✓ → 글 단언
```

> **`t.Cleanup` 의 차례** — 나중에 등록한 정리가 먼저 돈다(LIFO). `t.TempDir()` 도 자기 정리(폴더 지우기)를 등록하므로, 그보다 **뒤에** 등록한 정리 안에서 기다리면 폴더를 지우기 전에 기다림이 끝난다.\
> **`defer` 와 `t.Cleanup`** — `defer` 는 테스트 함수가 돌아올 때 돌고, `t.Cleanup` 은 테스트(와 하위 테스트)가 모두 끝난 뒤 돈다. `defer cancel()` 은 취소만 하고 아무것도 기다리지 않는다.

### 방안 1 — 취소만 한다 (문제 코드)
```go
func TestCycles(t *testing.T) {
    harness := startedHarness(t)          // 안에서 t.TempDir() — 자리 파일이 거기 있다
    ctx, cancel := context.WithCancel(context.Background())
    defer cancel()                        // 취소만 — 주기가 끝나기를 기다리지 않는다
    ticks := make(chan time.Time)
    go harness.collector.Run(ctx, ticks)  // Run 이 돌아왔는지도 모른다
    // ... 붙잡히는 주기를 시작하고 겹친 tick 을 보낸다
    waitFor(t, func() bool { return harness.collector.Health().Skipped == 1 })
    assertLogsContain(t, harness.logs, "cycle skipped")   // 센 값만 기다리고 로그를 읽음
}
```

### 방안 2 — 취소한 뒤 "도는 중" 표지만 기다린다 (첫 수정 — 1000번에 6번 남음)
```go
    t.Cleanup(func() {                    // TempDir 의 정리보다 뒤에 등록 → 먼저 돈다
        cancel()
        waitFor(t, func() bool {
            harness.collector.mutex.Lock()
            defer harness.collector.mutex.Unlock()
            return !harness.collector.inFlight
        })
    })
    go harness.collector.Run(ctx, ticks)
```
표지를 본 순간 "주기가 없다"는 참이지만, **주기를 만드는 쪽(루프)이 아직 살아 있어** 그 뒤에 새 주기가 생길 수 있다.

### 방안 3 — 만드는 쪽이 멈춘 것을 먼저 기다리고, 그다음 남은 일을 기다린다 (이 사례에서 적용)
```go
    runDone := make(chan struct{})
    t.Cleanup(func() {
        cancel()
        select {                          // 1) 루프가 돌아옴 — 이제 새 주기는 생기지 않는다
        case <-runDone:
        case <-time.After(5 * time.Second):
            t.Fatal("Run 이 돌아오지 않는다")
        }
        waitFor(t, func() bool {          // 2) 이미 떠 있던 주기가 끝남
            harness.collector.mutex.Lock()
            defer harness.collector.mutex.Unlock()
            return !harness.collector.inFlight
        })
    })
    go func() {
        defer close(runDone)
        harness.collector.Run(ctx, ticks)
    }()
    // ...
    waitFor(t, func() bool { return harness.collector.Health().Skipped == 1 })
    waitFor(t, func() bool { return logsContain(harness.logs, "cycle skipped") })   // 뒤 사건을 따로 기다린다
    assertLogsContain(t, harness.logs, "cycle skipped")
```

실제 diff(테스트 파일 하나, +29 −2 — 이름을 일반화하고 단언 줄은 생략):

```diff
 	ctx, cancel := context.WithCancel(context.Background())
-	defer cancel()
 	ticks := make(chan time.Time)
-	go harness.collector.Run(ctx, ticks)
+	runDone := make(chan struct{})
+	// Run 은 주기를 기다리지 않는다 — 붙잡힌 주기를 끊고 그 주기가 읽은 자리 파일을 다 쓴 뒤에 임시 폴더를 지우게 한다
+	t.Cleanup(func() {
+		cancel()
+		// 받은 tick 의 주기를 아직 시작하지 않았을 수 있다 — Run 이 돌아온 뒤에는 새 주기가 시작되지 않는다
+		select {
+		case <-runDone:
+		case <-time.After(5 * time.Second):
+			t.Fatal("Run 이 돌아오지 않는다")
+		}
+		waitFor(t, func() bool {
+			harness.collector.mutex.Lock()
+			defer harness.collector.mutex.Unlock()
+			return !harness.collector.inFlight
+		})
+	})
+	go func() {
+		defer close(runDone)
+		harness.collector.Run(ctx, ticks)
+	}()
@@
 	waitFor(t, func() bool { return harness.collector.Health().SkippedCycles == 1 })
+	// 건너뜀은 센 뒤 뮤텍스 밖에서 로그를 적는다 — 그 로그가 적힐 때까지 기다린다(글은 아래에서 본다)
+	waitFor(t, func() bool {
+		for _, line := range harness.logs.snapshot() {
+			if strings.HasPrefix(line.message, "cycle skipped:") {
+				return true
+			}
+		}
+		return false
+	})
```

### 방안 4 — 루프 자신이 띄운 주기를 기다리고 돌아오게 한다 (선택하지 않은 방법 — 운영 코드를 바꾼다)
```go
func (collector *Collector) Run(ctx context.Context, ticks <-chan time.Time) {
    var cycles sync.WaitGroup
    defer cycles.Wait()                   // 돌아오기 전에 띄운 주기를 모두 기다린다
    for {
        select {
        case <-ctx.Done():
            return
        case _, open := <-ticks:
            if !open {
                return
            }
            collector.startCycle(ctx, &cycles)   // 주기를 띄우기 전에 cycles.Add(1)
        }
    }
}
```
이번에는 "테스트만 고친다"는 범위였으므로 쓰지 않았다.

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 취소만 (`defer cancel()`) | 취소하면 일이 곧바로 사라진다 | 없음 | 취소 뒤에도 고루틴이 테스트 자원(임시 폴더·서버)을 만진다 → 정리 실패가 드물게 | 테스트가 띄운 고루틴이 없을 때 |
| 2. 취소 + "도는 중" 표지만 기다림 | 표지를 본 뒤로는 새 일이 생기지 않는다 | 표지를 엿보는 폴링 | 만드는 쪽이 살아 있으면 표지를 본 **뒤에** 새 일이 생긴다(1000번에 6번) | 만드는 쪽이 이미 멈춘 것이 확실할 때 |
| 3. 만드는 쪽의 반환 → 남은 일 | 만드는 쪽이 돌아온 것을 볼 수 있다(채널 닫기) | 정리 코드 십여 줄 · 기한 | 만드는 쪽이 돌아오지 않으면 기한 뒤 명확한 실패, 표지 기다림을 빼면 다시 드물게 실패 | 운영 코드를 바꿀 수 없고 테스트에서 상태를 읽을 수 있을 때 |
| 4. 루프가 자기 일을 기다리고 돌아옴 | 운영 코드를 바꿀 수 있다 | 운영 코드 변경 · 종료가 그만큼 늦어짐 | 일이 취소를 무시하면 종료가 멈춘다 | 운영에서도 종료 때 쓰기 도중 끊기는 일을 막고 싶을 때 |

**결론**: 테스트가 끝나기 전에 기다려야 하는 것은 "지금 도는 일"만이 아니라 **"일을 새로 만들 수 있는 쪽"** 이다 — 만드는 쪽이 살아 있는 한 "지금 없다"는 다음 순간 거짓이 된다. 그래서 차례는 ① 취소 → ② 만드는 쪽이 돌아옴 → ③ 남은 일이 끝남 이고, 이것을 `t.TempDir()` 보다 뒤에 등록한 `t.Cleanup` 에 둔다(3).\
운영 코드를 바꿀 수 있다면 루프가 자기 일을 기다리고 돌아오게 하는 것(4)이 테스트와 운영 모두에서 같은 보장을 주므로 더 낫다 — 그러면 테스트는 반환 하나만 기다리면 된다.\
"센 값"과 "로그"처럼 한 사건처럼 보이지만 **잠금 하나로 묶이지 않은** 두 쓰기는 따로 일어나는 두 사건이다 — 단언이 둘 다를 본다면 둘 다(또는 뒤에 일어나는 쪽을) 기다린다.\
드문 실패의 "고친 뒤 0번"은 그 실패가 드러날 수 있었던 횟수와 조건일 때만 증거다 — 600번 0 뒤에 다른 조건의 200번에서 3번이 나왔다. 고장 내기(기다림을 빼면 다시 떨어지는지)로 그 횟수가 실패를 잡을 수 있음을 함께 보인다.\
한계: ②의 기다림(만드는 쪽의 반환)만 빼면 3000번에도 실패로는 드러나지 않았다 — 진단으로만 그 차례가 실제로 있음(1000번에 197번)을 보였다. 이 줄을 지키는 테스트는 없고 주석이 까닭을 적어 둔다.

검증 기록: 2026-12-19 — 사건 기록(재현 수·첫 수정의 다시 돌림·남은 실패의 가름·최종 수와 고장 내기)·고치기 전과 두 수정 커밋의 테스트 diff·수집 루프와 주기 시작 코드 대조·추상화. 실패 글의 임시 경로는 `<임시>` 로 줄였고, 로그 글과 이름은 일반화했다. 방안 4 의 코드는 실제로 쓰지 않은 예시다.
