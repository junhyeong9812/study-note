# engineering-practice/21-debugging-methodology — 디버깅 방법: 재현 · 가설 · 둘로 나눠 좁히기 · 회귀 테스트 — 정리 (힌트)

## 해결하는 문제

이 주제는 [03 git 내부](../03-version-control-and-git-internals/2-summary.md)의 커밋 이력과 [testing/02](../../testing/02-good-unit-tests/2-summary.md)의 테스트를 "버그를 찾는 도구"로 쓰는 법을 다룬다. 앞 주제 [05 코드 리뷰](../05-code-review/2-summary.md)가 결함이 들어오기 전에 막는 일이라면, 여기는 이미 들어온 결함을 찾아내는 일이다. 고친 뒤 넣는 회귀 테스트는 [06 CI/CD](../06-ci-cd-pipelines/2-summary.md)의 파이프라인이 매번 돌린다. 디버거가 프로세스를 멈추고 들여다보는 장치(ptrace · 심볼 · 코어 덤프)는 이 글의 범위가 아니고 os 영역의 몫이다.

방법이 없으면 디버깅은 "짐작하고 고쳐 보기"의 반복이 된다.

```text
  방법 없이
  증상 ──> 짐작 ──> 코드 수정 ──> "이제 되는 것 같다" ──> (며칠 뒤 같은 증상)
            ▲            │
            └── 안 되면 다른 짐작 ──┘      무엇을 배제했는지 남지 않는다

  방법이 있을 때
  증상 ──> 재현 ──> 가설 + 예측 ──> 시험 ──> 원인 확정 ──> 고침 ──> 회귀 테스트
            │          ▲              │
            │          └── 틀림: 가설 하나가 지워진다 ──┘
            └ 실패를 마음대로 켜고 끌 수 있어야 뒤의 단계가 성립한다
```

- 낱말부터 나눈다. Zeller 의 『The Debugging Book』("Introduction to Debugging")은 "버그"라는 한 낱말을 네 가지로 나눈다.
  - *실수(mistake)*: 사람이 잘못 판단하거나 잘못 친 것.
  - *결함(defect)*: 코드 안의 잘못. 흔히 버그라고 부르는 것.
  - *감염(fault · infection)*: 실행 중인 프로그램의 **상태**가 틀어진 것(변수 값 · 제어 흐름).
  - *실패(failure)*: 밖에서 보이는 잘못된 동작.
    - 흔한 오해: "결함이 있으면 실패가 난다." 결함은 조건이 맞을 때만 실패로 이어진다. 테스트가 통과해도 결함이 남아 있을 수 있다(같은 장).
- 우리가 받는 것은 실패이고 고쳐야 하는 것은 결함이다. 디버깅은 그 사이를 거슬러 올라가는 탐색이다.

쉬운 예: 집 전체가 정전됐을 때 누전 차단기를 찾는 일이다.
- 방마다 가전제품을 하나씩 의심하면 끝이 없다.
- 분전반의 스위치 절반을 내리고 주 차단기를 올려 본다. 버티면 내린 절반에 원인이 있다. 다시 그 절반을 나눈다.
- 원인 콘센트를 찾아 고친 뒤에는 같은 일이 생기면 바로 알 수 있게 표시를 남긴다.

똑같은 구조다.\
실패를 마음대로 다시 일으킬 수 있고(차단기가 내려감), 범위를 반으로 나눌 수 있으면(스위치), 탐색 횟수는 범위 크기의 로그에 비례한다.

실무 예:
- "지난주까지 되던 무료 배송이 안 된다" — 커밋 200개 가운데 어느 것이 바꿨나(실험 A: 시험 7번).
- "주문 256줄짜리 파일을 넣으면 죽는다" — 어느 줄 때문인가(실험 D: 시험 12번).
- 로그를 한 줄 넣었더니 안 죽는다(장애 5).

## 동작·원리

### 1. 결함에서 실패까지 — 거슬러 올라갈 사슬

```text
  실수 ──> 결함 ──> 감염 ──> 감염 ──> … ──> 실패
  (사람)   (코드)   (상태)   (상태)          (밖에서 보임)
                     ▲
                     └ 찾을 곳: 올바른 상태가 들어가서 틀린 상태가 나오는 첫 단계
```

- 이 사슬을 Zeller 는 원인-결과 사슬(cause-effect chain)이라 부른다. 실패에서 출발해 "이 틀린 값은 어디서 왔나"를 거꾸로 묻는다.
- 멈출 곳은 정해져 있다. 올바른 상태를 받아 틀린 상태를 내놓는 단계가 처음 나오면 그 단계의 코드가 결함이다(『The Debugging Book』 "From Failure to Defect").
- 실패가 보인 자리와 결함의 자리는 멀 수 있다. 예외가 난 줄을 고치는 것은 사슬의 끝을 고치는 것이다(장애 1).

### 2. 디버깅의 차례 — 가설을 세우고 지운다

```text
  ① 문제를 적는다       기대한 동작 · 실제 동작 · 재현하는 법
  ② 재현한다            같은 실패를 내 손으로 다시 일으킨다
  ③ 가설을 세운다       "X 때문에 Y 가 일어난다" — 관찰과 시스템 지식에서
  ④ 예측을 적는다       가설이 맞다면 Z 를 하면 W 가 보여야 한다
  ⑤ 시험한다            예측이 틀리면 가설을 지우고 ③으로
  ⑥ 고친다              진단이 인과와 잘못을 둘 다 설명할 때
  ⑦ 회귀 테스트를 넣는다
```

