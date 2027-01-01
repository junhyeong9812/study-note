# testing/23-ci-test-strategy-selection-and-parallelism — CI 의 테스트 전략: 언제 무엇을 돌리고 어떻게 나눠 돌리나 — 정리 (힌트)

## 해결하는 문제

이 주제는 [09 불안정 테스트](../09-flaky-tests/2-summary.md)에서 이어진다(읽는 자리: 09 뒤). [01](../01-why-test-and-pyramid/2-summary.md)은 테스트를 크기와 범위로 나눴고, [engineering-practice/06](../../engineering-practice/06-ci-cd-pipelines/2-summary.md)은 "빠른 것을 커밋 단계에, 느린 것을 이후 단계에"까지 말했다. 09는 믿을 수 없는 테스트 하나를 어떻게 고치는지 다뤘다. 여기서는 그 셋을 **CI 의 운영 문제**로 묶는다. 테스트가 수천 개가 되면 변경마다 전부 돌릴 수 없으므로, 어느 단계에 무엇을 둘지(언제), 이 변경에는 어떤 테스트가 필요한지(무엇을), 고른 테스트를 몇 대에 어떻게 나눌지(어떻게)를 정해야 한다. 뒤로는 병합한 다음의 검증인 [19 운영에서의 테스트](../19-testing-in-production/2-summary.md)로 넘어간다.

변경마다 모든 테스트를 차례로 돌리는 방법은 두 수의 곱으로 자란다.

```text
  하루의 변경 수  ×  테스트 수  =  하루에 돌려야 하는 테스트 실행
        ↑               ↑
   사람이 늘면 는다   코드가 늘면 는다        → 둘 다 늘면 곱으로 는다

  조절할 수 있는 것은 셋
    언제     — 병합 전에 돌릴 것과 병합 뒤에 돌릴 것을 나눈다
    무엇을   — 이 변경이 건드릴 수 없는 테스트는 건너뛴다
    어떻게   — 고른 테스트를 여러 대에 나눠 동시에 돌린다
```

- Memon 외(2017)는 Google 이 한때 변경마다 테스트하려 했으나, 필요한 계산 자원이 변경이 들어오는 속도와 테스트의 수라는 두 선형 요인의 곱으로 자랐다고 적는다.
- 셋 다 무엇인가를 내주고 시간을 얻는다. "언제"는 병합 전에 잡을 결함의 일부를, "무엇을"은 고르기가 틀렸을 때의 놓침을, "어떻게"는 기계 시간을 내준다.

쉬운 예: 공항의 보안 검색이다.
- 승객 모두가 문형 탐지기를 지난다(빠르고 모두에게). 가방을 열어 보는 정밀 검색은 고른 사람만 받는다. 검색대는 여러 줄이고, 한 줄만 길면 그 줄의 끝 사람이 전체 대기 시간을 정한다.

똑같은 구조다.\
문형 탐지기가 병합 전의 빠른 테스트, 정밀 검색이 고른 테스트, 여러 줄의 검색대가 샤드다. 줄의 수를 늘려도 한 사람에게 걸리는 시간보다 빨라지지는 않는다.

실무 예:
- 병합 전 검사가 40분이라 개발자가 변경을 모아서 올린다([engineering-practice/06](../../engineering-practice/06-ci-cd-pipelines/2-summary.md)의 장애 5).
- CI 작업을 넷으로 나눴는데 셋은 3분에 끝나고 하나가 15분 걸린다.
- "바뀐 폴더의 테스트만" 돌리게 했더니, 공용 설정 파일을 고친 변경이 아무 테스트도 돌리지 않고 병합됐다.

## 동작·원리

### 1. 변경이 지나는 단계와 세 가지 조절

```text
  로컬 ──▶ presubmit ──▶ (병합 큐) ──▶ main ──▶ post-submit ──▶ 주기 실행(밤 · 몇 시간마다)
           빠르고 믿을 만한 것      병합 결과     영향받는 테스트 전부      전부 · 느린 E2E
           사람이 기다린다          를 검사       사람이 기다리지 않는다    고르기의 빈 곳을 메운다

  왼쪽일수록: 빨리 안다 · 원인 후보가 변경 하나다 · 돌릴 수 있는 양이 적다
  오른쪽일수록: 늦게 안다 · 원인 후보가 여럿이다 · 많이 돌릴 수 있다
```

- presubmit · post-submit 의 뜻과 병합 큐는 [engineering-practice/06](../../engineering-practice/06-ci-cd-pipelines/2-summary.md)에 있다. 이 글은 각 단계에 **어떤 테스트를 둘지 정하는 기준**을 다룬다.
- 같은 테스트라도 어느 단계에서 실패하느냐에 따라 값이 다르다. 왼쪽에서 실패하면 작성자가 자기 변경 하나만 보면 된다. 오른쪽에서 실패하면 그 사이에 들어온 변경 가운데 범인을 찾아야 한다(5절).

### 2. 언제 — presubmit 에는 빠르고 믿을 만한 것만

SWE@G 23장의 기준은 한 줄이다. presubmit 에는 "only fast, reliable ones". 이어서 맞바꿈을 적는다 — presubmit 에서 커버리지를 조금 잃는 것은 받아들일 수 있지만, 그러면 빠져나간 문제를 post-submit 에서 잡아야 하고 얼마간의 롤백을 받아들여야 한다.

| 물음 | presubmit 에 둔다 | post-submit · 주기 실행으로 보낸다 |
|---|---|---|
| 얼마나 걸리나 | 사람이 기다릴 수 있는 시간 안 | 그보다 길다 |
| 믿을 만한가 | 같은 코드에 같은 결과 | 가끔 실패한다 · 바깥 서비스에 기댄다 |
| 누구의 테스트인가 | 변경이 일어난 프로젝트의 것 | 멀리서 의존하는 다른 팀의 것 |

