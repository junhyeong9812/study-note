# architecture/26-performance-counters-and-cpi — 성능 카운터와 CPI: 실행 시간을 세 항으로 쪼개고, 카운터로 어느 항이 컸는지 가른다 — 정리 (힌트)

## 해결하는 문제

이 영역의 앞 편들은 느려지는 까닭을 하나씩 다뤘다. 캐시 미스([12편](../12-cache-organization/2-summary.md)), 분기 예측 실패([18편](../18-pipelining-and-branch-prediction/2-summary.md)), 비순차 실행의 한계([19편](../19-out-of-order-and-speculation/2-summary.md)), SMT와 NUMA([20편](../20-multicore-and-numa/2-summary.md))다. 그 편들의 실험은 시간만 재고 "캐시 미스 때문일 것이다"라고 해석했다. 이 편은 그 해석을 수로 확인하는 도구를 다룬다. 실행 시간을 쪼개는 식(CPI)과, CPU 안에서 사건을 세는 하드웨어 카운터다. 뒤로는 어느 함수에서 그 사건이 났는지를 찾는 프로파일링([reliability/36](../../reliability/36-profiling/2-summary.md))과 측정 방법론([reliability/20](../../reliability/20-performance-method-and-amdahl/2-summary.md))으로 넘어간다. 읽는 자리는 20편 뒤, 21편 앞이다.

```text
  top 이 보여 주는 것        CPU 사용률 100%
  알고 싶은 것              그 100% 동안 CPU는 무엇을 하고 있었나?
                            ① 명령어를 많이 실행했다        → 코드를 줄여야 한다
                            ② 메모리를 기다렸다             → 데이터 배치를 바꿔야 한다
                            ③ 틀린 예측을 되돌렸다          → 분기를 고쳐야 한다
```

- 세 경우 모두 CPU 사용률은 100%다. 사용률은 "쉬지 않은 시간의 비율"이라 그 시간에 일이 얼마나 나아갔는지를 말하지 않는다(Gregg 2017).
- 시간만 재면 ① ② ③을 가를 수 없다. 데이터의 순서나 크기를 바꿔 가며 견주는 실험을 따로 설계해야 하고, 그것도 해석에 그친다.
- CPU는 이 사건들을 스스로 세는 회로를 갖고 있다. 그 수를 읽으면 실험을 설계하지 않고도 가를 수 있다.

쉬운 예: 조립 라인.
- 하루에 걸린 시간 = 만든 부품 수 × 부품 하나에 든 박자 수 × 박자 하나의 길이다.
- 공장이 늦어졌다면 셋 가운데 하나다. 부품이 늘었거나, 부품 하나에 박자가 더 들었거나, 박자가 길어졌다.
- 박자가 더 든 까닭은 라인 곳곳의 계수기가 말해 준다. 자재를 기다린 횟수, 잘못 만든 것을 버린 횟수다.

똑같은 구조다.\
실행 시간 = 명령어 수 × 명령어당 사이클(CPI) × 사이클 시간이고, 계수기가 하드웨어 성능 카운터다.

실무 예:
- 배포 뒤 같은 요청의 CPU 시간이 30% 늘었다. 코드가 일을 더 하는가, 같은 일이 느려졌는가.
- 서버를 코어가 더 많은 기종으로 바꿨는데 요청당 지연이 그대로다.
- 자동 확장이 CPU 사용률 70%에서 서버를 늘리는데, 늘려도 처리량이 기대만큼 오르지 않는다.

## 동작·원리

이 절의 실험은 모두 한 PC에서 돌렸다. CPU i7-13700HX(P 코어 8개 · E 코어 8개, 하드웨어 스레드 24개), Linux 7.0.0-44, gcc 13.3, 2027-01-02. 이 PC는 `kernel.perf_event_paranoid`가 4라 `perf stat`이 거부된다(적용 3절). 그래서 `perf`의 출력은 문서의 예를 인용하고, 이 PC에서는 권한 없이 할 수 있는 것만 돌렸다.

### 1. 실행 시간을 세 항으로 쪼갠다 — CPI 식

```text
  CPU 시간  =  명령어 수  ×  CPI  ×  사이클 시간
             (instructions)  (cycles / instruction)  (seconds / cycle = 1 / 클록 주파수)

  단위:   초  =  명령어  ×  사이클/명령어  ×  초/사이클        ← 약분하면 초만 남는다
```

- 이 식은 항등식이다. 사이클 수를 명령어 수로 나눈 값을 CPI라 부르기로 했을 뿐이라 언제나 성립한다. 교재는 이것을 프로세서 성능의 기본 식으로 다룬다(P&H 1장 [?]).
  - *CPI(Cycles Per Instruction)*: 명령어 하나에 든 평균 사이클 수. 사이클 수 ÷ 명령어 수.
  - *IPC(Instructions Per Cycle)*: 사이클 하나에 끝낸 평균 명령어 수. CPI의 역수다. `perf stat`은 IPC를 `insn per cycle`로 찍는다.
    - 흔한 오해: "CPI는 1보다 작을 수 없다." — 비순차 코어는 한 사이클에 명령어 여러 개를 끝낸다([19편](../19-out-of-order-and-speculation/2-summary.md)). 아래 인용한 출력에는 IPC 2.2(CPI 약 0.46)인 줄이 있다.
- 쓸모는 항마다 정하는 것이 다르다는 데 있다.
  - 명령어 수: 알고리즘 · 컴파일러 · 명령어 집합이 정한다. 일을 덜 하면 줄어든다.
  - CPI: 코어의 구조와, 프로그램이 메모리 · 분기를 쓰는 모양이 정한다. 미스와 예측 실패를 줄이면 내려간다.
  - 사이클 시간: 클록 주파수가 정한다.
- "느려졌다"는 말은 이 세 항 가운데 어느 것이 커졌는지로 바꿔 물어야 고칠 곳이 정해진다.
- Gregg(2017)의 예: 10초 동안 시스템 전체를 센 출력에서 명령어 1,118,336,816,068개, 사이클 1,433,972,173,374개였다. IPC는 0.78이다. 글은 이 프로세서가 한 사이클에 명령어 넷까지 끝낼 수 있다고 적고, 그 기준으로는 최고 속도의 19.5%로 돌고 있다고 읽는다.
- 같은 글의 어림: IPC가 1.0보다 작으면 메모리에 묶여 있을 가능성이 크고, 크면 명령어 수에 묶여 있을 가능성이 크다. 글쓴이는 1.0이라는 경계를 "경험으로 지어낸 값"이라고 밝히고, 자기 시스템에서 CPU에 묶인 일과 메모리에 묶인 일의 IPC를 각각 재어 그 가운데를 쓰라고 권한다.

### 2. CPI를 다시 쪼갠다 — 기본 값과 사건마다의 벌점

```text
  CPI  ≈  CPI_기본  +  Σ ( 명령어당 사건 수  ×  사건 하나의 벌점 사이클 )

           막힘 없이     캐시 미스 · 분기 예측 실패 · TLB 미스 …
           흐를 때의 값
```

