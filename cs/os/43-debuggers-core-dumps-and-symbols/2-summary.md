# os/43-debuggers-core-dumps-and-symbols — 디버거는 ptrace로 산 프로세스를 읽고, 코어 덤프는 죽는 순간을 파일로 남기고, 심볼이 주소를 이름으로 되돌린다 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.
[03-interrupts-traps-faults](../03-interrupts-traps-faults/2-summary.md)는 `int3`이 트랩을 일으켜 SIGTRAP이 된다는 것을, [06-signals](../06-signals/2-summary.md)는 시그널의 기본 동작을, [29-linking-and-loading](../29-linking-and-loading/2-summary.md)은 심볼 테이블을, [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md)은 스택 프레임을 다뤘다. 그런데 여러 글이 "코어 덤프를 `gdb`로 열어 `bt`를 본다"고 적으면서도 gdb가 무엇을 읽어 그 줄을 찍는지는 어디에도 없다.
여기서는 그 장치 넷을 정의한다. 남의 프로세스를 멈추고 읽는 시스템 콜(ptrace), 원하는 자리에서 멈추게 하는 법(브레이크포인트), 주소를 이름과 줄로 되돌리는 표(심볼과 디버그 정보), 죽는 순간을 파일로 남기는 법(코어 덤프)이다. 런타임이 스스로 쓰는 스레드 덤프가 이것들과 어떻게 다른지도 본다.
장치까지만 다룬다. 가설을 세우고 좁혀 가는 방법은 [engineering-practice/21-debugging-methodology](../../engineering-practice/21-debugging-methodology/2-summary.md)가 맡는다. 같은 브레이크포인트 기법을 커널 안에서 쓰는 것이 [42-ebpf-and-dynamic-tracing](../42-ebpf-and-dynamic-tracing/2-summary.md)의 kprobe다.

새벽에 서비스가 `Segmentation fault (core dumped)` 한 줄을 남기고 죽었다. 종료 코드는 139다. 알고 싶은 것은 "어느 함수의 몇 번째 줄에서, 어떤 값을 들고 죽었나"다. 이 물음에는 어려움이 셋 있다.

- 프로세스는 이미 없다. 메모리와 레지스터는 프로세스가 끝나면 사라진다.
- 남은 것이 있어도 숫자뿐이다. CPU는 `0x5b822eb4f1e9`에서 죽었지 `memo_length`의 12번째 줄에서 죽지 않았다.
- 살아 있는 프로세스라도 남의 것이다. 프로세스의 주소 공간은 서로 격리돼 있다([09-address-space](../09-address-space/2-summary.md)).

택배 사고에 빗대면 이렇다. 사고 현장의 사진(코어 덤프)이 있어야 하고, 사진 속 선반 번호를 품목 이름으로 바꾸는 창고 대장(심볼)이 있어야 하고, 영업 중인 창고에 들어가 컨베이어를 세우려면 출입 허가(ptrace의 권한 검사)가 있어야 한다. 똑같은 구조다. 아래 표는 네 장치가 각각 어느 어려움을 푸는지 보여 준다.

| 장치 | 푸는 어려움 | 누가 만드나 |
|---|---|---|
| ptrace | 살아 있는 남의 프로세스를 멈추고 읽고 고친다 | 커널(시스템 콜) |
| 브레이크포인트 | 원하는 자리에 왔을 때 멈춘다 | 디버거가 ptrace로 심는다 |
| 심볼 · 디버그 정보 | 주소를 함수 이름 · 파일 · 줄 · 변수로 되돌린다 | 컴파일러와 링커 |
| 코어 덤프 | 죽는 순간의 메모리와 레지스터를 파일로 남긴다 | 커널(시그널의 기본 동작) |

## 동작·원리

### ptrace — 한 프로세스가 다른 프로세스를 멈추고 읽고 고친다

```text
   tracer (gdb · strace)                       tracee (스레드 하나)
   ─────────────────────                       ────────────────────
   ptrace(PTRACE_ATTACH, tid)  ──────────────▶  SIGSTOP을 받고 멈춘다
   waitpid(tid, &status)       ◀── 멈춤 통지 ──  (ptrace-stop)
   ptrace(PTRACE_GETREGS …)        레지스터를 읽는다
   ptrace(PTRACE_PEEKTEXT …)       메모리 한 워드를 읽는다
   ptrace(PTRACE_POKETEXT …)       메모리 한 워드를 쓴다
   ptrace(PTRACE_CONT, tid)    ──────────────▶  다시 돈다
   …                           ◀── 시그널이 오면 또 멈춰 tracer에게 먼저 알린다
   ptrace(PTRACE_DETACH, tid)  ──────────────▶  추적 없이 돈다
```

- *ptrace*: 한 프로세스(tracer)가 다른 프로세스(tracee)의 실행을 지켜보고 제어하며 메모리와 레지스터를 읽고 바꾸게 하는 시스템 콜이다. 매뉴얼은 쓰임을 브레이크포인트 디버깅과 시스템 콜 추적 둘로 든다(ptrace(2) DESCRIPTION). `gdb`와 `strace`가 이 위에 서 있다.
  - 흔한 오해: "프로세스에 붙는다." 붙는 단위는 **스레드**다. 매뉴얼은 tracee가 "(one) thread"를 뜻한다고 못 박는다. 스레드가 여럿이면 디버거가 하나하나에 붙는다.
- 추적은 두 길로 시작한다. 자식이 `PTRACE_TRACEME`를 부른 뒤 `execve`하거나(디버거 아래에서 프로그램을 시작하는 길), tracer가 이미 도는 대상에 `PTRACE_ATTACH`나 `PTRACE_SEIZE`를 건다(같은 글). `PTRACE_ATTACH`는 대상에 SIGSTOP을 보내 세우고, `PTRACE_SEIZE`는 세우지 않고 붙는다.
- 추적 중인 tracee는 **시그널이 전달될 때마다 멈춘다**. 무시하도록 해 둔 시그널이어도 그렇다. 예외는 SIGKILL이다. tracer는 `waitpid`로 멈춤을 알고, 다시 돌릴 때 그 시그널을 삼킬지 그대로 줄지 다른 시그널로 바꿀지 정한다(같은 글). 디버거가 SIGSEGV를 먼저 보고 "여기서 죽으려 했다"를 보여 줄 수 있는 까닭이다.
- 읽고 쓰는 명령은 tracee가 멈춰 있을 때만 된다. 아니면 `ESRCH`로 실패한다(같은 글 "Informational and restarting ptrace commands"). `PTRACE_PEEKTEXT` · `PTRACE_POKETEXT`는 메모리를 한 워드씩, `PTRACE_GETREGS` · `PTRACE_SETREGS`는 범용 레지스터를 통째로 다룬다.
- `PTRACE_SINGLESTEP`은 명령 하나만 실행하고 다시 멈추게 한다. tracer에게는 SIGTRAP으로 멈춘 것처럼 보인다(같은 글).
- tracer는 하나다. 이미 추적되는 대상에 또 붙으려 하면 `EPERM`이다(같은 글 ERRORS). 누가 붙어 있는지는 `/proc/<pid>/status`의 `TracerPid`에 나온다(proc_pid_status(5)). 붙은 것이 없으면 0이다.
- tracer가 죽으면 tracee는 자동으로 떼어져 다시 돈다(같은 글 "Attaching and detaching"). 예외는 tracer가 `PTRACE_O_EXITKILL`을 걸어 둔 때다. 그때는 tracee도 SIGKILL로 죽는다. gdb는 자기가 시작한 프로그램에는 이것을 걸고, 이미 돌던 프로세스에 붙었을 때는 걸지 않는다(gdb 15 소스 gdb/linux-nat.c `linux_nat_ptrace_options`).
  - 떼어져 도는 것과 무사한 것은 다르다. 아래에서 볼 브레이크포인트가 코드에 심긴 채 tracer가 죽으면 대상은 혼자 그것을 밟는다. `gdb -p`로 붙어 브레이크포인트를 걸고 `continue`한 gdb를 `kill -9`로 죽이자 대상이 SIGTRAP(종료 코드 133)으로 죽었다. 브레이크포인트 없이 프롬프트에 세워 둔 gdb를 죽였을 때는 대상이 다시 돌았다(실험, 리눅스 7.0 · gdb 15.1, 2026-12-24).
