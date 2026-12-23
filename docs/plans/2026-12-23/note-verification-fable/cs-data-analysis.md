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

## 묶음 03 (2026-12-23 · 기준 `bc4f44b`)

이 다섯 주제에도 `4-study.md` 가 없다(주제마다 세 파일 + `metadata.md`).

묶음에 두루 쓴 출처(전부 2026-12-23 에 받음 · 원문은 저장소에 싣지 않았다):

| 줄임 | 출처 |
|---|---|
| OS-pdf | OpenIntro Statistics 4판의 PDF(화면 낭독기용 판) — <https://www.openintro.org/book/os/> 의 `os4_for_screen_reader` 내려받기. 절 번호와 예제 번호를 PDF 의 것으로 대조했다 |
| OS-7 | 묶음 02 와 같은 파일(7장의 TeX) |
| BH | <https://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_hochberg1995.pdf>(스캔 사본 — 글자가 뽑히지 않아 290 ~ 293쪽을 그림으로 읽었다) |
| BY | <https://www.math.tau.ac.il/~ybenja/MyPapers/benjamini_yekutieli_ANNSTAT2001.pdf> |
| IO | <https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.0020124> 의 원고 XML(`article/file?…&type=manuscript`) |
| ASA | 묶음 02 와 같은 파일 |
| PR-1 · PR-toc | <https://bayes.cs.ucla.edu/PRIMER/primer-ch1.pdf> · <https://bayes.cs.ucla.edu/PRIMER/primer-toc.pdf> |
| FB | <https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf> |
| DKL | 묶음 02 와 같은 파일(Deng · Knoblich · Lu, KDD 2018) |
| JO | <https://arxiv.org/abs/1512.04922>(초록) |
| KTX | <https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/D97B26382EB0EB2DC2019A7A7B518F59> 의 차례(1쪽 · `?pageNum=2`) |
| K09 | <https://ai.stanford.edu/~ronnyk/2009controlledExperimentsOnTheWebSurvey.pdf>(Kohavi 외 2009 — 글이 단 출처는 아니고 14 의 낱말 둘을 대조하려고 열었다) |
| PY | 묶음 01 과 같은 파일 |
| PG-agg · PG-te · PG-se · PG-tw · PG-fw | PostgreSQL 17 문서의 `functions-aggregate` · `queries-table-expressions` · `sql-expressions` · `tutorial-window` · `functions-window` |
| CR | Crossref API(Baba · Sibuya 2005 · Hernán · Robins 2006 · Gelman · Stern 2006) |

실행: 글에 코드나 설정이 적힌 실험은 Python 3.12.3 으로 다시 돌렸다. **글자 그대로 같은 수가 나온 것** — 11 의 실험 A(시드 20261008 — 0.630 · 1.00 · 개수 분포 일곱 칸) · 실험 C(시드 44 — 0.8915) · 실험 E(시드 5 — 여덟 수 전부) · PPV 표 · 적용 2절의 `bonferroni` · `bh`(2 · 3 · 4개) / 12 의 실험 B(시드 12 — 표본 수와 비율 여섯 칸 전부) · 실험 E 의 y = x²(0.000 · 0.000) · 표준화 83.3 / 77.9% / 13 의 실험 B(시드 13 — 기울기 0.808062 · 절편 19.955791 · 거꾸로 적합 1.0896) · 실험 C(0.474 · 0.572 · h 0.482 · −126.1 · 0.802 · −239.2 · 0.550) · 실험 D(R² 0.950 · 2.30 · 2.83 · 3.10 · 3.23) · 실험 E(같은 난수에 이어서 — 0.937 · +4.8 · −4.2 · −5.8 · +5.2) · 실험 A 의 계산 / 14 의 해시 실험 전부(Java 의 부호 있는 `floorMod` 를 Python 으로 옮김 — 50012 : 49988 · 49503 · 24661 · 19258 · 4259 · 50087 : 49913 · 49597 · 24712 · 15002 · 7496 · salt 여덟 쌍 두 줄 · 칸 차이 1789 / 8211 각 15000) · 표본 크기 셋 / 15 의 SRM 표 일곱 줄 · `srm(50_800, 49_200)` · 봇 필터 실험(시드 2019 — 세 줄 전부) · SQL 출력의 p값(전체 · 일별 · 구간별을 수로 다시 계산). 코드가 다 적히지 않은 시뮬레이션(11 의 실험 B · 14 의 단위 불일치 · 검정력 · 15 의 엿보기)은 같은 설정을 다시 돌려 표집 오차 안에서 맞는지만 봤다. Java · PostgreSQL 의 실행 기록은 다시 돌리지 못했다(JDK 8 뿐 · Docker 를 쓰지 않는다) — 읽어서 대조했다.

### 11-multiple-comparisons

본 것: `2-summary.md` 354줄 · `1-question.md` 18줄 · `3-answer.md` 66줄. 고친 것 없음.

대조해 맞은 것: 1 − 0.95^m 표의 여섯 칸 · 1 − (5/6)^20 ≈ 0.97 · n = 10 단측 정확 이항의 0.0107(11/1024) · 190쌍 · 1 − 0.9975^20 = 0.0488 과 표준오차 0.0015 · 3σ 양쪽 꼬리 0.0027 과 1500 × 0.0027 ≈ 4.0(다시 계산) · 7.5.6 "Multiple comparisons and controlling Type 1 Error rate" · 예제 7.44 의 "This is called data snooping or data fishing" · 상자의 "α* = α/K … K = k(k−1)/2"(OS-pdf · OS-7 2835 ~ 3300줄) · BH 의 표 1(U · V · T · S · m0 · m − R · R) · 2절의 "Testing individually each hypothesis at level α/m guarantees that P(V ≥ 1) ≤ α" · 2.1절의 "We define Q = 0 when V + S = 0" · 성질 (a) "If all null hypotheses are true, the FDR is equivalent to the FWER" · (b) "When m0 < m, the FDR is smaller than or equal to the FWER … a gain in power may be expected" · 3.1절의 절차 (1) "let k be the largest i for which P(i) ≤ (i/m)q*" · 정리 1 "For independent test statistics and for any configuration of false null hypotheses" · 보조정리의 E(Q) ≤ (m0/m)q* ≤ q* · 비고 "the independence of the test statistics corresponding to the false null hypotheses is not needed"(BH 290 ~ 293쪽) · 정리 1.2 "PRDS on the subset of test statistics corresponding to true null hypotheses … controls the FDR at level less than or equal to (m0/m)q" · 정리 1.3 의 q/Σ(1/i)(BY 205 ~ 226줄) · PPV = (1 − β)R/(R − βR + α) · 따름정리 1 · 3 · 4 의 문장 · 편향 u 와 여러 팀의 식이 따로 있다는 것(IO) · "practices called by such names as 'p-hacking' and 'data dredging' that emphasize the search for small p-values"(ASA) · `binomialvariate` 3.12 · PostgreSQL 17 의 3.5 "Window Functions" · 9.22 "Window Functions"(PG-tw · PG-fw) · SQL 출력의 판정 열(임계선 · 2 · 3 · 4개).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:220 · 344 ~ 351 · `3-answer.md`:55 | 구조 | "Gelman·Stern 2006"이 증상 표와 정답 8 에 나오는데 문헌 목록에 없다 — 목록에 한 줄을 더하는 안: Gelman, Stern (2006) "The Difference Between 'Significant' and 'Not Significant' is not Itself Statistically Significant", The American Statistician 60(4):328–331 | CR(DOI 10.1198/000313006x152649). 서지만 확인했고 본문은 열지 않았다 | 제안 |
| `2-summary.md`:159 | 구조 | 그림 안의 "순위가 낮을수록 문턱이 느슨해진다" — "순위가 낮다"가 k 가 작다는 뜻으로도 읽힌다. "뒤 순위일수록(k 가 클수록)"으로 바꾸는 안 | 문턱 (k/m)·q 는 k 가 클수록 커진다. 그림 안의 글이라 바로 고치지 않았다 | 제안 |
| `2-summary.md`:166 ~ 181 · 264 ~ 282 | 사실 | 실험 B(시드 7)와 SQL 실험(시드 77)의 수를 글자 그대로 다시 만들지 못했다(효과를 넣는 코드가 글에 없고 PostgreSQL 을 돌리지 못한다) | 표 안의 셈은 맞는다 — 검정력 4.72/5 · 3.46/5 · 4.21/5 = 0.94 · 0.69 · 0.84 · 상한 (15/20)·0.05 = 0.0375 · SQL 출력의 판정 열 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 제안 2 · 확인하지 못함 1.

### 12-correlation-vs-causation

본 것: `2-summary.md` 294줄 · `1-question.md` 18줄 · `3-answer.md` 66줄.

대조해 맞은 것: 1.2절 "Simpson's Paradox" · 표 1.1 의 여섯 칸(81/87 · 234/270 · 192/263 · 55/80 · 273/350 · 289/350) · 표 1.2 의 "numerically identical to Table 1.1, with the exception of the column labels, which have been switched" · "we would only see the drug's toxic effect" · "the correct result lies in the segregated data for the former and the aggregate data for the latter" · "None of the information that allowed us to make a treatment decision … was found in the data" · 운동 – 콜레스테롤 예(PR-1 75 ~ 262줄) · 차례의 2.3 "Colliders" · 3.3 "The Backdoor Criterion"(PR-toc) · 1.2.5 의 상자 "In general, association does not imply causation, and causation can only be inferred from a randomized experiment" · 1.3.4 의 "a variable that is correlated with both the explanatory and response variables" · 8.1.4 의 "describes the strength of the linear relationship" · 각주의 식 · "Nonlinear trends, even when strong, sometimes produce correlations that do not reflect the strength of the relationship"(OS-pdf) · `correlation` 의 "Added in version 3.10" · "Changed in version 3.12: Added support for Spearman's rank correlation coefficient" · "Ties are averaged"(PY) · 7.2.4 "GROUPING SETS, CUBE, and ROLLUP" · 4.2.7 "Aggregate Expressions"(PG-te · PG-se) · 가중 평균의 셈 · 2/√10 ≈ 0.632 · 층의 크기(5000 × P(|Z| < 0.1) ≈ 398 — 글의 411) · 차이의 표준오차 약 0.1%p · SQL 출력의 전체 행과 표준화 값(기기별 값과 표본 수로 다시 계산해 4.45 · 6.94 · 5.94 · 5.46 ~ 5.47) · `03` 의 장애 시나리오 3(처치 후 변수로 "통제").

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:14(정답 1) | 질문정답 | "데이터에는 화살표가 없으므로 셋 이상이 같은 숫자를 낼 수 있다." → "… 다섯 갈래 어느 것이든 같은 숫자를 낼 수 있다." | 정리 글 71줄 "데이터는 ①~⑤ 어느 것이든 같은 상관을 낼 수 있다" · 핵심 문장 "같은 상관을 인과·역인과·교란·선택·우연이 모두 만들 수 있다". "셋 이상"은 정리 글에 없는 수이고 무엇을 세는지 읽히지 않는다 | 고침 |
| `2-summary.md`:86 · 287 ~ 291 · `3-answer.md`:53 | 구조 | "Baba·Sibuya 2005"(정리 글) · "Hernán·Robins 2006"(정답 7)이 문헌 목록에 없다 — 두 줄을 더하는 안: Baba, Sibuya (2005) "Equivalence of Partial and Conditional Correlation Coefficients", Journal of the Japan Statistical Society 35(1):1–19 · Hernán, Robins (2006) "Estimating causal effects from epidemiological data", Journal of Epidemiology and Community Health 60(7):578–586 | CR(DOI 10.14490/jjss.35.1 · 10.1136/jech.2004.029496) | 제안 |
| `3-answer.md`:53(정답 7) · `2-summary.md`:220 | 구조 | 정답 7 의 전제 가운데 "각 기기에 두 화면 사용자가 모두 있어야 한다(양성 조건)"는 정리 글에 없다. 정리 글 220줄 아래에 한 줄을 두는 안 | 정리 글은 "잰 변수만 맞춘다 · 재지 않은 교란이 남으면 틀린다"까지만 적는다. 정답의 중심 답은 정리 글에 있어 질문은 풀 수 있다 | 제안 |
| `2-summary.md`:86 · `3-answer.md`:53 | 사실 | 편상관과 조건부 상관이 일반적으로 다를 수 있다는 문장 · 양성 조건의 출처 | 두 논문은 서지만 확인했고(CR) 본문은 열지 못했다 | 확인하지 못함 |
| `2-summary.md`:50 ~ 52 · 78 ~ 81 · 145 · 202 ~ 217 | 사실 | 실험 E 의 30쌍(시드 9) · 실험 D(시드 3) · 실험 C · SQL 실험의 수를 글자 그대로 다시 만들지 못했다(코드가 글에 없다 · PostgreSQL 을 돌리지 못한다) | 이론값과 맞는다 — 0.635 대 0.632 · +0.63%p 대 +0.5%p ± 0.1%p. SQL 출력은 행끼리의 셈이 맞는다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 제안 2 · 확인하지 못함 2.

