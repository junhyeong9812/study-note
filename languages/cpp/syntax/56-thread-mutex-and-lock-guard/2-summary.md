# cpp/syntax/56 — 스레드 · 뮤텍스 · lock_guard — 정리 (힌트)

이 주제는 목록이 「수요가 확인되면 별도 묶음으로」 미뤄 둔 동시성 묶음의 첫 편이다. 앞에서 넘겨받는 것은 셋이다. [15번](../15-raii-resources-as-types/) (3)절은 `lock_guard` 가 예외 경로에서도 락을 푼다는 것과 그 크기가 참조 하나(8바이트)라는 것을 보이고, 락이 여럿일 때(`scoped_lock`)와 「푼 상태를 기억하는」 `unique_lock` 은 「더 들어가면」으로 넘겼다. [17번](../17-move-constructor-assignment-and-moved-from-state/)은 복사는 안 되고 이동만 되는 타입을 다뤘는데 `std::thread` 가 그런 타입이다. [39번](../39-lambdas-and-captures/) (1)절은 참조로 캡처한 람다를 나중에 부르면 댕글링이 된다는 것을 보였고, 스레드는 「나중에 부르는」 대표적인 자리다. 개념 — 경쟁 조건 · 임계 구역 · 교착의 네 조건 — 은 [`cs/os/15`](../../../../cs/os/15-race-conditions/) · [`cs/os/19`](../../../../cs/os/19-deadlock/)가 정본이고 여기서는 다시 정의하지 않는다. 여기서 보는 것은 **C++ 표준 라이브러리로 스레드를 만들고 잠글 때 코드가 어떤 꼴이어야 하고, 틀린 꼴은 무엇을 내는가**다. 뒤로는 목록의 57번(`atomic` 과 `memory_order`)이 잇는다 — 락 없이 공유하는 쪽은 그 편의 몫이다. 소스 전체는 질문 글의 해당 질문에 실려 있고 여기는 필요한 줄만 싣는다.

## 한눈에 — 쉽게 말하면

**스레드는 「일을 맡긴 사람」이고 `std::thread` 객체는 그 사람과 이어진 「연락처」다. 뮤텍스는 「회의실 열쇠」이고 `lock_guard` 는 「나갈 때 열쇠를 반납하는 손」이다.**

- **연락처를 버리려면 먼저 끝을 정해야 한다.** 기다리거나(`join`) 손을 떼거나(`detach`) 둘 중 하나를 하지 않고 버리면 프로그램이 멈춘다. → **`joinable` 한 `std::thread` 의 소멸자는 `std::terminate` 를 부른다**
- **맡길 때 건넨 서류는 사본이다.** 원본을 고치게 하려면 원본의 위치를 건네야 한다. → **인자는 복사되고, 참조는 `std::ref` 로 넘긴다**
- **열쇠 없이 회의실에 들어가도 막는 사람이 없다.** 열쇠는 약속일 뿐이다. → **뮤텍스는 자기가 무엇을 지키는지 모른다**
- **반납하는 손에 이름이 없으면 그 자리에서 반납된다.** → **이름 없는 `lock_guard` 는 잠그자마자 푼다**
- **열쇠 둘을 서로 다른 차례로 집으면 둘 다 영원히 기다린다.** → **락 둘은 `scoped_lock` 하나로 잡는다**

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 네 질문을 둔다.

1. ★ **`std::thread` 객체는 언제 사라져도 되고, 사라지면 안 될 때 사라지면 무엇이 나오나.**
2. **스레드에 넘긴 인자는 누구의 것이 되나.**
3. ★ **잠그지 않은 공유 변수는 「틀린 값」으로 드러나나 — 맞는 값이 나오면 괜찮은가.**
4. ★ **`lock_guard` 를 썼는데도 깨지는 꼴은 무엇인가 — 이름 없는 잠금 · 차례가 다른 두 락 · 다시 잠그기 · 함수마다 잠그기.**

## 동작 방식

### (0) 이 주제가 쓰는 확인 방법 — 핵심은 여러 번 돌린 범위와 ThreadSanitizer 다

스레드가 낀 프로그램은 한 번 돌려 본 값이 아무것도 말해 주지 않는다. 그래서 이 편의 표는 두 가지로 만든다. 하나는 **같은 실행 파일을 여러 번 돌린 범위**이고(다섯 번에서 2000번), 다른 하나는 **ThreadSanitizer(TSan)** 의 보고다. TSan 은 컴파일러가 메모리 접근마다 검사 코드를 넣고 실행 중에 데이터 레이스를 찾는 도구로, `-fsanitize=thread` 로 켠다(Clang 문서는 「a tool that detects data races」 · 느려지는 정도를 5배에서 15배, 메모리를 5배에서 10배로 적는다). 도구 전반은 [C 갈래 58번](../../../c/syntax/58-ub-tools-warnings-and-sanitizers/)에 있다.

| 확인 방법 | 이 주제에서 | 절 |
|---|---|---|
| 컴파일 진단 | 참조 인자 · 잠금 객체의 복사 · 괄호로 쓴 잠금 선언 | (2) · (4) · (8) |
| ★ 여러 번 돌린 범위 | 카운터의 값 · 끝나지 않은 횟수(`timeout` 의 124) | (3) · (4) · (5) · (7) |
| ★ TSan | 데이터 레이스 · 락 차례의 뒤집힘 · **보고가 없는데 틀린 값** | (3) · (5) · (7) |
| 기계어 | `-O2` 에서 반복문이 덧셈 하나가 된 것 | (3) |
| 종료 코드 | 134 = 128 + 6(`SIGABRT` — `std::terminate`) · 124 = `timeout` 이 죽임 | (1) · (5) · (6) |

### (1) 스레드 객체가 사라지는 순간 — `join` · `detach` · 아무것도 안 함

**언제 쓰나** — `std::thread` 를 지역 변수로 두는 모든 함수에서. 특히 스레드를 만든 줄과 `join` 하는 줄 사이에 던질 수 있는 코드가 있을 때.

```cpp
template <class Thread> static void run(bool fail) {
    Thread worker(work);                 // work 는 50ms 자고 「work done」 을 찍는다
    std::fprintf(stderr, "  joinable before = %d\n", worker.joinable());
    may_throw(fail);                     // fail 이면 std::runtime_error("from main")
    worker.join();
    std::fprintf(stderr, "  joinable after join = %d\n", worker.joinable());
}
```

`main` 은 경우 하나를 골라 `try` 안에서 돌리고 `catch (const std::exception&)` 로 받는다. 전체 소스는 질문 글 1번에 있다.

