# 운영체제 — `cs/os/` 커리큘럼

> **생성 문서** — `docs/plans/2026-09-27/cs-fundamentals-roadmap/curriculum.md` §5에서 `scripts/notes/gen_area_readme.py`로 만든다. 직접 고치지 말고 커리큘럼을 고친 뒤 재실행한다.
> 번호 = 권장 학습 순서. 상태: `미작성` · `원고 있음` · `초안(Claude)` · `검수 완료`. ⚠ 깨지면·🔧·📚 세부는 커리큘럼 본문에 있다.
> 현황: 미작성 0 · 원고 있음 0 · 초안(Claude) 45 · 검수 완료 0

> 가상화(CPU·메모리) → 동시성 → 영속성 → I/O·격리. 기존 부트캠프 노트는 프로세스·메모리 기초만 덮는다 — **동기화 심화·시그널·파일시스템·fsync·I/O 모델·컨테이너**가 신규의 중심.
> 뼈대: OSTEP(장 번호 확인), CS:APP 3판 7~12장, Linux man-pages(`signal(7)`·`epoll(7)`·`fsync(2)`).

## 5.1 커널과 프로세스

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 01 | `kernel-and-user-mode` | OS의 역할, 보호 링, 제한된 직접 실행 | 필수 | 초안(Claude) | [01-kernel-and-user-mode](01-kernel-and-user-mode/) |
| 02 | `system-calls` | syscall 경로·비용·`strace` | 필수 | 초안(Claude) | [02-system-calls](02-system-calls/) |
| 03 | `interrupts-traps-faults` | 인터럽트·트랩·폴트·예외적 제어흐름 | 필수 | 초안(Claude) | [03-interrupts-traps-faults](03-interrupts-traps-faults/) |
| 04 | `process-and-lifecycle` | 프로세스 추상화·5상태·PCB | 필수 | 초안(Claude) | [04-process-and-lifecycle](04-process-and-lifecycle/) · [../foundations/process-thread](../foundations/process-thread/) |
| 05 | `fork-exec-wait` | 프로세스 API | 필수 | 초안(Claude) | [05-fork-exec-wait](05-fork-exec-wait/) |
| 06 | `signals` | 시그널 전달·핸들러·async-signal-safe | 필수 | 초안(Claude) | [06-signals](06-signals/) |
| 07 | `threads-and-context-switch` | 스레드·TCB·컨텍스트 스위칭 비용 | 필수 | 초안(Claude) | [07-threads-and-context-switch](07-threads-and-context-switch/) · [../foundations/process-thread](../foundations/process-thread/) |
| 08 | `cpu-scheduling` | FIFO·SJF·RR·MLFQ·CFS·멀티코어 | 필수 | 초안(Claude) | [08-cpu-scheduling](08-cpu-scheduling/) · [../foundations/process-thread](../foundations/process-thread/) |
| 39 | `boot-and-init-systemd` | 부팅(앞 편): 펌웨어(UEFI)·부트로더·커널 명령줄·initramfs·PID 1이 생기는 길 — 서비스 관리는 뒤 편(읽는 자리: 04 뒤 · 05 앞) | 권장 | 초안(Claude) | [39-boot-and-init-systemd](39-boot-and-init-systemd/) |
| 45 | `linux-service-management` | 서비스 관리(뒤 편): systemd 유닛·의존과 차례·`Type=`·재시작 정책과 시작 한도·멈춤·타이머·저널과 로그 회전·디스크가 찼을 때(읽는 자리: 39 바로 뒤 · 05 앞) | 권장 | 초안(Claude) | [45-linux-service-management](45-linux-service-management/) |

## 5.2 메모리 가상화

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 09 | `address-space` | 가상 주소 공간·코드/데이터/힙/스택·세그먼트 | 필수 | 초안(Claude) | [09-address-space](09-address-space/) · [../foundations/memory-management](../foundations/memory-management/) |
| 10 | `paging-and-tlb` | 페이지 테이블·다단계·TLB | 필수 | 초안(Claude) | [10-paging-and-tlb](10-paging-and-tlb/) · [../foundations/memory-management](../foundations/memory-management/) |
| 11 | `heap-allocation` | malloc·free list·단편화·buddy·slab | 필수 | 초안(Claude) | [11-heap-allocation](11-heap-allocation/) · [../foundations/memory-management](../foundations/memory-management/) |
| 12 | `swapping-and-page-replacement` | 스왑·교체 정책·작업 집합·스래싱 | 필수 | 초안(Claude) | [12-swapping-and-page-replacement](12-swapping-and-page-replacement/) |
| 13 | `oom-and-memory-limits` | overcommit·OOM killer·cgroup memory | 필수 | 초안(Claude) | [13-oom-and-memory-limits](13-oom-and-memory-limits/) |
| 14 | `mmap-and-page-cache` | 파일 매핑·페이지 캐시·dirty writeback | 권장 | 초안(Claude) | [14-mmap-and-page-cache](14-mmap-and-page-cache/) |

