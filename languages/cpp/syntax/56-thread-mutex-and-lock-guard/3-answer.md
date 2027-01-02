# cpp/syntax/56 — 스레드 · 뮤텍스 · lock_guard — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `j` · `d` · `J` 는 0, `n` · `x` · `t` 는 134 — `x` 의 예외는 `catch` 에 닿지 못하고 `J` 의 예외는 닿는다

**출력**

```text
===== thr01.cpp — g++ (clang++ 도 같다) =====
===== ./x j =====
  joinable before = 1
  work done
  joinable after join = 0
  main returns
exit=0
===== ./x d =====
  joinable after detach = 0
  main returns
exit=0
===== ./x n =====
terminate called without an active exception
exit=134
===== ./x x =====
  joinable before = 1
terminate called without an active exception
exit=134
===== ./x J =====
  joinable before = 1
  work done
  caught in main: from main
  main returns
exit=0
===== ./x t =====
terminate called after throwing an instance of 'std::runtime_error'
  what():  from worker
exit=134
```

**왜 그런가**

- ★ **`n` — `joinable` 한 `std::thread` 의 소멸자는 `std::terminate` 를 부른다.** `join` 도 `detach` 도 하지 않은 `worker` 가 블록 끝에서 사라졌다. 134 는 `SIGABRT` 다.
- ★ **(가) `x` 는 받지 못한다.** `may_throw` 가 던진 예외가 `run` 을 빠져나가면서 되감기가 `worker` 의 소멸자를 불렀고, `worker.join()` 에 닿지 못했으므로 `worker` 는 아직 `joinable` 했다. `main` 의 `catch` 에 닿기 전에 프로세스가 끝났다 — 「caught in main」 이 없다.
- ★ **(가) `J` 는 받는다.** `std::jthread` 의 소멸자는 `joinable` 하면 `request_stop()` 을 부르고 `join()` 한다. 그래서 「work done」 이 먼저 찍히고(소멸자가 50ms 를 기다렸다) 그 뒤에 `main` 의 `catch` 가 예외를 받았다.
- **(나) `d` 에서 「work done」 은 찍히지 않았다.** `detach` 뒤 `joinable()` 은 0 이라 소멸자는 아무 일도 하지 않는다. `main` 이 돌아가면 프로세스가 끝나고, 자고 있던 스레드는 일을 마치지 못했다.
- **(다) `t` 의 `try` 는 받지 못한다.** 스레드의 함수를 빠져나온 예외는 부른 쪽 스레드로 건너가지 않는다. 표준은 그때 `std::terminate` 가 불린다고 정한다.
- **두 가지 「terminate called …」 문구는 libstdc++ 가 찍은 것이다.** 표준이 정한 것은 `std::terminate` 가 불린다는 데까지다.

### 2. 고른 것은 `std::terminate` 다 — 기다리면 성능 버그, 떼어 내면 정확성 버그가 예외 경로에서만 난다. `jthread` 는 기다리는 쪽을 골랐고 예외가 그만큼 늦게 나간다

**왜 그런가**

- **표준의 소멸자는 「`joinable()` 이면 `terminate()` 를 부르고 아니면 아무 일도 하지 않는다」다.**
- **기다려 준다면** — 소멸자가 `join` 하므로, 예외가 던져져 되감는 길에서 스레드가 끝날 때까지 멈춘다. 스레드가 오래 걸리거나 끝나지 않으면 예외가 나가지 못한다. 표준의 주석은 이것을 성능 버그라고 부른다.
- **떼어 낸다면** — 소멸자가 `detach` 하므로, 스레드는 부른 함수의 지역 변수가 사라진 뒤에도 돌 수 있다. 참조로 잡은 것이 있으면 댕글링이 된다. 표준의 주석은 이것을 정확성 버그라고 부른다.
- ★ **둘 다 「예외가 던져질 때만」 나타난다.** 평소의 길에서는 `join()` 줄에 닿으므로 보이지 않는다. 그래서 표준은 어느 쪽도 조용히 고르지 않고, 프로그래머가 고르지 않았으면 멈추게 했다.
- **`std::jthread` 는 기다리는 쪽이다.** 소멸자가 `request_stop()` 을 부른 뒤 `join()` 한다.
- **`serve()` 에서 치르는 값** — `prepare()` 가 던지면 되감기가 `worker` 의 소멸자에서 `long_running_work` 가 끝날 때까지(몇 초) 기다린다. 예외는 그 뒤에야 부른 쪽에 닿는다. 프로세스가 죽지 않는 대신 실패의 보고가 늦어진다 — 스레드의 함수가 멈춤 요청을 보고 일찍 끝나도록 짜야 그 시간이 줄어든다.

