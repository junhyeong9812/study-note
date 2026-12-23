# c/syntax/58 — 미정의 동작을 잡는 도구 — 경고와 새니타이저: 「**경고는 코드의 꼴을 보고 새니타이저는 실행된 줄을 본다 — 조용하다는 것은 그 도구가 보는 범위 안에서만 뜻이 있다**」 — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 도구는 무엇을 보고 판단하나 — 코드의 꼴인가, 실행된 연산인가, 건드린 주소인가」** 를 먼저 적는다.
- **「표준이 정한 것」 · 「컴파일러와 도구의 문서가 정한 것」 · 「이 판에서 돌려 본 것」을 갈라** 적어라. 경고의 수와 보고의 유무는 거의 전부 뒤의 둘이다.
- 문항 끝마다 스스로 물어라 — 「**이 도구가 조용했다면, 그 조용함은 무엇까지만 말해 주나**」.
- 종료 코드 132 는 `SIGILL`, 134 는 `SIGABRT`, 136 은 `SIGFPE`, 139 는 `SIGSEGV` 로 끝난 것이다. 새니타이저를 켜는 플래그는 `-fsanitize=undefined`(UBSan) · `-fsanitize=address`(ASan) · `-fsanitize=memory`(MSan) · `-fsanitize=thread`(TSan)다.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ 아래 `s58a.c` 를 gcc 로 세 번 컴파일한다 — (가) `-Wall` (나) `-Wall -Wextra` (다) `-Wall -Wextra -Wconversion`. 플래그 없이 빌드해 인자 하나를 주고 돌리면 마지막 줄의 첫 수 — 「2 이상인 원소의 수」 — 가 3 이 아니라 4 로 찍히고, 둘째 수는 80000 이 아니라 14464 로 찍힌다. 이 두 값을 틀리게 만든 줄은 각각 어디이고, 그 줄을 알리는 경고는 (가) · (나) · (다) 가운데 어디서 처음 나오겠는가? (가)만 켰을 때 알려지는 줄은 이 파일의 의심스러운 줄 가운데 얼마나 되겠는가? `-Wall` 이라는 이름에서 기대하는 것과 무엇이 다른가?

```c
/* s58a.c */
#include <stdio.h>
#include <string.h>

struct limits { int low; int high; int step; };

static int count_at_least(const int *values, int length, size_t minimum) {
    int count = 0;
    for (int i = 0; i < length; i++)
        if (values[i] >= minimum) count++;
    return count;
}

static int name_length(const char *name) {
    int length = strlen(name);
    return length;
}

static void greet(const char *format, const char *name, int verbose) {
    char *prefix = "hello, ";
    printf(prefix);
    printf(format, name);
}

int main(int argc, char **argv) {
    int values[4] = {3, -1, 7, 5};
    struct limits range = { 0, 10 };
    int total = 0;
    int flags = 0b101;
    long big = 5000000000L;
    if (argc > 1) {
        int total = name_length(argv[1]);
        printf("length = %d\n", total);
    }
    short narrow = argc * 40000;
    unsigned mask = -1;
    if (argc = 1)
        printf("big = %d\n", big);
    greet("%s\n", "world", 1);
    printf("%d %d %u %d %d %d\n", count_at_least(values, 4, 2), narrow, mask, range.high, total, flags);
    return 0;
}
```

2. (왜) 「`-Wall -Wextra -pedantic` 으로 경고가 0건이면 그 프로그램은 표준에 맞고 미정의 동작이 없다」는 말이 틀린 까닭을 둘로 나눠 설명하라 — (가) 표준은 어떤 위반에 진단을 요구하고 미정의 동작에는 무엇을 요구하나 (나) `-Wall` 과 `-pedantic` 은 각각 무엇의 묶음이고 무엇을 검사하지 않는가. 그렇다면 54 ~ 57번 주제의 위반에 컴파일러가 아무 말도 하지 않는 것은 컴파일러의 잘못인가?

