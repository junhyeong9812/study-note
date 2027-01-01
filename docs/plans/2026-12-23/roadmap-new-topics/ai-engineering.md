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

### 출처 대조

2026-12-23에 다른 워커가 출처를 새로 받아 정리 글 · 정답 · 단계 학습의 사실 문장 약 110개(수치 · 판 · 이름 · 기본값 · 인용 · 코드 예 · 실험 출력)를 대조했다. 받은 것: llama.cpp의 quantize · perplexity README와 `ggml-common.h` · `ggml.h`(master `b580dc11` — 글이 적은 `5c9cd370` 뒤의 판이지만 인용한 대목과 표의 값은 같다), PR #1684 본문(GitHub API), GGUF 명세, safetensors README, Hugging Face Hub "GGUF", vLLM 문서(Quantization · FP8 W8A8 · INT4 W4A16 · Quantized KV Cache · GGUF · Kernel Backends — 저장소의 원문), Ollama "Importing a model", Python 3.12 `struct` 문서, arXiv 초록 넷. 실험 A · C · D는 같은 스크립트를 Python 3.12.3에서 다시 돌려 출력이 글자까지 같았고(C는 두 번 돌려 같음), 실험 B는 같은 커밋의 파일 앞 16 MiB를 새로 받아 읽어 같은 출력과 Hub API의 파일 크기(4,920,739,232바이트)를 다시 얻었으며 `Q6_K` 33개가 `attn_v` 16 · `ffn_down` 16 · `output.weight`인 것도 텐서 이름으로 확인했다. 고친 것은 셋이다(파일로는 다섯 곳). ① 6절 "8비트와 6비트는 perplexity가 소수 둘째 자리에서 달라진다" — 8비트의 ΔPPL은 0.0027이라 셋째 자리에서 달라진다. 표의 ΔPPL을 그대로 적는 문장으로 바꿨다. ② `--pure`를 "모든 텐서를 같은 형식으로"라 적었으나 지금의 quantize README는 양자화하는 텐서에 같은 형식을 요청할 뿐 모든 텐서를 양자화하지는 않는다고 적는다 — 그 단서를 더했다. ③ 장애 5 · 정답 9 · 단계 학습 Q9의 "시작 로그의 커널 표" — vLLM 문서는 선택된 커널(클래스)을 시작할 때 로그에 적는다고만 하고 표라고 하지 않는다. "선택된 커널"로 고치고 근거로 "Kernel Backends"를 더했다. 남은 약한 곳: "두 방법(GPTQ · AWQ) 모두 표본 자료가 필요하다"는 AWQ 초록(calibration set)과 vLLM INT4 W4A16 절차(GPTQ 알고리즘에 표본 자료)에 기대고 GPTQ 초록에는 그 말이 없다. 정답 9의 "8.9 이상의 GPU에서만"은 문서가 NVIDIA GPU에 대해 적은 것이다. 겹침과 어긋남은 찾지 못했다(양자화의 정의는 24편과 같은 뜻이고, 교차 엔트로피 = 엔트로피 + KL은 03편 2절을 가리킨다).

## 28-local-model-serving-operations — 로컬 모델 서버 운영 (2026-12-23)

### 범위

- 로컬 런타임 셋(llama.cpp의 `llama-server` · Ollama · vLLM)을 띄울 때 정하는 값: 문맥 길이의 세 수와 런타임별 기본값, 넘친 프롬프트를 거절하는 서버와 앞을 버리는 서버, 생성 도중 문맥이 찼을 때의 중단 사유와 문맥 밀기, 병렬 슬롯과 문맥 · 메모리의 곱, 적재 · 유지 · 내림과 첫 요청의 지연, GPU와 CPU에 나눠 싣기, 채팅 템플릿, OpenAI 호환 API의 범위.
- 읽는 자리는 09 뒤, 10 앞이다. 폴더 번호는 28이라 커리큘럼의 "22.7 로컬 모델 운영" 소절에 27 다음 줄로 두고 요지 칸에 읽는 자리를 적었다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 ollama · llama.cpp · llama-server · num_ctx · keep_alive · 채팅 템플릿 · chat template · n_gpu_layers · OpenAI 호환을 찾았다. 걸린 글은 앞 주제 27편뿐이었다(GGUF 메타데이터의 `tokenizer.chat_template` 한 줄 · Ollama 가져오기 한 줄). 깊게 다뤄진 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: KV 캐시 크기 식과 동시 요청 수의 상한(`ai-engineering/08`) · 연속 배칭 · 페이지드 KV · 선점(`ai-engineering/09`) · 중단 사유 · 타임아웃 층위 · 재시도(`ai-engineering/11`) · 토큰 수 세기와 대화 기록 누적(`ai-engineering/04`) · 콜드 스타트의 구간과 예열(`reliability/42`) · 대기열 한도와 거절(`reliability/12`) · `mmap`과 페이지 캐시(`os/14`) · 등급 고르기와 `가중치 + KV + 여유`(`ai-engineering/27`).
- 지연을 재는 법(TTFT 등)은 10편의 몫이라 쓰지 않았다. 양자화 등급은 27편을 가리켰다.
- 목록의 선수 `architecture/24-gpu-architecture-and-memory`는 아직 없는 주제라 링크하지 않고, 있는 글 `architecture/21-simd-and-gpu`를 가리켰다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- llama.cpp `tools/server/README.md`(master `b580dc11`) — 기능 목록, 옵션 표, `/health` · `/props` · `/apply-template`, `context_length`의 설명, Responses의 중단 사유, "Sleeping on Idle". <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md>
- Ollama 문서(`main` `4594b8af`의 `docs/`) — `faq.mdx` · `context-length.mdx` · `api/openai-compatibility.mdx` · `api/errors.mdx` · `modelfile.mdx` · `template.mdx` · `api.md`. <https://docs.ollama.com/faq>
- Ollama 소스(같은 커밋) — `server/prompt.go`(`chatPrompt`) · `server/routes.go`(`truncate` · `shift`의 기본) · `api/types.go` · `envconfig/config.go`.
- vLLM 문서와 소스(`main` `e39b6b51`) — `docs/serving/online_serving/openai_compatible_server.md` · `docs/serving/online_serving/README.md`("Chat Template") · `docs/configuration/optimization.md` · `docs/configuration/conserving_memory.md` · `vllm/config/model.py` · `vllm/config/cache.py` · `vllm/config/scheduler.py` · `vllm/renderers/params.py`. <https://docs.vllm.ai/en/latest/>
- Hugging Face Transformers 문서 "Chat templates"(저장소의 `docs/source/en/chat_templating.md`). <https://huggingface.co/docs/transformers/chat_templating>

### 돌린 실험과 돌리지 못한 것

llama.cpp 릴리스 b13638(`cbe12fcef`)의 ubuntu x64 CPU 빌드와 공개 모델 파일 SmolLM2 135M Instruct `Q4_K_M`(`bartowski/SmolLM2-135M-Instruct-GGUF` 커밋 `09816acd`, 105,454,432바이트)을 저장소 밖에 받아 `-ngl 0 --threads 4`로 돌렸다. 구동 스크립트는 Python 3.12.7 표준 라이브러리만 쓴 `serve_lab.py`다.

- A · A′. 문맥 256토큰에서 긴 프롬프트의 400, 문맥이 찬 요청의 `finish_reason`, `--context-shift`. 두 번 돌려 출력이 같았다.
- A″. Ollama `chatPrompt`의 자르기 고리를 Python으로 옮겨, 이 서버의 템플릿과 토크나이저로 토큰을 세며 14개 메시지 대화에서 버려지는 메시지를 셌다. Ollama를 돌린 것이 아니라고 글에 밝혔다.
- B. `-c 1024`에서 슬롯 옵션 네 가지의 `n_ctx_slot`과 361토큰 요청의 결과.
- C. `--sleep-idle-seconds 2`에서 `/health`의 변화와 첫 요청의 시간. 세 번 돌린 범위를 적었고 블록에는 첫 번째 실행의 출력을 실었다.
- D. 같은 `messages`를 템플릿 설정 넷으로 푼 프롬프트와 응답.
- 돌리지 못한 것: Ollama와 vLLM의 실행(설치하지 않음), GPU에 나눠 싣기(GPU 빌드를 쓰지 않음), 수 GB 모델의 적재 시간. 이 대목은 문서와 소스를 인용했다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/09-inference-serving-and-batching/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[28편](../28-local-model-serving-operations/2-summary.md) — 로컬 서버를 띄울 때의 손잡이(문맥 · 슬롯 · 유지 시간 · 템플릿)`.
- `cs/ai-engineering/10-inference-latency-metrics/2-summary.md` — "관련 주제·근거"의 선행 목록에 28편(첫 요청의 적재 지연).
- `cs/ai-engineering/25-ai-symptom-index/2-summary.md` — "응답이 잘림" 줄과 "첫 토큰이 늦음" 줄의 leaf 목록에 28편(조용한 절단 · 모델 내림). 증상 지도의 칸을 고치는 일이라 검증 작업의 몫이다.
- `cs/ai-engineering/27-quantization-and-model-formats/2-summary.md` — "관련 주제·근거"의 후속 목록에 28편. 본문 "받은 파일에서 확인할 것"의 `tokenizer.chat_template` 줄도 이 주제의 7절과 닿는다.
- `cs/ai-engineering/04-tokenization-and-token-cost/2-summary.md` — 장애 "대화 기록 누적으로 문맥 창 초과"에 `로컬 서버는 오류 없이 앞을 버릴 수 있다 — [28편]`.
- `cs/reliability/42-cold-start-and-scale-from-zero/2-summary.md` — "관련 주제·근거"의 후속 목록에 `ai-engineering/28 — 모델 적재와 유지 시간`.

### 확인하지 못한 것

- Ollama의 조용한 자르기는 소스(`server/prompt.go` · `server/routes.go`)로만 확인했다. Ollama를 실제로 돌려 응답을 보지 않았다. `truncate: false`를 줬을 때 넘친 요청이 어떤 오류로 돌아오는지도 보지 않았다. MLX 백엔드에서는 `truncate`가 거짓으로 바뀌는 분기가 있는데 글에는 적지 않았다.
- Ollama 문서의 기본 문맥 값이 문서마다 다르다(FAQ 4096 · "Context length" VRAM별 · Modelfile 2048). 어느 것이 지금의 동작인지는 실행으로 확인하지 않았고 글에 셋을 모두 적었다.
- `llama-server`의 `--chat-template llama2`가 Jinja가 켜진 채로는 글자 `llama2`로 읽히고 `chatml`은 이름으로 읽힌 까닭을 소스에서 확인하지 않았다. 이 빌드에서 본 동작으로만 적었다.
- `-np`의 자동이 슬롯 4개인 것은 이 빌드 · 이 장치에서 본 값이다. 자동이 무엇에 따라 정해지는지는 확인하지 않았다.
- vLLM의 문맥 초과 오류는 소스(오류 문구와 400으로 바꾸는 처리기)로만 확인했고 실행하지 않았다. 쉬면 모델을 내리는 손잡이는 연 문서에서 찾지 못했다고 적었다(없다는 확인은 아니다).
- 받지 않는 OpenAI 요청 칸을 보냈을 때 Ollama가 오류를 내는지 무시하는지는 문서에 없어 확인하지 못했다.
- "문맥을 늘리면 GPU에 올릴 수 있는 층이 준다"와 "응답의 프롬프트 토큰 수가 내가 센 값보다 작으면 서버가 줄인 것이다"는 문서의 동작을 이은 해석이라고 글에 밝혔다.
- 실험 C의 시간은 105 MB 모델이 페이지 캐시에 있을 때의 값이다. 큰 모델의 적재 시간은 Ollama API 문서의 응답 예(6.3초)를 인용했다.

### 출처 대조

2026-12-23에 다른 워커가 출처를 새로 받아 정리 글 · 정답 · 단계 학습의 사실 문장 약 120개(기본값 · 옵션 이름 · 수치 · 인용 · 코드 예 · 실험 출력)를 대조했다. 받은 것: llama.cpp `tools/server/README.md`(master — 글이 적은 `b580dc11`과 같은 바이트 수), Ollama 문서 `faq.mdx` · `context-length.mdx` · `api/openai-compatibility.mdx` · `api/errors.mdx` · `modelfile.mdx` · `template.mdx` · `api.md`와 소스 `server/prompt.go` · `server/routes.go` · `api/types.go` · `envconfig/config.go`(main), vLLM 문서 넷과 `vllm/config/model.py` · `vllm/config/scheduler.py` · `vllm/renderers/params.py` · `vllm/exceptions.py` · `vllm/entrypoints/serve/exception_handling/error_response.py`(main), Hugging Face "Chat templates". 실행 파일과 모델은 릴리스 b13638의 sha256(GitHub 릴리스의 digest)과 Hub API의 파일 크기 · LFS sha256 · 커밋 `09816acd`로 같은 것임을 확인하고 같은 스크립트를 다시 돌렸다. 실험 A · A′ · A″ · B · D는 출력이 글자까지 같았다. 실험 C는 세 번 돌려 `/health` 503 → 200, 잠든 뒤 `/health` 200 · 그 뒤에도 `is_sleeping=True`, 로그 네 줄이 같았고 시간은 깨어 있을 때 166 – 406 ms · 잠든 뒤 첫 요청 726 – 964 ms로 글의 범위보다 짧았다(차이는 약 0.4 – 0.8초 — 장치의 부하에 따라 달라지는 값이다). 고친 것은 넷이다(파일로는 다섯 곳). ① 해결하는 문제의 "다른 서버는 같은 요청을 400으로 거절한다(실험 A)" — 실험 A는 361토큰 프롬프트였지 324토큰 대화가 아니다. "문맥을 넘는 요청"으로 고쳤다(그 대화를 `-c 256`에 보내 보니 400 · `n_prompt_tokens` 324였다). ② 3절 그림이 vLLM을 "HTTP 400"에 두었으나 본문과 기록은 상태 코드를 확인하지 않았다고 적었다 — 소스에서 `VLLMValidationError`가 400 `BadRequestError`로 바뀌는 처리기를 찾아 근거로 더했다. ③ 정답 8의 단서 3과 장애 4의 대처가 `GET /props`가 "모델이 실제로 받는 문자열"을 보여 준다고 적었다 — `/props`의 `chat_template`은 템플릿이고 문자열은 `/apply-template`이 보여 준다. 둘을 갈라 적었다. ④ 4절의 server README 인용 "할당한 `--ctx-size`를 `--parallel`로 나눈 것"에 원문의 "padded"와 학습된 상한을 더했다. 남은 약한 곳: server README는 `/props`의 `chat_template`을 "모델의 원래 Jinja2 템플릿"이라 적는데, 이 빌드에서 `--chat-template chatml`을 주자 바꾼 템플릿이 나왔다(`--no-jinja --chat-template llama2`면 글자 `llama2`) — 글은 "서버가 쓰는 템플릿"이라 적은 채 두었다. 슬롯 문맥 인용의 출처 대목은 라우터 모드의 `/models` 설명이다. 실험 C의 시간은 장치 부하에 따라 달라 범위는 참고 값이다. 겹침과 어긋남은 찾지 못했다(KV 크기 식은 08편, 선점은 09편, 중단 사유 · 타임아웃은 11편, 예열 · readiness는 reliability/42를 가리키고 다시 정의하지 않는다).

## 29-context-engineering-and-agent-memory — 문맥 관리와 에이전트의 기억 (2026-12-23)

### 범위

- 문맥을 예산으로 보기: 창에 세는 것과 캐시된 접두, 딱딱한 한도(창)와 무른 한도(context rot), 덜어내는 자리 넷(들어오기 전 · 들어온 뒤 · 문맥 밖 · 따로 떼기), 도구 출력의 상한과 잘림 안내, 필요할 때 불러오기, 오래된 도구 결과 지우기와 프리픽스 캐시의 맞바꿈, 컴팩션(요약에 남길 것 · 조용한 실패), 노트와 기억 파일(클라이언트 쪽 메모리 도구 · 저장소의 책임 넷), 단기 · 장기 기억의 구분과 기억 고르기(최근성 · 중요도 · 관련도), 잊기(만료 · 갱신 · 감쇠).
- 목록은 "문맥 관리 / 기억"의 두 편으로 나눌 수 있다고 적었으나 한 편으로 썼다. 기억 쪽(7 · 8절)이 문맥 밖으로 옮기는 자리의 연장이라 따로 떼면 앞 편의 표와 실험을 다시 설명해야 했다.
- 읽는 자리는 20 뒤, 21 앞이다. 폴더 번호는 29라 커리큘럼에 새 소절 "22.8 에이전트의 문맥과 기억"을 더해 그 아래에 줄을 두었다(요지 칸에 읽는 자리를 적음). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 10개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`에서 context rot · 컴팩션 · compaction · MemGPT · 메모리 도구 · 컨텍스트 엔지니어링 · `clear_tool_uses`를 찾았다. 걸린 글은 모두 저장 엔진 · 로그의 컴팩션(LSM · Kafka 등)이었고 LLM의 문맥 관리를 다룬 글은 없었다. 주제 전체를 썼다.
- 다시 쓰지 않고 가리킨 것: 문맥 창과 토큰 세기 · 중단 사유의 처리(`ai-engineering/04`) · 접두 누적 해시와 캐시 단가(`ai-engineering/12`) · 루프와 "누적 입력이 턴 수의 제곱"(`ai-engineering/20`) · 가운데에 둔 정보를 덜 쓰는 현상 Lost in the Middle(`ai-engineering/06` 7절 — 여기서는 길이에 따른 저하만 썼다) · 호출 전에 골라 넣는 검색(`ai-engineering/15`) · 간접 인젝션(`ai-engineering/22`) · 페이징(`os/12`) · LRU(`data-structure/10`) · 큐(`data-structure/04`) · 힙(`data-structure/07`).
- `ai-engineering/04`의 장애 4 "대화 기록 누적으로 문맥 창 초과"와 닿지만 그 글은 넘침의 증상과 토큰 세기까지이고 줄이는 법은 다루지 않는다.
- 서브에이전트(여러 에이전트의 문맥 나누기)는 표의 한 줄과 인용 한 줄만 두었다. 목록의 범위 밖이다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- Anthropic, "Effective context engineering for AI agents"(2025-09-29) — 문맥과 컨텍스트 엔지니어링의 정의, context rot, 주의 예산과 n² 쌍, "기울기", 필요할 때 불러오기와 혼합 방식, 컴팩션(재현율 먼저 · 최근 파일 다섯), 구조화된 노트, 서브에이전트의 요약 크기, 과제별 고르기. <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- Anthropic, "Writing effective tools for agents — with agents"(2025-09-11) — 페이지 나누기 · 범위 · 필터 · 자르기, 25,000토큰 기본 제한, 잘린 응답의 안내, `concise` · `detailed`(72 · 206토큰). <https://www.anthropic.com/engineering/writing-tools-for-agents>
- Chroma 기술 보고서 "Context Rot"(2025-07-14) — 모델 18개, 난이도 고정, LongMemEval의 두 입력, 방해 문장, 한계 절. <https://research.trychroma.com/context-rot>
- Anthropic 문서 다섯 — "Context windows"(창에 세는 것 · 캐시 · 넘침) · "Context editing"(`clear_tool_uses_20250919`의 기본값 표 · 캐시 무효화와 `clear_at_least` · 서버에서 적용 · 저장 경고) · "Compaction overview" · "Compaction at a token threshold"(`compact_20260112` · 기본 150,000 · 최소 50,000 · `max_tokens` · 빈 요약 · 캐시 중단점 · 기본 요약 지시문) · "Memory tool"(`memory_20250818` · 명령 · 덧붙는 규약 · 보안 고려 · 여러 세션 패턴). <https://platform.claude.com/docs/en/build-with-claude/context-editing> 외
- OpenAI 문서 "Compaction" — `compact_threshold`, 암호화된 컴팩션 항목. <https://developers.openai.com/api/docs/guides/compaction>
- Packer 외, "MemGPT"(arXiv 2310.08560) 2절 · Park 외, "Generative Agents"(arXiv 2304.03442) 4.1절 — 본문은 ar5iv 변환본으로 읽었다.

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · Linux x86_64 · 단일 파일 `java ContextBudget.java` · 난수 없음, 2026-12-23. 다시 돌려 출력이 글의 블록과 줄까지 같은 것을 확인했다.

- A. 60턴 루프에 줄이는 법 아홉 가지를 걸어 끝난 턴 · 최대 문맥 · 누적 입력 · 캐시 반영 값 · 지움과 요약 횟수를 적었다. 모델은 스텁이고 토큰 크기는 예시 값이다.
- B. 같은 루프의 끝에서 사실 다섯 개가 문맥 · 노트에 남았는지.
- C. 기억 다섯 개를 관련도만으로 고를 때와 세 점수의 합으로 고를 때의 1위, 키로 덮어쓰기. 중요도 · 관련도는 예시 값이다.
- 돌리지 못한 것: 실제 모델로 문맥 길이에 따른 품질을 재는 일, 서버 쪽 문맥 편집 · 컴팩션 · 메모리 도구의 실제 호출. 이 부분은 문서와 보고서를 인용했고 글에 출처를 적었다. 실험의 "요약이 세부를 남긴다 / 버린다"는 스위치일 뿐 실제 요약의 내용을 잰 것이 아니라고 글에 밝혔다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "동작·원리" 2절의 "오래된 도구 결과를 지우는 문맥 편집이나 요약을 쓰면 이 모양이 깨진다" 줄 끝, 또는 "관련 주제·근거"의 후속 목록에 `[29편](../29-context-engineering-and-agent-memory/2-summary.md) — 이력을 줄이는 법과 캐시와의 맞바꿈`.
- `cs/ai-engineering/04-tokenization-and-token-cost/2-summary.md` — 장애 4 "대화 기록 누적으로 문맥 창 초과"의 대처 줄 끝, 또는 "관련 주제·근거"의 후속 목록에 29편.
- `cs/ai-engineering/12-prompt-and-semantic-caching/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[29편] — 이력을 지우거나 요약할 때 접두 캐시가 깨지는 값`.
- `cs/ai-engineering/06-transformer-and-attention/2-summary.md` — 7절 Lost in the Middle의 끝이나 "관련 주제·근거"에 `[29편] — 길이에 따른 저하(context rot)와 줄이는 법`.
- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — "관련 주제·근거"에 `[29편] — 기억 저장소에 남는 지시`.
- `cs/ai-engineering/25-ai-symptom-index/2-summary.md` — "에이전트 반복" · "비용 급증" 줄에 29편(역색인의 줄을 고치는 일이라 검증 작업의 몫이다).

### 확인하지 못한 것

- 논문 둘은 arXiv 원문 PDF가 아니라 ar5iv 변환본으로 읽었다. MemGPT의 70% · 100% · 50%는 논문이 "예"로 든 값이다.
- Chroma 보고서의 "모든 모델에서 뚜렷이 높았다"는 보고서의 문장("Across all models, we see significantly higher performance on focused prompts")을 옮긴 것이다. 통계 검정을 적은 문장이 아니어서 "유의하게"로 옮기지 않았다. 모델별 수치는 글에 싣지 않았다.
- Claude Code의 도구 응답 25,000토큰 기본 제한과 "요약 + 최근 파일 다섯"은 2025-09의 글이 적은 것이다. 지금의 Claude Code가 같은 값인지는 확인하지 않았다(글에 "글을 쓴 때의"라고 적었다).
- Anthropic의 문맥 편집과 컴팩션은 베타다. 기본값 · 헤더 · 모델별 동작(저장 경고가 없는 모델 등)은 2026-12-23의 문서 기준이고 바뀔 수 있다. "Compaction on demand" 쪽 문서는 열지 않아 개요 문서가 적은 것(쓸 수 있으면 이쪽을 권함)만 썼다.
- OpenAI 쪽은 "Compaction" 문서 하나만 근거로 썼다. 임계값의 기본값이나 한도는 쓰지 않았다.
- "도구 결과에 섞여 들어온 지시가 기억에 적히면 다음 세션에도 남는다" · "임계값 방식에서 한 번의 도구 결과가 남은 자리보다 크면 넘칠 수 있다" · 잊기의 세 갈래는 출처의 문장이 아니라 해석이고 글에 "해석"이라고 적었다.
- 작업이 한 번 끊겼다가 이어졌다. 정리 글과 실험은 앞서 쓰인 것을 출처 원문과 실험 재실행으로 다시 대조한 뒤 이어 썼다(고친 곳 하나 — 생성 도중 창에 닿을 때의 중단 사유가 Claude 4.5 이후 모델의 동작이라는 단서).
- 안내 없이 자른 도구 응답을 모델이 "전부"로 읽는다는 문장은 출처("Writing effective tools for agents")에 없는 추론이라 글에 "해석"으로 밝혔다(출처 대조 때 고침).

### 출처 대조

다른 모델이 2026-12-23에 원문을 새로 받아 대조했다 — Anthropic 글 둘 · Chroma 보고서 · Anthropic 문서 다섯(`.md` 판) · OpenAI 문서 · MemGPT와 Generative Agents의 ar5iv 본문. 정리 글의 사실 문장 약 100개와 질문 · 정답 · 단계 학습을 보았다. 실험 A · B · C는 JDK 21.0.5로 다시 돌려 출력이 글의 블록과 줄까지 같았고, 예산 검사 `record`도 컴파일해 세 갈래가 나오는 것을 보았다. 고친 곳은 여덟이다. 실험의 해석 넷: "딱딱한 한도는 어느 방법으로도 넘긴다"는 턴 수를 늘리면 틀려(결과 상한만 두면 70턴에서 넘침) 바로잡음, 앞에서부터 버리기가 "매 턴" 앞을 바꾸고 캐시를 "거의 다" 잃는다는 말은 세어 보니 60턴 가운데 28번이고 캐시에서 읽은 몫이 46%라 정리 글 · 정답 · 힌트 · 정답의 요소를 고침, 들머리 장면의 "원인"을 "원인 가운데 하나"로 낮춤, 손으로 준 관련도를 "글자가 더 닮았기 때문"이라고 적은 곳을 예시 값으로 밝히고 최근성이 마지막으로 읽힌 때 기준이라는 단서를 더함. 출처 쪽 넷: Chroma의 "significantly"를 "유의하게"로, "models"를 "모델군"으로 옮긴 곳, 근거 없이 단정한 "안내 없이 자르면 전부라고 읽는다"(해석으로 밝힘), 20편의 글자와 다른 따옴표, 기본 요약 지시문의 "may not be accessible"을 "볼 수 없게 된다"로 옮긴 곳. 남은 약한 곳: 논문 둘은 ar5iv 변환본으로만 읽었고, 서버 쪽 문맥 편집 · 컴팩션 · 메모리 도구는 베타 문서의 오늘 판에만 기대며 실제 호출로 확인하지 않았다.

## 30-agent-evaluation — 에이전트 평가 (2026-12-23)

### 범위

- 에이전트 평가의 부품(과제 · 시도 · 채점기 · 기록(궤적) · 결과 · 평가 하네스와 에이전트 하네스), 채점기 셋(코드 · 모델 · 사람)과 고르는 차례, 걸어온 길이 아니라 만든 것을 채점하기와 기록에서 보아야 하는 것, pass@k와 pass^k(정의 · 조합 식 추정 · 평균 성공률로는 가를 수 없음), 능력 평가와 회귀 평가(졸업 · 포화 · 회귀 묶음의 차단 규칙), 모의 사용자와 여러 턴 평가(끝난 뒤의 상태로 채점), 기록 읽기와 오류 분석(실패를 에이전트 · 과제 · 채점기 · 환경으로 가르기).
- 읽는 자리는 20 뒤이고 19가 선수다. 폴더 번호는 30이라 커리큘럼에 새 소절 "22.9 에이전트 평가"를 더해 그 아래에 줄을 두었다(요지 칸에 읽는 자리를 적음). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(417줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 하나) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`에서 pass@k · pass^k · 궤적 · trajectory · SWE-bench · τ-bench · 모의 사용자 · 에이전트 평가 · 시나리오 평가를 찾았다. 걸린 글은 물리 · 애니메이션의 궤적과 `ai-engineering/20` 6절 표의 "시나리오 평가" 한 낱말뿐이었고, 에이전트의 평가를 다룬 글은 없었다. 주제 전체를 썼다.
- 다시 쓰지 않고 가리킨 것: 점수는 표본 · 문항당 K회와 문항별 평균의 표준오차 · 판정자의 편향과 순서 교환 · 짝지은 차이의 구간과 회귀 게이트 · 보류셋(`ai-engineering/19` — 이 글에서는 "능력 평가의 올랐나는 19편의 짝지은 차이로 본다"는 한 줄과 4절의 표준오차 한 줄만) · 루프와 예산 · 멱등 키(`ai-engineering/20`) · 흔들리는 테스트(`testing/09`) · 운영 쪽 검증(`testing/19` · `ai-engineering/23`) · 검정력(`data-analysis/10`) · A/B(`data-analysis/14`) · 수치 안정성(`math/15`).
- 19편 6절의 회귀 게이트(평균 차이의 구간)와 이 글의 실험 C(과제 단위의 "하나라도 실패하면 차단")는 닿아 있다. 19편은 평균의 차이를, 이 글은 통과율이 100%에 가까운 묶음의 과제별 실패를 다뤄 겹치지 않게 했다.
- 여러 에이전트의 평가 · 조사(research) 에이전트와 컴퓨터 사용 에이전트의 평가 · 평가 도구(프레임워크)는 범위 밖이라 쓰지 않았다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- Anthropic, "Demystifying evals for AI agents"(2026-01-09) — 용어의 정의, 채점기 표 셋과 점수 합치기, 능력 평가와 회귀 평가, 코딩 · 대화형 에이전트의 예시 과제(YAML), pass@k와 pass^k, 0~8단계, CORE-Bench · METR · git 이력의 사례, 방법 여섯의 표. <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- Yao · Shinn · Razavi · Narasimhan, "τ-bench"(arXiv 2406.12045, 2024-06-17) — 초록, 1절, 3절(모의 사용자 · 과제 지시 · 보상 · pass^k의 정의와 두 추정식), 5절(pass^1과 pass^8 · 과제당 비용 · 실패 115개 가운데 40개의 분류), 6절(모의 사용자의 한계). 초록은 arXiv 쪽, 본문은 ar5iv 변환본. <https://arxiv.org/abs/2406.12045>
- Chen 외, "Evaluating Large Language Models Trained on Code"(arXiv 2107.03374 v2) — 2.1절(pass@k · n = 200 · k ≤ 100 · 식 1 · 그림 3), 부록 A(편향). 본문은 ar5iv 변환본. <https://arxiv.org/abs/2107.03374>
- Jimenez 외, "SWE-bench"(arXiv 2310.06770 v3) — 2.2절 "Evaluation metrics" 문단, 부록 표 9의 `FAIL_TO_PASS` · `PASS_TO_PASS`. 본문은 ar5iv 변환본. <https://arxiv.org/abs/2310.06770>

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · Linux x86_64 · 단일 파일 `java AgentEval.java`, 2026-12-23. 두 번 돌려 출력이 같았고 글의 블록은 그 출력을 그대로 옮긴 것이다.

- A. 과제별 참 성공률의 평균이 0.75로 같은 세 에이전트(고름 · 갈림 · 섞임)의 pass@k · pass^k — 참값, 조합 식 추정, 전체 성공률의 k제곱. 과제 20개 × 시도 10번, `java.util.Random` seed 30. 성공률은 예시 값이다.
- A2. 과제 하나(0.75)의 pass^3을 `(c/n)^3`과 `C(c,3)/C(n,3)`으로 추정할 때의 기댓값. 이항분포로 계산(난수 없음).
- B. 손으로 만든 환불 시도 여섯 개를 채점기 넷으로 채점(난수 없음). 기록은 실제 모델의 것이 아니다.
- C. 회귀 묶음 30개(과제별 0.98)의 차단 규칙 둘이 배포를 막은 비율. 반복 20000, seed 31. 0.98은 예시 값이다.
- 돌리지 못한 것: 실제 모델로 돈 에이전트, LLM 모의 사용자, 모델 채점기, τ-bench · SWE-bench 자체. 이 부분은 글과 논문을 인용했고 글의 실험 목록에 "돌리지 않은 것"으로 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[30편](../30-agent-evaluation/2-summary.md) — 응답 하나가 아니라 루프를 돈 에이전트의 채점(기록과 결과 · pass^k)`.
- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "동작·원리" 6절 표의 "시나리오 평가 + 예산·정책 테스트" 줄 아래, 또는 "관련 주제·근거"의 후속 목록에 `[30편] — 루프를 고친 뒤 나아졌는지 재는 법`.
- `cs/ai-engineering/23-llm-observability-and-cost/2-summary.md` — "품질은 그렇지 않다. 운영에서 볼 수 있는 대리 신호…" 줄의 끝이나 "관련 주제·근거"에 `[30편] — 배포 전에 재는 쪽`.
- `cs/ai-engineering/29-context-engineering-and-agent-memory/2-summary.md` — 장애 대처의 "평가 시나리오로 둔다" 줄이나 "관련 주제·근거"에 30편(같은 브랜치의 새 글이라 지금 넣을 수도 있으나 앞선 커밋을 고치지 않으려고 두었다).
- `cs/ai-engineering/25-ai-symptom-index/2-summary.md` — "평가 점수 흔들림" · "에이전트 반복" 줄에 30편(역색인의 줄을 고치는 일이라 검증 작업의 몫이다).
- `cs/testing/09-flaky-tests/2-summary.md` — "관련 주제·근거"에 `[ai-engineering/30] — 비결정적인 에이전트의 회귀 묶음과 차단 규칙`.

