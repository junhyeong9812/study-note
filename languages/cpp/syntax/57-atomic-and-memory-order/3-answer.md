# cpp/syntax/57 — atomic 과 memory_order — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `FORM 2` · `4` · `5` 는 늘 4000000, `FORM 1` 은 `-O0` 에서 틀리고 `-O2` 에서 맞아 보이며, `FORM 3` 은 원자 타입인데 두 수준 모두 틀린다 — TSan 은 `FORM 1` 만 보고한다

**출력**

```text
===== atm01.cpp — 칸마다 다섯 번 돌린 got 의 범위 (expected 4000000 · 경고는 모두 0건) =====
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
FORM 1 : warnings 1 · SUMMARY: ThreadSanitizer: data race · got 4000000 · exit=66
FORM 2 : warnings 0 · got 4000000 · exit=0
FORM 3 : warnings 0 · got 1178175 · exit=0
```

**왜 그런가**

- ★ **(가) 늘 4000000 인 것은 `FORM 2` · `FORM 4` · `FORM 5` 다.** 원자 타입의 `++` 와 `fetch_add` 는 연산 하나이고, 뮤텍스는 증가를 잠금 구간에 넣는다.
- **`FORM 1` 은 최적화 수준에 따라 달라 보인다.** `-O0` 에서는 절반 넘게 잃고 `-O2` 에서는 다섯 번 모두 4000000 이다. 평범한 `long` 을 잠그지 않았으므로 데이터 레이스(UB)이고, `-O2` 의 값은 컴파일러가 반복문을 덧셈 하나로 줄여 겹칠 틈이 좁아진 것뿐이다. 수백 번 돌리면 3000000 같은 값도 나온다(56번 (3)절).
- ★ **(나) `FORM 2` 와 `FORM 3` 은 답이 다르다.** `FORM 3` 은 두 수준 모두 틀렸다. `counter = counter + 1` 은 「읽는 원자 연산」과 「쓰는 원자 연산」 둘이고 그 사이에 다른 스레드의 쓰기가 끼어든다. `-O2` 로도 가려지지 않았다 — 컴파일러가 원자 연산들을 하나로 합치지 않았다.
- ★ **(다) TSan 은 `FORM 1` 만 보고했다.** `FORM 1` 은 값이 4000000 으로 맞은 실행에서 보고됐다. `FORM 3` 은 모든 접근이 원자적이라 데이터 레이스가 아니고, 값이 1178175 로 틀렸는데도 보고가 없었다.
- **(라) `FORM 2` 와 `FORM 4` 는 같은 기계어다** — `lock` 이 붙은 덧셈 하나. x86-64 에서는 순서 인자를 `relaxed` 로 바꿔도 이 명령이 달라지지 않았다.

### 2. (가)는 `fetch_add` 하나, (나)는 `load` 와 `store` 둘 — 데이터 레이스는 아니지만 값은 보장되지 않고, `seq_cst` 를 적어도 달라지지 않는다

**왜 그런가**

- **(가) `++counter`** — 표준은 그 효과를 `fetch_add(1) + 1` 을 돌려주는 것과 같다고 적는다. `fetch_add` 는 읽고 고쳐 쓰는 것을 한 원자 연산으로 한다. 원자 연산 하나다.
- ★ **(나) `counter = counter + 1`** — 오른쪽의 `counter` 는 `long` 으로 바뀌면서 `load()` 가 되고, 대입은 `store()` 다. 원자 연산 둘이고 그 사이의 덧셈은 이 스레드의 레지스터에서 일어난다.
- ★ **(1) 데이터 레이스가 아니다.** 데이터 레이스는 충돌하는 두 접근 가운데 적어도 하나가 원자적이지 않을 때다. (나)의 접근은 모두 원자적이라 동작이 정의돼 있다.
- ★ **(2) 값은 보장되지 않는다.** 두 스레드가 같은 값을 읽고 각자 1 을 더해 쓰면 증가 하나가 사라진다. 정의된 동작 안에서 틀린 결과가 나온다.
- ★ **풀어 쓴 줄은 (나)와 같은 것이다.** 순서 인자를 적지 않으면 이미 `seq_cst` 다. `memory_order` 는 연산들 사이의 차례 약속을 고르는 것이지 연산 둘을 하나로 묶는 것이 아니다. 고치는 길은 연산 하나로 쓰는 것 — `++counter` · `counter += 1` · `counter.fetch_add(1)` — 이다.

