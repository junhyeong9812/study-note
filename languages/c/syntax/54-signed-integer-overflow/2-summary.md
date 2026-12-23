# c/syntax/54 — 부호 있는 정수 오버플로: 「**넘친 뒤에는 물을 수 없다 — 넘치기 전에 묻는다**」 — 정리 (힌트)

이 주제는 [03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/)가 남긴 자리에서 시작한다. 그쪽은 `INT_MAX + 1` 이 미정의 동작(UB — 표준이 아무 요구도 하지 않는 동작)이고 부호 없는 정수는 2^N 으로 나눈 나머지로 정의된다는 것까지 보이고 「근본 해법은 넘치기 전에 검사하는 것」이라는 한 줄로 끝났다. 여기서는 그 한 줄을 푼다 — 어느 연산이 넘치는지, 넘치기 전에 묻는 식을 어떻게 쓰는지, 컴파일러와 C23 이 대신 물어 주는 도구가 무엇인지다. 뒤로는 목록의 55번(엄격한 앨리어싱)부터 58번(UB 를 잡는 도구)까지가 같은 축(미정의 동작)을 이어 간다. 소스의 전체는 질문 글에 있고 여기는 필요한 줄만 싣는다.

핵심 확인 방법은 넷째 — **UBSan 을 켠 실행**이다. 넘친 연산은 보통 빌드에서 그럴듯한 값을 내고 조용히 끝나기 때문에, 「넘쳤다」는 사실은 이 도구가 적어 주는 줄로만 보인다.

## 이 주제가 쓰는 확인 방법

| 확인 방법 | 이 주제에서 | 상태 |
|---|---|---|
| ① 컴파일 진단 | 상수식의 넘침 경고(`-Woverflow`) · `<stdckdint.h>` 가 없다는 에러 | 씀 |
| ② 실행 출력 | 최적화 수준 · 컴파일러에 따라 값과 종료 코드가 갈리는 격자 | 씀 |
| ③ 기계어(`objdump -d`) | 더한 뒤에 묻는 검사가 사라진 함수 | 씀 |
| ★ ④ sanitizer(UBSan) | **핵심** — 어느 식이 넘쳤는지 값과 타입까지 적어 준다 | 씀 |
| 시간 측정 | — | 해당 없음 — 검사의 비용은 재지 않았다 |

## 이 판

```text
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0
Ubuntu clang version 18.1.3 (1ubuntu1)
ldd (Ubuntu GLIBC 2.39-0ubuntu8.13) 2.39
x86_64 · sizeof(int)=4 sizeof(long)=8 sizeof(long long)=8
```

`int` 가 32비트이므로 `INT_MAX` 는 2147483647, `INT_MIN` 은 -2147483648 이다. 아래의 수는 전부 이 폭을 전제로 한다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

실행마다 달라지는 것은 둘이다 — clang `-O2` 의 `INT_MIN % -1` 값((2))과 clang `-O2` 의 `abs(INT_MIN)` 값((1)). 같은 바이너리를 세 번 돌려 세 번 다른 수가 나왔고, 격자에는 `(실행마다 다른 값)` 으로 적었다. 그 밖의 값 · 종료 코드 · UBSan 의 줄 · 진단은 같은 판 · 같은 플래그면 같다.

## 한눈에 — 쉽게 말하면

**부호 있는 정수의 계산은 「눈금이 끝까지만 있는 저울」이다.**

- **눈금을 넘는 무게를 올리면 저울이 무엇을 가리킬지 제조사는 약속하지 않았다.** 바늘이 한 바퀴 돌아 작은 수를 가리킬 수도 있고, 멈출 수도 있고, 아무 수나 가리킬 수도 있다. → **부호 있는 오버플로는 UB**
- **올려 본 뒤 바늘을 보고 「넘쳤나」를 판단하면 늦다.** 약속이 없는 바늘은 믿을 수 없다. → **더한 뒤의 검사는 지워질 수 있다**
- **올리기 전에 「남은 눈금이 이 무게보다 큰가」를 묻는다.** 남은 눈금을 재는 일은 눈금 안에서 끝난다. → **`a > INT_MAX - b`**
- **더 큰 저울을 빌리거나, 넘치면 알려 주는 저울을 쓴다.** → **`long long` · `__builtin_add_overflow` · C23 `ckd_add`**

> **오버플로(overflow)** — 연산의 수학적 결과가 그 식의 타입이 나타낼 수 있는 범위 밖에 있는 것.\
> 예: `int` 에서 `2147483647 + 1`.

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 세 질문을 둔다.

1. **어느 연산이 넘치고 어느 것은 넘침이 아닌가** — 덧셈 말고 무엇이 더 있고, 좁은 타입 · 변환 · 부호 없는 계산은 왜 다른 칸인가.
2. ★ **넘치기 전에 묻는 식은 어떻게 쓰나** — 더한 뒤에 묻는 식은 왜 안 되나.
3. **대신 물어 주는 도구는 무엇이고 각각 무엇을 내주나** — 넓은 타입 · 내장 함수 · C23 `<stdckdint.h>` · 컴파일 플래그.