```text
===== thr01.cpp — g++ · clang++ 같은 결과 · ./x <경우> =====
경우                                  | 표준 오류에 찍힌 것                                              | 종료 코드
j  join 한 뒤 끝난다                   | joinable before = 1 · work done · joinable after join = 0 · main returns | 0
d  detach 한 뒤 끝난다                 | joinable after detach = 0 · main returns  (work done 없음)        | 0
n  둘 다 하지 않는다                    | terminate called without an active exception                   | 134
x  join 앞에서 예외 (std::thread)      | joinable before = 1 · terminate called without an active exception | 134
J  join 앞에서 예외 (std::jthread)     | joinable before = 1 · work done · caught in main: from main · main returns | 0
t  스레드의 함수가 예외를 던진다         | terminate called after throwing an instance of 'std::runtime_error' · what(): from worker | 134
```

- ★ **`n` — `joinable` 한 채로 소멸자가 불리면 `std::terminate` 다.** 표준의 소멸자 절은 한 문장이다 — 「If `joinable()`, calls `terminate()`. Otherwise, has no effects.」(N4849 32.4.2.3). 이동 대입도 같다(32.4.2.4).
- ★ **`x` — `main` 에 `catch` 가 있는데도 닿지 못했다.** 예외가 `run` 을 빠져나가면서 스택 되감기가 `worker` 의 소멸자를 불렀고, `worker` 는 아직 `joinable` 했다. 「caught in main」 은 찍히지 않았다. [15번](../15-raii-resources-as-types/) (2)절의 「손으로 잡고 놓으면 예외 경로에서 샌다」가 여기서는 새는 대신 프로세스를 끝낸다.
- **표준이 소멸자에서 대신 `join` 하거나 `detach` 하지 않는 까닭도 그 절의 주석에 있다.** 암묵적으로 떼어 내면 정확성 버그가, 암묵적으로 기다리면 성능 버그가 생기고 둘 다 예외가 던져질 때만 나타나 찾기 어렵다는 것이다. 그래서 선택을 프로그래머에게 돌렸다.
- ★ **`J` — `std::jthread`(C++20)는 소멸자가 기다린다.** 소멸자의 효과는 「If `joinable()` is true, calls `request_stop()` and then `join()`.」이다(32.4.3.1). 같은 자리에서 예외가 났는데 「work done」 이 먼저 찍히고 `main` 의 `catch` 가 받았다. 표준이 주석에서 걱정한 「성능 버그」 쪽을 고른 타입이다 — 예외가 50ms 늦게 도착했다.
- **`d` — 떼어 낸 스레드의 「work done」 은 찍히지 않았다.** `detach` 뒤 `joinable()` 은 0 이고 소멸자는 아무 일도 하지 않는다. `main` 이 돌아가면 `std::exit` 를 부른 것과 같아(6.9.3.1) 프로세스가 끝났고, 50ms 를 자던 스레드는 일을 마치지 못했다. 떼어 낸 스레드가 지역 변수를 참조로 잡고 있었다면 그 전에 [39번](../39-lambdas-and-captures/) (1)절의 댕글링이 된다.
- **`t` — 스레드의 함수에서 빠져나온 예외는 부른 쪽으로 가지 않는다.** 생성자 절은 「If the invocation of `invoke` terminates with an uncaught exception, `terminate` is called.」라고 적는다(32.4.2.2). `worker.join()` 을 감싼 `try` 는 소용이 없었다. 결과나 예외를 돌려받는 길(`std::promise` · `std::async`)은 이 편의 범위 밖이다.
- **「terminate called …」 두 문장은 libstdc++ 가 찍은 것이다.** 표준은 `std::terminate` 가 불린다는 것까지만 정한다.

### (2) 스레드에 넘긴 인자는 복사된다 — 참조는 `std::ref`

**언제 쓰나** — 스레드의 함수가 참조 매개변수를 받을 때, 그리고 큰 객체를 넘길 때.

```cpp
static void add(int& total, int amount) { total += amount; }
static void look(const Tracker& seen, const Tracker* original);   // &seen == original 인지 찍는다

/* FORM 1 */ std::thread worker(add, total, 5);
/* FORM 2 */ std::thread worker(add, std::ref(total), 5);
/* FORM 3 */ std::thread worker(look, tracker, &tracker);
/* FORM 4 */ std::thread worker(look, std::move(tracker), &tracker);
/* FORM 5 */ std::thread worker(look, std::cref(tracker), &tracker);
```

`Tracker` 는 복사 · 이동 생성자가 「어느 스레드에서 불렸나」를 찍는 타입이다(질문 글 3번).

```text
===== arg01.cpp — g++ · clang++ 같은 결과 =====
FORM 1 | 빌드 실패 — static assertion failed: std::thread arguments must be invocable after conversion to rvalues
FORM 2 | total = 15
FORM 3 | copy  in main thread · same object as the caller's = no
FORM 4 | move  in main thread · same object as the caller's = no
FORM 5 | same object as the caller's = yes   (복사 · 이동 없음)
```

- ★ **생성자는 함수와 인자를 모두 복사(또는 이동)해 새 스레드의 것으로 만든다.** 표준의 말로는 새 스레드가 `invoke(decay-copy(std::forward<F>(f)), decay-copy(std::forward<Args>(args))...)` 를 실행한다(32.4.2.2). `FORM 3` 에서 매개변수가 `const Tracker&` 인데도 부른 쪽의 객체와 다른 객체였다.
- **복사는 만드는 쪽 스레드에서 일어난다.** 같은 문단이 `decay-copy` 호출은 「evaluated in the constructing thread」 라고 적고, 출력도 「in main thread」 였다. 그래서 생성자가 돌아온 뒤에는 원본이 사라져도 된다. 다만 포인터를 넘기면 복사되는 것은 포인터뿐이다 — `FORM 3` 의 `&tracker` 처럼 가리키는 객체는 여전히 원본이라 스레드가 쓰는 동안 살아 있어야 한다.
- ★ **`FORM 1` 은 컴파일되지 않는다.** 사본은 rvalue 로 건네지는데 `int&` 는 rvalue 에 묶이지 않는다. 표준은 `is_invocable_v<decay_t<F>, decay_t<Args>...>` 를 요구하고(32.4.2.2 의 Mandates) libstdc++ 는 그것을 `static_assert` 로 알린다. 조용히 사본을 고치고 끝나는 대신 막아 주는 자리다.
- **원본을 건네려면 `std::ref` · `std::cref` 로 감싼다.** `FORM 2` 에서 `total` 이 15 가 됐고 `FORM 5` 는 같은 객체였다. 이때부터 수명은 부른 쪽의 책임이다 — 원본은 스레드가 끝날 때까지 살아 있어야 한다.
- **`std::thread` 자신은 복사되지 않고 이동만 된다**([17번](../17-move-constructor-assignment-and-moved-from-state/)). `std::vector<std::thread>` 에 `emplace_back` 으로 넣는 (3)절의 꼴이 그래서 된다.

### (3) 잠그지 않은 카운터 — 데이터 레이스와 「맞는 값」

**언제 쓰나** — 「돌려 보니 값이 맞았다」를 근거로 락을 빼려 할 때.

