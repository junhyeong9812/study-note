# c/syntax/54 — 부호 있는 정수 오버플로: 「**넘친 뒤에는 물을 수 없다 — 넘치기 전에 묻는다**」 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. UBSan 이 적는 것은 `add` · `sub` · `mul` · `neg` · `absolute` 다섯 — 나머지 셋은 넘침이 아니다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O0 -fsanitize=undefined s54a.c -o x ; ./x (cc exit=0 · run exit=0) =====
s54a.c:6:34: runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'
s54a.c:7:34: runtime error: signed integer overflow: -2147483648 - 1 cannot be represented in type 'int'
s54a.c:8:34: runtime error: signed integer overflow: 65536 * 65536 cannot be represented in type 'int'
s54a.c:9:32: runtime error: negation of -2147483648 cannot be represented in type 'int'; cast to an unsigned type to negate this value to itself
s54a.c:10:32: runtime error: negation of -2147483648 cannot be represented in type 'int'; cast to an unsigned type to negate this value to itself
add      -2147483648
sub      2147483647
mul      0
neg      -2147483648
abs      -2147483648
bump     -32768
narrow   -2147483648
uadd     0
```

**왜 그런가**

- **표준의 규칙은 연산자를 가리지 않는다** — 식의 결과가 그 타입의 범위에 없으면 UB 다. 덧셈 · 뺄셈 · 곱셈 · 부호 바꾸기(`-INT_MIN` 은 2147483648)가 다 든다. `abs` 는 표준이 「결과를 나타낼 수 없으면 UB」라고 따로 적는다.
- **`bump` — 승격 뒤의 계산은 넘치지 않는다.** `short` 는 `int` 로 승격돼 `32767 + 1 = 32768` 이 `int` 에서 계산된다. 값이 달라지는 자리는 `short` 에 되넣는 변환이고, 그것은 구현 정의다.
- **`narrow` — 변환은 연산이 아니다.** 범위 밖의 값을 부호 있는 타입으로 바꾼 결과는 구현 정의다(GCC 는 2^N 으로 나눈 나머지).
- **`uadd` — 부호 없는 계산은 2^N 으로 나눈 나머지로 정의돼 있다.** `UINT_MAX + 1u` 는 0 이고 이것은 보장이다.
- 보통 빌드(gcc `-O0` · `-O2`)는 아래 여덟 줄만 찍고 0 으로 끝난다 — 넘쳤다는 표시가 어디에도 없다.

### 2. gcc `-O0` 은 136(`SIGFPE`)으로 죽고 gcc `-O2` 는 2147483647 을 찍고 0 으로 끝난다 — 표준은 둘 다 UB 라고 하고, 검사는 둘이다

**출력**

```text
===== INT_MIN / -1 과 INT_MIN % -1 — 컴파일러 2 × 플래그 4 (s54b.c) =====
cc    | flags                    | ./x  (INT_MIN / -1)        | ./x 1  (INT_MIN % -1)
gcc   | -O0                      | exit=136                   | exit=136
gcc   | -O2                      | 값 2147483647 · exit=0      | 값 0 · exit=0
gcc   | -O2 -fwrapv              | 값 -2147483648 · exit=0     | 값 0 · exit=0
gcc   | -O0 -fsanitize=undefined | UBSan 보고 · exit=136        | UBSan 보고 · exit=136
clang | -O0                      | exit=136                   | exit=136
clang | -O2                      | 값 -2147483648 · exit=0     | (실행마다 다른 값) · exit=0
clang | -O2 -fwrapv              | 값 -2147483648 · exit=0     | (실행마다 다른 값) · exit=0
clang | -O0 -fsanitize=undefined | UBSan 보고 · exit=1          | UBSan 보고 · exit=1
```

**왜 그런가**

- **몫 2147483648 을 `int` 가 나타낼 수 없다.** 표준은 몫을 나타낼 수 없으면 `a/b` 와 `a%b` 둘 다 UB 라고 적는다. 나머지가 수학적으로 0 이어도 `INT_MIN % -1` 은 UB 다.
- **UB 라서 끝나는 모양이 빌드마다 다르다.** `-O0` 은 두 컴파일러 모두 136, gcc `-O2` 는 2147483647, clang `-O2` 는 -2147483648. 어느 것도 약속이 아니다.
- **검사는 둘** — `b == 0`, 그리고 `a == INT_MIN && b == -1`.

### 3. `-O0` 은 둘 다 -1, `-O2` 는 `after` 만 -2147483559 — 컴파일러는 「넘치지 않았다」고 가정한다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O0 s54d.c -o x ; ./x (cc exit=0 · run exit=0) =====
after  = -1
before = -1
```

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 s54d.c -o x ; ./x (cc exit=0 · run exit=0) =====
after  = -2147483559
before = -1
```

```text
===== clang -std=c17 -Wall -Wextra -pedantic -O2 -c s54d.c -o d.o && objdump -d --no-show-raw-insn -M intel d.o | awk '/<after>:/,/ret/' | expand (exit=0) =====
0000000000000000 <after>:
   0:   lea    eax,[rdi+rsi*1]
   3:   ret