### 3. 0 으로 찍히는 것은 `atomic<Wide>`(16바이트)와 `atomic<Block>`(24바이트) — 만들 수는 있고 「락이 없다」만 빠진다. 복사 · 이동은 둘 다 0, `-DCOPY` · `-DSTRING` 은 컴파일되지 않는다

**출력**

```text
===== atm02.cpp — g++ (clang++ 도 같다) · -latomic =====
atomic<bool>           sizeof(T)  1  sizeof(atomic)  1  alignof(atomic)  1  always_lock_free 1  is_lock_free 1
atomic<int>            sizeof(T)  4  sizeof(atomic)  4  alignof(atomic)  4  always_lock_free 1  is_lock_free 1
atomic<long>           sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<double>         sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<int*>           sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<Pair>           sizeof(T)  8  sizeof(atomic)  8  alignof(atomic)  8  always_lock_free 1  is_lock_free 1
atomic<Wide>           sizeof(T) 16  sizeof(atomic) 16  alignof(atomic) 16  always_lock_free 0  is_lock_free 0
atomic<Block>          sizeof(T) 24  sizeof(atomic) 24  alignof(atomic)  1  always_lock_free 0  is_lock_free 0
atomic<int> copy 0  move 0   string trivially copyable 0

-DCOPY   | g++     : error: use of deleted function 'std::atomic<int>::atomic(const std::atomic<int>&)'
         | clang++ : error: call to deleted constructor of 'std::atomic<int>'
-DSTRING | error: static assertion failed: std::atomic requires a trivially copyable type
```

**왜 그런가**

- ★ **(가) 빠지는 것은 「락이 없다」 쪽이다.** `atomic<Wide>` 와 `atomic<Block>` 은 만들어지고 그 연산은 여전히 원자적이다. 표준은 락 없이 되지 않는 연산을 막힐 수 있는 것으로 본다. 이 환경의 라이브러리는 24바이트 쪽에서는 연산마다 안에서 뮤텍스를 잡았고, 16바이트 쪽에서는 16바이트짜리 CPU 명령을 써서 잡지 않으면서도 `is_lock_free()` 에는 0 이라고 답했다. 그래서 0 은 「락이 없다고 기댈 수 없다」로 읽는다. 어느 크기가 1 인지는 구현이 정한다 — 이 표에서는 8바이트까지였다.
- ★ **(나) 복사도 이동도 0 이다.** `std::atomic` 은 복사 생성자와 복사 대입이 지워져 있다. 그래서 `std::vector<std::atomic<int>>` 는 크기를 정해 만들 수는 있어도 원소를 옮겨야 하는 일(늘리기)은 못 하고, 원자 변수를 멤버로 가진 클래스는 복사 · 이동이 암묵적으로 지워진다.
- **(다) `-DCOPY`** — 지워진 복사 생성자를 쓰려 했다는 에러다. **`-DSTRING`** — `T` 는 trivially copyable 이어야 하는데 `std::string` 은 아니다(마지막 줄의 0). libstdc++ 는 그것을 `static_assert` 로 알린다.
- **(라) 이 여덟 가운데에는 이름으로 보장된 것이 없다.** 표준이 늘 락이 없다고 보장하는 것은 `std::atomic_flag` 와, 부호 있는 정수 특수화 가운데 적어도 하나(어느 것인지는 적지 않는다)다. `atomic<int>` 의 1 은 이 구현의 답이다. 컴파일할 때 확인하려면 `static_assert(std::atomic<int>::is_always_lock_free);` 를 쓴다.
- **`-latomic` 을 빼면 링크가 실패했다** — `undefined reference to '__atomic_is_lock_free'`. 락 없이 되지 않는 크기의 연산은 libatomic 의 함수 호출로 남는다.

### 4. `FORM 1` 은 시도가 많을 때 넘치게 팔고, `FORM 3` 은 시도가 재고와 같을 때 다 못 판다. 두 경우 모두 맞는 것은 `FORM 2` 뿐이다

**출력**

