# c/syntax/55 — 엄격한 앨리어싱 규칙: 「**객체는 자기 타입으로 읽는다 — 다른 타입이 필요하면 바이트를 옮긴다**」 — 정리 (힌트)

이 주제는 두 형제가 넘긴 자리에서 시작한다. [05번 형제](../05-explicit-casts-and-pointer-conversions/) (5)절은 `int` 객체를 `float *` 로도 건드리는 함수가 `-O2` 부터 다른 값을 돌려주는 것을, [23번 형제](../23-union-and-the-boundary-of-type-punning/) (4)절은 같은 일을 union 을 거치면 허용된다는 것을 실행으로 보이고 둘 다 「규칙 자체는 55번」이라고 적었다. 여기서는 그 규칙을 편다 — 어떤 타입으로 읽는 것이 허용되는지(목록), 그 목록이 기대는 「유효 타입」이 무엇인지, 컴파일러가 이 규칙으로 무엇을 얻는지, 규칙 안에서 같은 일을 하는 길이 무엇인지다. 앞으로는 [54번 형제](../54-signed-integer-overflow/)가 연 축(미정의 동작)의 둘째 편이고, 뒤로는 목록의 56번(공간 위반) · 57번(시간 위반) · 58번(UB 를 잡는 도구)이 잇는다. 소스의 전체는 질문 글에 있고 여기는 필요한 줄만 싣는다.

핵심 확인 방법은 둘째와 셋째 — **최적화 수준을 바꾼 실행**과 **기계어**다. 이 규칙을 어긴 코드는 경고도 sanitizer 의 줄도 거의 남기지 않기 때문에, 「컴파일러가 무엇을 믿었나」는 `-O0` 과 `-O2` 의 값이 갈리는 자리와 읽기 명령이 사라진 자리로만 보인다.

## 이 주제가 쓰는 확인 방법

| 확인 방법 | 이 주제에서 | 상태 |
|---|---|---|
| ① 컴파일 진단 | gcc `-Wstrict-aliasing` 의 세 수준이 세 꼴 가운데 몇을 잡나((7)) | 씀 |
| ★ ② 실행 출력 | **핵심** — 타입 여섯 × 빌드 여섯의 격자((1)) | 씀 |
| ★ ③ 기계어(`objdump -d`) | **핵심** — 루프 안의 읽기가 남는 함수와 사라지는 함수((5)) | 씀 |
| ④ sanitizer | UBSan · ASan 은 조용하다. TypeSanitizer 는 이 판의 clang 에 없다((7)) | 씀(침묵) · 일부 돌리지 않음 |
| 시간 측정 | — | 해당 없음 — 읽기가 줄어든 것을 명령의 수로만 세고 시간은 재지 않았다 |

## 이 판

```text
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0
Ubuntu clang version 18.1.3 (1ubuntu1)
ldd (Ubuntu GLIBC 2.39-0ubuntu8.13) 2.39
x86_64 · 리틀 엔디언 · sizeof(int)=4 sizeof(float)=4 sizeof(long)=8 sizeof(long long)=8
```

`long` 과 `long long` 이 같은 8바이트라는 것이 (1)의 한 줄에 쓰인다. 값 1073741824 는 `2.0f` 의 비트(0x40000000)를 `int` 로 읽은 수다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

실행마다 달라지는 것은 없었다 — 아래의 값 · 경고의 수 · 기계어는 같은 판 · 같은 플래그로 두 번 돌려 같았다. 달라지는 축은 **빌드**다. 같은 소스가 `-O0` 과 `-O2` 에서, `-fno-strict-aliasing` 이 있을 때와 없을 때 다른 값을 낸다.

## 한눈에 — 쉽게 말하면

**엄격한 앨리어싱 규칙은 「서랍마다 내용물의 종류를 적은 딱지」다.**

- **서랍(객체)에는 종류(타입)가 적힌 딱지가 붙어 있고, 여는 사람은 그 종류의 물건이라고 믿고 꺼낸다.** → **객체는 유효 타입에 맞는 lvalue 로 접근한다**
- **「정수」 딱지와 「실수」 딱지가 붙은 두 서랍은 다른 서랍이라고 정리 담당(컴파일러)이 믿는다.** 그래서 실수 서랍에 무엇을 넣어도 정수 서랍을 다시 열어 보지 않는다. → **타입이 다르면 겹치지 않는다고 가정한다**
- **딱지를 무시하고 열어도 되는 사람이 하나 있다 — 낱개(바이트)로 세는 사람.** → **문자 타입의 예외**
- **딱지가 없는 빈 서랍(할당받은 메모리)은 처음 넣는 물건이 딱지를 정한다.** → **선언된 타입이 없는 객체의 유효 타입**

> **앨리어싱(aliasing)** — 서로 다른 두 식이 같은 객체를 가리키는 것.\
> 예: `int *p` 와 `int *q` 가 같은 `int` 를 가리킨다.

> **엄격한 앨리어싱 규칙(strict aliasing rule)** — 객체의 값은 정해진 몇 가지 타입의 lvalue 로만 접근해야 한다는 표준의 규칙. 「strict aliasing」은 표준의 낱말이 아니라 이 규칙에 기댄 최적화를 부르는 컴파일러 쪽 이름이다(GCC 의 플래그 `-fstrict-aliasing`).

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 세 질문을 둔다.

1. ★ **어떤 타입으로 읽는 것이 허용되나** — 크기가 같으면 되나, 부호만 다르면 되나, 구조체는, `char` 는.
2. **허용의 기준이 되는 「객체의 타입」은 어떻게 정해지나** — 선언이 없는 `malloc` 의 메모리는.
3. **컴파일러는 이 규칙으로 무엇을 얻고, 다른 타입으로 읽어야 할 때는 어떻게 쓰나.**

## 동작 방식

### (1) 허용 목록 — 여섯 타입으로 같은 객체를 건드리면

**언제 쓰나** — 포인터 캐스트를 보고 「이 타입으로 읽어도 되나」를 판정할 때. 기준은 크기가 아니라 목록이다.

