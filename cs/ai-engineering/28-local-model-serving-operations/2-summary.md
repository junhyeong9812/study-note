# ai-engineering/28-local-model-serving-operations — 로컬 모델 서버 운영 — 정리 (힌트)

## 해결하는 문제

[27편](../27-quantization-and-model-formats/2-summary.md)은 내 GPU에 맞는 모델 파일을 고르는 데서 끝났다. [09편](../09-inference-serving-and-batching/2-summary.md)은 여러 요청을 한 GPU에 태우는 원리를 논문으로 봤다.
이 편은 그 사이에서 빠진 것, 곧 고른 파일을 **서버로 띄울 때 정하는 값**을 다룬다. 문맥 길이를 몇으로 잡나, 넘치면 서버가 무엇을 하나, 모델을 언제 메모리에 올리고 내리나, 동시에 몇 요청을 받나, `messages`가 어떤 문자열이 되어 모델에 들어가나.
[25편](../25-ai-symptom-index/2-summary.md)의 증상 "응답이 잘림" · "첫 토큰이 늦음"의 로컬 서버 쪽 원인이 여기에 있다. 지연을 재는 법은 [10편](../10-inference-latency-metrics/2-summary.md)으로 넘어간다.

모델 서버를 띄우고 긴 대화를 보냈다. 오류는 없는데 모델이 처음에 준 지시를 잊었다.

```text
  보낸 것   [system][기억할 것][질문 1][답 1] … [질문 5][답 5][마지막 질문]     324토큰
  서버의 문맥 길이 256토큰
                      ╳ 앞에서부터 버림
  모델이 본 것 [system]                 [질문 2] … [답 5][마지막 질문]         243토큰   HTTP 200
  (실험 A″ — 자르는 규칙은 Ollama `server/prompt.go`)
```

- 요청은 성공으로 끝난다. 버려진 메시지가 있다는 것은 응답에 적히지 않는다.
- 다른 서버는 문맥을 넘는 요청을 400으로 거절한다(실험 A). 같은 넘침에 서버마다 하는 일이 다르다.

쉬운 예: 작업대가 하나뿐인 공방.
- 작업대의 넓이가 정해져 있다. 재료가 넘치면 직원이 먼저 올린 것부터 말없이 치운다 — 또는 "안 들어갑니다"라고 돌려보낸다.
- 손님이 한동안 없으면 작업대를 접어 창고에 넣는다. 다음 손님은 작업대를 다시 펴는 동안 기다린다.
- 작업대 하나를 넷으로 나눠 네 사람이 쓰면 한 사람의 자리는 4분의 1이다.

똑같은 구조다.\
작업대의 넓이 = 문맥 길이, 말없이 치우기 = 조용한 절단, 접어 넣기 = 모델 내림, 나눠 쓰기 = 병렬 슬롯.

실무 예:
- Ollama 문서: 기본 문맥 창은 4096토큰이고, 모델은 5분 동안 요청이 없으면 메모리에서 내려간다(FAQ, 2026-12-23 확인).
- llama.cpp 서버: `-c 1024 -np 4`로 띄우면 슬롯 하나의 문맥이 256토큰이 되어, 슬롯 하나일 때 받던 361토큰 요청을 400으로 거절한다(실험 B).

## 동작·원리

### 1. 요청 하나가 지나는 길 — 손잡이의 자리

```text
  messages(JSON)
     │ ① 채팅 템플릿          역할 · 구분 토큰을 넣어 문자열 하나로          (7절)
     ▼
  프롬프트 문자열
     │ ② 토크나이저           토큰 수가 정해진다
     ▼
  토큰 N개
     │ ③ 문맥 길이 검사       N > 문맥이면 거절하거나 자른다                 (2 · 3절)
     ▼
     │ ④ 대기열 · 슬롯 배정   빈 슬롯이 없으면 기다리고, 대기열이 차면 거절  (4절)
     ▼
     │ ⑤ 모델이 올라와 있나   없으면 적재부터 — 첫 요청의 지연               (5 · 6절)
     ▼
  프리필 → 디코드 → 응답(중단 사유 · 토큰 수)                                (8절)
```

- 이 편이 보는 런타임은 셋이다.
  - *llama.cpp 서버(`llama-server`)*: llama.cpp 위의 HTTP 서버. 문서가 꼽는 기능에 GPU · CPU 추론, OpenAI API 호환 경로, 여러 사용자를 위한 병렬 디코딩, 연속 배칭이 있다(server README "Features").
  - *Ollama*: 모델을 메모리에 올리고 내리는 일을 스스로 맡는 로컬 서버. 기본으로 자기 컴퓨터 안에서만 닿는 루프백 주소의 11434번 포트에 묶인다(FAQ).
  - *vLLM*: OpenAI의 Completions · Chat API를 구현한 HTTP 서버를 주는 GPU 서빙 엔진([09편](../09-inference-serving-and-batching/2-summary.md) 3절의 PagedAttention이 여기서 나왔다).
- 같은 손잡이가 런타임마다 다른 이름과 다른 기본값으로 있다(2026-12-23에 연 문서 · 소스 기준).

| 손잡이 | `llama-server` | Ollama | vLLM |
|---|---|---|---|
| 문맥 길이 | `-c`(기본 0 = 모델에서 읽음) | `num_ctx` · `OLLAMA_CONTEXT_LENGTH` | `--max-model-len`(기본: 모델 설정에서) |
| 동시 요청 | `-np`(기본 −1 = 자동) | `OLLAMA_NUM_PARALLEL` | `max_num_seqs` |
| 유지 · 내림 | `--sleep-idle-seconds`(기본 꺼짐) | `keep_alive`(기본 5분) | 이 편이 연 문서에는 없다 |
| GPU에 올릴 몫 | `-ngl`(기본 auto) · `--fit`(기본 on) | 자동 — `ollama ps`로 확인 | `gpu_memory_utilization` |
| 채팅 템플릿 | 파일 메타데이터의 Jinja · `--chat-template` | Modelfile의 `TEMPLATE`(Go 템플릿) | 토크나이저 설정의 Jinja · `--chat-template` |

### 2. 문맥 길이 — 세 개의 다른 수

```text
  모델이 학습된 길이   ├───────────────────────────────────────────────┤ 131,072   (파일 머리의 context_length)
  서버가 잡은 길이     ├──────┤ 4,096                                              (설정 · 기본값)
  요청 하나            ├─프롬프트─┼─출력─┤                                         (둘의 합이 서버 길이 안에)
```

- *문맥 길이(context length)*: 모델이 한 번에 메모리에 두고 볼 수 있는 토큰 수의 상한(Ollama "Context length"). 프롬프트와 출력이 같은 창을 나눠 쓴다(vLLM `max_model_len`의 설명: "prompt and output").
  - 흔한 오해: "모델 카드에 적힌 문맥 길이만큼 쓸 수 있다." 그 수는 학습된 상한이고, 실제로 쓰는 값은 서버가 잡은 길이다. [27편](../27-quantization-and-model-formats/2-summary.md) 실험 D에서 본 대로 131,072토큰을 다 채우면 KV 캐시만 16 GiB다.