- 전부를 presubmit 에 두지 않는 까닭을 같은 장은 셋으로 든다. 너무 비싸다(기다리는 엔지니어의 시간). 자기 변경과 무관한 불안정한 실패에 막힌다. 그리고 검사하는 동안 저장소가 바뀌어 서로 다른 파일을 고친 두 변경이 함께 테스트를 깨뜨릴 수 있다(mid-air collision — 06 의 병합 큐가 푸는 문제).
- 믿을 수 없는 테스트를 presubmit 에 두면 비용이 사람 수만큼 곱해진다. 같은 장은 많은 엔지니어가 자기 변경과 무관한 같은 문제를 디버깅하게 되는 비용이 너무 크다고 적는다.
- Google 의 관측: presubmit(주로 그 프로젝트의 단위 테스트)을 지난 변경은 나머지 테스트도 지날 가능성이 매우 높다(95% 이상). 그래서 낙관적으로 먼저 병합하고, 영향받을 수 있는 테스트 전부는 병합 뒤에 비동기로 돌린다.
- 큰 테스트를 presubmit 에 두려면 먼저 믿을 만하게 만든다. *밀폐(hermetic) 테스트*는 바깥 의존 없이 스스로 갖춘 환경에서 도는 테스트다. 가짜 서버나 녹화해 둔 응답의 재생이 그 수단이다. Google Assistant 팀은 presubmit 을 밀폐로 옮겨 실행 시간을 14분의 1 로 줄였다. 옮기기 전에는 하루에 50건이 넘는 변경이 테스트 결과를 무시하고 지나가는 날도 있었다(같은 장).
- 단계를 하나 당기는 것만으로도 원인 후보가 줄어든다. Google Takeout 은 E2E 테스트를 "밤 배포 뒤"에서 "두 시간마다의 post-submit"으로 옮겨 범인 후보의 집합을 12분의 1 로 줄였다(같은 장).

### 3. 무엇을 — 테스트 선택

*테스트 선택(test selection)*은 변경 하나에 대해 돌릴 테스트의 부분집합을 고르는 일이다. 고르는 방법은 "틀릴 수 있나"로 둘로 나뉜다.

```text
  의존 그래프로 고르기 (안전한 쪽)                예측으로 고르기 (어림하는 쪽)

    money ◀── order ◀── api                       변경의 특징 + 테스트의 지난 결과
      ▲          ▲         ▲                              │
   money_test order_test api_test    report               ▼
                                     report_test     "이 변경에서 이 테스트가 실패할 확률"
   money 를 고치면: 화살표를 거꾸로 따라                    │
   닿는 테스트 셋. report_test 는 건너뛴다          확률이 낮은 테스트는 건너뛴다
   → 선언된 의존이 사실이면 놓치지 않는다          → 놓칠 수 있다. 대신 훨씬 적게 돌린다
```

- 의존 그래프로 고르기: 바뀐 파일에서 의존의 화살표를 거꾸로 따라가 닿는 테스트만 돌린다. SWE@G 23장은 TAP 이 변경마다 하류 의존 그래프를 분석해 돌릴 테스트를 정한다고 적는다. Bazel 에서는 `rdeps(전체, 바뀐 것)` 질의가 그 집합을 낸다.
- 이 방법의 보장은 **의존이 빠짐없이 선언돼 있다**는 조건에 달려 있다. Machalica 외(2019)는 빌드 시스템이 격리를 강제하기 때문에 이 방법이 영향받을 수 있는 테스트를 전부 찾는다고 적는다. 빌드가 모르는 입력(선언하지 않은 파일 · 환경 · 바깥 서비스)은 화살표가 없으므로 고르기가 보지 못한다.
- 안전하지만 많이 고른다. 같은 논문은 변경의 대다수가 파일 몇 개와 수백 줄만 고치는데도 의존으로 고른 테스트가 변경 하나에 10⁴ 개 규모라고 적는다. 공용 라이브러리는 많은 테스트의 조상이 되기 쉽다(해석).

그래서 덜 고르는 방법이 나왔다. 둘 다 "거의 실패하지 않는 테스트"를 덜 돌린다.

| 방법 | 고르는 기준 | 보고된 결과 |
|---|---|---|
| 의존 거리로 자르기(Memon 외 2017) | 바뀐 코드에서 의존 간선으로 10 넘게 떨어진 테스트는 건너뛴다 | 모의 실행에서 자원 42% 절약, 그 자료에서는 놓친 깨짐 0건 |
| 예측 선택(Machalica 외 2019) | 지난 결과로 학습한 분류기(그래디언트 부스팅 결정 트리)가 실패 확률을 낸다 | 의존으로 고른 것의 3분의 1 미만을 돌리고 인프라 비용 절반, 개별 테스트 실패의 95% 이상 · 결함 있는 변경의 99.9% 이상을 잡음 |

- 근거가 된 관측: Memon 외는 한 기간에 영향받은 테스트 550만 개 가운데 한 번이라도 실패한 것이 6만 3천 개뿐이었다고 적는다. 테스트마다의 이력을 보면 91.3%는 통과만 하고 한 번도 실패하지 않았고, 불안정한 것을 걸러 낸 뒤 실제 깨짐(또는 고침)을 찾은 테스트는 1.23%였다.
- 예측 선택은 **어림**이다. Machalica 외는 이 방법이 회귀를 잡았을 테스트를 고르지 못할 수 있다고 스스로 적는다. 그래서 몇 시간마다 main 에서 테스트 전부를 돌리는 단계를 따로 둔다(논문의 "Stabilization").
- 불안정 테스트는 학습 자료를 망친다. 같은 논문은 불안정한 결과로 학습하면 예측이 매우 나빠진다고 적는다. 고르기도 09 의 문제 위에 서 있다.
- 결과를 재사용하는 것도 고르기의 한 꼴이다. Bazel 의 `--cache_test_results` 는 기본값(auto)에서 테스트나 그 의존이 바뀐 경우처럼 정해진 몇 가지 때에만 다시 돌린다. 입력 해시로 결과를 찾는 원리는 [engineering-practice/07](../../engineering-practice/07-build-systems-and-reproducibility/2-summary.md)의 빌드 캐시와 같다.

### 실험: 의존 그래프로 고르기와 그 빈 곳 — Go 의 테스트 캐시