```cpp
constexpr int THREADS = 4;
constexpr int ROUNDS = 1'000'000;
long counter = 0;
std::mutex counter_mutex;

static void work() {
    for (int i = 0; i < ROUNDS; ++i) {
        /* FORM 1 : 아무것도 없다 */
        /* FORM 2 : */ std::lock_guard<std::mutex> guard(counter_mutex);
        ++counter;
    }
}
```

`main` 은 스레드 넷에 `work` 를 맡기고 모두 `join` 한 뒤 `expected 4000000  got …` 을 찍는다(질문 글 4번).

```text
===== race01.cpp — -std=c++20 -Wall -Wextra -pedantic · 칸마다 다섯 번 돌린 got 의 범위 (경고는 모두 0건) =====
             | g++ -O0             | g++ -O2             | clang++ -O0         | clang++ -O2
FORM 1 없음   | 1187211 ~ 1717732   | 4000000 ~ 4000000   | 1136825 ~ 1340456   | 4000000 ~ 4000000
FORM 2 잠금   | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000

===== FORM 1 · -O2 를 2000번 =====
g++      : 4000000 이 1940번 · 3000000 이 59번 · 2000000 이 1번
clang++  : 4000000 이 1939번 · 3000000 이 60번 · 2000000 이 1번

===== FORM 1 · -O2 -S · work() =====
_ZL4workv:
	addq	$1000000, counter(%rip)
	ret
```

- ★ **`FORM 1` 은 데이터 레이스이고, 데이터 레이스는 미정의 동작(UB)이다.** 표준은 두 스레드의 접근이 같은 메모리 위치를 건드리고 하나 이상이 쓰기이며 적어도 하나가 원자적이지 않고 어느 쪽도 다른 쪽보다 먼저 일어난다고 정해지지 않았으면 데이터 레이스라 하고 「Any such data race results in undefined behavior.」라고 적는다(6.9.2.1 의 21문단). `++counter` 가 왜 갱신을 잃는지는 [`cs/os/15`](../../../../cs/os/15-race-conditions/) 1절에, happens-before 는 [`cs/language/13`](../../../../cs/language/13-language-memory-model/) 2절에 있다.
- ★ **`-O2` 에서 다섯 번 모두 4000000 이 나왔다 — 그런데 고쳐진 것이 아니다.** 두 컴파일러는 백만 번 도는 반복문을 덧셈 하나(`addq $1000000`)로 바꿨다. 스레드 하나가 하는 일이 「읽고 · 백만을 더하고 · 쓰기」 한 번으로 줄어 겹칠 틈이 좁아졌을 뿐이고, 2000번 돌리자 약 3%가 백만 단위로 값을 잃었다. 다섯 번 돌린 표만 봤다면 「`-O2` 에서는 괜찮다」고 적었을 것이다.
- **틀린 값이 백만의 배수라는 것도 같은 까닭이다.** `-O0` 에서는 한 번의 증가가 사라지고 `-O2` 에서는 한 스레드의 몫이 통째로 사라졌다. UB 의 결과는 최적화 수준에 따라 꼴부터 달라진다.
- **`FORM 2` 는 네 칸의 스무 번이 모두 4000000 이다.** 잠그는 연산과 푸는 연산 사이에는 표준이 차례를 준다 — 같은 뮤텍스에 대한 앞선 `unlock()` 은 뒤의 `lock()` 과 「synchronize with」 한다(32.5.3.2). 그래서 잠근 구간끼리는 데이터 레이스의 정의에서 빠진다.
- **컴파일 경고는 어느 칸에도 없었다.** 잠그지 않은 공유 변수는 문법으로는 평범한 전역 변수다. 이것을 보는 것은 TSan 이다.

```text
===== race01.cpp — -std=c++20 -O1 -g -fsanitize=thread =====
FORM 1 · clang++            : WARNING: ThreadSanitizer: data race 1건 · SUMMARY 가 가리킨 줄은 ++counter (in work()) · exit 66
FORM 1 · g++ (setarch -R)   : WARNING: ThreadSanitizer: data race 2건 · exit 66
FORM 2 · clang++ · g++      : 보고 없음 · got 4000000 · exit 0
```

- ★ **TSan 은 값이 맞든 틀리든 보고한다.** `FORM 1` 의 clang++ 빌드는 어떤 실행에서는 `got 4000000` 을 찍으면서 데이터 레이스를 보고하고 66 으로 끝났다. 보고는 「Write of size 8 … by thread T2」 와 「Previous write … by thread T1」 두 접근의 스택, 그리고 「Location is global 'counter'」 로 이뤄진다.
- **g++ 13 의 TSan 빌드는 이 커널에서 그냥 돌리면 시작하지 못하는 실행이 있었다.** 스무 번 가운데 열다섯 번이 「FATAL: ThreadSanitizer: unexpected memory mapping」 으로 끝났고, 주소 무작위화를 끄고(`setarch -R`) 돌리면 시작했다. clang++ 18 빌드는 그대로 돌았다. 도구가 조용한 것과 도구가 돌지 않은 것을 가려야 한다.

### (4) 이름 없는 잠금 — 컴파일되지만 아무것도 지키지 않는 줄

**언제 쓰나** — `lock_guard` 를 쓴 줄을 코드에서 읽을 때마다. 변수 이름이 있는지를 본다.

```cpp
/* FORM 3 */ std::lock_guard<std::mutex>{counter_mutex};
/* FORM 4 */ std::unique_lock<std::mutex>(counter_mutex);
/* FORM 5 */ std::scoped_lock(counter_mutex);
/* FORM 6 */ std::lock_guard<std::mutex>(counter_mutex);
```

(3)절의 `work()` 에서 잠그는 줄만 위의 것으로 바꿨다.

```text
===== race01.cpp — -std=c++20 -Wall -Wextra -pedantic · 다섯 번 돌린 got 의 범위 (expected 4000000) =====
        | g++ -O0 (경고)            | g++ -O2             | clang++ -O0 (경고)        | clang++ -O2
FORM 3  | 3873658 ~ 3898177 (0건)   | 3766842 ~ 3843399   | 3880758 ~ 3903462 (0건)   | 3770911 ~ 3848903
FORM 4  | 1040418 ~ 1468540 (1건)   | 4000000 ~ 4000000   | 1130273 ~ 1676922 (1건)   | 4000000 ~ 4000000
FORM 5  | 1172635 ~ 1636211 (2건)   | 4000000 ~ 4000000   | error: cannot use parentheses when declaring variable with deduced class template specialization type
FORM 6  | error: no matching function for call to 'std::lock_guard<std::mutex>::lock_guard()'  (clang++ 도 error)
```

