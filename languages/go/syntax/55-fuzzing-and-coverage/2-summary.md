# go/syntax/55 — 퍼징과 커버리지 — 정리 (힌트)

이 주제는 [49번 `testing`](../49-testing-table-driven-t-run-cleanup-and-parallel/)에서 이어진다. 49번은 사람이 고른 입력을 표로 접어 하위 테스트로 돌리는 법을 보였고, 맨 끝에 「퍼징(`FuzzXxx` · `f.Add`)은 같은 `testing` 패키지지만 이 묶음 밖」이라고 적었다. 이 편이 그 자리를 메운다 — 입력을 기계가 만들게 하는 `go test -fuzz` 와, 테스트가 어느 문장을 실행했는지 세는 `go test -cover` 다. 퍼징이 어떻게 입력을 찾는가(커버리지 유도 · 말뭉치 · 오라클)는 [`cs/testing/22`](../../../../cs/testing/22-fuzzing-and-sanitizers/), 커버리지 수치가 무엇을 말해 주고 무엇을 말해 주지 못하는가는 [`cs/testing/16`](../../../../cs/testing/16-coverage-and-its-limits/)이 정본이다. 이 편은 Go 의 도구가 그것을 어떤 명령과 파일로 내놓고, 어디서 「돌린 줄 알았는데 돌지 않은」 일이 생기는가로 좁힌다. 53번 · 54번에 이어 [34번 `context`](../34-context-cancellation-deadlines-and-values/) 뒤에 읽는 묶음의 마지막 편이다.

핵심 확인 방법은 **명령 한 줄과 그 출력 · 그 뒤에 생긴 파일**이다. 같은 패키지에 `go test` 를 플래그만 바꿔 돌리고, 하위 테스트의 이름 · `testdata/fuzz` 와 빌드 캐시에 생긴 파일 · 커버리지 프로파일의 줄을 견줬다.

## 이 갈래가 쓰는 세 층

| 층 | 뜻 | 이 주제에서 |
|---|---|---|
| **명세 보장** | Go 명세가 약속한 것 | 없다 — 이 주제는 `testing` 패키지와 `go` 명령의 계약이다. 「`&&` 와 `\|\|` 의 오른쪽은 왼쪽이 정하지 못할 때만 계산된다」만 명세의 일이다 |
| ★ **표준 라이브러리와 `go` 명령의 계약** | `go doc testing` · `go help testflag` · 공식 문서가 적은 것 | 퍼즈 테스트 하나에 타깃 하나 · 인자의 타입 목록 · `-fuzz` 없이는 시드만 돈다 · `-fuzz` 는 패키지 하나의 퍼즈 테스트 하나 · 기본은 끝없이 돈다 · 실패 입력은 `testdata/fuzz/<이름>/` 에 쓴다 · `-covermode` 의 기본은 `set`(`-race` 면 `atomic`) · `-cover` 로 빌드한 실행 파일은 패닉으로 죽으면 그 실행의 데이터를 잃는다 |
| **구현** | 이 판의 소스와 출력 | 하위 테스트의 이름 `seed#0` · 로그 줄의 꼴 · `-fuzz` 와 함께 못 쓰는 플래그의 목록 · 워커가 프로세스라는 것에서 나오는 준비 코드의 실행 횟수 · 프로파일의 줄 범위 · 1.27.1 의 `cover` 가 문장을 겹쳐 세는 결함 |

## 이 판

```text
===== 명령: go version =====
go version go1.27.1 linux/amd64
===== 명령: go help testflag | sed -n "80,81p;89,89p" =====
	    main module, and regexp must match exactly one fuzz test within
	    that package. Fuzzing will occur after tests, benchmarks, seed corpora
	    The special syntax Nx means to run the fuzz target N times
===== 명령: go help testflag | sed -n "50,52p" =====
	    Set the mode for coverage analysis for the package[s]
	    being tested. The default is "set" unless -race is enabled,
	    in which case it is "atomic".
```

2026-12-31 에 `go.dev` 가 알리는 최신 판은 `go1.27.5` 다. 이 PC 의 툴체인은 `go1.27.1` 이고 이 글의 출력은 그 판의 것이다. 두 판 사이에 `src/internal/fuzz` · `src/testing/fuzz.go` · `src/cmd/covdata` 의 Go 파일은 글자까지 같았고, **`src/cmd/cover/cover.go` 는 달랐다** — 릴리스 기록이 1.27.2 에 「the cover tool」의 버그 수정을 적는다. 무엇이 달라졌는지는 (6)절에서 두 판을 함께 돌려 보였다. 그 밖의 출력(하위 테스트의 이름 · 오류 문구 · 커버리지 수치)은 1.27.5 로 다시 돌려 같음을 확인했다. 퍼징은 1.18, 테스트의 커버리지는 1.2, `go build -cover` 와 `GOCOVERDIR` 는 1.20 에 들어왔다(각 릴리스 노트).

## 실행마다 달라지는 항목 / 달라지지 않는 항목

- **달라지지 않은 것** — `-fuzz` 없는 `go test` 의 하위 테스트 이름과 수 · 규칙을 어겼을 때의 오류 문구 · 커버리지의 퍼센트와 프로파일의 줄. 커버리지는 테스트가 같으면 같은 수를 낸다.
- **달라지는 것** — 퍼징이 찾아낸 입력 · 그 파일의 이름 · `execs` 와 `new interesting` 의 수 · 걸린 시간 · 워커의 수(이 PC 는 24 — `GOMAXPROCS`). 엔진이 입력을 무작위로 바꾸기 때문이다. 결함 둘을 캐시를 비우고 다섯 번씩 퍼징하니 열 번 모두 실패를 찾았지만(0.04 \~ 1.12초) 남긴 입력은 `string("") int(-4)` · `string("0") int(-42)` · `string("߿") int(1)` · `string("0萐") int(3)` 처럼 매번 달랐다. 이 글에 실은 퍼징 출력은 그 가운데 한 번의 것이다.

## 한눈에 — 쉽게 말하면

**퍼즈 테스트는 문제집과 출제 기계가 한 몸인 테스트다.**