### 3. `FORM 1` 만 컴파일되지 않는다 — 인자는 만드는 쪽 스레드에서 복사되고, 원본은 `std::ref` · `std::cref` 로만 간다

**출력**

```text
===== arg01.cpp — g++ (clang++ 도 같다) =====
FORM 1 | build exit=1 · error: static assertion failed: std::thread arguments must be invocable after conversion to rvalues
FORM 2 | total = 15
FORM 3 |   copy  in main thread
       |   same object as the caller's = no
FORM 4 |   move  in main thread
       |   same object as the caller's = no
FORM 5 |   same object as the caller's = yes
```

**왜 그런가**

- ★ **스레드의 생성자는 함수와 인자를 복사(또는 이동)해 새 스레드의 것으로 만든다.** 새 스레드는 그 사본으로 함수를 부른다.
- ★ **`FORM 1`** — 사본은 rvalue 로 건네지는데 `add` 의 첫 매개변수 `int&` 는 rvalue 에 묶이지 않는다. 표준은 사본으로 부를 수 있어야 한다고 요구하고 libstdc++ 는 그것을 `static_assert` 로 알린다. 컴파일되지 않는 덕분에 「사본만 고치고 원본은 그대로」인 조용한 버그가 되지 않았다.
- **`FORM 3`** — `no` 다. 매개변수가 `const Tracker&` 여도 그것이 가리키는 것은 스레드가 가진 사본이다. 복사는 「main」 스레드에서 한 번 일어났다 — 생성자가 돌아오기 전에 만드는 쪽에서 복사한다.
- **`FORM 4`** — `std::move` 로 넘기면 복사 대신 이동이 한 번 일어난다. 역시 다른 객체다.
- **`FORM 2` · `FORM 5`** — `std::ref` · `std::cref` 로 감싸면 원본이 간다. `total` 이 15 가 됐고 `FORM 5` 는 복사도 이동도 없이 같은 객체였다.
- ★ **새로 지는 책임은 수명이다.** 원본은 스레드가 그것을 쓰는 동안 살아 있어야 한다. 이 파일은 같은 블록에서 `join` 하므로 지켜지지만, `detach` 하거나 스레드 객체를 밖으로 넘기면 깨진다. `FORM 2` 에서는 부른 쪽이 `join` 전에 `total` 을 건드리지 않아야 한다는 것도 함께 진다.

### 4. `FORM 2` 는 늘 4000000, `FORM 1` 의 `-O0` 은 백만 남짓 — `-O2` 는 다섯 번 모두 4000000 이지만 2000번에 약 60번은 백만 단위로 틀렸다

**출력**

```text
===== race01.cpp — 칸마다 다섯 번 돌린 got 의 범위 (경고는 모두 0건) =====
             | g++ -O0             | g++ -O2             | clang++ -O0         | clang++ -O2
FORM 1       | 1187211 ~ 1717732   | 4000000 ~ 4000000   | 1136825 ~ 1340456   | 4000000 ~ 4000000
FORM 2       | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000

===== FORM 1 · -O2 · 2000 runs =====
g++      :    1 2000000 ·   59 3000000 · 1940 4000000
clang++  :    1 2000000 ·   60 3000000 · 1939 4000000

===== FORM 1 · -O1 -g -fsanitize=thread =====
clang++          : warnings 1 · SUMMARY: ThreadSanitizer: data race · got 4000000 · exit=66
setarch -R (g++) : warnings 2 · SUMMARY: ThreadSanitizer: data race · got 3000000 · exit=66
```

