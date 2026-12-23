# c/syntax/58 — 미정의 동작을 잡는 도구 — 경고와 새니타이저: 「**경고는 코드의 꼴을 보고 새니타이저는 실행된 줄을 본다 — 조용하다는 것은 그 도구가 보는 범위 안에서만 뜻이 있다**」 — 정리 (힌트)

이 주제는 앞의 네 편이 저마다 끝에서 넘긴 자리를 모은다. [54번](../54-signed-integer-overflow/)은 플래그 셋(`-fwrapv` · `-ftrapv` · `-fsanitize=signed-integer-overflow`)을, [55번](../55-strict-aliasing-rule/)은 `-Wstrict-aliasing` 의 세 수준을, [56번](../56-spatial-violations-out-of-bounds-and-null/)은 ASan 의 레드존을, [57번](../57-temporal-violations-use-after-free-and-dangling/)은 ASan 의 격리를 그 위반 하나에 맞춰 보였고, 넷 모두 「도구의 전체 그림과 플래그의 조합」을 이 편으로 넘겼다. 여기서는 그 전체를 본다 — 경고 플래그는 어떤 층으로 쌓여 있고 어느 층이 무엇을 더하나, 새니타이저(sanitizer — 컴파일할 때 검사 코드를 끼워 넣어 실행 중에 위반을 알리는 도구)는 어떻게 켜고 보고는 어떻게 읽나, 어느 도구가 어느 위반을 보고 **어느 것은 아무도 보지 못하나**다. 미정의 동작(UB)의 축(54 ~ 57번)을 닫는 편이고 이 목록의 마지막 주제다. 새니타이저가 안에서 어떻게 움직이는지와 퍼징은 여기서 다루지 않는다(「실행 환경」의 경계).

핵심 확인 방법은 넷째 — **같은 위반 열넷을 아홉 가지 빌드로 돌려 채운 격자**다((5)절). 칸마다 「보고」와 「조용」이 갈리고, 어느 빌드에서도 조용한 줄이 둘 남는다.

## 이 주제가 쓰는 확인 방법

| 확인 방법 | 이 주제에서 | 상태 |
|---|---|---|
| ① 컴파일 진단 | 경고 플래그를 한 층씩 더할 때의 경고 수((1)) · 최적화 수준과 컴파일러에 따른 수((2)) | 씀 |
| ② 실행 출력 | 경고가 가리킨 줄이 실제로 낸 틀린 값((1)) · 일반 빌드의 종료 코드((5)) | 씀 |
| ③ 기계어 | — | 해당 없음 |
| ★ ④ sanitizer · 분석기 | **핵심** — UBSan 의 세 방식((3)) · ASan 의 보고((4)) · 열넷 × 아홉 격자((5)) · 조합과 TSan · MSan((6)) · 조용한 세 경우((7)) | 씀 |
| 시간 측정 | 같은 프로그램의 빌드별 시간과 메모리((6)) | 씀 |

## 이 판

```text
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0
Ubuntu clang version 18.1.3 (1ubuntu1)
ldd (Ubuntu GLIBC 2.39-0ubuntu8.13) 2.39
x86_64 · Linux 7.0 · 논리 CPU 24
```

종료 코드 132 는 128 + 4(SIGILL), 134 는 128 + 6(SIGABRT), 136 은 128 + 8(SIGFPE), 139 는 128 + 11(SIGSEGV)이다. 1 · 23 · 66 은 새니타이저가 스스로 고른 종료 코드다((4) · (6)).

## 실행마다 달라지는 항목 / 달라지지 않는 항목

- **달라지는 것** — 보고에 찍히는 주소와 프로세스 번호, 해제된 메모리나 초기화하지 않은 메모리에서 읽힌 값((5)의 `u` · `i`), (6)의 시간과 스레드 둘이 센 값. 표에는 `(실행마다 다른 값)` 으로 적거나 어림수로 적었다.
- **달라지지 않은 것** — 경고의 수, 보고의 종류, 종료 코드, (5)의 격자에서 「보고」와 「조용」의 자리. 칸마다 두 번 이상 돌려 같았다.
- **판에 따라 달라지는 것** — 이 편의 표는 거의 전부가 그렇다. 어느 경고가 어느 묶음에 드는지, 어느 검사가 `-fsanitize=undefined` 에 드는지는 컴파일러와 그 판의 문서가 정한다. 「구현 세부사항 대 언어 보장」에서 가른다.

## 한눈에 — 쉽게 말하면

**경고는 도면을 보는 검사원이고, 새니타이저는 건물 안에 단 감지기다.**

- **검사원은 도면만 본다.** 사람이 실제로 어디를 걸을지는 모른다. → **경고는 실행하지 않고 코드의 꼴을 본다**
- **검사원마다 보는 항목표가 다르고, 기본 항목표는 짧다.** → **`-Wall` 은 「전부」가 아니다**
- **감지기는 누군가 그 방에 들어가야 울린다.** → **새니타이저는 실행된 줄만 본다**
- **감지기는 단 방에서만 울린다.** → **계측하지 않고 컴파일한 코드의 접근은 보지 못한다**
- **연기 감지기와 누수 감지기는 다른 물건이다.** → **ASan · UBSan · MSan · TSan 은 보는 것이 다르고 한 빌드에 다 넣지 못한다**

> **계측(instrumentation)** — 컴파일러가 프로그램의 연산 앞뒤에 검사 코드를 끼워 넣는 것. 새니타이저는 계측한 코드와, 함께 링크되는 런타임 라이브러리로 이뤄진다.

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 세 질문을 둔다.

1. **경고 플래그는 어떻게 쌓여 있고, 경고 0건은 무엇을 말해 주나.**
2. ★ **새니타이저는 어떻게 켜고, 넷(UBSan · ASan · MSan · TSan)은 각각 무엇을 보나.**
3. ★ **도구가 모두 조용할 때 그것이 말해 주지 않는 것은 무엇인가.**

## 동작 방식

### (1) 경고 플래그의 층 — `-Wall` 은 「전부」가 아니다

**언제 쓰나** — 프로젝트의 경고 플래그를 정할 때. 「`-Wall` 을 켰으니 다 본다」고 믿을 때.

`s58a.c`(질문 글 1번에 전체)에는 의심스러운 줄이 열셋 있다. 플래그를 하나씩 더하며 경고를 셌다.

```text
===== s58a.c — -std=c17 -c · 경고의 수와 그 층이 새로 알린 줄 =====
플래그 (앞 줄에 더한다)   | gcc | clang | 새로 알린 것
(없음)                 | 2   | 3     | printf("%d", long) · printf(변수) — clang 은 if (argc = 1) 도
-Wall                  | 3   | 3     | if (argc = 1)
-Wextra                | 6   | 6     | int 와 size_t 의 비교 · 안 쓴 매개변수 · 빠진 멤버 초기화
-Wconversion           | 9   | 9     | size_t → int · int → short · unsigned mask = -1
-Wshadow               | 10  | 10    | 안쪽 블록의 total 이 바깥 total 을 가림
-Wwrite-strings        | 11  | 11    | char *prefix = "hello, "
-Wformat=2             | 12  | 12    | printf(format, name) — 서식이 리터럴이 아님
-pedantic              | 13  | 13    | 0b101 (C17 에 없는 표기)
clang -Weverything     | —   | 15    |
```

