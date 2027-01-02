# cpp/syntax/57 — atomic 과 memory_order — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 줄은 원자 연산 몇 개인가, 그 사이에 다른 스레드가 끼어들 수 있는가」** 를 먼저 적는다.
- 스레드가 낀 프로그램은 실행마다 값이 다를 수 있다. 예측은 **「늘 같은 값인가 · 범위인가」** 로 적는다.
- **「표준이 정한 것」 · 「라이브러리 · 컴파일러 · CPU 가 한 것」 · 「돌려 본 관찰」을 갈라** 적어라.
- ThreadSanitizer(TSan)는 `-fsanitize=thread` 로 켜는 도구로, 데이터 레이스를 보고하면 프로그램이 66 으로 끝난다. 데이터 레이스는 두 스레드가 같은 메모리를 동기화 없이 건드리고 하나 이상이 쓰는 것이고 C++ 에서 미정의 동작(UB)이다.
- 컴파일은 따로 적지 않으면 `-std=c++20 -Wall -Wextra -pedantic` 이고 g++ 13.3 과 clang++ 18.1(둘 다 libstdc++ 13)이며 기계는 x86-64 리눅스(논리 CPU 24개)다.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 `atm01.cpp` 를 `-DFORM=1` 부터 `-DFORM=5` 까지, 각각 `-O0` 과 `-O2` 로 빌드해 다섯 번씩 돌린다(g++ · clang++ 둘 다). (가) 꼴마다 `got` 은 「늘 4000000」 인가 「4000000 보다 작은 범위」 인가 — 최적화 수준에 따라 답이 달라지는 꼴이 있으면 그것도 적어라 (나) `FORM 2` 와 `FORM 3` 은 둘 다 `std::atomic<long>` 을 쓴다. 두 꼴의 답이 같은가, 다르다면 무엇이 다른가 (다) `FORM 1` 과 `FORM 3` 을 `-O1 -g -fsanitize=thread` 로 돌리면 TSan 은 각각 데이터 레이스를 보고하는가 (라) `FORM 2` 와 `FORM 4` 의 반복문 몸은 `-O2` 에서 어떤 기계어가 되겠는가.

```cpp
/* atm01.cpp */
// 스레드 넷이 같은 카운터를 백만 번씩 올린다 — -DFORM=1..5
#include <atomic>
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>

constexpr int THREADS = 4;
constexpr int ROUNDS = 1'000'000;

#if FORM == 1 || FORM == 5
long counter = 0;
#else
std::atomic<long> counter{0};
#endif
std::mutex counter_mutex;

static void work() {
    for (int i = 0; i < ROUNDS; ++i) {
#if FORM == 1
        ++counter;
#elif FORM == 2
        ++counter;
#elif FORM == 3
        counter = counter + 1;
#elif FORM == 4
        counter.fetch_add(1, std::memory_order_relaxed);
#elif FORM == 5
        std::lock_guard<std::mutex> guard(counter_mutex);
        ++counter;
#endif
    }
}

int main() {
    std::vector<std::thread> workers;
    for (int i = 0; i < THREADS; ++i) workers.emplace_back(work);
    for (std::thread& worker : workers) worker.join();
    std::printf("expected %d  got %ld\n", THREADS * ROUNDS, static_cast<long>(counter));
}
```

2. (왜) ★ `std::atomic<long> counter{0};` 가 있을 때 아래 두 줄은 각각 `std::atomic` 의 어느 멤버 함수 호출로 바뀌는가? 줄마다 원자 연산이 몇 개인지 적고, 스레드 여럿이 (나)를 돌릴 때 (1) 이것이 C++ 이 말하는 데이터 레이스(UB)인지 (2) 값이 보장되는지를 갈라 답하라. 누군가 「(나)의 대입을 `counter.store(counter.load(std::memory_order_seq_cst) + 1, std::memory_order_seq_cst);` 로 풀어 쓰면 가장 강한 순서라 안전하다」고 한다. 맞는가?