### 13-linear-regression

본 것: `2-summary.md` 358줄 · `1-question.md` 18줄 · `3-answer.md` 62줄.

대조해 맞은 것: 절 번호 8.1.3 "Residuals" · 8.1.4 · 8.2.2 "An objective measure for finding the best line" · 8.2.3 "Conditions for the least squares line" · 8.2.4 "Finding the least squares line" · 8.2.6 "Extrapolation is treacherous" · 8.2.7 "Using R² to describe the strength of a fit" · "we are making an unreliable bet that the approximate linear relationship will be valid in places where it has not been analyzed" · 예제 8.14 의 `24,319 − 0.0431 × 1,000,000 = −18,781` · "s²aid ≈ 29.8 million … s²RES ≈ 22.4 million" · 회귀 출력의 `(Intercept) 24319.3` · `family income −0.0431 0.0108 −3.98 0.0002` · `−0.0431 ± 2.01 × 0.0108 → (−0.0648, −0.0214)` · 8.3 의 "Points that fall horizontally away from the center of the cloud tend to pull harder on the line, so we call them points with high leverage" · "had we fitted the line without it, the influential point would have been unusually far from the least squares line" · "Don't do this without a very good reason. Models that ignore exceptional (and interesting) cases often perform poorly" · 8.4.2 의 "we must still verify conditions are met"(OS-pdf 18864 ~ 19890줄 — 책이 요약 통계로 구한 절편은 24,327 이고 정답 2 의 "반올림한 −0.0431을 넣으면 24,327"과 같다) · 표 9.61 "Aggregate Functions for Statistics" · `regr_slope ( Y, X )` · "Where the description mentions N, it means the number of input rows for which all the input expressions are non-null" · "Aggregate functions that support Partial Mode are eligible to participate in various optimizations, such as parallel aggregation"(PG-agg) · `linear_regression` 의 "Added in version 3.10" · "Changed in version 3.11: Added support for proportional"(PY) · 레버리지의 합 2 · 2/201 ≈ 0.0100 · r²/b1 = 1.0896 · 1/b1 = 1.2375 · 신뢰구간 (0.7663, 0.8498) · `se_slope` 의 식(SSE = Syy − b1²·Sxx).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:211 | 문장 | "잰 구간 안에서도 R² 0.950이다. 그런데 …" → "잰 구간 안에서는 R²가 0.950으로 높다. 그런데 …" | "안에서도"가 뒤의 "그런데 … 과소 예측한다"와 맞서지 않아 문장이 걸렸다. 수와 뜻은 그대로다 | 고침 |
| `2-summary.md`:234 | 문장 | "b0 24328 vs 책 24319는 반올림된 요약 통계(…)를, t −3.99 vs −3.98은 반올림된 기울기·표준오차(…)를 나눴기 때문이다" → 두 문장으로 나눔: "b0가 24328로 책의 24319와 다른 것은 반올림된 요약 통계(…)로 계산했기 때문이다. t가 −3.99로 책의 −3.98과 다른 것은 반올림된 기울기·표준오차(…)를 나눴기 때문이다" | 서술어 "나눴기"가 앞 절(절편)에도 걸려 "요약 통계를 나눴다"로 읽혔다. 절편은 나눗셈이 아니다(ȳ − b1·x̄) | 고침 |

문장 다듬기: 2줄(위 표의 두 줄).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 제안 0 · 확인하지 못함 0.

### 14-ab-testing-design

본 것: `2-summary.md` 357줄 · `1-question.md` 18줄 · `3-answer.md` 67줄(고친 뒤 69줄).

대조해 맞은 것: 1.4.1 "Principles of experimental design" 의 Controlling · Randomization · Replication · Blocking(OS-pdf) · 5.1 의 세 요구("equally likely to see each variant" · "repeat assignments of a single end user must be consistent" · "there must be no correlation between experiments") · "For 365 different seeds, you only need around 23 experiments to have a 50% chance of at least one pair of experiments sharing a seed" · 배타적 배정("no user should be exposed to both experiments at the same time … a separate population for each experiment or by running experiments in different time frames")(FB 425 ~ 497줄) · 3.1 의 "it cannot be more granular than the analysis unit, otherwise the analysis unit would contain observations under both treatment and control" · 식 (6) · 식 (5)의 ρ = τ²/(σ² + τ²) · 3.3 의 "the naive method under-estimates the true variance"(DKL 583 ~ 805줄) · 7.4.3 의 80% · 90%(묶음 02 에서 대조) · 장 제목 2 · 3 · 7 · 14 · 15 · 23(KTX) · 신규성 효과와 초두 효과의 뜻 · 신규 사용자만 따로 보는 확인법("Primacy and newness effects … compute the OEC only for new users")(K09) · P mod 10,000 = 8,211 · 1 − 2 × 0.1789 = 64.22% · 50,000 ± 158 · −3.1 · −2.5 표준편차와 p ≈ 0.0017 · 0.011 · 여덟 쌍 가운데 일곱이 2 표준편차 밖 · 표본 오차 ±0.04 · ±1%p · 6.2일 · `27-ab-assign` 의 규칙 1.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:59 | 사실 | 그림의 "칸 3,721" → "칸 3,721 (예시)" | 글의 `bucket("exp-checkout", "user_000123")` 를 그대로 옮겨 돌리면 칸은 355(FNV-1a 단독) · 6,408(fmix64 를 더한 판 — 이때는 A)이다. 3,721 은 설명용 수다 — 글의 규칙 "설명용으로 든 수치는 (예시)를 붙인다". 그림의 흐름은 그대로 뒀다 | 고침 |
| `3-answer.md`:67 ~ 69(정답 9) | 질문정답 | 표 아래에 한 줄을 더함: "정리 글 적용 1절 체크리스트의 앞 다섯 줄과 같은 내용이고 묶은 자리만 다르다(…). 여섯째 줄인 배정 검증(A/A 실험·SRM 검사)을 들어도 맞다. 건너뛰면 배정 버그를 효과로 착각한다." | 질문 9 는 "다섯 가지"를 묻는데 정리 글의 체크리스트(246 ~ 253줄)는 여섯 줄이고, 정답의 다섯은 체크리스트와 다르게 묶여 있다(분석 단위 · 판단 지표를 한 줄 · 가드레일을 따로). 체크리스트대로 답한 사람이 틀린 것으로 읽힌다. 더한 문장의 뒷부분은 체크리스트의 "틀리면" 칸을 옮긴 것이다 | 고침 |
| `2-summary.md`:131 · `3-answer.md`:25 | 문장 | "원인(…)은 이 실험만으로 가르지 않는다" → "… 가를 수 없다"(두 곳) | "가르지 않는다"는 하지 않기로 했다는 뜻으로 읽힌다. 문맥은 쌍 하나로는 가를 수 없다는 뜻이다 | 고침 |
| `2-summary.md`:227 · 345 ~ 349 | 구조 | 신규성 효과 · 초두 효과의 풀이에 출처가 없다 — 근거 목록에 Kohavi · Longbotham · Sommerfield · Henne (2009) "Controlled experiments on the web: survey and practical guide" 를 더하는 안 | K09 의 "Primacy and newness effects" 항목이 글의 풀이와 같다. 서지의 권 · 쪽은 따로 확인하지 않았다 | 제안 |
| `2-summary.md`:170 ~ 171 · 206 · 357 | 사실 | 단위 불일치 실험(시드 1 · 2) · 검정력 시뮬레이션(시드 7) · 적용 3절의 SQL 실행 기록을 글자 그대로 다시 만들지 못했다(코드의 일부만 글에 있다) | 같은 설정을 600회 돌린 값은 0.133 · 0.045 로 글의 0.128 · 0.051 과 표집 오차 안이다 | 확인하지 못함 |

문장 다듬기: 2줄(위 표의 셋째 줄 — 두 파일에 한 줄씩).

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 2 · 제안 1 · 확인하지 못함 1.

### 15-ab-pitfalls-srm-peeking

본 것: `2-summary.md` 305줄 · `1-question.md` 18줄 · `3-answer.md` 57줄.

대조해 맞은 것: 1장의 MSN 캐러셀(12 → 16 · "the treatment group … had fewer users in the analysis") · 2.3.1 의 "a ratio of 50.2/49.8 (821,588 versus 815,482 users) … the probability that it happened by chance is less than 1 in 500k" · "a chi-square test can be used" · 4.1 의 "approximately 6% of experiments at Microsoft exhibit an SRM" · 4.2 의 "SRMs cause a selection bias that invalidates any causal inference" · 4.4 의 "the chart of assignments to treatment and control over time, at a fairly low granularity, e.g. 1 hour" · 4.5 의 "redirect both control and treatment variations" · 4.6 · 5.1 의 "one thousand buckets … the control variant was assigned one less bucket … a 49.9/50 split" · 5.2 의 "experiments not redirecting all variants of a web page may have an SRM as some redirects may fail" · 5.3 의 "the most engaged users in the treatment group were being classified as computer bots … the results were flipped" · "at Booking.com, data processing pipelines determine user attributes, such as their bot detection status, at first exposure to the experiment and disallow changes after this point" · 5.5 의 강제 배정 URL · 변형 일시 중지 · 주입 공격 · "In most cases, however, rerunning the experiment will be necessary" · 5.6 의 "25 distinct causes" · 6장의 "ten rules of thumb" 와 경험칙 1 · 2 · 3 · 4 · 6 · 7 의 내용(FB) · 6.3 "Testing for goodness of fit using chi-square" 의 "Each expected count must be at least 5" · "When examining a table with just two bins, pick a single bin and use the one-proportion methods"(OS-pdf) · 초록의 "wholly unreliable if users endogenously choose samples sizes by continuously monitoring their tests" · "always valid p-values and confidence intervals"(JO) · 장 제목 19 · 21 · 22(KTX) · χ² = 25.6 과 표의 p값 일곱 · SQL 출력의 p값 열 개 · 합성 노출 140,000건에서 B 가 준 수(138,808).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:84 | 이해 | "B는 이미 활발한 사용자(평소 10회 이상)를 1.6배 더 클릭하게 만든다." → "B는 이미 활발한 사용자(평소 10회 이상)의 클릭 수를 1.6배로 늘린다." | 바로 아래 코드가 `base = int(base * 1.6)` 다. "1.6배 더"는 2.6배로도 읽힌다. 고친 설정으로 실험을 다시 돌려 세 줄이 글자 그대로 나왔다 | 고침 |
| `2-summary.md`:205 ~ 220 | 구조 | SQL 발췌에는 `chi2` 열이 없는데 출력에는 있다 — 발췌의 SELECT 에 `chi2` 식을 한 줄 더하는 안 | 발췌는 "핵심"이라고 적혀 있고 출력은 원본 파일의 것이다. 실행 기록이라 바로 고치지 않았다(χ² = 11.33 은 a · b 로 다시 계산해 맞다) | 제안 |
| `2-summary.md`:106 · 171 | 구조 | "`25` 의 충돌 변수 절" — `25-causal-inference-basics` 에는 그 이름의 절이 없다. 충돌 변수는 그 글의 1절("인과 DAG — 세 가지 기본 모양")과 장애 시나리오 2 에 있다. 가리키는 자리를 절 번호로 적는 안 | `25` 의 제목 줄을 읽어 대조했다. 링크는 맞고 읽는 데 막히지는 않는다 | 제안 |
| `2-summary.md`:132 ~ 141 · 217 ~ 236 | 사실 | 엿보기 실험(시드 11 · 12)과 SQL 실험의 표본 수를 글자 그대로 다시 만들지 못했다(코드의 일부만 글에 있다 · PostgreSQL 을 돌리지 못한다) | 같은 설정을 다시 돌린 값은 한 번만 0.050 · 0.049 · 매일 0.243 · 0.253 · 0.05/20 기준 0.016 · 0.018 로 글의 값과 표집 오차 안이다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 제안 2 · 확인하지 못함 1.

