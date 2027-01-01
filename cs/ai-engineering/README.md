# AI 엔지니어링 — `cs/ai-engineering/` 커리큘럼

> **생성 문서** — `docs/plans/2026-09-27/cs-fundamentals-roadmap/curriculum.md` §22에서 `scripts/notes/gen_area_readme.py`로 만든다. 직접 고치지 말고 커리큘럼을 고친 뒤 재실행한다.
> 번호 = 권장 학습 순서. 상태: `미작성` · `원고 있음` · `초안(Claude)` · `검수 완료`. ⚠ 깨지면·🔧·📚 세부는 커리큘럼 본문에 있다.
> 현황: 미작성 0 · 원고 있음 0 · 초안(Claude) 43 · 검수 완료 0

> **범위**: 백엔드 개발자가 LLM을 **느리고 비싸고 비결정적인 외부 의존성**으로 호출·서빙·검색·평가·보호하는 데 필요한 것. 원리(학습·어텐션·디코딩)는 이 목적에 필요한 동작 수준까지만 다룬다. **다루지 않는 것**: 비전·음성·강화학습·이미지 생성·정렬(alignment) 연구, 모델 사전학습, 특정 SDK·프레임워크 사용법. 다 읽으면 "잘린 응답·같은 입력 다른 답·첫 토큰 지연·429 폭주·검색 품질 붕괴·평가 점수 흔들림·간접 인젝션"을 증상으로 보고 원인 leaf를 짚을 수 있어야 한다.
> **단일 출처**(여기서 반복하지 않고 링크만): 엔트로피 = math/14 · 코사인·내적 = math/13 · 경사 하강 = data-analysis/22 · BM25·분석기 = database/46 · 백분위·히스토그램 = data-analysis/05 · 큐잉·리틀 법칙 = math/10 · 신뢰구간·검정 = data-analysis/08·09 · 타임아웃·재시도·서킷·멱등 = reliability/05·06·10·13 · 토큰 버킷 = reliability/11.
> **빠르게 바뀌는 사실**(API 동작·한도·가격·명세 버전)은 노트마다 확인 날짜를 적는다. 이 절의 📚 확인일은 2026-10-08이다. AIEFS(rohitg00/ai-engineering-from-scratch)는 근거로 쓰지 않고 "실습 참고" 링크로만 쓴다(report §5c 링크 금지 목록 준수).
> 뼈대: Jurafsky–Martin 『Speech and Language Processing』 3판 초안(2026-08-19판 — 2장 Words and Tokens·3장 N-gram LM·5장 Embeddings·6장 Neural Networks·7장 Transformers and Pretraining·8장 Post-training·11장 Information Retrieval and RAG), Goodfellow·Bengio·Courville 『Deep Learning』(2016 — 3.13·5장·6.2·6.5·8장), Vaswani 외 2017, Kwon 외 SOSP 2023(vLLM), Lewis 외 NeurIPS 2020(RAG), Zheng 외 NeurIPS 2023(LLM-as-a-judge), MCP 명세 2026-07-28, OWASP Top 10 for LLM Applications 2025, OpenTelemetry GenAI semantic conventions.

## 22.1 학습의 최소 원리

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 01 | `ml-in-one-page` | 학습 = 손실 최소화. 학습·검증·테스트 분리, 과적합·과소적합, 데이터 누설. 백엔드 독자가 "모델 품질 숫자"를 읽기 위한 최소 | 필수 | 초안(Claude) | [01-ml-in-one-page](01-ml-in-one-page/) |
| 02 | `gradient-descent-and-backprop` | 연쇄 법칙과 역전파(역방향 자동 미분), 학습률과 발산. 경사 하강 자체는 data-analysis/22 단일 출처 | 권장 | 초안(Claude) | [02-gradient-descent-and-backprop](02-gradient-descent-and-backprop/) |
| 03 | `cross-entropy-and-perplexity` | 교차 엔트로피 = 음의 로그우도(NLL), perplexity = exp(토큰당 평균 NLL). 토큰 단위가 다르면 비교할 수 없다. 엔트로피 정의는 math/14 단일 출처 | 권장 | 초안(Claude) | [03-cross-entropy-and-perplexity](03-cross-entropy-and-perplexity/) |