- 이 차례는 과학의 가설 검증과 같다. Google 『Site Reliability Engineering』 12장 "Effective Troubleshooting"은 문제 해결을 가설-연역 방법(hypothetico-deductive method)의 적용으로 본다 — 관찰과 시스템 지식에서 원인 후보를 세우고 시험하기를 되풀이한다. 『The Debugging Book』도 같은 차례를 "scientific method"로 적는다(질문 → 가설 → 예측 → 실험 → 반복).
- ①의 세 칸은 SRE 12장의 "Problem Report"가 좋은 보고의 조건으로 꼽는 것이다(기대한 동작 · 실제 동작 · 가능하면 재현하는 법).
- ④가 빠지면 시험이 아니라 구경이 된다. 예측을 먼저 적어야 결과가 가설을 지울 수 있다. 성능 문제에서의 같은 규칙은 [reliability/20](../../reliability/20-performance-method-and-amdahl/2-summary.md)이 다룬다.
- 시험을 고를 때의 기준(SRE 12장 "Test and Treat")
  - 가설들을 둘로 나누는 시험이 좋다. 한 묶음은 남기고 다른 묶음은 지우는 시험.
  - 가능성이 큰 것부터, 그리고 시험이 시스템에 주는 위험을 따져서.
  - 교란 요인을 조심한다. 내 PC 에서 DB 에 접속이 안 되는 것은 방화벽이 앱 서버의 주소만 허용해서일 수 있다.
  - 시험이 결과를 바꿀 수 있다. 자세한 로그를 켜면 지연 문제가 더 나빠져 무엇 때문에 나빠졌는지 알 수 없게 된다(장애 5).
- 틀린 가설도 얻은 것이다. 같은 장의 "Negative Results Are Magic"은 기대한 효과가 없었던 실험이 확실한 사실 하나를 준다고 쓴다. 그래서 기록한다(적용 3).

### 3. 재현 — 실패를 켜고 끌 수 있게 만든다

- 재현은 뒤에 오는 단계 전부의 전제다. 가설을 시험하려면 실패를 다시 일으킬 수 있어야 하고, 고쳤는지 확인하려면 같은 조작으로 실패가 사라졌음을 봐야 한다. SRE 12장: "Having a solid reproducible test case makes debugging much faster".
- 좋은 재현의 세 조건은 Stack Overflow 도움말 "How to create a Minimal, Reproducible Example"이 짧게 적어 두었다.
  - *Minimal*: 같은 문제를 내는 가장 적은 코드.
  - *Complete*: 다른 사람이 재현하는 데 필요한 것이 다 들어 있다.
  - *Reproducible*: 내놓기 전에 그 코드가 정말 문제를 재현하는지 시험했다.
- 줄이는 길은 둘이다(같은 도움말). 새 프로그램에서 문제에 필요한 것만 더해 가거나, 있는 코드에서 문제가 사라질 때까지 조금씩 빼다가 마지막에 뺀 것을 되돌린다. 뒤의 길을 기계가 하게 한 것이 5절의 ddmin 이다.
- 재현은 사람이 읽는 절차가 아니라 **종료 코드를 내는 스크립트**로 만든다. 그러면 4절의 이분 탐색과 5절의 입력 줄이기를 기계가 돌린다(적용 2).
- 가끔만 나타나는 실패는 "N번 돌려 한 번이라도 실패하면 실패"로 재현을 정의한다. N을 얼마로 잡을지는 실험 C 와 장애 2 가 보인다. 실패율을 올리는 법(부하 · 순서 섞기)은 [testing/09](../../testing/09-flaky-tests/2-summary.md)가 다룬다.

### 4. 둘로 나눠 좁히기 — 무엇을 반으로 나누나

"좋은 쪽 끝"과 "나쁜 쪽 끝"을 알면 그 사이를 반씩 나눈다. 나눌 대상은 여러 가지다.

| 나누는 것 | 좋은 끝 / 나쁜 끝 | 도구 |
|---|---|---|
| 커밋 이력 | 되던 커밋 / 안 되는 커밋 | `git bisect` |
| 입력 | 빈 입력 / 실패하는 입력 | ddmin(5절) |
| 처리 단계(구성요소) | 입력단 / 출력단 | 단계 사이의 데이터를 찍어 본다 |
| 함께 돈 테스트 | 혼자 돌 때 통과 / 함께 돌 때 실패 | [testing/20](../../testing/20-test-symptom-index/2-summary.md)의 오염자 찾기 |
| 설정 · 플래그 · 의존성 버전 | 되는 조합 / 안 되는 조합 | 차이의 절반씩 옮겨 본다 |

- SRE 12장은 구성요소 쪽을 이렇게 적는다. 여러 층으로 된 시스템은 한쪽 끝에서 차례로 살피는 것이 보통이지만, 아주 크면 반으로 나눠 양쪽 사이의 통신을 살피고 한쪽이 멀쩡하면 다른 쪽을 다시 나눈다("bisection").
- 이분 탐색이 성립하는 조건은 **바뀌는 지점이 하나**라는 것이다. 좋음이 이어지다가 어느 지점부터 나쁨이 이어져야 한다. 탐색 자체는 [algorithm/06](../../algorithm/06-binary-search/2-summary.md)의 "경계 찾기"와 같다.
  - `git bisect` 의 설계 글(Christian Couder, "Fighting regressions with git bisect", 2009)도 최적의 시험 지점을 고르는 계산에서 "첫 나쁜 커밋이 하나뿐이고 그 후손이 전부 나쁘다"를 가정한다.
  - 버그가 생겼다가 고쳐졌다가 다시 생긴 이력에서는 찾은 커밋이 "여러 첫 나쁜 커밋 가운데 하나"일 뿐이다(같은 글: 첫 나쁜 커밋은 둘 이상일 수 있다).
- `git bisect` 의 뼈대(git-bisect 문서)
  - `git bisect start <bad> <good>` 로 양 끝을 주고, 꺼내 주는 커밋마다 `git bisect good` · `git bisect bad` 로 답한다. `git bisect run <명령>`은 명령의 종료 코드로 대신 답한다. 종료 코드의 규칙은 [19 증상 역색인](../19-practice-symptom-index/2-summary.md)의 적용 2절에 있다(0 = 좋음, 125 = 건너뜀, 그 밖의 1~127 = 나쁨).
  - 찾는 것이 회귀가 아니어도 된다. "느려진 커밋" · "고쳐진 커밋"을 찾을 때는 `good` · `bad` 대신 `old` · `new`, 또는 `--term-old` · `--term-new` 로 이름을 정한다.
  - `git bisect skip` 은 시험할 수 없는 커밋을 건너뛴다. 문서의 경고: 찾는 커밋 바로 옆을 건너뛰면 git 은 그 가운데 어느 것이 첫 나쁜 커밋인지 가려내지 못한다(실험 B).
  - `--first-parent` 는 병합 커밋에서 첫 부모만 따라간다. 병합된 브랜치 안에 빌드가 안 되는 커밋이 있어도 병합 자체가 멀쩡했던 이력에서 잘못 짚는 일을 줄인다. 이때 범인으로 나오는 것은 병합 커밋이다.

