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

## 묶음 02 (06 ~ 10) — 2026-12-23

기준: 묶음 01 의 끝(60374cc3). 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처(리눅스는 v7.0 태그 · 판의 경계는 태그 둘을 견줌):

- `kernel/signal.c`(v7.0 · v6.16) · `include/linux/signal_types.h` · `arch/x86/mm/tlb.c`(v6.14 · v6.15 · v7.0) · `arch/x86/include/asm/tlbflush.h` · `pgtable_types.h` · `pgtable_64_types.h` · `kernel/sched/fair.c`(v6.7 · v6.8 · v7.0) · `kernel/sched/syscalls.c`(v6.11 · v6.12) · `kernel/sched/core.c` · `deadline.c` · `sched.h` · `fs/proc/base.c`(v6.14 · v6.15 · v7.0) · `security/commoncap.c` · `arch/x86/Kconfig` · `arch/arm64/Kconfig` · `include/linux/mm_types.h`(v6.0 · v6.1 · v7.0) · `mm/mmap.c` · `mm/vma.c`
- 커널 문서(v7.0): `sched-design-CFS.rst` · `sched-eevdf.rst` · `sched-rt-group.rst` · `sched-bwc.rst` · `sched-ext.rst` · `psi.rst` · `cgroup-v2.rst`(v7.0 과 master 204d9a62039b) · `x86_64/mm.rst` · `fsgs.rst` · `maple_tree.rst` · `sysctl/vm.rst` · `page_tables.rst` · `transhuge.rst` · `pagemap.rst`
- 판의 경계: `allocate_global_asid` 는 v6.14 에 없고 v6.15 에 있다 · `min_deadline` 은 v6.7 에 있고 v6.8 에 없다(v6.8 의 `entity_before` 는 `deadline` 을 견준다) · `custom_slice` 는 v6.11 에 없고 v6.12 에 있다 · `REG("sched", …)` 를 감싼 `#ifdef CONFIG_SCHED_DEBUG` 는 v6.14 에 있고 v6.15 에 없다 · `mm_mt` 는 v6.0 에 없고 v6.1 에 있다.
- man7.org: signal(7) · signal-safety(7) · sigaction(2) · sigreturn(2) · signalfd(2) · close(2) · send(2) · proc_pid_status(5) · pid_namespaces(7) · bash(1) · pthread_create(3) · clone(2) · sched(7) · mallopt(3) · madvise(2) · pkeys(7) · mmap(2) · elf(5) · pthread_attr_setguardsize(3) · arch_prctl(2) · proc_sys_kernel(5)
- OpenJDK master: `Terminator.java` · `signals_posix.cpp` · `os.hpp` · `globals_linux_x86.hpp` · `globals_linux.hpp` · `globals.hpp` · `os_posix.cpp` · `vmError.cpp` — glibc 2.39 `malloc/malloc.c` · `malloc/arena.c` · `nptl/pthread_create.c` · `sysdeps/unix/sysv/linux/clone-internal.c` · glibc 2.41 · 2.42 `nptl/allocatestack.c` — nodejs/node `src/node.cc` · libuv `docs/src/threadpool.rst` · JEP 444 · JEP 491 · 쿠버네티스 문서 원본(`pod-lifecycle.md` · `pod-termination.md` · `manage-resources-containers.md`) · Java 25 `java` 명령 문서 · POSIX.1-2024 XCU 2장 · Redis 문서 원본(`latency.md`) · PostgreSQL "Managing Kernel Resources" · Microsoft Learn `/STACK` · Oracle "Troubleshoot System Crashes"(24) · OSTEP 6 · 7 · 8 · 9 · 10 · 13 · 15 · 16 · 18 · 19 · 20 · 26장 PDF
- 다시 돌린 실험(리눅스 7.0.0-44, glibc 2.39, gcc 13): 막아 둔 SIGUSR1 세 번 → `ShdPnd …0200` · 핸들러 1번(실시간 시그널 34 는 3번) · `yes | head -1` → `141 0` · `kill -TERM` / `-9` / `-SEGV` → 143 / 137 / 139 · 같은 CPU 의 nice 0 대 nice 5 → CPU 시간 5.51 s 대 1.81 s(75.3%) · 널 읽기 → `SEGV_MAPERR` · 문자열 상수 쓰기 → `SEGV_ACCERR` · `MADV_GUARD_INSTALL` 가드 접근 → `SEGV_MAPERR` · 1 MB 블록의 해제 뒤 읽기 → `SEGV_MAPERR`, 64바이트는 죽지 않음 · 64 MB `mmap` 뒤 present 0 → 절반 쓴 뒤 8192, 첫 항목 `0x8180000000000000` · 256 MB 를 건드릴 때 minor fault 65,536(4 KB) 대 128(THP). 글의 값과 모두 같았다. 시간 값(µs · ns) · `vmstat` · 슛다운 수 · 핸들러 안 `malloc` 의 데드락 · `ulimit -u` 실험은 다시 돌리지 않고 읽어서 대조했다.

### 06-signals

