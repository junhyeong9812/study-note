# language/30-ffi-abi-and-language-interop — 질문

## 질문

1. (왜) `int add(int a, int b) { return a + b; }` 한 줄을 세 가지로 컴파일해 심볼을 봤다. `add_c.o`는 C로, `add_cpp.o`는 C++로, `add_wrapped.o`는 앞에 `extern "C"`를 붙인 C++로 컴파일한 것이다. C로 쓴 `caller.c`는 `int add(int a, int b);`를 선언하고 부른다. 아래의 링크는 왜 실패하나? `extern "C"`가 바꾼 것과 바꾸지 않은 것은 무엇인가? 이름 말고 두 기계어가 맞물리려면 더 맞아야 하는 것 둘을 들고, Rust와 Go처럼 C가 아닌 두 언어가 서로를 부를 때도 가운데에 C의 꼴이 놓이는 까닭을 말하라.

   ```text
   add_c.o: 0000000000000000 T add
   add_cpp.o: 0000000000000000 T _Z3addii
   add_wrapped.o: 0000000000000000 T add

   $ g++ caller.o add_cpp.o -o bad
   /usr/bin/ld: caller.o: in function `main':
   caller.c:(.text+0x13): undefined reference to `add'
   ```

2. (예측) x86-64 리눅스에서 아래 구조체의 `sizeof`와 세 필드의 오프셋은 얼마인가(`char` 1 · `double` 8 · `int` 4바이트)? 파이썬 쪽에서 같은 세 필드를 **패딩 없이** 이어 붙인 13바이트로 만들어 `(b"A", 3.5, 7)`을 담고 그 주소를 `rec_value`에 넘기면 어떤 일이 일어나겠는가 — 오류가 나는가, 3.5가 나오는가, 다른 값이 나오는가? 까닭을 말하라.

   ```c
   struct rec { char tag; double value; int count; };
   double rec_value(const struct rec *r) { return r->value; }
   ```

3. (장애 진단) 아래 C 함수 둘을 공유 라이브러리로 만들고 파이썬 스크립트로 불렀다. 스크립트는 첫 `print`까지 찍고 죽었다. `lib_name()`이 돌려준 값은 왜 이런 꼴인가? 둘째 호출은 왜 파이썬 예외가 아니라 프로세스의 죽음이 되나? 같은 스크립트가 어떤 실행에서는 값이 `0x20e14030`처럼 찍히는데, 그 실행은 왜 그렇게 보이나? 고치는 법과, 이런 죽음이 난 파이썬 줄을 찾는 법을 말하라.

   ```c
   static const char NAME[] = "libffi-demo";
   const char *lib_name(void) { return NAME; }
   size_t text_len(const char *s) { return strlen(s); }
   ```

   ```python
   import ctypes
   lib = ctypes.CDLL("./libdemo.so")
   p = lib.lib_name()
   print("lib_name() =", hex(p & 0xFFFFFFFFFFFFFFFF), flush=True)
   print("text_len(p) =", lib.text_len(p), flush=True)
   ```

   ```text
   lib_name() = 0xffffffff8c02b030
   세그멘테이션 오류 (코어 덤프됨)
   exit=139
   ```

4. (장애 진단) 아래 스크립트는 C 라이브러리에서 1 MiB짜리 보고서를 200번 받아 길이만 더한다. 다 돌고 난 뒤의 측정이 아래와 같다. 파이썬 쪽에는 남은 객체가 없는데 RSS는 왜 늘었나? `tracemalloc`은 왜 그것을 보지 못하나? 이 코드는 포인터를 넘겨받을 때의 약속 셋(빌려준다 · 넘겨준다 · 복사해 준다) 가운데 무엇을 무엇으로 잘못 읽었나? 라이브러리를 고치지 않고 파이썬 쪽을 어떻게 고치나?

   ```c
   char *make_report(size_t n) {
       char *p = malloc(n + 1);
       memset(p, 'x', n);
       p[n] = '\0';
       return p;
   }
   void free_report(char *p) { free(p); }
   ```

   ```python
   lib.make_report.argtypes = [ctypes.c_size_t]
   lib.make_report.restype = ctypes.c_char_p
   total = 0
   for i in range(200):
       text = lib.make_report(1 << 20)
       total += len(text)
       del text
   ```

   ```text
   start      rss=   11.8 MiB
   after 200  rss=  212.9 MiB  read=200 MiB  tracemalloc current=0.00 MiB peak=1.00 MiB
   ```

5. (예측) C 라이브러리가 함수 포인터를 받아 전역 변수에 보관했다가 나중에 부른다. 파이썬 스크립트는 아래와 같다. `fire(21)`은 어떤 결과들이 될 수 있는가? 42가 보장되지 않는 까닭을 "누가 무엇을 들고 있나"로 설명하고, 한 줄을 고쳐 바로잡아라.

   ```c
   typedef int (*on_event)(int);
   static on_event saved;
   void set_handler(on_event f) { saved = f; }
   int fire(int x) { return saved(x); }
   ```

   ```python
   import ctypes, gc
   lib = ctypes.CDLL("./libdemo.so")
   HANDLER = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int)

   def double(x):
       return x * 2

   lib.set_handler(HANDLER(double))
   gc.collect()
   others = [HANDLER(lambda x: x + i) for i in range(1000)]
   print(lib.fire(21))
   ```

