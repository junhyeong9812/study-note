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

## 57-atomic-and-memory-order — atomic 과 memory_order (2026-12-31)

### 범위

- `std::atomic<T>` 의 갱신이 연산 하나인 꼴과 둘인 꼴(`++` · `fetch_add` 대 `x = x + 1`), `T` 의 조건(trivially copyable) · `is_lock_free` · `is_always_lock_free` · 복사 불가 · `-latomic`, 「확인하고 나서 고치기」와 `compare_exchange_weak` 의 반복문(실패가 `expected` 를 고치는 것 · 한 번만 해 보는 꼴 · 약한 꼴의 까닭 없는 실패), `memory_order` 여섯의 뜻과 기본값 · x86-64 와 AArch64 의 기계어, `seq_cst` 가 막는 「둘 다 0」, 깃발로 평범한 데이터를 넘기는 꼴(`release` / `acquire` · `relaxed` · 평범한 `bool`), 원자 변수 둘에 걸친 불변식.
- 작업 목록은 범위를 「쓰는 워커가 정한다」고 적었다. 제목의 둘을 「원자 변수로 쓴 코드가 무엇을 보장받고 틀린 꼴은 무엇을 내나」와 「순서 인자를 바꾸면 기계어 · 결과 · 도구의 보고 가운데 무엇이 달라지나」로 잡았다. `atomic_flag` · `wait` / `notify` · `atomic<shared_ptr>` · `atomic_ref` · 성공과 실패의 순서를 따로 주는 `compare_exchange` · 거짓 공유는 「더 들어가면」에 이름만 두었다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(409줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 1) · `metadata.md`.

### 꼴에서 정한 것

