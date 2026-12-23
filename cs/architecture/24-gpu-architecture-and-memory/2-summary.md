# architecture/24-gpu-architecture-and-memory — GPU의 구조와 메모리: 계산기는 많고, 메모리는 따로 있고, 오가는 길은 좁다 — 정리 (힌트)

## 해결하는 문제

[21편](../21-simd-and-gpu/2-summary.md)은 GPU가 계산하는 모양(워프 32개 스레드가 한 명령을 함께 실행한다)까지 다뤘다. 이 편은 그 계산기들이 어떤 칩에 어떻게 놓여 있고, 데이터가 어느 메모리에 있으며, CPU 쪽 메모리와 어떤 길로 오가는지를 다룬다. 메모리 계층([11편](../11-memory-hierarchy-and-locality/2-summary.md))과 장치가 메모리에 직접 쓰는 DMA([15편](../15-io-devices-interrupts-dma/2-summary.md))에서 이어지고, 뒤로는 LLM 서버의 메모리 셈([ai-engineering/08](../../ai-engineering/08-kv-cache-and-inference-memory/2-summary.md))과 배칭([ai-engineering/09](../../ai-engineering/09-inference-serving-and-batching/2-summary.md))으로 넘어간다. 읽는 자리는 21편 뒤, 22편 앞이다.

GPU를 처음 쓰면 "계산이 빠른 장치"라는 기대와 다른 일을 세 가지 만난다.

```text
  ① 모델 파일은 디스크에도 시스템 메모리에도 들어가는데, GPU에 올리면 "out of memory"
  ② GPU 사용률은 100%인데 토큰은 느리다. 요청을 여럿 묶으면 같은 시간에 훨씬 많이 처리한다
  ③ 계산은 몇 ms인데 데이터를 GPU로 보내고 받는 데 그보다 오래 걸린다
```

- 셋 모두 계산기가 아니라 **메모리** 이야기다. ①은 메모리의 크기, ②는 메모리를 읽는 속도, ③은 두 메모리 사이의 길이다.
- 이것을 모르면 GPU를 더 좋은 것으로 바꿔도 풀리지 않는 병목을 계산 문제로 잘못 읽는다.

쉬운 예: 별관 주방.
- 본관에는 솜씨 좋은 요리사 몇 명과 큰 창고가 있다(CPU와 시스템 메모리).
- 별관에는 단순한 손질만 하는 요리사 수만 명과 별관 전용 냉장고가 있다(GPU와 GPU 메모리). 별관 요리사는 별관 냉장고의 재료만 쓴다.
- 본관 창고와 별관 냉장고 사이에는 좁은 복도 하나가 있다. 재료를 옮기는 일은 손질보다 오래 걸린다.
- 냉장고에 안 들어가는 재료는 손질할 수 없다. 요리사가 아무리 많아도 냉장고 문으로 꺼내는 속도보다 빨리 일할 수는 없다.

똑같은 구조다.\
GPU는 많은 수의 계산 유닛, 자기 전용 메모리, 그리고 CPU 쪽과 잇는 PCIe 링크로 이루어진다.

실무 예:
- 8 GiB GPU에 가중치 6 GiB짜리 모델을 올렸더니 짧은 질문만 된다.
- 로컬 LLM 서버에 요청을 하나 보낼 때와 여럿을 함께 보낼 때 요청당 토큰 속도가 크게 다르지 않다.
- 이미지 전처리를 CPU에서 하고 배치마다 GPU로 보내는 학습 코드에서 GPU가 대부분 쉬고 있다.

## 동작·원리

이 절의 실험은 모두 한 PC에서 돌렸다. CPU i7-13700HX(24 하드웨어 스레드), GPU는 NVIDIA GeForce RTX 4060 Laptop(드라이버 595.99.02), Linux 7.0.0-44, `nvcc` 12.0.140, gcc 13.3, 2026-12-23. 다른 작업이 함께 돌던 때라(load average 9–13) 시간 값은 여러 번 돌린 범위로 적는다.

### 1. 칩의 면적을 어디에 쓰나 — CPU와 GPU의 설계 목표

```text
  CPU                                      GPU
  ┌───────────┬───────────┐                ┌──┬──┬──┬──┬──┬──┬──┬──┬──┬──┐
  │  제어     │  코어     │                │계│계│계│계│계│계│계│계│계│계│
  │ (예측·    ├───────────┤                ├──┼──┼──┼──┼──┼──┼──┼──┼──┼──┤
  │  비순차)  │  코어     │                │산│산│산│산│산│산│산│산│산│산│
  ├───────────┴───────────┤                ├──┼──┼──┼──┼──┼──┼──┼──┼──┼──┤
  │        큰 캐시        │                │  제어·캐시는 얇게          │
  └───────────────────────┘                └────────────────────────────┘
  스레드 하나를 빨리 · 수십 개를 동시에     스레드 수천 개를 동시에 · 하나하나는 느리게
```

- CUDA 프로그래밍 가이드(v13.5) §1.1.2: CPU는 연산의 직렬 열(스레드) 하나를 되도록 빨리 실행하게 설계됐고 이런 스레드를 수십 개 병렬로 돌린다. GPU는 스레드 수천 개를 병렬로 돌리게 설계됐고, 스레드 하나의 성능을 내주고 전체 처리량을 얻는다.
- 같은 절: GPU는 트랜지스터를 데이터 처리 유닛에 더 쓰고, CPU는 데이터 캐시와 흐름 제어에 더 쓴다. 위 그림은 가이드의 그림 1을 단순하게 옮긴 것이다(칸 수는 실제 비율이 아니다).
- CPU가 면적을 쓰는 "흐름 제어"가 [18편](../18-pipelining-and-branch-prediction/2-summary.md)의 분기 예측과 [19편](../19-out-of-order-and-speculation/2-summary.md)의 비순차 실행이다. GPU는 그 몫이 작다. 같은 워프의 스레드가 서로 다른 갈래로 가는 코드에서는 손해를 본다(21편의 warp divergence).
- 같은 절은 GPU의 이점을 두 가지로 적는다. 비슷한 값과 전력에서 CPU보다 높은 **명령 처리량**과 **메모리 대역폭**이다. 이 편의 뒤쪽은 둘째를 다룬다.

### 2. GPU 안의 계층 — SM · 워프 · 온칩 메모리

```text
  GPU
  ┌──────────────────────────────────────────────────────────────┐
  │  SM 0            SM 1            …            SM 23          │
  │ ┌────────────┐  ┌────────────┐               ┌────────────┐  │
  │ │레지스터 파일│  │            │               │            │  │
  │ │L1 + 공유메모리│ │    …      │               │     …      │  │
  │ │계산 유닛 여럿│ │            │               │            │  │
  │ └─────┬──────┘  └─────┬──────┘               └─────┬──────┘  │
  │       └───────────────┴──── L2 캐시(모든 SM이 함께) ┘         │
  └──────────────────────────────┬───────────────────────────────┘
                                 │
                 전역 메모리(GPU에 붙은 DRAM = 장치 메모리)
```