6. (왜) 추적 GC는 살아 있는 객체를 옮길 수 있고, 그러려면 그 객체를 가리키는 참조를 전부 알아야 한다. 네이티브 코드가 든 포인터는 GC가 모른다. 런타임이 이 문제에 내놓은 답 셋을 들고, 각각이 치르는 것을 하나씩 말하라. JNI의 지역 참조와 전역 참조는 그 셋 가운데 어디에 속하고 둘은 무엇이 다른가? 네이티브 코드가 자바 객체를 호출이 끝난 뒤에도 쓰려면 무엇을 해야 하고, 그것을 잊으면 어떤 증상이 되나?

7. (예측) 아래 Go 프로그램을 기본 설정으로 돌리면 어떻게 되나? `h` 자체를 C에 넘기는 것은 되는데 무엇이 규칙에 걸리나? 고치는 길 둘을 말하라. `GODEBUG=cgocheck=0`으로 돌리면 7이 찍힌다. 이것을 해결로 볼 수 없는 까닭은?

   ```go
   /*
   typedef struct { int *counter; } holder;
   static int read_counter(holder *h) { return *h->counter; }
   */
   import "C"
   import "fmt"

   func main() {
       n := new(C.int)
       *n = 7
       h := &C.holder{counter: n}
       fmt.Println(C.read_counter(h))
   }
   ```

8. (예측) C 함수 `spin(ms)`는 주어진 밀리초 동안 시계만 읽으며 CPU를 쓴다(파이썬 객체를 건드리지 않는다). 코어가 넉넉한 PC의 CPython 3.12(기본 빌드)에서 스레드 네 개가 각자 `spin(500)`을 부르고, 그동안 다섯째 스레드는 10 ms마다 깨어나 파이썬 변수를 1씩 올린다. 같은 라이브러리를 `ctypes.CDLL`로 열었을 때와 `ctypes.PyDLL`로 열었을 때, 네 호출이 다 끝날 때까지의 시간과 다섯째 스레드가 센 횟수는 각각 어느 정도이겠는가? 까닭을 말하라. JVM(HotSpot)은 GC를 하려고 스레드들을 모을 때 네이티브 코드 안에 있는 스레드를 어떻게 다루고, 그래도 되는 까닭은 무엇인가?

   ```python
   lib = loader("./libdemo.so")          # loader = ctypes.CDLL 또는 ctypes.PyDLL
   lib.spin.argtypes = [ctypes.c_long]
   lib.spin.restype = None
   workers = [threading.Thread(target=lib.spin, args=(500,)) for _ in range(4)]
   ```

9. (경계) 아래 Rust 프로그램(rustc 1.92)에서 `f(-1)`의 panic을 `catch_unwind`가 잡는가? 프로세스는 어떻게 끝나나? 까닭을 C ABI에 무엇이 없는지로 설명하고, 다른 언어에서 불릴 함수의 오류를 어떻게 내보내야 하는지 말하라. 이어서 — 같은 `add(a, b)`를 Go 함수로 부르면 한 번에 약 2.6 ~ 2.8 ns, cgo로 C 함수를 부르면 약 105 ~ 109 ns가 걸렸다. `add`의 몸은 같은데 이 차이는 어디서 나오나? 원소 100만 개를 네이티브 함수로 처리해야 할 때 이 수치가 말해 주는 설계는?

   ```rust
   extern "C" fn callback(x: i32) -> i32 {
       if x < 0 {
           panic!("negative input");
       }
       x * 2
   }

   fn main() {
       let f: extern "C" fn(i32) -> i32 = callback;
       println!("{}", f(21));
       let caught = std::panic::catch_unwind(|| f(-1));
       println!("caught: {:?}", caught.is_err());
   }
   ```

10. (연결) 최대 힙을 32 MiB로 둔(`-Xmx32m`) 자바 프로그램이 네이티브 라이브러리와 나눠 쓸 버퍼를 힙 밖에 잡았다. 아래는 프로그램이 스스로 찍은 힙 사용량과 프로세스의 RSS다. 힙 상한이 32 MiB인데 RSS가 312 MiB가 될 수 있는 까닭은? 셋째 줄에서 RSS가 곧바로 돌아온 까닭과, 넷째 줄이 엉뚱한 메모리를 읽는 대신 예외가 된 까닭은? 운영에서 "컨테이너는 `OOMKilled`되는데 힙 그래프는 평평하다"는 신고를 받았다면, 이 출력이 알려 주는 대로 무엇과 무엇을 견주어 보고 무엇을 의심하겠는가? 포인터의 소유권 약속과 이어서 답하라.

    ```text
    start          heap=5 MiB rss=54 MiB (max heap 32 MiB)
    256 MiB filled heap=6 MiB rss=312 MiB
    arena closed   heap=6 MiB rss=56 MiB
    after close -> java.lang.IllegalStateException: Already closed
    ```
