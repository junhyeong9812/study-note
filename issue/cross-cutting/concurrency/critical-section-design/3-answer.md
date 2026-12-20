# issue/concurrency/critical-section-design — 정답

태그: `race-condition`

## 정답
<!-- 질문 1:1 대응 -->

1. **조회와 행동이 다른 임계구역에 있다.** 조회 락을 푼 순간부터 등록 락을 잡기까지 다른 스레드가 같은 조회를 끝낼 수 있어, 두 쪽 모두 "없음"을 근거로 행동한다.\
   고침은 조회·등록을 한 락 구간에서 하는 원자 연산(`open_or_attach`)이다 — 락 안에서 "있으면 attach, 없으면 등록"까지 결정한다.\
   이 사례에서는 spawn 자체도 TOCTOU 방지를 위해 의도적으로 락 안에 남겼고(지연 위험은 기록, 예약 패턴은 후속), 구독 실패 시 만든 프로세스를 제거해 고아를 막았다.
   > **check-then-act** — 상태를 확인한 결과에 따라 행동하는 코드. 확인과 행동이 한 원자 구간이 아니면 그 사이 변화가 확인을 무효로 만든다.

2. **복합 불변식은 개별 락으로 보호되지 않는다.** 각 맵의 연산은 원자적이어도 "세 맵이 서로 일치한다"는 불변식은 여러 맵을 동시에 바꿀 때만 유지된다.\
   락이 따로면 한 맵만 갱신된 중간 상태를 다른 스레드가 보거나, 두 스레드의 갱신이 맵마다 다른 순서로 섞인다(tear).\
   정리 경로에서 한 맵만 지우고 다른 맵을 빠뜨리면 유령 항목도 남는다.\
   함께 일관돼야 하는 자료구조는 하나의 Mutex 아래 한 구조체로 둔다.

3. **새로 추가된 세션이 키째 사라진다.** 제거 쪽이 "원소 제거 → 비었나 확인 → 키 삭제"를 따로 하면, "비었다"고 판단한 직후 다른 스레드가 같은 집합에 새 세션을 추가하고, 이어서 키 삭제가 그 새 원소가 든 집합을 통째로 날린다.\
   추가 쪽도 "없으면 집합 생성" 뒤의 `add`가 원자 구간 밖이면 같은 창이 생긴다.\
   per-key 원자 갱신으로 바꾼다 — 추가는 `compute` 람다 안에서 add, 제거는 `computeIfPresent` 람다 안에서 remove 후 비었으면 `null`을 반환해 원자적으로 키를 지운다.\
   (주입된 맵 구현의 `compute`가 원자적이라는 가정은 기존 블로킹 구현과 같은 가정으로 유지됐다.)
   > **per-key 직렬화** — 동시 맵이 같은 키에 대한 람다 실행을 직렬화해, 그 키의 check-then-act를 한 구간에서 끝내게 하는 것. `ConcurrentHashMap`의 `compute` 류는 이를 보장하지만, `ConcurrentMap` 인터페이스의 기본 구현이나 `ConcurrentSkipListMap`처럼 원자 1회 적용을 보장하지 않는 구현도 있으므로 구현 문서를 확인해야 한다. 또 집합을 람다 밖에서 읽는 경로가 있으면 집합 자체도 스레드 안전해야 한다.

4. **락이 전역 직렬화 지점이 된다.** 락 보유 시간 = 가장 느린 I/O 시간이므로, 한 호스트의 30초 원격 호출이 모든 호스트의 폴링·attach·detach를 멈추고, 한 세션의 join 대기가 다른 세션의 write·close를 막는다.\
   "맵은 큐가 아니라 색인"이란, 맵 락은 **항목을 찾는 동안만** 필요하다는 뜻이다.\
   항목을 `Arc`로 보관해 핸들만 복제하거나 맵에서 꺼낸 뒤 락을 풀고, 느린 작업은 락 밖에서 한다.\
   목록 조회도 락 안에서는 필요한 값만 복제하고, 서브프로세스 실행은 락 밖에서 한다.

5. **shutdown은 그 소켓의 대기만 깨운다.** 상대가 입력을 읽지 않으면 pty로의 `write_all`이 블록되는데, 이 스레드는 공유 Mutex를 잡은 채 멈춘다.\
   소켓 shutdown은 그 소켓에서 파킹된 read(·write)를 깨울 뿐, 다른 fd(pty)에서 블록된 write는 풀지 못한다.\
   그래서 같은 세션의 다른 뷰어는 `lock()`에서 얼고, 연결 스레드가 반환하지 않아 최대 연결 슬롯(32)이 반납되지 않고, 결국 health·목록 요청까지 거부됐다(사용자에게는 "말없이 사라지는 타이핑").\
   세션당 전용 writer 스레드가 **아무 락도 쥐지 않고** 블로킹 write를 하고, 호출자는 유계 큐(64KiB)에 바이트를 넘긴다.\
   큐가 대기 상한(1초) 안에 비지 않으면 "정체된 터미널" 에러를 알리고 attach를 끝낸다(20초 무응답·통지 0 → 1초 에러 통지).
   > **역압(backpressure)** — 소비자가 느릴 때 그 지연이 생산자 쪽으로 전달되는 것. 락을 거치면 무관한 경로까지 전달된다.