## 22.2 모델이 텍스트를 다루는 방식

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 04 | `tokenization-and-token-cost` | BPE·바이트 수준 BPE. 같은 뜻이라도 언어(한국어 vs 영어)·토크나이저마다 토큰 수가 다르다. 토큰 = 과금 단위·문맥 한도 단위·생성 시간 단위 | 필수 | 초안(Claude) | [04-tokenization-and-token-cost](04-tokenization-and-token-cost/) |
| 05 | `embeddings-and-similarity` | 임베딩 = 텍스트 → 고정 길이 벡터. 코사인·내적·L2의 관계(정규화하면 순위가 같다). 임베딩 모델 교체 = 벡터 공간 교체. 코사인 정의는 math/13 단일 출처 | 필수 | 초안(Claude) | [05-embeddings-and-similarity](05-embeddings-and-similarity/) |
| 06 | `transformer-and-attention` | 셀프 어텐션 softmax(QKᵀ/√d)V, 멀티헤드, 인과 마스크, 위치 정보 — 동작 수준. 문맥 길이에 대해 어텐션 연산·메모리가 제곱으로 늘어난다 | 권장 | 초안(Claude) | [06-transformer-and-attention](06-transformer-and-attention/) |
| 07 | `decoding-and-nondeterminism` | 로짓 → softmax → temperature·top-k·top-p(nucleus) 샘플링, greedy. 같은 입력 다른 출력의 두 원인: 샘플링, 그리고 서버 배치 구성에 따라 달라지는 수치 연산 | 필수 | 초안(Claude) | [07-decoding-and-nondeterminism](07-decoding-and-nondeterminism/) |
| 08 | `kv-cache-and-inference-memory` | 프리필(프롬프트 전체를 병렬 처리) vs 디코드(토큰 하나씩). KV 캐시 크기 = 2 × 층 × KV 헤드 × 헤드 차원 × 원소 바이트 × 토큰 수. MQA·GQA로 KV 헤드를 줄인다 | 권장 | 초안(Claude) | [08-kv-cache-and-inference-memory](08-kv-cache-and-inference-memory/) |

## 22.3 서빙과 호출

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 09 | `inference-serving-and-batching` | 요청 단위 배칭 vs 반복(iteration) 단위 연속 배칭, 페이지드 KV(고정 크기 블록 할당), 청크 프리필, 프리필·디코드 분리 배치 | 심화 | 초안(Claude) | [09-inference-serving-and-batching](09-inference-serving-and-batching/) |
| 10 | `inference-latency-metrics` | TTFT(첫 토큰까지)·TPOT(첫 토큰 이후 토큰당)·ITL(연속 스트림 출력 사이)·종단 지연·goodput(지연 목표 달성률을 지키며 받을 수 있는 최대 요청률 — DistServe). 도구·규약마다 정의가 다르다 | 필수 | 초안(Claude) | [10-inference-latency-metrics](10-inference-latency-metrics/) |
| 11 | `llm-api-client-contract` | LLM 호출 클라이언트 계약: SSE 스트리밍 이벤트, 스트림 중간 오류, 타임아웃 층위(첫 토큰·토큰 사이·전체), 429·529/503과 Retry-After, 중단 사유 확인, 토큰·비용 상한 | 필수 | 초안(Claude) | [11-llm-api-client-contract](11-llm-api-client-contract/) |
| 12 | `prompt-and-semantic-caching` | 제공자 프롬프트(프리픽스) 캐시 — 정확히 같은 접두만 적중, TTL, 쓰기 비용 — vs 애플리케이션 의미 캐시 — 임베딩 유사도 임계값으로 적중, 오적중 위험 | 권장 | 초안(Claude) | [12-prompt-and-semantic-caching](12-prompt-and-semantic-caching/) |
| 13 | `model-routing-and-fallback` | LLM 게이트웨이, 난이도·비용 라우팅과 캐스케이드, 제공자·모델 폴백, 서킷 브레이커, 폴백 모델의 형식·품질 차이 | 권장 | 초안(Claude) | [13-model-routing-and-fallback](13-model-routing-and-fallback/) |
| 14 | `structured-output-and-tool-calling` | JSON 스키마로 출력 형식 강제(제약 디코딩) vs 프롬프트로 부탁하기, 검증 실패·거부·잘림 처리, 도구 호출 계약(이름·인자 스키마·결과) | 필수 | 초안(Claude) | [14-structured-output-and-tool-calling](14-structured-output-and-tool-calling/) |

## 22.4 검색 증강 생성(RAG)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 15 | `rag-pipeline` | 수집 → 청킹 → 임베딩 → 검색 → 프롬프트 조립 → 출처 표기. 파라미터 지식(모델 가중치) vs 비파라미터 지식(검색 인덱스) | 필수 | 초안(Claude) | [15-rag-pipeline](15-rag-pipeline/) |
| 16 | `vector-index-ann` | 전수(정확) 검색 vs 근사 최근접(ANN): HNSW(계층 근접 그래프)·IVFFlat(군집 목록). recall·지연·메모리·구축 시간의 절충, pgvector 파라미터(m·ef_construction·ef_search, lists·probes), 필터와의 상호작용 | 필수 | 초안(Claude) | [16-vector-index-ann](16-vector-index-ann/) |
| 17 | `hybrid-search-and-reranking` | 어휘 검색(BM25)과 밀집 검색(벡터)의 결합. 점수 척도가 달라 순위로 합성(RRF), 교차 인코더 재순위. BM25 식은 database/46 단일 출처 | 권장 | 초안(Claude) | [17-hybrid-search-and-reranking](17-hybrid-search-and-reranking/) |
| 18 | `index-freshness-and-reembedding` | 원천이 바뀌면 재청킹·재임베딩·재색인, 삭제 전파, 임베딩 모델 교체 시 이중 색인 후 전환, 신선도 지연 감지 | 권장 | 초안(Claude) | [18-index-freshness-and-reembedding](18-index-freshness-and-reembedding/) |

