# cs/os — 학습 글 검증 기록

- 무엇을: `cs/os/` 주제의 네 파일(`2-summary.md` · `1-question.md` · `3-answer.md` · `4-study.md`)을 끝까지 읽어 사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장을 보았다.
- 어떻게: 의심되는 사실은 1차 출처(리눅스 소스 태그 · man7.org의 man 페이지 · OpenJDK · glibc · libuv 저장소 · OSTEP 원문)를 직접 받아 글자로 대조했고, 돌릴 수 있는 실험은 저장소 밖에서 다시 돌렸다. 받아 둔 원문은 저장소에 싣지 않았다.
- 지킨 것: 절의 제목 · 질문과 정답의 번호와 수 · 파일 목록은 바꾸지 않았다. 질문의 글은 고치지 않았다. 구조를 바꾸는 일은 제안으로만 남겼다.

## 묶음 01 (01 ~ 05) — 2026-12-23

기준: `origin/main` a6b11ef7. 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처(리눅스 v7.0 태그 — 글의 로컬 재현 환경과 같은 판):

- `arch/x86/kernel/traps.c` · `umip.c` · `idt.c` · `irq.c` · `cpu/common.c` · `arch/x86/include/asm/segment.h` · `trapnr.h` · `arch/x86/entry/entry_64.S` · `syscall_64.c` · `entry_fred.c` · `syscalls/syscall_64.tbl` · `arch/x86/Makefile`
- `mm/memory.c` · `mm/huge_memory.c` · `mm/page_io.c` · `kernel/pid.c` · `kernel/pid_namespace.c` · `kernel/fork.c` · `kernel/exit.c` · `kernel/sched/core.c` · `kernel/sched/deadline.c` · `kernel/time/hrtimer.c` · `kernel/extable.c` · `lib/extable.c` · `fs/proc/array.c` · `fs/proc/stat.c` · `include/linux/sched.h` · `pid.h` · `threads.h` · `net/ipv4/af_inet.c` · `include/net/sock.h` · `Documentation/admin-guide/LSM/Yama.rst`
- 판의 경계는 태그끼리 견주었다: `fair_server` 는 v6.11 에 없고 v6.12 에 있다 · PID 네임스페이스별 `pid_max` 는 v6.13 에 없고 v6.14 에 있다 · `do_syscall_64` 는 v6.12 에서 `entry/common.c`, v6.19 에서 `entry/syscall_64.c` 에 있다.
- man7.org: signal(7) · signal(2) · fork(2) · vfork(2) · execve(2) · wait(2) · intro(2) · syscall(2) · clock_nanosleep(2) · dup(2) · close_range(2) · ioperm(2) · getrlimit(2) · seccomp_unotify(2) · PR_SET_PDEATHSIG(2const) · exit(3) · proc_loadavg(5) · proc_pid_stat(5) · proc_sys_kernel(5) · pid_namespaces(7) · pipe(7) · sched(7) · vdso(7)
- OpenJDK master(574850e5cdd2, 2026-12-23): `ProcessImpl.java` · `ProcessHandleImpl_unix.c` · `childproc.c` · `IOUtil.c` · `FileChannelImpl.java` · `gc_globals.hpp` — glibc 2.39 `posix/fork.c` · libuv `src/unix/core.c` · tini README · ksh93 `sh.1` · OSTEP 4 · 5 · 6장 PDF · CMU 15-213 강의 자료 PDF
- 다시 돌린 실험(리눅스 7.0.0-44, glibc 2.39, gcc 13): CS=0x33 · `hlt` · `cli` → 139 · `ud2` → 132 · `int3` → 133 · 정수 0 나눗셈 → 136 · `1.0/0.0` → inf · exit 0 · NULL → 139 · `sgdt` → base=0xfffffffffffe0000 limit=0 으로 살아남음 · `printf("hello ")` 뒤 fork 의 두 번 출력 · `fputc` 100만 번의 `write` 245번. 글의 값과 모두 같았다. 시간 값(ns · ms)은 다시 재지 않고 읽어서 대조했다.

### 01-kernel-and-user-mode

