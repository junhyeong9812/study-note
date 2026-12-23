# algorithm/31-edit-distance-lcs-and-diff — 편집 거리 · LCS · diff — 정리 (힌트)

## 해결하는 문제

"이 두 문자열은 얼마나 다른가", "두 파일에서 무엇이 그대로이고 무엇이 바뀌었는가"에 수 하나와 편집 목록 하나로 답하는 것이 이 주제다.

이 글이 메우는 자리부터 적는다.
[21-dp-basics](../21-dp-basics/2-summary.md)는 표에 답을 적어 두는 법을 피보나치 · 배낭 · LIS로 익혔고, diff와 편집 거리는 쓰이는 곳으로 한 줄씩만 적었다.
이 글은 그 표를 실제로 채우고, 표를 다 채우지 않는 `git diff`의 탐색까지 간다.
읽는 자리는 21 뒤, 22 앞이다. 여기서 쓰는 "두 열의 위치 쌍이 상태"라는 2차원 표가 [22-dp-advanced](../22-dp-advanced/2-summary.md)의 더 큰 상태로 넘어간다.
코드 리뷰 화면이 보여 주는 diff가 어디서 나오는지는 [engineering-practice/03](../../engineering-practice/03-version-control-and-git-internals/2-summary.md)과 이어진다.

```text
  묻는 것                         답의 꼴              이 글의 이름
  ───────────────────────────────────────────────────────────────────────
  둘에 차례대로 함께 든 것은?     가장 긴 공통 부분수열  LCS
  한쪽을 다른 쪽으로 바꾸려면?    가장 짧은 편집 목록    최단 편집 스크립트(diff)
  몇 번 고치면 같아지나?          수 하나               편집 거리
  ───────────────────────────────────────────────────────────────────────
  셋은 같은 격자에서 길 하나를 찾는 일이다 (동작·원리 1)
```

쉬운 예: 받아쓰기 채점.
- 선생님은 정답 문장과 학생의 문장을 나란히 놓고 "같은 글자끼리" 줄을 긋는다. 줄은 서로 엇갈리면 안 된다.
- 줄을 가장 많이 그은 것이 LCS다. 줄이 안 그어진 정답 글자는 "빠뜨림", 학생 글자는 "덧붙임"이다.
- 빠뜨림과 덧붙임을 세면 거리가 된다.

똑같은 구조다. `git diff`는 글자 대신 줄을 놓고 같은 일을 한다. `-` 줄이 빠뜨림, `+` 줄이 덧붙임, 표시 없는 줄이 그어진 줄이다.

실무 예:
- 줄이 수만 개인 두 파일을 교과서 표로 견주다 `OutOfMemoryError`가 난다(장애 1).
- 생성된 파일의 diff가 필요 이상으로 길게 나온다. 기본 diff는 가장 짧은 것을 약속하지 않는다(장애 2).
- 문서 유사도 점수가 문서가 200줄에 이르는 순간 뚝 떨어진다(장애 3).

## 동작·원리

### 1. 세 문제는 한 격자 위의 길 찾기다

- *부분수열(subsequence)*: 열에서 원소를 0개 이상 지우고 남은 것. 남은 것의 차례는 그대로다. 이어져 있지 않아도 된다(이어진 것만 뜻하는 부분 문자열과 다르다).
- *최장 공통 부분수열(LCS, longest common subsequence)*: 두 열 모두의 부분수열인 것 가운데 가장 긴 것.
- *편집 스크립트(edit script)*: A를 B로 바꾸는 삭제 · 삽입 명령의 모음. 길이는 지우고 끼운 원소의 수다(Myers 1986, 2절).
- *편집 그래프(edit graph)*: 가로에 A, 세로에 B를 놓은 격자. 점 `(x, y)`는 "A의 앞 x개와 B의 앞 y개를 처리했다"는 상태다.

```text
  (x−1,y−1) ──→ (x,y−1)       →  가로 한 칸: A의 x번째를 지운다              비용 1
      │  ╲                     ↓  세로 한 칸: B의 y번째를 끼운다              비용 1
      ↓    ↘                   ↘  대각선: A의 x번째 = B의 y번째일 때만 있다   비용 0
  (x−1,y) ──→ (x,y)

  (0,0)에서 (N,M)까지 가는 길 하나 = 편집 스크립트 하나 = 공통 부분수열 하나
```

- Myers(1986)는 공통 부분수열 · 편집 스크립트 · 격자의 길이 같은 것의 다른 표현이라고 적는다. 대각선의 수가 공통 부분수열의 길이 L이고, 가로 · 세로의 수가 스크립트의 길이 D다.
- A의 길이를 N, B의 길이를 M이라 하면 길 하나에서 `D + 2L = N + M`이다(같은 논문 2절). 가로와 대각선을 합치면 N칸, 세로와 대각선을 합치면 M칸을 가야 하기 때문이다.
- 그래서 **대각선이 가장 많은 길(LCS) = 가로 · 세로가 가장 적은 길(최단 편집 스크립트)** 이다. 한쪽을 풀면 다른 쪽이 나온다.
- 비용 0과 1을 붙이면 "가장 싼 길 찾기"다. 논문은 이것을 단일 출발점 최단 경로 문제의 특수한 꼴이라고 부른다.
- 편집 거리는 여기에 "교체"라는 대각선을 하나 더 넣은 것이다(3절).

### 2. LCS — 표를 채우고 되짚는다

상태는 "A의 앞 i개와 B의 앞 j개"이고, 적어 둘 답은 그 둘의 LCS 길이 `L[i][j]`다. 21에서 본 조건(여기까지 어떻게 왔는지가 앞으로의 답에 영향을 주지 않는다)이 그대로 성립한다.

```text
  L[i][0] = L[0][j] = 0
  A의 i번째 = B의 j번째  →  L[i][j] = L[i−1][j−1] + 1          대각선으로 온다
  다르면                →  L[i][j] = max(L[i−1][j], L[i][j−1])  위나 왼쪽에서 온다
```

