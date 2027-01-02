# algorithm/31-edit-distance-lcs-and-diff — 질문

## 질문

1. (왜) 길이 7인 열 A와 길이 6인 열 B가 있다. "둘의 최장 공통 부분수열(LCS)을 구하는 문제"와 "A를 B로 바꾸는 삭제 · 삽입의 가장 짧은 목록을 구하는 문제"는 한쪽을 풀면 다른 쪽이 풀린다고 한다. 가로에 A, 세로에 B를 놓은 격자에서 왼쪽 위부터 오른쪽 아래까지 가는 길로 그 까닭을 설명하라. LCS의 길이가 4라면 가장 짧은 목록의 길이는 얼마인가?

2. (예측) 아래는 `AGCAT`(행)과 `GAC`(열)의 LCS 길이 표다. 물음표 여섯 칸을 채우고 LCS의 길이를 적어라. 그 길이의 공통 부분수열은 하나뿐인가? 하나가 아니라면 표를 되짚을 때 무엇이 답을 가르는가?

```text
        G  A  C
     0  0  0  0
  A  0  0  1  1
  G  0  1  1  1
  C  0  1  1  ?
  A  0  1  ?  ?
  T  0  ?  ?  ?
```

3. (경계) `kitten`과 `sitting`의 거리를 두 팀이 다르게 보고했다. 한 팀은 3, 다른 팀은 5라고 한다. 둘 다 계산은 맞았다. 두 팀은 무엇을 다르게 셌는가? 둘 가운데 LCS의 길이만 알면 바로 나오는 것은 어느 쪽이며 이 두 낱말의 LCS 길이는 얼마인가? 같은 두 문자열에 대해 두 수가 가질 수 있는 관계를 부등식으로 적고, 이 차이가 실무에서 사고가 되는 자리를 하나 들어라.

4. (왜) 차이가 작은 두 열을 견줄 때 `N × M` 표를 채우지 않고, "삭제 · 삽입을 D번 써서 어디까지 갈 수 있는가"를 D = 0, 1, 2, … 차례로 묻는 탐색이 있다. 이 탐색은 대각선마다 가장 멀리 간 끝점 하나만 적어 둔다. 덜 간 길들을 버려도 답이 틀리지 않는 까닭은 무엇인가? 처음으로 끝에 닿은 D가 가장 짧은 목록의 길이라고 말할 수 있는 까닭은 무엇인가?

5. (예측) 줄이 10,000개인 파일 두 쌍을 견준다. 각 쌍에서 "표를 전부 채우는 방법"과 "삭제 · 삽입을 D번 써서 어디까지 갈 수 있는지를 D = 0, 1, 2, … 차례로 묻는 탐색" 가운데 어느 쪽이 일을 덜 하는지 어림한 수와 함께 답하라. 탐색의 시간이 입력의 길이만이 아니라 무엇에 달려 있는지를 한 문장으로 적어라.

```text
  쌍 (가)  한쪽 파일에서 5줄을 다른 내용으로 바꿨다
  쌍 (나)  두 파일에 같은 줄이 하나도 없다
```

6. (경계) 줄이 20,000개인 두 파일의 LCS를 구하는 코드가 `int[20001][20001]` 표를 잡는다. 이 표는 대략 몇 바이트인가? "LCS의 길이"만 필요할 때와 "어느 줄이 공통인지"까지 필요할 때, 표를 줄이는 방법이 어떻게 달라지는가? 뒤쪽이 더 어려운 까닭과 그것을 푸는 방법의 뼈대를 적어라.

7. (예측) 아래 두 파일에 `git diff`를 건다. 삭제 줄과 삽입 줄의 합이 가장 작은 diff는 몇 줄짜리이며 어느 줄들을 "그대로인 줄"로 맞추는가? `--diff-algorithm=patience`는 무엇을 먼저 맞추고, 그 결과는 몇 줄짜리가 되겠는가? 코드 리뷰를 하는 사람에게는 어느 쪽이 실제로 한 일을 더 잘 보여 주는가?

옛 파일:

```c
int round_up(int amount)
{
    return amount + 9 - (amount + 9) % 10;
}
/* ---- */
int percent_fee(int amount)
{
    return amount * 3 / 100;
}
```

새 파일:

```c
int flat_fee(int amount)
{
    return 50;
}
/* ---- */
int round_up(int amount)
{
    return amount + 9 - (amount + 9) % 10;
}
```

8. (장애 진단) 자동으로 만들어지는 자료 파일의 "변경량"을 `git diff --shortstat`의 줄 수로 재는 지표가 있다. 줄이 3,000개이고 같은 내용의 줄이 여러 번 나오는 두 파일에서 아래처럼 나왔다. 두 열의 LCS를 표로 따로 구하니 796줄이었다. 지표의 값은 가장 짧은 편집 목록과 얼마나 다른가? git의 기본 알고리즘이 왜 이런 값을 내는지 설명하고, 고치는 방법과 그 값을 적어라.

```text
  $ git diff --no-index --shortstat old.txt new.txt
   1 file changed, 2236 insertions(+), 2236 deletions(-)
```

9. (장애 진단) 문서의 중복을 아래 함수로 걸러 낸다. 줄이 100개 안팎인 문서에서는 한 줄만 다른 두 문서가 0.99쯤으로 나왔다. 줄이 300개이고 같은 줄이 여러 번 되풀이되는 문서에서는 한 줄만 다른데도 0.5가 나온다. 원인을 설명하라. 이 함수가 돌려주는 비율은 LCS의 길이로 계산한 비율과 같은가? 어떻게 고치고 테스트에 무엇을 더하겠는가?

```python
import difflib

def similarity(old_lines, new_lines):
    return difflib.SequenceMatcher(None, old_lines, new_lines).ratio()
```

10. (연결) 사용자가 입력한 이름을 사전의 이름들과 견줘 "편집 거리 2 이하"인 것을 추천하는 기능을 Java로 만든다. 아래 코드를 그대로 쓰면 생기는 문제를 세 갈래로 설명하고 각각의 대처를 적어라. (가) 이모지나 조합형 한글이 든 이름 (나) 두 글자짜리 이름 (다) 길이 제한 없이 들어오는 입력.

```java
static int distance(String source, String target) {
    int[][] table = new int[source.length() + 1][target.length() + 1];
    for (int row = 0; row <= source.length(); row++) table[row][0] = row;
    for (int column = 0; column <= target.length(); column++) table[0][column] = column;
    for (int row = 1; row <= source.length(); row++) {
        for (int column = 1; column <= target.length(); column++) {
            int substitution = source.charAt(row - 1) == target.charAt(column - 1) ? 0 : 1;
            table[row][column] = Math.min(table[row - 1][column - 1] + substitution,
                    Math.min(table[row - 1][column] + 1, table[row][column - 1] + 1));
        }
    }
    return table[source.length()][target.length()];
}
```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