- 비용은 [02-system-calls](../02-system-calls/2-summary.md)가 `strace`로 쟀다. 멈출 때마다 tracer로 문맥을 바꿨다가 돌아오는 값이다.

### 브레이크포인트 — 명령 한 바이트를 트랩으로 바꾼다

"이 함수에 오면 멈춰라"를 CPU에게 시키는 길은 둘이다. 코드를 고치거나, CPU의 전용 레지스터에 주소를 적어 둔다.

```text
  원래 코드                 브레이크포인트를 심은 뒤          멈췄다가 지나가는 차례
  401865: f3 0f 1e fa       401865: cc 0f 1e fa              ① CPU가 cc를 실행 → 트랩 → SIGTRAP
  401869: 01 3d …           401869: 01 3d …                  ② tracer가 깨어난다. rip는 401866
                                                             ③ 원래 바이트 f3을 되돌리고 rip를 401865로
                                                             ④ PTRACE_SINGLESTEP으로 그 명령 하나만 실행
                                                             ⑤ cc를 다시 심고 PTRACE_CONT
```

- *소프트웨어 브레이크포인트*: 디버거가 그 자리의 명령을 예외를 일으키는 명령으로 바꿔 써 두는 것이다. x86에서는 1바이트 명령 `int3`(기계어 `0xCC`)을 쓴다. CPU가 그것을 실행하면 트랩이 걸리고 커널이 SIGTRAP을 만든다(03번의 예외 벡터 표, 커널 소스 arch/x86/kernel/traps.c `do_int3_user`). 추적 중인 tracee는 시그널이 전달될 때 멈추므로 디버거가 깨어난다.
- 지나갈 때는 원래 명령을 되돌리고, 한 명령만 실행하고, 다시 심는다. GDB 내부 문서의 표현으로는 "restore the original instruction, single-step, re-insert the trap, and continue on"이다(GDB Wiki "Internals/Breakpoint Handling" — 2015년에 마지막으로 고쳐진 글이다). 되돌리지 않으면 원래 명령의 첫 바이트가 빠진 채 실행된다. 같은 글은 이 차례가 모든 스레드를 함께 세우는 방식(all-stop)에서만 맞다고 적는다. 다른 스레드가 도는 중이면 잠깐 되돌린 사이에 브레이크포인트를 놓친다.
- 브레이크포인트 명령은 그 명령 집합에서 가장 짧은 명령이어야 한다. 길면 다음 명령까지 덮어쓰고, 프로그램이 그 덮인 명령으로 뛰어들면 엉뚱한 바이트를 실행한다(같은 글).
- 코드를 실제로 고치는 방식이라 고칠 수 없는 코드(ROM)에는 쓰지 못하고, 자기 코드를 읽는 프로그램의 동작을 바꿀 수 있다(같은 글). gdb는 사용자가 메모리를 볼 때 심어 둔 바이트 대신 원래 바이트를 보여 준다(아래 실험).
- *하드웨어 브레이크포인트*: CPU의 디버그 레지스터에 주소를 적어 두면 그 주소를 실행하거나 건드릴 때 CPU가 예외를 낸다. 코드를 고치지 않는다. x86은 주소를 적는 레지스터가 넷(0 ~ 3번)이고 7번이 제어 레지스터다. 감시할 접근의 종류(실행 · 쓰기 · 읽기)와 길이(1 · 2 · 4 · 8바이트)를 제어 레지스터에 적는다(커널 소스 arch/x86/include/uapi/asm/debugreg.h). 디버거는 ptrace로 tracee의 디버그 레지스터 칸에 쓴다(arch/x86/kernel/ptrace.c — `PTRACE_POKEUSER`의 `u_debugreg` 범위 처리).
- *워치포인트*: "이 변수가 바뀌면 멈춰라"다. 하드웨어가 받쳐 주면 프로그램이 느려지지 않는다. 받쳐 주지 못하면 gdb가 한 명령씩 실행하며 값을 매번 비교하는데, GDB 매뉴얼은 이것이 보통 실행보다 "hundreds of times slower"라고 적는다(GDB 매뉴얼 "Set Watchpoints"). 주소 레지스터가 넷뿐이므로 하드웨어 쪽은 수가 모자랄 수 있다.

### 실험: 서른 줄짜리 디버거로 브레이크포인트를 건다

대상은 `add_score(10)` · `add_score(20)` · `add_score(30)`을 차례로 부르고 합을 찍는 C 프로그램이다. 주소가 바뀌지 않게 `-O1 -static -no-pie`로 빌드했고 `nm`이 알려 준 `add_score`의 주소는 `0x401865`다. 아래는 tracer의 핵심 부분이다(오류 검사는 뺐다).

```c
pid_t child = fork();
if (child == 0) {
    ptrace(PTRACE_TRACEME, 0, 0, 0);          /* 부모가 나를 추적한다 */
    execl(argv[1], argv[1], (char *)NULL);
}
waitpid(child, &status, 0);                   /* execve 직후의 멈춤 */

long original = ptrace(PTRACE_PEEKTEXT, child, (void *)address, 0);
long patched  = (original & ~0xffL) | 0xcc;   /* 첫 바이트만 int3으로 */
ptrace(PTRACE_POKETEXT, child, (void *)address, (void *)patched);

for (;;) {
    ptrace(PTRACE_CONT, child, 0, 0);
    waitpid(child, &status, 0);
    if (WIFEXITED(status)) break;
    ptrace(PTRACE_GETREGS, child, 0, &regs);  /* rip · rdi 를 찍는다 */
    ptrace(PTRACE_POKETEXT, child, (void *)address, (void *)original);
    regs.rip = address;                       /* int3 다음이 아니라 제자리로 */
    ptrace(PTRACE_SETREGS, child, 0, &regs);
    ptrace(PTRACE_SINGLESTEP, child, 0, 0);
    waitpid(child, &status, 0);
    ptrace(PTRACE_POKETEXT, child, (void *)address, (void *)patched);
}
```

(실험, 리눅스 7.0 · gcc 13.3 · x86-64, 2026-12-24)