- **평소에는 문제집에 적힌 문제만 푼다.** 출제 기계는 켜라고 해야 돈다. → **`-fuzz` 없는 `go test` 는 시드만 하위 테스트로 돌린다**
- **출제 기계는 한 번에 한 과목만 맡고, 끄라고 하기 전에는 멈추지 않는다.** → **`-fuzz` 는 패키지 하나의 퍼즈 테스트 하나 · 기본은 끝없이**
- **틀린 문제는 문제집에 옮겨 적힌다. 풀이에 도움이 된 연습 문제는 기계의 서랍에만 남는다.** → **실패 입력은 `testdata/fuzz`, 커버리지를 넓힌 입력은 `$GOCACHE/fuzz`**
- **채점표는 「이 문장을 지나갔는가」만 적는다. 그 문장 안의 갈림길은 적지 않는다.** → **`-cover` 는 문장을 세고, `a || b` 의 오른쪽이 계산됐는지는 세지 않는다**
- **채점표는 시험을 본 과목의 것만 나온다.** → **`-cover` 는 기본으로 테스트하는 그 패키지만 본다**

## 이 주제가 답하려는 질문

원고가 없는 도구 주제라 「문제」 대신 이 세 질문을 둔다.

1. ★ **`go test` 는 언제 퍼징을 하고 언제 하지 않나 — CI 의 `go test ./...` 는 퍼즈 테스트에서 무엇을 돌리나.**
2. ★ **퍼징이 찾은 입력은 어디에 어떤 꼴로 남고, 그 가운데 무엇이 저장소에 들어가 동료와 CI 에서 다시 도나.**
3. **`coverage: N% of statements` 의 N 은 무엇을 무엇으로 나눈 수이고, 어느 패키지의 것인가.**

## 동작 방식

(1) \~ (5)는 문자열을 바이트 수에 맞춰 자르는 함수 하나로 이어진다. 처음 꼴에는 결함이 둘 있다.

```go
// Clip returns s cut to at most n bytes, with "..." appended when cut.
func Clip(s string, n int) string {
	if len(s) <= n {
		return s
	}
	return s[:n] + "..."
}
```

```go
func FuzzClip(f *testing.F) {
	f.Add("hello", 3)
	f.Add("", 0)
	f.Fuzz(func(t *testing.T, s string, n int) {
		got := Clip(s, n)
		if utf8.ValidString(s) && !utf8.ValidString(got) {
			t.Errorf("Clip(%q, %d) = %q: not valid UTF-8", s, n, got)
		}
	})
}
```

### (1) 퍼즈 테스트의 꼴 — `FuzzXxx` · `f.Add` · `f.Fuzz` 와 인자의 타입

**언제 쓰나** — 바깥에서 온 글자나 바이트를 받아 풀어 읽는 함수(파서 · 디코더 · 자르고 잇는 함수)에 테스트를 붙일 때.

- **퍼즈 테스트는 `_test.go` 파일의 `func FuzzXxx(f *testing.F)` 다.** 그 안에서 `f.Add` 로 시드(seed — 사람이 미리 넣어 두는 입력)를 등록하고, 마지막에 `f.Fuzz` 에 함수 하나를 넘긴다. 그 함수가 퍼즈 타깃이고, 첫 인자는 `*testing.T`, 나머지가 엔진이 바꿔 넣는 인자다. 문서: 「There must be exactly one fuzz target per fuzz test」.
- **인자로 쓸 수 있는 타입은 정해져 있다.** `string` · `[]byte` · `bool` · 정수 열 가지(`int` \~ `int64`, `uint` \~ `uint64`) · `float32` · `float64` 다(`rune` 과 `byte` 는 `int32` 와 `uint8` 의 다른 이름). 구조체 · 슬라이스 · 맵은 받지 못한다 — 구조가 있는 입력은 바이트나 문자열로 받아 타깃 안에서 풀어 읽는다.
- **실패의 신호는 보통 테스트와 같다.** `t.Error` · `t.Fatal` 을 부르거나 패닉이 나면 실패다. 타깃에 무엇을 단언으로 넣느냐(패닉만 볼 것인가, 성질을 볼 것인가)가 찾는 결함을 정한다 — [`cs/testing/22`](../../../../cs/testing/22-fuzzing-and-sanitizers/)의 「같은 엔진, 오라클만 바꾸기」 실험이 이것이다.

규칙을 어긴 꼴 셋을 돌렸다.

```text
--- (가) f.Add("x", int64(3)) 인데 타깃은 (t, s string, n int)
./a_test.go:6:13: mismatched type in call to (*testing.F).Add: int64, fuzz target expects int
FAIL	example.test/t55rules [build failed]
--- (나) 타깃의 인자가 구조체 pair
./a_test.go:9:30: fuzzing arguments can only have the following types: string, bool, float32, float64, int, int8, int16, int32, int64, uint, uint8, uint16, uint32, uint64, []byte
FAIL	example.test/t55rules [build failed]
--- (나) 를 -vet=off 로
--- FAIL: FuzzBadType (0.00s)
panic: testing: unsupported type for fuzzing rules.pair [recovered, repanicked]
--- (다) f.Add 가 하나도 없고 testdata 도 없다 (go test -v)
=== RUN   FuzzNoSeed
--- PASS: FuzzNoSeed (0.00s)
```

- ★ **시드의 타입은 타깃의 인자와 글자까지 같아야 한다.** `int64(3)` 은 `int` 자리에 들어가지 못한다. (가)는 `go test` 가 테스트 전에 돌리는 `vet` 검사가 잡아 빌드 실패가 됐다(1.24 의 릴리스 노트가 `tests` 분석기를 `go test` 가 돌리는 묶음에 넣었다고 적는다). `-vet=off` 로 끄고 돌리면 실행 중에 `mismatched types in corpus entry: [string int64], want [string int]` 로 실패한다.
- **받지 못하는 타입도 같은 `vet` 검사가 잡아 빌드 실패이고, `-vet=off` 로 끄면 실행 중에 패닉이다**(나).
- ★ **시드가 하나도 없는 퍼즈 테스트는 타깃을 한 번도 부르지 않고 `PASS` 다**(다). 타깃 안의 `t.Logf` 는 한 줄도 찍히지 않았다. 규칙을 어긴 것은 아니다 — 문서는 시드를 「optional」이라고 적는다. 다만 그 테스트는 `-fuzz` 를 켜기 전에는 아무것도 확인하지 않는다.

### (2) `-fuzz` 없는 `go test` — 시드만 하위 테스트로 돈다

**언제 쓰나** — 퍼즈 테스트가 든 패키지를 CI 에서 돌릴 때. 「퍼즈 테스트가 통과했다」는 말이 무엇을 뜻하는지 가릴 때.

```text
$ go test -v .
=== RUN   TestClip
--- PASS: TestClip (0.00s)
=== RUN   FuzzClip
=== RUN   FuzzClip/seed#0
=== RUN   FuzzClip/seed#1
--- PASS: FuzzClip (0.00s)
    --- PASS: FuzzClip/seed#0 (0.00s)
    --- PASS: FuzzClip/seed#1 (0.00s)
PASS
```

