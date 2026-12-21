# issue/os/subprocess-lifecycle-and-pipes — 정답

태그: `resource-bounding`

## 정답
<!-- 질문 1:1 대응 -->

1. **wait 없음 = 좀비.** 종료된 자식은 부모가 `wait`로 종료 상태를 회수하기 전까지 프로세스 테이블에 **좀비**로 남는다.\
`kill`만 보내고 끝내면 좀비가 남고, 회수 전에 "연결 끊김" 이벤트를 내보내 상태 순서도 어긋났다.\
자식 stdin 쓰기가 실패했을 때 바로 `return`하면 회수도 안 되고, 쓰기 실패(EPIPE)는 대개 자식이 **먼저 죽은 결과**라 진짜 원인은 자식의 stderr·종료 코드에 있는데 그것을 잃는다.\
쓰기 오류는 저장만 하고 **항상 wait_with_output**한 뒤, 반환 우선순위를 "자식 stderr > 쓰기 오류"로 둔다.\
단 입력을 전부 쓴 **뒤에** 출력을 읽기 시작하면, 입력·출력이 파이프 버퍼보다 클 때 2번과 같은 교착이 생긴다(자식은 stdout이 차서 멈추고 부모는 stdin 쓰기에서 멈춤) — 쓰기는 별도 스레드에서 드레인과 동시에 하고, 다 쓰면 stdin을 닫아 EOF를 준다.
   > **좀비(zombie)** — 실행은 끝났지만 부모가 종료 상태를 회수하지 않아 테이블 항목만 남은 프로세스.

2. **한 스트림만 드레인 → 교착.** 파이프는 유한 버퍼(리눅스 기본 64KiB — OS·설정마다 다름)다.\
자식이 stderr에 계속 쓰면 버퍼가 차는 순간 자식의 `write`가 **블록**된다.\
부모는 stdout의 EOF를 기다리고, 자식은 stderr 버퍼가 비기를 기다린다 — 서로를 기다리는 **교착**이다.\
타임아웃은 이것을 "부분적으로만" 막는다(멈춘 채 시간을 버림).\
교정은 **모든 스트림을 동시에 드레인**(스트림별 스레드)하는 것이다. 두 스트림을 합치는 방법(stderr → stdout 리다이렉트)은 stdout이 바이너리 산출물이면 텍스트가 섞여 **손상**되므로 선택하지 않았다.

3. **손자가 쥔 write-end.** 파이프 EOF는 그 파이프의 **모든 write-end가 닫혀야** 온다.\
자식을 kill해도, 자식이 띄운 손자 프로세스가 stdout write-end를 상속해 살아 있으면 EOF가 오지 않아 드레인 스레드와 그 `join`이 무한 대기한다.\
드레인 결과를 채널로 받아 **타임아웃 있는 수신**(`recv_timeout`)으로 기다리고, 성공 판정은 `exit 0 AND 출력이 비어 있지 않음`으로 한다.\
근본적으로 손자까지 정리하려면 프로세스 그룹 단위 종료가 필요하다(남은 과제로 기록 — [process-group-and-tree-termination](../process-group-and-tree-termination/)).

4. **stdio 순수성.** stdin/stdout을 프로토콜 전송로로 쓰면 그 채널에는 **프로토콜 메시지만** 흘러야 한다.\
패키지 러너가 "설치할까요?" 확인 프롬프트를 띄우면 그 프롬프트가 stdin(=프로토콜 채널)에서 응답을 기다리며 **영원히 멈추고**, 부모는 프로토콜 응답을 기다린다(러너·버전에 따라 비TTY에서는 자동 승인하기도 하므로, 동작에 기대지 말고 명시 옵션으로 고정한다).\
확인을 자동 승인 옵션으로 끄고(`--yes`), 로그는 stderr로 분리해 드레인·노출한다. 스모크로 stdout이 순수 프로토콜인지 확인했다.