- 칸 하나를 채우는 데 이웃 세 칸만 본다. 시간과 공간이 둘 다 `N × M`에 비례한다. Hirschberg(1975)는 이 표를 "Algorithm A"로 적고 `O(mn)` 시간 · 공간이라고 쓴다.
- 길이만이 아니라 **무엇이 공통인지**를 알려면 표의 오른쪽 아래에서 거꾸로 되짚는다. 글자가 같으면 대각선으로, 아니면 값이 큰 쪽(위나 왼쪽)으로 간다.

### 실험: LCS 표와 되짚기

Myers 논문의 그림 1에 나오는 두 열이다. 이 글의 코드는 A를 행에, B를 열에 놓았다.

(실험, OpenJDK 21.0.5 Temurin, 2026-12-24 — `EditLab.java`)

```text
[1] LCS 표  A=ABCABBA  B=CBABAC
          C  B  A  B  A  C
       0  0  0  0  0  0  0
    A  0  0  0  1  1  1  1
    B  0  0  1  1  2  2  2
    C  0  1  1  1  2  2  3
    A  0  1  1  2  2  3  3
    B  0  1  2  2  3  3  3
    B  0  1  2  2  3  3  3
    A  0  1  2  3  3  4  4
    LCS 길이=4  되짚은 LCS=CBBA  편집 스크립트 길이=5  N+M-2L=5
    스크립트: -A -B C -A B +A B A +C
    Myers 탐욕 D=5
```

- 오른쪽 아래 칸이 LCS의 길이 4다. 스크립트의 길이는 `7 + 6 − 2×4 = 5`이고 되짚은 스크립트도 `-` 3개와 `+` 2개다.
- 논문의 그림 1은 같은 두 열의 공통 부분수열로 `CABA`를 든다. 이 실험이 되짚은 것은 `CBBA`다. 길이 4인 것을 전부 찾으면 `BABA` · `CABA` · `CBBA` 셋이다(Python 3.12.3으로 전수 확인).
- 답의 **길이**는 하나지만 **길**은 여럿이다. 되짚을 때 값이 같은 두 이웃 가운데 어느 쪽으로 가느냐가 길을 정한다. 6절이 이 이야기다.

### 3. 편집 거리 — 교체를 한 번으로 세면

- *편집 거리(minimum edit distance)*: 한 문자열을 다른 문자열로 바꾸는 데 드는 편집 연산(삽입 · 삭제 · 교체)의 최소 수(Jurafsky · Martin, 2.9절).
- *레벤슈타인 거리(Levenshtein distance)*: 세 연산의 비용을 모두 1로 둔 편집 거리(같은 절). 같은 글자끼리의 교체는 0이다.

```text
  D[i][0] = i,  D[0][j] = j
  D[i][j] = min( D[i−1][j]   + 1,                     삭제
                 D[i][j−1]   + 1,                     삽입
                 D[i−1][j−1] + (같으면 0, 다르면 교체 비용) )
```

- 식은 Jurafsky · Martin의 식 2.19와 같은 꼴이다. LCS 표와 견주면 대각선으로 오는 길이 "같을 때만"에서 "늘 있되 다르면 값을 낸다"로 바뀌었다.
- 교체 비용을 2로 두면 교체는 삭제 하나와 삽입 하나보다 싸지 않다. 그러면 답은 삽입 · 삭제만 쓴 최단 편집 스크립트의 길이, 곧 `N + M − 2L`과 같아진다. 같은 책은 이것을 레벤슈타인이 함께 내놓은 다른 판이라고 적는다.
- 이 알고리즘에 이름을 붙인 것은 Wagner와 Fischer(1974)이고 여러 사람이 따로 찾아냈다고 같은 절이 적는다. Myers의 논문도 Wagner · Fischer의 알고리즘이 `O(N²)` 시간과 공간이라고 쓴다.
- 최악의 경우까지 따지면 표를 채우는 것보다 뚜렷하게 빠른 방법은 알려져 있지 않다. Backurs · Indyk(arXiv 2014)는 어떤 상수 δ > 0에 대해 `O(n^(2−δ))`에 편집 거리를 구할 수 있다면 강한 지수 시간 가설(SETH)이 깨진다는 것을 보였다. 증명된 하한이 아니라 가설에 기댄 근거다.

### 실험: 편집 거리 표와 세 가지 거리의 관계

Jurafsky · Martin이 예로 드는 `intention`과 `execution`이다. 책은 레벤슈타인 거리를 5, 교체를 2로 센 판을 8이라고 적는다.

(실험, OpenJDK 21.0.5 Temurin, 2026-12-24 — `EditLab.java`)

```text
[2] 편집 거리 표(교체 1)  intention → execution
          e  x  e  c  u  t  i  o  n
       0  1  2  3  4  5  6  7  8  9
    i  1  1  2  3  4  5  6  6  7  8
    n  2  2  2  3  4  5  6  7  7  7
    t  3  3  3  3  4  5  5  6  7  8
    e  4  3  4  3  4  5  6  6  7  8
    n  5  4  4  4  4  5  6  7  7  7
    t  6  5  5  5  5  5  5  6  7  8
    i  7  6  6  6  6  6  6  5  6  7
    o  8  7  7  7  7  7  7  6  5  6
    n  9  8  8  8  8  8  8  7  6  5
    교체 비용 1: 5   교체 비용 2: 8   LCS=5   N+M-2L=8
[3] 무작위 쌍 200000개(글자 3종, 길이 0~12)
    N+M-2·LCS = Myers D = 교체 비용 2의 편집 거리: 200000개
    레벤슈타인 ≤ 삽입·삭제만의 거리 ≤ 2×레벤슈타인: 200000개
    띠 폭 3으로 자른 표가 전체 표와 같은 답(3 초과는 '넘음'): 200000개
```

