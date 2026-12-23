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