```text
===== atm03.cpp — g++ -O2 · 꼴마다 200번 =====
FORM 1 attempts 1000 | sold 1000 ~ 1006  left -6 ~ 0  sold>1000 194  sold<1000 0  mean retries 0.0
FORM 1 attempts 125  | sold 1000 ~ 1000  left 0 ~ 0  sold>1000 0  sold<1000 0  mean retries 0.0
FORM 2 attempts 1000 | sold 1000 ~ 1000  left 0 ~ 0  sold>1000 0  sold<1000 0  mean retries 874.0
FORM 2 attempts 125  | sold 1000 ~ 1000  left 0 ~ 0  sold>1000 0  sold<1000 0  mean retries 904.9
FORM 3 attempts 1000 | sold 1000 ~ 1000  left 0 ~ 0  sold>1000 0  sold<1000 0  mean retries 0.0
FORM 3 attempts 125  | sold 369 ~ 959  left 41 ~ 631  sold>1000 0  sold<1000 200  mean retries 0.0

===== clang++ -O2 · 같은 꼴 =====
FORM 1 attempts 1000 | sold 1000 ~ 1004  left -4 ~ 0  sold>1000 109
FORM 3 attempts 125  | sold 383 ~ 976  left 24 ~ 617  sold<1000 200

===== clang++ -O1 -g -fsanitize=thread · FORM 1 · ./x 1000 =====
warnings 0 · tried 8000  sold 1006  left -6  retries 0 · exit=0
```

**왜 그런가**

- ★ **`FORM 1`** — 시도가 8000번이면 200번 가운데 194번이 1000개보다 많이 팔았고 재고가 음수가 됐다. 「남았나」를 보는 `load` 와 「하나 뺀다」는 `fetch_sub` 가 따로라, 마지막 하나를 본 스레드 여럿이 모두 뺀다. 시도가 딱 1000번이면 재고가 0 에 닿는 순간 시도도 끝나서 드러나지 않는다.
- ★ **TSan 은 보고하지 않는다.** 모든 접근이 원자적이라 데이터 레이스가 없다. 재고 -6 은 정의된 동작의 결과다.
- ★ **`FORM 2`** — 두 경우 모두 1000 과 0 이다. `compare_exchange_weak(seen, seen - 1)` 은 재고가 아직 `seen` 일 때만 바꾸고, 아니면 `seen` 을 지금 값으로 고쳐 준다. 반복문은 그 값으로 `seen > 0` 부터 다시 본다.
- **`retries` 는 0 이 아니다** — 한 번의 실행에 평균 900번쯤이다. 다른 스레드가 먼저 바꿔서 헛돈 횟수다. 락이 없으면 기다리지 않는 대신 다시 한다.
- ★ **`FORM 3`** — 시도가 8000번이면 남는 시도가 실패를 메워 맞아 보이고, 시도가 1000번이면 200번 모두 다 팔지 못했다. `compare_exchange` 의 실패는 「내가 본 뒤에 값이 바뀌었다」일 뿐 「재고가 없다」가 아닌데, 이 꼴은 그것을 `false`(못 삼)로 돌려줬다.

### 5. `A` 는 성공하고 `expected` 는 그대로, `B` 는 실패하고 `expected` 가 6 이 된다 — 약한 꼴은 값이 같아도 실패할 수 있고, 이 PC 에서는 0번이었다

**출력**

```text
===== atm08.cpp — g++ (clang++ 도 같다) =====
A  swapped 1  expected 5  value 6
B  swapped 0  expected 6  value 6
C  weak failures with no other thread : 0 of 10000000  value 10000006
```

**왜 그런가**

- **(가) `A`** — 값이 5 이고 `expected` 도 5 라 6 으로 바꿨다. `expected` 는 건드리지 않는다. **`B`** — 값이 6 인데 `expected` 는 5 라 바꾸지 않았고, `expected` 에 지금 값 6 을 넣어 줬다. 7 은 들어가지 않았다.
- ★ **(나) 실패가 「지금 값」을 돌려주기 때문이다.** 실패한 호출 하나가 비교와 다시 읽기를 한 원자 연산으로 해 준다. 반복문은 그 `expected` 로 새 값을 다시 셈해 곧바로 다시 시도하면 된다.
- ★ **(다) 표준은 약한 꼴이 까닭 없이 실패하는 것을 허락한다** — 값이 같은데도 `false` 를 돌려줄 수 있다. 「읽어 두고, 그 사이 아무도 안 건드렸으면 쓴다」는 명령 쌍으로 이 연산을 만드는 기계를 위한 것이다. 그래서 약한 꼴은 어차피 반복문 안에 있는 자리에서 쓰고, 반복문 없이 한 번에 판정해야 하는 자리에서는 강한 꼴을 쓴다.
- **할 수 있는 말** — 이 x86-64 와 이 컴파일러에서는 혼자 천만 번 돌려 까닭 없는 실패가 0번이었다. **할 수 없는 말** — 「약한 꼴은 까닭 없이 실패하지 않는다」. 그것은 이 기계의 관찰이고 표준은 반대를 허락한다. 약한 꼴을 반복문 없이 쓴 코드는 다른 기계에서 틀릴 수 있다.

