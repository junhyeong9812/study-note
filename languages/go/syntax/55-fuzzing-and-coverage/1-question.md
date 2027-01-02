# go/syntax/55 — 퍼징과 커버리지 — 질문

## 이 파일을 푸는 법

- **예측 문항은 명령과 코드만 보고 「몇 번 불리나 · 어떤 줄이 찍히나 · 어떤 파일이 생기나」를 적어 본 뒤** 답을 연다. 「퍼징이 알아서 찾는다」가 아니라 **이 명령이 퍼징을 하는가**부터 가른다.
- 커버리지 문항은 **분모(무엇의 수)와 분자(그 가운데 무엇)** 를 수로 적는다.
- **「`go` 명령이 막아 주는 것」 · 「`vet` 이 알리는 것」 · 「아무도 알려 주지 않는 것」을 갈라** 적어라.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래는 문자열을 바이트 수에 맞춰 자르는 함수와 그 테스트 파일이다. 패키지에 `testdata` 폴더는 없다. 이 패키지에서 `go test -v .` 를 돌리면 어떤 테스트와 하위 테스트가 어떤 이름으로 돌겠는가? `f.Fuzz` 에 넘긴 함수는 모두 몇 번 불리겠는가? 이 실행에서 `"hello"` 와 `""` 밖의 문자열이 `Clip` 에 들어가는 일이 있는가? CI 가 `go test ./...` 한 줄로 이 패키지를 돌려 초록이 됐다면, 그 초록은 `Clip` 에 대해 무엇까지를 말해 주는가?

```go
// clip.go
func Clip(s string, n int) string {
	if len(s) <= n {
		return s
	}
	return s[:n] + "..."
}
```

```go
// clip_test.go
func TestClip(t *testing.T) {
	if got := Clip("hello", 3); got != "hel..." {
		t.Errorf("Clip = %q", got)
	}
}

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

2. (경계) 아래의 퍼즈 테스트 셋은 서로 다른 패키지에 하나씩 들어 있고, 어느 패키지에도 `testdata` 폴더는 없다. 패키지마다 `go test .` 를 돌렸을 때 (가) · (나) · (다)는 각각 어떻게 되겠는가 — 빌드가 되는가, 테스트가 통과하는가, 타깃은 몇 번 불리는가? 셋 가운데 도구가 문제를 알려 주는 것은 어느 것이고, 그 알림은 컴파일러 · `vet` · 실행 가운데 어디서 나오는가? 아무 알림 없이 지나가는 것이 있다면, 그 테스트가 「통과했다」는 말은 무엇을 확인한 것인가?

```go
// (가)
func FuzzA(f *testing.F) {
	f.Add("x", int64(3))
	f.Fuzz(func(t *testing.T, s string, n int) {})
}

// (나)
type pair struct{ A, B int }

func FuzzB(f *testing.F) {
	f.Fuzz(func(t *testing.T, p pair) {})
}

// (다)
func FuzzC(f *testing.F) {
	f.Fuzz(func(t *testing.T, b []byte) {
		t.Logf("called with %d bytes", len(b))
	})
}
```

3. (예측) 모듈에 패키지가 둘 있다. 패키지 `rules` 의 테스트 파일은 아래와 같고(두 타깃 모두 어떤 입력에도 실패하지 않는다), 다른 패키지 `clip` 에도 퍼즈 테스트가 하나 있다. (가) · (다) · (라)는 `rules` 폴더에서, (나)는 모듈의 맨 위 폴더에서 돌린다. 넷 가운데 실제로 퍼징이 도는 명령은 어느 것인가? 퍼징이 돌지 않는 명령은 각각 무엇 때문에 멈추는가? (라)는 언제 끝나는가 — `go test` 의 `-timeout` 기본값 10분이 이 실행을 끊어 주겠는가? 이 결과에서, 모듈 안의 퍼즈 테스트 전부를 밤마다 십 분씩 돌리는 작업은 명령을 어떻게 짜야 하는지 끌어내라.

```go
// rules 패키지의 테스트 파일
func FuzzNoSeed(f *testing.F) {
	f.Fuzz(func(t *testing.T, b []byte) {})
}