**왜 그런가**

- ★ **`FORM 1` 은 데이터 레이스이고 C++ 에서 데이터 레이스는 UB 다.** 두 스레드가 같은 `counter` 를 동기화 없이 건드리고 쓴다. `-O0` 에서는 증가의 절반 넘게 사라졌다.
- **`FORM 2` 는 두 최적화 수준 모두 늘 4000000 이다.** `guard` 가 반복의 몸 끝까지 살아 있어 `++counter` 가 잠금 구간 안에 있다.
- ★ **다섯 번 모두 4000000 을 찍는 칸은 `FORM 1` 의 `-O2` 다 — 그리고 문제가 없다고 말할 수 없다.** 두 컴파일러는 반복문을 덧셈 하나(`addq $1000000, counter(%rip)`)로 바꿨다. 스레드마다 「읽고 · 더하고 · 쓰기」가 한 번뿐이라 겹칠 틈이 좁아졌을 뿐이다. 2000번 돌리자 약 3%가 틀렸다.
- **틀린 값은 1000000 의 배수다.** 한 스레드의 덧셈이 통째로 사라지기 때문이다(3000000 · 드물게 2000000).
- ★ **TSan 은 값이 맞은 실행에서도 보고한다.** 위의 clang++ 실행은 `got 4000000` 을 찍고도 데이터 레이스를 보고하고 66 으로 끝났다. TSan 이 보는 것은 값이 아니라 잠그지 않은 두 접근이다.
- **컴파일 경고는 0건이다.** 잠그지 않은 공유 변수는 문법으로는 평범한 전역 변수다.
- **g++ 의 TSan 빌드는 `setarch -R` 로 돌렸다.** 그냥 돌리면 스무 번 가운데 열다섯 번이 「FATAL: ThreadSanitizer: unexpected memory mapping」 으로 시작하지 못했다.

### 5. `FORM 3` 은 잠그자마자 풀고 경고도 없다 — `FORM 4` 는 새 변수의 선언이고, `FORM 5` 는 컴파일러마다 갈리고, `FORM 6` 은 에러다

**출력**

```text
===== race01.cpp — 다섯 번 돌린 got 의 범위 (expected 4000000) =====
compiler FORM  opt  warnings  got
g++      3     -O0  0         3873658 ~ 3898177
g++      3     -O2  0         3766842 ~ 3843399
g++      4     -O0  1         1040418 ~ 1468540
g++      4     -O2  1         4000000 ~ 4000000
g++      5     -O0  2         1172635 ~ 1636211
g++      5     -O2  2         4000000 ~ 4000000
g++      6     -O0  1         error: no matching function for call to 'std::lock_guard<std::mutex>::lock_guard()'
clang++  3     -O0  0         3880758 ~ 3903462
clang++  3     -O2  0         3770911 ~ 3848903
clang++  4     -O0  1         1130273 ~ 1676922
clang++  4     -O2  1         4000000 ~ 4000000
clang++  5     -O0  0         error: cannot use parentheses when declaring variable with deduced class template specialization type
clang++  6     -O0  1         error: no matching constructor for initialization of 'std::lock_guard<std::mutex>'
```

**왜 그런가**

