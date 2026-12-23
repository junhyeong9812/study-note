# c/syntax/55 — 엄격한 앨리어싱 규칙: 「**객체는 자기 타입으로 읽는다 — 다른 타입이 필요하면 바이트를 옮긴다**」 — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 객체의 타입은 무엇이고, 지금 어떤 타입의 lvalue 로 건드리나」** 를 먼저 적는다.
- **「표준이 정한 것」과 「이 판의 컴파일러가 한 것」을 갈라** 적어라. 규칙을 어긴 뒤에 나온 값은 전부 뒤쪽이다.
- 문항 끝마다 스스로 물어라 — 「**이 타입은 목록에 있나**」.
- `int` · `float` 는 4바이트, `long` · `long long` 은 8바이트, 리틀 엔디언이다.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ `s55a.c` 를 gcc `-O0` 과 gcc `-O2` 로 빌드해 돌리면 여섯 줄 가운데 두 빌드의 값이 **다른** 줄은 어느 것들인가? 값이 같은 줄들은 각각 표준의 허용 목록 가운데 어느 항목에 드는가?

```c
/* s55a.c */
#include <stdio.h>

struct box { int n; };

int via_unsigned(int *pi, unsigned *pt)      { *pi = 1; *pt = 2; return *pi; }
int via_uchar(int *pi, unsigned char *pt)    { *pi = 1; *pt = 2; return *pi; }
int via_box(int *pi, struct box *pt)         { *pi = 1; *pt = (struct box){2}; return *pi; }
int via_float(int *pi, float *pt)            { *pi = 1; *pt = 2; return *pi; }
int via_short(int *pi, short *pt)            { *pi = 1; *pt = 2; return *pi; }
long via_llong(long *pl, long long *pt)      { *pl = 1; *pt = 2; return *pl; }

int main(void) {
    int x;
    long y;
    printf("unsigned       %d\n", via_unsigned(&x, (unsigned *)&x));
    printf("unsigned char  %d\n", via_uchar(&x, (unsigned char *)&x));
    printf("struct box     %d\n", via_box(&x, (struct box *)&x));
    printf("float          %d\n", via_float(&x, (float *)&x));
    printf("short          %d\n", via_short(&x, (short *)&x));
    printf("long long      %ld\n", via_llong(&y, (long long *)&y));
    printf("sizeof(long)=%zu sizeof(long long)=%zu\n", sizeof(long), sizeof(long long));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · 리틀 엔디언 · `sizeof(long)` 과 `sizeof(long long)` 은 둘 다 8.

2. (왜) 아래 두 함수를 같은 객체의 주소 둘로 부른다 — `same_size(&y, (long long *)&y)` 와 `other_sign(&x, (unsigned *)&x)`. `long` 과 `long long` 은 이 환경에서 크기도 비트 표현도 같고, `int` 와 `unsigned` 는 같은 비트를 다른 값으로 읽는 사이다. 컴파일러가 「겹칠 수 없다」고 가정해도 되는 쪽은 어느 함수인가? 판정의 기준이 크기나 표현이 아니라면 무엇인가?

```c
long same_size(long *pl, long long *pt)   { *pl = 1; *pt = 2; return *pl; }
int  other_sign(int *pi, unsigned *pt)    { *pi = 1; *pt = 2; return *pi; }
```

조건 — gcc 13.3.0 · x86-64 Linux · `sizeof(long)` 과 `sizeof(long long)` 은 둘 다 8 · `sizeof(int)` 와 `sizeof(unsigned)` 는 둘 다 4.

3. (경계) ★ `s55b.c` 의 `main` 은 두 방향의 읽기를 한다 — `uint32_t` 객체 `word` 를 `unsigned char` 로 읽는 것, 그리고 `unsigned char` 배열 `packet` 을 `read_cast` 가 `uint32_t` 로 읽는 것. 둘 가운데 규칙 안인 쪽은 어느 것이고 다른 쪽은 왜 아닌가? 이 프로그램은 `-O0` 과 `-O2` 에서 같은 출력을 낸다 — 그 사실은 무엇을 말해 주고 무엇을 말해 주지 않나?

```c
/* s55b.c */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

uint32_t read_cast(const unsigned char *buf)   { return *(const uint32_t *)buf; }
uint32_t read_memcpy(const unsigned char *buf) { uint32_t v; memcpy(&v, buf, sizeof v); return v; }

