# python/python-data-science/10 — scikit-learn 모델 — 정리 (힌트)

> 출처 — study-site 항목 `python/sklearn-models`(항목 데이터 `data/python/data-science.json`) · 정답 코드 study-practice `python/python-data-science/reference/sklearn-models.py`\
> 집필 — `claude-opus-5-5` 가 원본 재료를 뼈대로 쓴 **검수 전 초안**이다(2026-11-28).\
> 실행 — 원본 예제를 `Python 3.12.3 · Linux` 에서 2회 돌렸다.

## 한눈에 — 쉽게 말하면

**scikit-learn 모델은 「같은 계산대에 서는 여러 점원」이다.**
점원마다 일하는 방식은 다르지만, 손님(데이터)을 대하는 절차는 똑같다.
먼저 연습 손님을 받아 일을 익히고(`fit`), 새 손님에게 답을 내주고(`predict`), 시험 손님으로 실력을 잰다(`score`).
`LinearRegression` · `DecisionTreeClassifier` · `RandomForestClassifier` 도 똑같은 구조다.
모델을 바꿔도 부르는 세 메서드는 그대로라서, 모델 여러 개를 사전에 담아 한 줄짜리 반복문으로 비교할 수 있다.

| 비유 | 실체 |
|---|---|
| 점원 | 모델 객체(`LinearRegression()` 등) |
| 일을 익히기 | `model.fit(X_train, y_train)` |
| 새 손님에게 답하기 | `model.predict(X_test)` |
| 실력 시험 | `model.score(X_test, y_test)` |
| 점원의 근무 규칙 | 하이퍼파라미터(`max_depth`, `n_estimators` 등) |
| 점원 여럿의 다수결 | 랜덤 포레스트(트리 여러 그루의 합) |

```text
  학습 데이터 (X_train, y_train)
            │  fit
            ▼
     ┌──────────────┐
     │   모델 객체   │  ← 하이퍼파라미터는 만들 때 정한다
     └──────────────┘
            │  predict(X_test)      score(X_test, y_test)
            ▼                        ▼
       예측값 y_pred             점수 (R² 또는 정확도)
```

> **모델** — 데이터에서 규칙을 배워 새 입력에 대한 답을 내는 객체.\
> 예: `LinearRegression()` 은 직선(평면) 규칙을 배우는 모델이다.

> **하이퍼파라미터** — 학습 전에 사람이 정하는 모델의 설정값.\
> 예: `DecisionTreeClassifier(max_depth=3)` 의 `max_depth=3`.

## 이 주제가 답하려는 질문

1. 선형 회귀 · 결정 트리 · 랜덤 포레스트는 각각 어떤 규칙을 배우고, 무엇을 꺼내 볼 수 있나?
2. 모델이 학습 데이터를 너무 외워 버리는 과적합은 어떤 손잡이로 줄이나?
3. 여러 모델과 여러 설정 중 무엇이 나은지 어떻게 공정하게 고르나?
4. 이 예제 스크립트는 실제로 무엇을 화면에 내놓나?

## 동작 방식

### (1) 모든 모델의 공통 틀 — `fit` · `predict` · `score`

**언제 쓰나** — scikit-learn 의 어떤 모델을 쓰든 이 순서를 따른다.

```text
train_test_split(X, y, test_size=0.2)
   → X_train, X_test, y_train, y_test   (80% 학습 / 20% 시험)
model = 모델(하이퍼파라미터)
model.fit(X_train, y_train)            → 모델 안에 학습 결과가 채워진다 (coef_, feature_importances_ …)
model.predict(X_test)                  → 예측값 배열
model.score(X_test, y_test)            → 회귀는 R², 분류는 정확도
```

- `train_test_split` 이 데이터를 학습용과 시험용으로 나눈다.
- `test_size=0.2` 는 시험용으로 20% 를 떼어 둔다는 뜻이다.
- `fit` 이 끝나면 이름 끝에 밑줄이 붙은 속성(`coef_`, `intercept_`, `feature_importances_`, `oob_score_` 등)에 학습 결과가 담긴다.
- `score` 는 회귀 모델에서 R² 점수, 분류 모델에서 정확도를 돌려준다.
- 학습에 쓰지 않은 시험 데이터로 점수를 재야 「새 데이터에서도 통하는가」를 알 수 있다.