- 가이드 §1.2.2: CUDA 프로그래밍에서 GPU는 SM의 모음으로 본다. SM마다 레지스터 파일, 통합 데이터 캐시, 계산을 하는 기능 유닛 여럿이 있다.
  - *SM(Streaming Multiprocessor)*: GPU의 계산 단위 한 덩어리. 스레드 블록 하나는 SM 하나에서 실행된다(같은 절 1.2.2.1).
  - *통합 데이터 캐시*: SM 안의 메모리로, L1 캐시와 공유 메모리(같은 블록의 스레드가 함께 쓰는 온칩 메모리)가 나눠 쓴다. 나누는 비율은 실행 때 정할 수 있다(§1.2.2).
- 가이드 §1.2.3.3: 레지스터 파일과 공유 메모리는 SM의 일부라 그 SM에서 도는 스레드가 아주 빨리 접근한다. L2 캐시는 모든 SM이 함께 쓴다(1.2.3.3.1).
- 가이드 §1.2.2.1: 커널 하나는 스레드 수백만 개로 띄울 수 있지만 GPU의 SM은 수십 – 수백 개다. 블록은 쓸 수 있는 SM에 나뉘어 배정되고, 배정과 실행의 순서는 보장되지 않는다.
  - *커널(kernel)*: GPU에서 실행하려고 부르는 함수(§1.2.1). 운영체제의 커널과 다른 말이다.
- 워프(스레드 32개 묶음)와 SIMT는 [21편](../21-simd-and-gpu/2-summary.md) 4절에 있다. SM 하나에 워프 여럿이 올라간다(아래 실험에서 48개까지).

#### 실험 1: 이 PC의 GPU를 장치 속성으로 읽기 (`gpuinfo.cu`)

`cudaGetDeviceProperties` · `cudaMemGetInfo` · `cudaDeviceGetAttribute`로 읽은 값이다.

(실험, RTX 4060 Laptop · 드라이버 595.99.02 · nvcc 12.0.140 · Linux 7.0.0-44, 2026-12-23)

```text
name                         NVIDIA GeForce RTX 4060 Laptop GPU
compute capability           8.9
multiProcessorCount (SM)     24
warpSize                     32
maxThreadsPerMultiProcessor  1536
resident threads (SM x max)  36864
regsPerMultiprocessor        65536
sharedMemPerMultiprocessor   102400
l2CacheSize                  33554432
totalGlobalMem               8186822656
memoryBusWidth (bits)        128
cudaMemGetInfo free/total    8013676544 / 8186822656
integrated                   0
concurrentManagedAccess      1
pageableMemoryAccess         1
pageableMemAccessHostPT      0
```

- 관찰 1: SM은 24개이고 SM 하나에 스레드가 1,536개(워프 48개)까지 올라가 있을 수 있다. 곱하면 36,864개다(직접 계산). 같은 PC의 CPU는 하드웨어 스레드가 24개다.
- 관찰 2: L2 캐시는 32 MiB이고 전역 메모리는 약 7.6 GiB(8,186,822,656바이트)다. 캐시가 메모리의 약 1/240이다(직접 계산). CPU 쪽(L3 30 MiB, 메모리 36 GiB)과 마찬가지로 캐시는 메모리의 작은 일부다. 큰 데이터는 GPU에서도 대부분 캐시 밖에 있다.
- 관찰 3: `integrated 0`은 이 GPU가 자기 메모리를 따로 가진 장치라는 뜻이다. 아래 세 줄은 3절의 통합 메모리에서 읽는다.
- 가이드 부록 표 35는 compute capability 8.9의 통합 데이터 캐시를 128 KB로 적는다. 속성의 `sharedMemPerMultiprocessor` 102,400바이트(100 KiB)는 그 가운데 공유 메모리로 쓸 수 있는 가장 큰 설정(표의 100)과 맞는다.

### 3. 전용 메모리 — 호스트 메모리와 장치 메모리

```text
  호스트(CPU)                                   장치(GPU)
  ┌──────────────┐                             ┌──────────────┐
  │ CPU 코어들   │                             │ SM들         │
  └──────┬───────┘                             └──────┬───────┘
         │ 메모리 컨트롤러                            │
  ┌──────┴───────┐       PCIe 링크             ┌──────┴───────┐
  │ 호스트 메모리│ ◀═════════════════════════▶ │ 장치 메모리  │
  │ (시스템 DRAM)│   복사해야 넘어간다          │ (GPU의 DRAM) │
  └──────────────┘                             └──────────────┘
```

- 가이드 §1.2.1: CPU와 거기에 바로 붙은 메모리를 호스트 · 호스트 메모리, GPU와 거기에 바로 붙은 메모리를 장치 · 장치 메모리라 부른다.
  - *장치 메모리*: GPU에 붙은 DRAM. 장치 코드에서는 모든 SM이 접근할 수 있어 전역 메모리라고도 부른다(§1.2.3.1). 흔히 VRAM이라 부르는 것이 이것이다.
  - 흔한 오해: "시스템 메모리가 64 GiB니까 GPU도 그만큼 쓴다." — `cudaMalloc`으로 잡는 메모리는 그 GPU의 DRAM에서만 나온다(실험 2). GPU가 여럿이면 GPU마다 자기 메모리가 있다(§1.2.3.1).
- 가이드 §1.2.3.4: 명시적으로 잡은 메모리는 그 장치의 코드만 접근한다. CPU 메모리는 CPU 코드가, GPU 메모리는 GPU에서 도는 커널이 읽는다. 그래서 필요한 때에 필요한 쪽으로 **복사**해야 한다.
  - 예외가 둘 있다. 매핑 메모리는 GPU가 링크를 건너 직접 읽는 호스트 메모리다(같은 절의 각주 2). HMM이나 ATS가 있는 시스템에서는 GPU가 호스트 포인터로 모든 호스트 메모리에 접근할 수 있다(§2.6.3.1). 이 PC는 HMM이라 `malloc`으로 잡은 배열의 포인터를 커널에 그대로 넘겨도 읽혔다(실험, 2026-12-23). 접근할 수 있다는 것이지 장치 메모리만큼 빠르다는 뜻은 아니다.
    - *HMM(Heterogeneous Memory Management)*: 리눅스 커널의 기능으로, 소프트웨어가 일관성을 맞추는 통합 메모리를 PCIe로 붙은 GPU에서도 쓰게 한다(§2.6.2.2.2). *ATS(Address Translation Services)*는 같은 일을 하드웨어로 한다.
