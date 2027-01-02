# 로드맵의 새 주제 — language 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 29-interpreter-and-bytecode-vm — 인터프리터와 바이트코드 VM (2026-12-24)

### 범위

- 트리를 걸으며 평가하기(후위 순회 · 중간 값과 제어 흐름이 호스트에 얹힌다), 환경 사슬과 클로저를 인터프리터가 드는 법(호출의 부모 = 만들어진 자리의 환경), 번역(같은 순회로 명령을 적는다 · 이름 → 칸 번호 · 뒤채움), 스택 기계의 실행 루프와 프레임, 스택 기계에서 클로저(상자와 Lua의 업밸류 · Java의 값 복사는 가리킴), 가르기의 비용(switch · computed goto)과 레지스터 기계, 실행 전 검증(없는 이름 · 스택 깊이).
- 한 편으로 썼다(나누지 않음). 범위의 세 덩어리가 같은 작은 언어 하나를 두 방식으로 돌리는 실험으로 이어져, 나누면 실험과 질문이 갈린다.
- 읽는 자리는 04 뒤, 05 앞이다. 폴더 번호는 29라 커리큘럼 6.1 소절의 28 뒤에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 28 → 29). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항 — 자료는 질문의 몸 안에) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 9개 + 새 질문 1 + 통합) · `metadata.md`. 초안 날짜는 쓴 날(한국 시각 2026-12-24)이다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 트리 워킹 · tree-walk · computed goto · 디스패치 루프 · 업밸류 · 레지스터 기계 · 스택 프레임을 찾았다. 트리 워킹 평가 · 업밸류 · 레지스터 기계를 설명하는 글은 없었다.
- `language/01` 3절이 바이트코드 · 스택 머신 · 평가 루프 · computed goto를 한 대목으로 소개한다. 그 낱말은 다시 정의하지 않고 가리켰고, 이 글은 그 루프의 안(프레임 · 가르는 모양 · 실험)을 썼다.
- 다시 정의하지 않고 가리킨 것: 환경 레코드 · 스코프 체인 · Java 람다의 값 복사(`language/07`) · 심벌 테이블과 "해시 테이블의 스택"(`language/04`) · 재귀 하강과 호스트 스택(`language/03`) · 스택(`data-structure/03`) · 표현식 트리의 후위 순회(`data-structure/06`) · 호출 규약과 프레임(`architecture/10`) · 분기 예측(`architecture/18`) · 캐시 지역성(`architecture/11`) · 클래스 파일과 판 오류(`language/28`) · JIT(`language/23`) · GIL(`language/15`) · 방문자 패턴(`software-design/27`).
- 루프 변수의 캡처(마지막 값만 본다)는 `language/04` · `07`의 장애 절에 있어 쓰지 않았다. 바이트코드 사이에 스레드가 바뀌는 문제는 `language/15`에 있어 가리키기만 했다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다(HTML은 글자만 뽑아, PDF는 `pdftotext`로).

- Crafting Interpreters 웹판 — "A Map of the Territory"(2.2.2 트리 워킹 · VM의 뜻) · "Evaluating Expressions"(후위 순회) · "Statements and State"(8.5 환경의 `enclosing`) · "Functions"(10.6 클로저) · "Resolving and Binding"(hops · 한 번만 푼다) · "Chunks of Bytecode"(14.1.1 트리의 지역성) · "A Virtual Machine"(가르기 · 레지스터 기반 바이트코드 노트) · "Calls and Functions"(24.3 호출 프레임 · `FRAMES_MAX`) · "Closures"(25.2 업밸류와 한 번 훑는 번역기). <https://craftinginterpreters.com/contents.html>
- "The Implementation of Lua 5.0" — 5절(업밸류의 열림 · 닫힘 · 변수마다 하나) · 7절(레지스터 기계 · 명령 35종 · 4바이트 · Lua 4.0의 49종 · 그림 10의 시간). <https://www.lua.org/doc/jucs05.pdf>
- Python 3.12 문서 — `dis`(셀 관련 명령 · 구현 세부 경고) · 데이터 모델(`__closure__` · `cell_contents`) · import 시스템(5.4.6 캐시된 바이트코드) · `importlib`(`MAGIC_NUMBER`) · `marshal`(경고) · What's New 3.11("Inlined Python function calls") · 3.12(`sys.setrecursionlimit`).
- CPython v3.12.3 `Python/ceval_macros.h`(`USE_COMPUTED_GOTOS` · `DISPATCH_GOTO`). `Python/ceval.c`도 받아 두었으나 글의 근거로 쓰지 않았다.
- JVMS SE 21 — 2장(2.5.2 · 2.6 · 2.6.2) · 4장(4.7.3의 `max_stack` · 4.10 첫머리). 3장도 받아 두었으나 쓰지 않았다.
- GCC 13.3 설명서 6.3 "Labels as Values". <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Labels-as-Values.html>
- Ertl · Gregg(JILP 2003)와 Rohou · Swamy · Seznec(CGO 2015) — 둘 다 **초록과 들머리만** 읽고 그 문장만 옮겼다.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64 · i7-13700HX(절전 설정) · 일반 사용자, 2026-12-24.

