# c/syntax/56 — 공간 위반 — 범위 밖 접근과 널 역참조: 「**경계를 넘은 접근은 대개 성공한다 — 막는 것은 접근하기 전의 검사뿐이다**」 — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 접근은 범위 안인가, 밖이라면 닿는 곳은 어디인가」** 를 먼저 적는다.
- **「표준이 정한 것」 · 「운영체제나 라이브러리가 한 것」 · 「이 판의 컴파일러가 한 것」을 갈라** 적어라. 범위를 넘은 뒤에 나온 값과 종료 코드는 전부 뒤의 둘이다.
- 문항 끝마다 스스로 물어라 — 「**죽지 않았다면 무엇이 바뀌었나**」.
- `int` 는 4바이트, 페이지는 4096바이트다. 종료 코드 139 는 `SIGSEGV`, 134 는 `SIGABRT` 로 끝난 것이다.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ `s56a.c` 를 `./x g 4` · `./x g 100` · `./x g 1019` · `./x g 1020` 으로 네 번 돌린다. 값을 찍고 종료 코드 0 으로 끝나는 것은 어느 것들이고 139 로 죽는 것은 어느 것인가? 죽기 시작하는 인덱스를 아래 조건에서 셈으로 끌어내라.

```c
/* s56a.c */
#include <stdio.h>
#include <stdlib.h>

static int in_static[4] = {10, 20, 30, 40};

int main(int argc, char **argv) {
    if (argc < 3) return 2;
    char where = argv[1][0];
    long index = strtol(argv[2], NULL, 10);
    int in_stack[4] = {10, 20, 30, 40};
    int *in_heap = malloc(4 * sizeof *in_heap);
    if (!in_heap) return 2;
    for (int i = 0; i < 4; i++) in_heap[i] = (i + 1) * 10;

    int *base = where == 's' ? in_stack : where == 'h' ? in_heap : in_static;
    int value = base[index];
    printf("%c[%ld] = %d\n", where, index, value);
    free(in_heap);
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic -O0`(경고 0). 이 빌드에서 `in_static` 은 쓰기 가능한 4096바이트 페이지의 **16바이트째**에서 시작하고, 그 다음 페이지는 매핑돼 있지 않다.

2. (왜) 「배열의 범위를 넘으면 Segmentation fault 가 난다 — 그러니 테스트가 죽지 않았으면 범위 안이다」라는 말이 틀린 까닭을 둘로 나눠 설명하라 — (가) 표준은 범위 밖 첨자에 대해 무엇을 약속하나 (나) 실제로 프로세스를 죽이는 것은 누구이고 무엇을 단위로 보나. 그리고 아래에서 `in_heap[-2]` 를 읽어 값이 나온다면 그 값은 누가 적어 둔 것이겠는가?

```c
    int *in_heap = malloc(4 * sizeof *in_heap);
    if (!in_heap) return 2;
    for (int i = 0; i < 4; i++) in_heap[i] = (i + 1) * 10;
    int value = in_heap[-2];
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux.

3. (예측) `s56b.c` 의 `on_heap` 을 `count` 24 · 25 · 33 으로 돌린다. 세 실행 각각에서 `second` 로 찍히는 문자열은 무엇이고, 프로그램은 어디까지 가나? 멈추는 실행이 있다면 **멈추는 줄**은 넘겨 쓴 줄인가 다른 줄인가? 넘겨 쓰고도 끝까지 간 실행이 있다면 그 실행에서 바뀐 것은 무엇이겠는가?

```c
static void on_heap(size_t count) {
    char *first = malloc(24);
    char *second = malloc(24);
    if (!first || !second) exit(2);
    strcpy(second, "neighbor");
    for (size_t i = 0; i < count; i++) first[i] = 'A';
    printf("on_heap       : second = \"%.8s\"\n", second);
    puts("on_heap       : before free");
    free(second);
    free(first);
    puts("on_heap       : after free");
}
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-O0`. 이 판에서 `malloc(24)` 가 준 덩어리는 24바이트를 쓸 수 있고, 그 바로 뒤 8바이트가 다음 덩어리의 **크기 칸**(할당기의 관리 정보), 그 뒤가 다음 덩어리의 데이터다. `first` 와 `second` 는 이웃해 있다.

4. (경계) 아래 네 조각은 각각 범위를 넘는 접근을 만든다. 조각마다 **어느 접근이 범위 밖인지**(인덱스나 바이트)를 말하고 고친 조건을 써라. `b` 는 `text` 가 `"hello"`, `c` 는 `count` 가 4, `d` 는 `count` 가 0 으로 불린다. 넷 가운데 「원소가 하나라도 있으면 맞게 돈다」는 까닭으로 테스트가 놓치기 가장 쉬운 것은 어느 것인가?

```c
/* a */ int squares[4];
        for (int i = 0; i <= 4; i++) squares[i] = i * i;

/* b */ char *copy = malloc(strlen(text));
        strcpy(copy, text);

