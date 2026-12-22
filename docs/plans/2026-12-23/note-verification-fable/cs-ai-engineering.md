# cs/ai-engineering — 학습 글 검증 기록

- 무엇을: `cs/ai-engineering/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 영역의 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처의 원문을 `curl` · `gh api` 로 받아 글자 그대로 대조했다(받은 날 2026-12-23). 실험의 수치는 Python 으로 다시 계산했다(Docker 는 쓰지 않았다 — 이 PC 의 Java 는 8 이라 Java 21 코드는 돌리지 못하고 읽어서 확인했다).
- 고친 것: 명세의 "바로 고친다"에 드는 것만. 제목 · 질문 번호 · 질문의 글 · 파일 이름은 그대로다. 받아 둔 원문은 `~/.cache/claude-worktrees/deploy-study-note/review/vf-src/ai-engineering/` 에 있다.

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

다시 계산한 것(`review/vf-tmp/ai-engineering/verify.py`): 01 의 0.75 · 65536 = 655×100 + 36 · 02 의 실험 A(기울기 셋 · 버그 값) · 실험 B(다섯 학습률의 궤적 · 470 · 471걸음) · 손실 감시의 창 5 · 창 20 출력 · 실험 C(네 사슬) · 03 의 1.304 · 3.68 · 7.2452 · 2.6917 · 0.4840 · 3.95 · 27.631 · log-softmax 세 줄 · 04 의 Sennrich 병합 열 번 · 바이트 수 · 05 의 pgvector 값 아홉. 모두 글의 수치와 같았다.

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
