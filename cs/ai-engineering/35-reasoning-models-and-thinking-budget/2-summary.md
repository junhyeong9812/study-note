# ai-engineering/35-reasoning-models-and-thinking-budget — 추론 모델과 생각 예산: 생각 토큰이 바꾸는 출력 상한 · 지연 · 비용, 생각 블록의 스트리밍과 이어 쓰기 — 정리 (힌트)

## 해결하는 문제

이 글은 [07편](../07-decoding-and-nondeterminism/2-summary.md) 뒤에 읽는다. 07편은 모델이 토큰을 하나씩 뽑아 답을 쓴다는 것을 다뤘다. 그런데 지금의 모델은 답의 첫 글자를 쓰기 전에 "생각"을 먼저 쓴다. 생각도 같은 고리에서 나오는 출력 토큰이다. 이 한 가지 때문에 뒤의 편들이 세운 셈이 달라진다. [10편](../10-inference-latency-metrics/2-summary.md)의 "첫 토큰까지의 시간"은 첫 답 글자까지의 시간과 갈라지고, [11편](../11-llm-api-client-contract/2-summary.md)의 중단 사유 · 타임아웃 · 이어 쓰기에는 "생각하다가 끝난 응답"이라는 경우가 더해진다. 여기서는 생각 토큰이 출력 상한 · 문맥 창 · 요금 · 시간에 어떻게 세지는지, 얼마나 생각할지를 정하는 손잡이가 무엇인지, 생각 블록을 스트림으로 받고 다음 요청에 돌려보내는 규칙이 무엇인지를 다룬다. 캐시와의 관계는 [12편](../12-prompt-and-semantic-caching/2-summary.md), 도구 고리는 [20편](../20-agent-loop-and-tool-safety/2-summary.md), 토큰 종류별 집계는 [23편](../23-llm-observability-and-cost/2-summary.md)으로 넘어간다.

요약 서비스의 모델을 새 것으로 바꿨다. 코드는 그대로인데 세 가지가 한꺼번에 일어났다. 어떤 응답은 글이 비어 있고, 화면의 첫 글자가 한참 뒤에 나오고, 청구된 출력 토큰이 화면에 보인 글보다 훨씬 많다.

```text
  같은 질문, 같은 모델 (실험 A · B)
  출력 상한 256     → 중단 사유 length · 답은 빈 문자열 · 출력 256토큰은 그대로 세짐
  출력 상한 2,048   → 생각 573토큰 + 답 182토큰 → 출력 760토큰   (보이는 답의 4.2배)
  스트림            → 첫 조각 0.2초 · 첫 답 글자 17.5초 · 끝 23.9초
```

- *추론 모델(reasoning model)*: 답을 내기 전에 생각 토큰을 먼저 쓰는 모델. OpenAI 문서의 말로 "internal reasoning tokens before producing a response".
- *생각 토큰(thinking · reasoning token)*: 답 앞에 나오는 출력 토큰. 문제를 다시 적고, 방법을 견주고, 결과를 확인하는 데 쓰인다.
  - 흔한 오해: "생각은 모델 안에서 따로 도는 계산이다" — 답과 같은 디코딩 고리에서 나오는 토큰이고, 표시 토큰으로 구획될 뿐이다(1절 · 실험 C).
- *생각 예산(thinking budget)*: 생각에 쓸 토큰 수의 목표나 상한. 토큰 수로 주는 제공자도 있고 단계 이름(`low` · `high`)으로 주는 제공자도 있다(3절).

쉬운 예: 시험을 본다.
- 답안지에 바로 답을 쓰는 학생과 연습장에 먼저 풀어 보는 학생이 있다. 어려운 문제는 뒤의 학생이 더 맞힌다.
- 그런데 연습장과 답안지가 **한 묶음의 종이**이고 **한 시계**를 쓴다. 연습장을 많이 쓰면 답안지를 쓸 종이와 시간이 모자란다.
- 감독관은 연습장을 걷어 가지 않는다. 답안지만 보고는 학생이 종이를 몇 장 썼는지 알 수 없다.

똑같은 구조다.\
연습장 = 생각 토큰, 답안지 = 답, 종이 묶음 = 출력 상한과 문맥 창, 시계 = 타임아웃, 종이 값 = 출력 토큰 요금이다.

실무 예:
- 답 길이에 맞춰 둔 출력 상한이 생각에 다 쓰여 답이 비어 온다.
- "첫 토큰 4초" 타임아웃이 멀쩡히 생각 중인 요청을 끊고, 재시도가 같은 생각을 다시 과금한다.
- 대화 기록에서 글(text)만 골라 다시 보내던 코드가 도구 고리에서 400을 받는다.

## 동작·원리

### 1. 생각은 답 앞에 쓰는 출력 토큰이다

```text
 프롬프트 ─► [디코딩 고리(07편)] ─► <think> 생각 토큰 … </think> 답 토큰 … <끝>
                                    └────────── 모두 출력 토큰 ──────────┘
 서버의 파서가 가른다:      reasoning_content(생각)   |   content(답)
 호스팅 API는 더 감싼다:    생각 블록 = 요약 또는 빈 글 + 서명(암호화한 생각 전체)   |   글 블록
```

- 시작은 프롬프트 기법이었다. Wei 외(2022)는 중간 추론 단계의 예시 몇 개를 프롬프트에 넣는 "chain of thought prompting"으로 산수 · 상식 · 기호 추론 과제의 성적이 오른다고 보고했다(초록).
- 추론 모델은 그 중간 단계를 모델이 스스로 쓰게 학습한 것이다. DeepSeek-R1 논문은 사람이 쓴 풀이 없이 강화 학습만으로 자기 점검 · 검증 같은 추론 패턴이 생겼다고 적는다(초록).
- 생각은 사실을 더하지 않는다. Anthropic 문서는 생각을 "연습장"에 견주고, 모델은 여전히 프롬프트 · 도구 결과 · 학습한 것으로만 일한다고 적는다("Thinking"). 단계가 있는 문제(수학 · 코드 · 분석 · 에이전트 작업)에서 이득이 크고, 찾아보면 되는 질문이나 짧은 분류는 얻는 것이 적다(같은 문서 FAQ).
- 열린 가중치 모델은 생각을 글자 그대로 낸다. 서버의 파서가 표시 토큰을 보고 생각과 답을 다른 칸에 나눠 담는다. vLLM은 `--reasoning-parser`로, llama.cpp 서버는 `--reasoning-format`으로 정한다.
- 호스팅 API는 생각의 원문을 주지 않는다. Anthropic의 생각 블록은 요약이거나 빈 글이고("never the raw thinking"), OpenAI는 "The API doesn't expose raw reasoning tokens"라고 적는다. 그래도 토큰은 만들어졌고 세진다(2절).

### 실험: 서버가 나누기 전의 글과 나눈 뒤의 칸