```c
struct box { int n; };

int via_unsigned(int *pi, unsigned *pt)      { *pi = 1; *pt = 2; return *pi; }
int via_uchar(int *pi, unsigned char *pt)    { *pi = 1; *pt = 2; return *pi; }
int via_box(int *pi, struct box *pt)         { *pi = 1; *pt = (struct box){2}; return *pi; }
int via_float(int *pi, float *pt)            { *pi = 1; *pt = 2; return *pi; }
int via_short(int *pi, short *pt)            { *pi = 1; *pt = 2; return *pi; }
long via_llong(long *pl, long long *pt)      { *pl = 1; *pt = 2; return *pl; }
```

`main` 은 여섯 함수를 **같은 객체의 주소 둘**로 부른다 — `via_float(&x, (float *)&x)` 꼴이고 마지막만 `long y` 로 `via_llong(&y, (long long *)&y)` 다. 함수는 첫 포인터로 1 을 쓰고, 둘째 포인터로 2 를 쓰고, 첫 포인터로 다시 읽는다.

```text
===== s55a.c — 돌려받은 값. 타입 6 × 빌드 6 (모두 -std=c17 -Wall -Wextra -pedantic, 경고 0) =====
둘째 포인터     | gcc -O0     | gcc -O2 | gcc -O2 -fno-strict-aliasing | clang -O0   | clang -O2 | clang -O2 -fno-strict-aliasing
unsigned       | 2          | 2       | 2                            | 2          | 2         | 2
unsigned char  | 2          | 2       | 2                            | 2          | 2         | 2
struct box     | 2          | 2       | 2                            | 2          | 2         | 2
float          | 1073741824 | 1       | 1073741824                   | 1073741824 | 1         | 1073741824
short          | 2          | 1       | 2                            | 2          | 1         | 2
long long      | 2          | 1       | 2                            | 2          | 1         | 2
```

- ★ **위 세 줄은 어느 빌드에서도 2 이고, 아래 세 줄은 `-O2` 에서 1 이다.** 1 은 「둘째 포인터로 쓴 것이 첫 포인터의 객체를 바꿨을 리 없다」고 보고 다시 읽지 않은 값이다. 두 컴파일러가 같은 자리에서 갈렸다.
- **표준의 목록이 이 여섯을 가른다.** 객체의 저장된 값은 다음 타입의 lvalue 로만 접근해야 한다 — 객체의 유효 타입과 호환되는 타입, 그 타입에 한정자(`const` · `volatile`)가 붙은 판, 그 타입에 대응하는 부호 있는/없는 타입과 거기에 한정자가 붙은 판, 이런 타입을 멤버로 가진 집합체나 union 타입, 그리고 문자 타입(N3220 6.5.1). 목록의 각주는 이 목록의 뜻이 「객체가 앨리어싱될 수 있는 경우와 없는 경우를 정하는 것」이라고 적는다.
- **`unsigned` 는 부호만 다른 짝이라, `unsigned char` 는 문자 타입이라, `struct box` 는 `int` 를 멤버로 가진 집합체라 목록에 든다.** 컴파일러는 이 셋이 `int` 와 겹칠 수 있다고 보고 다시 읽는다.
- **`float` · `short` 는 목록에 없다.** `short` 는 `int` 와 같은 정수 계열이지만 「부호만 다른 짝」이 아니다.
- ★ **`long` 과 `long long` 은 이 판에서 크기도 표현도 같은데 목록에 없다.** 표준은 구현이 둘 이상의 기본 타입에 같은 표현을 주더라도 그것들은 서로 다른 타입이라고 적는다. 「크기가 같으니 괜찮다」가 틀리는 자리다.
- **목록 밖의 타입으로 접근하면 UB 다.** 이 문단은 제약 밖의 「shall」이고, 표준은 그런 요구를 어기면 동작이 정의되지 않는다고 적는다. `-O0` 의 값(2 · 1073741824)도 `-O2` 의 값(1)도 약속이 아니다.
- **GCC 문서의 요약도 같다** — 한 타입의 객체는 다른 타입의 객체와 같은 주소에 있지 않다고 가정하되 「unless the types are almost the same」이고, `unsigned int` 는 `int` 와 겹칠 수 있지만 `void*` 나 `double` 과는 아니며, 문자 타입은 어느 타입과도 겹칠 수 있다.

### (2) 문자 타입의 예외는 한쪽으로만 열려 있다

**언제 쓰나** — 바이트 버퍼(패킷 · 파일 · 직렬화)와 정수 사이를 오갈 때.

```c
uint32_t read_cast(const unsigned char *buf)   { return *(const uint32_t *)buf; }
uint32_t read_memcpy(const unsigned char *buf) { uint32_t v; memcpy(&v, buf, sizeof v); return v; }
```