```text
===== 같은 파일을 플래그 없이 컴파일해 돌린 출력 (두 컴파일러가 같았다 · exit 0) =====
length = 1
big = 705032704
hello, world
4 14464 4294967295 10 0 5
```

- ★ **`-Wall` 만으로는 열셋 가운데 셋이었다.** GCC 문서는 `-Wall` 을 「some users consider questionable, and that are easy to avoid」인 구성의 경고를 켜는 것이라고 적고, 바로 아래에 「Note that some warning flags are not implied by -Wall.」이라고 적는다. 이름과 달리 「쉽게 피할 수 있는 것」의 묶음이다.
- ★ **틀린 값을 낸 세 줄 가운데 둘의 경고는 뒤쪽 층에 있었다.** 출력의 `4` 는 「2 이상인 원소의 수」인데 답은 3 이다 — `values[i] >= minimum` 에서 −1 이 `size_t` 로 바뀌어 큰 수가 됐고([03번 형제](../03-integer-promotion-and-usual-arithmetic-conversions/)), 그 줄은 `-Wextra` 의 `-Wsign-compare` 가 알린다. `14464` 는 80000 이 `short` 에 잘린 값이고 `-Wconversion` 이 알린다. `-Wall` 까지에서 알려진 틀린 값은 `big = 705032704`(서식 불일치) 하나다.
- **`-Wconversion` 은 값이 바뀔 수 있는 묵시적 변환을 알린다.** 문서의 말로는 「implicit conversions that may alter a value」이고, C 에서는 부호가 바뀌는 변환의 경고(`-Wsign-conversion`)도 함께 켠다. 명시적 캐스트에는 내지 않는다 — 캐스트는 「알고 한다」는 표시가 된다.
- **`-Wwrite-strings` 가 `-Wall` 에 없는 까닭을 문서가 적는다.** 선언과 원형에 `const` 를 꼼꼼히 쓴 코드가 아니면 성가실 뿐이라 「This is why we did not make -Wall request these warnings.」라고 한다. 문자열 리터럴에 쓰는 것이 왜 UB 인가는 [20번 형제](../20-null-terminated-strings-and-string-literals/)다.
- **`-pedantic` 은 「표준에 맞는가」의 검사가 아니다.** 문서는 이 플래그가 「finds some non-ISO practices, but not all—only those for which ISO C requires a diagnostic, and some others for which diagnostics have been added」라고 적는다. 표준이 진단을 요구하는 것은 문법 규칙과 제약(constraint)의 위반뿐이다(N3220 5.1.1.3 — 「Diagnostic messages are not required to be produced in other circumstances.」). UB 는 표준이 「아무 요구도 하지 않는」 동작이라(3.5.3) UB 라는 것만으로는 진단 의무가 생기지 않는다(같은 코드가 제약도 어기면 그 제약 때문에 진단이 요구된다 — 5.1.1.3). 제약을 어기지 않는 54 ~ 57번의 위반에 컴파일러가 침묵해도 표준에 어긋나지 않는 까닭이다.
- **경고를 오류로 바꾸는 것은 `-Werror` 다.** `-Wall -Wextra -Werror` 로 컴파일하자 두 컴파일러 모두 종료 코드 1 이었고 목적 파일이 만들어지지 않았다. `-Werror=format` 처럼 이름을 주면 그 경고만 오류가 된다(gcc 에서 서식 경고 둘이 오류, 나머지는 경고로 남았다). 경고 줄 끝의 `[-Wsign-compare]` 가 그 이름이다.
- **두 컴파일러는 같은 줄에 다른 이름을 붙인다.** `size_t → int` 는 gcc 에서 `-Wconversion`, clang 에서 `-Wshorten-64-to-32` 였다. 끄거나 오류로 바꿀 때 쓰는 이름이 컴파일러마다 다르다.
- **플래그 없이 나온 서식 경고는 이 판의 관찰이다.** GCC 문서는 `-Wformat` 을 `-Wall` 이 켜는 목록에 두는데, 이 PC 의 gcc 는 플래그 없이도 서식 경고 둘을 냈다(`gcc -Q --help=warnings` 가 `-Wformat-security` 를 `[enabled]` 로 찍었다).
- **clang 의 `-Weverything` 은 권하지 않는다고 clang 문서가 적는다** — 「-Wall -Wextra are a better choice for most projects.」 gcc 는 이 플래그를 받지 않았다.

### (2) 경고는 최적화 수준과 컴파일러에 달렸다 — 같은 파일의 1건 · 2건 · 4건

**언제 쓰나** — 디버그 빌드의 경고 0건을 근거로 삼으려 할 때. 컴파일러 하나만 쓸 때.

```c
static int pick(int mode) { int value; if (mode == 1) value = 10; return value; }
static int element(const int *table, int index) { return table[index]; }
static int past_the_end(void) { int table[4] = {1, 2, 3, 4}; return element(table, 4); }
static float as_float(int bits) { return *(float *)&bits; }
static void fill(char *buffer) { strcpy(buffer, "twelve bytes"); }   /* main 이 char small[8] 을 넘긴다 */
static int after_release(void) { /* malloc → *slot = 5 → free(slot) → return *slot */ }
```

다섯 함수에 UB 가 하나씩 있다 — 초기화하지 않은 값 · 배열 밖 읽기 · 앨리어싱 위반 · 버퍼 넘침 · 해제 후 읽기. 전체 소스는 질문 글 3번에 있다.

```text
===== s58b.c — -std=c17 -Wall -Wextra · 경고가 난 함수 =====
gcc   -O0             | 1건 | after_release
gcc   -O1             | 2건 | after_release · fill
gcc   -O2             | 4건 | after_release · past_the_end · as_float · fill
clang -O0 · -O1 · -O2 | 1건 | pick
gcc   -O0 -fanalyzer  | 위의 1건 + 분석기 7건 | pick · past_the_end · fill · after_release
```

```text
===== 같은 파일을 경고 플래그 없이 빌드해 돌렸다 =====
gcc   -O0 : 「*** stack smashing detected ***: terminated」 · exit 134
gcc   -O2 : 「*** buffer overflow detected ***: terminated」 · exit 134
clang -O0 · -O2 : 한 줄을 찍고 exit 0 — 10 (실행마다 다른 값) 0.000000 twelve bytes (실행마다 다른 값)
```