같은 질문("120달러 재킷을 25% 할인하고 15달러 쿠폰을 쓰면 세전 가격은?")을 두 번 보냈다. 한 번은 서버가 생각을 나누지 않게(`reasoning_format: "none"`) 했다.

(실험, llama.cpp b13876(`6ea86e841`) CPU 빌드 `-ngl 0 --threads 8` · Qwen3 0.6B `Q4_K_M` · Python 3.12.3 · Linux x86_64, 2026-12-31 — `temperature 0`)

```text
reasoning_format none — message 의 칸: ['content', 'role']
  content 의 앞 40자: "<think>\nOkay, let's see. I need to figur"
  </think> 둘레: 're tax is \\boxed{75} dollars.\n</think>\n\nTo determine the price of the '
  content 토큰: 759 / completion_tokens: 760
기본 — message 의 칸: ['content', 'reasoning_content', 'role']
  reasoning_content 토큰: 573 / content 토큰: 182 / completion_tokens: 760
  content 의 앞 40자: 'To determine the price of the jacket bef'
enable_thinking false 의 프롬프트 끝: 'd|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'
```

- 모델이 낸 것은 `<think>`로 시작하는 글 한 줄기다. 나눠 담는 것은 서버다. 파서가 꺼져 있거나 모델과 맞지 않으면 생각이 답에 섞여 나온다(장애 6).
- `573 + 182 = 755`이고 출력은 760토큰이다. 남는 5토큰은 어느 칸에도 보이지 않는 표시 토큰과 줄바꿈, 그리고 끝 토큰이다. 보이는 두 칸을 더해도 청구되는 수와 같지 않다.
- 이 모델에서 "생각 끄기"는 템플릿이 **빈 생각 구획을 미리 써 넣는** 것이다([28편](../28-local-model-serving-operations/2-summary.md) 7절의 채팅 템플릿). 끄는 스위치가 모델이 아니라 프롬프트에 있다.

### 2. 한 주머니에서 나간다 — 출력 상한 · 문맥 창 · 요금

| 생각이 나온 곳 | 출력 상한에 세지나 | 문맥 창을 쓰나 | 요금 |
|---|---|---|---|
| 지금 요청 | 예 | 예 | 출력 |
| 같은 차례의 앞 요청(도구 고리) | 아니오 | 예 | 입력 |
| 앞 차례 — 생각을 간직하는 모델 | 아니오 | 예 | 입력 |
| 앞 차례 — 생각을 걷어 내는 모델 | 아니오 | 아니오 | 없음 |

- 표는 Anthropic "Thinking context and caching"의 것이다. 다른 제공자도 첫 줄은 같다.
  - OpenAI: 생각 토큰은 보이지 않아도 문맥 창을 차지하고 출력 토큰으로 과금된다. `max_output_tokens`는 생각 토큰 · 보이는 출력 · 보이지 않는 형식 토큰을 합쳐 막는다("Reasoning models").
  - Gemini: `max_output_tokens`는 생각 토큰을 포함한 상한이고, 요금은 요약이 아니라 만든 생각 전체로 매긴다("Gemini thinking").
- **상한에 걸리면 답 없이 끝날 수 있다.** OpenAI 문서는 보이는 출력이 하나도 나오기 전에 `status: incomplete`(사유 `max_output_tokens`)가 될 수 있고, 그때도 입력과 생각 토큰의 비용은 든다고 적는다. 처음 시험할 때는 생각과 출력에 25,000토큰 이상을 남겨 두라고 권한다. Gemini 문서도 생각 도중 상한에 닿으면 잘렸거나 빈 출력을 돌려주고 생각 토큰은 과금한다고 적는다.
- **숨겨도 값은 같다.** Anthropic의 `display`(요약을 보일지)는 만드는 토큰 · 청구 · 서명을 바꾸지 않는다. 요약을 쓰는 데는 요금이 없다("Thinking pricing").
- 생각의 몫은 사용량의 따로 된 칸에 있다.

| 제공자 · 규약 | 생각 토큰 수의 칸 | 출력 합계에 이미 들어 있나 |
|---|---|---|
| Anthropic Messages | `usage.output_tokens_details.thinking_tokens` | 예(`output_tokens` 안) |
| OpenAI Responses | `usage.output_tokens_details.reasoning_tokens` | 예(`output_tokens` 안) |
| Gemini Interactions | `total_thought_tokens` | 아니오 — 문서의 응답 예에서 전체 530 = 입력 62 + 출력 171 + 생각 297이다. 요금은 출력과 생각의 합으로 매긴다 |
| OpenTelemetry GenAI(Development) | 지표 `gen_ai.client.inference.usage.reasoning.output_tokens` | 예("a subset of" 출력 토큰) |
| llama.cpp 서버(실험) | 없음 — `completion_tokens` 하나 | 나누려면 `reasoning_content`를 직접 센다 |

- Anthropic 문서의 셈 예: 프롬프트 2,000토큰 · 생각 3,000토큰 · 답 500토큰, 입력 100만 토큰당 4달러 · 출력 20달러라면 프롬프트 0.008달러 · 생각 0.06달러 · 답 0.01달러다. 생각이 청구서에서 가장 크다. 다음 차례에는 그 3,000토큰이 입력으로 다시 온다("Thinking pricing"의 Worked example).
- 스트림에서는 Anthropic의 `output_tokens_details`가 마지막 `message_delta` 이벤트에만 온다. 도중에 끊긴 스트림에서는 이 칸을 받지 못한다.

### 실험: 출력 상한만 바꾼 같은 질문

(실험, 1절 실험과 같은 환경, 2026-12-31 — `temperature 0`. 토큰 수는 같은 설정으로 세 번 돌려 같음)

```text
max_tokens  finish_reason  completion_tokens  reasoning_tokens  content_tokens  content
        64  length                        64                62               0  (빈 문자열)
       256  length                       256               254               0  (빈 문자열)
       600  length                       600               573              23  있음
      1024  stop                         760               573             182  있음
      2048  stop                         760               573             182  있음
usage 의 칸: ['completion_tokens', 'prompt_tokens', 'prompt_tokens_details', 'total_tokens']
```

- 상한 64와 256에서는 HTTP 200에 답이 빈 문자열이다. 출력 토큰은 상한까지 다 세졌다.
- 상한 600은 더 알아채기 어렵다. 생각이 끝나고 답이 23토큰 나온 뒤 잘렸다. 글이 있으니 "빈 응답 검사"를 지나간다. 가를 수 있는 것은 중단 사유뿐이다([11편](../11-llm-api-client-contract/2-summary.md) 3절).
- 이 모델이 이 질문에 쓰는 생각은 573토큰이고 답은 182토큰이다. 답 길이만 보고 잡은 상한(예: 256)은 생각의 절반도 담지 못한다.

### 3. 얼마나 생각할지 — 예산 · 노력 수준 · 끄기