## 동작 방식

### (1) 어느 연산이 넘치나 — 여덟 식 가운데 다섯

**언제 쓰나** — 코드에서 「여기가 넘칠 수 있나」를 짚을 때. 덧셈만 보면 절반을 놓친다.

```c
int add(int a, int b) { return a + b; }
int sub(int a, int b) { return a - b; }
int mul(int a, int b) { return a * b; }
int neg(int a)        { return -a; }
int absolute(int a)   { return abs(a); }
short bump(short s)   { s++; return s; }
int narrow(long v)    { return (int)v; }
unsigned uadd(unsigned a, unsigned b) { return a + b; }
```

`main` 은 `add(INT_MAX, 1)` · `sub(INT_MIN, 1)` · `mul(65536, 65536)` · `neg(INT_MIN)` · `absolute(INT_MIN)` · `bump(SHRT_MAX)` · `narrow(2147483648L)` · `uadd(UINT_MAX, 1u)` 를 차례로 찍는다(위는 파일의 6 ~ 13 줄).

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

- **UBSan 이 적은 줄은 다섯 — `add` · `sub` · `mul` · `neg` · `abs`.** 표준의 규칙은 연산자를 가리지 않는다. 식을 계산한 결과가 「수학적으로 정의되지 않거나 그 타입이 나타낼 수 있는 범위에 없으면」 UB 다. `-INT_MIN` 은 2147483648 이라 `int` 에 없고, `abs` 도 표준이 「결과를 나타낼 수 없으면 UB」라고 따로 적는다.
- **`bump` 는 넘침이 아니다.** `short` 는 계산 전에 `int` 로 승격되므로([03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/)) `32767 + 1` 은 `int` 에서 32768 로 멀쩡히 계산된다. 달라지는 자리는 그 값을 `short` 에 되넣는 **변환**이다.
- **`narrow` 도 넘침이 아니다.** 범위 밖의 값을 부호 있는 타입으로 바꾸는 변환은 UB 가 아니라 **구현 정의**다(결과가 구현 정의이거나 구현 정의 신호가 난다). GCC 는 2^N 으로 나눈 나머지로 줄이고 신호를 내지 않는다고 문서에 적었다.
- **`uadd` 는 정의된 동작이다.** 부호 없는 계산은 2^N 으로 나눈 나머지로 정의돼 있어 넘침이 생길 수 없다고 표준이 적는다. UBSan 은 조용하다. clang 의 `-fsanitize=integer` 를 더하면 `bump` · `uadd` 에도 줄이 나온다. clang 문서는 부호 없는 넘침을 두고 UB 는 아니지만 「often unintentional」이라 검사를 따로 둔다고 적는다.
- **보통 빌드는 여덟 줄을 조용히 찍고 0 으로 끝난다.** gcc `-O0` 과 `-O2` 의 출력은 위 블록의 아래 여덟 줄과 같았다. clang `-O2` 는 `abs` 줄만 달랐고 그 값은 실행마다 바뀌었다.

### (2) `INT_MIN / -1` — 나눗셈도 넘친다

**언제 쓰나** — 나누는 수가 입력에서 올 때. 0 만 막고 끝내기 쉬운 자리다.

```c
int quot(int a, int b) { return a / b; }
int rem(int a, int b)  { return a % b; }
```

`main` 은 인자 없이 돌리면 `quot(INT_MIN, -argc)` 를, 인자를 하나 주면 `rem(INT_MIN, -1)` 을 찍는다. 그 앞에 버퍼 없는 stdout 으로 `start` 를 찍는다.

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

- **몫 2147483648 은 `int` 에 없다.** 표준은 몫 `a/b` 를 나타낼 수 없으면 `a/b` 와 `a%b` **둘 다** UB 라고 적는다. 나머지는 수학적으로 0 인데도 같이 UB 가 된다.
- **같은 식이 네 가지로 끝났다.** `-O0` 은 두 컴파일러 모두 종료 코드 136(128 + 8, `SIGFPE`)으로 죽었다. gcc `-O2` 는 2147483647 을, clang `-O2` 는 -2147483648 을 찍고 정상 종료했다. clang `-O2` 의 나머지는 실행마다 다른 수였다.
- **「0 으로 나누기만 막으면 된다」가 틀린 자리다.** 검사는 둘이다 — `b == 0`, 그리고 `a == INT_MIN && b == -1`.

### (3) 더한 뒤에 묻는 검사는 지워진다

**언제 쓰나** — 코드 리뷰에서 `sum < a` 꼴의 넘침 검사를 만났을 때.

```c
int after(int a, int b) {              /* 더한 뒤에 본다 */
    int sum = a + b;
    if (b > 0 && sum < a) return -1;
    return sum;
}
int before(int a, int b) {             /* 더하기 전에 본다 */
    if (b > 0 && a > INT_MAX - b) return -1;
    if (b < 0 && a < INT_MIN - b) return -1;
    return a + b;
}
```