`main` 은 `uint32_t word = 0x11223344u` 를 `const unsigned char *` 로 한 바이트씩 찍고, `uint32_t` 에 맞춰 정렬한 `unsigned char packet[8]`(`44 33 22 11 dd cc bb aa`)을 두 함수로 읽는다. 마지막 줄은 `read_memcpy(packet + 1)` 이다.

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 s55b.c -o x ; ./x (cc exit=0 · run exit=0) =====
bytes of word : 44 33 22 11
read_cast     : 0xaabbccdd
read_memcpy   : 0xaabbccdd
read_memcpy+1 : 0xdd112233
```

- **`uint32_t` 객체를 `unsigned char` 로 읽는 것은 목록의 마지막 줄(문자 타입)이 허락한다.** 어떤 객체든 바이트로 들여다볼 수 있고, `memcpy` 도 이 줄 위에 서 있다.
- ★ **거꾸로는 목록에 없다.** `packet` 은 `unsigned char` 배열로 **선언된** 객체이고, `*(const uint32_t *)buf` 는 그것을 `uint32_t` lvalue 로 읽는다. `uint32_t` 는 `unsigned char` 와 호환되지도, 부호만 다른 짝도, 그것을 담은 집합체도, 문자 타입도 아니다. 그래서 `read_cast` 는 UB 다. 예외는 「무엇이든 문자 타입으로 읽을 수 있다」이지 「문자 배열은 무엇으로든 읽을 수 있다」가 아니다.
- **그런데 이 판에서는 아무 차이가 나지 않았다.** 두 컴파일러의 `-O0` · `-O2` 네 빌드가 위와 같은 네 줄을 찍었고, 경고는 `-Wstrict-aliasing=1` 까지 내려도 0건, `-fsanitize=undefined,address` 를 더한 네 빌드도 같은 네 줄만 찍고 종료 코드 0 이었다. 「돌려 보니 된다」와 「규칙 안이다」가 갈리는 자리다 — (1)에서 값이 갈린 것은 컴파일러가 그 가정을 **쓸 기회가 있었기** 때문이고, 기회가 없으면 위반은 흔적을 남기지 않는다.
- **`read_memcpy` 는 규칙 안이고 기계어가 같다.**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 -c s55b.c -o b.o && objdump -d --no-show-raw-insn -M intel b.o | expand | awk '/<read_cast>:/,/ret/;/<read_memcpy>:/,/ret/' (exit=0) =====
0000000000000000 <read_cast>:
   0:   endbr64
   4:   mov    eax,DWORD PTR [rdi]
   6:   ret
0000000000000010 <read_memcpy>:
  10:   endbr64
  14:   mov    eax,DWORD PTR [rdi]
  16:   ret
```

- **`memcpy` 호출은 남지 않았다 — 두 함수 모두 읽기 명령 하나다.** [05번 형제](../05-explicit-casts-and-pointer-conversions/) (5)절이 `int` ↔ `float` 로 본 것과 같은 결과다. `memcpy` 쪽은 정렬이 맞지 않는 자리(`packet + 1`)에서도 쓸 수 있다 — 캐스트로 읽으면 그 자리는 정렬 위반이 하나 더 얹힌다(05번 (4)절).

### (3) 유효 타입 — `malloc` 으로 받은 메모리의 타입은 쓰는 쪽이 정한다

**언제 쓰나** — 할당받은 덩어리를 다른 타입으로 다시 쓸 때(풀 · 아레나 · 재사용 버퍼).

```c
int store_then_read(int *pi, float *pf) { *pi = 1; *pf = 2.0f; return *pi; }
```

```c
    void *block = malloc(sizeof(float));
    int *as_int = block;
    *as_int = 7;                               /* (가) */
    float *as_float = block;
    *as_float = 1.5f;                          /* (나) */
    float source = 2.5f;
    memcpy(block, &source, sizeof source);     /* (다) */
    printf("mixed %d\n", store_then_read(block, block));   /* (라) */
```

(가) · (나) · (다) 뒤에는 방금 쓴 타입으로 읽어 찍는다(전체는 질문 글).

```text
===== s55c.c — 네 빌드 (모두 -std=c17 -Wall -Wextra -pedantic, 경고 0 · run exit=0) =====
gcc   -O0 : int   7 | float 1.5 | float 2.5 | mixed 1073741824
gcc   -O2 : int   7 | float 1.5 | float 2.5 | mixed 1
clang -O0 : int   7 | float 1.5 | float 2.5 | mixed 1073741824
clang -O2 : int   7 | float 1.5 | float 2.5 | mixed 1
```

- **(1)의 목록은 「객체의 유효 타입」을 기준으로 삼는다.** 선언된 객체의 유효 타입은 선언된 타입이다. `int x` 는 무엇을 하든 `int` 다.
- ★ **할당받은 객체에는 선언된 타입이 없다**(표준의 각주). 그런 객체에 문자 타입이 아닌 lvalue 로 값을 **저장**하면 그 lvalue 의 타입이 유효 타입이 되고, 값을 바꾸지 않는 뒤의 접근에 그대로 적용된다.
- **그래서 (가) 뒤에는 `int`, (나) 뒤에는 `float` 다.** 같은 덩어리에 다른 타입으로 다시 저장하는 것은 허용되고 유효 타입이 바뀐다. 금지되는 것은 「저장으로 정해진 유효 타입에서 볼 때 (1)의 목록에 없는 타입으로 **읽는** 것」이다.
- **(다)의 `memcpy` 는 원본의 유효 타입을 옮긴다.** 표준은 선언된 타입이 없는 객체에 `memcpy` · `memmove` 로, 또는 문자 타입의 배열로 값을 복사해 넣으면 유효 타입이 복사해 온 객체의 유효 타입이 된다고 적는다. `source` 가 `float` 이므로 `float` 로 읽는 것이 맞다.
- **(라)는 저장 둘은 괜찮고 읽기가 위반이다.** `*pi = 1` 로 `int` 가 됐다가 `*pf = 2.0f` 로 `float` 가 된 객체를 `return *pi` 가 `int` 로 읽는다. `-O0` 은 1073741824, `-O2` 는 1 — (1)의 `float` 줄과 같은 갈림이다.

### (4) 태그가 다른 구조체 — 배치가 같아도 다른 타입이다

**언제 쓰나** — 모양이 같은 두 구조체를 포인터 캐스트로 바꿔 쓰고 싶어질 때.

```c
struct meters  { int v; };
struct seconds { int v; };
union either   { struct meters m; struct seconds s; };

int two_tags(struct meters *pm, struct seconds *ps) { pm->v = 1; ps->v = 2; return pm->v; }
int same_tag(struct meters *pa, struct meters *pb)  { pa->v = 1; pb->v = 2; return pa->v; }
int int_field(struct meters *pm, int *pi)           { pm->v = 1; *pi = 2;   return pm->v; }
```

`main` 은 `struct meters m` 하나로 `two_tags(&m, (struct seconds *)&m)` · `same_tag(&m, &m)` · `int_field(&m, &m.v)` 를 부르고, `union either u` 로 `two_tags(&u.m, &u.s)` 를 부른다.