- 주소는 한 공간이다. 호스트 메모리와 모든 GPU의 전역 메모리는 프로세스 하나의 가상 주소 공간 안에서 서로 다른 범위를 받는다(§2.6.1). 주소 공간이 하나라는 것과 물리 메모리가 따로라는 것은 다른 이야기다([os/09](../../os/09-address-space/2-summary.md)).
- 가이드 §1.2.1은 일부 SoC에서는 CPU와 GPU가 한 패키지에 있을 수 있다고 적는다. 이 편의 그림은 실험 1의 `integrated 0`처럼 GPU가 자기 메모리를 가진 경우다.

#### 실험 2: 장치 메모리를 1 GiB씩 잡기 (`oom.cu`)

`cudaMalloc`으로 1 GiB를 잡고 해제하지 않는 일을 실패할 때까지 되풀이하며, 그때마다 `cudaMemGetInfo`의 남은 양을 찍었다.

(실험, 같은 환경, 2026-12-23 — 2회 모두 같은 출력)

```text
start   free  7642 MiB / total  7807 MiB
chunk  1 ok, free  6618 MiB
chunk  2 ok, free  5594 MiB
chunk  3 ok, free  4570 MiB
chunk  4 ok, free  3546 MiB
chunk  5 ok, free  2522 MiB
chunk  6 ok, free  1498 MiB
chunk  7 ok, free   474 MiB
chunk  8 cudaMalloc -> error 2 (out of memory), free   474 MiB
```

- 관찰 1: 여덟째 1 GiB에서 `cudaMalloc`이 오류 2(out of memory)를 돌려줬다. 호스트 메모리는 가용 25 GiB였다(셋째 실행의 앞뒤에 본 `free -g` — 셋째 실행도 여덟째에서 같은 오류였다). 장치 메모리가 모자랄 때 호스트 메모리가 대신 쓰이지 않았다.
- 관찰 2: 시작할 때 이미 165 MiB가 쓰이고 있었다(7,807 − 7,642). 쉬는 동안 `nvidia-smi`의 `memory.used`가 64 MiB였으니, 나머지는 이 프로세스가 CUDA를 쓰기 시작하며 잡힌 몫으로 해석한다. "8 GiB GPU"에서 프로그램이 받는 양은 8 GiB보다 적다.
- 관찰 3: `nvidia-smi`는 전체를 8,188 MiB, 드라이버와 펌웨어가 잡아 둔 몫(`memory.reserved`)을 381 MiB로 보였다. 8,188 − 381 = 7,807 MiB로 CUDA가 보는 전체와 맞는다(직접 계산).
- 통합 메모리라는 다른 길이 있다. `cudaMallocManaged`로 잡은 메모리는 CPU와 GPU 양쪽 코드에서 접근할 수 있고, 런타임이나 하드웨어가 접근하게 해 주거나 필요한 쪽으로 옮긴다(§1.2.3.4). 완전 지원 환경에서는 GPU의 물리 메모리보다 많이 잡는 것도 허용된다(§2.6.2.2).
  - §1.2.3.4는 통합 메모리를 쓰더라도 옮기는 일을 줄이고 데이터가 있는 메모리에 바로 붙은 프로세서에서 접근할 때 성능이 가장 좋다고 적는다. 넘치는 만큼 옮겨 다니는 비용을 낸다.
  - 실험 1의 아래 세 줄(1 · 1 · 0)은 가이드 그림 21의 판정으로 "모든 시스템 메모리가 통합 메모리이고 일관성은 소프트웨어가 맞춘다"에 해당한다. `nvidia-smi -q`도 `Addressing Mode : HMM`으로 보였다. 넘치게 잡는 실험은 화면이 같은 GPU를 쓰고 있어 돌리지 않았다.

### 4. CPU와 주고받는 길 — PCIe와 고정 메모리

```text
  malloc으로 잡은 버퍼(pageable)        드라이버의 임시 고정 버퍼          장치 메모리
  ┌──────────────┐   ① CPU가 복사    ┌──────────────┐   ② 링크로 전송   ┌──────────────┐
  │              │ ───────────────▶ │              │ ════════════════▶ │              │
  └──────────────┘                   └──────────────┘                   └──────────────┘

  cudaMallocHost로 잡은 버퍼(pinned)                      ② 링크로 전송
  ┌──────────────┐ ═══════════════════════════════════════════════════▶ ┌──────────────┐
  │              │                 ①이 없다                             │              │
  └──────────────┘                                                      └──────────────┘
```

- *고정 메모리(page-locked · pinned memory)*: 운영체제가 디스크로 내보내거나 물리 위치를 옮기지 않게 잠근 호스트 메모리. `malloc` · `new` · `mmap`으로 잡은 메모리는 고정돼 있지 않다(가이드 §2.6.3).
  - 장치는 물리 주소로 메모리를 읽고 쓴다([15편](../15-io-devices-interrupts-dma/2-summary.md)의 DMA). 전송하는 동안 그 페이지가 다른 물리 자리로 옮겨지거나 스왑으로 나가면 안 된다([os/12](../../os/12-swapping-and-page-replacement/2-summary.md)).
- NVIDIA 개발자 블로그(Mark Harris, 2012): GPU는 고정되지 않은 호스트 메모리에 직접 접근할 수 없다. 그런 메모리에서 보내면 드라이버가 임시 고정 배열을 잡고, 호스트 데이터를 거기에 복사한 뒤, 그 배열에서 장치 메모리로 보낸다. 위 그림의 ①이 이 복사다.
  - 2012년 글의 설명이다. HMM이 있는 지금의 시스템에서는 커널이 `malloc` 메모리에 접근할 수 있다(3절). 그래도 `cudaMemcpy`는 고정 메모리 쪽이 빨랐다(실험 3).
- 가이드 §2.6.3: 고정 메모리는 동기 복사의 성능을 높이고, CPU와 GPU 사이의 비동기 복사에는 필수다.
  - 가이드 §2.1.3.2는 주의도 적는다. 호스트 메모리를 너무 많이 고정하면 성능이 떨어지는 시스템이 있으니, GPU와 주고받는 버퍼만 고정한다.
- 링크의 속도는 세대와 폭으로 정해진다. 리눅스 커널의 `PCIE_SPEED2MBS_ENC` 매크로(`drivers/pci/pci.h`)는 부호화 손실을 뺀 레인 하나의 속도를 2.5GT/s는 `2500*8/10`, 16GT/s는 `16000*128/130` Mb/s로 적는다.
  - 이 PC의 GPU는 최대 16 GT/s에 폭 x8이다(`/sys/bus/pci/devices/…/max_link_speed`, `nvidia-smi`의 `pcie.link.gen.max` 4 · `pcie.link.width.max` 8). 16000 × 128 / 130 × 8 = 126,031 Mb/s, 곧 약 15.75 GB/s(14.67 GiB/s)가 계산상 상한이다(직접 계산).
  - `nvidia-smi` 매뉴얼은 현재 링크 세대와 폭이 GPU를 쓰지 않을 때 낮아질 수 있다고 적는다. 이 PC에서도 쉬는 동안 현재 세대가 1(2.5 GT/s)이었고 아래 실험 중에는 4였다.

