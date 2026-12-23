# language/30-ffi-abi-and-language-interop — FFI · ABI · 언어 사이의 호출: C ABI라는 공용어, 값 옮기기, 소유권과 런타임의 경계 — 정리 (힌트)

## 해결하는 문제

[09](../09-memory-management-models/2-summary.md) · [10](../10-garbage-collection/2-summary.md)은 한 언어 안에서 메모리를 누가 언제 푸는지를, [13](../13-language-memory-model/2-summary.md)은 한 언어 안에서 스레드가 무엇을 보는지를 다뤘다. 그런데 실제 프로그램은 한 언어로 끝나지 않는다. 파이썬의 수치 계산 라이브러리, JVM의 압축 · 암호 라이브러리, Go의 SQLite 드라이버 가운데에는 속이 C · C++ · Rust인 것이 있다(예: `go-sqlite3`의 README는 자신을 cgo 패키지라고 적는다).\
이 주제는 그 **이음매**를 다룬다. 13 뒤에 읽고, 이어서 [14](../14-concurrency-models/2-summary.md) · [15](../15-gil-and-runtime-constraints/2-summary.md)(동시성과 GIL)로 넘어간다. 앞의 세 주제가 정한 규칙(누가 푸나 · GC가 무엇을 아나 · 어느 스레드가 무엇을 하나)이 언어의 경계에서 어떻게 끊기는지가 내용이다.

- *FFI(Foreign Function Interface, 외부 함수 인터페이스)*: 한 언어로 쓴 코드가 다른 언어로 쓴 코드를 부르게 해 주는 인터페이스를 가리키는 이름(libffi README).
- *네이티브 코드*: 여기서는 런타임(JVM · 파이썬 인터프리터 · Go 런타임)의 관리 밖에서 기계어로 도는 코드. 보통 C · C++ · Rust로 쓴 공유 라이브러리다.

```text
  파이썬 / 자바 / Go 의 세계                    네이티브의 세계
  ┌─────────────────────────────┐   경계   ┌──────────────────────────┐
  │ 객체 = 헤더 + 참조            │    │    │ 값 = 바이트의 배치          │
  │ 메모리는 런타임이 푼다(GC·RC) │ ───┼──▶ │ 메모리는 만든 쪽이 푼다      │
  │ 스레드는 런타임의 규칙 아래    │    │    │ 스레드는 OS 스레드 그대로    │
  │ 오류 = 예외 · panic          │ ◀──┼─── │ 오류 = 반환값 · errno       │
  └─────────────────────────────┘    │    └──────────────────────────┘
                     경계에서 넷을 맞춘다: ① 부르는 법 ② 값의 꼴 ③ 누가 푸나 ④ 런타임의 규칙
```

쉬운 예: 두 나라의 회사가 계약서를 주고받는다.
- 두 회사는 각자의 말로 일하지만, 계약서는 제3의 공용어로 쓴다. 공용어는 표현이 단순해서 두 나라 말의 섬세한 표현은 실리지 않는다.
- 서류의 칸(날짜 형식 · 금액의 단위)을 한쪽이 다르게 읽어도 우체국은 막지 않는다. 틀린 값이 그대로 건너간다.
- 빌려준 물건을 누가 치우는지를 계약서에 적지 않으면, 둘 다 치우지 않거나 둘 다 치운다.

똑같은 구조다.\
언어 사이의 호출에서 공용어는 C의 ABI이고, 서류의 칸은 함수의 선언이며, "누가 치우나"는 소유권이다. 경계에서는 컴파일러도 런타임도 반대편을 보지 못한다.

실무 예:
- 파이썬 서비스의 메모리가 계속 오른다. `tracemalloc`은 아무것도 가리키지 않는다.
- 네이티브 라이브러리를 부르는 JVM이 `hs_err_pid<pid>.log`를 남기고 죽는다. 자바 스택 트레이스는 없다.
- 스레드 여덟 개로 C 확장 함수를 부르는데 CPU는 한 코어만 쓴다. 다른 확장으로 바꾸자 여덟 코어를 쓴다.
- Go 프로그램이 `panic: runtime error: argument of cgo function has Go pointer to unpinned Go pointer`로 죽는다.

## 동작·원리

### 1. 공용어는 C ABI다 — 이름 · 호출 규약 · 자료의 배치

따로 컴파일한 두 기계어가 맞물리려면 셋이 같아야 한다. ABI와 호출 규약의 뜻은 [architecture/10](../../architecture/10-calling-convention-and-stack-frame/2-summary.md)에 있다.

```text
  맞춰야 하는 것      C 의 답                        다른 언어가 그냥 두면
  ───────────────────────────────────────────────────────────────────────────
  ① 심볼의 이름      리눅스에서는 그대로 (add)        C++: _Z3addii (타입을 이름에 넣는다)
  ② 호출 규약        플랫폼 ABI (x86-64 System V 등)  Go: 자기 규약과 자기 스택
  ③ 자료의 배치      선언 순서 + 정렬 규칙            Rust: 순서를 보장하지 않는다
```

- **이름.** 링커와 로더는 이름으로 함수를 찾는다([os/29](../../os/29-linking-and-loading/2-summary.md)). C++은 오버로딩을 위해 함수의 타입을 이름에 넣는다.
  - *이름 맹글링(name mangling)*: 컴파일러가 소스의 이름에 타입 · 네임스페이스 정보를 붙여 심볼 이름을 만드는 일. Itanium C++ ABI 5.1.2는 맹글링한 이름이 `_Z`로 시작한다고 정하고, 같은 절에서 "Entities with C linkage and global namespace variables are not mangled."라고 적는다.
  - 그래서 C++의 `extern "C"`, Rust의 `#[unsafe(no_mangle)]`처럼 "이 함수는 C의 이름으로 내보낸다"는 표시가 언어마다 있다(Rust Reference, External blocks의 예).
- **호출 규약.** 인자를 어느 레지스터에 두고 반환값을 어디서 받는지다. JDK의 문서는 네이티브 링커를 "conforms to the Application Binary Interface (ABI) of the native platform"이라고 적는다(JEP 454). 언어 런타임이 C 함수를 부를 때 따르는 것은 그 플랫폼의 C ABI다. 자기 규약을 따로 가진 언어는 경계에 변환기를 둔다 — Go의 `runtime/cgocall.go`는 `crosscall2`를 "adapter from the gcc function call ABI to the gc function call ABI"라고 적는다.
- **자료의 배치.** x86-64 System V ABI 3.1.2는 구조체의 각 멤버를 "the lowest available offset with the appropriate alignment"에 두고, 크기는 정렬의 배수가 된다고 정한다. 멤버 사이와 끝에 *패딩*(정렬을 맞추려고 비워 두는 바이트)이 들어간다.
  - Rust의 기본 표현은 필드의 순서를 보장하지 않는다. Reference는 기본 표현의 보장(필드 오프셋이 정렬로 나누어떨어진다 · 타입의 정렬은 필드의 최대 정렬 이상 · 구조체의 필드는 겹치지 않는다 등)을 든 뒤 "There are no other guarantees of data layout made by this representation."이라고 적는다. C와 주고받을 구조체에는 `#[repr(C)]`를 단다.

C가 공용어인 까닭은 C가 뛰어나서가 아니라 **가장 적게 약속하기 때문**이다. 예외 · 제네릭 · 클로저 · 소유권 같은 것은 C ABI에 자리가 없다. 그래서 Rust와 Go, 파이썬과 Rust가 서로를 부를 때도 가운데에는 C의 꼴(함수 포인터 · 정수 · 포인터 · 구조체)이 놓인다.

