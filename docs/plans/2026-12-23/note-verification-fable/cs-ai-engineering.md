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

## 묶음 03 (2026-12-23) — 11 ~ 15

대조한 출처(모두 2026-12-23 에 받음 — 받아 둔 원문은 저장소에 싣지 않았다):

| 출처 | 대조한 것 |
|---|---|
| Anthropic 문서(`.md`) "Errors" · "Rate limits" · "Streaming messages" · "Stop reasons and fallback" · "Context windows" · "Refusals and fallback" | 상태 코드와 오류 type · `x-should-retry` · SDK 재시도(2회 · 대상 상태) · "Long requests" · 지출 상한 429 · 토큰 버킷 · 60 RPM · ramp limit · `ping` · 스트림 안 `overloaded_error` · usage 누적 · Error recovery(4.5 이하 / 4.6 이후 · Resumable Messages) · stop_reason 값 아홉 · `model_context_window_exceeded` |
| Anthropic 문서(`.md`) "Prompt caching" | 순서 · 누적 해시 · 중단점에만 쓰기 · lookback 20 · 100 percent identical · 최소 길이 표(512 ~ 4,096) · 5분 · 1시간 · 요청 시작부터 · 1.25배 · 2배 · 0.1배(각주의 0.05배 · 0.025배) · 워크스페이스 격리 · 사용량 필드의 합 |
| Anthropic 문서(`.md`) "Structured outputs" · "schema rules" · "later models" · "Handling output that never matches a schema" · "troubleshooting" · "SDK helpers" · "Strict tool use" · "Handle tool calls" | 보장의 문장(Claude 5.5 이하 / 뒤 모델) · 미지원 키워드 · `minLength` · `maxLength` · 복잡도 상한 · 문법 컴파일과 캐시 · `schema_enforcement_failed` · 거부(200 · 과금) · enum 대소문자 · SDK 변환 · strict 의 보장 조건 · `tool_result` 의 자리 · `is_error` |
| OpenAI 문서(`.md`) "Rate limits" · "Error codes" · "Streaming API responses" · "Create chat completion" · "Advanced usage" · "Prompt caching" · "Structured Outputs" · "Function calling" | 429 · 503 의 code · `Retry-After` · `retry-after-ms` · "can count toward your per-minute limit" · SDK 재시도를 끄라는 안내 · 의미 이벤트 이름 · `include_usage` 청크 · `finish_reason` 값 · KV 텐서 · 1,024 · 1.25배 · 2.5배 · 0.1배 · 0.05배 · 1.35배 대 2배 · `30m` · `12h` · `prompt_cache_retention` · 128 단위 내림 · JSON mode 와의 차이 · 지원 속성 · 첫 요청 지연 · strict 권장 · `call_id` |
| Gemini API "Troubleshooting" · "Rate limits" | 429 · 503 백오프 · 400 · 402 · 403 재시도 금지 · Python SDK 최대 4회 · 프로젝트 단위 |
| WHATWG HTML 9.2 · JSON Schema 2020-12 Core · Validation · json-schema.org "Specification" | 9.2.4 `Last-Event-ID` · Core 10.3.2.3 · Validation 6.1.1 · 6.1.2 · 6.2 · 6.3.1 · 6.5.3 · "The current version is 2020-12" |
| arXiv 초록 쪽 2305.05176 · 2406.18665 · 2302.04761 · 2411.05276(초록 · PDF) · 2005.11401(PDF) · 2004.04906(묶음 01 에서 받은 PDF) · ACL Anthology 2024.tacl-1.9 | FrugalGPT("two orders of magnitude" · 98%) · RouteLLM("over 2 times" · 날짜) · Toolformer 초록 · GPT Semantic Cache(0.8 · TTL · hnswlib-node · 68.8% · 61.6 ~ 68.8% · 표 1 의 310 / 335 · 92.5 ~ 97.3%) · Lewis 외 초록 · 서론 · 4.1절(11.8%) · DPR 초록(9 ~ 19%) · 식 (1) |
| Anthropic "Contextual Retrieval" · "A postmortem of three recent issues"(묶음 02 에서 받은 것) | 2024-09-19 · "no more than a few hundred tokens" · 5.7% → 3.7% → 2.9% · top-20 · 08-05 의 0.8% · 08-29 · 08-31 의 16% · sticky |
| OpenTelemetry `semantic-conventions-genai` 저장소(`gh api` — 묶음 02 에서 받은 `registry/README.md` 와 지표 쪽) | `gen_ai.request.model` · `gen_ai.response.model` 의 정의 · 상태 Development · `gen-ai-metrics.md` 가 404 |

다시 계산한 것(계산 스크립트는 저장소에 싣지 않았다): 11 의 실험 [2b] 간격이 Full Jitter 상한(500 · 1,000 · 2,000 · 4,000 ms) 안인지 · [5] 의 236 × 3 = 708 · 12 의 실험 [1](쓰기 300,100 · 읽기 297,000 · 1.2459배 · 0.126배) · 실험 [2] 의 임계값 다섯 × 테넌트 키 유무의 옳은 적중 · 오적중 · 놓침 열 줄(출력의 유사도에서 다시 셈) · 13 의 캐스케이드 식 · 실험 [B] 의 집계(693 + 276 + 31 · 658 + 310 + 32 · 장애 중 실패 35 = 10 + 5 × 5 · 닫힘 639) · 15 의 543 / 71 · 실험 2 의 두 정규식(Python `re` 로 같은 결과). Java 21 코드와 난수 · 합성 말뭉치에 기대는 출력은 다시 돌리지 못해 읽어서 대조했다.

### 11-llm-api-client-contract

본 것: `2-summary.md` 344줄 · `1-question.md` 19줄 · `3-answer.md` 91줄. 질문과 정답은 문제 없음(열 질문이 정리 글로 풀리고 실험의 수가 같다). 명세의 절 번호(RFC 9110 10.2.3 · RFC 6585 4절 · WHATWG 9.2.4)와 Anthropic 쪽 사실(지출 상한 429 · 이어 쓰기의 4.5 이하 / 4.6 이후 · `model_context_window_exceeded` · 10분 넘는 요청)은 오늘의 글과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:82 ~ 84 | 낡음 | 중단 사유 절에 "2026-12-23 다시 확인" 세 줄을 더함: `server_timeout`(베타 — Resumable Messages 를 켠 요청에서만 · 잘림으로 취급) · `schema_enforcement_failed`(Claude 5.5 보다 뒤 모델 · 응답을 버리고 도구 호출도 실행하지 않음) | <https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons> 의 Quick reference 표: "`server_timeout` (beta) … Treat the response as truncated." · "`schema_enforcement_failed` … On models later than Claude 5.5, the output never matched your schema. Discard the response, and don't run its tool calls." | 고침 |
| `2-summary.md`:121 | 낡음 | Anthropic 줄 아래에 한 줄을 더함: `x-should-retry` 헤더를 따르라 — 500 이어도 `false` 면 재시도하지 않음 · 한도 아래에서도 급증으로 429(ramp limit) · SDK 는 스트림 안 오류를 재시도하지 않음 | <https://platform.claude.com/docs/en/api/errors>: "500 - `api_error` … Don't retry if the response's `x-should-retry` header is `false`" · "The SDK doesn't retry an error in a stream." · "Without the SDK, follow `x-should-retry` and `retry-after` in your own code" · "A sharp increase in usage can also cause a 429 even while you're under your rate limits; see Ramp limits" | 고침 |
| `2-summary.md`:122 ~ 123 | 낡음 | OpenAI 줄: "Retry-After는 최솟값으로 취급하고 작은 무작위 지연을 더하라고 한다. \"실패한 요청도 분당 한도에 포함된다\". 한도 계산은 `max_tokens`와 글자 수 기반 추정 토큰 중 큰 값이다." → "Retry-After가 있으면 적어도 그만큼 기다리고, 없으면 간격을 늘리면서 작은 무작위 지연을 더하라 · 실패한 요청도 분당 한도에 들어갈 수 있다 · 출력 토큰 한도를 너무 크게 잡으면 한도 오류가 날 수 있다" + 앞의 계산식이 오늘의 문서에 없다는 것과 `retry-after-ms` 를 먼저 보라는 한 줄 | <https://developers.openai.com/api/docs/guides/rate-limits>: "Each unsuccessful request can count toward your per-minute limit." · "If a temporary error has no valid retry delay, increase the delay between retries and add a small random delay." · "An output limit that's too high can cause rate limit errors." · "prefer a valid `retry-after-ms` in milliseconds, then `Retry-After`" · "Error codes": "If a Retry-After header is present, wait at least as long as it specifies" | 고침 |
| `2-summary.md`:135 ~ 137 | 낡음 | 6절에 "2026-12-23 다시 확인" 세 줄을 더함: Claude 5.5 보다 뒤 모델의 구조화 출력 · strict 도구 스트림이 끊기면 이어 쓰지 말고 버린 뒤 다시 보냄 · Resumable Messages(베타)의 재개 토큰 | <https://platform.claude.com/docs/en/build-with-claude/streaming> "Error recovery": "If a stream with structured outputs or strict tools is interrupted on a model later than Claude 5.5, don't continue from the partial output. Discard it and send the request again." · "If the `message_delta` event has a resumption token, resume the stream." | 고침 |
| `2-summary.md`:12 · 205 · 307 · 323 | 낡음 | "실패 요청도 (분당) 한도를 먹는다 / 들어간다" → "먹을 수 있다 / 들어갈 수 있다"(네 곳 — 장애 4 의 제목은 그대로) | 위 OpenAI 문장 "can count toward" | 고침 |
| `2-summary.md`:262 | 낡음 | "OpenAI는 한도 계산에 max_tokens를 쓴다" → "OpenAI 문서: 출력 한도가 너무 크면 한도 오류가 날 수 있다" | 위와 같은 문장 | 고침 |
| `2-summary.md`:344 | 낡음 | 근거 "Errors" 줄의 "500은 백오프 재시도 권장" → "`x-should-retry`가 `false`면 재시도하지 않음(없으면 백오프와 재시도 상한)" · "SDK 기본 2회 재시도(스트림 안 오류는 재시도하지 않음)" | 위 Anthropic "Errors" | 고침 |
| `2-summary.md`:348 | 낡음 | 근거 OpenAI "Rate limits" 줄의 "Retry-After 최솟값 + 지터 · 실패 요청도 한도 포함 · `max_tokens` 기반 한도 계산" → 오늘의 세 문장에 맞춤 · "SDK 자동 재시도(2회 = 시도 3번)" | "Two retries allow up to three attempts, including the original request." | 고침 |
| `3-answer.md`:68 ~ 69 | 낡음 | 정답 7: "OpenAI 문서는 최솟값으로 취급하고 작은 무작위 지연을 더하라고 한다"를 두 줄로 나눔 — 있음: 그 시간 이상(실험 클라이언트는 여기에 지터를 더함) · 없음: OpenAI 문서도 간격을 늘리며 작은 무작위 지연 | 위 OpenAI 문장. 질문 7 의 답(세 경우의 처리)은 그대로다 | 고침 |
| `3-answer.md`:77 | 낡음 | 정답 8 의 따옴표 "unsuccessful requests contribute to your per-minute limit" → "Each unsuccessful request can count toward your per-minute limit"(2026-12-23 확인) · "한도를 먹으므로" → "한도에 들어갈 수 있으므로" | 위 OpenAI 문장 — 따옴표로 옮긴 문장이 그 사이 바뀌었다 | 고침 |
| `2-summary.md`:120 | 이해 | "RPM·ITPM·OTPM 중 하나를 넘으면 429와 `retry-after`." → "RPM·ITPM·OTPM(분당 요청 수·입력 토큰 수·출력 토큰 수) 중 하나를 넘으면 429가 오고, `retry-after`가 있으면 그 초만큼 기다린다." | 약어 셋이 풀이 없이 나온다. "Rate limits": "requests per minute (RPM), input tokens per minute (ITPM), and output tokens per minute (OTPM) … When the response has a `retry-after` header, wait that many seconds" | 고침 |
| `2-summary.md` 3절의 표 | 구조 | 중단 사유 표에 `server_timeout` · `schema_enforcement_failed` 두 행을 더하고 Anthropic 칸의 확인 날짜를 표에 다는 안 | 표를 다시 짜는 일이라 남긴다 — 이번에는 표 아래에 세 줄로 적었다 | 제안 |
| `2-summary.md`:164 (실험 코드의 `retryable`) | 구조 | 재시도 판정에 `x-should-retry` 를 먼저 보는 줄을 더하는 안 | 실험 코드(그때의 판으로 돌린 것)를 바꾸는 일이라 남긴다 | 제안 |
| `2-summary.md`:79 | 낡음 | "Chat Completions `finish_reason: \"stop\"` + `message.refusal`"이라는 거부 예를 오늘의 "Structured Outputs" 가이드에서 찾지 못했다 | 오늘의 가이드는 Responses 의 예(`status: "completed"` + `refusal` 항목)만 싣는다. `message.refusal` 필드 자체는 Chat Completions 레퍼런스에 있다("The refusal message generated by the model") — 10-08 의 기록으로 두었다 | 확인하지 못함 |
| `2-summary.md`:176 ~ 200 | 사실 | 모형 서버 실험(Java 21)을 다시 돌리지 못했다 | 이 PC 의 Java 는 8 이다. 분류 · 토큰 수 · [2b] 의 간격 · [5] 의 합은 출력과 코드에서 다시 계산해 맞았다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 10 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### 12-prompt-and-semantic-caching