- 서버가 길이를 작게 잡는 까닭은 메모리다. KV 캐시는 문맥 토큰 수에 비례한다([08편](../08-kv-cache-and-inference-memory/2-summary.md) 2절). Ollama 문서도 문맥을 늘리면 모델을 돌리는 데 필요한 메모리가 는다고 적는다.
- 기본값은 런타임마다, 같은 런타임의 문서끼리도 다르다.
  - Ollama: FAQ는 기본 4096토큰이라 적는다. "Context length" 문서는 VRAM에 따라 고른다고 적는다 — 24 GiB 미만 4k, 24 – 48 GiB 32k, 48 GiB 이상 256k. Modelfile 문서의 `num_ctx` 줄은 기본 2048이라 적는다(셋 다 2026-12-23의 `main`). 문서로 정할 수 없으니 `ollama ps`의 `CONTEXT` 칸으로 실제 값을 본다.
  - `llama-server`: `-c`의 기본은 0이고 모델에서 읽는다. 다만 `--fit`이 기본으로 켜져 있어, 지정하지 않은 값을 장치 메모리에 맞게 조정한다. `--fit`이 고를 수 있는 문맥의 하한은 기본 4096이다(`--fit-ctx`).
  - vLLM: 지정하지 않으면 모델 설정에서 끌어온다. `-1`이나 `auto`를 주면 GPU 메모리에 들어가는 가장 큰 길이를 고른다(`vllm/config/model.py`의 `max_model_len` 설명).
- 요청으로 바꾸는 길도 런타임마다 다르다. Ollama의 자체 API는 `options.num_ctx`를 받는다. OpenAI 호환 경로에는 문맥을 정하는 칸이 없어, `PARAMETER num_ctx`를 적은 Modelfile로 새 모델을 만들어 그 이름을 부른다(Ollama "OpenAI compatibility").

### 3. 넘칠 때 — 거절, 앞을 버림, 도중에 멈춤

```text
  (가) 프롬프트가 문맥보다 길다
       거절          HTTP 400 · 오류에 토큰 수가 적힌다              llama-server · vLLM
       앞을 버림      HTTP 200 · 오래된 메시지가 빠진 채 생성         Ollama(기본)
  (나) 생성하다 문맥이 찬다
       멈춤          중단 사유 = 길이 한도                           llama-server(기본)
       밀어내며 계속   앞쪽 토큰을 버리고 이어서 생성                  llama-server --context-shift · Ollama(기본)
```

- **거절하는 쪽**: `llama-server`는 프롬프트가 슬롯의 문맥보다 길면 400과 `exceed_context_size_error`를 준다. 오류에 프롬프트 토큰 수와 문맥 크기가 들어 있다(실험 A). vLLM은 "This model's maximum context length is … tokens."로 시작하는 검증 오류를 낸다(`vllm/renderers/params.py`). 이 검증 오류는 HTTP 400 `BadRequestError`로 바뀌어 돌아간다(`vllm/entrypoints/serve/exception_handling/error_response.py`). 프롬프트를 잘라서 받게 하려면 요청에 `truncate_prompt_tokens`를 준다 — vLLM의 확장이다(vLLM "OpenAI-Compatible Server").
- **앞을 버리는 쪽**: Ollama의 `chatPrompt`는 문맥을 넘는 메시지를 버리되 마지막 메시지와 system 메시지는 남긴다고 주석에 적는다. 코드는 앞에서부터 메시지를 하나씩 빼며 들어갈 때까지 되풀이한다(`server/prompt.go`).
  - 이 동작은 요청의 `truncate`가 정한다. 적지 않으면 참이다(`server/routes.go`의 `req.Truncate == nil || *req.Truncate`).
  - 버렸다는 기록은 디버그 수준 로그 한 줄이다(`slog.Debug("truncating input messages which exceed context length", …)`). 응답에는 표시가 없다.
- **생성 도중**: `llama-server`는 프롬프트와 출력의 합이 문맥에 닿으면 멈추고 `finish_reason`을 `length`로 준다. `max_tokens`를 넘겨 멈춘 것과 같은 값이다(실험 A). 구분하려면 `usage`의 두 토큰 수를 더해 본다.
  - *문맥 밀기(context shift)*: 문맥이 찼을 때 앞쪽 토큰을 버려 자리를 만들고 생성을 잇는 것. `llama-server`에서는 기본으로 꺼져 있다(`--context-shift`). Ollama의 요청에는 같은 뜻의 `shift`가 있고 적지 않으면 참이다 — 거짓이면 밀지 않고 오류를 낸다(`api/types.go`의 주석 · `server/routes.go`).
- 중단 사유를 성공 판정에 넣는 일은 [11편](../11-llm-api-client-contract/2-summary.md) 3절이 단일 출처다. 이 편이 더하는 것은 "서버가 프롬프트를 줄였는지는 중단 사유로 알 수 없다"는 점이다.

### 실험: 문맥이 넘칠 때 (실험 A)

`llama-server`를 문맥 256토큰으로 띄우고 OpenAI 호환 경로 `/v1/chat/completions`로 요청을 보냈다. 모델은 SmolLM2 135M Instruct의 `Q4_K_M` 파일(105,454,432바이트)이고 CPU로만 돌렸다.

```python
# serve_lab.py 핵심 — Ollama chatPrompt의 자르기 고리를 옮긴 것(A″)
def keep_like_ollama(messages, limit):
    last = len(messages) - 1
    for start in range(last + 1):
        system = [m for m in messages[:start] if m["role"] == "system"]
        candidate = system + messages[start:]
        if tokens_of(candidate) <= limit or start == last:
            return start, candidate
```

(실험, llama.cpp b13638(`cbe12fcef`) CPU 빌드 · `-ngl 0 --threads 4` · Python 3.12.7 · Linux x86_64, 2026-12-23 — `temperature 0`, 두 번 돌려 출력이 같음)

```text
[A] 문맥 256토큰 · 슬롯 1 (-c 256 -np 1)
  서버 로그: srv    load_model: initializing, n_slots = 1, n_ctx_slot = 256, kv_unified = 'false'
  긴 프롬프트(361토큰)      → HTTP 400  error.message='request (361 tokens) exceeds the available context size (256 tokens), try increasing it'  {'type': 'exceed_context_size_error', 'n_prompt_tokens': 361, 'n_ctx': 256}
  짧은 프롬프트(35토큰) 상한 없음 → HTTP 200  finish_reason=length  prompt_tokens=35  completion_tokens=221
  짧은 프롬프트 max_tokens=1000    → HTTP 200  finish_reason=length  prompt_tokens=35  completion_tokens=221
  짧은 프롬프트 max_tokens=20      → HTTP 200  finish_reason=length  prompt_tokens=35  completion_tokens=20
[A'] 같은 서버에 --context-shift 를 더함
  긴 프롬프트                      → HTTP 400  error.message='request (361 tokens) exceeds the available context size (256 tokens), try increasing it'  {'type': 'exceed_context_size_error', 'n_prompt_tokens': 361, 'n_ctx': 256}
  짧은 프롬프트 max_tokens=400     → HTTP 200  finish_reason=length  prompt_tokens=35  completion_tokens=400
    응답 400자 · 앞 '1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1' · 끝 '9, 59, 59, 59, 59, 59, 59, 59, 59, 59, 5'
    prompt_tokens + completion_tokens = 435 (문맥 256)
    응답 최상위 키 = ['choices', 'created', 'id', 'model', 'object', 'system_fingerprint', 'timings', 'usage']
[A''] 앞에서부터 버리는 자르기(Ollama chatPrompt 의 고리를 옮긴 모형) — 토큰 수는 이 서버의 템플릿 · 토크나이저로 셈
  대화 14개 메시지 = 324토큰
  num_ctx=4096  버린 메시지  0개(system 은 남김) · 남은 14개 = 324토큰 · '암호 힌트' 메시지 있음 · 오류 없음
  num_ctx=256   버린 메시지  4개(system 은 남김) · 남은 10개 = 243토큰 · '암호 힌트' 메시지 없음 · 오류 없음
  num_ctx=128   버린 메시지  9개(system 은 남김) · 남은  5개 = 108토큰 · '암호 힌트' 메시지 없음 · 오류 없음
```