### 6. `store_default` 는 `store_seq_cst` 와 같다 — x86-64 에서 다른 명령이 나오는 것은 `seq_cst` 쓰기뿐이고, AArch64 에서는 `relaxed` 만 다르다

**출력**

```text
===== atm04.cpp — g++ -O2 -S · x86-64 (clang++ 도 같은 명령) =====
store_default(long):   xchgq  value(%rip), %rdi
store_seq_cst(long):   xchgq  value(%rip), %rdi
store_release(long):   movq   %rdi, value(%rip)
store_relaxed(long):   movq   %rdi, value(%rip)
load_seq_cst():        movq   value(%rip), %rax
load_acquire():        movq   value(%rip), %rax
load_relaxed():        movq   value(%rip), %rax
add_seq_cst():         movl $1, %eax  ·  lock xaddq %rax, value(%rip)
add_relaxed():         movl $1, %eax  ·  lock xaddq %rax, value(%rip)

===== 같은 연산을 컴파일러 내장 함수로 · clang++ --target=aarch64-linux-gnu -O2 -S (실행하지 않음) =====
store_seq_cst : stlr x0, [x8]      store_release : stlr x0, [x8]      store_relaxed : str x0, [x8, :lo12:value]
load_seq_cst  : ldar x0, [x8]      load_acquire  : ldar x0, [x8]      load_relaxed  : ldr x0, [x8, :lo12:value]
```

**왜 그런가**

- ★ **(가) `store_seq_cst` 와 같다.** `store` 의 선언이 `memory_order order = memory_order::seq_cst` 다. 적지 않은 것이 가장 강한 순서다.
- ★ **(나) x86-64 에서 갈리는 것은 쓰기뿐이고, 그 가운데 `seq_cst` 만 `xchg` 다.** `release` 와 `relaxed` 쓰기는 같은 `mov`, 읽기 셋은 같은 `mov`, 더하기 둘은 같은 `lock xadd` 다. 이 기계는 평범한 읽기와 쓰기만으로 release · acquire 가 요구하는 만큼의 차례를 이미 지킨다.
- ★ **(다) AArch64 에서는 `relaxed` 만 평범한 `str` · `ldr` 이 된다.** clang++ 의 기본 타깃(armv8-a)의 답이고, 더 새 명령을 허락하는 `-march=armv8.3-a` 에서는 `acquire` 읽기도 `ldapr` 로 갈린다. `release` · `acquire` · `seq_cst` 는 차례를 지키는 명령(`stlr` · `ldar`)이다. x86-64 에서 같아 보이던 `release` 와 `relaxed` 가 여기서 갈린다.
- ★ **(라) 말해 주는 것은 「이 기계에서 그 실행이 맞았다」까지다.** x86-64 에서는 `relaxed` 와 `acquire` 의 읽기가 같은 명령이라, `relaxed` 가 틀린 자리에 있어도 값으로는 드러나지 않을 수 있다. 다른 CPU 에서 맞는지, 컴파일러가 다르게 옮겼을 때 맞는지는 말해 주지 못한다.
- **(마) 쓰면 안 된다.** `store` 의 사전 조건은 순서가 `consume` · `acquire` · `acq_rel` 이 아니라는 것이다. 읽기가 없는 연산에 「읽는 쪽의 약속」을 줄 수 없다.

### 7. `seq_cst` 에서는 「둘 다 0」 이 0번, `release` / `acquire` 와 `relaxed` 에서는 수천 \~ 수만 번 — 뒤의 둘은 표준이 허락한 결과다

**출력**