```text
===== s55e.c — 여섯 빌드 (모두 -std=c17 -Wall -Wextra -pedantic, 경고 0 · run exit=0) =====
gcc   -O0                      : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
gcc   -O2                      : two_tags 1 | same_tag 2 | int_field 2 | two_tags(union) 1
gcc   -O2 -fno-strict-aliasing : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
clang -O0                      : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
clang -O2                      : two_tags 1 | same_tag 2 | int_field 2 | two_tags(union) 1
clang -O2 -fno-strict-aliasing : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
```

- **`struct meters` 와 `struct seconds` 는 멤버가 글자까지 같아도 호환되지 않는다.** 표준이 두 구조체 타입을 호환된다고 하는 조건에는 「같은 태그(tag — `struct` 뒤의 이름)로 선언됐다」가 들어 있다. `-O2` 의 `two_tags` 는 1 을 돌려줬다.
- **`same_tag` 는 같은 타입끼리라 겹칠 수 있고**, `int_field` 는 `int *` 가 구조체 안의 `int` 멤버를 가리킬 수 있어서 둘 다 다시 읽는다. 타입이 같은 포인터끼리 겹치지 않는다고 알리는 것은 이 규칙이 아니라 [33번 형제](../33-restrict-and-the-aliasing-contract/)의 `restrict` 다.
- **union 에 넣는 것만으로는 달라지지 않았다.** 두 멤버의 주소를 떼어 포인터로 넘긴 마지막 칸도 `-O2` 에서 1 이다. GCC 문서는 펀닝이 허용되는 것을 「provided the memory is accessed through the union type」 — 메모리를 union 타입을 거쳐 접근할 때로 적고, 멤버의 주소를 받아 포인터로 읽는 코드는 기대대로 되지 않을 수 있다고 적는다. union 을 거치는 읽기의 정본은 [23번 형제](../23-union-and-the-boundary-of-type-punning/)다.

### (5) 컴파일러는 이 규칙으로 무엇을 얻나 — 루프 밖으로 나가는 읽기

**언제 쓰나** — 「이 규칙은 왜 있나」 · 「`-fno-strict-aliasing` 을 켜면 무엇을 잃나」를 물을 때.

```c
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

세 함수는 `dst` 의 타입만 다르다. 루프 조건이 `*len` 을 읽는다.

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 -c s55d.c -o d.o && objdump -dr --no-show-raw-insn -M intel d.o | expand | awk '/<fill_int>:/,/ret/;/<fill_float>:/,/ret/' (exit=0) =====
0000000000000000 <fill_int>:
   0:   endbr64
   4:   mov    eax,DWORD PTR [rsi]
   6:   test   eax,eax
   8:   jle    1f <fill_int+0x1f>
   a:   xor    eax,eax
   c:   nop    DWORD PTR [rax+0x0]
  10:   mov    DWORD PTR [rdi+rax*4],0x0
  17:   add    rax,0x1
  1b:   cmp    DWORD PTR [rsi],eax
  1d:   jg     10 <fill_int+0x10>
  1f:   ret
0000000000000020 <fill_float>:
  20:   endbr64
  24:   mov    edx,DWORD PTR [rsi]
  26:   test   edx,edx
  28:   jle    38 <fill_float+0x18>
  2a:   shl    rdx,0x2
  2e:   xor    esi,esi
  30:   jmp    35 <fill_float+0x15>
                        31: R_X86_64_PLT32      memset-0x4
  35:   nop    DWORD PTR [rax]
  38:   ret
```

- **`fill_int` 는 돌 때마다 `*len` 을 메모리에서 다시 읽는다**(`1b` 의 `cmp DWORD PTR [rsi],eax`). `dst[i]` 도 `int`, `*len` 도 `int` 라서 `dst[i] = 0` 이 `*len` 을 바꿨을 수 있다 — 컴파일러는 그렇지 않다고 증명할 수 없다.
- ★ **`fill_float` 는 `*len` 을 한 번만 읽고(`24`), 루프 전체를 `memset` 호출 하나로 바꿨다**(`30` 의 `jmp` 에 붙은 재배치 `memset`). `float` 로 쓰는 것이 `int` 인 `*len` 을 바꿀 수 없다고 믿기 때문에 도는 횟수가 루프에 들어가기 전에 정해진다.
- ★ **`fill_uchar` 는 `fill_int` 와 같은 꼴이다** — 바이트를 하나 쓰고(`mov BYTE PTR [rdi+rax*1],0x0`) `*len` 을 다시 읽는다. 문자 타입은 무엇과도 겹칠 수 있으므로 (2)의 예외는 여기서 비용이 된다.
- **`-fno-strict-aliasing` 을 주면 `fill_float` 가 `fill_int` 의 꼴로 돌아갔다**(돌 때마다 `cmp DWORD PTR [rsi],eax`). clang `-O2` 도 `fill_float` 만 `memset` 으로 바꿨고 `-fno-strict-aliasing` 에서는 `memset` 이 사라졌다.
- **얼마나 빨라지는지는 재지 않았다.** 여기서 센 것은 읽기 명령이 루프 안에 있나 밖에 있나뿐이다.

### (6) 규칙 안에서 쓰는 길 — `memcpy` · union · `may_alias` · `-fno-strict-aliasing`

**언제 쓰나** — 다른 타입으로 읽어야 하는 일이 실제로 있을 때(비트 패턴 보기 · 버퍼 파싱).

```c
typedef float __attribute__((__may_alias__)) float_any;

int plain(int *pi, float *pf)        { *pi = 1; *pf = 2.0f; return *pi; }
int marked(int *pi, float_any *pf)   { *pi = 1; *pf = 2.0f; return *pi; }
int by_memcpy(int *pi, void *where)  { float two = 2.0f; *pi = 1; memcpy(where, &two, sizeof two); return *pi; }
```

`main` 은 셋 다 `int x` 하나의 주소 둘로 부른다.

