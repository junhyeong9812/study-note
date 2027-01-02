# 로드맵의 새 주제 — architecture 기록

새 주제를 쓸 때마다 절 하나를 덧붙인다. 기존 글은 고치지 않았고, 넣으면 좋은 링크는 "넣을 링크"에만 적었다.

## 24-gpu-architecture-and-memory — GPU의 구조와 메모리 (2026-12-23)

### 범위

GPU의 하드웨어 쪽이다. 칩의 면적을 어디에 쓰나(CPU와의 설계 목표 차이), GPU 안의 계층(SM · 온칩 메모리 · L2 · 전역 메모리), 호스트 메모리와 장치 메모리가 따로라는 것과 넘쳤을 때의 동작, 둘 사이의 길(PCIe 링크 · 고정 메모리), 메모리 대역폭과 디코드의 속도 상한, `nvidia-smi`의 칸 읽기. 기준 문서는 CUDA Programming Guide v13.5(2026-12-23에 연 판)다.

파일: `1-question.md`(질문 10) · `2-summary.md`(457줄) · `3-answer.md` · `4-study.md`(절 7 · 통합 Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 4.4절의 21 뒤에 줄을 더하고 생성기로 `cs/architecture/README.md`를 다시 만들었다(줄의 요지 끝에 "읽는 자리: 21 뒤, 22 앞"). 커리큘럼 4절 머리의 "권장 학습 순서" 줄은 고치지 않았다 — 읽는 차례는 경로 설정의 몫이다.

### 이미 있어 뺀 것과 가리킨 글

| 뺀 것 | 가리킨 글 |
|---|---|
| 워프 · SIMT · warp divergence · coalescing의 정의와 실험 | `architecture/21-simd-and-gpu` 4절 — 여기서는 SM이 워프를 올리는 자리라는 것만 |
| DMA의 정의 | `architecture/15-io-devices-interrupts-dma` — 고정 메모리가 필요한 까닭에서 가리킴 |
| 메모리 계층 · 지역성 · 캐시 구조 | `architecture/11` · `12` |
| 지연과 처리량의 구분 | `architecture/13` 5절 |
| 프리필 · 디코드 · KV 캐시의 정의, 가중치와 KV 캐시의 메모리 셈, 동시 요청 상한 | `ai-engineering/08` — 여기서는 "걸음마다 가중치를 읽는다"는 하드웨어 쪽만 |
| 배칭의 스케줄링(연속 배칭 · 프리필과 디코드의 분리) | `ai-engineering/09` |
| 지연 지표(TTFT · TPOT · goodput) | `ai-engineering/10` |
| 양자화 · 모델 형식 · 등급 고르기 | 같은 묶음의 새 주제 `ai-engineering/27` — 이 브랜치에는 없어 링크 없이 이름만 적었다 |
| 층을 CPU와 GPU에 나눠 싣는 운영 · 런타임의 설정 | 같은 묶음의 새 주제 `ai-engineering/28` — 위와 같음 |
| 가상 주소 공간 · 스왑 | `os/09` · `os/12` |

`playground/cse/11` · `17`의 GPU 절은 "코어가 많다 · 분기에 약하다 · 복사가 병목일 수 있다"를 몇 줄로 적은 개관이라 겹침으로 보지 않았다. 텐서 코어 · 혼합 정밀도 · 여러 GPU와 NVLink · 학습 쪽의 메모리(활성값 · 기울기) · GPU 가상화(MIG)는 범위 밖이라 쓰지 않았다.

### 연 출처

원문은 2026-12-23에 `curl`로 받아 글자 그대로 읽었다(PDF는 `pdftotext`).

| 출처 | 본 것 |
|---|---|
| CUDA Programming Guide v13.5 — `01-introduction/introduction.html` | §1.1.2: CPU와 GPU의 설계 목표, 트랜지스터를 어디에 쓰나, "명령 처리량과 메모리 대역폭" |
| 같은 가이드 — `01-introduction/programming-model.html` | §1.2.1 호스트 · 장치 · 커널의 정의와 SoC, §1.2.2 SM · 통합 데이터 캐시, §1.2.2.1 블록과 SM의 배정, §1.2.3.1 전역 메모리와 "GPU마다 자기 메모리", §1.2.3.3 온칩 메모리와 캐시, §1.2.3.4 통합 메모리와 각주 2(매핑 메모리) |
| 같은 가이드 — `02-basics/intro-to-cuda-cpp.html` | §2.1.3.2: `cudaMallocHost`와 "너무 많이 고정하면 성능이 떨어질 수 있다" |
| 같은 가이드 — `02-basics/understanding-memory.html` | §2.6.1 가상 주소 공간 하나, §2.6.2.1 그림 21의 판정, §2.6.2.2 완전 지원(넘치게 잡기 허용 · 옮기는 일을 줄일 것 · HMM), §2.6.3 고정 메모리, §2.6.3.1 매핑 메모리 |
| 같은 가이드 — `05-appendices/compute-capabilities.html` | 표 35: compute capability 8.9의 통합 데이터 캐시 128 KB와 공유 메모리 설정값 |
| `nvidia-smi` 매뉴얼(`docs.nvidia.com/deploy/nvidia-smi/`) · 이 PC의 `nvidia-smi --help-query-gpu` | Utilization 절의 GPU · Memory 정의, FB Memory Usage, GPU Link information("쓰지 않을 때 낮아질 수 있다"), `memory.used` · `memory.reserved`의 뜻 |
| Mark Harris, "How to Optimize Data Transfers in CUDA C/C++"(NVIDIA Developer Blog, 2012-12-04) | 지침 네 가지, pageable 전송의 임시 고정 배열, 144 GB/s 대 8 GB/s |
| Kwon 외, SOSP 2023(arXiv 2309.06180) PDF | §1 · §2.2 · §2.3 · §7.3의 해당 문단 |
| Linux 커널 `drivers/pci/pci.h`(`master`) | `PCIE_SPEED2MBS_ENC` 매크로의 세대별 값 |
| CUDA 12.0 헤더 `driver_types.h`(이 PC에 설치된 것) | `cudaDeviceProp` 칸의 주석 |

받아 두었지만 글에 쓰지 않은 것: 가이드의 `cuda-platform` · `writing-cuda-kernels` · `unified-memory` · `multi-gpu-systems` 쪽, Shazeer 2019(arXiv 1911.02150) 초록(`ai-engineering/08`이 이미 인용한다), 커널 `Documentation/ABI/testing/sysfs-bus-pci`(링크 속도 칸의 설명이 없었다). PCI-SIG의 FAQ는 403으로 열지 못해 링크 속도의 근거를 커널 소스로 대신했다.

### 돌린 실험

이 PC(i7-13700HX · RTX 4060 Laptop · 드라이버 595.99.02 · `nvcc` 12.0.140 · gcc 13.3 · Linux 7.0.0-44)에서 저장소 밖 임시 자리에서 돌렸다. 다른 작업이 함께 돌던 때라(load average 9–13) 시간 값은 범위로 적었다. 21편을 쓸 때는 이 PC의 드라이버가 올라오지 않아 GPU 실험을 못 했는데, 지금은 `nvidia-smi`와 CUDA 프로그램이 돈다.

1. `gpuinfo.cu` — 장치 속성(SM 24 · SM당 스레드 1,536 · L2 32 MiB · 전역 메모리 8,186,822,656바이트)과 통합 메모리 속성 세 개.
2. `oom.cu` — 1 GiB씩 `cudaMalloc`: 여덟째에서 오류 2. 3회(셋째는 끝의 두 줄만 봄). `nvidia-smi`의 8,188 MiB = 7,807 + `memory.reserved` 381.
3. `transfer.cu` — 1 GiB를 여섯 가지 길로 5번씩 3회. 쉴 때의 현재 링크 세대 1, 복사 중 4. 출처 대조 때 복사 종류마다 5초씩 되풀이하며 사용률 표본 6개를 2회 더 읽었고, `malloc`으로 잡은 배열을 커널이 읽는지(HMM) 확인했다.
4. `matvec.cu` — 1 GiB 행렬 × 벡터 1 · 2 · 4 · 8 · 16 · 32개, 3회.
5. `cpumv.c` — 같은 곱을 OpenMP 스레드 1 · 4 · 8 · 16 · 24개로 3회.
6. `loop.cu` — B=1 · B=32를 5초씩 되풀이하며 `nvidia-smi` 표본 6개씩(B=1은 2회).
7. `gpu_budget.js` — Node 18.19.1의 결정적 계산.

글의 출력 블록은 원출력 그대로다. 실험 6의 블록만 프로그램 출력 한 줄과 `nvidia-smi` 표본의 범위를 함께 옮겨 적었다(라벨에 그렇게 적었다). `matvec.cu`를 16 MiB 행렬로도 돌렸지만 커널을 띄우는 고정 시간이 섞여 글에 쓰지 않았다.

돌리지 못한 것: 실제 LLM의 토큰 속도(런타임과 모델을 받지 않았다) · 통합 메모리를 넘치게 잡을 때의 동작(화면이 같은 GPU를 쓴다) · 층을 CPU와 GPU에 나눠 실을 때의 속도 · 여러 GPU. 글의 실험 목록에 "돌리지 않은 것"으로 밝혔다.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 "관련 주제·근거"에 한 줄씩 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/architecture/21-simd-and-gpu/2-summary.md` | "관련 주제·근거"의 후속 | `[24-gpu-architecture-and-memory](../24-gpu-architecture-and-memory/2-summary.md) — GPU의 구조 · 장치 메모리 · 호스트와 주고받는 비용` |
| 같은 파일 | "적용" 3절의 "GPU 메모리로 옮기는 시간이 … `[?]`" 줄 | 같은 링크 — 이 PC에서 잰 전송 속도(실험 3)가 그 `[?]`의 근거가 된다(설명을 고치는 일은 검증 작업의 몫) |
| `cs/architecture/11-memory-hierarchy-and-locality/2-summary.md` · `cs/architecture/15-io-devices-interrupts-dma/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — 메모리 대역폭 / DMA와 고정 메모리 |
| `cs/architecture/22-arch-symptom-index/2-summary.md` | 21편의 증상 줄 아래 | 증상 "GPU 사용률 100%인데 처리량이 낮음" · "시스템 메모리는 넉넉한데 out of memory" → 24편 |
| `cs/ai-engineering/08-kv-cache-and-inference-memory/2-summary.md` · `09-inference-serving-and-batching/2-summary.md` | "관련 주제·근거"의 선행 | `[architecture/24-gpu-architecture-and-memory](../../architecture/24-gpu-architecture-and-memory/2-summary.md) — 장치 메모리와 메모리 대역폭` |
| 새 주제 `cs/ai-engineering/27-quantization-and-model-formats` · `28-local-model-serving-operations`(다른 브랜치) | "관련 주제·근거"의 연결 — 지금은 `architecture/21`만 가리킨다 | 같은 링크. 두 브랜치가 모두 병합된 뒤에는 24편 본문의 "양자화 편(27) · 로컬 서빙 운영 편(28)"에도 링크를 걸 수 있다 |

### 확인하지 못한 것

- 고정 메모리 전송(6.4–6.9 GiB/s)이 링크의 계산상 상한(14.67 GiB/s)의 절반에 못 미친 원인. 글에 "확인하지 못했다"고 적었다.
- pageable 전송이 느린 것이 CPU 복사 때문이라는 것은 해석이다(두 단계의 시간을 따로 재지 않았다).
- "걸음마다 가중치 전체를 한 번 읽는다"는 Kwon 외 §2.2 · §2.3과 실험 4에 기댄 해석이다. 실제 모델에서 잰 값이 아니다.
- 실험 2에서 시작할 때 쓰이던 165 MiB의 내역(쉴 때의 64 MiB 밖의 몫)은 해석으로 적었다.
- 가이드 표 33의 compute capability 8.9 열(SM당 워프 · 스레드 수)은 받은 글에서 열을 가려 읽기 어려워 쓰지 않고 장치 속성 값을 썼다.
- 다른 GPU · 다른 드라이버에서의 값. 수치는 모두 이 PC 한 대의 것이다.
- 커널 없이 복사만 해도 `utilization.gpu`가 오르는 까닭. 매뉴얼은 커널이 실행 중이던 시간의 비율이라고만 적는다.
- "프레임워크는 CUDA 오류를 자기 메시지로 감싸 보인다"는 근거를 달지 않은 문장이라 글에서 지웠다.

### 출처 대조 (2026-12-23)

정리 글의 사실 문장 약 130개를 새로 받은 원문(CUDA 가이드 다섯 쪽 · `nvidia-smi` 매뉴얼 · 블로그 · Kwon 외 PDF · 커널 `pci.h`)과 이 PC에서 다시 돌린 실험으로 대조했다. 사실이나 표현 19곳을 고치고 근거 없는 문장 1개를 지웠으며, 정답 3곳과 단계 학습 2곳을 맞춰 고쳤다. 가장 큰 것은 "복사만 하는 동안 `utilization.gpu`는 4–7%"다. 그 표본은 복사가 아니라 버퍼를 준비하던 구간의 것이었고, 복사 구간만 재면 고정 메모리에서 100%였다. 그 밖에 GPU가 호스트 메모리에 접근하는 예외(매핑 메모리 · HMM)를 더했고, 이 글의 셈으로 올라가지 않는 7.95 GiB 예시를 6 GiB로 바꿨다. 다시 돌린 GPU 실험은 비슷한 값이었다(첫 회의 B=1만 8.03 ms로 튀었다). CPU 곱은 부하가 더 높아(load average 20–35) 24스레드에서 약 91 ms로 글의 40 ms보다 느렸다. 남은 약한 곳: 시간 값이 다른 작업과 겹친 PC 한 대의 것이라 CPU와 GPU의 "약 10배"는 부하에 따라 달라지고, 디코드의 상한은 실제 모델로 재지 않은 해석이다.

## 26-performance-counters-and-cpi — 성능 카운터와 CPI (2026-12-31)

### 범위

CPU 시간의 식(명령어 수 × CPI × 사이클 시간)과 IPC, CPI를 기본 값과 사건마다의 벌점으로 다시 쪼개는 어림(MPKI), 세는 장치(PMU · 고정 카운터와 범용 카운터 · CPUID 0AH 잎 · sysfs의 이벤트 값), 일곱 가지 기본 이벤트가 세는 것과 세지 않는 것(`cycles`와 `ref-cycles`, 은퇴한 명령어, LLC 미스), 다중화의 어림과 괄호의 퍼센트, Top-down의 네 갈래, `perf stat` 한 장을 읽는 차례와 병목을 가르는 차례. 읽는 자리는 20편 뒤, 21편 앞이다.

초안 칸의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 실험을 돌리고 출처를 연 날은 PC의 시계로 2027-01-02라 글의 실험 라벨과 "열어 확인"에는 그 날짜를 적었다.

### 이미 있어 뺀 것과 가리킨 글

- `perf_event_paranoid` 값의 뜻과 배포판의 차이, `perf`가 표본을 받는 길 — `cs/os/31-os-observability-tools`(2절)이 다룬다. 이 편은 이 PC에서 거부되는 것만 적고 가리켰다.
- 표본 추출(`perf record`)로 함수를 찾는 법, 컨테이너의 seccomp — `cs/reliability/36-profiling`. 이 편은 "세기"만 다루고 표본 추출은 뜻과 skid 한 줄만 두었다.
- 측정과 비교의 방법(되풀이 · 분포) — `cs/reliability/19-performance-measurement` · `20-performance-method-and-amdahl`. `-r`을 쓰라는 데서 가리켰다.
- AMAT — `cs/architecture/13-latency-numbers` 4절. CPI를 쪼개는 식이 같은 모양이라는 것만 적었다.
- 은퇴 · μop의 정의 — `cs/architecture/19-out-of-order-and-speculation`. 다시 정의하지 않았다.
- 분기 예측 실패의 값(정렬 대 무작위 실험) — `cs/architecture/18-pipelining-and-branch-prediction`. 이 편의 실험은 "명령어 수가 같다"는 것을 세어 확인하는 데 무게를 두었다.
- 작업 집합 크기에 따른 지연의 계단 · 프리페처 — `cs/architecture/11-memory-hierarchy-and-locality`. 그 실험의 값(포인터 추적 220–233 ns)을 견줌으로만 썼다.
- `playground/cse/11-computer-architecture`의 용어 표에 CPI · IPC가 한 줄씩 있다. 다른 갈래의 글이라 가리키지 않았다.

### 연 출처

받은 원문은 작업 자리의 `nt-src/new-074/`에 있다.

- perf_event_open(2), man7.org — `PERF_COUNT_HW_*` 이벤트 설명 일곱 줄, `perf_event_paranoid`의 값, `/sys/bus/event_source/devices/`.
- perf-stat(1), man7.org — `-e` · `-d` · `-r` · `-p` · `-M` · `--topdown`(네 갈래의 뜻과 조건), 하이브리드 절의 퍼센트 설명.
- perf-list(1), man7.org — 이벤트 수정자의 자리만 확인했다(글에는 위키의 표를 썼다).
- perf 위키 튜토리얼 <https://perfwiki.github.io/main/tutorial/> — 세기와 표본 추출, `dd` 출력 예(글의 블록은 이 출력에서 `cpu_atom`의 TopdownL1 네 줄을 줄이고 칸을 다시 맞춘 것 — 줄마다 글자 대조), 수정자 `u` · `k`, 다중화의 식, `<not counted>`의 예, skid, `cycles`와 쉼.
- perf 위키 "Top-down analysis" <https://perfwiki.github.io/main/top-down-analysis/> — 1단계 네 갈래, `-M TopdownL1`, `_group`.
- Linux 커널 소스(master, GitHub raw) — `tools/perf/Documentation/topdown.txt`, `tools/perf/Documentation/intel-hybrid.txt`, `tools/perf/util/stat-shadow.c`(글에 쓰지 않음), `arch/x86/include/asm/perf_event.h`(`cpuid10_*`), `arch/x86/events/intel/core.c`(`intel_perfmon_event_map` · `intel_arch_events_map`), `tools/perf/pmu-events/arch/x86/alderlake/adl-metrics.json`(지표의 식과 설명), `Documentation/ABI/testing/sysfs-bus-event_source-devices-events`, `Documentation/admin-guide/perf-security.rst`(글에 쓰지 않음).
- Gregg, "CPU Utilization is Wrong"(2017-05-09) — 사용률의 뜻, 출력 예의 수, 4-wide와 19.5%, IPC 1.0의 어림과 유래, 가상 환경, 코어를 늘려 온 것과 메모리. `perf Examples` 쪽도 받았지만 글에 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

환경: i7-13700HX · Linux 7.0.0-44 · gcc 13.3 · Node 18.19.1, load average 3.3–3.8. 코드는 작업 자리의 `nt-tmp/new-074/`에 있다.

1. `pmuinfo.c` — CPUID 0AH 잎을 CPU 0과 CPU 16에 고정해 읽음(판 5 · 범용 6 · 고정 3 · 폭 48비트 · 일곱 이벤트 모두 있음). sysfs의 `cpu_core` · `cpu_atom` 이벤트 값과 `cpus` · `type` · `format`.
2. `icount.c` — `ptrace`로 함수 입구에 중단점을 두고 한 걸음씩 실행시켜 명령어 수를 셈. `gather` 5,000,007개(두 데이터), `cond` 6,500,371개(두 데이터), n = 1,000,000. 걸음 하나에 약 8.5–8.7 µs.
3. `work.c` — 여섯 가지 일을 n = 16,777,216으로 세 번씩 3회(`taskset -c 4`). 출력은 `timing.txt`에 남겼다(줄 끝의 `khz_after=`는 셸이 덧붙인 것이라 글의 블록에서는 뺐다).
4. `perfstat_calc.js` — 인용한 출력의 수로 IPC · CPI · 미스율 · MPKI 계산.
5. `perf stat -e instructions,cycles true` — `perf_event_paranoid` 4에서 거부되는 것을 확인.

돌리지 못한 것: `perf stat`으로 센 값 전부(IPC · 미스 수 · Top-down). 권한 설정을 바꾸려면 sudo가 필요해 하지 않았고 위키와 Gregg의 출력 예로 대신했다. 실험 3의 코어 사이클은 읽을 수 없어 TSC 틱으로 적었다. 실행 직후에 읽은 `scaling_cur_freq`는 실행마다 0.8–3.4 GHz로 흩어져 코어 사이클의 어림에 쓰지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/architecture/18-pipelining-and-branch-prediction/2-summary.md` | "적용" 2절의 5번(`perf stat -e branches,branch-misses` … `[?]`) | `[26-performance-counters-and-cpi](../26-performance-counters-and-cpi/2-summary.md) — 카운터가 세는 것과 읽는 차례`(그 `[?]`의 근거가 된다 — 설명을 고치는 일은 검증 작업의 몫) |
| 같은 파일 · `cs/architecture/12-cache-organization/2-summary.md` · `19-out-of-order-and-speculation/2-summary.md` · `20-multicore-and-numa/2-summary.md` · `11-memory-hierarchy-and-locality/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — 시간으로 해석한 것을 카운터로 확인하는 법 |
| `cs/architecture/13-latency-numbers/2-summary.md` | 4절 AMAT 아래나 "관련 주제·근거" | 같은 링크 — CPI를 쪼개는 같은 모양의 식 |
| `cs/architecture/22-arch-symptom-index/2-summary.md` | 증상 줄 | 증상 "CPU 사용률은 100%인데 처리량이 낮다" · "CPU 시간이 늘었는데 코드가 더 도는지 느려진 것인지 모른다" → 26편 |
| `cs/os/31-os-observability-tools/2-summary.md` · `cs/os/10-paging-and-tlb/2-summary.md` | "관련 주제·근거"의 연결 | `[architecture/26-performance-counters-and-cpi](../../architecture/26-performance-counters-and-cpi/2-summary.md) — 하드웨어 이벤트와 IPC` |
| `cs/reliability/36-profiling/2-summary.md` · `20-performance-method-and-amdahl/2-summary.md` | "관련 주제·근거"의 선행 | 같은 링크(경로는 `../../architecture/…`) — 표본을 뜨기 전에 어느 이벤트인지 정한다 |

### 확인하지 못한 것

- P&H의 장 번호. 책을 열지 못해 글에 `[?]`로 두었다. 식은 단위의 항등식으로 적었다.
- Top-down의 원 논문(Yasin 2014)과 Intel 최적화 설명서의 부록은 열지 않았다. 갈래의 뜻은 커널 소스의 지표 설명과 perf-stat(1)에서 옮겼다.
- `rand-big`이 느린 까닭의 내역(캐시 미스와 TLB 미스의 몫), `br-random`의 예측 실패율. 카운터 없이는 가를 수 없어 글에 한계로 적었다.
- "독립인 미스는 겹쳐 기다린다"는 11편의 값(다른 날 · 다른 클록 상태)과 견준 해석이다. "Top-down은 겹친 미스를 두 번 세지 않는다"도 해석으로 표시했다.
- `<not supported>` · `<not counted>`의 정확한 조건. 출처에는 출력 예만 있어 "그 줄의 수를 얻지 못했다는 표시"까지만 적었다.
- 가상 머신에서 카운터가 어떻게 보이는지는 Gregg의 한 문단에만 기댔다.

### 출처 대조 (2026-12-31)

정리 글의 사실 문장 약 120개를 새로 받은 원문(perf_event_open(2) · perf-stat(1) · perf 위키 두 쪽 · 커널 소스 여섯 파일 · Gregg 2017)과 이 PC에서 다시 돌린 실험 넷으로 대조했다. 정리 글 9곳, 질문 2곳, 정답 1곳, 단계 학습 1곳을 고쳤다. 가장 큰 것은 카운터의 상한이다. CPUID가 알려 주는 범용 6 · 고정 3을 이 PC의 상한으로 적었지만, 커널의 부팅 로그에서는 P 코어가 범용 8 · 고정 4, E 코어가 범용 6 · 고정 3이고 NMI 감시가 하나를 쓴다. 그다음은 `dd` 출력의 `cpu_atom` 줄에 붙은 6.97%다. 하이브리드 CPU에서는 그 종류의 코어에서 돈 시간의 몫이 퍼센트에 들어가므로 다중화만의 표시로 읽을 수 없다. 7번 질문은 그 줄 대신 Gregg의 75.01% 줄을 쓰게 바꿨다. 그 밖에 `ref-cycles`의 sysfs 값이 커널의 표와 맞는다는 말, `perf stat`이 시작과 끝의 값을 뺀다는 말(근거가 없어 `-I`의 설명으로 바꿈), 4번 질문에서 `idx`가 8 KiB 배열을 넘어가게 읽히던 조건을 바로잡았다. 명령어 수(5,000,007 · 6,500,371)와 CPUID · sysfs의 값 · 비율 계산은 그대로 나왔다. 시간은 `seq-small`이 더 빨라 배수가 글의 19–24배보다 큰 28–30배였고, 그 폭을 글에 적었다. 한 걸음 실행은 넷을 함께 돌려 명령어 하나에 약 9.8–10.3 µs였다. 남은 약한 곳: `perf stat`으로 직접 센 값이 없고, 실험 3에서 느려진 까닭이 캐시인지 TLB인지는 가르지 못했다. P&H는 열지 못해 `[?]`로 남아 있다.

## 27-power-frequency-and-thermal — 전력 · 주파수 · 열 (2026-12-31)

### 범위

전력의 식(동적 전력 C · f · V²와 정적 전력), 전압 · 주파수 조절(DVFS)과 P-state, 리눅스 `CPUFreq`의 세 층과 거버너, `intel_pstate`의 능동 모드 · HWP · EPP, 터보 P-state의 세 성질, 유휴 상태(C-state)의 목표 체류 시간과 빠져나오는 지연 · 유휴 거버너 · PM QoS, 쉬다가 오는 일이 느리게 도는 까닭, thermal zone · trip point · 열 스로틀링의 흔적 · RAPL의 제약, 천천히 하기와 빨리 끝내고 쉬기의 에너지 셈, 벤치마크를 재기 전에 읽고 고정할 것. 읽는 자리는 20편 뒤다.

파일: `1-question.md`(질문 10) · `2-summary.md`(461줄) · `3-answer.md` · `4-study.md`(절 8 · 통합 Q9 · Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 4.4절의 26 뒤에 줄을 더하고 생성기로 `cs/architecture/README.md`를 다시 만들었다.

초안 칸의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 실험을 돌리고 출처를 연 날은 PC의 시계로 2027-01-02라 글의 실험 라벨과 "열어 확인"에는 그 날짜를 적었다(26편과 같은 처리).

### 이미 있어 뺀 것과 가리킨 글

- 클록 · 주기 · 셋업 시간, 이 PC의 클록이 800 MHz–5 GHz를 오간다는 관찰 — `cs/architecture/08-sequential-logic-clock`(동작·원리의 클록 절 · 적용 3절)이 몇 줄로 다룬다. 다시 정의하지 않고 "그 관찰의 까닭"에서 시작했다. P-state가 주파수와 전압의 짝이라는 한 줄도 거기 있다.
- CPU 시간의 세 항, `cycles`와 `ref-cycles`의 차이 — `cs/architecture/26-performance-counters-and-cpi`. 이 편은 셋째 항만 다루고 카운터로 가르는 법은 가리켰다.
- SMT 형제가 나눠 쓰는 것, P 코어와 E 코어 — `cs/architecture/20-multicore-and-numa`. 실험 2의 24 스레드 줄에서 가리켰다.
- 워밍업 · 포크 · 통계 처리(JMH) — `cs/reliability/38-microbenchmarking`. 되풀이와 분포로 견주기 — `cs/reliability/19-performance-measurement`. 이 편은 하드웨어 쪽의 흔들림만 다뤘다.
- 꼬리 지연 — `cs/reliability/34-tail-latency-and-stragglers`. 스케줄러의 사용률(PELT의 내용) — `cs/os/08-cpu-scheduling`. 이름만 적고 가리켰다.
- `playground/` · `languages/`에는 DVFS · 거버너 · C-state를 다룬 글이 없었다(낱말 검색).

범위 밖이라 쓰지 않은 것: AVX 명령어에 따른 주파수 내림, ARM의 big.LITTLE와 에너지 인지 스케줄링(EAS), AMD의 `amd-pstate`, 데이터센터의 전력 상한 운영, 메모리 · 디스크 · GPU의 전력 관리, 시스템 절전(S-state).

### 연 출처

받은 원문은 작업 자리의 `nt-src/new-075/`에 있다. 커널 문서와 소스는 GitHub raw의 `master`다.

- Linux 커널 `Documentation/admin-guide/pm/cpufreq.rst` — P-state의 뜻과 맞바꿈, 세 층, 정책 속성(`scaling_cur_freq` · `cpuinfo_*`), 일반 거버너(`performance` · `powersave` · `schedutil`의 식 · `ondemand`), "Frequency Boost Support"(하드웨어가 정한다 · 스위치를 두는 까닭 넷).
- `Documentation/admin-guide/pm/intel_pstate.rst` — 능동 · 수동 모드, HWP와 두 알고리즘, EPP, "Turbo P-states Support" 전체, `no_turbo` · `base_frequency`, 능동 모드의 `scaling_cur_freq`.
- `Documentation/admin-guide/pm/cpuidle.rst` — 유휴 상태 · 논리 CPU의 계층 · 유휴 루프 · 두 매개변수 · 거버너가 아는 것 · 거버너 넷 · sysfs 속성(`above` · `time`의 한계) · PM QoS.
- `Documentation/admin-guide/pm/intel_idle.rst` — `MWAIT` 힌트와 C-state라는 이름.
- `Documentation/driver-api/thermal/sysfs-api.rst` · `Documentation/ABI/testing/sysfs-class-thermal` — thermal zone과 cooling device, trip point의 종류, `temp`의 단위, "Critical Events".
- `Documentation/driver-api/thermal/cpu-idle-cooling.rst` — 전력의 식, 정적 누설, idle injection.
- `drivers/thermal/intel/therm_throt.c` — 로그의 글, `_thermal_state`의 주석(`count` · `max_time_ms` · `total_time_ms`), sysfs 속성 이름.
- `Documentation/power/powercap/powercap.rst` · `drivers/powercap/powercap_sys.c` — RAPL의 구역과 제약, `energy_uj`의 권한.
- `tools/power/x86/turbostat/turbostat.8` — 칸의 뜻.
- Le Sueur · Heiser, HotPower 2010(USENIX PDF, `pdftotext`) — 식 (1), 표 1, 4 · 5 · 6절.
- LLVM "Benchmarking tips"(llvm.org) · Google Benchmark `docs/reducing_variance.md`(GitHub raw).

받아 두었지만 글에 쓰지 않은 것: `Documentation/scheduler/schedutil.rst` · `intel_epb.rst` · `intel-speed-select.rst` · `cpu-cooling-api.rst` · `x86_pkg_temperature_thermal.rst` · `Documentation/ABI/testing/sysfs-devices-system-cpu`(`thermal_throttle` 횟수 칸의 설명을 찾지 못해 소스의 주석을 썼다). ACPI 명세 6.5의 8 · 11장은 403으로 열지 못했다. P-state · C-state · trip point의 뜻은 커널 문서로 대신했다.

### 돌린 실험과 돌리지 못한 것

환경: i7-13700HX 노트북 · Linux 7.0.0-44 · gcc 13.3 · Node 18.19.1, 전원 연결, load average 3–7(실험 5 직후에는 더 높았다). 코드와 출력은 작업 자리의 `nt-tmp/new-075/`에 있다.

1. sysfs 읽기 — `cpufreq/*`(CPU 0 · 16) · `intel_pstate/*` · `cpuidle/state*` · thermal zone · `thermal_throttle/*` · `powercap/*`.
2. `cores.c` — 스레드 1 · 2 · 4 · 8 · 16 · 24개를 10초씩, 3회(`cores.out`). 되풀이당 시간이 회마다 거의 같았다(1.833–1.839 ns 등). 셋째 회의 24 스레드 줄만 CPU 4가 3.238 ns로 튀었다.
3. `idle.sh` — CPU 14, 3회(`idle.out`). 부팅 뒤 쌓인 `usage` · `above`.
4. `ramp.c` — 요약 10회(`ramp10.out`) · 단위마다 찍은 3회(`ramp.out`). `burst.c` — 3회(`burst.out`).
5. `cores.c` — 24 스레드 100초, 1회(`sustained.out`).
6. `dvfs_energy.js` — 결정적 계산(`dvfs_energy.out`).

돌리지 못한 것: 거버너 · EPP · `no_turbo` · 유휴 지연 상한(`/dev/cpu_dma_latency`)을 바꿔 가며 견주기(모두 root), 패키지 전력 · 에너지(`energy_uj` · `turbostat` — root), 하드웨어의 유휴 체류 카운터, 열 스로틀링을 일부러 일으키기. 글의 실험 목록에 밝혔다.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/architecture/08-sequential-logic-clock/2-summary.md` | "적용" 3절 "클록을 관찰한다"의 끝(주파수 변화를 먼저 의심한다는 줄 아래) · "관련 주제·근거"의 후속 | `[27-power-frequency-and-thermal](../27-power-frequency-and-thermal/2-summary.md) — 주파수를 누가 무엇을 보고 정하나, 터보 · 유휴 상태 · 스로틀링` |
| `cs/architecture/18-pipelining-and-branch-prediction/2-summary.md` | 실험의 "측정 조건: CPU 주파수 관리자 `powersave` …" 줄 · "관련 주제·근거" | 같은 링크 — `intel_pstate`의 `powersave`가 뜻하는 것 |
| `cs/architecture/20-multicore-and-numa/2-summary.md` | "적용" 2절 "스레드 수를 정한다" · "관련 주제·근거"의 후속 | 같은 링크 — 코어를 다 쓰면 스레드 하나가 느려지는 또 하나의 까닭(터보) |
| `cs/architecture/26-performance-counters-and-cpi/2-summary.md` | "적용" 2절의 표 "둘 다 그대로인데 시간이 늘어남" 줄 · "관련 주제·근거"의 연결 | 같은 링크 — 사이클 시간이 움직이는 까닭 |
| `cs/architecture/22-arch-symptom-index/2-summary.md` | 증상 줄 | 증상 "벤치마크 값이 회마다 다르다" · "한참 돌리면 느려진다" · "한가할 때 요청 하나가 느리다" → 27편 |
| `cs/reliability/38-microbenchmarking/2-summary.md` · `19-performance-measurement/2-summary.md` | "관련 주제·근거"의 선행 | `[architecture/27-power-frequency-and-thermal](../../architecture/27-power-frequency-and-thermal/2-summary.md) — 하드웨어 쪽의 흔들림(주파수 · 터보 · 열)` |
| `cs/reliability/34-tail-latency-and-stragglers/2-summary.md` | 변동의 원인 목록 아래 | 같은 링크 — 유휴에서 깨어나는 지연과 낮은 동작점 |
| `cs/os/08-cpu-scheduling/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크(경로는 `../../architecture/…`) — 스케줄러의 사용률이 주파수 선택에 쓰인다 |

### 확인하지 못한 것

- 이 PC에서 스레드 하나가 `cpuinfo_max_freq`(4.8 GHz)에 가지 않은 까닭, 24 스레드가 2–2.8 GHz에 머문 까닭. 전력 상한으로 보인다고 해석으로 적었다. MSR과 `energy_uj`를 읽을 권한이 없었다.
- RAPL의 `long_term` 상한이 두 인터페이스에서 다르게 읽혔다(`intel-rapl:0` 200 W · `intel-rapl-mmio:0` 55 W). 어느 쪽이 걸리는지 모른다.
- 실험 4에서 느려진 몫이 동작점인지 다른 것(같은 코어의 SMT 형제 · 다른 작업)인지는 가르지 못했다. 쉬는 시간만 바꿨다는 것과 커널 문서의 기제에 기댄 해석이다.
- 실험 3의 유휴 시간은 커널이 잰 값이다. 하드웨어가 실제로 든 상태는 모른다.
- `thermal_throttle`의 횟수가 무엇을 한 번으로 세는지(인터럽트마다인지)는 소스의 주석 "running count for thermal or power threshold interrupts"까지만 확인했다.
- "창이 긴 낮은 상한과 창이 짧은 높은 상한이 함께 있으면 잠깐은 높게, 오래는 낮게"는 powercap 문서의 제약 설명에 기댄 해석이다. Intel 설명서(SDM)는 열지 않았다.
- 실험 6의 정적 전력 몫은 예시다. 정적 전력이 전압과 무관하다고 둔 모델이다.
- 다른 CPU · 데스크톱 · 서버에서의 값. 수치는 모두 이 노트북 한 대, 다른 작업이 함께 돌던 때의 것이다.
- 실험 2 · 4에서 명령어 수와 CPI가 그대로였다는 것. 카운터를 읽을 권한이 없어 일의 모양(레지스터만 쓰는 되풀이)에서 끌어낸 해석으로 적었다.

### 출처 대조 (2026-12-31)

정리 글의 사실 문장 약 130개를 새로 받은 원문(커널 문서 여섯 · ABI 문서 · 커널 소스 둘 · turbostat 매뉴얼 · Le Sueur · Heiser 2010 · LLVM · Google Benchmark 문서)과 이 PC의 sysfs, 다시 돌린 실험으로 대조했다. 정리 글 25곳(덧붙인 조건 포함), 질문 2곳, 정답 6곳, 단계 학습 4곳을 고쳤다. 가장 큰 것은 둘이다. 첫째, 열 스로틀링이 커널 로그에 남는다고 적었지만 `therm_throt.c`는 뜨거운 상태가 이어지고 평균 온도가 더 오를 때만 찍는다. 이 PC도 횟수는 61,080번인데 같은 부팅의 로그에는 그 글이 없었다. 둘째, 논문의 "2009년 플랫폼에서는 DVFS가 에너지를 늘린다"는 유휴 전력을 0으로 둔 셈이고, 유휴 에너지를 더하면 가장 낮은 주파수가 가장 적게 쓴다고 뒤집히는데 정답 글이 이것을 빼고 근거로 들었다. 그 밖에 터보가 올리는 코어("한둘"이 아니라 하나 이상), `peak_power`에는 시간 창이 없다는 것, EPP가 깊은 유휴를 막는다는 말, 실험 2의 셋째 회에서 튄 24 스레드 값과 load average, 실험 4의 배수(2.3–3.9배), 다른 질문을 가리키던 6번 질문을 바로잡았다. 실험 2(스레드 1 · 2 · 4 · 8개, 8초씩 2회)와 실험 3 · 6은 글과 같은 값이 나왔다. 실험 4는 느리게 시작한 것이 열 번 가운데 세 번(글은 여섯 번), 100 ms 간격의 배수가 약 2.5배(글은 2.6–3.1배)라 글에 덧붙였다. 24 스레드 100초(실험 5)는 다시 돌리지 않고 남은 출력과 대조했다. 남은 약한 곳: 주파수를 붙잡은 것이 전력 상한인지는 확인하지 못했고, 수치는 다른 작업이 함께 돌던 노트북 한 대의 것이다.

## 28-memory-errors-and-ecc — 메모리 오류와 ECC (2026-12-31)

### 범위

DRAM 셀과 리프레시, 메모리 오류의 원인(소프트 오류 · 하드 오류)과 현장 조사의 빈도, ECC 메모리의 자리(데이터 64비트 + 검사 8비트 · 메모리 컨트롤러)와 CE · UE, 운영체제의 처리(machine check · hwpoison · `SIGBUS` · 페이지 빼기), 스크러빙, rowhammer(원인 · 권한 상승 · ECC와 TRR의 한계), 메모리 오류가 조용한 손상이 되는 네 길과 검사합을 계산하는 자리. 읽는 자리는 12편 뒤다.

파일: `1-question.md`(질문 10) · `2-summary.md`(460줄) · `3-answer.md` · `4-study.md`(절 8 · 통합 Q10 · 새 질문 없음) · `metadata.md`. 영역 목록은 `curriculum.md` 4.4절의 27 뒤에 줄을 더하고 생성기로 `cs/architecture/README.md`를 다시 만들었다.

초안 칸의 날짜는 이 작업의 기준일(2026-12-31)로 적었다. 실험을 돌리고 출처를 연 날은 PC의 시계로 2027-01-02라 글의 실험 라벨과 "열어 확인"에는 그 날짜를 적었다(26 · 27편과 같은 처리).

### 이미 있어 뺀 것과 가리킨 글

- 해밍 거리 · 최소 거리 · 해밍(7,4) · SECDED의 정의와 (8,4) 부호의 1 · 2비트 전수 실험 — `cs/math/14-information-theory-basics` 4절이 깊게 다룬다. 부호를 다시 정의하지 않고 가리켰다. 이 편의 부호 실험은 메모리의 폭(72,64)으로 3 · 4비트 오류의 결과만 더했다(그 글이 다루지 않은 부분).
- 디스크 쪽의 조용한 손상 · 검사합을 두는 자리 · 디스크 스크러빙 · "그 층 아래의 손상만 잡는다" — `cs/os/33-data-integrity-checksums`. 이 편은 메모리 쪽(검사합 계산의 앞과 뒤)만 다루고 가리켰다.
- rowhammer 때문에 pagemap의 물리 페이지 번호를 가린다는 한 줄 — `cs/os/10-paging-and-tlb`. 가리켰다.
- crash 모델 밖의 손상(비트 뒤집힘)을 고장 모델의 어디에 두나 — `cs/distributed/02-system-and-failure-models`. 후속으로 가리켰다.
- 파일 끝 너머의 mmap 접근이 내는 `SIGBUS` — `cs/os/14-mmap-and-page-cache`. 장애 3에서 가르는 법으로 가리켰다.
- `languages/` · `playground/`에는 ECC · rowhammer · EDAC를 다룬 글이 없었다(낱말 검색. `languages/ts`에서 걸린 것은 다른 낱말의 일부였다).

범위 밖이라 쓰지 않은 것: CPU 캐시 · 레지스터의 오류와 CPU 자체의 조용한 계산 오류, DDR5의 칩 안 ECC와 오류 검사 · 스크럽(ECS), chipkill의 부호 구조, 메모리 미러링 · 예비(sparing) · PPR, GPU 메모리의 ECC, 저장 장치 안의 ECC(os/33이 한 줄), rowhammer의 공격 기법 세부(Half-Double · 브라우저 · 원격), Hsiao 부호.

### 연 출처

받은 원문은 작업 자리의 `nt-src/new-076/`에 있다. 커널 문서와 소스는 GitHub raw의 `master`다.

- Kim 외, ISCA 2014(PDF, `pdftotext`) — 초록, 1절(129개 가운데 110개 · 2012 · 2013년 모듈 전부), 2.1–2.4절(칩 · 랭크 · 모듈, 셀 = 커패시터 + 접근 트랜지스터, wordline · bitline, 64 ms · 8,192번 · 7.8 µs), 3–4절(원인, 코드 1a · 1b), 6.3절과 표 5, 8.1절(ECC의 12.5% · 리프레시 1.4–4.5% → 11.0–35.0%), 8.2절(PARA). 처음 받으려던 주소는 시간 초과라 공저자의 ETH 쪽 사본을 받았다.
- Schroeder · Pinheiro · Weber, SIGMETRICS 2009(PDF, `pdftotext`) — 초록, 1절(정의 · 소프트와 하드), 2.1절(SECDED · chipkill · 스크러버 · 45분에 1 GB), 2.2절(기간과 메모리 종류), 3.1 · 3.2절, 4.2절, 7절의 결론 1 · 5 · 7.
- Seaborn · Dullien, Project Zero 블로그 2015(HTML에서 글만 뽑음) — 개요, 코드의 설명(같은 뱅크 · 다른 행), double-sided, 실험 결과(ECC 없는 노트북), TRR · MAC의 언급, BIOS 갱신 전후(5분 안쪽 → 약 40분).
- Frigo 외, IEEE S&P 2020 TRRespass(PDF, `pdftotext`) — 초록과 1절만.
- Linux 커널 `Documentation/admin-guide/RAS/main.rst` — RAS의 뜻, 오류의 네 갈래, `dmidecode`의 두 예, "ECC memory" 절과 각주, EDAC의 목적.
- `Documentation/ABI/testing/sysfs-devices-edac` — `ce_count` · `ue_count` · `seconds_since_reset` · `reset_counters` · `sdram_scrub_rate` · `dimm_ce_count` · `dimm_label`.
- `Documentation/mm/hwpoison.rst` · `mm/memory-failure.c`(로그의 글 · `action_name` · `pr_fmt`) · `Documentation/admin-guide/sysctl/vm.rst`(`memory_failure_early_kill` · `memory_failure_recovery`).
- `Documentation/arch/x86/x86_64/machinecheck.rst` · `Documentation/edac/scrub.rst`(들머리) · `Documentation/ABI/testing/sysfs-memory-page-offline` · `Documentation/filesystems/proc.rst`(`HardwareCorrupted` · `EarlyMemtestBad`).
- 이 PC의 매뉴얼 페이지 sigaction(2)(`BUS_MCEERR_AR` · `BUS_MCEERR_AO`) · madvise(2)(`MADV_HWPOISON`).
- OpenZFS 문서 `docs/Performance and Tuning/Hardware.rst`의 "ECC Memory" 절(GitHub raw).

받아 두었지만 글에 쓰지 않은 것: `Documentation/driver-api/edac.rst` · `Documentation/edac/memory_repair.rst`. 열지 못한 것: rasdaemon의 README(404 — 글에서 이 도구를 말하지 않았다), Sridharan 외 ASPLOS 2015(403 — 쓰지 않았다), JEDEC 규격(열지 않음).

### 돌린 실험과 돌리지 못한 것

환경: i7-13700HX 노트북 · Linux 7.0.0-44 · OpenJDK 21.0.5 Temurin. 코드와 출력은 작업 자리의 `nt-tmp/new-076/`에 있다.

1. `FlipEffect.java` — `long` · `double` · 문자열 · 주소 값의 한 비트 뒤집기(글에는 앞의 셋만). 결정적.
2. `Secded72.java` — 확장 해밍 (72,64)에 1 · 2 · 3 · 4비트 오류의 모든 자리 조합. 3비트의 76.0%가 잘못된 정정, 4비트의 약 1.1%가 보고 없음. 결정적. 이 부호는 실험용으로 짠 것이고 실제 컨트롤러의 부호와 비율이 다를 수 있다고 글에 적었다.
3. `readpc.sh` — `edac/mc` 항목 0개 · `HardwareCorrupted` 0 kB · `memory_failure_recovery` 1 · `memory_failure_early_kill` 0.
4. `Scrub.java` — 단어 2^27개 · 오류 200,000개 · 주기 다섯 가지 · 씨앗 다섯. 오류의 빈도는 예시다. 지우지 않을 때의 평균 148.4는 n² ÷ 2m ≈ 149와 맞는다.
5. `ChecksumOrder.java` — CRC-32 계산의 앞과 뒤. 결정적.

돌리지 못한 것: rowhammer 시험(하드웨어를 일부러 오동작시키고 이 PC의 데이터를 망가뜨릴 수 있다), `MADV_HWPOISON` · `dmidecode` · 페이지 빼기(root), EDAC 횟수 읽기(이 PC에 `mc0`가 없다), 진짜 메모리 오류의 관찰. 글의 실험 목록에 밝혔다. 실험 1 · 2 · 4 · 5는 하드웨어의 동작을 프로그램으로 흉내 낸 것이다.

### 넣을 링크

기존 글은 고치지 않았다. 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋다.

| 넣을 파일 | 자리 | 줄 |
|---|---|---|
| `cs/architecture/12-cache-organization/2-summary.md` | "관련 주제·근거"의 후속 | `[28-memory-errors-and-ecc](../28-memory-errors-and-ecc/2-summary.md) — DRAM에서 읽은 값이 쓴 값과 다를 때(ECC · CE와 UE · rowhammer)` |
| `cs/architecture/11-memory-hierarchy-and-locality/2-summary.md` | "관련 주제·근거"의 후속 | 같은 링크 — DRAM 셀과 리프레시 |
| `cs/math/14-information-theory-basics/2-summary.md` | 4절의 "서버 ECC 메모리가 쓰는 계열이다" 줄 · "쓰이는 자료구조·알고리즘"의 해밍 부호 줄 · "관련 주제·근거"의 후속 | `[architecture/28-memory-errors-and-ecc](../../architecture/28-memory-errors-and-ecc/2-summary.md) — 부호가 하드웨어의 어디에 놓이나, (72,64)에서 3 · 4비트 오류의 결과` |
| `cs/math/16-math-symptom-index/2-summary.md` | "정정 부호가 있는데 값이 조용히 틀림" 줄 | 같은 링크(경로는 `../../architecture/…`) |
| `cs/os/33-data-integrity-checksums/2-summary.md` | "끝에서 끝까지" 절의 "메모리 · 네트워크 · 앱 버그로 이미 틀린 값을 쓰면" 줄 · "관련 주제·근거"의 선행 | 같은 링크 — 검사합 계산 앞의 메모리 손상 |
| `cs/os/10-paging-and-tlb/2-summary.md` | pagemap의 PFN을 가린다는 줄(Rowhammer) | 같은 링크 — rowhammer의 원인과 막는 길 |
| `cs/distributed/02-system-and-failure-models/2-summary.md` | 장애 시나리오의 "비트 뒤집힘 · 펌웨어 버그는 crash 모델 바깥이다" 줄 | 같은 링크 — 비트 뒤집힘이 어디서 오나 |
| `cs/architecture/22-arch-symptom-index/2-summary.md` | 증상 줄 | 증상 "검사합은 맞는데 값이 틀리다" · "프로세스가 `SIGBUS`(hardware memory corruption)" · "한 기계에서만 무작위로 죽는다" → 28편 |
| `cs/security/32-container-and-sandbox-isolation/2-summary.md` | "관련 주제·근거"의 연결 | 같은 링크 — 같은 물리 기계를 나눠 쓸 때의 rowhammer |

### 확인하지 못한 것

- 이 PC의 메모리가 ECC가 아닌지. `edac/mc`에 항목이 없다는 것까지만 봤다(`dmidecode`는 root). 글에도 확정하지 못한다고 적었다.
- 실제 메모리 컨트롤러가 쓰는 부호 행렬과, 그 부호에서 3 · 4비트 오류가 잘못 고쳐지는 비율. 실험 2의 비율은 내가 짠 확장 해밍 부호의 것이다.
- Schroeder 외의 "1.7–2.3%"는 그림 4 왼쪽을 가리키는 본문 문장의 값이다(그림의 축은 글로 뽑히지 않았다). 같은 논문의 결론 2가 "한 달에 0.1–2.3%"라고 적어 기간이 한 달임을 확인했고 글에 함께 적었다.
- DDR4 · DDR5 세대의 현장 오류율. 글의 빈도는 2006–2008년 장비의 것이다.
- TRR의 동작 세부와 DDR5의 보호 장치. TRRespass는 초록과 1절만 읽었다. JEDEC 규격은 열지 않았다.
- "ECC가 있으면 rowhammer 때 CE가 몰려서 날 수 있다"는 해석이다(글에 해석으로 표시).
- 64 ms · 8,192번의 리프레시는 Kim 외가 DDR3 규격을 인용한 것을 옮겼다. 규격 자체는 보지 않았다.
- hwpoison 문서의 머리말은 2009년에 쓴 글이다. 로그의 글과 `action_name`은 `master`의 소스로 확인했지만, 이 PC(Linux 7.0)에서 실제 UE가 났을 때의 로그는 보지 못했다. 질문 6의 로그는 소스의 꼴로 지은 예다.

### 출처 대조 (2026-12-31)

정리 글의 사실 문장 약 130개를 새로 받은 원문(Kim 외 2014 · Schroeder 외 2009 · TRRespass · Project Zero의 글 · 커널 문서와 ABI 문서 여덟 · `mm/memory-failure.c` · sigaction(2) · OpenZFS 문서)과 이 PC에서 다시 돌린 실험 다섯으로 대조했다. 정리 글 14곳, 질문 2곳, 정답 5곳, 단계 학습 2곳을 고쳤다. 가장 큰 것은 `mc0`가 없는 것을 "보고해 줄 장치가 없다"로 읽은 대목이다. ECC가 있어도 EDAC 드라이버가 붙지 않으면 같은 모습이므로, 모듈의 폭으로 가른다고 고치고 정답 10번의 "첫째 길 위에 있다"에도 조건을 달았다. 그다음은 정답 5번의 "대개 넷째 자리를 가리킨다"다. 3비트 오류의 신드롬은 바뀐 셋 가운데 하나일 수 없으므로 넷째 자리이거나 단어 밖이다. 그 밖에 UE 확률의 배수(27배에서 400배 넘게)와 그 기간(한 달), 12.5%가 72 대 64 폭의 값이라는 조건, 모듈의 폭에 드러나지 않는 DDR5의 칩 안 정정(ECS), 페이지 빼기의 쓰임의 근거(소스의 주석), OpenZFS가 나눈 네 결과 가운데 빠진 메타데이터, CE가 반드시 UE의 예고는 아니라는 RAS 문서의 말을 더했다. 7번 질문은 물음 안에 (가)와 (나)의 비율이 적혀 있어 고쳤고, 9번 질문에는 코드가 쓰는 레코드를 넣었다. 실험 1 · 2 · 4 · 5의 출력은 글자까지 같았고 실험 3도 같은 값이었다. 남은 약한 곳: 현장의 빈도는 2006–2008년 한 회사의 것이고, 3 · 4비트 오류의 비율은 실험용 부호의 것이며, 실제 UE의 커널 로그와 rowhammer는 이 PC에서 보지 못했다.