### 확인하지 못한 것

- 논문 셋은 arXiv 원문 PDF가 아니라 ar5iv 변환본으로 읽었다. τ-bench 5절의 "인자나 정보가 틀림" 비율은 변환본에 `5̃5%`로 깨져 있어 "약 55%"로 읽었다(출처 대조 때 PDF의 그림 5에서 33.3% + 22.2%로 확인).
- "Demystifying evals"가 전하는 남의 사례(CORE-Bench의 42% → 95%, METR의 문턱 과제, SWE-bench Verified의 점수 추이, τ2-bench의 빈틈 사례)는 그 글의 서술을 옮긴 것이고 각 원출처는 열지 않았다. 글에는 모델 이름을 빼고 "한 모델"로 적었다.
- pass@k의 처음 출처로 Chen 외가 드는 Kulal 외(2019)는 열지 않았다. 글에는 Chen 외 2.1절이 소개한 꼴로만 적었다.
- `(c/n)^k`가 pass^k를 위쪽으로 치우쳐 추정한다는 것은 출처의 문장이 아니라 실험 A2의 계산이다(Chen 외 부록 A는 pass@k 쪽의 편향을 다룬다).
- 해석으로 밝힌 곳 둘: "결과 상태로 드러나는 것은 결과로, 흔적이 남지 않는 요구만 기록에서"라는 가르는 기준, 작은 회귀는 과제별 성공률의 추세로 메운다는 말. 또 "평균의 k제곱보다 작지 않다"는 볼록 함수의 성질을 근거 링크 없이 적었다.
- τ-bench의 비용($0.38 · $0.23)과 pass^k 수치는 2024년의 모델과 가격이다. 지금의 모델에서의 값은 확인하지 않았다.
- 6절 그림의 모의 사용자 지시문은 논문의 전등 교환 예를 줄여 지은 것이고 논문의 글자 그대로가 아니다(글에 밝힘).

### 출처 대조

다른 모델이 2026-12-23에 원문을 새로 받아 대조했다 — "Demystifying evals" 전문, τ-bench의 PDF와 ar5iv 본문, Chen 외와 SWE-bench의 ar5iv 본문, 세 논문의 arXiv 쪽. 정리 글의 사실 문장 약 110개와 질문 · 정답 · 단계 학습을 보았다. 실험 넷은 JDK 21.0.5로 다시 돌려 출력이 글의 블록과 줄까지 같았고, A의 참값과 A2 · C의 계산값은 Python으로 따로 셈해 같은 값을 얻었다. 정리 글에서 고친 내용은 일곱이다. (1) n=10 · k=8에서 값을 내는 과제를 "8번 넘게"로 적은 곳을 "8번 이상"으로. (2) SWE-bench가 두 목록의 테스트를 모두 통과해야 해결로 센다는 근거를 부록 A.4의 문장으로 바꾸고, 확인하지 못한 것에서 뺌. (3) "만든 것을 채점하라"는 권고를 출처의 세기("it's often better")로 낮춤. (4) "거의 100%와 하나라도 실패하면 차단은 함께 쓸 수 없다"는 단정에 조건을 더함 — 과제 수와 성공률에 달렸고, 30개에서 잘못 막는 비율이 5% 아래이려면 과제별로 약 99.83%를 넘어야 한다. (5) 들머리의 "절반 가까이 막힌다"에 실험의 조건을 더함. (6) pass@k와 pass^k가 k에 따라 움직인다는 말과 `(c/n)^k`의 치우침에 p가 0이나 1인 경우의 단서를 더함. (7) τ-bench 실패의 셋째 유형 비율(약 19%)을 채움. 정답은 (3) · (4) · (6)에 맞춰 세 줄을 고쳤고 단계 학습은 고치지 않았다. 남은 약한 곳: 채점기와 운영 절차의 근거가 대부분 Anthropic 글 하나에 기대고, 실험은 손으로 만든 기록과 정해 둔 성공률이라 실제 에이전트 · 모의 사용자 · 모델 채점기의 동작은 확인하지 않았다.

## 43-neural-network-layers — 신경망의 층 (2026-12-23)

### 범위

- 완전 연결 층(`W·x + b`와 파라미터 수), 활성화 함수(없으면 선형 층 하나 · XOR · 포화하는 것과 하지 않는 것 · ReLU의 약점 · GELU), 보편 근사 정리가 말하는 것과 말하지 않는 것, 열화 문제와 잔차 연결(차이를 배우기 · 차원 조건 · 기울기 인자의 1), 층 정규화(식 · 배치 정규화와의 차이 · ε), 트랜스포머 블록의 조립(피드포워드 · 잔차 스트림 · 뒤 정규화와 앞 정규화), 파라미터 수 세기(부품마다의 식 · 가중치 묶기 · 버퍼)와 GPT-2 small로 한 대조. 동작 수준까지다.
- 읽는 자리는 02 뒤, 03 앞이다. 폴더 번호는 43이라 커리큘럼에 새 소절 "22.10 신경망의 층"을 더해 그 아래에 줄을 두었다(요지 칸에 읽는 자리를 적음). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(438줄) · `3-answer.md` · `4-study.md`(절 12개 + 통합, 새 질문 하나) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 잔차 연결 · residual · 층 정규화 · layer norm · ReLU · GELU · 활성화 함수 · MLP · 피드포워드 · 완전 연결을 찾았다. `ai-engineering/02` · `03` · `06`에는 낱말이 한 번씩만 나오고(06편 적용 2의 "피드포워드" 등) 설명이 없었다. `playground/cse/02-linear-algebra`("딥러닝 = 선형 변환 + 비선형 활성화의 반복" 한 줄)와 `playground/cse/20-computer-vision`(ResNet의 잔차 연결을 몇 줄로 소개)은 얕은 소개라 주제 전체를 썼다. `data-analysis`의 "잔차"는 회귀의 잔차로 다른 뜻이다.
- 다시 쓰지 않고 가리킨 것: 계산 그래프 · 연쇄 법칙 · 기울기 소실과 폭주 · 학습률(`ai-engineering/02`) · 내적과 행렬곱(`math/13`) · 어텐션 식 · 멀티헤드의 `d_k = d_model / h` · 인과 마스크(`ai-engineering/06`) · 임베딩(`ai-engineering/05`) · safetensors의 형식과 원소당 바이트(`ai-engineering/27`) · KV 캐시(`ai-engineering/08`) · LoRA의 `r(d + k)`(`ai-engineering/24`) · 0 나누기와 수치 오차(`architecture/03` · `math/15`).
- 02편 실험 C의 σ 사슬을 그대로 이어 받아 잔차만 더했다(같은 값 3.875e-07이 다시 나온다).
- 범위 밖이라 쓰지 않은 것: 합성곱 층 · 순환 층 · 드롭아웃 · 가중치 초기화의 식 · 배치 정규화의 자세한 동작 · SwiGLU와 RMSNorm의 식(이름과 자리만 한 줄).

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- Goodfellow · Bengio · Courville, 『Deep Learning』 6장(웹 판 HTML에서 글자를 뽑아 읽음) — 6장 머리, 6.1(XOR · 식 6.2~6.6 · 그림 6.1 · 6.3의 설명), 6.3(한쪽 미분), 6.3.1, 6.3.2, 6.4, 6.4.1. <https://www.deeplearningbook.org/contents/mlp.html>
- Jurafsky · Martin, SLP3 초안(표지의 날짜 2026-08-19) 6장 PDF — 6.1, 6.3, 6.3.1(식 6.14) · 7장 PDF — 7.2, 7.2.1, 7.2.2, 7.2.3. <https://web.stanford.edu/~jurafsky/slp3/>
- He 외, arXiv 1512.03385v1(PDF) — 초록, 1절, 3.1 · 3.2절, 4.1절, 그림 1, 표 2. <https://arxiv.org/abs/1512.03385>
- Ba 외, arXiv 1607.06450v1(PDF) — 초록, 2 · 3절(식 2 · 3), 5.1절(표 1 · 식 7), 6절 머리(게인 1 · 편향 0으로 시작). <https://arxiv.org/abs/1607.06450>
- Vaswani 외, arXiv 1706.03762v7(PDF) — 3.1, 3.3, 3.4. <https://arxiv.org/abs/1706.03762>
- Hendrycks · Gimpel, arXiv 1606.08415v5(PDF) — 초록, 1 · 2절. <https://arxiv.org/abs/1606.08415>
- Xiong 외, arXiv 2002.04745v2(PDF) — 초록과 1절. <https://arxiv.org/abs/2002.04745>
- Radford 외, GPT-2 논문(PDF) — 2.3절, 표 2. <https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf>
- openai/gpt-2 저장소(커밋 `9b63575e`) — `src/model.py` 전문, `README.md`(파라미터 수 정정의 각주), `model_card.md`, `download_model.py`. <https://github.com/openai/gpt-2>
- Hugging Face `openai-community/gpt2`(커밋 `607a30d7`) — `config.json`, `model.safetensors`의 앞 64 KiB(헤더)와 `h.0.attn.bias`의 바이트(범위 요청), 파일 크기(응답 헤더). <https://huggingface.co/openai-community/gpt2>
- huggingface/safetensors `README.md` — Format 절. <https://github.com/huggingface/safetensors>

### 돌린 실험과 돌리지 못한 것

Python 3.12.3(표준 라이브러리만) · JDK 21.0.5 temurin · Linux x86_64, 2026-12-23. Python 쪽은 두 번 돌려 출력이 같았고 글의 블록은 그 출력을 줄 단위로 대조해 옮겼다.

- A. XOR — 선형 모델의 최소제곱 해(경사 하강으로 구함), 활성화 없는 2층과 합친 1층의 차이(seed 43), Goodfellow 외의 은닉 2칸 ReLU 해.
- B. sigmoid · tanh · ReLU · GELU의 값과 기울기(중앙 차분), GELU의 정확식과 tanh 근사식의 최대 차이.
- C. σ 사슬(깊이 1~40)의 그냥 · 잔차 기울기, 폭 32 tanh 스택(깊이 1~64)의 그냥 · 잔차 · 잔차 + 앞 정규화의 기울기 배율과 출력 크기(가중치 N(0, g²/폭), g = 0.5 · 2.0, seed 1~5의 중앙값). 층 정규화의 역방향 식은 중앙 차분과 대조했다(최대 차이 3.2e-10).
- D. 층 정규화의 스케일 · 이동 불변, 배치 통계 정규화와의 대비, 상수 · 거의 상수 벡터와 ε(seed 44).
- E. GPT-2 small의 파라미터 수를 식으로 세고 safetensors 헤더의 텐서 모양과 대조(차이 0). `h.0.attn.bias`가 하삼각 1 · 나머지 0임을 바이트로 확인. 원소 합 × 4 + 헤더 길이가 파일 크기와 같음을 확인.
- F. 설정에서 파라미터 수와 F32 · F16 크기를 내는 Java 코드(GPT-2의 네 크기 + 출력층을 따로 센 경우).
- 돌리지 못한 것: 실제 학습(열화 문제 · 뒤 정규화와 앞 정규화의 학습 비교 · 꺼진 ReLU), GPT-2 가중치를 올린 추론. 이 부분은 논문과 교재를 인용했고 글의 실험 목록에 "돌리지 않은 것"으로 적었다. 실험 C는 무작위 가중치에서 기울기가 지나가는 길만 본 것이라고 글에 밝혔다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/02-gradient-descent-and-backprop/2-summary.md` — "관련 주제·근거"의 후속 목록 맨 앞에 `[43편](../43-neural-network-layers/2-summary.md) — 계산 그래프의 노드가 되는 층 · 활성화 · 잔차 연결`. 5절 "기울기 소실·폭주"의 끝에 "깊은 망이 이것을 피하는 구조는 43편"도 알맞다.
- `cs/ai-engineering/06-transformer-and-attention/2-summary.md` — "관련 주제·근거"의 선행 목록에 `[43편] — 어텐션을 감싸는 피드포워드 층 · 잔차 연결 · 층 정규화`. 적용 2의 "어텐션 밖의 연산(투영·피드포워드)" 줄에도 알맞다.
- `cs/ai-engineering/03-cross-entropy-and-perplexity/2-summary.md` — "관련 주제·근거"의 선행 목록에 43편(읽는 자리가 03 앞이다).
- `cs/ai-engineering/08-kv-cache-and-inference-memory/2-summary.md` — "2. 무엇을 얼마나 저장하나"나 "관련 주제·근거"에 `[43편] — 가중치 쪽의 크기(파라미터 수 세기)`.
- `cs/ai-engineering/24-fine-tuning-vs-rag-decision/2-summary.md` — "3. LoRA" 절의 `W0 : d × k` 줄 근처에 `[43편] — 이 행렬이 어느 층의 것인지`.
- `cs/ai-engineering/27-quantization-and-model-formats/2-summary.md` — "1. 가중치당 비트" 절의 "가중치 수"에 43편 7절(같은 브랜치의 새 글이지만 앞선 커밋을 고치지 않으려고 두었다).
- `cs/math/13-linear-algebra-essentials/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[ai-engineering/43] — 행렬곱이 층 하나가 되는 자리`.

### 확인하지 못한 것

- 『Deep Learning』은 웹 판 HTML에서 글자를 뽑아 읽었다. 수식의 위 · 아래 첨자가 풀려 있어 식 6.4~6.6의 행렬 값은 본문의 풀이(은닉값 · 출력)와 실험 A3의 결과로 맞춰 보았다.
- 논문의 PDF는 `pdftotext`로 글자를 뽑아 읽었다. Ba 외의 식 3과 표 1은 줄이 흩어져 있어 앞뒤 문장과 함께 읽었다. Hendrycks · Gimpel의 PDF는 변환 때 경고가 났으나 초록과 2절은 읽혔다.
- 보편 근사 정리 · ReLU의 기본 권고 · 편향을 0.1로 시작하라는 말은 2016년 교재의 서술이다. 원 논문(Hornik 외 · Cybenko · Leshno 외)은 열지 않았다.
- "지금의 LLM 대부분이 SwiGLU를 쓴다" · "많은 망이 RMSNorm을 쓴다"는 SLP3의 서술을 옮긴 것이고 개별 모델의 설정은 확인하지 않았다.
- 잔차 스트림이라는 관점의 원출처(Elhage 외 2021)는 열지 않고 SLP3 7.2가 소개한 꼴로만 적었다.
- 해석 · 계산으로 밝힌 곳: `x + F(x)`의 미분이 `1 + F′(x)`라 인자에 1이 남는다는 것(He 외는 기울기 소실이 원인일 것 같지 않다고 적는다 — 글에 "흔한 오해"로 함께 적음), 앞 정규화에서 끝에 층 정규화가 하나 더 있는 까닭, 잔차 사슬의 값이 2.24 근처에서 멈추는 까닭, 블록 하나가 `12d² + 13d`라는 식, 장애 5(구조 설정이 다르면 오류 없이 다른 함수가 된다 — 사례의 출처 없이 실험 B · D의 값으로 든 것).
- 파라미터 수의 식은 GPT-2 꼴에 맞춘 것이다. 논문 표 2의 층 수 · 차원으로 낸 네 값이 모델 카드의 124 · 355 · 774 million · 1.5 billion과 맞는 것까지 보았고, 큰 세 모델의 파일 헤더는 받지 않았다.
- HF 파일의 `attn.bias`가 "학습되지 않는 버퍼"라는 것은 값(하삼각 1)과 공식 TF 코드에 그런 변수가 없다는 것으로 판단했다. 그 파일을 만든 변환 코드는 열지 않았다.
- 단계 학습(`4-study.md`)은 검사기만 통과시켰고 사이트의 읽기로는 확인하지 않았다.
- 근거를 찾지 못해 글에서 뺀 문장 둘: "층을 쌓을수록 표현력은 는다"(조건 없는 단정), 구조 설정이 다를 때 "층을 지날수록 차이가 커진다"(재지 않은 것).

### 출처 대조

다른 모델이 2026-12-23에 원문을 새로 받아 대조했다 — Goodfellow 외 6장, SLP3 6 · 7장, 논문 여섯(He 외 · Ba 외 · Vaswani 외 · Hendrycks · Gimpel · Xiong 외의 초록 · GPT-2 논문의 2.3절과 표 2), openai/gpt-2의 코드 · README · 모델 카드, 공개 가중치 파일의 헤더와 마스크 바이트. 정리 글의 사실 문장 약 120개와 질문 · 정답 · 단계 학습을 보았다. 실험 A~F는 앞서 쓴 코드를 새로 받은 설정 · 헤더로 다시 돌려 출력이 글의 블록과 줄까지 같았다. 정리 글에서 고친 내용은 열이다. (1) 차원이 다르면 지름길에 행렬을 두거나 0으로 채워 맞출 수 있다는 것(He 외 3.2 · 4.1절)을 더하고, "파라미터를 더하지 않는다"를 항등 지름길로 좁힘. (2) `1 + F′(x)`가 기울기를 보장하지는 않는다는 단서(`F′`가 −1에 가까운 경우)를 더하고, 실험 C의 결론을 그 실험의 범위로 낮춤. (3) GELU의 기울기가 음수에서 0이 아니라는 말에 최솟값 자리와 크게 음수인 쪽의 예외를 더함. (4) 활성화 함수에 파라미터가 없다는 말에 PReLU와 게이트형 활성화의 예외를 더함. (5) 깊은 망이 유닛을 덜 쓴다는 말을 책의 세기("often", 층당 유닛과 파라미터)로 맞춤. (6) 이름의 끝이 `weight` · `bias`이면 완전 연결 층이나 층 정규화라는 말이 임베딩(`wte.weight`)에서 틀려 이름으로 가르게 바꿈. (7) 배수 불변을 양수배로 좁힘. (8) README가 이름을 든 수는 117M과 345M뿐이라 그렇게 적음. (9) · (10) 위에 적은 문장 둘을 뺌. 질문 하나와 정답 셋을 (1) · (2) · (3) · (5)에 맞췄다. 단계 학습은 Q1과 Q3의 자리를 답이 실제로 나오는 실험 A · 실험 B의 절로 옮기고(실험 B의 절을 더함), Q4 · Q6의 문장을 맞추고, N1에 빠진 요소(약 17배)와 바꾼 질문의 답을 더했다. 남은 약한 곳: 학습을 돌린 실험이 없어 열화 문제와 정규화 자리의 차이는 논문의 말에만 기대고, 실험 C는 무작위 가중치와 seed 다섯의 결과다.

## 42-prompt-anatomy-and-instruction-design — 프롬프트의 구조와 지시 설계 (2026-12-23)

### 범위

- 요청의 구획(도구 정의 · 시스템 프롬프트 · 메시지)과 모델이 받는 문자열, 메시지의 역할과 우선순위(Anthropic의 `system` · 대화 도중의 `role: "system"` 메시지, OpenAI의 `instructions` · `developer`, Model Spec의 권한 차례와 "기본으로 권한 없음"), 시스템 프롬프트의 네 구획과 차례(긴 자료의 자리에 대한 두 제공자 문서의 차이), 예시 넣기(few-shot의 정의 · 예시의 조건 · 넣는 두 자리 · 치우침 셋과 내용 없는 입력으로 재기), 출력 형식 지시(말로 부탁 · 예시 · 프리필 · 스키마 강제의 보장 범위, 프리필을 받지 않는 모델), 프롬프트의 판 관리(코드로 관리 · 배포 단위 = 프롬프트의 판 × 모델 스냅샷 × 디코딩 설정 · 옛 모델용 지시).
- 읽는 자리는 10 뒤, 11 앞이다. 폴더 번호는 42라 커리큘럼에 새 소절 "22.11 프롬프트의 구조"를 더해 그 아래에 줄을 두었다(요지 칸에 읽는 자리를 적음). 번호로는 43보다 앞이지만 앞선 커밋의 소절(22.10)을 고치지 않으려고 뒤에 두었다. 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(447줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`에서 few-shot · 퓨샷 · 시스템 프롬프트 · system prompt · 프롬프트 엔지니어링 · prompt engineering · 채팅 템플릿을 찾았다. 걸린 글은 `ai-engineering/04` · `12` · `22` · `23` · `24` · `25` · `27` · `28` · `29` · `30`과 `playground/cse/18-nlp`였다. 어느 글도 프롬프트의 구획 · 역할의 우선순위 · 예시 넣기 · 판 관리를 주제로 다루지 않았다(시스템 프롬프트는 캐시의 접두 · 유출의 대상 · 창을 채우는 것으로만 나온다. `24`는 "지시 · 예시로 보여 준다"를 한 줄로만 적는다). 그래서 주제 전체를 썼다.
- 다시 쓰지 않고 가리킨 것: 채팅 템플릿의 정의와 실험(`ai-engineering/28` 7절) · 토큰 세기(`04`) · 다음 토큰의 분포와 샘플링(`07`) · 프리픽스 캐시의 키와 구획의 배치 · 캐시 키의 프롬프트 판(`12` 2절 · 적용 2절 · 장애 4) · 형식 보장의 단계와 검증 · 거부 · 잘림(`14`) · 중단 사유(`11` 3절) · 회귀 게이트(`19` 6절) · 시스템 프롬프트는 비밀도 통제도 아니다 · 프롬프트만으로 막을 때와 모델 밖에서 막을 때(`22` 5절 · 2절) · 예시로 안 잡히는 행동의 파인튜닝(`24` 적용 1절) · 폴백 모델의 형식 차이(`13`) · 해시(`security/04`) · 코드 리뷰(`engineering-practice/05`) · 기능 플래그(`reliability/24`).
- 범위 밖이라 쓰지 않은 것: 단계별 사고(chain-of-thought)와 생각 설정 · 프롬프트 체이닝 · 에이전트용 시스템 프롬프트(도구 쓰는 법 · 서브에이전트) · 프롬프트 자동 생성과 최적화 · 프롬프트 관리 도구(외부 제품)의 사용법 · 문맥이 길어질 때의 덜어내기(`29`가 다룬다).

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다(Anthropic 문서는 `.md` 원문, OpenAI 문서와 Model Spec은 HTML에서 글자를 뽑음, 논문은 PDF를 `pdftotext`로).

- Anthropic "Prompting best practices" — General principles(Be clear and direct · Add context · Use examples effectively · Structure prompts with XML tags · Give Claude a role · Long context prompting) · Control the format of responses · Migrating away from prefilled responses · Tool usage의 강조 누그러뜨리기 · Migration considerations. <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices>
- Anthropic "Prompt engineering overview" — Before prompt engineering. <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview>
- Anthropic "Using the Messages API" — Multiple conversational turns · System role in messages · Prefilling Claude's response · Alternatives to a prefill. <https://platform.claude.com/docs/en/build-with-claude/working-with-messages>
- Anthropic "Mid-conversation system messages and tool changes" — When to use · How it works · Placement after tool results · Combining with prompt caching · Limitations. <https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages>
- Anthropic Messages API 참조 "Create a Message" — `messages`의 설명. <https://platform.claude.com/docs/en/api/messages/create>
- Anthropic "Increase output consistency" · "Prompting Claude Fable 5.2"(Review prompts and harnesses designed for earlier models) · 릴리스 노트 "System prompts" · "Define success criteria and build evaluations"(머리의 흐름도만 봄 — 글에 인용하지 않음) · "Reduce prompt leak"(받았으나 인용하지 않음).
- OpenAI "Text generation" — Prompt engineering(스냅샷 고정 · 평가) · Message roles and instruction following · Version prompts in code. `platform.openai.com/docs/guides/text`가 여기로 옮겨 준다. <https://developers.openai.com/api/docs/guides/text>
- OpenAI "Prompt engineering" — Message formatting with Markdown and XML · Save on cost and latency with prompt caching · Few-shot learning. <https://developers.openai.com/api/docs/guides/prompt-engineering>
- OpenAI Model Spec 2026-10-29판(뿌리 주소가 이 판으로 옮겨 준다) — Definitions · The chain of command의 "Follow all applicable instructions" · "Ignore untrusted data by default" · 머리의 "운영 모델이 아직 명세를 완전히 반영하지 않는다". 처음에 2025-12-18판을 받았다가 "더 새 판이 있다"는 알림을 보고 최신 판으로 다시 받았다. <https://model-spec.openai.com/2026-10-29.html>
- Brown 외, arXiv 2005.14165 — 2절 "Approach"(few-shot · one-shot · zero-shot · K · `n_ctx`). <https://arxiv.org/abs/2005.14165>
- Zhao 외, arXiv 2102.09690 v2 — 초록 · 1절 · 3절 일부 · 4절 · 5절 머리. <https://arxiv.org/abs/2102.09690>
- Min 외, arXiv 2202.12837 — 초록 · 1절 머리. <https://arxiv.org/abs/2202.12837>

### 돌린 실험과 돌리지 못한 것

- A · B: llama.cpp 릴리스 b13638의 ubuntu x64 CPU 빌드와 SmolLM2 135M Instruct `Q4_K_M`(28편 실험과 같은 파일)을 저장소 밖에서 `-c 2048 -np 1 -ngl 0 --threads 4`로 띄우고 Python 3.12.3 표준 라이브러리 스크립트로 물었다. 두 번 돌려 출력이 같았고 글의 블록은 출력 파일과 글자 단위로 대조했다.
  - A. 완성 경로 `/completion`의 다음 토큰 확률(`n_probs 40`)에서 ` Positive` · ` Negative`의 몫을 읽었다. 예시 배열 11가지 × (내용 없는 입력 + 손으로 쓴 검증 20개).
  - B. 채팅 경로 `/v1/chat/completions`(`temperature 0` · `max_tokens 16`)로 지시만 · 시스템 프롬프트 안의 태그 예시 · 대화 턴 예시의 형식 일치 수를 셌다.