```text
===== s55f.c — 여섯 빌드 (모두 -std=c17 -Wall -Wextra, 경고 0 · run exit=0) =====
gcc   -O0                      : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
gcc   -O2                      : plain 1          | marked 1073741824 | by_memcpy 1073741824
gcc   -O2 -fno-strict-aliasing : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
clang -O0                      : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
clang -O2                      : plain 1          | marked 1073741824 | by_memcpy 1073741824
clang -O2 -fno-strict-aliasing : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
```

- ★ **`memcpy` 가 표준 C 의 답이다.** 바이트를 옮기는 것은 문자 타입의 접근이라 어느 타입의 객체에나 할 수 있다. `by_memcpy` 는 여섯 빌드에서 같은 값을 냈고, (2)에서 보았듯 최적화한 빌드에는 호출이 남지 않는다.
- **union 은 C 에서 허용되는 둘째 길이다** — 한 멤버에 쓰고 다른 멤버로 읽는다. 다만 (4)의 마지막 칸처럼 union 타입을 거친 접근이어야 하고, C++ 에서는 허용되지 않는다([23번 형제](../23-union-and-the-boundary-of-type-punning/)).
- **`__may_alias__` 는 GNU 확장이다.** GCC 문서는 이 속성이 붙은 타입의 포인터로 하는 접근을 타입에 기댄 앨리어스 분석에서 빼고 「treated like having a character type」 — 문자 타입처럼 다룬다고 적는다. `marked` 는 `-O2` 에서도 다시 읽었다. clang 도 받았다(이 판에서 같은 값).
- **`-fno-strict-aliasing` 은 가정 자체를 끈다.** GCC 문서는 `-fstrict-aliasing` 이 `-O2` · `-O3` · `-Os` 에서 켜진다고 적는다. Clang 18.1 의 사용자 설명서는 clang 에서 이 가정이 「turned on by default for all optimization levels」라고 적는다(이 판의 clang `-O0` 은 그래도 다시 읽은 값을 냈다). 끄면 `plain` 이 `-O0` 의 값으로 돌아오고 (5)의 최적화도 함께 꺼진다. 표준으로는 여전히 UB 인 코드이고, 이 플래그를 준 빌드에서만 컴파일러가 그 가정을 쓰지 않을 뿐이다. 리눅스 커널의 최상위 `Makefile` 에는 `KBUILD_CFLAGS += -fno-strict-aliasing` 줄이 있다.

### (7) 도구가 보는 것과 못 보는 것 — `-Wstrict-aliasing` 의 세 수준과 TypeSanitizer

**언제 쓰나** — 큰 코드에서 위반을 찾아야 할 때. 무엇을 믿을 수 없는지를 먼저 안다.

```c
float direct(int x)            { return *(float *)&x; }
float two_step(int x)          { float *pf = (float *)&x; return *pf; }
float from_param(int *px)      { return *(float *)px; }
```

세 함수는 같은 위반을 세 꼴로 쓴 것이다 — 한 식 안에서, 두 문장에 걸쳐, 넘겨받은 포인터로.

```text
===== s55g.c — 경고의 수 (-std=c17 -pedantic -c) =====
cc    | 최적화 | 경고 플래그                         | 경고
gcc   | -O0   | -Wall -Wextra                      | 0
gcc   | -O0   | -Wall -Wextra -Wstrict-aliasing=1  | 0
gcc   | -O2   | -Wall -Wextra                      | 1  (direct)
gcc   | -O2   | -Wall -Wextra -Wstrict-aliasing=2  | 2  (direct · two_step)
gcc   | -O2   | -Wall -Wextra -Wstrict-aliasing=1  | 3  (direct · two_step · from_param)
clang | -O0   | -Wall -Wextra -Wstrict-aliasing=1  | 0
clang | -O2   | -Wall -Wextra -Wstrict-aliasing=1  | 0
```

- **`-Wall` 이 켜는 것은 수준 3 이고, 한 식 안의 꼴 하나만 잡았다.** GCC 문서는 수준 3 이 「the common pun+dereference pattern」 `*(int*)&some_float` 를 다룬다고 적고, 이 경고가 「does not catch all cases」라고 적는다. 최적화를 켜면 여러 문장에 걸친 꼴도 뒤쪽 단계에서 본다고 적지만, 이 판에서 `two_step` 과 `from_param` 은 수준 3 에 걸리지 않았다. (1)의 `s55a.c` 는 `-Wall -Wextra` 로 0건이었다 — 캐스트가 호출하는 쪽에, 역참조가 함수 안에 있어서다.
- **수준을 내리면 더 잡고 더 틀린다.** 수준 1 은 「very few false negatives」지만 「many false positives」라고 문서가 적는다. `s55a.c` 를 `-Wstrict-aliasing=2` 로 컴파일하면 4건이 나오는데, 그 하나는 (1)에서 **목록 안**이던 `struct box` 줄(`might break`)이다.
- **`-O0` 에서는 0건이다.** 이 경고는 `-fstrict-aliasing` 이 켜져 있을 때만 움직인다고 문서가 적는다. 디버그 빌드의 경고 0 은 아무것도 말해 주지 않는다.
- **수준 1 도 모두 잡지는 않는다.** (2)의 `read_cast` 처럼 `unsigned char *` 를 캐스트해 읽는 꼴은 수준 1 에서도 0건이었다.
- **clang 18.1 은 표의 두 조합에서 0건이었다.** Clang 18.1 의 진단 목록은 `-Wstrict-aliasing` 과 `=1` · `=2` 를 「exists for GCC compatibility, and has no effect in Clang」이라고 적는다 — 받기만 하고 아무 일도 하지 않는 플래그다.
- **UBSan 과 ASan 은 이 위반을 보지 않는다.** `s55a.c` 를 `-O2 -fsanitize=undefined,address` 로 돌리면 두 컴파일러 모두 보고 없이 종료 코드 0 이었다. 잘못된 주소도 범위 밖의 값도 아니기 때문이다.
- **이 위반만 보는 sanitizer 는 따로 있다 — clang 의 TypeSanitizer(`-fsanitize=type`).** Clang 20.1 의 릴리스 노트가 「an experimental Type Sanitizer」를 들였다고 적고, 문서의 예는 `READ of size 4 … with type float accesses an existing object of type int` 꼴의 줄을 보인다. **이 판에서는 돌리지 않았다** — clang 18.1.3 은 `unsupported argument 'type' to option '-fsanitize='` 로 거절했다.