- [13편](../13-latency-numbers/2-summary.md)의 AMAT(히트 시간 + 미스율 × 미스 페널티)와 같은 모양이다. 대부분 빠르고 가끔 느린 경로의 평균을 내는 식이다.
- 사건의 수는 흔히 명령어 1,000개당으로 적는다.
  - *MPKI(Misses Per Kilo Instructions)*: 명령어 1,000개당 미스 수. 미스 수 ÷ 명령어 수 × 1,000.
  - 분기 가운데 틀린 비율(미스율)만 보면 분기가 드문 코드와 잦은 코드를 견줄 수 없다. 명령어당으로 바꾸면 CPI 식에 바로 넣을 수 있다.
- 이 식은 어림이다. 비순차 코어는 미스를 기다리는 동안 뒤의 일을 계속하므로 서로 독립인 미스는 겹쳐서 기다린다. 벌점을 미스 수만큼 그대로 더하면 실제보다 크게 나온다(실험 3의 관찰 3).

### 3. 세는 장치 — PMU와 카운터

```text
  코어의 회로                         PMU
  ┌────────────────────┐   사건 신호   ┌──────────────────────────────────────┐
  │ 명령어 은퇴        │ ───────────▶ │ 고정 카운터    [명령어] [사이클] [기준 사이클] │
  │ 분기 예측 실패     │ ───────────▶ │ 범용 카운터 0  ← 이벤트 선택(event, umask)    │
  │ 캐시 미스 …        │ ───────────▶ │ 범용 카운터 1  ← 이벤트 선택                  │
  └────────────────────┘              │   …                                          │
                                      └───────────────┬──────────────────────────────┘
                                                      │ 커널만 읽고 쓴다
                                      perf_event_open(2) → perf stat
```

- *PMU(Performance Monitoring Unit)*: CPU 안에서 사건을 세는 회로. 카운터 레지스터 여럿과, 카운터마다 무엇을 셀지 고르는 레지스터로 이루어진다. Gregg는 이 카운터를 PMC(Performance Monitoring Counter)라 부른다.
  - 카운터는 사건이 날 때마다 1 오르는 레지스터다([08편](../08-sequential-logic-clock/2-summary.md)의 순차 논리). 세는 일 자체에는 소프트웨어가 끼어들지 않는다. 프로그램을 멈추지 않고 센다.
- 카운터는 두 종류다(리눅스 커널 `arch/x86/include/asm/perf_event.h`의 `cpuid10_eax` · `cpuid10_edx`).
  - *범용 카운터*: 이벤트 선택 값을 써서 무엇을 셀지 고른다.
  - *고정 카운터*: 세는 사건이 정해져 있다. 명령어 · 사이클처럼 늘 쓰는 것을 범용 카운터를 쓰지 않고 센다.
- x86에서는 CPUID의 0AH 잎이 PMU의 판 번호, 카운터의 수와 폭, 그리고 일곱 가지 기본 이벤트가 있는지를 알려 준다. 같은 헤더의 `cpuid10_ebx`가 그 일곱을 적는다. 코어 사이클 · 은퇴한 명령어 · 기준 사이클 · LLC 참조 · LLC 미스 · 은퇴한 분기 · 틀린 분기다.
  - *LLC(Last Level Cache)*: 가장 바깥 단계의 캐시. 이 PC에서는 L3다.
- 리눅스에서 카운터는 `perf_event_open(2)` 시스템 콜로 쓴다. `perf stat`은 그 위의 도구다. 커널은 PMU마다 이벤트의 이름과 선택 값을 `/sys/bus/event_source/devices/<pmu>/events/`에 파일로 내놓는다(커널 ABI 문서 `sysfs-bus-event_source-devices-events`).
- 카운터의 쓰임은 둘이다(perf 위키 튜토리얼).
  - *세기(counting)*: 실행하는 동안 사건 수를 모아 끝에 합을 낸다. `perf stat`이 이것이고 이 편의 범위다.
  - *표본 추출(sampling)*: 카운터가 넘칠 때마다 "지금 어느 명령어였나"를 기록한다. `perf record`가 이것이다. 어느 함수에서 사건이 났는지를 알려 준다. 기록되는 위치가 실제 자리에서 밀릴 수 있다는 것(skid)과 쓰는 법은 [os/31](../../os/31-os-observability-tools/2-summary.md) · [reliability/36](../../reliability/36-profiling/2-summary.md)의 범위다.

#### 실험 1: 이 PC의 PMU를 읽기 (`pmuinfo.c` · sysfs)

CPUID 0AH 잎을 P 코어(CPU 0)와 E 코어(CPU 16)에 고정해 읽었다. 권한이 필요 없다.

(실험, i7-13700HX · Linux 7.0.0-44 · gcc 13.3 `-O2`, 2027-01-02 — CPU 0의 출력. CPU 16도 첫 줄의 번호만 다르고 같았다)

```text
cpu 0  CPUID.0AH eax=07300605 ebx=00000000 edx=00008603
  version                    5
  general-purpose counters   6 (width 48 bits)
  fixed-function counters    3 (width 48 bits)
  event 0 core cycles                  available
  event 1 instructions retired         available
  event 2 reference cycles             available
  event 3 LLC references               available
  event 4 LLC misses                   available
  event 5 branch instructions retired  available
  event 6 branch misses retired        available
```

이어서 커널이 sysfs에 내놓은 이벤트 선택 값을 읽었다(`cat /sys/bus/event_source/devices/cpu_core/events/<이름>`).

(실험, 같은 환경, 2027-01-02 — 일곱 가운데 넷. `cpu_atom`의 값도 같았다)

```text
instructions           event=0xc0
cache-misses           event=0x2e,umask=0x41
branch-instructions    event=0xc4
branch-misses          event=0xc5
```

- 관찰 1: CPUID가 알려 주는 범용 카운터는 6개, 고정 카운터는 3개이고 폭은 48비트다. 동시에 셀 수 있는 사건의 수에 상한이 있다(5절).
  - 이 수는 두 종류의 코어에 공통인 몫이다. 커널이 부팅 때 남긴 로그(`journalctl -k`)에서는 `cpu_core`가 범용 8 · 고정 4, `cpu_atom`이 범용 6 · 고정 3이었다. 커널 소스는 하이브리드 CPU의 P 코어에 CPUID가 알려 준 수보다 범용 둘과 고정 하나를 더 잡는다(`arch/x86/events/intel/core.c`).