- ★ **`-fuzz` 를 주지 않으면 퍼즈 테스트는 시드마다 타깃을 한 번씩 부르고 끝난다.** 문서의 말로는 「Fuzz tests are run much like a unit test by default. Each seed corpus entry will be tested against the fuzz target」다. 결함이 둘인 `Clip` 이 통과했다 — 타깃은 두 번 불렸고 새 입력은 하나도 만들어지지 않았다.
- **시드는 하위 테스트가 된다.** `f.Add` 로 넣은 것은 차례대로 `seed#0` · `seed#1`, `testdata/fuzz/FuzzClip/` 의 파일은 파일 이름이 하위 테스트의 이름이다. 그래서 [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/)의 `-run` 으로 하나만 고를 수 있다(`go test -run=FuzzClip/seed#1`).
- ★ **CI 의 `go test ./...` 는 퍼징을 하지 않는다.** 그 줄이 초록이라는 것은 「적어 둔 시드에서는 실패하지 않는다」까지다. 퍼징은 따로 시간을 들여 돌리는 일이고, 그 결과가 시드로 저장소에 들어와야 이 줄이 그것을 다시 확인한다((4)절).

### (3) `-fuzz` 를 켠 실행 — 패키지 하나 · 타깃 하나 · 끝나는 조건

**언제 쓰나** — 퍼징을 실제로 돌릴 때. 퍼징을 밤마다 도는 작업으로 묶을 때.

```text
$ go test -fuzz=FuzzClip -fuzztime=10s .
fuzz: elapsed: 0s, gathering baseline coverage: 0/2 completed
fuzz: elapsed: 0s, gathering baseline coverage: 2/2 completed, now fuzzing with 24 workers
fuzz: minimizing 41-byte failing input file
fuzz: elapsed: 0s, minimizing
--- FAIL: FuzzClip (0.06s)
    --- FAIL: FuzzClip (0.00s)
        testing.go:2076: panic: runtime error: slice bounds out of range [:-47]
    
    Failing input written to testdata/fuzz/FuzzClip/b0164390e1c7bff8
    To re-run:
    go test -run=FuzzClip/b0164390e1c7bff8
FAIL
exit status 1
```

- **엔진은 먼저 가진 입력을 모두 한 번씩 돌려 베이스라인 커버리지를 잰다**(`2/2` — 시드 둘). 그 뒤 워커 24개가 시드를 조금씩 바꾼 입력을 타깃에 넣는다. 0.06초 만에 `n` 이 음수인 입력에서 패닉이 났고, 엔진은 41바이트 입력을 줄여(minimize) 파일로 남겼다. 블록에서는 스택 추적을 뺐다.
- ★ **`-fuzz` 의 정규식은 패키지 하나 안의 퍼즈 테스트 하나에 맞아야 한다**(`go help testflag`: 「the command line argument must match exactly one package within the main module, and regexp must match exactly one fuzz test within that package」). 어긴 꼴을 돌렸다.

```text
$ go test -fuzz=Fuzz -fuzztime=2s .        # 퍼즈 테스트가 둘인 패키지
testing: will not fuzz, -fuzz matches more than one fuzz test: [FuzzNoSeed FuzzOther]
FAIL
$ go test -fuzz=FuzzOther -fuzztime=1s ./...
cannot use -fuzz flag with multiple packages
```

- **그래서 퍼징을 묶어 돌리는 스크립트는 패키지와 퍼즈 테스트를 하나씩 돌며 `go test` 를 부른다.** 이름이 다른 이름의 앞부분일 수 있으므로 `-fuzz='^FuzzClip$'` 처럼 양끝을 묶는다.
- ★ **`-fuzztime` 을 주지 않으면 실패를 찾거나 사람이 끊을 때까지 돈다**(「The default is to run forever」). 시간(`-fuzztime=30s`)이나 횟수(`-fuzztime=5000x`)로 준다. `go test` 의 `-timeout`(기본 10분)은 퍼징 단계를 끊지 않는다 — `-fuzztime=4s -timeout=1s` 로 돌리니 4초를 다 채우고 `PASS` 였고, `-fuzztime` 없이 `-timeout=2s` 만 준 실행은 2분이 지나도 돌고 있어 손으로 끊었다. 이 판의 소스도 퍼징과 벤치마크에는 강제 종료 시한을 걸지 않는다고 주석에 적는다.
- **퍼징 앞에 그 패키지의 다른 테스트가 먼저 돈다.** 보통 테스트와 다른 퍼즈 테스트의 시드가 통과해야 퍼징으로 넘어간다. 퍼징만 하려면 `-run='^$'` 를 함께 준다(문서: 「The -fuzz and -run flags can both be set, in order to fuzz a target but skip the execution of all other tests」).

- **로그 줄의 `execs` 는 타깃을 부른 수, `new interesting` 은 이번 실행에서 커버리지를 넓혀 말뭉치에 더한 입력의 수, `total` 은 말뭉치 전체의 크기다.** 결함을 다 고친 뒤 12초를 돌린 로그의 끝 줄은 `fuzz: elapsed: 12s, execs: 1752020 (28142/sec), new interesting: 26 (total: 47)` 이었다. `new interesting` 은 처음에 빨리 늘다가 느려진다고 문서가 적는다. 오래 돌려도 0 에서 움직이지 않으면 엔진이 새 길을 찾지 못하는 것이다 — 그때 볼 것은 `cs/testing/22` 의 「"아무것도 못 찾았다"를 읽는 법」이다.

### (4) 실패 입력과 두 말뭉치 — `testdata/fuzz` 와 `$GOCACHE/fuzz`

**언제 쓰나** — 퍼징이 실패를 찾은 뒤 무엇을 커밋할지 정할 때. 내 PC 에서는 빨리 찾던 결함을 CI 는 왜 못 찾는지 캘 때.

```text
$ cat testdata/fuzz/FuzzClip/b0164390e1c7bff8
go test fuzz v1
string("0")
int(-47)
```

