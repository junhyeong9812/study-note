# cpp/syntax/57 — atomic 과 memory_order — 정리 (힌트)

이 주제는 목록 끝에 붙인 동시성 묶음의 둘째 편이다. [56번](../56-thread-mutex-and-lock-guard/)은 공유 변수를 뮤텍스로 잠그는 꼴을 다루고 「락 없이 공유하는 쪽」을 이 편으로 넘겼다. 56번 (3)절의 잠그지 않은 카운터(데이터 레이스 · UB)와 (7)절의 「함수마다 잠가도 읽고 나서 쓰기가 두 잠금 구간이면 깨진다」가 여기서 그대로 이어진다 — `std::atomic` 은 앞의 것을 없애 주지만 뒤의 것은 없애 주지 않는다. 개념은 다른 글이 정본이다. CPU 의 원자 명령과 CAS 는 [`cs/os/16`](../../../../cs/os/16-locks-and-spinlocks/), 저장 버퍼와 메모리 배리어는 [`cs/architecture/14`](../../../../cs/architecture/14-cache-coherence-and-memory-ordering/), happens-before 는 [`cs/language/13`](../../../../cs/language/13-language-memory-model/)에 있고 여기서는 다시 정의하지 않는다. 여기서 보는 것은 **C++ 의 `std::atomic<T>` 로 쓴 코드가 무엇을 보장받고, 틀린 꼴은 무엇을 내며, `memory_order` 인자를 바꾸면 무엇이 달라지는가**다. 이 묶음에서 이 뒤를 잇는 편은 아직 없다. 소스 전체는 질문 글의 해당 질문에 실려 있고 여기는 필요한 줄만 싣는다.

## 한눈에 — 쉽게 말하면

**`std::atomic` 은 「한 번에 한 사람만 만질 수 있는 칸 하나」다. 칸 하나에 대한 동작 하나는 쪼개지지 않지만, 동작 둘을 이어 붙인 것은 쪼개진다.**

- **칸에 「1 더하기」를 시키면 한 동작이다. 칸을 읽어 와서 1 을 더해 다시 넣으면 두 동작이다.** → **`++counter` 는 원자적이고 `counter = counter + 1` 은 아니다**
- **「남았으면 하나 뺀다」는 보고 나서 빼는 두 동작이다.** 한 동작으로 하려면 「내가 본 값 그대로일 때만 바꿔라」를 시키고 안 되면 다시 한다. → **`compare_exchange` 의 반복문**
- **칸 둘은 한 덩어리가 아니다.** 두 칸을 차례로 읽는 사이에 다른 사람이 끼어든다. → **원자 변수 여럿에 걸친 불변식은 지켜지지 않는다**
- **`memory_order` 는 「이 동작이 다른 동작들과 어떤 차례 약속을 맺나」를 고르는 손잡이다.** 적지 않으면 가장 강한 약속이다. → **기본값은 `seq_cst`**
- **약한 약속이 틀렸는지는 이 PC 의 값으로는 안 보일 수 있다.** → **x86 에서 맞게 돌았다는 것은 근거가 아니다**

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 네 질문을 둔다.

1. ★ **`std::atomic` 으로 바꾸면 무엇이 보장되고 무엇은 여전히 깨지나.**
2. **`std::atomic<T>` 의 `T` 에는 무엇을 넣을 수 있고, 「락 없이」는 언제 참인가.**
3. ★ **「읽고 나서 쓰기」를 락 없이 한 덩어리로 만드는 꼴은 무엇인가.**
4. ★ **`memory_order` 를 약하게 바꾸면 기계어 · 결과 · 도구의 보고 가운데 무엇이 달라지나.**

## 동작 방식

### (0) 이 주제가 쓰는 확인 방법 — 핵심은 여러 번 돌린 범위 · 기계어 · ThreadSanitizer 다

[56번](../56-thread-mutex-and-lock-guard/) (0)절과 같은 셋에 기계어의 비중이 커졌다. `memory_order` 는 값으로 드러나지 않을 때가 많아서, 컴파일러가 낸 명령과 ThreadSanitizer(TSan — 실행 중에 데이터 레이스를 찾는 도구)의 보고를 함께 본다.

| 확인 방법 | 이 주제에서 | 절 |
|---|---|---|
| ★ 여러 번 돌린 범위 | 카운터의 값 · 팔린 수 · 둘 다 0 을 읽은 판의 수 | (1) · (3) · (5) · (7) |
| ★ 기계어(`-O2 -S`) | `lock` 이 붙은 명령 · `xchg` 와 `mov` 의 차이 · AArch64 의 `stlr` 과 `str` | (1) · (4) |
| ★ TSan | 데이터 레이스의 보고 · **보고가 없는데 틀린 값** | (1) · (3) · (6) · (7) |
| 컴파일 · 링크 진단 | 넣을 수 없는 타입 · 복사 · `-latomic` 이 없을 때 | (2) |

### (1) `std::atomic` 카운터 — `++` 는 한 연산이고 `x = x + 1` 은 두 연산이다

**언제 쓰나** — 카운터 · 통계처럼 값 하나를 여러 스레드가 고칠 때, 그리고 원자 변수에 대입문을 쓴 줄을 읽을 때.

```cpp
std::atomic<long> counter{0};          // FORM 1 · 5 는 그냥 long
/* FORM 1 */ ++counter;                                  // long — 잠그지 않음
/* FORM 2 */ ++counter;                                  // atomic
/* FORM 3 */ counter = counter + 1;                      // atomic
/* FORM 4 */ counter.fetch_add(1, std::memory_order_relaxed);
/* FORM 5 */ std::lock_guard<std::mutex> guard(counter_mutex); ++counter;   // long + 뮤텍스
```

스레드 넷이 백만 번씩 돈다(질문 글 1번).

```text
===== atm01.cpp — -std=c++20 -Wall -Wextra -pedantic · 칸마다 다섯 번 돌린 got 의 범위 (expected 4000000 · 경고는 모두 0건) =====
        | g++ -O0             | g++ -O2             | clang++ -O0         | clang++ -O2
FORM 1  | 1113615 ~ 1574262   | 4000000 ~ 4000000   | 1116751 ~ 1528262   | 4000000 ~ 4000000
FORM 2  | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000
FORM 3  | 1319481 ~ 1635999   | 2045189 ~ 3335026   | 1269728 ~ 1634987   | 2076102 ~ 2804594
FORM 4  | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000
FORM 5  | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000   | 4000000 ~ 4000000

===== g++ -O2 -S · work() 의 반복문 몸 =====
FORM 2 · 4 :  lock addq $1, counter(%rip)
FORM 3     :  movq counter(%rip), %rax  ·  addq $1, %rax  ·  xchgq counter(%rip), %rax

===== clang++ -O1 -g -fsanitize=thread =====
FORM 1 : WARNING: ThreadSanitizer: data race 1건 · got 4000000 · exit 66
FORM 2 : 보고 없음 · got 4000000 · exit 0
FORM 3 : 보고 없음 · got 1178175 · exit 0
```