- 관찰 2: 일곱 가지 기본 이벤트가 모두 있다. `ref-cycles`를 뺀 여섯의 sysfs 값은 커널 소스의 표와 맞는다(나머지 셋은 `cpu-cycles`가 `event=0x3c`, `ref-cycles`가 `event=0x3c,umask=0x01`, `cache-references`가 `event=0x2e,umask=0x4f`였다). `intel_perfmon_event_map`(`arch/x86/events/intel/core.c`)은 사이클을 `0x003c`, 명령어를 `0x00c0`, 캐시 참조를 `0x4f2e`, 캐시 미스를 `0x412e`, 분기를 `0x00c4`, 틀린 분기를 `0x00c5`로 적는다. `ref-cycles`는 표에서 `0x0300`이고 가짜 값(pseudo-encoding)이라는 주석이 붙어 있다. 아래 바이트가 event, 위 바이트가 umask다(sysfs `format/event`는 `config:0-7`, `format/umask`는 `config:8-15`).
- 관찰 3: 이 PC에는 CPU의 PMU가 둘이다. `cpu_core`는 CPU 0–15(P 코어), `cpu_atom`은 CPU 16–23(E 코어)를 맡는다. 커널 문서 `intel-hybrid.txt`는 하이브리드 플랫폼에서 코어 종류마다 이벤트 목록이 따로 있고, 커널이 PMU 둘을 sysfs에 내놓는다고 적는다. `cpu_core`에는 `slots`와 `topdown-mem-bound` 같은 이벤트가 더 있었다(7절).

### 4. 일곱 가지 기본 이벤트가 세는 것

| `perf`의 이름 | 세는 것(`perf_event_open(2)`의 설명) | 읽을 때 조심할 것 |
|---|---|---|
| `cycles` | 전체 사이클 | 주파수가 바뀌면 사이클의 길이가 달라진다 |
| `ref-cycles` | 전체 사이클, 주파수 변화에 영향받지 않음 | 시간에 비례하는 쪽이다 |
| `instructions` | 은퇴한 명령어 | 버려진 투기 실행은 들어가지 않는다 |
| `cache-references` | 캐시 접근. 보통 LLC 접근 | CPU에 따라 프리페치 등이 들어갈 수 있다 |
| `cache-misses` | 캐시 미스. 보통 LLC 미스 | L1 · L2 미스는 여기에 없다 |
| `branches` | 은퇴한 분기 명령어 | — |
| `branch-misses` | 예측이 틀린 분기 명령어 | — |

- `cycles`와 `ref-cycles`는 다른 시계다. 매뉴얼은 `cycles`에 "주파수 조절 중에 일어나는 일을 조심하라"고 적고, `ref-cycles`는 주파수 조절에 영향받지 않는다고 적는다. perf 위키는 `cycles`가 프로세서가 쉬는 동안에는 세지 않는다고 적는다.
  - CPI를 낼 때는 `cycles`를 쓴다. 코어가 실제로 돈 박자의 수이기 때문이다. 클록이 내려가면 박자가 길어져 시간이 늘어난다. 그때 커지는 항은 셋째(사이클 시간)다.
  - 메모리를 기다리는 시간은 ns로 거의 고정이다. 그런 일에서는 클록이 바뀌면 같은 기다림이 다른 사이클 수로 세어져 CPI 값도 달라진다([11편](../11-memory-hierarchy-and-locality/2-summary.md)의 실험 해설). 클록이 다른 두 실행의 CPI를 견줄 때 조심한다.
- `instructions`는 **은퇴한** 명령어만 센다. 은퇴는 결과를 되돌릴 수 없게 확정하는 일이다([19편](../19-out-of-order-and-speculation/2-summary.md)). 분기 예측이 틀려 버려진 명령어는 사이클은 썼지만 명령어 수에는 없다. 그래서 예측 실패는 CPI를 올린다.
- `cache-misses`는 보통 LLC의 미스다. L1이나 L2에서 놓쳤지만 L3에서 찾은 접근은 이 수에 없다. `cache-misses`가 적다고 해서 메모리를 기다리지 않았다는 뜻은 아니다(장애 5절).
  - 단계별 이벤트는 따로 있다. `perf stat -d`는 L1과 LLC 데이터 캐시 이벤트를, `-d -d`는 dTLB · iTLB 이벤트를 더 찍는다(perf-stat(1)).
- 커널 모드와 사용자 모드를 가려 셀 수 있다. 기본은 둘 다이고, `cycles:u`는 사용자 수준만, `cycles:k`는 커널 수준만 센다(perf 위키).

### 5. 카운터가 모자랄 때 — 다중화와 어림

```text
  카운터 2개, 이벤트 3개(A · B · C)라면

  시간 ──▶   [ A B ][ B C ][ C A ][ A B ] …     돌아가며 올린다
  A 가 실제로 세어진 시간 = 전체의 2/3

  최종 값 = 센 값 × (켜 둔 시간 ÷ 실제로 센 시간)
```

- perf 위키: 이벤트가 카운터보다 많으면 커널이 시간을 나눠 이벤트를 번갈아 카운터에 올린다(다중화). 끝에 도구가 `final_count = raw_count * time_enabled/time_running`으로 값을 늘려 적는다.
- 같은 글은 이 값이 "실제로 센 수가 아니라 어림"이라고 강조한다. 세지 않던 구간에 무슨 일이 있었는지는 모른다. 일의 모양이 시간에 따라 바뀌는 프로그램에서는 오차가 생긴다.
- 출력의 줄 끝에 붙는 괄호의 퍼센트가 그 표시다. perf-stat(1)은 이 값을 이벤트가 실제로 돈 시간 ÷ 켜 둔 시간이라고 적는다. Gregg의 출력에서 `instructions` 줄의 `(75.01%)`가 이것이다.
  - P 코어와 E 코어가 섞인 CPU에서는 퍼센트가 낮은 까닭이 하나 더 있다. 한 종류의 PMU는 프로그램이 그 종류의 코어에서 도는 동안에만 센다. perf-stat(1)의 예에서 E 코어에 고정한 프로그램의 `cycles`는 `cpu_core` 줄이 0.43%, `cpu_atom` 줄이 99.57%였다. 다른 종류의 코어에서 돈 몫은 이벤트 수를 줄여도 되찾지 못한다.
- 다중화를 피하려면 이벤트 수를 줄인다(perf 위키). 실험 1의 PC라면 P 코어는 범용 8개와 고정 4개, E 코어는 범용 6개와 고정 3개가 상한이다. 커널의 NMI 감시(watchdog)가 카운터 하나를 늘 쓰고 있어(같은 부팅 로그) 실제로는 더 적다. 다른 도구가 같은 스레드를 함께 재고 있으면 그 이벤트도 같은 차례 목록에 든다.
- 줄에 수 대신 글이 찍히는 경우가 둘 있다. `<not supported>`(Gregg의 출력에서 `stalled-cycles-frontend` 줄)와 `<not counted>`(perf 위키의 `sleep 1` 예에서 `cycles` · `instructions` 줄)다. 둘 다 그 줄의 수를 얻지 못했다는 표시이므로, 그 이벤트로 낸 비율은 읽지 않는다.

### 6. 같은 명령어 수, 다른 시간 — CPI가 움직이는 것을 본다

`perf`를 쓸 수 없는 PC에서 식의 항을 따로 얻는 길은 이렇다. 명령어 수는 기계어를 읽어 센다. 시간은 잰다. 둘을 나누면 명령어 하나에 든 시간, 곧 `CPI × 사이클 시간`이 나온다.

