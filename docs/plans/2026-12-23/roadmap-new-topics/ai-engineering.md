# 로드맵의 새 주제 — ai-engineering 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 27-quantization-and-model-formats — 양자화와 모델 파일 형식 (2026-12-23)

### 범위

- 가중치당 비트와 크기의 식, 스케일 × 정수로 줄이고 되돌리기, 블록마다의 스케일(`Q4_K` 4.5 bpw의 셈), 등급 이름이 섞음이라는 것(`Q4_K_M`), GGUF의 파일 구조와 safetensors · pickle과의 대비, 손실을 perplexity · KL · 같은 1위로 재기, GPU 서빙 쪽의 GPTQ · AWQ · FP8(W · A 표기), VRAM에 맞는 등급 고르기.
- 읽는 자리는 08 뒤, 09 앞이다. 폴더 번호는 27이라 커리큘럼에는 새 소절 "22.7 로컬 모델 운영"을 더해 그 아래에 줄을 두었다(요지 칸에 읽는 자리를 적음). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 양자화 · quantiz · GGUF · llama.cpp · ollama · fp8 · 반정밀을 찾았다. 모델 양자화를 다룬 곳은 `ai-engineering/24`의 QLoRA 대목(한 줄 정의 · NF4 · 이중 양자화)뿐이었다. 깊게 다뤄진 글은 없어 주제 전체를 썼다.
- QLoRA · NF4는 다시 쓰지 않고 24편을 가리켰다.
- 다시 정의하지 않고 가리킨 것: 부동소수의 구조(`architecture/03`) · perplexity와 교차 엔트로피 = 엔트로피 + KL(`ai-engineering/03`) · KL과 깁스 부등식(`math/14`) · KV 캐시 크기 식과 프리필 · 디코드(`ai-engineering/08`) · `mmap`(`os/14`) · 정렬과 바이트 순서(`architecture/06`) · 역직렬화의 위험(`security/23`).
- 로컬 서버를 굴리는 설정(문맥 길이 · GPU에 올릴 층 수 등)은 다음 주제(28)의 몫이라 쓰지 않았다. Ollama는 "가져오기에서 양자화하지 않는다"는 한 줄만 적었다.
- 목록의 선수 `architecture/24-gpu-architecture-and-memory`는 아직 없는 주제라 링크하지 않고, 있는 글 `architecture/21-simd-and-gpu`를 가리켰다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- llama.cpp `tools/quantize/README.md`(master `5c9cd370`) — 양자화의 설명, 옵션, 크기 예(8B 32.1 GB → 4.9 GB), Llama-3.1-8B의 bpw · 크기 · 속도 표. <https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md>
- llama.cpp `tools/perplexity/README.md` — perplexity · KL의 쓰임과 단서, LLaMA 3 8B 표, LLaMA 2 대 3 비교 표. <https://github.com/ggml-org/llama.cpp/blob/master/tools/perplexity/README.md>
- llama.cpp PR #1684 "k-quants"(GitHub API로 본문) — type-0 · type-1, 슈퍼블록 구조와 bpw, 등급별 섞음. <https://github.com/ggml-org/llama.cpp/pull/1684>
- llama.cpp `ggml/src/ggml-common.h` · `ggml/include/ggml.h` — 블록 구조체의 크기, `enum ggml_type`의 번호.
- GGUF 명세 `docs/gguf.md`(ggml 저장소) — 목표, 구조체, 정렬, `general.file_type`, 표준 키. <https://github.com/ggml-org/ggml/blob/master/docs/gguf.md>
- safetensors README — "Format" · 형식 비교. <https://github.com/huggingface/safetensors> · Hugging Face Hub 문서 "GGUF"(hub-docs 저장소의 원문). <https://huggingface.co/docs/hub/gguf>
- vLLM 문서 — "Quantization" · "FP8 W8A8" · "INT4 W4A16" · "AutoAWQ" · "Quantized KV Cache" · "GGUF". <https://docs.vllm.ai/en/latest/features/quantization/>
- Ollama 문서 "Importing a model". <https://docs.ollama.com/import>
- Python 3.12 `struct` 문서 — `e` 형식(binary16). <https://docs.python.org/3.12/library/struct.html>
- arXiv 초록 넷(본문은 열지 않았다) — GPTQ 2210.17323 · AWQ 2306.00978 · FP8 2209.05433 · Jacob 외 1712.05877.

