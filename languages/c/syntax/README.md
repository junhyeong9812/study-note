# C — 문법·API 주제 목록

언어 선택의 축(“틀렸을 때 어떻게 틀리는가”)은 [`../../c-cpp-csharp.md`](../../c-cpp-csharp.md)에 있다.
이 목록은 그 문서의 **논증이 아니라 “그래서 어떻게 쓰나**”를 자른다 — 같은 미정의 동작이라도 저기서는 *왜 은행 원장에서 최악인가*이고, 여기서는 *어떤 코드가 그것을 만드는가·어떻게 막고 어떻게 잡는가*다.

## 이 언어에서 무엇을 자르는 축

C 는 기능이 적은 언어라 “기능 목록”으로 자르면 30개면 끝난다.
그런데 실제로 인출이 필요한 것은 기능이 아니라 **기능이 만나는 자리의 규칙**이다 — 배열이 포인터가 되는 자리, 정수가 말없이 승격되는 자리, 객체의 수명이 끝나는 자리.
그래서 다섯 축으로 자른다.

```text
① 선언과 타입    선언을 읽는 법 · 어떤 변환이 말없이 일어나는가
② 메모리 모델    포인터 · 배열 감쇠 · 집합체 레이아웃 · 저장 기간
③ 경계와 계약    const/volatile/restrict · 소유권 · errno · 헤더와 링크
④ 표준 라이브러리  stdio · string · stdlib — "함정이 있는 함수"가 본체다
⑤ 미정의 동작     조용히 틀리는 네 자리 + 그것을 잡는 도구
```

⑤는 다른 언어 목록에 없는 C 고유의 축이다. 다른 언어에서 “런타임 오류”인 것이 C 에서는 **증상이 없는 사건**이라, 규칙 자체를 인출 대상으로 세우지 않으면 배울 자리가 없다.

## 주제 목록