```

**왜 그런가**

- **`after` 는 더한 뒤에 묻는다.** `a + b` 가 넘쳤다면 그 순간 이미 UB 다. 컴파일러는 UB 가 없는 실행만 맞게 옮기면 되므로 「`b > 0` 이면 `sum` 은 `a` 보다 크다」고 놓을 수 있고, 그러면 `sum < a` 는 거짓이다. clang `-O2` 의 `after` 에는 비교가 없다.
- **`before` 는 더하기 전에 묻는다.** `INT_MAX - b`(`b > 0`)는 넘치지 않는 식이라 지울 근거가 없다. 어느 빌드에서도 -1 이다.
- `-O0` 에서 `after` 가 -1 을 낸 것은 이 판이 랩어라운드한 값을 그대로 비교했기 때문이다. 그 결과를 믿고 쓴 검사가 `-O2` 에서 사라졌다.

### 4. `b > 0` 이면 `a > INT_MAX - b`, 아니면 `a < INT_MIN - b` — 묻는 식 자신이 넘치지 않아야 한다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O0 -fsanitize=undefined -fno-sanitize-recover=all s54c.c -o x ; ./x (cc exit=0 · run exit=0) =====
add  2147483647           1 | no
add  2147483647          -1 | ok
add -2147483648          -1 | no
add -2147483648  2147483647 | ok
sub -2147483648           1 | no
sub  2147483647          -1 | no
sub           0 -2147483648 | no
sub          -1 -2147483648 | ok
mul       46340       46340 | ok
mul       46341       46341 | no
mul -2147483648          -1 | no
mul          -1 -2147483648 | no
mul -2147483648           1 | ok
div -2147483648          -1 | no
div -2147483648           0 | no
div  2147483647          -1 | ok
```

```text
===== 사전 검사 식 대조 — add_ok · sub_ok · mul_ok 를 __builtin_*_overflow 와 (gcc -O1 -fsanitize=undefined -fno-sanitize-recover=all · exit=0) =====
checked 60000867  mismatch 0
```

**왜 그런가**

- **`a + b > INT_MAX` 는 왼쪽이 먼저 넘친다.** 검사하려던 UB 를 검사식이 일으킨다(3번의 `after` 와 같은 꼴이다).
- **`b` 를 오른쪽으로 넘긴다.** `b > 0` 일 때 `INT_MAX - b` 는 범위 안이다. `b` 가 음수면 `INT_MAX - b` 가 `INT_MAX` 보다 커져 넘치므로 그때는 아래쪽 끝과 견준다 — `a < INT_MIN - b`.
- **곱셈은 나눗셈으로 묻는다** — `a <= INT_MAX / b`. 부호 조합이 넷이라 가지가 넷이고, 가지마다 `INT_MIN / -1` 이 생기지 않는 쪽으로 나눈다.
- 정리 글의 함수 셋은 경계값 289 쌍과 난수 2천만 쌍에서 `__builtin_*_overflow` 와 어긋난 답이 0 건이었다(위 둘째 블록 — 연산 셋을 곱해 60000867 번).