- **말뭉치 파일은 첫 줄이 판 표시 `go test fuzz v1` 이고, 그 아래에 인자마다 한 줄씩 Go 의 값 꼴로 적는다.** 줄의 타입과 차례는 타깃의 인자와 같아야 한다. 손으로 써 넣어도 되고 파일 이름은 아무것이나 된다 — `hand-ok` 라는 파일을 넣으니 `FuzzSetup/hand-ok` 로 돌았다. 첫 줄이 없거나 타입이 다른 파일이 하나라도 있으면 그 퍼즈 테스트 전체가 실패한다(`unmarshal: unknown encoding version` · `mismatched types in corpus entry: [string], want [[]uint8]`).
- ★ **실패 입력이 `testdata/fuzz/<이름>/` 에 쓰인 순간부터 그것은 시드다.** 고치기 전에 `-fuzz` 없이 돌린 `go test` 가 `--- FAIL: FuzzClip/b0164390e1c7bff8` 로 실패했다. `-fuzz` 를 다시 켜도 퍼징까지 가지 못한다 — 베이스라인을 재는 단계에서 `failure while testing seed corpus entry: FuzzClip/b0164390e1c7bff8` 로 끝났다. 얕은 결함을 고쳐야 그 뒤의 결함을 찾는다.
- **이 파일을 고친 코드와 함께 커밋한다.** 문서: 「submit the patch with the new testdata file acting as your regression test」. 음수를 0 으로 다루게 고치고 다시 퍼징하니 1초 만에 둘째 결함이 나왔다 — `Clip("α", 1) = "\xce..."`, 두 바이트 글자의 가운데를 자른 것이다. 자를 자리를 글자의 첫 바이트까지 물리게 고친 뒤의 `go test -v` 는 하위 테스트 넷(`seed#0` · `seed#1` · 파일 둘)을 돌렸다.

```text
$ go test -fuzz=FuzzClip -fuzztime=12s .      # 둘째 결함까지 고친 뒤
fuzz: elapsed: 0s, gathering baseline coverage: 21/21 completed, now fuzzing with 24 workers
$ find "$GOCACHE/fuzz" -type f | sed -n 1p
$GOCACHE/fuzz/example.test/t55clip/FuzzClip/f618250f98f1d759
$ go clean -fuzzcache
$ go test -run='^$' -fuzz=FuzzClip -fuzztime=200x .
fuzz: elapsed: 0s, gathering baseline coverage: 4/4 completed, now fuzzing with 24 workers
```

- ★ **말뭉치는 두 곳에 있다.** 시드 말뭉치는 `f.Add` 와 `testdata/fuzz/<이름>/`(저장소 안)이고, 엔진이 커버리지를 넓혔다고 남긴 입력은 `$GOCACHE/fuzz/<패키지 경로>/<이름>/`(빌드 캐시 안)이다. 위의 `21` 은 시드 넷에 앞선 실행이 캐시에 남긴 열일곱을 더한 수다. 캐시를 지우니 `4` 가 됐다.
- ★ **캐시의 입력은 퍼징할 때만 쓰인다**(문서: 「These entries are only used while fuzzing」). `-fuzz` 없는 `go test` 는 그것을 돌리지 않고, 저장소에도 들어가지 않는다. 동료의 PC 와 새로 띄운 CI 는 시드 넷에서 다시 시작한다 — 내 PC 에서만 빨리 찾는 까닭이다. CI 에서 퍼징을 이어 가려면 빌드 캐시의 그 폴더를 실행 사이에 보존해야 한다.
- **캐시는 스스로 줄지 않는다.** 1.18 의 릴리스 노트는 「There is currently no limit to the number of files or total bytes that may be written to the fuzz cache」라고 적는다. 지우는 명령은 `go clean -fuzzcache` 이고, 지우면 그만큼의 커버리지를 다시 찾을 때까지 퍼징이 덜 효과적이다(`go help cache`). 이 글의 실험이 남긴 캐시는 188KB 였다.

### (5) 타깃 안팎의 코드 — 워커 프로세스 · `t.Skip` · 준비 코드

**언제 쓰나** — 퍼징할 때만 실패하고 다시 돌리면 통과하는 입력을 만났을 때. `f.Fuzz` 앞에 무거운 준비 코드를 둘 때.

`f.Fuzz` 앞에서 파일에 `setup pid=…` 한 줄을 덧붙이는 퍼즈 테스트를 만들고, 타깃은 64바이트가 넘는 입력에서 `t.Skip("too long")` 을 부르게 했다.

```text
$ go test .                                   # setup.log 의 줄 수 = 1
$ go test -run='^$' -fuzz=FuzzSetup -fuzztime=2s -parallel=4 .
fuzz: elapsed: 2s, execs: 273461 (131344/sec), new interesting: 1 (total: 2)
lines=5 distinct=5
$ go test -v .                                # 70바이트짜리 시드 파일 hand-long 을 넣고
    --- PASS: FuzzSetup/seed#0 (0.00s)
    --- SKIP: FuzzSetup/hand-long (0.00s)
    --- PASS: FuzzSetup/hand-ok (0.00s)
```

- ★ **워커는 고루틴이 아니라 프로세스다.** `-parallel` 은 퍼징 중에 「maximum number of subprocesses that may call the fuzz function simultaneously」를 뜻한다(기본 `GOMAXPROCS`). `-parallel=4` 에서 준비 코드는 다섯 번, 서로 다른 PID 로 돌았다 — 지휘하는 프로세스 하나와 워커 넷이다. `f.Fuzz` 앞의 코드는 프로세스마다 돈다. 타깃은 27만 번 불렸지만 준비 코드는 다섯 번이다.
- **받아들이지 않을 입력은 `t.Skip` 으로 넘긴다.** 실패로 세지 않고, 시드로 돌 때는 `SKIP` 으로 찍힌다. 문서의 예가 JSON 으로 읽히지 않는 바이트를 `t.Skip()` 하는 타깃이다.
- ★ **타깃이 패키지 변수에 기대면 실패가 다시 나오지 않는다.** 본 입력을 맵에 적어 두고 「두 번 오면 실패」라고 쓴 타깃은 퍼징에서 0.11초 만에 `" " came twice` 로 실패했고 그 입력이 파일로 남았다. 그러나 `go test -run=FuzzOnce/8643a79bab153d1b` 는 `PASS` 였다 — 새 프로세스의 맵은 비어 있다. 문서는 타깃이 「fast and deterministic」이어야 하고 전역 상태에 기대지 말라고 적는다. 같은 문서는 엔진이 넘긴 `[]byte` 의 내용을 타깃이 고치지 말라고도 적는다(「ff must not modify the underlying data of the arguments provided by the fuzzing engine」).
- **타깃 안에서는 `*testing.T` 의 메서드를 쓴다**(문서: 「*F methods can only be called before F.Fuzz」 — `F.Failed` 와 `F.Name` 만 예외다). 입력 하나가 오래 걸리는 타깃은 퍼징을 막는다 — 공식 문서는 타깃 한 번의 제한을 1초라고 적지만 `cs/testing/22` 의 실험에서 이 판은 60초에야 실패로 알렸다.

### (6) `go test -cover` 가 세는 것 — 문장 · 블록 · 프로파일

**언제 쓰나** — 테스트가 건드리지 않은 코드를 찾을 때. 커버리지 수치를 병합 조건으로 걸려고 할 때.

