# reliability/59-continuous-profiling — 연속 프로파일링: 늘 켜 두는 프로파일의 비용, 수집과 저장, 시간과 버전으로 견주기 — 정리 (힌트)

## 해결하는 문제

[36-profiling](../36-profiling/2-summary.md)은 부하를 재현한 상태에서 30\~60초 프로파일을 뜨는 법을 다루고, 장애 시나리오 4에서 한 줄을 남긴다. 장애 다음 날 뜬 프로파일은 평소의 모습일 뿐이니 낮은 빈도로 상시 기록하는 "지속 프로파일링"으로 장애 시각의 표본을 남기라는 것이다.\
이 노트는 그 한 줄을 맡는다. 늘 켜 두면 비용이 얼마나 드는가. 그 비용은 무엇으로 줄이나. 모은 프로파일은 어떤 꼴로 저장해 무엇과 견주나. 스택을 얻는 장치는 [os/31-os-observability-tools](../../os/31-os-observability-tools/2-summary.md)의 `perf`와 `os/42-ebpf-and-dynamic-tracing`의 eBPF가 다루므로 여기서는 가리키기만 한다. 여기서 남긴 프로파일은 [37-memory-leak-and-heap-analysis](../37-memory-leak-and-heap-analysis/2-summary.md)의 "시간에 따라 자라는 힙"을 보는 재료가 되고, [55-telemetry-pipeline-and-log-storage](../55-telemetry-pipeline-and-log-storage/2-summary.md)의 파이프라인을 로그·메트릭·트레이스와 함께 지난다.

```text
 필요할 때 뜬다(36)                          늘 켜 둔다(이 노트)
 02:10 p99 스파이크 → 02:25 저절로 회복        02:10 p99 스파이크 → 02:25 저절로 회복
 09:00 출근해서 프로파일을 뜬다               09:00 저장소에서 02:10~02:25 를 꺼낸다
 → 평소의 모습만 나온다                       → 어제 같은 시각 · 지난 버전과 빼 본다
 비용: 뜨는 30초 동안만                       비용: 하루 종일 조금씩 + 저장
```

- *연속 프로파일링(continuous profiling)*: 운영 중인 프로세스를 낮은 비용의 샘플링으로 계속 프로파일하고, 결과를 저장소에 쌓아 나중에 시각·버전·서버로 골라 보는 방식(Grafana Pyroscope 문서 "What is continuous profiling?", Parca 문서 "Overview"). 36이 "지속 프로파일링"이라 부른 것과 같다.
- *오버헤드(overhead)*: 프로파일러가 켜져 있어서 서비스가 더 쓰는 CPU·메모리·시간. 이 노트에서는 "같은 일을 끝내는 데 걸린 시간이 몇 % 늘었나"로 잰다.

쉬운 예: 차에 블랙박스를 단다. 사고가 난 뒤에 카메라를 달면 사고 장면은 없다. 블랙박스는 화질을 낮추고 오래된 영상을 덮어쓰는 대신 늘 찍는다.\
똑같은 구조다.\
실무 예: Google-Wide Profiling(GWP) 논문은 수천 대의 서버에서 도는 수천 개 애플리케이션의 프로파일을 날마다 모은다고 적는다. 이 시스템이 답하려는 물음 가운데 하나가 "How does performance differ across software versions?"다(Ren 외, IEEE Micro 2010년 7·8월호).

## 동작·원리

### 1. 필요할 때 뜨는 프로파일이 답하지 못하는 물음

필요할 때 뜨는 프로파일은 "지금 이 프로세스가 어디서 시간을 쓰나"에 답한다. 운영에서 자주 나오는 물음 셋은 이 답으로 풀리지 않는다.

| 물음 | 필요한 것 | 필요할 때 뜨면 |
|---|---|---|
| 새벽의 스파이크 때 무엇이 달랐나 | 그 시각의 표본 | 이미 지나갔다 |
| 이번 배포로 어느 함수가 느려졌나 | 배포 앞의 프로파일(베이스라인) | 앞의 것을 떠 두지 않았다 |
| 서버 500대에서 CPU를 가장 많이 쓰는 함수는 | 여러 서버의 합 | 한 대의 모습만 있다 |

- Parca 문서는 이렇게 적는다. "you never know at which point in time you are going to need profiling data, so always collect it at low overhead."
- 셋 모두 "빼기"나 "더하기"를 요구한다. 그래서 연속 프로파일링은 프로파일을 그림이 아니라 **더하고 뺄 수 있는 데이터**로 저장한다(6절).

### 2. 구성 — 수집 · 심볼화 · 저장 · 질의

```text
 ┌ 서버 ───────────────────────┐
 │ 앱(런타임의 프로파일러)        │──① 밀어 보낸다(push)──┐
 │   또는                       │◀─② 끌어 간다(pull) ───┤
 │ 에이전트(커널에서 스택 표본)    │──① ──────────────────┤
 └─────────────────────────────┘                       ▼
                                        ┌ 수집 ─→ 심볼화 ─→ 저장소 ─→ 질의·그림 ┐
                                        │ 레이블(서비스·버전·서버)과 시각을 붙인다 │
                                        └──────────────────────────────────────┘
```

- GWP 논문의 그림 1이 같은 꼴이다. 수집기(collector), 심볼화기(symbolizer), 프로파일 데이터베이스, 웹 서버로 이루어진다.
- Parca 문서 "Overview": 프로파일은 에이전트가 서버로 밀어 보내거나, 서버가 대상의 HTTP 엔드포인트에서 끌어 간다. Go가 HTTP 엔드포인트로 프로파일을 내주는 방식을 널리 퍼뜨렸다고 같은 문서가 적는다.
  - *심볼화(symbolization)*: 표본에 찍힌 메모리 주소를 함수 이름·파일·줄 번호로 바꾸는 일. 5절에서 다룬다.

### 3. 비용은 어디서 나오나 — 사건 수 × 사건 하나의 값

프로파일러의 비용은 "표본을 만드는 사건이 몇 번 일어나나"와 "사건 하나에 스택을 걷고 적는 데 얼마가 드나"의 곱이다. 사건을 만드는 방식이 둘이고, 둘의 성질이 다르다.

