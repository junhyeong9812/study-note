# os/42-ebpf-and-dynamic-tracing — 검증기를 통과한 작은 프로그램을 커널의 훅에 붙이고, 결과는 맵으로 꺼낸다 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.\
[02-system-calls](../02-system-calls/2-summary.md)와 [31-os-observability-tools](../31-os-observability-tools/2-summary.md)는 `strace`가 대상을 멈춰 세우는 비용을 보였고, "가능하면 eBPF 계열로 대신한다"는 한 줄로 끝났다. eBPF가 무엇인지는 두 글 어디에도 정의가 없다.\
여기서는 그 장치를 정의한다. 프로그램이 커널에 들어가는 길(적재 · 검증 · 붙이기), 붙일 자리(kprobe · tracepoint), 결과를 꺼내는 통로(맵 · 링 버퍼), 그리고 `bpftrace` 한 줄을 읽는 법이다.\
[03-interrupts-traps-faults](../03-interrupts-traps-faults/2-summary.md)의 트랩이 kprobe의 바탕이고, [40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md)의 capability가 "누가 붙일 수 있나"를 정한다.\
뒤로는 운영에서 프로파일러를 다루는 [reliability/36-profiling](../../reliability/36-profiling/2-summary.md)과, 커널 안으로 내려간 네트워킹을 다루는 [history/network/06-현대-네트워킹](../../../history/network/06-현대-네트워킹/post.md)으로 이어진다. 이 글은 장치까지만 다룬다. 운영에서 늘 켜 두는 프로파일링의 설계는 범위 밖이다.

운영 서버에서 "어느 프로세스가 지금 파일을 이렇게 많이 여는가"를 알고 싶다. 길은 셋이 있었고 셋 다 아쉽다.

- `/proc`의 카운터를 읽는다. 싸지만 커널이 **미리 세어 둔 것**만 볼 수 있다. "프로세스 이름별 `openat` 횟수"는 거기에 없다.
- `strace`를 붙인다. 원하는 것을 보지만 대상이 시스템 콜마다 멈춘다(31번의 정밀 도구 절).
- 커널 모듈을 써서 올린다. 무엇이든 할 수 있지만 검사가 없다. 모듈의 버그는 커널의 버그다.

쉬운 예: 돌아가는 공장의 생산 라인에 계측기를 다는 일이다.
- 라인에는 계측기를 꽂을 수 있는 **자리**가 있다. 설계 때 만들어 둔 단자도 있고(tracepoint), 아무 배관에나 임시로 뚫는 구멍도 있다(kprobe).
- 계측기는 반입 전에 **심사**를 받는다. 끝없이 돌지 않는가, 허락된 곳만 만지는가. 통과하지 못하면 공장에 들어오지 못한다(검증기).
- 계측기는 라인을 세우지 않는다. 지나가는 것을 세어 **장부**에 적고, 사무실은 그 장부만 읽는다(맵).

똑같은 구조다.\
eBPF는 사용자가 쓴 작은 프로그램을 커널이 **먼저 검증한 뒤** 커널 안의 정해진 자리에서 돌리는 기능이다. 프로그램은 이벤트가 일어난 그 자리에서 돌고, 결과만 사용자 공간으로 나온다.

```text
  사용자 공간                                  커널
  ─────────────────────────────────────────────────────────────────────────────
  C · bpftrace 스크립트
        │ clang / bpftrace
        ▼
  eBPF 바이트코드 ── bpf(BPF_PROG_LOAD) ──▶ [검증기] ──거부──▶ 오류와 검증 로그
                                              │ 통과
                                              ▼
                                           [JIT] 기계어로
                                              │
                       붙이기 ───────────────▶ 훅: kprobe · tracepoint · XDP · LSM …
                                              │ 이벤트마다 프로그램 실행
                                              ▼
  읽기 · 출력 ◀── bpf(BPF_MAP_LOOKUP_ELEM) ── [맵 · 링 버퍼]
```

- *eBPF*: 이름은 extended Berkeley Packet Filter에서 왔지만, 표준 문서는 지금은 무엇의 약어도 아니라고 적는다(RFC 9669 초록). 패킷 필터였던 옛 BPF(cBPF)는 [network/50-network-diagnostics](../../network/50-network-diagnostics/2-summary.md)의 BPF 필터 절이 다뤘다.
  - 흔한 오해: "eBPF는 추적 도구다." 추적은 쓰임 하나다. 같은 장치가 패킷 처리 · 보안 정책 · CPU 스케줄러에도 쓰인다(아래 적용 3).

실무 예:
- 지연이 간헐적으로 튀는데 `strace`를 붙이면 서비스가 더 느려져서 볼 수가 없다.
- 커널을 올린 뒤부터 잘 돌던 추적 스크립트가 "함수를 찾을 수 없다"로 죽는다.
- 컨테이너 안에서 추적 도구를 돌리니 `Operation not permitted`만 나온다.

## 동작·원리

### 프로그램이 커널에서 돌기까지 — 적재 · 검증 · 붙이기

- 시스템 콜은 `bpf(2)` 하나다. 첫 인자 `cmd`로 맵 만들기(`BPF_MAP_CREATE`) · 프로그램 적재(`BPF_PROG_LOAD`) · 맵 읽고 쓰기를 고른다(bpf(2)). 리눅스 3.18에 들어왔다(bpf(2) HISTORY).
- 적재할 때 커널은 프로그램을 **정적으로 분석**한다. 돌려 보는 것이 아니라 명령을 읽어서, 프로그램이 끝나고 실행해도 안전한지를 정한다(bpf(2)). 이 일을 하는 부분이 *검증기(verifier)*다.
- 통과한 프로그램은 JIT 컴파일러가 기계어로 바꾼다. 커널을 `CONFIG_BPF_JIT_ALWAYS_ON`으로 빌드하면 JIT가 늘 켜지고 끌 수 없다(bpf(2) NOTES). 작성 환경의 커널 설정이 그랬다.
- 적재는 프로그램을 커널에 올려놓을 뿐이다. 돌게 하려면 이벤트에 **붙인다**. 붙이는 법은 훅마다 다르다. 추적 계열은 `perf_event_open(2)`으로 만든 이벤트 fd에 `ioctl(event_fd, PERF_EVENT_IOC_SET_BPF, prog_fd)`로 붙일 수 있다(bpf(2), 리눅스 4.1부터).
- `BPF_PROG_LOAD`와 `BPF_MAP_CREATE`는 **fd**를 돌려준다. 프로그램과 맵은 [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md)의 fd처럼 `fork`로 물려주고 `dup`으로 복제할 수 있고, 가리키는 fd가 모두 닫혀야 없어진다(bpf(2) NOTES).
  - 그래서 추적 도구를 Ctrl+C로 끝내면 fd가 닫히면서 프로그램이 내려간다. 따로 치울 것이 남지 않는다.
  - 예외가 있다. 프로그램을 붙인 커널 쪽이 참조를 갖고 있으면 띄운 프로세스가 끝나도 프로그램은 남는다. bpf(2)는 `tc`에 붙인 프로그램을 예로 든다.

