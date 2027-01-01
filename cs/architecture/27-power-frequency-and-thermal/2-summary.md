# architecture/27-power-frequency-and-thermal — 전력 · 주파수 · 열: 클록은 고정이 아니고, 전력과 열의 예산 안에서 그때그때 정해진다 — 정리 (힌트)

## 해결하는 문제

[26편](../26-performance-counters-and-cpi/2-summary.md)은 CPU 시간을 명령어 수 × CPI × 사이클 시간으로 쪼개고 앞의 두 항을 다뤘다. 셋째 항인 사이클 시간은 "클록 주파수가 정한다"는 한 줄로 넘겼다. [08편](../08-sequential-logic-clock/2-summary.md)은 이 PC의 클록이 800 MHz와 5 GHz 사이를 오간다는 것을 관찰만 했다. 이 편은 그 사이를 메운다. 주파수를 누가, 무엇을 보고, 어떤 한계 안에서 정하는지다. 앞으로는 코어 수([20편](../20-multicore-and-numa/2-summary.md))에서 이어지고, 뒤로는 측정의 잡음을 다루는 [reliability/19](../../reliability/19-performance-measurement/2-summary.md) · [reliability/38](../../reliability/38-microbenchmarking/2-summary.md)로 넘어간다. 읽는 자리는 20편 뒤다.

```text
  같은 코드 · 같은 입력 · 같은 코어를 세 번 쟀다
    쉬다가 바로 잰 첫 구간        되풀이당 시간이 많게는 서너 배
    계속 돌리며 잰 구간           기준
    다른 코어 일곱이 함께 돌 때    약 1.3배
  레지스터만 쓰는 일이라 명령어 수도 CPI도 그대로라고 본다
  (카운터로 세지는 않았다). 달라진 것은 사이클 시간이다
```

- 클록 주파수는 제품 상자에 적힌 값 하나가 아니다. 프로세서와 운영체제가 부하 · 전력 · 온도를 보고 실행 중에 계속 바꾼다.
- 주파수가 바뀌면 같은 일의 시간이 바뀐다. 코드를 고쳐서 빨라진 것인지 그때 클록이 높았던 것인지를 가르지 못하면 벤치마크의 결론이 틀린다.
- 쉬는 코어는 클록을 낮추는 데서 그치지 않고 일부 회로를 끈다. 다시 깨어나는 데 시간이 든다.

쉬운 예: 자동차.
- 속도를 올리면 빨리 도착하지만 연료는 속도보다 가파르게 든다. 그래서 한가한 길에서는 천천히 간다.
- 신호에 서면 시동을 끄는 차가 있다. 연료는 아끼지만 출발이 조금 늦다.
- 잠깐은 엔진을 한계까지 돌릴 수 있다. 계속 그러면 과열돼 스스로 출력을 줄인다.

똑같은 구조다.\
속도 조절이 전압 · 주파수 조절(DVFS), 시동 끄기가 유휴 상태(C-state), 잠깐의 한계 운전이 터보, 출력 줄이기가 열 스로틀링이다.

실무 예:
- 벤치마크를 같은 조건으로 돌렸는데 첫 회만 느리거나, 어제와 오늘의 값이 10% 넘게 다르다.
- 부하 시험에서는 빠르던 서비스가 한가한 새벽에 요청 하나하나는 더 느리다.
- 늘 켜 두는 서버의 전기 요금을 줄이려고 주파수 상한을 낮췄는데 기대만큼 줄지 않는다.

## 동작·원리

이 절의 실험은 모두 한 PC에서 돌렸다. 노트북이고 CPU는 i7-13700HX(P 코어 8개 · E 코어 8개, 하드웨어 스레드 24개), Linux 7.0.0-44, gcc 13.3, 2027-01-02, 전원 어댑터 연결. 다른 작업이 함께 돌고 있었다(load average 3–7. 실험 2의 둘째 · 셋째 회는 실험 5에 이어 돌려 시작할 때 24 · 11이었다). 권한 없이 읽을 수 있는 sysfs만 썼다.

### 1. 전력은 어디로 나가나 — 동적 전력과 정적 전력

```text
  P  =  C · f · V²   +   P_static
        ───────────      ────────
        동적 전력          정적 전력
        게이트가 바뀔      전원이 들어와 있는
        때마다 나간다      동안 새어 나간다
```

- Le Sueur · Heiser(2010)의 식 (1)이다. C는 트랜지스터 게이트의 정전 용량, f는 동작 주파수, V는 공급 전압이다.
  - *동적 전력*: 회로가 값을 바꾸며 쓰는 전력. 주파수에 비례하고 전압의 제곱에 비례한다.
  - *정적 전력*: 값을 바꾸지 않아도 새는 전력(누설). 클록을 멈춰도 전원이 들어와 있으면 나간다.
- 주파수와 전압은 따로 고르지 못한다. 같은 논문은 안정적으로 돌기 위한 전압이 클록 주파수로 정해지고, 주파수를 낮추면 전압도 낮출 수 있다고 적는다. 주파수가 높을수록 게이트가 더 빨리 바뀌어야 하고 그러려면 전압이 더 필요하다([08편](../08-sequential-logic-clock/2-summary.md)의 타이밍 제약).
- 그래서 주파수를 낮추면 전력은 주파수보다 가파르게 줄어든다. f가 줄고, 함께 낮춘 V가 제곱으로 한 번 더 줄인다. 이것이 DVFS가 노리는 것이다.
  - *DVFS(Dynamic Voltage and Frequency Scaling)*: 실행 중에 클록 주파수를 낮추고 그만큼 공급 전압도 낮추는 전력 관리 기법(Le Sueur · Heiser 2010 초록).
- 나간 전력은 열이 된다. 칩이 식힐 수 있는 것보다 많이 쓰면 온도가 오른다. 전력의 상한과 온도의 상한이 같은 문제의 두 얼굴인 까닭이다(6절).
- 리눅스 커널 문서 "CPU Idle Cooling"도 같은 식을 쓴다. `Power = Capacitance x Voltage^2 x Frequency x Utilisation`이고, 클록을 막아 동적 전력을 최소로 줄인 뒤에도 정적 누설 때문에 온도가 계속 오를 수 있다고 적는다. 그때 남는 길은 그 부품의 전원을 내리는 것이다.

### 2. 동작점을 고른다 — P-state와 거버너

```text
  스케줄러의 부하 정보 ─▶ ┌───────────┐  원하는 동작점  ┌────────────┐     ┌──────────┐
                          │ 거버너     │ ─────────────▶ │ 스케일링    │ ──▶ │ 프로세서  │
  사용자의 설정(sysfs) ─▶ │ (알고리즘) │                │ 드라이버    │     │ (f, V)    │
                          └───────────┘                └────────────┘     └──────────┘
                                 CPUFreq 코어가 틀과 sysfs 인터페이스를 맡는다
```

- 커널 문서 "CPU Performance Scaling": 프로세서는 여러 가지 주파수 · 전압 구성으로 돌 수 있고 이것을 동작 성능점 또는 P-state라 부른다. 주파수와 전압이 높을수록 단위 시간에 은퇴하는 명령어가 많고 전력도 많이 든다.
  - *P-state*: 프로세서가 일하는 동안의 주파수 · 전압 구성 하나. ACPI의 용어다.
- 같은 문서는 리눅스의 `CPUFreq`를 세 층으로 나눈다.
  - *거버너(scaling governor)*: 필요한 CPU 용량을 어림하는 알고리즘.
  - *스케일링 드라이버*: 하드웨어와 말하는 층. 쓸 수 있는 P-state를 알려 주고 거버너의 요청대로 바꾼다.
  - 코어: 공통 틀과 사용자 공간 인터페이스(`/sys/devices/system/cpu/cpu<N>/cpufreq/`).
