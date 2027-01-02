# 로드맵의 새 주제 — languages/cpp 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 56-thread-mutex-and-lock-guard — 스레드 · 뮤텍스 · lock_guard (2026-12-31)

### 범위

- `std::thread` 객체의 끝(`join` · `detach` · 둘 다 안 함 · `join` 앞의 예외 · `std::jthread` · 스레드의 함수가 던진 예외), 스레드에 넘기는 인자(복사 · `std::ref` · 참조 매개변수의 컴파일 에러), 잠그지 않은 카운터(데이터 레이스 · 최적화 빌드의 「맞는 값」 · ThreadSanitizer), 이름 없는 잠금 네 꼴, 뮤텍스 둘의 차례와 `std::scoped_lock`, 가진 `std::mutex` 를 다시 잠그기와 `std::recursive_mutex`, 함수마다 잠가도 깨지는 「읽고 나서 쓰기」, 잠금 객체 셋(`lock_guard` · `scoped_lock` · `unique_lock`)의 차이.
- 작업 목록은 범위를 「쓰는 워커가 정한다」고 적었다. 제목의 셋(스레드 · 뮤텍스 · `lock_guard`)을 「만들고 · 잠그고 · 틀린 꼴이 무엇을 내나」로 잡았고, 조건 변수 · `std::async` · `stop_token` 을 받는 쪽 · `shared_mutex` 는 「더 들어가면」에 이름만 두었다. `atomic` 은 목록의 57번 몫이라 다루지 않았다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(447줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합 · 새 질문 1) · `metadata.md`.

### 꼴에서 정한 것