- Mini(Java 한 파일 · Temurin 21.0.5): `demo`(스택 추적 · 카운터 · 번역 결과) · `dynamic`(호출 환경의 부모를 바꾼 판) · `count`(일의 양) · `deep`(기본 스택으로 3회, `-Xss64m`으로 1회) · `verify` · `time`(fib(27) · loop(3e6) 8회씩 두 번).
- 세 실행기(C 한 파일 · gcc 13.3.0 `-O2`): N = 1000만으로 3회 × 5라운드, N = 1억으로 1회 × 5라운드, 세는 판(`-DCOUNT`)으로 반복 한 번의 노드 방문 14 · 명령 17을 확인.
- CPython 3.12.3: 카운터의 `dis` · `__closure__`, `.pyc`의 앞 2바이트 바꾸기(소스 없이 · 소스와 함께), `for` 문과 `sum(range)` 각 5회, 재귀 상한(기본 1000 · 100만으로 올린 뒤 깊이 200000).
- 돌렸으나 싣지 않은 것: Mini를 `-Xint`로 돌린 시간(fib(22)에서 트리 약 3.4초, VM 약 0.2초). 트리 평가기의 패턴 매칭 `switch`가 해석 모드에서 유난히 느린 탓으로 보이나 까닭을 확인하지 않아 글에 넣지 않았다.
- 돌리지 못한 것: Lua의 업밸류와 레지스터 기계(논문 인용), JVM 검증기의 거절(명세 인용), 분기 예측 실패 수의 계측(`perf` 없이 시간만 쟀다).
- 시간의 크기는 PC의 절전 상태에 묶인 값이라 글에는 범위와 비율만 읽으라고 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/language/01-compile-interpret-jit/2-summary.md` — "관련 주제·근거"의 후속(이 영역)에: `[29-interpreter-and-bytecode-vm](../29-interpreter-and-bytecode-vm/2-summary.md) — 평가 루프의 안: 프레임 · 가르기 · 클로저`. 본문 3절의 "평가 루프는 … 꺼내기 → 분기 → 실행을 반복한다" 대목이 이 주제로 이어진다.
- `cs/language/04-semantic-analysis-and-scopes/2-summary.md` — "관련 주제·근거"의 후속에: `29 — 스코프 체인이 실행 때의 환경 사슬과 칸 번호로 바뀌는 과정`.
- `cs/language/07-scope-closures-first-class-functions/2-summary.md` — "관련 주제·근거"에: `29 — 인터프리터와 VM이 클로저를 드는 법(환경 · 상자 · 업밸류)`.
- `cs/language/03-parsing-grammars-ast/2-summary.md` — 장애 1(깊은 중첩) 뒤의 관련 주제에: `29 — 트리 평가기도 같은 까닭으로 호스트 스택에 묶인다`.
- `cs/language/22-ir-and-optimization/2-summary.md` · `23-jit-tiered-compilation-and-warmup/2-summary.md` — 선행 목록에: `29 — 최적화 전의 실행(인터프리터)`.
- `cs/language/28-bytecode-reading-and-asm/2-summary.md` — 관련 주제에: `29 — 스택 기계와 검증이 지키는 것(스택 깊이)`.

### 확인하지 못한 것

- Ertl · Gregg와 Rohou 외의 본문 수치(구성별 표)는 읽지 않았다. 글에는 초록의 문장만 있다.
- "JVM · CPython이 스택 기계"는 `language/01`의 서술과 JVMS 2.6.2(피연산자 스택) · `dis` 문서의 명령 설명에 기댔다. CPython을 스택 기계라고 부르는 문장을 문서에서 따로 찾지는 않았다.
- Mini의 시간이 트리와 VM에서 비슷한 까닭(JIT · `Long` 박싱)은 해석이고 계측하지 않았다 — 글에도 해석이라고 적었다.
- 기본 스택 크기의 JVM에서 트리 평가기가 죽는 깊이(300과 1000 사이)는 이 구현 · 이 JDK의 값이다. 스택의 기본 크기 자체는 글에 적지 않았다.
- 같은 영역의 첫 묶음 브랜치가 따로 기록 글(`language.md`)을 만들었다면 병합 때 두 파일을 합쳐야 한다(이 브랜치에는 없었다).

### 출처 대조

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 90개로 나누어 2026-12-24에 원문을 새로 받아 대조했다(Crafting Interpreters 아홉 장 · Lua 5.0 논문 · Python 3.12 문서 · CPython v3.12.3 소스 · GCC 13.3 설명서 · JVMS SE 21의 2장과 4장 · 두 논문의 초록). 영문 인용은 원문과 글자가 같았다. 실험은 같은 코드로 다시 돌렸고 값 · 명령 수 · 노드 방문 수 · 오류는 글과 같았다. 시간은 비슷한 범위였다(C의 세 실행기 N = 1000만: 트리 1.015 ~ 1.090초 · `switch` 0.948 ~ 0.989초 · computed goto 0.481 ~ 0.528초, 파이썬 `for` 문은 0.999 ~ 1.226초로 글의 범위보다 조금 길었다). 고친 것은 여덟이다: ① "번역기는 없는 이름을 실행 전에 잡는다"는 일반 규칙이 아니었다(CPython과 clox는 실행 때에야 안다) — Mini의 이야기로 좁히고 반례를 돌려 적었고 질문 9의 조건도 분명히 했다 ② 파이썬 반복문의 "명령 7개"는 `dis`에 보이는 수이고 3.12가 실제로 가르는 수는 6이다 ③ VM의 해시 조회 0은 센 값이 아니라 코드에 해시 맵이 없다는 뜻이다(질문 4에서도 바로잡음) ④ CPython이 바이트코드를 검증하지 않는다는 문장에 직접 근거(`bogus_code_obj.py`)를 달았다 ⑤ `Unsupported class file major version`은 JVM이 아니라 바이트코드를 읽는 라이브러리의 오류다(`language/28`) ⑥ 단계 학습 Q4의 바꾼 질문(`1 + 2 * 3`)의 답이 틀렸다 — 그 식에는 이름도 제어 흐름도 없다 ⑦ 단계 학습 Q1의 "괄호 식"은 괄호만으로는 트리가 깊어지지 않을 수 있어 중첩된 덧셈으로 바꿨다 ⑧ 커리큘럼 줄이 `RecursionError`를 트리 평가기의 것으로 적었다.

남은 약한 곳: Mini의 시간이 두 방식에서 비슷한 까닭은 여전히 해석이다. Lua의 업밸류와 레지스터 기계, JVM 검증기의 거절은 돌려 보지 않고 인용만 했다. 두 논문은 초록과 들머리만 보았다. computed goto의 약 2배는 CPU 한 대 · 컴파일러 하나 · 반복문 하나의 값이다.

## 30-ffi-abi-and-language-interop — FFI · ABI · 언어 사이의 호출 (2026-12-24)

### 범위

- C ABI가 공용어인 까닭(이름 맹글링 · 호출 규약 · 구조체의 배치), 런타임이 C 함수를 부르는 길 셋(미리 만든 접착 코드 · 실행 중에 꾸미는 호출 · 같은 ABI로 직접), 값 옮기기와 검사되지 않는 선언, 소유권의 경계(빌려준다 · 넘겨준다 · 복사해 준다 · 콜백), GC와의 경계(핸들 · 고정 · 힙 밖 메모리), 스레드와 런타임의 경계(GIL · 세이프포인트 · 고루틴 스택), 경계를 넘지 못하는 예외 · panic과 호출 한 번의 값.
- 읽는 자리는 13 뒤, 14 앞이다. 커리큘럼 6.3(메모리 관리) 소절의 13 뒤에 줄을 두었고 요지 칸에 읽는 자리를 적었다. 등급은 심화로 적었다(분석의 등급 B). 영역 README는 생성기로 다시 만들었다(초안 29 → 30).
- 파일: `1-question.md`(10문항 — 자료는 질문의 몸 안에) · `2-summary.md`(452줄) · `3-answer.md` · `4-study.md`(절 10개 + 새 질문 1 + 통합) · `metadata.md`. 초안 날짜는 쓴 날(한국 시각 2026-12-24)이다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 FFI · JNI · ctypes · cgo · Panama · foreign function · `extern "C"`를 찾았다. `cs/`에는 FFI를 설명하는 글이 없고 언급만 있었다(가장 많은 곳이 `architecture/09` 6절의 JNI `.so`와 아키텍처).
- `playground/python/python-advanced/05-ctypes-basics`가 `ctypes`의 문법(로드 · `argtypes` · 타입 표 · 구조체 · 포인터 · 콜백)을, `playground/rust/rust-systems/03-ffi-c-calling`이 Rust의 `extern "C"` · `CString` · `CStr` · `#[no_mangle]`을 다룬다. 이 글은 문법을 다시 적지 않고 두 편을 가리켰다. 겹치는 사실(반환 타입의 기본값 · 콜백 객체의 참조)은 실험과 장애의 재료로만 짧게 썼다.
- 다시 정의하지 않고 가리킨 것: ABI · 호출 규약(`architecture/10`) · 심볼 · 동적 로더 · `dlopen`(`os/29`) · 네 가지 메모리 관리 모델과 GC 루트(`language/09`) · 객체를 옮기는 수집기와 STW(`language/10`) · GIL(`language/15`) · 미정의 동작(`language/20`) · 힙 밖 누수를 찾는 법(`reliability/37`) · RSS와 `OOMKilled`(`os/13`) · `hs_err_pid`(`os/09`) · JNI `.so`와 아키텍처(`architecture/09`).
- `language/15` 실험 1이 "C 확장이 GIL을 놓으면 스레드로 빨라진다"를 이미 보인다. 이 글의 실험 E는 같은 C 함수를 GIL을 놓는 로더와 놓지 않는 로더로 불러 "경계에서 놓는가"만 다르게 한 것이다.
- 아키텍처가 다른 `.so`를 올려 나는 `UnsatisfiedLinkError`, glibc 판 · musl 문제는 `architecture/09` · `os/29`에 있어 장애로 다시 쓰지 않고 적용 7에서 가리켰다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다(HTML은 글자만 뽑아, PDF는 `pdftotext`로).

