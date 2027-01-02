# go/syntax/55 — 퍼징과 커버리지 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `TestClip` 과 `FuzzClip/seed#0` · `seed#1` 이 돌고 타깃은 두 번 불린다 — `-fuzz` 없는 `go test` 는 시드만 돌린다

**출력**

```text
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

**왜 그런가**

- ★ **`-fuzz` 를 주지 않으면 퍼즈 테스트는 보통 테스트처럼 돈다.** 시드마다 타깃을 한 번씩 부르고 끝난다. `f.Add` 로 넣은 시드는 차례대로 `seed#0` · `seed#1` 이라는 하위 테스트가 된다. 타깃은 두 번 불렸다.
- **새 입력은 하나도 만들어지지 않는다.** `Clip` 에 들어간 문자열은 `TestClip` 의 `"hello"` 와 시드의 `"hello"` · `""` 뿐이다. 엔진이 입력을 바꾸는 것은 `-fuzz` 를 켰을 때의 일이다.
- ★ **초록은 「적어 둔 입력(`("hello", 3)` 과 `("", 0)`)에서는 실패하지 않는다」까지다.** 이 `Clip` 에는 결함이 둘 있다(음수 `n` 에서 패닉 · 여러 바이트 글자의 가운데를 자름). `go test ./...` 는 둘 다 모른 채 통과한다. 퍼징은 따로 돌려야 하고, 그 결과가 시드로 저장소에 들어와야 이 줄이 그것을 다시 확인한다.

### 2. (가)와 (나)는 `go test` 가 돌리는 `vet` 에 걸려 빌드 실패이고, (다)는 타깃을 한 번도 부르지 않고 통과한다

**출력**

```text
--- (가)
./a_test.go:6:13: mismatched type in call to (*testing.F).Add: int64, fuzz target expects int
FAIL	example.test/t55rules [build failed]
--- (나)
./a_test.go:9:30: fuzzing arguments can only have the following types: string, bool, float32, float64, int, int8, int16, int32, int64, uint, uint8, uint16, uint32, uint64, []byte
FAIL	example.test/t55rules [build failed]
--- (나) 를 -vet=off 로
--- FAIL: FuzzBadType (0.00s)
panic: testing: unsupported type for fuzzing rules.pair [recovered, repanicked]
--- (다) go test -v
=== RUN   FuzzNoSeed
--- PASS: FuzzNoSeed (0.00s)
```

실험의 함수 이름은 `FuzzAddMismatch` · `FuzzBadType` · `FuzzNoSeed` 였다(질문의 `FuzzA` · `FuzzB` · `FuzzC`).

**왜 그런가**

- ★ **(가) 시드의 타입은 타깃의 인자와 글자까지 같아야 한다.** `int64(3)` 은 `int` 자리의 시드가 되지 못한다. 컴파일러는 잡지 못한다 — `f.Add` 의 인자 타입은 `...any` 다. 잡은 것은 `go test` 가 테스트 전에 돌리는 `vet` 검사이고, 그래서 「build failed」로 나온다. `vet` 을 끄면 실행 중에 `mismatched types in corpus entry: [string int64], want [string int]` 로 실패한다.
- **(나) 타깃의 인자로 쓸 수 있는 타입은 문자열 · `[]byte` · 불 값 · 정수와 실수뿐이다.** 구조체도 컴파일러는 잡지 못하고(`f.Fuzz` 의 인자 타입은 `any` 다) 같은 `vet` 검사가 빌드를 막는다. `-vet=off` 로 끄면 실행 중에 `f.Fuzz` 가 패닉을 낸다. 구조가 있는 입력은 바이트로 받아 타깃 안에서 풀어 읽는다.
- ★ **(다) 아무도 알리지 않는다.** 시드가 없고 `testdata` 도 없으면 돌릴 입력이 없어, 타깃을 한 번도 부르지 않은 채 `PASS` 다. `t.Logf` 의 줄은 찍히지 않았다. 규칙 위반은 아니다(문서는 시드를 「optional」이라고 적는다). 그 「통과」가 확인한 것은 `f.Fuzz` 에 넘긴 함수의 꼴이 맞다는 것뿐이다. 평소의 `go test` 에서 무엇이라도 확인하게 하려면 시드를 하나 이상 넣는다.