> **R²(결정계수)** — 예측이 실제 값의 흩어짐을 얼마나 설명하는지 나타내는 회귀 점수, 1 에 가까울수록 좋다.\
> 예: `model.score(X_test, y_test)` 가 회귀 모델에서 돌려주는 값.

> **과적합** — 학습 데이터의 잡음까지 외워 학습 점수는 높고 새 데이터 점수는 낮아지는 상태.\
> 예: 깊이 제한 없는 결정 트리가 학습 데이터를 전부 맞히고 시험 데이터에서 틀린다.

### (2) 선형 회귀와 규제 — `LinearRegression` · `Ridge` · `Lasso`

**언제 쓰나** — 입력과 출력이 대략 직선(평면) 관계일 때, 그리고 각 특성이 결과에 얼마나 영향을 주는지 숫자로 보고 싶을 때.

```text
데이터:  X = 100행 × 3열 (0~1 난수),  np.random.seed(42)
         y = 3·X0 + 2·X1 − 1·X2 + 잡음(평균 0, 표준편차 0.1)
fit 후:  coef_      ≈ [3, 2, -1]   ← 각 특성의 기울기
         intercept_ ≈ 0           ← 절편
Ridge(alpha=1.0)   → 계수를 전체적으로 작게 당긴다 (L2)
Lasso(alpha=0.01)  → 쓸모없는 계수를 정확히 0 으로 만들 수 있다 (L1)
```

- 예제는 정답 규칙(3, 2, -1)을 알고 데이터를 만든다.
- 잡음이 작으므로 학습된 `coef_` 는 원본 주석대로 `[3, 2, -1]` 근처로 나와야 한다.
- 식에 상수항이 없으므로 `intercept_` 는 0 근처가 기대된다.
- `mean_squared_error` 는 예측과 실제 값 차이의 제곱 평균(MSE)으로, 작을수록 좋다.
- `Ridge` 는 계수 크기의 제곱합에 벌점을 주어 계수를 줄이고, 특성끼리 서로 닮은 다중공선성 상황에서 계수가 튀는 것을 막는다.
- `Lasso` 는 계수 절댓값의 합에 벌점을 주어 불필요한 계수를 0 으로 보내므로, 특성 선택 효과가 난다.
- `alpha` 가 규제의 세기다 — 클수록 계수가 더 강하게 줄어든다.

> **규제(regularization)** — 계수가 커지는 것에 벌점을 주어 모델을 단순하게 유지하는 장치.\
> 예: `Ridge(alpha=1.0)` 는 L2 규제, `Lasso(alpha=0.01)` 는 L1 규제다.

> **다중공선성** — 입력 특성끼리 강하게 닮아 있어 각 계수를 따로 정하기 어려운 상태.\
> 예: 「키(cm)」와 「키(inch)」를 함께 넣은 회귀.

### (3) 결정 트리 — `DecisionTreeClassifier` · `DecisionTreeRegressor`

**언제 쓰나** — 관계가 직선이 아니고, 모델이 왜 그렇게 판단했는지 사람이 읽을 수 있어야 할 때.

```text
iris (꽃 150송이, 특성 4개, 품종 3개)
        │ 질문: "petal length <= 2.45 ?"
   ┌────┴────┐
  예         아니오
 품종 A     │ 질문: "petal length <= 4.75 ?"
         ┌───┴───┐
        …       …          ← max_depth=3 이면 질문은 최대 3층까지
```

- 트리는 「특성 ≤ 기준값?」 질문으로 데이터를 둘로 나누기를 되풀이한다.
- 더 나눌 수 없거나 멈춤 규칙에 걸린 끝마디가 리프(leaf)이고, 리프마다 답(품종 또는 값)이 하나 정해진다.
- `max_depth=3` 은 질문을 최대 3층까지만 쌓게 한다.
- `min_samples_split=5` 는 샘플이 5개 미만인 마디는 더 나누지 않게 한다.
- `min_samples_leaf=2` 는 리프마다 샘플이 최소 2개 남게 한다.
- 세 설정 모두 트리가 학습 데이터의 작은 우연까지 쪼개 외우는 것을 막는다 — 즉 과적합 제어 손잡이다.
- 학습 후 `get_depth()` 는 실제 깊이, `get_n_leaves()` 는 리프 수를 알려 준다.
- `feature_importances_` 는 특성마다 「분할에 얼마나 기여했나」를 숫자로 준다.
- `export_text(tree, feature_names=..., max_depth=2)` 는 트리의 질문들을 위 2층까지 글자로 펼쳐 보인다.
- 위 그림의 두 질문은 원본 조각을 scikit-learn 1.10.0 에서 돌려 `export_text` 로 찍은 트리의 첫 두 층이다(셋째 층에서 `petal width <= 1.55` 와 `petal width <= 1.75` 를 묻는다).
- 출력이 숫자인 문제에는 같은 원리의 `DecisionTreeRegressor` 를 쓴다.