- 관찰 1: 프롬프트가 문맥보다 길면 이 서버는 생성하지 않고 400을 준다. 오류에 361과 256이 둘 다 적혀 있어 무엇을 줄일지 알 수 있다.
- 관찰 2: 출력 상한을 주지 않은 요청과 `max_tokens=1000`인 요청이 똑같이 221토큰에서 멈췄다. 35 + 221 = 256, 문맥이 찬 것이다. `max_tokens=20`에서 멈춘 요청과 `finish_reason`이 같다.
- 관찰 3: `--context-shift`를 켜면 합이 435토큰으로 문맥 256을 넘는다. 생성이 이어지는 동안 앞쪽 토큰이 버려졌다는 뜻이다. 응답의 끝은 같은 수의 반복이었다 — 세던 자리를 잃은 것으로 읽을 수 있다(작은 모델이라 까닭을 단정하지 않는다).
- 관찰 4: A″는 Ollama를 돌린 것이 **아니다**. Ollama 소스의 자르기 규칙을 Python으로 옮기고 토큰 수만 이 서버로 셌다. 문맥 256에서 "기억할 것"이 든 두 번째 메시지가 빠지고, 남은 243토큰은 문맥 안이라 어떤 오류도 날 까닭이 없다.

### 4. 병렬 슬롯과 메모리

```text
  llama-server -c 1024 -np 4            llama-server -c 1024 -np 4 -kvu(통합 KV)
  ┌──────┬──────┬──────┬──────┐         ┌───────────────────────────┐
  │ 256  │ 256  │ 256  │ 256  │         │ 슬롯 넷이 1024를 함께 쓴다  │
  └──────┴──────┴──────┴──────┘         └───────────────────────────┘
  슬롯마다 256토큰까지                    요청 하나가 1024까지(남이 쓰는 만큼 준다)

  Ollama  문맥 2K × 병렬 4 → 8K를 잡는다(메모리가 그만큼 더 든다)
```

- *슬롯(slot)*: `llama-server`가 요청 하나를 처리하는 자리. 수는 `-np`로 정한다. 요청마다 KV 캐시가 따로 있어야 하므로([08편](../08-kv-cache-and-inference-memory/2-summary.md) 4절) 슬롯 수는 메모리를 나누는 수다.
- 나누는 방향이 런타임마다 반대다.
  - `llama-server`: 잡아 둔 문맥(`-c`)을 슬롯 수로 **나눈다**. 문서의 말로 슬롯의 문맥은 "할당한 `--ctx-size`를 맞춰 늘린(padded) 뒤 `--parallel`로 나눈 것"이고 학습된 상한을 넘지 않는다(server README의 `context_length` 설명). 통합 KV(`-kvu`)면 버퍼 하나를 모든 시퀀스가 함께 쓰고, 슬롯 수를 자동으로 두면 통합 KV가 기본이다.
  - Ollama: 문맥에 병렬 수를 **곱한다**. 문서의 예는 2K 문맥에 병렬 4면 8K 문맥이 되고 메모리를 더 잡는다는 것이다(FAQ "How does Ollama handle concurrent requests?").
  - vLLM: 한 반복에 처리할 시퀀스의 최대 수가 `max_num_seqs`다. KV 캐시가 모자라면 요청을 선점하고, 자리가 나면 다시 계산한다(vLLM "Optimization and Tuning"의 "Preemption"). 선점의 원리는 [09편](../09-inference-serving-and-batching/2-summary.md) 3절.
- 기본값(2026-12-23 확인): Ollama의 `OLLAMA_NUM_PARALLEL`은 정하지 않으면 MLX on Metal 밖의 백엔드에서 1이다. 동시에 올려 둘 모델 수 `OLLAMA_MAX_LOADED_MODELS`의 기본은 GPU 수 × 3(CPU 추론이면 3)이다. `llama-server`의 `-np` 기본은 −1(자동)이고, 이 실험의 빌드에서 자동은 슬롯 4개였다(실험 B).
- 슬롯이 다 차면 요청은 기다린다. Ollama는 대기열이 `OLLAMA_MAX_QUEUE`(기본 512)를 넘으면 503으로 거절한다(FAQ · "Errors"). 넘친 요청을 거절하는 까닭은 [reliability/12](../../reliability/12-backpressure-and-load-shedding/2-summary.md).
- 슬롯이 여럿이면 같은 반복에 함께 계산한다. `llama-server`의 연속 배칭(`-cb`)은 기본으로 켜져 있다. 원리는 [09편](../09-inference-serving-and-batching/2-summary.md) 2절이 단일 출처다.

### 실험: 슬롯 수와 슬롯마다의 문맥 (실험 B)

같은 `-c 1024`에서 슬롯 옵션만 바꿔 띄우고, 실험 A의 361토큰 프롬프트를 보냈다.

(실험, 실험 A와 같은 환경, 2026-12-23 — 두 번 돌려 출력이 같음)

```text
[B] 같은 -c 1024 를 슬롯 수만 바꿔서
  -np 1            total_slots=1  n_slots = 1, n_ctx_slot = 1024, kv_unified = 'false'
      361토큰 프롬프트 → HTTP 200  finish_reason=length  prompt_tokens=361  completion_tokens=8
  -np 4            total_slots=4  n_slots = 4, n_ctx_slot = 256, kv_unified = 'false'
      361토큰 프롬프트 → HTTP 400  error.message='request (361 tokens) exceeds the available context size (256 tokens), try increasing it'  {'type': 'exceed_context_size_error', 'n_prompt_tokens': 361, 'n_ctx': 256}
  -np 4 -kvu       total_slots=4  n_slots = 4, n_ctx_slot = 1024, kv_unified = 'true'
      361토큰 프롬프트 → HTTP 200  finish_reason=length  prompt_tokens=361  completion_tokens=8
  (슬롯 지정 없음)       total_slots=4  n_slots = 4, n_ctx_slot = 1024, kv_unified = 'true'
      361토큰 프롬프트 → HTTP 200  finish_reason=length  prompt_tokens=361  completion_tokens=8
```