| # | 주제 | 분류 | 무엇을 인출하게 되나 | 선행 | 기존 주제 | 우선 |
|---|------|------|----------------------|------|-----------|------|
| 01 | [선언 문법과 읽는 법](01-declaration-syntax-and-reading/) | 문법 | `char *(*f[3])(int)` 같은 선언을 안쪽→바깥으로 읽어 타입을 말로 옮기고, 같은 타입을 선언으로 되쓸 수 있다 | — | — | A |
| 02 | [기본 타입·크기·고정폭 정수](02-basic-types-sizes-and-fixed-width-integers/) | 문법 | `int` 의 크기가 왜 고정이 아닌지 설명하고, `<limits.h>`·`<stdint.h>`(`int32_t`·`size_t`) 중 무엇을 언제 쓸지 판단할 수 있다 | 01 | [`data-representation/`](../../../cs/foundations/data-representation/) — 2진 표현·2의 보수는 거기, 여기는 **타입 선택** | A |
| 03 | [정수 승격과 통상 산술 변환](03-integer-promotion-and-usual-arithmetic-conversions/) | 문법 | `unsigned` 와 `int` 를 비교·연산할 때 어느 쪽으로 변환되는지 예측하고, `-1 < sizeof(x)` 가 거짓이 되는 이유를 설명할 수 있다 | 02 | — | A |
| 04 | [부동소수점 타입과 변환](04-floating-point-types-and-conversions/) | 문법 | `float`/`double` 혼합 연산의 결과 타입을 예측하고, 정수↔부동소수 변환에서 값이 잘리는 자리를 짚을 수 있다 | 02 | [`data-representation/`](../../../cs/foundations/data-representation/) — IEEE 754 표현은 거기, 여기는 **C 의 변환 규칙** | B |
| 05 | [명시 캐스트와 포인터 변환](05-explicit-casts-and-pointer-conversions/) | 문법 | 캐스트가 “비트를 바꾸는 것”인지 “해석을 바꾸는 것”인지 구분하고, 어떤 캐스트가 경고를 끄기만 하는지 판단할 수 있다 | 03 | — | B |
| 06 | [`typedef` 와 타입 별칭](06-typedef-and-type-aliases/) | 문법 | `typedef` 가 새 타입을 만들지 않는다는 것을 설명하고, 함수 포인터·구조체에서 별칭이 값을 내는 자리를 고를 수 있다 | 01 | — | B |
| 07 | [`enum` 과 열거 상수](07-enum-and-enumeration-constants/) | 문법 | 열거 상수의 타입·값 규칙을 설명하고, C23의 고정 기반 타입 지정(`enum E : unsigned char`)이 무엇을 바꾸는지 안다 | 02 | — | B |
| 08 | [`sizeof`·정렬·`offsetof`](08-sizeof-alignment-and-offsetof/) | 문법 | `sizeof` 가 컴파일 시간에 결정되는 자리와 아닌 자리를 가르고, `_Alignof`/`alignas`(C11)로 정렬을 지정할 수 있다 | 02 | — | B |
| 09 | [연산자 우선순위와 결합성](09-operator-precedence-and-associativity/) | 문법 | `*p++`·`a & b == c` 같은 식이 실제로 어떻게 묶이는지 예측하고, 괄호가 필수인 자리를 안다 | — | — | A |
| 10 | [평가 순서와 시퀀스 포인트](10-evaluation-order-and-sequence-points/) | 문법 | `i = i++ + 1` 류가 왜 미정의인지 설명하고, 함수 인자 평가 순서에 의존하는 코드를 찾아낼 수 있다 | 09 | — | B |
| 11 | [비트 연산과 시프트](11-bitwise-operations-and-shifts/) | 문법 | 마스크·플래그를 비트로 표현하고, 시프트량이 타입 폭 이상일 때·부호 있는 값을 시프트할 때 무엇이 미정의인지 판단할 수 있다 | 02, 03 | [`algorithm/29-bit-manipulation/`](../../../cs/algorithm/29-bit-manipulation/) — 비트 기법 자체는 거기, 여기는 **C 의 타입·UB 규칙** | B |
| 12 | [제어문과 `switch`](12-control-flow-and-switch/) | 문법 | `switch` 의 fallthrough·case 안 선언의 스코프·`default` 위치 자유를 설명하고 의도적 fallthrough를 표시할 수 있다 | — | — | B |
| 13 | [`goto cleanup` 관용구](13-goto-cleanup-idiom/) | 관용구 | 다중 자원 획득 함수에서 실패 경로를 역순 해제로 모으는 구조를 직접 쓰고, 왜 C 에 이 패턴이 남는지 설명할 수 있다 | 12, 37 | — | B |
| 14 | [포인터 — 주소·역참조·포인터 타입](14-pointers-address-dereference-and-pointer-types/) | 문법 | 포인터 변수의 값과 가리키는 값을 구분해 말하고, 이중 포인터가 필요한 자리(호출자 포인터 수정)를 고를 수 있다 | 01 | [`memory-management/`](../../../cs/foundations/memory-management/) — 주소 공간·스택 프레임은 거기, 여기는 **C 문법으로 어떻게 쓰나** | A |
| 15 | [포인터 산술과 인덱싱](15-pointer-arithmetic-and-indexing/) | 문법 | `a[i]` 가 `*(a+i)` 로 정의된다는 것에서 인덱싱의 성질(교환 가능·경계 없음)을 끌어내고, 포인터 차의 타입(`ptrdiff_t`)을 안다 | 14 | — | A |
| 16 | [배열-포인터 감쇠와 함수 매개변수](16-array-pointer-decay-and-function-parameters/) | 문법 | 배열이 포인터로 감쇠하는 자리를 전부 열거하고, 함수 안에서 `sizeof(arr)` 가 왜 원 배열 크기가 아닌지 설명할 수 있다 | 15 | [`data-structure/01-dynamic-array/`](../../../cs/data-structure/01-dynamic-array/) — 동적 배열 구조는 거기, 여기는 **감쇠 규칙** | A |
| 17 | [다차원 배열과 그 포인터 타입](17-multidimensional-arrays-and-pointer-types/) | 문법 | `int a[3][4]` 의 메모리 배치와 `int (*)[4]` 라는 감쇠 결과를 설명하고, 이중 포인터와 혼동하지 않을 수 있다 | 16 | — | B |
| 18 | [가변 길이 배열(VLA)](18-variable-length-arrays-vla/) | 문법 | VLA 가 어느 저장 기간에 놓이는지와 스택 소진 위험을 판단하고, C99 필수 → C11 선택 → C23 상태 변화를 안다 | 16 | — | C |
| 19 | [`void *`·널 포인터·`NULL`](19-void-pointer-null-pointer-and-null/) | 문법 | `void *` 가 왜 캐스트 없이 오갈 수 있는지 설명하고, `NULL`·`0`·C23 `nullptr` 의 차이를 판단할 수 있다 | 14 | — | A |
| 20 | [널 종단 문자열과 문자열 리터럴](20-null-terminated-strings-and-string-literals/) | 문법 | 문자열이 타입이 아니라 관례임을 설명하고, 문자열 리터럴의 저장 기간·수정 금지·`char *` vs `char []` 차이를 고를 수 있다 | 16 | — | A |
| 21 | [구조체 선언·초기화·지정 초기자](21-struct-declaration-initialization-and-designated-initializers/) | 문법 | 구조체를 선언·초기화·대입하고, 지정 초기자(C99)로 나머지 멤버가 0이 되는 규칙을 이용할 수 있다 | 01 | — | A |
| 22 | [구조체 패딩·정렬](22-struct-padding-and-alignment/) | 문법 | 멤버 순서가 구조체 크기를 바꾸는 이유를 설명하고, `sizeof` 결과를 손으로 계산해 맞힐 수 있다 | 08, 21 | — | B |
| 23 | [`union` 과 타입 펀닝의 경계](23-union-and-the-boundary-of-type-punning/) | 문법 | 공용체가 “동시에 담는” 것이 아님을 설명하고, C 에서 union 을 통한 타입 펀닝이 허용되는 범위와 그 밖(→ 55)을 구분할 수 있다 | 21 | — | B |
| 24 | [비트필드](24-bit-fields/) | 문법 | 비트필드로 플래그를 압축해 선언하고, 배치·부호·이식성이 구현 정의인 부분을 짚을 수 있다 | 22 | — | C |
| 25 | [불완전 타입과 opaque struct](25-incomplete-types-and-opaque-struct/) | 관용구 | 헤더에 `struct S;` 만 노출해 내부를 숨기는 구조를 직접 쓰고, 그 대가(크기를 모름 → 포인터로만 다룸)를 설명할 수 있다 | 21, 44 | — | B |
| 26 | [유연 배열 멤버](26-flexible-array-members/) | 문법 | 헤더+가변 길이 데이터를 한 번의 할당으로 묶는 구조를 쓰고, C99 이전 “길이 1 배열” 관용구와의 차이를 안다 | 21, 37 | — | C |
| 27 | [복합 리터럴](27-compound-literals/) | 문법 | `(struct P){.x=1}` 의 수명과 스코프를 설명하고, 임시 구조체를 함수 인자로 넘기는 자리에 쓸 수 있다 | 21 | — | C |
| 28 | [저장 기간 4종을 고르는 법](28-choosing-among-four-storage-durations/) | 문법 | 자동·정적·스레드·할당 저장 기간을 놓고 “이 값은 어디에 두어야 하나”를 판단하고, 각각의 수명 시작·끝을 말할 수 있다 | 14 | [`memory-management/`](../../../cs/foundations/memory-management/)·[`variables-and-memory/`](../../../cs/foundations/variables-and-memory/) — 스택/힙 구조는 거기, 여기는 **C 에서 무엇을 고르나** | A |
| 29 | 스코프와 링크(`static`·`extern`) | 문법 | 파일 스코프 `static` 이 링크를 바꾸는 것과 함수 안 `static` 이 저장 기간을 바꾸는 것을 구분해 설명할 수 있다 | 28 | — | A |
| 30 | 초기화 규칙과 불확정 값 | 문법 | 어떤 객체가 0으로 초기화되고 어떤 것이 불확정인지 구분하고, 불확정 값을 읽는 코드를 찾아낼 수 있다 | 28 | — | A |
| 31 | `const` 와 포인터 const 위치 | 문법 | `const char *` / `char * const` / `const char * const` 를 읽고 쓰며, `const` 가 최적화 보장이 아니라 **계약**임을 설명할 수 있다 | 14 | — | A |
| 32 | `volatile` 이 실제로 보장하는 것 | 문법 | `volatile` 이 막는 것(접근 제거·병합)과 막지 못하는 것(원자성·순서 보장)을 구분할 수 있다 | 31 | — | B |
| 33 | `restrict` 와 앨리어싱 계약 | 문법 | `restrict` 가 컴파일러에게 무엇을 약속하는지와 약속을 어겼을 때의 결과를 설명하고, `memcpy`/`memmove` 시그니처 차이를 읽을 수 있다 | 31, 55 | — | C |
| 34 | 함수 선언·정의·프로토타입 | 문법 | 프로토타입이 있는 호출과 없는 호출의 차이를 설명하고, `f()` 와 `f(void)` 의 의미 차이(및 C23의 변경)를 안다 | 01 | — | A |
| 35 | 함수 포인터와 콜백 테이블 | 문법 | 함수 포인터를 선언·대입·호출하고, `qsort` 비교자 같은 콜백과 디스패치 테이블을 직접 쓸 수 있다 | 06, 14 | — | A |
| 36 | 가변 인자 함수 `<stdarg.h>` | 표준 라이브러리 | `va_list` 로 가변 인자를 읽고, 기본 인자 승격 때문에 `float`·`char` 를 꺼내는 방식이 달라지는 것을 설명할 수 있다 | 03, 34 | — | B |
| 37 | `malloc`/`calloc`/`realloc`/`free` | 표준 라이브러리 | 네 함수의 반환·실패·초기화 차이를 말하고, `realloc` 실패 시 원본을 잃지 않는 호출 형태를 쓸 수 있다 | 28 | [`data-structure/35-allocator/`](../../../cs/data-structure/35-allocator/) — 할당자 내부 구현은 거기, 여기는 **API 계약과 실패 처리** | A |
| 38 | 소유권 관례를 코드로 표현하기 | 관용구 | “누가 해제하는가”를 이름·주석·반환 타입으로 표현하는 규칙을 세우고, 함수 시그니처만 보고 소유권 이전 여부를 판정할 수 있다 | 37 | — | A |
| 39 | `inline` 과 C 의 인라인 규칙 | 문법 | `inline`·`static inline`·`extern inline` 이 각각 어떤 정의를 남기는지 설명하고, 헤더에 둘 때의 링크 오류를 예측할 수 있다 | 29, 44 | — | C |
| 40 | `_Generic` 타입 제네릭 선택 | 문법 | `_Generic`(C11)으로 타입별 분기를 쓰고, 매크로와 결합해 타입 제네릭 인터페이스를 만드는 한계를 설명할 수 있다 | 41 | — | C |
| 41 | 전처리기 지시자와 조건부 컴파일 | 문법 | `#include`·`#define`·`#if`/`#ifdef` 가 컴파일 **이전** 단계임을 설명하고, 전처리 결과(`gcc -E`)를 읽어 문제를 짚을 수 있다 | — | [`compiler-pipeline/`](../../../cs/foundations/compiler-pipeline/) — 컴파일 단계 일반은 거기, 여기는 **C 전처리기 사용법** | A |
| 42 | 함수형 매크로의 함정 | 관용구 | 인자 중복 평가·괄호 누락·`do {} while(0)` 이유를 설명하고, 안전한 매크로를 직접 쓰거나 함수로 바꿀지 판단할 수 있다 | 41 | — | A |
| 43 | 문자열화 `#` 와 토큰 붙이기 `##` | 문법 | `#`·`##` 로 디버그 매크로·이름 생성 매크로를 쓰고, 확장 순서 때문에 한 겹 더 감싸야 하는 이유를 설명할 수 있다 | 42 | — | C |
| 44 | 헤더와 분할 컴파일 | 관용구 | 무엇을 헤더에 두고 무엇을 `.c` 에 둘지 가르고, include guard·`#pragma once`·순환 include 를 다룰 수 있다 | 29, 41 | [`compiler-pipeline/`](../../../cs/foundations/compiler-pipeline/) — 링커 일반은 거기, 여기는 **C 의 헤더 배치 규칙** | A |
| 45 | 번역 단위와 링크 오류 읽기 | 관용구 | `undefined reference` 와 `multiple definition` 을 보고 원인(선언만 있음 / 정의가 헤더에 있음)을 역추적할 수 있다 | 44 | — | A |
| 46 | `errno` 와 C 의 오류 반환 관례 | 표준 라이브러리 | “반환값으로 실패를 알리고 `errno` 로 이유를 안다”는 관례를 따라 오류를 검사하고, `errno` 를 언제 0으로 초기화해야 하는지 안다 | 34 | — | A |
| 47 | `<stdio.h>` — 스트림·버퍼링·서식 출력 | 표준 라이브러리 | `printf` 서식 지정자를 타입에 맞게 고르고(`%zu`·`%lld`), 버퍼링 모드가 출력 순서에 미치는 영향을 설명할 수 있다 | 02, 46 | — | A |
| 48 | `<stdio.h>` — 입력과 파일 | 표준 라이브러리 | `fgets`/`fread`/`fseek` 로 입력을 읽고, `scanf` 와 `gets` 계열이 왜 위험한지·EOF 와 오류를 어떻게 구분하는지 설명할 수 있다 | 47 | — | A |
| 49 | `<string.h>` 문자열 함수와 함정 | 표준 라이브러리 | `strlen`·`strcpy`·`strncpy`·`strcat` 의 경계 조건을 말하고, `strncpy` 가 널 종단을 보장하지 않는 자리를 짚을 수 있다 | 20 | [`algorithm/25-string-matching/`](../../../cs/algorithm/25-string-matching/) — 탐색 알고리즘은 거기, 여기는 **표준 함수의 계약** | A |
| 50 | `<string.h>` 메모리 함수 | 표준 라이브러리 | `memcpy`/`memmove`/`memset`/`memcmp` 를 고르고, 겹치는 영역·구조체 비교·`memset` 으로 포인터를 0으로 만드는 가정의 한계를 판단할 수 있다 | 33, 49 | — | A |
| 51 | `<stdlib.h>` — 변환·`qsort`·`bsearch` | 표준 라이브러리 | `strtol` 로 오류를 구분해 파싱하고(`atoi` 와 대비), `qsort` 비교자를 올바른 시그니처로 쓸 수 있다 | 35, 46 | [`algorithm/03-quick-sort/`](../../../cs/algorithm/03-quick-sort/)·[`algorithm/06-binary-search/`](../../../cs/algorithm/06-binary-search/) — 알고리즘은 거기, 여기는 **표준 API 사용** | B |
| 52 | `<ctype.h>`·`<math.h>`·`<time.h>` 핵심 | 표준 라이브러리 | `isalpha` 계열에 `unsigned char` 로 넘겨야 하는 이유, 부동소수 비교·`NaN` 검사, `time_t`/`struct tm` 사용을 설명할 수 있다 | 04, 20 | — | C |
| 53 | `assert` 와 `static_assert` | 표준 라이브러리 | 런타임 단언과 컴파일 시간 단언을 가려 쓰고, `NDEBUG` 로 사라지는 코드에 부작용을 넣으면 안 되는 이유를 설명할 수 있다 | 41 | — | B |
| 54 | [부호 있는 정수 오버플로](54-signed-integer-overflow/) | 문법 | 부호 있는 오버플로가 미정의이고 부호 없는 것은 모듈러 연산임을 구분하고, 오버플로를 **일으키기 전에** 검사하는 식을 쓸 수 있다 | 03 | — | A |
| 55 | [엄격한 앨리어싱 규칙](55-strict-aliasing-rule/) | 문법 | 어떤 타입으로 같은 메모리를 읽는 것이 허용되는지 말하고, 포인터 캐스트로 읽는 코드를 `memcpy` 로 바꿀 수 있다 | 05, 23 | — | B |
| 56 | [공간 위반 — 배열 밖 접근·널 역참조](56-spatial-violations-out-of-bounds-and-null/) | 문법 | 경계를 넘는 접근이 “죽는 것”이 아니라 **성공할 수 있는 것**임을 설명하고, 오프바이원이 생기는 반복 조건을 찾아낼 수 있다 | 15, 16 | [`../../c-cpp-csharp.md`](../../c-cpp-csharp.md) — *왜 최악인가*는 거기, 여기는 **어떤 코드가 만드나** | A |
| 57 | [시간 위반 — 해제 후 사용·이중 해제·댕글링](57-temporal-violations-use-after-free-and-dangling/) | 문법 | 지역 변수 주소 반환·`free` 후 포인터 사용·이중 해제를 코드에서 찾아내고, 해제 후 `NULL` 대입 관례의 효과와 한계를 판단할 수 있다 | 37, 38 | [`../../c-cpp-csharp.md`](../../c-cpp-csharp.md) — 실패 계급 논증은 거기, 여기는 **코드 패턴** | A |
| 58 | [UB 를 잡는 도구 — 경고 플래그·sanitizer](58-ub-tools-warnings-and-sanitizers/) | 관용구 | `-Wall -Wextra -Wconversion`·`-fsanitize=address,undefined` 를 켜서 위 54~57을 실제로 재현·검출하고, 정적 검사로 잡히지 않는 것을 말할 수 있다 | 54, 55, 56, 57 | — | A |

