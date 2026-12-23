# c/syntax/56 — 공간 위반 — 범위 밖 접근과 널 역참조: 「**경계를 넘은 접근은 성공할 수 있다 — 막는 것은 접근하기 전의 검사뿐이다**」 — 정리 (힌트)

이 주제는 여러 형제가 넘긴 자리에서 시작한다. [15번 형제](../15-pointer-arithmetic-and-indexing/) (3)절은 끝 한 칸 뒤를 읽은 프로그램이 값을 찍고 종료 코드 0 으로 끝난 것을 보이고 「경계 밖 접근이 성공할 수 있다는 것은 56번이 정본」이라고 적었다. [19번 형제](../19-void-pointer-null-pointer-and-null/) (9)절은 널 역참조가 컴파일러와 최적화 수준에 따라 죽기도 하고 살기도 하는 것을 보이고 「왜 죽었나 · 어떤 실패 계급인가」를 이 편으로 넘겼다. 여기서는 그 둘을 편다 — 경계를 넘은 읽기와 쓰기가 **무엇을 만드나**, 죽는다면 **누가 죽이나**, 그런 접근을 만드는 반복 조건은 어떤 꼴인가다. [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/)이 연 축(미정의 동작)의 셋째 편이고, 뒤로는 목록의 57번(시간 위반 — 해제 후 사용)과 58번(UB 를 잡는 도구)이 잇는다. 소스는 질문 글의 해당 질문에 그 질문이 쓰는 만큼 실려 있고 여기는 필요한 줄만 싣는다.

핵심 확인 방법은 둘째 — **인덱스와 바이트 수를 한 칸씩 바꾼 실행**이다. 같은 위반이 어느 칸에서는 값을 찍고 어느 칸에서는 죽는데, 그 경계가 배열의 끝이 아닌 다른 곳에 있다는 것이 이 편의 내용이다.

## 이 주제가 쓰는 확인 방법

| 확인 방법 | 이 주제에서 | 상태 |
|---|---|---|
| ① 컴파일 진단 | 네 반복 조건 가운데 경고가 나는 것과 빌드((3)) · 항상 참이 된 검색의 경고 0건((4)) | 씀 |
| ★ ② 실행 출력 | **핵심** — 자리 셋 × 인덱스((1)) · 넘겨 쓴 바이트 수((2)) · 널에서의 거리((5)) | 씀 |
| ③ 기계어(`objdump -d`) | 검색 함수가 명령 둘로 줄어든 것((4)) | 씀 |
| ④ sanitizer | UBSan 과 ASan 이 일곱 위반 가운데 무엇을 놓치나((7)) | 씀 |
| 시간 측정 | — | 해당 없음 |

## 이 판

```text
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0
Ubuntu clang version 18.1.3 (1ubuntu1)
ldd (Ubuntu GLIBC 2.39-0ubuntu8.13) 2.39
x86_64 · Linux 7.0 · 페이지 4096바이트 · sizeof(int)=4 · /proc/sys/vm/mmap_min_addr = 65536
```

종료 코드 139 는 128 + 11(SIGSEGV), 134 는 128 + 6(SIGABRT)이다. 셸(bash)은 신호 N 으로 끝난 명령의 종료 상태를 128 + N 으로 적는다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

- **달라지는 것** — 스택에서 범위 밖을 읽은 값, 정적 배열의 앞쪽(`[-1]`)을 읽은 값, (6)의 `upper_only(-1)` 이 돌려준 값. 주소가 실행마다 바뀌기 때문이다. 표에는 `(실행마다 다른 값)` 으로 적었다.
- **달라지지 않은 것** — 종료 코드, 죽기 시작하는 인덱스(정적 배열과 힙), 넘겨 쓴 바이트 수와 증상의 짝, 경고의 수. 표의 칸마다 두 번 이상 돌려 같았다.
- **빌드에 따라 달라지는 것** — (2)와 (3)의 결과는 컴파일러와 최적화 수준마다 다르다. 그 차이가 이 편의 내용 가운데 하나다.

## 한눈에 — 쉽게 말하면

**배열은 「번호표만 있고 칸막이는 없는 사물함 줄」이다.**

- **4번까지 받은 사람이 5번 문을 열어도 문은 열린다.** 그 칸은 남의 것이거나 빈 칸일 뿐이다. → **범위 밖 읽기는 값을 돌려준다**
- **경비원은 건물(페이지)의 출입구에만 서 있다.** 건물 안에서 남의 칸을 여는 것은 보지 못하고, 건물 밖으로 나가려 할 때만 막는다. → **읽기가 죽는 것은 배열 밖이어서가 아니라 매핑되지 않은 페이지에 닿아서다**
- **남의 칸에 물건을 넣으면 그 칸의 주인이 나중에 열어 보고 놀란다.** → **쓴 자리와 증상이 나는 자리가 다르다**
- **0번지는 「아무도 살지 않는 건물」이라 대개 경비원이 막는다.** 다만 0번지에서 멀리 걸어가면 사람이 사는 건물이 나온다. → **널 역참조가 죽는 것은 운영체제의 배려이고, 널 + 큰 오프셋은 그 밖이다**

> **공간 위반(spatial violation)** — 객체가 차지한 범위 밖의 메모리를 건드리는 것. 수명이 끝난 객체를 건드리는 시간 위반과 나란한 말이다(네 축의 분류는 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)).

> **오프바이원(off-by-one)** — 경계가 한 칸 어긋난 것. `<` 를 `<=` 로 쓰는 꼴이 대표다.

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 세 질문을 둔다.

1. ★ **경계를 넘은 접근은 왜 죽지 않나 — 죽는 경계는 어디에 있나.**
2. **죽지 않은 접근은 무엇을 남기나** — 읽기와 쓰기, 그리고 컴파일러가 하는 일.
3. **어떤 반복 조건이 한 칸을 넘기고, 넘기지 않으려면 무엇을 쓰나.**

## 동작 방식

### (1) 범위 밖 읽기 — 죽고 사는 것은 배열이 아니라 페이지가 정한다

**언제 쓰나** — 「범위를 넘으면 Segmentation fault 가 난다」고 믿고 테스트 통과를 근거로 삼으려 할 때.