`main` 은 `a = INT_MAX - 10`(= 2147483637) 으로 `after(a, 100)` 과 `before(a, 100)` 을 찍는다. `a` 는 `argc` 에서 만들어 컴파일러가 상수로 알 수 없다.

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

- **`-O0` 에서는 두 컴파일러 모두 두 함수가 같은 답(-1)을 냈고, `-O2` 에서는 `after` 만 -2147483559 를 돌려줬다.** clang `-O2` 의 출력도 위와 같았다.
- **clang `-O2` 의 `after` 는 명령 둘이다 — 더하고 돌아간다.** 소스의 `if` 가 기계어에 없다. gcc `-O2` 는 떼어 놓은 `after` 에는 비교를 남겼지만, 위 출력처럼 `main` 에서 부른 결과는 clang 과 같았다. `a + b` 가 넘치면 이미 UB 이므로 컴파일러는 「넘치지 않았다」고 놓고 `b > 0 && sum < a` 를 거짓으로 접는다. 이 추론의 설명과 다른 예는 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)의 「컴파일러는 "UB는 없다"로 추론한다」 절이 정본이다.
- **`before` 는 어느 빌드에서도 -1 이다.** 검사하는 식 `INT_MAX - b` 가 넘치지 않기 때문에 컴파일러가 지울 근거가 없다.
- **UBSan 은 `after` 의 덧셈을 짚는다** — gcc `-O0 -fsanitize=undefined` 의 첫 줄이 `s54d.c:6:9: runtime error: signed integer overflow: 2147483637 + 100 cannot be represented in type 'int'` 였다. 검사 코드가 있어도 넘침은 이미 일어난 뒤다.

### (4) 넘치기 전에 묻는 식 — 덧셈 · 뺄셈 · 곱셈 · 나눗셈

**언제 쓰나** — 표준 C 만으로(C99 에서도) 넘침을 막아야 할 때. 이 편의 본체다.

```c
bool add_ok(int a, int b) {
    if (b > 0) return a <= INT_MAX - b;
    return a >= INT_MIN - b;
}
bool sub_ok(int a, int b) {
    if (b > 0) return a >= INT_MIN + b;
    return a <= INT_MAX + b;
}
bool mul_ok(int a, int b) {
    if (a == 0 || b == 0) return true;
    if (a > 0) return b > 0 ? a <= INT_MAX / b : b >= INT_MIN / a;
    return b > 0 ? a >= INT_MIN / b : b >= INT_MAX / a;
}
bool div_ok(int a, int b) { return b != 0 && !(a == INT_MIN && b == -1); }
```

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

- **원리는 하나다 — 넘치는지를 묻는 식 자신은 넘치지 않게 쓴다.** `a + b > INT_MAX` 는 왼쪽이 먼저 넘치므로 쓸 수 없다. `b` 를 오른쪽으로 넘기면 `a > INT_MAX - b` 가 되고, `b > 0` 일 때 `INT_MAX - b` 는 범위 안에 있다.
- **부호에 따라 식이 갈린다.** `b` 가 음수면 `INT_MAX - b` 가 넘치므로 그때는 아래쪽 끝 `INT_MIN - b` 와 견준다. 뺄셈은 덧셈의 거울이다.
- **곱셈은 나눗셈으로 묻는다.** `a * b <= INT_MAX` 대신 `a <= INT_MAX / b` 다. 부호 조합이 넷이라 가지도 넷이다. 표에서 46340 × 46340(= 2147395600)은 `ok`, 46341 × 46341(= 2147488281)은 `no` 다.
- **`mul_ok` 안의 나눗셈은 (2)의 함정을 밟지 않는다.** `INT_MIN / a` 는 `a > 0` 인 가지에서만, `INT_MAX / a` 는 `a < 0` 인 가지에서만 계산한다. `INT_MIN / -1` 이 생길 자리가 없다.
- **식이 길어 틀리기 쉽다는 것이 비용이다** — 쓸 수 있으면 (6)의 도구가 낫다. 이 판은 `-fsanitize=undefined -fno-sanitize-recover=all` 로 돌려 종료 코드 0 이었다. 검사 함수 안에서 넘침이 한 번도 없었다는 뜻이다. 같은 세 함수를 경계값 289 쌍과 난수 2천만 쌍에 대해 `__builtin_*_overflow` 의 답과 견줬을 때도 어긋난 것이 0 건이었다.

### (5) 더 넓은 타입으로 계산한다 — 캐스트의 자리

**언제 쓰나** — 결과가 들어갈 더 넓은 타입이 있을 때(`int` 둘의 곱을 `long long` 으로).

```c
long long wide_late(int a, int b)  { return (long long)(a * b); }
long long wide_early(int a, int b) { return (long long)a * b; }
```