## 5.3 동시성

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 15 | `race-conditions` | 임계 구역·원자성·check-then-act | 필수 | 초안(Claude) | [15-race-conditions](15-race-conditions/) · [../foundations/process-thread](../foundations/process-thread/) |
| 16 | `locks-and-spinlocks` | test-and-set·CAS·futex·공정성 | 필수 | 초안(Claude) | [16-locks-and-spinlocks](16-locks-and-spinlocks/) |
| 17 | `condition-variables-and-monitors` | 대기/통지·모니터 | 필수 | 초안(Claude) | [17-condition-variables-and-monitors](17-condition-variables-and-monitors/) |
| 18 | `semaphores` | 카운팅 세마포어·생산자/소비자 | 필수 | 초안(Claude) | [18-semaphores](18-semaphores/) · [../systems/semaphore](../systems/semaphore/) |
| 19 | `deadlock` | 4조건·예방·회피·탐지 | 필수 | 초안(Claude) | [19-deadlock](19-deadlock/) |
| 20 | `concurrency-bugs` | 원자성 위반·순서 위반·기아·라이브락·우선순위 역전 | 필수 | 초안(Claude) | [20-concurrency-bugs](20-concurrency-bugs/) |
| 27 | `event-based-concurrency` | 이벤트 루프·reactor·콜백 | 필수 | 초안(Claude) | [27-event-based-concurrency](27-event-based-concurrency/) |

## 5.4 영속성·I/O

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 21 | `files-and-descriptors` | fd·inode·링크·open/close 의미 | 필수 | 초안(Claude) | [21-files-and-descriptors](21-files-and-descriptors/) |
| 22 | `file-system-implementation` | 블록·inode·비트맵·디렉터리·VFS·FFS | 필수 | 초안(Claude) | [22-file-system-implementation](22-file-system-implementation/) |
| 23 | `crash-consistency-and-journaling` | fsck·저널링·COW·LFS | 필수 | 초안(Claude) | [23-crash-consistency-and-journaling](23-crash-consistency-and-journaling/) |
| 24 | `fsync-and-durability` | write≠디스크, fsync·fdatasync·rename 원자성·디렉터리 fsync | 필수 | 초안(Claude) | [24-fsync-and-durability](24-fsync-and-durability/) |
| 25 | `io-models` | 블로킹/논블로킹·동기/비동기 4분면 | 필수 | 초안(Claude) | [25-io-models](25-io-models/) |
| 26 | `io-multiplexing-epoll` | select/poll/epoll, 레벨 vs 엣지 트리거 | 필수 | 초안(Claude) | [26-io-multiplexing-epoll](26-io-multiplexing-epoll/) |
| 32 | `raid` | RAID 0/1/5/6/10·재구축 | 권장 | 초안(Claude) | [32-raid](32-raid/) |
| 33 | `data-integrity-checksums` | 조용한 손상·체크섬·스크러빙 | 권장 | 초안(Claude) | [33-data-integrity-checksums](33-data-integrity-checksums/) |
| 34 | `zero-copy-and-io-uring` | sendfile·splice·mmap·io_uring | 심화 | 초안(Claude) | [34-zero-copy-and-io-uring](34-zero-copy-and-io-uring/) |
| 36 | `server-concurrency-architectures` | 연결당 스레드 vs Reactor(단일·멀티 리액터) vs Proactor(IOCP·io_uring) vs Half-Sync/Half-Async(NIO 수신 + 워커 풀) vs Leader/Followers, Acceptor-Connector | 권장 | 초안(Claude) | [36-server-concurrency-architectures](36-server-concurrency-architectures/) |
| 44 | `block-devices-partitions-lvm-mount` | 블록 장치 · 파티션 · LVM · mount: major · minor와 섹터·GPT(헤더 두 벌 · CRC · 보호용 MBR)·LVM(PV · VG · LV · PE와 device mapper의 구간 표)·스냅샷과 thin·장치와 파일 시스템의 크기는 따로(`resize2fs`)·mount(가려지는 내용 · 플래그의 두 층 · mountinfo)·fstab과 `nofail`·I/O 스케줄러 고르기·SMART(읽는 자리: 21 · 40 뒤 · 22 앞) | 권장 | 초안(Claude) | [44-block-devices-partitions-lvm-mount](44-block-devices-partitions-lvm-mount/) |