### 3. 퍼징이 도는 것은 (다)와 (라) — (가)는 퍼즈 테스트 둘에 맞아서, (나)는 패키지가 둘이라서 멈춘다. (라)는 스스로 끝나지 않는다

**출력**

```text
(가) testing: will not fuzz, -fuzz matches more than one fuzz test: [FuzzNoSeed FuzzOther]
     FAIL
(나) cannot use -fuzz flag with multiple packages
(다) fuzz: elapsed: 0s, gathering baseline coverage: 1/1 completed, now fuzzing with 24 workers
     fuzz: elapsed: 0s, execs: 300 (8349/sec), new interesting: 0 (total: 1)
     PASS
```

**왜 그런가**

- ★ **`-fuzz` 의 정규식은 패키지 하나 안의 퍼즈 테스트 하나에 맞아야 한다.** `Fuzz` 는 두 이름에 다 맞는다 — 퍼징하지 않고 실패로 끝난다(가). 패키지가 둘 이상이면 `go` 명령이 테스트를 짓기도 전에 거절한다(나).
- **(다)는 정확히 300번 타깃을 부르고 끝났다.** `-fuzztime` 의 `Nx` 는 횟수다.
- ★ **(라)는 실패를 찾거나 사람이 끊을 때까지 돈다.** `-fuzztime` 의 기본은 「run forever」이고 이 타깃은 실패하지 않는다. `-timeout` 은 끊어 주지 않는다 — `-fuzztime=3s -timeout=1s` 로 돌리니 3초를 다 채우고 `PASS` 였고, (라)에 `-timeout=2s` 를 붙인 실행은 2분이 지나도 돌고 있어 손으로 끊었다.
- **작업은 이렇게 짠다.** 패키지마다, 그 안의 퍼즈 테스트마다 `go test` 를 한 번씩 부른다. 이름은 `'^FuzzOther$'` 처럼 양끝을 묶어 한 개에만 맞게 하고, `-fuzztime=10m` 을 꼭 주고, 퍼징만 하려면 `-run='^$'` 를 붙인다. 퍼즈 테스트의 이름은 `go test -list='^Fuzz' ./패키지` 로 얻을 수 있다(이 패키지에서는 `FuzzNoSeed` 와 `FuzzOther` 두 줄이 나왔다).

### 4. `testdata/fuzz/FuzzClip/b0164390e1c7bff8` 가 남고, 그 파일은 그때부터 시드다 — `-fuzz` 없는 `go test` 도 실패하고 다시 켠 퍼징은 퍼징까지 가지 못한다

**출력**

```text
$ cat testdata/fuzz/FuzzClip/b0164390e1c7bff8
go test fuzz v1
string("0")
int(-47)
$ go test .
--- FAIL: FuzzClip (0.00s)
    --- FAIL: FuzzClip/b0164390e1c7bff8 (0.00s)
panic: runtime error: slice bounds out of range [:-47] [recovered, repanicked]
$ go test -fuzz=FuzzClip -fuzztime=5s .
fuzz: elapsed: 0s, gathering baseline coverage: 0/3 completed
failure while testing seed corpus entry: FuzzClip/b0164390e1c7bff8
--- FAIL: FuzzClip (0.03s)
```

**왜 그런가**

- **파일은 첫 줄이 `go test fuzz v1`, 그 아래에 타깃의 인자마다 한 줄씩 Go 의 값 꼴이다.** 엔진은 처음 찾은 41바이트 입력을 줄여 `"0"` 과 `-47` 로 남겼다(어느 값으로 남는지는 실행마다 다르다).
- ★ **`testdata/fuzz/<이름>/` 에 쓰인 입력은 시드 말뭉치의 일부다.** 그래서 (가) `-fuzz` 없는 `go test` 가 그 파일을 하위 테스트 `FuzzClip/b0164390e1c7bff8` 로 돌려 같은 패닉으로 실패한다.
- ★ **(나) 엔진은 새 입력을 찾지 않는다.** 퍼징 전에 가진 입력을 모두 돌려 베이스라인을 재는데, 그 단계에서 이 시드가 실패해 끝난다. 숨은 결함을 찾으려면 이 얕은 결함부터 고쳐야 한다. 정리 글의 실험에서는 음수를 0 으로 다루게 고친 뒤에야 둘째 결함(`Clip("α", 1) = "\xce..."`)이 나왔다.
- **커밋에는 그 파일이 함께 들어간다.** 고친 뒤 이 파일은 `go test` 가 늘 돌리는 회귀 테스트다. 지우면 같은 결함이 돌아왔을 때 알 길이 다시 퍼징뿐이다.