Go 의 `go test` 는 통과한 패키지의 결과를 캐시에 두고, 테스트 바이너리가 같고 그 테스트가 모듈 안에서 연 파일과 읽은 환경 변수가 그대로면 다시 돌리지 않는다(`go help test`). 패키지 넷으로 이것을 본다. `api → order → money` 로 의존하고 `report` 는 따로다. `report` 의 테스트 하나는 모듈 안의 `testdata/title.txt` 를, 다른 하나는 **모듈 밖**의 파일을 읽는다.

```go
// order/order.go
package order

import "shop/money"

func Total(price float64, qty int) int { return money.Round(price * float64(qty)) }
```

(실험, Go 1.27.1 linux/amd64, 2026-12-31) 단계마다 `go test ./...` 를 돌렸고 아래는 그 출력의 발췌다(1 · 3 · 5단계, 6단계를 한 번 더 돌린 것, `FAIL` 만 있는 줄, `exit` 줄을 뺐다). 단계 사이에 3초씩 쉬었다 — 고친 지 2초가 안 된 파일을 읽은 결과는 Go 가 캐시에 넣지 않는다(`cmd/go/internal/test/test.go` 의 `modTimeCutoff`).

```text
$ go test ./...   # 2 아무것도 안 바꿈
ok  	shop/api	(cached)
ok  	shop/money	(cached)
ok  	shop/order	(cached)
ok  	shop/report	(cached)
$ go test ./...   # 4 money.Round 를 반올림으로 바꿈
--- FAIL: TestReceipt (0.00s)
    api_test.go:7: got total=32
FAIL	shop/api	0.002s
--- FAIL: TestRound (0.00s)
    money_test.go:7: got 11
FAIL	shop/money	0.003s
--- FAIL: TestTotal (0.00s)
    order_test.go:7: got 32
FAIL	shop/order	0.003s
ok  	shop/report	(cached)
$ go test ./...   # 6 report/testdata/title.txt 에 빈칸 하나
ok  	shop/api	(cached)
ok  	shop/money	(cached)
ok  	shop/order	(cached)
ok  	shop/report	0.002s
$ go test ./...   # 7 모듈 밖 파일을 v2 로
ok  	shop/api	(cached)
ok  	shop/money	(cached)
ok  	shop/order	(cached)
ok  	shop/report	(cached)
$ go test -count=1 ./report
--- FAIL: TestOutside (0.00s)
    report_test.go:19: got "v2\n", <nil>
FAIL	shop/report	0.003s
```

- 4단계: `money` 를 고치자 그것에 의존하는 `order` · `api` 까지 다시 돌았고 `report` 는 건너뛰었다. 화살표를 거꾸로 따라간 집합 그대로다.
- 6단계: 코드는 그대로인데 테스트가 연 모듈 안의 파일이 바뀌자 `report` 만 다시 돌았다. 테스트가 읽은 파일도 입력으로 친 것이다. 다만 Go 는 그 파일의 내용이 아니라 크기와 고친 시각을 견준다(같은 `test.go` 의 `hashOpen`). 내용은 그대로 두고 `touch` 만 해도 `report` 는 다시 돌았다. 그래서 CI 가 저장소를 새로 받아 파일의 시각이 달라지면 이런 테스트는 캐시에 맞지 않을 수 있다(해석).
- 7단계: 모듈 밖의 파일이 바뀌었는데 `report` 는 `(cached)` 로 통과했다. 캐시를 끄고(`-count=1`) 돌리면 실패한다. **도구가 입력으로 알지 못하는 것이 바뀌면, 고르기는 실패할 테스트를 건너뛰고 초록을 낸다.**
- `money.go` 의 주석만 고친 단계(3)에서는 넷 다 `(cached)` 였다. 주석이 컴파일 결과를 바꾸지 않아 같은 테스트 바이너리로 본 것으로 읽힌다(해석).

### 4. 어떻게 — 샤딩과 병렬 실행

고른 테스트를 동시에 돌리는 자리는 둘이다. 한 기계 안에서 여러 프로세스 · 스레드로 돌리는 것과, 테스트 묶음을 여러 기계(CI 작업)로 쪼개는 것이다.

- *샤드(shard)*: 테스트 묶음을 나눈 조각 하나. 샤드마다 러너를 따로 띄우고, 러너는 "전체 몇 조각 가운데 몇 번째"를 받아 자기 몫만 돌린다.
  - 흔한 오해: 데이터베이스의 샤딩과 낱말만 같다. 여기서는 데이터가 아니라 테스트의 목록을 나눈다.

| 도구 | 나누는 단위와 방법 | 근거 |
|---|---|---|
| Bazel | 타깃의 `shard_count`(50 이하). 러너가 `TEST_TOTAL_SHARDS` · `TEST_SHARD_INDEX` 를 읽어 고른다 | Test encyclopedia |
| Node `node --test` | `--test-shard=<index>/<total>` — 정렬한 파일 목록에서 `index % total` | CLI 문서 · `runner.js`(v18.19.1) |
| Jest | `--shard=<index>/<count>` — 파일 경로의 SHA-1 로 정렬한 뒤 잘라 낸다 | CLI 문서 · `jest-test-sequencer` |
| pytest-xdist | `-n` 개의 워커. 기본 `--dist load` 는 남은 테스트를 빈 워커에 보낸다 | 배포 문서 |
| Gradle | `maxParallelForks`(기본 1) — 1보다 크게 두면 테스트를 여러 프로세스로 나눠 돌린다 | Testing in Java |
| Go | `-p`(패키지끼리, 기본 GOMAXPROCS) · `-parallel`(`t.Parallel` 을 부른 테스트끼리) | `go help build` · `go help testflag` |
| CircleCI | `--split-by=timings` — 지난 실행의 소요 시간으로 나눈다. 기록이 없으면 이름으로 | 테스트 분할 문서 |

