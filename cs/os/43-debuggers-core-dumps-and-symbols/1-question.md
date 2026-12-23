# os/43-debuggers-core-dumps-and-symbols — 질문

## 질문

1. (왜) 서비스가 새벽에 `Segmentation fault (core dumped)`와 종료 코드 139를 남기고 죽었다. "어느 함수의 몇 번째 줄에서 어떤 값을 들고 죽었나"를 알려면 풀어야 하는 어려움 셋은 무엇인가? ptrace · 브레이크포인트 · 심볼과 디버그 정보 · 코어 덤프는 각각 어느 어려움을 푸는 장치이고, 각각 누가 만드나?
2. (왜) `gdb`로 프로그램을 돌리면 NULL 포인터를 읽는 순간 프로그램이 죽어 사라지지 않고 gdb가 "여기서 SIGSEGV를 받았다"를 보여 준다. ① 추적되는 쪽에 시그널이 전달될 때 무슨 일이 생기기에 이것이 되나? 예외인 시그널은 무엇인가? ② 매뉴얼이 말하는 tracee의 단위는 프로세스인가 스레드인가? ③ tracee가 돌고 있는 중에 tracer가 `PTRACE_PEEKTEXT`를 부르면 어떻게 되나? ④ 이미 gdb가 붙은 대상에 `strace -p`를 하면 어떻게 되고, 누가 붙어 있는지는 어디서 보나? ⑤ 이미 돌던 프로세스에 `gdb -p`로 붙어 프롬프트에 세워 둔 gdb가 죽으면 대상은 어떻게 되나? 그 gdb가 대상을 직접 시작했다면 무엇이 달라지나?
3. (예측) 아래는 자식을 추적하며 한 주소에 브레이크포인트를 거는 tracer의 일부다. 대상 프로그램의 `add_score` 함수는 주소 `0x401865`에서 시작하고, 그 자리의 기계어는 `f3 0f 1e fa`(4바이트 명령 하나) 다음에 `01 3d c1 a2 0a 00`이 온다. 대상은 `add_score(10)`, `add_score(20)`, `add_score(30)`을 차례로 부른 뒤 끝난다. `address`는 `0x401865`이고 CPU는 x86-64(리틀 엔디언)다.

   ```c
   long original = ptrace(PTRACE_PEEKTEXT, child, (void *)address, 0);
   long patched  = (original & ~0xffL) | 0xcc;
   printf("word: %016lx -> %016lx\n", original, patched);
   ptrace(PTRACE_POKETEXT, child, (void *)address, (void *)patched);

   for (;;) {
       ptrace(PTRACE_CONT, child, 0, 0);
       waitpid(child, &status, 0);
       if (WIFEXITED(status)) break;
       ptrace(PTRACE_GETREGS, child, 0, &regs);
       printf("stop: signal %d  rip=%#llx  rdi=%lld\n", WSTOPSIG(status), regs.rip, regs.rdi);
       ptrace(PTRACE_POKETEXT, child, (void *)address, (void *)original);
       regs.rip = address;
       ptrace(PTRACE_SETREGS, child, 0, &regs);
       ptrace(PTRACE_SINGLESTEP, child, 0, 0);
       waitpid(child, &status, 0);
       ptrace(PTRACE_GETREGS, child, 0, &regs);
       printf("  after single step: rip=%#llx\n", regs.rip);
       ptrace(PTRACE_POKETEXT, child, (void *)address, (void *)patched);
   }
   ```

   ① `word:` 줄에 찍히는 두 값은 어느 자리의 한 바이트가 무엇에서 무엇으로 달라지나? ② `stop:` 줄은 몇 번 찍히고, 시그널 번호 · `rip` · `rdi`는 각각 무엇인가? `rip`가 `0x401865`가 아닌 까닭은? ③ `after single step`의 `rip`는 얼마인가? ④ 루프 끝의 `PTRACE_POKETEXT` 한 줄을 지우면 출력이 어떻게 달라지나?