### 바이트코드 — 레지스터로 쓰는 작은 명령 집합

- eBPF 프로그램은 실제 CPU의 기계어가 아니라 **가상의 명령 집합**으로 쓴다. 명령 하나는 64비트이고, 64비트 상수를 싣는 명령만 한 칸을 더 써서 128비트다(RFC 9669 3절).
- 레지스터는 R0 ~ R10이다. R1 ~ R5로 함수 인자를 넘기고 R0로 돌려받는다. R6 ~ R9는 호출 뒤에도 값이 남는다. R10은 스택의 프레임 포인터이고 읽기만 된다(커널 문서 verifier · bpf_design_QA).
- 프로그램이 시작할 때 R1에는 **컨텍스트** 포인터가 들어 있다(커널 문서 verifier). 컨텍스트가 무엇인지는 붙는 자리마다 다르다. tracepoint면 그 이벤트의 필드, kprobe면 그 순간의 레지스터다.
- 커널의 아무 함수나 부를 수는 없다. 프로그램 유형마다 허락된 *helper*(와 kfunc)만 부른다(커널 문서 bpf_design_QA).

### 실험: C 한 조각을 바이트코드로

`openat` 시스템 콜이 들어올 때마다 해시 맵 `counts`에서 키 `0`의 값을 1 올리는 프로그램을 clang으로 컴파일하고 기계어 대신 바이트코드를 뽑았다. 커널에 싣지는 않았다(아래 권한 절).

```c
SEC("tracepoint/syscalls/sys_enter_openat")
int count_openat(void *ctx) {
    __u32 key = 0;
    __u64 *value = bpf_map_lookup_elem(&counts, &key);
    if (value)
        __sync_fetch_and_add(value, 1);
    return 0;
}
```

(실험, 리눅스 7.0 · Ubuntu clang 18.1.3 · `clang -O2 -g -target bpf -c` 뒤 `llvm-objdump-18 -d --no-show-raw-insn`, 2026-12-24)

```text
0000000000000000 <count_openat>:
       0:	r1 = 0x0
       1:	*(u32 *)(r10 - 0x4) = r1
       2:	r2 = r10
       3:	r2 += -0x4
       4:	r1 = 0x0 ll
       6:	call 0x1
       7:	if r0 == 0x0 goto +0x2 <LBB0_2>
       8:	r1 = 0x1
       9:	lock *(u64 *)(r0 + 0x0) += r1

0000000000000050 <LBB0_2>:
      10:	r0 = 0x0
      11:	exit
```

- 0 ~ 3번: 키 `0`을 스택(`r10 - 4`)에 쓰고 그 주소를 둘째 인자 R2에 넣는다.
- 4번: 첫째 인자 R1에 맵을 넣는다. 지금은 `0x0`이고, 적재할 때 로더가 진짜 맵으로 바꿔 넣는다. 64비트 상수라 두 칸(4 · 5번)을 쓴다. 그래서 다음 명령의 번호가 6이다.
- 6번: `call 0x1`은 1번 helper(`bpf_map_lookup_elem`)를 부른다. 결과가 R0에 온다.
- 7번: **R0가 0인지 본다.** 0이면 쓰기를 건너뛴다. C 소스의 `if (value)`다. 해시 맵에서 이 한 줄을 빼면 검증기가 거부한다(다음 절).
- 9번: 맵의 값에 1을 더한다. `lock`이 붙은 원자적 연산이라 여러 CPU가 동시에 더해도 값이 깨지지 않는다(RFC 9669 5.3 Atomic operations).
- 오브젝트 파일은 `ELF 64-bit LSB relocatable, eBPF`로 나왔다. 섹션 이름(`tracepoint/syscalls/sys_enter_openat`)이 "어디에 붙일 프로그램인가"를 로더에게 알린다(커널 문서 libbpf program_types).

### 검증기 — 돌리기 전에 갈 수 있는 길을 모두 따라가 본다

검증기는 두 단계로 본다(커널 문서 verifier).

```text
  1단계: 제어 흐름 그래프 검사             2단계: 첫 명령부터 가능한 경로를 모두 따라간다
    · 프로그램 밖으로 뛰는 분기                · 명령마다 레지스터와 스택의 "상태"를 흉내 낸다
    · 실행될 길이 없는 명령                    R1 = 컨텍스트 포인터, R2 = 아직 쓴 적 없음 …
        → 거부                               · 상태에 맞지 않는 명령을 만나면 → 거부
```

- 검증기가 추적하는 것은 값 자체가 아니라 **값의 종류와 범위**다. 레지스터마다 "쓴 적 없음 · 그냥 숫자 · 무엇을 가리키는 포인터"를 기억한다(커널 문서 verifier "Register value tracking").
- 거부되는 것들(커널 문서 verifier)
  - 쓴 적 없는 레지스터를 읽는다. 스택도 먼저 쓴 자리만 읽을 수 있다. 다만 스택 쪽은 `CAP_PERFMON`이 있는 적재에서는 풀린다(커널 소스 v7.0 include/linux/bpf_verifier.h `allow_uninit_stack`).
  - 포인터가 아닌 값으로 메모리를 읽거나 쓴다. 메모리 접근은 컨텍스트 · 맵 · 스택을 가리키는 포인터로만 하고, 범위와 정렬을 검사받는다.
  - 스택의 범위 밖을 건드린다. 스택은 512바이트다(`MAX_BPF_STACK`, 커널 소스 include/linux/filter.h).
  - 유형에 허락되지 않은 함수를 부르거나, 인자의 종류가 helper의 선언과 다르다.
- **널 검사를 강제한다.** 맵 조회의 결과는 "맵 값의 포인터이거나 NULL"이라는 종류다. 프로그램이 NULL이 아님을 확인한 분기 안에서만 진짜 포인터로 바뀐다(커널 문서 verifier, `PTR_TO_MAP_VALUE_OR_NULL`). 위 실험의 7번 명령이 그 확인이다.
  - 예외가 있다. 배열 맵을 **범위 안의 상수 키**로 찾으면 검증기가 값이 있음을 스스로 알 수 있으므로 확인을 요구하지 않는다(`CAP_BPF`가 있는 적재, 리눅스 6.14부터 — 커널 소스 verifier.c `can_elide_value_nullness` · `get_constant_map_key`). 해시 맵에는 이 예외가 없다.