- 정리 글의 절 골격과 제목의 꼴(`# cpp/syntax/56 — …`)은 이 갈래의 기존 주제(39 · 43)를 따랐다. 분량은 이 작업의 기준(300 \~ 450줄)을 따라 기존 주제(800줄 남짓)보다 짧다 — 소스는 정리 글에 필요한 줄만 싣고 전체는 질문 글의 질문마다 실었다. 「(0) 확인 방법」 절은 기존 주제처럼 「동작 방식」의 첫 절로 두었다.
- 질문 글은 `## 질문` 아래 번호 한 줄 꼴(`1. (유형) …`)이고 질문이 쓰는 소스는 그 질문의 몸 안에 있다. 4번과 5번은 같은 파일(`race01.cpp`)을 쓰므로 두 번 실었다.
- 별표는 핵심 줄에만 두었다(기존 주제는 거의 모든 줄에 둔다).
- 영역 목록(`languages/cpp/syntax/README.md`)에 56번 줄을 더하고 「주제 수」 줄을 56 으로 고쳤다. 「뺀 것과 이유」의 동시성 항목 끝에 「56번부터 붙이기 시작했다」 한 문장을 덧붙였다(그 항목이 동시성을 뺐다고 적고 있어 목록과 어긋나지 않게). 44 \~ 55번은 쓰이지 않아 폴더가 43 다음에 56 으로 띈다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` · `issue/` 에서 `std::thread` · `lock_guard` · `std::mutex` · `scoped_lock` · `unique_lock` · `jthread` 를 찾았다.
- `languages/cpp/syntax/15-raii-resources-as-types` (3) · (5)절이 `lock_guard` 가 예외 경로에서 락을 푸는 것과 `sizeof(lock_guard)` 8 · `sizeof(unique_lock)` 16 을 이미 실행으로 보였다. 다시 돌리지 않고 가리켰다(크기는 (8)절의 표에 한 줄로 다시 나온다). 그 글이 「더 들어가면」으로 넘긴 `scoped_lock`(락 여럿)과 `unique_lock`(푼 상태)을 이 글이 맡았다.
- `cs/os/15-race-conditions` 가 `counter++` 가 갱신을 잃는 까닭 · 데이터 레이스와 경쟁 조건의 차이 · check-then-act 를, `cs/os/19-deadlock` 이 교착의 네 조건과 락 순서를, `cs/language/13-language-memory-model` 이 happens-before 와 C 의 데이터 레이스 실험을 정본으로 갖고 있다. 개념은 다시 정의하지 않고 가리켰고, 이 글은 C++ 의 타입과 컴파일러 · 도구가 내는 것만 실었다.
- `languages/cpp/syntax/39-lambdas-and-captures` (1)절의 참조 캡처 댕글링은 「떼어 낸 스레드」의 자리에서 가리키기만 했다.
- `languages/rust/syntax/49` · `52`, `languages/go/syntax/32` · `35`, `languages/java/syntax/33`, `languages/c/syntax/58` 은 「관련 자료」에서 가리켰다.

### 연 출처

모두 2026-12-31 에 원문을 받아 읽었다.

- C++20 대응 공개 초안 N4849 — 6.9.2.1(데이터 레이스의 정의와 UB) · 6.9.3.1(`main` 의 반환) · 14.6.1(`std::terminate` 가 불리는 경우) · 16.5.4.11(사전 조건을 어기면 UB) · 32.4.2.2(생성자 — Mandates · `decay-copy` · 잡히지 않은 예외) · 32.4.2.3(소멸자와 주석) · 32.4.2.4 · 32.4.2.5 · 32.4.2.6 · 32.4.3.1(`jthread` 의 소멸자) · 32.5.3.2(뮤텍스 요구 — 복사 · 이동 불가 · `lock()` 의 사전 조건 · 동기화) · 32.5.3.2.1 · 32.5.3.2.2 · 32.5.4.1 · 32.5.4.2 · 32.5.4.3.1 · 32.5.5. <https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/n4849.pdf>
- cppreference — `std::thread` 와 생성자 · 소멸자 · `join` · `detach` · `hardware_concurrency`, `std::jthread`, `std::mutex` 와 `lock`, `std::recursive_mutex`, `std::lock_guard`(이름을 빠뜨리는 실수의 주석), `std::scoped_lock`, `std::unique_lock`, `std::lock`. 도입된 버전의 표기를 읽었다. <https://en.cppreference.com/w/cpp/thread>
- libstdc++ 13.3 소스 — `bits/std_thread.h`(소멸자 · 이동 대입의 `std::__terminate()` · `static_assert` 의 문구) · `std/mutex`(`std::lock` 의 구현) · `src/c++11/thread.cc`(받아 두었으나 글의 근거로 쓰지 않았다). <https://github.com/gcc-mirror/gcc/tree/releases/gcc-13.3.0/libstdc%2B%2B-v3>
- Clang 18.1 문서 — ThreadSanitizer(하는 일 · 느려지는 정도와 메모리). <https://releases.llvm.org/18.1.0/tools/clang/docs/ThreadSanitizer.html>
- GCC 13.3 문서 — Instrumentation Options(`-fsanitize=thread` · `-fsanitize=address` 와 함께 쓸 수 없음 · `setarch -R` 의 언급). <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Instrumentation-Options.html>

### 돌린 실험과 돌리지 못한 것

- 환경: g++ 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang++ 18.1.3 · libstdc++ 13 · glibc 2.39 · x86-64 리눅스 · 논리 CPU 24개 · `LC_ALL=C` · 기본 `-std=c++20 -Wall -Wextra -pedantic` · TSan 빌드는 `-O1 -g -fsanitize=thread`.
- 돌린 것: 스레드 객체의 끝 여섯 경우 × 컴파일러 둘(`thr01`) · 인자 넘기기 다섯 꼴 × 둘(`arg01`) · 카운터의 여섯 꼴 × 둘 × 최적화 둘의 격자(칸마다 다섯 번)와 `-O2` 의 2000번 집계 · 기계어 · TSan(`race01`) · 이체 세 꼴의 격자(열 번씩) · 횟수를 줄인 200번씩 · 멈출 수 없는 실행의 TSan(`dead01`) · 다시 잠그기 세 꼴(`self01`) · 함수마다 잠그는 두 꼴과 TSan(`step01`) · 잠금 객체의 특질과 상태(`guard01`) · 통합 문항의 파일 세 경우와 한 줄만 고친 사본 · 고친 뼈대(`rev01` · `rev03`) · 단계 학습의 바꾼 질문에 적은 답 여섯(`join` 의 차례 · 기본 생성한 스레드 · `const vector&` 인자 · `scoped_lock` 셋의 크기 · 중괄호 `scoped_lock` · 스레드 둘의 `-O2`).
- 출력에서 바꾼 것: 정리 글 (1) · (2)의 표는 경우마다 찍힌 줄을 한 줄로 이어 적었다. TSan 의 보고는 종류를 말하는 줄만 옮기고 주소 · 프로세스 번호 · 경로는 뺐다. 격자는 스크립트가 칸마다 빌드하고 돌려 만든 요약이다.
- 돌리지 않은 것: 조건 변수 · `stop_token` 을 받는 스레드 · `std::async` · `std::shared_mutex` · libc++ · Clang 의 `-Wthread-safety` · 다른 버전의 컴파일러 · 2번 문항의 `serve()` 조각 · 정리 글 「문법 — 형태」 절의 조각(형태만 보이는 글이라 따로 컴파일하지 않았다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/cpp/syntax/15-raii-resources-as-types/2-summary.md` 「더 들어가면」의 「`std::scoped_lock`(C++17) — 락 여럿을 데드락 없이 한 번에 잡는 RAII」 줄과 「`std::unique_lock` 과 조건 변수」 줄 — `[56번](../56-thread-mutex-and-lock-guard/)` (5) · (8)로 링크를 건다.
- `languages/cpp/syntax/39-lambdas-and-captures/2-summary.md` 「관련 자료」 — 스레드에 람다를 넘길 때의 인자 복사와 스레드 객체의 끝은 56번 (1) · (2).
- `cs/os/19-deadlock/2-summary.md` 장애 절의 「C·C++ 서비스가 통째로 멈춤」 과 「락 순서」 절 — C++ 에서 락 둘을 잡는 꼴(`std::scoped_lock`)과 TSan 의 `lock-order-inversion` 은 `languages/cpp/syntax/56-thread-mutex-and-lock-guard` (5).
- `cs/os/15-race-conditions/2-summary.md` 「관련 주제·근거」 — 데이터 레이스는 없는데 값이 틀리는 C++ 실행(TSan 0건)은 56번 (7).
- `cs/language/13-language-memory-model/2-summary.md` 실험 2(C 의 데이터 레이스와 TSan) — C++ 쪽의 같은 실험과 「`-O2` 의 맞는 값」은 56번 (3).
- `languages/rust/syntax/52-mutex-rwlock-arc-and-poisoning/2-summary.md` · `languages/go/syntax/32-sync-mutex-rwmutex-waitgroup-once/2-summary.md` 「관련 자료」 — C++ 갈래의 같은 자리로 56번.

