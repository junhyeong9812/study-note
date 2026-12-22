# cs/data-analysis — 학습 글 검증 기록

- 무엇을: `cs/data-analysis/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다.
- 어떻게: 사실은 1차 출처의 원문을 직접 받아 글자 그대로 대조했다(받은 원문 = `~/.cache/claude-worktrees/deploy-study-note/review/vf-src/data-analysis/`). 계산으로 확인되는 수치는 Python 3.12.3 으로 다시 계산했다.
- 고친 기준: 출처로 확인된 틀림 · 글 사이의 어긋남 · 뜻이 통하지 않는 문장 · 풀이 없는 용어만 고쳤다. 절의 제목 · 질문의 글과 번호 · 파일 이름은 그대로다. 구조에 관한 것은 제안으로 남겼다.

## 묶음 01 (2026-12-23 · 기준 `bc4f44b`)

이 다섯 주제에는 `4-study.md` 가 없다(주제마다 세 파일 + `metadata.md`). 그래서 힌트 누설 · 절 맞물림은 볼 것이 없었다.

묶음에 두루 쓴 출처(전부 2026-12-23 에 받음):

| 줄임 | 출처 |
|---|---|
| OS-1 | OpenIntro Statistics 공식 저장소 `OpenIntroStat/openintro-statistics` `ch_intro_to_data/TeX/ch_intro_to_data.tex`(`gh api` · 머리 커밋 `fee2509`) |
| OS-2 | 같은 저장소 `ch_summarizing_data/TeX/ch_summarizing_data.tex` |
| OS-5 | 같은 저장소 `ch_foundations_for_inf/TeX/ch_foundations_for_inf.tex` |
| PY | <https://docs.python.org/3.12/library/statistics.html> |
| PG-agg | <https://www.postgresql.org/docs/17/functions-aggregate.html> |
| PG-enum | <https://www.postgresql.org/docs/17/datatype-enum.html> |
| PROM | <https://prometheus.io/docs/practices/histograms/> |
| TD | <https://arxiv.org/abs/1902.04023> 초록 + PDF 본문 |
| HDR | <https://hdrhistogram.github.io/HdrHistogram/> |
| NIST | <https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm> |

실행하지 못한 것: Java 예(`ZipCode` · `sampled` · `quantileInclusive`)는 이 자리의 JDK 가 8 뿐이라 돌리지 못했다(예는 Java 21 의 `record` 를 쓴다). 글에 적힌 실행 기록(OpenJDK 21.0.12)은 그대로 뒀다. PostgreSQL 실험 출력도 다시 돌리지 않았다(Docker 를 쓰지 않는다) — 함수의 뜻만 문서로 대조했다.

### 01-data-types-and-measurement

본 것: `2-summary.md` 229줄 · `1-question.md` 17줄 · `3-answer.md` 60줄. 고친 것 없음.

대조해 맞은 것: 절 번호 1.2.2 "Types of variables" · "sensible to add, subtract, or take averages" · 지역번호 예 · 순서형을 명목형으로 다룬다는 문장(OS-1 393 ~ 440줄) · `median_low` 의 "ordinal (supports order operations) but not numeric" · `mode` 의 "discrete or nominal data"(PY) · 8.7.2 Ordering 과 "All standard comparison operators and related aggregate functions are supported for enums"(PG-enum) · `percentile_disc` · `mode()` 가 `anyelement` 를 받음(PG-agg) · Stevens 1946 의 서지와 "the restrictions have not been generally endorsed by statisticians"(글이 2차로 밝힌 Wikipedia "Level of measurement" 원문) · 코딩 셋의 평균과 중앙값 · 우편번호 평균 26473.2 · 켈빈 비 1.035(다시 계산).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:191 | 사실 | "서울 일부(`0`으로 시작하는 우편번호) 지역" — 서울의 다섯 자리 우편번호가 전부 `0` 으로 시작한다면 "서울 일부"가 아니라 "서울 등"이 맞다 | 우정사업본부의 번호 배정 문서를 열지 못했다 | 확인하지 못함 |
| `2-summary.md`:57 | 이해 | 사다리 그림의 "(+기하평균)"이 풀이 없이 나온다 — 그림 아래에 한 줄 풀이를 두는 안 | 그림 안의 낱말이고 본문 · 질문이 쓰지 않는다 | 제안 |

### 02-sampling-and-bias

본 것: `2-summary.md` 218줄 · `1-question.md` 18줄 · `3-answer.md` 57줄. 고친 것 없음.

대조해 맞은 것: 절 번호 1.3.1 · 1.3.3 · 1.3.4 · 1.3.5 · "if only 30% of the people randomly sampled for a survey actually respond" · 층화가 "especially useful when the cases in each stratum are very similar" · "a more complex task" · "would need to be extended"(OS-1 914 ~ 1166줄) · Mangel · Samaniego 의 JASA 79(386):259–267(글이 2차로 밝힌 Wikipedia "Survivorship bias" 원문) · 참 평균 8.99h 가 설정의 이론값(0.1 × 30e^0.18 + 0.9 × 5e^0.18 ≈ 8.98)과 맞음 · 98배 · 분산 비 (0.374/0.546)² ≈ 0.47 · 오류 100% · 정상 1% 보관에서 30% 가 보이면 실제는 약 0.43%("1% 미만").

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:38 · 84 · 174, `3-answer.md`:14 | 이해 | "무응답 편향 (응답 편향)" — 두 낱말을 같은 뜻으로 쓴다. 조사 방법론에서 응답 편향(response bias)은 흔히 답한 내용이 사실과 어긋나는 것을 가리킨다고 알고 있다. 용어 풀이에 "이 글에서는 같은 뜻으로 쓴다" 한 줄을 두는 안 | OpenIntro 1.3.3 은 non-response bias 만 정의한다(OS-1). response bias 의 정의를 실은 1차 출처는 열지 않았다 | 확인하지 못함 |
| `2-summary.md`:157 ~ 170 | 사실 | Java 예의 실행 기록(9,962명)은 salt 값이 글에 없어 다시 만들 수 없다 | 이 자리의 JDK 가 8 | 확인하지 못함 |

### 03-observational-vs-experimental

본 것: `2-summary.md` 189줄 · `1-question.md` 18줄 · `3-answer.md` 58줄.

대조해 맞은 것: 절 번호 1.2.5 · 1.3.4 · 1.4.1 · 1.4.2 · 교란 변수의 정의 "a variable that is correlated with both the explanatory and response variables" · 각주 "Also called a lurking variable, confounding factor, or a confounder" · 선크림 예 · "there is no guarantee that all confounding variables can be examined or measured" · 전향 · 후향 · 블록의 저위험/고위험 예 · 맹검 · 위약(OS-1 746 ~ 1394줄) · Deng · Lu · Litz 2017 의 제목과 "the delta method … provides the correct estimation of variance"(글이 단 PDF) · 설정에서 나오는 기대값(처치 28,000명 · heavy 비율 0.75 / 0.125 · 잔존 0.655 / 0.3625 · 실험 0.43 / 0.45)이 출력과 맞음.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:43 | 이해 | "위 식은 개념 그림이다." → "그림의 마지막 줄은 계산식이 아니라 개념을 적은 것이다." | 위에 있는 것은 식이 아니라 화살표 그림이고, 가리키는 것은 그 마지막 줄("관찰된 X–Y 연관 ← … 섞인 것")이다. "식은 그림이다"는 뜻이 통하지 않는다 | 고침 |
| `1-question.md`:6(질문 2) | 질문정답 | "어떤 두 경로의 합인지" — 정리 글과 정답은 "섞인 것"이라 쓰고 합이 아니라고 밝힌다. 질문의 "합"을 "섞인 것"으로 맞추는 안 | 질문이 틀렸다고까지 볼 수는 없어 손대지 않았다(질문의 글은 틀렸을 때만) | 제안 |

### 04-descriptive-statistics

본 것: `2-summary.md` 242줄(고친 뒤 243줄) · `1-question.md` 18줄 · `3-answer.md` 67줄.

대조해 맞은 것: 절 번호 2.1.2 ~ 2.1.6 · 2.2 · 수염의 1.5 × IQR · 이상치의 "numerically distant" · "robust statistics" · "typical loan size" 와 "1,000 loans"(OS-2 819 ~ 1087줄) · `exclusive` 의 `i / (m + 1)` · `inclusive` 의 `(i - 1) / (m - 1)` · "more extreme values than found in the samples" · `variance` 의 "Bessel's correction" 과 "representative (e.g. independent and identically distributed)"(PY) · `percentile_cont` 의 "interpolate between adjacent input items if needed" · `percentile_disc` 의 "the first value … whose position in the ordering equals or exceeds the specified fraction"(PG-agg) · s² 는 불편, s 는 "not an unbiased estimator of σ"(NIST) · 박스플롯의 1970 예비판 "schematic plot" 과 1977 정식 출판(글이 단 Wickham · Stryjewski PDF 원문) · 실험 출력의 수치 전부(평균 · 중앙값 · 표준편차 · 사분위 두 방법 · 울타리 0.125 / 47.125 — 다시 계산해 같음).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:67(새 줄) | 이해 | 66줄의 "불편 추정"이 풀이 없이 두 번 나온다 → 그 아래에 풀이 한 줄을 더함: "*불편 추정(unbiased estimate)*: 표본을 여러 번 뽑아 추정값을 평균 내면 참값과 같아지는 추정. 한쪽으로 치우치지 않는다는 뜻이다." | 글의 규칙 "용어는 처음 나오는 자리 바로 아래에서 푼다"(`cs/README.md` 3절). 낱말은 NIST 의 "unbiased estimator" | 고침 |
| `2-summary.md`:204(앞 203) | 문장 | "분위 근처에 값이 촘촘한 데이터는 크면 차이가 작아지지만 작은 그룹(세그먼트별)에서는 차이가 커진다." → "… 데이터는 표본이 크면 차이가 작아지지만, 표본이 작은 그룹(세그먼트별)에서는 차이가 커진다." | "데이터는 크면"의 주어가 빠져 무엇이 큰지 읽히지 않는다. 같은 내용의 05 정리 글 77줄("표본이 크면 정의 사이 차이가 줄어든다")에 맞췄다 | 고침 |
| `2-summary.md`:66 · 69 | 구조 | 66줄(n − 1 · 불편 추정 · NIST)과 69줄(로버스트 + 괄호 속 `exclusive` 의 예외)이 한 불릿에 여러 주장을 싣는다 — 불릿을 나누는 안 | 문장은 맞다. 나누면 줄이 여럿 바뀐다 | 제안 |

문장 다듬기: 1줄(위 표의 둘째 줄).

### 05-percentiles-and-latency-distributions

본 것: `2-summary.md` 302줄(고친 뒤 303줄) · `1-question.md` 18줄 · `3-answer.md` 71줄.

대조해 맞은 것: p90 셋(95 · 115.5 · 279.5) · 90% 가 0 인 1만 건의 p90(0 · 100 · 900) · 가중 평균 98.7 · avg 722.7 · σ ≈ 4.65 의 문턱(σ²/2 = 2.326σ) · `(γ−1)/(γ+1)` ≈ 0.99% · 0.99^100 ≈ 0.366 · SE ≈ 1%p(다시 계산) · 이론 p99 204.8(중앙값 20 · σ = 1 — `math/08` 5절의 실험 C 와 같은 설정) · 9.21 절과 표 9.62 "Ordered-Set Aggregate Functions"(PG-agg) · t-digest 초록의 "accuracy relative to max(q, 1−q) rather than absolute accuracy" · "combined with no loss in accuracy" · 본문 2.8 "Alternative scale functions" 의 묶음 크기 제한(k1 은 √(q(1−q)) · k2 는 q(1−q) · k3 는 min(q, 1−q) 에 비례)(TD) · "between 0 and 3,600,000,000,000 … 3 significant digits" · "no larger than 1/1,000th (or 0.1%) of any value" · 메모리와 기록 비용이 고정(HDR) · "you cannot aggregate quantiles" · classic 의 오차는 "limited by the width of the bucket the quantile is located in"(PROM) · SE 식이 5.1.3 "Central Limit Theorem" 에 있음(OS-5 462 ~ 478줄) · `reliability/16` 의 7.0s / 2.14s · `math/09` 4절.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:46 | 이해 | "100건이면 1건뿐이다(4절)." → "…(6절)." | 작은 표본의 p99 를 다루는 절은 "### 6. 작은 표본의 p99는 표본마다 달라진다"다. 4절은 버킷 해상도다. 같은 글 186줄은 같은 내용을 "(6절)"로 가리킨다 | 고침 |
| `2-summary.md`:226(새 줄) | 이해 | 225줄의 "native histogram"이 풀이 없이 나온다 → 그 아래에 풀이 한 줄을 더함: "*native histogram*: Prometheus의 히스토그램 가운데 하나. 경계를 직접 고르지 않고 해상도만 정하면 지수 간격 버킷이 만들어진다(Prometheus 문서)." | PROM: "you do not pick any bucket boundaries explicitly, but you configure a desired resolution. Buckets are created dynamically following an exponential bucketing schema" | 고침 |
| `3-answer.md`:35(정답 4) | 사실 | "(Prometheus 문서: 경계가 바뀌지 않았을 때만 집계 가능)" → "(Prometheus 문서: 경계를 미리 정해 두는 classic histogram은 경계가 바뀌지 않았을 때만 집계 가능)" | PROM 의 비교 표, Aggregation 줄: classic 은 "Ad-hoc with PromQL expression, provided there are no changes in bucket boundaries", native 는 "buckets are always compatible". 문서의 조건은 classic 에만 걸린다 | 고침 |
| `2-summary.md`:222 ~ 227 · `3-answer.md`:68 | 낡음 | 지금의 Prometheus 문서는 첫머리에서 "If you can, use native histograms and prefer them over both classic histograms and summaries"라고 권한다. 글은 "같은 경계의 히스토그램을 내보낸다 … 모르면 로그 간격(native histogram …)"으로 classic 을 먼저 든다 — 권하는 차례를 문서에 맞추는 안 | 글의 문장은 틀리지 않다(같은 경계의 classic 도 합쳐진다). 차례를 바꾸면 문단의 줄기가 바뀐다 | 제안 |
| `2-summary.md`:44 · 168 | 구조 | 두 불릿이 각각 네 문장에 괄호 풀이를 겹쳐 싣는다(평균이 p99 보다 커지는 조건 · 점근 분산) — 곁가지를 하위 불릿으로 내리는 안 | 사실은 맞다(위 대조). 문단을 나누는 일이라 손대지 않았다 | 제안 |

문장 다듬기: 0줄.

### 이 묶음에서 되풀이된 꼴

- 사실의 틀림은 찾지 못했다. 다섯 주제 모두 출처를 줄 단위로 밝혀 두었고 대조한 인용은 전부 원문과 맞았다.
- 나온 것은 (1) 글 안에서 절을 가리키는 번호가 어긋난 곳(05 의 "(4절)") (2) 풀이 없이 나온 용어(불편 추정 · native histogram) (3) 고쳐 쓰다 남은 낱말("위 식은 개념 그림이다")이다.
- 한 불릿에 주장을 여럿 싣고 괄호로 예외를 덧붙인 긴 불릿이 04 · 05 에 있다 — 틀리지는 않아 제안으로만 남겼다.