- 일반 거버너의 뜻(같은 문서).

| 거버너 | 하는 일 |
|---|---|
| `performance` | 정책 상한(`scaling_max_freq`) 안에서 가장 높은 주파수를 요청한다 |
| `powersave` | 정책 하한(`scaling_min_freq`) 안에서 가장 낮은 주파수를 요청한다 |
| `schedutil` | 스케줄러의 사용률로 정한다. `f = 1.25 × f_0 × util / max` |

- Intel 프로세서에서는 이 그림이 한 번 더 바뀐다. 커널 문서 "intel_pstate"에 따르면 이 드라이버는 Sandy Bridge 이후 세대용이고, 능동(active) 모드에서는 거버너 층을 건너뛰고 자기 알고리즘을 쓴다.
  - 그 알고리즘의 이름이 `powersave`와 `performance`다. 일반 거버너와 이름만 같다. 문서는 `intel_pstate`의 `powersave`가 일반 `powersave`의 짝이 아니고 대략 `schedutil` · `ondemand`에 해당한다고 적는다.
    - 흔한 오해: "`scaling_governor`가 `powersave`면 늘 최저 주파수로 돈다." — `scaling_driver`가 `intel_pstate`이면 그렇지 않다. 부하에 따라 올린다(실험 4).
  - *HWP(Hardware-Managed P-states)*: 프로세서가 P-state를 스스로 고르는 기능. 켜져 있으면 드라이버는 고르지 않고 힌트만 준다.
  - *EPP(Energy-Performance Preference)*: 그 힌트. 성능과 에너지 가운데 어느 쪽에 무게를 둘지 알려 준다. `performance` 알고리즘은 EPP에 0을 써서 성능에만 무게를 두게 한다.
- 그래서 HWP가 켜진 Intel 프로세서에서 주파수를 정하는 것은 운영체제가 아니라 프로세서 자신이다. 운영체제가 보는 값은 이미 지나간 구간의 평균이다. 능동 모드의 `scaling_cur_freq`는 스케줄러가 드라이버의 콜백을 마지막으로 부른 두 시점 사이의 평균 P-state의 주파수다(같은 문서).

#### 실험 1: 이 PC의 설정 읽기 (sysfs)

`/sys/devices/system/cpu/cpu<N>/cpufreq/`의 파일을 CPU 0(P 코어)과 CPU 16(E 코어)에서 읽었다.

(실험, i7-13700HX · Linux 7.0.0-44, 2027-01-02 — CPU 0의 출력 가운데 일곱 줄. 값의 단위는 kHz)

```text
scaling_driver                                intel_pstate
scaling_governor                              powersave
scaling_available_governors                   performance powersave
cpuinfo_min_freq                              800000
cpuinfo_max_freq                              4800000
base_frequency                                2100000
energy_performance_preference                 balance_performance
```

- 관찰 1: 드라이버가 `intel_pstate`이고 고를 수 있는 것은 `performance`와 `powersave` 둘뿐이다. `/sys/devices/system/cpu/intel_pstate/status`는 `active`였다. 위 문서가 말한 능동 모드다. `base_frequency` 파일은 HWP가 켜져 있을 때만 있으므로(같은 문서) HWP도 켜져 있다. EPP는 `balance_performance`이고 고를 수 있는 값은 `default` · `performance` · `balance_performance` · `balance_power` · `power`였다.
- 관찰 2: 범위는 0.8–4.8 GHz로 여섯 배다. `base_frequency`는 2.1 GHz다. 문서는 이 값보다 높은 주파수가 터보 범위라고 적는다(3절). CPU 16은 0.8–3.7 GHz, `base_frequency` 1.5 GHz였다. P 코어 여덟 가운데 둘(CPU 8 · 9와 12 · 13)은 `cpuinfo_max_freq`가 5.0 GHz다.

### 3. 잠깐 더 빠르게 — 터보

```text
  주파수
   4.8 ┤ ▓            터보 범위 — 전력과 온도에 여유가 있을 때만, 오래 버틴다는 보장 없음
       │ ▓ ▓ ▓ ▓
   2.1 ┤─▓─▓─▓─▓─▓─▓─▓─▓──  터보 문턱(base) — 이 아래는 대체로 버틸 수 있다
   0.8 ┤ ▓ ▓ ▓ ▓ ▓ ▓ ▓ ▓
       └──────────────────▶ 함께 도는 코어 수
         1 2 3 4 5 6 7 8        (막대의 높이는 모양만 그린 것)
```

- 커널 문서 "intel_pstate"의 "Turbo P-states Support" 절이 적는 성질은 셋이다.
  - P-state의 범위는 터보 문턱을 경계로 둘로 나뉜다. 위쪽이 터보 P-state다. 전력이 충분하고 패키지의 열 한도를 넘지 않을 때 프로세서가 하나 이상의 코어의 P-state를 기회가 되는 대로 올린다.
  - 터보 P-state는 **버틸 수 있는 상태가 아니다**. 어느 CPU도 그 상태에 무한정 머문다는 보장이 없다. 패키지 안의 전력 분배가 바뀌거나 너무 오래 쓰면 열 한도를 넘을 수 있기 때문이다. 문턱 아래의 P-state는 대체로 버틸 수 있다.
  - 쓸 수 있는 최고 터보 P-state는 **함께 도는 코어 수**에 달려 있다. 세 코어가 함께 쓸 수 있는 최고는 보통 두 코어의 것보다 낮고, 그것은 한 코어의 것보다 낮다.
- x86에서 터보를 쓸지는 하드웨어가 정한다(커널 문서 "CPU Performance Scaling"의 "Frequency Boost Support"). 소프트웨어는 허락만 한다. `intel_pstate`에서는 `/sys/devices/system/cpu/intel_pstate/no_turbo`에 1을 쓰면 터보 P-state를 쓰지 못한다.
- 같은 절은 터보를 끄는 스위치를 두는 까닭 넷 가운데 하나로 벤치마크를 든다. 터보는 패키지 전체의 부하에 달려 있어 단일 스레드 성능이 그 때문에 달라질 수 있고, 재현되지 않는 결과로 이어질 수 있다.

#### 실험 2: 함께 도는 코어 수와 스레드 하나의 속도 (`cores.c`)

레지스터만 쓰는 되풀이(xorshift 세 줄, 200,000번이 한 단위)를 스레드마다 돌렸다. 메모리에 접근하지 않으므로 스레드 하나의 속도는 그 코어의 클록을 따른다. 스레드를 서로 다른 P 코어에 하나씩 고정하고 10초 동안 끝낸 단위를 셌다.

(실험, 같은 환경 · gcc 13.3 `-O2`, 2027-01-02 — 3회 가운데 첫 회, 출력에서 합계 줄만. 회 사이에 15–25초 쉼)

```text
threads  1  first cpu4    2719 units/s (1.839 ns/iter)  last cpu4    2719 units/s  total     2719 units/s
threads  2  first cpu4    2586 units/s (1.933 ns/iter)  last cpu8    2588 units/s  total     5175 units/s
threads  4  first cpu4    2376 units/s (2.105 ns/iter)  last cpu12    2373 units/s  total     9491 units/s
threads  8  first cpu0    2059 units/s (2.429 ns/iter)  last cpu14    2055 units/s  total    16481 units/s
threads 16  first cpu4    1888 units/s (2.648 ns/iter)  last cpu23    1586 units/s  total    27751 units/s
threads 24  first cpu4    1912 units/s (2.615 ns/iter)  last cpu23    1541 units/s  total    41982 units/s
```

