# language/31-webassembly-and-sandboxed-runtimes — WebAssembly와 격리 런타임: 선형 메모리, import와 호스트 함수, 능력 기반 권한 — 정리 (힌트)

## 해결하는 문제

[24](../24-aot-native-image-and-startup/2-summary.md)는 시작 시간을 줄이려고 "빌드할 때 보이는 것이 전부"라는 닫힌 세계를 가정했다. 이 주제는 닫힌 세계를 다른 목적에 쓴다. **남이 쓴 코드를 내 프로세스 안에서 돌리되, 내가 건네준 것 밖으로는 나가지 못하게** 하는 것이다.\
24 뒤에 읽고 [25](../25-lto-pgo-and-binary-size/2-summary.md)로 넘어간다. 재료는 [01](../01-compile-interpret-jit/2-summary.md)의 바이트코드, [29](../29-interpreter-and-bytecode-vm/2-summary.md)의 스택 기계와 실행 전 검증, [20](../20-undefined-behavior-and-memory-safety/2-summary.md)의 메모리 안전이다. 브라우저에서 화면을 만드는 기술로서의 WebAssembly는 이 글의 범위가 아니다.

- *WebAssembly(Wasm)*: 명세의 첫 문장은 "a safe, portable, low-level code format designed for efficient execution and compact representation"이다(Core Specification 3.0, Introduction). 약어가 아니라 줄임말이라 `WASM`으로 쓰지 않는다(같은 절의 주석).
- *호스트(host, embedder)*: Wasm 코드를 불러들여 돌리는 쪽의 프로그램. *게스트(guest)*: 그 안에서 도는 Wasm 코드. *런타임*: 호스트 안에서 Wasm을 검증 · 번역 · 실행하는 부품(Wasmtime · V8 등).
- *샌드박스*: 안의 코드가 밖에 닿는 길을 정해 둔 실행 환경. 컨테이너와 VM 쪽의 샌드박스는 [security/32](../../security/32-container-and-sandbox-isolation/2-summary.md)가 다룬다.

```text
  (가) 네이티브 플러그인(.so)      (나) 다른 프로세스 · 컨테이너         (다) Wasm 인스턴스
  ┌──────────────────────┐      ┌────────┐        ┌──────────┐      ┌─────────────────────────┐
  │ 호스트  │  플러그인     │      │ 호스트  │─ 소켓 ─│ 플러그인   │      │ 호스트  ┌──────────────┐ │
  │    같은 주소 공간       │      └────────┘        └──────────┘      │        │ 게스트 + 메모리 │ │
  └──────────────────────┘                                           └────────┴──────────────┴─┘
   경계 없음 · 함수 호출            경계 = 커널 · 메시지 왕복               경계 = 검증기 + 런타임 · 함수 호출
```

쉬운 예: 회사가 외부 계약자에게 일을 맡긴다.
- 사원증을 내준다. 계약자는 건물 어디든 간다. 일은 빠르지만 실수 하나가 회사 전체의 일이 된다.
- 다른 건물에서 일하게 한다. 안전하지만 서류가 오갈 때마다 퀵을 불러야 한다.
- 건물 안에 방 하나를 내준다. 계약자는 방 안의 사물함 번호로만 물건을 가리킬 수 있고, 방 밖의 것은 회사가 창구로 건네준 도구로만 쓴다. 창구에 없는 일은 부탁할 방법이 없다.

똑같은 구조다.\
(가)는 [30](../30-ffi-abi-and-language-interop/2-summary.md)의 네이티브 호출이고, (나)는 [os/28](../../os/28-containers-namespaces-cgroups/2-summary.md) · security/32의 격리다. (다)의 방이 선형 메모리, 사물함 번호가 게스트의 포인터, 창구가 import다.

실무 예:
- 프록시에 사용자가 쓴 필터를 넣는다. Envoy는 Proxy-Wasm 규격으로 쓴 Wasm 모듈을 HTTP 필터로 돌린다(Envoy 문서 "Wasm").
- 플러그인이 `RuntimeError: memory access out of bounds`를 냈는데 호스트 프로세스는 살아 있다.
- 새 플러그인을 올리자 `LinkError: … function import requires a callable`로 인스턴스가 만들어지지 않는다.
- 플러그인 하나가 끝나지 않아 그것을 부른 호스트 스레드가 돌아오지 않는다.

## 동작·원리

### 1. 격리를 어디에 두나 — 커널이 아니라 코드의 형식에

프로세스 격리는 **무엇이든 할 수 있는 기계어**를 돌리고, 하면 안 되는 일을 커널과 하드웨어가 붙잡는다([os/09](../../os/09-address-space/2-summary.md)의 주소 공간, [os/02](../../os/02-system-calls/2-summary.md)의 시스템 콜). Wasm은 거꾸로다. 코드의 형식에 "밖"을 가리킬 낱말이 없다.

```text
                   경계를 지키는 것         안의 코드가 부를 수 있는 것      경계를 넘는 값
  ───────────────────────────────────────────────────────────────────────────────────────
  네이티브 플러그인   없다                    시스템 콜 전부 · 호스트의 메모리   포인터 그대로
  프로세스 · 컨테이너  커널(주소 공간 · 필터)    커널이 허락한 시스템 콜          직렬화한 메시지
  Wasm 인스턴스      검증기 + 런타임          import로 받은 함수뿐             숫자 + 선형 메모리의 복사
```

- 명세의 Security Considerations: "WebAssembly provides no ambient access to the computing environment in which code is executed." 환경과의 상호작용은 호스트가 주고 모듈이 import한 함수를 부르는 것으로만 일어난다(같은 절).
- Wasm 명령 집합에는 시스템 콜 명령도, 임의의 주소로 뛰는 명령도, 주소 공간의 아무 곳이나 읽는 명령도 없다. 할 수 있는 일은 크게 넷이다 — 자기 스택의 값 계산, 자기 선형 메모리와 전역 변수 읽고 쓰기(3절), 번호로 고른 함수 부르기(4절), import한 함수 부르기(5절).

맞바꿈은 이렇다. 프로세스 격리는 어떤 언어 · 어떤 바이너리든 그대로 돌린다. 대신 경계를 넘을 때마다 커널을 거친다([os/30](../../os/30-ipc/2-summary.md)). Wasm은 경계를 함수 호출로 넘는다. 대신 코드를 Wasm으로 다시 컴파일해야 하고, 호스트가 내준 함수 밖의 일(스레드 · 소켓 · 파일)은 호스트가 그 함수를 만들어 줘야 쓸 수 있다.

### 2. 모듈과 검증 — 돌리기 전에 거절한다

Wasm 프로그램의 단위는 *모듈*이다. 명세는 의미를 세 단계로 나눈다(Overview, Semantic Phases).

