# 로드맵의 새 주제 — math 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 19-matrices-as-transformations — 변환으로서의 행렬 (2026-12-23)

### 범위

- 행렬을 선형 변환으로 읽는 법(선형의 정의 · 열 = 기저가 가는 곳 · 곱 = 이어 붙이기), 랭크와 영공간(남는 차원 · 사라지는 방향), 직교(정규직교 · `QᵀQ = I` · 길이와 내적의 보존 · QR 분해), 투영(`P² = P` · 정규방정식), 최소제곱(투영으로 읽기), 정규방정식의 수치적 약점(`AᵀA`의 조건수 제곱 · QR과 라이브러리의 랭크 판정).
- 두 편(19 · 20)으로 나눈 주제의 앞 편이다. 고유값 · 특이값 · 차원 축소는 20의 몫이라 쓰지 않았다. 조건수는 "오차를 키우는 배율"이라는 뜻과 NumPy 문서의 정의만 적고, 특이값으로 정확히 적는 것은 20으로 넘겼다.
- 읽는 자리는 13 뒤, 14 앞이다. 폴더 번호는 19라 커리큘럼의 1.4 소절에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 17 → 18).
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합, 새 질문 1개) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 선형 변환 · 랭크 · 직교 · 투영 · 최소제곱 · 정규방정식 · QR을 찾았다.
- `cs/math/13`: 벡터 · 내적 · 노름 · 코사인 · 행렬곱의 계산과 메모리 배치. 다시 정의하지 않고 가리켰다.
- `cs/data-analysis/13`: 최소제곱의 통계 쪽(잔차 · R² · 이상값 · 추론)을 깊게 다루고, "잔차가 두 열과 직교"를 한 줄로 적는다. 이 주제는 그 한 줄을 풀어 쓴 쪽(투영 · 정규방정식의 유도 · 수치적 약점)만 쓰고 통계 쪽은 그 글로 보냈다.
- `cs/data-analysis/22`: 다중 회귀의 정규방정식과 다중공선성(닮은 변수)을 실험으로 다룬다. 이 주제의 장애 2(범주 열 전부 + 절편)는 "정확히 겹치는 열"의 경우만 쓰고, 닮은 연속 변수의 대처는 그 글로 보냈다.
- `cs/ai-engineering/24`: LoRA의 저랭크 곱과 파라미터 계산. 이 주제에는 "곱 `BA`의 랭크가 r을 넘지 못한다"는 한 줄만 두고 가리켰다. `cs/ai-engineering/05`(직교 회전 실험) · `06`(가중치 행렬)도 가리키기만 했다.
- `cs/math/15`: 반올림 단위 u와 큰 수 옆에서 작은 수가 사라지는 것. 가리켰다.
- `playground/cse/02-linear-algebra`: 선형대수 한 장 전체(벡터 공간 · 행렬식 · 고유값 · SVD · PCA까지)를 다룬 글이다. 절의 제목과 3.1 · 6.4 · 9절을 읽어 어긋나는 곳이 없는지 보았다. `cs/` 밖의 다른 꼴(실험 없음 · 근거 표기 없음)의 글이라 원고로 옮기지 않고, 사실은 아래 출처에서 새로 확인했다. 그 글에 있고 이 주제에 없는 것: 벡터 공간의 공리 · 행렬식 · 역행렬의 공식 · 그람–슈미트의 손계산.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- MIT OCW 18.06SC Linear Algebra(Fall 2011) 강의 요약 PDF 일곱 개 — "Linear transformations and their matrices" · "Independence, basis, and dimension" · "The four fundamental subspaces" · "Orthogonal vectors and subspaces" · "Projections onto subspaces" · "Projection matrices and least squares" · "Orthogonal matrices and Gram-Schmidt". 정의 · 식 · 2절의 3×4 행렬 · 5절의 세 점 예를 여기서 가져왔다. <https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/>
  - "Orthogonal matrices and Gram-Schmidt" 요약의 투영 식은 `P = Qᵀ(QᵀQ)⁻¹Qᵀ`로 찍혀 있는데(앞의 Q가 전치로 잘못 찍힌 것으로 보인다), 글에는 바로 뒤 문장의 `P = QQᵀ`만 썼다.
- Nicholas J. Higham, "Seven Sins of Numerical Linear Algebra"(2022-10-11) 둘째 항목 — `AᵀA`가 자료를 제곱하는 예 · 조건수의 제곱 · 정규방정식과 QR의 안정성. <https://nhigham.com/2022/10/11/seven-sins-of-numerical-linear-algebra/>
  - 그 글의 예는 2×2 행렬 `[[1,1],[ε,0]]`(`0 < ε < √u`)이다. 글의 6절 그림은 행을 하나 더한 3×2 행렬이라, 그 차이를 본문에 한 문장으로 적었다.
- LAPACK Users' Guide "Linear Least Squares (LLS) Problems" — `xGELS` · `xGELSY` · `xGELSS` · `xGELSD`. <https://www.netlib.org/lapack/lug/node27.html>
- NumPy 문서(v2.5) `numpy.linalg.lstsq` · `numpy.linalg.matrix_rank` · `numpy.linalg.cond`, PyPI의 최신 판(2.5.5), GitHub 태그 `v1.26.4`의 `numpy/linalg/linalg.py`(docstring · `rcond`의 판별 변화)와 `numpy/linalg/umath_linalg.cpp`(`dgelsd`).
- Hu 외, "LoRA"(arXiv 2106.09685) 초록과 4.1절 — `W₀ + BA`의 모양.
- 받아 두었으나 글에 쓰지 않은 것: 18.06SC "Column space and nullspace" · "Solving Ax = b" 요약, Strang "The Fundamental Theorem of Linear Algebra"(1993), MIT 18.335 README.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, 2026-12-23. 모두 두 번 돌려 출력이 같음을 확인했다(결정적 계산).