| 함께 돈 스레드 | P 코어 스레드 하나의 되풀이당 시간(3회 범위) | 하나일 때의 몇 배 |
|---|---|---|
| 1 | 1.833–1.839 ns | 1 |
| 2 | 1.927–1.937 ns | 약 1.05 |
| 4 | 2.105–2.117 ns | 약 1.15 |
| 8 (P 코어마다 하나) | 2.425–2.429 ns | 약 1.32 |
| 16 (P 8 + E 8) | 2.629–2.648 ns | 약 1.44 |

- 관찰 1: 코드와 코어가 같은데 이웃 코어가 일하기 시작하면 내 스레드가 느려진다. 캐시도 메모리도 나눠 쓰지 않는 일이다. 달라진 것은 사이클 시간이다(명령어 수와 CPI는 카운터를 읽을 권한이 없어 세지 않았다. 일의 모양에서 끌어낸 해석이다).
- 관찰 2: 여덟 스레드의 합계는 하나일 때의 약 6.1배다(16,481–16,525 대 2,719–2,727). 코어를 여덟 배 써도 여덟 배가 되지 않는다. [reliability/20](../../reliability/20-performance-method-and-amdahl/2-summary.md)의 Amdahl 식이 보지 않는 손실이다. 직렬 구간이 없어도 생긴다.
- 관찰 3: 끝에 읽은 `scaling_cur_freq`는 스레드 하나일 때 3,063 MHz, 여덟일 때 2,072–2,208 MHz였다(첫 회). `cpuinfo_max_freq`의 4.8 GHz에는 하나일 때도 가지 않았다. 까닭은 가르지 못했다. 다른 작업이 이미 코어 몇 개를 쓰고 있었고, 전력 상한(6절)을 읽을 권한이 없었다.
- 24 스레드 줄은 SMT 형제까지 채운 것이다. 이 일은 형제와 나눠 쓸 자원이 적어 스레드당 속도가 대체로 16일 때와 비슷했다. 다만 셋째 회에서는 CPU 4의 되풀이당 시간이 3.238 ns로 튀었다. 캐시나 실행 포트를 다투는 일이면 다르다([20편](../20-multicore-and-numa/2-summary.md) 2절).

### 4. 할 일이 없을 때 — 유휴 상태(C-state)

```text
  얕다 ◀────────────────────────────────────────────▶ 깊다
  POLL          C1_ACPI        C2_ACPI         C3_ACPI          (이 PC의 이름)
  깨어나는 데     1 µs          127 µs          1,048 µs         exit latency
  본전을 뽑으려면  1 µs          381 µs          3,144 µs         target residency
  전력           많이 ──────────────────────────▶ 적게
```

- 커널 문서 "CPU Idle Time Management": 유휴 상태는 프로그램의 실행이 멈추고 명령어를 가져오지도 실행하지도 않는 상태다. 하드웨어의 일부를 쓰지 않으므로 전력을 줄일 수 있다.
  - *C-state*: 유휴 상태의 ACPI 용어(커널 문서 "intel_idle"). 상태의 깊이는 대략 그 상태에서 쓰는 전력에 대응한다.
- 리눅스는 할 일이 없는 CPU에서 유휴 루프를 돌린다. 루프는 돌 때마다 유휴 거버너에게 상태를 고르게 하고 드라이버로 하드웨어에 요청한다. Intel에서는 `intel_idle` 드라이버가 `MWAIT` 명령어의 힌트 값으로 요청한다.
- 상태마다 거버너가 보는 값은 둘이다(같은 문서).
  - *목표 체류 시간(target residency)*: 들어가는 시간을 포함해, 그 상태에 이만큼은 머물러야 더 얕은 상태보다 에너지를 아낀다는 최소 시간.
  - *빠져나오는 지연(exit latency)*: 깨우는 신호가 온 뒤 첫 명령어를 실행하기까지의 최대 시간.
- 깊은 상태일수록 두 값이 크다. 오래 쉴 것이 확실해야 깊이 들어갈 만하다. 그런데 얼마나 쉴지는 미리 알 수 없다. 거버너는 다음 타이머까지의 시간은 정확히 안다. 그 전에 다른 인터럽트가 깨울지는 모른다. 그래서 지난 유휴 길이를 보고 어림한다. 어림하는 법이 거버너마다 다르다(`menu` · TEO · `ladder` · `haltpoll`).
- 유휴는 계층을 이룬다. SMT의 하드웨어 스레드 하나가 유휴를 요청하면 그 스레드만 멈춘다. 같은 코어의 다른 스레드도 모두 요청해야 코어가 유휴에 들 수 있고, 코어들이 모두 유휴여야 그 위의 단위(패키지)가 유휴에 들 수 있다.
- 지연을 견딜 수 없는 일은 상한을 걸 수 있다. 프로세스가 `/dev/cpu_dma_latency`를 열고 32비트 정수(µs)를 쓰면 PM QoS의 전역 CPU 지연 상한에 요청 하나가 더해지고, 요청들 가운데 가장 작은 값이 실제 상한이 된다. 파일을 닫으면 요청이 사라진다(같은 문서).

#### 실험 3: 유휴 상태에 머문 시간 (`idle.sh`)

CPU 14의 `cpuidle/state*/time`과 `usage`를 5초 간격으로 두 번 읽어 차이를 냈다. 한 번은 그냥 두고, 한 번은 그 CPU에 실험 2의 되풀이를 고정해 돌렸다.

(실험, 같은 환경, 2027-01-02 — 3회 가운데 첫 회. load average 약 7)

```text
idle   POLL     time +     829 us (  0.0% of 5 s)  entered +   164 times
idle   C1_ACPI  time +  625969 us ( 12.5% of 5 s)  entered +  4241 times
idle   C2_ACPI  time + 1918338 us ( 38.4% of 5 s)  entered +  3410 times
idle   C3_ACPI  time + 1499007 us ( 30.0% of 5 s)  entered +  1323 times
busy   POLL     time +       0 us (  0.0% of 5 s)  entered +     0 times
busy   C1_ACPI  time +    3963 us (  0.1% of 5 s)  entered +    22 times
busy   C2_ACPI  time +   15041 us (  0.3% of 5 s)  entered +    20 times
busy   C3_ACPI  time +    2336 us (  0.0% of 5 s)  entered +     2 times
```

- 관찰 1: 일하는 CPU는 유휴 상태에 거의 들지 않는다(합쳐 약 0.4%). 그냥 둔 CPU는 5초의 81–84%를 유휴 상태에서 보냈다(3회 범위).
- 관찰 2: 그냥 둔 CPU도 5초에 약 7,800–9,100번 유휴에 들어갔다 나왔다. 초당 약 1,600–1,800번이다. 가장 깊은 `C3_ACPI`에 한 번 들어가 머문 시간은 평균 약 1.1–1.3 ms다(직접 계산). 목표 체류 시간 3,144 µs에 못 미친다.
- 관찰 3: 부팅 뒤 쌓인 값에서도 같다. `C3_ACPI`의 `usage`는 260,525,450번, `above`는 232,619,402번이었다. `above`는 그 상태를 요청했지만 실제 유휴 길이가 목표 체류 시간에 못 미친 횟수다(커널 문서). 약 89%다. 다른 작업이 자주 깨우는 PC에서 거버너의 어림이 자주 빗나갔다는 뜻이다.
- 한계: `time`은 커널이 요청하고 깨어나기까지를 잰 값이다. 하드웨어가 요청보다 얕은 상태에 들었는지는 커널이 알지 못한다(같은 문서). 하드웨어의 체류 카운터는 권한이 필요해 읽지 않았다.

### 5. 띄엄띄엄 오는 일은 느리게 돈다

2절과 4절을 합치면 이런 일이 생긴다. 일이 끊겼다 오면 코어는 낮은 동작점이나 유휴 상태에 있다. 다시 올라오기 전에 일의 앞부분이 느린 클록으로 돈다.

#### 실험 4: 쉬다가 시작한 일의 첫 구간 (`ramp.c` · `burst.c`)

