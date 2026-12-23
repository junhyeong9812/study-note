# cs/ai-engineering — 학습 글 검증 기록

- 무엇을: `cs/ai-engineering/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처의 원문을 `curl` · `gh api` 로 받아 글자 그대로 대조했다(받은 날 2026-12-23). 실험의 수치는 Python 으로 다시 계산했다(Docker 는 쓰지 않았다 — 이 PC 의 Java 는 8 이라 Java 21 코드는 돌리지 못하고 읽어서 확인했다).
- 고친 것: 명세의 "바로 고친다"에 드는 것만. 제목 · 질문 번호 · 질문의 글 · 파일 이름은 그대로다. 받아 둔 원문은 저장소에 싣지 않았다.

## 묶음 01 (2026-12-23) — 01 ~ 05

대조한 출처(모두 2026-12-23 에 받음):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| Goodfellow 외 『Deep Learning』 <https://www.deeplearningbook.org/contents/ml.html> · `mlp.html` · `optimization.html` · `prob.html` | `dlbook-*.html` · `.txt` | 5.2 · 5.3 · 그림 5.3 · 3.13 식 3.51 · 6.2.1.1 · 6.2.2.3 식 6.32 · 6.33 · 6.5 · 6.5.1 · 6.5.2 · 6.5.9 · 8.2.4 · 8.2.5 식 8.11 · 8.3.1 |
| SLP3 초안 <https://web.stanford.edu/~jurafsky/slp3/> | `slp3-index.html` · `slp3-{1..7}.pdf` · `.txt` | 지금의 판이 "August 19, 2026 release" 임 · 3.1.3 · 3.2 · 3.3(식 3.14) · 3.3.1 · 3.6 · 3.7(식 3.42) · 4.10 · 4.14 · 6.6.3 · 6.6.4 · 7.7.1 의 번호와 대목 |
| arXiv 2302.13971 · 1908.10084 · 2205.13147(초록 쪽) · 1508.07909 · 1808.06226 · 2004.04906(PDF) · GPT-2 논문 PDF | `arxiv-*` · `gpt2.pdf` | 초록의 수치 · Sennrich Algorithm 1 과 각주 3 · GPT-2 §2.2 · SentencePiece §3.4 · DPR §3.1 |
| NeurIPS 2022 논문집의 MRL 쪽 <https://proceedings.neurips.cc/paper_files/paper/2022/hash/c32319f4868da7613d78af9993100e42-Abstract-Conference.html> | `neurips-mrl.html` | 게재처 |
| Anthropic 문서 `context-windows` · `token-counting` · `handling-stop-reasons` (`.md`) | `anthropic-*.md` | 문맥 창에 드는 것 · 400 "prompt is too long" · `model_context_window_exceeded` 와 베타 헤더 · 토크나이저 약 30% · 추정치 · 중단 사유 일곱 |
| OpenAI 문서 — Chat Completions 만들기(두 주소) · Structured Outputs · Embeddings | `openai-*.html` · `.txt` | `logprob` 의 −9999.0 · `bytes` 의 null · `finish_reason` 다섯 값 · Responses 의 `incomplete` 처리 예 · 기본 차원 1536 · 3072 · 직접 자르면 정규화 · 단위 길이 |
| tiktoken README · pgvector README · pgvector 태그(`gh api`) | `tiktoken-README.md` · `pgvector-README.md` | "about 4 bytes" · `<#>` 음의 내적과 그 까닭 · `l2_normalize` 0.7.0 · 다른 차원 FAQ |
| Gemini API "Tokens" · vLLM "Metrics" · Elasticsearch `search_analyzer` · scikit-learn `StratifiedGroupKFold` | `gemini-tokens.html` · `vllm-metrics.html` · `es-search-analyzer.html` · `sklearn-sgkf.html` | 약 4글자 · 60 ~ 80 단어 · TPOT 식 · 같은 분석기와 예외 둘 · "as much as possible" |

다시 계산한 것(계산 스크립트는 저장소에 싣지 않았다): 01 의 0.75 · 65536 = 655×100 + 36 · 02 의 실험 A(기울기 셋 · 버그 값) · 실험 B(다섯 학습률의 궤적 · 470 · 471걸음) · 손실 감시의 창 5 · 창 20 출력 · 실험 C(네 사슬) · 03 의 1.304 · 3.68 · 7.2452 · 2.6917 · 0.4840 · 3.95 · 27.631 · log-softmax 세 줄 · 04 의 Sennrich 병합 열 번 · 바이트 수 · 05 의 pgvector 값 아홉. 모두 글의 수치와 같았다.

### 01-ml-in-one-page