```text
 타이머가 만드는 사건 (CPU)                   일이 만드는 사건 (할당 · 락 · 블록)
 초당 표본 수 = 빈도 × 실행 중인 스레드 수      초당 사건 수 = 부하가 정한다
 부하가 열 배가 돼도 사건 수의 상한은 같다       부하가 열 배면 사건도 열 배
 → 빈도 하나로 비용의 상한이 정해진다           → 사건 N개에 하나만 적어야 한다
```

- 실행 중인 스레드는 코어 수를 넘지 못하므로 CPU 프로파일의 상한은 빈도 × 코어 수다. wall 프로파일도 타이머로 뜨지만 잠든 스레드까지 모두 찍으므로(36) 빈도 × 전체 스레드 수만큼 표본이 생긴다.

- Go 1.27.1의 `runtime/pprof` 소스는 CPU 프로파일의 빈도를 100Hz로 고정하고 까닭을 주석으로 적는다. 운영체제가 신호를 500Hz쯤보다 자주 내기 어렵고, 신호를 처리하는 일(대부분 스택을 얻는 일)이 싸지 않으며, 100Hz는 쓸 만한 데이터를 만들면서 시스템을 느리게 하지 않는다는 것이다.
- 일이 만드는 사건은 **건너뛰며** 적는다. Go의 `runtime.MemProfileRate`는 기본값이 512 × 1024이고 "평균 그만큼의 바이트가 할당될 때마다 할당 하나"를 적는다. `1`로 두면 할당을 전부 적는다. `SetBlockProfileRate(rate)`는 막혀 있던 시간 `rate` 나노초마다 사건 하나를, `SetMutexProfileFraction(rate)`는 경합 사건 `rate`개에 하나를 적는다(`go doc runtime`).
- JVM의 CPU 시간 표본도 빈도에 상한을 둔다. JEP 509(JDK 25, 실험 기능)의 표본은 `throttle`로 빈도를 정하고 기본값은 `500/s`(모든 플랫폼 스레드에 고르게 나눈 초당 500개)다. JEP은 빈도를 올리면 정확해지는 대신 오버헤드가 는다고 적고, 오버헤드가 충분히 낮은 `throttle`을 고르면 운영에서 계속 모으는 것이 실용적이라고 적는다.

공개된 수치는 조건이 저마다 다르다. 아래 표는 문서가 적은 값과 그 조건이다. 서로 견줄 수 있는 값이 아니다.

| 출처 | 적힌 값 | 조건 |
|---|---|---|
| GWP 논문 | 합쳐서 0.01% 미만 | 일부 서버만 · 전체 서버 프로파일은 스택 전체를 걷지 않음 · 심볼화는 다른 서버에서 |
| JEP 328(JDK Flight Recorder) | 기본 설정에서 최대 1% | SPECjbb2015, 설계 목표(Success Metrics) |
| OpenTelemetry eBPF profiler README | CPU 1% · 메모리 250MB | 시험에서 잡은 상한, 보통은 그보다 한참 아래라고 적음 |
| Google Cloud Profiler 문서 | 모으는 동안 5% 미만, 나눠 보면 보통 0.5% 미만 | 1분에 10초씩 · 복제본 가운데 하나만 |
| Grafana Pyroscope 문서 | 약 2\~5% | "a few factors"에 따라 다르다고만 적음 |

### 실험: 표본 빈도와 CPU 프로파일의 비용

Go 프로그램이 같은 양의 일(고루틴 4개가 깊이 `depth`의 재귀 끝에서 곱셈 루프를 도는 호출을 40만 번씩)을 하고, 걸린 시간을 프로파일 없이 / 100Hz / 1000Hz / 10000Hz로 잰다. 100Hz가 아닌 빈도는 `runtime.SetCPUProfileRate(hz)`를 먼저 부른 뒤 `pprof.StartCPUProfile`을 불러 얻었다(런타임이 "cannot set cpu profile rate until previous profile has finished" 경고를 내지만 먼저 정한 빈도가 쓰인다).

```go
func run(hz int, file string, workers, calls, depth int) time.Duration {
	if hz == 0 {
		return workload(workers, calls, depth)
	}
	out, err := os.Create(file)
	if err != nil {
		panic(err)
	}
	defer out.Close()
	if hz != 100 {
		runtime.SetCPUProfileRate(hz)
	}
	if err := pprof.StartCPUProfile(out); err != nil {
		panic(err)
	}
	elapsed := workload(workers, calls, depth)
	pprof.StopCPUProfile()
	return elapsed
}
```

(실험, Go 1.27.1 linux/amd64 · Linux 7.0 · Intel Core i7-13700HX · `GOMAXPROCS=4`, 조건마다 7번 반복, 2026-12-31)

```text
GOMAXPROCS=4 workers=4 calls=400000 depth=16 repeats=7
hz=0      min= 1415.2ms median= 1435.9ms max= 1481.9ms  median/off=1.000
hz=100    min= 1413.3ms median= 1449.7ms max= 1487.4ms  median/off=1.010
hz=1000   min= 1451.8ms median= 1484.2ms max= 1564.7ms  median/off=1.034
hz=10000  min= 1427.5ms median= 1474.8ms max= 1506.9ms  median/off=1.027
GOMAXPROCS=4 workers=4 calls=400000 depth=256 repeats=7
hz=0      min= 2354.8ms median= 2421.2ms max= 2442.1ms  median/off=1.000
hz=100    min= 2394.6ms median= 2433.6ms max= 2463.1ms  median/off=1.005
hz=1000   min= 2411.1ms median= 2473.4ms max= 2495.9ms  median/off=1.022
hz=10000  min= 2426.0ms median= 2475.4ms max= 2497.6ms  median/off=1.022
```

- 관찰 1 — 100Hz의 비용은 반복 사이의 편차에 묻힌다. 중앙값의 비는 두 번 돌려 1.000\~1.010이었는데, 프로파일 없는 실행의 최소와 최대가 이미 2.6\~4.7% 벌어져 있다.
- 관찰 2 — 1000Hz는 중앙값이 1.1\~3.4% 느렸다(두 깊이 × 두 번). 빈도가 열 배면 표본도 열 배다. 프로파일에 든 표본은 깊이 16에서 100Hz 575개, 1000Hz 5,736개였다.
- 관찰 3 — 10000Hz를 청해도 표본은 1000Hz와 같았다(깊이 16에서 5,761개, 깊이 256에서 9,703개 대 9,926개). 이 환경에서는 스레드마다 초당 약 1,000개가 상한이었다 [?: 상한이 어디서 정해지는지는 확인하지 않았다].
- 해석: 타이머가 만드는 사건은 빈도가 상한을 정하므로, 기본 빈도에서는 비용을 재기조차 어렵다. 이 결과는 Go 런타임의 CPU 프로파일러와 이 부하에 대한 것이다. 스택을 얻는 방법이 다른 프로파일러에 그대로 옮길 수 없다.