6. **poison.** Rust Mutex는 락을 잡은 스레드가 패닉하면 poisoned 표시가 되고, 이후 `lock()`은 `Err`를 돌려준다.\
   곳곳의 `unwrap()`이 그 `Err`에서 다시 패닉하므로, 한 세션 스레드의 패닉이 공유 맵 락을 타고 모든 세션으로 번진다.\
   회수(`into_inner`)를 한 곳(`sessions_lock()`)에 캡슐화하고 최초 1회만 경고한다.\
   안전 근거는 "상태가 세션별이라서"가 아니라(오염될 수 있는 것은 맵이다) "락 아래 임계구역이 실질적으로 패닉하지 않는다"여야 한다고 리뷰에서 정정됐다.\
   예외적으로 존재 확인은 poison 시 보수적으로 `false`를 돌려, 죽은 세션이 살아 있는 것처럼 보이지 않게 했다.
   > **poison** — 패닉으로 중단된 임계구역이 불변식을 깬 채 남았을 수 있음을 다음 사용자에게 알리는 Mutex 표식.

7. **임계구역의 위치.** single-flight는 "같은 작업"을 하나의 진행 중 작업으로 합쳐 임계구역을 **작업 단위**에 둔다.\
   요청 정체성 in-flight 가드는 임계구역을 **실제 부작용 호출**과 요청 키(인자 포함)에 둔다.\
   외부 저장소 원자 스크립트는 임계구역을 **저장소 서버 한 번의 실행** 안에 둔다.\
   파일 락 check-and-set은 임계구역을 **프로세스 경계 밖**(파일 시스템 락)으로 옮긴다.\
   자세한 비교는 아래 「방안 비교」.

## 문제 구조 (추상화 코드)

### 변형 A — check-then-act와 쪼개진 락
```rust
// ① 문제
struct Runtime { live: Mutex<HashMap<Key, Id>>, by_id: Mutex<HashMap<Id, Sess>>, attached: Mutex<..> }
fn open(&self, k: Key) {
    if self.live.lock().get(&k).is_none() {       // 조회 (락 해제)
        let id = spawn();                          // 다른 스레드도 여기 도달 → 이중 spawn
        self.live.lock().insert(k, id);
        self.by_id.lock().insert(id, sess);        // 두 맵 사이 tear
    }
}

// ② 고침
struct Runtime { live: HashMap<Key, Id>, by_id: HashMap<Id, Sess>, attached: /* ... */ }
fn open_or_attach(rt: &Mutex<Runtime>, k: Key) {
    let effects = {
        let mut rt = rt.lock();
        match rt.live.get(&k) { Some(id) => attach(&mut rt, *id), None => register(&mut rt, k) }
        // 락 안: 상태 변경 + "해제 후 실행할 부작용" 목록 계산
    };
    for e in effects { e.run(); }                  // emit·remove 등은 락 밖
}
```
무엇이 깨졌나: 조회와 등록 사이 창에서 이중 spawn이, 맵별 락 사이에서 불일치가 생겼다.\
같은 구조: stale 정리가 한 맵만 지워 유령 항목이 남음 → 같은 구역에서 모든 맵 정리.\
같은 구조: 동시 맵에서 `remove → isEmpty → remove(key)` 연쇄
```java
// ① set = map.get(p); set.remove(s); if (set.isEmpty()) map.remove(p);   // 사이에 add된 원소가 키째 소실
// ② map.computeIfPresent(p, (k, set) -> { set.remove(s); return set.isEmpty() ? null : set; });
//    map.compute(p, (k, set) -> { var x = set != null ? set : newSet(); x.add(s); return x; });
```

### 변형 B — 락 안의 느린 작업 (원격 호출·join·서브프로세스)
```rust
// ① 문제
fn call(&self, host: HostId, cmd: Cmd) -> Reply {
    let map = self.map.lock();
    map[&host].exec(cmd)                       // 최대 30s — 모든 호스트가 이 락에서 대기
}
fn remove(&self, id: Id) { let mut m = self.map.lock(); let s = m.remove(&id); s.join(); }

// ② 고침
struct Registry { map: Mutex<HashMap<HostId, Arc<Link>>> }
fn call(&self, host: HostId, cmd: Cmd) -> Reply {
    let link = self.map.lock().get(&host).cloned();   // 핸들만 꺼냄
    link?.exec(cmd)                                    // 락 밖
}
fn remove(&self, id: Id) {
    let s = self.map.lock().remove(&id);               // 꺼내기만
    if let Some(s) = s { s.set_dead(); s.join(); }     // 락 밖에서 정리
}
```
무엇이 깨졌나: 한 항목의 지연이 락을 통해 컬렉션 전체의 지연이 됐다.\
같은 구조: 목록 조회가 락 안에서 항목마다 서브프로세스 실행 → 락 안에서는 `(id, cwd)`만 복제, 실행은 락 밖.\
같은 구조: 맵 락을 write·resize·snapshot I/O 내내 보유 — 분석에서 지적됐으나 write 직렬화 승계를 검증할 수 없어 이 범위에서는 적용하지 않음(권고: 항목 `Arc` 복제 후 락 해제).

### 변형 C — 블로킹 write가 공유 Mutex를 잡은 채 정지
```rust
// ① 문제
struct Session { writer: Mutex<Box<dyn Write>> }
fn input(&self, bytes: &[u8]) { self.writer.lock().write_all(bytes); }   // 상대가 안 읽으면 락 보유 채 무기한

// ② 고침
struct Session { input: SyncSender<Vec<u8>> /* 유계 큐 */ }
// 세션당 writer 스레드: 아무 락도 없이 블로킹 write
thread::spawn(move || for chunk in rx { pty.write_all(&chunk)?; });
fn input(&self, bytes: Vec<u8>) -> Result<(), SendError> {
    self.input.send_timeout(bytes, INPUT_WAIT).map_err(|_| SendError::Stalled)   // 상한 초과 → 에러로 알림
    // (std SyncSender에는 send_timeout이 없다 — crossbeam 채널 등 시간 제한 send를 지원하는 유계 채널 전제)
}
// 세션 정리(drop)가 큐를 닫아 writer 스레드 종료
```
무엇이 깨졌나: 상대의 역압이 락을 타고 다른 뷰어·정리 경로·연결 슬롯으로 번졌고, shutdown은 다른 fd의 블록된 write를 풀지 못했다.