```cpp
/* (가) */ ++counter;
/* (나) */ counter = counter + 1;
```

3. (경계) 아래 `atm02.cpp` 를 `-latomic` 을 붙여 빌드해 돌린다. (가) 여덟 타입 가운데 `always_lock_free` 가 0 으로 찍히는 것은 어느 것이겠는가 — 그 타입의 원자 객체는 만들 수 없는가, 만들 수 있다면 「원자적」과 「락이 없다」 가운데 어느 쪽이 빠지는가 (나) 마지막 줄의 `copy` · `move` 칸은 0 인가 1 인가. 그 답은 `std::vector<std::atomic<int>>` 와 원자 변수를 멤버로 가진 클래스에 무엇을 뜻하는가 (다) `-DCOPY` 와 `-DSTRING` 은 각각 컴파일되는가, 안 된다면 까닭은 무엇인가 (라) 표준이 「늘 락이 없다」고 보장하는 타입은 이 가운데 있는가.

```cpp
/* atm02.cpp */
// std::atomic<T> 에 넣을 수 있는 타입과 락 없이 되는 타입 — -DCOPY · -DSTRING 은 컴파일되는지만 본다
#include <atomic>
#include <cstdio>
#include <string>
#include <type_traits>

struct Pair { int first; int second; };       // 8바이트
struct Wide { long first; long second; };     // 16바이트
struct Block { char bytes[24]; };             // 24바이트

template <class T> static void show(const char* name) {
    std::atomic<T> object{};
    std::printf("%-22s sizeof(T) %2zu  sizeof(atomic) %2zu  alignof(atomic) %2zu  always_lock_free %d  is_lock_free %d\n",
                name, sizeof(T), sizeof(std::atomic<T>), alignof(std::atomic<T>),
                std::atomic<T>::is_always_lock_free, object.is_lock_free());
}

int main() {
    show<bool>("atomic<bool>");
    show<int>("atomic<int>");
    show<long>("atomic<long>");
    show<double>("atomic<double>");
    show<int*>("atomic<int*>");
    show<Pair>("atomic<Pair>");
    show<Wide>("atomic<Wide>");
    show<Block>("atomic<Block>");
    std::printf("atomic<int> copy %d  move %d   string trivially copyable %d\n",
                std::is_copy_constructible_v<std::atomic<int>>,
                std::is_move_constructible_v<std::atomic<int>>,
                std::is_trivially_copyable_v<std::string>);
#ifdef COPY
    std::atomic<int> first{1};
    std::atomic<int> second = first;
#endif
#ifdef STRING
    std::atomic<std::string> name;
#endif
}
```

4. (예측) ★ 아래 `atm03.cpp` 는 재고 1000개를 스레드 여덟이 하나씩 사 가는 프로그램이다. `-DFORM=1` · `2` · `3` 을 `-O2` 로 빌드해 `./x 1000`(시도가 모두 8000번)과 `./x 125`(시도가 모두 1000번)로 200번씩 돌린다. 꼴마다 두 경우에 `sold` 와 `left` 가 어떻게 나오겠는가 — 「늘 1000 과 0」 인지, 넘치는지, 모자라는지를 적어라. `FORM 1` 은 원자 연산만 쓴다. TSan 은 `FORM 1` 에 데이터 레이스를 보고하겠는가? `FORM 2` 의 `retries` 는 0 이겠는가, 아니라면 그 수는 무엇을 뜻하는가?

