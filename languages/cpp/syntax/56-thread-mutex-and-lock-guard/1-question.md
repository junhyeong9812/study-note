# cpp/syntax/56 — 스레드 · 뮤텍스 · lock_guard — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 줄에서 어느 객체가 살아 있고, 어느 락이 잠겨 있나」** 를 먼저 적는다.
- 스레드가 낀 프로그램은 실행마다 값이 다를 수 있다. 예측은 **「늘 같은 값인가 · 범위인가 · 끝나지 않는가」** 로 적는다.
- **「표준이 정한 것」 · 「라이브러리와 컴파일러가 한 것」 · 「돌려 본 관찰」을 갈라** 적어라.
- 종료 코드 134 는 `SIGABRT`(128 + 6)로 끝난 것이고, 124 는 `timeout` 이 정한 시간 안에 끝나지 않아 죽인 것이다. ThreadSanitizer(TSan)는 `-fsanitize=thread` 로 켜는 도구로, 데이터 레이스를 보고하면 프로그램이 66 으로 끝난다.
- 컴파일은 따로 적지 않으면 `-std=c++20 -Wall -Wextra -pedantic` 이고 g++ 13.3 과 clang++ 18.1(둘 다 libstdc++ 13)이다.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 `thr01.cpp` 를 빌드해 인자 `j` · `d` · `n` · `x` · `J` · `t` 로 한 번씩 돌린다. 경우마다 표준 오류에 찍히는 줄과 종료 코드를 적어라. 특히 (가) `x` 와 `J` 는 같은 자리에서 같은 예외가 나는데 `main` 의 `catch` 가 그 예외를 받는가 (나) `d` 에서 「work done」 은 찍히는가 (다) `t` 에서 `worker.join()` 을 감싼 `try` 는 스레드의 함수가 던진 예외를 받는가.

```cpp
/* thr01.cpp */
// 스레드 객체가 사라지는 순간 — ./a.out <경우>. 마커는 표준 오류로 찍는다
//   j : join 한 뒤 끝난다            d : detach 한 뒤 끝난다        n : 둘 다 하지 않고 끝난다
//   x : join 앞에서 예외가 난다(std::thread)   J : 같은 자리에서 예외가 난다(std::jthread)
//   t : 스레드의 함수가 예외를 던진다
#include <chrono>
#include <cstdio>
#include <stdexcept>
#include <thread>

static void work() {
    std::this_thread::sleep_for(std::chrono::milliseconds(50));
    std::fprintf(stderr, "  work done\n");
}
static void work_throws() { throw std::runtime_error("from worker"); }
static void may_throw(bool fail) { if (fail) throw std::runtime_error("from main"); }

template <class Thread> static void run(bool fail) {
    Thread worker(work);
    std::fprintf(stderr, "  joinable before = %d\n", worker.joinable());
    may_throw(fail);
    worker.join();
    std::fprintf(stderr, "  joinable after join = %d\n", worker.joinable());
}

int main(int argc, char** argv) {
    char which = argc > 1 ? argv[1][0] : 'j';
    try {
        switch (which) {
        case 'j': run<std::thread>(false); break;
        case 'd': { std::thread worker(work); worker.detach();
                    std::fprintf(stderr, "  joinable after detach = %d\n", worker.joinable()); } break;
        case 'n': { std::thread worker(work); } break;
        case 'x': run<std::thread>(true); break;
        case 'J': run<std::jthread>(true); break;
        case 't': { std::thread worker(work_throws); worker.join(); } break;
        }
    } catch (const std::exception& error) {
        std::fprintf(stderr, "  caught in main: %s\n", error.what());
    }
    std::fprintf(stderr, "  main returns\n");
}
```

2. (왜) `std::thread` 의 소멸자는 스레드가 아직 이어져 있을 때 알아서 기다려 주지도(`join`) 알아서 떼어 내지도(`detach`) 않는다. 표준이 그 둘 대신 고른 동작은 무엇이고, 둘을 고르지 않은 까닭을 「기다려 준다면」과 「떼어 낸다면」으로 나눠 설명하라. C++20 의 `std::jthread` 는 그 둘 가운데 어느 쪽을 골랐고, 그 선택은 아래 함수에서 `prepare()` 가 예외를 던질 때 어떤 값을 치르는가?

```cpp
void serve() {
    std::jthread worker(long_running_work);   // 몇 초가 걸리는 일
    prepare();                                // 예외를 던질 수 있다
    publish();
}
```