`main` 은 두 함수를 `(65536, 65536)` 으로 부른다. 수학적 답은 4294967296 이다.

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 s54e.c -o x ; ./x (cc exit=0 · run exit=0) =====
late  = 0
early = 4294967296
sizeof(int)=4 sizeof(long)=8 sizeof(long long)=8
```

- **`(long long)(a * b)` 는 늦다.** 괄호 안의 곱셈이 `int` 에서 먼저 일어나고 이미 넘친 값이 넓어질 뿐이다. UBSan 은 이 줄에 `signed integer overflow: 65536 * 65536 cannot be represented in type 'int'` 를 적었다.
- **`(long long)a * b` 는 피연산자를 먼저 넓힌다.** 통상 산술 변환이 `b` 도 `long long` 으로 올리므로 곱셈이 64비트에서 일어난다.
- **한계가 둘이다.** 가장 넓은 타입끼리의 계산에는 빌릴 타입이 없다. 그리고 넓은 결과를 다시 `int` 에 넣으려면 범위 검사가 한 번 더 필요하다. `long long` 이 `int` 보다 넓다는 것도 이 판의 사실이지 모든 구현의 보장은 아니다.

### (6) 컴파일러에게 맡긴다 — `__builtin_*_overflow` 와 C23 `ckd_add`

**언제 쓰나** — gcc · clang 만 쓰는 코드이거나 C23 헤더가 있는 환경일 때. (4)의 식을 손으로 쓰지 않아도 된다.

```c
    o = __builtin_add_overflow(INT_MAX, 1, &r);     printf("add int   <- INT_MAX + 1      | %d | %d\n", o, r);
    o = __builtin_add_overflow(INT_MAX - 1, 1, &r); printf("add int   <- INT_MAX-1 + 1    | %d | %d\n", o, r);
    o = __builtin_mul_overflow(65536, 65536, &r);   printf("mul int   <- 65536 * 65536    | %d | %d\n", o, r);
    o = __builtin_sub_overflow(INT_MIN, 1, &r);     printf("sub int   <- INT_MIN - 1      | %d | %d\n", o, r);
    o = __builtin_add_overflow(30000, 30000, &s);   printf("add short <- 30000 + 30000    | %d | %d\n", o, s);
    o = __builtin_add_overflow(1, -2, &u);          printf("add uint  <- 1 + (-2)         | %d | %u\n", o, u);
    o = __builtin_add_overflow(UINT_MAX, 1LL, &r);  printf("add int   <- UINT_MAX + 1LL   | %d | %d\n", o, r);
```

`r` 은 `int`, `s` 는 `short`, `u` 는 `unsigned` 다. 출력의 둘째 칸이 돌려받은 값, 셋째 칸이 저장된 값이다.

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

- **돌려주는 값은 「넘쳤나」이고, 결과는 포인터로 받는다.** GCC 문서는 두 피연산자를 무한 정밀도의 부호 있는 타입으로 올려 계산하고, 그 결과를 셋째 인자가 가리키는 타입으로 바꿔 저장하며, 저장한 값이 무한 정밀도의 결과와 다르면 `true` 를 돌려준다고 적는다. 그래서 「모든 인자 값에 대해 완전히 정의된 동작」이다 — 이 판도 UBSan 을 켠 채 종료 코드 0 이었다.
- **넘쳤는지는 결과 타입이 정한다.** `30000 + 30000` 은 `int` 로는 멀쩡하지만 결과를 `short` 로 받으면 `true` 다. `1 + (-2)` 를 `unsigned` 로 받아도 `true` 다(-1 은 `unsigned` 에 없다). 타입이 섞인 계산을 한 번에 검사할 수 있다.
- **`true` 일 때 저장된 값은 랩어라운드한 값이다**(-2147483648 · 0 · -5536). 쓰지 말라는 뜻으로 읽는다.

```c
    int r;
    bool o = ckd_add(&r, INT_MAX, 1);
    printf("ckd_add %d %d\n", o, r);
    o = ckd_mul(&r, 46340, 46340);
    printf("ckd_mul %d %d\n", o, r);
    printf("__STDC_VERSION_STDCKDINT_H__ = %ldL\n", (long)__STDC_VERSION_STDCKDINT_H__);
```

```text
===== gcc -std=c2x -Wall -Wextra -pedantic s54g.c -o x ; ./x (cc exit=1 · run exit=-) =====
s54g.c:3:10: fatal error: stdckdint.h: No such file or directory
    3 | #include <stdckdint.h>
      |          ^~~~~~~~~~~~~