## 문법 — 형태와 규칙

### 형태

```c
/* UB — 목록 밖의 타입으로 읽는다 */
float f = *(float *)&i;                 /* i 는 int */

/* 표준 C — 바이트를 옮긴다 */
float g;
memcpy(&g, &i, sizeof g);

/* 표준 C(C++ 는 아님) — union 을 거친다 */
union { int i; float f; } u = { .i = i };
float h = u.f;

/* GNU C — 문자 타입처럼 다뤄 달라고 표시한다 */
typedef float __attribute__((__may_alias__)) float_any;
float k = *(float_any *)&i;
```

위 넷은 형태를 보이는 조각이다. 아래 셋을 `i` 가 1073741824 인 한 함수에 넣어 gcc 와 clang 의 `-O2` 로 돌리니 `g` · `h` · `k` 가 모두 2.0 이었다. 이 절 밖의 출력은 (1) ~ (7)의 파일에서 받은 것이다.

### 금지 사례 — 어느 것이 무슨 층인가

| 쓴 꼴 | 진단 · 도구 | 층 | 절 |
|---|---|---|---|
| `*(float *)&i`(`i` 는 `int`) | gcc `-O2 -Wall` 1건 · clang 0건 | UB | (7) |
| `int` 객체를 함수 안에서 `float *` · `short *` 로 접근 | 경고 0 · UBSan · ASan 침묵 | UB | (1) |
| `long` 객체를 `long long *` 로 접근(크기 같음) | 경고 0 | UB | (1) |
| `unsigned char` 배열을 `*(uint32_t *)buf` 로 읽기 | 경고 0 · 이 판에서 값도 같음 | UB | (2) |
| `struct seconds *` 로 `struct meters` 객체 접근 | 경고 0 | UB | (4) |
| `malloc` 덩어리에 `float` 를 저장한 뒤 `int` 로 읽기 | 경고 0 | UB | (3) |
| `int` 객체를 `unsigned *` · `unsigned char *` 로 접근 | — | 허용(목록 안) | (1) |
| `malloc` 덩어리에 `int` 로 쓰고 나서 `float` 로 **다시 저장** | — | 허용(유효 타입이 바뀐다) | (3) |

### 규칙 불릿

- ★ **기준은 크기가 아니라 목록이다.** 호환 타입 · 한정자가 붙은 판 · 부호만 다른 짝 · 그것을 담은 집합체나 union · 문자 타입.
- **문자 타입의 예외는 「문자 타입으로 읽기」 쪽으로만 열려 있다.**
- **선언된 객체의 타입은 바뀌지 않고, 할당받은 객체의 타입은 마지막 저장이 정한다.**
- ★ **다른 타입으로 읽어야 하면 `memcpy` 로 바이트를 옮긴다.**
- **`-O0` 의 통과 · 경고 0 · sanitizer 의 침묵은 이 규칙에 대해 아무것도 보증하지 않는다.**

## 어디서 틀리나

### 1. 「크기와 비트 배치가 같으면 같은 타입이나 마찬가지다」

`long` 과 `long long` 은 이 판에서 둘 다 8바이트지만 (1)의 격자에서 `-O2` 가 1 을 냈다. 멤버가 같은 두 구조체도 (4)에서 같았다. 표준이 보는 것은 표현이 아니라 타입의 이름표다.

### 2. 「`char` 버퍼는 무엇으로 읽어도 된다」

예외의 방향이 반대다. 어떤 객체든 문자 타입으로 읽을 수 있지만, `unsigned char` 배열로 선언된 객체를 `uint32_t` 로 읽는 것은 목록에 없다((2)). 버퍼에서 정수를 꺼낼 때는 `memcpy` 다.

### 3. 「테스트가 통과했고 경고도 없으니 괜찮다」

(1)의 위반은 `-O0` 에서 기대한 값을 내고, `-Wall -Wextra` 로 0건이고, UBSan · ASan 이 조용하다. (2)의 위반은 `-O2` 에서도 값이 같았다. 이 규칙의 위반은 컴파일러가 그 가정을 쓸 기회를 얻는 날 — 인라인 · 컴파일러 판 · 플래그가 바뀌는 날 드러난다.

### 4. 「`-fno-strict-aliasing` 을 켜면 고친 것이다」