3. (예측) 아래 `arg01.cpp` 를 `-DFORM=1` 부터 `-DFORM=5` 까지 다섯 번 컴파일한다. 컴파일되지 않는 것은 어느 것이고 까닭은 무엇인가? 컴파일되는 것마다 무엇이 찍히는가 — `FORM 3` 에서 `look` 의 매개변수는 `const Tracker&` 인데 「same object」 는 `yes` 인가 `no` 인가, 복사나 이동은 어느 스레드에서 일어나는가? `FORM 2` 와 `FORM 5` 처럼 넘겼을 때 부른 쪽이 새로 지게 되는 책임은 무엇인가?

```cpp
/* arg01.cpp */
// 스레드에 인자를 넘기면 무엇이 넘어가나 — -DFORM 으로 넘기는 꼴을 고른다
//   FORM 1 : std::thread worker(add, total, 5);             FORM 2 : std::thread worker(add, std::ref(total), 5);
//   FORM 3 : Tracker 를 그대로 넘긴다      FORM 4 : std::move 로 넘긴다      FORM 5 : std::cref 로 넘긴다
#include <cstdio>
#include <functional>
#include <thread>
#include <utility>

struct Tracker {
    Tracker() = default;
    Tracker(const Tracker&) { std::printf("  copy  in %s thread\n", where()); }
    Tracker(Tracker&&) noexcept { std::printf("  move  in %s thread\n", where()); }
    static const char* where() { return std::this_thread::get_id() == main_id ? "main" : "new "; }
    static inline std::thread::id main_id = std::this_thread::get_id();
};

static void add(int& total, int amount) { total += amount; }
static void look(const Tracker& seen, const Tracker* original) {
    std::printf("  same object as the caller's = %s\n", &seen == original ? "yes" : "no");
}

int main() {
#if FORM == 1
    int total = 10;
    std::thread worker(add, total, 5);
    worker.join();
    std::printf("total = %d\n", total);
#elif FORM == 2
    int total = 10;
    std::thread worker(add, std::ref(total), 5);
    worker.join();
    std::printf("total = %d\n", total);
#elif FORM == 3
    Tracker tracker;
    std::thread worker(look, tracker, &tracker);
    worker.join();
#elif FORM == 4
    Tracker tracker;
    std::thread worker(look, std::move(tracker), &tracker);
    worker.join();
#elif FORM == 5
    Tracker tracker;
    std::thread worker(look, std::cref(tracker), &tracker);
    worker.join();
#endif
}
```

4. (예측) ★ 아래 `race01.cpp` 를 `-DFORM=1` 과 `-DFORM=2` 로, 각각 `-O0` 과 `-O2` 로 빌드해 다섯 번씩 돌린다(g++ · clang++ 둘 다). `FORM 2` 의 두 칸과 `FORM 1` 의 `-O0` 칸에서 `got` 은 「늘 4000000」 인가 「4000000 보다 작은 범위」 인가? `FORM 1` 의 어느 칸이 다섯 번 모두 4000000 을 찍었다고 하자. 그 빌드에는 문제가 없다고 말할 수 있는가 — 그런 칸이 있다면 어느 최적화 수준이겠고, 같은 실행 파일을 2000번 돌리면 무엇이 보이겠으며, 틀린 값은 어떤 수의 배수겠는가? `FORM 1` 을 `-fsanitize=thread` 로 빌드해 돌린 실행이 우연히 `got 4000000` 을 찍었다면 TSan 은 보고하는가? 컴파일 경고는 몇 건인가?

```cpp
/* race01.cpp */
// 스레드 THREADS 개가 같은 카운터를 ROUNDS 번씩 올린다. -DFORM 으로 올리는 꼴을 고른다
//   FORM 1 : 잠그지 않는다                                     FORM 2 : std::lock_guard<std::mutex> guard(counter_mutex);
//   FORM 3 : std::lock_guard<std::mutex>{counter_mutex};      FORM 4 : std::unique_lock<std::mutex>(counter_mutex);
//   FORM 5 : std::scoped_lock(counter_mutex);                 FORM 6 : std::lock_guard<std::mutex>(counter_mutex);
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>

constexpr int THREADS = 4;
constexpr int ROUNDS = 1'000'000;

long counter = 0;
std::mutex counter_mutex;

static void work() {
    for (int i = 0; i < ROUNDS; ++i) {
#if FORM == 2
        std::lock_guard<std::mutex> guard(counter_mutex);
#elif FORM == 3
        std::lock_guard<std::mutex>{counter_mutex};
#elif FORM == 4
        std::unique_lock<std::mutex>(counter_mutex);
#elif FORM == 5
        std::scoped_lock(counter_mutex);
#elif FORM == 6
        std::lock_guard<std::mutex>(counter_mutex);
#endif
        ++counter;
    }
}

int main() {
    std::vector<std::thread> workers;
    for (int i = 0; i < THREADS; ++i) workers.emplace_back(work);
    for (auto& worker : workers) worker.join();
    std::printf("expected %d  got %ld\n", THREADS * ROUNDS, counter);
}
```