```text
 고정 예산      budget_tokens = 10000           토큰 수를 준다. 쉬운 질문에도 생각으로 시작한다
 노력 수준      effort = low | medium | high …   단계 이름을 준다. 모델이 그 안에서 양을 정한다
 적응형         thinking = adaptive             생각할지 말지도 모델이 요청마다 정한다
 끄기           disabled · none · 템플릿 옵션     받지 않는 모델이 있다
 ────────────────────────────────────────────────────────────────────────────
 호스팅 API에서 딱딱한 한도는 출력 상한(max_tokens) 하나다
 직접 띄운 서버는 생각만 따로 끊을 수도 있다
```

- **고정 예산.** Anthropic의 옛 방식(`thinking.type: "enabled"` + `budget_tokens`)은 최소 1,024토큰이고 `max_tokens`보다 작아야 한다. 예산은 "a target and not a cap"이다. 강제되지 않으므로 예산에 한참 못 미쳐 멈출 수도, 예산을 넘을 수도 있고, 딱딱한 한도는 `max_tokens`뿐이다. 이 방식은 폐기 예정이고 Claude 4.7 이후 모델은 400으로 거절한다("Extended thinking" · 그 참조 문서).
- **서버가 끊는 예산.** 직접 띄운 서버는 토큰을 세다가 생각을 강제로 닫을 수 있다. vLLM의 `thinking_token_budget`은 수가 차면 생각을 닫는 문자열을 모델에게 쓰게 하고, llama.cpp 서버에는 `--reasoning-budget N`과 닫기 직전에 끼워 넣는 `--reasoning-budget-message`가 있다.
- **노력 수준.** 지금의 호스팅 API는 토큰 수 대신 단계를 받는다.
  - Anthropic `output_config.effort`: `low` · `medium` · `high` · `xhigh` · `max`. "a behavioral signal, not a strict token budget"이고 생각만이 아니라 글과 도구 호출까지 응답 전체의 토큰에 걸린다("Effort").
  - OpenAI `reasoning.effort`: 모델과 API에 따라 `none`부터 `max`까지의 부분집합. 기본값도 모델마다 다르다.
  - Gemini `thinking_level`: 모델마다 지원하는 단계와 기본값의 표가 따로 있다.
- **적응형.** Anthropic의 `thinking: {"type": "adaptive"}`에서는 모델이 요청마다 생각할지를 정한다. 문서의 한 시험에서 수도를 묻는 질문은 생각 0–6토큰, 두 안을 견주는 가격 문제는 90–163토큰이었다. 어느 노력 수준도 생각 블록을 보장하지 않는다. 그래서 코드는 생각 블록이 있는 응답과 없는 응답을 둘 다 받아야 한다("Adaptive thinking").
- **끄기는 모델마다 다르다.** Anthropic의 모델별 표에서 Opus 5.6 · Sonnet 5.6 · Fable 5.2 등은 `"disabled"`에 400을 돌려주고, Opus 4.5 · Haiku 4.5는 `"adaptive"`에 400을 돌려준다. OpenAI도 `none`을 400으로 거절하는 모델을 문서에 적는다. vLLM 문서는 Qwen3은 생각이 기본으로 켜져 있고 Granite 3.2는 기본으로 꺼져 있다고 적는다. Ollama는 `think: false`를 받았는데 끌 수 없는 모델이면 가장 낮은 단계를 쓴다.
- **함께 보는 칸.** 생각하는 모델에서는 다른 요청 칸의 규칙도 확인한다(Anthropic "Thinking configuration" · "Thinking with tool use" · "Thinking context and caching" 기준).
  - 샘플링 파라미터: API 판 `2026-10-21`에서는 생각을 켰는지와 상관없이 어느 모델도 `temperature` · `top_p` · `top_k`를 받지 않는다(400. [07편](../07-decoding-and-nondeterminism/2-summary.md) 3절 · 장애 4). 앞 판 `2023-06-01`에서는 Opus 4.6 등 네 모델이 생각을 켰을 때만 범위가 좁아진다(`temperature`는 1만).
  - 강제 도구 호출(`tool_choice`가 `any` · 특정 도구): 적응형에서는 응답이 호출로 시작하고 생각 블록이 없다. 강제 호출을 아예 거절하는 모델도 있고, 옛 고정 예산 방식에서는 400이다.
  - `stop_sequences`: 생각 밖에서만 맞춘다. 생각 안에 그 글자가 나와도 응답이 끝나지 않는다.
  - 프롬프트 캐시: 생각의 종류나 예산을 요청 사이에 바꾸면 캐시된 메시지가 빗나가고, 최상위 노력 수준을 바꾸면 빗나갈 수 있다. 문서는 셋 가운데 어느 것을 바꿔도 캐시 전체가 무효가 된다고 보고 계획하라고 적는다([12편](../12-prompt-and-semantic-caching/2-summary.md) 2절의 접두 일치).

### 실험: 손잡이 다섯과 시간

(실험, 1절 실험과 같은 환경, 2026-12-31 — 스트림 · `max_tokens 2048` · `temperature 0`. 토큰 수는 세 번 돌려 같고 시간은 세 번의 범위)

```text
설정                    completion  생각  답   첫 조각(s)  첫 답 조각(s)  끝(s)  조각 사이 최대(s)  finish
생각 켬(기본)                       760   573  182   0.20–0.22   17.46–17.64  23.69–24.09   0.20–0.22  stop
예산 128                         754   127  622   0.17–0.24     3.58–3.65  23.52–23.79   0.17–0.24  stop
    생각의 끝 60자: 'To calculate the discount amount, I can multiply 25% of 120.'
예산 128 + 알림 문구                 295   132  158   0.17–0.22     3.70–3.83    8.22–8.43   0.17–0.22  stop
    생각의 끝 60자: 'scount amount, I can multiply 25% of 120. I must answer now.'
예산 0                           983     0  979   0.20–0.27     0.20–0.27  32.09–32.39   0.20–0.27  stop
enable_thinking false          209     0  208   0.14–0.16     0.14–0.16    5.75–5.84   0.14–0.16  stop
```

- 예산은 **생각 칸**만 줄였다. 예산 128에서 생각은 573 → 127토큰이 됐지만 하던 풀이가 답으로 옮겨 가 출력 합계는 760 → 754로 거의 같다. 예산 0은 합계가 오히려 983으로 늘었다.
- 닫기 전에 "이제 답해야 한다"는 문구를 끼워 넣자 합계가 295로 줄었다. 생각을 끊는 것과 모델이 끊긴 줄 아는 것은 다른 일이다.
- 가장 적게 쓴 것은 템플릿으로 끈 경우(209)다. 서버가 도중에 끊는 것과 처음부터 생각 없이 답하게 하는 것이 다르게 움직였다.
- 작은 모델(0.6B) 하나와 질문 하나의 관찰이다. 다른 모델에서 같은 수가 나온다는 뜻이 아니다. "예산을 줄이면 출력이 그만큼 준다"를 가정하지 말고 합계를 재라는 근거로만 쓴다.