/* c */ long sum = 0;
        for (size_t i = count - 1; i >= 0; i--) sum += values[i];

/* d */ int ordered = 1;
        for (size_t i = 0; i < count - 1; i++)
            if (values[i] > values[i + 1]) ordered = 0;
```

조건 — `values` 는 `const int *`, `count` 는 `size_t`. `c` 와 `d` 의 `values` 는 원소 넷짜리 `int` 배열을 가리킨다.

5. (예측) `s56d.c` 를 gcc `-O0` 과 gcc `-O2` 로 빌드해 돌리면 두 줄은 각각 무엇을 찍나? 두 빌드의 출력이 다르다면, 컴파일러가 어떤 가정에서 그 결과에 이르렀는지 루프가 도는 차례를 따라 설명하라.

```c
/* s56d.c */
#include <stdio.h>

static int table[4] = {11, 22, 33, 44};

__attribute__((noinline)) int contains(int wanted) {
    for (int i = 0; i <= 4; i++)
        if (table[i] == wanted) return 1;
    return 0;
}

int main(void) {
    printf("contains(22) = %d\n", contains(22));
    printf("contains(99) = %d\n", contains(99));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra`.

6. (예측) `s56e.c` 를 `./x z h` · `./x t h` · `./x f` 로 돌린다(`h` 를 주면 `SIGSEGV` 처리기가 걸린다). 앞의 두 실행에서 처리기가 찍는 주소는 각각 무엇인가? 셋째 실행은 죽나? 그리고 처리기가 `_exit` 하지 않고 그냥 돌아와 프로그램을 계속 돌게 하는 것은 왜 복구가 되지 못하나?

```c
/* s56e.c */
#define _GNU_SOURCE
#include <errno.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

struct record { char header[4096]; int tail; };

static int marker = 4242;

static void on_segv(int signo, siginfo_t *info, void *context) {
    (void)signo; (void)context;
    char line[64];
    int length = snprintf(line, sizeof line, "SIGSEGV at address %#lx\n", (unsigned long)(uintptr_t)info->si_addr);
    if (write(STDOUT_FILENO, line, (size_t)length) < 0) _exit(4);
    _exit(3);
}

__attribute__((noinline)) int element_at(const int *array, size_t index) { return array[index]; }
__attribute__((noinline)) int tail_of(const struct record *record)        { return record->tail; }

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    setvbuf(stdout, NULL, _IONBF, 0);
    if (argc > 2) {
        struct sigaction action;
        memset(&action, 0, sizeof action);
        action.sa_sigaction = on_segv;
        action.sa_flags = SA_SIGINFO;
        sigaction(SIGSEGV, &action, NULL);
    }
    const void *missing = getenv("S56E_NEVER_SET") ? (const void *)&marker : NULL;
    switch (argv[1][0]) {
    case 'z': printf("element_at(missing, 0) = %d\n", element_at(missing, 0)); break;
    case 't': printf("tail_of(missing) = %d\n", tail_of(missing)); break;
    case 'f': printf("element_at(missing, far) = %d\n",
                     element_at(missing, (uintptr_t)&marker / sizeof(int))); break;
    case 'm': {
        void *low = mmap((void *)0, 4096, PROT_READ | PROT_WRITE,
                         MAP_PRIVATE | MAP_ANONYMOUS | MAP_FIXED, -1, 0);
        printf("mmap at 0     : %s\n", low == MAP_FAILED ? strerror(errno) : "mapped");
        void *high = mmap((void *)65536, 4096, PROT_READ | PROT_WRITE,
                          MAP_PRIVATE | MAP_ANONYMOUS | MAP_FIXED, -1, 0);
        printf("mmap at 65536 : %s\n", high == MAP_FAILED ? strerror(errno) : "mapped");
        break;
    }
    }
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra` · 환경 변수 `S56E_NEVER_SET` 은 없다. 이 PC 의 `/proc/sys/vm/mmap_min_addr` 은 65536 이다.

7. (경계) `s56f.c` 의 세 검사 함수를 인덱스 4 와 −1 로 부르면 각각 거절하나 값을 돌려주나? 값을 돌려주는 조합이 있다면 그때 읽는 것은 무엇인가? `as_size` 는 음수를 따로 묻지 않는데 −1 에 대해 어떻게 되고, 그 방식을 쓸 때 호출하는 쪽이 치르는 값은 무엇인가?

```c
#define COUNT_OF(array) (sizeof (array) / sizeof (array)[0])

static int scores[4] = {70, 80, 90, 100};

static bool upper_only(int index, int *out) {
    if (index >= (int)COUNT_OF(scores)) return false;
    *out = scores[index];
    return true;
}

static bool both_sides(int index, int *out) {
    if (index < 0 || (size_t)index >= COUNT_OF(scores)) return false;
    *out = scores[index];
    return true;
}

static bool as_size(size_t index, int *out) {
    if (index >= COUNT_OF(scores)) return false;
    *out = scores[index];
    return true;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `main` 은 `int index` 를 받아 `upper_only(index, &value)` · `both_sides(index, &value)` · `as_size((size_t)index, &value)` 로 부른다.

8. (경계) 아래 다섯 위반을 UBSan(`-fsanitize=undefined`) 빌드와 ASan(`-fsanitize=address`) 빌드로 각각 돌린다. 도구마다 **보고하는 것**과 **조용히 지나가는 것**을 갈라라. 두 도구가 모두 지나가는 것이 있다면 어느 것이고, 두 도구가 각각 「무엇을 보고 판정하나」로 그 까닭을 설명하라.

```c
static int in_static[4] = {10, 20, 30, 40};
struct account { char name[8]; int is_admin; };

/* (가) */ int squares[4];
           for (int i = 0; i <= 4; i++) squares[i] = i * i;

/* (나) */ int *base = in_static;
           int near = base[index];        /* index 는 명령 줄에서 온 5 */

/* (다) */ int *base2 = in_static;
           int far = base2[index];        /* index 는 명령 줄에서 온 100 */

/* (라) */ char *copy = malloc(strlen("hello"));
           strcpy(copy, "hello");

/* (마) */ struct account user = { "guest", 0 };
           char *cursor = user.name;
           for (size_t i = 0; i < 9; i++) cursor[i] = 'A';
```

조건 — gcc 13.3.0 · x86-64 Linux · 두 빌드 모두 `-O0 -g`. (다)가 닿는 자리는 `in_static` 도 그 바로 옆도 아닌, 프로세스가 쓰고 있는 다른 메모리라고 하자.

9. (경계) 다음 여덟을 「표준이 정한 것」 / 「운영체제가 한 것」 / 「라이브러리(glibc)가 한 것」 / 「컴파일러가 한 것」으로 나눠라. 넷째까지 가운데 어디에도 약속이 없고 UB 의 결과로 그렇게 보였을 뿐인 것에는 따로 표시하라 — ① `int a[4]` 에서 `a + 4` 를 만들어 비교하는 것은 된다 ② 배열의 범위 밖 첨자로 읽었더니 프로세스가 `SIGSEGV` 로 끝났다 ③ `malloc(5)` 로 받은 자리에 6바이트를 `strcpy` 해도 조용했다 ④ 16바이트 스택 배열에 25바이트를 쓰니 함수가 돌아갈 때 「stack smashing detected」로 끝났다 ⑤ 널 포인터는 어떤 객체의 주소와도 같지 않다 ⑥ 주소 0 에 `mmap` 을 청하니 거절됐다 ⑦ 범위 밖을 읽는 루프가 든 함수의 반환값이 최적화 수준을 올리자 달라졌다 ⑧ `SIGSEGV` 처리기가 돌아온 뒤의 동작은 정의되지 않는다.

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux.

10. (연결) ★ 세션의 이름을 바꾸는 함수가 아래처럼 쓰여 있다. 단위 테스트(`rename_session(0, "alice")` 류)는 통과하고 ASan 빌드로 돌려도 보고가 없다. 이 함수에서 범위를 넘을 수 있는 자리를 모두 찾아라. 루프의 `<=` 는 잘못인가? 17글자 이름으로 부르면 일반 빌드 · ASan 빌드 · UBSan 빌드에서 각각 무슨 일이 일어나겠는가? `slot` 이 `session_count` 와 같을 때는? 고친 함수를 써라.

```c
struct session { char name[16]; int is_admin; };

static struct session *sessions;
static int session_count;

int rename_session(int slot, const char *new_name) {
    if (slot > session_count) return -1;
    struct session *target = &sessions[slot];
    for (size_t i = 0; i <= strlen(new_name); i++)
        target->name[i] = new_name[i];
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux. `sessions` 는 다른 곳에서 `calloc(session_count, sizeof *sessions)` 로 받고 그 반환값은 검사하지 않는다고 하자. `slot` 과 `new_name` 은 밖에서 온다.

## 실행 환경

**환경** — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · 페이지 4096바이트 · 기본 `-std=c17 -Wall -Wextra -pedantic` · 셸 `LC_ALL=C`.

**핵심 확인 방법은 인덱스와 바이트 수를 한 칸씩 바꾼 실행** — 1번은 **죽기 시작하는 칸을 셈으로**, 3번은 **멈추는 줄이 쓴 줄과 다르다는 것**을 적어야 답이다.
끝 한 칸 뒤 포인터를 만드는 규칙과 널 역참조가 컴파일러에 따라 지워지는 실행은 묻지 않는다 — [15번 형제](../15-pointer-arithmetic-and-indexing/) (3)절과 [19번 형제](../19-void-pointer-null-pointer-and-null/) (9)절이 정본이다.
선행 — [15번 형제](../15-pointer-arithmetic-and-indexing/) · [16번 형제](../16-array-pointer-decay-and-function-parameters/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