func FuzzOther(f *testing.F) {
	f.Add(1)
	f.Fuzz(func(t *testing.T, n int) {})
}
```

```text
(가) go test -fuzz=Fuzz -fuzztime=2s .
(나) go test -fuzz=FuzzOther -fuzztime=1s ./...
(다) go test -fuzz='^FuzzOther$' -fuzztime=300x .
(라) go test -fuzz='^FuzzOther$' .
```

4. (예측) ★ 아래 퍼즈 테스트를 `go test -fuzz=FuzzClip -fuzztime=10s .` 로 돌렸더니 실패가 나왔고 출력의 끝은 아래와 같았다. 이 실행이 패키지 폴더에 남긴 것은 무엇이고, 그 안에는 어떤 꼴로 무엇이 적혀 있겠는가? `Clip` 을 고치지 않은 채 (가) `go test .` 를 돌리면 어떻게 되는가 — `-fuzz` 를 주지 않았는데도 이 실패가 다시 나오는가? (나) `go test -fuzz=FuzzClip -fuzztime=10s .` 를 한 번 더 돌리면 엔진은 10초 동안 새 입력을 찾는가? 이 함수에 결함이 하나 더 숨어 있다면 그것을 찾으려면 무엇부터 해야 하는가? 결함을 고친 커밋에는 코드 말고 무엇이 함께 들어가야 하는가?

```go
func Clip(s string, n int) string {
	if len(s) <= n {
		return s
	}
	return s[:n] + "..."
}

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

```text
--- FAIL: FuzzClip (0.06s)
    --- FAIL: FuzzClip (0.00s)
        testing.go:2076: panic: runtime error: slice bounds out of range [:-47]

    Failing input written to testdata/fuzz/FuzzClip/b0164390e1c7bff8
    To re-run:
    go test -run=FuzzClip/b0164390e1c7bff8
FAIL
```

5. (왜) 결함을 다 고친 패키지에서 내 PC 로 퍼징을 돌리면 첫 줄이 아래처럼 나온다. 퍼즈 테스트 `FuzzClip` 에는 `f.Add` 가 둘 있고, 저장소의 `testdata/fuzz/FuzzClip/` 에는 파일이 둘 있다. `21` 은 어디의 무엇을 더한 수인가? 같은 커밋을 방금 내려받은 동료의 PC 에서 같은 명령을 돌리면 이 수는 얼마로 시작하겠는가? 내 PC 에서 `-fuzz` 없이 `go test -v .` 를 돌리면 `FuzzClip` 아래에 하위 테스트가 몇 개 돌겠는가? 내 PC 에서 `go clean -fuzzcache` 를 한 뒤에는 무엇이 달라지고, 그 명령이 퍼징에 주는 손해는 무엇인가? 엔진이 찾은 입력을 저장소가 아니라 다른 곳에 두는 설계는 무엇을 얻고 무엇을 내주는가?

```text
$ go test -fuzz=FuzzClip -fuzztime=12s .
fuzz: elapsed: 0s, gathering baseline coverage: 21/21 completed, now fuzzing with 24 workers
```

6. (경계) 아래 두 퍼즈 테스트를 본다. `FuzzSetup` 은 `f.Fuzz` 를 부르기 전에 `setup.log` 파일에 한 줄을 덧붙인다. (가) 빈 `setup.log` 로 시작해 `go test .` 를 돌린 뒤, 그리고 (나) 다시 비우고 `go test -run='^$' -fuzz=FuzzSetup -fuzztime=2s -parallel=4 .` 를 돌린 뒤(타깃은 이십만 번 넘게 불린다) 파일의 줄 수는 각각 몇이겠는가? 줄마다 적힌 PID 는 같은가 다른가? `FuzzOnce` 를 퍼징하면 곧 실패가 나오고 입력이 파일로 남는다. 그 파일 하나만 `go test -run=FuzzOnce/<파일 이름> .` 로 다시 돌리면 실패가 다시 나오겠는가? 두 관찰을 하나의 사실로 설명하고, 퍼즈 타깃과 그 앞의 준비 코드를 쓸 때의 규칙을 하나씩 끌어내라.