### 4. 시간 — 첫 조각과 첫 답 글자가 갈린다

```text
 시간(초)  0     0.2                                 17.5            23.9
           |─────|░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░|███████████████|
           보냄  첫 조각(생각)                         첫 답 글자       끝
           |TTFT |                                                         ← 10편의 정의로는 0.2초
           |←──────────── 첫 답 글자까지 ─────────────→|                    ← 사용자가 느끼는 것은 17.5초
 생각을 숨기는 API:  ░ 구간에 글이 오지 않는다. 글 없는 이벤트만 오거나, 그것마저 중간 계층이 버린다
```

- [10편](../10-inference-latency-metrics/2-summary.md)의 TTFT는 "첫 출력 토큰까지"다. 생각 토큰도 출력 토큰이므로 서버 지표의 TTFT는 짧게 나오고, 화면의 첫 글자는 생각이 끝난 뒤에 나온다. 두 시각을 따로 남긴다(적용 2).
- 생각의 길이만큼 **전체 시간**이 는다. 실험 B에서 생각을 켜면 답 182토큰까지 다 받는 데 약 23.9초, 끄면 답 208토큰을 받는 데 약 5.8초다.
- 생각을 숨긴 스트림은 조용하다. Anthropic 문서는 생각하는 동안 API가 글이 없는 이벤트(빈 `thinking_delta` 등)로 스트림을 열어 둔다고 적고, 글을 기다리다 타임아웃 나는 클라이언트 · 프록시는 **모든 이벤트에서 타이머를 되돌리거나** 타임아웃을 늘리라고 적는다. 같은 문서는 LiteLLM 게이트웨이의 OpenAI 형식 경로가 빈 이벤트를 버려 긴 생각에서 타임아웃이 날 수 있다고 이름을 들어 적는다("Thinking blocks").
- 요약도 실시간이 아닐 수 있다. 같은 문서에 따르면 Opus 5.6 · Sonnet 5.6에서는 블록마다 요약이 그 블록의 추론이 끝난 뒤에 온다. 글 없는 멈춤 뒤에 요약이 한꺼번에 온다.
- 긴 생각은 연결의 한도에 닿는다. Anthropic 문서는 생각이 약 32,000토큰을 넘는 요청은 타임아웃과 연결 한도에 걸릴 수 있으니 배치 처리를 쓰라고 적는다. Python · TypeScript 등의 SDK는 스트림 없이 `max_tokens`가 21,333을 넘는 요청을 보내기 전에 거절한다("Thinking configuration"의 Long requests).
- 첫 글자를 당기는 길도 있다. OpenAI 문서는 지연에 민감한 앱에서 깊은 추론 전에 짧은 머리말을 먼저 쓰게 하라고 권한다. Anthropic의 `display: "omitted"`는 생각 글을 보내지 않아 스트림에서 답이 더 일찍 시작한다(값은 같다 — FAQ).

### 5. 생각 블록 — 무엇이 보이고 무엇을 돌려보내나

```text
 event: content_block_start   {"type":"thinking","thinking":"","signature":""}
 event: content_block_delta   {"type":"thinking_delta","thinking":"Compare both orders, then add tax."}
 event: content_block_delta   {"type":"signature_delta","signature":"EqQBCgIYAhIM…"}
 event: content_block_stop
 event: content_block_start   {"type":"text","text":""}          ← 답은 두 번째 블록부터
```

- 위는 Anthropic "Thinking blocks"의 스트림 예를 줄인 것이다(돌리지 않음). 생각 블록은 빈 글로 열리고, `thinking_delta`가 이어지고, `signature_delta` 하나가 온 뒤 닫힌다.
- *서명(signature)*: 생각 전체를 암호화한 값. API가 이것으로 블록이 모델이 쓴 것임을 확인하고 다음 요청에서 추론을 되살린다. 뜯어 보거나 길이에 기대지 않는다.
- 응답의 첫 블록이 답이 아니다. `content[0].text`를 읽던 코드는 생각이 켜지는 순간 깨진다. 블록을 `type`으로 고른다.
- 보이는 글은 제공자마다 다르다.
  - Anthropic: 요약이거나 빈 글. 요약은 다른 모델이 쓴다. 새 모델의 기본은 빈 글(`"omitted"`)이다.
  - OpenAI: 요약은 `reasoning.summary`를 청해야 오고, 청해도 비어 올 수 있다. 상태를 남기지 않는 호출에서는 암호화된 `encrypted_content`가 온다.
  - Gemini: 생각 걸음마다 서명이 있고 요약은 없을 수 있다.
  - 열린 모델의 서버: 생각 원문이 `reasoning_content`(llama.cpp) · `reasoning`(vLLM) · `message.thinking`(Ollama) 칸에 온다. vLLM은 칸 이름을 `reasoning_content`에서 `reasoning`으로 바꿨고, 옛 이름을 읽는 클라이언트는 조용히 빈 값을 읽는다고 경고한다.
- **보이는 생각을 감사 기록으로 쓰지 않는다.** Chen 외(2025)는 추론 모델의 생각 글이 실제로 쓴 단서를 드러내는 비율이 대부분의 설정에서 1% 이상이지만 자주 20% 아래라고 보고한다(초록). 생각 글은 프롬프트를 고칠 때 보는 단서이지 "왜 그렇게 답했나"의 증명이 아니다.
- **돌려보내는 규칙**(Anthropic "Thinking blocks" · "Thinking with tool use").

| 하는 일 | 결과 |
|---|---|
| 도구 결과를 돌려줄 때 assistant 메시지를 그대로 보냄 | 모델이 추론을 이어 간다(필수) |
| 이어진 생각 블록 가운데 일부를 고치거나 빼거나 순서를 바꿈 | 400 |
| 생각 블록을 모두 뺌 | 오류는 없을 수 있지만 모델이 그 추론을 잃는다 |
| `thinking`만 남기고 `redacted_thinking`을 뺌 | 차례가 불완전해지고 400이 날 수 있다 |
| 요청이 생각 블록으로 끝남 · 생각 블록을 `user` 메시지에 넣음 | 400 |
| 다른 모델이 만든 블록을 보냄 | 그대로 보낸다. 읽지 못하는 것은 API가 값 없이 버린다 |

- 도구 고리는 요청이 몇 번이든 **assistant 차례 하나**다. 모델은 같은 응답을 이어 쓰는 것이므로 호출에 이른 추론이 있어야 한다. 그래서 도구 결과를 돌려줄 때가 가장 엄하다([20편](../20-agent-loop-and-tool-safety/2-summary.md)의 고리).
- OpenAI도 같은 꼴이다. 함수 호출과 함께 온 추론 항목을 도구 출력과 같이 돌려보내라고 적고, 기록을 직접 관리하면 출력 항목 전부를 본래 순서로 넣으라고 적는다. Gemini는 상태를 직접 관리할 때 생각 블록을 받은 그대로 다시 보내야 한다고 적는다.