```text
exec stop: signal 5
word at 0x401865: a2c13d01fa1e0ff3 -> a2c13d01fa1e0fcc
stop: signal 5  rip=0x401866  rdi=10
  after single step: signal 5  rip=0x401869
stop: signal 5  rip=0x401866  rdi=20
  after single step: signal 5  rip=0x401869
stop: signal 5  rip=0x401866  rdi=30
  after single step: signal 5  rip=0x401869
total=60
tracee exited with 0
```

- 시그널 5가 SIGTRAP이다. 첫 줄은 `PTRACE_TRACEME` 뒤의 `execve`가 만든 멈춤이다. 새 프로그램이 한 명령도 돌기 전에 tracer가 제어를 받는다.
- 워드의 맨 아래 바이트만 `f3`에서 `cc`로 바뀌었다. x86-64는 리틀 엔디언이라 주소 `0x401865`의 바이트가 워드의 맨 아래에 온다.
- 멈췄을 때 `rip`는 `0x401866`이다. `int3` 한 바이트를 이미 실행한 다음이다. 그래서 tracer가 `rip`를 `0x401865`로 되돌린다. `rdi`는 첫 번째 인자다(architecture/10번의 호출 규약).
- 한 명령을 실행한 뒤의 `rip`는 `0x401869`다. 원래 명령 `endbr64`가 4바이트이기 때문이다. 대상의 계산은 달라지지 않았다(`total=60`).
- 같은 대상에 gdb로 `break add_score`를 걸고 멈춘 자리에서 `x/1xb add_score`를 보면 `0xf3`이 나온다. 위 tracer가 본 `cc`가 아니다. gdb가 자기가 심은 바이트를 가려 보여 준다.

### 심볼과 디버그 정보 — 주소를 이름과 줄로 되돌리는 표

CPU와 커널은 주소만 안다. 이름 · 파일 · 줄 · 변수의 자리는 실행 파일 안의 표에 있고, 표마다 답하는 물음이 다르다.

| 표 | 답하는 물음 | 실행 때 메모리에 올라가나 |
|---|---|---|
| `.dynsym` | 동적 링커가 찾을 이름은 어느 주소인가 | 올라간다 |
| `.symtab` | 이 주소는 어느 함수 · 전역 변수인가 | 올라가지 않는다 |
| `.debug_info` | 함수의 인자와 지역 변수는 무엇이고 어디에 있나 | 올라가지 않는다 |
| `.debug_line` | 이 주소는 어느 파일의 몇 번째 줄인가 | 올라가지 않는다 |
| `.eh_frame` | 이 주소에서 호출한 쪽의 프레임으로 어떻게 거슬러 가나 | 올라간다 |

- `.symtab`과 `.dynsym`의 뜻은 29번이 정의했다. 여기서 볼 것은 "올라가나"다. 실행에 필요한 절만 메모리에 올라가고(섹션 속성 `SHF_ALLOC`), 디버거만 쓰는 절은 파일에만 있다(elf(5), 아래 실험의 플래그 열). 그래서 디버그 정보를 넣어도 실행 속도와 메모리는 그대로이고 파일만 커진다.
- *DWARF*: 컴파일러가 디버거에게 넘기는 디버그 정보의 형식 표준이다. 지금 판은 5(2017-02-13)이고 6은 작업 초안이다(dwarfstd.org, 2026-12-24 확인). gcc 13.3은 기본으로 버전 5를 낸다(실험의 `.debug_info` 머리).
  - *DIE*(debugging information entry): 소스의 것 하나(함수 · 변수 · 타입)를 **태그 하나와 속성 여럿**으로 적은 항목이다(DWARF 5 2.1절). 실험의 `handle` 함수는 `DW_TAG_subprogram`에 이름 · 선언된 줄 · 시작 주소(`DW_AT_low_pc` 0x11eb)가 속성으로 달려 있고, 그 아래에 인자 `id`의 `DW_TAG_formal_parameter`가 자식으로 달려 있다.
  - 줄 번호 표(`.debug_line`)는 개념으로는 명령마다 한 줄인 큰 행렬이다. 그대로는 너무 커서, 앞 줄과 같은 줄을 지우고 **상태 기계가 읽는 바이트코드**로 눌러 적는다. 읽는 쪽이 그 프로그램을 돌려 행렬을 되살린다(DWARF 5 6.2절).
  - 호출 프레임 정보(CFI)는 "이 주소에서 CFA는 어떤 레지스터 더하기 얼마이고, 저장된 레지스터는 CFA에서 얼마 떨어진 곳에 있다"를 주소 구간마다 적은 표다(6.4절). *CFA*(canonical frame address)는 호출한 쪽이 `call`을 하던 때의 스택 포인터 값으로 정한 프레임의 기준 주소다. 디버거는 이 표로 대상을 건드리지 않고 프레임을 하나씩 거슬러 간다. 표준은 이것을 "virtually unwind"라 부른다.
  - `.eh_frame`은 같은 꼴의 표를 실행 때에도 쓰도록 메모리에 올리는 절이다. 예외를 지원하는 언어(C++)가 스택을 되감을 때 쓴다(LSB 5.0 Core 10.6절 — `.debug_frame`과 "similar in format and purpose"라고 적는다). 그래서 `strip`이 떼지 않는다.
- *build ID*: 링커가 실행 파일에 넣는 고유한 비트열이다. 절 이름은 `.note.gnu.build-id`이고 기본 방식은 160비트 SHA-1이다(ld 매뉴얼 `--build-id`). 원래 파일, 심볼을 뗀 파일, 따로 떼어 둔 디버그 파일이 **같은 값**을 가진다(GDB 매뉴얼 "Separate Debug Files"). "이 코어와 이 디버그 정보가 같은 빌드에서 나왔나"를 이 값으로 맞춘다.
- 디버그 정보는 실행 파일과 따로 둘 수 있다. gdb는 두 가지로 찾는다(같은 글).
  - build ID로: 전역 디버그 디렉터리의 `.build-id/ab/cdef….debug`(앞 두 글자가 폴더, 나머지가 파일 이름).
  - debug link로: 실행 파일의 `.gnu_debuglink` 절에 적힌 파일 이름과 CRC. 실행 파일 옆, 그 옆의 `.debug/`, 전역 디버그 디렉터리 순으로 찾는다.
- *debuginfod*: build ID를 키로 디버그 정보 · 실행 파일 · 소스를 HTTP로 내주는 서버다. elfutils 0.178부터 들어 있고(sourceware.org "elfutils debuginfod services"), gdb는 로컬에서 못 찾은 디버그 파일을 여기에 물을 수 있다(GDB 매뉴얼 "Debuginfod").

### 실험: 심볼을 떼어 내면 무엇이 남나

NULL 포인터를 `strlen`에 넘겨 죽는 C 프로그램 `crash.c`를 `gcc -g -O0 -fno-inline`으로 빌드하고 세 벌을 만들었다. `strip -g`는 디버그 절만, `strip`은 `.symtab`까지 뗀다. `objcopy --only-keep-debug`는 반대로 디버그 쪽만 남긴다.

(실험, 리눅스 7.0 · gcc 13.3 · binutils 2.42, 2026-12-24 — `readelf -SW`에서 절 이름 · 종류 · 크기 · 플래그만 추렸다. `A`가 `SHF_ALLOC`이다)