### 실험 A: 같은 함수의 이름과 같은 구조체의 배치

`int add(int a, int b)` 한 줄을 C로, C++로, `extern "C"`를 붙인 C++로 컴파일해 심볼을 본다. C로 쓴 `caller.c`는 `add`를 선언하고 부른다.

(실험, gcc · g++ 13.3.0 · Linux 7.0 x86-64, 2026-12-24 · 앞의 세 줄은 목적 파일마다 `nm`의 `T` 줄 — `add_c.o`는 C, `add_cpp.o`는 C++, `add_wrapped.o`는 `extern "C"`를 붙인 C++)

```text
add_c.o: 0000000000000000 T add
add_cpp.o: 0000000000000000 T _Z3addii
add_wrapped.o: 0000000000000000 T add

$ g++ caller.o add_cpp.o -o bad
/usr/bin/ld: caller.o: in function `main':
caller.c:(.text+0x13): undefined reference to `add'
collect2: error: ld returned 1 exit status
$ g++ caller.o add_wrapped.o -o ok2 && ./ok2
5
```

- 함수의 몸은 같은데 이름이 달라 링크가 실패한다. `extern "C"`는 몸을 바꾸지 않고 이름만 C의 것으로 둔다.

같은 구조체를 C와 파이썬 `ctypes`가 어떻게 놓는지 본다. C 쪽은 `struct rec { char tag; double value; int count; };`와, 그 포인터를 받아 `value` · `count`를 돌려주는 함수 둘이다.

(실험, CPython 3.12.3 `ctypes` · gcc 13.3.0 `-O2 -shared -fPIC`, 2026-12-24 · `Rec`은 같은 필드 셋을 선언한 `ctypes.Structure`, `Packed`는 거기에 `_pack_ = 1`을 더한 것. 둘 다 `(b"A", 3.5, 7)`로 만들어 C에 넘겼다)

```text
C: sizeof=24 tag@0 value@8 count@16
Rec: sizeof=24 value@8 count@16 -> C reads value=3.5 count=7
Packed: sizeof=13 value@1 count@9 -> C reads value=9.17e-321 count=0
```

- 1 + 8 + 4 = 13바이트의 내용이 24바이트를 차지한다. `tag` 뒤에 7바이트, `count` 뒤에 4바이트가 패딩이다.
- 패딩 없이 놓은 쪽을 넘기자 C는 오류 없이 엉뚱한 자리를 읽었다. 오프셋 8부터 8바이트를 읽으면 13바이트의 끝을 넘고, 오프셋 16의 `count`는 통째로 바깥이다. 바깥에 무엇이 있느냐에 따라 값은 달라질 수 있다. 경계에서는 "틀린 배치"가 오류가 아니라 **틀린 값**으로 나타난다.

### 2. 부르는 길 셋 — 미리 만든 접착 코드, 실행 중에 만든 호출, 같은 ABI로 직접

런타임이 C 함수를 부르는 길은 크게 셋이다.

```text
 (가) 미리 만든 접착 코드          (나) 실행 중에 호출을 꾸민다        (다) 같은 ABI 로 직접
 ─────────────────────────────    ───────────────────────────────    ──────────────────────
 JNI · CPython C 확장 · cgo        ctypes · Java FFM API              C++ · Rust 의 extern "C"

 자바/파이썬/Go                     파이썬/자바                        Rust/C++
     │ 호출                            │ "이름 + 인자 타입" 을 값으로       │ call (보통의 호출)
     ▼                                ▼                                 ▼
 C 로 쓴(또는 도구가 만든) 접착 코드   libffi / 네이티브 링커가            C 함수
     │ 런타임의 값을 C 값으로            레지스터 · 스택에 인자를 놓는다
     ▼                                ▼
 C 함수                             C 함수
```

- *접착 코드(glue code)*: 두 쪽의 값과 규약을 서로 바꿔 주려고 가운데에 두는 코드.
- **(가) 미리 만든다.** 런타임의 값(자바 객체 · 파이썬 객체)을 받아 C 값으로 풀고, C 함수를 부르고, 결과를 다시 런타임의 값으로 싸는 C 코드를 사람이나 도구가 써서 컴파일해 둔다. JEP 454는 JNI에 필요한 것을 셋으로 든다 — 자바 쪽의 `native` 메서드 선언, 거기서 뽑아낸 C 헤더, 대상 라이브러리를 부르는 C 구현. cgo는 이 접착 코드를 도구가 만든다(`runtime/cgocall.go`의 `_cgo_Cfunc_f`).
- **(나) 실행 중에 꾸민다.** 컴파일할 때 인자의 수와 타입을 모르는 프로그램(인터프리터)은 호출 규약대로 인자를 놓는 일을 실행 중에 해야 한다. libffi가 그 일을 하는 라이브러리다. README는 자신을 "the lowest, machine dependent layer"라 하고 "A layer must exist above libffi that handles type conversions for values passed between the two languages."라고 적는다. 그 위층이 파이썬에서는 `ctypes`다(CPython `Modules/_ctypes/callproc.c`가 `ffi_call`을 부른다). 자바에서는 FFM API의 네이티브 링커가 이 자리다.
  - *FFM API(Foreign Function & Memory API)*: 자바 코드만으로 네이티브 함수를 부르고 힙 밖 메모리를 다루는 표준 API. JDK 21에서는 세 번째 미리 보기(JEP 442)였고 JDK 22에서 확정됐다(JEP 454).
- **(다) 직접 부른다.** 런타임이 따로 없고 C와 같은 스택 · 같은 호출 규약을 쓸 수 있는 언어는 선언 한 줄로 끝난다. 선언은 Rust에서 `unsafe extern "C" { ... }` 블록이다. 그 안에 선언한 함수는 `safe`를 붙이지 않는 한 `unsafe`다(Rust Reference, External blocks). 컴파일러가 선언이 맞는지 확인할 길이 없기 때문이다.

맞바꿈은 이렇다. (가)는 접착 코드를 플랫폼마다 빌드해 배포해야 한다([architecture/09](../../architecture/09-isa-and-machine-code/2-summary.md)의 "JNI `.so`는 아키텍처를 탄다"). 그 대신 접착 코드 안에서 런타임의 객체를 직접 다룰 수 있다. (나)는 빌드가 없고 선언이 호스트 언어 안에 있다. 그 대신 선언이 틀려도 컴파일 단계가 없어 실행 중에야 드러난다(3절).

`ctypes`의 문법(타입 표 · `byref` · 구조체 선언)은 [playground의 ctypes 편](../../../playground/python/python-advanced/05-ctypes-basics/2-summary.md), Rust의 `CString` · `CStr`는 [playground의 FFI 편](../../../playground/rust/rust-systems/03-ffi-c-calling/2-summary.md)에 있다. 이 글은 문법을 다시 적지 않는다.

### 3. 값 옮기기 — 선언은 약속일 뿐 검사되지 않는다

경계를 넘는 값은 반대편이 기대하는 바이트의 꼴로 바뀌어야 한다.

- *마샬링(marshalling)*: 한쪽의 값을 반대편이 읽는 표현으로 바꾸는 일. 여기서는 런타임의 객체를 C의 정수 · 포인터 · 구조체로 바꾸는 것과 그 반대다.

```text
  런타임의 값            경계에서 하는 일                        C 가 보는 것
  ──────────────────────────────────────────────────────────────────────────
  정수 · 실수            폭과 부호를 맞춘다                      int / long / double
  문자열(길이를 가진 객체) 인코딩해서 복사하고 끝에 0 을 붙인다     char * (0 에서 끝난다)
  레코드 · 객체          필드를 C 의 배치(패딩 포함)로 다시 놓는다  struct
  함수 · 람다            C 함수 포인터로 부를 수 있는 조각을 만든다  함수 포인터
```