- ★ **`FORM 3` — 컴파일되고, 잠겨 있지 않고, 경고가 없다.** `std::lock_guard<std::mutex>{counter_mutex};` 는 이름 없는 임시 객체를 만든다. 임시 객체는 그 문장이 끝날 때 사라지므로 잠그고 곧바로 푼다. `++counter` 는 잠금 밖이다.
- ★ **가장 찾기 어려운 것이 이것이다.** 값이 「거의 맞는」 까닭은 스레드마다 매 반복에서 잠그고 푸는 일을 하느라 `++counter` 가 겹치는 일이 줄었기 때문이다 — 지켜서가 아니다. 값의 2 \~ 6% 가 사라졌다. TSan 은 이 꼴을 데이터 레이스로 보고했다.
- ★ **`FORM 4` — 컴파일되고, 잠겨 있지 않고, 경고가 하나 난다.** `타입(이름);` 은 `타입 이름;` 과 같은 선언으로 읽힌다. `counter_mutex` 라는 이름의 `unique_lock` 지역 변수가 기본 생성될 뿐이고 전역 뮤텍스는 가려진다. 경고는 g++ 가 `-Wparentheses`, clang++ 가 `-Wvexing-parse` 다. 값은 `FORM 1` 과 같은 꼴이다(`-O2` 의 4000000 은 4번과 같은 착시다).
- **`FORM 5` — g++ 는 받아들이고 clang++ 는 에러를 냈다.** g++ 13 은 뮤텍스가 0개인 `scoped_lock<>` 변수의 선언으로 보고(경고 둘) 잠그지 않은 채 돌았다. 어느 쪽이 표준에 맞는지는 확인하지 않았다.
- **`FORM 6` — 컴파일되지 않는다.** `FORM 4` 와 같은 꼴의 선언인데 `lock_guard` 에는 기본 생성자가 없다.
- **고치는 법은 넷 모두 같다 — 이름을 붙인다.**

### 6. `FORM 1` 은 열 번 모두 끝나지 않는다 — 두 호출의 잠그는 차례가 반대다. 한 번씩만 옮겨도 200번에 8번 멈췄고, TSan 은 멈출 수 없는 실행에서도 차례의 뒤집힘을 보고했다

**출력**

```text
===== dead01.cpp — -O2 · timeout 5 ./x 100000 · 열 번 =====
compiler FORM  finished  timed out  output of a finished run
g++      1     0         10         -
g++      2     10        0          a = 1000  b = 1000  sum = 2000
g++      3     10        0          a = 1000  b = 1000  sum = 2000
clang++  1     0         10         -
clang++  2     10        0          a = 1000  b = 1000  sum = 2000
clang++  3     10        0          a = 1000  b = 1000  sum = 2000

===== FORM 1 (g++ -O2) · timeout 2 =====
ROUNDS=1 : 200 runs -> finished 192 · timed out 8
ROUNDS=10 : 200 runs -> finished 186 · timed out 14
ROUNDS=100 : 200 runs -> finished 153 · timed out 47
ROUNDS=1000 : 200 runs -> finished 57 · timed out 143

===== clang++ -fsanitize=thread -DFORM=1 · ./x 1 s =====
WARNING: ThreadSanitizer: lock-order-inversion (potential deadlock)
  Cycle in lock order graph: M0 => M1 => M0
a = 1000  b = 1000  sum = 2000
exit=66
===== -DFORM=2 · -DFORM=3 · ./x 1 s =====
a = 1000  b = 1000  sum = 2000
exit=0
```

TSan 의 두 줄에서 프로세스 번호와 뮤텍스의 주소는 뺐다.

**왜 그런가**

- ★ **`FORM 1` 에서 틀린 것은 함수 하나가 아니라 두 호출의 짝이다.** `transfer(a, b)` 는 `a` · `b` 차례로, `transfer(b, a)` 는 `b` · `a` 차례로 잠근다. 한 스레드가 `a` 를 잡고 `b` 를 기다리는 동안 다른 스레드가 `b` 를 잡고 `a` 를 기다리면 둘 다 나아가지 못한다. `lock_guard` 는 푸는 것을 보장할 뿐 차례를 정해 주지 않는다.
- ★ **`./x 1` 도 모두 끝나지는 않는다.** 200번 가운데 8번 멈췄다. 횟수가 적으면 드물어질 뿐이고, 한 번 통과한 테스트는 이 버그가 없다는 근거가 못 된다.
- **`FORM 2` 는 끝나고 합은 2000 이다.** `std::scoped_lock` 은 뮤텍스가 둘 이상이면 `std::lock` 으로 잡고, `std::lock` 은 교착하지 않는다고 표준이 정한다.
- **`FORM 3` 도 끝난다.** 주소가 작은 쪽부터 잠그므로 두 호출의 차례가 같다.
- ★ **TSan 은 `lock-order-inversion (potential deadlock)` 을 보고한다.** 두 스레드가 겹쳐 돌지 않아 멈출 수 없는 실행인데도, 「M0 를 가진 채 M1 을 잠근 적이 있고 M1 을 가진 채 M0 를 잠근 적이 있다」는 기록만으로 알렸다. 결과(`sum = 2000`)는 맞게 찍고 66 으로 끝났다.