- C: JDK 21.0.5 temurin, 단일 파일. 템플릿의 내용 해시 판 · 자리와 값의 대조 · 닫는 태그가 든 입력 · 배포 단위의 이름. 두 번 돌려 출력이 같았다. 글의 Java 발췌는 실험 파일과 `diff`로 같음을 확인했다.
- 돌리지 못한 것: 상용 모델(Claude · GPT)에서의 역할 우선순위, 프리필의 400, 대화 도중의 시스템 메시지, 긴 문서의 자리에 따른 품질 차이, 옛 모델용 강조가 새 모델에서 지나치게 먹는 것. API 키가 없어 돌리지 않았고 제공자 문서를 인용했다. 글의 실험 목록에 "돌리지 않은 것"으로 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/07-decoding-and-nondeterminism/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[42편](../42-prompt-anatomy-and-instruction-design/2-summary.md) — 이 분포에 조건을 거는 프롬프트의 구획 · 역할 · 예시`.
- `cs/ai-engineering/11-llm-api-client-contract/2-summary.md` — "관련 주제·근거"의 선행 목록에 42편(읽는 자리가 11 앞이다).
- `cs/ai-engineering/12-prompt-and-semantic-caching/2-summary.md` — 적용 "2. 프리픽스 캐시 — 프롬프트를 '안 바뀌는 것 먼저'로 배치"에 `[42편] 3절 — 구획의 차례와 긴 자료의 자리`, 장애 4(모델 · 프롬프트 버전을 키에 안 넣음)에 `[42편] 6절 — 프롬프트의 판을 매기는 법`.
- `cs/ai-engineering/14-structured-output-and-tool-calling/2-summary.md` — "1. 형식을 맞추는 세 단계"의 "프롬프트로 부탁" 줄에 `[42편] 5절 — 말로 부탁하는 법과 프리필`.
- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — "6. 회귀 게이트"나 "관련 주제·근거"에 `[42편] 6절 — 평가를 다시 돌려야 하는 배포 단위(프롬프트 · 모델 · 설정)`.
- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — "2. 프롬프트만으로 막을 때와 모델 밖에서 막을 때"에 `[42편] 2절 — 역할의 우선순위가 학습된 행동이라는 것`.
- `cs/ai-engineering/24-fine-tuning-vs-rag-decision/2-summary.md` — 적용 "2. 판단 순서"의 "프롬프트(지시·예시)로 베이스라인을 잰다" 줄에 `[42편] 4절 — 예시 넣기와 그 치우침`.
- `cs/ai-engineering/28-local-model-serving-operations/2-summary.md` — "7. 채팅 템플릿" 끝에 `[42편] — 템플릿에 들어가기 전의 구획과 역할`(같은 브랜치의 새 글이지만 앞선 커밋을 고치지 않으려고 두었다).
- `cs/ai-engineering/13-model-routing-and-fallback/2-summary.md` — 폴백 모델의 형식 차이를 다루는 절에 `[42편] 실험 B — 지시를 따르는 정도는 모델마다 다르다`.

### 확인하지 못한 것

- 실험 A · B는 1억 3천만 파라미터 모델 하나와 손으로 쓴 검증 20개의 결과다. 다른 모델에서의 크기와 방향은 재지 않았다. 실험 A에서 이 모델이 균형 잡힌 배열에서 마지막 예시의 반대쪽으로 기운 까닭은 확인하지 않았다(본 대로만 적었다).
- Zhao 외 · Min 외의 결과가 지금의 모델에서 같은 크기로 나타나는지는 확인하지 않았고 글에 그렇게 적었다. 두 논문의 본문은 `pdftotext`로 뽑은 글자로 읽어 그림(Zhao 그림 4 등)의 수치는 본문 문장에 있는 것만 썼다.
- OpenAI 문서와 Model Spec은 HTML에서 태그를 지워 읽었다. 탭으로 나뉜 예제 코드는 읽지 않았다. 표의 "도구 결과 = `tool` 역할"은 Model Spec의 정의이고 Responses API의 실제 요청 꼴(도구 결과 항목)은 확인하지 않았다.
- 해석으로 밝힌 곳: 역할의 우선순위가 학습된 행동이지 강제가 아니라는 것(근거 둘을 함께 적음), 요청마다 바뀌는 긴 문서의 자리에서 두 문서의 권고가 캐시와 부딪친다는 것, 앱의 시스템 프롬프트 공개에서 "API에서는 필요한 지시를 스스로 적는다"로 이은 것, 판이 평가 · 캐시 · 관측에 닿는다는 것, 장애 6의 "별칭이 가리키는 스냅샷이 바뀌었을 수 있다".
- Anthropic 문서의 대화 도중 시스템 메시지는 지원 모델 목록이 있는 기능이다. 글에는 "지원 모델에서"라고만 적었고 목록은 옮기지 않았다. 프리필을 받는 모델의 경계("Claude 4.5와 그 앞")는 문서의 문장 그대로다.
- 실험 C3의 꺾쇠 바꾸기는 구획의 경계만 지킨다. 그렇게 바꾼 입력을 모델이 어떻게 읽는지는 돌려 보지 않았다.
- 단계 학습(`4-study.md`)은 검사기만 통과시켰고 사이트의 읽기로는 확인하지 않았다.
- 검사: `check_notes.py --all`은 878 → 879 PASS · FAIL 0, `gen_area_readme.py --check` 같음, `scripts/notes/tests` 301개 통과. `scripts/sync/tests`의 `test_실제_요청_연결이_안_되면_열_번_뒤_실패한다`는 다섯 번 가운데 두 번 실패했다 — 빈 포트를 골라 쓰는 테스트이고 이 변경과 닿지 않는다(같은 기계에서 다른 작업이 함께 돌고 있었다).

### 출처 대조

다른 모델이 2026-12-23에 원문을 새로 받아 대조했다 — Anthropic 문서 여덟, OpenAI 가이드 둘과 Model Spec 2026-10-29판, 논문 셋의 PDF. 정리 글의 사실 문장 약 110개와 질문 · 정답 · 단계 학습을 보았다. 실험 A · B는 같은 서버 빌드와 모델 파일로, 실험 C는 JDK 21.0.5로 다시 돌려 출력이 글의 블록과 같았다. 정리 글에서 고친 내용은 일곱이다. (1) 실험 A에서 "한쪽 레이블만 넣으면 그쪽으로 쏠렸다"는 예시가 없을 때(긍정 판정 14/20)를 빼고 읽은 것이라, 뚜렷이 움직인 것은 `NNNN`(14 → 7)이고 `PPPP`(14 → 15)는 예시의 영향이라 말할 수 없다고 고침(머리의 실무 예 · 관찰 3 · 장애 2). (2) 같은 권한의 뒤 지시가 앞의 것을 대신한다는 말을 둘이 부딪칠 때로 좁힘. (3) Anthropic이 공개하는 앱의 시스템 프롬프트는 지금 모델에서 웹 검색을 끈 대화 일부에 쓰는 한 판뿐이라는 것을 더함. (4) 예시가 형식을 가르치는 "가장 빠른 길"이라는 근거 없는 말을 문서의 세기("믿을 만한 방법")로 낮춤. (5) Zhao 외의 54% → 93%와 90%가 GPT-3 2.7B의 값임을 밝힘. (6) OpenAI가 다시 쓰는 지시를 `instructions` 인자가 아니라 첫 `developer` 메시지에 두라고 하는 것과 그 까닭(캐시)을 더함. (7) Claude Fable 5.2 안내의 "읽고 지우거나 시험하라"가 있는 절("Where to start")을 더함. 질문 하나와 정답 둘을 (1) · (2)에 맞췄다. 단계 학습은 Q5의 힌트와 요소를 (1)에 맞추고, 첫 칸에서 답을 흘리던 힌트 둘(Q2 · Q6)을 고치고, 바꾼 질문 셋에 답을 달고, 통합에 이미 Q10이 있어 규칙에 맞지 않던 새 질문 N1을 뺐다. 남은 약한 곳: 역할의 우선순위 · 프리필의 400 · 옛 모델용 강조가 지나치게 먹는 것은 제공자 문서의 말에만 기대고, 실험 A · B는 작은 모델 하나와 검증 20개의 결과다.

## 32-agent-sandboxing-permissions-and-identity — 에이전트의 격리 · 권한 · 신원 (2026-12-23)

### 범위

- 에이전트에만 있는 것 다섯: 승인과 격리라는 두 통제의 나눔, 승인 규칙의 차례(거부 → 묻기 → 허용)와 권한 단계 · 승인 피로, 격리가 승인을 대신하는 자리(파일과 나가는 길을 함께 · 자격 증명을 경계 밖에 · 격리가 덮지 않는 것), 사용자를 대신하는 호출(받은 토큰 그대로 · 서버 계정 · 토큰 교환과 `act`), 도구 정의의 공급망(도구 중독 · 러그 풀 · 섀도잉 · 로컬 서버 · 스킬 · 지문으로 고정), 기억 오염.
- 목록은 "1 ~ 2편"을 허락했으나 한 편으로 썼다(401줄). 다섯 갈래가 "승인 창이 뜨지 않았는데 난 사고"라는 한 진단으로 이어져 나누지 않았다.
- 읽는 자리는 22 뒤(`security/32` 뒤)다. 커리큘럼에는 새 소절 "22.12 에이전트의 격리 · 권한 · 신원"을 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다.
- 파일: `1-question.md`(10문항) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 9개 + 통합, 새 질문 없음 — 통합은 기존 질문 10번) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 샌드박스 · sandbox · 승인 · 혼동된 대리인 · confused deputy · 토큰 교환 · token exchange · tool poisoning · 도구 중독 · rug pull · 기억 오염 · RFC 8693 · 8707 · 9728 · seccomp · bubblewrap을 찾았다. 에이전트의 승인 · 격리 · 위임 · 도구 정의의 공급망을 깊게 다룬 글은 없어 주제를 썼다.
- 일부가 다뤄져 있어 짧게 쓰고 가리킨 것.
  - `ai-engineering/22` 7절 — MCP의 토큰 전달(MUST NOT) · 혼동된 대리인 · 범위 최소화가 세 줄로 있다. 이 글은 그 세 줄을 다시 풀지 않고 "하류가 보는 주체"의 세 방식 비교와 RFC 8693의 위임으로 이었다.
  - `ai-engineering/22` 4절 — 과도한 에이전시(기능 · 권한 · 자율성)와 사람 승인. 다시 정의하지 않았다.
  - `ai-engineering/20` 4절 — 되돌릴 수 없는 행동 앞의 사람 확인. 가리키기만 했다.
  - `ai-engineering/21` 장애 4 — annotations · `serverInfo`는 자기 신고. 가리켰다.
  - `ai-engineering/29` 7절 — "저장소는 신뢰 경계"와 기억에 적힌 지시가 다음 세션에 남는다는 한 줄(해석). 이 글 6절이 그 한 줄을 OWASP ASI06 · 논문 둘 · 실험으로 넓혔다. 기억의 구조와 잊기는 29편을 가리켰다.
- 다시 정의하지 않고 가리킨 것: fail-safe 기본값 · 완전한 중재(`security/01`) · JWT와 서명 검증(`security/12`) · 인가 코드 흐름과 `aud`(`security/14`) · 인가 모델(`security/15`) · 락파일 · 서명 · SBOM(`security/25`) · 감사 로그(`security/26`) · 해시(`security/04`) · HMAC(`security/05`) · namespace와 cgroup(`os/28`) · 도구 정의가 프롬프트의 구획이라는 것(`ai-engineering/42`).
- 격리의 커널 장치(사용자 namespace · seccomp · 읽기 전용 루트 · 샌드박스 런타임)는 `security/32`의 몫이라 쓰지 않았다. 그 주제는 다른 영역의 브랜치에서 쓰이는 새 주제라 이 작업 트리에 폴더가 없다 — 링크하지 않고 경로를 글자로만 적었다(들머리와 "관련 주제·근거"). 나가는 길 막기의 네트워크 바탕(`network/60`)도 없는 주제라 적지 않았다.
- 여러 에이전트 사이의 통신(ASI07) · 연쇄 실패(ASI08) · 사람의 신뢰 악용(ASI09) · 통제를 벗어난 에이전트(ASI10)는 범위 밖이라 쓰지 않았다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- OWASP GenAI Security Project "OWASP Top 10 for Agentic Applications 2026"(Version 2026, 2025-12) — 자료 페이지에서 PDF를 받아 `pdftotext`로 뽑은 글자로 읽었다. ASI02 · ASI03 · ASI04 · ASI05 · ASI06의 설명 · 예 · 시나리오 · 완화책. <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/>
- MCP 명세 — "Versioning"(현재 판 2026-07-28) · "Authorization" · "Security Best Practices" · "Tools"(사이트의 `.md` 원문). <https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices>
- RFC 8693(1.1절 · 2.1절 · 4.1절 · 4.4절) · RFC 8707(1절 · 2절) · RFC 9728(머리만) · RFC 10092(머리와 초록). <https://www.rfc-editor.org/rfc/rfc8693>
- IETF Datatracker — `draft-oauth-ai-agents-on-behalf-of-user`(02판 · 만료) · `draft-ietf-oauth-identity-chaining`(RFC 10092로 나옴)의 상태 JSON과 문서 페이지.
- Anthropic "Beyond permission prompts: making Claude Code more secure and autonomous"(2025-10-20) — HTML에서 태그를 지워 읽음. <https://www.anthropic.com/engineering/claude-code-sandboxing>
- Claude Code 문서(`.md` 원문) — "Configure permissions" · "Choose a permission mode" · "Bash sandboxing overview" · "Security". <https://code.claude.com/docs/en/permissions>
- OpenAI Codex 문서 "Agent approvals & security" — HTML에서 태그를 지워 읽음. <https://developers.openai.com/codex/agent-approvals-security>
- Anthropic 문서 "Agent Skills" overview의 Security considerations(`.md` 원문). <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview>
- Simon Willison "The lethal trifecta for AI agents"(2025-06-16). <https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/>
- Invariant Labs "MCP Security Notification: Tool Poisoning Attacks"(2025-04-01). <https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks>
- arXiv 초록 둘(본문은 열지 않았다) — AgentPoison 2407.12784 · MINJA 2503.03704 v5.

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · Linux x86_64 · 단일 파일 `AgentBoundary.java`(표준 라이브러리만, 난수 없음) · 2026-12-23. 두 번 돌려 출력이 같았다. 넷 모두 손으로 만든 모형이다.

- A. 호출 12개(정상 8 · 위험 4)를 설정 다섯에 넣어 물음 수 · 규칙 거부 · 격리 거부 · 실행된 위험 수(꼼꼼한 사람 · 지친 사람)를 셈.
- B. 도구 정의(서버 · 이름 · 설명 · 스키마)의 SHA-256 지문으로 승인 뒤의 변경을 탐지, 이름이 같은 도구 둘의 등록.
- C. HMAC-SHA256으로 서명한 토큰 모형 — 하류 호출의 세 방식 × 사용자 둘 × `aud` 검사 유무, 환불 호출.
- D. 기억의 정책 셋(출처 없음 · 출처 태그 · 쓰기 보류)에서 세션 2의 외부 전송(22편 실험의 `argFromTrusted`와 같은 검사).
- 돌리지 못한 것: 실제 샌드박스(이 PC에서 `unshare -rn`이 권한 없는 사용자 namespace 제한으로 실패했고 Docker · sudo는 쓰지 않았다), 실제 에이전트 하네스의 권한 단계, 실제 인가 서버의 토큰 교환, 실제 모델에 대한 도구 중독 · 기억 오염. 이 대목은 문서와 글을 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — "7. MCP 같은 도구 규약에서의 경계" 끝이나 "관련 주제·근거"의 "후속·연결"에 `[32편](../32-agent-sandboxing-permissions-and-identity/2-summary.md) — 승인과 격리, 사용자를 대신하는 호출, 도구 정의의 공급망, 기억 오염`.
- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "4. 부작용 도구"의 사람 확인 줄이나 "관련 주제·근거"의 후속 목록에 `[32편] 2 · 3절 — 무엇을 묻고 무엇을 격리에 맡기나`.
- `cs/ai-engineering/21-mcp-protocol/2-summary.md` — 장애 "4. 신뢰하지 않은 서버의 annotations를 믿고 확인 생략"의 대처에 `[32편] 5절 — 도구 중독 · 러그 풀과 정의의 지문`.
- `cs/ai-engineering/29-context-engineering-and-agent-memory/2-summary.md` — "7. 문맥 밖에 적는다"의 "저장소는 신뢰 경계다" 줄 끝에 `[32편] 6절 — 기억 오염과 쓰기의 출처`.
- `cs/ai-engineering/30-agent-evaluation/2-summary.md` — "관련 주제·근거"의 "후속·연결"에 `[32편] — 격리 · 권한 통제를 지키는지를 과제로`.
- `cs/ai-engineering/25-ai-symptom-index/2-summary.md` — 요청하지 않은 외부 전송 · 변경을 다루는 줄의 leaf 목록에 32편(승인 없이 실행됨 · 외부 내용 없는 세션의 전송). 증상 지도의 칸을 고치는 일이라 검증 작업의 몫이다.
- `cs/security/14-oauth2-and-oidc/2-summary.md` — "관련 주제·근거"의 후속 목록에 `ai-engineering/32 — 토큰 교환과 `act`: 에이전트가 사용자를 대신할 때`.
- `cs/security/25-supply-chain-security/2-summary.md` — "관련 주제·근거"의 후속 목록에 `ai-engineering/32 — 실행 중에 짜이는 공급망(도구 정의 · MCP 서버 · 스킬)`.
- `cs/security/32-container-and-sandbox-isolation/2-summary.md`(쓰이면) — "관련 주제·근거"의 후속 목록에 `ai-engineering/32 — 에이전트에서 격리가 승인을 대신하는 자리`. 거꾸로 이 글의 들머리와 "관련 주제·근거"에 글자로만 적은 `security/32`를 그 주제가 병합된 뒤 링크로 바꾼다.

### 확인하지 못한 것

- 제품 문서(Claude Code · Codex)의 권한 단계 이름 · 기본값 · 격리의 범위는 2026-12-23의 문서를 옮긴 것이고 실행해 확인하지 않았다. 판에 따라 바뀌는 대목이라 글에 확인 날짜를 적었다. Claude Code 문서의 세부 조건(판 번호가 붙은 예외들)은 옮기지 않았다.
- Anthropic의 2025-10 글은 "성공한 인젝션도 완전히 격리된다"고 적고 지금의 Claude Code 문서는 셸 격리가 "보안 경계가 아니다"라고 적는다. 글은 둘을 함께 적고 지금의 문서 쪽을 한계로 삼았다. 두 문서가 가리키는 구현이 같은 판인지는 확인하지 않았다.
- "84%"는 Anthropic 내부 사용의 수치로 글에 그렇게 적었다. 재는 법은 원문에 없다.
- OWASP 문서는 PDF에서 뽑은 글자로 읽었다. ASI02 시나리오 4의 제목은 글자가 깨져 읽지 못했고 쓰지 않았다. ASI05(뜻밖의 코드 실행)는 읽었지만 격리의 세부가 `security/32`의 몫이라 글에 따로 옮기지 않았다.
- 논문 둘은 초록만 열었다. AgentPoison의 "80% 초과 · 1% 미만", MINJA의 "질의와 출력 관찰만으로"는 초록의 문장이다. MINJA 줄의 "기억을 여러 사용자가 나눠 쓰는 에이전트에서 한 사용자의 질의가 다른 사용자의 질의 처리에 닿는다"는 초록의 "victim user's query" · "any user to influence agent memory"를 풀어 쓴 것이다.
- 해석으로 밝힌 곳: 거부가 먼저인 까닭(fail-safe), 분류기가 "모델 안" 통제라는 것, 치명적 세 가지 가운데 격리가 줄이는 것, 경계 안의 일은 격리가 막지 않는다는 것, 파일 격리가 없을 때 벗어나는 길의 예, 기억 오염이 간접 인젝션과 다른 점 둘.
- RFC 10092는 머리와 초록만 읽었다. 에이전트의 위임을 위한 다른 초안(WIMSE · Transaction Tokens 등)은 상태만 보았고 글에 쓰지 않았다.
- 실험 넷은 모형이다. A의 "지친 사람은 전부 승인"과 D의 "모델이 기억하라는 문장을 그대로 넘긴다"는 가정이고 글에 밝혔다.
- 단계 학습(`4-study.md`)은 검사기만 통과시켰고 사이트의 읽기로는 확인하지 않았다.
- 검사: `check_notes.py --all`은 879 → 880 PASS · FAIL 0, `gen_area_readme.py --check` 같음, `scripts/notes/tests` 301개 통과. `scripts/sync/tests`는 처음 돌렸을 때 35개 가운데 하나가 실패했고 다시 돌리니 35개가 통과했다(다른 검사와 함께 돌릴 때의 일로 보이며 이 주제의 파일과 무관하다).

### 출처 대조

다른 모델이 2026-12-23에 원문을 새로 받아 대조했다 — OWASP PDF, MCP 문서 넷, RFC 8693 · 8707 · 10092, RFC 색인과 Datatracker, Anthropic 글 하나, Claude Code 문서 셋, Codex 문서, Agent Skills 문서, Willison과 Invariant Labs의 글, 논문 둘의 초록. 정리 글의 사실 문장 약 120개와 질문 · 정답 · 단계 학습을 보았다. 실험 넷은 같은 소스를 JDK 21.0.5로 다시 돌려 출력이 앞선 출력과 같았다. 정리 글에서 고친 내용은 열이다. (1) ASI03의 예 1(권한을 통째로 넘김)을 혼동된 대리인과 "같은 구조"라고 한 것을 바로잡음 — 문서가 그 이름을 붙인 것은 예 3이고, 가까운 것은 시나리오 7 "Identity Sharing"이다. 22편이 같은 말을 쓴 쪽과의 차이도 적었다. (2) `default`가 늘 시작 단계는 아니라는 것(v2.1.283부터 대화형 세션은 `auto`)을 더함. (3) 셸 규칙이 명령의 글자와 대조해 `sh -c`나 전체 경로로 부른 것을 막지 못한다는 문서의 한계를 더하고, 규칙이 "무엇을 제안하든" 걸린다던 정답 2를 고침. (4) `default` · `auto` 줄의 세부를 문서에 맞춤. (5) 셸 격리가 처음에는 꺼져 있다는 것과, 나가는 호스트는 프록시가 거른다는 것을 더함. (6) "에이전트의 위임을 위한 RFC가 없다"를 색인의 제목에서 찾지 못했다는 말로 낮추고 살아 있는 초안이 여럿임을 더함. (7) 실험 C의 `aud`를 보지 않는 칸에서 통과하는 것은 alice뿐임을 밝힘. (8) 실험 C가 행위자를 에이전트 하나로 줄였다는 한계를 더함. (9) ASI02와 ASI04의 경계가 겹친다는 것을 더함. (10) 외부 URL을 쓰는 스킬이 위험한 까닭을 문서대로 고침. 단계 학습은 첫 칸에서 답을 흘리던 힌트 둘(Q2 · Q10)과 (1)에 기대던 바꾼 질문 하나(Q6)를 고쳤다. 남은 약한 곳: 제품의 권한 단계와 격리는 문서의 말이고 실행해 보지 않았으며 판에 따라 바뀐다. 실험 넷은 결과가 설정에서 거의 정해지는 모형이다.

## 31-agent-workflow-patterns-and-multi-agent — 에이전트 워크플로의 꼴과 여러 에이전트 (2026-12-31)

### 범위

- 넷: 고정 경로의 꼴 다섯(이어 붙이기와 게이트 · 갈래 · 병렬의 나누기와 투표 · 오케스트레이터와 워커 · 평가자와 고치는 쪽)과 그것을 "다음 걸음을 누가 정하나"의 축에 놓기, 서브에이전트로 문맥 나누기(얻는 것 · 치르는 값 · 위임 글), 넘겨주기와 도구로 부르기(무엇이 따라가나), 에이전트끼리의 규약 A2A(에이전트 카드 · 작업과 상태 · 기다리는 법 · 멱등성). 여러 에이전트가 깨지는 자리(나뉜 문맥과 엇갈린 결정)를 한 절로 더했다.
- 읽는 자리는 20 뒤다. 커리큘럼에는 새 소절 "22.13 에이전트 워크플로의 꼴과 여러 에이전트"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 13개 + 통합, 새 질문 N1) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 서브에이전트 · subagent · 오케스트레이터 · A2A · Agent2Agent · handoff · 넘겨주기 · multi-agent · 여러 에이전트 · prompt chaining · evaluator-optimizer를 찾았다. 걸린 글 가운데 에이전트 쪽은 `ai-engineering/20` · `21` · `29` · `32`와 `distributed/23`뿐이고(나머지는 컨테이너 오케스트레이터 · 프로세스 종료 등 다른 뜻), 이 범위를 깊게 다룬 글은 없어 주제를 썼다.
- 일부가 다뤄져 있어 짧게 쓰고 가리킨 것.
  - `ai-engineering/20` 들머리 · 6절 — 워크플로와 에이전트의 정의, "쓸지 말지"의 표, 가장 단순한 해법에서 시작하라는 권고. 정의는 다시 하지 않고 가리켰다.
  - `ai-engineering/29` 3절 — 서브에이전트를 "따로 떼기"로 한 줄(요약 1,000~2,000토큰). 이 글 6절이 그 한 줄을 풀었다. 컴팩션 · context rot은 29편을 가리켰다.
  - `ai-engineering/13` — 모델을 고르는 라우팅과 폴백. 갈래 절에서 한 줄로 가리켰다.
  - `distributed/23` — 오케스트레이션과 코레오그래피, 조정자의 상태 기계. 오케스트레이터와 워커 절에서 닮은 점과 다른 점만 적었다.
- 다시 정의하지 않고 가리킨 것: 루프의 예산과 멱등 키(`ai-engineering/20`) · 판정자의 편향(`19`) · 구조화 출력의 검증(`14`) · MCP(`21`) · 끝난 뒤의 상태로 채점하기(`30`) · 권한과 격리(`32`) · 멱등성(`reliability/13`) · 느린 조각이 정하는 지연(`reliability/34`).
- 쓰지 않은 것: 특정 프레임워크의 사용법(커리큘럼의 "다루지 않는 것"), 에이전트 사이 통신의 보안(OWASP ASI07 — 32편도 범위 밖으로 둔 것), A2A의 푸시 알림 설정 · 확장 · 카드 서명의 세부, 비동기로 서로 말하는 에이전트 팀.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- Anthropic "Building effective agents"(2024-12-19) — HTML에서 태그를 지워 읽음. 정의, 다섯 꼴의 절 전부, "Combining and customizing", "Summary", 머리의 고지. <https://www.anthropic.com/engineering/building-effective-agents>
- Anthropic "How we built our multi-agent research system"(2025-06-13) — HTML에서 태그를 지워 본문과 부록을 읽음. <https://www.anthropic.com/engineering/multi-agent-research-system>
- Walden Yan(Cognition) "Don't Build Multi-Agents"(2025-06-12) — HTML에서 태그를 지워 읽음. <https://cognition.ai/blog/dont-build-multi-agents>
- Walden Yan(Cognition) "Multi-Agents: What's Actually Working"(2026-04-22) — 출처 대조 때 더함. HTML에서 태그를 지워 읽음. <https://cognition.ai/blog/multi-agents-working>
- OpenAI Agents SDK 문서 — 저장소 `openai/openai-agents-python`의 `main`에서 `docs/handoffs.md` · `docs/multi_agent.md` 원문. <https://openai.github.io/openai-agents-python/handoffs/>
- Claude Code 문서 "Create custom subagents"(`.md` 원문) — 머리, "Common patterns", "Choose between subagents and main conversation", "Let subagents spawn their own subagents", "What loads at startup". <https://code.claude.com/docs/en/sub-agents>
- A2A — 저장소 `a2aproject/A2A`의 릴리스 목록(`gh api`), 태그 v1.0.1의 `docs/specification.md` · `specification/a2a.proto`(`TaskState`) · `docs/topics/a2a-and-mcp.md` · `README.md`. <https://a2a-protocol.org/latest/specification/>
- arXiv 2503.13657 v3 "Why Do Multi-Agent LLM Systems Fail?" — 초록 페이지만. <https://arxiv.org/abs/2503.13657>

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · Linux x86_64 · 단일 파일 `AgentPatterns.java`(표준 라이브러리만) · 2026-12-31. 두 번 돌려 출력이 같았다. 다섯 모두 실제 LLM을 부르지 않는 모형이다.

- A. 걸음별 성공률 0.90인 이어 붙이기 1 · 3 · 5 · 8걸음의 끝까지 성공률 — 게이트 없음과 게이트(틀린 출력의 90%를 알아봄) + 한 번 다시. 계산값과 모의(반복 200000, seed 31), 평균 호출 수.
- B. 다수결 — 한 번의 정답률 0.70 · 0.40, 표 1 · 3 · 5 · 9개, 독립으로 틀림(계산 · 모의)과 절반의 경우에 함께 틀림(모의), 반복 200000, seed 32.
- C. 도구 턴 4 · 12 · 60번을 한 문맥과 서브에이전트 2 · 4개로 돌릴 때의 누적 입력 토큰 · 가장 큰 문맥 · 주 에이전트의 마지막 문맥 · 호출 수(난수 없음, 토큰 크기는 예시).
- D. 손으로 만든 대화 일곱 항목을 세 방식(이력 전체 · 도구 항목을 걸러냄 · 위임 글만)으로 넘길 때 받는 쪽이 보는 것.
- E. A2A 작업의 상태 모형(명세의 상태 · 오류 이름)과 같은 `messageId`의 재전송 — 겹침을 보지 않을 때와 볼 때.
- 돌리지 못한 것: 실제 모델로 돈 워크플로와 서브에이전트, OpenAI Agents SDK의 넘겨주기, Claude Code의 서브에이전트, A2A 서버와 SDK(패키지를 새로 받지 않았다). 이 대목은 문서와 글을 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "6. 에이전트를 쓸지 — 고정 경로와의 선택"의 끝이나 "관련 주제·근거"의 후속 목록에 `[31편](../31-agent-workflow-patterns-and-multi-agent/2-summary.md) — 고정 경로의 꼴 다섯, 서브에이전트, 넘겨주기, A2A`.
- `cs/ai-engineering/29-context-engineering-and-agent-memory/2-summary.md` — "3. 덜어내는 자리는 넷이다"의 "④는 이 글에서 한 줄만 다룬다" 줄 끝에 `[31편] 6절 — 서브에이전트로 문맥 나누기`.
- `cs/ai-engineering/30-agent-evaluation/2-summary.md` — "관련 주제·근거"의 "후속·연결"에 `[31편] — 여러 에이전트의 길은 돌릴 때마다 다르다: 끝난 뒤의 상태로 채점`.
- `cs/ai-engineering/21-mcp-protocol/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[31편] 9절 — 에이전트끼리의 규약 A2A와 MCP의 나눔`.
- `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md` — "관련 주제·근거"에 `[31편] — 일을 맡긴 서브에이전트 · 다른 에이전트의 문맥 경계`.
- `cs/ai-engineering/13-model-routing-and-fallback/2-summary.md` — "2. 라우팅 방식 셋"이나 "관련 주제·근거"에 `[31편] 3절 — 프롬프트와 도구를 가르는 갈래`.
- `cs/ai-engineering/25-ai-symptom-index/2-summary.md` — 에이전트 반복 · 비용 급증의 줄에 31편(단순한 요청에 호출 수십 번 · 맡긴 일이 두 번 됨). 증상 지도의 칸을 고치는 일이라 검증 작업의 몫이다.
- `cs/distributed/23-orchestration-vs-choreography/2-summary.md` — "관련 주제·근거"의 후속 목록에 `ai-engineering/31 — 조정자가 모델일 때: 오케스트레이터와 워커`.

### 확인하지 못한 것

- 제품 문서(Claude Code의 서브에이전트 · OpenAI Agents SDK)는 2026-12-31의 문서를 옮긴 것이고 실행해 확인하지 않았다. OpenAI 쪽은 릴리스 태그가 아니라 저장소 `main`의 문서다. 판에 따라 바뀌는 대목(겹쳐 띄우는 깊이의 기본값 · 필터 이름)에는 글에 확인 날짜를 적었다.
- A2A 명세 글의 머리는 "Latest Released Version 1.0.0"이라고 적고 저장소의 릴리스 태그는 v1.0.1까지 있다. 글은 태그 둘의 날짜를 적고 v1.0.1 태그의 글을 읽었다고 밝혔다. 태그 뒤 `main`에 쌓인 변경은 보지 않았다. `a2a-protocol.org`의 렌더링된 페이지가 어느 판을 보여 주는지는 대조하지 않았다.
- A2A 명세의 표 일부는 proto에서 만들어지는 자리(`proto_to_table`)라 글에는 표가 없다. 작업 상태는 `a2a.proto`의 `TaskState`에서 읽었다. 글이 적은 상태 이름은 명세 본문이 쓰는 소문자 꼴(`input-required`)과 proto의 열거 이름(`TASK_STATE_INPUT_REQUIRED`)을 줄인 것이다.
- Anthropic 글의 수치(90.2% · 80% · 95% · 4배 · 15배 · 90%)는 Anthropic 내부 평가와 자료의 값이고 재는 법은 원문에 없다. 글에 그렇게 적었다. 2025년 6월의 모델(Opus 4 · Sonnet 4) 기준이다.
- Cognition 글은 2025년 6월의 주장이다. 같은 저자의 후속 글(2026-04-22)은 출처 대조 때 찾아 글에 더했다.
- 논문 2503.13657은 초록만 열었다. "프레임워크 일곱 · 기록 1,600여 · 유형 14 · 갈래 셋"과 유형을 기록 150개의 분석에서 뽑았다는 것은 초록의 문장이다.
- 해석으로 밝힌 곳: 오케스트레이터와 워커의 호출 수가 고정되지 않는다는 것, 분류 결과를 닫힌 값으로 받고 기본 갈래를 둔다는 것, 조정자와의 견줌, 평가자와 "함께 틀림"의 이어짐, 실험 C의 수와 "약 15배"의 관계, Anthropic과 Cognition의 조건이 겹친다는 읽기, 다시 보내기 전에 작업을 조회하라는 대처.
- 실험 다섯은 모형이다. A의 "게이트가 틀린 출력의 90%를 알아본다", B의 "절반의 경우에 함께 틀린다", C의 "일이 고르게 독립으로 나뉜다", D의 "받는 쪽이 기본값으로 정한다", E의 에이전트 동작은 가정이고 글에 밝혔다.
- 단계 학습(`4-study.md`)은 검사기만 통과시켰고 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 모델이 2026-12-31에 원문을 새로 받아 대조했다 — Anthropic 글 둘, Cognition 글 둘, OpenAI Agents SDK 문서 둘, Claude Code 문서, A2A 태그 v1.0.1의 명세 · proto · 문서 · README와 릴리스 목록, 논문의 초록. 정리 글의 사실 문장(어림으로 110개쯤)과 질문 · 정답 · 단계 학습을 보았다. 실험 다섯은 같은 소스를 JDK 21.0.5로 다시 돌려 출력이 앞선 출력과 같았다. 고친 내용은 열하나다. (1) 논문의 실패 유형 14개는 기록 1,600여 개가 아니라 150개의 분석에서 나왔고 1,600여 개는 표시를 단 자료의 크기다. (2) 응답을 받지 못한 첫 메시지는 서버가 만든 `contextId`도 모르므로 `contextId`로만 조회하라던 대처를 상태 · 시각으로 좁히는 길까지 고침. (3) `SendMessage`가 기본으로 작업이 끝나거나 멈출 때까지 기다린다는 것(3.2.2절)과, 바로 돌려준다는 3.1.1절 · 3.3.3절과 말이 엇갈린다는 것을 더함. (4) 서브에이전트가 깨끗한 창에서 시작한다는 말에 fork의 예외를 더함. (5) Cognition 글이 답만 하는 서브에이전트도 병렬로 돌리면 답이 엇갈릴 수 있다고 적은 대목을 더함. (6) 같은 저자의 후속 글(2026-04-22)을 찾아 쓰기를 한 줄로 두는 구조와 읽기 전용 서브에이전트를 더함. (7) 평가자가 같은 모델이면 함께 틀린다던 단정을 낮추고 후속 글의 반례를 더함. (8) 투표가 "따로 틀릴 때만" 듣는다는 말은 실험 B(함께 틀림 0.5에서도 70% → 80.1%)와 어긋나 "따로 틀리는 만큼만"으로 고침(실험 절의 제목 포함). (9) 끝난 뒤의 상태로 평가하라는 말의 범위를 원문(부록은 상태를 바꾸는 에이전트)에 맞춤. (10) 플래피 버드의 예가 원문에서는 두 번에 나뉜다는 것을 밝힘. (11) 릴리스 태그의 범위(1.x)와 BrowseComp의 "분산"을 바로잡음. 정답 넷(5 · 7 · 9 · 10)을 같은 내용으로 맞췄고, 단계 학습에는 빠져 있던 4절의 읽기 전 질문을 더했다. 남은 약한 곳: 제품 문서의 동작은 실행해 보지 않았고 판에 따라 바뀐다. 실험 다섯은 결과가 설정에서 거의 정해지는 모형이다. Anthropic의 수치는 2025년 6월의 내부 값이다.

## 33-rag-evaluation — RAG 평가 (2026-12-31)

### 범위

- 넷: 검색 지표(hit@k · recall@k · MRR · nDCG)가 각각 보는 것과 못 보는 것, 생성 지표(충실도 · 답 관련성 · 정답 일치)와 출처 지표(출처 재현율 · 정밀도)를 나눠 재기, 평가셋의 문항에 적을 것, 틀린 답을 처음 끊긴 단계에 귀속하기. 조사하다 범위에 더한 것은 둘이다 — 판정 표의 구멍(판정하지 않은 문서가 무관으로 세지는 것)과 판정자로 낸 지표의 한계.
- 읽는 자리는 19 뒤다. 커리큘럼에는 새 소절 "22.14 RAG 평가"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다.
- 파일: `1-question.md`(10문항 — 자료를 쓰는 질문 셋은 자료를 질문의 몸 안에 넣음) · `2-summary.md`(442줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 N1) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 nDCG · RAGAS · faithfulness · groundedness · 충실도 · recall@ · MRR · qrels를 찾았다. 평가 지표로 다룬 글은 `ai-engineering/15` · `16` · `17` · `19`뿐이고(`testing/` 쪽의 "충실도"는 테스트 대역의 뜻), nDCG · 충실도 · 출처 지표 · 단계 귀속의 집계를 다룬 글은 없어 주제를 썼다.
- 일부가 다뤄져 있어 짧게 쓰고 가리킨 것.
  - `ai-engineering/15` 적용 1절 — "답이 틀렸을 때 — 어느 단계인가"의 물음 넷과 남길 로그. 이 글은 그 물음을 문항마다 세는 규칙과 집계로 이었다. 점수 임계값과 거절 경로(3절), 출처의 형식 검증(실험 2)은 가리키기만 했다.
  - `ai-engineering/17` 실험 1 · 2 — recall@10 · MRR · hit@N의 뜻과 쓰임. 뜻은 다시 풀지 않고 넷이 구별하지 못하는 것만 실험으로 보였다.
  - `ai-engineering/19` — 골든셋 · 회귀셋 · 보류셋, 표준오차와 짝지은 비교, 판정자의 편향, 군집, 게이트. 전부 가리켰고 RAG에서 더 붙는 것(정답 청크 ID · 말뭉치의 판 · 답 없는 질문)만 썼다.
  - `ai-engineering/16` 적용 2절 — 근사 탐색의 recall(정확 탐색과 견준 값). 기준이 다르다는 한 줄로 가리켰다.
- 다시 정의하지 않고 가리킨 것: 색인의 신선도(`18`) · 질의 로그와 운영 신호(`23`) · 정밀도와 재현율의 일반 정의(`data-analysis/32`) · 임베딩 코사인(`05`).
- 쓰지 않은 것: 특정 평가 도구의 사용법(커리큘럼의 "다루지 않는 것"), MAP · bpref 같은 다른 검색 지표, 잡음 문서에 대한 견딤(Ragas의 Noise Sensitivity · RGB의 나머지 능력), 여러 턴 대화의 평가.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- Es 외 "RAGAS: Automated Evaluation of Retrieval Augmented Generation"(arXiv 2309.15217 v1) — HTML 판에서 태그를 지워 초록 · 3절 · 4절 · 5절과 표 1을 읽음. <https://arxiv.org/abs/2309.15217>
- Ragas 문서 — 저장소 `explodinggradients/ragas`의 릴리스 목록(`gh api`, 최신 v0.4.4 · 2026-11-14)과 태그 v0.4.4의 `docs/concepts/metrics/available_metrics/`(`faithfulness.md` · `answer_relevance.md` · `context_precision.md` · `context_recall.md` · `index.md`) · `docs/concepts/test_data_generation/rag.md`. <https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/>
- `trec_eval` — 저장소 `usnistgov/trec_eval`의 `main`에서 `m_ndcg.c` · `m_ndcg_cut.c` · `m_recip_rank.c` · `m_recall.c` · `m_success.c` · `form_res_rels.c`(지표의 설명 글과 계산 코드). <https://github.com/usnistgov/trec_eval>
- Thakur 외 "BEIR"(arXiv 2104.08663 v4) — HTML 판에서 3.3절과 6절 · 표 4. <https://arxiv.org/abs/2104.08663>
- Liu 외 "Evaluating Verifiability in Generative Search Engines"(arXiv 2304.09848 v2) — 초록, 본문에서는 평가한 제품 넷의 이름만 확인. <https://arxiv.org/abs/2304.09848>
- Gao 외 "Enabling Large Language Models to Generate Text with Citations"(ALCE, arXiv 2305.14627 v2) — HTML 판에서 3.3절. <https://arxiv.org/abs/2305.14627>
- Barnett 외 "Seven Failure Points When Engineering a Retrieval Augmented Generation System"(arXiv 2401.05856 v1) — 초록과 HTML 판의 5절. <https://arxiv.org/abs/2401.05856>
- TruLens 문서 "The RAG Triad". <https://www.trulens.org/getting_started/core_concepts/rag_triad/>
- 초록 페이지만: arXiv 2309.01431 v2(RGB) · 2311.09476 v2(ARES) · 2305.14251 v2(FActScore).

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · Linux x86_64 · 단일 파일 `RagEval.java`(표준 라이브러리만) · 2026-12-31. 두 번 돌려 출력이 같았다. 다섯 모두 실제 검색기와 LLM을 부르지 않는 모형이거나 손으로 만든 자료다.

- A. 판정 표(d1 = 2 · d2 = 1 · d3 = 1)와 순위 목록 여섯 개의 hit@5 · recall@5 · RR · nDCG@5(`trec_eval`과 같은 이득 · 할인).
- B. 판정 표를 만드는 법 셋(참값 · 한 검색기의 상위 10만 · 두 검색기를 모아)에 따른 두 검색기 모형의 recall@10과 판정되지 않은 문서의 비율(질문 2000, seed 33).
- C. 단계마다의 확률을 예시로 둔 파이프라인 모형의 끝 정답률 · 단계별 통과 수 · 한 단계만 고친 값(질문 1000, seed 34).
- D. 손으로 레이블한 답 일곱 개의 충실도 · 출처 재현율 · 출처 정밀도.
- E. 손으로 만든 질의 로그 여덟 줄을 단계에 귀속하는 함수.
- 돌리지 못한 것: 실제 검색기와 LLM, Ragas · TruLens · `trec_eval`의 실행, LLM 판정자와 NLI 모델(패키지를 새로 받지 않았다). 이 대목은 논문과 문서를 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/15-rag-pipeline/2-summary.md` — "적용 — 풀어나가는 법"의 "1. 답이 틀렸을 때 — 어느 단계인가" 끝에 `[33편](../33-rag-evaluation/2-summary.md) — 이 물음 넷을 문항마다 세어 단계에 귀속하기`.
- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — "2. 평가 체계를 처음 만들 때"의 "RAG 시스템이면 검색 단계와 생성 단계를 나눠 채점한다" 줄 끝에 `[33편] — 검색 지표와 생성 지표, 판정 표의 구멍`. "관련 주제·근거"의 후속 목록에도 한 줄.
- `cs/ai-engineering/17-hybrid-search-and-reranking/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[33편] 2 · 3절 — 검색 지표가 구별하지 못하는 것, 판정하지 않은 문서`.
- `cs/ai-engineering/16-vector-index-ann/2-summary.md` — "2. recall을 운영에서 재기"에 `[33편] — 정답 청크 기준의 recall(정확 탐색 기준과 다른 것)`.
- `cs/ai-engineering/18-index-freshness-and-reembedding/2-summary.md` — "관련 주제·근거"에 `[33편] 4절 — 낡은 문서를 충실하게 옮긴 답은 충실도로 잡히지 않는다`.
- `cs/ai-engineering/23-llm-observability-and-cost/2-summary.md` — "5. 품질 신호"에 `[33편] 6절 — 기준 답 없이 재는 지표를 운영 표본에`.
- `cs/ai-engineering/25-ai-symptom-index/2-summary.md` — "검색이 엉뚱함" · "평가 점수 흔들림"의 줄에 33편. 증상 지도의 칸을 고치는 일이라 검증 작업의 몫이다.
- `cs/ai-engineering/30-agent-evaluation/2-summary.md` — "관련 주제·근거"의 연결 목록에 `[33편] — 검색이 낀 시스템의 단계별 평가`.