#### 실험 3: 같은 1 GiB를 여섯 가지 길로 복사 (`transfer.cu`)

1 GiB 버퍼를 `cudaMemcpy`로 다섯 번씩 복사하고 GiB/s를 적었다. 마지막 줄은 비교용으로 호스트 안에서 `memcpy`(스레드 하나)를 한 것이다.

(실험, 같은 환경, 2026-12-23 — 3회 가운데 첫 회의 출력)

```text
size 1.00 GiB, GiB/s, 5 runs each
host pageable -> device    5.03   5.15   5.03   5.01   4.88
host pinned   -> device    6.62   6.39   6.43   6.58   6.56
device -> host pageable    5.23   5.03   5.21   5.12   5.03
device -> host pinned      6.55   6.58   6.53   6.55   6.56
device -> device         103.88 101.20 104.91 101.16 104.06
host -> host (memcpy)      5.59   5.57   5.87   5.77   5.81
```

- 3회 전체의 범위: pageable → 장치 3.34–5.21, pinned → 장치 6.39–6.91, 장치 → pageable 4.89–5.45, 장치 → pinned 6.48–6.69, 장치 → 장치 100.48–104.91, 호스트 `memcpy` 5.26–6.73 GiB/s.
- 관찰 1: 장치 안의 복사는 호스트와 장치 사이의 복사보다 약 15배 빠르다(약 102 ÷ 6.6, 직접 계산). 복사는 읽기와 쓰기를 둘 다 하므로 장치 메모리를 오간 바이트는 초당 200 GiB쯤이다.
- 관찰 2: 고정 메모리가 pageable보다 빨랐다(6.4–6.9 대 3.3–5.2 GiB/s). pageable 쪽 값은 호스트 `memcpy` 값과 비슷하다. 그림의 ① 복사를 CPU가 하기 때문이라고 해석한다(①과 ②의 시간을 따로 재지는 않았다).
- 관찰 3: 고정 메모리의 6.4–6.9 GiB/s는 링크의 계산상 상한 14.67 GiB/s의 절반에 못 미친다. 원인은 확인하지 못했다.
- 블로그의 2012년 값도 같은 모양이다. 장치 메모리와 GPU 사이의 최대 대역폭(Tesla C2050에서 144 GB/s)이 호스트 메모리와 장치 메모리 사이(PCIe x16 Gen2에서 8 GB/s)보다 훨씬 크다. 세대가 바뀌어도 "안은 넓고 사이는 좁다"는 관계가 남아 있다.
- 복사만 5초씩 되풀이하며 `nvidia-smi`를 읽었다(실험, 같은 환경, 2026-12-23, load average 20 이상). 커널을 띄우지 않았는데도 `utilization.gpu`가 올랐다. 매뉴얼의 정의(적용 1절)만으로는 예상하기 어려운 값이라, 이 숫자로 계산과 복사를 구분할 수 없다.

| 되풀이한 복사 | `utilization.gpu` | `utilization.memory` |
|---|---|---|
| 고정 메모리 ↔ 장치 | 100% | 4% |
| pageable ↔ 장치 | 38–90% | 1–3% |
| 장치 → 장치 | 99–100% | 100% |
| 호스트 `memcpy`(견줌) | 3–5% | 0–1% |

### 5. 메모리 대역폭 — 속도의 상한이 계산이 아니라 읽기에서 정해질 때

- *메모리 대역폭*: 메모리에서 단위 시간에 읽거나 쓸 수 있는 바이트 수. 접근 한 번이 걸리는 시간인 지연과 다른 값이다([13편](../13-latency-numbers/2-summary.md) 5절의 지연과 처리량).
- 일은 두 가지로 나뉜다. 읽어 온 바이트마다 계산을 많이 하면 계산 유닛이 상한을 정한다. 읽어 온 바이트마다 계산을 조금만 하면 메모리에서 가져오는 속도가 상한을 정한다. 뒤쪽이면 계산 유닛을 늘려도 빨라지지 않는다.
  - 21편의 실험(64 MiB 배열 덧셈은 SIMD로 약 1.1–1.3배만 빨라졌다)도 메모리 쪽이 병목인 같은 모양으로 해석한다(그 실험은 대역폭과 지연 가운데 무엇인지는 가르지 못했다).

LLM의 추론이 뒤쪽에 드는 까닭은 디코드의 모양에 있다. 프리필 · 디코드 · KV 캐시의 정의는 [ai-engineering/08](../../ai-engineering/08-kv-cache-and-inference-memory/2-summary.md)에 있고, 여기서는 하드웨어 쪽만 본다.

```text
  프리필: 프롬프트 토큰 n개를 한 번에        가중치 W(수 GiB) × 벡터 n개   → 읽은 가중치마다 곱셈 n번
  디코드: 새 토큰을 하나씩                   가중치 W(수 GiB) × 벡터 1개   → 읽은 가중치마다 곱셈 1번
                                            └─ 걸음마다 W를 처음부터 끝까지 다시 읽는다
```

- Kwon 외(SOSP 2023) §2.2: 프롬프트 단계는 토큰이 모두 알려져 있어 행렬-행렬 곱으로 병렬화되고 GPU의 병렬성을 잘 쓴다. 생성 단계는 걸음끼리 데이터 의존이 있어 병렬화되지 않고 흔히 행렬-벡터 곱을 쓴다. 그래서 GPU의 계산을 크게 남기고 메모리가 상한을 정하게(memory-bound) 된다.
- 같은 논문 §2.3: 요청들은 같은 가중치를 쓰므로, 여러 요청을 묶으면 가중치를 옮기는 비용이 배치 안의 요청들에 나뉜다. 배치가 충분히 크면 계산 비용이 그보다 커질 수 있다.
- 모델의 가중치는 수 GiB이고 캐시는 수십 MiB다(실험 1의 L2 32 MiB). 걸음마다 가중치를 장치 메모리에서 다시 가져와야 한다(해석 — 한 걸음이 모든 층의 가중치 행렬에 벡터를 곱하는 모델이라고 보았다. 걸음마다 가중치의 일부만 쓰는 모델이라면 아래 식에 그 일부의 크기를 넣는다).
- 그래서 요청 하나의 디코드 속도에는 계산과 무관한 상한이 생긴다.