```text
  .wasm 바이트 ──▶ 디코딩 ──▶ 검증 ──▶ (기계어로 번역) ──▶ 인스턴스화 ──▶ 호출
                              │                              │
                              │ 형 · 스택 깊이 · 분기와        │ import를 전부 채운다
                              │ 호출의 대상이 맞는가            │ 메모리 · 표 · 전역을 만든다
                              ▼                              ▼
                        틀리면 모듈 전체를 거절         못 채우면 인스턴스가 없다
```

- *모듈*: 함수 · 표 · 선형 메모리 · 전역 변수의 정의와 import · export의 목록을 담은 바이너리(Overview, Modules). 코드일 뿐 상태가 없다.
- *인스턴스*: 모듈을 실제로 돌릴 수 있게 만든 것. 명세는 "the dynamic representation of a module, complete with its own state and execution stack"이라고 적는다. 모듈 하나에서 인스턴스를 여럿 만들 수 있고, 모듈이 정의한 메모리는 인스턴스마다 따로 생긴다(적용의 실험이 1만 개를 만든다).
- 계산 모형은 스택 기계다([29](../29-interpreter-and-bytecode-vm/2-summary.md) 4절). 다른 점은 제어 흐름이다. 명세: "Control flow is structured, meaning it is expressed with well-nested constructs such as blocks, loops, and conditionals. Branches can only target such constructs." 번호로 아무 명령에나 뛰는 `goto`가 없다.
- 검증은 함수마다 명령 열의 형을 검사해 "the operand stack is used consistently"를 확인한다(같은 절). 29의 7절에서 JVM이 클래스를 연결할 때 하는 일과 같은 자리다. CPython은 이 단계가 없다고 거기서 적었다.
- 설계 목표에 "can be decoded, validated, and compiled in a fast single pass"가 들어 있다(Introduction, Design Goals). Overview의 주석은 형 체계 덕에 "the stack height, and thus any referenced register, is always known statically"라고 적는다. 스택의 깊이가 실행 전에 정해진다는 뜻이다.

### 실험 A: 검증이 거절하는 모듈

함수 하나짜리 모듈 다섯을 만들어 Node의 `WebAssembly.validate`와 `new WebAssembly.Module`에 넣는다. 이 PC에는 글자 꼴(WAT)을 바이너리로 바꾸는 도구가 없다. 그래서 명령마다 바이트를 내는 작은 조립 함수를 Node 스크립트로 써서 모듈을 만들었다. 이 글의 `wat` 블록은 그렇게 만든 모듈을 사람이 읽는 꼴로 적은 것이다.

(실험, Node 18.19.1 · V8 10.2 · Linux 7.0 x86-64, 2026-12-31 · 함수는 모두 `(func (result i32) …)`이고 가운데 칸이 그 몸 · 다섯 모두 `WebAssembly.validate`는 `false` · 오른쪽은 `new WebAssembly.Module`이 던진 `CompileError`의 글에서 앞의 `WebAssembly.Module(): Compiling function #0 failed: `와 뒤의 위치 표시를 뺀 것)

```text
underflow  i32.const 1  i32.add               not enough arguments on the stack for i32.add (need 2, got 1)
mismatch   i32.const 1  f64.const 1  i32.add  i32.add[1] expected type i32, found f64.const of type f64
badjump    i32.const 1  br 5                  invalid branch depth: 5
badcall    i32.const 1  call 9                function index #9 is out of bounds
nomemory   i32.const 0  i32.load              memory instruction with no memory
```

- 다섯 가운데 하나도 실행되지 않았다. 스택이 모자란 것, 형이 틀린 것, 없는 곳으로 뛰거나 부르는 것은 **돌려 보기 전에** 걸린다.
- 그래서 3 ~ 5절의 규칙은 "지키기로 한 약속"이 아니라 검증을 지난 모듈이면 성립하는 성질이다. 검증이 보지 못하는 것은 실행 중의 값(주소 · 표의 번호 · 나누는 수)이고, 그것은 실행 때의 검사와 트랩이 맡는다.
  - *트랩(trap)*: 실행을 그 자리에서 끝내는 사건. 명세: "Traps cannot be handled by WebAssembly code, but are reported to the outside environment, where they typically can be caught."

### 3. 선형 메모리 — 주소는 배열의 번호다

- *선형 메모리(linear memory)*: 명세의 정의는 "a contiguous, mutable array of raw bytes"다(Overview). 처음 크기로 만들어지고 실행 중에 자랄 수 있다.

```text
  호스트 프로세스의 주소 공간
  ┌───────────────────────────────────────────────────────────────────┐
  │ 호스트의 힙 · 스택 · 코드         런타임의 것: 번역한 기계어 ·         │
  │                                  호출 스택 · 함수 표 · 전역 변수      │
  │      ┌──────────────────────────────────────┐                     │
  │      │ 인스턴스의 선형 메모리 (바이트 배열)     │                     │
  │      │ [0] [1] [2] ...            [크기 - 1] │ ← 쪽(64 KiB) 단위로 자란다
  │      └──────────────────────────────────────┘                     │
  └───────────────────────────────────────────────────────────────────┘
   게스트의 "포인터" = 이 배열의 번호. 배열 밖을 가리키는 번호는 트랩이 된다.
```

- **주소가 번호다.** 명세는 32비트 정수가 "also serve as Booleans and as memory addresses"라고 적는다. C의 포인터는 컴파일하면 이 배열의 오프셋이 된다. 호스트의 가상 주소는 게스트에게 보이지 않는다(Wasmtime Security 문서: "implementations details such as virtual addresses are hidden from applications").
- **경계는 배열의 끝이다.** "A trap occurs if an access is not within the bounds of the current memory size."(Overview) 크기는 쪽 단위이고 한 쪽은 65536바이트다(명세 Runtime Structure, Memory Instances — "64 Ki"). 메모리 형에 최대 쪽 수를 적으면 그 너머로는 자라지 못한다.
- **주소의 폭.** 번호가 `i32`면 배열은 4 GiB를 넘지 못한다. 2025년 9월에 확정된 3.0은 메모리의 주소 형으로 `i64`도 고를 수 있게 했다(webassembly.org "Wasm 3.0 Completed"). 한 모듈이 메모리를 여럿 갖는 것도 3.0에서 들어왔다.
- **경계 안은 지켜 주지 않는다.** 이것이 가장 자주 잘못 읽히는 자리다. 명세의 Design Goals는 "memory-safe, sandboxed environment"라고 쓰고 바로 주석을 단다 — "No program can break WebAssembly’s memory model. Of course, it cannot guarantee that an unsafe language compiling to WebAssembly does not corrupt its own memory layout, e.g. inside WebAssembly’s linear memory." 지켜지는 것은 **호스트**이지 게스트의 자료가 아니다.
  - webassembly.org Security 문서도 같다: "Data stored in linear memory can overwrite adjacent objects, since bounds checking is performed at linear memory region granularity and is not context-sensitive." [20](../20-undefined-behavior-and-memory-safety/2-summary.md)의 네 축으로 말하면, 공간 오류 가운데 "배열 밖"만 트랩이 되고 "배열 안의 옆 객체"는 그대로 남는다.