나누는 방법에서 갈리는 것은 **무엇을 고르게 하느냐**다. 개수를 고르게 하는 방법(차례대로 · 해시)은 기록이 없어도 되고 샤드마다 스스로 계산할 수 있다. 하지만 전체가 끝나는 시각은 가장 느린 샤드가 정하고, 테스트의 소요 시간은 고르지 않다.

```text
  전체가 끝나는 시각 = 준비 시간 + 가장 느린 샤드의 테스트 시간
  가장 느린 샤드의 테스트 시간 ≥ max( 테스트 시간의 합 ÷ 샤드 수 ,  가장 긴 테스트 하나 )
```

- 아래의 하한은 산수다. 샤드 하나는 적어도 평균만큼은 맡고, 가장 긴 테스트는 쪼갤 수 없다. 그래서 샤드를 늘려 얻는 것에는 끝이 있다.
- 소요 시간으로 나누는 쉬운 방법은 탐욕이다 — 긴 것부터 차례로, 그때 가장 가벼운 샤드에 넣는다([algorithm/23](../../algorithm/23-greedy/2-summary.md)).
- 같은 워커에 묶어야 하는 테스트가 있다. pytest-xdist 의 `--dist loadscope` · `loadfile` 은 모듈 · 클래스 · 파일 단위로 묶어 한 워커에 보낸다. 비싼 픽스처를 한 번만 만들려는 것이다. 묶음이 클수록 고르게 나누기는 어려워진다.
- 병렬 실행은 숨어 있던 공유 상태를 드러낸다. Gradle 문서는 `maxParallelForks` 를 올릴 때 테스트가 서로 격리돼 있는지 확인하라고 하고, 파일 시스템을 쓰는 테스트가 간헐적 실패를 내기 쉽다고 적는다. 원인과 처방은 [09](../09-flaky-tests/2-summary.md)의 장애 5 와 [11](../11-test-data-and-fixtures/2-summary.md)이다.

### 실험: 개수로 나누기와 시간으로 나누기 — Node 의 `--test-shard`

테스트 파일 12개를 만들었다. 파일 하나가 `setTimeout` 하나이고 기다리는 시간은 아래와 같다. 샤드 셋을 동시에 띄우고, 샤드 안에서는 한 번에 파일 하나만 돌게 했다(`--test-concurrency=1`).

```text
  cart 100   coupon 100   db_inventory 2000   db_order 3000   db_payment 2500   money 100
  parser 200   price 100   render 300   search_e2e 4000   tax 100   user 200        (ms, 합 12.7 s)
```

(실험, Node v18.19.1 · Linux 7.0 · 24코어, 2026-12-31) 세 번 돌려 0.1초 단위까지 같았다.

```text
[--test-shard=i/3]
  shard 1: 파일 4개  예상  7.3s  실제  8.0s  exit=0  cart db_order parser search_e2e
  shard 2: 파일 4개  예상  2.8s  실제  3.5s  exit=0  coupon db_payment price tax
  shard 3: 파일 4개  예상  2.6s  실제  3.3s  exit=0  db_inventory money render user
  전체가 끝난 시각(가장 느린 샤드): 8.0s
[소요 시간으로 나눔]
  shard 1: 파일 2개  예상  4.1s  실제  4.5s  exit=0  search_e2e price
  shard 2: 파일 8개  예상  4.1s  실제  5.3s  exit=0  db_order render parser user cart coupon money tax
  shard 3: 파일 2개  예상  4.5s  실제  4.9s  exit=0  db_payment db_inventory
  전체가 끝난 시각(가장 느린 샤드): 5.3s
하한: max(합/3, 가장 긴 파일) = max(4.2, 4.0) s
```

- 러너의 샤딩은 파일을 네 개씩 고르게 나눴지만, 긴 파일 둘이 한 샤드에 모여 8.0초가 걸렸다. 나머지 두 샤드는 3초대에 끝나고 기다렸다.
- 소요 시간으로 나누니 5.3초였다. 파일 수는 2 · 8 · 2 로 고르지 않다.
- 예상과 실제의 차이는 파일마다 0.15초쯤 드는 프로세스 시작 비용이다(파일 8개인 샤드가 1.2초 늦다). 기록한 시간에 들어 있지 않은 고정 비용이 있으면, 작은 것을 많이 맡은 샤드가 예상보다 늦는다.

### 실험: 샤드를 늘리면 무엇이 줄고 무엇이 느나 (계산)

테스트 400개의 소요 시간을 로그정규 분포에서 뽑아(짧은 것이 많고 긴 것이 조금), 나누는 방법과 샤드 수를 바꿔 **계산**했다. 실행한 것이 아니다. 샤드 하나를 띄우는 준비 시간(체크아웃 · 의존성 · 빌드)은 90초로 두었다(예시).

(실험, Python 3.12 — 시드 고정 계산, 2026-12-31)

```text
테스트 400개  합 1268s  중앙값 1.12s  가장 긴 것 86s  가장 긴 20개의 합 517s (41%)

샤드 8개 — 나누는 법마다 가장 느린 샤드 / 가장 빠른 샤드 (테스트 시간만)
  차례대로 돌아가며(index % m)          240.6s /  103.8s
  소요 시간으로(긴 것부터 가벼운 샤드에)        158.5s /  158.4s
  낡은 소요 시간으로                    207.2s /  131.6s
  하한 max(합/m, 가장 긴 것) = 158.4s

샤드 수를 늘릴 때 (소요 시간으로 나눔, 샤드마다 준비 90s)
  샤드   기다리는 시간   기계 시간의 합   한 줄 대비 빨라짐
    1        1358s          1358s         1.0배
    2         724s          1448s         1.9배
    4         407s          1628s         3.3배
    8         248s          1988s         5.5배
   16         176s          2708s         7.7배
   32         176s          4148s         7.7배
   64         176s          7028s         7.7배
```