```text
.note.gnu.build-id     NOTE       size=0x000024 flags=A
.dynsym                DYNSYM     size=0x000108 flags=A
.text                  PROGBITS   size=0x0001e5 flags=AX
.eh_frame              PROGBITS   size=0x0000ec flags=A
.debug_info            PROGBITS   size=0x0001e4 flags=-
.debug_line            PROGBITS   size=0x0000af flags=-
.symtab                SYMTAB     size=0x0003f0 flags=-
.strtab                STRTAB     size=0x00023b flags=-
```

```text
파일              크기(바이트)   nm 의 handle       Build ID
crash.full        18168          00000000000011eb t   39918447c1c4…
crash.nodebug     16056          00000000000011eb t   39918447c1c4…
crash.stripped    14472          (심볼 없음)          39918447c1c4…
crash.debug        6800          —                    39918447c1c4…
```

- 떼어 낸 것은 플래그에 `A`가 없는 절뿐이다. `.dynsym` 10개는 세 벌 모두에 남았다(`nm -D`). 동적 링커가 쓰기 때문이다.
- 네 파일의 build ID가 같다. 같은 폴더에서 같은 옵션으로 다시 빌드한 파일도 같은 값이 나왔고, 문자열 하나를 바꿔 빌드한 파일은 다른 값(`27c7991a…`)이 나왔다. 소스가 같아도 `-g`로 다른 폴더에서 빌드하면 값이 달랐다. 디버그 정보에 빌드한 폴더의 경로(`DW_AT_comp_dir`)가 들어가기 때문이다. "같은 소스"가 아니라 "같은 빌드"를 가리키는 값이다.
- 줄 번호 표의 한 대목은 이렇다(`readelf --debug-dump=decodedline`): `crash.c 18 0x1217` · `crash.c 19 0x1223`. `addr2line -f -e crash.full 0x1223`은 `handle` · `crash.c:19`를, `crash.stripped`에는 `??` · `??:0`을 돌려준다.

### 코어 덤프 — 죽는 순간의 메모리와 레지스터를 ELF 파일로

- *코어 덤프*: 프로세스가 끝나는 순간의 메모리 이미지를 담은 파일이다. 기본 동작이 "Core"인 시그널을 받아 죽을 때 커널이 쓴다(core(5)). 그런 시그널은 SIGSEGV · SIGABRT · SIGBUS · SIGFPE · SIGILL · SIGQUIT · SIGSYS · SIGTRAP · SIGXCPU · SIGXFSZ다(signal(7)의 표). SIGKILL과 SIGTERM은 아니다. OOM killer가 죽인 프로세스(137)에 코어가 없는 까닭이다.

```text
   코어 파일 (ELF, 종류 CORE)
   ┌────────────────────────────────────────────────────────────┐
   │ PT_NOTE   NT_PRSTATUS   스레드마다 하나: 레지스터 · 시그널 │
   │           NT_PRPSINFO   프로세스 이름 · 명령 줄 앞부분     │
   │           NT_SIGINFO    죽인 시그널의 siginfo              │
   │           NT_AUXV       보조 벡터                          │
   │           NT_FILE       파일 매핑의 목록(시작 · 끝 · 경로) │
   ├────────────────────────────────────────────────────────────┤
   │ PT_LOAD   힙 · 스택 · 데이터   내용이 들어 있다            │
   │ PT_LOAD   코드(.text) 영역     주소만 있고 내용은 0바이트  │
   └────────────────────────────────────────────────────────────┘
```

- 코어는 ELF 파일이다. 메모리 영역 하나가 `PT_LOAD` 세그먼트 하나가 되고, 레지스터 같은 나머지는 `PT_NOTE`에 들어간다(커널 소스 fs/binfmt_elf.c). `NT_FILE`은 "어느 주소 구간이 어느 파일의 어디였나"의 목록이다(같은 파일의 "Format of NT_FILE note" 주석).
- **코드는 들어 있지 않다.** 무엇을 쓸지는 `/proc/<pid>/coredump_filter`의 비트마스크가 정하고 기본값은 `0x33`이다. 익명 매핑(비트 0 · 1), ELF 머리(비트 4), 사유 huge page(비트 5)만 쓴다. 파일에서 온 매핑(비트 2 · 3)은 빠진다(core(5) "Controlling which mappings are written to the core dump"). 다만 파일에서 온 사유 매핑이라도 프로세스가 쓴 적이 있는 영역(전역 변수가 있는 `.data` 등)은 비트 0으로 담긴다(커널 소스 fs/coredump.c `vma_dump_size`). 실행 파일과 라이브러리의 코드는 디스크에 이미 있으니 다시 쓰지 않는 것이다.
  - 따라서 코어를 읽으려면 **같은 빌드의 실행 파일과 라이브러리**가 있어야 한다. 코어에는 "주소 X에서 죽었다"만 있고 X에 무슨 명령이 있었는지는 파일에 있다.
  - `madvise(MADV_DONTDUMP)`를 건 영역은 빠진다(core(5)).
- 어디에 쓰이는지는 `/proc/sys/kernel/core_pattern`이 정한다(core(5) "Naming of core dump files" · "Piping core dumps to a program").
  - 기본값은 `core`다. 죽은 프로세스의 작업 디렉터리에 그 이름으로 쓴다. `%p`(PID) · `%e`(comm 이름 — 보통 실행 파일 이름의 앞 15글자) · `%t`(시각) 같은 지정자를 넣을 수 있다.
  - 첫 글자가 `|`이면 파일로 쓰지 않고 **그 프로그램의 표준 입력으로** 넘긴다. 그 프로그램은 root로, 죽은 프로세스의 namespace가 아니라 처음(호스트)의 namespace에서 돈다. systemd를 쓰는 배포판은 이 자리에 `systemd-coredump`를 두고 `coredumpctl`로 꺼낸다. 작성 환경(Ubuntu 24.04)은 `apport`다.
- 쓰이지 않는 조건이 여럿 있다(core(5) DESCRIPTION).
  - 파일로 쓸 때 `RLIMIT_CORE`(`ulimit -c`)가 0이다. 프로그램에 넘길 때는 커널이 이 상한을 적용하지 않는다. 대신 받는 프로그램이 상한을 볼 수 있다. `systemd-coredump`는 죽은 프로세스의 `RLIMIT_CORE`가 충분할 때만 코어를 처리한다(systemd-coredump(8)).
  - 쓸 디렉터리가 없거나 쓸 수 없다. 파일 시스템이 찼거나 읽기 전용이다.
  - 프로세스가 dumpable이 아니다. 남의 것인 setuid 프로그램을 실행했거나 파일 capability로 권한을 얻은 경우다([40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md)). 프로세스가 `prctl(PR_SET_DUMPABLE, 0)`으로 스스로 끌 수도 있다(PR_SET_DUMPABLE(2const)). 권한이 바뀐 프로세스의 플래그에는 `/proc/sys/fs/suid_dumpable`의 값이 들어간다. 기본값 0이면 코어가 없고, 2이면 root만 읽을 수 있는 코어가 남는다(proc_sys_fs(5)). `systemd-coredump`를 쓰는 배포판의 설정과 작성 환경은 2다.