compilation terminated.
```

- **C23 이 같은 일을 표준 매크로로 만들었다 — `<stdckdint.h>` 의 `ckd_add` · `ckd_sub` · `ckd_mul`.** 표준 문장은 내장 함수와 같은 모양이다. 두 피연산자를 범위가 무한한 부호 있는 정수처럼 계산해 `*result` 의 타입으로 바꾸고, `false` 면 저장된 값이 수학적 결과와 같고, `true` 면 `*result` 의 폭으로 랩어라운드한 값이 들어 있다.
- **이 판의 gcc 13.3 에는 그 헤더가 없다.** GCC 는 14 판의 변경 목록에 「The `<stdckdint.h>` header for checked integer arithmetic」을 적었다. clang 18.1 은 `-std=c2x` 에서 컴파일됐고 `ckd_add 1 -2147483648` · `ckd_mul 0 2147395600` · `__STDC_VERSION_STDCKDINT_H__ = 202311L` 을 찍었다. 표준에 있다는 것과 지금 쓰는 도구에 있다는 것은 따로 확인할 일이다.
- **나눗셈은 없다.** `ckd_div` 는 표준에 없으므로 (2)의 두 조건은 손으로 쓴다.

### (7) 플래그 셋 — `-fwrapv` · `-ftrapv` · `-fsanitize=signed-integer-overflow`

**언제 쓰나** — 코드를 고치기 전에 넘침을 찾거나, 고칠 수 없는 코드의 동작을 한쪽으로 묶어 둘 때.

```c
int total(int price, int count) { return price * count; }
```

`main` 은 `start` 를 찍고 `total(50000 * argc, 50000)` 을 찍은 뒤 `end` 를 찍는다. 격자의 `[runtime error]` 는 UBSan 의 줄 `s54h.c:5:48: runtime error: signed integer overflow: 50000 * 50000 cannot be represented in type 'int'` 이다.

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

- **플래그가 없으면 틀린 합계 -1794967296 을 찍고 0 으로 끝난다**(2500000000 - 2^32). 경고도 없었다.
- **`-fwrapv` 는 넘침을 랩어라운드로 「정의」한다.** GCC 문서의 말로는 덧셈 · 뺄셈 · 곱셈의 부호 있는 넘침이 2의 보수 표현으로 랩어라운드한다고 컴파일러가 가정하게 한다. 값은 여전히 틀린 합계다 — UB 가 아니게 됐을 뿐 버그는 그대로다. (3)의 `after` 는 `-O2 -fwrapv` 에서 다시 -1 을 냈다.
- **`-ftrapv` 는 넘치면 멈춘다.** GCC 문서는 덧셈 · 뺄셈 · 곱셈의 넘침에 트랩을 만든다고 적는다. 이 판의 gcc 는 134(`SIGABRT`), clang 은 132(`SIGILL`)로 끝났다. 어느 줄에서 넘쳤는지는 말해 주지 않는다.
- **UBSan 은 줄을 적고, 기본으로는 계속 간다.** 멈추게 하려면 `-fno-sanitize-recover=all`(종료 코드 1)이나 `-fsanitize-trap=all`(132)을 더한다. GCC 문서는 이 검사가 `+` · `*` · 단항과 이항 `-` 를 보고 `INT_MIN / -1` 도 잡는다고 적는다.
- **`-fwrapv` 와 UBSan 을 함께 주면 보고가 사라졌다**(두 컴파일러, 이 판). 넘침이 정의된 동작이 되면 UBSan 이 볼 것이 없다.

- **셋 다 「고친 것」이 아니다.** `-fwrapv` 는 그 플래그 없이 빌드하면 다시 UB 인 코드를 남기고, `-ftrapv` 와 UBSan 은 그 입력이 실제로 들어와야 알려 준다.

## 문법 — 형태와 규칙

### 형태

```c
/* 표준 C(C99 부터) — 넘치기 전에 묻는다 */
if (b > 0 ? a > INT_MAX - b : a < INT_MIN - b) { /* 넘친다 — 거부 */ }
int sum = a + b;

/* GNU C · clang — 넘쳤나를 돌려받는다 */
int sum2;
if (__builtin_add_overflow(a, b, &sum2)) { /* 넘쳤다 — sum2 는 쓰지 않는다 */ }