### 6. 이어 쓰기 — 다음 요청에서 생각은 어디로 가나

- **앞 차례의 생각을 간직하는가의 기본값은 모델이 정한다.** Anthropic의 표에서 Opus 4.5 이후 대부분의 모델은 앞의 모든 차례의 생각을 간직하고, Haiku 4.5 등은 진행 중인 차례의 것만 간직한다. 간직된 블록은 글이 비어 보여도 **생각 전체의 길이로** 입력에 세진다. 문서의 예: 첫 요청이 입력 64 · 출력 505(그 가운데 숨은 생각 163)토큰이었고, 이어진 요청의 입력은 583토큰이었다.
- OpenAI는 이것을 `reasoning.context`로 고르게 한다. `current_turn`은 진행 중인 차례의 추론만, `all_turns`는 앞 차례의 것도 다음 표본에 넣는다. 기본값은 모델 계열마다 다르다.
- **기록을 고치면 생각이 버려질 수 있다.** OpenAI 문서는 모델 계열을 바꾸거나, 추론 항목 앞의 기록을 고치면(`prefix_mismatch` — GPT-6.2부터) API가 그 추론 항목을 뺀다고 적고, 응답의 `input_transformations`로 까닭을 볼 수 있다고 적는다. Anthropic도 시스템 프롬프트 · 도구 · 앞 메시지를 고치면 뒤의 생각 블록이 무효가 될 수 있다고 적는다.
- **생각하다 끊긴 응답.** 출력 상한에서 잘린 생각 블록은 이어 붙일 글이 없다. 요청이 생각 블록으로 끝나면 400이므로, 잘린 메시지를 빼고 상한을 올려 다시 보내거나 그 뒤에 `user` 메시지를 붙인다(Anthropic 문제 해결 문서). 다시 보내면 생각부터 다시 만든다.
- Anthropic의 Resumable Messages(베타)는 이런 차례를 잇는 길이다. 상한이나 서버 타임아웃에서 멈춘 차례가 재개 토큰을 돌려줄 수 있고(짧은 응답에는 없을 수 있다), 끝나지 않은 생각 블록은 `content`에서 빠진 채 토큰만이 그것을 잇는다. 이어 가는 요청마다 앞에서 나온 출력이 입력으로 세진다. 일반적인 끊긴 스트림의 다시 하기는 [11편](../11-llm-api-client-contract/2-summary.md) 6절이 단일 출처다.

### 실험: 앞 차례의 생각이 다음 프롬프트에 들어가나

assistant 메시지에 생각(169토큰)을 넣은 기록과 뺀 기록을 채팅 템플릿에 통과시켜 프롬프트의 토큰 수를 셌다. 생성은 하지 않았다.

(실험, 1절 실험과 같은 환경 · `POST /apply-template`과 `/tokenize`, 2026-12-31)

```text
생각 글의 토큰 수: 169
  다음 사용자 차례 · 생각을 빼고 보냄: 프롬프트 토큰, <think> 있음 = (68, False)
  다음 사용자 차례 · 생각을 넣어 보냄: 프롬프트 토큰, <think> 있음 = (68, False)
  도구 결과를 돌려줌 · 생각을 빼고 보냄: 프롬프트 토큰, <think> 있음 = (208, False)
  도구 결과를 돌려줌 · 생각을 넣어 보냄: 프롬프트 토큰, <think> 있음 = (381, True)
템플릿의 supports_preserve_reasoning: False
```

- 이 모델의 템플릿은 **끝난 차례의 생각을 버린다**. 넣어 보내도 프롬프트는 68토큰으로 같다. 위 표의 "걷어 내는 모델" 줄이다.
- **진행 중인 차례**(도구 결과를 돌려주는 요청)에서는 생각이 프롬프트에 들어간다. 208 → 381토큰, 늘어난 173토큰은 생각 169토큰과 그것을 감싼 표시 토큰이다. 이때 클라이언트가 생각을 빼고 보내면 오류 없이 모델이 호출에 이른 추론만 잃는다.
- 어느 차례의 생각을 남길지는 열린 모델에서는 채팅 템플릿이, 호스팅 API에서는 모델과 설정이 정한다. 클라이언트가 정하는 것이 아니므로 "받은 대로 돌려보낸다"가 기본이다.

## 쓰이는 자료구조·알고리즘

| 구조·알고리즘 | 쓰임 | 이어지는 노트 |
|---|---|---|
| 자기회귀 디코딩 고리 | 생각과 답이 한 토큰 열로 나온다 | [07편](../07-decoding-and-nondeterminism/2-summary.md) 1절 |
| 구획 표시를 따라가는 스트림 파서(상태 기계) | 조각마다 "생각 안인가 밖인가"를 들고 칸을 가른다 | 실험 C, [11편](../11-llm-api-client-contract/2-summary.md) 1절 |
| 한 예산을 나눠 쓰는 계수기 | 출력 상한 = 생각 + 답, 문맥 창 = 입력 + 생각 + 답 | 실험 A, [04편](../04-tokenization-and-token-cost/2-summary.md) |
| 접두 일치 캐시 | 생각 설정을 바꾸면 캐시가 빗나간다 | [12편](../12-prompt-and-semantic-caching/2-summary.md) 2절 |
| 층을 나눈 타임아웃(첫 이벤트 · 이벤트 사이 · 전체) | 글 없는 이벤트도 생존 신호로 센다 | [11편](../11-llm-api-client-contract/2-summary.md) 4절, [reliability/07](../../reliability/07-timeout-taxonomy-by-layer/2-summary.md) |
| 암호화된 불투명 값(서명) | 생각을 보이지 않고 다음 요청에 잇는다 | 5절 |

## 적용 — 풀어나가는 법

### 1. 증상에서 칸으로

| 증상 | 먼저 볼 것 | 원인 후보 | 절 |
|---|---|---|---|
| 답이 빈 문자열이거나 몇 낱말에서 끊긴다 | 중단 사유 · 사용량의 생각 토큰 수 | 출력 상한이 생각에 쓰였다 | 2 |
| 첫 글자가 늦다. 서버 TTFT는 정상이다 | 첫 이벤트와 첫 답 글자의 시각 | 생각 구간 | 4 |
| 생각 중인 요청이 타임아웃으로 끊긴다 | 어떤 이벤트에서 타이머를 되돌리나 · 중간 계층이 빈 이벤트를 넘기나 | 글만 생존 신호로 센다 | 4 |
| 출력 토큰이 보이는 글보다 훨씬 많다 | `thinking_tokens` · `reasoning_tokens` | 생각은 숨겨도 과금된다 | 2 |
| 도구 결과를 보낸 요청이 400 | 보낸 assistant 메시지의 블록 목록 | 생각 블록을 걸렀거나 고쳤다 | 5 |
| 캐시 적중이 갑자기 0 | 요청 사이에 바뀐 생각 · 노력 설정 | 설정이 캐시 키의 일부다 | 3 |
| 답에 `<think>`가 섞인다 · 생각 칸이 늘 비어 있다 | 서버의 파서 설정 · 읽는 칸의 이름 | 파서가 모델과 맞지 않는다 · 칸 이름이 바뀌었다 | 1 · 5 |