```c
static int in_static[4] = {10, 20, 30, 40};
    /* main 안 */
    int in_stack[4] = {10, 20, 30, 40};
    int *in_heap = malloc(4 * sizeof *in_heap);      /* 같은 네 값을 넣는다 */
    int *base = where == 's' ? in_stack : where == 'h' ? in_heap : in_static;
    int value = base[index];
    printf("%c[%ld] = %d\n", where, index, value);
```

`where` 와 `index` 는 명령 줄에서 받는다. 원소가 넷이므로 유효한 인덱스는 0 ~ 3 이다.

```text
===== s56a.c — gcc -std=c17 -Wall -Wextra -pedantic (경고 0) · ./x <자리> <인덱스> — 찍은 값과 종료 코드 =====
인덱스  | 정적 배열(g)          | 힙(h)        | 스택(s)
3      | 40 · exit 0          | 40 · exit 0  | 40 · exit 0
4      | 0 · exit 0           | 0 · exit 0   | (실행마다 다른 값) · exit 0
100    | 0 · exit 0           | 0 · exit 0   | (실행마다 다른 값) · exit 0
1019   | 0 · exit 0           | 0 · exit 0   | (실행마다 다른 값) · exit 0
1020   | exit 139             | 0 · exit 0   | (실행마다 다른 값) · exit 0
33623  | exit 139             | 0 · exit 0   | 돌리지 않음
33624  | exit 139             | exit 139     | exit 139
-2     | 돌리지 않음           | 33 · exit 0  | 돌리지 않음
```

- ★ **끝을 넘은 첫 칸(4)은 세 자리 모두에서 값을 찍고 종료 코드 0 이다.** 경고도 없다. 돌려 본 칸 가운데 정적 배열은 1019, 힙은 33623 까지 그랬다.
- ★ **죽기 시작하는 인덱스는 배열의 크기와 상관이 없다.** 이 빌드에서 `in_static` 은 쓰기 가능한 4096바이트 페이지의 16바이트째에 놓였다(`nm` 의 주소 끝자리 `010`). 그 페이지에 `int` 가 (4096 − 16) ÷ 4 = 1020개 들어가므로 인덱스 1019 가 페이지의 마지막 칸이고, 1020 은 매핑되지 않은 다음 페이지다. 메모리 보호는 객체 단위가 아니라 페이지 단위로 걸린다.
- **힙도 같은 셈이다.** 같은 차례로 할당하는 작은 프로그램의 `/proc/self/maps` 에서 `[heap]` 은 135168바이트였고 첫 할당은 그 시작에서 672바이트 뒤였다. (135168 − 672) ÷ 4 = 33624 — 관찰한 경계와 같다. 16바이트를 달라고 했는데 그 뒤 13만 바이트가 읽힌다.
- **읽힌 값은 남의 것이다.** `h[-2]` 의 33 은 0x21 — glibc 가 할당한 덩어리 앞에 적어 두는 크기(0x20)와 「앞 덩어리가 쓰이는 중」 비트(`PREV_INUSE` 0x1)다. 프로그램이 넣은 적 없는 값이 조용히 읽힌다.
- **표준은 이 가운데 무엇도 약속하지 않는다.** 포인터 연산의 결과가 같은 배열의 원소나 끝 한 칸 뒤를 가리키지 않으면 동작이 정의되지 않고, 끝 한 칸 뒤를 가리키는 포인터는 역참조할 수 없다(N3220 6.5.7 — 만드는 쪽의 규칙은 [15번 형제](../15-pointer-arithmetic-and-indexing/)). 부록 J.2 는 UB 의 목록에 「그 첨자로 객체에 닿을 수 있어 보이더라도」 범위 밖인 첨자를 올려 둔다. UB 의 정의에 붙은 주석이 가능한 결과의 첫째로 드는 것이 「상황을 완전히 무시하고 예측할 수 없는 결과를 내는 것」이다 — 위 표의 `exit 0` 칸들이 그것이다.
- **컴파일러가 바뀌면 경계도 바뀐다.** clang `-O0` 은 `in_static` 을 페이지의 48바이트째에 놓았고 1011 까지 읽히고 1012 에서 죽었다. gcc `-O2` 는 `-O0` 과 같은 칸에서 죽었다.

### (2) 범위 밖 쓰기 — 쓴 자리와 증상이 나는 자리가 다르다

**언제 쓰나** — 죽은 줄을 보고 그 줄을 고치려 할 때. 죽은 줄이 범인이 아닐 수 있다.

```c
struct account { char name[8]; int is_admin; };

static void inside_struct(size_t count) {
    struct account user = { "guest", 0 };
    char *cursor = user.name;
    for (size_t i = 0; i < count; i++) cursor[i] = 'A';
    printf("inside_struct : is_admin = %d\n", user.is_admin);
}
static void on_stack(size_t count) {
    char buffer[16];
    for (size_t i = 0; i < count; i++) buffer[i] = 'A';
    printf("on_stack      : wrote %zu bytes, buffer[0] = %c\n", count, buffer[0]);
}
```

`on_heap(count)` 는 `malloc(24)` 둘(`first` · `second`)을 받아 `second` 에 `"neighbor"` 를 넣고, `first` 에 `count` 바이트를 쓴 뒤 `second` 를 찍고 둘을 해제한다. 이 함수의 소스는 질문 글 3번에 있다.

```text
===== s56b.c — gcc -std=c17 -Wall -Wextra -pedantic -O0 (경고 0) · ./x <함수> <쓴 바이트 수> =====
inside_struct  8 : is_admin = 0 · exit 0
inside_struct  9 : is_admin = 65 · exit 0
on_heap       24 : second = "neighbor" · free 둘 통과 · exit 0
on_heap       25 : second = "neighbor" · free 둘 통과 · exit 0
on_heap       33 : second = "Aeighbor" · free(second) 에서 「double free or corruption (out)」 · exit 134
on_stack      24 : 돌아옴 · exit 0
on_stack      25 : 「*** stack smashing detected ***: terminated」 · exit 134
```