int main(void) {
    uint32_t word = 0x11223344u;
    const unsigned char *bytes = (const unsigned char *)&word;
    printf("bytes of word : %02x %02x %02x %02x\n", bytes[0], bytes[1], bytes[2], bytes[3]);

    _Alignas(uint32_t) unsigned char packet[8] = { 0x44, 0x33, 0x22, 0x11, 0xdd, 0xcc, 0xbb, 0xaa };
    printf("read_cast     : 0x%08x\n", (unsigned)read_cast(packet + 4));
    printf("read_memcpy   : 0x%08x\n", (unsigned)read_memcpy(packet + 4));
    printf("read_memcpy+1 : 0x%08x\n", (unsigned)read_memcpy(packet + 1));
    return 0;
}
```

조건 — gcc 13.3.0 · clang 18.1.3 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · 리틀 엔디언.

4. (예측) `s55c.c` 에서 (가) · (나) · (다)의 줄이 끝난 직후 `block` 이 가리키는 객체의 유효 타입은 각각 무엇인가? (라)의 `store_then_read` 안에 있는 세 접근(저장 · 저장 · 읽기) 가운데 규칙을 어기는 것은 어느 것이고, `mixed` 줄은 gcc `-O0` 과 `-O2` 에서 각각 무엇을 찍나?

```c
/* s55c.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int store_then_read(int *pi, float *pf) { *pi = 1; *pf = 2.0f; return *pi; }

int main(void) {
    void *block = malloc(sizeof(float));
    if (!block) return 1;

    int *as_int = block;
    *as_int = 7;                               /* (가) */
    printf("int   %d\n", *as_int);

    float *as_float = block;
    *as_float = 1.5f;                          /* (나) */
    printf("float %.1f\n", *as_float);

    float source = 2.5f;
    memcpy(block, &source, sizeof source);     /* (다) */
    printf("float %.1f\n", *as_float);

    printf("mixed %d\n", store_then_read(block, block));   /* (라) */
    free(block);
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic` · `2.0f` 의 비트는 0x40000000(십진 1073741824).

5. (예측) `s55e.c` 를 gcc `-O2` 로 빌드해 돌리면 네 줄은 각각 1 과 2 가운데 무엇을 찍나? `two_tags` 와 `same_tag` 의 답이 갈리는 까닭, 그리고 union 을 쓴 마지막 호출이 어느 쪽과 같은지를 말하라.

```c
/* s55e.c */
#include <stdio.h>

struct meters  { int v; };
struct seconds { int v; };
union either   { struct meters m; struct seconds s; };

int two_tags(struct meters *pm, struct seconds *ps) { pm->v = 1; ps->v = 2; return pm->v; }
int same_tag(struct meters *pa, struct meters *pb)  { pa->v = 1; pb->v = 2; return pa->v; }
int int_field(struct meters *pm, int *pi)           { pm->v = 1; *pi = 2;   return pm->v; }

int main(void) {
    struct meters m;
    union either u;
    printf("two_tags  %d\n", two_tags(&m, (struct seconds *)&m));
    printf("same_tag  %d\n", same_tag(&m, &m));
    printf("int_field %d\n", int_field(&m, &m.v));
    printf("two_tags(union) %d\n", two_tags(&u.m, &u.s));
    return 0;
}
```

조건 — gcc 13.3.0 · clang 18.1.3 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic`.

6. (왜) ★ `s55d.c` 의 세 함수는 `dst` 의 타입만 다르다. gcc `-O2` 의 기계어에서 루프를 돌 때마다 `*len` 을 메모리에서 **다시 읽는** 함수는 어느 것들이고, 한 번만 읽는 함수는 어느 것인가? 그 차이를 「`dst[i] = 0` 이 무엇을 바꿀 수 있나」로 설명하라. `-fno-strict-aliasing` 을 주면 무엇이 달라지나?

```c
/* s55d.c */
void fill_int(int *dst, const int *len) {
    for (int i = 0; i < *len; i++) dst[i] = 0;
}
void fill_float(float *dst, const int *len) {
    for (int i = 0; i < *len; i++) dst[i] = 0;
}
void fill_uchar(unsigned char *dst, const int *len) {
    for (int i = 0; i < *len; i++) dst[i] = 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic -O2`.

7. (예측) `s55f.c` 를 gcc `-O2` 로 빌드해 돌리면 세 줄은 각각 1 과 1073741824 가운데 무엇을 찍나? 셋 가운데 표준 C 만으로 규칙 안에 있는 것은 어느 것이고, 나머지 둘은 각각 왜 표준의 보장이 아닌가?