- **검사의 값.** 접근마다 비교 명령을 넣지 않고도 할 수 있다. Wasmtime 문서는 기본 설정에서 선형 메모리 접근에 경계 검사 코드가 없다고 적고, 까닭을 "the reliance on page faults to instead detect out-of-bounds accesses"라고 한다. 배열 밖의 주소에 닿아 나는 페이지 폴트([os/10](../../os/10-paging-and-tlb/2-summary.md))를 트랩으로 바꾸는 방식이다. 어떻게 주소를 비워 두는지는 이 글에서 확인하지 않았다.

### 실험 B: 경계 밖은 트랩, 경계 안은 조용하다

처음 1쪽, 최대 2쪽의 메모리를 가진 모듈이다.

```wat
(module
  (memory (export "memory") 1 2)
  (func (export "load")  (param i32) (result i32) local.get 0 i32.load)
  (func (export "store") (param i32 i32) local.get 0 local.get 1 i32.store)
  (func (export "grow")  (param i32) (result i32) local.get 0 memory.grow)
  (func (export "size")  (result i32) memory.size))
```

먼저 `store(0, 42)`를 부르고 아래 차례로 부른다. `i32.load`는 4바이트를 읽는다.

(실험, Node 18.19.1 · V8 10.2, 2026-12-31 · 화살표 왼쪽은 부른 것, 오른쪽은 돌아온 값이나 호스트가 잡은 예외)

```text
pages = 1  buffer bytes = 65536
load(0)        -> 42
load(65532)    -> 0
load(65533)    -> RuntimeError: memory access out of bounds
load(-1)       -> RuntimeError: memory access out of bounds
store(70000,1) -> RuntimeError: memory access out of bounds
load(0) again  -> 42
grow(1)        -> 1
pages = 2  buffer bytes = 131072
load(65533)    -> 0
store(70000,1) -> undefined
grow(1)        -> -1
```

- 65532는 마지막 4바이트라 읽히고, 65533부터는 한 바이트라도 밖이라 트랩이다. `-1`은 부호 없는 수로 4294967295번이다.
- 트랩은 호스트의 예외가 됐고 호스트는 계속 돌았다. 인스턴스도 그대로라 그 뒤의 `load(0)`이 42를 냈다. JS API 명세도 "traps do not, in general, prevent future execution"이라고 적는다.
- 주소 0은 배열의 첫 칸이라 그냥 읽힌다. 네이티브에서 널 포인터를 읽으면 나던 `SIGSEGV`가 여기에는 없다.
- `grow(1)`은 자라기 전의 쪽 수(1)를 돌려주고, 최대에 닿은 뒤에는 -1이다. 자란 뒤에는 방금 트랩이던 주소가 읽힌다.

이번에는 경계 **안**이다. 모듈은 1024번부터 16바이트를 이름 버퍼로, 바로 뒤 1040번을 `is_admin` 값으로 쓴다. `set_name`은 길이를 확인하지 않고 복사한다. 호스트가 2048번에 이름을 써 두고 `set_name(2048, 길이)`를 부른다.

```wat
(module
  (memory (export "memory") 1)
  (func (export "set_name") (param $src i32) (param $len i32)
    i32.const 1024  local.get $src  local.get $len  memory.copy)
  (func (export "is_admin") (result i32) i32.const 1040 i32.load))
```

(실험, Node 18.19.1 · V8 10.2, 2026-12-31 · 20바이트짜리 이름은 `A` 16개 뒤에 `01 00 00 00`)

```text
is_admin at start        -> 0
after set_name(5 bytes)  -> 0
after set_name(20 bytes) -> 1
set_name(len = 70000)    -> RuntimeError: memory access out of bounds
```

- 20바이트를 넣자 트랩 없이 옆의 값이 바뀌었다. 런타임이 보기에 1024번과 1040번은 같은 배열의 두 칸일 뿐이다.
- 배열 끝을 넘는 길이에서야 트랩이 났다. 샌드박스는 호스트를 지켰고, 게스트의 판단(`is_admin`)은 지키지 못했다.

### 4. 코드와 호출 스택은 선형 메모리 밖에 있다

네이티브 프로그램에서 버퍼 넘침이 무서운 까닭은 같은 메모리에 반환 주소와 함수 포인터가 함께 있기 때문이다([security/24](../../security/24-memory-safety-exploits/2-summary.md)). Wasm은 이것들을 게스트가 닿지 못하는 곳에 둔다.

- **호출 스택.** 명세는 호출이 "an implicit call stack that cannot be accessed directly"를 만든다고 적는다. Wasmtime 문서는 반환 주소가 구현만 닿는 메모리에 있어 "traditional stack-smashing attacks targeting return addresses impossible"이라고 적는다.
- **코드.** 선형 메모리에 쓴 바이트를 실행할 명령이 없다. webassembly.org Security: "compiled code is immutable and not observable at runtime".
- **함수 포인터.** 게스트에게 함수 포인터는 주소가 아니라 *표(table)*의 번호다. `call_indirect`는 번호로 표에서 함수를 꺼내 부르고, 그때 형을 대조한다 — "the type signature of the selected indirect function must match the type signature specified at the call site"(같은 문서). 번호가 표 밖이거나 형이 다르면 트랩이다.

  (실험, Node 18.19.1 · V8 10.2, 2026-12-31 · 표의 0번은 `(param i32) (result i32)`인 `$double`, 1번은 `(result i32)`인 `$secret` · `call(slot, x)`는 `call_indirect (type (param i32) (result i32))`로 부른다)

  ```text
  call(slot 0, 21) -> 42
  call(slot 1, 21) -> RuntimeError: null function or function signature mismatch
  call(slot 7, 21) -> RuntimeError: table index is out of bounds
  ```

- **남는 것.** 형이 같은 **다른 함수**의 번호로 바꿔 부르는 것은 막히지 않는다(위에서 `$secret`의 형만 `$unary`로 바꿔 돌리니 `call(slot 1, 21)`이 777을 냈다). 같은 문서는 이것을 "code reuse attacks against indirect calls"라고 부르고, 보호가 함수 단위의 굵기라고 적는다.
- **C의 지역 변수.** 주소를 취한 지역 변수는 호출 스택이 아니라 선형 메모리 안의 따로 된 스택에 놓인다(같은 문서 — "a separate user-addressable stack in linear memory"). 그래서 C로 쓴 게스트의 스택 넘침은 반환 주소 대신 **옆의 자료**를 덮는다. Lehmann 외(USENIX Security 2020)는 초록에서 네이티브에서는 완화책 때문에 통하지 않게 된 고전적인 취약점이 Wasm 바이너리에서는 "completely exposed"라고 적는다. webassembly.org의 문서는 스택 보호(SSP)를 Wasm 프로그램에 "not needed"라고 하고, 메모리 무작위화(ASLR과 비슷한 것)를 앞으로 더할 수 있는 보호로 든다. 반환 주소와 코드는 구조로 지켜지지만, 선형 메모리 안의 자료를 지키는 장치는 따로 주어지지 않는다는 뜻이다.

