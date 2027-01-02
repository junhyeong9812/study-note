# os/42-ebpf-and-dynamic-tracing — 질문

## 질문

1. (왜) 운영 서버에서 "프로세스 이름별 시스템 콜 횟수"를 알고 싶다. ① `/proc`의 카운터 읽기 ② `strace` 붙이기 ③ 커널 모듈을 써서 올리기는 각각 무엇이 아쉬운가? eBPF는 ③처럼 커널 안에서 코드를 돌리는데, 싣는 과정의 어느 단계가 ③과 다른가? 그 단계가 보장하는 것 하나와 보장하지 않는 것 하나를 들어라.
2. (예측) 아래는 `openat` 시스템 콜의 진입마다 해시 맵에서 키 `0`의 값을 1 올리는 C 프로그램을 eBPF 바이트코드로 컴파일해 역어셈블한 것이다. `call 0x1`은 맵에서 키로 값을 찾는 helper의 호출이다.

   ```text
          0:	r1 = 0x0
          1:	*(u32 *)(r10 - 0x4) = r1
          2:	r2 = r10
          3:	r2 += -0x4
          4:	r1 = 0x0 ll
          6:	call 0x1
          7:	if r0 == 0x0 goto +0x2 <LBB0_2>
          8:	r1 = 0x1
          9:	lock *(u64 *)(r0 + 0x0) += r1
   <LBB0_2>:
         10:	r0 = 0x0
         11:	exit
   ```

   ① 4번 다음 명령의 번호가 5가 아니라 6인 까닭은 무엇인가? ② helper에 넘기는 두 인자는 어느 레지스터에 있고 결과는 어느 레지스터로 오나? ③ 7번 명령을 지운 프로그램을 커널에 실으려 하면 어떻게 되나? 사용자 공간이 키 `0`을 미리 넣어 두어 실제로는 늘 있다고 하자. 그래도 결과가 그렇게 되는 까닭을 검증기가 레지스터에 대해 기억하는 것으로 설명하라.
3. (왜) 검증기는 프로그램을 돌려 보지 않고 "이 프로그램은 끝난다"를 어떻게 확인하나? 두 단계가 각각 보는 것을 적어라. 반복문(뒤로 뛰는 분기)은 적재하는 쪽의 권한에 따라 어떻게 다르게 다뤄지나? 분기가 많은 프로그램에서 따라갈 경로가 폭발하는 것은 무엇으로 줄이고, 그래도 넘치면 어떤 상한에 걸리나?
4. (예측) 일반 사용자가 유닉스 도메인 데이터그램 소켓 한 쌍을 만들고, 받는 쪽 소켓에 아래 세 cBPF 필터를 `setsockopt(SO_ATTACH_FILTER)`로 차례로 붙여 본다. `BPF_LD | BPF_B | BPF_ABS, 0`은 데이터그램의 0번째 바이트를 A에 싣는다. `BPF_JUMP(…, 값, 참일 때 건너뛸 칸 수, 거짓일 때 건너뛸 칸 수)`이고, `BPF_LD | BPF_MEM, 3`은 임시 메모리 칸 M[3]을 A에 싣는다. `BPF_RET | BPF_K, n`은 데이터그램에서 n바이트까지를 통과시킨다.

   ```c
   struct sock_filter filter_one[] = {
       BPF_STMT(BPF_LD | BPF_B | BPF_ABS, 0),
       BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, 'A', 5, 0),
       BPF_STMT(BPF_RET | BPF_K, 0),
   };
   struct sock_filter filter_two[] = {
       BPF_STMT(BPF_LD | BPF_MEM, 3),
       BPF_STMT(BPF_RET | BPF_A, 0),
   };
   struct sock_filter filter_three[] = {
       BPF_STMT(BPF_LD | BPF_B | BPF_ABS, 0),
       BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, 'A', 0, 1),
       BPF_STMT(BPF_RET | BPF_K, 0xffff),
       BPF_STMT(BPF_RET | BPF_K, 0),
   };
   ```

   그 뒤 보내는 쪽에서 `Apple` · `Banana` · `Avocado` · `Cherry`를 차례로 `send`하고 받는 쪽에서 더 없을 때까지 `recv`한다. ① 세 `setsockopt`는 각각 성공하나 실패하나, 실패하면 까닭은 무엇인가? ② `send` 넷의 결과와 `recv`로 받는 데이터그램은 무엇인가? ③ cBPF 필터가 끝없이 도는 일이 없다는 것은 분기의 어떤 성질에서 나오나?