## 22.5 평가·에이전트·보안·운영

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 19 | `llm-evaluation` | 평가셋 설계(골든셋·회귀셋), 정답 일치·루브릭·LLM 판정자, 판정자 편향(위치·장황함·자기 선호), 신뢰구간과 짝지은 비교, 배포 전 회귀 게이트 | 필수 | 초안(Claude) | [19-llm-evaluation](19-llm-evaluation/) |
| 20 | `agent-loop-and-tool-safety` | 에이전트 = 모델이 다음 도구 호출을 고르는 루프. 종료 조건·턴·토큰·시간 예산, 관측 정리, 부작용 도구의 멱등 키·사람 확인·최소 권한, 고정 경로 워크플로와의 선택 | 필수 | 초안(Claude) | [20-agent-loop-and-tool-safety](20-agent-loop-and-tool-safety/) |
| 21 | `mcp-protocol` | MCP = JSON-RPC 2.0 위의 도구·리소스·프롬프트 제공 규약. 2026-07-28판 무상태화(초기화 핸드셰이크·세션 제거, 요청마다 `_meta`로 버전·능력 전달), server/discover, 캐시 가능 결과(ttlMs·cacheScope), 오류 코드 할당 정책 | 권장 | 초안(Claude) | [21-mcp-protocol](21-mcp-protocol/) |
| 22 | `prompt-injection-and-llm-security` | 신뢰 경계: 지시와 데이터가 같은 채널(프롬프트)에 섞인다. 직접·간접 인젝션, 모델 출력도 신뢰하지 않기, 과도한 에이전시, 시스템 프롬프트 유출, 무제한 소비, 개인정보. 방어 원리 중심 | 필수 | 초안(Claude) | [22-prompt-injection-and-llm-security](22-prompt-injection-and-llm-security/) |
| 23 | `llm-observability-and-cost` | OTel GenAI 스팬·지표(gen_ai.* — 모델·토큰 사용량·TTFT), 요청 단위 비용 귀속(입력·캐시 쓰기·캐시 읽기·출력 토큰), 프롬프트·응답 기록과 개인정보, 품질 신호 | 권장 | 초안(Claude) | [23-llm-observability-and-cost](23-llm-observability-and-cost/) |
| 24 | `fine-tuning-vs-rag-decision` | 지식은 검색(RAG), 형식·말투·작업 방식은 프롬프트나 파인튜닝. LoRA(저랭크 어댑터)·QLoRA 개념, 선택 기준(갱신 빈도·출처 표기·비용·평가 데이터) | 심화 | 초안(Claude) | [24-fine-tuning-vs-rag-decision](24-fine-tuning-vs-rag-decision/) |

## 22.6 영역 마감

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 25 | `ai-symptom-index` | 역색인: 응답이 잘림·JSON 파싱 실패, 같은 입력 다른 답, 첫 토큰이 늦음·스트림 멈칫, 429가 안 끝남, 비용 급증, 검색이 엉뚱함·결과 수 부족, 모델 교체 뒤 품질 붕괴, 평가 점수 흔들림, 에이전트 반복, 모델이 문서 속 지시를 따름 | 필수 | 초안(Claude) | [25-ai-symptom-index](25-ai-symptom-index/) |
| 26 | `ai-incidents` | 실사건: Mata v. Avianca(2023 — 생성된 가짜 판례 인용 제재) · Anthropic 응답 품질 저하 3중 버그(2025-08~09 — 문맥 길이 라우팅 오류·TPU 출력 손상·근사 top-k 컴파일러 버그) · Greshake 외 간접 인젝션 시연(2023 — 실제 LLM 통합 앱) · Moffatt v. Air Canada(2024 — 챗봇 오안내 배상) | 권장 | 초안(Claude) | [26-ai-incidents](26-ai-incidents/) |

## 22.7 로컬 모델 운영 (2026-12-23 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 27 | `quantization-and-model-formats` | 양자화 = 가중치를 "스케일 × 작은 정수"로 줄여 저장. 크기 = 가중치 수 × 가중치당 비트(bpw) ÷ 8, 블록마다의 스케일(`Q4_K` = 4.5 bpw), 등급 이름은 섞음(`Q4_K_M` ≈ 4.89 bpw), GGUF = 메타데이터 + 정렬된 텐서, 손실은 같은 모델의 FP16 대비 ΔPPL·KL로, GPU 서빙 쪽의 GPTQ·AWQ·FP8(W·A 표기). 읽는 자리: 08 뒤, 09 앞 | 권장 | 초안(Claude) | [27-quantization-and-model-formats](27-quantization-and-model-formats/) |
| 28 | `local-model-serving-operations` | 로컬 런타임(llama.cpp 서버·Ollama·vLLM)의 손잡이. 문맥 길이는 셋(학습된 길이·서버가 잡은 길이·요청의 프롬프트+출력), 넘친 프롬프트는 거절(400)하거나 앞을 버리고 200, 병렬 수와 문맥은 곱(`llama-server`는 나누고 Ollama는 곱한다), 유지 시간이 지나면 내려가고 첫 요청이 적재를 기다림, 넘치는 몫은 CPU로, 채팅 템플릿 = `messages` → 문자열, OpenAI 호환은 부분집합. 읽는 자리: 09 뒤, 10 앞 | 권장 | 초안(Claude) | [28-local-model-serving-operations](28-local-model-serving-operations/) |