- 살아 있는 프로세스의 코어는 gdb의 `gcore`로 뜬다(core(5) NOTES). 죽이지 않고 그 순간을 파일로 남긴다. 교착처럼 "죽지는 않았는데 멈춘" 상태를 보존한 뒤 재시작할 때 쓴다([19-deadlock](../19-deadlock/2-summary.md)).

### 실험: 코어 하나를 세 가지 파일로 연다

`crash.stripped`를 `ulimit -c unlimited` 아래에서 돌려 커널이 코어를 쓰게 했다. 셸은 `Segmentation fault (core dumped)`와 139를 냈고, apport가 코어를 저장했다(450,560바이트). 같은 코어를 세 파일과 짝지어 `gdb <실행 파일> <코어>`의 `bt`를 봤다.

(실험, 리눅스 7.0 · gdb 15.1 · glibc 2.39와 그 디버그 패키지, 2026-12-24 — 0번 프레임과 4번 아래는 셋이 같아 뺐다)

```text
crash.stripped   #1  0x00005b822eb4f1e9 in ?? ()
                 #2  0x00005b822eb4f223 in ?? ()
                 #3  0x00005b822eb4f2a7 in ?? ()

crash.nodebug    #1  0x00005b822eb4f1e9 in memo_length ()
                 #2  0x00005b822eb4f223 in handle ()
                 #3  0x00005b822eb4f2a7 in main ()

crash.full       #1  0x00005b822eb4f1e9 in memo_length (order=0x7ffc6faee7a0) at crash.c:12
                 #2  0x00005b822eb4f223 in handle (id=7) at crash.c:18
                 #3  0x00005b822eb4f2a7 in main (argc=1, argv=0x7ffc6faee918) at crash.c:25
```

- 프레임의 **수와 주소**는 셋이 같다. 스택을 거슬러 가는 데는 이름이 필요 없다. `.eh_frame`이 세 파일에 모두 있다.
- `.symtab`이 있으면 함수 이름이, `.debug_info` · `.debug_line`까지 있으면 인자 · 파일 · 줄이 붙는다. `crash.full`로 열면 `frame 2`에서 `p order`가 `{id = 7, memo = 0x0}`을 찍는다. NULL이 어디서 왔는지가 보인다.
- 코어의 세그먼트 표(`readelf -l`)에서 실행 파일과 libc의 코드 영역(`R E`)은 파일 안 크기가 0이었다. 힙과 스택은 크기가 그대로였다. `coredump_filter`에 `0x3f`를 써서 파일 매핑까지 담게 하자 코어가 2,764,800바이트로 커졌다.
- 프로그램이 `malloc`한 버퍼에 넣어 둔 문자열 `token-EXAMPLE-0001`이 코어에서 그대로 읽혔다(`x/s secret`). 힙은 익명 매핑이라 기본으로 담긴다.
- 소스를 한 글자 바꿔 다시 빌드한 실행 파일로 같은 코어를 열자 gdb가 `warning: core file may not match specified executable file.`을 냈다. 그러고도 `bt`는 그럴듯한 이름과 줄을 찍었다. 이 경고를 지나치면 틀린 줄을 믿게 된다.

### 런타임의 스레드 덤프 — 디버거가 읽는 것이 아니라 프로세스가 스스로 쓴다

Java의 `jstack`이 찍는 스레드 덤프는 위의 장치와 겉은 닮았고 길은 다르다. 디버거는 **밖에서** 메모리를 읽어 해석한다. 스레드 덤프는 런타임이 **안에서** 자기 자료구조를 읽어 글로 쓴다.

- HotSpot JVM은 SIGQUIT을 받으면 죽지 않고 실행 중인 스레드의 스택을 표준 출력에 쓴다. `kill -QUIT <pid>`가 스레드 덤프를 찍는 까닭이다(JDK 21 Troubleshooting Guide "Diagnostic Tools").
- `jstack` · `jcmd`는 *동적 attach*를 쓴다. 리눅스에서는 클라이언트가 `.attach_pid<pid>` 파일을 만들고 대상 JVM에 SIGQUIT을 보낸다. JVM의 SIGQUIT 핸들러가 그 파일을 보고 attach 리스너 스레드를 띄우고, 둘은 유닉스 도메인 소켓으로 말한다(OpenJDK "HotSpot Serviceability" 문서의 Dynamic Attach 절).
- 같은 문서는 다른 길도 적는다. *Serviceability Agent*(`jhsdb`)는 대상 안에서 코드를 돌리지 않고 밖에서 비트를 읽는다. 리눅스에서는 주로 ptrace를 쓰고, 읽는 동안 대상은 멈춘다. 코어 파일도 읽는다.

(실험, JDK 21.0.5 temurin · strace 6.8 · 리눅스 7.0, 2026-12-24 — 스레드 하나가 `synchronized` 안에서 자는 프로그램에 `jstack <pid>`를 `strace -f -e trace=ptrace,kill,connect,openat` 아래에서 돌렸다. PID는 `PID`로 바꿔 적었다)

```text
kill(PID, 0)                = 0
openat(AT_FDCWD, "/proc/PID/cwd/.attach_pidPID", O_RDWR|O_CREAT|O_EXCL, 0666) = 4
kill(PID, SIGQUIT)          = 0
connect(4, {sa_family=AF_UNIX, sun_path="/proc/PID/root/tmp/.java_pidPID"}, 110) = 0
```

- `ptrace` 호출은 0건이었다. 대상의 `TracerPid`는 내내 0이었고, `jstack`은 `"worker-1" … TIMED_WAITING (sleeping)`과 `- locked <…> (a java.lang.Class for Sleeper)`를 찍었다. 락을 누가 잡고 있는지는 JVM만 아는 정보다.
- 같은 대상에 `jhsdb jstack --pid`를 돌리면 `ptrace(PTRACE_ATTACH, ..) failed … Operation not permitted`로 실패했다. 다음 절의 권한 검사에 걸린 것이다.
- 맞바꿈은 이렇다. 스스로 쓰는 덤프는 대상이 **협조할 수 있어야** 나온다. JVM이 시그널 핸들러를 돌리지 못할 만큼 망가졌으면 응답이 없다. 그때는 밖에서 읽는 길(코어 · `jhsdb`)만 남는다.

### 권한 — 누가 붙을 수 있나

남의 메모리를 읽고 고치는 일이므로 문이 여럿이다. 커널은 "ptrace 접근 검사"라는 한 절차로 ptrace와 `/proc/<pid>`의 민감한 파일 읽기를 함께 판정한다(ptrace(2) "Ptrace access mode checking").

1. **UID가 같거나 `CAP_SYS_PTRACE`가 있다.** 대상의 real · effective · saved UID(와 GID)가 모두 호출자와 같아야 한다.
2. **대상이 dumpable이다.** 아니면 `CAP_SYS_PTRACE`가 있어야 한다. 코어 덤프와 같은 플래그를 본다. 권한이 바뀐 프로세스의 메모리를 원래 사용자가 들여다보지 못하게 하는 장치가 두 곳에 함께 걸려 있는 것이다.
3. **LSM이 허락한다.** 그 가운데 Yama가 `ptrace_scope`로 한 겹을 더 건다.

`/proc/sys/kernel/yama/ptrace_scope`의 값은 넷이다(커널 문서 admin-guide/LSM/Yama.rst).