- ★ **`FORM 3` — 이름 없는 임시 객체는 그 문장이 끝날 때 사라진다.** 잠그고 곧바로 풀었고 `++counter` 는 락 밖에서 돌았다. 잠그고 푸는 데 드는 시간 때문에 겹치는 일이 줄어 값이 「거의 맞아」 보인다 — 그리고 **두 컴파일러 모두 경고가 0건**이었다. TSan 은 이 꼴을 데이터 레이스로 보고했다.
- ★ **`FORM 4` — 괄호는 선언으로 읽힌다.** `std::unique_lock<std::mutex>(counter_mutex);` 는 「`counter_mutex` 라는 이름의 `unique_lock` 지역 변수를 기본 생성한다」는 뜻이 된다. 전역 뮤텍스는 가려질 뿐 잠기지 않는다. 결과는 `FORM 1` 과 같은 꼴이고(`-O2` 의 4000000 도 같은 착시다), 경고는 하나 났다 — g++ 의 `-Wparentheses`, clang++ 의 `-Wvexing-parse`.
- **`FORM 6` — `lock_guard` 는 기본 생성자가 없어서 같은 실수가 컴파일 에러가 된다.** 막아 준 것은 우연히 그 타입에 기본 생성자가 없었기 때문이다.
- **`FORM 5` — 두 컴파일러가 갈렸다.** g++ 13 은 뮤텍스가 0개인 `scoped_lock<>` 변수의 선언으로 받아들여(경고 둘 — `-Wparentheses` · `-Wunused-variable`) 잠그지 않은 채 돌았고, clang++ 18 은 에러를 냈다. 어느 쪽이 표준에 맞는지는 확인하지 않았다.
- **고치는 법은 하나다 — 이름을 붙인다.** `std::lock_guard<std::mutex> guard(counter_mutex);`

### (5) 뮤텍스 둘 — 잠그는 차례와 `scoped_lock`

**언제 쓰나** — 한 연산이 객체 둘을 함께 잠가야 할 때(이체 · 맞바꾸기 · 비교).

```cpp
struct Account { std::mutex mutex; long balance = 1000; };

static void transfer(Account& from, Account& to, long amount) {
/* FORM 1 */ std::lock_guard<std::mutex> first(from.mutex);
             std::lock_guard<std::mutex> second(to.mutex);
/* FORM 2 */ std::scoped_lock both(from.mutex, to.mutex);
/* FORM 3 */ bool from_first = std::less<Account*>{}(&from, &to);
             std::lock_guard<std::mutex> first(from_first ? from.mutex : to.mutex);
             std::lock_guard<std::mutex> second(from_first ? to.mutex : from.mutex);
    from.balance -= amount;
    to.balance += amount;
}
```

한 스레드는 `transfer(a, b, 1)` 을, 다른 스레드는 `transfer(b, a, 1)` 을 `ROUNDS` 번씩 부른다(질문 글 6번).

```text
===== dead01.cpp — -O2 · ROUNDS 100000 · 꼴마다 열 번 · 5초 안에 끝나지 않으면 timeout 이 124 (g++ · clang++ 같은 결과) =====
FORM 1 | 끝남 0 · 끝나지 않음 10
FORM 2 | 끝남 10 · 끝나지 않음 0 · a = 1000  b = 1000  sum = 2000
FORM 3 | 끝남 10 · 끝나지 않음 0 · a = 1000  b = 1000  sum = 2000

===== FORM 1 (g++ -O2) · ROUNDS 를 줄여 200번씩 · 2초 안에 끝나지 않은 횟수 =====
ROUNDS=1 : 8    ROUNDS=10 : 14    ROUNDS=100 : 47    ROUNDS=1000 : 143
```

- ★ **`FORM 1` 은 함수 하나만 보면 틀린 데가 없다.** 두 락 모두 `lock_guard` 로 잡았고 예외에도 풀린다. 틀린 것은 **두 호출을 나란히 놓았을 때 잠그는 차례가 반대**라는 것이다. 한 스레드가 `a` 를 잡고 `b` 를 기다리는 동안 다른 스레드가 `b` 를 잡고 `a` 를 기다린다 — [`cs/os/19`](../../../../cs/os/19-deadlock/) 1절의 네 조건이 다 찼다.
- ★ **한 번씩만 옮겨도 200번에 8번은 멈췄다.** 횟수를 줄이면 드물어질 뿐 없어지지 않는다. 테스트가 한 번 통과한 것은 이 버그가 없다는 근거가 못 된다.
- ★ **`FORM 2` — `std::scoped_lock`(C++17)은 여럿을 교착 없이 잡는다.** 뮤텍스가 둘 이상이면 생성자가 `std::lock(m...)` 을 부르고(32.5.4.2), `std::lock` 은 「The sequence of calls does not result in deadlock, but is otherwise unspecified」 라고 정해져 있다(32.5.5). 주석은 「try-and-back-off 같은 교착 회피 알고리즘」을 쓰되 어느 것인지는 정하지 않는다고 적는다. libstdc++ 13 의 구현은 하나를 잠그고 나머지를 `try_lock` 으로 시도하다가 실패하면 모두 풀고 실패한 것부터 다시 시작한다.
- **`FORM 3` — 차례를 하나로 정해도 된다.** 주소가 작은 쪽부터 잠그면 두 호출의 차례가 같아진다([`cs/os/19`](../../../../cs/os/19-deadlock/) 5절의 락 순서). 포인터의 대소는 `std::less` 로 견준다. 이 방법은 잠글 대상을 한 자리에서 다 알 때만 쓸 수 있다.
- ★ **TSan 은 멈추지 않은 실행에서도 이 꼴을 보고했다.** 두 스레드를 **하나가 끝난 뒤에** 다음을 돌려 교착이 일어날 수 없는 실행(`./x 1 s`)에서 `FORM 1` 은 「WARNING: ThreadSanitizer: lock-order-inversion (potential deadlock)」 과 「Cycle in lock order graph: M0 => M1 => M0」 을 냈고 66 으로 끝났다. `FORM 2` · `FORM 3` 은 보고가 없었다. 실제로 멈춰 봐야 아는 버그를 잠근 차례의 기록만으로 알린 것이다.

### (6) 같은 스레드가 같은 뮤텍스를 두 번 — `std::mutex` 와 `std::recursive_mutex`

**언제 쓰나** — 잠그는 공개 함수가 같은 객체의 다른 잠그는 공개 함수를 부를 때.

```cpp
void add(int amount) { std::lock_guard<Mutex> guard(mutex_); value_ += amount; }
void add_twice(int amount) {
    std::lock_guard<Mutex> guard(mutex_);
    /* FORM 1 · 2 */ add(amount); add(amount);
    /* FORM 3     */ add_unlocked(amount); add_unlocked(amount);   // 잠그지 않는 private 함수
}
```

```text
===== self01.cpp — timeout 3 ./x (g++ · clang++ 같은 결과 · 경고 0건) =====
FORM 1 std::mutex                 | add_twice holds the lock · (끝나지 않음) exit 124
FORM 2 std::recursive_mutex       | add_twice holds the lock · value = 10 · exit 0
FORM 3 std::mutex + 안쪽 함수       | add_twice holds the lock · value = 10 · exit 0
```