- **폭.** C의 `long`은 플랫폼마다 다르다. JEP 454는 Linux/x64 · macOS/x64에서는 `long`이 `JAVA_LONG`에, Windows/x64에서는 `JAVA_INT`에 대응한다고 적는다. 선언은 플랫폼마다 맞아야 한다.
- **문자열.** 런타임의 문자열은 길이를 따로 가진 객체이고 C의 문자열은 0에서 끝나는 바이트 열이다. 그래서 넘길 때 흔히 복사가 일어난다 — cgo의 `C.CString`은 "allocated in the C heap using malloc"이라 부른 쪽이 `C.free`로 풀어야 한다(cmd/cgo 문서). FFM의 `arena.allocateFrom("…")`도 자바 문자열을 힙 밖 메모리 구획으로 복사한다(JEP 454). 늘 그런 것은 아니다. `ctypes`는 `bytes` 객체를 넘길 때 내용이 든 메모리 블록의 포인터를 그대로 준다(`ctypes` 문서).
- **선언.** `ctypes` · FFM · Rust의 `extern` 블록에서 함수의 인자와 반환 타입은 부르는 쪽이 적는다. 공유 라이브러리의 심볼 테이블에는 이름과 주소는 있어도 C 함수의 인자 · 반환 타입은 없다(실험 A의 `nm` 출력). 적은 것이 실제와 달라도 대조할 원본이 없다.
  - `ctypes`는 반환 타입을 적지 않으면 C `int`로 본다 — "By default functions are assumed to return the C int type."(`ctypes` 문서). 64비트 플랫폼에서 포인터를 돌려주는 함수에 이것이 걸리면 주소의 위 32비트가 사라진다. 넘길 때도 같다. 인자 타입을 적지 않은 파이썬 정수는 C `int`로 넘어가고 값은 그 폭에 맞게 깎인다(같은 문서). 그래서 반환 타입만 적어서는 모자란다.

### 실험 B: 반환 타입을 적지 않은 포인터

```c
static const char NAME[] = "libffi-demo";
const char *lib_name(void) { return NAME; }
size_t text_len(const char *s) { return strlen(s); }
```

파이썬에서 `lib_name()`이 돌려준 것을 그대로 `text_len()`에 넘긴다. `declared`는 `restype = c_void_p`와 `argtypes = [c_void_p]`를 적은 실행, `default`는 아무것도 적지 않은 실행이다.

(실험, CPython 3.12.3 `ctypes` · glibc 2.39 · Linux 7.0 x86-64, 2026-12-24 · 주소는 실행마다 다르다 · `exit=`은 셸의 `$?`, 죽음을 알리는 줄은 셸이 찍은 것에서 프로세스 번호와 명령을 뺐다)

```text
declared lib_name() = 0x73b679a1d030
declared text_len(p) = 11
exit=0

default lib_name() = 0xffffffff8c02b030
세그멘테이션 오류 (코어 덤프됨)
exit=139
```

- `default`의 값은 주소의 아래 32비트를 부호 있는 정수로 읽은 것이다. 그것을 다시 포인터 자리에 넘기자 프로세스가 `SIGSEGV`로 죽었다(139 = 128 + 11).
- 아래 32비트의 맨 위 비트가 0인 실행에서는 값이 `0x20e14030`처럼 작은 양수로 찍혔다(`python3 -X faulthandler`로 한 번 더 돌린 실행). 그 실행도 같은 줄에서 죽었다.
- 파이썬 예외가 아니다. `try`로 잡을 수 없고 트레이스백도 없다. `ctypes` 문서는 `faulthandler` 모듈이 이런 죽음을 디버깅할 때 도움이 된다고 적는다. 실제로 `-X faulthandler`는 `Fatal Python error: Segmentation fault`와 함께 `sig.py`의 `text_len`을 부른 줄을 찍었다.

### 4. 소유권의 경계 — 누가 만든 메모리를 누가 푸나

[09](../09-memory-management-models/2-summary.md)의 네 모델은 저마다 "언제 푸나"의 답을 갖고 있다. 경계에서는 그 답이 서로 통하지 않는다. GC는 `malloc`이 준 메모리를 모르고, C는 GC가 가진 객체의 수명을 모른다. 그래서 포인터가 경계를 넘을 때마다 셋 가운데 하나가 정해져 있어야 한다.

```text
  약속              뜻                                        푸는 쪽
  ─────────────────────────────────────────────────────────────────────────
  빌려준다(borrow)   호출이 끝날 때까지만 쓴다. 보관하지 않는다     만든 쪽
  넘겨준다(transfer) 이제 받은 쪽의 것이다                       받은 쪽 — 만든 쪽이 정한 함수로
  복사해 준다        받은 쪽이 자기 메모리에 옮겨 담는다           각자 자기 것
```

- **빌린 포인터를 보관하면 안 된다.** 호출이 끝나면 만든 쪽이 풀거나(C), GC가 옮기거나 걷어 간다(5절). 해제 후 사용(use-after-free)이 된다.
- **넘겨받은 메모리는 만든 쪽의 해제 함수로 푼다.** 한 프로세스에 할당기가 둘 이상 있을 수 있다. 파이썬 C API 문서는 파이썬 객체를 C 라이브러리의 `malloc()` · `free()`로 다루지 말라고 하며 까닭을 "they implement different algorithms and operate on different heaps"라고 적는다. 라이브러리가 `xxx_free()`를 함께 내놓는 까닭이 이것이다.
- **참조 카운팅 런타임은 경계의 약속에 이름을 붙여 두었다.** CPython C API는 함수가 돌려주는 참조를 둘로 나눈다. 소유권이 넘어오면 받은 쪽이 *새 참조(new reference)*를 받은 것이고 `Py_DECREF`를 불러야 한다. 넘어오지 않으면 *빌린 참조(borrowed reference)*이고 할 일이 없다(Python/C API, Reference Count Details). 하나를 잘못 읽으면 누수이거나 해제 후 사용이다.
- **콜백은 방향이 거꾸로인 소유권이다.** 런타임의 함수를 C에 넘기면 C가 그 포인터를 들고 있는 동안 런타임의 객체가 살아 있어야 한다. `ctypes` 문서: "Make sure you keep references to CFUNCTYPE() objects as long as they are used from C code. ctypes doesn’t, and if you don’t, they may be garbage collected, crashing your program when a callback is made."

### 실험 C: 받은 문자열을 풀지 않으면 — 힙 밖에서 자라는 메모리

```c
char *make_report(size_t n) {          /* n 바이트를 malloc 해 채워서 돌려준다 */
    char *p = malloc(n + 1);
    memset(p, 'x', n);
    p[n] = '\0';
    return p;
}
void free_report(char *p) { free(p); }
```

1 MiB짜리 보고서를 200번 받는다. `copy`는 `restype = c_char_p`로 받는다. `ctypes`는 이때 내용을 파이썬 `bytes`로 복사해 돌려주고("you will always receive a Python bytes object, not a c_char_p instance") 원래 주소는 파이썬 쪽에 남지 않는다. `release`는 `restype = c_void_p`로 주소를 받아 `ctypes.string_at`으로 복사한 뒤 `free_report`를 부른다.

(실험, CPython 3.12.3 `ctypes` · glibc 2.39, 2026-12-24 · RSS는 `/proc/self/statm`)

```text
copy     start      rss=   11.8 MiB
copy     after 200  rss=  212.9 MiB  read=200 MiB  tracemalloc current=0.00 MiB peak=1.00 MiB
release  start      rss=   11.8 MiB
release  after 200  rss=   12.0 MiB  read=200 MiB  tracemalloc current=0.00 MiB peak=1.00 MiB
```

