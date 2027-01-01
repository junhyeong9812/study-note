# 로드맵의 새 주제 — data-analysis 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 32-classification-metrics-and-thresholds — 분류 지표와 임계값 (2026-12-23)

### 범위

- 혼동 행렬의 네 칸, 정밀도 · 재현율 · 오탐률 · F_β(어느 칸을 분모로 두나 · 양성 비율이 바뀔 때 그대로인 것과 바뀌는 것), ROC 곡선과 AUC(양성 비율과 무관하다는 성질의 장점과 함정), PR 곡선과 평균 정밀도(무작위 추측의 높이 = 양성 비율 · 보간), 비용으로 고르는 임계값(`p* = c_FP / (c_FP + c_FN)` · F1 최대 임계값과의 차이 · 작은 검증 집합), 확률 보정(보정 곡선 · Brier 점수 · 시그모이드 보정과 등위 회귀 · 양성 비율이 바뀔 때 확률을 옮기는 식).
- 읽는 자리는 22 뒤다. 폴더 번호는 32라 커리큘럼의 18.4 소절(관계·모델)에서 22 다음 줄에 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 28 → 29).
- 다중 분류의 평균 내기(macro · micro), 순위 지표(NDCG 등), 회귀 지표는 범위 밖이라 쓰지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(435줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합, 새 질문 없음) · `metadata.md`.
- 이 주제는 두 번에 걸쳐 썼다. 앞선 작업이 조사 · 실험 · 다섯 파일의 초안까지 하고 끊겼고, 이어받은 작업이 초안을 처음부터 읽어 받아 둔 원문과 다시 돌린 실험 출력으로 대조한 뒤 영역 목록과 이 기록을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 혼동 행렬 · 정밀도 · 재현율 · ROC · PR 곡선 · Brier · 보정을 찾았다.
- `cs/math/07`: 기저율 · 민감도 · 특이도 · PPV의 정의와 "기저율이 낮으면 알람의 대부분이 오경보"를 실험으로 다룬다. 이 주제는 민감도 = 재현율, PPV = 정밀도라고 잇기만 하고 다시 유도하지 않았다. 정밀도를 양성 비율로 적은 식도 그 글 적용 1절의 PPV 식과 같은 식이라고 적었다.
- `cs/data-analysis/22`: 로지스틱 회귀와 AUC의 정의(순위 합 · 동점 처리)를 다룬다. AUC의 뜻은 그 글을 가리키고 여기서는 성질(양성 비율과 무관 · 순위만 본다)만 썼다.
- `cs/reliability/43`: 경보 규칙의 정밀도 · 재현율을 정의하고 다중 창 번 레이트로 다룬다. 이 주제는 "알림 규칙을 분류기로 읽는다"는 한 문단만 두고 가리켰다.
- `cs/ai-engineering/19`(LLM 판정자) · `cs/ai-engineering/01`(모델 품질 숫자 읽기): 가리키기만 했다.
- `playground/cse/19-data-mining`: 한 장 안에서 정밀도 · 재현율 · F1의 정의와 혼동 행렬 손계산 실습을 짧게 다룬다. `cs/` 밖의 다른 꼴의 글이라 원고로 옮기지 않았고, 사실은 아래 출처에서 새로 확인했다. 그 글에 없고 이 주제에 있는 것: 양성 비율에 따른 변화 · ROC와 PR의 관계 · 비용으로 고르는 임계값 · 보정.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- scikit-learn 사용자 안내서(받은 날의 stable = 1.10.0, PyPI의 최신 판도 1.10.0) — "Metrics and scoring"(<https://scikit-learn.org/stable/modules/model_evaluation.html>)의 Confusion matrix · Precision, recall and F-measures · Brier score loss, "Probability calibration"(<https://scikit-learn.org/stable/modules/calibration.html>), "Tuning the decision threshold for class prediction"(<https://scikit-learn.org/stable/modules/classification_threshold.html>), `TunedThresholdClassifierCV` API 문서. 같은 문서의 rst 원본과 `sklearn/metrics/_classification.py` · `sklearn/calibration.py` · `sklearn/model_selection/_classification_threshold.py`도 받아 정의와 식을 글자로 대조했다.
- Tom Fawcett, "An introduction to ROC analysis", Pattern Recognition Letters 27 (2006) 861–874(<https://doi.org/10.1016/j.patrec.2005.10.010>) — ROC 공간 · 무작위 추측의 대각선 · 4.2절(양성 비율에 둔감, 두 열을 함께 쓰는 지표는 민감) · 식 1(기대 비용이 같은 직선의 기울기) · 7절(AUC의 확률 해석).
- Jesse Davis · Mark Goadrich, "The Relationship Between Precision-Recall and ROC Curves", ICML 2006(<https://doi.org/10.1145/1143844.1143874>) — 초록 · 정리 3.2 · PR 공간에서 선형 보간이 틀렸다는 것 · ROC 넓이의 최적화가 PR 넓이를 보장하지 않는다는 것.
- Takaya Saito · Marc Rehmsmeier, PLOS ONE 10(3) e0118432 (2015)(<https://doi.org/10.1371/journal.pone.0118432>) — PR 곡선의 베이스라인 `y = P / (P + N)`(균형이면 0.5, 1 : 10이면 0.09).
- Charles Elkan, "The Foundations of Cost-Sensitive Learning", IJCAI 2001 — 식 2(임계값)와 정리 2(양성 비율이 바뀔 때의 확률). PDF의 글자 추출이 식에서 깨져, 식은 쪽을 그림으로 바꿔 읽었다.
- Zachary C. Lipton · Charles Elkan · Balakrishnan Naryanaswamy, "Thresholding Classifiers to Maximize F1 Score"(arXiv 1402.1892v2) — 초록의 "최적 임계값은 최대 F1의 절반". 저자 이름의 철자는 논문 첫 쪽 그대로다.
- Alexandru Niculescu-Mizil · Rich Caruana, "Predicting Good Probabilities With Supervised Learning", ICML 2005(<https://doi.org/10.1145/1102351.1102430>) — 초록(최대 마진 방법과 나이브 베이즈의 틀어지는 방향) · 5절(보정 집합이 약 200 ~ 1,000건보다 작으면 Platt 쪽).
- Chuan Guo 외, "On Calibration of Modern Neural Networks"(arXiv 1706.04599) — 2절 식 3(ECE).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, Python 3.12.3 표준 라이브러리, 2026-12-23. 합성 자료(양성 점수 N(1.5, 1) · 음성 점수 N(0, 1))다.

- `a_threshold.py`: 양성 1% · 20만 건에서 임계값 일곱 개의 네 칸과 정밀도 · 재현율 · F1 · F2 · 정확도.
- `b_roc_pr.py`: 양성 비율 50% · 10% · 1% · 0.1%에서 ROC AUC · AP · 같은 임계 점수의 TPR · FPR · 정밀도.
- `c_cost.py`: 놓침 20 · 오탐 1의 비용, 0.001 간격으로 찾은 최소 비용과 최대 F1의 임계값, 양성 스무 건 안팎의 작은 검증 집합 열 개로 고른 임계값.
- `d_calibration.py`: 과신하는 점수(로그 오즈 2.5배)의 보정 곡선과 시그모이드 보정(뉴턴법), 양성 10%의 확률을 양성 1%에 그대로 쓴 경우와 Elkan 정리 2로 옮긴 경우.
- 네 프로그램을 이어받은 뒤 다시 돌려, 글에 실은 출력 블록의 줄이 다시 돌린 출력과 글자까지 같음을 확인했다. 3절 그림 아래의 TPR · FPR 값, 이론 AUC, 본문의 "계산"이라고 적은 값(0.070 · 4.95 · 약 8% · 0.3 ~ 5.7%)도 따로 다시 계산했다.
- 돌리지 않은 것: scikit-learn의 함수(작성 환경에 설치돼 있지 않아 문서의 식을 표준 라이브러리로 옮겼다) · 등위 회귀 · 적용 2절의 SQL(글에도 "돌려 보지 않았다"고 적었다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/data-analysis/22-multiple-and-logistic-regression/2-summary.md` — 마지막 실험의 관찰 4(AUC의 정의) 끝이나 "관련 주제·근거"의 "같은 영역" 줄에: `[32 classification-metrics-and-thresholds](../32-classification-metrics-and-thresholds/2-summary.md) — 임계값 고르기 · 정밀도와 재현율 · 확률 보정`.
- `cs/math/07-probability-and-bayes/2-summary.md` — 3절의 민감도 · 특이도 · PPV 정의 아래나 "관련 주제·근거"에: `data-analysis/32 — 같은 네 칸으로 만든 분류 지표와 임계값`.
- `cs/reliability/43-alerting-and-on-call/2-summary.md` — 정밀도 · 재현율을 정의한 줄 아래에: `data-analysis/32 — 드문 양성에서 정밀도가 떨어지는 까닭과 임계값 고르기`.
- `cs/ai-engineering/19-llm-evaluation/2-summary.md` — LLM 판정자를 정의한 절이나 "관련 주제·근거"에: `data-analysis/32 적용 3절 — 판정자의 판정을 혼동 행렬로 읽기`.
- `cs/ai-engineering/01-ml-in-one-page/2-summary.md` — "관련 주제·근거"에: `data-analysis/32 — 정확도 밖의 분류 지표`.
- `cs/data-analysis/27-da-symptom-index/2-summary.md` — 증상 표에 "정확도는 높은데 아무것도 못 잡는다 · AUC는 같은데 오탐투성이" 줄을 넣을 때 32번으로.

### 확인하지 못한 것

- 장애 시나리오 다섯은 실험의 숫자로 꾸민 설명용 상황이다(글에도 그렇게 적었다). 실제 사건의 출처는 없다.
- scikit-learn의 실제 함수 출력과는 맞춰 보지 않았다. AP · Brier 점수 · AUC는 문서의 식을 그대로 옮긴 직접 구현의 값이다.
- "로지스틱 회귀는 잘 보정된 확률을 내기 쉬운 편"은 scikit-learn 문서의 설명(문서의 예는 모형이 자료에 맞고 규제의 세기를 알맞게 고른 경우다)을 옮긴 것이고 실험으로 보지 않았다.
- 등위 회귀가 AUC를 조금 바꿀 수 있다는 것은 문서의 Note로만 확인했다.
- Elkan(2001)의 식 2는 쪽 그림으로 읽었다. 정리 2는 실험에서 수치로 맞는 것(가장 큰 차이 7.8e-16)을 확인했고, 식 2는 본문의 유도와 같은 꼴인 것만 확인했다.
- 읽는 차례("22 뒤")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 28 뒤에 놓인다.

### 출처 대조

정리 글의 목록 줄 약 130개와 실험 출력 블록 넷, 정답 · 단계 학습의 숫자를 새로 받은 원문과 대조했다(Elkan 2001의 식 2와 정리 2는 쪽 그림으로 글자까지 확인 · 네 프로그램을 다시 돌려 출력이 같음). 고친 곳은 정리 글 10곳, 정답 3곳, 단계 학습 3곳이다. 틀린 것은 셋이다: AUC가 계산값에서 가장 먼 줄(0.1%가 아니라 1% 줄이 더 멀다), 보정 곡선 그림의 "대각선 아래 = 과신"(실제보다 높게 예측한 쪽이다), 로지스틱 회귀의 보정에 붙인 "규제 없이"(문서의 예는 규제의 세기를 알맞게 고른 경우다). 나머지는 빠진 전제와 예외를 더한 것이다(두 부류 안의 점수 분포가 그대로일 때 · 정밀도가 늘 한 방향으로 움직이지는 않는 것 · 정확도가 양성 비율에 따라 바뀌지 않는 경우). 남은 약한 곳은 scikit-learn의 실제 함수 · 등위 회귀 · SQL을 돌려 보지 않은 것이다.

## 33-clustering-and-dimensionality-reduction — 군집과 차원 축소 (2026-12-23)

### 범위

- k-평균(Lloyd 반복 · 관성 · 국소 최적 · k-means++ · 여러 번 돌리기), k-평균이 틀리는 꼴(길쭉한 군집 · 퍼짐과 크기가 다른 군집 · 단위가 다른 열 — 관성을 참 분할과 견주기), 군집 수 고르기(관성의 꺾임 · 실루엣 · 시작을 바꾼 답끼리의 일치 · 구조가 없는 기준 자료), PCA(공분산의 고유 분해 · 설명 분산 비율 = 복원 오차 · 단위와 표준화 · 부호), 임베딩의 2차원 그림 읽기(PCA 그림이 가리는 것 · t-SNE와 UMAP 그림의 함정 · 길이 정규화와 k-평균), 벡터 인덱스 IVFFlat의 목록 만들기를 k-평균으로 읽기.
- 읽는 자리는 32 뒤(25 앞)다. 커리큘럼의 18.4 소절에서 32 다음 줄에 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 29 → 30).
- 범위 밖이라 쓰지 않은 것: DBSCAN · 계층적 군집 · 가우스 혼합 모형의 동작(이름과 "대안"이라는 한 줄만), 커널 PCA · 요인 분석, t-SNE와 UMAP의 알고리즘 세부, 갭 통계량의 계산식.
- 파일: `1-question.md`(10문항) · `2-summary.md`(430줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 k-평균 · k-means · 군집 · PCA · 주성분 · t-SNE · UMAP · 실루엣 · 차원 축소 · 차원의 저주를 찾았다. `languages/`에는 걸린 글이 없다.
- `cs/ai-engineering/16`: IVFFlat이 k-평균으로 목록을 만든다는 것, `lists` · `probes`의 권고, 빈 표에 만든 인덱스의 recall 실험을 다룬다. k-평균 자체의 설명은 없다. 이 주제는 인덱스의 설정과 recall 수치를 다시 쓰지 않고 그 글을 가리켰고, pgvector 소스에서 확인한 k-평균 쪽 사실(k-means++ 시작 · 500회 · 구면 k-평균 · 표본 수 · 표본이 없을 때)만 더했다.
- `cs/ai-engineering/05` · `cs/math/13`: 임베딩 · 코사인 · 정규화 · "노름이 순위를 비튼다"를 다룬다. 다시 정의하지 않고 가리켰다. 이 주제에 더한 것은 길이 1에서 거리 제곱 = 2 − 2 · 코사인이라는 식과 k-평균에서의 결과뿐이다.
- `cs/data-structure/25`: 고차원에서 공간 인덱스가 듣지 않는 까닭(차원의 저주)을 다룬다. 한 줄로 가리켰다.
- `cs/algorithm/17`: 최소 신장 트리로 하는 단일 연결 군집화를 한 줄로 다룬다. 표에서 가리켰다.
- `cs/math/08`(분산 · 공분산) · `cs/data-analysis/12`(상관계수): 정의를 가리켰다.
- `playground/cse/19-data-mining` · `playground/cse/02-linear-algebra`: 한 장 안에서 k-평균의 두 단계 · 엘보 · 실루엣 · DBSCAN · PCA · t-SNE · UMAP을 몇 줄씩 다루고, 고윳값과 SVD를 유도한다. `cs/` 밖의 다른 꼴의 글이라 원고로 옮기지 않았고 사실은 아래 출처에서 새로 확인했다. 그 글에 없고 이 주제에 있는 것: 국소 최적과 시작 중심의 실험 · 관성을 참 분할과 견주기 · 구조가 없는 자료의 꺾임 · 설명 분산 비율과 복원 오차의 관계 · 단위의 영향 · 2차원 그림이 가리는 것.
- 선수로 적힌 `cs/math/20-eigen-and-svd`는 이 작업 트리에 아직 없다. 그래서 고유벡터 · 고윳값을 이 글 4절에서 두 줄로 풀어 썼고 링크하지 않았다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- scikit-learn 사용자 안내서(받은 날의 stable = 1.10.0, PyPI의 최신 판도 1.10.0) — "Clustering"(<https://scikit-learn.org/stable/modules/clustering.html>)의 K-means · Silhouette Coefficient, `KMeans` API 문서(기본값 · `n_init='auto'` · greedy k-means++), 예제 "Demonstration of k-means assumptions", "Decomposing signals in components"의 PCA 절과 `PCA` API 문서, "Manifold learning"의 t-SNE 절과 `TSNE` API 문서, "Preprocessing data"의 표준화 절.
- David Arthur · Sergei Vassilvitskii, "k-means++: The Advantages of Careful Seeding", SODA 2007(<https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf>) — 초록 · 1절(관성의 단조 감소 · 종료 · NP-hard) · 2.1절(국소 최적) · 2.2절(알고리즘) · 정리 1.1.
- Robert Tibshirani · Guenther Walther · Trevor Hastie, "Estimating the number of clusters in a data set via the gap statistic", J. R. Statist. Soc. B 63 (2001) 411–423 — 요약과 1절. 받은 PDF가 쪽 그림이라 글자 추출이 되지 않아 첫 쪽을 그림으로 바꿔 읽었다. 그 뒤 쪽은 읽지 않았다.
- Ian T. Jolliffe · Jorge Cadima, "Principal component analysis: a review and recent developments", Phil. Trans. R. Soc. A 374: 20150202 (2016) — 학술지 사이트는 403이라 PMC의 전문(<https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/>)으로 읽었다. 초록 · 2절 (a) · 2절 (c)(i).
- Laurens van der Maaten · Geoffrey Hinton, "Visualizing Data using t-SNE", JMLR 9 (2008) 2579–2605(<https://www.jmlr.org/papers/volume9/vandermaaten08a/vandermaaten08a.pdf>) — 2절의 perplexity 설명.
- Martin Wattenberg · Fernanda Viégas · Ian Johnson, "How to Use t-SNE Effectively", Distill 2016(<https://distill.pub/2016/misread-tsne/>) — 1 ~ 4절.
- Leland McInnes · John Healy · James Melville, UMAP(arXiv 1802.03426) 초록, umap-learn 0.6.1 문서 "Basic UMAP Parameters"(<https://umap-learn.readthedocs.io/en/latest/parameters.html>).
- pgvector v1.0.0(받은 날의 가장 새 태그) — `src/ivfkmeans.c` · `src/ivfbuild.c` · `src/ivfinsert.c` · README. `cs/ai-engineering/16`은 v0.8.7에서 확인한 글이다. `ivfkmeans.c`는 받은 날의 기본 브랜치와 v1.0.0에서 같았다.
- 열지 못한 것: Rousseeuw(1987)의 실루엣 원전(출판사 사이트 403 — 정의는 scikit-learn 문서에서 가져왔고 글에도 그렇게 적었다), Lloyd(1982)의 원전(받지 않았다 — 글에서는 "Lloyd 알고리즘"이라는 이름만 scikit-learn 문서를 따라 썼다).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, Python 3.12.3 표준 라이브러리, seed 33, 2026-12-23. 모두 합성 자료다.

- `a_lloyd.py`: 군집 12개 × 100점에서 반복마다의 관성, 무작위 시작과 k-means++ 시작 100회씩의 끝 관성.
- `b_failures.py`: 둥근 군집 · 길쭉한 띠 · 퍼짐이 다른 군집 · 크기가 다른 군집 · 단위가 다른 두 열(그대로 · 표준화 · 한 열만)에서 순도 · ARI · 관성과 참 분할의 관성.
- `c_choose_k.py`: 군집 4개 자료와 균등 자료에서 k = 1 ~ 8의 관성 · 실루엣 · 시작을 바꾼 다섯 답끼리의 ARI.
- `d_pca.py`: 2차원과 20차원 자료의 공분산 고유 분해(직접 구현한 야코비 회전), 설명 분산 비율과 복원 오차, 한 열을 1,000배 했을 때와 표준화했을 때.
- `e_embedding.py`: 64차원 단위 벡터(주제 8개)의 2차원 · 7차원 PCA에서 k-평균의 순도와 주제 중심 사이 거리, 거리 제곱과 코사인의 식, 길이를 흩었을 때의 k-평균.
- 다섯 프로그램을 두 번씩 돌려 출력이 같음을 확인했고, 글의 출력 블록은 출력 파일을 그대로 넣었다.
- 첫 설계에서 바꾼 것 둘: 실험 A는 군집 6개 · 30회에서 군집 12개 · 100회로 늘렸다(6개에서는 무작위 21/30 · k-means++ 24/30이었다). 실험 B의 길쭉한 자료는 scikit-learn 예제의 변환 행렬로 만든 자료에서 순도가 0.997로 나와(실패가 보이지 않았다) 나란한 띠 셋으로 바꿨다.
- 돌리지 않은 것: scikit-learn · umap-learn의 함수(작성 환경에 numpy와 pip가 없다), t-SNE와 UMAP(글에는 Distill 글의 실험을 인용하고 "돌리지 않았다"고 적었다), 가우스 혼합 모형, pgvector의 인덱스 만들기.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/ai-engineering/16-vector-index-ann/2-summary.md` — 동작·원리 1절의 IVFFlat 줄(`performing k-means`) 아래나 "쓰이는 자료구조·알고리즘"의 "k-평균 군집 + 목록" 줄에: `[data-analysis/33](../../data-analysis/33-clustering-and-dimensionality-reduction/2-summary.md) — k-평균의 동작 · 국소 최적 · 길이 정규화`.
- `cs/ai-engineering/05-embeddings-and-similarity/2-summary.md` — "관련 주제·근거"에: `data-analysis/33 — 임베딩을 묶기와 2차원 그림 읽기`.
- `cs/math/13-linear-algebra-essentials/2-summary.md` — 5절의 IVFFlat을 말하는 줄(ANN 정의)이나 "관련 주제·근거"에: `data-analysis/33 — 군집과 PCA`.
- `cs/data-analysis/32-classification-metrics-and-thresholds/2-summary.md` — "관련 주제·근거"의 "같은 영역" 줄에: `33 — 라벨이 없을 때의 묶기`.
- `cs/data-analysis/06-exploratory-data-analysis/2-summary.md` — 다봉 분포를 원인 후보로 나눠 보는 줄 아래에: `33 — 나눌 기준을 모를 때의 군집`.
- `cs/data-analysis/27-da-symptom-index/2-summary.md` — 증상 표에 "돌릴 때마다 묶음이 달라진다 · 한 열이 묶음을 정한다" 줄을 넣을 때 33번으로.
- `cs/math/20-eigen-and-svd`(새 주제)가 들어오면: 이 글 4절의 고유벡터 · 고윳값 풀이 줄과 "관련 주제·근거"의 선행 줄에 그 글로 가는 링크를 넣고, 커리큘럼 표의 선행 칸에도 더한다. 그 글의 "관련 주제"에는 `data-analysis/33 — 공분산 행렬의 고유 분해로 하는 PCA`.

### 확인하지 못한 것

- 장애 시나리오 다섯은 실험의 숫자와 pgvector 소스의 동작으로 꾸민 설명용 상황이다(글에도 그렇게 적었다). 실제 사건의 출처는 없다.
- scikit-learn의 실제 함수 출력과는 맞춰 보지 않았다. 관성 · 실루엣 · ARI · PCA는 문서의 정의를 옮긴 직접 구현의 값이다. k-means++는 논문의 꼴이고 scikit-learn의 greedy 변형이 아니다.
- t-SNE와 UMAP에 관한 문장은 모두 문서와 글의 인용이다. 직접 그려 본 것이 없다.
- "가우스 혼합 모형이 대안"은 scikit-learn 예제의 설명을 옮긴 것이고 돌려 보지 않았다.
- pgvector에서 나중에 넣은 행의 분포가 달라지면 목록이 쏠릴 수 있다는 것은 소스(넣을 때 중심을 다시 계산하지 않는다)에서 끌어낸 해석이고 실험하지 않았다(글에 "해석"이라고 적었다).
- 갭 통계량 논문은 첫 쪽만 읽었다. 글에는 요약과 1절에 있는 말(엘보는 전해 오는 어림법 · 기준 분포와 견준다)만 썼다.
- 실험 C의 "균등 자료에서도 k = 4에서 꺾인다"는 정사각형 범위의 자료에서 본 것이다. 난수를 바꾼 균등 자료(400점) 10개에서 다시 보니 꺾임은 10번 모두 k = 4였고, 실루엣의 최댓값은 8번이 k = 4, 나머지는 k = 6과 k = 8이었다. 다른 꼴의 범위에서는 꺾이는 k가 다를 것이다(확인하지 않았다).
- 읽는 차례("32 뒤 · 25 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 28 · 32 뒤에 놓인다.
- "군집이 많을수록 여러 번 돌리는 값이 커진다"는 받쳐 줄 출처나 글 안의 실험이 없어 글에서 뺐다(첫 설계의 군집 6개와 지금의 12개를 견준 것뿐이다).

### 출처 대조

정리 글의 목록 줄 약 140개와 실험 출력 블록 다섯, 정답 · 단계 학습의 숫자를 새로 받은 원문과 대조했다(갭 통계량 논문만 받아 둔 첫 쪽 그림으로 보았다. 다섯 프로그램을 다시 돌려 출력이 같음). 고친 곳은 정리 글 21곳, 정답 8곳, 단계 학습 7곳이다. 틀린 것은 넷이다: 길이 1로 맞춘 벡터의 k-평균이 코사인으로 묶는 것과 같다는 말(두 벡터 사이에서만 같다 — 중심은 평균이라 길이가 1이 아니다), 길쭉한 띠를 "가로로 세 토막" 낸다는 설명(중심을 보면 비스듬히 갈렸다), 그림에서 0.090 떨어진 두 주제의 원래 거리(0.888이 아니라 1.009), "맞지 않는 k에서는 불안정해진다"(k = 2에서는 1.00이다). 나머지는 빠진 전제를 더한 것이다("가장 낮은 관성에 간 횟수"가 0.1% 안을 센 것 — 관성이 똑같은 답만 세면 무작위 6회 · k-means++ 8회다, 안정성의 답 하나가 시작 3회 가운데 가장 나은 것이라는 것, 관성이 줄기만 하는 것은 k마다의 가장 낮은 값이라는 것, pgvector가 표본도 길이 1로 맞추는 것). 남은 약한 곳은 scikit-learn의 실제 함수 · t-SNE · UMAP · pgvector를 돌려 보지 않은 것과, 실험 A · B · E가 난수 하나로 만든 자료에서 나온 숫자라는 것이다.

## 29-variance-reduction-cuped — 분산 줄이기: CUPED (2026-12-31)

### 범위

- 분산 줄이기가 가리키는 것(자료가 아니라 추정량의 분산), 통제 변량의 식과 최적 θ, 두 군의 차이에서 모르는 평균이 지워지는 까닭(실험 전 값 · 무작위 배정), θ = 회귀의 기울기 · 줄어드는 몫 = R², 회귀 보정 · 층화와의 관계, 분산의 비를 표본 크기 · 최소 탐지 효과 · 유효 트래픽 배수로 옮기기, 공변량의 조건(처리가 바꾸지 못하는 값), 실험 전 자료가 없는 사용자와 기간의 맞바꿈, 구현의 함정(군마다의 평균으로 가운데 맞춤 · θ = 1).
- 읽는 자리는 15 뒤 · 16 앞이다. 폴더 번호는 29라 커리큘럼의 18.5 소절에서 15 다음 줄에 넣고 요지 칸에 읽는 자리를 적었다(생성기는 소절 안에서 번호 차례로 놓아 README 표에서는 16 다음 줄에 나온다). 영역 README는 생성기로 다시 만들었다(초안 30 → 31).
- 범위 밖이라 쓰지 않은 것: 공변량이 여럿일 때의 고르기, 직선 밖의 보정(기계 학습 예측값을 공변량으로 쓰는 방법), 배정 단계에서 균형을 맞추는 방법(재무작위화), 페이지 단위 지표와 델타 방법을 합친 식, 순차 검정과의 조합, 표본이 작을 때의 편향.
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 CUPED · 공변량 · 분산 감소 · 실험 전 기간 · 층화를 찾았다. CUPED와 통제 변량을 다룬 글은 없었다.
- `cs/data-analysis/10`: 표본 크기 공식과 최소 탐지 효과를 정의한다. 장애 2의 대처에 "실험 전 기간 공변량 보정"이 이름만 `[?]`와 함께 적혀 있다. 이 주제는 그 공식을 다시 유도하지 않고 σ² 자리만 바꿔 읽었다.
- `cs/data-analysis/13`: 최소제곱 기울기와 R²의 정의. 다시 정의하지 않고 가리켰다.
- `cs/data-analysis/02`: 층화 추출과 분산 감소의 실험. 범주형 공변량이면 같은 계산이라는 한 줄만 두고 가리켰다.
- `cs/data-analysis/15`(처리 이후 데이터로 거르기 · 엿보기) · `16`(델타 방법 · 둔한 지표) · `25`(매개 변수의 통제) · `11`(여러 번 보기): 가리키기만 했다.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다.

- Alex Deng · Ya Xu · Ron Kohavi · Toby Walker, "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data", WSDM 2013 — 저자판 PDF(<https://exp-platform.com/Documents/2013-02-CUPED-ImprovingSensitivityOfControlledExperiments.pdf>) 전체(부록 A까지 · 부록 B는 식의 들머리만). 식 3 ~ 7, 4.1 ~ 4.4절, 5.1 ~ 5.3절, 6장의 수치와 권고.
- Laura Cosgrove · Jen Townsend · Jonathan Litz, "Deep Dive Into Variance Reduction", Microsoft Experimentation Platform, 2022-11-15(<https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/>) — 본문 전체. 글자 추출에서 부등호가 빠진 대목("<=1.05x")은 HTML 원문에서 확인했다.
- Winston Lin, "Agnostic Notes on Regression Adjustments to Experimental Data: Reexamining Freedman's Critique", Annals of Applied Statistics 7(1), 2013(arXiv 1208.2301v2, <https://arxiv.org/abs/1208.2301>) — 초록 · 1장 · 4.2절의 요약. 증명은 따라가지 않았다.
- Alex Deng, 『Causal Inference and Its Applications in Online Industry』 온라인 초안 10장(<https://alexdeng.github.io/causal/sensitivity.html>) — 10.1 · 10.2 · 10.2.1절의 앞부분(통제 변량의 유도가 2013년 논문과 같은 식인지만 확인).
- 열지 않은 것: Kohavi · Tang · Xu(2020)의 책. 근거로 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, Python 3.12.3 표준 라이브러리, 2026-12-31. 합성 자료다(사용자마다의 평소 수준은 로그 정규, 실험 전 값과 실험 중 값은 거기에 기간마다의 흔들림을 곱한 값).

- `a_cuped_once.py`: 군당 20,000명의 실험 한 번에서 보통의 비교와 CUPED(차이 · SE · 구간 · 분산의 비).
- `b_repeat.py`: 군당 10,000명 × 2,000번(효과 +0.10 두 씨앗 · 효과 0 한 씨앗)의 편향 · 흩어짐 · 검정력 · 거짓 양성률, θ = 1과의 비교, 상관 여섯 가지에서의 분산의 비.
- `c_bad_covariate.py`: 처리가 바꾸는 실험 중의 값을 공변량으로 쓴 경우(1,000번).
- `d_coverage.py`: 실험 전에 보인 사용자의 비율 다섯 가지에서 빈 값을 0으로 채운 경우와 "보였나" 표시를 더한 경우.
- `e_sql.py`: 같은 계산을 SQL로(SQLite 3.45.1 메모리 DB). 실험 A와 같은 값이 나왔다.
- `f_power.py`: 분산의 비를 표본 크기 · 최소 탐지 효과 · 검정력으로 옮긴 계산(정규 근사).
- `g_group_centering.py`: 군마다의 평균으로 가운데를 맞춘 코드의 A/A 거짓 양성률(2,000번).
- `h_apply_snippet.py`: 적용 2절에 실은 함수가 실험 A와 같은 값을 내는지.
- 글에 실은 출력 블록 여섯(실험 A · B · C · D · E · G)의 줄을 실행 출력 파일과 기계로 대조해 글자까지 같음을 확인했다. 여덟 프로그램을 모두 한 번 더 돌려 출력 파일이 처음과 같음을 확인했다.
- 돌리지 않은 것: 실제 서비스 자료, 공변량이 셋 이상인 보정, 페이지 단위 지표와 델타 방법의 조합, 실험 전 기간을 붙이는 조인 SQL, SQLite 밖의 DB, 보정한 p값의 엿보기.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/data-analysis/10-power-and-sample-size/2-summary.md` — 장애 2의 대처 줄("분산을 줄이는 지표·방법(예: 이상값 절사, 실험 전 기간 공변량 보정)을 검토한다 `[?]`")에: `[29 variance-reduction-cuped](../29-variance-reduction-cuped/2-summary.md) — 실험 전 값으로 분산을 (1 − R²)배로`. 그 줄의 `[?]`는 이 주제가 실측했으므로 뗄 수 있다. "관련 주제·근거"의 "후속·연결" 줄에도 같은 링크.
- `cs/data-analysis/14-ab-testing-design/2-summary.md` — 5절(기간과 표본 크기)의 끝이나 "관련 주제·근거"에: `29 — 같은 표본으로 더 작은 효과를 잡는 보정`.
- `cs/data-analysis/16-metrics-design/2-summary.md` — 장애 5("지표가 너무 둔하다 → 실험이 안 끝난다")의 대처에: `29 — 실험 전 값으로 지표의 분산 줄이기`.
- `cs/data-analysis/13-linear-regression/2-summary.md` — "관련 주제·근거"의 후속에: `29 — 기울기와 R²를 실험의 분산 줄이기에 쓰기`.
- `cs/data-analysis/15-ab-pitfalls-srm-peeking/2-summary.md` — 2절의 "처리 이후 데이터를 필터에 쓰지 않는다" 아래나 "관련 주제·근거"에: `29 6절 — 같은 까닭으로 공변량도 처리가 바꾸지 못하는 값만`.
- `cs/data-analysis/02-sampling-and-bias/2-summary.md` — 층화의 분산 감소 실험 아래에: `29 4절 — 실험에서 같은 일을 하는 통제 변량`.
- `cs/data-analysis/27-da-symptom-index/2-summary.md` — 증상 표에 "보정을 붙인 뒤 유의가 늘었다 · 보정 뒤 방향이 뒤집혔다" 줄을 넣을 때 29번으로.

### 확인하지 못한 것

- 장애 시나리오 2 ~ 5는 실험의 숫자로 꾸민 설명용 상황이다(글에도 그렇게 적었다). 1만 Deng 외 2013 5.3절의 실제 사례다.
- ExP 2022의 "R² 0.4에서 유효 트래픽 배수의 중앙값 1.66 · 검정력 이득 22%"는 글에 옮기지 않았다. 22%가 어떤 기준 검정력에서의 값인지 원문에 없다.
- Lin(2013)의 결과는 초록과 요약 대목으로만 옮겼다. "CUPED가 Lin의 추정량과 같다"는 ExP 2022의 주 c와 비교 표를 옮긴 것이고 직접 식으로 맞춰 보지 않았다.
- θ를 구할 때 논문은 "두 군을 합친 자료에서"라고만 적는다. 실험은 군마다 가운데를 맞춘 뒤 합쳤다(효과만큼의 군 평균 차이가 θ에 섞이지 않게). 이 차이가 결과에 주는 영향은 재지 않았다.
- 보정한 값에 쓴 표준오차는 θ를 추정한 데서 오는 흔들림을 넣지 않은 것이다. 군당 10,000명에서는 보고된 SE의 평균(0.0387)이 추정의 표준편차(0.0390 ~ 0.0394)와 맞았다. 작은 표본에서는 보지 않았다.
- 적용 2절의 SQL은 SQLite에서만 돌렸다. PostgreSQL에서 그대로 도는지는 돌려 보지 않았다(문서로는 `ROUND`에 자릿수를 주려면 `numeric`이어야 한다 — 글에 적었다).
- 읽는 차례("15 뒤 · 16 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 28 뒤에 놓인다.

### 출처 대조

정리 글의 목록 줄 약 130개와 실험 출력 블록 여섯, 정답 · 단계 학습의 숫자를 새로 받은 원문과 대조했다(여덟 프로그램을 다시 돌려 출력이 같음). 고친 곳은 정리 글 17곳, 정답 4곳, 단계 학습 4곳이다. 틀린 것은 여섯이다: 적용의 SQL이 PostgreSQL에서도 같은 꼴일 것이라는 말(`round(double precision, integer)`가 문서에 없다), 유효 트래픽 배수 1.0 ~ 1.05의 예로 커버리지 20%의 실험을 든 것(그 실험의 배수는 1.4 안팎이다), 줄일 수 있는 것이 실험 전 값이 있는 사용자의 몫뿐이라는 말(따로 돌려 보니 "보였나" 표시만으로도 5 ~ 10% 준다), 실험을 오래 돌리면 감소율이 내리기만 하는 것처럼 적은 것(논문은 쌓이는 지표의 상관이 함께 올라 약 2주까지 오르다가 내린다고 적는다), θ = 1이 상관만으로 정해지는 것처럼 적은 것(분산이 다르면 경계가 달라진다 — r 0.45에서도 그대로 빼기가 분산을 줄이는 예를 돌려 확인), 10 · 15 · 16을 따옴표로 옮긴 글자가 원래 글과 다른 것. 나머지는 출처보다 넓게 말한 문장을 좁힌 것이다(드문 구매의 상관이 낮다는 말은 근거가 없어 지웠다). 남은 약한 곳은 실제 서비스 자료로 돌려 보지 않은 것, 실험의 숫자가 모두 로그 정규 합성 자료 한 가지에서 나온 것, "CUPED가 Lin의 추정량과 같다"를 직접 맞춰 보지 않은 것이다.