4. (경계) 소프트웨어 브레이크포인트에 대해 답하라. ① 멈춘 뒤 원래 바이트를 되돌리지 않고 그대로 계속 돌리면 대상은 무엇을 실행하게 되나? ② 브레이크포인트로 쓰는 명령이 그 명령 집합에서 가장 짧아야 하는 까닭은 무엇인가? ③ 이 방식을 쓸 수 없거나 대상의 동작을 바꿀 수 있는 경우를 하나씩 들어라. ④ "변수 `total`이 바뀌는 순간 멈춰라"를 CPU의 디버그 레지스터 없이 구현하면 디버거는 무엇을 반복해야 하고, 그 값은 얼마나 드나? x86에서 디버그 레지스터로 하면 무엇이 좋아지고 무엇이 모자라나?
5. (예측) `crash.c`를 `gcc -g -O0 -o crash crash.c`로 빌드했다. 아래는 그 파일의 절 가운데 일부다(이름 · 종류 · 크기 · 플래그. `A`는 실행 때 메모리에 올라가는 절이다).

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

   이 파일에서 `strip -g`로 한 벌(`crash.nodebug`), `strip`으로 한 벌(`crash.stripped`)을 만든다. ① 두 파일에서 각각 어느 절이 사라지나? ② 프로그램 안의 `static` 함수 `handle`을 `nm`으로 찾으면 원본과 두 파일에서 각각 어떻게 나오나? `nm -D`가 보여 주는 심볼의 수는 달라지나? ③ 세 파일의 build ID는 같은가 다른가? ④ `-g`를 넣어 빌드한 프로그램은 넣지 않은 것보다 실행 때 메모리를 더 쓰나? 표의 어느 열로 답할 수 있나?
6. (왜) DWARF 디버그 정보에 대해 답하라. ① 함수 하나와 그 인자는 어떤 꼴의 항목으로 적히나? ② 주소를 파일과 줄로 바꾸는 줄 번호 표는 개념으로는 명령마다 한 줄인 행렬인데, 파일에는 어떤 꼴로 들어 있고 그렇게 해서 얻는 것과 치르는 것은 무엇인가? ③ 호출 프레임 정보(CFI)는 주소마다 무엇을 적어 두고, 디버거는 그것으로 무엇을 하나? ④ `strip`으로 심볼을 모두 뗀 실행 파일로 코어를 열어도 스택의 프레임 수와 주소는 나온다. 어느 절이 남아 있기 때문이고, 그 절은 왜 떼어지지 않나?
7. (예측) 심볼을 모두 뗀 실행 파일 `crash.stripped`가 SIGSEGV로 죽어 커널이 코어를 썼다. 죽은 자리는 libc의 `strlen` 안이고, 그 위로 프로그램의 함수 셋(`memo_length` ← `handle` ← `main`)이 있다. 아래는 그 코어의 세그먼트 표(`readelf -l`)에서 뽑은 줄이다. `FileSiz`는 코어 파일 안에 들어 있는 크기, `MemSiz`는 프로세스에서의 크기다.

   ```text
   Type   VirtAddr            FileSiz   MemSiz    Flg
   NOTE   0x0000000000000000  0x0015e4  0x000000
   LOAD   0x00005b822eb4f000  0x000000  0x001000  R E    (실행 파일의 코드)
   LOAD   0x00005b82373a4000  0x021000  0x021000  RW     (힙)
   LOAD   0x00007b77e8628000  0x000000  0x188000  R E    (libc 의 코드)
   LOAD   0x00007ffc6facf000  0x021000  0x021000  RW     (스택)
   ```

   ① 코드 영역의 `FileSiz`가 0인 까닭은 무엇이고, 그래서 이 코어를 읽으려면 무엇이 함께 있어야 하나? ② 같은 코어를 `crash.stripped` · `strip -g`만 한 `crash.nodebug` · 떼지 않은 원본과 각각 짝지어 `gdb`의 `bt`를 보면, 프로그램의 세 프레임은 각각 어떻게 찍히나? 셋에서 같은 것은 무엇인가? ③ 프로그램이 `malloc`한 버퍼에 넣어 둔 문자열은 이 코어에서 읽히나? ④ `/proc/self/coredump_filter`에 `0x3f`를 쓰고 같은 프로그램을 죽이면 코어의 크기는 어떻게 되나?