- **끝나는지를 본다.** 검증기는 경로를 따라가며 본 명령을 세고, 100만 개를 넘기면 프로그램이 너무 크다며 거부한다(`BPF_COMPLEXITY_LIMIT_INSNS`, 커널 소스 include/linux/bpf.h · kernel/bpf/verifier.c).
  - 뒤로 뛰는 분기(반복문)는 `CAP_BPF`가 없는 적재에서는 1단계에서 거부된다. 있으면 받아들이되 2단계에서 반복을 실제로 따라가 끝나는지를 확인한다(커널 소스 verifier.c `push_insn`).
  - 경로가 갈라질 때마다 끝까지 따라가면 수가 폭발한다. 그래서 이미 안전하다고 확인한 상태에 포함되는 상태를 다시 만나면 그 가지는 건너뛴다(커널 문서 verifier "Pruning").
- 검증기가 보장하는 것은 **커널이 다치지 않는다**는 것이다. 프로그램의 계산이 맞는지는 보지 않는다. 틀린 키로 세는 프로그램도 통과한다.
  - 흔한 오해: "검증을 통과했으니 운영에 부담이 없다." 검증기는 프로그램 한 번의 실행이 끝난다는 것만 본다. 초당 수십만 번 불리는 자리에 붙였을 때의 총 비용은 보지 않는다(장애 5).

### 실험: 붙이기 전에 거부되는 필터

작성 환경에서는 일반 사용자가 eBPF 프로그램을 실을 수 없다(아래 권한 절). 그래서 일반 사용자에게도 열려 있는 **옛 BPF(cBPF) 소켓 필터**로 "커널이 붙이기 전에 검사한다"를 보았다. 커널은 cBPF 프로그램을 eBPF 명령으로 바꿔서 돌린다(커널 문서 bpf_design_QA).\
유닉스 도메인 데이터그램 소켓 한 쌍을 만들고, 받는 쪽에 `SO_ATTACH_FILTER`로 필터 다섯을 차례로 붙여 보았다.

```c
struct sock_filter jump_out[] = {            /* 1. 프로그램 밖으로 뛴다 */
    BPF_STMT(BPF_LD | BPF_B | BPF_ABS, 0),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, 'A', 5, 0),
    BPF_STMT(BPF_RET | BPF_K, 0),
};
struct sock_filter read_before_write[] = {   /* 3. 쓴 적 없는 메모리 칸 M[3]을 읽는다 */
    BPF_STMT(BPF_LD | BPF_MEM, 3),
    BPF_STMT(BPF_RET | BPF_A, 0),
};
struct sock_filter only_a[] = {              /* 5. 첫 바이트가 'A'인 데이터그램만 통과 */
    BPF_STMT(BPF_LD | BPF_B | BPF_ABS, 0),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, 'A', 0, 1),
    BPF_STMT(BPF_RET | BPF_K, 0xffff),
    BPF_STMT(BPF_RET | BPF_K, 0),
};
```

(실험, 리눅스 7.0 · gcc 13.3 · 일반 사용자, 2026-12-24 — 2번은 `ret`로 끝나지 않는 프로그램, 4번은 상수 0으로 나누는 프로그램)

```text
jump past the end                  -> Invalid argument
last insn is not ret               -> Invalid argument
load M[3] before any store         -> Invalid argument
divide by constant 0               -> Invalid argument
pass only first byte 'A'           -> attached
send Apple    -> 5
send Banana   -> 6
send Avocado  -> 7
send Cherry   -> 6
recv -> Apple
recv -> Avocado
recv -> Resource temporarily unavailable
```

- 앞의 넷은 한 번도 돌지 않고 `EINVAL`로 거부됐다. 커널은 cBPF 필터가 범위 밖으로 뛰지 않는지, `ret`로 끝나는지, 상수 0으로 나누지 않는지, 쓰지 않은 메모리 칸을 읽지 않는지를 붙이기 전에 검사한다(커널 소스 net/core/filter.c `bpf_check_classic` · `check_load_and_stores`).
- cBPF의 분기는 앞으로만 간다(같은 소스의 주석 "All jumps are forward as they are not signed"). 뒤로 뛸 수 없으니 반복이 없고, 프로그램은 길이만큼만 돈다. eBPF 검증기의 "끝나는가"를 가장 단순하게 푼 꼴이다.
- 다섯째 필터가 붙은 뒤 보낸 넷 가운데 **둘만** 받았다. 보내는 쪽의 `send`는 넷 다 성공했다. 걸러진 데이터그램은 커널 안에서 버려졌다.
- eBPF는 이 틀을 넓힌 것이다. 붙일 자리가 소켓에서 커널 곳곳으로, 할 수 있는 일이 "통과 · 버림"에서 helper 호출과 맵 접근으로 늘었다(bpf(2)). 일이 늘어난 만큼 검사도 위 절처럼 무거워졌다.

### 훅 — kprobe와 tracepoint

프로그램을 붙이는 자리를 *훅(hook)*이라 한다. 추적에 쓰는 훅은 크게 둘이다.

```text
  kprobe (동적)                                tracepoint (정적)
  커널 함수 vfs_read:                          커널 소스에 미리 써 둔 줄
     push %rbp        붙이면      int3  ◀─ 트랩     trace_sched_switch(prev, next);
     mov  %rsp,%rbp   ──────▶    mov  %rsp,%rbp       · 꺼져 있으면: 조건 분기 하나
     ...                         ...                  · 켜져 있으면: 붙인 함수를 부른다
```

- *kprobe*: 돌고 있는 커널의 거의 아무 명령에나 끼어드는 장치다. 붙이면 커널이 그 자리의 명령을 복사해 두고 첫 바이트를 **브레이크포인트 명령**(x86이면 `int3`)으로 바꾼다. CPU가 그 자리에 오면 트랩이 걸리고, 레지스터가 저장된 뒤 붙인 핸들러가 돈다. 그다음 복사해 둔 원래 명령을 실행하고 이어서 간다(커널 문서 kprobes "How Does a Kprobe Work?"). 03번에서 본 트랩 그대로다.
  - 트랩은 기본 방식이다. 그림도 그것만 그렸다. 커널은 조건이 맞으면 브레이크포인트를 점프 명령으로 바꿔 비용을 줄이고(커널 문서 kprobes "How Does Jump Optimization Work?"), x86에서 함수 맨 앞의 ftrace 자리에 붙인 kprobe는 처음부터 ftrace를 거쳐 핸들러를 부른다(커널 소스 kernel/kprobes.c `check_ftrace_location` · arch/x86/kernel/kprobes/ftrace.c). 작성 환경의 커널은 둘 다 켜고 빌드돼 있었다(`CONFIG_OPTPROBES` · `CONFIG_KPROBES_ON_FTRACE`).
  - *kretprobe*: 함수가 **돌아올 때** 도는 probe다. 함수 진입에 kprobe를 두고, 거기서 스택의 돌아갈 주소를 저장한 뒤 "트램펄린"의 주소로 바꿔 놓는다. 함수가 `ret`를 하면 트램펄린으로 가고 거기서 핸들러가 돈다(커널 문서 kprobes "How Does a Return Probe Work?").
  - 붙일 수 없는 곳이 있다. kprobe 자신을 구현하는 코드처럼 트랩이 겹치면 안 되는 함수는 금지 목록에 있고, 커널이 등록을 거절한다(커널 문서 kprobes "Blacklist").
  - **인라인된 함수**는 호출한 쪽에 녹아 있어서 함수의 주소에 붙여도 그 사본들에서는 걸리지 않는다. 컴파일러는 요청 없이도 인라인한다(커널 문서 kprobes "Kprobes Features and Limitations").