```cpp
/* atm03.cpp */
// 재고 1000개를 스레드 여덟이 하나씩 사 간다 — ./a.out <스레드마다 시도하는 횟수> · -DFORM=1..3
#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>

constexpr int THREADS = 8;

std::atomic<int> stock{1000};
std::atomic<int> sold{0};
std::atomic<long> retries{0};
std::atomic<bool> start{false};

static bool buy_one() {
#if FORM == 1
    if (stock.load() > 0) {
        stock.fetch_sub(1);
        return true;
    }
    return false;
#elif FORM == 2
    int seen = stock.load();
    while (seen > 0) {
        if (stock.compare_exchange_weak(seen, seen - 1)) return true;
        retries.fetch_add(1);
    }
    return false;
#elif FORM == 3
    int seen = stock.load();
    if (seen > 0) return stock.compare_exchange_strong(seen, seen - 1);
    return false;
#endif
}

static void work(int attempts) {
    while (!start.load()) {}
    for (int i = 0; i < attempts; ++i)
        if (buy_one()) sold.fetch_add(1);
}

int main(int argc, char** argv) {
    int attempts = argc > 1 ? std::atoi(argv[1]) : 1000;
    std::vector<std::thread> workers;
    for (int i = 0; i < THREADS; ++i) workers.emplace_back(work, attempts);
    start.store(true);
    for (std::thread& worker : workers) worker.join();
    std::printf("tried %d  sold %d  left %d  retries %ld\n", THREADS * attempts, sold.load(), stock.load(), retries.load());
}
```

5. (예측) 아래 `atm08.cpp` 는 스레드 하나로만 돈다. (가) `A` 와 `B` 줄에 찍히는 `swapped` · `expected` · `value` 를 적어라 (나) `B` 의 결과가 `compare_exchange` 를 반복문으로 쓸 때 `load()` 를 다시 부르지 않아도 되게 하는 까닭을 설명하라 (다) `C` 줄은 다른 스레드가 없는데도 실패를 센다. 표준은 약한 꼴(`compare_exchange_weak`)에 무엇을 허락하며, 그래서 약한 꼴은 어떤 자리에서 쓰고 강한 꼴은 어떤 자리에서 쓰는가? 이 x86-64 PC 에서 `C` 의 수가 얼마로 나오든, 그것을 근거로 할 수 있는 말과 할 수 없는 말을 갈라라.

```cpp
/* atm08.cpp */
// 스레드 하나가 compare_exchange 를 부른다 — expected 가 언제 바뀌는지와, 약한 꼴이 까닭 없이 실패하는지 센다
#include <atomic>
#include <cstdio>

int main() {
    std::atomic<int> value{5};

    int expected = 5;
    bool swapped = value.compare_exchange_strong(expected, 6);
    std::printf("A  swapped %d  expected %d  value %d\n", swapped, expected, value.load());

    expected = 5;
    swapped = value.compare_exchange_strong(expected, 7);
    std::printf("B  swapped %d  expected %d  value %d\n", swapped, expected, value.load());

    int spurious = 0;
    for (int i = 0; i < 10'000'000; ++i) {
        int seen = value.load();
        if (!value.compare_exchange_weak(seen, seen + 1)) ++spurious;
    }
    std::printf("C  weak failures with no other thread : %d of 10000000  value %d\n", spurious, value.load());
}
```

6. (예측) ★ 아래 `atm04.cpp` 를 x86-64 에서 `-O2 -S` 로 컴파일해 함수마다 기계어를 본다. (가) `store_default` 의 기계어는 나머지 세 `store_…` 가운데 어느 것과 같겠는가 — 까닭을 선언의 기본 인자로 답하라 (나) 쓰기 넷 · 읽기 셋 · 더하기 둘 가운데 x86-64 에서 서로 다른 명령이 나오는 것은 어디까지이겠는가 (다) 같은 연산을 AArch64(ARM 64비트 · clang++ 의 기본 타깃 설정)로 컴파일하면 쓰기 셋(`seq_cst` · `release` · `relaxed`)과 읽기 셋 가운데 어느 것이 다른 명령이 되겠는가 (라) 「이 PC(x86-64)에서 `relaxed` 로 바꿔 돌려 봤더니 잘 됐다」는 말은 (나) · (다)에 비추어 무엇을 말해 주고 무엇을 말해 주지 못하는가 (마) `value.store(1, std::memory_order_acquire);` 는 써도 되는가.