### 실험: `git bisect run` — 커밋 200개, 시험할 수 없는 구간, 가끔만 실패하는 재현

구성: 일회용 저장소에 커밋 200개(`c1` ~ `c200`)를 만든다. `shippingFee(amount)`는 주문 금액이 50,000 이상이면 배송비 0 을 돌려준다. `c137` 이 `>=` 를 `>` 로 바꿨다(결함). 나머지 커밋은 다른 파일에 한 줄씩 더한다. 재현 스크립트는 아래와 같고 저장소 밖에 둔다.

```javascript
// check.js — 재현 스크립트: 기준 금액과 같은 주문은 무료 배송이어야 한다
// 종료 코드: 0 = 좋음, 1 = 나쁨, 125 = 이 커밋은 시험할 수 없음(불러오기 실패)
const path = require('path');
let shippingFee;
try {
  ({ shippingFee } = require(path.resolve('shipping.js')));
} catch (error) {
  process.exit(125);
}
process.exit(shippingFee(50000) === 0 ? 0 : 1);
```

(실험, git 2.43.0 · Node 20.19.6, 2026-12-23)

```text
== A: 커밋 200개, 재현 스크립트는 결정적
시험한 커밋 수: 7
<id> is the first bad commit
  제목: c137
-  return amount >= 50000 ? 0 : 3000;
+  return amount > 50000 ? 0 : 3000;
== B: 131~140번째 커밋이 불러오기 실패(종료 코드 125)
bisect run 종료 코드: 2
시험한 커밋 수: 16
There are only 'skip'ped commits left to test.
The first bad commit could be any of:
  c136
  c135
  c134
  c137
  c138
  c133
  c139
  c132
  c131
  c140
  c141
We cannot bisect more!
```

- 관찰 A — 좋은 끝 `c1` 과 나쁜 끝 `c200` 사이의 후보는 199개다. 시험 7번으로 `c137` 을 짚었다. 2⁷ = 128 < 199 ≤ 256 = 2⁸ 이므로 7번 또는 8번이 걸린다(직접 계산). 찾은 커밋의 diff 는 2줄이다.
- 관찰 B — `c131` ~ `c140` 에서 `shipping.js` 가 문법 오류라 불러올 수 없게 만든 이력이다(B 는 A 와 결함 커밋이 같고 이 구간만 다르다). 스크립트가 125 로 답하자 git 은 주변 커밋을 골라 가며 16번을 시험했고, 끝내 후보 11개(건너뛴 10개와 그 뒤 처음으로 시험할 수 있었던 `c141`)를 내놓고 멈췄다. 종료 코드는 0 이 아니다. 결함은 그 안의 `c137` 에 있다.
  - 범위는 199개에서 11개로 줄었다. 쓸모없는 결과가 아니라 "여기까지는 기계가, 나머지는 사람이"라는 결과다.
  - 같은 이력에서 불러오기 실패를 125 대신 1 로 답하게 바꿔 돌리면 시험 7번에 오류 없이 `c131` 을 짚는다(같은 날 따로 돌림). `c131` 은 빌드가 처음 깨진 커밋이지 쫓던 결함이 아니다.

같은 이력(A)에서 재현만 바꿨다. 결함이 있는 커밋에서도 한 번 돌리면 절반은 통과하는 재현이다(`Math.random() < 0.5` 일 때만 실패). 커밋마다 1번 돌리는 경우와 10번 돌려 한 번이라도 실패하면 나쁨으로 답하는 경우를 bisect 20회씩 돌렸다. 이 묶음을 네 번 되풀이했다.

(실험, git 2.43.0 · Node 20.19.6, 2026-12-23 — 네 번 가운데 첫 번째 출력)

```text
== C: 재현을 커밋마다 1번 돌림 (bisect 20회)
  c137(정답) 지목: 4회 / 뒤쪽 커밋 지목: 16회(c139 ~ c197) / 앞쪽 커밋 지목: 0회
== C: 재현을 커밋마다 10번 돌림 (bisect 20회)
  c137(정답) 지목: 19회 / 뒤쪽 커밋 지목: 1회(c138 ~ c138) / 앞쪽 커밋 지목: 0회
```

- 관찰 C1 — 1번만 돌리면 20회 가운데 정답은 4 ~ 7회였다(네 번의 범위). 나머지는 `c138` ~ `c197` 의 엉뚱한 커밋을 짚었다. git 은 오류 없이 "first bad commit"을 내놓는다.
- 관찰 C2 — 틀린 방향은 한쪽이다. 네 번 모두 앞쪽 커밋을 짚은 일은 0회였다. 좋은 커밋은 실패하지 않으므로 "나쁨"이라는 답은 믿을 수 있고, 틀릴 수 있는 것은 "좋음"뿐이다. 그래서 짚은 커밋은 진짜 범인이거나 그보다 **뒤**다.
- 관찰 C3 — 10번씩 돌리면 정답이 19 ~ 20회였다. 나쁜 커밋이 10번 모두 통과할 확률은 0.5¹⁰ = 1/1024 이다(직접 계산). 0 은 아니어서 80회 가운데 1회는 틀렸다.

### 5. 입력을 줄인다 — ddmin

실패하는 입력이 크면 어느 부분이 원인인지 보이지 않는다. Zeller 와 Hildebrandt 의 논문 "Simplifying and Isolating Failure-Inducing Input"(IEEE TSE 2002)은 입력 줄이기를 자동으로 하는 ddmin 을 내놓았다.