### 7. `FORM 1` 은 첫 줄만 찍고 끝나지 않는다(124) — 가진 `std::mutex` 를 다시 잠그는 것은 UB 다. `FORM 2` · `FORM 3` 은 `value = 10` · 0 이고 `FORM 3` 을 고른다

**출력**

```text
===== self01.cpp — timeout 3 ./x (g++ · clang++ 같다 · 경고 0건) =====
FORM 1 |   add_twice holds the lock
       | exit=124
FORM 2 |   add_twice holds the lock
       |   value = 10
       | exit=0
FORM 3 |   add_twice holds the lock
       |   value = 10
       | exit=0
```

**왜 그런가**

- ★ **`FORM 1`** — `add_twice` 가 `mutex_` 를 잠근 채 `add` 를 부르고, `add` 가 같은 `mutex_` 를 다시 잠그려 한다. 스레드는 자기 자신이 풀어 주기를 기다린다. 스레드가 하나뿐이어도 멈춘다.
- ★ **`std::mutex` 의 `lock()` 은 「부르는 스레드가 그 뮤텍스를 갖고 있지 않다」가 사전 조건이다.** 어겼으므로 UB 다. 「멈춘다」는 이 환경의 관찰이고, 표준의 주석은 교착할 수 있다고만 적는다.
- **`FORM 2`** — `std::recursive_mutex` 는 가진 스레드가 다시 잠글 수 있다. 그래서 돈다.
- ★ **`FORM 3` 을 고른다.** 공개 함수가 한 번 잠그고 잠그지 않는 안쪽 함수를 부른다. 잠금이 시작하고 끝나는 자리가 공개 함수의 몸 하나에 보인다.
- **`FORM 2` 를 고르지 않는 까닭** — 다시 잠글 수 있다는 것은 「안쪽 함수가 이미 잠긴 상태에서 불릴 수도, 아닐 수도 있다」는 것을 가린다. `add_twice` 의 중간(한 번만 더한 상태)에서 불리는 함수가 그 중간 상태를 온전한 상태로 믿게 된다.

### 8. `FORM 1` 은 절반쯤만 남고 TSan 의 경고는 0건이다 — 데이터 레이스는 없다. 읽기와 쓰기가 서로 다른 잠금 구간이라 그 사이에 끼어든다

**출력**

```text
===== step01.cpp =====
g++ -O2 FORM=1 : expected 800000 · got 365886 ~ 399721
g++ -O2 FORM=2 : expected 800000 · got 800000 ~ 800000
clang++ -O2 FORM=1 : expected 800000 · got 360857 ~ 415243
clang++ -O2 FORM=2 : expected 800000 · got 800000 ~ 800000
clang++ -fsanitize=thread FORM=1 : ThreadSanitizer warnings 0 · expected 800000  got 318644 · exit=0
clang++ -fsanitize=thread FORM=2 : ThreadSanitizer warnings 0 · expected 800000  got 800000 · exit=0
```

**왜 그런가**