```go
func Letter(score int, bonus bool) string {
	if score < 0 || score > 100 {
		return "invalid"
	}
	if score >= 90 || bonus && score >= 80 {
		return "A"
	}
	if score >= 70 {
		return "B"
	}
	return "C"
}

func Pass(score int) bool { return score >= 60 }
```

테스트는 `Letter(95, false)` 와 `Letter(50, false)` 둘만 부른다.

```text
$ go test -coverprofile=c.out ./grade && cat c.out && go tool cover -func=c.out
ok  	example.test/t55cover/grade	0.004s	coverage: 62.5% of statements
mode: set
example.test/t55cover/grade/grade.go:6.2,6.30 1 1
example.test/t55cover/grade/grade.go:7.3,8.1 1 0
example.test/t55cover/grade/grade.go:9.2,9.41 1 1
example.test/t55cover/grade/grade.go:10.3,11.1 1 1
example.test/t55cover/grade/grade.go:12.2,12.17 1 1
example.test/t55cover/grade/grade.go:13.3,14.1 1 0
example.test/t55cover/grade/grade.go:15.2,15.12 1 1
example.test/t55cover/grade/grade.go:19.29,19.49 1 0
example.test/t55cover/grade/grade.go:5:		Letter		71.4%
example.test/t55cover/grade/grade.go:19:	Pass		0.0%
total:						(statements)	62.5%
```

- ★ **수치는 「실행된 문장의 수 ÷ 문장의 수」다.** 프로파일의 한 줄은 `파일:시작줄.열,끝줄.열 문장수 횟수` 이고, 한 줄이 갈림 없이 이어지는 문장의 덩이(블록) 하나다. 여덟 덩이에 문장이 하나씩이고 셋의 횟수가 0 이라 5 ÷ 8 = 62.5% 다. `go tool cover -func` 는 함수마다, `-html` 은 소스에 색을 입혀 보여 준다.
- **도구는 컴파일 전에 소스를 고쳐 덩이마다 셈하는 문장을 끼워 넣는다**(블로그 「The cover story」 — 「Rewrite the package’s source code before compilation to add instrumentation」). 그래서 `-cover` 로 돌린 테스트의 컴파일 오류와 실패는 원래 소스와 다른 줄 번호를 알릴 수 있다고 `go help testflag` 가 적는다.
- **`-covermode` 는 셋이다.** `set`(지나갔는가 — 기본) · `count`(몇 번 지나갔는가) · `atomic`(`count` 를 여러 고루틴에서도 정확히, 훨씬 비싸다). `-race` 를 함께 주면 기본이 `atomic` 이 된다. `count` 로 돌리니 첫 줄의 끝 수가 `2` 가 됐다(두 호출이 모두 지나갔다). `-coverprofile` 은 「after all tests have passed」에 쓴다고 적혀 있다.

네 경우(`95` · `75` · `50` · `-1`)와 `Pass(60)` 으로 테스트를 늘렸다. 모두 `bonus` 는 `false` 다.

```text
$ go test -run=TestLetter -cover ./grade
ok  	example.test/t55cover/grade	0.004s	coverage: 100.0% of statements
$ sed -i 's/bonus && score >= 80/bonus \&\& score >= 0/' grade/grade.go && go test -run=TestLetter -cover ./grade
ok  	example.test/t55cover/grade	0.004s	coverage: 100.0% of statements
```

- ★ **100% 인데 `bonus && score >= 80` 은 한 번도 참이 된 적이 없다.** 셈하는 것은 문장이고, `if` 의 조건식은 통째로 한 문장이다. 블로그는 `f() && g()` 에서 두 호출을 「there is no attempt to separately instrument」라고 적는다. 그 조건을 `score >= 0` 으로 바꿔도 테스트는 통과했고 수치도 100% 였다. 분기와 조건을 따로 세는 도구와의 차이, 수치가 보장하지 못하는 것은 [`cs/testing/16`](../../../../cs/testing/16-coverage-and-its-limits/)이 다룬다.

1.27 의 `cover` 는 주석만 있는 줄과 빈 줄을 덩이에서 뺀다(커밋 「cmd/cover: exclude commented-out code from coverage instrumentation」). 문장 넷이 붙어 있는 `Tight`, 같은 넷 사이에 빈 줄과 주석을 둔 `Spaced`, 부르지 않는 `Never`(문장 하나)를 두 판으로 돌렸다.

```text
--- go1.27.1
coverage: 94.1% of statements
example.test/t55gap/gap.go:11.2,12.1 4 1
example.test/t55gap/gap.go:14.2,15.1 4 1
example.test/t55gap/gap.go:16.2,18.1 4 1
--- go1.27.5
coverage: 88.9% of statements
example.test/t55gap/gap.go:11.2,12.1 1 1
example.test/t55gap/gap.go:14.2,15.1 1 1
example.test/t55gap/gap.go:16.2,18.1 2 1
```

- ★ **1.27.1 은 빈 줄로 갈린 조각마다 덩이 전체의 문장 수 4 를 적었다.** `Spaced` 의 문장 넷이 열둘로 세어져 16 ÷ 17 = 94.1% 가 됐다. 맞는 수는 8 ÷ 9 = 88.9% 다. 1.27.2 에 들어간 수정(커밋 「cmd/cover: preserve statement counts when splitting coverage blocks」)은 이것이 「inflated reported statement coverage」였다고 적는다. 커버리지 수치를 조건으로 거는 곳에서는 툴체인의 판이 수치의 일부다.

### (7) 패키지의 경계 — `-coverpkg` · `go build -cover` · 퍼징이 닿은 곳

**언제 쓰나** — 저장소 전체의 수치 하나를 내려 할 때. 실행 파일을 띄워 돌리는 통합 테스트가 어디를 지났는지 보려 할 때.

모듈에 패키지 셋이 있다 — 테스트가 있는 `grade`, 그것을 쓰는 `report`(테스트 없음), 둘을 쓰는 `cmd/gradecli`(`main`, 테스트 없음).

```text
$ go test -cover ./...
	example.test/t55cover/cmd/gradecli		coverage: 0.0% of statements
ok  	example.test/t55cover/grade	0.004s	coverage: 100.0% of statements
	example.test/t55cover/report		coverage: 0.0% of statements
$ go test -coverpkg=./... -coverprofile=c3.out ./... && go tool cover -func=c3.out | tail -1
ok  	example.test/t55cover/grade	0.004s	coverage: 42.1% of statements in ./...
total:						(statements)	42.1%
```