```text
  걸음/초의 상한 ≈ 메모리 대역폭(바이트/초) ÷ 걸음마다 읽는 가중치(바이트)
```

#### 실험 4: 1 GiB 행렬 × 벡터 B개 (`matvec.cu`)

가중치 역할의 행렬 W(16,384 × 16,384 `float`, 1 GiB)에 벡터 B개를 곱한다. 스레드 i가 출력의 i번째 원소를 맡고, W는 열 우선으로 두어 이웃 스레드가 이웃 주소를 읽게 했다(21편의 coalescing). W는 B와 무관하게 한 번만 읽는다.

```cpp
template <int B>
__global__ void matvec(const float *W, const float *X, float *Y, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= n) return;
    float acc[B];
    for (int b = 0; b < B; b++) acc[b] = 0.0f;
    for (int j = 0; j < n; j++) {
        float w = W[(size_t)j * n + i];                       // 가중치: 걸음마다 전부 읽는다
        for (int b = 0; b < B; b++) acc[b] += w * X[(size_t)b * n + j];
    }
    for (int b = 0; b < B; b++) Y[(size_t)b * n + i] = acc[b];
}
```

(실험, 같은 환경, 2026-12-23 — 각 B에서 5번 가운데 가장 빠른 값, 3회 가운데 첫 회의 출력)

```text
n=16384  W=1024.0 MiB
  B= 1      4.30 ms/pass    4.299 ms/vector  W read at  232.6 GiB/s
  B= 2      4.31 ms/pass    2.154 ms/vector  W read at  232.1 GiB/s
  B= 4      4.31 ms/pass    1.079 ms/vector  W read at  231.8 GiB/s
  B= 8      4.45 ms/pass    0.556 ms/vector  W read at  224.7 GiB/s
  B=16      6.32 ms/pass    0.395 ms/vector  W read at  158.2 GiB/s
  B=32     11.21 ms/pass    0.350 ms/vector  W read at   89.2 GiB/s
  check Y[0][0]=16.387 (expect 16.384)
```

- 3회 전체의 범위(ms/pass): B=1 4.29–4.30, B=8 4.42–4.45, B=16 5.94–6.32, B=32 10.82–11.57.
- 관찰 1: B가 1에서 8이 되어 곱셈이 8배가 됐는데 한 번 지나는 시간은 4.30 → 4.45 ms로 거의 그대로다. 이 구간에서 시간을 정한 것은 곱셈이 아니라 W 1 GiB를 읽는 일이다. 읽는 속도는 약 225–233 GiB/s였다.
- 관찰 2: B=16부터 시간이 늘어난다(약 6 ms, B=32에서 약 11 ms). 계산이 읽기보다 오래 걸리기 시작한 것이다. Kwon 외 §2.3의 "배치가 충분히 크면 계산 비용이 더 커진다"와 같은 모양이다.
- 관찰 3: 벡터 하나당 시간은 4.30 → 0.35 ms로 약 12배 줄었다. 같은 W를 한 번 읽어 여러 벡터에 쓴 덕이다.
- 관찰 4: 읽는 속도 232.6 GiB/s를 1 GiB로 나누면 초당 약 233번이 상한이다(직접 계산). 따로 5초 동안 되풀이한 실험(적용 1절)에서는 초당 226.7–227.2번으로 그 바로 아래였다.
- `Y[0][0]`이 기대값과 0.003 다른 것은 `float` 덧셈 16,384번의 반올림 오차다([math/15](../../math/15-numerical-stability/2-summary.md)).
- 이 커널은 설명용이다. 실제 추론 엔진의 곱셈 루틴은 이보다 잘 짜여 있어 계산이 상한이 되기 시작하는 B가 다르다. 실제 모델은 KV 캐시도 읽는다.

#### 실험 5: 같은 곱을 CPU에서 (`cpumv.c`)

같은 1 GiB 행렬에 벡터 하나를 곱하는 일을 호스트 메모리에 두고 CPU로 했다(`gcc -O3 -march=native -ffast-math -fopenmp`, 행 단위로 스레드에 나눔).

(실험, i7-13700HX · gcc 13.3 · Linux 7.0.0-44, 2026-12-23 — 3회 가운데 첫 회의 출력)

```text
threads= 1   139.86 ms/pass  W read at   7.1 GiB/s  y[0]=16.384
threads= 4    55.79 ms/pass  W read at  17.9 GiB/s  y[0]=16.384
threads= 8    45.29 ms/pass  W read at  22.1 GiB/s  y[0]=16.384
threads=16    41.34 ms/pass  W read at  24.2 GiB/s  y[0]=16.384
threads=24    41.39 ms/pass  W read at  24.2 GiB/s  y[0]=16.384
```

- 3회 전체의 범위: 스레드 1개 139.86–193.07 ms, 8개 42.05–45.29 ms, 24개 39.57–41.39 ms.
- 관찰 1: 스레드를 8개에서 24개로 늘려도 시간이 거의 줄지 않는다(약 42–45 → 40–41 ms). 읽는 속도가 22–25 GiB/s 근처에서 멈춘다. 코어가 남아도 호스트 메모리에서 가져오는 속도가 상한이다.
- 관찰 2: 같은 일이 GPU에서는 4.3 ms, CPU에서는 약 40 ms다. 둘 다 읽기가 상한인 구간이라, 차이 약 10배는 곧 읽는 속도의 차이(약 232 대 24 GiB/s)다(직접 계산). 이 일에서 GPU가 빠른 까닭은 계산기의 수보다 메모리 대역폭에 있다.

### 6. 메모리가 상한을 두 번 정한다 — 용량과 대역폭

```text
  ① 용량     가중치 + KV 캐시 + 실행 여유 ≤ 장치 메모리        넘으면 올라가지 않는다(실험 2)
  ② 대역폭   요청 하나의 걸음/초 ≤ 대역폭 ÷ 가중치 바이트       묶으면 걸음당 벡터 수가 는다(실험 4)
  ③ 사이의 길 장치 메모리 밖의 데이터는 링크를 건넌다            안보다 약 15배 느리다(실험 3)
```

- ①의 셈(가중치와 KV 캐시가 각각 얼마인가)은 [ai-engineering/08](../../ai-engineering/08-kv-cache-and-inference-memory/2-summary.md)이 다룬다. 가중치 한 개에 쓰는 비트를 줄여 ①과 ②를 함께 줄이는 양자화, 넘치는 층을 CPU에 두는 운영은 ai-engineering의 양자화 편(27)과 로컬 서빙 운영 편(28)의 범위다.
- ②에서 가중치가 작아지면 상한이 올라간다. 걸음마다 읽을 바이트가 줄기 때문이다.
- ③은 모델을 올릴 때 한 번 내는 비용이면 괜찮다. 걸음마다 내면 병목이 된다. 가이드 §1.2.3.4의 각주는 GPU가 호스트 메모리를 직접 읽는 매핑 메모리를 두고 "링크를 건너는 접근의 높은 지연과 낮은 대역폭은 병렬성으로 가릴 수 없다"고 적는다.
- 가중치의 일부가 호스트 메모리에 남아 CPU가 그 층을 계산하면, 그 층은 호스트 메모리의 대역폭으로 돈다. 실험 5의 약 10배 차이가 그 값이다.