#### 실험 2: 카운터 없이 명령어 세기 (`icount.c`)

배열의 원소를 색인 배열이 가리키는 차례로 더하는 함수다.

```c
uint64_t gather(const uint32_t *idx, const uint64_t *a, long n) {
    uint64_t sum = 0;
    for (long i = 0; i < n; i++) sum += a[idx[i]];
    return sum;
}
```

`gcc -O2 -fno-tree-vectorize -fno-unroll-loops`로 만든 기계어에서 되풀이되는 몸은 명령어 다섯 개다(`objdump -d`: `mov` · `add` · 메모리를 읽는 `add` · `cmp` · `jne`). 이것을 실행으로 확인했다. `ptrace`로 함수 입구에 중단점을 두고, 함수가 돌아올 때까지 한 명령어씩 실행시키며(`PTRACE_SINGLESTEP`) 걸음을 셌다.

(실험, 같은 환경, 2027-01-02 — n = 1,000,000. 색인이 차례대로이고 배열이 8 KiB인 경우와, 색인이 무작위이고 배열이 256 MiB인 경우)

```text
icount: 5000007 instructions in function, 43.68 s stepping (8736 ns per instruction)
icount: 5000007 instructions in function, 43.08 s stepping (8616 ns per instruction)
```

- 관찰 1: 두 경우의 명령어 수가 5,000,007개로 같다. 5 × n에 되풀이 밖의 명령어 7개를 더한 값이다. 데이터의 크기와 순서는 명령어 수를 바꾸지 않는다.
- 관찰 2: 소프트웨어로 세면 명령어 하나에 약 8.6–8.7 µs가 든다. 아래 실험에서 같은 명령어는 약 0.1 ns에 실행됐으니 수만 배 느려진 것이다. 하드웨어 카운터가 필요한 까닭이 여기 있다. 실행을 멈추지 않고 센다.

#### 실험 3: 명령어 수가 같은 일을 데이터만 바꿔 (`work.c`)

같은 `gather`를 네 가지 데이터로, 그리고 분기가 하나 든 함수 `cond`를 두 가지 데이터로 돌렸다. `cond`는 바이트 배열을 돌며 `if (v[i] >= 128) sum += v[i];`를 되풀이한다. n = 16,777,216이고 P 코어 하나에 고정했다(`taskset -c 4`).

- `cond`는 조건부 이동으로 바뀌지 않게 `-fno-if-conversion -fno-if-conversion2`를 더해 만들었다. 기계어에 조건 분기(`jns`)가 남은 것을 확인했다.
- `cond`의 명령어 수도 실험 2의 방법으로 셌다. n = 1,000,000에서 정렬한 데이터와 섞은 데이터가 모두 6,500,371개였다. 되풀이마다 약 6.5개다.
- `tsc/iter`는 되풀이 한 번에 지나간 TSC 틱이다. TSC는 이 PC에서 약 2.30 GHz로 일정하게 간다(틱 ÷ 시간, 직접 계산). 주파수가 바뀌어도 일정하다는 점에서 `ref-cycles`에 가까운 시계다. 코어가 실제로 돈 사이클(`cycles`)은 이 PC에서 읽을 수 없었다.

(실험, 같은 환경, 2027-01-02 — 3회 가운데 첫 회, 일마다 세 번 되풀이한 것의 셋째 줄. load average 3.6–3.8)

```text
seq-small  n=16777216      9.12 ms    0.54 ns/iter    1.25 tsc/iter  sum=8581545984
rand-small n=16777216      7.66 ms    0.46 ns/iter    1.05 tsc/iter  sum=8580607515
seq-big    n=16777216     13.37 ms    0.80 ns/iter    1.84 tsc/iter  sum=140737479966720
rand-big   n=16777216    184.64 ms   11.01 ns/iter   25.36 tsc/iter  sum=281553835306523
br-sorted  n=16777216      6.52 ms    0.39 ns/iter    0.90 tsc/iter  sum=1606720434
br-random  n=16777216     78.31 ms    4.67 ns/iter   10.75 tsc/iter  sum=1606720434
```

| 일 | 데이터 | 되풀이당 명령어 | 되풀이당 시간(3회 범위) | 명령어당 TSC 틱 |
|---|---|---|---|---|
| `seq-small` | 배열 8 KiB, 색인 차례대로 | 5 | 0.46–0.54 ns | 0.21–0.25 |
| `rand-small` | 배열 8 KiB, 색인 무작위 | 5 | 0.44–0.48 ns | 0.20–0.22 |
| `seq-big` | 배열 256 MiB, 색인 차례대로 | 5 | 0.74–0.80 ns | 0.34–0.37 |
| `rand-big` | 배열 256 MiB, 색인 무작위 | 5 | 10.44–11.03 ns | 4.81–5.08 |
| `br-sorted` | 바이트 값을 정렬 | 약 6.5 | 0.29–0.41 ns | 0.10–0.14 |
| `br-random` | 같은 값을 섞음 | 약 6.5 | 4.67–4.85 ns | 1.65–1.72 |

- 관찰 1: `seq-small`과 `rand-big`은 명령어 수가 같은데 시간은 약 19–24배 다르다(직접 계산). 첫 항(명령어 수)이 같으니 달라진 것은 `CPI × 사이클 시간`이다.
- 관찰 2: `br-sorted`와 `br-random`도 명령어 수와 합이 같은데 시간은 약 12–17배 다르다. 18편의 실험과 같은 모양이고, 여기서는 명령어 수가 같다는 것을 세어 확인했다.
- 관찰 3: `rand-big`에서 접근 하나에 더 든 시간은 약 10 ns다. [11편](../11-memory-hierarchy-and-locality/2-summary.md)의 실험에서는 256 MB를 포인터로 따라갈 때 접근 하나가 220–233 ns였다. 11편의 접근은 앞 접근이 끝나야 다음 주소를 안다. 이 실험의 접근은 주소를 미리 알아 서로 독립이다. 독립인 미스는 겹쳐서 기다린다는 것(2절)과 맞는 방향이다(다른 날, 다른 클록 상태에서 잰 값이라 배수는 어림이다).
- 관찰 4: `seq-big`은 읽는 자리가 캐시보다 훨씬 큰데도(n이 원소 수의 절반이라 앞의 128 MiB를 읽는다) `seq-small`의 약 1.5배에 그친다. 차례대로 읽으면 프리페처가 미리 가져온다(11편).
- 배수는 잴 때마다 다르다. 같은 날 다시 3회 돌리니 `seq-small`이 0.36–0.38 ns로 더 빨라, `rand-big`은 그 약 28–30배, `seq-big`은 약 1.8–2.3배였다. 차이의 방향은 같았다.
- 이 실험의 한계: 카운터로 센 것이 아니다. `rand-big`이 느린 까닭이 캐시 미스인지 TLB 미스인지, `br-random`의 예측 실패율이 얼마인지는 이 실험이 말하지 못한다. 256 MiB를 4 KiB 페이지로 무작위 접근하면 TLB 미스도 함께 난다([os/10](../../os/10-paging-and-tlb/2-summary.md)). 카운터가 있으면 `cache-misses` · `dTLB-load-misses` · `branch-misses`를 세어 바로 가른다.