`ramp.c`는 CPU 4에서 2초 쉰 뒤 같은 단위(200,000번 되풀이)를 잇달아 1,000개 돌리고 단위마다의 시간을 쟀다. 열 번 실행했다.

(실험, 같은 환경 · gcc 13.3 `-O2`, 2027-01-02 — 열 번의 실행. 값은 되풀이당 ns, 끝의 두 수는 쉬고 난 직후와 다 돈 뒤의 `scaling_cur_freq`)

```text
run  1  ns/iter: unit1 2.183  unit10 1.847  unit100 2.125  unit1000 1.994   freq before/after 1750899 / 3399570 kHz
run  2  ns/iter: unit1 2.361  unit10 1.652  unit100 1.749  unit1000 1.596   freq before/after 796610 / 3562935 kHz
run  3  ns/iter: unit1 6.768  unit10 4.711  unit100 1.899  unit1000 1.940   freq before/after 931360 / 3182015 kHz
run  4  ns/iter: unit1 5.526  unit10 5.305  unit100 1.582  unit1000 1.655   freq before/after 792067 / 3709483 kHz
run  5  ns/iter: unit1 4.573  unit10 4.056  unit100 1.778  unit1000 1.975   freq before/after 939538 / 3093538 kHz
run  6  ns/iter: unit1 1.815  unit10 1.911  unit100 1.792  unit1000 1.600   freq before/after 1680344 / 3732581 kHz
run  7  ns/iter: unit1 5.406  unit10 3.599  unit100 1.599  unit1000 1.756   freq before/after 1085576 / 3214407 kHz
run  8  ns/iter: unit1 5.093  unit10 5.851  unit100 2.096  unit1000 1.627   freq before/after 849511 / 3743947 kHz
run  9  ns/iter: unit1 1.648  unit10 1.661  unit100 2.060  unit1000 1.937   freq before/after 3012432 / 3302495 kHz
run 10  ns/iter: unit1 6.627  unit10 4.795  unit100 1.621  unit1000 1.686   freq before/after 821958 / 3581061 kHz
```

- 관찰 1: 열 번 가운데 여섯 번은 첫 단위가 4.6–6.8 ns로, 다 올라온 뒤(1.6–2.0 ns)의 2.3–3.9배, 대개 서너 배였다. 그 여섯 번은 100번째 단위에서 1.6–2.1 ns가 돼 있었다. 단위마다 찍은 따로의 실행 셋 가운데 느리게 시작한 둘에서는 시작 뒤 9 ms 지점의 단위가 4.9–5.2 ns, 16 ms 지점의 단위가 2.2–2.3 ns였다.
- 관찰 2: 나머지 네 번은 처음부터 빨랐다. 어느 쪽이 될지는 실행 전에 그 코어가 무엇을 하고 있었느냐에 달려 있다(해석). 몇 번이 느리게 시작할지도 일정하지 않다. 같은 날 다시 돌린 열 번에서는 세 번만 그랬다. 짧은 벤치마크를 한 번 재면 이 둘 가운데 하나를 뽑는 셈이다.

`burst.c`는 같은 단위 200개를 사이에 쉬는 시간을 두고 돌렸다. 쉬는 시간만 바꿨다.

(실험, 같은 환경, 2027-01-02 — 3회 가운데 첫 회. 단위 하나의 시간)

```text
gap       0 us  unit time  p10   316.5  median   342.9  p90   449.8 us   (median 1.715 ns/iter)
gap     100 us  unit time  p10   316.5  median   334.2  p90   405.5 us   (median 1.671 ns/iter)
gap    1000 us  unit time  p10   341.6  median   481.7  p90   718.5 us   (median 2.409 ns/iter)
gap   10000 us  unit time  p10   358.0  median   668.6  p90  1354.9 us   (median 3.343 ns/iter)
gap  100000 us  unit time  p10   352.8  median   913.5  p90  1361.3 us   (median 4.568 ns/iter)
```

- 관찰 3: 일의 양은 같다. 3회의 중앙값은 쉬지 않을 때 332.5–355.7 µs, 1 ms씩 쉴 때 481.7–542.9 µs, 10 ms씩 쉴 때 668.6–989.4 µs, 100 ms씩 쉴 때 913.5–1,015.2 µs였다. 사이에 100 ms씩 쉬면 단위 하나가 약 2.6–3.1배 오래 걸린다(같은 날 다시 돌린 한 회는 약 2.5배). 쉰 시간은 잰 구간에 들어 있지 않다. 깨어난 뒤에 잰 것이다.
- 관찰 4: 100 µs 쉬는 것은 차이가 없고 1 ms부터 느려진다. 쉬는 시간이 길수록 퍼짐도 커진다. 10 ms · 100 ms 줄에서 p10은 350 µs 안팎 그대로인데 p90은 1,350–1,380 µs다(3회 범위).
- 이것이 "부하가 낮을 때 요청 하나는 오히려 느린" 까닭의 하나다. 요청이 드문드문 오는 서버는 이 실험의 아래쪽 줄에 산다. 부하 시험은 위쪽 줄에서 잰다.

### 6. 열과 전력의 상한 — 스로틀링

```text
  온도 ──▶  ┌──────────────┐  trip point 를 넘으면   ┌───────────────────────────┐
  센서      │ thermal zone │ ─────────────────────▶ │ cooling device             │
            └──────────────┘                        │  팬을 돌린다(active)        │
                                                    │  프로세서를 늦춘다(passive) │
  프로세서 자신도 따로 지킨다                         └───────────────────────────┘
    온도 한계 → 스스로 클록을 조인다(커널이 횟수를 센다: package_throttle_count)
    전력 한계 → 창(window) 동안의 평균 전력을 상한 아래로(RAPL)
```

- 리눅스의 열 관리는 두 가지 객체로 이루어진다(커널 문서 "Generic Thermal Sysfs driver How To"). 온도를 알려 주는 thermal zone과, 식히는 수단인 cooling device(팬 · 프로세서 등)다. `/sys/class/thermal/thermal_zone<N>/temp`는 밀리도(섭씨)다.
  - *trip point*: 넘으면 조치를 하는 온도. ACPI thermal zone의 종류는 `critical` · `hot` · `passive` · `active`다(커널 ABI 문서 `sysfs-class-thermal`).
  - `critical`을 넘으면 커널은 하드웨어를 지키려고 전원을 끄거나 다시 시작한다(같은 How To의 "Critical Events").
- 프로세서는 운영체제와 별개로 스스로 지킨다. 커널의 `drivers/thermal/intel/therm_throt.c`는 프로세서가 보낸 열 인터럽트를 받아 횟수를 센다. 뜨거운 상태가 이어지면 로그도 남긴다. 로그의 글은 `temperature is above threshold, cpu clock is throttled`다.
  - 로그는 일어날 때마다 남지 않는다. 같은 소스는 1초 간격으로 상태를 다시 확인해, 식었으면 그만두고 평균 온도가 더 올랐을 때만 그 글을 찍는다. 한 번 찍으면 300초 동안은 다시 찍지 않는다. 짧은 스로틀링은 횟수에만 남는다(실험 5의 관찰 3).
  - *열 스로틀링(thermal throttling)*: 온도가 한계에 닿아 프로세서가 클록을 조여 전력을 줄이는 것. 터보가 꺼지는 정도가 아니라 문턱 아래로도 내려갈 수 있다. "intel_pstate" 문서는 문턱 아래의 P-state도 열 압박이나 전력 한도 위반 때는 프로세서가 더 낮출 수 있다고 적는다.
  - 센 값은 `/sys/devices/system/cpu/cpu<N>/thermal_throttle/`에 있다. `package_throttle_count`(횟수) · `package_throttle_total_time_ms`(조여진 누적 시간) · `package_throttle_max_time_ms`(한 번에 가장 길었던 시간)와, 코어 단위의 같은 셋이다(같은 소스의 주석).
