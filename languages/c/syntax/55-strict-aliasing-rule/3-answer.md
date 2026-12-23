# c/syntax/55 — 엄격한 앨리어싱 규칙: 「**객체는 자기 타입으로 읽는다 — 다른 타입이 필요하면 바이트를 옮긴다**」 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 갈리는 것은 `float` · `short` · `long long` 세 줄 — 나머지 셋은 부호만 다른 짝 · 문자 타입 · `int` 를 담은 집합체다

**출력**

```text
===== s55a.c — 돌려받은 값. 타입 6 × 빌드 6 (모두 -std=c17 -Wall -Wextra -pedantic, 경고 0) =====
둘째 포인터     | gcc -O0     | gcc -O2 | gcc -O2 -fno-strict-aliasing | clang -O0   | clang -O2 | clang -O2 -fno-strict-aliasing
unsigned       | 2          | 2       | 2                            | 2          | 2         | 2
unsigned char  | 2          | 2       | 2                            | 2          | 2         | 2
struct box     | 2          | 2       | 2                            | 2          | 2         | 2
float          | 1073741824 | 1       | 1073741824                   | 1073741824 | 1         | 1073741824
short          | 2          | 1       | 2                            | 2          | 1         | 2
long long      | 2          | 1       | 2                            | 2          | 1         | 2
```

**왜 그런가**

- **`-O2` 의 1 은 다시 읽지 않은 값이다.** 컴파일러는 둘째 포인터로 쓴 것이 첫 포인터의 객체를 바꿀 수 없다고 보고 `return *pi` 를 앞에서 쓴 1 로 접었다.
- **그 가정의 근거가 표준의 목록이다** — 객체의 값은 유효 타입과 호환되는 타입, 그 한정자가 붙은 판, 부호만 다른 짝, 그런 타입을 멤버로 가진 집합체나 union, 문자 타입의 lvalue 로만 접근해야 한다. 목록 밖의 접근은 UB 이므로 컴파일러는 그런 일이 없다고 놓는다.
- **`unsigned`** 는 `int` 의 부호만 다른 짝, **`unsigned char`** 는 문자 타입, **`struct box`** 는 `int` 를 멤버로 가진 집합체다. 셋은 `int` 객체와 겹칠 수 있으므로 다시 읽는다.
- **`float` · `short` · `long long`(`long` 객체에 대해)** 은 목록에 없다. `-O0` 의 값도 `-O2` 의 값도 UB 의 결과다.
- `-fno-strict-aliasing` 을 주면 여섯 줄이 `-O0` 과 같아진다. 경고는 어느 빌드에서도 0건이었다.

### 2. 가정해도 되는 쪽은 `same_size` — 기준은 타입이 목록에 드는가다

**왜 그런가**

- **`long` 과 `long long` 은 서로 다른 타입이다.** 표준은 구현이 둘 이상의 기본 타입에 같은 표현을 주더라도 그것들은 서로 다른 타입이라고 적는다. 호환되지도, 부호만 다른 짝도 아니므로 `long` 객체를 `long long` lvalue 로 접근하는 것은 목록 밖이다. 컴파일러는 둘이 겹치지 않는다고 가정할 수 있고, 이 판의 gcc 와 clang 은 `-O2` 에서 1 을 돌려줬다.
- **`int` 와 `unsigned` 는 목록의 한 줄이다** — 유효 타입에 대응하는 부호 있는/없는 타입. 그래서 `other_sign` 은 다시 읽어야 하고 어느 빌드에서도 2 였다.
- **판정의 기준은 크기도 비트 표현도 아니고 타입의 관계다.** 크기가 같아서 안전한 것이었다면 `same_size` 가 2 를 냈을 것이다.