3. (예측) 아래 `s58b.c` 의 다섯 함수(`pick` · `past_the_end` · `as_float` · `fill` · `after_release`)에는 미정의 동작이 하나씩 있다. `-std=c17 -Wall -Wextra` 로 gcc `-O0` · gcc `-O2` · clang `-O2` 세 번 컴파일한다. gcc 의 두 컴파일에서 경고가 나는 함수의 수는 같겠는가 — 다르다면 어느 쪽이 많고 그 까닭은 무엇인가? clang 이 알리는 함수는 gcc 가 알리는 함수와 겹치겠는가? 「디버그 빌드(`-O0`)에서 경고가 거의 없다」는 무엇의 근거가 되고 무엇의 근거가 못 되는가?

```c
/* s58b.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int pick(int mode) {
    int value;
    if (mode == 1) value = 10;
    return value;
}

static int element(const int *table, int index) { return table[index]; }

static int past_the_end(void) {
    int table[4] = {1, 2, 3, 4};
    return element(table, 4);
}

static float as_float(int bits) { return *(float *)&bits; }

static void fill(char *buffer) { strcpy(buffer, "twelve bytes"); }

static int after_release(void) {
    int *slot = malloc(sizeof *slot);
    if (!slot) return -1;
    *slot = 5;
    free(slot);
    return *slot;
}

int main(int argc, char **argv) {
    (void)argv;
    char small[8];
    fill(small);
    printf("%d %d %f %s %d\n", pick(argc), past_the_end(), (double)as_float(argc), small, after_release());
    return 0;
}
```

4. (예측) 아래 `s58d.c` 를 `-fsanitize=undefined` 로 빌드해 인자 없이 돌린다(`argc` 는 1). `runtime error` 줄은 몇 줄 나오겠는가 — 반복문은 세 번 돈다. `printf` 세 줄은 찍히겠는가? 종료 코드는 몇인가? 같은 소스를 `-fsanitize=undefined -fno-sanitize-recover=undefined` 로 빌드하면 이 셋이 어떻게 달라지겠는가? `count` 와 `small` 을 만드는 두 줄은 보고되겠는가 — 까닭은? 테스트 러너가 종료 코드로만 성공을 판정한다면 두 빌드 가운데 어느 쪽을 써야 하나?

```c
/* s58d.c */
#include <limits.h>
#include <stdio.h>

int main(int argc, char **argv) {
    (void)argv;
    int prices[3] = {INT_MAX, INT_MAX - 1, INT_MAX - 2};
    int totals[3];
    for (int i = 0; i < 3; i++)
        totals[i] = prices[i] + 3 * argc;
    printf("totals = %d %d %d\n", totals[0], totals[1], totals[2]);
    int bit = 1 << (31 + argc);
    printf("bit = %d\n", bit);
    unsigned count = 0u - (unsigned)argc;
    signed char small = (signed char)0;
    small = 200 + argc;
    printf("count = %u small = %d\n", count, small);
    return 0;
}
```

5. (경계) 아래 `s58e.c` 를 새니타이저 없이 빌드하면 무엇을 찍고 몇으로 끝나겠는가? `-g -fsanitize=address` 로 빌드하면 어디서 멈추고, `second = …` 줄은 찍히겠는가? ASan 의 보고에는 「접근한 곳의 호출 스택」과 「그 블록을 할당한 곳의 호출 스택」이 함께 나온다 — 이 버그에서 고칠 줄은 어느 쪽에 있는가? 이 프로그램은 `second` 를 해제하지 않는다. 그 누수는 이 ASan 실행에서 보고되겠는가 — 보고되지 않는다면 언제 보이겠는가? UBSan 과 ASan 은 「보고한 뒤 어떻게 하나」의 기본값이 어떻게 다른가?

```c
/* s58e.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *copy_name(const char *name) {
    char *copy = malloc(strlen(name));
    if (!copy) return NULL;
    strcpy(copy, name);
    return copy;
}

int main(int argc, char **argv) {
    const char *name = argc > 1 ? argv[1] : "guest";
    char *first = copy_name(name);
    if (!first) return 2;
    printf("first = %s\n", first);
    char *second = copy_name("second-name");
    if (!second) return 2;
    printf("second = %s\n", second);
    free(first);
    return 0;
}
```