- ★ **`FORM 2` — 원자 타입의 `++` 는 연산 하나다.** 표준은 `operator++()` 의 효과를 「Equivalent to: return fetch_add(1) + 1;」로 적고(N4849 31.8.5), `fetch_add` 를 「atomic read-modify-write operations」 라고 부른다(31.8.2). 기계어로는 `lock` 이 붙은 덧셈 하나였다. `FORM 1` 의 `-O2` 가 낸 4000000 은 56번 (3)절의 착시(반복문이 덧셈 하나로 줄어 겹칠 틈이 좁아진 것)이라 많이 돌리면 백만 단위로 잃은 값이 섞여 나오고, `FORM 2` 의 4000000 은 보장이다.
- ★ **`FORM 3` — 같은 변수에 쓴 대입문은 연산 둘이다.** 오른쪽의 `counter` 는 `load()` 로 바뀌고(「operator T() … Equivalent to: return load();」) 대입은 `store()` 다(「Equivalent to store(desired)」 — 31.8.1). 읽기 하나와 쓰기 하나가 저마다 원자적일 뿐 그 사이는 열려 있다. 기계어에도 명령 셋이 그대로 보인다.
- ★ **`FORM 3` 에는 데이터 레이스가 없다 — 그래서 TSan 이 조용했다.** 데이터 레이스의 정의는 충돌하는 두 접근 가운데 「at least one of which is not atomic」 일 때만 성립한다(6.9.2.1). 모든 접근이 원자적이므로 UB 가 아니고, 그 TSan 실행에서 값은 절반 넘게 사라졌다. 56번 (7)절의 「두 잠금 구간」과 같은 병이다.
- **`FORM 1` 과 달리 `FORM 3` 은 `-O2` 에서도 매번 틀렸다.** 컴파일러는 원자 연산 백만 번을 하나로 합치지 않았다. 「최적화하면 맞아 보이는」 착시조차 없다.
- **`FORM 4` — 카운터는 `relaxed` 로도 정확하다.** 어떤 순서 인자를 줘도 연산 하나가 쪼개지지 않는다는 것은 그대로다(31.4 의 주석 — 「any given atomic access to a particular atomic object be indivisible」). 기계어도 `FORM 2` 와 같았다. 달라지는 것은 (4) \~ (6)절이 본다.
- **이 실행에서 `FORM 2` 는 0.05 \~ 0.07초, `FORM 5`(뮤텍스)는 0.32초였다**(g++ `-O2` · 세 번씩). 스레드 넷이 한 변수만 두드리는 실행의 수이고 다른 부하에서의 비는 재지 않았다.

### (2) `T` 에 넣을 수 있는 것 — trivially copyable · `is_lock_free` · 복사 불가

**언제 쓰나** — 정수가 아닌 것(구조체 · 포인터 · 문자열)을 `std::atomic` 에 넣으려 할 때, 원자 변수를 멤버로 가진 클래스를 컨테이너에 넣을 때.

```cpp
struct Pair  { int first; int second; };     // 8바이트
struct Wide  { long first; long second; };   // 16바이트
struct Block { char bytes[24]; };            // 24바이트
```

```text
===== atm02.cpp — g++ · clang++ 같은 결과 (-latomic 으로 링크) =====
atomic<bool>    sizeof(T)  1  sizeof(atomic)  1  alignof(atomic)  1  always_lock_free 1  is_lock_free 1
atomic<int>     sizeof(T)  4  sizeof(atomic)  4  alignof(atomic)  4  always_lock_free 1  is_lock_free 1
atomic<long>    sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<double>  sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<int*>    sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<Pair>    sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<Wide>    sizeof(T) 16  sizeof(atomic) 16  alignof(atomic) 16  always_lock_free 0  is_lock_free 0
atomic<Block>   sizeof(T) 24  sizeof(atomic) 24  alignof(atomic)  1  always_lock_free 0  is_lock_free 0
atomic<int> copy 0  move 0   string trivially copyable 0

-latomic 없이     : undefined reference to `__atomic_is_lock_free'  (링크 실패)
-DCOPY            : error: use of deleted function 'std::atomic<int>::atomic(const std::atomic<int>&)'
-DSTRING          : error: static assertion failed: std::atomic requires a trivially copyable type
```

- ★ **`T` 는 trivially copyable 이어야 한다.** 표준은 `is_trivially_copyable_v<T>` 등 다섯 가운데 하나라도 거짓이면 프로그램이 ill-formed 라고 정한다(31.8). `std::string` 은 그렇지 않아 `static_assert` 에 걸렸다. 바이트를 통째로 옮기고 견줄 수 있는 타입만 들어간다는 뜻이다.
- ★ **「원자적」과 「락이 없다」는 다른 말이다.** `atomic<Wide>` 와 `atomic<Block>` 은 만들어지고 연산도 원자적이지만 `is_lock_free()` 가 0 이었다. 표준은 락 없이 되지 않는 원자 연산을 「potentially block」 하는 것으로 본다(31.5). 이 환경의 libatomic 은 24바이트 `Block` 의 연산마다 안에서 뮤텍스를 잡았다. 16바이트 `Wide` 에서는 한 번도 잡지 않았다 — 16바이트를 다루는 CPU 명령을 쓰면서도, 읽기를 비교-교환으로 만드는 경우가 있어 빠르지 않다는 까닭으로 `is_lock_free()` 에는 0 이라고 답한다(libatomic 의 `glfree.c` · `config/x86/host-config.h` 의 주석). 0 은 「락이 없다고 기대지 마라」이지 「반드시 잠근다」가 아니다. 표준이 늘 락이 없다고 보장하는 것은 `std::atomic_flag` 와(31.10) 부호 있는 정수 특수화 가운데 적어도 하나(와 그 짝인 부호 없는 쪽)뿐이다(31.5). 나머지는 구현이 정하고, 위 표는 이 환경의 답이다.
- **락이 없는지는 컴파일할 때 물을 수 있다.** `std::atomic<T>::is_always_lock_free`(C++17)는 상수라 `static_assert` 에 쓸 수 있다.
- **링크에 `-latomic` 이 필요했다.** 이 빌드에서 락 없이 되지 않는 크기의 연산과 `is_lock_free()` 의 물음은 libatomic 의 함수 호출로 남았다. GCC 문서는 락 없는 명령을 낼 방법이 없으면 「a call is made to an external routine with the same parameters to be resolved at run time」 이라고 적는다. (7)절의 `atomic<Pair>` 는 `is_lock_free` 가 1 인데도 clang++ 18 의 `-O2` 빌드가 `__atomic_compare_exchange` 호출을 남겨 `-latomic` 이 필요했다(g++ 13 은 `lock cmpxchgq` 를 그 자리에 냈다).
- ★ **`std::atomic` 은 복사도 이동도 안 된다.** 복사 생성자와 복사 대입이 지워져 있다(31.8). 그래서 원자 변수를 멤버로 가진 클래스는 복사 · 이동이 암묵적으로 지워지고([18번](../18-rule-of-zero-three-five-default-delete/)), `std::vector<std::atomic<int>>` 는 크기를 정해 만들 수는 있어도 늘릴 수 없다. 값을 옮기려면 `load()` 한 값으로 새로 만든다.

### (3) 읽고 나서 쓰기 — `compare_exchange` 의 반복문

**언제 쓰나** — 새 값이 지금 값에 달려 있고 그 셈이 `fetch_add` 같은 한 연산으로 안 될 때(조건이 붙은 차감 · 최댓값 갱신 · 목록의 머리 바꾸기).

```cpp
/* FORM 1 */ if (stock.load() > 0) { stock.fetch_sub(1); return true; }
             return false;