본 것: `2-summary.md` 282줄 · `1-question.md` 18줄 · `3-answer.md` 65줄. 질문과 정답은 문제 없음. Anthropic 쪽 사실(누적 해시 · lookback 20 · 최소 길이 · TTL 의 시작점 · 단가 배수 · 격리)과 GPT Semantic Cache 논문의 수(0.8 · 68.8% · 310 / 335 = 92.5%)는 오늘의 글 · PDF 와 같다. 실험 [1] 의 수와 실험 [2] 의 집계 열 줄은 다시 계산해 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:66 | 낡음 | 표 OpenAI 칸 "`prompt_cache_options.ttl` 30분(유일한 값이자 기본)" → "기본 `30m`(최소 수명 30분)" | <https://developers.openai.com/api/docs/guides/prompt-caching> "Cache lifetime" 표: `"30m"` (default) 30 minutes 1.25× · `"12h"` 12 hours 2.5× | 고침 |
| `2-summary.md`:67 | 낡음 | "GPT-5.6 이후는 `30m` 하나뿐" → "GPT-5.6 이후는 Responses API에서 `12h`(최소 수명 12시간)" | 같은 표 · 모델 차이 표: "`\"30m\"` (default), or `\"12h\"` in the Responses API" | 고침 |
| `2-summary.md`:68 | 낡음 | 쓰기 단가 "기본 입력의 1.25배(GPT-5.6 이전 모델은 쓰기 추가 요금 없음)" → "1.25배(`30m`), 2.5배(`12h`). GPT-5.6 이전 모델은 쓰기 추가 요금 없음" | "In the Responses API, you can choose a 12-hour minimum lifetime at a write rate of 2.5× ordinary input." | 고침 |
| `2-summary.md`:75 | 낡음 | 표 아래에 "2026-12-23 다시 확인" 한 줄을 더함: `12h`(쓰기 2.5배)는 10-08 의 문서에 없던 값 · 문서는 "최소 수명"이라 부름 · 읽기 단가는 두 수명에서 같음 · Anthropic 칸은 그대로 | "These are total write rates, not surcharges on top of ordinary input. Cache-read rates are the same for both lifetimes." | 고침 |
| `2-summary.md`:256 | 낡음 | 장애 5 의 대처 "긴 TTL(1시간·24h 보존)" → "긴 TTL(Anthropic 1시간, OpenAI `12h`·이전 모델의 `24h` 보존)" | 위와 같다 | 고침 |
| `2-summary.md`:279 | 낡음 | 근거 줄 "`prompt_cache_options.ttl` 30m(GPT-5.6 이후)" → "30m·12h(… 12h와 그 쓰기 2.5배는 2026-12-23 다시 확인 때 더해져 있었다)" | 위와 같다 | 고침 |
| `2-summary.md`:116 | 이해 | "HNSW(hnswlib-node)로" → "HNSW(그래프로 가까운 벡터를 빠르게 찾는 근사 최근접 색인 — 16, 구현은 hnswlib-node)로" | HNSW 가 풀이 없이 처음 나온다. 논문 2.5절: "implemented via hnswlib-node, to perform efficient similarity searches" | 고침 |
| `2-summary.md`:160 | 이해 | "HNSW 같은 ANN을 쓴다" → "HNSW 같은 ANN(근사 최근접 탐색)을 쓴다" | ANN 이 풀이 없이 나온다 | 고침 |
| `2-summary.md` "### 3. 수명과 값 — 제공자마다 다르다 (2026-10-08 확인)" | 구조 | 제목에 확인 날짜가 들어 있어 다시 확인할 때마다 제목과 본문이 어긋난다(07 의 3절과 같은 꼴). 안: 날짜를 본문 첫 줄로 내린다 | 제목은 바꾸지 않는다 — 표 아래에 다시 확인한 날을 적었다 | 제안 |
| `2-summary.md` 2절 | 구조 | Anthropic 문서에 자동 캐싱(`cache_control` 을 요청 맨 위에 두면 마지막 블록에 중단점이 놓임)이 있다. 2절은 명시 중단점만 다룬다. 안: 2절 끝에 한 문단 | 새 내용을 더하는 일이라 남긴다. 오늘의 문서: "Automatic caching uses the same underlying caching infrastructure. Pricing, minimum token thresholds, context ordering requirements, and the 20-block lookback window all apply the same" | 제안 |
| `2-summary.md`:130 ~ 149 | 사실 | 실험 [2] 의 유사도 여덟 값(0.64 · 0.29 · 0.82 · 0.84 · 0.86 · 0.86 · 0.44 · 1.00)을 다시 내지 못했다 | 문자 2-gram 을 세는 법을 일곱 가지로 바꿔 봤으나 값이 같지 않았다(공백 포함 0.67 · 0.35 · 0.80 · 0.83 · 0.88 · 0.86 · 0.45 · 1.00). 일곱 가지 모두에서 차례는 글과 같다(주문 1002 > 비밀번호 > 불가능 > 환불 가능 > 주문 취소) — 관찰 1 은 성립한다 | 확인하지 못함 |
| `2-summary.md`:205 ~ 208 | 사실 | 파티션 해시 실험(Java 21)을 다시 돌리지 못했다 | 이 PC 의 Java 는 8 이다. 정규식 `\d{3,}` 와 ids 칸은 읽어서 출력 네 줄과 맞는 것을 봤다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 6 · 이해 2 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### 13-model-routing-and-fallback

본 것: `2-summary.md` 304줄 · `1-question.md` 18줄 · `3-answer.md` 71줄. 질문과 정답은 문제 없음. 논문 둘의 초록 · 날짜, Anthropic 사후 분석의 수(0.8% · 08-29 · 16% · sticky), 캐스케이드 식, 실험 [A] · [B] 의 집계는 출처 · 다시 계산한 값과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:88 | 낡음 | "Anthropic Structured outputs 문서는 숫자 범위(`minimum`·`maximum`)·문자열 길이 제약을 지원하지 않는다고 적는다" → "Anthropic 문서(\"Structured outputs schema rules\")는 숫자 범위(`minimum`·`maximum`·`multipleOf`)를 지원하지 않는다고 적고, 문자열 길이(`minLength`·`maxLength`)는 받되 강제하지 않는다고 적는다" | <https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules>: "Numerical constraints (such as `minimum`, `maximum`, `multipleOf`)"(Unsupported features) · "The API accepts `minLength` and `maxLength` but doesn't enforce them, so check string lengths in your own code." | 고침 |
| `2-summary.md`:116 | 낡음 | Anthropic SDK 의 재시도 대상 "연결 오류·429·5xx" → "연결 오류·타임아웃·408·409·429·5xx(`x-should-retry` 헤더가 있으면 그 값을 따른다)" · OpenAI "SDK 재시도를 끄거나 한도에 합산하라" → "워커가 재시도를 관리하면 두 층이 곱해지지 않게 SDK 재시도를 끄라 — 워커 시도 3번에 시도마다 SDK 재시도 2회(시도 3번)면 3 × 3 = 9번"(출처 대조 때 바로잡음 — 처음 고친 글은 "워커 3번 × SDK 재시도 2회"라 3 × 2 로 읽혔다) | Anthropic "Errors": "the SDK retries connection errors, timeouts, and the statuses 408, 409, 429, and 500 and above" · OpenAI "Rate limits": "If your worker manages retries, disable SDK retries so the two layers don't multiply attempts. For example, three attempts in a worker with two SDK retries each can send nine requests." | 고침 |
| `2-summary.md`:174 | 낡음 | "(상태 Development, 2026-10-08 확인)" → "(상태 Development, 2026-12-23 다시 확인 — 속성 정의는 `registry/README.md`로 옮겨졌다)" | 오늘의 `docs/gen-ai/registry/README.md` 에 두 속성이 Development 로 있다. `gen-ai-metrics.md` 는 `gh api` 로 404 | 고침 |
| `2-summary.md`:218 | 낡음 | 거부 줄 끝에 한 문장을 더함: 거부는 HTTP 200 이라 오류 처리와 자동 재시도에 걸리지 않음 · 폴백은 서버 쪽(요청의 `fallbacks`)이나 클라이언트 쪽에서 | <https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback>: "The HTTP status is still 200, so error handlers and automatic retries don't catch it." · "Stop reasons and fallback": "Retry refused requests on a fallback model, server-side or in your client." | 고침 |
| `2-summary.md`:248 | 낡음 | "실패 요청도 한도를 먹는다" → "먹을 수 있다" | 11 의 OpenAI 문장과 같다 | 고침 |
| `2-summary.md`:296 ~ 297 | 낡음 | 근거 머리 "문서(모두 2026-10-08 확인)" → "(2026-10-08 확인, 2026-12-23 다시 확인)" · OpenAI 줄 "SDK 재시도를 끄거나 한도에 포함" → "재시도를 직접 관리하면 SDK 재시도를 끔(워커 시도 3번 × SDK 시도 3번(재시도 2회) = 9번)"(출처 대조 때 곱셈의 낱말을 바로잡음) | 위와 같다 | 고침 |
| `2-summary.md`:298 | 낡음 | Anthropic "Errors" 줄 "(연결 오류·429·5xx)" → "(연결 오류·타임아웃·408·409·429·5xx, `x-should-retry` 우선)" | 위와 같다 | 고침 |
| `2-summary.md`:300 | 낡음 | Anthropic "Structured outputs"(숫자·문자열 제약 미지원) → "Structured outputs schema rules"(숫자 제약 미지원, 문자열 길이는 받되 강제하지 않음)과 새 주소 · "Refusals and fallback" 주소를 더함 | 위 88 · 218줄과 같다 | 고침 |
| `2-summary.md`:301 | 낡음 | OTel 근거의 주소 `…/gen-ai-metrics.md` → `…/registry/README.md`, "2026-12-16부터 `gen-ai-metrics.md`는 없고 속성·지표 정의가 `registry/` 아래에 있다" | 묶음 02 의 10 에서 확인한 것과 같다(2026-12-16 커밋 "Generate registry pages per signal and split docs per operation (#797)") | 고침 |
| `2-summary.md`:14 · 294 | 이해 | "요금 차이가 두 자릿수 크기(order of magnitude 둘, 약 100배)까지" → "요금이 자릿수 둘만큼(two orders of magnitude — 약 100배)까지 차이" | "두 자릿수"는 10 ~ 99 로 읽힌다. FrugalGPT 초록: "fees that can differ by two orders of magnitude" | 고침 |
| `3-answer.md`:8 | 이해 | 정답 1 의 같은 낱말 | 위와 같다 | 고침 |
| `2-summary.md`:89 | 이해 | 표 아래에 "*TTFT*: 첫 토큰까지 걸리는 시간(10)" 한 줄을 더함 | TTFT 가 3절의 표와 정답 4 에 풀이 없이 나온다 | 고침 |
| `2-summary.md`:203 (코드 주석) | 구조 | 주석 "429·400·거부는 세지 않음(§4)"과 §4 표의 "429 일시 한도 — 따로 센다"의 말을 맞추는 안(주석을 "429는 따로, 400·거부는 세지 않음"으로) | 코드 예의 글이라 남긴다 — 뜻은 어긋나지 않는다(서킷 실패로는 세지 않는다) | 제안 |
| `1-question.md`:8 (질문 4) | 질문정답 | 질문에 "(2026-10-08 문서 기준)"이 들어 있다. 답(숫자 범위는 Anthropic 미지원 · OpenAI 지원)은 오늘도 같다. 안: 날짜를 질문에서 빼고 정답에 둔다 | 질문의 글은 틀리지 않아 그대로 두었다 | 제안 |
| `2-summary.md`:149 ~ 164 | 사실 | 실험 [B] 의 시드별 파싱 실패율(10.3% · 4.7% · 9.7%)을 다시 내지 못했다 | 저장소에는 코드의 핵심만 있다. A 호출 수 · 장애 중 실패 35 · 상태 전이 열세 개 · 모델별 집계의 합은 서킷 규칙으로 다시 계산해 같았다 | 확인하지 못함 |