- 개수로 나누면 가장 느린 샤드가 하한의 1.5배(240.6초)였고, 소요 시간으로 나누면 하한에 붙었다.
- "낡은 소요 시간"은 지금 가장 긴 다섯 개가 느려지기 전의 값(8분의 1)으로 적혀 있는 경우다. 기록이 실제와 달라지면 시간으로 나눠도 다시 한쪽으로 쏠린다.
- 샤드 16개부터 기다리는 시간이 176초에서 멈춘다. 176 = 준비 90 + 가장 긴 테스트 86 이다. 그 뒤로 늘리는 샤드는 기계 시간만 쓴다(32개면 한 줄의 3배).
- 준비 시간은 샤드 수만큼 곱해진다. 기다리는 시간이 하한(준비 + 가장 긴 테스트)에 가까워졌으면 샤드를 늘릴 것이 아니라 그 둘을 줄여야 한다.

### 5. 묶어서 돌리기와 범인 찾기

post-submit 에서도 변경마다 따로 돌릴 수 없으면 여러 변경을 **묶어** 한 번 돌린다. 통과하면 한 번의 실행으로 여러 변경을 확인한 것이고, 실패하면 묶음 안에서 범인을 찾아야 한다.

- Memon 외(2017): TAP 은 하루를 *마일스톤*으로 나눠, 지난 마일스톤 뒤에 들어온 변경을 한데 묶어 영향받는 테스트를 돌린다. 바쁜 시간에는 대략 45분마다 끊는다. 평균 초당 한 번꼴로 커밋이 들어오기 때문이다.
- SWE@G 23장: 묶음은 실행을 줄이지만 어느 변경이 테스트를 깨뜨렸는지를 가린다. TAP 은 실패한 묶음을 변경 하나씩으로 쪼개 다시 돌리고, 개발자는 묶음을 이분 탐색하는 도구를 쓴다. 범인이라는 확신이 높으면 TAP 이 그 변경을 자동으로 롤백한다.
- 이분 탐색의 원리는 [engineering-practice/06](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) · [algorithm/06](../../algorithm/06-binary-search/2-summary.md)에 있다. 변경 16개면 실행 4번에 범인 하나를 찾는다.
- 이 탐색은 "범인이 없으면 통과한다"를 전제한다. 불안정 테스트가 그 전제를 깬다. Micco(2016)는 Google 의 post-submit 에서 통과에서 실패로 바뀐 전이의 약 84%에 불안정 테스트가 끼어 있었다고 적는다.

### 실험: 불안정 테스트가 범인 찾기를 틀리게 한다 (계산)

변경 16개의 묶음에 범인이 하나 있고, 테스트는 범인이 없어도 확률 p 로 실패한다고 두었다. 묶음이 실패한 뒤 이분 탐색으로 범인을 찾는 것을 20만 번씩 **무작위 시행으로 계산**했다. "확인 3"은 실패를 세 번 연달아 봐야 실패로 치는 규칙이다.

(실험, Python 3.12 — 시드 고정 계산, 2026-12-31)

```text
  불안정 비율   확인 횟수   평균 실행 수   엉뚱한 변경을 지목한 비율
      0.0%      1          4.00          0.00%
      1.5%      1          4.00          3.02%
      1.5%      3          8.03          0.00%
      5.0%      1          4.00          9.60%
      5.0%      3          8.10          0.03%
     20.0%      1          4.00         34.41%
     20.0%      3          8.46          1.58%
  (하나씩 다 돌리면 실행 16번)
```

- 실패율 1.5%인 테스트 하나로도 서른 번에 한 번은 엉뚱한 변경을 지목한다. 탐색의 걸음마다 틀릴 기회가 있어서다.
- 실패를 다시 확인하면 잘못 지목하는 일은 줄지만 실행이 두 배로 든다. 묶어서 아낀 실행을 불안정 테스트가 도로 가져간다.
- 자동 롤백은 지목이 맞을 때만 이득이다. SWE@G 23장도 불안정 테스트가 흔해 실패가 진짜라고 확신하기 쉽지 않다고 적고, 자동 롤백에는 "확신이 높을 때"라는 조건을 붙인다.

### 6. 격리 대기열 — 병합을 막는 줄에서 빼되 계속 돌린다

불안정 테스트의 원인과 격리의 조건(담당자 · 기한 · 상한)은 [09](../09-flaky-tests/2-summary.md)의 적용 4절이 다뤘다. 여기서는 격리가 CI 의 어느 자리에 놓이는지만 본다.

```text
  presubmit(병합을 막는다)          격리 대기열(병합을 막지 않는다)
  ┌────────────────────┐   실패율이   ┌─────────────────────────────┐
  │ 믿을 만한 테스트     │ ──기준 넘음─▶│ 계속 돌린다 · 결과를 모은다     │
  │                    │ ◀─고쳐짐──── │ 버그 · 담당자 · 기한이 붙어 있다 │
  └────────────────────┘   N번 연속   └─────────────────────────────┘
                            통과
```

- *격리 대기열*: 병합을 막는 검사에서는 뺐지만 삭제하지 않고 따로 계속 돌리는 테스트의 목록. 줄(대기열)이라고 부르는 까닭은 들어온 것이 고쳐져 나가야 하기 때문이다.
- SWE@G 23장은 불안정성을 조사하고 고치는 동안 그런 테스트를 presubmit 에서 잠시 빼 주는 도구를 쓰는 팀이 있다고 적는다. 비활성화한 테스트는 버그 목록(hotlist)으로 추적하고, 이 목록이 "꺼진 낡은 테스트가 쌓여 가는 더미"가 되지 않게 하라고 한다.
- 나가는 조건은 원래의 실패율에 견줘 정한다. 가끔 실패하는 테스트는 고치지 않아도 대개 통과하기 때문이다. 실패율이 1.5%면 아무것도 고치지 않아도 열 번 연속 통과할 확률이 86%이고, 200번이면 5%다(실행끼리 독립이라고 본 산수).
- Takeout 팀은 실패로 표시해 둔 테스트가 정해 둔 시간보다 오래 통과하면 표시를 지우라고 알리게 했다. 하지만 불안정하다고 표시한 테스트는 통과해도 이 알림을 내지 않게 예외로 두었다(같은 장).
- 재시도는 격리와 다르다. Bazel 의 `flaky = True` 는 테스트를 세 번까지 돌려 세 번 다 실패해야 실패로 치는데, 문서는 이 속성을 쓰지 말라고 권한다. 재시도는 병합을 막는 줄에 남긴 채 신호를 흐리고, 격리는 줄에서 빼고 신호를 따로 모은다. 재시도가 가리는 것은 09 의 5절.