- ★ **gcc 의 경고는 최적화 수준과 함께 늘었다.** GCC 문서는 「some instances of other warnings may not be issued at all unless optimization is enabled」라고 적는다. `element(table, 4)` 가 배열 밖이라는 것은 두 함수를 합쳐 봐야 보인다. `-Warray-bounds` 는 값의 범위를 따지는 최적화(`-ftree-vrp` — `-O2` 부터 기본)가 켜져야 더 잘 움직인다고 문서가 적고, `past_the_end` 의 경고도 `-O2` 에서 처음 나왔다. 경고는 「컴파일러가 그 수준에서 알아낸 것」의 부산물이다.
- ★ **두 컴파일러가 알린 함수는 하나도 겹치지 않았다.** `pick` 은 clang 만(`-Wsometimes-uninitialized`), 나머지 넷은 gcc 만 알렸다. 이 파일에서 gcc 는 세 수준 어디서도 `pick` 을 알리지 않았다.
- **`-fanalyzer` 는 `-O0` 에서 넷을 알렸다.** 함수를 넘어 경로를 따라가는 분석이라 인라인 없이도 `element(table, 4)` 를 봤다. 앨리어싱 위반(`as_float`)은 알리지 않았다. GCC 문서는 이 분석이 「much more expensive than other GCC warnings」이고 「neither sound nor complete: it can have false positives and false negatives」라고 적는다. 이 판의 문서는 C 코드에만 맞는다고 적는다.
- **경고 0건이던 빌드가 실행에서는 달랐다.** gcc 빌드는 134 로 끝났는데, 메시지는 이 PC 의 gcc 가 기본으로 켜 둔 완화책의 것이다(`gcc -Q --help=common` 이 `-fstack-protector-strong` 을 `[enabled]` 로, `-O2` 의 미리 정의된 매크로가 `_FORTIFY_SOURCE 3` 을 찍었다). clang 빌드는 넘친 버퍼를 그대로 찍고 종료 코드 0 이었다. 완화책은 [`cs/security/24`](../../../../cs/security/24-memory-safety-exploits/)가 정본이다 — 잡는 도구가 아니라 피해를 줄이는 장치다.
- **새니타이저를 켜면 경고가 달라지기도 한다.** `-O2 -fsanitize=address,undefined` 로 컴파일하자 같은 `-Wuse-after-free` 줄이 세 번 나왔다. GCC 문서는 새니타이저가 오탐성 경고를 늘리는 경향이 있다며 「We recommend against combining -Werror and [the use of] sanitizers.」라고 적는다.

### (3) UBSan — 켜는 법 · 계속 가는 기본값 · 묶음에 든 것과 빠진 것

**언제 쓰나** — 정수 연산 · 시프트 · 정렬 · 널 · 크기가 보이는 배열의 첨자를 실행 중에 확인할 때.

```c
int prices[3] = {INT_MAX, INT_MAX - 1, INT_MAX - 2};
for (int i = 0; i < 3; i++) totals[i] = prices[i] + 3 * argc;   /* 세 번 모두 넘친다 */
int bit = 1 << (31 + argc);                                     /* 시프트량 32 */
unsigned count = 0u - (unsigned)argc;                           /* 부호 없는 계산 — UB 아님 */
small = 200 + argc;                                             /* signed char 에 201 — UB 아님 */
```

켜는 플래그는 `-fsanitize=undefined` 이고, 컴파일과 링크 둘 다에 준다. 보고는 표준 오류에 `파일:줄:칸: runtime error: …` 한 줄로 나온다(clang 은 그 아래에 `SUMMARY:` 줄을 하나 더 붙인다 — 표의 「보고」는 `runtime error` 줄만 센 것이다). 전체 소스는 질문 글 4번에 있다.

```text
===== s58d.c — -std=c17 -g · 인자 없이 실행 · 두 컴파일러가 같았다 =====
빌드                                            | 보고 | printf 세 줄 | exit
-fsanitize=undefined                           | 2줄  | 다 찍힘      | 0
  … -fno-sanitize-recover=undefined            | 1줄  | 안 찍힘      | 1
  … -fsanitize-trap=undefined                  | 0줄  | 안 찍힘      | 132
  (첫 줄의 빌드에 UBSAN_OPTIONS=halt_on_error=1)  | 1줄  | 안 찍힘      | 1
clang -fsanitize=undefined,integer             | 4줄  | 다 찍힘      | 0
```

- ★ **기본은 보고하고 계속 간다 — 종료 코드는 0 이다.** GCC 문서는 이 회복 방식에서 「the exit code of the program may indicate success even when errors have been reported」라고 적는다. 테스트 러너가 종료 코드만 보면 UBSan 빌드는 「통과」다. 첫 건에서 멈추게 하는 것이 `-fno-sanitize-recover=`(보고하고 종료 코드 1)이고, 실행할 때 고르려면 `UBSAN_OPTIONS=halt_on_error=1` 이다.
- ★ **세 번 넘친 줄의 보고는 한 줄이었다.** 이 판의 두 컴파일러에서 같은 소스 위치의 보고는 한 번만 나왔다. 「보고가 한 줄」은 「한 번 일어났다」가 아니다([11번 형제](../11-bitwise-operations-and-shifts/)가 아홉 번 지나간 시프트로 먼저 보였다).
- **`-fsanitize-trap=` 은 런타임 라이브러리 없이 멈춘다.** 문서의 말로는 보고 대신 `__builtin_trap` 을 넣고, 그래서 라이브러리가 링크되지 않는다. 이 판에서 종료 코드는 132 였고 메시지는 없었다(Clang 문서는 대개 `SIGILL` 이나 `SIGTRAP` 으로 끝난다고만 적는다). 어느 줄인지는 디버거로 찾아야 한다.
- ★ **「undefined」 묶음에 모든 검사가 들지는 않는다.** GCC 13.3 의 문서는 `-fsanitize=float-cast-overflow` 와 `-fsanitize=float-divide-by-zero` 가 `-fsanitize=undefined` 로 켜지지 않는다고 적는다. Clang 18.1 의 문서는 묶음에서 빠지는 것을 `float-divide-by-zero` · `unsigned-integer-overflow` · `implicit-conversion` · `local-bounds` · `nullability-*` 로 적는다. 그래서 `(int)2e10` 은 같은 플래그에서 clang 만 보고했다((5)의 `f`).
- **UB 가 아닌 것을 보는 검사도 있다.** 표의 마지막 줄에서 더 나온 둘은 부호 없는 계산의 랩어라운드와 좁히는 변환이다. Clang 문서는 좁히는 변환의 검사가 잡는 것을 「not undefined behavior, but are often unintentional」이라고, 부호 없는 넘침도 같은 뜻으로 적고, 둘 다 `-fsanitize=integer` 묶음에 둔다. gcc 13.3 은 그 묶음의 이름을 받지 않았다(`unrecognized argument`). 무엇이 UB 이고 무엇이 정의된 동작인가는 [54번 형제](../54-signed-integer-overflow/)다.
- **스택 추적은 따로 켠다.** `UBSAN_OPTIONS=print_stacktrace=1` 을 주자 보고 아래에 호출 스택이 붙었다. Clang 문서는 `-g` 와 `-fno-omit-frame-pointer` 로 컴파일하라고 적는다.

### (4) ASan — 켜는 법 · 보고를 읽는 법 · 첫 건에서 멈춘다

**언제 쓰나** — 힙 · 스택 · 전역의 범위 밖 접근, 해제 후 사용, 이중 해제, 누수를 실행 중에 확인할 때.

```c
static char *copy_name(const char *name) {
    char *copy = malloc(strlen(name));       /* 끝의 '\0' 자리가 없다 */
    if (!copy) return NULL;
    strcpy(copy, name);
    return copy;
}
/* main : first = copy_name("guest") · second = copy_name("second-name") · free(first) — second 는 해제하지 않는다 */
```

켜는 플래그는 `-fsanitize=address` 이고 컴파일과 링크 둘 다에 준다. 전체 소스는 질문 글 5번에 있다.

```text
===== s58e.c — gcc -std=c17 =====
(새니타이저 없음)                         : first = guest · second = second-name · exit 0
-fsanitize=address                      : heap-buffer-overflow · 아무 줄도 못 찍고 exit 1
-g -fsanitize=address 의 보고 (주소는 뺐다)
  ERROR: AddressSanitizer: heap-buffer-overflow …
  WRITE of size 6 at … thread T0
      #0 … in strcpy …
      #1 … in copy_name … s58e.c:9
      #2 … in main … s58e.c:15
  … is located 0 bytes after 5-byte region …
  allocated by thread T0 here:
      #0 … in malloc …
      #1 … in copy_name … s58e.c:7
malloc(strlen(name) + 1) 로 고친 뒤       : LeakSanitizer: detected memory leaks · Direct leak of 12 byte(s) · exit 1
```