5. (경계) ★ 아래 `race01.cpp` 에서 잠그는 줄을 `FORM 3` · `FORM 4` · `FORM 5` · `FORM 6` 으로 바꾼다. 네 줄은 모두 「뮤텍스를 잠그려고 쓴 줄」처럼 보인다. 줄마다 (가) 컴파일되는가 (나) 컴파일된다면 `++counter` 가 실행되는 동안 `counter_mutex` 는 잠겨 있는가 (다) `-Wall -Wextra` 는 그 줄을 알리는가를 적어라. 넷 가운데 **경고 없이 컴파일되고 값도 「거의 맞게」 나와 가장 찾기 어려운 것**은 어느 것이고, 값이 거의 맞는 까닭은 무엇인가?

```cpp
/* race01.cpp */
// 스레드 THREADS 개가 같은 카운터를 ROUNDS 번씩 올린다. -DFORM 으로 올리는 꼴을 고른다
//   FORM 1 : 잠그지 않는다                                     FORM 2 : std::lock_guard<std::mutex> guard(counter_mutex);
//   FORM 3 : std::lock_guard<std::mutex>{counter_mutex};      FORM 4 : std::unique_lock<std::mutex>(counter_mutex);
//   FORM 5 : std::scoped_lock(counter_mutex);                 FORM 6 : std::lock_guard<std::mutex>(counter_mutex);
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>

constexpr int THREADS = 4;
constexpr int ROUNDS = 1'000'000;

long counter = 0;
std::mutex counter_mutex;

static void work() {
    for (int i = 0; i < ROUNDS; ++i) {
#if FORM == 2
        std::lock_guard<std::mutex> guard(counter_mutex);
#elif FORM == 3
        std::lock_guard<std::mutex>{counter_mutex};
#elif FORM == 4
        std::unique_lock<std::mutex>(counter_mutex);
#elif FORM == 5
        std::scoped_lock(counter_mutex);
#elif FORM == 6
        std::lock_guard<std::mutex>(counter_mutex);
#endif
        ++counter;
    }
}

int main() {
    std::vector<std::thread> workers;
    for (int i = 0; i < THREADS; ++i) workers.emplace_back(work);
    for (auto& worker : workers) worker.join();
    std::printf("expected %d  got %ld\n", THREADS * ROUNDS, counter);
}
```

6. (예측) ★ 아래 `dead01.cpp` 를 `-DFORM=1` · `2` · `3` 으로 빌드해 `timeout 5 ./x 100000` 으로 열 번씩 돌린다. 꼴마다 끝나는가, 끝난다면 `sum` 은 얼마인가? `FORM 1` 의 `transfer` 는 락 둘을 모두 `lock_guard` 로 잡는데 무엇이 틀렸는가? `FORM 1` 을 `./x 1`(한 번씩만 옮긴다)로 200번 돌리면 모두 끝나겠는가? `FORM 1` 을 `-fsanitize=thread` 로 빌드해 `./x 1 s`(두 스레드를 하나가 끝난 뒤에 다음을 돌린다 — 이 실행은 멈출 수 없다)로 돌리면 TSan 은 무엇을 말하겠는가?