### 5. 21 = 시드 넷(`f.Add` 둘 + `testdata` 의 파일 둘) + 내 PC 의 빌드 캐시에 남은 열일곱 — 동료의 PC 는 4 에서 시작한다

**출력**

```text
$ go test -v . | grep -c '^    --- PASS: FuzzClip/'
4
$ go clean -fuzzcache
$ go test -run='^$' -fuzz=FuzzClip -fuzztime=200x .
fuzz: elapsed: 0s, gathering baseline coverage: 4/4 completed, now fuzzing with 24 workers
```

하위 테스트 넷은 `seed#0` · `seed#1` 과 파일 둘이다.

**왜 그런가**

- ★ **말뭉치는 두 곳에 있다.** 사람이 둔 시드 말뭉치는 `f.Add` 와 `testdata/fuzz/FuzzClip/`(저장소 안)이고, 엔진이 「커버리지를 넓혔다」고 남긴 입력은 `$GOCACHE/fuzz/<패키지 경로>/FuzzClip/`(빌드 캐시 안)이다. 퍼징을 시작할 때 엔진은 둘을 다 읽는다.
- **동료의 PC 는 `4/4` 다.** 캐시는 저장소에 들어 있지 않다. 엔진은 시드 넷에서 다시 길을 찾는다.
- ★ **`-fuzz` 없는 `go test` 는 하위 테스트 넷만 돌린다.** 캐시의 입력은 퍼징할 때만 쓰인다(문서: 「These entries are only used while fuzzing」).
- **`go clean -fuzzcache` 뒤에는 내 PC 도 `4/4` 다.** 지운 만큼의 커버리지를 다시 찾을 때까지 퍼징이 덜 효과적이다.
- **얻는 것과 내주는 것.** 엔진이 남기는 입력은 수가 많고 실행마다 달라, 저장소에 두면 커밋이 그것으로 덮인다. 캐시에 두면 저장소는 사람이 고른 시드와 실패 입력만 갖는다. 대신 쌓은 탐색이 PC 하나에만 남는다 — CI 에서 퍼징을 이어 가려면 빌드 캐시의 그 폴더를 실행 사이에 보존해야 하고, 캐시에는 크기 제한이 없다.

### 6. (가) 한 줄, (나) 다섯 줄이고 PID 는 모두 다르다. `FuzzOnce` 의 실패는 다시 나오지 않는다 — 워커는 프로세스다

**출력**

```text
$ go test . && wc -l < setup.log
1
$ go test -run='^$' -fuzz=FuzzSetup -fuzztime=2s -parallel=4 .
fuzz: elapsed: 2s, execs: 273461 (131344/sec), new interesting: 1 (total: 2)
lines=5 distinct=5
$ go test -run='^$' -fuzz=FuzzOnce -fuzztime=10s .
--- FAIL: FuzzOnce (0.11s)
        s_test.go:11: " " came twice
    Failing input written to testdata/fuzz/FuzzOnce/8643a79bab153d1b
$ go test -v -run=FuzzOnce/8643a79bab153d1b .
    --- PASS: FuzzOnce/8643a79bab153d1b (0.00s)
```

**왜 그런가**