5. **열린 stdin.** 입력 파일을 주지 않은 필터형 명령(`cat >> f` 류)이나 "추가 입력을 stdin에서 읽는" CLI는 **stdin의 EOF까지** 읽는다.\
비대화 실행 환경에서 stdin이 파이프·TTY로 열린 채 아무도 쓰지 않으면 EOF가 오지 않아 **영원히 블록**된다(출력 몇십 바이트에서 정지).\
예방은 stdin을 **명시적으로 닫는 것** — `< /dev/null`, 또는 입력이 있으면 명시 리다이렉트(`cat input | cmd -`).

6. **소비자 끊김과 보조 작업자 수명.** 소비자가 끊겨도 생산자 루프가 그것을 감지하지 못하면 `readline()`에서 계속 기다리고, 정리 경로(terminate·wait)가 돌지 않아 자식이 **누적**된다(수십 개).\
핸들을 dict로 추적하면서 같은 키로 중복 시작하면 이전 자식의 참조를 잃는 race도 겹쳤다(원문은 원인을 "추정"으로 기록).\
보조 스레드도 같다 — 폴링 스레드의 정지를 명시적 close 경로에만 묶으면, 자식이 **스스로 종료**하거나 시작에 실패할 때 스레드가 영원히 남는다.\
보조 작업자의 수명은 **대상 자원의 실제 수명**(자식이 죽으면 끊기는 채널)에 결박한다.

7. **파이프 ≠ 터미널 → 버퍼링.** Python 등은 stdout이 터미널이면 줄 단위, **파이프면 블록 단위**로 버퍼링한다.\
그래서 부모가 줄 단위로 진행률을 파싱하려 해도 버퍼가 찰 때까지 아무것도 오지 않는다(`PYTHONUNBUFFERED=1`로 해결).\
2번과의 공통점: 둘 다 "자식의 stdout이 파이프라는 사실"이 동작을 바꾼다 — 파이프는 유한하고(교착), 버퍼링 정책이 다르다(지연).\
같은 사건에서 `-v`와 `-q`를 같이 줘 상쇄되어 파싱 대상 줄 자체가 안 찍힌 것도 겹쳤다.

8. **단일 인스턴스 위임.** 어떤 프로그램(예: 브라우저)은 같은 프로필로 두 번째 실행을 하면 **이미 떠 있는 인스턴스에 위임하고 즉시 종료**한다.\
그러면 "스폰한 프로세스 종료 = 창 닫힘"이라는 wait 전제가 깨져, 런처가 정리 코드를 조기에 실행했다.\
**전용 프로필 디렉토리**로 별도 인스턴스를 강제하면 스폰한 프로세스가 창 수명 동안 블록되어 wait 전제가 다시 성립한다 — 단 그 전용 프로필을 쓰는 인스턴스가 이미 떠 있으면 다시 위임되므로, 프로필은 이 런처만 쓰게 한다. 아래 「방안 비교」.

## 문제 구조 (추상화 코드)

### 변형 A — 회수(wait) 누락
① 문제 코드
```rust
fn stop(child: &mut Child) { child.start_kill(); emit(Disconnected); }   // 회수 전 이벤트, 좀비

fn run(input: &[u8]) -> Result<Out> {
    let mut child = spawn_piped()?;
    child.stdin.take().unwrap().write_all(input)?;   // 실패 시 즉시 return → wait·stderr 유실
    /* ... */
}
```
② 고친 코드
```rust
async fn stop(child: &mut Child) { child.start_kill(); child.wait().await; emit(Disconnected); }

fn run(input: &[u8]) -> Result<Out> {
    let mut child = spawn_piped()?;
    let mut stdin = child.stdin.take().unwrap();
    let data = input.to_vec();
    let writer = thread::spawn(move || stdin.write_all(&data));             // 쓰기와 드레인을 동시에 (큰 입출력 교착 방지), 끝나면 drop = EOF
    let out = child.wait_with_output()?;                                    // 항상 회수 (stdout·stderr 드레인)
    let write_err = writer.join().unwrap().err();                           // 쓰기 오류는 저장만
    if !out.status.success() { return Err(stderr_of(&out)); }             // 자식 stderr 우선
    if let Some(e) = write_err { return Err(e.into()); }
    Ok(parse(out.stdout))
}
```
무엇이 깨졌나: 종료 경로 중 일부가 wait를 건너뛰었다.\
같은 구조: reader 스레드가 블로킹 wait에 걸려 같은 핸들로 kill 불가 → kill 전용 핸들을 미리 복제 · 탭 전환(detach)·패널 닫기(kill)·앱 종료(drop)를 한 이벤트로 뭉개 누수·중복 생성 → 이벤트별 수명 분리.