```text
  입력을 n 조각으로 나눈다 (처음 n = 2)
  ① 조각 하나만으로 실패하나?            → 그 조각만 남기고 n = 2 로
  ② 조각 하나를 뺀 나머지로 실패하나?    → 그 나머지를 남기고 n = n - 1 (2 보다 작아지지 않게)
  ③ 둘 다 아니면                         → n 을 두 배로(더 잘게). 더 잘게 못 나누면 끝
```

- 끝났을 때 얻는 것은 **1-minimal** 인 입력이다. 논문의 정의로, 남은 항목 가운데 어느 하나를 빼도 실패가 사라진다는 뜻이다.
  - 흔한 오해: "가장 작은 실패 입력을 찾아 준다." 두 개 이상을 한꺼번에 빼면 더 작은 실패 입력이 있을 수 있다. 가장 작은 것을 보장하려면 부분집합을 전부 시험해야 하고 그 수는 지수로 는다(같은 논문).
- 비용(같은 논문의 명제 12 · 13): 원인이 한 항목이고 그 항목을 품은 입력이 빠짐없이 실패하면 시험 수는 2·log₂(입력 크기) 이하로, 이진 탐색과 같다. 최악에는 |c|² + 3|c| 번으로 크기의 제곱에 비례한다(|c| 는 입력의 항목 수).
- 논문의 사례: Mozilla 를 죽이는 896줄 HTML 을 시험 57번으로 `<SELECT>` 한 태그까지 줄였다.
- 속성 기반 테스트의 축소(shrinking)도 같은 생각이다. 실패한 입력을 더 작은 후보로 바꿔 가며 다시 시험한다([testing/14](../../testing/14-property-based-testing/2-summary.md)).

### 실험: ddmin — 주문 256줄에서 원인 줄 찾기

구성: 주문 256줄을 받아 단가를 내는 함수에 결함 둘을 심었다. 수량이 0 이면 `division by zero`, 같은 id 가 다른 금액으로 두 번 나오면 `duplicate id with different amount` 예외를 던진다. 아래 ddmin 으로 실패 입력을 줄였다. 조각이 둘일 때는 ①과 ②가 같은 시험이라 ②를 건너뛴다.

```javascript
// ddmin.js — 실패하는 입력(항목의 배열)을 실패가 남는 한 줄여 나간다 (Zeller & Hildebrandt 2002 의 ddmin)
function ddmin(items, fails) {
  let tests = 0;
  const failsCounted = candidate => { tests++; return fails(candidate); };
  let current = items;
  let pieces = 2;                                   // 몇 조각으로 나눌까
  while (current.length >= 2) {
    const size = Math.ceil(current.length / pieces);
    const chunks = [];
    for (let start = 0; start < current.length; start += size) chunks.push(current.slice(start, start + size));
    let reduced = false;
    for (const chunk of chunks) {                   // ① 조각 하나만으로 실패하나
      if (failsCounted(chunk)) { current = chunk; pieces = 2; reduced = true; break; }
    }
    if (!reduced && chunks.length > 2) {
      for (let index = 0; index < chunks.length; index++) {   // ② 조각 하나를 뺀 나머지로 실패하나
        const complement = chunks.filter((_, other) => other !== index).flat();
        if (failsCounted(complement)) { current = complement; pieces = Math.max(pieces - 1, 2); reduced = true; break; }
      }
    }
    if (!reduced) {
      if (pieces >= current.length) break;          // 더 잘게 나눌 수 없다 → 끝
      pieces = Math.min(pieces * 2, current.length); // ③ 더 잘게 나눈다
    }
  }
  return { minimal: current, tests };
}
module.exports = { ddmin };
```

(실험, Node 20.19.6, 2026-12-23)

```text
경우 1  256줄 -> 1줄, 시험 12번, 남은 것: [{"id":181,"amount":1180,"quantity":0}]
경우 2  256줄 -> 2줄, 시험 92번, 남은 것: [{"id":40,"amount":1039,"quantity":5},{"id":40,"amount":1199,"quantity":5}]
한 줄씩  경우 1: 1줄, 시험 256번 / 경우 2: 2줄, 시험 256번
느슨한 판정  256줄 -> 1줄, 시험 10번, 남은 것: [{"id":11,"amount":1010,"quantity":0}]
```

- 관찰 D(경우 1) — 원인이 한 줄(181번째 주문의 수량 0)이면 시험 12번에 1줄이 남았다. 논문의 상한 2·log₂ 256 = 16 안이다. 앞에서부터 한 줄씩 빼 보는 방법은 256번이 걸렸다.
- 관찰 E(경우 2) — 두 줄(40번째와 200번째)이 **함께** 있어야 실패하는 입력은 92번이 걸렸다. 반으로 나누면 두 줄이 서로 다른 조각으로 흩어져 어느 조각도 혼자서는 실패하지 않으므로, 조각을 잘게 나눈 뒤 "하나를 뺀 나머지"로 줄여 가야 한다.
- 관찰 F(느슨한 판정) — 경우 2 의 입력에 수량 0 인 줄이 하나 더 있고, 실패를 "예외가 났다"로만 판정하면 결과는 수량 0 인 한 줄이다. 쫓던 것은 중복 id 였는데 줄인 입력은 **다른 결함**을 재현한다(장애 4).
- 이 실험은 모형이다. 시험 한 번이 함수 호출 한 번이라 싸다. 시험 한 번이 빌드와 기동을 포함하면 92번은 긴 시간이다.

### 6. 고친 뒤 — 진단의 두 조건과 회귀 테스트

- 고치기 시작해도 되는 때를 『The Debugging Book』은 진단이 두 가지를 보일 때로 잡는다.
  - *인과(causality)*: 실패가 왜, 어떻게 생겼는지를 설명한다. 그래서 고치면 실패가 사라진다.
  - *잘못(incorrectness)*: 그 코드가 왜, 어떻게 틀렸는지를 설명한다. 그래서 이 실패뿐 아니라 관련된 실패도 함께 고쳐진다.