### 변형 D — poison을 unwrap으로 받아 장애 전파
```rust
// ① 문제
let s = self.sessions.lock().unwrap();                  // 12곳 — 한 번 poison되면 전부 패닉

// ② 고침
fn sessions_lock(&self) -> MutexGuard<'_, Map> {
    self.sessions.lock().unwrap_or_else(|p| {
        if !WARNED.swap(true, Relaxed) { log_warn("poisoned lock recovered"); }
        p.into_inner()
    })
}
fn exists(&self, id: Id) -> bool {
    match self.sessions.lock() { Ok(m) => m.contains_key(&id), Err(_) => false }   // 보수적 예외
}
```
무엇이 깨졌나: 한 스레드의 패닉이 공유 락을 통해 다른 모든 스레드의 패닉이 됐다(poison 관용 정책도 한 곳에만 있어 불일치).

## 검증 기록
- 2026-09-24: 사건 기록 대조·추상화(Claude 초안)

## 방안 비교

"하나의 불변식 = 하나의 임계구역"을 락 하나로 풀 수 없을 때의 방안들.

### 방안 1 — 요청 정체성 단위 in-flight 가드
```ts
// ① 문제: 가드와 부작용이 형제 문장 — 가드가 호출을 막지 못함, 키에 인자가 없어 다른 요청을 삼킴
setFetching(prev => prev ? prev : true);
void invoke(addr);                                   // 가드와 무관하게 항상 실행

// ② 고침
const key = `${addr}|${JSON.stringify(args)}`;
if (inflight.has(key)) return inflight.get(key);     // 같은 주소·같은 인자 → 합침
if (inflightFor(addr)) generation[addr]++;           // 인자가 다르면 교체(나중 요청이 이김)
inflight.set(key, invoke(addr, args).finally(() => inflight.delete(key)));   // 완료 시 제거 — 안 하면 이후 같은 요청이 영구히 옛 결과에 합쳐짐
```
```rust
// 같은 방안(프로토콜 측): 대상당 한 turn만 in-flight, 나머지는 FIFO
Some(Prompt(t)) => if in_flight { queue.push_back(t) } else { in_flight = true; spawn_turn(t, done_tx) }
_ = done_rx.recv() => match queue.pop_front() { Some(n) => spawn_turn(n, done_tx), None => in_flight = false }
```

### 방안 2 — single-flight (리밋은 작업에, 결과는 공유)
```rust
// ① 문제: 공유 락 안 재스캔(3.4s) → 전부 직렬화 / 락 밖+쿨다운 → 쿨다운 중 "없음"이라는 사실 아닌 답
// ② 고침
fn lookup(&self, root: &Path) -> Result<Project, Error> {
    if let Some(p) = self.cache.fresh(root) { return Ok(p); }     // 게이트 전 캐시 확인 (4.76s → 0.00s)
    let asked_at = now();
    let _g = self.scan_gate.lock();                                // 스캔 직렬화
    if self.last_scan_started() < asked_at {                       // 질문 이후 시작된 스캔이 없을 때만
        self.wait_cooldown(); self.rescan();                       // 리밋은 스캔에 — 답을 거부하지 않고 기다림
    }                                                               // 줄 선 호출자는 앞선 스캔 결과 공유
    self.cache.get(root).ok_or(Error::NotAProject)                 // 에러 문구는 사실대로
}
```

### 방안 3 — 외부 저장소의 원자 스크립트
```python
# ① 문제: 두 명령 사이 실패·경쟁 → TTL 없는 카운터 잔존
n = await store.incr(key)
if n == 1: await store.expire(key, ttl)
# ② 고침: 증가와 만료 설정을 서버 측 스크립트 한 번으로 (스크립트 본문은 기록에 없음)
n = await store.eval(SCRIPT, 1, key, limit, ttl)
# 저장소 장애 시 요청을 막지 않음(fail-open) — 보조 방어 인프라가 서비스를 멈추지 않게
```

### 방안 4 — 프로세스 경계를 넘는 파일 락 + 원자 check-and-set
```python
# ① 문제: 프로세스 내부 asyncio.Lock — 락 밖 단계(승인 대기)·다른 프로세스·재시작을 보호 못함
# ② 고침
def create(state, done_states):
    with file_lock():                          # flock (타임아웃·실패 전파)
        existing = read()                      # 손상 시 "없음" 간주 금지 → 진행 거부(fail-closed)
        if existing and existing["phase"] not in done_states:
            return existing                    # 진행 중 1건 불변식
        write_atomic(state)                    # tmp + rename
        return None
```
같은 방안: 파일 상태 저장소 — 존재검사·생성·교체를 한 임계구역에, 락 획득 실패는 오류로 전파(성공 위장 금지), 락 파일은 정리 대상에서 제외(두 writer가 다른 락을 쓰는 split-lock 방지), 손상 파일은 삭제가 아니라 격리 rename.