### 돌린 실험과 돌리지 못한 것

Python 3.12.3 · Linux x86_64 · 표준 라이브러리만, 2026-12-23.

- A. `quant_error.py` — 비트 수(8 – 2)와 스케일의 범위(텐서 하나 · 블록 32개)에 따른 상대 RMS 오차, 큰 값 하나의 영향, fp16 왕복. seed 27.
- B. `gguf_head.py` — 공개 저장소 `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF`(커밋 `bf5b95e9`)의 `Q4_K_M` 파일에서 앞 16 MiB만 HTTP Range로 받아 머리 · 메타데이터 · 텐서 목록을 읽었다. 구조체 크기로 센 전체 바이트가 저장소가 알려 준 파일 크기와 같았고, 평균 bpw가 llama.cpp 문서의 표와 같았다.
- C. `quant_kl.py` — 장난감 출력층의 비트별 PPL · KL · 같은 1위. seed 27, 두 번 돌려 출력이 같음.
- D. `vram_fit.py` — 8 GiB(예시)에서 등급별 가중치 크기와 들어가는 문맥 토큰 수.
- 돌리지 못한 것: llama.cpp · Ollama · vLLM으로 실제 모델을 올려 메모리와 속도를 재는 일, `llama-quantize` · `llama-perplexity`의 실행. 이 값들은 문서의 표를 인용했고 글에 출처를 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/08-kv-cache-and-inference-memory/2-summary.md` — "관련 주제·근거"의 "후속·연결" 목록에 `[27편](../27-quantization-and-model-formats/2-summary.md) — 가중치의 원소 바이트를 줄이는 양자화와 등급 고르기`. 본문 "적용 2"의 "원소 바이트는 KV 캐시의 실제 자료형으로" 줄도 이 주제와 닿는다.
- `cs/ai-engineering/24-fine-tuning-vs-rag-decision/2-summary.md` — QLoRA 대목의 *양자화* 정의 줄 끝에 `정의와 등급은 [27편](../27-quantization-and-model-formats/2-summary.md)`. 정의의 단일 출처를 이 주제로 옮기는 일은 그 글의 설명을 고치는 것이라 검증 작업의 몫이다.
- `cs/ai-engineering/09-inference-serving-and-batching/2-summary.md` — "관련 주제·근거"의 선행 목록에 27편.
- `cs/ai-engineering/03-cross-entropy-and-perplexity/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[27편] — 양자화 손실을 ΔPPL · KL로 재기`.
- `cs/architecture/03-floating-point-ieee754/2-summary.md` — "관련 주제·근거"의 후속 목록에 `ai-engineering/27 — 반정밀도와 정수 양자화`.

### 확인하지 못한 것

- 논문 넷은 초록만 열었다. GPTQ · AWQ의 알고리즘 세부와 FP8의 비트 배치 밖의 내용은 쓰지 않았다.
- llama.cpp 문서의 Llama-3.1-8B 속도 표는 측정 장비가 적혀 있지 않다. "생성은 가중치가 작을수록 빠르고 프롬프트 처리는 반대"의 까닭은 08편에 비춘 해석이라고 글에 밝혔다.
- 등급별 섞음의 정의는 2023년 PR의 것이다. 지금의 코드가 같은 규칙인지는 소스에서 따로 확인하지 않았고, 실제 파일 하나(실험 B)의 텐서 분포가 그 정의와 맞는 것만 확인했다.
- 실험 B의 파일은 제3자가 양자화해 올린 것이다. imatrix를 썼는지는 머리에서 확인하지 않았다.
- vLLM의 폴백 경고 문구와 `VLLM_STRICT_QUANT_SCHEME`은 문서로만 확인했다(실행하지 않음).
- bfloat16의 비트 배치는 출처를 열지 못해 쓰지 않았다.