- ★ **`FORM 1` 에는 데이터 레이스가 없다.** `balance_` 를 읽는 곳도 쓰는 곳도 전부 `mutex_` 를 잠근 안이다. 그래서 TSan 의 경고가 0건이다.
- ★ **값이 틀리는 까닭은 「읽고 나서 쓰기」가 두 잠금 구간이기 때문이다.** `account.balance()` 가 값을 읽고 락을 푼다. `set_balance` 가 다시 잠그기 전에 다른 스레드가 같은 값을 읽는다. 둘 다 같은 값에 1 을 더해 쓰므로 증가 하나가 사라진다.
- **`FORM 2` 는 늘 800000 이다.** `deposit` 이 읽고 쓰는 동안 잠금 구간이 하나다.
- ★ **건수 0 과 틀린 값이 함께 말해 주는 것** — TSan 의 「보고 없음」 은 돌린 실행에서 데이터 레이스를 찾지 못했다는 뜻이지 결과가 맞다는 뜻이 아니다. 「멤버 함수가 전부 잠근다」도 같은 만큼만 말해 준다.
- ★ **한 문장** — 락은 변수가 아니라 **한 덩어리여야 하는 연산 전체**를 감싸야 한다.
- **그래서 인터페이스가 그 덩어리를 함수 하나로 내놓아야 한다.** `balance()` 와 `set_balance()` 를 따로 내놓으면 부르는 쪽이 `FORM 1` 을 쓰게 된다.

### 9. 이동되는 것은 `unique_lock` 뿐이다 — `lock_guard` · `scoped_lock<mutex>` 는 8, 둘짜리 `scoped_lock` 과 `unique_lock` 은 16. ① `lock_guard` ② `scoped_lock` ③ `unique_lock`

**출력**

```text
===== guard01.cpp — g++ (clang++ 도 같다) =====
std::mutex                         copy 0  move 0  sizeof 40
lock_guard<mutex>                  copy 0  move 0  sizeof 8
scoped_lock<mutex>                 copy 0  move 0  sizeof 8
scoped_lock<mutex, mutex>          copy 0  move 0  sizeof 16
unique_lock<mutex>                 copy 0  move 1  sizeof 16
lock_guard alive          : first free = 0
lock_guard gone           : first free = 1
scoped_lock alive         : first free = 0  second free = 0
unique_lock defer_lock    : owns = 0  first free = 1
after lock()              : owns = 1  first free = 0
after unlock()            : owns = 0  first free = 1
returned from a function  : owns = 1  first free = 0
hardware_concurrency      : 24
exit=0
===== g++ -DCOPY =====
guard01.cpp:54:40: error: use of deleted function 'std::lock_guard<_Mutex>::lock_guard(const std::lock_guard<_Mutex>&) [with _Mutex = std::mutex]'
```

**왜 그런가**

- **(가)** 다섯 모두 복사는 안 된다. 이동이 되는 것은 `unique_lock` 하나다. `std::mutex` 자신도 복사 · 이동이 안 된다.
- **(나)** `scoped_lock<mutex>` 는 `lock_guard<mutex>` 와 같은 8(참조 하나)이고, 둘짜리는 2배인 16(참조 둘)이다.
- **(다)** `defer_lock` 으로 만들면 `owns = 0` 이고 뮤텍스는 비어 있다. `lock()` 뒤에는 `owns = 1` · 잠김, `unlock()` 뒤에는 `owns = 0` · 비어 있음이다. 함수가 돌려준 `unique_lock` 은 잠근 채로 넘어왔다(`owns = 1`).
- ★ **① `lock_guard`** — 하나를 블록 끝까지 잡는다. 할 수 있는 일이 가장 적어 읽는 사람이 「끝까지 잠겨 있다」를 바로 안다(`scoped_lock` 에 하나를 넘겨도 같은 일을 한다).
- ★ **② `scoped_lock`** — 둘 이상을 교착 없이 한꺼번에 잡는다.
- ★ **③ `unique_lock`** — 셋 가운데 중간에 `unlock()` 할 수 있는 것은 이것뿐이다. 그 값으로 잠긴 상태를 기억하는 16바이트를 쓴다.
- **`-DCOPY`** — 컴파일되지 않는다. `lock_guard` 의 복사 생성자는 지워져 있다. 락을 가진 객체가 둘이 되면 두 번 풀게 되므로 막은 것이다.

### 10. 네 곳이다 — 이름 없는 잠금(`set_stock`) · 두 잠금 구간(`reserve`) · 반대 차례의 두 락(`move_to`) · `join` 앞의 예외와 잠그지 않은 `total`(`start_report`). 팀이 본 `reserved 1000  left 0` 은 200번 가운데 4번 나온 값이다