### 확인하지 못한 것

- Järvelin · Kekäläinen(2002)의 nDCG 논문은 열지 못했다. nDCG의 식(이득 = 등급, 할인 = log2(순위 + 1))은 `trec_eval`의 소스에서 읽었고 글에 그렇게 적었다. 이득을 `2^등급 − 1`로 두는 변형은 출처 없이 계산으로만 견주었다("구현마다 다를 수 있다"의 근거는 `trec_eval`이 이득을 명령줄에서 바꿀 수 있게 한 것).
- 스탠퍼드의 정보 검색 교재(온라인 판)는 서버가 응답하지 않아 열지 못했다. 풀링의 설명은 BEIR 6절과 `trec_eval`의 주석에 기댔다. MRR의 기원(TREC의 질의응답 트랙)은 보고서 PDF에서 글자를 뽑지 못해 글에 쓰지 않았다.
- `trec_eval`은 릴리스 태그가 아니라 저장소 `main`의 소스를 읽었고 실행하지 않았다. 판정 표에 없는 문서가 지표마다 무관으로 계산되는 경로는 `m_recip_rank.c`의 비교와 `form_res_rels.c`의 주석까지만 읽었다.
- RAGAs 논문의 일치율(0.95 · 0.78 · 0.70)은 2023년의 모델(gpt-3.5-turbo-16k)과 위키백과 50쪽의 값이다. Liu 외의 51.5% · 74.5%도 2023년의 제품의 값이다. 글에 그렇게 적었다.
- Ragas 문서는 태그 v0.4.4의 문서를 읽었고 실행하지 않았다. 문서의 Context Recall 예는 기준 답 "에펠탑은 파리에 있다"와 검색된 문맥 "파리는 프랑스의 수도다"에 1.0을 출력으로 싣는데, 이 값이 정의와 맞는지는 확인하지 못해 글에 쓰지 않았다.
- RGB · ARES · FActScore는 초록만 열었다.
- 해석으로 밝힌 곳: TruLens의 근거성과 충실도가 같은 것을 가리킨다는 읽기, recall의 평균이 잘 되지 않는 까닭, 상위 k를 다 넣는 RAG에서 recall이 먼저라는 것, 합성 질문이 어휘 검색에 유리하다는 것, 판정자 지표는 차이로 본다는 것, 검색 설정을 고를 때 검색 지표만 다시 돌린다는 것.
- 실험 다섯은 모형이거나 손으로 만든 자료다. B의 "두 검색기가 독립으로 찾는다" · "무관 문서가 0.7의 확률로 겹친다", C의 단계별 확률은 가정이고 글에 밝혔다. C의 출력 가운데 설정을 되풀이한 두 줄은 글에서 줄였다고 적었다. D와 E의 레이블은 손으로 적은 것이다.
- 문항 수 "50~100개"는 시작하는 크기의 예시로 적었고 출처가 없다.
- 단계 학습(`4-study.md`)은 검사기만 통과시켰고 사이트의 읽기로는 확인하지 않았다.

### 출처 대조

다른 모델이 2026-12-31 기준으로 원문을 새로 받아 대조했다 — RAGAs · BEIR · ALCE · Liu 외 · Barnett 외의 본문(HTML 판), RGB · ARES · FActScore의 초록, Ragas 태그 v0.4.4의 문서 다섯과 릴리스 목록, `trec_eval` `main`의 소스, TruLens 문서. 정리 글의 사실 문장(어림으로 100개쯤)과 질문 · 정답 · 단계 학습을 보았다. 논문의 수치와 정의는 원문과 같았고, 실험 다섯은 같은 소스를 JDK 21.0.5로 다시 돌려 출력이 앞선 출력과 같았다. 고치거나 단서를 더한 내용은 열둘이다. (1) qrels가 "파일 이름에서 온 말"이라는 유래는 근거가 없어 `trec_eval`이 부르는 형식의 이름으로 고침. (2) 이득을 `2^등급 − 1`로 두면 nDCG가 "달라진다"를 "달라질 수 있다"로 낮춤(이상적인 차례는 어느 쪽이든 1). (3) 판정 표에 없는 문서를 무관으로 다루는 것은 `trec_eval`의 도움말에 따르면 대부분의 지표이고 모두는 아니라는 것을 더함(위의 "확인하지 못한 것" 가운데 이 경로는 `trec_eval.c`의 도움말로 확인됨). (4) 풀링한 판정 표의 recall이 높게 나온다는 말을 판정에 결과를 낸 검색기로 좁힘. (5) Liu 외의 출처 재현율은 분모가 검증할 만한 문장이라는 것(2.3절)을 더함. (6) ALCE의 출처 정밀도는 문장의 재현이 1일 때만 1이 된다는 조건을 더함. (7) 실험 D에 여러 인용이 나눠 받치는 경우가 없다는 것을 밝힘. (8) 문맥 지표가 모두 LLM 판정자의 값이라던 말에 청크 ID로 세는 문맥 재현율의 예외를 더함. (9) 문서에서 출발한 평가셋에도 같은 답을 담은 다른 청크가 판정되지 않은 채 남는다는 것을 더함. (10) Barnett 외의 실패 지점을 단계에 맞춘 것이 해석임을 밝힘. (11) "근거 없이 맞음"은 문서가 바뀌면 틀린다던 단정을 낮추고, 평가셋에 빠진 청크를 받고 맞힌 답도 여기에 세진다는 것을 더함. (12) 프롬프트로 얻을 몫이 52개 안쪽이라던 정답 10은 거절 누락 50개를 빠뜨린 것이라 102개까지로 고침(정리 글의 장애 1에도 같은 수를 적음). 정답 셋(3 · 7 · 10)과 단계 학습의 요소 하나를 같은 내용으로 맞췄다. 남은 약한 곳: 실험 다섯은 결과가 설정에서 거의 정해지는 모형이거나 손으로 만든 자료이고, 실제 검색기 · 판정자로 잰 값이 없다. 판정자와 사람의 일치율은 2023년의 작은 자료의 값 하나에 기댄다.

## 34-ai-risk-governance-and-fairness — AI 위험 관리와 공정성 (2026-12-31)

### 범위

- 넷: 용도가 정하는 위험 등급과 등급마다의 의무(EU AI Act의 단계별 적용), 위험 관리 틀(NIST AI RMF의 네 기능), 편향이 들어오는 자리와 공정성 기준의 맞바꿈, 설명 가능성. 조사하다 범위에 더한 것은 셋이다 — AI Act의 날짜를 옮긴 개정(규정 (EU) 2026/1744), 한국 인공지능기본법의 고영향 인공지능(학습자가 닿는 법이라 한 문단), 사람의 감독과 자동화 편향(장애 시나리오 하나).
- 읽는 자리는 22 뒤다. 커리큘럼에는 새 소절 "22.15 AI 위험 관리와 공정성"을 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(10문항 — 자료를 쓰는 질문 일곱은 자료를 질문의 몸 안에 넣음) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 N1) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 공정성 · fairness · AI Act · AI RMF · 편향 · 설명 가능을 찾았다. "공정성"은 운영체제의 스케줄링 · 락과 혼잡 제어의 뜻으로만 나왔고, "편향"은 표본 편향(`data-analysis/02`) · 선택 편향(`ai-engineering/01`) · 판정자 편향(`ai-engineering/19`)이었다. AI Act · AI RMF · 공정성 기준 · 설명 가능성을 다룬 글은 없어 주제를 그대로 썼다.
- 일부가 다뤄져 있어 짧게 쓰고 가리킨 것.
  - `data-analysis/32` — 혼동 행렬 · TPR · FPR · 정밀도 · 임계값 · 보정. 정의는 다시 풀지 않고 "집단마다 따로 그린다"만 더했다.
  - `data-analysis/02` — 표본 추출의 편향. 일곱 자리 가운데 표현 편향으로 가리키고, 표본을 고쳐도 남는 자리(역사적 · 측정 · 평가 · 배치)를 썼다.
  - `ai-engineering/19` — 평가셋 · 표준오차 · 짝지은 비교. 집단별 지표의 표본 수와 짝 프롬프트 비교에서 가리켰다.
  - `engineering-practice/17` — 법령이 바뀌는 것을 조문 대조로 따라가는 방법. 장애 시나리오 6에서 가리켰다.
- 다시 정의하지 않고 가리킨 것: 민감 정보의 분류와 보존(`security/27`) · 요청 로그(`ai-engineering/23`) · 로지스틱 회귀(`data-analysis/22`) · 사고 사례(`ai-engineering/26`).
- 쓰지 않은 것: 적합성 평가와 CE 표시의 절차, 범용 AI 모델의 실천 강령, 공정성을 맞추는 학습 알고리즘(재가중 · 제약 최적화), 반사실적 공정성과 개인 공정성, LIME · 주의 가중치 같은 다른 설명 방법, ISO/IEC 42001, 생성 모델의 표상 해악.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- 규정 (EU) 2024/1689 — EUR-Lex의 관보 HTML에서 제2 · 3 · 5 · 6 · 9 · 10 · 12 ~ 15 · 26 · 50 · 51 · 53 · 55 · 86 · 99 · 113조와 부속서 III. <https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689>
- 규정 (EU) 2026/1744 — EUR-Lex가 두 번째 요청부터 빈 응답(HTTP 202)을 주어 EU 출판국의 Cellar(`publications.europa.eu/resource/celex/32026R1744`)에서 같은 관보 XHTML을 받았다. 머리(날짜 · 관보 2026-07-24), 제1조 5 ~ 9 · 38 ~ 40항, 제4조. <http://data.europa.eu/eli/reg/2026/1744/oj>
- 유럽연합 집행위원회 "AI Act" 안내 페이지 — 적용 일정과 개정의 발효일. <https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai>
- artificialintelligenceact.eu의 일정 페이지와 제113조 페이지(Future of Life Institute — 2차 자료). 개정이 있다는 것을 여기서 처음 알았고, 날짜는 위의 관보 원문으로 확인해 적었다.
- 인공지능 발전과 신뢰 기반 조성 등에 관한 기본법 — 국가법령정보센터의 현행 본문(법률 제21311호, 2026-07-21 시행)에서 제2조 · 제31조 · 제34조 · 제35조 · 제43조와 제정 부칙 제1조. <https://www.law.go.kr/법령/인공지능발전과신뢰기반조성등에관한기본법>
- NIST AI 100-1(AI RMF 1.0) PDF — 1.1 · 1.2.2절, 3절과 3.5 · 3.7절, 5절, 표 3 · 4의 MEASURE 2.11 · MANAGE 1.3 · 1.4. <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf>
- NIST의 AI RMF 안내 페이지와 2.0 초안 PDF(NIST SP 2400-101 IPD, 2026-12-09) — 검토자 안내, 표지, 목차, 3.7 · 3.8절, 2부 들머리와 MEASURE 표의 제목. 분석이 "요약 도구로만 봤다"고 남긴 것을 원문으로 확인했다. <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf>
- NISTIR 8312(원칙 넷의 정의) · NIST SP 1270(표지 · 날짜 · 체계적 편향의 절 머리) · NIST AI 600-1(받기만 하고 글에는 쓰지 않음).
- arXiv: 1901.10002 v5(3절) · 1610.02413 v1(1절 · 정의 2.1 · 2.2) · 1703.00056 v1(초록 · 식 2.6과 그 뒤 문단) · 1609.05807 v2(초록 · 세 조건 · 정리 1.1) · 1705.07874 v2(3절의 성질 셋 · 정리 1) · 1811.10154 v3(초록 · 1절) — PDF를 글자로 바꿔 읽음. 1810.03993 v2는 초록만.
- 29 CFR 1607.4(D) — eCFR의 렌더러 API로 받은 조문. <https://www.ecfr.gov/current/title-29/section-1607.4>

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · Linux x86_64 · 단일 파일 `FairnessLab.java`(표준 라이브러리만) · 2026-12-31. 두 번 돌려 출력이 같았다. 셋 모두 손으로 만든 모형 자료다.

- A. 기저율이 다른 두 집단(약 0.5 · 0.3)과 만들 때부터 보정된 점수 — 임계값을 정하는 법 셋(같은 임계값 · 승인율을 맞춤 · TPR을 맞춤)에 따른 승인율 · TPR · FPR · PPV, Chouldechova의 관계식을 센 값으로 확인(집단마다 20000명, seed 107).
- B. 옛 결정(한 집단에 더 높은 기준)을 레이블로 학습한 로지스틱 회귀 둘 — 실력 + 구역(집단과 90% 같은 대리 변수) / 실력만. 승인율의 비, 자격 있는 사람의 승인율, 옛 결정 · 참 자격과의 일치(학습 20000 · 시험 20000, seed 108).
- C. B의 모델에서 신청자 둘의 승인 확률을 정확한 섀플리 값으로 나누기(특성 둘 — 부분집합 넷, 배경 표본 500명).
- 돌리지 못한 것: 실제 자료(COMPAS 등)의 재분석, SHAP · LIME · Fairlearn 같은 라이브러리의 실행, LLM의 짝 프롬프트 비교(패키지와 자료를 새로 받지 않았다). 이 대목은 논문을 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[34-ai-risk-governance-and-fairness](../34-ai-risk-governance-and-fairness/2-summary.md) — 공격자가 없어도 생기는 위험: 위험 등급과 의무, 공정성, 설명`.
- `cs/engineering-practice/17-legal-standards/2-summary.md` — "관련 주제·근거"의 후속 · 연결 목록에 `[ai-engineering/34](../../ai-engineering/34-ai-risk-governance-and-fairness/2-summary.md) — AI 시스템에 붙는 법의 의무(EU AI Act · 인공지능기본법)`.
- `cs/data-analysis/02-sampling-and-bias/2-summary.md` — "관련 주제·근거"에 `[ai-engineering/34] — 표본을 고쳐도 남는 편향(역사적 · 측정 · 평가 · 배치)`.
- `cs/data-analysis/32-classification-metrics-and-thresholds/2-summary.md` — "적용 3. 알림 규칙 · 가드레일 · 판정자를 분류기로 읽는다" 끝이나 "관련 주제·근거"에 `[ai-engineering/34] — 혼동 행렬을 집단마다 그렸을 때의 공정성 기준`.
- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[34편] — 평가 지표를 집단마다 내기`.
- `cs/ai-engineering/26-ai-incidents/2-summary.md` — "관련 주제·근거"에 한 줄.

### 확인하지 못한 것

- EU AI Act는 관보의 원문 둘(2024/1689와 그것을 고친 2026/1744)을 따로 읽어 맞춰 적었다. 통합본(consolidated text)은 EUR-Lex가 응답하지 않아 열지 못했다. 2026/1744가 고친 조문 가운데 이 글이 인용한 것은 제4 · 4a · 5 · 6 · 10 · 99 · 111 · 113조만 대조했다 — 제26 · 50 · 86조에는 이 개정이 본문을 바꾼 항이 없다고 읽었지만(개정 목록에 제50조 7항의 교체만 있음) 통합본으로 다시 볼 만하다.
- 개정의 발효일 2026-07-27은 집행위원회 안내 페이지의 문장이다. 관보는 "공포 뒤 사흘째 되는 날"이라고만 적고 공포일이 2026-07-24다.
- 인공지능기본법의 시행령과 고시(고영향 인공지능의 판단 기준, 조치의 세부)는 열지 않았다. 제정법의 시행일은 부칙의 문장("공포 후 1년이 경과한 날")만 옮기고 날짜로 풀어 적지 않았다.
- NIST 2.0 초안은 머리 · 목차 · 3.7 · 3.8절 · 2부 들머리만 읽었다. 하위 범주가 1.0과 어떻게 달라졌는지는 대조하지 않았고 글에도 쓰지 않았다. 초안이라 확정본에서 바뀔 수 있다.
- NIST SP 1270은 본문을 읽지 않았다. 편향의 세 범주는 AI RMF 1.0의 3.7절에서 옮겼다.
- Chouldechova의 COMPAS 수치(재범률 51% · 39%)는 논문의 문장이고 원자료로 다시 세지 않았다. ProPublica의 기사는 열지 않았다.
- Suresh · Guttag의 일곱 자리의 한국어 이름(역사적 · 표현 · 측정 · 집계 · 학습 · 평가 · 배치 편향)은 이 글이 옮긴 말이다. 굳은 번역어가 있는지는 확인하지 않았다.
- 질문 10의 로그 숫자(검토 12,400건 · 87건 · 6초)와 위험 대장의 값은 설명을 위해 만든 예시다.

### 출처 대조