## 22.8 에이전트의 문맥과 기억 (2026-12-23 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 29 | `context-engineering-and-agent-memory` | 문맥 = 한정된 예산. 창은 넘으면 오류가 나는 딱딱한 한도, 회상은 그 전부터 떨어지는 무른 한도(context rot). 덜어내는 자리 넷: 들어오기 전(도구 출력 상한·필요할 때 불러오기), 들어온 뒤(오래된 도구 결과 지우기·컴팩션), 문맥 밖(노트·기억 파일), 따로 떼기(서브에이전트). 지우기·요약은 프리픽스 캐시를 깬다. 단기 기억 = 문맥 안, 장기 기억 = 문맥 밖 + 고르기(최근성·중요도·관련도), 잊기 = 만료·갱신·감쇠. 읽는 자리: 20 뒤, 21 앞 | 권장 | 초안(Claude) | [29-context-engineering-and-agent-memory](29-context-engineering-and-agent-memory/) |

## 22.9 에이전트 평가 (2026-12-23 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 30 | `agent-evaluation` | 평가의 단위 = 과제 × 시도. 시도는 기록(궤적 — 걸어온 길)과 결과(환경에 남은 상태)를 남긴다. 채점기 셋(코드·모델·사람), 걸어온 길이 아니라 만든 것을 채점하고 결과에 남지 않는 정책만 기록에서 단언. pass@k = k번 중 한 번 이상, pass^k = k번 모두 — 과제별로 구해 평균(조합 식 추정). 능력 평가(낮게 시작)와 회귀 평가(거의 100%)·졸업·포화. 모의 사용자와 여러 턴 평가는 끝난 뒤의 상태로 채점. 점수를 믿기 전에 기록을 읽어 실패를 에이전트·과제·채점기·환경으로 가른다. 읽는 자리: 20 뒤(19 선수) | 권장 | 초안(Claude) | [30-agent-evaluation](30-agent-evaluation/) |

## 22.10 신경망의 층 (2026-12-23 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 43 | `neural-network-layers` | 층 하나 = `W·x + b`(파라미터 `n_in × n_out + n_out`). 활성화 함수가 없으면 쌓아도 선형 층 하나(XOR). 포화하는 sigmoid·tanh와 하지 않는 ReLU·GELU. 잔차 연결 `x + F(x)` — 층은 차이만 배우고 기울기 인자에 1이 더해진다(열화 문제, 차원이 같아야 함). 층 정규화 = 벡터 하나를 그 벡터의 평균·표준편차로(배치와 무관, 학습·추론 같은 계산). 트랜스포머 블록 = 어텐션·피드포워드를 잔차와 층 정규화로 감싼 것(뒤 정규화·앞 정규화). 파라미터 수는 모양에서 — 블록 하나 약 `12d²`, 묶인 가중치는 한 번, 버퍼는 세지 않는다(GPT-2 small 124,439,808). 읽는 자리: 02 뒤, 03 앞 | 권장 | 초안(Claude) | [43-neural-network-layers](43-neural-network-layers/) |

## 22.11 프롬프트의 구조 (2026-12-23 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 42 | `prompt-anatomy-and-instruction-design` | 프롬프트 = 도구 정의 · 시스템 프롬프트 · 메시지의 구획이고 모델이 받는 것은 토큰 열 하나. 역할은 출처의 표시 — 애플리케이션의 지시(`system` · `developer`)가 `user`보다 앞서고 도구 결과 · 인용문에는 기본으로 권한이 없다(학습된 행동이지 강제가 아님). 시스템 프롬프트의 구획(역할 · 지시 · 예시 · 맥락)과 차례 — 같은 것을 앞에, 질문을 끝에. 예시 넣기(few-shot)는 가중치를 바꾸지 않고 형식을 가르치지만 수 · 차례 · 레이블 구성이 답의 분포를 민다(내용 없는 입력으로 잰다). 형식을 말로 부탁한 것은 보장이 아니다(프리필은 모델에 따라 400, 보장은 14편). 프롬프트는 배포되는 코드 — 배포 단위 = 프롬프트의 판 × 모델 스냅샷 × 디코딩 설정. 읽는 자리: 10 뒤, 11 앞 | 권장 | 초안(Claude) | [42-prompt-anatomy-and-instruction-design](42-prompt-anatomy-and-instruction-design/) |