## 쓰이는 자료구조·알고리즘

- **의존 그래프의 역방향 도달** — 바뀐 노드에서 간선을 거꾸로 따라가 닿는 테스트의 집합. 그래프 탐색이다([algorithm/11](../../algorithm/11-bfs/2-summary.md) · [algorithm/12](../../algorithm/12-dfs/2-summary.md)). 증분 빌드의 "영향 범위"와 같은 계산이다([engineering-practice/07](../../engineering-practice/07-build-systems-and-reproducibility/2-summary.md)).
- **입력 해시로 결과 찾기** — 입력에서 만든 키가 같으면 지난 결과를 쓴다. Go 의 키는 테스트 바이너리, 읽은 환경 변수, 모듈 안에서 연 파일의 크기와 고친 시각으로 만든다. 키에서 빠진 입력이 있으면 틀린 결과를 조용히 꺼낸다(07 의 캐시 오염과 같은 꼴).
- **여러 기계에 일 나누기** — 가장 느린 기계의 끝 시각을 줄이는 문제다. 가장 좋은 나눔을 찾는 대신 "긴 것부터 가장 가벼운 곳에"라는 탐욕으로 어림한다([algorithm/23](../../algorithm/23-greedy/2-summary.md)).
- **이분 탐색** — 묶음 안의 범인 찾기([algorithm/06](../../algorithm/06-binary-search/2-summary.md)). 답이 단조(범인 뒤로는 늘 실패)라는 전제가 필요하다.
- **이진 분류기** — 예측 선택은 (변경, 테스트) 짝마다 실패 확률을 내는 분류기이고, 잘라 내는 값이 "덜 돌림"과 "놓침"을 맞바꾼다.

## 적용 — 풀어나가는 법

### 1. 차례 — 증상에서 조절 값으로

1. 증상을 숫자로 적는다. presubmit 이 끝나기까지의 시간, 그 가운데 준비 시간, 가장 긴 테스트 하나, 재실행으로 초록이 된 비율.
2. 느린 까닭을 가른다. 테스트의 합이 큰가(→ 나눈다 · 고른다), 가장 긴 것 하나가 큰가(→ 그 테스트를 쪼개거나 뒤 단계로 보낸다), 준비가 큰가(→ 캐시 · 이미지).
3. 믿을 수 없는 것을 먼저 뺀다. 불안정한 것은 격리 대기열로, 바깥 서비스에 기대는 것은 post-submit 으로.
4. 그다음에 나눈다. 소요 시간의 기록이 있으면 그것으로, 없으면 개수로 시작해 기록을 쌓는다.
5. 고르기는 맨 나중이다. 켜기 전에 "전부 돌리는 주기 실행"을 먼저 둔다.

### 2. 설정의 예

```yaml
# GitHub Actions — 샤드 넷. 한 샤드가 실패해도 나머지의 결과를 본다
jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        shard: [1, 2, 3, 4]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: node --test --test-shard=${{ matrix.shard }}/4
```

- `fail-fast` 의 기본값은 `true` 다. 매트릭스의 작업 하나가 실패하면 진행 중이거나 기다리는 나머지 작업을 취소한다(GitHub 문서). 샤드로 나눈 테스트에서는 다른 샤드의 실패 목록을 보지 못하게 되므로 끈다.
- 격리 대기열을 작업으로 만들 때는 `continue-on-error: true` 를 그 작업에만 건다. 같은 문서에 따르면 이 작업이 실패해도 매트릭스의 다른 작업은 계속 돌고 워크플로 실행은 통과할 수 있다.

```kotlin
// Gradle(Kotlin DSL) — presubmit 은 빠른 것만, 한 기계 안에서 프로세스 넷
tasks.test {
    useJUnitPlatform { excludeTags("slow", "quarantine") }
    maxParallelForks = 4
}
```

- 이 두 설정은 문서의 예를 줄인 것이고 이 글에서 실행하지 않았다. Node 의 샤딩과 Go 의 캐시는 위 실험에서 돌렸다.

### 3. 고르기를 켜기 전에 확인할 것

| 확인 | 까닭 |
|---|---|
| 테스트의 입력이 도구에 보이는가 — 설정 파일, 환경 변수, 저장소 밖의 파일, 바깥 서비스 | 보이지 않는 입력이 바뀌면 건너뛴다(실험의 7단계) |
| 전부 돌리는 주기 실행이 있는가 | 고르기가 틀린 것을 잡을 마지막 자리다 |
| 주기 실행이 잡은 실패를 "고르기가 놓친 것"으로 따로 세는가 | 놓친 비율을 모르면 고르기를 믿을지 정할 수 없다 |
| 공용 파일(빌드 설정 · 잠금 파일 · CI 설정)이 바뀌면 전부 돌리는가 | 의존으로 선언되지 않기 쉬운 자리다 |

### 4. 건강을 보는 숫자

| 보는 것 | 뜻 |
|---|---|
| 가장 느린 샤드 ÷ 가장 빠른 샤드 | 1에서 멀면 나눔이 쏠렸다 |
| 기다리는 시간 − 준비 시간 − 가장 긴 테스트 | 0에 가까우면 샤드를 더 늘려도 소용없다 |
| post-submit 에서 처음 빨개진 실패 가운데 presubmit 이 돌리지 않은 테스트의 비율 | presubmit 이 내준 커버리지의 실제 값 |
| 격리 대기열의 길이와 가장 오래된 항목의 나이 | 늘기만 하면 사실상 삭제다([09](../09-flaky-tests/2-summary.md)) |

## 장애 시나리오와 대처

### 1. 고르기가 실패할 테스트를 건너뛰었다 — 선언되지 않은 의존