- ★ **일반 빌드는 맞는 출력을 내고 0 으로 끝났다.** 한 바이트 넘친 쓰기가 아무 증상을 내지 않았다([56번 형제](../56-spatial-violations-out-of-bounds-and-null/)).
- ★ **보고는 네 덩이로 읽는다.** ① 종류(`heap-buffer-overflow`) ② 무슨 접근인가(`WRITE of size 6` — 여섯 바이트를 쓰려 했다)와 그 호출 스택 ③ 그 주소가 어느 블록의 어디인가(「5바이트 영역의 0바이트 뒤」 — 한 칸 넘쳤다) ④ 그 블록을 어디서 받았나(`allocated by`). 크기를 잘못 셈해 받은 버그라면 고칠 줄은 ④ 에 있다 — 여기서는 `malloc(strlen(name))` 의 7번 줄이다. 크기는 맞고 첨자가 넘친 버그라면 ② 쪽이다. 해제 후 사용이면 ⑤ 어디서 해제했나(`freed by`)가 더 붙는다.
- **`-g` 가 없으면 줄 번호가 없다.** 같은 보고가 `copy_name (실행 파일+0x12b1)` 꼴로 나왔다. Clang 문서는 더 나은 스택을 위해 `-fno-omit-frame-pointer` 를, 쓸 만한 속도를 위해 `-O1` 이상을 권한다.
- ★ **첫 건에서 멈춘다 — 종료 코드 1.** Clang 문서는 「AddressSanitizer exits on the first detected error. This is by design」이라고 적고, 까닭으로 메모리가 한 번 망가진 뒤의 보고는 믿기 어렵다는 것을 든다. UBSan 과 기본값이 반대다. 그래서 둘째 호출의 넘침과 누수는 첫 버그를 고치기 전에는 보이지 않았다.
- **누수 검사는 ASan 에 들어 있다.** Clang 문서는 리눅스에서 누수 검사가 기본으로 켜진다고 적는다. 프로세스가 끝날 때 한 번 돈다. 넘침을 고치자 해제하지 않은 `second` 가 보고됐다. 실패 경로의 정리를 이것으로 검산하는 법은 [13번 형제](../13-goto-cleanup-idiom/)다.
- **실행할 때의 설정은 `ASAN_OPTIONS` 로 준다.** `detect_leaks=0`(누수 검사 끔 — 고친 판이 exit 0), `exitcode=42`(종료 코드가 42), `abort_on_error=1`(134), `log_path=이름`(보고를 `이름.<프로세스 번호>` 파일로)을 돌려 확인했다. 전체 목록은 `ASAN_OPTIONS=help=1` 이 찍는다고 GCC 문서가 적는다.
- **계속 가게 할 수도 있다.** `-fsanitize-recover=address` 로 컴파일하고 `ASAN_OPTIONS=halt_on_error=0` 을 주자 넘친 쓰기와 그 뒤의 넘친 읽기, 누수가 한 실행에서 보고됐고 **종료 코드는 0** 이었다. GCC 문서는 ASan 의 이 기능을 experimental 이라고 적는다.

### (5) 열네 위반 × 아홉 빌드 — 어느 도구가 무엇을 보나

**언제 쓰나** — 「새니타이저를 켰다」가 무엇을 덮는지 정확히 말해야 할 때.

`s58c.c` 는 인자의 첫 글자로 위반 하나를 고른다. `switch` 의 갈래마다 한 줄짜리 위반이 있다 — 예를 들어 `h` 는 `malloc(8)` 로 받은 블록의 `block[8]` 에 쓰고, `a` 는 `int` 객체의 주소를 `int *` 와 `float *` 로 함께 넘긴다. 전체 소스는 질문 글 6번에 있다.

```text
===== s58c.c — -std=c17 -g -O0 · 빌드 아홉(gcc 와 clang 의 일반 · UBSan · ASan · 둘 함께, clang 의 MSan) =====
칸은 「보고의 종류 · 종료 코드」, 「—」 는 보고 없음. 두 컴파일러가 다르면 칸에 적었다.
위반                | 일반 빌드 (gcc)         | UBSan                 | ASan                       | MSan (clang 만)
o 부호 있는 넘침        | 틀린 값 · 0             | 보고 · 0               | — · 0                      | — · 0
s 시프트량 32         | 1 · 0                  | 보고 · 0               | — · 0                      | — · 0
z 0 으로 나눔         | 136                    | 보고 · 136 (clang 1)   | FPE · 1                    | FPE · 1
f 범위 밖 실수→정수      | -2147483648 · 0        | gcc — · clang 보고 · 0  | — · 0                      | — · 0
m 정렬 안 맞는 포인터    | 2 · 0                  | 보고 · 0               | — · 0                      | — · 0
k 스택 배열 밖 쓰기      | 1 · 0                  | 보고 · 0               | stack-buffer-overflow · 1  | — · 0
h 힙 블록 밖 쓰기       | 1 · 0                  | — · 0                 | heap-buffer-overflow · 1   | — · 0
n 널 역참조           | 139                    | 보고 · 139 (clang 1)   | SEGV · 1                   | SEGV · 1
u 해제 후 읽기         | (실행마다 다른 값) · 0    | — · 0                 | heap-use-after-free · 1    | use-of-uninitialized-value · 1
d 이중 해제           | glibc 의 메시지 · 134    | — · 134               | double-free · 1            | — · 0
l 누수              | 1 · 0                  | — · 0                 | 누수 · 1 (clang 은 — · 0)   | — · 0
i 초기화 안 한 값       | 1 또는 2 · 0            | — · 0                 | — · 0                      | use-of-uninitialized-value · 1
a 앨리어싱 위반         | 1073741824 · 0         | — · 0                 | — · 0                      | — · 0
e 순서 없는 수정        | 4 · 0                  | — · 0                 | — · 0                      | — · 0
```

`-fsanitize=address,undefined` 빌드는 UBSan 열과 ASan 열을 합친 것과 같았다(둘 다 보고하는 `k` · `n` · `z` 는 UBSan 의 줄이 먼저 나오고 ASan 이 멈췄다 — 종료 코드 1). clang 의 `l` 만 달랐다(아래).