본 것: `2-summary.md` 290줄 · `1-question.md` 18줄 · `3-answer.md` 82줄 · `4-study.md` 171줄(합 561줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:132 · 283 ~ 284 · `3-answer.md`:52 | 사실 | "traps.c `fixup_umip_exception`" → 132줄 "traps.c `exc_general_protection`이 부르는 umip.c `fixup_umip_exception`" · 근거 목록에서 traps.c 줄의 이름을 빼고 umip.c 줄을 따로 · 정답은 "umip.c `fixup_umip_exception`" | 리눅스 v7.0 `arch/x86/kernel/umip.c` 가 이 함수를 정의하고(파일 머리 주석 "SGDT, SIDT, SLDT, SMSW and STR" · `UMIP_DUMMY_GDT_BASE 0xfffffffffffe0000ULL`), `traps.c`:925 는 `if (user_mode(regs) && fixup_umip_exception(regs))` 로 부르기만 한다. <https://github.com/torvalds/linux/blob/v7.0/arch/x86/kernel/umip.c> | 고침 |
| `2-summary.md`:247 | 이해 | "뜨거운 함수가 안 보인다" → "뜨거운 함수(CPU 시간을 많이 쓰는 함수)가 안 보인다" | hot function 의 직역이 풀이 없이 처음 나온 자리다. 질문 9의 글은 그대로 두었다. | 고침 |

- 대조해 맞은 것: `__USER_CS` = 6×8+3 · `__KERNEL_CS` = 2×8(segment.h 189 · 170 · 213 · 217줄) · #GP → `gp_user_force_sig_segv` → `force_sig(SIGSEGV)` · #UD → `ILL_ILLOPN` · `show_signal` 의 로그 꼴 · entry_64.S 65줄 "SYSCALL does not save anything on the stack" · `setup_umip` · sched(7) 의 950,000 과 v6.12 의 fair 서버(50 ms / 1 s) · OSTEP 6.1 "just a library" · 6.2 "Could you take over the machine?" · 6.3 의 재부팅.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 02-system-calls

본 것: `2-summary.md` 323줄 · `1-question.md` 19줄 · `3-answer.md` 90줄 · `4-study.md` 205줄(합 637줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:58 | 사실 | "x86 커널은 `-fno-jump-tables`로 점프 테이블도 막으니" → "x86 커널은 간접 분기 공격을 막는 설정(IBT, 또는 GCC로 빌드한 retpoline)을 켜면 `-fno-jump-tables`로 점프 테이블도 막으니" | v7.0 `arch/x86/Makefile` 102줄은 `CONFIG_X86_KERNEL_IBT` 갈래 안, 224줄은 `CONFIG_MITIGATION_RETPOLINE` 안의 `ifndef CONFIG_CC_IS_CLANG` 안이다 — 조건 없이 붙는 옵션이 아니다. 정리 글의 근거 목록은 이미 "(IBT·retpoline 설정)"이라 적어 정답만 넓었다. <https://github.com/torvalds/linux/blob/v7.0/arch/x86/Makefile> | 고침 |
| `2-summary.md`:107 · 292 | 이해 | "함수 호출의 약 100배" → "100배를 넘는다(위 값으로 약 120~180배)" · 핵심 문장은 "100배 이상" | 바로 위 표의 값이 109 ns 대 0.6~0.9 ns 라 121 ~ 182배다. 풀이의 수가 표와 어긋났다(논리). | 고침 |
| `2-summary.md`:123 · `4-study.md`:53 | 이해 | "1,000,000 / 4096 ≈ 245번이다" → "≈ 244.1이라, 가득 찬 버퍼 244번에 덜 찬 마지막 버퍼 한 번을 더해 245번이다" · 힌트도 같은 꼴 | 나눗셈의 값은 244.14 이고 245 는 마지막 덜 찬 버퍼까지 센 호출 수다. 다시 돌린 `strace -c` 도 245번. 같은 파일의 바꾼 질문(Q4)은 이미 "≈ 244.1 — 덜 찬 마지막 버퍼까지"로 적고 있었다. | 고침 |
| `2-summary.md`:108 ~ 110 | 이해 | "투기 실행" · "KPTI"에 풀이를 한 번씩 붙임 | 두 낱말이 풀이 없이 처음 나온 자리다. | 고침 |
| `2-summary.md`:117 · 159 | 이해 | 제안: 1바이트 `write` 100만 번의 시간이 표에서는 0.41 s, strace 절에서는 0.18 s 다 — 두 측정의 출력 대상을 한 낱말씩 적는다. | 다시 돌려 보니 같은 프로그램이 `/dev/null` 로는 0.29 s, 파일로는 0.77 s 였다(대상에 따라 두 배 넘게 다르다). 글의 두 값이 각각 어느 대상인지는 실험 기록에 없어 고치지 않았다. | 제안 |

- 대조해 맞은 것: signal(7) 의 "never restarted" 목록이 송신 쪽에도 `SO_RCVTIMEO` 라고 적은 것(지금도 그대로) · `inet_stream_connect` 의 `sock_sndtimeo` 와 `sock_intr_errno` · signal(2) 의 `_DEFAULT_SOURCE` · fork(2) 의 glibc 2.3.3 · clock_nanosleep(2) 의 양수 반환 · vdso(7) x86-64 표 · 커밋 1e3ad78334a6(커밋 날짜 2024-04-08, v6.8 에 없고 v6.9 에 있음) · `syscall_64.c` 의 "no longer used for system calls" 주석 · `array_index_nospec` · 번호 표(0 · 1 · 56 · 57 · 59 · 61 · 435) · Yama.rst · OSTEP 6장의 1996년 4 µs · OpenJDK `IOS_INTERRUPTED` 와 `(n == IOStatus.INTERRUPTED) && isOpen()` · libuv 의 EINTR 루프.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 03-interrupts-traps-faults

본 것: `2-summary.md` 304줄 · `1-question.md` 18줄 · `3-answer.md` 84줄 · `4-study.md` 185줄(합 591줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:118 | 이해 | "THP는" → "THP(transparent huge page — 커널이 알아서 큰 페이지를 쓰는 기능)는" | 이 글에서 처음 나오는데 풀이는 132줄 뒤(장애 2)에만 있었다. | 고침 |
| `2-summary.md`:130 | 이해 | "`fork` 뒤 COW 쓰기" → "`fork` 뒤 COW(copy-on-write, 05번) 쓰기" | 풀이 없이 나온 줄임말 · 풀이는 뒤 주제에 있다. | 고침 |
| `2-summary.md`:67 | 사실 | "Intel SDM 3권 표 7-1은 `#UD`를 Fault로 분류한다" | SDM 원문을 열지 못했다(표 번호는 판에 따라 6-1 이었던 때가 있다). 글을 고치지 않았다. | 확인하지 못함 |
| `2-summary.md`:39 · 292 | 사실 | CS:APP 3판의 절 번호(8.1 · 8.1.2 · 8.2 · 8.4 — 01 · 03 · 04 · 05 의 근거 목록) | 책 원문을 열 수 없어 절 번호는 대조하지 않았다. CMU 강의 자료의 "Aborts … Examples: illegal instruction, parity error, machine check"는 원문으로 확인했다. | 확인하지 못함 |

- 대조해 맞은 것: `fault_around_pages` = 65536 >> PAGE_SHIFT(memory.c 5673줄) · `do_swap_page` 의 `VM_FAULT_MAJOR` · `zswap_load` · proc_pid_stat(5) 의 majflt 문장 · irq.c 의 네 이름 · `IA32_SYSCALL_VECTOR`(idt.c 124 · 126줄) · `fred_intx` · `fred_other` · `sort_extable` 과 `bsearch` · HotSpot `AlwaysPreTouch` 의 설명 문장 · 표의 계산(64 MB / 4 KB = 16384 · 16384 / 16 = 1024 · 건당 18 ~ 20 µs 대 1.5 µs).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 04-process-and-lifecycle

본 것: `2-summary.md` 302줄 · `1-question.md` 18줄 · `3-answer.md` 90줄 · `4-study.md` 195줄(합 605줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:163 | 사실 | "`RESERVED_PIDS`(300)부터 … (kernel/pid.c `alloc_pid`, include/linux/threads.h)" → "… include/linux/pid.h)" | v7.0 `include/linux/pid.h`:49 `#define RESERVED_PIDS 300`. `threads.h` 에는 `PID_MAX_DEFAULT` · `PID_MAX_LIMIT` · `PIDS_PER_CPU_DEFAULT` 만 있다. <https://github.com/torvalds/linux/blob/v7.0/include/linux/pid.h> | 고침 |
| `4-study.md`:116 | 이해 | 정답의 요소 Q4 의 두 줄이 한 줄에 붙어 있었다("… 다섯 이상을 든다.- 유저 모드 레지스터는 …") → 줄을 나눔 | 줄바꿈이 빠져 불릿 하나가 두 주장을 담고 가운데에 "- "가 글자로 남았다(깨진 줄). 요소의 수는 2 → 3 으로, 검사기의 2 ~ 6 안이다. | 고침 |
| `4-study.md`:21 | 이해 | "앞 절에서 끝난 프로세스는 … 좀비로 남는다고 했다" → "앞 절들에서 …" | 바로 앞 절(PCB = `task_struct`)이 아니라 두 절 앞(상태 전이)의 내용이다. | 고침 |
| `2-summary.md`:162 | 사실 | "`__state` 값이 위의 전이만 허락한다" → "상태(`__state`, 끝난 뒤에는 `exit_state`)는 정해진 전이로만 바뀐다. 위 그림의 전이에, 멈춤(T·t)으로 들어가고 나오는 전이가 더해진다" | 위 그림에는 멈춤 상태가 없는데 같은 글의 로컬 재현이 S → T → S 를 보인다. 좀비 값은 `__state`가 아니라 `exit_state`에 든다 — v7.0 `include/linux/sched.h`:112 "Used in tsk->exit_state" 아래 `EXIT_ZOMBIE`. <https://github.com/torvalds/linux/blob/v7.0/include/linux/sched.h> | 고침 |
| `2-summary.md`:106 | 이해 | "callee-saved 레지스터(rbp·rbx·r12~r15)" → "callee-saved 레지스터(호출된 함수가 원래 값으로 되돌려 놓아야 하는 레지스터 — rbp·rbx·r12~r15)" | 풀이 없이 나온 용어. 레지스터 여섯은 entry_64.S 183 ~ 188줄의 push 와 같다. | 고침 |

- 대조해 맞은 것: `task_state_array`(R · S · D · T · t · X · Z · P · I) · `TASK_KILLABLE` · `TASK_IDLE` · `sched_contributes_to_load` 의 세 조건 · `__task_state_index` 가 `TASK_FROZEN` 을 D 로 보이는 것 · `list_add_tail_rcu(&p->tasks, …)` 가 리더 갈래 안 · `RLIMIT_NPROC` 면제의 세 조건 · `idr_alloc_cyclic` 과 `RESERVED_PIDS` 로 되감기 · `PIDS_PER_CPU_DEFAULT` 1024 · `pid_max` 가 v6.14 부터 네임스페이스별 · `procs_blocked` = `nr_iowait()` · `kill_orphaned_pgrp` · fork(2) 의 EAGAIN 네 한도와 `SCHED_DEADLINE` 줄 · wait(2) 의 좀비 · subreaper · 스레드 문장 · proc_loadavg(5) 의 "state R … state D" · proc_sys_kernel(5) 의 32768 · getrlimit(2) · PR_SET_PDEATHSIG 의 "parent … is the thread" · OSTEP 4.4 · 4.5.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 05-fork-exec-wait

본 것: `2-summary.md` 332줄 · `1-question.md` 19줄 · `3-answer.md` 88줄 · `4-study.md` 225줄(합 664줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:96 | 이해 | "OFD 락" → "OFD 락(프로세스가 아니라 열린 파일 설명에 붙는 `fcntl` 락)" | 풀이 없이 나온 줄임말. fork(2): "it does inherit fcntl(2) open file description locks and flock(2) locks". | 고침 |
| `2-summary.md`:97 | 이해 | "async-signal-safe 함수만" → "async-signal-safe 함수(시그널 핸들러 안에서 불러도 안전하다고 정해 둔 함수, 06번)만" | 풀이 없이 나온 용어 · 풀이는 06번에 있다. | 고침 |
| `2-summary.md`:110 | 이해 | 그림의 "PTE"에 풀이를 붙임("그림의 PTE는 페이지 하나를 가리키는 페이지 테이블의 한 칸이다") | 그림에만 나오고 풀이가 없었다. | 고침 |
| `2-summary.md`:281 | 이해 | "PMD를 쪼개" → "PMD(2MB를 한 덩어리로 가리키는 페이지 테이블 칸)를 쪼개" | 풀이 없이 나온 용어. | 고침 |
| `2-summary.md`:138 | 구조 | 제안: strace 출력 예의 첫 `execve` 경로가 글쓴이의 홈 디렉터리 아래 경로다 — `~/.local/bin/sh` 꼴로 바꿔 적는다. | 실험 출력을 옮긴 줄이라 손대지 않았다. 같은 꼴의 경로가 다른 영역의 글에도 많다(아래 "다른 영역에 알릴 것"). | 제안 |

- 대조해 맞은 것: OpenJDK master 의 `launchMechanism`(기본 `POSIX_SPAWN` · "The VFORK launch mechanism has been removed. Switching to %s instead.") — 오늘도 그대로다 · `WTERMSIG_RETURN` 과 그 주석 · `markDescriptorsCloseOnExec` 의 `fd_from = STDERR_FILENO + 1` · glibc 2.39 `posix/fork.c` 의 `_IO_list_lock` · `__malloc_fork_lock_parent` · `copy_present_ptes` · `vma_needs_copy` · `do_huge_pmd_wp_page` · 커밋 3917c80280c9(v5.7 에 없고 v5.8 에 있음) · `find_new_reaper` · execve(2) 의 "All process attributes are preserved … except" · fork(2) NOTES 의 비용 문장 · vfork(2) CAVEATS 의 "only the calling thread is suspended" · exit(3) 의 `status & 0xFF` · dup(2) · close_range(2)(5.9 · `CLOSE_RANGE_CLOEXEC` 5.11) · pipe(7) 의 EOF 조건 · pid_namespaces(7) · tini README 의 Docker 1.13 · ksh93 `sh.1` 의 256+signum · OSTEP 5.4 와 [B+19].
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합

- 본 줄: 3,058줄(주제 다섯 × 네 파일).
- 고친 것: 사실 4 · 질문정답 0 · 낡음 0 · 이해 13 · 문장 0. 제안 2 · 확인하지 못함 2.
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 10 · 9 · 9 · 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 검사: `notes-check.yml` 의 명령 넷 통과(검사기 테스트 · 동기화 스크립트 테스트 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check`).

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 사실이 촘촘히 대조돼 있다(로컬 재현과 소스 태그가 근거 목록에 있다). 어긋남은 수치보다 **소스 파일의 이름**(함수를 부르는 파일과 정의하는 파일 · 상수가 든 헤더)과 **정답이 정리 글보다 넓게 단정한 조건**에서 나왔다 — 근거 목록의 `파일 — 이름` 줄은 그 파일에서 이름을 grep 해 본다.
- 풀이 없이 나온 낱말은 "뒤 주제에서 푸는 용어"(COW · THP · async-signal-safe · PTE · PMD)가 앞 주제에 먼저 나오는 꼴이다. `4-study.md` 는 정답의 요소 줄이 붙어 있지 않은지(`.- `)와 "앞 절에서"가 바로 앞 절을 가리키는지를 본다.
- 시간 값(ns · ms)의 실험은 다시 재지 않았다. 판의 경계(6.9 · 6.12 · 6.14 · 5.8)는 태그 두 개를 받아 견주는 것으로 확인할 수 있다.

### 다른 영역에 알릴 것

- 글쓴이의 홈 디렉터리 절대 경로가 `cs/` 의 다른 영역 글(algorithm 등)의 실험 출력 · 명령 예에 1,000줄쯤 있다. 이 묶음에서는 손대지 않았다 — 한꺼번에 어떻게 할지는 따로 정할 일이다.