- libffi README(3.8.3) — "What is libffi?"(FFI의 뜻 · 가장 아래층 · 위층이 값 변환을 맡는다). <https://github.com/libffi/libffi/blob/master/README.md>
- Python 3.12 문서 — `ctypes`(반환 타입의 기본값 · `CDLL`과 `PyDLL`의 GIL · 콜백 객체의 참조 경고 · `c_char_p` 반환의 변환 · `faulthandler`) · Python/C API `init`(GIL을 가진 스레드만 객체를 만진다 · `Py_BEGIN_ALLOW_THREADS`) · `intro`(새 참조 · 빌린 참조) · `memory`(C 할당기와 섞지 말 것).
- CPython v3.12.3 `Modules/_ctypes/callproc.c`(`ffi.h` · `ffi_call`) · `callbacks.c`(`Py_ffi_closure_free` · `PyGILState_Ensure`).
- JNI 명세(JDK 21) — Design Overview(지역 · 전역 참조 · 지역 참조의 구현 · 배열 접근과 고정 · 예외 처리) · Functions(`GetPrimitiveArrayCritical`).
- JEP 454(FFM API, JDK 22) · JEP 442(Third Preview, JDK 21 — 상태 줄만) · JEP 472(JDK 24 — 상태 줄과 경고의 예) · `java.lang.foreign.Arena` API 문서(JDK 21). `Linker` API 문서도 받아 두었으나 글의 근거로 쓰지 않았다.
- OpenJDK jdk-21-ga `globalDefinitions.hpp`(`JavaThreadState`의 주석) · `safepoint.cpp`(세이프포인트로 모으는 다섯 경우의 주석).
- Go 1.27.1 `src/cmd/cgo/doc.go`(`C.CString` · "Passing pointers") · `src/runtime/cgocall.go`(머리 주석) · `src/runtime/pinner.go`(`Pinner`의 주석).
- The Rust Reference(저장소의 `external-blocks.md` · `type-layout.md` · `panic.md`) · "Announcing Rust 1.81.0".
- System V AMD64 ABI Draft 0.99.6 3.1.2 "Aggregates and Unions" · Itanium C++ ABI 5.1.2 "General Structure".

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64 · i7-13700HX(절전 설정) · glibc 2.39 · 일반 사용자, 2026-12-24. 코드는 저장소 밖 임시 자리에 두었다.