6. (예측) ★ 아래 `s58c.c` 는 인자의 첫 글자로 갈래 하나를 고른다(`k` 는 2 다). 갈래 `o` · `h` · `u` · `i` · `a` · `e` 를 세 빌드 — (가) `-fsanitize=undefined` (나) `-fsanitize=address` (다) clang 의 `-fsanitize=memory` — 로 각각 돌린다(모두 `-O0 -g`). 갈래마다 **어느 빌드가 보고하겠는가**를 적어라. 세 빌드 어디서도 보고되지 않는 갈래가 있는가 — 있다면 그것은 왜 이 도구들의 눈에 보이지 않고, 무엇이 잡을 수 있는가? (가)와 (나)가 함께 보고하는 갈래가 이 여섯 가운데 있는가?

```c
/* s58c.c */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int through_two_types(int *as_int, float *as_float) {
    *as_int = 1;
    *as_float = 2.0f;
    return *as_int;
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    int k = argc;                      /* 2 */
    int result = 0;
    switch (argv[1][0]) {
    case 'o': { int total = INT_MAX; total += k; result = total; break; }
    case 's': { result = 1 << (30 + k); break; }
    case 'z': { result = 10 / (k - 2); break; }
    case 'f': { double big = 1e10 * k; result = (int)big; break; }
    case 'm': { char bytes[16] = {0}; int *odd = (int *)(bytes + 1); *odd = k; result = bytes[1]; break; }
    case 'k': { int table[4] = {1, 2, 3, 4}; table[k + 2] = 9; result = table[0]; break; }
    case 'h': { char *block = malloc(8); if (!block) return 2; block[k + 6] = 'x'; result = block[0] = 1; free(block); break; }
    case 'n': { int *missing = (k == 2) ? NULL : &k; result = *missing; break; }
    case 'u': { int *slot = malloc(4 * sizeof *slot); if (!slot) return 2; slot[k] = 7; free(slot); result = slot[k]; break; }
    case 'd': { char *block = malloc(8); if (!block) return 2; free(block); if (k == 2) free(block); break; }
    case 'l': { char *block = malloc(100); if (!block) return 2; block[0] = 1; result = block[0]; block = NULL; break; }
    case 'i': { int flags[4]; flags[0] = 1; if (flags[k]) result = 1; else result = 2; break; }
    case 'a': { int value = 0; result = through_two_types(&value, (float *)&value); break; }
    case 'e': { int i = k; i = i++ + k; result = i; break; }
    default: return 2;
    }
    printf("result = %d\n", result);
    return 0;
}
```

7. (왜) 「새니타이저를 전부 켠 빌드 하나를 CI 에 두면 된다」가 성립하지 않는 까닭을 설명하라. 아래 `s58f.c` 는 스레드 둘이 같은 전역 변수를 동기화 없이 십만 번씩 올린다. 이 프로그램을 `-fsanitize=address,undefined` 로 빌드해 돌리면 보고가 나오겠는가? 일반 빌드가 `counter = 200000` 을 찍었다면 이 프로그램에 문제가 없다는 뜻인가? ASan · UBSan · MSan · TSan 넷을 다 보려면 빌드가 적어도 몇 벌 필요한가, 그리고 새니타이저 빌드를 그대로 내보내지 않는 까닭은 무엇인가?

```c
/* s58f.c */
#include <pthread.h>
#include <stdio.h>

static long counter;

static void *add_many(void *unused) {
    (void)unused;
    for (int i = 0; i < 100000; i++) counter++;
    return NULL;
}

int main(void) {
    pthread_t first, second;
    pthread_create(&first, NULL, add_many, NULL);
    pthread_create(&second, NULL, add_many, NULL);
    pthread_join(first, NULL);
    pthread_join(second, NULL);
    printf("counter = %ld\n", counter);
    return 0;
}
```

8. (경계) 아래 두 파일로 실행 파일 `x` 를 세 가지로 만든다. (가) 두 파일 모두 `-O0 -fsanitize=address` (나) `s58g.c` 는 `-O0 -fsanitize=address`, `s58g_lib.c` 는 새니타이저 없이 컴파일해 `-fsanitize=address` 로 링크 (다) 두 파일 모두 `-O2 -fsanitize=address`. 다음 실행마다 ASan 이 보고하겠는가 — (가)의 `./x 8` 과 `./x 9`, (나)의 `./x 40`, (가)의 `./x 4 x` 와 (다)의 `./x 4 x`. 보고하지 않는 실행마다 그 까닭을 한 줄로 적어라. 버그는 그 실행의 바이너리 안에 있는가?