- ★ **`FORM 1` 은 스레드가 하나뿐인데 멈췄다.** `std::mutex` 의 `lock()` 은 「부르는 스레드가 그 뮤텍스를 갖고 있지 않다」를 사전 조건으로 둔다(32.5.3.2). 사전 조건을 어긴 호출은 동작이 정의되지 않고(16.5.4.11), 표준의 주석은 「프로그램이 교착할 수 있다」고 적는다(32.5.3.2.1). 이 환경에서는 매번 멈췄다. 이 꼴은 TSan 빌드에서도 보고 없이 멈추기만 했다.
- **`FORM 2` — `std::recursive_mutex` 는 가진 스레드가 다시 잠글 수 있다**(32.5.3.2.2). 돌기는 한다. 다만 「지금 몇 겹으로 잠겼나」에 기대는 코드가 되고, 안쪽 함수가 불변식이 깨진 중간 상태에서 불릴 수 있다는 것을 가린다.
- ★ **`FORM 3` — 잠그는 공개 함수와 잠그지 않는 안쪽 함수로 나눈다.** 공개 함수가 한 번 잠그고 안쪽 함수들을 부른다. 잠금이 어디서 시작해 어디서 끝나는지가 공개 함수의 몸 하나에 보인다.

### (7) 함수마다 잠가도 깨지는 것 — 락의 범위는 불변식의 범위다

**언제 쓰나** — 「멤버 함수가 전부 `lock_guard` 로 시작하니 이 클래스는 스레드에 안전하다」고 말하려 할 때.

```cpp
long balance()               { std::lock_guard<std::mutex> guard(mutex_); return balance_; }
void set_balance(long value) { std::lock_guard<std::mutex> guard(mutex_); balance_ = value; }
void deposit(long amount)    { std::lock_guard<std::mutex> guard(mutex_); balance_ += amount; }

/* FORM 1 */ account.set_balance(account.balance() + 1);
/* FORM 2 */ account.deposit(1);
```

스레드 넷이 20만 번씩 잔액을 1 올린다(질문 글 8번).

```text
===== step01.cpp — 기대 800000 =====
g++ -O2      FORM 1 : got 365886 ~ 399721 (다섯 번)      FORM 2 : 800000 ~ 800000
clang++ -O2  FORM 1 : got 360857 ~ 415243 (다섯 번)      FORM 2 : 800000 ~ 800000
clang++ -fsanitize=thread  FORM 1 : ThreadSanitizer 경고 0건 · got 318644 · exit 0
clang++ -fsanitize=thread  FORM 2 : ThreadSanitizer 경고 0건 · got 800000 · exit 0
```

- ★ **`FORM 1` 에는 데이터 레이스가 없다 — 그런데 값의 절반이 사라졌다.** `balance_` 를 건드리는 접근은 전부 락 안에 있다. 그러나 「읽기」와 「쓰기」가 **서로 다른 잠금 구간**이라 그 사이에 다른 스레드가 끼어든다. 읽은 값에 1 을 더해 쓰는 순간 그 값은 이미 낡았다. 데이터 레이스와 경쟁 조건이 다른 것이라는 설명은 [`cs/os/15`](../../../../cs/os/15-race-conditions/) 3절에 있다.
- ★ **TSan 은 조용했다.** 이 도구가 찾는 것은 데이터 레이스다. 「보고 0건」 은 돌린 실행에서 데이터 레이스를 찾지 못했다는 뜻이지 결과가 맞다는 뜻이 아니다.
- **잠가야 하는 것은 변수가 아니라 「한 덩어리여야 하는 연산」이다.** 읽고 · 셈하고 · 쓰는 것이 한 덩어리라면 그 전체가 한 잠금 구간이어야 한다(`deposit`). 그래서 인터페이스도 그 덩어리를 함수 하나로 내놓아야 하고, `balance()` 와 `set_balance()` 를 따로 내놓은 설계가 이미 틀린 쓰임을 부른다.
- **뮤텍스와 그것이 지키는 데이터의 짝은 타입에 없다.** `balance_` 를 락 없이 읽는 멤버 함수를 하나 더 써도 컴파일러는 말하지 않는다. Rust 의 `Mutex<T>` 는 데이터를 락 안에 넣어 잠가야만 꺼낼 수 있게 한다([Rust 갈래 52번](../../../rust/syntax/52-mutex-rwlock-arc-and-poisoning/)) — C++ 의 `std::mutex` 에는 그 장치가 없다.

### (8) 잠금 객체 셋 — `lock_guard` · `scoped_lock` · `unique_lock`

**언제 쓰나** — 잠그는 줄을 쓸 때 셋 가운데 하나를 고를 때.

```text
===== guard01.cpp — g++ · clang++ 같은 결과 =====
std::mutex                         copy 0  move 0  sizeof 40
lock_guard<mutex>                  copy 0  move 0  sizeof 8
scoped_lock<mutex>                 copy 0  move 0  sizeof 8
scoped_lock<mutex, mutex>          copy 0  move 0  sizeof 16
unique_lock<mutex>                 copy 0  move 1  sizeof 16
unique_lock defer_lock    : owns = 0  first free = 1
after lock()              : owns = 1  first free = 0
after unlock()            : owns = 0  first free = 1
returned from a function  : owns = 1  first free = 0
hardware_concurrency      : 24
```

`first free` 는 다른 스레드에서 `try_lock` 이 성공했는지다(질문 글 9번).

- **`std::mutex` 는 복사도 이동도 안 된다**(32.5.3.2 — 「neither copyable nor movable」). 뮤텍스를 멤버로 가진 클래스는 그래서 복사 · 이동이 암묵적으로 지워진다([18번](../18-rule-of-zero-three-five-default-delete/)). (5)절의 `Account` 가 그렇다.
- ★ **`lock_guard` — 하나를, 그 블록 끝까지.** 복사도 이동도 안 되고 중간에 풀 수 없다. 할 수 있는 일이 가장 적어서 읽는 사람이 「이 블록 끝까지 잠겨 있다」를 바로 안다. 복사하려 하면 지워진 생성자를 쓴다는 컴파일 에러가 난다.
- ★ **`scoped_lock`(C++17) — 여럿을 한꺼번에, 그 블록 끝까지.** 하나만 넘기면 `lock_guard` 와 같은 일을 하고 크기도 같았다. 둘을 넘기면 참조 둘(16바이트)이다. 템플릿 인자를 적지 않아도 된다(CTAD — [32번](../32-class-templates-and-ctad/)).
- ★ **`unique_lock` — 잠긴 상태를 기억하고, 풀었다 다시 잠그고, 이동한다.** `std::defer_lock` 으로 잠그지 않은 채 만들 수 있고 `lock()` · `unlock()` · `owns_lock()` 이 있으며 함수가 돌려줄 수 있다. 값은 16바이트다([15번](../15-raii-resources-as-types/) (5)절). 조건 변수의 `wait` 가 이 타입을 요구한다 — 기다리는 동안 풀어야 하기 때문이다(이 편의 범위 밖).
- **`std::thread::hardware_concurrency()` 는 힌트다.** 표준은 「This value should only be considered to be a hint」 라 적고 알 수 없으면 0 을 돌려주라고 권한다(32.4.2.6). 이 PC 에서는 24 였다.