### 3. 규칙 안은 `word` 를 바이트로 읽는 쪽 — 예외는 문자 타입으로 **읽는** 방향에만 있다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 s55b.c -o x ; ./x (cc exit=0 · run exit=0) =====
bytes of word : 44 33 22 11
read_cast     : 0xaabbccdd
read_memcpy   : 0xaabbccdd
read_memcpy+1 : 0xdd112233
```

**왜 그런가**

- **`word` 를 `unsigned char` 로 읽는 것은 목록의 마지막 항목(문자 타입)이다.** 어느 타입의 객체든 바이트로 들여다볼 수 있다.
- **`read_cast` 는 목록 밖이다.** `packet` 은 `unsigned char` 배열로 선언된 객체라 유효 타입이 그것으로 고정돼 있고, `uint32_t` 는 `unsigned char` 와 호환되지도 부호만 다른 짝도 그것을 담은 집합체도 문자 타입도 아니다. 「문자 타입으로는 무엇이든 읽을 수 있다」가 「문자 배열은 무엇으로든 읽을 수 있다」를 뜻하지 않는다.
- **같은 출력이 말해 주는 것** — 이 판의 이 빌드들에서 컴파일러가 그 가정을 써서 코드를 바꿀 기회가 없었다는 것뿐이다. 두 컴파일러의 `-O0` · `-O2` 가 같은 네 줄을 찍었고 경고도 sanitizer 의 보고도 없었다.
- **말해 주지 않는 것** — 규칙 안이라는 것. UB 의 결과에는 「기대한 대로 돈다」도 들어 있다.
- **`read_memcpy` 가 규칙 안의 같은 일이다.** `-O2` 에서 두 함수의 기계어는 똑같이 `mov eax,DWORD PTR [rdi]` 하나였고, `memcpy` 쪽은 정렬이 맞지 않는 `packet + 1` 에서도 쓸 수 있다.

### 4. (가) `int` (나) `float` (다) `float` — 어기는 것은 (라)의 마지막 읽기, `-O0` 은 1073741824 · `-O2` 는 1

**출력**

```text
===== s55c.c — 네 빌드 (모두 -std=c17 -Wall -Wextra -pedantic, 경고 0 · run exit=0) =====
gcc   -O0 : int   7 | float 1.5 | float 2.5 | mixed 1073741824
gcc   -O2 : int   7 | float 1.5 | float 2.5 | mixed 1
clang -O0 : int   7 | float 1.5 | float 2.5 | mixed 1073741824
clang -O2 : int   7 | float 1.5 | float 2.5 | mixed 1
```

**왜 그런가**

- **할당받은 객체에는 선언된 타입이 없다.** 그런 객체에 문자 타입이 아닌 lvalue 로 값을 저장하면 그 lvalue 의 타입이 유효 타입이 된다. (가) 뒤에는 `int`, (나) 뒤에는 `float` 다 — 다른 타입으로 다시 **저장**하는 것은 허용되고 유효 타입을 바꾼다.
- **(다)** `memcpy` 로 복사해 넣으면 유효 타입은 원본의 유효 타입이 된다. `source` 가 `float` 이므로 `float` 다.
- **(라)** `*pi = 1` 은 저장이라 유효 타입을 `int` 로, `*pf = 2.0f` 도 저장이라 `float` 로 바꾼다. 둘 다 괜찮다. 마지막 `return *pi` 가 `float` 인 객체를 `int` 로 **읽어서** 목록 밖이다.
- `-O0` 은 메모리의 비트(0x40000000)를 읽어 1073741824 를, `-O2` 는 다시 읽지 않고 1 을 찍었다. 둘 다 약속이 아니다.

### 5. `two_tags` 1 · `same_tag` 2 · `int_field` 2 · `two_tags(union)` 1

**출력**

```text
===== s55e.c — 여섯 빌드 (모두 -std=c17 -Wall -Wextra -pedantic, 경고 0 · run exit=0) =====
gcc   -O0                      : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
gcc   -O2                      : two_tags 1 | same_tag 2 | int_field 2 | two_tags(union) 1
gcc   -O2 -fno-strict-aliasing : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
clang -O0                      : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
clang -O2                      : two_tags 1 | same_tag 2 | int_field 2 | two_tags(union) 1
clang -O2 -fno-strict-aliasing : two_tags 2 | same_tag 2 | int_field 2 | two_tags(union) 2
```

**왜 그런가**

- **`struct meters` 와 `struct seconds` 는 멤버가 같아도 호환되지 않는다** — 태그가 다르다. 컴파일러는 `ps->v = 2` 가 `pm->v` 를 바꿀 수 없다고 보고 1 을 돌려줬다.
- **`same_tag`** 는 두 포인터의 타입이 같으므로 겹칠 수 있다. 이 규칙은 타입이 같은 포인터에 대해서는 아무것도 가정하게 해 주지 않는다(그쪽은 `restrict` 의 일이다).
- **`int_field`** 는 `int *` 가 구조체의 `int` 멤버를 가리킬 수 있으므로 다시 읽는다.
- **마지막 호출은 `two_tags` 와 같은 1 이다.** 두 구조체를 union 에 넣었지만 함수 안의 접근은 union 타입을 거치지 않고 멤버의 주소로 받은 포인터를 거친다. GCC 문서는 펀닝이 허용되는 것을 메모리를 union 타입을 거쳐 접근할 때로 적는다.

### 6. 다시 읽는 것은 `fill_int` 와 `fill_uchar`, 한 번만 읽는 것은 `fill_float` — 쓰는 타입이 `*len` 과 겹칠 수 있느냐가 가른다

**출력**

```text
===== gcc -std=c17 -Wall -Wextra -pedantic -O2 -c s55d.c -o d.o && objdump -dr --no-show-raw-insn -M intel d.o | expand | awk '/<fill_float>:/,/ret/;/<fill_uchar>:/,/ret/' (exit=0) =====
0000000000000020 <fill_float>:
  20:   endbr64
  24:   mov    edx,DWORD PTR [rsi]
  26:   test   edx,edx
  28:   jle    38 <fill_float+0x18>
  2a:   shl    rdx,0x2
  2e:   xor    esi,esi
  30:   jmp    35 <fill_float+0x15>
                        31: R_X86_64_PLT32      memset-0x4
  35:   nop    DWORD PTR [rax]
  38:   ret