문장 다듬기: 1줄(그림 두 줄). 110 ~ 111줄: "게이트웨이 재시도 2회 시도 / 앱 재시도 3회 시도" → "게이트웨이 2회 시도 / 앱 3회 시도"(바로 아래 줄의 "3 × 3 × 2"와 같은 낱말로).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 9 · 이해 3 · 문장 1 · 구조 제안 2 · 확인하지 못함 1.

### 14-structured-output-and-tool-calling

본 것: `2-summary.md` 266줄 · `1-question.md` 19줄 · `3-answer.md` 86줄. 질문과 정답은 문제 없음. JSON Schema 의 절 번호 넷 · OpenAI 쪽 사실(JSON mode 와의 차이 · 지원 속성 · 모든 필드 required · 첫 요청 지연의 두 문구 · strict 권장) · `tool_result` 의 자리 · Toolformer 초록은 오늘의 글과 같다. Anthropic 구조화 출력 문서가 10-08 뒤에 여러 쪽으로 나뉘고 모델 세대별로 보장이 갈렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:74 ~ 79 | 낡음 | 3절 표 아래에 "2026-12-23 다시 확인" 여섯 줄을 더함: Claude 5.5 이하는 표 그대로(스키마 준수 보장) · 그 뒤 모델은 출력이 끝내 안 맞을 수 있고 200 + `schema_enforcement_failed`(버림 · 도구 호출 실행 안 함 · 과금) · JSON 은 `end_turn` 일 때만 파싱하고 도구는 `tool_use` 일 때만 실행 · 없는 값을 지어낼 수 있어 필수 + `null` · 스트림이 큰 조각으로 오고 `ping` 이 30초까지 벌어짐 | <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>: "On Claude 5.5 and earlier models, structured outputs guarantee schema-compliant responses … On models later than Claude 5.5, output might never match your schema" · "Parse JSON output only when the stop reason is `end_turn`." · "…/output-that-never-matches": "The response has a 200 status code and `stop_reason: \"schema_enforcement_failed\"` … `content` can be empty" · "Discard the response. Don't run its tool calls" · "…/later-models": "Claude might make up a value. If your input might lack one, keep the property required and allow `null`." · "They can be 30 seconds apart, so set idle timeouts higher than that." · "You're billed for a response that stops with `schema_enforcement_failed`" | 고침 |
| `2-summary.md`:69 | 낡음 | 표 Anthropic 칸 "숫자 범위(…)·문자열 길이·재귀 스키마 미지원 → 쓰면 400" → "숫자 범위(…)·재귀 스키마 미지원 → 쓰면 400. 문자열 길이(`minLength`·`maxLength`)는 받되 강제하지 않음" | "…/schema-rules" Unsupported features: "These features return a 400 error with details: Recursive schemas that use `$defs` or `definitions` … Numerical constraints" · "The API accepts `minLength` and `maxLength` but doesn't enforce them" | 고침 |
| `2-summary.md`:70 | 낡음 | 표 enum 칸에 모델 세대를 나눔: "Claude 5.5 이하 모델: … 보장하지 않음. 그 뒤 모델: 스키마와 정확히 일치" | "On Claude 5.5 and earlier models, an `enum` or `const` value can also come back with different capitalization, with no error." · "…/later-models": "`enum` and `const` values match your schema exactly." | 고침 |
| `2-summary.md`:38 | 낡음 | strict 도구의 보장에 조건을 더함: "중단 사유가 `tool_use`일 때" | "Strict tool use": "**Guarantees when the stop reason is `tool_use`:** Tool `input` strictly follows the `input_schema` · Tool `name` is always valid" | 고침 |
| `2-summary.md`:53 | 낡음 | "\"grammar-constrained sampling\" … 로 바꿔 쓴다고 적는다" → "적었다(2026-10-08 확인 — 2026-12-23의 문서는 \"스키마를 문법으로 컴파일한다\"고만 적고 앞의 말은 쓰지 않는다)" | 오늘의 구조화 출력 쪽 여섯과 "Strict tool use"에 "sampling" · "decoding"이라는 낱말이 없다. "…/schema-rules": "Structured outputs work by compiling your JSON schemas into a grammar." | 고침 |
| `2-summary.md`:56 | 낡음 | 문법 컴파일 머리 줄에 "2026-12-23 다시 확인 · 아래 Anthropic 세 줄은 Claude 5.5 이하 모델의 동작"을 더함 | "…/schema-rules" "Grammar compilation and caching": "This section describes Claude 5.5 and earlier models." · 상한 표 위: "The following limits apply to Claude 5.5 and earlier models." | 고침 |
| `2-summary.md`:58 | 낡음 | "이름·설명만 바꾸면 유지된다" → "설명(`description`) 필드만 바꾸면 유지된다" | "Changing the JSON schema structure invalidates the grammar cache. When a request uses both structured outputs and tool use, changing its set of tools does too. Changing only `description` fields doesn't." — 오늘의 글에 이름은 없다 | 고침 |
| `2-summary.md`:60 | 낡음 | 뒤 모델의 컴파일 한 줄을 더함: 스키마를 바꾸면(설명 포함) 다시 컴파일 · 같은 스키마로도 다시 일어날 수 있음 · 429 `schema_compilation_rate_limit_exceeded` · 529 · 명시 상한은 strict 도구 256개 | "…/later-models" "Schema compilation": "It happens after any change to the schema, including a `description`, and it can happen again with the same schema." · "On later models, the only complexity limits are 256 strict tools per request and the additional internal limits." | 고침 |
| `2-summary.md`:80 | 낡음 | "Anthropic SDK 도우미는 …" → "Anthropic SDK 도우미 대부분은 …(Java SDK는 변환하지 않고 그런 제약을 거절한다)" | "…/sdk-helpers": "Most SDK helpers transform schemas that use unsupported features" · "The Java SDK doesn't transform schemas. Its local schema validation rejects unsupported constraints." | 고침 |
| `2-summary.md`:167 | 낡음 | 처리 순서 ① 아래에 한 줄을 더함: "end_turn·tool_use 밖의 사유(schema_enforcement_failed 등) → 응답을 버린다(도구 호출도 실행하지 않는다)"(출처 대조 때 바로잡음 — 처음 쓴 "그 밖의 사유"는 ①에 없는 `end_turn` 까지 버리는 것으로 읽혔다. 문서: JSON 은 `end_turn` 일 때 파싱, strict 도구 입력은 `tool_use` 일 때) | 위 74줄과 같다. 실험 코드의 `default` 갈래(알 수 없는 중단 사유 → 거절)와 같은 처리다 | 고침 |
| `2-summary.md`:199 · 229 | 낡음 | 적용 3 과 장애 4 의 "(Anthropic 문서 …)"에 "Claude 5.5 이하 모델 기준"을 더함 | 위 56줄과 같다 | 고침 |
| `2-summary.md`:243 | 낡음 | 장애 6 의 원인에 "(Anthropic 문서는 Claude 5.5 이하 모델에 대해 이렇게 적는다)"를 더함 | 위 70줄과 같다 | 고침 |
| `2-summary.md`:249 | 낡음 | 핵심 문장 둘째에 "모델에 따라서는 출력이 끝내 스키마에 맞지 않은 채 200으로 온다(`schema_enforcement_failed`)"를 더함 | 위 74줄과 같다 | 고침 |
| `2-summary.md`:266 ~ 268 | 낡음 | 근거 머리에 "Anthropic 쪽은 2026-12-23 다시 확인" · 아래에 하위 쪽 넷의 이름과 주소를 더함 | 오늘의 "Structured outputs" 쪽은 미지원 키워드 · 상한 · 캐시를 "schema rules"로, 거부 · enum 을 "troubleshooting"으로 보낸다 | 고침 |
| `3-answer.md`:32 | 낡음 | 정답 3 의 enum 줄에 "(Claude 5.5 이하 모델)"을 더함 | 위 70줄과 같다. 질문 3 의 답 다섯과 숫자 범위의 답은 그대로다 | 고침 |
| `3-answer.md`:61 | 낡음 | 정답 7 "(이름·설명만 바꾸면 유지)" → "(설명 필드만 바꾸면 유지 — Claude 5.5 이하 모델 기준)" | 위 58줄과 같다 | 고침 |
| `3-answer.md`:85 | 낡음 | 정답 10 의 원인에 "Claude 5.5 이하 모델의 동작이다"를 더함 | 위 70줄과 같다 | 고침 |
| `2-summary.md`:157 | 이해 | "푸시다운 오토마톤" 뒤에 "스택을 더해 중첩된 괄호를 따라가는 상태 기계"를 더함 | 풀이 없이 나온다 | 고침 |
| `2-summary.md` 3절의 표 | 구조 | 표에 "끝내 스키마에 안 맞음" 행을 더하고 Anthropic 칸을 모델 세대 둘로 나누는 안 | 표를 다시 짜는 일이라 남긴다 — 표 아래에 적었다 | 제안 |
| `2-summary.md`:107 ~ 112 (실험 코드) | 구조 | `switch` 에 `schema_enforcement_failed` 갈래를 이름으로 두는 안(지금은 `default` 가 받는다) | 실험 코드와 출력(그때의 판)을 바꾸는 일이라 남긴다 | 제안 |
| `1-question.md`:11 · 14 (질문 7 · 10) | 질문정답 | 두 질문의 답이 Claude 5.5 이하 모델의 동작이다. 안: 뒤 모델에서 "200 인데 스키마에 안 맞는 응답"을 묻는 질문을 새로 두는 안 | 질문을 더하는 일이라 남긴다. 지금의 질문과 답은 틀리지 않다 | 제안 |
| `2-summary.md`:80 | 낡음 | `transform_schema()` 라는 이름을 오늘의 문서에서 찾지 못했다 | 오늘의 "SDK helpers"는 변환의 다섯 단계만 적고 함수 이름을 싣지 않는다 — 10-08 의 기록으로 두었다 | 확인하지 못함 |
| `2-summary.md`:132 ~ 142 | 사실 | 응답 처리 계약 실험(Java 21)을 다시 돌리지 못했다 | 이 PC 의 Java 는 8 이다. 출력 열 줄이 코드의 차례(중단 사유 → 문법 → 정규화 → 스키마 → 소유권)와 맞는 것을 읽어서 봤다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 17 · 이해 1 · 문장 0 · 구조 제안 3 · 확인하지 못함 2.