### 실험: 사건마다 적는 프로파일의 비용

같은 방식으로 일이 만드는 사건을 본다. 할당 실험은 고루틴 4개가 64바이트 객체를 500만 번씩 만들고, 블록 실험은 고루틴 4쌍이 버퍼 없는 채널로 30만 번씩 주고받는다. 프로그램 첫머리에서 `runtime.MemProfileRate`나 `runtime.SetBlockProfileRate`를 한 번 정한다.

(실험, 같은 환경, 조건마다 7번 반복 · 프로세스를 따로 띄움, 2026-12-31)

```text
alloc rate=0       min=  276.1ms median=  284.7ms max=  291.1ms
alloc rate=524288  min=  277.6ms median=  285.3ms max=  305.4ms
alloc rate=4096    min=  334.3ms median=  351.7ms max=  356.5ms
alloc rate=1       min=10273.2ms median=10364.0ms max=10479.4ms
block rate=0       min=  284.4ms median=  302.7ms max=  334.8ms
block rate=1000000 min=  311.3ms median=  324.6ms max=  341.8ms
block rate=10000   min=  315.0ms median=  345.9ms max=  356.9ms
block rate=1       min=  660.4ms median=  701.0ms max=  719.6ms
```

- 관찰 1 — 기본값(512KB마다 하나)은 끈 것과 구별되지 않았다. 284.7ms 대 285.3ms다.
- 관찰 2 — 할당을 전부 적으면(`rate=1`) 같은 일이 36배 걸렸다(284.7ms → 10,364.0ms). 다시 돌려도 283.5ms → 10,411.1ms였다.
- 관찰 3 — 블록 사건을 전부 적으면(`rate=1`) 2.2\~2.3배 걸렸다(두 번: 302.7 → 701.0ms, 319.3 → 694.6ms). 1ms마다 하나(`rate=1000000`)는 끈 것과 최소\~최대 범위가 겹친다. 중앙값의 차이는 처음 두 번에서 +7%·−1%였고, 네 번 더 돌리니 +2\~+12%였다. 비용이 작기는 해도 0이라고는 말할 수 없다.
- 해석: 일이 만드는 사건은 **몇 개에 하나를 적는가**가 비용을 정한다. 늘 켜 둘 수 있는 것은 건너뛰며 적는 설정뿐이다. 이 실험의 부하는 사건만 만드는 극단이라 배수는 실제 서비스보다 크다.

### 4. 두 방향으로 줄인다 — 빈도, 그리고 시간과 대수

한 대에서 빈도를 낮추는 것만으로는 모자랄 때가 있고, 너무 낮추면 한 대의 프로파일이 성겨진다. GWP는 이것을 두 방향의 샘플링으로 푼다.

```text
 방향 1 (한 대 안)   : 사건 N번에 한 번 스택을 적는다            ← 빈도
 방향 2 (무리 전체)  : 어느 순간에도 일부 서버에서만 켠다          ← 시간 · 대수

        서버1  ░░██░░░░░░░░░░░░░░░░
        서버2  ░░░░░░░░██░░░░░░░░░░     █ = 프로파일을 뜨는 구간
        서버3  ░░░░░░░░░░░░░░██░░░░     합치면 "서비스"의 프로파일
```

- GWP 논문: "GWP samples in two dimensions. At any moment, profiling occurs only on a small subset of all machines in the fleet, and event-based sampling is used at the machine level." 모든 서버에서 늘 켜면 자원을 너무 많이 쓰고, 빈도만 낮추면 한 대 단위로 들여다보기에는 프로파일이 성겨진다는 것이 까닭이다. 수집기는 서버 목록에서 무작위로 일부를 골라 프로파일을 켜고 결과를 가져온다.
- Go 문서 "Diagnostics"도 같은 꼴을 권한다. 복제본이 많은 서비스에서 무작위로 하나를 골라 "X seconds for every Y seconds" 프로파일하고 저장하기를 되풀이하라고 적는다. 프로파일끼리 서로 간섭할 수 있으니 한 번에 한 종류만 모으라고도 적는다.
- Google Cloud Profiler 문서의 값이 보기다. 배포 하나에서 프로파일 종류마다 평균 1분에 한 번, 에이전트 하나를 골라 10초 동안 뜬다. 복제본이 10개면 10분 동안 프로파일이 10개쯤 생기고 복제본마다 한 번꼴이다.
- 빈도를 고를 때 하나 더 볼 것이 있다. Parca Agent는 19Hz로 뜬다. 문서가 적는 까닭은 19가 소수라서 서버에서 주기적으로 일어나는 다른 일과 겹치지 않는다는 것이다. 100Hz는 10ms마다인데 사용자 코드가 같은 주기를 쓰면 그 일이 CPU를 100% 쓰는 것처럼 찍힐 수 있다. 오버헤드를 낮추려면 20이 자연스러운 값인데 19가 그에 가깝다고도 적는다. OpenTelemetry eBPF profiler의 예시 설정에 적힌 기본값은 `samples_per_second: 20`이다.
- 커널에도 상한이 있다. `perf` 표본에 쓰는 CPU 시간이 `kernel.perf_cpu_time_max_percent`를 넘으면 커널이 표본 빈도를 낮춘다(커널 문서 `sysctl/kernel.rst`). 이 PC에서 읽은 값은 25였다.

### 실험: 표본 수와 프로파일의 오차

빈도와 시간을 줄이면 표본이 준다. 표본이 몇 개면 프로파일을 믿을 수 있는지 모형으로 본다. 함수 200개의 참 몫을 1/순위에 비례하게 정하고, 표본 N개를 뽑아 만든 프로파일이 참 몫에서 떨어진 정도(칸마다 차이의 절댓값의 합, 맨해튼 거리)와 참 몫이 1%인 함수가 몇 %로 재어지는지를 200번씩 본다.