**출력**

```text
===== rev01.cpp — g++ -O2 (경고 0건) =====
== r · 200 runs
exactly "reserved 1000  left 0" : 4 · reserved min 1000 max 2000 · runs with left < 0 : 80
== m · 10 runs : timed out 10
== p
terminate called without an active exception
exit=134
== clang++ -fsanitize=thread · r
SUMMARY: ThreadSanitizer: data race rev01.cpp:21:22 in Inventory::set_stock(…)
reserved 1210  left 0  reserved + left = 1210

===== set_stock 의 한 줄만 이름을 붙여 고친 사본 =====
== r · 200 runs
exactly "reserved 1000  left 0" : 9 · reserved min 1000 max 2000
== clang++ -fsanitize=thread · r
ThreadSanitizer warnings 0 · reserved 1666  left -1  reserved + left = 1665 · exit=0
```

**왜 그런가**

- ★ **`set_stock` — `std::lock_guard<std::mutex>{mutex_};` 는 잠그자마자 푼다.** `stock_[item] = count` 가 잠금 밖에서 돈다. 다른 스레드의 `stock()` 과 겹치면 데이터 레이스(UB)다. 경고는 없다. TSan 빌드의 `./x r` 이 `set_stock` 의 대입 줄(21행)을 데이터 레이스로 보고했다.
- ★ **`reserve` — 확인과 갱신이 서로 다른 잠금 구간이다.** `stock(item) <= 0` 을 본 뒤 락이 풀리고, 그 사이에 다른 스레드가 같은 재고를 본다. 재고 1000개에서 예약이 많게는 2000번 성공했고(`./x r` 의 `reserved`) 200번 가운데 80번은 남은 재고가 음수였다. 확인하고 줄이는 것이 한 덩어리여야 한다.
- ★ **`set_stock` 만 고치면 TSan 은 0건인데 `reserved` 는 여전히 1000 을 넘는다(200번 가운데 191번).** 데이터 레이스가 사라졌을 뿐 `reserve` 의 두 잠금 구간은 그대로다. 「TSan 이 조용하다」는 이 버그에 대해서는 아무것도 말해 주지 않는다.
- ★ **`move_to` — `north.move_to(south)` 와 `south.move_to(north)` 는 두 락을 반대 차례로 잡는다.** `./x m` 은 열 번 모두 끝나지 않았다. 같은 창고를 넘기면(`north.move_to(north, …)`) 가진 뮤텍스를 다시 잠그게 된다.
- ★ **`start_report` — `log` 가 던지면 `reporter` 가 `joinable` 한 채 사라져 134 로 끝난다.** `main` 의 `catch` 는 닿지 못했다. 그리고 `log(total)` 은 스레드가 `total` 에 쓰는 것과 동기화 없이 읽는다 — 데이터 레이스다. 이 실행에서는 스레드가 쓰기 전의 0 을 읽어 `log` 가 던졌다.
- **「`reserve` 안에서 먼저 잠그고 `stock()` 과 `set_stock()` 을 부른다」가 안 되는 까닭** — 두 함수가 같은 `mutex_` 를 다시 잠근다. 가진 `std::mutex` 를 다시 잠그는 것은 UB 이고 멈춘다.
- **팀의 세 근거가 각각 놓친 것** — 「전부 `lock_guard`」는 이름 없는 잠금과 잠금 구간의 범위를, 「경고 0건」은 넷 전부를, 「`reserved 1000  left 0`」은 200번 가운데 196번을 놓쳤다.

**고친 뼈대**