```c
/* s58g_lib.c */
void fill_squares(int *table, int count) {
    for (int i = 0; i < count; i++)
        table[i] = i * i;
}

/* s58g.c */
#include <stdio.h>
#include <stdlib.h>

void fill_squares(int *table, int count);

static int peek_ninth(const int *table) {
    int beyond = table[8];
    (void)beyond;
    return 0;
}

int main(int argc, char **argv) {
    int count = argc > 1 ? atoi(argv[1]) : 4;
    int *table = malloc(8 * sizeof *table);
    if (!table) return 2;
    fill_squares(table, count);
    int status = (argc > 2) ? peek_ninth(table) : 0;
    printf("filled %d, second = %d\n", count, table[1]);
    free(table);
    return status;
}
```

9. (경계) 다음 여덟을 「표준이 정한 것」 / 「컴파일러와 도구의 문서가 정한 것」 / 「이 판에서 돌려 본 관찰」로 나눠라 — ① 제약을 어긴 번역 단위에는 진단이 적어도 하나 나와야 한다 ② 미정의 동작이라는 것만으로는 진단을 낼 의무가 생기지 않는다 ③ 부호가 다른 정수의 비교를 알리는 경고는 `-Wall` 이 아니라 `-Wextra` 에 든다 ④ gcc 의 `-fsanitize=undefined` 에는 실수를 정수로 바꿀 때의 넘침 검사가 들지 않는다 ⑤ UBSan 은 보고한 뒤 계속 가는 것이 기본이다 ⑥ `-fsanitize=address` 와 `-fsanitize=thread` 는 함께 켤 수 없다 ⑦ 플래그를 하나도 주지 않았는데 서식 불일치의 경고가 나왔다 ⑧ `-fsanitize-trap=undefined` 빌드가 종료 코드 132 로 끝났다. 컴파일러를 다른 것이나 다른 판으로 바꿀 때 그대로 믿어도 되는 것은 어느 것이고, 다시 확인해야 하는 것은 어느 것인가?

10. (연결) ★ 한 팀의 빌드 설정이 아래와 같다. 팀은 「경고가 0건이고 `make test` 가 PASS 를 찍으니 이 코드에는 미정의 동작이 없다」고 말한다. `vendor/libparse.a` 는 바깥에서 받은, 새니타이저 없이 미리 빌드된 라이브러리이고, 프로그램은 스레드를 쓴다. 이 설정에서 그 결론이 기대는 가정을 모두 찾아, 각각 **무엇이 빠져나갈 수 있는지**와 **설정을 어떻게 바꿀지**를 적어라. 바꾼 뒤에도 도구가 보지 못하고 남는 것은 무엇인가?

```make
CC      = gcc
CFLAGS  = -std=c17 -O0 -g -Wall -Werror

app: main.o store.o vendor/libparse.a
	$(CC) $(CFLAGS) -o app main.o store.o vendor/libparse.a -pthread

test: CFLAGS += -fsanitize=address,undefined
test: app_test
	./app_test && echo PASS
```

조건 — `app_test` 는 `main.o` · `store.o` 를 `test` 의 `CFLAGS` 로 다시 컴파일해 `vendor/libparse.a` 와 링크한 것이고, 테스트 케이스는 정상 입력 스무 개다.

## 실행 환경

**환경** — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · 기본 `-std=c17` · 셸 `LC_ALL=C`.

**핵심 확인 방법은 같은 위반을 여러 빌드로 돌려 채운 격자** — 6번은 **갈래마다 어느 도구의 눈에 무엇이 보이는지**, 8번은 **보고가 없는 실행에도 버그가 바이너리 안에 있다는 것**을 적어야 답이다.
위반 넷 각각의 규칙과 그 위반에 맞춘 도구의 세부(레드존의 크기 · 격리의 크기 · `-Wstrict-aliasing` 의 수준 · `-fwrapv`)는 묻지 않는다 — [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번](../56-spatial-violations-out-of-bounds-and-null/) · [57번 형제](../57-temporal-violations-use-after-free-and-dangling/)가 정본이다.
선행 — [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번](../56-spatial-violations-out-of-bounds-and-null/) · [57번 형제](../57-temporal-violations-use-after-free-and-dangling/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