```go
func FuzzSetup(f *testing.F) {
	fh, err := os.OpenFile("setup.log", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
	if err != nil {
		f.Fatal(err)
	}
	fmt.Fprintf(fh, "setup pid=%d\n", os.Getpid())
	fh.Close()

	f.Add([]byte("a"))
	f.Fuzz(func(t *testing.T, b []byte) {
		if len(b) > 64 {
			t.Skip("too long")
		}
	})
}
```

```go
var seen = map[string]bool{}

func FuzzOnce(f *testing.F) {
	f.Add("a")
	f.Fuzz(func(t *testing.T, s string) {
		if seen[s] {
			t.Errorf("%q came twice", s)
		}
		seen[s] = true
	})
}
```

7. (예측) ★ 아래 패키지에 `go test -coverprofile=c.out .` 를 돌린다. 테스트는 `Letter(95, false)` 와 `Letter(50, false)` 둘만 부르고 둘 다 통과한다. 출력의 `coverage: …% of statements` 는 몇 % 이겠는가 — 분모와 분자를 수로 적어라(문장은 `if` 하나, `return` 하나를 각각 하나로 센다). `go tool cover -func=c.out` 이 `Letter` 와 `Pass` 에 적는 수는 각각 얼마인가? 프로파일에서 횟수가 0 으로 적히는 덩이는 소스의 어느 줄들인가? `-covermode=count` 로 바꿔 돌리면 6번 줄(`if score < 0 || score > 100 {`)의 횟수는 얼마가 되는가?

```text
 5  func Letter(score int, bonus bool) string {
 6  	if score < 0 || score > 100 {
 7  		return "invalid"
 8  	}
 9  	if score >= 90 || bonus && score >= 80 {
10  		return "A"
11  	}
12  	if score >= 70 {
13  		return "B"
14  	}
15  	return "C"
16  }
17
18  // Pass reports whether the score passes.
19  func Pass(score int) bool { return score >= 60 }
```

8. (경계) ★ 아래 함수에 테스트를 늘려 `Letter(95, false)` · `Letter(75, false)` · `Letter(50, false)` · `Letter(-1, false)` 와 `Pass(60)` 을 부르고 결과를 모두 확인한다. 이 테스트의 `go test -cover` 는 몇 % 를 찍겠는가? 그 실행에서 (가) `score > 100` 이 참이 된 적이 있는가 (나) `bonus && score >= 80` 이 계산된 적이 있는가, 참이 된 적이 있는가? 누군가 9번 줄의 `score >= 80` 을 `score >= 0` 으로 잘못 고쳤다고 하자. 같은 테스트는 실패하는가, 커버리지 수치는 달라지는가? 「병합하려면 커버리지 100%」라는 규칙이 이 함수에 대해 확인해 주는 것과 확인해 주지 못하는 것을 갈라라.

```text
 5  func Letter(score int, bonus bool) string {
 6  	if score < 0 || score > 100 {
 7  		return "invalid"
 8  	}
 9  	if score >= 90 || bonus && score >= 80 {
10  		return "A"
11  	}
12  	if score >= 70 {
13  		return "B"
14  	}
15  	return "C"
16  }
17
18  func Pass(score int) bool { return score >= 60 }
```