- gcc · g++ 13.3.0: `add` 한 줄을 C · C++ · `extern "C"` C++로 컴파일한 심볼, C 호출자와의 링크 실패 · 성공.
- CPython 3.12.3 `ctypes` + C 공유 라이브러리 하나(`-O2 -shared -fPIC`): 구조체의 배치(정렬 · `_pack_ = 1`) · 반환 타입 없는 포인터(기본 실행과 `-X faulthandler`) · 1 MiB × 200의 누수와 해제(RSS · `tracemalloc`) · 콜백 객체를 변수에 두지 않은 경우(3회) · `CDLL`과 `PyDLL`로 `spin(500)` × 4 스레드(3회).
- Go 1.27.1 cgo: 문자열 왕복 · 고정하지 않은 포인터의 panic · `runtime.Pinner` · `GODEBUG=cgocheck=0` · Go 호출과 cgo 호출의 시간(2000만 번 × 3회).
- Temurin 25.0.1 `-Xmx32m`: FFM으로 `strlen` 부르기 · 힙 밖 256 MiB를 채우고 아레나 닫기 · 닫은 뒤의 접근. 같은 소스를 Temurin 21.0.5로 컴파일하면 미리 보기 API라는 오류가 났다.
- rustc 1.92.0 `-O`: `extern "C"` 함수 안의 panic과 `catch_unwind`.
- 돌렸으나 싣지 않은 것: `struct.calcsize('@cdi')`가 20인 것(`struct` 모듈은 끝의 패딩을 넣지 않는다 — 이 글의 범위 밖).
- 돌리지 못한 것: JNI(지역 · 전역 참조 · critical 구간 · 대기 중인 예외 — 명세 인용), HotSpot의 세이프포인트와 네이티브 스레드(소스의 주석 인용), CPython C 확장을 직접 짓는 것(문서 인용), Windows의 `long` 폭(JEP 인용).
- 콜백 실험의 "다른 함수가 불렸다(1020)"는 이 환경에서 세 번 같았지만 정해진 동작이 아니다. 글에도 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/language/13-language-memory-model/2-summary.md` — "관련 주제·근거"의 후속에: `[30-ffi-abi-and-language-interop](../30-ffi-abi-and-language-interop/2-summary.md) — 읽는 차례의 다음: 언어의 경계에서 메모리와 스레드의 규칙이 끊기는 자리`.
- `cs/language/09-memory-management-models/2-summary.md` — "관련 주제·근거"의 후속에: `30 — 네 모델이 경계에서 만날 때(누가 푸나 · 핸들 · 고정)`.
- `cs/language/15-gil-and-runtime-constraints/2-summary.md` — 실험 1 뒤나 "관련 주제·근거"에: `30 — 네이티브 호출이 GIL을 놓는 자리와 놓지 않을 때의 모습`.
- `cs/architecture/10-calling-convention-and-stack-frame/2-summary.md` — "관련 주제·근거"의 후속에: `language/30 — ABI가 언어 사이의 공용어로 쓰이는 자리`.
- `cs/os/29-linking-and-loading/2-summary.md` — 적용 5 "앱 런타임에서 보이는 모습" 뒤의 관련 주제에: `language/30 — 불러온 뒤의 문제(선언 · 소유권 · GC)`.
- `cs/architecture/09-isa-and-machine-code/2-summary.md` — 6절(JNI 네이티브 라이브러리)의 관련 주제에: `language/30`.
- `cs/reliability/37-memory-leak-and-heap-analysis/2-summary.md` — 장애 2(힙은 정상인데 RSS만 우상향)의 원인 줄 근처 관련 주제에: `language/30 — 경계에서 잃어버린 네이티브 메모리가 생기는 까닭`.
- `playground/python/python-advanced/05-ctypes-basics/2-summary.md` · `playground/rust/rust-systems/03-ffi-c-calling/2-summary.md` — "관련 자료"에: `cs/language/30 — 문법 뒤의 원리(ABI · 소유권 · 런타임의 경계)`.

### 확인하지 못한 것

- JNI의 동작(등록부 · 고정이냐 복사냐 · critical 구간의 GC 미룸)은 명세의 문장이고 HotSpot에서 재 보지 않았다. 장애 4의 "JVM에서 GC가 미뤄질 수 있다"는 명세의 "a VM may temporarily disable garbage collection"에 기댔다.
- "네이티브 안의 스레드는 돌아올 때 멈춘다"는 jdk-21-ga 소스의 주석에 기댔다. 다른 판의 구현은 보지 않았다.
- cgo 호출의 약 40배는 PC 한 대 · Go 판 하나 · 아주 작은 함수의 값이다. 시간이 어디에 드는지(`entersyscall` · 스택 바꾸기)는 소스 주석이 말하는 차례이고 프로파일로 나눠 재지 않았다.
- 해결하는 문제 절에서 "파이썬 · JVM · Go의 라이브러리 가운데 **많은 것**이 속은 C · C++ · Rust"라던 말은 뒷받침할 출처가 없어 "그런 것이 있다"로 낮췄다. 얼마나 많은지는 확인하지 못했다.
- libffi README는 받은 날의 `master`다(3.8.3이라고 적혀 있다). 태그를 고정해 받지 않았다.
- The Rust Reference도 저장소 `master`의 글이다. `#[unsafe(no_mangle)]` · `unsafe extern`은 2024 에디션의 표기다.

### 출처 대조

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 110개로 나누어 2026-12-24에 원문을 새로 받아 대조했다(libffi README · Python 3.12 문서 넷 · CPython v3.12.3 소스 둘 · JNI 명세 둘 · JEP 442 · 454 · 472 · `Arena` 문서 · jdk-21-ga 소스 둘 · Go 1.27.1 소스 셋 · Rust Reference 셋 · Rust 1.81.0 발표 · System V ABI · Itanium C++ ABI). 영문 인용은 모두 원문과 글자가 같았다. 실험은 같은 코드로 전부 다시 돌렸고 값과 오류가 글과 같았다(`PyDLL` 쪽 `ticks`는 4 ~ 5, Go 호출 2.52 ~ 2.91 ns, cgo 호출 105.31 ~ 108.03 ns, `lib_name()`의 값은 실행마다 다름).

고친 것은 열아홉이다.

- 틀렸던 것: ① 지우지 않은 JNI 전역 참조를 "힙은 평평한데 RSS만 오르는" 까닭으로 든 것(자바 객체를 붙잡으므로 힙이 오른다 — 정리 글 장애 2 · 정답 10) ② JVM 안에서 panic이 중단되면 `hs_err` 파일이 남는다는 것(`abort()`를 부르는 C 함수를 Temurin 25.0.1에서 불러 보니 134로 끝나고 파일이 없었다) ③ 주소의 위 32비트가 0이면 잘려도 온전하다는 것(부호 있는 `int`라 2 GiB 아래여야 한다 — `0x90000000`이 음수가 되는 것을 확인) ④ "네이티브 호출이 도는 동안" GC가 미뤄진다는 것(6절과 어긋난다. critical 구간에서만이다) ⑤ 질문 1의 "둘째 링크"(자료에 링크는 하나뿐이다).
- 출처보다 더 말했던 것: ⑥ critical 구간에서 금지되는 시스템 콜의 범위와 그 까닭 ⑦ 고정하면 GC가 막힌다(JDK 22부터 G1은 영역만 고정한다 — JEP 423을 새로 달았다) ⑧ 문자열을 넘기면 복사가 일어난다(`ctypes`의 `bytes`는 포인터를 그대로 준다) ⑨ 심볼 테이블에는 이름과 주소뿐이다 ⑩ Rust 기본 표현의 보장이 둘이다(구조체의 필드가 겹치지 않는 것도 있다) ⑪ 라이브러리 가운데 "많은 것" ⑫ C 심볼의 이름이 소스 그대로다(리눅스로 좁혔다).
- 빠졌던 것: ⑬ 13바이트 배치에서 C가 버퍼 밖까지 읽는 것 ⑭ 콜백 실험에서 `i`가 늘 999인 까닭 ⑮ 반환 타입만 적으면 넘길 때 다시 깎이는 것(그렇게 돌리면 139로 죽는다) ⑯ `cgocheck=1`이 위반을 전부 잡지는 않는 것.
- 그 밖에 작은 말 셋: 예외가 던져지는 때(네이티브 메서드가 돌아간 뒤) · 종료 코드 134 · 139를 "네이티브 쪽"으로 단정한 것 · 재현되지 않는 스택 추적의 줄 수.

남은 약한 곳: JNI의 동작과 HotSpot의 세이프포인트는 여전히 돌리지 않고 명세 · 소스 주석 · JEP에 기댔다. "C가 공용어인 까닭은 가장 적게 약속하기 때문"은 출처의 문장이 아니라 해석이다. cgo의 약 40배는 PC 한 대의 값이고, 시간이 어디에 드는지는 재지 않았다.