- 책의 두 값 5와 8이 그대로 나왔다. 8은 `9 + 9 − 2×5`이기도 하다.
- 무작위 쌍 20만 개에서 세 가지 계산(LCS 표 · 4절의 탐색 · 교체 비용 2의 표)이 같은 수를 냈다.
- 레벤슈타인 거리는 삽입 · 삭제만의 거리보다 크지 않고 그 절반보다 작지 않다. 교체 하나를 삭제와 삽입으로 풀면 2가 되기 때문이다. 두 거리는 같은 것을 재지만 눈금이 다르다. 임계값을 정할 때 어느 쪽인지 적어 둔다(적용 2).

### 4. 표를 다 채우지 않는다 — 차이의 수만큼만 넓히는 탐색

표는 두 열이 거의 같아도 `N × M` 칸을 다 채운다. 줄 2만 개짜리 파일에서 한 줄만 바뀌어도 4억 칸이다.
Myers(1986)의 생각은 묻는 차례를 뒤집는 것이다. "칸마다 답이 얼마인가"가 아니라 **"가로 · 세로를 D번 써서 어디까지 갈 수 있는가"** 를 D = 0, 1, 2, … 차례로 묻는다.

- *대각선 k*: `x − y = k`인 점들. 가로 한 칸은 k를 1 올리고 세로 한 칸은 1 내린다. 대각선으로 가는 걸음은 k를 바꾸지 않는다.
- *스네이크(snake)*: 가로나 세로 한 칸 뒤에 이어지는 대각선 걸음들. 값이 0이라 갈 수 있는 데까지 간다.
- *가장 멀리 간 D-길*: 가로 · 세로를 정확히 D번 쓴 길 가운데 대각선 k에서 가장 멀리 닿은 것. 대각선마다 그 끝점의 x 하나만 적어 둔다(y는 `x − k`다).

```text
  D번으로 닿는 대각선은 −D, −D+2, …, D−2, D 뿐이다              (논문의 보조정리 1)
  대각선 k에서 가장 멀리 간 D-길 =
      대각선 k−1에서 가장 멀리 간 (D−1)-길 + 가로 한 칸 + 스네이크
      대각선 k+1에서 가장 멀리 간 (D−1)-길 + 세로 한 칸 + 스네이크   둘 가운데 더 멀리 간 것  (보조정리 2)
```

```java
for (int differences = 0; differences <= maximum; differences++) {
    for (int diagonal = -differences; diagonal <= differences; diagonal += 2) {
        int x;
        if (diagonal == -differences
                || (diagonal != differences && furthest[offset + diagonal - 1] < furthest[offset + diagonal + 1])) {
            x = furthest[offset + diagonal + 1];
        } else {
            x = furthest[offset + diagonal - 1] + 1;
        }
        int y = x - diagonal;
        while (x < firstLength && y < secondLength && first[x] == second[y]) {
            x++;
            y++;
            snakeSteps++;
        }
        furthest[offset + diagonal] = x;
        diagonalsVisited++;
        if (x >= firstLength && y >= secondLength) {
            return differences;
        }
    }
}
```

- 논문의 그림 2를 옮긴 것이다. 처음으로 `(N, M)`에 닿은 D가 최단 편집 스크립트의 길이다. D를 작은 것부터 늘렸으니 더 짧은 것은 없다.
- "가장 멀리 간 것만 남긴다"가 탐욕이다. 같은 D로 같은 대각선에서 덜 간 길은 더 간 길보다 나을 수 없다. 덜 간 길이 다음에 탈 스네이크에는 더 간 길의 끝에서도 같은 한 칸으로 올라탈 수 있기 때문이다(보조정리 2의 증명).
- 시간은 `O((N+M)D)`다. 논문은 무작위 모형에서의 기대 시간을 `O(N + M + D²)`로 보인다. 차이가 작으면 입력 길이에 거의 비례한다.

같은 두 열(`ABCABBA` · `CBABAC`)에서 D마다 대각선별로 가장 멀리 간 점이다.

(실험, Python 3.12.3, 2026-12-24 — `myers_trace.py`)

```text
D=0  k=+0:(0,0)
D=1  k=-1:(0,1)  k=+1:(1,0)
D=2  k=-2:(2,4)  k=+0:(2,2)  k=+2:(3,1)
D=3  k=-3:(3,6)  k=-1:(4,5)  k=+1:(5,4)  k=+3:(5,2)
D=4  k=-4:(3,7)  k=-2:(4,6)  k=+0:(5,5)  k=+2:(7,5)  k=+4:(7,3)
D=5  k=-5:(3,8)  k=-3:(4,7)  k=-1:(5,6)  k=+1:(7,6)
```

- D=5에서 대각선 `k = N − M = +1`의 끝점이 `(7, 6)`에 닿아 멈춘다. 표가 낸 5와 같다.
- 본 점은 19개다. 표는 `8 × 7 = 56`칸이었다. `(3,7)` · `(3,8)`처럼 격자 밖(y > 6)으로 나간 점도 있다. 논문은 격자 밖에는 대각선이 없다고 보면 된다고 적는다.

### 실험: 차이가 작을 때와 클 때의 일의 양

줄 20,000개(정수 하나가 한 줄)짜리 열에서 몇 줄을 다른 값으로 바꾼 뒤, 4절의 탐색과 두 줄만 쓰는 표로 같은 답을 구했다. 줄 하나를 바꾸면 삭제 1과 삽입 1이라 D는 2다.

(실험, OpenJDK 21.0.5 Temurin, Linux 7.0 x86-64, 2026-12-24 — 네 번 돌려 수는 같고 시간만 달랐다. 아래는 그 가운데 한 번)

