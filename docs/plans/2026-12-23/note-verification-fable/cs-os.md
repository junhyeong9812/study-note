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