```cpp
bool reserve(const std::string& item) {
    std::lock_guard<std::mutex> guard(mutex_);      // 확인과 갱신이 한 잠금 구간
    int& count = stock_[item];                      // 잠그는 공개 함수를 부르지 않고 멤버를 직접 쓴다
    if (count <= 0) return false;
    --count;
    return true;
}
void set_stock(const std::string& item, int count) {
    std::lock_guard<std::mutex> guard(mutex_);      // 이름을 붙인다
    stock_[item] = count;
}
void move_to(Inventory& other, const std::string& item) {
    if (this == &other) return;                     // 같은 뮤텍스를 두 번 잠그지 않는다
    std::scoped_lock both(mutex_, other.mutex_);    // 둘을 교착 없이
    if (stock_[item] > 0) { --stock_[item]; ++other.stock_[item]; }
}

static void start_report(Inventory& inventory) {
    int total = 0;
    {
        std::jthread reporter([&] { total = inventory.stock("apple"); });
    }                                               // 여기서 join — 그 뒤에 total 을 읽는다
    log(total);
}
```

이 뼈대로 바꾼 파일은 `./x r` 이 열 번 모두 `reserved 1000  left 0` 을, `./x m` 이 열 번 모두 `north + south = 2000` 을, `./x p` 가 `total = 1000` 을 찍었고 TSan 의 경고는 세 경우 모두 0건이었다.

## 실행 검증

**재대조** — 블록은 전부 받은 출력에서 조립했다. 1 · 3 · 7번의 블록은 경우마다의 출력을 옮기면서 머리줄을 줄였고, 3번은 빌드 로그의 첫 `error` 한 줄만 실었다. 6번의 TSan 두 줄은 프로세스 번호와 주소를 뺐다. 10번의 TSan 줄은 함수의 매개변수 목록을 `…` 로 줄였다. 질문 글의 소스는 돌린 파일 그대로다(2번의 조각은 설명용이라 돌리지 않았다).

**구현 의존 항목** — 다음은 이 환경에서만 그렇다.

- **「terminate called …」 두 문구 · `static assertion failed` 의 문구 · `sizeof` 의 값** — libstdc++ 13.
- **`-O2` 에서 반복문이 덧셈 하나가 된 것 · 경고의 이름과 수 · 5번의 `FORM 5` 에서 갈린 두 컴파일러** — g++ 13.3 과 clang++ 18.1.
- **TSan 의 보고 문구 · 경고의 건수 · 종료 코드 66 · g++ 빌드가 `setarch -R` 없이 시작하지 못한 것** — 이 버전의 새니타이저와 이 커널.
- **틀린 `got` 의 값과 교착이 난 횟수 전부** — 실행마다 다르다. 논리 CPU 24개인 PC 의 수다.
- **7번의 「멈춘다」** — UB 의 한 결과다.

**구현 의존이 아닌 것** — `joinable` 한 `std::thread` 의 소멸과 스레드의 함수를 빠져나온 예외가 `std::terminate` 라는 것 · 인자가 복사된다는 것 · 데이터 레이스가 UB 라는 것 · `std::scoped_lock` 이 둘 이상을 교착 없이 잡는다는 것 · 가진 `std::mutex` 를 다시 잠그는 것이 UB 라는 것 · 이름 없는 임시 객체가 그 문장 끝에서 사라진다는 것.

**안 돌려 본 것** — 2번의 `serve()` · 조건 변수 · `stop_token` 을 받는 쪽 · `std::async` · libc++ · Clang 의 `-Wthread-safety` · 다른 버전의 컴파일러.

## 실행 환경

이 파일의 출력 · 종료 코드 · 경고의 수는 **g++ (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **Ubuntu clang version 18.1.3 (1ubuntu1)** · libstdc++ 13 · glibc 2.39 · x86-64 Linux 에서 2026-12-31 에 실제로 돌려 얻은 것이다. 기본은 `-std=c++20 -Wall -Wextra -pedantic`, 셸은 `LC_ALL=C`.\
소스는 `thr01.cpp` · `arg01.cpp` · `race01.cpp` · `dead01.cpp` · `self01.cpp` · `step01.cpp` · `guard01.cpp` · `rev01.cpp` 다. 질문 글에는 질문마다 그 질문이 쓰는 소스를 실었다.\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(N4849 · cppreference · libstdc++ 13.3 의 소스 · Clang 18.1 과 GCC 13.3 의 문서)다.