- 관찰 1: `-np 4`만 더했는데 같은 요청이 400이 됐다. 문맥 설정은 그대로 1024인데 슬롯의 문맥이 256이 됐기 때문이다. 오류 문구의 "256"이 내가 준 `-c`와 다른 수라는 데서 알아차릴 수 있다.
- 관찰 2: 통합 KV에서는 슬롯의 문맥이 1024로 보인다. 요청 하나가 전체를 쓸 수 있다는 뜻이지 넷이 동시에 1024씩 쓸 수 있다는 뜻이 아니다 — 풀은 하나다. 통합 KV가 찼을 때의 기본 동작은 가장 새 요청을 멈췄다가 나중에 다시 계산하는 것이다(`--kv-unified-preempt`, 기본 켜짐 — server README).
- 관찰 3: 슬롯을 지정하지 않은 줄이 넷째 줄이다. 이 빌드의 자동은 슬롯 4개 · 통합 KV였다. 실제 값은 시작 로그의 `n_ctx_slot`과 `GET /props`의 `total_slots`로 본다.

### 5. 적재 · 유지 · 내림 — 첫 요청이 느린 까닭

```text
  요청 ──▶ 모델이 올라와 있나? ──예──▶ 바로 프리필
                 │아니오
                 ▼
          파일을 읽어 메모리(GPU)에 올린다 ──▶ 프리필       ← 이만큼이 첫 요청에 더해진다
  …마지막 요청 뒤 유지 시간이 지나면 내린다(메모리를 돌려준다)
```

- 가중치 파일은 수 GB다. 프로세스의 메모리와 GPU로 올리는 데 시간이 걸리고, 올려 두면 메모리를 차지한다. 그래서 런타임은 "쓰지 않으면 내린다"와 "늘 올려 둔다" 사이의 값을 손잡이로 둔다. 실행 환경을 새로 만드는 호출이 느린 일반 구조는 [reliability/42](../../reliability/42-cold-start-and-scale-from-zero/2-summary.md)가 단일 출처다.
- Ollama(FAQ · API 문서, 2026-12-23 확인)
  - 기본으로 모델을 5분 동안 메모리에 두었다가 내린다. 요청의 `keep_alive`나 서버의 `OLLAMA_KEEP_ALIVE`로 바꾼다. 요청의 값이 서버의 값을 이긴다.
  - `keep_alive`의 값: 기간 문자열(`"10m"`) · 초 단위 수 · 음수(계속 올려 둠) · `0`(응답 뒤 바로 내림).
  - 미리 올리기: 프롬프트 없이 모델 이름만 보낸다(`{"model": "…"}`). 빈 요청에 `keep_alive: 0`이면 내린다. 이때 응답의 `done_reason`은 각각 `load` · `unload`다.
  - 응답의 `load_duration`이 모델을 올리는 데 쓴 시간(나노초)이다. API 문서의 응답 예에는 이 값이 6,338,219,291인 것과 5,025,959인 것이 있다 — 6.3초와 5밀리초다.
  - 새 모델을 올릴 메모리가 모자라면 새 요청은 기다리고, 쉬는 모델이 내려가 자리가 나면 올라간다. GPU 추론에서 모델을 동시에 올리려면 새 모델이 VRAM에 통째로 들어가야 한다.
- `llama-server`(server README)
  - 모델을 읽는 동안 `GET /health`는 503과 `"Loading model"`을 주고, 준비되면 200을 준다.
  - `--sleep-idle-seconds`를 주면 그 시간 동안 들어온 작업이 없을 때 잠든다. 잠들면 모델과 KV 캐시를 메모리에서 내리고, 새 작업이 오면 다시 올린다. 기본은 꺼짐(−1)이다.
  - `GET /health` · `/props` · `/models` · `/metrics`는 작업으로 세지 않는다. 모델을 깨우지도, 쉬는 시간을 다시 세지도 않는다.
  - 적재 방식의 기본(`--load-mode auto`)은 장치가 지원하면 `mmap`이다. 파일을 매핑해 쓰므로, 페이지 캐시에 없는 파일은 디스크에서 읽는 시간이 적재에 든다([os/14](../../os/14-mmap-and-page-cache/2-summary.md)에 비춘 해석).
- vLLM은 시작이 무겁다. 문서는 같은 구성으로 다시 띄울 때 첫 토큰까지의 시간을 줄이는 길로 컴파일 캐시 재사용 등을 든다(vLLM "Optimization and Tuning"). 쉬면 내리는 손잡이는 이 편이 연 문서에서 찾지 못했다.

### 실험: 잠든 서버의 첫 요청 (실험 C)

`--sleep-idle-seconds 2`로 띄우고, 깨어 있을 때의 요청과 3.5초 쉰 뒤의 첫 요청을 5번씩 쟀다(출력 8토큰).

(실험, 실험 A와 같은 환경, 2026-12-23 — 세 번 돌린 범위. 105 MB 모델 · 파일이 페이지 캐시에 있는 상태)

```text
[C] 적재 · 내림 · 첫 요청 (--sleep-idle-seconds 2)
  시작: /health 의 변화 = 503@88ms, 200@699ms
  깨어 있을 때 요청 5번: 223 – 454 ms
  3.5초 쉰 뒤: /props is_sleeping=True · /health=200 · 그 뒤에도 is_sleeping=True
  잠든 뒤 첫 요청 5번: 1163 – 1347 ms (HTTP 200)
  서버 로그:
    que    start_loop: entering sleeping state
    srv  handle_sleep: server is entering sleeping state
    que    start_loop: exiting sleeping state
    srv  handle_sleep: server is exiting sleeping state
```

- 세 번의 범위: `/health`가 200이 되기까지 699 – 774 ms, 깨어 있을 때 210 – 533 ms, 잠든 뒤 첫 요청 994 – 1468 ms.
- 관찰 1: 잠든 뒤의 첫 요청은 깨어 있을 때보다 약 0.5 – 1초 길다. 105 MB 모델이 페이지 캐시에 있을 때의 값이다. 수 GB의 모델을 디스크에서 GPU로 올리면 더 길다 — Ollama 문서의 예가 6.3초였다(5절).
- 관찰 2: 잠든 서버의 `/health`는 200이다. 그리고 `/health`를 부른 뒤에도 `is_sleeping`은 참이다. 헬스 체크가 "준비됨"이라 답해도 다음 요청은 적재를 기다린다.
- 관찰 3: 시작 직후에는 `/health`가 503을 준다. 모델을 읽는 동안과 잠든 동안은 서로 다른 상태이고, 헬스 체크는 앞의 것만 알려 준다.

### 6. GPU와 CPU에 나눠 싣기

```text
  VRAM  ┌───────────────────────┐          시스템 메모리 ┌───────────────┐
        │ 층 0 – 19 · KV 캐시     │  ◀─ 층마다 오감 ─▶   │ 층 20 – 31     │
        └───────────────────────┘                      └───────────────┘
  ollama ps 의 PROCESSOR 칸:  100% GPU  ·  48%/52% CPU/GPU  ·  100% CPU
```

- 모델이 VRAM에 다 들어가지 않으면 일부 층만 GPU에 올리고 나머지는 CPU로 돌릴 수 있다. 돌아가기는 하지만 느려진다. Ollama 문서는 가장 좋은 성능을 내려면 모델을 CPU로 넘기지 말라고 적는다("Context length").
- `llama-server`: `-ngl`이 VRAM에 둘 층 수의 상한이다. 수 · `auto` · `all`을 받고 기본은 `auto`다. `--fit`(기본 on)은 지정하지 않은 인자를 장치 메모리에 들어가게 조정하고, 장치마다 남겨 둘 여유의 기본은 1024 MiB다(`--fit-target`).
- Ollama: 올릴 때 필요한 VRAM을 지금 남은 양과 견준다. GPU 하나에 통째로 들어가면 그 GPU에 올린다 — PCI 버스를 오가는 데이터가 줄어 대체로 가장 빠르다. 들어가지 않으면 가진 GPU 전체에 나눠 올린다(FAQ "How does Ollama load models on multiple GPUs?").
  - 올라간 결과는 `ollama ps`의 `PROCESSOR` 칸에 `100% GPU` · `100% CPU` · `48%/52% CPU/GPU`처럼 나온다(FAQ).