```text
===== atm05.cpp — -O2 · 열 번 돌린 both read 0 의 수 (games 200000 · 작은 것부터) =====
g++     FORM 1 : 0 0 0 0 0 0 0 0 0 0
g++     FORM 2 : 4062 5110 5178 5356 5365 7109 8849 9328 16363 84707
g++     FORM 3 : 5330 5644 6485 7581 8016 9530 11409 17832 18297 69636
clang++ FORM 1 : 0 0 0 0 0 0 0 0 0 0
clang++ FORM 2 : 2050 2846 5496 6736 7191 7421 7644 9593 10842 31218
clang++ FORM 3 : 4502 4792 6141 7593 10373 40135 42769 54740 57998 61742
```

**왜 그런가**

- ★ **(가) 막히는 것은 `FORM 1` 하나다.** 표준은 모든 `seq_cst` 연산이 하나의 전체 순서에 놓인다고 정한다. 네 연산을 한 줄로 세우면 맨 앞은 어느 한 스레드의 쓰기다(각 스레드 안에서 쓰기가 읽기보다 앞이므로). 그러면 상대 스레드의 읽기는 그 쓰기보다 뒤에 있어 1 을 본다. 둘 다 0 을 읽는 줄 세우기는 없다.
- ★ **(나) 닿지 않는다.** release 쓰기와 acquire 읽기의 약속은 「같은 원자 변수에 쓴 값을 읽은 쪽」 사이에 선다. 왼쪽 스레드의 `left.store` 와 짝이 되는 것은 오른쪽의 `left.load` 인데, 그 읽기가 0 을 읽었다면 왼쪽의 쓰기를 읽은 것이 아니라 약속이 생기지 않는다. 한 스레드 안의 「내 쓰기 → 상대 변수 읽기」 사이의 차례까지 세워 주는 것은 세 꼴 가운데 `seq_cst` 뿐이다.
- ★ **(다) 버그가 아니라 허락된 결과다.** `FORM 2` · `FORM 3` 에는 데이터 레이스가 없고 동작이 정의돼 있다. 다만 「내가 깃발을 올린 뒤 상대 깃발이 내려가 있으면 나 혼자다」에 기대는 알고리즘이라면 그 알고리즘이 틀린 것이 된다 — 그런 꼴에는 `seq_cst` 가 필요하다.
- **x86-64 에서 실제로 나온 까닭** — 쓰기가 저장 버퍼에 있는 동안 다음 읽기가 먼저 실행된다. 6번에서 `seq_cst` 쓰기만 `xchg` 였던 것이 이 차이다.

### 8. `FORM 1` · `2` 는 늘 8080 과 4 이고 `FORM 3` 도 이 PC 에서는 스무 번 모두 그랬다, `FORM 4` 는 `-O2` 에서 0 과 0 — TSan 은 `FORM 3` 의 `config` 와 `FORM 4` 의 `config` · `ready` 를 보고한다

**출력**

```text
===== atm06.cpp — 칸마다 다섯 번 (g++ · clang++ 같은 결과 · 경고 0건) =====
        | -O0                           | -O2
FORM 1  | port 8080  workers 4 (5/5)    | port 8080  workers 4 (5/5)
FORM 2  | port 8080  workers 4 (5/5)    | port 8080  workers 4 (5/5)
FORM 3  | port 8080  workers 4 (5/5)    | port 8080  workers 4 (5/5)
FORM 4  | port 8080  workers 4 (5/5)    | port 0  workers 0 (5/5)

===== clang++ -O1 -g -fsanitize=thread =====
FORM 1 : warnings 0 · port 8080  workers 4 · exit=0
FORM 2 : warnings 0 · port 8080  workers 4 · exit=0
FORM 3 : warnings 1 · Location is global 'config' · port 8080  workers 4 · exit=66
FORM 4 : warnings 2 · Location is global 'config' · Location is global 'ready' · port 0  workers 0 · exit=66

===== FORM 4 · g++ -O2 -S · reader() =====
movl 4+config(%rip), %ecx  ·  movl config(%rip), %edx  ·  …  ·  jmp __printf_chk@PLT      (반복문이 없다)
```

**왜 그런가**