- 한쪽만 있으면 위험하다(같은 장). 어떤 자리를 바꾸니 실패가 사라졌는데 왜 그 자리가 틀렸는지 모르면 증상만 고친 것일 수 있다. 결함을 찾았는데 그것이 이 실패와 이어지는지 확인하지 않았으면 이 실패는 남는다.
- 고친 뒤의 숙제(같은 장 "Homework after the Fix"): 같은 실수가 다른 곳에도 있는지 찾는다. 테스트가 이 결함을 놓쳤다면 잡는 테스트를 더한다. 진단과 함께 커밋한다.
- 회귀 테스트는 **고치기 전에** 넣어 실패를 먼저 본다. 실패를 본 적 없는 테스트는 결함을 잡는지 알 수 없다. 실험 A 의 저장소에 테스트 둘(50,000 은 무료 · 49,999 는 3,000)을 넣고 돌렸다.

(실험, Node 20.19.6 `node --test`, 2026-12-23)

```text
== 고치기 전
# tests 2
# pass 1
# fail 1
== 고친 뒤
# tests 2
# pass 2
# fail 0
```

- Couder 의 글은 이 차례를 작업 흐름으로 적는다(Andreas Ericsson 의 예): 회귀를 드러내는 테스트 스크립트를 쓴다 → `git bisect run` 으로 들여온 커밋을 찾는다 → 고친다 → 고침과 테스트를 함께 커밋한다. 재현 스크립트가 곧 회귀 테스트의 초안이다.
  - 같은 글은 테스트와 bisect 가 서로를 돕는다고 쓴다. 테스트가 있으면 bisect 에 쓸 판정이 이미 있고, bisect 로 찾은 버그는 테스트를 하나 늘린다.

### 7. 디버거 · 로그 · 추적 가운데 고르기

도구는 가설을 시험하는 수단이다. 무엇을 모르는지에 따라 고른다. 아래 표의 앞 네 줄은 MIT "The Missing Semester" 2026년 강의 "Debugging and Profiling"의 구분을 상황별로 옮긴 것이고, 마지막 줄은 SRE 12장이 요청을 스택 전체에 걸쳐 따라가는 수단으로 드는 추적이다.

| 상황 | 맞는 도구 | 까닭 · 한계 |
|---|---|---|
| 무엇을 찍을지 알고, 고쳐서 다시 돌리기 쉽다 | 출력문 · 로그 | 가장 싸다. 찾은 뒤에는 쓸 만한 출력을 로그 문장으로 남긴다 |
| 무엇을 봐야 할지 모른다 · 다시 띄우는 비용이 크다 | 디버거(중단점 · 한 줄씩 실행 · 조건부 중단) | 멈춘 자리에서 상태를 마음대로 본다 |
| 다시 돌리면 다르게 동작한다(경쟁 조건 · 타이밍) | 기록-재생 디버거(rr) | 한 번 기록한 실행을 결정적으로 되풀이하고 거꾸로도 간다. 리눅스에서만 돌고 하드웨어 성능 카운터가 필요하다 |
| 프로그램과 OS 사이가 의심된다(멈춤 · 파일 · 권한) | 시스템 콜 추적(`strace`) | 코드를 고치지 않고 본다. 붙이면 대상이 느려진다([os/02](../../os/02-system-calls/2-summary.md)) |
| 여러 서비스를 건너는 요청 | 분산 추적 · 요청 ID 로 묶은 로그 | 프로세스 하나에 붙는 도구로는 경계를 못 넘는다([reliability/17](../../reliability/17-distributed-tracing/2-summary.md)) |

- 같은 강의는 Kernighan 의 말을 인용한다: 가장 효과 있는 디버깅 도구는 여전히 신중한 생각과 알맞게 둔 출력문이라는 것이다. 도구가 생각을 대신하지 않는다.
- 운영 환경에서는 고를 수 있는 폭이 좁다. 디버거로 프로세스를 멈추면 그동안 요청이 멈춘다. 그래서 운영에서는 미리 넣어 둔 로그 · 지표 · 추적이 주된 수단이다([reliability/15](../../reliability/15-logging/2-summary.md)). SRE 12장 끝의 권고도 같다 — 관측 수단을 처음부터 넣고, 요청마다 고유 식별자를 구성요소 사이에 일관되게 넘긴다.
- 도구 선택이 가설을 대신하면 가설 없이 한 줄씩 실행하며 시간을 쓴다. 『The Debugging Book』은 실패를 보자마자 디버거로 뛰어드는 것이 시야를 그 한 번의 실행으로 좁힌다고 경고한다.

## 쓰이는 자료구조·알고리즘

- **이진 탐색(경계 찾기)** — 좋음이 이어지다 나쁨으로 바뀌는 첫 지점을 찾는다. 후보 n개에 시험 약 log₂ n번. 배열이 없어도 "이 지점은 나쁜가"라는 판정만 있으면 된다([algorithm/06](../../algorithm/06-binary-search/2-summary.md)).
- **DAG 위의 이분 — 최적 시험 지점** — 커밋 이력은 한 줄이 아니라 DAG 다([03](../03-version-control-and-git-internals/2-summary.md)). git 은 "나쁜 커밋의 조상이면서 좋은 커밋의 조상은 아닌" 커밋만 남기고, 커밋마다 남은 커밋 가운데 그 커밋의 조상 수에 1 을 더한 값 a 를 매겨 min(a, N − a)가 가장 큰 커밋을 고른다(Couder 2009 "Bisection algorithm" — N 은 남은 커밋 수). 좋음이 나오든 나쁨이 나오든 후보의 절반 가까이를 지우는 지점이다.
- **ddmin** — 조각 수를 늘려 가며 "조각 하나" 또는 "조각 하나를 뺀 나머지"로 줄이는 탐욕 탐색. 결과는 1-minimal(5절).
- **원인-결과 사슬** — 결함 → 감염 → … → 실패. 거꾸로 따라가는 것이 디버깅이다(1절).
- **가설 표** — 가설 · 예측 · 시험 · 결과를 한 줄씩 덧붙이는 추가 전용 기록. 새 가설을 지난 관찰 전부와 맞춰 볼 수 있다(적용 3).

## 적용 — 풀어나가는 법

### 1. 버그 보고를 받으면 — 차례