- ★ **구조체 안에서 한 바이트를 넘기면 이웃 멤버가 바뀐다.** 아홉째 바이트는 `is_admin` 의 첫 바이트였고 0 이 65(`'A'`)가 됐다. 종료 코드 0, 경고 0 이다. 권한을 뜻하는 값이 문자열 복사로 바뀐 것이다.
- ★ **힙에서 한 바이트를 넘긴 25 는 아무 증상이 없다.** glibc 의 배치 주석대로 `first` 의 24바이트 바로 뒤가 `second` 덩어리의 크기 칸이다. 그 칸을 직접 찍는 작은 프로그램에서 한 바이트를 넘기자 0x21 이 0x41 로 바뀌었다. 관리 정보가 바뀌었는데 `free` 둘이 통과했다. 망가진 채로 계속 도는 상태다.
- **33 에서야 죽는데, 죽는 곳은 쓰는 줄이 아니라 `free(second)` 다.** 메시지는 「이중 해제」를 말하지만 이 프로그램은 이중 해제를 하지 않았다 — glibc 는 다음 덩어리가 힙의 끝을 넘는지 보는 검사에서 이 문장을 찍는다. 할당기의 오류 메시지가 가리키는 줄과 문구는 원인을 알려 주지 않는다.
- **스택은 8바이트를 넘겨 써도 조용했다.** 16바이트 배열에 24바이트를 쓰고도 돌아왔다. 25 에서 멈춘 것은 이 판의 gcc 가 플래그 없이 `-fstack-protector-strong` 을 켜 두기 때문이다(`gcc -Q --help=common`). GCC 문서는 이 검사가 함수에 들어올 때 감시 변수를 놓고 **함수를 나갈 때** 확인한다고 적는다 — 쓴 순간이 아니다. 감시 값과 공격 쪽은 [`cs/security/24`](../../../../cs/security/24-memory-safety-exploits/)가 정본이다.
- **빌드를 바꾸면 증상이 바뀐다.** 같은 소스에서 gcc `-O2` 는 `on_heap 33` 이 `"neighbor"` 를 찍고 종료 코드 0 이었다. clang `-O0` 의 `on_stack 25` 는 아무것도 찍지 않고 139, clang `-O2` 는 돌아와서 0 이었다. 칸마다의 까닭은 캐지 않았다 — 「이 빌드에서 안 죽었다」가 무엇도 뜻하지 않는다는 것만 읽는다.

### (3) 오프바이원이 생기는 반복 조건 넷

**언제 쓰나** — 루프를 쓰거나 검토할 때. 넘기는 꼴은 몇 가지로 되풀이된다.

```c
/* a */ int squares[4];
        for (int i = 0; i <= 4; i++) squares[i] = i * i;
/* b */ char *copy = malloc(strlen(text));
        strcpy(copy, text);
/* c */ for (size_t i = count - 1; i >= 0; i--) sum += values[i];
/* d */ for (size_t i = 0; i < count - 1; i++)
            if (values[i] > values[i + 1]) ordered = 0;
```

`b` 는 `text` 가 `"hello"`, `c` 는 `count` 가 4, `d` 는 `count` 가 0 으로 불린다.

```text
===== s56c.c — 네 빌드 (-std=c17 -Wall -Wextra -pedantic) · 경고의 수와 실행 결과 =====
                     | gcc -O0           | gcc -O2                                        | clang -O0              | clang -O2
경고                  | 1건 (c)           | 4건 (a 둘 · b · c)                              | 0건                    | 0건
a  i <= 4            | last = 9 · exit 0 | last = 9 · exit 0                              | last = 9 찍고 exit 139  | last = 9 · exit 0
b  malloc(strlen)    | "hello" · exit 0  | 「*** buffer overflow detected ***」 · exit 134 | "hello" · exit 0       | "hello" · exit 0
c  size_t i >= 0     | exit 139          | 5초 안에 끝나지 않음                             | exit 139               | 출력 없이 exit 0
d  count - 1 (0개)   | exit 139          | 5초 안에 끝나지 않음                             | exit 139               | 5초 안에 끝나지 않음
```

- ★ **`a` — 닫힌 조건 `<=`.** 원소가 넷이면 마지막 인덱스는 3 이다. `i <= 4` 는 다섯 번 돌고 `squares[4]` 에 쓴다. 네 빌드 가운데 셋이 조용했다. 고친 꼴은 `i < 4` 다.
- ★ **`b` — 끝의 널 문자 한 칸.** `strlen("hello")` 는 5 이고 `strcpy` 는 널까지 6바이트를 쓴다. 조용한 까닭은 이 판의 glibc 가 5바이트 요청에도 24바이트를 쓸 수 있는 덩어리를 주기 때문이다(`malloc_usable_size` 로 확인). 넘긴 바이트가 여분에 떨어져 영영 드러나지 않을 수 있다. 고친 꼴은 `malloc(strlen(text) + 1)` 이다. gcc `-O2` 가 멈춘 것은 검사하는 판의 복사 함수로 바뀌었기 때문이다(경고에 `__builtin___memcpy_chk` 가 보인다 — [49번 형제](../49-string-functions-and-pitfalls/) (3)절).
- **`c` — 부호 없는 변수의 `>= 0`.** `size_t` 는 0 아래로 내려가지 않는다. 0 에서 하나 줄이면 가장 큰 값이 되고(부호 없는 계산은 [54번 형제](../54-signed-integer-overflow/)) `values[SIZE_MAX]` 를 읽는다. gcc 는 `-Wextra` 로 「comparison of unsigned expression in '>= 0' is always true」를 냈고 clang 은 내지 않았다.
- **`d` — 빈 배열에서의 `count - 1`.** `count` 가 0 이면 `count - 1` 이 가장 큰 값이라 루프가 끝없이 돈다. 경고는 어느 빌드에서도 없었다. 원소가 하나라도 있으면 맞게 도는 코드라 테스트가 놓치기 쉽다.
- **네 줄 모두 빌드에 따라 갈렸다.** 같은 잘못이 조용함 · 139 · 134 · 끝나지 않음으로 나온다. 고칠 꼴은 (6)에 모았다.

### (4) 컴파일러는 범위 밖 접근이 없다고 놓는다 — 항상 참이 된 검색

**언제 쓰나** — 「어차피 한 칸 더 읽을 뿐」이라고 넘기려 할 때. 넘긴 한 칸이 앞의 네 칸의 뜻을 바꾼다.