| | 방안 1 in-flight 가드 | 방안 2 single-flight | 방안 3 원자 스크립트 | 방안 4 파일 락 CAS |
|---|---|---|---|---|
| 임계구역 | 요청 키(인자 포함)·실제 호출 | 비싼 작업 1회 | 저장소 서버 1회 실행 | 파일 시스템 락 |
| 전제 | 요청 정체성을 정의할 수 있음 | 결과를 호출자끼리 공유해도 됨 | 저장소가 서버 측 스크립트 지원 | 락 의미가 보장되는 파일 시스템(같은 호스트의 로컬 FS가 안전 — NFS 등 네트워크 FS의 flock은 환경마다 다름), 모든 writer가 같은 락 |
| 비용 | 키 설계, 세대 관리 | 뒤 호출자 대기 | 스크립트 관리 | 락 대기, 손상 처리 절차 |
| 실패 모드 | 가드와 호출이 분리되면 무력 | 쿨다운을 "답"에 걸면 사실 아닌 거부 | 장애 시 fail-open 선택의 보안 트레이드오프 | 락 파일 삭제·실패 위장 시 split-lock |
| 맞는 조건 | 같은 대상에 중복·경쟁 요청 | 비싼 조회에 동시 miss 폭주 | 다중 인스턴스가 공유하는 카운터 | 다중 프로세스·재시작을 넘는 불변식 |

**결론**: 불변식이 한 프로세스 안에 있으면 본문 변형처럼 한 락 + 락 밖 부작용이 기본이다.\
요청이 겹치는 것이 문제면 방안 1(같은 요청 합치기) 또는 방안 2(같은 작업 합치기)를 고르되, 결과를 공유해도 되는지가 갈림길이다.\
불변식이 프로세스 밖(여러 인스턴스·재시작)으로 나가면 임계구역도 밖으로 옮겨야 한다 — 공유 저장소가 있으면 방안 3, 파일 기반 상태면 방안 4.

## 방안 비교 — DB의 check-then-act: 한 문장의 존재 확인은 커밋 전 쓰기를 보지 못한다

같은 원리("확인과 행동이 한 원자 구간이 아니면 그 사이 변화가 확인을 무효로 만든다")가 **프로세스 락이 닿지 않는 DB 트랜잭션 사이**에서 나타난 사례.\
그룹(부모 행) 아래에 점유 행(자식)이 생길 때마다 사용자별 집계 행을 함께 늘리는 구조였다.\
그룹이 닫힌 뒤 "그 그룹에 점유가 하나도 없으면 그룹의 집계 행을 전부 지운다"는 정리 작업을 설계했고, 불변식은 **그룹 단위**였다(점유가 하나라도 남으면 그 그룹의 집계 행은 지우지 않는다 — 남은 점유가 나중에 집계를 줄일 때 행이 있어야 한다).\
설계 단계에서 PostgreSQL(READ COMMITTED)로 실험했다.\
정리를 한 문장 `DELETE … WHERE NOT EXISTS (점유)`로 쓰면, 닫히기 직전에 시작해 **아직 커밋되지 않은** 점유 트랜잭션의 행을 보지 못하고 집계 행을 지웠다.\
"집계 행을 잠근 뒤 다시 확인"하는 쌍 단위 방식은 그 쌍은 지켰지만, 같은 그룹의 **다른 사용자**가 진행 중일 때 나머지 쌍을 지워 그룹 단위 불변식을 깼다(설계 교차 검증에서 반례로 지적).\
이 집계 행은 원본(점유 행)의 사본인 카운터다 — 정리가 진행 중 점유의 집계 행을 지우면 [denormalized-counter-drift](../../data/denormalized-counter-drift/)의 "카운터 행 없음" 불일치가 되고, 이 정리 작업 자체는 [rolled-back-write-cost](../../database/rolled-back-write-cost/) 변형 B가 후속으로 넘긴 "감소만 하고 지우지 않는 카운터 행"의 정리 주체다.

```text
점유 트랜잭션 W                         정리 트랜잭션 C
BEGIN; 열림 확인(열림)
INSERT 점유 행 (커밋 전)
                                       그룹 닫힘 확인(닫힘)
                                       DELETE 집계 WHERE NOT EXISTS(점유)
                                         └─ 커밋 전 점유 행은 보이지 않음 → 삭제
COMMIT ── 점유는 남았는데 집계 행이 없다
```

### 방안 5 — 한 문장 가드 (동시 쓰기가 같은 대상 행을 건드릴 때만 안전)
```sql
-- 같은 작업의 다른 정리(집계 0인 행 삭제)는 이 형태로 남겼다
DELETE FROM agg a
 WHERE a.group_id = :g AND a.cnt = 0
   AND NOT EXISTS (SELECT 1 FROM item i WHERE i.group_id = a.group_id AND i.user_id = a.user_id);
```
진행 중인 점유가 **같은 집계 행**을 먼저 1로 올리는 중이면, DELETE는 그 행 잠금을 기다렸다가 새 버전으로 `cnt = 0`을 다시 보고 건너뛴다(설계 실험·코드 주석 기준).\
반대로 진행 중인 쓰기가 **다른 테이블에만** 행을 넣으면 이 문장은 그것을 볼 방법이 없다 — 위 사례가 이 경우다.\
곁가지(같은 설계 기록): 커밋 전 **삭제**는 아직 행이 보이므로 정리가 "남아 있음"으로 보고 건너뛴다 — 보이지 않는 쪽이 삽입이라 위험 방향이 정해진다.