/* C23 — <stdckdint.h> */
int sum3;
if (ckd_add(&sum3, a, b)) { /* 넘쳤다 */ }
```

위 셋은 형태를 보이는 조각이고 따로 컴파일해 보지 않았다. 돌린 것은 (3) · (4) · (6)의 파일이다. `ckd_add` 는 결과의 포인터가 **첫째** 인자이고 `__builtin_add_overflow` 는 **셋째** 인자다.

### 금지 사례 — 어느 것이 무슨 층인가

| 쓴 꼴 | 진단 · 도구 | 층 | 절 |
|---|---|---|---|
| `x + 1`(`x` 가 `INT_MAX`) | 컴파일 경고 0 · UBSan | UB | (1) |
| `int a = INT_MAX + 1;`(상수식) | gcc `-Woverflow` · clang `-Winteger-overflow` — 경고 플래그 없이도 나왔다 | UB(컴파일러가 값을 미리 계산해 알려 줄 뿐) | 아래 |
| `-x` · `abs(x)`(`x` 가 `INT_MIN`) | 경고 0 · UBSan | UB | (1) |
| `INT_MIN / -1` · `INT_MIN % -1` | 경고 0 · UBSan · `SIGFPE` | UB | (2) |
| `int s = a + b; if (s < a) …` | 경고 0 | 검사가 UB 뒤에 온다 | (3) |
| `(long long)(a * b)` | 경고 0 · UBSan | UB — 캐스트가 늦다 | (5) |
| `short s = 32767; s++;` | 경고 0 · clang `-fsanitize=integer` | 넘침 아님 — 구현 정의 변환 | (1) |
| `UINT_MAX + 1u` | 경고 0 | 정의된 동작(0) | (1) |

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -c s54i.c -o /dev/null 2>&1 | grep 'warning:' (exit=0) =====
s54i.c:4:17: warning: integer overflow in expression of type 'int' results in '-2147483648' [-Woverflow]
s54i.c:4:1: warning: overflow in constant expression [-Woverflow]
s54i.c:5:15: warning: integer overflow in expression of type 'int' results in '-1794967296' [-Woverflow]
s54i.c:5:1: warning: overflow in constant expression [-Woverflow]
s54i.c:6:30: warning: integer overflow in expression of type 'int' results in '-2147483648' [-Woverflow]
```

`s54i.c` 의 4 ~ 6 줄은 `int a = INT_MAX + 1;` · `int b = 50000 * 50000;` · `int f(void) { return INT_MAX + 1; }` 이다. `-Woverflow` 는 컴파일러가 **값을 미리 계산할 수 있는 상수식**에 나온다. 같은 파일 7 줄의 `int g(int x) { return x + 1; }` 에는 한 줄도 없었다. 변수가 든 식이 늘 조용한 것은 아니다 — 도는 횟수가 정해진 루프 안의 넘침은 gcc 가 최적화하다가 다른 경고(`-Waggressive-loop-optimizations`)로 알리기도 한다([03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/) (4)절). 그 경고를 검사로 믿을 수는 없다.

### 규칙 불릿

- ★ **검사는 연산 앞에 둔다.** 결과를 보고 판단하는 검사는 UB 뒤에 있다.
- **넘침을 묻는 식 자신이 넘치지 않는지 본다.** `INT_MAX - b` 는 `b > 0` 일 때만 안전하다.
- **나눗셈과 나머지는 조건이 둘이다** — 0, 그리고 `INT_MIN` 과 -1.
- **넓히는 캐스트는 연산자 앞의 피연산자에 붙인다.**
- **바깥에서 온 수로 하는 계산(길이 · 개수 · 금액)이 검사할 자리다.** 모든 `+` 를 감쌀 필요는 없다.

## 어디서 틀리나

### 1. 「돌려 보니 음수가 나오던데, 그러면 음수인지 보면 된다」

`-O0` 에서 본 랩어라운드한 값은 약속이 아니다. (3)의 `after` 가 그 생각으로 쓴 코드이고 `-O2` 에서 검사가 사라졌다. (2)에서는 같은 식이 컴파일러에 따라 2147483647 과 -2147483648 로 갈렸다.

### 2. 「C23 은 2의 보수로 정했으니 이제 넘쳐도 정의돼 있다」

C23 이 정한 것은 **표현**이다 — 부호 있는 정수의 비트 표현을 2의 보수 하나로 줄였다. **연산**의 규칙(결과가 범위 밖이면 UB)은 그대로 있다. 「값이 어떻게 저장되나」와 「범위 밖의 결과를 어떻게 하나」는 다른 문장이다. 랩어라운드를 원하면 표준이 아니라 `-fwrapv` 에게 부탁해야 한다.

### 3. 「부호 없는 타입으로 바꾸면 안전하다」

UB 는 사라지지만 랩어라운드한 값은 여전히 틀린 값이다. `malloc(n * size)` 의 곱이 랩어라운드해 작은 덩어리를 받는 사고가 그 예이고 [37번 형제](../37-malloc-calloc-realloc-free/)가 실행으로 보였다. 부호 없는 계산도 **넘치기 전에** 묻는다(`n > SIZE_MAX / size`).

### 4. 「`ckd_add` 는 C23 이니까 `-std=c2x` 면 된다」