### 5. `late = 0` · `early = 4294967296` — 캐스트는 연산자 앞의 피연산자에 붙어야 한다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 s54e.c -o x ; ./x (cc exit=0 · run exit=0) =====
late  = 0
early = 4294967296
sizeof(int)=4 sizeof(long)=8 sizeof(long long)=8
```

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O0 -fsanitize=undefined s54e.c -o x ; ./x (cc exit=0 · run exit=0) =====
s54e.c:4:59: runtime error: signed integer overflow: 65536 * 65536 cannot be represented in type 'int'
late  = 0
early = 4294967296
sizeof(int)=4 sizeof(long)=8 sizeof(long long)=8
```

**왜 그런가**

- **`(long long)(a * b)`** 는 `int` 곱셈이 먼저 일어난다. 이미 넘친 값을 넓힐 뿐이고 UBSan 이 그 줄을 짚는다.
- **`(long long)a * b`** 는 `a` 를 먼저 넓히고, 통상 산술 변환이 `b` 도 `long long` 으로 올린다. 곱셈이 64비트에서 일어난다.
- **한계 둘** — 가장 넓은 타입끼리는 빌릴 타입이 없다. 넓은 결과를 좁은 타입에 되넣으려면 범위 검사가 한 번 더 든다.

### 6. 둘 다 `true`(1) — 저장된 값은 -5536 과 4294967295 이고, 넘쳤는지는 결과의 타입이 정한다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 -fsanitize=undefined -fno-sanitize-recover=all s54f.c -o x ; ./x (cc exit=0 · run exit=0) =====
add int   <- INT_MAX + 1      | 1 | -2147483648
add int   <- INT_MAX-1 + 1    | 0 | 2147483647
mul int   <- 65536 * 65536    | 1 | 0
sub int   <- INT_MIN - 1      | 1 | 2147483647
add short <- 30000 + 30000    | 1 | -5536
add uint  <- 1 + (-2)         | 1 | 4294967295
add int   <- UINT_MAX + 1LL   | 1 | 0
```

**왜 그런가**

- **계산은 무한 정밀도에서 한다**(GCC 문서). `30000 + 30000 = 60000` 은 수학적으로 맞게 나오고, 그것이 `short` 에 들어가지 않으므로 `true` 다. `1 + (-2) = -1` 은 `unsigned` 에 없으므로 `true` 다.
- **넘쳤는지는 셋째 인자가 가리키는 타입이 정한다.** 피연산자의 타입은 값을 읽는 데만 쓰인다. 마지막 줄(`UINT_MAX + 1LL` 을 `int` 로)처럼 타입이 섞여도 된다.
- **`true` 일 때 저장된 값은 그 타입의 폭으로 랩어라운드한 값**이다. 쓰지 않는다.

### 7. gcc 13.3 은 헤더가 없어 컴파일 에러, clang 18.1 은 된다 — `true` 면 랩어라운드한 값이 들어 있고, 나눗셈은 없다

**출력**

```text
===== gcc -std=c2x -Wall -Wextra -pedantic s54g.c -o x ; ./x (cc exit=1 · run exit=-) =====
s54g.c:3:10: fatal error: stdckdint.h: No such file or directory
    3 | #include <stdckdint.h>
      |          ^~~~~~~~~~~~~