### 변형 B — 파이프 드레인과 타임아웃
① 문제 코드
```java
Process p = new ProcessBuilder(cmd).redirectErrorStream(false).start();
while ((n = p.getInputStream().read(buf)) != -1) { /* ... */ }  // stderr 미소비 → 교착
p.waitFor(30, SECONDS);
```
```rust
let out = Command::new(cmd).output()?;          // 타임아웃 없음
// 또는 kill 후 drain_thread.join()  → 손자가 write-end 보유 → 무한 대기
```
② 고친 코드
```rust
let mut child = spawn(stdout=piped, stderr=piped)?;
let (otx, orx) = channel(); spawn_drain(child.stdout, CAP, otx);   // 스트림별 드레인 + 상한
spawn_drain_discard(child.stderr);                                 // 교착 방지용 소비 (진단이 필요하면 상한 두고 보관)
let status = loop {
    match child.try_wait()? {
        Some(st) => break Some(st),
        None if start.elapsed() >= TIMEOUT => { child.kill().ok(); child.wait().ok(); break None; }
        None => sleep(50ms),
    }
};
let text = orx.recv_timeout(3s).unwrap_or_default();              // join 대신 (손자가 write-end를 쥐면 드레인 스레드는 남는다 — 그룹 종료로 근본 정리)
match status { Some(st) if st.success() && !text.is_empty() => Ok(text), _ => Err(/* ... */) }
```
무엇이 깨졌나: 읽지 않은 스트림이 차서 자식이 블록됐고, 상속된 write-end 때문에 EOF가 오지 않았다.\
같은 구조: 요약 호출 러너 · 세션 아카이브 러너(스트림별 드레인 + 출력 상한 + kill/reap) · 외부 인코더 호출(스트림별 동시 드레인 채택, 스트림 합치기는 바이너리 손상으로 선택하지 않음).

### 변형 C — stdio 프로토콜 순수성
① 문제 코드
```rust
Command::new("pkg-runner").arg("adapter")        // 첫 실행 시 설치 확인 프롬프트가 stdin 점유
    .stdin(piped()).stdout(piped()).spawn()?;
```
② 고친 코드
```rust
Command::new("pkg-runner").arg("--yes").arg("adapter")   // 대화형 확인 끔
    .stdin(piped()).stdout(piped()).stderr(piped())       // 로그는 stderr로 분리·드레인
    .spawn()?;
```
무엇이 깨졌나: 프로토콜 채널에 대화형 프롬프트가 끼어들어 양쪽이 서로의 응답을 기다렸다.

### 변형 D — 열린 stdin
① 문제 코드
```bash
cat >> timeline.md                  # 입력 없음 → stdin EOF 대기
review-cli exec "$PROMPT" > out.txt  # "추가 입력을 stdin에서 읽는 중..." → 정지
```
② 고친 코드
```bash
review-cli exec "$PROMPT" < /dev/null > out.txt 2>&1
cat input.txt | review-cli exec - > out.txt   # 입력이 있으면 명시 리다이렉트
```
무엇이 깨졌나: 비대화 환경에서 stdin이 열린 채라 EOF가 오지 않았다.

### 변형 E — 소비자 끊김·보조 작업자 수명
① 문제 코드
```python
active[name] = await create_subprocess_exec("tool", "logs", "-f", name)   # 중복 시작 시 덮어쓰기
while line := await proc.stdout.readline():
    await ws.send(line)             # ws 끊김을 감지 못함 → 정리 경로 안 돎
```
```rust
thread::spawn(move || while !stop.load() { poll(); sleep(..) });   // stop은 close에서만 세팅
```
② 고친 코드
```rust
thread::spawn(move || {
    while let Ok(chunk) = rx.recv() { emit(chunk); }   // 자식이 죽으면 sender drop → 루프 종료
    stop.store(true);                                   // 자연 종료 경로도 폴링 정지
});
```
```python
# 설계(미구현): 자식 프로세스 대신 엔진 API 스트림을 직접 읽고, 태스크 취소 시 응답을 해제
# 임시: 서비스 재시작으로 cgroup 내 자식 일괄 정리
```
무엇이 깨졌나: 정리 트리거가 대상의 실제 수명(자식 종료·소비자 끊김)과 연결돼 있지 않았다.