헤더는 컴파일러 판이 준다. 이 판의 gcc 13.3 은 `-std=c2x` 에서도 `stdckdint.h: No such file or directory` 였다((6)).

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | 식의 결과가 범위 밖이면 UB · 부호 없는 계산은 2^N 으로 나눈 나머지 · 몫을 나타낼 수 없으면 `/` 와 `%` 둘 다 UB · `abs` 의 결과를 나타낼 수 없으면 UB · C23 의 `ckd_add` · `ckd_sub` · `ckd_mul` | N3220 |
| **구현 정의** | 문서화 의무 | 범위 밖의 값을 부호 있는 타입으로 바꾼 결과(GCC: 2^N 으로 나눈 나머지 · 신호 없음) · `int` 의 폭 | GCC 문서 · (1) |
| **컴파일러 구현** | 이 판이 한 것 | `__builtin_*_overflow` · `-fwrapv` · `-ftrapv` · UBSan · 상수식 경고 · gcc 13.3 에 `<stdckdint.h>` 가 없는 것 · `-ftrapv` 의 종료 방식(134 대 132) | (6) · (7) |
| **미명시** | 몇 가지 중 하나 | 해당 없음 | — |
| ★ **UB** | 아무 일이나 | (1)의 다섯 식 · `INT_MIN / -1` · `INT_MIN % -1` — 「랩어라운드한 값이 나왔다」 · 「`SIGFPE` 로 죽었다」 · 「검사가 사라졌다」는 전부 이 판의 관찰이지 약속이 아니다 | (2) · (3) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 표준 C 만 · 옛 컴파일러 | (4)의 사전 검사 식 | 더한 뒤 부호 보기 |
| gcc · clang 고정 | `__builtin_*_overflow` | 손으로 쓴 네 가지 곱셈 검사 |
| C23 헤더가 있는 환경 | `ckd_add` · `ckd_sub` · `ckd_mul` | — |
| 더 넓은 타입이 있다 | `(long long)a * b` 뒤 범위 검사 | `(long long)(a * b)` |
| 테스트 · 퍼징 빌드 | `-fsanitize=signed-integer-overflow -fno-sanitize-recover=all` | UBSan 없이 「통과했다」 |
| 고칠 수 없는 옛 코드 | `-fwrapv`(리눅스 커널은 `-fno-strict-overflow` 를 쓴다 — [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)) | 새 코드의 넘침 대책으로 |

## 핵심 문장

1. ★ **부호 있는 정수 연산의 결과가 타입의 범위 밖이면 UB 다 — 덧셈만이 아니라 뺄셈 · 곱셈 · 부호 바꾸기 · `abs` · `INT_MIN / -1` 이 다 그렇다.**
2. **좁은 타입에 되넣는 변환은 구현 정의, 부호 없는 계산은 정의된 동작이다 — 셋은 다른 칸이다.**
3. ★ **넘쳤는지는 넘치기 전에 묻는다 — `a > INT_MAX - b` 처럼 묻는 식 자신이 넘치지 않게 쓴다. 더한 뒤의 검사는 `-O2` 에서 사라졌다.**
4. **컴파일러가 대신 물어 준다 — `__builtin_add_overflow`, C23 의 `ckd_add`. 다만 이 판의 gcc 13.3 에는 `<stdckdint.h>` 가 없다.**
5. **`-fwrapv` · `-ftrapv` · UBSan 은 넘침의 결과를 바꾸거나 알려 줄 뿐 코드를 고치지 않는다.**

## 관련 자료