### 5. import와 호스트 함수 — 받은 것만 할 수 있다

모듈은 필요한 것을 이름으로 적어 둔다. 명세: import는 "a set of imports that are required for instantiation"이고 이름은 모듈 이름과 항목 이름의 두 단이다(Structure, Imports). 호스트는 인스턴스를 만들 때 그 이름마다 값을 대 준다.

- *호스트 함수*: "a function expressed outside WebAssembly but passed to a module as an import"(명세 Runtime Structure). 게스트가 밖의 일을 하는 길은 이것뿐이다.
- 그래서 **import 목록이 권한의 목록**이 된다. 명세의 Security Considerations: "An embedder can establish security policies suitable for a respective environment by controlling or limiting which functional capabilities it makes available for import." 목록은 모듈 파일을 읽으면 돌리기 전에 알 수 있다.
- 거꾸로 말하면 샌드박스의 세기는 **호스트 함수의 폭**을 넘지 못한다. 호스트가 `read_file(경로)`를 검사 없이 내주면 게스트는 호스트가 읽을 수 있는 파일 전부를 읽는다. 권한 있는 쪽이 남의 부탁을 자기 권한으로 들어주는 꼴이다([ai-engineering/32](../../ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md)의 혼동된 대리인).

**문자열이라는 형은 없다.** 코어 모듈의 함수가 주고받는 기본 형은 정수와 실수(`i32` · `i64` · `f32` · `f64`)다. 128비트 벡터와 참조(reference)도 있지만(Overview, Values), 참조는 게스트가 비트를 들여다볼 수 없는 값이다. 선형 메모리를 쓰는 게스트는 문자열 · 목록 · 구조체를 메모리에 써 두고 번호와 길이를 넘긴다.

```text
  게스트                                    호스트
  ─────────────────────────────────────────────────────────────────────────
  메모리[16..31) = "hello from wasm"
  i32.const 16 ─┐
  i32.const 15 ─┴─ call $log ───────────▶  log(ptr = 16, len = 15)
                                           게스트의 메모리[ptr .. ptr + len)을 읽어 복사한다
                                           ptr · len은 게스트가 준 숫자일 뿐이다
```

- [30](../30-ffi-abi-and-language-interop/2-summary.md) 3절의 "값 옮기기"와 같은 일이다. 다른 점은 반대편의 메모리를 들여다보는 쪽이 한쪽(호스트)뿐이라는 것이다. 호스트는 게스트의 메모리를 읽지만 게스트는 호스트의 메모리를 읽지 못한다.
- 이 약속(어느 숫자가 주소이고 어느 숫자가 길이인가, 누가 할당하나)은 코어 명세에 없다. Component Model 문서는 코어 모듈의 한계를 이렇게 적는다 — 문자열을 받는 함수는 "an integer offset into a memory and an integer representing the length of the string" 두 인자로 표현해야 한다. *Component Model*은 그 위에 문자열 · 레코드 같은 형과 호출 약속을 정해 두는 층이고, 인터페이스는 WIT라는 언어로 적는다(같은 문서).

### 실험 C: import를 주지 않으면 인스턴스가 없다

```wat
(module
  (import "env" "log" (func $log (param i32 i32)))
  (memory (export "memory") 1)
  (data (i32.const 16) "hello from wasm")
  (func (export "run") i32.const 16 i32.const 15 call $log))
```

(실험, Node 18.19.1 · V8 10.2, 2026-12-31 · 첫 줄은 `WebAssembly.Module.imports(모듈)` · 호스트의 `log`는 `new Uint8Array(memory.buffer, ptr, len)`으로 읽어 찍는다 · 오류 글에서 앞의 `WebAssembly.Instance(): `를 뺐다)

```text
imports = [{"module":"env","name":"log","kind":"function"}]
instantiate with {}       -> TypeError: Import #0 module="env" error: module is not an object or function
instantiate with env: {}  -> LinkError: Import #0 module="env" function="log" error: function import requires a callable
host log(ptr=16, len=15): "hello from wasm"
```

- 모듈이 요구하는 것은 돌리기 전에 목록으로 보인다. 호스트가 그것을 대 주지 않으면 실행은 시작도 하지 않는다. 게스트가 "없으면 다른 길로" 갈 방법이 없다.
- 이 모듈이 밖에 할 수 있는 일은 `log` 하나다. 파일도 시계도 네트워크도, 그것을 하는 함수를 호스트가 주기 전에는 없다.

### 6. 능력 기반 권한 — WASI와 미리 열어 준 디렉터리

호스트마다 import의 이름과 모양을 따로 정하면 모듈을 다른 호스트로 옮길 수 없다. 파일 · 시계 · 난수 같은 흔한 것의 이름을 맞춘 것이 WASI다.

- *WASI(WebAssembly System Interface)*: Wasm으로 컴파일한 소프트웨어를 위한 API 규격의 묶음(wasi.dev). 굵은 판은 0.1 · 0.2 · 0.3 셋이고 Preview 1 · 2 · 3으로도 부른다. 0.1은 코어 모듈이 `wasi_snapshot_preview1`이라는 이름의 함수들을 import하는 꼴이고, 0.2부터는 Component Model 위에서 WIT로 정의한다. 0.3.0은 2026년 6월 11일에 나왔고 비동기를 더했다(wasi.dev Roadmap).
- *주변 권한(ambient authority)*: 코드가 따로 건네받지 않아도 실행되는 자리 때문에 갖는 권한. 리눅스 프로세스는 사용자의 권한을 물려받아, 경로 이름만 알면 그 사용자가 읽을 수 있는 파일을 연다.
- *능력(capability)*: 주체가 들고 있는 "이 대상에 이 권한"의 표([security/15](../../security/15-access-control-models/2-summary.md) 2절). 리눅스의 capability(root 권한을 쪼갠 조각 — [os/40](../../os/40-users-permissions-and-capabilities/2-summary.md))와는 이름만 같다.

wasi.dev Security 문서: "Code running under WASI has no ambient authority: a WebAssembly module or component starts with no access to the outside world and can only perform operations that the host explicitly grants."

```text
  리눅스 프로세스                          WASI 0.1 모듈
  ───────────────────────────────────    ─────────────────────────────────────────────
  open("/etc/passwd")                     path_open(fd, "note.txt", ...)
    경로 이름 = 누구나 말할 수 있는 것          fd = 호스트가 시작할 때 건네준 디렉터리
    되는지는 프로세스의 uid가 정한다           받은 fd가 없으면 열어 달라고 말할 방법이 없다
```