## 5.5 IPC·링킹·격리·관측

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 28 | `containers-namespaces-cgroups` | namespace·cgroup·이미지 레이어 | 필수 | 초안(Claude) | [28-containers-namespaces-cgroups](28-containers-namespaces-cgroups/) |
| 29 | `linking-and-loading` | 정적/동적 링킹·심볼 해석·PIC·로더 | 권장 | 초안(Claude) | [29-linking-and-loading](29-linking-and-loading/) |
| 30 | `ipc` | 파이프·공유 메모리·유닉스 소켓·메시지 큐 | 권장 | 초안(Claude) | [30-ipc](30-ipc/) |
| 31 | `os-observability-tools` | top·vmstat·iostat·strace·perf·/proc, USE 방법론 | 권장 | 초안(Claude) | [31-os-observability-tools](31-os-observability-tools/) |
| 35 | `virtualization-hypervisor` | 하이퍼바이저·VM·steal time | 권장 | 초안(Claude) | [35-virtualization-hypervisor](35-virtualization-hypervisor/) |
| 40 | `users-permissions-and-capabilities` | UID/GID·권한 비트·umask·setuid·sudo·capability·no_new_privs·seccomp·LSM — 장치의 정의(읽는 자리: 21 뒤 · 22 앞) | 필수 | 초안(Claude) | [40-users-permissions-and-capabilities](40-users-permissions-and-capabilities/) |
| 41 | `shell-pipes-and-process-environment` | 셸이 커널에 시키는 일: fork-exec 사이의 리다이렉션(`dup2`)·파이프라인·환경 변수·세션·프로세스 그룹·제어 터미널·SIGHUP — 셸 문법은 `languages/shell`(읽는 자리: 30 뒤 · 31 앞) | 권장 | 초안(Claude) | [41-shell-pipes-and-process-environment](41-shell-pipes-and-process-environment/) |
| 42 | `ebpf-and-dynamic-tracing` | eBPF와 동적 추적: 적재·검증기·JIT·훅(kprobe·tracepoint)·맵과 링 버퍼·BTF·`bpftrace` 한 줄·관측 밖의 쓰임(XDP·LSM·sched_ext) — 장치까지(읽는 자리: 31 뒤 · 32 앞) | 권장 | 초안(Claude) | [42-ebpf-and-dynamic-tracing](42-ebpf-and-dynamic-tracing/) |
| 43 | `debuggers-core-dumps-and-symbols` | 디버거 · 코어 덤프 · 심볼: ptrace(멈추고 읽고 고치기)·브레이크포인트(`int3`과 디버그 레지스터)·`.symtab`과 DWARF(DIE·줄 번호 표·CFI)·build ID와 떼어 둔 디버그 파일·코어 덤프(ELF note·`coredump_filter`·`core_pattern`)·런타임의 스레드 덤프·ptrace 접근 검사와 `ptrace_scope` — 장치까지, 방법은 `engineering-practice/21`(읽는 자리: 29 뒤 · 30 앞) | 권장 | 초안(Claude) | [43-debuggers-core-dumps-and-symbols](43-debuggers-core-dumps-and-symbols/) |

## 5.6 영역 마감

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 37 | `os-symptom-index` | 역색인: errno(`EINTR`·`EAGAIN`·`EMFILE`·`ENOSPC`·`ENOMEM`·`EIO`), exit code(137·139·143), D 상태, 좀비, load 높은데 CPU 낮음 | 필수 | 초안(Claude) | [37-os-symptom-index](37-os-symptom-index/) |
| 38 | `os-incidents` | 실사건: Mars Pathfinder 우선순위 역전(1997) · fsyncgate(PostgreSQL, 2018) · 2012 윤초 커널 hrtimer 버그로 Java·MySQL CPU 폭주 · ext4 지연 할당 0바이트 파일(2009) [?] | 권장 | 초안(Claude) | [38-os-incidents](38-os-incidents/) |