8. (장애 진단) 릴리스 빌드(`strip`으로 심볼을 뗀 것)로 배포한 서비스가 운영 서버에서 139로 죽었다. 셸에는 `Segmentation fault (core dumped)`가 찍혔다. 서버의 설정은 아래와 같다.

   ```text
   $ cat /proc/sys/kernel/core_pattern
   |/usr/lib/systemd/systemd-coredump %P %u %g %s %t %c %e
   $ ulimit -c
   0
   $ ls /srv/app/core*
   ls: cannot access '/srv/app/core*': No such file or directory
   ```

   ① 작업 디렉터리에 `core`가 없는 까닭은 무엇이고 코어는 어디서 찾나? 로그인 셸의 `ulimit -c`가 0인데도 코어가 있을 수 있는 까닭은? ② 이 서비스가 컨테이너 안에서 돌았다면 코어를 받는 프로그램은 어디에서 도나? ③ 코어를 꺼내 서버에 있는 실행 파일로 열었더니 프레임이 `?? ()`뿐이다. 함수 이름 · 파일 · 줄을 얻으려면 무엇을 가져와야 하고, 그것이 이 코어와 맞는 것인지는 무엇으로 확인하나? ④ 최신 소스로 다시 빌드한 실행 파일로 열면 어떤 위험이 있나? ⑤ 이 코어를 외부 지원 창구에 첨부하기 전에 따져야 할 것은?
9. (연결) Java 프로세스에 `jstack <pid>`를 돌리면서 `jstack`이 부르는 시스템 콜을 추적했더니 아래와 같았다(PID는 `PID`로 바꿔 적었다). `ptrace` 호출은 한 번도 없었다.

   ```text
   kill(PID, 0)                = 0
   openat(AT_FDCWD, "/proc/PID/cwd/.attach_pidPID", O_RDWR|O_CREAT|O_EXCL, 0666) = 4
   kill(PID, SIGQUIT)          = 0
   connect(4, {sa_family=AF_UNIX, sun_path="/proc/PID/root/tmp/.java_pidPID"}, 110) = 0
   ```

   ① 스레드의 스택을 읽어 글로 쓰는 것은 `jstack` 프로세스인가 대상 JVM인가? 위 네 줄이 각각 그 과정에서 맡는 일을 적어라. ② SIGQUIT은 기본 동작이 "코어를 남기고 종료"인 시그널이다. 그런데 JVM이 죽지 않는 까닭은? ③ 이 덤프에는 `- locked <…>` 같은 줄이 나온다. gdb로 같은 프로세스의 스택을 읽을 때와 견주어 이 길이 주는 것 하나와, 이 길이 쓸모없어지는 경우 하나를 들어라. ④ 같은 문서가 적는 또 하나의 길(Serviceability Agent, `jhsdb`)은 리눅스에서 무엇으로 대상을 읽고, 읽는 동안 대상은 어떤 상태인가?
10. (경계) 서버의 `/proc/sys/kernel/yama/ptrace_scope`가 1이다. 사용자 `app`(일반 사용자, capability 없음)이 아래 네 가지를 시도한다.

    ```text
    (가) gdb ./server                    # gdb 가 server 를 자식으로 시작한다
    (나) gdb -p 4321                     # 4321 은 app 이 다른 터미널에서 띄운 server
    (다) gdb -p 4321                     # 4321 이 미리 prctl(PR_SET_PTRACER, <이 gdb 의 PID>) 를 불러 두었다
    (라) gdb -p 5555                     # 5555 는 app 이 실행한, root 소유의 setuid 프로그램
    ```

    ① 넷은 각각 붙는가 막히는가? 막히는 것은 어느 검사에서 막히나? ② `ptrace_scope` 1이 (가)는 두고 (나)를 막는 것은 어떤 공격을 염두에 둔 것인가? ③ 프로세스의 dumpable 플래그는 코어 덤프와 ptrace 두 곳에서 함께 쓰인다. 두 곳이 같은 플래그를 보는 까닭을 "무엇을 누구에게서 지키나"로 설명하라. ④ 값을 3으로 두면 무엇이 달라지고 되돌릴 수 있나?