```c
static int table[4] = {11, 22, 33, 44};

__attribute__((noinline)) int contains(int wanted) {
    for (int i = 0; i <= 4; i++)
        if (table[i] == wanted) return 1;
    return 0;
}
```

```text
===== s56d.c — 여섯 빌드 (-std=c17 -Wall -Wextra, 모두 경고 0) =====
gcc   -O0 : contains(22) = 1 | contains(99) = 0
gcc   -O1 : contains(22) = 1 | contains(99) = 0
gcc   -O2 : contains(22) = 1 | contains(99) = 1
clang -O0 : contains(22) = 1 | contains(99) = 0
clang -O1 : contains(22) = 1 | contains(99) = 0
clang -O2 : contains(22) = 1 | contains(99) = 1
```

```text
===== gcc -std=c17 -O2 -c s56d.c -o d.o && objdump -d --no-show-raw-insn -M intel d.o | expand | awk '/<contains>:/,/ret/' (exit=0) =====
0000000000000000 <contains>:
   0:   endbr64
   4:   mov    eax,0x1
   9:   ret
```

- ★ **`-O2` 의 `contains` 는 표를 보지 않고 1 을 돌려준다.** 표에 없는 99 도 「있다」가 됐다. 두 컴파일러가 같았다.
- **이렇게 읽을 수 있다** — 루프가 `i == 4` 까지 가면 `table[4]` 를 읽는데 그것은 UB 다. 컴파일러는 UB 가 일어나지 않는다고 놓으므로 「루프는 그 전에 `return 1` 로 나간다」가 남는다. GCC 문서는 `-faggressive-loop-optimizations` 가 루프의 횟수를 언어의 제약에서 끌어내며 루프의 코드가 범위 밖 배열 접근 같은 UB 를 일으키지 않는다고 가정한다고 적고, 기본으로 켜져 있다고 적는다. gcc 에 `-fno-aggressive-loop-optimizations` 를 주니 `-O2` 에서도 0 이 나왔다.
- **경고는 0건이었다.** (3)의 `a` 는 같은 `<=` 인데 gcc `-O2` 가 경고했다. 거기는 쓰는 루프였고 여기는 중간에 빠져나갈 수 있는 읽는 루프다 — 같은 실수가 꼴에 따라 진단을 비켜 간다.
- **범위 밖 접근의 피해는 그 한 칸에 머물지 않는다.** 읽은 값을 비교에만 쓰고 그 칸이 읽을 수 있는 메모리여도, 앞의 네 칸을 보는 일까지 사라졌다. 컴파일러의 이 추론의 정본은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)이다.

### (5) 널 역참조 — 죽이는 것은 운영체제이고, 널에서 멀어지면 죽지도 않는다

**언제 쓰나** — 「널이면 어차피 죽으니 검사하지 않아도 된다」고 생각할 때.

```c
struct record { char header[4096]; int tail; };
static int marker = 4242;

__attribute__((noinline)) int element_at(const int *array, size_t index) { return array[index]; }
__attribute__((noinline)) int tail_of(const struct record *record)        { return record->tail; }
```

`main` 은 실행 중에 정해지는 널 포인터 `missing` 으로 세 가지를 부른다 — `element_at(missing, 0)`(z) · `tail_of(missing)`(t) · `element_at(missing, (uintptr_t)&marker / sizeof(int))`(f). 인자를 하나 더 주면 `SIGSEGV` 처리기를 걸어, 처리기가 `si_addr`(잘못 닿은 주소)를 찍고 `_exit(3)` 으로 끝낸다. `m` 은 `mmap` 으로 주소 0 과 65536 에 한 페이지씩을 청한다.

```text
===== s56e.c — 네 빌드(gcc · clang 의 -O0 · -O2, -std=c17 -Wall -Wextra, 경고 0)에서 같았다 =====
z        : exit 139
z + 처리기 : SIGSEGV at address 0 · exit 3
t        : exit 139
t + 처리기 : SIGSEGV at address 0x1000 · exit 3
f        : element_at(missing, far) = 4242 · exit 0
m        : mmap at 0     : Operation not permitted
           mmap at 65536 : mapped
```