- ★ **`-cover` 의 수치는 패키지마다 따로이고, 기본으로는 「그 패키지의 테스트가 그 패키지의 문장을」 센 것이다.** `grade` 의 100% 는 저장소의 100% 가 아니다. 테스트 파일이 없는 패키지는 1.22 부터 `0.0%` 로 나온다(그 전에는 `[no test files]` — 릴리스 노트: 「functions in the package are treated as uncovered」).
- **`-coverpkg` 는 셈할 패키지를 넓힌다.** `-coverpkg=./...` 로 세 패키지의 문장 19개를 분모로 두니 42.1%(8 ÷ 19)가 됐다. 다른 패키지의 테스트가 지나간 문장도 세어지므로, 지나간 것으로 적힌 문장에 그것을 확인하는 단언이 없을 수 있다.

```text
$ go build -cover -o gradecli.cov ./cmd/gradecli
$ ./gradecli.cov kim 95
warning: GOCOVERDIR not set, no coverage data emitted
kim A PASS
$ GOCOVERDIR=cov1 ./gradecli.cov kim 95 && GOCOVERDIR=cov1 ./gradecli.cov lee 50
$ go tool covdata percent -i=cov1
	example.test/t55cover/cmd/gradecli		coverage: 57.1% of statements
	example.test/t55cover/grade		coverage: 75.0% of statements
	example.test/t55cover/report		coverage: 100.0% of statements
$ GOCOVERDIR=cov3 ./gradecli.cov kim abc      # strconv.Atoi 실패 → panic
$ go tool covdata percent -i=cov3
	example.test/t55cover/cmd/gradecli		coverage: 0.0% of statements
```

- **`go build -cover`(1.20 부터)로 만든 실행 파일은 끝날 때 `GOCOVERDIR` 폴더에 데이터를 쓴다.** 실행마다 셈 파일(`covcounters.…`)이 하나씩 늘고, `go tool covdata percent` 가 모아 센다. `go tool covdata textfmt -i=cov1 -o cov1.out` 으로 바꾸면 `go tool cover -func` 에 넣을 수 있다. 기본으로는 메인 모듈의 패키지만 센다.
- ★ **패닉으로 죽은 실행은 셈을 남기지 않는다.** `cov3` 에는 `covmeta` 파일만 생겼고 모든 패키지가 0.0% 였다. 문서: 「If a program terminates in an unrecovered panic, … profile data from statements executed during the run will be lost」. `os.Exit(2)` 로 끝난 실행은 데이터를 남겼다(`cmd/gradecli` 42.9%). 실패 경로를 지나갔는지 보려던 통합 테스트라면 그 경로의 셈이 빠진다.

퍼징이 어디까지 닿았는지는 `-cover` 로 곧바로 보이지 않는다. 시드가 `(95, false)` 하나인 `FuzzLetter` 로 돌렸다.

```text
$ go test -fuzz=FuzzOther -fuzztime=1s -coverprofile=c.out .
cannot use -coverprofile flag with -fuzz flag
$ go test -run=FuzzLetter -cover ./grade                  # 시드만
ok  	example.test/t55cover/grade	0.004s	coverage: 37.5% of statements
$ cp "$GOCACHE"/fuzz/example.test/t55cover/grade/FuzzLetter/* grade/testdata/fuzz/FuzzLetter/
$ go test -run=FuzzLetter -cover ./grade                  # 캐시의 입력 넷을 시드로 옮긴 뒤
ok  	example.test/t55cover/grade	0.005s	coverage: 87.5% of statements
```

- **`-fuzz` 는 `-coverprofile` 과 함께 쓰지 못한다**(`-cpuprofile` 도 같은 오류였다). 퍼징이 쓰는 커버리지 계측은 엔진이 입력을 고르는 데 쓰는 것이고 `-cover` 의 보고서와는 다른 장치다.
- **말뭉치가 닿는 곳을 보려면 그 입력을 시드로 돌려 `-cover` 를 건다.** 2만 번 퍼징한 뒤 캐시에 남은 입력 넷(`int(64) bool(true)` 따위)을 `testdata` 로 옮기니 37.5% 가 87.5% 가 됐다(`Pass` 는 타깃이 부르지 않는다). 캐시의 파일과 시드 파일은 꼴이 같다((4)절). `-fuzz` 에 `-cover` 만 붙였을 때도 `coverage: 87.5%` 가 찍혔지만, 그 수가 어느 프로세스의 무엇을 센 것인지는 문서에서 찾지 못했다.

## 문법 — 형태와 규칙

### 형태

```text
go test ./...                                          # 시드만 — CI 의 평소 줄
go test -run='^$' -fuzz='^FuzzParse$' -fuzztime=60s ./parse   # 퍼징 — 패키지 하나 · 타깃 하나
go test -run='FuzzParse/<파일 이름>' ./parse           # 남은 실패 입력 하나만
go test -coverprofile=c.out ./... && go tool cover -func=c.out
go build -cover -o app.cov ./cmd/app && GOCOVERDIR=covdir ./app.cov && go tool covdata percent -i=covdir
```

위 조각은 형태만 보이는 글이고 그 꼴 그대로는 돌리지 않았다. 동작은 (1) \~ (7)에서 확인했다.

### 금지 사례 — 누가 잡나

| 쓴 꼴 | 이 판에서 본 것 | 누가 잡나 | 절 |
|---|---|---|---|
| `f.Add("x", int64(3))` 인데 타깃은 `(s string, n int)` | 빌드 실패 | `go test` 가 돌리는 `vet` | (1) |
| 타깃의 인자가 구조체 | 빌드 실패 · `-vet=off` 면 패닉 | `go test` 가 돌리는 `vet` · 실행 | (1) |
| 시드 없는 퍼즈 테스트를 CI 의 `go test` 에만 맡기기 | 타깃이 0 번 불리고 `PASS` | 아무도 | (1) · (2) |
| `go test -fuzz=Fuzz ./...` | `cannot use -fuzz flag with multiple packages` | `go` 명령 | (3) |
| `-fuzztime` 없이 CI 에 넣기 | 실패를 찾을 때까지 끝나지 않는다(`-timeout` 도 끊지 않았다) | 아무도 | (3) |
| 실패 입력 파일을 커밋하지 않고 지우기 | 그 입력이 회귀 테스트에서 빠진다 | 아무도 | (4) |
| 타깃이 패키지 변수에 기대기 | 퍼징에서만 실패 · 다시 돌리면 `PASS` | 아무도 | (5) |
| 조건식 안의 갈림을 커버리지로 확인하려 하기 | 100% 인데 오른쪽 조건은 참이 된 적 없음 | 아무도 | (6) |
| `grade` 의 100% 를 저장소의 수치로 읽기 | 옆 패키지는 0.0% | 아무도 — `./...` 의 줄을 다 읽는다 | (7) |