### 이 묶음에서 되풀이된 꼴

- 수치는 이번에도 거의 다 맞았다 — 시드와 코드가 글에 적힌 실험은 전부 글자 그대로 다시 나왔다. 어긋난 것은 수가 아니라 (1) 정답의 한 줄이 정리 글과 다른 수를 말한 곳(12 정답 1 의 "셋 이상") (2) 질문이 묻는 개수와 정리 글의 표가 다르게 묶인 곳(14 질문 9 의 "다섯"과 체크리스트 여섯 줄) (3) 그림 속의 설명용 수에 "(예시)"가 빠진 곳(14)이다.
- 본문과 정답에서 "저자 · 연도"로만 든 논문이 근거 목록에 없는 곳이 셋 있었다(11 의 Gelman · Stern · 12 의 Baba · Sibuya 와 Hernán · Robins). 서지는 Crossref 로 확인했고 목록에 더하는 것은 제안으로 남겼다.
- "~ 배 더"처럼 곱인지 더하기인지 갈리는 말은 바로 옆의 코드와 맞춰 본다(15).

### 다음 묶음이 알아야 할 것

- OpenIntro 4판의 PDF(화면 낭독기용 판)를 받아 두었다 — 절 번호 · 예제 번호 · 상자의 문장을 TeX 대신 PDF 로 바로 대조할 수 있다(예제 번호는 TeX 로는 셀 수 없다). Fabijan 외 2019 · Kohavi 책의 차례 두 쪽 · Primer 1장과 차례 · PostgreSQL 17 의 문서 다섯 쪽도 받아 두었다(저장소에 싣지 않았다).
- `16` 이후의 글도 14 · 15 처럼 `scratchpad/…` 로 시작하는 실험 파일 이름을 적는다 — 저장소 안의 상대 경로 꼴이라 그대로 뒀다.
- 묶음 02 가 적어 둔 둘(`26` 의 "연구 가설" · `23` 의 "몇 일")은 아직 그대로다.

## 묶음 04 (2026-12-23 · 기준 `bc4f44b`)

이 다섯 주제에도 `4-study.md` 가 없다(주제마다 세 파일 + `metadata.md`).

묶음에 두루 쓴 출처(전부 2026-12-23 에 받음 · 원문은 저장소에 싣지 않았다):

| 줄임 | 출처 |
|---|---|
| K1 | Kohavi · Tang · Xu 의 1장 PDF — <https://experimentguide.com/> 의 "Chapter 1" 내려받기(차례가 함께 실려 있다) |
| KC6 · KC7 | Cambridge Core 의 6장 · 7장 쪽(Summary 와 쪽수) — <https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/D97B26382EB0EB2DC2019A7A7B518F59> 에서 따라감 |
| DKL | 묶음 02 와 같은 파일(Deng · Knoblich · Lu, KDD 2018) |
| PYS | <https://docs.python.org/3.12/library/statistics.html> |
| PG-agg · PG-dt · PG-te | PostgreSQL 17 문서의 `functions-aggregate` · `functions-datetime` · `queries-table-expressions` |
| MS | <https://modern-sql.com/feature/filter> |
| WT | Wickham 2014 의 PDF — <https://www.jstatsoft.org/article/view/v059i10> 의 "Paper" |
| FPP | <https://otexts.com/fpp3/missing-outliers.html> |
| WK-장 | Wilke 의 온라인판 — <https://clauswilke.com/dataviz/> 의 2 · 3 · 4 · 6 · 7 · 10 · 13 · 17 · 19 · 20 · 21 · 26장 쪽 |
| WCAG | <https://www.w3.org/TR/WCAG22/> |
| OS-pdf | 묶음 03 과 같은 파일(OpenIntro 4판 PDF) |

실행: Python 3.12.3 으로 수를 다시 계산했다. **글자 그대로 같은 수가 나온 것** — 16 의 세 사용자 표(0.130 · 0.250) · 실험 A 의 비(0.00293/0.00537 ≈ 55% · 741/4000 = 18.5% · 몬테카를로 표준오차 0.7%p) · 실험 B 의 +34.6% · 2배 / 17 의 716(= 228 + 488) · 1.22(= 488/400) · 0.43 · 1.95배 · 3.42 · 코호트 표의 성숙 칸(관측 끝 10-08 00:00 KST 와 가입 주로 어느 칸이 비는지 따져 봄) · 08-31 이 월요일 · 백분위 다섯(30 · 40 · 616 · 30 · 40 · 1000) / 18 의 20,333 · 12,200 · 7.5% · 8.1% · 18.8% · 지역 합 둘 · 일별 합 2,000 / 19 의 실험 [1](38 · 40 · 16 · 40 · 2.5) · [2](열두 칸 · +22.0% · +2.9%) · [3](모형을 식으로 다시 계산 — 34.3% · 19.9% · 25.0%) · [4](무지개 아홉 칸 · 회색 0.604) / 20 의 닫힌 식 대조 넷 · 배심원 5.89 · 0.1171 · iPod 40.13 · 1.93e-09 · 칸별 기여 여섯 · 유방촬영 −0.00012 · 0.0112 · 0.00070 · −0.164 · 0.0269 · 0.8698 · 0.865 · SRM 25.6 · 4.2e-07 · 0.256 · 0.613 · [13, 14, 3] 의 9.83 · 0.0073. 코드가 다 적히지 않은 시뮬레이션(20 의 1종 오류율 다섯 줄 · 이벤트 단위 검정)은 같은 설정을 다른 시드로 돌려 표집 오차 안에서 맞는지만 봤다(5칸 균등 세 줄 0.051 · 0.010 · 0.0011 / 0.047 · 0.0080 · 0.0008 / 0.049 · 0.010 · 0.0012 · 기대 0.6 칸 0.046 · 0.026 · 0.0044 · 이벤트 단위 0.171 · 사용자 단위 0.053 · [13, 14, 3] 의 정확 p 0.0245). PostgreSQL 의 실행 기록은 다시 돌리지 못했다(Docker 를 쓰지 않는다) — 읽어서 대조했다.

### 16-metrics-design

본 것: `2-summary.md` 286줄 · `1-question.md` 17줄 · `3-answer.md` 52줄.

대조해 맞은 것: OEC 의 정의 "The OEC must be measurable in the short term (the duration of an experiment) yet believed to causally drive long-term strategic objectives" · "'Profit' is not a good OEC, as short-term theatrics (e.g., raising prices) can increase short-term profit, but may hurt it in the long run" · "Customer lifetime value is a strategically powerful OEC" · "easily measured over relatively short durations (e.g., one to two weeks)" · "If the goals are too hard to measure, it is important to agree on surrogates (see Chapter 7)" · "experimenting to improve the food or lighting on a sinking cruise ship … via high weight in the OEC, or, equivalently, using passenger safety as a guardrail metric … software crashes" · "what the organization is not willing to change" · Bing 의 OEC(매출만으로는 모자람) · 차례의 6장 90쪽 · 7장 102쪽 · 사이드바 둘 · "Goodhart's Law, Campbell's Law, and the Lucas Critique" 109쪽 · 21장 제목(K1) · 6장 pp. 90 – 101 · 7장 Summary 의 "measurable in the short term (experiment duration) and computable, as well as sufficiently sensitive and timely" · "combine them into an Overall Evaluation Criterion" · "multiple iterations to adjust and refine the OEC"(KC6 · KC7) · 3절 식 (6) 의 꼴과 KDD 2018 Applied Data Science Track(DKL) · `quantiles` 의 기본 `method='exclusive'`(PYS) · 가드레일 규칙에 C 의 두 값을 넣은 판정.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:47 | 문장 | "승객 안전은 OEC에 아주 큰 가중치를 주거나, 같은 효과로 가드레일로 둔다." → "승객 안전은 OEC에 아주 큰 가중치를 주거나, 그와 마찬가지로 가드레일 지표로 둘 수 있다." | "같은 효과로"는 "equivalently"의 직역이라 무엇의 효과인지 읽히지 않는다(K1: "captured either via high weight in the OEC, or, equivalently, using passenger safety as a guardrail metric") | 고침 |
| `2-summary.md`:35 · `3-answer.md`:16 | 구조 | 그림은 "고객 생애 가치"를 실험 기간 안에 직접 못 재는 장기 목표 칸에 두는데, 정답 2 는 "1장은 고객 생애 가치를 전략적으로 강력한 OEC의 예로 든다"고 적는다. 정리 글의 OEC 풀이에 그 한 줄을 더하고 그림의 예를 다른 것으로 바꾸는 안 | 둘 다 K1 에 있는 말이다(정답의 문장은 원문 그대로). 정리 글에는 정답의 그 줄이 없다 — 질문 2 를 푸는 데는 없어도 된다. 그림을 고치는 일이라 바로 고치지 않았다 | 제안 |
| `2-summary.md`:108 ~ 148 | 사실 | 실험 A(시드 16) · B(시드 2016)의 수를 글자 그대로 다시 만들지 못했다(코드의 일부만 글에 있다). 설정의 "20%는 헤비 사용자"와 출력의 741명(18.5%)이 4,000명에서는 표집 오차의 끝자락이다(기대 800 · 표준편차 약 25) | 설정으로 손으로 따진 값은 글과 맞는다 — 비율 지표 ≈ 0.137 · 사용자 평균 0.22 · 헤비의 노출 몫 ≈ 75% | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 것).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 제안 1 · 확인하지 못함 1.

### 17-sql-for-analysis

본 것: `2-summary.md` 317줄 · `1-question.md` 18줄 · `3-answer.md` 60줄.

대조해 맞은 것: 9.21 "Aggregate Functions" · 표 9.62 "Ordered-Set Aggregate Functions" · `percentile_cont` 의 "interpolate between adjacent input items if needed" · `percentile_disc` 의 "the first value within the ordered set of aggregated argument values whose position in the ordering equals or exceeds the specified fraction"(PG-agg) · 9.9.1 의 `week` 풀이 "By definition, ISO weeks start on Mondays" · 9.9.2 `date_trunc` 의 시간대 인자(PG-dt) · 7.2.1.1 "Joined Tables"(PG-te) · "SQL:2003 introduced the filter clause as part of the optional feature 'Advanced OLAP operations' (T612)" 와 `CASE` 로 흉내 내기(MS) · `quantiles` 의 기본 방식(PYS) · 글이 가리키는 다른 글의 자리(`syntax/25` 의 5절 · `database/05` 의 장애 3 · `24` 의 실험 E · `27` 의 0-2절)가 실제로 있다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:57 | 질문정답 | "조인 행을 세면 전환율이 122%다." → "주문이 붙은 조인 행(716행 가운데 488행)을 세면 전환율이 122%다(488/400)." | 바로 위 출력의 조인 행은 716 이라 "조인 행을 세면"대로 나누면 179% 가 된다. 질문 2 와 정답 2 는 "주문이 붙은 행 488개 ÷ 400명 = 1.22"로 적는다 | 고침 |
| `2-summary.md`:267 | 이해 | "세션이 UTC면 하루 앞 날짜가 된다" → "세션이 UTC면 하루 전 날짜가 된다" | "하루 앞"은 다음 날로도 읽힌다. KST 자정의 순간은 UTC 로 전날 15:00 이라 이름표가 전날이 된다(`27` 의 0-2절 — 10-02 의 묶음이 `2026-10-01` 로) | 고침 |
| `2-summary.md`:109 ~ 113 · 128 | 사실 | 세션 그림의 22:31 → 22:54 간격(22분)이 128줄의 생성 규칙 "k번째 이벤트 = 시작 + k×7분 + 0~2분"의 이웃 간격(5 ~ 9분)보다 넓다 — k 를 건너뛰는 이벤트가 있는 것으로 보이는데 `setup.sql` 이 글에 없어 확인하지 못했다. 나머지 PostgreSQL 출력([1] ~ [7] · `pushdown.sql`)도 다시 돌리지 못했다 | 출력끼리는 맞물린다 — 716 = 228 + 488 · 1.22 · 0.43 · 4680/1368 = 3.42 · 세션 수 = 방문 수 · 코호트 표의 빈 칸이 관측 끝과 맞음 · 백분위 다섯 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 제안 0 · 확인하지 못함 1.