### 방안 6 — 공통 부모 행을 양쪽이 잠그고, 잠근 뒤 새 문장으로 재확인 (이 사례에서 적용)
```sql
-- 점유 트랜잭션: 첫 문장에서 부모 행 공유 잠금 + 열림 판정
SELECT opens_at FROM grp WHERE id = :g FOR SHARE;
-- ... 점유 INSERT · 집계 갱신 ... COMMIT

-- 정리 트랜잭션
SELECT opens_at FROM grp WHERE id = :g FOR UPDATE;            -- 진행 중 점유의 커밋을 기다린다
-- (잠근 뒤 다시 닫힘 확인 — 그 사이 다시 열렸으면 건너뜀)
SELECT EXISTS (SELECT 1 FROM item WHERE group_id = :g);        -- 새 문장 = 새 스냅숏 → 방금 커밋된 점유가 보인다
DELETE FROM agg WHERE group_id = :g;                           -- EXISTS가 거짓일 때만
```
실험 결과: 진행 중 점유가 있으면 정리는 부모 행에서 막혔다가 커밋 뒤 점유 1건을 보고 **0행 삭제**했다.\
정리가 부모 행을 잡은 동안 들어온 점유는 공유 잠금에서 기다렸다가 정리 커밋 뒤의 "닫힘"을 읽고 거절됐다(행을 다시 만들지 않음).\
공유 잠금끼리는 서로 막지 않아 점유끼리는 직렬화되지 않았다.
> **잠금 단위 = 불변식 단위** — 불변식이 그룹 단위면 쌍(행) 단위 잠금으로는 같은 그룹의 다른 진행 중 쓰기를 보지 못한다. 양쪽이 같은 그룹 행을 잡아야 확인과 행동 사이가 닫힌다.

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 5. 한 문장 가드 | 동시 쓰기가 **지울 그 행**을 먼저 잠근다 | 문장 1개 | 다른 테이블에만 쓰는 커밋 전 트랜잭션은 보이지 않아 지운다 | 조건이 대상 행 자신의 값(`cnt = 0`)으로 닫힐 때 |
| 쌍 단위 잠금 후 재확인 | 불변식이 그 행 안에 있다 | 행마다 잠금 | 불변식이 상위 단위면 다른 구성원의 진행 중 쓰기를 놓친다 | 행 단위 불변식 |
| 6. 공통 부모 행 공유/배타 잠금 + 새 문장 재확인 | 모든 쓰기 경로가 트랜잭션 앞에서 부모 행 공유 잠금을 잡는다, 문장마다 새 스냅숏(READ COMMITTED) | 쓰기마다 잠금 1문장, 정리가 부모 행을 잡은 동안 그 그룹 쓰기 대기 | 잠금을 안 잡는 경로가 하나라도 있으면 샌다, 트랜잭션 스냅숏 격리에서는 새 문장도 같은 스냅숏이라 재확인이 무의미하다(일반론) | 여러 행·테이블에 걸친 그룹 단위 불변식 |
| 프로세스 락 + 단일 인스턴스 ([single-writer-ownership](../single-writer-ownership/) 방안 6) | 실행 인스턴스가 하나 | 설정 규칙 | 인스턴스가 늘면 다시 샌다 | DB 잠금을 걸기 어려운 워커 |

**결론**: 지우려는 행 자체의 조건으로 닫히는 정리는 한 문장 가드(5)가 가장 싸다 — DB가 그 행을 두고 직렬화해 준다.\
조건이 **다른 테이블의 존재**에 걸리면 한 문장은 커밋 전 쓰기를 원리적으로 못 보므로, 불변식과 같은 단위의 공통 행을 모든 경로가 잠그게 하고(6) 잠근 뒤 새 문장으로 다시 확인한다.\
6은 "모든 쓰기 경로가 같은 잠금을 잡는다"는 전제에 기대므로, 잠금을 거치지 않는 경로(직접 쓰기·다른 서비스)가 있는지 함께 확인한다.

검증 기록: 2026-10-15 사건 기록·설계 실험 원문·코드 대조·추상화(Claude 초안).

## 방안 비교 — 여러 프로세스가 덧붙이는 파일: 잠금 키는 공유 대상, 잠금 밖에는 정리를 두지 않는다

같은 원리("확인과 행동이 한 원자 구간이 아니면 그 사이 변화가 확인을 무효로 만든다")가 **여러 세션(프로세스)이 같은 기록 파일에 덧붙이는 셸 훅**에서 두 번 나타났다.\
훅은 호출마다 "파일이 비었으면 제목 줄을 먼저 쓴다 → 보조 대기열(사이드카)에 쌓인 블록을 옮긴다 → 새 블록을 덧붙인다"를 한다 — 불변식은 **목적지 파일 단위**(제목 줄 하나, 블록이 섞이지 않음)다.\
하나는 잠금 키가 불변식 단위와 달랐던 것이고, 다른 하나는 잠금을 잡지 못한 실패 경로에 넣은 정리 동작이 잠금 밖 check-then-act가 된 것이다.

```text
세션 A (A의 잠금)                    세션 B (B의 잠금)
목적지 크기 0 확인 → 제목 쓸 차례        목적지 크기 0 확인 → 제목 쓸 차례
                ── 두 잠금은 서로를 막지 않는다 ──
제목 + 블록 덧붙임                      제목 + 블록 덧붙임   → 제목 2개, 블록 순서 섞임
```

### 방안 7 — 잠금 키를 세션에서 목적지 파일로 (목적지 자신의 fd에 flock)
```sh
# 문제: 잠금이 세션별 — 같은 목적지를 쓰는 다른 세션과 직렬화되지 않는다
(
  flock -x -w 2 9 || exit 1
  [ -s "$dest" ] || printf '%s\n\n' "$TITLE" >> "$dest"     # 크기 판정과 쓰기가 세션 사이에서 겹친다
  printf '%s' "$block" >> "$dest"
) 9>>"$state_dir/$session.lock"

# 고친: 세션 잠금은 그대로 두고, 목적지를 덧붙이기 모드로 연 fd에 한 번 더 flock
(
  flock -x -w 2 9 || exit 1                                  # 세션 몫(사이드카) 보호
  exec 8>>"$dest" && flock -x -w 2 8 || { to_sidecar; exit 0; }   # 목적지 단위 — 모든 세션이 같은 잠금
  size=$(stat -c %s -- "$dest")                              # 크기 판정·사이드카 이동·덧붙이기를 이 안에서
  [ "$size" = 0 ] && out="$TITLE"$'\n\n'"$chunk" || out="$chunk"
  printf '%s' "$out" >&8
) 9>>"$state_dir/$session.lock"
```
잠금 파일을 따로 두지 않고 목적지 fd에 거는 이유: 목적지 폴더가 사람이 읽는 문서 폴더라 잠금 파일을 남기지 않으려 했다.\
대가: 이 잠금은 경로가 아니라 **그 순간의 inode**에 붙는다 — 쓰는 사이 경로의 파일이 rename으로 교체되면 잠금도 쓰기도 옛 inode에 남는다. 그래서 쓰기 뒤 inode 대조를 함께 넣었다([atomic-file-replace](../../reliability/atomic-file-replace/) 「교체하는 쪽을 잠글 수 없을 때」).\
확인: 10개 세션이 5건씩 동시에 기록하는 실험을 최종 코드로 3회 — 매번 제목 줄 1개·블록 50개·중복 0.