## 22.12 에이전트의 격리 · 권한 · 신원 (2026-12-23 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 32 | `agent-sandboxing-permissions-and-identity` | 통제는 둘 — 승인은 실행 전에 호출의 글자를 보고, 격리는 실행 중에 프로세스가 닿는 파일 · 연결을 막는다. 규칙은 거부 → 묻기 → 허용의 첫 일치(하네스가 집행, 모델이 아님)이고 권한 단계가 기본 동작을 정한다. 많이 물으면 승인 피로 — 경계 안은 묻지 않고, 경계를 넘을 때 묻을지 거부할지를 정한다. 파일과 나가는 길을 함께 가두고 자격 증명은 경계 밖에(격리가 덮지 않는 내장 도구 · 로컬 MCP 서버). 사용자를 대신하는 호출 = 받은 토큰을 넘기지 않고 토큰 교환(`sub` = 사용자 · `act` = 에이전트 · `aud` = 하류 · 좁힌 범위). 도구 정의는 프롬프트 — 도구 중독 · 러그 풀 · 섀도잉, 승인은 내용의 지문에. 기억 오염 = 세션을 넘어 남는 인젝션, 쓰기에 출처를 단다. 읽는 자리: 22 뒤(security/32 뒤) | 권장 | 초안(Claude) | [32-agent-sandboxing-permissions-and-identity](32-agent-sandboxing-permissions-and-identity/) |

## 22.13 에이전트 워크플로의 꼴과 여러 에이전트 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 31 | `agent-workflow-patterns-and-multi-agent` | 꼴을 가르는 물음 = 다음 걸음을 누가 정하나. 코드가 정하는 꼴(이어 붙이기 + 게이트 · 갈래 · 병렬의 나누기와 투표)과 모델이 정하는 꼴(평가자와 고치는 쪽 · 오케스트레이터와 워커). 이어 붙인 걸음의 성공률은 곱(0.90⁵ ≈ 59%), 게이트가 그 곱을 끊는다. 투표는 절반보다 자주 맞을 때, 따로 틀리는 만큼만. 서브에이전트 = 문맥 나누기 — 깨끗한 창 · 위임 글(목표 · 출력 형식 · 도구 · 경계) · 요약만 돌아옴, 긴 일은 재전송이 줄고 짧은 일은 나누는 값이 더 든다. 넘겨주기는 대화의 주인을 바꾸고 도구로 부르기는 바꾸지 않는다 — 받는 쪽은 넘어온 것만 안다. 독립인 읽기는 나누기 쉽고 서로 맞아야 하는 쓰기는 엇갈린 결정으로 깨진다. A2A = 안이 보이지 않는 에이전트에 작업 단위로 맡기는 규약(에이전트 카드 · 작업 상태 · `SendMessage`의 멱등성은 MAY). 읽는 자리: 20 뒤 | 권장 | 초안(Claude) | [31-agent-workflow-patterns-and-multi-agent](31-agent-workflow-patterns-and-multi-agent/) |

## 22.14 RAG 평가 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 33 | `rag-evaluation` | 끝 정답률 하나는 어느 단계가 틀렸는지 말해 주지 않는다 — 검색된 목록과 생성된 답을 따로 잰다. 검색 지표는 보는 것이 다르다: hit@k(하나라도) · recall@k(다 왔나) · MRR(첫 정답의 자리) · nDCG(등급과 자리 전체, 이득 ÷ log2(순위 + 1)). 판정하지 않은 문서는 무관으로 세져 판정 표를 만든 검색기에 유리하다(풀링 · Hole@k). 생성 지표 셋 — 충실도(답 ↔ 문맥, 받쳐진 주장 ÷ 전체 주장) · 답 관련성(답 ↔ 질문) · 정답 일치(답 ↔ 기준 답)는 서로를 대신하지 못한다(충실하게 틀린 답 · 근거 없이 맞은 답). 출처는 형식과 내용을 따로 — 출처 재현율 · 정밀도. 판정자로 낸 지표는 사람 표본과의 일치율과 함께. 평가셋의 문항 = 질문 · 정답 청크 ID · 기준 답 · 유형(답 없는 질문 포함) + 말뭉치의 판. 틀린 문항은 처음 끊긴 단계(색인 · 검색 · 조립 · 생성 · 거절)에 세고 근거 없이 맞은 것은 따로 센다. 읽는 자리: 19 뒤 | 권장 | 초안(Claude) | [33-rag-evaluation](33-rag-evaluation/) |