## 어디서 틀리나

### 1. 「퍼즈 테스트를 써 두면 `go test` 가 퍼징한다」

(2)에서 `-fuzz` 없는 `go test` 는 시드 둘만 돌렸고 결함이 둘인 코드가 통과했다. 시드가 없는 퍼즈 테스트는 타깃을 부르지도 않았다.

### 2. 「퍼징이 찾은 입력은 다 저장소에 남는다」

(4)에서 저장소에 쓰인 것은 실패 입력뿐이고, 커버리지를 넓힌 입력 열일곱은 빌드 캐시에만 있었다. 캐시를 지우거나 다른 PC 로 가면 시드에서 다시 시작한다.

### 3. 「워커는 고루틴이니 준비 코드는 한 번 돈다」

(5)에서 `-parallel=4` 의 준비 코드는 서로 다른 프로세스에서 다섯 번 돌았다. 프로세스의 패키지 변수에 기댄 타깃의 실패는 다시 나오지 않았다.

### 4. 「커버리지 100% 면 모든 조건을 지나갔다」

(6)에서 `bonus && score >= 80` 은 한 번도 참이 아니었는데 100% 였고, 그 조건을 바꿔도 테스트가 통과했다.

### 5. 「`coverage: 100.0%` 는 저장소의 수치다」

(7)에서 그 줄은 패키지 하나의 것이었고, 세 패키지를 분모로 두니 42.1% 였다. 같은 소스가 1.27.1 과 1.27.5 에서 94.1% 와 88.9% 로 다르게 나온 것도 (6)에서 봤다.

## 구현 세부사항 대 언어 보장

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| **명세** | `a \|\| b` · `a && b` 의 오른쪽은 조건부로 계산된다 | Go 명세 「Logical operators」 · (6) |
| ★ **표준 라이브러리와 `go` 명령의 계약** | 퍼즈 테스트와 타깃의 꼴 · 인자의 타입 목록 · `-fuzz` 없이는 시드만 · 패키지 하나의 퍼즈 테스트 하나 · `-fuzztime` 의 기본은 끝없이 · 실패 입력은 `testdata/fuzz/<이름>/` · 커버리지를 넓힌 입력은 빌드 캐시 · 말뭉치 파일의 꼴 · `-covermode` 셋과 기본 · `GOCOVERDIR` · 패닉이면 데이터를 잃는다 | `go doc testing` · `go help testflag` · `go help cache` · Go Fuzzing · 통합 테스트 커버리지 문서 |
| **이 판의 구현** | `seed#N` 이라는 이름 · 로그 줄의 꼴 · `-coverprofile` 과 `-cpuprofile` 을 `-fuzz` 가 거절하는 것 · `-timeout` 이 퍼징을 끊지 않는 것 · 준비 코드가 프로세스마다 도는 것 · 프로파일의 줄 범위 · 주석과 빈 줄을 덩이에서 빼는 것(1.27)과 문장을 겹쳐 세던 결함(1.27.0 \~ 1.27.1 의 소스, 돌린 것은 1.27.1) · `-fuzz` 에 `-cover` 를 붙였을 때 찍히는 수 | `cmd/go/internal/test/test.go` · `testing/fuzz.go` · `cmd/cover/cover.go` · (3) · (5) · (6) · (7) |

`go.mod` 의 `go` 줄이 이 도구들의 동작을 바꾸는 자리는 이 글의 범위에서 찾지 못했다. 수치를 바꾼 것은 툴체인의 판이다.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 퍼징을 걸 곳 | 바깥 입력을 풀어 읽는 함수 · 왕복이나 두 구현의 비교처럼 성질을 적을 수 있는 함수 | 네트워크 · DB · 시계에 기대는 코드를 그대로 |
| 평소의 CI | `go test ./...` — 시드와 남은 실패 입력이 회귀 테스트로 돈다 | 이 줄이 퍼징까지 한다고 여기기 |
| 퍼징 작업 | 패키지 · 퍼즈 테스트마다 `-run='^$' -fuzz='^이름$' -fuzztime=…` · 빌드 캐시의 `fuzz` 폴더 보존 | `-fuzztime` 없이 · `./...` 로 한 번에 |
| 실패를 찾았을 때 | 고친 코드와 `testdata/fuzz/…` 파일을 함께 커밋 | 파일을 지우고 고치기만 |
| 커버리지 수치 | 테스트가 지나가지 않은 코드를 찾는 데 · 판을 고정한 툴체인으로 | 조건식 안의 갈림이나 단언의 유무를 이 수치로 판단하기 |
| 저장소 전체의 수치 | `-coverpkg=./...` 와 프로파일 하나 — 뜻이 달라짐을 알고 | 패키지 하나의 줄을 전체의 것으로 읽기 |
| 실행 파일을 띄우는 테스트 | `go build -cover` 와 `GOCOVERDIR` | 패닉으로 끝나는 경로의 셈을 여기서 기대하기 |

## 핵심 문장

1. ★ **`-fuzz` 없는 `go test` 는 시드만 하위 테스트로 돌린다. 퍼징은 `-fuzz` 로 패키지 하나의 퍼즈 테스트 하나에 켜고, `-fuzztime` 을 주지 않으면 끝나지 않는다.**
2. ★ **시드의 타입은 타깃의 인자와 같아야 하고, 인자는 문자열 · 바이트 · 수 · 불 값뿐이다. 시드가 없는 퍼즈 테스트는 평소에 아무것도 확인하지 않는다.**
3. ★ **실패 입력은 `testdata/fuzz/<이름>/` 에 쓰여 그때부터 시드다 — 고친 코드와 함께 커밋한다. 커버리지를 넓힌 입력은 빌드 캐시에만 있고 퍼징할 때만 쓰인다.**
4. **워커는 프로세스다. `f.Fuzz` 앞의 코드는 프로세스마다 돌고, 프로세스의 상태에 기댄 타깃의 실패는 다시 나오지 않는다.**
5. ★ **`-cover` 는 문장을 센다. 조건식 안의 갈림은 세지 않으므로 100% 가 「모든 조건을 확인했다」는 뜻이 아니다.**
6. **수치는 패키지마다의 것이고 `-coverpkg` 로 분모를 바꿀 수 있다. 실행 파일은 `go build -cover` 와 `GOCOVERDIR` 로 재되, 패닉으로 죽은 실행의 셈은 남지 않는다.**
7. **같은 소스의 수치가 툴체인의 판에 따라 달랐다(1.27.1 의 94.1% 와 1.27.5 의 88.9%). 수치를 조건으로 걸면 판도 함께 고정한다.**