**주제 수 58** — 문법 41 · 표준 라이브러리 10 · 관용구 7 / 우선 A 31 · B 18 · C 9.

## 기존 주제와 겹치는 것

겹치는 것은 지우지 않고 **축을 좁혀** 남겼다. 원칙은 하나다 — 기존 주제가 *구조·원리*를 다루면, 여기서는 *C 문법으로 그것을 어떻게 쓰고 무엇을 고르는가*만 본다.

| 여기 주제 | 기존 주제 | 어떻게 좁혔나 |
|---|---|---|
| 02·04 타입·부동소수점 | [`foundations/data-representation/`](../../../cs/foundations/data-representation/) | 2진 표현·IEEE 754·엔디언은 기존 것. 여기는 **C 타입 선택과 변환 규칙**만 |
| 11 비트 연산 | [`algorithm/29-bit-manipulation/`](../../../cs/algorithm/29-bit-manipulation/) | 비트 트릭·응용은 기존 것. 여기는 **시프트의 타입·UB 규칙** |
| 14·28 포인터·저장 기간 | [`foundations/memory-management/`](../../../cs/foundations/memory-management/)·[`foundations/variables-and-memory/`](../../../cs/foundations/variables-and-memory/) | 스택 프레임·가상 메모리·힙 구조는 기존 것. 여기는 **“이 값을 어느 저장 기간에 둘까”라는 선택** |
| 16 배열 감쇠 | [`data-structure/01-dynamic-array/`](../../../cs/data-structure/01-dynamic-array/) | 동적 배열 자료구조는 기존 것. 여기는 **감쇠 규칙과 `sizeof` 가 달라지는 자리** |
| 37 `malloc` 계열 | [`data-structure/35-allocator/`](../../../cs/data-structure/35-allocator/) | 할당자 내부(free list·분할·병합)는 기존 것. 여기는 **API 계약·실패 처리·`realloc` 호출 형태** |
| 41·44·45 전처리·헤더·링크 | [`foundations/compiler-pipeline/`](../../../cs/foundations/compiler-pipeline/) | 어휘 분석·AST·링커 일반은 기존 것. 여기는 **C 의 번역 단위 배치와 링크 오류 읽기** |
| 49·51 문자열·정렬/탐색 API | [`algorithm/25-string-matching/`](../../../cs/algorithm/25-string-matching/)·[`algorithm/03-quick-sort/`](../../../cs/algorithm/03-quick-sort/)·[`algorithm/06-binary-search/`](../../../cs/algorithm/06-binary-search/) | 알고리즘 자체는 기존 것. 여기는 **표준 함수의 시그니처·비교자·경계 조건** |
| 56·57 미정의 동작 | [`../../c-cpp-csharp.md`](../../c-cpp-csharp.md) | *왜 이 실패가 정합성 도메인에서 최악인가*라는 논증은 그 노트. 여기는 **어떤 코드가 그것을 만들고 어떻게 잡는가** |