### 7. 네 갈래로 가르기 — Top-down

미스 이벤트를 하나씩 세는 대신, 코어가 쓴 자리 전체를 네 갈래로 나누는 방법이 있다.

```text
  슬롯(slot) = 사이클마다 코어가 받아들일 수 있는 μop 자리
               슬롯 수 = 사이클 수 × 파이프라인 폭

                          모든 슬롯
            ┌──────────┬───────────┬───────────┬──────────┐
            │ Retiring │ Bad       │ Frontend  │ Backend  │
            │ 은퇴함   │Speculation│ Bound     │ Bound    │
            │(쓸모 있음)│ 버려짐    │ 공급 부족 │ 막힘     │
            └──────────┴───────────┴───────────┴────┬─────┘
                                                     ├─ Memory Bound  (메모리를 기다림)
                                                     └─ Core Bound    (실행 자원 · 의존 사슬)
```

- 커널 문서 `topdown.txt`: TopDown 지표는 병목을 갈래로 나눈다. 1단계는 retiring · bad speculation · frontend bound · backend bound이고, 2단계에는 core bound · memory bound · branch mispredicts · machine clears 등이 있다. `perf`의 지표 정의(`adl-metrics.json`)에서 core bound는 backend bound에서 memory bound를 뺀 값이고, machine clears는 bad speculation에서 branch mispredicts를 뺀 값이다.
  - 같은 문서는 슬롯을 "사이클에 코어의 발행 폭을 곱한 것"이라고 적는다. Ice Lake부터는 슬롯을 세는 고정 카운터와 갈래의 비율을 알려 주는 레지스터가 있어 범용 카운터를 쓰지 않는다.
- 갈래의 뜻(`perf`의 지표 설명 `adl-metrics.json` · perf-stat(1)의 `--topdown`).
  - *Retiring*: 쓸모 있는 일에 쓴 슬롯. 발행된 μop이 은퇴까지 갔다. 100%면 폭을 다 쓴 것이다. 설명은 이 값이 높아도 더 빨라질 여지가 없다는 뜻은 아니라고 덧붙인다.
  - *Bad Speculation*: 틀린 투기로 버린 슬롯. 은퇴하지 못한 μop이 쓴 자리와, 되돌리느라 막힌 자리다.
  - *Frontend Bound*: 프런트엔드(가져오기 · 해독)가 백엔드에 μop을 덜 대 준 슬롯. 백엔드는 받을 수 있었다. 명령어 캐시 미스가 예다.
  - *Backend Bound*: 백엔드에 받을 자원이 없어 μop을 넘기지 못한 슬롯. 데이터 캐시 미스로 기다리는 것과 나눗셈기가 밀린 것이 둘 다 여기에 든다.
- perf-stat(1)은 조건을 단다. 이 갈래는 일이 실제로 CPU에 묶여 있을 때에만 진짜 병목이다. I/O를 기다리는 프로그램에서는 이 비율이 병목을 말하지 않는다.
- CPI와의 관계: Retiring을 키우면 대체로 IPC가 오른다(`adl-metrics.json`의 설명). CPI가 높은 까닭을 나머지 세 갈래가 나눠 설명한다. 2절의 식이 사건마다 벌점을 더하는 쪽이라면, 이쪽은 잃은 자리를 위에서부터 나누는 쪽이다. 겹쳐 기다리는 미스를 두 번 세지 않는다(해석).

## 쓰이는 자료구조·알고리즘

- **카운터 레지스터와 넘침 인터럽트** — 사건마다 1 오르는 레지스터. 넘칠 때 인터럽트를 내는 것으로 표본 추출을 만든다. [08-sequential-logic-clock](../08-sequential-logic-clock/2-summary.md) · [15-io-devices-interrupts-dma](../15-io-devices-interrupts-dma/2-summary.md)
- **가중 평균** — CPI = 기본 값 + Σ(빈도 × 벌점). AMAT와 같은 식이다. [13-latency-numbers](../13-latency-numbers/2-summary.md)
- **라운드 로빈과 어림** — 카운터보다 많은 이벤트를 번갈아 올리고, 센 시간의 비율로 값을 늘린다. 시간을 나눠 쓰는 스케줄링과 같은 생각이다. [os/08-cpu-scheduling](../../os/08-cpu-scheduling/2-summary.md)
- **누적 카운터의 차분** — `perf stat -I <밀리초>`는 간격마다 누적된 수의 차이를 찍는다(perf-stat(1)). `/proc`의 카운터를 읽는 도구들과 같은 방식이다. [os/31-os-observability-tools](../../os/31-os-observability-tools/2-summary.md)
- **결정 트리** — Top-down은 가장 큰 갈래를 골라 그 아래만 다시 나눈다. 모든 이벤트를 다 세지 않고 내려갈 가지를 고른다.

## 적용 — 풀어나가는 법

### 1. perf stat 한 장을 읽는 차례

perf 위키 튜토리얼이 싣는 출력이다. P 코어와 E 코어가 섞인 CPU에서 `dd`를 센 것이다. 이 PC에서 돌린 것이 아니다(돌리지 않음 — 권한이 없다). 칸 맞춤은 옮기며 다시 했고, `cpu_atom`의 TopdownL1 네 줄은 줄였다.

```text
 Performance counter stats for 'dd if=/dev/zero of=/dev/null count=1000000':
               621      context-switches          #    304.3 cs/sec
                 7      cpu-migrations            #      3.4 migrations/sec
                72      page-faults               #     35.3 faults/sec
          2,040.80 msec task-clock                #      0.9 CPUs utilized
         6,169,665      cpu_core/branch-misses/   #      0.3 %  branch_miss_rate         (86.46%)
     2,045,176,946      cpu_core/branches/        #   1002.1 M/sec                       (86.46%)
     8,057,111,968      cpu_core/cpu-cycles/      #      3.9 GHz                         (86.46%)
     9,568,892,085      cpu_core/instructions/    #      1.2 instructions  insn_per_cycle  (86.46%)
        12,425,379      cpu_atom/branch-misses/   #      0.3 %  branch_miss_rate         (6.67%)
     3,705,918,977      cpu_atom/branches/        #   1815.9 M/sec                       (6.90%)
     8,044,118,738      cpu_atom/cpu-cycles/      #      3.9 GHz                         (7.10%)
    17,365,600,611      cpu_atom/instructions/    #      2.2 instructions  insn_per_cycle  (6.97%)
             TopdownL1 (cpu_core)                 #      2.8 %  tma_bad_speculation
                                                  #     36.9 %  tma_frontend_bound       (86.46%)
                                                  #     31.1 %  tma_backend_bound
                                                  #     29.1 %  tma_retiring             (86.46%)
       2.169885369 seconds time elapsed
```