그 플래그는 빌드의 성질이지 코드의 성질이 아니다. 같은 소스를 플래그 없이 빌드하는 곳(다른 프로젝트에 복사된 파일 · 헤더의 인라인 함수)에서는 다시 UB 다. 그리고 (5)에서 본 읽기 줄이기를 프로그램 전체에서 함께 끈다.

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | 접근이 허용되는 lvalue 타입의 목록 · 유효 타입의 규칙(선언된 타입 / 저장이 정함 / `memcpy` 가 옮김) · 기본 타입은 표현이 같아도 서로 다른 타입 · 태그가 다른 구조체는 호환되지 않음 · 문자 타입으로는 무엇이든 읽을 수 있음 | N3220 6.5.1 · 서로 다른 기본 타입은 타입 절 · 태그는 호환 타입 절 |
| **구현 정의** | 문서화 의무 | `long` 과 `long long` 의 크기가 같다는 것 · 바이트의 순서((2)의 `44 33 22 11`) | 「이 판」 |
| **컴파일러 구현** | 이 판이 한 것 | `-fstrict-aliasing` 이 `-O2` · `-O3` · `-Os` 에서 켜짐(GCC 문서) · clang 은 모든 최적화 수준에서 기본으로 켜 둠(Clang 문서) · `-fno-strict-aliasing` · `__may_alias__` · `-Wstrict-aliasing` 의 세 수준 · `fill_float` 를 `memset` 으로 바꾼 것 · `memcpy` 호출을 읽기 명령 하나로 줄인 것 | (5) · (6) · (7) |
| **미명시** | 몇 가지 중 하나 | 해당 없음 | — |
| ★ **UB** | 아무 일이나 | 목록 밖의 타입으로 접근하는 것 전부 — 「`-O0` 에서는 2」 · 「`-O2` 에서는 1」 · 「버퍼를 캐스트로 읽어도 값이 같았다」는 전부 이 판의 관찰이지 약속이 아니다 | (1) · (2) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 비트 패턴을 다른 타입으로 보기 | `memcpy` | `*(float *)&i` |
| 바이트 버퍼에서 정수 · 구조체 꺼내기 | `memcpy`(정렬이 안 맞는 자리도 된다) | `*(uint32_t *)buf` · `(struct header *)buf` |
| 객체의 바이트 들여다보기(덤프 · 해시) | `unsigned char *` | — |
| C 만 쓰는 코드에서 두 표현을 오가기 | union 을 거친 접근 | union 멤버의 주소를 떼어 넘기기 |
| gcc · clang 고정 · 벡터 타입 류 | `__may_alias__` | 이식할 코드에 |
| 고칠 수 없는 옛 코드 전체 | `-fno-strict-aliasing` | 새 코드의 대책으로 |
| 바이트를 쓰는 뜨거운 루프 | 루프 조건의 값을 지역 변수에 받아 두기 | `unsigned char *` 로 쓰면서 포인터 너머의 길이를 매번 읽기 |

마지막 줄의 「지역 변수에 받아 두기」는 (5)에서 `fill_uchar` 가 다시 읽는 까닭에서 끌어낸 것이다. `int n = *len;` 으로 받아 두고 `i < n` 으로 도는 판을 gcc `-O2` 로 컴파일하니 `*len` 을 한 번만 읽고 `memset` 호출로 바뀌었다.

## 핵심 문장

1. ★ **객체의 값은 목록에 든 타입의 lvalue 로만 접근한다 — 호환 타입 · 한정자가 붙은 판 · 부호만 다른 짝 · 그것을 담은 집합체나 union · 문자 타입. 그 밖은 UB 다.**
2. **기준은 크기가 아니다 — 8바이트로 같은 `long` 과 `long long`, 멤버가 같은 두 구조체도 `-O2` 에서 갈렸다.**
3. **문자 타입의 예외는 한쪽이다 — 무엇이든 바이트로 읽을 수 있지만 바이트 배열을 다른 타입으로 읽을 수는 없다.**
4. **할당받은 메모리의 유효 타입은 마지막 저장이 정하고 `memcpy` 는 원본의 타입을 옮긴다.**
5. ★ **컴파일러는 이 규칙으로 「타입이 다르면 겹치지 않는다」를 얻어 읽기를 루프 밖으로 뺀다. 다른 타입으로 읽어야 하면 `memcpy` 다 — 최적화한 빌드에 호출이 남지 않았다.**
6. **`-O0` 의 통과 · `-Wall` 의 0건 · UBSan 과 ASan 의 침묵은 이 위반이 없다는 뜻이 아니다.**

## 관련 자료

- [05번 형제 — 명시적 캐스트와 포인터 변환](../05-explicit-casts-and-pointer-conversions/) (5)절 — `int` ↔ `float` 위반을 다섯 최적화 수준으로, `-O2` 기계어의 한 줄 차이, `memcpy` 와 캐스트의 기계어 대조. 그쪽은 **캐스트가 규칙을 어기는 자리**, 여기는 **규칙의 목록과 유효 타입**.
- [23번 형제 — `union` 과 타입 펀닝의 경계](../23-union-and-the-boundary-of-type-punning/) — union 을 거친 읽기가 C 에서 허용되고 C++ 에서는 아니라는 것.
- [33번 형제 — `restrict` 와 앨리어싱 계약](../33-restrict-and-the-aliasing-contract/) — **타입이 같은** 포인터끼리 겹치지 않는다는 것을 사람이 약속하는 쪽. 이 규칙은 타입이 다를 때만 말한다.
- [50번 형제 — `<string.h>` 메모리 함수](../50-string-h-memory-functions-memcpy-memmove-memset-memcmp/) — `memcpy` 의 계약(겹치면 안 된다).
- [37번 형제 — `malloc` · `calloc` · `realloc` · `free`](../37-malloc-calloc-realloc-free/) — 할당받은 객체의 수명. 여기는 그 객체의 **타입**만 본다.
- [54번 형제 — 부호 있는 정수 오버플로](../54-signed-integer-overflow/) — 같은 축의 앞 편. 「UB 뒤의 값은 약속이 아니다」 · 「검사가 지워진다」가 같은 뿌리다.
- [`cs/language/20` — 미정의 동작과 메모리 안전](../../../../cs/language/20-undefined-behavior-and-memory-safety/) — 컴파일러가 「UB 는 없다」로 추론하는 원리의 정본.
- [C++ 03번 — 네 가지 캐스트 연산자](../../../cpp/syntax/03-four-cast-operators/) — `reinterpret_cast` 가 같은 규칙에 걸리는 자리.

## 용어 풀이

> **유효 타입(effective type)** — 접근이 허용되는지를 판정할 때 그 객체의 타입으로 치는 것. 선언된 객체는 선언된 타입, 할당받은 객체는 마지막으로 저장한 lvalue 의 타입(또는 `memcpy` 로 옮겨 온 원본의 타입).

> **호환 타입(compatible type)** — 표준이 「같은 타입으로 쳐도 된다」고 정한 관계. 같은 타입이면 호환되고, 구조체는 같은 태그로 선언돼야 한다.

> **타입 펀닝(type punning)** — 한 타입으로 저장한 비트를 다른 타입으로 읽는 것.

> **TBAA(type-based alias analysis)** — 타입을 보고 「이 둘은 겹칠 수 없다」를 판정하는 컴파일러의 분석. GCC 문서의 `may_alias` 항목이 「type-based alias analysis」라고 쓰고, clang 의 TypeSanitizer 문서가 줄여서 TBAA 라고 쓴다.