- ★ **퍼징의 워커는 고루틴이 아니라 따로 띄운 프로세스다.** `-parallel=4` 는 타깃을 함께 부를 수 있는 하위 프로세스의 수다. 테스트 실행 파일이 지휘하는 프로세스로 한 번, 워커로 네 번 떠서 저마다 `FuzzSetup` 을 처음부터 실행한다. 그래서 준비 코드는 다섯 번, 서로 다른 PID 로 돌았다. 타깃이 27만 번 불린 것과는 상관없다.
- ★ **`FuzzOnce` 의 `seen` 은 프로세스마다 따로 있는 패키지 변수다.** 한 워커 안에서 같은 문자열이 두 번 오면 실패한다. 그러나 남은 파일을 다시 돌리는 것은 새 프로세스이고 그 맵은 비어 있다 — 입력 하나로는 실패가 나오지 않는다. 입력이 아니라 「그 프로세스가 앞서 무엇을 받았는가」가 결과를 정했다.
- **규칙 둘.** 타깃은 인자만으로 결과가 정해지게 쓴다 — 패키지 변수 · 시계 · 난수에 기대지 않는다(문서: 「fast and deterministic」). `f.Fuzz` 앞의 준비 코드는 프로세스마다 돈다는 것을 알고 쓴다 — 무거운 준비는 워커 수만큼 되풀이되고, 같은 파일이나 포트를 여는 준비는 서로 부딪친다.

### 7. 62.5% — 문장 여덟 가운데 다섯이다. `Letter` 는 71.4%, `Pass` 는 0.0%

**출력**