## 문법 — 형태와 규칙

### 형태

```cpp
std::thread worker(function, argument, std::ref(shared));   // 인자는 복사 · 참조는 std::ref
worker.join();                                               // 끝나기를 기다린다 — 그 뒤 joinable() == false
std::jthread worker(function);                               // C++20 — 소멸자가 join 한다
std::lock_guard<std::mutex> guard(mutex);                    // 하나 · 블록 끝까지
std::scoped_lock both(first_mutex, second_mutex);            // C++17 — 여럿 · 교착 없이
std::unique_lock<std::mutex> lock(mutex, std::defer_lock);   // 나중에 lock() · 중간에 unlock()
```

이 조각은 형태만 보인다. 출력은 모두 (1) \~ (8)의 파일에서 받은 것이다.

### 규칙

- ★ **`std::thread` 는 사라지기 전에 `join` 이나 `detach` 가 끝나 있어야 한다.** 예외 경로까지 그렇게 하려면 `std::jthread` 를 쓴다((1)).
- **스레드의 함수에서 예외가 빠져나가게 두지 않는다**((1)).
- ★ **참조로 넘기려면 `std::ref` — 그리고 원본을 스레드보다 오래 살린다**((2)).
- ★ **두 스레드가 건드리고 하나라도 쓰는 변수는 같은 뮤텍스로 잠근다.** 값이 맞게 나오는지는 근거가 아니다((3)).
- ★ **잠금 객체에는 이름을 붙인다**((4)).
- **락 둘은 `std::scoped_lock` 하나로 잡거나 차례를 하나로 정한다**((5)).
- **잠근 채로 같은 뮤텍스를 잠그는 함수를 부르지 않는다**((6)).
- ★ **한 덩어리여야 하는 연산 전체를 한 잠금 구간에 둔다**((7)).

### 금지 사례 — 표로 적는다

| 쓴 꼴 | 이 환경에서 본 것 | 층 | 절 |
|---|---|---|---|
| `joinable` 한 `std::thread` 가 스코프를 벗어남 | `terminate called without an active exception` · 134 | 표준(`std::terminate`) | (1) |
| 스레드의 함수가 예외를 던짐 | `terminate called after throwing …` · 134 | 표준(`std::terminate`) | (1) |
| `std::thread worker(add, total, 5);` — `add(int&, int)` | `static assertion failed` | 컴파일 에러 | (2) |
| 잠그지 않은 `++counter` | 틀린 값 · 가끔 맞는 값 · 경고 0건 | UB | (3) |
| `std::lock_guard<std::mutex>{m};` | 조금 틀린 값 · 경고 0건 | UB(잠금 밖의 접근) | (4) |
| `std::unique_lock<std::mutex>(m);` | 틀린 값 · 경고 1건 | UB(잠금 밖의 접근) | (4) |
| 두 락을 호출마다 다른 차례로 | 끝나지 않음(124) | 교착 — 표준은 막지 않는다 | (5) |
| 가진 `std::mutex` 를 다시 `lock()` | 끝나지 않음(124) | UB | (6) |
| `set_balance(balance() + 1)` | 틀린 값 · TSan 0건 | 정의된 동작 · 논리 오류 | (7) |

## 어디서 틀리나

### 1. 「`catch` 가 있으니 예외가 나도 프로그램은 산다」

(1)의 `x` 는 `main` 의 `catch` 에 닿기 전에 134 로 끝났다. 되감기가 `joinable` 한 `std::thread` 의 소멸자를 불렀기 때문이다.

### 2. 「매개변수가 참조니까 원본이 넘어간다」

(2)에서 `const Tracker&` 매개변수는 사본을 봤고 `int&` 매개변수는 컴파일되지 않았다. 원본은 `std::ref` 로만 넘어간다.

### 3. 「돌려 보니 값이 맞았다」

(3)의 `-O2` 빌드는 다섯 번 모두 4000000 을 찍었고 2000번 가운데 약 60번은 틀렸다. TSan 은 값이 맞은 실행에서도 데이터 레이스를 보고했다.

### 4. 「`lock_guard` 를 썼으니 잠겼다」

(4)의 `FORM 3` 은 `lock_guard` 가 있는데 잠금 밖에서 셌고 경고도 없었다. 이름이 없었다.

### 5. 「테스트에서 교착이 안 났다」

(5)에서 한 번씩만 옮기는 실행은 200번 가운데 192번 끝났다. 남은 8번이 운영에서 난다.

### 6. 「멤버 함수마다 잠그면 스레드에 안전하다」

(7)의 `FORM 1` 은 모든 접근이 락 안에 있었고 TSan 이 조용했으며 값은 절반이었다.

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | `joinable` 한 `std::thread` 의 소멸 · 이동 대입은 `std::terminate` · 스레드의 함수를 빠져나온 예외도 `std::terminate` · 인자는 만드는 쪽 스레드에서 `decay-copy` · 데이터 레이스는 UB · 가진 `std::mutex` 를 다시 잠그면 UB · `std::lock` 과 둘 이상의 `scoped_lock` 은 교착하지 않음 · 뮤텍스는 복사 · 이동 불가 | N4849 32.4.2 · 6.9.2.1 · 32.5.3.2 · 32.5.4 · 32.5.5 |
| **조건부 표준** | 특정 버전부터 | `std::thread` · `std::mutex` · `lock_guard` · `unique_lock` · `std::lock` 은 C++11 · `scoped_lock` 은 C++17 · `std::jthread` 는 C++20 | cppreference 의 각 쪽 |
| **라이브러리** | 이 버전의 libstdc++ | 「terminate called …」 두 문장 · `static_assert` 의 문구 · `std::lock` 이 쓰는 알고리즘 · `sizeof` 값들 | (1) · (2) · (5) · (8) |
| **컴파일러 · 도구** | 이 버전이 한 것 | `-O2` 에서 반복문이 덧셈 하나가 됨 · `FORM 4` 의 경고 이름 · `FORM 5` 에서 갈린 두 컴파일러 · TSan 의 보고와 g++ 빌드가 시작하지 못한 실행 | (3) · (4) · (5) |
| ★ **UB** | 아무 일이나 | 잠그지 않은 카운터의 모든 값(맞은 4000000 포함) · 다시 잠갔을 때 「멈춘다」는 것 | (3) · (4) · (6) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 스레드를 지역 변수로 둔다 | `std::jthread`(C++20) | `std::thread` 를 만들고 함수 끝에서 `join()` 한 줄에 기대기 |
| 스레드가 부른 쪽의 객체를 고쳐야 한다 | `std::ref` + 원본이 더 오래 산다는 보장 | 참조 매개변수만 믿기 · `detach` 한 스레드에 지역 변수의 참조 |
| 락 하나 · 블록 끝까지 | `std::lock_guard`(또는 `std::scoped_lock`) | `mutex.lock()` · `mutex.unlock()` 을 손으로([15번](../15-raii-resources-as-types/) (3)) |
| 락 둘 이상 | `std::scoped_lock both(a, b);` | `lock_guard` 둘을 호출마다 다른 차례로 |
| 중간에 풀어야 한다 · 잠금을 돌려줘야 한다 | `std::unique_lock` | `lock_guard` 를 블록으로 쪼개 억지로 맞추기 |
| 공개 함수가 다른 공개 함수를 쓴다 | 잠그지 않는 안쪽 함수로 나눈다 | `std::recursive_mutex` 로 덮기 |
| 읽고 나서 쓰는 연산 | 그 전체를 함수 하나 · 잠금 구간 하나로 | 읽는 함수와 쓰는 함수를 따로 잠그기 |
| 락이 맞는지 확인 | TSan 빌드로 테스트를 돌린다 + 「한 덩어리」는 사람이 읽는다 | 값이 맞게 나온 실행 몇 번 |