- **이 절이 기대는 표준의 문장은 둘이다.** 널 포인터는 어떤 객체나 함수의 포인터와도 같지 않다는 것, 그리고 단항 `*` 에 잘못된 값이 들어가면 동작이 정의되지 않는다는 것이다. 각주는 그 잘못된 값의 예로 널 포인터를 든다. 「죽는다」는 약속은 거기에 없다.
- ★ **죽이는 것은 운영체제다.** 주소 0 이 든 페이지가 매핑돼 있지 않아서 CPU 가 접근을 거절하고 커널이 `SIGSEGV` 를 보낸다. `signal(7)` 은 이 신호의 기본 동작을 코어를 남기고 끝내는 것으로 적는다. 139 는 그 결과다.
- **`t` 가 닿은 주소는 0 이 아니라 0x1000 이다.** `record->tail` 은 널에 멤버의 오프셋 4096 을 더한 자리를 읽는다. 널 역참조는 「0번지 접근」이 아니라 「0 + 오프셋 접근」이다.
- ★ **오프셋이 충분히 크면 죽지 않는다.** `f` 는 널을 배열로 삼아 큰 인덱스로 읽었고, 그 자리가 `marker` 여서 4242 를 받아 정상 종료했다. 할당 실패를 검사하지 않은 포인터에 밖에서 온 인덱스를 더하는 코드가 이 꼴이다 — 읽기 대신 쓰기였다면 원하는 자리에 쓰는 것이 된다.
- **낮은 주소가 비어 있는 것은 커널의 설정이다.** 이 PC 에서 주소 0 의 `mmap` 은 「Operation not permitted」로 거절됐고 65536 은 됐다. 커널 문서는 `mmap_min_addr` 을 사용자 프로세스가 매핑하지 못하게 막는 주소 공간의 크기라고 적고 기본값은 0(보호 없음)이라고 적는다. 이 PC 의 값은 65536 이다 — 0x1000 의 `t` 는 그 안이라 죽었고, 65536 을 넘는 오프셋에는 이 보호가 닿지 않는다.
- **처리기로 「복구」할 수는 없다.** 표준은 `SIGSEGV` 처럼 계산 예외에 해당하는 신호의 처리기가 **돌아오면** 동작이 정의되지 않는다고 적고, POSIX 도 `kill()` 류로 만들어진 것이 아닌 `SIGSEGV` 의 처리기에서 정상적으로 돌아온 뒤의 동작을 정의하지 않는다. 그래서 이 실험의 처리기는 돌아오지 않고, 기록을 남긴 뒤 `_exit` 으로 끝낸다. 잘못 닿은 주소를 남기면 `z` 와 `t` 를 가를 수 있다.
- **컴파일러 쪽의 이야기는 다른 글이 정본이다.** GCC 의 `-fdelete-null-pointer-checks` 는 「주소 0 접근은 언제나 트랩한다」고 놓고 역참조 뒤의 널 검사를 지운다([`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/) 실험 1). 널이 소스에 상수로 보이면 clang 이 읽기를 통째로 지우는 것은 [19번 형제](../19-void-pointer-null-pointer-and-null/) (9)절이 보였다. 이 절에서 네 빌드가 같았던 것은 널이 실행 중에야 정해지게 써서다.

### (6) 경계를 지키는 꼴 — 길이를 함께 넘기고 쓰기 전에 묻는다

**언제 쓰나** — 밖에서 온 인덱스로 배열을 읽을 때, 거꾸로 돌거나 이웃한 둘을 볼 때.

```c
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
for (size_t i = count; i-- > 0; ) sum += values[i];          /* 거꾸로 */
for (size_t i = 1; i < count; i++)                            /* 이웃한 둘 */
    if (values[i - 1] > values[i]) return false;
```

`scores` 는 `{70, 80, 90, 100}`, `COUNT_OF(a)` 는 `sizeof (a) / sizeof (a)[0]` 이다.

```text
===== s56f.c — gcc -std=c17 -Wall -Wextra -pedantic -O0 (경고 0, 모두 exit 0) =====
인덱스 | upper_only          | both_sides | as_size
2     | 90                  | 90         | 90
4     | rejected            | rejected   | rejected
-1    | (실행마다 다른 값)    | rejected   | rejected
sum_backward(4) = 340, sum_backward(0) = 0
is_ordered(4) = 1, is_ordered(0) = 1
```

- ★ **위쪽만 묻는 검사는 음수를 통과시킨다.** `upper_only(-1)` 은 `scores[-1]` 을 읽어 값을 돌려줬다. 부호 있는 인덱스에는 경계가 둘이다.
- **`size_t` 로 받으면 비교 하나로 된다.** −1 은 `size_t` 로 바뀌며 가장 큰 값이 되고 `index >= 4` 에 걸린다(변환 규칙은 [03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/)). 다만 호출하는 쪽의 음수가 조용히 큰 수가 된다는 뜻이기도 하다 — 「거절」로 끝나는 자리에서만 쓴다.
- **검사는 접근보다 앞에 온다.** `i < count && values[i] != 0` 은 맞고 차례를 바꾸면 먼저 읽는다. 포인터로 걷는 루프에서 증가 **앞에** `p < end` 를 묻는 꼴은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/) 실험 3 이 보였다.
- **거꾸로 도는 꼴은 `i-- > 0` 이다.** 비교를 먼저 하고 줄이므로 `count` 가 0 이면 한 번도 돌지 않는다. (3)의 `c` 를 대신한다.
- **이웃한 둘은 1 에서 시작해 `[i - 1]` 을 본다.** `count - 1` 을 쓰지 않으므로 빈 배열에서 0 번 돈다. (3)의 `d` 를 대신한다.
- **길이는 배열과 함께 다닌다.** 함수로 넘어간 배열은 길이를 잃으므로([16번 형제](../16-array-pointer-decay-and-function-parameters/)) 포인터와 원소의 수를 짝으로 넘긴다. `COUNT_OF` 는 배열 그 자체에만 맞고 포인터에 쓰면 틀린 수를 낸다.

### (7) 도구가 보는 것과 못 보는 것 — 경고 · UBSan · ASan 의 레드존

**언제 쓰나** — 「sanitizer 를 켜고 테스트가 통과했다」를 근거로 삼으려 할 때.

```text
===== 앞 절의 위반 일곱 — gcc 13.3 의 세 도구 (UBSan = -fsanitize=undefined · ASan = -fsanitize=address, 둘 다 -O0 -g) =====
위반 (소스 · 인자)                       | -O2 -Wall -Wextra | UBSan                  | ASan
squares[4] 에 쓰기 (s56c a)              | 경고 2건           | index 4 out of bounds  | stack-buffer-overflow
strcpy 가 1바이트 넘김 (s56c b)           | 경고 1건           | 침묵                    | heap-buffer-overflow
구조체 안의 이웃 멤버 (s56b inside 9)      | 0건               | 침묵                    | 침묵 · is_admin = 65 · exit 0
정적 배열 [5] (s56a g 5)                 | 0건               | 침묵                    | global-buffer-overflow
정적 배열 [100] (s56a g 100)             | 0건               | 침묵                    | 침묵 · exit 0
스택 배열 [100] (s56a s 100)             | 0건               | 침묵                    | 침묵 · exit 0
힙 [5000] (s56a h 5000)                 | 0건               | 침묵                    | heap-buffer-overflow
```

- **컴파일 경고는 횟수가 상수로 보이는 루프와 크기가 보이는 복사만 잡았다.** 인덱스가 실행 중에 정해지는 다섯 줄은 0건이다. GCC 문서는 `-Warray-bounds` 가 `-O2` 이상에서 기본인 `-ftree-vrp` 가 켜져 있을 때 더 잘 듣는다고 적는다 — (3)의 `a` 도 `-O0` 에서는 경고가 없었다.
- **UBSan 의 `bounds` 는 배열의 크기가 그 식에서 보일 때만 본다.** Clang 문서는 이 검사를 「in cases where the array bound can be statically determined」라고 적는다. `squares[i]` 는 `int[4]` 라는 타입이 보여서 잡혔고, 포인터(`base[index]` · `cursor[i]`)를 거친 나머지는 이 `-O0` 빌드에서 모두 지나갔다.
- **최적화를 켜면 gcc 의 UBSan 이 더 본다.** `-O1` 과 `-O2` 에서는 `base[index]` 를 읽는 네 줄(정적 `[5]` · `[100]` · 스택 `[100]` · 힙 `[5000]`)에 「load of address … with insufficient space for an object of type 'int'」가 나왔다. `-fsanitize=undefined` 에 든 `object-size` 검사다 — `-O2` 에서 그것만 끄니 `[100]` 이 다시 조용했다. 구조체 안의 넘침은 `-O2` 에서도 침묵이었고, clang `-O2` 의 UBSan 은 `[100]` 에 침묵이었다.
- ★ **ASan 은 객체의 둘레에 둔 레드존을 밟을 때 잡는다.** ASan 의 설명은 `malloc` 으로 받은 영역 둘레의 메모리(red zone)를 접근 금지로 표시하고 모든 접근 앞에 그 표시를 보는 검사를 넣는다고 적는다. 끝에서 가까운 칸(`[5]`)은 레드존이라 잡혔다.
- ★ **레드존을 건너뛴 접근은 보지 못했다.** 정적 배열과 스택 배열의 `[100]` 은 레드존 너머의 다른 유효한 메모리에 떨어져 값을 찍고 종료 코드 0 이었다. 「ASan 이 조용하다」는 「범위 안이다」가 아니다. 힙의 `[5000]` 이 잡힌 것은 이 판의 관찰이다 — 그 자리에 다른 할당이 있었다면 달랐을 수 있다.
- **객체 안의 넘침은 이 꼴에서 두 도구 모두 지나갔다.** `name` 에서 `is_admin` 으로 넘는 쓰기는 같은 구조체 안이라 레드존이 없고, 포인터를 거쳐 UBSan 도 보지 못했다. 한 덩어리로 크게 받아 나눠 쓰는 풀에서도 같다([`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/) 실험 3).
- **도구의 전체 그림과 플래그의 조합은 목록의 58번 주제의 몫이다.** 여기는 「무엇이 빠지나」까지다.