5. (연결) 돌고 있는 커널의 함수 `vfs_read`에 kprobe를 기본 방식(비용을 줄이는 최적화가 없는 경우)으로 붙이면 커널은 그 자리의 명령에 무엇을 하나? CPU가 그 자리에 왔을 때부터 원래 흐름으로 돌아갈 때까지의 차례를 적어라. kretprobe는 함수가 "돌아오는 순간"을 어떻게 잡나? 이 장치는 인터럽트 · 트랩 · 폴트 가운데 무엇을 쓰는 것인가?
6. (경계) kprobe와 tracepoint를 ① 붙일 수 있는 곳 ② 프로그램이 받는 것 ③ 커널이 바뀔 때로 견주어라. "tracepoint는 안정 ABI라서 커널을 올려도 스크립트가 깨지지 않는다"는 말은 어디가 틀렸나? 어떤 함수에 kprobe를 붙였는데 오류 없이 한 건도 찍히지 않는다면 무엇을 의심하고 어디로 옮겨 붙이나?
7. (왜) root로 아래 한 줄을 돌리다가 Ctrl+C로 끝내면 프로세스 이름별 시스템 콜 횟수의 표가 찍힌다.

   ```text
   bpftrace -e 'tracepoint:raw_syscalls:sys_enter { @[comm] = count(); }'
   ```

   `tracepoint:raw_syscalls:sys_enter` · `@[comm]` · `count()`는 각각 무엇인가? 횟수를 세는 일은 어디에서 일어나고 사용자 공간은 언제 무엇을 읽나? 같은 표를 `strace`로 얻을 때와 대상 프로세스가 치르는 비용이 갈리는 까닭은 무엇인가? 맵을 만들 때 정하는 세 가지도 적어라.
8. (장애 진단) `vfs_read`에 걸린 시간의 분포를 보려고 아래 스크립트를 한 시간 돌렸다.

   ```text
   kprobe:vfs_read    { @start[tid] = nsecs; }
   kretprobe:vfs_read { @ns[comm] = hist(nsecs - @start[tid]); }
   ```

   결과가 이상하다. ① 시작 직후에 말이 안 되게 큰 값이 몇 건 찍혔다. ② 한참 지난 뒤부터는 새로 뜬 스레드들의 `read`가 전부 그런 큰 값으로 찍힌다. ③ 같은 시간 동안 kprobe로 센 호출 수보다 kretprobe로 잰 건수가 적다. 셋의 원인을 각각 적고 스크립트를 어떻게 고치나? ②와 ③에 공통된 커널의 선택은 무엇이고, 그래서 추적 결과를 보고할 때 무엇을 함께 적어야 하나?
9. (장애 진단) UID 1000인 사용자가 명령 둘(`r0 = 0` · `exit`)뿐인 프로그램을 `bpf(BPF_PROG_LOAD)`로 실으려 했더니 `Operation not permitted`가 나왔다. 이 프로그램이 위험하다고 검증기가 거부한 것인가? `kernel.unprivileged_bpf_disabled`의 값 0 · 1 · 2는 각각 무엇을 뜻하나? kprobe에 붙일 추적 프로그램을 root가 아닌 프로세스로 실으려면 어떤 capability들이 필요하고, 그것들은 어느 capability에서 갈라져 나왔나? root인데도 막힌다면 무엇을 더 보나?
10. (연결) 추적 프로그램은 대개 보기만 한다. XDP · LSM · sched_ext에 붙는 프로그램은 각각 커널의 무엇을 정하나? XDP에서 패킷을 버리는 것이 뒤쪽 훅에서 버리는 것보다 싼 까닭은 무엇인가? BPF로 쓴 스케줄러가 잘못 짜여 있어도 시스템이 서지 않게 하려고 커널은 무엇을 하나? seccomp 필터는 이 가운데 어디에 드나?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