```text
  ① 원문을 모은다      메시지 전체 · 입력 · 버전(커밋) · 환경. "안 돼요"를 기대/실제로 바꿔 적는다
  ② 재현한다           안 되면 조건을 보고한 쪽에 맞춘다(데이터 · 설정 · 버전 · 순서)
  ③ 스크립트로 만든다  종료 코드 0/1 (적용 2)
  ④ 싼 것부터 나눈다   "마지막으로 되던 때"가 있으면 이력을(bisect), 입력이 크면 입력을(ddmin)
  ⑤ 남은 범위에서 가설  사슬을 거꾸로 — 틀린 값은 어디서 왔나. 예측을 적고 시험
  ⑥ 회귀 테스트 → 고침 → 같은 실수가 다른 곳에 있나 → 진단과 함께 커밋
```

- ④가 ⑤보다 앞인 까닭: 나누기는 시스템을 몰라도 기계가 한다. 가설은 시스템 지식이 든다. 범위를 2줄(실험 A)이나 1줄(실험 D)로 줄인 뒤에는 가설이 거의 필요 없다.
- "무엇이 마지막으로 건드렸나"도 싼 질문이다. SRE 12장 "What touched it last": 돌던 시스템은 밖에서 힘이 가해질 때까지 계속 도는 경향이 있으므로 최근의 변경이 좋은 출발점이다. 다만 출발점일 뿐 결론이 아니다(장애 6).

### 2. 재현 스크립트를 만든다 — bisect 에 물릴 꼴

```bash
#!/bin/bash
# repro.sh — 0 = 좋음, 1 = 나쁨, 125 = 이 커밋은 시험할 수 없음
npm ci --silent || exit 125          # 빌드 · 설치 실패는 "모름"이지 "나쁨"이 아니다
for attempt in 1 2 3 4 5 6 7 8 9 10; do   # 가끔만 실패하면 여러 번(장애 2)
  node check.js || exit 1
done
exit 0
```

```bash
git bisect start <안 되는 커밋> <되던 커밋>
git bisect run /path/outside/repo/repro.sh
git bisect log > bisect-log.txt      # 과정 기록. 틀린 답을 지운 뒤 git bisect replay 로 다시 돌릴 수 있다
git bisect reset
```

- 스크립트는 저장소 밖에 둔다. git-bisect 문서의 권고다 — bisect · 빌드 · 테스트 과정과 스크립트가 서로 간섭하지 않게.
- 빌드 실패를 1 로 내보내면 빌드가 깨진 커밋이 "나쁨"으로 답해져 빌드가 처음 깨진 커밋으로 좁혀진다(실험 B 의 둘째 관찰). 문서의 예도 `make || exit 125` 다.
- 파이프로 종료 코드를 가리지 않는다(`| tail` 이 붙으면 `tail` 의 0 이 답이 된다).
- 위 스크립트의 `npm ci` · 10번은 예시다. 돌려 본 것은 실험 A ~ C 의 `check.js` 다.

### 3. 기록을 남긴다 — 가설 표

```text
  # | 가설                         | 예측                              | 시험                   | 결과
  1 | 쿠폰 계산이 금액을 깎는다     | 쿠폰 없이도 50,000 은 배송비가 붙는다 | 쿠폰 없는 주문으로 재현 | 붙는다 → 쿠폰 무관(가설 1 지움)
  2 | 기준 비교가 바뀌었다          | 50,001 은 무료, 50,000 은 3,000     | 두 금액으로 호출        | 맞음 → bisect 로 커밋 찾기
```

- SRE 12장: "Take clear notes of what ideas you had, which tests you ran, and the results you saw." 길어지는 조사에서 같은 시험을 되풀이하지 않게 하고, 시스템을 바꿔 가며 시험했다면 원래대로 되돌릴 근거가 된다.
- 설명해 보는 것도 방법이다. 『The Debugging Book』은 문제를 남에게(또는 고무 오리에게) 설명하는 동안 스스로 가정을 다시 보게 된다고 적는다(rubber duck debugging).

### 4. 운영 장애일 때는 차례가 바뀐다 — 먼저 멎게 한다

- 위의 차례는 원인을 찾는 차례다. 사용자가 지금 피해를 보고 있으면 원인보다 완화가 먼저다. SRE 12장 "Triage": 큰 장애에서 곧바로 원인을 찾으려는 본능을 누르고 시스템이 그 상황에서 되는 만큼 돌게 한다 — "Stopping the bleeding should be your first priority".
- 완화(되돌리기 · 트래픽 돌리기) 전에 증거를 남긴다. 같은 절은 빠른 완화가 로그 같은 증거를 보존하는 일을 막지 않는다고 덧붙인다. 되돌리면 재현 환경이 사라지므로 로그 · 덤프 · 실패한 입력을 먼저 챙긴다.
- 사고 대응의 역할과 사후 분석은 [reliability/26](../../reliability/26-incident-response-and-postmortem/2-summary.md)이 다룬다. 이 글의 방법은 완화 뒤의 원인 조사에 쓴다.

## 장애 시나리오와 대처

### 1. 증상만 고친다 — 같은 버그가 다른 모습으로 돌아온다

- **현상**: 예외가 난 줄에 null 검사나 `try`-`catch` 를 넣어 닫았다. 며칠 뒤 다른 화면에서 비슷한 보고가 온다.
- **보이는 형태**: 같은 모듈에 "방어 코드" 커밋이 이어진다. 닫힌 버그가 다시 열린다. 고친 사람이 "왜 그 값이 null 이었나"에 답하지 못한다.
- **원인**: 사슬의 끝(실패가 보인 자리)을 고쳤다. 진단이 인과만 설명하고 잘못을 설명하지 못한다(6절).
- **대처**: 틀린 값이 처음 만들어진 단계까지 거슬러 올라간다. 고치기 전에 "올바른 상태가 들어가 틀린 상태가 나오는 첫 단계는 어디인가"에 한 문장으로 답한다. 같은 실수가 다른 곳에 있는지 찾는다.

### 2. bisect 가 엉뚱한 커밋을 짚는다 — 가끔만 실패하는 재현