> **리프 노드** — 더 나누지 않고 답을 내는 트리의 끝마디.\
> 예: 「petal length ≤ 2.45 → setosa」에서 setosa 를 내는 마디.

> **특성 중요도** — 각 특성이 모델의 판단에 얼마나 기여했는지를 나타내는 수.\
> 예: `tree.feature_importances_` 의 각 원소.

### (4) 랜덤 포레스트 — 트리 여러 그루의 다수결

**언제 쓰나** — 해석보다 성능이 중요할 때, 단일 트리가 과적합하는 것을 줄이고 싶을 때.

```text
학습 데이터 ─┬─ 복원 추출 표본 1 → 트리 1 (분할마다 특성 일부만 후보) ─┐
             ├─ 복원 추출 표본 2 → 트리 2                              ├─ 투표 → 최종 답
             ├─ …                                                     │
             └─ 복원 추출 표본 100 → 트리 100 ─────────────────────────┘
각 트리가 뽑지 못한 샘플(OOB) → 그 트리의 시험 문제로 쓴다 → oob_score_
```

- `n_estimators=100` 은 트리를 100그루 만든다는 뜻이다.
- 트리마다 학습 데이터를 복원 추출로 다시 뽑아 서로 조금씩 다른 데이터를 본다(부트스트랩).
- `max_features='sqrt'` 는 분할할 때마다 특성 전체가 아니라 특성 수의 제곱근만큼만 무작위로 후보에 올린다는 뜻이다(`'log2'` 나 `0.5` 같은 비율도 된다).
- 그래서 트리들이 서로 다른 실수를 하고, 여럿을 합치면 개별 트리의 실수가 서로 상쇄된다 — 이것이 단일 트리보다 대개 나은 이유다.
- `max_depth=5` 는 각 트리의 깊이를 제한한다.
- `n_jobs=-1` 은 모든 CPU 코어로 트리를 병렬로 학습한다.
- `random_state=42` 는 무작위 선택을 고정해 같은 결과를 다시 얻게 한다.
- `feature_importances_` 는 모든 트리의 중요도를 평균한 값이고, 예제는 이를 큰 순서로 정렬해 보인다(`key=lambda x: -x[1]`).
- `oob_score=True` 로 만들면, 각 트리가 학습에 쓰지 않은 샘플(Out-of-Bag)로 성능을 재어 `oob_score_` 에 담는다 — 따로 교차 검증을 돌리지 않고 성능을 추정하는 방법이다.

> **앙상블** — 여러 모델의 답을 합쳐 하나의 답을 내는 방법.\
> 예: 트리 100그루의 투표로 품종을 정하는 `RandomForestClassifier`.

> **부트스트랩** — 원래 데이터에서 같은 개수만큼 복원 추출해 새 표본을 만드는 것.\
> 예: 샘플 120개에서 120번 뽑되 같은 샘플이 두 번 뽑힐 수도 있다.

> **OOB(Out-of-Bag)** — 어떤 트리의 부트스트랩 표본에 뽑히지 않아 그 트리가 보지 못한 샘플.\
> 예: `rf_oob.oob_score_` 는 이 샘플들로 잰 점수다.

### (5) 모델 비교 — `cross_val_score`

**언제 쓰나** — 같은 데이터에서 여러 모델 중 무엇이 나은지 공정하게 견줄 때.

```text
models = { 이름: 모델, … 7개 }   (로지스틱 회귀, KNN, SVM, 결정 트리, RF, GB, AdaBoost)
각 모델마다:
  데이터를 5조각으로 나눔 → 4조각 학습 + 1조각 시험 을 5번 (시험 조각을 돌아가며)
  → 점수 5개 → 평균 ± 표준편차 출력
```