```c
/* s55f.c */
#include <stdio.h>
#include <string.h>

typedef float __attribute__((__may_alias__)) float_any;

int plain(int *pi, float *pf)        { *pi = 1; *pf = 2.0f; return *pi; }
int marked(int *pi, float_any *pf)   { *pi = 1; *pf = 2.0f; return *pi; }
int by_memcpy(int *pi, void *where)  { float two = 2.0f; *pi = 1; memcpy(where, &two, sizeof two); return *pi; }

int main(void) {
    int x;
    printf("plain     %d\n", plain(&x, (float *)&x));
    printf("marked    %d\n", marked(&x, (float_any *)&x));
    printf("by_memcpy %d\n", by_memcpy(&x, &x));
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -Wall -Wextra` · `2.0f` 의 비트는 0x40000000(십진 1073741824).

8. (경계) `s55g.c` 의 세 함수는 같은 일을 세 꼴로 쓴 것이다. gcc 로 ① `-O0 -Wall -Wextra` ② `-O2 -Wall -Wextra` ③ `-O2 -Wall -Wextra -Wstrict-aliasing=2` ④ `-O2 -Wall -Wextra -Wstrict-aliasing=1` 로 컴파일하면 경고는 각각 몇 건인가? 수준의 숫자가 작아질수록 무엇을 얻고 무엇을 잃나? UBSan 과 ASan 은 이런 코드를 실행 중에 보고하나?

```c
/* s55g.c */
float direct(int x)            { return *(float *)&x; }
float two_step(int x)          { float *pf = (float *)&x; return *pf; }
float from_param(int *px)      { return *(float *)px; }
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -pedantic -c`.

9. (경계) 다음 여섯을 「표준의 목록 안(허용)」 / 「표준으로는 UB」 / 「표준으로는 UB 지만 이 컴파일러의 확장이나 플래그가 받아 주는 것」으로 나눠라 — ① `float` 객체를 `unsigned char *` 로 한 바이트씩 읽기 ② `int` 객체 `i` 를 `*(unsigned *)&i` 로 읽기 ③ `long` 객체 `l` 을 `*(long long *)&l` 로 읽기(둘 다 8바이트) ④ `unsigned char buf[4]` 를 `*(int *)buf` 로 읽기 ⑤ `int` 객체를 `__may_alias__` 속성이 붙은 `float` 타입의 포인터로 읽기 ⑥ `-fno-strict-aliasing` 으로 빌드한 프로그램에서 `int` 객체 `i` 를 `*(float *)&i` 로 읽기.

조건 — gcc 13.3.0 · x86-64 Linux · `int` 와 `float` 는 4바이트, `long` 과 `long long` 은 8바이트.

10. (연결) ★ 패킷을 받는 코드가 아래처럼 쓰여 있다. 테스트는 `-O0` 빌드에서 통과했고, `-Wall -Wextra` 는 0건이고, 테스트를 UBSan · ASan 빌드로 돌려도 보고가 없다. 이 코드가 규칙을 어기는 자리를 말하고, 세 가지 확인(테스트 · 경고 · sanitizer)이 왜 그것을 알려 주지 못하는지 설명하라. 고치는 길 셋(`memcpy` 로 옮기기 · union · `-fno-strict-aliasing`)이 각각 무엇을 요구하고 무엇을 남기는지 견줘라.

```c
struct header { uint32_t length; uint32_t kind; };

uint32_t packet_length(const unsigned char *buf) {
    const struct header *h = (const struct header *)buf;
    return h->length;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `buf` 는 호출하는 쪽에서 `unsigned char` 배열로 선언한 수신 버퍼의 주소다.

## 실행 환경

**환경** — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · 기본 `-std=c17 -Wall -Wextra -pedantic` · 셸 `LC_ALL=C`.

**핵심 확인 방법은 최적화 수준을 바꾼 실행과 기계어** — 1번은 **어느 줄이 갈리는지**를, 6번은 **어느 함수가 다시 읽는지**를 적어야 답이다.
`int` 를 `float *` 로 건드리는 위반 한 건을 최적화 수준별로 돌리는 것과 union 을 거친 읽기는 묻지 않는다 — [05번 형제](../05-explicit-casts-and-pointer-conversions/) (5)절과 [23번 형제](../23-union-and-the-boundary-of-type-punning/)가 정본이다.
선행 — [05번 형제](../05-explicit-casts-and-pointer-conversions/) · [23번 형제](../23-union-and-the-boundary-of-type-punning/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