## 22.15 AI 위험 관리와 공정성 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 34 | `ai-risk-governance-and-fairness` | 위험 = 해의 확률 × 심각도이고 등급은 모델의 종류가 아니라 용도가 정한다. EU AI Act의 네 층(금지 · 고위험 · 투명성 의무 · 그 밖)과 따로 가는 범용 AI 모델의 의무, 제공자와 배포자. 고위험의 요건(위험 관리 · 데이터와 편향 점검 · 기록 · 투명성 · 사람의 감독 · 정확성)과 단계별 적용 날짜 — 규정 (EU) 2026/1744가 부속서 III 고위험을 2027-12-02로 옮겼다. 한국 인공지능기본법의 고영향 인공지능. NIST AI RMF의 네 기능(GOVERN · MAP · MEASURE · MANAGE) — 자발적 틀이고 위험 허용 한도는 정해 주지 않는다. 편향이 들어오는 일곱 자리(역사적 · 표현 · 측정 · 집계 · 학습 · 평가 · 배치). 공정성 기준(승인율 · TPR과 FPR · PPV)은 기저율이 다르면 함께 만족되지 않는다 — 어떤 오류가 누구에게 해인지로 고른다. 보호 속성을 빼도 대리 변수가 남고, 평가에는 보호 속성이 필요하다. 특성 기여도(섀플리 값)는 모델의 계산을 설명할 뿐 정당성을 말하지 않는다. 사람의 감독은 사람이 실제로 판단할 때에만 감독(자동화 편향). 읽는 자리: 22 뒤 | 권장 | 초안(Claude) | [34-ai-risk-governance-and-fairness](34-ai-risk-governance-and-fairness/) |

## 22.16 추론 모델과 생각 예산 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 35 | `reasoning-models-and-thinking-budget` | 추론 모델은 답 앞에 생각 토큰을 쓴다 — 생각도 같은 디코딩 고리의 출력 토큰이고 서버의 파서가 칸을 가른다. 한 주머니: 지금 요청의 생각은 출력 상한에 세지고 문맥 창을 쓰고 출력 요율로 과금된다(숨겨도 같다), 다시 보내진 생각은 입력. 상한이 생각에 다 쓰이면 HTTP 200에 빈 답이고 알려 주는 것은 중단 사유뿐. 손잡이 셋(고정 예산 · 노력 수준 · 적응형)은 호스팅 API에서는 목표이지 한도가 아니고 딱딱한 한도는 출력 상한 하나 — 예산을 줄여도 출력 합계는 줄지 않을 수 있다. 끄기는 모델마다 다르고, 샘플링 · 강제 도구 호출 · 멈춤 문자열 · 프롬프트 캐시의 규칙도 함께 본다. 첫 토큰과 첫 답 글자는 다른 시각 — 타임아웃은 글이 아니라 이벤트로 잰다. 생각 블록(요약 또는 빈 글 + 서명)은 받은 그대로 돌려보내고 도구 고리에서는 필수. 앞 차례의 생각을 간직할지는 모델 · 템플릿이 정한다. 읽는 자리: 07 뒤 | 권장 | 초안(Claude) | [35-reasoning-models-and-thinking-budget](35-reasoning-models-and-thinking-budget/) |

## 22.17 멀티모달 입력과 문서 이해 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 36 | `multimodal-inputs-and-document-understanding` | 이미지는 패치로 잘려 글과 같은 토큰 열에 들어간다 — 토큰 수를 정하는 것은 픽셀 수와 모델의 규칙(28픽셀 패치 · 해상도 등급 · `detail` · `media_resolution`)이고 파일 바이트가 아니다. 압축은 요청의 크기만 줄인다. 한도를 넘는 이미지는 서버가 말없이 줄인다 — 스캔 해상도를 올려도 모델이 보는 해상도는 상한에서 멈추고(표준 등급의 A4 한 쪽 ≈ 112 DPI), 작은 글씨는 오리거나 나눠 보낸다. 해상도가 모자라면 모델은 대개 꼴이 맞는 틀린 값을 적는다(좁은 구간에서 무너지고 그 사이에서는 일부만 틀림) — 읽은 값에는 내용 검사. PDF는 그리기 명령 — 글 뽑기는 읽는 차례 · 표의 빈 칸 · 글 층 없는 스캔본(0글자)에서 오류 없이 깨진다. PDF를 통째로 주면 쪽마다 이미지 토큰 + 글 토큰이 질문마다 든다. RAG로 넘기는 세 길(글 층 뽑기 · 수집 때 옮겨 적기 · 쪽 이미지 색인)은 값을 치르는 때와 조용히 틀리는 자리가 다르다. 입력으로서의 이미지 · 문서까지만. 읽는 자리: 14 뒤 | 권장 | 초안(Claude) | [36-multimodal-inputs-and-document-understanding](36-multimodal-inputs-and-document-understanding/) |