### 18-data-cleaning-and-quality

본 것: `2-summary.md` 282줄 · `1-question.md` 18줄 · `3-answer.md` 60줄.

대조해 맞은 것: "Each variable forms a column. Each observation forms a row. Each type of observational unit forms a table." · "This is Codd's 3rd normal form (Codd 1990), but with the constraints framed in statistical language" · 3장의 다섯 문제(문장 다섯 전부) · 표 1 의 값(John Smith — · 2 / Jane Doe 16 · 11 / Mary Johnson 3 · 1) · "an observation that should have been made, but was not, so it is important to keep it" · PDF 머리의 "August 2014, Volume 59, Issue 10"(학술지 쪽의 게재일은 2014-09-12 — 글은 PDF 머리를 따랐다)(WT) · "Simply replacing outliers without thinking about why they have occurred is a dangerous practice. They may provide useful information about the process that produced the data" · "if we are willing to assume that the outliers are genuinely errors, or that they won't occur in the forecasting period" · "7 in every 1000 observations" · "only 1 in 500,000 normally distributed observations" · "This is the rule we prefer to use" · 절 번호 13.9(FPP) · `data-engineering/17` 의 15,841건 · `.xls` 65,536행 · BBC 가 XLS 의 출처라는 적음(그 글과 대조).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:50 · `3-answer.md`:9 | 사실 | "(예: 남성의 임신 횟수)" → "(예: 임신한 남성의 수)" | WT 2절: "Structural missing values, which represent measurements that cannot be made (e.g., the count of pregnant males) can be safely removed" — 세는 것은 횟수가 아니라 사람 수다 | 고침 |
| `2-summary.md`:113 | 이해 | "탐지 규칙의 예: 사분위 범위(IQR) 밖 1.5배 또는 3배(13.9는 …" → "탐지 규칙의 예: 가운데 50%(1사분위~3사분위)에서 사분위 범위(IQR)의 1.5배 또는 3배보다 멀리 떨어진 값(13.9는 …" | "IQR 밖 1.5배"는 무엇의 1.5배인지 읽히지 않는다. FPP: "those that are greater than 1.5 interquartile ranges (IQRs) from the central 50% of the data" | 고침 |
| `2-summary.md`:127 ~ 161 | 사실 | `cleaning.py`(시드 18)의 출력을 글자 그대로 다시 만들지 못했다(코드의 일부만 글에 있다) | 출력 안의 수끼리는 맞는다 — 23,662 × 861/1000 = 20,373 · 14,794,000 − 13,760,000 = 1,034,000(7.5%) · 지역 합 둘 · 1,115,000(8.1%) · 일별 합이 두 줄 다 2,000 · 50,771,400/62,551,400(18.8% 빠짐) | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 제안 0 · 확인하지 못함 1.

### 19-data-visualization-principles

본 것: `2-summary.md` 272줄(고친 뒤 273줄) · `1-question.md` 17줄 · `3-answer.md` 51줄.

대조해 맞은 것: 그림 2.1 의 설명(미적 요소 여섯 · 연속과 이산 둘 다 나타내는 넷 · 이산만 나타내는 둘) · 2.1 "Aesthetics and types of data" · 3.1 의 "if the x and the y axes are measured in the same units, then the grid spacings for the two axes should be equal" 과 가로세로 비율 · 3.2 "Nonlinear axes" · 4.2 의 "two sequential scales stiched together at a common midpoint, which usually is represented by a light color" · 6.1 의 정렬("Whenever there is a natural ordering … we should retain that ordering") · 알파벳순 기본값 · 6.3 의 "bars … need to start at zero" · 10.1 의 "simple fractions, such as one-half, one-third, or one-quarter … very small datasets" · 그림 10.4 의 설명(회사 다섯 · 2015 ~ 2017 · 문제 둘) · 13.3 의 두 줄 그래프를 위아래로 · 연결 산점도 · 17장의 "The sizes of shaded areas in a visualization need to be proportional to the data values they represent"(Bergstrom · West 2016 인용) · 17.1 의 "Bars on a linear scale should always start at 0" · "the bar height represents the extent to which median incomes exceed $50,000, an arbitrary number" · 주가 예 · 17.2 의 "whether we want to visualize amounts or ratios" · 17.3 의 "human perception primarily judges distances and not areas" · 19.1 의 "three to five … eight to ten different categories or more" · 그림 19.4 의 "from moderately dark to light to very dark and back to moderately dark" · 19.3 의 순차 척도 · 빨강과 초록 · 그림 20.5 ~ 20.8 의 주가(2012년 6월 = 100) · 21.1 "Small multiples" · 26.1 의 파이와 타이타닉 막대("the bars all look shorter than they actually are") · 26.2 · 26.3(WK-장) · 상대 휘도의 식과 문턱 0.04045(WCAG — 2021년 5월 전에는 0.03928 이었다는 주가 붙어 있다).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:57 뒤 | 질문정답 | 2절에 한 줄을 더함: "파이 차트는 이 원칙을 지킨다. 조각의 넓이가 각도에, 각도가 값에 비례해서다. 파이가 막대보다 덜 정확히 읽히는 까닭은 원칙 위반이 아니라 넓이 지각의 부정확함이다(Wilke 17.3)." | 질문 8 의 "파이 차트는 비례 잉크 원칙을 어기나?"의 답이 정답에만 있고 정리 글에 없었다. WK-17: "Because the area of each pie wedge is proportional to its angle which is proportional to the data value the wedge represents, pie charts satisfy the principle of proportional ink. However, we perceive the area in a pie chart differently from the same area in a bar plot" | 고침 |
| `2-summary.md`:12 | 이해 | 머리 그림의 "y축 0부터" B 막대 `#` 24개 → 23개(뒤의 빈칸을 하나 늘려 자리를 맞춤) | A 가 22개(52)면 B(55)는 22 × 55/52 = 23.3 이라 23개다. 24개면 길이 비가 1.09 로 그림 위에 적은 "1.06배"와 어긋난다 — 잉크가 값에 비례해야 한다는 글의 첫 그림이다 | 고침 |
| `3-answer.md`:51 | 구조 | 정답 8 의 셋째 줄(파이가 잘 맞는 경우 — Wilke 10.1 · 그림 10.4)은 정리 글에 없고 근거 목록에만 있다. 정리 글 4절이나 장애 2 의 대처에 한 줄로 더하는 안 | 원문과는 맞다(WK-10). 질문 8 이 묻는 것 밖의 덧붙임이라 정답만으로도 어긋남은 아니다 | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 제안 1 · 확인하지 못함 0.

### 20-categorical-inference

본 것: `2-summary.md` 327줄 · `1-question.md` 18줄 · `3-answer.md` 66줄. 고친 것 없음.

대조해 맞은 것: 5.1.3 의 상자 "Central Limit Theorem and the success-failure condition"(np ≥ 10 · n(1 − p) ≥ 10) · 6.1.1 · "use p̂ in place of p" · "use the null value to check the success-failure condition" · 6.1.4 의 "we can simulate the null distribution of p̂ using the null value" · "Clopper-Pearson interval. The details are beyond the scope of this book" · 6.2.2 · 6.2.3 의 합동 비율 상자 · 유방촬영 표(500 · 44,425 / 505 · 44,405) · Z = −0.17 · 0.8650 · 6.3 의 배심원 수와 기대 · 6.3.4 의 "k − 1 degrees of freedom" · "Each expected count must be at least 5" · 상자 "Conditions for the chi-square test"의 두 조건과 "Failing to check conditions may affect the test's error rates" · "larger values of X² would provide greater evidence against the null hypothesis" · 6.4.2 의 df = (R − 1) × (C − 1) · "When analyzing 2-by-2 contingency tables, one guideline is to use the two-proportion methods" · 본문에 "Fisher's exact" 가 없음(OS-pdf 를 글자로 찾음) · 7.2.1.1 "Joined Tables"(PG-te) · 정답 6 의 "기대 1건씩 2칸이면 X² 는 0 또는 2 뿐"(p = 0.157) · 질문 아홉과 정답 아홉의 수 전부.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:223 ~ 252 | 구조 | 적어 둔 SQL 은 한 줄(x2 · df · min_expected)만 돌려주는데 바로 아래 출력의 첫 표(칸마다의 expected · contrib)는 다른 쿼리의 것이다 — 첫 표 위에 "칸별로 펼친 쿼리(`e20_pg.sql`)의 출력"이라고 한 줄 적는 안 | 15 의 SQL 발췌와 같은 꼴이다. 실행 기록이라 바로 고치지 않았다(칸별 기여 여섯과 합 40.13 은 다시 계산해 맞다) | 제안 |
| `2-summary.md`:144 ~ 177 · 237 ~ 266 | 사실 | 1종 오류율 표(시드 2020) · 이벤트 단위 실험(시드 2024) · 몬테카를로 p(시드 1) · PostgreSQL 출력을 글자 그대로 다시 만들지 못했다(코드가 글에 없다 · PostgreSQL 을 돌리지 못한다). "n=100, 희귀 칸 1%"는 칸의 수가 글에 없다 | 같은 설정을 다른 시드로 돌린 값이 표집 오차 안이다(위 "실행"). [13, 14, 3] 의 정확 p 는 0.0245 로 글의 몬테카를로 0.0249 와 맞는다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 제안 1 · 확인하지 못함 1.

### 이 묶음에서 되풀이된 꼴

- 수와 인용은 이번에도 거의 다 맞았다. 어긋난 것은 (1) 출력 옆의 풀이가 출력의 어느 수를 나눈 것인지 흐린 곳(17 의 "조인 행을 세면 122%") (2) 질문이 묻는 것의 답이 정답에만 있는 곳(19 질문 8) (3) 원문의 예를 옮기며 세는 대상이 바뀐 곳(18 의 "count of pregnant males") (4) 첫 그림의 글자 막대가 그 글의 원칙(길이가 값에 비례)과 한 글자 어긋난 곳(19)이다.
- "~ 앞" · "~ 밖 1.5배"처럼 방향이나 기준이 둘로 읽히는 짧은 말은 원문의 문장과 맞춰 풀어 쓴다(17 · 18).
- 적어 둔 SQL 과 그 아래 출력의 열이 다른 꼴이 15 에 이어 20 에도 있다(제안으로 남김).

### 다음 묶음이 알아야 할 것