(실험, Python 3.12.3, 씨앗 고정, 2026-12-31 — 모형이다)

```text
함수 200개, 가장 큰 몫 17.0%, 눈여겨보는 함수의 참 몫 1.00%, 시도 200번
     표본 N     거리(평균)     거리×√N         1% 함수가 재어진 몫(5%~95% 자리)
      100      0.8145       8.14           0.00% ~ 3.00%
    1,000      0.2760       8.73           0.60% ~ 1.50%
   10,000      0.0870       8.70           0.83% ~ 1.20%
  100,000      0.0279       8.82           0.95% ~ 1.05%
1,000,000      0.0087       8.73           0.99% ~ 1.02%
```

- 관찰 1 — 거리 × √N이 8.1\~8.8로 거의 같다. 표본이 100배면 오차는 10분의 1이다. GWP 논문이 실제 프로파일에서 얻은 추세선 M(X) = C/√N(X)와 같은 꼴이다.
- 관찰 2 — 표본 1,000개로는 1% 함수가 0.6%로도 1.5%로도 재어진다. 이 함수가 10% 느려진 것(1.0% → 1.1%)을 알아보려면 10만 개는 있어야 한다.
- 해석: 100Hz로 10초를 뜨면 바쁜 스레드 하나에 1,000개다. 한 구간의 프로파일은 큰 칸만 믿고, 작은 칸은 여러 구간·여러 서버를 합친 뒤에 본다. 합칠 수 있으려면 프로파일이 더할 수 있는 꼴이어야 한다(6절). 표본 오차의 배경은 [data-analysis/07-sampling-distributions-and-clt](../../data-analysis/07-sampling-distributions-and-clt/2-summary.md)에 있다.

### 5. 스택을 얻는 두 자리 — 런타임 안, 커널

| 자리 | 보기 | 얻는 것 | 치르는 것 |
|---|---|---|---|
| 런타임 안 | Go `runtime/pprof`, JFR, async-profiler | 런타임이 아는 프레임(인라인·JIT), 할당·락 프로파일, 요청 레이블 | 언어마다 따로 붙인다 · 앱의 설정이나 코드가 바뀐다 |
| 커널(eBPF 에이전트) | Parca Agent, OpenTelemetry eBPF profiler | 서버의 모든 프로세스와 커널 스택 · 앱을 고치지 않는다 | 권한 · 스택 걷기와 심볼화의 어려움 |

- 커널 쪽의 장치는 `os/42-ebpf-and-dynamic-tracing`이 다룬다. Parca Agent는 `perf_event`(`PERF_COUNT_SW_CPU_CLOCK`)에 eBPF 프로그램을 붙여 스택을 맵에 세고 10초마다 읽어 간다(Parca 문서 "Parca Agent Design").
- 권한: OpenTelemetry eBPF profiler의 예시 설정은 수집기를 root로 돌리거나 `CAP_SYS_ADMIN`·`CAP_PERFMON`·`CAP_BPF` 같은 capability와 `/proc` 접근을 주어야 하고, 쿠버네티스에서는 `hostPID: true`가 필요하다고 적는다. 이 에이전트는 서버의 모든 프로세스를 본다.
- 스택 걷기: 바깥에서 스택을 걸으려면 프레임이 이어져 있어야 한다. 프레임 포인터의 정의는 [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md)에 있다.
  - Gregg의 2024년 글에 따르면 gcc는 2004년에 프레임 포인터를 기본으로 만들지 않게 바뀌었고, 프레임 포인터 없이 컴파일된 libc에서 스택 걷기가 멈춰 애플리케이션 프레임이 빠진 부분 스택이 생긴다. 보기의 플레임 그래프에서는 표본의 15%가 `[unknown]` 위에 잘못 놓였다.
  - 배포판이 되돌리고 있다. Fedora는 38부터 `-fno-omit-frame-pointer`로 패키지를 빌드하고, Ubuntu는 24.04 LTS부터 64비트에서 프레임 포인터를 기본으로 켠다. 비용으로 Ubuntu 글은 대부분 1\~2%를, Gregg는 보통 1% 미만(한 번은 10%)을 적는다. Fedora 문서는 CPython 벤치마크에서 1\~10%를 적는다.
  - OpenTelemetry eBPF profiler는 `.eh_frame` 데이터를 써서 프레임 포인터와 디버그 심볼이 없는 시스템 라이브러리도 걷는다고 README에 적는다.
- 심볼화: GWP 논문은 애플리케이션이 대역폭과 디스크를 아끼려고 디버그·심볼 정보 없이 배포되는 것이 보통이라고 적는다. 그래서 실행 파일마다 고유한 식별자를 함께 모으고, 심볼이 남아 있는 사본으로 **나중에 다른 서버에서** 심볼화한다. Parca도 심볼을 서버에 올려 읽을 때 심볼화한다. JIT나 인터프리터 언어는 주소와 코드의 관계가 고정돼 있지 않아 에이전트 안에서 바로 심볼화해야 한다(Parca 문서).

### 6. 프로파일 한 개의 꼴 — 더하고 뺄 수 있는 데이터

널리 쓰이는 꼴은 pprof의 `profile.proto`다. gzip으로 압축한 protocol buffer이고, 무엇을 어떻게 샘플링했는지와 무관한 표현이다(pprof 저장소 `proto/README.md`).

```text
 Profile
 ├ sample[]     값들(표본 수, 시간…) + location id 의 목록(스택) + 레이블
 ├ location[]   주소 하나 → 줄 정보, 어느 mapping 에 속하나
 ├ function[]   함수 이름 · 파일 이름
 ├ mapping[]    실행 파일 · 공유 라이브러리가 메모리에 놓인 자리
 └ string_table 문자열은 모두 이 표의 번호로 적는다(0번은 빈 문자열)
```