## 문법 — 형태와 규칙

### 형태

```c
int a[4];
a[3]            /* 마지막 원소 */
a + 4           /* 끝 한 칸 뒤 — 만들고 비교할 수 있다. 역참조는 UB */
a[4]            /* UB */
a[-1]           /* UB */
p->field        /* p 가 널이면 UB — 닿는 주소는 0 + field 의 오프셋 */
```

이 조각은 형태만 보인다. 출력은 모두 (1) ~ (7)의 파일에서 받은 것이다.

### 금지 사례 — 어느 것이 무슨 층인가

| 쓴 꼴 | 이 판에서 본 것 | 층 | 절 |
|---|---|---|---|
| 끝을 넘은 인덱스로 읽기 | 같은 페이지 안이면 값 · exit 0, 페이지 밖이면 139 | UB | (1) |
| 구조체의 배열 멤버를 넘겨 쓰기 | 이웃 멤버가 바뀜 · 도구 셋 침묵 | UB | (2) · (7) |
| 힙 덩어리를 넘겨 쓰기 | 1바이트는 조용 · 9바이트는 `free` 에서 134 | UB | (2) |
| `for (i = 0; i <= N; i++) a[i]` | 조용 · `-O2` 에서 검색이 항상 참 | UB | (3) · (4) |
| `malloc(strlen(s))` 뒤 `strcpy` | 세 빌드 조용 | UB | (3) |
| `size_t i; i >= 0` · `i < count - 1`(`count` 0) | 139 또는 끝나지 않음 | 조건은 정의된 계산 · 그 뒤의 접근이 UB | (3) |
| 널 포인터로 멤버 · 원소 읽기 | 가까우면 139 · 멀면 값 | UB | (5) |
| `SIGSEGV` 처리기에서 돌아오기 | 돌리지 않음 | UB | (5) |
| 위쪽만 묻는 검사에 음수 인덱스 | 값을 돌려줌 | UB | (6) |

### 규칙 불릿

- ★ **유효한 인덱스는 0 부터 원소 수 − 1 까지다. 조건은 `<` 로 쓴다.**
- **죽는 것은 약속이 아니다.** 매핑되지 않은 페이지에 닿았을 때 운영체제가 하는 일이다.
- ★ **검사는 접근보다 앞에, 아래쪽과 위쪽을 둘 다.**
- **부호 없는 변수로 거꾸로 돌 때는 `i-- > 0`, 원소 수에서 빼지 않는다.**
- **널 검사는 포인터를 받은 자리에서 한다.** 「역참조하면 죽을 것」에 기대지 않는다.

## 어디서 틀리나

### 1. 「범위를 넘으면 Segmentation fault 가 난다」

(1)에서 원소 넷짜리 정적 배열은 인덱스 1019 까지 값을 돌려줬다. 죽는 것은 페이지를 넘을 때다. 테스트가 죽지 않았다는 것은 경계를 지켰다는 증거가 아니다.

### 2. 「죽은 줄이 잘못된 줄이다」

(2)에서 힙을 넘겨 쓴 프로그램은 `free` 에서, 스택을 넘겨 쓴 프로그램은 함수가 돌아갈 때 멈췄다. 메시지의 「double free」는 일어난 일과 달랐다. 증상이 난 자리에서 거슬러 올라가 **그 메모리의 이웃에 쓰는 코드**를 찾는다.

### 3. 「널이면 어차피 죽으니 검사는 군더더기다」

(5)의 `f` 는 널에서 멀리 떨어진 자리를 읽어 정상 종료했다. 죽는 것은 낮은 주소가 비어 있을 때의 일이고, GCC 문서도 「주소 0 접근은 트랩한다」는 가정이 맞지 않는 환경이 있다고 적는다.

### 4. 「ASan 이 조용하니 범위 밖 접근은 없다」

(7)에서 레드존을 건너뛴 두 읽기와 구조체 안의 쓰기가 지나갔다. ASan 이 보는 것은 「접근 금지로 표시된 자리를 밟았나」다.

### 5. 「한 칸 더 읽을 뿐 쓰지는 않으니 해가 없다」