- Wilke 의 열두 장 · FPP3 13.9 · Wickham 2014 의 PDF · Kohavi 1장 PDF(차례 포함) · WCAG 2.2 · PostgreSQL 17 의 `functions-datetime` · Python 3.12 `statistics` 문서를 받아 두었다(저장소에 싣지 않았다).
- `27-da-symptom-index` 의 `2-summary.md`:165 에도 "이름표가 … 하루 앞이 됐다"가 있다 — 17 에서 "하루 전"으로 고친 것과 같은 말이니 그 묶음에서 맞춘다.
- 묶음 02 가 적어 둔 둘(`26` 의 "연구 가설" · `23` 의 "몇 일")은 아직 그대로다.
- Kohavi 6장의 분류 이름(목표 · 동인 · 가드레일)은 이번에도 본문을 열지 못했다(Cambridge 의 6장 쪽에는 Summary 만 있다) — 16 의 `[?]` 는 그대로 뒀다.

## 묶음 05 (2026-12-23 · 기준 `bc4f44b`)

이 다섯 주제에도 `4-study.md` 가 없다(주제마다 세 파일 + `metadata.md`).

묶음에 두루 쓴 출처(전부 2026-12-23 에 받음 · 원문은 저장소에 싣지 않았다):

| 줄임 | 출처 |
|---|---|
| OS-pdf · OS-tex | 묶음 03 과 같은 파일(OpenIntro 4판 PDF 와 7장의 원본 `.tex`) |
| FPP-장 | <https://otexts.com/fpp3/> 의 2장(2.3 · 2.9) · 3장(3.1 · 3.2 · 3.3 · 3.6) · 5장(5.2) · 8장(8.1) 쪽 — 옛 절 주소(`tspatterns.html` 등)는 이제 장 쪽의 절 자리로 넘겨 준다. 13.9 는 묶음 04 의 파일 |
| WGP | Wilson 외 2017 — <https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005510> |
| PIM · PIM-cr | Pimentel 외 2019 의 저자 사본 PDF(<http://www.ic.uff.br/~leomurta/papers/pimentel2019a.pdf>) · Crossref 의 서지(<https://api.crossref.org/works/10.1109/MSR.2019.00077>) |
| PY-rand · PY-stat · PY-cmd · PY-std · PY-graph | Python 3.12 문서의 `random` · `statistics`(묶음 04 의 파일) · `using/cmdline` · `stdtypes` · `graphlib` |
| PR2 · PR3 | Pearl · Glymour · Jewell 의 2장 · 3장 PDF — <http://bayes.cs.ucla.edu/PRIMER/> 의 `primer-ch2.pdf` · `primer-ch3.pdf` |
| WI-25 · WI-26 | Hernán · Robins 의 PDF 두 판 — <https://miguelhernan.org/whatifbook> 에 걸린 2025-01-02판과 2026-08-19판 |
| NX | <https://networkx.org/documentation/stable/reference/algorithms/d_separation.html> |

실행: Python 3.12.3 으로 다시 계산했다. t · F 꼬리는 정규화 불완전 베타 함수를 따로 짜서 썼다. **글에 적힌 설정만으로 코드를 다시 짜서 글자 그대로 같은 출력이 나온 것** — 21 의 t 표(꼬리 여섯 · t* 여섯) · 닫힌 식 대조 넷 · 교재 대조 두 줄(1.63 · 2.20 · 0.0313 · (0.33, 6.83) · 0.258 · 1.55 · 0.127 · df 108.5 · 0.124 · T 1.54 의 한쪽 0.065 와 양쪽 0.130) · ANOVA 두 줄 가운데 중간고사(1261.7 · 29877 · 630.84 · 185.57 · 3.399 · 0.0358 · 쌍별 셋) · 책의 F 를 꼬리에 넣은 값(0.0331 · 0.0066) · 실험 (A)(시드 21 — 66.7 · 51.1 · 69.0 · 51.6 · 2.30 · 3.10 · t 4.07 · p 3.30e-04 · Welch 0.17 · df 58.0 · 0.863 · 느려진 것 24개 · 처음 세 줄의 값) · (B)(시드 210 — 4000 / 0) · (C) 의 첫째 · 셋째 줄(시드 2121 — 0.283 · 0.051 / 0.054 · 0.049) · (D)(시드 99 — 0.16 · 0.872) / 22 의 실험 셋 전부(공선성 표의 예순 칸과 상관 0.999 · 0.689 · 단순 회귀 기울기 1.8625 / 잡음 변수 표의 열여덟 칸 / 로지스틱의 계수 셋 · AUC 0.832 · 0.990 · 0.831 · 정확도 0.772 · 0.977 · 0.622 · leak 계수 7.55 · 0.003 · 0.381) / 23 의 [1] ~ [4] 전부(경보 수와 요일별 수 · 지연 다섯 · [2b] · [2c] · 요일 계수 일곱 · 급락 전후 여섯 줄 · 직전 주 조정값의 범위) / 24 의 A 가운데 시드 7 의 구간 [12.08, 31.92] · B 의 `PYTHONHASHSEED` 0 · 1 · 2 의 순서 · C 의 셋 · D 의 실행 순서 · E 의 65.0 · 28.6 · 13.5 · 13 · 14 / 25 의 회귀 실험 다섯 줄(시드 25) · 경로 판정 표(규칙을 손으로 따라가 맞춤). 글에 코드가 일부만 있어 생성 차례를 어림해 맞춘 것 — 22 는 "x₁ ~ N(0, 3) · 잡음 표준편차 3 · 목록마다 차례로 뽑기" · "x ~ N(0, 1) · 잡음 표준편차 2" · "행마다 x₁ · x₂ · 이탈 · leak 의 차례"로, 23 은 "수준 1000 × (1 + 0.002t) · 곱하는 정규 잡음"으로, 25 는 "난수기 하나로 목록마다 차례로"로 글자까지 같았다. 다시 돌리지 못한 것 — PostgreSQL 의 출력(Docker 를 쓰지 않는다) · Java 골격(이 PC 에 `javac` 가 없다 — 손으로 따라가 대조) · 컨테이너 Python 3.12.14 의 출력 · 25 의 DiD · IV(코드가 글에 없다).

### 21-numerical-inference-t-anova

본 것: `2-summary.md` 314줄 · `1-question.md` 18줄 · `3-answer.md` 67줄.

대조해 맞은 것: 절 번호 5.3.1 · 7.1.2 · 7.1.3 · 7.2.1 · 7.2.2 · 7.3.1 · 7.3.2 · 7.3.4 · 7.5.1 ~ 7.5.6 · 5.3.1 의 "even if we fail to reject the null hypothesis, we typically do not accept the null hypothesis as true" · 7.1.3 의 "exactly the correction needed to resolve the problem of using s in place of σ" · "a single parameter: degrees of freedom" · 7.1.2 의 n < 30 / n ≥ 30 규칙 · 7.2.1 의 "each observation in one set has a special correspondence" · 교재 가격 예의 68 · 3.58 · 13.42 · 1.63 · 0.0312 · (0.32, 6.84) · 7.3.1 의 "The official formula for the degrees of freedom is quite complex and is generally computed using software, so instead you may use the smaller of n1 − 1 and n2 − 1 … if software isn't readily available" · 출생 체중 예의 0.40 · 0.26 · 1.54 · df 49 · "The one tail area is 0.065; doubling …" 뒤의 0.135(글이 짚은 대로 0.065 × 2 = 0.130 이고 직접 계산도 0.130 이다) · 7.3.4 의 "only appropriate when background research indicates the population standard deviations are nearly equal" · 7.5.1 의 세 조건 · 그림 7.19 · 예제 7.44 의 "data snooping or data fishing" · MLB 예의 5.077 · 0.0066 · 요약 표(160 · 205 · 64 / 0.320 · 0.318 · 0.302 / 0.043 · 0.038 · 0.038) · 중간고사 표(58 · 55 · 51 / 75.1 · 72.0 · 78.9) · ANOVA 표의 1290.11 · 29810.13 · 3.48 · 0.0330 · 7.5.6 의 "this does not invalidate the ANOVA conclusion"(OS-pdf · OS-tex) · `stddev_samp` 가 PostgreSQL 17 의 9.21 에 있다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:187 | 이해 | "… 그룹별 (n, 평균, 분산)만 있으면 된다. 대응 t는 … 짝별 차이의 (n, 평균, sd)를 보관해야 한다(OpenIntro 7.2.2). 그래서 원자료 없이 대시보드 요약으로도 계산할 수 있다." → "… 만 있으면 된다. 그래서 이 셋은 원자료 없이 대시보드 요약으로도 계산할 수 있다. 대응 t는 … 보관해야 한다(OpenIntro 7.2.2)." | "그래서"가 바로 앞의 "대응 t 는 그룹별 요약으로는 안 된다"를 받아 앞뒤가 뒤집혀 읽혔다. 두 문장의 차례만 바꿨다(사실은 그대로) | 고침 |
| `2-summary.md`:300 | 이해 | "범주형 데이터의 짝(카이제곱)" → "범주형 데이터의 추론(비율·카이제곱)" | 이 글에서 "짝"은 대응 표본의 짝을 뜻하는 말이라, 20 을 가리키는 줄에서는 대응 표본의 범주형 판으로 읽힌다. 20 은 비율과 카이제곱 검정의 글이다 | 고침 |
| `2-summary.md`:92 | 문장 | "독립 t는 진짜 효과(+3ms)가 있는데도 4000번 중 한 번도 기각하지 못했다. 두 그룹이 … 크게 잡기 때문이다(해석)." → "독립 t가 진짜 효과(+3ms)를 한 번도 기각하지 못한 까닭: 두 그룹이 … 크게 잡는다(해석)." | 바로 윗줄이 같은 사실("독립 t는 한 번도 못 잡았다")을 이미 적어 한 번 더 되풀이됐다 | 고침 |
| `2-summary.md`:235 ~ 241 · 171 | 사실 | PostgreSQL 의 출력(n 30 · 2.30 · 3.10 · 4.07 · Welch 0.17)은 다시 돌리지 못했다. MLB 예의 "SSG=0.015869 …" 한 줄은 책의 반올림 요약으로 다시 계산하지 않았다(중간고사 줄만 다시 계산) | SQL 의 네 값은 Python 으로 다시 만든 (A) 의 값과 같다 | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 것).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 제안 0 · 확인하지 못함 1.

### 22-multiple-and-logistic-regression

본 것: `2-summary.md` 294줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

대조해 맞은 것: 절 번호 9.1.1 · 9.1.2 · 9.1.3 · 9.2.2 · 9.2.3 · 9.5.2 · 예 9.12 의 0.74 → 0.39 와 풀이("some predictors are correlated … we were unable to control for other variables") · "We say the two predictor variables are collinear … when they are correlated, and this collinearity complicates model estimation. While it is impossible to prevent collinearity from arising in observational data, experiments are usually designed to prevent predictors from being collinear" · "a categorical predictor with p levels will contribute p − 1" · 수정 R² 의 식 · "backward elimination and forward selection" · "Logistic regression is a generalized linear model where the outcome is a two-level categorical variable" · "the right-hand side could take values outside of this range" · 그림 9.22 의 점((−5.0, 0.007) · (−3.0, 0.05) · (−1.0, 0.27) · (0.0, 0.50) · (1.0, 0.73) · (3.0, 0.95) · (5.0, 0.993))(OS-pdf) · `linear_regression` · `correlation` 의 "Added in version 3.10"(PY-stat) · 이론값 e^1.5 ≈ 4.48 · 정답 6 의 `exp(1000)` 넘침.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:183 | 질문정답 | "leak을 빼도 x₁·x₂ 계수의 순서 정보는 남기 때문이다." → "leak을 0으로 고정해도 x₁·x₂로 매긴 순서는 남기 때문이다." | 이 줄이 푸는 출력은 누설 모형에 `leak = 0` 을 넣은 것이다(변수를 뺀 모형이 아니다). 정답 7 은 "leak을 0으로 고정해도 x₁·x₂로 매긴 순서는 남는다"로 적는다. 다시 돌린 값도 그렇다(leak 을 0 으로 둔 누설 모형의 AUC 0.831) | 고침 |
| `2-summary.md`:183 | 문장 | "누설은 지표 하나만 봐서는 크기를 다 보지 못한다." → "누설의 크기는 지표 하나만 봐서는 다 드러나지 않는다." | 주어와 풀이말이 맞지 않았다(누설이 본다 → 크기가 드러난다) | 고침 |
| `2-summary.md`:82 · 217 ~ 223 | 사실 | 단순 회귀의 "절편 1.8089" 는 다시 만든 자료(같은 기울기 1.8625)에서 0.4338 이 나왔다 — 글에 생성 코드가 없어 어느 쪽이 다른지 가리지 못했다(기울기와 표의 예순 칸은 글자까지 같다). 적용 2절의 SQL 은 다시 돌리지 못했다 | 절편은 풀이에 쓰이지 않는다. SQL 은 읽어서 대조했다(`LEFT JOIN` 뒤 `FILTER` 의 NULL 은 세지 않는다) | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 것).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 제안 0 · 확인하지 못함 1.