- [03번 형제 — 정수 승격과 통상 산술 변환](../03-integer-promotion-and-usual-arithmetic-conversions/) — `INT_MAX + 1` 을 네 최적화 수준으로, 넘침을 루프 조건에 넣었을 때의 무한 루프, 부호 없는 계산의 정의. 그쪽은 **무슨 일이 일어나나**까지, 여기는 **어떻게 막나**부터.
- [02번 형제 — 기본 타입과 고정폭 정수](../02-basic-types-sizes-and-fixed-width-integers/) — `INT_MAX` 가 구현마다 다른 까닭.
- [35번 형제 — 함수 포인터](../35-function-pointers-and-callback-tables/) (4)절 · [51번 형제 — `qsort`](../51-stdlib-conversion-qsort-and-bsearch/) — 비교자 `return a - b` 의 넘침. 이 편의 뺄셈 검사가 닿는 실제 자리다.
- [37번 형제 — `malloc` · `calloc`](../37-malloc-calloc-realloc-free/) — 부호 없는 곱이 랩어라운드해 작은 덩어리를 받는 사고와 `calloc` 의 검사.
- [`cs/language/20` — 미정의 동작과 메모리 안전](../../../../cs/language/20-undefined-behavior-and-memory-safety/) — 컴파일러가 「UB 는 없다」로 추론하는 원리. (3)의 정본이다.
- [`cs/algorithm/06` — 이진 탐색](../../../../cs/algorithm/06-binary-search/) — `(lo + hi) / 2` 대신 `lo + (hi - lo) / 2`. 넘치지 않게 식을 바꾸는 같은 생각이다.
- 다른 언어의 답 — [Rust 03번](../../../rust/syntax/03-primitive-types-and-integer-overflow/)(검사를 켜면 패닉, 끄면 랩어라운드한다) · [Go 04번](../../../go/syntax/04-numeric-types-conversions-and-integer-division/)(랩어라운드가 명세) · [Java 02번](../../../java/syntax/02-numeric-operations/)(잘라 내는 것이 명세 · `Math.addExact` 는 예외) · [C# 05번](../../../csharp/syntax/05-numeric-types-checked-decimal/). 이 넷은 결과를 정해 두었고 C 는 정하지 않았다. 언어별 비교표는 [`cs/architecture/02`](../../../../cs/architecture/02-integer-overflow-and-truncation/) 6절에 있다.

## 용어 풀이

> **랩어라운드(wraparound)** — 값이 2^N(N 은 타입의 폭)으로 나눈 나머지로 줄어드는 것. C23 이 용어로 정의했다. 부호 없는 계산의 규칙이고, 부호 있는 계산에서는 `-fwrapv` 를 줘야 약속이 된다.

> **사전 검사(precondition test)** — 연산하기 전에 피연산자를 보고 넘칠지를 판정하는 식. `a > INT_MAX - b`.

> **UBSan(UndefinedBehaviorSanitizer)** — 컴파일러가 연산마다 검사 코드를 끼워 넣어 UB 가 실제로 일어난 자리를 실행 중에 적어 주는 도구. `-fsanitize=undefined`.

> **`<stdckdint.h>`** — C23 이 더한 헤더. 「checked integer」 — 넘쳤는지를 돌려주는 덧셈 · 뺄셈 · 곱셈 매크로 셋이 있다.

## 더 들어가면

- **시프트의 넘침** — 부호 있는 값의 왼쪽 시프트가 범위를 넘는 것은 [11번 형제](../11-bitwise-operations-and-shifts/)가 다룬다.
- **포인터 산술의 넘침** — `-fwrapv-pointer` 라는 따로의 플래그가 있다(GCC 문서). [15번 형제](../15-pointer-arithmetic-and-indexing/)가 `p + huge` 를 던져 보지 않고 이 편으로 넘겼는데, 여기서도 돌리지 않았다 — 아직 빈 자리다.
- **gcc 14 이상의 `<stdckdint.h>`** — 이 PC 에는 13.3 뿐이라 gcc 로는 돌리지 못했다.

## 실행 환경

**기준 소스** — C23 대응 공개 초안 [**N3220**](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf)에서 다음 문장을 본문에서 직접 찾아 읽었다 — 식 일반의 「**If an exceptional condition occurs during the evaluation of an expression (that is, if the result is not mathematically defined or not in the range of representable values for its type), the behavior is undefined.**」 · 타입 절의 「**A computation involving unsigned operands can never produce an overflow, because arithmetic for the unsigned type is performed modulo 2^N.**」 · 곱셈 연산자 절의 「**If the quotient a/b is representable, the expression (a/b)\*b + a%b shall equal a; otherwise, the behavior of both a/b and a%b is undefined.**」 · 변환 절의 「**either the result is implementation-defined or an implementation-defined signal is raised**」 · `abs` 의 「**If the result cannot be represented, the behavior is undefined.**」 · `<stdckdint.h>` 절(7.20)의 설명과 반환값 문단 · 용어 「wraparound」 · 정수 표현 절의 NOTE(「two's complement」).
[GCC 13.3 — Integer Overflow Builtins](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Integer-Overflow-Builtins.html) · [Code Gen Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Code-Gen-Options.html)(`-fwrapv` · `-ftrapv`) · [Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Instrumentation-Options.html)(`-fsanitize=signed-integer-overflow`) · [Integers implementation](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Integers-implementation.html) · [GCC 14 Release Series — Changes](https://gcc.gnu.org/gcc-14/changes.html) · [Clang 18.1 — UndefinedBehaviorSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/UndefinedBehaviorSanitizer.html).
**표준 조항 번호는 `<stdckdint.h>` 의 7.20 하나만 적었다**(N3220 의 번호다). 나머지는 문장으로 찾을 수 있게 인용했다.
**실행 검증** — 이 문서의 출력 · 진단 · 기계어는 「이 판」의 버전에서 실제로 돌려 파일로 받은 것이다. 기본은 `-std=c17 -Wall -Wextra -pedantic`, 셸은 `LC_ALL=C` · `ulimit -c 0`. 두 격자((2) · (7))는 스크립트가 칸마다 빌드하고 돌려 만든 요약이고, (2)의 격자에서 실행마다 달라지는 두 칸만 `(실행마다 다른 값)` 으로 바꿔 적었다.
**버전** — 부호 있는 넘침은 C23 초안(N3220)에서도 UB 다. C23 은 부호 표현을 2의 보수로 정하고 `<stdckdint.h>` 를 더했다(GCC 는 14 판의 변경 목록에 그 헤더를 적었다). `__builtin_*_overflow` 는 GNU 확장이다(clang 도 받는다 — 이 판에서 같은 출력).
**경계** — 넘침이 UB 라는 사실과 최적화기의 추론은 [03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/)와 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)이 정본이고, 부호 없는 곱의 랩어라운드와 할당은 [37번 형제](../37-malloc-calloc-realloc-free/)가 정본이다. 여기는 **어느 연산이 넘치고, 넘치기 전에 어떻게 묻나**만 본다.
선행 — [03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/).