읽는 차례는 위에서 아래가 아니라 이렇다.

1. **`task-clock`과 `CPUs utilized`** — 이 프로그램이 CPU 위에 있던 시간이다. 경과 시간(2.17초)보다 훨씬 작으면 기다린 것이고 CPI를 볼 일이 아니다.
2. **괄호의 퍼센트** — 100%에서 멀면 어림이다(동작·원리 5절). 이 출력에서 `cpu_atom` 줄은 약 7%다. 값을 크게 늘려 적은 것이니 조심해서 읽는다. `cpu_core` 줄이 86.46%이니 `dd`가 거의 P 코어에서 돌았다고 읽는다(해석). 두 종류의 줄은 저마다 실행 전체로 늘려 적은 값이라 더하지 않는다.
3. **`instructions`와 `cycles`** — IPC가 나온다. 앞뒤 두 실행을 견준다면 명령어 수가 달라졌는지부터 본다.
4. **`branch-misses`와 미스 이벤트** — 비율과 명령어당 수로 바꿔 본다.
5. **Top-down** — 가장 큰 갈래가 내려갈 곳이다. 이 출력의 `cpu_core`에서는 frontend bound가 36.9%로 가장 크다.

#### 실험 4: 찍힌 수에서 비율을 다시 계산 (`perfstat_calc.js`)

위 출력의 `cpu_core` · `cpu_atom` 줄과 Gregg(2017)의 출력에서 수를 옮겨 IPC · CPI · 분기 미스율 · MPKI를 계산했다.

```javascript
const samples = [
  { name: 'wiki dd, cpu_core', instructions: 9_568_892_085, cycles: 8_057_111_968, branches: 2_045_176_946, branchMisses: 6_169_665 },
  { name: 'wiki dd, cpu_atom', instructions: 17_365_600_611, cycles: 8_044_118_738, branches: 3_705_918_977, branchMisses: 12_425_379 },
  { name: 'Gregg 2017, -a', instructions: 1_118_336_816_068, cycles: 1_433_972_173_374, branches: 249_644_142_804, branchMisses: 7_791_449_769 },
];
for (const s of samples) {
  const ipc = s.instructions / s.cycles;
  const cpi = s.cycles / s.instructions;
  const missRate = (s.branchMisses / s.branches) * 100;          // 분기 가운데 틀린 비율
  const mpki = (s.branchMisses / s.instructions) * 1000;         // 명령어 1,000개당 틀린 분기
  const perBranch = s.instructions / s.branches;                 // 분기 하나당 명령어
  console.log(
    `${s.name.padEnd(18)} IPC ${ipc.toFixed(2)}  CPI ${cpi.toFixed(2)}  ` +
    `branch-miss ${missRate.toFixed(2)}%  MPKI ${mpki.toFixed(2)}  insn/branch ${perBranch.toFixed(1)}`
  );
}
```

(실험, Node 18.19.1, 2027-01-02 — 결정적 계산)

```text
wiki dd, cpu_core  IPC 1.19  CPI 0.84  branch-miss 0.30%  MPKI 0.64  insn/branch 4.7
wiki dd, cpu_atom  IPC 2.16  CPI 0.46  branch-miss 0.34%  MPKI 0.72  insn/branch 4.7
Gregg 2017, -a     IPC 0.78  CPI 1.28  branch-miss 3.12%  MPKI 6.97  insn/branch 4.5
```

- 도구가 찍은 값(1.2 · 2.2 · 0.78, 0.3% · 3.12%)과 맞는다.
- 세 출력 모두 분기는 명령어 네다섯 개에 하나다. Gregg의 출력은 분기 미스율이 약 10배 높고, 명령어 1,000개당 틀린 분기가 약 7개다.
- 같은 명령의 `cpu_core` 줄과 `cpu_atom` 줄은 IPC가 다르다(1.19와 2.16). 코어의 구조가 다르면 CPI가 달라질 수 있다. 다만 두 줄은 `dd`의 서로 다른 구간을 센 것이고, `cpu_atom` 쪽은 약 7%만 세고 늘린 값이다.

### 2. 병목을 가르는 차례

1. **증상**: CPU 시간이 늘었거나, CPU 사용률은 높은데 처리량이 낮다.
2. **원리**: 시간 = 명령어 수 × CPI × 사이클 시간. 어느 항이 컸는지를 차례로 지운다.
3. **명령으로 확인**:

```bash
perf stat -- ./app                                        # ① CPU에 묶여 있나 — task-clock 이 경과 시간에 가까운가
perf stat -r 5 -e instructions,cycles -- ./app-before     # ② 명령어 수인가 CPI인가 — 앞뒤 두 판을 같은 입력으로
perf stat -r 5 -e instructions,cycles -- ./app-after
perf stat -M TopdownL1 -- ./app                           # ③ CPI라면 무엇 때문인가 — 큰 갈래로 내려간다
perf stat -M tma_backend_bound_group -- ./app
perf stat -e branches,branch-misses,cache-references,cache-misses -- ./app
perf stat -d -d -- ./app
perf stat -a -- sleep 10                                  # 돌고 있는 시스템 전체를 10초 동안(-p <pid> 는 프로세스 하나)
```

| ②에서 본 것 | 뜻 | 다음 |
|---|---|---|
| 명령어 수가 늘고 IPC는 그대로 | 일을 더 한다 | 어느 함수가 더 도는지 프로파일로 찾는다([reliability/36](../../reliability/36-profiling/2-summary.md)) |
| 명령어 수는 그대로, IPC가 내려감 | 같은 일이 느려졌다 | ③으로 간다 |
| 둘 다 그대로인데 시간이 늘어남 | 사이클이 길어졌거나 CPU 위에 있지 않았다 | 클록 주파수, `task-clock`, 대기를 본다([os/31](../../os/31-os-observability-tools/2-summary.md)) |

| ③에서 큰 갈래 | 더 셀 것 | 의심할 것 |
|---|---|---|
| Backend · Memory Bound | `cache-misses`, `-d`의 L1 · LLC, dTLB | 작업 집합이 캐시를 넘음, 포인터 추적, false sharing, NUMA([11](../11-memory-hierarchy-and-locality/2-summary.md) · [12](../12-cache-organization/2-summary.md) · [20](../20-multicore-and-numa/2-summary.md)) |
| Backend · Core Bound | — | 긴 의존 사슬, 나눗셈 같은 느린 연산([19](../19-out-of-order-and-speculation/2-summary.md)) |
| Bad Speculation | `branch-misses` | 예측하기 어려운 분기([18](../18-pipelining-and-branch-prediction/2-summary.md)) |
| Frontend Bound | iTLB, 명령어 캐시 쪽 | 코드가 크고 흩어져 있음 |
| Retiring이 대부분 | `instructions` | 명령어 수를 줄인다 |