## 22.18 가드레일과 콘텐츠 검사 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 37 | `guardrails-and-content-moderation` | 가드레일은 모델 밖에서 입력 · 출력 · 도구 호출을 검사하는 분류기다 — 자리마다 보는 것이 달라 서로를 대신하지 못하고, 성공 확률을 낮출 뿐 권한 통제를 대신하지 못한다. 검사기의 종류(규칙 · 작은 분류 모델 · 안전 분류 LLM · 관리형 API · 범용 LLM)와 각각 잘 틀리는 자리 — 낱말 목록은 뜻을 못 보고, 분류 모델은 지원하지 않는 언어에서 점수 분포가 달라질 수 있다. 검사기가 내는 것은 점수이고 행동(통과 · 기록 · 가리기 · 사람 검토 · 차단)은 범주마다 두 잘못의 값으로 정한다. 유해 요청이 드물면 차단의 대부분이 오탐이 되기 쉽고(기저율), 층을 쌓으면 오탐은 쌓이며 놓침은 검사기들이 다르게 틀릴 때에만 곱해진다. 검사의 자리가 첫 글자의 시각을 정한다 — 검사한 뒤 보내면 늦고 보내면서 검사하면 걸리기 전의 글이 나간다. 덩어리 크기는 지연 · 새는 양 · 경계의 놓침을 함께 움직인다(겹침 = 패턴 길이 − 1). 막힌 신호의 꼴은 제공자마다 다르고(200의 중단 사유 · 400), 막힌 차례는 기록에서 빼며, 막혀도 그때까지의 토큰 값은 치른다. 검사기가 답하지 않을 때의 닫힌 실패와 열린 실패. 읽는 자리: 22 뒤 | 권장 | 초안(Claude) | [37-guardrails-and-content-moderation](37-guardrails-and-content-moderation/) |

## 22.19 온라인 평가와 피드백 루프 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 38 | `online-evaluation-and-feedback-loops` | 배포한 뒤에 실제 요청으로 품질을 재는 길은 보는 것이 달라 서로를 대신하지 못한다 — 오프라인 평가(평가셋 밖을 못 봄) · 운영 감시(닿은 뒤에야 앎) · 사용자 피드백(드물고 스스로 나선 사람의 것) · A/B(배포한 변경만 · 느림) · 그림자 비교(사용자의 반응이 없음). 좋아요 비율은 누른 사람 가운데의 비율이어서 만족도의 추정값이 아니고 피드백 화면을 바꾸면 품질과 상관없이 움직인다 — 누른 비율과 표 수를 함께 본다. 명시 신호는 분명하지만 드물어 같은 차이를 알아보는 데 응답이 몇 배 들고, 암묵 신호(다시 생성 · 수락)는 흔하지만 화면 배치에도 움직이며 목표로 걸면 망가진다. LLM 기능의 A/B는 판(프롬프트 · 모델 · 색인)을 하나만 바꾸고 사용자나 대화 단위로 배정하며 비용과 지연을 가드레일 지표로 둔다. 그림자 비교는 출력이 비결정적이라 같은 판끼리의 바닥을 먼저 재고 달라진 수가 아니라 방향을 본다 — 판정자의 정확도가 두 판에서 같으면 차이는 (TPR + TNR − 1)배로 줄어 보인다. 드리프트는 입력 · 모델 · 맞는 답의 셋으로 나누고, 입력 감시는 뒤의 둘을 못 본다. PSI에는 표본 크기의 바닥((칸 수 − 1)(1/n + 1/m))이 있고, 유의한 것과 큰 것, 바뀐 것과 해로운 것은 다르다. 피드백을 평가셋과 다음 변경으로 되돌릴 때 내보낸 답에만 피드백이 달린다는 치우침이 함께 커진다. 읽는 자리: 23 뒤 | 권장 | 초안(Claude) | [38-online-evaluation-and-feedback-loops](38-online-evaluation-and-feedback-loops/) |

## 22.20 MCP 인가와 원격 서버 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 39 | `mcp-authorization-and-remote-servers` | 원격 MCP 서버의 인가는 401의 도전에서 시작한다 — 보호 자원 메타데이터(RFC 9728)가 인가 서버를 알려 주고, 클라이언트는 `resource` · `issuer` · PKCE 표시를 검증한 뒤에만 사용자를 보낸다(stdio 서버는 이 절차 대신 환경의 자격 증명). 처음 보는 서버에는 자기 URL을 `client_id`로 쓰는 메타데이터 문서(CIMD)가 기본이고 동적 등록은 2026-07-28판에서 폐기 예정이다. 토큰은 `resource`로 대상을 밝혀 받아 요청마다 싣고, 인가 응답의 `iss`는 코드를 보내기 전에 적어 둔 발급자와 글자 그대로 견준다. 범위는 적게 받아 403 `insufficient_scope`의 도전으로 올린다 — 다시 요청할 집합은 앞서 요청한 범위와 도전의 범위의 합집합이고 쌓는 책임은 클라이언트에 있다. 오래 걸리는 도구는 Tasks 확장의 핸들(`resultType: "task"`)로 받는다 — 만들지는 서버가 정하고, 도구 오류는 `completed`, 취소는 협조적이며, `taskId`는 추측할 수 없게 만들고 요청마다 인가를 확인한다. 도구 정의는 매 요청의 토큰이어서 줄이고 · 서버 이름을 붙여 구분하고 · 검색으로 늦게 싣는다 — 검색에 걸리지 않는 도구는 없는 도구가 된다. 읽는 자리: 21 뒤 | 권장 | 초안(Claude) | [39-mcp-authorization-and-remote-servers](39-mcp-authorization-and-remote-servers/) |