- 전력 쪽의 상한은 RAPL이다. 커널 문서 "Power Capping Framework"에 따르면 Intel RAPL(Running Average Power Limit)은 전력 구역마다 제약을 하나 이상 건다. 제약은 이름(`long_term` · `short_term` · `peak_power`) · 전력 상한 · 시간 창으로 이루어진다. 상한은 그 창 동안에 적용된다. `peak_power`에는 시간 창이 없다.
  - 창이 긴 낮은 상한과 창이 짧은 높은 상한이 함께 있으면, 잠깐은 높은 전력으로 돌고 오래 돌면 낮은 상한으로 내려온다(해석). 3절의 "터보는 버틸 수 있는 상태가 아니다"의 전력 쪽 얼굴이다.
- 식히는 수단에는 주파수를 깎는 것 말고 유휴를 끼워 넣는 것도 있다. 커널 문서 "CPU Idle Cooling"은 제어 주기마다 정해진 시간만큼 CPU를 강제로 유휴에 넣어(idle injection) 전력과 열을 줄이는 방법을 적고, 그 대가로 깊은 유휴에서 깨어나는 지연이 더해진다고 적는다.

#### 실험 5: 24 스레드를 100초 (`cores.c`) · 상한 읽기

하드웨어 스레드 24개에 실험 2의 되풀이를 하나씩 고정해 100초 돌리며 5초마다 주파수와 패키지 온도(`x86_pkg_temp` zone)를 읽었다.

(실험, 같은 환경, 2027-01-02 — 1회, 스무 줄 가운데 세 줄과 끝의 합계 줄. 시작 전 온도 54 °C)

```text
  t=  5s  cpu4 2454 MHz  cpu23 1999 MHz  pkg  66 C  package_throttle_count +0
  t= 50s  cpu4 2452 MHz  cpu23 2025 MHz  pkg  71 C  package_throttle_count +0
  t=100s  cpu4 2672 MHz  cpu23 2087 MHz  pkg  73 C  package_throttle_count +0
threads 24  first cpu4    1782 units/s (2.806 ns/iter)  last cpu23    1471 units/s  total    41621 units/s
```

- 관찰 1: 100초 동안 P 코어(CPU 4)는 1,957–2,782 MHz, E 코어(CPU 23)는 1,716–2,185 MHz 사이였다. `cpuinfo_max_freq`(4.8 · 3.7 GHz)의 절반 안팎이다. 온도는 66 °C에서 74 °C까지 올랐다.
- 관찰 2: 이 실행에서 열 스로틀링은 일어나지 않았다. `package_throttle_count`가 그대로였고, 온도도 이 PC의 trip point(`acpitz` zone의 `critical` 105 °C, `TCPU` zone의 `passive` 110 °C)에서 멀었다. 주파수를 붙잡은 것은 온도가 아니라 전력 쪽 상한으로 보인다(해석). 패키지 전력을 읽을 수 없어 확인하지 못했다.
- 관찰 3: 이 PC가 열 스로틀링을 겪지 않는 것은 아니다. 부팅 뒤 9일 16시간 동안 쌓인 값은 `package_throttle_count` 61,080번, `package_throttle_total_time_ms` 286,466 ms(약 4.8분), `package_throttle_max_time_ms` 298 ms였다. `core_throttle_count`는 0이었다. 그런데 같은 부팅의 커널 로그에는 스로틀의 글이 한 줄도 없었다. 한 번에 길어야 0.3초라 로그의 조건에 닿지 않은 것으로 보인다(해석).
- RAPL의 제약은 읽을 수 있었다. `/sys/class/powercap/intel-rapl-mmio:0/`(이름 `package-0`)에서 `long_term`은 55 W에 창 약 32초(31,981,568 µs), `short_term`은 130 W에 창 2,440 µs였다. 같은 패키지의 `intel-rapl:0/`은 `long_term`이 200 W로 달랐다. 어느 쪽이 실제로 걸리는지는 확인하지 못했다. 쓴 에너지(`energy_uj`)는 이 PC에서 root만 읽을 수 있었다(`허가 거부`). 커널 소스 `drivers/powercap/powercap_sys.c`가 이 파일의 읽기 권한을 소유자에게만 준다(`S_IRUSR`).

### 7. 천천히 하기와 빨리 끝내고 쉬기 — 에너지의 셈

전력(W)을 줄이는 것과 일 하나에 드는 에너지(J)를 줄이는 것은 다르다. 주파수를 낮추면 전력은 줄지만 같은 일이 더 오래 걸린다. 에너지 = 전력 × 시간이다.

- Le Sueur · Heiser(2010)는 2003 · 2006 · 2009년의 AMD Opteron 세 세대에서 메모리에 묶인 벤치마크(`181.mcf`)로 이것을 쟀다.
  - 옛 두 플랫폼에서는 DVFS로 에너지를 줄일 수 있었다(경우에 따라 34%까지).
  - 가장 새 플랫폼(2009)에서는 DVFS를 쓰면 세 경우 모두 에너지가 **늘었다**.
  - 까닭으로 든 것: 트랜지스터가 작아지며 정적 전력이 커지고 전압을 낮출 수 있는 폭이 좁아졌다. 메모리가 빨라져 CPU가 기다리는 시간이 줄었다. 유휴 상태가 좋아졌다. 유휴 전력이 낮을수록 DVFS의 이득이 줄고, 높은 주파수로 돌고 더 오래 쉬는 쪽이 에너지를 덜 쓴다. 다만 끝난 뒤 기계가 꺼지지 않고 유휴로 남으므로, 쉬는 동안의 전력을 셈에 넣어야 한다고도 적는다. 가장 느린 실행의 길이에 맞춰 유휴 에너지를 더하자 2009년 플랫폼에서도 가장 낮은 주파수가 에너지를 가장 적게 썼다. 앞의 결론이 뒤집힌 것이다. 시스템의 유휴 전력이 133 W로 컸다(표 1).
- 같은 논문은 Intel의 터보를 이렇게 읽는다. 다른 코어가 쉴 때 한 코어의 주파수를 올려 일을 더 짧은 시간에 끝내고 저전력 유휴로 들어간다.

#### 실험 6: 논문의 동작점으로 식을 계산 (`dvfs_energy.js`)

논문 표 1의 주파수 · 전압 범위를 1절의 식에 넣었다. 가장 낮은 동작점의 동적 전력 · 시간 · 동적 에너지를 가장 높은 동작점에 견준 비다. 일은 CPU에 묶여 시간이 1/f에 비례한다고 두었다. 아래는 코드의 핵심만 옮긴 것이다.

```javascript
const cpus = [
  { name: 'Sledgehammer 2003', fMin: 0.8, fMax: 2.0, vMin: 0.9, vMax: 1.55 },
  { name: 'Santa Rosa 2006', fMin: 1.0, fMax: 2.4, vMin: 0.9, vMax: 1.35 },
  { name: 'Shanghai 2009', fMin: 0.8, fMax: 2.7, vMin: 1.0, vMax: 1.35 },
];
for (const c of cpus) {
  const powerRatio = (c.fMin / c.fMax) * (c.vMin / c.vMax) ** 2;  // 동적 전력
  const timeRatio = c.fMax / c.fMin;                              // 같은 일에 드는 시간
  const energyRatio = powerRatio * timeRatio;                     // = (vMin / vMax)²
  // … 출력. 아래 절반은 Shanghai 의 두 동작점에 정적 전력의 몫과 유휴 전력을 더해 같은 셈을 한다
}
```

(실험, Node 18.19.1, 2027-01-02 — 결정적 계산. 아래 절반의 `static` · `idle` 몫은 (예시)이고 잰 값이 아니다. 가장 높은 동작점의 전체 전력을 1로 둔 단위)