- **현상**: `git bisect` 가 짚은 커밋은 문서 한 줄을 고친 커밋이다. 되돌려도 실패가 남는다.
- **보이는 형태**: 오류 없이 "is the first bad commit"이 나온다. 같은 bisect 를 다시 돌리면 다른 커밋이 나온다(실험 C: 20회 가운데 정답 4 ~ 7회).
- **원인**: 재현이 결정적이지 않아 나쁜 커밋이 "좋음"으로 답해졌다. 한 번 틀린 답이 들어가면 진짜 범인이 든 절반이 버려진다.
- **대처**
  - 짚은 커밋보다 **앞쪽**을 의심한다(실험 C2: 틀린 방향은 뒤쪽뿐).
  - 커밋마다 N번 돌린다. 한 번 돌릴 때의 실패율이 p 면 놓칠 확률은 (1 − p)ᴺ 이다. p = 0.5 · N = 10 이면 1/1024, p = 0.1 이면 N = 10 으로는 약 35% 를 놓친다(직접 계산: 0.9¹⁰ ≈ 0.349).
  - 실패율부터 올린다 — 시드 고정 · 부하 · 순서 섞기([testing/09](../../testing/09-flaky-tests/2-summary.md)).

### 3. bisect 가 "건너뛴 커밋만 남았다"로 끝난다 — 빌드가 안 되는 구간

- **현상**: bisect 가 범인을 하나로 좁히지 못하고 후보 여럿을 내놓는다.
- **보이는 형태**: `There are only 'skip'ped commits left to test.` 와 후보 목록, `We cannot bisect more!`(실험 B: 후보 11개).
- **원인**: 결함이 든 커밋이 빌드가 안 되는 구간 안에 있다. 중간 커밋이 빌드되지 않는 이력이다.
- **대처**
  - 후보 범위의 diff 를 사람이 읽는다. 199개가 11개가 된 것만으로도 줄었다.
  - 시험 전에 스크립트 안에서 빌드를 고치는 핫픽스 브랜치를 병합하고 시험 뒤 `git reset --hard` 로 되돌린다(git-bisect 문서의 예). 구간이 병합된 브랜치 안이면 `--first-parent` 로 병합 커밋 단위로 찾는다.
  - 앞으로는 커밋마다 빌드되고 테스트가 통과하게 한다. Couder 의 글은 작은 논리 단위 커밋 · 토픽 브랜치가 이력을 "bisect 하기 좋게" 만든다고 적는다. 작은 커밋의 효과는 [software-design/13](../../software-design/13-refactoring/2-summary.md)의 실험이 보인다.

### 4. 줄인 재현이 다른 버그다

- **현상**: 입력을 줄여 원인을 찾고 고쳤는데 원래의 큰 입력은 여전히 실패한다.
- **보이는 형태**: 줄인 입력의 오류 메시지나 스택이 원래 것과 다르다. 눈여겨보지 않으면 "예외가 난다"는 점이 같아 지나친다(실험 F: 중복 id 를 쫓다 수량 0 을 재현).
- **원인**: 실패의 판정이 느슨했다. "실패했다"가 아니라 "**그** 실패가 났다"를 물어야 한다.
- **대처**: 판정에 실패의 정체를 넣는다 — 예외 종류와 메시지, 실패한 단언, 종료 코드. 줄인 뒤에는 원래 입력에 고침을 적용해 실패가 사라지는지 확인한다. 줄이다 찾은 다른 결함은 따로 보고한다.

### 5. 들여다보면 사라진다 — 관찰이 동작을 바꾼다

- **현상**: 로그를 한 줄 넣거나 디버거를 붙이면 실패가 안 난다. 빼면 다시 난다.
- **보이는 형태**: 디버그 빌드에서는 통과하고 릴리스 빌드에서만 실패한다. 로컬에서 한 줄씩 실행하면 정상이다.
- **원인**: 타이밍에 달린 결함이다. 출력문이 코드를 늦춰 경쟁이 더는 일어나지 않는다(Missing Semester "Record-Replay Debugging"의 설명 — 이런 버그를 Heisenbug 라 부른다). SRE 12장도 시험이 다음 결과를 바꾸는 부작용을 꼽는다.
- **대처**
  - 관찰을 덜 끼어들게 한다. 줄마다 출력하는 대신 메모리에 모았다가 실패한 뒤에 쓴다.
  - 실패한 실행을 통째로 기록한다(rr — 기록한 실행은 몇 번이든 같게 재생된다. 다만 rr 은 스레드 실행을 차례로 늘어놓으므로 타이밍에 달린 경쟁은 기록 중에 안 나타날 수 있어 여러 번 기록해야 할 수 있다 — 같은 강의).
  - 로그를 넣어 사라졌다는 사실 자체가 관찰이다. "타이밍에 달렸다"는 가설을 세우고 일부러 지연을 넣어 실패율이 바뀌는지 시험한다.

### 6. 함께 일어난 것을 원인으로 본다 — 최근 배포 탓

- **현상**: 지연이 늘어난 시각과 어떤 호출의 증가가 겹쳐 그 호출을 원인으로 보고 고쳤다. 지연은 그대로다.
- **보이는 형태**: 원인이라던 것과 상관없는 요청도 똑같이 느리다. SRE 12장의 사례 — 지연 증가가 데이터 저장소의 `merge_join` 호출 증가와 맞물려 인덱스 문제로 봤는데, 저장소를 쓰지 않는 정적 파일 요청도 느려져 있어 그 가설이 틀렸음이 드러났다.
- **원인**: 상관을 인과로 읽었다. 같은 장의 "Common Pitfalls"는 우연히 겹쳤거나 같은 원인을 공유한 것뿐인 상관을 쫓는 일을 함정으로 꼽는다.
- **대처**: 가설이 맞다면 **없어야 할 것**을 찾는다(반증). "이 가설이 맞다면 저장소를 안 쓰는 요청은 빨라야 한다"처럼 예측을 적고 확인한다. 최근 변경을 의심했다면 되돌려 실패가 사라지는지, 다시 넣어 돌아오는지 둘 다 본다.

## 핵심 문장

