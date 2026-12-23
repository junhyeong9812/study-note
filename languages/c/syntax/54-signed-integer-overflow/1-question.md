# c/syntax/54 — 부호 있는 정수 오버플로: 「**넘친 뒤에는 물을 수 없다 — 넘치기 전에 묻는다**」 — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「어느 줄이 넘침이고 어느 줄은 아닌가」** 를 먼저 적는다.
- **「표준이 정한 것」과 「이 판의 컴파일러가 한 것」을 갈라** 적어라. 넘친 뒤에 나온 값은 전부 뒤쪽이다.
- 문항 끝마다 스스로 물어라 — 「**이 검사는 연산의 앞에 있나 뒤에 있나**」.
- `int` 는 32비트다(`INT_MAX` = 2147483647 · `INT_MIN` = -2147483648).

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ `s54a.c` 를 `-fsanitize=undefined` 로 빌드해 돌리면 여덟 줄 가운데 UBSan 이 `runtime error` 를 적는 것은 어느 함수들인가? `bump` · `narrow` · `uadd` 가 거기 들지 않는 까닭을 하나씩 말하라.

```c
/* s54a.c */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

int add(int a, int b) { return a + b; }
int sub(int a, int b) { return a - b; }
int mul(int a, int b) { return a * b; }
int neg(int a)        { return -a; }
int absolute(int a)   { return abs(a); }
short bump(short s)   { s++; return s; }
int narrow(long v)    { return (int)v; }
unsigned uadd(unsigned a, unsigned b) { return a + b; }

int main(void) {
    printf("add      %d\n", add(INT_MAX, 1));
    printf("sub      %d\n", sub(INT_MIN, 1));
    printf("mul      %d\n", mul(65536, 65536));
    printf("neg      %d\n", neg(INT_MIN));
    printf("abs      %d\n", absolute(INT_MIN));
    printf("bump     %d\n", bump(SHRT_MAX));
    printf("narrow   %d\n", narrow(2147483648L));
    printf("uadd     %u\n", uadd(UINT_MAX, 1u));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `int` 는 32비트.

2. (예측) `s54b.c` 를 인자 없이 돌리면(`INT_MIN / -1`) gcc `-O0` 빌드와 gcc `-O2` 빌드는 각각 어떻게 끝나나? 인자를 하나 주면(`INT_MIN % -1`) 수학적 나머지는 0 인데 표준은 이 식을 무엇이라고 하나? 나눗셈 앞에 둘 검사는 몇 가지인가?

```c
/* s54b.c */
#include <limits.h>
#include <stdio.h>

int quot(int a, int b) { return a / b; }
int rem(int a, int b)  { return a % b; }