/* FORM 2 */ int seen = stock.load();
             while (seen > 0) {
                 if (stock.compare_exchange_weak(seen, seen - 1)) return true;
                 retries.fetch_add(1);
             }
             return false;
/* FORM 3 */ int seen = stock.load();
             if (seen > 0) return stock.compare_exchange_strong(seen, seen - 1);
             return false;
```

재고 1000 을 스레드 여덟이 사 간다. 인자는 스레드마다 시도하는 횟수다(질문 글 4번).

```text
===== atm03.cpp — g++ -O2 · 꼴마다 200번 (clang++ 도 같은 꼴) =====
         | ./x 1000 (시도 8000)                        | ./x 125 (시도 1000)
FORM 1   | sold 1000 ~ 1006 · left -6 ~ 0 · 194번 초과  | sold 1000 · left 0
FORM 2   | sold 1000 · left 0 · 재시도 평균 874         | sold 1000 · left 0 · 재시도 평균 905
FORM 3   | sold 1000 · left 0                          | sold 369 ~ 959 · left 41 ~ 631 · 200번 모두 모자람

clang++ -fsanitize=thread FORM 1 : ThreadSanitizer 경고 0건 · sold 1006 · left -6 · exit 0

===== atm08.cpp — 스레드 하나 · value 는 5 에서 시작 (g++ · clang++ 같은 결과) =====
A  compare_exchange_strong(expected=5, 6) : swapped 1  expected 5  value 6
B  compare_exchange_strong(expected=5, 7) : swapped 0  expected 6  value 6
C  weak failures with no other thread : 0 of 10000000
```

- ★ **`FORM 1` 은 원자 연산만 썼는데 재고가 음수가 됐다.** 확인(`load`)과 차감(`fetch_sub`)이 따로라 그 사이에 다른 스레드가 마지막 하나를 가져간다. 200번 가운데 194번이 1000개보다 많이 팔았고 TSan 은 조용했다 — (1)절의 `FORM 3` 과 같은 까닭이다.
- ★ **`compare_exchange` 는 「내가 본 값 그대로면 바꾼다」를 한 연산으로 한다.** 표준의 말로는 `expected` 와 원자 객체의 값을 견줘 같으면 `desired` 로 바꾸고, 다르면 「the value in expected is replaced by the value pointed to by this」 다(31.8.1). `atm08` 의 `B` 가 그것이다 — 실패했고 `expected` 가 5 에서 6 으로 바뀌었다. 그래서 반복문이 `load()` 를 다시 부르지 않아도 된다.
- ★ **`FORM 2` — 실패하면 새로 본 값으로 조건부터 다시 본다.** 표준이 「The expected use」 로 싣는 꼴이 이 `do … while (!compare_exchange_weak(…))` 반복문이다. 재고는 한 번도 음수가 되지 않았고, 대신 한 번의 실행에서 스레드들이 모두 합쳐 평균 900번쯤 헛돌았다(이 수는 돌릴 때마다 · 컴파일러마다 다르다). 락이 없다는 것은 기다리지 않는다는 뜻이지 일을 덜 한다는 뜻이 아니다.
- ★ **`FORM 3` — 한 번만 해 보고 그만두면 반대쪽으로 틀린다.** 시도가 재고와 같은 1000번일 때 200번 모두 다 팔지 못했다(가장 나쁜 실행은 369개). 재고가 남아 있는데도 「다른 스레드가 먼저 바꿨다」를 「품절」로 돌려준 것이다. 실패의 뜻은 「다시 해 보라」다.
- **`weak` 은 값이 같아도 실패할 수 있다.** 표준은 「A weak compare-and-exchange operation may fail spuriously」 라 적고, 그 까닭으로 load-locked/store-conditional 꼴의 기계를 들며, 반복문 안이면 약한 쪽이 어떤 플랫폼에서 더 빠르다고 적는다(31.8.1). 이 x86-64 에서는 혼자 천만 번 돌려 까닭 없는 실패가 0번이었다 — 그런 실패가 나는 기계에서 돌려 보지는 못했다. 반복문이 필요 없는 자리라면 `strong` 을 쓴다.
- **같은 값으로 되돌아온 것은 가려내지 못한다**(ABA). 값이 5 → 7 → 5 로 바뀌어도 성공한다. 포인터를 이렇게 바꾸는 자료구조의 문제는 [`cs/data-structure/29`](../../../../cs/data-structure/29-concurrent-data-structures/) 5절에 있다.

### (4) `memory_order` 여섯 — 기본값과 기계어

**언제 쓰나** — 원자 연산의 둘째 인자를 읽거나 적을 때.

| 값 | 쓸 수 있는 연산 | 표준이 적는 뜻 (31.4) |
|---|---|---|
| `relaxed` | 모두 | 「no operation orders memory」 — 원자성만 |
| `release` | 쓰기 · 읽고 쓰기 | 쓰기가 release 연산을 한다 |
| `acquire` | 읽기 · 읽고 쓰기 | 읽기가 acquire 연산을 한다 |
| `acq_rel` | 읽고 쓰기(`fetch_add` · `exchange` · `compare_exchange`) | 둘 다 |
| ★ `seq_cst` | 모두 · **기본값** | 위의 둘 다 + 모든 `seq_cst` 연산이 하나의 전체 순서 S 에 놓인다 |
| `consume` | 읽기 · 읽고 쓰기 | 표준의 주석이 「Prefer memory_order::acquire」 라고 적는다 — 쓰지 않는다 |

```text
===== atm04.cpp — g++ -O2 -S · x86-64 (clang++ 도 같은 명령) =====
store()  · store(seq_cst)       : xchgq value(%rip), %rdi
store(release) · store(relaxed) : movq  %rdi, value(%rip)
load(seq_cst · acquire · relaxed) : movq value(%rip), %rax          ← 셋이 같다
fetch_add(seq_cst · relaxed)    : lock xaddq %rax, value(%rip)      ← 둘이 같다