- `MatTransform.java`(OpenJDK 21.0.5 temurin, 외부 라이브러리 없음): 회전 · 이동 · 곱의 순서 / 부분 피벗 소거로 센 랭크와 영공간 / 직교 행렬과 기울임 / 세 점의 최소제곱 / 거의 겹친 두 열에서 정규방정식과 하우스홀더 QR / 시각을 그대로 넣은 직선.
- `cond.py` · `check.py`(Python 3.12.7 + NumPy 1.26.4): 조건수 · `matrix_rank` · `lstsq`의 랭크 / 범주 열 전부 + 절편 / 유사역행렬로 되돌리기 / 투영 행렬의 성질.
- `MgsNote.java`: 그람–슈미트로 Q를 따로 만들어 푼 최소제곱이 틀어지는 것(적용 2절의 한 줄).
- 글을 다 쓴 뒤 세 프로그램을 한 번 더 돌려, 글에 실은 출력과 글자까지 같음을 확인했다(Python은 Anaconda 배포의 3.12.7 — 이 PC의 기본 `python3`에는 NumPy가 없다).
- 처음 짠 실험은 "정규방정식의 오차가 ε에 따라 서서히 커진다"를 보이려 했으나 그렇게 나오지 않았다(ε = 10⁻⁴에서 여덟째 자리가 어긋난 것 말고는 10⁻⁷까지 맞다가 10⁻⁸에서 `NaN`). 나온 대로 적고, `NaN` 대신 그럴듯한 틀린 수가 나오는 경우는 시각 열 실험으로 보였다.
- 돌리지 않은 것: LAPACK 루틴의 직접 호출, 큰 행렬의 시간 비교, NumPy 2.x에서의 같은 실험(이 PC의 판은 1.26.4다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/math/13-linear-algebra-essentials/2-summary.md` — "관련 주제·근거"의 "선행·같은 영역" 목록에: `[19-matrices-as-transformations](../19-matrices-as-transformations/2-summary.md) — 행렬을 변환으로 읽기(랭크 · 직교 · 투영 · 최소제곱)`.
- `cs/data-analysis/13-linear-regression/2-summary.md` — 2절의 "선형대수로 보면 … 그림자를 찾는 문제다" 줄 끝이나 "관련 주제·근거"에: `math/19 — 투영과 정규방정식의 유도, AᵀA의 약점`.
- `cs/data-analysis/22-multiple-and-logistic-regression/2-summary.md` — 1절의 "계수는 정규방정식을 풀어 구한다" 줄이나 2절(다중공선성) 끝에: `math/19 — 랭크 부족과 조건수`.
- `cs/ai-engineering/05-embeddings-and-similarity/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "직교 회전" 줄에: `math/19 3절`.
- `cs/ai-engineering/06-transformer-and-attention/2-summary.md` — 행렬곱 표의 "투영 W_Q·W_K·W_V·W_O" 칸에: `math/19 — 행렬 = 선형 변환`.
- `cs/ai-engineering/24-fine-tuning-vs-rag-decision/2-summary.md` — 3절(LoRA) 끝에: `math/19 2절 — 랭크`.
- `cs/math/15-numerical-stability/2-summary.md` — "관련 주제·근거"에: `19 — 반올림이 AᵀA를 특이 행렬로 만드는 예`.
- `cs/math/16-math-symptom-index/2-summary.md` — 증상 표에 "회귀 기울기의 부호가 뒤집힘 · `Singular matrix`" 줄을 넣을 때 19번으로.
- 이 주제의 "후속: 20 — 고유값과 SVD"는 폴더가 아직 없어 링크 없이 글자로만 적었다. 20이 생기면 이 주제의 "관련 주제·근거"와 6절 · 장애 3의 "다음 편(20)"에 링크를 넣는다.

### 확인하지 못한 것

- LAPACK Users' Guide의 판 번호는 연 쪽에서 확인하지 못해 글에 적지 않았다.
- Higham의 글은 블로그 글이다(같은 내용의 책 절 번호는 확인하지 않았다).
- NumPy 2.x에서의 실행 결과는 보지 않았다. `lstsq`의 `rcond` 기본이 2.0에서 바뀐 것은 문서와 1.26.4 소스의 설명으로만 확인했다.
- `solve(XᵀX, Xᵀy)`가 특이 행렬에서 오류를 내는지 여부는 자료와 판에 따라 다르다. 작성 환경의 한 자료에서 본 결과만 적었다.
- "그람–슈미트로 만든 Q의 열이 반올림 때문에 직각이 아니었다"는 해석으로 적었다. 대조 때 NumPy로 같은 계산을 해 보니 두 열의 내적이 ε = 10⁻⁶에서 6.3×10⁻¹¹, ε = 10⁻⁸에서 −7.1×10⁻⁹였다(해석과 맞는다. `MgsNote.java` 자체에서 잰 값은 아니다).
- 읽는 차례("13 뒤 · 14 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 17 뒤에 놓인다.

### 출처 대조

정리 글의 목록 줄 120개와 정답 · 단계 학습을 출처(새로 받은 18.06SC 요약 · Higham의 글 · LAPACK Users' Guide · NumPy 문서와 1.26.4 소스 · LoRA 논문), 다시 돌린 실험, 식의 유도로 대조했다(2026-12-23). 글에 실은 실험 출력 48줄은 다시 돌린 출력과 글자까지 같았다. 고친 것은 열한 가지다. (1) ε = 10⁻⁴의 정규방정식 해가 소수 여덟째 자리에서 어긋나는데 "10⁻⁷까지 열 자리가 맞았다"고 한 것. (2) 정규방정식이 서서히 틀어지는 모습을 적용 3절이 보인다고 한 것(그 출력에는 없다). (3) "QR이 아홉 자리까지 맞았다"(오차는 약 2×10⁻⁹). (4) "조건수가 크면 어떤 방법이든 자리를 잃는다"(6절의 QR이 반례). (5) "랭크 값이 유일한 신호"(특이값도 돌려준다). (6) "순서를 바꾸면 다른 변환"(평면의 두 회전은 순서를 바꿔도 같다). (7) "투영은 랭크가 줄어든다"(열공간이 전체 공간이면 `P = I`). (8) 직교가 아니면 거리가 늘 달라진다고 읽히는 문장과, 유사도 순위를 지키려면 직교가 필요하다는 문장(직교 행렬의 상수배도 코사인 순위를 지킨다). (9) 범주 열 장애의 "실행할 때마다 계수가 다르다"(근거 없음 — 지웠다). (10) math/06이 소거의 n³을 다룬다고 한 것(그 글에 없다). (11) 실험 출력의 `n2`를 정의하지 않은 것. 적용 3절의 증상 "표본을 바꾸면 값이 크게 달라진다"는 시각 17억에서 같은 식을 다시 계산해 확인했다(표본 10개 −0.0101 · 앞 9개 −0.0073 · 12개 −0.0175, 뒤 9개는 0으로 나눔). 남은 약한 곳: 장애 3 · 4의 현상은 실제 사례의 출처가 없는 설명용 상황이다. 18.06SC "Independence, basis, and dimension" 요약은 둘째 특수해를 `(−1, 0, 0, −1)`로 적었는데 넷째 열이 첫째 열과 같으므로 `(−1, 0, 0, 1)`이 맞고, 글은 뒤의 것을 썼다.

## 20-eigen-and-svd — 고유값과 SVD (2026-12-23)

### 범위

- 고유값 · 고유벡터(정의 · `det(A − λI) = 0` · 대각합과 행렬식 · 복소수 고유값 · 고유벡터가 모자란 행렬), 대각화와 거듭제곱(`Aᵏ = SΛᵏS⁻¹` · 피보나치 · 1을 넘는 고유값), 대칭 행렬(`A = QΛQᵀ` · `AᵀA`의 고유값이 0 이상), SVD(정의 · `AᵀA`와의 관계 · A의 고유값과 다른 수라는 것), 특이값으로 읽는 랭크 · 2-노름 조건수 · 유사역행렬, 저랭크 근사(에카르트–영 정리 · 남긴 비율 · 저장 수), PCA(두 길 · 평균 빼기 · 크기 맞추기 · 맞지 않는 경우), 라이브러리의 약속(`eig` · `eigh` · `svd`의 순서와 부호 · `full_matrices`).
- 두 편(19 · 20)으로 나눈 주제의 뒤 편이다. 19가 미뤄 둔 두 가지(조건수를 특이값으로 적기 · 차원을 줄일 때 잃는 양)를 5절 · 6절에서 받았다.
- 읽는 자리는 19 뒤, 14 앞이다. 커리큘럼의 1.4 소절 19 줄 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 18 → 19).
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 1개) · `metadata.md`.
- 표기: 제목과 본문은 '고유값'으로 적었다. `cs/ai-engineering/02`는 '고윳값'으로 적는다 — 본문 2절에 같은 말이라고 한 번 밝혔다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 고유값 · 고윳값 · 특이값 · SVD · eigen · PCA · 주성분을 찾았다.
- `cs/` 안에서 걸린 것은 `ai-engineering/02`의 한 줄(같은 행렬을 t번 곱할 때 고윳값에 따른 폭주 · 소실)과 19편뿐이다. 나머지는 "고유한 값"이라는 다른 뜻의 '고유값'이었다. `ai-engineering/02`의 그 줄은 다시 쓰지 않고 2절 · 장애 5에서 가리켰다.
- 목록이 선수로 적은 `data-analysis/33`(PCA)은 이 작업 트리에 아직 없다. 이 주제의 7절은 PCA를 선형대수 쪽(SVD와의 관계 · 전처리가 방향을 바꾸는 까닭)까지만 쓰고, 쓰임새(성분 수 고르기의 통계적 기준 · 해석 · 다른 차원 축소 방법)는 쓰지 않았다. 그 주제를 쓸 때 겹침을 다시 본다.
- `cs/math/19`: 랭크 · 영공간 · 직교 행렬 · 투영 · 최소제곱 · 조건수의 뜻 · `lstsq`의 랭크 판정. 다시 정의하지 않고 가리켰다. 19의 실험 행렬 둘(3×4 랭크 2 · `[[1,1],[ε,0],[0,ε]]`)을 다시 써서 특이값으로 읽었다.
- `cs/math/08`: 분산 · 공분산의 정의. 가리켰다.
- `cs/ai-engineering/05`의 차원 절단(Matryoshka)은 학습으로 앞쪽 차원에 정보를 모으는 방법이라 PCA와 다르다 — "관련 주제"에 그렇게 적고 가리켰다. `ai-engineering/24`(LoRA)는 19가 이미 가리켰고 여기서는 "미리 정한 랭크"와 "줄인 랭크"의 차이 한 줄만 두었다.
- 마르코프 행렬과 정상 상태는 뒤 주제(22)의 몫이라 정의와 "고유값 1" 한 줄만 두었다. 22의 폴더가 아직 없어 링크 없이 글자로 적었다.
- `playground/cse/02-linear-algebra`(8 · 10 · 11절이 고유값 · SVD · PCA)는 `cs/` 밖의 다른 꼴(실험 없음 · 근거 표기 없음)의 글이다. 19 때와 같이 원고로 옮기지 않았고 사실은 아래 출처에서 새로 확인했다. `playground/cse/19-data-mining` · `playground/python/python-data-science/04-sympy-basics`에도 낱말이 걸리지만 쓰임(도구 사용법 · 목록)이 달라 겹치지 않는다.
- 그 밖에 뺀 것: 행렬식의 계산법, 조르당 꼴, 복소 행렬과 에르미트 행렬, 미분방정식과 `e^{At}`, QR 알고리즘의 동작, 무작위 SVD의 동작, 스펙트럼 그래프 이론.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- MIT OCW 18.06SC Linear Algebra(Fall 2011) 강의 요약 PDF — "Eigenvalues and eigenvectors" · "Diagonalization and powers of A" · "Markov matrices; Fourier series" · "Symmetric matrices and positive definiteness" · "Similar matrices and Jordan form"(첫 절) · "Positive definite matrices and minima"(양의 준정부호의 정의만) · "Singular value decomposition". 정의 · 식 · 예의 행렬(`[[3,1],[1,3]]` · `[[4,4],[−3,3]]` · `[[4,3],[8,6]]`) · 피보나치를 여기서 가져왔다. <https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/>
  - "Singular value decomposition" 요약에는 "The columns of U and V are bases for the row and column spaces, respectively"라는 문장이 있는데 끝의 정리(v가 행공간 · u가 열공간)와 반대다. 글은 끝의 정리와 Higham의 글을 따랐다.
  - 같은 요약은 `[[4,4],[−3,3]]`의 `u₁`을 `(1, 0)`으로 적고 NumPy는 `(−1, 0)`을 돌려준다. `v₁`의 부호도 함께 반대인 같은 분해라는 것을 본문에 적었다.
  - "Eigenvalues and eigenvectors" 요약의 "In order for λ to be an eigenvector"는 eigenvalue의 오식으로 읽었다.
- Nicholas J. Higham, "What Is the Singular Value Decomposition?"(2020-10-13) — 식은 쪽의 그림에 붙은 LaTeX 글(alt)에서 읽었다. <https://nhigham.com/2020/10/13/what-is-the-singular-value-decomposition/>
- Nicholas J. Higham, "What Is a Condition Number?"(2020-03-19) — `κ(A) = ‖A‖‖A⁻¹‖`. 2-노름 조건수가 "가장 큰 특이값 ÷ 가장 작은 특이값"이라는 것은 본문에는 없고 댓글의 물음에 저자가 그렇다고 답한 것이 있다. 글에는 `A⁻¹ = VΣ⁻¹Uᵀ`에서 유도해 적고 NumPy 문서(`cond`의 기본 = SVD로 구한 2-노름)를 근거로 달았다. <https://nhigham.com/2020/03/19/what-is-a-condition-number/>
- Tim Roughgarden · Gregory Valiant, Stanford CS168 강의 노트 Lecture 7(2024-04-23) · 8(2024-04-25) · 9(2024-04-30) — PCA의 정의와 전처리 · 맞지 않는 경우 · 거듭제곱 반복의 걸음 수 · k 고르기 · PCA와 SVD의 관계. <https://web.stanford.edu/class/cs168/>
- LAPACK Users' Guide "Symmetric Eigenproblems (SEP)" · "Nonsymmetric Eigenproblems (NEP)" · "Singular Value Decomposition (SVD)"(드라이버) · "Singular Value Decomposition"(계산 루틴). <https://www.netlib.org/lapack/lug/node29.html>
- NumPy 문서(v2.5) `numpy.linalg.svd` · `eig` · `eigh` · `eigvalsh` · `cond` · `pinv` · `matrix_rank`, PyPI의 최신 판(2.5.5), GitHub 태그 `v2.5.5`의 `numpy/linalg/_linalg.py`(LAPACK 루틴 이름).
- scikit-learn 문서(1.10.0) `sklearn.decomposition.PCA`, PyPI의 최신 판(1.10.0), GitHub 태그 `1.10.0`과 `1.5.1`의 `sklearn/decomposition/_pca.py`, 태그 `1.10.0`의 `sklearn/utils/extmath.py`(`svd_flip`).
- 받아 두었으나 글에 쓰지 않은 것: 18.06SC "Differential equations and e^{At}" · "Complex matrices; fast Fourier transform" · "Change of basis; image compression" 요약, Shlens "A Tutorial on Principal Component Analysis"(arXiv 1404.1100), scikit-learn 사용 안내의 분해 장.
- 열지 못한 것: Jolliffe · Cadima(2016)의 PCA 개관 논문(출판사와 PMC 모두 본문이 오지 않았다) — 쓰지 않았다. Eckart · Young(1936) 원 논문 — 정리는 Higham의 글이 적은 꼴로 옮기고 본문에 그렇게 밝혔다.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, 2026-12-23. `bigsvd.py`를 빼고 모두 두 번 돌려 출력이 같음을 확인했다. 글에 실은 출력 줄은 스크립트로 실행 출력과 글자까지 대조했다(다른 줄 0).

- `EigenPower.java`(OpenJDK 21.0.5 temurin, 외부 라이브러리 없음): 방향이 그대로인 벡터 / 거듭 곱했을 때의 방향 / 거듭제곱 반복의 걸음 수 / 피보나치 / 고유값 1.1과 0.9. (1)의 출력은 줄 수 때문에 글에 싣지 않았고 (2)는 여덟 줄 가운데 넷, (4)는 다섯 줄 가운데 넷만 실었다(본문의 실험 표시에 적었다).
- `svd.py`(Python 3.12.7 Anaconda 배포 + NumPy 1.26.4): 강의의 두 행렬의 SVD / 특이값의 비와 조건수 / 8×6 표의 저랭크 근사 / 유사역행렬.
- `pca.py`(같은 Python + scikit-learn 1.5.1): PCA의 두 길 / 평균을 빼지 않은 경우 / 단위와 표준화 / 부호(복원 추출 200번) / 겹친 열의 공분산 / `full_matrices`의 크기.
- `flip.py`(같은 환경, 출처 대조 때 더함): `PCA`의 부호 규칙이 복원 추출 200번에서 뒤집히는 횟수 — 표준화한 자료 13번 · 하지 않은 자료 0번.
- `bigsvd.py`: 200000×10 행렬의 기본 SVD. `ulimit -v 4000000`을 건 셸에서 한 번 돌려 `MemoryError`를 받았다.
- 처음 만든 PCA 자료(CPU 사용률 · 응답 시간 · 대기 길이)는 평균 벡터의 방향과 퍼진 방향이 거의 같아(내적 0.999) "평균을 빼지 않으면"의 차이가 보이지 않았다. 첫 열을 유휴율로 바꿔 두 방향이 다르게 한 뒤 다시 돌렸다(내적 0.675).
- 돌리지 않은 것: NumPy 2.x · scikit-learn 1.10에서의 같은 실험(이 PC의 판은 1.26.4 · 1.5.1이다), 메모리 상한 없이 큰 SVD를 돌려 프로세스가 죽는 경우, LAPACK 루틴의 직접 호출, 큰 행렬에서의 시간 비교.

### 넣을 링크

기존 글과 19편은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/math/19-matrices-as-transformations/2-summary.md` — "관련 주제·근거"의 "후속: 20 — 고유값과 SVD" 줄을 `[20-eigen-and-svd](../20-eigen-and-svd/2-summary.md)` 링크로. 들머리 문단 · 6절(조건수) · 장애 3의 "다음 편(20)"에도 같은 링크(각각 20의 5절 · 6절).
- `cs/math/13-linear-algebra-essentials/2-summary.md` — "관련 주제·근거"의 같은 영역 목록에: `20 — 고유값 · SVD · 차원 축소`.
- `cs/math/15-numerical-stability/2-summary.md` — "관련 주제·근거"에: `20 — 0이어야 할 고유값이 작은 음수로 나오는 예`.
- `cs/math/16-math-symptom-index/2-summary.md` — 증상 표에 "차원을 줄인 결과가 지표 하나와 같음 · 성분의 부호가 뒤집힘 · `sqrt`의 `NaN` · SVD의 `MemoryError`" 줄을 넣을 때 20번으로.
- `cs/ai-engineering/02-gradient-descent-and-backprop/2-summary.md` — "Goodfellow 외 8.2.5 … 고윳값" 줄 끝에: `math/20 2절 — 거듭 곱하면 고유값의 거듭제곱만 남는다`.
- `cs/ai-engineering/05-embeddings-and-similarity/2-summary.md` — 4절(차원 절단)의 끝이나 "관련 주제"에: `math/20 6절 — 저랭크 근사(잃는 양을 특이값으로 재기)`.
- `cs/data-analysis/13-linear-regression/2-summary.md` — "관련 주제·근거"에: `math/20 7절 — 회귀(세로 거리)와 PCA(수직 거리)의 차이`.
- `cs/data-analysis/33`(PCA)이 쓰이면 그 글의 선행에 이 주제를 넣는다.
- 이 주제의 "후속: 22 — 마르코프 연쇄"는 폴더가 아직 없어 링크 없이 글자로만 적었다. 22가 생기면 2절의 마르코프 줄과 "관련 주제·근거"에 링크를 넣는다.

### 확인하지 못한 것

- 에카르트–영 정리의 원 논문과 증명은 보지 않았다(Higham의 글의 서술과 실험의 한 예로만 확인).
- LAPACK Users' Guide의 판 번호는 연 쪽에서 확인하지 못했다. 쪽 아래의 날짜(1999-10-01)만 적었다.
- scikit-learn 문서의 "effectively doubles the condition number"는 글에서 "자릿수가 두 배(= 조건수의 제곱)"로 읽었다 — 해석이라고 표시했다.
- `eigh`가 복원 추출 200번에서 부호를 한 번도 바꾸지 않은 것은 이 환경 · 이 자료에서 본 결과다. 문서가 약속하는 성질이 아니라고 본문에 적었다. `numpy.linalg.svd`의 112번도 같은 조건의 관측값이다.
- `MemoryError`의 글은 `ulimit -v`를 건 조건에서 받은 것이다. 상한이 없는 환경에서 어떻게 죽는지는 돌려 보지 않았다.
- 장애 1 · 2 · 5의 현상은 실제 사례의 출처가 없는 설명용 상황이다(원인과 수치는 실험으로 보였다). 세 곳 모두 본문에 "(설명용 상황)"을 적었다.
- NumPy 2.x · scikit-learn 1.10에서의 실행 결과는 보지 않았다. 문서(2.5 · 1.10.0)와 실험 환경(1.26.4 · 1.5.1)의 판이 다르다.
- 읽는 차례("19 뒤 · 14 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 19 뒤, 영역의 끝에 놓인다.

### 출처 대조

정리 글의 목록 줄 134개("관련 주제·근거" 앞까지)와 정답 · 단계 학습을 새로 받은 출처(18.06SC 요약 7편 · Higham의 글 둘 · CS168 강의 노트 셋 · LAPACK Users' Guide · NumPy 문서와 2.5.5 소스 · scikit-learn 문서와 1.10.0 · 1.5.1 소스 · PyPI의 최신 판), 다시 돌린 실험, 식의 유도로 대조했다(2026-12-23). 글에 실은 실험 출력 74줄은 다시 돌린 출력과 글자까지 같았다. 고친 것은 아홉 가지다. (1) 거듭 곱하면 "가장 큰 고유값의 방향만 남는다"에 조건(절댓값이 가장 큰 고유값이 하나 · 시작 벡터에 그 성분이 있음)이 없던 것 — `[[0,1],[1,0]]`은 고유값이 1과 −1이라 `(1,0)`이 두 방향을 오간다. 거듭제곱 반복의 가정도 "절댓값이 가장 큰"으로 고쳤다. (2) 평균을 빼지 않으면 첫 방향이 평균 쪽이라는 말에 조건(평균이 퍼진 폭보다 훨씬 클 때)을 달았다 — 같은 자료의 평균을 `(1,1,1)`로 옮기면 내적이 0.37이다. (3) "숫자가 큰 열"이 방향을 정한다 → 퍼진 폭의 숫자가 큰 열(값이 100만 근처여도 거의 변하지 않는 열은 첫 방향을 차지하지 않는다). (4) 정답 8의 "비율 0.99는 한 열의 분산이 나머지보다 훨씬 크다는 뜻" — ms 자료에서 응답 시간의 분산은 전체의 87%이고, 0.99에는 세 열이 함께 움직이는 몫이 섞여 있다. (5) `svd_flip`의 규칙이면 부호가 정해진다고 읽히던 대처 — 표준화한 자료에서 200번 가운데 13번 뒤집혔다(`flip.py`). (6) 대칭 행렬에 `eig`를 쓰면 "정렬되지 않은 결과를 받는다" → 순서가 보장되지 않는다. (7) 실험 (5)가 25걸음 뒤에 커진다고 한 것(가장 작은 것은 38걸음째). (8) SVD의 '회전'에 뒤집기도 들어간다는 것. (9) 양의 준정부호의 출처가 없던 것. 남은 약한 곳: 에카르트–영 정리의 증명은 보지 않았고, 장애 1 · 2 · 5의 현상은 실제 사례의 출처가 없는 설명용 상황이다.

## 21-derivatives-gradients-and-chain-rule — 미분 · 기울기 · 연쇄 법칙 (2026-12-23)

### 범위

- 미분(할선의 극한 · 차분 몫 · 변화율 · 꺾인 점 · 손으로 쓰는 법칙 여섯), 1차 근사(정의를 뒤집어 읽은 식 · 오차가 거리의 제곱 · 2차 근사는 식만), 한 변수의 연쇄 법칙, 편미분과 접평면 근사(선형화 · 매끄러움 가정 · 민감도와 단위), 기울기 벡터와 방향 미분(가장 가파른 방향 · 등고선에 직각 · 반대 방향이 최솟값을 가리키지 않는 경우), 여러 변수의 연쇄 법칙(두 길의 합 · 야코비 행렬의 곱 · 순방향과 역방향의 비용 한 줄), 수치 미분(전진 · 중앙 차분 · 절단 오차와 반올림 오차 · 도구의 기본 걸음).
- 읽는 자리는 20 뒤, 14 앞이다. 커리큘럼의 1.4 소절 20 줄 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 19 → 20).
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합, 새 질문 없음) · `metadata.md`.
- 표기: 벡터 `∇f`는 '기울기 벡터', 한 변수의 것은 '미분'이나 '기울기'로 적었다. `cs/ai-engineering/02` · `cs/data-analysis/22`는 벡터도 '기울기'로 적는다 — 5절에 같은 말이라고 한 번 밝혔다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 편미분 · 연쇄 법칙 · chain rule · 도함수 · 야코비 · 자동 미분 · autograd · 테일러를 찾았다.
- `cs/ai-engineering/02`: 계산 그래프 · 그래프 위의 연쇄 법칙(경로의 곱과 합 · `+=` 누적) · 역전파 · 중앙 차분으로 하는 기울기 검사(실험 A) · 학습률과 발산 · 기울기 소실과 폭주를 깊게 다룬다. 이 주제는 그 글이 정의 없이 쓰는 것(미분 · 편미분 · 기울기 벡터 · 연쇄 법칙이 왜 곱이고 왜 합인가)만 쓰고, 역전파 · 학습률 · 소실과 폭주는 한 줄씩 두고 그 글로 보냈다. 기울기 검사는 그 글에 한 번 나오므로 여기서는 "검사가 식이 맞아도 실패하는 경우"(걸음 · 자료형 · 꺾인 점)를 썼다.
- `cs/data-analysis/22`: 경사 하강의 정의(단일 출처)와 정규방정식. 다시 정의하지 않고 가리켰다.
- `cs/math/10`: `ρ/(1−ρ)`. 실험의 함수로 빌려 쓰고 가리켰다. `cs/math/13`: 내적과 `cos θ`. `cs/math/15`: ulp · 기계 엡실론 · 파국적 상쇄. `cs/math/19`: 행렬 = 선형 변환 · 곱 = 이어 붙이기. 넷 다 다시 정의하지 않았다.
- `cs/data-analysis/13`: 외삽. 장애 4에서 가리켰다. 그 글의 '기울기'는 회귀 직선의 계수라 미분의 정의와 겹치지 않는다.
- `playground/cse/01-calculus`: 미적분 한 장 전체(극한 · 미분 · 적분 · 급수 · 다변수 · 벡터 미적분)를 다룬 글이다. 절의 제목과 6.2 · 6.3절을 읽어 이 주제와 다르게 적은 곳이 없는지 보았다. `cs/` 밖의 다른 꼴(실험 없음 · 근거 표기 없음)의 글이라 19 · 20 때와 같이 원고로 옮기지 않고, 사실은 아래 출처에서 새로 확인했다. 그 글에 있고 이 주제에 없는 것: 극한의 ε-δ 정의 · 적분 · 급수와 수렴 판정 · 테일러 급수 · 헤시안 · 라그랑주 승수법 · 벡터 미적분.
- `playground/python/python-data-science/04-sympy-basics`(기호 미분 도구의 사용법) 등 나머지 걸린 글은 쓰임이 달라 겹치지 않는다.
- 그 밖에 뺀 것: 극한과 연속의 엄밀한 정의, 몫의 법칙 · 삼각함수의 미분 · 음함수 미분, 적분, 테일러 급수의 일반 꼴, 헤시안과 2계 조건, 뉴턴법, 자동 미분의 구현(이중수 · 테이프).

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- MIT OCW 18.01SC Single Variable Calculus(Fall 2010) 강의 노트 PDF — "Geometric Interpretation of Differentiation" · "Geometric definition of the derivative" · "Slope as Ratio" · "Main Formula" · "Rates of Change" · "Physical Interpretation of Derivatives" · "Differentiable Implies Continuous" · "Introduction to General Rules for Differentiation" · "Product formula (General)" · "Chain Rule" · "Natural log" · "Derivative of aˣ" · "The Most Natural Logarithmic Function" · "Introduction to Linear Approximation" · "Linear Approximation and the Definition of the Derivative" · "The Formula for Quadratic Approximation". 정의 · 식 · `sin¹⁰t`의 예를 여기서 가져왔다. <https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/>
- MIT OCW 18.02SC Multivariable Calculus(Fall 2010) 강의 노트 PDF — "Partial derivatives" · "The Tangent Approximation"(1 · 2절) · 같은 노트의 4절 "Critique of the approximation formula" · "Chain rule" · "Gradient: definition and properties" · "Directional Derivatives". 정의 · 식 · 예 셋(`x³ + 3y²` · `x³y⁴` · 상자의 부피)과 연쇄 법칙의 예를 여기서 가져왔다. <https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/>
  - "Chain rule" 노트는 `w = x²y + y² + x`, `x = u²v`, `y = uv²`, `(u, v) = (1, 2)`의 답을 `(5)(4) + (12)(4) = 68`로 적는다. `x = 2`, `y = 4`를 `∂w/∂x = 2xy + 1`에 넣으면 17이라 `17 × 4 + 12 × 4 = 116`이 맞다. 수치 미분으로도 116이 나왔다. 글에는 116을 쓰고 본문(6절 실험 아래)과 "근거"에 노트의 값이 다르다고 적었다.
  - "Directional Derivatives" 노트의 기울기 기호는 받은 글에서 `V`로 깨져 읽힌다(∇). 식은 문맥으로 읽었다.
- Goodfellow · Bengio · Courville, 『Deep Learning』(2016) 웹판 4장(4.3 · 4.3.1 · 그림 4.6의 설명)과 6장 6.5.2(식 6.44 ~ 6.46). 웹판은 쪽을 그림처럼 놓은 HTML이라 글자만 뽑아 읽었다(식의 일부 기호는 빠져 있어 앞뒤 문장으로 확인했다). <https://www.deeplearningbook.org/contents/numerical.html> · <https://www.deeplearningbook.org/contents/mlp.html>
- Baydin · Pearlmutter · Radul · Siskind, "Automatic Differentiation in Machine Learning: a Survey"(arXiv 1502.05767 v4, 2018-02-05) 2 · 2.1 · 3.1 · 3.2절과 그림 3 — 수치 미분의 두 오차 · 전진과 중앙 차분 · O(n) · 순방향과 역방향의 비용. <https://arxiv.org/abs/1502.05767>
- SciPy 문서(1.18.0) `scipy.optimize.approx_fprime` · `check_grad`, PyPI의 최신 판(1.18.1), GitHub 태그 `v1.18.1`의 `scipy/optimize/_numdiff.py` · `_optimize.py`와 실험에 쓴 1.17.1의 `_numdiff.py`(`approx_derivative`가 `x + h == x`이면 상대 걸음으로 바꾸는 줄).
- PyTorch 문서(2.16) `torch.autograd.gradcheck` · "Autograd mechanics"의 "Gradients for non-differentiable functions", PyPI의 최신 판(2.16.0).
- 받아 두었으나 글에 쓰지 않은 것: 18.01SC "Physical Interpretation of Derivatives"(호박 떨어뜨리기 예), Baydin 외의 3.1절(이중수).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, 2026-12-23. 모두 두 번 돌려 출력이 같음을 확인했다. 글에 실은 출력 줄은 스크립트로 실행 출력과 글자까지 대조했다(다른 줄 0).

- `Deriv.java`(OpenJDK 21.0.5 temurin, 외부 라이브러리 없음): 할선의 기울기 / 1차 근사의 오차와 먼 곳 / 수치 미분의 걸음(`double` · `float` · 값이 큰 입력) / 편미분 · 방향 미분 · 접평면 근사 / 연쇄 법칙(두 길의 합 · 야코비 전치의 곱 · `sin¹⁰t`) / 민감도와 단위 / 골짜기에서의 방향 / 꺾인 점 / 기울기 검사. 줄 수 때문에 여러 묶음에서 일부 줄만 실었고 실험 표시마다 몇 줄 가운데 몇 줄인지 적었다. (4b) 접평면 근사의 출력은 글에 싣지 않았다.
- `gradcheck.py`(Python 3.12.7 Anaconda 배포 + PyTorch 2.10.0 + SciPy 1.17.1 + NumPy 1.26.4): `gradcheck`의 `float64` · `float32` / 꺾인 점의 자동 미분 값과 `gradcheck` / `approx_fprime` · `check_grad`.
- 처음에는 "SciPy의 기본 걸음(절대값 1.49×10⁻⁸)이 `x = 10⁹`에서 0을 돌려준다"를 보이려 했으나 그렇게 나오지 않았다(`approx_fprime`이 2×10⁹를 돌려줬다). 소스를 읽어 걸음이 0이 되면 상대 걸음으로 바꾼다는 것을 확인하고, 직접 짠 차분에서만 0이 나온다는 쪽으로 고쳐 적었다.
- 글을 다 쓴 뒤 두 프로그램을 한 번 더 돌려, 글에 실은 출력 78줄이 실행 출력과 글자까지 같음을 다시 확인했다(이 PC의 기본 `python3`에는 NumPy · PyTorch가 없어 Anaconda 배포의 것으로 돌렸다). 정리 글을 450줄에 맞추느라 출력 세 줄((3b)의 h = 10⁻³ · (4)의 0° · (12)의 수치 기울기)을 빼고 줄 수 표시를 고쳤다.
- 돌리지 않은 것: PyTorch 2.16 · SciPy 1.18에서의 같은 실험(이 PC의 판은 2.10.0 · 1.17.1이다), GPU에서의 `gradcheck`, 입력이 많은 함수에서의 수치 미분과 자동 미분의 시간 비교.

### 넣을 링크

기존 글과 19 · 20편은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/ai-engineering/02-gradient-descent-and-backprop/2-summary.md` — "관련 주제·근거"의 "선행" 목록에: `[math/21-derivatives-gradients-and-chain-rule](../../math/21-derivatives-gradients-and-chain-rule/2-summary.md) — 미분 · 편미분 · 기울기 벡터 · 연쇄 법칙의 정의`. "해결하는 문제"의 "*기울기(gradient)*" 풀이 줄 끝과 2절의 "*연쇄 법칙(chain rule)*" 줄 끝에도 같은 링크(각각 21의 5절 · 3절과 6절).
- `cs/data-analysis/22-multiple-and-logistic-regression/2-summary.md` — 4절의 "*경사 하강(gradient descent)*" 줄 끝에: `math/21 5절 — 기울기 벡터의 반대 방향이 가장 빨리 주는 방향인 까닭`. 1절의 "*정규방정식*: 잔차 제곱합의 기울기를 0으로 놓아" 줄에: `math/21 4 · 5절`.
- `cs/data-analysis/13-linear-regression/2-summary.md` — 6절(외삽)의 끝이나 "관련 주제·근거"에: `math/21 2절 — 1차 근사의 오차가 거리의 제곱으로 커지는 까닭`.
- `cs/math/10-queueing-and-littles-law/2-summary.md` — 2절의 `ρ/(1−ρ)` 표 아래나 "관련 주제·근거"에: `21 — 이 곡선의 기울기 1/(1−ρ)²와 1차 근사의 범위`.
- `cs/math/15-numerical-stability/2-summary.md` — 5절(파국적 상쇄)의 끝이나 "관련 주제·근거"에: `21 7절 — 수치 미분의 걸음(절단 오차와 반올림 오차의 맞바꿈)`.
- `cs/math/13-linear-algebra-essentials/2-summary.md` — "관련 주제·근거"의 같은 영역 목록에: `21 — 미분 · 기울기 벡터(내적으로 읽는 방향 미분)`.
- `cs/math/19-matrices-as-transformations/2-summary.md` · `cs/math/20-eigen-and-svd/2-summary.md` — "관련 주제·근거"의 "후속" 자리에: `[21-derivatives-gradients-and-chain-rule](../21-derivatives-gradients-and-chain-rule/2-summary.md) — 야코비 행렬(그 점에서 가장 잘 맞는 선형 변환)`.
- `cs/math/16-math-symptom-index/2-summary.md` — 증상 표에 "수치 기울기가 0 · 기울기 검사의 `Jacobian mismatch` · 한 점의 배율로 한 예측이 크게 틀림" 줄을 넣을 때 21번으로.

### 확인하지 못한 것

- 18.01SC의 강의 노트는 2006년 가을 강의(Jerison)를 정리한 것이다. 강사 이름은 강좌의 첫 쪽에서만 확인했다.
- "1차 근사의 오차는 대략 `(f″/2)·Δx²`" · "전진 차분의 절단 오차는 h에 비례" · "야코비 행렬은 그 점에서 가장 잘 맞는 선형 변환"은 연 출처의 한 문장으로 적혀 있지 않아 2차 근사의 식 · 접평면 근사에서 끌어낸 해석으로 표시했다(앞의 둘은 실험으로 확인).
- 기계 엡실론의 제곱근이 전진 차분에 알맞은 걸음이라는 것은 SciPy의 기본값과 이 실험의 한 함수(`eˣ`, `x = 1`)에서만 보았다. 일반 규칙의 출처(수치해석 교재)는 열지 않아 글에 규칙으로 적지 않았다.
- `10⁻⁵ × max(1, |x|)`라는 중앙 차분의 걸음은 이 실험에서 고른 값이다. 다른 함수에서 가장 좋은 걸음은 다를 수 있다.
- PyTorch 2.16 · SciPy 1.18에서의 실행 결과는 보지 않았다. 문서(2.16 · 1.18.0)와 실험 환경(2.10.0 · 1.17.1)의 판이 다르다. `gradcheck`의 기본값(`eps` · `atol` · `rtol`)은 2.10.0의 실행이 같은 값으로 움직이는지 따로 확인하지 않았다(경고 글과 실패는 문서의 설명과 맞았다).
- `relu` · `abs`의 0에서 자동 미분이 0을 돌려주는 것은 문서의 규칙(볼록하면 길이가 가장 짧은 부분 기울기)과 2.10.0의 실행으로 확인했다. `abs`의 출력은 글에 싣지 않았다.
- 장애 1 ~ 5의 현상은 실제 사례의 출처가 없는 설명용 상황이다(원인과 수치는 실험으로 보였다). 다섯 곳 모두 본문에 "(설명용 상황)"을 적었다.
- 검사기의 경고 하나: 정리 글에 '절대'가 세 번 나온다('절대 걸음' · '절대 변화' · '절대 크기' — 상대의 반대말로 쓴 것이다).
- 읽는 차례("20 뒤 · 14 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 20 뒤, 영역의 끝에 놓인다.

### 출처 대조

정리 글의 목록 줄 120개("관련 주제·근거" 앞까지)와 정답 · 단계 학습을 새로 받은 출처(18.01SC 노트 16편 · 18.02SC 노트 6편 · 『Deep Learning』 4.3 · 6.5.2 · Baydin 외 v4 · SciPy 문서와 1.17.1 · 1.18.1 소스 · PyTorch 2.16 문서 · PyPI의 최신 판), 다시 돌린 실험, 식의 유도로 대조했다(2026-12-23). 글에 실은 실험 출력 78줄은 다시 돌린 출력과 글자까지 같았다. 고친 것은 아홉 가지다. (1) "단위를 c배로 바꾸면 편미분은 1/c배"는 방향이 거꾸로였다 — 입력의 **숫자**가 c배가 될 때 1/c배다(단위를 10분의 1로 하면 6이 0.6이 된다). 실험 7의 "y의 단위를 5배로"도 같은 까닭으로 `y′ = 5y`로 고쳤다. (2) 걸음이 간격(ulp)보다 작으면 더해도 값이 바뀌지 않는다고 한 네 곳(정리 글)과 단계 학습 한 곳 — 절반보다 작을 때다(`1e9 + 0.6·ulp`는 바뀐다). (3) 먼 곳의 오차가 거리의 제곱에 비례한다고 읽히던 장애 4 · 정답 3 · 단계 학습의 요소 — 0.4 떨어진 곳의 오차는 6.4로 제곱 항 1.28의 다섯 배다. (4) 1차 근사의 오차가 제곱에 비례한다는 말에 조건(가까운 거리 · `f″`가 0이 아님)을 달았다 — `x³`의 0이 반례다. (5) 순방향 · 역방향의 비용 "약 n배 · 약 m배" → 논문의 `n·c` · `m·c`배(c < 6, 보통 2 ~ 3). (6) `W`가 10편에서는 평균 체류, 이 글에서는 평균 대기(`Wq`)라는 것과 M/M/1 전제를 밝혔다. (7) `float`에서 가장 정확한 걸음 10⁻²는 중앙 차분의 것이다(전진 차분은 10⁻³). (8) 실험 (10) · (11)의 "몇 줄 가운데 몇 줄"이 제목 줄까지 센 수였다. (9) 1.0729와 1.0487은 '소수' 둘째 자리부터 다르다. 18.02SC "Chain rule" 노트의 68이 잘못이고 116이 맞다는 것은 원문과 직접 계산으로 다시 확인했다. 남은 약한 곳: 연쇄 법칙의 까닭은 강의 노트의 설명을 따른 것으로 가운데의 Δx가 0이 되는 경우를 다루지 않는다. 장애 1 ~ 5의 현상은 실제 사례의 출처가 없는 설명용 상황이고, PyTorch 2.16 · SciPy 1.18에서는 돌리지 않았다.

## 18-proof-techniques — 증명의 기법 (2026-12-24)

### 범위

- 주장의 꼴(전부 · 있다 · 이면 · 없다)마다 참 · 거짓을 확정하는 방법, 직접 증명, 대우, 귀류(가장 작은 반례의 틀 포함), 반례와 경우 나누기(유한한 범위의 전수 확인), 대각선 논법(비트열의 표 · 칸토어의 정리의 `A_g`).
- 적용은 백엔드의 주장에 거는 쪽으로 좁혔다: 주장을 식으로 적고 방법을 고르는 차례 · 조건문에서 쓸 수 있는 방향(대우 · 역 · 이) · 경우 나누기의 "전부 덮는가"를 컴파일러에 맡기기(봉인된 타입과 `switch`).
- 읽는 자리는 01 뒤, 02 앞이다. 폴더 번호는 18이라 커리큘럼의 1.1 소절에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 20 → 21).
- 파일: `1-question.md`(10문항) · `2-summary.md`(388줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 1개) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 귀류 · 대우 · 반례 · 대각선 · 증명을 찾아 걸린 글의 해당 절을 읽었다.
- `cs/math/01`: 대우 · 역 · 이 · 조건문의 부정 · 한정자의 부정을 정의한다. 다시 정의하지 않고 가리켰다(역만 한 줄로 다시 적었다).
- `cs/math/02`: 귀납 · 불변식 · 정렬 원리. 귀납은 쓰지 않았고, "가장 작은 반례"의 귀류가 같은 원리에 기댄다는 한 줄만 두었다.
- `cs/algorithm/41`: 정지 문제의 대각선 표 · 코드 스케치 · 후보 판정기 실험이 이미 있다. 이 주제의 대각선 논법은 비트열의 표와 칸토어의 정리까지만 쓰고, 정지 문제는 "목록의 줄이 프로그램"이라는 대응 한 줄과 링크로 넘겼다. 그 글의 "쓰이는 자료구조·알고리즘"이 "대각선 논법·귀류법(수학 영역)"을 영역 표로만 가리키고 있다.
- `cs/algorithm/40`(환원의 방향) · `cs/algorithm/23`(교환 논증 · 반례 탐색의 한계) · `cs/distributed/25`(두 장군의 "가장 짧은 프로토콜" 증명 · FLP의 조건) · `cs/math/05`(비둘기집) · `cs/testing/14`(반례 축소): 증명 자체는 그 글들에 있어 한 줄씩 가리키기만 했다.
- `cs/math/11`: `Math.abs(MIN_VALUE)`의 실험과 샤드 번호의 대처가 있다. 이 주제는 같은 값을 "표본과 전수의 차이"를 보이는 반례로만 쓰고, 나머지 연산의 규칙과 대처는 그 글로 보냈다.
- `playground/cse/appendix-reasoning-and-proofs`(3절) · `playground/cse/04-discrete-mathematics`(4.3 · 4.4절) · `playground/cse/07-set-theory-category-theory`(대각선 논법): 직접 · 대우 · 귀류 · 반례와 칸토어의 논법을 교과서의 예(`n²`의 짝홀 · √2 · 소수의 무한)로 다룬다. `cs/` 밖의 다른 꼴(실험 없음 · 근거 표기 없음)의 글이고 `cs/`의 학습 경로에는 이 내용이 없어, 주제를 빼지 않고 범위를 좁혔다 — 교과서의 예는 대우 하나와 √2 하나만 짧게 두고, 나머지를 "주장의 꼴에서 방법 고르기 · 표본과 전수 · 조건문의 방향 · 컴파일러의 경우 검사"에 썼다. 어긋나는 서술은 찾지 못했다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- Lehman · Leighton · Meyer, *Mathematics for Computer Science*(2018-06-06 개정판 PDF)를 받아 글자로 바꿔 읽었다 — 1.1(Claim 1.1.3 · 오일러의 추측 · 유한한 표본의 문장), 1.3(증명과 공리의 정의), 1.5 ~ 1.9, 2.1 · 2.2, 3.3.1, 8.1.2 ~ 8.1.4, 8.2. <https://courses.csail.mit.edu/6.042/spring18/mcs.pdf>
- Java SE 21 API `java.lang.Math` — `abs(int)` · `floorMod(int,int)`의 문장. <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Math.html>
- JEP 441 Pattern Matching for switch — "Exhaustiveness of switch expressions and statements" · "Exhaustiveness in practice" · "Exhaustiveness and sealed classes" · "Exhaustiveness and compatibility". <https://openjdk.org/jeps/441>
- JLS SE 21 §14.11.1.1 Exhaustive Switch Blocks. <https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html>

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, OpenJDK 21.0.5 Temurin, 2026-12-24. 외부 라이브러리 없음.

- `ProofLab.java`: `n² + n + 41`의 첫 반례와 n < 1000의 합성수 수 / `Math.abs(x) % 10 >= 0`의 무작위 표본 1,000만 개(`Random(42)`)와 `int` 전수 / `floorMod(x, 10)`의 `int` 전수. 두 번 돌려 출력이 같았다(전수 한 번에 35초쯤).
- `Diagonal.java`: MCS 8.1.4의 표 여섯 줄에서 D · C / 원소 1 ~ 5개인 집합의 함수 g 전부에서 `A_g`가 g의 결과에 없음 / 함수 하나의 `A_g`. 두 번 돌려 출력이 같았다.
- `Pay.java` 세 판: 상태 셋(컴파일 · 실행) / 상태 넷에 `default` 없음(`javac` 오류 문장) / 상태 넷에 `default` 있음(실행 결과).
- `Idx.java`: `shards[Math.abs(Integer.MIN_VALUE) % 10]`의 예외 메시지.
- `En.java`: 열거형 상수 셋 가운데 둘만 적은 예전 꼴의 `switch` 문 — `javac -Xlint:all`이 오류도 경고도 내지 않았고, 빠진 값에서 아무 일도 하지 않았다.
- 글에 실은 출력은 실험의 출력 파일과 줄마다 대조했다.
- 돌리지 않은 것: 오일러의 추측의 반례(수를 글에 옮기지 않았다) · 무한 집합에 대한 주장(논증으로만 적었다) · 새 하위 타입이 다시 컴파일하지 않은 `switch`에 들어갈 때의 `MatchException`(JEP 441에 있으나 글에 쓰지 않았다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/math/01-propositional-logic/2-summary.md` — "관련 주제·근거"의 "후속" 줄 맨 앞에: `[18-proof-techniques](../18-proof-techniques/2-summary.md)(대우 · 역을 증명에 쓰기)`.
- `cs/math/02-induction-and-invariants/2-summary.md` — "관련 주제·근거"의 "선행" 줄에: `[18-proof-techniques](../18-proof-techniques/2-summary.md) — 귀납 밖의 증명 기법(직접 · 대우 · 귀류 · 반례)`.
- `cs/algorithm/41-computability-and-halting/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "대각선 논법·귀류법(수학 영역, math 커리큘럼)" 줄의 링크를 `../../math/18-proof-techniques/2-summary.md`로.
- `cs/algorithm/40-complexity-p-np/2-summary.md` — 3절의 "흔한 오해: 방향" 줄 끝에: `math/18 3절 — 대우와 역`.
- `cs/distributed/25-impossibility-results/2-summary.md` — 1절의 Gray 증명 줄 끝이나 "관련 주제·근거"에: `math/18 4절 — 귀류와 가장 작은 반례`.
- `cs/algorithm/23-greedy/2-summary.md` — "반례 확인은 증명이 아니다" 줄 가까이에: `math/18 5절`.
- `cs/math/11-modular-arithmetic/2-summary.md` — "무작위 테스트는 경계를 거의 못 찾는다" 줄 끝에: `math/18 — 표본 · 반례 · 전수`.
- `cs/math/16-math-symptom-index/2-summary.md` — 증상 표에 "새 상태가 `default`로 들어감"이나 "응답 없음을 죽음으로 판정" 줄을 넣을 때 18번으로.

### 확인하지 못한 것

- 칸토어의 원 논문(1891)은 열지 않았다. 정리와 대각선의 표는 MCS 8.1의 서술로만 적었고 연도는 글에 쓰지 않았다.
- 예전 꼴의 `switch` 문이 전부 덮는지를 검사받지 않는다는 것은 JEP 441의 "all existing switch statements will compile unchanged" 문장으로 적었고, 실험은 열거형을 고르는 `switch` 문 하나(`En.java`)로만 했다.
- 장애 시나리오 넷의 현상(며칠에 한 번의 500 · 두 번 실행된 배치 · 환불 고객의 알림 · 회의의 보류)은 "(예시)"로 적은 지어낸 상황이다. 예외 메시지와 `switch`의 결과만 실험으로 확인했다.
- 2절의 중간값 논증과 3절의 대우 증명은 출처의 글이 아니라 직접 적은 것이다(MCS 문제 1.14 (a)는 물음만 있다).
- 읽는 차례("01 뒤 · 02 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 17 뒤에 놓인다.
- 커리큘럼의 등급 칸은 `권장`으로 두었다(분석의 등급 A와는 다른 칸이다 — 영역 머리말이 "증명보다 불변식·확률·큐잉을 우선"이라고 적는다).

### 출처 대조

정리 글의 목록 줄 90개("관련 주제·근거" 앞까지)와 근거 절 · 정답의 줄 51개 · 단계 학습을 새로 받은 출처(MCS 2018-06-06 PDF의 해당 절 · Java SE 21 `Math` 문서 · JEP 441 · JLS 21 §14.11.1.1), 다시 돌린 실험, 식의 유도로 대조했다(2026-12-24). 실은 `ProofLab` · `Diagonal` 출력은 다시 돌린 출력과 글자까지 같았고, `Pay` · `Idx`의 결과도 같았다. 고친 것은 여덟 가지다. (1) "처리하지 않은 `switch`마다 컴파일이 실패한다"는 열거형을 고르는 예전 꼴의 `switch` 문에서 거짓이다 — 돌려 보니 경고도 없이 컴파일됐다. `switch` 식으로 좁혔다(정리 글 장애 3 · 정답 9). (2) "n² = 2k에서 n을 꺼낼 길이 없다"는 지나친 말이다 — `n = n(n + 1) − n²`으로 직접 증명도 된다(정리 글 3절 · 정답 3 · 단계 학습). (3) 단계 학습 4절의 질문이 "없다"는 주장의 예로 "분수로 적을 수 없는 수가 있다"(있다는 주장)를 들고 있었다. (4) "노드가 죽으면 응답이 없다"는 응답을 보낸 직후에 죽은 노드에서 깨진다 — "죽었다"의 뜻을 적었다(정리 글 적용 2 · 질문 4 · 단계 학습). (5) MCS 1.1의 문장에 원문의 "in general"을 살렸다. (6) "끝나지 않는 프로그램을 전부 찾아 주는 검사기"는 전부 의심하면 되므로, 잘못 잡는 것도 없어야 한다는 조건을 더했다. (7) 근거 없는 "대우의 꼴로 더 자주 쓰인다"를 지웠다. (8) "있다"는 주장을 예 없이 증명하는 길도 있음을 1절에 밝혀 비둘기집 원리의 줄과 맞췄다. 남은 약한 곳: 장애 1 ~ 4의 현상은 실제 사례의 출처가 없는 설명용 상황이다. 직접 · 대우 · 귀류의 교과서 예(`n²`의 짝홀 · √2)는 `playground/cse/appendix-reasoning-and-proofs`와 겹친다.

## 22-markov-chains-and-steady-state — 마르코프 연쇄와 정상 분포 (2026-12-24)

### 범위

- 마르코프 연쇄의 정의(마르코프 성질 · 상태 · 전이 행렬), n걸음 뒤의 분포(`u·Pⁿ` · 줄의 합과 열의 합 두 표기), 정상 분포(`w·P = w` · 푸는 법 · 극한 · 시간의 비율 · 되돌아오는 시간), 수렴의 조건(기약 · 주기 · 정칙 · 총변동 거리 · 둘째 고유값이 정하는 빠르기), 흡수 연쇄(기본 행렬 `N = (I − Q)⁻¹` · 걸음 수의 기댓값 · 끝나는 곳의 확률), 출생·사망 연쇄와 M/M/1의 유도(짧은 구간 δ · 금을 넘는 흐름의 균형 · 상세 균형 · `ρ ≥ 1`이면 정상 분포 없음).
- 읽는 자리는 10 뒤다. 폴더 번호는 22라 커리큘럼의 1.4 소절 10 줄 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 등급 칸은 `심화`로 적었다(분석의 등급 B — 같은 영역의 A 등급 새 주제는 `권장`이다). 영역 README는 생성기로 다시 만들었다(초안 21 → 22).
- 파일: `1-question.md`(10문항) · `2-summary.md`(440줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합, 새 질문 없음) · `metadata.md`.
- 표기: 정상 분포는 Grinstead · Snell을 따라 `w`, 줄의 합이 1인 행렬에 행벡터를 왼쪽에서 곱한다. `cs/math/20`이 인용한 18.06SC는 열의 합이 1인 행렬을 쓴다 — 2절에 두 표기를 나란히 적었다. '연쇄'로 적었고 `cs/math/10`의 '출생·사망 사슬'이 같은 말이라고 6절에 한 번 밝혔다. irreducible은 '기약', regular는 '정칙', transient는 '일시 상태'로 적고 처음 나오는 자리에 원어를 붙였다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`에서 마르코프 연쇄 · 마르코프 체인 · 정상 분포 · 전이 행렬 · PageRank · 균형 방정식 · 출생·사망을 찾았다. 걸린 곳은 넷이다.
- `cs/math/10`: M/M/1의 상태 그림과 "증명 아이디어" 한 줄(n → n+1과 n+1 → n의 흐름이 같다), 결과 표, M/M/c · M/G/1 · 풀 크기. 이 주제는 그 한 줄을 풀어 쓴 쪽(건수가 상태가 되는 까닭 · δ로 나눈 연쇄 · 균형식 · 합의 조건)만 쓰고, 결과 표 · Little 법칙 · Erlang C · 서비스 시간의 분산은 다시 쓰지 않고 그 글로 보냈다.
- `cs/math/20`: 고유값 · 대각화 · 거듭제곱 반복, 그리고 마르코프 행렬을 한 줄로 적고 "22의 몫"이라고 넘긴다. 고유값의 정의와 거듭 곱하기는 다시 쓰지 않고 가리켰다.
- `cs/math/09`: 기하 · 지수 분포의 무기억성과 재시도의 독립 가정. `cs/math/07`: 조건부 확률 · 전확률 법칙. `cs/math/08`: 기댓값의 선형성. `cs/math/13`: 행렬곱. `cs/math/04`: 강연결. 모두 다시 정의하지 않고 가리켰다.
- `playground/cse/02-linear-algebra`: "마르코프 체인: 전이 행렬의 거듭제곱 → 정상 분포 = 고유값 1의 고유벡터" 한 줄뿐이다. `playground/cse/03-probability-statistics`에 걸린 '정상 분포'는 이상 탐지의 "정상인 분포"라는 다른 뜻이다. 겹치지 않는다.
- `cs/reliability/06`(재시도 정책) · `cs/reliability/12`(큐의 상한): 정책은 그 글의 몫이라 가리키기만 하고, 이 주제는 횟수의 기댓값과 꽉 찬 시간의 비율을 계산하는 법만 썼다.
- 그 밖에 뺀 것: 연속 시간 마르코프 연쇄의 생성 행렬과 콜모고로프 방정식, 평균 첫 통과 시간의 행렬(정리 11.16), 섞임 시간의 상한과 결합(coupling) 증명, 은닉 마르코프 모형, MCMC, 마르코프 결정 과정, PageRank의 구현(희소 행렬 · 수렴 판정).

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- Grinstead · Snell, 『Introduction to Probability』 11장(공개판 2006-07-04 — AMS 2판을 옮긴 것이라고 책 머리에 적혀 있다). 11.1 · 11.2 · 11.3 · 11.5절의 정의 11.1 ~ 11.8과 정리 11.1 ~ 11.12 · 11.15, 예 11.1 ~ 11.3 · 11.13 · 11.14 · 11.16 · 11.17, 표 11.1. <https://chance.dartmouth.edu/teaching_aids/books_articles/probability_book/Chapter11.pdf>
  - 예 11.3은 `(1/3, 1/3, 1/3)·P³`을 `(.401, .188, .401)`로 적는다. 책의 표 11.1의 `P³`에서 맑음 열은 `(.203, .188, .203)`이라 평균은 .198이다. 실험에서도 0.198이 나왔다. 글에는 0.198을 쓰고 2절 실험 아래와 "근거"에 책의 값이 다르다고 적었다.
- Lehman · Leighton · Meyer, 『Mathematics for Computer Science』(2018-06-06 개정판) 21.2절 — 그래프 위의 랜덤 워크, 정상 분포의 정의 21.2.1, 식 (21.13) ~ (21.16), 슈퍼 정점과 0.15, 강연결 그래프의 유일성. <https://courses.csail.mit.edu/6.042/spring18/mcs.pdf>
- Levin · Peres · Wilmer, 『Markov Chains and Mixing Times』 2판(저자가 올린 PDF) — 1.3절(기약 · 주기 · 보조정리 1.6 · 명제 1.7), 1.5절(명제 1.19), 1.6절(식 (1.29) · 명제 1.20), 2.5절(명제 2.8), 4.1절(식 (4.1) · 명제 4.2), 4.3절(정리 4.9), 12.2절(식 (12.6) · 완화 시간). <https://pages.uoregon.edu/dlevin/MARKOV/markovmixing.pdf>
- Bertsekas · Gallager, 『Data Networks』 2판(Prentice Hall 1992 — 저자의 쪽에 올려진 3장) 3.3절의 "Markov chain formulation" · "Derivation of the stationary distribution"(식 (3.15) ~ (3.24)), 3.4.1절의 머리, 부록 A의 정리. <https://web.mit.edu/dimitrib/www/Queueing_Data_Nets.pdf>
  - 받은 파일은 스캔본이고 글자 층의 인식이 곳곳에서 깨져 있다(δ가 `b`나 `15`로, μ가 `f.1`로 읽힌다). 식 (3.21) ~ (3.23)은 글자가 빠져 있어 앞뒤 문장과 (3.20) · (3.24)로 읽었다.
- MIT OCW 18.06SC 강의 요약 "Markov matrices; Fourier series" — 열의 합이 1인 정의, `A − I`가 특이 행렬인 까닭, 전치의 고유값, 줄의 합으로 정의하면 전치가 된다는 문장. <https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/>
- Brin · Page, "The Anatomy of a Large-Scale Hypertextual Web Search Engine"(1998) 2.1.1절 — 감쇠 인자를 보통 0.85로 둔다는 문장. 스탠퍼드 infolab의 원문 주소는 응답하지 않아, 강의 읽기 자료로 올려진 스캔본에서 확인했다. <https://snap.stanford.edu/class/cs224w-readings/Brin98Anatomy.pdf>
- 받아 두었으나 글에 쓰지 않은 것: MIT 6.263 강의 5 · 6의 슬라이드, Grinstead · Snell 11.4절(기본 극한 정리의 증명) · 11.5절의 평균 첫 통과 행렬.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 x86-64, 2026-12-24. 두 번 돌려 출력이 같음을 확인했다. 글에 실은 출력 줄은 실행 출력에서 줄 번호로 뽑아 넣었다(손으로 옮기지 않았다).

- `Markov.java`(OpenJDK 21.0.5 temurin, 외부 라이브러리 없음, 한 번 도는 데 약 40초): (1) 오즈의 전이 행렬의 거듭제곱 / (2) 정상 분포를 연립방정식 · 거듭 곱하기 · 100만 걸음 시뮬레이션(시드 1 ~ 3)으로, 되돌아오는 시간 / (3) 열벡터에 곱하기 / (4) 주기 2인 두 연쇄 / (5) 기약이 아닌 연쇄 / (6) 두 상태 연쇄의 빠르기 / (7) 다섯 칸 걷기의 기본 행렬 / (8) 단계가 이어진 작업의 두 재실행 방식(기본 행렬과 20만 번 시뮬레이션) / (9) 횟수 제한이 있는 재시도의 두 모형과 시뮬레이션 / (10) δ로 나눈 M/M/1(상태 0 ~ 200) / (11) 자리가 K개인 큐 / (12) ρ = 1.25를 자른 연쇄 / (13) 막다른 쪽이 있는 링크 그래프의 세 처리 / (14) 적용 2절의 함수.
- 줄 수 때문에 일부 줄만 실었고 실험 표시에 몇 줄 가운데 몇 줄인지 적었다. 싣지 않은 것: (4)의 "절반은 제자리" 한 줄, (7)의 N의 1 · 3번 줄과 시작 3의 줄.
- 적용 2절의 코드는 `Markov.java`의 `stationaryByIteration`을 옮긴 것이고, `step` 줄 끝의 주석 하나만 글에서 더했다.
- 돌리지 않은 것: 연속 시간 연쇄의 직접 시뮬레이션(M/M/1의 사건 시뮬레이션은 `cs/math/10`에 있다), 상태가 수만 개 이상인 연쇄, 실제 웹 그래프의 PageRank, NumPy 같은 라이브러리의 고유벡터 함수(이 PC의 기본 `python3`에 NumPy가 없다 — 장애 1의 "고유벡터 함수에 P를 그대로 넣는 경우"는 3절 정리와 Java 실험 (3)에 기대어 적었다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/math/10-queueing-and-littles-law/2-summary.md` — 2절의 "증명 아이디어: 정상 상태에서는 n → n+1로 가는 흐름…" 줄 끝과 "관련 주제·근거"의 "원고·선행" 목록에: `[22-markov-chains-and-steady-state](../22-markov-chains-and-steady-state/2-summary.md) — P(n) = (1−ρ)ρⁿ이 연쇄에서 나오는 길(6절)`.
- `cs/math/20-eigen-and-svd/2-summary.md` — 2절의 "자세한 것은 이 영역의 뒤 주제(22 — 마르코프 연쇄)의 몫이다"와 "관련 주제·근거"의 "후속: 22 — 마르코프 연쇄와 정상 분포" 두 곳은 지금 링크 없이 글자로만 적혀 있다. 같은 링크를 넣는다.
- `cs/math/09-common-distributions/2-summary.md` — 3절(기하분포 — 재시도와 무기억성)의 끝이나 장애 5에: `22 5절 · 장애 5 — 횟수 제한이 있는 재시도를 흡수 연쇄로 계산`.
- `cs/math/07-probability-and-bayes/2-summary.md` — "관련 주제·근거"의 같은 영역 목록에: `22 — 조건부 확률을 걸음마다 이어 붙인 과정(마르코프 연쇄)`.
- `cs/math/04-graph-theory-basics/2-summary.md` — 3절(강연결)의 끝이나 "관련 주제·근거"에: `22 4절 — 강연결이 정상 분포가 하나일 조건`.
- `cs/reliability/06-retry-backoff-jitter/2-summary.md` — "관련 주제·근거"에: `math/22 — 재시도 횟수의 기댓값과 끝내 실패할 확률의 계산`.
- `cs/reliability/12-backpressure-and-load-shedding/2-summary.md` — 큐 한도를 다루는 절이나 "관련 주제·근거"에: `math/22 적용 3절 — 자리가 K개인 큐가 꽉 차 있는 시간의 비율`.
- `cs/math/16-math-symptom-index/2-summary.md` — 증상 표에 "정상 분포가 균등하게 나옴 · 반복이 멈추지 않음 · 순위의 합이 줄어듦" 줄을 넣을 때 22번으로.

### 확인하지 못한 것

- "1이 아닌 고유값 가운데 절댓값이 가장 큰 것이 빠르기를 정한다"는 18.06SC의 고유벡터 전개(대각화할 수 있을 때)에서 끌어낸 해석으로 표시했다. Levin 외 12.2절은 가역 연쇄에 대해 완화 시간을 정의하고 부등식을 준다 — 가역이 아닌 연쇄의 일반 정리는 열지 않았다. 실험은 두 상태 연쇄 둘뿐이다.
- "기약 + 비주기 = 정칙(상태가 유한할 때)"의 한쪽(정칙이면 비주기)은 연 출처에 한 문장으로 적혀 있지 않다. 정칙이면 기약(Grinstead · Snell)과 기약 · 비주기이면 거듭제곱의 칸이 모두 양수(Levin 외 명제 1.7)만 출처의 문장이다. 정칙이면 비주기라는 쪽은 본문에 "직접 계산"으로 표시해 적었다(`Pⁿ`과 `Pⁿ⁺¹`의 칸이 모두 양수).
- 자리가 K개인 큐의 식 `(1 − ρ)ρⁿ / (1 − ρ^{K+1})`과 "처음부터 다시"의 식 `p⁻¹ + … + p⁻ⁿ`은 출처에서 가져오지 않고 직접 계산해 실험 값과 맞춰 보았다(본문에 "직접 계산"으로 표시).
- "꽉 차 있는 시간의 비율"이 곧 "버려지는 도착의 비율"이라는 것(포아송 도착일 때)은 출처를 열지 않아 글에 적지 않았다. 글은 "도착이 버려지는 것은 이때다"까지만 적는다.
- Brin · Page의 원문 주소는 열지 못했다(응답 없음). 0.85는 스캔본의 글자 층에서 읽었고, 0.15는 MCS의 문장이다.
- Grinstead · Snell 공개판의 판(AMS 2판)과 Levin 외의 "2판"은 받은 파일의 머리에서만 확인했다. 출판 연도는 글에 적지 않았다.
- 장애 1 ~ 5의 현상은 실제 사례의 출처가 없는 설명용 상황이다(원인과 수치는 실험으로 보였다). 다섯 곳 모두 본문에 "(설명용 상황)"을 적었다.
- 검사기의 경고 하나: 정리 글에 '절대'가 한 번 나온다('절대 스펙트럼 간격' — 용어다).
- 읽는 차례("10 뒤")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 영역의 끝에 놓인다.

### 출처 대조

정리 글의 사실 문장(목록 줄 121개 — "관련 주제·근거" 앞까지)과 근거 절 · 정답 10개 · 단계 학습을 새로 받은 출처(Grinstead · Snell 11장, MCS 21.2절, Levin 외의 해당 절, Bertsekas · Gallager 3.3 · 3.4.1절과 부록 A, 18.06SC 강의 요약, Brin · Page 2.1.1절), 다시 돌린 실험, 식의 유도로 대조했다(2026-12-24). 인용한 정의 · 정리 · 식의 번호와 뜻은 출처와 맞았고, `Markov.java`를 다시 돌린 출력은 앞의 출력과 글자까지 같았으며 글에 실은 줄이 모두 그 안에 있었다. 고친 것은 열한 가지다. (1) 적용 3절의 "답이 자른 자리에 달려 있으면 정상 분포가 없는 것"은 거짓이다 — 바로 위 실험의 ρ = 0.8에서도 평균이 K에 따라 다르다. K를 늘려도 한 값에 가까워지지 않는 경우로 고쳤다. (2) 적용 2절의 함수가 덜 섞인 값을 내보내지 않는다는 설명에 빠진 경우가 있었다 — 멈추는 기준이 한 걸음의 변화라서 느린 연쇄에 허용 오차 10⁻³을 주면 `(0.50025, 0.49975)`을 돌려준다(돌려 확인). (3) 장애 2의 "두 묶음을 오가면 주기가 2"는 한 방향으로 도는 네 칸 고리(주기 4)에서 깨진다 — 2의 배수로 고쳤다. (4) "기약이면 정상 분포가 하나"에 상태가 유한하다는 조건을 밝혔다(4절 · 핵심 문장 · 정답 4 · 단계 학습 — 6절의 `ρ ≥ 1`과 어긋났다). (5) 정답 8의 "건수가 끝없이 는다"를 `λ > μ`로 좁히고 `λ = μ`를 따로 적었다. (6) 정답 9의 "무엇을 넣든"을 확률 벡터로 좁혔다. (7) 근거 없는 "상태가 수백 개까지는"을 지우고 실험의 크기(201개)로 바꿨다. (8) `P⁶`의 세 줄은 소수 셋째 자리까지만 같다 — 관찰과 단계 학습의 말을 맞췄다. (9) "흡수 연쇄는 기약이 아니다"에 일시 상태가 있을 때라는 조건을 붙였다. (10) 장애 5가 무기억성의 근거로 10편 3절을 가리켰으나 그 말은 09편 3절에 있다. (11) 질문 4의 첫 힌트가 답인 두 성질을 그대로 말하고 있어 방향만 남겼다. 남은 약한 곳: 둘째 고유값이 빠르기를 정한다는 말은 대각화할 수 있을 때의 해석이고, Bertsekas · Gallager의 식 (3.21) ~ (3.23)은 스캔본의 글자가 빠져 앞뒤로 읽었으며, 장애 1 ~ 5의 현상은 출처가 없는 설명용 상황이다.