int main(int argc, char **argv) {
    (void)argv;
    setvbuf(stdout, NULL, _IONBF, 0);
    int d = -argc;                         /* 인자 없이 돌리면 -1 */
    printf("start\n");
    if (argc == 1) printf("quot %d\n", quot(INT_MIN, d));
    else           printf("rem  %d\n", rem(INT_MIN, -1));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `int` 는 32비트.

3. (왜) ★ `s54d.c` 의 `after` 와 `before` 는 `-O0` 과 `-O2` 에서 각각 무엇을 돌려주나? `after` 의 `if` 가 `-O2` 에서 하는 일이 달라지는 까닭을 「컴파일러가 무엇을 가정하나」로 설명하라.

```c
/* s54d.c */
#include <limits.h>
#include <stdio.h>

int after(int a, int b) {
    int sum = a + b;
    if (b > 0 && sum < a) return -1;
    return sum;
}
int before(int a, int b) {
    if (b > 0 && a > INT_MAX - b) return -1;
    if (b < 0 && a < INT_MIN - b) return -1;
    return a + b;
}

int main(int argc, char **argv) {
    (void)argv;
    int a = INT_MAX - 10 + (argc - 1);   /* 인자 없이 돌리면 INT_MAX - 10 */
    printf("after  = %d\n", after(a, 100));
    printf("before = %d\n", before(a, 100));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `int` 는 32비트.

4. (경계) ★ `int` 둘의 덧셈 `a + b` 가 넘치는지를 더하기 전에 묻는 식을 `b` 의 부호로 나눠 써라. `a + b > INT_MAX` 라고 쓰면 왜 안 되고, `b` 가 음수일 때 `INT_MAX - b` 를 쓰면 왜 안 되나? 곱셈은 무엇으로 묻나?

5. (예측) `s54e.c` 의 `wide_late(65536, 65536)` 과 `wide_early(65536, 65536)` 은 각각 무엇을 찍나? 캐스트의 자리가 무엇을 바꾸나? 넓은 타입으로 계산하는 방법의 한계 둘은?

```c
/* s54e.c */
#include <stdio.h>

long long wide_late(int a, int b)  { return (long long)(a * b); }
long long wide_early(int a, int b) { return (long long)a * b; }

int main(void) {
    printf("late  = %lld\n", wide_late(65536, 65536));
    printf("early = %lld\n", wide_early(65536, 65536));
    printf("sizeof(int)=%zu sizeof(long)=%zu sizeof(long long)=%zu\n",
           sizeof(int), sizeof(long), sizeof(long long));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `int` 는 32비트, `long long` 은 64비트.

6. (예측) `s54f.c` 에서 `__builtin_add_overflow(30000, 30000, &s)`(`s` 는 `short`)와 `__builtin_add_overflow(1, -2, &u)`(`u` 는 `unsigned`)는 각각 무엇을 돌려주고 무엇을 저장하나? 「넘쳤다」를 정하는 것은 피연산자의 타입인가 결과의 타입인가?

```c
/* s54f.c */
#include <limits.h>
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int r; short s; unsigned u;
    bool o;
    o = __builtin_add_overflow(INT_MAX, 1, &r);     printf("add int   <- INT_MAX + 1      | %d | %d\n", o, r);
    o = __builtin_add_overflow(INT_MAX - 1, 1, &r); printf("add int   <- INT_MAX-1 + 1    | %d | %d\n", o, r);
    o = __builtin_mul_overflow(65536, 65536, &r);   printf("mul int   <- 65536 * 65536    | %d | %d\n", o, r);
    o = __builtin_sub_overflow(INT_MIN, 1, &r);     printf("sub int   <- INT_MIN - 1      | %d | %d\n", o, r);
    o = __builtin_add_overflow(30000, 30000, &s);   printf("add short <- 30000 + 30000    | %d | %d\n", o, s);
    o = __builtin_add_overflow(1, -2, &u);          printf("add uint  <- 1 + (-2)         | %d | %u\n", o, u);
    o = __builtin_add_overflow(UINT_MAX, 1LL, &r);  printf("add int   <- UINT_MAX + 1LL   | %d | %d\n", o, r);
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `int` 는 32비트, `short` 는 16비트.

7. (경계) `s54g.c` 를 이 판의 gcc 13.3 과 clang 18.1 에서 `-std=c2x` 로 컴파일하면 각각 어떻게 되나? `ckd_add` 가 `true` 를 돌려줄 때 `*result` 에는 무엇이 들어 있나? `<stdckdint.h>` 에 없는 연산은?

```c
/* s54g.c */
#include <limits.h>
#include <stdckdint.h>
#include <stdio.h>

int main(void) {
    int r;
    bool o = ckd_add(&r, INT_MAX, 1);
    printf("ckd_add %d %d\n", o, r);
    o = ckd_mul(&r, 46340, 46340);
    printf("ckd_mul %d %d\n", o, r);
    printf("__STDC_VERSION_STDCKDINT_H__ = %ldL\n", (long)__STDC_VERSION_STDCKDINT_H__);
    return 0;
}
```

조건 — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · `int` 는 32비트.

8. (예측) `s54h.c` 를 gcc `-O2` 에 ① 플래그 없이 ② `-fwrapv` ③ `-ftrapv` ④ `-fsanitize=signed-integer-overflow` 로 빌드해 돌리면 각각 `end` 까지 가나, 종료 코드는 무엇인가? 넷 가운데 「합계가 맞게 나오는」 빌드가 있나?

```c
/* s54h.c */
#include <limits.h>
#include <stdio.h>

int total(int price, int count) { return price * count; }

int main(int argc, char **argv) {
    (void)argv;
    setvbuf(stdout, NULL, _IONBF, 0);
    printf("start\n");
    printf("total = %d\n", total(50000 * argc, 50000));   /* 인자 없이 돌리면 50000 * 50000 */
    printf("end\n");
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `int` 는 32비트.

9. (경계) 다음 다섯을 「표준이 정한 동작」 / 「구현 정의」 / 「UB」로 나눠라 — ① `UINT_MAX + 1u` 가 0 이다 ② `(int)2147483648L` 의 값 ③ `INT_MAX + 1` ④ `INT_MIN % -1` ⑤ `short s = 32767; s++;` 뒤의 `s`.

조건 — gcc 13.3.0 · x86-64 Linux · `int` 와 `long` 은 각각 32비트 · 64비트, `short` 는 16비트.

10. (연결) ★ 주문 합계를 `int total = price * count; if (total < 0) return ERR;` 로 계산하는 코드를 고쳐야 한다. 이 검사가 틀린 까닭을 말하고, 고치는 길 셋(사전 검사 식 · 넓은 타입 · 내장 함수나 `ckd_mul`)이 각각 무엇을 요구하는지 견줘라. `-fwrapv` 를 켜는 것은 왜 고침이 아닌가?

## 실행 환경

**환경** — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · 기본 `-std=c17 -Wall -Wextra -pedantic` · 셸 `LC_ALL=C`.

**핵심 확인 방법은 UBSan 을 켠 실행** — 1번은 **함수 이름을 적어야** 답이다.
넘침이 UB 라는 사실 자체와 최적화기의 추론 일반은 묻지 않는다 — [03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/)와 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)이 정본이다.
선행 — [03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