9. (예측) 모듈에 패키지가 셋 있다. `grade` 는 테스트 파일이 있고 그 테스트가 `grade` 의 문장 여덟을 모두 지나간다. `report`(문장 넷)와 `cmd/gradecli`(문장 일곱)는 테스트 파일이 없다. `report.Line` 은 `grade` 의 함수를 부르고, `main` 은 아래와 같다. (가) `go test -cover ./...` 는 패키지마다 어떤 수를 찍겠는가? (나) `go test -coverpkg=./... ./...` 에서 `grade` 의 줄에 찍히는 수는 100% 보다 높겠는가 낮겠는가 — 수로 적어라. (다) `go build -cover -o gradecli.cov ./cmd/gradecli` 로 만든 실행 파일을 `GOCOVERDIR=cov1` 로 두고 `./gradecli.cov kim 95` 와 `./gradecli.cov lee 50` 을 돌린 뒤, `GOCOVERDIR=cov3` 로 두고 `./gradecli.cov kim abc` 를 돌린다. `go tool covdata percent -i=cov3` 은 `cmd/gradecli` 에 몇 % 를 적겠는가 — `main` 의 앞 줄들은 분명히 실행됐다. `GOCOVERDIR` 을 두지 않고 돌리면 어떻게 되는가?

```go
// cmd/gradecli/main.go
func main() {
	if len(os.Args) != 3 {
		fmt.Fprintln(os.Stderr, "usage: gradecli NAME SCORE")
		os.Exit(2)
	}
	score, err := strconv.Atoi(os.Args[2])
	if err != nil {
		panic(err)
	}
	fmt.Println(report.Line(os.Args[1], score))
}
```

10. (연결) ★ 어느 팀의 저장소에 패키지 `clip`(퍼즈 테스트 `FuzzClip` 하나)과 `grade`(퍼즈 테스트 `FuzzLetter` · `FuzzPass` 둘)가 있고, 아래 스크립트가 밤마다 돈다. 러너의 Go 툴체인은 판을 고정하지 않았다. 팀이 겪는 증상은 다섯이다 — ① 어젯밤 퍼징이 `clip` 에서 실패를 찾았다는 기록은 있는데, 그 입력이 저장소에도 러너에도 없어 아침에 재현하지 못한다 ② `grade` 는 한 번도 퍼징된 적이 없다 ③ `clip` 의 결함을 고친 날부터 이 작업이 끝나지 않는다 ④ 퍼징을 몇 주 돌렸는데 매일 밤 처음과 같은 곳에서 시작하는 것 같다 ⑤ 게이트는 늘 통과하는데 `clip` 에 테스트가 지나가지 않는 줄이 있었고, 같은 커밋의 커버리지 수치가 러너에 따라 다르게 나온 적이 있다. 증상마다 스크립트의 어느 줄이 까닭인지 짚고 고쳐라. 다 고친 뒤에도 이 도구들이 해 주지 않아 사람이 정해야 하는 것은 무엇인가?

```sh
#!/bin/sh
# (1) 병합 전 게이트
go test -cover ./grade | grep -q 'coverage: 100.0%' || exit 1
# (2) 밤마다 도는 퍼징
go clean -fuzzcache
for pkg in ./clip ./grade; do
	go test -fuzz=Fuzz "$pkg" || echo "fuzz failed: $pkg" >> /var/log/fuzz-report.txt
done
# (3) 끝나면 작업 트리를 처음으로 되돌린다
git checkout -- . && git clean -fdq
```

## 실행 환경

`go1.27.1 linux/amd64`. 1 \~ 9번의 명령은 실제로 돌렸다(3번의 (라)는 끝나지 않는 실행이라 `-fuzztime` 과 `-timeout` 을 함께 준 꼴로 확인했다). 10번의 스크립트는 기록 파일의 경로만 바꾼 꼴로, 결함이 남은 `clip` 에 돌렸다 — 결함을 고친 뒤의 끝나지 않는 실행은 돌리지 않았다.
퍼징이 입력을 어떻게 찾는가, 타깃에 어떤 성질을 넣는가, 커버리지 목표를 몇 % 로 둘 것인가는 묻지 않는다 — [`cs/testing/22`](../../../../cs/testing/22-fuzzing-and-sanitizers/) · [`cs/testing/14`](../../../../cs/testing/14-property-based-testing/) · [`cs/testing/16`](../../../../cs/testing/16-coverage-and-its-limits/)이 정본이다.
선행 — [34번](../34-context-cancellation-deadlines-and-values/) · [49번](../49-testing-table-driven-t-run-cleanup-and-parallel/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