(4)의 `contains` 는 읽은 값을 견주기만 했는데 `-O2` 에서 표에 없는 값을 있다고 답했다.

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | 끝 한 칸 뒤까지는 만들 수 있고 그 너머의 포인터 연산과 범위 밖 첨자는 UB · 널 포인터는 어느 객체의 포인터와도 같지 않음 · 계산 예외 신호의 처리기가 돌아오면 UB | N3220 6.5.7 · 부록 J.2 · 6.3.2.3 · 7.14.1.1 |
| **구현 정의** | 문서화 의무 | 해당 없음 — 이 편이 본 차이는 아래 세 층의 것이다 | — |
| **운영체제** | 이 커널 · 이 설정 | 보호가 페이지(4096바이트) 단위 · 매핑되지 않은 주소 접근에 `SIGSEGV` · 기본 동작은 코어를 남기고 종료 · `mmap_min_addr` 65536 | (1) · (5) |
| **라이브러리** | 이 판의 glibc | 5 ~ 24바이트 요청에 쓸 수 있는 24바이트 · 덩어리 앞의 크기 칸 · `free` 의 「double free or corruption (out)」 · 「buffer overflow detected」 | (1) · (2) · (3) |
| **컴파일러 구현** | 이 판이 한 것 | 배열을 페이지의 어디에 놓나 · `-fstack-protector-strong` 이 기본 · `-faggressive-loop-optimizations` 가 기본 · 경고의 수 · sanitizer 가 잡는 범위 | (1) · (2) · (4) · (7) |
| ★ **UB** | 아무 일이나 | 범위 밖 읽기와 쓰기 · 널 역참조 — 「값을 찍었다」 · 「139」 · 「134」 · 「끝나지 않았다」 · 「1 을 돌려줬다」는 모두 이 판의 관찰이다 | (1) ~ (5) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 앞에서부터 돌기 | `for (size_t i = 0; i < count; i++)` | `i <= count` |
| 거꾸로 돌기 | `for (size_t i = count; i-- > 0; )` | `size_t i = count - 1; i >= 0` |
| 이웃한 둘 보기 | `i = 1` 에서 시작해 `[i - 1]` 과 `[i]` | `i < count - 1` |
| 문자열 복사할 자리 | `strlen(s) + 1` | `strlen(s)` |
| 밖에서 온 부호 있는 인덱스 | `index < 0 \|\| (size_t)index >= count` 로 거절 | 위쪽만 묻기 |
| 배열을 함수로 넘기기 | 포인터와 원소 수를 짝으로 | 받는 쪽에서 `sizeof` 로 세기 |
| 널일 수 있는 포인터 | 받은 자리에서 검사하고 실패를 돌려준다 | 역참조가 죽여 줄 것이라는 기대 |
| 죽은 자리 조사 | 그 메모리의 이웃에 쓰는 코드를 찾는다 | 멈춘 줄만 고치기 |

## 핵심 문장

1. ★ **범위 밖 접근은 UB 이고, 표준이 드는 결과의 첫째는 「상황을 무시하고 예측할 수 없는 결과를 내는 것」이다 — 원소 넷짜리 배열의 인덱스 1019 가 값을 돌려줬다.**
2. **죽는 경계는 배열의 끝이 아니라 매핑된 페이지의 끝이다. 범위 밖을 읽은 프로세스를 죽이는 것은 언어가 아니라 운영체제다.**
3. ★ **넘겨 쓴 바이트는 이웃(다른 멤버 · 할당기의 관리 정보 · 스택의 감시 값)을 바꾸고, 증상은 그 이웃이 쓰일 때 다른 줄에서 난다.**
4. **넘기는 반복 조건은 네 꼴이다 — `<=` · 널 문자 한 칸 · 부호 없는 `>= 0` · 빈 배열의 `count - 1`.**
5. **컴파일러는 범위 밖 접근이 없다고 놓는다 — 한 칸 더 읽는 검색이 `-O2` 에서 항상 참이 됐다.**
6. ★ **널 역참조가 닿는 곳은 0 + 오프셋이다. 가까우면 운영체제가 죽이고 멀면 값을 돌려준다.**
7. **UBSan 의 `bounds` 는 타입에 크기가 보이는 첨자를, ASan 은 객체 둘레의 레드존을 본다 — 둘 다 비켜 가는 위반이 있다.**

## 관련 자료

- [15번 형제 — 포인터 산술과 인덱싱](../15-pointer-arithmetic-and-indexing/) — 끝 한 칸 뒤까지가 합법이라는 것과 포인터를 **만드는** 쪽의 UB. 여기는 그 포인터로 **접근한 뒤**.
- [16번 형제 — 배열-포인터 감쇠와 함수 매개변수](../16-array-pointer-decay-and-function-parameters/) — 함수로 넘어간 배열이 길이를 잃는 까닭.
- [19번 형제 — `void *` · 널 포인터 · `NULL`](../19-void-pointer-null-pointer-and-null/) — 널 포인터 상수와 값, 널 역참조가 빌드에 따라 갈리는 실행.
- [20번 형제 — 널 종단 문자열과 문자열 리터럴](../20-null-terminated-strings-and-string-literals/) · [49번 형제 — 문자열 함수와 함정](../49-string-functions-and-pitfalls/) — 널이 없는 배열을 걷는 것과 함수마다의 경계 조건.
- [37번 형제 — `malloc` · `calloc` · `realloc` · `free`](../37-malloc-calloc-realloc-free/) — 곱이 넘쳐 작게 할당된 뒤의 쓰기가 이 편의 (2)다.
- [54번 형제](../54-signed-integer-overflow/) · [55번 형제](../55-strict-aliasing-rule/) — 같은 축의 앞 두 편.
- [`cs/language/20` — 미정의 동작 · 경계 검사 · 메모리 안전](../../../../cs/language/20-undefined-behavior-and-memory-safety/) — 메모리 안전의 네 축, 널 검사의 삭제, 등호 끝 검사.
- [`cs/security/24` — 버퍼 오버플로 · UAF · 완화책](../../../../cs/security/24-memory-safety-exploits/) — 넘겨 쓰기를 공격으로 쓰는 쪽과 스택 감시 값 · 주소 섞기.
- [`languages/c-cpp-csharp.md`](../../../c-cpp-csharp.md) — 이 실패가 왜 정합성 도메인에서 최악인가.

## 용어 풀이