0000000000000040 <fill_uchar>:
  40:   endbr64
  44:   mov    eax,DWORD PTR [rsi]
  46:   test   eax,eax
  48:   jle    5c <fill_uchar+0x1c>
  4a:   xor    eax,eax
  4c:   nop    DWORD PTR [rax+0x0]
  50:   mov    BYTE PTR [rdi+rax*1],0x0
  54:   add    rax,0x1
  58:   cmp    DWORD PTR [rsi],eax
  5a:   jg     50 <fill_uchar+0x10>
  5c:   ret
```

**왜 그런가**

- **`fill_int`** — `dst[i]` 도 `*len` 도 `int` 다. `dst[i] = 0` 이 `*len` 을 0 으로 바꿨을 수 있으므로 돌 때마다 `cmp DWORD PTR [rsi],eax` 로 다시 읽는다(기계어는 정리 글 (5)).
- **`fill_float`** — `float` lvalue 로 쓰는 것은 `int` 객체를 바꿀 수 없다(목록 밖이라 그런 프로그램은 UB). 그래서 `*len` 을 한 번(`24`) 읽어 횟수를 정하고 루프 전체를 `memset` 호출 하나로 바꿨다.
- **`fill_uchar`** — 문자 타입은 어느 객체와도 겹칠 수 있다. `dst[i] = 0` 이 `*len` 의 바이트 하나를 바꿨을 수 있으므로 `fill_int` 처럼 다시 읽는다(`58`). 문자 타입의 예외가 최적화에서는 비용이 되는 자리다.
- **`-fno-strict-aliasing`** 을 주면 `fill_float` 도 돌 때마다 다시 읽는 꼴로 돌아갔다. 플래그가 끄는 것은 위반한 코드의 사고만이 아니라 이 줄이기 전체다.

### 7. `plain` 1 · `marked` 1073741824 · `by_memcpy` 1073741824 — 표준 C 만으로 규칙 안인 것은 `by_memcpy`

**출력**

```text
===== s55f.c — 여섯 빌드 (모두 -std=c17 -Wall -Wextra, 경고 0 · run exit=0) =====
gcc   -O0                      : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
gcc   -O2                      : plain 1          | marked 1073741824 | by_memcpy 1073741824
gcc   -O2 -fno-strict-aliasing : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
clang -O0                      : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
clang -O2                      : plain 1          | marked 1073741824 | by_memcpy 1073741824
clang -O2 -fno-strict-aliasing : plain 1073741824 | marked 1073741824 | by_memcpy 1073741824
```

**왜 그런가**

- **`by_memcpy`** 는 바이트를 옮긴다. 문자 타입의 접근이라 어느 타입의 객체에나 할 수 있고, 컴파일러는 `memcpy` 가 `*pi` 를 바꿨을 수 있다고 보고 다시 읽는다. 여섯 빌드의 값이 같다.
- **`marked`** 는 GNU 확장 `__may_alias__` 에 기댄다. GCC 문서는 이 속성이 붙은 타입의 포인터로 하는 접근을 문자 타입처럼 다룬다고 적는다. gcc 와 clang 에서는 다시 읽지만 표준 C 의 보장이 아니다.
- **`plain`** 은 아무것에도 기대지 않은 위반이다. 값이 맞게 나오는 빌드(`-O0` · `-fno-strict-aliasing`)는 컴파일러가 그 가정을 쓰지 않았을 뿐이다.

### 8. ① 0건 ② 1건 ③ 2건 ④ 3건 — 수준을 내리면 더 잡고 거짓 경고가 는다. UBSan · ASan 은 보고하지 않는다

**출력**

```text
===== s55g.c — 경고의 수 (-std=c17 -pedantic -c) =====
cc    | 최적화 | 경고 플래그                         | 경고
gcc   | -O0   | -Wall -Wextra                      | 0
gcc   | -O0   | -Wall -Wextra -Wstrict-aliasing=1  | 0
gcc   | -O2   | -Wall -Wextra                      | 1  (direct)
gcc   | -O2   | -Wall -Wextra -Wstrict-aliasing=2  | 2  (direct · two_step)
gcc   | -O2   | -Wall -Wextra -Wstrict-aliasing=1  | 3  (direct · two_step · from_param)
clang | -O0   | -Wall -Wextra -Wstrict-aliasing=1  | 0
clang | -O2   | -Wall -Wextra -Wstrict-aliasing=1  | 0
```

**왜 그런가**

- **①** 이 경고는 `-fstrict-aliasing` 이 켜져 있을 때만 움직인다고 GCC 문서가 적는다. `-O0` 에서는 그 최적화가 꺼져 있어 수준과 상관없이 0건이다.
- **②** `-Wall` 이 켜는 것은 수준 3 이고, 한 식 안에서 주소를 받아 캐스트하고 역참조하는 꼴(`direct`)만 잡았다.
- **③ · ④** 수준 2 는 두 문장에 걸친 `two_step` 을, 수준 1 은 넘겨받은 포인터를 캐스트하는 `from_param` 까지 잡는다. 문서는 수준 1 을 놓치는 것이 아주 적은 대신 거짓 경고가 많다고 적는다 — 실제로 `s55a.c` 는 수준 2 에서 목록 안인 `struct box` 줄에도 경고(`might break`)를 냈다.
- **얻는 것은 덜 놓치는 것, 잃는 것은 경고의 정확도다.** 어느 수준도 「모두 잡는다」를 약속하지 않는다(문서: 「does not catch all cases」). clang 18.1 은 표의 두 조합에서 0건이었고, Clang 의 진단 목록은 이 플래그가 GCC 호환용일 뿐 clang 에서는 아무 효과가 없다고 적는다.
- **UBSan · ASan** — 보고하지 않는다. `s55a.c` 를 `-O2 -fsanitize=undefined,address` 로 돌렸을 때 두 컴파일러 모두 보고 없이 0 으로 끝났다. 이 위반만 보는 것은 clang 의 TypeSanitizer 인데 이 판(18.1.3)에는 없다.

### 9. ① 허용 ② 허용 ③ UB ④ UB ⑤ 확장이 받아 줌 ⑥ 플래그가 받아 줌

**왜 그런가**

- **①** 문자 타입 — 목록의 마지막 항목이다.
- **②** 부호만 다른 짝 — 목록 안이다.
- **③** 크기가 같아도 `long` 과 `long long` 은 서로 다른 타입이고 목록의 어느 항목에도 들지 않는다.
- **④** 문자 타입의 예외는 읽는 lvalue 가 문자 타입일 때다. 여기서는 객체가 문자 배열이고 lvalue 는 `int` 다.
- **⑤** 표준에는 이 속성이 없다. GCC(와 clang)가 그런 포인터의 접근을 문자 타입처럼 다뤄 준다.
- **⑥** 표준으로는 ①처럼 허용되는 것이 아니라 여전히 UB 다. 그 플래그를 준 빌드에서 컴파일러가 「겹치지 않는다」는 가정을 쓰지 않을 뿐이다. 플래그 없이 빌드하면 받아 주는 것이 사라진다.

### 10. 어기는 자리는 `h->length` 의 읽기 — 세 확인은 모두 「컴파일러가 가정을 썼을 때의 흔적」이나 다른 종류의 잘못만 본다

**왜 그런가**

- **위반** — `buf` 가 가리키는 객체는 `unsigned char` 배열로 선언돼 있다. 그것을 `struct header` 의 멤버(`uint32_t`) lvalue 로 읽는 것은 목록 밖이다(3번과 같은 방향). 정렬이 맞지 않는 주소면 위반이 하나 더 얹힌다.
- **테스트(`-O0`)** — gcc 에서 이 가정에 기댄 최적화는 `-O2` · `-O3` · `-Os` 에서 켜진다. `-O0` 의 통과는 그 최적화가 없을 때의 값일 뿐이다. `-O2` 에서도 컴파일러가 가정을 쓸 기회가 없으면 값이 같다(3번).
- **경고** — `-Wall` 의 수준 3 은 8번의 세 꼴 가운데 한 식 안의 것만 잡았고, 넘겨받은 `int *` 를 캐스트하는 꼴은 수준 1 에서야 나왔다. 이 코드처럼 `unsigned char *` 를 캐스트하는 꼴은 `-O2` 의 수준 1 에서도 0건이었다. `-O0` 에서는 어느 수준도 0건이다.
- **sanitizer** — UBSan · ASan 은 잘못된 주소나 범위 밖의 값을 본다. 타입이 맞지 않는 접근은 보지 않는다(8번).
- **`memcpy`** — `struct header h; memcpy(&h, buf, sizeof h);` 로 옮긴 뒤 읽는다. 표준 C 만으로 되고 정렬이 맞지 않는 버퍼에서도 되며, 최적화한 빌드에 호출이 남지 않았다(3번). 요구하는 것은 코드를 고치는 일뿐이다.
- **union** — 버퍼 자체를 `union { unsigned char bytes[N]; struct header h; }` 로 선언해 union 타입을 거쳐 접근해야 한다. 버퍼의 선언을 바꿀 수 있어야 하고, 멤버의 주소를 떼어 넘기면 다시 같은 문제이며(5번), C++ 와 나눠 쓰는 코드에는 쓸 수 없다.
- **`-fno-strict-aliasing`** — 코드를 고치지 않는다. 대신 빌드 전체에서 6번의 줄이기를 끄고, 그 플래그 없이 빌드되는 곳에서는 다시 UB 다. 고칠 수 없는 옛 코드를 위한 길이다.

## 실행 검증

**재대조** — 블록은 전부 받은 출력에서 조립했다. 1번 · 4번 · 5번 · 7번 · 8번의 격자는 빌드마다 컴파일하고 돌린 출력을 한 표로 모은 요약이고 값은 그대로다. 모든 프로그램을 두 번 돌려 같았다.

**구현 의존 항목** — 다음은 이 환경에서만 그렇다.

- **1번 · 4번 · 5번 · 7번의 값 가운데 위반한 줄의 값 전부**(1 · 2 · 1073741824) — UB 의 결과다.
- **3번의 「값이 같았다」** · 바이트의 순서(`44 33 22 11`) — 앞은 UB 의 결과, 뒤는 리틀 엔디언.
- **6번의 기계어** · `memset` 으로 바꾼 것 — 컴파일러가 고른 구현이다.
- **8번의 경고 수** — gcc 13.3 의 구현. clang 은 0건이었다.
- **2번의 `long` 과 `long long` 이 같은 크기라는 전제** — 구현 정의.

**구현 의존이 아닌 것** — 1번 · 2번 · 9번의 분류(목록에 드는가) · 3번의 방향 · 4번의 유효 타입 · 5번의 「태그가 다르면 호환되지 않는다」. 어느 C 구현에서도 같다(9번의 ⑤ · ⑥ 은 그 확장과 플래그가 있는 컴파일러에서).

**안 돌려 본 것** — TypeSanitizer(`-fsanitize=type` — clang 18.1.3 이 거절했다) · 9번의 조각들 가운데 ④(3번이 `uint32_t` 로 같은 방향을 돌렸다) · 32비트 대상 · 다른 판의 컴파일러. 10번의 `packet_length` 는 gcc `-O2` 의 경고 수만 세 수준으로 셌다(모두 0건).

## 실행 환경

이 파일의 출력 · 경고의 수 · 기계어는 **gcc (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **clang 18.1.3** · **glibc 2.39** · x86-64 Linux 에서 실제로 돌려 얻은 것이다. 기본은 `-std=c17 -Wall -Wextra -pedantic`, 셸은 `LC_ALL=C`.\
소스는 `s55a.c` \~ `s55g.c` 이고 전체는 질문 글에 있다.\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(N3220 · GCC 13.3 문서 · Clang 18.1 · 20.1 문서 · 리눅스 커널 `Makefile`)다.