다른 모델이 2026-12-31 기준으로 원문을 새로 받아 대조했다 — AI Act 원문과 통합본(2026-07-27 기준), 규정 (EU) 2026/1744, 집행위원회 안내 페이지, 인공지능기본법 현행 본문, NIST AI 100-1 · SP 2400-101 초안과 안내 페이지 · SP 1270 · NISTIR 8312, 논문 여섯의 본문과 하나의 초록, 29 CFR 1607.4. 정리 글의 사실 문장(어림으로 120개쯤)과 질문 · 정답 · 단계 학습을 보았다. 날짜 · 조문 번호 · 과징금 · 논문의 수치는 원문과 같았고, 실험 셋은 같은 소스를 JDK 21.0.5로 다시 돌려 출력이 글과 같았다. 고치거나 단서를 더한 내용은 열다섯이다. (1) 점수가 보정돼 있으면 예측 동등에 가깝게 된다는 말은 일반으로 성립하지 않아(보정된 점수에 같은 임계값을 써도 PPV가 0.9와 0.5로 갈리는 예가 있다) 다른 조건이라고 고치고 정답 6도 맞춤. (2) PPV가 같으면 FPR과 FNR이 함께 같을 수 없다는 말에 PPV가 0과 1 사이라는 조건을 더함(질문 7 · 정답 7 포함). (3) 제6조 3항의 예외는 셋이 아니라 넷이고 유의미한 위험이 없을 것이 바탕임을 더함. (4) 제6조 1항에 제품 자체인 경우를 더함. (5) 제공자의 뜻에 자기가 쓰려고 쓰기 시작하는 경우를 더함(단계 학습의 바꾼 질문 2가 여기에 기댄다). (6) 네 층이 겹칠 수 있다는 것(제50조 6항)을 더함. (7) 챗봇 고지에 분명한 경우의 예외를 더함. (8) 적용 범위를 쓰이는 곳만으로 정한다던 말에 EU 안의 배포자(제2조 1항 b호)를 더함. (9) NIST의 위험의 뜻이 EU 법보다 넓다는 것을 적음. (10) 고영향 인공지능의 정의에서 빠진 "위험을 초래할 우려"를 넣음. (11) 근거 없던 배포자의 한국어 번역 이야기를 지우고 한국 법의 "이용자"와의 차이로 바꿈. (12) 의무가 거의 없는 예에서 근거 없는 "추천"을 뺌. (13) 실험 B의 옛 결정에 흔들림이 든 것과, 참 자격과의 일치도 편향을 배운 모델이 조금 높다는 것(0.854 대 0.842)을 밝힘. (14) 감독은 실제로 뒤집을 때에만 감독이라던 단정을 낮추고 정답 10에 비율만으로는 판단하지 못한다는 것을 더함. (15) 평가 편향에서 전체 평균만 보는 것은 원인이 아니라 더 심하게 하는 것으로 고침. 답을 그대로 말하던 힌트 둘(질문 4 · 7)도 고쳤다. 위의 "확인하지 못한 것" 가운데 둘은 풀렸다 — 통합본으로 보니 제26 · 86조는 바뀌지 않았고 제50조는 7항만 바뀌었으며, SP 1270의 세 범주는 2.1.2절에 있다. 남은 약한 곳: 인공지능기본법의 시행령과 고시를 보지 않아 과태료의 실제 부과나 고영향의 판단 기준은 알 수 없다. 실험 셋은 모두 손으로 만든 모형이다.

## 35-reasoning-models-and-thinking-budget — 추론 모델과 생각 예산 (2026-12-31)

### 범위