### 2. 응답을 가르고 값을 세는 코드 (Java 21)

```java
enum Verdict { OK, EMPTY_AFTER_THINKING, TRUNCATED_ANSWER }

record Reply(String stopReason, String answerText, int outputTokens, int thinkingTokens) {
    Verdict verdict() {
        boolean cut = stopReason.equals("max_tokens") || stopReason.equals("length");
        if (!cut) return Verdict.OK;
        return answerText.isBlank() ? Verdict.EMPTY_AFTER_THINKING : Verdict.TRUNCATED_ANSWER;
    }

    double thinkingShare() {
        return outputTokens == 0 ? 0 : (double) thinkingTokens / outputTokens;
    }
}

// 요금은 100만 토큰당 달러. 생각 토큰은 출력 요율로 센다.
static double usd(int inputTokens, int outputTokens, double inputRate, double outputRate) {
    return (inputTokens * inputRate + outputTokens * outputRate) / 1_000_000;
}
```

(실험, JDK 21.0.5 temurin, 2026-12-31 — 실험 A의 세 줄과 2절의 셈 예를 넣음)

```text
length out=256 thinking=254 -> EMPTY_AFTER_THINKING (생각의 몫 99%)
length out=600 thinking=573 -> TRUNCATED_ANSWER (생각의 몫 96%)
stop   out=760 thinking=573 -> OK (생각의 몫 75%)
청구 $0.078 / 보이는 글로 어림한 값 $0.018 / 배율 4.3
다음 차례의 입력(생각을 간직하는 모델) >= 5500 토큰
```

- 판정의 열쇠는 글이 비었는가가 아니라 **중단 사유**다. 잘린 응답은 글이 있어도 성공이 아니다.
- `EMPTY_AFTER_THINKING`은 같은 상한으로 다시 보내면 같은 자리에서 또 막히기 쉽다. 다시 보내기 전에 상한을 올리거나 노력 수준을 내린다.
- 비용은 보이는 글자 수가 아니라 사용량의 출력 토큰으로 센다. 생각의 몫을 따로 남겨야 모델이나 노력 수준을 바꿨을 때 무엇이 늘었는지 보인다([23편](../23-llm-observability-and-cost/2-summary.md) 2절).

### 3. 상한과 타임아웃을 다시 잡는다

1. **출력 상한 = 생각 + 답.** 답의 길이로 잡은 값을 그대로 두지 않는다. 실제 트래픽의 표본에서 생각 토큰 수의 분포를 보고 잡는다. 도구 고리에서는 요청마다 상한이 따로다 — 한 요청의 상한이 차례 전체를 막아 주지 않는다.
2. **시각을 넷 남긴다.** 보낸 시각 · 첫 이벤트 · 첫 답 글자 · 끝. 대시보드의 TTFT가 어느 것인지 이름에 적는다([10편](../10-inference-latency-metrics/2-summary.md) 적용 2).
3. **타임아웃은 이벤트로 잰다.** 첫 이벤트와 이벤트 사이의 타임아웃은 글이 없는 이벤트에서도 되돌린다. "첫 답 글자까지"에는 타임아웃을 따로 두지 않거나 생각의 길이에 맞춰 길게 둔다. 중간의 프록시 · 게이트웨이가 빈 이벤트를 넘기는지 실제 요청으로 확인한다.
4. **기록은 받은 대로 넣는다.** assistant 메시지의 블록을 걸러 내지 않는다. 종류를 모르는 블록도 그대로 돌려보낸다. 스트림에서 메시지를 직접 조립한다면 서명 조각을 빠뜨리지 않는다.
5. **설정은 대화 하나에서 고정한다.** 생각의 종류와 노력 수준을 요청마다 바꾸지 않는다. 차례마다 깊이를 달리해야 하면 캐시를 깨지 않는 방법(메시지에 붙이는 지시 · 제공자가 주는 메시지별 설정)을 쓴다.

### 실험: 같은 문제 20개, 설정 셋 — 정답과 토큰의 맞바꿈

"개수 × 단가 − 할인"의 두 걸음 셈 문제 20개(시드 35로 생성)를 같은 모델에 세 설정으로 풀렸다. 프롬프트는 답의 마지막 줄을 `ANSWER: <number>`로 끝내라고 시켰다. 채점은 두 가지로 했다 — `ANSWER:` 뒤에 바로 온 수, 그리고 답 글에 나온 마지막 수.

(실험, 1절 실험과 같은 환경, 2026-12-31 — `max_tokens 1024` · `temperature 0`. 토큰 수와 `ANSWER` 줄 채점은 두 번 돌려 같고, 시간은 한 번의 값)

```text
설정      ANSWER 줄  마지막 수  답 없음  잘린 답  completion_tokens 합  중앙값  최대  걸린 시간 합(s)
생각 끔        6/20      16/20        0        0                  1398      68    87                48
예산 128      13/20      17/20        0        1                  9288     503  1024               355
생각 켬       12/20      17/20        1        0                 10403     510  1024               393
```

- `ANSWER` 줄만 보면 생각이 정답을 6 → 12개로 늘린 듯하다. 답 글을 열어 보면 아니다. 생각을 끈 쪽은 셈을 맞게 해 놓고 마지막 줄에 `ANSWER: <number>`를 글자 그대로 베낀 것이 9문항, `<2558>`처럼 괄호째 쓴 것이 1문항이었다. 마지막 수로 채점하면 16 대 17이고, 20문항에서 한 문항 차이는 우연과 가를 수 없다.
- 그러니 이 문제에서 생각은 셈의 정답을 눈에 띄게 늘리지 못했는데, 출력 토큰은 7.4배(1,398 → 10,403), 시간은 약 8배(48 → 393초)가 됐다. **채점 방식이 결론을 뒤집었다** — 정답률을 견주기 전에 틀린 답의 글을 열어 본다.
- 생각을 켠 쪽에는 상한 1,024를 다 쓰고 **답 없이 끝난 문항**이 하나, 예산 128 쪽에는 답이 도중에 **잘린 문항**이 하나 있다. 꺼진 쪽에는 없다. "틀림" · "답 없음" · "잘린 답"을 따로 센다.
- 예산 128은 토큰도 거의 줄이지 않았다. 실험 B와 같은 까닭이다.
- 노력 수준을 고르는 법은 이 표를 자기 과제로 만드는 것이다. 제공자 문서도 같은 요청을 여러 수준으로 돌려 품질 · 지연 · 비용을 견주라고 적는다(Anthropic "Adaptive thinking"의 Best practices · OpenAI "Advice on prompting"). 표본 크기와 비교의 함정은 [19편](../19-llm-evaluation/2-summary.md)이 다룬다.