```cpp
/* dead01.cpp */
// 계좌 둘 사이의 이체 — 한 스레드는 a -> b, 다른 스레드는 b -> a 로 ROUNDS 번씩 옮긴다. ./a.out <ROUNDS> [s]
// 둘째 인자 s 를 주면 두 스레드를 동시에 돌리지 않고 하나가 끝난 뒤 다음을 돌린다
//   FORM 1 : from 을 잠그고 to 를 잠근다(lock_guard 둘)     FORM 2 : std::scoped_lock 하나로 둘을 잠근다
//   FORM 3 : 주소가 작은 쪽부터 잠근다(lock_guard 둘)
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <mutex>
#include <thread>

struct Account {
    std::mutex mutex;
    long balance = 1000;
};

static void transfer(Account& from, Account& to, long amount) {
#if FORM == 1
    std::lock_guard<std::mutex> first(from.mutex);
    std::lock_guard<std::mutex> second(to.mutex);
#elif FORM == 2
    std::scoped_lock both(from.mutex, to.mutex);
#elif FORM == 3
    bool from_first = std::less<Account*>{}(&from, &to);
    std::lock_guard<std::mutex> first(from_first ? from.mutex : to.mutex);
    std::lock_guard<std::mutex> second(from_first ? to.mutex : from.mutex);
#endif
    from.balance -= amount;
    to.balance += amount;
}

int main(int argc, char** argv) {
    int rounds = argc > 1 ? std::atoi(argv[1]) : 100000;
    bool one_after_another = argc > 2;
    Account a, b;
    auto forward = [&] { for (int i = 0; i < rounds; ++i) transfer(a, b, 1); };
    auto backward = [&] { for (int i = 0; i < rounds; ++i) transfer(b, a, 1); };
    if (one_after_another) {
        std::thread(forward).join();
        std::thread(backward).join();
    } else {
        std::thread first(forward), second(backward);
        first.join();
        second.join();
    }
    std::printf("a = %ld  b = %ld  sum = %ld\n", a.balance, b.balance, a.balance + b.balance);
}
```

7. (예측) 아래 `self01.cpp` 는 스레드를 하나도 만들지 않는다. `-DFORM=1` · `2` · `3` 으로 빌드해 `timeout 3 ./x` 로 돌리면 각각 무엇을 찍고 몇으로 끝나겠는가? `FORM 1` 이 그렇게 되는 까닭을 `std::mutex::lock()` 의 사전 조건으로 설명하고, 그 동작이 표준에서 어느 층(정의된 동작 · UB)인지 적어라. `FORM 2` 와 `FORM 3` 은 둘 다 돌아간다 — 둘 가운데 어느 쪽을 고르겠고 까닭은 무엇인가?

```cpp
/* self01.cpp */
// 공개 함수가 같은 객체의 다른 공개 함수를 부르는 클래스. 마커는 표준 오류로 찍는다
//   FORM 1 : std::mutex               FORM 2 : std::recursive_mutex
//   FORM 3 : std::mutex + 잠그지 않는 안쪽 함수로 나눈다
#include <cstdio>
#include <mutex>

#if FORM == 2
using Mutex = std::recursive_mutex;
#else
using Mutex = std::mutex;
#endif

class Counter {
public:
    void add(int amount) {
        std::lock_guard<Mutex> guard(mutex_);
        value_ += amount;
    }
    void add_twice(int amount) {
        std::lock_guard<Mutex> guard(mutex_);
        std::fprintf(stderr, "  add_twice holds the lock\n");
#if FORM == 3
        add_unlocked(amount);
        add_unlocked(amount);
#else
        add(amount);
        add(amount);
#endif
    }
    int value() {
        std::lock_guard<Mutex> guard(mutex_);
        return value_;
    }
private:
    void add_unlocked(int amount) { value_ += amount; }
    Mutex mutex_;
    int value_ = 0;
};

int main() {
    Counter counter;
    counter.add_twice(5);
    std::fprintf(stderr, "  value = %d\n", counter.value());
}
```

8. (왜) ★ 아래 `step01.cpp` 의 `Account` 는 멤버 함수 셋이 모두 `lock_guard` 로 시작한다. `-DFORM=1` 과 `-DFORM=2` 를 `-O2` 로 빌드해 돌리면 `got` 은 각각 800000 인가? `FORM 1` 을 `-fsanitize=thread` 로 돌리면 TSan 의 경고는 몇 건이겠는가? 그 건수와 `got` 의 값이 함께 말해 주는 것은 무엇인가 — 이 프로그램에 데이터 레이스가 있는가, 있다면 어디이고 없다면 값은 왜 틀리는가? 「락은 무엇을 감싸야 하는가」를 한 문장으로 적어라.