- ★ **UBSan 과 ASan 은 거의 겹치지 않는다.** UBSan 은 「이 연산이 규칙을 어겼나」를(넘침 · 시프트 · 정렬 · 널 · 크기가 보이는 배열의 첨자), ASan 은 「이 주소를 건드려도 되나」를(힙 · 스택 · 해제된 블록) 본다. 둘 다 본 것은 `k` · `n` · `z` 뿐이고, 그 가운데 `n` 과 `z` 의 ASan 줄은 신호를 받아 적은 것이다. 그래서 둘을 함께 켠다 — 목록의 줄이 `-fsanitize=address,undefined` 를 한 벌로 적는 까닭이다.
- ★ **일반 빌드에서 스스로 멈춘 것은 열넷 가운데 셋(`z` · `n` · `d`)이었다.** 나머지 열하나는 값을 찍고 0 으로 끝났다. 「돌려 보니 죽지 않았다」가 말해 주는 것이 이만큼이다.
- **초기화하지 않은 값은 MSan 만 봤다.** `i` 는 UBSan · ASan 빌드에서 조용했고 일반 빌드는 컴파일러에 따라 1 과 2 를 찍었다. MSan 은 clang 에만 있다 — gcc 13.3 은 `-fsanitize=memory` 를 `unrecognized argument` 로 거절했다. 불확정 값의 규칙은 [30번 형제](../30-initialization-rules-and-indeterminate-values/)다.
- **MSan 은 ASan 이 보는 것을 보지 않는다.** 범위 밖 쓰기(`k` · `h`)와 이중 해제(`d`)가 MSan 빌드에서 종료 코드 0 으로 지나갔다. `u` 를 잡은 것도 「해제된 메모리」가 아니라 「초기화되지 않은 값의 사용」으로였다.
- ★ **`a` 와 `e` 는 어느 빌드에서도 조용했다.** 앨리어싱 위반은 잘못된 주소도 범위 밖의 값도 아니어서 이 도구들이 볼 것이 없다. 격자 밖에서 clang 의 TSan 빌드(`-O0` · `-O2`)로도 돌렸고 둘 다 조용했다([55번 형제](../55-strict-aliasing-rule/) (7)절 — `-O2` 에서는 같은 줄이 1 을 찍었다). 한 식 안의 순서 없는 수정도 마찬가지다([10번 형제](../10-evaluation-order-and-sequence-points/)). 반대로 `e` 는 컴파일 경고가 잡는다 — gcc 는 `-Wsequence-point`, clang 은 `-Wunsequenced` 를 냈다. 실행 도구가 못 보는 것을 정적 도구가 보는 자리다.
- **같은 이름의 플래그가 컴파일러마다 다른 것을 본다.** `f` 는 clang 의 UBSan 만 보고했고((3)), 누수 `l` 은 gcc 의 ASan 만 보고했다. clang 의 ASan 단독 빌드는 다섯 번 돌려 다섯 번 조용했고, 같은 clang 이라도 `-fsanitize=address,undefined` 빌드는 보고했다. 까닭은 캐지 않았다.
- **이 격자는 `-O0` 의 것이다.** gcc 의 UBSan 은 `-O1` · `-O2` 에서 `h` 도 보고했다(「store to address … with insufficient space」 — [56번 형제](../56-spatial-violations-out-of-bounds-and-null/) (7)절의 `object-size` 검사). 최적화 수준이 보고를 줄이기도 한다 — (7)절.
- **컴파일 경고는 열넷 가운데 넷이었다.** gcc `-O2 -Wall -Wextra` 는 `e` · `u` · `d` · `i` 를 알렸고(`-O0` 에서는 `i` 가 빠진 셋), clang 은 `e` 하나였다. `-fanalyzer` 는 여기에 `n` 을 더했다.

### (6) 함께 못 켜는 조합과 TSan · MSan — 빌드는 하나로 끝나지 않는다

**언제 쓰나** — CI 의 빌드 구성을 정할 때. 「새니타이저 빌드 하나」로 끝내려 할 때.

```text
===== 빈 main 을 -fsanitize=<조합> 으로 컴파일 =====
조합               | gcc 13.3                         | clang 18.1
address,undefined | 됨                               | 됨
address,leak      | 됨                               | 됨
address,thread    | 거절 (incompatible)              | 거절 (not allowed with)
thread,leak       | 거절 (incompatible)              | 거절 (not allowed with)
address,memory    | 거절 (memory 를 모름)              | 거절 (not allowed with)
memory,thread     | 거절 (memory 를 모름)              | 거절 (not allowed with)
memory,undefined  | 거절 (memory 를 모름)              | 됨
thread,undefined  | 컴파일은 됨 — 실행은 아래            | 됨
```

```text
===== s58f.c — 스레드 둘이 같은 전역 counter 를 십만 번씩 올린다 · -O1 -g =====
일반 빌드 gcc -O0 (여섯 번)         : 106225 ~ 166638 (실행마다 다른 값) · exit 0
일반 빌드 gcc -O1 (여섯 번)         : 100000 여섯 번 · exit 0
일반 빌드 clang -O1 (여섯 번)       : 200000 여섯 번 · exit 0
-fsanitize=address,undefined       : 보고 0 · exit 0 (두 컴파일러)
clang -fsanitize=thread            : 「WARNING: ThreadSanitizer: data race」 · exit 66
gcc   -fsanitize=thread            : 「FATAL: ThreadSanitizer: unexpected memory mapping」 · exit 66 (세 번 가운데 한 번은 139)
gcc   -fsanitize=thread, setarch -R : 「WARNING: ThreadSanitizer: data race」 · exit 66
```

```text
===== s58h.c — 할당 · 채우기 · 합산 · 해제를 이십만 번 · -O1 -g · 세 번 가운데 가장 빠른 것 (어림) =====
빌드               | gcc 시간 | gcc 최대 메모리 | clang 시간 | clang 최대 메모리
일반               | 0.29초  | 1.4 MB        | 0.25초    | 1.4 MB
UBSan             | 0.55초  | 3.9 MB        | 0.34초    | 1.9 MB
ASan              | 0.94초  | 316 MB        | 0.84초    | 316 MB
ASan + UBSan      | 1.21초  | 318 MB        | 0.95초    | 316 MB
MSan              | —       | —             | 0.36초    | 4.1 MB
TSan              | —       | —             | 2.31초    | 18.8 MB
```

- ★ **ASan · TSan · MSan 은 서로 함께 켜지 못한다.** GCC 문서는 `-fsanitize=address` 가 `-fsanitize=thread` 와 함께 쓰일 수 없다고 적고, 「-fsanitize=all is not allowed, as some sanitizers cannot be used together」라고 적는다. 그래서 「전부 켠 빌드」는 없다 — 넷을 다 보려면 빌드가 적어도 셋(ASan + UBSan · TSan · MSan)이다.
- ★ **데이터 레이스는 ASan · UBSan 이 보지 않는다.** 두 스레드가 동기화 없이 같은 변수를 고치는 `s58f.c` 는 ASan + UBSan 빌드에서 보고 0건이었다. 일반 빌드의 값은 최적화 수준에 따라 틀리기도(`-O0`) 「맞기도」(clang `-O1` 의 200000) 했다 — 값이 맞아 보여도 레이스는 있다. TSan 이 그것을 `data race` 로 알렸다. 레이스가 왜 UB 인가와 고치는 법은 [32번 형제](../32-what-volatile-actually-guarantees/) · [`cs/os/15`](../../../../cs/os/15-race-conditions/)다.
- **이 PC 에서 gcc 의 TSan 은 그대로는 시작하지 못했다.** 프로그램의 첫 줄에 닿기 전에 런타임이 `FATAL` 을 찍고 끝났다. 주소 공간 무작위 배치를 끄고(`setarch x86_64 -R`) 돌리자 레이스를 보고했다. GCC 문서가 ASan 의 설명에서 주소 무작위화를 끄는 법으로 적은 명령이 이것이다. clang 의 TSan 은 그대로 돌았다. 까닭은 캐지 않았다.
- **MSan 은 「프로그램 전체가 계측돼야 한다」는 조건이 붙는다.** Clang 문서는 「MemorySanitizer requires that all program code is instrumented. This also includes any libraries that the program depends on, even libc.」라고 적고, 지키지 않으면 거짓 보고가 날 수 있다고 적는다. 흔한 libc 함수는 런타임이 가로채 준다고도 적는다. 이 편의 `i` 는 표준 라이브러리만 쓰는 한 파일이라 그대로 돌았다.
- **값은 든다.** Clang 문서가 적은 「전형적인」 느려짐은 ASan 2배, MSan 3배, TSan 5 ~ 15배다. 위 표의 수는 작은 프로그램 하나의 것이라 그 수와 같을 까닭이 없다 — 자릿수만 본다. ASan 의 316 MB 는 격리 때문이다([57번 형제](../57-temporal-violations-use-after-free-and-dangling/) (7)절 — `ASAN_OPTIONS=quarantine_size_mb=16` 으로 돌리자 28 MB 였다). 그래서 새니타이저 빌드는 테스트에 쓰고 내보내는 빌드와 따로 둔다.
- **TSan 이 넣는 종료 코드는 66, 누수 검사만 켠 빌드(`-fsanitize=leak`)는 23 이었다.** ASan · UBSan(멈추는 방식) · MSan 은 1 이었다. 위키의 표는 공통 플래그 `exitcode` 의 기본값을 1 로, LSan 의 것을 23 으로 적는다.