### 23-time-series-basics

본 것: `2-summary.md` 279줄 · `1-question.md` 18줄 · `3-answer.md` 53줄.

대조해 맞은 것: 2.3 의 "Seasonality is always of a fixed and known period" · "rises and falls that are not of a fixed frequency … usually due to economic conditions … The duration of these fluctuations is usually at least 2 years" · "Many people confuse cyclic behaviour with seasonal behaviour" · 2.9 의 "Time series that show no autocorrelation are called white noise" · 3.1 의 "If any value of the original series is zero or negative, then logarithms are not possible" · 3.2 의 가법 · 승법의 갈림과 "y_t − S_t … y_t / S_t" · 로그로 바꾸기 · 3.3 의 "m = 2k + 1" · "If the seasonal period is odd and of order m, we use a m-MA" · 5.2 의 "we set each forecast to be equal to the last observed value from the same season" · 8.1 의 식 (8.1) 과 "0 ≤ α ≤ 1 is the smoothing parameter" · "the weights decrease exponentially" · 3.6 의 절 이름(FPP-장) · 13.9 의 "This is the rule we prefer to use"(묶음 04 의 파일) · 머리 그림의 −16%(0.80/0.95) · +47%(1.25/0.85) · 막대 길이 일곱 · 평균 나이 (m − 1)/2 · (1 − α)/α 의 2.33 · 9 · "임계 10% 에서 2일 · 15% 에서 3일" · Java 골격의 두 입력 줄(손으로 따라감) · 17 의 7절 "날짜 경계"가 실제로 있다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:94 | 이해 | "사분위 범위(IQR)의 3배 밖을 이상치로 보는 규칙을 선호한다고 적는다." → "가운데 50%(1사분위~3사분위)에서 사분위 범위(IQR)의 3배보다 멀리 떨어진 값을 이상치로 보는 규칙을 선호한다고 적는다." | "IQR 의 3배 밖"은 어디에서 잰 3배인지 읽히지 않는다. FPP 13.9: "those that are greater than 3 IQRs from the central 50% of the data … This is the rule we prefer to use". 묶음 04 가 18 에서 같은 말을 같은 꼴로 고쳤다 | 고침 |
| `2-summary.md`:250 | 문장 | "급변을 몇 일 늦게 잡을지는" → "급변을 며칠 늦게 잡을지는" | 맞춤법("며칠"이 바른 표기다). 묶음 02 가 적어 둔 곳이다 | 고침 |
| `2-summary.md`:100 | 구조 | 실험 설정의 "수준 1,000에서 하루 0.2% 성장"을 "하루에 처음 수준의 0.2%(2)씩 느는 직선 성장"으로 풀어 적는 안 | 글의 출력은 수준을 `1000 × (1 + 0.002t)` 로 두어야 글자까지 같다. `1000 × 1.002^t` 로 두면 급락 전후의 값이 1032 · 994 · 933 … 으로 어긋난다. 틀린 말은 아니라(두 뜻으로 읽힐 뿐) 실험 설정의 글을 바로 고치지 않았다 | 제안 |
| `2-summary.md`:166 ~ 183 · 193 ~ 203 | 사실 | Java 골격을 컴파일해 돌리지 못했다(`javac` 없음). 진단 SQL 도 다시 돌리지 못했다 | 골격은 근거 목록의 두 입력 줄을 손으로 따라가 경보 자리가 글과 같았다(월요일 넷 뒤 880 · 870 / 화요일 700 · NaN) | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 것).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 제안 1 · 확인하지 못함 1.

### 24-reproducible-analysis

본 것: `2-summary.md` 282줄 · `1-question.md` 18줄 · `3-answer.md` 60줄.

대조해 맞은 것: "1,159,166 unique notebooks collected from 264,023 GitHub repositories" · "out of 863,878 attempted executions … only 24.11% executed without errors and only 4.03% produced the same results" · "We collected 912,343 notebooks with unambiguous execution order, 36.36% have cells out-of-order"(PIM) · 학회 이름 · pp. 507 – 517 · 저자 넷(PIM-cr) · "Published: June 22, 2017" · Box 1 의 여섯 줄과 번호(1a · 1e · 2g · 2h · 4c · 5h) · "It is tempting to overwrite raw data files with cleaned-up versions, but faithful retention is essential for rerunning analyses from start to finish" · "The best way to do this is to write scripts for every stage of data processing" · "Instead, put if/else statements in the program" · "raw data should not change and therefore should not require version tracking … However, if data and results are small, we still recommend versioning them" · "you should avoid making local copies of large, stable databases. In that case, record the exact procedure used to obtain the raw data, as well as … an official version number or the date of download" · "What we left out"의 "newcomers can achieve the same behavior by writing shell scripts that rerun everything"(WGP) · "By reusing a seed value, the same sequence should be reproducible from run to run as long as multiple threads are not running" · 보장 둘 · "If a is omitted or None, the current system time is used. If randomness sources are provided by the operating system, they are used instead"(PY-rand) · "If this variable is not set or set to random, a random value is used to seed the hashes of str and bytes objects" · "the value 0 will disable hash randomization"(PY-cmd) · "Dictionaries preserve insertion order"(PY-std) · `graphlib` 의 "Added in version 3.9" 와 `CycleError`(PY-graph) · 질문 6 의 열두 값으로 정답 6 의 두 식.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:81 | 사실 | "표본에서 더 극단값이 나올 수 있는 데이터에 쓰며, `inclusive`는 모집단 데이터나 최소·최대를 포함하는 표본에 쓴다고 적는다." → "모집단에 표본에서 본 것보다 더 극단적인 값이 있을 수 있는 데이터에 쓰며, `inclusive`는 모집단 데이터나 모집단의 가장 극단적인 값이 들어 있다고 아는 표본에 쓴다고 적는다." | PY-stat: "The default method is "exclusive" and is used for data sampled from a population that can have more extreme values than found in the samples. … "inclusive" is used for describing population data or for samples that are known to include the most extreme values from the population." 더 극단적인 값이 있을 수 있는 곳은 표본이 아니라 모집단이고, 표본이 담는 것은 제 최소 · 최대가 아니라 모집단의 것이다 | 고침 |
| `1-question.md`:11 · `3-answer.md`:47 | 구조 | 질문 7 의 "데이터 관리·소프트웨어 실천 중 이 노트가 고른 다섯 가지"를 "이 노트가 고른 여섯 가지 실천"으로 바꾸는 안 | 정리 글 5절은 여섯을 든다(1a · 1e · 2g · 2h · 4c · 5h). 논문의 갈래로 데이터 관리(1) · 소프트웨어(2)에 드는 것은 넷이고 4c 는 프로젝트 구성 · 5h 는 변경 추적이다. 정답은 다섯을 대고 "그리고 5h"를 덧붙여 풀 수는 있다 — 질문의 글이라 바로 고치지 않았다 | 제안 |
| `2-summary.md`:77 ~ 78 · 134 ~ 147 · 169 | 사실 | PostgreSQL 의 `percentile_cont(0.9)` = 28.600000000000005 · `percentile_disc(0.9)` = 30 과 컨테이너 Python 3.12.14 의 출력은 다시 돌리지 못했다. 시드 없는 세 줄(A)과 해시 시드를 정하지 않은 세 줄(B)은 다시 만들 수 없는 값이다 | `percentile_disc` 의 30 은 정의대로 열한째 값이고(0.9 × 12 = 10.8), `percentile_cont` 는 inclusive 와 같은 식이다. 시드 7 의 구간과 `PYTHONHASHSEED` 0 · 1 · 2 의 순서는 글자까지 같다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 제안 1 · 확인하지 못함 1.

### 25-causal-inference-basics

본 것: `2-summary.md` 284줄 · `1-question.md` 18줄 · `3-answer.md` 67줄.

대조해 맞은 것: 절 이름 2.2 "Chains and Forks" · 2.3 "Colliders" · 2.4 "d-separation" · 3.3 "The Backdoor Criterion" · 2.3 의 "does conditioning on any descendant of a collider" · 2.4 의 "d-separated … definitely independent; … d-connected … possibly, or most likely, dependent" 와 그 각주("dependent for almost all sets of functions assigned to arrows in the graph") · 정의 2.4.1 의 두 규칙("A collider that is not conditioned on … and that has no descendants in Z" · "A chain or fork whose middle node is in Z")(PR2) · 정의 3.3.1 의 글("no node in Z is a descendant of X, and Z blocks every path between X and Y that contains an arrow into X") · 조정 공식 · 세 요건("We block all spurious paths … We leave all directed paths from X to Y unperturbed. We create no new spurious paths")(PR3) · 기술 노트 2.3 의 양성성 · 기술 노트 7.3 의 제목과 "additive equi-confounding" 의 식 · "it requires measurement of the outcome both pre- and post-treatment (or at least … measured on the same scale)" · 16.1 의 세 조건(글자 그대로) · "double-blind placebo-controlled randomized trial" · "condition (iii) is expected by the random assignment of Z" · "only condition (i) is empirically verifiable" · 16.3 의 "The most extreme, and oldest, version of homogeneity condition (iv)" · 16.4 의 "under monotonicity (iv), the usual IV estimand equals the average causal effect of treatment in the compliers"(WI-25 · WI-26 둘 다) · "The implementation is based on the conceptually simple linear time algorithm presented in [2]" 와 [2] = Darwiche (2009)(NX) · 이론값 2.2 · 0.5 + 2/2.16 ≈ 1.43 · 표준오차 0.45 · 1.42/0.54 ≈ 2.6배 · 질문 6 의 +3.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:277 | 낡음 | "… 2025-01-02판 PDF(…): … PDF 본문에서 확인." 뒤에 한 문장을 더함: "같은 쪽의 최신판은 2026-08-19판으로 바뀌었고(2026-12-23 확인), 여기 든 절·기술 노트의 번호와 내용은 그 판에서도 같다." | 글이 건 쪽의 "Get the latest version of the book here"가 이제 2026-08-19판을 준다(표지에 "August 19, 2026"). 그 쪽은 "we may revise and correct the text without documenting the changes. Please make sure that you use the latest version"이라고 적는다. 두 판을 받아 기술 노트 2.3 · 7.3 과 16.1 · 16.3 · 16.4 의 자리와 글을 대조했다(쪽수만 여섯 쪽 밀렸다) | 고침 |
| `2-summary.md`:130 | 이해 | "이 판정은 그래프 단위의 간단 버전이다. 모든 경로를 나열하므로 노드가 많으면 경로 수가 폭증한다." → "이 판정은 경로를 하나씩 나열해 보는 간단 버전이다. 그래서 노드가 많으면 경로 수가 폭증한다." | "그래프 단위"가 무엇을 가리키는지 읽히지 않는다. 바로 위의 코드와 뒤의 문장은 경로를 모두 찾아 하나씩 판정하는 방식을 말한다 | 고침 |
| `2-summary.md`:255 ~ 256 | 구조 | 장애 5 의 현상 "매출이 1.4배라는 수치"를 "기능을 쓰면 매출이 1.4 오른다는 회귀 계수"로 바꾸는 안 | 같은 장애의 "보이는 형태"는 그 수를 회귀 계수(1.42)로 받는데, 계수는 더하는 크기고 "1.4배"는 곱하는 크기다(22 의 장애 4 가 바로 이 단위의 혼동을 다룬다). 꾸민 사례의 글이라 바로 고치지 않았다 | 제안 |
| `2-summary.md`:167 ~ 170 · 220 | 사실 | DiD · IV 의 네 줄(시드 7)과 SQL 의 3.667 · −0.223 을 글자 그대로 다시 만들지 못했다(코드가 글에 없다 · PostgreSQL 을 돌리지 못한다) | 수끼리는 맞는다 — 33.19 − 8.08 의 얼개(수준 차 약 30 · 계절 +5 · 효과 +3) · 7.14 ≈ 3.36 + 4 · 1.418 ≈ 이론 1.43 · 1단계 0.828(설정 0.8) | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 제안 1 · 확인하지 못함 1.