### 변형 F — 파이프 블록 버퍼링
① 문제 코드
```python
proc = Popen(["python", "-m", "pytest", "-v", "-q"], stdout=PIPE)   # -v/-q 상쇄 + 블록 버퍼
```
② 고친 코드
```python
proc = Popen(["python", "-m", "pytest", "-v"], stdout=PIPE,
             env={**os.environ, "PYTHONUNBUFFERED": "1"})
```
무엇이 깨졌나: 파이프에 연결된 자식이 출력을 블록 버퍼링해 진행 줄이 실시간으로 오지 않았다.

## 검증 기록
- 2026-09-24: 사건 기록 대조·추상화(Claude 초안)

## 방안 비교

같은 원리(자식 수명 = 작업 수명으로 관리)에서, 그 전제가 프로그램에 따라 깨지는 경우의 두 방안.

### 방안 1 — spawn한 자식을 wait로 회수 (위 변형 A~F)
```rust
let status = child.wait()?;   // 자식 종료 = 작업 종료
cleanup();
```

### 방안 2 — 단일 인스턴스 위임 프로그램: 전용 프로필로 별도 인스턴스 강제
```bash
"$BROWSER" --app="$URL" --user-data-dir="$DEDICATED_PROFILE" \
  --no-first-run >/dev/null 2>&1 || true
cleanup   # 이 호출이 반환(창 닫힘)해야 실행
```

| | 방안 1: wait 회수 | 방안 2: 전용 프로필 강제 |
|---|---|---|
| 전제 | 스폰한 프로세스가 작업을 직접 수행하고 끝나면 반환 | 프로그램이 같은 프로필의 기존 인스턴스에 위임하고 즉시 종료 |
| 비용 | 모든 종료 경로에 wait·드레인 | 별도 프로필 디렉토리(디스크·첫 실행 비용) |
| 실패 모드 | 경로 하나 누락 시 좀비·교착 | 기본 프로필로 실행하면 즉시 반환 → 정리 조기 실행 · 프로필 락 충돌 |
| 맞는 조건 | 일반 CLI·서브프로세스 | 브라우저처럼 프로필 락 기반 단일 인스턴스 프로그램 |

결론: 기본은 방안 1이다.\
방안 1의 전제(스폰 프로세스 종료 = 작업 종료)가 프로그램의 인스턴스 모델 때문에 깨질 때만, 방안 2로 **전제를 다시 성립시킨 뒤** 방안 1을 쓴다.\
방안 2는 사용자 메인 프로필을 오염시키지 않는 부수 효과도 있다.

## 방안 비교 — 루프의 입력을 루프 안 자식이 먹는다

같은 원리(5번 — 입력이 필요 없는 자식도 부모의 stdin을 물려받는다)가 **멈춤이 아니라 조용한 조기 종료**로 나타난 사례.\
장시간 측정 배치는 계획한 회차 목록(30줄)을 here-string으로 `while read` 루프에 넣고, 회차마다 측정 스크립트를 불렀다.\
측정 스크립트는 안에서 원격 셸(ssh)과 컨테이너 명령(docker)을 썼고, 이들이 루프와 **같은 stdin**(here-string)을 물려받아 남은 29줄을 첫 회차에서 다 읽어 버렸다(재현으로 확인).\
첫 회차가 끝나자 `read`는 EOF를 받아 루프가 정상 종료했고, 배치는 그대로 끝 집계로 넘어갔다 — 30회 중 1회만 실행된 채 오류는 없었다.\
스모크는 측정 스크립트를 직접 불러서, 계획만 만드는 dry-run은 측정 스크립트를 부르지 않아서 이 경로를 밟지 않았다.\
드러난 것은 끝 집계의 판정이 회차 수 부족으로 "판정 불가"가 되었을 때다 — 배치를 고친 뒤 계획 30회 전체를 새로 돌렸다.