- ★ **(가) 달라지는 것은 `FORM 4` 다.** `-O2` 에서 두 컴파일러 모두 `while (!ready) {}` 를 지웠고 `reader()` 는 쓰는 쪽이 자고 있는 동안 `config` 를 찍었다. `ready` 는 평범한 `bool` 이라 두 스레드의 접근이 데이터 레이스(UB)이고, 표준은 구현이 「스레드는 언젠가 끝나거나 입출력 · 동기화 · 원자 연산을 한다」고 가정해도 된다고 적는다 — 아무것도 하지 않는 반복문은 지워도 된다.
- ★ **(다) 읽어도 되는 쪽은 `FORM 2` 다.** release 쓰기는 그 값을 읽은 acquire 읽기와 동기화한다. 그러면 쓰는 쪽이 그 전에 한 `config` 의 쓰기가 읽는 쪽의 그 뒤 읽기보다 먼저 일어난 것으로 정해져 `config` 에 데이터 레이스가 없다. `FORM 1` 의 기본값 `seq_cst` 는 이 약속을 포함한다.
- ★ **`FORM 3` 의 `relaxed` 는 그 약속을 맺지 않는다.** `ready` 자체는 원자적으로 읽히지만 `config` 의 쓰기와 읽기 사이에 차례가 없다 — 평범한 객체에 대한 데이터 레이스다.
- ★ **(나) TSan 이 그대로 갈랐다.** `FORM 1` · `2` 는 0건, `FORM 3` 은 `config` 1건, `FORM 4` 는 `config` 와 `ready` 2건이다.
- ★ **(라) 아니다.** `FORM 3` 은 스무 번 모두 맞는 값을 찍었고 UB 다. x86-64 에서는 `relaxed` 와 `acquire` 의 읽기, `relaxed` 와 `release` 의 쓰기가 같은 명령이라 값으로 드러나지 않았다. `FORM 4` 의 `-O0` 도 같다. 맞는 값은 근거가 아니다.

### 9. `FORM 1` 만 0 이 아니다 — 연산 넷은 모두 원자적이고 끝난 뒤의 합도 2000 인데, 중간 상태가 수만 \~ 수십만 번 읽혔다

**출력**

```text
===== atm07.cpp — -O2 -latomic · 다섯 번 돌린 total != 2000 의 수 (reads 1000000 · 작은 것부터) =====
g++     FORM 1 : 96717 144833 154506 230918 390150      final total 2000
g++     FORM 2 : 0 0 0 0 0                              final total 2000
g++     FORM 3 : 0 0 0 0 0                              final total 2000
clang++ FORM 1 : 15630 31309 82649 116033 270137        final total 2000
clang++ FORM 2 : 0 0 0 0 0                              final total 2000
clang++ FORM 3 : 0 0 0 0 0                              final total 2000

===== clang++ -O1 -g -fsanitize=thread · FORM 1 =====
warnings 0 · reads 1000000  total != 2000 : 45907  final total 2000 · exit=0
```

**왜 그런가**

- ★ **(가) · (나) `FORM 1` 은 수만 \~ 수십만 번 틀린 합을 읽었다.** `left.fetch_sub` · `right.fetch_add` · `left.load` · `right.load` 는 하나하나 원자적이고 모두 기본값 `seq_cst` 다. 그러나 옮기는 쪽의 두 연산 사이와 읽는 쪽의 두 읽기 사이가 열려 있어, 「왼쪽에서는 뺐고 오른쪽에는 아직 안 더한」 상태가 읽힌다.
- **`final total` 은 2000 이다.** 값을 잃은 것이 아니라 중간이 보인 것이다. 끝난 뒤의 값만 확인하는 테스트는 이것을 잡지 못한다.
- ★ **TSan 은 보고하지 않는다.** 데이터 레이스가 없다.
- ★ **(다) `Pair` 는 trivially copyable 이어야 한다.** `FORM 2` 는 두 수를 값 하나로 묶어 통째로 읽고 통째로 바꾼다 — 읽는 쪽이 보는 것은 언제나 어느 한 순간의 쌍이다. `Pair` 가 커지면 원자적이기는 해도 락이 없지 않게 되고(이 환경에서는 16바이트부터 `is_lock_free` 가 0), 24바이트쯤 되면 라이브러리가 안에서 잠근다 — 뮤텍스를 직접 쓴 것과 같은 일을 하게 된다.
- **(라)** 값들이 서로 상관없으면 원자 변수 여럿(`FORM 1` 의 꼴), 함께 맞아야 하고 작으면 묶은 값 하나(`FORM 2`), 크거나 조건 · 여러 단계가 붙으면 뮤텍스(`FORM 3`)다. 망설여지면 뮤텍스다.