```text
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

**왜 그런가**

- ★ **분모는 문장의 수 8 이다.** `Letter` 에 `if` 셋과 `return` 넷, `Pass` 에 `return` 하나다. 도구는 갈림 없이 이어지는 문장을 한 덩이로 묶어 덩이마다 셈을 두는데, 이 코드는 덩이마다 문장이 하나다.
- **분자는 5 다.** 95 는 6번 · 9번 · 10번 줄을, 50 은 6번 · 9번 · 12번 · 15번 줄을 지난다. 지나가지 않은 것은 7번(`"invalid"`) · 13번(`"B"`) · 19번(`Pass`)의 셋이다. 5 ÷ 8 = 62.5%.
- **`Letter` 는 7 가운데 5 라 71.4%, `Pass` 는 1 가운데 0 이다.**
- **`count` 모드에서 6번 줄은 2 다.** 두 호출이 모두 그 `if` 를 지났다. 기본 모드 `set` 은 「지나갔는가」만 적어 1 이다.

### 8. 100% 다 — 그런데 `score > 100` 은 참이 된 적이 없고 `score >= 80` 은 계산된 적도 없다. 조건을 잘못 고쳐도 테스트는 통과하고 수치도 그대로다

**출력**

```text
$ go test -run=TestLetter -cover ./grade
ok  	example.test/t55cover/grade	0.004s	coverage: 100.0% of statements
$ grep -n 'bonus &&' grade/grade.go          # 잘못 고친 뒤
9:	if score >= 90 || bonus && score >= 0 {
$ go test -run=TestLetter -cover ./grade
ok  	example.test/t55cover/grade	0.004s	coverage: 100.0% of statements
```

**왜 그런가**

- **문장 여덟을 모두 지나갔다.** −1 이 7번 줄을, 75 가 13번 줄을, `Pass(60)` 이 19번 줄을 채웠다.
- ★ **(가) `score > 100` 은 참이 된 적이 없다.** −1 에서는 왼쪽 `score < 0` 이 참이라 오른쪽을 계산하지 않았고, 나머지 셋에서는 거짓이었다. 7번 줄은 왼쪽 조건만으로 채워졌다.
- ★ **(나) `bonus && score >= 80` 은 참이 된 적이 없다.** 95 에서는 `score >= 90` 이 참이라 계산되지 않았고, 75 와 50 에서는 `bonus` 가 거짓이라 거기서 끝났다. `score >= 80` 은 한 번도 계산되지 않았다.
- ★ **그래서 그 조건을 바꿔도 아무것도 달라지지 않는다.** 도구가 세는 것은 문장이고, `if` 의 조건식은 통째로 한 문장이다. 블로그의 말로는 `f() && g()` 의 두 호출을 「separately instrument」하려 하지 않는다.
- **규칙이 확인해 주는 것은 「모든 문장이 적어도 한 번 실행됐다」다.** 조건식 안의 갈림마다 참과 거짓을 다 지났는지, 지나간 문장의 결과를 단언이 보는지는 확인해 주지 못한다. 앞의 것은 분기나 조건을 세는 도구와 변이 테스트가, 뒤의 것은 테스트를 읽는 사람이 본다(`cs/testing/16` · `cs/testing/15`).

### 9. (가) `grade` 100% · 나머지 둘 0.0% (나) 42.1% 로 낮아진다 (다) `cov3` 은 0.0% — 패닉으로 죽은 실행은 셈을 남기지 않는다

**출력**

```text
$ go test -cover ./...
	example.test/t55cover/cmd/gradecli		coverage: 0.0% of statements
ok  	example.test/t55cover/grade	0.004s	coverage: 100.0% of statements
	example.test/t55cover/report		coverage: 0.0% of statements
$ go test -coverpkg=./... ./...
ok  	example.test/t55cover/grade	0.004s	coverage: 42.1% of statements in ./...
$ go tool covdata percent -i=cov1
	example.test/t55cover/cmd/gradecli		coverage: 57.1% of statements
	example.test/t55cover/grade		coverage: 75.0% of statements
	example.test/t55cover/report		coverage: 100.0% of statements
$ go tool covdata percent -i=cov3
	example.test/t55cover/cmd/gradecli		coverage: 0.0% of statements
$ ./gradecli.cov kim 95
warning: GOCOVERDIR not set, no coverage data emitted
kim A PASS
```

**왜 그런가**

- ★ **(가) `-cover` 의 수치는 패키지마다 따로다.** 기본으로는 그 패키지의 테스트가 그 패키지의 문장을 센다. 테스트 파일이 없는 패키지는 1.22 부터 `0.0%` 로 나온다. `grade` 의 100% 는 모듈의 수치가 아니다.
- **(나) `-coverpkg=./...` 는 분모를 세 패키지의 문장 19개로 넓힌다.** `grade` 의 테스트가 지나간 것은 `grade` 의 8 이므로 8 ÷ 19 = 42.1% 다.
- **(다) `cov1` 에는 두 실행의 셈이 모였다.** `main` 은 일곱 문장 가운데 넷(57.1%)을 지났다 — 인자 수 검사의 안쪽 둘과 `panic` 줄이 빠졌다.
- ★ **`cov3` 은 0.0% 다.** `strconv.Atoi("abc")` 가 실패해 `panic(err)` 로 죽었고, 그 폴더에는 `covmeta` 파일만 생겼다. `-cover` 로 지은 실행 파일은 `main` 에서 돌아오거나 `os.Exit` 로 끝날 때 셈을 쓴다. 패닉으로 죽으면 그 실행에서 지나간 문장의 데이터를 잃는다(문서). 인자가 모자라 `os.Exit(2)` 로 끝난 실행은 데이터를 남겼다(`cmd/gradecli` 42.9%).
- **`GOCOVERDIR` 이 없으면 경고 한 줄을 내고 평소처럼 돈다.** 데이터는 쓰지 않는다.

### 10. ①은 (3)의 `git clean`, ②는 `-fuzz=Fuzz`, ③은 빠진 `-fuzztime`, ④는 `go clean -fuzzcache`, ⑤는 `./grade` 만 보는 게이트와 고정하지 않은 툴체인 — 무엇을 단언할지와 수치를 어디까지 믿을지는 사람이 정한다

**출력**

기록 파일의 경로만 바꾼 스크립트를, 둘째 결함이 남은 `clip` 과 퍼즈 테스트가 둘인 `grade` 에 돌렸다.

```text
--- FAIL: FuzzClip (1.12s)
        clip_test.go:20: Clip("Ӎ", 1) = "\xd3...": not valid UTF-8
    Failing input written to testdata/fuzz/FuzzClip/120d0a4f1a703a46
testing: will not fuzz, -fuzz matches more than one fuzz test: [FuzzLetter FuzzPass]
--- 스크립트가 끝난 뒤
$ cat fuzz-report.txt
fuzz failed: ./clip
fuzz failed: ./grade
$ ls clip/testdata
ls: 'clip/testdata'에 접근할 수 없음: 그런 파일이나 디렉터리가 없습니다
$ go test -cover ./...
ok  	example.test/t55q10/clip	0.003s	coverage: 80.0% of statements
ok  	example.test/t55q10/grade	0.003s	coverage: 100.0% of statements
```

**왜 그런가**

- ★ **① 실패 입력을 (3)이 지웠다.** 엔진은 실패 입력을 `clip/testdata/fuzz/FuzzClip/` 에 새 파일로 쓴다. 커밋되지 않은 새 파일이라 `git clean -fdq` 가 지운다. 기록에는 「실패」만 남고 입력은 없다. 그 파일을 지우기 전에 보관하거나(작업의 산출물로 올리거나 브랜치에 커밋), 적어도 `testdata/fuzz` 를 지우는 대상에서 뺀다.
- ★ **② `-fuzz=Fuzz` 가 `grade` 의 두 퍼즈 테스트에 다 맞는다.** 퍼징하지 않고 `will not fuzz` 로 실패한다. 스크립트는 그것도 「fuzz failed」 한 줄로 적어, 결함을 찾은 것과 돌지 못한 것이 같은 글자다. 퍼즈 테스트마다 `-fuzz='^FuzzLetter$'` 처럼 하나씩 돌린다.
- ★ **③ `-fuzztime` 이 없다.** 결함이 있을 때는 실패가 퍼징을 끝내 줬다. 고친 뒤에는 끝낼 것이 없어 `./clip` 에서 끝나지 않고, 반복문은 `./grade` 로 넘어가지도 못한다. `-timeout` 은 퍼징을 끊지 않는다. `-fuzztime=10m` 처럼 준다.
- **④ 매일 밤 `go clean -fuzzcache` 로 엔진이 쌓은 말뭉치를 버린다.** 커버리지를 넓힌 입력은 빌드 캐시에만 있으므로, 지우면 시드에서 다시 시작한다. 이 줄을 빼고 러너의 빌드 캐시(의 `fuzz` 폴더)를 실행 사이에 보존한다.
- ★ **⑤ 게이트는 `./grade` 한 패키지의 줄만 본다.** `clip` 은 80.0% 였지만 게이트에 들어오지 않는다. `./...` 로 돌려 패키지마다의 줄을 보거나 `-coverpkg=./...` 로 프로파일 하나를 만든다. 수치가 러너마다 다른 것은 툴체인의 판이다 — 정리 글에서 같은 소스가 1.27.1 에서 94.1%, 1.27.5 에서 88.9% 였다. 러너에 까는 판을 하나로 정하거나 `GOTOOLCHAIN=go1.27.5` 처럼 환경 변수로 판을 정한다(이 글의 둘째 판을 그렇게 돌렸다). `go.mod` 의 `go` · `toolchain` 줄은 그보다 옛 툴체인을 끌어올릴 뿐이고, 더 새 툴체인은 그대로 쓰인다(공식 문서 「Go Toolchains」).
- **증상에 없던 것.** `-run='^$'` 가 없어 퍼징 전에 패키지의 모든 테스트가 먼저 돈다(해는 없지만 시간이 든다). 게이트의 `grep` 은 `100.0%` 라는 글자만 찾는다.
- **남는 것.** 타깃에 무엇을 단언으로 넣을지(패닉만 볼 것인가, 어떤 성질을 볼 것인가)는 도구가 정해 주지 않는다. 퍼징을 얼마나 오래 돌릴지도 그렇다 — 실패가 없다는 것은 「그 시간 안에 못 찾았다」다. 그리고 100% 는 문장이 실행됐다는 것까지만 말한다(8번).

**안 돌려 본 것** — 결함을 고친 뒤의 끝나지 않는 실행(③) · 캐시를 보존하는 CI 설정 · 고친 스크립트 전체.

## 실행 환경

이 파일의 출력은 `go1.27.1 linux/amd64`(논리 코어 24)에서 정리 글의 패키지 여섯과, 10번의 스크립트를 돌린 모듈 하나(`t55q10`)에 명령을 실제로 돌려 얻은 것이다. 스택 추적과 임시 경로는 뺐고, 퍼징이 남긴 입력과 파일 이름 · `execs` 의 수는 실행마다 다르다.\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(`go doc testing` · `go help testflag` · Go Fuzzing · 통합 테스트 커버리지 문서 · 같은 판의 소스)다.