## 장애 시나리오와 대처

### 1. 모델을 바꾼 뒤 답이 빈 문자열로 온다

- 현상: 새 모델로 바꾼 뒤 일부 요청의 답이 비어 있다. 어려운 입력에서 더 잦다.
- 보이는 형태: HTTP 200. 중단 사유가 `max_tokens` · `length`(OpenAI Responses는 `status: incomplete`)다. 출력 토큰은 상한까지 찼다.
- 원인: 새 모델은 기본으로 생각하고, 생각이 출력 상한에 세진다. 답 길이에 맞춘 상한이 생각에 다 쓰였다(실험 A).
- 대처: 상한을 생각 + 답으로 다시 잡는다. 필요 없는 깊이면 노력 수준을 내린다. 중단 사유를 보고 이 경우를 따로 세고, 같은 상한으로 재시도하지 않는다.

### 2. 생각 중인 요청을 타임아웃이 끊고 재시도가 비용을 키운다

- 현상: 어려운 요청일수록 실패한다. 재시도해도 같은 자리에서 끊긴다.
- 보이는 형태: 클라이언트나 게이트웨이의 타임아웃. 서버 쪽에는 정상으로 생성 중이던 요청이 끊긴 것으로 남는다.
- 원인: "첫 글자까지 N초"나 "글 사이 N초" 타임아웃이 생각 구간을 멈춤으로 봤다. 생각을 숨기는 설정에서는 그 구간에 글이 하나도 오지 않는다. 중간 계층이 빈 이벤트를 버리면 연결 자체가 조용해진다(4절).
- 대처: 타이머를 모든 이벤트에서 되돌린다. 게이트웨이가 생존 신호를 넘기게 설정한다. 재시도는 같은 길이의 생각을 다시 만들고 다시 과금되므로 횟수를 제한한다([reliability/06](../../reliability/06-retry-backoff-jitter/2-summary.md)). 생각이 아주 긴 작업은 배치로 옮긴다.

### 3. 대화 기록에서 글만 골라 보내 도구 고리가 깨진다

- 현상: 도구를 한 번 부른 뒤의 요청이 실패하거나, 실패는 없는데 모델이 방금 세운 계획을 잊은 듯이 군다.
- 보이는 형태: 400 `invalid_request_error`(생각 블록이 고쳐졌다 · 서명이 없다). 또는 오류 없이 품질만 떨어진다.
- 원인: 기록을 만들 때 `text`와 `tool_use`만 골랐다. 생각 블록을 일부만 빼면 400이고, 모두 빼면 오류 없이 추론을 잃는다(5절 · 실험 D).
- 대처: 응답의 `content`를 통째로 assistant 메시지에 넣는다. 저장할 때도 서명을 자르지 않는다. 열린 모델의 서버라면 도구 결과를 보낼 때 `reasoning_content`를 함께 돌려보낸다.

### 4. 요청마다 노력 수준을 바꿔 캐시 적중이 사라진다

- 현상: "쉬운 질문은 낮게, 어려운 질문은 높게"를 넣은 뒤 입력 비용이 오른다.
- 보이는 형태: 캐시에서 읽은 토큰 수가 0에 가깝고 캐시에 쓴 토큰 수가 요청마다 찍힌다.
- 원인: 생각의 종류 · 예산 · 최상위 노력 수준은 캐시되는 프롬프트의 일부다. 바꾸면 메시지 캐시가 빗나갈 수 있다(3절).
- 대처: 대화 하나에서는 설정을 고정한다. 차례마다 다르게 해야 하면 마지막 사용자 메시지에 붙이는 지시나 메시지별 노력 설정처럼 접두를 건드리지 않는 방법을 쓴다. 분류기로 쉬운 요청을 다른 모델에 보내는 길은 [13편](../13-model-routing-and-fallback/2-summary.md).

### 5. 보이는 글자 수로 비용을 어림해 예산이 어긋난다

- 현상: 응답 글의 길이로 추정한 비용보다 청구액이 몇 배 많다. 모델을 바꾼 달부터다.
- 보이는 형태: 사용량의 출력 토큰이 글의 토큰 수보다 크다. 생각 토큰 칸에 그 차이가 있다.
- 원인: 생각은 보이지 않아도 출력으로 과금된다. 간직된 생각은 다음 차례의 입력으로도 과금된다(2절 · 6절).
- 대처: 비용은 사용량에서만 센다. 생각 토큰을 따로 집계하고 모델 · 노력 수준을 태그로 붙인다. 긴 대화에서는 캐시로 앞 차례의 값을 줄이거나, 제공자가 주는 생각 블록 비우기를 쓴다(모델이 그 추론을 잃고 캐시도 그 블록부터 빗나간다).

### 6. 답에 생각 글이 섞이거나 생각 칸이 조용히 빈다

- 현상: 직접 띄운 서버로 옮긴 뒤 답의 앞에 `<think>…`가 그대로 나온다. 또는 화면의 "생각 중" 표시가 어느 날부터 비어 있다.
- 보이는 형태: 오류 없음. JSON으로 읽으려던 답이 파싱에 실패하거나([14편](../14-structured-output-and-tool-calling/2-summary.md)), 생각 칸이 늘 빈 값이다.
- 원인: 생각과 답을 가르는 것은 서버의 파서다. 파서가 꺼져 있거나 모델과 맞지 않으면 한 칸에 섞인다(실험 C). 칸 이름은 서버와 판마다 다르고 바뀐 적이 있다(5절).
- 대처: 서버의 파서 설정을 모델에 맞춘다. 읽는 칸의 이름을 판을 올릴 때마다 시험으로 확인한다. 답을 쓰기 전에 생각 표시가 남아 있지 않은지 검사한다.

## 핵심 문장

- 생각은 답 앞에 나오는 출력 토큰이다. 보이지 않아도 출력 상한에 세지고, 문맥 창을 차지하고, 출력 요율로 과금된다.
- 출력 상한은 생각과 답을 합친 딱딱한 한도다. 생각이 상한을 다 쓰면 200 응답에 답이 비어 오고, 알려 주는 것은 중단 사유뿐이다.
- 호스팅 API의 예산과 노력 수준은 목표이지 한도가 아니다. 예산을 줄이면 생각 칸은 줄어도 출력 합계가 줄지 않을 수 있으므로 합계와 정답률을 함께 잰다.
- 첫 토큰과 첫 답 글자는 다른 시각이다. 타임아웃은 글이 아니라 이벤트로 재고, 생각 구간의 빈 이벤트를 생존 신호로 센다.
- 생각 블록은 받은 그대로 돌려보낸다. 도구 고리에서는 필수이고, 빼거나 고치면 400이거나 오류 없이 추론을 잃는다.
- 앞 차례의 생각을 간직할지는 모델과 템플릿이 정하고, 간직된 생각은 다음 요청의 입력으로 세진다.

