# Go 탄생 ~ Go 1 (2007 ~ 2012)

> 이 편은 **원본 저장소 없이 1차 출처에서 새로 쓴 글**이다(기준일 2026-12-22).\
> 다른 갈래의 본문 편은 `~/project/*-history` 원문을 다시 쓴 것이지만, Go 갈래에는 원문이 없다. 그래서 「그 뒤」 편처럼 사실 문장마다 출처를 달았다.\
> 영문 인용은 출처의 글자 그대로이고(원문의 오타도 고치지 않았다), 따옴표 밖의 한국어 문장은 출처를 풀어 쓴 것이다. 그림과 「한눈에」의 비유는 출처에 없는 보충이다.

## 한눈에 — 쉽게 말하면

짐을 싸다가 가방이 닫히지 않을 때, 더 큰 가방을 사는 사람이 있고 짐을 덜어 내는 사람이 있다.\
2007년 9월, C++ 표준 위원회에서 일하는 Google 직원들이 다음 판에 들어올 새 기능을 소개하는 강연을 들은 Rob Pike 는 뒤쪽을 골랐다 — 그는 그때 "C++ 의 문제가 기능이 모자라서라고 위원회가 정말 믿는가"를 스스로에게 물었다고 적는다([Less is exponentially more](https://commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html), 2012-06-25).\
그 뒤 Go 팀은 2009년 11월에 언어를 공개하고도 계속 고쳤고, 2012-03-28 의 Go 1 에서 "이제부터는 고치더라도 지금 쓴 코드를 깨지 않는다"고 약속했다([Go version 1 is released](https://go.dev/blog/go1), 2012-03-28).

```text
2007-09   세 사람이 새 언어의 목표를 칠판에 적는다
   |
   v
2008      컴파일러 둘이 따로 자란다 (Ken Thompson 의 컴파일러 · Ian Taylor 의 GCC 앞단,
          GCC = GNU Compiler Collection, GNU 프로젝트의 컴파일러 모음)
   |
   v
2009-11   공개 — "실험적인 새 언어"
   |
   v
2009 ~ 2012   공개한 채로 고친다 — 주간 스냅샷, gofmt 로 일괄 수정, gofix 로 API(라이브러리를 부르는 약속) 이전
   |
   v
2012-03   Go 1 — 고칠 것을 한꺼번에 고치고, 그 뒤로는 소스 호환을 약속한다
```

그림 읽는 법 — 세로선은 시간 순서다. 각 줄의 날짜와 사건은 아래 「연표 정보」 표의 출처에서 왔다.

## 연표 정보

아래 표는 이 편이 다루는 사건과 그 날짜를 적은 1차 출처다.

| 사건 | 날짜 | 출처 |
|------|------|------|
| 세 사람이 칠판에 새 언어의 목표를 적기 시작 | 2007-09-21 | [Go FAQ — What is the history of the project?](https://go.dev/doc/faq#history) |
| 언어 명세의 첫 커밋 "Go spec starting point." | 2008-03-03 (커밋 기록의 UTC 시각 — UTC 는 협정 세계시) | [golang/go 커밋 18c5b48](https://github.com/golang/go/commit/18c5b488a3b2e218c0e0cf2a7d4820d9da93a554) |
| Ian Taylor 가 GCC 앞단을 따로 시작 | 2008-05 | [Go FAQ](https://go.dev/doc/faq#history) |
| 공개 오픈 소스 프로젝트가 됨 | 2009-11-10 | [Go FAQ](https://go.dev/doc/faq#history) · [Hey! Ho! Let's Go!](https://opensource.googleblog.com/2009/11/hey-ho-lets-go.html) |
| 첫 "안정 릴리스" 태그 r56 | 2011-03-16 | [Pre-Go 1 Release History](https://go.dev/doc/devel/pre_go1) |
| Go 1 | 2012-03-28 | [Release History](https://go.dev/doc/devel/release) · [Go version 1 is released](https://go.dev/blog/go1) |

설계자 셋은 Robert Griesemer · Rob Pike · Ken Thompson 이다([Go FAQ](https://go.dev/doc/faq#history) — FAQ 는 Frequently Asked Questions, 자주 묻는 질문에 답한 공식 문서).

## 시대적 배경 — 그전에는 어땠나

Go FAQ 는 2007년의 세상을 이렇게 적는다 — 운영 소프트웨어는 대개 C++ 나 Java 로 쓰였고, GitHub 는 아직 없었고, 대부분의 컴퓨터는 아직 멀티프로세서가 아니었다([Go FAQ — What is the purpose of the project?](https://go.dev/doc/faq#What_is_the_purpose_of_the_project)).\
FAQ 는 불만을 이렇게 적는다 — "One had to choose either efficient compilation, efficient execution, or ease of programming; all three were not available in the same mainstream language."([Go FAQ — Why did you create a new language?](https://go.dev/doc/faq#creating_a_new_language))\
빠르게 컴파일되는 언어, 빠르게 실행되는 언어, 쓰기 쉬운 언어 가운데 하나를 골라야 했다는 뜻이다.\
같은 답은 그 결과도 적는다 — "Programmers who could were choosing ease over safety and efficiency by moving to dynamically typed languages such as Python and JavaScript rather than C++ or, to a lesser extent, Java."(같은 곳)

Google 안의 사정은 Rob Pike 가 2012년 SPLASH 학회 기조연설을 고쳐 쓴 글 「Go at Google」에 있다([Go at Google](https://go.dev/talks/2012/splash.article) §1 · §3).\
서버는 대부분 C++ 이고, 수천 명이 한 소스 트리의 "head" 에서 일하며, 큰 분산 빌드 시스템이 있어야 개발이 굴러갔다(같은 글 §3).\
그 글이 든 수치가 이 편의 출발점이다 — 2007년 Google 의 빌드 엔지니어가 큰 바이너리 하나의 컴파일을 계측했더니, 이어 붙이면 4.2MB 인 소스가 `#include` 를 펼친 뒤 8GB 넘게 컴파일러에 들어갔다("a blow-up of 2000 bytes for every C++ source byte")(같은 글 §5).\
그 바이너리는 당시의 분산 빌드 시스템으로 45분이 걸렸다("That 2007 binary took 45 minutes using a precursor distributed build system")(같은 글 §5).

> **`#include`** — C · C++ 에서 다른 파일(헤더)의 내용을 그 자리에 통째로 끼워 넣으라는 지시.\
> 예: 헤더 A 가 헤더 B 를 끼우고 B 가 다시 C 를 끼우면, A 하나를 컴파일할 때 셋을 다 읽는다. 「Go at Google」은 1984년에 Unix `ps` 명령의 소스 하나가 `<sys/stat.h>` 를 37번 끼웠다고 적는다(같은 글 §5).

```text
C++ 의 의존성 (2007, Google 의 큰 바이너리 하나)

  소스 파일 약 2,000개 — 이어 붙이면 4.2MB
          |
          |  #include 가 헤더를 끼우고, 그 헤더가 또 헤더를 끼운다
          v
  컴파일러 입력 — 8GB 넘음 (소스 1바이트당 2,000바이트)
          |
          v
  분산 빌드로 45분
```

그림 속 수치는 모두 「Go at Google」 §5 의 것이다.\
이 빌드 시간과 의존성 문제가 Go 의 설계에 어떻게 새겨졌는지는 [languages/go 언어-특성 노트의 1절](../../languages/go/언어-특성/README.md)도 다룬다. 이 편은 그 결정이 **언제, 어떤 차례로** 내려졌는지를 따라간다.

## 주요 변화 (언제·왜)

*(각 절은 「무엇이 있었나 → 무엇을 정했나 → 그 결정이 남긴 것」 순서로 읽으면 된다.)*

### 1) 45분짜리 빌드와 C++0x 강연 (2007-09)

Rob Pike 는 2012년 6월 Go SF(샌프란시스코) 모임에서 한 강연의 원고를 자기 블로그에 올렸다([Less is exponentially more](https://commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html), 2012-06-25 — 아래 이 절의 문장은 모두 이 글).\
그는 "Back around September 2007" 큰 Google C++ 프로그램을 고치고 있었고, 컴파일이 분산 컴파일 클러스터에서 약 45분 걸렸다("my compilations were taking about 45 minutes on our huge distributed compile cluster").\
그때 C++ 표준 위원회에서 일하는 Google 직원들이 C++0x(지금의 C++11)에 들어올 것을 소개하는 강연이 있었고, 한 시간 동안 "something like 35 new features" 를 들었다고 적는다.\
그가 스스로에게 던진 물음은 이것이었다 — "Did the C++ committee really believe that was wrong with C++ was that it didn't have enough features?"

> **C++0x** — 2000년대에 준비하던 C++ 의 다음 표준을 부르던 이름. 그 표준이 2011년에 나와 C++11 이 되었다(Pike 의 글: "It's now known as C++11").\
> 예: Pike 가 그 강연에서 들은 기능의 예로 든 것은 rvalue 참조, 가변 인자 템플릿, 사용자 정의 리터럴이다.

Pike 는 그보다 몇 달 전 1980년대에 만든 동시성 장난감 언어 Newsqueak 에 대한 강연을 했고, 그 생각을 C++ 에 들여오려다 실패해 접어 두었다고 적는다.\
강연에서 돌아와 컴파일을 다시 걸어 놓고 Robert Griesemer 에게 질문을 쏟아냈고, 컴파일이 끝나기 전에 Ken Thompson 을 끌어들여 무언가를 하기로 정했다고 한다.\
같은 글은 그 주의 메일 일부를 옮긴다 — "Robert: Starting point: C, fix some obvious flaws, remove crud, add a few missing features."\
이름도 그 메일에서 나왔다 — "Rob: name: 'go'. you can invent reasons for this name but it has nice properties. it's short, easy to type."

Go FAQ 는 이 시작을 날짜로 적는다 — "Robert Griesemer, Rob Pike and Ken Thompson started sketching the goals for a new language on the white board on September 21, 2007."([Go FAQ](https://go.dev/doc/faq#history))\
「Go at Google」은 "45분짜리 빌드 도중에 Go 가 구상됐다"는 이야기를 **"The origin myth for Go"**(Go 의 기원 신화)로 소개한다([Go at Google](https://go.dev/talks/2012/splash.article) §6).\
그래서 이 편은 그것을 사실로 단정하지 않는다. 확인되는 것은 Pike 자신이 적은 두 가지 — 컴파일이 45분 걸리던 때였다는 것, 그리고 C++0x 강연 직후에 세 사람이 모였다는 것 — 이다.

### 2) 무엇을 빼고 무엇을 넣었나 — 설계의 기준 (2007 ~ 2008)

「Go at Google」은 이 환경에서 성공하려면 언어가 갖춰야 할 조건 셋을 든다([Go at Google](https://go.dev/talks/2012/splash.article) §6).

| 조건 | 「Go at Google」의 문장 |
|------|------------------------|
| 규모 | "It must work at scale" |
| 익숙함 | "It must be familiar, roughly C-like." |
| 현대성 | "It must be modern." |

익숙함의 까닭도 같은 절에 있다 — Google 의 프로그래머는 경력 초반이고 C 계열 절차형 언어에 가장 익숙하므로 "the language cannot be too radical" 이라고 적는다.

Pike 의 글은 이 기준이 "더하기"가 아니라 "빼기"로 이어졌다고 말한다([Less is exponentially more](https://commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html)).\
그는 C · C++ 에 비해 단순하게 만든 것을 30개 넘게 적는다 — 그 가운데 몇을 옮기면 "no header files", "no circular dependencies", "no subtype inheritance (no subclasses)", "no pointer arithmetic", "no templates", "no exceptions" 다.\
그러고는 "Less can be more." 라고 맺는다. 다만 아무것이나 뺄 수는 없다며 슬라이스 · 맵 · 합성 리터럴 · 리플렉션 · 가비지 컬렉션 · 동시성은 C · C++ 에 없던 것을 **더했다**고 적는다.\
그는 이것을 더 나은 C++ 를 만드는 일로 보지 않았다 — "We weren't trying to design a better C++, or even a better C."

> **가비지 컬렉션(GC)** — 프로그램이 다 쓴 메모리를 런타임이 찾아서 되돌려 주는 방식.\
> 예: Go FAQ 는 GC 를 넣은 까닭으로, 객체가 스레드 사이를 오가면 언제 안전하게 해제할지 보장하기가 번거롭다는 점을 든다([Go FAQ — Why do garbage collection?](https://go.dev/doc/faq#garbage_collection)).

뺀 것마다 FAQ 가 까닭을 적어 두었다. 아래 표는 그 가운데 넷이다.

| 빠진 것 | FAQ 가 적은 까닭(원문) |
|---------|-----------------------|
| 제네릭 타입 | "Polymorphic programming did not seem essential to the language’s goals at the time, and so was initially left out for simplicity." |
| 예외(try-catch) | "coupling exceptions to a control structure, as in the try-catch-finally idiom, results in convoluted code" |
| 타입 상속 | "Object-oriented programming, at least in the best-known languages, involves too much discussion of the relationships between types" |
| `?:` 연산자 | "A language needs only one conditional control flow construct." |

(출처: [Go FAQ](https://go.dev/doc/faq) 의 「Why was Go initially released without generic types?」 · 「Why does Go not have exceptions?」 · 「Why is there no type inheritance?」 · 「Why does Go not have the ?: operator?」)

FAQ 는 빠진 기능 전반에 대한 기준도 한 문장으로 적는다 — "Your favorite feature may be missing because it doesn’t fit, because it affects compilation speed or clarity of design, or because it would make the fundamental system model too difficult."([Go FAQ — Why does Go not have feature X?](https://go.dev/doc/faq#Why_doesnt_Go_have_feature_X))\
"컴파일 속도"가 기준 안에 들어 있다는 점이 1절의 45분짜리 빌드와 이어진다.

모든 것이 처음 며칠에 정해지지는 않았다. Pike 는 "it took us over a year to figure out arrays and slices" 라고 적는다([Less is exponentially more](https://commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html)).\
제네릭은 이 결정의 가장 긴 그림자다 — FAQ 는 제네릭이 1.18 에서야 들어왔다고 적는다([Go FAQ — When did Go get generic types?](https://go.dev/doc/faq#beginning_generics)). 1.18 까지 걸린 이야기는 이 갈래의 05편(준비 중)이 맡는다.

### 3) 의존성을 언어가 정한다 — 빌드 문제에 대한 답

「Go at Google」 §7 은 시대적 배경의 빌드 문제에 대한 Go 의 답을 적는다([Go at Google](https://go.dev/talks/2012/splash.article) §7 — 아래 이 절의 문장은 따로 적지 않으면 이 절).\
첫째, 쓰지 않는 import 는 경고가 아니라 컴파일 오류다 — "unused dependencies are a compile-time error (not a warning, an error)".\
둘째, 패키지를 컴파일하면 그 패키지의 공개 타입 정보가 목적 파일 맨 앞에 실리므로, import 한 줄을 처리할 때 컴파일러는 파일 하나만 연다.\
셋째, import 의 순환을 언어가 금지한다.

```text
C / C++ — 헤더를 끼운다                  Go — 컴파일된 패키지의 공개 정보를 읽는다
+-------------------------------------+  +------------------------------------------+
| 헤더가 다른 헤더를 끼우고, 같은     |  | import 한 줄에 목적 파일 하나만 연다     |
| 헤더를 여러 번 읽는다               |  |                                          |
| 안 쓰는 #include 를 알아내기 어렵다 |  | 안 쓰는 import 는 컴파일 오류            |
| (지워 봐도 다른 헤더가 끌어온다)    |  |                                          |
+-------------------------------------+  +------------------------------------------+
```

같은 행의 왼쪽과 오른쪽은 「Go at Google」 §5(C · C++)와 §7(Go)이 짝지어 설명한 것이다.

같은 절은 이 방식을 "the single biggest reason why Go compilations are faster than C or C++ compilations" 라고 부르고, Google 의 큰 Go 프로그램을 재 보니 소스의 부풀림이 "about 40X, which is fifty times better than C++" 였다고 적는다.\
표준 라이브러리도 같은 규칙으로 썼다 — "Dependency hygiene trumps code reuse." 예로 저수준 `net` 패키지는 무거운 서식 출력 패키지에 기대지 않으려고 정수를 십진 문자열로 바꾸는 코드를 따로 가진다고 적는다.

이 결정은 지금도 개발자의 손끝에서 보인다. 아래는 FAQ 가 개발 중에 안 쓰는 import 를 잠시 남겨 두는 법으로 드는 예다([Go FAQ — Can I stop these complaints about my unused variable/import?](https://go.dev/doc/faq#unused_variables_and_imports)).

```go
import "unused"

// This declaration marks the import as used by referencing an
// item from the package.
var _ = unused.Item  // TODO: Delete before committing!
```

FAQ 는 이것을 끄는 컴파일러 옵션을 두지 않은 까닭도 적는다 — 컴파일러 옵션이 언어의 의미를 바꾸면 안 되고, Go 컴파일러는 경고 없이 컴파일을 막는 오류만 내기 때문이다(같은 곳).\
맞바꾼 것은 FAQ 의 말로 "trading short-term convenience for long-term build speed and program clarity" 다(같은 곳).

### 4) 컴파일러 둘과 공개 (2008 ~ 2009)

FAQ 의 역사 절은 2008년을 이렇게 적는다([Go FAQ](https://go.dev/doc/faq#history)).\
"By January 2008, Ken had started work on a compiler with which to explore ideas; it generated C code as its output."\
그해 중반에는 전업 프로젝트가 되었고, "In May 2008, Ian Taylor independently started on a GCC front end for Go using the draft specification."\
"Russ Cox joined in late 2008 and helped move the language and libraries from prototype to reality."\
저장소에 남은 명세의 첫 커밋은 Robert Griesemer 의 "Go spec starting point." 이고, 기록된 시각은 2008-03-03 04:47 UTC 다([golang/go 커밋 18c5b48](https://github.com/golang/go/commit/18c5b488a3b2e218c0e0cf2a7d4820d9da93a554)).

컴파일러를 무엇으로 쓸지에서 Go 는 [Rust](../rust/01-탄생-1.0.md) 와 다른 길을 갔다. Rust 는 LLVM(여러 언어의 컴파일러가 함께 쓰는 코드 생성 · 최적화 기반)을 백엔드로 삼았지만, Go FAQ 는 이렇게 적는다 — "At the beginning of the project we considered using LLVM for gc but decided it was too large and slow to meet our performance goals."([Go FAQ — What compiler technology is used to build the compilers?](https://go.dev/doc/faq#What_compiler_technology_is_used_to_build_the_compilers))\
같은 답은 기본 컴파일러 gc 가 처음에 C 로 쓰였다고 적는다 — "Gc was originally written in C because of the difficulties of bootstrapping". Go 환경을 세우려면 Go 컴파일러가 먼저 있어야 한다는 뜻이다("you’d need a Go compiler to set up a Go environment").\
그리고 처음부터 Go 로 Go 를 컴파일하지 않은 것을 장점으로 본다 — "Not being self-hosting from the beginning allowed Go’s design to concentrate on its original use case, which was networked servers."\
gc 가 Go 로 다시 쓰인 것은 1.5 에서다(같은 곳). 그 이야기는 03편(준비 중)이 맡는다.

> **자체 호스팅(self-hosting)** — 어떤 언어의 컴파일러를 그 언어 자신으로 써 두는 것.\
> 예: FAQ 는 gc 가 Go 1.5 부터 Go 프로그램이 되었고 그래서 "self-hosting" 이 되었다고 적는다.

**2009-11-10, Go 는 공개 오픈 소스 프로젝트가 되었다**("Go became a public open source project on November 10, 2009.")([Go FAQ](https://go.dev/doc/faq#history)).\
같은 날 Google 오픈 소스 블로그의 공지는 Go 를 "an experimental new language" 라고 소개하고, 빌드 이야기로 독자를 부른다 — "Want to spend less time reading blogs while waiting for builds?"([Hey! Ho! Let's Go!](https://opensource.googleblog.com/2009/11/hey-ho-lets-go.html), 2009-11-10).\
공지의 서명은 "Robert Griesemer, Rob Pike, Ken Thompson, Ian Taylor, Russ Cox, Jini Kim and Adam Langley - The Go Team" 이다(같은 곳).

### 5) 공개한 채로 고친다 — 주간 스냅샷, gofmt, gofix (2009 ~ 2012)

공개 뒤 Go 는 한동안 정해진 판 없이 **주간 스냅샷**으로 나왔다. go.dev 의 주간 스냅샷 기록은 2009-12-09 항목에서 시작해 2012-03-27 까지 이어지고, 지금은 "Such snapshots are no longer created." 라고 적혀 있다([Weekly Snapshot History](https://go.dev/doc/devel/weekly)).\
2011-03-15 항목은 이 방식을 바꾼다 — 매주 나오는 판의 태그 이름을 "weekly" 로 바꾸고, "The "release" tag will now be applied to one hand-picked stable release each month or two." 라고 알린다(같은 곳 2011-03-15).\
그 첫 안정 릴리스가 r56(2011-03-16)이고, Go 1 전의 마지막은 r60(2011-09-07)이다([Pre-Go 1 Release History](https://go.dev/doc/devel/pre_go1)).

판을 자주 바꾸면 사용자의 코드가 자주 깨진다. Go 팀은 이것을 도구로 메웠다.\
「Go at Google」은 처음부터 Go 코드를 기계가 정렬하기로 했다고 적는다 — "From the beginning of the project, we intended Go programs to be formatted by machine"([Go at Google](https://go.dev/talks/2012/splash.article) §17).\
gofmt 는 소스를 파싱해 구문 트리에서 다시 찍어 내므로 트리를 고친 뒤 찍는 일괄 수정 도구가 되었고, 같은 글은 그 예로 Go 소스 트리 전체를 명령 한 줄로 고친 일을 든다(같은 곳).

```text
gofmt -r 'a[b:len(a)] -> a[b:]'
```

(위 명령은 「Go at Google」 §17 의 예 그대로다 — 슬라이스 식의 오른쪽 기본값이 길이가 된 뒤 트리 전체를 새 꼴로 바꿨다.)\
같은 절은 문장 끝 세미콜론을 더는 적지 않아도 되게 언어가 바뀌었을 때도 gofmt 로 트리를 고쳤다고 적는다.

> **gofmt** — Go 소스를 정해진 한 가지 꼴로 다시 찍어 내는 도구.\
> 예: FAQ 는 여는 중괄호를 다음 줄에 둘 수 없는 까닭을 설명하며 "the advantages of a single, programmatically mandated format for all Go programs greatly outweigh any perceived disadvantages of the particular style" 이라고 적는다([Go FAQ](https://go.dev/doc/faq#semicolons)).

API 가 바뀔 때는 gofix 를 만들었다. Russ Cox 는 2011-04-15 글에서 HTTP(웹의 요청 · 응답 규약) 서버 핸들러 · `net.Dial` · `os.Open` · `reflect` 를 쓰는 코드가 다음 판에서 빌드되지 않을 것이라고 알리며 "Gofix is a new tool that reduces the amount of effort it takes to update existing code." 라고 적는다([Introducing Gofix](https://go.dev/blog/introducing-gofix), 2011-04-15).\
gofix 는 옛 API 를 쓰는 자리를 찾아 새 API 로 고쳐 쓰고, 기계로 못 고치는 자리는 파일 이름과 줄 번호로 경고한다(같은 곳).\
「Go at Google」은 이 도구 덕에 Go 1 직전에 맵 항목을 지우는 문법, 시간 값 API 같은 큰 변경을 할 수 있었다고 적는다([Go at Google](https://go.dev/talks/2012/splash.article) §17).

### 6) Go 1 — 호환 약속 (2012-03-28)

**2012-03-28, Go 1 이 나왔다**([Release History — go1](https://go.dev/doc/devel/release), "go1 (released 2012-03-28)").\
같은 기록은 "The go1 release corresponds to weekly.2012-03-27." 라고 적는다 — 주간 스냅샷 기록의 마지막 항목 "2012-03-27 (Go 1)" 과 하루 차이가 나는 까닭이 이것이다(같은 곳 · [Weekly Snapshot History](https://go.dev/doc/devel/weekly)).\
Go 1 의 릴리스 노트는 목적을 한 문장으로 적는다 — "The driving motivation for Go 1 is stability for its users."([Go 1 Release Notes](https://go.dev/doc/go1))

Go 1 은 새 기능의 판이 아니었다. 릴리스 노트는 "We avoided designing new features and instead focused on cleaning up problems and inconsistencies and improving portability." 라고 적는다(같은 곳).\
오래 미뤄 둔 호환되지 않는 변경을 이때 한꺼번에 넣었다 — 노트는 Go 1 을 그것들을 내보낼 기회로 보고 "which is helpful for the long term" 이라고 적는다(같은 곳).\
그 대가로 옛 프로그램이 깨졌고, go fix 가 고치는 일의 많은 부분을 자동으로 했다(같은 곳).\
맵 항목 지우기가 한 예다. 릴리스 노트는 옛 문법을 "a peculiar special case, the only two-to-one assignment" 라고 부르고 내장 함수 `delete` 로 바꿨다(같은 곳 「Deleting from maps」).

```go
// Go 1 전 (Go 1 릴리스 노트가 옮긴 옛 문법)
m[k] = value, false

// Go 1
delete(m, k)
```

(두 줄 모두 Go 1 릴리스 노트의 예 그대로다. go fix 는 앞의 꼴을 뒤의 꼴로 바꾸되, 안전하게 바꿀 수 없는 자리는 사람이 보도록 표시한다.)\
같은 판에 `error` 가 `os.Error` 에서 내장 인터페이스 타입으로 옮겨졌고, 오류가 운영 체제보다 더 근본적이라는 것이 그 까닭이었다(같은 곳 「The error type and errors package」).\
빌드 도구도 바뀌었다 — 새 `go` 명령은 Go 소스 자체에서 빌드 방법을 끌어내 Makefile 이 필요 없게 했고, 발표 글은 "No more build scripts!" 라고 적는다([Go version 1 is released](https://go.dev/blog/go1)).

약속의 내용은 「Go 1 and the Future of Go Programs」 문서에 있다([go1compat](https://go.dev/doc/go1compat) — 지금 열리는 판이고, Go 1.4 의 syscall 동결처럼 뒤에 더한 문장도 들어 있다).\
"It is intended that programs written to the Go 1 specification will continue to compile and run correctly, unchanged, over the lifetime of that specification."\
약속의 범위는 소스다 — "Compatibility is at the source level." 컴파일된 패키지의 바이너리 호환은 약속하지 않는다(같은 곳).\
예외도 적어 두었다 — Go 1 때의 판(go1 태그)에 이미 보안 문제, 명세에 없는 동작에 기댄 프로그램, 명세의 오류, 버그에 기댄 프로그램, 키 없는 구조체 리터럴, `import .` 여섯이 있었고([go1 태그의 go1compat](https://github.com/golang/go/blob/go1/doc/go1compat.html) 「Expectations」), 지금 판에는 메서드를 더해 생기는 이름 충돌과 `unsafe` 가 더해져 있다(같은 곳 · [go1compat](https://go.dev/doc/go1compat)).

```text
Go 1 전 (2009-11 ~ 2012-03)              Go 1 뒤 (2012-03 ~ )
+-------------------------------------+  +-------------------------------------------+
| 주간 스냅샷, 뒤에 r56 ~ r60 안정판  |  | Go 1.1, 1.2 … 의 점 릴리스                |
| 판마다 API · 문법이 바뀔 수 있다    |  | Go 1 명세로 쓴 프로그램은 바꾸지 않고     |
|                                     |  | 계속 컴파일되고 돈다 (소스 수준 · 예외는  |
|                                     |  | 문서에 적힌 것)                           |
| 깨진 코드는 gofmt -r · gofix 로     |  | 고칠 것은 Go 1 에서 한꺼번에 고쳤다       |
| 따라 고친다                         |  |                                           |
+-------------------------------------+  +-------------------------------------------+
```

왼쪽은 5)절의 출처들, 오른쪽은 go1compat 와 Go 1 릴리스 노트에서 왔다. 같은 행은 "판이 어떻게 나오나 → 코드가 어떻게 되나 → 바뀐 것을 어떻게 다루나"의 짝이다.

## 영향과 의의 — 그 결정이 뒤에 남긴 것

*(이 절은 이 편의 출처가 직접 적은 평가만 옮긴다. 뒤의 사건은 해당 편으로 넘긴다.)*

**기능을 뺀 결정은 쓰는 사람을 바꿔 놓았다.** Pike 는 Go 를 내놓고 가장 놀란 것이 사용자의 출신이라고 적는다 — "most Go programmers come from languages like Python and Ruby. Very few come from C++."([Less is exponentially more](https://commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html))\
그의 풀이는 이렇다 — Python · Ruby 사용자는 표현력을 크게 잃지 않고 성능과 동시성을 얻지만, C++ 사용자는 애써 얻은 세밀한 통제를 내놓고 싶어 하지 않는다(같은 곳).

**Go 1 의 약속은 그 뒤 모든 변경의 틀이 되었다.** go1compat 는 "At some indefinite point, a Go 2 specification may arise" 라고 여지를 남겼지만, 그때까지 Go 1 프로그램은 점 릴리스에서도 계속 돈다고 적는다([go1compat](https://go.dev/doc/go1compat)).\
약속을 지키며 언어의 동작을 어떻게 바꿨는지(루프 변수 · GODEBUG 등)는 06편(준비 중)이 다룬다.

**설계자들은 Go 1 직후에 이미 아쉬운 점을 적었다.** 「Go at Google」의 결론은 다음 판(Go 2?)에서 손볼 수 있는 것으로 "too many forms of variable declaration syntax" 와 nil 이 아닌 인터페이스 안의 nil 값이 주는 혼란을 들고, "the language is frozen for now" 라고 적는다([Go at Google](https://go.dev/talks/2012/splash.article) §18).\
같은 결론은 바로 이어서, Go 1 에 이르는 동안 gofix 와 gofmt 덕에 다른 많은 문제는 고칠 수 있었다고 적는다("gofix and gofmt gave us the opportunity to fix many other problems during the leadup to Go version 1").\
같은 곳은 컴파일러가 만드는 코드와 런타임 성능이 더 나아져야 한다고 약점으로 꼽는다.

**원래 겨냥한 자리는 서버였다.** 2012년 10월의 「Go at Google」은 youtube.com 과 dl.google.com 이 이미 Go 를 쓴다고 적는다(같은 곳 §18).\
Go 가 10주년에 돌아본 자리는 클라우드 인프라였다 — Russ Cox 는 "Go’s original target was networked system infrastructure, what we now call cloud software." 라고 적는다([Go Turns 10](https://go.dev/blog/10years), 2019-11-08).\
인프라 도구가 왜 Go 로 모였는지는 [languages/go 언어-특성 노트의 7절](../../languages/go/언어-특성/README.md)이 다룬다.

## 용어 풀이

본문 안에서 이미 인용 블록으로 푼 말(`#include` · C++0x · 가비지 컬렉션 · 자체 호스팅 · gofmt)은 그 자리에 두고 여기서 되풀이하지 않았다.

- **Newsqueak · Limbo** — Go FAQ 가 Go 의 동시성 쪽 조상으로 드는 언어들. Tony Hoare 의 CSP(Communicating Sequential Processes — 따로 도는 프로세스들이 메시지를 주고받는 모델)에서 영향을 받았다([Go FAQ — What are Go’s ancestors?](https://go.dev/doc/faq#ancestors)).
- **gc · gccgo** — Go 의 두 컴파일러. gc 는 Go 배포판에 든 기본 컴파일러, gccgo 는 GCC 백엔드를 쓰는 C++ 로 쓴 앞단이다([Go FAQ](https://go.dev/doc/faq#What_compiler_technology_is_used_to_build_the_compilers)). go1compat 는 Go 1 이 이 두 컴파일러로 나왔다고 적는다.
- **주간 스냅샷(weekly) / 안정 릴리스(release)** — Go 1 전의 판 내기 방식. 매주 태그를 달다가 2011-03 부터 한두 달에 한 번 고른 판에 `release` 태그를 달았다.
- **gofix(go fix)** — 옛 API 를 쓰는 코드를 새 API 로 고쳐 쓰는 도구.
- **소스 호환** — 예전 소스가 새 판에서 그대로 컴파일되고 도는 것. 컴파일된 결과물(바이너리)끼리 섞어 쓸 수 있다는 약속은 아니다.

## 출처

모두 1차 출처이고, 2026-12-22 에 열어 본문의 인용과 대조했다.

| # | 제목 | URL | 발행일 |
|---|------|-----|--------|
| 1 | Go FAQ (Origins · Design · Implementation 절) | https://go.dev/doc/faq | 상시 갱신 (2026-12-22 열람) |
| 2 | Rob Pike — Go at Google: Language Design in the Service of Software Engineering | https://go.dev/talks/2012/splash.article | SPLASH 2012 기조연설(2012-10-25)을 고친 글 |
| 3 | Rob Pike — Less is exponentially more (command center 블로그) | https://commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html | 2012-06-25 |
| 4 | Google Open Source Blog — Hey! Ho! Let's Go! | https://opensource.googleblog.com/2009/11/hey-ho-lets-go.html | 2009-11-10 |
| 5 | golang/go 커밋 18c5b48 — "Go spec starting point." | https://github.com/golang/go/commit/18c5b488a3b2e218c0e0cf2a7d4820d9da93a554 | 2008-03-03 (UTC) |
| 6 | Weekly Snapshot History | https://go.dev/doc/devel/weekly | 2009 ~ 2012-03-27 의 기록 |
| 7 | Pre-Go 1 Release History (r56 ~ r60) | https://go.dev/doc/devel/pre_go1 | 2011-03-16 ~ 2011-09-07 의 기록 |
| 8 | Russ Cox — Introducing Gofix | https://go.dev/blog/introducing-gofix | 2011-04-15 |
| 9 | Release History — go1 | https://go.dev/doc/devel/release | 상시 갱신 (2026-12-22 열람) |
| 10 | Andrew Gerrand — Go version 1 is released | https://go.dev/blog/go1 | 2012-03-28 |
| 11 | Go 1 Release Notes | https://go.dev/doc/go1 | 문서에 날짜 표기 없음 (2026-12-22 열람) |
| 12 | Go 1 and the Future of Go Programs (go1compat) | https://go.dev/doc/go1compat | 지금 판 (2026-12-22 열람) |
| 13 | Russ Cox — Go Turns 10 | https://go.dev/blog/10years | 2019-11-08 |
| 14 | golang/go 저장소 go1 태그의 doc/go1compat.html (Go 1 때의 약속 문서) | https://github.com/golang/go/blob/go1/doc/go1compat.html | go1 태그 (2012-03) |

### 2차 출처

본문의 사실 주장에 쓴 2차 출처는 **없다**.

### 확인하지 못해 뺀 것

| 주장 | 열어 본 곳 | 못 찾은 것 · 뺀 까닭 |
|------|-----------|--------------------|
| "45분짜리 빌드 도중에 Go 가 구상됐다" | 「Go at Google」 §6 · Pike 의 글 | 「Go at Google」 자신이 "origin myth" 라고 부른다. 그래서 사실로 단정하지 않고 1)절에서 그렇게 밝혔다 |
| 2009-11 공개 때의 소개 영상 · 기술 강연의 내용 | 공지 글의 "Check out the video" 링크 | 영상은 열지 않았다. 그 내용은 쓰지 않았다 |
| 2008-03-03 커밋의 현지 시각 | GitHub API 의 커밋 기록 | 기록은 UTC 시각만 준다. 그래서 날짜를 UTC 기준으로 적었다 |
| Go 1 이 나온 정확한 시각 · 공지가 먼저인지 태그가 먼저인지 | Release History · 주간 스냅샷 기록 · 발표 글 | 날짜(2012-03-28)와 대응 스냅샷(weekly.2012-03-27)만 확인했다 |
| "Pike 가 놀란 사용자의 출신이 FAQ 의 첫 불만에 대한 답이 어느 쪽에 먼저 닿았는지를 보여 준다"(영향과 의의의 첫 문단 끝) | Pike 의 글 · Go FAQ | 두 출처를 이은 이 편의 풀이이고, 어느 출처도 그렇게 적지 않는다. 그 절은 출처가 직접 적은 평가만 옮기므로 뺐다 |