```text
lowest point relative to highest point (dynamic part only)
Sledgehammer 2003  f x0.40  dynamic power x0.135  time x2.50  dynamic energy x0.34
Santa Rosa 2006    f x0.42  dynamic power x0.185  time x2.40  dynamic energy x0.44
Shanghai 2009      f x0.30  dynamic power x0.163  time x3.38  dynamic energy x0.55

Shanghai operating points, with a static share added (example shares, not measured)
static 0.0  idle 0.0   fast then idle 1.00   slow all the way 0.55   -> slow uses less
static 0.0  idle 0.1   fast then idle 1.24   slow all the way 0.55   -> slow uses less
static 0.3  idle 0.0   fast then idle 1.00   slow all the way 1.40   -> fast uses less
static 0.3  idle 0.1   fast then idle 1.24   slow all the way 1.40   -> fast uses less
static 0.5  idle 0.0   fast then idle 1.00   slow all the way 1.96   -> fast uses less
static 0.5  idle 0.1   fast then idle 1.24   slow all the way 1.96   -> fast uses less
```

- 관찰 1: 동적 전력만 보면 주파수를 0.40배로 낮출 때 전력은 0.135배가 된다. 전압의 제곱이 한 번 더 줄이기 때문이다. 시간이 2.5배 늘어도 동적 에너지는 0.34배다.
- 관찰 2: 세대가 지나며 전압의 폭이 좁아졌다(1.55 → 0.9 V에서 1.35 → 1.0 V로). 동적 에너지의 이득도 0.34배에서 0.55배로 줄었다.
- 관찰 3: 정적 전력은 시간에 비례해 나간다. 그 몫이 전체의 30%(예시)만 돼도 3.38배 오래 도는 쪽의 에너지가 더 크다. 이 셈은 정적 전력이 전압과 무관하다고 둔 단순한 모델이다. 방향만 본다.

## 쓰이는 자료구조·알고리즘