- `cross_val_score(model, X, y, cv=5, scoring='accuracy')` 는 점수 5개가 든 배열을 돌려준다.
- 한 번의 분할은 운에 따라 점수가 흔들리므로, 5번 돌려 평균(`mean()`)과 흔들림(`std()`)을 함께 본다.
- 모든 모델이 `fit` · `predict` 틀을 공유하므로 사전과 `for` 하나로 비교가 끝난다.
- `f"{name:>22}"` 는 이름을 22칸 오른쪽 정렬해 줄을 맞추는 포맷이다.

> **교차 검증** — 데이터를 여러 조각으로 나눠 학습/시험 역할을 돌려 가며 점수를 여러 번 재는 방법.\
> 예: `cv=5` 는 5겹 교차 검증이다.

### (6) 하이퍼파라미터 탐색 — `GridSearchCV` · `RandomizedSearchCV`

**언제 쓰나** — `n_estimators` · `max_depth` 같은 설정의 좋은 조합을 자동으로 찾을 때.

```text
GridSearchCV:  n_estimators [50,100,200] × max_depth [3,5,10,None] × min_samples_split [2,5,10]
               = 3 × 4 × 3 = 36 조합, 조합마다 cv=5 → 학습 36 × 5 번
RandomizedSearchCV: 분포에서 n_iter=20 조합만 무작위로 뽑음, 조합마다 cv=5 → 학습 20 × 5 번
결과: best_params_ (최적 조합) · best_score_ (그 교차 검증 점수) · best_estimator_ (그 모델)
```

- 그리드 탐색은 적어 둔 값의 모든 조합을 하나도 빼지 않고 시험한다.
- 그래서 후보 값이 늘면 조합 수가 곱으로 불어난다.
- 무작위 탐색은 `n_iter` 개의 조합만 뽑아 시험하므로 학습 횟수를 정할 수 있다.
- `scipy.stats.randint(50, 300)` 처럼 목록 대신 분포를 줄 수 있어, 그리드보다 넓은 범위를 훑는다.
- 원본은 무작위 탐색을 「더 효율적」이라 하는데, 같은 시간에 더 넓은 범위를 본다는 뜻이지 항상 더 좋은 답을 찾는다는 보장은 아니다.

> **그리드 탐색** — 후보 값들의 모든 조합을 빠짐없이 시험하는 탐색.\
> 예: 3 × 4 × 3 = 36 조합을 다 돌리는 `GridSearchCV`.

### (7) 이 예제 스크립트 자체 — 코드를 「출력」한다

**언제 쓰나** — 원본 예제를 실행해 볼 때 무엇이 나올지 알아야 할 때.

```text
print("=== 섹션 제목 ===")
print("""            ← 문자열이 줄바꿈으로 시작
from sklearn …     ← 코드 조각은 실행되지 않고 글자로 찍힌다
""")                ← 문자열이 줄바꿈으로 끝남
print()             ← 빈 줄 하나 더
```

- 각 섹션의 scikit-learn 코드는 삼중 따옴표 문자열 안에 있어 `print` 로 글자만 찍힌다.
- 그래서 스크립트를 실행해도 모델은 학습되지 않고, 정확도 · 계수 같은 숫자는 나오지 않는다.
- 문자열이 줄바꿈으로 시작하므로 제목 바로 다음에 빈 줄이 하나 생긴다.
- 문자열이 줄바꿈으로 끝나고 `print` 가 줄바꿈을 하나 더 붙이며, 이어서 `print()` 가 빈 줄을 또 찍으므로 섹션 사이에 빈 줄이 둘 생긴다.
- 마지막 「모델 선택 가이드」만 문자열이 아니라 다섯 줄을 직접 `print` 한다.
- 실제로 학습시키려면 조각을 따로 파일에 옮겨 scikit-learn · numpy(튜닝 조각은 scipy 도)를 설치한 뒤 실행해야 한다.

## 문법 — 형태와 규칙

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