compilation terminated.
```

```text
===== clang -std=c2x -Wall -Wextra -pedantic s54g.c -o x ; ./x (cc exit=0 · run exit=0) =====
ckd_add 1 -2147483648
ckd_mul 0 2147395600
__STDC_VERSION_STDCKDINT_H__ = 202311L
```

**왜 그런가**

- **`<stdckdint.h>` 는 C23 이 더한 헤더다.** GCC 는 14 판의 변경 목록에 이 헤더를 적었고, 이 판의 13.3 에는 없다. `-std=c2x` 는 언어의 판을 고를 뿐 없는 헤더를 만들어 주지 않는다.
- **표준의 반환값 문단** — `false` 면 `*result` 가 수학적 결과를 그대로 담고, `true` 면 `*result` 의 폭으로 랩어라운드한 값을 담는다.
- **매크로는 셋** — `ckd_add` · `ckd_sub` · `ckd_mul`. 나눗셈과 나머지는 없으므로 2번의 두 조건은 손으로 쓴다.

### 8. ① `end` 까지 · 0 ② `end` 까지 · 0 ③ `start` 뒤에 죽음 · 134 ④ 보고 한 줄 뒤 `end` 까지 · 0 — 합계가 맞는 빌드는 없다

**출력**

```text
===== total(50000, 50000) - 컴파일러 2 x 플래그 7 (s54h.c, 모두 -O2) =====
cc    | flags                                                        | run exit | stdout / stderr
gcc   | (none)                                                       | 0        | start / total = -1794967296 / end
gcc   | -fwrapv                                                      | 0        | start / total = -1794967296 / end
gcc   | -ftrapv                                                      | 134      | start
gcc   | -fsanitize=signed-integer-overflow                           | 0        | start / [runtime error] / total = -1794967296 / end
gcc   | -fsanitize=signed-integer-overflow -fno-sanitize-recover=all | 1        | start / [runtime error]
gcc   | -fsanitize=signed-integer-overflow -fsanitize-trap=all       | 132      | start
gcc   | -fwrapv -fsanitize=signed-integer-overflow                   | 0        | start / total = -1794967296 / end
clang | (none)                                                       | 0        | start / total = -1794967296 / end
clang | -fwrapv                                                      | 0        | start / total = -1794967296 / end
clang | -ftrapv                                                      | 132      | start
clang | -fsanitize=signed-integer-overflow                           | 0        | start / [runtime error] / total = -1794967296 / end
clang | -fsanitize=signed-integer-overflow -fno-sanitize-recover=all | 1        | start / [runtime error]
clang | -fsanitize=signed-integer-overflow -fsanitize-trap=all       | 132      | start
clang | -fwrapv -fsanitize=signed-integer-overflow                   | 0        | start / total = -1794967296 / end
```

**왜 그런가**

- **플래그 없음과 `-fwrapv` 는 같은 틀린 합계(-1794967296)를 찍는다.** `-fwrapv` 는 그 값을 「정의된 결과」로 만들 뿐 맞는 합계(2500000000)로 만들지 않는다.
- **`-ftrapv` 는 넘치는 곱셈에서 멈춘다.** 이 판의 gcc 는 134(`SIGABRT`)였다. 어느 줄인지는 말하지 않는다.
- **UBSan 은 줄을 적고 기본으로는 계속 간다.** 종료 코드가 0 이라 출력을 읽지 않으면 놓친다. `-fno-sanitize-recover=all` 을 더하면 1 로 끝난다.
- 맞는 합계는 플래그가 아니라 코드를 고쳐야 나온다(10번).

### 9. ① 표준이 정한 동작 ② 구현 정의 ③ UB ④ UB ⑤ 구현 정의

**왜 그런가**

- **①** 부호 없는 계산은 2^N 으로 나눈 나머지 — 어느 구현에서도 0 이다.
- **②** 범위 밖의 값을 부호 있는 타입으로 바꾼 결과는 구현 정의다(또는 구현 정의 신호). GCC 는 2^N 으로 나눈 나머지라고 문서에 적었고 이 판에서 -2147483648 이었다.
- **③** 식의 결과가 `int` 의 범위 밖이다.
- **④** 몫 `INT_MIN / -1` 을 나타낼 수 없으므로 `/` 와 `%` 둘 다 UB 다. 나머지가 0 이라는 것은 도움이 되지 않는다.
- **⑤** `s + 1` 은 `int` 에서 32768 로 계산되고(넘침 아님), `short` 로 되넣는 변환이 ②와 같은 규칙이다. 이 판에서 -32768 이었다.

### 10. 검사가 넘친 뒤에 있다 — 고치는 길 셋은 「식의 길이 · 넓은 타입 · 컴파일러」를 각각 요구하고, `-fwrapv` 는 틀린 합계를 그대로 둔다

**왜 그런가**

- **틀린 까닭 둘.** `price * count` 가 넘치면 이미 UB 라서 그 뒤의 `total < 0` 은 지워질 수 있다(3번). 지워지지 않더라도 랩어라운드한 값이 늘 음수인 것은 아니다 — `65536 * 65536` 은 0 이 됐다(1번의 `mul`).
- **사전 검사 식** — 표준 C 만으로 되고 어느 컴파일러에서나 같다. 대신 부호 조합마다 가지를 써야 해서 길고 틀리기 쉽다(4번).
- **넓은 타입** — `(long long)price * count` 로 계산하고 `INT_MAX` 와 견준다. 짧지만 더 넓은 타입이 있어야 하고, 캐스트의 자리를 틀리면 소용없다(5번).
- **내장 함수 · `ckd_mul`** — 한 줄이고 타입이 섞여도 된다. 대신 gcc · clang 이거나 `<stdckdint.h>` 가 있는 판이어야 한다(6번 · 7번).
- **`-fwrapv`** 는 UB 를 없애 검사가 지워지지 않게 할 뿐, 랩어라운드한 값이 음수가 아닐 때(0 이나 양수)를 여전히 놓치고 그 플래그 없이 빌드하면 다시 UB 다(8번).

## 실행 검증

**재대조** — 블록은 전부 받은 출력 파일에서 조립했다. 2번의 격자에서 실행마다 달라지는 두 칸(clang `-O2` 의 나머지)만 `(실행마다 다른 값)` 으로 바꿔 적었다. 그 밖의 블록은 두 번 돌려 같았다.

**구현 의존 항목** — 다음은 이 환경에서만 그렇다.

- **2번의 값과 종료 코드 전부** · **3번의 `-O0` 결과와 기계어** · **8번의 134 와 132** — UB 의 결과이거나 컴파일러가 고른 구현이다.
- **7번** — gcc 13.3 에 헤더가 없다는 것. 14 판 이상은 돌려 보지 못했다.
- **9번 ② · ⑤ 의 값** — 구현 정의.

**구현 의존이 아닌 것** — 4번의 식 · 5번의 캐스트 규칙 · `ckd_add` 의 반환값 규칙. 어느 C 구현에서도 같다(`ckd_add` 는 C23 헤더가 있는 구현에서). 1번의 분류(다섯은 UB, 셋은 아님)는 타입의 폭이 이 판과 같은 구현에서 같다 — `bump` 가 넘침이 아닌 것은 `int` 가 `short` 보다 넓기 때문이고, `65536 * 65536` 이 넘치는 것은 `int` 가 32비트이기 때문이다.

**안 돌려 본 것** — `long` · `long long` 용 사전 검사 식 · gcc 14 이상의 `<stdckdint.h>` · `-fwrapv-pointer` · 32비트 대상. 정리 글 「문법」 절의 형태 조각 셋은 따로 컴파일하지 않았다.

## 실행 환경

이 파일의 출력 · 진단 · 기계어는 **gcc (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **clang 18.1.3** · **glibc 2.39** · x86-64 Linux 에서 실제로 돌려 얻은 것이다. 기본은 `-std=c17 -Wall -Wextra -pedantic`, 셸은 `LC_ALL=C` · `ulimit -c 0`.\
소스는 `s54a.c` · `s54b.c` · `s54c.c`(정리 글 (4)의 네 함수와 표를 찍는 `main`) · `s54d.c` \~ `s54h.c` 이고 전체는 질문 글에 있다(`s54c.c` 의 함수는 정리 글에).\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(N3220 · GCC 13.3 문서 · GCC 14 변경 목록 · Clang 18.1 문서)다.