- 받는 것은 실패이고 고칠 것은 결함이다 — 디버깅은 올바른 상태가 들어가 틀린 상태가 나오는 첫 단계를 찾아 거슬러 올라가는 탐색이다.
- 재현을 종료 코드를 내는 스크립트로 만들면 이력은 `git bisect run` 이, 입력은 ddmin 이 로그 횟수에 가깝게 좁힌다(실험: 커밋 199개에 7번 · 256줄에 12번).
- 이분 탐색은 판정이 믿을 만할 때만 맞다 — 가끔만 실패하는 재현은 오류 없이 뒤쪽의 엉뚱한 커밋을 짚고, 느슨한 판정은 다른 버그로 옮겨 간다.
- 가설은 예측을 먼저 적어야 지울 수 있고, 지운 가설도 기록해야 되풀이하지 않는다.
- 고침은 진단이 인과와 잘못을 둘 다 설명할 때 시작하고, 회귀 테스트는 고치기 전에 넣어 실패를 먼저 본다.
- 도구는 모르는 것에 따라 고른다 — 찍을 것을 알면 로그, 모르면 디버거, 다시 돌리면 달라지면 기록-재생, 서비스를 건너면 추적.

## 관련 주제·근거

- 선행
  - [03-version-control-and-git-internals](../03-version-control-and-git-internals/2-summary.md) — 커밋 DAG · 조상 관계
  - [testing/02-good-unit-tests](../../testing/02-good-unit-tests/2-summary.md) — 회귀 테스트가 갖출 것
  - [05-code-review](../05-code-review/2-summary.md) — 읽는 자리의 앞 주제
- 후속·연결
  - [06-ci-cd-pipelines](../06-ci-cd-pipelines/2-summary.md) — 회귀 테스트가 도는 곳 · 배치 실패의 이분
  - [19-practice-symptom-index](../19-practice-symptom-index/2-summary.md) — `bisect run` 종료 코드 규칙 · 첫 진단 명령
  - [software-design/13-refactoring](../../software-design/13-refactoring/2-summary.md) — 작은 커밋과 bisect
  - [testing/09-flaky-tests](../../testing/09-flaky-tests/2-summary.md) · [testing/20-test-symptom-index](../../testing/20-test-symptom-index/2-summary.md) — 불안정한 재현 · 오염자 이분
  - [testing/14-property-based-testing](../../testing/14-property-based-testing/2-summary.md) — 축소
  - [algorithm/06-binary-search](../../algorithm/06-binary-search/2-summary.md) — 경계 찾기
  - [reliability/20-performance-method-and-amdahl](../../reliability/20-performance-method-and-amdahl/2-summary.md) — 성능 문제의 가설 검증
  - [reliability/26-incident-response-and-postmortem](../../reliability/26-incident-response-and-postmortem/2-summary.md) — 완화가 먼저인 경우
  - [reliability/15-logging](../../reliability/15-logging/2-summary.md) · [reliability/17-distributed-tracing](../../reliability/17-distributed-tracing/2-summary.md) · [os/02-system-calls](../../os/02-system-calls/2-summary.md) — 로그 · 추적 · strace
- 문서·논문
  - Chris Jones, "Effective Troubleshooting", 『Site Reliability Engineering』 12장(Google) — 가설-연역 방법, Problem Report · Triage · Test and Treat, Negative Results, 사례(`merge_join`) <https://sre.google/sre-book/effective-troubleshooting/>
  - Andreas Zeller, 『The Debugging Book』 "Introduction to Debugging" — mistake · defect · fault · failure, scientific method, 진단의 두 조건, 고친 뒤의 숙제, rubber duck <https://www.debuggingbook.org/html/Intro_Debugging.html>
  - A. Zeller, R. Hildebrandt, "Simplifying and Isolating Failure-Inducing Input", IEEE Transactions on Software Engineering 28(2), 2002 — ddmin, 1-minimal, 명제 12 · 13, 896줄 HTML 사례 <https://www.st.cs.uni-saarland.de/papers/tse2002/tse2002.pdf>
  - git-bisect 문서(git-scm.com — 2.56.0 에서 마지막으로 바뀐 문서. `skip` · `run` · `--first-parent` 는 설치본 2.43.0 의 man 에도 같다) <https://git-scm.com/docs/git-bisect>
  - Christian Couder, "Fighting regressions with git bisect"(2009-11-08, git 문서 `git-bisect-lk2009`) — 최적 시험 지점, 건너뛴 커밋, 테스트와 bisect 의 작업 흐름 <https://git-scm.com/docs/git-bisect-lk2009>
  - Stack Overflow 도움말 "How to create a Minimal, Reproducible Example" <https://stackoverflow.com/help/minimal-reproducible-example>
  - MIT "The Missing Semester of Your CS Education" 2026 "Debugging and Profiling" — 출력문 · 디버거 · 기록-재생 · 시스템 콜 추적의 구분 <https://missing.csail.mit.edu/2026/debugging-profiling/>
  - rr 프로젝트 — 한 번 기록해 결정적으로 재생 <https://rr-project.org/>
- 실험 목록(일회용 저장소와 스크립트, git 2.43.0 · Node 20.19.6 · Linux, 2026-12-23)
  - A: 커밋 200개에서 `git bisect run` — 시험 7번, 범인 커밋의 diff
  - B: 불러오기가 실패하는 10커밋 구간(종료 코드 125) — 후보 11개로 끝남. 같은 구간을 종료 코드 1 로 답하면 `c131` 을 짚음
  - C: 절반만 실패하는 재현으로 bisect 20회 × 4번 — 커밋마다 1번(정답 4 ~ 7회) · 10번(정답 19 ~ 20회)
  - D ~ F: JavaScript 로 쓴 ddmin — 256줄에서 한 줄 원인(12번) · 두 줄 원인(92번) · 느슨한 판정(다른 결함으로 옮겨 감), 한 줄씩 빼기(256번)와 견줌
  - 회귀 테스트를 고치기 전 · 뒤에 `node --test` 로 돌림
  - 돌리지 않은 것: rr · strace · 디버거(문서의 설명을 옮겼다). 적용 2절의 `repro.sh` 는 예시다