## 관련 자료

- [49번 — `testing`](../49-testing-table-driven-t-run-cleanup-and-parallel/) — 하위 테스트와 `-run`. 시드 하나가 하위 테스트 하나다.
- [50번 — 벤치마크](../50-benchmarks-testing-b-and-reading-profiles/) · [52번 — 도구](../52-tools-gofmt-vet-build-tags-embed-and-escape-analysis/) — `-fuzztime` 의 `Nx` 는 `-benchtime` 과 같은 꼴이고, 시드의 타입을 잡은 것은 `go vet` 이다.
- [10번 — 문자열 · `rune` · UTF-8](../10-strings-bytes-runes-and-utf8-iteration/) — `Clip` 의 둘째 결함(글자의 가운데를 자르기)의 바탕. [53번](../53-database-sql-pool-tx-and-context/) · [54번](../54-log-slog-structured-logging/)은 이 묶음의 앞 편들이다.
- [`cs/testing/22` — 퍼징과 새니타이저](../../../../cs/testing/22-fuzzing-and-sanitizers/) — 커버리지 유도 · 말뭉치 · 오라클 · 타깃이 갖출 것. Go 퍼징으로 오라클을 바꾸는 실험이 거기 있다.
- [`cs/testing/16` — 커버리지](../../../../cs/testing/16-coverage-and-its-limits/) · [`cs/testing/15` — 변이 테스트](../../../../cs/testing/15-mutation-testing/) · [`cs/testing/14` — 속성 기반 테스트](../../../../cs/testing/14-property-based-testing/) — 수치의 뜻과 한계, 조건을 바꿔도 통과하는 테스트를 찾는 법, 타깃에 넣을 성질.

## 용어 풀이

> **퍼즈 테스트 / 퍼즈 타깃** — `func FuzzXxx(*testing.F)` 가 퍼즈 테스트, 그 안에서 `f.Fuzz` 에 넘긴 함수가 퍼즈 타깃이다. 엔진이 부르는 것은 타깃이다.

> **시드 말뭉치 / 생성된 말뭉치** — 사람이 둔 입력(`f.Add` 와 `testdata/fuzz/<이름>/`)과 엔진이 퍼징하며 남긴 입력(`$GOCACHE/fuzz`). 평소의 `go test` 가 돌리는 것은 앞의 것뿐이다.

## 더 들어가면

- **큰 이진 파일을 시드로** — `golang.org/x/tools/cmd/file2fuzz` 가 파일을 `[]byte` 하나짜리 말뭉치 파일로 바꾼다(공식 문서). 이 글에서는 돌리지 않았다.
- **끝나지 않는 서버와 여러 실행** — `runtime/coverage` 패키지(1.20)가 실행 중에 데이터를 쓰게 하고, `go tool covdata merge` · `subtract` · `intersect` 가 폴더 여럿의 데이터를 셈한다. 이 글은 `percent` 와 `textfmt` 만 돌렸다.
- **최소화의 시간** — `-fuzzminimizetime`(기본 60초, 0 이면 끈다)이 실패 입력을 줄이는 데 쓰는 시간을 정한다. 이 글은 기본값으로만 돌렸다.

## 실행 환경

**기준 소스** — 이 툴체인의 `go doc testing` · `go help testflag` · `go help test` · `go help cache` · `go help build` · `go tool cover -help` · `go tool covdata`(1.27.1), 같은 판의 소스 `src/testing/fuzz.go` · `src/internal/fuzz/` · `src/cmd/go/internal/test/test.go` · `src/cmd/cover/cover.go`, 공식 문서 [Go Fuzzing](https://go.dev/doc/security/fuzz/) · [Coverage profiling support for integration tests](https://go.dev/doc/build-cover), Go 블로그 [The cover story](https://go.dev/blog/cover)(2013-12-02) · [Code coverage for Go integration tests](https://go.dev/blog/integration-test-coverage)(2023-03-08), 릴리스 노트 [1.2](https://go.dev/doc/go1.2) · [1.18](https://go.dev/doc/go1.18) · [1.20](https://go.dev/doc/go1.20) · [1.22](https://go.dev/doc/go1.22) · [1.24](https://go.dev/doc/go1.24) · [1.27](https://go.dev/doc/go1.27), [릴리스 기록](https://go.dev/doc/devel/release) · [Go Toolchains](https://go.dev/doc/toolchain), 그리고 `golang/go` 저장소의 커밋 둘(`cba008453e` — 주석 줄을 덩이에서 빼기, `ce0ff94df1` — 나눈 덩이의 문장 수)과 `go1.27.5` 태그의 `cmd/cover/cover.go`. 웹 문서는 2026-12-31 기준일에 받은 판이다.
**실행 검증** — 출력 블록은 모두 `go1.27.1 linux/amd64`(논리 코어 24)에서 패키지 여섯(`t55clip` · `t55rules` · `t55setup` · `t55state` · `t55cover` · `t55gap`)에 명령을 실제로 돌려 받은 것이다. 빌드 캐시는 실험용 폴더로 따로 두었다. 블록은 그 절에 필요한 줄만 골랐고 스택 추적 · 임시 경로 · `ok` 줄의 일부를 뺐으며, (4)절과 (5)절의 블록은 여러 명령의 줄을 모은 것이다. (6)절의 둘째 판은 `GOTOOLCHAIN=go1.27.5` 로 받은 툴체인으로 돌렸고, 그 판으로 (2) · (6) · (7)의 수치와 (1)의 오류 문구도 다시 확인했다(같음). 「문법 — 형태」의 조각은 돌리지 않았다.
**돌리지 않은 것** — 오래 도는 퍼징(가장 길게 2분 남짓) · `-fuzzminimizetime` 의 값 바꾸기 · `file2fuzz` · `runtime/coverage` · `covdata merge` · `-race` 와 함께 하는 퍼징 · `amd64` 밖의 플랫폼(문서는 커버리지 계측을 「currently AMD64 and ARM64」로 적는다) · OSS-Fuzz 같은 이어 돌리는 서비스 · 1.27.0.
**경계** — 퍼징의 원리와 타깃을 짜는 법은 [`cs/testing/22`](../../../../cs/testing/22-fuzzing-and-sanitizers/), 커버리지 수치의 뜻과 목표 수치에 대한 논의는 [`cs/testing/16`](../../../../cs/testing/16-coverage-and-its-limits/), 퍼징을 CI 의 어느 단계에 둘지는 [`cs/testing/23`](../../../../cs/testing/23-ci-test-strategy-selection-and-parallelism/)이 정본이다.
선행 — [34번](../34-context-cancellation-deadlines-and-values/) · [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/).