```text
while read seq k ld p; do           stdin = here-string (30줄)
  job.sh …                          ← 같은 stdin 상속
    └─ ssh host '…'                 ← 남은 29줄을 읽어 원격으로 보냄
done <<< "$ORDER"                   read: EOF → 루프 정상 종료 (회차 1개)
aggregate                           ← 계획 대 실행 대조 없이 집계로 감
```

### 방안 1 — 자식의 stdin을 닫는다 (이 사례에서 적용)
```bash
while read -r seq k ld p; do
  job.sh --rep "$k" --load "$ld" --proc "$p" < /dev/null >> runner.log 2>&1   # 자식은 루프 입력을 못 본다
done <<< "$ORDER"
```

### 방안 2 — 루프 입력을 다른 파일 기술자로 받는다 (일반 원리 — 이 사례에서 적용하지 않음)
```bash
while read -r -u 3 seq k ld p; do   # 루프는 fd 3에서 읽는다
  job.sh …                           # 자식이 stdin(fd 0)을 읽어도 루프 입력과 무관
done 3<<< "$ORDER"
```

### 방안 3 — 원격 셸에 입력을 주지 않는 옵션 (일반 원리 — 이 사례에서 적용하지 않음)
```bash
ssh -n host '…'                      # stdin을 /dev/null로 — ssh 호출마다 붙여야 한다
```

### 방안 4 — 계획 대 실행 대조 뒤에만 집계한다 (이 사례에서 적용 — 탐지 층)
```bash
missing=$(while read -r seq k ld p; do
  [[ -n "$(status_of "$ld" "$p" "$k")" ]] || echo "rep$k $ld p$p"
done <<< "$ORDER")
if [[ -n "$missing" ]]; then
  echo "멈춤: 실행되지 않은 회차 $(wc -l <<< "$missing")개 — $missing" >&2; exit 6
fi
aggregate
```

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 자식 `< /dev/null` | 자식이 입력을 쓰지 않는다 | 호출마다 한 토막 | 새로 추가한 호출 지점에 빠뜨리면 재발 | 루프 안 호출 지점이 적을 때 |
| 2. 루프를 fd 3으로 | 루프를 고칠 수 있다 | 루프 머리·끝 한 곳 | 자식이 fd 3까지 물려받아 읽는 경우는 막지 못한다(드묾) | 루프 안에서 부르는 것이 많거나 바뀔 때 — 한 곳에서 끝난다 |
| 3. `ssh -n` | 입력을 먹는 것이 ssh뿐이다 | 호출마다 옵션 | `docker exec -i` 같은 다른 소비자는 그대로 | 원격 셸만 쓰는 루프 |
| 4. 계획 대 실행 대조 | 회차마다 상태 산출물이 남는다 | 집계 앞 몇 줄 | 원인을 막지는 못한다(드러낼 뿐) | 모든 배치 — 1~3과 함께 두는 두 번째 층 |

**결론**: 원인을 막는 층은 루프 쪽에서 한 번에 끝나는 방안 2가 가장 넓고, 호출 지점이 몇 개뿐이면 방안 1로 충분하다 — 이 사례는 1을 썼다.\
어느 쪽이든 방안 4를 함께 둔다 — 루프가 "정상 종료"로 일찍 끝나는 결함은 종료 코드로 드러나지 않으므로, **계획한 자리가 모두 실행됐는지**를 산출물로 확인해야 한다(→ [silent-failure-vs-artifact](../../reliability/silent-failure-vs-artifact/)).\
스모크·dry-run이 실제 경로(루프 + 자식 호출)를 함께 밟지 않으면 이런 결함은 본 실행에서야 나온다.\
검증 기록: 2026-10-26 사건 기록·수정 기록 대조·추상화(Claude 초안) — 방안 2·3은 일반 원리(사례는 방안 1 + 4).

## 방안 비교 — 기한으로 자식을 죽였는데 손자가 파이프를 쥐고 있다: 기다림에 상한을 거는 곳