## 쓰이는 자료구조·알고리즘

- **행렬-벡터 곱 · 행렬-행렬 곱** — 디코드와 프리필의 모양. 행렬 원소 하나를 읽어 곱셈을 몇 번 하느냐가 상한이 어디서 정해지는지를 정한다. [math/13-linear-algebra-essentials](../../math/13-linear-algebra-essentials/2-summary.md)
- **배칭** — 고정 비용(가중치 읽기)을 여러 건에 나눈다. 인터럽트 병합([15편](../15-io-devices-interrupts-dma/2-summary.md))이나 네트워크 왕복 묶기([13편](../13-latency-numbers/2-summary.md) 5절)와 같은 생각이다. LLM 서빙의 배칭은 [ai-engineering/09](../../ai-engineering/09-inference-serving-and-batching/2-summary.md).
- **스테이징 버퍼** — 장치가 바로 읽을 수 없는 메모리의 데이터를 고정 버퍼로 한 번 옮긴 뒤 보낸다. 복사가 한 번 더 든다. 복사를 없애는 쪽의 이야기는 [os/34-zero-copy-and-io-uring](../../os/34-zero-copy-and-io-uring/2-summary.md).
- **캐시 계층** — GPU에도 SM마다의 L1과 함께 쓰는 L2가 있다. 구조와 지역성은 [11편](../11-memory-hierarchy-and-locality/2-summary.md) · [12편](../12-cache-organization/2-summary.md).
- **열 우선 배치** — 이웃 스레드가 이웃 주소를 읽게 데이터를 놓는다. [21편](../21-simd-and-gpu/2-summary.md)의 coalescing과 SoA.

## 적용 — 풀어나가는 법

### 1. 내 GPU를 읽는다 — nvidia-smi의 칸이 뜻하는 것

```bash
nvidia-smi --query-gpu=memory.total,memory.reserved,memory.used,memory.free --format=csv
nvidia-smi --query-gpu=utilization.gpu,utilization.memory --format=csv -l 1
nvidia-smi --query-gpu=pcie.link.gen.gpucurrent,pcie.link.gen.max,pcie.link.width.current,pcie.link.width.max --format=csv
cat /sys/bus/pci/devices/0000:01:00.0/current_link_speed      # 주소는 lspci로 찾는다
```

- `memory.used`는 활성 컨텍스트들이 잡은 메모리의 합이고 `memory.reserved`는 드라이버와 펌웨어가 잡아 둔 몫이다(`nvidia-smi --help-query-gpu`).
- `utilization.gpu`는 지난 표본 구간 가운데 **커널이 하나 이상 실행 중이던 시간의 비율**이다. `utilization.memory`는 장치 메모리를 읽거나 쓰고 있던 시간의 비율이다(`nvidia-smi` 매뉴얼 Utilization 절).
  - 흔한 오해: "`utilization.gpu` 100%면 GPU의 계산 능력을 다 쓰고 있다." — 이 값은 시간의 비율이다. 계산 유닛이 얼마나 차 있는지는 말하지 않는다. 아래 실험이 이를 보인다.
  - 이 PC에서는 커널 없이 복사만 해도 이 값이 올랐다(동작·원리 4절의 표). 정의에 적힌 "커널"만 세는 값으로 믿지 않는다.
  - 흔한 오해: "`utilization.memory`는 메모리를 몇 % 채웠는지다." — 채운 양은 `memory.used`다.

#### 실험 6: 같은 "GPU 100%"인데 처리량은 12배 (`loop.cu`)

실험 4의 곱을 B=1과 B=32로 각각 5초 동안 되풀이하면서 `nvidia-smi`를 0.5초마다 여섯 번 읽었다.

(실험, 같은 환경, 2026-12-23 — 프로그램의 출력 한 줄과 `nvidia-smi` 표본을 함께 옮겨 적음)

```text
B=1 loop: 1134 passes in 5.0 s = 226.7 passes/s = 227 vectors/s
  utilization.gpu 99–100 %   utilization.memory 100 %
B=32 loop: 441 passes in 5.0 s = 88.1 passes/s = 2819 vectors/s
  utilization.gpu 100 %      utilization.memory 48–49 %
```

- 관찰: 두 경우 모두 `utilization.gpu`는 100%였다. 처리한 벡터는 초당 227개와 2,819개로 약 12배 차이다.
- B=1에서 `utilization.memory`가 100%라는 것이 단서다. 메모리를 읽는 일이 시간을 다 쓰고 있다. B=32에서는 그 값이 절반으로 내려갔다.

### 2. 올라가나, 얼마나 빠를 수 있나 — 나눗셈 두 번

1. **증상**: 모델을 고르거나 GPU를 고를 때 "이 조합이 되는가, 되면 어느 정도 속도인가"를 미리 알고 싶다.
2. **원리**: 용량은 뺄셈, 속도의 상한은 나눗셈이다(동작·원리 6절).
3. **코드로 확인**: 이 PC에서 잰 값(쓸 수 있는 메모리 7,807 MiB, 읽기 232 GiB/s)을 넣는다. 가중치 크기와 여유는 예시다.

```javascript
const GiB = 2 ** 30;
const usable = 7807 * 2 ** 20;      // cudaMemGetInfo의 total (실험 2)
const bandwidth = 232 * GiB;        // 초당 읽는 바이트 (실험 4, B=1)
const reserve = 1 * GiB;            // 실행 여유 (예시)

for (const weightsGiB of [2, 4, 6, 8]) {                    // 가중치 크기 (예시)
  const weights = weightsGiB * GiB;
  const left = usable - reserve - weights;                 // KV 캐시 등에 남는 몫
  const fits = left >= 0;
  const ceiling = bandwidth / weights;                     // 걸음/초 상한: 걸음마다 가중치를 한 번 읽는다
  console.log(
    `weights ${weightsGiB} GiB  fits=${fits}  left=${(left / GiB).toFixed(2)} GiB  ` +
    `ceiling=${fits ? ceiling.toFixed(0) + ' steps/s' : '-'}`
  );
}
```

(실험, Node 18.19.1, 2026-12-23 — 결정적 계산)

```text
weights 2 GiB  fits=true  left=4.62 GiB  ceiling=116 steps/s
weights 4 GiB  fits=true  left=2.62 GiB  ceiling=58 steps/s
weights 6 GiB  fits=true  left=0.62 GiB  ceiling=39 steps/s
weights 8 GiB  fits=false  left=-1.38 GiB  ceiling=-
```

