# language/31-webassembly-and-sandboxed-runtimes — 질문

## 질문

1. (왜) 남이 쓴 코드를 내 서비스에 붙여 돌리는 자리는 셋이다 — 네이티브 공유 라이브러리로 같은 프로세스에 올린다, 다른 프로세스(컨테이너)로 띄워 소켓으로 말한다, WebAssembly 인스턴스로 같은 프로세스 안에서 돌린다. 세 자리에서 경계를 지키는 것은 각각 무엇인가(없으면 없다고)? 경계를 넘는 호출 한 번은 각각 어떤 일인가? Wasm 코드가 "받지 않은 것"에 닿지 못하는 까닭을 커널이 막아서가 아니라 무엇 때문이라고 말할 수 있는가? Wasm을 고르면 치르는 것 둘을 들어라.

2. (예측) 아래는 WebAssembly 함수 셋의 몸이다. 셋을 각각 모듈로 만들어 호스트에 넘긴다. 어느 것이 **모듈을 만드는 때**에 거절되고 어느 것이 **부르는 때**에 문제가 되는가? (다)를 `(7, 0)`으로 부르면 어떻게 되는가? 검증이 볼 수 있는 것과 볼 수 없는 것을 갈라 말하고, 볼 수 없는 것은 무엇이 맡는지 말하라.

   ```wat
   (func (result i32) i32.const 1 i32.add)                                     ;; (가)
   (func (result i32) i32.const 1 br 5)                                        ;; (나)
   (func (param i32 i32) (result i32) local.get 0 local.get 1 i32.div_s)       ;; (다)
   ```

3. (예측) 아래 모듈의 메모리는 처음 1쪽, 최대 2쪽이다(한 쪽은 65536바이트, `i32.load`는 4바이트를 읽는다). 호스트가 `store(0, 42)`를 부른 뒤 아래 차례로 부른다. 줄마다 결과를 예측하라 — 값이 나오는가, 호스트에 예외가 가는가. (라)의 결과는 (다)에서 일어난 일의 영향을 받는가? 네이티브 C 프로그램에서 주소 0을 읽을 때와 (가)는 왜 다른가?

   ```wat
   (module
     (memory (export "memory") 1 2)
     (func (export "load")  (param i32) (result i32) local.get 0 i32.load)
     (func (export "store") (param i32 i32) local.get 0 local.get 1 i32.store)
     (func (export "grow")  (param i32) (result i32) local.get 0 memory.grow))
   ```

   ```text
   (가) load(0)
   (나) load(65532)
   (다) load(65533)
   (라) load(0)
   (마) grow(1)
   (바) load(65533)
   (사) grow(1)
   ```

4. (장애 진단) 아래 모듈은 선형 메모리의 1024번부터 16바이트를 이름 버퍼로, 1040번을 `is_admin` 값으로 쓴다. 호스트는 2048번에 이름을 써 두고 `set_name(2048, 길이)`를 부른다. 이름이 5바이트일 때, `A` 16개 뒤에 `01 00 00 00`을 붙인 20바이트일 때, 길이를 70000으로 줄 때 각각 무슨 일이 일어나고 그 뒤 `is_admin()`은 무엇을 돌려주겠는가? 명세는 Wasm이 "memory-safe, sandboxed environment"에서 돈다고 적는다. 이 결과는 그 말과 모순되는가? 샌드박스가 지킨 것과 지키지 못한 것을 갈라 말하라.

   ```wat
   (module
     (memory (export "memory") 1)
     (func (export "set_name") (param $src i32) (param $len i32)
       i32.const 1024  local.get $src  local.get $len  memory.copy)
     (func (export "is_admin") (result i32) i32.const 1040 i32.load))
   ```

5. (왜) 네이티브 C 프로그램에서는 버퍼 넘침이 반환 주소나 함수 포인터를 덮어 공격자가 고른 코드로 뛰게 만들 수 있다. Wasm 게스트에서 같은 넘침이 반환 주소를 덮지 못하는 까닭과, 선형 메모리에 써 넣은 바이트를 실행하지 못하는 까닭은 무엇인가? 아래 모듈에서 `call(1, 21)`과 `call(7, 21)`은 각각 어떻게 되나? `$secret`의 형이 `$unary`와 같았다면 `call(1, 21)`은 어떻게 됐겠는가 — 그래서 남는 위험은 무엇인가? C로 쓴 게스트에서 주소를 취한 지역 변수는 어디에 놓이고, 그래서 스택 넘침은 무엇을 덮는가?

   ```wat
   (module
     (type $unary   (func (param i32) (result i32)))
     (type $nullary (func (result i32)))
     (table 2 funcref) (elem (i32.const 0) $double $secret)
     (func $double (type $unary)   local.get 0 i32.const 2 i32.mul)
     (func $secret (type $nullary) i32.const 777)
     (func (export "call") (param $slot i32) (param $x i32) (result i32)
       local.get $x  local.get $slot  call_indirect (type $unary)))
   ```