본 것: `2-summary.md` 386줄 · `1-question.md` 19줄 · `3-answer.md` 109줄 · `4-study.md` 254줄(합 768줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:385 | 낡음 | 근거 목록의 쿠버네티스 줄 "SIGTERM/STOPSIGNAL → 유예(기본 30초) → SIGKILL <…/pod-lifecycle/>" → "SIGTERM → 유예(기본 30초) → SIGKILL <…/pod-lifecycle/> · 이미지의 `STOPSIGNAL`과 단계별 흐름은 따로 떨어진 "Termination of Pods" 쪽에 있다 <…/pod-termination/>" | 문서가 그 사이 나뉘었다. 지금의 `pod-lifecycle.md` "Termination of Pods" 절은 SIGTERM → 유예 → KILL 만 적고 "For the full termination process — including custom stop signals, … see Termination of Pods"로 넘긴다. "Many container runtimes respect the `STOPSIGNAL` value defined in the container image"와 "The default `terminationGracePeriodSeconds` setting is 30 seconds"는 `pod-termination.md` 에 있다. <https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/> | 고침 |
| `2-summary.md`:293 · `3-answer.md`:75 | 낡음 | "(k8s Pod Lifecycle 문서 "Termination of Pods")" · "(k8s Pod Lifecycle 문서)" → "(k8s Termination of Pods 문서)" | 본문과 정답이 `STOPSIGNAL` 까지 이 문서로 대는데, 지금의 `pod-lifecycle.md` 에는 `STOPSIGNAL` 이 없고 `pod-termination.md` 에 흐름 전체가 있다(위 줄과 같은 까닭). | 고침 |
| `2-summary.md`:113 | 이해 | (없음) → "(d)의 *트램펄린*(signal trampoline)은 `sigreturn(2)`을 부르는 작은 유저 공간 코드다. 커널이 핸들러의 복귀 주소를 이 코드로 맞춰 두기 때문에, 핸들러가 return하면 커널로 다시 들어간다(signal(7), sigreturn(2))." 한 줄을 더함 | 그림과 질문 4 · 정답 4 가 "트램펄린"을 쓰는데 정리 글에 풀이가 없었다. signal(7) (2): "configures the return address for that function to point to a piece of user-space code known as the signal trampoline" · (5): "The signal trampoline calls sigreturn(2)". | 고침 |
| `3-answer.md`:57 · `4-study.md`:141 | 구조 | 제안: 정답 4 와 정답의 요소가 "(`SA_ONSTACK`이면 대체 스택)"을 적는데 정리 글에는 없다 — 정리 글의 전달 그림 아래에 한 줄을 더하거나 정답 쪽 괄호를 뺀다. | signal(7) (1.2) 와 맞는 내용이라 틀리지는 않았다. 채점의 요소가 정리 글 밖의 낱말에 걸려 있다. | 제안 |
| `1-question.md`:7 | 구조 | 제안: 질문 3 의 "셋 중 무엇을 할 수 없나"는 앞 문장이 블록 · 무시 둘만 들어 "셋"(잡기 · 막기 · 무시)이 무엇인지 드러나지 않는다 — "잡기 · 막기 · 무시 가운데"로 풀어 쓴다. | 정리 글의 "잡거나 막거나 무시할 수 없다"를 읽으면 풀 수 있어 질문의 글은 고치지 않았다(불변식 2). | 제안 |
| `2-summary.md`:386 | 사실 | CS:APP 3판 8.5 의 절 번호(8.5.3 ~ 8.5.6) | 책 원문을 열 수 없었다. | 확인하지 못함 |

- 대조해 맞은 것: `sig_ignored()` 의 "Blocked signals are never ignored" · `prepare_signal()` · `legacy_queue()` · `__send_signal_locked()` 의 `sig >= SIGRTMIN && info->si_code != SI_USER` → `-EAGAIN` 과 "silent loss of information" 갈래(v6.16 과 v7.0 이 같은 줄) · `struct sigpending { list; signal; }` · signal(7) 의 "Execution of signal handlers" (1) ~ (5) · "less portable" · "Standard signals do not queue" · "chooses an arbitrary thread" · `SO_RCVTIMEO` 목록 · fork/execve 의 세 문장 · signal-safety(7) 의 "all of whose functions are not async-signal-safe" 와 `errno` · pid_namespaces(7) 의 "Only signals for which the "init" process has established a signal handler …" 와 조상의 SIGKILL · SIGSTOP · close(2) 의 EINTR 풀이(지금 판은 POSIX.1-2024 가 HP-UX 쪽을 표준으로 삼았고 리눅스는 바꿀 계획이 없다고 덧붙였다 — 글의 결론과 같다) · send(2) `EPIPE` · `MSG_NOSIGNAL` · bash(1) "128+N" · POSIX XCU 2.8.2 "greater than 128" · `Terminator.java` 의 `Shutdown.exit(sig.getNumber() + 0200)` · `signals_posix.cpp` 의 "Ignore SIGPIPE and SIGXFSZ" · `node.cc` 의 `(nr == SIGPIPE || nr == SIGXFSZ) ? SIG_IGN : SIG_DFL` · glibc 2.39 `__libc_malloc` 의 `SINGLE_THREAD_P` 갈래 · Java 25 `-Xrs` 의 SIGINT · SIGTERM · SIGHUP · SIGQUIT.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 3 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 07-threads-and-context-switch

본 것: `2-summary.md` 295줄 · `1-question.md` 19줄 · `3-answer.md` 93줄 · `4-study.md` 188줄(합 595줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:91 | 이해 | "lazy TLB 상태에서" → "lazy TLB 상태(커널 스레드가 도는 동안 앞 task의 주소 공간을 그대로 얹어 두고, 그사이의 TLB 무효화 통지는 대개 받지 않던 상태)에서" · "전역 ASID로" → "전역 ASID(아래)로" | 풀이 없이 나온 용어. v7.0 `tlb.c` `prev == next` 갈래: "Even in lazy TLB mode, the CPU should stay set in the mm_cpumask. The TLB shootdown code can figure out from cpu_tlbstate_shared.is_lazy whether or not to send an IPI" · "TLB contents went out of date while we were in lazy mode". "대개"인 까닭은 `native_flush_tlb_multi()`: "If no page tables were freed, we can skip sending IPIs to CPUs in lazy TLB mode" · "if page tables are getting freed, we need to send the IPI everywhere". | 고침 |
| `2-summary.md`:98 | 이해 | "동적 ASID 슬롯 6개" → "동적 ASID(address space ID — TLB 항목이 어느 주소 공간의 것인지 가르는 번호) 슬롯 6개" | 풀이 없이 나온 줄임말(풀이는 10번에 있다). | 고침 |
| `2-summary.md`:126 | 이해 | "(IPI, 유휴 상태 탈출)" → "(다른 CPU에 보내는 인터럽트인 IPI, 유휴 상태 탈출)" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:125 | 이해 | "작업 집합이 작고" → "작업 집합(스레드가 한동안 되풀이해 건드리는 메모리 범위)이 작고" | working set 의 직역이 풀이 없이 쓰였다(질문 6 의 정답도 이 낱말에 기댄다). | 고침 |
| `2-summary.md`:249 | 구조 | 제안: "현재 task 수 + 60으로 낮추고 … 61개를 만든 뒤" — 한도보다 하나 많은 까닭을 한 구절로 적는다(task 수를 센 명령 자신이 수에 들어갔다가 빠졌을 수 있다). | 실험 기록이라 고치지 않았다. 다시 돌리지 않았다. | 제안 |
| `2-summary.md`:294 | 사실 | CS:APP 3판 8.2.5 · 12.3 의 절 번호 | 책 원문을 열 수 없었다. | 확인하지 못함 |

- 대조해 맞은 것: glibc 2.39 `clone_flags`(아홉 플래그) · `__clone_internal` 의 `clone3` → `ENOSYS` 면 `clone` · pthread_create(3) 의 `RLIMIT_STACK` · "2 MB on most architectures" · `EAGAIN` 세 한도 · `ThreadStackSize 1024` · `UseContainerSupport true` · `OS_NATIVE_THREAD_CREATION_FAILED_MSG` 의 문장 · `context_switch()` 의 `switch_mm_irqs_off` · `tlb.c` "Not actually switching mm's" · `TLB_NR_DYN_ASIDS 6` · 전역 ASID 가 v6.15 부터 · `__switch_to_asm` 의 push 여섯과 `TASK_threadsp` · `__schedule()` 의 `nivcsw` / `nvcsw` 고르기 · proc_pid_status(5) 의 2.6.23 · OSTEP 26 "the register state of T1 must be saved …" 와 "the address space remains the same" · OSTEP 6 의 1996년 6 µs · JEP 444 "The vast majority of blocking operations …" · "many filesystem operations" · `Object.wait()` · JEP 491(Release 24, `Object.wait()` 언마운트) · libuv "Its default size is 4" · sched-eevdf.rst "deferred dequeue" · cgroup-v2 `pids.max` 의 `-EAGAIN` · 0x801000 = 8 MiB + 4 KiB · 3.9 µs / 2 ≈ 2 µs · 8.0 / 3.9 ≈ 2배.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 08-cpu-scheduling

본 것: `2-summary.md` 297줄 · `1-question.md` 19줄 · `3-answer.md` 94줄 · `4-study.md` 206줄(합 616줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:124 | 이해 | "데드라인 task 승인 제어에만 쓰인다" → "데드라인 task 승인 제어(새 데드라인 task를 받아 줄 여유가 있는지 따지는 검사)에만 쓰인다" | admission control 의 직역이 풀이 없이 쓰였다. sched-rt-group.rst: "this only serves for admission control of deadline tasks". | 고침 |
| `2-summary.md`:216 | 이해 | "PSI의 `some`은" → "PSI(pressure stall information — task가 자원을 기다리느라 멈춘 시간을 재는 커널 통계)의 `some`은" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:158 | 구조 | 제안: "limit이 `cpu.max`의 어떤 값으로 적히는지는 … 확인하지 못했다 [?]" — kubelet 소스(`pkg/kubelet/cm/helpers_linux.go` `MilliCPUToQuota`: period 100 ms 에 밀리코어 비례의 quota)로 채울 수 있다. | 함수의 머리 주석까지만 읽었고 런타임이 그 값을 `cpu.max` 에 적는 자리는 열지 않아 글을 고치지 않았다. | 제안 |

- 대조해 맞은 것: OSTEP 7 의 110 · 50 · 103.33 · "((120−0)+(20−10)+(30−10))/3" · "roughly 10% of time" · OSTEP 8 의 규칙 다섯(Rule 4 "regardless of how many times it has given up the CPU") · OSTEP 9.7 · 10 의 SQMS · MQMS · `sched_prio_to_weight`(3121 · 1024 · 820 · 335 · 15) · "10% effect" · 1.25 · sched-design-CFS.rst(2.6.23 · "leftmost") · sched-eevdf.rst(6.6 · lag · `sched_setattr`) · v7.0 `fair.c` 의 "augmented RB-tree … sorted on deadline, but also functions as a heap based on the vruntime" · v6.7 의 `vruntime` 정렬 + `min_deadline` · `normalized_sysctl_sched_base_slice = 700000ULL` · `1 + ilog2(min(cpus, 8))` · `sched_init_dl_servers` 의 50 ms / 1000 ms · `cpu.max` 기본 "max 100000" · `cpu.max.burst` 기본 "0" · master 의 `cgroup_set_bandwidth` 문장(v7.0 태그에는 아직 "only processes under the fair-class scheduler") · `cpu.stat` 의 다섯 값이 "when the controller is enabled" · psi.rst "CPU full is undefined at the system level … set to zero" · sched-ext.rst 의 `SCX_OPS_SWITCH_PARTIAL` · sched(7) 의 `SCHED_IDLE`("lower even than a +19 nice value") · autogroup · "overrides the effect of autogrouping" · 쿠버네티스 "`cpu` limits are enforced by CPU throttling" · "The CPU request typically defines a weighting" · `sched.h` 의 `double_rq_lock`. 정답 · 바꾼 질문의 계산(14초 · 76.7 · 43.3 · 55.5% · 25 ms · 12.5%)도 다시 셈해 맞았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 09-address-space

본 것: `2-summary.md` 271줄 · `1-question.md` 19줄 · `3-answer.md` 92줄 · `4-study.md` 198줄(합 580줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:260 ~ 261 | 사실 | 근거 목록에서 `mm.rst` 줄에는 링크가 없고, `commoncap.c` · `sysctl/vm.rst` 줄 끝에 `…/arch/x86/x86_64/mm.html` 이 붙어 있었다 → `mm.html` 을 `mm.rst` 줄로 옮기고, `vm.rst` 줄에는 `https://docs.kernel.org/admin-guide/sysctl/vm.html` 을 붙임 | 링크가 가리키는 문서와 그 줄의 내용이 엇갈렸다. `mmap_min_addr` 는 `Documentation/admin-guide/sysctl/vm.rst` 에 있고(586줄), 128 TB · 64 PB 는 `x86_64/mm.rst` 에 있다. 두 주소 모두 200 으로 열린다. | 고침 |
| `4-study.md`:21 | 이해 | "앞 절에서 본 VMA 목록" → "앞의 지도 절에서 본 VMA 목록" | VMA 는 바로 앞 절(세그먼테이션)이 아니라 세 절 앞(실제 지도)에서 나온다. | 고침 |
| `2-summary.md`:57 | 이해 | "ASLR이다" → "ASLR(address space layout randomization — 영역의 위치를 실행마다 무작위로 바꾸는 보호 기법)이다" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:56 | 이해 | "별도 arena에서" → "별도 arena(할당기가 스레드들에 나눠 주는 힙 덩어리, 11번)에서" | 풀이 없이 나온 용어 · 풀이는 뒤 주제(11번)에 있다. | 고침 |
| `2-summary.md`:105 | 이해 | "유저 공간 TLS는" → "유저 공간 TLS(스레드 지역 저장소)는" | 이 글에서 풀이 없이 나온 줄임말. fsgs.rst: "The FS segment is commonly used to address Thread Local Storage (TLS)". | 고침 |
| `2-summary.md`:155 | 이해 | "`smaps_rollup`의 PSS로 본다" → "`smaps_rollup`의 PSS(공유 페이지를 함께 쓰는 프로세스 수로 나눠 센 실사용량)로 본다" | 풀이 없이 나온 줄임말(07번 263줄에도 풀이 없이 나온다 — 그쪽은 손대지 않았다). | 고침 |
| `3-answer.md`:64 | 구조 | 제안: 정답 6 의 "glibc 2.41까지는 가드가 `PROT_NONE` 매핑이라 스레드 스택 오버플로가 `SEGV_ACCERR`, 2.42+ · 6.13+ 는 `SEGV_MAPERR`"가 정리 글 본문에는 없고 근거 목록에만 있다 — 「리눅스가 주소 하나를 판정하는 법」의 예외 줄에 한 구절로 옮긴다. | 내용은 glibc 2.41 · 2.42 `allocatestack.c` 와 맞다(2.41 에는 `MADV_GUARD_INSTALL` 이 없고 2.42 의 `setup_stack_prot` 은 그것을 먼저 쓰고 실패하면 `PROT_NONE`). | 제안 |
| `2-summary.md`:270 | 사실 | CS:APP 3판 9.2 · 9.7.2 · 9.11 의 절 번호 | 책 원문을 열 수 없었다. | 확인하지 못함 |

- 대조해 맞은 것: `mm.rst` 의 `0000000000000000 … 00007fffffffefff ~128 TB` · 비정규 구멍 · "from 0.125 PB to 64 PB" · "48- and 57-bit virtual addresses" · mallopt(3) "The initial value of the threshold is 128*1024" 와 동적 조정 · proc_sys_kernel(5) `randomize_va_space` 2 = 힙까지 · `default VMSPLIT_3G`(`depends on X86_32`) · Microsoft "the default stack size is 1 MB" · OSTEP 13 의 세 목표 · 15 의 dynamic relocation · 16 의 32K/2K · 34K/3K · 28K/2K 와 "The term segmentation fault or violation arises from …" · fsgs.rst "The GS segment has no common use" · sigaction(2) 의 `SEGV_MAPERR` · `SEGV_ACCERR` · `SEGV_PKUERR` · madvise(2) `MADV_GUARD_INSTALL (since Linux 6.13)` · `cap_mmap_addr()` 의 `CAP_SYS_RAWIO` · `mm_mt` 가 v6.1 부터 · maple_tree.rst "a B-Tree data type which is optimized for storing non-overlapping ranges" · `expand_stack()` 은 v7.0 에서도 `mm/mmap.c` 에 있다(`expand_downwards` 는 `mm/vma.c`) · `ImplicitNullChecks` · `CreateCoredumpOnCrash true` · `os::abort` 의 `::abort()` · `vmError.cpp` 의 `os::abort(CreateCoredumpOnCrash)` 와 "# Problematic frame:" · Oracle 문서의 원인 목록.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 5 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 10-paging-and-tlb

본 것: `2-summary.md` 305줄 · `1-question.md` 19줄 · `3-answer.md` 85줄 · `4-study.md` 207줄(합 616줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `4-study.md`:62 | 이해 | 힌트 Q5 "앞 절에서 본 칸의 비트 하나로" → "앞에서 본 페이지 테이블 칸의 비트 하나로" | Q5 가 붙은 절(TLB)의 바로 앞 절은 요구 페이징이고, 거기의 present 는 pagemap 항목의 63번 비트다. 페이지 테이블 칸의 Present 비트는 두 절 앞(PTE에 든 것)에서 나온다. | 고침 |
| `2-summary.md`:105 | 이해 | "Rowhammer 공격 방지다" → "Rowhammer 공격(메모리 칸을 되풀이해 건드려 물리적으로 이웃한 칸의 비트를 뒤집는 공격) 방지다" | 풀이 없이 나온 이름. pagemap.rst: "Reason: information about PFNs helps in exploiting Rowhammer vulnerability." | 고침 |
| `2-summary.md`:168 | 이해 | "dTLB 미스를" → "dTLB(데이터 접근용 TLB) 미스를" | 풀이 없이 나온 줄임말. | 고침 |
| `3-answer.md`:29 | 구조 | 제안: 정답 3 의 넷째 경우("VMA 밖이라 애초에 매핑이 없는 주소")가 정리 글의 89줄(세 경우)과 정답의 요소에는 없다 — 정리 글에 넷째를 더하거나 정답에서 뺀다. | 틀린 말은 아니다(매핑이 없는 주소는 걸어 내려가도 Present 인 칸이 없다). 정리 글과 정답의 가짓수가 어긋난다. | 제안 |
| `2-summary.md`:304 | 사실 | CS:APP 3판 9.6 · 9.6.2 · 9.6.3 · 9.7.1 의 절 번호 | 책 원문을 열 수 없었다. | 확인하지 못함 |

- 대조해 맞은 것: `_PAGE_BIT_*`(0 · 1 · 2 · 3 · 4 · 5 · 6 · PSE 7 · PAT 7 "on 4KB pages" · GLOBAL 8 · PKEY 59 ~ · NX 63) · `PTRS_PER_PGD/PUD/PMD/PTE 512` · `P4D_SHIFT 39` · `PUD_SHIFT 30` · `PMD_SHIFT 21` · page_tables.rst 의 pfn · 접기 · "the *pte* is the lowermost page *table*, not a page table *entry*" · `struct mm_struct` 의 pgd · pagemap.rst 의 비트 55 · 56 · 63 과 4.2 의 PFN 가림 · `0x8180000000000000` = 비트 63 · 56 · 55 · transhuge.rst 의 두 이점("single page fault for each 2M virtual region … 512 times") · "will stall on allocation failure" · "may end up allocating more memory resources" · `flush_tlb_multi` · `TLB_NR_DYN_ASIDS 6` · `UseTransparentHugePages`("Use MADV_HUGEPAGE for large pages") · arm64 Kconfig 의 세 페이지 크기 · Redis 문서의 세 단계("causing the copy on write of almost the whole process memory")와 `echo never` — 5.8 이라는 판은 Redis 문서가 아니라 글이 커밋 3917c80280c9 로 댄 것이다(묶음 01 에서 확인) · PostgreSQL "Using huge pages reduces overhead …" · OSTEP 19(hardware- / software-managed · ASID) · 20(4MB · 20.4 Inverted Page Tables). 계산(4 MB · 512 GB · 8 MB · 4 GB · 80,000 · 160,000 · 2.89배 · 18.2% · 64 MB × 500 = 32 GB · 바꾼 질문의 1 MB · 3,200 MB · 32 KB · 262,144 대 512)도 다시 셈해 맞았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 02 의 합

- 본 줄: 3,175줄(주제 다섯 × 네 파일).
- 고친 것: 사실 1 · 질문정답 0 · 낡음 3 · 이해 15 · 문장 0. 제안 6 · 확인하지 못함 4(모두 CS:APP 의 절 번호).
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10 · 10 · 10)와 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: `notes-check.yml` 의 명령 넷 통과(검사기 테스트 335 · 동기화 스크립트 테스트 35 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check`).

### 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- 이 다섯 주제도 수치 · 소스 이름 · 판의 경계는 모두 맞았다. 어긋남은 **근거 목록의 링크가 옆 줄의 문서를 가리키는 꼴**(09)과 **밖의 문서가 그 사이 나뉜 꼴**(06 의 쿠버네티스 문서 — 절이 딴 쪽으로 옮겨졌다)에서 나왔다. 근거 목록은 줄마다 링크의 끝 경로와 그 줄의 문서 이름을 견준다.
- `4-study.md` 의 "앞 절에서 본 …"은 절의 차례를 세어 본다(09 · 10 에서 두세 절 앞을 가리켰다). 정답에만 있는 곁가지(06 의 `SA_ONSTACK` · 09 의 glibc 가드 · 10 의 넷째 경우)는 제안으로 남겼다.
- CS:APP 의 절 번호는 이 영역 내내 열지 못한다 — 주제마다 "확인하지 못함" 하나로 적는다. 쿠버네티스 · Redis 문서는 웹 쪽보다 저장소의 원본 글(`kubernetes/website` · `redis/docs`)이 글자 대조에 낫다.

### 다른 영역에 알릴 것 (묶음 02)

- 쿠버네티스의 "Termination of Pods"가 `pod-lifecycle` 에서 `pod-termination` 쪽으로 나뉘었다. `STOPSIGNAL` · 종료 절차를 `pod-lifecycle` 링크로 댄 다른 영역의 글(ops-patterns 의 graceful shutdown 등)이 있으면 같은 손질이 든다.

## 묶음 03 (11 ~ 15) — 2026-12-23

기준: 묶음 02 의 끝 02bec761(`origin/main` a6b11ef7 에서 갈라진 가지). 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처(리눅스는 v7.0 태그 — 글의 로컬 재현 환경과 같은 판):

- `mm/oom_kill.c` · `mm/util.c` · `mm/vmscan.c` · `mm/workingset.c` · `mm/mincore.c` · `mm/page-writeback.c` · `mm/fadvise.c` · `mm/Kconfig` · `fs/proc/base.c` · `fs/ext4/inode.c` · `include/linux/mm.h` · `mm_inline.h` · `mmzone.h` · `xarray.h` · `radix-tree.h` · `fs.h` · `include/uapi/linux/oom.h`
- 커널 문서(v7.0): `sysctl/vm.rst` · `cgroup-v2.rst` · `psi.rst` · `mm/overcommit-accounting.rst` · `mm/multigen_lru.rst` · `admin-guide/mm/multigen_lru.rst` · `core-api/xarray.rst`
- 판의 경계: 커밋 134fca9063ad("mm/mincore.c: make mincore() more conservative")는 v5.1 에 없고 v5.2 에 있다(GitHub compare 의 ahead / behind 로 확인).
- man7.org: mallopt(3) · malloc(3) · malloc_trim(3) · proc_buddyinfo(5) · posix_fadvise(2) · mlock(2) · tmpfs(5) · vmstat(8) · proc_pid_oom_score_adj(5) · proc_pid_oom_score(5) · proc_meminfo(5) · proc_sys_vm(5) · proc_pid_status(5) · mmap(2) · msync(2) · mincore(2) · open(2) · access(2) · lseek(2) · free(1)
- glibc 2.39 `malloc/malloc.c` · `malloc/arena.c` · `sysdeps/generic/malloc-machine.h` — OpenJDK 21(jdk21u) `Direct-X-Buffer.java.template` · `unsafe.cpp` · `VM.java` · `Bits.java` · `arguments.cpp` · `gc_globals.hpp` · `handshake.cpp`(master 도 같은 문장) — CPython 3.12 `Python/bytecodes.c`
- OSTEP 17 · 21 · 22 · 23 · 26장 PDF · HotSpot Glossary · Java 21 `java` 명령 문서 · Java SE 21 API(`MappedByteBuffer` · `ConcurrentHashMap`) · JLS 21 17장 · cppreference C "Memory model" · PostgreSQL "Transaction Isolation"(current) · 쿠버네티스 문서 원본(`assign-memory-resource.md`) · Kafka 4.1 Design · procps-ng `NEWS` · kernelnewbies Linux 4.20 · 6.1 · 파이썬 3.12 용어집 · Crossref 의 서지(Denning 1968)
- MySQL 8.4 "Buffer Pool"은 원문이 막혀(403) 요약 도구로 문장을 받아 대조했다("3/8 of the buffer pool is devoted to the old sublist" · "inserts it at the midpoint (the head of the old sublist)").
- 다시 돌린 실험(리눅스 7.0.0-44 · glibc 2.39 · gcc 13.3 · Node.js v18.19.1 · CPython 3.12.3 · OpenJDK 8u514): `malloc(100)` → `brk` 로 0x21000 늘림 · `malloc(200*1024)` → `mmap` 208896 · `free` 에 `munmap` · 256바이트 10만 개의 해제 방식별 RSS(28868 → 2312 kB 대 28864 kB 그대로) · double free 메시지와 exit 134 · ASan 의 heap-use-after-free · FIFO / CLOCK / LRU / OPT 폴트 수(9 · 10 / 9 · 10 / 10 · 8 / 7 · 6) · 캐시 49칸 looping 의 적중률(LRU · FIFO · CLOCK 0%, OPT 는 1만 번 접근에서 97.47%) · `-XX:MaxRAM` 200m · 400m · 1g · 4g 의 기본 최대 힙(100 · 126 · 256 · 1024 MiB) · 매핑 파일 절단 뒤 `p[200]=0` 과 SIGBUS(exit 135) · `mincore` 로 본 캐시 페이지 수(4096 → fsync 뒤 `FADV_DONTNEED` 0 → 앞 4 MiB 읽기 1056) · `counter++` 의 `mov` / `add` / `mov` 와 유실 · `lock addq` 대 `lock xadd` · TSan 보고 · `dis` 의 네 바이트코드 · Node 의 재고 1개 다섯 주문 모두 OK. 글의 값과 같았다(비결정적인 값은 범위 안 — 아래 14 · 15 의 줄 참조). `vmstat` · `/proc/pressure/memory` 의 찍은 값 · `oom_score` 733 · `/proc/meminfo` 의 값 · 두 목록 장난감 시뮬레이션은 다시 돌리지 않고 식과 읽기로 대조했다.

### 11-heap-allocation

본 것: `2-summary.md` 370줄 · `1-question.md` 19줄 · `3-answer.md` 98줄 · `4-study.md` 223줄(합 710줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:34 | 이해 | "프로세스 RSS가 안 줄어든다" → "프로세스 RSS(프로세스가 지금 물리 메모리에 올려 둔 양)가 안 줄어든다" | 이 영역에서 풀이 없이 쓰이던 줄임말이고 이 글의 중심 지표다. proc_pid_status(5): "VmRSS  Resident set size." | 고침 |
| `2-summary.md`:289 | 이해 | "AddressSanitizer를 켠다" → "AddressSanitizer(ASan — 컴파일할 때 `-fsanitize=address`로 메모리 접근마다 검사 코드를 넣어, 해제된 메모리를 읽고 쓰는 것 같은 잘못된 접근을 그 자리에서 멈추고 알리는 도구)를 켠다" | 뒤의 장애 절 · 핵심 문장 · 질문 8 · 9 의 정답이 "ASan"을 쓰는데 그 줄임말이 무엇인지 적은 곳이 없었다. 다시 돌린 재현이 첫 접근에서 `heap-use-after-free` 로 멈춘다. | 고침 |
| `2-summary.md`:306 | 이해 | "jemalloc·tcmalloc으로 바꿔 비교한다" → "jemalloc·tcmalloc 같은 다른 할당자로 바꿔 비교한다" | 풀이 없이 나온 이름. | 고침 |
| `4-study.md`:18 | 이해 | "앞 절의 `brk` 힙이" → "앞에서 본 `brk` 힙이" | `brk` 힙은 바로 앞 절(청크와 free list)이 아니라 두 절 앞(세 층의 할당자)에서 나온다. | 고침 |
| `2-summary.md`:358 | 사실 | CS:APP 3판 9.9 의 절 번호 | 책 원문을 열 수 없었다. | 확인하지 못함 |

- 대조해 맞은 것: mallopt(3) 의 `M_MMAP_THRESHOLD`("greater than or equal to … that can't be satisfied from the free list") · 동적 조정과 상한 `4*1024*1024*sizeof(long)` · "Dynamic adjustment of the mmap threshold is disabled if any of the M_TRIM_THRESHOLD, M_TOP_PAD, M_MMAP_THRESHOLD, or M_MMAP_MAX parameters is set" · trim 임계값이 "twice the dynamic mmap threshold" · `M_TOP_PAD` · `M_TRIM_THRESHOLD` 기본 128*1024 · `M_MXFAST` 기본 `64*sizeof(size_t)/4` · malloc_trim(3) "Since glibc 2.8 this function frees memory in all arenas and in all chunks with whole free pages" · glibc 2.39 의 `TCACHE_MAX_BINS 64` · `TCACHE_FILL_COUNT 7` · `NARENAS_FROM_NCORES`(64비트 × 8) · `DEFAULT_TOP_PAD`(`malloc.c` 는 `(0)`, `malloc-machine.h` 는 131072) · `no_dyn_threshold` · `HEAP_MAX_SIZE (2 * DEFAULT_MMAP_THRESHOLD_MAX)` · `heap_max_size` 의 `hp_pagesize * 4` · `sysmalloc` 의 `new_heap` 과 `heap->prev = old_heap` · `sysmalloc_mmap_fallback` · `malloc_printerr` 의 메시지 다섯 · 1537행의 bin 설명 · `MIN_LARGE_SIZE` · `MAX_PAGE_ORDER 10` · `config SLUB` 의 `def_bool y` 와 `SLUB_TINY` · proc_buddyinfo(5) · OSTEP 17(네 정책 · worst fit "most studies show that it performs badly" · buddy 의 "single bit" · 내부 단편화 · Bonwick 의 slab) · HotSpot Glossary 의 TLAB("bump a high-water mark") · `UNSAFE.allocateMemory(size)` · `Unsafe_AllocateMemory0` 의 `os::malloc(sz, mtOther)`. 계산(100만 × 4 KiB ≈ 4 GB · 0x21000 = 132 KiB · 208896 = 200 KiB + 4 KiB)과 바꾼 질문의 답(16 × 8 = 128 · 0x6000 XOR 0x1000 · 512바이트 5만 개에서 셋 중 둘을 풀면 trim 뒤에도 그대로 — 다시 돌려 27688 kB 그대로)도 맞았다.
- 문장 다듬기: 1줄 — `2-summary.md`:139 "RSS가 안 줄어드는 이유는 외부 단편화의 사용자 공간 판이다." → "RSS가 안 줄어드는 것은 외부 단편화가 사용자 공간에서 나타난 모습이다."
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 12-swapping-and-page-replacement

본 것: `2-summary.md` 316줄 · `1-question.md` 19줄 · `3-answer.md` 105줄 · `4-study.md` 198줄(합 638줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:312 | 사실 | 근거 목록의 `tmpfs(5) "pages ... can be swapped out"` → `tmpfs(5) "The filesystem can employ swap space when physical memory pressure demands it"` | 따옴표로 옮긴 문장이 지금의 tmpfs(5) 에 없다. 그 자리의 문장은 "The filesystem can employ swap space when physical memory pressure demands it." 이다. <https://man7.org/linux/man-pages/man5/tmpfs.5.html> | 고침 |
| `2-summary.md`:155 | 질문정답 | "100이면 두 I/O 비용을 같다고 본다" → "100이면 두 I/O 비용을 같다고 보고, 값이 낮을수록 스왑 I/O를 더 비싸게 본다" | 정답 10 과 `4-study.md` 의 정답의 요소(Q10 "값이 낮을수록 스왑을 비싸게 본다") · 바꾼 질문의 답이 이 문장에 기대는데 정리 글에 없었다. sysctl/vm.rst: "lower values signify more expensive swap IO, higher values indicates cheaper". <https://docs.kernel.org/admin-guide/sysctl/vm.html> | 고침 |
| `2-summary.md`:9 | 이해 | "… 디스크에 둔다"로 이 착각을 유지한다." → "… 디스크에 둔다"는 방법으로, 프로세스마다 메모리가 넉넉한 것처럼 보이게 한다." | "이 착각"이 가리키는 말이 앞에 없었다(앞 문장은 "합이 물리 메모리보다 클 수 있다"뿐이다). | 고침 |
| `2-summary.md`:214 | 이해 | "PSI의 `full`이" → "PSI(pressure stall information — task가 자원을 기다리느라 멈춘 시간을 재는 커널 통계, 08번)의 `full`이" | 이 글에서 풀이 없이 나온 줄임말(08번과 같은 풀이). | 고침 |
| `4-study.md`:25 | 이해 | "앞 절의 스래싱이" → "앞에서 본 스래싱이" | 스래싱 절과 이 절 사이에 「쓰이는 자료구조·알고리즘」이 끼어 있다. | 고침 |
| `2-summary.md`:115 | 구조 | 제안: "LRU와 OPT는 스택 성질이 있다 …(OSTEP 22)" — OSTEP 22 는 LRU 만 스택 성질의 예로 든다("LRU has what is known as a stack property [M+70]"). OPT 쪽의 근거(Mattson 외 1970)를 따로 달거나 괄호를 LRU 문장에만 붙인다. | OPT 가 스택 알고리즘이라는 말 자체는 틀리지 않았고 다시 돌린 시뮬레이션(7 → 6)과도 맞는다. Mattson 의 원문은 열지 않아 글을 고치지 않았다. | 제안 |

- 대조해 맞은 것: OSTEP 21.1 · 21.6 의 HW / LW · 22 의 use bit · "0% hit rate"(캐시 49 · 50페이지) · Belady 의 참조열과 "FIFO and Random (among others) clearly do not obey the stack property" · 22.11 의 thrashing · admission control · "some versions of Linux run an out-of-memory killer" · 22.12 의 scan resistance · ARC · 23.2 의 "a modified form of 2Q replacement" · `folio_is_file_lru` 주석("0 if @folio is a normal anonymous folio, a tmpfs folio or otherwise ram or swap backed folio") · `workingset.c` 의 "Double CLOCK lists"("Pages that are accessed multiple times on the inactive list are promoted") · `get_scan_count` 의 `cgroup_reclaim(sc) && !swappiness` → `SCAN_FILE` · `min_type` / `max_type` 와 `get_type_to_scan` · `mm/multigen_lru.rst` "Evictable pages are divided into multiple generations" · `lru_gen/enabled` 의 `0x0007` · `LRU_GEN_ENABLED` · sysctl/vm 의 swappiness(0 ~ 200 · 기본 60 · "At 0, the kernel will not initiate swap until …") · `watermark_scale_factor`("The default value of 10 means the distances between watermarks are 0.1%" · allocstall) · psi.rst("extended time in this state is considered to be thrashing") · posix_fadvise(2)("Requests to discard partial pages are ignored") · mlock(2) 의 `RLIMIT_MEMLOCK` · `CAP_IPC_LOCK` · vmstat(8) 의 `b` · `si` · `so` · kernelnewbies 6.1("an optional MGLRU memory management algorithm") · Belady 외 CACM 12:6, 1969 · Denning CACM 11(5), 1968(323 ~ 333쪽). 정답 5 의 FIFO 표(9 · 10)와 바꾼 질문의 답(CLOCK 의 희생 D · 캐시 99칸 0% · 9 GB 대 8 GB)도 다시 따라가 맞았다.
- 다시 돌릴 때 본 것: CLOCK 의 9 → 10 은 새 페이지를 use=1 로 넣는 구현에서 나온다(use=0 으로 넣으면 10 → 8). 글은 "이 시뮬레이션에서는"이라고 한정해 적었으므로 고치지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 13-oom-and-memory-limits

본 것: `2-summary.md` 296줄 · `1-question.md` 19줄 · `3-answer.md` 97줄 · `4-study.md` 223줄(합 635줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:195 | 이해 | "NMT는 JVM이 아는 native 영역 …" → "NMT(Native Memory Tracking — JVM이 스스로 쓴 native 메모리를 영역별로 세는 기능)는 JVM이 아는 native 영역 …" | 줄임말이 옵션 이름(`-XX:NativeMemoryTracking`)과 이어지지 않은 채 쓰였다. Java 21 `java` 문서: "Specifies the mode for tracking JVM native memory usage … summary: Tracks memory usage only by JVM subsystems, such as Java heap, class, code, and thread." | 고침 |
| `3-answer.md`:61 · 76 · 81 | 구조 | 제안: 정답에만 있는 곁가지 셋 — 정답 4 의 "`memory.oom.group` 의 그룹 kill 에서도 예외" · 정답 6 의 "`memory.stat` 의 `anon` 을 따로 본다" · 정답 7 의 "헬스 체크 실패 뒤 강제 종료". 앞의 둘은 정리 글에 한 구절씩 옮기고, 셋째는 빼거나 "종료 유예 시간 초과"에 합친다(헬스 체크 실패의 종료도 SIGTERM 뒤 유예를 넘겨야 SIGKILL 이다). | 앞의 둘은 cgroup-v2.rst 와 맞다("Tasks with the OOM protection (oom_score_adj set to -1000) are treated as an exception and are never killed"). 정답의 요소에는 들어 있지 않아 채점에는 걸리지 않는다. | 제안 |

- 대조해 맞은 것: `oom_badness` 의 `get_mm_rss_sum + MM_SWAPENTS + mm_pgtables_bytes / PAGE_SIZE` · `adj *= totalpages / 1000` · `OOM_SCORE_ADJ_MIN` 이면 `LONG_MIN` · 루트 보너스가 없음(v7.0 에도 없다 · man 에는 "root processes are given 3% extra memory"가 남아 있다) · `proc_oom_score` 의 `(1000 + badness * 1000 / (long)totalpages) * 2 / 3` 과 "[0, 2000] range" · `__oom_kill_process` 의 로그 형식과 `SIGKILL` · "Out of memory" / "Memory cgroup out of memory" · `__vm_enough_memory` 의 `pages > totalram_pages() + total_swap_pages` · `__set_oom_adj` 의 `oom_score_adj_min` 과 `CAP_SYS_RESOURCE` · proc_sys_vm(5) 의 `CommitLimit` 식 · overcommit-accounting.rst(세 모드 · "default is 50%" · "will not be killed while accessing pages but will receive errors on memory allocation" · 매핑별 비용) · cgroup-v2.rst("Going over the high limit never invokes the OOM killer and under extreme conditions the limit may be breached" · `memory.events` 의 `oom` · `oom_kill` · `memory.oom.group` · `memory.peak` · `memory.swap.max`) · proc_pid_oom_score_adj(5)(−1000 ~ +1000 · "+500 … roughly equivalent to allowing the remainder of tasks sharing the same system, cpuset, mempolicy, or memory controller resources to use at least 50% more memory") · Java 21 문서(`MaxRAMPercentage` 25 · `MinRAMPercentage` 50 · "A small heap is a heap of approximately 125 MB" · `MaxMetaspaceSize` "By default, the size isn't limited") · `VM.java` `saveProperties` 의 `Runtime.getRuntime().maxMemory()` · `arguments.cpp` 의 "Small physical memory" 갈래 · `MaxHeapSize` 기본 `ScaleForWordSize(96*M)` · `Bits.java` 의 `OutOfMemoryError` · 쿠버네티스 문서의 `reason: OOMKilled` · `exitCode: 137` · OSTEP 22.11. 계산(38.7 × 0.5 + 8.4 ≈ 27.7 · 80781816 / 27729884 ≈ 2.9 · (1000 + 100) × 2 / 3 ≈ 733 · 바꾼 질문의 51.2 GB · 12 GB · 333 · 867 · 2 GiB · 256 MiB)도 다시 셈해 맞았다.
- 다시 돌릴 때 본 것: 기본 최대 힙은 이 PC 의 OpenJDK 8u514(글은 8u504)로 돌려 글의 네 값과 같았다. `-XX:MaxRAM=249m` 은 126 MiB 로 나온다(50% 인 124.5 MiB 가 힙 정렬 단위로 올림된다) — 글의 "약 250MiB 미만이면 50%"는 "약"으로 한정돼 있어 고치지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 14-mmap-and-page-cache

본 것: `2-summary.md` 289줄 · `1-question.md` 19줄 · `3-answer.md` 84줄 · `4-study.md` 208줄(합 600줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:112 | 이해 | (없음) → "*flusher 스레드*: dirty 페이지를 디스크에 기록하는 커널의 백그라운드 스레드다(kernel.org sysctl/vm "background kernel flusher threads")." 한 줄을 더함 | 그림 · 본문 · 정답 4 가 "flusher"를 쓰는데 풀이가 없었다. sysctl/vm.rst: "the number of pages at which the background kernel flusher threads will start writing out dirty data" · "The kernel flusher threads will periodically wake up and write `old` data out to disk". | 고침 |
| `2-summary.md`:227 | 이해 | "sparse 파일의 구멍에" → "sparse 파일(크기만 잡혀 있고 디스크 블록이 아직 배정되지 않은 구간이 있는 파일)의 구멍에" | 풀이 없이 나온 용어. lseek(2): "subsequent reads of the data in the gap (a "hole") return null bytes ('\0') until data is actually written into the gap". | 고침 |
| `2-summary.md`:188 · `3-answer.md`:56 | 구조 | 제안: "(fsync 없이 바로 FADV_DONTNEED) … 2048 / 4096"은 돌릴 때마다 달라진다 — 다시 돌린 네 번은 2048 · 2560 · 2048 · 0 이었다. 출력 아래에 "남는 수는 그 사이 기록이 얼마나 끝났느냐에 달려 돌릴 때마다 다르다"를 한 줄로 적고 값을 범위로 바꾼다(이 저장소의 규칙: 비결정적 값은 여러 번 돌린 범위로). | 글의 실험 기록이라 고치지 않았다. `mm/fadvise.c` 의 `POSIX_FADV_DONTNEED` 는 먼저 `filemap_flush_range()` 로 기록을 걸고 나서 버리고, posix_fadvise(2) 는 "The implementation may attempt to write back dirty pages in the specified region, but this is not guaranteed. Any unwritten dirty pages will not be freed."라고 적는다. 정답의 풀이("기록이 끝난 일부만 버려진 것")는 이와 맞다. | 제안 |
| `2-summary.md`:275 | 사실 | CS:APP 3판 9.8 의 절 번호 | 책 원문을 열 수 없었다. | 확인하지 못함 |

- 대조해 맞은 것: mmap(2) 의 `MAP_SHARED` · `MAP_PRIVATE`("Create a private copy-on-write mapping") · SIGBUS("Attempted access to a page of the buffer that lies beyond the end of the mapped file") · 끝 페이지의 0 채움 · msync(2) "Without use of this call, there is no guarantee that changes are written back before munmap(2) is called" · open(2) `O_DIRECT`("Try to minimize cache effects") · `struct address_space` 의 `struct xarray i_pages` · `XA_CHUNK_SHIFT`(`CONFIG_BASE_SMALL` 이 아니면 6) · `#define radix_tree_root xarray` · kernelnewbies 4.20 의 XArray · OSTEP 23.2("kept in a page cache hash table" · 2Q · 백그라운드 기록) · `page-writeback.c` 의 기본값 넷(10 · 20 · `5 * 100` · `30 * 100`)과 "force the caller to wait once crossing the (background_thresh + dirty_thresh) / 2" · sysctl/vm 의 `dirty_ratio`("a process which is generating disk writes will itself start writing out dirty data") · "The total available memory is not equal to total system memory" · `can_do_mincore` 와 `memset(vec, 1, pages)` · mincore(2) 에 그 조건이 없음 · free(1)(`buff/cache` = buffers + cache · cache = "page cache and slabs (Cached and SReclaimable)" · `available` 은 3.14 부터 · `used` = "total - available") · procps-ng NEWS 4.0.1 "Used memory is Total - Available" · `vmf_fs_error` 의 "-ENOSPC, -EDQUOT, -EIO ..." → `VM_FAULT_SIGBUS` · `ext4_page_mkwrite` 의 `ret = vmf_fs_error(err)` · `handshake.cpp` 의 "a fault occurred in an unsafe memory access operation" · `MappedByteBuffer` "remain valid until the buffer itself is garbage-collected" · Kafka Design("this cache will stay warm even if the service is restarted" · "sendfile is not used when SSL is enabled"). 계산(free 출력의 37775 − 3166 = 34609 · 1 MiB / 4 KiB = 256 · 바꾼 질문의 16,384번 · 2048 · 9.6 GB)도 맞았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 15-race-conditions

본 것: `2-summary.md` 297줄 · `1-question.md` 19줄 · `3-answer.md` 89줄 · `4-study.md` 193줄(합 598줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:108 | 이해 | (없음) → "*happens-before*: 언어 명세가 정한 "먼저 일어남" 순서다. 한 스레드가 뮤텍스를 푼 일은 다른 스레드가 그 뮤텍스를 그 뒤에 잡는 일보다 happens-before다(cppreference "Memory model", JLS 17.4.5). 그래서 같은 락으로 감싼 접근끼리는 순서가 정해져 data race가 아니다." 한 줄을 더함 | data race 의 정의와 질문 5 의 정답이 이 낱말에 기대는데 풀이가 없었다. cppreference: "mtx_unlock is synchronized-with, and therefore, happens-before mtx_lock of the same mutex by another thread, which makes it possible to use mutex locks to guard against data races" · JLS 17.4.5: "An unlock on a monitor happens-before every subsequent lock on that monitor." | 고침 |
| `2-summary.md`:89 | 이해 | "GIL 양보 요청(eval breaker)을" → "GIL(한 번에 한 스레드만 바이트코드를 실행하게 하는 인터프리터의 잠금, 원고 §12) 양보 요청(eval breaker)을" | 풀이 없이 나온 줄임말. 파이썬 3.12 용어집: "The mechanism used by the CPython interpreter to assure that only one thread executes Python bytecode at a time." | 고침 |
| `2-summary.md`:227 | 이해 | "TSan은" → "TSan(ThreadSanitizer)은" | 줄임말이 위의 명령 · 출력의 이름과 이어지지 않았다. | 고침 |
| `4-study.md`:66 | 이해 | 힌트 Q7 "앞 절의 틈은" → "앞에서 본 검사와 행동 사이의 틈은" | "틈"은 바로 앞 절(경계를 찾는다)이 아니라 세 절 앞(check-then-act)에서 나온 말이다. | 고침 |
| `2-summary.md`:210 | 구조 | 제안: TSan 명령 아래에 "gcc 13 의 libtsan 은 주소 무작위화 비트가 큰 커널에서 `FATAL: ThreadSanitizer: unexpected memory mapping` 으로 끝날 수 있다 — `setarch -R ./counter_tsan 0` 으로 돌린다"를 한 줄 더한다. | 이 PC(리눅스 7.0.0-44 · gcc 13.3)에서 글의 명령 그대로는 스무 번 가운데 열여섯 번이 그 FATAL 로 끝났고, `setarch -R` 로는 글과 같은 꼴의 보고가 나왔다. 글의 실험 기록이고 원인을 1차 출처로 대지 못해 고치지 않았다. | 제안 |
| `2-summary.md`:147 | 구조 | 제안: "(커리큘럼 🔧 칸도 비어 있다)"를 뺀다. | 학습자가 볼 수 없는 표(커리큘럼)의 칸을 가리키는 말이고, 이 저장소의 규칙(cs = 지식 본문만)과 맞지 않는다. 내용을 지우는 일이라 고치지 않았다. | 제안 |

- 대조해 맞은 것: OSTEP 26.4 와 Figure 26.7 · "race condition (or, more specifically, a data race)" · 네 용어의 정의 · [NM92] 의 "this chapter (and the next few), we focus on data races" · cppreference("has a data race unless either both conflicting evaluations are atomic operations [or] one of the conflicting evaluations happens-before another" · "If a data race occurs, the behavior of the program is undefined") · JLS 17.4.5 "When a program contains two conflicting accesses (§17.4.1) that are not ordered by a happens-before relationship, it is said to contain a data race" · 17.4.3 "Sequential consistency and/or freedom from data races still allows errors arising from groups of operations that need to be perceived atomically and are not" · access(2) 의 "creates a security hole" · open(2) 의 `O_EXCL` 과 NFS 문단(NFSv3 · 커널 2.6 · `link(2)` 대안) · PostgreSQL 13.2.1 "The search condition of the command (the WHERE clause) is re-evaluated to see if the updated version of the row still matches" · `ConcurrentHashMap` 의 "except that the action is performed atomically" · "The entire method invocation is performed atomically" · CPython 3.12 `bytecodes.c`(`RESUME` 은 `eval_breaker` 를 직접 읽고, `CHECK_EVAL_BREAKER()` 는 `JUMP_BACKWARD` 와 `CALL` 계열 열둘에 있다). 바꾼 질문의 답(재고 2 · 주문 4 → 모두 OK · 재고 1 — 다시 돌려 같음 · UPDATE 의 1 · 1 · 0)도 맞았다.
- 다시 돌릴 때 본 것: 반복 1000번 × 200회의 정답 수는 187(글은 194) — 비결정적인 값이고 "대부분 맞는다"는 결론은 같다.
- 문장 다듬기: 1줄 — `2-summary.md`:9 "**누가 언제 실행됐는지**에 달라진다." → "**누가 언제 실행됐는지**에 따라 달라진다."
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.

### 묶음 03 의 합

- 본 줄: 3,181줄(주제 다섯 × 네 파일).
- 고친 것: 사실 1 · 질문정답 1 · 낡음 0 · 이해 14 · 문장 2. 제안 5 · 확인하지 못함 2(모두 CS:APP 의 절 번호).
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10 · 10 · 10)와 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: `notes-check.yml` 의 명령 넷 통과(검사기 테스트 335 · 동기화 스크립트 테스트 35 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check`).

### 다음 묶음이 알아야 할 것 (묶음 03 뒤)

- 이 다섯 주제도 수치 · 소스 이름 · 식은 모두 맞았다. 어긋남은 **근거 목록에 따옴표로 옮긴 man 문장이 원문에 없는 꼴**(12 의 tmpfs(5))과 **정답의 요소가 정리 글에 없는 문장에 기대는 꼴**(12 의 swappiness)에서 나왔다. 근거 목록의 따옴표 문장은 하나씩 원문에서 찾아본다.
- `4-study.md` 의 "앞 절"은 정리 글의 차례로 센다 — 학습에 적지 않은 절(「쓰이는 자료구조·알고리즘」 · 적용의 다른 소절)이 사이에 끼면 "앞 절"이 아니다(11 · 12 · 15).
- 실험 기록 가운데 비결정적인 값(14 의 `FADV_DONTNEED` 뒤 남는 수 · 15 의 정답 횟수)은 다시 돌리면 다르게 나온다 — 고치지 않고 제안으로 남겼다. gcc 13 의 TSan 은 이 PC 에서 `setarch -R` 없이는 대개 FATAL 로 끝난다(뒤 주제의 TSan 재현에도 같다). 이 PC 의 JDK 는 8u514 다.

## 묶음 04 (16 ~ 20) — 2026-12-23

기준: `origin/main` a6b11ef7. 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처:

- OSTEP 28 · 29 · 30 · 31 · 32장과 부록 D 의 PDF(절 번호 · 그림 번호 · 인용 문장을 글자로 찾았다).
- man7.org: futex(7) · futex(2) · FUTEX_WAIT(2const) · FUTEX_WAKE(2const) · FUTEX_LOCK_PI(2const) · pthread_spin_init(3) · sem_overview(7) · sem_wait(3) · sem_post(3) · sem_getvalue(3) · flock(2) · ps(1) · signal-safety(7) · proc_loadavg(5) · sched(7)
- POSIX.1-2024: `pthread_cond_wait`(`pthread_cond_clockwait` · `pthread_cond_timedwait` 와 한 쪽) · `pthread_cond_signal` · `pthread_mutex_lock` · `sem_post` · `pthread_mutexattr_setprotocol`
- 리눅스 v7.0 태그: `Documentation/locking/mutex-design.rst` · `lockdep-design.rst` · `rt-mutex-design.rst` · `kernel/locking/qspinlock.c` · `lockdep.c` · `kernel/futex/core.c` · `waitwake.c` · `mm/filemap.c` · `mm/rmap.c` · `fs/proc/array.c`
- glibc 2.39: `sysdeps/nptl/lowlevellock.h`(master 도 같은 `__lll_unlock`) · `nptl/lowlevellock.c` · `nptl/pthread_mutex_lock.c` · `sysdeps/nptl/pthread.h`
- OpenJDK: jdk21u 와 master 의 `x86.ad`(`onspinwait`) · `os_linux.cpp`(`os::set_native_priority`) · jdk21u `threadService.cpp` · master `ArrayBlockingQueue.java` — Java SE 21 API(`ReentrantLock` · `Thread` · `Condition` · `Object` · `Semaphore` · `ThreadMXBean`)와 Java SE 25 의 `ThreadMXBean`
- EWD 623 전사본 · Lu 외(ASPLOS 2008) PDF · Jones 와 Reeves 의 Mars Pathfinder 글 · google/sanitizers 위키 "ThreadSanitizerAlgorithm" · felixcloutier 의 `PAUSE` · `XADD`
- PostgreSQL 문서(current = 19: 13.3.4 · 19.11 · 19.12 · 9.28 · 부록 A)와 17 · 18 의 같은 쪽 · 저장소 master 의 `src/backend/storage/lmgr/README` · `deadlock.c`
- Spring Framework main: `sql-error-codes.xml` · `SQLErrorCodeSQLExceptionTranslator` · `SQLExceptionSubclassTranslator` · `SQLStateSQLExceptionTranslator` · `JdbcAccessor` · `DeadlockLoserDataAccessException` · `CannotAcquireLockException`
- MySQL 8.4 문서(17.7.5 · 17.7.5.2 · `innodb_lock_wait_timeout` · 서버 오류 목록의 1205 · 1213)는 원문이 막혀 요약 도구로 문장을 받아 대조했다("InnoDB tries to pick small transactions to roll back, where the size of a transaction is determined by the number of rows inserted, updated, or deleted" · "has reached a limit of 200" · "the current statement is rolled back (not the entire transaction)" · "even if your application logic is correct, you must still handle the case where a transaction must be retried").
- 다시 돌린 실험(리눅스 7.0.0-44 · glibc 2.39 · gcc 13.3): 뮤텍스를 다투는 작업 스레드 넷과 join 만 하는 메인 스레드의 문맥 전환 수(작업 스레드의 `status` 는 자발적 전환 약 2만 3천 ~ 2만 7천, 프로세스의 `status` 는 2) · 조건 변수와 세마포어 대기의 `strace`(`FUTEX_WAIT_BITSET_PRIVATE|FUTEX_CLOCK_REALTIME` 로 잠들고 `FUTEX_WAKE_PRIVATE` 로 깨운다 — 글과 같다). JDK 21 로 돌린 글의 실험(스레드 덤프 · `Semaphore` · `findDeadlockedThreads`)은 다시 돌리지 못해 문서와 소스로 읽어 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

### 16-locks-and-spinlocks

본 것: `2-summary.md` 322줄 · `1-question.md` 18줄 · `3-answer.md` 102줄 · `4-study.md` 207줄(합 649줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:223 · 241 · `3-answer.md`:80 · `4-study.md`:152 | 사실 | "`/proc/<pid>/status`의 `voluntary_ctxt_switches`는 거의 안 오르고 …" · `grep ctxt /proc/<pid>/status` → 작업 스레드는 `/proc/<pid>/task/<tid>/status`로 본다는 것과 "`/proc/<pid>/status`는 메인 스레드 하나의 값"이라는 것을 네 곳에 밝힘(근거 목록에 `fs/proc/array.c` 한 줄을 더함) | `fs/proc/array.c` 의 `task_context_switch_counts()` 는 그 태스크 하나의 `p->nvcsw` · `p->nivcsw` 만 찍는다. 다시 돌린 실험에서 뮤텍스를 다투는 작업 스레드는 자발적 전환이 2만 번대였는데 프로세스의 `status` 는 2였다. 락을 다투는 쪽은 대개 작업 스레드라 글의 명령대로 보면 두 경우가 구분되지 않는다. 20번 글은 이미 같은 사실을 적고 있다. | 고침 |
| `2-summary.md`:150 | 이해 | "스피너들은 MCS 락으로 줄을 세운다." → "스피너(돌며 기다리는 스레드)들은 MCS 락(대기자를 연결 리스트로 줄 세우는 스핀락, 아래 「쓰이는 자료구조·알고리즘」)으로 줄을 세운다." | 두 낱말이 풀이보다 먼저 나왔다(풀이는 열아홉 줄 뒤). mutex-design.rst: "The mutex spinners are queued up using MCS lock". | 고침 |
| `2-summary.md`:230 | 이해 | (없음) → "`wchan`은 스레드가 잠들어 있는 커널 함수의 이름이다(ps(1))." 한 줄을 더함 | 진단 명령 · 장애 절 · 정답 7 이 `wchan` 을 쓰는데 풀이가 없었다. ps(1): "name of the kernel function in which the process is sleeping." | 고침 |
| `1-question.md`:11 | 구조 | 제안: 질문 7 의 "`/proc/<pid>/status`"를 "`/proc/<pid>/task/<tid>/status`"로 바꾼다. | 위의 사실과 같은 까닭. 질문의 글은 그대로도 풀 수 있어(정리 글과 정답이 어느 파일을 볼지 밝힌다) 고치지 않았다. 질문의 글을 따라 쓴 `4-study.md`:89 · 199 도 그때 함께 바꾼다. | 제안 |

- 대조해 맞은 것: OSTEP 28.4 ~ 28.16 의 절 번호와 그림 28.10("the high bit of the integer … and the number of waiters") · "ticket lock, as introduced by Mellor-Crummey and Scott" · "it only spins once; a generalization of this could spin in a loop" · 32.3 의 "Mutual Exclusion" 소절과 `AtomicIncrement` · 29.1 approximate counter · 29.4 hash table — futex(7) "Futex operation occurs entirely in user space for the noncontended case" · futex(2) 의 32비트 · 4바이트 정렬 · `FUTEX_PRIVATE_FLAG (since Linux 2.6.22)` · FUTEX_WAIT(2const) "The purpose of the comparison with the expected value is to prevent lost wake-ups" 와 `EAGAIN` · FUTEX_WAKE(2const) "No guarantee is provided about which waiters are awoken" · pthread_spin_init(3) NOTES 의 네 문장 — glibc 의 상태 0 / 1 / >1 · `__lll_lock_wait` 의 `atomic_exchange_acquire (futex, 2)` · `__lll_unlock` 의 `atomic_exchange_release (__futex, 0)` 과 `__oldval > 1` · ADAPTIVE 의 `exp_backoff` · `max_cnt` — mutex-design 의 fastpath · midpath · slowpath 와 "cacheline bouncing" · `qspinlock.c` 의 "to make it fit the 4 bytes" · v7.0 의 `futex_hash()` · `futex_do_wait()` — `ReentrantLock` 의 "often much slower" · "does not honor the fairness setting" · `tryLock(0, TimeUnit.SECONDS)` · `Thread.onSpinWait` · `x86.ad` 의 `match(OnSpinWait)` → `pause`(jdk21u · master).
- 다시 돌리지 않은 것: 처리량 · CPU 시간 표와 futex 호출 수(비결정적인 값 — 글이 "예시"로 적었다).
- 문장 다듬기: 2줄 — `2-summary.md`:26 "(락 경합에 의한 처리량 역전, …)" → "(락 경합으로 처리량이 역전된다, …)" · `2-summary.md`:268 "스레드별 카운터 후 합산, `LongAdder`, 샤딩한다." → "스레드별 카운터로 세어 나중에 합치거나, `LongAdder`를 쓰거나, 샤딩한다(데이터를 여러 조각으로 나눠 조각마다 따로 잠근다)."
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 17-condition-variables-and-monitors

본 것: `2-summary.md` 318줄 · `1-question.md` 18줄 · `3-answer.md` 92줄 · `4-study.md` 182줄(합 610줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:166 | 이해 | "**원형 버퍼(bounded buffer)** — 생산자/소비자의 공유 버퍼다." → "**원형 버퍼** — 생산자/소비자의 공유 버퍼(bounded buffer, 크기가 정해진 버퍼)를 배열 하나로 만든 것이다." | 괄호의 영어가 앞 낱말의 뜻이 아니었다(bounded buffer 는 "크기가 정해진 버퍼"이고 원형 버퍼는 그것을 만드는 한 가지 꼴이다). OSTEP 30.2 의 제목이 "The Producer/Consumer (Bounded Buffer) Problem"이고 그림 30.13 이 `fill_ptr = (fill_ptr + 1) % MAX` 다. | 고침 |
| `2-summary.md`:312 | 이해 | "락 없이 호출 시 에러 또는 UB" → "락 없이 호출 시 에러 또는 정의되지 않은 동작" | 풀이 없이 나온 줄임말(본문은 "정의되지 않은 동작"이라고 쓴다). | 고침 |
| `1-question.md`:5 | 구조 | 제안: 질문 1 의 "큐가 빌 때까지 기다리기"를 "큐에 원소가 생길 때까지 기다리기"로 바꾼다. | 정리 글과 정답은 소비자가 "큐가 비어 있지 않을 때까지" 기다리는 경우를 다룬다("큐를 채워 줄 생산자가 락을 잡지 못한다"). 묻는 것(락만으로 기다리는 두 방법)은 그대로 풀 수 있어 질문의 글은 고치지 않았다. | 제안 |

- 대조해 맞은 것: POSIX 의 "shall behave as if it were issued after the about-to-block thread has blocked" · "there is always a Boolean predicate" · "Spurious wakeups … may occur" · "shall have no effect" · "unblock at least one" · RATIONALE "Multiple Awakenings by Condition Signal" 과 "more robust" · "If no clock attribute has been set, the default shall be CLOCK_REALTIME" · 락 없이 부를 때 "an error (for PTHREAD_MUTEX_ERRORCHECK and robust mutexes) or undefined behavior (for other mutexes)" — OSTEP 그림 30.3 ~ 30.5 · 30.11 · 30.12 · 30.13 · 30.14 · "Virtually every system ever built employs Mesa semantics" · covering condition([LR80]) · 부록 D "Monitors (Deprecated)" · [H74] 의 CACM 17:10 — JLS 17.1 · 17.2 · `Object.notify` 의 "The choice is arbitrary" · `Object.wait` 의 "recommended approach" · `Condition` 의 "should always be waited upon in a loop" · "assumed to hold the lock" · `ArrayBlockingQueue` 의 `notEmpty` · `notFull` 과 `while (count == items.length) notFull.await()`.
- 다시 돌린 것: 조건 변수 대기와 깨우기의 futex 호출이 글과 같다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 18-semaphores

본 것: `2-summary.md` 275줄 · `1-question.md` 18줄 · `3-answer.md` 110줄 · `4-study.md` 201줄(합 604줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:8 | 이해 | "permit을 두 개 쓴다" → "permit(세마포어가 내주는 통과 허가 — 값 1이 permit 하나다)을 두 개 쓴다" | 글 전체가 쓰는 낱말인데 풀이가 없었다. Java SE `Semaphore`: "Conceptually, a semaphore maintains a set of permits." | 고침 |

- 대조해 맞은 것: OSTEP 그림 31.2 의 두 정의 · "the value of the semaphore, when negative, is equal to the number of waiting threads" · 31.1 각주의 P / V 어원 · 그림 31.11 · 31.12 · 31.6 의 "this is how Dijkstra himself solved the problem" · 31.7 "a form of admission control" · 31.8 "matches the current Linux implementation" — sem_overview(7)("never allowed to fall below zero" · 커널 지속성 · `/dev/shm` 의 `sem.somename`) · sem_getvalue(3) "Linux adopts the former behavior" · sem_post(3) `EOVERFLOW` · sem_wait(3) 예제의 `EINTR` 재시도 · signal-safety(7) 목록의 `sem_post` · POSIX "The sem_post() function shall be async-signal-safe" · flock(2) "when all such file descriptors have been closed" — `Semaphore` 의 "no notion of ownership" · "deadlock recovery" · "There is no requirement that a thread that releases a permit must have acquired that permit" · "initialized as fair" · 시간 제한 없는 `tryAcquire` 의 barging · `ThreadMXBean` 의 "object monitors or ownable synchronizers".
- 바꾼 질문의 답을 다시 계산했다: 초깃값 1 에 A · B · C 가 wait 하면 Dijkstra식 값은 −2 · `Semaphore(10)` 에 release 세 번이면 13.
- 다시 돌린 것: 값 0 인 `sem_wait` 와 `sem_post` 의 futex 호출이 글과 같다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 19-deadlock

본 것: `2-summary.md` 325줄 · `1-question.md` 19줄 · `3-answer.md` 125줄 · `4-study.md` 225줄(합 694줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:186 · 244 · 324 | 사실 | "Spring JDBC는 MySQL 1213, PostgreSQL 40P01을 `DeadlockLoserDataAccessException`으로 바꾼다" · "Spring이면 `DeadlockLoserDataAccessException`" → 그 변환은 오류 코드 변환기(`SQLErrorCodeSQLExceptionTranslator`)의 것이고, 6.0부터의 기본 변환기(`SQLExceptionSubclassTranslator`)는 6.0.3부터 SQLSTATE 40001 을 `CannotAcquireLockException`, 그 밖의 40 계열을 `PessimisticLockingFailureException`으로 바꾼다고 밝힘(처음에는 "6.0부터"로 적었다가 판을 바로잡음) | `JdbcAccessor.getExceptionTranslator()` 는 사용자가 둔 `sql-error-codes.xml` 이 있을 때만 오류 코드 변환기를 쓰고 아니면 `new SQLExceptionSubclassTranslator()` 다("serves as the default translator as of 6.0"). 그 변환기와 뒤를 받는 `SQLStateSQLExceptionTranslator` 는 `indicatesCannotAcquireLock`("40001") 이면 `CannotAcquireLockException`, 아니면 `PessimisticLockingFailureException` 을 돌려준다. 글의 원래 문장대로 `DeadlockLoserDataAccessException` 만 잡으면 기본 설정에서는 잡히지 않는다. 태그끼리 견주면 v6.0.0 ~ v6.0.2 의 두 변환기는 `ConcurrencyFailureException` 을 돌려주고, 위의 갈림은 v6.0.3 부터 있다. <https://github.com/spring-projects/spring-framework/blob/main/spring-jdbc/src/main/java/org/springframework/jdbc/support/JdbcAccessor.java> | 고침 |
| `2-summary.md`:210 · 319 | 낡음 | "PostgreSQL 9.27 시스템 정보 함수" → "PostgreSQL 19 문서의 9.28 시스템 정보 함수, 17·18 문서에서는 9.27"(처음에는 "18까지는 9.27"로 적었다가 바로잡음) | 글의 링크는 `docs/current/` 인데 지금의 current(19)에서 그 절은 "9.28. System Information Functions and Operators"다(17 · 18 은 9.27, 13 ~ 16 은 9.26, 10 ~ 12 는 9.25). 13.3.4 · 19.11 · 19.12 는 19 에서도 같은 번호다. <https://www.postgresql.org/docs/current/functions-info.html> | 고침 |
| `2-summary.md`:60 | 이해 | "교착은 WFG에 사이클이 있을 때" → "교착은 WFG(wait-for 그래프)에 사이클이 있을 때" | 풀이 없이 나온 줄임말. lmgr README: "There is a deadlock condition if and only if the WFG contains a cycle". | 고침 |

- 대조해 맞은 것: OSTEP 그림 32.6 · 32.7 · 네 조건([C+71]) · 주소 순서(`if (m1 > m2)`) · "partial lock ordering can be seen in the memory mapping code" · 임베디드 한정과 "can limit concurrency" · "if an OS froze once a year" — EWD 623 의 `cap` · `loan` · `need` · `claim` · `cash` 와 예(`cap = 4, need[0] = need[1] = 3, loan[0] = loan[1] = 2, cash = 0`) · "an example of a method for deadlock prevention" — POSIX `pthread_mutex_lock` 의 Relock 열(NORMAL = deadlock · ERRORCHECK = error returned · DEFAULT = undefined behavior†)과 "may fail … [EDEADLK] A deadlock condition was detected" — glibc `pthread_mutex_lock.c` 의 "POSIX requires that pthread_mutex_lock deadlocks for normal mutexes" · `pthread.h` 의 `PTHREAD_MUTEX_DEFAULT = PTHREAD_MUTEX_NORMAL` — v7.0 `mm/filemap.c` 의 "Lock ordering:"(`i_mmap_rwsem` → `private_lock` → `swap_lock`) · `mm/rmap.c` "Lock ordering in mm:" · `lockdep.c` 의 경고 문장 · lockdep-design "two locks can not be taken in inverse order" — PostgreSQL 13.3.4 의 세 문장 · `deadlock_timeout` 풀이 · `lock_timeout` "A value of zero (the default) disables the timeout" · `pg_blocking_pids` · `40P01 deadlock_detected` · `deadlock.c` 의 `FindLockCycleRecurse` 와 `"Process %d waits for %s on %s; blocked by process %d."` — MySQL 의 문장들(위 공통 출처) — `ThreadMXBean` "Cycles that include virtual threads are not found by this method"(21 · 25) · `threadService.cpp` 의 "Found one Java-level deadlock:" · `sql-error-codes.xml` 의 `deadlockLoserCodes`(MySQL `149,1213` · PostgreSQL `40P01`) · `DeadlockLoserDataAccessException` 의 `@Deprecated(since = "6.0.3")`.
- 은행원 알고리즘의 예와 바꾼 질문의 답을 다시 계산했다(cash 3 · claim [5, 2, 4] → P1 · P0 · P2 · P0 의 요청 뒤에는 cash 1 로 불안전 · P1 의 요청 뒤에는 claim [5, 0, 4] 로 안전).
- 고치지 않은 것: 근거 목록의 "[api-design/03-stock-deduct]"는 링크의 폴더(`24-case-stock-deduct`)와 번호가 다르지만, 그 영역의 색인이 쓰는 과제의 원래 번호다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 20-concurrency-bugs

본 것: `2-summary.md` 314줄 · `1-question.md` 18줄 · `3-answer.md` 85줄 · `4-study.md` 176줄(합 593줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:141 | 사실 | `(Mike Jones, "What really happened on Mars?", 1997)` → `(Mike Jones, "What really happened on Mars Rover Pathfinder", 1997)` | Jones 의 글의 제목은 "What really happened on Mars Rover Pathfinder"이고 "What really happened on Mars? -- Authoritative Account"는 Reeves 의 글이다(같은 글의 근거 목록은 바르게 적었다). <https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html> | 고침 |
| `2-summary.md`:230 | 이해 | "드물게 NPE가 난다." → "드물게 NPE(`NullPointerException`)가 난다." | 제목과 본문이 줄임말을 먼저 쓰고 풀어 쓴 이름은 네 줄 뒤에 나온다. | 고침 |
| `2-summary.md`:253 | 이해 | "(지수 백오프 + 지터)" → "(지수 백오프 + 지터 — 지연 시간에 섞는 무작위 값)" | 풀이 없이 나온 낱말. | 고침 |
| `2-summary.md`:125 | 이해 | "(OSTEP 28장 aside)" → "(OSTEP 28장의 곁글(aside) "More Reason To Avoid Spinning: Priority Inversion")" | 원어 낱말이 풀이 없이 쓰였다. 그 곁글은 28.14 안에 있고 해법 셋(스핀락을 피한다 · priority inheritance · "ensure all threads have the same priority")이 글과 같다. | 고침 |
| `2-summary.md`:109 · 253 · `3-answer.md`:57 · `4-study.md`:104 | 구조 | 제안: "약 16분의 1" · "약 16배"를 "약 17배"로 바꾼다. | 표의 수로 계산하면 (321,492 + 334,862) ÷ (19,075 + 20,515) = 16.6 이다. "약"으로 한정돼 있고 네 곳이 같은 수를 써서 고치지 않았다. | 제안 |

- 대조해 맞은 것: Lu 외의 Findings (1) 97% · (2) 32% · (3) 96%("guaranteed to manifest if certain partial order between 2 threads is enforced") · (4) 22% · (5) 66% · (7) 97% · 105 = 74 + 31 · "72 out of 74" — OSTEP 그림 32.1 ~ 32.5 와 두 정의의 인용 · "one could add a random delay" · 31.5 의 "for readers to starve writers" — rt-mutex-design 의 "Unbounded Priority Inversion" · "PI chain" · waiters rbtree · `pi_waiters` — futex(2) "Priority-inheritance futexes" 의 "transitive" — sched(7) 의 "a factor of 1.25" · `RLIMIT_RTPRIO` — `os::set_native_priority` 의 `if (!UseThreadPriorities || ThreadPriorityPolicy == 0) return OS_OK;`(jdk21u · master) — Reeves 의 `bc_dist` · `bc_sched` · ASI/MET · `select()` 의 "wait list" · Jones 의 "a few days into the mission" · "watchdog timer" · "spacecraft replica … with tracing turned on" · "changed the values of these variables from FALSE to TRUE" · "one or two system resets had occurred in their months of pre-flight testing" · "it was probably caused by a hardware glitch" — 위키의 `HappensBefore` — `task_context_switch_counts()`.
- 표의 수를 다시 계산했다: 성공 39,590(약 4만) · 재시도 1,937,081(약 194만) · 실패 비율 98.0% · 무작위 지연의 성공 656,354(약 66만) · 재시도 12,689(약 1만 3천).
- 다시 돌리지 않은 것: 라이브락의 횟수(비결정적인 값) · Node 재현.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 04 의 합

- 본 줄: 3,150줄(주제 다섯 × 네 파일).
- 고친 것: 사실 3 · 질문정답 0 · 낡음 1 · 이해 9 · 문장 2. 제안 3 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 9 · 9 · 10 · 9)와 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: `notes-check.yml` 의 명령 넷 통과(검사기 테스트 335 · 동기화 스크립트 테스트 35 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check`).

### 다른 영역에 알릴 것 (묶음 04)

- `cs/database/14-isolation-levels-and-anomalies` · `15-two-phase-locking-and-deadlock` · `56-db-symptom-index` 도 `DeadlockLoserDataAccessException` 을 적는다 — Spring 6.0부터의 기본 변환기에서는 그 예외가 나오지 않는다(19번 표의 근거).
- `cs/database/48-search-index-sync-and-reindexing` 의 "9.27 System Information Functions"는 PostgreSQL 19 문서에서 9.28 이다(`cs/database/16-mvcc` 는 "PostgreSQL 17"로 판을 밝혀 두어 그대로 맞다).

### 다음 묶음이 알아야 할 것 (묶음 04 뒤)

- 코드 블록 안의 셸 주석(`# …`)을 고치면 불변식 1 의 기계 확인(`^[-+]#{1,6} `)에 제목 줄처럼 걸린다 — 풀이는 블록 아래의 글머리표에 적는다.
- `docs/current/` 를 가리키는 PostgreSQL 의 절 번호는 지금 19판의 번호와 대조한다(9장의 뒤쪽 절이 하나씩 밀렸다). MySQL 문서는 원문이 막혀 요약 도구로 받는다.
- 이 영역의 글끼리 같은 사실을 다르게 적은 곳이 있었다(16번의 `/proc/<pid>/status` 와 20번의 풀이) — 뒤 주제가 앞 주제의 명령을 다시 쓸 때 서로 견준다. 근거 목록과 본문이 같은 글의 제목을 다르게 적은 곳도 있었다(20번의 Jones).

## 묶음 05 (21 ~ 25) — 2026-12-23

기준: `origin/main` a6b11ef7 (작업 트리의 앞 커밋 de92f6f2 위에서 이었다). 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처(받아 둔 원문은 저장소에 싣지 않았다):

- man7.org 의 man 페이지(지금 man-pages 6.20): open(2) · close(2) · write(2) · unlink(2) · rename(2) · fsync(2) · sync_file_range(2) · read(2) · connect(2) · poll(2) · epoll_ctl(2) · getrlimit(2) · mmap(2) · aio(7) · proc_sys_fs(5) · proc_pid_stat(5) · lsof(8) · logrotate(8) · mke2fs(8) · mkfs.xfs(8) · vmstat(8).
- 리눅스 v7.0 태그: `fs/file.c` · `include/linux/fdtable.h` · `include/linux/fs.h` · `fs/ext4/namei.c` · `fs/ext4/ialloc.c` · `fs/ext4/super.c` · `fs/ext4/extents.c` · `fs/ext4/ext4_jbd2.h` · `fs/jbd2/journal.c` · `lib/errseq.c` · `include/linux/sched.h` · `Documentation/admin-guide/ext4.rst` · `Documentation/filesystems/ext4/`(ifork · directory · blockgroup) · `Documentation/filesystems/vfs.rst` · `Documentation/block/writeback_cache_control.rst` · `Documentation/ABI/stable/sysfs-block`.
- OSTEP 원문(39 · 40 · 41 · 42 · 43 · 33장의 PDF) — 글이 적은 절 번호를 모두 견주었다.
- LWN 322823 · 752063 · POSIX.1-2024 XBD 3장 · PostgreSQL 문서(current)와 master 소스(`bufmgr.c` · `bufpage.c` · `sync.c`)와 wiki "Fsync Errors" · USENIX 의 두 논문 초록 · libuv(`src/unix/fs.c` · ChangeLog · `docs/src/design.rst`) · OpenJDK jdk21u `UnixFileDispatcherImpl.c` · Node `doc/api/fs.md` · Tomcat 10.1 HTTP Connector · Java SE 21 `Thread.State` · e2fsprogs `e2fsck/unix.c` · Axboe 의 io_uring 글 · CS:APP 3판 서문 PDF.
- MySQL 8.4 문서(Doublewrite Buffer)는 원문이 막혀 요약 도구로 받았다.

다시 돌린 실험(저장소 밖 임시 자리 · 리눅스 7.0 · e2fsprogs 1.47.0 · gcc 13.3): 22번의 16 MiB ext4 이미지(`mke2fs -N 64`)의 블록 그룹 출력과 inode 고갈 · `filefrag -v /usr/bin/bash` · `lsattr -d /usr/bin` — 23번의 `freeb` 뒤 `e2fsck -fn`(Pass 5 `+1291`)과 저널 1024블록 — 21번의 `close(0)` 뒤 `open()` = 0 과 지운 파일의 매핑이 `lsof` 에 보이는 꼴 — 25번의 빈 논블로킹 소켓 `read`(`errno=11`, `EAGAIN` = `EWOULDBLOCK` = 11) · 정규 파일의 `poll`(바로 `POLLIN`) · `epoll_ctl`(`EPERM`). 모두 글의 기록과 같았다. 다시 돌리지 않은 것: 시간 재기(24번의 fsync · fdatasync 시간, 25번의 재시도 루프) · 열린 채 지운 파일의 `df` · Java 21 · Node 의 strace(이 PC 에는 JDK 8 뿐이다) — 읽어서 앞뒤만 견주었다.

### 21-files-and-descriptors

본 것: `2-summary.md` 294줄 · `1-question.md` 19줄 · `3-answer.md` 76줄 · `4-study.md` 204줄(합 593줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:99 | 사실 | "지워진 매핑이면 `DEL` 표시가 붙는다" → "지운 파일의 매핑이면 그 열이 `mem` 대신 `DEL`로 보인다" | lsof(8) 의 FD 열 풀이는 `DEL` 과 `mem` 을 같은 열의 서로 다른 값으로 적는다("FD is the File Descriptor number of the file or: … DEL deleted file; … mem memory-mapped file;"). 다시 돌려 보니 매핑한 파일을 지우기 전에는 FD 열이 `mem`, 지운 뒤에는 `DEL` 이었다(덧붙는 표시가 아니다). <https://man7.org/linux/man-pages/man8/lsof.8.html> | 고침 |
| `2-summary.md`:292 | 사실 | "파일 공유·I/O 리다이렉션 절(절 번호 [?])" → "10.8 "Sharing Files"·10.9 "I/O Redirection" (3판 서문 PDF의 목차로 확인)" | 3판 서문 PDF 의 목차: "10.8 Sharing Files 906" · "10.9 I/O Redirection 909". 확인한 것은 `[?]` 를 떼고 근거를 적는다(`cs/README.md` 1절). <http://csapp.cs.cmu.edu/3e/pieces/preface3e.pdf> | 고침 |
| `2-summary.md`:103 · `3-answer.md`:30 | 이해 | "fd 상태를 unspecified로 두었다" · "POSIX.1-2008은 unspecified," → "fd 상태를 정하지 않았다(unspecified)" · "이때 fd 상태를 정하지 않았고(unspecified)," | 풀이 없이 쓰인 원어 낱말. close(2): "the state of fd is unspecified". | 고침 |
| `2-summary.md`:119 | 이해 | "그래서 `rm`이 쓰는 시스템 콜이 `unlink` 계열이다." → "`rm`이 부르는 시스템 콜이 바로 이 `unlink` 계열이다." | 앞 문장(열린 파일은 마지막 fd 가 닫힐 때까지 남는다)에서 `rm` 이 `unlink` 를 쓴다는 것이 따라 나오지 않는다 — 이음말이 맞지 않았다. | 고침 |

- 대조해 맞은 것: open(2) 의 "lowest-numbered file descriptor not currently open" · `O_APPEND` 의 "single atomic step" 과 NFS · `O_CLOEXEC` — write(2) BUGS 의 "before Linux 3.14 … fixed in Linux 3.14" — close(2) 의 "releases the file descriptor early in the close operation" · "especially be observed with NFS and with disk quota" · "writing the file once more or creating a backup" · "holds a reference to the underlying open file description" · "POSIX.1-2024 standardized the behavior of HP-UX … There are no plans to change the behavior on Linux" — getrlimit(2) 의 "one greater than the maximum file descriptor number" 와 `EMFILE` — proc_sys_fs(5) 의 `file-nr` 세 수("free file handles" 는 늘 0) · `nr_open` 기본 1048576 — `fs/file.c` 의 `sysctl_nr_open = 1024*1024` · `roundup_pow_of_two(slots_wanted)` · `find_next_fd` 의 `find_next_zero_bit` 와 `full_fds_bits` — `fdtable.h` 의 `NR_OPEN_DEFAULT BITS_PER_LONG` — `fs.h` 의 `f_ref` · `f_pos` · `f_flags` · `f_inode` — OSTEP 39.5 · 39.6 · 39.14 · 39.15("you can't create one to a directory … inode numbers are only unique within a particular file system") — logrotate(8) `copytruncate`.
- 고치지 않은 것: "man-pages 6.19" 라는 판 표기 — man7.org 는 지금 6.20 이고 같은 문장이 그대로 있다. 글이 본 판을 적은 것이라 그대로 두었다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 22-file-system-implementation

본 것: `2-summary.md` 293줄 · `1-question.md` 19줄 · `3-answer.md` 74줄 · `4-study.md` 203줄(합 589줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:140 | 이해 | "디스크를 랜덤 메모리처럼 다뤘다." → "디스크를 임의 접근 메모리(RAM)처럼 다뤄 데이터를 곳곳에 흩어 놓았다." | "랜덤 메모리"는 뜻이 통하지 않는 줄임이다. OSTEP 41.1: "treated the disk like it was a random-access memory; data was spread all over the place". | 고침 |
| `3-answer.md`:40 | 구조 | 제안: 정답 5 의 "쓰기 지연(ext4 delayed allocation — 23번)"을 받칠 한 줄(쓰기를 모아 늦게 내는 버퍼링 — OSTEP 40.7)을 정리 글 "경로 한 번 여는 데 드는 I/O" 절에 더하거나, 정답에서 그 항목을 뺀다. | 정리 글의 그 절은 페이지 캐시와 dcache 만 든다. `4-study.md` 의 "정답의 요소" Q5 도 캐시와 블록 그룹 배치만 든다. 틀린 말은 아니고 질문은 정리 글만으로 풀려서 고치지 않았다. | 제안 |

- 대조해 맞은 것: OSTEP 40.2(inode 80개 · 비트맵 한 블록이 32K 객체) · 40.3("(12 + 1024) · 4K or 4144KB" · "just over 4 GB") · 40.6(루트 inode 2 · 만들기 "10 I/Os" · 할당 write 의 다섯 I/O) · 41.1("only 2% of overall disk bandwidth") · 41.4 의 배치 규칙 셋 · 41.6 — ext4 문서 ifork("a contiguous run of 1,000 blocks … `ee_len = 1000`" · "the first four extents" · "the maximum length of a initialized extent is 32768") · directory(`indirect_levels` 의 "Cannot be larger than 3 if the INCOMPAT_LARGEDIR feature is set; cannot be larger than 2 otherwise") · blockgroup("in case the beginning of the disk gets trashed") — vfs.rst("never saved to disc: they exist only for performance" · hard links) — `namei.c` 의 `"Directory (ino: %lu) index full, reach max htree level :%d"` 와 `"Large directory feature is not enabled on this filesystem"` · `s_max_dir_size_kb` 의 `-ENOSPC` — `ialloc.c` 의 `-ENOSPC` — mke2fs(8) `-i`("it is not possible to change this ratio … resizing a file system changes the number of inodes to maintain this ratio") · `-m`("The default percentage is 5%") · `-T`(3 MB · 512 MB · 4 TB · 16 TB 경계) — 이 PC 의 `/etc/mke2fs.conf`(16384 · small 4096 · floppy 8192 · big 32768 · huge 65536) — mkfs.xfs(8) `maxpct`("25% for filesystems under 1TB").
- 바꾼 질문의 답을 다시 계산했다: 4096 / 128 × 4 = 128 · (12 + 256) × 1 KB = 268 KB · (12 + 256 + 256²) × 1 KB = 65804 KB · (12 + 2048) × 8 KB = 16480 KB · 52000 − 2000 = 50000(전체의 5%).
- 다시 돌린 것: 블록 그룹 출력(Blocks 0-4095 · 비트맵 3 · 19 · inode 테이블 35-38 · 3057 free blocks, 53 free inodes) · 작은 파일 60개 쓰기(`Could not allocate inode` · `Free inodes: 0` · `Free blocks: 3004`) · `filefrag`(354블록 한 extent) · `lsattr -d /usr/bin` 의 `I` — 글과 같다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 23-crash-consistency-and-journaling

본 것: `2-summary.md` 289줄 · `1-question.md` 19줄 · `3-answer.md` 74줄 · `4-study.md` 219줄(합 601줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:44 · `3-answer.md`:7 · 8 | 이해 | "그러나 블록 5번엔 쓰레기 데이터" · "inode는 블록 5를 가리키고, 비트맵도 5를 "사용 중"이라 한다" · "블록 5에는" → "그러나 새 블록엔 쓰레기 데이터" · "inode는 새 블록(OSTEP의 예에서는 5번)을 가리키고, 비트맵도 그 블록을 "사용 중"이라 한다" · "그 블록에는" | 글은 블록 번호를 든 적이 없는데 "5번"이 풀이 없이 나왔다(OSTEP 42.1 의 예에서 새 데이터 블록이 5번이다). | 고침 |
| `2-summary.md`:168 | 이해 | "backpointer 기반 일관성, optimistic crash consistency" → 두 낱말에 한 줄 풀이를 붙임(블록마다 자기가 속한 inode 를 되가리키는 포인터 · 디스크 쓰기가 끝나기를 기다리는 횟수를 줄여 되도록 많이 내보내고, 트랜잭션 체크섬을 넓힌 방법 등으로 불일치를 잡는다 — 처음에는 "쓰기를 기다리지 않고 … 트랜잭션 체크섬으로"로 적었다가 범위를 바로잡음) | 풀이 없이 나온 원어 낱말 둘. OSTEP 42.4: "an additional back pointer is added to every block … each data block has a reference to the inode to which it belongs" · "reduce the number of times a journal protocol has to wait for disk writes to complete … issues as many writes to disk as possible by using a generalized form of the transaction checksum, and includes a few other techniques to detect inconsistencies". | 고침 |
| `2-summary.md`:251 | 이해 | "복구 계획(RTO)" → "복구 계획의 목표 복구 시간(RTO)" | 풀이 없이 나온 줄임말. | 고침 |

- 대조해 맞은 것: OSTEP 42.1 의 여섯 경우 · 42.2("trusting the information within the inodes") · 42.3 의 네 단계 · "the disk guarantees that any 512-byte write will either happen or not" · 체크섬 · 원형 로그 · "write the pointed-to object before the object that points to it" · revoke 레코드 · 42.4(Soft Updates · COW 의 "flip the root structure") · 43.5 · 43.6("every 30 seconds or so") · 43.11("clean cold segments sooner and hot segments later") · 43.12(머리 · 꼬리 타임스탬프 · roll forward) · 43.13("concerns over cleaning costs … perhaps limited LFS's initial impact") — ext4 admin guide 의 `data=journal`("will disable delayed allocation and O_DIRECT support") · `data=ordered` · `data=writeback`("stale data exposed … a security exposure") · `commit=`("limits the maximum age of the running transaction … the latest 5 seconds of metadata changes") · `barrier` · `journal_async_commit`("This will enable 'journal_checksum' internally") · `auto_da_alloc` · `errors=remount-ro` — `super.c` 의 `"can't mount with journal_async_commit in data=ordered mode"`(`ext4_load_and_init_journal` · `__ext4_remount` 의 `-EINVAL`) · `"Remounting filesystem read-only"` — `journal.c` 의 `"Aborting journal on device %s.\n"` — LWN 322823(Corbet, 2009-03-11 · "it can still take a minute or so" · "POSIX certainly does not require it") — PostgreSQL `full_page_writes`("unrecoverable data corruption, or silent data corruption" · "only based on the same circumstances recommended for that parameter") · master 의 `invalid page in block %u of relation "%s"` · `page verification failed, calculated checksum %u but expected %u` — e2fsck 의 `" contains a file system with errors"` + `", check forced.\n"` — MySQL 8.4 의 doublewrite 풀이와 Fusion-io 문장 셋(요약 도구로 받음).
- 다시 돌린 것: `bmap a 0` = 1291 · `freeb 1291` 뒤 `e2fsck -fn` 의 Pass 1 ~ 5 이름과 `Block bitmap differences:  +1291` · 저널 1024블록 — 글과 같다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 24-fsync-and-durability

본 것: `2-summary.md` 295줄 · `1-question.md` 19줄 · `3-answer.md` 76줄 · `4-study.md` 188줄(합 578줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:256 | 이해 | "요구 사항(RPO)" → "요구 사항(RPO — 잃어도 되는 데이터의 한도)" | 풀이 없이 나온 줄임말. | 고침 |

- 대조해 맞은 것: fsync(2) 의 "This includes writing through or flushing a disk cache if present. The call blocks until the device reports that the transfer has completed" · 디렉터리 fsync 문장 · fdatasync 의 `st_atime` · `st_mtime` 과 파일 크기 · `EIO` 의 "Since Linux 4.13 … all file descriptors that might have written the data" 와 "most local filesystems … were open on the file when the error was recorded" · HISTORY 의 "do not know how to flush disk caches" — open(2) 의 `O_DIRECT`("does not give the guarantees of the O_SYNC flag … O_SYNC must be used in addition to O_DIRECT") — sync_file_range(2) 의 "extremely dangerous" · "None of these operations writes out the file's metadata" · "does not flush disk write caches" — rename(2) 의 "atomically replaced" — writeback_cache_control.rst(휘발성 캐시 · "fsync, sync or an unmount" · `REQ_PREFLUSH` · `REQ_FUA`) — sysfs-block 의 `write_cache`("it might not be safe to toggle the setting from "write back" to "write through"") — `extents.c` 의 unwritten → written 변환 뒤 `ext4_update_inode_fsync_trans(handle, inode, 1)` 과 unwritten 할당 때의 `0` · `ext4_jbd2.h` 의 `if (datasync) ei->i_datasync_tid = …` — `lib/errseq.c` 주석(32비트 · 낮은 비트의 오류 코드 · 위쪽의 카운터 · "seen" 플래그) — commit b4678df184b3 의 제목과 `Cc: stable`(v4.16 에는 없고 v4.17 에 들어 있다) — LWN 752063(Corbet, 2018-04-18 · Ts'o 의 USB 풀이 · checkpointer · direct I/O) — wiki "Fsync Errors"("PostgreSQL 12 commit … backpatched to PostgreSQL 11, 10, 9.6, 9.5 and 9.4") — `data_sync_retry`("off, which is the default … PANIC-level error") · `sync.c` 의 `data_sync_elevel(ERROR)` 와 `could not fsync file "%s": %m` — Pillai 외의 초록("vary widely among six popular Linux file systems" · "eleven widely-used systems … 60 vulnerabilities") · Rebello 외의 초록("three Linux file systems (ext4, XFS, Btrfs)" · "pages are always marked clean") — OSTEP 39.7("you also need to fsync() the directory") · 39.8("(usually) implemented as an atomic call with respect to system crashes") — jdk21u `force0`(`md == JNI_FALSE` 면 `fdatasync`) — libuv `uv__fs_fsync` 의 `F_FULLFSYNC` 주석 — Node `fs.writeFileSync` 의 `flush`(v21.0.0 · v20.10.0).
- 계산을 다시 했다: 1000 ms / 5 ms = 초당 200건 · 2000건이면 10개 · 바꾼 질문의 1000 / 2 = 500건 · 1500 / 500 = 3개.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-io-models

본 것: `2-summary.md` 327줄 · `1-question.md` 18줄 · `3-answer.md` 79줄 · `4-study.md` 212줄(합 636줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:124 | 이해 | "poll(2)·select(2)·epoll은 "블로킹 모드로 해도 안 막힐까"를 알려 준다. 정규 파일은 항상 "준비됨"으로 나온다." → 뒤 문장을 "정규 파일은 poll·select에서 항상 "준비됨"으로 나온다(poll(2), POSIX `select()`)."로. 참고 자료에 두 출처를 한 줄 더함(처음에는 poll(2)만 근거로 달았는데 그 글은 select 를 말하지 않는다) | 바로 다음 줄이 "epoll에는 정규 파일을 아예 못 넣는다(`EPERM`)"라서, 앞 문장대로 읽으면 epoll 도 정규 파일을 "준비됨"으로 알리는 것처럼 앞뒤가 어긋난다. poll(2): "poll()ing regular files, block devices, and other files with no reasonable polling semantic always returns instantly as ready to read and write". POSIX `select()`: "File descriptors associated with regular files shall always select true for ready to read, ready to write, and error conditions" <https://man7.org/linux/man-pages/man3/pselect.3p.html>. 다시 돌려 보니 정규 파일의 `poll` 은 바로 `POLLIN`, `epoll_ctl` 은 `EPERM` 이었다. | 고침 |
| `2-summary.md`:317 | 낡음 | "(작성 시 원 URL 404, 보관본 …)" → "(작성 시 원 URL 404였고 2026-12-23에는 다시 열린다, 보관본 …)" | 원 URL 이 지금은 200 으로 열리고 받은 글의 끝에 "Version: 0.4, 2019-10-15" 가 있다. <https://kernel.dk/io_uring.pdf> | 고침 |
| `2-summary.md`:68 · 325 | 사실 | Stevens 『UNIX Network Programming』 1권 6.2 "I/O Models" — 글이 스스로 `[?]` 로 둔 곳 | 책 원문을 열지 못했다. `[?]` 를 그대로 두었다. | 확인하지 못함 |

- 대조해 맞은 것: POSIX.1-2024 XBD 3.31 · 3.48 · 3.226 · 3.371 의 번호와 정의문 — read(2) 의 "POSIX.1-2001 allows either error to be returned for this case, and does not require these constants to have the same value" — connect(2) 의 `EINPROGRESS`("UNIX domain sockets failed with EAGAIN instead" · `SO_ERROR`) — open(2) 의 "this flag has no effect for regular files and block devices; that is, I/O operations will (briefly) block when device activity is required" — epoll_ctl(2) 의 `EPERM` — aio(7) 의 "provided in user space by glibc … expensive and scales poorly" — proc_pid_stat(5) 의 "D Waiting in uninterruptible disk sleep" — `sched.h` 의 `TASK_KILLABLE (TASK_WAKEKILL | TASK_UNINTERRUPTIBLE)` — vmstat(8) 의 "b: The number of processes blocked waiting for I/O to complete" — Axboe 의 "it only supports async IO for O_DIRECT (or un-buffered) accesses … For normal (buffered) IO, the interface behaves in a synchronous manner" 와 "if meta data is required to perform IO, the submission will block" — Kernel Newbies 의 "Linux 5.1 … includes io_uring" — libuv ChangeLog 의 1.45.0 "linux: introduce io_uring support" · 1.49.0 "linux: disable SQPOLL io_uring by default" · design 문서의 "run blocking file I/O operations in a thread pool" 과 "is not thread-safe" — Tomcat 의 `maxThreads`("If not specified, this attribute is set to 200") — `Thread.State` 의 RUNNABLE 풀이 — CS:APP 3판 목차의 12.2 — OSTEP 33.5 · 33.6.
- 다시 돌린 것: 빈 논블로킹 소켓의 `read` 가 `n=-1 errno=11 (Resource temporarily unavailable)` · `EAGAIN` 과 `EWOULDBLOCK` 이 둘 다 11 — 글과 같다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 05 의 합

- 본 줄: 2,997줄(주제 다섯 × 네 파일).
- 고친 것: 사실 2 · 질문정답 0 · 낡음 1 · 이해 8 · 문장 0. 제안 1 · 확인하지 못함 1.
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10 · 10 · 9)와 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: `notes-check.yml` 의 명령 넷 통과(검사기 테스트 335 · 동기화 스크립트 테스트 35 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check`).

### 다른 영역에 알릴 것 (묶음 05)

- 없음(이 묶음에서 고친 사실은 이 영역 안의 글에만 있다).

### 다음 묶음이 알아야 할 것 (묶음 05 뒤)

- 이 묶음의 다섯 주제는 사실이 거의 다 맞았다 — 실험 기록(이미지 · `e2fsck` · `filefrag`)도 다시 돌리면 글자까지 같다. 남은 결함은 풀이 없이 나온 줄임말(RTO · RPO)과 원어 낱말, 출처의 예에서 따라온 번호("블록 5")였다.
- 한 문장이 도구 여럿을 묶어 말하고 바로 다음 줄이 그 가운데 하나를 예외로 드는 곳(25번의 poll · select · epoll)을 본다.
- man7.org 는 지금 man-pages 6.20 이다. 글이 판 번호를 적은 곳(21번의 6.19)은 같은 문장이 지금 판에도 있는지만 견주면 된다. kernel.dk 의 io_uring 글은 원 URL 이 다시 열린다.

## 묶음 06 (26 ~ 30) — 2026-12-23

기준: `origin/main` a6b11ef7 (작업 트리의 앞 커밋 82214d55 위에서 이었다). 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처(받아 둔 원문은 저장소에 싣지 않았다):

- man7.org 의 man 페이지(man-pages 6.20): epoll(7) · epoll_ctl(2) · epoll_wait(2) · select(2) · poll(2) · socket(7) · namespaces(7) · pid_namespaces(7) · cgroups(7) · cgroup_namespaces(7) · unshare(2) · setns(2) · ld.so(8) · ldd(1) · dlopen(3) · execve(2) · pipe(7) · fifo(7) · unix(7) · shm_overview(7) · mq_overview(7) · mq_send(3) · sysvipc(7) · write(2) · send(2). 이 PC 의 man(6.7 · binutils 의 ld(1))도 함께 보았다.
- 리눅스 v7.0 태그: `fs/eventpoll.c` · `fs/binfmt_elf.c` · `fs/pipe.c` · `include/linux/pipe_fs_i.h` · `ipc/mqueue.c` · `mm/oom_kill.c` · `Documentation/admin-guide/cgroup-v2.rst` · `Documentation/scheduler/sched-bwc.rst` · `Documentation/filesystems/overlayfs.rst`. `fs/eventpoll.c` 는 master 와 v6.8 · v5.10 · v4.19 · v2.6.39 도, `fs/pipe.c` 는 master 와 v5.13 · v5.14 도 받아 견주었다.
- OpenJDK: master 의 `EPollSelectorImpl.java` · `DefaultSelectorProvider.java` · `signals_posix.cpp`. 버그 번호의 판은 버그 사이트가 열리지 않아(오류 쪽만 돌아왔다) 저장소 태그로 대신 확인했다 — `cgroupV2Subsystem_linux.cpp` 가 jdk-14-ga 에 없고 jdk-15-ga 에 있음 · jdk-11.0.15-ga 에 없고 jdk-11.0.16-ga 에 있음 · jdk8u362-ga 에 없고 jdk8u372-ga 에 있음, `osContainer_linux.cpp` 가 jdk-9+181 에 없고 jdk-10+46 에 있음 · jdk8u181-b13 에 없고 jdk8u191-b12 에 있음, `UseContainerCpuShares` 가 jdk-18-ga 에 없고 jdk-19-ga 에 있음, `LauncherHelper` 의 `"system"` 이 jdk-10+46 에 없고 jdk-11-ga 에 있음.
- Netty: 4.1 과 4.2 가지의 `AbstractEpollChannel.java` · `EpollMode.java` · `EpollChannelConfig.java` · `ChannelPipeline.java` · `NioEventLoopGroup.java` · `MultiThreadIoEventLoopGroup.java` · `DefaultThreadFactory.java` · `BlockingOperationException.java`. 태그 `netty-4.2.0.Final` 은 2025-04-03 에 찍혔다.
- libuv v1.x: `docs/src/design.rst` · `threadpool.rst` · `misc.rst` · `src/timer.c` · `src/unix/core.c` · `linux.c` · ChangeLog — Node main 의 `doc/api/timers.md` · `dns.md` · `cli.md` · `os.md` · `child_process.md` · `src/node.cc` — Redis 의 `src/ae.c` · `commands/keys.json` · `scan.json` · `redis.conf` 와 문서 저장소의 latency · ACL 글 — nginx `ngx_core_module` — Kegel "The C10K problem" — Schmidt 의 Reactor 논문 PDF — OSTEP 33장 PDF — CS:APP 3판 서문 PDF 의 목차 — glibc `elf/dl-lookup.c` — musl wiki "Functional differences from glibc" — OCI image-spec `descriptor.md` — Docker 의 Dockerfile reference · `container_stop.md` · `container_run.md` · resource constraints 글(각 저장소의 원본) — 쿠버네티스 "Assign Memory Resources" — PostgreSQL "Peer Authentication" — Java SE 21 `System` · `Process`.

다시 돌린 실험(저장소 밖 임시 자리 · 리눅스 7.0 · gcc 13.3 · glibc 2.39 · Node 18.19.1 · OpenJDK 8u514):

- 26번: LT / ET(2048B 쓰고 1024B 읽기 — `wait2` 가 1 과 0, 1B 뒤 `read_all=1025` · `EAGAIN`) · `/proc/self/fdinfo` 의 `events: 19` 와 `80000019` · `FD_SET(1102)` 의 fortify abort(exit 134)와 `-O0 -U_FORTIFY_SOURCE` 의 무증상 · `max_user_watches` 8,590,959.
- 27번: 100ms 타이머 + 500ms 동기 루프(간격 552 ms · 루프 지연 최대 512 ms — 글의 558 · 514 와 같은 꼴) · `pbkdf2` 8개의 두 물결(풀 4)과 한 물결(풀 8).
- 28번: `nproc` · Node · `java -XshowSettings:system` 의 24 / 2(`taskset -c 0,1`) · `os.cpus().length` 는 묶어도 24 · `sh -c 'sleep 3'` 은 dash 가 남고 `bash -c` 는 sleep 으로 바뀜 · SIGTERM exit 143 · `MaxRAMPercentage` 25 · `MinRAMPercentage` 50 · `process.versions.uv` 1.48.0.
- 29번: `nm` · `readelf -r` · 라이브러리 순서의 `undefined reference` · 정적 / 동적 크기 · `BIND_NOW` 와 `-z lazy` · `$ORIGIN` 의 RUNPATH · `-fno-pic` 과 PIE `.o` 의 `-shared` 실패 · 버전 스크립트로 `version 'LIBADD_2.0' not found`(exit 1) · 없는 인터프리터의 `ENOENT`(dash 와 bash 의 메시지, exit 127) · `LD_PRELOAD` 가로채기(100) · Node `ERR_DLOPEN_FAILED` · `-static` 의 `getaddrinfo` 경고 · `memcpy` 의 두 판.
- 30번: `F_GETPIPE_SZ` 65536 · 논블로킹 1바이트 쓰기 65,536 뒤 `EAGAIN` · 60,000 / 70,000바이트(멈춘 동안 `S do_wait` · `S anon_pipe_write`) · `yes | head -1` 의 `PIPESTATUS=141 0` · DGRAM 10 · 3 과 STREAM 13 · 남은 소켓 파일의 재 bind 98 · connect 111 · 공유 카운터(보통 변수 2,308,494 — 실행마다 다르다 · 원자 연산 4,000,000) · mq 의 `high(9) low-1(1) low-2(1)` 과 10개 뒤 `EAGAIN`.
- 다시 재지 않은 것: 26번의 poll / epoll_wait 호출 비용 표와 초당 330만 번 깨어남 · 29번의 `LD_DEBUG` 출력 — 읽어서 앞뒤만 견주었다. Docker 를 쓰는 재현(셸 형식 ENTRYPOINT 의 `docker stop` · alpine)은 돌리지 않았다.

### 26-io-multiplexing-epoll

본 것: `2-summary.md` 346줄 · `1-question.md` 19줄 · `3-answer.md` 83줄 · `4-study.md` 228줄(합 676줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:242 · 341 · `3-answer.md`:82 · `4-study.md`:110 · 184 · 224 | 낡음 | "Netty의 네이티브 epoll 전송은 기본이 엣지 트리거다 … `EpollMode.LEVEL_TRIGGERED`로 바꿀 수 있다" → "Netty 4.1의 … 4.2(2025-04)부터는 채널의 읽기·쓰기 이벤트를 레벨 트리거로 등록하고, `EpollMode`는 쓰지 않는 것(deprecated)이 되어 설정해도 아무 일도 하지 않는다". 예외 한 문장(4.2.22부터 입력이 닫혀 관심 이벤트가 없는 채널은 `EPOLLET`으로 등록)도 더함. 근거 목록에 4.2 줄을 더함. 정답 10 · 학습 글의 힌트 · 정답의 요소 · 바꾼 질문도 "4.1"로 한정 | 4.1 가지의 `AbstractEpollChannel`: `protected int flags = Native.EPOLLET;`. 4.2 가지의 `EpollMode`: "@deprecated Netty always uses level-triggered mode." · `EpollChannelConfig.setEpollMode`: "@deprecated Netty always uses level-triggered mode and so this method is just a no-op." · `getEpollMode()` 는 `LEVEL_TRIGGERED` 를 돌려준다. 처음에는 "레벨 트리거로만 돈다"로 적었으나 출처 대조에서 바로잡았다: `AbstractEpollChannel.opsToSubmit()` 이 `ops` 가 비고 입력이 닫힌 채널에 `EpollIoOps.EPOLLET` 을 돌려준다(태그 `netty-4.2.21.Final` 에 없고 `netty-4.2.22.Final` 에 있음). <https://github.com/netty/netty/blob/4.2/transport-classes-epoll/src/main/java/io/netty/channel/epoll/EpollMode.java> | 고침 |
| `1-question.md`:14 | 질문정답 | 질문 10 "Netty 네이티브 epoll 전송은" → "Netty 4.1의 네이티브 epoll 전송은" | 위 줄과 같은 근거 — 판을 적지 않으면 답이 판에 따라 둘(4.1 은 엣지 · 4.2 는 레벨)이 된다. 정리 글 · 정답은 4.1 의 소스를 근거로 엣지를 답으로 든다. | 고침 |
| `2-summary.md`:125 | 이해 | "데이터그램·정규 모드 터미널이면" → "데이터그램·정규 모드(canonical mode — 줄 단위로 입력을 넘기는 모드) 터미널이면" | 풀이 없이 나온 직역 낱말. epoll(7): "packet/token-oriented files (e.g., datagram socket, terminal in canonical mode)". | 고침 |

- 대조해 맞은 것: select(2) 의 "an unreasonably low limit for many modern applications—and this limitation will not change" · "modified in place … the sets must be reinitialized before each call" · "Consider timeout to be undefined after select() returns" · NOTES 의 "will result in undefined behavior" · BUGS 의 "The Linux kernel imposes no fixed limit, but the glibc implementation makes fd_set a fixed-size type" · "a design error" · "has the wrong checksum and is discarded" — epoll(7) 의 파이프 예 다섯 단계와 "will probably hang" · ET 사용법 둘 · "simply a faster poll(2)" · 키("the combination of the file descriptor number and the open file description") · "explicitly removed from the interest list … before it is duplicated" · "just one of the threads (or processes) is awoken" · `max_user_watches`(2.6.28 · 90 / 160바이트 · 1/25) · Starvation 의 "round robin" · VERSIONS 의 kqueue · `/dev/poll` — epoll_ctl(2) 의 `EPOLLRDHUP`(2.6.17) · `EPOLLONESHOT`(2.6.2) · `EPOLLEXCLUSIVE`(4.5 · "one or more" · 기본은 전부) · `ENOSPC` · `EPERM` — socket(7) 의 `SO_REUSEPORT`(3.9) — `fs/eventpoll.c` 의 `struct rb_root_cached rbr` · `struct list_head rdllist` · `list_add_tail(&epi->rdllink, &ep->rdllist)` · `!(epi->event.events & EPOLLET)` · `"tfd: %8d events: %8x data: %16llx "` — OpenJDK `DefaultSelectorProvider`(`new EPollSelectorProvider()`)와 `EPOLLET` 이 없는 `EPollSelectorImpl` — nginx 의 "There is no need to enable accept_mutex on systems that support the EPOLLEXCLUSIVE flag (1.11.3) or when using reuseport" · "Prior to version 1.11.3, the default value was on" — Kegel 의 "is only a hint" — libuv 설계 문서의 "epoll on Linux, kqueue on OSX and other BSDs, event ports on SunOS" — OSTEP 33.2 · 33.3 — CS:APP 12.2.
- 글이 따옴표로 옮긴 `fs/eventpoll.c` 의 "re-queueing items in level-triggered mode"는 v7.0 태그까지의 파일에는 없고 master 의 새 개요 주석에 있다(v7.0 의 같은 자리 주석은 "we need to insert back inside the ready list"). 글의 링크가 master 를 가리키므로 그대로 두었다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 27-event-based-concurrency

본 것: `2-summary.md` 290줄 · `1-question.md` 19줄 · `3-answer.md` 98줄 · `4-study.md` 209줄(합 616줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:190 · 192 · 287 · `3-answer.md`:85 | 낡음 | "Netty `ChannelPipeline` Javadoc 예제가 이 방식이다" → "Netty 4.1의 …"로 한정하고, 한 줄을 더함: 4.2에서는 `EventExecutorGroup`을 받는 `addLast`·`addFirst` 등이 deprecated가 됐고 Javadoc의 예제와 경고도 빠졌다. 정답 9에도 한 구절 · 근거 목록에 4.2 줄 | 4.1 가지의 `ChannelPipeline` Javadoc 에는 `new DefaultEventExecutorGroup(16)` 예제와 "it may still become a bottle-neck" 경고가 있다. 4.2 가지의 같은 파일에는 둘 다 없고 `addLast(EventExecutorGroup group, String name, ChannelHandler handler)` 에 "@deprecated use {@link #addLast(String, ChannelHandler)}" 가 붙어 있다. <https://github.com/netty/netty/blob/4.2/transport/src/main/java/io/netty/channel/ChannelPipeline.java> | 고침 |
| `2-summary.md`:221 | 낡음 | "`nioEventLoopGroup-*`·`epollEventLoopGroup-*` 스레드 덤프가 …" 뒤에 한 문장: 스레드 이름은 그룹 클래스 이름에서 나오고, 4.2의 새 그룹 `MultiThreadIoEventLoopGroup`을 쓰면 `multiThreadIoEventLoopGroup-*`다 | 4.2 의 `NioEventLoopGroup`: "@deprecated Use {@link MultiThreadIoEventLoopGroup} with {@link NioIoHandler#newFactory()}". `MultithreadEventLoopGroup.newDefaultThreadFactory()` 는 `new DefaultThreadFactory(getClass(), …)`, `DefaultThreadFactory.toPoolName` 은 클래스의 짧은 이름의 첫 글자를 소문자로 바꾼다. 옛 클래스(`NioEventLoopGroup`)를 그대로 쓰면 이름도 그대로다. | 고침 |
| `2-summary.md`:216 | 이해 | "LB가 인스턴스를 빼기도 한다" → "LB(로드 밸런서)가 …" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:226 | 이해 | "전용 풀 + 유계 큐로 격리한다" → "전용 풀 + 유계 큐(길이에 상한을 둔 큐)로 격리한다" | 풀이 없이 나온 직역 낱말(bounded queue). | 고침 |
| `1-question.md`:13 | 구조 | 제안: 질문 9 의 "Netty가 권하는 구조"를 "Netty 4.1의 Javadoc이 보이는 구조"로 한정하거나, 4.2 에서 블로킹 일을 떼어 내는 길을 정리 글에 더한 뒤 질문을 다시 쓴다. | 4.2 에서 그 오버로드가 deprecated 다(위 줄). 정리 글 · 정답은 4.1 을 밝혀 두어 지금도 답은 하나로 정해지므로 질문의 글은 고치지 않았다. 4.2 가 대신 무엇을 권하는지는 소스의 "@deprecated use addLast(String, ChannelHandler)" 밖에 확인하지 못했다. | 제안 |

- 대조해 맞은 것: OSTEP 33.1("it is the only activity taking place in the system; thus, deciding which event to handle next is equivalent to scheduling") · 33.4 · 33.5 · 33.6(Pai 외의 하이브리드) · 33.7("Adya et al. call this work manual stack management" · continuation · 해시 테이블) · 33.8 의 네 어려움 — Reactor 논문의 11.2 Liabilities("Non-preemptive … should not perform blocking I/O on an individual Handle since this will block the entire process" · "the Active Object pattern may be more effective" · "Hard to debug … the inverted flow of control oscillates between the framework infrastructure and the method callbacks") — libuv 설계 문서의 단계 순서(now 갱신 → 타이머 → pending → idle → prepare → 타임아웃 계산 → I/O → check → close) · "is not thread-safe" · 타임아웃 규칙("the timeout of the closest timer is taken, or if there are no active timers, infinity") — threadpool 문서의 "Its default size is 4 … (the absolute maximum is 1024)" 와 1.30.0 의 128 → 1024 — `src/timer.c` 의 `heap_insert` · `heap_min` · `uv__next_timeout` — Node timers 의 "will likely not be invoked in precisely `delay` milliseconds … as close as possible" — dns 의 "a synchronous call to getaddrinfo(3) that runs on libuv's threadpool. This can have surprising negative performance implications" — cli 의 스레드 풀을 쓰는 API 목록(`fs` · `crypto.pbkdf2()` · `crypto.scrypt()` · `dns.lookup()` · `zlib`) — Netty `BlockingOperationException` 의 "will most likely enter a dead lock state" — Redis `ae.c` 의 "Note that's O(N) since time events are unsorted" · `keys.json` 의 `KEYSPACE` · `DANGEROUS` · `scan.json` 의 `"since": "2.8.0"` · latency 글의 "Redis uses a *mostly* single threaded design" 와 "a VERY common source of latency … is the use of the KEYS command in production environments" · ACL 글의 `-@dangerous` · `redis.conf` 의 `rename-command`.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 28-containers-namespaces-cgroups

본 것: `2-summary.md` 375줄 · `1-question.md` 17줄 · `3-answer.md` 74줄 · `4-study.md` 184줄(합 650줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `4-study.md`:72 | 이해 | Q2 힌트 1 "같은 namespace인지 확인하는 법은 앞 절에서 본 것을 떠올려라" → "… namespace 절(1절)에서 본 것을 떠올려라" | Q2 는 「쓰이는 자료구조·알고리즘」 절에 붙어 있고 그 앞 절은 「5. 이미지 = 읽기 전용 층 + 쓰기 층」이다. `/proc/<pid>/ns/` 의 번호를 견주는 법은 1절에 있다. | 고침 |
| `2-summary.md`:214 | 이해 | "위 실험은 **affinity(cpuset)**이고" → "**affinity(스레드가 어느 CPU에서 돌 수 있는지 정해 두는 것 — cpuset)**이고" | 이 글에서 풀이 없이 처음 나온 낱말(08번에 `taskset` · `sched_setaffinity(2)` 로 나온다). | 고침 |
| `2-summary.md`:283 | 이해 | "p99 지연이 튄다" → "p99 지연(요청 100개 가운데 가장 느린 1개쯤이 겪는 지연)이 튄다" | 풀이 없이 나온 줄임말. | 고침 |
| `4-study.md`:176 | 구조 | 제안: 바꾼 질문 Q3 의 답("셸이 pid 1이라 SIGTERM이 node에 닿지 않고")에 정리 글 256줄의 단서(셸이 단일 명령을 exec 로 갈아 끼우는지는 구현마다 다르다)를 한 구절 붙인다. | 다시 돌려 보니 `sh -c 'sleep 3'` 은 dash 가 남고 `bash -c 'sleep 3'` 은 sleep 으로 바뀌었다 — 이미지의 `/bin/sh` 가 무엇이냐에 따라 답이 갈린다. 원래 질문의 정답(3번)은 이 단서를 달고 있다. | 제안 |

- 대조해 맞은 것: namespaces(7) 의 여덟 종류 표 — unshare(2) 의 `CLONE_NEWPID`("The calling process is not moved into the new namespace. The first child created by the calling process will have the process ID 1") · `CLONE_NEWTIME`(같은 문장) — pid_namespaces(7) 의 init · 시그널 규칙 · "Since Linux 3.7, the kernel limits the maximum nesting depth for PID namespaces to 32" — cgroups(7) 의 "made official with the release of Linux 4.5" — cgroup-v2 문서의 `cpu.max`("The default is "max 100000"") · `cpu.weight`("The default is "100" … [1, 10000]") · `cpu.max.burst`("The default is "0"") · `memory.high`("never invokes the OOM killer") · `pids.max` · `memory.events.local`("not hierarchical") — sched-bwc 의 slice · burst — overlayfs 문서의 "A whiteout is created as a character device with 0/0 device number or as a zero-size regular file with the xattr "trusted.overlay.whiteout"" 와 copy_up — OCI descriptor 의 `digest` — Dockerfile reference 의 "as a subcommand of `/bin/sh -c`, which does not pass signals. This means that the executable will not be the container's `PID 1`" — `docker container stop` 의 "10 seconds for Linux containers" — `docker run --init` 의 "Run an init inside the container that forwards signals and reaps processes" — resource constraints 의 "`--cpus="1.5"` … the equivalent of setting `--cpu-period="100000"` and `--cpu-quota="150000"`" — OpenJDK 의 판 넷(위 공통 출처의 태그 대조) — java(1) 의 `-Xrs` — Node os 의 `availableParallelism()`(v19.4.0 · v18.14.0)과 "`os.cpus().length` should not be used to calculate the amount of parallelism" — libuv misc 의 "inspects the calling thread's CPU affinity mask" · ChangeLog 1.49.0(2024.09.25)의 "linux: fix uv_available_parallelism using cgroup" · `uv__get_constrained_cpu`(`linux.c` 에 정의 · `core.c` 에서 부름) — 쿠버네티스 글의 `OOMKilled` · `exitCode: 137` — `mm/oom_kill.c` 의 `"Memory cgroup out of memory"` · `"%s: Killed process %d (%s) …"`.
- 고치지 않은 것: 실험 표의 "Java 8u504"(이 PC 는 지금 8u514 다 — 글이 돌린 판을 적은 것이라 그대로 두었다. 다시 돌린 값은 같다).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 29-linking-and-loading

본 것: `2-summary.md` 314줄 · `1-question.md` 17줄 · `3-answer.md` 82줄 · `4-study.md` 188줄(합 601줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:101 | 낡음 | execve(2): "The file pathname or a script or ELF interpreter does not exist." → "path or a script or ELF interpreter does not exist."(man-pages 6.20의 문장이다. 작성 환경의 6.7판은 앞의 문장이었다) | man7.org 의 execve(2)(6.20): "ENOENT path or a script or ELF interpreter does not exist." 이 PC 의 man(6.7): "ENOENT The file pathname or a script or ELF interpreter does not exist." <https://man7.org/linux/man-pages/man2/execve.2.html> | 고침 |
| `2-summary.md`:269 | 사실 | "`sh: ./app: not found`(작성 환경의 dash)" → "`sh: 1: ./app: not found`(작성 환경의 dash. `1:`은 dash가 붙이는 줄 번호다)" | 없는 인터프리터 경로로 링크한 바이너리를 `sh -c` 로 다시 돌린 출력: `sh: 1: ./noint: not found`(exit 127). bash 쪽 메시지와 exit 코드는 글과 같았다. | 고침 |
| `2-summary.md`:148 | 질문정답 | 지연 바인딩 · 즉시 바인딩 줄 아래에 한 줄을 더함: "지연 바인딩은 시작이 빠른 대신 첫 호출이 느리다. 즉시 바인딩은 없는 심볼을 첫 호출 때가 아니라 시작할 때 바로 드러낸다." | 정답 5 와 학습 글 Q5 의 정답의 요소가 이 득실을 답으로 드는데 정리 글에는 두 방식의 뜻만 있었다. ld.so(8) `LD_BIND_NOW`: "resolve all symbols at program startup instead of deferring function call resolution to the point when they are first referenced". | 고침 |
| `2-summary.md`:157 | 이해 | "gcc 기본이 PIE(`--enable-default-pie`)였는데" → "PIE(position-independent executable — 실행 파일 자신도 아무 주소에나 올릴 수 있게 만든 것, `--enable-default-pie`)였는데" | 풀이 없이 나온 줄임말(PIC 는 풀려 있다). | 고침 |
| `2-summary.md`:219 | 이해 | "NSS(`getaddrinfo` 등)" → "NSS(Name Service Switch — 호스트·사용자 이름 조회를 설정에 따라 실행 때 여는 라이브러리에 맡기는 장치. `getaddrinfo` 등이 쓴다)" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:275 | 이해 | "glibc에만 있는 심볼·ABI 차이로" → "… ABI(바이너리끼리 맞춰야 하는 호출 방식·자료 배치의 약속) 차이로" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:308 ~ 311 | 이해 | 근거 목록에서 execve(2) · ldd(1) 줄이 "musl wiki" 줄 아래에 들여 써 있던 것을 "Linux man-pages" 묶음 아래로 옮기고 musl wiki 줄을 그 뒤에 둠 | man 페이지 둘이 musl wiki 의 하위 항목처럼 보였다. 줄의 글은 그대로다. | 고침 |

- 대조해 맞은 것: ld.so(8) 의 탐색 순서 다섯(DT_RPATH 는 "if present and DT_RUNPATH attribute does not exist" · DT_RUNPATH 는 "direct dependencies … do not apply to those objects' children" · `/lib64`, `/usr/lib64`) · `LD_PRELOAD` 의 "loaded before all others" — 글의 근거 목록이 적은 대로 "Use of DT_RPATH is deprecated" 는 이 PC 의 man 에만 있고 man7.org 판에는 없다 — ld(1) 의 "By default, the new dynamic tags are not created" — ldd(1) 의 "you should never employ ldd on an untrusted executable" 와 `objdump -p … | grep NEEDED` — `fs/binfmt_elf.c` 의 `PT_INTERP` · `load_elf_interp` · `NEW_AUX_ENT(AT_BASE, interp_load_addr)` · `NEW_AUX_ENT(AT_ENTRY, e_entry)` — glibc `dl-lookup.c` 의 `l_gnu_bitmask` · `l_gnu_buckets` — musl wiki 의 "only supports the subset of symbol versioning that allows to pick the default symbol version" — Java `System.loadLibrary` 의 `UnsatisfiedLinkError` — CS:APP 3판 목차의 7.5 · 7.6 · 7.6.3 · 7.7 · 7.7.2 · 7.9 ~ 7.13.
- 다시 돌린 값 가운데 글과 다른 것: `-static` 실행 파일의 크기가 785,368바이트였다(글은 785,416 — 소스의 작은 차이로 달라지는 값이라 고치지 않았다).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 1 · 이해 4 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 30-ipc

본 것: `2-summary.md` 312줄 · `1-question.md` 18줄 · `3-answer.md` 69줄 · `4-study.md` 227줄(합 626줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:60 · 297 · 308 · `3-answer.md`:19 | 낡음 | "최소 크기는 pipe(7)이 1페이지로 적지만 현재 커널 소스는 `PIPE_MIN_DEF_BUFFERS` = 2페이지다" → "최소 크기는 2페이지다(메인라인은 5.14부터이고 그 전에는 1페이지였다 … 5.10·5.4·4.19 장기 지원판에도 백포트). 작성 환경의 pipe(7)(man-pages 6.7)은 1페이지로만 적고 있었고, man-pages 6.20은 "two pages (one page before Linux 5.14)"로 적는다". 정답 2 의 "현재 커널 소스 2페이지" → "2페이지 — 메인라인은 5.14부터, 그 전에는 1페이지" · 근거 목록 두 줄에도 판을 적음 | man7.org 의 pipe(7)(6.20): "individual pipes created by a user will be limited to two pages (one page before Linux 5.14), and attempts to increase a pipe's capacity will be denied." `fs/pipe.c` 의 `#define PIPE_MIN_DEF_BUFFERS 2` 는 v5.13 태그에 없고 v5.14 태그에 있다. 안정판 저장소의 linux-5.10.y · 5.4.y · 4.19.y 가지에도 있다(고친 커밋 46c4c9d1beb7 이 `Cc: stable`). <https://man7.org/linux/man-pages/man7/pipe.7.html> | 고침 |
| `4-study.md`:25 · 28 · 32 · 85 | 이해 | "앞 절에서 공유 메모리는 …" → "1절에서 …" · "앞 절의 파이프로 이 일을 하면" → "2절의 파이프로 …" · "앞 절의 교착은" → "동작·원리 3절의 교착은"(읽기 전 질문과 Q9 힌트 1) | 5절의 앞 절은 4절(유닉스 소켓)이고 같은 물리 페이지 매핑은 1절에 있다. 6절의 앞 절은 5절(공유 메모리)이고 파이프는 2절이다. 「적용 2」의 앞 절은 「적용 1. 어떤 IPC를 고르나」이고 교착은 동작·원리 3절이다. | 고침 |
| `2-summary.md`:256 | 이해 | "`set -o pipefail`과 함께 쓰면 141을 실패로 오해하지 않게 처리한다" → "`set -o pipefail`을 켜 두었다면 앞 명령의 141이 파이프라인 전체의 실패로 잡히므로, 이 141을 실패로 오해하지 않게 따로 처리한다" | 왜 처리가 필요한지가 빠져 뜻이 잡히지 않았다(pipefail 이면 0 이 아닌 종료 코드로 끝난 마지막 명령의 값이 파이프라인의 값이 된다). | 고침 |

- 대조해 맞은 것: pipe(7) 의 "Since Linux 2.6.11, the pipe capacity is 16 pages (i.e., 65,536 bytes …)" · 2.6.35 의 `F_GETPIPE_SZ` / `F_SETPIPE_SZ` · `pipe-max-size` 기본 1048576 · `pipe-user-pages-soft`(4.5 · 기본 16384) · "POSIX.1 requires PIPE_BUF to be at least 512 bytes. (On Linux, PIPE_BUF is 4096 bytes.)" — `pipe_fs_i.h` 의 `#define PIPE_DEF_BUFFERS 16` · `head` / `tail` · `rd_wait, wr_wait` · `readers` · `writers` — `fs/pipe.c` 의 `too_many_pipe_buffers_soft` 와 `anon_pipe_write` — `ipc/mqueue.c` 의 `struct posix_msg_tree_node` · `struct rb_root msg_tree` — unix(7) 의 세 소켓 종류 · "Abstract sockets automatically disappear when all open references to the socket are closed" · "a nonportable Linux extension" · `SO_PEERCRED`("those that were in effect at the time of the call to connect(2), listen(2), or socketpair(2)") · unlink 는 호출자 몫 — shm_overview(7) 의 kernel persistence 와 `/dev/shm` — mq_overview(7) 의 "The default value for msg_max is 10" · "msgsize_max is 8192 bytes" · kernel persistence — mq_send(3) 의 "decreasing order of priority, with newer messages of the same priority being placed after older messages" — write(2) 의 `EPIPE`("seen only if the program catches, blocks or ignores this signal") — send(2) 의 `MSG_NOSIGNAL`("The EPIPE error is still returned") — PostgreSQL 의 "only available on operating systems providing the getpeereid() function, the SO_PEERCRED socket parameter, or similar mechanisms" — Node `src/node.cc` `ResetSignalHandlers` 의 `(nr == SIGPIPE || nr == SIGXFSZ) ? SIG_IGN : SIG_DFL` — HotSpot `signals_posix.cpp` 의 "Ignore SIGPIPE and SIGXFSZ" — Java `Process` 의 "limited buffer size … may cause the process to block, or even deadlock" — Node child_process 의 "limited (and platform-specific) capacity" · `maxBuffer`("If exceeded, the child process is terminated and any output is truncated … Default: `1024 * 1024`") — CS:APP 목차의 10.8 · 10.9 · 11.4 · 12.5.
- 바꾼 질문의 답을 다시 계산했다: 16 × 16 KiB = 262,144 · 8 × 50만 = 4,000,000.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 06 의 합

- 본 줄: 3,169줄(주제 다섯 × 네 파일).
- 고친 것: 사실 1 · 질문정답 2 · 낡음 5 · 이해 12 · 문장 0. 제안 2 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 한 곳을 고쳤다 — 26번 질문 10 에 "4.1의"를 넣어 판에 따라 답이 둘이 되는 것을 막았다. 그 밖의 질문은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 8 · 8 · 9)와 번호 · 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: `notes-check.yml` 의 명령 넷 통과(검사기 테스트 335 · 동기화 스크립트 테스트 35 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check`).

### 다른 영역에 알릴 것 (묶음 06)

- Netty 4.2 에서 바뀐 것 셋(epoll 전송의 채널 이벤트는 레벨 트리거로 · `EventExecutorGroup` 을 받는 `addLast` 류 deprecated · `NioEventLoopGroup` deprecated 와 새 그룹의 스레드 이름)은 Netty 를 다루는 다른 글에도 닿는다. 이름이 보이는 곳: `cs/os/36-server-concurrency-architectures` · `cs/language/14-concurrency-models`(이 영역의 36번은 뒤 묶음에서 본다).

### 다음 묶음이 알아야 할 것 (묶음 06 뒤)

- 이 묶음의 어긋남은 **라이브러리의 큰 판이 올라가며 기본 동작이 바뀐 것**(Netty 4.1 → 4.2)과 **글이 "man 은 이렇게 적지만 소스는 다르다"고 적어 둔 곳을 그 사이 man 이 따라잡은 것**(pipe(7) 의 2페이지 · execve(2) 의 문장)에서 나왔다. 근거 목록에 가지 이름(4.1 · v1.x)이 박힌 줄은 다음 가지의 같은 파일을 한 번 받아 본다. 36번은 Netty 를 다시 다룬다.
- `fs/eventpoll.c` 는 v7.0 뒤 master 에서 개요 주석이 새로 쓰였다 — 글이 master 를 링크하고 따옴표로 옮긴 문장은 태그가 아니라 master 에서 찾는다.
- 버그 사이트(bugs.openjdk.org)가 열리지 않으면 판의 경계는 `openjdk/jdk` · `jdk11u` · `jdk8u` 의 태그 둘에서 파일이나 낱말이 있는지로 확인할 수 있다. `4-study.md` 의 "앞 절"은 이 묶음에서도 다섯 곳이 두세 절 앞을 가리켰다(28 · 30).

## 묶음 07 (31 ~ 35) — 2026-12-23

기준: `origin/main` a6b11ef7 (작업 트리의 앞 커밋 7f77355b 위에서 이었다). 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

공통으로 대조한 출처(받아 둔 원문은 저장소에 싣지 않았다):

- 리눅스 v7.0 태그: `kernel/sched/loadavg.c` · `include/linux/sched/loadavg.h` · `kernel/sched/core.c` · `kernel/fork.c` · `include/linux/sched.h` · `fs/proc/stat.c` · `Documentation/accounting/psi.rst` · `Documentation/admin-guide/sysctl/kernel.rst` · `Documentation/admin-guide/md.rst` · `Documentation/driver-api/md/raid5-ppl.rst` · `raid5-cache.rst` · `drivers/md/raid5.c` · `include/linux/raid/pq.h` · `Documentation/filesystems/ext4/checksums.rst` · `fs/btrfs/ioctl.c` · `fs/btrfs/inode.c` · `Documentation/networking/tls.rst` · `msg_zerocopy.rst` · `Documentation/virt/kvm/x86/msr.rst` · `arch/x86/include/asm/cpufeatures.h`. `include/linux/raid/pq.h` 는 v6.8 · v6.12 · v7.1 · v7.2 · v7.3 · master 도 받아 견주었다.
- man7.org 의 man 페이지: vmstat(8) · iostat(1) · mpstat(1) · top(1) · strace(1) · proc_loadavg(5) · proc_stat(5) · md(4) · chattr(1) · sendfile(2) · splice(2) · io_uring(7) · io_uring_setup(2) · io_uring_enter(2).
- OSTEP: 38장(`file-raid.pdf`) · 43장(`file-lfs.pdf`) · 45장(`file-integrity.pdf`) · 부록 B(`vmm-intro.pdf`).
- Gregg 의 "The USE Method" · "Linux Load Averages: Solving the Mystery" · Netflix 의 60초 글 — Axboe 의 "Efficient IO with io_uring"(v0.4) — Linux Journal 6345 — Google Security Blog 의 kCTF 글 — Robin · Irvine 의 논문 — kernelnewbies 의 2.6.20 · 5.1 · 6.6 — WD Red Plus 제품 브리프.
- btrfs-progs 저장소의 문서 원본(`ch-checksumming.rst` · `ch-scrub-intro.rst`) — PostgreSQL 17 · 18 · current(지금은 19) 의 initdb 문서 — nginx `CHANGES` — OpenSSL 3.0 의 `SSL_write.pod` — moby PR #46762 — libuv v1.x 의 ChangeLog · `src/unix/linux.c` — OpenJDK jdk17u · jdk18u · jdk21u 의 `osThread.cpp` 와 jdk17u · jdk19u 의 `FileChannelImpl.c` · jdk20u · jdk21u 의 `FileDispatcherImpl.c` — util-linux 의 `lscpu.c`.

다시 돌린 실험(저장소 밖 임시 자리 · 리눅스 7.0 · gcc 13.3 · e2fsprogs 1.47.0 · Python 3):

- 33번: `balance=1000` / `balance=9000` 의 CRC-32(`0x6afabbf4` · `0x5a8af035`)와 SHA-256 앞 8바이트(`bec355d7b18e77ec` · `7ea085b0d093021e`) · 두 값의 차이가 1비트 — 16 MiB ext4 이미지에서 데이터 블록 1바이트를 바꾸면 `debugfs cat` 이 `balance=9000` 을 조용히 돌려주고 `e2fsck -fn` 이 exit 0 · inode 12 의 1바이트를 바꾸면 `Inode checksum does not match inode` 와 `Inode 12 passes checks, but checksum does not match inode.`(exit 4). 글과 같다.
- 34번: 1 MiB 를 매핑한 뒤 `ftruncate(fd, 0)` → 파일로의 `write` 는 `-1 EFAULT`, 매핑을 직접 읽으면 `Bus error`(exit 135). 글과 같다.
- 계산을 다시 했다: 32번의 12 TB × 8 = 9.6×10¹³비트 · 바꾼 질문의 40 TB ≈ 3.2×10¹⁴비트(3.2회) · 13 mod 4 · 23 mod 5 · 빼기 패리티 둘 — 33번의 8 / 4096 = 0.195% — 35번의 3.1 / 0.13 ≈ 24배 · (4+1)×(4+1)−1 = 24 · 35 · 19.
- 다시 재지 않은 것: 31번의 `strace` 오버헤드(dd bs=1) · vfork 의 D 상태 · 34번의 128 MB 루프백 전송 표 · raw io_uring · seccomp 로 막은 Node — 35번의 최소 KVM 프로그램(VM exit 수와 비용). 읽어서 앞뒤만 견주었다.

### 31-os-observability-tools

본 것: `2-summary.md` 261줄 · `1-question.md` 18줄 · `3-answer.md` 74줄 · `4-study.md` 219줄(합 572줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:123 | 이해 | "PSI(`/proc/pressure/{cpu,memory,io}`)" → "PSI(Pressure Stall Information, `/proc/pressure/{cpu,memory,io}`)" | 풀이 없이 나온 줄임말. 커널 문서 psi 의 제목 "PSI - Pressure Stall Information". | 고침 |
| `2-summary.md`:120 | 이해 | "가능하면 eBPF 계열(…)로 대신한다" → "eBPF(커널이 먼저 검증한 작은 프로그램을 커널 안에서 돌리는 기능 — 대상을 멈추지 않고 이벤트를 모을 수 있다) 계열(…)" | 풀이 없이 나온 낱말. 바로 앞 문장이 ptrace 의 정지 비용을 말하므로 무엇이 다른지가 있어야 "대신한다"가 이어진다. 처음에는 eBPF 자체를 "이벤트를 모으는 장치"로 풀었으나 출처 대조에서 바로잡았다: 이벤트 수집은 쓰임의 하나다(bpf(2): "the kernel statically analyzes the programs before loading them" · 붙는 이벤트로 네트워크 패킷의 도착과 트레이싱 이벤트를 함께 든다). <https://man7.org/linux/man-pages/man2/bpf.2.html> | 고침 |

- 대조해 맞은 것: `loadavg.c` 의 "The global load average is an exponentially decaying average of nr_running + nr_uninterruptible" · `avenrun[n] = avenrun[0] * exp_n + nr_active * (1 - exp_n)` · `calc_load_fold_active` 의 `nr_active = this_rq->nr_running - adjust; nr_active += (long)this_rq->nr_uninterruptible;` · 전역 `calc_load_tasks` · `avenrun` — `loadavg.h` 의 `LOAD_FREQ (5*HZ+1)` · `EXP_1 1884` · `EXP_5 2014` · `EXP_15 2037` — `fs/proc/stat.c` 의 `procs_blocked` = `nr_iowait()` — `core.c` 의 `sched_contributes_to_load`(`TASK_UNINTERRUPTIBLE` 이고 `TASK_NOLOAD` · `TASK_FROZEN` 이 아닐 때) — `sched.h` 의 `TASK_KILLABLE (TASK_WAKEKILL | TASK_UNINTERRUPTIBLE)` — `fork.c` 의 `TASK_KILLABLE|TASK_FREEZABLE` — proc_loadavg(5) 의 "the number of jobs in the run queue (state R) or waiting for disk I/O (state D) averaged over 1, 5, and 15 minutes" — vmstat(8) 의 "The first report produced gives averages since the last reboot … The process and memory reports are instantaneous in either case" · "b: The number of processes blocked waiting for I/O to complete" — iostat(1) 의 `%util`("Device saturation occurs when this value is close to 100% for devices serving requests serially. But for devices serving requests in parallel, such as RAID arrays and modern SSDs, this number does not reflect their performance limits") · `-y` — strace(1) 의 `--seccomp-bpf`("has no effect unless -f/--follow-forks is also specified … not applicable to processes attached using -p/--attach option") — psi 문서의 "CPU full is undefined at the system level, but has been reported since 5.13, so it is set to zero for backward compatibility" — sysctl 문서의 `perf_event_paranoid`("The default value is 2") — `osThread.cpp` 의 `nid=0x%x`(jdk17u)와 10진 `nid=`(jdk18u · jdk21u) — Gregg 의 USE 정의 셋("the average time that the resource was busy servicing work" · "the degree to which the resource has extra work which it can't service, often queued" · "the count of error events") · 1993년 Urlichs 의 패치와 "system load averages" · 60초 글의 명령 열의 차례.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 32-raid

본 것: `2-summary.md` 279줄 · `1-question.md` 19줄 · `3-answer.md` 78줄 · `4-study.md` 195줄(합 571줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:96 | 낡음 | "커널 인터페이스는 `raid6_gen_syndrome`·`raid6_recov_2data`다(include/linux/raid/pq.h)" → 괄호에 "7.2부터의 이름이다. 7.1까지는 `raid6_call.gen_syndrome`·`raid6_2data_recov`였다"를 더함 | `include/linux/raid/pq.h` 를 태그로 견줌: v6.8 · v6.12 · v7.0 · v7.1 에는 `struct raid6_calls` 의 `void (*gen_syndrome)(int, size_t, void **);` 와 `extern void (*raid6_2data_recov)(…)` 가 있고 글의 두 이름은 없다. v7.2 · v7.3 · master 에는 `void raid6_gen_syndrome(int disks, size_t bytes, void **ptrs);` · `void raid6_recov_2data(…)` 가 있다. 글의 재현 환경(7.0)에서는 글의 이름이 없다. <https://github.com/torvalds/linux/blob/v7.2/include/linux/raid/pq.h> | 고침 |
| `2-summary.md`:97 | 사실 | "평소·디스크 1개 고장 때 성능은 RAID5와 비슷하고" → "RAID5보다 조금 낮지만 비슷하고" | md(4) RAID6: "The performance for RAID6 is slightly lower but comparable to RAID5 in normal mode and single disk failure mode. It is very slow in dual disk failure mode, however." — 글의 요약이 원문보다 좁았다. <https://man7.org/linux/man-pages/man4/md.4.html> | 고침 |
| `2-summary.md`:145 | 이해 | "쓰던 구간만 resync한다" → "resync(데이터와 패리티·사본을 다시 맞추는 일)한다" | 풀이 없이 처음 나온 낱말(뒤의 장애 시나리오 2 · 정답 7 도 쓴다). | 고침 |
| `2-summary.md`:212 | 이해 | "읽을 수 없는 섹터(LSE·URE)" → "(LSE. 복구 불가 읽기 오류, 곧 URE(unrecoverable read error)라고도 한다)" | 장애 시나리오 1 의 제목과 정답 6 의 제목이 URE 를 쓰는데 풀이가 없었다. 본문 125줄이 같은 것을 "복구 불가 읽기 오류율"로 적는다. 처음에는 URE 를 "데이터시트의 말"로 적었으나 출처 대조에서 바로잡았다: 글이 인용한 WD Red Plus 브리프의 표기는 "Non-recoverable errors per bits read"이고 URE 라는 말은 없다. | 고침 |
| `2-summary.md`:217 | 이해 | "핫 스페어를 둬" → "핫 스페어(미리 꽂아 두어 고장이 나면 바로 재구축에 들어가는 예비 디스크)를 둬" | 풀이 없이 나온 낱말(115줄의 그림에도 나온다). | 고침 |

- 대조해 맞은 것: OSTEP 38.2(fail-stop) · 38.4(청크) · 38.5(RAID-10 · RAID-01 · consistent-update problem) · 38.6 의 식 38.1(`Pnew = (Cold ⊕ Cnew) ⊕ Pold`) · Figure 38.7 의 배치(0 1 2 3 P0 / 5 6 7 P1 4 / 10 11 P2 8 9) · Figure 38.8 의 표(용량 · "1 (for sure) N/2 (if lucky)" · 랜덤 읽기 N·R / N·R / (N−1)·R / N·R · 랜덤 쓰기 N·R / (N/2)·R / R/2 / (N/4)·R · 쓰기 지연 T / T / 2T / 2T) · 43.13 의 "on parity-based RAIDs, such as RAID-4 and RAID-5, they avoid the small-write problem entirely" · 45.1 의 "Disk scrubbing is useful (most LSEs were found this way)" · 45.2 의 RAID-DP — md(4) 의 RAID6("requires N+2 drives to store N drives worth of data") · SCRUBBING AND MISMATCHES(읽기 오류는 "correct data to be found from other devices and to be written back to the faulty device" · `check` 는 "simply recorded" · `repair` 는 "For RAID5/RAID6 new parity blocks are written. For RAID1/RAID10, all but one block are overwritten with the content of that one block" · "128 could simply mean that a single 64KB check found an error") · `speed_limit_min` 의 기본 1000 — `md.rst` 의 "md will normally refuse to start such an array" · `mdadm --assemble --force` · `md-mod.start_dirty_degraded=1` · `sync_speed_min` / `max`(kibibytes-per-second) — `raid5-ppl.rst` 의 "Such condition is known as the RAID5 Write Hole. Because of this, md by default does not allow starting a dirty degraded array" · "using write-intent bitmap and PPL together is not supported" · "Write performance is reduced by up to 30%-40%" — `raid5-cache.rst` 의 "all writes to the array will hit cache disk first" — `raid5.c` 의 세 갈래("starting dirty degraded array with PPL." · `ok_start_degraded` 면 "starting dirty degraded array - data corruption possible." · 아니면 "cannot start dirty degraded array.") — WD Red Plus 브리프의 "Non-recoverable errors per bits read <1 in 10¹⁴".
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 33-data-integrity-checksums

본 것: `2-summary.md` 277줄 · `1-question.md` 19줄 · `3-answer.md` 69줄 · `4-study.md` 197줄(합 562줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:272 | 낡음 | 근거 목록의 "6.14+ O_DIRECT 폴백" → "6.14+ 데이터 체크섬이 있는 파일의 O_DIRECT 쓰기는 버퍼드로 폴백, 7.3+는 폴백 대신 버퍼를 따로 복사(bounce)해 쓴다" | btrfs 문서 Checksumming: "kernel starting with version 6.14 will force a direct write to fall back to buffered, if the inode requires a data checksum … The kernel starting with version 7.3 will address the unstable buffer by bouncing the buffer if the inode requires data checksums." 7.3 문장은 글을 쓴 뒤에 더해졌다. <https://btrfs.readthedocs.io/en/latest/Checksumming.html> | 고침 |
| `2-summary.md`:275 | 낡음 | "PostgreSQL 18 `initdb --data-checksums`(기본 켜짐) <…/docs/current/app-initdb.html>" → 링크를 `…/docs/18/app-initdb.html` 로 | `current` 는 지금 19 를 가리킨다(받은 쪽의 머리에 "Documentation → PostgreSQL 19", 사이트에 "November 19, 2026: PostgreSQL 19 Released!"). 18 · 19 문서의 문장은 같다("This is enabled by default; use --no-data-checksums to disable checksums") — 글이 "18 문서 기준"이라 적었으므로 링크를 그 판에 묶었다. | 고침 |
| `4-study.md`:79 | 이해 | Q9 힌트 2 "앞 절에서 파일에 붙어 이 체크섬을 꺼 버리는 속성과 …" → "「리눅스 파일 시스템의 현실」 절에서 …" | Q9 는 장애 시나리오 「3. btrfs NOCOW 파일의 조용한 손상」에 붙어 있고 그 앞 절은 「2. RAID1 repair가 틀린 사본으로 덮어씀」이다. `+C` 와 libvirt 는 「리눅스 파일 시스템의 현실」 절에 있다. | 고침 |
| `2-summary.md`:113 | 이해 | "비트 부패가" → "비트 부패(bit rot — 저장해 둔 비트가 시간이 지나며 저절로 바뀌는 일)가" | 풀이 없이 나온 직역 낱말(장애 시나리오 1 의 제목 · 질문 10 도 쓴다). OSTEP 45.7 의 "bit rot". | 고침 |
| `2-summary.md`:139 | 이해 | "`chattr +C`(NOCOW)를 준 파일" → "(NOCOW — 덮어쓸 때 새 자리에 쓰지 않고 제자리에 쓰게 하는 속성)" | 풀이 없이 나온 낱말. chattr(1): "A file with the 'C' attribute set will not be subject to copy-on-write updates." | 고침 |
| `2-summary.md`:66 ~ 72 | 구조 | 제안: 함수 표의 CRC 줄에 "버스트 오류에 강하다"를, Fletcher 줄에 "CRC에 가깝다"를 한 구절씩 더한다. | 정답 4 와 학습 글 Q4 의 정답의 요소가 "CRC는 … 버스트 오류에 강하고 하드웨어로 빠르다"를 드는데 정리 글의 CRC 줄은 "하드웨어·네트워크에서 흔함"뿐이다. Fletcher 쪽은 OSTEP 45.3 에 있다("almost as strong as the CRC"). CRC 의 버스트 오류 문장은 OSTEP 45.3 에 없고 다른 1차 출처를 열지 않아 정리 글에 더하지 않았다. | 제안 |

- 대조해 맞은 것: OSTEP Figure 45.1(LSE 9.40% · 1.40% · 손상 0.50% · 0.05%)과 "1.5 million disk drives" · 3년 — 45.3 의 XOR("two bits in the same position within each checksummed unit change") · 덧셈("not good if the data, for example, is shifted") · Fletcher(`s1 = (s1 + di) mod 255` · `s2 = (s2 + s1) mod 255` · "detecting all single-bit, double-bit errors, and many burst errors") · CRC("divide it by an agreed upon value (k)") · 520바이트 섹터 · "one read and two writes" — 45.5 · 45.6(ZFS 와 둘 다 잃는 경우) · 45.7("nightly or weekly") · 45.8(0.19%) — ext4 checksums 문서의 "metadata checksums were added to all major ext4 and jbd2 data structures … the only supported algorithm is crc32c" — btrfs 문서의 "The whole metadata block has an inline checksum stored in the b-tree node header. Each data block has a detached checksum stored in the checksum tree" · "Since kernel 5.5 there are three more" · CRC32C("not collision-resistant but still good error detection capabilities") · XXHASH(64비트) · Scrub 의 자동 수리("read-write scrub will also automatically repair any damage by copying verified good data from one of the other replicas. Such automatic repair is also carried out when reading metadata or data from a read-write mounted filesystem")와 NOCOW 경고("btrfs has no idea which mirror is good") · "systemd sets +C on journals by default, and libvirt ≥ 6.6 sets +C on storage pool directories by default" — `fs/btrfs/ioctl.c` `btrfs_fileattr_set` 의 `if (inode->vfs_inode.i_size == 0)`(켤 때 · 끌 때 둘 다) — `fs/btrfs/inode.c` 의 `"csum failed root %lld ino %llu off %llu csum … expected csum … mirror %d"` — chattr(1) 의 "the 'C' flag should be set on new or empty files … it is undefined when the blocks assigned to the file will be fully stable" — PostgreSQL 17 initdb(기본 켜짐 문장이 없음)와 18("All checksum failures will be reported in the pg_stat_database view") — md(4) 의 RAID1/10 repair.
- 고치지 않은 것: 정답 9 의 "(도입 버전 [?])" — 글이 스스로 단 표시이고 이번에도 판을 찾지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 34-zero-copy-and-io-uring

본 것: `2-summary.md` 335줄 · `1-question.md` 19줄 · `3-answer.md` 89줄 · `4-study.md` 197줄(합 640줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:76 · `3-answer.md`:31 ~ 32 · `4-study.md`:50 · 106 | 질문정답 | 정리 글 "소켓은 안 된다. (5.12부터 `out_fd`가 파이프면 내부적으로 splice가 된다.)" → "(예외: 5.12부터 `out_fd`가 파이프면 내부적으로 splice가 되어, 이 조건 대신 splice의 조건이 적용된다.)" · 정답 3 은 이 문장이 `out_fd` 줄에 붙어 있던 것을 `in_fd` 줄로 옮김 · 정답의 요소 Q3 의 `in_fd` 줄에 "(5.12부터 `out_fd`가 파이프일 때는 예외)" · 힌트 3 의 "소켓은 `in_fd`가 될 수 없고"에도 "(`out_fd`가 파이프인 예외를 빼면)"(출처 대조에서 더함) | sendfile(2): "The in_fd argument must correspond to a file which supports mmap(2)-like operations (i.e., it cannot be a socket). Except since Linux 5.12 and if out_fd is a pipe, in which case sendfile() desugars to a splice(2) and its restrictions apply." — 5.12 의 문장은 `in_fd` 조건의 예외인데 정답은 `out_fd` 의 설명으로 적어 뜻이 달라져 있었다. 리눅스 7.0 에서 소켓 → 파이프 `sendfile` 은 5바이트를 옮기고 소켓 → 소켓은 `EINVAL` 이었다. 질문 3 의 답("소켓은 안 된다")은 그대로라 질문의 글은 고치지 않았다. <https://man7.org/linux/man-pages/man2/sendfile.2.html> | 고침 |
| `4-study.md`:20 | 이해 | 읽기 전 질문 "앞 절의 sendfile로 … 앞 절의 이득을" → "sendfile 절에서 본 대로 … sendfile의 이득을" | 「TLS가 끼면 zero-copy가 사라지는 이유」의 앞 절은 「MSG_ZEROCOPY」이고 sendfile 절은 그 셋 앞이다. | 고침 |
| `4-study.md`:43 | 이해 | Q2 힌트 1 "앞 절의 네 번 복사" → "「기준 — read + write의 네 번 복사」 절의 네 번 복사" | Q2 는 sendfile 절에 붙어 있고 그 앞 절은 「mmap + write」다. | 고침 |
| `2-summary.md`:157 | 이해 | "기본 seccomp 프로필이" → "기본 seccomp(프로세스가 부를 수 있는 시스템 콜을 걸러 내는 커널 기능) 프로필이" | 이 글에서 풀이 없이 나온 낱말(156줄에 먼저 나오지만 인용한 조치 목록이라 157줄에 붙였다). | 고침 |
| `4-study.md` 의 「절」 | 구조 | 제안: 「splice — 파이프를 통해 페이지를 옮긴다」와 「MSG_ZEROCOPY — 사용자 버퍼를 복사 없이 보낸다」 두 절에도 읽기 전 질문을 둔다. | 동작·원리의 여덟 절 가운데 이 둘만 학습 글의 「절」에 없다. 절을 더하는 일이라 고치지 않았다. | 제안 |

- 대조해 맞은 것: sendfile(2) 의 "Because this copying is done within the kernel, sendfile() is more efficient than the combination of read(2) and write(2)" · "Before Linux 2.6.33, out_fd must refer to a socket. Since Linux 2.6.33 it can be any file" · "at most 0x7ffff000 (2,147,479,552) bytes" · "may write fewer bytes than requested" · "fall back to read(2) and write(2) in the case where sendfile() fails with EINVAL or ENOSYS" · "remain unmodified until the reader on the other end of out_fd has consumed the transferred data" · "provided one (or both) of them is a pipe" — msg_zerocopy 문서의 "TCP, UDP and VSOCK (with virtio transport)" · "effective at writes over around 10 KB" · 에러 큐 — tls 문서의 "TLS records of maximum length (2^14)" · `TLS_TX_ZEROCOPY_RO`("For device offload only … true zero-copy behavior" · "different versions of the data being used for the original TCP transmission and TCP retransmissions") — `SSL_write.pod` 의 "SSL_sendfile() is available only when Kernel TLS is enabled" — nginx CHANGES 1.21.4(2021-11-02)의 "Feature: support for SSL_sendfile() when using OpenSSL 3.0." — Axboe 글의 "post spectre/meltdown days" · 4.0 의 "single producer and single consumer ring buffer" · 4.1 의 SQE 64바이트 · 4.2 의 간접 배열 · "By default, the CQ ring is twice the size of the SQ ring" · "Completion events may arrive in any order" · 8.3 KERNEL SIDE POLLING — io_uring_setup(2) 의 "5.11 also allows using this as non-root, if the user has the CAP_SYS_NICE capability. In 5.13 this requirement was also relaxed" — sysctl 문서의 `io_uring_disabled` 0 · 1 · 2 와 `io_uring_group` 의 -1 — kernelnewbies 5.1(io_uring) · 6.6("Add a sysctl to disable io_uring system-wide") — Google 글의 "60% of the submissions exploited the io_uring component" · "used in all the submissions which bypassed our mitigations" · ChromeOS · Android · "It is disabled on production Google servers" · "safe only for use by trusted components" — moby PR #46762(제목 "seccomp: block io_uring_* syscalls in default profile" · 마일스톤 25.0.0) — libuv ChangeLog 의 1.45.0 "linux: introduce io_uring support" · 1.49.0 "linux: disable SQPOLL io_uring by default" 와 `uv__iou_get_sqe` 의 "By default, the SQPOLL is not created" — jdk17u `transferTo0` 의 `sendfile64` 뿐 · jdk19u 도 같음(그 판의 `copy_file_range` 는 다른 함수) · jdk20u `FileDispatcherImpl.c` 에 `copy_file_range` → `sendfile64` · jdk21u 의 `EINVAL` · `ENOSYS` · `EXDEV` · `EOPNOTSUPP` — Linux Journal 의 "copied at least four times, and almost as many user/kernel context switches" · `write` 가 SIGBUS 로 끊긴다는 서술 · 파일 리스.
- io_uring_setup(2) 에는 "Certain stable kernels older than 5.13 may also support unprivileged SQPOLL" 이 더 있다 — 바꾼 질문 Q7 의 답(5.12 에서 `CAP_SYS_NICE`)은 메인라인 기준으로 맞아 그대로 두었다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 35-virtualization-hypervisor

본 것: `2-summary.md` 273줄 · `1-question.md` 17줄 · `3-answer.md` 72줄 · `4-study.md` 158줄(합 520줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `4-study.md`:21 | 이해 | 읽기 전 질문 "앞 절에서 vCPU는 호스트의 스레드였다" → "2절에서 …" | 4절의 앞 절은 3절(메모리)이고 "vCPU = 호스트 스레드"는 2절(KVM)에 있다. | 고침 |
| `4-study.md`:56 | 이해 | Q6 힌트 1 "vCPU가 호스트에서 무엇인지(앞 절)" → "(2절)" | 위 줄과 같다 — Q6 은 4절에 붙어 있다. | 고침 |
| `2-summary.md`:213 | 이해 | "p99 지연이 오른다" → "p99 지연(요청 100개 가운데 가장 느린 1개쯤이 겪는 지연)이 오른다" | 풀이 없이 나온 줄임말(28번에서 고친 것과 같은 풀이). | 고침 |

- 대조해 맞은 것: OSTEP 부록 B 의 절(B.3 Virtualizing the CPU · B.4 Virtualizing Memory · B.5 The Information Gap) · "limited direct execution" · 트랩 핸들러를 설치하려는 순간을 VMM 이 기억해 두는 서술 · virtual / physical / machine · 하드웨어가 관리하는 TLB 의 aside 와 섀도 페이지 테이블([AA06]) · VMM 수준 "software TLB" · idle 루프와 두 번의 zeroing — Robin · Irvine 의 "seventeen instructions violate Requirement 3" 과 3.1.3 "PUSHF and POPF Instructions" — kernelnewbies 2.6.20 의 "Released 5 February, 2007" · "adds a driver for Intel's and AMD's hardware virtualization extensions" · "Each virtual machine is a process on the host; a virtual CPU is a thread in that process" — KVM MSR 문서의 `steal`("the amount of time in which this vCPU did not run, in nanoseconds. Time during which the vcpu is idle, will not be reported as steal time") · `version`("a sequence counter … both equal and even. An odd version indicates an in-progress update") — proc_stat(5) 의 "steal (since Linux 2.6.11) (8) Stolen time" — top(1) 의 "st : time stolen from this vm by the hypervisor" — mpstat(1) 의 `%steal`("involuntary wait by the virtual CPU or CPUs while the hypervisor was servicing another virtual processor") — `cpufeatures.h` 의 `X86_FEATURE_HYPERVISOR … "hypervisor" Running on a hypervisor` — `lscpu.c` 의 "Hypervisor vendor:" · "Virtualization:".
- 반가상화 aside 의 자리: 원문에서 이 상자는 B.5 제목 바로 위(10쪽 머리)에 놓여 있고 상자의 글은 B.5 의 demand zeroing 을 가리킨다. 글의 "B.4 aside"는 상자가 놓인 자리로는 맞아 그대로 두었다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 07 의 합

- 본 줄: 2,865줄(주제 다섯 × 네 파일).
- 고친 것: 사실 1 · 질문정답 1 · 낡음 3 · 이해 14 · 문장 0. 제안 2 · 확인하지 못함 0.
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 다섯 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 10 · 10 · 10 · 8)와 번호 · 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335 통과 · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check` 통과. 동기화 스크립트 테스트(35)는 여덟 번 돌려 한 번만 전부 통과했고 나머지는 `MainOverHttpTest` 의 둘이 떨어졌다 — 고친 것을 치워 둔 상태에서도 똑같이 떨어진다. 테스트가 `time.sleep` 을 통째로 바꿔 놓고 잠든 횟수를 세는데, 기계가 바쁠 때(그때 load 40) 다른 스레드의 짧은 대기(0.001 ~ 0.05초)가 함께 세어진 것이다. 이번 묶음은 스크립트를 건드리지 않았다.

### 다른 영역에 알릴 것 (묶음 07)

- PostgreSQL 문서의 `current` 링크는 2026-11-19 부터 19 를 가리킨다. "PostgreSQL 18 문서"라고 적고 `docs/current/` 로 링크한 글은 링크가 다른 판으로 간다 — 판을 적은 링크는 `docs/18/` 꼴로 묶는 편이 낫다(PostgreSQL 을 다루는 `cs/database` 의 글들).
- `scripts/sync/tests` 의 `MainOverHttpTest` 둘은 기계가 바쁠 때 떨어진다(위 합의 검사 줄) — 글이 아니라 테스트의 일이라 여기서는 알리기만 한다.

### 다음 묶음이 알아야 할 것 (묶음 07 뒤)

- 이 묶음의 어긋남은 **커널 master 를 링크한 근거 줄의 이름이 그 사이 태그에 들어오거나 바뀐 것**(`pq.h` 의 두 이름은 7.2부터)과 **문서의 `current` · `latest` 링크가 다음 판으로 넘어간 것**(PostgreSQL 19 · btrfs 문서의 7.3 문장)에서 나왔다. 글이 커널 함수 이름을 적으면 v7.0 태그와 master 둘에서 찾아본다.
- man 페이지의 "Except …" 문장은 앞 문장의 예외다 — 정답이 그 문장을 다른 인자의 설명에 붙여 둔 곳이 있었다(34번). `4-study.md` 의 "앞 절"은 이 묶음에서도 다섯 곳이 두세 절 앞을 가리켰다(33 · 34 · 35).
- 36번은 Netty 를 다시 다룬다(묶음 06 의 4.2 변화 셋) · 37번은 증상 색인이라 31번의 문장(load · `b` · `%util` · PSI)을 되가리킨다.

## 묶음 08 (36 ~ 38) — 2026-12-23

기준: `origin/main` a6b11ef7(작업 가지의 앞 커밋 35853839 위). 검사기 `check_notes.py --all` 은 시작 전 873 PASS / 0 FAIL, 끝난 뒤에도 같다.

이 묶음에서 받아 대조한 출처(원문은 저장소에 싣지 않았다): Kegel 의 C10K 글 · JEP 444 · 491 · nginx 문서와 CHANGES · Tomcat 10.1 · 11 커넥터 문서 · Microsoft Learn 의 IOCP 글(문서 저장소의 원문) · Java 21 `Executors` Javadoc · Netty 4.1 · 4.2 소스 · OpenJDK 소스(`LinuxAsynchronousChannelProvider` · `os.hpp` · jdk8u `jvm.cpp`) · 리눅스 v7.0 · v7.1 · master 소스 · HikariCP 태그 4.0.3 · 5.0.1 · 5.1.0 · dev · Reactor Netty · reactor-core 소스 · socket(7) · Schmidt 의 패턴 논문 넷(Proactor · HS-HA · LF · Acceptor-Connector)과 POSA2 쪽 · glibc 소스 · Jones 와 Reeves 의 글 · Ringer 의 메일 · LWN 752063 · 322823 · PostgreSQL 위키 · 커밋 · 11.2 릴리스 노트 · 커널 커밋 다섯(GitHub API) · IERS Bulletin C 43 · Red Hat 문서 셋 · Launchpad 버그 #317781(본문과 댓글 45 · 54) · kernelnewbies 2.6.30 · ext4 admin guide.

### 36-server-concurrency-architectures

본 것: `2-summary.md` 325줄 · `1-question.md` 19줄 · `3-answer.md` 96줄 · `4-study.md` 208줄(합 648줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:37 · `4-study.md`:110 | 질문정답 | 정답 3 은 accept 를 나누는 방법을 둘(main reactor · `SO_REUSEPORT`)만 든다 → 한 줄을 더함: 정리 글은 워커들이 공유 리슨 소켓에서 직접 accept 하는 방식(nginx · `EPOLLEXCLUSIVE`)도 들고, 이것을 둘 가운데 하나로 들어도 맞다. 정답의 요소 Q3 의 넷째 줄에도 같은 괄호 | 질문 3 은 "두 방법"을 묻는데 정리 글 82 ~ 85줄은 셋을 든다. 질문의 글은 고치지 않고 정답이 셋을 다 받게 했다. nginx 문서 `accept_mutex`: "There is no need to enable accept_mutex on systems that support the EPOLLEXCLUSIVE flag (1.11.3) or when using reuseport." <https://nginx.org/en/docs/ngx_core_module.html#accept_mutex> | 고침 |
| `2-summary.md`:124 | 질문정답 | "대가(LF 논문의 지적): …" → 괄호에 "논문은 네트워크 I/O 스레드가 준비 알림으로 요청을 받아 큐로 워커에 넘기는 이 꼴의 스레드 풀을 Half-Sync/Half-Reactive라 부른다"를 더함 | 질문 6 이 "Half-Sync/Half-Reactive 스레드 풀보다"라고 묻는데 이 이름이 정리 글의 본문에 없었다(근거 목록에만). LF 논문: "create a thread pool based on the Half-Sync/Half-Reactive variant of the Half-Sync/Half-Async pattern" · "a context switch to pass a request message between the network I/O thread and a worker thread". <https://www.dre.vanderbilt.edu/~schmidt/PDF/lf.pdf> | 고침 |
| `2-summary.md`:135 | 질문정답 | 장점 줄에 "서버 안에 큐를 더 두지 않아 우선순위 역전(급한 요청이 덜 급한 요청 뒤에서 기다리는 일)도 줄일 수 있다"를 더함 | 정답 6 의 "우선순위 역전 가능성이 준다"가 정리 글에 없었다. LF 논문 Consequences: "It can minimize priority inversion because no extra queueing is introduced in the server." | 고침 |
| `2-summary.md`:136 · 287 · `3-answer.md`:62 · `4-study.md`:69 · 133 | 사실 | "큐가 없으니 이벤트를 버리거나 우선순위를 다시 매길 수 없다" → "드러난 큐가 없으니 … 다시 매기기 어렵다. 논문은 우회로 서비스 등급마다 리더/팔로워 그룹을 따로 두는 길을 든다" · 핵심 문장 · 정답 6 · 정답의 요소 · 힌트 3 도 "어렵다"로 | LF 논문 Lack of flexibility: "it is harder to discard or reorder events because there is no explicit queue. One way to provide this functionality is to offer different levels of service by using multiple Leader/Followers groups in the application" — 글의 요약이 원문보다 넓었다. | 고침 |
| `2-summary.md`:277 · 326 | 사실 | "괄호 카운트는 5.x 소스에 있고 4.0.3에는 없다" → "5.1.0부터 소스에 있고 5.0.1·4.0.3에는 없다(그 판들은 `…ms.`로 끝난다)" · 근거 줄에 "(5.1.0부터)" | `HikariPool.createTimeoutException` 을 태그로 견줌: 4.0.3 · 5.0.1 은 `"… request timed out after " + elapsedMillis(startTime) + "ms."`, 5.1.0 · dev 는 `"ms " + "(total=" + getTotalConnections() + ", active=" + … + ", waiting=" + … + ")"`. <https://github.com/brettwooldridge/HikariCP/blob/HikariCP-5.1.0/src/main/java/com/zaxxer/hikari/pool/HikariPool.java> | 고침 |
| `2-summary.md`:209 · 317 | 낡음 | Netty 코드 예 아래에 한 줄을 더함: 위 코드는 4.1의 꼴이고, 4.2에서는 `NioEventLoopGroup`이 deprecated이며 `new MultiThreadIoEventLoopGroup(1, NioIoHandler.newFactory())`처럼 쓴다. 옛 클래스도 동작하고 기본 스레드 수(CPU×2)는 같다. 근거 목록에 4.2 줄 | 4.2 의 `NioEventLoopGroup`: "@deprecated Use {@link MultiThreadIoEventLoopGroup} with {@link NioIoHandler#newFactory()}." · `MultiThreadIoEventLoopGroup(int nThreads, IoHandlerFactory ioHandlerFactory)` · 4.1 과 4.2 의 `MultithreadEventLoopGroup` 은 둘 다 `NettyRuntime.availableProcessors() * 2`. 27번(묶음 06)의 고침과 같은 사실이다. <https://github.com/netty/netty/blob/4.2/transport/src/main/java/io/netty/channel/nio/NioEventLoopGroup.java> | 고침 |
| `2-summary.md`:251 | 낡음 | "스레드 덤프에서 `nioEventLoopGroup-*`(…)" 의 괄호에 "Netty 4.2의 새 그룹 `MultiThreadIoEventLoopGroup`을 쓰면 `multiThreadIoEventLoopGroup-*`"를 더함 | 27번 221줄과 같은 근거(`DefaultThreadFactory.toPoolName` — 그룹 클래스의 짧은 이름). | 고침 |
| `2-summary.md`:46 | 이해 | "27번의 manual stack management가 없다" → "… manual stack management, 곧 다음에 이어 할 일의 상태를 손으로 싸 두는 부담이 없다" | 풀이 없이 나온 영어 낱말(OSTEP 33.7 의 말). | 고침 |
| `2-summary.md`:116 | 이해 | "POSA2의 Half-Sync/Half-Async는" → "… Half-Sync/Half-Async(아래에서는 HS/HA로 줄여 쓴다)는" | 120줄부터 "HS-HA 논문" · "HS/HA"가 풀이 없이 나온다. | 고침 |
| `2-summary.md`:154 | 이해 | "전통 Tomcat BIO" → "전통 Tomcat BIO(블로킹 I/O 커넥터)" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:271 | 이해 | "`acceptCount`, LB" → "LB(로드 밸런서)" | 풀이 없이 나온 줄임말(27번과 같은 풀이). | 고침 |

- 대조해 맞은 것: Kegel 의 다섯 전략("Serve many clients with each thread, and use nonblocking I/O and level-triggered readiness notification" · "… readiness change notification" · "… asynchronous I/O and completion notification" · "Serve one client with each server thread" · "Build the server code into the kernel")과 "If each thread gets a 2MB stack …, you run out of *virtual memory* at (2^30 / 2^21) = 512 threads on a 32 bit machine with 1GB user-accessible VM" — `page_64_types.h`(v7.0 · master)의 `THREAD_SIZE_ORDER (2 + KASAN_STACK_ORDER)` — JEP 444 의 리틀의 법칙 예(50ms · 200 · 10 · 2000 · 100)와 "Virtual threads are not faster threads … They exist to provide scale (higher throughput), not speed (lower latency)" · JEP 491(Release 24 · "eliminate nearly all cases") — nginx `worker_processes`(기본 1 · "setting it to the number of available CPU cores would be a good start") · `accept_mutex`(기본 off · "Prior to version 1.11.3, the default value was on") · CHANGES 1.11.3("now the \"accept_mutex\" directive is turned off by default" · "now nginx uses EPOLLEXCLUSIVE on Linux") · `reuseport`(1.9.1 · "SO_REUSEPORT socket option on Linux 3.9+") — socket(7) `SO_REUSEPORT`("improved load distribution as compared to traditional techniques such using a single accept(2)ing thread that distributes connections, or having multiple threads that compete to accept(2) from the same socket") — Tomcat 10.1 · 11 의 `maxConnections`("The default value is 8192") · `maxThreads` 200 — Proactor 논문("The primary advantage of using the Proactor pattern is that multiple concurrent operations can be started and can run in parallel without necessarily requiring the application to have multiple threads") — HS-HA 논문("Systems cannot devote an unlimited amount of resources to buffer messages in the queueing layer" · "put a task to sleep" · "have the queueing layer discard messages … the sender will eventually timeout and retransmit" · BSD UNIX 의 큐잉 층) — LF 논문의 Consequences 넷과 Known Uses(`ACE_TP_Reactor` · TAO) — IOCP 글("queued in first-in-first-out (FIFO) order" · "released in last-in-first-out (LIFO) order" · concurrency value) — `Executors` Javadoc("operating off a shared unbounded queue") — `LinuxAsynchronousChannelProvider` 의 `new EPollPort(this, ThreadPool.getDefault())` · `WindowsAsynchronousChannelProvider` 의 `Iocp` — `os.hpp` 의 `OS_NATIVE_THREAD_CREATION_FAILED_MSG` 와 jdk8u `jvm.cpp` 의 "unable to create new native thread" — `sock_reuseport.c` 의 `reuseport_select_sock`(BPF 결과가 없으면 "fall back to hash usage") — Reactor Netty 의 `"reactor-" + name` · `"epoll"` — POSA2 쪽의 "17 interrelated patterns".
- 다시 돌린 것: 유휴 스레드 1000개(리눅스 7.0 · glibc 2.39 · 기본 스택 8192KB). `VmSize` 2688 → 8198952 kB · `VmRSS` 1424 → 10024 kB · 256KB 스택은 `VmSize` 262952 kB · `VmRSS` 10088 kB — 글의 기록(8198956 · 10088 · 262956)과 같은 크기다. 글의 수는 고치지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 2 · 질문정답 3 · 낡음 2 · 이해 4 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 37-os-symptom-index

본 것: `2-summary.md` 430줄 · `1-question.md` 19줄 · `3-answer.md` 114줄 · `4-study.md` 216줄(합 779줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:388 | 질문정답 | `max_dir_size_kb` 줄 끝에 "옵션은 `findmnt -o OPTIONS <마운트>`로, 그 디렉터리 자체의 크기는 `ls -ld`로 본다"를 더함 | 질문 6 은 원인 셋의 "확인 명령"을 묻고 정답 6 · 정답의 요소는 `findmnt` 와 `ls -ld` 를 드는데, 정리 글에는 이 원인의 확인 명령이 없었다. v7.0 `fs/ext4/super.c` `_ext4_show_options`: `if (nodefs \|\| sbi->s_max_dir_size_kb) SEQ_OPTS_PRINT("max_dir_size_kb=%u", …)` — 값을 준 마운트는 옵션 목록에 보인다. | 고침 |
| `2-summary.md`:10 | 이해 | "이 노트는 그 **역방향 색인**이다." 뒤에 "아래에서 leaf는 원인 하나를 깊이 다루는 이 영역의 개별 노트를 가리킨다."를 더함 | 제목과 그림 · 표의 칸 이름에 쓰이는 "leaf"가 풀이 없이 나온다. | 고침 |
| `2-summary.md`:125 | 이해 | "ext4 `index full`" → "ext4 `index full`(디렉터리 색인인 htree의 깊이 한도)" | 115줄의 그림과 이 표에 "htree 한도"가 풀이 없이 나온다. v7.0 `fs/ext4/namei.c`: "Directory (ino: %lu) index full, reach max htree level :%d". | 고침 |
| `2-summary.md`:185 | 이해 | "init·subreaper가 회수" → "init·subreaper(고아가 된 자손을 대신 입양하도록 표시해 둔 프로세스)가 회수" | 풀이 없이 나온 낱말(정답 8 · 정답의 요소도 쓴다). | 고침 |
| `2-summary.md`:192 | 이해 | "PSI io" → "PSI io(Pressure Stall Information, `/proc/pressure/io`)" | 풀이 없이 나온 줄임말(31번과 같은 풀이). | 고침 |
| `2-summary.md`:195 | 이해 | "p99가 100 ms 단위로 튐" → "p99(요청 100개 가운데 가장 느린 1개쯤이 겪는 지연)가 …" | 풀이 없이 나온 줄임말(28 · 35번과 같은 풀이). | 고침 |
| `2-summary.md`:197 | 이해 | "LT의 상시 `EPOLLOUT`" → "LT(레벨 트리거)의 …" | 풀이 없이 나온 줄임말. | 고침 |
| `2-summary.md`:214 · 219 | 이해 | "TSan" → "TSan(ThreadSanitizer — 데이터 경쟁을 잡는 컴파일러 도구)" · "ASan" → "ASan(AddressSanitizer — 잘못된 메모리 접근을 잡는 컴파일러 도구)" | 풀이 없이 나온 줄임말 둘. | 고침 |
| `2-summary.md`:222 | 이해 | "락이 PI 뮤텍스인가" → "락이 PI(우선순위 상속) 뮤텍스인가" | 풀이 없이 나온 줄임말. | 고침 |

- 대조해 맞은 것: 종료 코드 표를 이 환경(리눅스 7.0 · bash 5.2.21)에서 `bash -c 'kill -<SIG> $$'` 로 다시 돌렸다 — 129 `Hangup` · 130(출력 없음) · 132 `Illegal instruction (core dumped)` · 134 `Aborted (core dumped)` · 135 `Bus error (core dumped)` · 136 `Floating point exception(core dumped)` · 137 `Killed` · 139 `Segmentation fault (core dumped)` · 141(출력 없음) · 143 `Terminated` · `exit 256` → 0 · `exit -1` → 255 · 실행 권한 없는 파일 126(`Permission denied`) · 없는 파일 127(`No such file or directory`) · 없는 명령 127(`command not found`) · 한국어 로케일의 `죽었음` · `세그멘테이션 오류`. errno 의 번호와 문자열 열둘(`EINTR` 4 … `EDEADLK` 35)도 Python 으로 다시 뽑아 같았다 — `hung_task.c`: v7.0 은 `"INFO: task %s:%d blocked for more than %ld seconds.\n"`, v7.1 · master 는 `"… blocked%s for more than …"` 와 `t->in_iowait ? " in I/O wait" : ""` · `task_is_hung` 의 `state & (TASK_WAKEKILL \| TASK_NOLOAD \| TASK_FROZEN)` · 커밋 "hung_task: explicitly report I/O wait state in log output"(2026-03-28) — `lib/Kconfig.debug` 의 `DEFAULT_HUNG_TASK_TIMEOUT` `default 120`(이 환경의 값도 120) — `oom_kill.c` 의 `"%s: Killed process %d (%s) …"` · "Out of memory (oom_kill_allocating_task)" · "Memory cgroup out of memory" — `fs/ext4/namei.c` 의 `s_max_dir_size_kb` 검사와 `index full` 경고 — glibc 의 "free(): double free detected in tcache 2" · "malloc(): corrupted top size" · `__fortify_fail ("bit out of range 0 - FD_SETSIZE on fd_set")` · `pthread_create.c` 의 `if (retval == ENOMEM) retval = EAGAIN;` — fork(2) 의 `EAGAIN` 네 한도(`RLIMIT_NPROC` … "for a real user ID" · `threads-max` · `pid_max` · `pids.max`).
- 읽어서만 대조한 것: Node · JDK 21 의 행(이 PC 에는 JDK 8 · Node 18 뿐이라 JDK 쪽은 다시 돌리지 못했다 — 05 · 06번에서 대조한 `WTERMSIG_RETURN` · `Terminator.java` 와 같은 내용이다).
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 9 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 38-os-incidents

본 것: `2-summary.md` 437줄 · `1-question.md` 19줄 · `3-answer.md` 114줄 · `4-study.md` 190줄(합 760줄).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:147 | 질문정답 | 두 번째 구멍의 목록에 한 줄을 더함: "다시 열기 전에 inode가 캐시에서 밀려나면 오류를 여전히 잃을 수 있다(병합 메시지, PostgreSQL 위키)." | 질문 5 의 "무엇은 여전히 남았나"에 정답 5 · 정답의 요소 · 힌트 3("버퍼 쪽과 inode 쪽")이 이것을 드는데 정리 글의 본문에는 없고 근거 목록의 괄호에만 있었다. 병합 커밋 fff75eb2a08c: "Note that we might still lose the error if the inode gets evicted from the cache before anything can reopen it". 위키: "the error can be forgotten if the inode falls out of the inode cache". <https://wiki.postgresql.org/wiki/Fsync_Errors> | 고침 |
| `2-summary.md`:159 | 사실 | "NetBSD·OpenBSD·macOS는 버퍼를 무효화한다." 뒤에 괄호를 더함: 위키는 OpenBSD가 그 뒤 바뀌었다고 덧붙인다 — 고친 man 페이지의 말로는 파일을 가리키는 참조가 모두 닫힐 때까지 뒤의 호출이 계속 실패한다 | 위키의 OpenBSD 줄: "buffers are invalidated, code similar to NetBSD; … UPDATE: a recent commit changed the behaviour, analysis needed; man page updated to say \"To guard against potential inconsistency, future calls will continue failing until all references to the file are closed.\"" — 글의 한 줄이 원문보다 좁았다. | 고침 |
| `4-study.md`:67 | 이해 | Q6 힌트 1 "앞 절 PostgreSQL 타임라인에서 찾아라" → "「사건 2 — PostgreSQL fsyncgate (2018)」 절의 타임라인에서 찾아라" | Q6 은 장애 시나리오 「2. fsync `EIO` 뒤 재시도 성공을 믿는다 — fsyncgate 형」에 붙어 있고, 그 앞 절은 정리 글에서는 시나리오 1, 학습 글의 차례로는 「사건 4」다. 타임라인은 「사건 2」에 있다. | 고침 |
| `2-summary.md`:29 | 이해 | "커널 hrtimer가" → "커널 hrtimer(고해상도 타이머)가" | 제목에도 나오는 낱말이 풀이 없이 처음 나온다. | 고침 |
| `2-summary.md`:111 | 이해 | 타임라인의 "LSFMM 시작" → "LSFMM(리눅스 스토리지·파일 시스템·메모리 관리 서밋) 시작" | 풀이 없이 나온 줄임말. LWN 752063: "the 2018 LSFMM event, which happens to start on April 23". | 고침 |
| `2-summary.md`:139 ~ 140 | 이해 | 복구 줄 아래에 용어 풀이를 더함: *WAL과 redo* — 데이터 파일을 고치기 전에 로그에 먼저 적고, 크래시 뒤 마지막 체크포인트의 시작점부터 다시 적용한다. 체크포인트가 끝나면 이 시작점이 앞으로 옮겨 가고, 새 시작점보다 앞선 로그는 크래시 복구에 더 쓰이지 않는다 | 그림의 "redo 시작점 전진 → 그 블록을 다시 쓸 WAL 기준이 사라짐"이 풀이 없이 나온다. Ringer 의 메일: "didn't advance the redo start position in the control file" · PostgreSQL 커밋: "the only remaining copy of the data is in the WAL". 처음에는 "그 앞의 로그는 다시 쓰이지 않는다"로 적었으나 출처 대조에서 바로잡았다: 경계는 체크포인트가 끝난 때가 아니라 redo 시작점이고, 아카이브된 WAL 은 다른 데에 쓰인다(PostgreSQL 문서 WAL Configuration: "the point in the WAL (known as the redo record) from which it should start the REDO operation" · "When WAL archiving is being done, the WAL segments must be archived before being recycled or removed"). <https://www.postgresql.org/docs/current/wal-configuration.html> | 고침 |
| `2-summary.md`:145 | 이해 | "4.13의 errseq_t가" → "4.13의 errseq_t(writeback 오류를 fd마다 알리려고 4.13에 들어온 오류 기록 값, 아래 「쓰이는 자료구조·알고리즘」)가" | 풀이가 140줄쯤 뒤(자료구조 절)에야 나온다. | 고침 |
| `2-summary.md`:209 | 이해 | "softirq로 미룬다" → "softirq(하드 인터럽트 처리 뒤로 미뤄 도는 커널의 지연 처리 문맥)로 미룬다" | 풀이 없이 나온 낱말. 커밋 4873fa070ae8: "The actual update is deferred to softirq context as the necessary smp function call cannot be invoked from hard interrupt context." | 고침 |
| `2-summary.md`:357 | 이해 | "COTS를 쓸 때는 … 알아 두라" 뒤에 "COTS는 사다 쓰는 기성 제품이다"를 더함 | 풀이 없이 나온 줄임말. 처음에는 풀이를 인용문 안에 넣었으나 Reeves 의 말이 아니어서 출처 대조에서 인용문 밖으로 옮겼다. Reeves: "A good lesson when you fly COTS stuff - make sure you know how it works." | 고침 |
| `4-study.md` 의 「절」 | 구조 | 제안: Q6 을 「사건 2 — PostgreSQL fsyncgate (2018)」 절의 퀴즈로 옮기거나 통합에 둔다. | 질문 6 의 앞 절반(커밋 · 설정 · 릴리스)은 「사건 2」의 타임라인으로 답하고 뒤 절반(내 앱의 할 일)은 시나리오 2 로 답한다 — 지금 붙은 절 하나의 글로는 앞 절반을 답할 수 없다. 질문이 속한 자리를 바꾸는 일이라 고치지 않았다. | 제안 |
| `2-summary.md`:419 | 낡음 | Reeves 글의 "RISKS 게시본" 링크(`users.cs.duke.edu/~carla/mars.html`) | 연결이 30초 안에 맺어지지 않았다(한 번 더 해도 같음). 죽은 링크인지 이쪽 망의 일인지 가르지 못했다. 같은 줄의 첫 링크(UNC 사본)는 열렸고 글의 서술은 그것과 맞는다. | 확인하지 못함 |
| `2-summary.md`:176 · 183 · 429 | 사실 | Red Hat Solution 154793 의 "RHEL 6 GA~6.3" · 154713 의 "RHEL 6.1~6.3" | 두 쪽 모두 Issue 절만 열리고("After insertion of leap second several processes, notably java, reporting high CPU usage" · "Systems repeatedly crash due to NMI Watchdog detecting a hang") Environment 절은 받은 글에 없었다(구독자 전용 · 스크립트로 그리는 자리). 판의 범위는 대조하지 못했다. | 확인하지 못함 |

- 대조해 맞은 것: Jones 의 글(12-07 · 워치독 타이머 · 정보 버스 뮤텍스 · "fortuitously" · C 인터프리터 · "it was probably caused by a hardware glitch" · "each resulting in losses of data" · Sha · Rajkumar · Lehoczky 1990) — Reeves 의 글(12-15 · bc_sched 최고 · bc_dist 3위 · 8 Hz · "select, which had called pipeIoctl(), which had called selNodeAdd()" · `pipeWrite()` · "a mutual exclusion semaphore used within the select() mechanism" · "No science or engineering data is lost that has already been collected" · "In less that 18 hours" · 걱정 넷 · "deliberately left out by Wind River in the default selectLib() service for optimum performance" · "although this is not documented" · "No, we did not use the vxWorks shell" · "not \"fortuitously\" left enabled but remain in the software by design" · "We did not expect nor test the \"better than we could have ever imagined\" case" · 링 버퍼) — Ringer 의 메일(2018-03-28 · "all writes since the last SUCCESSFUL fsync" · AS_EIO · `errors=remount-ro` · "faking up a backup label") — LWN 752063(checkpointer · "even in 4.13 and later kernels, the checkpointer will not see any errors that happened before it opened the file" · USB · DIO · "start on April 23") — 커널 커밋 b4678df184b3(Wilcox · 2018-04-24 · "This turns out to be a regression for some applications, notably Postgres" · stable Cc)와 병합 fff75eb2a08c(2018-04-30 · `errseq-v4.17`) — PostgreSQL 위키의 리눅스 세 줄 · FreeBSD · InnoDB · WiredTiger · ZFS — PostgreSQL 커밋 9ccdd7f66e33(2018-11-19 · `data_sync_retry` "defaults to off" · "Back-patch to all supported releases" · "Author: Craig Ringer, with some adjustments by Thomas Munro")과 11.2(2019-02-14 · "By default, panic instead of retrying after fsync() failure") — Bulletin C 43(2012-01-05 · 23h 59m 60s) — 커널 커밋 4873fa070ae8 · f55a6faa3843 · 5baefd6d8416(작성 2012-07-10 · 커밋 07-11 Gleixner · stable Cc · sheeri.com 링크 · `on_each_cpu()` · "see the new time but operate on stale offsets")와 v3.5-rc7 태그(2012-07-14) — Red Hat 15145("stepping the system clock back by one second on the first clock update after 0:00 UTC" · "futex heavy applications" · "RHEL 6.8 and RHEL 7.2 introduced an option to smear the leap second when Chrony is running on the NTP server(s)" · "all clients … only pointing to servers that are performing the smear in an identical fashion") — Launchpad #317781(2009-01-16 · 2.6.28-4 · "pretty much any file written to by any application (during the previous boot) was 0 bytes")과 Ts'o 의 댓글 45(03-06) · 54(03-07 — 세 패턴 · "(3) is the ***only*** thing which is guaranteed not to lose data" · "The application is truncating the files" · "*both* XFS and ext4 does delayed allocation") — LWN 322823(03-11 · "five seconds" · "it can still take a minute or so (with the default settings)" · 30초 · 5초 · "queued for 2.6.30" · 패치 셋) — kernelnewbies("released on the 9th of June, 2009")와 태그 v2.6.30(커밋 07a2039b8eb0 · 2009-06-10 03:05 UTC) — ext4 admin guide 의 `auto_da_alloc(*)`("roughly the same level of guarantees as ext3") · `data_err=ignore(*)` · `abort` — v7.0 `page-io.c` 의 `DATA_ERR_ABORT` → `jbd2_journal_abort` · v4.16 `jbd2/commit.c` 의 `JBD2_ABORT_ON_SYNCDATA_ERR` — `lib/errseq.c`("an unsigned 32-bit value" · `ERRSEQ_SEEN`) — pi-futex 문서("The pi_state includes an rt-mutex").
- 다시 돌린 것: 로컬 흉내(리눅스 7.0 · `pthread_cond_timedwait` 의 기한 = 지금 + 0.5초 · 2초 동안). 정상 4회 · sys 0.00초, 기한에서 1초를 빼면 624,094회 · sys 1.82초 — 글의 기록(4회 대 135만 회 · sys 1.79초)과 같은 모양이다(횟수는 그때의 부하에 따라 다르다). 글의 수는 고치지 않았다.
- 문장 다듬기: 0줄.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 7 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### 묶음 08 의 합

- 본 줄: 2,187줄(주제 셋 × 네 파일).
- 고친 것: 사실 3 · 질문정답 5 · 낡음 2 · 이해 20 · 문장 0. 제안 1 · 확인하지 못함 2.
- 질문의 글(`1-question.md`)은 한 글자도 고치지 않았다.
- 불변식 1 의 기계 확인: 주제 셋 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10)와 번호 · 정답 제목 수가 `origin/main` 과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335 통과 · 동기화 스크립트 테스트 35 통과(세 번 돌려 세 번 모두) · `check_notes.py --all` 873 PASS / 0 FAIL · `gen_area_readme.py --check` 통과.

### 다른 영역에 알릴 것 (묶음 08)

- HikariCP 의 타임아웃 메시지에 풀 카운트(`total=… active=… idle=… waiting=…`)가 붙는 것은 5.1.0부터다(5.0.1 까지는 `…ms.`로 끝난다). 이 메시지를 "5.x"로 적은 글이 있으면 같은 고침이 필요하다(`cs/database` · `cs/reliability` 의 커넥션 풀 글).
- Netty 4.2 에서 `NioEventLoopGroup` 은 deprecated 이고 스레드 이름도 그룹 클래스를 따라 달라진다 — `new NioEventLoopGroup(…)` 코드 예와 `nioEventLoopGroup-*` 스레드 이름을 적은 다른 영역의 글(`cs/network` · `cs/language` · `cs/reliability`)도 4.1 한정으로 읽어야 한다.
- 리눅스 7.1부터 hung task 로그가 I/O 대기일 때 `blocked in I/O wait for more than …` 으로 찍힌다(37번은 이미 그렇게 적었다) — `blocked for more than 120 seconds` 를 글자 그대로 grep 하라고 적은 글이 있으면 7.1 이상에서 놓친다.

### 다음 묶음이 알아야 할 것 (묶음 08 뒤)

- `cs/os` 는 이 묶음(36 ~ 38)으로 끝이다. 영역 전체의 대조 때 볼 것: 37번은 앞 주제들의 문장을 되가리키는 색인이라, 앞 묶음에서 고친 사실(31번의 PSI · 34번의 sendfile 예외 · 32번의 RAID6 문장)과 어긋나는 줄이 없는지 한 번 더 견줄 만하다 — 이번에 본 범위에서는 어긋남이 없었다.
- 이 묶음의 어긋남은 **질문이 묻는 것이 정리 글의 본문에 없고 근거 목록이나 정답에만 있는 꼴**(36번의 Half-Sync/Half-Reactive · 우선순위 역전 · accept 의 셋째 방법, 37번의 `findmnt`, 38번의 inode 밀려남)이 다섯이었고, **논문 · 위키의 "어렵다 · 그 뒤 바뀌었다"를 "못 한다 · 그렇다"로 줄인 요약**이 둘이었다.
- 구독자 전용 문서(Red Hat Solution)의 Environment 절과, 시간 초과로 열리지 않은 대학 사본 링크는 대조하지 못했다 — 대조 워커가 다른 망에서 한 번 더 열어 볼 만하다.