- 문맥 길이는 여기와 이어져 있다. 문맥을 늘리면 KV 캐시가 커지고, 그만큼 GPU에 올릴 수 있는 층이 준다(2절의 메모리 관계와 위 동작을 이은 해석). "문맥을 늘렸더니 느려졌다"의 한 원인이다.
- KV 캐시의 자료형도 손잡이다. Ollama의 `OLLAMA_KV_CACHE_TYPE`은 기본 `f16`이고, `q8_0`은 메모리를 약 절반으로, `q4_0`은 약 4분의 1로 줄인다고 문서가 적는다(FAQ — Flash Attention이 켜져 있을 때). 줄인 값의 손실은 [27편](../27-quantization-and-model-formats/2-summary.md)의 양자화와 같은 종류다.
- 이 절의 동작은 이 PC에서 돌리지 않았다(GPU 빌드를 쓰지 않음). 문서를 인용했다.

### 7. 채팅 템플릿 — messages가 문자열이 되는 자리

```text
  [{"role":"system","content":"Answer with one word."},
   {"role":"user","content":"What is the capital of France?"}]
        │ 채팅 템플릿(모델마다 다르다)
        ▼
  <|im_start|>system\nAnswer with one word.<|im_end|>\n
  <|im_start|>user\nWhat is the capital of France?<|im_end|>\n
  <|im_start|>assistant\n                    ← 여기서부터 모델이 잇는다
```

- *채팅 템플릿(chat template)*: 역할과 내용의 목록을 그 모델이 기대하는 토큰 열로 바꾸는 규칙. Hugging Face 문서의 설명: 채팅 모델도 토큰 열을 이어 쓸 뿐이고, 대화는 `<|user|>` 같은 제어 토큰이 든 토큰 열로 바뀌어 들어간다. 형식은 여러 가지이고 같은 기반 모델에서 미세 조정한 모델끼리도 다를 수 있다("Chat templates").
  - 흔한 오해: "`messages`는 모델이 직접 받는 입력이다." 모델이 받는 것은 문자열(토큰 열) 하나다. `messages`는 서버가 템플릿으로 풀어 쓰기 전의 꼴이다.
- 템플릿의 끝에 붙는 "이제 assistant가 말할 차례"라는 표시도 템플릿의 일이다. Hugging Face 문서는 이것을 `add_generation_prompt`로 켠다(위 그림의 마지막 줄).
- 템플릿이 있는 곳
  - GGUF: 파일 메타데이터의 `tokenizer.chat_template`([27편](../27-quantization-and-model-formats/2-summary.md) 5절). `llama-server`는 기본으로 이것을 쓰고, `--chat-template`이나 `--chat-template-file`로 바꾼다. 서버가 쓰는 템플릿은 `GET /props`의 `chat_template`에, `messages`를 푼 결과는 `POST /apply-template`에 나온다(server README).
  - Ollama: Modelfile의 `TEMPLATE`. 문법은 Go 템플릿이다(Modelfile 문서).
  - vLLM: 토크나이저 설정에 든 Jinja2 템플릿. 없으면 `--chat-template`으로 주고, 그것도 없으면 채팅 요청이 전부 오류가 된다(vLLM "Online Serving"의 "Chat Template").
- 템플릿이 모델과 맞지 않아도 서버는 오류를 내지 않는다. 문자열은 문자열이라 모델은 무엇이든 이어 쓴다. 틀린 것은 답의 질로만 드러난다(실험 D).

### 실험: 같은 messages, 다른 템플릿 (실험 D)

(실험, 실험 A와 같은 환경, 2026-12-23 — `max_tokens 24` · `temperature 0`, 두 번 돌려 출력이 같음)

```text
[D] 같은 messages, 다른 채팅 템플릿
  모델 메타데이터의 템플릿(지정 없음)
    프롬프트 = '<|im_start|>system\nAnswer with one word.<|im_end|>\n<|im_start|>user\nWhat is the capital of France?<|im_end|>\n<|im_start|>assistant\n'
    prompt_tokens=26 finish_reason=stop 응답 = 'The capital of France is Paris.'
  --no-jinja --chat-template llama2
    프롬프트 = '[INST] Answer with one word.\nWhat is the capital of France? [/INST]'
    prompt_tokens=20 finish_reason=length 응답 = '\n\nOPT:\n[a]. Paris\n[b]. Paris\n[c]. Rome\n[d]. Paris'
  --chat-template chatml
    프롬프트 = '<|im_start|>system\nAnswer with one word.<|im_end|>\n<|im_start|>user\nWhat is the capital of France?<|im_end|>\n<|im_start|>assistant\n'
    prompt_tokens=26 finish_reason=stop 응답 = 'The capital of France is Paris.'
  --chat-template llama2
    프롬프트 = 'llama2'
    prompt_tokens=3 finish_reason=length 응답 = '015/2016/2017/2018/2019/'
```

- 관찰 1: 맞는 템플릿에서는 모델이 한 문장으로 답하고 스스로 멈췄다(`stop`). 다른 모델의 형식(`[INST] … [/INST]`)을 씌우면 객관식 보기 같은 글을 이어 쓰다가 상한에 걸렸다(`length`). 네 요청 모두 HTTP 200이다.
- 관찰 2: 마지막 줄은 이 빌드에서 본 동작이다. Jinja 엔진이 켜진 채(기본) `--chat-template llama2`를 주자 프롬프트가 글자 `llama2`가 됐다. 질문은 모델에 가지 않았고 `prompt_tokens`는 3이다. 같은 꼴로 준 `chatml`은 이름으로 읽혔다(셋째 줄 — 이 모델의 템플릿과 같은 형식이라 결과가 첫 줄과 같다). 문서는 내장 템플릿의 이름만 받는다는 단서에 "`--jinja`가 이 옵션보다 앞에 있지 않으면"을 달아 둔다. 두 이름이 다르게 읽힌 까닭은 소스에서 확인하지 않았다.
- 관찰 3: 알아차릴 단서는 `prompt_tokens`였다. 같은 `messages`가 설정에 따라 26 · 20 · 3토큰이 됐다. 그리고 `/apply-template`이 모델이 실제로 받는 문자열을 그대로 보여 줬다.
- 이 모델은 1억 3천만 파라미터의 작은 모델이다. 답의 내용이 아니라 "형식이 틀려도 오류가 없다"는 것만 읽는다.

### 8. OpenAI 호환 API — 같은 꼴, 다른 범위

```text
  OpenAI SDK ──base_url만 바꿈──▶ /v1/chat/completions ──▶ llama-server · Ollama · vLLM
                                   ├ 요청 칸의 일부만 받는다
                                   ├ 런타임의 손잡이는 이 꼴 밖에 있다(문맥 길이 · 유지 시간)
                                   └ 응답에 런타임만의 칸 · 값이 더 있다
```