- 0.1의 파일 열기는 `path_open(fd, …, path, …)`이다. 문서는 "This is similar to `openat` in POSIX."라고 적는다. 경로만으로 여는 함수가 없고, 기준이 될 디렉터리의 파일 디스크립터([os/21](../../os/21-files-and-descriptors/2-summary.md))가 먼저 있어야 한다.
- 그 디렉터리 디스크립터는 호스트가 시작할 때 넣어 준다(*preopen*). wasi.dev는 모듈이 `fd_read`를 부를 수 있어도 받은 디스크립터에만 부를 수 있고 "there is no way to ask for a new one"이라고 적는다.
- 0.2 이후는 능력 하나하나(파일 시스템 · 네트워크 · 환경 변수 · 시계 · 난수)가 따로 된 import다. 그래서 컴포넌트 파일만 읽어도 무엇을 요구하는지 알 수 있다(같은 문서 — "statically inspectable in the component binary itself").

### 실험 D: 같은 프로그램, 다른 권한

Go 프로그램 하나를 `GOOS=wasip1 GOARCH=wasm`으로 빌드했다(Go는 1.21부터 이 포트가 있다 — Go 블로그 "WASI support in Go"). 프로그램은 파일을 세 번 읽어 보고 두 번 써 보고, TCP로 연결해 보고, 환경 변수 둘을 읽는다. 호스트는 Node의 `node:wasi`다. `nothing`은 `preopens: {}` · `env: {}`로, `granted`는 임시 디렉터리 하나를 `/data`로 열어 주고 `env: { GREETING: 'hi' }`를 준 실행이다. 그 디렉터리에는 `note.txt`가 있다.

(실험, Go 1.27.1 `wasip1/wasm` · Node 18.19.1 `node:wasi` · Linux 7.0 x86-64, 2026-12-31 · 출력에서 고른 줄 · 모듈의 import는 20개이고 모두 `wasi_snapshot_preview1`의 것 — `path_open` · `fd_read` · `fd_write` · `fd_prestat_get` · `clock_time_get` · `random_get` · `environ_get` 등. 이름이 `sock_`으로 시작하는 것은 없다)

```text
--- nothing
read /data/note.txt          -> error: open /data/note.txt: Invalid argument
read /etc/passwd             -> error: open /etc/passwd: Invalid argument
getenv GREETING              -> ""
--- granted
read /data/note.txt          -> ok: "granted note\n"
read /etc/passwd             -> error: open /etc/passwd: Invalid argument
read /data/../../etc/passwd  -> error: open /data/../../etc/passwd: Invalid argument
write /data/out.txt          -> ok
write /tmp/out.txt           -> error: open /tmp/out.txt: Invalid argument
dial tcp 192.0.2.1:80        -> error: dial tcp 192.0.2.1:80: address 192.0.2.1:80: connect: Connection refused
getenv HOME                  -> ""
getenv GREETING              -> "hi"
```

- 호스트 프로세스(Node)는 `/etc/passwd`를 읽을 수 있고 `HOME`도 갖고 있다. 게스트에게는 둘 다 없다. 게스트가 가진 것은 호스트가 건넨 디렉터리 하나와 변수 하나다.
- 바이너리는 같다. 권한은 모듈 안이 아니라 **호스트가 인스턴스를 만드는 자리**에서 정해졌다.
- 연결이 안 된 것은 호스트가 막아서가 아니다. 소켓을 여는 함수가 import 목록에 없다. `Connection refused`는 Go 표준 라이브러리가 게스트 안에서 흉내 낸 네트워크의 오류다(Go 소스 `net/net_fake.go`).
- 파일 쪽의 `Invalid argument`도 읽는 법이 있다. Go 표준 라이브러리는 경로를 먼저 정리한 뒤 이름이 맞는 preopen을 찾고, 없으면 디스크립터 자리에 -1을 넣어 `path_open`을 부른다(Go 소스 `syscall/fs_wasip1.go`). 그래서 `/data/../../etc/passwd`는 `/etc/passwd`와 같은 꼴로 실패했다. Go를 거치지 않고 `/data`의 디스크립터에 `../../etc/passwd`를 바로 주면 Node 쪽이 `notcapable`(76)로 거절했다(같은 Node에서 `path_open`을 직접 불러 봄).
- Node 20부터는 `new WASI`에 `version: 'preview1'`을 꼭 적어야 한다(Node 문서 — 위 실험의 18.19.1에서는 적지 않아도 된다).
- 이 실험이 보인 것은 능력 모형의 **모양**이다. Node 문서는 자기 WASI 구현을 보안 경계로 쓰지 말라고 적는다 — "While the capability features are supported, they do not form a security model in Node.js. For example, the file system sandboxing can be escaped with various techniques."(Node.js 문서 WASI, Security) 믿을 수 없는 코드에는 그 보장을 내건 런타임을 쓴다.

### 7. 호스트가 맡는 것 — 시간 · 메모리 · 런타임의 버그

샌드박스가 막는 것은 "밖에 닿는 것"이다. 아래 셋은 호스트가 따로 정해야 한다.

- **시간.** 검증은 끝나는지를 보지 않는다. 끝없는 반복은 올바른 Wasm이다. Wasmtime은 끊는 장치를 둘 둔다. *연료(fuel)*는 실행한 만큼 깎이는 수이고 결정적이다. 문서는 "the same program run with the same amount of fuel will always be interrupted at the same location"이라고 적고, 대신 오버헤드가 더 크다고 적는다. *에폭(epoch)*은 벽시계에 기댄 방식으로 느려짐이 약 10%로 재졌다고 적혀 있고("around a 10% slowdown") 끊기는 자리가 실행마다 다르다(Wasmtime 문서 "Interrupting Wasm Execution").
- **메모리와 스택.** 선형 메모리는 메모리 형의 최대 쪽 수까지만 자란다(실험 B의 `grow` → -1). 호출 깊이는 구현의 한도다. 명세 부록은 구현이 스택의 프레임 수 같은 것에 한도를 둘 수 있고, 넘으면 계산을 끝내고 구현마다의 오류를 알릴 수 있다고 적는다(Appendix, Implementation Limitations).
- **런타임 자신.** 경계를 지키는 것은 런타임의 검증기와 번역기다. 거기에 버그가 있으면 경계가 없다. Wasmtime 문서는 설계상 필요 없는 완화책(선형 메모리 앞의 2 GB 가드 영역 · 인스턴스가 끝난 뒤 메모리를 0으로 채우기 등)을 "Defense-in-depth"로 든다. 명세는 Wasm이 하드웨어에서 직접 도는 기계어로 번역되므로 "potentially vulnerable to side channel attacks on the hardware level"이라고 적는다([architecture/19](../../architecture/19-out-of-order-and-speculation/2-summary.md)).

### 실험 E: 끝없는 재귀와 끝없는 반복

```wat
(module
  (func $down (export "down") (param i32) (result i32) local.get 0 i32.const 1 i32.add call $down)
  (func (export "spin") loop br 0 end)
  (func (export "div") (param i32 i32) (result i32) local.get 0 local.get 1 i32.div_s))
```

`spin()`은 `worker_threads`의 Worker 안에서 부르고, 본 스레드는 10 ms마다 수를 올리다가 500 ms 뒤에 `worker.terminate()`를 부른다.