> **페이지(page)** — 운영체제가 메모리를 매핑하고 보호하는 단위. 이 PC 에서는 4096바이트다.

> **SIGSEGV** — 잘못된 메모리 참조에 커널이 보내는 신호. 번호 11.

> **레드존(redzone)** — ASan 이 객체의 둘레에 두고 접근 금지로 표시하는 메모리.

> **스택 보호(stack protector)** — 함수에 들어올 때 감시 값을 놓고 나갈 때 그 값이 바뀌었는지 보는 컴파일러의 검사.

> **`mmap_min_addr`** — 사용자 프로세스가 매핑할 수 없는 낮은 주소 공간의 크기를 정하는 리눅스의 설정.

## 더 들어가면

- **(2)와 (3)에서 빌드마다 결과가 갈린 까닭** — 칸마다 캐지 않았다. gcc `-O2` 의 `on_heap 33` 이 조용했던 것과 clang `-O2` 의 `c` 가 출력 없이 끝난 것은 기계어를 보면 가를 수 있을 것이다.
- **표준의 선택 부록이 가르는 「한정된 UB」와 「치명적 UB」** — 범위 밖 **저장**을 하는가로 UB 를 둘로 가른다([`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/) 5절). 이 편은 원문을 열지 않았다.
- **`-fsanitize=bounds-strict` · `-fstrict-flex-arrays`** — 구조체 끝의 배열을 얼마나 엄격히 볼지 정한다. 돌리지 않았다([26번 형제](../26-flexible-array-members/)).
- **Valgrind · 하드웨어 태깅 같은 다른 검출 방식** — 이 PC 에 없어 돌리지 않았다. 목록의 58번 주제 근처다.
- **코어 덤프에서 잘못 닿은 주소 읽기** — 다루지 않았다.

## 실행 환경

**기준 소스** — C23 대응 공개 초안 [**N3220**](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf)에서 다음 문장을 본문에서 직접 찾아 읽었다 — 6.5.7 의 「**If the pointer operand and the result do not point to elements of the same array object or one past the last element of the array object, the behavior is undefined.**」과 「If the result points one past the last element of the array object, it shall not be used as the operand of a unary * operator that is evaluated.」 · 부록 J.2 의 「**An array subscript is out of range, even if an object is apparently accessible with the given subscript**」 · 용어 3.5.3 의 주석 「Possible undefined behavior ranges from **ignoring the situation completely with unpredictable results**, …」 · 단항 `*` 문단의 「If an invalid value has been assigned to the pointer, the behavior of the unary * operator is undefined.」과 각주 「Among the invalid values for dereferencing a pointer by the unary * operator are **a null pointer**, …」 · 6.3.2.3 의 「guaranteed to compare unequal to a pointer to any object or function」 · 7.14.1.1 의 「If and when the function returns, if the value of sig is SIGFPE, SIGILL, SIGSEGV, or any other implementation-defined value corresponding to a computational exception, the behavior is undefined」.
[GCC 13.3 — Optimize Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Optimize-Options.html)(`-faggressive-loop-optimizations` · `-fdelete-null-pointer-checks`) · [Warning Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Warning-Options.html)(`-Warray-bounds` · `-Waggressive-loop-optimizations`) · [Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Instrumentation-Options.html)(`-fstack-protector` · `-fsanitize=bounds` · `-fsanitize=object-size`) · [Clang 18.1 — UndefinedBehaviorSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/UndefinedBehaviorSanitizer.html)(`-fsanitize=bounds`) · [AddressSanitizer 의 알고리즘 설명](https://github.com/google/sanitizers/wiki/AddressSanitizerAlgorithm)(red zone · 접근 앞의 검사) · [glibc 2.39 `malloc/malloc.c`](https://sourceware.org/git/?p=glibc.git;a=blob;f=malloc/malloc.c;hb=glibc-2.39)(덩어리의 배치 주석 · `PREV_INUSE` · 「double free or corruption (out)」을 찍는 검사) · [리눅스 커널 문서 — `vm` sysctl](https://docs.kernel.org/admin-guide/sysctl/vm.html)(`mmap_min_addr`) · [`signal(7)`](https://man7.org/linux/man-pages/man7/signal.7.html)(`SIGSEGV` 의 번호와 기본 동작) · [POSIX.1-2024 — Signal Concepts](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap02.html)(처리기에서 돌아온 뒤의 동작) · [Bash 설명서](https://www.gnu.org/software/bash/manual/bash.html)(「128+N」).
**실행 검증** — 이 문서의 출력 · 종료 코드 · 경고의 수 · 기계어는 「이 판」의 버전에서 실제로 돌려 받은 것이다. 셸은 `LC_ALL=C`. 표는 인자마다 돌린 출력과 종료 코드를 한 줄씩 모은 요약이다(값은 그대로, 실행마다 달라지는 값만 그렇게 적었다). 「5초 안에 끝나지 않음」은 `timeout 5` 로 끊은 것이다. (4) · (5)의 소스는 GNU 속성(`noinline`)을 써서 `-pedantic` 을 뺐다. (7)의 clang 쪽 ASan 은 `ASAN_OPTIONS=symbolize=0` 으로 돌려 gcc 와 같은 칸에서 잡고 놓치는 것만 확인했다(그 설정 없이는 이 PC 에서 보고를 찍다 멈췄다).
**버전** — 표준의 문장은 C23 초안(N3220) 기준이다. 옛 판과의 차이는 원문을 열지 않아 적지 않았다. 커널 문서와 `signal(7)` 은 2026-12-23 에 받은 판이다.
**경계** — 포인터를 만드는 산술의 규칙은 [15번 형제](../15-pointer-arithmetic-and-indexing/), 널 포인터의 정의는 [19번 형제](../19-void-pointer-null-pointer-and-null/), 컴파일러의 추론은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/), 공격과 완화는 [`cs/security/24`](../../../../cs/security/24-memory-safety-exploits/), 도구의 전체는 목록의 58번 주제가 정본이다. 여기는 **경계를 넘은 접근이 무엇을 만들고 어떤 코드가 그것을 만드나**만 본다.
선행 — [15번 형제](../15-pointer-arithmetic-and-indexing/) · [16번 형제](../16-array-pointer-decay-and-function-parameters/).
