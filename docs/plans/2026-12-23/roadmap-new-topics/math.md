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
- 파일: `1-question.md`(10문항) · `2-summary.md`(452줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 1개) · `metadata.md`.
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