- `-M TopdownL1`과 `_group` 붙이기는 perf 위키의 Top-down 글이 쓰는 내려가는 법이다. 가장 큰 지표의 이름에 `_group`을 붙여 그 아래 지표를 잰다.
- `-r`은 명령을 되풀이해 평균과 표준편차를 낸다(perf-stat(1)). 한 번 잰 값으로 앞뒤를 견주지 않는다. 비교의 방법은 [reliability/19](../../reliability/19-performance-measurement/2-summary.md).
- 어디서 나는지는 세기로는 모른다. 갈래를 정한 뒤 그 이벤트로 표본을 떠 함수를 찾는다(reliability/36).
- 고친 뒤 같은 이벤트를 다시 센다. 시간만 다시 재면 다른 항이 우연히 줄어든 것과 가를 수 없다.

### 3. 카운터를 쓸 수 없는 환경

- **권한** — 리눅스는 `kernel.perf_event_paranoid`로 권한 없는 사용자의 범위를 정한다. `perf_event_open(2)`는 2(사용자 공간 측정만, 4.6부터 기본) · 1 · 0 · -1을 적는다. 이 PC는 4였고 `perf stat`이 `No supported events found`로 거부됐다(실험, 2027-01-02). 값의 뜻과 배포판의 차이는 [os/31](../../os/31-os-observability-tools/2-summary.md)에 있다.
- **가상 머신** — Gregg(2017)는 가상 환경에서는 하이퍼바이저가 손님에게 카운터를 내주느냐에 따라 쓰지 못할 수 있다고 적는다.
- **컨테이너** — 기본 seccomp가 `perf_event_open`을 막는 경우는 [reliability/36](../../reliability/36-profiling/2-summary.md)이 다룬다.
- 쓸 수 없으면 실험 2 · 3처럼 한다. 명령어 수를 고정하고 데이터만 바꿔 시간을 견준다. 항 하나를 붙잡아 두면 나머지 항의 변화가 시간에 드러난다. 다만 원인의 종류는 해석으로 남는다.

## 장애 시나리오와 대처

### 1. CPU 사용률은 100%인데 처리량이 나오지 않는다

- **현상**: 코어를 늘리거나 서버를 늘려도 처리량이 기대만큼 오르지 않는다. 사용률은 내내 높다.
- **보이는 형태**: `top`의 %CPU는 꽉 차 있다. `perf stat`의 IPC가 낮다(Gregg의 예에서 0.78).
- **원인**: 사용률은 쉬지 않은 시간의 비율이다. 메모리를 기다리는 시간도 쓴 시간으로 잡힌다(Gregg 2017). 명령어는 적게 끝내고 있다.
- **대처**: IPC를 사용률과 함께 본다. 낮으면 Top-down으로 갈래를 보고, 메모리 쪽이면 데이터 배치와 지역성을 고친다. Gregg는 코어와 하드웨어 스레드를 늘려 온 것이 메모리 쪽에 부담을 더 실어 왔다고 적는다. 코어를 더 넣기 전에 IPC부터 본다.

### 2. 배포 뒤 CPU 시간이 늘었는데 어디를 볼지 모른다

- **현상**: 같은 요청의 CPU 시간이 앞 판보다 늘었다.
- **보이는 형태**: 요청당 CPU 시간이나 `task-clock`이 오른다. 프로파일을 떠도 눈에 띄는 새 함수가 없을 수 있다.
- **원인**: 두 가지가 섞여 보인다. 명령어 수가 늘었거나(새 검사, 더 긴 경로), 같은 명령어의 CPI가 올랐다(객체가 커져 캐시에서 밀려남, 분기가 예측하기 어려워짐).
- **대처**: 같은 입력으로 앞뒤 판의 `instructions`와 `cycles`를 센다. 명령어 수가 늘었으면 코드 경로를, IPC가 내려갔으면 데이터와 분기를 본다(적용 2절의 표).

### 3. perf가 거부되거나 수 대신 not supported가 찍힌다

- **현상**: 운영 서버나 컨테이너에서 `perf stat`이 수를 내지 않는다.
- **보이는 형태**: `No supported events found`와 `perf_event_paranoid` 안내(이 PC), 수 자리에 `<not supported>`가 찍힌 줄, 또는 `Operation not permitted`(reliability/36의 컨테이너 실험).
- **원인**: 권한 설정, 컨테이너의 seccomp, 하이퍼바이저가 카운터를 내주지 않음(적용 3절).
- **대처**: 어느 쪽인지 먼저 가른다. 호스트에서는 되는데 컨테이너에서만 안 되면 seccomp와 권한이다. 호스트에서도 안 되면 `perf_event_paranoid`와 가상화 여부를 본다. 설정을 낮추는 것은 보안 쪽 결정이다. 못 쓰면 같은 기종의 시험 장비에서 재현해 센다.

### 4. 이벤트를 많이 걸었더니 값이 실행마다 다르다

- **현상**: 이벤트를 열 개 넘게 걸어 센 값이 돌릴 때마다 크게 다르다. 짧게 끝나는 프로그램에서 특히 그렇다.
- **보이는 형태**: 줄 끝의 퍼센트가 100%보다 한참 낮다. `<not counted>`가 섞인다.
- **원인**: 카운터보다 이벤트가 많아 다중화됐다. 값은 센 구간에서 늘려 적은 어림이다(동작·원리 5절).
- **대처**: 한 번에 거는 이벤트를 카운터 수 안으로 줄이고 여러 번에 나눠 센다. 비율을 낼 두 이벤트는 같은 실행에서 센다. 짧은 프로그램은 `-r`로 되풀이한다.

### 5. cache-misses는 낮은데 느리다

- **현상**: 메모리 접근이 많은 코드가 느린데 `cache-misses`의 비율은 낮게 나온다.
- **보이는 형태**: `cache-misses`는 작다. IPC는 낮고 Top-down에서는 backend bound가 크다.
- **원인**: `cache-misses`는 보통 LLC 미스만 센다. L1 · L2에서 놓치고 L3에서 찾은 접근, TLB 미스는 여기에 없다. `perf`의 지표 설명(`tma_l1_bound`)은 L1에서 찾았어도 느린 경우로 TLB 미스와, 앞선 저장에 막힌 읽기를 든다.
- **대처**: `-d -d`로 L1과 dTLB 이벤트를 함께 센다. Top-down의 memory bound 아래 지표로 내려간다. TLB 쪽이면 [os/10](../../os/10-paging-and-tlb/2-summary.md).

## 핵심 문장

- CPU 시간 = 명령어 수 × CPI × 사이클 시간이다. "느려졌다"는 어느 항이 커졌는지로 바꿔 물어야 고칠 곳이 정해진다.
- CPI는 기본 값에 사건마다의 `빈도 × 벌점`을 더한 값으로 어림한다. 캐시 미스와 분기 예측 실패는 명령어 수를 바꾸지 않고 CPI를 올린다(실험에서 같은 명령어 수에 시간이 약 12–24배).
- 하드웨어 카운터는 실행을 멈추지 않고 센다. 같은 수를 소프트웨어로 세면 명령어 하나에 약 8.7 µs가 들었다.
- `instructions`는 은퇴한 것만, `cache-misses`는 보통 LLC만 센다. 이벤트가 카운터보다 많으면 값은 어림이고 줄 끝의 퍼센트가 그것을 알린다.
- 가르는 차례는 CPU에 묶였나 → 명령어 수인가 CPI인가 → Top-down의 어느 갈래인가 → 어느 함수인가다.