```text
[4] 줄 20,000개짜리 두 열 — 표의 칸 수와 Myers 탐욕이 한 일
    바꾼 줄      0  D=     0 (표의 답      0)  Myers: 대각선             1 + 스네이크 걸음     20,000,     0 ms   표: 400,000,000 칸, 3,727 ms
    바꾼 줄     10  D=    20 (표의 답     20)  Myers: 대각선           221 + 스네이크 걸음     19,990,     0 ms   표: 400,000,000 칸, 3,714 ms
    바꾼 줄    100  D=   200 (표의 답    200)  Myers: 대각선        20,201 + 스네이크 걸음     19,900,     0 ms   표: 400,000,000 칸, 3,746 ms
    바꾼 줄  1,000  D= 2,000 (표의 답  2,000)  Myers: 대각선     2,002,001 + 스네이크 걸음     19,000,    26 ms   표: 400,000,000 칸, 3,757 ms
    바꾼 줄 10,000  D=20,000 (표의 답 20,000)  Myers: 대각선   200,020,001 + 스네이크 걸음     10,047, 4,472 ms   표: 400,000,000 칸, 3,744 ms
    바꾼 줄 20,000  D=40,000 (표의 답 40,000)  Myers: 대각선   800,040,001 + 스네이크 걸음          0, 9,008 ms   표: 400,000,000 칸, 3,838 ms
    띠 폭 2로 자른 표: 답 1, 채운 칸 99,994
```

- 표는 차이가 몇 개든 4억 칸을 채우고 3.7 ~ 4.2초가 걸렸다(네 번의 범위).
- 탐색이 본 대각선의 수는 약 `D²/2`다. 10줄을 바꾸면 221번, 1,000줄이면 200만 번이다. 스네이크 걸음은 같은 줄의 수라 2만을 넘지 않는다.
- 차이가 커지면 뒤집힌다. 절반을 바꾸면 표와 비슷하고(4.4 ~ 4.6초), 전부 다르면 대각선을 8억 번 봐서 표보다 두 배 넘게 느리다(9.0 ~ 11.9초). 논문도 두 파일이 전혀 다를 때처럼 D가 크면 다른 알고리즘이 나은 경우가 있다고 적는다.
- 맨 아래 줄은 적용 3의 "띠"다. 거리가 2 이하인지만 물으면 약 10만 칸으로 끝난다.

### 5. 길까지 내놓을 때의 공간 — 두 줄과 가운데 나누기

- 표의 한 행은 바로 윗행만 본다. 길이만 필요하면 행 두 개로 충분하다. 공간이 `N × M`에서 `2 × (M+1)`로 준다.
- 두 줄로는 되짚지 못한다. 지나온 행을 버렸기 때문이다. **길이는 싸고 길은 비싸다.**
- Hirschberg(1975)는 길까지를 2차 시간 · 선형 공간에 구했다. A를 가운데서 둘로 자르고, 앞 절반은 앞에서부터, 뒤 절반은 뒤에서부터 두 줄 표로 채운 뒤 두 값의 합이 전체 LCS 길이와 같아지는 B의 위치를 찾는다. 길은 그 점을 지난다. 양쪽을 재귀로 푼다. [24-divide-conquer](../24-divide-conquer/2-summary.md)의 꼴이다.
- Myers의 탐색도 길을 내놓으려면 D마다의 끝점을 모두 남겨야 해서 `O(D²)` 공간이 든다. 논문 4b절은 같은 분할을 쓴다. 앞에서 뒤로 가는 탐색과 뒤에서 앞으로 오는 탐색을 함께 돌려 둘이 겹치는 "가운데 스네이크"를 찾고 그 양쪽을 재귀로 푼다. 공간은 `O(N+M)`이고 시간은 기본 알고리즘의 두 배쯤이라고 적는다.
- git의 `xdiff/xdiffi.c`가 이 꼴이다. 주석이 Myers의 논문을 들고, 상자를 앞뒤 두 방향으로 훑어 나눈 뒤 재귀로 내려간다고 적는다.

### 6. 가장 짧은 길은 하나가 아니다 — diff의 품질

2절의 실험에서 길이 4인 공통 부분수열이 셋이었다. diff 도구는 그 가운데 하나를 골라야 하고, 사람이 읽기 좋은 것과 가장 짧은 것은 다를 수 있다.
git 문서(`--diff-algorithm`, master, 2026-12-24에 받음)가 적는 네 가지다.

| 이름 | 문서의 설명 | 하는 일 |
|---|---|---|
| `myers` | "The basic greedy diff algorithm. Currently, this is the default." | 4 · 5절의 탐색에 시간 한도를 둔 것 |
| `minimal` | "Spend extra time to make sure the smallest possible diff is produced." | 탐색을 일찍 끊지 않고 가장 짧은 것을 찾는다 |
| `patience` | "Use "patience diff" algorithm when generating patches." | 두 파일에 한 번씩만 나오는 줄을 먼저 맞춘다 |
| `histogram` | patience를 넓혀 "support low-occurrence common elements" | 한 번씩만이 아니라 드물게 나오는 줄도 뼈대로 쓴다 |