### (7) 조용함이 말해 주지 않는 것 — 실행되지 않은 경로 · 계측되지 않은 코드 · 지워진 접근

**언제 쓰나** — 「ASan 을 켠 테스트가 전부 통과했다」를 근거로 삼으려 할 때.

```c
/* s58g_lib.c */
void fill_squares(int *table, int count) { for (int i = 0; i < count; i++) table[i] = i * i; }

/* s58g.c */
static int peek_ninth(const int *table) { int beyond = table[8]; (void)beyond; return 0; }
    /* main 안 */
    int *table = malloc(8 * sizeof *table);          /* 칸은 여덟 */
    fill_squares(table, count);                      /* count 는 첫 인자 */
    int status = (argc > 2) ? peek_ninth(table) : 0;
```

```text
===== s58g.c + s58g_lib.c — -std=c17 -g · gcc 와 clang 이 같았다 =====
빌드                                           | 실행          | 결과
둘 다 -fsanitize=address · -O0                 | ./x 8         | 보고 없음 · exit 0
                                              | ./x 9         | heap-buffer-overflow (fill_squares 의 쓰기) · exit 1
s58g_lib.c 만 새니타이저 없이 컴파일 · -O0        | ./x 9         | 보고 없음 · exit 0
                                              | ./x 40        | 보고 없음 · exit 0
둘 다 -fsanitize=address · -O0                 | ./x 4 x       | heap-buffer-overflow (peek_ninth 의 읽기) · exit 1
둘 다 -fsanitize=address · -O1 · -O2           | ./x 4 x       | 보고 없음 · exit 0
새니타이저 없는 빌드 (gcc -O0)                   | ./x 9         | 보고 없음 · exit 0
                                              | ./x 40        | exit 134
```

- ★ **실행되지 않은 경로는 보지 않는다.** 같은 ASan 빌드가 인자 8 에서는 조용했고 9 에서 보고했다. 버그는 두 실행 모두 바이너리 안에 있다. 새니타이저의 「통과」는 **그 입력에서** 위반이 없었다는 말이다 — 어떤 입력을 넣느냐가 검출을 정하고, 입력을 기계로 넓히는 것이 퍼징이다(이 편의 범위 밖).
- ★ **계측되지 않은 코드의 접근은 보지 않는다.** `s58g_lib.c` 만 `-fsanitize` 없이 컴파일하자 서른두 칸을 넘쳐 쓴 실행(인자 40)이 ASan 빌드에서 종료 코드 0 이었다. 검사는 접근하는 코드에 들어가 있다 — 미리 빌드된 라이브러리나 플래그가 빠진 목적 파일 안의 접근에는 검사가 없다. 새니타이저 플래그는 **모든** 번역 단위와 링크에 준다. (4)에서 `strcpy` 안의 넘침이 잡힌 것은 ASan 의 런타임이 그 함수를 가로챘기 때문이다 — 보고의 `#0` 이 런타임의 `strcpy` 였다.
- ★ **컴파일러가 지운 접근은 보지 않는다.** `peek_ninth` 의 배열 밖 읽기는 `-O0` 에서 보고됐고 `-O1` 부터 조용했다. 읽은 값을 쓰지 않으니 읽기 자체가 사라졌다. Clang 문서가 ASan 에 `-O1` 을 권하는 것은 속도 때문이고, 그 값으로 「쓰이지 않는 접근」의 검출을 내놓는다. UB 가 「없던 일」이 되는 쪽의 추론은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)이다.
- **앞 편들이 든 「조용한 경우」도 같은 줄에 선다.** 레드존을 건너뛴 접근과 구조체 안의 넘침([56번](../56-spatial-violations-out-of-bounds-and-null/) (7)절), 격리가 돈 뒤의 해제 후 사용과 프로그램이 직접 굴리는 풀([57번](../57-temporal-violations-use-after-free-and-dangling/) (7)절), 앨리어싱과 평가 순서((5)절), 공용체를 거친 읽기의 경계([23번 형제](../23-union-and-the-boundary-of-type-punning/))다.

## 문법 — 형태와 규칙

### 형태

```text
# 날마다 쓰는 컴파일 — 경고
cc -std=c17 -Wall -Wextra -Wconversion -Wshadow -Wwrite-strings -Wformat=2 -pedantic -O2 -c file.c
# 테스트용 빌드 1 — 주소와 연산 (컴파일과 링크 둘 다에 같은 -fsanitize)
cc -std=c17 -O1 -g -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize-recover=undefined file.c -o test_asan
# 테스트용 빌드 2 — 스레드가 있으면
cc -std=c17 -O1 -g -fsanitize=thread file.c -o test_tsan -pthread
# 테스트용 빌드 3 — 초기화하지 않은 값 (clang 만)
clang -std=c17 -O1 -g -fsanitize=memory file.c -o test_msan
# 실행할 때의 설정
ASAN_OPTIONS=detect_leaks=0  UBSAN_OPTIONS=print_stacktrace=1:halt_on_error=1  ./test_asan
```

위 다섯 줄은 형태다. 플래그마다의 동작은 (1) ~ (7)에서 따로 돌려 확인했다.

### 금지 사례 — 어느 것이 무슨 층인가

| 쓴 꼴 | 이 판에서 본 것 | 층 | 절 |
|---|---|---|---|
| `-Wall` 만 켜고 「경고 0건」에 기대기 | 열셋 가운데 셋만 알림 | 컴파일러의 묶음 | (1) |
| `-O0` 빌드의 경고만 보기 | gcc 가 다섯 가운데 하나만 알림 | 컴파일러 구현 | (2) |
| UBSan 빌드의 종료 코드로 통과를 판정 | 보고 2줄에 exit 0 | 도구의 기본값 | (3) |
| `-fsanitize=undefined` 가 UB 를 다 본다고 믿기 | `(int)2e10` 을 gcc 가 보고하지 않음 | 도구의 묶음 | (3) · (5) |
| 링크 줄에서 `-fsanitize` 를 빼거나 일부 파일만 계측 | 서른두 칸 넘친 쓰기가 exit 0 | 도구의 범위 | (7) |
| 「ASan 통과」를 「메모리 버그 없음」으로 읽기 | 인자 8 은 조용 · 9 는 보고 | 도구의 범위 | (7) |