### 이 묶음에서 되풀이된 꼴

- 수 · 인용 · 절 번호는 이번에도 거의 다 맞았고, 실험 출력은 세 주제(22 · 23 · 25 의 회귀)에서 글자까지 다시 만들어졌다. 어긋난 것은 (1) 외부 문서의 한 문장을 옮기며 "어디에 더 극단적인 값이 있나"가 뒤집힌 곳(24 의 `quantiles`) (2) 관찰 줄이 출력을 만든 조작("0 으로 고정")을 다른 말("빼도")로 적어 정답과 갈린 곳(22) (3) 이음말 "그래서"가 엉뚱한 앞 문장을 받는 곳(21) (4) 글 안에서 뜻이 정해진 낱말("짝")을 다른 뜻으로 쓴 곳(21)이다.
- 판이 날짜로 매겨지는 온라인 책(What If)은 글이 적은 판과 지금 걸린 판이 달라진다 — 두 판을 받아 든 자리를 대조하고 날짜를 덧붙였다.
- "IQR 의 N배 밖"이 18 에 이어 23 에도 있었다(같은 꼴로 고침).

### 다음 묶음이 알아야 할 것

- OpenIntro 9장은 묶음 03 의 PDF 글에서 대조했다. fpp3 의 2 · 3 · 5 · 8장 · Wilson 2017 · Pimentel 2019 · Primer 2 · 3장 · What If 두 판 · NetworkX 의 d-분리 쪽 · Python 3.12 의 `cmdline` · `stdtypes` · `graphlib` 문서를 받아 두었다(저장소에 싣지 않았다).
- `26-bayesian-thinking` 의 "연구 가설"(묶음 02 가 적어 둔 것)과 `27-da-symptom-index` 의 "하루 앞"(묶음 04 가 적어 둔 것)은 아직 그대로다. `23` 의 "몇 일"은 이번에 고쳤다.
- `27` 이 22 · 23 · 24 · 25 의 수(0.622 · 0.003 · 12회 → 5회 · 28.6 · −0.676 따위)를 다시 적는다면 이 묶음의 출력과 대조한다 — 넷 다 다시 계산해 맞은 값이다.
- 글에 실험 코드가 "핵심"만 있어도, 설정 문장의 수(표준편차 · 표본 크기 · 시드)와 "목록마다 차례로 뽑기"를 어림해 짜면 글자까지 같은 출력이 나오는 일이 많다 — 한두 가지 차례를 돌려 보고 그래도 안 맞으면 "확인하지 못함"으로 적는다.

## 묶음 06 (2026-12-23 · 기준 `bc4f44b`)

이 영역의 남은 세 주제다(26 · 27 · 28). 셋 다 `4-study.md` 가 없다(주제마다 세 파일 + `metadata.md`).

묶음에 두루 쓴 출처(전부 2026-12-23 에 받음 · 원문은 저장소에 싣지 않았다):