- 두 실행 모두 파이썬 쪽에는 남은 것이 없다(`tracemalloc` 0.00 MiB). `copy`는 그런데도 RSS가 약 200 MiB 늘었다. C가 `malloc`한 200개를 아무도 풀지 않았다.
- 편한 선언(`c_char_p`)이 주소를 버려서 생긴 누수다. "복사해 준다"로 읽었는데 실제 약속은 "넘겨준다"였다.
- 런타임의 메모리 도구는 런타임의 힙만 본다. 이 누수는 프로세스의 RSS와 힙 사용량의 차이로만 보인다([reliability/37](../../reliability/37-memory-leak-and-heap-analysis/2-summary.md) 실험 C와 같은 모양).

콜백도 돌렸다. C 라이브러리에 `set_handler(f)`로 함수 포인터를 맡기고 나중에 `fire(21)`로 부른다. 파이썬의 `double(x)`는 `x * 2`다. `temp`는 `lib.set_handler(HANDLER(double))`처럼 콜백 객체를 변수에 두지 않았고, 그 뒤 다른 콜백 객체 1000개를 만들었다. 목록 내포 안의 `lambda x: x + i`라 어느 것이 불려도 `i`는 마지막 값 999다.

(실험, CPython 3.12.3 `ctypes`, 2026-12-24 · 세 번 돌려 같은 결과)

```text
kept fire(21) = 42
temp fire(21) = 1020
```

- 죽지 않고 **다른 함수가 불렸다**(21 + 999). 사라진 콜백의 자리를 뒤에 만든 콜백이 다시 썼다(진입점의 주소를 찍어 보니 1000개 가운데 하나가 사라진 콜백과 같은 주소였다). 문서가 경고한 충돌보다 찾기 어려운 꼴이다. 이 결과는 이 실행 환경의 것이고, 정해진 동작이 아니다.

### 5. GC와의 경계 — 옮겨지는 객체, 고정, 핸들

추적 GC는 살아 있는 객체를 옮길 수 있고([10](../10-garbage-collection/2-summary.md) 2절), 그러려면 그 객체를 가리키는 참조를 전부 알고 고쳐 써야 한다. 네이티브 코드가 든 포인터는 GC가 모른다. 런타임이 고른 답은 셋이다.

```text
  (1) 핸들                     (2) 고정(pin)                 (3) 힙 밖에 둔다
  ───────────────────────     ─────────────────────────     ─────────────────────────
  네이티브 ─▶ 핸들 ─▶ 객체       네이티브 ─────▶ 객체          네이티브 ─────▶ 힙 밖 메모리
  GC 는 핸들 표만 고친다         GC 가 이 객체를 옮기지 않는다     GC 가 건드리지 않는 곳
  접근마다 함수 호출 한 번        고정된 동안 GC 에 제약이 생긴다   수명을 손으로(또는 범위로) 정한다
```

- **핸들.** JNI에서 네이티브 코드가 받는 것은 객체의 주소가 아니라 참조다. JNI 명세는 VM이 네이티브 메서드로 넘어갈 때마다 등록부를 만들고, 그것이 "maps nonmovable local references to Java objects, and keeps the objects from being garbage collected"라고 적는다.
  - *지역 참조(local reference)*: 네이티브 메서드 호출 동안만 유효하고 돌아가면 저절로 풀리는 참조. *전역 참조(global reference)*: 명시적으로 풀 때까지 유효한 참조(JNI 명세, Global and Local References). 호출을 넘어 객체를 보관하려면 전역 참조를 만들어야 하고, 풀지 않으면 그 객체는 GC 루트([reliability/37](../../reliability/37-memory-leak-and-heap-analysis/2-summary.md)의 "JNI Global")로 남는다.
- **고정.** 큰 배열을 원소마다 함수로 읽으면 너무 느리다. JNI는 배열의 직접 포인터를 주는 함수를 두되, VM이 고정을 지원하지 않으면 복사본을 준다. `GetPrimitiveArrayCritical`은 복사 없이 받을 가능성을 높이는 대신 제약이 붙는다. 명세는 그 구간에서 다른 JNI 함수를 부르지 말고, 다른 자바 스레드를 기다리며 막힐 수 있는 시스템 콜도 부르지 말라고 한다. 그 구간 동안 "a VM may temporarily disable garbage collection"이라고도 적는다. HotSpot의 G1이 실제로 그랬고, JDK 22부터는 GC를 끄는 대신 그 객체가 든 영역(region)만 고정한다(JEP 423).
- **Go의 규칙.** cmd/cgo 문서: "All Go pointers passed to C must point to pinned Go memory." 인자로 넘긴 Go 포인터가 가리키는 메모리는 호출 동안 저절로 고정된다. 그 메모리 **안에** 든 다른 Go 포인터는 그렇지 않다. C가 호출 뒤에도 포인터를 들고 있으려면 `runtime.Pinner`로 고정해야 한다. 이 규칙은 실행 중에 검사된다(기본 `GODEBUG=cgocheck=1`). 기본값은 값싼 검사만 하므로 위반을 전부 잡지는 않는다. 완전한 검사는 빌드 때 `GOEXPERIMENT=cgocheck2`로 켠다(cmd/cgo 문서).
- **힙 밖.** 네이티브와 오래 나눠 쓸 데이터는 처음부터 GC 힙 밖에 둔다. FFM API의 `Arena`가 이 메모리의 수명을 정한다. `Arena.ofConfined()`로 만든 구획은 아레나를 닫을 때 풀리고, 닫은 뒤의 접근은 `IllegalStateException`이다(`Arena` API 문서).

### 실험 D: Go 포인터 규칙과 Java의 힙 밖 메모리

```go
// C 쪽: typedef struct { int *counter; } holder;
//       static int read_counter(holder *h) { return *h->counter; }
n := new(C.int)
*n = 7
h := &C.holder{counter: n} // Go 메모리 안에 Go 포인터가 들어 있다
fmt.Println(C.read_counter(h))
```

`unpinned`는 위 코드 그대로, `pinned`는 `h`를 만들기 전에 `var p runtime.Pinner; p.Pin(n); defer p.Unpin()`을 넣은 것이다.

(실험, Go 1.27.1 linux/amd64 · gcc 13.3.0, 2026-12-24)

```text
$ ./demo unpinned
panic: runtime error: argument of cgo function has Go pointer to unpinned Go pointer
exit=2
$ ./demo pinned
7
$ GODEBUG=cgocheck=0 ./demo unpinned
7
```

- 검사를 끄면 값이 나온다. 규칙을 어긴 프로그램이 "지금은 돈다"는 뜻일 뿐이다. 문서는 규칙을 어긴 프로그램이 "likely to fail in unexpected and unpredictable ways"라고 적는다.

자바에서는 최대 힙을 32 MiB로 두고(`-Xmx32m`) `try (Arena arena = Arena.ofConfined())` 안에서 C의 `strlen`을 부른 뒤 힙 밖에 256 MiB를 잡아 채운다(`arena.allocate(256L << 20)` · `fill`). 블록을 나와 아레나가 닫힌 뒤 그 구획을 한 번 더 읽는다.

(실험, Temurin 25.0.1 `-Xmx32m` · Linux 7.0 x86-64, 2026-12-24 · `strlen`은 `Linker.nativeLinker().downcallHandle`로 얻은 핸들, RSS는 `/proc/self/status`의 `VmRSS` · 경고는 네 줄 가운데 앞의 둘 · 둘째 줄의 파일 경로는 `…`로 줄였다)