### 규칙 불릿

- ★ **경고는 `-Wall -Wextra` 에서 시작해 `-Wconversion` · `-Wshadow` 를 더한다. 최적화를 켠 빌드에서도 본다.**
- **경고는 고치거나, 이름을 대고 끈다.** 줄 끝의 `[-W이름]` 이 끄는 이름이다.
- ★ **새니타이저는 테스트를 돌리는 빌드에 켠다 — ASan + UBSan 한 벌, 스레드가 있으면 TSan 한 벌 더.**
- ★ **UBSan 에는 `-fno-sanitize-recover=undefined` 를 함께 준다.** 종료 코드가 실패를 말하게 한다.
- **`-fsanitize` 는 모든 파일의 컴파일과 링크에 똑같이 준다. `-g` 를 함께 준다.**
- **도구가 조용하면 「이 입력 · 이 빌드에서」를 붙여 읽는다.**

## 어디서 틀리나

### 1. 「`-Wall` 은 모든 경고를 켠다」

(1)에서 `-Wall` 은 열셋 가운데 셋을 알렸다. 틀린 값을 낸 부호 비교와 좁히는 변환은 `-Wextra` 와 `-Wconversion` 에 있었다.

### 2. 「경고가 0건이면 UB 가 없다」

(2)에서 gcc `-O0` 은 UB 다섯 가운데 하나만 알렸고, (5)의 열넷 가운데 경고가 난 것은 넷이었다. 표준은 UB 라는 까닭만으로 진단을 요구하지 않는다.

### 3. 「새니타이저 빌드의 테스트가 0 으로 끝났으니 보고가 없었다」

(3)에서 UBSan 은 보고 2줄을 내고 종료 코드 0 이었다. 멈추게 하는 플래그를 주지 않으면 러너는 실패를 보지 못한다.

### 4. 「`-fsanitize=address,undefined` 면 메모리와 UB 를 다 본다」

(5)에서 초기화하지 않은 값 · 앨리어싱 · 순서 없는 수정이 그 빌드에서 조용했고, (6)에서 데이터 레이스도 조용했다. 넷은 보는 것이 다르다.

### 5. 「ASan 을 켜고 통과했으니 그 코드에는 범위 밖 접근이 없다」

(7)에서 같은 빌드가 인자에 따라 조용했고, 계측되지 않은 파일의 넘침과 `-O1` 이 지운 읽기도 조용했다.

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | 진단이 요구되는 것은 문법 규칙과 제약의 위반뿐 · UB 라는 것만으로는 아무 요구가 없다 — 경고도 실행 중의 검사도 표준의 것이 아니다 | N3220 5.1.1.3 · 3.5.3 |
| **구현 정의** | 문서화 의무 | 진단을 어떻게 알아볼 수 있게 내는가 | N3220 J.3 |
| **컴파일러의 문서** | 그 판이 약속한 것 | `-Wall` · `-Wextra` 의 목록 · `-Wconversion` 의 뜻 · `-fsanitize=undefined` 에 든 검사와 빠진 검사 · 회복 방식의 기본값 · 함께 못 켜는 조합 | GCC 13.3 · Clang 18.1 문서 |
| **이 판의 관찰** | 돌려서 본 것 | 경고의 수 · 격자의 칸 · 종료 코드 132 · 1 · 23 · 66 · 플래그 없이 나온 서식 경고 · gcc TSan 의 시작 실패 · clang ASan 단독 빌드가 놓친 누수 · 시간과 메모리 | (1) ~ (7) |
| ★ **UB** | 아무 일이나 | 일반 빌드가 찍은 값과 종료 코드 전부 — 새니타이저의 보고는 「UB 가 일어났다」를 알리는 것이지 그 뒤의 동작을 정해 주는 것이 아니다 | (5) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 날마다의 컴파일 | `-Wall -Wextra` + `-Wconversion` · `-Wshadow` | `-Wall` 만 |
| 새 코드의 경고 정책 | `-Werror`(CI 에서) 또는 `-Werror=이름` | 경고를 쌓아 두기 |
| 남의 코드 · 옛 코드에 `-Wconversion` | 파일 · 모듈 단위로 차례로 켠다 | 수백 건을 캐스트로 한꺼번에 덮기 |
| 단위 테스트 빌드 | ASan + UBSan · `-g` · `-fno-sanitize-recover=undefined` | 일반 빌드로만 테스트 |
| 스레드가 있는 코드 | TSan 빌드를 따로 | ASan 빌드로 레이스까지 보려 하기 |
| 초기화하지 않은 값이 의심될 때 | clang 의 MSan 빌드(모든 코드를 계측) · gcc `-O2` 의 경고 · `-fanalyzer` | ASan · UBSan 의 조용함에 기대기 |
| 내보내는 빌드 | 새니타이저 없이 — 완화책은 [`cs/security/24`](../../../../cs/security/24-memory-safety-exploits/) | ASan 빌드를 그대로 |
| 도구가 모두 조용한 코드의 검토 | 앨리어싱 · 평가 순서 · 안 도는 경로를 사람이 본다 | 「도구가 통과했다」로 끝내기 |

## 핵심 문장

1. ★ **`-Wall` 은 「쉽게 피할 수 있는 것」의 묶음이다 — 열셋 가운데 셋이었고, 틀린 값을 낸 세 줄 가운데 둘은 `-Wextra` 와 `-Wconversion` 이 알렸다.**
2. **표준은 UB 라는 까닭만으로 진단을 요구하지 않는다. 경고는 컴파일러가 그 최적화 수준에서 알아낸 것의 부산물이라 수준과 컴파일러에 따라 달라진다.**
3. ★ **UBSan 은 기본으로 보고하고 계속 가며 종료 코드 0 을 낸다. 같은 줄의 보고는 한 번이다. 멈추게 하려면 `-fno-sanitize-recover=` 를 준다.**
4. **`-fsanitize=undefined` 는 묶음의 이름이고, 무엇이 드는지는 컴파일러마다 다르다.**
5. ★ **ASan 은 첫 건에서 멈추고 종료 코드 1 을 낸다. 보고는 종류 · 접근 · 그 주소의 자리 · 할당한 곳의 네 덩이로 읽는다.**
6. ★ **UBSan 은 연산을, ASan 은 주소를, MSan 은 초기화하지 않은 값을, TSan 은 레이스를 본다. ASan · TSan · MSan 은 한 빌드에 함께 넣지 못한다.**
7. ★ **앨리어싱 위반과 순서 없는 수정은 네 새니타이저 어느 것도 보지 않았다.**
8. ★ **새니타이저의 조용함은 「이 입력에서 · 계측된 코드에서 · 컴파일러가 남긴 접근에서」 위반이 없었다는 말이다.**

## 관련 자료