같은 원리(파이프 EOF 는 모든 write-end 가 닫혀야 온다 — 질문 3·변형 B)를 Go 서비스에서 다시 겪은 사례다.\
서비스는 요청마다 git 을 자식으로 띄우고 컨텍스트 기한(3초)을 건다. 기한이 지나면 `exec.CommandContext` 가 자식을 죽인다.\
기한의 합도 계약이었다: 이 서비스의 기한 + 정리 대기 < 앞단 중계 서버의 기한(4초) — 그래야 앞단이 "뒤 서버가 늦었다"와 "git 이 늦었다"를 섞지 않는다.\
테스트는 실행 파일 자리에 "손자 `sleep 8 &` 를 띄우고 자신은 `exec sleep 8`" 하는 스크립트를 넣어, 손자가 stdout 의 write-end 를 쥔 채 남는 가장 나쁜 경우를 만들었다.

```
기한 3초 ──▶ CommandContext 가 자식을 죽임 ── 손자는 살아서 stdout write-end 를 쥠
                                                │
방안 2  StdoutPipe 를 직접 끝까지 읽은 뒤 Wait   → 읽기가 손자의 수명(8초)까지 막힘 → 8.0초
방안 3  Stdout = io.Writer + WaitDelay           → Wait 가 정리 대기 뒤 파이프를 닫고 돌아옴 → 기한 + 0.5초
```

### 방안 1 — 드레인을 채널로 받고 타임아웃 있는 수신 (변형 B 의 방식)
```rust
let text = orx.recv_timeout(3s).unwrap_or_default();   // 기다림에는 상한, 드레인 스레드는 손자가 끝날 때까지 남는다
```

### 방안 2 — 파이프를 직접 끝까지 읽고 나서 Wait 한다 (리뷰 전 형태)
```go
cmd := exec.CommandContext(ctx, program, args...)
cmd.WaitDelay = time.Second              // 넣어 두었지만 이 흐름에서는 듣지 않는다
stdout, _ := cmd.StdoutPipe()
cmd.Start()
out, _ := io.ReadAll(io.LimitReader(stdout, limit+1))   // 손자가 write-end 를 쥔 동안 EOF 가 오지 않는다
err := cmd.Wait()                         // 여기까지 오지 못한다
```
테스트가 이 코드에서 8.0초를 쟀다(기한 3초). `WaitDelay` 는 이미 1초로 들어 있었는데도 효과가 없었다.\
`WaitDelay` 는 `Wait` 가 자기 손으로 관리하는 복사 고루틴·파이프를 정리하는 장치다. `StdoutPipe` 를 호출한 쪽이 `Wait` 전에 직접 읽으면, 읽기가 먼저 막혀 `Wait` 에 도달하지 못한다.

### 방안 3 — 출력을 io.Writer 로 넘기고, 정리 대기를 기한의 합에 맞춘다 (이 사례의 선택)
```go
const pipeCloseGrace = 500 * time.Millisecond   // 기한 3초 + 0.5초 < 앞단 4초

cmd := exec.CommandContext(ctx, program, args...)
cmd.WaitDelay = pipeCloseGrace
out := &limitedWriter{limit: outputLimit}          // 상한을 넘으면 overflowed 표시
cmd.Stdout = out                                    // 복사는 Wait 가 관리 — WaitDelay 가 이 파이프를 닫을 수 있다
if err := cmd.Start(); err != nil { /* ... */ }
waitErr := cmd.Wait()                              // 기한 → 죽임 → 최대 0.5초 뒤 파이프를 닫고 돌아온다
if waitErr != nil && ctx.Err() != nil { return errTimeout }
```
```go
// 테스트: 기본 기한이 3초인지, 손자가 남아도 응답(시간 초과)이 4초 안에 오는지 — 그리고 3초보다 일찍 끊지 않는지
if elapsed >= 4*time.Second || elapsed < 3*time.Second-100*time.Millisecond { t.Fatal(elapsed) }
```
직접 확인(Go 1.27, 기한 1초 · 손자 `sleep 6 &`): `StdoutPipe` + `ReadAll` 은 6초, `Stdout` 을 Writer 로 + `WaitDelay` 0.5초는 1.5초, Writer 로 넘기되 `WaitDelay` 가 없으면 6초.