===== atm04b.cpp — clang++ --target=aarch64-linux-gnu -O2 -S (같은 연산을 내장 함수로 · 실행하지 않음) =====
store(seq_cst) · store(release) : stlr x0, [x8]        store(relaxed) : str x0, [x8, :lo12:value]
load(seq_cst) · load(acquire)   : ldar x0, [x8]        load(relaxed)  : ldr x0, [x8, :lo12:value]
```

- ★ **인자를 적지 않으면 `seq_cst` 다.** 순서를 하나 받는 연산들의 선언이 `memory_order order = memory_order::seq_cst` 꼴이다(31.8.1). `store()` 와 `store(seq_cst)` 의 기계어가 같았다.
- **연산마다 쓸 수 없는 값이 있다.** `store` 에 `acquire` · `acq_rel` · `consume` 을, `load` 에 `release` · `acq_rel` 을 주는 것은 사전 조건 위반이다(31.8.1).
- ★ **x86-64 에서 기계어가 달라진 것은 `seq_cst` 쓰기 하나뿐이다.** 그것만 `xchg` 이고 나머지 쓰기는 `mov` 다. 읽기는 셋이 같고 `fetch_add` 는 둘이 같다. cppreference 는 x86 같은 강한 순서의 기계에서 release-acquire 순서가 대부분의 연산에서 「automatic」 이고 추가 명령이 나오지 않는다고 적는다. `xchg` 가 무엇을 막는지는 [C 갈래 32번](../../../c/syntax/32-what-volatile-actually-guarantees/)과 [`cs/architecture/14`](../../../../cs/architecture/14-cache-coherence-and-memory-ordering/) 3절에 있다.
- ★ **AArch64 로 컴파일하면 `relaxed` 만 다른 명령이 된다.** `release` · `acquire` · `seq_cst` 는 `stlr` · `ldar` 이고 `relaxed` 는 평범한 `str` · `ldr` 이다. 이것은 clang++ 의 기본 타깃(armv8-a)의 답이다 — `-march=armv8.3-a` 를 주면 `acquire` 읽기가 `ldapr` 이 되어 `seq_cst` 읽기(`ldar`)와도 갈린다. 이 기계어는 돌려 보지 않았다 — 같은 연산을 컴파일러 내장 함수(`__atomic_store_n` · `__atomic_load_n`)로 쓴 파일을 교차 컴파일한 것이고, libstdc++ 13 의 `std::atomic` 은 그 내장 함수를 부른다(`bits/atomic_base.h`).
- **그래서 x86 에서의 실행은 약한 순서가 맞는지를 거의 말해 주지 않는다.** 틀린 `relaxed` 와 맞는 `acquire` 가 이 PC 에서는 같은 명령이다. 다만 컴파일러가 코드를 옮길 수 있는 범위는 달라진다.

### (5) `seq_cst` 가 막는 것 — 두 스레드의 「쓰고 나서 상대 것을 읽기」

**언제 쓰나** — 스레드 둘이 각자 자기 깃발을 올리고 상대의 깃발을 보고 나서 움직이는 꼴을 쓸 때.

```cpp
// 왼쪽 스레드                          // 오른쪽 스레드
left.store(1, WRITE);                   right.store(1, WRITE);
left_saw = right.load(READ);            right_saw = left.load(READ);
```

한 판마다 두 변수를 0 으로 되돌리고 20만 판을 한다(질문 글 7번).

```text
===== atm05.cpp — -O2 · 열 번 돌린 「둘 다 0 을 읽은 판」의 수 (20만 판 가운데) =====
                          | g++                 | clang++
FORM 1 seq_cst · seq_cst  | 0 (열 번 모두)       | 0 (열 번 모두)
FORM 2 release · acquire  | 4062 ~ 84707        | 2050 ~ 31218
FORM 3 relaxed · relaxed  | 5330 ~ 69636        | 4502 ~ 61742
```

- ★ **`seq_cst` 에서는 「둘 다 0」 이 나올 수 없다.** 표준은 모든 `seq_cst` 연산에 하나의 전체 순서 S 가 있다고 정한다(31.4). 네 연산을 한 줄로 세우면 맨 앞은 어느 한쪽의 쓰기이고, 그러면 상대의 읽기는 그 쓰기 뒤라 1 을 본다.
- ★ **`release` · `acquire` 로 바꾸면 수천 \~ 수만 판에서 둘 다 0 을 읽었다 — 틀린 실행이 아니다.** release 와 acquire 가 맺는 약속은 「같은 원자 객체에 쓴 값을 읽은 쪽」 사이의 것이다(31.4). 이 꼴에서 0 을 읽은 읽기는 상대가 쓴 1 을 읽은 것이 **아니므로** 약속이 생기지 않고, 내 쓰기와 그 뒤의 상대 변수 읽기 사이에는 아무 약속도 없다. 표준이 허락한 결과다.
- **왜 x86 에서 이것이 실제로 나오는지** — 쓰기가 저장 버퍼에 머무는 동안 다음 읽기가 먼저 나간다 — 는 [`cs/architecture/14`](../../../../cs/architecture/14-cache-coherence-and-memory-ordering/) 2절이 정본이다. (4)절에서 `seq_cst` 쓰기만 `xchg` 였던 것이 이 차이를 만든다. 같은 실험의 C 판은 [C 갈래 32번](../../../c/syntax/32-what-volatile-actually-guarantees/), Rust 판은 [Rust 갈래 53번](../../../rust/syntax/53-atomics-oncelock-and-lazylock/) (2)절에 있다.
- **`seq_cst` 가 막는 것은 이 「차례」이지 (1) · (3)절의 「틈」이 아니다.** (1)의 `FORM 3` 과 (3)의 `FORM 1` 은 전부 기본값 — `seq_cst` — 이었다.

### (6) 넘겨주기 — `release` 로 쓰고 `acquire` 로 읽는다

**언제 쓰나** — 한 스레드가 평범한 데이터를 채운 뒤 원자 깃발 하나로 「다 됐다」를 알리고 다른 스레드가 그 깃발을 보고 데이터를 읽을 때.

```cpp
Config config;                     // 평범한 객체 — atomic 이 아니다
// 쓰는 쪽                                       // 읽는 쪽
config.port = 8080; config.workers = 4;          while (!ready.load(ORDER)) {}
ready.store(true, ORDER);                        std::printf("port %d  workers %d\n", config.port, config.workers);
```

`FORM 1` 은 기본값, `FORM 2` 는 `release` 와 `acquire`, `FORM 3` 은 둘 다 `relaxed`, `FORM 4` 는 `ready` 가 그냥 `bool` 이다(질문 글 8번).

```text
===== atm06.cpp — 칸마다 다섯 번 (g++ · clang++ 같은 결과 · 경고 0건) · 그리고 clang++ -O1 -g -fsanitize=thread =====
        | -O0                | -O2                            | TSan