## 관련 주제·근거

- 선행
  - architecture [12-cache-organization](../12-cache-organization/2-summary.md) — 캐시 미스가 생기는 구조
  - architecture [18-pipelining-and-branch-prediction](../18-pipelining-and-branch-prediction/2-summary.md) — 분기 예측과 실패의 값
- 연결
  - architecture [11-memory-hierarchy-and-locality](../11-memory-hierarchy-and-locality/2-summary.md) — 작업 집합과 접근 순서 · [13-latency-numbers](../13-latency-numbers/2-summary.md) — AMAT · [19-out-of-order-and-speculation](../19-out-of-order-and-speculation/2-summary.md) — 은퇴와 μop · [20-multicore-and-numa](../20-multicore-and-numa/2-summary.md) — P 코어와 E 코어 · [08-sequential-logic-clock](../08-sequential-logic-clock/2-summary.md) · [15-io-devices-interrupts-dma](../15-io-devices-interrupts-dma/2-summary.md)
  - os [31-os-observability-tools](../../os/31-os-observability-tools/2-summary.md) — `perf`와 `perf_event_paranoid` · [10-paging-and-tlb](../../os/10-paging-and-tlb/2-summary.md) — TLB 미스 · [08-cpu-scheduling](../../os/08-cpu-scheduling/2-summary.md)
- 후속
  - reliability [36-profiling](../../reliability/36-profiling/2-summary.md) — 표본 추출로 함수를 찾는다 · [19-performance-measurement](../../reliability/19-performance-measurement/2-summary.md) — 측정과 비교의 방법 · [20-performance-method-and-amdahl](../../reliability/20-performance-method-and-amdahl/2-summary.md)
- 문서·소스(2027-01-02에 열어 확인)
  - perf_event_open(2) — `PERF_COUNT_HW_*` 이벤트의 뜻(`CPU_CYCLES` · `INSTRUCTIONS` · `CACHE_REFERENCES` · `CACHE_MISSES` · `BRANCH_INSTRUCTIONS` · `BRANCH_MISSES` · `REF_CPU_CYCLES`), `perf_event_paranoid`의 값 <https://man7.org/linux/man-pages/man2/perf_event_open.2.html>
  - perf-stat(1) — `-e` · `-d` · `-r` · `-p` · `-M` · `--topdown`의 설명(네 갈래의 뜻, CPU에 묶인 일에만 맞다는 조건), `-I`, 하이브리드 절(괄호의 퍼센트 = 돈 시간 ÷ 켜 둔 시간, `triad_loop`의 예) <https://man7.org/linux/man-pages/man1/perf-stat.1.html>
  - perf 위키 튜토리얼 — 세기와 표본 추출, `perf stat`의 출력 예(`dd`), 사용자 · 커널 수정자, 다중화와 `final_count = raw_count * time_enabled/time_running`, `<not counted>`의 예, `cycles`가 쉬는 동안 세지 않는다는 것 <https://perfwiki.github.io/main/tutorial/>
  - perf 위키 "Top-down analysis" — 1단계 네 갈래, `perf stat -M TopdownL1`, `_group`으로 내려가기 <https://perfwiki.github.io/main/top-down-analysis/>
  - Linux 커널 소스(master) — `tools/perf/Documentation/topdown.txt`(1 · 2단계의 갈래, 슬롯, Ice Lake의 고정 카운터) <https://github.com/torvalds/linux/blob/master/tools/perf/Documentation/topdown.txt> · `tools/perf/Documentation/intel-hybrid.txt`(PMU 둘) <https://github.com/torvalds/linux/blob/master/tools/perf/Documentation/intel-hybrid.txt> · `arch/x86/include/asm/perf_event.h`(`cpuid10_eax` · `cpuid10_ebx` · `cpuid10_edx`) <https://github.com/torvalds/linux/blob/master/arch/x86/include/asm/perf_event.h> · `arch/x86/events/intel/core.c`(`intel_perfmon_event_map`, 하이브리드 P 코어의 카운터 수) <https://github.com/torvalds/linux/blob/master/arch/x86/events/intel/core.c> · `tools/perf/pmu-events/arch/x86/alderlake/adl-metrics.json`(`tma_retiring` · `tma_bad_speculation` · `tma_frontend_bound` · `tma_backend_bound` · `tma_memory_bound` · `tma_core_bound` · `tma_l1_bound`의 설명) <https://github.com/torvalds/linux/blob/master/tools/perf/pmu-events/arch/x86/alderlake/adl-metrics.json> · `Documentation/ABI/testing/sysfs-bus-event_source-devices-events` <https://github.com/torvalds/linux/blob/master/Documentation/ABI/testing/sysfs-bus-event_source-devices-events>
  - Gregg, "CPU Utilization is Wrong", 2017-05-09 — 사용률의 뜻, `perf stat -a`의 출력 예, IPC 0.78과 4-wide, IPC 1.0의 어림과 그 유래, 가상 환경 <https://www.brendangregg.com/blog/2017-05-09/cpu-utilization-is-wrong.html>
  - Patterson · Hennessy, 『Computer Organization and Design』 1장 — CPU 시간의 식 [?] — 책을 열어 확인하지 못했다. 식 자체는 단위의 항등식이다
- 실험 목록(i7-13700HX · Linux 7.0.0-44 · gcc 13.3 · Node 18.19.1, 2027-01-02, load average 3.3–3.8)
  - 1. `pmuinfo.c` — CPUID 0AH 잎을 CPU 0과 CPU 16에서 읽음. `/sys/bus/event_source/devices/cpu_core` · `cpu_atom`의 `cpus` · `type` · `events/*` · `format/*` 읽기. 부팅 로그(`journalctl -k`)에서 PMU마다의 카운터 수와 NMI 감시 줄을 읽음
  - 2. `icount.c` — `ptrace` 한 걸음 실행으로 `gather`(두 데이터)와 `cond`(두 데이터)의 명령어 수를 셈, n = 1,000,000
  - 3. `work.c` — 여섯 가지 일을 n = 16,777,216으로 세 번씩, 3회. `taskset -c 4`
  - 4. `perfstat_calc.js` — 인용한 출력의 수로 비율 계산, 결정적 계산
  - `perf stat -e instructions,cycles true` — 거부되는 것을 확인(`perf_event_paranoid` 4)
  - 돌리지 않은 것: `perf stat`으로 센 값 전부(IPC · 미스 수 · Top-down). 문서의 출력 예로 대신했다. 실험 3의 코어 사이클과 미스 수도 세지 못했다