- 세 런타임 모두 OpenAI의 Chat Completions와 같은 꼴의 경로 `/v1/chat/completions`를 준다. 클라이언트는 `base_url`만 바꿔 붙일 수 있다.
- "호환"은 부분집합이다. Ollama 문서는 OpenAI API의 일부를 지원한다고 적고 칸마다 지원 여부를 표시한다. `/v1/chat/completions`에서 `tool_choice` · `logit_bias` · `user` · `n`은 지원하지 않는 칸이고 Logprobs도 지원하지 않는 기능이다(2026-12-23 확인). 받지 않는 칸을 보냈을 때 오류가 나는지 무시되는지는 문서에 없어 확인하지 못했다.
- 런타임의 손잡이는 이 꼴 밖에 있다.
  - Ollama: OpenAI API에는 문맥 크기를 정하는 길이 없다. 바꾸려면 Modelfile로 새 모델을 만든다(2절). API 키는 클라이언트가 값을 요구해 넣지만 Ollama는 무시한다("required but ignored").
  - vLLM: OpenAI API에 없는 인자는 클라이언트의 `extra_body`로 넘긴다(예: `top_k`).
- 응답도 조금씩 다르다. `llama-server`의 응답에는 `timings`가 더 있다(실험 A의 응답 최상위 키: `choices` · `created` · `id` · `model` · `object` · `system_fingerprint` · `timings` · `usage`). Responses 경로의 중단 사유에는 OpenAI의 열거에 없는 `context_limit` 등이 있고, 문서는 열거값을 엄격하게 검사하는 클라이언트는 이 값을 허용해야 한다고 적는다(server README).
- 인증은 기본이 아니다. `llama-server`의 `--api-key` 기본은 없음이다. vLLM 문서는 `--api-key`가 `/v1` 등 일부 경로만 지키고 같은 서버의 다른 경로(`/invocations`)는 지키지 않는다고 경고한다. 바깥에 열 때의 인증은 [security/10](../../security/10-authentication-basics/2-summary.md).
- 클라이언트가 지킬 계약(스트림 · 중단 사유 · 타임아웃)은 [11편](../11-llm-api-client-contract/2-summary.md)이 단일 출처다.

## 쓰이는 자료구조·알고리즘

| 구조·알고리즘 | 쓰임 | 이어지는 노트 |
|---|---|---|
| 고정 크기 창과 앞에서부터 버리기 | 문맥 길이 · 메시지 자르기 · 문맥 밀기 | 실험 A, [04편](../04-tokenization-and-token-cost/2-summary.md) |
| 고정 수의 슬롯(자원 풀)과 한도 있는 대기열 | 병렬 요청 · 대기열이 차면 503 | 실험 B, [reliability/12](../../reliability/12-backpressure-and-load-shedding/2-summary.md) |
| 유지 시간(TTL)과 오래 쉰 것부터 내리기 | `keep_alive` · 올려 둘 모델 수의 상한 | 실험 C, [reliability/42](../../reliability/42-cold-start-and-scale-from-zero/2-summary.md) |
| 파일 매핑(`mmap`)과 페이지 캐시 | 모델 적재 · 다시 올릴 때의 시간 | [os/14](../../os/14-mmap-and-page-cache/2-summary.md) |
| 템플릿 엔진(Jinja · Go 템플릿) | `messages` → 프롬프트 문자열 | 실험 D |
| KV 캐시 크기 식 | 문맥 × 동시 요청의 메모리 | [08편](../08-kv-cache-and-inference-memory/2-summary.md) |

## 적용 — 풀어나가는 법

### 1. 증상에서 손잡이로

| 증상 | 먼저 볼 것 | 원인 후보 | 절 |
|---|---|---|---|
| 긴 대화에서 앞의 지시를 잊는다. 오류는 없다 | 응답의 프롬프트 토큰 수 · 서버가 잡은 문맥(`ollama ps`의 `CONTEXT`) | 프롬프트가 문맥을 넘어 앞이 버려졌다 | 2 · 3 |
| 긴 입력만 400 | 오류 문구의 두 수(프롬프트 · 문맥) | 문맥 설정이 작다 · 슬롯으로 나뉘었다 | 3 · 4 |
| 답이 문장 중간에서 끝난다 | `finish_reason`과 `prompt_tokens + completion_tokens` | 출력 상한, 또는 문맥이 찼다 | 3 |
| 한동안 안 쓴 뒤의 첫 요청만 느리다 | `load_duration` · `is_sleeping` | 유지 시간이 지나 모델이 내려갔다 | 5 |
| 문맥을 늘렸더니 토큰 속도가 떨어졌다 | `ollama ps`의 `PROCESSOR` | 일부가 CPU로 넘어갔다 | 6 |
| 답이 형식 없이 늘어지거나 엉뚱하다 | `/apply-template`의 결과 · `prompt_tokens` | 채팅 템플릿이 모델과 맞지 않는다 | 7 |
| 동시 요청이 몰리면 503 | 대기열 한도 · 병렬 수 | 대기열이 찼다 | 4 |

### 2. 띄우기 전에 정할 값

1. **쓰려는 문맥 길이**를 먼저 정한다. 가장 긴 프롬프트의 토큰 수에 출력 상한을 더한 값이다. 토큰 수는 글자 수로 어림하지 않고 그 모델의 토크나이저로 센다([04편](../04-tokenization-and-token-cost/2-summary.md)).
2. **동시 요청 수**를 정한다. KV 캐시의 몫은 `문맥 길이 × 동시 요청 수 × 토큰당 KV`다([08편](../08-kv-cache-and-inference-memory/2-summary.md) 4절). `llama-server`에서는 `-c`에 이 곱을 주거나 통합 KV를 쓰고, Ollama에서는 `num_ctx`가 곱해져 잡힌다는 것을 셈에 넣는다(4절).
3. **가중치 + KV 캐시 + 여유가 VRAM에 드는지** 센다([27편](../27-quantization-and-model-formats/2-summary.md) 적용 1). 넘치면 등급 · 문맥 · 동시 요청 수 가운데 하나를 줄인다. 줄이지 않으면 일부가 CPU로 넘어간다(6절).
4. **유지 시간**을 정한다. 요청이 드문드문 오고 첫 요청의 지연이 문제면 길게 두거나 계속 올려 둔다. 메모리를 다른 일과 나눠 써야 하면 짧게 두고, 그 대신 첫 요청의 타임아웃을 적재 시간까지 넣어 잡는다([11편](../11-llm-api-client-contract/2-summary.md) 4절).
5. **띄운 뒤 실제 값을 확인한다.** 기본값은 판마다 바뀌고 문서끼리도 다르다(2절).

```shell
# 띄운 뒤 확인(진단용) — 포트와 모델 이름은 예시
curl -s localhost:8080/props | jq '{total_slots, is_sleeping}'          # llama-server: 슬롯 수 · 잠들었나
curl -s localhost:8080/apply-template -d '{"messages":[{"role":"user","content":"hi"}]}'   # 모델이 받는 문자열
ollama ps                                                               # Ollama: PROCESSOR · CONTEXT · UNTIL
curl -s localhost:11434/api/generate -d '{"model":"llama3.2","keep_alive":-1}'   # Ollama: 미리 올리고 계속 둠
```