FORM 1  | port 8080 workers 4 | port 8080 workers 4           | 보고 없음 · exit 0
FORM 2  | port 8080 workers 4 | port 8080 workers 4           | 보고 없음 · exit 0
FORM 3  | port 8080 workers 4 | port 8080 workers 4           | data race 1건 — Location is global 'config' · exit 66
FORM 4  | port 8080 workers 4 | port 0  workers 0 (다섯 번 모두) | data race 2건 — 'config' · 'ready' · port 0 workers 0 · exit 66
```

- ★ **`FORM 2` 가 이 꼴의 이름이다.** release 쓰기는 그 값을 읽은 acquire 읽기와 「synchronizes with」 한다(31.4). 그래서 쓰는 쪽이 그 전에 한 평범한 쓰기(`config`)가 읽는 쪽의 그 뒤 읽기보다 먼저 일어난 것이 되고, `config` 에 데이터 레이스가 없다. cppreference 의 말로는 읽는 쪽이 「guaranteed to see everything thread A wrote to memory」 다. `FORM 1` 의 `seq_cst` 는 이 약속을 포함한다.
- ★ **`FORM 3` — `relaxed` 는 그 약속을 맺지 않는다.** 깃발 자체는 원자적으로 읽히지만 `config` 의 쓰기와 읽기 사이에 차례가 없어 데이터 레이스(UB)가 된다. 이 PC 에서는 네 칸의 스무 번 모두 맞는 값을 찍었고 — (4)절에서 본 대로 x86-64 의 기계어가 `FORM 2` 와 같다 — **틀렸다고 알려 준 것은 TSan 뿐이었다.**
- ★ **`FORM 4` — 평범한 `bool` 깃발은 `-O2` 에서 기다리지 않았다.** 두 컴파일러 모두 `while (!ready) {}` 를 통째로 지워 `reader()` 가 곧바로 `config` 를 찍었다(기계어에 반복문이 없다). `ready` 를 두 스레드가 동기화 없이 건드리므로 데이터 레이스이고, 표준은 구현이 「어느 스레드든 언젠가는 끝나거나 · 입출력을 하거나 · volatile 접근을 하거나 · 동기화 연산이나 원자 연산을 한다」고 가정해도 된다고 적는다(6.9.2.2 — 주석은 빈 반복문의 제거를 든다). 같은 병이 「끝나지 않는 반복문」으로 나오는 C 판 실험은 [`cs/language/13`](../../../../cs/language/13-language-memory-model/) 실험 2 에 있다.
- **깃발을 원자 타입으로 두면 반복문의 몸이 원자 연산이 된다.** `FORM 1` \~ `3` 이 `-O2` 에서도 기다린 까닭이다.

### (7) 원자 변수 둘은 한 덩어리가 아니다

**언제 쓰나** — 값 둘 이상이 함께 맞아야 하는 것(합 · 쌍 · 머리와 길이)을 원자 변수 여럿으로 나눠 두려 할 때.

```cpp
/* FORM 1 */ std::atomic<int> left{1000}, right{1000};
             void move_one(int amount) { left.fetch_sub(amount); right.fetch_add(amount); }
             int total() { return left.load() + right.load(); }
/* FORM 2 */ std::atomic<Pair> both{Pair{1000, 1000}};     // Pair 는 int 둘 — 값 하나로 묶었다
             // move_one 은 compare_exchange_weak 반복문 · total 은 load() 한 번
/* FORM 3 */ int left = 1000, right = 1000; std::mutex both_mutex;   // 두 함수 모두 lock_guard
```

한 스레드는 1 을 옮겼다 되돌리기만 하고, `main` 은 합을 백만 번 읽는다(질문 글 9번).

```text
===== atm07.cpp — -O2 -latomic · 다섯 번 돌린 「합이 2000 이 아니었던 읽기」의 수 (백만 번 가운데) =====
                       | g++                 | clang++