## 22.21 에이전트 하네스 — 스킬과 훅 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 40 | `agent-harness-skills-and-hooks` | 하네스는 모델 둘레에서 도구를 주고 문맥을 관리하는 층이고, 거기에 붙이는 것은 집행되는 자리로 갈린다 — 문맥에 실은 것(지시 파일 · 스킬)은 모델이 읽고 따르려 할 뿐이고 모델 밖에서 도는 것(훅 · 권한 규칙)은 모델의 판단과 무관하게 실행된다. 지시 파일은 시스템 프롬프트가 아니라 그 뒤의 메시지로 요청마다 실리며, 어느 폴더의 파일인가에 따라 실리는 때(시작할 때 · 그 폴더를 건드릴 때)와 압축 뒤에 남는지가 다르고, 합치는 크기에 상한을 두는 하네스에서는 가까운 파일이 잘린다. 스킬은 `SKILL.md`가 든 폴더로 세 단계로 실린다 — 이름과 설명은 시작할 때, 본문은 불릴 때, 자료는 읽을 때, 스크립트는 코드가 아니라 출력만. 부를지는 모델이 설명을 보고 정하므로 목록의 예산에서 설명이 빠진 스킬은 없는 스킬이 되고, 불린 본문은 대화에 남아 압축 뒤에는 한도까지만 다시 붙는다. 훅은 하네스가 정해진 사건에 실행하는 처리기로 막는 종료 코드는 2뿐이다 — 죽거나 늦는 훅은 기본으로 통과시키고(열린 실패), 실행된 뒤의 사건은 막지 못하며, 훅의 허용은 거부 규칙을 넘지 못한다. 작업 목록은 계획을 기계가 읽는 상태로 만들고, 오래 도는 작업은 끝의 정의와 진행을 파일(기능 목록 · 진행 파일 · 커밋)에 두어 새 문맥이 읽게 한다. 멈춤 훅은 모델의 말이 아니라 디스크의 상태를 보고, 연속 횟수의 상한이 채워질 수 없는 조건의 헛돌기를 끝낸다. 하네스의 조각은 모델이 못 하는 것에 대한 가정이어서 모델이 바뀌면 다시 시험한다. 읽는 자리: 20 뒤 | 권장 | 초안(Claude) | [40-agent-harness-skills-and-hooks](40-agent-harness-skills-and-hooks/) |

## 22.22 데이터셋 만들기와 합성 데이터 (2026-12-31 더함)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 41 | `dataset-engineering-and-synthetic-data` | 평가셋은 점수를 내는 자이고 학습 자료는 행동을 바꾸는 재료여서 요구가 다르다 — 평가셋을 먼저, 묶음(같은 고객 · 같은 원본) 단위로 떼어 놓고 학습 쪽만 불리고 합성한다. 고르기: 무작위로만 뽑으면 드문 조각이 비므로 조각마다 수를 정해 뽑고, 조각별 점수와 운영 몫으로 가중한 전체 점수를 함께 낸다. 레이블은 두 사람의 일치를 카파로 재고(일치율은 레이블이 쏠리면 부푼다), 평가셋의 한쪽으로 쏠린 레이블 오류는 모델의 순위를 뒤집는다. 불리기: 변형은 원본과 한 묶음이어서 불린 뒤에 나누면 시험이 일반화가 아니라 찾아내기를 재고, 부푸는 크기는 모델이 외우는 만큼이다 — 이득은 자료가 적을 때에 몰린다. 합성: 모델이 만든 자료는 흔한 쪽으로 쏠리고 틀린 것이 섞이므로(Self-Instruct의 확인에서 셋 다 맞는 예 54%) 무엇을 만들지는 목록으로 밖에서 정해 주고 닮은 것을 거르며, 만든 자료로 되풀이해 학습하면 드문 것부터 사라져 돌아오지 않는다(모델 붕괴) — 실제 자료를 남겨 섞는다. 중복: 똑같은 글은 정규화와 해시로, 거의 같은 글은 shingle의 자카드와 MinHash · 띠 나누기로 찾고 임계값은 놓치는 것과 잘못 지우는 것의 맞바꿈이다. 누설: 평가 문항마다 가장 닮은 학습 예를 찾는 검사를 두고, 프롬프트의 예시로 옮긴 문항과 공개한 문항은 더는 평가가 아니다(카나리아 문자열). 데이터셋에는 판과 출처의 기록이 있어야 점수를 견줄 수 있다. 읽는 자리: 24 뒤 | 권장 | 초안(Claude) | [41-dataset-engineering-and-synthetic-data](41-dataset-engineering-and-synthetic-data/) |