- 같은 문서: "Samples with identical call stacks can be merged by adding their respective values, element by element." 스택이 같으면 값을 더한다. 그래서 10초짜리 프로파일 360개를 더하면 한 시간의 프로파일이 되고, 서버 500대의 것을 더하면 서비스의 프로파일이 된다. 두 프로파일을 빼면 차이가 남는다.
- 쌓인 프로파일은 레이블로 골라낸다. Parca는 프로파일의 series를 레이블 조합으로 구별하고, GWP는 표본마다 붙은 여러 차원(플랫폼·컴파일러 버전·데이터센터·빌드 리비전 등)에서 키를 골라 묶는다.
- 요청의 성질은 런타임 안에서 붙인다. Go의 `pprof.Do(ctx, labels, f)`는 `f`가 도는 동안(그 안에서 띄운 고루틴 포함) 표본에 레이블을 붙인다.
- OpenTelemetry는 프로파일을 로그·메트릭·트레이스에 이은 네 번째 신호로 다룬다. 문서 "Profiles"의 상태 표기는 Alpha이고(2026-12-31 열람), 프로파일을 특정 트레이스·span에 잇는 것과 같은 리소스의 다른 신호에 잇는 것을 두 축으로 적는다. 2024-06-07에는 Elastic이 기증한 eBPF 기반 연속 프로파일링 에이전트를 받아들였다고 알렸다. 트레이스의 구조는 [17-distributed-tracing](../17-distributed-tracing/2-summary.md)에 있다.

### 실험: 남겨 둔 구간으로 배포 앞뒤를 견준다

작은 서비스가 24초 동안 돈다. 워커 둘이 저마다 평균 2ms에 하나씩 오는 요청을 `list`와 `search`로 반반 처리한다. 수집기는 6초마다 4초씩 CPU 프로파일을 떠 구간 넷(`w0`\~`w3`)을 남긴다. 12초에 새 버전이 나가 `search` 요청의 `encode`가 네 배의 일을 한다.

```go
func handle(ctx context.Context, endpoint string, seed uint64) uint64 {
	pprof.Do(ctx, pprof.Labels("endpoint", endpoint), func(context.Context) {
		rounds := 50_000
		if endpoint == "search" && newVersion.Load() {
			rounds = 200_000
		}
		seed = encode(parse(seed), rounds)
	})
	return seed
}
```

(실험, Go 1.27.1 · 같은 PC · `GOMAXPROCS=2` · CPU 둘에 고정, 2026-12-31. 세 번 돌린 것 가운데 첫 번째의 출력이고 범위는 세 번의 값이다. `-tagfocus`로 좁혀 뺀 두 블록은 싣지 않았다)

```text
w0  요청마다 걸린 시간의 평균:  list 1963건 354µs  search 1961건 352µs
w1  요청마다 걸린 시간의 평균:  list 2002건 357µs  search 1964건 357µs
w2  요청마다 걸린 시간의 평균:  list 1990건 314µs  search 2003건 765µs
w3  요청마다 걸린 시간의 평균:  list 2039건 292µs  search 2057건 714µs
w0  Duration: 4s, Total samples = 1.54s (38.50%)
w1  Duration: 4s, Total samples = 1.59s (39.74%)
w2  Duration: 4s, Total samples = 2.26s (56.50%)
w3  Duration: 4s, Total samples = 2.19s (54.74%)
== tags w1
 endpoint: Total 1.41s of 1.59s (88.68%)
           720ms (45.28%): list
           690ms (43.40%): search
== tags w3
 endpoint: Total 2.12s of 2.19s (96.80%)
           1.62s (73.97%): search
           500ms (22.83%): list
== diff_base=w1 w3 (cum, main.*)
      flat  flat%   sum%        cum   cum%
     0.01s  0.63%  0.63%      0.93s 58.49%  main.encode
         0     0%  0.63%      0.70s 44.03%  main.handle
     0.70s 44.03% 44.65%      0.70s 44.03%  main.mix
         0     0% 44.65%     -0.22s 13.84%  main.parse
== diff_base=w0 w1 (둘 다 배포 앞)
      flat  flat%   sum%        cum   cum%
         0     0%     0%      0.06s  3.90%  main.parse
         0     0%  3.25%     -0.03s  1.95%  main.encode
         0     0%  3.25%      0.03s  1.95%  main.handle
     0.04s  2.60%  5.84%      0.03s  1.95%  main.mix
```

- 관찰 1 — 빼기(`go tool pprof -diff_base=w1.pb.gz`)가 느려진 함수를 지목한다. `encode`가 +0.93s다(세 번: +0.79\~+0.93s). 사고가 난 뒤에 뜬 `w3` 하나만 보면 `mix`가 넓다는 것밖에 알 수 없다.
- 관찰 2 — 레이블이 어느 요청인지를 말해 준다. `search`가 690ms → 1.62s(세 번: 680\~750ms → 1.43\~1.62s)다. `-tagfocus=endpoint=search`로 좁혀 빼면 `encode`는 +0.82\~+1.02s였다.
- 관찰 3 — 바뀐 것이 없는 두 구간(`w0`과 `w1`)을 빼도 0이 아니다. 세 번 돌린 가운데 가장 큰 줄이 ±0.12s였다. 세 번은 바닥을 재기에 모자랐다. 다른 일이 함께 도는 같은 PC에서 여섯 번 더 돌리니 ±0.27s까지 나왔고, `encode`의 증가도 +0.33\~+0.91s로 넓게 흩어졌다. 바닥은 여러 번 재어 잡고, 그보다 작은 차이는 읽지 않는다.
- 관찰 4 — 일이 그대로인 `parse`가 −0.22s로 나왔고(세 번: −0.24\~−0.02s), `list` 요청 하나에 걸린 시간도 325\~357µs에서 285\~314µs로 줄었다. `search`는 일이 2.5배(10만 → 25만 회)인데 시간은 2.0\~2.2배였다. 부하가 오른 뒤에 같은 일이 더 빨리 끝난 것이다 [?: 이 PC의 CPU 주파수 조절(`intel_pstate` · `powersave`)이 부하를 따라 클럭을 올린 것으로 짐작하지만 주파수를 재지는 않았다].
- 해석: 배포 앞의 구간이 이미 저장돼 있어서 비교가 된다. 다만 두 구간의 부하와 환경이 다르면 바뀌지 않은 함수도 움직이므로, 차이는 바뀌지 않은 구간끼리의 차이와 견줘 읽는다.

## 쓰이는 자료구조·알고리즘