### 방안 8 — 잠금을 못 잡은 경로의 "비었나 확인 → 삭제"를 없앤다
```sh
# 문제: 덧붙이기 모드로 여는 것만으로 빈 목적지가 생긴다 → 잠금 실패 경로에서 "내가 만든 빈 파일"을 치우려 함
exec 8>>"$dest" && flock -x -w 2 8 || {
  [ "$created" = 1 ] && [ ! -s "$dest" ] && rm -f -- "$dest"   # 확인과 삭제 사이에 다른 세션이 기록하면 그 기록째 삭제
  to_sidecar; exit 0
}

# 고친: 이 경로에서는 목적지를 지우지 않는다 — 빈 파일이 남을 수 있음을 한계로 기록
exec 8>>"$dest" && flock -x -w 2 8 || { to_sidecar; exit 0; }
```
무엇이 깨졌나: 정리를 넣은 곳이 하필 **잠금을 잡지 못한** 경로라 그 안의 check-then-act를 보호할 구간이 없었다(리뷰에서 확인~삭제 사이를 벌려 재현).\
삭제 함수와 호출 5곳을 지웠고, 훅이 목적지를 지우지 않는다는 것을 `rm` 래퍼로 직접 확인하는 테스트를 더했다.

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 세션(호출자)별 잠금 | 각 잠금이 지키는 저장 단위가 그 세션 것뿐이다 | 없음 | 저장 단위를 공유하면 잠금끼리 서로 막지 않아 겹친다 | 세션 전용 파일 |
| 7. 목적지 fd에 flock | 모든 writer가 같은 목적지를 덧붙이기 모드로 열고 같은 방식으로 잠근다 | 잠금 대기, 실패 시 우회 경로 | 경로의 파일이 rename으로 교체되면 잠금이 옛 inode에 남는다 | 잠금 파일을 둘 수 없는 공유 기록 파일 |
| 별도 잠금 파일(방안 4) | 잠금 파일을 지우거나 옮기는 주체가 없다 | 파일 하나 | 잠금 파일을 지우면 두 writer가 다른 잠금을 쓴다(split-lock) | 상태 디렉토리처럼 잠금 파일을 둘 수 있는 곳 |
| 잠금 밖 정리 | — | — | 확인과 행동 사이에 다른 writer가 끼어든다 | 없음 — 정리는 잠금 안에서만 |
| 8. 정리 제거 | 남는 잔해(빈 파일)가 해롭지 않거나 다음 단계가 흡수한다 | 잔해가 남을 수 있음(한계로 기록) | 잔해를 "의미 있음"으로 읽는 소비자가 있으면 오판 | 실패 경로의 사후 정리 |

**결론**: 잠금 키는 호출자가 아니라 **불변식이 걸린 공유 대상**에서 고른다 — 같은 파일을 쓰는 모든 writer가 같은 잠금을 잡아야 한다.\
잠금 파일을 둘 수 있으면 별도 잠금 파일(방안 4)이 낫다 — 목적지가 교체돼도 잠금 자체는 그대로다(잠금을 따르지 않는 교체자가 쓰는 사이 파일을 바꾸는 문제는 어느 쪽이든 남는다).\
둘 수 없으면 목적지 fd 잠금(7)에 쓰기 뒤 inode 대조를 더한다.\
잠금을 잡지 못한 경로는 아무것도 보호하지 못하므로, 그 경로의 정리는 잠금 안으로 옮기거나 그럴 수 없으면 **하지 않는 쪽**(8)이 낫다 — 잔해 하나는 남의 기록을 지우는 것보다 싸다.

검증 기록(이 절): 2026-11-20 사건 기록·코드 대조·추상화(Claude 초안) — 세션별 잠금에서의 동시 기록 손상(실측), 목적지 fd 잠금 뒤 동시 기록 실험 3회, 잠금 실패 경로 삭제의 경합 재현과 삭제 제거를 작업 기록·코드와 대조.

## 방안 비교 — 로그 보내기 같은 부수 I/O 를 로그를 남긴 스레드에서 하면, 느린 저장소가 앱의 잠금을 붙잡는다

같은 원리(4번 — 락 보유 시간 = 가장 느린 I/O 시간, 5번 — 역압이 락을 타고 무관한 경로로 번진다)가 **로그 보내기**에서 나타난 사례다.\
앱 넷이 표준 출력에 남기던 로그 줄을 원격 저장소의 스트림(Redis Stream, `XADD logs MAXLEN ~ 10000 * level <수준> line <줄>`)에도 넣게 바꿨다.\
새 의존성을 들이지 않으려고 각 앱이 소켓을 열어 Redis 의 프로토콜(RESP)을 직접 썼다.\
요구는 둘이었다 — "출력의 줄은 그대로" 와 "로그 보내기의 실패가 앱의 일을 멈추거나 늦추지 않는다".\
처음 구현에서 넷의 보내는 방식이 갈렸다 — 둘은 **로그를 남긴 스레드가 그 자리에서** 보냈고(연결 · 응답 읽기 300ms 제한, 실패하면 30초 쉼, 오류는 삼킴), 둘은 대기열에 넣고 일꾼 하나가 보냈다.