(실험, Node 18.19.1 · V8 10.2, 2026-12-31 · 두 번 돌려 `ticks`는 둘 다 49)

```text
down(0)   -> RangeError: Maximum call stack size exceeded
div(7, 0) -> RuntimeError: divide by zero
div(7, 2) -> 3
spin() in a worker: host ticks=49, terminated by host after 506 ms, exit code=1
```

- 끝없는 재귀는 한도에서 호스트의 예외가 됐다. JS API 명세는 이때 던지는 예외의 종류를 구현이 정한다고 적는다. 0으로 나누기는 트랩이다. C였다면 미정의 동작인 자리다. Wasmtime 문서는 Wasm에 "There is no undefined behavior"라고 적는다.
- `spin()`은 스스로 끝나지 않았다. 끝낸 것은 호스트이고, 그러려고 **따로 된 스레드**에 넣어 두어야 했다. 본 스레드에서 부르면 타이머가 돌 틈이 없다 — 100 ms 타이머를 걸고 불러 보니 타이머는 울리지 않았고 3초 뒤 밖에서 `timeout`으로 죽여야 했다.

## 쓰이는 자료구조·알고리즘

- **피연산자 스택과 형 검사** — 검증기는 명령을 한 번 지나가며 "지금 스택에 어떤 형이 몇 개인가"를 따라간다. 스택 기계와 스택 깊이 검증은 [29](../29-interpreter-and-bytecode-vm/2-summary.md) 4 · 7절, 스택 자체는 [data-structure/03](../../data-structure/03-stack/2-summary.md).
- **바이트 배열과 경계 검사** — 선형 메모리. 번호 + 길이가 크기 안인지만 본다. 페이지 폴트로 대신하는 구현은 [os/10](../../os/10-paging-and-tlb/2-summary.md).
- **함수 표** — 번호 → 함수의 간접 참조 + 형 대조. 번호로 부를 대상을 고르는 모양은 [17](../17-dispatch-and-polymorphism-mechanics/2-summary.md)의 vtable과 같다.
- **능력 = 권한 행렬의 행** — 주체가 든 "대상 · 권한"의 목록. [security/15](../../security/15-access-control-models/2-summary.md) 2절. WASI 0.1에서는 파일 디스크립터 표가 그 목록이다.
- **연료 카운터** — 실행한 만큼 깎다가 0에서 끊는 수.

## 적용 — 풀어나가는 법

### 1. 플러그인 경계를 정하는 차례

1. **누구의 코드인지부터 정한다.** 같은 팀의 코드라면 격리는 버그를 가두는 용도다. 모르는 사람의 코드라면 Wasm 한 겹으로 끝내지 않는다. 런타임의 버그까지 셈해 프로세스 · 컨테이너의 층을 바깥에 더 둔다(security/32 적용 4의 "한 층이 뚫린다고 가정하고").
2. **import 목록을 가장 좁게 잡는다.** "파일을 읽는다"가 아니라 "이 요청의 헤더를 읽는다"처럼 일의 단위로 준다. 넓은 함수 하나가 샌드박스 전체의 폭이 된다(5절).
3. **한도 셋을 적는다.** 메모리의 최대 쪽 수, 호출 한 번의 시간(연료나 에폭, 또는 스레드를 나눠 끊기), 인스턴스의 수.
4. **인스턴스의 수명을 정한다.** 요청마다 새로 만들면 앞 요청의 자료가 선형 메모리에 남지 않는다. 다시 쓰면 빠르지만 실험 B의 `is_admin` 같은 상태가 다음 요청으로 넘어간다.
5. **트랩 뒤를 정한다.** 트랩이 난 인스턴스는 호출 도중에 끊긴 것이다. 게스트의 자료가 반쯤 고쳐진 채일 수 있으므로 버리고 새로 만든다.

### 2. 호스트 함수는 받은 숫자를 믿지 않는다

```javascript
// 게스트가 넘긴 (ptr, len)으로 문자열을 읽는 호스트 함수
function readGuestString(memory, ptr, len) {
  if (len > 4096) throw new RangeError('too long');            // 호스트가 복사할 양의 상한
  const view = new Uint8Array(memory.buffer, ptr >>> 0, len);  // 범위 밖이면 RangeError
  return new TextDecoder('utf-8', { fatal: true }).decode(view);
}
```

- 뷰는 부를 때마다 `memory.buffer`에서 새로 만든다(아래 실험). 길이의 상한은 호스트가 정한다. 게스트는 호스트에게 4 GiB를 복사하라고 말할 수 있다. 네이티브 호스트(C · Rust)에서는 범위 검사를 런타임의 API가 해 주는지 확인한다. 선형 메모리의 시작 주소에 `ptr`을 그냥 더하면 호스트 쪽 버퍼 넘침이다.

### 실험: 인스턴스 하나의 값, 그리고 자란 메모리

`add` 하나와 메모리 1쪽을 가진 모듈을 한 번 컴파일해 두고, 인스턴스를 1만 개 만들어 한 번씩 부른다. 견줄 것은 같은 Node 프로세스에서 `spawnSync('/bin/true')`를 200번 하는 것이다.

(실험, Node 18.19.1 · V8 10.2 · i7-13700HX, 2026-12-31 · 세 번 실행 · us = 마이크로초)

```text
new instance + 1 call: 12.3 us   spawn /bin/true: 2859 us   ratio ~232x
new instance + 1 call: 14.0 us   spawn /bin/true: 3069 us   ratio ~219x
new instance + 1 call: 13.6 us   spawn /bin/true: 3531 us   ratio ~260x
```

- 자릿수 둘의 차이다. 수치는 이 PC · 이 Node의 값이고, 프로세스 쪽에는 Node가 자식을 띄우고 기다리는 값이 섞여 있다. 읽을 것은 "요청마다 새 인스턴스"가 값으로 가능하다는 것이다. Wasmtime 문서도 컴파일을 미리 해 두면 "That leaves just instantiation on the critical path"라고 적고 인스턴스를 더 싸게 만드는 설정을 따로 든다.

호스트가 선형 메모리의 뷰를 한 번 만들어 두고 계속 쓰는 경우도 돌렸다. 메모리가 최대 4쪽인 모듈에서 호스트가 뷰의 100번에 7을 쓰고, 게스트가 `memory.grow`로 1쪽 자란 뒤, 호스트가 같은 뷰의 100번에 9를 쓴다.

(실험, Node 18.19.1 · V8 10.2, 2026-12-31 · `peek(100)`은 게스트가 자기 메모리 100번을 읽은 값)

```text
before grow: view.length = 65536  guest peek(100) = 7
after  grow: view.length = 0  view[100] = undefined  guest peek(100) = 7
fresh view : view.length = 131072  guest peek(100) = 9
```