FORM 1 atomic 둘        | 96717 ~ 390150      | 15630 ~ 270137
FORM 2 atomic<Pair>     | 0                   | 0
FORM 3 mutex            | 0                   | 0
clang++ -fsanitize=thread FORM 1 : ThreadSanitizer 경고 0건 · total != 2000 : 45907 · exit 0
```

- ★ **`FORM 1` 은 합이 틀린 순간을 수만 \~ 수십만 번 읽었다.** 옮기는 쪽의 두 연산 사이, 그리고 읽는 쪽의 두 `load` 사이가 모두 열려 있다. 연산 넷은 하나하나 원자적이고 모두 `seq_cst` 다. 끝난 뒤의 합은 늘 2000 이었다 — 잃은 것은 없고 **중간 상태가 보인 것**이다.
- ★ **묶어야 하는 것은 값 하나로 만든다.** `FORM 2` 는 두 수를 구조체 하나에 넣어 그 구조체를 원자적으로 통째로 바꾼다. (2)절의 조건 — trivially copyable — 을 채우고 이 환경에서는 8바이트라 락이 없다. 커지면 `is_lock_free` 가 0 이 되고, 24바이트에서 본 것처럼 라이브러리가 안에서 잠그게 된다((2)).
- **그보다 크거나 조건이 붙으면 뮤텍스다**(`FORM 3`). [56번](../56-thread-mutex-and-lock-guard/) (7)절의 문장이 그대로다 — 지켜야 하는 것은 변수가 아니라 「한 덩어리여야 하는 연산」이다.

## 문법 — 형태와 규칙

### 형태

```cpp
std::atomic<long> counter{0};
counter.fetch_add(1);                                   // ++counter · counter += 1 과 같다 — 연산 하나
long now = counter.load();                              // long now = counter; 와 같다
counter.store(0);                                       // counter = 0; 과 같다
int seen = stock.load();
while (seen > 0 && !stock.compare_exchange_weak(seen, seen - 1)) {}   // 실패하면 seen 이 새 값이 된다
ready.store(true, std::memory_order_release);           // 둘째 인자 — 적지 않으면 seq_cst
static_assert(std::atomic<long>::is_always_lock_free);  // C++17
```

이 조각은 형태만 보인다. 출력은 모두 (1) \~ (7)의 파일에서 받은 것이다.

### 규칙

- ★ **원자 변수의 갱신은 연산 하나로 쓴다** — `++` · `+=` · `fetch_add` · `exchange`. `x = x + 1` 은 둘이다((1)).
- ★ **새 값이 지금 값과 조건에 달려 있으면 `compare_exchange` 의 반복문**으로 쓰고, 실패하면 조건부터 다시 본다((3)).
- **`T` 는 trivially copyable 이어야 하고, 락이 없는지는 `is_always_lock_free` 로 묻는다**((2)).
- ★ **함께 맞아야 하는 값들은 원자 변수 여럿으로 나누지 않는다** — 값 하나로 묶거나 뮤텍스로 잠근다((7)).
- ★ **`memory_order` 는 적지 않는 것이 기본이다.** 약하게 바꾸려면 「어느 쓰기와 어느 읽기 사이에 차례가 필요한가」를 먼저 적는다((4) \~ (6)).
- **깃발로 데이터를 넘겨줄 때는 쓰는 쪽 `release` · 읽는 쪽 `acquire` 이상이다**((6)).
- **두 스레드가 다른 스레드에 알리는 깃발은 `std::atomic<bool>` 이다** — 평범한 `bool` 이 아니다((6)).

### 금지 사례 — 표로 적는다

| 쓴 꼴 | 이 환경에서 본 것 | 층 | 절 |
|---|---|---|---|
| `counter = counter + 1;` (atomic) | 틀린 값 · 경고 0건 · TSan 0건 | 정의된 동작 · 논리 오류 | (1) |
| `std::atomic<std::string>` | `static assertion failed` | 컴파일 에러 | (2) |
| `std::atomic<int> second = first;` | `use of deleted function` | 컴파일 에러 | (2) |
| `if (stock.load() > 0) stock.fetch_sub(1);` | 재고 음수 · TSan 0건 | 정의된 동작 · 논리 오류 | (3) |
| `compare_exchange` 를 한 번만 하고 실패를 「안 됨」으로 | 남았는데 못 팖 | 정의된 동작 · 논리 오류 | (3) |
| 데이터를 넘기는 깃발을 `relaxed` 로 | 맞는 값 · TSan 1건 | UB(데이터 레이스) | (6) |
| 평범한 `bool` 깃발을 반복문으로 기다림 | `-O2` 에서 기다리지 않음 | UB(데이터 레이스) | (6) |
| 원자 변수 둘의 합을 차례로 읽음 | 틀린 합을 수만 \~ 수십만 번 읽음 · TSan 0건 | 정의된 동작 · 논리 오류 | (7) |

## 어디서 틀리나

### 1. 「`std::atomic` 으로 바꿨으니 스레드에 안전하다」

(1)의 `FORM 3` · (3)의 `FORM 1` · (7)의 `FORM 1` 은 원자 연산만 썼고 셋 다 틀렸다. 원자적인 것은 연산 하나다.

### 2. 「TSan 이 조용하니 맞다」

위의 셋 모두 TSan 경고가 0건이었다. 데이터 레이스가 없는 것과 결과가 맞는 것은 다르다([56번](../56-thread-mutex-and-lock-guard/) (7)).

### 3. 「`seq_cst` 로 올리면 그 틈도 막힌다」

틀린 셋은 처음부터 기본값 `seq_cst` 였다. `memory_order` 는 연산들 사이의 차례를 고르지 연산 둘을 하나로 묶지 않는다.

### 4. 「`atomic` 이니까 락이 없다」

(2)에서 16바이트 · 24바이트 구조체는 `is_lock_free` 가 0 이었다.

### 5. 「`compare_exchange` 가 실패했으니 조건이 안 맞은 것이다」

(3)의 `FORM 3` 은 재고가 남았는데 631개까지 못 팔았다. 실패는 「누가 먼저 바꿨다」일 뿐이다.

### 6. 「이 PC 에서 `relaxed` 로 잘 돌았다」

(6)의 `FORM 3` 은 스무 번 모두 맞는 값을 찍었고 UB 였다. (4)에서 본 대로 x86-64 에서는 맞는 꼴과 기계어가 같았다.

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | 원자 연산 하나는 쪼개지지 않는다 · `++` 는 `fetch_add` · 변환은 `load` · 대입은 `store` · 기본 순서는 `seq_cst` · `seq_cst` 연산들의 전체 순서 · release 쓰기와 acquire 읽기의 「synchronizes with」 · 실패한 `compare_exchange` 가 `expected` 를 고친다 · `weak` 은 까닭 없이 실패할 수 있다 · `T` 는 trivially copyable · 복사 불가 · `atomic_flag` 는 락이 없다 | N4849 31.4 · 31.5 · 31.8 · 31.10 · 6.9.2 |
| **조건부 표준** | 특정 버전부터 | `std::atomic` · `memory_order` 는 C++11 · `is_always_lock_free` 는 C++17 · `memory_order` 가 범위 있는 열거형이 된 것 · `wait` / `notify_one` 은 C++20 · `consume` 은 C++26 에서 deprecated | cppreference 의 각 쪽 |
| **구현이 정하는 것** | 이 환경의 답 | 어느 타입이 락이 없는가(1 · 2 · 4 · 8바이트는 1 · 16바이트부터 0. 3 · 5 · 6 · 7바이트 구조체도 0 이었다) · `sizeof` 와 `alignof` | (2) |
| **라이브러리 · 컴파일러 · 도구** | 이 버전이 한 것 | `static_assert` 의 문구 · `-latomic` 이 필요했던 빌드 · 원자 연산을 합치지 않은 것 · 빈 반복문을 지운 것 · TSan 의 보고 | (1) · (2) · (6) |
| **CPU** | 이 기계가 한 것 | x86-64 에서 `seq_cst` 쓰기만 `xchg` · `release` · `acquire` 로는 둘 다 0 을 실제로 읽은 것 · 까닭 없는 실패가 0번이었던 것 | (3) · (4) · (5) |
| ★ **UB** | 아무 일이나 | `relaxed` 깃발 뒤에 읽은 `config` 의 「맞는 값」 · 평범한 `bool` 깃발의 `port 0` | (6) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 값 하나를 세거나 더한다 | `std::atomic<long>` 의 `++` · `fetch_add` | `x = x + 1` · 평범한 `long` |
| 다른 스레드에 멈춤 · 준비를 알린다 | `std::atomic<bool>`(기본 순서) | 평범한 `bool` · `volatile bool` |
| 조건이 붙은 갱신 한 가지 | `compare_exchange_weak` 의 반복문 | `load` 로 확인하고 따로 고치기 |
| 값 둘 이상이 함께 맞아야 한다 | `std::mutex`([56번](../56-thread-mutex-and-lock-guard/)) 또는 값 하나로 묶은 작은 구조체 | 원자 변수 여럿 |
| 문자열 · 컨테이너를 공유한다 | `std::mutex` | `std::atomic<std::string>`(컴파일되지 않는다) |
| 순서 인자 | 적지 않는다(`seq_cst`) | 재지 않고 `relaxed` 로 바꾸기 |
| 순서를 약하게 해야 한다(재 보니 병목이다) | 카운터는 `relaxed` · 넘겨주기는 `release` / `acquire` + TSan 빌드 | x86 에서 돌려 본 값만 믿기 |

## 핵심 문장

1. ★ **원자적인 것은 연산 하나다. `++counter` 는 `lock` 이 붙은 명령 하나였고 `counter = counter + 1` 은 읽기와 쓰기 둘이라 많은 증가가 사라졌다 — 데이터 레이스는 없고 TSan 도 조용했다.**
2. **`T` 는 trivially copyable 이어야 하고, 원자적이라고 락이 없는 것은 아니다 — 이 환경에서 16바이트 구조체는 `is_lock_free` 가 0 이었다. `std::atomic` 은 복사도 이동도 안 된다.**
3. ★ **「확인하고 나서 고치기」는 `compare_exchange` 의 반복문으로 쓴다. 실패하면 `expected` 가 지금 값으로 바뀌고, 그 값으로 조건부터 다시 본다. 한 번만 하고 그만두면 남은 재고를 못 판다.**
4. ★ **`memory_order` 의 기본값은 `seq_cst` 다. x86-64 에서 기계어가 달라진 것은 `seq_cst` 쓰기(`xchg`)뿐이고, AArch64 로 컴파일하면 `relaxed` 만 다른 명령이 됐다.**
5. **두 스레드가 각자 쓰고 상대 것을 읽는 꼴에서 `seq_cst` 는 「둘 다 0」 을 0번, `release` / `acquire` 는 수천 \~ 수만 번 냈다 — 뒤의 것도 표준이 허락한 결과다.**
6. ★ **깃발로 평범한 데이터를 넘길 때는 `release` 로 쓰고 `acquire` 로 읽는다. `relaxed` 는 이 PC 에서 값이 맞았지만 데이터 레이스였고, 평범한 `bool` 은 `-O2` 에서 기다리지 않고 `port 0` 을 찍었다.**
7. ★ **원자 변수 둘은 한 덩어리가 아니다 — 합이 틀린 순간을 백만 번 가운데 수만 \~ 수십만 번 읽었다. 함께 맞아야 하는 것은 값 하나로 묶거나 잠근다.**

## 관련 자료

- [56번 — 스레드 · 뮤텍스 · lock_guard](../56-thread-mutex-and-lock-guard/) (3) · (7) — 잠그지 않은 카운터와 「락의 범위는 불변식의 범위다」. 이 편의 (1) · (3) · (7)이 같은 병의 원자 변수 판이다.
- [27번 — `shared_ptr`](../27-shared-ptr-and-reference-counting/) — 참조 계수가 원자적으로 오르내리는 자리. [18번](../18-rule-of-zero-three-five-default-delete/) — 멤버 때문에 지워지는 복사.
- [`cs/os/16` — 락](../../../../cs/os/16-locks-and-spinlocks/) 2절 — CPU 의 원자 명령과 CAS. [`cs/data-structure/29`](../../../../cs/data-structure/29-concurrent-data-structures/) — CAS 로 만든 자료구조와 ABA.
- [`cs/architecture/14`](../../../../cs/architecture/14-cache-coherence-and-memory-ordering/) — 저장 버퍼 · 배리어 · 「x86 에서 통과, ARM 에서 실패」. [`cs/language/13`](../../../../cs/language/13-language-memory-model/) — happens-before 와 접근 모드의 사다리.
- [C 갈래 32번](../../../c/syntax/32-what-volatile-actually-guarantees/) — `volatile` 이 하지 않는 것과 `_Atomic`. [C 갈래 58번](../../../c/syntax/58-ub-tools-warnings-and-sanitizers/) — 새니타이저 전반.
- [Rust 갈래 53번](../../../rust/syntax/53-atomics-oncelock-and-lazylock/) — 같은 다섯 순서를 Rust 로. [Java 갈래 33번](../../../java/syntax/33-synchronized-and-volatile/) — `volatile`.

## 용어 풀이

> **원자 연산(atomic operation)** — 다른 스레드가 그 중간을 볼 수 없는 연산. `std::atomic` 의 멤버 함수 하나가 연산 하나다.\
> 예: (1)의 `lock addq`.

> **읽고 고쳐 쓰는 연산(read-modify-write)** — 읽기와 쓰기를 한 원자 연산으로 하는 것. `fetch_add` · `exchange` · 성공한 `compare_exchange`.\
> 예: (3)의 `FORM 2`.

> **락이 없다(lock-free)** — 원자 연산을 하려고 안에서 잠그지 않는다는 것. `is_lock_free()` 로 묻는다.\
> 예: (2)의 `atomic<Block>` 은 0 이고 안에서 뮤텍스를 잡았다.

> **`seq_cst`(sequentially consistent)** — 모든 `seq_cst` 연산을 한 줄로 세울 수 있다는 약속. 기본값이다.\
> 예: (5)의 `FORM 1`.

> **release · acquire** — 원자 변수에 쓴 쪽이 그 전에 한 일을, 그 값을 읽은 쪽이 볼 수 있게 하는 약속.\
> 예: (6)의 `FORM 2`.

## 더 들어가면

- **`std::atomic_flag` 와 스핀락** — 표준이 락이 없다고 보장하는 타입. 그것으로 락을 만드는 쪽은 [`cs/os/16`](../../../../cs/os/16-locks-and-spinlocks/)에 있고 이 편은 돌리지 않았다.
- **`wait` · `notify_one` · `notify_all`(C++20)** — 값이 바뀔 때까지 돌지 않고 기다리는 쪽. (6)의 빈 반복문을 대신할 수 있는데 돌리지 않았다.
- **`std::atomic<std::shared_ptr<T>>`(C++20)** — [27번](../27-shared-ptr-and-reference-counting/)이 넘긴 자리다. 다루지 않았다.
- **`std::atomic_ref`(C++20) · `std::atomic_thread_fence`** — 다루지 않았다.
- **`compare_exchange` 의 인자 둘짜리 순서(성공 · 실패)와 `acq_rel`** — 표에 이름만 두었다.
- **약한 쪽이 실제로 까닭 없이 실패하는 기계** — AArch64 로 컴파일한 기계어에서 `strong` 쪽에만 되돌아가는 분기가 있는 것까지 봤고, 돌려 보지는 못했다.
- **거짓 공유(false sharing)와 `hardware_destructive_interference_size`** — 원자 변수 둘이 같은 캐시 줄에 있을 때의 값. [`cs/architecture/14`](../../../../cs/architecture/14-cache-coherence-and-memory-ordering/) 쪽의 주제다.
- **`release` / `acquire` 와 `seq_cst` 를 섞었을 때** — 표준의 주석이 「surprising results」 를 낼 수 있다고 적는 자리(31.4). 다루지 않았다.

## 실행 환경

**기준 소스** — C++20 대응 공개 초안 [**N4849**](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/n4849.pdf)에서 다음을 본문에서 직접 찾아 읽었다 — 31.4 의 「memory_order::relaxed: no operation orders memory.」 · 「memory_order::release, memory_order::acq_rel, and memory_order::seq_cst: a store operation performs a release operation on the affected memory location.」 · consume 의 주석(「Prefer memory_order::acquire, which provides stronger guarantees than memory_order::consume.」) · 「Implementations must still guarantee that any given atomic access to a particular atomic object be indivisible with respect to all other atomic accesses to that object.」 · 2문단(「An atomic operation A that performs a release operation on an atomic object M synchronizes with an atomic operation B that performs an acquire operation on M and takes its value from any side effect in the release sequence headed by A.」) · 4문단(「There is a single total order S on all memory_order::seq_cst operations, including fences …」) · 6문단의 「surprising results」 · 31.5 의 2문단과 4문단(「Atomic operations that are not lock-free are considered to potentially block」) · 31.8 의 1문단(ill-formed 가 되는 다섯 조건)과 지워진 복사 · 31.8.1 의 `store` · `load` 의 Preconditions · 「Effects: Equivalent to store(desired).」 · 「Effects: Equivalent to: return load();」 · `compare_exchange` 의 Effects 와 「The expected use of the compare-and-exchange operations is as follows.」 · 「A weak compare-and-exchange operation may fail spuriously.」 와 그 주석 · 31.8.2 의 `fetch_` 연산(「These operations are atomic read-modify-write operations」) · 31.8.5 의 「Effects: Equivalent to: return fetch_add(1) + 1;」 · 31.10 의 「Operations on an object of type atomic_flag shall be lock-free.」 · 6.9.2.1 의 데이터 레이스의 정의 · 6.9.2.2 의 「The implementation may assume that any thread will eventually do one of the following: …」 와 주석(「removal of empty loops」).
[cppreference — `std::atomic`](https://en.cppreference.com/w/cpp/atomic/atomic)(「std::atomic is neither copyable nor movable.」 · 「On GCC and Clang, some of the functionality described here requires linking against -latomic.」) · [`std::memory_order`](https://en.cppreference.com/w/cpp/atomic/memory_order)(C++20 의 범위 있는 열거형 · 「memory_order_consume(deprecated in C++26)」 · 「On strongly-ordered systems — x86, SPARC TSO, IBM mainframe, etc. — release-acquire ordering is automatic for the majority of operations.」 · 「once the atomic load is completed, thread B is guaranteed to see everything thread A wrote to memory」) · [`compare_exchange`](https://en.cppreference.com/w/cpp/atomic/atomic/compare_exchange) · [`is_always_lock_free`](https://en.cppreference.com/w/cpp/atomic/atomic/is_always_lock_free) · [`is_lock_free`](https://en.cppreference.com/w/cpp/atomic/atomic/is_lock_free) · [`fetch_add`](https://en.cppreference.com/w/cpp/atomic/atomic/fetch_add) · [`std::atomic_flag`](https://en.cppreference.com/w/cpp/atomic/atomic_flag) — 도입된 버전 표기는 이 쪽들에서 읽었다.
[libstdc++ 13.3 `bits/atomic_base.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-13.3.0/libstdc%2B%2B-v3/include/bits/atomic_base.h)(`store` · `load` 가 `__atomic_store_n` · `__atomic_load_n` 을 부른다) · [`std/atomic`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-13.3.0/libstdc%2B%2B-v3/include/std/atomic)(`static_assert` 의 문구) · [GCC 13.3 — `__atomic` Builtins](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/_005f_005fatomic-Builtins.html)(「If there is no pattern or mechanism to provide a lock-free instruction sequence, a call is made to an external routine with the same parameters to be resolved at run time.」 · 「If the built-in function is not known to be lock-free, a call is made to a runtime routine named __atomic_is_lock_free.」) · libatomic 14.2 의 [`glfree.c`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-14.2.0/libatomic/glfree.c)와 [`config/x86/host-config.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-14.2.0/libatomic/config/x86/host-config.h)(「Since load and store are implemented with CAS, they are not fast.」 — 이 PC 에 깔린 libatomic1 이 14.2 다).
**실행 검증** — 이 문서의 출력 · 종료 코드 · 경고의 수는 **g++ (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **Ubuntu clang version 18.1.3 (1ubuntu1)** · libstdc++ 13(clang++ 도 같은 라이브러리) · glibc 2.39 · x86-64 Linux 7.0 · 논리 CPU 24개에서 2026-12-31 에 실제로 돌려 받은 것이다. 셸은 `LC_ALL=C` 다. 기본 명령은 `-std=c++20 -Wall -Wextra -pedantic` 이고 TSan 빌드는 `-std=c++20 -O1 -g -fsanitize=thread` 다. 표는 스크립트가 칸마다 빌드하고 돌려 모은 요약이다(값은 그대로 옮겼다). 기계어는 `-O2 -S` 의 출력에서 해당 명령만 옮겼다. (2)절의 「안에서 뮤텍스를 잡았나」는 `pthread_mutex_lock` 을 가로채 연산 천 번 동안 불린 수를 센 것이다(24바이트 1000번 · 16바이트 0번). **AArch64 의 기계어는 만들기만 하고 돌리지 않았다.**
**실행마다 달라지는 것 / 달라지지 않은 것** — 달라지는 것은 틀린 꼴의 값 전부((1)의 `got` · (3)의 `sold` 와 재시도 수 · (5)의 판 수 · (7)의 읽기 수)와 걸린 시간이다. 달라지지 않은 것은 맞는 꼴의 4000000 · `sold 1000` · 0, (2)의 표, (4)의 기계어, (6)의 표, 「TSan 이 보고했나」의 여부다.
**버전** — 표준의 문장과 절 번호는 C++20 초안(N4849) 기준이다. cppreference 쪽들은 2026-12-31 에 받은 것이다.
**경계** — 원자 명령과 CAS 는 [`cs/os/16`](../../../../cs/os/16-locks-and-spinlocks/), 저장 버퍼와 배리어는 [`cs/architecture/14`](../../../../cs/architecture/14-cache-coherence-and-memory-ordering/), happens-before 는 [`cs/language/13`](../../../../cs/language/13-language-memory-model/), lock-free 자료구조와 ABA 는 [`cs/data-structure/29`](../../../../cs/data-structure/29-concurrent-data-structures/), 뮤텍스는 [56번](../56-thread-mutex-and-lock-guard/)이 정본이다. 여기는 **`std::atomic` 으로 쓴 코드의 꼴과 `memory_order` 인자가 바꾸는 것**만 본다.
선행 — [15번](../15-raii-resources-as-types/) · [17번](../17-move-constructor-assignment-and-moved-from-state/) · [56번](../56-thread-mutex-and-lock-guard/).