| 값 | 뜻 |
|---|---|
| 0 | 옛 방식. UID가 같고 dumpable이면 붙는다 |
| 1 | 자기 **자손**에만 붙는다. 대상이 `prctl(PR_SET_PTRACER, …)`로 디버거를 지정했거나 디버거에 `CAP_SYS_PTRACE`가 있으면 예외 |
| 2 | `CAP_SYS_PTRACE`가 있어야 한다. `PTRACE_TRACEME`도 마찬가지 |
| 3 | 누구도 붙지 못한다. 한 번 3으로 두면 바꿀 수 없다 |

- Yama 문서가 드는 까닭은 이렇다. 사용자의 프로그램 하나가 뚫리면 공격자가 같은 사용자의 다른 프로세스(SSH 세션 · GPG 에이전트)에 붙어 메모리의 자격 증명을 꺼낼 수 있다. 1은 `gdb ./app`과 `strace ./app`(자식으로 시작)은 그대로 두고 일반 사용자의 `gdb -p`만 막는다.
- 작성 환경은 1이다. `sleep`을 띄우고 `gdb -p`를 하면 `Could not attach to process. … check the setting of /proc/sys/kernel/yama/ptrace_scope`가, `strace -p`를 하면 `ptrace(PTRACE_SEIZE, …): Operation not permitted`가 나왔다(같은 날 실험).

## 쓰이는 자료구조·알고리즘

- **심볼 테이블** — 주소 구간과 이름의 표. 디버거는 "이 주소를 품은 함수"를 찾는다. 표의 정의는 [29-linking-and-loading](../29-linking-and-loading/2-summary.md)의 1절.
- **트리** — DIE는 부모와 자식으로 엮인다. 컴파일 단위 아래 함수, 함수 아래 인자와 지역 변수. 변수 이름을 찾을 때 지금 주소를 품은 함수에서 바깥으로 올라간다.
- **상태 기계와 바이트코드** — 줄 번호 표는 행렬을 그대로 두지 않고 "행렬을 만들어 내는 프로그램"으로 적는다. 크기를 줄이고 읽을 때 계산을 치르는 맞바꿈이다.
- **해시** — build ID는 파일 내용의 해시(기본 SHA-1)다. 같은 빌드를 가려내는 키이자 debuginfod가 파일을 찾는 주소다. [algorithm/12-hash-functions](../../algorithm/12-hash-functions/2-summary.md).
- **비트마스크** — `coredump_filter`는 매핑 종류마다 한 비트다.
- **스택 되감기** — 프레임에서 호출한 쪽 프레임으로 한 칸씩 올라가는 반복. 프레임 포인터의 사슬을 따라가는 방법과 CFI 표를 찾아 계산하는 방법이 있다. 앞의 것은 [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md)이 다뤘다.

## 적용 — 풀어나가는 법

쉬운 예부터. 내 노트북에서 C 프로그램이 죽으면 `gdb ./app`으로 다시 돌려 죽는 자리에서 `bt`를 본다. 디버거의 자식으로 시작하므로 권한 문제도 없다. 운영에서는 같은 구조에 조건이 붙는다. 다시 돌릴 수 없고(이미 죽었다), 멈출 수 없고(요청을 받고 있다), 실행 파일에 심볼이 없다. 아래는 그 조건에서의 순서다.

### 1. 죽은 프로세스 — 코어가 어디로 갔는지부터 찾는다

```bash
cat /proc/sys/kernel/core_pattern        # 파일 이름의 틀인가, | 로 시작하는 프로그램인가
ulimit -c                                # 파일로 쓸 때의 상한. 0 이면 쓰지 않는다
cat /proc/<pid>/coredump_filter          # 살아 있는 동료 프로세스로 기본값 확인
coredumpctl list                         # systemd-coredump 가 받는 환경
coredumpctl dump <pid> -o core           # 보관소에서 파일로 꺼낸다
```

- 서비스로 뜬 프로세스의 상한은 내 로그인 셸의 `ulimit`과 다를 수 있다. 그 프로세스의 값은 `/proc/<pid>/limits`의 `Max core file size` 줄에 있다. systemd가 띄운 서비스는 유닛의 `LimitCORE=`로 정한다(systemd-coredump(8)).
- 컨테이너 안에서 죽어도 `core_pattern`은 호스트 커널의 설정 하나다. `|` 프로그램은 호스트에서 돈다. 코어는 컨테이너 안이 아니라 호스트의 보관소에 있다.

### 2. 코어를 연다 — 준비물 셋

코어 하나로는 숫자뿐이다. 같은 빌드의 실행 파일, 그때 쓰인 공유 라이브러리, 디버그 정보가 함께 있어야 한다.

```bash
file core                                # 어느 실행 파일이 남긴 코어인지
readelf -n ./app | grep 'Build ID'       # 손에 든 실행 파일이 그 빌드가 맞는지
gdb ./app core
(gdb) bt                                 # 죽은 스레드의 스택
(gdb) thread apply all bt                # 모든 스레드
(gdb) frame 2
(gdb) info locals                        # 그 프레임의 지역 변수
(gdb) info registers rip
(gdb) x/i $pc                            # 죽은 자리의 명령
```

- 라이브러리가 다른 서버(다른 배포판 · 다른 glibc)에서 코어를 열면 라이브러리 프레임이 틀리게 나온다. 코어를 만든 것과 같은 이미지 안에서 연다.
- 최적화한 빌드에서는 인자와 지역 변수가 `<optimized out>`으로 나올 수 있다. 위 실험에서도 glibc의 프레임이 그랬다. 값이 레지스터에만 있다가 사라졌다는 뜻이지 디버그 정보가 없다는 뜻이 아니다.

### 3. 살아 있는 프로세스 — 멈추는 값을 먼저 셈한다

```bash
grep TracerPid /proc/<pid>/status                      # 이미 누가 붙어 있나
gdb -p <pid> -batch -ex 'thread apply all bt'          # 붙어서 스택만 찍고 뗀다
gcore -o /var/tmp/app <pid>                            # 코어를 뜨고 뗀다
jcmd <pid> Thread.print                                # JVM 이면 런타임에게 시킨다
```

- 디버거가 붙어 있는 동안 대상은 멈춘다. 요청을 받는 프로세스라면 그 시간만큼 응답이 없다. `-batch`로 필요한 것만 찍고 바로 떼거나, 코어를 떠서 분석은 파일로 한다.
- 런타임이 스스로 쓰는 덤프(JVM의 `jcmd`)가 있으면 그것을 먼저 쓴다. ptrace 권한이 필요 없고 런타임만 아는 것(락의 주인 · 스레드 상태)이 함께 나온다. 응답이 없을 때에만 밖에서 읽는 길로 간다.
- 붙지 못하면 권한 절의 세 문을 차례로 본다.

### 4. 릴리스 빌드 — 디버그 정보를 떼어 따로 보관한다

```bash
gcc -g -O2 -o app app.c                        # 디버그 정보를 넣어 빌드한다
objcopy --only-keep-debug app app.debug        # 디버그 쪽만 따로 뜬다
strip -g app                                   # 배포할 파일에서는 뗀다
objcopy --add-gnu-debuglink=app.debug app      # 어느 디버그 파일인지 적어 둔다
readelf -n app | grep 'Build ID'               # 이 값을 키로 app.debug 를 보관한다
```