- `ceiling`은 요청 하나의 상한이다. 실제 토큰 속도는 이보다 낮다. 계산 시간, KV 캐시 읽기, 표본 추출과 호스트 쪽 일이 더해진다. 이 PC에서 실제 LLM을 돌려 재지는 않았다.
- 쓸모는 방향을 읽는 데 있다. 가중치가 절반이면 상한이 두 배다. 남는 몫이 0.62 GiB면 긴 문맥이 들어가지 않는다([ai-engineering/08](../../ai-engineering/08-kv-cache-and-inference-memory/2-summary.md)의 KV 셈).

### 3. 주고받기를 줄인다

- 장치에 올린 데이터는 거기에 두고 다시 쓴다. 블로그의 첫째 지침은 "호스트와 장치 사이로 옮기는 양을 줄여라. GPU에서 돌려 이득이 작은 커널이 생기더라도"다.
- 작은 조각 여러 번보다 큰 덩어리 한 번으로 보낸다. 블로그는 전송마다 드는 고정 비용이 대부분 없어진다고 적는다. Kwon 외 §7.3도 작은 블록을 CPU와 GPU 사이로 여러 번 옮기면 실효 PCIe 대역폭이 제한된다고 보고한다.
- GPU와 주고받는 버퍼는 고정 메모리로 잡는다. 그 밖의 메모리까지 고정하지 않는다(동작·원리 4절의 주의).
- 전처리처럼 원소마다 하는 가벼운 일은 데이터를 보낸 뒤 GPU에서 하는 쪽을 먼저 본다. 계산 이득이 작아도 왕복이 줄 수 있다.

## 장애 시나리오와 대처

### 1. 장치 메모리가 모자람 — out of memory

- **현상**: 모델을 올리거나 배치 · 문맥을 키우는 순간 실패한다. 시스템 메모리는 넉넉하다.
- **보이는 형태**: CUDA 오류 2 `out of memory`(실험 2). `nvidia-smi`의 `memory.used`가 전체에 가깝다.
- **원인**: 장치 메모리는 호스트 메모리와 따로다. 명시적으로 잡는 메모리는 장치 메모리에 통째로 들어가야 한다. 전체에서 드라이버의 몫과 화면 · 다른 프로세스의 몫이 먼저 빠진다(실험 2: 8,188 MiB 가운데 시작 시점에 7,642 MiB만 비어 있었다).
- **대처**: `memory.used`와 프로세스별 사용량으로 누가 쓰는지 먼저 본다. 가중치 · 문맥 · 동시 요청 수 가운데 무엇이 자라는지 구분하고(ai-engineering/08) 그 값을 줄인다. 같은 GPU를 화면이 함께 쓰면 그 몫을 뺀 값으로 계획한다.

### 2. GPU 사용률 100%인데 처리량이 낮음

- **현상**: 모니터링의 GPU 사용률은 꽉 차 있는데 요청당 속도는 기대보다 낮고, 동시 요청을 늘려도 요청당 속도가 거의 떨어지지 않는다.
- **보이는 형태**: `utilization.gpu` 100%, `utilization.memory`도 높다(실험: B=1에서 둘 다 100%, 초당 227벡터).
- **원인**: `utilization.gpu`는 커널이 돌던 시간의 비율이다. 요청 하나씩 처리하면 걸음마다 가중치를 다 읽는 시간이 대부분이고 계산 유닛은 남는다.
- **대처**: 요청을 묶는다. 실험에서 B=32는 같은 100%에서 초당 2,819벡터였다. 사용률 대신 처리한 양(토큰/초, 요청/초)을 지표로 본다. 지표의 정의는 [ai-engineering/10](../../ai-engineering/10-inference-latency-metrics/2-summary.md).

### 3. 호스트와 장치 사이의 복사가 병목

- **현상**: GPU로 옮긴 뒤에도 전체 시간이 거의 줄지 않는다. 커널의 실행 시간은 짧다.
- **보이는 형태**: `utilization.gpu`만으로는 드러나지 않는다. 고정 메모리로 복사만 해도 100%였다(동작·원리 4절의 표). `utilization.memory`는 그때 4%로 낮았다. pageable 버퍼에서 보내면 호스트 CPU 스레드 하나가 복사로 바쁘다. 확실한 것은 복사와 커널의 시간을 따로 재는 것이다.
- **원인**: 배치마다 데이터를 링크로 보낸다. 링크는 장치 안보다 약 15배 느렸고(실험 3), 고정되지 않은 메모리에서 보내면 CPU의 복사가 한 번 더 든다. 조각이 작으면 전송마다의 고정 비용이 쌓인다.
- **대처**: 고정 메모리 버퍼를 쓴다. 조각을 모아 크게 보낸다. 다시 쓸 데이터는 장치에 둔다. 현재 링크 세대와 폭이 기대와 같은지 본다(부하 중에 `pcie.link.gen.gpucurrent`가 최대보다 낮으면 링크 쪽을 의심한다).

### 4. 데이터의 일부가 장치 메모리 밖에 있음

- **현상**: 오류 없이 돌지만 속도가 크게 떨어진다. 모델이나 문맥을 조금 키운 뒤부터다.
- **보이는 형태**: 장치 메모리가 거의 가득하다. 호스트 CPU 사용률이나 호스트 메모리 사용량이 함께 오른다.
- **원인**: 넘친 몫이 호스트 메모리에 있다. 통합 메모리라면 런타임이 페이지를 옮겨 다니고(가이드 §2.6.2.2), 층의 일부를 CPU가 맡는 실행기라면 그 층은 호스트 메모리의 대역폭으로 돈다(실험 5: 같은 곱이 약 10배 느렸다).
- **대처**: 전부 장치 메모리에 들어가게 크기를 줄인다. 나눠 실을 수밖에 없으면 느려지는 것을 계획에 넣는다. 실행기가 어디에 얼마를 올렸는지 보이는 표시를 확인한다(ai-engineering의 로컬 서빙 운영 편 28).

## 핵심 문장