### 15-rag-pipeline

본 것: `2-summary.md` 325줄 · `1-question.md` 18줄 · `3-answer.md` 81줄. 사실 · 낡음은 문제 없음(Lewis 외의 초록 · 서론 · 4.1절의 11.8%, DPR 의 9 ~ 19% 와 식 (1), Contextual Retrieval 의 날짜 · "a few hundred tokens" · 5.7% → 2.9%, SLP3 2026-08-19판의 11장 이름이 글과 같다. 정답 7 이 드는 16번의 4.26행 · 4.21행도 16번의 글에 있다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:248 | 질문정답 | 적용 3 의 끝에 "pgvector의 반복 스캔도 같은 16번에서 다룬다"를 더함 | 정답 7 이 "반복 스캔·부분 인덱스·파티션을 함께 본다"고 답하는데 정리 글에는 부분 인덱스 · 파티션만 있었다. 16번 3절: "0.8.0부터 반복 인덱스 스캔(iterative index scan)이 있다" | 고침 |
| `2-summary.md`:72 | 이해 | "임베딩·BM25 색인" → "임베딩·BM25(낱말 일치로 점수를 매기는 어휘 검색 — database/46) 색인" | BM25 가 풀이 없이 처음 나온다 | 고침 |
| `2-summary.md`:79 ~ 80 | 이해 | 실험 1 의 검색 줄 아래에 "*TF-IDF*: 낱말이 그 청크에 자주 나올수록, 다른 청크에는 드물수록 가중치를 크게 주는 벡터 표현"을 더함 | TF-IDF 가 풀이 없이 처음 나온다 | 고침 |
| `2-summary.md`:239 | 이해 | SQL 주석의 "문서 ACL" → "문서 ACL(접근 제어 목록)" | ACL 이 풀이 없이 처음 나온다 | 고침 |
| `2-summary.md`:259 | 이해 | "(실험 1의 3절처럼)" → "(동작·원리 3절의 실험처럼)" | 실험 1 에는 절이 없다 — 가리키는 것은 동작·원리 3절(점수 임계값)의 실험이다 | 고침 |
| `2-summary.md`:280 | 이해 | 장애 3 의 "(…, 실험 1)" → "(… — 동작·원리 3절, 실험 1과 같은 색인)" | 0.288 · 0.367 은 실험 1 의 표가 아니라 3절의 출력에 있다 | 고침 |
| `2-summary.md` "### 3. 근거가 없을 때 — 점수 임계값" | 구조 | 3절의 출력 블록에 실험 이름과 라벨이 없다("실험 1과 같은 색인"뿐) — 글의 다른 곳이 "실험 1"로 부르게 된다. 안: "### 실험 1-b: 답 없는 질문의 top1 점수" 절로 떼고 `(실험, …)` 라벨을 단다 | 절을 더하는 일이라 남긴다 | 제안 |
| `3-answer.md`:61 (정답 7) | 질문정답 | 정답이 16번의 수(선택도 10% 에서 평균 4.26행)를 든다 — 이 주제의 정리 글에는 없는 수다. 안: 수를 빼고 16번 링크만 두거나, 정리 글 적용 3 에 같은 수를 한 번 적는다 | 링크가 붙어 있고 수가 16번의 글과 같아 그대로 두었다 | 제안 |
| `2-summary.md`:87 ~ 142 | 사실 | 실험 1(합성 말뭉치 seed 15)과 3절의 점수를 다시 내지 못했다 | 저장소에 말뭉치를 만드는 코드가 없다. 543 / 71 ≈ 7.6 · 73 → 2 · 150 → 240 은 표에서 다시 계산해 맞았고, 실험 2 의 두 정규식은 Python `re` 로 같은 결과(옛 패턴은 `[d100#1]` 을 놓침)를 냈다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 5 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 묶음 03 의 합과 다음 묶음이 알아야 할 것

합: 본 줄 2,007 · 사실 0 · 질문정답 1 · 낡음 42 · 이해 12 · 문장 1 · 제안 11 · 확인하지 못함 8. 질문의 글은 다섯 주제 모두 그대로다. 검사: 검사기 테스트 301 · 동기화 테스트 35 통과 · `check_notes.py --all` 869 PASS / 0 FAIL · 생성 문서 같음.

- **Anthropic 구조화 출력이 모델 세대로 갈렸다**: Claude 5.5 이하는 스키마 준수를 보장하고, 그 뒤 모델은 출력이 끝내 안 맞을 수 있다(200 + `stop_reason: "schema_enforcement_failed"`). 문서도 "schema rules" · "later models" · "troubleshooting" 등으로 나뉘었다. 뒤 주제(`20-agent-loop-and-tool-safety` · `21-mcp-protocol` · `22-prompt-injection-and-llm-security`)가 strict 도구 · 구조화 출력의 보장을 적으면 이 구분으로 대조한다.
- **제공자의 재시도 안내가 바뀌었다**: Anthropic · OpenAI 모두 `x-should-retry` 헤더를 적고, OpenAI 는 `retry-after-ms` 와 "실패 요청은 한도에 들어갈 수 있다(can count)"로 적는다. OpenAI 프롬프트 캐시에는 `12h`(쓰기 2.5배)가 생겼다. `23-llm-observability-and-cost` 의 비용 식과 `20` 의 재시도 문장을 이것으로 대조한다.
- **`23-llm-observability-and-cost` 의 OTel 주소**: `gen-ai-metrics.md` 는 없다. 속성(`gen_ai.request.model` 등)은 `docs/gen-ai/registry/README.md`, 지표는 `registry/metrics/` 아래에 있다.
- 되풀이된 꼴: "(2026-10-08 확인)"이 붙은 제공자 문서의 요약(이번 묶음의 낡음 42 가운데 거의 전부) · 따옴표로 옮긴 영어 문장이 그 사이 바뀜 · 풀이 없이 처음 나오는 약어(RPM · ITPM · TTFT · ANN · HNSW · BM25 · TF-IDF · ACL) · 직역 낱말("두 자릿수 크기") · 실험을 가리키는 말이 다른 절의 출력을 가리킴 · 제목에 든 확인 날짜.
- 제공자 문서는 주소 끝에 `.md` 를 붙이면 원문이 온다(Anthropic · OpenAI 둘 다) — HTML 에서 글을 뽑는 것보다 대조가 쉽다.

## 묶음 04 (2026-12-23) — 16 ~ 20

대조한 출처(모두 2026-12-23 에 받음 — 받아 둔 원문은 저장소에 싣지 않았다):

| 출처 | 대조한 것 |
|---|---|
| pgvector 저장소 — README(`master` = 1.0.0 판 · `v0.8.7` 태그 판) · `CHANGELOG.md` · `src/hnsw.h`(v0.8.7 · v1.0.0) · `src/hnsw.c` · `src/ivfflat.c`(v1.0.0) · 태그 목록(`gh api`) | 1.0.0 = 2026-12-08 · "Enabled iterative index scans by default for HNSW" · "Changed default probes to `sqrt(lists)` for IVFFlat" · `HNSW_ITERATIVE_SCAN_STRICT` · `IVFFLAT_ITERATIVE_SCAN_OFF` · `HnswGetLayerM`(126 ~ 127행 — 두 판 같음) · m 16 · ef_construction 64 · ef_search 40 · max_scan_tuples 20,000 · lists · probes 권고 · "perfect recall" · "different results" · "Filtering" · "Multitenancy" · "Monitoring" · "Troubleshooting"(두 판의 차이) · FAQ 의 다른 차원 · 2,000 / 4,000 차원 · "Vacuuming" · "Hybrid Search" |
| arXiv 1603.09320(초록 쪽 · PDF) · 2401.08281(초록 쪽 · PDF) | HNSW 초록의 문장(지수 감소 확률 · 로그 스케일링 · 스킵 리스트) · 알고리즘 2 `SEARCH-LAYER` 와 "two priority queues" · Faiss 초록 · 5.1절 "inverted lists, forming an inverted file (IVF)" |
| Cormack 외 SIGIR '09 PDF(글의 주소가 302 로 `cormack.uwaterloo.ca` 로 넘어간다 — 따라가면 받아진다) · Robertson · Zaragoza PDF | `RRFscore` 식 · "k = 60 was fixed during a pilot investigation" · "each a permutation on 1..\|D\|" · FnTIR 3(4) 333–389 (2009) |
| arXiv 1901.04085(초록 쪽 · PDF) · Anthropic "Contextual Retrieval"(묶음 01 에서 받은 것) | 27% (relative) MRR@10 · 문장 A / B · 64토큰 · 512토큰 · `[CLS]` · BM25 뒤의 2단계 · "TS-999" · 49% · 67% · 2024-09-19 |
| PostgreSQL 17 문서 12.3 "Controlling Text Search" · Sentence Transformers `CrossEncoder` 쪽 · OpenAI "Embeddings"(`.md`) | 12.3.2 의 `plainto_tsquery` 문장 · `predict(…, batch_size: int = 32, …)` · 1536 · 3072 · `dimensions` |
| arXiv 2005.11401(묶음 03 에서 받은 PDF) | 초록의 "open research problems" · "Index hot-swapping"(82명 · 70% · 68% · 12% · 4%) |
| arXiv 2306.05685 · 2411.00640(초록 쪽 · PDF) | Zheng 외: 초록(80% 초과) · 표 2(65.0 · 46.2 · 23.8 · 75.0%) · "all of them exhibit strong position bias" · 표 3(91.3 · 91.3 · 8.7% · 답 23개) · 자기 선호 단락 · 3.3 · 3.4절의 번호와 문장 / Miller: 초록 · 권고 다섯 · 2.2절 식 4 · 표 3 · 표 4(3.05 · 1.10 · 1.88) · 3.1절(`E[σ²]/K ≪ Var(x)` · "inconsistent") · 3.3절 · 4.1절 · 4.2절 · 2024-11-01 |
| Anthropic 문서(`.md`) "How tool use works" · "Handle tool calls" · "Stop reasons and fallback" · "Manage tool context" · Anthropic "Building effective agents" | `while` 루프와 빠져나오는 중단 사유 넷 · "The model can't run your code" · `tool_use_id` · `is_error` · `"failed"` 대신 쓸 오류 메시지 · 중단 사유 표의 아홉 값 · 문맥 편집 · 2024-12-19 · 워크플로 / 에이전트의 정의 · ground truth · 최대 반복 수 · compounding errors · 가장 단순한 해법 · 머리의 고지 |
| arXiv 2210.03629(초록 쪽) · MCP 명세 2026-07-28 "Tools"(`.md`) · "Versioning" · RFC 9110 · OWASP LLM06:2025 · Stripe "Idempotent requests" | ReAct 초록(34% · 10% absolute · v3 = ICLR 카메라 레디) · 사람이 거부할 수 있어야 함(SHOULD) · Error Handling 의 두 경로 · Expiry errors · 클라이언트 SHOULD 목록 · 지금의 판이 2026-07-28 · 15.6.4 · 완화책 1 ~ 8 · "errors if they're not the same" |

다시 계산한 것(계산 스크립트는 저장소에 싣지 않았다): 16 의 25배 · 0.77개 · 7,000행 · 17 의 RRF 값(0.0164 · 0.0161 · 0.0143 · 0.0091 · 0.0306 · 0.0287 · 0.0277) · 20/60 · 19 의 `[−4.3, +8.3]` · 15.7%p · 58% · 실험 A · C 의 비율을 정규 근사로(34.2 · 9.9 · 25.7 · 78.1 · 47.6 · 9.6%가 근사값과 같은 크기) · 실험 B 의 고정 순서 0.65 · 0.75 · 실험 D 의 3.05 · 1.37 · 0.68%p(글의 3.15 · 1.42 · 0.67 과 같은 크기) · `PairedGate` 의 0.1 · −0.1045 · 0.3045 · 20 의 식(12,400 · 150,350,000 · 18,500 · 1,300) · 턴 10 의 REPEAT · 마감 5,600ms · 실험 C 의 6회 가운데 4회. 돌리지 못한 것: PostgreSQL · pgvector 실험(16 · 17 · 18) · Java 21 실행(17 · 19 · 20) · 난수에 기대는 Python 실험의 출력(17 · 18 · 19 — 스크립트가 저장소에 없다). 읽어서 대조했다.

### 16-vector-index-ann

본 것: `2-summary.md` 343줄 · `1-question.md` 19줄 · `3-answer.md` 93줄. 질문과 정답의 번호 · 수치는 정리 글과 같다. 가장 큰 일은 **pgvector 1.0.0(2026-12-08)** 이다 — 글은 0.8.7 의 README 와 0.8.7 에서 돌린 실험으로 쓰였고, 1.0.0 에서 기본값 둘이 바뀌었다. 실험 기록은 그대로 두고 판을 밝히는 말을 더했다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:49 | 낡음 | "`ivfflat.probes` … 기본 1" → "0.8.7까지 기본 1 … 1.0.0(2026-12-08)부터는 기본이 −1이고 이 값은 `sqrt(lists)`를 뜻한다" | README 1.0.0 "Query Options": "Specify the number of probes (-1 by default, which means `sqrt(lists)`)" · CHANGELOG 1.0.0 "Changed default probes to `sqrt(lists)` for IVFFlat" <https://github.com/pgvector/pgvector/blob/v1.0.0/CHANGELOG.md> | 고침 |
| `2-summary.md`:55 ~ 56 | 낡음 | "결과 수도 이 후보 목록 크기에 묶인다. README Troubleshooting …" → "0.8.7까지는 …(0.8.7 README)" + 한 줄: 1.0.0 부터는 `hnsw.max_scan_tuples` 와 `work_mem` × `hnsw.scan_mem_multiplier` 로 제한 | README 1.0.0 "Troubleshooting": "Results are limited by the max number of tuples to visit (`hnsw.max_scan_tuples`) and max amount of memory to use (`work_mem` * `hnsw.scan_mem_multiplier`). Before 1.0, enable iterative index scans" | 고침 |
| `2-summary.md`:137 ~ 139 | 낡음 | "README \"Filtering\": … 평균 4행" → "0.8.7 README …" + 한 줄: 1.0.0 부터 HNSW 는 반복 스캔이 기본(소스의 기본값 `strict_order`) · "평균 4행" 문장은 1.0.0 README 에서 빠짐 · IVFFlat 의 반복 스캔은 기본이 꺼짐 | README 1.0.0 "Upgrade Notes": "pgvector 1.0 enables iterative index scans by default for HNSW" · `src/hnsw.c`: `HNSW_ITERATIVE_SCAN_STRICT` · `src/ivfflat.c`: `IVFFLAT_ITERATIVE_SCAN_OFF` · 두 판 README 의 diff | 고침 |
| `2-summary.md`:145 · 267 · 277 · 297 · 323 | 낡음 | 실험 2 의 머리 · 적용 3 의 SQL 주석과 CTE 문장 · 장애 2 의 원인 · 핵심 문장에 "반복 스캔이 꺼져 있을 때(0.8.7까지의 기본)"임을 밝힘(다섯 곳) | 위와 같음 | 고침 |
| `2-summary.md`:338 ~ 340 | 낡음 | 근거에 v0.8.7 README 의 주소와 1.0.0 줄(바뀐 것 넷과 소스의 기본값)을 더함 · `hnsw.h` 줄에 "v1.0.0에서도 같은 줄" | 위와 같음 · v1.0.0 `src/hnsw.h` 126 ~ 127행 | 고침 |
| `3-answer.md`:38 · 42 | 낡음 | 정답 3 · 4 의 README 인용에 "0.8.7" 과 1.0.0 의 달라진 점을 한 구절씩 | 위와 같음 | 고침 |
| `2-summary.md`:204 | 사실 | "(논문 알고리즘의 구현 세부는 본문 미열람 [?])" → 알고리즘 2 `SEARCH-LAYER` 의 C · W 와 "우선순위 큐 둘" | arXiv 1603.09320 본문: "C ← ep // set of candidates", "W ← ep // dynamic list of found nearest neighbors", "the list is emulated via two priority queues" | 고침 |
| `2-summary.md`:205 | 사실 | "(이름의 유래는 기억 [?])" → Faiss 논문 5.1절의 문장 · 문서 역색인과의 대응은 해석이라고 밝힘 | arXiv 2401.08281 5.1절: "stored contiguously into inverted lists, forming an inverted file (IVF)" | 고침 |
| `2-summary.md`:203 | 이해 | "`top-N heapsort`(실험 2절)" → "(동작·원리 2절의 실행 계획)" | 그 출력은 실험 2 가 아니라 2절에 있다 | 고침 |
| `2-summary.md`:49 · 55 | 이해 | "플래너" · "죽은 튜플"을 처음 나오는 곳에서 한 번 풀어 씀 | 설명 없이 나온 용어 | 고침 |
| `1-question.md`:7 · 8 (질문 3 · 4) | 질문정답 | 질문 3 의 "`ef_search = 5`에 `LIMIT 10`이면 몇 행" · 질문 4 의 "HNSW 기본 설정으로 돌리면 평균 몇 행"은 1.0.0 의 기본값에서는 답이 달라진다. 안: "(pgvector 0.8.7 — 반복 스캔 꺼짐)"을 질문에 밝힌다 | 질문이 "실험 1 · 2 로 확인"을 달고 있고 실험은 0.8.7 이라 틀린 질문은 아니다 — 글을 바꾸지 않고 정답에 판을 밝혔다 | 제안 |
| `2-summary.md` 실험 1 · 2 | 구조 | 1.0.0 에서 실험 1(probes 기본 줄) · 실험 2(반복 스캔 기본)를 다시 돌려 "0.8.7 / 1.0.0" 두 열로 싣는다 | 이 PC 에서는 Docker 를 쓰지 못해 돌리지 못했다 | 제안 |
| `2-summary.md`:341 | 사실 | HNSW 논문의 학술지판 "IEEE TPAMI 2020" — arXiv 쪽에는 학술지 정보가 없다 | 학술지 쪽을 열지 못했다(글의 [?] 그대로) | 확인하지 못함 |
| `3-answer.md`:38 | 낡음 | 1.0.0 에서 `ef_search = 5` · `LIMIT 10` 이 실제로 몇 행을 주는가 | README 의 문장으로는 "제한이 바뀌었다"까지만 말할 수 있다 — 돌려 보지 못했다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 11 · 이해 3 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### 17-hybrid-search-and-reranking

본 것: `2-summary.md` 317줄 · `1-question.md` 18줄 · `3-answer.md` 70줄. 사실 · 낡음 · 질문과 정답은 문제 없음(RRF 논문의 식과 인용 · Nogueira–Cho 의 초록과 본문 · Anthropic 글의 49% · 67% · PostgreSQL 12.3.2 · `batch_size` 32 · pgvector 1.0.0 README 의 "Hybrid Search" 가 글과 같고, RRF 값과 실험 진단의 수가 다시 계산한 값과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:61 | 이해 | "\"목록에 없으면 0\"으로 처리하는 것은 그 관례다" → "논문의 정의가 아니라 구현의 관례다" | "그"가 가리키는 것이 없다. 논문은 "a set of rankings R, each a permutation on 1..\|D\|" 로 둔다 | 고침 |
| `2-summary.md`:76 | 이해 | 양방향 인코더의 풀이에 한 문장: "양방향"은 인코더가 둘이라는 뜻이고 BERT 의 bidirectional 과 다른 말 · (출처 대조로 바로잡음) "인코더가 둘"을 "질의와 문서가 두 갈래로 따로 인코더를 지난다(인코더는 하나를 함께 쓰기도 한다)"로 | bi-encoder 의 옮김말이 BERT 의 "양방향(bidirectional)"과 겹쳐 읽힌다 — 같은 절에 BERT 가 나온다. Sentence Transformers "Cross-Encoders" 쪽: "We pass to a BERT independently the sentences A and B" — 인코더가 꼭 둘은 아니다 <https://sbert.net/examples/cross_encoder/applications/README.html> | 고침 |
| `1-question.md`:10 · `2-summary.md`:76 | 구조 | 낱말 "양방향 인코더"를 "이중 인코더(bi-encoder)"로 바꾼다 | 질문 6 의 글에 든 낱말이라 바꾸지 않았다 | 제안 |
| `2-summary.md` "실험 3" 의 자리 | 구조 | 실험 3 이 "적용" 2절 아래에 있으면서 "동작·원리" 2절의 표를 가리킨다. 안: 제목 아래 첫 줄에 "(동작·원리 2절의 A · B 표)"를 밝힌다 | 제목은 바꾸지 않는다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 18-index-freshness-and-reembedding

본 것: `2-summary.md` 320줄 · `1-question.md` 18줄 · `3-answer.md` 74줄. 사실 · 질문과 정답은 문제 없음(OpenAI 안내의 1536 · 3072 · `dimensions` · pgvector FAQ 의 식 · 부분 인덱스 · Lewis 외의 초록과 "Index hot-swapping" 의 네 수가 글과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:253 | 낡음 · 이해 | "죽은 튜플은 결과 수를 줄일 수 있다(Troubleshooting)" → "죽은 튜플(지워졌지만 아직 정리되지 않은 행)은 …(0.8.7 README Troubleshooting — 1.0.0 README에서는 이 문장이 빠졌다)" | v0.8.7 README: "There may be even less results due to dead tuples or filtering conditions in the query." — 1.0.0 판에는 없다 | 고침 |
| `2-summary.md`:292 | 낡음 | "(README, v0.8.7 기준)" → "(README, v0.8.7 기준 — 1.0.0에서도 같다)" | README 1.0.0: "`vector` - up to 2,000 dimensions", "`halfvec` - up to 4,000 dimensions" | 고침 |
| `2-summary.md`:313 | 낡음 | 근거의 pgvector 줄에 판을 밝힘: FAQ · 차원 한도 · "Vacuuming" 은 1.0.0 에서도 같고 죽은 튜플 문장은 0.8.7 판에만 | 두 판 README 의 diff | 고침 |
| `2-summary.md`:151 | 이해 | "실험 1의 \"조용한 붕괴\"가 이쪽이다" → "실험 1에서 본, 오류 없이 품질만 무너지는 경우가 이쪽이다" | 따옴표로 옮긴 말이 실험 1 에 없다 | 고침 |
| `2-summary.md` 실험 2 의 출력 | 구조 | 다섯 단계의 출력이 한 블록에 이어져 어느 줄이 어느 단계인지 스크립트와 견주어야 읽힌다. 안: 블록 위에 "(1) 오류 한 줄 → (2) 표 → (3) 계획 → (4) naive · keyed → (5) 삭제" 한 줄을 둔다 | 실험 기록은 고치지 않는다 | 제안 |
| `2-summary.md`:316 | 사실 | Kleppmann 『DDIA』 1판 11 · 12장 — 파생 데이터 재구축 | 책을 열지 못했다(글의 [?] 그대로) | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 3 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 19-llm-evaluation

본 것: `2-summary.md` 311줄 · `1-question.md` 18줄 · `3-answer.md` 56줄. 낡음은 문제 없음. 두 논문의 절 · 표 번호와 수치는 글과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:125 | 사실 | "결정된 쌍 약 900~1200개 … (SE 약 1.5~1.7%p — 계산)" → "(SE 약 1.4~1.7%p — 계산)" | 표의 무승부 39.1% · 54.9% 로 결정된 쌍은 1,218 · 902 개 — 0.5/√1218 = 1.43%p · 0.5/√902 = 1.66%p | 고침 |
| `2-summary.md`:14 | 이해 | "초모집단"에 풀이 한 문장(super-population — 낼 수 있는 문항 전체의 가상 집합) | 풀이 없이 나온 직역 낱말. Miller 2절: "drawn at random from a (hypothetical, infinite, unseen) super-population of questions" | 고침 |
| `2-summary.md`:94 · `3-answer.md`:27 | 이해 | "SE는 일관되지 않다" → "일관되지 않다(inconsistent — 표본을 늘려도 참값으로 모이지 않는다는 통계 용어)" + 까닭 한 문장 | 통계 용어의 직역. Miller 3.1절: "computing a pooled standard error across all KN answers will be inconsistent, as multiple answers to the same question would violate the assumption of independent draws" | 고침 |
| `3-answer.md`:39 | 질문정답 | 정답 6 의 "대처는 루브릭에 … 감점 기준"에 "(해석 — 루브릭 기준은 논문이 내놓은 대처가 아니다. 결정적 채점 우선은 정리 글 1절)" | 정리 글에 없는 대처가 Zheng 외의 문단 바로 아래에 출처 표시 없이 있었다 | 고침 |
| `2-summary.md`:52 | 구조 | 실험 A 의 머리에 "짝 상관 0.7"을 밝힌다(지금은 정답 2 와 끝의 실험 목록에만 있다) | 실험 머리는 실험 기록이라 손대지 않았다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 20-agent-loop-and-tool-safety

본 것: `2-summary.md` 276줄 · `1-question.md` 17줄 · `3-answer.md` 51줄. 실험 A · B · C 의 수는 식으로 다시 계산한 값과 같고, MCP 명세의 지금 판은 글대로 2026-07-28 이다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:40 | 낡음 | 중단 사유의 문장에 더함: 2026-12-23 의 표에는 `server_timeout`(베타)과 `schema_enforcement_failed`(응답을 버리고 그 안의 도구 호출을 실행하지 않는다)가 더 있다 | <https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons> "Quick reference": "`schema_enforcement_failed` … Discard the response, and don't run its tool calls." · "`server_timeout` (beta) … Treat the response as truncated." | 고침 |
| `2-summary.md`:270 | 낡음 | 근거의 "Stop reasons and fallback(중단 사유 표)"에 "2026-12-23 확인: 두 줄이 더 있다" | 위와 같음 | 고침 |
| `2-summary.md`:96 | 질문정답 · 문장 | "턴은 적어도 한 턴이 거대할 수 있고(토큰), 토큰은 적어도 …" → "턴 수가 적더라도 … 토큰이 적더라도 …" + "마감만 두면 그 시간 안에 빠른 호출을 많이 해 비용이 튈 수 있다(해석)" | "적어도"가 "최소한"으로 읽힌다 · 질문 3 이 네 예산마다 까닭을 묻는데 마감의 까닭이 정답 3 에만 있었다 | 고침 |
| `2-summary.md`:110 | 질문정답 | "모르는 도구·잘못된 요청은 JSON-RPC 오류" → "모르는 도구·잘못된 요청·서버 오류는 …" | 정답 6 에만 있던 셋째 항목. MCP "Tools" Error Handling: "Unknown tool / Malformed requests / Server errors" | 고침 |
| `2-summary.md`:137 | 질문정답 | MCP 의 "서버를 부르기 전에 도구 입력을 사용자에게 보여 주라(클라이언트 SHOULD)"와 OWASP 의 "확장 기능·권한을 줄이고 사용자의 맥락으로 실행"을 정리 글에 더함 | 정답 8 에만 있었다. MCP: "Show tool inputs to the user before calling the server" · OWASP LLM06 완화책 1 ~ 7 | 고침 |
| `3-answer.md`:8 | 사실 | "에이전트는 지연·비용을 내고 유연성을 산다" → "에이전트 방식은 지연·비용을 내고 과제 성능을 산다" + 원문 | "Building effective agents": "Agentic systems often trade latency and cost for better task performance" | 고침 |
| `2-summary.md`:200 | 이해 | "아래 실험용 `PaymentTool`" → "위 실험용 `PaymentTool`" | 코드는 그 문장 위에 있다 | 고침 |
| `2-summary.md`:62 · 113 | 이해 | "스텁" · "업스트림"을 한 번씩 풀어 씀 | 설명 없이 나온 용어 | 고침 |
| `2-summary.md` "실험: 예산·종료 조건이 …" 의 자리 | 구조 | 번호 없는 실험 절이 2절과 3절 사이에 있고 그 안의 출력은 "A"만이며, 실험 B · C 는 4 · 5절 안에 있다. 안: 실험 절의 첫 줄에 "(실험 A — B 는 4절 · C 는 5절)"을 둔다 | 제목은 바꾸지 않는다 | 제안 |

문장 다듬기: 1줄(위 표의 96줄).

갈래별 수: 사실 1 · 질문정답 3 · 낡음 2 · 이해 3 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 04 의 합과 다음 묶음이 알아야 할 것

합: 본 줄 2,001 · 사실 4 · 질문정답 4 · 낡음 16 · 이해 13 · 문장 1 · 제안 7 · 확인하지 못함 3. 질문의 글은 다섯 주제 모두 그대로다. 검사: 검사기 테스트 301 · 동기화 테스트 35 통과 · `check_notes.py --all` 869 PASS / 0 FAIL · 생성 문서 같음.

- **pgvector 1.0.0(2026-12-08)**: HNSW 의 반복 인덱스 스캔이 기본으로 켜지고(`strict_order`) IVFFlat 의 `probes` 기본이 `sqrt(lists)` 가 됐다. README 에서 "Iterative Index Scans" 절과 "평균 4행" · "죽은 튜플" 문장이 빠졌다. `25-ai-symptom-index` 의 "LIMIT보다 적게 옴" 가지와 `15-rag-pipeline` 248줄(이미 끝난 묶음 — "결과가 모자랄 수 있다"는 말이라 틀리지는 않다)이 이 동작을 가리킨다 — 25 를 볼 때 판을 밝힌다.
- **Anthropic 중단 사유 표가 아홉 값**이다(`server_timeout` · `schema_enforcement_failed` 가 더해짐). 도구 루프를 적는 뒤 주제(`21-mcp-protocol` · `22-prompt-injection-and-llm-security` · `25`)에서 "중단 사유는 ~ 이다" 꼴의 문장을 이 표로 대조한다.
- 되풀이된 꼴: 근거로 든 README 의 문장이 새 판에서 빠짐(판을 밝혀 남긴다) · 정답에만 있는 항목(20 에서 셋) · 글의 다른 자리를 가리키는 말이 어긋남("실험 2절" · "아래" · 실험에 없는 따옴표 말) · 통계 용어의 직역("초모집단" · "일관되지 않다") · 풀이 없이 나온 용어(플래너 · 죽은 튜플 · 스텁 · 업스트림) · 글이 스스로 단 [?] 가운데 논문 본문으로 풀리는 것.

## 묶음 05 (2026-12-23) — 21 ~ 26

대조한 출처(모두 2026-12-23 에 받음 — 받아 둔 원문은 저장소에 싣지 않았다):

| 출처 | 대조한 것 |
|---|---|
| MCP 명세 2026-07-28(`.md`) — "Key Changes" · "Overview" · "Versioning and Compatibility" · "Discovery" · "Caching" · "Tools" · "stdio" · "Streamable HTTP" · "Transports" · "Cancellation" · "Security Best Practices", 그리고 판 목록 "Versioning" | 지금의 판이 2026-07-28 · 주요 변경 1 ~ 9 · 부 변경 3 · 5 · 6 · 12 · 요청 ID 의 제약 · `resultType` · 오류 코드 구간과 재번호 · Statelessness 의 MUST / MUST NOT · 필수 `_meta` 와 `-32602` · 400 · `-32021` · `-32022` 의 `data` · `server/discover`(MUST / MAY / SHOULD) · `serverInfo` SHOULD NOT · 호환표 아홉 줄 · 캐시 대상 여섯 · `ttlMs` 의 네 규칙 · 신선 조건 · 캐시 키 · `cacheScope` · 폴링의 지터 · 알림의 무효화 · stdio 의 줄 단위 · stdout / stderr · 종료 신호 · probe 의 RECOMMENDED · 취소의 두 방식 · 타임아웃 · 모르는 ID 의 취소 · 도구 오류의 두 경로 · 서버 MUST 넷 · 클라이언트 SHOULD · annotations MUST · 사람을 루프에(SHOULD) · `tools/list` 의 인가별 변화 · 결정적 순서 · SSE 재개 없음 · `MCP-Protocol-Version` · Token Passthrough 의 위험과 MUST NOT · Scope Minimization |
| JSON-RPC 2.0 Specification | 4.1 Notification(MUST NOT reply · 오류를 알 수 없음) · 5.1 의 예약 구간 |
| OWASP Top 10 for LLM Applications 2025 — LLM01 · LLM02 · LLM05 · LLM07 · LLM10(이번에 받음) · LLM06(묶음 04 에서 받은 것) | 직접 · 간접의 정의 · 탈옥의 구분 · "unclear if there are fool-proof methods" · 완화책 1 ~ 7 · 시나리오 2 · 9 · LLM05 의 흔한 예 다섯 · 제로 트러스트 · 시나리오 3 · LLM06 의 세 원인 · 완화책 1 ~ 7 · 메일 예 · LLM07 의 네 문단 · 완화책 4 · LLM10 의 세 위험과 완화책 · LLM02 의 완화책 |
| arXiv 2302.12173(초록 쪽 · v2 PDF) · 2503.18813(초록 쪽) | Greshake 외: 초록 · 제출 이력(v1 2023-02-23 · v2 2023-05-05) · 3절의 분류 · 4.1절 환경 · 4.2절 머리의 세 관찰 · 5.1 · 5.2 · 5.6절의 문장 / CaMeL: 초록(77% · 84%) · 2025-03-24 |
| OpenTelemetry `semantic-conventions-genai` 저장소(`gh api` — main `e451ac96`) — `docs/README.md` · `docs/gen-ai/client-inference.md` · `registry/spans/gen_ai.client.inference.md` · `registry/metrics/` 의 지표 다섯 쪽 · `docs/anthropic/README.md` · 디렉터리 목록 · 커밋 기록, 그리고 묶음 02 가 받아 둔 2026-10-07 시점의 `client-inference.md` · `gen-ai-metrics.md` | 상태 Development · `gen-ai-spans.md` · `gen-ai-token-metrics.md` · `docs/gen-ai/anthropic.md` 가 404(마지막 커밋 2026-12-16 #797) · 스팬 이름 · 종류 · 재시도 포함 구간 · `finish_reasons` 의 `error` / `interrupted` · usage 각주 · Anthropic 의 MUST · 원문 기록 선택지 셋 · "Inference token metrics" · 카운터 / 히스토그램 · 버킷 경계 · #374(2026-09-22) · #521(2026-10-06) |
| `open-telemetry/semantic-conventions` v1.37.0 `gen-ai-metrics.md` · OpenTelemetry "Baggage" | `gen_ai.client.token.usage`(히스토그램 · `gen_ai.token.type`) · `gen_ai.client.operation.duration` · Baggage 의 보안 고려 |
| Anthropic 문서(`.md`) "Prompt caching" · "Stop reasons"(묶음 03 · 04 에서 받은 것) · "Rate limits"(다시 받음 — 같은 글) · OpenAI "Prompt caching"(묶음 03 에서 받은 것) | usage 필드와 총 입력 식 · 1.25배 · 2배 · 0.1배와 각주 · `retired` 표시 · 캐시 인지 ITPM(예외 모델 없음) · `server_timeout` · `schema_enforcement_failed` · 비용 예제의 식 · 수명별 쓰기 단가 · 0.05배 모델 다섯 |
| arXiv 2106.09685(초록 쪽 · PDF) · 2305.14314 · 2606.02606(초록 쪽) · 2005.14165(PDF) · SLP3 차례 쪽(묶음 01 에서 받은 것) | LoRA: 초록(10,000배 · 3배) · 4.1절 · 4.2절(2/3 · 1.2TB → 350GB · 35MB · 배치의 한계) · 5.1절의 식 · 7.1절 표 5 / QLoRA 초록 / ReLoRA 초록과 제출일 / GPT-3 표 2.1(96층 · 12,288) / 2026-08-19 판의 8장 이름 |
| *Mata v. Avianca* 결정문(CourtListener RECAP PDF, 43쪽) · Anthropic "A postmortem of three recent issues"(묶음 02 에서 받은 것) | 첫 문단 · 2쪽의 날짜와 문장 · 사실 인정 36 · 39 · 40 · 45항 · 결론의 명령 넷 / 세 버그의 날짜 · 비율 · 모델 · 해결 · 심층 설명 · 탐지가 늦은 까닭 · 각주 1 · 3 |

다시 계산한 것(계산 스크립트는 저장소에 싣지 않았다): 21 의 실험 5(서버 호출 4번 가운데 2번) · 23 의 실험 A 네 값($0.009300 · −$0.017700 · $0.036300 · $0.033600 · 3.9배 · 3.6배) · 실험 B 의 해시 앞자리(`d70eb9a7`)와 글자 수 19 · 실험 C 의 증가분 · 24 의 파라미터 수(18,874,368 · 9,272배 · 150,994,944 · 98,304 · 1536배 · 37.7MB) · 25 의 SQL 출력끼리의 합(1,800,000 · 1,792,000 · 2.45 · 4.10 · 0.833 · 1.120 · 5.00 · 0.0196) · `Triage.java` 의 집계 · 25 가 가리키는 leaf 번호(`NN-k`) 전부를 01 ~ 24 의 장애 시나리오 제목과 대조 · 26 의 `sticky.py` 를 발췌대로 다시 짜서 돌림(네 줄의 범위가 글과 같다) · 확인 계산식. 돌리지 못한 것: Java 21 실행(21 · 22 · 23 · 24 · 25) · PostgreSQL 실험(25) · 24 의 `lora.py`(발췌만 있다 — 식으로 대조). 읽어서 대조했다.

### 21-mcp-protocol

본 것: `2-summary.md` 316줄 · `1-question.md` 18줄 · `3-answer.md` 52줄. 명세의 지금 판은 글대로 2026-07-28 이고, 글이 옮긴 MUST / SHOULD / MAY 와 오류 코드 · 호환표 · 캐시 규칙은 원문과 같다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:101 | 낡음 | "Key Changes 부 변경 5의 목록에는 `server/discover`가 없지만 …" → "부 변경 5의 목록도 같은 여섯을 든다(2026-12-23 확인 — 2026-10-08에 읽었을 때는 빠져 있었고 …)" | <https://modelcontextprotocol.io/specification/2026-07-28/changelog> Minor changes 5: "Require `ttlMs` and `cacheScope` fields on results returned by `server/discover`, `tools/list`, `prompts/list`, `resources/list`, `resources/read`, and `resources/templates/list`" | 고침 |
| `2-summary.md`:282 | 질문정답 | 장애 4 의 대처에 "명세는 도구 호출을 거부할 수 있는 사람을 늘 루프에 두라고 권한다(SHOULD, \"Tools\")" | 정답 9 에만 있었다. "Tools": "there **SHOULD** always be a human in the loop with the ability to deny tool invocations" | 고침 |
| `2-summary.md`:76 | 이해 | "옛 판에 `initialize`를 보내는 옛 클라이언트에게 새 서버는" → "옛 판대로 `initialize`를 보내는 옛 클라이언트에게, 새 판만 지원하는 서버는" | "옛 판에 보낸다"가 뜻이 통하지 않는다. 원문: "A server that supports only modern versions **SHOULD** name the protocol versions it supports in any error it returns to an `initialize` request" | 고침 |
| `2-summary.md`:111 | 이해 | SSE 를 한 번 풀어 씀(Server-Sent Events — 응답 하나를 열어 둔 채 이벤트를 이어 보내는 HTTP 스트림) | 설명 없이 나온 약어 | 고침 |
| `2-summary.md` "실험: 로컬 stdio 모형 서버·클라이언트" 의 관찰 | 구조 | 관찰 줄의 "1절 ~ 5절"이 실험 출력의 `== 1.` ~ `== 5.` 를 가리키는데, 「동작·원리」의 1 ~ 6절과 번호가 겹쳐 읽힌다. 안: 관찰 줄을 "실험 1 ~ 5"로 적는다 | 정답이 "실험 1절"로 부르고 있어 관찰 줄만 바꾸면 된다 — 번호 붙은 줄을 여럿 바꾸는 일이라 남긴다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 22-prompt-injection-and-llm-security

본 것: `2-summary.md` 270줄 · `1-question.md` 18줄 · `3-answer.md` 54줄. 사실 · 낡음은 문제 없음(OWASP 여섯 항목의 정의 · 완화책 번호 · 시나리오 번호, Greshake 외 · CaMeL 의 초록, MCP "Security Best Practices" 가 글과 같다). 실험의 수는 Java 21 을 돌리지 못해 식으로만 봤다(오염 세션 약 210 × p 와 같은 크기).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:152 | 질문정답 | Token Passthrough 문장 뒤에 한 문장: 토큰의 대상(audience)에 기대는 레이트 리밋 · 요청 검증 같은 통제가 우회되는 것과 감사 기록에서 어느 클라이언트의 호출인지 가릴 수 없게 되는 것 | 정답 9 에만 있었다. <https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices> "Risks": "Security Control Circumvention … rate limiting, request validation, or traffic monitoring, that depend on the token audience" · "Accountability and Audit Trail Issues — The MCP Server will be unable to identify or distinguish between MCP Clients" | 고침 |
| `2-summary.md`:148 | 이해 | "1절의 모델 안 방어다" → "2절의 모델 안 방어다" | 모델 안 / 밖의 표는 2절에 있다 | 고침 |
| `2-summary.md`:123 | 이해 | "위 표의 왼쪽 다섯 가지가" → "위 그림의 다섯 경로가" | 위에 있는 것은 표가 아니라 화살표 그림이다 | 고침 |
| `2-summary.md`:74 | 이해 | "스텁"을 한 번 풀어 씀(진짜 대신 세워 둔 흉내 코드) | 설명 없이 나온 용어 | 고침 |
| `2-summary.md` 실험의 출력 표 | 구조 | 세 열("외부 전송" · "외부 링크 노출" · "정상 메일(요청 수)")의 뜻이 표 위에 없고 아래 관찰을 읽어야 안다. 안: 표 위에 열의 뜻 한 줄 | 실험 기록은 손대지 않았다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 23-llm-observability-and-cost

본 것: `2-summary.md` 331줄 · `1-question.md` 18줄 · `3-answer.md` 53줄. 실험 A ~ D 의 수와 스팬 JSON 의 해시는 다시 계산한 값과 같다. 가장 큰 일은 **OTel GenAI 문서가 2026-12-16 에 나뉜 것**과 그 사이 바뀐 정의 둘이다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:54 · `3-answer.md`:52 | 낡음 | "끝 이벤트를 못 받고 스트림이 끊기거나 취소되면 그 자리에 `error`" → 생성 실패 · 예상 밖 종료는 `error`, 호출한 쪽이 오류 없이 스트림을 닫은 취소는 `interrupted` | 스팬 쪽 <https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.client.inference.md> 주 22: "instrumentations SHOULD report `interrupted` when the caller closes or disposes of the stream without an error, and `error` if generation fails or the stream ends unexpectedly." 2026-10-07 판: "because generation failed, was cancelled, or a stream ended before the final event, instrumentations SHOULD report `error`" | 고침 |
| `2-summary.md`:198 | 낡음 | "버킷 경계는 OTel 문서가 지수 경계를 권한다(0.01 ~ 81.92초)" → `gen_ai.client.inference.duration` 의 지금 경계 `[0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10, 30, 60]` 와 옛 값 | `registry/metrics/gen_ai.client.inference.duration.md`: "ExplicitBucketBoundaries of `[0.01, 0.025, …, 30, 60]`" · 2026-10-07 판: `[0.01, 0.02, 0.04, …, 81.92]` | 고침 |
| `2-summary.md`:50 · 326 | 낡음 | 본문에 "2026-12-23에 다시 보니 상태는 그대로이고 2026-12-16에 문서가 나뉘었다" · 근거의 주소 셋(`gen-ai-spans.md` · `gen-ai-token-metrics.md` · `docs/gen-ai/anthropic.md`)을 지금의 자리(스팬 쪽 · `docs/README.md` · `docs/anthropic/README.md` · 지표별 쪽)로 | `gh api …/contents/docs/gen-ai/<세 파일>` 이 404 · 세 파일의 마지막 커밋이 2026-12-16 "Generate registry pages per signal and split docs per operation (#797)" · `docs/README.md` 에 "Capturing instructions, inputs, and outputs" · "Inference token metrics" 절 | 고침 |
| `2-summary.md`:73 · 329 | 낡음 | OpenAI 의 단가 문장: "쓰기 1.25배·읽기 0.1배(GPT-6.1 Sol은 0.05배)" → 쓰기 1.25배(`30m`) · 2.5배(Responses API 의 `12h`), 읽기 0.05배인 모델 다섯 · 확인 날짜 | <https://developers.openai.com/api/docs/guides/prompt-caching>: "cache writes cost 1.25× … In the Responses API, you can choose a 12-hour minimum lifetime at a write rate of 2.5×" · "0.05× on GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Sol, and GPT-6.1 Terra"(묶음 03 의 12 에서 본 것과 같다) | 고침 |
| `2-summary.md`:74 · 328 · `3-answer.md`:25 | 낡음 | "대부분 모델에서 캐시 읽기 토큰이 ITPM에 들어가지 않는다" · 정답 4 의 "일부 모델(문서의 각주 표시 모델)은 캐시 읽기도 센다" → 2026-12-23 의 문서에는 예외 모델이 없다 | <https://platform.claude.com/docs/en/api/rate-limits> "Cache-aware ITPM": "The API's default ITPM rate limits count only uncached input tokens." — 쪽 전체에 각주 표시(†)가 없다 | 고침 |
| `2-summary.md`:145 ~ 146 | 이해 | 목록 줄과 "(실험 B, …)" 사이에 빈 줄 | 실험 머리가 앞 목록 항목에 이어 붙어 그 항목의 일부로 읽힌다 | 고침 |
| `2-summary.md` 4절의 표 | 구조 | 표에 "2026-12-23" 행을 더한다(이름은 2026-10-07 과 같고 버킷 경계 · `finish_reasons` · 문서 자리가 바뀜) — 지금은 본문 여러 곳에 흩어 적었다 | 표를 다시 짜는 일이라 남긴다 | 제안 |
| `2-summary.md` 실험의 차례 | 구조 | 출력이 A · C · D(2절 아래) → B(3절 안)의 차례다. 안: 실험 절 첫 줄에 "B 는 3절"을 밝힌다 | 제목과 차례는 바꾸지 않는다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 8 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

(낡음 8 = 본문 54 · 198 · 50 · 73 · 74, 근거의 줄들 하나, 정답 25 · 52.)

### 24-fine-tuning-vs-rag-decision

본 것: `2-summary.md` 268줄 · `1-question.md` 18줄 · `3-answer.md` 66줄. 사실 · 낡음은 문제 없음(LoRA 의 절 번호 · 식 · 수치, QLoRA · ReLoRA · RAG 의 초록, GPT-3 표 2.1, SLP3 의 판과 장 이름, Anthropic 가격 표의 `retired` 표시가 글과 같고, 실험의 수는 식으로 다시 계산한 값과 같다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:45 | 질문정답 | "병합하지 않고 요청마다 어댑터를 고르면 가능하지만 연산이 더 든다(4.2절)" → "… 가능하다 — 대신 병합으로 없앤 추가 연산이 다시 붙으므로, 논문은 지연이 덜 중요할 때의 방법으로 적는다(4.2절)" | 정리 글은 "(지연이 덜 중요할 때)"라고 적는데 정답은 논문에 없는 말로 적었다. arXiv 2106.09685 4.2절: "it is possible to not merge the weights and dynamically choose the LoRA modules to use for samples in a batch for scenarios where latency is not critical" | 고침 |
| `2-summary.md`:78 | 문장 | "`ΔW x`를 `α/r`로 곱한다" → "`ΔW x`에 `α/r`을 곱한다" | 조사가 어긋난 문장. 4.1절: "We then scale ΔWx by α/r" | 고침 |
| `2-summary.md` 「해결하는 문제」의 "똑같은 구조다." | 구조 | 다른 주제에서는 이 줄 뒤에 "A = B" 꼴의 대응 풀이가 오는데 여기서는 Lewis 외의 인용이 온다. 안: 대응 한 줄(최신 매뉴얼 = 색인 · 연수 = 가중치 학습)을 넣고 인용은 다음 문단으로 | 문단을 다시 짜는 일이라 남긴다 | 제안 |

문장 다듬기: 1줄(위 표의 78줄).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 25-ai-symptom-index

본 것: `2-summary.md` 664줄 · `1-question.md` 18줄 · `3-answer.md` 73줄. 이 글이 가리키는 leaf 번호(`NN-k`) 전부와 「…」로 든 절 이름을 01 ~ 24 의 제목과 대조했다 — 어긋난 곳 없음. 두 실험의 출력끼리의 합과 비율도 맞는다. 고친 것은 앞선 묶음에서 leaf 가 바뀐 곳을 따라간 것이다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:258 · `3-answer.md`:39 | 낡음 | "\"첫 청크\"는 OTel 클라이언트 지표의 정의다. `message_start` 가 먼저 오므로 첫 출력 토큰 시각은 따로 남긴다" → OTel 의 지금 정의로는 `message_start` 가 첫 청크가 아니고 첫 `content_block_delta` 가 첫 청크 · 받은 첫 이벤트를 재는 계측이면 이름을 달리해 남긴다 | 묶음 02 의 10 에서 확인한 것과 같다 — `registry/README.md`: "A chunk is a decoded provider stream event carrying new, non-empty output … MUST NOT treat empty start events or events carrying only usage, roles, IDs, signatures, keep-alives … as chunks" | 고침 |
| `2-summary.md`:393 | 낡음 | 6절 표 아래에 한 줄: `LIMIT` 보다 적게 오는 16-2 의 모양(필터가 후보 ef_search개 뒤에 적용됨)은 반복 스캔이 꺼져 있을 때의 일 · 0.8.7 까지 기본 꺼짐 · 1.0.0(2026-12-08)부터 HNSW 기본 켜짐(IVFFlat 은 여전히 꺼짐) · 켜져 있어도 `hnsw.max_scan_tuples` · 메모리 상한에 닿으면 적게 올 수 있음 · 먼저 판과 `hnsw.iterative_scan` 을 본다(출처 대조 때 바로잡음 — 처음 쓴 "적게 오는 증상은 반복 스캔이 꺼져 있을 때의 일"은 켜진 뒤에도 상한으로 적게 오는 경우를 빠뜨려 너무 넓었다) | 묶음 04 의 16 에서 확인한 것과 같다 — pgvector README 1.0.0 "Upgrade Notes": "pgvector 1.0 enables iterative index scans by default for HNSW" · "Troubleshooting": "Results are limited by the max number of tuples to visit (`hnsw.max_scan_tuples`) and max amount of memory to use (`work_mem` * `hnsw.scan_mem_multiplier`)." · v1.0.0 `src/ivfflat.c`: `IVFFLAT_ITERATIVE_SCAN_OFF` | 고침 |
| `2-summary.md`:112 | 낡음 | `stopReason` 모형의 풀이 뒤에: 모형의 `switch` 는 잘림 · 거부만 가르고 나머지는 자연 종료처럼 흘린다 · Anthropic 표에는 `schema_enforcement_failed` · `server_timeout`(베타)도 있다 · 모르는 값을 성공으로 흘리지 않는다 | <https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons> "Quick reference" 의 두 줄(묶음 03 · 04 에서 확인) | 고침 |
| `2-summary.md`:631 · `3-answer.md`:72 | 질문정답 | 장애 3 의 원인 "0-1절의 ②③이 기록되지 않았다" → "①(시도 번호)과 ②(요청·응답 모델·프롬프트 버전)" · 정답 9 의 "그리고 라우팅 이유·폴백 여부·시도 번호" → 시도 번호는 ①, 라우팅 이유 · 폴백 여부는 0-1절 목록에 따로 없다고 밝힘 | 0-1절의 ③은 결말(HTTP 상태 · 중단 사유)이고 시도 번호는 ①에 있다 — 정리 글과 정답이 서로 다른 번호를 가리켰다 | 고침 |
| `2-summary.md`:84 | 이해 | "0-1절 ③④의 필드를 정해진 순서로" → "①~④의 필드를" | `triage` 가 시도 수(①)와 요청 · 응답 모델(②)도 본다 | 고침 |
| `2-summary.md`:55 | 이해 | "11절은 원리 leaf(01~03·06·08·09)의 나머지 증상을 모았다" → "…와 24의 나머지 증상을" | 11절 표의 끝 네 줄이 24 를 가리키고 0절 지도의 11행에도 24 가 있다 | 고침 |
| `2-summary.md` 0-2절의 SQL 발췌 | 구조 | 발췌에는 (2) · (3) · (6)만 있고 출력에는 (1) ~ (6)이 다 있다. 안: 발췌 위에 "(1) · (4) · (5)는 적용 2의 질의와 같은 꼴"이라고 밝히거나 여섯 질의를 다 싣는다. 6절 표의 `WHERE … LIMIT 10` 행에도 "pgvector 판 · `hnsw.iterative_scan`"을 1차 확인으로 넣는다(지금은 표 아래 한 줄로 적었다) | 실험 기록과 표의 칸을 바꾸는 일이라 남긴다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 2 · 낡음 4 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

(질문정답 2 = 정리 글 631 · 정답 72. 낡음 4 = 정리 글 258 · 393 · 112, 정답 39.)

### 26-ai-incidents

본 것: `2-summary.md` 332줄 · `1-question.md` 18줄 · `3-answer.md` 75줄. 사건 1 · 2 · 3 의 인용 · 날짜 · 수치 · 항 번호는 원문과 같다(Mata 결정문 43쪽 · Anthropic 사후 분석 · Greshake 외 v2). `sticky.py` 는 발췌대로 다시 짜서 돌렸고 네 줄의 범위가 글과 같다. 사건 4 는 원문을 열지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:331 | 낡음 | 근거에 한 줄: 2026-12-23 다시 대조 — Mata · Anthropic · Greshake 는 그대로 · CRT 공식 페이지는 이날 자동 요청에 403 이라 사건 4 는 다시 대조하지 못함 | `curl` 로 CRT 결정 페이지(`index.do` · `?iframe=true` · `document.do`)와 CanLII 사본이 모두 403(봇 차단 쪽) | 고침 |
| `2-summary.md`:27 | 이해 | "7·11절 지식이 규정과 다름" → "6·7·11절" | 같은 글의 「네 사건을 나란히」 표가 사건 4 를 25 의 "6·7·11"로 적는다 | 고침 |
| `2-summary.md`:44 · 49 · 50 | 이해 | 법률 용어 셋을 한 번씩 풀어 씀: Order to Show Cause(제재하지 않을 이유를 대라는 명령) · Rule 11(연방민사소송규칙 11조 — 제출 서면의 정확성을 변호사에게 지우는 규칙) · jointly and severally(연대하여) | 설명 없이 나온 용어. 결정문 첫 문단: "existing rules impose a gatekeeping role on attorneys to ensure the accuracy of their filings. Rule 11, Fed. R. Civ. P." | 고침 |
| `2-summary.md`:89 · 94 | 이해 | XLA:TPU(각주 1 의 풀이) · bf16(16비트 부동소수) · fp32(32비트)를 한 번씩 풀어 씀 | 사후 분석 각주 1: "XLA:TPU is the optimizing compiler that translates XLA High Level Optimizing language … to TPU machine instructions" · 본문 "bf16 (16-bit floating point)" · "fp32 (32-bit)" | 고침 |
| `2-summary.md`:167 | 이해 | RLHF · "Whack-A-Mole" 을 한 번씩 풀어 씀 | 설명 없이 나온 약어와 직역하지 않은 관용구 | 고침 |
| `2-summary.md`:91 | 구조 | ③ 시작일의 풀이(개요의 "August 25 and 26"과 심층 설명의 "August 26")가 표 아래 따로 있다. 안: 표의 "2025-08-25(배포)" 칸에 "아래 풀이" 표시를 둔다 | 표의 칸을 바꾸는 일이라 남긴다 | 제안 |
| `2-summary.md`:193 ~ 204 · `3-answer.md` 정답 8 | 사실 | 사건 4 의 인용 · 항 번호(3 · 11 · 14 · 15 · 16 ~ 17 · 22 · 27 · 28 · 29 · 44) · 금액($812.02 = $650.88 + $36.14 + $125 · 청구 $880) | CRT 공식 페이지와 CanLII 가 모두 403 — 글이 2026-10-08 에 읽은 그대로 두었다 | 확인하지 못함 |
| `3-answer.md` 정답 8 의 첫 줄 | 질문정답 | "사실상 챗봇이 별개의 법적 주체라는 주장"이 정답에만 있고 정리 글 201줄에는 없다. 안: 원문 27항을 다시 연 뒤 그 문장을 정리 글에 옮긴다 | 원문을 열지 못해 정리 글에 옮기지 않았다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 7 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

(이해 7 = 27 · 44 · 49 · 50 · 89 · 94 · 167 의 일곱 줄.)

### 묶음 05 의 합과 다음 묶음이 알아야 할 것

합: 본 줄 2,662 · 사실 0 · 질문정답 5 · 낡음 14 · 이해 15 · 문장 1 · 제안 7 · 확인하지 못함 2. 질문의 글은 여섯 주제 모두 그대로다. 검사: 검사기 테스트 301 · 동기화 테스트 35 통과 · `check_notes.py --all` 869 PASS / 0 FAIL · 생성 문서 같음. 이 영역의 주제 26개를 모두 봤다.

- **OTel GenAI 문서의 자리**: `docs/gen-ai/` 아래 `gen-ai-spans.md` · `gen-ai-token-metrics.md` · `gen-ai-metrics.md` · `anthropic.md` 는 2026-12-16 부터 없다. 가로지르는 안내(원문 기록 · 토큰 집계)는 `docs/README.md`, 스팬 · 지표의 정의는 `docs/gen-ai/registry/spans/` · `registry/metrics/`, 제공자별 규약은 `docs/<제공자>/README.md` 에 있다. `finish_reasons` 에 `interrupted` 가 생겼고 추론 지연의 버킷 경계가 바뀌었다.
- **Anthropic "Rate limits"**: 캐시 인지 ITPM 에 예외 모델이 없다. **OpenAI "Prompt caching"**: 읽기 0.05배인 모델이 다섯이다.
- **CRT(브리티시컬럼비아 민사 분쟁 해결 재판소)와 CanLII 는 `curl` 요청을 막는다** — Moffatt v. Air Canada 를 인용한 글은 다시 대조하지 못한다.
- 되풀이된 꼴: 색인 글(25)이 leaf 의 바뀐 사실을 따라가지 못함(leaf 를 고친 뒤 색인을 한 번 훑는다) · 정답에만 있는 항목(21 · 22 · 26 에서 하나씩) · 글 안의 번호 가리킴이 어긋남("1절" · "②③" · "위 표") · 풀이 없이 나온 약어(SSE · RLHF · bf16)와 법률 용어 · 근거로 든 저장소 문서의 주소가 사라짐.