```text
WARNING: A restricted method in java.lang.foreign.Linker has been called
WARNING: java.lang.foreign.Linker::downcallHandle has been called by Ffm in an unnamed module (file:…)

start          heap=5 MiB rss=54 MiB (max heap 32 MiB)
strlen = 13
256 MiB filled heap=6 MiB rss=312 MiB
arena closed   heap=6 MiB rss=56 MiB
after close -> java.lang.IllegalStateException: Already closed
```

- 힙 상한 32 MiB인 프로세스가 RSS 312 MiB가 됐다. 힙 사용량은 6 MiB 그대로다. 힙 밖 메모리는 `-Xmx`에도 GC 로그에도 잡히지 않는다.
- 아레나를 닫는 순간 RSS가 돌아왔다. GC를 기다리지 않는 해제다. 닫힌 뒤의 접근은 엉뚱한 메모리를 읽는 대신 예외가 됐다. 3 · 4절의 "틀려도 조용하다"를 런타임이 검사로 바꾼 자리다.
- 맨 위의 경고는 네이티브 함수를 연결하는 메서드가 *제한된 메서드*라서다. JEP 454는 이런 메서드를 쓰면 기본으로 실행 중 경고가 나온다고 적고, 까닭을 자바 코드와 네이티브 코드의 상호작용이 플랫폼의 무결성을 해칠 수 있어서라고 한다. JDK 24부터는 JNI도 같은 경고의 대상이다(JEP 472).

### 6. 스레드와 런타임의 경계 — GIL · 세이프포인트 · 고루틴

런타임은 스레드에게도 규칙을 건다. 네이티브 코드로 들어간 스레드는 그 규칙의 **밖**에 나가 있다. 나가 있는 동안 런타임의 것을 건드리지 않는다는 조건으로, 런타임은 그 스레드를 기다리지 않는다.

```text
  런타임      안에 있을 때의 규칙                  네이티브로 나갈 때
  ─────────────────────────────────────────────────────────────────────────────────
  CPython    GIL 을 가진 스레드만 객체를 만진다     GIL 을 놓을 수 있다(놓는 것은 확장의 선택)
  HotSpot    세이프포인트에서 멈출 수 있어야 한다    "네이티브 안" 상태 — GC 가 기다리지 않는다
  Go         고루틴은 런타임의 스택 · 스케줄러 아래  시스템 콜처럼 다룬다 · OS 가 준 스택으로 갈아탄다
```

- **CPython.** GIL의 뜻과 까닭은 [15](../15-gil-and-runtime-constraints/2-summary.md)에 있다. 경계의 규칙은 하나다 — "only the thread that has acquired the GIL may operate on Python objects or call Python/C API functions"(Python/C API). 그래서 확장 코드는 파이썬 객체를 건드리지 않는 구간을 `Py_BEGIN_ALLOW_THREADS` … `Py_END_ALLOW_THREADS`로 싸서 GIL을 놓을 수 있다. 싸지 않은 확장 함수가 오래 돌면 다른 파이썬 스레드는 모두 선다.
  - `ctypes.CDLL`로 부른 함수는 호출 전에 GIL을 놓고 끝난 뒤 다시 얻는다. `ctypes.PyDLL`은 놓지 않는다 — 파이썬 C API 함수를 직접 부를 때만 쓸모가 있다고 문서는 적는다.
- **HotSpot.** JVM은 GC 같은 일을 하려고 스레드들을 *세이프포인트*([10](../10-garbage-collection/2-summary.md)의 STW가 일어나는 자리)에 모은다. 네이티브 코드 안의 스레드는 모으지 않는다. HotSpot 소스는 스레드 상태 `_thread_in_native`를 "In native code. This is a safepoint region, since all oops will be in jobject handles"라고 적는다. 네이티브 코드가 객체를 핸들로만 보기 때문에(5절) GC는 그 스레드를 세우지 않고도 객체를 옮길 수 있다(배열의 직접 포인터를 주는 5절의 critical 구간은 예외라 GC를 끄거나 고정한다). `safepoint.cpp`의 주석도 같다 — "If the VM thread sees a Java thread in native, it does not wait for this thread to block." 그 스레드는 네이티브에서 돌아올 때 세이프포인트 상태를 확인하고, 그때 멈춘다.
- **Go.** `runtime/cgocall.go`의 머리 주석: `runtime.cgocall`은 "calls entersyscall so as not to block other goroutines or the garbage collector"이고, 이어서 `m->g0` 스택으로 바꾼다 — 그 스택은 "an operating system-allocated stack, so safe to run gcc-compiled code on"이다. C 코드는 Go 런타임이 관리하는 고루틴의 스택이 아니라 OS가 준 스택에서 돈다. 그래서 cgo 호출 하나는 스택을 갈아타고 스케줄러에 알리는 값을 치른다(7절).

### 실험 E: 네이티브 호출 동안 GIL을 놓는가

C 함수 `spin(ms)`는 주어진 시간 동안 시계를 읽으며 CPU를 쓴다(파이썬 객체를 건드리지 않는다). 스레드 네 개가 각자 `spin(500)`을 부른다. 그동안 다섯째 스레드(`ticker`)는 10 ms마다 깨어나 파이썬 변수를 1 올린다. 같은 라이브러리를 `CDLL`과 `PyDLL`로 열어 견준다.

(실험, CPython 3.12.3(GIL 있는 기본 빌드) · gcc 13.3.0 `-O2` · i7-13700HX, 2026-12-24 · 세 번 돌린 것 가운데 첫 번째 — 세 번 모두 시간은 같았고 `PyDLL` 쪽의 `ticks`는 4 · 3 · 4였다)

```text
CDLL : 4 threads x spin(500 ms) wall=0.50s  ticker ticks=50
PyDLL: 4 threads x spin(500 ms) wall=2.00s  ticker ticks=4
```

- `CDLL`은 네 호출이 함께 돌아 0.50초다. `PyDLL`은 한 번에 하나씩 돌아 2.00초다. C 코드는 같다. 다른 것은 경계에서 GIL을 놓았는가뿐이다.
- `PyDLL` 쪽에서는 아무 상관없는 `ticker`도 2초 동안 3~4번만 돌았다(놓았을 때는 50번 = 0.5초 ÷ 10 ms). 네이티브 호출이 GIL을 가진 채 돌면 그 프로세스의 파이썬 스레드 전부가 선다. 웹 서버라면 헬스 체크 응답도 선다.

### 7. 경계를 넘지 못하는 것 — 예외와 panic, 그리고 호출 한 번의 값

**오류.** C ABI에는 예외가 없다. 그래서 언어의 오류 장치([08](../08-error-handling-models/2-summary.md))는 경계에서 끊기고, 경계마다 정해진 다리로 바뀌어야 한다.

- JNI: 예외는 "던져진 채 대기"한다. 네이티브 코드는 계속 돈다. 명세는 대기 중인 예외가 있을 때 부를 수 있는 JNI 함수를 몇 개(`ExceptionOccurred()` · `ExceptionClear()` · `DeleteLocalRef()` 등)로 제한한다. 네이티브 메서드가 돌아간 뒤에야 자바 쪽에서 예외가 던져진다. 그래서 네이티브 코드는 예외가 났는지 직접 확인해 곧바로 돌아가거나, `ExceptionClear()`로 지우고 스스로 처리한다.
- Rust: 스택 풀기(unwinding)가 C의 프레임을 지나가는 것은 약속에 없다. Reference는 맞지 않는 ABI로 풀기가 일어나는 것을 미정의 동작([20](../20-undefined-behavior-and-memory-safety/2-summary.md))으로 적는다. Rust 1.81부터는 `extern "C"` 함수에서 잡히지 않은 panic이 프로세스를 중단시킨다 — "the non-unwind ABIs (e.g., "C") will now abort on uncaught unwinds"(Rust 1.81.0 발표).