| 방안 | 기다림의 상한 | 남는 것 | 맞는 조건 |
|------|---------------|---------|-----------|
| 1. 채널 + 타임아웃 수신 | 수신 타임아웃 | 드레인 스레드가 손자의 수명만큼 남는다 | 언어 런타임이 파이프 정리를 제공하지 않을 때 |
| 2. 직접 읽기 후 Wait | 없음 — `WaitDelay` 가 듣지 않는다 | 응답이 손자의 수명만큼 늦는다 | 자식이 손자를 띄우지 않는다고 보장될 때만 |
| 3. Writer + `WaitDelay` | 기한 + 정리 대기 | 손자 프로세스 자체는 살아 있다(파이프만 닫힘) | Go 1.20 이상, 출력을 메모리 버퍼로 받아도 되는 크기 |

**결론**: 기한이 자식을 죽여도 "기다림"은 파이프 EOF 에 묶여 있으므로, 기다림에 따로 상한을 건다.\
Go 에서는 `WaitDelay` 가 그 상한이지만 `Wait` 가 관리하는 파이프에만 듣는다 — 출력을 `io.Writer` 로 넘겨 복사를 `Wait` 에 맡겨야 한다(3). `StdoutPipe` 를 직접 끝까지 읽는 흐름에서는 상한이 없다(2).\
정리 대기는 기한에 더해지므로, 앞단의 기한과 합을 맞추고 그 합을 테스트로 고정한다.\
손자 자체를 끝내는 것은 여전히 프로세스 그룹 종료의 몫이다([process-group-and-tree-termination](../process-group-and-tree-termination/)) — 방안 3 은 응답이 늦지 않게 할 뿐이다.

검증 기록: 2026-11-23 — 사건 기록·리뷰 기록·수정 전후 코드 대조·추상화. 8.0초는 리뷰 전 코드에서 테스트가 잰 값이다. 세 흐름의 시간 비교는 Go 1.27.1 에서 직접 확인했다.

## 방안 비교 — 표준 입력으로 보낸 스크립트를 스크립트 안의 `docker exec -i` 가 먹는다

같은 원리(변형 D — 열린 stdin, 위 「루프의 입력을 루프 안 자식이 먹는다」)인데, 이번에 먹힌 입력은 루프의 데이터가 아니라 **스크립트 자신**이다.\
원격 서버에서 컨테이너 안의 설정 API 를 불러 설정 판을 하나 더하는 스크립트를, 로컬 파일 그대로 `ssh` 의 표준 입력으로 보내 실행했다.

```sh
ssh server 'bash -s' < add-revision.sh
```

### 증상

스크립트가 오류 없이 끝났다. 그런데 바로 다음 실행이 판 번호를 읽어 보니 **앞 판 그대로**였다 — 아무 요청도 가지 않았다.\
스크립트를 서버에 파일로 올려 실행하자 판이 하나 늘었다(`201` · 새 판 번호).

### 원인

`bash -s` 는 실행할 명령을 표준 입력에서 한 줄씩 읽는다 — 스크립트의 **나머지는 아직 표준 입력에 남아 있다**.\
스크립트 안에서 부른 `docker exec -i` 는 그 표준 입력을 물려받고, `-i` 이므로 거기서 읽은 것을 컨테이너 안의 명령으로 넘긴다 — 컨테이너 안의 명령이 입력을 읽든 말든 상관없이.\
`docker exec` 가 돌아온 뒤 `bash` 가 다음 줄을 읽으려 하면 이미 입력의 끝이다. `bash` 는 마지막으로 돈 명령의 종료 코드(0)로 끝난다.

```text
ssh 의 표준 입력 = [줄1][줄2: docker exec -i …][줄3][줄4: 요청 보내기]…
bash -s  ── 줄1 읽고 실행 ── 줄2 읽고 실행 ─┐
                                          └─ docker exec -i 가 [줄3][줄4]… 를 읽어 컨테이너로 넘김
bash -s  ── 다음 줄 읽기 → 입력 끝 → 종료 코드 0
```

### 재현 — 로컬에서 같은 꼴 (2026-12-21)

컨테이너 안의 명령을 입력을 **읽지 않는** `true` 로 두어도 같다.