## 뺀 것과 이유

- **언어사·설계 정신·표준 개정 서사** — [`../../c-cpp-csharp.md`](../../c-cpp-csharp.md) 와 `history/` 의 축이다. 여기서 다시 쓰지 않는다.
- **C++ 문법 전부** — `../../cpp/syntax/` 로 간다. 이 목록은 C++ 목록의 **선행**이다(거기서 C 주제 번호를 가리킨다).
- **`<threads.h>`·`<stdatomic.h>`(C11 동시성)** — 선택 기능이고 실무에서는 POSIX 스레드나 상위 언어로 가는 경우가 많다. 동시성 개념 자체는 [`foundations/process-thread/`](../../../cs/foundations/process-thread/) 에 있다. 2단계에서 수요가 확인되면 추가한다.
- **POSIX/시스템 콜(`open`·`fork`·소켓)** — ISO C 가 아니라 POSIX 표준이다. 축이 다르므로 `cs/systems/` 쪽 주제로 둔다.
- **컴파일러 확장(GNU C)** — `__attribute__`·statement expression 등은 이식성 축이 달라 기준 소스(ISO C)로 접지되지 않는다. 필요한 최소한만 58(도구)에서 플래그 수준으로 다룬다.
- **`<complex.h>`·`<fenv.h>`·`<tgmath.h>`·`<locale.h>`·와이드 문자(`<wchar.h>`)** — 면적 대비 인출 빈도가 낮다. 필요해지면 52의 자매 주제로 붙인다.