(실험, rustc 1.92.0 `-O`, 2026-12-24 · `extern "C" fn callback`이 음수에서 `panic!`하고, 먼저 `f(21)`을 찍고 그다음 `f(-1)`을 `std::panic::catch_unwind`로 감싸 불렀다 · 출력에서 고른 줄 — `42`와 스택 추적 등은 뺐다 · `exit=`은 셸의 `$?`)

```text
thread 'main' (4069496) panicked at unwind.rs:3:9:
negative input
thread 'main' (4069496) panicked at library/core/src/panicking.rs:230:5:
panic in a function that cannot unwind
thread caused non-unwinding panic. aborting.
exit=134
```

- `catch_unwind`가 잡지 못했다. panic은 `extern "C"` 함수의 가장자리에서 중단(`SIGABRT`, 134 = 128 + 6)으로 바뀌었다. 경계로 내보내는 함수는 안에서 오류를 잡아 반환값(오류 코드)으로 바꿔야 한다.

**값.** 경계를 넘는 호출은 보통의 호출보다 비싸다. 같은 `add(a, b)`를 Go 함수로(인라이닝을 막고), cgo로 C 함수로 2000만 번씩 불렀다.

(실험, Go 1.27.1 · gcc 13.3.0 · i7-13700HX(절전 설정), 2026-12-24 · 세 번 실행)

```text
Go call 2.60 ns  cgo call 109.18 ns  (20000000, 20000000)
Go call 2.83 ns  cgo call 108.91 ns  (20000000, 20000000)
Go call 2.80 ns  cgo call 105.25 ns  (20000000, 20000000)
```

- 약 37~42배다(직접 계산: 105.25 ÷ 2.83, 109.18 ÷ 2.60). 수치는 이 PC · 이 Go 판의 값이고, 읽을 것은 자릿수의 차이다. 일은 C의 `add`가 아니라 6절의 스택 갈아타기와 스케줄러 알림에 든다.
- 그래서 경계는 **굵게** 넘는다. 원소마다 한 번이 아니라 배열 하나에 한 번 넘는다(JNI 명세도 배열을 원소마다 함수로 읽는 것을 "grossly inefficient"라고 적는다). 파이썬의 수치 라이브러리가 빠른 까닭도 반복문이 경계 저편에서 돌기 때문이다([29](../29-interpreter-and-bytecode-vm/2-summary.md) 장애 3).

## 쓰이는 자료구조·알고리즘

- **심볼 테이블과 재배치** — 이름 → 주소의 표. 타입은 없다. 실행 중에 여는 길(`dlopen` · `dlsym`)까지 [os/29](../../os/29-linking-and-loading/2-summary.md).
- **핸들 표** — 번호(또는 칸의 주소) → 객체의 간접 참조. GC는 표의 칸만 고치면 되고 네이티브가 든 값은 그대로다. JNI의 지역 · 전역 참조가 이것이다. 간접 한 겹으로 수명과 위치를 떼어 내는 모양은 [29](../29-interpreter-and-bytecode-vm/2-summary.md)의 상자(cell)와 같다.
- **고정 집합과 고정 횟수** — 옮기면 안 되는 객체의 집합. cmd/cgo 문서는 메모리를 여러 번 고정할 수 있고 고정한 횟수만큼 풀어야 한다고 적는다. JNI 명세도 고정된 배열마다 내부 카운터를 둘 수 있다고 적는다.
- **아레나** — 같은 수명의 할당을 한 덩어리로 묶어 한 번에 푸는 할당기. 해제 시점이 범위의 끝 하나로 모인다.
- **클로저 조각(libffi의 closure)** — 런타임의 함수를 C 함수 포인터로 부를 수 있게 실행 중에 만든 진입점. `ctypes`의 콜백 객체가 이것을 들고 있다가 객체가 사라질 때 함께 푼다(CPython `Modules/_ctypes/callbacks.c`의 `CThunkObject_dealloc`이 `Py_ffi_closure_free`를 부른다 — 실험 C). 콜백이 불리면 먼저 GIL을 얻는다(같은 파일의 `PyGILState_Ensure()`).

## 적용 — 풀어나가는 법

1. **경계를 넘는 포인터마다 세 가지를 적는다.** 누가 만들었나, 누가 어느 함수로 푸나, 언제까지 유효한가. 라이브러리 문서에 답이 없으면 헤더와 소스에서 찾고, 그래도 없으면 복사해서 받는다.
2. **선언은 사람이 대조한다.** 헤더의 함수 원형과 호스트 쪽 선언(인자 · 반환 타입 · 구조체의 필드 순서와 폭)을 나란히 놓고 본다. `ctypes`라면 쓰는 함수마다 `argtypes`와 `restype`을 둘 다 적는다. 헤더에서 선언을 만들어 주는 도구가 있으면 손으로 쓰지 않는다.
3. **메모리가 오르면 "어느 힙인가"부터 가른다.**

   ```bash
   # 프로세스가 실제로 쓰는 양과 런타임 힙의 사용량을 나란히 본다
   grep VmRSS /proc/<pid>/status
   jcmd <pid> GC.heap_info                  # JVM
   python3 -X tracemalloc 서비스.py          # CPython: tracemalloc.get_traced_memory()
   ```

   둘의 차이가 벌어지면 힙 밖이다. 그다음 차례는 [reliability/37](../../reliability/37-memory-leak-and-heap-analysis/2-summary.md)의 적용 절 · [os/13](../../os/13-oom-and-memory-limits/2-summary.md)이다.
4. **프로세스가 통째로 죽으면 "누구의 신호인가"를 본다.** 런타임의 예외가 아니라 `SIGSEGV`(139) · `SIGABRT`(134)라면 네이티브 쪽부터 의심한다. JVM은 `SIGSEGV` 같은 충돌에서 남긴 `hs_err_pid<pid>.log`의 "Problematic frame"이 어느 라이브러리인지 말해 준다([os/09](../../os/09-address-space/2-summary.md) 장애). 파이썬은 `python3 -X faulthandler`로 죽는 순간의 파이썬 줄을 얻는다(실험 B).
5. **스레드를 늘려도 빨라지지 않으면 경계에서 런타임의 규칙을 놓는지 본다.** 파이썬 확장이라면 그 함수가 GIL을 놓는지를 문서나 소스(`Py_BEGIN_ALLOW_THREADS`)에서 확인한다. 실험 E의 `ticker`처럼 무관한 스레드가 서는지로도 알 수 있다.
6. **호출 수를 센다.** 프로파일에서 경계를 넘는 작은 호출이 많이 보이면 묶는다 — 배열 · 버퍼를 한 번에 넘기고, 반복은 저편에서 돌린다.
7. **쓰지 않는 선택도 본다.** 네이티브 의존성 하나는 빌드 · 배포(아키텍처와 libc — [architecture/09](../../architecture/09-isa-and-machine-code/2-summary.md) · [os/29](../../os/29-linking-and-loading/2-summary.md) 장애 3 · 4) · 디버깅 · 메모리 안전([20](../20-undefined-behavior-and-memory-safety/2-summary.md))의 경계를 함께 들여온다. 프로세스를 나눠 소켓이나 파이프로 말하면 느려지는 대신 저편의 충돌과 누수가 이쪽 프로세스를 죽이지 못한다.

## 장애 시나리오와 대처

### 1. 선언이 틀려 포인터가 잘린다 — 예외 없이 프로세스가 죽는다