### 확인하지 못한 것

- `std::scoped_lock(counter_mutex);` 를 g++ 13 은 받아들이고 clang++ 18 은 에러로 막았다. 어느 쪽이 표준에 맞는지는 확인하지 않았다(cppreference 는 이 줄이 「기본 생성한 변수의 선언」이 된다고 적는다).
- g++ 13 의 TSan 빌드가 `setarch -R` 없이 스무 번 가운데 열다섯 번 「unexpected memory mapping」 으로 시작하지 못한 까닭은 문서로 확인하지 않았다. 관찰만 적었다.
- TSan 의 `lock-order-inversion` 보고와 「가진 뮤텍스를 다시 잠근 실행에서는 보고 없이 멈췄다」는 관찰이다. Clang 18.1 의 문서 쪽은 데이터 레이스만 적는다.
- `join` 앞에서 예외가 난 실행에서도 libstdc++ 가 「without an active exception」 이라고 찍었다. 그 문구가 그렇게 나오는 까닭은 캐지 않았다.
- 표준의 문장은 초안 N4849 기준이다. 발행된 C++20 이나 C++23 과의 차이는 대조하지 않았다.
- 틀린 값과 교착의 횟수는 논리 CPU 24개인 이 PC 의 수다. 코어가 적은 기계에서 어떻게 달라지는지는 보지 않았다.

### 출처 대조

「동작 방식」 절의 설명 41항목(문장 116개)과 층을 가른 표를 출처와 실행으로 다시 대조했다. N4849 의 인용과 절 번호 · cppreference 의 도입 판과 인용 · libstdc++ 13.3 의 소스 · Clang 18.1 과 GCC 13.3 의 문서는 새로 받아 글자를 견주었고, 질문 글에서 뽑은 소스 여덟 개를 두 컴파일러로 다시 돌렸다(교착을 세는 실행은 기다리는 시간을 0.5 \~ 3초로 줄였다). 종료 코드 · 경고의 수 · 잠근 꼴의 값은 글과 같고, 실행마다 달라지는 값은 같은 꼴이었다. 고친 것은 여섯 곳이다 — 데이터 레이스의 정의(「둘 다 원자적이지 않고」를 표준대로 「적어도 하나가」로) · 인자 복사에서 빠진 포인터의 경우 · 「스무 칸」(네 칸의 스무 번) · TSan 의 「보고 0건」을 잠그지 않은 접근이 없다는 뜻으로 적은 두 곳 · 10번 정답이 질문에 없는 「팀의 TSan」을 말한 것. 남은 약한 곳은 위 「확인하지 못한 것」 그대로이고, 그 가운데 `std::scoped_lock(m);` 에서 갈린 두 컴파일러의 판정이 가장 크다.