- **현상**: 공용 설정 파일을 고친 변경이 초록으로 병합됐고, 다음 날 주기 실행에서 통합 테스트 수십 개가 빨갛다.
- **보이는 형태**: 그 변경의 CI 기록에 테스트가 "건너뜀" 또는 `(cached)` 로 찍혀 있다. 캐시를 끄고 돌리면 실패한다.
- **원인**: 테스트가 읽는 것을 도구가 입력으로 알지 못했다. 실험에서 모듈 밖 파일을 읽는 테스트는 파일이 바뀐 뒤에도 `(cached)` 로 통과했다.
- **대처**: 입력을 선언한다(저장소 안으로 옮기거나 빌드 규칙의 입력에 넣는다). 공용 파일이 바뀌면 전부 돌린다. 주기 실행을 고르기 없이 둔다.

### 2. 샤드 하나가 전체 시간을 정한다

- **현상**: 작업을 여덟으로 나눴는데 병합까지의 시간이 거의 줄지 않는다.
- **보이는 형태**: 일곱은 몇 분에 끝나고 하나가 길다. 또는 여덟이 고른데도 한 줄 때의 절반 근처에서 멈춘다.
- **원인**: 개수로 나눠 긴 테스트가 한 샤드에 모였다(Node 실험: 8.0초 대 5.3초). 또는 준비 시간과 가장 긴 테스트 하나가 하한을 정했다(계산: 16개부터 176초).
- **대처**: 소요 시간으로 나누고 기록을 실행마다 갱신한다. 가장 긴 테스트를 쪼개거나 뒤 단계로 보낸다. 준비 시간을 줄인다. 그 뒤에 샤드 수를 정한다.

### 3. 건너뛴 검사 때문에 병합이 막히거나 열린다

- **현상**: 문서만 고친 PR 이 병합되지 않는다. 또는 테스트 작업이 돌지 않았는데 병합됐다.
- **보이는 형태**: 필수 검사가 "Pending"에 머문다. 또는 필수 검사가 "Success"인데 로그가 없다.
- **원인**: GitHub 문서에 따르면 경로 필터로 **워크플로**가 건너뛰어지면 그 검사는 "Pending"으로 남아 병합을 막는다. 반대로 건너뛴 **작업**은 상태를 "Success"로 알리고, 필수 검사여도 병합을 막지 않는다.
- **대처**: 필수 검사의 워크플로는 경로 필터로 건너뛰지 않는다(GitHub 문서의 권고). 워크플로는 늘 돌리고, 그 안에서 돌릴 테스트를 고른다. 건너뛴 작업이 "통과"로 보인다는 것을 알고 조건을 쓴다.

### 4. 나눠 돌린 뒤로 가끔 실패한다

- **현상**: 샤딩이나 병렬 실행을 켠 주부터 재실행하면 통과하는 실패가 늘었다.
- **보이는 형태**: 실패하는 테스트가 실행마다 다르다. 포트 · 임시 파일 · 같은 DB 행의 충돌 메시지.
- **원인**: 한 줄로 돌 때는 드러나지 않던 공유 자원과 순서 의존이다. 샤드가 바뀌면 함께 도는 이웃과 차례가 바뀐다.
- **대처**: 테스트마다 자원을 따로 쓴다([11](../11-test-data-and-fixtures/2-summary.md) · [09](../09-flaky-tests/2-summary.md) 장애 5). 고치는 동안에는 그 테스트를 격리 대기열에 넣고, 재시도로 덮지 않는다.

### 5. post-submit 의 빨강과 격리 대기열을 아무도 보지 않는다

- **현상**: presubmit 은 빠르고 초록인데, 운영에서 E2E 테스트가 잡았어야 할 결함이 난다.
- **보이는 형태**: post-submit 이 며칠째 빨갛다. 격리 대기열에 몇 달 된 항목이 있다.
- **원인**: 느리고 불안정한 테스트를 뒤로 보냈지만 뒤 단계의 실패를 받을 사람과 절차가 없다. SWE@G 23장은 밀폐하지 않은 테스트를 post-submit 으로 보낸 뒤 실패가 거기에 쌓였고, 일부 팀은 그냥 꺼 버려 운영 장애로 이어질 수 있다고 적는다.
- **대처**: post-submit 의 실패에 담당(당번)과 버그 등록을 붙인다. 격리 대기열에 상한과 기한을 둔다. 릴리스를 막는 것과 아닌 것을 나눠 앞의 것은 바로 고친다.

### 6. 엉뚱한 변경이 범인으로 지목돼 롤백됐다

- **현상**: 자동 롤백이 문서 오타를 고친 변경을 되돌렸다.
- **보이는 형태**: 묶음의 실패를 이분 탐색한 기록에서, 범인이 없는 절반에서 테스트가 한 번 실패했다.
- **원인**: 불안정 테스트가 "범인이 없으면 통과"를 깼다. 계산에서 실패율 5%면 열 번에 한 번꼴로 틀렸다.
- **대처**: 실패를 다시 확인한 뒤에만 지목한다(실행은 두 배). 불안정 비율이 높은 테스트는 범인 찾기의 신호에서 뺀다. 자동 롤백에는 확신의 기준을 둔다.

## 핵심 문장

- 변경 수와 테스트 수가 함께 늘면 "변경마다 전부"는 곱으로 자란다. 조절할 것은 언제 · 무엇을 · 어떻게 셋이다.
- presubmit 에는 빠르고 믿을 만한 것만 둔다. 내준 커버리지는 post-submit 과 롤백으로 갚는다.
- 의존 그래프로 고르기는 선언된 의존이 사실일 때만 안전하다. 예측으로 고르기는 덜 돌리는 대신 놓칠 수 있어, 전부 돌리는 주기 실행이 뒤에 있어야 한다.
- 나눠 돌린 전체 시간은 가장 느린 샤드가 정한다. 준비 시간과 가장 긴 테스트 하나가 하한이고, 그 뒤의 샤드는 기계 시간만 쓴다.
- 묶어서 돌리면 실행은 줄고 범인은 가려진다. 불안정 테스트는 범인 찾기를 틀리게 한다.
- 격리 대기열은 병합을 막는 줄에서 뺀 것이지 지운 것이 아니다. 계속 돌리고, 나가는 조건을 둔다.