- **현상**: 네이티브 함수를 부르는 줄에서 프로세스가 통째로 죽는다. 개발 PC에서는 될 때도 있다.
- **보이는 형태**: 파이썬 트레이스백 없이 `Segmentation fault`, 종료 코드 139. 컨테이너라면 재시작만 보인다.
- **원인**: 반환 타입을 적지 않아 64비트 주소가 `int`로 잘렸다(실험 B). 주소가 우연히 `int`에 들어가는 크기(2 GiB 아래)이면 값이 그대로라 죽지 않는다. 그래서 환경에 따라 될 때가 있다.
- **대처**: 쓰는 함수마다 `argtypes` · `restype`을 적는다. 죽는 자리는 `-X faulthandler`로 찾는다. 구조체를 넘긴다면 필드의 폭과 순서도 헤더와 대조한다(실험 A의 `Packed`는 죽지 않고 틀린 값을 냈다).

### 2. 힙은 멀쩡한데 RSS만 오른다 — 경계에서 잃어버린 메모리

- **현상**: 컨테이너가 며칠에 한 번 `OOMKilled`된다. 힙 그래프는 평평하다.
- **보이는 형태**: JVM이면 힙 사용량은 `-Xmx` 아래인데 컨테이너 메모리만 오른다. 파이썬이면 `tracemalloc`이 가리키는 곳이 없다.
- **원인**: 네이티브 쪽이 할당한 것을 넘겨받고 풀지 않았다. 문자열을 편하게 받는 선언이 주소를 버린 경우(실험 C), 닫지 않은 네이티브 자원(핸들 · 컨텍스트)이 이 모양이다. GC와 런타임의 메모리 도구는 이 메모리를 보지 못한다. 지우지 않은 JNI 전역 참조는 다르다. 자바 객체를 붙잡으므로 힙 그래프가 오른다.
- **대처**: 받은 포인터마다 해제 함수를 짝지어 부른다. 호스트 언어의 범위 장치(`try`-with-resources · `with` · `defer`)에 해제를 건다. 자바는 FFM의 아레나처럼 닫는 시점이 코드에 보이는 장치를 쓴다(실험 D). 찾는 법은 [reliability/37](../../reliability/37-memory-leak-and-heap-analysis/2-summary.md) 장애 2다.

### 3. 네이티브가 들고 있던 것을 런타임이 치웠다

- **현상**: 콜백이나 보관해 둔 포인터를 쓰는 기능이 가끔 엉뚱한 결과를 내거나 죽는다. 부하가 높거나 오래 돈 뒤에 잦다.
- **보이는 형태**: Go는 `panic: runtime error: argument of cgo function has Go pointer to unpinned Go pointer`(검사가 잡은 경우). 파이썬은 충돌이거나, 실험 C처럼 오류 없이 다른 콜백이 불린다.
- **원인**: 네이티브 쪽이 포인터를 호출 너머로 보관했는데 런타임 쪽에는 그것을 붙잡는 참조가 없었다. GC가 객체를 걷어 가거나 옮겼다.
- **대처**: C가 보관하는 동안 런타임 쪽에서도 참조를 둔다(콜백 객체를 모듈 변수나 객체의 필드에). Go는 `runtime.Pinner`로 고정하거나 C 쪽 메모리(`C.malloc`)에 복사해 넘긴다. JNI는 전역 참조를 만들고, 끝나면 지운다. `GODEBUG=cgocheck=0`으로 검사를 끄는 것은 답이 아니다.

### 4. 네이티브 호출 하나가 런타임 전체를 세운다

- **현상**: 특정 기능을 쓸 때 서비스 전체가 잠깐씩 멈춘다. 헬스 체크가 타임아웃 나고 무관한 요청의 지연이 함께 오른다.
- **보이는 형태**: 파이썬이면 스레드를 늘려도 처리량이 그대로이고 CPU는 한 코어만 쓴다. JVM이면 critical 구간이 열려 있는 동안 GC가 시작되지 못하고 미뤄질 수 있다. 보통의 네이티브 호출은 GC를 막지 않는다(6절).
- **원인**: 파이썬 확장 함수가 GIL을 놓지 않고 오래 돈다(실험 E의 `PyDLL` 쪽). JVM에서는 `GetPrimitiveArrayCritical` 구간이 길다 — 명세는 VM이 이 구간 동안 GC를 잠시 끌 수 있다고 하고, 그 안에서 오래 돌지 말라고 적는다. JDK 21까지의 G1이 그렇다. JDK 22부터 G1은 영역을 고정하고 GC를 계속한다(JEP 423).
- **대처**: GIL을 놓는 확장 · 판을 쓰거나, 그 작업을 다른 프로세스로 옮긴다([15](../15-gil-and-runtime-constraints/2-summary.md) 적용 2). 직접 쓴 확장이면 파이썬 객체를 건드리지 않는 구간을 `Py_BEGIN_ALLOW_THREADS`로 싼다. JNI의 critical 구간은 복사만 하고 곧바로 나온다.

### 5. panic · 예외가 경계를 넘다가 프로세스가 중단된다

- **현상**: 드문 입력에서 서비스가 로그 한두 줄을 남기고 죽는다. 호스트 언어의 예외 처리기는 돌지 않았다.
- **보이는 형태**: `panic in a function that cannot unwind` 뒤 `SIGABRT`(134). JVM 안에서도 같다. 네이티브 코드가 스스로 `abort()`를 부른 것이라 `hs_err_pid<pid>.log`가 남지 않을 수 있다(Temurin 25.0.1에서 `abort()`를 부르는 C 함수를 FFM으로 부르자 134로 끝나고 파일이 없었다. 널 주소에 쓰는 함수에서는 파일이 생겼다).
- **원인**: 경계로 내보낸 함수 안에서 오류가 잡히지 않았다. C ABI에는 예외를 실어 보낼 자리가 없고, Rust는 1.81부터 이 경우를 중단으로 정했다(7절의 실험).
- **대처**: 경계의 함수는 안에서 오류를 전부 잡아 오류 코드로 돌려준다. 호스트 쪽 접착 코드가 그 코드를 자기 언어의 예외로 바꾼다. 받는 쪽도 반환값과 `errno`를 확인한다 — 무시하면 조용한 실패다.

## 핵심 문장

- 언어 사이의 공용어는 C ABI다. 이름 · 호출 규약 · 자료의 배치 셋을 맞추고, C ABI에 없는 것(예외 · 소유권 · 제네릭)은 경계에서 사라진다.
- 선언은 부르는 쪽이 적는 약속이다. 심볼 테이블에는 타입이 없어서, 틀린 선언은 오류가 아니라 잘린 포인터와 틀린 값이 된다.
- 경계를 넘는 포인터마다 "빌려준다 · 넘겨준다 · 복사해 준다" 가운데 하나가 정해져 있어야 하고, 넘겨받은 것은 만든 쪽의 함수로 푼다.
- GC는 네이티브가 든 포인터를 모른다. 런타임은 핸들 · 고정 · 힙 밖 메모리로 이를 풀고, 셋은 각각 접근의 값 · GC에 걸리는 제약 · 손으로 정하는 수명을 치른다.
- 네이티브로 나간 스레드는 런타임의 규칙 밖에 있다. 규칙(GIL)을 놓지 않고 나가면 런타임 전체가 그 호출을 기다린다.
- 경계는 굵게 넘는다. 호출 한 번의 값이 크고(실험에서 약 40배), 네이티브 메모리는 런타임의 도구에 보이지 않는다.

## 관련 주제·근거