```text
=== docker exec -i via bash -s < script
step 1 — before exec
exit=0                                   ← step 2 · step 3 이 사라졌다
=== docker exec (no -i) via bash -s < script
step 1 — before exec
step 2 — after exec
step 3 — the request we meant to send
exit=0
=== docker exec -i < /dev/null
step 1 — before exec
step 2 — after exec
exit=0
=== file run: bash script.sh
step 1 — before exec
step 2 — after exec
exit=0
```

### 방안 1 — 스크립트를 표준 입력으로 보낸다 (문제 코드)
```sh
# add-revision.sh
latest=$(docker exec -i app sh -c 'curl -s http://local/settings' | read_latest)   # 남은 스크립트를 먹는다
body=$(build_body "$latest")
printf '%s' "$body" | docker exec -i app sh -c 'curl -s -X POST --data-binary @- http://local/settings/revisions'
```
```sh
ssh server 'bash -s' < add-revision.sh    # 첫 docker exec -i 뒤의 줄은 실행되지 않는다 — 종료 코드 0
```

### 방안 2 — 스크립트를 파일로 올려 실행한다 (이 사례에서 적용)
```sh
scp add-revision.sh server:/tmp/add-revision.sh
ssh server 'bash /tmp/add-revision.sh' < /dev/null    # bash 는 파일에서 읽는다 — 표준 입력은 스크립트가 아니다
```

### 방안 3 — 입력이 필요 없는 자식의 입력을 끊는다 (고친 스크립트에도 함께 적용)
```sh
get() { docker exec app sh -c "curl -s http://local$1" < /dev/null; }      # -i 를 빼고, 입력도 끊는다
printf '%s' "$body" | docker exec -i app sh -c 'curl … --data-binary @-'   # -i 가 필요한 곳은 자기 파이프를 준다
```

### 방안 4 — 결과를 상태로 확인한다 (탐지 층 — 이 사례에서 알아챈 길)
```sh
before=$(read_latest_revision)
run_change
after=$(read_latest_revision)
[ "$after" -eq $((before + 1)) ] || fail "판이 늘지 않았다($before → $after)"
```

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 스크립트를 표준 입력으로 | 스크립트 안의 어떤 자식도 표준 입력을 읽지 않는다 | 없음(파일을 올리지 않는다) | `docker exec -i` · `ssh` · `read` 를 쓰는 자식 하나가 나머지를 먹고, 종료 코드 0 으로 조용히 끝난다 | 자식이 없는 짧은 스크립트 |
| 2. 파일로 올려 실행 | 원격에 쓸 자리가 있다 | 올리기 · 지우기 | 파일을 남기면 비밀 · 낡은 판이 남는다 | 자식을 부르는 스크립트 전부 |
| 3. 자식의 입력 끊기 | 어느 자식이 입력을 쓰는지 안다 | 호출마다 한 토막 | 새 호출에 빠뜨리면 재발 | 1 · 2 와 함께 — 자식이 표준 입력을 물려받지 않게 |
| 4. 상태로 확인 | 바꾼 것을 다시 읽을 수 있다 | 앞뒤 읽기 | 막지는 못한다 | 모든 원격 변경 — 종료 코드 0 은 "다 돌았다"가 아니다 |

**결론**: 스크립트를 표준 입력으로 보내면 스크립트와 자식이 **같은 입력**을 나눠 쓴다 — 자식 하나가 읽으면 스크립트의 나머지가 사라지고, 셸은 그것을 오류로 보지 않는다.\
자식을 부르는 스크립트는 파일로 실행하고(2), 입력이 필요 없는 자식에는 입력을 주지 않는다(3). 원격 변경은 늘 앞뒤 상태로 확인한다(4) — 이 사례에서도 알아챈 것은 종료 코드가 아니라 그대로인 판 번호였다.

검증 기록(이 절): 2026-12-21 — 사건 기록(첫 시도가 아무것도 보내지 않고 끝남 · 판 그대로 · 파일로 올려 `201`)과 고친 스크립트 대조·추상화. 첫 시도의 스크립트 원문은 남아 있지 않아 방안 1 의 코드는 고친 스크립트에서 입력 처리만 되돌린 꼴이다. 재현은 이 날 로컬에서 `bash -s` 와 작은 컨테이너로 직접 돌린 출력이다.