```cpp
/* atm04.cpp */
// 같은 연산에 memory_order 만 바꿔 기계어를 본다 — 실행하지 않고 -O2 -S 로만 쓴다
#include <atomic>

std::atomic<long> value{0};

void store_default(long next)  { value.store(next); }
void store_seq_cst(long next)  { value.store(next, std::memory_order_seq_cst); }
void store_release(long next)  { value.store(next, std::memory_order_release); }
void store_relaxed(long next)  { value.store(next, std::memory_order_relaxed); }
long load_seq_cst()            { return value.load(std::memory_order_seq_cst); }
long load_acquire()            { return value.load(std::memory_order_acquire); }
long load_relaxed()            { return value.load(std::memory_order_relaxed); }
long add_seq_cst()             { return value.fetch_add(1, std::memory_order_seq_cst); }
long add_relaxed()             { return value.fetch_add(1, std::memory_order_relaxed); }
```

7. (예측) ★ 아래 `atm05.cpp` 에서 두 스레드는 한 판마다 각자 「내 변수에 1 을 쓰고, 상대의 변수를 읽는다」를 한다. `-DFORM=1` · `2` · `3` 을 `-O2` 로 빌드해 열 번씩 돌린다. (가) 꼴마다 「둘 다 0 을 읽은 판」이 나올 수 있는가 — 표준이 막는 꼴과 허락하는 꼴을 가르고, 막는 꼴은 왜 막히는지를 네 연산(쓰기 둘 · 읽기 둘)의 차례로 설명하라 (나) `FORM 2` 는 `release` 로 쓰고 `acquire` 로 읽는다. 이 짝이 맺는 약속은 이 프로그램의 어느 쓰기와 어느 읽기 사이에 닿는가, 닿지 않는가 (다) 「둘 다 0」 이 나온 실행은 버그인가.

```cpp
/* atm05.cpp */
// 두 스레드가 각자 「내 변수에 1 을 쓰고 상대 변수를 읽는다」를 20만 판 — -DFORM=1..3 · 둘 다 0 을 읽은 판을 센다
#include <atomic>
#include <cstdio>
#include <thread>

#if FORM == 1
constexpr std::memory_order WRITE = std::memory_order_seq_cst, READ = std::memory_order_seq_cst;
#elif FORM == 2
constexpr std::memory_order WRITE = std::memory_order_release, READ = std::memory_order_acquire;
#elif FORM == 3
constexpr std::memory_order WRITE = std::memory_order_relaxed, READ = std::memory_order_relaxed;
#endif

constexpr int GAMES = 200'000;
std::atomic<int> left{0}, right{0};
std::atomic<int> left_turn{0}, right_turn{0}, left_done{0}, right_done{0};
int left_saw = 0, right_saw = 0;

static void left_player() {
    for (int game = 1; game <= GAMES; ++game) {
        while (left_turn.load() != game) {}
        left.store(1, WRITE);
        left_saw = right.load(READ);
        left_done.store(game);
    }
}
static void right_player() {
    for (int game = 1; game <= GAMES; ++game) {
        while (right_turn.load() != game) {}
        right.store(1, WRITE);
        right_saw = left.load(READ);
        right_done.store(game);
    }
}

int main() {
    std::thread first(left_player), second(right_player);
    int both_zero = 0;
    for (int game = 1; game <= GAMES; ++game) {
        left.store(0);
        right.store(0);
        left_turn.store(game);
        right_turn.store(game);
        while (left_done.load() != game || right_done.load() != game) {}
        if (left_saw == 0 && right_saw == 0) ++both_zero;
    }
    first.join();
    second.join();
    std::printf("games %d  both read 0 : %d\n", GAMES, both_zero);
}
```