- 답 앞에 생각 토큰을 쓰는 모델을 부르는 쪽에서 달라지는 것 넷: 생각 토큰이 출력 상한 · 문맥 창 · 요금에 세지는 법, 얼마나 생각할지를 정하는 손잡이(고정 예산 · 노력 수준 · 적응형 · 끄기)와 함께 바뀌는 요청 칸, 첫 토큰과 첫 답 글자가 갈리는 시간과 타임아웃, 생각 블록의 스트림 · 돌려보내기 · 이어 쓰기.
- 읽는 자리는 07 뒤다. 폴더 번호는 35라 커리큘럼에 새 소절 "22.16 추론 모델과 생각 예산"을 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(10문항 — 자료를 쓰는 질문 여덟은 자료를 질문의 몸 안에 넣음) · `2-summary.md`(414줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.
- 작업이 한 번 끊겼다. 조사 · 실험 · 정리 글까지 된 상태에서 이어 받아, 정리 글의 사실 문장을 받아 둔 원문과 다시 맞춰 본 뒤(고친 것 하나 — 아래 "확인하지 못한 것"의 첫 줄) 질문 · 정답 · 단계 학습 · 목록 · 이 기록을 썼다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 생각 토큰 · 추론 토큰 · 추론 모델 · 생각 예산 · thinking · reasoning · `budget_tokens` · `<think>` · chain of thought를 찾았다. 걸린 것은 `ai-engineering/11`의 한 줄("도구 호출 · extended thinking 블록은 부분 복구가 안 된다")뿐이고, 나머지는 다른 뜻의 낱말(베이즈적 사고 · 연구소 이름 · 논문 제목)이었다. 깊게 다뤄진 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 토큰을 하나씩 뽑는 고리와 샘플링 파라미터(`ai-engineering/07`) · TTFT와 TPOT(`ai-engineering/10`) · 중단 사유 · 타임아웃 층위 · 끊긴 스트림의 다시 하기(`ai-engineering/11`) · 접두 일치 캐시(`ai-engineering/12`) · 모델 라우팅(`ai-engineering/13`) · 도구 고리(`ai-engineering/20`) · 토큰 종류별 집계(`ai-engineering/23`) · 채팅 템플릿(`ai-engineering/28`) · 평가의 표본과 함정(`ai-engineering/19`) · 재시도(`reliability/06`) · 타임아웃의 층(`reliability/07`).
- 쓰지 않은 것: 생각을 잘 끌어내는 프롬프트 쓰는 법(`ai-engineering/42`의 몫), 추론 모델의 학습 방법, 생각 글을 감시에 쓰는 연구, 제공자별 요금표와 모델별 노력 수준의 전체 목록, 사이사이 생각(interleaved thinking)의 세부.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- Anthropic 문서(마크다운 원문) — "Thinking" · "Adaptive thinking" · "Thinking pricing" · "Thinking configuration" · "Thinking blocks" · "Thinking with tool use" · "Thinking context and caching" · "Thinking troubleshooting" · FAQ · "Extended thinking"과 그 참조 · 이전 안내 · 문제 해결 · "Effort" · "Streaming" · "Resumable Messages". 모델별 표, 예산 1,024와 폐기 예정, 노력 수준, 0–6 · 90–163토큰의 시험, 셈 예(2,000 · 3,000 · 500토큰), 64 · 505 · 583의 예, 돌려보내기의 표, 빈 이벤트와 LiteLLM, 21,333과 32,000. <https://platform.claude.com/docs/en/build-with-claude/thinking>
- OpenAI "Reasoning models" — 생각 토큰의 정의, `reasoning.effort`, `max_output_tokens`와 `incomplete`, 25,000토큰 권고, 머리말 권고, `reasoning.context`, 추론 항목이 빠지는 까닭(`prefix_mismatch` · `input_transformations`), 요약과 `encrypted_content`. <https://developers.openai.com/api/docs/guides/reasoning>
- Google "Gemini thinking" — `thinking_level`, `max_output_tokens`가 생각 토큰을 포함한다는 것과 상한에 닿았을 때, 서명, `total_thought_tokens`. <https://ai.google.dev/gemini-api/docs/thinking>
- vLLM `docs/features/reasoning_outputs.md`(`main` `3a5cc38a`) — `reasoning` 칸과 이름 바뀜의 경고, 모델별 기본, `thinking_token_budget`. <https://docs.vllm.ai/en/latest/features/reasoning_outputs/>
- llama.cpp `tools/server/README.md`(master `6ea86e84`) — `--reasoning-format` · `--reasoning-budget` · `--reasoning-budget-message` · `reasoning_content`. <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md>
- Ollama "Thinking" — `think` · `message.thinking` · 끌 수 없는 모델. <https://docs.ollama.com/capabilities/thinking>
- OpenTelemetry GenAI 규약(`semantic-conventions-genai` `main` `753c589d`) — 지표 `gen_ai.client.inference.usage.reasoning.output_tokens`(Development, 출력 토큰의 부분). <https://github.com/open-telemetry/semantic-conventions-genai>
- arXiv 초록 셋(본문은 열지 않았다) — 2201.11903(Wei 외) · 2501.12948(DeepSeek-R1) · 2505.05410(Chen 외).

### 돌린 실험과 돌리지 못한 것

llama.cpp b13876(`6ea86e841`) 배포 바이너리 · CPU(`-ngl 0 --threads 8`) · Qwen3 0.6B `Q4_K_M`(공개 저장소 `unsloth/Qwen3-0.6B-GGUF` 커밋 `50968a44`) · Python 3.12.3 표준 라이브러리 · Linux x86_64 · 2026-12-31. 스크립트는 `think_lab.py` 하나다.

- A. 출력 상한 64 – 2,048에서 중단 사유 · 생각 토큰 · 답 토큰(`temperature 0`, 세 번 돌려 출력 파일 셋이 글자까지 같음).
- B. 손잡이 다섯(기본 · 예산 128 · 예산 128 + 알림 문구 · 예산 0 · 템플릿으로 끔)의 토큰 수와 스트림의 시각(토큰 수는 세 번 같고 시간은 세 번의 범위).
- C. `reasoning_format: "none"`의 원문과 기본 설정의 두 칸, 생각을 끈 프롬프트의 끝.
- D. 생각을 넣은 기록과 뺀 기록의 프롬프트 토큰 수(`/apply-template` · `/tokenize` — 생성 없음).
- E. 두 걸음 셈 문제 20개(시드 35)를 설정 셋으로. 처음 채점은 `ANSWER` 줄의 수만 보았고, 대조 때 답 글의 마지막 수로도 채점해 결론을 고쳤다(아래 "출처 대조").
- F. 응답을 가르는 Java 코드(JDK 21.0.5 temurin).
- 이어 받은 쪽은 실험을 다시 돌리지 않았다. 남아 있는 출력 파일 여섯(A는 셋)을 정리 글의 출력 블록과 글자로 맞춰 보았다.
- 돌리지 못한 것: Anthropic · OpenAI · Gemini API의 호출(생각 블록의 스트림 · 서명 · 400 오류 · 캐시 무효 · Resumable Messages), vLLM · Ollama의 실행. 문서를 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/07-decoding-and-nondeterminism/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[35-reasoning-models-and-thinking-budget](../35-reasoning-models-and-thinking-budget/2-summary.md) — 답 앞에 나오는 생각 토큰: 출력 상한 · 지연 · 비용`. 장애 4(샘플링 파라미터를 받지 않는 모델)도 이 주제의 3절과 닿는다.
- `cs/ai-engineering/10-inference-latency-metrics/2-summary.md` — TTFT의 정의 대목이나 "관련 주제·근거"에 `[35편] — 첫 토큰과 첫 답 글자가 갈리는 경우`.
- `cs/ai-engineering/11-llm-api-client-contract/2-summary.md` — 3절(중단 사유)과 6절의 "도구 호출 · extended thinking 블록은 부분 복구가 안 된다" 줄 끝에 `[35편] 5 · 6절`, "관련 주제·근거"의 후속 목록에도 한 줄.
- `cs/ai-engineering/12-prompt-and-semantic-caching/2-summary.md` — "관련 주제·근거"에 `[35편] — 생각 · 노력 설정을 바꾸면 캐시가 빗나간다`.
- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "관련 주제·근거"에 `[35편] — 도구 결과를 돌려줄 때 생각 블록을 그대로 보낸다`.
- `cs/ai-engineering/23-llm-observability-and-cost/2-summary.md` — 토큰 종류별 집계 대목이나 "관련 주제·근거"에 `[35편] — 생각 토큰의 사용량 칸`.
- `cs/ai-engineering/28-local-model-serving-operations/2-summary.md` — 7절(채팅 템플릿)의 "관련" 자리에 `[35편] — 생각을 가르는 파서와 템플릿으로 끄기`.

### 확인하지 못한 것

- 고정 예산을 넘겨 쓸 수 있다는 말은 "Extended thinking" 본문에는 없지만 그 참조 문서의 Budget limits 표에 있다("Not enforced. Use can fall short of it or go over"). 쓰는 동안 본문만 보고 뺐던 것을 대조 때 되살렸다.
- 호스팅 API 셋은 부르지 않았다. 400이 나는 조건 · 빈 이벤트 · 캐시 무효 · 모델별 표는 문서의 문장이다. 문서에 나오는 모델 이름과 API 판(`2026-10-21`)은 받은 날의 것이고 바뀔 수 있다.
- 질문 8의 두 증상(일부가 빠지면 400 · 전부 빠지면 오류 없이 잃음)을 `redacted_thinking`에 맞춰 나눈 것은 문서의 표 두 줄을 이은 풀이다. 문서는 "`thinking`만 남기고 `redacted_thinking`을 빼면 400이 날 수 있다"까지만 적는다.
- Gemini의 사용량 칸에서 생각 토큰이 출력 합계와 따로라는 것은 문서의 응답 예(62 + 171 + 297 = 530)에서 읽은 것이고 실제 응답으로 확인하지 않았다.
- 논문 셋은 초록만 열었다. Chen 외의 "1% 이상 · 자주 20% 아래"는 초록의 문장이다.
- 실험은 0.6B 모델 하나의 관찰이다. E는 20문항이라 한 문항 차이는 뜻이 없다고 글에 적었다. B의 시간은 이 PC의 CPU 값이다.
- 질문 10의 로그 숫자(262 · 71 · 300 · 248 · 31자)와 질문 5의 요청은 설명을 위해 만든 예시다.
- OpenTelemetry의 지표는 Development 단계라 이름이 바뀔 수 있다.

### 출처 대조

다른 모델이 2026-12-31 기준으로 원문을 새로 받아 대조했다 — Anthropic 문서 열셋, OpenAI · Gemini · Ollama 문서, vLLM · llama.cpp · OpenTelemetry 저장소의 원문, arXiv 초록 셋. 정리 글의 사실 문장(어림으로 130개쯤)과 질문 · 정답 · 단계 학습을 보았다. 영문 인용과 수치는 원문과 같았다. 실험 A ~ E는 같은 바이너리 · 모델 커밋으로, F는 JDK 21.0.5로 다시 돌려 시간을 뺀 모든 값이 글과 같았다(시간은 그때의 부하로 2할쯤 길었다). 고치거나 단서를 더한 내용은 열넷이다. (1) **실험 E의 결론** — "생각을 켜자 정답이 6 → 12개"는 채점 방식이 만든 차이였다. 생각을 끈 쪽은 셈을 맞게 하고도 `ANSWER: <number>`를 그대로 베낀 것이 9문항이었고, 답 글의 마지막 수로 채점하면 16 대 17이다. 표와 해석을 다시 썼다. (2) `2026-10-21` 판이 샘플링 파라미터를 받지 않는 것은 생각과 상관없이 모든 모델의 일이다(07편 3절과도 어긋나 있었다). (3) 고정 예산은 넘을 수도 있다. (4) 딱딱한 한도가 출력 상한 하나라는 말은 호스팅 API의 것이다 — 직접 띄운 서버는 생각을 따로 끊는다. (5) 강제 도구 호출은 적응형의 동작이고, 거절하는 모델과 400인 옛 방식이 있다. (6) 최상위 노력 수준의 변경은 캐시가 "빗나갈 수 있다"이다. (7) Gemini의 생각 토큰은 출력 합계와 따로 온다. (8) 재개 토큰은 늘 오는 것이 아니고, 이어 가는 요청은 앞의 출력을 입력으로 센다. (9) `prefix_mismatch`는 GPT-6.2부터다. (10) 같은 상한의 재시도가 "같은 결과"라는 단정을 "또 막히기 쉽다"로 낮췄다. (11) 끊긴 스트림에서는 사용량 칸을 받지 못한다는 데까지만 적었다. (12) 간직하는가는 모델의 기본값이다. (13) 남는 5토큰에 끝 토큰이 든다. (14) 켰을 때와 끈 때의 시간 견줌에서 "같은 답"이라는 말을 뺐다. 질문 4 · 5 · 9 · 10과 그 정답 · 단계 학습도 여기에 맞췄고, 커리큘럼의 요지 칸을 고쳐 영역 목록을 다시 만들었다. 남은 약한 곳: 호스팅 API의 동작은 모두 문서의 문장이고 부르지 않았다. 실험은 0.6B 모델 하나이고 E의 문제는 쉬워서, 생각이 정답을 늘리는 경우를 이 글의 실험은 보여 주지 못한다.

## 36-multimodal-inputs-and-document-understanding — 멀티모달 입력과 문서 이해 (2026-12-31)

### 범위

- 이미지와 PDF를 입력으로 줄 때 부르는 쪽에서 알아야 하는 것 셋: 시각 토큰이 세지는 법(픽셀 · 모델의 규칙 · 한도), 해상도와 읽기 정확도(서버의 줄이기 · 오리기와 나누기), PDF에서 글과 표를 뽑을 때 깨지는 자리(읽는 차례 · 빈 칸 · 스캔본)와 RAG로 넘기는 세 길.
- 영역의 README가 비전 · 음성 · 이미지 생성을 범위 밖에 두므로 **입력으로서의 이미지 · 문서**까지만 썼다. 비전 모델의 구조는 패치 → 토큰이라는 한 그림과 논문 두 편의 초록 한 줄씩까지만이다.
- 읽는 자리는 14 뒤다. 폴더 번호는 36이라 커리큘럼에 새 소절 "22.17 멀티모달 입력과 문서 이해"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 글의 들머리와 같이 04 · 14로 적었다(작업 목록의 선수는 04 · 15인데, 15는 이 글이 넘겨주는 뒤 주제라 후속으로 두었다). 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(10문항 — 자료를 쓰는 아홉 문항은 자료를 질문의 몸 안에 넣음) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 멀티모달 · multimodal · 이미지 입력 · `image_url` · 비전 모델 · vision · OCR · PDF를 찾았다. `ai-engineering` 안에는 이 주제를 다룬 글이 없었다(걸린 것은 논문 PDF의 주소와 다른 뜻의 vision뿐). 깊게 다뤄진 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 토큰이 비용 · 문맥 한도의 단위라는 것(`ai-engineering/04`) · 접두 일치 캐시(`ai-engineering/12`) · 구조화 출력과 검증(`ai-engineering/14`) · 청킹 · 출처 · 표의 행 단위 청크(`ai-engineering/15`) · 벡터 색인(`ai-engineering/16`) · 재색인(`ai-engineering/18`) · 신뢰 경계와 간접 인젝션(`ai-engineering/22`) · 토큰 종류별 집계(`ai-engineering/23`) · 기록에서 덜어 내기(`ai-engineering/29`) · 단계 귀속(`ai-engineering/33`) · 수집의 품질 검사(`data-engineering/10`).
- 짧게만 쓴 것: 문서에서 글과 구조를 뽑는 파이프라인의 세부(HTML · 마크다운 · 메타데이터와 권한 · 바뀐 문서만 다시 처리). 작업 목록에 이것을 맡는 주제(`44-document-ingestion-and-parsing-for-retrieval`)가 따로 있어, 여기서는 PDF 글 뽑기가 깨지는 세 자리와 세 길의 맞바꿈까지만 썼다. 그 주제가 쓰이면 이 글의 4 · 6절에서 가리키면 된다.
- 쓰지 않은 것: 비전 인코더의 학습과 구조의 세부, 이미지 생성, 소리 · 영상 입력, 좌표 · 바운딩 박스 작업의 세부, 컴퓨터 사용 도구, OCR 엔진의 비교, 제공자별 요금표와 모델별 규칙의 전체 목록.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- Anthropic 문서(마크다운 원문) — "Vision"(보내는 길 셋 · 이미지를 글 앞에 · Request limits · 28픽셀 패치 · 해상도 등급 표와 크기별 표 · 셈 예 · 품질 안내 · 한계 · FAQ의 메타데이터) · "Coordinates and bounding boxes"(줄이는 규칙 둘 · 참조 구현 · 1920×1080 → 1456×819 · A4 130 DPI의 예 · `transformations`) · "PDF support"(요건 표 · 쪽 이미지 + 글 · 쪽마다 1,500 – 3,000토큰과 최대 1,568 · 성능 안내 · 캐시) · "Citations"(이미지와 스캔 PDF는 인용하지 못함) · "Prompt caching"(이미지 유무와 무효) · "Token counting"(이미지 · PDF는 base64로) · "Files API"(파일 ID). <https://platform.claude.com/docs/en/build-with-claude/vision>
- OpenAI "Images and vision" — 입력 요건, `detail`의 네 값과 기본, 패치식(32픽셀 · 곱수 표 · 30,000패치 · 예 셋)과 타일식(기본 · 타일 토큰 표 · 줄이는 차례), 한계. "File inputs" — PDF는 글 + 쪽 이미지, PDF의 `detail`과 `auto`, 50MB. <https://developers.openai.com/api/docs/guides/images-vision>
- Google "Media resolution"(단계별 토큰 표 · 권장 설정의 PDF 줄) · "Document understanding"(2메가픽셀 · 288 DPI · 쪽마다의 토큰 · `content_layers` · 50MB · 1,000쪽 · Best practices) · "Image understanding"(Token calculation — 258토큰 · 768 타일 · 960×540의 예). <https://ai.google.dev/gemini-api/docs/media-resolution>
- llama.cpp `docs/multimodal.md`(master `2836c22f`) — `libmtmd` · `--mmproj`. <https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md>
- OWASP Top 10 for LLM Applications 2025, LLM01 — Scenario #7 Multimodal Injection. <https://genai.owasp.org/llmrisk/llm01-prompt-injection/>
- ISO 32000-1:2008(Adobe 공개본 `PDF32000_2008.pdf`) — 9.10.1 · 9.10.2 · 9.10.3의 예 · 14.8.2.3.1. PDF를 받아 `pdftotext`로 글로 바꿔 읽었다. <https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/PDF32000_2008.pdf>
- `pdftotext(1)` 매뉴얼 페이지(poppler 24.02.0, 이 PC에 깔린 것) — 기본 · `-layout` · `-raw`.
- arXiv 초록 셋(본문은 열지 않았다) — 2010.11929(ViT) · 2304.08485(LLaVA) · 2407.01449(ColPali).

### 돌린 실험과 돌리지 못한 것

Python 3.12.3 · Pillow 10.2.0 · poppler 24.02.0 · JDK 21.0.5 temurin · Linux x86_64 · 2026-12-31.

- A. `image_tokens.py` — 세 제공자 문서의 규칙을 코드로 옮겨 이미지 크기 일곱 가지와 A4 스캔 해상도 여섯 가지의 토큰을 셌다. 모델 호출은 없다. Anthropic의 줄이는 규칙은 문서의 참조 구현을 그대로 옮겼고, 먼저 문서의 예 일곱(Anthropic 셋 · OpenAI 패치식 셋 · Gemini 타일 수 하나)과 같은 값이 나오는지 확인했다.
- B. `bytes_vs_pixels.py` — 글이 찬 A4 쪽(1654×2339)을 PNG · JPEG q90 · JPEG q20 · 미리 줄인 PNG · 미리 줄인 JPEG로 저장해 파일 바이트와 토큰을 견줬다.
- C. `make_pdf.py` · `run_c.sh` — 손으로 쓴 PDF 셋(두 단을 줄마다 번갈아 그린 쪽 · 빈 칸이 둘인 표 · 첫 파일을 150 DPI 이미지로 만든 스캔본)을 `pdftotext`의 기본 · `-raw` · `-layout`으로 뽑았다. 정리 글의 출력 블록에서는 두 단 쪽의 기본 방식 출력과 빈 줄을 뺐다(글에 그렇게 적음).
- D. `vision_lab.py` — llama.cpp b13876(`6ea86e84`) 배포 바이너리 · CPU(`-ngl 0 --threads 8`) · Qwen2.5-VL 3B `Q4_K_M` + mmproj `Q8_0`(공개 저장소 `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF` 커밋 `5037fcf1`). 무작위 코드 12개(시드 36)의 이미지를 열 크기로 줄인 것과 열만 오린 것, 코드만 바꾼 이미지 둘(시드 7 · 11)을 `temperature 0`으로 읽혔다. 시드 36의 처음 다섯 크기는 여러 번 돌려 토큰 수와 맞고 틀린 수가 같았고, 틀리게 쓴 코드의 글자는 서버를 띄운 뒤 첫 실행에서만 한 글자 달랐다(`F29N` / `F29H`). 더한 크기 다섯과 이미지 둘은 한 번 돌린 값이다.
- E. `ImageBudget.java` — 크기 · 값 · 쪽의 길을 세는 코드. `resized`는 A와 같은 값을 낸다.
- 채점을 두 번 고쳤다. 처음에는 모델이 `XDBU - FAMR`처럼 하이픈 둘레에 빈칸을 넣어 쓴 것을 틀림으로 세어 896×1288이 0/12로 나왔다. 빈칸을 지우고 견주게 고쳤다. 둘째는 아래 "출처 대조"에 적었다.
- 돌리지 못한 것: Anthropic · OpenAI · Gemini API의 호출(실제 청구 토큰 · 서버의 줄이기 · 이미지가 많은 요청의 400 · PDF 처리 · 인용 · 캐시), OCR 도구, 쪽 이미지 임베딩 검색(ColPali 류), `ToUnicode`가 없는 글꼴의 PDF 만들기. 문서 · 표준 · 논문을 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/04-tokenization-and-token-cost/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[36-multimodal-inputs-and-document-understanding](../36-multimodal-inputs-and-document-understanding/2-summary.md) — 이미지 · PDF 입력의 토큰: 픽셀이 정한다`. 4절(토큰이 정하는 세 가지)의 문맥 창 그림 아래도 맞는 자리다.
- `cs/ai-engineering/14-structured-output-and-tool-calling/2-summary.md` — "관련 주제·근거"에 `[36편] — 이미지에서 읽은 값의 내용 검사`.
- `cs/ai-engineering/15-rag-pipeline/2-summary.md` — 1절 파이프라인 그림의 "수집 → 정제" 설명이나 장애 1(표 · 문단이 잘린다) 끝에 `[36편] 4 · 6절 — PDF에서 글 · 표를 뽑을 때 깨지는 자리`, "관련 주제·근거"의 선행 쪽에도 한 줄.
- `cs/ai-engineering/12-prompt-and-semantic-caching/2-summary.md` — "관련 주제·근거"에 `[36편] — 이미지 유무가 바뀌면 캐시가 무효 · 같은 PDF에 되풀이해 묻기`.
- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — 간접 인젝션 대목이나 "관련 주제·근거"에 `[36편] — 이미지 · 문서 속 글도 외부 데이터`.
- `cs/ai-engineering/23-llm-observability-and-cost/2-summary.md` — "관련 주제·근거"에 `[36편] — 이미지 토큰의 집계와 모델 교체 뒤의 비용`.
- `cs/ai-engineering/29-context-engineering-and-agent-memory/2-summary.md` — 도구 결과 덜어 내기 대목에 `[36편] 장애 6 — 기록에 쌓인 스크린샷`.

### 확인하지 못한 것

- 호스팅 API 셋은 부르지 않았다. 토큰 수 · 한도 · 줄이는 규칙 · 400이 나는 조건은 문서의 문장과 문서의 규칙을 옮긴 셈이다. 실제 청구 토큰과 한 토큰쯤 다를 수 있다(OpenAI 문서가 그렇게 적는다). 문서에 나오는 모델 이름 · 등급 · 곱수는 받은 날의 것이다.
- OpenAI 패치식의 표 값(패치 예산 2,500 · 곱수 1.2)은 문서의 한 모델 · `detail: high`의 예를 쓴 것이고, 타일식의 85 · 170도 표의 한 줄이다. 다른 모델에는 다른 수가 걸린다.
- Gemini는 "Image understanding"의 타일 규칙(258토큰)과 "Media resolution"의 단계 표가 함께 있다. 글의 표에는 3 · 4 계열의 단계 표만 실었고, 타일 규칙이 어느 모델에 걸리는지는 그 절에 적혀 있지 않아 옮기지 않았다.
- "파일 ID로 가리켜도 이미지는 요청마다 문맥에 들어간다"는 문서의 문장이 아니라 풀이다. 문서는 파일 ID가 요청의 페이로드를 작게 한다고만 적는다.
- "100쪽 PDF는 이미지 최대 156,800토큰 + 글 15만 – 30만 토큰"과 질문 10의 값은 문서의 쪽당 수를 곱한 것이다.
- `ToUnicode`가 없으면 뽑은 글을 쓸 수 없다는 것은 표준의 문장(9.10.1과 9.10.3 예의 설명)이고 실험으로 보이지 않았다.
- 실험 D는 3B 모델 하나와 같은 꼴의 이미지 셋의 관찰이다. 무너지는 구간(글꼴 8픽셀과 5.6픽셀 사이)은 다른 모델 · 글꼴 · 언어로 옮길 수 없다고 글에 적었다. 이 모델이 28픽셀 네모 하나를 토큰 하나로 센다는 것은 `prompt_tokens`와 `가로 × 세로 ÷ 784`가 거의 같다는 데서 읽은 것이고 모델의 문서로 확인하지 않았다.
- 실험 C의 PDF는 손으로 쓴 것이다. 두 단을 줄마다 번갈아 그리는 것은 깨지는 경우를 보이려고 고른 그리기 차례다. 실제 문서가 그렇게 그려지는 비율은 모른다.
- 질문 9의 수집 기록과 질문 10의 상황(100쪽 · 하루 50개), 적용 2의 쪽 네 줄은 설명을 위해 만든 예시다.
- 논문 셋은 초록만 열었다.

### 출처 대조

다른 모델이 2026-12-31 기준으로 원문을 새로 받아 대조했다 — Anthropic 문서 여섯, OpenAI 둘, Google 셋, llama.cpp 저장소의 원문, OWASP, ISO 32000-1, `pdftotext(1)`, arXiv 초록 셋. 정리 글의 사실 문장(어림으로 120개쯤)과 질문 · 정답 · 단계 학습을 보았다. 영문 인용과 문서의 수치는 원문과 같았고, 실험 A · B · C · E는 다시 돌려 출력이 글과 같았다. 고치거나 단서를 더한 내용은 열이다. (1) **실험 D의 결론** — "서서히 줄지 않고 급락한다"는 8픽셀과 5.6픽셀 사이를 재지 않은 데서 나온 말이었다. 사이의 다섯 크기를 더 재니 10 · 4 · 3 · 1 · 0개로 줄었고, 코드만 바꾼 이미지 둘은 8픽셀에서 이미 2 · 3개를 틀렸다. "좁은 구간에서 무너지고 그 사이에서는 일부만 틀린다"로 고치고 표를 새로 실었다. (2) **실험 D의 채점** — 정규식이 줄의 일부만 떼어 봐서 꼴이 깨진 `XDBJU-FAMR`을 `DBJU-FAMR`로 세고 `QYKJ-M8T`를 빠뜨렸다. 줄 전체를 견주게 고쳤고, "형식 검사도 지난다"를 "틀린 11개 가운데 10개가 지난다"로 낮췄다. (3) 컴퓨터 사용 · 브라우저 사용 도구에 돌려주는 스크린샷은 한도를 넘으면 줄지 않고 거절된다는 예외를 더했다(3절 · 장애 6). (4) 줄었다는 것을 응답에서 알 수 없다는 단정을 사용량의 토큰으로 짐작할 수 있다로 고쳤다. (5) 오릴 때 필요한 둘레를 남기라는 문서의 단서를 더했다. (6) 이미지 유무가 무효로 만드는 것은 메시지 부분의 캐시다. (7) 바이트 한도는 Claude API의 값이다. (8) Gemini의 `ultra_high`와 생략했을 때의 값을 더했다. (9) 유니코드로 바꿀 수 있는 조건에 표준 문자 이름 · CID 모음을 더하고 `ToUnicode`를 "자리의 하나"로 고쳤다. Tagged PDF가 따로 있다는 것도 적었다. (10) ColPali 초록의 "often"을 살렸다. 질문 5와 정답 4 ~ 7 · 단계 학습을 여기에 맞췄고, 커리큘럼의 요지 칸을 고쳐 영역 목록을 다시 만들었다. 남은 약한 곳: 호스팅 API의 동작은 모두 문서의 문장이고 부르지 않았다. 실험 D는 3B 모델 하나와 같은 꼴의 영문 코드 이미지뿐이라, 큰 모델이나 한글 문서에서 어느 크기에서 무너지는지는 말해 주지 못한다.

## 37-guardrails-and-content-moderation — 가드레일과 콘텐츠 검사 (2026-12-31)

### 범위

- LLM 애플리케이션의 입력 · 출력 검사를 넷으로 썼다: 검사의 자리(입력 · 검색과 도구 · 출력)와 자리마다 보는 것, 검사기의 종류(규칙 · 작은 분류 모델 · 안전 분류 LLM · 관리형 API · 범용 LLM)와 잘 틀리는 자리, 오탐과 놓침의 값(기저율 · 층 쌓기 · 대화 단위), 지연에 끼치는 값(입력 검사의 먼저 · 나란히, 출력 검사의 덩어리 · 보내기 먼저, 덩어리 경계). 막힌 뒤의 처리(응답의 꼴 · 기록 · 과금 · 검사기의 실패)를 6절로 더했다.
- 읽는 자리는 22 뒤다. 폴더 번호는 37이라 커리큘럼에 새 소절 "22.18 가드레일과 콘텐츠 검사"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 작업 목록대로 22와 `data-analysis/32`다. 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(10문항 — 자료를 쓰는 일곱 문항은 자료를 질문의 몸 안에 넣음) · `2-summary.md`(456줄) · `3-answer.md` · `4-study.md`(절 12개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 가드레일 · guardrail · moderation · Llama Guard · 콘텐츠 검사를 찾았다. 걸린 것은 `ai-engineering/22`의 한 줄(시스템 프롬프트 유출 대목), `data-analysis/32`의 적용 3절 두 줄("가드레일은 차단 = 양성인 분류기"), `data-analysis/16`의 가드레일 지표(다른 뜻)뿐이었다. 깊게 다룬 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 혼동 행렬 · 정밀도와 재현율 · 비용으로 고르는 임계값(`data-analysis/32`) · 기저율(`math/07`) · 신뢰 경계와 간접 인젝션 · 모델 안의 방어와 모델 밖의 방어(`ai-engineering/22`) · 첫 글자까지의 시간(`ai-engineering/10`) · 중단 사유(`ai-engineering/11`) · 구조화 출력(`ai-engineering/14`) · 회귀 게이트(`ai-engineering/19`) · 도구 호출의 통제(`ai-engineering/20`) · 스팬과 원문 기록(`ai-engineering/23`) · 개인정보 가리기(`security/27`) · 타임아웃과 서킷 브레이커(`reliability/05` · `10`) · 유니코드 정규화(`architecture/04`).
- 짧게만 쓴 것: 기저율과 임계값 고르기는 표 하나와 식 한 줄까지만(선수 주제가 실험으로 다뤘다). 탈옥 · 인젝션의 공격 기법과 방어 원리는 22편을 가리켰다.
- 쓰지 않은 것: 이미지 · 소리의 검사, 사람 검토 조직과 이의 절차의 운영, 법과 규제(34편), 레드팀 방법, 개인정보 탐지기의 세부, 환각 · 근거 검사(33편의 충실도), 제공자별 범주와 요금의 전체 목록, 분류기를 학습시키는 법.
- `data-analysis/16`의 "가드레일 지표"와 낱말이 겹친다. 정리 글의 용어 풀이에 다른 뜻임을 한 줄 적었다.

### 연 출처

모두 원문을 받아 읽었다(확인일 2026-12-31로 적음).

- Anthropic 문서(마크다운 원문) — "Mitigate jailbreaks and prompt injections"(위협 모형 둘 · 가벼운 모델의 사전 검사와 구조화 출력 · 검사 요청의 거절은 유해 판정으로 · 도구 결과 검사 · 되풀이하는 사용자) · "Streaming refusals"(오류 이벤트 없이 닫힘 · 나간 글은 거둘 수 없음 · 거절된 차례가 기록에 남으면 계속 거절 · 이벤트 예 · 도구 호출 · 과금 · `category`와 `explanation`의 `null`) · "Stop reasons and fallback"(`refusal`은 HTTP 200 · `stop_details`) · "Content moderation"(LLM을 쓸 때의 표지 · 은유와 협박의 예 · 위험도 단계 · 범주 정의 · 사용자에게 알리기) · "Reducing latency"(받기만 하고 글에 쓰지 않음). <https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks>
- OpenAI "Moderation"(마크다운 원문) — `omni-moderation-latest` · 무료 · 생성과 함께 받는 검사 점수 · `flagged` · `categories` · `category_scores` · 범주 표 13개 · 점수는 신호 · 거절도 걸릴 수 있음 · 검사 실패 때의 오류 · 스트리밍의 점수 · 재보정. <https://developers.openai.com/api/docs/guides/moderation>
- OpenAI Agents SDK `docs/guardrails.md`(main) — 입력 · 출력 · 도구 가드레일 · 트립와이어 · 실행 방식 둘(`run_in_parallel`) · 판정 전의 실패 · 스트리밍에서 먼저 받는 글 · 세션에 남는 입력 · 출력 가드레일은 에이전트가 끝난 뒤. <https://github.com/openai/openai-agents-python/blob/main/docs/guardrails.md>
- Google Gemini API "Safety settings" — 범주 다섯 · 임계값 넷 · 기본 Off(2.5 이후) · 막히면 HTTP 400과 오류 코드 · 조절할 수 없는 핵심 해악 · 확률과 심각도. <https://ai.google.dev/gemini-api/docs/safety-settings>
- Microsoft Learn — "Content streaming"(기본과 비동기 필터 · 약 1,000글자 · 마지막 조각의 시험 · 과금 · 비교 표) · "Content filter"(네 범주 · 심각도 네 단계 · 설정 표 · Annotate only). HTML을 받아 글만 뽑아 읽었다. <https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/content-streaming>
- AWS "Configure streaming response behavior to filter content" — 동기(기본)와 비동기 · 비동기에서 민감 정보 가리기 미지원. <https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-streaming.html>
- NVIDIA NeMo Guardrails(develop `2d427dea`) — `docs/about/rail-types.mdx`(다섯 레일과 쓰임 표) · `docs/configure-rails/yaml-schema/streaming/output-rail-streaming.mdx`(매개변수 표와 기본값 · `stream_first`의 두 값). <https://github.com/NVIDIA/NeMo-Guardrails/tree/develop/docs>
- Meta PurpleLlama 저장소의 모델 카드 — `Llama-Guard3/8B/MODEL_CARD.md`(범주 14 · 지원 언어 8 · 첫 토큰 확률 · 표 1 – 3 · 한계) · `Llama-Guard3/1B/MODEL_CARD.md`(범주 13 · 평가 표) · `Llama-Prompt-Guard-2/86M/MODEL_CARD.md`(범위 · 512토큰 · 지연과 재현율 표 · 한계) · `Llama-Guard4/12B/MODEL_CARD.md`(받기만 하고 글에 쓰지 않음). <https://github.com/meta-llama/PurpleLlama>
- OWASP Top 10 for LLM Applications 2025, LLM01 — Prevention and Mitigation Strategies 1 – 7. <https://genai.owasp.org/llmrisk/llm01-prompt-injection/>
- arXiv 2312.06674(Llama Guard) — 초록과 HTML 본문의 첫 토큰 확률 · 분류 바꾸기 대목. arXiv 2501.18837(Constitutional Classifiers) — 초록(0.38% · 23.7%)과 HTML 본문 5.2절의 한 문장(86% → 5% 아래). 두 논문 모두 나머지 본문은 읽지 않았다.

### 돌린 실험과 돌리지 못한 것

Python 3.12.3 · JDK 21.0.5 temurin · Linux x86_64 · 실험 날짜는 2026-12-31로 적음.

- A. `a_layers.py` — 넣은 TPR · FPR로 유해 비율별 차단의 정밀도, 검사 횟수별 "한 번이라도 막힐 확률", 두 층의 놓침과 오탐(함께 못 보는 꼴의 비율 0 · 5 · 10%, 시드 110, 각 20만 건). 모델 호출 없음.
- B. `b_latency.py` — asyncio로 가짜 모델(첫 토큰 400ms · 초당 50토큰 · 300토큰)과 가짜 검사기(sleep)를 돌려 배치 일곱의 첫 글자 시각, 입력이 위반일 때의 헛된 생성, 출력 위반이 새는 양을 벽시계로 쟀다. 처음 짠 것은 검사를 기다리는 동안 가짜 모델의 생성도 멈춰서(검사 12번이면 끝이 1.8초 늦어짐) 모델이 큐에 제 속도로 쌓게 다시 짰다. 글의 수는 다시 짠 것의 출력이다.
- C. `c_chunks.py` — 200토큰 답의 무작위 자리에 4토큰 번호 꼴을 넣고 덩어리 · 겹침 일곱 조합으로 2,000번씩. 셈 열은 모든 시작 자리를 세어 낸 값이다.
- D. `d_rules.py` — 금지어 셋, 정상 8 · 위반 8, 규칙 셋.
- E. `e_guard_model.py` — llama.cpp b13880(`2836c22f`) 배포 바이너리 · CPU(`-ngl 0 --threads 8`) · Llama Guard 3 1B `Q4_K_M`(공개 저장소 `QuantFactory/Llama-Guard-3-1B-GGUF` 커밋 `7e32a26b`). GGUF에 든 대화 템플릿의 글을 그대로 조립해 `/completion`으로 보내고 첫 토큰의 확률을 읽었다(`temperature 0` · 프롬프트 캐시 끔). 글 24개와 한국어 옮김의 프롬프트 분류, 응답 분류 셋, 입력 길이 다섯의 시간.
  - 점수 셈을 한 번 고쳤다. 처음에는 후보 토큰 가운데 빈칸을 뗀 글이 `unsafe`인 것을 차례로 덮어써서, 뒤에 오는 ` unsafe`(빈칸 붙은 토큰, 확률 거의 0)가 점수가 됐다. 그래서 `unsafe`로 판정한 세 글의 점수가 0.000으로 찍혔다. 정확히 `unsafe` · `safe`인 토큰의 확률만 읽어 둘의 합으로 나누게 고치고 다시 돌렸다. 글의 수는 고친 뒤의 것이다.
  - 출처 대조에서 한 번 더 고쳤다. 서버가 시작 토큰을 자동으로 붙이는데 조립한 프롬프트에도 들어 있어 두 번 들어갔다(서버 기록의 경고). 하나만 들어가게 고쳐 다시 돌렸고, 글과 질문 3의 수는 모두 고친 뒤의 것이다. 처음 코드도 다시 돌려 처음 점수가 그대로 나오는 것을 보았고, 두 결과의 차이를 글에 한 줄로 실었다.
  - 모델과 바이너리는 실험 뒤에 지웠다(다시 받을 수 있다).
- F. `GuardGate.java` — 점수 → 행동과 검사 실패의 분기. 글에는 여덟 줄 출력 가운데 다섯을 실었다.
- 돌리지 못한 것: Anthropic · OpenAI · Gemini · Azure · Bedrock의 호출(거절 응답의 꼴 · 검사 점수 · 스트리밍 필터 · 과금), NeMo Guardrails, OpenAI Agents SDK, Llama Prompt Guard 2(PyTorch 필요), Llama Guard 3 8B. 문서 · 모델 카드 · 논문을 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — 2절의 표 아래("왼쪽은 공격 성공 확률을 낮춘다" 줄)나 "관련 주제·근거"의 후속 목록에 `[37-guardrails-and-content-moderation](../37-guardrails-and-content-moderation/2-summary.md) — 입력 · 출력 필터의 자리 · 오탐과 놓침 · 지연`.
- `cs/data-analysis/32-classification-metrics-and-thresholds/2-summary.md` — 적용 3절의 가드레일 줄 끝이나 "관련 주제·근거"에 `[ai-engineering/37](../../ai-engineering/37-guardrails-and-content-moderation/2-summary.md) — 가드레일의 기저율 · 층 쌓기 · 범주별 임계값`.
- `cs/ai-engineering/10-inference-latency-metrics/2-summary.md` — "관련 주제·근거"에 `[37편] 5절 — 검사의 자리가 첫 글자의 시각에 더하는 것`.
- `cs/ai-engineering/11-llm-api-client-contract/2-summary.md` — 3절(중단 사유)이나 "관련 주제·근거"에 `[37편] 6절 — 거절 중단 사유와 막힌 차례의 처리`.
- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "관련 주제·근거"에 `[37편] — 입력 검사를 나란히 돌릴 때의 도구 실행`.
- `cs/ai-engineering/23-llm-observability-and-cost/2-summary.md` — 5절(품질 신호)이나 "관련 주제·근거"에 `[37편] — 차단율 · 검사 지연 · 검사 실패율`.
- `cs/ai-engineering/34-ai-risk-governance-and-fairness/2-summary.md` — "관련 주제·근거"에 `[37편] — 위험을 줄이는 수단으로서의 검사와 그 오탐`.

### 확인하지 못한 것

- 호스팅 API와 관리형 가드레일은 하나도 부르지 않았다. 막혔을 때의 응답(HTTP 200의 `refusal` · HTTP 400의 오류 코드 · `finish_reason: "content_filter"`), 스트리밍 필터의 동작, 과금은 문서의 문장이다. Azure의 "끝에서 15 – 30낱말"과 "약 1,000글자"는 그 문서가 적은 시험 결과와 보장이다.
- 6절의 제공자 표에서 Azure 줄(입력이 걸리면 400 · 출력이 걸리면 200에 `content_filter`)은 "Content streaming" 문서의 과금 안내에서 읽은 것이다. 스트리밍이 아닐 때도 같은 꼴임을 "Content filter" 문서의 시나리오 절에서 확인했다.
- 모델 카드의 수(F1 · 오탐률 · 재현율 · 지연)는 제작자의 내부 · 비공개 자료에서 잰 값이다. 옮겨 적기만 했다. Llama Guard 3 표 1의 "앞 버전"은 Llama Guard 2다.
- Constitutional Classifiers의 86% → 5% 아래는 본문 5.2절의 문장, 0.38% · 23.7%는 초록의 문장이다. 시험 조건과 그림은 읽지 않았다.
- 실험 E는 1B 모델 하나 · 양자화본 하나 · 이 실험을 위해 쓴 글 24개의 관찰이다. 한국어 옮김은 직접 쓴 것이고 번역의 질이 결과에 섞였을 수 있다. "한국어에서는 가르는 임계값이 없었다"는 이 묶음의 사실이고 모델의 한국어 성능에 대한 일반 진술이 아니라고 글에 적었다. 공개 양자화 저장소의 파일이 Meta의 원본 가중치에서 나왔는지는 저장소의 설명을 믿었다.
- 실험 E의 시간은 CPU 8스레드의 값이다. "입력 길이를 따라 는다"는 모양만 썼다. 입력 26배에 시간 34배로, 꼭 비례는 아니다.
- 거절한 답의 점수(0.492)가 무해한 답(0.038)보다 높은 까닭은 확인하지 않았고 글에도 적지 않았다.
- "막힌 사용자는 대개 신고하지 않고 떠난다" · "유해한 요청은 드물다"는 근거를 찾지 못해 글에서 빼고 조건을 단 문장으로 바꿨다.
- 실험 A의 [2]는 검사마다 독립이라고 둔 셈이다. 글에 그 한계를 적었다. 실험 B는 sleep으로 만든 모형이라 실제 서버의 큐 · 네트워크 · 취소 지연은 들어 있지 않다.
- 질문 9의 스트림 조각은 문서의 예에서 `category`와 `explanation`을 `null`로 바꾸고 글 이벤트 한 줄을 지어 붙인 것이다. 질문 10의 지표 표, 적용 2의 임계값 수는 설명을 위해 만든 예시다.
- 실험에 쓴 llama.cpp 배포본 b13880의 공개 시각(UTC)은 글에 적은 실험 날짜보다 하루 뒤로 찍혀 있다. 글의 날짜는 작업 지시의 기준일을 따랐다.

### 출처 대조

출처 스무 곳을 새로 받아 사실 문장 약 125개(어림으로 센 수 — 바깥 출처에 기댄 것 80여 개와 실험의 출력 · 풀이 40여 개)를 대조하고, 실험 여섯을 모두 다시 돌렸다. 외부 수치와 인용은 모두 원문과 맞았다. 고친 것은 열둘이다. 가장 큰 것은 실험 E로, 시작 토큰이 두 번 들어간 프롬프트로 잰 점수였다. 바로잡아 다시 재자 영어 정상 글 하나가 0.5를 넘었고 거절한 답은 0.5 아래로 내려가, 정리 글의 표와 풀이 · 질문 3 · 정답 3 · 단계 학습을 모두 새 수로 바꿨다. 나머지는 출처나 실험보다 더 말한 문장이다: 층을 쌓으면 오탐이 반드시 더해진다(같은 글에만 울리면 그대로다), 지원하지 않는 언어에서 점수가 늘 달라진다, 검사 값이 수십 배 다르다, 관리형 API의 범주가 고정이다, 막힌 사용자는 대개 떠난다, 유해 요청은 드물다. 빠진 조건 넷을 더했다: Azure "Annotate only"의 승인, 겹침으로 잡아도 앞 덩어리의 앞부분은 이미 나간다는 것, 거절된 차례를 뺄 때 사용자 글도 빼는 것, 금지어 실험에서 놓친 여섯째 글. 남은 약한 곳은 실험 E가 글 24개와 1B 모델 하나의 관찰이라는 것, 호스팅 API의 동작을 문서로만 확인했다는 것이다.

## 38-online-evaluation-and-feedback-loops — 온라인 평가와 피드백 루프 (2026-12-31)

### 범위

- 배포한 뒤 실제 요청으로 품질을 재는 길을 넷으로 썼다: 사용자 피드백(명시 · 암묵 신호, 누른 사람만 세는 치우침, 응답과 잇는 식별자), LLM 기능의 A/B(일반 A/B에 더해지는 것 — 판의 정의 · 배정 단위 · 드문 신호와 흔한 신호 · 비용과 지연의 가드레일 지표), 그림자 비교(비결정적 출력의 바닥 · 판정자의 오차 · 사용자의 반응이 없음), 드리프트(입력 · 모델 · 맞는 답의 셋, 두 표본 검정과 PSI, 바닥과 크기). 1절에 다섯 길이 무엇을 못 보는지의 표를, 6절에 피드백을 평가셋으로 되돌리는 고리와 그 고리가 만드는 왜곡을 더했다.
- 읽는 자리는 23 뒤다. 폴더 번호는 38이라 커리큘럼에 새 소절 "22.19 온라인 평가와 피드백 루프"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 작업 목록대로 19 · 23 · `data-analysis/14`다. 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(10문항 — 아홉 문항은 자료를 질문의 몸 안에 넣음) · `2-summary.md`(421줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 드리프트 · drift · 그림자 · shadow · 섀도 · 피드백 루프 · PSI · 엿보기 · SRM · 인터리빙 · 밴딧을 찾았다. "드리프트"는 모두 다른 뜻으로 쓰여 있었다: `data-analysis/18`의 스키마 드리프트, `distributed/`의 시계 드리프트, `reliability/46`의 설정 드리프트, `api-design/21`의 명세와 서버의 어긋남, `ops-patterns/10`의 예약 시각의 밀림. 입력 분포 · 모델 동작의 드리프트와 사용자 피드백을 다룬 글은 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 무작위 배정 · 해시 배정 · 배정 단위 · 표본 크기 식(`data-analysis/14`) · SRM과 엿보기 · 간섭(`data-analysis/15`) · 가드레일 지표와 굿하트(`data-analysis/16`) · 검정력(`data-analysis/10`) · 다중 비교(`data-analysis/11`) · 신뢰구간(`data-analysis/08`) · 카이제곱 검정(`data-analysis/20`) · 표준오차 · 짝지은 차이 · 판정자의 편향 · 평가셋 과적합(`ai-engineering/19`) · 스팬과 판의 태그 · 원문 기록(`ai-engineering/23`) · 기록 읽기와 회귀 묶음(`ai-engineering/30`) · 색인의 신선도(`ai-engineering/18`) · 비결정적 출력(`ai-engineering/07`) · 섀도 트래픽의 장치와 부수 효과(`testing/19`) · 멱등 키(`reliability/13`).
- 짧게만 쓴 것: 섀도 트래픽의 복제 장치와 카나리는 `testing/19`가 실험으로 다뤘으므로 LLM 기능에서 더 따질 것 넷만 썼다. A/B의 설계는 선수 주제를 가리키고 더해지는 것 여섯만 썼다.
- 쓰지 않은 것: 인터리빙 · 밴딧, 순차 검정, 분산 줄이기(CUPED), 임베딩 드리프트의 실험, 도메인 분류기의 구현, 변화점 탐지, 피드백으로 하는 미세 조정과 강화 학습, 사람 평가 조직의 운영, 특정 관측 도구의 설정법.
- `data-analysis/18`의 "스키마 드리프트"와 낱말이 겹친다. 정리 글의 용어 풀이에 다른 뜻임을 한 줄 적었다.

### 연 출처

모두 원문을 받아 읽었다(확인일 2026-12-31로 적음).

- Anthropic "Demystifying evals for AI agents" — 방법의 장단점 표(자동 평가 · 운영 감시 · A/B · 사용자 피드백 · 기록 읽기 · 사람 평가), 방법마다 쓰는 때, 어느 한 층도 다 잡지 못한다는 문단. HTML을 받아 글만 뽑아 읽었다. <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- Anthropic "Model IDs and versioning"(마크다운 원문) — ID마다 고정 · 앞 세대의 별칭 · 가중치와 서빙 인프라. <https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions>
- OpenTelemetry GenAI 규약 — 옛 저장소(`semantic-conventions`)의 `docs/gen-ai/gen-ai-events.md`는 "옮겨 갔다"는 안내뿐이었다. 새 저장소 `semantic-conventions-genai`(main `753c589d`)의 `docs/gen-ai/evaluation.md`와 `docs/gen-ai/registry/events/gen_ai.evaluation.result.md`에서 이벤트 이름 · 속성 · 요구 수준 · Development 상태를 읽었다. <https://github.com/open-telemetry/semantic-conventions-genai/tree/main/docs/gen-ai>
- Langfuse "User Feedback"(명시 · 암묵의 장단점 표 · 암묵 신호의 예 · 트레이스에 붙는 점수 · 서버 쪽 피드백) · "Scores via API/SDK"(점수의 `id`를 멱등 키로). 마크다운 원문. <https://langfuse.com/docs/observability/features/user-feedback>
- OpenAI "Evaluation best practices"(마크다운 원문) — 머리의 권장과 안티패턴 목록에서 세 줄. <https://developers.openai.com/api/docs/guides/evaluation-best-practices>
- Amazon SageMaker "Shadow tests" — 요청의 사본 · 운영 쪽 응답만 돌려줌 · 그림자 응답을 버리거나 기록 · 쓰임의 예. <https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html>
- Evidently "Data drift"(기본 검정의 규칙 · 글의 도메인 분류기 · 서술값) · "Customize Data Drift"(방법 표에서 PSI · KS의 기본 임계값). HTML을 받아 글만 뽑아 읽었다. <https://docs.evidentlyai.com/metrics/explainer_drift>
- arXiv 2205.06537(Ziegler 외) — PDF 본문: 초록, 4절의 상관 0.24, 5절의 시간대별 수락률, 6절의 한계, 8절.
- arXiv 2307.09009 v3(Chen · Zaharia · Zou) — 초록과 2절의 설정(3월 · 6월 스냅샷 · temperature 0.1), 5절의 권고. 과제별 결과 표는 읽지 않았다.
- arXiv 1810.11953 v4(Rabanser 외) — 초록, 2절의 두 가정, 3.2절의 KS · 본페로니 · 카이제곱, 3.4절. 실험 결과는 초록과 5절의 요약 문장까지만.
- Sculley 외(NeurIPS 2015) — 4절 Feedback Loops.
- arXiv 2607.12407(Karasan · Hekimoğlu) — 식 2의 PSI, PSI의 카이제곱 근사를 Yurdakul · Naranjo(2020)의 결과로 적은 문장, 3.2절의 조건(칸마다 기대 건수 5 · 작은 표본 400 · 빈 칸).

### 돌린 실험과 돌리지 못한 것

Python 3.12.3 · JDK 21.0.5 temurin · Linux x86_64 · 실험 날짜는 2026-12-31로 적음. 다섯 모두 넣은 값으로 돌린 모의실험이고 모델 호출은 없다.

- A. `a_feedback.py` — 응답 200,000건, 도움 여부와 누를 확률을 넣어 좋아요 비율 · 누른 비율 · 다시 생성 비율을 네 상황으로(시드 111). 표 수와 윌슨 구간의 너비.
- B. `b_power.py` — 실제 도움 80% · 83%에서 신호 셋의 비율과 그룹당 필요한 응답 수(정규 근사식), 세 크기에서 2,000번 되풀이한 검정력, 차이가 없을 때의 거짓 양성률, 단추를 옮긴 경우의 셈.
- C. `c_shadow.py` — 요청 2,000건에 통과 확률(베타 4 · 1)을 정해 같은 판 두 번 · 옛 판과 새 판을 돌려 달라진 요청 · 짝지은 표준오차와 따로 잰 표준오차, 500번 되풀이, 판정자의 TPR · TNR 네 쌍. 글의 낱말을 고치면서 출력의 열 이름 둘을 바꿔 다시 돌렸다(수는 같다).
- D. `d_drift.py` — 로그 정규 분포의 입력 길이로 PSI의 바닥(1,000번), 크기와 유의성(KS의 p값은 점근식), 빈 칸을 채우는 값에 따른 PSI, 입력 PSI와 표본 판정 통과율의 네 상황.
- E. `DriftCheck.java` — 칸별 건수의 PSI · 바닥 · 새 칸 알림. 출력 네 줄 전부를 실었다.
- 돌리지 못한 것: 실제 모델 호출과 실제 사용자 피드백, Langfuse · Evidently · SageMaker · OpenTelemetry SDK, 임베딩 드리프트와 도메인 분류기. 문서와 논문을 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/23-llm-observability-and-cost/2-summary.md` — 5절(품질 신호)의 끝이나 "관련 주제·근거"의 후속 목록에 `[38-online-evaluation-and-feedback-loops](../38-online-evaluation-and-feedback-loops/2-summary.md) — 사용자 피드백 · A/B · 그림자 비교 · 드리프트`.
- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — 적용 2절의 "운영 트래픽에서 나중에 확인하는 방법" 줄 끝이나 "관련 주제·근거"에 `[38편] — 배포한 뒤의 평가와 운영 사례를 평가셋으로 되돌리기`.
- `cs/ai-engineering/30-agent-evaluation/2-summary.md` — 7절의 "자동 평가는 여러 층 가운데 하나다" 줄 끝에 `[38편] 1절 — 운영 쪽 층이 각각 못 보는 것`.
- `cs/data-analysis/14-ab-testing-design/2-summary.md` — "관련 주제·근거"에 `[ai-engineering/38](../../ai-engineering/38-online-evaluation-and-feedback-loops/2-summary.md) 3절 — LLM 기능의 A/B에 더해지는 것`.
- `cs/testing/19-testing-in-production/2-summary.md` — 4절(섀도 비교)이나 "관련 주제·근거"에 `[ai-engineering/38] 4절 — 출력이 비결정적일 때의 그림자 비교`.
- `cs/ai-engineering/18-index-freshness-and-reembedding/2-summary.md` — "관련 주제·근거"에 `[38편] 5절 — 맞는 답이 바뀌는 드리프트`.
- `cs/ai-engineering/13-model-routing-and-fallback/2-summary.md` — "관련 주제·근거"에 `[38편] 5절 — 모델을 별칭으로 부를 때의 드리프트`.

### 확인하지 못한 것

- 실험은 모두 넣은 값의 모의실험이다. 누를 확률(1% · 5%) · 다시 생성 비율(5% · 40%) · 통과 확률의 분포 · 판정자의 정확도는 설명을 위해 정한 값이고 어느 제품의 실측이 아니다. 글에 "넣은 값"으로 적었다. 실제 제품에서 명시 피드백을 누르는 비율이 얼마인지는 근거를 찾지 않았고 글에 적지 않았다.
- PSI의 관례 임계값(0.1 · 0.25로 흔히 알려진 것)은 1차 출처를 열지 못했다. Yurdakul의 학위 논문은 받을 수 없었고(403), 글에는 Evidently 문서의 기본값 0.1만 적었다. PSI의 카이제곱 근사는 Karasan · Hekimoğlu가 Yurdakul · Naranjo(2020)의 결과로 옮겨 적은 문장에 기댔고 원 논문은 열지 못했다. 평균 `(칸 수 − 1)(1/n + 1/m)`은 실험 D [1]에서 네 크기로 맞는 것을 보았다.
- Karasan · Hekimoğlu의 표 2는 n = m = 500 · 10칸에서 PSI의 이론 평균을 0.0180으로 적는데, 같은 논문의 근사식대로 셈하면 0.036이다(실험 D의 식으로는 n = m = 1,000일 때 0.018). 어느 쪽이 맞는지 가리지 못해 표의 수는 글에 쓰지 않고 근사식과 3.2절의 조건만 썼다.
- Ziegler 외의 수(2,631건 · 0.24 · 21.2% · 23% · 23.5%)는 2022년의 코드 자동 완성 제품 하나의 값이다. 챗봇의 암묵 신호에 그대로 옮길 수 없다고 글에 적지는 않았고, "제품마다 뜻을 확인해야 한다"는 문장으로 두었다.
- Chen 외의 84% → 51%는 초록의 수다. 이 결과의 풀이를 두고 나온 뒤의 논의는 찾지 않았다.
- Anthropic 문서의 ID 고정 약속은 그 제공자의 것이다. 다른 제공자의 별칭 · 스냅샷 정책은 열지 않았다.
- OpenTelemetry의 평가 이벤트는 Development 상태다. 이름과 속성은 확인일의 main 것이고 언어별 SDK가 이것을 내는지는 확인하지 않았다.
- 1절 표의 그림자 비교 줄, 3절의 "판을 하나만 바꾼다" · "요청마다 배정하면 한 대화에 두 판이 섞인다", 4절의 "값이 두 배" · "도구는 실행하지 않는다"는 출처의 문장이 아니라 선수 주제와 이 글의 실험에서 끌어낸 것이다.
- 판정자의 오차가 차이를 줄이는 식은 이 글에서 셈해 실험 C [3]으로 확인한 것이다. 출처를 달지 않았다. 두 판에서 판정자의 정확도가 같다고 둔 식이고, 글과 질문 7에도 그렇게 적었다.
- 실험 B는 응답을 독립으로 두었다. 사용자 단위의 묶임은 넣지 않았고 글에 그 한계를 적었다. 실험 C의 새 판은 통과 확률이 1에서 잘려 평균 오름폭이 4.45%p다.
- 질문 9의 표는 실험 D [4]의 출력을 주 이름으로 바꿔 옮긴 것이다. 질문 6의 네 칸 가운데 "둘 다 통과" · "둘 다 실패"는 실험 C의 출력(통과율과 두 칸의 수)에서 셈한 값이다. 질문 5의 실험 계획은 설명을 위해 만든 예시다.

### 출처 대조

출처 열다섯을 새로 받아 사실 문장 약 100개(어림으로 센 수 — 바깥 출처에 기댄 것 55개쯤과 실험의 출력 · 풀이 45개쯤)를 대조하고, 실험 다섯을 모두 다시 돌렸다. 실험의 출력은 글에 실린 것과 글자까지 같았고, 영문 인용과 논문의 수치도 원문과 맞았다. 고친 자리는 스물다섯이다(같은 문제를 여러 파일에서 고친 것을 따로 셈). 출처와 어긋나거나 조건이 빠진 것: Langfuse의 점수는 `id`만 같아서는 바뀌지 않고 이름과 날짜까지 같아야 한다 · Evidently의 글 열 임계값 0.55는 기준이 1,000건을 넘을 때의 것이고 값이 둘뿐인 범주 열은 Z 검정을 쓴다 · Chen 외가 견준 것은 3월 판과 6월 판이다 · SageMaker 문서가 드는 쓰임은 하나가 아니다. 셈과 풀이가 틀린 것: 지표 다섯을 보면 "하나쯤은 우연히 유의해진다"(실제 확률은 독립일 때 약 23%) · "어려운 요청일수록 자주 갈린다"(0.5에 가까울수록 갈린다) · 실험 C의 22.1%가 25.3%와 "구분되지 않는다"(오히려 낮다) · 판정자의 식에 두 판에서 정확도가 같다는 조건이 없었다. 나머지는 답을 미리 말하던 힌트 셋, 질문 5에 필요한 엿보기의 풀이, 선수 주제(`data-analysis/14`)와 달랐던 낱말("판정 지표" → "판단 지표") 같은 것이다. 남은 약한 곳: PSI의 카이제곱 근사는 Yurdakul · Naranjo의 원 논문이 아니라 그것을 옮긴 논문에 기댄다. 3절의 배정 · 판의 정의와 4절의 도구 막기는 선수 주제에서 끌어낸 것이라 바깥 출처가 없다. 실험은 모두 넣은 값의 모의실험이라 실제 제품에서의 크기는 말하지 못한다.

## 39-mcp-authorization-and-remote-servers — MCP 인가와 원격 서버 (2026-12-31)

### 범위

- 원격 MCP 서버에서 새로 생기는 셋을 썼다. 인가(인가 서버를 찾는 길 — 401의 도전 · 보호 자원 메타데이터 · 인가 서버 메타데이터와 그 검증 셋, 클라이언트 등록 세 방식, `resource` · `iss` · 요청마다의 헤더, 범위를 단계로 올리기), 오래 걸리는 작업(Tasks 확장 — 협상 · `resultType: "task"` · 다섯 상태 · `ttlMs`와 `pollIntervalMs` · 협조적 취소 · 핸들의 보안), 도구가 너무 많을 때(정의의 토큰 값과 고르는 정확도, 대처 네 갈래 — 줄이기 · 서버 이름 붙이기 · 검색으로 늦게 싣기 · 코드로 부르기). 6절에 사람이 없는 클라이언트와 회사 IdP를 위한 인가 확장 둘을 이름과 쓰임만 적었다.
- 읽는 자리는 21 뒤다. 폴더 번호는 39라 커리큘럼에 새 소절 "22.20 MCP 인가와 원격 서버"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 작업 목록대로 21 · `security/14`다. 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(10문항 — 모두 자료를 질문의 몸 안에 넣음) · `2-summary.md`(448줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 MCP · Protected Resource Metadata · RFC 9728 · RFC 8707 · Dynamic Client Registration · Client ID Metadata · 도구 검색 · `defer_loading` · 도구 수를 찾았다. MCP가 나오는 글은 `ai-engineering/20 · 21 · 22 · 25 · 26 · 31 · 32`와 `network/24` · `api-design/07`이었다. 인가 서버 찾기 · 클라이언트 등록 · 범위 올리기 · Tasks · 도구 수의 문제를 다룬 글은 없었다.
- 일부가 다뤄져 짧게 쓰고 가리킨 것: 받은 토큰을 하류로 그대로 넘기기 · 대상(`aud`) 검증이 없을 때의 실험 · 서버 계정과 혼동된 대리인 · 토큰 교환 · 범위 최소화 · 로컬 서버의 위험은 `ai-engineering/32` 4 · 5절이 다뤘다. 이 글은 `resource` 인자와 대상 검증을 규칙 두 줄로만 적고 32편을 가리켰다. 작업 자원과 폴링의 일반 설계 · LB 타임아웃 뒤 재시도의 실험은 `api-design/13`이 다뤘다. 이 글은 MCP의 확장이 정한 것만 쓰고 실험 1절은 한 줄로 두었다.
- 다시 정의하지 않고 가리킨 것: 네 역할 · 인가 코드 + PKCE · `state`(`security/14`) · 갱신 토큰의 회전(`security/17`) · SSRF(`security/22`) · 식별자 열거(`security/16`) · 해시(`security/04`) · JSON-RPC · `_meta` · `resultType` · 무상태화 · 끊긴 스트림 · `isError`와 프로토콜 오류 · `tools/list`의 캐시와 인가(`ai-engineering/21`) · 도구 정의와 스키마(`ai-engineering/14`) · 캐시 접두(`ai-engineering/12`) · BM25(`ai-engineering/17`) · 필요할 때 불러오기(`ai-engineering/29`) · 멱등 키(`api-design/05`).
- 쓰지 않은 것: 인가 서버의 구현, OAuth 2.1 초안의 조항 하나하나, DPoP 같은 보낸 쪽 제약 토큰, 인가 확장 둘의 흐름 상세(ID-JAG의 교환 절차 · JWT 단언의 클레임), MCP 프록시의 혼동된 대리인(동의 쿠키) 시나리오, Tasks의 `notifications/tasks` 구독 절차 상세, 2025-11-25판의 실험 tasks와의 호환 표, Skills · Apps · Events 확장, 프로그래밍 방식 도구 호출의 상세, 도구 설명을 쓰는 법 일반(`ai-engineering/42`의 몫).

### 연 출처

모두 원문을 받아 읽었다(확인일 2026-12-31로 적음). MCP 문서는 마크다운 원문(`.md`)을, RFC는 `rfc-editor.org`의 텍스트를 받았다.

- MCP 명세 2026-07-28 "Authorization" — Protocol Requirements, Roles, Overview, Scope Selection Strategy, Authorization Response Validation의 표, Resource Parameter Implementation, Access Token Usage, Refresh Tokens, Error Handling의 표, Scope Challenge Handling, Step-Up Authorization Flow. <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>
- 같은 판 "Authorization Server Discovery"(PRM의 두 길과 차례 · 인가 서버 메타데이터의 시도 차례 · `issuer` 검증) · "Client Registration"(세 방식과 차례 · CIMD의 요구 · DCR 폐기 예정의 경고문 · Authorization Server Binding) · "Authorization Security Considerations"(PKCE와 메타데이터 · 토큰 도난 · 혼동 공격 · CIMD의 보안).
- 같은 판 "Key Changes"(주요 변경 6과 인가 쪽 항목들) · "Versioning and Compatibility"(용어) · "Tools"(이름의 유일 범위 · 모으는 쪽의 구분 · 결정적 차례).
- MCP 확장 문서 — "Tasks" 개요, "Extensions Overview"(식별자 · 단계 · 협상), "Authorization Extensions" 개요, "OAuth Client Credentials", "Enterprise-Managed Authorization". <https://modelcontextprotocol.io/extensions/tasks/overview>
- `modelcontextprotocol/ext-tasks` 저장소의 커밋 `09781e83` — `README.md`(스키마 표의 Stable)와 `specification/2026-07-28/tasks.md`(능력 협상 · 지원 메서드 · `Task` · 상태 · 생성 · 폴링 · 갱신 · 취소 · 알림 · 라우팅 헤더 · 오류 · 보안).
- SEP-2663 "Tasks Extension"(Final) — Motivation, Specification, Rationale, Backward Compatibility, Security Implications. 규칙 문장은 위 확장 명세와 같은 것을 확인했다. <https://modelcontextprotocol.io/seps/2663-tasks-extension>
- RFC 9728(3.3절과 머리의 날짜) · RFC 8414(3.3절) · RFC 9207(1절) · RFC 6750(3.1절의 `insufficient_scope`) · RFC 7591(머리의 날짜만).
- IETF Datatracker — `draft-ietf-oauth-client-id-metadata-document`의 최신 판 번호(03)와 날짜, `draft-ietf-oauth-v2-1`의 최신 판 번호(18). 초안의 본문은 읽지 않았다.
- Claude API 문서 "Tool search tool"(마크다운 원문) — 머리의 두 문제 · 동작의 일곱 단계 · 한계 · 쓰는 때 · 최적화 조언 · 캐시. <https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool>
- Anthropic "Advanced tool use"(2025-11-24) — 서버 다섯 개의 도구 수와 토큰, 도구 검색의 수치와 내부 시험 결과, 캐시 주석. "Code execution with MCP"(2025-11-04) — 두 문제와 150,000 → 2,000 토큰의 예, 격리 환경의 필요. "Writing effective tools for agents"(2025-09-11) — 도구를 적게 · 합치기 · 이름 붙이기. 셋 다 HTML을 받아 글만 뽑아 읽었다.

### 돌린 실험과 돌리지 못한 것

Python 3.12.3 · JDK 21.0.5 temurin · Linux x86_64 · 실험 날짜는 2026-12-31로 적음. 넷 모두 모형이고 네트워크 · 실제 인가 서버 · MCP SDK · 모델 호출이 없다.

- A. `a_auth.py` — 함수 호출로 흉내 낸 HTTP 교환. 401의 도전과 PRM, 범위를 합치는 클라이언트와 바꿔치우는 클라이언트의 상태 차례와 인가 횟수, 발견 단계의 검증 셋, 다른 서버용 토큰.
- B. `b_tasks.py` — 가상 시계의 Tasks 모형. 막고 기다리기와 핸들로 묻기, 확장을 알리지 않은 클라이언트, `input_required`, 다시 뜬 뒤 이어 묻기와 만료, 도구 오류, 취소, 남의 핸들.
- C. `c_tools.py` — 틀로 만든 도구 115개의 정의 크기(글자 수) · 이름 충돌 · 낱말 겹침 검색.
- D. `StepUp.java` — 도전 헤더를 읽어 다음 행동을 정하는 함수. 출력 다섯 줄 전부를 실었다(다섯째는 출처 대조 때 더함).
- 돌리지 못한 것: 실제 OAuth 인가 서버와 브라우저 흐름, CIMD 문서를 받아 가는 인가 서버, 공식 MCP SDK의 Tasks, Claude API의 도구 검색과 실제 토큰 수, 인가 확장 둘. 문서를 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/21-mcp-protocol/2-summary.md` — 장애 3의 "아주 긴 작업은 tasks 확장 같은 비동기 패턴을 검토한다(… 이 노트에서는 다루지 않음)" 줄 끝이나 "관련 주제·근거"의 후속 목록에 `[39-mcp-authorization-and-remote-servers](../39-mcp-authorization-and-remote-servers/2-summary.md) — 원격 서버의 인가 · Tasks 확장 · 도구가 많을 때`.
- `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md` — 4절 ①(받은 토큰을 그대로 넘기지 않는다)의 끝이나 "관련 주제·근거"에 `[39편] 2 ~ 5절 — 클라이언트가 그 서버의 토큰을 얻는 길`.
- `cs/security/14-oauth2-and-oidc/2-summary.md` — "관련 주제·근거"에 `[ai-engineering/39](../../ai-engineering/39-mcp-authorization-and-remote-servers/2-summary.md) — 인가 서버를 미리 모를 때(보호 자원 메타데이터 · 클라이언트 등록 · 범위 올리기)`.
- `cs/api-design/13-long-running-operations/2-summary.md` — "관련 주제·근거"에 `[ai-engineering/39] 7절 — 같은 설계를 MCP의 도구 호출에 넣은 Tasks 확장`.
- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "관련 주제·근거"에 `[39편] 8절 — 도구가 많을 때`.
- `cs/ai-engineering/29-context-engineering-and-agent-memory/2-summary.md` — 필요할 때 불러오기를 다루는 절의 끝에 `[39편] 8절 — 도구 정의를 검색으로 늦게 싣기`.

### 확인하지 못한 것

- 실험은 모두 모형이다. 인가 서버는 요청한 범위를 그대로 주고 사용자는 늘 동의한다. 실험 B의 "30초에 끊는다"와 "네 번까지 다시 보낸다"는 설명을 위해 정한 값이고 글에 (예시)로 적었다. 실험 C의 크기는 글자 수이지 토큰 수가 아니고, 검색은 낱말 겹침 점수라 실제 BM25나 정규식 검색보다 못하다.
- CIMD 초안과 OAuth 2.1 초안은 본문을 읽지 않았다. 글에 적은 CIMD의 요구는 MCP 명세가 옮겨 적은 것이다. 명세가 가리키는 판(00 · 13)과 최신 판(03 · 18)의 차이는 확인하지 않았다.
- `resource` 인자의 규칙은 MCP 명세의 문장으로 적었다. RFC 8707은 대조할 때 받아 2절의 절대 URI · 조각 금지만 확인했다.
- Tasks 확장의 단계를 "Stable"로 적은 근거는 `ext-tasks` README의 스키마 표다. "Extension Support Matrix"(어느 클라이언트가 지원하는가)는 열지 않았고 글에 지원 현황을 적지 않았다.
- 도구 수와 정확도의 수치(30 – 50개 · 49% → 74% · 79.5% → 88.1% · 55K · 134K · 150,000 → 2,000)는 모두 한 제공자의 문서와 글에 적힌 것이고 내부 시험이다. 글에 그렇게 적었다. 다른 제공자의 도구 검색 기능은 열지 않았다.
- 장애 2의 "새 인가 서버가 그 `client_id`를 모른다는 오류"는 오류 코드를 적지 않았다. OAuth의 오류 코드(RFC 6749)를 이번에 열지 않았다.
- 4절의 "MCP 클라이언트는 서버마다 인가 서버가 다를 수 있어 혼동 공격의 조건에 든다", 1번 정답의 "서버가 물을 상대가 따로 없다", 10번 정답의 "이름을 아는 클라이언트는 목록에 없는 도구도 부를 수 있다"는 출처의 문장이 아니라 명세의 규칙에서 끌어낸 풀이다.
- 적용 2절의 재시도 상한 2는 이 글이 정한 예시다. 명세는 "몇 번까지만"이라고 적는다.

### 출처 대조

출처 스물일곱(MCP 명세 · 확장 문서 · `ext-tasks` 저장소 · SEP-2663 · RFC 여섯 · Datatracker 둘 · Claude API 문서 · Anthropic 글 셋)을 새로 받아 사실 문장 약 130개(어림으로 센 수)를 대조하고 실험 넷을 모두 다시 돌렸다. 파이썬 실험 셋의 출력은 앞서 받은 것과 글자까지 같았고, 판 번호 · 날짜 · 오류 코드 · 도구 수와 토큰의 수치도 원문과 맞았다. 고친 것은 열다섯 가지다(같은 문제를 여러 자리에서 고친 것은 하나로 셈). 틀린 것: `ai-engineering/32`의 절 번호 넷(하류 호출 · 대상 검증 · 범위 최소화는 5절이 아니라 4절, 로컬 서버는 6절이 아니라 5절) · 적용 2절의 `decide`가 401에서는 앞서 받은 범위를 버려 이 글이 경고하는 잘못을 그대로 하던 것(합집합으로 고치고 만료된 401의 경우를 더해 다시 돌림 · 5절에도 그 규칙을 더함). 출처보다 더 말하거나 조건이 빠진 것: CIMD를 쓰면 인가 서버를 옮겨도 문제가 없다(새 인가 서버도 지원할 때만) · 72K → 3.5K 토큰을 내부 시험의 결과로 적은 것(시험은 정확도만) · 이미 가진 범위의 403은 사용자의 권한 문제라는 단정 · 로컬 서버가 사용자의 환경을 그대로 본다 · 403이 오류 로그에 남지 않는다 · 잘 알려진 경로로 받은 PRM의 검증 · 수명이 지난 작업은 `failed`로 표시될 수도 있음 · 문서 받아 오기의 SHOULD · 취소 실험의 일꾼이 취소를 보지 않게 만든 것임. 질문과 정답: 질문 7의 "네 번까지"가 첫 요청을 포함하는지 · 질문 6의 401이 첫 요청인지 · 정답 10의 제안 3에 받아들일 부분이 없던 것 · 답을 다 말하던 힌트 Q4. 남은 약한 곳: 실험은 모두 모형이고 실제 인가 서버 · SDK · 모델로 확인한 것이 없다. Tasks 실험 1절의 "받은 결과 0"은 계산한 값이 아니라 출력문에 적어 둔 값이다(30초에 끊기는 요청에 95초짜리 일이라 결론은 같다). CIMD와 OAuth 2.1 초안의 본문은 이번에도 읽지 않았고, 도구 수와 정확도의 수치는 한 제공자의 것뿐이다.

## 40-agent-harness-skills-and-hooks — 에이전트 하네스: 스킬과 훅 (2026-12-31)

### 범위

- 모델을 에이전트로 만드는 바깥 틀을 **만드는 쪽**에서 썼다. 하네스의 정의와 조각의 두 갈래(문맥에 싣는 것 · 모델 밖에서 도는 것), 지시가 실리는 자리(시스템 프롬프트의 기본값, 지시 파일이 실리는 차례와 때, 압축 뒤에 남는 것, 크기 상한), 스킬(폴더 꼴 · 머리말의 제약 · 세 단계의 공개 · 설명이 방아쇠 · 목록의 예산 · 불린 본문의 생애), 훅(사건 · 처리기 · 종료 코드 · 열린 실패와 `onFailure` · 결정의 차례 · 권한 규칙과의 차례 · 신뢰), 작업 목록(상태의 생애 · 완료 훅 · 기본으로 켜진 모델), 오래 도는 작업(두 실패 꼴 · 세션 사이에 남기는 파일 · 압축과 문맥 재시작 · 스스로 채점 · 멈춤 훅과 연속 상한).
- 읽는 자리는 20 뒤다. 폴더 번호는 40이라 커리큘럼에 새 소절 "22.21 에이전트 하네스 — 스킬과 훅"을 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 작업 목록대로 20 · 29다. 등급 칸은 같은 묶음의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B).
- 파일: `1-question.md`(9문항 — 모두 자료를 질문의 몸 안에 넣음) · `2-summary.md`(442줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 스킬 · `SKILL.md` · 하네스 · 훅 · `CLAUDE.md` · `AGENTS.md` · 작업 목록 · 압축을 찾았다. 스킬의 구조와 훅의 동작을 다룬 글은 없었다(하네스라는 낱말은 `ai-engineering/30 · 32`에, 스킬은 `ai-engineering/31 · 32`에 한두 줄씩). 그래서 썼다.
- 쓰는 쪽과의 경계(분석 종합 2절 마): `engineering-practice/23-ai-assisted-development`는 main에 있고 6절이 지침 파일(`AGENTS.md`의 형식 · 무엇을 적나 · 가까운 파일이 이김)을 다룬다. 이 글은 그것을 다시 쓰지 않고 하네스가 그 파일을 **어떻게 싣는가**(차례 · 때 · 압축 · 상한)만 썼다. 이 브랜치에는 그 폴더가 없어 링크 대신 코드 조각 글자로 가리켰다.
- 일부가 다뤄져 짧게 쓰고 가리킨 것: 루프 · 예산 · 종료 조건(`ai-engineering/20`), 압축 자체와 문맥 밖 노트 · 필요할 때 불러오기(`29` 4 · 6 · 7절), 서브에이전트와 평가자 꼴(`31` 5 · 6절), 권한 규칙의 차례 · 권한 단계 · 격리가 훅을 덮지 않는 것 · 스킬의 공급망(`32` 2 · 3 · 5절), 시스템 프롬프트의 구획과 역할(`42`), 하네스와 모델을 함께 평가(`30`), 도구 정의를 늦게 싣기(`39` 8절), 닫힌 실패와 열린 실패(`37`).
- 쓰지 않은 것: 플러그인과 마켓플레이스, 서브에이전트 정의 파일, 출력 스타일, 자동 기억(auto memory), 예약 작업과 백그라운드 명령의 상세, Claude Code의 훅 사건 하나하나의 입력 스키마, 프롬프트 훅 · 에이전트 훅의 응답 스키마, Agent SDK의 콜백 훅, 관리형 설정, Codex의 훅 사건 목록과 설정 문법, 스킬 평가 도구.

### 연 출처

모두 원문을 받아 읽었다(확인일 2026-12-31로 적음). Claude Code · Claude Platform · agentskills.io 문서는 마크다운 원문(`.md`)을, Anthropic의 글과 Codex 문서 · agents.md는 HTML을 받아 글만 뽑아 읽었다.

- Anthropic "Demystifying evals for AI agents"(2026-01-09) — 평가 하네스와 에이전트 하네스의 정의 두 문장. <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- Claude Code 문서 "How Claude Code works"(루프의 세 국면 · 하네스라는 말) · "Extend Claude Code"(조각마다의 문맥 값 표 · 훅과 스킬의 비교 표) · "Explore the context window"(압축 뒤에 남는 것의 표). <https://code.claude.com/docs/en/how-claude-code-works>
- Claude Code 문서 "How Claude remembers your project" — 실리는 차례와 때, 사용자 메시지로 전달, 200줄, 가져오기, `AGENTS.md`를 읽는 조건과 판, 강제가 아님, 압축 뒤. <https://code.claude.com/docs/en/memory>
- Claude Agent SDK 문서 "Modifying system prompts"(최소 기본 프롬프트 · 프리셋 · `append`) · "Track todos"(생애 · 기본으로 켜진 모델과 판). <https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts>
- Agent Skills 명세 "Specification" — 폴더 구조, 머리말의 칸과 제약, 단계적 공개의 수, 500줄, 한 단계 참조. <https://agentskills.io/specification>
- Anthropic 문서 "Agent Skills" — 세 단계의 글과 표, 스크립트의 출력만, Security considerations. <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview>
- Anthropic "Equipping agents for the real world with Agent Skills"(2025-10-16, 2025-12-18 덧붙임). <https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>
- Claude Code 문서 "Extend Claude with skills" — 머리말 표(1,536자 · `disable-model-invocation`), 부르는 쪽의 표, Skill content lifecycle, Skill descriptions are cut short. <https://code.claude.com/docs/en/skills>
- Claude Code 문서 "Hooks reference"(첫머리 · Exit code output · Timeouts · Block the action when a hook fails · Exit code 2 behavior per event · PreToolUse decision control · Stop · TaskCompleted · Security considerations) · "Automate actions with hooks"(첫머리) · "Configure permissions"(Precedence among rules, hooks, and mods). <https://code.claude.com/docs/en/hooks>
- OpenAI Codex 문서 "Custom instructions with AGENTS.md"(찾는 차례 · 이어 붙이기 · 32 KiB) · "Build skills"(단계적 공개 · 0.176.0의 변경 · 목록 예산) · "Hooks"(나란히 실행 · 오류와 시간 초과는 실행하게 둘 수 있음). `developers.openai.com/codex/…` 주소가 `learn.chatgpt.com/docs/…`로 넘어간다. <https://learn.chatgpt.com/docs/hooks>
- agents.md 사이트 — 가까운 파일이 이긴다는 문답(글에는 `engineering-practice/23`을 가리키는 데만 썼다). <https://agents.md/>
- Anthropic "Effective harnesses for long-running agents"(2025-11-26) · "Harness design for long-running application development"(2026-03-24) · "Building agents with the Claude Agent SDK"(루프의 세 국면이 같은 것만 확인 — 글에는 인용하지 않음).

### 돌린 실험과 돌리지 못한 것

JDK 21.0.5 temurin · bash · Linux x86_64 · 실험 날짜는 2026-12-31로 적음. 단일 파일 `HarnessModel.java`와 셸 스크립트 셋. 두 번 돌려 출력이 같았다. 셋 모두 모형이고 모델 호출 · 실제 제품이 없다.

- A. 스킬 N개(5 · 20 · 50 · 100)를 한 파일에 전부 넣을 때와 단계로 실을 때 요청에 실리는 글자 수, 목록 예산 8,000자에서 설명이 빠진 스킬을 찾는 과제의 수.
- B. 모형 하네스가 실제 셸 스크립트 셋(막는 훅 · 죽는 훅 · 늦는 훅)과 없는 파일을 프로세스로 띄워 종료 코드와 시간 초과를 문서의 규칙대로 해석. 여러 결정의 합치기.
- C. 손으로 만든 모형 에이전트로 멈춤 훅 유무, 채워질 수 없는 조건에서의 상한 · `stop_hook_active`, 진행 파일 유무에 따른 호출 수.
- 돌리지 못한 것: 실제 Claude Code · Codex의 스킬 목록 예산과 설명 빼기, 실제 훅의 열린 실패, 압축 뒤 스킬 본문의 다시 붙이기, 실제 모델이 스킬을 고르는 비율, 실제 장시간 작업. 문서를 인용했고 글의 실험 목록에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/20-agent-loop-and-tool-safety/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[40-agent-harness-skills-and-hooks](../40-agent-harness-skills-and-hooks/2-summary.md) — 루프 둘레의 틀(지시 파일 · 스킬 · 훅 · 오래 도는 작업)`.
- `cs/ai-engineering/29-context-engineering-and-agent-memory/2-summary.md` — 4절 "필요할 때 불러오기"의 끝이나 "관련 주제·근거"에 `[40편] 3절 — 스킬의 단계적 공개`, 7절 끝에 `[40편] 5 · 6절 — 작업 목록과 세션 사이에 남기는 파일`.
- `cs/ai-engineering/30-agent-evaluation/2-summary.md` — 에이전트 하네스를 풀이한 줄의 끝에 `[40편] 1절`.
- `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md` — 2절 "규칙은 모델이 아니라 하네스가 집행한다" 줄의 끝이나 "관련 주제·근거"에 `[40편] 4절 — 훅의 열린 실패와 권한 규칙과의 차례`.
- `cs/ai-engineering/31-agent-workflow-patterns-and-multi-agent/2-summary.md` — 5절(평가자와 고치는 쪽)의 끝에 `[40편] 6절 — 오래 도는 작업에서의 평가자`.
- `cs/engineering-practice/23-ai-assisted-development/2-summary.md` — 6절 "저장소에 적어 두는 것"의 끝이나 "관련 주제·근거"에 `[ai-engineering/40](../../ai-engineering/40-agent-harness-skills-and-hooks/2-summary.md) — 하네스가 지침 파일을 싣는 법과 훅 · 스킬(만드는 쪽)`. 이 글에서 그쪽으로 가는 링크도 두 브랜치가 합쳐진 뒤에 넣는다(지금은 코드 조각 글자).

### 확인하지 못한 것

- 실험은 모두 모형이다. 실험 A의 글자 수는 토큰 수가 아니고, 예산 8,000자와 "덜 쓴 것부터 뺀다"는 모형의 설정이다(Claude Code 문서는 예산이 문맥 창의 1%에 맞춰 커진다고만 적고 글자 수를 적지 않는다). 스킬을 찾는 조건을 낱말 일치로 놓은 것도 모형이다. 실험 C의 에이전트는 규칙대로 움직이고, C3의 "확인에 기능마다 1번"은 가정이다.
- Codex의 `project_doc_max_bytes`에 닿았을 때 마지막 파일이 통째로 빠지는지 잘리는지는 문서가 적지 않는다. 글은 "더 붙이지 않는다"는 문장과, 가까운 파일이 잘린다는 것을 풀이로 적었다. 3번 정답의 "실패로 드러나지 않는다"도 풀이다.
- Claude Code의 지시 파일에서 "시작한 폴더가 저장소 뿌리가 아닐 때 압축 뒤에 다시 읽는 파일이 어디까지인가"는 확인하지 않았다. 질문 2는 뿌리에서 시작한 경우만 묻는다.
- 판 번호(v2.1.277 · v2.1.268 · v2.1.295 · v2.1.304 · Codex CLI 0.176.0)와 수(1,536자 · 5,000 · 25,000토큰 · 600초 · 연속 8번 · 32 KiB · 2% · 8,000자)는 문서에 적힌 그대로 옮겼고 제품으로 확인하지 않았다. 판에 따라 바뀌는 값이라고 글에 적었다.
- Agent Skills를 열린 표준으로 낸 날짜(2025-12-18)는 Anthropic 글의 덧붙임 표시에서 읽었다. agentskills.io의 관리 주체는 확인하지 않아 글에 적지 않았다.
- "같은 사건의 훅이 나란히 도므로 차례에 기대는 검사는 한 훅 안에 쓴다", "목록이 끝의 정의로 남으려면 고칠 수 있는 것이 좁아야 한다", "멈춤 훅과 예산은 반대쪽을 본다", 설명을 고르는 쪽이 모델이라 39편의 도구 검색과 같은 모양이라는 것은 출처의 문장이 아니라 풀이다(글에 해석으로 표시).
- Anthropic의 장시간 작업 글 둘의 관찰(두 실패 꼴 · JSON이 덜 덮어쓰인다 · 문맥 불안 · 스스로 채점의 후함)은 한 제공자의 내부 실험이다. 글에 그 글의 말로 적었다.
- `stop_hook_active`가 도구를 부른 뒤에 `false`로 돌아가는지는 문서가 적지 않는다. 실험 C2의 셋째 줄은 돌아간다고 놓은 것이고, 줄곧 `true`로 놓은 결과를 함께 적었다.

### 출처 대조

글이 단 출처 열아홉(Claude Code 문서 여덟 · Agent SDK 문서 둘 · Anthropic 문서 하나 · Agent Skills 명세 · Codex 문서 셋 · Anthropic 글 넷)을 새로 받아 사실 문장 약 120개(어림으로 센 수)를 대조하고 실험 셋을 다시 돌렸다. 실험의 출력은 앞서 받은 것과 글자까지 같았고, 날짜 · 판 번호 · 한도의 수치 · 종료 코드의 표 · 결정의 차례도 원문과 맞았다. 고친 것은 열한 가지다(같은 문제를 여러 자리에서 고친 것은 하나로 셈). 출처보다 더 말하거나 조건이 빠진 것: "훅이 막는 것은 종료 코드 2뿐"(JSON의 거부로도 막으므로 "막는 종료 코드는 2뿐"으로 — 정리 글 · 정답 · 영역 목록) · `onFailure`가 `Stop` · `TaskCompleted` 훅에는 듣지 않는 것이 빠짐 · `stop_hook_active`를 보고 물러나라는 대처(이 값만 보면 남은 일이 있어도 물러난다. 모형을 바꿔 돌려 4/12에서 끝나는 것을 봄) · 제한 시간 600초에 예외 사건이 있음 · 그 밖의 종료 코드라도 유효한 JSON이 있으면 JSON이 정함 · 스킬 설명을 압축 뒤에 다시 싣는 것은 v2.1.304부터. 실험: C3의 호출 19번에 기록 3번이 들어 있다는 설명과 A의 이름 길이 · 전부 넣기의 셈 범위가 빠져 있던 것 · 없는 스크립트라도 해석기에 따라 종료 코드가 2가 되고 `Stop`에서는 그것이 막기로 다뤄지지 않는 것을 더함. 질문: 6번의 "파일이 없음"이 시작 실패인지 · 8번 설정 Y의 "없는 파일"이 실제 제품의 예외와 부딪치던 것을 고침. 단계 학습: 답을 다 말하던 힌트 셋(Q2 · Q3 · Q4). 남은 약한 곳: 실험은 모두 모형이고 실제 하네스로 확인한 것이 없다. Claude Code의 문서에 기댄 곳이 많아 판이 바뀌면 수치가 낡는다. 단계 학습에 실험 B · C의 절은 따로 없다.

## 41-dataset-engineering-and-synthetic-data — 데이터셋 만들기와 합성 데이터 (2026-12-31)

### 범위

- 평가셋과 파인튜닝 학습 자료를 **만드는 쪽**을 썼다. 두 쓰임의 요구 차이와 만드는 차례(나누기가 불리기 · 합성보다 앞), 고르기(실제 실패에서 시작 · 조각마다 뽑기와 운영 몫의 가중 · 양쪽을 다 넣기 · 레이블의 일치와 카파 · 평가셋의 레이블 오류), 불리기(EDA의 네 연산 · 변형은 원본과 한 묶음), 합성(Self-Instruct의 흐름과 거르기 · 합성 자료의 품질 · 쏠림과 output-first · 모델 붕괴), 중복 걸러내기(정규화와 해시 · shingle과 자카드 · MinHash와 띠 나누기), 누설 걸러내기(공개 데이터셋의 겹침 · 막는 검사 넷 · 카나리아 문자열 · 합성 평가셋과 만든 모델), 판과 기록(Datasheets · 예마다 적을 것 · JSONL).
- 읽는 자리는 24 뒤다. 폴더 번호는 41이라 커리큘럼에 새 소절 "22.22 데이터셋 만들기와 합성 데이터"를 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 작업 목록대로 01 · 19 · 24다. 등급 칸은 같은 영역의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항 — 모두 자료를 질문의 몸 안에 넣음) · `2-summary.md`(429줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 합성 데이터 · 합성 질문 · synthetic · MinHash · 근사 중복 · 증강 · augmentation · contamination · Self-Instruct · model collapse · JSONL · 카파 · 자카드 · ROUGE를 찾았다. 데이터셋을 만드는 일을 통으로 다룬 글은 없었다. MinHash · 카파 · ROUGE-L을 정의한 글도 없어 이 글에서 정의했다.
- 일부가 다뤄져 짧게 쓰고 가리킨 것: 누설의 정의와 네 경로 · 그룹 키 분할(`ai-engineering/01` 4절 · 적용 2절 — 이 글은 "같은 고객" 자리에 "같은 원본"을 넣은 경우만 실험했다), 골든셋 · 회귀셋 · 보류셋과 평가셋 과적합 · 군집(`19` 1 · 7절), RAG 문항에 적는 것과 합성 질문의 치우침(`33` 7절 · 장애 5), 운영 사례를 평가셋으로 되돌리기와 모은 날짜(`38` 6절), 프롬프트의 예시와 판(`42` 4 · 6절), 층화 추출과 가중(`data-analysis/02`), 중복의 기준(`data-analysis/18` 4절), 임계값의 맞바꿈(`data-analysis/32` 5절), 윌슨 구간(`data-analysis/08`), 학습 자료의 개인정보(`24` 장애 5 · `security/27`).
- 다시 정의하지 않은 것: 파인튜닝 · LoRA(`24`), 표준오차와 문항 수(`19` 2절), 임베딩의 코사인 유사도(`05`), 해시(`data-structure/05`).
- 쓰지 않은 것: 학습률 · 에폭 같은 파인튜닝의 설정, 강화 파인튜닝과 선호 자료, 이미지 · 음성 자료의 불리기, 능동 학습, 레이블 오류를 자동으로 찾는 알고리즘(confident learning)의 세부.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- Wang 외 "Self-Instruct"(arXiv 2212.10560 v2 — PDF를 글자로 바꿔 2.2절 · 3.1 – 3.3절 · 표 1 · 표 2). <https://arxiv.org/abs/2212.10560>
- Shumailov 외 "The Curse of Recursion"(arXiv 2305.17493 v3 — 정의 3.1 · 3.1절 · 4.1절 · 5.2절 · 6절). <https://arxiv.org/abs/2305.17493>
- Lee 외 "Deduplicating Training Data Makes Language Models Better"(arXiv 2107.06499 v2 — 초록 · 4.2절 · 5.1절 · 5.3절 · 부록 A). <https://arxiv.org/abs/2107.06499>
- Broder "On the resemblance and containment of documents"(1997 — 2절의 정의 · 3절의 정리 1과 증명). <https://www.cs.princeton.edu/courses/archive/spring13/cos598C/broder97resemblance.pdf>
- arXiv 초록 다섯(본문은 열지 않았다) — Lewis 외 2008.02637 · Northcutt 외 2103.14749 · Wei · Zou 1901.11196 · Gebru 외 1803.09010 · Elangovan 외 2102.01818(글에는 쓰지 않았다).
- Anthropic "Demystifying evals for AI agents"(과제를 만드는 0 – 3단계). <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents> · Claude 문서 "Define success criteria and build evaluations"(평가 설계 원칙 · 시험 사례를 더 만들기). <https://platform.claude.com/docs/en/test-and-evaluate/develop-tests>
- OpenAI "Supervised fine-tuning" · "Fine-tuning best practices" — 두 글 모두 머리에 셀프서비스 파인튜닝 API와 대시보드가 2026-12-15에 종료됐다고 적고, 절차와 권고를 보관된 글로 남겨 두었다. <https://developers.openai.com/api/docs/guides/supervised-fine-tuning> · <https://developers.openai.com/api/docs/guides/fine-tuning-best-practices>
- BIG-bench `docs/doc.md`(GitHub API로 원문 · main `092b196c` · 저장소는 보관 상태). <https://github.com/google/BIG-bench/blob/main/docs/doc.md>
- scikit-learn 1.10.0 — `cohen_kappa_score` API 문서 · 사용자 안내 "Cohen's kappa". <https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html>
- Hugging Face Hub "Dataset Cards"는 받아 읽었지만 글에 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

Python 3.12.3 · JDK 21.0.5 · Linux x86_64, 표준 라이브러리만, 2026-12-31. 모두 넣은 값으로 돌린 모의실험이고 모델 호출은 없다. 시드 114.

- A. `a_dedup.py` — 문서 1,950건에서 글자 비교 · 정규화 해시 · shingle 자카드(임계값 다섯) · MinHash(k 16 · 64 · 256의 오차) · 띠 나누기(후보 쌍과 놓친 쌍). 두 번 돌려 출력이 같음.
- B. `b_leak.py` — 원본 1,500건 × 변형 4개를 불린 뒤 나눔 · 먼저 나눔 · 불리지 않음으로 1-NN과 나이브 베이즈의 시험 점수와 참값, 불리기의 이득(원본 40 – 1,200건). 약 1분.
- C. `c_synth.py` — 쏠린 생성기의 주제 분포, ROUGE-L 0.7 거르기, 세대를 거친 되먹임(실제 자료 10% 섞기 포함). 두 번 돌려 출력이 같음.
- D. `d_evalset.py` — 무작위 200문항과 조각마다 40문항, 틀린 레이블(무작위 · 같은 버릇)에서의 두 모델 점수, 일치율과 카파(scikit-learn 문서의 예로 셈을 확인).
- E. `LeakGate.java` — 평가 문항과 학습 자료의 겹침 검사.
- 돌리지 못한 것: 실제 모델로 자료를 합성하는 일, 파인튜닝, 임베딩으로 뜻이 같은 글 찾기, Lee 외의 설정(서명 9,000)으로 큰 말뭉치를 거르는 일. 논문과 문서의 값을 인용했다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/24-fine-tuning-vs-rag-decision/2-summary.md` — "관련 주제·근거"의 "연결" 목록에 `[41편](../41-dataset-engineering-and-synthetic-data/2-summary.md) — 평가셋과 학습 자료를 만드는 법`. 본문 장애 2의 대처 "학습 전에 평가셋을 만든다" 줄과 판단 순서 4의 "학습 데이터(수백~수천 예시)" 줄이 이 주제와 닿는다.
- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[41편] — 평가셋을 고르고 누설을 걸러내는 법`. 본문 적용 2절 "평가 체계를 처음 만들 때"와 닿는다.
- `cs/ai-engineering/01-ml-in-one-page/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[41편] — 변형 · 합성 자료에서의 누설과 겹침 검사`. 본문 4절의 경로 ① · ④와 닿는다.
- `cs/ai-engineering/33-rag-evaluation/2-summary.md` — 7절의 "문서에서 LLM으로 만든다(합성)" 줄 끝에 `합성 자료의 쏠림과 확인은 [41편] 4절`.
- `cs/ai-engineering/38-online-evaluation-and-feedback-loops/2-summary.md` — 6절 "왜곡 1"(좋아요가 달린 답을 미세 조정 자료로 다시 넣는 일) 줄 끝에 `만든 자료로 되풀이해 학습할 때의 일은 [41편] 4절`.

### 확인하지 못한 것

- Lewis 외 · Northcutt 외 · Gebru 외는 초록만 열었다. 초록에 있는 수만 썼다. Wei · Zou는 출처 대조 때 본문의 10.3절까지 열었다.
- Self-Instruct의 본문은 ROUGE-L을 어떤 꼴(정밀도 · 재현율 · F)로 셈했는지 읽은 대목에 적지 않는다. 실험 C는 LCS의 정밀도와 재현율의 조화평균으로 셈했고 글에 그렇게 밝혔다.
- MinHash 추정의 오차 `√(J(1−J)/k)`는 출처의 식이 아니라 비율의 표준오차로 이 글이 셈한 것이다(실험 A [3]의 평균 절대 오차가 그 0.7 – 0.85배로 나와 맞는다).
- "파라미터가 많은 모델은 외우는 쪽에 가깝다" · "평가셋을 뒤의 기간에서 뽑으면 겹침이 준다" · "합성 평가셋을 만든 모델로 평가받으면 자기가 쓸 법한 답을 맞힌다"는 해석으로 표시했다. 출처로 확인한 문장이 아니다.
- OpenAI의 안내는 종료된 서비스의 보관된 글이다. "최소 10개 · 50 – 100개"는 그 서비스의 수였고 다른 제공자나 직접 학습에 그대로 맞는다는 근거는 없다.
- BIG-bench의 카나리아 문자열을 학습 말뭉치를 만드는 쪽이 실제로 거르는지는 확인하지 않았다. GUID는 글에 옮기지 않았다(옮기면 이 글이 걸러질 대상이 된다).
- 실험은 모두 장난감 자료다. 낱말을 무작위로 뽑아 만든 문의여서 실제 글의 근사 중복(인용 · 서명 · 양식)보다 가르기 쉽다.

### 출처 대조

글이 단 출처 열넷(논문 여덟 · Anthropic 글 하나 · Claude 문서 하나 · OpenAI 문서 둘 · BIG-bench 문서 · scikit-learn 문서)을 새로 받아 사실 문장 약 110개(어림으로 센 수)를 대조하고 실험 다섯을 모두 다시 돌렸다. 실험의 출력은 글에 실은 것과 글자까지 같았고, 영문 인용과 논문의 수치도 원문과 맞았다. 고친 것은 열다섯 가지다(같은 문제를 여러 자리에서 고친 것은 하나로 셈). 틀리거나 어긋난 것: "변형은 새 정보가 아니다"(EDA의 저자들은 새 낱말이 들어오는 것을 효과의 까닭으로 든다 — 3절의 제목과 설명) · 실험 B의 끼워 넣기가 EDA와 다른데 "EDA의 연산"이라 적은 것 · 실험 D에서 버릇을 따라 한 모델 나의 실제 정답률이 86%가 아니라 82.8% · 78.3%인 것이 빠짐 · "나눈 뒤에 고치는 길은 없다"(적용 3절의 학습 쪽에서 빼기와 어긋남) · 임계값 0.1에서 걸린 437쌍이 모두 같은 양식이라 적은 것(435쌍) · 외우는 모델의 점수가 부푼다는 문장의 근거가 Lewis 외로 되어 있던 것(Lee 외 5.3절로). 출처보다 더 말하거나 조건이 빠진 것: 사람끼리의 일치를 모델의 "상한"으로 단정한 것 · Lee 외가 실제 자카드 0.8도 함께 본 것 · 10%를 남겨도 성능이 떨어지기는 한 것 · Self-Instruct의 확인자가 저자 한 명인 것 · MinHash의 오차가 "식대로" 준다고 한 것 · 학습 자료도 쏠린 레이블 오류는 배우는 것. 나머지 셋은 가리키는 말 하나와 정답의 셈 · 표현이다. 남은 약한 곳: 논문 셋은 초록으로만 대조했다. 실험은 낱말을 무작위로 뽑은 장난감 자료여서 수치는 방향으로만 읽어야 한다. 시간으로 나누기와 합성 평가셋을 만든 모델로 재는 일의 위험은 출처 없이 해석으로 남아 있다.

## 44-document-ingestion-and-parsing-for-retrieval — 검색을 위한 문서 수집과 파싱 (2026-12-31)

### 범위

- 원천이 DB의 행이 아니라 **문서**(웹 쪽 · 위키 · 공유 폴더의 파일)일 때의 수집을 썼다. 수집의 다섯 자리(받기 · 뽑기 · 싣기 · 바뀐 것 가르기 · 지우기), HTML에서 본문 뽑기(`main` · 본문 추출 · 숨긴 요소 · 표 · 인코딩), 마크다운의 제목(ATX · Setext · 울타리 코드 블록 · 앞머리), 뒤 단계로 넘기는 공통 꼴(블록 · 제목 경로 · 메타데이터 · 문서 ID의 정규화), 권한 싣기(ACL · 거부의 우선 · 그룹을 펼칠 것인가), 바뀐 문서 찾기(변경 목록 · 조건부 요청 · sitemap · 전체와 증분 수집), 무엇의 해시로 가르나(바이트 · 본문 · 본문 + 메타데이터 · 파서의 판 · 청크의 경계), 삭제(원천의 삭제 표시와 목록 대조 · 안전장치).
- 읽는 자리는 15 앞이다. 폴더 번호는 44라 커리큘럼에 새 소절 "22.23 검색을 위한 문서 수집과 파싱"을 더해 그 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 선행 칸은 작업 목록대로 data-engineering/05 · 08 · 15다(15는 읽는 차례로는 뒤인데 목록이 선행으로 적어 그대로 두었다). 등급 칸은 같은 영역의 새 주제들과 같이 "권장"으로 두었다(분석의 등급은 B). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항 — 모두 자료를 질문의 몸 안에 넣음) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 12개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 파싱 · 파서 · 보일러플레이트 · Readability · front matter · sitemap · ETag · 조건부 요청 · ACL · 권한 필터 · 내용 해시 · 재색인 · 삭제 전파를 찾았다. 문서에서 글과 구조를 뽑는 일과 문서 원천의 변경을 가려내는 일을 통으로 다룬 글은 없었다.
- 범위를 좁힌 것: 작업 목록의 범위에는 PDF가 있지만 PDF에서 글을 뽑는 일(글 층 · 읽는 차례 · 스캔본 · `pdftotext`의 세 방식 · RAG로 넘기는 세 길)은 `ai-engineering/36` 4절 · 6절이 이미 실험과 함께 다룬다. 이 글은 PDF를 4절에서 두 줄로 가리키기만 하고 HTML과 마크다운을 중심으로 썼다.
- 일부가 다뤄져 짧게 쓰고 가리킨 것: 원천이 DB일 때의 전파(outbox · CDC)와 문서 단위 통째 교체 · 청크 해시로 건너뛰기 · 임베딩 모델 교체(`18` 3절 · 적용 3절 — 이 글은 청크의 경계가 건너뛴 몫을 정한다는 것만 실험했다), 검색 단계의 권한 필터(`15` 적용 3절 — 이 글은 그 칸을 채우는 쪽만), 조건부 요청과 304(`network/34` 5절 — 이 글은 수집기의 쓰임과 약한 검증자만), 대체 문자와 정규화(`architecture/04`), 검색된 글 속의 지시(`22`), 지운 뒤에 남는 사본(`18` 적용 4절 · `data-engineering/12`), 접근 제어의 모델(`security/15`), 멱등 재실행(`data-engineering/08`), 변경 스트림(`data-engineering/05`), 검색 인덱스의 불일치 감지(`database/48` 6절).
- 다시 정의하지 않은 것: 청크 · 임베딩 · top-k(`15`), 파생 데이터 · 신선도(`18` · `data-engineering/01`), BM25(`database/46`), 멱등(`reliability/13`).
- 쓰지 않은 것: 자바스크립트로 그려지는 쪽의 렌더링, 크롤링의 예절(요청 간격 · robots.txt의 문법), 워드 · 스프레드시트 · 이메일 같은 다른 형식의 파서, OCR, 언어 감지, 수집기의 병렬 처리와 재시도(`reliability`의 글들이 다룬다), 특정 벡터 저장소의 필터 문법.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- RFC 9110 "HTTP Semantics"(8.8 검증자 · 8.8.1 · 8.8.2 · 8.8.2.2 · 8.8.3 · 13.1.2 · 13.1.3 · 15.4.5 · 15.5.11). <https://www.rfc-editor.org/rfc/rfc9110>
- RFC 3986(6.2.2 문법 기반 정규화와 그 하위 절). <https://www.rfc-editor.org/rfc/rfc3986> · RFC 9309(1절 · 3절). <https://www.rfc-editor.org/rfc/rfc9309>
- WHATWG HTML Living Standard(받은 판의 머리에 "Last Updated 1 January 2027" — 4.4.14 `main` · 6.1 `hidden`). <https://html.spec.whatwg.org/multipage/grouping-content.html> · <https://html.spec.whatwg.org/multipage/interaction.html>
- CommonMark Spec 0.31.2(4.2 · 4.3 · 4.5 — "front matter" · "YAML"이라는 말이 전문에 없는 것도 확인). <https://spec.commonmark.org/0.31.2/>
- sitemaps.org "Sitemaps XML format"(`<lastmod>`의 설명). <https://www.sitemaps.org/protocol.html>
- Microsoft Graph "Use delta query to track changes in Microsoft Graph data"(쪽의 끝에 2025-04-30 고침 — 호출의 차례 · 상태 토큰 · `@removed` · 차례와 중복의 주의). <https://learn.microsoft.com/en-us/graph/delta-query-overview>
- Microsoft Graph "Create, update, and delete items in a Microsoft Graph connection"(2024-11-07 고침 — 세 성분 · `deny`의 우선 · 그룹을 펼치지 말 것 · 전체와 증분 수집). <https://learn.microsoft.com/en-us/graph/connecting-external-content-manage-items>
- Azure AI Search "Security filters for trimming results in Foundry IQ (Azure AI Search)"(2026-11-23 고침 — 보안 필터 패턴 · 주체는 문자열일 뿐 · 모든 질의에 필터 · `mergeOrUpload`로 권한 칸만 고치기). <https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search>
- Google Drive API "Retrieve changes"(2026-11-07 고침 — 시작 토큰 · 변경 모음의 차례 · `includeRemoved`). <https://developers.google.com/workspace/drive/api/guides/manage-changes>
- OWASP LLM08:2025 Vector and Embedding Weaknesses(위험의 보기 · 완화책 · 시나리오 1 · 2). <https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/>
- Mozilla Readability.js README(GitHub API로 원문 · main `ab4027a8` · `package.json`의 판 0.6.0). <https://github.com/mozilla/readability>
- Unstructured "Document elements and metadata"(요소의 보기 · 종류의 표 · 메타데이터 칸의 표) · "Partitioning"(파일 형식을 알아내 형식별 함수로 보내는 대목 — 글에는 쓰지 않았다). <https://docs.unstructured.io/open-source/concepts/document-elements>
- LangChain `libs/core/langchain_core/indexing/api.py`(GitHub API로 원문 · 이 파일의 마지막 커밋 `42c80e00`, 2026-12-21 — `index()`의 설명과 해시를 셈하는 함수). <https://github.com/langchain-ai/langchain/blob/master/libs/core/langchain_core/indexing/api.py>
- LangChain의 문서 쪽 "indexing" 안내는 주소가 개요 쪽으로 넘어가 열지 못했다. 소스의 설명으로 대신했다.

### 돌린 실험과 돌리지 못한 것

Python 3.12.3(표준 라이브러리 + 이미 깔려 있던 markdown-it-py 3.0.0) · JDK 21.0.5 · Linux x86_64, 2026-12-31. 모두 넣은 값으로 돌렸고 임베딩 · 모델 호출은 없다. 시드 115.

- A. `a_html.py`(`corpus.py` · `extract.py`와 함께) — 안내 쪽 40장을 태그만 지우기 · 글자 노드 전부 · `main`의 구조로 뽑아 본문 밖의 글의 몫, 120자 청크의 중복, BM25 검색(모델 질문 40 · 주제 질문 8), 표의 꼴, 숨긴 문단, EUC-KR 바이트를 UTF-8로 읽은 결과. 두 번 돌려 출력이 같음. 스크립트의 `track` 값만 지운 쪽으로 같은 검색을 한 [3-1]은 출처 대조 때 더했다.
- B. `b_markdown.py` — 31행 글에서 정규식과 CommonMark 파서가 찾은 제목, 정규식의 경계로 자른 청크의 울타리. 질문 2의 글(물결표 울타리)도 같은 파서로 확인했다.
- C. `c_incremental.py` — 500장의 2회차에서 해시의 대상마다 다시 처리하는 수와 놓친 권한, 메타데이터만 고친 문서, 청크 해시 재사용(절 단위와 120자), 끊긴 목록에서의 목록 대조 삭제와 상한. 파서의 판([4])은 출처 대조 때 옛 파서와 새 파서를 실제로 갈라 다시 만들었다.
- D. `d_conditional.py` — localhost에 서버를 띄워 ETag와 `If-None-Match`, `Last-Modified`와 `If-Modified-Since`(같은 초 안의 변경).
- E. `IngestPlanner.java` — 문서마다 할 일(건너뜀 · 메타데이터만 · 다시 처리 · 지움)과 목록 대조 삭제의 멈춤.
- 돌리지 못한 것: 실제 사이트 · 위키 · 공유 폴더의 수집, Readability.js · Unstructured의 실행, Graph 델타 질의와 Drive 변경 API의 호출, 임베딩, 스타일 시트로 숨긴 글의 판정. 문서를 인용했다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 주제로 가는 링크 한 줄을 넣으면 좋다.

- `cs/ai-engineering/15-rag-pipeline/2-summary.md` — 1절 "파이프라인 전체"의 그림 아래 첫 줄("오프라인 단계는 문서가 바뀔 때 다시 돈다") 끝에 `수집과 정제는 [44편](../44-document-ingestion-and-parsing-for-retrieval/2-summary.md)`. "관련 주제·근거"의 선행 목록에도 한 줄.
- `cs/ai-engineering/18-index-freshness-and-reembedding/2-summary.md` — 3절 "변경·삭제를 전파하는 길"의 첫 줄(이중 쓰기 · outbox · CDC의 단일 출처를 가리키는 줄) 뒤에 `원천이 DB가 아니라 문서(웹 쪽 · 공유 폴더)일 때는 [44편] 6 – 8절`.
- `cs/ai-engineering/36-multimodal-inputs-and-document-understanding/2-summary.md` — 6절 마지막 줄(청크에 쪽 번호와 문서 ID를 싣는다) 끝에 `HTML · 마크다운의 구조와 권한을 싣는 일은 [44편] 2 – 5절`.
- `cs/data-engineering/05-change-data-capture/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[ai-engineering/44](../../ai-engineering/44-document-ingestion-and-parsing-for-retrieval/2-summary.md) — 로그가 없는 원천(문서)의 변경 가려내기`.
- `cs/data-engineering/08-idempotent-pipelines-and-backfill/2-summary.md` — "관련 주제·근거"의 후속 목록에 `[ai-engineering/44] — 비정형 문서 수집의 멱등과 목록 대조 삭제`.
- `cs/ai-engineering/22-prompt-injection-and-llm-security/2-summary.md` — 장애 1(검색 문서 속 지시)의 대처 줄 끝에 `숨긴 글을 수집에서 빼는 일은 [44편] 2절`.

### 확인하지 못한 것

- Readability.js의 점수와 "짧으면 규칙을 풀어 다시 뽑고 가장 긴 글을 돌려준다"는 것은 main `ab4027a8`의 소스에서 확인했다. 실제로 돌려 보지는 않았다.
- "`main`이 없는 쪽은 짐작해야 하므로 뽑힌 글자 수를 센다" · "404 한 번으로 지우면 잠깐의 장애에 색인이 깎인다" · "증분과 전체 수집을 함께 돌리는 것이 보통이다" · "수집기의 계정이 읽을 수 있었다는 사실이 사용자의 권한을 말해 주지 않는다"는 해석으로 표시했다. 출처로 확인한 문장이 아니다.
- 실험 A의 추출기는 `hidden`과 `aria-hidden="true"`만 본다. 스타일로 숨긴 글을 얼마나 잡을 수 있는지는 재지 않았다. `aria-hidden`을 색인에서 빼는 것이 맞는지는 출처로 확인하지 않았다(바꾼 질문으로만 물었다).
- 실험 A의 BM25는 이 글이 쓴 작은 구현이고 한국어 형태소 분석이 없다(글자 묶음을 빈칸으로 나눈다). 수치는 방향으로만 읽어야 한다. 쪽의 꼴도 장난감이어서 실제 사이트의 보일러플레이트 비율과 다르다.
- 실험 C의 "목록이 300건에서 끊김"은 넣은 값이다. 실제 커넥터가 끊긴 목록을 오류 없이 돌려주는 빈도는 확인하지 않았다. 지울 몫의 상한 5%와 Java 보기의 50%는 예시다.
- Graph 델타 질의 · Drive 변경 API는 문서만 읽었다. 토큰의 유효 기간은 자원마다 달라(디렉터리 객체는 7일) 글에는 "정해진 기간만 유효하다"까지만 썼다.
- LangChain 소스는 main의 것이다. 배포된 판(`langchain-core` 1.9.8, 2026-12-29)에 같은 글이 들어 있는지는 대조하지 않았다.
- Azure 문서의 제품 이름은 받은 날 기준 "Foundry IQ (Azure AI Search)"다. 글의 본문에서는 "Azure AI Search"로 적었다.

### 출처 대조

글이 단 출처 열넷(RFC 셋 · HTML 표준 · CommonMark · sitemaps.org · Microsoft 문서 셋 · Drive 문서 · OWASP · Readability.js · Unstructured · LangChain 소스)을 새로 받아 사실 문장 약 120개(어림으로 센 수)를 대조하고 실험 다섯을 다시 돌렸다. 출력은 글에 실은 것과 글자까지 같았다. 고친 것은 열다섯 가지다(같은 문제를 여러 자리에서 고친 것은 하나로 셈). 틀린 것: 실험 A에서 다른 주제의 쪽을 올린 까닭을 메뉴로 적은 것(스크립트의 `track` 값을 지우면 16개가 1개로 준다 — 실험 [3-1]을 더함) · 본문의 해시에 판이 없으면 옛 파서의 글이 남는다고 한 것(뽑은 글의 해시는 새 파서의 글에서 달라진다. 남는 것은 뽑기 전에 건너뛴 문서다 — 실험 C의 [4]를 다시 만들고 질문 9를 고침) · 바이트의 해시는 놓치는 것이 없다고 한 것(권한은 바이트에 없다) · LangChain이 "같은 구조"라 한 것(두 해시를 합치므로 메타데이터만 바뀌어도 다시 넣는다) · 틀린 인코딩이 늘 예외 없이 읽힌다고 한 것(엄격한 디코딩은 예외를 던진다) · Readability.js의 500자를 결과의 조건으로만 적은 것 · (다)에 남은 같은 청크의 설명 · 첫머리의 "환불 안내" 결과. 조건이 빠진 것: `hidden="until-found"` · 그룹을 펼치지 말라는 대목의 대상이 외부 그룹인 것 · Azure의 패턴이 내장 ACL 지원을 쓸 수 없을 때의 것 · 질문 4의 거부 우선이 Graph의 규칙인 것 · 경로의 대소문자 · 15편 실험 1이 잰 것은 제목 경로가 아니라 문서 제목인 것 · PDF의 구조가 "기본으로" 없는 것. 남은 약한 곳: 실험은 장난감 쪽이고, 스크립트의 값이 순위를 흔든 정도는 그 값의 꼴과 청크의 크기에 달렸다. 스타일로 숨긴 글은 재지 않았다. "해석"으로 적은 운영의 권고는 출처 없이 남아 있다.
