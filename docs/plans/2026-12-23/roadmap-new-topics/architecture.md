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