```cpp
/* step01.cpp */
// 함수마다 잠그는 클래스 — 스레드 넷이 잔액을 ROUNDS 번씩 1 올린다
//   FORM 1 : balance() 로 읽고 set_balance() 로 쓴다(두 함수가 저마다 잠근다)
//   FORM 2 : deposit() 하나가 읽고 쓰는 동안 잠근다
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>

constexpr int THREADS = 4;
constexpr int ROUNDS = 200'000;

class Account {
public:
    long balance() {
        std::lock_guard<std::mutex> guard(mutex_);
        return balance_;
    }
    void set_balance(long value) {
        std::lock_guard<std::mutex> guard(mutex_);
        balance_ = value;
    }
    void deposit(long amount) {
        std::lock_guard<std::mutex> guard(mutex_);
        balance_ += amount;
    }
private:
    std::mutex mutex_;
    long balance_ = 0;
};

int main() {
    Account account;
    std::vector<std::thread> workers;
    for (int i = 0; i < THREADS; ++i)
        workers.emplace_back([&account] {
            for (int round = 0; round < ROUNDS; ++round) {
#if FORM == 1
                account.set_balance(account.balance() + 1);
#else
                account.deposit(1);
#endif
            }
        });
    for (auto& worker : workers) worker.join();
    std::printf("expected %d  got %ld\n", THREADS * ROUNDS, account.balance());
}
```

9. (경계) 아래 `guard01.cpp` 의 출력에서 (가) 다섯 타입의 `copy` · `move` 칸은 각각 0 인가 1 인가 (나) `scoped_lock<mutex>` 와 `scoped_lock<mutex, mutex>` 의 `sizeof` 는 `lock_guard<mutex>` 의 몇 배인가 (다) `unique_lock` 의 네 줄에서 `owns` 와 `first free` 는 각각 무엇인가를 적어라. 그리고 다음 세 자리에 `lock_guard` · `scoped_lock` · `unique_lock` 가운데 무엇을 쓸지 까닭과 함께 골라라 — ① 함수 하나의 몸 전체를 락 하나로 감싼다 ② 두 객체의 뮤텍스를 함께 잡는다 ③ 잠근 채 셈한 뒤 락을 풀고 나서 느린 출력을 한다. `-DCOPY` 로 빌드하면 무슨 일이 일어나는가?

```cpp
/* guard01.cpp */
// 잠금 객체 셋이 할 수 있는 일 — 타입 특질과 unique_lock 의 상태를 찍는다
#include <cstdio>
#include <mutex>
#include <thread>
#include <type_traits>

std::mutex first_mutex, second_mutex;

template <class Lock> static void traits(const char* name) {
    std::printf("%-34s copy %d  move %d  sizeof %zu\n", name, std::is_copy_constructible_v<Lock>,
                std::is_move_constructible_v<Lock>, sizeof(Lock));
}

static bool free_now(std::mutex& mutex) {           // 다른 스레드에서 try_lock 으로 물어본다
    bool was_free = false;
    std::thread([&] { if (mutex.try_lock()) { was_free = true; mutex.unlock(); } }).join();
    return was_free;
}

static std::unique_lock<std::mutex> locked() { return std::unique_lock<std::mutex>(first_mutex); }

int main() {
    traits<std::mutex>("std::mutex");
    traits<std::lock_guard<std::mutex>>("lock_guard<mutex>");
    traits<std::scoped_lock<std::mutex>>("scoped_lock<mutex>");
    traits<std::scoped_lock<std::mutex, std::mutex>>("scoped_lock<mutex, mutex>");
    traits<std::unique_lock<std::mutex>>("unique_lock<mutex>");
    {
        std::lock_guard<std::mutex> guard(first_mutex);
        std::printf("lock_guard alive          : first free = %d\n", free_now(first_mutex));
    }
    std::printf("lock_guard gone           : first free = %d\n", free_now(first_mutex));
    {
        std::scoped_lock both(first_mutex, second_mutex);
        std::printf("scoped_lock alive         : first free = %d  second free = %d\n", free_now(first_mutex),
                    free_now(second_mutex));
    }
    {
        std::unique_lock<std::mutex> lock(first_mutex, std::defer_lock);
        std::printf("unique_lock defer_lock    : owns = %d  first free = %d\n", lock.owns_lock(), free_now(first_mutex));
        lock.lock();
        std::printf("after lock()              : owns = %d  first free = %d\n", lock.owns_lock(), free_now(first_mutex));
        lock.unlock();
        std::printf("after unlock()            : owns = %d  first free = %d\n", lock.owns_lock(), free_now(first_mutex));
    }
    {
        std::unique_lock<std::mutex> moved = locked();
        std::printf("returned from a function  : owns = %d  first free = %d\n", moved.owns_lock(), free_now(first_mutex));
    }
    std::printf("hardware_concurrency      : %u\n", std::thread::hardware_concurrency());
#ifdef COPY
    std::lock_guard<std::mutex> guard(first_mutex);
    std::lock_guard<std::mutex> copy = guard;
#endif
}
```