### 10. 잘못된 곳은 셋 — `seen_ = seen_ + 1`(두 연산) · `tokens_` 의 확인 뒤 차감(두 연산) · 평범한 `bool open_`(데이터 레이스). TSan 은 `open_` 하나만 보고하고, `relaxed` 는 문제가 아니다

**출력**

```text
===== rev01.cpp — 꼴마다 스무 번 (경고 0건) =====
g++ -O0     : started early 0 (20/20) · seen 2508 ~ 5353 · allowed 1000 ~ 1004 · tokens -4 ~ 0
g++ -O2     : started early 8 (20/20) · seen 2267 ~ 8000 · allowed 1000 ~ 1004 · tokens -4 ~ 0
clang++ -O0 : started early 0 (20/20) · seen 2356 ~ 4469 · allowed 1000 ~ 1004 · tokens -4 ~ 0
clang++ -O2 : started early 8 (20/20) · seen 2528 ~ 8000 · allowed 1000 ~ 1003 · tokens -3 ~ 0

===== clang++ -O1 -g -fsanitize=thread =====
rev01 (그대로)              : warnings 1 · SUMMARY: ThreadSanitizer: data race … in Limiter::open_gate · started early 8  seen 3028  allowed 1000  tokens 0 · exit=66
open_ 만 atomic<bool> 로    : warnings 0 · started early 0  seen 2653  allowed 1006  tokens -6 · exit=0
셋 다 고침                  : warnings 0 · started early 0  seen 8000  allowed 1000  tokens 0 · exit=0

===== open_ 만 고친 파일 · 스무 번 =====
g++ -O2     : started early 0 (20/20) · seen 2204 ~ 3832 · allowed 1001 ~ 1007 · tokens -7 ~ -1
===== 셋 다 고친 파일 · 스무 번 (두 컴파일러 · -O0 · -O2) =====
started early 0 (20/20) · seen 8000 ~ 8000 · allowed 1000 ~ 1000 · tokens 0 ~ 0
```

**왜 그런가**

- ★ **(가) ① `seen_ = seen_ + 1;`** — `load` 와 `store` 두 연산이다. `seen` 이 8000 에 못 미친다(2000 \~ 5000대). 정의된 동작이고 틀렸다.
- ★ **(가) ② `if (tokens_.load() > 0) { tokens_.fetch_sub(1); …`** — 확인과 차감이 따로다. `allowed` 가 1000 을 넘고 `tokens` 가 음수가 된다. 정의된 동작이고 틀렸다.
- ★ **(가) ③ `bool open_`** — `open_gate()` 가 쓰고 `wait_until_open()` 이 읽는데 평범한 `bool` 이다. 데이터 레이스 — UB 다. `started early` 를 깬다.
- ★ **(나) 달라지는 것은 ③이다.** `-O0` 에서는 스무 번 모두 0 이고 `-O2` 에서는 스무 번 모두 8 이다 — 컴파일러가 `while (!open_) {}` 를 지워 여덟 스레드가 문이 열리기 전에 출발했다. 「`-O0` 으로 돌려 보니 잘 돈다」가 가린 것이다. (`-O2` 에서 `seen` 이 가끔 8000 이 된 것은 스레드들이 만들어지는 대로 하나씩 출발해 덜 겹쳤기 때문이고, 고쳐진 것이 아니다.)
- ★ **(다) TSan 은 ③만 보고한다.** ①과 ②는 모든 접근이 원자적이라 데이터 레이스가 아니다. `open_` 만 `std::atomic<bool>` 로 고치면 TSan 은 0건인데 `seen` 은 2653, `tokens` 는 -6 이었다. 도구가 조용해진 뒤에 남는 둘이 값을 틀리게 하는 쪽이다.
- ★ **(라) 고쳐지는 것이 없다.** ①과 ②의 연산은 이미 기본값 `seq_cst` 다. `allowed_` 의 `fetch_add` 는 연산 하나라 `relaxed` 여도 세는 값은 정확하다 — 이 파일에서 옳게 쓴 줄이다. 순서 인자는 연산 사이의 틈을 막지 않는다.
- **(마)** ① 은 `seen_.fetch_add(1)`(또는 `++seen_`), ② 는 `compare_exchange_weak` 의 반복문, ③ 은 `std::atomic<bool> open_{false};` 다.

**고친 뼈대**