## 관련 주제·근거

- 선행
  - [07-decoding-and-nondeterminism](../07-decoding-and-nondeterminism/2-summary.md) — 토큰을 하나씩 뽑는 고리 · 샘플링 파라미터
  - [10-inference-latency-metrics](../10-inference-latency-metrics/2-summary.md) — TTFT · TPOT의 정의
  - [11-llm-api-client-contract](../11-llm-api-client-contract/2-summary.md) — 중단 사유 · 타임아웃 층위 · 끊긴 스트림
  - [04-tokenization-and-token-cost](../04-tokenization-and-token-cost/2-summary.md) — 문맥 창에 들어가는 것 · 토큰 비용
- 후속·연결
  - [12-prompt-and-semantic-caching](../12-prompt-and-semantic-caching/2-summary.md) — 접두 일치 캐시
  - [13-model-routing-and-fallback](../13-model-routing-and-fallback/2-summary.md) — 쉬운 요청을 다른 모델로
  - [20-agent-loop-and-tool-safety](../20-agent-loop-and-tool-safety/2-summary.md) — 도구 고리
  - [23-llm-observability-and-cost](../23-llm-observability-and-cost/2-summary.md) — 토큰 종류별 집계
  - [28-local-model-serving-operations](../28-local-model-serving-operations/2-summary.md) — 채팅 템플릿 · 로컬 서버의 손잡이
  - [19-llm-evaluation](../19-llm-evaluation/2-summary.md) — 설정을 견줄 때의 표본과 함정
- 문서(2026-12-31 열람)
  - Anthropic — "Thinking"(연습장 비유 · 블록은 요약 또는 빈 글 · `max_tokens`) <https://platform.claude.com/docs/en/build-with-claude/thinking> · "Adaptive thinking"(0–6 · 90–163토큰 · 노력 수준 표) <https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive> · "Thinking pricing"(출력 과금 · 사용량 칸 · 셈 예) <https://platform.claude.com/docs/en/build-with-claude/thinking/pricing> · "Thinking configuration"(모델별 표 · `display` · 긴 요청 · 샘플링 · `stop_sequences`) <https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration> · "Thinking blocks"(서명 · 돌려보내기 · 스트림 · 타임아웃) <https://platform.claude.com/docs/en/build-with-claude/thinking/reference/blocks> · "Thinking with tool use" <https://platform.claude.com/docs/en/build-with-claude/thinking/reference/tool-use> · "Thinking context and caching"(2절의 표 · 64/505/583 예 · 캐시 무효) <https://platform.claude.com/docs/en/build-with-claude/thinking/reference/context-and-caching> · "Thinking troubleshooting" <https://platform.claude.com/docs/en/build-with-claude/thinking-troubleshooting> · FAQ <https://platform.claude.com/docs/en/build-with-claude/thinking/faq> · "Extended thinking"(폐기 예정)과 그 참조(예산 1,024 · 예산은 강제되지 않음) <https://platform.claude.com/docs/en/build-with-claude/extended-thinking/reference> · "Effort" <https://platform.claude.com/docs/en/build-with-claude/effort> · "Resumable Messages"(베타) <https://platform.claude.com/docs/en/build-with-claude/resumption>
  - OpenAI — "Reasoning models"(생각 토큰 · `reasoning.effort` · `max_output_tokens` · 25,000토큰 권고 · `reasoning.context` · 추론 항목이 빠지는 까닭 · 요약) <https://developers.openai.com/api/docs/guides/reasoning>
  - Google — "Gemini thinking"(`thinking_level` · `max_output_tokens`와 생각 토큰 · 서명 · 요금) <https://ai.google.dev/gemini-api/docs/thinking>
  - vLLM `docs/features/reasoning_outputs.md`(`main` `3a5cc38a`) — `reasoning` 칸과 이름 바뀜의 경고 · `--reasoning-parser` · 모델별 기본 · `thinking_token_budget` <https://docs.vllm.ai/en/latest/features/reasoning_outputs/>
  - llama.cpp `tools/server/README.md`(master `6ea86e84`) — `--reasoning-format` · `--reasoning-budget` · `--reasoning-budget-message` · `reasoning_content` <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md>
  - Ollama "Thinking" — `think` · `message.thinking` · 끌 수 없는 모델 <https://docs.ollama.com/capabilities/thinking>
  - OpenTelemetry GenAI 규약(`semantic-conventions-genai` `main` `753c589d`) — 지표 `gen_ai.client.inference.usage.reasoning.output_tokens`(Development) <https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md>
- 논문(초록만 열람)
  - Wei 외, "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"(arXiv 2201.11903, 2022) <https://arxiv.org/abs/2201.11903>
  - DeepSeek-AI, "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning"(arXiv 2501.12948, 2025) <https://arxiv.org/abs/2501.12948>
  - Chen 외, "Reasoning Models Don't Always Say What They Think"(arXiv 2505.05410, 2025) <https://arxiv.org/abs/2505.05410>
- 실험 목록(llama.cpp b13876 `6ea86e841` 배포 바이너리 · CPU · Qwen3 0.6B `Q4_K_M`(공개 저장소 `unsloth/Qwen3-0.6B-GGUF` 커밋 `50968a44`) · Python 3.12.3 표준 라이브러리 · Linux x86_64, 2026-12-31 — `think_lab.py`)
  - A. 출력 상한 64 – 2,048에서 중단 사유 · 생각 토큰 · 답 토큰
  - B. 손잡이 다섯(기본 · 예산 128 · 예산 128 + 알림 문구 · 예산 0 · 템플릿으로 끔)의 토큰 수와 스트림의 시각(세 번 돌린 범위)
  - C. `reasoning_format: "none"`의 원문과 기본 설정의 두 칸, 생각을 끈 프롬프트의 끝
  - D. 생각을 넣은 기록과 뺀 기록의 프롬프트 토큰 수(`/apply-template` — 생성 없음)
  - E. 두 걸음 셈 문제 20개를 설정 셋으로, 채점 두 가지로
  - F. 응답을 가르는 Java 코드(JDK 21.0.5)
  - 돌리지 않은 것: Anthropic · OpenAI · Gemini API의 호출(생각 블록의 스트림 · 서명 · 400 오류 · 캐시 무효 · Resumable Messages), vLLM · Ollama의 실행. 문서를 인용했다