- 둘째 줄부터 넷째 줄까지가 GDB 매뉴얼의 절차다("Separate Debug Files").
- 배포 파일은 작아지고, 코어가 생기면 build ID로 디버그 파일을 찾아 붙인다. 빌드마다 디버그 파일을 보관하지 않으면 석 달 전 빌드의 코어는 영영 `??`다.
- `-g`를 빼고 빌드한 뒤 "운영 바이너리는 가벼워야 한다"고 하는 것은 맞바꿈을 잘못 안 것이다. 디버그 절은 메모리에 올라가지 않는다. 떼어 낼 것은 파일 크기뿐이고, 그것은 빌드한 뒤에 뗄 수 있다.

## 장애 시나리오와 대처

### 1. `(core dumped)`라고 찍혔는데 코어 파일이 없다

- **현상**: 프로세스가 139로 죽었다. 작업 디렉터리에 `core`가 없다.
- **보이는 형태**: 셸은 `Segmentation fault (core dumped)`를 찍는다. `find / -name 'core*'`에는 걸리는 것이 없다.
- **원인**: `core_pattern`이 `|`로 시작한다. 커널은 코어를 프로그램에 넘겼고(그래서 "dumped"), 그 프로그램이 다른 곳에 저장했거나 버렸다. 작성 환경에서 `ulimit -c 0`으로 같은 프로그램을 죽였더니 셸은 똑같이 `(core dumped)`를 찍었고 apport의 보관소에는 파일이 생기지 않았다. 커널은 넘길 때 상한을 보지 않는다. 이 환경의 `core_pattern`은 그 값을 `-c%c`로 apport에 넘기고, apport는 그 값이 0이면 코어를 쓰지 않는다(설치된 apport 2.28.3의 스크립트 `write_user_coredump`). `systemd-coredump`도 상한이 모자라면 저장하지 않는다. 그 밖에 non-dumpable 프로세스, 쓸 수 없는 디렉터리가 있다.
- **대처**: `core_pattern`을 먼저 읽는다. 받는 프로그램의 보관소(`coredumpctl list`, apport는 `/var/lib/apport/coredump/`)와 그 프로그램의 로그를 본다. 장애가 나기 전에 일부러 한 번 죽여 코어가 어디에 생기는지 확인해 둔다.

### 2. 백트레이스가 `??`뿐이거나 엉뚱한 함수를 가리킨다

- **현상**: 코어는 있는데 `bt`가 쓸모없다.
- **보이는 형태**: `#1 0x00005b82… in ?? ()`가 이어진다. 또는 이름은 나오는데 호출 관계가 말이 안 된다. `warning: core file may not match specified executable file.`
- **원인**: 앞의 것은 심볼을 뗀 실행 파일로 열었다. 뒤의 것은 **다른 빌드**의 실행 파일이나 디버그 파일로 열었다. 주소는 같아도 그 주소에 있는 함수가 다르다.
- **대처**: 코어를 남긴 빌드의 build ID로 디버그 파일을 찾는다. 배포 과정에 "build ID를 키로 디버그 파일을 보관한다"를 넣는다. 이름만이라도 급하면 `.symtab`이 남은 파일(`strip -g`만 한 것)로 연다.

### 3. `ptrace: Operation not permitted` — 붙지 못한다

- **현상**: `gdb -p` · `strace -p` · `jhsdb`가 시작하자마자 실패한다. 같은 사용자의 프로세스인데도 그렇다.
- **보이는 형태**: `Could not attach to process.` · `ptrace(PTRACE_SEIZE, 1234): Operation not permitted`.
- **원인**: 넷 가운데 하나다. Yama `ptrace_scope`가 1인데 대상이 내 자손이 아니고 `CAP_SYS_PTRACE`도 없다. `ptrace_scope`가 2 이상인데 `CAP_SYS_PTRACE`가 없다. 대상이 dumpable이 아니다(setuid 실행 · UID 전환). 이미 다른 tracer가 붙어 있다(`TracerPid`가 0이 아니다).
- **대처**: `TracerPid`, `ptrace_scope`, 대상의 UID를 차례로 본다. 권한을 넓히기 전에 ptrace가 필요 없는 길(런타임의 덤프 · 디버거의 자식으로 다시 시작)을 먼저 찾는다. `ptrace_scope`를 0으로 내리는 것은 그 서버의 모든 프로세스에 대한 문을 여는 일이다.

### 4. 디버거를 붙인 채 두어 서비스가 멈췄다

- **현상**: 프로세스는 살아 있고 CPU는 0%인데 요청에 답하지 않는다. 헬스 체크가 실패한다.
- **보이는 형태**: `ps`의 상태가 `t`(추적 정지)다([37-os-symptom-index](../37-os-symptom-index/2-summary.md)의 상태 표). `/proc/<pid>/status`의 `TracerPid`가 0이 아니다.
- **원인**: 누군가 `gdb -p`로 붙어 프롬프트에 세워 둔 채 자리를 떴다. `PTRACE_ATTACH`는 대상을 세운다. 디버거가 `continue`를 하거나 떼기 전까지 스레드들은 멈춰 있다.
- **대처**: `TracerPid`의 프로세스를 찾아 디버거에서 `detach`한다. 프롬프트에 세워 둔 디버거는 죽여도 tracee가 떼어져 다시 돈다. 그러나 브레이크포인트를 심고 `continue`한 디버거나 대상을 직접 시작한 디버거를 죽이면 대상도 죽을 수 있으므로(ptrace 절), `detach`가 먼저다. 운영 프로세스에는 대화형으로 붙지 않고 `-batch`나 `gcore`를 쓴다.

### 5. 코어 덤프가 디스크를 채우거나 비밀값을 싣고 나간다

- **현상**: 힙이 수십 GB인 프로세스가 죽은 뒤 디스크가 찼다. 또는 코어 파일이 지원 창구에 첨부돼 나갔다.
- **보이는 형태**: `No space left on device`. 죽은 프로세스가 재시작되지 않는다. 코어에서 `strings`로 토큰과 비밀번호가 읽힌다.
- **원인**: 코어는 익명 메모리를 통째로 담는다. 힙이 크면 코어도 크다. 힙에 있던 비밀값은 평문으로 들어간다(위 실험의 `token-EXAMPLE-0001`). 재시작 루프에 빠지면 죽을 때마다 하나씩 쌓인다.
- **대처**: 크기는 `coredump_filter`와 `MADV_DONTDUMP`(큰 캐시 영역)로 줄이고, 받는 프로그램의 보관 한도를 둔다. 비밀값을 다루는 프로세스는 `PR_SET_DUMPABLE`을 0으로 두는 것을 검토한다. 그 대가로 그 프로세스에는 `CAP_SYS_PTRACE`가 없는 디버거가 붙지 못한다. 코어 파일은 운영 데이터와 같은 등급으로 다룬다.

## 핵심 문장