## 버전 기준

**C17(ISO/IEC 9899:2018) 기준**으로 쓰고, **C23 에서 달라지는 것은 주제 안에서 「C23부터」로 표기**한다.
C17 은 C11 의 결함 수정판이라 새 기능이 없다 — 그래서 “C99부터/C11부터”도 함께 적어야 의미가 산다.

| 표기 | 해당 주제 |
|---|---|
| **C99부터** | 21 지정 초기자 · 26 유연 배열 멤버 · 27 복합 리터럴 · 18 VLA(C99 필수) |
| **C11부터** | 08 `_Alignof`/`alignas` · 40 `_Generic` · 53 `static_assert` · 18 VLA가 선택 기능으로 |
| **C23부터** | 07 `enum` 고정 기반 타입 · 19 `nullptr` · 02 `bool`/`true`/`false` 키워드화 · 34 `f()` 가 `f(void)` 와 같아짐 · 08 `alignas`/`static_assert` 철자 정리 |

C23 항목은 **`gcc 13` 의 `-std=c2x` 에서 지원 여부가 기능마다 다르다.** 3파일을 쓸 때 각 항목을 실제로 컴파일해 보고, 이 머신에서 확인되지 않는 것은 「미확인」으로 적는다.

## 실행 환경

기준 소스: [ISO/IEC 9899 공개 작업 초안 — WG14 프로젝트 문서 목록](https://www.open-std.org/jtc1/sc22/wg14/www/projects)(C17 대응 초안 **N2310**, C23 대응 초안 [**N3220**](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf), 2024-02-22) · [cppreference C 레퍼런스](https://en.cppreference.com/w/c)
실행 검증: **가능** — `gcc 13.3.0`(`-std=c17` 확인, `-std=c2x` 로 C23 일부) · `clang 18.1.3` · `gcc -fsanitize=address,undefined` 동작 확인 · `gdb` 있음. **`valgrind` 없음**(필요 시 설치 제안만 한다).
기준일 2026-09-20.