> **`-fstrict-aliasing` / `-fno-strict-aliasing`** — 그 분석을 켜고 끄는 플래그.

## 더 들어가면

- **union 과 「공통 앞부분」** — 표준은 union 이 앞부분을 공유하는 구조체 여럿을 담고 있으면, union 의 완성된 타입 선언이 보이는 곳 어디서나 그 공통 부분을 들여다보는 것을 허락한다고 적는다(union 을 거쳐 읽는 예는 [23번 형제](../23-union-and-the-boundary-of-type-punning/) (5)절). (4)의 마지막 칸은 선언이 보이는 자리에서 멤버의 주소로 **쓰고** 읽었고 두 컴파일러는 1 을 냈다. 표준의 이 문장과 컴파일러의 동작 사이를 어떻게 읽어야 하는지는 여기서 가르지 못했다.
- **`uint8_t` 는 문자 타입인가** — 이 판의 glibc 헤더는 `uint8_t` 를 `unsigned char` 의 typedef 로 둔다(전처리 결과로 확인). 그러면 예외도 비용((5))도 `unsigned char` 와 같다. 다른 구현에서도 그런지는 확인하지 않았다.
- **TypeSanitizer 를 실제로 돌려 보기** — clang 20 이상이 있어야 한다. 20.1 의 문서는 아직 실험 단계라 실행 속도와 메모리에 큰 영향을 줄 수 있고, 위반을 찾아도 프로그램을 멈추지 않는다고 적는다.
- **소켓 주소 구조체처럼 표준 라이브러리 밖의 API 가 요구하는 캐스트** — 이 편에서 다루지 않았다.

## 실행 환경

**기준 소스** — C23 대응 공개 초안 [**N3220**](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf)에서 다음 문장을 본문에서 직접 찾아 읽었다 — 6.5.1 의 목록 문단 「**An object shall have its stored value accessed only by an lvalue expression that has one of the following types:**」과 그 여섯 항목(「a type compatible with the effective type of the object」 … 「an aggregate or union type that includes one of the aforementioned types among its members」 · 「a character type」) · 그 각주 「**The intent of this list is to specify those circumstances in which an object can or cannot be aliased.**」 · 같은 절의 유효 타입 문단(「**If a value is stored into an object having no declared type through an lvalue having a type that is not a non-atomic character type, then the type of the lvalue becomes the effective type of the object for that access and for subsequent accesses that do not modify the stored value.**」과 `memcpy` · `memmove` 문장)과 각주 「**Allocated objects have no declared type.**」 · 타입 절의 「**Even if the implementation defines two or more basic types to have the same representation, they are nevertheless distinct types.**」 · 호환 타입 절의 「declared with the same tag」 · 적합성 절의 「**If a "shall" or "shall not" requirement that appears outside of a constraint or runtime-constraint is violated, the behavior is undefined.**」 · 구조체와 union 멤버 절의 공통 앞부분 문단(「anywhere that a declaration of the completed type of the union is visible」).
[GCC 13.3 — Optimize Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Optimize-Options.html)(`-fstrict-aliasing` — 요약 문장 · union 의 세 예 · 켜지는 수준) · [Warning Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Warning-Options.html)(`-Wstrict-aliasing` 과 세 수준) · [Common Type Attributes](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Common-Type-Attributes.html)(`may_alias`) · [Clang 18.1 — User's Manual](https://releases.llvm.org/18.1.0/tools/clang/docs/UsersManual.html)(「Strict Aliasing」 절) · [Clang 18.1 — Diagnostic flags](https://releases.llvm.org/18.1.0/tools/clang/docs/DiagnosticsReference.html)(`-Wstrict-aliasing`) · [Clang 20.1 — Release Notes](https://releases.llvm.org/20.1.0/tools/clang/docs/ReleaseNotes.html)(Sanitizers 항목) · [Clang 20.1 — TypeSanitizer](https://releases.llvm.org/20.1.0/tools/clang/docs/TypeSanitizer.html) · [리눅스 커널 최상위 `Makefile`](https://github.com/torvalds/linux/blob/master/Makefile)(`-fno-strict-aliasing` 줄 — 2026-12-23 의 master).
**표준 조항 번호는 6.5.1 하나만 적었다**(N3220 의 번호다 — 옛 판에서는 번호가 다르다). 나머지는 문장으로 찾을 수 있게 인용했다.
**실행 검증** — 이 문서의 출력 · 경고의 수 · 기계어는 「이 판」의 버전에서 실제로 돌려 받은 것이다. 기본은 `-std=c17 -Wall -Wextra -pedantic`, 셸은 `LC_ALL=C`. (1) · (3) · (4) · (6) · (7)의 격자는 빌드마다 컴파일하고 돌린 출력을 한 표로 모은 요약이다(값은 그대로). (6)의 `s55f.c` 는 GNU 속성을 쓰므로 `-pedantic` 을 뺐다.
**버전** — 목록과 유효 타입의 문장은 C23 초안(N3220) 기준이다. 옛 판과 무엇이 달라졌는지는 원문을 열지 않아 적지 않았다. TypeSanitizer 는 Clang 20.1 릴리스 노트에 「experimental」로 적혀 있다.
**경계** — 캐스트가 이 규칙을 어기는 자리와 `memcpy` 의 비용은 [05번 형제](../05-explicit-casts-and-pointer-conversions/), union 을 거친 펀닝은 [23번 형제](../23-union-and-the-boundary-of-type-punning/), `restrict` 는 [33번 형제](../33-restrict-and-the-aliasing-contract/)가 정본이다. 여기는 **어떤 타입으로 접근하는 것이 허용되고 그 기준이 되는 타입이 어떻게 정해지나**만 본다.
선행 — [05번 형제](../05-explicit-casts-and-pointer-conversions/) · [23번 형제](../23-union-and-the-boundary-of-type-punning/).