- 자란 뒤 옛 뷰는 길이 0이 됐고, 거기에 쓴 9는 오류 없이 사라졌다. JS API 명세는 메모리가 자랄 때 고정 길이 버퍼를 떼어 낸다고 적는다(`DetachArrayBuffer`). 조용한 실패다. 조용한 것은 번호로 한 칸씩 쓸 때이고, 같은 뷰에 `view.set(…)`으로 쓰면 `TypeError: Cannot perform %TypedArray%.prototype.set on a detached ArrayBuffer`가 났다. 게스트의 할당기는 큰 입력을 만나야 메모리를 늘리므로, 증상은 "큰 입력을 처음 만난 때부터 빈 값이나 옛 값"으로 보인다. 뷰를 보관하지 않고, 게스트를 부르고 돌아올 때마다 `memory.buffer`에서 다시 만든다.

### 3. 증상에서 볼 곳으로

- `CompileError` — 모듈이 검증을 지나지 못했다. 깨진 파일이거나, 런타임이 아직 받지 않는 기능을 쓴 모듈일 수 있다(3.0이 GC · 예외 처리 등을 더했다). 런타임의 판과 툴체인의 대상 기능을 맞춘다.
- `LinkError` — 호스트가 대 주지 않은 import가 있다. `WebAssembly.Module.imports`나 런타임의 도구로 목록을 뽑아 본다. 툴체인이 넣은 WASI 함수가 흔한 원인이다.
- `RuntimeError: memory access out of bounds` · `unreachable` — 게스트의 버그다. 호스트는 살아 있다. 게스트의 언어가 낸 패닉이 `unreachable` 트랩으로 끝나는 일이 많다 [?].
- 호스트 스레드가 돌아오지 않는다 — 시간 한도가 없다(7절).

## 장애 시나리오와 대처

### 1. 샌드박스 안의 넘침 — 트랩 없이 틀린 결정이 나온다

- **현상**: Wasm으로 돌리는 인증 · 필터 플러그인이 드문 입력에서 허용하면 안 되는 요청을 허용한다. 오류 로그는 없다.
- **보이는 형태**: 트랩도 예외도 없다. 결과만 틀리다.
- **원인**: 게스트가 C · C++처럼 경계를 검사하지 않는 언어로 쓰였고, 긴 입력이 선형 메모리 안의 옆 자료를 덮었다(실험 B의 `is_admin`). 런타임은 배열의 끝만 본다. 선형 메모리 안의 자료를 지키는 장치는 따로 주어지지 않는다(4절).
- **대처**: 게스트를 메모리 안전 언어로 쓰거나, C라면 입력 길이를 검사하고 퍼징한다([20](../20-undefined-behavior-and-memory-safety/2-summary.md) 적용). "Wasm이니 안전하다"는 호스트에 대한 말이다. 플러그인의 판단을 그대로 믿는 호스트는 그 판단이 틀릴 때의 피해를 따로 줄인다.

### 2. 넓은 호스트 함수가 샌드박스를 뚫는다

- **현상**: 플러그인이 호스트의 파일이나 내부 주소에 닿았다. 런타임의 버그는 없었다.
- **보이는 형태**: 감사 로그에는 호스트 프로세스가 스스로 읽은 것으로 남는다.
- **원인**: 호스트가 `fetch(url)` · `read_file(path)` · `exec(cmd)` 같은 함수를 인자 검사 없이 import로 내줬다. 또는 WASI 런타임에 디렉터리를 통째로 열어 줬다. Go의 테스트용 실행 스크립트 `go_wasip1_wasm_exec`가 `wasmtime run --dir=/ …`로 루트를 통째로 연다. `go test`를 Wasm 호스트로 돌리려는 스크립트라서다(Go 블로그). 운영에서 같은 꼴이면 6절의 능력 모형이 아무것도 줄이지 않는다.
- **대처**: import 목록을 플러그인마다 검토한다. 호스트 함수는 대상(경로 · 호스트 · 키)을 허용 목록으로 좁힌다([security/22](../../security/22-ssrf/2-summary.md)의 나가는 요청과 같은 문제다). 디렉터리는 필요한 것 하나만, 가능하면 읽기 전용으로 연다.

### 3. 끝나지 않는 게스트가 호스트의 스레드를 차지한다

- **현상**: 특정 플러그인을 켠 뒤 일부 요청이 응답하지 않고, 처리 스레드가 하나씩 줄어든다.
- **보이는 형태**: CPU 한 코어가 100%이고 스레드 덤프의 맨 위가 Wasm 호출이다. 타임아웃은 호출한 쪽에서만 난다.
- **원인**: 게스트의 반복이 끝나지 않는다. Wasm 호출은 함수 호출이라 부른 스레드에서 돈다. Envoy 문서도 모듈이 "executed inline in the worker threads"라고 적는다. 호출한 쪽의 타임아웃은 기다리기를 그만둘 뿐 게스트를 세우지 못한다.
- **대처**: 런타임의 시간 한도를 켠다(연료 · 에폭 — 7절). 그런 장치가 없는 호스트라면 게스트를 따로 된 스레드나 프로세스에 두고 밖에서 끊는다(실험 E). 끊긴 인스턴스는 버린다.

### 4. 런타임을 보안 경계로 믿었는데 그렇게 만들어지지 않았다

- **현상**: 사용자 코드를 Wasm으로 돌리는 기능에서 호스트의 파일이 읽혔다.
- **보이는 형태**: 능력 설정(preopen)은 맞게 돼 있었다.
- **원인**: 쓴 런타임이 그 보장을 내걸지 않았다. Node 문서는 자기 WASI의 파일 시스템 샌드박스가 여러 기법으로 빠져나갈 수 있다고 적는다(6절). 보장을 내건 런타임이어도 버그는 난다(7절).
- **대처**: 런타임의 문서에서 "믿을 수 없는 코드"에 대한 문장을 찾는다. 런타임을 최신으로 유지한다. 바깥에 프로세스 격리를 한 겹 더 두고 그 프로세스의 권한을 줄인다([security/32](../../security/32-container-and-sandbox-isolation/2-summary.md) 적용 3).

## 핵심 문장

- Wasm의 격리는 커널이 아니라 코드의 형식에서 나온다. 검증을 지난 모듈은 자기 스택 · 자기 선형 메모리와 전역 변수 · 번호로 고른 함수 · import한 함수밖에 건드리지 못한다.
- 선형 메모리는 바이트 배열이고 게스트의 포인터는 그 번호다. 배열 밖은 트랩이고 배열 안의 넘침은 조용하다 — 지켜지는 것은 호스트이지 게스트의 자료가 아니다.
- 반환 주소와 코드는 선형 메모리 밖에 있고 함수 포인터는 형을 대조하는 표의 번호다. 그래서 넘침이 코드를 바꾸지는 못하지만 자료와 "형이 같은 다른 함수"는 바꾼다.
- import 목록이 권한의 목록이다. 샌드박스의 세기는 호스트가 내준 함수의 폭을 넘지 못한다.
- 능력 기반 권한은 "이름을 알면 연다"를 "건네받은 것만 연다"로 바꾼다. 권한은 모듈이 아니라 호스트가 인스턴스를 만드는 자리에서 정해진다.
- 시간 · 메모리 · 런타임의 버그는 샌드박스가 풀어 주지 않는다. 한도는 호스트가 걸고, 믿을 수 없는 코드에는 바깥에 격리를 한 겹 더 둔다.