- 위 명령의 꼴은 문서의 것이다(server README · Ollama FAQ). `llama-server`의 둘은 실험에서 같은 경로를 불렀고, Ollama의 둘은 돌리지 않았다.

### 3. 클라이언트 쪽에서 지킬 것

- **보내기 전에 센다.** 프롬프트 토큰 수 + 출력 상한이 서버의 문맥 안인지 클라이언트가 먼저 검사한다. 서버가 거절하면 다행이고, 조용히 자르는 서버에서는 이 검사가 유일한 방어다.
- **받은 뒤 대조한다.** 응답의 프롬프트 토큰 수(`usage.prompt_tokens` · Ollama의 `prompt_eval_count`)가 내가 센 값보다 눈에 띄게 작으면 서버가 프롬프트를 줄인 것이다(3절의 동작에서 나오는 해석).
- **대화 기록은 클라이언트가 줄인다.** 무엇을 버리고 무엇을 요약할지는 내용을 아는 쪽이 정해야 한다. 서버의 자르기는 오래된 것부터 버린다.
- **예열 요청을 따로 둔다.** 헬스 체크는 모델을 깨우지 않는다(실험 C). 배포 직후나 한가한 시간 뒤에는 실제 생성 요청이나 미리 올리기 요청을 한 번 보낸다.
- **호환 범위를 시험으로 고정한다.** 쓰는 칸(도구 호출 · JSON 모드 · 스트림의 사용량)이 그 런타임에서 실제로 받아지는지, 판을 올릴 때마다 돌릴 시험 하나를 둔다.

## 장애 시나리오와 대처

### 1. 긴 대화에서 system 다음의 지시를 잊는다

- 현상: 대화가 길어지면 모델이 처음에 정한 규칙(출력 형식 · 기억할 사실)을 따르지 않는다. 짧은 대화에서는 재현되지 않는다.
- 보이는 형태: HTTP 200, 중단 사유도 정상이다. 응답의 프롬프트 토큰 수가 보낸 것보다 작다.
- 원인: 서버의 문맥 길이가 기본값(Ollama FAQ 기준 4096)이고, 넘친 프롬프트에서 오래된 메시지가 버려졌다. 버렸다는 기록은 디버그 로그에만 남는다(3절).
- 대처: 서버의 문맥을 쓰려는 길이로 늘린다(`OLLAMA_CONTEXT_LENGTH` · `num_ctx`). 클라이언트에서 토큰을 세어 기록을 스스로 줄인다. 조용한 자르기를 끄려면 요청에 `truncate: false`를 준다 — 이때 넘친 요청이 어떤 오류로 돌아오는지는 이 편에서 돌려 보지 않았다.

### 2. 병렬 수를 올린 뒤 긴 요청만 실패하거나 메모리가 모자란다

- 현상: 처리량을 올리려고 병렬 수를 4로 바꿨다. 그 뒤로 긴 문서를 넣는 요청만 실패하거나, 모델이 느려졌다.
- 보이는 형태: `llama-server`에서는 400 `exceed_context_size_error`이고 오류의 문맥 크기가 설정한 값의 4분의 1이다(실험 B). Ollama에서는 메모리 사용이 늘고 `ollama ps`의 `PROCESSOR`에 CPU 몫이 생긴다.
- 원인: 병렬 수는 문맥과 곱으로 묶여 있다. `llama-server`는 문맥을 슬롯 수로 나누고, Ollama는 문맥에 병렬 수를 곱해 잡는다(4절).
- 대처: `문맥 × 동시 요청 수`를 한 값으로 보고 정한다. `llama-server`는 `-c`를 곱한 값으로 주거나 통합 KV를 쓴다. Ollama는 곱한 크기의 KV가 VRAM에 드는지 다시 센다.

### 3. 한가한 시간 뒤의 첫 요청이 타임아웃 난다

- 현상: 아침 첫 요청, 또는 몇 분 쉰 뒤의 요청만 실패한다. 바로 다시 보내면 된다.
- 보이는 형태: 클라이언트의 첫 토큰 타임아웃. 서버의 헬스 체크는 계속 정상이었다.
- 원인: 유지 시간이 지나 모델이 내려갔고, 첫 요청이 적재를 기다렸다(Ollama 기본 5분). 헬스 체크는 모델을 올리지 않으므로 "정상"과 "바로 답할 수 있음"이 다르다(실험 C).
- 대처: 유지 시간을 늘리거나 음수로 계속 올려 둔다. 주기적으로 미리 올리기 요청을 보낸다. 첫 토큰 타임아웃을 적재 시간까지 넣어 잡고, 재시도는 같은 요청을 겹쳐 보내지 않게 한다([reliability/06](../../reliability/06-retry-backoff-jitter/2-summary.md)).

### 4. 모델을 바꿨더니 답이 늘어지고 멈추지 않는다

- 현상: 새 GGUF 파일로 바꾼 뒤 답이 질문과 어긋나거나, 역할 표시 같은 글자가 답에 섞이거나, 출력 상한까지 계속 쓴다.
- 보이는 형태: HTTP 200. `finish_reason`이 `stop`이 아니라 `length`인 비율이 는다(실험 D).
- 원인: 채팅 템플릿이 모델과 맞지 않는다. 파일에 템플릿이 없거나, 앞 모델에 맞춘 `--chat-template` 설정이 남아 있거나, 템플릿 옵션이 뜻한 대로 읽히지 않았다(7절).
- 대처: `/apply-template`으로 모델이 실제로 받는 문자열을, `GET /props`의 `chat_template`으로 서버가 쓰는 템플릿을 본다. 모델 카드의 형식과 견준다. 모델을 바꿀 때 템플릿을 덮어쓰는 설정을 함께 지운다. 회귀 평가에 "스스로 멈춘 비율"을 넣는다([19편](../19-llm-evaluation/2-summary.md)).

### 5. OpenAI SDK로 붙였더니 설정한 문맥이 먹지 않는다

- 현상: 자체 API로 시험할 때는 긴 문서가 잘 됐는데, OpenAI SDK로 바꾼 뒤 같은 문서에서 앞부분을 놓친다.
- 보이는 형태: 오류 없음. 응답의 프롬프트 토큰 수가 서버 기본 문맥 근처에서 멈춘다.
- 원인: 시험할 때는 요청의 `options.num_ctx`로 문맥을 늘렸다. OpenAI 호환 경로에는 그 칸이 없어 서버의 기본값이 쓰였다(8절).
- 대처: 문맥을 요청이 아니라 서버나 모델에 둔다 — `OLLAMA_CONTEXT_LENGTH`, 또는 `PARAMETER num_ctx`를 적은 Modelfile로 만든 모델. 경로를 바꿀 때는 3절의 "받은 뒤 대조"로 확인한다.

### 6. 동시 요청이 몰릴 때 503이 난다

- 현상: 배치 작업이 요청을 한꺼번에 보내자 일부가 실패한다.
- 보이는 형태: HTTP 503. Ollama 문서의 말로 "overloaded" 오류다.
- 원인: 병렬 수(기본 1)만큼만 동시에 처리하고 나머지는 대기열에 선다. 대기열이 한도(기본 512)를 넘으면 거절한다(4절).
- 대처: 보내는 쪽의 동시 수를 줄인다. 503은 잠깐 뒤 다시 보낼 수 있는 실패로 다룬다([11편](../11-llm-api-client-contract/2-summary.md) 5절). 병렬 수를 올릴 때는 장애 2의 곱을 다시 센다.