- *tracepoint*: 커널 개발자가 소스의 의미 있는 자리에 미리 넣어 둔 훅이다. 꺼져 있을 때의 비용은 조건 분기 하나와 약간의 코드 크기이고, 켜면 붙인 함수가 그 자리에서 불린다(커널 문서 tracepoints "Purpose of tracepoints"). 이벤트마다 넘겨주는 필드가 정해져 있다.
- 둘의 맞바꿈

| | kprobe · kretprobe | tracepoint |
|---|---|---|
| 붙일 수 있는 곳 | 거의 모든 커널 함수(금지 목록 · 인라인 제외) | 개발자가 넣어 둔 자리뿐 |
| 받는 것 | 그 순간의 레지스터(함수 인자를 직접 꺼낸다) | 이름 붙은 필드 |
| 커널이 바뀌면 | 함수 이름 · 인자가 바뀌면 깨진다 | 대체로 덜 깨진다 |

- "덜 깨진다"이지 "안 깨진다"가 아니다. bpftrace 문서는 tracepoint가 kprobe보다 안정된 인터페이스라고 적지만(bpftrace 매뉴얼 Probes), 커널 문서는 **둘 다 안정 ABI가 아니다**라고 못 박는다. tracepoint도 커널 내부 구현에 딸려 있어 바뀔 수 있다(커널 문서 bpf_design_QA).
- 그 밖의 훅
  - *fentry · fexit*: 함수의 진입 · 반환에 붙는 새 방식이다. BPF 트램펄린을 써서 커널 코드가 프로그램을 거의 비용 없이 부르고, 타입 정보(BTF, 아래)로 인자의 타입을 안다(bpftrace 매뉴얼 kfunc). bpftrace 0.20은 `kfunc` · `kretfunc`라는 이름도 함께 쓴다.
  - *uprobe · USDT*: 커널이 아니라 사용자 프로그램의 함수와, 프로그램이 스스로 넣어 둔 정적 지점에 붙는다(bpftrace 매뉴얼 Probes). 이 글에서는 이름만 든다.
  - 일정 간격의 타이머(`profile` · `interval`)에도 붙는다. CPU 프로파일링이 이 길이다.

### 맵과 링 버퍼 — 커널 안에서 모으고 밖에서 읽는다

- *맵(map)*: 커널 안에 사는 키-값 저장소다. eBPF 프로그램끼리, 그리고 프로그램과 사용자 공간이 데이터를 주고받는 통로다(bpf(2)). 프로그램은 helper로, 사용자 공간은 `bpf(2)`와 fd로 같은 맵에 닿는다.
- 키와 값은 커널이 보기에 **바이트 덩어리**다. 만들 때 키 크기 · 값 크기 · 최대 개수(`max_entries`)를 정한다(bpf(2)).
- 종류(커널 문서 map_hash · map_array)
  - 해시(`BPF_MAP_TYPE_HASH`)와 배열(`BPF_MAP_TYPE_ARRAY`)이 기본이다.
  - per-CPU 변형은 키 하나에 CPU마다 값 칸을 따로 둔다. 여러 CPU가 같은 카운터를 다투지 않는다.
  - LRU 해시는 가득 차면 오래 안 쓴 항목을 내보낸다.
- 해시 맵은 `max_entries`까지만 담는다. 가득 찬 맵에 새 키를 넣으면 `E2BIG`으로 실패한다(bpf(2) `BPF_MAP_UPDATE_ELEM`). 맵이 커널 메모리를 끝없이 먹지 못하게 한 것이고, 대가는 **넘친 키가 조용히 빠지는 것**이다(장애 3).
- 맵이 있어서 **커널 안 집계**가 된다. 이벤트 100만 건을 사용자 공간으로 하나씩 올리는 대신, 프로그램이 커널 안에서 `counts[프로세스 이름] += 1`을 하고 사용자 공간은 끝에 표 하나만 읽는다. `strace`와 갈리는 지점이 여기다.

```text
  이벤트마다 올리기                            커널 안에서 집계
  이벤트 ─▶ 복사 ─▶ 사용자 공간이 센다           이벤트 ─▶ 맵[키] += 1
  (이벤트 수만큼 복사와 깨우기)                 사용자 공간은 가끔 맵만 읽는다
```

- 이벤트를 하나하나 봐야 할 때는 *링 버퍼*를 쓴다. 옛 방식인 perf 버퍼는 CPU마다 버퍼가 따로다. 그래서 메모리를 CPU 수만큼 쓰고, 서로 다른 CPU에서 난 이벤트(`fork` · `exec` · `exit`)의 차례가 섞인다. BPF 링 버퍼(`BPF_MAP_TYPE_RINGBUF`)는 버퍼 하나를 모든 CPU가 함께 써서 둘을 푼다(커널 문서 ringbuf "Motivation"). 리눅스 5.8에 들어왔다(커널 소스 태그 v5.7에는 문서가 없고 v5.8에 있다).
- 어느 쪽이든 버퍼는 크기가 정해져 있다. 읽는 쪽이 느려 자리가 없으면 `bpf_ringbuf_reserve()`가 자리를 잡지 못하고 NULL을 돌려준다(bpf-helpers(7)). 그 이벤트는 기록되지 않는다. 커널은 추적 때문에 멈추지 않고 **이벤트를 버리는 쪽**을 고른다. 리눅스 6.19부터는 새 이벤트 대신 오래된 이벤트를 덮어쓰는 모드(`BPF_F_RB_OVERWRITE`)를 고를 수도 있다(커널 소스 uapi/linux/bpf.h). 어느 모드든 이벤트는 사라진다.

### helper와 BTF — 프로그램이 커널에서 할 수 있는 일

