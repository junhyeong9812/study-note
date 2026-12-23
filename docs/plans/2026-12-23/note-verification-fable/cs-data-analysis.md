# cs/data-analysis — 학습 글 검증 기록

- 무엇을: `cs/data-analysis/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다.
- 어떻게: 사실은 1차 출처의 원문을 직접 받아 글자 그대로 대조했다(받아 둔 원문은 저장소에 싣지 않았다). 계산으로 확인되는 수치는 Python 3.12.3 으로 다시 계산했다.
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

## 묶음 02 (2026-12-23 · 기준 `bc4f44b`)

이 다섯 주제에도 `4-study.md` 가 없다(주제마다 세 파일 + `metadata.md`).

묶음에 두루 쓴 출처(전부 2026-12-23 에 받음 · 원문은 저장소에 싣지 않았다):

| 줄임 | 출처 |
|---|---|
| OS-2 · OS-5 | 묶음 01 과 같은 파일(2장 · 5장) |
| OS-6 | 같은 저장소 `ch_inference_for_props/TeX/ch_inference_for_props.tex` |
| OS-7 | 같은 저장소 `ch_inference_for_means/TeX/ch_inference_for_means.tex` |
| OS-8 | 같은 저장소 `ch_regr_simple_linear/TeX/ch_regr_simple_linear.tex` |
| OS-t | 같은 저장소 `main.tex`(부록의 차례) · `extraTeX/tables/TeX/tTable.tex` |
| WK-7 · WK-9 | <https://clauswilke.com/dataviz/histograms-density-plots.html> · <https://clauswilke.com/dataviz/boxplots-violins.html> |
| PY · PY-r | <https://docs.python.org/3.12/library/statistics.html> · <https://docs.python.org/3.12/library/random.html> |
| PG-math | <https://www.postgresql.org/docs/17/functions-math.html> |
| TS-8 · TS-9 | <https://greenteapress.com/thinkstats2/html/thinkstats2009.html> · <https://greenteapress.com/thinkstats2/html/thinkstats2010.html> |
| ASA | <https://www.amstat.org/docs/default-source/amstat-documents/p-valuestatement.pdf> |
| HV | 글이 단 Hubert · Vandervieren 2008 의 PDF |
| GC | <http://www.stat.columbia.edu/~gelman/research/published/retropower_final.pdf> |
| DKL | <https://alexdeng.github.io/public/files/kdd2018-dm.pdf> |
| CR | Crossref API `api.crossref.org/works/<DOI>`(Efron 1979 · Wilson 1927 · Wasserstein · Lazar 2016 · Brown · Cai · DasGupta 2001 · Gelman · Carlin 2014) |

실행: 글에 코드나 설정이 다 적힌 실험은 Python 3.12.3 으로 다시 돌렸다. 같은 수가 나온 것 — 06 의 실험 전부(Anscombe 네 세트 · 쌍봉 지연의 히스토그램 두 폭 · 5수치 · 울타리 밖 1,953건 · 40ms 분리) · 09 의 실험 C(세 줄) · 실험 D(13.0 이상 10번) · 10 의 실험 A · B(시드 31 을 네 n 에 이어 쓰면 28.85 · 50.5 · 78.8 · 97.5%) · C · D(3,406건 · 26건 · +2.43%p · 17.2%). 코드가 글에 없는 시뮬레이션(07 의 A ~ E · 08 의 A · C · D · 09 의 A · B)은 같은 설정을 다른 난수로 돌려 표집 오차 안에서 맞는지만 봤다. Java · PostgreSQL 의 실행 기록은 다시 돌리지 못했다(JDK 8 뿐 · Docker 를 쓰지 않는다) — 읽어서 대조했다.

### 06-exploratory-data-analysis

본 것: `2-summary.md` 241줄 · `1-question.md` 19줄 · `3-answer.md` 63줄. 고친 것 없음.

대조해 맞은 것: 절 번호 2.1.1 ~ 2.1.7 · 2.2.6 "Comparing numerical data across groups" · 주석으로 남은 `%\section{Exploratory data analysis}` · 그 뒤의 "Case study: malaria vaccine"(OS-2 26 ~ 2166줄) · 7.1 의 "if the bin width is too small … overly peaky and visually busy … too large, then smaller features … may disappear" · "always explore multiple bin widths" · 기본 폭이 맞는다는 보장이 없다는 문장(WK-7) · 9.1 의 "invented by the statistician John Tukey in the early 1970s" · "violin plots will accurately represent bimodal data whereas a boxplot will not" · "verify that you have sufficiently many data points in each group"(WK-9) · `correlation` 의 "measures the strength and direction of a linear relationship" · `method='ranked'`(PY) · `width_bucket` 의 "inclusive lower bounds and exclusive upper bounds. Returns 0 for an input less than low, or count+1 for an input greater than or equal to high. If low > high, the behavior is mirror-reversed"(PG-math) · 8.3 "Types of outliers in linear regression" 과 "high leverage"(OS-8 1218 ~ 1292줄) · 로그정규 μ=0 · σ=1 의 "7.76% upper exceedance probability"(HV — 따로 계산해도 7.758%) · Tukey 1970 예비판과 1977(묶음 01 의 Wickham · Stryjewski 원문 참고문헌) · Anscombe 의 서지와 "4.125 ±0.003" · 0.816(Wikipedia "Anscombe's quartet" 원문) · `textHistogram` 의 실행 기록(손으로 따라가 0+ 2 · 10+ 1 · 80+ 1 · 120+ 1).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:17 · 35 · 61 | 구조 | "봉우리"가 17줄과 1절의 그림(35줄)에서 먼저 나오고 풀이는 2절(61줄)에 있다 — 풀이를 처음 나오는 17줄 아래로 옮기는 안 | 글의 규칙 "용어는 처음 나오는 자리 바로 아래에서 푼다". 17줄은 "봉우리 수"를 괄호 속 예로만 써서 읽는 데 막히지는 않는다. 풀이를 옮기면 두 절이 바뀐다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 제안 1 · 확인하지 못함 0.

### 07-sampling-distributions-and-clt

본 것: `2-summary.md` 258줄 · `1-question.md` 17줄 · `3-answer.md` 58줄.

대조해 맞은 것: 절 번호 5.1.3 "Central Limit Theorem" · 5.1.5 "More details regarding the Central Limit Theorem" · 성공 · 실패 조건 · 독립 확인법("random assignment" · "simple random sample") · "When the sample exceeds 10% of the population size, the methods we discuss tend to overestimate the sampling error slightly"(OS-5 462 ~ 566줄) · 7.1.1 · 7.1.2 와 n < 30 "no clear outliers" / n ≥ 30 "no particularly extreme outliers"(OS-7 48 ~ 221줄) · 8.3 "Sampling distributions" 의 "as sample size increases, standard error gets smaller; standard deviation does not" · "confidence intervals and standard errors only quantify sampling error"(TS-8) · Efron 의 Annals of Statistics 7(1) 1–26, 1979(CR) · `binomialvariate` 의 "Added in version 3.12" · "statistical bootstrapping" 예(PY-r) · 왜도 0 의 반례(−3 · −1 · 2 에 확률 0.1 · 0.5 · 0.4 — 평균 0 · 셋째 중심 적률 0) · SE 0.42%p · √2 × 0.42 ≈ 0.6%p · 이론 왜도 2/√n · `math/08` 3절 · `math/09` 4절 · 5절 · 적용 절의 코드(`bootstrap_se` 가 돈다 · `se_proportion(520, 5000)` ≈ 0.0043).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:81 | 이해 | "([math/09] 4절, 실험 C)" → "([math/09] 4절 · 이 글 4절의 실험 C)" | `math/09` 에도 "실험 C"(Zipf 접근)가 있어, 앞의 꼴은 그 실험을 가리키는 것으로 읽힌다. 분산이 무한한 파레토를 돌린 것은 이 글 4절의 실험 C 다 | 고침 |
| `2-summary.md`:47 | 문장 | "… 독립으로 뽑은 관측일 때 식(OpenIntro 7.1.1, 5.1.3)." → "… 독립으로 뽑은 관측이면 아래 표의 식을 쓴다(OpenIntro 7.1.1, 5.1.3)." | 서술어가 없는 문장이고 "식"이 무엇을 가리키는지(바로 아래의 표) 적혀 있지 않았다 | 고침 |
| `2-summary.md`:224 | 이해 | "상한 절사(winsorizing)"가 풀이 없이 나온다. 121줄의 "절사 평균"(끝의 값을 버림)과 낱말이 겹쳐 같은 처리로 읽힌다 — 224줄 아래에 풀이 한 줄을 두는 안 | winsorizing 의 정의를 실은 1차 출처를 열지 않았다 | 제안 |
| `2-summary.md`:60 ~ 130 · 153 | 사실 | 실험 A ~ E 의 수치를 글자 그대로 다시 만들지 못했다(코드가 글에 없다) | 같은 설정을 다른 난수로 돌린 값은 표집 오차 안에서 맞았다 — 정규 n=10 91.7% · 로그정규 66 · 78 · 85 · 92% · 놓친 쪽이 거의 다 위 · 지수의 표준편차 1.003 · 0.445 · 0.183 과 왜도 2.01 · 0.88 · 0.42 · 파레토 n=10000 의 2.76 ~ 2.94 ~ 3.47 | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 둘째 줄).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 제안 1 · 확인하지 못함 1.

### 08-confidence-intervals

본 것: `2-summary.md` 256줄 · `1-question.md` 18줄 · `3-answer.md` 59줄.

대조해 맞은 것: 절 번호 5.2.2 "Constructing a 95% confidence interval" · 5.2.3 · 5.2.5 "Interpreting confidence intervals" · 그림 5.6(25개 가운데 24개 — "24 of the resulting confidence intervals contain") · "Making a probability interpretation is a common error" · "A confidence interval says nothing about individual observations or point estimates" · "only apply to sampling error, not to bias"(OS-5 956 ~ 1470줄) · 7.1.3 "Introducing the t-distribution"(OS-7) · 부록의 t 표 df 4 2.78 · df 9 2.26 · df 29 2.05(OS-t) · 8.3 의 "People often think that there is a 90% probability that the actual parameter, µ, falls in the 90% confidence interval. Sadly, that is not true"(TS-8) · 평균의 90% 부트스트랩 구간 예(PY-r) · Wilson 의 JASA 22(158) 209–212, 1927 · Brown · Cai · DasGupta 의 Statistical Science 16(2) 와 초록 "we recommend the Wilson interval or the equal-tailed Jeffreys prior interval for small n"(CR) · 다시 계산한 것 — z* 1.645 · 1.96 · 2.576 · Wald [4.1%, 15.9%] · [9.8%, 10.2%] · A · B 의 구간과 SE 2.03 / 1.44%p · 차이의 구간 [0.68, 6.32]%p · `z²/(n+z²)`. 실험 B 의 포함률은 이항 확률을 정확히 더한 값(Wald 63.5 · 92.8 · 87.9 · 94.9% · Wilson 92.2 · 96.4 · 97.0 · 95.5%)과 0.4%p 안에서 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:27 | 문장 | "100일 중 몇 일은" → "100일 중 며칠은" | 맞춤법("며칠"이 바른 표기다). 뜻은 그대로다 | 고침 |
| `2-summary.md`:100 · 175 · `3-answer.md`:39 | 사실 | 0건/50건의 Wilson 위끝 "0.0714" — 글에 실린 `wilson(0, 50)`(z 를 `inv_cdf` 로 구함)을 돌리면 0.07135 가 나와 넷째 자리에서 0.0713 이다. 0.0714 는 z = 1.96 으로 계산한 값(3.8416/53.8416 = 0.071350)이다. 코드 주석을 `0.0713` 으로 맞추거나 "z = 1.96 일 때"를 밝히는 안 | 글의 수는 실험 E 의 기록이고 두 값 모두 "약 7.1%"로 같다. 기록을 지어 고치지 않았다 | 제안 |
| `2-summary.md`:50 ~ 71 · 85 · 112 | 사실 | 실험 A(시드 11) · C(시드 13) · D(시드 14)의 수치를 글자 그대로 다시 만들지 못했다(코드가 글에 없다) | 값은 이론과 맞는다 — n=5 의 z 구간 포함률은 t 분포로 계산해 87.8% · 포함 개수는 이항(100, 0.95)의 평균 95 근처 | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 첫 줄).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 제안 1 · 확인하지 못함 1.

### 09-hypothesis-testing

본 것: `2-summary.md` 246줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

대조해 맞은 것: 절 번호 5.3.1 ~ 5.3.7 의 제목 · 법정 예 · "if we reduce how often we make one type of error, we generally make more of the other type" · p값의 정의 "the probability of observing data at least as favorable to the alternative hypothesis as our current data set, if the null hypothesis were true" · "do not have sufficient evidence to reject" · "the Type 2 Error can be reduced while not affecting the Type 1 Error rate" · "increases viewership of a TV show by 0.001%"(OS-5 1574 ~ 2765줄) · 6.2.3 의 "pooled proportion to check the success-failure condition"(OS-6 867 ~ 985줄) · 여섯 원칙의 차례와 날짜 March 7, 2016(ASA) · 성명 본문의 The American Statistician 70(2) 129–133(CR) · 9.9 "Errors" 의 "if the threshold is 5%, the false positive rate is 5%" · 9.10 "Power" 의 "a negative hypothesis test does not imply that there is no difference" · 9.11 "Replication" · 순열로 귀무 분포를 만드는 예(TS-9) · drug 9명 · placebo 10명의 순열 검정 예(PY-r) · 실험 C 세 줄 · 정규 근사 검정력 37.1% · 몬테카를로 SE 0.8%p(다시 계산).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:105 · `3-answer.md`:16 | 사실 | "p값은 연구 가설이 참일 확률도" → "p값은 살펴보는 가설이 참일 확률도"(두 곳) | ASA: "P-values do not measure the probability that the studied hypothesis is true". "the studied hypothesis" 는 살펴보는 가설이고 귀무가설도 든다. "연구 가설"은 흔히 대립가설(research hypothesis)을 가리키는 말이라 원문보다 좁다 — 바로 아래 111줄이 이 원칙으로 "귀무가설이 참일 확률이 3%"를 부정하므로 좁은 뜻으로는 앞뒤가 맞지 않는다 | 고침 |
| `2-summary.md`:9 | 이해 | 그림의 "← 확실히 있지만 아주 작은 차이" — p ≈ 0.02 하나를 "확실히 있다"고 읽는 것은 이 글의 3절(차이가 없어도 20번에 1번은 유의)과 어긋난다. "유의하지만 아주 작은 차이"로 바꾸는 안 | 그림 안의 문장이고 뜻이 달라지는 고침이다 | 제안 |
| `2-summary.md`:139 · `3-answer.md`:68 | 사실 | 강한 귀무가설 · 약한 귀무가설의 근거 "Stark, Berkeley Stat 240 노트 3장" | 글에 주소가 없고, 짐작한 주소(stat.berkeley.edu 의 Stark 강의 자리 · Internet Archive)는 404 였다. 근거 목록에도 이 출처가 없다 | 확인하지 못함 |
| `2-summary.md`:67 ~ 98 · `3-answer.md`:31 | 사실 | 실험 A(시드 21) · B(시드 22)의 칸별 수(338 ~ 435 · 2016 · 104)를 글자 그대로 다시 만들지 못했다 | 같은 설정을 다시 돌린 값은 p < 0.05 비율 4.9% · 37.0% 로 맞았다. 0.9 ~ 1.0 칸의 기대 비율은 이산이라 약 9.3%(전환 수의 차가 −3 ~ 3 일 확률)로 10% 보다 작다 — 글의 풀이와 맞는다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 제안 1 · 확인하지 못함 2.

### 10-power-and-sample-size

본 것: `2-summary.md` 233줄 · `1-question.md` 18줄 · `3-answer.md` 70줄(고친 뒤 73줄).

대조해 맞은 것: 절 번호 7.4.2 "Computing the power for a 2-sample test" · 7.4.3 "Determining a proper sample size" · "the minimum effect size of interest" · 0.42 · 97.7% · "This is a very bad situation to be in" · "ethically questionable" · "the power is around 80%, and sometimes 90%" · `0.84 × SE + 1.96 × SE = 2.8 × SE` · 250.88 · "roughly 30 or smaller … rework the calculations … a little larger" · 38번째 예 · 연습의 답 `1.28 × SE + 2.58 × SE = 3.86 × SE`(OS-7 2062 ~ 2516줄) · 6.2.1 의 성공 · 실패 조건(OS-6) · 9.10 의 "a power of 80% is considered acceptable"(TS-9) · Gelman · Carlin 의 Perspectives on Psychological Science 9(6) 641–651 과 초록의 Type S · Type M · "exaggeration ratio"(GC · CR) · Deng · Knoblich · Lu 의 제목과 KDD 2018(DKL) · `testing/19` 의 "그룹당 200건이면 약 4분의 1" · `07` 실험 E 의 1.45배 · 다시 계산한 것 — 14,749 · 57,760 · 356,332 · 1,419,070 과 기간 · 14,731 · 14,751 · 2.802 · 3.857 · 1.34배 · 15.7 · 반대쪽 기각역 0.0001.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:24(정답 2) | 사실 | "반대쪽 기각역(…)은 무시할 만큼 작아 뺀 근사다(OpenIntro 7.4.2)." → "반대쪽 기각역(…)은 뺀 근사다. OpenIntro 7.4.2는 진짜 효과와 반대 방향으로 기각하는 것은 쓸모가 없다는 이유로 일부러 뺀다. 혈압 예제에서는 그 넓이도 약 0.0001로 작다(계산)." | OS-7 2282 ~ 2288줄: "we ignored the upper rejection region … The reasoning? There wouldn't be any value in rejecting the null hypothesis and concluding there was an increase when in fact there was a decrease." 교재가 든 까닭은 넓이가 작아서가 아니다. 정리 글 46줄("일부러 무시한다 … 약 0.0001, 계산")과도 맞췄다 | 고침 |
| `3-answer.md`:46 ~ 47(정답 6) | 질문정답 | 표 앞에 두 줄을 더함: "네 가지: ① 효과 δ가 크다 ② SE를 줄인다(표본 n을 늘리거나 개별 값의 분산 σ²를 줄인다) ③ α를 키운다 ④ 단측 검정." · "아래 표는 설계로 바꿀 수 있는 ② ~ ④의 대가다(②는 두 줄로 나눴다). ①은 표 아래에 적었다." | 질문 6 은 "조절 수단 네 가지"를 묻는다. 정리 글 49 ~ 53줄의 넷은 δ · SE · α · 단측인데, 정답의 표는 n · σ² · α · 단측의 넷을 실어 정리 글대로 답한 사람이 틀린 것으로 읽힌다 | 고침 |
| `2-summary.md`:134 | 이해 | "… 넣을 수도 있다(Deng·Knoblich·Lu, KDD 2018)(Think Stats 2판 9.10도 재표집 시뮬레이션으로 검정력을 구한다)." → Think Stats 의 괄호를 앞 문장("… 검정력은 이렇게 잰다") 끝으로 옮김 | Think Stats 9.10 은 시뮬레이션으로 검정력을 구하는 절이고 델타 방법을 다루지 않는다(TS-9). 괄호가 델타 방법 문장에 붙어 그 근거로 읽혔다 | 고침 |
| `2-summary.md`:69 · 226 | 사실 | Kohavi 외 2020 의 표본 크기 경험식(`16σ²/δ²`) | 책을 열지 못했다. 글도 `[?]` 로 표시해 두었다. 식 자체는 `2·(1.96+0.84)²` ≈ 15.7 로 계산이 맞다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 제안 0 · 확인하지 못함 1.

### 이 묶음에서 되풀이된 꼴

- 교재 인용의 절 번호와 따옴표는 이번에도 전부 맞았다. 어긋난 것은 (1) 외부 문서를 옮긴 한 줄이 원문보다 좁은 곳(09 의 "연구 가설") (2) 교재가 든 까닭을 다르게 적은 곳(10 정답 2) (3) 정리 글과 정답이 "네 가지"를 다르게 센 곳(10 정답 6)이다.
- 가리킴말: "실험 C"처럼 글자가 같은 이름이 다른 영역의 글에도 있으면, 다른 글의 링크 바로 뒤에 붙은 가리킴이 그 글의 것으로 읽힌다(07).
- 시드만 적히고 코드가 없는 시뮬레이션은 글자 그대로 다시 만들 수 없다. 코드가 글에 다 있는 것(06 · 09 의 D · 10 의 B · D)은 같은 수가 나왔다.

### 다음 묶음이 알아야 할 것

- `26-bayesian-thinking` 의 `3-answer.md`:56 과 `2-summary.md`:137 근처에도 ASA 원칙 2 를 "연구 가설"로 옮긴 문장이 있다 — 그 묶음에서 원문("the studied hypothesis")과 대조해 본다.
- `23-time-series-basics` 의 `2-summary.md`:250 에 "몇 일"이 있다("며칠").
- OpenIntro 의 6장 · 7장 · 8장 원문과 Think Stats 8장 · 9장 · Python `random` 문서 · ASA 성명은 받아 두었다(저장소에 싣지 않았다).
- 검사 넷 가운데 `scripts/sync/tests` 가 한 번 실패 1 로 나왔다가 이어서 세 번은 통과했다(다른 작업이 나란히 돌 때의 흔들림으로 보인다 — 글과는 무관).
