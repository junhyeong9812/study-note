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