- 선행
  - [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md) — ABI · 호출 규약 · 스택 프레임
  - [os/29-linking-and-loading](../../os/29-linking-and-loading/2-summary.md) — 심볼 · 동적 로더 · `dlopen`, 적용 5 "앱 런타임에서 보이는 모습"
  - [09-memory-management-models](../09-memory-management-models/2-summary.md) — 수동 · 참조 카운팅 · 추적 GC · 소유권
  - [10-garbage-collection](../10-garbage-collection/2-summary.md) — 객체를 옮기는 수집기 · STW
- 후속
  - [14-concurrency-models](../14-concurrency-models/2-summary.md) · [15-gil-and-runtime-constraints](../15-gil-and-runtime-constraints/2-summary.md) — 읽는 차례의 다음. GIL과 "C 확장이 GIL을 놓는다"의 실험
  - [20-undefined-behavior-and-memory-safety](../20-undefined-behavior-and-memory-safety/2-summary.md) — 경계 저편의 메모리 오류가 무엇이 되나
  - [reliability/37-memory-leak-and-heap-analysis](../../reliability/37-memory-leak-and-heap-analysis/2-summary.md) · [os/13-oom-and-memory-limits](../../os/13-oom-and-memory-limits/2-summary.md) — 힙 밖 누수를 찾는 법 · RSS와 `OOMKilled`
- 연결
  - [architecture/09-isa-and-machine-code](../../architecture/09-isa-and-machine-code/2-summary.md) 6절 — JNI `.so`와 아키텍처 · [os/09-address-space](../../os/09-address-space/2-summary.md) — `hs_err_pid`와 종료 코드 134 · [08-error-handling-models](../08-error-handling-models/2-summary.md) · [29-interpreter-and-bytecode-vm](../29-interpreter-and-bytecode-vm/2-summary.md)
  - 문법: [playground — ctypes](../../../playground/python/python-advanced/05-ctypes-basics/2-summary.md) · [playground — Rust FFI](../../../playground/rust/rust-systems/03-ffi-c-calling/2-summary.md)
- 문서·소스(모두 2026-12-24에 원문을 받아 읽음)
  - libffi README(3.8.3) — "What is libffi?" <https://github.com/libffi/libffi/blob/master/README.md>
  - Python 3.12 문서 — `ctypes`(반환 타입의 기본값 · `CDLL` · `PyDLL` · 콜백의 참조 · 기본 타입의 변환 · `faulthandler`) <https://docs.python.org/3.12/library/ctypes.html> · Python/C API "Thread State and the Global Interpreter Lock" <https://docs.python.org/3.12/c-api/init.html> · "Reference Count Details" <https://docs.python.org/3.12/c-api/intro.html> · "Memory Management" 개요 <https://docs.python.org/3.12/c-api/memory.html> · CPython v3.12.3 `Modules/_ctypes/callproc.c`(`ffi_call`) <https://github.com/python/cpython/blob/v3.12.3/Modules/_ctypes/callproc.c> · `Modules/_ctypes/callbacks.c`(`Py_ffi_closure_free` · `PyGILState_Ensure`) <https://github.com/python/cpython/blob/v3.12.3/Modules/_ctypes/callbacks.c>
  - JNI 명세(JDK 21) — 2장 Design Overview(Global and Local References · Implementing Local References · Accessing Primitive Arrays · Exception Handling) <https://docs.oracle.com/en/java/javase/21/docs/specs/jni/design.html> · 4장 `GetPrimitiveArrayCritical` <https://docs.oracle.com/en/java/javase/21/docs/specs/jni/functions.html>
  - JEP 454: Foreign Function & Memory API(JDK 22) <https://openjdk.org/jeps/454> · JEP 442(Third Preview, JDK 21) <https://openjdk.org/jeps/442> · JEP 472: Prepare to Restrict the Use of JNI(JDK 24) <https://openjdk.org/jeps/472> · JEP 423: Region Pinning for G1(JDK 22) <https://openjdk.org/jeps/423> · `java.lang.foreign.Arena` API 문서(JDK 21) <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/foreign/Arena.html>
  - OpenJDK jdk-21-ga `src/hotspot/share/utilities/globalDefinitions.hpp` — `JavaThreadState`의 주석 <https://github.com/openjdk/jdk/blob/jdk-21-ga/src/hotspot/share/utilities/globalDefinitions.hpp> · `src/hotspot/share/runtime/safepoint.cpp` — 세이프포인트로 모으는 다섯 경우의 주석 <https://github.com/openjdk/jdk/blob/jdk-21-ga/src/hotspot/share/runtime/safepoint.cpp>
  - Go 1.27.1 `src/cmd/cgo/doc.go` — "Go references to C"(`C.CString`) · "Passing pointers" <https://github.com/golang/go/blob/go1.27.1/src/cmd/cgo/doc.go> · `src/runtime/cgocall.go` 머리 주석 <https://github.com/golang/go/blob/go1.27.1/src/runtime/cgocall.go> · `src/runtime/pinner.go` <https://github.com/golang/go/blob/go1.27.1/src/runtime/pinner.go> · go-sqlite3 README <https://github.com/mattn/go-sqlite3/blob/master/README.md>
  - The Rust Reference — External blocks <https://doc.rust-lang.org/reference/items/external-blocks.html> · Type layout(The `Rust` representation · The `C` representation) <https://doc.rust-lang.org/reference/type-layout.html> · Panic("Unwinding across FFI boundaries") <https://doc.rust-lang.org/reference/panic.html> · "Announcing Rust 1.81.0"(Abort on uncaught panics in extern "C" functions) <https://blog.rust-lang.org/2024/09/05/Rust-1.81.0/>
  - System V AMD64 ABI Draft 0.99.6 — 3.1.2 "Aggregates and Unions" <https://refspecs.linuxbase.org/elf/x86_64-abi-0.99.pdf> · Itanium C++ ABI 5.1.2 "General Structure"(맹글링) <https://itanium-cxx-abi.github.io/cxx-abi/abi.html>
- 실험 목록(2026-12-24, Linux 7.0 x86-64 · i7-13700HX · glibc 2.39 · 일반 사용자)
  - gcc · g++ 13.3.0: `add`의 심볼 셋과 링크 실패 · 성공(실험 A)
  - CPython 3.12.3 `ctypes` + C 공유 라이브러리 하나: 구조체의 배치(`Rec` · `Packed`) · 반환 타입 없는 포인터(기본 · `-X faulthandler`) · 1 MiB × 200의 누수와 해제 · 콜백의 참조(각 3회) · `CDLL`과 `PyDLL`(3회)
  - Go 1.27.1 cgo: 문자열 왕복(`C.CString` → C의 `malloc` → `C.GoString` · 양쪽 `C.free`) · 고정하지 않은 포인터의 panic과 `runtime.Pinner` · `cgocheck=0` · 호출의 값(2000만 번 × 3회)
  - Temurin 25.0.1: FFM으로 `strlen` 부르기 · 힙 밖 256 MiB와 아레나 닫기 · 닫은 뒤의 접근. 같은 소스는 Temurin 21.0.5에서 `--enable-preview` 없이 컴파일되지 않았다("Linker is a preview API"). FFM으로 부른 C 함수가 `abort()`할 때와 널 주소에 쓸 때의 `hs_err` 파일
  - rustc 1.92.0: `extern "C"` 함수 안의 panic
  - 돌리지 않음: JNI(지역 · 전역 참조 · critical 구간 · 대기 중인 예외 — 명세 인용), HotSpot의 세이프포인트와 네이티브 스레드(소스의 주석 인용), CPython C 확장을 직접 짓는 것(`Py_BEGIN_ALLOW_THREADS` — 문서 인용), Windows의 `long` 폭(JEP 인용)