rf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
rf.fit(X_train, y_train)            # 학습
print(rf.score(X_test, y_test))     # 정확도
print(rf.feature_importances_)      # 특성 중요도
```

- 모델은 `클래스(하이퍼파라미터=값)` 로 만들고, 하이퍼파라미터는 키워드 인자로 준다.
- 학습은 `fit(X, y)`, 예측은 `predict(X)`, 점수는 `score(X, y)` 다.
- 학습으로 얻은 값은 밑줄로 끝나는 속성(`coef_`, `intercept_`, `feature_importances_`, `oob_score_`, `best_params_`)에서 읽는다.
- `X` 는 「샘플 수 × 특성 수」 2차원 배열, `y` 는 샘플 수 길이의 1차원 배열이다.
- `load_iris()` 는 `.data` · `.target` · `.feature_names` 를 가진 묶음을, `load_iris(return_X_y=True)` 는 `(X, y)` 튜플을 돌려준다.
- 원본이 다룬 주요 하이퍼파라미터:

| 하이퍼파라미터 | 쓰이는 모델 | 뜻 |
|---|---|---|
| `alpha` | `Ridge` · `Lasso` | 규제 세기, 클수록 계수가 작아진다 |
| `max_depth` | 트리 · 포레스트 | 트리 최대 깊이, 과적합 제어 |
| `min_samples_split` | 트리 · 포레스트 | 이보다 적은 샘플의 마디는 나누지 않는다 |
| `min_samples_leaf` | 트리 | 리프에 남아야 할 최소 샘플 수 |
| `n_estimators` | 포레스트 · 부스팅 | 모델(트리) 개수 |
| `max_features` | 포레스트 | 분할마다 후보로 올릴 특성 수 (`'sqrt'` · `'log2'` · 비율) |
| `oob_score` | 포레스트 | `True` 면 OOB 점수를 계산 |
| `n_jobs` | 포레스트 · 탐색 | 병렬 작업 수, `-1` 은 모든 코어 |
| `random_state` | 대부분 | 난수 고정, 결과 재현용 |
| `cv` | `cross_val_score` · 탐색 | 교차 검증 조각 수 |
| `n_iter` | `RandomizedSearchCV` | 시험할 무작위 조합 수 |

## 어디서 틀리나

### 1. 스크립트를 돌리면 숫자가 나올 거라 기대한다
원본 예제의 모델 코드는 전부 문자열이다.
실행하면 코드 글자와 섹션 제목, 그리고 모델 선택 가이드 다섯 줄만 나온다.
정확도 · 계수 · OOB 점수를 보려면 조각을 따로 실행해야 한다.

### 2. 조각 하나만 떼어 돌리면 깨진다
「모델 비교」 조각은 `DecisionTreeClassifier` 를 사전에 넣지만 그 조각 안에서 `import` 하지 않는다 — 혼자 돌리면 `NameError` 가 난다.
같은 조각의 `AdaBoostClassifier(n_estimators=100, algorithm='SAMME')` 는 새 버전에서 돌지 않는다 — `algorithm` 인자는 1.6 에서 「1.8 에서 없앤다」고 예고됐고, 1.10.0 에서는 `TypeError` 가 난다. 새 버전에서는 `algorithm='SAMME'` 를 빼야 한다.
「하이퍼파라미터 튜닝」 조각은 `X`, `y` 를 만들지 않고 `grid.fit(X, y)` 를 부른다 — 앞 조각의 변수에 기댄다.
「선형 회귀」 조각은 `r2_score` 를 가져오지만 쓰지 않는다(`score` 가 대신 R² 를 낸다).
「결정 트리」 조각의 `DecisionTreeRegressor` 는 만들기만 하고 `fit` 줄은 주석 처리돼 있다.

### 3. 선형 회귀 결과가 실행마다 같다고 믿는다
선형 회귀 조각의 `train_test_split` 에는 `random_state` 가 없다.
다만 바로 앞에서 `np.random.seed(42)` 로 전역 난수를 고정했다. `random_state` 를 주지 않으면 scikit-learn 은 NumPy 의 전역 난수 생성기를 쓰므로(scikit-learn 용어집), 조각을 처음부터 다시 돌리면 분할도 같게 나온다 — 두 번 돌려 계수 `[ 3.0149  1.9597 -0.971 ]` 가 같은 것을 확인했다. 같은 프로세스에서 `train_test_split` 만 다시 부르면 분할이 달라진다.
재현이 중요하면 `random_state` 를 명시하는 편이 안전하다.

### 4. 「RandomForest 는 단일 DecisionTree 보다 거의 항상 성능이 좋다」
원본의 팁이다.
대개 그렇다는 경향이지 보장은 아니다 — 데이터가 아주 작거나 단순하면 차이가 없거나 트리가 나을 수도 있다.
또 포레스트는 트리 100그루의 투표라서, 단일 트리처럼 `export_text` 로 판단 과정을 한눈에 읽을 수 없다.

### 5. 「`n_estimators` 를 늘리면 성능이 올라가지만 속도가 느려진다」
원본의 팁이다.
속도(학습 · 예측 시간)는 트리 수에 비례해 늘어난다.
성능은 처음엔 오르지만 어느 정도부터는 거의 그대로다 — 끝없이 오른다고 읽으면 안 된다.
트리가 많을수록 투표 결과가 안정되는 것이지 각 트리가 똑똑해지는 것이 아니기 때문이다.

### 6. 「`max_depth` 로 과적합을 제어한다」
원본의 팁이며 맞다.
깊이가 깊을수록 질문이 잘게 쪼개져 학습 데이터의 잡음까지 외운다.
너무 얕으면 반대로 단순한 규칙조차 못 배운다(과소적합) — 값은 교차 검증이나 탐색으로 고른다.

### 7. 「`feature_importances_` 로 어떤 특성이 중요한지 파악할 수 있다」
원본의 팁이다.
이 값은 「이 모델이 분할에 얼마나 썼나」이지 「현실에서 원인인가」가 아니다.
서로 닮은 특성 둘이 있으면 중요도가 나뉘거나 한쪽에 몰릴 수 있다.

### 8. 무작위 탐색이 항상 낫다고 읽는다
원본 주석은 Random Search 를 「더 효율적」이라 한다.
같은 학습 횟수로 더 넓은 범위를 훑는다는 뜻이고, 운이 나쁘면 그리드보다 못한 조합을 고를 수도 있다.

## 구현 세부사항 대 언어 보장

| 이 문서의 서술 | 누가 보장하나 |
|---|---|
| 모든 모델이 `fit` · `predict` · `score` 를 가진다 | scikit-learn 라이브러리의 API 약속 (Python 언어와 무관) |
| `coef_` 가 `[3, 2, -1]` 근처로 나온다 | 아무도 보장하지 않는다 — 데이터와 잡음 크기에서 나오는 기대 |
| `random_state` 를 고정하면 같은 결과가 나온다 | scikit-learn — 같은 버전 · 같은 환경 안에서 (버전이 다르면 숫자가 달라질 수 있다, 확인 필요) |
| `n_jobs=-1` 은 모든 코어를 쓴다 | scikit-learn 과 그 병렬 실행 백엔드 |
| `AdaBoostClassifier(..., algorithm='SAMME')` 가 받아들여진다 | scikit-learn 버전에 따라 다르다 — 1.6 에서 `algorithm` 인자가 폐기 예고됐고 1.10.0 에서는 `TypeError` 가 난다 |
| RandomForest 가 단일 트리보다 낫다 | 아무도 보장하지 않는다 — 경험적 경향 |
| 삼중 따옴표 문자열 안 코드는 실행되지 않는다 | Python 언어 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓸 것 | 쓰지 말 것 |
|---|---|---|
| 작은 데이터, 선형 관계 | `LinearRegression`, `LogisticRegression` | 깊은 트리 · 큰 포레스트 |
| 비선형인데 판단 과정을 설명해야 함 | `DecisionTreeClassifier` (+ `export_text`) | 포레스트 · 부스팅 (해석이 어렵다) |
| 높은 성능이 우선 | `RandomForest`, `GradientBoosting` | 규제 없는 단일 깊은 트리 |
| 특성이 많음(고차원) | `SVM`, `Ridge` · `Lasso` | 규제 없는 선형 회귀 |
| 빠르게 기준선(프로토타입)을 세움 | `KNN` | 큰 그리드 탐색 |
| 쓸모없는 특성을 걸러내고 싶음 | `Lasso` | `Ridge` (계수를 0 으로 만들지 않는다) |
| 설정 조합이 적음 | `GridSearchCV` | — |
| 설정 범위가 넓고 시간이 한정됨 | `RandomizedSearchCV` | 거대한 `GridSearchCV` |

## 핵심 문장

1. **scikit-learn 모델은 모두 `fit` → `predict` → `score` 틀을 공유한다** — 그래서 모델 교체와 비교가 쉽다.
2. **선형 회귀는 계수로, 트리는 질문 사다리로 규칙을 보여 준다** — Ridge 는 계수를 줄이고 Lasso 는 0 으로 만든다.
3. **트리의 과적합은 `max_depth` · `min_samples_*` 로 누른다.**
4. **랜덤 포레스트는 서로 다른 표본 · 특성으로 키운 트리들의 투표다** — 트리 수를 늘리면 비용은 늘고 성능은 어느 선에서 멈춘다.
5. **모델 · 설정 고르기는 교차 검증으로 한다** — `cross_val_score` 로 비교하고 `GridSearchCV` · `RandomizedSearchCV` 로 탐색한다.

## 관련 자료

- `sklearn-basics` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- [sklearn-preprocessing](../09-sklearn-preprocessing/2-summary.md)
- `linear-algebra` — 같은 사이트의 관련 항목(이 폴더에 없어 링크를 걸지 않았다)
- 원본: study-site 항목 데이터 `data/python/data-science.json` 의 `sklearn-models`

## 용어 풀이

- **모델** — 데이터에서 규칙을 배워 답을 내는 객체.
- **하이퍼파라미터** — 학습 전에 사람이 정하는 설정값.
- **`fit` / `predict` / `score`** — 학습 / 예측 / 점수 메서드.
- **R²(결정계수)** — 회귀 예측이 실제 값의 흩어짐을 설명하는 정도, 1 에 가까울수록 좋다.
- **MSE** — 예측과 실제 값 차이의 제곱 평균.
- **과적합** — 학습 데이터의 잡음까지 외워 새 데이터에서 성능이 떨어지는 상태.
- **규제** — 계수 크기에 벌점을 주어 모델을 단순하게 하는 장치(L1 = Lasso, L2 = Ridge).
- **다중공선성** — 입력 특성끼리 강하게 닮은 상태.
- **결정 트리** — 「특성 ≤ 기준값?」 질문을 되풀이해 답을 내는 모델.
- **리프 노드** — 답을 내는 트리의 끝마디.
- **특성 중요도** — 특성이 모델 판단에 기여한 정도.
- **앙상블** — 여러 모델의 답을 합치는 방법.
- **랜덤 포레스트** — 부트스트랩 표본과 무작위 특성으로 키운 트리들의 앙상블.
- **부트스트랩** — 복원 추출로 만든 새 표본.
- **OOB** — 어떤 트리의 표본에 뽑히지 않은 샘플, 그 트리의 시험 문제로 쓴다.
- **교차 검증** — 학습/시험 역할을 돌려 가며 점수를 여러 번 재는 방법.
- **그리드 탐색 / 무작위 탐색** — 모든 조합 시험 / 일부 조합만 무작위로 시험.

## 더 들어가면

- 트리의 `feature_importances_` 는 분할로 줄어든 불순도를 특성별로 모아 정규화한 값이라 합이 1 이 된다(한 번도 나누지 못해 뿌리만 있는 트리면 모두 0 이다).
- `RandomForestClassifier` 는 단순 다수결이 아니라 트리들의 예측 확률을 평균해 가장 큰 클래스를 고른다 — 사용자 안내서가 「원 논문과 달리 분류기마다 한 표씩 던지게 하지 않고 확률 예측을 평균한다」고 적는다.
- 불순도 기반 중요도는 값의 종류가 많은 특성을 과대평가하는 경향이 있어, 순열 중요도(`permutation_importance`)를 함께 보기도 한다 — `feature_importances_` 의 문서가 이 경고와 대안을 함께 적는다.
- `GridSearchCV` 는 기본 설정에서 탐색이 끝난 뒤 최적 조합으로 전체 데이터에 한 번 더 학습해 `best_estimator_` 를 만든다(`refit=True` 가 기본값).
- `oob_score=True` 는 부트스트랩을 쓸 때(`bootstrap=True`, 기본값)만 쓸 수 있다 — `bootstrap=False` 와 함께 주면 `fit` 에서 `ValueError` 가 난다.
- 회귀 모델의 `score` 가 내는 R² 는 음수가 될 수도 있다 — 평균값으로 찍는 것보다 못한 예측일 때다(문서: 최고 점수는 1.0 이고 음수가 될 수 있다).