본 것: `2-summary.md` 269줄 · `1-question.md` 18줄 · `3-answer.md` 60줄. 사실 · 낡음은 문제 없음(Goodfellow 5.2 · 5.3 · SLP3 3.2 · 4.10 · 4.14 · LLaMA 초록 · scikit-learn 문서의 대목이 글과 같다. SLP3 의 지금 판은 글에 적힌 2026-08-19판 그대로다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:26 | 이해 | "이것이 누설의 근거다. 1.000은 … 0.75를 … 설명할 수 없을 만큼 넘어 그 결과를 드러낸다" → "이것이 누설의 근거이고, 1.000은 그 결과다. … 0.75를 … 설명할 수 없을 만큼 넘었다" | "그 결과"가 무엇을 가리키는지 읽히지 않았다. 정리 글 139줄(관찰 1)의 뜻과 같게 — 사실 · 수치는 그대로 | 고침 |
| `3-answer.md`:47 | 질문정답 | "소금 문자열(`split-v1`)" → "소금 문자열(예: `split-v1`)" | 정리 글(174줄 · 코드)에는 소금의 값이 없다 — 정답이 정리 글에 없는 값을 정해진 것처럼 들었다 | 고침 |
| `1-question.md`:10 (질문 6) | 질문정답 | 정리 글의 확인 질문 표는 여섯 줄이고 차례를 정하지 않는데 질문은 "세 가지를 순서대로"를 묻는다. 안: "누설 경로 ① ~ ③ 에 하나씩 대응하는 확인 셋"으로 좁힌다 | 정답의 셋(분할 단위 · 선택 과정 · 특징 시점)은 경로와의 대응으로는 정해지지만 차례는 정리 글에서 나오지 않는다. 틀린 질문은 아니라 글을 바꾸지 않았다 | 제안 |
| `2-summary.md` 실험 A 의 자리 | 구조 | 실험 A(검증 1등의 부풀림)가 2절과 3절 사이에 있고, 그 결과를 쓰는 누설 경로 ② 는 4절에 있다. 안: 4절의 경로 ② 줄에 "(실험 A)"를 달아 잇는다 | 절의 차례는 바꾸지 않는다 | 제안 |

문장 다듬기: 0줄(위 이해 한 줄 밖에는 고칠 문장을 찾지 못했다).

### 02-gradient-descent-and-backprop

본 것: `2-summary.md` 276줄 · `1-question.md` 18줄 · `3-answer.md` 55줄. 사실 · 낡음은 문제 없음(Goodfellow 6.5 · 6.5.1 · 6.5.2 · 6.5.9 · 8.2.4 · 8.2.5 · 8.3.1 · 10.11.1 가리킴 · SLP3 6.6.3 · 6.6.4 의 번호와 대목이 글과 같고, 실험 A · B · C 와 손실 감시의 출력이 다시 계산한 값과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:158 | 이해 | "깊이 10에서 이미 1e-7 아래다" → "깊이 10에서 이미 1e-6 아래(3.875e-07)다" | 바로 위 실험 출력이 `n=10:3.875e-07` — 1e-7 보다 크다. 정답 7 은 "10⁻⁷ 자릿수"라 정리 글만 출력과 맞지 않았다. 다시 계산해도 3.875e-07 | 고침 |
| `2-summary.md`:159 | 이해 | "(해석 — 첫 층만 1.5)" → "(해석 — 국소 미분이 1을 넘는 것은 첫 층의 0.25 × 6 = 1.5뿐이다)" | 무엇이 1.5 인지 적혀 있지 않았다. 정답 7 의 "첫 층만 0.25 × 6 = 1.5"와 같은 뜻 | 고침 |
| `2-summary.md`:217 | 이해 | "관찰: 튐 규칙은 …" → "관찰(이 손실 감시가 실험 목록의 실험 D다): 튐 규칙은 …" | 질문 9 가 "실험 D에서"를 묻는데 본문에는 "실험 D"라는 이름이 맨 끝 실험 목록에만 나온다 | 고침 |
| `2-summary.md` 적용 2 의 제목 | 구조 | 제목 "### 2. 손실 감시 — 비정상이면 일찍 멈춘다 (Java 21)"에 다른 실험처럼 "(실험 D)"를 붙이는 안 | 제목은 바꾸지 않는다 — 위 줄로 본문에서만 이었다 | 제안 |
| `2-summary.md` 의 "튐" | 문장 | 낱말 표는 spike 를 "스파이크"로 적는데 이 글은 "튐 규칙" · "손실 튐"을 열 곳 남짓 쓰고 장애 2 의 제목에도 있다. 안: 제목을 바꿀 때 함께 "스파이크"로 | 제목은 그대로 두어야 하고 본문만 바꾸면 한 글 안에서 낱말이 둘이 된다 | 제안 |

문장 다듬기: 4줄. 대표 셋:
- 5줄: `경사 하강은 "손실이 줄어드는 방향으로 파라미터를 조금씩 옮긴다"(…).` → `경사 하강은 손실이 줄어드는 방향으로 파라미터를 조금씩 옮기는 방법이다(…).` (서술어가 없는 문장)
- 218줄: "(같은 날 실행 — 짝수 창의 중앙값을 … 고친 판으로 다시 돌려도 `step 20 중단: …`, 창 5 출력은 위와 같다)" → 괄호를 풀어 두 문장으로, "판" → "버전"
- 248줄 · 276줄: "비유한 값" → "유한하지 않은 값(inf·NaN)" (non-finite 를 옮긴 말이 "비유(比喩)한"으로 읽힌다)

### 03-cross-entropy-and-perplexity

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 57줄. 낡음은 문제 없음(OpenAI 문서의 `logprob` 설명이 오늘도 "within the top 20 most likely tokens. Otherwise, the value -9999.0 is used" · `bytes` 는 "Can be null" — 글에 적힌 주소 `…/api/docs/api-reference/chat/create` 가 지금도 열린다. SLP3 의 절 · 식 번호가 2026-08-19판과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:13 | 사실 | "식 3.51: `H(P, Q) = H(P) + D_KL(P‖Q)`." → "식 3.51은 `H(P, Q) = −E_{x∼P} log Q(x)`이고, 책은 그 식을 `H(P, Q) = H(P) + D_KL(P‖Q)`로 풀어 소개한다." | <https://www.deeplearningbook.org/contents/prob.html> 3.13: "…is the cross-entropy H(P, Q) = H(P) + D_KL(P‖Q), which is similar to the KL divergence but lacking the term on the left: H(P, Q) = −E_{x∼P} log Q(x). (3.51)" — 번호가 붙은 식은 기댓값 꼴이고 분해는 그 앞 문장이다. 정리 글 55줄은 이미 3.51 을 "평균 NLL"의 정의로 든다 | 고침 |
| `2-summary.md`:288 | 사실 | "식 3.51 `H(P,Q) = H(P) + D_KL(P‖Q)`" → "식 3.51 `H(P,Q) = −E_{x∼P} log Q(x)`과 그 앞 문장의 분해 `H(P,Q) = H(P) + D_KL(P‖Q)`" | 위와 같은 대목 | 고침 |
| `1-question.md`:6 (질문 2) | 질문정답 | 질문이 "식 3.51로 설명하라"고 묻는다. 분해는 3.51 의 앞 문장이므로 엄밀하게는 "3.13 의 분해로"가 맞다. 안: "Goodfellow 외 3.13(식 3.51 앞뒤)으로" | 묻는 내용과 답은 바뀌지 않는다 — 질문의 글은 그대로 두고 정답에서 바로잡았다 | 제안 |
| `2-summary.md`:27 | 이해 | "순진한 softmax로" → "순진한(식을 그대로 옮긴) softmax로" | "순진한"(naive)이 풀이 없이 처음 나온다. 뒤의 제목 둘과 질문 6 이 이 낱말을 쓰므로 낱말은 두고 한 번 풀었다 | 고침 |

문장 다듬기: 1줄. 220줄: "비유한 값이 나온 토큰 위치를" → "유한하지 않은 값(inf·NaN)이 나온 토큰 위치를".

### 04-tokenization-and-token-cost

본 것: `2-summary.md` 326줄 · `1-question.md` 18줄 · `3-answer.md` 74줄. 낡음은 문제 없음 — 오늘의 문서와 대조했다: Anthropic "Claude 4.7 and later models and Claude Mythos Preview use a newer tokenizer. The same input text produces approximately 30 percent more tokens" · "On Claude 4.5 models and newer, if input tokens plus `max_tokens` exceeds the context window size, the API accepts the request" · 베타 헤더 `model-context-window-exceeded-2025-08-26` · 중단 사유 일곱 · OpenAI `finish_reason` 다섯 값 · Structured Outputs 의 `incomplete` 예 · Gemini "about 4 characters. 100 tokens is equal to about 60-80 English words" · vLLM TPOT 식 · Elasticsearch `search_analyzer` — 글과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:36 | 사실 | "그 평균 자체가 영어 위주 텍스트에서 나온 값이다." → "그 평균은 언어를 가리지 않고 말한 값이다(README는 어떤 텍스트의 평균인지 적지 않는다)." | tiktoken README(`gh api repos/openai/tiktoken/readme`) 51줄: "On average, in practice, each token corresponds to about 4 bytes." — 영어라는 말이 없다. 정리 글 159줄도 그렇게 적지 않는다 | 고침 |
| `2-summary.md`:309 | 사실 | "§3.2 테스트 때 미등록으로 남는 것은 처음 보는 문자뿐" → "§3.2 각주 3: … 처음 보는 문자와, 학습 글에서 나올 때마다 더 큰 기호로 병합된 기호뿐" | <https://arxiv.org/pdf/1508.07909> 3.2 각주 3: "The only symbols that will be unknown at test time are unknown characters, or symbols of which all occurrences in the training text have been merged into larger symbols, like 'safeguar'…" | 고침 |
| `3-answer.md` 정답 8 | 구조 | 정답 8 이 쓰는 TPOT 식(vLLM)이 정리 글 본문에는 없고 근거 목록에만 있다. 안: 4절의 "시간 단위" 줄에 식을 한 줄 더한다 | 어긋남은 아니고 정답이 정리 글보다 넓다 — 본문에 사실을 더하는 일이라 남긴다 | 제안 |
| `2-summary.md`:227 · 242 (Java 21 코드) | 사실 | 코드와 출력을 다시 돌리지 못했다 | 이 PC 의 Java 가 8 이다(Docker 금지). `classify` 의 가지와 출력 아홉 줄은 읽어서 맞는 것을 봤고 UTF-8 · UTF-16 수는 Python 으로 확인했다 | 확인하지 못함 |

문장 다듬기: 1줄. 52줄: "GPT-2는 바이트에 BPE를 그대로 적용하면 … 어휘 칸을 낭비해서, 문자 종류(…)를 넘는 병합을 막았다." → "바이트에 BPE를 그대로 적용하면 … 어휘 칸을 낭비한다. 그래서 GPT-2는 문자 종류(…)를 넘는 병합을 막았다." (주어와 까닭이 한 문장에 엉킨 것을 둘로)

### 05-embeddings-and-similarity

본 것: `2-summary.md` 308줄 · `1-question.md` 17줄 · `3-answer.md` 58줄. 질문과 정답은 문제 없음(여덟 질문 모두 정리 글로 풀리고 수치가 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:300 | 사실 | "(arXiv 2022, 게재처 [?])" → "(NeurIPS 2022)" | <https://proceedings.neurips.cc/paper_files/paper/2022/hash/c32319f4868da7613d78af9993100e42-Abstract-Conference.html>: "Advances in Neural Information Processing Systems 35 (NeurIPS 2022) · Main Conference Track", 저자 Kusupati 외 | 고침 |
| `2-summary.md`:303 | 낡음 | `FAQ "OpenAI embeddings are normalized to length 1"` → `FAQ "Which distance function should I use?"의 "OpenAI embeddings have unit length"(2026-12-23 다시 확인 — 문장이 바뀌었고 뜻은 같다)` | <https://developers.openai.com/api/docs/guides/embeddings> 의 오늘 글: "We recommend cosine similarity. OpenAI embeddings have unit length, so you can compute cosine similarity with a dot product. Cosine similarity and Euclidean distance rank matches in the same order…" — 따옴표 안의 옛 문장은 이제 그 쪽에 없다. 본문 56줄의 풀이(길이 1 · 내적으로 코사인 · L2 와 순위 같음)는 그대로 맞다 | 고침 |
| `2-summary.md`:134 · 304 · 307 | 낡음 | 실험과 근거가 pgvector 0.8.7 이다. 오늘의 태그는 `v1.0.0` 이 맨 위다. 안: 다음에 실험을 다시 돌릴 때 판을 올린다 | `gh api repos/pgvector/pgvector/tags`. 오늘의 README 에도 `<#>` 음의 내적("since Postgres only supports `ASC` order index scans on operators") · `l2_normalize` 0.7.0 · 다른 차원 FAQ 가 그대로 있어 글의 설명은 맞다. 실험 기록의 판은 지어 고치지 않는다 | 제안 |
| `2-summary.md`:134 ~ 161 · 242 ~ 248 | 사실 | pgvector 실험과 Java 21 코드를 다시 돌리지 못했다 | Docker 금지 · Java 8. pgvector 출력의 값 아홉(−2.300 · −0.980 · 0.015 · 0.359 · −0.985 · −0.641)은 손 계산과 같다 | 확인하지 못함 |

문장 다듬기: 0줄.

## 묶음 02 (2026-12-23) — 06 ~ 10

대조한 출처(모두 2026-12-23 에 받음 — 받아 둔 원문은 저장소에 싣지 않았다):

| 출처 | 대조한 것 |
|---|---|
| arXiv 1706.03762(PDF) · SLP3 7장(묶음 01 에서 받은 2026-08-19판) | 3.2.1 식 (1) · 각주 4 · 3.2.2(h = 8 · 64 · "averaging inhibits this") · 3.2.3 의 −∞ 마스크 · 3.5 · 표 1 · 표 3 (E) · SLP3 7.1 · 7.3 · 7.4 · 7.6 · 7.8 · 그림 7.23 |
| arXiv 초록 쪽 2307.03172 · 2205.14135 · 1911.02150 · 2211.17192 · 1904.09751 · ACL Anthology 2024.tacl-1.9 · flash-attention README(`gh api`) | Lost in the Middle 초록("often highest") · TACL 12권 157–173 · FlashAttention 초록 · README Tests 절 "up to some numerical tolerance" · MQA 초록 · speculative decoding 초록 · Holtzman 초록("bland and strangely repetitive") |
| arXiv 1904.09751(PDF) | 2.2 · 3.1 식 (2) · 3.2 · 3.3 식 (4) |
| Thinking Machines "Defeating Nondeterminism in LLM Inference" <https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/> | 2025-09-10 · Qwen3-235B · 1000 · 80 · 78 · 102 · 103 · 992 / 8 · "concurrency + floating point" · Split-K Matmul · fixed split-size |
| Anthropic "A postmortem of three recent issues" <https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues> | 2025-09-17 · 세 번째 버그(8월 25일 · XLA:TPU · 근사 top-k) · 2024-12 우회책 · bf16 / fp32 · 정확 top-k · 각주 4 |
| Anthropic 문서 "Create a Message" · "API versions" · "Migrating to API version 2026-10-21" · "Streaming messages"(`.md`) | 오늘의 레퍼런스에 temperature · top_p · top_k 항목이 없음 · `2026-10-21` 에서 셋을 없앰 · `message_delta` 의 usage 가 누적값 · 이벤트 흐름 |
| OpenAI "Create chat completion"(묶음 01 에서 받은 것과 같은 쪽) | temperature 0 ~ 2 · "altering this or top_p but not both" · `seed`(Deprecated · Beta · best effort) · `system_fingerprint`(Deprecated) · `top_logprobs` 0 ~ 20 |
| arXiv 2309.06180 · 2310.06825 · 2305.13245 · 2307.09288 · 2302.13971(PDF) | vLLM 논문 1절 · 그림 1 ~ 3 · 2.2 · 2.3 · 3 · 3.1 · 4.4 · 4.5 · Mistral 7B 표 1 · Rolling Buffer Cache · Pre-fill and Chunking · GQA 2.2 · Llama 2 의 "34B and 70B" · LLaMA 표 2 |
| USENIX OSDI '22 Orca 쪽과 논문 PDF · OSDI '24 Sarathi-Serve 쪽 · arXiv 2403.02310 · 2401.09670(초록 · PDF) | Orca 초록(36.9배) · 본문 §3 S2 · Sarathi-Serve 초록(2.6배 · 3.7배) · §4.3 · §5.4.1(약 25%) · 표 4 · DistServe 초록(7.4배 · 12.6배 · 90%) · §1 goodput 정의 |
| vLLM 문서 "Metrics"(묶음 01 에서 받은 것) | 지표 이름과 설명 · TPOT 식 · 0 기록과 `vllm bench serve` 제외 · arrival_time · 단조 시계 · 선점 뒤 프리필 재시작 · `--swap-space` 제거 · `block_size="16"` · `kv_cache_usage_perc` 의 "Fraction of used KV cache blocks (0–1)" |
| OpenTelemetry `semantic-conventions-genai` 저장소(`gh api`) — 오늘의 `server-inference.md` · `client-inference.md` · `registry/README.md` · `registry/metrics/` 의 지표 다섯 쪽, 그리고 2026-10-07 커밋 시점의 `gen-ai-metrics.md` · `client-inference.md` | 지표 이름 · 정의 · 버킷 경계 · 청크의 뜻 · 문서가 2026-12-16 에 나뉜 것 · 10-08 에 글이 본 정의 |

다시 계산한 것(계산 스크립트는 저장소에 싣지 않았다): 06 의 점수 행렬 크기 셋 · 실험 B(d = 4 · 64 · 256 을 다른 난수로 돌려 분산과 최대 가중치가 같은 크기임을 봄) · 실험 D 의 `−∞ − (−∞)` · `edgeOrder` 의 차례(손으로 따라감) · 07 의 softmax 세 줄 · 누적합 · 여섯 설정의 1만 회 뽑기(T = 0.2 줄은 글과 같은 9782 / 178 / 39 / 1 이 나왔고 나머지 줄은 난수의 쓰임이 달라 값이 조금 다르나 정확한 확률과 맞는 범위다) · `1 − 0.9798^200` · 08 의 실험 A · A′ · A″ · B 의 값 전부와 투영 횟수 6112 · 49024 · 09 의 실험 B 의 84.1% · 실험 C 의 여덟 값 · 3.66 GiB · 10 의 TPOT · ITL 평균 · 435 · 17.98 / 23.97. 모두 글의 수치와 같았다.

### 06-transformer-and-attention

본 것: `2-summary.md` 287줄 · `1-question.md` 18줄 · `3-answer.md` 53줄. 사실 · 낡음 · 질문과 정답은 문제 없음(Vaswani 외의 절 · 식 · 각주 · 표, Liu 외 초록과 게재처, FlashAttention 초록과 README, SLP3 7장의 절 번호가 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:98 | 이해 | "q·k의 성분이 평균 0·분산 1로 독립이면 내적의 분산은 d_k다" → "q와 k의 성분이 … 내적 q·k의 분산은 d_k다" | "q·k의 성분"은 내적의 성분으로 읽힌다. 각주 4: "the components of q and k are independent random variables with mean 0 and variance 1. Then their dot product, q · k …, has mean 0 and variance d_k" | 고침 |
| `2-summary.md`:145 | 이해 | "타일링으로 GPU HBM과 온칩 SRAM 사이" → "타일링(블록 단위로 나눠 계산)으로 GPU의 큰 메모리(HBM, high bandwidth memory)와 칩 안의 작고 빠른 메모리(SRAM) 사이" | 풀이 없이 나온 낱말 셋. 초록: "uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM" | 고침 |
| `2-summary.md`:165 ~ 169 | 이해 | 실험 D 의 `(실험, …)` 라벨이 출력 블록 뒤에 있던 것을 앞으로 옮김 | `cs/README.md` 3절 "출력 블록 앞에 `(실험, <환경·버전>, <날짜>)` 라벨을 단다" — 글자는 그대로 | 고침 |
| `1-question.md`:8 (질문 4) | 질문정답 | "q·k 성분이 평균 0·분산 1일 때"를 "q와 k의 성분이"로 | 뜻은 통하고 답이 바뀌지 않아 질문의 글은 그대로 두었다 | 제안 |
| `2-summary.md` 실험 D 의 자리 | 구조 | 실험 D(전부 가려진 행)가 6절과 7절 사이에 있다. 마스크(2절)와 softmax 를 다루므로 실험 A 뒤가 맞다 | 절의 차례는 바꾸지 않는다 | 제안 |
| `3-answer.md` 정답 9 | 구조 | 정답 9 가 KV 캐시 크기 식과 MQA · GQA 의 뜻까지 적는데 정리 글 4절은 이름만 든다(식은 08편). 안: 4절에 식을 한 줄 더하거나 정답을 "이름 + 08편"으로 줄인다 | 틀린 것은 아니고 정답이 정리 글보다 넓다 | 제안 |
| `2-summary.md`:80 ~ 91 · 151 ~ 158 | 사실 | 실험 A(seed 6)와 실험 C(시간)의 값을 다시 내지 못했다 | 글에 실린 코드는 핵심만이고 난수를 만드는 부분이 없다. 실험 A 의 꼴(하삼각 · 행 합 1 · 마스크가 있으면 앞 위치 변화 0)은 식으로 맞다 | 확인하지 못함 |

문장 다듬기: 4줄. 대표 셋:
- 145줄: "근사가 아니므로 같은 어텐션 식을 계산하고(부동소수 … 검증), 줄이는 것은 메모리 이동이다." → "근사가 아니므로 계산하는 어텐션 식은 같고, 줄이는 것은 메모리 이동이다. 다만 부동소수 계산 순서가 달라 … 날 수 있다(… 검증한다)." (괄호가 문장을 가르던 것을 둘로)
- 225줄: "약 4배 쪽으로 간다" → "약 4배가 된다"
- 241줄: "실험 C의 길이 2배 → 시간 약 4배(…)." → "실험 C에서는 길이가 2배가 될 때마다 시간이 약 4배가 됐다(…)." (서술어가 없는 문장) · 243줄: "IO 인식 커널" → "메모리 사이 읽기·쓰기를 줄이는(IO 인식) 커널"

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 4 · 구조 제안 3 · 확인하지 못함 1.

### 07-decoding-and-nondeterminism

본 것: `2-summary.md` 298줄 · `1-question.md` 18줄 · `3-answer.md` 62줄. 논문 · 글의 사실은 문제 없음(Holtzman 외의 절 · 식, Thinking Machines 글의 수 일곱, Anthropic 사후 분석의 날짜 · 원인 · 각주, OpenAI 문서의 문장이 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:165 · 172 ~ 174 | 낡음 | 표의 Anthropic 칸 머리에 "(API 버전 `2023-06-01` 기준 — …)"을 달고, 표 아래에 "2026-12-23 다시 확인" 세 줄을 더함: `2026-10-21` 에서 `temperature` · `top_p` · `top_k` 를 없앴고 보내면 기본값이어도 어느 모델에서든 400 · 표는 `2023-06-01` 의 동작 · 빼면 기본값으로 샘플링하고 대신할 설정은 없음 | <https://platform.claude.com/docs/en/api/versioning>: "The `temperature`, `top_p`, and `top_k` request parameters are removed. A request that sends any of them returns a 400 error on every model." · <https://platform.claude.com/docs/en/api/migration-2026-10-21>: "returns a 400 error, even at the parameter's default value … Models that already accept only the defaults, such as Claude 4.7 and later models, sample as before. On models that accept other values, such as Claude Sonnet 4.6, … No other setting replaces it. … either stop sending the parameter, or keep that request on `2023-06-01`." | 고침 |
| `2-summary.md`:195 | 낡음 | 적용 1 표의 "모델 업그레이드 뒤 요청이 400" 줄에 "API 버전 `2026-10-21`은 모든 모델에서 거부"와 확인할 것 "`anthropic-version` 헤더(SDK 주 버전)"를 더함 | 위와 같은 문서. 이주 안내: "If you use an SDK, your requests use the API version that was current when your SDK's major version was released." | 고침 |
| `2-summary.md`:243 | 낡음 | "Anthropic 문서도 … 적는다" → "적었다(2026-10-08 확인 — API 버전 `2026-10-21`의 레퍼런스에는 temperature 항목 자체가 없다)" | 오늘의 "Create a Message" 쪽에 temperature 라는 낱말이 없다(본문 매개변수 목록 열일곱 가운데 없음) | 고침 |
| `2-summary.md`:264 ~ 265 | 낡음 | 장애 4 의 원인에 "SDK를 새 주 버전으로 올려 API 버전이 `2026-10-21`이 되면 모델과 상관없이 셋 중 하나만 보내도 400이다" · 대처에 "SDK 주 버전 교체 시"를 더함 | 위와 같은 문서 | 고침 |
| `2-summary.md`:299 | 낡음 | 근거 목록에 "API versions" · "Migrating to API version 2026-10-21" 한 줄을 더함 | 위와 같은 문서 | 고침 |
| `3-answer.md`:37 | 낡음 | "적는다(2026-10-08 확인)" → "적었다(2026-10-08 확인)" | 위 243줄과 같은 까닭 | 고침 |
| `3-answer.md`:56 | 낡음 | 정답 8 에 한 줄을 더함: API 버전 `2026-10-21` 로 보내면 모델과 상관없이 400 — 모델 ID 만 바꿨으면 모델별 제한, SDK 도 올렸으면 버전 변경이 원인일 수 있다 | 위와 같은 문서. 질문 8 의 글과 원래의 답(모델별 제한 · 재시도로 낫지 않음)은 그대로다 | 고침 |
| `2-summary.md`:131 ~ 132 | 이해 | "리덕션" · "split-K"의 풀이 두 줄을 더함 | 두 낱말이 풀이 없이 나온다. Thinking Machines 글: "Splitting along the reduction dimension in a matmul is known as a Split-K Matmul" · "we split each reduction across two cores, which would accumulate separately" | 고침 |
| `2-summary.md`:181 | 이해 | "누적합이 p를 넘는 지점에서 자른다" → "누적합이 처음 p 이상이 되는 지점에서 자른다" | 같은 글 55줄 · 코드(`acc >= top_p`) · Holtzman 식 (2)(≥ p)와 어긋났다 | 고침 |
| `2-summary.md`:182 | 이해 | "누적합 배열에서 u가 처음 넘는 칸." → "누적합이 처음 u를 넘는 칸을 고른다." | 주어와 목적어가 뒤집혀 있었다 — 46줄의 그림과 코드(`u < acc`)는 누적합이 u 를 넘는 칸이다 | 고침 |
| `2-summary.md`:278 | 이해 | 핵심 문장 "원인은 둘이다" → "주된 원인은 둘이다" | 26줄은 "주된 원인은 두 가지 … 이 밖에 제공자 쪽 구현 버그·백엔드 변경도"라고 적고 장애 5 가 그 셋째를 다룬다 | 고침 |
| `2-summary.md` "### 3. … (2026-10-08 확인)" | 구조 | 제목에 확인 날짜가 들어 있어 다시 확인할 때마다 제목과 본문이 어긋난다. 안: 날짜를 본문 첫 줄로 내린다 | 제목은 바꾸지 않는다 — 이번에는 표 아래에 다시 확인한 날을 적었다 | 제안 |
| `1-question.md`:12 (질문 8) | 질문정답 | 질문이 "모델 ID만 … 바꿨더니"만 묻는다. API 버전을 올린 경우를 묻는 질문을 따로 두는 안 | 질문을 더하는 일이라 남긴다. 지금의 질문과 답은 틀리지 않다(`2023-06-01` 에서의 모델별 제한) | 제안 |
| `2-summary.md`:167 ~ 169 | 낡음 | 표의 "0.0이어도 완전히 결정적이지 않다" · top_p 0.99 이상 · top_k 거부를 오늘의 문서로 대조하지 못했다 | 오늘의 레퍼런스에는 세 매개변수의 항목이 없다. 이주 안내는 "Claude 4.7 and later models"가 기본값만 받는다고만 적는다 — 글의 10-08 기록으로 두고 버전을 밝혔다 | 확인하지 못함 |
| `2-summary.md`:139 ~ 156 · 194 ~ 221 | 사실 | float32 리덕션 실험(seed 11)과 Java 21 코드를 다시 돌리지 못했다 | 글의 코드는 가운데가 생략돼 있고 이 PC 의 Java 는 8 이다. `(0.1 + 1e20) − 1e20 = 0.0` 과 1906 / 2000 = 95% 는 맞고, Java 예의 정규식 · `computeIfAbsent` 는 읽어서 출력 일곱 줄과 맞는 것을 봤다 | 확인하지 못함 |

문장 다듬기: 1줄. 160줄: "로짓이 95%(1,906/2,000) 경우에 달라졌다" → "2,000쌍 중 1,906쌍(95%)에서 로짓이 달라졌다".

갈래별 수: 사실 0 · 질문정답 0 · 낡음 7 · 이해 4 · 문장 1 · 구조 제안 2 · 확인하지 못함 2.

### 08-kv-cache-and-inference-memory

본 것: `2-summary.md` 262줄 · `1-question.md` 18줄 · `3-answer.md` 52줄. 질문과 정답 · 낡음은 문제 없음(아홉 질문이 정리 글로 풀리고 수치가 같다. vLLM 문서의 `vllm:kv_cache_usage_perc` 설명은 오늘도 "Fraction of used KV cache blocks (0–1)"이다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:48 | 사실 | "메모리 대역폭에 묶인다(같은 절 — autoregressive generation phase, 한 요청 기준)"의 괄호에 "논문의 낱말은 memory-bound이고, \"메모리 대역폭\"이라는 말은 아래 Shazeer 초록의 것이다"를 더함 | Kwon 외 2.2: "this phase severely underutilizes GPU computation and becomes memory-bound" — 대역폭이라는 말은 없다. Shazeer 초록: "the memory-bandwidth cost of repeatedly loading the large \"keys\" and \"values\" tensors". 근거의 요약이 원문보다 넓었다 | 고침 |
| `2-summary.md`:161 | 이해 | "캐시 없이 `Σ(64..64+s−1)` — 생성 256개면" → "캐시가 없으면 `Σ(64..64+s−1)`(s = 생성 토큰 수)이다 — 생성 256개면" | 식의 s 가 무엇인지 적혀 있지 않았다 | 고침 |
| `2-summary.md`:181 | 이해 | "(vLLM 문서 \"Metrics\", 2026-10-08 확인 — sources)" → "(…, 2026-10-08 확인)" | 글을 쓸 때의 작업 메모가 남은 것 — 읽는 사람에게 가리키는 곳이 없다 | 고침 |
| `2-summary.md`:258 | 이해 | "(2026-10-08 확인, 작업 폴더 sources.md #56)" → "(2026-10-08 확인)" | 위와 같다(`cs/README.md` 5절 — 진행 기록은 cs 밖에) | 고침 |
| `1-question.md`:5 (질문 1) | 질문정답 | "왜 … 디코드는 메모리 대역폭에 묶이나"의 "메모리 대역폭"은 vLLM 논문의 낱말(memory-bound)보다 좁다. 안: "메모리에 묶이나(memory-bound)" | 답은 바뀌지 않아 질문의 글은 그대로 두었다 | 제안 |
| `2-summary.md` "### 5. 캐시가 아끼는 일 (실험 C)" | 구조 | 캐시가 무엇을 아끼는지 보이는 실험이 크기 식 · MQA · 상한 뒤 맨 끝에 있다. 1절(프리필과 디코드) 바로 뒤가 읽는 차례에 맞다 | 절의 차례는 바꾸지 않는다 | 제안 |
| `2-summary.md`:149 ~ 158 | 사실 | 실험 C 의 시간과 "출력 동일" 줄을 다시 내지 못했다 | 글의 코드는 핵심 여섯 줄뿐이다. 투영 횟수 6112 · 49024 · 128 · 320 과 캐시 길이 127 · 319 는 계산으로 맞다. Java 21 의 `KvBudget` 도 돌리지 못했으나 실험 A · B 의 값은 Python 으로 다시 계산해 전부 같았다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 09-inference-serving-and-batching

본 것: `2-summary.md` 342줄 · `1-question.md` 19줄 · `3-answer.md` 88줄. 낡음은 문제 없음(vLLM 문서 "Metrics"의 오늘 글에도 선점 뒤 프리필 재시작 · `--swap-space` 제거 · 지표 이름 다섯 · `block_size="16"` 이 그대로 있다. Sarathi-Serve 초록은 arXiv 3판과 USENIX 쪽이 같고 글의 2.6배 · 3.7배와 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:74 | 사실 | "어떤 연산을 빼는지는 본문을 확인하지 않았다 [?]." → "빼는 것은 어텐션 연산이다 — 요청마다 처리한 토큰 수가 달라 입력 텐서의 모양이 제각각이므로 어텐션만 요청별로 따로 돌리고, 나머지 연산은 배칭한다(본문 §3 S2, 2026-12-23 확인)." | Orca 논문(USENIX 의 PDF) 1절: "non-batchable tensor operations whose input tensors have variable shapes depending on the number of processed tokens … selective batching splits the batch and processes each request individually for the Attention operation while applying batching to other operations of the Transformer model" · §3 S2 에도 같은 말 | 고침 |
| `3-answer.md`:55 | 질문정답 | "한 반복의 길이는 그 반복에서 처리하는 프리필 토큰 수에 비례한다." → "… 프리필 토큰 수가 많을수록 길다(모형: `5 + 0.02 × 프리필 토큰 + 0.1 × 디코드 수` ms)." | 정리 글의 비용 모형에는 고정비 5 ms 가 있어 비례가 아니다. 바로 다음 줄의 답("반복마다 드는 고정비가 쌓여")이 그 고정비에 기댄다 | 고침 |
| `2-summary.md`:256 | 질문정답 | 적용 2 의 지표 목록에 `vllm:request_prompt_tokens` 한 줄을 더함 | 정답 9 가 "확인"에 이 지표를 드는데 정리 글에는 없었다. vLLM 문서: "vllm:request_prompt_tokens (Histogram) - Histogram of input prompt token counts." | 고침 |
| `2-summary.md`:48 | 이해 | "반복 횟수는 출력 토큰 수 − 1이다" → "디코드 반복 횟수는 출력 토큰 수 − 1이다" | 요청 전체의 반복은 프리필까지 출력 토큰 수와 같다(바로 위 그림 #1 ~ #5) | 고침 |
| `2-summary.md`:191 | 이해 | "새 요청의 TTFT는" → "새 요청의 TTFT(첫 토큰까지 시간)는" | TTFT 가 풀이 없이 처음 나온다(뜻은 204줄에야 10편을 가리킨다) | 고침 |
| `2-summary.md`:206 | 이해 | goodput 정의 뒤에 "(SLO = 서비스 수준 목표 — 여기서는 TTFT·TPOT 지연 목표)"를 더함 | SLO 가 풀이 없이 처음 나온다. DistServe 1절: "given the application's TTFT and TPOT requirements … adhering to the SLO attainment goal (say, 90%)" | 고침 |
| `3-answer.md`:28 (정답 3) | 질문정답 | 정답 3 의 초당 6건 범위(364 ~ 382 tok/s · 711 ~ 763 tok/s · p99 746 ~ 1,343 ms · 평균 대기 147,156 ~ 166,350 ms)가 정리 글에는 없다(정리 글은 시드 1 의 출력과 "시드 2·3도 같은 모양"뿐). 안: 정리 글 108줄에 초당 6건의 범위를 더한다 | 시드 1 의 값은 그 범위 안이라 어긋나지는 않는다. 실험 기록의 값이라 워커가 옮겨 적지 않았다 | 제안 |
| `2-summary.md`:55 ~ 69 | 구조 | 2절 그림은 출력 N토큰 = 슬롯 N칸으로 그리고, 1절은 "디코드 반복 = 출력 − 1"로 센다. 안: 그림에 "칸 하나 = 반복 하나(프리필 포함)"를 한 줄 더한다 | 그림을 고치는 일이라 남긴다. 질문 2 와 정답 2 도 같은 그림을 쓴다 | 제안 |
| `2-summary.md`:77 ~ 106 | 사실 | 실험 [A](정적 · 연속 배칭 시뮬레이션)의 값을 다시 내지 못했다 | 글의 코드는 핵심 열 줄뿐이다. 도착 부하(초당 6건 × 평균 124토큰 ≈ 744 tok/s)와 출력의 크기는 맞는다. 실험 [B] 의 84.1% · 8개와 실험 [C] 의 여덟 값은 비용 모형으로 다시 계산해 같았다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 2 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 10-inference-latency-metrics

본 것: `2-summary.md` 250줄 · `1-question.md` 19줄 · `3-answer.md` 72줄. vLLM 쪽 사실은 문제 없음(문서 "Metrics"의 오늘 글이 TPOT 식 · 0 기록 · `vllm bench serve` 제외 · "tokenization begins" · 단조 시계 · speculative decoding 예를 그대로 적는다). Anthropic "Streaming messages"의 "cumulative"도 그대로다. OpenTelemetry 쪽이 10-08 뒤에 바뀌었다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:66 | 낡음 | `time_to_first_chunk` 의 정의 "클라이언트가 요청을 보낸 때부터 첫 청크를 받을 때까지" → "논리적 추론 작업의 시작(인증·첫 시도 전)부터 스트림의 첫 청크를 다 받을 때까지. 실패한 시도·재시도 대기도 포함" · 단위 "요청" → "요청(재시도를 묶은 작업 하나)" | 오늘의 `registry/metrics/gen_ai.client.inference.time_to_first_chunk.md`: "Time from the start of a logical inference operation to the first chunk in its streaming response." · `registry/README.md` 의 `gen_ai.response.time_to_first_chunk` 주: "measure the time from the start of the logical inference operation, before authentication and the first attempt, to when the first chunk is fully received by the client … SHOULD include authentication, failed attempts, and retry backoff." 2026-10-07 커밋의 글은 "measured from when the client issues the generation request to when the first chunk is received in the response stream"이었다 | 고침 |
| `2-summary.md`:64 | 낡음 | "규약 설명: 대기열·프리필에 쓴 시간을 보는 데 도움" → "규약의 주: 대기열 시간과 프리필 단계를 포함한다" | 오늘: "Includes queue time and the prefill phase." (10-07 커밋: "It helps measure the time spent in the queue and the prefill phase.") | 고침 |
| `2-summary.md`:69 ~ 70 | 낡음 | 출처 줄의 `gen-ai-metrics.md` → `server-inference.md` · `client-inference.md` · `registry/metrics/` 로, 확인 날짜를 2026-12-23 으로. 아래에 "OTel 쪽은 2026-10-08에 본 뒤로 바뀌었다 …" 한 줄을 더함 | `gh api …/contents/docs/gen-ai/gen-ai-metrics.md` 가 404. 그 파일의 마지막 커밋이 2026-12-16 "Generate registry pages per signal and split docs per operation (#797)" | 고침 |
| `2-summary.md`:141 | 낡음 | 버킷 경계 `[0.001, 0.005, …, 10.0]` · `[0.01, 0.025, …, 2.5]`(2026-10-08) → `[0.001, 0.0025, …, 10]` · `[0.001, 0.0025, …, 1]`(2026-12-23 — 앞의 값도 함께 적음) | 오늘: `[0.001, 0.0025, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10]` · `[0.001, 0.0025, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1]`. 10-07 커밋: `[0.001, 0.005, 0.01, 0.02, …, 7.5, 10.0]` · `[0.01, 0.025, 0.05, 0.075, …, 1.0, 2.5]` | 고침 |
| `2-summary.md`:165 ~ 166 | 낡음 | "OTel은 \"응답 스트림에서 받은 첫 청크\"까지로만 정의한다 … 첫 글자까지를 재려면 OTel 이름과 섞지 말고 별도 이름으로" → 청크의 새 정의(새 출력을 실은 이벤트만 — 빈 시작 이벤트 · 사용량 · keep-alive 는 아님)로 `message_start` 는 첫 청크가 아니고 글자 응답이면 첫 `content_block_delta` 가 첫 청크라는 것 · 시작점이 논리적 작업의 시작이라 `sentNs` 가 시도 한 번의 시각이면 따로 이름 지으라는 것 | `registry/README.md` 주 38: "A chunk is a decoded provider stream event carrying new, non-empty output: text, refusals, reasoning (including opaque payloads), audio, images, or tool-call names or arguments. Instrumentations MUST NOT treat empty start events or events carrying only usage, roles, IDs, signatures, keep-alives, progress/status updates, or end markers as chunks." — 앞의 권고(첫 글자는 OTel 이름과 따로)가 이제는 거꾸로다 | 고침 |
| `2-summary.md`:246 | 낡음 | 근거 목록의 주소 `…/docs/gen-ai/gen-ai-metrics.md` → `…/docs/gen-ai/server-inference.md`, "2026-12-16부터 … 지표별 쪽에 있다"를 더함 | 위 69줄과 같다. 오늘의 `server-inference.md` 에 지표 셋(`request.duration` · `time_per_output_token` · `time_to_first_token`)이 있다 | 고침 |
| `2-summary.md`:247 | 낡음 | client-inference 줄에 "2026-12-23 다시 확인"과 "청크의 뜻과 재는 구간은 `registry/README.md`의 이 속성 주에 있다"를 더함 | 오늘의 `client-inference.md` 는 지표의 표만 두고 정의는 registry 로 보낸다 | 고침 |
| `3-answer.md`:40 | 낡음 | 정답 5 의 표: "서버(규약 설명: 대기열·프리필 시간을 보는 지표)" → "서버(규약의 주: 대기열 시간과 프리필 단계를 포함)" | 위 64줄과 같다 | 고침 |
| `3-answer.md`:41 | 낡음 | 정답 5 의 표: "클라이언트가 요청을 보낸 때 / 첫 청크를 받은 때" → "클라이언트에서 논리적 추론 작업을 시작한 때(인증·첫 시도 전 — 재시도 포함) / 첫 청크를 다 받은 때" | 위 66줄과 같다. 질문 5 의 답("사용자 체감에 가장 가까운 것은 클라이언트 쪽")은 그대로다 | 고침 |
| `3-answer.md`:44 | 낡음 | "이름이 바뀔 수 있다(2026-10-08 확인)" → "이름·정의가 바뀔 수 있다(2026-12-23 확인 — 실제로 2026-10-08 뒤에 클라이언트 쪽 시작점의 정의가 바뀌었다)" | 오늘도 상태는 Development 다(`server-inference.md` · `client-inference.md` 머리) | 고침 |
| `2-summary.md`:24 | 이해 | "챗봇 SLO를" → "챗봇 SLO(서비스 수준 목표)를" | SLO 가 풀이 없이 처음 나온다 | 고침 |
| `2-summary.md` 2절의 표 | 구조 | 표 하나에 vLLM(10-08 확인 · 그대로)과 OTel(12-23 에 다시 확인 · 바뀜) 두 출처가 섞여 있다. 안: 출처마다 표를 나누고 확인 날짜를 표마다 단다 | 표를 다시 짜는 일이라 남긴다 | 제안 |
| `2-summary.md`:151 ~ 159 (`StreamTiming`) | 구조 | `sentNs` 가 시도 한 번의 보낸 시각인지 재시도를 묶은 작업의 시작인지 이름으로 드러나지 않는다. 안: `operationStartNs` · `attemptSentNs` 둘로 나눈다 | 코드 예를 바꾸는 일이고 실험 코드(`t0`)와 맞물려 남긴다 — 본문 166줄에 말로 적었다 | 제안 |
| `2-summary.md`:102 ~ 130 | 사실 | 모형 SSE 서버 실험(Java 21)을 다시 돌리지 못했다 | 이 PC 의 Java 는 8 이다. 출력의 TPOT 여덟 값 · ITL 평균 · 간격 435개 · 멈칫 5개(1.1%) · 17.98 ↔ 23.97 · 차이 약 145 ms 는 출력의 다른 칸에서 다시 계산해 같았다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 10 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 묶음 02 의 합과 다음 묶음이 알아야 할 것

합: 본 줄 1,858 · 사실 2 · 질문정답 2 · 낡음 17 · 이해 14 · 문장 5 · 제안 11 · 확인하지 못함 6. 질문의 글은 다섯 주제 모두 그대로다. 검사: 검사기 테스트 301 · 동기화 테스트 35 통과 · `check_notes.py --all` 869 PASS / 0 FAIL · 생성 문서 같음.

- **OpenTelemetry GenAI 규약이 2026-12-16 에 다시 짜였다**: `gen-ai-metrics.md` 가 없어지고 작업별 쪽(`server-inference.md` · `client-inference.md` …)과 `registry/` 로 나뉘었다. 지표 이름은 그대로이나 버킷 경계 · 클라이언트 첫 청크의 시작점 · 청크의 뜻이 바뀌었다. 이 영역의 `13-model-routing-and-fallback` · `23-llm-observability-and-cost` 가 같은 저장소와 옛 파일을 가리킨다 — 그 묶음에서 오늘의 글로 다시 대조한다.
- **Anthropic API 버전 `2026-10-21`**: `temperature` · `top_p` · `top_k` 가 없어졌고(보내면 모든 모델에서 400), 레퍼런스 "Create a Message"는 새 버전의 매개변수만 싣는다. 뒤 주제(11 의 클라이언트 계약 · 14 의 구조화 출력 · 12 의 캐시 등)의 요청 예와 "(2026-10-08 확인)" 문장은 "API versions" · 이주 안내와 함께 대조한다.
- 되풀이된 꼴: "(2026-10-08 확인)"이 붙은 외부 문서의 요약 · 정리 글에 남은 작업 메모("sources" · "작업 폴더 sources.md #…") · 정답에만 있는 지표 이름이나 수 · 풀이 없이 처음 나오는 약어(TTFT · SLO · HBM) · 근거의 한 줄 요약이 다른 출처의 낱말을 빌려 쓴 것(memory-bound ↔ 메모리 대역폭).
- 실험의 스크립트는 저장소에 핵심만 실려 있어 난수에 기대는 출력은 다시 내지 못한다 — 식 · 산술 모형으로 계산되는 값만 다시 계산했다.