- 프로그램이 커널에 시키는 일은 helper(와 kfunc) 호출로 한다. 맵 조회 · 현재 시각(`bpf_ktime_get_ns`) · 현재 PID(`bpf_get_current_pid_tgid`) 같은 것들이다(bpf-helpers(7)).
- 커널 메모리를 직접 따라가 읽고 싶을 때는 `bpf_probe_read_kernel()`을 쓴다. 주소가 틀려도 커널이 죽지 않고 오류를 돌려준다(bpf-helpers(7) "Safely attempt to read"). 추적 프로그램은 이 길로 임의의 커널 메모리를 **읽을** 수 있다. 임의의 커널 메모리에 **쓰는** 길은 없다(커널 문서 bpf_design_QA).
- 문제는 구조체의 모양이다. `task_struct`의 어느 필드가 몇 번째 바이트에 있는지는 커널 버전과 빌드 설정마다 다르다. 한 커널에서 컴파일한 프로그램을 다른 커널에 실으면 엉뚱한 자리를 읽는다.
- *BTF(BPF Type Format)*: 타입 정보를 담는 형식이다(커널 문서 btf). 돌고 있는 커널은 자기 타입 정보를 `/sys/kernel/btf/vmlinux`로 내놓는다. 로더(libbpf)는 프로그램이 쓰는 필드를 이 정보와 맞춰 보고 오프셋을 **실을 때 고쳐 넣는다**. 한 번 컴파일해 여러 커널에서 돌리는 이 방식을 CO-RE(Compile Once – Run Everywhere)라 한다(커널 문서 libbpf_overview).

(실험, 리눅스 7.0 · bpftool v7.7.0 · 일반 사용자, 2026-12-24 — `bpftool btf dump file /sys/kernel/btf/vmlinux format c`의 출력에서 한 구조체)

```c
struct trace_event_raw_sys_enter {
	struct trace_entry ent;
	long int id;
	long unsigned int args[6];
	char __data[0];
};
```

- 시스템 콜 진입 tracepoint가 프로그램에 넘기는 것이 이 구조체다. 시스템 콜 번호 `id`와 인자 여섯 개다. 02번에서 본 "번호 하나와 인자 여섯"과 같은 꼴이다.
- 이 파일은 일반 사용자도 읽을 수 있었다(권한 `-r--r--r--`, 약 7.1MB). 타입 정보는 읽을 수 있어도 프로그램을 싣는 것은 다른 문제다.

### 권한 — 누가 붙일 수 있나

커널 안에서 코드를 돌리고 커널 메모리를 읽는 기능이므로 문이 여러 겹이다.

- `kernel.unprivileged_bpf_disabled`: 0이면 권한 없는 `bpf()` 호출을 허용한다. 1이면 막고 재부팅 전에는 되돌릴 수 없다. 2면 막되 관리자가 되돌릴 수 있다. 커널을 `BPF_UNPRIV_DEFAULT_OFF`로 빌드하면 기본이 2다(커널 문서 sysctl/kernel). 작성 환경은 2였다.
- capability(40번에서 정의했다): `CAP_BPF`는 특권 BPF 연산을, `CAP_PERFMON`은 성능 관측 계열을 연다. 둘 다 리눅스 5.8에서 `CAP_SYS_ADMIN`에서 갈라져 나왔다(capabilities(7)).
  - 추적 계열 프로그램(kprobe · tracepoint · perf_event · tracing · LSM)을 실으려면 `CAP_PERFMON`이, 네트워크 계열(XDP · tc 등)은 `CAP_NET_ADMIN`이 더 있어야 한다(커널 소스 kernel/bpf/syscall.c `is_perfmon_prog_type` · `is_net_admin_prog_type`).
- `kernel.perf_event_paranoid`: `CAP_PERFMON`이 없는 사용자가 perf 이벤트를 어디까지 쓸 수 있나를 정한다(커널 문서 sysctl/kernel). 31번에서 다뤘다.
- 커널 잠금(lockdown)이 켜져 있으면 root여도 BPF와 kprobe가 제한된다(kernel_lockdown(7)). 잠금은 두 단계이고, kprobe와 BPF의 커널 메모리 읽기를 막는 것은 센 쪽인 `confidentiality`다(커널 소스 include/linux/security.h `enum lockdown_reason`). 작성 환경은 `none`(꺼짐)이었다.

(실험, 리눅스 7.0 · gcc 13.3 · bpftrace v0.20.2 · UID 1000, 2026-12-24 — 명령 둘뿐인 프로그램 `r0 = 0; exit`을 `BPF_PROG_LOAD`로 싣기, 이어서 bpftrace 실행)

```text
uid=1000 bpf(BPF_PROG_LOAD) -> -1 (Operation not permitted)
$ bpftrace -e 'BEGIN { printf("hi\n"); exit(); }'
ERROR: bpftrace currently only supports running as the root user.
```

- 검증기에 가기도 전에 `EPERM`이다. 프로그램이 안전한지와 **실을 자격이 있는지**는 따로 본다.
- 같은 사용자가 앞 실험의 cBPF 소켓 필터는 붙일 수 있었다. 그 필터가 하는 일은 자기 소켓으로 들어오는 데이터를 거르는 것뿐이다.

## 쓰이는 자료구조·알고리즘