- ptrace는 한 프로세스가 다른 스레드를 멈추고 메모리와 레지스터를 읽고 쓰게 하는 시스템 콜이다. 추적되는 스레드는 시그널이 올 때마다 멈춰 tracer에게 먼저 알린다.
- 소프트웨어 브레이크포인트는 명령의 첫 바이트를 `int3`으로 바꿔 쓰는 것이다. 지나갈 때는 원래 바이트를 되돌리고, 한 명령을 실행하고, 다시 심는다.
- 주소를 이름으로 바꾸는 것은 `.symtab`, 줄과 변수로 바꾸는 것은 DWARF다. 둘 다 메모리에 올라가지 않으므로 떼어 내도 실행은 같고, 떼어 낸 것은 build ID로 다시 짝짓는다.
- 코어 덤프는 레지스터와 익명 메모리를 담은 ELF 파일이다. 코드는 들어 있지 않아서 같은 빌드의 실행 파일이 있어야 읽힌다.
- 코어가 어디로 가는지는 `core_pattern`이, 무엇을 담는지는 `coredump_filter`가, 누가 붙을 수 있는지는 UID · dumpable · `ptrace_scope`가 정한다.
- 런타임의 스레드 덤프는 프로세스가 스스로 쓴다. ptrace 없이 나오고 런타임만 아는 것을 담지만, 프로세스가 협조할 수 없으면 나오지 않는다.

## 관련 주제·근거

- 선행
  - [03-interrupts-traps-faults](../03-interrupts-traps-faults/2-summary.md) — 트랩과 `int3` → SIGTRAP · [06-signals](../06-signals/2-summary.md) — 시그널의 기본 동작
  - [29-linking-and-loading](../29-linking-and-loading/2-summary.md) — 심볼 테이블 · 동적 링커 · [architecture/10-calling-convention-and-stack-frame](../../architecture/10-calling-convention-and-stack-frame/2-summary.md) — 스택 프레임과 인자 레지스터
- 후속 · 연결
  - [engineering-practice/21-debugging-methodology](../../engineering-practice/21-debugging-methodology/2-summary.md) — 이 장치들을 쓰는 방법(재현 · 가설 · 이분) · [reliability/36-profiling](../../reliability/36-profiling/2-summary.md) — 스택을 주기로 찍는 프로파일러
  - [02-system-calls](../02-system-calls/2-summary.md) · [31-os-observability-tools](../31-os-observability-tools/2-summary.md) — ptrace 위의 `strace`와 그 비용 · [42-ebpf-and-dynamic-tracing](../42-ebpf-and-dynamic-tracing/2-summary.md) — 커널 안의 브레이크포인트(kprobe)
  - [40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md) — `CAP_SYS_PTRACE` · setuid · LSM · [security/32-container-and-sandbox-isolation](../../security/32-container-and-sandbox-isolation/2-summary.md) — `core_pattern`이 namespace로 나뉘지 않는다는 것의 보안 쪽 의미
  - [19-deadlock](../19-deadlock/2-summary.md) — `thread apply all bt`와 `jstack`으로 교착 읽기 · [37-os-symptom-index](../37-os-symptom-index/2-summary.md) — 종료 코드와 `(core dumped)`의 색인
- 매뉴얼(man-pages 6.20, man7.org)
  - ptrace(2) — 명령 · 멈춤 상태 · ERRORS · "Ptrace access mode checking" · `ptrace_scope` <https://man7.org/linux/man-pages/man2/ptrace.2.html>
  - core(5) — 쓰이지 않는 조건 · `core_pattern` · 파이프 · `coredump_filter` · systemd <https://man7.org/linux/man-pages/man5/core.5.html>
  - signal(7)(기본 동작 Core의 표) · elf(5)(`.symtab` · `.dynsym` · `.note.gnu.build-id`) · PR_SET_DUMPABLE(2const) · proc_sys_fs(5)(`suid_dumpable`) · proc_pid_status(5)(`TracerPid`) · systemd-coredump(8)(`RLIMIT_CORE` · `LimitCORE=`)
- 커널 문서와 소스(태그 v7.0) <https://github.com/torvalds/linux/tree/v7.0>
  - Documentation/admin-guide/LSM/Yama.rst — `ptrace_scope`의 네 값과 까닭
  - fs/binfmt_elf.c(코어의 note와 `NT_FILE`의 형식) · fs/coredump.c(프로그램에 넘길 때의 상한 처리 · 무엇을 담을지 정하는 `vma_dump_size`) · arch/x86/kernel/traps.c(`do_int3_user`) · arch/x86/include/uapi/asm/debugreg.h · arch/x86/kernel/ptrace.c(디버그 레지스터 칸)
- 표준과 도구 문서
  - DWARF Debugging Information Format Version 5(2017-02-13) 2.1절 · 6.2절 · 6.4절 <https://dwarfstd.org/doc/DWARF5.pdf>
  - Linux Standard Base Core 5.0 10.6절 "Exception Frames" <https://refspecs.linuxfoundation.org/LSB_5.0.0/LSB-Core-generic/LSB-Core-generic/ehframechpt.html>
  - GDB 매뉴얼 "Separate Debug Files" · "Set Watchpoints" · "Core File Generation" · "Debuginfod" <https://sourceware.org/gdb/current/onlinedocs/gdb.html/>
  - gdb 15 소스 gdb/linux-nat.c(`PTRACE_O_EXITKILL`) · GDB Wiki "Internals/Breakpoint Handling" <https://sourceware.org/gdb/wiki/Internals/Breakpoint%20Handling> · GNU ld 매뉴얼 `--build-id` <https://sourceware.org/binutils/docs/ld/Options.html> · elfutils debuginfod <https://sourceware.org/elfutils/Debuginfod.html>
  - OpenJDK "HotSpot Serviceability"(Dynamic Attach · Serviceability Agent) <https://openjdk.org/groups/hotspot/docs/Serviceability.html> · JDK 21 Troubleshooting Guide "Diagnostic Tools" <https://docs.oracle.com/en/java/javase/21/troubleshoot/diagnostic-tools.html> · JDK 21 `jstack` 매뉴얼
- 실험 목록(리눅스 7.0, Ubuntu 24.04, x86-64, 일반 사용자, sudo 없이, 2026-12-24)
  - ptrace로 `int3`을 심고 되돌리는 tracer(gcc 13.3) · 같은 자리를 gdb 15.1의 브레이크포인트로 보기
  - 실행 파일 세 벌의 절 · 크기 · `nm` · build ID · `addr2line` · DWARF 덤프(binutils 2.42)
  - 커널이 쓴 코어(apport가 저장)를 세 실행 파일과 다른 빌드로 열기 · `coredump_filter` 0x33과 0x3f의 크기 · `ulimit -c 0`에서의 `(core dumped)`
  - `jstack`의 시스템 콜 추적 · `kill -QUIT` · `jhsdb jstack`의 실패(JDK 21.0.5) · `ptrace_scope` 1에서 `gdb -p` · `strace -p`의 실패와 `TracerPid`
  - gdb가 붙은 대상에 `strace -p`를 해 실패하는 것 · 붙은 gdb와 대상을 시작한 gdb를 `kill -9`로 죽인 뒤의 대상 · `gcore -o` · `objcopy --add-gnu-debuglink`로 떼어 둔 디버그 파일을 gdb가 찾는 것
  - 돌리지 않은 것: `systemd-coredump` · `coredumpctl`(작성 환경에 없다 — core(5)의 설명을 옮겼다), debuginfod 서버에서 받기, 하드웨어 워치포인트의 속도 비교, `ptrace_scope` 0 · 2 · 3, 컨테이너 안에서의 코어와 ptrace