10. (연결) ★ 한 팀이 아래 `rev01.cpp` 를 두고 「멤버 함수가 전부 `lock_guard` 를 쓰고, 경고가 0건이고, `./x r` 을 돌렸더니 `reserved 1000  left 0` 이 나왔다」고 말한다. 이 파일에서 잘못된 곳을 모두 찾아 곳마다 (가) 어느 줄이 (나) 어떤 실행에서 (다) 무엇으로 드러나는지 적어라 — `set_stock` · `reserve` · `move_to` · `start_report` 를 하나씩 본다. 그 가운데 `set_stock` 의 한 줄만 고친 뒤 `./x r` 을 TSan 빌드로 돌리면 보고는 몇 건이겠고, 그때 `reserved` 는 1000 을 넘지 않겠는가? 「`reserve` 안에서 먼저 잠그고 `stock()` 과 `set_stock()` 을 부르면 된다」는 고침은 왜 안 되는가? 고친 `Inventory` 와 `start_report` 의 뼈대를 적어라.

```cpp
/* rev01.cpp */
// 창고의 재고 — ./a.out <경우>
//   r : 스레드 넷이 재고 1000개짜리 품목을 500번씩 reserve 한다      m : 두 스레드가 창고 둘 사이를 서로 반대로 move_to 한다
//   p : start_report 를 부른다(log 가 예외를 던진다)
#include <cstdio>
#include <map>
#include <mutex>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

class Inventory {
public:
    int stock(const std::string& item) {
        std::lock_guard<std::mutex> guard(mutex_);
        return stock_[item];
    }
    void set_stock(const std::string& item, int count) {
        std::lock_guard<std::mutex>{mutex_};
        stock_[item] = count;
    }
    bool reserve(const std::string& item) {
        if (stock(item) <= 0) return false;
        set_stock(item, stock(item) - 1);
        return true;
    }
    void move_to(Inventory& other, const std::string& item) {
        std::lock_guard<std::mutex> mine(mutex_);
        std::lock_guard<std::mutex> theirs(other.mutex_);
        if (stock_[item] > 0) { --stock_[item]; ++other.stock_[item]; }
    }
private:
    std::mutex mutex_;
    std::map<std::string, int> stock_;
};

static void log(int total) {
    if (total == 0) throw std::runtime_error("nothing to report");
    std::printf("total = %d\n", total);
}

static void start_report(Inventory& inventory) {
    int total = 0;
    std::thread reporter([&] { total = inventory.stock("apple"); });
    log(total);
    reporter.join();
}

int main(int argc, char** argv) {
    char which = argc > 1 ? argv[1][0] : 'r';
    Inventory north, south;
    north.set_stock("apple", 1000);
    south.set_stock("apple", 1000);
    try {
        if (which == 'r') {
            std::vector<std::thread> workers;
            std::vector<int> reserved(4, 0);
            for (int i = 0; i < 4; ++i)
                workers.emplace_back([&north, &reserved, i] {
                    for (int round = 0; round < 500; ++round) reserved[i] += north.reserve("apple");
                });
            for (auto& worker : workers) worker.join();
            int sum = reserved[0] + reserved[1] + reserved[2] + reserved[3];
            std::printf("reserved %d  left %d  reserved + left = %d\n", sum, north.stock("apple"),
                        sum + north.stock("apple"));
        } else if (which == 'm') {
            std::thread first([&] { for (int i = 0; i < 100000; ++i) north.move_to(south, "apple"); });
            std::thread second([&] { for (int i = 0; i < 100000; ++i) south.move_to(north, "apple"); });
            first.join();
            second.join();
            std::printf("north + south = %d\n", north.stock("apple") + south.stock("apple"));
        } else {
            start_report(north);
        }
    } catch (const std::exception& error) {
        std::printf("caught: %s\n", error.what());
    }
}
```

## 실행 환경

이 파일의 소스는 정답 글의 출력을 받은 파일 그대로다. g++ (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0 · Ubuntu clang version 18.1.3 (1ubuntu1) · libstdc++ 13 · glibc 2.39 · x86-64 Linux · 논리 CPU 24개에서 2026-12-31 에 돌렸다.