## 관련 주제·근거

- 선행
  - [01-why-test-and-pyramid](../01-why-test-and-pyramid/2-summary.md) — 테스트의 크기와 범위
  - [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) — presubmit · post-submit 의 뜻, 병합 큐, 파이프라인 DAG
  - [09-flaky-tests](../09-flaky-tests/2-summary.md) — 불안정 테스트의 원인, 재시도가 가리는 것, 격리의 조건
- 후속·연결
  - [19-testing-in-production](../19-testing-in-production/2-summary.md) — 병합과 배포 뒤의 검증
  - [11-test-data-and-fixtures](../11-test-data-and-fixtures/2-summary.md) — 병렬 실행에서 테스트 자료를 격리하는 법
  - [20-test-symptom-index](../20-test-symptom-index/2-summary.md) — "테스트가 느리다" · "CI 가 가끔 실패한다"의 갈래
  - [engineering-practice/07-build-systems-and-reproducibility](../../engineering-practice/07-build-systems-and-reproducibility/2-summary.md) — 입력 해시와 캐시, 영향 범위
  - [engineering-practice/09-dora-metrics](../../engineering-practice/09-dora-metrics/2-summary.md) — 변경 리드 타임
  - [algorithm/23-greedy](../../algorithm/23-greedy/2-summary.md) · [algorithm/06-binary-search](../../algorithm/06-binary-search/2-summary.md) · [algorithm/11-bfs](../../algorithm/11-bfs/2-summary.md) · [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md)
- 책·논문·원저자의 글
  - T. Winters · T. Manshreck · H. Wright 편, 『Software Engineering at Google』(2020) 23장 "Continuous Integration"(R. Tannenbaum) — "only fast, reliable ones", presubmit 의 커버리지와 롤백, 95%+, mid-air collision, TAP 의 의존 그래프 · 묶음 · 범인 찾기 · 자동 롤백, 밀폐 테스트(14분의 1), Takeout(12분의 1 · 표시의 자동 정리와 불안정 테스트의 예외), hotlist <https://abseil.io/resources/swe-book/html/ch23.html>
  - A. Memon 외, "Taming Google-Scale Continuous Testing", ICSE-SEIP 2017 — 자원의 곱, 마일스톤(45분), 550만 가운데 6만 3천, 1.23%, 의존 거리 10, 42% <https://research.google.com/pubs/archive/45861.pdf>
  - M. Machalica 외, "Predictive Test Selection"(arXiv 1810.05286v2, 2019-05-29) — 의존으로 고른 10⁴ 개, 3분의 1 미만 · 비용 절반 · 95% · 99.9%, 어림이라는 점, 불안정성과 학습, Stabilization <https://arxiv.org/abs/1810.05286>
  - J. Micco, "Flaky Tests at Google and How We Mitigate Them"(2016-05-27) — 통과에서 실패로의 전이의 84% <https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html>
- 문서(2026-12-31 확인)
  - Bazel "Test encyclopedia"(Test sharding) · "Common definitions"(`shard_count` · `flaky`) · "Command-Line Reference"(`--cache_test_results` · `--test_sharding_strategy`) · "Query language"(`rdeps`) <https://bazel.build/reference/test-encyclopedia> · <https://bazel.build/reference/be/common-definitions>
  - Node.js CLI `--test-shard`(v18.19.0 · v20.5.0 부터)와 `lib/internal/test_runner/runner.js`(v18.19.1) <https://nodejs.org/api/cli.html#--test-shard>
  - Jest CLI `--shard` 와 `packages/jest-test-sequencer/src/index.ts` <https://jestjs.io/docs/cli#--shard>
  - pytest-xdist "Running tests across multiple CPUs"(`--dist` 의 방식들) <https://pytest-xdist.readthedocs.io/en/stable/distribution.html>
  - Gradle User Manual "Testing in Java & JVM projects"(`maxParallelForks` · `forkEvery` · `includeTags`) <https://docs.gradle.org/current/userguide/java_testing.html>
  - Go `go help test`(테스트 캐시의 규칙)과 `cmd/go/internal/test/test.go`(`hashOpen` · `modTimeCutoff`) · `go help testflag`(`-parallel` · `-shuffle`) · `go help build`(`-p`) — Go 1.27.1 의 출력
  - CircleCI "Use the CircleCI CLI to split tests"(소요 시간으로 나누기, 기록이 없을 때) <https://circleci.com/docs/guides/optimize/use-the-circleci-cli-to-split-tests/>
  - GitHub Docs — 매트릭스의 `fail-fast` · `max-parallel` · `continue-on-error`, "Skipping workflow runs"(건너뛴 워크플로의 Pending), 건너뛴 작업의 Success <https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations> · <https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs> · <https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions>. 건너뛸 수 있는 워크플로를 필수로 두지 말라는 권고는 "Troubleshooting required status checks"
- 실험 목록(리눅스 7.0 · Ubuntu 24.04 · 24코어, 2026-12-31. 실험 코드는 이 저장소에 싣지 않았다)
  - Go 1.27.1 — 패키지 넷(`api → order → money`, `report`)에서 `go test ./...` 를 일곱 단계로: 그대로 · 주석만 고침 · 동작을 고침 · 되돌림 · 모듈 안 파일 · 모듈 밖 파일, 마지막에 `-count=1`
  - Node v18.19.1 — 테스트 파일 12개(100 ~ 4,000 ms)를 `--test-shard=i/3` 과 소요 시간으로 나눈 목록으로 각각 세 번(8.0초 대 5.3초)
  - Python 3.12(계산) — 테스트 400개의 로그정규 소요 시간을 나누는 법 셋 · 샤드 수 1 ~ 64 로, 변경 16개 묶음의 이분 탐색을 불안정 비율 0 ~ 20%로 20만 번씩
  - 돌리지 않은 것: Bazel · Jest · pytest-xdist · Gradle · CircleCI · GitHub Actions(문서와 소스의 설명을 옮겼다)
