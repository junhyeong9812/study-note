# 로드맵의 새 주제 — c 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 54-signed-integer-overflow — 부호 있는 정수 오버플로 (2026-12-23)

### 범위

- 어느 연산이 넘치고 어느 것은 넘침이 아닌가(덧셈 · 뺄셈 · 곱셈 · 부호 바꾸기 · `abs` · `INT_MIN / -1` 과 `% -1` / 승격 뒤의 변환 · 좁히는 변환 · 부호 없는 계산), 더한 뒤에 묻는 검사가 지워지는 것, 넘치기 전에 묻는 식(덧셈 · 뺄셈 · 곱셈 · 나눗셈), 넓은 타입과 캐스트의 자리, `__builtin_*_overflow` 와 C23 `<stdckdint.h>`, 플래그 셋(`-fwrapv` · `-ftrapv` · `-fsanitize=signed-integer-overflow`), 상수식의 경고.
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 정리 글 · 정답 글의 절 골격과 제목의 꼴(`# c/syntax/54 — …`)은 이 갈래의 기존 주제(33 · 53)를 따랐다. 분량은 이 작업의 기준(정리 글 300 ~ 450줄)을 따라 기존 주제(700 ~ 900줄)보다 짧다 — 소스는 정리 글에 필요한 줄만 싣고 전체는 질문 글에 모았다.
- **질문 글은 이 갈래의 `### N.` 머리 꼴이 아니라 `## 질문` 아래 번호 한 줄 꼴(`1. (유형) …`)로 썼다.** 단계 학습의 검사(`study_errors`)와 사이트의 퀴즈가 질문 번호를 이 꼴의 줄에서 읽기 때문이다(`languages/shell` 의 새 주제와 같은 판단). 질문이 가리키는 소스는 `## 이 파일이 싣는 소스` 절에 모았다. 같은 갈래의 뒤 주제(55 ~ 58)도 단계 학습을 쓰려면 이 꼴이어야 한다.
- 영역 목록(`languages/c/syntax/README.md`)에는 54번 줄이 이미 있었다. 줄을 더하지 않고 제목에 폴더 링크만 걸었다(01 ~ 28번 줄의 꼴). 29 ~ 53번 줄에 링크가 없는 것은 건드리지 않았다.
- 별표는 핵심 줄에만 두었다(기존 주제는 거의 모든 줄에 둔다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 오버플로 · overflow · `fwrapv` · `ckd_add` · `__builtin_add_overflow` · `INT_MAX` 를 찾았다.
- `languages/c/syntax/03-integer-promotion-and-usual-arithmetic-conversions` (4) · (5)절이 `INT_MAX + 1` 을 네 최적화 수준과 UBSan 으로, 넘침을 루프 조건에 넣었을 때의 무한 루프, `-fwrapv`, 부호 없는 계산의 정의를 이미 실행으로 보였다. 다시 쓰지 않고 들머리에서 가리켰다. 그 글이 "안 돌려 봤다"고 적은 `-ftrapv` 와 "54번 주제"로 넘긴 사전 검사를 이 글이 맡았다.
- `cs/language/20-undefined-behavior-and-memory-safety` 가 컴파일러의 추론(`x + 1 > x` · 넘침 검사의 삭제)과 `__builtin_add_overflow` · `ckd_add` 의 유무를 실험으로 적었다. 추론의 설명은 그 글을 정본으로 가리키고, 이 글 (3)절은 실행 결과와 기계어 한 블록만 두었다.
- `languages/c/syntax/37-malloc-calloc-realloc-free` 가 부호 없는 곱의 랩어라운드(`malloc(n * 2)`)와 `calloc` 의 검사를 실행으로 보였다. 「어디서 틀리나」 3번에서 가리키기만 했다.
- `languages/c/syntax/35` (4)절 · `51` 의 비교자 `return a - b` 넘침, `languages/c/syntax/11` 의 시프트, `cs/algorithm/06-binary-search` 의 `lo + (hi - lo) / 2` 는 「관련 자료」 · 「더 들어가면」에서 가리켰다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- C23 대응 공개 초안 N3220 — 식 일반의 예외 조건 문단(범위 밖이면 UB) · 타입 절의 부호 없는 계산 문단 · 곱셈 연산자 절의 몫 문단(`a/b` 와 `a%b` 둘 다 UB) · 6.3.1.3 변환(구현 정의) · `abs` · 7.20 `<stdckdint.h>`(설명 · 반환값 · 예) · 용어 3.28 wraparound · 정수 표현 절의 NOTE(2의 보수) · `calloc` 의 반환 문단. <https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf>
- GCC 13.3 문서 — Integer Overflow Builtins(무한 정밀도 · 반환값 · 셋째 인자의 타입) · Code Gen Options(`-fwrapv` · `-ftrapv` · `-fwrapv-pointer`) · Instrumentation Options(`-fsanitize=signed-integer-overflow` 가 보는 연산 · `SCHAR_MAX` 예) · Integers implementation(부호 있는 타입으로의 변환은 2^N 으로 나눈 나머지 · 신호 없음). <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/>
- GCC 14 Release Series — Changes(C23 항목의 `<stdckdint.h>`). <https://gcc.gnu.org/gcc-14/changes.html>
- Clang 18.1 문서 — UndefinedBehaviorSanitizer(`signed-integer-overflow` · `unsigned-integer-overflow` 의 "not undefined behavior, but it is often unintentional" · `-fsanitize=integer` 묶음). <https://releases.llvm.org/18.1.0/tools/clang/docs/UndefinedBehaviorSanitizer.html>
- 받아 두었으나 글의 근거로 쓰지 않은 것: Clang 의 지금 판 UBSan 문서(18.1 과 문장이 달라 18.1 것을 썼다) · GCC 13.3 Optimize Options.

### 돌린 실험과 돌리지 못한 것

- 환경: gcc 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang 18.1.3 · glibc 2.39 · x86-64 리눅스 · `LC_ALL=C` · `ulimit -c 0` · 기본 `-std=c17 -Wall -Wextra -pedantic`.
- 돌린 것: 여덟 식의 UBSan 보고(`s54a`) · `INT_MIN / -1` 과 `% -1` 의 격자(두 컴파일러 × 플래그 넷, `s54b`) · 사전 검사 함수의 표(`s54c`)와 `__builtin_*_overflow` 대조(경계값 289 쌍 + 난수 2천만 쌍, 어긋남 0) · 더한 뒤의 검사(`s54d` — 출력과 `objdump`) · 캐스트의 자리(`s54e`) · 내장 함수 일곱 줄(`s54f`) · `<stdckdint.h>`(`s54g` — gcc 는 에러, clang 은 출력) · 플래그 격자(두 컴파일러 × 일곱, `s54h`) · 상수식 경고(`s54i`) · 단계 학습의 바꾼 질문에 적은 답 넷(`short` 곱 · `unsigned` 합 · `signed char` 증가).
- 출력에서 바꾼 것: (2)의 격자에서 실행마다 달라지는 두 칸을 `(실행마다 다른 값)` 으로 적은 것 하나. 두 격자는 스크립트가 칸마다 빌드하고 돌려 만든 요약이다.
- 돌리지 않은 것: gcc 14 이상의 `<stdckdint.h>` · `long` / `long long` 용 사전 검사 · `-fwrapv-pointer` · 32비트 대상 · 정리 글 「문법 — 형태」 절의 조각 셋(형태만 보이는 글이라 따로 컴파일하지 않았고 글에 그렇게 적었다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/c/syntax/03-integer-promotion-and-usual-arithmetic-conversions/2-summary.md` (4)절 끝의 "근본 해법은 넘치기 전에 검사하는 것이다(목록의 54번 주제)" 와 「더 들어가면」의 "(목록의 54번 주제)" 두 자리 — `[54번 형제](../54-signed-integer-overflow/)` 로 링크를 건다.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` 의 "넘침 검사는 연산 전에: `__builtin_add_overflow`(GCC·Clang), C23 `ckd_add`" 줄 — "식을 쓰는 법은 `languages/c/syntax/54-signed-integer-overflow`".
- `languages/c/syntax/35-function-pointers-and-callback-tables/2-summary.md` (4)절(`return a - b` 가 넘친다) — 뺄셈의 사전 검사는 54번.
- `languages/c/syntax/37-malloc-calloc-realloc-free/2-summary.md` 의 "곱하기 전에 `n > SIZE_MAX / size` 를 검사한다" 줄 — 부호 있는 쪽의 같은 식은 54번.
- `cs/security/24-memory-safety-exploits` 의 「관련 주제·근거」 — 정수 넘침이 길이 계산을 틀리게 만드는 코드 쪽 바탕으로 54번.

### 확인하지 못한 것

- "gcc 14 부터 `<stdckdint.h>` 가 있다" 는 GCC 14 변경 목록의 문장으로만 확인했다. gcc 14 를 돌려 보지 않았다.
- 정리 글 (3)절에서 gcc `-O2` 는 떼어 놓은 `after` 함수에는 비교를 남기고 `main` 에 넣은 사본에서 답이 달라졌다(출력은 clang 과 같다). 글에는 clang 의 기계어만 실었고 gcc 쪽은 비교가 남았다는 사실만 한 문장으로 적었다.
- `-fwrapv` 와 UBSan 을 함께 주면 보고가 사라지는 것은 이 판 두 컴파일러의 관찰이다. Clang 의 지금 판 문서는 "`-fwrapv` 가 켜져 있어도 검사를 넣는다"고 적는다 — 판이 오르면 clang 쪽 칸이 달라질 수 있다.
- gcc `-O2 -fwrapv` 에서 `INT_MIN / -1` 이 -2147483648 로 나온 것은 관찰이다. GCC 문서는 `-fwrapv` 를 덧셈 · 뺄셈 · 곱셈에 대해서만 적는다.
- "부호 있는 넘침이 C89 부터 UB" 같은 옛 판의 사실은 원문을 열지 않아 글에 적지 않았다(N3220 기준으로만 적었다).
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재는 따로 대조했다. 검사기를 이 폴더에 직접 걸면 `cs/` 전용 규칙(7절 골격 · 제목의 경로)에서만 걸린다 — 이 갈래의 기존 주제와 같다.

### 출처 대조 (2026-12-23)

정리 글의 불릿 59 · 표의 줄 24 · 출력 블록 11(합 94 항목)을 새로 받은 원문(N3220 · GCC 13.3 문서 넷 · GCC 14 변경 목록 · Clang 18.1 문서 · 리눅스 커널 최상위 `Makefile`)과 다시 돌린 실험(`s54a` ~ `s54i` 전부, 사전 검사 대조는 따로 짠 하네스로 연산 15000867 번에 어긋남 0)에 맞춰 보았다. 영문 인용과 실험 출력은 글과 같았다. 고친 것은 아홉이다 — 정리 글 다섯(경고가 "두 피연산자가 다 상수일 때뿐"이라는 단정은 03번 글의 루프 경고가 반례라 좁힘 · gcc `-O2` 의 `after` 에는 비교가 남는다는 사실을 더함 · "C 만 약속 없음"이라는 단정을 지우고 `cs/architecture/02-integer-overflow-and-truncation` 의 언어별 비교표를 가리킴 · 15번 글이 `p + huge` 를 이 편으로 넘겼는데 거꾸로 15번 쪽 일이라고 적은 것을 빈 자리로 바로잡음 · 조사 하나), 정답 글 하나(1번의 분류가 "어느 C 구현에서도 같다"는 말을 타입의 폭이 같은 구현으로 좁힘), 단계 학습 셋(모든 CPU 가 넘침을 안다는 말을 x86-64 로 좁힘 · Q1 셋째 힌트와 Q10 둘째 힌트가 남은 걸음을 미리 준 것을 지움). 「문법 — 형태」의 조각 셋은 clang 18.1 `-std=c2x` 로 컴파일되는 것까지 확인했다. 남은 약한 곳: 포인터 산술의 넘침(`p + huge`)은 15번과 이 편 어느 쪽도 다루지 않는다. gcc 14 이상의 `<stdckdint.h>` 는 여전히 변경 목록의 문장뿐이고, UB 의 관찰값은 이 판에서만 맞다. `cs/architecture/02` 도 지워지는 검사(`x + 1 < x`)와 언어별 비교를 다뤄 앞의 "이미 있어 뺀 것" 목록에 드는 글이다 — 서로 어긋나는 말은 없었다.

## 55-strict-aliasing-rule — 엄격한 앨리어싱 규칙 (2026-12-23)

### 범위

- 접근이 허용되는 lvalue 타입의 목록(타입 여섯 × 빌드 여섯의 격자), 문자 타입 예외의 방향, 유효 타입(선언된 객체 / `malloc` 덩어리 / `memcpy` 가 옮기는 타입), 태그가 다른 구조체와 union 멤버의 주소, 컴파일러가 얻는 것(루프 안의 읽기가 남는 함수와 사라지는 함수), 규칙 안에서 쓰는 길(`memcpy` · union · `__may_alias__` · `-fno-strict-aliasing`), 도구(`-Wstrict-aliasing` 의 세 수준 · UBSan 과 ASan 의 침묵 · TypeSanitizer).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(440줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 54번과 같은 꼴을 따랐다(제목 `# c/syntax/55 — …` · `## 질문` 아래 번호 한 줄 · 정리 글 300 ~ 450줄 · 별표는 핵심 줄에만).
- 영역 목록(`languages/c/syntax/README.md`)에는 55번 줄이 이미 있었다. 줄을 더하지 않고 제목에 폴더 링크만 걸었다.
- 목록의 선수 칸은 「05, 23」이다. 작업 목록이 적은 선수(03 · 15 · 33 · 37)와 다르다 — 글은 05 · 23 을 선행으로 적고 33 · 37 은 관련 자료로 가리켰다. 03 · 15 는 이 편의 내용과 닿는 데가 없어 가리키지 않았다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 앨리어싱 · aliasing · `strict` · 유효 타입 · effective type 을 찾았다. `cs/` 와 `playground/` 에는 이 규칙을 다룬 글이 없었다(`cs/language/20` 은 `-fno-strict-overflow` 만 적는다).
- `languages/c/syntax/05-explicit-casts-and-pointer-conversions` (5)절이 `int` ↔ `float` 위반을 다섯 최적화 수준 × 두 플래그로, `-O2` 기계어의 한 줄 차이, `-Wstrict-aliasing` 수준별 건수, UBSan · ASan 의 침묵, `memcpy` 와 캐스트의 같은 기계어를 이미 실행으로 보였다. 그 한 건의 수준별 실행은 다시 싣지 않았다. 이 편은 타입을 여섯으로 넓힌 격자와 목록의 문장을 맡았다.
- `languages/c/syntax/23-union-and-the-boundary-of-type-punning` 이 union 을 거친 펀닝(C 는 허용 · C++ 는 아님)과 `unsigned` ↔ `float` 위반 열 벌을 실행으로 보였다. union 을 거친 읽기는 가리키기만 하고, 「멤버의 주소를 떼어 넘기면」 한 칸만 더했다.
- `languages/c/syntax/33-restrict-and-the-aliasing-contract` 가 타입이 같은 포인터의 로드 수를 `restrict` 로 보였다. 이 편 (5)절은 타입이 **다를** 때의 로드만 본다.
- 05 · 23 이 「55번이 정본」이라고 넘긴 것(규칙 자체)이 이 글의 본체다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- C23 대응 공개 초안 N3220 — 6.5.1 의 유효 타입 문단과 허용 목록 문단 · 각주 둘(할당받은 객체 · 목록의 뜻) · 타입 절의 「nevertheless distinct types」 · 문자 타입의 정의 · 호환 타입 절(같은 태그) · 적합성 절의 「shall」 문장 · 구조체와 union 멤버 절의 공통 앞부분 문단과 「type punning」 각주 · typedef 가 새 타입을 만들지 않는다는 문장. <https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf>
- GCC 13.3 문서 — Optimize Options(`-fstrict-aliasing` 의 요약 · union 예 셋 · 켜지는 수준 · `-fipa-strict-aliasing`) · Warning Options(`-Wstrict-aliasing` 과 수준 1 ~ 3) · Common Type Attributes(`may_alias`) · Structures, Unions 구현 정의 절. <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/>
- Clang 18.1 — User's Manual 의 「Strict Aliasing」 절(clang 은 모든 최적화 수준에서 기본으로 켜고 clang-cl 은 끈다). <https://releases.llvm.org/18.1.0/tools/clang/docs/UsersManual.html>
- Clang 20.1 — Release Notes 의 Sanitizers 항목(「Introduced an experimental Type Sanitizer」) · TypeSanitizer 문서(쓰는 법 · 예의 출력 · 실험 단계라는 문장). <https://releases.llvm.org/20.1.0/tools/clang/docs/>
- 리눅스 커널 최상위 `Makefile`(master) — `KBUILD_CFLAGS += -fno-strict-aliasing` 줄. <https://github.com/torvalds/linux/blob/master/Makefile>
- 받아 두었으나 글의 근거로 쓰지 않은 것: Clang 의 지금 판 TypeSanitizer 문서(20.1 것과 문장이 달라 20.1 것을 썼다) · Clang 19.1 릴리스 노트(TypeSanitizer 가 없다는 것만 봤다).

### 돌린 실험과 돌리지 못한 것

- 환경: gcc 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang 18.1.3 · glibc 2.39 · x86-64 리눅스 · `LC_ALL=C` · 기본 `-std=c17 -Wall -Wextra -pedantic`.
- 돌린 것: 타입 여섯 × 빌드 여섯(`s55a`) · 바이트 버퍼의 두 방향과 `memcpy` 의 기계어(`s55b` — 네 빌드와 sanitizer 네 빌드) · 할당받은 덩어리의 유효 타입(`s55c`) · 태그가 다른 구조체와 union 멤버의 주소(`s55e`) · 루프 셋의 기계어(`s55d` — gcc `-O2` 와 `-fno-strict-aliasing`, clang 은 `memset` 의 유무만) · `__may_alias__` 와 `memcpy`(`s55f`) · 경고 수(`s55g` — 두 컴파일러 × 두 최적화 수준 × 세 수준, `s55a` 의 수준 2) · `s55a` 의 `-O2 -fsanitize=undefined,address`. 모든 프로그램을 두 번 돌려 같았다.
- 출력에서 바꾼 것: 격자 다섯은 빌드마다의 출력을 한 표로 모은 요약이다(값은 그대로 · 글에 그렇게 적었다).
- 돌리지 않은 것: TypeSanitizer(clang 18.1.3 이 `-fsanitize=type` 을 거절한다 — 문서의 예를 인용하고 그렇게 적었다) · 정리 글 「문법 — 형태」의 조각 넷 · 질문 10번의 `packet_length` · 「루프 조건의 값을 지역 변수에 받아 두기」의 효과 · 시간 측정 · 32비트 대상 · 단계 학습 「바꾼 질문」의 답(규칙으로만 적었다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/c/syntax/05-explicit-casts-and-pointer-conversions/2-summary.md` — (5)절 끝 용어 풀이의 「정본은 목록의 **55번 주제**」 · 「관련 자료」의 「목록의 **55번 주제** (엄격한 앨리어싱 규칙)」 · 「실행 환경」 경계 문장의 세 자리에 `[55번 형제](../55-strict-aliasing-rule/)` 링크.
- `languages/c/syntax/23-union-and-the-boundary-of-type-punning/2-summary.md` — (4)절의 「정본은 목록의 **55번 주제**」 · 「관련 자료」 · 「실행 환경」 경계 문장의 세 자리에 같은 링크.
- `languages/c/syntax/33-restrict-and-the-aliasing-contract/2-summary.md` 의 「관련 자료」 — 타입이 다를 때의 가정은 55번.
- `languages/c/syntax/50-string-h-memory-functions-memcpy-memmove-memset-memcmp/2-summary.md` 의 「관련 자료」 — `memcpy` 가 다른 타입으로 읽는 표준의 길인 까닭은 55번.
- `languages/cpp/syntax/03-four-cast-operators/2-summary.md` 의 `reinterpret_cast` 자리 — C 쪽 규칙의 목록은 `languages/c/syntax/55-strict-aliasing-rule`.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` 의 리눅스 커널 플래그 줄 — 같은 `Makefile` 의 `-fno-strict-aliasing` 과 그 규칙은 55번.

### 확인하지 못한 것

- union 의 「공통 앞부분」 문단과 `two_tags(&u.m, &u.s)` 가 `-O2` 에서 1 을 낸 것 사이 — 표준의 문장으로 이 호출이 허용되는지는 가르지 못했다. 글에는 관찰과 GCC 문서의 문장만 적고 「더 들어가면」에 남겼다.
- Clang 문서는 이 가정이 모든 최적화 수준에서 기본으로 켜져 있다고 적는데, 이 판의 clang `-O0` 은 다시 읽은 값을 냈다. 가정을 쓸 최적화가 `-O0` 에서 돌지 않아서인지는 확인하지 않았다(`-O0` 과 `-O2` 만 돌렸고 `-O1` 은 23번 글이 돌렸다).
- `uint8_t` 가 문자 타입이라는 것은 이 판 glibc 의 전처리 결과(`unsigned char` 의 typedef)로만 확인했다.
- 옛 판(C99 · C11 · C17)의 문장과 C23 의 차이는 원문을 열지 않아 적지 않았다. 「같은 태그면 호환」 조건의 문장은 N3220 의 것이다.
- 리눅스 커널 `Makefile` 은 master 의 그날 판을 받았다. 줄 번호는 적지 않았다.
- `-Wstrict-aliasing=2` 가 `struct box` 줄에 낸 `might break` 를 「거짓 경고」라고 적은 것은 목록의 집합체 항목에 비춘 이 글의 판정이다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 절 이름 8개가 정리 글의 제목과 글자까지 같은지 · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 질문 글의 꼴 검사(`check_question_form.py` PASS) · 질문 글의 소스 일곱이 돌린 파일과 같은지를 따로 대조했다.

### 출처 대조 (2026-12-23)

정리 글의 불릿 56 · 핵심 문장과 물음 9 · 표의 줄 25 · 출력 블록 9(합 99 항목)를 새로 받은 원문(N3220 · GCC 13.3 문서 셋 · Clang 18.1 사용자 설명서와 진단 목록 · Clang 20.1 릴리스 노트와 TypeSanitizer 문서 · 리눅스 커널 최상위 `Makefile`)과 다시 돌린 실험(`s55a` ~ `s55g` 전부)에 맞춰 보았다. 영문 인용과 실험의 값 · 경고 수 · 기계어는 글과 같았다. 고친 것은 열넷이다. 정리 글 여덟 — 금지되는 읽기를 「저장한 타입과 다른 타입」이라고 넓게 적은 것을 목록 밖의 타입으로 좁힘 · GCC 문서가 수준 3 도 여러 문장에 걸친 꼴을 본다고 적는 것과 이 판의 관찰을 갈라 적음 · `unsigned char *` 를 캐스트하는 꼴은 수준 1 에서도 0건이라는 것을 더함 · clang 의 0건은 그 플래그가 clang 에서 아무 효과가 없기 때문이라는 문서의 문장을 더함 · 「표준」 줄의 근거에 타입 절과 호환 타입 절을 더함 · 정렬 위반을 가리킨 05번의 절 번호((3) → (4)) · 지역 변수에 받아 두는 루프와 「문법 — 형태」의 규칙 안 조각 셋을 돌린 결과로 바꿈 · 공통 앞부분에서 23번 (5)절을 가리킴. 질문 글 하나(7번의 「나머지 둘은 무엇에 기대고 있나」는 `plain` 에 답이 없는 물음이라 바꿈), 정답 글 셋(8번의 clang · 10번의 경고 설명이 이 코드의 꼴에서는 틀렸던 것 · 10번의 최적화 수준을 gcc 로 좁힘), 단계 학습 둘(Q5 셋째 힌트가 남은 걸음의 답을 수로 알려 준 것 · Q10 의 요소). 앞의 「돌리지 않은 것」 가운데 지역 변수의 효과와 형태 조각 셋, `packet_length` 의 경고 수(gcc `-O2` 세 수준 모두 0건)는 이 대조에서 돌렸다. 남은 약한 곳: TypeSanitizer 는 문서의 예뿐이고, union 의 공통 앞부분 문단과 멤버 주소로 한 접근의 관계는 여전히 가르지 못했다. 목록 문장의 「underlying type」(열거형에 걸리는 부분)은 글에서 풀지 않았다. 「목록의 55번 주제」라고 적어 링크를 걸 수 있는 기존 글이 앞의 목록 밖에도 있다 — `languages/c/syntax` 의 14 · 19 · 22 · 24 · 31번 정리 글.

## 56-spatial-violations-out-of-bounds-and-null — 공간 위반 — 범위 밖 접근과 널 역참조 (2026-12-23)

### 범위

- 범위 밖 읽기가 죽는 경계(정적 배열 · 힙 · 스택에서 인덱스를 바꿔 가며 — 페이지 단위), 범위 밖 쓰기가 남기는 것(구조체 안의 이웃 멤버 · 힙 덩어리의 크기 칸 · 스택 보호 — 쓴 줄과 멈춘 줄), 오프바이원을 만드는 반복 조건 넷(`<=` · 널 문자 한 칸 · 부호 없는 `>= 0` · 빈 배열의 `count - 1`), 범위 밖 접근이 없다는 컴파일러의 가정(항상 참이 된 검색), 널 역참조의 실패 계급(닿는 주소는 0 + 오프셋 · `SIGSEGV` · `mmap_min_addr` · 처리기에서 돌아오면 UB · 널 + 큰 인덱스가 값을 돌려주는 것), 경계를 지키는 꼴(양쪽 검사 · `size_t` 로 받기 · `i-- > 0` · 1 에서 시작하는 이웃 비교), 도구가 놓치는 것(경고 · UBSan `bounds` · ASan 의 레드존).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(434줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 54 · 55번과 같은 꼴을 따랐다(제목 `# c/syntax/56 — …` · `## 질문` 아래 번호 한 줄 · 정리 글 300 ~ 450줄 · 별표는 핵심 줄에만).
- 영역 목록(`languages/c/syntax/README.md`)에는 56번 줄이 이미 있었다. 줄을 더하지 않고 제목에 폴더 링크만 걸었다. 폴더 이름과 글의 제목은 작업 목록의 것(「범위 밖과 null」)을, 목록 줄의 제목(「배열 밖 접근·널 역참조」)은 있던 그대로 두었다.
- 목록의 선수 칸은 「15, 16」이다. 작업 목록이 적은 선수(03 · 15 · 33 · 37)와 다르다 — 글은 15 · 16 을 선행으로 적고 03 · 37 은 본문과 관련 자료에서 가리켰다. 33 은 이 편과 닿는 데가 없어 가리키지 않았다.
- 실패 계급의 무게(왜 정합성 도메인에서 최악인가)는 목록의 「겹침」 칸대로 `languages/c-cpp-csharp.md` 에 두고 관련 자료에서 가리키기만 했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 「56번」 · 끝 한 칸 뒤 · 오프바이원 · 널 역참조 · `delete-null-pointer` · `fsanitize=address` 를 찾았다. 이 편을 「정본」으로 가리키며 넘긴 글이 `languages/c/syntax` 에 아홉 편 있었다(01 · 15 · 16 · 17 · 18 · 19 · 20 · 26 · 37).
- `15-pointer-arithmetic-and-indexing` (3) · (5)절 — 끝 한 칸 뒤가 합법이라는 것, `*end` 를 읽은 실행과 ASan · UBSan 의 보고 전문, 배열 밖 포인터를 만드는 것부터 UB 라는 것. 다시 싣지 않고 들머리와 (1)절에서 가리켰다. 그 글이 넘긴 「왜 죽지 않을 수 있나」를 (1)절이 맡았다.
- `19-void-pointer-null-pointer-and-null` (9)절 — 상수 널의 역참조를 두 컴파일러 × 세 최적화 수준으로, clang 이 읽기를 지운 어셈블리, UBSan · ASan 의 보고. 다시 돌리지 않았다. 그 글이 넘긴 「왜 죽었나 · 영 페이지 · 신호 · 복구 가능성」을 (5)절이 맡았고, 널을 실행 중에 정해지게 써서 컴파일러의 삭제와 겹치지 않게 했다.
- `cs/language/20-undefined-behavior-and-memory-safety` — 메모리 안전의 네 축, 널 검사의 삭제(`-fdelete-null-pointer-checks` · 리눅스 커널의 플래그), 등호 끝 검사(Cloudbleed 모양)와 풀 안의 넘침을 ASan 이 못 본 실험, 부록 L. 추론의 설명과 포인터 끝 검사는 그 글을 정본으로 가리켰다. 이 편 (4)절은 그 글에 없는 것(범위 밖 **읽기** 가 루프를 접게 하는 예)만 실었다.
- `cs/security/24-memory-safety-exploits` — 스택 넘침과 감시 값 · ASLR · NX · Heartbleed 모양. (2)절의 스택 줄은 한 줄만 두고 가리켰다.
- `49-string-functions-and-pitfalls` (1) ~ (3)절 — 문자열 함수의 경계 격자와 gcc `-O2` 가 멈추는 까닭. (3)절의 `b` 에서 가리키기만 했다.
- `16` (길이를 잃는 까닭) · `37` (곱이 넘친 `malloc`) · `26` (끝의 배열) · `20` (널 없는 배열) 은 관련 자료와 「더 들어가면」에서 가리켰다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- C23 대응 공개 초안 N3220 — 6.5.7 의 포인터 덧셈 문단(같은 배열 · 끝 한 칸 뒤 · 역참조 금지) · 단항 `*` 문단과 「invalid values」 각주 · 용어 3.5.3(UB 의 정의와 주석 1) · 부록 J.2 의 범위 밖 첨자 항목 · 6.3.2.3 의 널 포인터 문단 · 7.14.1.1 의 처리기 반환 문장. <https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf>
- GCC 13.3 문서 — Optimize Options(`-faggressive-loop-optimizations` 의 가정과 「enabled by default」 · `-fdelete-null-pointer-checks`) · Warning Options(`-Warray-bounds` 와 수준 · `-Waggressive-loop-optimizations`) · Instrumentation Options(`-fstack-protector` 계열 · `-fsanitize=bounds` · `bounds-strict`). <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/>
- Clang 18.1 — UndefinedBehaviorSanitizer(`-fsanitize=bounds` 의 「statically determined」) · AddressSanitizer(잡는 것의 목록). <https://releases.llvm.org/18.1.0/tools/clang/docs/>
- AddressSanitizer 의 알고리즘 설명(google/sanitizers 위키 — red zone 을 접근 금지로 표시 · 접근 앞의 검사 · 스택의 red zone 예). <https://github.com/google/sanitizers/wiki/AddressSanitizerAlgorithm>
- glibc 2.39 `malloc/malloc.c`(태그 `glibc-2.39`) — 할당된 덩어리의 배치 주석 · `#define PREV_INUSE 0x1` · 「double free or corruption (out)」을 찍는 검사의 조건. <https://sourceware.org/git/?p=glibc.git;a=blob;f=malloc/malloc.c;hb=glibc-2.39>
- 리눅스 커널 문서 `Documentation/admin-guide/sysctl/vm.rst`(master) 의 `mmap_min_addr` 절 · 최상위 `Makefile` 의 `-fno-delete-null-pointer-checks` 줄(글에는 쓰지 않았다 — `cs/language/20` 이 이미 적는다). <https://docs.kernel.org/admin-guide/sysctl/vm.html>
- `signal(7)`(man7.org) — `SIGSEGV` 의 번호와 기본 동작(Core) · 하드웨어 예외로 오는 신호. <https://man7.org/linux/man-pages/man7/signal.7.html>
- POSIX.1-2024 「Signal Concepts」 — `kill()` 류로 만들어진 것이 아닌 `SIGSEGV` 의 처리기에서 정상적으로 돌아온 뒤의 동작은 정의되지 않는다는 문장. <https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap02.html>
- Bash 설명서 — 신호 N 으로 끝난 명령의 종료 상태 128+N. <https://www.gnu.org/software/bash/manual/bash.html>

### 돌린 실험과 돌리지 못한 것

- 환경: gcc 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang 18.1.3 · glibc 2.39 · x86-64 리눅스(커널 7.0) · 페이지 4096바이트 · `mmap_min_addr` 65536 · `LC_ALL=C` · 기본 `-std=c17 -Wall -Wextra -pedantic`.
- 돌린 것: 자리 셋 × 인덱스(`s56a` — gcc `-O0` · `-O2` · clang `-O0`, 죽기 시작하는 인덱스를 `nm` 의 주소와 `/proc/self/maps` 로 셈과 맞춤) · 넘겨 쓴 바이트 수(`s56b` — 네 빌드) · 반복 조건 넷(`s56c` — 네 빌드와 경고의 수) · 항상 참이 된 검색(`s56d` — 여섯 빌드 · `objdump` · `-fno-aggressive-loop-optimizations`) · 널(`s56e` — 네 빌드, 처리기 유무, `mmap` 둘) · 검사 함수 셋과 두 루프(`s56f` — 네 빌드) · 도구 격자(앞의 파일들을 gcc 의 UBSan · ASan 빌드로) · 질문 10번의 함수(`s56h` — 일반 · ASan · UBSan)와 고친 판(ASan + UBSan). 표의 칸마다 두 번 이상 돌렸다.
- 출력에서 바꾼 것: 표는 인자마다의 출력과 종료 코드를 한 줄씩 모은 요약이다. 실행마다 달라지는 값은 `(실행마다 다른 값)` 으로 적었다. sanitizer 의 보고는 종류를 말하는 낱말만 옮겼다(주소 · 스택 추적은 싣지 않았다).
- 돌리지 않은 것: `SIGSEGV` 처리기에서 실제로 돌아오는 것 · `sessions` 가 널일 때의 `rename_session` · Valgrind(이 PC 에 없다) · `-fsanitize=bounds-strict` · `-fstrict-flex-arrays` · 32비트 대상 · 다른 할당기 · 주소 0 이 매핑된 환경 · 단계 학습 「바꾼 질문」의 답(셈과 규칙으로만 적었다) · 정리 글 「문법 — 형태」의 조각.
- clang 의 ASan 빌드는 이 PC 에서 보고를 찍다가 멈췄다(10초에 끊음). `ASAN_OPTIONS=symbolize=0` 으로 돌려 gcc 와 같은 칸에서 잡고 놓치는 것만 확인했고 글에 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다. 모두 「목록의 **56번 주제**」라고 글자로만 적힌 자리에 `[56번 형제](../56-spatial-violations-out-of-bounds-and-null/)` 링크를 거는 것이다.

- `languages/c/syntax/15-pointer-arithmetic-and-indexing/2-summary.md` — (3)절 그림 해설의 「경계 밖 접근이 성공할 수 있다는 것은 목록의 56번 주제가 정본」 · 「관련 자료」 · 「실행 환경」 경계 문장의 세 자리.
- `languages/c/syntax/19-void-pointer-null-pointer-and-null/2-summary.md` — (9)절 끝 · 「관련 자료」 · 「실행 환경」의 세 자리, `3-answer.md` 의 두 자리.
- `languages/c/syntax/20-null-terminated-strings-and-string-literals/2-summary.md` 의 「관련 자료」와 「실행 환경」, `3-answer.md` 의 경계 표.
- `languages/c/syntax/16-…` · `17-…` · `18-…` · `26-…` · `37-…` 의 `2-summary.md` 「관련 자료」(17 · 26 은 「실행 환경」과 정답 글에도), `01-declaration-syntax-and-reading/2-summary.md` 의 층 표.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` 의 「메모리 안전의 네 축」 절 — 공간 축을 코드로 보는 자리는 `languages/c/syntax/56-spatial-violations-out-of-bounds-and-null`.
- `cs/security/24-memory-safety-exploits/2-summary.md` 의 「관련 주제·근거」 — 넘겨 쓴 바이트가 떨어지는 자리와 증상이 나는 줄은 56번.
- `languages/c/syntax/README.md` 의 56번 줄 선수 칸(「15, 16」)은 그대로 두었다.

### 확인하지 못한 것

- (2) · (3)절에서 빌드마다 결과가 갈린 까닭(gcc `-O2` 의 `on_heap 33` 이 조용한 것 · clang `-O2` 의 `c` 가 출력 없이 0 으로 끝난 것 · clang `-O0` 의 `on_stack 25` 가 139 인 것)은 기계어를 보지 않아 가르지 못했다. 글에는 관찰만 적었다.
- (4)절의 「컴파일러가 이렇게 읽었다」는 GCC 문서의 가정 문장과 `-fno-aggressive-loop-optimizations` 로 값이 돌아온 것에 기댄 설명이다. clang 쪽은 같은 출력만 확인했고 어느 최적화가 한 일인지는 보지 않았다.
- (7)절에서 힙의 `[5000]` 을 ASan 이 잡은 것과 정적 · 스택의 `[100]` 을 놓친 것은 이 판의 관찰이다. 레드존의 폭은 문서에서 확인하지 않았다.
- 스택에서 범위 밖을 읽은 칸(1019 · 1020)은 이 PC 의 환경 변수 크기에 따라 달라질 수 있다. 여섯 번씩 돌려 모두 종료 코드 0 이었다.
- 「스택 보호가 플래그 없이 켜져 있다」는 이 판 gcc(Ubuntu)의 `gcc -Q --help=common` 출력으로만 확인했다.
- 커널 문서의 `mmap_min_addr` 기본값 0 은 문서의 문장이고, 이 PC 의 65536 은 `/proc/sys/vm/mmap_min_addr` 을 읽은 값이다. 배포판이 그 값을 정하는 자리는 보지 않았다.
- 옛 판(C99 · C11 · C17)의 문장과 조항 번호는 원문을 열지 않아 적지 않았다. 6.5.7 · 6.3.2.3 · 7.14.1.1 은 N3220 의 번호다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 절 이름 8개가 정리 글의 제목과 글자까지 같은지 · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 질문 글의 꼴 검사(`check_question_form.py` PASS) · 질문 글과 정리 글의 소스 줄이 돌린 파일에 있는지 · 영문 인용이 받은 원문에 글자 그대로 있는지를 따로 대조했다.

### 출처 대조 (2026-12-23)

정리 글의 사실을 새로 받은 원문(N3220 · GCC 13.3 문서 셋 · Clang 18.1 UBSan 문서 · AddressSanitizer 알고리즘 설명 · glibc 2.39 `malloc.c` · 커널 `vm` 문서 · `signal(7)` · POSIX.1-2024 · Bash 설명서)과 다시 돌린 실험(`s56a` ~ `s56h` — 네 빌드와 UBSan · ASan 의 세 최적화 수준)에 맞춰 보았다. 대조한 항목은 약 95(불릿 · 표의 줄 · 출력 블록 · 인용)다. 영문 인용과 표의 값 · 종료 코드 · 경고 수 · 기계어는 글과 같았다. glibc 소스는 소스웨어의 페이지가 원문을 주지 않아 GitHub 미러의 태그 `glibc-2.39` 로 받았다. 고친 것: 「UBSan 은 크기가 보이는 첨자만 본다」는 `-O0` 에서만 맞았다 — gcc `-O1` · `-O2` 에서는 `object-size` 검사가 포인터를 거친 읽기 넷도 보고해, 정리 글 · 정답 8번 · 단계 학습 Q8 을 그 조건으로 좁히고 결과를 더했다. 제목의 「대개 성공한다」를 「성공할 수 있다」로, 죽은 줄 · 표준의 문장 수 · 처리기가 할 수 있는 일을 단정한 문장들을 실험과 출처가 받치는 만큼으로 좁혔다. 질문 글에 없는 소스를 있다고 적은 곳은 `on_stack` 을 정리 글에 싣고 안내를 고쳤다. `on_heap 25` 가 크기 칸을 0x21 에서 0x41 로 바꾼다는 것은 직접 찍어 확인해 「확인하지 못한 것」에서 뺐다. 질문 9번의 표시 조건(답이 ⑦ 을 포함하는데 「넷째까지」로 읽히던 것)을 바꾸고, 답을 미리 말하던 힌트(Q2 · Q3 · Q7 · Q10)를 고쳤다. 남은 약한 곳: 빌드마다 결과가 갈린 까닭은 여전히 기계어로 가르지 않았고, 레드존의 폭과 힙 `[5000]` 이 잡힌 까닭은 관찰뿐이다. 컴파일러가 검색을 접은 과정의 설명은 GCC 문서의 가정과 플래그 하나의 효과에 기댄 해석이다.

## 57-temporal-violations-use-after-free-and-dangling — 시간 위반 — 해제 후 사용과 매달린 포인터 (2026-12-23)

### 범위

- 해제한 포인터로 읽은 것(해제한 바로 뒤 · 같은 크기를 다시 받은 뒤 · 다른 크기를 받은 뒤 — 할당기의 값 · 옛 값 · 다음 주인의 값), 해제한 포인터로 쓴 것(다음 주인의 멤버 · 빈 목록의 `next` — 쓴 줄과 멈춘 줄), 이중 해제의 다섯 차례(glibc 의 캐시 검사와 fastbin 검사가 잡는 것 · 새 주인이 낀 뒤와 A-B-A 가 지나가 한 블록의 주인이 둘이 되는 것), 매달린 포인터를 만드는 꼴 넷(해제한 노드의 `next` · 옮겨진 배열의 옛 원소 · 끝난 함수의 지역 배열 원소 · 두 곳이 든 포인터), 해제된 포인터가 쓰이지 않는다는 컴파일러의 전제(사라진 저장 · 사라진 `malloc` 과 `free`), `free(p); p = NULL;` 관례의 효과 둘과 한계 둘, 도구가 놓치는 것(경고 · `-fanalyzer` · ASan 의 격리 크기 · 지역 객체 검사의 기본값).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(419줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 54 ~ 56번과 같은 꼴을 따랐다(제목 `# c/syntax/57 — …` · `## 질문` 아래 번호 한 줄 · 정리 글 300 ~ 450줄 · 별표는 핵심 줄에만).
- 영역 목록(`languages/c/syntax/README.md`)에는 57번 줄이 이미 있었다. 줄을 더하지 않고 제목에 폴더 링크만 걸었다. 폴더 이름과 글의 제목은 작업 목록의 것(「해제 후 사용과 매달린 포인터」)을, 목록 줄의 제목(「해제 후 사용·이중 해제·댕글링」)은 있던 그대로 두었다. 목록 줄의 목표(지역 변수 주소 반환 · `free` 후 사용 · 이중 해제 · 해제 후 `NULL` 대입 관례의 효과와 한계)를 이 편의 범위로 삼았다.
- 목록의 선수 칸은 「37, 38」이다. 작업 목록이 적은 선수(03 · 15 · 33 · 37)와 다르다 — 글은 37 · 38 을 선행으로 적었다. 03 · 15 · 33 은 이 편과 닿는 데가 없어 가리키지 않았다.
- 형제 글들은 「댕글링」이라고 적는다. 이 편은 작업 목록의 제목대로 「매달린 포인터」를 쓰고 처음 나온 자리에서 둘이 같은 말임을 밝혔다.
- 실패 계급의 무게(왜 정합성 도메인에서 최악인가)는 목록의 「겹침」 칸대로 `languages/c-cpp-csharp.md` 에 두고 관련 자료에서 가리키기만 했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 「57번」 · 해제 후 사용 · 이중 해제 · 댕글링 · `use-after-free` · `double free` 를 찾았다. 이 편을 가리키며 넘긴 글이 `languages/c/syntax` 에 열 편 있었다(13 · 14 · 16 · 20 · 21 · 27 · 28 · 30 · 37 · 38).
- `37-malloc-calloc-realloc-free` (6)절 — `free(NULL)` · 곧바로 두 번 해제한 실행(「double free detected in tcache 2」)과 ASan 의 `double-free` · `heap-use-after-free` 보고 전문 · `-Wuse-after-free` 경고. 다시 싣지 않고 가리켰다. 그 글이 「던지지 않았다」고 적은 것(다른 크기 · 다른 차례의 이중 해제, 보통 빌드에서 읽힌 값)을 (1) · (3)절이 맡았다.
- `28-choosing-among-four-storage-durations` (5)절 — `return &local` 의 여섯 빌드, gcc 가 널을 돌려주는 기계어, 경고 둘. 다시 돌리지 않았다. (4)절은 그 글에 없는 꼴(지역 배열의 **원소**를 가리키는 포인터를 돌려줘 gcc `-O0` 의 경고가 없는 것 · 다른 호출 뒤에 값이 바뀌는 것)만 실었다.
- `27-compound-literals` (3)절 — 블록 밖에서 읽은 복합 리터럴. (4)절에서 가리키기만 했다.
- `cs/language/09-memory-management-models` 실험 3 — 해제한 뒤 같은 크기를 받아 낡은 포인터로 다음 주인의 데이터를 읽은 실행과 ASan 의 보고, 격리 크기의 기본값. (1)절의 `r` 줄이 같은 관찰이라 그 글을 먼저 보였다고 적고, 때를 셋으로 나눈 것과 해제한 바로 뒤의 16바이트를 더했다.
- `cs/os/11-heap-allocation` — 덩어리와 빈 목록, tcache · fastbin 의 자리와 상수, 장애 시나리오의 이중 해제와 해제 후 사용. 할당기의 구조는 설명하지 않고 가리켰다.
- `cs/language/20-undefined-behavior-and-memory-safety`(네 축 · 컴파일러의 추론) · `cs/security/24-memory-safety-exploits`(해제 후 사용을 공격으로 쓰는 쪽) · `38-expressing-ownership-conventions-in-code`(누가 해제하나) · `13-goto-cleanup-idiom`(정리 경로) 은 관련 자료와 본문에서 가리켰다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- C23 대응 공개 초안 N3220 — 6.2.4 의 2문단(수명 밖의 객체 · 수명이 끝난 뒤의 포인터 값 · 포인터 객체의 표현)과 6문단(자동 객체의 수명) · 7.24.3 의 1문단(차례와 이웃함이 unspecified · 할당된 객체의 수명) · 7.24.3.3 `free` · 7.24.3.7 `realloc` · 부록 J.2 의 (9) · (10) · (183) · (184) · 단항 `*` 의 「invalid values」 각주. <https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf>
- glibc 2.39 `malloc/malloc.c`(태그 `glibc-2.39`) — `tcache_entry`(`next` · `key`) · `PROTECT_PTR` 과 Safe-Linking 주석 · `tcache_put` · `tcache_get_n`(`aligned_OK` 검사 · `e->key = 0`) · `_int_free` 의 캐시 쪽 이중 해제 검사와 fastbin 의 맨 위 검사 · `TCACHE_FILL_COUNT 7` · `DEFAULT_MXFAST`. <https://sourceware.org/git/?p=glibc.git;a=blob;f=malloc/malloc.c;hb=glibc-2.39>
- GCC 13.3 문서 — C++ Dialect Options(`-Wuse-after-free` 와 수준 셋 — 이 판의 문서는 이 항목을 이 쪽에 싣는다) · Warning Options(`-Wall` 의 목록에 `-Wuse-after-free=2` · `-Wdangling-pointer=2`, `-Wdangling-pointer` 의 설명, `-Wreturn-local-addr`) · Common Function Attributes(`malloc` 속성) · Optimize Options(`-ftree-dse`) · Static Analyzer Options(`-Wanalyzer-use-after-free` · `-Wanalyzer-double-free`) · Instrumentation Options(`-fsanitize=address` · `-fsanitize-address-use-after-scope`). <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/>
- AddressSanitizer 의 위키(google/sanitizers) — 알고리즘 설명(해제된 메모리의 격리와 접근 금지 표시 · 「quarantine queue」) · 플래그 표(`quarantine_size_mb` 256 · `detect_stack_use_after_return` false) · UseAfterReturn(가짜 스택) · UseAfterScope. <https://github.com/google/sanitizers/wiki/AddressSanitizerAlgorithm>
- Clang 18.1 — AddressSanitizer(Stack Use After Return 「available by default」 · `-fsanitize-address-use-after-return=`). <https://releases.llvm.org/18.1.0/tools/clang/docs/AddressSanitizer.html>
- `mallopt(3)`(man7.org) 의 `M_PERTURB` · `malloc(3)` 의 `free()` 문단 · POSIX.1-2024 `free`(글에는 쓰지 않았다). <https://man7.org/linux/man-pages/man3/mallopt.3.html>

### 돌린 실험과 돌리지 못한 것

- 환경: gcc 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang 18.1.3 · glibc 2.39 · x86-64 리눅스(커널 7.0) · `LC_ALL=C` · 기본 `-std=c17 -Wall -Wextra`.
- 돌린 것: 해제 뒤의 때 셋(`s57a` — 네 빌드, `objdump` 의 호출 수와 `strings`) · 낡은 포인터로 쓰기 둘(`s57b` — 네 빌드, `l` 은 gcc `-O0` 200번 · `-O2` 60번) · 이중 해제 다섯 차례(`s57c` — 네 빌드) · 만드는 꼴(`s57d` — 순회 둘과 고친 순회 · `realloc` · 지역 배열, 네 빌드) · 널 대입 관례 넷(`s57e` — 네 빌드) · ASan 의 격리(`s57f` — 횟수 1 · 백만 · 이천만, `quarantine_size_mb=1`) · 질문 6번의 조각(`s57g` — gcc · clang 의 `-O0` · `-O1` · `-O2`) · 질문 10번의 연결 풀(`s57h` — 일반 네 빌드 · ASan · 고친 판은 ASan + UBSan 과 `-O2`) · 위 소스 전부의 gcc · clang 경고 수, `-fanalyzer`, gcc 의 ASan 빌드(`-O0 -g`), clang 의 ASan 빌드(`symbolize=0`) · `ASAN_OPTIONS=help=1` · `detect_stack_use_after_return=0`. 표의 칸마다 두 번 이상 돌렸다.
- 출력에서 바꾼 것: 표는 인자마다의 출력과 종료 코드를 한 줄씩 모은 요약이다. 실행마다 달라지는 값은 `(실행마다 다른 값)` 으로 적었다. sanitizer 의 보고는 종류를 말하는 낱말만 옮겼다(주소 · 스택 추적은 싣지 않았다). 질문 글의 1 · 3 · 4 · 8번 소스는 돌린 파일에서 주석을 뺀 것이고(1번은 `f` 의 견주는 줄도 뺐다) 그 꼴로 다시 컴파일해 같은 출력을 확인했다. 질문 5번의 순회는 `free(node)` 를 곧바로 부르는 꼴로도 돌려 같았다.
- 돌리지 않은 것: 캐시와 fastbin 밖의 큰 블록 · 다른 할당기 · 스레드 둘 이상 · `-Wuse-after-free=3` · Valgrind(이 PC 에 없다) · 32비트 대상 · 단계 학습 「바꾼 질문」의 답(Q4 의 둘만 돌려 확인했고 나머지는 규칙으로 적었다) · 정리 글 「문법 — 형태」의 조각.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다. 모두 「목록의 **57번 주제**」라고 글자로만 적힌 자리에 `[57번 형제](../57-temporal-violations-use-after-free-and-dangling/)` 링크를 거는 것이다.

- `languages/c/syntax/37-malloc-calloc-realloc-free/2-summary.md` — 「문법 — 형태」 표의 `free(p); p = NULL;` 줄(「복사본은 못 막는다 — 목록의 57번 주제」) · 「관련 자료」.
- `languages/c/syntax/38-expressing-ownership-conventions-in-code/2-summary.md` 의 「관련 자료」, `3-answer.md` 의 「해제 후 사용의 패턴」 줄.
- `languages/c/syntax/28-choosing-among-four-storage-durations/2-summary.md` 의 「관련 자료」와 「실행 환경」, `3-answer.md` 의 경계 표.
- `languages/c/syntax/27-compound-literals/2-summary.md` 의 「관련 자료」와 「실행 환경」, `3-answer.md` 의 경계 표.
- `languages/c/syntax/16-…/2-summary.md` 의 세 자리(`return arr;`)와 `3-answer.md`, `20-…/2-summary.md` 의 세 자리와 `3-answer.md`, `13-…` · `14-…` · `21-…` · `30-…` 의 `2-summary.md` 「관련 자료」.
- `languages/c/syntax/56-spatial-violations-out-of-bounds-and-null/2-summary.md` 들머리의 「목록의 57번(시간 위반 — 해제 후 사용)」.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` 의 「메모리 안전의 네 축」 절 — 시간 축을 코드로 보는 자리는 `languages/c/syntax/57-temporal-violations-use-after-free-and-dangling`.
- `cs/language/09-memory-management-models/2-summary.md` 의 「수동 관리」 절과 `cs/os/11-heap-allocation/2-summary.md` 의 장애 시나리오 2 · 3 — 차례에 따라 이중 해제가 지나가는 것과 해제 뒤의 때마다 읽히는 것은 57번.
- `cs/security/24-memory-safety-exploits/2-summary.md` 의 「관련 주제·근거」.
- `languages/c/syntax/README.md` 의 57번 줄 선수 칸(「37, 38」)은 그대로 두었다.

### 확인하지 못한 것

- (2) · (3)절에서 `-O2` 의 줄이 달라진 까닭(clang `-O2` 의 `l` 이 끝까지 간 것 · `n` 의 `owner` 가 읽을 수 없는 바이트를 찍은 것 · 두 `-O2` 빌드의 `A` 가 `no` 인 것)은 기계어를 보지 않아 가르지 못했다. 글에는 관찰만 적었다.
- (5)절의 「컴파일러가 이렇게 읽었다」는 표준의 문장과 GCC 문서의 두 문장(`malloc` 속성 · `-ftree-dse`)에 기댄 해석이다. 확인한 것은 바이너리의 `malloc` · `free` 호출 수와 `"mallory"` 문자열이 없다는 것까지이고, 어느 최적화 단계가 한 일인지는 보지 않았다. `s57g` 의 0 은 두 번씩 돌려 같았을 뿐 그 값이어야 할 까닭은 없다.
- (7)절의 9542211 과 37388 은 이 판 ASan 의 관찰이다. 격리가 먼저 들어간 것부터 푼다는 것은 위키의 「quarantine queue」라는 말에만 기댔고 구현을 보지 않았다. 블록 하나가 격리에서 차지하는 크기도 확인하지 않았다.
- 「지역 객체 검사가 설정 없이 켜져 있다」는 이 판 gcc 의 `ASAN_OPTIONS=help=1` 출력으로만 확인했다. 위키의 표(`false`)와 다르다 — 글에 둘을 함께 적었다.
- 질문 10번에서 두 번째 `close_all()` 과 실패 경로가 139 로 끝나는 까닭(8바이트째의 `buffer` 가 할당기의 값으로 바뀌어 그것이 `free` 에 넘어간다)은 `-O0` 빌드를 디버거로 멈춰 확인했다. 다른 빌드에서는 보지 않았다.
- 옛 판(C99 · C11 · C17)의 문장과 조항 번호는 원문을 열지 않아 적지 않았다. 6.2.4 · 7.24.3 은 N3220 의 번호다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 절 이름 8개가 정리 글의 제목과 글자까지 같은지 · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 질문 글의 꼴 검사(`check_question_form.py` PASS) · 영문 인용과 glibc 의 메시지가 받은 원문에 글자 그대로 있는지를 따로 대조했다.

### 출처 대조 (2026-12-23)

정리 글의 사실을 새로 받은 원문(N3220 · glibc 2.39 `malloc.c` · GCC 13.3 문서 · AddressSanitizer 위키의 알고리즘 · 플래그 · 직접 표시하기 · Clang 18.1 AddressSanitizer 문서 · `mallopt(3)`)과 다시 돌린 실험(`s57a` ~ `s57h` — gcc 와 clang 의 `-O0` · `-O1` · `-O2`, gcc 의 ASan 과 `-fanalyzer`)에 맞춰 보았다. 대조한 항목은 약 95(불릿 · 표의 줄 · 출력 블록 · 인용)다. 영문 인용과 표의 값 · 종료 코드 · 경고 수 · 호출 수 · 9542211 과 37388 은 글과 같았다. glibc 소스는 GitHub 미러의 태그 `glibc-2.39` 로 받았다. 고친 것: 이중 해제가 「최적화하지 않은 빌드에서만」 드러난다는 문장은 gcc `-O2` 도 134 였으므로 「해제가 바이너리에 남아 있을 때」로 바꿨다. 해제 뒤의 `alias` 가 널이 아니라는 것을 어느 C 구현에서도 같다고 적은 곳은, 그 비교부터 UB 라는 이 편의 규칙과 어긋나 이 판의 관찰로 옮겼다. 「풀은 ASan 이 보지 못한다」는 직접 돌려 확인하고, 풀이 접근 금지를 스스로 표시하면 보고된다는 조건을 붙였다. 실행마다 · 빌드마다 달라지는 항목의 목록에 빠진 것을 채웠다. 까닭을 모른다고 둔 셋은 확인해 채웠다 — `l` 이 드물게 139 인 것(주소의 네 비트를 찍어 400번), `MALLOC_PERTURB_` 로도 7 이 남는 것(소스와 캐시를 끈 실행), 질문 10번의 139(디버거). 질문 6번이 7번의 `v` 결과를 미리 말하던 것과 답을 말하던 힌트(Q7 · Q9)를 고쳤다. 남은 약한 곳: `-O2` 에서 결과가 갈린 까닭은 여전히 기계어로 가르지 않았고 (5)절의 설명은 표준과 GCC 문서에 기댄 해석이다. 9번의 ② · ⑥ · ⑧ 은 앞 질문(4 · 6 · 8번)에서 본 결과를 다시 부르므로 9번을 먼저 풀면 그 답이 보인다. 격리가 도는 횟수는 이 판의 관찰뿐이다.

## 58-ub-tools-warnings-and-sanitizers — 미정의 동작을 잡는 도구 — 경고와 새니타이저 (2026-12-23)

### 범위

- 경고 플래그의 층(플래그 없음 → `-Wall` → `-Wextra` → `-Wconversion` → `-Wshadow` → `-Wwrite-strings` → `-Wformat=2` → `-pedantic` 이 한 파일에서 더한 경고 · `-Werror` 와 `-Werror=` · 표준이 진단을 요구하는 범위), 경고가 최적화 수준과 컴파일러에 따라 달라지는 것(같은 파일의 gcc `-O0` · `-O1` · `-O2` 와 clang · `-fanalyzer`), UBSan(켜는 법 · 회복이 기본 · 같은 자리는 한 번 · 멈추는 플래그와 트랩 · 묶음에 든 검사와 빠진 검사 · gcc 와 clang 의 차이), ASan(켜는 법 · 보고의 네 덩이 · 첫 건에서 멈춤 · 누수 검사 · `ASAN_OPTIONS`), 위반 열넷을 빌드 아홉으로 돌린 격자(어느 도구가 무엇을 보고 무엇은 아무도 못 보나), 함께 못 켜는 조합과 TSan · MSan · 빌드별 시간과 메모리, 조용함의 세 경우(실행되지 않은 경로 · 계측되지 않은 코드 · 최적화가 지운 접근).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 54 ~ 57번과 같은 꼴을 따랐다(제목 `# c/syntax/58 — …` · `## 질문` 아래 번호 한 줄 · 정리 글 300 ~ 450줄 · 별표는 핵심 줄에만).
- 영역 목록(`languages/c/syntax/README.md`)에는 58번 줄이 이미 있었다. 줄을 더하지 않고 제목에 폴더 링크만 걸었다. 목록 줄의 제목(「UB 를 잡는 도구 — 경고 플래그·sanitizer」)과 분류(관용구) · 선수 칸(「54, 55, 56, 57」)은 있던 그대로 두었다. 글의 선행은 목록의 선수 칸을 따랐다 — 작업 목록이 적은 선수(03 · 15 · 33 · 37)는 54 ~ 57번을 거쳐 닿는 것이라 따로 적지 않았다.
- 형제 글들은 `sanitizer` 라고 영어로 적는다. 이 편은 작업 목록의 제목대로 「새니타이저」를 쓰고 처음 나온 자리에서 원어를 함께 적었다. 도구의 이름(ASan · UBSan · MSan · TSan · LSan)은 그대로 썼다.
- 형제 글의 절 이름 「이 판」을 그대로 따랐다(영역의 꼴).
- 목록의 「다루지 않는 것」은 GNU 확장을 58번에서 「플래그 수준으로」 다룬다고 적는다. 이 편은 `-pedantic` 이 확장(`0b101`)을 알리는 것까지만 실었다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 「58번」 · `fsanitize` · `sanitizer` · 새니타이저 · `Wconversion` 을 찾았다. 이 편을 가리키며 넘긴 글이 `languages/c/syntax` 에 스무 편 남짓 있었다(05 · 10 · 11 · 13 · 15 · 19 · 20 · 23 · 26 · 27 · 28 · 30 · 32 · 33 · 35 · 37 · 38 · 50 · 54 ~ 57).
- 54번 (7)절(`-fwrapv` · `-ftrapv` · `-fsanitize=signed-integer-overflow` 의 일곱 플래그 격자) · 55번 (7)절(`-Wstrict-aliasing` 의 세 수준 · TypeSanitizer) · 56번 (7)절(경고 · UBSan 의 `bounds` 와 `object-size` · ASan 의 레드존) · 57번 (7)절(`-Wuse-after-free` · `-fanalyzer` · ASan 의 격리와 직접 표시) — 위반 하나에 맞춘 세부는 다시 싣지 않고 가리켰다. 이 편은 넷을 가로지르는 것(층 · 기본값 · 격자 · 조합 · 조용함)만 실었다.
- 11번 (8)절 — UBSan 이 같은 소스 위치를 한 번만 보고한 실험(아홉 번 지나간 시프트). (3)절의 「세 번 넘친 줄의 보고는 한 줄」에서 먼저 보인 글로 가리켰다.
- 10번(평가 순서) · 23번(`union`) — 실행 도구가 보지 않는 UB. (5) · (7)절에서 가리켰다.
- 30번(불확정 값 — MSan · `-fanalyzer`) · 32번(`volatile` — 데이터 레이스와 TSan) · 13번(실패 경로의 누수) · 20번(문자열 리터럴 — `-Wwrite-strings`) · 19번(`-pedantic`) — 규칙 쪽은 그 글들에 두고 도구를 켜는 법만 실었다.
- `cs/language/20-undefined-behavior-and-memory-safety`(UB 에 기댄 컴파일러의 추론) · `cs/security/24-memory-safety-exploits`(스택 보호 · `_FORTIFY_SOURCE` 같은 완화책) · `cs/os/15-race-conditions`(레이스의 원리) · `languages/go/syntax/35-data-races-and-the-race-detector`(Go 의 레이스 검출기)는 관련 자료와 본문에서 가리켰다.
- 새니타이저가 안에서 움직이는 원리(섀도 메모리)와 퍼징은 싣지 않았다. 종합의 정리대로 `cs/testing` 의 퍼징 · 새니타이저 주제 몫인데, 이 작업 트리에는 그 폴더가 아직 없어 링크 없이 글자로만 적었다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- C23 대응 공개 초안 N3220 — 3.5.3(미정의 동작의 정의와 주석) · 5.1.1.3(진단) · J.3(진단을 알아보게 하는 방식이 구현 정의). <https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf>
- GCC 13.3 문서 — Warning Options(`-Wall` · `-Wextra` 의 목록 · `-Wpedantic` · `-pedantic-errors` · `-Werror` · `-Werror=` · `-Wconversion` · `-Wsign-conversion` · `-Wshadow` · `-Wwrite-strings` · `-Wmaybe-uninitialized` · `-Warray-bounds` · `-Wsequence-point` · 최적화와 경고의 문단) · Static Analyzer Options(`-fanalyzer` 의 설명) · Instrumentation Options(`-fsanitize=address` · `thread` · `leak` · `undefined` 와 아래 검사들 · `float-cast-overflow` · `float-divide-by-zero` · `-fsanitize-recover` · `-fsanitize-trap` · `-fno-sanitize=all`). C Dialect Options 와 Debugging Options 도 받았으나 글에는 쓰지 않았다. <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/>
- Clang 18.1 문서 — UndefinedBehaviorSanitizer(검사의 목록 · `undefined` 와 `integer` 묶음 · 회복과 트랩 · `UBSAN_OPTIONS` · 「not expected to produce false positives」) · AddressSanitizer(쓰는 법 · 첫 오류에서 끝냄 · 누수 검사 · 한계) · ThreadSanitizer · MemorySanitizer(모든 코드의 계측) · LeakSanitizer · 사용 설명서(`-Weverything`). 진단 목록(DiagnosticsReference)도 받았으나 글에는 쓰지 않았다. <https://releases.llvm.org/18.1.0/tools/clang/docs/>
- 새니타이저 위키(google/sanitizers) — SanitizerCommonFlags(`exitcode` 1 · `abort_on_error` · `log_path` · `detect_leaks`) · AddressSanitizerFlags(`halt_on_error`) · AddressSanitizerLeakSanitizer(`exitcode` 23) · AddressSanitizer · ThreadSanitizerCppManual · MemorySanitizer. <https://github.com/google/sanitizers/wiki>

### 돌린 실험과 돌리지 못한 것

- 환경: gcc 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang 18.1.3 · glibc 2.39 · x86-64 리눅스(커널 7.0) · `LC_ALL=C` · `-std=c17`.
- 돌린 것: 경고의 층(`s58a` — 두 컴파일러 × 플래그 여덟 단계 · clang `-Weverything` · `-Werror` · `-Werror=format` · 플래그 없는 빌드의 출력) · 최적화 수준과 경고(`s58b` — gcc 와 clang 의 `-O0` · `-O1` · `-O2` · `-fanalyzer` · 새니타이저를 켠 컴파일의 경고 · 네 빌드의 실행) · UBSan 의 방식(`s58d` — 기본 · `-fno-sanitize-recover` · `-fsanitize-trap` · `halt_on_error` · `print_stacktrace` · clang 의 `integer` 묶음 · `ldd` 로 런타임 링크 여부) · ASan(`s58e` — `-g` 유무 · `ASAN_OPTIONS` 넷 · `-fsanitize-recover=address` · 고친 판의 누수 · `-fsanitize=leak` 단독) · 격자(`s58c` — 갈래 열넷 × 빌드 아홉, 두 번씩 · gcc 와 clang 의 UBSan `-O1` · `-O2` · 경고와 `-fanalyzer`) · 조합(빈 `main` 을 열 가지 조합으로 두 컴파일러) · TSan(`s58f` — 일반 빌드 세 수준 여섯 번씩 · ASan + UBSan · 두 컴파일러의 TSan · `setarch -R`) · 시간과 메모리(`s58h` — 열 가지 빌드 세 번씩, 두 차례 · `quarantine_size_mb=16`) · 조용한 세 경우(`s58g` + `s58g_lib` — 계측 유무 × 인자 · 세 최적화 수준, 두 컴파일러) · 단계 학습 「바꾼 질문」 가운데 Q1 의 둘 · Q5 · Q6 의 둘 · Q8 의 둘.
- 출력에서 바꾼 것: 표는 빌드와 인자마다의 출력과 종료 코드를 한 줄씩 모은 요약이다. 새니타이저의 보고는 종류를 말하는 줄만 옮기고 주소 · 경로 · 프로세스 번호를 뺐다. 시간은 어림수다. 질문 글의 소스는 돌린 파일 그대로다.
- 돌리지 않은 것: Valgrind · clang-tidy · cppcheck(이 PC 에 없다) · gcc 의 MSan(이 판에 없다) · TypeSanitizer(clang 18.1 에 없다) · `-fsanitize=hwaddress`(AArch64 만) · `bounds-strict` · `local-bounds` · `pointer-compare` · 억제 목록 · 정답 10번의 고친 `make` 조각 · 정리 글 「문법 — 형태」의 다섯 줄 가운데 TSan 줄(다른 넷은 `s58d` 로 컴파일과 실행을 확인했다) · 단계 학습 「바꾼 질문」의 나머지 답(규칙과 정리 글의 표로 적었다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다. 모두 「목록의 **58번 주제**」라고 글자로만 적힌 자리에 `[58번 형제](../58-ub-tools-warnings-and-sanitizers/)` 링크를 거는 것이다.

- `languages/c/syntax/54-…` · `55-…` 의 `2-summary.md` 들머리와 (7)절, `56-…/2-summary.md` 의 (7)절 끝 줄 · 「더 들어가면」, `57-…/2-summary.md` 의 들머리 · (7)절 끝 줄 · 「더 들어가면」 · 「실행 환경」의 경계.
- `languages/c/syntax/05-…` · `10-…` · `11-…` · `13-…` · `15-…` · `19-…` · `20-…` · `23-…` · `26-…` · `27-…` · `28-…` · `30-…` · `32-…` · `33-…` · `35-…` · `37-…` · `38-…` · `50-…` 의 `2-summary.md` 「관련 자료」(와 일부는 「실행 환경」의 경계 줄), `26-…` · `28-…` · `30-…` · `32-…` 의 `3-answer.md` 경계 표.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` 의 관련 주제 — C 에서 경고와 새니타이저를 켜는 법은 `languages/c/syntax/58-ub-tools-warnings-and-sanitizers`.
- `cs/security/24-memory-safety-exploits/2-summary.md` 의 「관련 주제·근거」 — 완화책이 아니라 찾는 도구 쪽은 58번.
- `cs/testing` 에 퍼징 · 새니타이저 주제가 쓰이면 그 글의 관련 주제에 이 편을, 이 편의 「실행 환경」 경계 줄에 그 글의 링크를 넣는다.

### 확인하지 못한 것

- clang 의 ASan 단독 빌드가 `s58c` 의 누수(`l`)를 다섯 번 가운데 다섯 번 놓친 까닭(`-O0` · `-O1` 둘 다. 같은 clang 의 ASan + UBSan 빌드와 gcc 는 보고했다)은 캐지 않았다. 글에는 관찰만 적었다.
- gcc 의 TSan 빌드가 이 PC 에서 `FATAL: ThreadSanitizer: unexpected memory mapping` 으로 시작하지 못한 까닭은 캐지 않았다. `setarch x86_64 -R` 로 돌았다는 것까지다(커널의 주소 무작위화 설정값은 권한이 없어 읽지 못했다).
- gcc 가 `s58b` 의 `pick`(초기화하지 않은 값)을 세 최적화 수준에서 알리지 않은 까닭은 보지 않았다. `s58c` 의 `i` 갈래는 gcc `-O2` 가 `-Wmaybe-uninitialized` 로 알렸다.
- 플래그 없이 나온 서식 경고와, 기본으로 켜진 스택 보호 · `_FORTIFY_SOURCE` 가 배포판의 설정이라는 것은 문서로 확인하지 않았다. 글에는 `gcc -Q --help` 와 미리 정의된 매크로의 출력만 적었다.
- TSan 의 종료 코드 66 은 관찰이다. 위키의 TSan 플래그 표는 열지 않았다.
- (6)절의 시간과 메모리는 작은 프로그램 하나를 한 PC 에서 잰 것이다. ASan 의 316 MB 가 격리 때문이라는 것은 `quarantine_size_mb=16` 으로 28 MB 가 된 것에 기댔다.
- 「같은 소스 위치의 보고는 한 번」은 이 판의 두 런타임에서 본 것이고, 문서에서 그 문장을 찾지는 않았다(공통 플래그 표의 `suppress_equal_pcs` 는 ASan 의 것이다).
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 절 이름 8개가 정리 글의 제목과 글자까지 같은지 · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 질문 글의 꼴 검사(`check_question_form.py` PASS) · 영문 인용이 받은 원문에 글자 그대로 있는지를 따로 대조했다.

### 출처 대조 (2026-12-23)

정리 글의 사실을 새로 받은 원문(N3220 · GCC 13.3 의 경고 · 정적 분석 · 계측 문서 · Clang 18.1 의 새니타이저 문서 다섯과 사용 설명서 · 새니타이저 위키의 플래그 표 셋)과 다시 돌린 실험(질문 글에서 뽑은 `s58a` ~ `s58g` 와 `s58h` — 두 컴파일러의 경고 층 · 최적화 수준 · UBSan 의 방식 · ASan 의 설정 · 열넷 × 아홉 격자 · 조합 · TSan · 시간과 메모리 · 조용한 세 경우)에 맞춰 보았다. 대조한 항목은 약 120(불릿 · 표의 줄 · 출력 블록 · 인용)이다. 영문 인용과 격자의 칸 · 종료 코드는 글과 같았고, 시간과 메모리는 어림수 안이었다. 정리 글에서 고친 것은 일곱이다. (1) gcc `-O1` 이 알린 둘째 함수는 `past_the_end` 가 아니라 `fill` 이었다 — `past_the_end` 의 경고는 `-O2` 에서 처음 나온다(단계 학습 「바꾼 질문」 Q3 의 답도 함께). (2) 「UB 에는 진단 의무가 없다」는 5.1.1.3 이 제약을 함께 어긴 UB 에는 진단을 요구하므로 「UB 라는 것만으로는」으로 좁혔다(질문 9번의 ② · 정답 · 단계 학습도). (3) 틀린 값을 낸 줄은 셋이고 그 하나(`big`)는 `-Wall` 까지에서 알려지므로 「셋 가운데 둘」로 바꿨다. (4) ASan 보고에서 고칠 줄이 「대개」 할당한 곳이라는 문장은 크기를 잘못 셈한 버그로 좁혔다. (5) 좁히는 변환의 인용을 부호 없는 넘침에까지 걸어 둔 것을 갈랐다. (6) clang 의 UBSan 이 `SUMMARY:` 줄을 더 찍는 것을 적었다. (7) 「같은 자리는 한 번」은 문서의 근거가 없어 이 판의 관찰로 적었다. 네 새니타이저가 모두 `a` · `e` 를 보지 않는다는 문장은 격자에 TSan 이 없었으므로 clang 의 TSan 으로 돌려 확인하고 그 사실을 더했다. 정답 10번에는 계측하지 않은 라이브러리가 있으면 MSan 이 거짓 보고를 낼 수 있다는 조건을 붙였다. 답을 말하던 힌트(Q1 · Q4 · Q6 · Q7 · Q9 · Q10)를 고쳤다. 남은 약한 곳: 질문 9번의 ③ · ⑤ · ⑥ 은 1 · 4 · 7번의 답 일부를 사실로 부르므로 9번을 먼저 풀면 보인다. clang ASan 단독 빌드가 누수를 놓친 까닭과 gcc TSan 이 시작하지 못한 까닭은 여전히 모른다.