- GPU는 트랜지스터를 계산 유닛에 쓰고 제어와 캐시를 줄인 칩이다. SM 여럿이 많은 스레드를 올려 두고(이 PC는 SM 24개에 36,864개까지), 스레드 하나의 속도 대신 전체 처리량을 얻는다.
- 장치 메모리는 GPU에 붙은 DRAM으로, 호스트 메모리와 따로다. `cudaMalloc`으로 넘치게 잡으면 호스트 메모리가 대신 쓰이지 않고 `out of memory`가 난다.
- 호스트 메모리와 장치 메모리 사이는 PCIe 링크로 복사한다. 이 PC에서 장치 안의 복사보다 약 15배 느렸고, 고정 메모리가 아니면 CPU의 복사가 한 번 더 든다.
- 디코드는 걸음마다 가중치 전체를 읽어 벡터 하나에 곱한다. 속도의 상한은 `메모리 대역폭 ÷ 가중치 바이트`이고 계산 유닛은 남는다.
- 요청을 묶으면 같은 읽기 한 번을 여러 벡터가 나눠 쓴다. 실험에서 벡터당 시간이 약 12배 줄었고, `utilization.gpu`는 두 경우 모두 100%였다.

## 관련 주제·근거

- 선행
  - architecture [11-memory-hierarchy-and-locality](../11-memory-hierarchy-and-locality/2-summary.md) — 캐시와 메모리의 크기 차이, 지역성
  - architecture [15-io-devices-interrupts-dma](../15-io-devices-interrupts-dma/2-summary.md) — 장치가 메모리에 직접 쓰는 DMA
  - architecture [21-simd-and-gpu](../21-simd-and-gpu/2-summary.md) — 워프 · SIMT · coalescing
- 연결
  - architecture [13-latency-numbers](../13-latency-numbers/2-summary.md) — 지연과 처리량 · [18-pipelining-and-branch-prediction](../18-pipelining-and-branch-prediction/2-summary.md) · [19-out-of-order-and-speculation](../19-out-of-order-and-speculation/2-summary.md) — CPU가 면적을 쓰는 흐름 제어 · [20-multicore-and-numa](../20-multicore-and-numa/2-summary.md) — 메모리에도 거리가 있다 · [12-cache-organization](../12-cache-organization/2-summary.md)
  - os [09-address-space](../../os/09-address-space/2-summary.md) — 가상 주소와 물리 메모리 · [12-swapping-and-page-replacement](../../os/12-swapping-and-page-replacement/2-summary.md) — 페이지가 내보내지는 일 · [34-zero-copy-and-io-uring](../../os/34-zero-copy-and-io-uring/2-summary.md)
  - math [13-linear-algebra-essentials](../../math/13-linear-algebra-essentials/2-summary.md) · [15-numerical-stability](../../math/15-numerical-stability/2-summary.md)
- 후속(AI 엔지니어링)
  - [ai-engineering/08-kv-cache-and-inference-memory](../../ai-engineering/08-kv-cache-and-inference-memory/2-summary.md) — 가중치와 KV 캐시의 메모리 셈
  - [ai-engineering/09-inference-serving-and-batching](../../ai-engineering/09-inference-serving-and-batching/2-summary.md) — 요청을 묶는 스케줄링 · [10-inference-latency-metrics](../../ai-engineering/10-inference-latency-metrics/2-summary.md)
- 문서·논문(2026-12-23에 열어 확인)
  - NVIDIA CUDA Programming Guide v13.5 — §1.1.2 The Benefits of Using GPUs <https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html>, §1.2.1 Heterogeneous Systems · §1.2.2 GPU Hardware Model · §1.2.3 GPU Memory(1.2.3.1 DRAM · 1.2.3.3 온칩 메모리와 캐시 · 1.2.3.4 Unified Memory와 각주 2) <https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html>, §2.1.3.2 Explicit Memory Management(고정 메모리의 주의) <https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/intro-to-cuda-cpp.html>, §2.6 Unified and System Memory(2.6.1 · 2.6.2.1의 그림 21 · 2.6.2.2 · 2.6.3 · 2.6.3.1) <https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html>, §5.1 Compute Capabilities의 표 35 <https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html>
  - `nvidia-smi` 매뉴얼 — Utilization · FB Memory Usage · GPU Link information 절 <https://docs.nvidia.com/deploy/nvidia-smi/index.html>, 이 PC의 `nvidia-smi --help-query-gpu`(595.99.02)
  - Harris, "How to Optimize Data Transfers in CUDA C/C++", NVIDIA Developer Blog, 2012-12-04 — 지침 네 가지, pageable 전송의 임시 고정 배열, 144 GB/s 대 8 GB/s <https://developer.nvidia.com/blog/how-optimize-data-transfers-cuda-cc/>
  - Kwon 외, "Efficient Memory Management for Large Language Model Serving with PagedAttention", SOSP 2023 (arXiv 2309.06180) — §2.2(프롬프트 단계와 생성 단계, memory-bound) · §2.3(배칭으로 가중치 비용을 나눔) · §7.3(작은 전송과 실효 PCIe 대역폭) <https://arxiv.org/abs/2309.06180>
  - Linux 커널 `drivers/pci/pci.h`의 `PCIE_SPEED2MBS_ENC` — 세대별 레인 속도와 부호화 손실 <https://github.com/torvalds/linux/blob/master/drivers/pci/pci.h>
  - CUDA 12.0 헤더 `driver_types.h`의 `cudaDeviceProp` 주석(이 PC에 설치된 것) — `multiProcessorCount` · `maxThreadsPerMultiProcessor` · `memoryBusWidth` · `l2CacheSize`의 뜻
- 실험 목록(i7-13700HX · RTX 4060 Laptop · 드라이버 595.99.02 · nvcc 12.0.140 `-O2` · gcc 13.3 · Linux 7.0.0-44, 2026-12-23, load average 9–13)
  - 1. `gpuinfo.cu` — 장치 속성과 통합 메모리 속성 읽기
  - 2. `oom.cu` — 1 GiB씩 `cudaMalloc`, 2회. `nvidia-smi`의 `memory.total` · `memory.reserved`와 견줌
  - 3. `transfer.cu` — 1 GiB를 여섯 가지 길로 5번씩, 3회. 복사 중과 쉴 때의 `pcie.link.gen.gpucurrent`. 복사 종류마다 5초씩 되풀이하며 `utilization.gpu` · `utilization.memory` 표본 6개, 2회
  - 3절의 HMM 확인 — `malloc`으로 잡은 `int` 1,048,576개를 커널이 더해 맞는 합을 냄
  - 4. `matvec.cu` — 1 GiB 행렬 × 벡터 B개(1 · 2 · 4 · 8 · 16 · 32), 3회
  - 5. `cpumv.c` — 같은 곱을 OpenMP 스레드 1 · 4 · 8 · 16 · 24개로, 3회
  - 6. `loop.cu` — B=1 · B=32를 5초씩 되풀이하며 `nvidia-smi` 표본 6개
  - 7. `gpu_budget.js` — Node 18.19.1, 결정적 계산
  - 돌리지 않은 것: 실제 LLM의 토큰 속도, 통합 메모리를 넘치게 잡을 때의 동작, 층을 CPU와 GPU에 나눠 실을 때의 속도, 여러 GPU. 문서의 설명과 위 실험으로 대신했다