```text
[처음 — 부른 스레드에서 보냄]

  감시 바퀴 스레드 ─ log.warn() ─▶ appender ─ sendLock.lock() ─ connect · write · read ─▶ Redis
  요청 스레드     ─ log.info() ─▶ appender ─ sendLock.lock() ⏳ (앞 스레드가 쥔 채 쓰기에서 멈춤)

  요청 A ─ run_lock 획득 ─ 작업 실행 ─ log_run("run …") ─ XADD … 느린 답(0.25초) ─ run_lock 해제
  요청 B ─────────────────────────────── run_lock.acquire(blocking=False) ✗ ─▶ 429 busy

[고친 뒤 — 대기열 + 일꾼 하나]

  어느 스레드든 ─ log.x() ─▶ 대기열에 넣기(넘치면 그 줄만 버림) ─▶ 곧 돌아옴
                                   │
                        일꾼 스레드 하나 ─ connect · write · read(기한) ─▶ Redis
```

### 증상

명세에서 출발해 따로 쓴 테스트가 둘 모두에서 이 요구를 깼다.

- **JVM 의 감시 서버** — appender 가 보내기를 잠금 하나(`sendLock`)로 줄 세웠다. 읽지 않는 상대에게 약 5MB 짜리 줄을 보내자 로그 호출이 **15초가 넘도록** 돌아오지 않았고, 그동안 다른 스레드의 로그 호출도 그 잠금에서 기다렸다(감시 바퀴 스레드가 붙잡히는 길). 재현 테스트 둘을 다시 돌린 결과는 `2 tests completed, 2 failed` 였다.
- **Python 의 실행 서버** — 실행 자리는 하나(`run_lock`)이고, 자리를 얻지 못한 요청은 기다리지 않고 `429 busy` 를 받는다. 실행 결과 줄(`run …`)은 자리를 놓기 **전에** 남기는데, 그 줄의 보내기가 같은 스레드에서 돌았다. 시간 제한(0.3초) **안에서** 0.25초 늦게 답하는 가짜 Redis 아래, A 의 결과 줄을 보내는 동안 들어온 B 가 `429 busy` 를 받았다. 이름 풀이가 2초 걸리게 하자 로그 한 줄에 2.0초가 걸렸다.

### 진단의 차례

1. 네 구현의 보내는 방식이 갈린 것을 보고, "실패가 앱을 늦추지 않는다"를 구현을 보지 않고 명세의 눈으로 시험하게 했다 — 닫힌 포트 · 답하지 않음 · 읽지 않음 + 큰 줄 · 늦게 답함 · 느린 이름 풀이.
2. 닫힌 포트 · 답하지 않음은 시간 제한 덕에 짧게 끝났다 — 처음 구현의 스모크(응답 없는 소켓에서 `/health` 6~7ms)도 이 경우만 보았다.
3. 늦지만 **성공하는** 답(0.25초 < 0.3초)은 시간 제한에 걸리지 않는다 — 실패가 아니므로 쉬지도 않고, 줄마다 그 시간을 부른 스레드가 낸다. 부른 스레드가 잠금을 쥐고 있으면 그 시간은 잠금을 기다리는 모두의 시간이 된다.
4. 이름 풀이(`getaddrinfo`)에는 연결 시간 제한이 걸리지 않는다 — 2초 풀이가 그대로 2초 로그 호출이 됐다.
5. 결론: 문제는 시간 제한의 크기가 아니라 **누가 기다리나** 였다. 제한을 줄여도 "제한 안의 느린 성공"과 "제한 밖의 단계(이름 풀이)"는 부른 스레드에 남는다.

### 방안 1 — 로그를 남긴 스레드가 그 자리에서 보낸다 (처음 형태)
```kotlin
class StreamAppender : UnsynchronizedAppenderBase<LogEvent>() {
    private val sendLock = ReentrantLock()
    override fun append(event: LogEvent) {
        if (now() < pausedUntil) return
        sendLock.lock()                                   // 한 번에 한 줄 — 앞 줄이 멈추면 모두 기다린다
        try {
            if (!send(host, event.level, line(event))) pausedUntil = now() + PAUSE
        } catch (error: Exception) {
            pausedUntil = now() + PAUSE
        } finally {
            sendLock.unlock()
        }
    }
}
```
```python
def handle_run(self, request):
    if not self.server.run_lock.acquire(blocking=False):
        raise Rejection(429, "busy")                      # 기다리지 않는다
    try:
        result = run_job(request)
        log_line(request.id, f"run {result.summary}")     # 자리를 쥔 채 — 안에서 원격 저장소로 보낸다
        return result
    finally:
        self.server.run_lock.release()

def log_line(request_id, message):
    print(f"{request_id}:{SERVICE}:{message}", flush=True)
    log_stream.send(message)                              # 연결 · 쓰기 · 응답 — 느리면 부른 스레드가 그만큼 기다린다
```