## 관련 주제·근거

- 선행
  - [01-compile-interpret-jit](../01-compile-interpret-jit/2-summary.md) — 바이트코드 · 가상 CPU의 명령
  - [20-undefined-behavior-and-memory-safety](../20-undefined-behavior-and-memory-safety/2-summary.md) — 메모리 안전의 네 축
  - [29-interpreter-and-bytecode-vm](../29-interpreter-and-bytecode-vm/2-summary.md) — 스택 기계 · 실행 전 검증 · 믿을 수 없는 바이트코드(장애 4)
  - [24-aot-native-image-and-startup](../24-aot-native-image-and-startup/2-summary.md) — 읽는 차례의 앞. 닫힌 세계 가정
- 후속
  - [25-lto-pgo-and-binary-size](../25-lto-pgo-and-binary-size/2-summary.md) — 읽는 차례의 다음
  - [security/32-container-and-sandbox-isolation](../../security/32-container-and-sandbox-isolation/2-summary.md) — 커널 쪽의 격리(seccomp · gVisor · microVM)와 남의 코드를 돌리는 차례
- 연결
  - [30-ffi-abi-and-language-interop](../30-ffi-abi-and-language-interop/2-summary.md) — 경계가 없는 네이티브 호출 · 값 옮기기 · [software-design/36-extension-points-and-plugins](../../software-design/36-extension-points-and-plugins/2-summary.md) — 플러그인의 의존 방향과 찾는 법
  - [security/24-memory-safety-exploits](../../security/24-memory-safety-exploits/2-summary.md) — 반환 주소 덮기와 완화책 · [security/15-access-control-models](../../security/15-access-control-models/2-summary.md) — capability · [os/40-users-permissions-and-capabilities](../../os/40-users-permissions-and-capabilities/2-summary.md) — 리눅스의 capability(다른 뜻)
  - [os/09-address-space](../../os/09-address-space/2-summary.md) · [os/10-paging-and-tlb](../../os/10-paging-and-tlb/2-summary.md) · [os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md) · [os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md) · [os/30-ipc](../../os/30-ipc/2-summary.md)
  - [ai-engineering/32-agent-sandboxing-permissions-and-identity](../../ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md) — 격리와 승인, 혼동된 대리인
- 문서·소스(모두 2026-12-31에 원문을 받아 읽음)
  - WebAssembly Core Specification, Release 3.0(2026-12-11) — Introduction(Design Goals와 주석 2 · Security Considerations) <https://webassembly.github.io/spec/core/intro/introduction.html> · Overview(Concepts · Semantic Phases) <https://webassembly.github.io/spec/core/intro/overview.html> · Structure, Modules(Memories · Imports) <https://webassembly.github.io/spec/core/syntax/modules.html> · Execution, Runtime Structure(Function Instances의 host function · Memory Instances의 쪽 크기) <https://webassembly.github.io/spec/core/exec/runtime.html> · Appendix, Implementation Limitations <https://webassembly.github.io/spec/core/appendix/implementation.html>
  - WebAssembly JavaScript Interface — 메모리 버퍼를 새로 고치는 절차(`DetachArrayBuffer`) · "Error Condition Mappings to JavaScript"(트랩 뒤의 실행 · Stack Overflow) <https://webassembly.github.io/spec/js-api/>
  - webassembly.org "Security"(Users · Developers · Memory Safety · Control-Flow Integrity) <https://webassembly.org/docs/security/> · "Wasm 3.0 Completed"(2025-09-17) <https://webassembly.org/news/2025-09-17-wasm-3.0/>
  - wasi.dev — Introduction <https://wasi.dev/> · Security <https://wasi.dev/security> · Roadmap <https://wasi.dev/roadmap> · WASI 0.1 `docs.md`(`path_open` · `fd_prestat_get`) <https://github.com/WebAssembly/WASI/blob/wasi-0.1/preview1/docs.md>
  - Wasmtime 문서 — Security <https://docs.wasmtime.dev/security.html> · Interrupting Wasm Execution <https://docs.wasmtime.dev/examples-interrupting-wasm.html> · Tuning Wasmtime for Fast Instantiation <https://docs.wasmtime.dev/examples-fast-instantiation.html>
  - Component Model 문서 "Why the Component Model?" <https://component-model.bytecodealliance.org/design/why-component-model.html>
  - Node.js 문서 — WASI(Security 절은 최신 문서, 예제는 v18 문서) <https://nodejs.org/api/wasi.html> · <https://nodejs.org/docs/latest-v18.x/api/wasi.html>
  - Go 블로그 "WASI support in Go"(2023-09-13) <https://go.dev/blog/wasi> · Go 1.27.1 배포본의 `lib/wasm/go_wasip1_wasm_exec` · `src/syscall/fs_wasip1.go`(`preparePath`) · `src/net/net_fake.go`
  - Envoy 문서 "Wasm"(확장 지점 · 실행 모형 · 런타임) <https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/advanced/wasm> · Proxy-Wasm 규격 README <https://github.com/proxy-wasm/spec>
  - Lehmann · Kinder · Pradel, "Everything Old is New Again: Binary Security of WebAssembly", USENIX Security 2020 — **초록만** 읽음 <https://www.usenix.org/conference/usenixsecurity20/presentation/lehmann>
- 실험 목록(2026-12-31, Linux 7.0 x86-64 · i7-13700HX · 일반 사용자)
  - Node 18.19.1(V8 10.2) + 손으로 조립한 모듈: 검증이 거절하는 다섯(실험 A) · 선형 메모리의 경계와 `grow` · 경계 안의 넘침(실험 B) · `call_indirect`의 형 검사와 형이 같은 다른 함수 부르기(4절) · import 없는 인스턴스화와 호스트 함수(실험 C) · 끝없는 재귀 · 0으로 나누기 · Worker 안의 끝없는 반복(실험 E, 2회) · 인스턴스 1만 개와 프로세스 200개(3회) · 자란 메모리와 옛 뷰
  - Go 1.27.1 `GOOS=wasip1` + Node `node:wasi`: preopen과 환경 변수를 주지 않은 실행과 준 실행 · `path_open`을 직접 불러 본 것(실험 D)
  - 돌리지 않음: Wasmtime(연료 · 에폭 · 가드 영역 · 풀링 할당기 — 문서 인용), Component Model과 WASI 0.2 · 0.3(문서 인용), Envoy의 Wasm 필터(문서 인용), C 컴파일러가 만든 모듈의 스택 넘침(이 PC에 Wasm 링커가 없다 — 손으로 쓴 모듈의 `memory.copy`로 대신했다)