- 기본값 `myers`는 가장 짧은 것을 약속하지 않는다. `xdiffi.c`에는 탐색을 일찍 끊는 지름길이 둘 있다. 편집 비용이 256을 넘고 긴 스네이크를 만났으면 그럴듯한 점에서 나눈다. 비용이 한도(`mxcost` — 대각선 수의 제곱근 근사, 최소 256)에 이르면 그때까지 가장 멀리 간 점에서 나눈다. 뒤쪽의 주석은 "Enough is enough. We spent too much time here"다. `minimal`은 두 지름길을 끈다(장애 2).
- 탐색에 앞서 줄을 덜어 내는 단계(`xprepare.c`)에도 어림이 하나 있다. 상대 파일에 여러 번 나오는 줄이 짝 없는 줄들 사이에 끼어 있으면 맞춰 보지 않고 "바뀐 줄"로 친다. master는 `--minimal`일 때 이 어림도 끄지만 2.43.0의 소스에는 그 조건이 없다. 그래서 git 2.43.0에서는 `--minimal`도 가장 짧지 않을 수 있다. 짝 없는 줄 200개 사이에 `x` 한 줄이 낀 파일과 `x`가 100번 든 106줄짜리 파일을 견주면 LCS가 1인데 `--minimal`이 201줄을 전부 지우고 106줄을 전부 넣었다(직접 돌림, 2026-12-24).
- `patience`는 두 파일 모두에서 한 번씩만 나오는 줄을 "공통으로 보고 싶은 줄"로 삼는다(`xpatience.c`의 주석). 그런 줄의 짝 가운데 두 파일에서 차례가 맞는 가장 긴 열을 뼈대로 잡고, 뼈대 사이를 재귀로 풀며, 더 맞출 줄이 없는 구간은 Myers에 넘긴다. "차례가 맞는 가장 긴 열"이 21의 LIS다.
- 빈 줄이나 `}`만 있는 줄은 어디에나 있어서 우연히 맞기 쉽다. `patience`는 두 번 이상 나오는 줄을 뼈대로 쓰지 않고, `histogram`은 드물게 나오는 줄부터 뼈대로 고른다(더 드문 공통 줄이 없으면 되풀이되는 `}`도 뼈대가 된다). 그 대신 결과가 가장 짧다는 보장은 없다.
- 길을 고른 뒤에도 손질이 남는다. git은 덩어리의 경계를 읽기 좋게 옮기는 들여쓰기 휴리스틱을 기본으로 켠다(`--indent-heuristic`: "This is the default").

### 실험: 같은 길이, 다른 diff

함수 하나(`flat_fee`)를 앞에 넣고 맨 뒤 함수(`percent_fee`)를 지웠다. 중괄호를 따로 줄에 쓰고 함수 사이에 구분 주석 한 줄을 두는 C 파일이다.

(실험, git 2.43.0 `git diff --no-index --diff-algorithm=…`, 2026-12-24 — `run_git.sh`, 덩어리 머리줄부터)

```text
== myers (minimal 도 같은 출력)  4 insertions(+), 4 deletions(-)
@@ -1,9 +1,9 @@
-int round_up(int amount)
+int flat_fee(int amount)
 {
-    return amount + 9 - (amount + 9) % 10;
+    return 50;
 }
 /* ---- */
-int percent_fee(int amount)
+int round_up(int amount)
 {
-    return amount * 3 / 100;
+    return amount + 9 - (amount + 9) % 10;
 }
== patience (histogram 도 같은 출력)  5 insertions(+), 5 deletions(-)
@@ -1,9 +1,9 @@
+int flat_fee(int amount)
+{
+    return 50;
+}
+/* ---- */
 int round_up(int amount)
 {
     return amount + 9 - (amount + 9) % 10;
 }
-/* ---- */
-int percent_fee(int amount)
-{
-    return amount * 3 / 100;
-}
```

- `myers`의 diff는 8줄로 더 짧다. `{` · `}` · 구분 주석 다섯 줄을 맞췄기 때문이다. 읽으면 "두 함수의 이름과 몸을 각각 바꿨다"로 보인다.
- `patience`의 diff는 10줄로 더 길다. 두 파일에 한 번씩만 나오는 줄은 `round_up`의 두 줄과 구분 주석인데, 셋을 함께 차례대로 맞출 수는 없어서 더 긴 쪽인 `round_up`의 두 줄을 뼈대로 잡았다. 읽으면 "함수 하나를 넣고 하나를 지웠다"로 보인다. 실제로 한 일이 이것이다.
- 둘 다 옳은 편집 스크립트다. 적용하면 같은 파일이 나온다. 다른 것은 사람이 읽는 뜻이다.

## 쓰이는 자료구조·알고리즘