8. (경계) ★ 아래 `atm06.cpp` 에서 `config` 는 평범한 구조체다. 쓰는 스레드는 `config` 를 채운 뒤 `ready` 를 올리고, 읽는 스레드는 `ready` 를 기다렸다가 `config` 를 찍는다. `-DFORM=1` 부터 `4` 까지를 `-O0` 과 `-O2` 로 빌드해 다섯 번씩 돌리고, `-O1 -g -fsanitize=thread` 로도 한 번씩 돌린다. (가) 꼴마다 무엇이 찍히겠는가 — 최적화 수준에 따라 달라지는 꼴이 있는가 (나) TSan 은 꼴마다 데이터 레이스를 보고하는가, 보고한다면 어느 변수인가 (다) `FORM 2` 와 `FORM 3` 은 `ready` 에 주는 순서 인자만 다르다. `config` 를 읽어도 되는 쪽은 어느 것이고 까닭은 무엇인가 (라) 값이 맞게 찍힌 꼴은 모두 옳은 프로그램인가.

```cpp
/* atm06.cpp */
// 한 스레드가 설정을 채우고 「준비됐다」를 알린다. 다른 스레드는 그 알림을 기다렸다가 설정을 읽는다 — -DFORM=1..4
#include <atomic>
#include <chrono>
#include <cstdio>
#include <thread>

struct Config { int port = 0; int workers = 0; };
Config config;                       // 평범한 객체 — atomic 이 아니다

#if FORM == 4
bool ready = false;
#else
std::atomic<bool> ready{false};
#endif

static void writer() {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    config.port = 8080;
    config.workers = 4;
#if FORM == 1
    ready.store(true);
#elif FORM == 2
    ready.store(true, std::memory_order_release);
#elif FORM == 3
    ready.store(true, std::memory_order_relaxed);
#elif FORM == 4
    ready = true;
#endif
}

static void reader() {
#if FORM == 1
    while (!ready.load()) {}
#elif FORM == 2
    while (!ready.load(std::memory_order_acquire)) {}
#elif FORM == 3
    while (!ready.load(std::memory_order_relaxed)) {}
#elif FORM == 4
    while (!ready) {}
#endif
    std::printf("port %d  workers %d\n", config.port, config.workers);
}

int main() {
    std::thread second(reader);
    std::thread first(writer);
    first.join();
    second.join();
}
```

9. (왜) ★ 아래 `atm07.cpp` 에서 한 스레드는 두 칸 사이에서 1 을 옮겼다 되돌리기만 하므로 두 칸의 합은 「늘 2000」 이어야 한다. `main` 은 그 합을 백만 번 읽는다. `-DFORM=1` · `2` · `3` 을 `-O2 -latomic` 으로 빌드해 다섯 번씩 돌린다. (가) 꼴마다 「합이 2000 이 아니었던 읽기」는 0 인가 (나) 0 이 아닌 꼴이 있다면, 그 꼴의 연산 하나하나는 원자적인가? 끝난 뒤의 `final total` 은 얼마인가? TSan 은 보고하는가 (다) `FORM 2` 가 쓸 수 있으려면 `Pair` 가 어떤 타입이어야 하고, `Pair` 가 훨씬 커지면 무엇이 달라지는가 (라) 세 꼴 가운데 무엇을 언제 고르겠는가.