```cpp
bool admit() {
    seen_.fetch_add(1, std::memory_order_relaxed);           // 연산 하나
    int left = tokens_.load();
    while (left > 0) {                                       // 실패하면 left 가 지금 값이 된다
        if (tokens_.compare_exchange_weak(left, left - 1)) {
            allowed_.fetch_add(1, std::memory_order_relaxed);
            return true;
        }
    }
    return false;
}
// …
std::atomic<bool> open_{false};                              // 기다리는 반복문의 몸이 원자 연산이 된다
```

## 실행 검증

**재대조** — 블록은 전부 받은 출력에서 조립했다. 1 · 4 · 7 · 9 · 10번의 표는 스크립트가 칸마다 빌드하고 돌려 모은 요약이다. 1 · 6 · 8번의 기계어는 `-O2 -S` 의 출력에서 해당 명령만 옮겼고 한 줄에 ` · ` 로 이었다. 3번은 빌드 로그의 첫 `error` 한 줄만 실었다. 8 · 10번의 TSan 줄은 프로세스 번호 · 주소 · 경로를 뺐다. 10번 `tokens` 의 범위는 `1000 - allowed` 로 적었다(출력의 두 값이 늘 그 관계였다).

**구현 의존 항목** — 다음은 이 환경에서만 그렇다.

- **어느 타입이 락이 없는가 · `sizeof` 와 `alignof` · `-latomic` 이 필요했던 빌드 · `static assertion failed` 의 문구** — g++ 13.3 · clang++ 18.1 · libstdc++ 13 · x86-64.
- **x86-64 의 기계어(`lock addq` · `xchgq` · `movq`)와 AArch64 의 기계어(`stlr` · `ldar` · `str` · `ldr`)** — 이 컴파일러들이 낸 것이다. AArch64 쪽은 돌리지 않았다.
- **`-O2` 가 평범한 `bool` 을 기다리는 반복문을 지운 것** — UB 의 한 결과다. 다른 컴파일러에서는 끝나지 않는 반복문이 될 수도 있다.
- **5번의 「까닭 없는 실패 0번」 · 7번의 「둘 다 0」 이 나온 횟수** — 이 CPU 의 관찰이다.
- **틀린 값 전부 · 재시도 수 · 걸린 시간** — 실행마다 다르다. 논리 CPU 24개인 PC 의 수다.
- **TSan 의 보고 문구 · 건수 · 종료 코드 66** — 이 버전의 새니타이저.

**구현 의존이 아닌 것** — 원자 연산 하나가 쪼개지지 않는다는 것 · `++` 가 `fetch_add` 이고 대입이 `load` 와 `store` 라는 것 · 기본 순서가 `seq_cst` 라는 것 · `seq_cst` 에서 「둘 다 0」 이 없다는 것 · release 쓰기와 acquire 읽기의 동기화 · 실패한 `compare_exchange` 가 `expected` 를 고친다는 것 · 약한 꼴의 까닭 없는 실패가 허락된다는 것 · `T` 가 trivially copyable 이어야 하고 `std::atomic` 이 복사되지 않는다는 것 · 평범한 객체의 데이터 레이스가 UB 라는 것.

**안 돌려 본 것** — AArch64 의 실행 · `std::atomic_flag` · `wait` / `notify` · `std::atomic<std::shared_ptr<T>>` · `std::atomic_ref` · 성공과 실패의 순서를 따로 준 `compare_exchange` · libc++ · 다른 버전의 컴파일러 · g++ 의 TSan 빌드.

## 실행 환경

이 파일의 출력 · 종료 코드 · 경고의 수는 **g++ (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **Ubuntu clang version 18.1.3 (1ubuntu1)** · libstdc++ 13 · glibc 2.39 · x86-64 Linux 에서 2026-12-31 에 실제로 돌려 얻은 것이다. 기본은 `-std=c++20 -Wall -Wextra -pedantic`, TSan 빌드는 `-std=c++20 -O1 -g -fsanitize=thread`, 셸은 `LC_ALL=C` 다.\
소스는 `atm01.cpp` · `atm02.cpp` · `atm03.cpp` · `atm04.cpp`(AArch64 쪽은 내장 함수로 쓴 `atm04b.cpp`) · `atm05.cpp` · `atm06.cpp` · `atm07.cpp` · `atm08.cpp` · `rev01.cpp` 다. 질문 글에는 질문마다 그 질문이 쓰는 소스를 실었다.\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(N4849 · cppreference · libstdc++ 13.3 의 소스 · GCC 13.3 의 문서)다.