- **해시맵 집계** — 커널 쪽 에이전트는 "스택 id → 횟수" 맵에 센다(Parca Agent의 counts 맵은 PID·사용자 스택 id·커널 스택 id의 세 값이 키다). 스택이 같으면 값만 더한다 → [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **트라이** — 더한 스택들을 접두사로 묶으면 플레임 그래프가 된다. 두 트라이를 노드마다 빼면 차이 그래프다 → [36-profiling](../36-profiling/2-summary.md), [data-structure/09-trie](../../data-structure/09-trie/2-summary.md).
- **문자열 표(사전 부호화)** — `profile.proto`는 함수·파일 이름을 `string_table`에 한 번만 적고 번호로 가리킨다. 같은 이름이 표본마다 되풀이되지 않는다.
- **표본 추출과 √N** — 오차는 표본 수의 제곱근에 반비례한다(실험: 거리 × √N이 일정). 두 방향의 샘플링은 표본을 시간·대수 쪽에서 모아 이 수를 채운다.
- **소수 빈도** — 19Hz처럼 주기가 다른 일과 맞물리지 않는 빈도를 고른다. 일정 간격 표본이 주기적인 실행과 맞물리면 치우친다는 것은 36의 같은 절에 있다.

## 적용 — 풀어나가는 법

### 1. 순서

1. **무엇에 답하려는지 정한다.** 사고 시각의 모습인가, 배포 앞뒤의 차이인가, 서비스 전체의 비용인가. 셋 모두 CPU 프로파일 하나로 시작할 수 있다.
2. **CPU 프로파일부터 기본 빈도로 켠다.** 할당·락·블록은 건너뛰며 적는 설정인지 확인한 뒤에 더한다(실험 둘째).
3. **레이블을 정한다.** 서비스·버전·서버(또는 파드)는 수집기가 붙이고, 요청의 성질(엔드포인트)은 값의 가짓수가 적은 것만 런타임 안에서 붙인다.
4. **비용을 잰다.** 켜기 전과 뒤의 CPU 사용률·p99를 같은 부하에서 견준다([19-performance-measurement](../19-performance-measurement/2-summary.md)). 문서의 수치는 내 서비스의 값이 아니다.
5. **보존을 정한다.** 촘촘한 것은 짧게, 합친 것은 길게 둔다. Cloud Profiler는 30일을 보존한다.

### 2. 켜는 법

```go
// Go: 프로파일 엔드포인트는 안쪽 주소에만 연다(net/http/pprof 문서의 예)
import _ "net/http/pprof"

go func() {
	log.Println(http.ListenAndServe("localhost:6060", nil))
}()
```

```bash
# 끌어 가는 쪽: 1분마다 10초씩 CPU 프로파일(Go 문서의 "X seconds for every Y seconds")
curl -s -o "cpu-$(date +%s).pb.gz" 'http://localhost:6060/debug/pprof/profile?seconds=10'
# JVM: 기본 설정(default.jfc)으로 계속 기록하고 디스크에는 6시간 치만 둔다
java -XX:StartFlightRecording=maxage=6h,settings=default -jar app.jar
# JVM: async-profiler 를 1시간 단위로 돌려 파일을 나눈다
asprof --loop 1h -f /var/log/profile-%t.jfr <pid>
```

- 위 명령들은 돌려 보지 않았다. `seconds` 인자는 Go 1.27.1 `net/http/pprof`의 패키지 문서에서, `maxage`·`settings`는 JDK 21 `java` 매뉴얼에서, `--loop`은 async-profiler v4.6 `ProfilerOptions.md`에서 옮겼다.
- JDK 21 매뉴얼은 `default.jfc`가 오버헤드가 낮아 계속 도는 기록에 쓸 수 있다고 적고, `profile.jfc`는 더 많은 데이터를 주지만 오버헤드가 클 수 있으니 짧게 쓰라고 적는다. `maxage`의 기본값은 제한 없음이다.
- async-profiler 문서는 `--loop`을 쓸 때 파일 이름에 시각 무늬(`%t`)를 넣지 않으면 돌 때마다 덮어쓴다고 적는다.
- 언어마다 붙이기 어려우면 서버마다 eBPF 에이전트 하나를 둔다. 동작·원리 5절의 권한을 치른다.

### 3. 비용의 상한을 지키는 설정

- 빈도: 기본값에서 시작한다(Go 100Hz, Parca Agent 19Hz, OpenTelemetry eBPF profiler 초당 20). 올릴 까닭이 생기면 한 대에서 올리지 말고 모으는 시간과 서버 수를 늘린다.
- 사건마다 적는 프로파일: "전부"를 뜻하는 값(`MemProfileRate=1`, `SetBlockProfileRate(1)`)을 운영 설정에 두지 않는다.
- 같은 프로세스에 프로파일러를 둘 이상 겹쳐 켜지 않는다. Go 문서는 프로파일 수집이 서로 간섭할 수 있다고 적는다.
- 심볼화와 집계는 서비스가 도는 서버 밖에서 한다(GWP가 오버헤드를 줄인 세 방법 가운데 하나다).

### 4. 견주는 법

```bash
# 배포 앞(base)과 뒤를 뺀다. 양수 = 늘어난 시간
go tool pprof -top -cum -diff_base=before.pb.gz ./app after.pb.gz
# 레이블로 좁힌다
go tool pprof -tags ./app after.pb.gz
go tool pprof -top -tagfocus=endpoint=search -diff_base=before.pb.gz ./app after.pb.gz
```

- 견주는 두 구간은 부하가 비슷한 것으로 고른다. 어제 같은 시각, 같은 요일이 보통의 선택이다.
- 바뀌지 않은 두 구간을 먼저 빼서 차이의 크기(노이즈의 바닥)를 본다. 그보다 작은 차이는 읽지 않는다(실험 관찰 3).
- 작은 칸의 회귀는 표본을 합친 뒤에 본다. 1% 칸의 10% 차이에는 표본 10만 개쯤이 든다(실험 셋째).

### 5. 프로파일에 든 것

- 프로파일에는 함수 이름·파일 경로·실행 파일의 자리가 들어 있다. `net/http/pprof`는 `/debug/pprof/` 아래에 힙·고루틴·명령줄(`Cmdline`)까지 내준다. 저장소와 엔드포인트의 접근을 로그 저장소처럼 다룬다.
- eBPF 에이전트는 서버의 모든 프로세스를 볼 권한을 갖는다. 에이전트의 이미지와 설정을 그 권한에 맞게 관리한다.

## 장애 시나리오와 대처

### 1. 프로파일러를 켠 뒤 레이턴시가 올랐다

- 현상: 프로파일링을 켠 배포 뒤로 p99가 오르고 CPU 사용률이 는다.
- 보이는 형태: 프로파일 자체에 런타임의 프로파일 기록 함수가 넓게 보인다. 부하가 높은 시간대에 더 심하다.
- 원인: 사건마다 적는 프로파일을 "전부"로 켰다. 실험에서 할당을 전부 적자 같은 일이 36배, 블록 사건을 전부 적자 2.2\~2.3배 걸렸다. 타이머 프로파일의 빈도를 크게 올린 경우도 같다.
- 대처: 기본 비율로 되돌린다. 더 촘촘한 데이터가 필요하면 한 대에서 짧게 뜨고(36), 늘 켜 두는 설정은 건너뛰며 적는 값만 쓴다.

### 2. 스택이 잘리거나 주소만 보인다

- 현상: 플레임 그래프에 `[unknown]`이나 16진수 주소가 넓게 나온다.
- 보이는 형태: 애플리케이션 함수가 libc 함수 위에서 끊겨 왼쪽에 따로 모인다(Gregg의 보기에서 표본의 15%). 또는 이름 없이 주소만 나온다.
- 원인: 프레임 포인터 없이 빌드된 라이브러리에서 스택 걷기가 멈췄다. 또는 배포한 실행 파일에 심볼이 없고 심볼을 따로 올리지 않았다.
- 대처: 프레임 포인터를 켠 배포판·빌드를 쓰거나 `.eh_frame`으로 걷는 에이전트를 쓴다. 빌드할 때 심볼 파일을 실행 파일의 식별자와 함께 저장소에 올린다.

### 3. 가장 필요한 때의 구간이 비어 있다

- 현상: 과부하로 서비스가 죽은 시각의 프로파일만 저장소에 없다.
- 보이는 형태: 수집기의 로그에 타임아웃이 찍혀 있다. 프로세스가 재시작된 시각 앞의 몇 분이 빈다.
- 원인: 끌어 가는 방식은 서비스가 HTTP 요청에 답해야 한다. 과부하에서는 그 요청도 밀린다. 런타임 안에 모아 두던 표본은 프로세스가 죽으면 함께 사라진다.
- 대처: 짧은 구간으로 자주 내보낸다(Parca Agent는 10초마다 읽어 간다). 프로세스 밖의 에이전트로 모으면 프로세스가 죽어도 그때까지의 표본이 남는다. 수집의 실패는 [55-telemetry-pipeline-and-log-storage](../55-telemetry-pipeline-and-log-storage/2-summary.md)의 "조용히 죽은 파이프라인"처럼 따로 감시한다.

### 4. 배포 앞뒤의 차이를 잘못 읽었다

- 현상: 차이 그래프가 지목한 함수를 되돌렸는데 나아지지 않는다. 또는 바꾸지 않은 함수가 빨라진 것으로 나온다.
- 보이는 형태: 실험에서 일이 그대로인 `parse`가 −0.22s로 나왔다. 바뀐 것이 없는 두 구간의 차이도 세 번에서 ±0.12s, 여섯 번 더 돌린 데서는 ±0.27s까지 나왔다.
- 원인: 두 구간의 부하·환경이 달랐거나 표본이 모자랐다. 실험의 4초 구간에 든 표본은 140\~230개뿐이다(세 번: 구간마다 1.44\~2.26s, 표본 하나가 10ms).
- 대처: 부하가 비슷한 구간을 고르고, 바뀌지 않은 구간끼리의 차이를 먼저 잰다. 작은 칸은 여러 구간·여러 서버를 합쳐서 본다.

### 5. 프로파일 엔드포인트가 밖에 열려 있다

- 현상: 외부에서 `/debug/pprof/`가 열린다.
- 보이는 형태: 접근 로그에 모르는 주소의 `/debug/pprof/profile?seconds=30` 요청이 이어진다. CPU가 이유 없이 조금씩 높다.
- 원인: `net/http/pprof`는 import만 해도 기본 mux(`DefaultServeMux`)에 핸들러를 등록한다. 서비스가 같은 mux를 바깥 포트에서 쓰면 프로파일 엔드포인트도 함께 나간다.
- 대처: 프로파일 엔드포인트를 안쪽 주소의 따로 된 포트에 둔다(패키지 문서의 예가 `localhost:6060`이다). 바깥 서버에는 핸들러를 직접 등록한 mux를 쓴다.

### 6. 레이블이 저장소를 불린다

- 현상: 프로파일 저장소의 크기와 질의 시간이 갑자기 는다.
- 보이는 형태: series 수가 요청 수를 따라 는다.
- 원인: 요청 ID나 사용자 ID처럼 값이 끝없이 늘어나는 것을 레이블로 붙였다. 레이블 조합 하나가 series 하나다.
- 대처: 레이블에는 가짓수가 적은 값만 쓴다. 카디널리티의 정의와 같은 문제의 메트릭·로그 쪽 모습은 [16-metrics-and-golden-signals](../16-metrics-and-golden-signals/2-summary.md)와 55에 있다. 요청 하나를 따라가야 하면 프로파일을 트레이스의 span에 잇는다.

## 핵심 문장

- 연속 프로파일링은 프로파일을 늘 모아 저장해 두고 시각·버전·서버로 골라 더하고 빼는 것이다. 지나간 사고와 배포 앞뒤의 차이는 미리 모아 둔 것이 있어야 볼 수 있다.
- 비용은 사건 수 × 사건 하나의 값이다. 타이머가 만드는 사건은 빈도가 상한을 정해, 실험에서 100Hz의 비용은 편차에 묻혔고 1000Hz는 1\~3%였다.
- 일이 만드는 사건(할당·락·블록)은 몇 개에 하나를 적는가가 비용을 정한다. 실험에서 할당을 전부 적자 36배 걸렸고 기본 비율은 끈 것과 같았다.
- 한 대의 빈도만 낮추지 않고 시간과 대수로도 줄인다. 어느 순간에도 일부 서버에서만 켜고, 합쳐서 표본 수를 채운다. 오차는 표본 수의 제곱근에 반비례한다.
- 프로파일은 스택이 같으면 값을 더하는 데이터다. 레이블로 고르고 두 구간을 빼서 읽되, 바뀌지 않은 구간끼리의 차이보다 작은 것은 읽지 않는다.
- 런타임 안의 프로파일러는 런타임이 아는 것을, 커널의 에이전트는 서버 전체를 본다. 뒤쪽은 권한과 스택 걷기·심볼화를 치른다.

## 관련 주제·근거

- 선행
  - [36-profiling](../36-profiling/2-summary.md) — 프로파일의 종류, 플레임 그래프, 세이프포인트 편향, "지속 프로파일링" 한 줄(장애 시나리오 4)
  - [os/31-os-observability-tools](../../os/31-os-observability-tools/2-summary.md) — `perf`와 스택 표본
  - `os/42-ebpf-and-dynamic-tracing` — eBPF 프로그램·맵·훅·권한(커널에서 스택을 세는 장치)
- 후속·연결
  - [37-memory-leak-and-heap-analysis](../37-memory-leak-and-heap-analysis/2-summary.md) — 힙 분석
  - [55-telemetry-pipeline-and-log-storage](../55-telemetry-pipeline-and-log-storage/2-summary.md) — 신호가 지나는 파이프라인, 레이블 카디널리티
  - [17-distributed-tracing](../17-distributed-tracing/2-summary.md) · [16-metrics-and-golden-signals](../16-metrics-and-golden-signals/2-summary.md) — 프로파일과 이어지는 다른 신호
  - [19-performance-measurement](../19-performance-measurement/2-summary.md) · [20-performance-method-and-amdahl](../20-performance-method-and-amdahl/2-summary.md) — 비용을 재는 법, 한 가지만 바꾸기
  - [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md) — 프레임 포인터
  - [languages/go/syntax/50-benchmarks-testing-b-and-reading-profiles](../../../languages/go/syntax/50-benchmarks-testing-b-and-reading-profiles/2-summary.md) — `go tool pprof -top` 읽기
- 논문·글 (모두 2026-12-31 열람)
  - Gang Ren, Eric Tune, Tipp Moseley, Yixin Shi, Silvius Rus, Robert Hundt, "Google-Wide Profiling: A Continuous Profiling Infrastructure for Data Centers", IEEE Micro, 2010년 7·8월호 — 두 방향의 샘플링, 오버헤드, 심볼화, √N 추세선 <https://research.google.com/pubs/archive/36575.pdf>
  - Brendan Gregg, "The Return of the Frame Pointers", 2024-03-17 <https://www.brendangregg.com/blog/2024-03-17/the-return-of-the-frame-pointers.html>
  - Fedora "Changes/fno-omit-frame-pointer" <https://fedoraproject.org/wiki/Changes/fno-omit-frame-pointer> · Ubuntu 블로그 "Performance engineering on Ubuntu leaps forward with frame pointers by default in Ubuntu 24.04 LTS" <https://ubuntu.com/blog/ubuntu-performance-engineering-with-frame-pointers-by-default>
- 문서·소스 (모두 2026-12-31 열람)
  - Go 1.27.1 — `runtime/pprof/pprof.go`(100Hz 주석), `go doc runtime`(`MemProfileRate`·`SetBlockProfileRate`·`SetMutexProfileFraction`), `net/http/pprof` 패키지 문서, "Diagnostics" <https://go.dev/doc/diagnostics>
  - pprof `proto/README.md` · `profile.proto` <https://github.com/google/pprof/tree/main/proto>
  - JEP 328 "Flight Recorder" <https://openjdk.org/jeps/328> · JEP 509 "JFR CPU-Time Profiling (Experimental)" <https://openjdk.org/jeps/509> · JDK 21 `java` 매뉴얼(`-XX:StartFlightRecording`) <https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html>
  - async-profiler v4.6 `docs/ProfilerOptions.md`(`--loop`) <https://github.com/async-profiler/async-profiler/blob/v4.6/docs/ProfilerOptions.md>
  - OpenTelemetry "Profiles" <https://opentelemetry.io/docs/concepts/signals/profiles/> · 블로그 "Elastic Contributes its Continuous Profiling Agent to OpenTelemetry"(2024-06-07) <https://opentelemetry.io/blog/2024/elastic-contributes-continuous-profiling-agent/> · `opentelemetry-ebpf-profiler` README와 `local.example.yaml` <https://github.com/open-telemetry/opentelemetry-ebpf-profiler>
  - Parca "Overview" · "Parca Agent Design" <https://www.parca.dev/docs/overview/> · <https://www.parca.dev/docs/parca-agent-design/>
  - Grafana Pyroscope "What is continuous profiling?" <https://grafana.com/docs/pyroscope/latest/introduction/continuous-profiling/>
  - Google Cloud Profiler "Cloud Profiler overview" · "Profiling concepts" <https://cloud.google.com/profiler/docs/about-profiler> · <https://cloud.google.com/profiler/docs/concepts-profiling>
  - Linux 커널 문서 `Documentation/admin-guide/sysctl/kernel.rst`(`perf_cpu_time_max_percent`) <https://docs.kernel.org/admin-guide/sysctl/kernel.html>
- 실험 목록
  - 표본 빈도와 CPU 프로파일의 비용(동작·원리): 고루틴 4 × 40만 호출, 깊이 16·256, 끔/100/1000/10000Hz, 7번 반복 × 두 번. Go 1.27.1, Linux 7.0, i7-13700HX.
  - 사건마다 적는 프로파일의 비용(동작·원리): `MemProfileRate` 0·524288·4096·1, `SetBlockProfileRate` 0·1000000·10000·1, 7번 반복 × 두 번(블록 쪽은 네 번 더, `1`은 한 번 더). 같은 환경.
  - 표본 수와 프로파일의 오차(동작·원리): 함수 200개의 모형, 표본 100\~100만, 200번씩. Python 3.12.3.
  - 남겨 둔 구간으로 배포 앞뒤를 견준다(동작·원리): 24초, 4초 구간 넷, `pprof.Do` 레이블, `go tool pprof -tags`·`-diff_base`. 세 번, 그 뒤 여섯 번 더. Go 1.27.1.
  - 돌리지 않은 것: eBPF 에이전트(Parca Agent · OpenTelemetry eBPF profiler — root 권한이 필요하다), JFR의 연속 기록과 async-profiler `--loop`, 프로파일 저장소(Parca · Pyroscope). 이들의 동작과 수치는 문서에서 옮겼다.