- [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번](../56-spatial-violations-out-of-bounds-and-null/) · [57번 형제](../57-temporal-violations-use-after-free-and-dangling/) — 위반 넷과, 그 위반 하나에 맞춘 도구의 세부((7)절들).
- [10번 형제 — 평가 순서](../10-evaluation-order-and-sequence-points/) · [23번 형제 — `union`](../23-union-and-the-boundary-of-type-punning/) — 실행 도구가 보지 않는 UB.
- [11번 형제 — 시프트](../11-bitwise-operations-and-shifts/) — UBSan 이 같은 자리를 한 번만 보고한 실험과 시프트의 경고 플래그.
- [30번 형제 — 초기화와 불확정 값](../30-initialization-rules-and-indeterminate-values/) — MSan · `-fanalyzer` 가 보는 것의 규칙 쪽.
- [32번 형제 — `volatile`](../32-what-volatile-actually-guarantees/) — 데이터 레이스와 TSan 의 보고.
- [13번 형제](../13-goto-cleanup-idiom/) · [19번 형제](../19-void-pointer-null-pointer-and-null/) · [20번 형제](../20-null-terminated-strings-and-string-literals/) — 실패 경로의 누수, `-pedantic` 과 `-Wwrite-strings` 가 실제로 알리는 줄.
- [`cs/language/20` — 미정의 동작 · 경계 검사 · 메모리 안전](../../../../cs/language/20-undefined-behavior-and-memory-safety/) — UB 에 기댄 컴파일러의 추론과 메모리 안전의 네 축.
- [`cs/security/24` — 버퍼 오버플로 · UAF · 완화책](../../../../cs/security/24-memory-safety-exploits/) — 스택 보호와 `_FORTIFY_SOURCE`.
- [`cs/os/15` — 경쟁 조건](../../../../cs/os/15-race-conditions/) · [`languages/go/syntax/35`](../../../go/syntax/35-data-races-and-the-race-detector/) — 레이스의 원리와, Go 에서 레이스 검출기를 켜는 법.

## 용어 풀이

> **새니타이저(sanitizer)** — 컴파일할 때 검사 코드를 끼워 넣고 런타임 라이브러리를 함께 링크해, 실행 중에 위반을 알리는 도구. ASan(AddressSanitizer) · UBSan(UndefinedBehaviorSanitizer) · MSan(MemorySanitizer) · TSan(ThreadSanitizer) · LSan(LeakSanitizer)이 있다.

> **회복(recover)** — 새니타이저가 보고한 뒤 프로그램을 계속 돌리는 방식. UBSan 은 기본이 회복이고 ASan 은 기본이 멈춤이다.

> **정적 분석** — 프로그램을 돌리지 않고 코드를 읽어 문제를 찾는 것. 컴파일 경고와 `-fanalyzer` 가 여기에 든다. 돌려서 찾는 것은 동적 분석이다.

## 더 들어가면

- **Valgrind · clang-tidy · cppcheck** — 새니타이저와 다른 방식의 실행 검사기와, 컴파일러 밖의 정적 분석기다. 이 PC 에 없어 돌리지 않았다.
- **clang 의 TypeSanitizer(`-fsanitize=type`)** — 앨리어싱 위반을 보는 실험적 새니타이저다. 이 판의 clang 18.1 에는 없다([55번 형제](../55-strict-aliasing-rule/) (7)절).
- **`-fsanitize=bounds-strict` · `local-bounds` · `-fsanitize=pointer-compare` · 억제 목록(suppressions) · `no_sanitize` 속성** — 묶음 밖의 검사들과, 고칠 수 없는 남의 코드의 보고를 끄는 방법이다. 돌리지 않았다.
- **clang ASan 단독 빌드가 누수를 놓친 까닭 · gcc TSan 이 시작하지 못한 까닭** — 캐지 않았다. 뒤쪽은 `setarch -R` 로 돌았다는 것까지다.

## 실행 환경

**기준 소스** — C23 대응 공개 초안 [**N3220**](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf)에서 3.5.3(「behavior, upon use of a nonportable or erroneous program construct or of erroneous data, for which this document imposes no requirements」)과 5.1.1.3(「A conforming implementation shall produce at least one diagnostic message … if a preprocessing translation unit or translation unit contains a violation of any syntax rule or constraint … Diagnostic messages are not required to be produced in other circumstances.」)을 본문에서 직접 찾아 읽었다.
[GCC 13.3 — Warning Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Warning-Options.html)(`-Wall` · `-Wextra` 의 목록 · `-Wpedantic` · `-Werror=` · `-Wconversion` · `-Wsign-conversion` · `-Wwrite-strings` · `-Wmaybe-uninitialized` · `-Warray-bounds` · 최적화와 경고의 문단) · [Static Analyzer Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Static-Analyzer-Options.html)(`-fanalyzer`) · [Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Instrumentation-Options.html)(`-fsanitize=address` · `thread` · `leak` · `undefined` 와 그 아래 검사들 · `-fsanitize-recover` · `-fsanitize-trap` · 「-fsanitize=all is not allowed」) · [Clang 18.1 — UndefinedBehaviorSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/UndefinedBehaviorSanitizer.html)(검사의 목록과 묶음 · 회복과 트랩 · `UBSAN_OPTIONS`) · [AddressSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/AddressSanitizer.html) · [ThreadSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/ThreadSanitizer.html) · [MemorySanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/MemorySanitizer.html) · [LeakSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/LeakSanitizer.html) · [Clang 18.1 사용 설명서](https://releases.llvm.org/18.1.0/tools/clang/docs/UsersManual.html)(`-Weverything`) · 새니타이저 위키의 [공통 플래그 표](https://github.com/google/sanitizers/wiki/SanitizerCommonFlags)(`exitcode` · `abort_on_error` · `log_path`) · [ASan 플래그 표](https://github.com/google/sanitizers/wiki/AddressSanitizerFlags)(`halt_on_error`) · [LeakSanitizer 설명](https://github.com/google/sanitizers/wiki/AddressSanitizerLeakSanitizer)(`exitcode` 23).
**실행 검증** — 이 문서의 경고 수 · 보고의 종류 · 종료 코드 · 시간은 「이 판」의 버전에서 실제로 돌려 받은 것이다. 셸은 `LC_ALL=C`, 코어는 `ulimit -c 0` 으로 껐다. 표는 빌드와 인자마다 돌린 출력을 한 줄씩 모은 요약이고, 보고는 종류를 말하는 낱말만 옮겼다(주소 · 경로 · 프로세스 번호는 뺐다). (6)의 시간은 `date` 로 잰 세 번 가운데 가장 짧은 것, 메모리는 `/usr/bin/time` 의 최대 상주 크기다.
**버전** — 표준의 문장은 C23 초안(N3220) 기준이다. 플래그의 목록과 묶음은 GCC 13.3 · Clang 18.1 의 문서 기준이고 판마다 달라진다. 위키는 2026-12-23 에 받은 판이다.
**경계** — 위반 넷의 규칙과 그 위반에 맞춘 도구의 세부는 [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번](../56-spatial-violations-out-of-bounds-and-null/) · [57번 형제](../57-temporal-violations-use-after-free-and-dangling/), 컴파일러의 추론은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/), 완화책과 공격은 [`cs/security/24`](../../../../cs/security/24-memory-safety-exploits/), 레이스는 [32번 형제](../32-what-volatile-actually-guarantees/)와 [`cs/os/15`](../../../../cs/os/15-race-conditions/)가 정본이다. 새니타이저가 안에서 움직이는 원리(섀도 메모리)와 퍼징은 `cs/testing` 에 따로 쓰일 주제의 몫이라 싣지 않았다. 여기는 **C 에서 경고와 새니타이저를 어떻게 켜고, 어느 도구가 무엇을 보고 무엇을 못 보나**만 본다.
선행 — [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번](../56-spatial-violations-out-of-bounds-and-null/) · [57번 형제](../57-temporal-violations-use-after-free-and-dangling/).