- **되먹임 제어** — 부하나 온도를 재고, 동작점을 바꾸고, 다시 잰다. `schedutil`의 `f = 1.25 × f_0 × util / max`가 가장 단순한 꼴이다. 사용률은 스케줄러가 지난 실행 이력에서 낸다. [os/08-cpu-scheduling](../../os/08-cpu-scheduling/2-summary.md)
- **지난 이력으로 다음을 어림** — 유휴 거버너는 지난 유휴 길이로 다음 유휴 길이를 어림한다. 분기 예측과 같은 생각이고 빗나가면 값을 치른다는 것도 같다. [18-pipelining-and-branch-prediction](../18-pipelining-and-branch-prediction/2-summary.md)
- **본전 시간(break-even)** — 목표 체류 시간은 "들어가고 나오는 비용을 아낀 전력으로 갚는 데 걸리는 시간"이다. 캐시를 둘지, 연결을 닫을지 정할 때와 같은 셈이다.
- **창 위의 평균 상한** — RAPL은 순간 값이 아니라 시간 창 동안의 평균을 묶는다. 창이 짧은 높은 상한과 창이 긴 낮은 상한을 겹치는 모양은 버스트를 허락하는 속도 제한과 같다. [reliability/11-rate-limiter](../../reliability/11-rate-limiter/2-summary.md)
- **상태 기계** — P-state와 C-state는 정해진 상태들 사이를 오가는 기계다. [08-sequential-logic-clock](../08-sequential-logic-clock/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 벤치마크를 재기 전에

쉬운 예부터. 함수 둘의 속도를 견주려고 각각 한 번씩 돌려 시간을 쟀다. 먼저 돌린 쪽이 느리게 나왔다. 실험 4의 첫 줄을 뽑은 것일 수 있다.

같은 구조를 실무로 옮기면 이렇다. 증상은 "값이 돌릴 때마다 다르다"이고, 원리는 사이클 시간이 조건에 따라 달라진다는 것이고, 확인은 조건을 읽고 고정하는 것이다.

```bash
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_driver        # 누가 정하나
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor      # 어떤 알고리즘인가
cat /sys/devices/system/cpu/intel_pstate/no_turbo              # 터보가 켜져 있나(0 = 켜짐)
cat /sys/class/thermal/thermal_zone*/temp                      # 시작할 때의 온도
grep . /sys/devices/system/cpu/cpu0/thermal_throttle/*count    # 재는 동안 늘었나(앞뒤로 읽는다)
taskset -c 4 ./bench                                           # 코어를 고정한다
```

| 흔들리는 까닭 | 줄이는 법 | 근거 |
|---|---|---|
| 쉬다가 시작해 낮은 동작점에서 출발 | 재기 전에 같은 일을 미리 돌린다. 짧은 일은 여러 번 되풀이한다 | 실험 4 |
| 거버너가 주파수를 바꾼다 | 거버너를 `performance`로(root) | LLVM "Benchmarking tips" · Google Benchmark "Reducing Variance" |
| 터보가 이웃 코어의 부하에 따라 달라진다 | `no_turbo`에 1(root). 다른 프로그램을 닫는다 | 커널 문서의 boost 절 · LLVM 문서 · Google Benchmark 문서 |
| 코어마다 속도가 다르다(P · E 코어) | `taskset`으로 고정 | Google Benchmark 문서 · [20편](../20-multicore-and-numa/2-summary.md) |
| 오래 돌려 전력 · 열 상한에 닿는다 | 회 사이에 쉰다. 온도와 스로틀 횟수를 앞뒤로 적는다 | 실험 5 |

- Google Benchmark는 주파수 조절이 켜져 있으면 `CPU scaling is enabled, the benchmark real time measurements may be noisy` 경고를 낸다. 그 문서는 `performance` 거버너를 쓰더라도 터보 같은 기능이 주파수를 잠깐 바꿀 수 있다고 덧붙인다.
- 고정할 수 없으면 적는다. 거버너 · 터보 여부 · 고정한 코어 · 시작 온도 · 함께 돌던 부하를 결과 옆에 둔다. 비교하는 두 판은 번갈아 돌린다. 한쪽을 다 돌리고 다른 쪽을 돌리면 뒤쪽만 뜨거운 상태에서 잰다.
- 설정을 바꿔 잰 값은 그 설정에서의 값이다. 운영 서버가 `powersave`와 터보로 돈다면 `performance`에 터보를 끄고 잰 값 자체는 운영의 값이 아니다. 두 판의 차이를 보는 데 쓴다.
- 워밍업과 포크, 통계 처리는 [reliability/38](../../reliability/38-microbenchmarking/2-summary.md), 되풀이와 분포로 견주는 법은 [reliability/19](../../reliability/19-performance-measurement/2-summary.md)가 다룬다. JIT의 워밍업과 이 편의 주파수 오르기는 따로의 현상이고 둘 다 "첫 구간이 느리다"로 보인다.

### 2. 증상에서 원인으로

| 증상 | 먼저 볼 것 | 가리키는 곳 |
|---|---|---|
| 첫 회만 느리다 | 쉬다가 시작했나 | 5절 |
| 스레드를 늘리니 스레드 하나가 느려졌다 | 메모리를 나눠 쓰지 않는 일에서도 그런가 | 3절 · 실험 2 |
| 한참 돌리면 느려진다 | `thermal_throttle`의 횟수, 온도 | 6절 |
| 한가할 때 요청 하나가 느리다 | 요청 사이의 간격, 유휴 상태의 exit latency | 4절 · 5절 |
| 명령어 수와 IPC는 같은데 시간이 다르다 | 두 실행의 주파수 | [26편](../26-performance-counters-and-cpi/2-summary.md) 적용 2절의 표 |

- 주파수 때문인지 가르는 가장 쉬운 길은 26편의 카운터다. `cycles`는 코어가 실제로 돈 박자를 세고 `ref-cycles`는 주파수 조절에 영향받지 않는다. 두 실행에서 `instructions`와 `cycles`가 같은데 시간만 다르면 사이클 시간이 달랐던 것이다.
- root가 있으면 `turbostat`이 한 줄로 보여 준다. 매뉴얼에 따르면 `Bzy_MHz`는 CPU가 유휴가 아니던 동안의 평균 클록, `Busy%`는 C0에 있던 시간의 비율, `PkgTmp` · `PkgWatt`는 패키지의 온도와 전력이다(이 PC에서는 돌리지 않음 — 권한이 없다).

### 3. 늘 켜 두는 서버라면

- 하루 대부분을 쉬는 서버의 전기는 일할 때가 아니라 쉴 때의 전력이 정한다. 볼 것은 최고 주파수가 아니라 유휴 상태에 얼마나 깊이, 오래 머무느냐다(4절).
  - 자주 깨우는 것이 깊은 유휴를 막는다. 실험 3의 CPU는 초당 약 1,600–1,800번 깨어났고 가장 깊은 상태를 요청한 것의 약 89%가 목표 체류 시간을 채우지 못했다. 짧은 주기의 폴링 · 타이머를 줄이는 것이 주파수 상한을 낮추는 것보다 먼저다.
- 주파수 상한을 낮추는 것은 전력(W)과 열은 줄인다. 일 하나의 에너지(J)까지 줄어드는지는 정적 전력과 유휴 전력에 달려 있다(7절).
- 전력은 재서 정한다. 패키지 전력은 RAPL의 `energy_uj`를 두 번 읽어 차이를 시간으로 나누면 나온다(root). 그 값에는 디스크 · 메모리 · 전원 장치의 손실이 없다. 콘센트 쪽에서 재는 전력계가 전체를 본다. 이 PC에서는 둘 다 재지 못했다.
- 지연이 중요한 서비스에서 깊은 유휴를 막으면(`/dev/cpu_dma_latency`) 쉬는 전력이 오른다. 전력과 꼬리 지연의 맞바꿈이다. 꼬리 지연은 [reliability/34](../../reliability/34-tail-latency-and-stragglers/2-summary.md).

## 장애 시나리오와 대처

### 1. 벤치마크 값이 돌릴 때마다 다르다

- **현상**: 같은 바이너리 · 같은 입력인데 시간이 회마다 10% 넘게 다르다. 첫 회가 특히 느리다.
- **보이는 형태**: 벤치마크 도구의 표준편차가 크다. Google Benchmark의 `CPU scaling is enabled` 경고. 한 번씩 잰 두 판의 우열이 다시 재면 뒤집힌다.
- **원인**: 쉬다가 시작한 첫 구간이 낮은 동작점에서 돈다(실험 4에서 서너 배). 이웃 코어의 부하에 따라 터보가 달라진다(실험 2에서 최대 약 1.3배). 오래 돌리면 전력 · 열 상한에 닿는다.
- **대처**: 적용 1절의 표대로 조건을 읽고 고정한다. 고정할 수 없으면 조건을 적고 두 판을 번갈아 여러 번 돌려 분포로 견준다.

### 2. 부하 시험은 통과했는데 한가한 운영에서 지연이 길다

- **현상**: 초당 수천 요청의 부하 시험에서는 p99가 목표 안이었다. 운영에서 요청이 초당 몇 개일 때 요청 하나의 처리 시간이 오히려 길다.
- **보이는 형태**: 부하가 낮은 시간대에 지연의 중앙값과 꼬리가 함께 오른다. CPU 사용률은 낮다.
- **원인**: 요청 사이에 코어가 유휴에 들고 동작점이 내려간다. 다음 요청은 깨어나는 지연을 치르고 낮은 클록에서 출발한다(실험 4에서 100 ms 간격이면 같은 일이 약 2.6–3.1배).
- **대처**: 부하 시험에 낮은 부하 구간을 넣는다. 지연 목표가 빡빡하면 EPP를 성능 쪽으로 두거나 유휴 지연 상한을 건다. 둘 다 전력을 더 쓰는 쪽이다. 목표가 느슨하면 그대로 둔다.

### 3. 스레드를 코어 수만큼 늘렸는데 처리량이 그만큼 오르지 않는다

- **현상**: 스레드 1개에서 8개로 늘렸는데 처리량이 약 6배에 그친다. 락도 공유 데이터도 없는 일이다.
- **보이는 형태**: 스레드 하나의 처리 속도가 스레드 수에 따라 내려간다(실험 2에서 하나일 때의 약 76%).
- **원인**: 함께 도는 코어가 많을수록 쓸 수 있는 최고 터보 P-state가 낮다. 패키지의 전력 · 열 예산을 코어들이 나눠 쓴다.
- **대처**: 용량을 계산할 때 단일 스레드 벤치마크의 값에 코어 수를 곱하지 않는다. 실제로 쓸 스레드 수에서 잰다. 경합이 원인인 경우와 가르려면 메모리를 쓰지 않는 되풀이로 같은 실험을 해 본다. SMT와 메모리 대역폭 쪽은 [20편](../20-multicore-and-numa/2-summary.md).

### 4. 한참 돌리면 느려진다

- **현상**: 긴 빌드 · 인코딩 · 배치가 처음 몇십 초는 빠르고 그 뒤로 느려진다. 팬 소리가 커진다. 통풍이 나쁜 자리의 장비에서 더 심하다.
- **보이는 형태**: `package_throttle_count`가 실행 앞뒤로 늘어난다. 오래 이어지면 커널 로그에 `temperature is above threshold, cpu clock is throttled`가 찍힌다. 온도가 trip point 근처에 붙어 있다.
- **원인**: 터보 P-state는 버틸 수 있는 상태가 아니다. 전력 상한의 창이 지나거나 온도가 한계에 닿으면 프로세서가 클록을 내린다.
- **대처**: 먼저 횟수와 온도로 확인한다. 열이면 먼지 · 통풍 · 팬을 본다. 소프트웨어 쪽에서는 스레드 수나 주파수 상한을 낮춰 버틸 수 있는 전력 안에 둔다. 조여졌다 풀렸다 하는 것보다 낮은 값으로 고르게 도는 쪽이 예측하기 쉽다. 벤치마크라면 회 사이에 식힌다.

### 5. 주파수 상한을 낮췄는데 전기 요금이 그대로다

- **현상**: 늘 켜 두는 서버의 `scaling_max_freq`를 낮추거나 터보를 껐다. 콘센트에서 잰 전력이 거의 줄지 않는다.
- **보이는 형태**: 유휴 때의 전력이 전과 같다. 일할 때의 순간 전력만 조금 줄고 일이 더 오래 걸린다.
- **원인**: 대부분의 시간을 쉬는 장비의 전력은 유휴 전력이 정한다. 주파수 상한은 일하는 동안에만 쓰인다. 일을 늦추면 정적 전력을 더 오래 낸다(실험 6).
- **대처**: 유휴 상태를 본다. 깊은 상태에 얼마나 머무는지, 무엇이 깨우는지다(적용 3절). 디스크 · 메모리 · 전원 장치처럼 CPU 밖에서 나가는 전력은 이 편의 손잡이로 줄지 않는다.

## 핵심 문장

- 동적 전력은 C · f · V²다. 주파수를 낮추면 전압도 낮출 수 있어 전력은 주파수보다 가파르게 준다. 정적 전력은 켜져 있는 시간만큼 나간다.
- 주파수는 고정이 아니다. 거버너나 프로세서 자신(HWP)이 부하를 보고 P-state를 고르고, 문턱 위의 터보는 전력 · 온도에 여유가 있을 때만 쓰이며 함께 도는 코어가 많을수록 낮다.
- 쉬는 코어는 유휴 상태에 든다. 깊을수록 전력은 적고, 깨어나는 지연과 본전을 뽑는 체류 시간은 길다.
- 그래서 같은 일의 시간이 조건에 따라 달라진다. 실험에서 쉬다가 시작한 첫 구간은 많게는 서너 배, 100 ms 간격으로 오는 일은 약 2.6–3.1배, 이웃 코어 일곱이 함께 돌 때는 약 1.3배였다.
- 벤치마크는 조건(거버너 · 터보 · 코어 · 온도 · 함께 돌던 부하)을 고정하거나 적는다. 전력(W)을 줄이는 것과 일 하나의 에너지(J)를 줄이는 것은 다른 문제다.

## 관련 주제·근거

- 선행
  - architecture [18-pipelining-and-branch-prediction](../18-pipelining-and-branch-prediction/2-summary.md) — 이 PC의 측정 조건(거버너 `powersave`)과 예측의 비용
  - architecture [20-multicore-and-numa](../20-multicore-and-numa/2-summary.md) — 코어 · SMT · P 코어와 E 코어
- 연결
  - architecture [08-sequential-logic-clock](../08-sequential-logic-clock/2-summary.md) — 클록 · 주기 · 타이밍 제약, 이 PC의 클록 관찰 · [26-performance-counters-and-cpi](../26-performance-counters-and-cpi/2-summary.md) — CPU 시간의 셋째 항, `cycles`와 `ref-cycles`
  - os [08-cpu-scheduling](../../os/08-cpu-scheduling/2-summary.md) — 스케줄러의 사용률 · [31-os-observability-tools](../../os/31-os-observability-tools/2-summary.md)
- 후속
  - reliability [19-performance-measurement](../../reliability/19-performance-measurement/2-summary.md) — 되풀이와 분포 · [38-microbenchmarking](../../reliability/38-microbenchmarking/2-summary.md) — 워밍업과 포크 · [20-performance-method-and-amdahl](../../reliability/20-performance-method-and-amdahl/2-summary.md) · [34-tail-latency-and-stragglers](../../reliability/34-tail-latency-and-stragglers/2-summary.md) · [11-rate-limiter](../../reliability/11-rate-limiter/2-summary.md)
- 문서·소스(2027-01-02에 열어 확인. 커널 문서와 소스는 `master`)
  - Linux 커널 문서 "CPU Performance Scaling" — P-state의 뜻, `CPUFreq`의 세 층, 정책 속성(`scaling_cur_freq` 등), 일반 거버너, "Frequency Boost Support" <https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/pm/cpufreq.rst>
  - Linux 커널 문서 "intel_pstate CPU Performance Scaling Driver" — 능동 모드와 HWP, `powersave` · `performance` 알고리즘, EPP, 터보 P-state의 세 성질, `no_turbo`, `base_frequency`, 능동 모드의 `scaling_cur_freq` <https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/pm/intel_pstate.rst>
  - Linux 커널 문서 "CPU Idle Time Management" — 유휴 상태, 유휴 루프, 목표 체류 시간과 빠져나오는 지연, 거버너 넷, 계층, sysfs의 `time` · `usage` · `above`, PM QoS와 `cpu_dma_latency` <https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/pm/cpuidle.rst>
  - Linux 커널 문서 "intel_idle CPU Idle Time Management Driver" — `MWAIT` 힌트, C-state라는 이름 <https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/pm/intel_idle.rst>
  - Linux 커널 문서 "Generic Thermal Sysfs driver How To" — thermal zone과 cooling device, trip point의 예, "Critical Events" <https://github.com/torvalds/linux/blob/master/Documentation/driver-api/thermal/sysfs-api.rst> · ABI 문서 `sysfs-class-thermal`(`temp`의 단위, trip point의 종류) <https://github.com/torvalds/linux/blob/master/Documentation/ABI/testing/sysfs-class-thermal>
  - Linux 커널 문서 "CPU Idle Cooling" — 전력의 식, 정적 누설, idle injection과 그 대가 <https://github.com/torvalds/linux/blob/master/Documentation/driver-api/thermal/cpu-idle-cooling.rst>
  - Linux 커널 소스 `drivers/thermal/intel/therm_throt.c` — 스로틀 로그의 글, `count` · `max_time_ms` · `total_time_ms`의 뜻, 코어 · 패키지 단위, 로그를 찍는 조건 <https://github.com/torvalds/linux/blob/master/drivers/thermal/intel/therm_throt.c>
  - Linux 커널 문서 "Power Capping Framework" — RAPL, 전력 구역, 제약의 이름 · 상한 · 시간 창 <https://github.com/torvalds/linux/blob/master/Documentation/power/powercap/powercap.rst> · `drivers/powercap/powercap_sys.c`(`energy_uj`의 권한) <https://github.com/torvalds/linux/blob/master/drivers/powercap/powercap_sys.c>
  - turbostat(8) 매뉴얼(커널 소스 `tools/power/x86/turbostat/turbostat.8`) — `Avg_MHz` · `Busy%` · `Bzy_MHz` · `PkgTmp` · `PkgWatt`의 뜻 <https://github.com/torvalds/linux/blob/master/tools/power/x86/turbostat/turbostat.8>
  - Le Sueur · Heiser, "Dynamic Voltage and Frequency Scaling: The Laws of Diminishing Returns", HotPower 2010 — 식 (1), 표 1(세 세대의 주파수 · 전압 범위), 4절의 결과, 5절의 분석, 6절의 터보 <https://www.usenix.org/legacy/event/hotpower10/tech/full_papers/LeSueur.pdf>
  - LLVM 문서 "Benchmarking tips" — 주파수 조절과 Turbo Boost 끄기, 거버너 `performance`, `no_turbo` <https://llvm.org/docs/Benchmarking.html>
  - Google Benchmark 문서 "Reducing Variance" — `CPU scaling is enabled` 경고, 흔들림의 원인 목록, `taskset` <https://github.com/google/benchmark/blob/main/docs/reducing_variance.md>
- 실험 목록(i7-13700HX 노트북 · Linux 7.0.0-44 · gcc 13.3 · Node 18.19.1, 2027-01-02, 전원 연결, load average 3–7 — 실험 5에 이어 돌린 실험 2의 둘째 · 셋째 회는 시작할 때 24 · 11)
  - 1. sysfs 읽기 — `cpufreq/*`(CPU 0 · 16), `intel_pstate/*`, `cpuidle/state*/{name,latency,residency}`, thermal zone의 종류와 trip point
  - 2. `cores.c` — 스레드 1 · 2 · 4 · 8 · 16 · 24개를 CPU에 고정해 10초씩, 3회
  - 3. `idle.sh` — CPU 14의 유휴 상태 시간과 횟수를 5초 간격으로, 그냥 둘 때와 일할 때, 3회. 부팅 뒤 쌓인 `usage` · `above` 읽기
  - 4. `ramp.c` — 2초 쉰 뒤 단위 1,000개, 10회(단위마다 찍은 실행 3회 따로) · `burst.c` — 쉬는 시간 다섯 가지에 단위 200개씩, 3회
  - 5. `cores.c` — 24 스레드 100초, 5초마다 주파수 · 온도 · 스로틀 횟수, 1회. `thermal_throttle/*` · `powercap/*/constraint_*` 읽기
  - 6. `dvfs_energy.js` — 논문 표 1의 값으로 식 계산, 결정적 계산
  - 돌리지 않은 것: 거버너 · EPP · `no_turbo` · 유휴 지연 상한을 바꿔 가며 견주기(root가 필요하다), 패키지 전력과 에너지 재기(`energy_uj` · `turbostat` — root), 하드웨어의 유휴 체류 카운터, 열 스로틀링을 일부러 일으키기. ACPI 명세는 열지 못해(403) 용어의 근거를 커널 문서로 대신했다