```cpp
/* atm07.cpp */
// 한 스레드는 두 칸 사이에서 1 을 옮기기만 한다(합은 늘 2000 이어야 한다). 다른 스레드는 두 칸의 합을 백만 번 읽는다 — -DFORM=1..3
#include <atomic>
#include <cstdio>
#include <mutex>
#include <thread>

constexpr int READS = 1'000'000;
std::atomic<bool> stop{false};

#if FORM == 1
std::atomic<int> left{1000}, right{1000};
static void move_one(int amount) { left.fetch_sub(amount); right.fetch_add(amount); }
static int total() { return left.load() + right.load(); }
#elif FORM == 2
struct Pair { int left; int right; };
std::atomic<Pair> both{Pair{1000, 1000}};
static void move_one(int amount) {
    Pair seen = both.load();
    while (!both.compare_exchange_weak(seen, Pair{seen.left - amount, seen.right + amount})) {}
}
static int total() { Pair seen = both.load(); return seen.left + seen.right; }
#elif FORM == 3
int left = 1000, right = 1000;
std::mutex both_mutex;
static void move_one(int amount) { std::lock_guard<std::mutex> guard(both_mutex); left -= amount; right += amount; }
static int total() { std::lock_guard<std::mutex> guard(both_mutex); return left + right; }
#endif

static void mover() {
    int amount = 1;
    while (!stop.load()) { move_one(amount); amount = -amount; }
}

int main() {
    std::thread worker(mover);
    int wrong = 0;
    for (int i = 0; i < READS; ++i)
        if (total() != 2000) ++wrong;
    stop.store(true);
    worker.join();
    std::printf("reads %d  total != 2000 : %d  final total %d\n", READS, wrong, total());
}
```

10. (연결) ★ 한 팀이 아래 `rev01.cpp` 를 두고 「공유하는 수는 전부 `std::atomic` 이고, 경고가 0건이고, `-O0` 으로 돌려 보니 끝까지 잘 돈다」고 말한다. 이 프로그램이 끝났을 때 맞아야 하는 것은 셋이다 — `started early` 는 0 · `seen` 은 8000 · `allowed` 는 1000 이하이고 `tokens` 는 0 이상. (가) 이 파일에서 잘못된 곳을 모두 찾아, 곳마다 셋 가운데 무엇을 깨는지와 「데이터 레이스(UB)인가, 정의된 동작인데 틀린 것인가」를 적어라 (나) `-O0` 과 `-O2` 에서 결과가 달라지는 것은 어느 것이겠는가 (다) TSan 은 이 가운데 무엇을 보고하고 무엇을 보고하지 않겠는가 — TSan 이 가리킨 곳만 고치면 남는 것은 무엇인가 (라) 누군가 「`allowed_.fetch_add(1, std::memory_order_relaxed)` 의 `relaxed` 가 문제다. 전부 `seq_cst` 로 바꾸자」고 한다. 그 고침으로 셋 가운데 고쳐지는 것이 있는가 (마) 곳마다 어떻게 고치겠는가.

```cpp
/* rev01.cpp */
// 요청 제한기 — 문이 열리면 스레드 여덟이 1000번씩 admit() 을 부른다. 토큰은 1000개다
#include <atomic>
#include <chrono>
#include <cstdio>
#include <thread>
#include <vector>

class Limiter {
public:
    bool admit() {
        seen_ = seen_ + 1;
        if (tokens_.load() > 0) {
            tokens_.fetch_sub(1);
            allowed_.fetch_add(1, std::memory_order_relaxed);
            return true;
        }
        return false;
    }
    void open_gate() { open_ = true; }
    void wait_until_open() { while (!open_) {} }
    long seen() const { return seen_.load(); }
    long allowed() const { return allowed_.load(); }
    int tokens() const { return tokens_.load(); }

private:
    std::atomic<long> seen_{0};
    std::atomic<long> allowed_{0};
    std::atomic<int> tokens_{1000};
    bool open_ = false;
};

Limiter limiter;
std::atomic<bool> main_said_go{false};
std::atomic<int> started_early{0};

static void work() {
    limiter.wait_until_open();
    if (!main_said_go.load()) started_early.fetch_add(1);
    for (int i = 0; i < 1000; ++i) limiter.admit();
}

int main() {
    std::vector<std::thread> workers;
    for (int i = 0; i < 8; ++i) workers.emplace_back(work);
    std::this_thread::sleep_for(std::chrono::milliseconds(50));
    main_said_go.store(true);
    limiter.open_gate();
    for (std::thread& worker : workers) worker.join();
    std::printf("started early %d  seen %ld  allowed %ld  tokens %d\n",
                started_early.load(), limiter.seen(), limiter.allowed(), limiter.tokens());
}
```