## 핵심 문장

1. ★ **`joinable` 한 `std::thread` 가 사라지면 `std::terminate` 다 — 예외가 `join` 앞에서 나면 `catch` 에 닿기 전에 134 로 끝났다. `std::jthread` 는 소멸자가 `join` 한다.**
2. **스레드에 넘긴 인자는 만드는 쪽 스레드에서 복사된다. 참조 매개변수에 그냥 넘기면 컴파일되지 않고 `std::ref` 로 감싸야 원본이 간다.**
3. ★ **잠그지 않은 카운터는 데이터 레이스(UB)다. `-O2` 에서는 다섯 번 모두 4000000 이 나왔고 2000번 가운데 약 60번은 백만 단위로 틀렸다 — 맞는 값은 근거가 아니다.**
4. ★ **`std::lock_guard<std::mutex>{m};` 는 잠그자마자 풀고, 두 컴파일러 모두 경고가 없었다. 잠금 객체에는 이름을 붙인다.**
5. **락 둘을 호출마다 다른 차례로 잡으면 교착이다 — 한 번씩만 옮겨도 200번에 8번 멈췄다. `std::scoped_lock` 은 둘을 교착 없이 잡는다.**
6. **가진 `std::mutex` 를 같은 스레드가 다시 잠그면 UB 이고 이 환경에서는 멈췄다. 잠그지 않는 안쪽 함수로 나눈다.**
7. ★ **함수마다 잠가도 「읽고 나서 쓰기」가 두 잠금 구간이면 값이 사라진다 — 데이터 레이스는 없고 TSan 도 조용했다. 락의 범위는 불변식의 범위다.**

## 관련 자료

- [15번 — RAII](../15-raii-resources-as-types/) (3) · (5) — `lock_guard` 가 예외 경로에서 푸는 것과 잠금 객체의 크기. 이 편은 그 뒤 — 이름 없는 잠금 · 락 둘 · 잠금 구간의 범위 — 를 맡는다.
- [14번 — 소멸자](../14-destructors-and-deterministic-destruction/) (7) — 소멸자와 `std::terminate`. [17번 — 이동](../17-move-constructor-assignment-and-moved-from-state/) — 이동만 되는 타입.
- [39번 — 람다와 캡처](../39-lambdas-and-captures/) (1) — 참조 캡처를 나중에 부르면. 스레드에 람다를 넘길 때 그대로 적용된다.
- [`cs/os/15` — 경쟁 조건](../../../../cs/os/15-race-conditions/) — `counter++` 가 명령 셋인 것 · 데이터 레이스와 경쟁 조건의 차이 · check-then-act. [`cs/os/16` — 락](../../../../cs/os/16-locks-and-spinlocks/) — 뮤텍스가 무엇으로 만들어지나.
- [`cs/os/19` — 교착](../../../../cs/os/19-deadlock/) — 네 조건과 락 순서. [`cs/os/20`](../../../../cs/os/20-concurrency-bugs/) — 교착이 아닌 동시성 버그.
- [`cs/language/13` — 언어 메모리 모델](../../../../cs/language/13-language-memory-model/) — happens-before 와 C 의 데이터 레이스 실험.
- [Rust 갈래 49번](../../../rust/syntax/49-threads-spawn-join-and-move-closures/) · [52번](../../../rust/syntax/52-mutex-rwlock-arc-and-poisoning/) — 같은 일을 컴파일러가 막는 쪽. [Go 갈래 32번](../../../go/syntax/32-sync-mutex-rwmutex-waitgroup-once/) · [35번](../../../go/syntax/35-data-races-and-the-race-detector/) — `sync.Mutex` 와 `-race`. [Java 갈래 33번](../../../java/syntax/33-synchronized-and-volatile/) — `synchronized`.
- [C 갈래 58번](../../../c/syntax/58-ub-tools-warnings-and-sanitizers/) — 새니타이저 전반과 「조용하다」의 뜻.

## 용어 풀이

> **`joinable`** — `std::thread` 객체가 실행 흐름 하나와 이어져 있는 상태. 만든 뒤부터 `join` · `detach` · 이동으로 넘겨주기 전까지다.\
> 예: (1)의 `joinable before = 1`.

> **데이터 레이스(data race)** — 두 스레드가 같은 메모리 위치를 동기화 없이 건드리고 하나 이상이 쓰는 것. C++ 에서는 UB 다.\
> 예: (3)의 `FORM 1`.

> **잠금 구간** — 락을 잡은 때부터 푸는 때까지. `lock_guard` 에서는 선언한 줄부터 그 블록의 끝까지다.\
> 예: (7)에서 `balance()` 와 `set_balance()` 는 서로 다른 잠금 구간이다.

> **교착(deadlock)** — 스레드들이 서로가 가진 락을 기다리며 아무도 나아가지 못하는 상태.\
> 예: (5)의 `FORM 1`.

> **ThreadSanitizer(TSan)** — 실행 중의 메모리 접근과 락을 기록해 데이터 레이스와 락 차례의 뒤집힘을 보고하는 도구.\
> 예: (3)의 `WARNING: ThreadSanitizer: data race`.

## 더 들어가면