## 핵심 문장

- 문맥 길이는 셋이다 — 모델이 학습된 길이, 서버가 잡은 길이, 요청의 프롬프트 + 출력. 실제 한도는 서버가 잡은 길이이고, 기본값은 런타임과 판에 따라 다르므로 띄운 뒤 확인한다.
- 프롬프트가 넘칠 때 어떤 서버는 400으로 거절하고 어떤 서버는 오래된 메시지를 버리고 200을 준다. 조용히 줄었는지는 응답의 프롬프트 토큰 수를 내가 센 값과 대조해야 보인다.
- 병렬 수와 문맥은 곱으로 묶여 있다. `llama-server`는 문맥을 슬롯 수로 나누고 Ollama는 문맥에 병렬 수를 곱해 잡는다.
- 모델은 유지 시간이 지나면 내려가고 다음 요청이 적재를 기다린다. 헬스 체크의 200은 모델이 올라와 있다는 뜻이 아니다.
- `messages`는 채팅 템플릿을 거쳐 문자열 하나가 된다. 템플릿이 모델과 맞지 않아도 오류는 없고 답의 질과 중단 사유로만 드러난다.
- OpenAI 호환 API는 꼴이 같을 뿐 받는 칸은 부분집합이고, 문맥 길이 같은 런타임의 손잡이는 그 꼴 밖에 있다.

## 관련 주제·근거

- 선행
  - [27-quantization-and-model-formats](../27-quantization-and-model-formats/2-summary.md) — 등급 고르기 · GGUF 메타데이터(`context_length` · `tokenizer.chat_template`)
  - [08-kv-cache-and-inference-memory](../08-kv-cache-and-inference-memory/2-summary.md) — KV 캐시 크기 식 · 동시 요청 수의 상한
  - [09-inference-serving-and-batching](../09-inference-serving-and-batching/2-summary.md) — 연속 배칭 · 페이지드 KV · 선점
  - [reliability/42-cold-start-and-scale-from-zero](../../reliability/42-cold-start-and-scale-from-zero/2-summary.md) — 콜드 스타트의 구간 · readiness · 예열
  - [architecture/21-simd-and-gpu](../../architecture/21-simd-and-gpu/2-summary.md) — GPU의 계산 모델
- 후속·연결
  - [10-inference-latency-metrics](../10-inference-latency-metrics/2-summary.md) — 첫 토큰까지의 시간을 재는 법
  - [11-llm-api-client-contract](../11-llm-api-client-contract/2-summary.md) — 중단 사유 · 타임아웃 층위 · 재시도
  - [04-tokenization-and-token-cost](../04-tokenization-and-token-cost/2-summary.md) — 토큰 수 세기 · 대화 기록 누적
  - [25-ai-symptom-index](../25-ai-symptom-index/2-summary.md) — "응답이 잘림" · "첫 토큰이 늦음"
  - [os/14-mmap-and-page-cache](../../os/14-mmap-and-page-cache/2-summary.md) · [os/13-oom-and-memory-limits](../../os/13-oom-and-memory-limits/2-summary.md) — 파일 매핑 · 메모리 한도
  - [reliability/12-backpressure-and-load-shedding](../../reliability/12-backpressure-and-load-shedding/2-summary.md) — 대기열 한도와 거절
- 문서·소스(2026-12-23 열람)
  - llama.cpp `tools/server/README.md`(master `b580dc11`) — 옵션 표(`-c` · `--fit` · `--fit-target` · `--fit-ctx` · `-ngl` · `-np` · `-cb` · `-kvu` · `--kv-unified-preempt` · `--context-shift` · `--load-mode` · `--chat-template` · `--api-key` · `--sleep-idle-seconds`), `GET /health` · `GET /props` · `POST /apply-template`, `context_length`의 설명, Responses의 `incomplete_details.reason`, "Sleeping on Idle" <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md>
  - Ollama 문서(`main` `4594b8af`) — FAQ(문맥 4096 · `keep_alive` 5분 · 미리 올리기 · 동시 요청 · 대기열 512와 503 · 여러 GPU · `OLLAMA_KV_CACHE_TYPE` · `ollama ps`) <https://docs.ollama.com/faq> · "Context length"(VRAM별 기본 · `CONTEXT` 칸) <https://docs.ollama.com/context-length> · "OpenAI compatibility"(지원 칸 · 문맥 크기 정하기) <https://docs.ollama.com/api/openai-compatibility> · "Errors"(503) · Modelfile(`num_ctx` · `TEMPLATE`) <https://docs.ollama.com/modelfile> · API 문서 `docs/api.md`(`keep_alive` · `load_duration` · `done_reason`)
  - Ollama 소스(같은 커밋) — `server/prompt.go`(`chatPrompt`의 주석과 자르기 고리) · `server/routes.go`(`truncate` · `shift`의 기본) · `api/types.go`(두 칸의 주석) · `envconfig/config.go`(`OLLAMA_KEEP_ALIVE` 5분 · `OLLAMA_MAX_QUEUE` 512) <https://github.com/ollama/ollama>
  - vLLM 문서 · 소스(`main` `e39b6b51`) — "OpenAI-Compatible Server"(`extra_body` · `truncate_prompt_tokens` · `--api-key`의 한계) · "Online Serving"의 "Chat Template" · "Optimization and Tuning"("GPU Memory Utilization" · "Preemption") · "Conserving Memory"(`max_model_len` · `max_num_seqs`) · `vllm/config/model.py`(`max_model_len`) · `vllm/renderers/params.py`(문맥 초과 오류 문구) · `vllm/entrypoints/serve/exception_handling/error_response.py`(검증 오류 → 400) <https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/>
  - Hugging Face Transformers 문서 "Chat templates" — 채팅 모델과 토큰 열 · `add_generation_prompt` <https://huggingface.co/docs/transformers/chat_templating>
- 실험 목록(llama.cpp b13638 `cbe12fcef` CPU 빌드 · SmolLM2 135M Instruct `Q4_K_M`(공개 저장소 `bartowski/SmolLM2-135M-Instruct-GGUF` 커밋 `09816acd`) · Python 3.12.7 표준 라이브러리 · Linux x86_64, 2026-12-23 — `serve_lab.py`)
  - A · A′. 문맥 256토큰에서 긴 프롬프트의 거절(400), 생성 도중 문맥이 찬 요청의 중단 사유, `--context-shift`의 동작
  - A″. Ollama `chatPrompt`의 자르기 고리를 옮긴 모형으로 14개 메시지 대화에서 버려지는 메시지 세기(Ollama를 돌린 것이 아님)
  - B. `-c 1024`에서 `-np 1` · `-np 4` · `-np 4 -kvu` · 지정 없음의 슬롯 문맥과 361토큰 요청의 결과
  - C. `--sleep-idle-seconds 2`에서 `/health`의 변화, 깨어 있을 때와 잠든 뒤 첫 요청의 시간(세 번 돌린 범위)
  - D. 같은 `messages`를 네 가지 템플릿 설정으로 푼 프롬프트와 응답
  - 돌리지 않은 것: Ollama · vLLM의 실행, GPU에 나눠 싣기(6절). 문서와 소스를 인용했다