## 31-webassembly-and-sandboxed-runtimes — WebAssembly와 격리 런타임 (2026-12-31)

### 범위

- 격리를 코드의 형식에 두는 방식(네이티브 플러그인 · 프로세스와의 비교), 모듈과 검증, 선형 메모리(주소 = 배열의 번호 · 경계 밖은 트랩, 안은 조용하다), 코드와 호출 스택이 메모리 밖에 있는 것과 표를 거치는 간접 호출, import와 호스트 함수(값은 숫자와 메모리의 복사 · Component Model은 한 문단), 능력 기반 권한(WASI 0.1의 preopen · 0.2 · 0.3은 판과 모양만), 호스트가 맡는 것(시간 · 메모리 · 런타임의 버그), 플러그인 경계를 정하는 차례.
- 격리 실행의 런타임으로만 썼다. 브라우저에서 JS와 함께 쓰는 법, 툴체인(Emscripten · wasm-bindgen), WAT 문법, Wasm GC · 스레드 · SIMD는 쓰지 않았다.
- 읽는 자리는 24 뒤, 25 앞이다. 커리큘럼 6.3b 소절의 25 뒤에 줄을 두고 요지 칸에 읽는 자리를 적었다. 등급은 심화(분석의 등급 B). 영역 README는 생성기로 다시 만들었다(초안 30 → 31).
- 파일: `1-question.md`(10문항 — 자료는 질문의 몸 안에) · `2-summary.md`(452줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`. 초안 날짜는 쓴 날(2026-12-31)이다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 WebAssembly · wasm · WASI를 찾았다. 걸린 것은 넷이고 모두 이름만 든다(`web-platform/16`의 한 줄 · `languages/web-api/README.md` · `languages/kotlin/syntax/README.md` · `playground/cse/16-plt`). 설명하는 글은 없었다.
- `security/32`가 커널 쪽의 격리(user namespace · capability · seccomp · gVisor · microVM)와 "남의 코드를 돌릴 때"의 차례를 다룬다. 이 글은 그것을 다시 쓰지 않고 가리켰다(프로세스 격리와의 비교 · 바깥에 한 겹 더 두기).
- 다시 정의하지 않고 가리킨 것: 스택 기계 · 실행 전 검증 · 믿을 수 없는 바이트코드(`language/29`) · 메모리 안전의 네 축(`language/20`) · 닫힌 세계(`language/24`) · 값 옮기기와 네이티브 호출(`language/30`) · 반환 주소 덮기와 완화책(`security/24`) · capability의 뜻(`security/15` 2절) · 리눅스 capability(`os/40` — 이름만 같다고 적음) · 주소 공간 · 페이지 폴트 · 파일 디스크립터 · IPC(`os/09` · `10` · `21` · `30`) · 플러그인의 의존 방향(`software-design/36`) · 혼동된 대리인(`ai-engineering/32`) · 나가는 요청의 허용 목록(`security/22`) · vtable(`language/17`).

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다(HTML은 글자만 뽑아).

- WebAssembly Core Specification Release 3.0(2026-12-11) — Introduction(Design Goals · 주석 1 · 2 · Security Considerations) · Overview(Concepts · Semantic Phases) · Structure의 Modules(Memories · Imports) · Execution의 Runtime Structure(host function · 쪽 크기) · Appendix의 Implementation Limitations. Types · Instructions의 실행 규칙 · Embedding 부록도 받아 두었으나 글의 근거로 쓰지 않았다.
- WebAssembly JavaScript Interface — 메모리 버퍼를 새로 고치는 절차 · "Error Condition Mappings to JavaScript".
- webassembly.org "Security" · "Wasm 3.0 Completed"(2025-09-17).
- wasi.dev — Introduction · Security · Roadmap. WASI 저장소 README와 `wasi-0.1` 가지의 `preview1/docs.md`(`path_open` · `fd_prestat_get`). `wasi-filesystem` README도 받아 두었으나 쓰지 않았다.
- Wasmtime 문서 — Security · Interrupting Wasm Execution · Tuning Wasmtime for Fast Instantiation. Wasmtime README도 받아 두었으나 쓰지 않았다.
- Component Model 문서 "Why the Component Model?".
- Node.js 문서 WASI — v18 문서와 최신 문서(Security 절은 최신 문서에만 있다).
- Go 블로그 "WASI support in Go" · Go 1.27.1 배포본의 `lib/wasm/go_wasip1_wasm_exec`.
- Envoy 문서 "Wasm" · Proxy-Wasm 규격 README.
- Lehmann · Kinder · Pradel(USENIX Security 2020) — **초록만**.
- 받지 못한 것: Haas 외 "Bringing the Web up to Speed with WebAssembly"(PLDI 2017 — 출판사 쪽이 403). 글에 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64 · i7-13700HX · 일반 사용자, 2026-12-31. 코드는 저장소 밖 임시 자리에 두었다.

- 이 PC에는 WAT를 바이너리로 바꾸는 도구도 Wasm 링커도 없다(`clang --target=wasm32`는 목적 파일까지만 만든다). 그래서 명령마다 바이트를 내는 작은 조립 함수를 Node 스크립트로 써서 모듈을 만들었다. 글의 `wat` 블록은 그 모듈을 사람이 읽는 꼴로 적은 것이다(출처를 대조할 때 `wabt` 묶음으로 번역해 문법과 검증을 확인했다).
- Node 18.19.1(V8 10.2): 검증이 거절하는 다섯 모듈 · 선형 메모리의 경계와 `grow` · 경계 안의 넘침(`is_admin`) · `call_indirect`의 형 검사 · import 없는 인스턴스화와 호스트 함수 · 끝없는 재귀 · 0으로 나누기 · Worker 안의 끝없는 반복(2회) · 본 스레드에서 부른 끝없는 반복(3초 뒤 밖에서 끝냄) · 인스턴스 1만 개와 `spawnSync('/bin/true')` 200번(3회) · 자란 메모리와 옛 뷰(번호로 쓰기와 `set`) · 적용 2의 `readGuestString` · 단계 학습의 바꾼 질문 둘(17바이트 · 2쪽 메모리).
- Go 1.27.1 `GOOS=wasip1` + Node `node:wasi`: preopen과 환경 변수를 주지 않은 실행과 준 실행. 질문 7의 프로그램도 따로 빌드해 두 실행의 출력을 확인했다.
- 돌리지 못한 것: Wasmtime(연료 · 에폭 · 가드 영역 · 풀링 할당기 — 문서 인용), Component Model과 WASI 0.2 · 0.3(문서 인용), Envoy의 Wasm 필터(문서 인용), C 컴파일러가 만든 모듈의 스택 넘침(손으로 쓴 `memory.copy`로 대신).
- 인스턴스와 프로세스의 시간 비교는 PC 한 대 · Node 한 판의 값이고, 프로세스 쪽에 Node가 자식을 띄우는 값이 섞여 있다. 글에도 그렇게 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/language/24-aot-native-image-and-startup/2-summary.md` — "관련 주제·근거"의 후속에: `[31-webassembly-and-sandboxed-runtimes](../31-webassembly-and-sandboxed-runtimes/2-summary.md) — 읽는 차례의 다음: 닫힌 세계를 격리에 쓰는 런타임`.
- `cs/language/29-interpreter-and-bytecode-vm/2-summary.md` — 장애 4(믿을 수 없는 바이트코드)의 대처 뒤나 "관련 주제·근거"에: `31 — 믿을 수 없는 코드를 받도록 설계한 바이트코드(검증 · 선형 메모리 · import)`.
- `cs/language/20-undefined-behavior-and-memory-safety/2-summary.md` — "관련 주제·근거"의 후속에: `31 — 샌드박스가 지키는 것은 호스트이고 게스트 안의 넘침은 남는다`.
- `cs/language/30-ffi-abi-and-language-interop/2-summary.md` — 적용 7("쓰지 않는 선택도 본다") 근처의 관련 주제에: `31 — 네이티브 의존성을 같은 프로세스 안에서 격리해 돌리는 길`.
- `cs/security/32-container-and-sandbox-isolation/2-summary.md` — 7절(샌드박스 런타임)이나 적용 4(남의 코드를 돌릴 때)의 관련 주제에: `language/31 — 커널이 아니라 코드의 형식에 둔 격리(Wasm)와 그 한계`.
- `cs/software-design/36-extension-points-and-plugins/2-summary.md` — "관련 주제·근거"에: `language/31 — 믿지 못하는 플러그인을 돌리는 경계`.
- `cs/security/15-access-control-models/2-summary.md` — 2절 capability 줄 근처의 관련 주제에: `language/31 6절 — capability를 파일 디스크립터로 구현한 예(WASI)`.
- `cs/web-platform/16-long-tasks-and-web-workers/2-summary.md` — WebAssembly를 든 줄 근처에: `language/31`(브라우저 밖의 쓰임이라는 점을 함께).

### 확인하지 못한 것

- Lehmann 외의 본문(공격 기법 · 표)은 읽지 않았다. 글에는 초록의 문장만 있다. "C의 스택 넘침이 옆의 자료를 덮는다"는 webassembly.org의 "user-addressable stack in linear memory"와 이 초록에 기댔고, C로 만든 모듈로 재현하지 않았다.
- Wasmtime이 페이지 폴트로 경계를 잡는 구체적인 방법(가드 영역의 크기 · 예약하는 주소의 폭)은 Security 문서의 한 문장만 보았다. 글에도 확인하지 않았다고 적었다.
- "게스트 언어의 패닉이 `unreachable` 트랩으로 끝나는 일이 많다"는 확인하지 못해 글에 `[?]`로 두었다.
- 명세의 Design Goals 인용 "memory-safe, sandboxed environment"는 원문에서 `memory-safe` 뒤의 주석 번호를 뺀 것이다.
- Node의 WASI가 빠져나갈 수 있다는 것은 Node 문서의 문장이고 빠져나가는 법을 돌려 보지 않았다.
- WASI 0.3의 상태는 wasi.dev Roadmap을 받은 날의 표다(0.3.0 · 0.3.1은 "Shipped", 0.3.2 뒤는 "Planned"로 적혀 있었다 — 표가 날짜보다 늦게 고쳐졌을 수 있다).

### 출처 대조

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 110개로 나누어 2026-12-31에 원문을 새로 받아 대조했다(Core Specification 3.0의 다섯 쪽 · JS API 명세 · webassembly.org 두 글 · wasi.dev 세 쪽 · WASI 0.1 `docs.md` · Wasmtime 문서 셋 · Component Model 문서 · Node 문서 · Go 블로그와 Go 1.27.1 소스 · Envoy 문서 · Proxy-Wasm README · Lehmann 외의 초록). 영문 인용은 원문과 글자가 같았다. 실험은 같은 코드로 전부 다시 돌렸고 값과 오류가 글과 같았다(인스턴스 하나 12.5 ~ 15.0 us, 프로세스 하나 2731 ~ 2981 us, 약 183 ~ 223배). 모듈 꼴의 `wat` 블록 아홉은 `wabt`로 번역해 모두 검증을 지났다.

고친 것은 일곱이다. ① 코어 모듈의 함수가 주고받는 형이 "정수와 실수뿐"이라는 것(128비트 벡터와 참조도 있다 — `externref`를 받아 돌려주는 모듈로 확인. 정리 글 5절 · 정답 6 · 단계 학습) ② 게스트가 할 수 있는 일을 닫힌 목록으로 적으며 전역 변수를 뺀 것 ③ 실험 D의 `Invalid argument`와 `Connection refused`가 어디에서 온 오류인지 적지 않은 것(앞은 Go가 맞는 preopen을 못 찾아 디스크립터 -1로 부른 결과, 뒤는 Go의 흉내 네트워크다. 디스크립터에 `../../etc/passwd`를 바로 주면 Node가 `notcapable`로 거절한다) ④ 질문 7의 코드에 `version`이 없어 Node 20 이상에서 돌지 않는 것 ⑤ 형이 같은 다른 함수로 바꿔 부르기를 인용으로만 둔 것(돌려 보니 777) ⑥ 정답 5의 "게스트가 쓸 수 있는 곳은 선형 메모리뿐" ⑦ 정답 10의 제목이 다섯을 넷으로 센 것.

남은 약한 곳: Wasmtime · Component Model · Envoy는 여전히 문서 인용뿐이다. C로 만든 모듈의 스택 넘침은 재현하지 않았고, 게스트 언어의 패닉이 `unreachable`로 끝난다는 줄은 `[?]`로 남아 있다.

## 32-static-analysis-and-dataflow — 정적 분석과 데이터 흐름 (2026-12-31)

### 범위

- 분석이 보는 표현의 층(글자 · AST · 스코프 · 타입 · 제어 흐름 · 데이터 흐름 · 호출 그래프와 별칭), 데이터 흐름 분석의 틀(추상 값 · 전달 함수 · 합류 · 고정점 · 끝나는 까닭), 앞 · 뒤와 may · must, 정밀도의 축(차례 · 경로 · 호출 문맥 · 별칭 · 부를 대상 · 테인트 추적), 도구마다 고른 틀리는 방향(최적화 · 검증기 · 확정 대입 · 결함 찾기 도구 · TypeScript · soundy), 경고와 "0건"을 읽는 법.
- 분석이 무엇을 보는가만 썼다. 쓰는 쪽(게이트 · 베이스라인 · 억제 주석의 운용 · SAST 도입)은 쓰지 않고 `engineering-practice/14` · `15`를 가리켰다.
- 읽는 자리는 04 뒤, 05 앞이다(29와 같은 자리). 커리큘럼 6.1 소절의 29 뒤에 줄을 두고 요지 칸에 읽는 자리를 적었다. 등급은 심화(분석의 등급 B). 영역 README는 생성기로 다시 만들었다(초안 31 → 32).
- 파일: `1-question.md`(10문항 — 자료는 질문의 몸 안에) · `2-summary.md`(451줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 없음) · `metadata.md`. 초안 날짜는 쓴 날(2026-12-31)이다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 데이터 흐름 분석 · 제어 흐름 그래프 · 기본 블록 · 라이스 · 건전 · 추상 해석을 찾아 걸린 글의 해당 절을 읽었다. 겹치는 곳이 넷이라 범위를 좁혔다.
- `algorithm/41` 4 · 5절과 적용 2 — 라이스 정리, 오탐 · 미탐의 표와 건전 · 완전의 뜻, javac 확정 대입 실험(`n > 0` / `n <= 0`), 도구를 고르는 법. 이 글은 증명과 정의를 다시 쓰지 않고 가리켰다. javac는 표의 한 줄(같은 `flag`로 두 번 갈리는 꼴)로만 다시 돌렸다. 더미 초기화가 누락을 가린다는 것도 그 글을 가리켰다.
- `language/22` 1 · 3절 — 기본 블록 · CFG의 정의, 데이터 흐름 분석의 한 문단(살아 있는 변수 · 상수 전파 · 작업 목록), SSA. 이 글은 정의를 가리키고 그 글에 없는 부품(격자 · 전달 함수 · 합류 · may와 must · 끝나는 까닭)과 정밀도의 축을 썼다.
- `engineering-practice/14` · `15` — 정적 분석의 운용(게이트 · 베이스라인 · SAST의 소음). 쓰지 않았다.
- 다시 정의하지 않고 가리킨 것: AST(`language/03`) · 심벌 테이블과 스코프(`language/04`) · 타입 검사와 추론(`language/05`) · 동적 디스패치(`language/17`) · 탈출 분석(`language/12`) · 검증기의 흐름 분석(`language/28` · `29`) · LTO(`language/25`) · 닫힌 세계와 리플렉션 설정(`language/24`) · ASan(`language/20`) · 부분 순서(`math/03`) · 큐 · 그래프 · 비트 집합(`data-structure/04` · `08` · `18`) · 강한 연결 요소(`algorithm/18`) · 커버리지(`testing/16`) · 순환 복잡도(`software-design/52`) · 형에 불변식 넣기(`software-design/24`) · 인젝션의 흐름(`security/18`) · CSP(`security/19`).

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다(HTML · PDF는 글자만 뽑아).

- Møller · Schwartzbach, *Static Program Analysis*(2026-10-15 판 PDF) — 1.1 ~ 1.3절, 2.4 · 2.5절, 3.5절, 4.1절과 4.4절의 고정점 정리, 5.1 · 5.3 · 5.8 · 5.9절, 6.2절 들머리, 7장 들머리와 7.2절, 8.2절, 10.5절, 11장 들머리와 11.1절, 12장 들머리. 9장(IFDS · IDE)과 12장 본문은 읽지 않았다.
- Livshits 외 "In Defense of Soundiness: A Manifesto" — 저자가 올린 원고 PDF와 soundiness.org 첫 쪽. CACM에 실린 판은 열지 않았다.
- JLS SE 21 — 16장 들머리, 14.22절.
- GCC 13.3 문서 — Warning Options의 `-Wuninitialized` · `-Wmaybe-uninitialized`, Static Analyzer Options의 `-fanalyzer`.
- Clang 문서 "Clang Static Analyzer"(첫 문단) · clang-analyzer.llvm.org 첫 쪽(받아 두었으나 글에 쓰지 않음).
- TypeScript Handbook "Narrowing"(Control flow analysis 절) · 위키 "TypeScript Design Goals" · 이슈 #9998 본문(GitHub API로).
- ESLint 문서 Custom Rules · Code Path Analysis(최신 판).
- CodeQL 문서 "About data flow analysis".
- Go 1.27.1 배포본 `src/cmd/vet/doc.go` · Go 명세(받아 두었으나 글에 쓰지 않음).
- 받지 못한 것: Distefano 외 "Scaling Static Analyses at Facebook"(CACM — 403). 글에 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64 · i7-13700HX · 일반 사용자, 2026-12-31. 코드는 저장소 밖 임시 자리에 두었다.

- ESLint 6.4.0 + Node 18.19.1: 한 파일에 규칙 다섯(`eqeqeq` · `no-unused-vars` · `no-unreachable` · `no-eval` · `no-undef`) · 같은 파일의 `price`가 `NaN` · 질문 2의 파일과 단계 학습의 바꾼 질문(`var e = eval; var f = e;`)도 따로 돌렸다. 이 PC의 ESLint는 2019년 판이다 — 인용한 문서는 최신 판이라 글에 그렇게 적었다.
- TypeScript 7.0.2(`tsc --strict`) + Node 18.19.1: `TS2454`(대입 전 사용) · 호출 뒤에도 남는 좁히기와 배열 번호 접근(오류 0개 → 실행 중 `TypeError` 둘) · `--noUncheckedIndexedAccess`의 `TS2532` · 전역 변수 비교의 `TS2367` · 지역 상수로 옮긴 `greet`.
- 직접 쓴 `MiniFlow.java`(OpenJDK 21.0.5): 작업 목록의 계산 차례(노드 6개에 11번) · 합류 셋 × 프로그램 둘(여섯 줄). 단계 학습의 바꾼 질문 둘(두 번째 조건을 `!flag`로 · 첫 줄을 `conn = open()`으로)도 고쳐 돌렸다. 낙관적 합류는 일부러 틀리게 만든 것이다(격자의 합류가 아니다).
- gcc 13.3.0 · clang 18.1.3: 초기화 경고 세 함수 × 최적화 수준 · `-Wconditional-uninitialized` · `-fanalyzer` · `clang --analyze` · `-Werror`의 오류 글. `javac` 21.0.5로 같은 꼴의 메서드.
- gcc 13.3.0 `-fanalyzer`: 이중 해제를 같은 파일 · 다른 파일 · `-flto`로.
- 돌리지 못한 것: CodeQL(문서 인용) · `go vet`(문서 인용) · 리플렉션으로 불리는 클래스에 대한 미사용 코드 검사(장애 4) · 문맥 민감 분석과 별칭 분석(책의 예를 인용) · 넓히기.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/language/04-semantic-analysis-and-scopes/2-summary.md` — "관련 주제·근거"의 후속에: `[32-static-analysis-and-dataflow](../32-static-analysis-and-dataflow/2-summary.md) — 읽는 차례의 다음(29와 나란히): 심벌 테이블 위에서 도는 분석이 무엇을 보고 어디서 틀리나`.
- `cs/language/22-ir-and-optimization/2-summary.md` — 3절(데이터 흐름 분석)의 끝이나 "관련 주제·근거"에: `32 — 틀의 부품(추상 값 · 합류 · 고정점)과 may · must, 정밀도의 축`.
- `cs/language/05-type-systems/2-summary.md` — "관련 주제·근거"에: `32 — 타입 검사에 실행의 차례를 들이는 것(좁히기)과 건전하지 않은 타입 검사`.
- `cs/algorithm/41-computability-and-halting/2-summary.md` — 5절(건전성 vs 완전성)이나 적용 2의 끝에: `language/32 — 근사를 실제로 만드는 법(합류)과 도구마다 고른 방향`.
- `cs/engineering-practice/14-quality-standards/2-summary.md` — 정적 분석을 정의한 줄 근처의 관련 주제에: `language/32 — 분석기가 보는 것과 헛경고가 생기는 자리`.
- `cs/engineering-practice/15-security-standards/2-summary.md` — SAST의 "흔한 오해" 줄 근처에: `language/32 적용 3 — "0건"을 읽는 법`.
- `cs/security/18-injection/2-summary.md` — 데이터 흐름 분석을 든 줄(104줄 근처)에: `language/32 4절 — 테인트 추적과 함수를 넘는 흐름`.
- `cs/language/12-object-layout-and-allocation-reduction/2-summary.md` — 탈출 분석 줄의 "분석 일반은 22" 옆에: `· 32`.

### 확인하지 못한 것

- Kildall(1973) · Kam과 Ullman(1977) · Cousot 부부의 논문은 읽지 않았다. 책이 그렇게 적은 것을 옮겼고 글에도 직접 읽지 않았다고 적었다.
- Livshits 외는 저자 원고로 읽었다. CACM에 실린 판과 글자가 같은지 대조하지 않았다. 원고의 표(언어마다의 무시하는 기능)는 글자를 뽑을 때 칸이 흩어져, "기능"의 목록만 쓰고 "결과" 칸의 짝은 쓰지 않았다.
- "`-Wconditional-uninitialized`는 `-Wall`에 들지 않는다"는 실험에서 본 것이다(`-Wall`로는 안 나오고 따로 켜야 나왔다). Clang의 진단 문서로 확인하지 않았다.
- "실험 A에서 `tsc`가 답한 물음이 forward · must의 꼴"은 판정의 뜻으로부터 내가 붙인 분류다. TypeScript가 그 판정을 어떻게 구현했는지는 확인하지 않았다.
- clang의 경고가 최적화 수준과 무관하다는 것은 세 수준과 `-fsyntax-only`(앞단만 돌림)에서 같은 경고를 본 것이다. 구현을 읽지는 않았다.
- 장애 4(리플렉션으로 불리는 코드를 지움)는 재현하지 않았다. 원인의 근거는 Livshits 외의 한 문장이다.
- TypeScript 이슈 #9998은 2016년의 메모다. 지금의 `tsc`가 같은 쪽으로 움직이는 것은 7.0.2로 돌려 본 두 경우(속성의 좁히기가 호출 뒤에 남음 · `TS2367`)로만 확인했다.
- ESLint의 문서 인용은 최신 판의 것이고 실험은 6.4.0이다. 6.4.0의 규칙 구현을 읽지는 않았다.

### 출처 대조 (2026-12-31)

책 · 논문 원고 · JLS · GCC · Clang · TypeScript · ESLint · CodeQL의 원문을 새로 받고 Go 배포본의 문서를 열어, 정리 글 본문(표와 코드 밖 약 190문장)의 사실 문장과 영문 인용을 대조했다. 도구의 경고 글을 뺀 영문 인용은 모두 원문과 글자가 같았다. 실험 A ~ E와 적용 2, 질문 2 · 7의 코드, 단계 학습의 `MiniFlow` 변형 둘을 다시 돌려 출력이 같음을 보았다.

고친 것은 열넷이다. ① 모르는 함수를 "아무 일도 하지 않는다고 쳤다"는 원인(장애 2 · 정답 10) — 반대였다. 해제하지 않고 돌아오는 함수에는 누수 경고가 나는데 모르는 함수에 넘긴 뒤에는 조용해졌다(gcc 13.3.0 · clang 18.1.3). 실험 D에 이 결과를 넣고 그 뒤의 설명을 고쳤다 ② 리플렉션으로 부르는 메서드를 지웠을 때의 예외(`NoSuchMethodError` → `NoSuchMethodException` — 돌려 확인) ③ 끝나는 까닭에서 단조 조건을 뺀 것 ④ 격자를 순서가 있는 집합이라고만 한 것 ⑤ 앞뒤 · may/must의 네 갈래를 모든 데이터 흐름 분석의 것으로 적은 것(책은 사실의 집합을 퍼뜨리는 분석에 한한다) ⑥ 확정 대입이 조건식의 값을 전혀 보지 않는다고 적은 것(상수식과 `&&` · `||` · `? :`는 따로 다룬다 — 정답 7도) ⑦ 정밀도를 살리면 늘 계산이 는다는 것(5절이 인용한 논문은 정밀도를 잃어도 결과가 커진다고 적는다 — 정리 글 두 곳 · 정답 6 · 단계 학습) ⑧ 닿지 않은 문장의 전달 함수 ⑨ 코드 조각에서 뺀 줄의 설명 ⑩ 22의 문장을 글자가 다르게 인용한 것 ⑪ 정적 분석이 모두 가능한 길을 다 따진다고 적은 것 ⑫ 논문의 표를 전부인 듯 적은 것 ⑬ 실험 A의 파일에서 싣지 않은 줄 ⑭ clang이 최적화 단계에 기대지 않는다는 말의 근거(`-fsyntax-only`로 돌려 더함).

남은 약한 곳: 장애 4는 예외의 이름만 확인했고 미사용 코드 검사를 돌려 재현하지는 않았다. CodeQL · `go vet` · 문맥 민감 · 별칭 · 넓히기는 문서와 책의 인용뿐이다. 모르는 함수의 처리는 gcc와 clang의 한 경우로 본 것이고 구현을 읽지는 않았다.