- **2차원 DP 표** — LCS와 편집 거리의 상태는 (A의 위치, B의 위치)다. 표와 점화식을 세우는 법은 [21-dp-basics](../21-dp-basics/2-summary.md).
- **비용이 0과 1뿐인 그래프의 최단 경로** — 편집 그래프에서 D를 하나씩 늘리며 닿는 곳을 넓히는 것은 [11-bfs](../11-bfs/2-summary.md)가 거리 차례로 넓혀 가는 것과 같은 생각이다. 비용 0인 대각선은 같은 차례 안에서 끝까지 따라간다.
- **탐욕** — 대각선마다 가장 멀리 간 길 하나만 남긴다. 탐욕이 맞다는 것을 "덜 간 길은 더 간 길로 바꿀 수 있다"로 보이는 꼴은 [23-greedy](../23-greedy/2-summary.md).
- **분할 정복** — 선형 공간으로 길을 내놓는 Hirschberg의 방법과 가운데 스네이크. [24-divide-conquer](../24-divide-conquer/2-summary.md).
- **LIS와 이진 탐색** — patience diff의 뼈대. git의 `xpatience.c`에 `binary_search` 함수가 있다. LIS의 tails 판은 21, 이진 탐색은 [06-binary-search](../06-binary-search/2-summary.md).
- **해시** — git의 patience diff는 줄의 해시에서 줄 번호를 찾는 표를 둔다(`xpatience.c`의 "hash mapping from line hash to line numbers"). 한 번씩만 나오는 줄을 고르는 데 쓴다. 문자열 해시는 [27-string-hashing](../27-string-hashing/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 무엇을 한 글자로 볼지 먼저 정한다

알고리즘은 "원소의 열" 둘을 받는다. 원소가 무엇인지는 쓰는 쪽이 정하고, 그 선택이 답의 뜻을 바꾼다.

- 줄: `git diff`의 기본. 한 글자만 바뀐 줄도 삭제 1 · 삽입 1이다.
- 낱말이나 토큰: 산문이나 긴 줄의 변경을 볼 때.
- 글자: 오타 보정. 이때 "글자"가 코드 유닛인지 코드 포인트인지, 정규화를 했는지가 남는다. 용어는 [architecture/04](../../architecture/04-character-encoding-unicode/2-summary.md)의 것이다.

### 실험: 세는 단위에 따라 달라지는 거리

Java의 `String.length()`는 UTF-16 코드 유닛의 수다(Java SE 21 API: "The length is equal to the number of Unicode code units in the string"). `charAt`으로 표를 채우면 코드 유닛을 센다.

(실험, OpenJDK 21.0.5 Temurin, 2026-12-24 — 차례로 `"a"`와 `"😀"`, `"한글"`과 그것의 NFD, `"한글"`과 NFD를 다시 NFC로 바꾼 것)

```text
[5] 무엇을 한 글자로 세는가
    equals=false  char 길이 1·2 → 거리 2   코드 포인트 길이 1·1 → 거리 1
    equals=false  char 길이 2·6 → 거리 6   코드 포인트 길이 2·6 → 거리 6
    equals=true   char 길이 2·2 → 거리 0   코드 포인트 길이 2·2 → 거리 0
```

- 글자 하나를 이모지 하나로 바꿨는데 `char`로 세면 거리가 2다. 이모지가 서로게이트 쌍이라 코드 유닛이 둘이기 때문이다. 코드 포인트로 세면 1이다.
- 화면에는 똑같이 `한글`인 두 문자열의 거리가 6이다. 한쪽은 완성형 2자, 다른 쪽은 자모 6자다. 같은 정규화 형식으로 맞추면 0이 된다.
- 차례: 정규화 형식을 맞춘다 → 세는 단위를 정한다 → 그 단위의 열로 바꿔 알고리즘에 넘긴다.

### 2. 어느 거리를 쓸지 고른다

- "무엇이 바뀌었나"를 **보여 줄** 때는 삽입 · 삭제만의 편집 스크립트를 쓴다. 교체는 화면에서 어차피 `-` 한 줄과 `+` 한 줄이다.
- "얼마나 비슷한가"를 **수로** 쓸 때는 레벤슈타인 거리를 쓴다. 오타 하나(글자 하나를 잘못 침)가 1로 세어진다.
- 임계값은 길이와 함께 정한다. Elasticsearch의 `fuzziness` 문서는 값을 레벤슈타인 편집 거리로 풀이하고, `AUTO`의 기본을 "길이 0 ~ 2는 정확히 일치, 3 ~ 5는 한 번, 5보다 길면 두 번"으로 적는다(current 문서, 2026-12-24에 받음). 두 글자짜리 낱말에 거리 2를 허용하면 두 글자짜리 낱말 전부가 맞는다(두 글자를 모두 바꾸면 된다).
- 유사도 비율을 쓰는 라이브러리는 무엇을 세는지 문서를 본다. Python `difflib.SequenceMatcher.ratio()`는 `2.0*M / T`(M은 맞은 원소 수, T는 두 열의 원소 수 합)이고, 이 M은 LCS의 길이가 아니다(장애 3).

### 3. 입력의 크기와 차이의 한도를 정한다

- 차이가 작을 것이 보통이면 D에 비례하는 탐색을 쓴다(4절). 차이가 클 수도 있으면 한도를 둔다. 논문의 그림 2에도 상수 `MAX`가 있고, 넘으면 "스크립트가 MAX보다 길다"고만 답한다.
- "거리가 k 이하인가"만 물으면 표의 띠만 채운다. 가로 · 세로를 k번까지만 쓰는 길은 대각선 0에서 k칸 넘게 벗어날 수 없다. 그래서 `|i − j| > k`인 칸은 볼 필요가 없고, 채울 칸이 `N × M`에서 약 `(2k+1) × N`으로 준다. 이 따짐은 1절의 격자에서 바로 나온다. 4절의 실험에서 띠 폭 2는 4억 칸 대신 99,994칸을 채웠고, 무작위 쌍 20만 개에서 전체 표와 답이 같았다.
- 길이의 차가 k보다 크면 표를 열지 않고 "넘음"으로 답한다. 길이를 맞추는 데만 삽입이 그만큼 든다.
- 신뢰 못 할 입력에는 길이 상한을 건다. 2차 시간의 계산에 긴 입력 둘을 주는 것은 [language/02](../../language/02-lexing-and-regular-languages/2-summary.md)의 정규식 폭증과 같은 종류의 문제다.

## 장애 시나리오와 대처

### 1. 전체 표를 잡다가 메모리가 터진다

- 현상: 평소 잘 돌던 비교 작업이 큰 파일 한 쌍에서 죽는다.
- 보이는 형태: 아래는 최대 힙 256 MiB에서 `int` 표를 잡은 결과다.

(실험, OpenJDK 21.0.5 Temurin `-Xmx256m`, 2026-12-24 — `FullTable.java`)

```text
줄 5,000 × 5,000, 최대 힙 256 MiB
두 줄만: int 10,002 칸 할당됨
전체 표: int 25,010,001 칸 할당됨
줄 20,000 × 20,000, 최대 힙 256 MiB
두 줄만: int 40,002 칸 할당됨
Exception in thread "main" java.lang.OutOfMemoryError: Java heap space
	at FullTable.main(FullTable.java:8)
```

- 원인: 표의 칸 수는 두 길이의 곱이다. 줄이 4배면 칸은 16배다. 20,001 × 20,001칸은 4바이트씩 약 1.6 GB다(직접 계산). 테스트 자료가 작으면 드러나지 않는다.
- 대처: 길이만 필요하면 두 줄로 채운다. 길이 필요하면 선형 공간 분할(5절)이나 D에 비례하는 탐색(4절)을 쓴다. 직접 짜지 말고 그렇게 구현된 diff 라이브러리를 쓰는 것이 먼저다. 입력 줄 수에 상한을 두고, 넘으면 "너무 커서 견주지 않음"을 결과로 돌려준다.

### 2. 기본 diff가 가장 짧지 않다

- 현상: 생성된 파일이나 자료 파일의 diff가 필요 이상으로 길다. diff의 줄 수를 "변경량"으로 쓰는 지표가 실제보다 크게 나온다.
- 보이는 형태: 줄 3,000개짜리 두 파일(줄의 종류 40가지, 무작위)을 견준 결과다. 가장 짧은 스크립트는 삭제 2,204 · 삽입 2,204다(LCS 796을 표로 따로 구해 확인).

(실험, git 2.43.0 `git diff --no-index --shortstat`, 2026-12-24 — `run_git.sh`)

```text
 1 file changed, 2236 insertions(+), 2236 deletions(-)   <- myers
 1 file changed, 2204 insertions(+), 2204 deletions(-)   <- minimal
 1 file changed, 2236 insertions(+), 2236 deletions(-)   <- patience
 1 file changed, 2774 insertions(+), 2774 deletions(-)   <- histogram
```

- 원인: 기본 `myers`는 편집 비용이 커지면 탐색을 일찍 끊는다(6절). 같은 줄이 여러 번 나오고 차이가 큰 입력에서 한도에 닿는다. 이 두 파일에서 걸린 것은 비용 한도(256)다. 이어진 공통 조각이 가장 길어야 4줄이라 긴 스네이크(20줄)를 찾는 지름길은 켜질 수 없고, 모든 줄이 상대 파일에 있어 미리 덜어 낼 줄도 없다. `patience`와 `histogram`은 처음부터 가장 짧은 것을 목표로 하지 않는다.
- 대처: 가장 짧은 diff가 필요한 자리에만 `--minimal`(또는 `diff.algorithm=minimal`)을 쓴다. 값이 있다. 줄 20,000개짜리 같은 꼴의 파일에서 `myers`는 0.13초, `minimal`은 3.25초였다(같은 환경, 한 번 잼). 사람이 읽을 diff라면 짧은 것보다 읽기 좋은 것을 고른다.

### 3. 유사도 점수가 긴 입력에서 갑자기 떨어진다

- 현상: 문서의 중복을 유사도 비율로 걸러 내는데, 한 줄만 다른 두 문서가 "절반만 비슷하다"로 나온다. 짧은 문서에서는 생기지 않는다.
- 보이는 형태: 서로 다른 줄이 50가지인 300줄짜리 열에서 한 줄만 바꿨다.

(실험, Python 3.12.3 `difflib.SequenceMatcher`, 2026-12-24 — `difflib_lab.py`)

```text
[2] 무작위 쌍 100,000개 가운데 SequenceMatcher 가 맞춘 수 < LCS 길이: 9,142개
    가장 짧은 예: 'cbac' 'bc' LCS 2 ['bc'] 맞춘 수 1
    opcodes: [('insert', '', 'b'), ('equal', 'c', 'c'), ('delete', 'bac', '')]
    ratio: 0.3333  LCS 로 계산한 2L/T: 0.6667
[3] autojunk
    줄 300개(서로 다른 줄 50가지, 한 줄만 바꿈)  autojunk=True   ratio=0.5000  popular 50가지
    줄 300개(서로 다른 줄 50가지, 한 줄만 바꿈)  autojunk=False  ratio=0.9967  popular 0가지
```

- 원인 하나: `SequenceMatcher`는 LCS를 구하지 않는다. 문서는 가장 긴 **이어진** 공통 조각을 찾고 그 왼쪽과 오른쪽을 재귀로 푼다고 적는다. `cbac`와 `bc`에서 이어진 조각 `c`를 먼저 잡아 `b`를 놓쳤다. 무작위 쌍의 약 9%에서 LCS보다 적게 맞췄다.
- 원인 둘: 둘째 열이 200개 이상이면 그 열의 1%를 넘게 차지하는 원소를 잡음으로 다루는 휴리스틱이 기본으로 켜져 있다(문서의 autojunk 설명). 300줄에서 여섯 번씩 나오는 줄은 2%라 50가지가 모두 걸렸다. 실마리가 하나도 남지 않으면 두 열의 맨 앞에서부터 같은 줄만 이어 맞추고 바뀐 줄에서 멈춘다. 그래서 비율은 바뀐 줄의 자리를 따라간다. 가운데(151번째)를 바꾸면 0.5, 76번째면 0.25, 첫 줄이면 0이다(직접 돌림).
- 대처: 유사도를 판정에 쓰면 `autojunk=False`를 주고, 길이 200 앞뒤의 입력을 테스트에 넣는다. 최단 편집이나 LCS 길이가 필요하면 그것을 구하는 구현을 쓴다. 문서도 이 모듈의 `Differ`가 만든 diff는 가장 짧다고 주장하지 않는다고 적는다("make no claim to be minimal diffs").

### 4. 눈에는 같은 문자열인데 거리가 0이 아니다

- 현상: 오타 보정이나 중복 검사가 화면에 똑같이 보이는 두 이름을 "다르다"고 한다. 이모지가 든 입력에서 임계값이 어긋난다.
- 보이는 형태: 적용 1의 실험. `한글`과 그것의 NFD는 거리 6, 글자 하나와 이모지 하나는 `char` 기준으로 거리 2다.
- 원인: 알고리즘에 넘긴 열의 원소가 사용자가 생각하는 글자가 아니다. 정규화 형식이 다른 두 문자열은 코드 포인트 열부터 다르다.
- 대처: 견주기 전에 같은 정규화 형식으로 맞추고, 코드 포인트(필요하면 더 큰 단위)의 열로 바꿔 넘긴다. 테스트에 조합형 한글과 이모지를 넣는다. 길이와 단위의 이야기는 [architecture/05](../../architecture/05-text-length-segmentation-and-case/2-summary.md).

## 핵심 문장

- LCS · 최단 편집 스크립트 · 편집 거리는 같은 격자에서 길 하나를 찾는 문제다. 삽입과 삭제만 쓰면 `D = N + M − 2L`이다.
- 표는 차이가 작아도 `N × M` 칸을 다 채운다. Myers의 탐색은 "D번으로 어디까지 가나"를 D를 늘리며 물어서 `O((N+M)D)`에 끝난다. 차이가 크면 표보다 느려진다.
- 길이는 두 줄로 구하지만 길은 그렇지 않다. 길까지 선형 공간에 내놓으려면 가운데를 찾아 나누는 분할 정복이 필요하다.
- 가장 짧은 편집 스크립트는 여럿일 수 있고, 가장 짧은 것이 가장 읽기 좋은 것은 아니다. git의 기본 `myers`는 가장 짧은 것을 약속하지 않고 `patience` · `histogram`은 짧음 대신 읽기 좋음을 고른다.
- 무엇을 원소로 세는지(줄 · 코드 유닛 · 코드 포인트)와 어느 거리인지(교체를 1로 세는가)를 먼저 정한다. 같은 두 입력이 2도 되고 1도 된다.
- 거리의 한도 k를 알면 띠만 채운다. 신뢰 못 할 입력에는 길이 상한과 한도를 함께 둔다.

## 관련 주제·근거

선행·후속:
- 선행: [21-dp-basics](../21-dp-basics/2-summary.md)(표 · 점화식 · LIS), [02-asymptotic-analysis](../02-asymptotic-analysis/2-summary.md).
- 후속: [22-dp-advanced](../22-dp-advanced/2-summary.md)(더 큰 상태의 표), [25-string-matching](../25-string-matching/2-summary.md)(정확히 같은 것 찾기).
- 함께: [engineering-practice/03-version-control-and-git-internals](../../engineering-practice/03-version-control-and-git-internals/2-summary.md)(병합의 줄 단위 비교), [engineering-practice/05-code-review](../../engineering-practice/05-code-review/2-summary.md)(리뷰 화면의 diff), [architecture/04-character-encoding-unicode](../../architecture/04-character-encoding-unicode/2-summary.md)(코드 유닛 · 정규화), [testing/17-characterization-tests-legacy](../../testing/17-characterization-tests-legacy/2-summary.md)(승인 테스트의 줄 비교). 커리큘럼 표는 [../curriculum.md](../curriculum.md).

근거(모두 2026-12-24에 원문을 받아 읽었다):
- Eugene W. Myers, "An O(ND) Difference Algorithm and Its Variations"(Algorithmica 1, 251–266쪽, 1986 — 권 · 쪽 · 연도는 Crossref의 서지, 받은 PDF는 저자 원고본) — 초록, 2절(편집 그래프 · `D = N+M−2L`), 3절(보조정리 1 · 2, 그림 2 · 3, `O((M+N)D)`), 4절(기대 시간), 4b절(선형 공간) <http://www.xmailserver.org/diff2.pdf>
- D. S. Hirschberg, "A Linear Space Algorithm for Computing Maximal Common Subsequences"(Communications of the ACM 18권, 1975-06) — 초록과 Algorithm A · B · C <https://www.ics.uci.edu/~dan/pubs/p341-hirschberg.pdf>
- Daniel Jurafsky · James H. Martin, 『Speech and Language Processing』 3판 초안(2026-08-19 판) 2.9절 — 편집 거리의 정의 · 레벤슈타인 거리의 두 판 · 식 2.19 · `intention`/`execution` <https://web.stanford.edu/~jurafsky/slp3/2.pdf>
- Arturs Backurs · Piotr Indyk, "Edit Distance Cannot Be Computed in Strongly Subquadratic Time (unless SETH is false)"(arXiv 1412.0348) — 초록만 읽었다 <https://arxiv.org/abs/1412.0348>
- git 저장소 master(`GIT-VERSION-GEN`의 `DEF_VER=v2.98.0`): `Documentation/diff-algorithm-option.adoc` · `Documentation/diff-options.adoc`(`--minimal` · `--indent-heuristic`) · `xdiff/xdiffi.c`(`XDL_MAX_COST_MIN 256`, `mxcost`, 주석) · `xdiff/xpatience.c`(머리 주석) · `xdiff/xhistogram.c`(`find_lcs`) · `xdiff/xprepare.c`(`xdl_cleanup_records`, 2.43.0 판과 견줌) <https://github.com/git/git>
- Python 3 문서 `difflib` — "The difflib algorithm", autojunk의 200개 · 1%, `ratio()`의 식, "make no claim to be minimal diffs" <https://docs.python.org/3/library/difflib.html>
- Elasticsearch 문서 "Fuzziness"(current) <https://www.elastic.co/guide/en/elasticsearch/reference/current/common-options.html>
- Java SE 21 API `java.lang.String.length()` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html>
- 열지 못한 것: Wagner · Fischer(1974)와 Levenshtein(1966)의 원문. 둘에 대한 문장은 Myers의 서론과 Jurafsky · Martin의 2.9절이 적은 대로만 썼다. patience diff를 만든 Bram Cohen의 글은 받지 못해 git 소스의 주석으로 확인했다 `[?]`.

실험 목록(전부 2026-12-24, Linux 7.0 x86-64, 컨테이너 없이):
- `EditLab.java`(OpenJDK 21.0.5 Temurin, 외부 라이브러리 없음, 네 번 돌림): LCS 표와 되짚기 / 편집 거리 표 / 무작위 쌍 20만 개에서 세 계산의 일치와 띠로 자른 표 / 줄 20,000개에서 탐색과 표의 일의 양 / 세는 단위.
- `FullTable.java`(같은 JDK, `-Xmx256m`): 전체 표와 두 줄의 할당.
- `myers_trace.py` · `difflib_lab.py`(Python 3.12.3): 탐색의 끝점 / 길이 4인 공통 부분수열 전수 / `SequenceMatcher`와 LCS의 대조 / autojunk.
- git 2.43.0: 네 알고리즘의 출력(작은 C 파일 한 쌍, 무작위 3,000줄 한 쌍과 20,000줄 한 쌍).
- 돌리지 않은 것: Hirschberg의 알고리즘과 가운데 스네이크의 직접 구현(논문과 git 소스를 읽기만 했다), Elasticsearch, git master 판의 실행(문서와 소스는 master, 실험은 설치된 2.43.0).