| 줄임 | 출처 |
|---|---|
| TB | <https://allendowney.github.io/ThinkBayes2/> 의 차례 · `chap04.html` · `chap11.html` · `chap18.html` |
| ASA | 묶음 02 와 같은 파일(<https://www.amstat.org/docs/default-source/amstat-documents/p-valuestatement.pdf>) |
| OS-tex | 묶음 01 과 같은 파일(OpenIntro 4판 5장의 원본 `.tex`) |
| BDA3 | <https://sites.stat.columbia.edu/gelman/book/BDA3.pdf>(5장) |
| PY-r | <https://docs.python.org/3.12/library/random.html> |
| PG-dt | 묶음 04 와 같은 파일(<https://www.postgresql.org/docs/17/functions-datetime.html>) |
| FJ | 묶음 03 과 같은 파일(Fabijan 외 KDD 2019 저자판 PDF) |
| SQ | OpenAlex API `api.openalex.org/works/doi:10.1086/269085`(Squire 1988 의 초록 · 권 · 쪽) |
| NA | <https://www.archives.gov/electoral-college/1936> |
| WP | Wikipedia "The Literary Digest" 의 지금 판(2026-11-25)과 2026-05-30 판(`oldid=1356817583`)의 원문(wikitext) · 판 목록(API) |
| LZ | <https://gking.harvard.edu/files/gking/files/0314policyforumff.pdf>(Lazer 외 2014) |
| HAP | 글이 단 Internet Archive 사본(Herndon · Ash · Pollin 2013, PERI WP 322) |
| PHE | <https://www.gov.uk/government/news/phe-statement-on-delayed-reporting-of-covid-19-cases> |

실행: Python 3.12.3 으로 다시 돌렸다. 글자까지 같은 수가 나온 것 — 26 의 베타-이항 실험(시드 26 을 A · B · C 에 이어 쓰면 신용구간 셋 [0.552, 0.975] · [0.870, 0.923] · [0.738, 0.987]) · 평탄 사전 셋 · Beta(9,2) 의 정확한 분위수 0.555 · 0.975 · 격자 근사 0.8182 · 0.9000 · 디리클레 별점 셋 · 세 가게 SQL 의 손계산(4.608 · 4.698 · 4.643 · 4.600) · 단측 p 0.0827 · 0.0291 / 27 의 (1) · (2) · (3) · (6) 과 0 · 1 로 된 1만 건의 p99 두 정의 / 28 의 `digest_sim.py`(층 → 지지 후보 차례로 한 사람씩 뽑으면 n = 349,373 · 83,514 와 네 줄이 글자까지 같다) · `rr_table2.py` 의 다섯 줄. PostgreSQL · Java 21 실험은 다시 돌리지 못해 읽어서 대조했다.

### 26-bayesian-thinking

본 것: `2-summary.md` 262줄 · `1-question.md` 18줄 · `3-answer.md` 63줄.

대조해 맞은 것: Think Bayes 2판의 장 · 절 번호(4장 Estimating Proportions · 18장 Conjugate Priors · 18.4 Binomial Likelihood · 18.6 The Dirichlet Distribution · 11.9 Dependence and Independence) · 18.4 의 "the conjugate prior of the binomial distribution, which is the beta distribution. The beta distribution is bounded between 0 and 1, so it works well for representing the distribution of a probability" · 11.9 의 "In general, you cannot construct a joint distribution from two marginal distributions, but in the special case where the distributions are independent, you can"(TB) · OpenIntro 5.2.2 가 "Constructing a 95% confidence interval" · 5.2.5 가 "Interpreting confidence intervals" 이고 5.2.5 의 "Making a probability interpretation is a common error"(OS-tex) · BDA3 5.1 의 "sometimes called empirical Bayes, can be viewed as an approximation to the complete hierarchical Bayesian analysis"(BDA3) · ASA 발표문의 날짜(March 7, 2016)(ASA) · `random.betavariate` 와 `statistics.NormalDist` 가 3.12 문서에 있다(PY-r) · 베타 분산의 식과 0.0082 · 0.0192 · CDF `x⁹(10 − 9x)` · 가중 평균 식 · 머리 그림의 4.58 · 4.35 · 4.23 · "0.08점만 움직였다"(4.227 − 4.15) · Java 출력 0.8182 · 0.8980(손계산) · 사이트 평균 4.192 에서의 4.581 · 4.379 · 4.266.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:137 · `3-answer.md`:56 | 사실 | "p값은 연구 가설이 참일 확률을 재지 않는다" → "p값은 살펴보는 가설이 참일 확률을 재지 않는다"(두 곳) | ASA: "P-values do not measure the probability that the studied hypothesis is true". 묶음 02 가 09 에서 같은 줄을 같은 꼴로 고쳤다 — "연구 가설"은 흔히 대립가설을 가리켜 원문보다 좁고, 이 줄이 부정하는 "B가 나쁠 확률 8.3%"는 귀무 쪽의 확률이라 좁은 뜻으로는 맞물리지 않는다 | 고침 |
| `2-summary.md`:90 · 242 | 이해 | "**사후 분포라는 가정 아래에서** 성립한다" → "**사전과 모형을 받아들인다는 가정 아래에서** 성립한다" · 핵심 문장의 "사후 분포라는 가정 아래에서의 말이다" → "사전과 모형을 받아들인다는 가정 아래에서의 말이다" | 사후 분포는 계산의 결과이지 가정이 아니다. 가정은 사전과 모형이고, 정답 9 가 그렇게 적는다("사전과 모형을 받아들인다는 조건 아래에서의 확률") · 4절의 해석 줄도 "사전과 모형을 받아들이면"이다 | 고침 |
| `2-summary.md`:254 | 낡음 | ASA 발표문의 주소 `…/asa/files/pdfs/P-ValueStatement.pdf` → `https://www.amstat.org/docs/default-source/amstat-documents/p-valuestatement.pdf`(옛 주소로 2026-10-08 에 확인했다는 말은 남기고, 그 주소가 2026-12-23 에 열리지 않는다고 덧붙임) | 옛 주소는 2026-12-23 에 404 쪽으로 넘어간다(302 → 301 → 404 안내 쪽). 새 주소는 `application/pdf` 로 열리고 09 · 11 이 이미 이 주소를 쓴다 | 고침 |
| `2-summary.md`:130 ~ 131 · 185 ~ 193 · 261 | 사실 | 베이즈 A/B 의 두 값(0.9172 · 0.9703)은 같은 시드 99 로 두 가지 차례로 돌려 0.9165 · 0.9161 / 0.9706 · 0.9707 이 나왔다 — 글자까지는 다시 만들지 못했다(글에 코드가 없고, 같은 파일에서 별점 계산이 먼저 돈다). SQL 의 출력과 Java 출력은 다시 돌리지 못했다 | 차이는 몬테카를로 오차(20만 번에서 약 0.0006) 안이고 단측 p 두 값은 글자까지 같다. SQL 의 세 줄은 손계산과 같다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 제안 0 · 확인하지 못함 1.

### 27-da-symptom-index

본 것: `2-summary.md` 574줄 · `1-question.md` 17줄 · `3-answer.md` 63줄.

대조해 맞은 것: 표 열넷의 120줄 전부 — 줄마다 가리키는 leaf 의 「장애 시나리오와 대처」에 그 번호의 시나리오가 있고(제목을 하나씩 읽어 줄의 내용과 맞는지 봤다), 줄에 적힌 수 405개가 모두 그 leaf 의 정리 글에 있다(기계로 대조 — 앞선 묶음이 고친 뒤의 글 기준). 따로 읽어 본 것: 17-1 의 122% · 43% · 1.95배 · 18-3 의 18.8% · 10-3 의 2.4배 · 26건 · 15 의 "0.1% 칸 하나 … 100만 명 규모에서 p = 0.32" · 15-2 의 0.239 · 0.231 · 11-4 의 "1500 × 0.0027 ≈ 4.0" · 23-2 의 평균 나이 3일과 "3일 뒤" · 12 실험 B 의 네 줄(−2.50 · +0.57 · +0.46 · n 넷) · 09-2 의 62% · −7.5 ~ +9.5 · 16-5 의 [−0.0014, +0.0178] · 11 의 0.018 · 89% · 63%. 증상 지도의 "노트" 칸 열넷이 아래 표의 leaf 와 같다. ASA 원칙 1 · 2 · 5 의 따옴표(ASA) · PostgreSQL 17 의 9.9.2 가 `date_trunc` 이고 "truncation to day produces a value that is midnight in that zone"(PG-dt) · Fabijan 외 4.2 "SRMs Indicate Invalid Analysis" 의 "a selection bias that invalidates any causal inference" · 5.2 "Experiment Execution SRMs" 의 리다이렉트(FJ) · 다시 계산한 X² 25.60 · p 4.2e-07 · 0.26 · 0.61 · 1.95 · 8.1% · 14.2% · 64.2% · 반올림된 전환율로 낸 −2.51%p · +0.51%p · 79,863 × 3.53% ≈ 2,819 · (123 + 527)/2 = 325 · (138 + 530)/2 = 334 · 0 이 9,900개 · 1 이 100개일 때의 0.01 과 0.99(10배로 늘려도 같다) · 0.0027 × 1500 ≈ 4.05 · 가리키는 절(15 의 2절 · 적용 1절의 다섯 순서 · 12 의 4절 · 11 의 4절 · 25 의 뒷문 기준)이 실제로 있다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:294 | 사실 | "'나라마다 같은 가중'과 '나라-연도마다 같은 가중'이 −0.1%와 2.2%로 달라진 Reinhart–Rogoff 재현" → "성장률 평균이 2.2%에서 −0.1%로 달라진 Reinhart–Rogoff 재현 … 가중을 바꾼 것만으로는 2.2% → 1.9%였고, 수식 범위 누락과 연도 제외가 겹쳐 0.0%, 옮겨 적기 오류까지 더해 −0.1%가 됐다. 한 해만 남은 나라가 1/7 무게를 가진 것처럼, 구성 … 이 평균을 움직인 모양이다" | HAP Table 3(90% 이상 구간): "Country-year weighting, all data 2.2" · "Country weights only 1.9" · 셋이 겹치면 0.0 · 옮겨 적기 오류까지 −0.1. 가중만으로는 0.3%p 다(처음 고친 문장은 셋이 겹쳐 −0.1 이 된 것처럼 읽혀, 교차 대조 때 0.0 과 옮겨 적기 오류를 더 적었다) — 28 의 사건 3 과 핵심 문장도 "하나씩은 0.3%p 안팎"이라고 적는다 | 고침 |
| `2-summary.md`:165 · `3-answer.md`:62 | 이해 | "이름표가 `2026-10-01`로 하루 앞이 됐다" → "하루 전 날짜가 됐다" · 정답 8 의 "하루 앞선 날짜로 표시된다" → "하루 전 날짜로 표시된다" | "하루 앞"은 다음 날로도 읽힌다(10-02 의 묶음에 10-01 이 붙은 것이다). 묶음 04 가 17 에서 같은 말을 "하루 전"으로 고쳤다 | 고침 |
| `2-summary.md`:273 | 이해 | "(0-2절 (3)·(5))" → "(0-2절 (3) · SQL (5))" | 0-2절에는 번호 매긴 목록이 둘이다. Python 의 (5) 는 날짜 경계고, 구성비를 보는 것은 Python 의 (3) 과 SQL 의 (5)(`ROLLUP` 구성비)다. 같은 글의 다른 줄은 SQL 쪽을 "0-2절 SQL (3)"처럼 밝혀 적는다(323 · 490줄) | 고침 |
| `2-summary.md`:169 · `3-answer.md`:23 | 이해 | "큰 인스턴스 p99와 작은 인스턴스 p99의 중간값이다" → "… 의 한가운데(두 값의 평균)다"(두 곳) | 통계 글에서 "중간값"은 중앙값으로 읽힌다. 여기서 말하는 것은 두 p99 의 산술 평균이다(바로 뒤의 "크기 싸움" 풀이가 평균으로 계산한다 — (123 + 527)/2 = 325) | 고침 |
| `2-summary.md`:571 | 낡음 | ASA 보도자료의 주소 `…/asa/files/pdfs/P-ValueStatement.pdf` → `https://www.amstat.org/docs/default-source/amstat-documents/p-valuestatement.pdf` | 26 과 같다(옛 주소는 2026-12-23 에 404 안내 쪽으로 넘어간다) | 고침 |
| `2-summary.md`:107 ~ 123 · 152 ~ 161 | 구조 | 0-2절의 SQL 실험 출력의 번호((1) ~ (5))를 Python 실험의 번호((1) ~ (6))와 맞추거나 "S1 ~ S5"처럼 다른 꼴로 바꾸는 안 | 두 목록의 같은 번호가 다른 것을 가리킨다(Python (3) 부분군 반전 · (5) 날짜 경계 / SQL (3) 날짜 경계 · (5) 구성비). 본문이 대개 "SQL (3)"으로 밝혀 적지만 위 273줄처럼 헷갈린 곳이 나왔다. 질문 8 이 "`first_queries.sql` (3)"으로 번호를 쓰고 있어 바로 바꾸지 않았다 | 제안 |
| `2-summary.md`:117 ~ 118 · 152 ~ 161 | 사실 | `triage.py` (4)의 네 값(123 · 527 · 325 · 255 — 시드 7)과 SQL 실험의 출력은 다시 만들지 못했다(분포의 설정이 글에 없다 · PostgreSQL 을 돌리지 못한다) | 수끼리는 맞는다 — 평균 325 · 334.0 은 두 p99 의 평균이고, 합친 p99 가 작은 인스턴스의 p90 근처라는 풀이는 건수(9,000 : 1,000)에서 따라 나온다 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 3 · 문장 0 · 제안 1 · 확인하지 못함 1.

### 28-da-incidents

본 것: `2-summary.md` 411줄 · `1-question.md` 17줄 · `3-answer.md` 66줄.

대조해 맞은 것: Squire 초록의 두 문장(글자 그대로) · 52(1) · 125쪽부터(SQ) · 선거인단 523 : 8 · 총 531 · 과반 266 · Maine 5 · Vermont 3(NA) · 2차 출처의 수(1,000만 · 238만 · Landon 57.08% · 370명 · Roosevelt 60.8% · Gallup 5만 · 55.7% · Freedman 외 4판 pp. 335–336)가 글이 밝힌 2026-05-30 판에 그대로 있다(WP) · Lazer 외의 따옴표 여덟("more than double the proportion of doctor visits …" · 그림 설명의 두 문장 · "These errors are not randomly distributed …" · "find the best matches among 50 million search terms to fit 1152 data points" · "part flu detector, part winter detector" · "Google is also changing the data-generating process" · "a fairly simple projection forward …" · "All of these differences are statistically significant at P < 0.05") · 86개 변경(2012년 6 ~ 7월) · 2011년 6월 · 2012년 2월 · 45개 검색어 · MAE 0.486 · 0.311 · 0.232 · 두 모형의 구성 · "GFT engineers updated the algorithm in 2009" · 정답 3 의 "overfitting the small number of cases"(LZ) · HAP 의 날짜(April 15, 2013) · Table 1(4.1 · 2.8 · 2.8 · −0.1) · 초록의 두 대목 · "A coding error in the RR working spreadsheet entirely excludes five countries …" · 각주 5 · 세 나라의 빠진 연도 · 7.7 · 11.9 · −9.9 · 10.8 · −7.6 · −7.9 · 110 · 96 · 71("with only 71 country-years") · 7개국 · Table 2 의 열 줄과 합계(110 · 96 · 75) · 14.3% · 4.5% · Table 3 의 일곱 줄(2.2 · 1.9 · 1.9 · 1.9 · 0.3 · 0.0 · −0.1) · 38% ~ 117% · "RR does not indicate or discuss the decision" · "we follow RR in assuming that causation runs from public debt to GDP growth" · "We were unable to replicate the RR results from the publicly available country spreadsheet data"(HAP) · PHE 발표문의 따옴표 다섯 · 10-04 게시 · 10-05 "Added background information" · 표의 여덟 줄 · 합 15,841 · 11,968(75.6%) · 2,458(PHE) · `digest_sim.py` 의 이론값(61% · 52% · 39.4%) · "±0.3%p 남짓" · "22%p" · "±1.7%p 남짓".

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:26 | 질문정답 | "계절 밖(여름)에 온 2009년 H1N1 대유행을 완전히 놓쳤다" → "계절 밖에 온 2009년 H1N1 대유행을 완전히 놓쳤다" | LZ: "GFT completely missed the nonseasonal 2009 influenza A-H1N1 pandemic". 원문은 "nonseasonal"이라고만 하고 여름이라고 하지 않는다. 정리 글(110줄)도 "계절 밖의"로만 적는다 — "여름"은 이 글의 합성 실험(시험 1)의 설정이다 | 고침 |
| `2-summary.md`:258 ~ 261 | 사실 | "날짜별 표(원문 그대로)"의 네 칸 "1,415 · 3,049 · 4,133 · 4,786" → "1415 · 3049 · 4133 · 4786" | PHE 의 표는 이 네 수를 쉼표 없이 적는다("1415" · "3049" · "4133" · "4786"). "원문 그대로"라고 밝힌 표라 꼴을 맞췄다(아래의 계산 줄은 그대로) | 고침 |
| `2-summary.md`:47 | 낡음 | `[?]` 문단 끝에 덧붙임: "이 문서는 2026-11에 숫자가 고쳐져, 지금 판(2026-12-23 열람)은 Roosevelt의 실제 득표율을 62.5%로 적는다(발송 수·응답 수·Landon 57.08%·Gallup 55.7%는 그대로다). 이 노트의 60.8%는 2026-05-30 판의 값이다." | WP: 판 목록에 2026-11-19 "add source, update numbers" 가 있고, 지금 판은 "the official tally saw Roosevelt receive 62.5% of the popular vote", 2026-05-30 판은 "60.8% of the popular vote and 523 electoral votes" 다. 글의 링크는 지금 판으로 열린다. 어느 값이 맞는지는 1차 출처(NA 는 일반 투표의 수를 싣지 않는다)로 가리지 못해 글의 값은 그대로 두고 판의 차이만 적었다 | 고침 |
| `2-summary.md`:143 ~ 147 | 사실 | `gft_overfit.py` 의 다섯 줄(시드 2013)은 다시 만들지 못했다(시즌의 모양 · 잡음의 크기가 글에 없다) | 수끼리는 맞는다(관찰 줄 · 정답 3 · 4 가 출력과 같다) | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 제안 0 · 확인하지 못함 1.

### 이 묶음에서 되풀이된 꼴

- 색인 글(27)의 표 120줄은 수가 전부 leaf 와 맞았다. 어긋난 것은 표 밖의 이음 문장이었다 — 사건 글(28)의 한 줄 요약이 원문보다 넓었고(가중 하나가 2.2 → −0.1 을 만든 것처럼 적음), 같은 절 안의 두 번호 목록을 가리키는 번호가 섞였다.
- 열리지 않게 된 주소(ASA 의 옛 PDF 주소)가 두 주제에 남아 있었다. 2차 출처(Wikipedia)는 글이 판의 날짜를 밝혀 두었고, 그 사이 숫자가 바뀌었다 — 옛 판(`oldid`)을 받아 글의 값이 그 판의 것임을 확인했다.
- 정답이 정리 글에 없는 꾸밈("여름")을 원문의 말에 덧붙인 곳이 하나 있었다.

### 다음 묶음이 알아야 할 것

- `cs/data-analysis/` 의 스물여덟 주제를 모두 봤다. 남은 묶음은 없다.
- 앞선 묶음이 넘긴 둘(`26` 의 "연구 가설" · `27` 의 "하루 앞")은 이번에 고쳤다.
- 다른 영역에 알릴 것: `data-engineering/17-de-incidents` 의 `2-summary.md`:56 ~ 59 도 같은 PHE 표의 네 수를 쉼표를 넣어 적는다(원문은 쉼표가 없다 — 그 글이 "원문 그대로"라고 밝혔는지 그 영역에서 본다). ASA 의 옛 주소(`…/asa/files/pdfs/P-ValueStatement.pdf`)는 `cs/` 의 다른 영역 글에는 없었다.