- **해시 테이블 · 배열**: 맵의 기본 두 종류다. 커널 안 집계는 "키로 찾아 값을 올린다"의 반복이다 → [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **링 버퍼**: 이벤트를 차례대로 넘기는 통로다. 쓰는 쪽이 여럿(CPU들)이고 읽는 쪽이 하나다. 가득 차면 쓰기가 실패한다 → [data-structure/25-ring-buffer](../../data-structure/25-ring-buffer/2-summary.md).
- **LRU**: 가득 찬 맵에서 내보낼 항목을 고른다 → [data-structure/10-lru-cache](../../data-structure/10-lru-cache/2-summary.md).
- **그래프의 깊이 우선 탐색**: 검증기의 1단계가 프로그램을 제어 흐름 그래프로 보고 뒤로 가는 간선과 시작점에서 갈 수 없는 정점을 찾는다 → [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md).
- **상태 공간 탐색과 가지치기**: 2단계는 "명령 위치 + 레지스터 상태"를 정점으로 하는 탐색이다. 이미 본 상태에 포함되면 건너뛴다.
- **로그 눈금 히스토그램**: bpftrace의 `hist()`는 값을 2의 거듭제곱 구간(`[128, 256)` · `[256, 512)` …)에 넣는다(튜토리얼 Lesson 5). 구간 30개면 1나노초에서 약 1초(2^30나노초)까지 덮는다(직접 계산).

## 적용 — 풀어나가는 법

### 1. bpftrace 한 줄을 읽는다

`bpftrace`는 짧은 스크립트를 eBPF 프로그램으로 바꿔 싣고, 끝날 때 맵을 찍어 주는 도구다(bpftrace 매뉴얼). 한 줄의 꼴은 셋으로 나뉜다.

```text
  probe            /filter/           { action }
  어디에 붙나       어떤 때만           무엇을 하나

  tracepoint:raw_syscalls:sys_enter                 { @[comm] = count(); }
  kretprobe:vfs_read            /@start[tid]/       { @ns[comm] = hist(nsecs - @start[tid]); }
```

아래 출력은 bpftrace 저장소의 한 줄 튜토리얼에서 옮긴 것이다. 작성 환경에서는 root가 없어 **돌리지 않았다**.

```text
# bpftrace -e 'tracepoint:raw_syscalls:sys_enter { @[comm] = count(); }'
Attaching 1 probe...
^C

@[bpftrace]: 6
@[systemd]: 24
@[snmp-pass]: 96
@[sshd]: 125
```

- `tracepoint:raw_syscalls:sys_enter`: 모든 시스템 콜의 진입에 붙는다.
- `@[comm]`: `@`는 맵이다. 대괄호 안이 키이고 `comm`은 지금 프로세스의 이름이다(튜토리얼 Lesson 4).
- `count()`: 불릴 때마다 1을 올린다. 세는 일은 커널 안에서 끝난다.
- Ctrl+C로 끝내면 bpftrace가 맵을 읽어 찍는다. 맵은 끝날 때 자동으로 출력된다(튜토리얼 Lesson 4).

걸린 시간을 재려면 probe 둘을 맵으로 잇는다(튜토리얼 Lesson 7).

```text
kprobe:vfs_read    { @start[tid] = nsecs; }
kretprobe:vfs_read /@start[tid]/ { @ns[comm] = hist(nsecs - @start[tid]); delete(@start[tid]); }
```

- 진입에서 스레드 ID를 키로 시작 시각을 적고, 반환에서 꺼내 뺀다. 한 스레드는 한 번에 시스템 콜 하나만 하고 있으므로 스레드 ID로 짝이 맞는다.
- `/@start[tid]/` 필터가 없으면 시작 시각이 적히지 않은 `read`의 반환을 잡아 "지금 − 0"이라는 엉뚱한 값을 넣는다(튜토리얼 Lesson 7).
  - 시작 시각 없이 반환만 잡히는 틈은 두 probe가 차례로 붙는 사이다. bpftrace 0.20.2는 kretprobe를 먼저, kprobe를 나중에 붙인다(소스 src/bpftrace.cpp `attach_reverse`). 그사이에 들어간 호출은 kretprobe만 걸린다. 둘 다 붙기 전에 들어간 호출은 돌아갈 주소가 바뀌지 않았으므로 반환도 잡히지 않는다(위 kretprobe의 동작).
- `delete`를 빼면 끝난 스레드의 키가 맵에 남는다. 맵에는 키 개수 상한이 있다(bpftrace의 기본 4096, 매뉴얼 `BPFTRACE_MAX_MAP_KEYS`). 맵이 가득 차면 새 키의 갱신은 버려진다(bpftrace 문서 v0.27.1 language "lost map update events (if the map is full)"). 그러면 새로 뜬 스레드는 시작 시각이 적히지 않고, 없는 키는 0으로 읽힌다.

### 2. 어느 훅에 붙일지 고른다

- 먼저 tracepoint를 찾는다. `bpftrace -l 'tracepoint:syscalls:*'`처럼 목록을 보고, `-lv`로 필드를 본다(튜토리얼 Lesson 1 · 3). 원하는 자리가 있으면 그것을 쓴다.
- 없으면 함수에 붙는다. 커널에 BTF가 있으면 fentry · fexit, 없으면 kprobe · kretprobe다.
- 함수에 붙였는데 한 건도 안 나오면 인라인을 의심한다. 그 함수를 부르는 쪽이나 불리는 쪽의 인라인되지 않은 함수로 옮긴다.
- 스크립트를 오래 쓸 것이면 함수 이름에 기대는 줄마다 "어느 커널에서 확인했나"를 적어 둔다.

### 3. 관측 밖의 쓰임 — 같은 장치, 다른 훅

훅이 바뀌면 프로그램의 **반환값이 뜻을 갖는다**. 추적 프로그램은 대개 보기만 하지만 아래 자리의 프로그램은 커널의 결정을 바꾼다.

| 훅 | 프로그램이 정하는 것 | 근거 |
|---|---|---|
| XDP | 네트워크 드라이버가 패킷을 받은 직후, 소켓 버퍼를 만들기 전에 버릴지(`XDP_DROP`) · 올릴지(`XDP_PASS`) · 되돌려 보낼지(`XDP_TX`) · 다른 곳으로 넘길지(`XDP_REDIRECT`) | 커널 소스 uapi/linux/bpf.h `enum xdp_action` · Cilium 문서 BPF and XDP Reference Guide |
| tc | 소켓 버퍼가 만들어진 뒤의 패킷을 통과시킬지 버릴지 | Cilium 문서 같은 곳 |
| LSM | 보안 훅에서 이 동작을 허락할지(리눅스 5.7부터) | 커널 문서 prog_lsm |
| sched_ext | 다음에 어느 태스크를 어느 CPU에서 돌릴지(리눅스 6.12부터) | 커널 문서 sched-ext |

- XDP가 빠른 까닭은 자리다. 패킷마다 소켓 버퍼를 할당하고 스택을 태우기 **전에** 버리므로, 버릴 패킷에 드는 일이 가장 적다(Cilium 문서).
- sched_ext는 스케줄러를 BPF 프로그램으로 갈아 끼운다. 그래도 시스템이 서지 않게 하는 장치가 있다. 오류가 나거나 돌 수 있는 태스크가 오래 못 돌면 커널이 BPF 스케줄러를 내리고 태스크를 기본 스케줄러로 되돌린다. 스케줄러를 실은 프로그램이 끝나도 같다(커널 문서 sched-ext). 기본 스케줄러는 [08-cpu-scheduling](../08-cpu-scheduling/2-summary.md)에서 다뤘다.
- 40번의 seccomp 필터는 이 표에 없다. seccomp 필터는 cBPF로 쓰고, cBPF 검사 뒤에 seccomp만의 검사를 한 번 더 받는다(커널 문서 verifier · networking/filter의 SECCOMP 예).
- 세 쓰임 모두 "커널을 다시 빌드하거나 모듈을 올리지 않고 커널의 동작을 바꾼다"는 점이 같다. 작성 환경에서는 어느 것도 돌리지 않았다.

### 4. 붙이기 전에 환경을 확인한다

root 없이도 "이 커널에서 무엇이 되나"는 볼 수 있다.

(실험, 리눅스 7.0 · bpftool v7.7.0 · 일반 사용자, 2026-12-24 — `bpftool feature probe unprivileged`의 앞부분에서 발췌)

```text
bpf() syscall restricted to privileged users (admin can change)
JIT compiler is enabled
CONFIG_BPF_SYSCALL is set to y
CONFIG_BPF_JIT_ALWAYS_ON is set to y
CONFIG_DEBUG_INFO_BTF is set to y
CONFIG_BPF_EVENTS is set to y
CONFIG_KPROBE_EVENTS is set to y
CONFIG_UPROBE_EVENTS is set to y
```

- 첫 줄이 `unprivileged_bpf_disabled=2`를 말로 푼 것이다.
- `CONFIG_DEBUG_INFO_BTF`가 `y`면 `/sys/kernel/btf/vmlinux`가 있고 CO-RE 도구와 fentry를 쓸 수 있다.
- 컨테이너 안이라면 이 설정들은 **호스트 커널의 것**이다. 컨테이너는 커널을 함께 쓴다([28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md)). 안에서 붙인 kprobe는 호스트의 모든 프로세스에 걸린다.

## 장애 시나리오와 대처

### 1. 커널을 올린 뒤 추적 스크립트가 붙지 않는다

- **현상**: 잘 쓰던 스크립트가 커널 업데이트 뒤에 시작하자마자 실패하거나, 붙기는 하는데 한 건도 찍지 않는다.
- **보이는 형태**: 함수를 찾지 못한다는 오류. 또는 오류 없이 빈 출력.
- **원인**: kprobe가 붙는 자리는 커널 내부 구현이고 안정 ABI가 아니다(커널 문서 bpf_design_QA). 함수 이름이 바뀌었거나 없어졌으면 붙지 못한다. 새 빌드에서 그 함수가 인라인됐으면 붙어도 걸리지 않는다(커널 문서 kprobes).
- **대처**: 같은 일을 하는 tracepoint가 있는지 먼저 본다. 없으면 `bpftrace -l 'kprobe:*이름*'`으로 새 커널의 함수 이름을 찾는다. 빈 출력이면 인라인을 의심해 부르는 쪽 함수로 옮긴다.

### 2. 검증기가 프로그램을 거부한다

- **현상**: C로 쓴 eBPF 프로그램이 컴파일은 되는데 실을 때 실패한다.
- **보이는 형태**: 적재가 오류로 끝나고 검증 로그에 `R0 invalid mem access …`(종류에 맞지 않는 메모리 접근) · `invalid read from stack …`(쓴 적 없는 스택 읽기 — `CAP_PERFMON`이 없는 적재) · `BPF program is too large. Processed … insn` 같은 줄이 남는다(문구는 커널 소스 kernel/bpf/verifier.c).
- **원인**: 검증기는 "실제로 일어나는가"가 아니라 "일어날 수 **있는** 경로가 있는가"를 본다. 해시 맵 조회 뒤 NULL 검사를 빼면, 실제로는 키가 늘 있더라도 NULL일 수 있는 경로가 있으므로 거부한다. 반복이 길거나 분기가 많으면 따라갈 상태가 100만 명령을 넘는다.
- **대처**: 로그의 명령 번호를 바이트코드(`llvm-objdump -d`)와 맞춰 어느 줄인지 찾는다. 포인터를 쓰기 전에 NULL · 범위 검사를 넣는다. 큰 버퍼는 512바이트 스택이 아니라 맵에 둔다. 반복은 상한이 상수로 보이게 쓴다.

### 3. 이벤트나 키가 조용히 빠진다

- **현상**: 추적 결과의 합이 다른 지표(예: `/proc`의 카운터)보다 적다. 가장 바쁜 순간의 것일수록 빠져 있다.
- **보이는 형태**: 도구가 버려진 이벤트 수를 알리는 줄을 찍거나, 맵에 있어야 할 키가 없다. kretprobe로 잰 호출 수가 kprobe로 센 수보다 적다.
- **원인**: 셋 다 "커널은 추적 때문에 멈추지 않는다"의 결과다.
  - 버퍼: 읽는 쪽이 느리면 버퍼가 차고 새 이벤트는 버려진다.
  - 맵: 키가 `max_entries`에 닿으면 새 키의 갱신이 실패한다.
  - kretprobe: 동시에 진행 중인 호출을 기억할 칸(`maxactive`)이 모자라면 그 호출의 반환은 놓치고 `nmissed`가 오른다(커널 문서 kprobes).
- **대처**: 하나하나 올리지 말고 커널 안에서 집계한다. 꼭 올려야 하면 필터로 줄이고 버퍼를 키운다(bpftrace는 `BPFTRACE_PERF_RB_PAGES`). 키가 끝없이 늘 수 있는 맵(스레드 ID · 주소)은 쓰고 나서 지우거나 상한을 올린다. 결과를 보고할 때 버려진 수를 함께 적는다.

### 4. `Operation not permitted` — 붙일 자격이 없다

- **현상**: 일반 사용자나 컨테이너 안에서 추적 도구가 시작하지 못한다.
- **보이는 형태**: `bpf(BPF_PROG_LOAD)`가 `EPERM`. bpftrace 0.20은 `ERROR: bpftrace currently only supports running as the root user.`(위 실험).
- **원인**: `unprivileged_bpf_disabled`가 1이나 2면 `CAP_BPF` 없는 `bpf()`가 막힌다. 추적 프로그램은 `CAP_PERFMON`도 필요하다. 컨테이너 안의 프로세스는 런타임이 준 capability 묶음에 이 둘이 없으면 UID 0이어도 막힌다. 호스트의 root인데도 안 되면 커널 잠금을 본다.
- **대처**: 어느 문에서 막혔는지 차례로 본다 — sysctl 값, 프로세스의 capability(40번의 `/proc/<pid>/status`), `/sys/kernel/security/lockdown`. 컨테이너에 capability를 주는 것은 호스트 커널 전체를 들여다볼 권한을 주는 일이므로, 추적은 호스트에서 하는 쪽을 먼저 검토한다.

### 5. 뜨거운 경로에 붙여 서비스가 느려진다

- **현상**: 추적을 켠 동안 처리량이 떨어지고 sys CPU가 오른다. 끄면 돌아온다.
- **보이는 형태**: `kprobe:tcp_*`처럼 와일드카드로 수백 개 함수에 한꺼번에 붙였거나, 패킷 · 스케줄링처럼 초당 수십만 번 불리는 자리에 붙였다.
- **원인**: 프로그램 한 번은 짧지만 0은 아니다. 트랩으로 걸리는 kprobe는 걸릴 때마다 트랩 한 번이 들고, 점프로 줄여도 비용이 남는다(커널 문서 kprobes "Probe Overhead"). 검증기는 한 번의 실행이 끝난다는 것만 보장하고 호출 빈도는 모른다. bpftrace 문서도 probe 수 상한(기본 512)을 올리면 큰 오버헤드를 내거나 시스템을 멈추게 할 수 있다고 경고한다(bpftrace 매뉴얼 `BPFTRACE_MAX_PROBES`).
- **대처**: 좁게 붙인다. 와일드카드 대신 함수 하나, 필터로 PID 하나. 먼저 `count()`로 그 자리가 초당 몇 번 불리는지부터 센다. 시간 제한(`interval:s:10 { exit(); }`)을 걸어 붙인 채 잊지 않게 한다.

## 핵심 문장

- eBPF는 사용자가 쓴 작은 프로그램을 커널이 **먼저 검증한 뒤** 커널 안의 훅에서 돌리는 기능이다. 모듈과 다른 점은 싣기 전의 검사다.
- 검증기는 가능한 경로를 모두 따라가며 레지스터의 종류와 범위를 추적한다. 끝나지 않을 수 있거나 허락되지 않은 메모리에 닿을 수 있는 프로그램은 한 번도 돌지 못한다.
- kprobe는 거의 모든 커널 함수에 (기본 방식에서는 트랩으로) 끼어들고, tracepoint는 미리 넣어 둔 자리에서 정해진 필드를 준다. 넓게 붙는 쪽이 커널 변화에 더 잘 깨진다.
- 결과는 맵으로 꺼낸다. 커널 안에서 집계하고 표만 읽는 것이 이벤트마다 대상을 멈추는 `strace`와 갈리는 지점이다.
- 커널은 추적 때문에 멈추지 않는다. 버퍼가 차거나 맵이 차면 이벤트와 키를 버린다. 빠진 수를 확인하지 않은 추적 결과는 하한일 뿐이다.
- 같은 장치에 훅만 바꾸면 패킷을 버리고(XDP) 보안 결정을 내리고(LSM) 스케줄러를 갈아 끼운다(sched_ext). 그만큼 실을 자격은 capability와 sysctl로 좁혀 둔다.

## 관련 주제·근거

- 선행
  - [02-system-calls](../02-system-calls/2-summary.md) — 시스템 콜의 번호와 인자, `strace`가 보는 법 · [03-interrupts-traps-faults](../03-interrupts-traps-faults/2-summary.md) — 트랩(kprobe의 브레이크포인트)
  - [31-os-observability-tools](../31-os-observability-tools/2-summary.md) — `/proc` 카운터와 정밀 도구의 비용, `perf_event_paranoid` · [40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md) — capability · seccomp · LSM의 정의
- 후속 · 연결
  - [reliability/36-profiling](../../reliability/36-profiling/2-summary.md) — 프로파일러 · [network/50-network-diagnostics](../../network/50-network-diagnostics/2-summary.md) — cBPF 소켓 필터와 `tcpdump -d` · [network/25-kernel-network-stack](../../network/25-kernel-network-stack/2-summary.md) — 패킷이 커널을 지나는 길(XDP · tc 훅이 놓이는 곳의 배경)
  - [08-cpu-scheduling](../08-cpu-scheduling/2-summary.md) — sched_ext가 갈아 끼우는 기본 스케줄러 · [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md) — 컨테이너가 커널을 함께 쓴다 · [history/network/06-현대-네트워킹](../../../history/network/06-현대-네트워킹/post.md) — eBPF로 내려간 네트워킹
- 표준 · 매뉴얼
  - RFC 9669 "BPF Instruction Set Architecture (ISA)"(2024-10) — 초록 · 3절 명령 인코딩 <https://www.rfc-editor.org/rfc/rfc9669.txt>
  - bpf(2) — 명령 · 맵 · 적재 · fd의 수명 · `E2BIG` · JIT · HISTORY <https://man7.org/linux/man-pages/man2/bpf.2.html> · bpf-helpers(7) <https://man7.org/linux/man-pages/man7/bpf-helpers.7.html>
  - capabilities(7)(`CAP_BPF` · `CAP_PERFMON`) <https://man7.org/linux/man-pages/man7/capabilities.7.html> · perf_event_open(2)(kprobe · uprobe PMU) · kernel_lockdown(7)
- 커널 문서와 소스(태그 v7.0)
  - Documentation/bpf/verifier.rst · bpf_design_QA.rst · ringbuf.rst · map_hash.rst · map_array.rst · btf.rst · prog_lsm.rst · libbpf/libbpf_overview.rst · libbpf/program_types.rst <https://docs.kernel.org/bpf/>
  - Documentation/trace/kprobes.rst · tracepoints.rst <https://docs.kernel.org/trace/kprobes.html> · Documentation/networking/filter.rst · Documentation/scheduler/sched-ext.rst · Documentation/admin-guide/sysctl/kernel.rst(`unprivileged_bpf_disabled` · `perf_event_paranoid`)
  - kernel/bpf/verifier.c(`push_insn` · `can_elide_value_nullness` · 오류 문구) · kernel/bpf/syscall.c(`is_perfmon_prog_type` · `is_net_admin_prog_type`) · include/linux/bpf.h(`BPF_COMPLEXITY_LIMIT_INSNS`) · include/linux/filter.h(`MAX_BPF_STACK`) · include/uapi/linux/bpf.h(`enum xdp_action`) · net/core/filter.c(`bpf_check_classic`) · include/linux/bpf_verifier.h(`allow_uninit_stack`) · include/linux/security.h(잠금 단계) · kernel/kprobes.c와 arch/x86/kernel/kprobes/ftrace.c(ftrace를 거치는 kprobe) <https://github.com/torvalds/linux/tree/v7.0>
  - 들어온 버전은 태그로 확인했다: sched-ext 문서는 v6.11에 없고 v6.12에 있다. BPF LSM 문서는 v5.6에 없고 v5.7에 있다. ringbuf 문서는 v5.7에 없고 v5.8에 있다. `can_elide_value_nullness`는 v6.13에 없고 v6.14에 있다. `BPF_F_RB_OVERWRITE`는 v6.18에 없고 v6.19에 있다.
- bpftrace(저장소 태그 v0.20.2 — 작성 환경에 깔린 버전. 최신 릴리스는 v0.27.1, 2026-10-24) — man/adoc/bpftrace.adoc(Probes · kfunc · 환경 변수) · docs/tutorial_one_liners.md(Lesson 1 · 3 · 4 · 5 · 7) · src/bpftrace.cpp(붙이는 차례) <https://github.com/bpftrace/bpftrace>. v0.27.1의 문서는 `kfunc` 대신 `fentry`만 쓴다.
- Cilium 문서 "BPF and XDP Reference Guide" 프로그램 유형(XDP · tc) <https://docs.cilium.io/en/latest/reference-guides/bpf/progtypes/> — 저장소의 원문(`Documentation/reference-guides/bpf/progtypes.rst`)으로 읽었다.
- 실험 목록(리눅스 7.0, Ubuntu 24.04, 일반 사용자, sudo 없이, 2026-12-24)
  - eBPF C를 바이트코드로 컴파일하고 역어셈블(clang 18.1.3 · llvm-objdump 18)
  - cBPF 소켓 필터 다섯을 `SO_ATTACH_FILTER`로 붙이기 — 넷은 `EINVAL`, 하나는 붙어서 데이터그램 넷 가운데 둘만 통과(gcc 13.3)
  - 권한 없는 `bpf(BPF_PROG_LOAD)`의 `EPERM`, bpftrace 0.20.2의 root 요구, `bpftool feature probe unprivileged`, BTF에서 구조체 뽑기(bpftool v7.7.0)
  - 돌리지 않은 것: eBPF 프로그램의 적재와 검증기의 거부, kprobe · tracepoint에 붙이기, bpftrace 한 줄(출력은 튜토리얼에서 옮겼다), XDP · LSM · sched_ext, 이벤트 손실과 맵 넘침. 모두 root나 `CAP_BPF`가 있어야 한다.