- 절 골격 · 제목의 꼴 · 분량 · 질문 글의 꼴은 같은 묶음의 56번을 따랐다. 질문이 쓰는 소스는 질문마다 그 몸 안에 실었다.
- 영역 목록(`languages/cpp/syntax/README.md`)에 57번 줄을 더하고 「주제 수」 줄을 57 로(표준 라이브러리 16 · B 20), 「뺀 것과 이유」의 동시성 항목 끝 문장을 「57번(`<atomic>`)이 이었다. 코루틴은 아직 없다」로 고쳤다(56번 때 덧붙인 문장이다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` · `opensource/` 에서 `std::atomic` · `memory_order` · `compare_exchange` 를 찾았다. C++ 의 `std::atomic` 을 주제로 다룬 글은 없었다(28번이 실험의 출발 깃발로 쓰고, 27 · 28번이 `atomic<shared_ptr>` 을 「더 들어가면」으로 넘겼다).
- `cs/os/16-locks-and-spinlocks` 2절(CPU 의 원자 명령 · CAS), `cs/architecture/14-cache-coherence-and-memory-ordering` 2 · 3절(저장 버퍼 · 배리어 · 「둘 다 0」 리트머스의 C 판 · x86 과 ARM 의 차이), `cs/language/13-language-memory-model`(happens-before · 접근 모드의 사다리 · C 의 종료 깃발 실험), `cs/data-structure/29-concurrent-data-structures`(CAS 자료구조 · ABA)가 개념의 정본이다. 다시 정의하지 않고 가리켰다. 「둘 다 0」 실험은 C++ 의 세 순서로 다시 돌렸지만 까닭(저장 버퍼)은 가리키기만 했다.
- `languages/c/syntax/32-what-volatile-actually-guarantees`(`volatile` 이 하지 않는 것 · `_Atomic` · `xchg`)와 `languages/rust/syntax/53-atomics-oncelock-and-lazylock`(같은 다섯 순서의 Rust 판)은 「관련 자료」와 (4) · (5)절에서 가리켰다.
- 뮤텍스 쪽(잠금 구간 · TSan 이 조용한데 틀린 값)은 56번 (3) · (7)절을 가리키고 그 원자 변수 판만 실었다.

### 연 출처

모두 2026-12-31 에 원문을 받아 읽었다.

- C++20 대응 공개 초안 N4849 — 31.4(순서 여섯의 뜻 · consume 의 주석 · 원자성의 주석 · 「synchronizes with」 · 전체 순서 S · 「surprising results」 의 주석) · 31.5(락 없음의 매크로 · 적어도 하나의 정수 특수화 · 「potentially block」) · 31.8(ill-formed 가 되는 다섯 조건 · 지워진 복사) · 31.8.1(`store` · `load` 의 사전 조건 · 변환과 대입의 효과 · `compare_exchange` 의 효과와 예 · 약한 꼴의 실패와 주석) · 31.8.2(`fetch_` 연산) · 31.8.5(`operator++`) · 31.10(`atomic_flag`) · 6.9.2.1(데이터 레이스 · 수정 순서) · 6.9.2.2(구현이 해도 되는 가정과 빈 반복문의 주석). <https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/n4849.pdf>
- cppreference — `std::atomic`(복사 · 이동 불가 · `-latomic` 의 주석 · 도입된 판) · `std::memory_order`(C++20 의 범위 있는 열거형 · consume 의 「deprecated in C++26」 · 강한 순서의 기계에 대한 문단 · release-acquire 의 설명) · `compare_exchange`(약한 꼴과 강한 꼴을 고르는 문단) · `is_lock_free` · `is_always_lock_free`(C++17) · `fetch_add` · `operator++` 류 · `std::atomic_flag`. <https://en.cppreference.com/w/cpp/atomic>
- libstdc++ 13.3 소스 — `bits/atomic_base.h`(`store` · `load` 가 부르는 내장 함수) · `std/atomic`(`static_assert` 의 문구). <https://github.com/gcc-mirror/gcc/tree/releases/gcc-13.3.0/libstdc%2B%2B-v3/include>
- GCC 13.3 문서 — `__atomic` Builtins(락 없이 되지 않으면 런타임 루틴을 부른다는 문장) · Link Options(받아 두었으나 글의 근거로 쓰지 않았다). <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/_005f_005fatomic-Builtins.html>

### 돌린 실험과 돌리지 못한 것

- 환경: g++ 13.3.0(Ubuntu 13.3.0-6ubuntu2~24.04.2) · clang++ 18.1.3 · libstdc++ 13 · glibc 2.39 · x86-64 리눅스 · 논리 CPU 24개 · `LC_ALL=C` · 기본 `-std=c++20 -Wall -Wextra -pedantic` · TSan 빌드는 clang++ 의 `-O1 -g -fsanitize=thread`.
- 돌린 것: 카운터 다섯 꼴 × 컴파일러 둘 × 최적화 둘의 격자(칸마다 다섯 번) · 기계어 · TSan · 걸린 시간 세 번씩(`atm01`) · 타입 여덟의 크기와 락 없음 · `-latomic` 없는 링크 · `-DCOPY` · `-DSTRING`(`atm02`) · 재고 세 꼴 × 시도 두 가지 × 200번 · TSan(`atm03`) · 순서마다의 x86-64 기계어(`atm04`) · 같은 연산을 내장 함수로 쓴 파일의 AArch64 기계어(`atm04b` — 만들기만 함) · 「둘 다 0」 세 꼴 × 열 번(`atm05`) · 넘겨주기 네 꼴의 격자와 TSan · 평범한 `bool` 꼴의 기계어(`atm06`) · 두 칸의 합 세 꼴과 TSan(`atm07`) · `compare_exchange` 의 `expected` 와 약한 꼴 천만 번(`atm08`) · 통합 문항의 파일 스무 번씩과 TSan · `open_` 만 고친 사본 · 셋 다 고친 사본(`rev01` · `rev03` · `rev02`) · 단계 학습의 바꾼 질문에 적은 답 다섯(`+=` · 후위 `++` · `vector<atomic<int>>` 의 `push_back` · 무조건 빼고 보는 재고 꼴 · 실패 뒤의 `compare_exchange`).
- 출력에서 바꾼 것: 격자는 스크립트가 칸마다 빌드하고 돌려 만든 요약이다. 기계어는 해당 명령만 옮겼다. TSan 의 보고는 종류와 가리킨 변수만 옮기고 주소 · 프로세스 번호 · 경로는 뺐다. 통합 문항의 `tokens` 범위는 `1000 - allowed` 로 적었다.
- 돌리지 않은 것: AArch64 의 실행(교차 컴파일한 기계어만 봤다 — 이 PC 에 그 CPU 용 libstdc++ 헤더가 없어 `std::atomic` 대신 내장 함수로 쓴 파일이다) · `atomic_flag` · `wait` / `notify` · `atomic<shared_ptr>` · `atomic_ref` · 성공과 실패의 순서를 따로 준 `compare_exchange` · libc++ · g++ 의 TSan 빌드(56번에서 이 커널에서 시작하지 못하는 실행이 있었다) · 정리 글 「문법 — 형태」 절의 조각 · 바꾼 질문 가운데 실행 없이 규칙으로 답한 것(재고 2개씩 · `relaxed` 쓰기 둘 · 읽는 차례 바꾸기 · `total * 2`).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/cpp/syntax/56-thread-mutex-and-lock-guard/2-summary.md` 들머리의 「뒤로는 목록의 57번(`atomic` 과 `memory_order`)이 잇는다」와 「더 들어가면」의 「락 없이 공유하기 — 목록의 57번」 — `[57번](../57-atomic-and-memory-order/)` 으로 링크를 건다.
- `languages/cpp/syntax/27-shared-ptr-and-reference-counting/2-summary.md` · `28-weak-ptr-and-reference-cycles/2-summary.md` 「더 들어가면」의 `std::atomic<std::shared_ptr<T>>` 줄 — 원자 타입 일반(조건 · 락 없음 · 순서 인자)은 57번.
- `cs/os/16-locks-and-spinlocks/2-summary.md` 2절(하드웨어 원자 명령) · `cs/data-structure/29-concurrent-data-structures/2-summary.md` 4절(CAS 재시도) — C++ 에서 그 꼴을 쓰는 법은 `languages/cpp/syntax/57-atomic-and-memory-order` (3).
- `cs/architecture/14-cache-coherence-and-memory-ordering/2-summary.md` 장애 절 「x86에서 통과, ARM에서 실패」 · `cs/language/13-language-memory-model/2-summary.md` 4절(접근 모드의 사다리) — C++ 의 `memory_order` 와 두 CPU 의 기계어는 57번 (4) · (6).
- `languages/c/syntax/32-what-volatile-actually-guarantees/2-summary.md` · `languages/rust/syntax/53-atomics-oncelock-and-lazylock/2-summary.md` 「관련 자료」 — C++ 갈래의 같은 자리로 57번.

### 확인하지 못한 것

- AArch64 의 기계어는 내장 함수(`__atomic_store_n` · `__atomic_load_n`)로 쓴 파일에서 받았다. libstdc++ 13 의 `store` · `load` 가 그 내장 함수를 부른다는 것은 소스로 확인했지만, `std::atomic` 으로 쓴 파일을 그 CPU 용으로 컴파일해 같은 명령이 나오는지는 보지 못했다.
- `atomic<Pair>`(8바이트 · `is_lock_free` 1)의 `compare_exchange_weak` 를 clang++ 18 의 `-O2` 가 `__atomic_compare_exchange` 호출로 남겨 `-latomic` 이 필요했다(g++ 13 은 `lock cmpxchgq`). 그렇게 갈린 까닭은 캐지 않았다. 관찰만 적었다.
- 평범한 `bool` 깃발의 반복문이 `-O2` 에서 지워진 것은 두 컴파일러의 이 버전이 한 일이다. 표준의 6.9.2.2 와 데이터 레이스(UB) 가운데 컴파일러가 실제로 어느 쪽에 기대 지웠는지는 확인하지 않았다.
- 약한 꼴의 까닭 없는 실패는 이 x86-64 에서 0번이었다. 실제로 실패하는 기계에서의 횟수는 보지 못했다.
- 뮤텍스와 원자 변수의 걸린 시간(0.32초 대 0.05 ~ 0.07초)은 스레드 넷이 한 변수만 두드리는 실행의 수다. 다른 부하에서는 재지 않았다.
- TSan 이 `relaxed` 깃발 뒤의 `config` 를 데이터 레이스로 보고하고 `release` / `acquire` 에서는 조용했다는 것은 관찰이다. 도구가 순서 인자를 어떻게 다루는지는 문서로 확인하지 않았다.
- 표준의 문장은 초안 N4849 기준이다. 발행된 C++20 이나 C++23 과의 차이는 대조하지 않았다. consume 의 「deprecated in C++26」 은 cppreference 의 표기만 읽었다.

### 출처 대조

「동작 방식」 절의 설명 33항목(문장 103개)과 층을 가른 표 · 금지 사례 표를 출처와 실행으로 다시 대조했다. N4849 의 인용과 절 번호 · cppreference 의 도입 판과 인용 · libstdc++ 13.3 의 소스 · GCC 13.3 의 문서는 새로 받아 글자를 견주었고, 질문 글에서 뽑은 소스 아홉 개를 두 컴파일러로 다시 돌렸다. 맞는 꼴의 값 · 기계어 · TSan 의 보고 · 종료 코드는 글과 같고, 실행마다 달라지는 값은 같은 꼴이었다. 고친 것은 열 곳이다 — 16바이트 구조체의 연산을 「라이브러리가 안에서 잠근다」로 적은 것(뮤텍스를 잡은 수를 세니 24바이트는 연산마다 한 번, 16바이트는 0번이었다. libatomic 14.2 의 소스에서 `is_lock_free` 가 0 인 까닭을 확인해 바로잡음) · 「8바이트까지 락이 없다」(3 · 5 · 6 · 7바이트 구조체는 0) · `release` · `acquire` · `consume` 을 읽고 쓰는 연산에도 쓸 수 있다는 것이 빠진 표 · 「둘 다 0」에서 release / acquire 가 닿지 않는 까닭 · 그 까닭에 이은 「`seq_cst` 뿐」 · AArch64 의 답이 기본 타깃(armv8-a)에서만 그렇다는 것(armv8.3-a 에서는 `acquire` 읽기가 `ldapr`) · GCC 문서의 근거 문장 · 잠그지 않은 카운터의 `-O2` 가 「늘 맞는 값」처럼 읽히던 것 · 표의 범위보다 작게 적은 횟수(수천 · 수만) · 8번 정답이 UB 인 꼴까지 「늘」로 적은 것. 남은 약한 곳은 위 「확인하지 못한 것」 그대로이고, AArch64 에서 실제로 돌려 보지 못한 것이 가장 크다. 16바이트의 관찰은 이 PC 의 CPU 와 libatomic 14.2 에서만 본 것이다.