6. (예측) 아래 모듈을 Node에서 `new WebAssembly.Instance(모듈, { env: {} })`로 만들려 하면 어떻게 되는가? `run()`은 그때 실행되는가? 호스트가 `log`를 제대로 주었을 때, 호스트의 `log`는 문자열을 어떻게 얻는가? 이 모듈이 프로세스 밖의 세계(파일 · 네트워크 · 시계)에 할 수 있는 일을 전부 말하고, 그것을 모듈을 돌려 보지 않고도 알 수 있는 까닭을 말하라. 코어 모듈의 함수가 문자열을 그대로 넘기지 못하고 숫자 둘로 넘기는 까닭은?

   ```wat
   (module
     (import "env" "log" (func $log (param i32 i32)))
     (memory (export "memory") 1)
     (data (i32.const 16) "hello from wasm")
     (func (export "run") i32.const 16 i32.const 15 call $log))
   ```

7. (예측) 아래 Go 프로그램을 `GOOS=wasip1 GOARCH=wasm`으로 빌드해 Node의 `node:wasi`로 두 번 돌린다. 호스트 프로세스는 `/etc/passwd`를 읽을 수 있고 환경 변수 `HOME`을 갖고 있다. 실행 (가)와 (나)에서 네 줄이 각각 어떻게 찍히겠는가? 두 실행에서 바이너리는 같다 — 그러면 권한은 어디에서 정해졌는가? 리눅스 프로세스가 `open("/etc/passwd")`를 부를 때와 WASI 0.1 모듈이 파일을 열 때의 차이를 "무엇을 들고 있어야 하나"로 설명하라.

   ```go
   func main() {
       _, err := os.ReadFile("/data/note.txt")
       fmt.Println("note   :", err)
       _, err = os.ReadFile("/etc/passwd")
       fmt.Println("passwd :", err)
       fmt.Printf("HOME   : %q\n", os.Getenv("HOME"))
       fmt.Printf("GREET  : %q\n", os.Getenv("GREETING"))
   }
   ```

   ```javascript
   // 실행 (가)
   new WASI({ version: 'preview1', args: ['guest'], env: {}, preopens: {} });
   // 실행 (나) — notes 디렉터리 안에 note.txt가 있다
   new WASI({ version: 'preview1', args: ['guest'], env: { GREETING: 'hi' }, preopens: { '/data': notesDirectory } });
   ```

8. (경계) 아래 모듈의 `spin()`을 호스트의 본 스레드에서 부르면 어떻게 되는가? Worker 스레드 안에서 부르고 본 스레드가 500 ms 뒤에 그 Worker를 끝내면 어떻게 되는가? `down(0)`은 어떻게 끝나는가? 검증을 지난 모듈인데도 이런 일이 생기는 까닭은 무엇이고, 그래서 호스트가 따로 정해야 하는 것은 무엇무엇인가? Wasmtime의 연료(fuel)와 에폭(epoch)은 무엇을 맞바꾸는가?

   ```wat
   (module
     (func $down (export "down") (param i32) (result i32) local.get 0 i32.const 1 i32.add call $down)
     (func (export "spin") loop br 0 end))
   ```

9. (장애 진단) Node로 쓴 호스트가 아래처럼 게스트의 선형 메모리에 입력을 써 주고 게스트의 `handle`을 부른다. 작은 입력에서는 잘 돌다가, 큰 입력을 처음 만난 때부터 게스트가 입력 자리에서 0이나 앞 요청의 내용을 읽는다. 호스트에는 오류가 없다. 무슨 일이 일어났는가? 큰 입력에서 시작되는 까닭은? 그 뒤 `view.length`를 찍어 보면 무엇이 보이겠는가? 한 군데를 고쳐 바로잡아라.

   ```javascript
   const { memory, alloc, handle } = instance.exports;
   const view = new Uint8Array(memory.buffer);

   function call(input) {
     const ptr = alloc(input.length);     // 게스트의 할당 함수 — 모자라면 memory.grow를 부른다
     for (let i = 0; i < input.length; i += 1) view[ptr + i] = input[i];
     return handle(ptr, input.length);
   }
   ```

10. (연결) 프록시에 사용자가 올린 필터를 Wasm으로 돌리는 기능을 만든다. 설계는 이렇다. 필터는 C로 쓴다. 호스트는 필터에 import를 둘 준다 — 요청의 헤더를 읽는 함수와 아래의 `http_get`. 인스턴스는 한 번 만들어 모든 요청에 다시 쓴다. 필터 호출에 시간 한도는 없다. 런타임은 문서에 "보안 경계로 쓰지 말라"고 적힌 것을 쓰고, 프록시 프로세스는 내부망 전체에 닿는다. 이 설계에서 위험한 곳을 넷 이상 찾아, 각각이 "샌드박스가 지켜 주는 것"의 안인지 밖인지를 가르고 고치는 법을 말하라.

    ```c
    /* 호스트가 내주는 함수: url_ptr 부터 url_len 바이트의 주소로 GET 을 보내고 응답을 게스트 메모리의 out_ptr 에 쓴다 */
    int http_get(const char *url_ptr, int url_len, char *out_ptr, int out_cap);
    ```