- **조건 변수(`std::condition_variable`)와 `unique_lock`** — 기다리는 동안 락을 푸는 `wait` · 깨어난 뒤 조건을 다시 보는 까닭. 이 편은 돌리지 않았다.
- **`std::jthread` 의 멈춤 요청(`stop_token`)** — 소멸자가 `request_stop()` 을 먼저 부른다는 것까지만 적었다. 스레드의 함수가 그 요청을 받는 쪽은 돌리지 않았다.
- **결과와 예외를 돌려받기(`std::async` · `std::promise` · `std::future`)** — (1)의 `t` 가 가리키는 자리다. 다루지 않았다.
- **읽는 쪽이 많을 때(`std::shared_mutex` · `std::shared_lock`)** · **시간 제한(`std::timed_mutex`)** · **한 번만 초기화(`std::call_once`)** — 다루지 않았다.
- **Clang 의 `-Wthread-safety`** — 뮤텍스와 데이터의 짝을 주석(attribute)으로 적어 컴파일할 때 검사하는 기능. (7)의 「짝이 타입에 없다」를 메우는 쪽인데 돌리지 않았다.
- **`FORM 5` 에서 어느 컴파일러가 표준에 맞는가** — 확인하지 않았다.
- **락 없이 공유하기** — 목록의 57번(`atomic` 과 `memory_order`)의 몫이다.

## 실행 환경

**기준 소스** — C++20 대응 공개 초안 [**N4849**](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/n4849.pdf)에서 다음 문장을 본문에서 직접 찾아 읽었다 — 32.4.2.3 의 「Effects: If joinable(), calls terminate(). Otherwise, has no effects.」와 그 주석(「Either implicitly detaching or joining a joinable() thread in its destructor could result in difficult to debug correctness (for detach) or performance (for join) bugs encountered only when an exception is thrown.」) · 32.4.2.2 의 Mandates 와 「The new thread of execution executes invoke(decay-copy(std::forward&lt;F&gt;(f)), decay-copy(std::forward&lt;Args&gt;(args))...) with the calls to decay-copy being evaluated in the constructing thread.」 · 「If the invocation of invoke terminates with an uncaught exception, terminate is called.」 · 32.4.3.1 의 「If joinable() is true, calls request_stop() and then join().」 · 6.9.2.1 21문단의 「The execution of a program contains a data race if it contains two potentially concurrent conflicting actions, at least one of which is not atomic, and neither happens before the other … Any such data race results in undefined behavior.」 · 32.5.3.2 의 「The mutex types are neither copyable nor movable.」 · `m.lock()` 의 「Preconditions: … the calling thread does not own the mutex.」 · 「Prior unlock() operations on the same object synchronize with (6.9.2) this operation.」 · 16.5.4.11 의 「Violation of any preconditions specified in a function’s Preconditions: element results in undefined behavior.」 · 32.5.3.2.1 의 「A program can deadlock if the thread that owns a mutex object calls lock() on that object.」 · 32.5.4.1 · 32.5.4.2(「Otherwise, lock(m...)」) · 32.5.5 의 「The sequence of calls does not result in deadlock, but is otherwise unspecified.」 · 32.4.2.6 · 6.9.3.1 의 「A return statement (8.7.3) in main has the effect of leaving the main function (…) and calling std::exit with the return value as the argument.」 · 14.6.1 의 `std::terminate` 가 불리는 경우의 목록.
[cppreference — `std::thread`](https://en.cppreference.com/w/cpp/thread/thread) · [생성자](https://en.cppreference.com/w/cpp/thread/thread/thread)(「If a reference argument needs to be passed to the thread function, it has to be wrapped (e.g., with std::ref or std::cref).」) · [`std::jthread`](https://en.cppreference.com/w/cpp/thread/jthread) · [`std::lock_guard`](https://en.cppreference.com/w/cpp/thread/lock_guard)(이름을 빠뜨리는 「common beginner error」 의 주석) · [`std::scoped_lock`](https://en.cppreference.com/w/cpp/thread/scoped_lock) · [`std::unique_lock`](https://en.cppreference.com/w/cpp/thread/unique_lock) · [`std::lock`](https://en.cppreference.com/w/cpp/thread/lock) · [`std::mutex::lock`](https://en.cppreference.com/w/cpp/thread/mutex/lock) — 도입된 버전 표기(C++11 · C++17 · C++20)는 이 쪽들에서 읽었다.
[libstdc++ 13.3 `bits/std_thread.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-13.3.0/libstdc%2B%2B-v3/include/bits/std_thread.h)(소멸자의 `if (joinable()) std::__terminate();` · `static_assert` 의 문구) · [`std/mutex`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-13.3.0/libstdc%2B%2B-v3/include/std/mutex)(`std::lock` 의 구현) · [Clang 18.1 — ThreadSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/ThreadSanitizer.html) · [GCC 13.3 — Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Instrumentation-Options.html)(`-fsanitize=thread` — 「a fast data race detector」 · `-fsanitize=address` 와 함께 쓸 수 없음).
**실행 검증** — 이 문서의 출력 · 종료 코드 · 경고의 수는 **g++ (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **Ubuntu clang version 18.1.3 (1ubuntu1)** · libstdc++ 13(clang++ 도 같은 라이브러리) · glibc 2.39 · x86-64 Linux 7.0 · 논리 CPU 24개에서 2026-12-31 에 실제로 돌려 받은 것이다. 셸은 `LC_ALL=C` 다. 기본 명령은 `-std=c++20 -Wall -Wextra -pedantic` 이고 TSan 빌드는 `-std=c++20 -O1 -g -fsanitize=thread` 다. 표는 스크립트가 칸마다 빌드하고 돌려 모은 요약이다(값은 그대로 옮겼다). (1)의 표는 경우마다 찍힌 줄을 ` · ` 로 이어 한 줄로 적었다.
**실행마다 달라지는 것 / 달라지지 않은 것** — 달라지는 것은 잠그지 않은 꼴의 `got` 값 전부, 교착이 난 횟수, TSan 경고의 건수(1건 또는 2건)와 주소 · 스레드 번호, g++ TSan 빌드가 시작하지 못한 횟수다. 달라지지 않은 것은 (1)의 종료 코드와 찍힌 줄, (2)의 출력, 잠근 꼴의 4000000 과 800000, 교착이 없는 꼴이 끝난다는 것, 「TSan 이 보고했나」의 여부다.
**버전** — 표준의 문장과 절 번호는 C++20 초안(N4849) 기준이다. cppreference 쪽들은 2026-12-31 에 받은 것이다.
**경계** — 개념은 [`cs/os/15`](../../../../cs/os/15-race-conditions/) · [`cs/os/19`](../../../../cs/os/19-deadlock/) · [`cs/language/13`](../../../../cs/language/13-language-memory-model/), `lock_guard` 의 예외 안전과 크기는 [15번](../15-raii-resources-as-types/), 캡처의 수명은 [39번](../39-lambdas-and-captures/), 도구 전반은 [C 갈래 58번](../../../c/syntax/58-ub-tools-warnings-and-sanitizers/), 락 없는 공유는 목록의 57번이 정본이다. 여기는 **`std::thread` 와 `std::mutex` 를 쓰는 코드의 꼴과 틀린 꼴이 내는 것**만 본다.
선행 — [15번](../15-raii-resources-as-types/) · [17번](../17-move-constructor-assignment-and-moved-from-state/).