### 방안 2 — 대기열에 넣고 일꾼 하나가 보낸다, 넘치면 그 줄만 버린다 (이 사례에서 적용)
```kotlin
class StreamAppender : AsyncAppender() {                  // 로깅 라이브러리의 비동기 appender — 대기열 + 일꾼 스레드
    init {
        queueSize = 1024
        isNeverBlock = true                               // 대기열이 차도 부른 스레드는 기다리지 않는다(그 줄은 버림)
    }                                                     // 80% 가 차면 info 이하부터 버린다(라이브러리의 기본)
    override fun append(event: LogEvent) {
        if (host == null || sending.get()) return         // 일꾼이 보내는 동안 일꾼에서 생긴 로그는 넣지 않는다(되먹임)
        super.append(event)                               // 대기열에 넣기만
    }
    private inner class Sender : UnsynchronizedAppenderBase<LogEvent>() {   // 일꾼 스레드에서만 돈다
        override fun append(event: LogEvent) {
            if (now() < pausedUntil) return               // 쉼은 일꾼만 본다 — 잠금이 없다
            if (!send(host, event.level, line(event))) pausedUntil = now() + PAUSE
        }
    }
}
```
```python
class LogStream:
    def __init__(self, address):
        self.pending = collections.deque()
        self.condition = threading.Condition()
        threading.Thread(target=self.send_pending, daemon=True).start()
        atexit.register(self.flush, 1.0)                  # 끝날 때 길어야 1초 비운다 — 시작 실패의 줄도 닿게

    def enqueue(self, level, line):                       # 부른 스레드는 여기까지만
        with self.condition:
            if len(self.pending) >= 1000:
                return                                    # 넘치면 그 줄은 스트림에 가지 않는다(출력에는 남았다)
            self.pending.append((level, line))
            self.condition.notify_all()

    def send_pending(self):                               # 일꾼 하나
        while True:
            with self.condition:
                self.condition.wait_for(lambda: self.pending)
                level, line = self.pending.popleft()
            try:
                self.send(level, line)                    # 느린 답 · 이름 풀이는 일꾼만 기다린다
            except Exception:
                pass                                      # 일꾼이 죽어 뒤의 줄이 조용히 멈추지 않게
```
나머지 둘도 같은 꼴이다 — 버퍼 1024칸의 채널 뒤 고루틴 하나(Go), 같은 비동기 appender(다른 JVM 앱).

### 방안 3 — 유계 큐 + 대기 상한, 넘으면 에러로 알린다 (위 변형 C)
```rust
fn input(&self, bytes: Vec<u8>) -> Result<(), SendError> {
    self.input.send_timeout(bytes, INPUT_WAIT).map_err(|_| SendError::Stalled)   // 버리지 않고 실패를 돌려준다
}
```
일꾼에게 넘기는 것은 같고, 넘칠 때 **버리지 않고** 부른 쪽에 실패를 알린다.

### 확인

- 고장 내기 — Python 쪽은 대기열에 넣는 줄(`enqueue`)을 곧바로 보내는 줄(`send`)로 되돌리자 22개 가운데 FAIL 3 · ERROR 1(busy · 이름 풀이 · 대기열 · 일꾼 예외)이었다.
- JVM 쪽은 처음 테스트가 `neverBlock` 을 지워도 모두 통과했다 — 대기열을 채울 만큼 느린 상대가 없었다. 답을 250ms 늦추는 가짜 Redis 에 1100줄을 남기는 테스트를 더해 "대기열이 차도 로그 호출이 막히지 않고, 대기열 크기 안의 줄은 버리지 않는다"를 보게 했다.
- 실행 서버의 자리 테스트 — A 의 결과 줄이 느린 가짜 Redis 에 붙잡혀 있는 동안 `run_lock.locked()` 가 거짓이고, 곧바로 온 B 가 `200` 을 받는다.

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 부른 스레드에서 보냄 | 상대가 늘 빠르다 | 없음(코드가 가장 짧다) | 느린 성공 · 이름 풀이 · 막힌 쓰기가 부른 스레드와 그 스레드가 쥔 잠금 전부를 붙잡는다 | 부르는 쪽이 잠금을 쥐지 않고, 늦어져도 되는 일괄 작업 |
| 2. 대기열 + 일꾼 하나, 넘치면 버림 | 그 일은 잃어도 되는 부수 작업이다 | 스레드 하나 · 대기열 · 끝날 때 비우기 | 넘쳐 버린 줄은 흔적이 없다 · 쉬는 30초 동안의 줄도 가지 않는다 · 일꾼이 멈추면 뒤의 줄 전부가 멈춘다(그래서 일꾼의 I/O 에도 기한이 필요하다) | 로그 · 지표처럼 앱의 일보다 덜 중요한 내보내기 |
| 3. 유계 큐 + 대기 상한, 넘으면 에러 | 잃으면 안 되는 데이터다 | 3 과 같음 + 부른 쪽의 에러 처리 | 상한 동안은 부른 쪽이 기다린다 | 터미널 입력처럼 한 바이트도 버리면 안 되는 흐름 |

**결론**: 부수 I/O 의 실패 정책("삼키고 쉰다")만으로는 "앱을 늦추지 않는다"가 지켜지지 않는다 — 느리지만 성공하는 경우와 시간 제한 밖의 단계는 실패가 아니므로 정책이 손대지 않는다.\
그 I/O 를 **누가 기다리나**를 정해야 하고, 잠금을 쥔 스레드는 기다리는 쪽이 되면 안 된다. 잃어도 되는 내보내기는 방안 2, 잃으면 안 되는 흐름은 방안 3 이 맞다.\
일꾼으로 옮겨도 일꾼 자신의 I/O 에 기한이 없으면 일꾼이 멈추고 그 뒤의 줄이 조용히 사라진다 — 이 사례에서 그 기한이 쓰기에 걸리지 않았던 일은 [http-request-timeout-scope](../../../java/http-request-timeout-scope/) 의 「방안 비교」에 있다.

검증 기록(이 절): 2026-12-21 — 사건 기록(재현 수 · 고장 내기 결과)과 네 구현의 고치기 전후 코드 대조·추상화. 15초 · 0.25초 · 2.0초 · 22개 가운데 FAIL 3 · ERROR 1 은 사건 기록의 값이다. 넘쳐 버린 줄의 수를 남기는 일은 하지 않았다.
