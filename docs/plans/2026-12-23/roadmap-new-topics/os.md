# 로드맵의 새 주제 — os 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 40-users-permissions-and-capabilities — 사용자 · 권한 · capabilities (2026-12-23)

### 범위

- 프로세스의 신원(real · effective · saved · filesystem UID/GID, 보조 그룹), 권한 비트(세 칸 가운데 한 칸 · 디렉터리에서의 뜻 · sticky · setgid 디렉터리), umask, setuid 비트와 그것이 무시되는 경우, sudo가 그 위에 서 있다는 것, capability(목록 일부 · 다섯 집합 · `execve` 변환식 · root의 특별 대접 · UID 변화의 효과), `no_new_privs`, seccomp 필터, LSM(DAC/MAC · 훅이 불리는 차례).
- 맡은 것은 **장치의 정의**까지다. "이 장치들을 조합해 무엇을 막나"(컨테이너의 격리 강화 · seccomp 프로필 · rootless)는 security 영역의 새 주제(32)가 맡는다 — 이 글에는 "서비스의 힘을 줄이는 차례" 다섯 줄만 두었다.
- 읽는 자리는 21 뒤, 22 앞이다. 폴더 번호는 40이라 커리큘럼의 5.5 소절(IPC · 링킹 · 격리 · 관측)에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 38 → 39).
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`의 정리 글에서 umask · setuid · seccomp · `CAP_` · no_new_privs · AppArmor · SELinux를 찾았다. 걸린 글은 이 낱말을 **쓰기만** 했다(`os/34`의 io_uring을 막는 seccomp · `CAP_SYS_ADMIN`, `os/01`의 "uid · capability를 보고 허락", `os/02`의 `CAP_SYS_PTRACE` · seccomp 알림 등). 정의하는 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: inode · 디렉터리 항목 · unlink(`os/21`) · root ≠ 커널 모드(`os/01`) · 동적 링커의 탐색 순서(`os/29`) · BPF(`network/50`) · 접근 제어 모델로서의 ACL · capability · DAC/MAC · RBAC(`security/15`) · 최소 권한(`security/01`) · 비트셋(`data-structure/18`) · 첫 일치 규칙(`network/48`).
- `security/15`의 capability(주체가 들고 다니는 "이 객체에 이 권한" 표)와 리눅스의 capability는 다른 것이라 "흔한 오해" 한 줄로 갈랐다.
- User namespace와 UID 매핑은 쓰지 않았다(`os/28`의 표에 한 줄이 있고, 깊은 설명은 security 쪽 새 주제의 범위다). POSIX ACL은 "세 칸으로는 표현하지 못하는 것이 있어 따로 있다"는 한마디만 두었다.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다(man7.org의 man-pages 6.20 · docs.kernel.org · GitHub의 `v7.0` 태그 · sudo.ws · OSTEP).

- credentials(7) — 네 가지 ID의 뜻, 보조 그룹(2.6.4부터 65536), fork · execve에서의 상속. <https://man7.org/linux/man-pages/man7/credentials.7.html>
- path_resolution(7) — "Permissions"(세 묶음 가운데 하나 · fsuid), "Bypassing permission checks"(`CAP_DAC_OVERRIDE` · 실행 비트 하나). <https://man7.org/linux/man-pages/man7/path_resolution.7.html>
- inode(7) — mode 비트 표 · setgid 디렉터리 · sticky 디렉터리. <https://man7.org/linux/man-pages/man7/inode.7.html>
- umask(2) — `mode & ~umask` · 022 · fork 상속과 execve 유지 · 기본 ACL. <https://man7.org/linux/man-pages/man2/umask.2.html>
- execve(2) — set-user-ID 비트의 효과와 무시되는 세 경우 · saved set-user-ID · 스크립트의 비트 무시. <https://man7.org/linux/man-pages/man2/execve.2.html>
- capabilities(7) — 목록 · 다섯 집합 · 파일 capability(2.6.24) · execve 변환식 · "Capabilities and execution of programs by root" · "Effect of user ID changes on capabilities" · "the new root". <https://man7.org/linux/man-pages/man7/capabilities.7.html>
- seccomp(2) — `SECCOMP_SET_MODE_FILTER`의 조건과 `EACCES` · fork · execve 상속. <https://man7.org/linux/man-pages/man2/seccomp.2.html>
- proc_pid_status(5) — `Uid` 줄의 차례 · `NoNewPrivs`(4.10) · `Seccomp`의 값. <https://man7.org/linux/man-pages/man5/proc_pid_status.5.html>
- passwd(5) · chmod(2) · chown(2) · kill(2) · setuid(2) — 필드 일곱 · 각 호출의 `EPERM`과 필요한 capability. ip(7) — 1024 미만 포트와 `CAP_NET_BIND_SERVICE`. ld.so(8) — "Secure-execution mode". setcap(8). systemd.exec(5) — `AmbientCapabilities=` · `CapabilityBoundingSet=` · `NoNewPrivileges=` · `SystemCallFilter=`.
- 커널 문서 "No New Privileges Flag" · "Seccomp BPF" · "Linux Security Module Usage" · "Linux Security Modules: General Security Hooks for Linux". <https://docs.kernel.org/userspace-api/no_new_privs.html> · <https://docs.kernel.org/userspace-api/seccomp_filter.html> · <https://docs.kernel.org/admin-guide/LSM/index.html> · <https://docs.kernel.org/security/lsm.html>
- 커널 소스 `fs/namei.c`(v7.0) — `acl_permission_check` · `generic_permission` · `inode_permission`. `include/uapi/linux/capability.h`(v7.0) — `CAP_LAST_CAP`. `security/commoncap.c`(v7.0)는 받아 두었으나 글의 근거로 쓰지는 않았다.
- sudo 매뉴얼(sudo.ws) — real UID로 호출자 판단 · 인증 캐시 5분 · 오류 메시지의 설명. <https://www.sudo.ws/docs/man/sudo.man/>
- OSTEP 55장 "Access Control" 55.5 — 임의 · 강제 접근 제어. <https://pages.cs.wisc.edu/~remzi/OSTEP/security-access.pdf>
- 받아 두었으나 글에 쓰지 않은 것: user_namespaces(7) · mount_namespaces(7) · mount(8) · xattr(7) · group(5) · getgroups(2) · access(2) · open(2) · prctl(2) · sudoers(5).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · 일반 사용자(sudo 없이), 2026-12-23. 글을 마무리하면서 전부 한 번 더 돌려 출력이 같음을 확인했다.

- 권한 비트와 umask(셸 · coreutils 9.4): 소유자 칸 우선(`077`), umask 세 값, 디렉터리의 `r` · `x`, 지우기와 디렉터리의 `w`.
- errno 일곱 호출(Python 3.12): `/etc/shadow` 열기 · 80과 8080 포트 bind · chown · chmod · kill · setuid.
- setuid와 `no_new_privs`: 암호를 묻는 자리에서 멈춘 `passwd`의 `/proc/<pid>/status`(암호를 넣지 않고 끝냈다), `setpriv --no-new-privs` 아래의 `passwd` · `sudo -n true` · `ping`(sudo 1.9.15p5).
- seccomp(gcc 13.3 · x86-64): mkdir 계열만 막는 필터의 네 경우(errno · kill · no_new_privs 없이 · execve 뒤).
- 80번 포트 bind와 읽기 거부의 예외(JDK 21.0.5 · Node 18.19.1), `namei -l`이 `x` 없는 디렉터리에서 멈추는 것.
- 메시지가 로캘을 타는 것(셸의 "Bad system call", Java의 "Permission denied")은 `LC_ALL=C`로 돌린 것을 실었다. Node의 bind 오류 메시지에는 루프백 주소가 찍혀 글에는 오류 객체의 `code` · `syscall` · `port`를 찍은 줄을 실었다.
- 돌리지 못한 것(root가 필요하다): `setcap`으로 파일 capability 붙이기 · systemd 유닛의 `AmbientCapabilities=` 등 · LSM 프로필의 거부 · `nosuid` 마운트. 글에 "돌리지 않음"으로 적고 문서를 근거로 달았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/01-kernel-and-user-mode/2-summary.md` — "관련 주제·근거"의 후속 목록에: `[40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md) — uid · capability 검사의 장치`. 본문의 "커널은 시스템 콜 안에서 uid·capability를 보고 허락할지 정한다" 줄이 이 주제로 이어진다.
- `cs/os/21-files-and-descriptors/2-summary.md` — "관련 주제·근거"의 후속에: `40 — inode의 권한 비트를 커널이 읽는 법`.
- `cs/os/28-containers-namespaces-cgroups/2-summary.md` — "관련 주제·근거"의 선행에: `40 — capability · seccomp · no_new_privs`.
- `cs/os/34-zero-copy-and-io-uring/2-summary.md` — seccomp · `CAP_SYS_ADMIN`이 나오는 장애 절 뒤의 관련 주제에: `40 — seccomp와 capability의 정의`.
- `cs/os/02-system-calls/2-summary.md` — 관련 주제에: `40 — seccomp 필터 · CAP_SYS_PTRACE 같은 capability`.
- `cs/os/37-os-symptom-index/2-summary.md` — `EPERM` · `EACCES` 줄의 "더 읽기" 칸에 40번.
- `cs/security/15-access-control-models/2-summary.md` — capability 풀이 아래나 관련 주제에: "리눅스의 capability(특권 동작의 종류)는 `os/40`".
- `cs/engineering-practice/08-container-image-optimization/2-summary.md` — `USER app`이 나오는 대목의 관련 주제에 `os/40`.

### 확인하지 못한 것

- 다른 배포판 · 다른 커널 설정에서의 값(기본 umask · 켜진 LSM 목록 · `ping`의 파일 capability)은 작성 환경의 것만 보았다.
- SELinux는 작성 환경에 없어 동작을 보지 못했다(이름과 갈래만 적었다). AppArmor도 거부를 일으켜 보지는 않았다.
- `net.ipv4.ip_unprivileged_port_start` sysctl로 1024의 경계를 옮길 수 있다는 것은 글에 싣지 않았다(작성 환경의 값은 1024였다).
- 읽는 차례("21 뒤 · 22 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 영역의 맨 뒤에 놓인다.

### 출처 대조

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장 74개를 2026-12-23에 원문을 새로 받아 대조했다(man7.org의 man-pages 6.20 · docs.kernel.org · GitHub `v7.0` 태그의 `fs/namei.c` · `capability.h` · sudo.ws · freedesktop.org의 systemd.exec(5) · OSTEP 55장). 실험 다섯 묶음(권한 비트와 umask · errno 일곱 호출 · 멈춘 `passwd`와 `setpriv --no-new-privs` 아래의 `passwd` · `sudo` · `ping` · seccomp 필터의 네 경우 · JDK와 Node의 80번 포트 bind와 읽기 거부)은 같은 판(리눅스 7.0 · Python 3.12 · gcc 13.3 · JDK 21.0.5 · Node 18.19.1)으로 다시 돌려 출력이 글과 같았다. 고친 것은 넷이다. ① 디렉터리 비트 표의 근거를 path_resolution(7) 하나로 달았으나 그 글은 디렉터리의 `x`(search)만 말한다 — `w`는 open(2) · unlink(2) · rename(2)의 `EACCES` 설명, `r`은 실험 C로 근거를 나누어 달고 관련 목록에 세 man 페이지를 더했다. ② bounding 집합을 "`execve`로 얻을 수 있는 것의 상한"이라고만 적었으나 capabilities(7)은 bounding이 파일의 permitted만 가리고 스레드의 inheritable은 가리지 않는다고 적는다 — 정리 글의 표와 핵심 문장 · 정답 6 · 단계 학습의 힌트 · 정답의 요소 · 바꾼 질문(Q6의 "얻지 못한다"에 inheritable 조건)을 "파일에서 얻는 것의 상한"으로 좁혔다. ③ 정답 8의 악의적 필터 예를 "`setuid(2)`가 실패했는데 성공한 척"에서 seccomp(2)의 말대로 "실제로 부르지 않고 성공한 척"으로 고쳤다. ④ 지우기가 디렉터리의 쓰기 비트에 걸린다는 문장에 unlink(2)를 근거로 달았다. 남은 약한 곳: 정답 10의 "서비스 관리자 설정에 묶인다"는 값은 정리 글에 없는 해석이다. 네 층 그림의 seccomp 칸은 처분을 errno와 SIGSYS 둘로만 적었다(정리 글 아래에서 여덟 처분을 모두 든다). LSM이 비트 뒤에 불린다는 말은 `inode_permission()` 경로에 대한 것이고 다른 훅의 차례는 보지 않았다.

## 39-boot-and-init-systemd — 부팅과 init (앞 편 — 부팅) (2026-12-23)

### 범위

- 전원이 들어온 때부터 PID 1이 서비스를 띄우기 직전까지다: 다섯 단계(펌웨어 → 부트로더 → 커널 → initramfs → PID 1)와 단계마다 다음 단계를 찾는 실마리, UEFI 부트 매니저(`Boot####` · `BootOrder` · `BootNext` · 기본 경로) · ESP · 부트 서비스와 런타임 서비스, Secure Boot의 목록과 열쇠 · shim, GRUB의 `linux` · `initrd`와 커널 명령줄, 커널이 PID 1을 만드는 길(`rest_init` · `kernel_init`의 init 후보), initramfs(rootfs · cpio · initrd와의 차이 · `/init`의 차례 · `run-init`), 호스트의 PID 1이 끝날 때의 패닉, systemd가 `default.target`으로 넘겨받는 데까지.
- 두 편 가운데 앞 편이다. systemd의 유닛 · 의존 차례 · 재시작 · 타이머 · 저널은 뒤 편(os/45 서비스 관리)의 몫이라, 이 글에는 타깃의 뜻과 차례 그림 하나, `systemd.unit=` 한 줄만 두었다.
- 듀얼 부팅은 "적용 4"와 "장애 3"에 두었다(ESP를 함께 쓴다 · 차례는 NVRAM · `os-prober`는 기본으로 꺼져 있다 · `BootNext`로 건너갔다 오기 · RTC · NTFS).
- 읽는 자리는 04 뒤, 05 앞이다. 폴더 번호는 39라 커리큘럼의 5.1 소절(커널과 프로세스) 끝에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 39 → 40).
- 파일: `1-question.md`(10문항) · `2-summary.md`(446줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`의 글에서 UEFI · initramfs · initrd · 부트로더 · GRUB · Secure Boot · BIOS를 찾았다. 정리 글에서는 한 곳도 걸리지 않았다(걸린 여섯 글은 `nand-flash`의 BIOS 칩 언급, 다른 뜻의 낱말이었다). 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: PID 1의 두 의무인 고아 입양과 회수 · 핸들러를 건 시그널만 받는다(`os/04` · `05` · `28`), exec가 pid를 바꾸지 않는다(`os/05`), 트랩 테이블(`os/01`), PID namespace의 init이 끝날 때(`os/28`), 페이지 캐시(`os/14`), 서명(`security/06`), 위상 정렬과 의존 풀기(`algorithm/12` · `data-structure/34`), zstd(`algorithm/34`).
- 쓰지 않은 것: GPT의 형식(파티션 표의 구조는 os/44 블록 장치 주제의 몫이다) · TPM과 측정 부팅 · 네트워크 부팅(PXE) · kexec · 하이버네이션에서 깨어나기 · systemd-boot와 Boot Loader Specification(이름도 싣지 않았다) · ARM의 장치 트리.

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다.

- UEFI 규격 2.11(2024-12). uefi.org는 내려받기를 막아(HTTP 403 — 요약 도구로도 같았다) Wayback Machine에 보관된 같은 주소의 사본을 받았다: 2장 Overview(2.2.2 Runtime Services) · 3장 Boot Manager(3.1 · 3.3 · 3.4.3 · 3.5.1.1) · 7장 Boot Services · 13장(13.3 File System Format) · 32장 Secure Boot. 판 번호와 날짜는 규격 목록 쪽의 사본에서 보았다. <https://uefi.org/specs/UEFI/2.11/03_Boot_Manager.html>
- EDK II(tianocore/edk2, `edk2-stable202611` 뒤의 기본 가지) `MdePkg/Include/Guid/GlobalVariable.h` · `ImageAuthentication.h` · `MdePkg/Include/Uefi/UefiSpec.h` — 변수 이름과 `EFI_REMOVABLE_MEDIA_FILE_NAME_X64`.
- 리눅스 커널 `v7.0` 태그: `Documentation/filesystems/ramfs-rootfs-initramfs.rst` · `driver-api/early-userspace/early_userspace_support.rst` · `admin-guide/init.rst` · `admin-guide/efi-stub.rst` · `admin-guide/initrd.rst` · `admin-guide/kernel-parameters.txt` · `arch/x86/microcode.rst` · `arch/x86/boot.rst`, 소스 `init/main.c` · `init/initramfs.c` · `init/do_mounts.c` · `kernel/exit.c` · `kernel/fork.c` · `kernel/panic.c` · `kernel/pid.c`. docs.kernel.org의 같은 문서(7.4판)와 initramfs buffer format도 받았다.
- man-pages(man7.org): bootparam(7) · boot(7) · kill(2) · reboot(2) · pivot_root(2) · switch_root(8) · proc_cmdline(5) · hwclock(8).
- Ubuntu 24.04의 man 페이지: initramfs-tools(7) · update-initramfs(8) · lsinitramfs(8) · efibootmgr(8) · mokutil(1) · ntfs-3g(8). run-init의 man 페이지는 찾지 못해 klibc 저장소의 `usr/kinit/run-init/run-init.c` · `runinitlib.c`의 머리 주석을 읽었다.
- systemd 문서(v263): bootup(7) · systemd(1) · systemd.special(7) · kernel-command-line(7) · systemd-analyze(1) · systemctl(1) · timedatectl(1) · systemd-boot(7) · bootctl(1) · systemd-stub(7), The Boot Loader Interface, Initrd Interface. `v255` 태그의 `src/shared/boot-timestamps.c`.
- GNU GRUB 매뉴얼 2.16(2026-10-30). <https://www.gnu.org/software/grub/manual/grub/grub.html>
- shim(rhboot/shim): `README.md` · `README.fallback` · `Make.defaults`.
- UAPI Group: Boot Loader Specification · Unified Kernel Image.
- Microsoft Learn: BCDBoot Command-Line Options · Distinguishing Fast Startup from Wake-from-Hibernation · Secure boot(OEM).
- kernel.org의 판 목록(오늘 안정판 7.4 — 글의 근거는 작성 환경과 같은 7.0으로 맞췄다).
- 받아 두었으나 글의 근거로 쓰지 않은 것: `boot.rst`(x86 부팅 규약) · `initrd.rst` · `early_userspace_support.rst` · boot(7) · reboot(2) · pivot_root(2) · kernel-command-line(7) · systemd-boot(7) · bootctl(1) · systemd-stub(7) · Initrd Interface · Boot Loader Specification · mokutil(1) · `kernel/fork.c` · `init/initramfs.c` · Secure boot(OEM).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · UEFI 부팅 · Secure Boot 꺼짐 · 일반 사용자(sudo 없이, `adm` 그룹이라 저널을 읽을 수 있다), 2026-12-23. 글을 쓰는 도중에 작성 환경이 한 번 재부팅됐다. 마무리하면서 실험을 전부 다시 돌려, 부팅마다 달라지는 값(커널 로그의 시각 · `systemd-analyze`의 두 출력 · 그 값을 옮긴 본문과 정답 8의 숫자)을 지금 부팅의 것으로 바꿨다. 나머지 출력은 재부팅 앞과 같았다. 재부팅 앞에 실었던 로그의 시각은 `journalctl -k -b -1`의 줄과 같음을 확인했다.

- 펌웨어: `/sys/firmware/efi/fw_platform_size` · `efibootmgr`(efibootmgr 18) · ESP의 파일 목록 · 기본 경로의 `BOOTX64.EFI`와 `shimx64.efi`의 `cmp` · ESP의 `grub.cfg` 세 줄 · `mokutil --sb-state`.
- 커널 로그: `journalctl -k -b -o short-monotonic --no-hostname`에서 명령줄 · initramfs 풀기 · `/init` 실행과 인자 · NVMe 인식 · 루트 마운트 · systemd 시작 줄. `sysinit.target` · `basic.target`에 닿은 두 줄은 커널 로그에 없어 `-k`를 뺀 저널에서 가져왔다. 글에는 UUID를 `<UUID>`로 가렸고 호스트 이름이 든 줄은 싣지 않았다.
- initramfs: `lsinitramfs`의 줄 수 · 앞머리 · 모듈 수 · NVMe 모듈의 경로, `unmkinitramfs`로 저장소 밖 임시 자리에 풀어 `init`의 종류와 마지막 `exec` 줄 · `scripts/local`의 오류 메시지 · `scripts/functions`의 프롬프트를 읽었다. `/boot/config-*`의 `CONFIG_BLK_DEV_NVME=m`.
- PID 1 · 2의 PPID(`ps`), PPID가 2인 프로세스의 수(잴 때마다 달라 323 ~ 339였다 — 글에는 "320여 개"로 적었고 대괄호 이름이 아닌 것은 0개였다), `systemd-analyze time` · `critical-chain`(systemd 255), `/sys/firmware/acpi/tables`의 FPDT.
- 돌리지 못한 것: NVRAM을 바꾸는 `efibootmgr -n` · `-o`와 `systemctl reboot --firmware-setup`, `update-initramfs`(root가 필요하다), 명령줄을 바꾼 부팅(`init=/bin/sh` · `break=` · `systemd.unit=`)과 두 커널 패닉, initramfs 셸로 떨어지는 장면, Secure Boot를 켠 상태의 거부, 다른 운영체제와의 듀얼 부팅(작성 환경은 리눅스 하나다), systemd가 든 initramfs. 가상 기계로 부팅을 돌려 보는 길은 에뮬레이터가 없어 쓰지 못했다. 글에 "돌리지 않음"으로 적고 문서나 소스를 근거로 달았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/01-kernel-and-user-mode/2-summary.md` — "관련 주제·근거"의 후속 목록에: `[39-boot-and-init-systemd](../39-boot-and-init-systemd/2-summary.md) — 그 커널이 메모리에 올라오는 길`. 본문의 "트랩 테이블은 부팅 때 커널이 등록한다" 줄이 이 주제로 이어진다.
- `cs/os/04-process-and-lifecycle/2-summary.md` — "고아와 입양" 대목 뒤나 관련 주제의 후속에: `39 — init(PID 1)이 어디서 생기나`.
- `cs/os/05-fork-exec-wait/2-summary.md` — "PID 1과 고아 — 컨테이너" 절이나 관련 주제의 선행에: `39 — 호스트의 PID 1은 fork 없이 exec만으로 생긴다`.
- `cs/os/28-containers-namespaces-cgroups/2-summary.md` — "pid 1이 끝나면" 줄 옆이나 관련 주제에: `39 — 호스트의 PID 1이 끝나면 패닉`.
- `cs/os/37-os-symptom-index/2-summary.md` — 부팅이 멈춘 증상(`(initramfs)` 프롬프트 · `No working init found` · `Attempted to kill init!`)의 줄을 더할 때 "더 읽기" 칸에 39번.
- `cs/reliability/14-graceful-shutdown/2-summary.md` · `cs/reliability/49-steady-state-fail-fast-and-supervision/2-summary.md` — 관련 주제에 `os/39`(PID 1이 생기는 길)와 뒤 편.
- `cs/os/40-users-permissions-and-capabilities/2-summary.md`에는 넣을 자리가 없다.
- 이 글 → 뒤 편: 뒤 편(os/45)이 쓰이면 이 글의 "해결하는 문제" 들머리와 "PID 1" 절 · 관련 주제의 "뒤 편"이라는 말에 링크를 건다(지금은 폴더가 없어 글자로만 적었다).

### 확인하지 못한 것

- UEFI 규격은 원문 사이트가 아니라 보관 사본으로 읽었다. 2.11 뒤에 새 판이 나왔는지는 보관된 규격 목록(2026년 사본)까지만 보았다.
- Secure Boot가 켜진 기계의 동작, 다른 운영체제와 함께 쓰는 ESP, 다른 배포판의 initramfs(dracut · systemd가 든 것)는 문서로만 적었다.
- "다른 운영체제의 업데이트가 `BootOrder`를 바꾼다"는 것은 그럴 수 있다는 장치의 설명이다(규격: 켜진 운영체제가 변수를 고칠 수 있다 · BCDBoot가 NVRAM에 항목을 만든다). 어느 업데이트가 실제로 그러는지는 확인하지 않았다.
- `systemd-analyze time`의 `kernel` 칸에 initramfs의 시간이 들어 있다는 것은 로그의 시각과 견준 해석이다.
- `init=/bin/sh` 셸의 `exit`가 패닉이 된다는 것은 `kernel/exit.c`에서 끌어낸 해석이고 돌려 보지 않았다.
- pid 0이 부팅을 해 온 태스크라는 것은 `kernel/pid.c`의 `init_struct_pid`와 `rest_init`의 "boot idle thread" 주석으로만 보았다.
- `systemd-analyze critical-chain`의 출력에는 작성 환경에 깔린 서비스의 유닛 이름이 그대로 보인다(호스트 이름 · 주소는 없다). 가릴지는 정하지 않았다.
- 마무리하면서 원문과 다시 견주어 고친 문장이 하나 있다: systemd가 든 initramfs의 차례를 "`initrd.target`까지 간 뒤 루트를 마운트"로 적었던 것을 bootup(7)의 차례(루트를 `/sysroot`에 마운트 → 맨 마지막에 `initrd-switch-root.service`)로 바로잡았다.
- 읽는 차례("04 뒤 · 05 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 영역의 뒤쪽에 놓인다.

### 출처 대조

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 95개로 나누어 2026-12-23에 원문을 새로 받아 대조했다(커널 `v7.0` 태그의 문서와 소스 · man7.org · systemd v263 문서와 v255 소스 · GRUB 매뉴얼 2.16 · shim · klibc · UAPI · Microsoft Learn · 깔린 man 페이지). 실험은 이미 켜져 있는 같은 부팅에서 다시 돌려 출력이 글과 같았다(`efibootmgr` · ESP · 커널 로그 · `lsinitramfs` · `unmkinitramfs`로 푼 `init` · `ps` · `systemd-analyze`). 고친 것은 여덟이다. ① "PID 1 말고는 프로세스가 모두 fork와 exec로 생긴다"는 `kthreadd`가 반례라 커널이 직접 만드는 것을 뺐다. ② "커널이 모르는 인자는 버려지지 않는다"는 이름에 점이 든 인자가 반례다(`init/main.c`의 `unknown_bootoption`) — 정리 글과 정답 6에 예외를 적었다. ③ rootfs의 `/init`이 "있으면 끝"이 아니라 "실행에 성공하면 끝"이다(정답 7도). initramfs로 켜질 때 `init=`을 읽는 것은 `/init` 스크립트라는 말도 더했다. ④ PID 1은 fork(2)로 생기지 않지만 안쪽 복제 코드(`kernel_clone()`)는 같다고 밝혔다(정답 7도). ⑤ init 후보 목록이 "끝까지 실패하지 않게 한다"는 같은 글의 `No working init found.` 패닉과 어긋나 고쳤다. ⑥ `grub.cfg` 항목의 `boot` 줄은 메뉴 항목에서는 저절로 실행된다고 적었다. ⑦ NTFS의 읽기 전용 마운트는 ntfs-3g의 동작으로 좁혔다. ⑧ 장애 3의 원인에 BCDBoot가 기본으로 Windows Boot Manager를 첫 자리에 둔다는 근거를 달았다(위 "확인하지 못한 것"의 셋째 항목 가운데 BCDBoot의 기본 동작은 이것으로 확인됐다. 어느 업데이트가 BCDBoot를 부르는지는 여전히 모른다).

남은 약한 곳: UEFI 규격의 본문은 이번 대조에서 읽지 못했다(원문 사이트가 HTTP 403이고 보관 사본도 열어 보지 못했다). `BootNext`를 넘기기 전에 지움 · `BootOrder`의 차례 · x64의 기본 경로 · `db`와 `dbx` · `SetupMode`에서의 인증은 EDK II의 소스로, PK와 KEK의 뜻 · ESP의 FAT32는 Microsoft 문서로 대신 확인했다. 대신할 근거를 찾지 못해 확인하지 못한 것은 일곱이다: "정책 엔진"이라는 말, 벤더 디렉터리의 이름이 겹치지 않아야 한다는 요구, 레거시의 첫 섹터 코드와 견준 설명, `ExitBootServices()` 뒤에 부트 서비스가 모두 끝난다는 말, `AuditMode==0` 조건, 2.11의 날짜(검색 결과로만 보았다), 글에 적은 규격의 절 번호들. Secure Boot의 거부 규칙은 본문이 32.4.2, 관련 목록이 32.5.3을 가리켜 규격을 열 수 있을 때 다시 볼 자리다.

## 45-linux-service-management — 서비스 관리 (뒤 편 — systemd 유닛과 저널) (2026-12-23)

### 범위

- PID 1이 된 systemd가 서비스 하나를 다루는 길이다: 유닛 파일(종류 · 자리와 우선순위 · 드롭인 · `daemon-reload` · `enable`과 `start` · 상태 · cgroup으로 따라가기), 의존과 차례(`Wants=` · `Requires=` · `BindsTo=` · `After=` · 기본 의존 · `network.target`과 `network-online.target`), `Type=`이 정하는 "시작됐다", 재시작 정책(`Restart=`의 표 · `RestartSec=` · 시작 한도 · `WatchdogSec=` · `OnFailure=`), 멈춤(`KillMode=` · SIGTERM → `TimeoutStopSec=` → SIGKILL), 타이머(단조 · 달력 · `AccuracySec=` · `RandomizedDelaySec=` · `Persistent=` · 겹치지 않음), 저널(받는 곳 · 표준 출력의 레코드화 · 믿을 수 있는 필드 · 우선순위 접두사 · 저장 자리 · 크기 상한 · 속도 제한), 로그 회전(logrotate의 `create`와 `copytruncate`), 디스크가 찼을 때(`ENOSPC` · 슈퍼유저 몫 · 저널 줄이기).
- 두 편 가운데 뒤 편이다. 앞 편(39)의 끝인 "systemd가 `default.target`을 목표로 삼는다"에서 이어 쓴다. 타깃의 뜻과 부팅의 차례 그림은 39에 맡기고 다시 쓰지 않았다.
- 호스트 한 대의 저널과 회전까지만 다룬다. 여러 대의 로그를 모으고 저장하는 쪽은 reliability 영역의 새 주제(55)의 몫이라 이 글에는 "범위가 아니다" 한 줄만 두었다(그 폴더가 아직 없어 링크는 걸지 않았다).
- 읽는 자리는 39 바로 뒤, 05 앞이다. 폴더 번호는 45라 커리큘럼의 5.1 소절(커널과 프로세스)에서 39의 줄 바로 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 40 → 41).
- 파일: `1-question.md`(10문항) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합 — 로그 회전 절은 예측과 대조만) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`의 글에서 systemd · systemctl · journalctl · journald · logrotate · `Restart=` · `After=` · `WantedBy` · `OnCalendar` · copytruncate를 찾았다. 걸린 글은 이 낱말을 진단 명령이나 예로 **쓰기만** 했다(`os/04`의 `KillMode=control-group` 한 줄 · `os/21`의 `LimitNOFILE=`과 `copytruncate` 한 줄 · `os/13` · `37` · `38`의 `journalctl -k` · `reliability/49`의 표 한 칸 "logrotate / 로깅 드라이버 상한"). 유닛 · 의존 · 재시작 정책 · 타이머 · 저널을 정의하는 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 타깃과 부팅의 차례(`os/39`), 고아와 `KillMode=`가 나온 자리(`os/04`), exec와 래퍼 스크립트(`os/05`), 시그널(`os/06`), fd와 inode · "지웠는데 공간이 안 돌아온다"(`os/21`), cgroup(`os/28`), 서비스의 힘을 줄이는 설정(`os/40`), OOM(`os/13`), 종료 신호를 받은 프로그램이 할 일(`reliability/14`), 감독 트리와 재시작 강도(`reliability/49`), 속도 제한(`reliability/11`), 백오프와 지터(`reliability/06`), 여러 대의 스케줄러(`reliability/30`), 알림(`reliability/43`), 위상 정렬과 의존 풀기(`algorithm/12` · `data-structure/34`).
- 짧게만 쓴 것: `copytruncate`의 유실 경고는 `os/21`에 한 줄이 이미 있어, 여기서는 두 방식의 맞바꿈 그림과 실험으로 넓혔다. 감독이라는 생각은 `reliability/49`가 Erlang으로 다뤄, 여기서는 systemd의 설정과 기본값만 적었다.
- 쓰지 않은 것: 소켓 활성화 · 경로 유닛 · 슬라이스와 자원 제한(`MemoryMax=` 등) · 템플릿 유닛(`@`) · 생성기 · `systemd-run`과 일시 유닛 · 사용자 관리자와 linger · 저널의 파일 형식과 봉인(FSS) · syslog 데몬으로 넘기기 · 저널 namespace · cron과의 견줌(cron의 문서를 열지 않았다) · 다른 init(SysV · OpenRC · runit).

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다. systemd는 작성 환경에 깔린 255판(255.4-1ubuntu8.19)의 man 페이지를 글의 근거로 삼고, 기본값은 freedesktop.org의 최신 263판과 견주었다.

- systemd(1) — 유닛의 열한 종류 · 상태 · 작업 큐 · "requirement와 ordering은 서로 상관없다" · cgroup. <https://www.freedesktop.org/software/systemd/man/latest/systemd.html>
- systemd.unit(5) — 탐색 경로와 표 · 드롭인 · `Wants=` · `Requires=` · `BindsTo=` · `PartOf=` · `Before=`/`After=` · `OnFailure=` · `StartLimitIntervalSec=`/`StartLimitBurst=` · `WantedBy=`. <https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html>
- systemd.service(5) — `Type=`의 여덟 값 · `Restart=`와 표 · `RestartSec=` · `RestartSteps=` · `TimeoutStartSec=`/`TimeoutStopSec=` · `WatchdogSec=` · `SuccessExitStatus=` · 기본 의존. <https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html>
- systemd.kill(5) — `KillMode=` · `KillSignal=`. systemd.timer(5) · systemd.time(7) — 타이머 설정과 달력 식. systemd-system.conf(5) — 관리자의 기본값. systemd.special(7) — `network-online.target`. systemd.exec(5) — `StandardOutput=` · `SyslogLevelPrefix=` · 종료 상태 표의 203. systemctl(1) — `enable` · `mask` · `edit` · `daemon-reload` · `reset-failed`.
- systemd-journald.service(8) · journald.conf(5) · journalctl(1) · systemd.journal-fields(7) · sd-daemon(3). <https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html>
- logrotate(8) 3.21.0(깔린 판과 man7.org의 것) · 작성 환경의 `/etc/logrotate.conf` · `logrotate.timer` · `logrotate.service`(`systemctl cat`). <https://man7.org/linux/man-pages/man8/logrotate.8.html>
- man-pages(man7.org): write(2) · full(4) · statfs(2) · mke2fs(8).
- 받아 두었으나 글의 근거로 쓰지 않은 것: systemd.syntax(7) · systemd-run(1) · systemd.resource-control(5) · systemd.target(5) · systemd.socket(5) · systemd-analyze(1) · systemd-cat(1) · daemon(7) · logrotate.conf(5) · Journal File Format(systemd.io).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · systemd 255.4 · 일반 사용자의 사용자 관리자(`systemctl --user`, sudo 없이), 2026-12-23. 유닛은 `$XDG_RUNTIME_DIR/systemd/user/`에 `nt006-` 접두사로 두었다가 실험 뒤 전부 지우고 `daemon-reload` 했다. 시스템 관리자와 `/etc`는 건드리지 않았다.

- 의존: `Wants=`만 있을 때와 드롭인으로 `After=`를 더했을 때의 시작 차례(`journalctl --user -o short-monotonic`), `systemctl --user cat` · `show`.
- `Type=simple`과 `exec`에서 없는 바이너리의 `start` 종료 코드와 `ExecMainStatus=203`.
- 재시작: `exit 1`의 되풀이(기본값 100ms · 10초 · 5번)와 `Start request repeated too quickly.`, 한도 뒤의 `start` 실패, `reset-failed`. 끝난 까닭 넷(`exit 0` · SIGTERM · SIGKILL · `stop`)의 `NRestarts`.
- 멈춤: SIGTERM을 무시하는 셸 스크립트에 `TimeoutStopSec=2`(2.15초 · `stop-sigterm` 타임아웃 · SIGKILL). 자식 둘을 둔 서비스의 주 프로세스만 SIGKILL로 죽였을 때 남은 자식의 정리.
- 타이머: 3초 걸리는 `oneshot`에 2초 주기 타이머(겹치지 않음), `TZ=UTC systemd-analyze calendar`, `list-timers`.
- 저널: `<3>` 접두사와 `-p err`, `-o json`의 필드(서른 개), `journalctl --disk-usage`와 부팅 로그의 `System Journal … max 4.0G` 줄.
- logrotate 3.21.0(저장소 밖 임시 자리 · 따로 둔 상태 파일): `create`와 `copytruncate`에서 쓰는 프로그램(Python 3.12)의 fd와 inode · 크기.
- 디스크: `/dev/full`에 쓰기(셸 · Python 3.12 · JDK 21.0.5), `stat -f /`의 free와 available.
- 글에는 출력에서 줄을 골라 실었고(그렇게 적었다) 유닛의 설명 글과 일부 줄을 뺐다. `Type=`과 끝난 까닭의 실험은 출력 블록 없이 본문 한 줄로 결과만 옮겼다(줄 수 때문에).
- 돌리지 못한 것: 시스템 관리자(PID 1)의 유닛, `enable`과 재부팅 뒤의 시작, `/etc/systemd/system`의 드롭인, `network-online.target`, `Type=notify` · `forking`, `WatchdogSec=`, `OnFailure=`, `Persistent=`의 따라잡기, 저널의 속도 제한과 `--vacuum-size=` · `--rotate`, `postrotate`로 다시 열기, 실제로 가득 찬 디스크. root가 필요하거나 시스템을 바꾸는 것들이다. 글에 "돌리지 않은 것"으로 적고 문서를 근거로 달았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/39-boot-and-init-systemd/2-summary.md` — "해결하는 문제" 들머리의 "뒤 편(os/45 서비스 관리)"과 "PID 1" 절의 "유닛 자체의 설명은 뒤 편에 둔다", 장애 4의 "유닛의 차례와 기다림을 고치는 법은 뒤 편에 둔다"에 `[45-linux-service-management](../45-linux-service-management/2-summary.md)` 링크. 관련 주제의 후속 목록에도 한 줄.
- `cs/os/04-process-and-lifecycle/2-summary.md` — "서비스 관리자에게 그룹 단위로 끄게 한다. systemd `KillMode=control-group`" 줄 옆이나 관련 주제에: `45 — 서비스 관리자가 유닛의 cgroup을 멈추는 차례`.
- `cs/os/06-signals/2-summary.md` — SIGTERM 뒤 SIGKILL이 나오는 대목이나 관련 주제에: `45 — systemd의 SIGTERM → TimeoutStopSec → SIGKILL`.
- `cs/os/21-files-and-descriptors/2-summary.md` — 로그 회전 예방 줄(`copytruncate`) 옆에: `45 — 회전의 두 방식과 실험`. `LimitNOFILE=`이 나오는 줄에도 유닛 설정이라는 뜻으로 한 줄.
- `cs/os/13-oom-and-memory-limits/2-summary.md` · `cs/os/37-os-symptom-index/2-summary.md` · `cs/os/38-os-incidents/2-summary.md` — `journalctl -k`가 나오는 자리나 "더 읽기" 칸에 45번(저널). `37`에는 `ENOSPC` 줄과 `Start request repeated too quickly` · `stop-sigterm timed out` 증상을 더할 때.
- `cs/reliability/14-graceful-shutdown/2-summary.md` — 관련 주제에: `os/45 — 종료 신호를 보내는 쪽(서비스 관리자)의 차례와 타임아웃`.
- `cs/reliability/49-steady-state-fail-fast-and-supervision/2-summary.md` — 감독 트리 절이나 "로그 보존" 표 옆에: `os/45 — 호스트의 감독자(systemd)의 재시작 정책과 시작 한도 · 저널의 상한`.
- `cs/reliability/30-scheduler-and-cron-ha/2-summary.md` — 관련 주제에: `os/45 — 호스트 한 대의 타이머`. `cs/reliability/15-logging/2-summary.md` — 관련 주제에 `os/45`(표준 출력이 저널의 레코드가 되는 길).
- `cs/os/40-users-permissions-and-capabilities/2-summary.md` — "서비스의 힘을 줄이는 차례"에: `45 — 유닛 파일의 나머지 설정`.

### 확인하지 못한 것

- 시스템 관리자(PID 1)에서의 동작은 보지 못했다. 실험은 모두 사용자 관리자에서 했다. 기본값(100ms · 10초에 5번 · 90초)은 `systemctl --user show`와 문서가 같았지만, 배포판이 시스템 쪽 기본값을 바꿔 두었는지는 보지 않았다.
- `SystemKeepFree=`의 기본값은 255판 문서가 15%, 263판 문서가 5%다. 어느 판에서 바뀌었는지는 찾지 않았다. 글에는 둘을 다 적었다.
- 재시작이 "종료 뒤 100ms"가 아니라 0.3초쯤 뒤에 예약됐다(저널의 시각). 타이머가 모이는 효과로 짐작하지만 확인하지 않아 글에는 간격을 적지 않았다.
- 타이머 실험에서 2초 주기의 작업이 3초 간격으로 돈 것을 "이미 활성이면 다시 시작하지 않는다"는 문서의 말로 설명했다. `oneshot`은 도는 동안 `activating`이므로 문서의 "active"와 글자까지 같은 경우는 아니다. `OnUnitActiveSec=`의 기준 시점이 `oneshot`에서 언제인지는 소스로 확인하지 않았다.
- "재시작 간격이 2초를 넘으면 기본 한도에 닿지 않는다"는 한도의 정의(구간 안에 burst번보다 많이)에서 끌어낸 계산이고 돌려 보지 않았다. 정답 6과 단계 학습의 Q6이 이 계산에 기댄다.
- "밑줄 필드를 흉내 낸 글을 표준 출력에 써도 `MESSAGE`일 뿐"(단계 학습 Q9의 바꾼 질문)은 systemd.journal-fields(7)의 "바꿀 수 없다"에서 끌어낸 것이고 돌려 보지 않았다.
- `copytruncate`의 유실은 문서의 경고만 적었다. 실험에서는 잃은 줄이 없었다.
- 슈퍼유저 몫 5%는 mke2fs(8)의 기본값과 `stat -f /`의 차(5.1%)로 보았다. `tune2fs -l`로 그 파일 시스템의 설정값을 직접 읽지는 못했다(root가 필요하다).
- inode가 다 찬 경우와 다른 파일 시스템(XFS · Btrfs)의 예약은 쓰지 않았다.
- 실험 출력에는 사용자 관리자의 PID와 uid 1000이 든 cgroup 경로가 그대로 보인다(호스트 이름 · 주소는 없다).
- 읽는 차례("39 바로 뒤 · 05 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 영역의 맨 뒤에 놓인다.

### 출처 대조 (2026-12-23)

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 110개로 나누어 2026-12-23에 원문을 새로 받아 대조했다(freedesktop.org의 systemd 255판과 263판 문서 · `Storage=`와 `SystemKeepFree=`는 256 ~ 262판도 · systemd `NEWS`와 v255 소스 · man7.org). 실험은 유닛을 새로 써서 다시 돌렸고(의존과 차례 · `Type=` · 재시작과 한도 · 멈춤 · 타이머 · 저널 접두사 · logrotate · `/dev/full` · `stat -f`) 결과가 글과 같았다. 고친 것은 열이다. ① 이 글이 쓰는 유닛의 종류는 넷이 아니라 셋이고, 유닛 파일의 자리도 "셋"이 전부가 아니다. ② 시그널로 죽은 것이 "깨끗한 종료"인 것은 `oneshot`에는 맞지 않는다(돌려 보니 SIGTERM으로 죽은 `oneshot`을 `on-failure`가 다시 띄웠다). ③ 시작 한도에 닿은 유닛은 구간이 지나면 손으로 다시 시작할 수 있다(정답 6도. 돌려 보았다). ④ 255판과 263판에서 다른 기본값은 하나가 아니라 둘이다 — `Storage=`가 259판부터 `persistent`이고, `SystemKeepFree=`의 5%는 262판부터다. ⑤ 속도 제한은 저널이 더 쓸 수 있는 공간에 따라 곱해져(16MB까지면 2배) "30초에 2만 줄이면 버려진다"가 대개 맞지 않는다. 질문 9 · 정답 9 · 단계 학습을 함께 고쳤다. ⑥ 장애 3의 원인에서 "핸들러가 없다"(SIGTERM의 기본 동작이 종료다)와 "셸이 자식에게 신호를 넘기지 않는다"(기본 `control-group`은 자식에게도 직접 보낸다)를 뺐다. 래퍼가 문제가 되는 것은 `KillMode=mixed`일 때라고 고쳤다. 둘 다 돌려 보았다. ⑦ OOM 킬러에 죽은 서비스의 결과는 `signal`이 아니라 `oom-kill`이다. ⑧ 준비를 아는 것이 `notify`뿐이라는 말을 표의 다섯 가운데로 좁혔다(`notify-reload` · `dbus`도 안다). ⑨ `systemctl edit`와 `enable`은 `daemon-reload`를 스스로 한다(정답 2도). ⑩ 저널을 지우는 기준에 파일 수의 상한(100개)을 더하고, 회전하는 법이 "둘"이라는 말과 레코드의 필드 수에 단서를 달았다.

위 "확인하지 못한 것" 가운데 넷은 풀렸다. `SystemKeepFree=`가 바뀐 판(262), 재시작 간격과 한도의 계산(1.5초는 다섯 번 뒤 거절, 2.1초는 열두 번 재시작까지 거절 없음), 표준 출력에 밑줄 필드를 흉내 낸 글(다른 유닛의 로그로 잡히지 않았다), `OnUnitActiveSec=`의 기준 시점(v255 `timer.c`에서 유닛이 `inactive`를 벗어난 때와 타이머가 마지막으로 띄운 때 가운데 늦은 쪽).

남은 약한 곳: 시스템 관리자(PID 1)의 동작 · `network-online.target` · `notify` · `Persistent=`의 따라잡기 · 속도 제한에 실제로 걸린 모습 · `oom-kill` 결과는 문서와 소스로만 보았다. 장애 시나리오의 "흔한 원인"은 앞의 설정에서 끌어낸 것이고 빈도의 근거는 없다.

## 41-shell-pipes-and-process-environment — 셸이 커널에 시키는 일: 파이프와 프로세스 환경 (2026-12-23)

### 범위

- 셸이 `fork`와 `execve` 사이에서 하는 일(명령 찾기 · 내장 명령과 서브셸 · 리다이렉션 = `dup2`와 처리 차례 · 파이프라인의 잇기와 닫기), 환경 변수(`execve`의 `envp` · export · 명령 앞 대입 · 사본 · `/proc/<pid>/environ`), 세션 · 프로세스 그룹 · 제어 터미널 · 포그라운드 그룹, 작업 제어가 꺼진 셸(스크립트)의 Ctrl+C, 백그라운드의 터미널 읽기 · 쓰기(SIGTTIN · SIGTTOU), SIGHUP의 사슬과 `nohup` · `disown` · `setsid`, 끊긴 터미널에 쓰기(`EIO`), 프로그램에서 자식을 띄울 때 정할 것(Java `ProcessBuilder` · Node `spawn`).
- 읽는 자리는 30 뒤, 31 앞이다. 폴더 번호는 41이라 커리큘럼의 5.5 소절(IPC · 링킹 · 격리 · 관측)에서 30 바로 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 41 → 42).
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/`에서 프로세스 그룹 · 세션 · 제어 터미널 · setsid · SIGHUP · nohup · dup2 · 리다이렉션을 찾았다. `cs/os` 안에서는 `04`(새로 고아가 된 그룹의 예외 한 줄) · `05`(fork와 exec 사이의 `dup2` 예) · `30`(파이프 예의 `dup2`) · `37`(129 줄)이 낱말을 쓰기만 했고, 정의하는 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: fork · exec · wait의 시간표와 `O_CLOEXEC`(`os/05`) · 시그널의 기본 동작과 무시 설정의 `execve` 뒤 유지 · 128 + N(`os/06`) · fd 표와 열린 파일 기술(`os/21`) · 파이프의 버퍼 · EOF · SIGPIPE · 읽지 않는 파이프의 교착(`os/30`) · 고아의 입양(`os/04`) · 환경 변수로 넘기는 설정의 값(`software-design/48`) · 해시 테이블(`data-structure/05`).
- 좁힌 것: 셸의 문법(인용 · 확장 · 종료 상태 · `set -euo pipefail`)과 "스크립트의 조용한 실패"는 싣지 않았다. 파이프라인의 종료 상태가 마지막 명령의 것이라는 한 줄만 두고 `issue/shell/exit-status-semantics`를 가리켰다. 인자 · 환경의 크기 상한도 `E2BIG` 한 줄과 `issue/shell/argument-size-limit` 링크뿐이다. `languages/shell` 묶음은 이 브랜치에 아직 없어 링크 없이 이름만 적었다.
- 일부가 겹치는 패턴 카드 넷은 사례의 자리로 가리켰다: `issue/cross-cutting/os/process-group-and-tree-termination`(그룹 · 트리 단위의 종료) · `job-lifetime-bound-to-user-session`(cgroup과 사용자 세션) · `pty-semantics`(pty에 쓴 바이트의 뜻) · `subprocess-lifecycle-and-pipes`(자식 회수와 파이프). 이 글은 정의와 장치를, 카드는 겪은 사례를 맡는다. `playground/python/python-networking/11-process-management`는 Python `subprocess`의 쓰는 법이라 겹치지 않는다.
- 서비스 관리자가 프로세스를 띄우는 쪽은 `os/45`로 넘겼다(표의 한 줄과 링크).

### 연 출처

모두 2026-12-23에 원문을 받아 읽었다(man7.org의 man-pages 6.20 · pubs.opengroup.org의 POSIX.1-2024 · gnu.org · sourceware.org · GitHub의 `v7.0` 태그 · freedesktop.org · docs.oracle.com · nodejs.org · OSTEP).

- credentials(7) — 세션 · 프로세스 그룹("job") · 두 단 계층 · 제어 터미널과 `O_NOCTTY` · 포그라운드 작업 · SIGTTIN · `TOSTOP`과 SIGTTOU · fork · execve에서의 상속. <https://man7.org/linux/man-pages/man7/credentials.7.html>
- setsid(2)(`EPERM` · 새 세션에 제어 터미널 없음) · setpgid(2)(같은 세션 · `EACCES`) · tcgetpgrp(3) · tty(4) · pty(7) · termios(3)(`ISIG` · `TOSTOP` · `VINTR` · `VQUIT` · `VSUSP` · `VEOF`).
- environ(7)(NULL로 끝나는 배열 · fork의 사본 · 로그인과 셸 초기화) · execve(2)(`E2BIG`) · proc_pid_environ(5)(처음 환경 · ptrace 접근 검사) · dup(2)(같은 열린 파일 기술) · kill(2)(0과 음수 PID) · signal(7)(SIGHUP · SIGTSTP · SIGTTIN · SIGTTOU) · ps(1)(`STAT`의 `s` · `+`) · proc_pid_stat(5)(5 · 6 · 8번째 칸) · nohup(1) · setsid(1).
- POSIX.1-2024 — Shell Command Language 2.7 · 2.9.1 · 2.9.2 · 2.13, General Terminal Interface 11.1.4 · 11.1.10, Definitions 3.86 · 3.247, `_exit()`, `cd`의 RATIONALE. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- Bash Reference Manual 5.3판(2025-05-18) — 3.2.3 · 3.6 · 3.7.1 · 3.7.2 · 3.7.3 · 3.7.4 · 3.7.6 · 7.1. <https://www.gnu.org/software/bash/manual/bash.html>
- The GNU C Library Reference Manual 2.44 — 29.5.3 Launching Jobs(양쪽에서 `setpgid`). <https://sourceware.org/glibc/manual/latest/html_mono/libc.html>
- 커널 소스 `drivers/tty/tty_jobctrl.c`(v7.0) — `tty_signal_session_leader`(세션 리더에 SIGHUP · SIGCONT). `drivers/tty/n_tty.c` · `kernel/exit.c` · `include/linux/binfmts.h`는 받아 두었으나 글의 근거로 쓰지 않았다.
- logind.conf(5)(`KillUserProcesses=`) · systemd.exec(5) "Environment Variables in Spawned Processes". <https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html>
- Java 21 API `ProcessBuilder` · `System.getenv` · Node.js 18 `child_process`(`env` · `options.detached`).
- OSTEP 5장 "Interlude: Process API". <https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf>
- 받아 두었으나 글에 쓰지 않은 것: fork(2) · wait(2) · pipe(2) · pipe(7) · open(2) · chdir(2) · exec(3) · getenv(3) · setenv(3) · system(3) · popen(3) · posix_spawn(3) · daemon(3) · env(1) · pts(4) · ioctl_tty(2) · TIOCSCTTY(2const) · proc_pid_fd(5) · loginctl(1) · 커널 문서 sysctl/fs · POSIX 8장 Environment Variables · exec.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · 일반 사용자(sudo 없이), 2026-12-23. 글을 마무리하면서 pty 실험 셋 · C 프로그램 둘 · 스크립트의 그룹 · 끊긴 터미널에 쓰기 · 두 번 연 파일을 한 번 더 돌려 결과가 글과 같음을 확인했다(PID만 달랐다).

- 리다이렉션: `strace -f`로 본 자식의 `openat` → `dup2` → `close` → `dup2` → `execve`, 차례를 바꾼 두 줄의 fd 1 · 2, 한 파일을 두 번 연 덮어쓰기(bash 5.2.21 · strace 6.8).
- 파이프라인: C로 쓴 두 자식 띄우기와 그룹, 부모의 `close`를 뺀 판이 `timeout 2`에 걸리는 것(gcc 13.3), bash의 `pipe2` · `clone` · `close` · `wait4` 차례.
- 환경: export · 명령 앞 대입 · 자식의 변경 · 실행 중에 더한 변수와 `/proc/self/environ`(bash · Python 3.12.3), `ProcessBuilder`(JDK 21.0.5), `spawn`의 `env`(Node 18.19.1).
- 세션 · 그룹 · 터미널(Python `pty` 모듈로 만든 pty 안의 `bash -i` · procps-ng 4.0.4): 작업마다의 PGID와 `TPGID`, Ctrl+C, 백그라운드의 읽기(`Stopped (tty input)`)와 `stty tostop` 뒤의 쓰기, 스크립트 셸의 그룹과 `&` 명령의 fd 0, pty를 끊었을 때 다섯 가지 띄우기의 생존, 끊긴 터미널에 쓰기의 `EIO`.
- 실험 디렉터리의 경로는 `<dir>`로, 부모 디렉터리 이름이 찍히는 줄은 마지막 마디만 남겼다.
- 돌리지 못한 것: 실제 SSH 접속의 끊김(pty의 반대쪽 끝을 닫는 것으로 대신했다) · `KillUserProcesses=yes`에서의 로그아웃(설정을 바꾸려면 root가 필요하다) · 새로 고아가 된 그룹에 가는 SIGHUP · SIGCONT(POSIX의 글만 근거로 달았다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/05-fork-exec-wait/2-summary.md` — "관련 주제·근거"의 후속 목록에: `[41-shell-pipes-and-process-environment](../41-shell-pipes-and-process-environment/2-summary.md) — fork와 exec 사이에서 셸이 실제로 하는 일(리다이렉션 · 파이프 · 환경 · 그룹)`. 핵심 문장의 "그 사이에서 자식이 리다이렉트·파이프·환경을 바꿀 수 있다"가 이 주제로 이어진다.
- `cs/os/30-ipc/2-summary.md` — "관련 주제·근거"의 후속에: `41 — 셸이 파이프라인을 잇고 닫는 차례`.
- `cs/os/06-signals/2-summary.md` — 관련 주제의 후속에: `41 — 터미널이 시그널을 보내는 단위(포그라운드 프로세스 그룹)와 SIGHUP의 사슬`.
- `cs/os/21-files-and-descriptors/2-summary.md` — 관련 주제의 후속에: `41 — 리다이렉션 = dup2, 한 번 열기와 두 번 열기의 차이`.
- `cs/os/04-process-and-lifecycle/2-summary.md` — 새로 고아가 된 프로세스 그룹을 말하는 예외 줄 아래나 관련 주제에: `41 — 세션 · 프로세스 그룹 · 고아 프로세스 그룹의 정의`.
- `cs/os/37-os-symptom-index/2-summary.md` — 129(SIGHUP) 줄의 "더 읽기" 칸에 41번.
- `cs/os/45-linux-service-management/2-summary.md` — 관련 주제의 선행에: `41 — 터미널에서 띄운 프로세스가 로그인 세션에 묶이는 까닭`.
- `issue/cross-cutting/os/process-group-and-tree-termination/2-summary.md` · `job-lifetime-bound-to-user-session/2-summary.md` — 관련 자리에 `cs/os/41`(세션 · 그룹 · SIGHUP의 정의).
- `languages/shell` 묶음이 병합되면 그 README나 첫 주제에: `cs/os/41 — 셸이 커널에 시키는 일`. 이 글 들머리의 "`languages/shell` 묶음"에도 그때 링크를 건다.

### 확인하지 못한 것

- bash의 동작은 5.2.21에서 돌리고 5.3판 매뉴얼의 글로 근거를 달았다. dash · zsh 등 다른 셸의 동작은 보지 않았다.
- 커널이 끊김 때 세션 리더에만 SIGHUP을 보내는 것은 `tty_signal_session_leader`의 코드와 pty 실험(아무것도 하지 않은 작업만 죽음)으로 보았다. 직렬 터미널 · 실제 SSH 서버가 pty를 닫는 길은 따로 보지 않았다.
- `KillUserProcesses=`의 배포판별 기본값은 작성 환경(Ubuntu 24.04의 설정 파일 주석 `#KillUserProcesses=no`)만 보았다.
- Java에서 자식을 그룹째 끝내는 길은 보지 않았다.
- 읽는 차례("30 뒤 · 31 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 영역의 뒤쪽에 놓인다.

### 출처 대조 (2026-12-23)

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 100개로 나누어 2026-12-23에 원문을 새로 받아 대조했다(man7.org · POSIX.1-2024 · Bash 5.3판 매뉴얼 · glibc 2.44 매뉴얼 · 커널 v7.0 `tty_jobctrl.c` · systemd · Java 21 · Node 18 · OSTEP). 실험은 프로그램을 새로 써서 다시 돌렸고, 아래 ①을 빼면 결과가 글과 같았다. 고친 것은 열이다. ① bash가 파이프를 닫는 차례는 "`clone` 두 번 뒤에 닫기"가 아니라 `clone` → `close(4)` → `clone` → `close(3)`이다(strace로 네 번 확인). ② 파이프라인의 마지막 칸은 `lastpipe`를 켜고 작업 제어가 꺼져 있으면 셸 안에서 돈다. 파이프라인이 끝나기를 기다리는 것도 `&`가 없을 때다. ③ 백그라운드의 읽기가 늘 정지로 이어지지는 않는다. SIGTTIN을 무시하거나 막았거나 고아 그룹이면 `EIO`다(무시한 `cat`으로 돌려 보았다). ④ 끊김의 사슬에서 bash가 끝날 때 커널이 SIGHUP을 보내는 상대는 끊길 때의 포그라운드 그룹이다. ⑤ `(deleted)`가 붙은 파일에는 "반대쪽"이 없다. 끊긴 터미널의 `/dev/pts/N (deleted)`로 바꾸었다. ⑥ 서비스 관리자에 맡기면 로그인 세션과 무관하다는 말을 시스템 서비스로 좁히고, 사용자 서비스에는 `enable-linger`가 필요하다고 적었다(`issue/cross-cutting/os/job-lifetime-bound-to-user-session`과 어긋나던 곳). ⑦ 자식이 물려받는 것에 무시한 시그널을 더하고, 질문 1의 "넷은 무엇"을 "넷을 들어라"로 고쳤다. ⑧ `KillUserProcesses=`에서 root가 기본으로 빠진다는 단서를, 정답 10에는 이 설정이 꺼져 있을 때라는 단서를 달았다. ⑨ 실험 E1의 `env` 출력이 추린 것임을 밝혔다. ⑩ 음수 PID로 그룹에 보내기를 돌려 보고 "돌리지 않음"을 바꾸었다.

"확인하지 못한 것" 가운데 둘은 풀렸다. 스크립트의 bash는 명령이 SIGINT로 죽으면 자기도 SIGINT로 끝났고, 명령이 SIGINT를 처리하고 정상으로 끝나면 다음 줄로 넘어갔다(pty에서 확인). Node의 `detached: true`로 띄운 자식은 PID · PGID · SID가 같았고 음수 PID로 보낸 SIGTERM에 끝났다.

남은 약한 곳: 실제 SSH 접속의 끊김 · `KillUserProcesses=yes`에서의 로그아웃 · 고아가 된 그룹에 가는 SIGHUP은 문서로만 보았다. 장애 시나리오의 "흔한 까닭"에는 빈도의 근거가 없다.

## 42-ebpf-and-dynamic-tracing — eBPF와 동적 추적 (2026-12-24)

### 범위

- eBPF 프로그램이 커널에서 돌기까지(`bpf(2)` · 적재 · 검증 · JIT · 붙이기 · fd의 수명), 바이트코드(레지스터 · 명령 크기 · helper 호출), 검증기(두 단계 · 레지스터의 종류 추적 · 널 검사 · 100만 명령 상한 · 512바이트 스택 · 뒤로 뛰는 분기와 `CAP_BPF` · 가지치기), 훅(kprobe · kretprobe · tracepoint의 동작과 맞바꿈 · fentry/uprobe/USDT는 이름만), 맵과 링 버퍼(커널 안 집계 · `max_entries`와 `E2BIG` · perf 버퍼와 BPF 링 버퍼), helper와 BTF · CO-RE, 권한(`unprivileged_bpf_disabled` · `CAP_BPF` · `CAP_PERFMON` · lockdown), `bpftrace` 한 줄 읽기, 관측 밖의 쓰임(XDP · tc · LSM · sched_ext)을 표 하나로.
- 장치까지만 썼다. 운영에서 늘 켜 두는 프로파일링의 설계는 싣지 않았다(목록의 메모 — `reliability` 쪽 주제의 몫).
- 읽는 자리는 31 뒤, 32 앞이다. 폴더 번호는 42라 커리큘럼의 5.5 소절에서 31 바로 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다.
- 파일: `1-question.md`(10문항 — 질문이 쓰는 바이트코드 · 필터 코드 · 스크립트는 그 질문의 몸 안에) · `2-summary.md`(440줄) · `3-answer.md` · `4-study.md`(절 10개 + 새 질문 둘 + 통합) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`에서 eBPF · bpftrace · kprobe · tracepoint · uprobe · XDP를 찾았다. `cs/os/02`와 `cs/os/31`은 "eBPF 계열로 대신한다"는 한 줄씩뿐이고 정의가 없었다. `history/network/06-현대-네트워킹`의 7절이 eBPF · XDP · Cilium을 연표와 한 문단으로 다룬다(네트워킹의 흐름). 정의하는 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 옛 BPF(cBPF) 소켓 필터와 `tcpdump -d`(`network/50`의 BPF 필터 절) · 트랩(`os/03`) · `strace`의 정지 비용과 `perf_event_paranoid`(`os/02` · `os/31`) · capability · seccomp · LSM의 정의(`os/40`) · fd의 상속과 복제(`os/21`) · 기본 스케줄러(`os/08`) · 컨테이너가 커널을 함께 쓴다는 것(`os/28`) · 해시 맵 · 링 버퍼 · LRU · DFS(`data-structure/05` · `25` · `10` · `algorithm/12`).
- 좁힌 것: 네트워킹 쪽 쓰임(XDP · tc)은 표의 두 줄과 "앞에서 버리면 싸다" 한 줄만 두고 `history/network/06`과 `network/25`를 가리켰다. uprobe · USDT · fentry는 이름과 한 줄 설명뿐이다. libbpf로 프로그램을 쓰는 법(스켈레톤 · 링크 · 고정)은 싣지 않았다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다(rfc-editor.org · man7.org · GitHub의 커널 `v7.0` 태그 · bpftrace 저장소의 `v0.20.2`와 `v0.27.1` 태그 · Cilium 저장소).

- RFC 9669 "BPF Instruction Set Architecture (ISA)"(2024-10) — 초록("no longer an acronym") · 3절 명령 인코딩(64비트 · 128비트) · 5.3 원자적 연산. <https://www.rfc-editor.org/rfc/rfc9669.txt>
- bpf(2) — 명령 · 맵 · 정적 분석 · fd와 수명 · `PERF_EVENT_IOC_SET_BPF`(4.1) · `E2BIG` · JIT와 `CONFIG_BPF_JIT_ALWAYS_ON` · HISTORY(3.18). bpf-helpers(7) — `bpf_ktime_get_ns` · `bpf_get_current_pid_tgid` · `bpf_probe_read_kernel` · `bpf_ringbuf_reserve`. capabilities(7) — `CAP_BPF` · `CAP_PERFMON`(5.8). perf_event_open(2) — kprobe · uprobe PMU. kernel_lockdown(7). <https://man7.org/linux/man-pages/man2/bpf.2.html>
- 커널 문서(v7.0) — `Documentation/bpf/verifier.rst`(두 단계 · 레지스터 종류 · `PTR_TO_MAP_VALUE_OR_NULL` · Pruning) · `bpf_design_QA.rst`(레지스터 규약 · 안정 ABI가 아닌 것 · cBPF 변환 · 읽기와 쓰기) · `ringbuf.rst` · `map_hash.rst` · `map_array.rst` · `btf.rst` · `libbpf/libbpf_overview.rst`(CO-RE) · `libbpf/program_types.rst` · `prog_lsm.rst` · `Documentation/trace/kprobes.rst` · `tracepoints.rst` · `Documentation/networking/filter.rst` · `Documentation/scheduler/sched-ext.rst` · `Documentation/admin-guide/sysctl/kernel.rst`.
- 커널 소스(v7.0) — `kernel/bpf/verifier.c`(`push_insn`의 뒤로 뛰는 분기와 `bpf_capable` · 오류 문구) · `kernel/bpf/syscall.c`(`is_perfmon_prog_type` · `is_net_admin_prog_type` · 명령 수 상한) · `include/linux/bpf.h`(`BPF_COMPLEXITY_LIMIT_INSNS` 1000000) · `include/linux/filter.h`(`MAX_BPF_STACK` 512) · `include/uapi/linux/bpf.h`(`enum xdp_action` · helper 번호) · `net/core/filter.c`(`bpf_check_classic` · `check_load_and_stores`) · `include/linux/security.h`(lockdown 사유).
- 들어온 버전은 태그 사이의 파일 유무로 확인했다: `Documentation/scheduler/sched-ext.rst`(v6.11 없음 · v6.12 있음) · `Documentation/bpf/bpf_lsm.rst`(v5.6 없음 · v5.7 있음) · `Documentation/bpf/ringbuf.rst`(v5.7 없음 · v5.8 있음).
- bpftrace — `man/adoc/bpftrace.adoc`(v0.20.2: Probes · kfunc · `BPFTRACE_MAX_MAP_KEYS` · `BPFTRACE_MAX_PROBES` · `BPFTRACE_PERF_RB_PAGES` · hist) · `docs/tutorial_one_liners.md`(Lesson 1 · 3 · 4 · 5 · 6 · 7 · 8) · `docs/language.md`(v0.27.1: fentry · "lost map update events"). 최신 릴리스 v0.27.1(2026-10-24)은 GitHub API로 확인했다. <https://github.com/bpftrace/bpftrace>
- Cilium 문서 "BPF and XDP Reference Guide"의 프로그램 유형(XDP · tc) — 저장소의 `Documentation/reference-guides/bpf/progtypes.rst` 원문.
- 받아 두었으나 글의 근거로 쓰지 않은 것: `Documentation/bpf/kfuncs.rst` · `bpf_licensing.rst` · `bpf_prog_run.rst` · `redirect.rst` · `prog_sk_lookup.rst` · `map_cgroup_storage.rst` · `Documentation/trace/events.rst` · `kprobetrace.rst` · `uprobetracer.rst` · `fprobe.rst` · `Documentation/userspace-api/seccomp_filter.rst` · `kernel/bpf/core.c` · `trampoline.c` · `kernel/trace/bpf_trace.c`(lockdown 검사 자리만 봄) · socket(7) · bpftrace `reference_guide.md` · Cilium `architecture.rst`.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · 일반 사용자(sudo 없이), 2026-12-24.

- eBPF C(tracepoint에 붙는 카운터 — 해시 맵)를 `clang -O2 -g -target bpf`로 컴파일하고 `llvm-objdump-18 -d`로 바이트코드를 뽑았다(clang 18.1.3). 커널에 싣지는 않았다.
- cBPF 소켓 필터 다섯을 유닉스 도메인 데이터그램 소켓에 `SO_ATTACH_FILTER`로 붙였다(gcc 13.3). 넷(범위 밖 분기 · `ret`로 끝나지 않음 · 쓰지 않은 메모리 칸 읽기 · 상수 0으로 나누기)은 `EINVAL`, 하나는 붙어서 데이터그램 넷 가운데 둘만 통과했다. 단계 학습의 바꾼 질문 둘(두 줄만 남긴 필터 · 두 `ret`가 모두 통과인 필터)도 돌려 답을 확인했다.
- 권한 없는 `bpf(BPF_PROG_LOAD)`의 `EPERM`(strace 6.8로도 확인) · bpftrace 0.20.2의 root 요구 문구 · `bpftool feature probe unprivileged` · `bpftool btf dump file /sys/kernel/btf/vmlinux format c`에서 `struct trace_event_raw_sys_enter`(bpftool v7.7.0).
- 작성 환경의 값: `kernel.unprivileged_bpf_disabled=2` · `perf_event_paranoid=4` · lockdown `none` · `CONFIG_BPF_JIT_ALWAYS_ON=y` · `CONFIG_DEBUG_INFO_BTF=y`.
- 돌리지 못한 것(모두 root나 `CAP_BPF` · `CAP_PERFMON`이 필요하다): eBPF 프로그램의 적재와 검증기의 거부(오류 문구는 커널 소스에서 옮겼다) · kprobe · tracepoint에 붙이기 · bpftrace 한 줄(출력은 저장소의 튜토리얼에서 옮기고 "돌리지 않았다"고 적었다) · XDP · LSM · sched_ext · 이벤트 손실과 맵 넘침 · kretprobe의 `nmissed`.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/31-os-observability-tools/2-summary.md` — "5. 정밀 도구 — 비용이 있다"에서 eBPF를 괄호로 푼 줄(120행 부근)과 "관련 주제·근거"의 후속에: `[42-ebpf-and-dynamic-tracing](../42-ebpf-and-dynamic-tracing/2-summary.md) — eBPF의 장치(검증기 · 훅 · 맵)와 bpftrace 한 줄`.
- `cs/os/02-system-calls/2-summary.md` — 장애 4 "운영 중 `strace`로 서비스 지연"의 "오버헤드가 작은 커널 추적(eBPF 도구…)" 줄과 관련 주제의 후속에 42번.
- `cs/os/03-interrupts-traps-faults/2-summary.md` — 관련 주제의 후속에: `42 — 트랩을 쓰는 장치의 예(kprobe의 브레이크포인트)`.
- `cs/os/40-users-permissions-and-capabilities/2-summary.md` — seccomp 절의 BPF를 말하는 줄이나 관련 주제에: `42 — eBPF와 CAP_BPF · CAP_PERFMON, BPF LSM`.
- `cs/os/08-cpu-scheduling/2-summary.md` — 관련 주제의 후속에: `42 — BPF로 스케줄러를 갈아 끼우는 sched_ext`.
- `cs/os/37-os-symptom-index/2-summary.md` — 도구를 고르는 줄에 42번(권한이 있을 때의 추적).
- `cs/network/50-network-diagnostics/2-summary.md` — "7. BPF 필터" 절 끝이나 관련 주제에: `os/42 — cBPF에서 eBPF로(검증기 · 훅 · 맵)`.
- `cs/network/25-kernel-network-stack/2-summary.md` — 관련 주제에: `os/42 — 수신 경로에 프로그램을 붙이는 XDP · tc`.
- `cs/reliability/36-profiling/2-summary.md` — 관련 주제의 선행에: `os/42 — 커널 쪽 프로파일링 도구가 서 있는 장치`.
- `history/network/06-현대-네트워킹/post.md` — 7절 eBPF 문단에 `cs/os/42`(장치의 정의).

### 확인하지 못한 것

- eBPF 프로그램을 이 PC의 커널에 실어 보지 못했다. 검증기의 거부(널 검사 누락 · 쓰지 않은 스택 · 100만 명령)는 커널 문서와 소스의 글로만 근거를 달았고 오류 문구도 소스의 형식 문자열이다.
- kprobe의 동작(브레이크포인트 → 트랩 → 복사한 명령 실행)은 커널 문서의 서술이다. x86-64에서 함수 진입의 kprobe가 ftrace 자리나 점프 최적화를 쓰는 경우는 문서와 소스로 한 줄만 적었고 돌려 보지 않았다.
- fentry의 설명(트램펄린으로 거의 비용 없이 부른다)은 bpftrace 매뉴얼의 한 문장에 기댔다. `kernel/bpf/trampoline.c`는 받아 두기만 했다.
- bpftrace의 동작은 0.20.2의 문서로 적었다. 최신 0.27.1에서 `max_probes`의 기본값은 1024로 바뀌었다(글은 0.20.2의 512). root 요구 문구가 같은지는 보지 않았다(`max_map_keys` 4096과 `fentry` 이름은 0.27.1 문서에서 확인).
- "없는 맵 키는 0으로 읽힌다"는 튜토리얼 Lesson 7의 설명("now - zero")에 기댔다.
- XDP · tc의 자리 설명은 Cilium 문서에 기댔다(커널 문서에는 같은 서술을 찾지 못했다). XDP 논문(CoNEXT 2018)은 받지 못했다.
- tail call 깊이는 bpf(2)(32)와 커널 헤더(`MAX_TAIL_CALL_CNT` 33)의 숫자가 달라 글에 싣지 않았다.
- 읽는 차례("31 뒤 · 32 앞")는 학습 경로의 설정에서 따로 잡아야 한다 — 폴더 이름순으로는 41과 45 사이에 놓인다.

### 출처 대조 (2026-12-24)

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 120개로 나누어 2026-12-24에 원문을 새로 받아 대조했다(RFC 9669 · man7.org · 커널 `v7.0` 태그의 문서와 소스 · bpftrace `v0.20.2`와 `v0.27.1` · Cilium 저장소). 실험은 다시 컴파일하고 돌려 출력이 글과 같았다. 고친 것은 열이다. ① 예로 든 배열 맵과 상수 키 `0`은 리눅스 6.14부터 널 검사를 빼도 검증기가 받아들인다(커널의 selftest `verifier_array_access.c`에 같은 경우가 성공으로 적혀 있다). 예를 해시 맵으로 바꾸고(바이트코드는 같다) 예외를 적었다. ② 쓴 적 없는 스택 읽기는 `CAP_PERFMON`이 있으면 거부되지 않아 조건을 달고, 그것을 묻던 바꾼 질문 하나를 범위 밖 읽기로 바꿨다. ③ "추적 전에 들어간 호출의 반환이 잡힌다"는 튜토리얼의 설명은 kretprobe의 동작과 어긋나, 두 probe가 붙는 사이의 틈으로 바로잡았다. ④ kprobe가 걸릴 때마다 트랩이 든다는 문장에 점프 최적화와 ftrace를 더했다. ⑤ 커널 잠금에 두 단계가 있음을 적었다. ⑥ 링 버퍼의 덮어쓰기 모드를 더했다. ⑦ fentry가 "트랩 대신"이라는 말과 ⑧ "받는 프로세스는 깨어나지도 않았다"는 근거가 없어 뺐다. ⑨ "helper 호출로만"에 kfunc를 더했다. ⑩ 모듈의 버그로 "커널이 죽는다"는 단정을 풀었다.

남은 약한 곳: 검증기의 거부와 통과 · kprobe 붙이기 · 이벤트 손실은 root가 없어 소스와 문서로만 보았다. 특히 ①과 ②는 이 PC의 커널에 실어 확인하지 못했다. 장애 시나리오의 "가장 바쁜 순간의 것일수록 빠진다" 같은 증상 서술은 장치에서 끌어낸 것이고 빈도의 근거는 없다.

## 43-debuggers-core-dumps-and-symbols — 디버거 · 코어 덤프 · 심볼 (2026-12-24)

### 범위

- ptrace(붙는 단위 · 시작하는 두 길 · 시그널이 올 때의 멈춤 · 읽고 쓰는 명령 · 한 명령 실행 · tracer는 하나), 브레이크포인트(`int3`을 심고 되돌리는 차례 · 디버그 레지스터 · 워치포인트의 두 구현), 심볼과 디버그 정보(`.symtab` · `.dynsym` · DWARF의 DIE · 줄 번호 표 · CFI · `.eh_frame` · build ID · 떼어 둔 디버그 파일 · debuginfod), 코어 덤프(Core 동작의 시그널 · ELF의 note와 세그먼트 · `coredump_filter` · `core_pattern`의 파일과 파이프 · 쓰이지 않는 조건 · `gcore`), 런타임의 스레드 덤프(HotSpot의 SIGQUIT · 동적 attach · Serviceability Agent), ptrace 접근 검사와 Yama `ptrace_scope`.
- 맡은 것은 **장치**까지다. 가설을 세우고 좁히는 방법은 `engineering-practice/21`의 몫이라 가리키기만 했다. gdb의 명령은 적용 절에 코어를 여는 데 필요한 여덟 줄만 두었다.
- 읽는 자리는 29 뒤, 30 앞이다. 폴더 번호는 43이라 커리큘럼의 5.5 소절에서 29번 줄 바로 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 43 → 44).
- 파일: `1-question.md`(10문항 — 질문마다 쓰는 코드 · 표 · 출력이 그 질문의 몸 안에 있다) · `2-summary.md`(422줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합 · 새 질문 1) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/`의 정리 글에서 ptrace · 코어 덤프 · core dump · DWARF · 브레이크포인트 · `int3` · `core_pattern` · build-id · debuginfod · addr2line · jstack을 찾았다. 걸린 글은 "코어 덤프를 gdb로 열어 `bt`를 본다" · "strace는 ptrace로 멈춰 가며 본다"처럼 **쓰기만** 했다. build-id · debuginfod · addr2line은 한 곳에도 없었다. 정의하는 글이 없어 주제 전체를 썼다.
- 다시 정의하지 않고 가리킨 것: 트랩과 `int3` → SIGTRAP의 벡터 표(`os/03`) · 시그널의 기본 동작과 핸들러(`os/06`) · `.symtab` · `.dynsym` · 동적 링커(`os/29`) · 스택 프레임과 인자 레지스터 · 프레임 포인터의 사슬(`architecture/10`) · ptrace의 비용 수치(`os/02` · `os/31`) · setuid · capability · LSM(`os/40`) · kprobe(`os/42`) · 프로세스 상태 `t`(`os/37`) · `core_pattern`이 namespace로 나뉘지 않는다는 보안 쪽 서술(`security/32`) · 교착을 `thread apply all bt` · `jstack`으로 읽는 법(`os/19`).
- `os/02`가 이미 `ptrace_scope` 1과 `PR_SET_PTRACER`를 한 문단으로 적었다. 여기서는 네 값의 표와 접근 검사의 세 문으로 넓히고 겹치는 문장은 짧게 두었다.
- 뺀 것: `libthread_db`(GDB 매뉴얼에서 확인했으나 글에 쓰지 않았다) · rr 같은 기록-재생 디버거(`engineering-practice/21`에 있다) · minidump · Go · Python 런타임의 덤프(출처를 열지 않았다) · `systemd-coredump`의 설정값 · split DWARF.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- ptrace(2)(man-pages 6.20) — tracee의 단위, 시작하는 길, 시그널에서의 멈춤과 SIGKILL 예외, `PTRACE_PEEKTEXT` · `POKETEXT` · `GETREGS` · `CONT` · `SINGLESTEP` · `ATTACH` · `SEIZE` · `DETACH`, `ESRCH` · `EPERM`, tracer가 죽을 때, "Ptrace access mode checking"의 여섯 단계, `ptrace_scope`. <https://man7.org/linux/man-pages/man2/ptrace.2.html>
- core(5) — 쓰이지 않는 조건, `core_pattern`의 지정자와 파이프(root · 처음의 namespace · `RLIMIT_CORE` 미적용), `coredump_filter`의 비트와 기본값, systemd 절, `gcore`. <https://man7.org/linux/man-pages/man5/core.5.html>
- signal(7)(Core 동작의 시그널 표) · elf(5)(`SHF_ALLOC` · `.symtab` · `.dynsym` · `.note.gnu.build-id`) · PR_SET_DUMPABLE(2const)(dumpable이 꺼지는 경우) · proc_pid_status(5)(`TracerPid`) · proc_pid_coredump_filter(5) · proc_sys_kernel(5) · systemd-coredump(8)(받아 두기만 했다).
- 커널 소스와 문서(태그 v7.0, `gh api`) — Documentation/admin-guide/LSM/Yama.rst(네 값과 까닭) · fs/binfmt_elf.c(`fill_files_note`의 `NT_FILE` 형식 주석, 스레드마다의 note, vma마다 `PT_LOAD`) · fs/coredump.c(파이프일 때 상한을 `RLIM_INFINITY`로 두는 자리와 값 1의 특별 취급) · arch/x86/kernel/traps.c(`do_int3_user`) · arch/x86/include/uapi/asm/debugreg.h · arch/x86/kernel/ptrace.c(`u_debugreg`).
- DWARF 5 표준(2017-02-13, PDF를 글로 풀어 읽음) 2.1절 · 6.2절 · 6.4절 · 6.4.1절. dwarfstd.org 첫 쪽에서 버전 6이 작업 초안임을 확인. <https://dwarfstd.org/doc/DWARF5.pdf>
- LSB 5.0 Core 10.6절 "Exception Frames" — `.eh_frame`의 용도와 `.debug_frame`과의 관계.
- GDB 매뉴얼 "Separate Debug Files"(build ID · debug link · 찾는 차례 · `objcopy` 절차) · "Set Watchpoints"(소프트웨어 워치포인트의 속도) · "Core File Generation"(`gcore` · `use-coredump-filter`) · "Debuginfod" · "Threads" · "Files", GDB Wiki "Internals/Breakpoint Handling"(2015-02-15에 마지막으로 고쳐진 글). <https://sourceware.org/gdb/current/onlinedocs/gdb.html/>
- GNU ld 매뉴얼 `--build-id` · elfutils "debuginfod services"(0.178+ · HTTP).
- OpenJDK "HotSpot Serviceability"(Dynamic Attach · Serviceability Agent — 오래된 글이라 리눅스의 차례는 JDK 21에서 `strace`로 다시 확인했다) · JDK 21 Troubleshooting Guide "Diagnostic Tools"(SIGQUIT의 스레드 덤프 · `jcmd Thread.print` · `jhsdb`) · JDK 21 `jstack` · `jcmd` 매뉴얼.

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · x86-64 · gcc 13.3 · binutils 2.42 · gdb 15.1 · strace 6.8 · JDK 21.0.5, 일반 사용자, sudo 없이.

- ptrace로 `int3`을 심고 되돌리는 tracer를 써서 `add_score`에 세 번 멈춤(시그널 5 · `rip` 0x401866 · 한 명령 뒤 0x401869). 같은 자리를 gdb의 브레이크포인트로 걸고 `x/1xb`가 `0xf3`을 보이는 것.
- `crash.c`를 `-g -O0`으로 빌드해 `strip -g` · `strip` · `objcopy --only-keep-debug` 네 벌의 절 · 크기 · `nm` · `nm -D` · build ID. 같은 소스의 재빌드는 같은 build ID, 문자열 하나를 바꾼 빌드는 다른 build ID. `addr2line` · `readelf --debug-dump`(줄 번호 표 · DIE · 프레임 표).
- `ulimit -c unlimited`에서 죽여 커널이 쓴 코어(apport가 저장)의 `readelf -l` · `-n`과, 세 실행 파일 · 다른 빌드로 연 `bt`. `frame 2`의 `p order`, 힙의 문자열 읽기. `coredump_filter` 0x3f에서의 크기. `ulimit -c 0`에서 셸이 `(core dumped)`를 찍지만 보관소에 파일이 없는 것.
- `jstack`을 `strace` 아래에서 돌려 `ptrace` 0건과 `.attach_pid` · SIGQUIT · `.java_pid` 소켓을 봄. `kill -QUIT`의 스레드 덤프. `jhsdb jstack --pid`가 `PTRACE_ATTACH`의 `EPERM`으로 실패.
- `ptrace_scope` 1에서 자손이 아닌 `sleep`에 `gdb -p` · `strace -p`가 실패하는 문구, `strace` 아래 자식의 `TracerPid`.
- 돌리지 못한 것: `systemd-coredump` · `coredumpctl`(이 PC는 apport다), debuginfod 서버에서 받기, 하드웨어 워치포인트와 소프트웨어 워치포인트의 속도 비교, `ptrace_scope` 0 · 2 · 3(값을 바꾸려면 권한이 필요하다), 컨테이너 안에서의 코어와 ptrace(Docker를 쓰지 않았다).
- 글의 출력에서 실험 폴더의 경로는 뺐고 PID는 `PID`로 바꿨다. `readelf -SW`와 `bt`의 출력은 해당 줄만 추렸다고 라벨에 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 검증 브랜치가 병합된 뒤에 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/29-linking-and-loading/2-summary.md` — "관련 주제·근거"의 후속에: `[43-debuggers-core-dumps-and-symbols](../43-debuggers-core-dumps-and-symbols/2-summary.md) — 심볼 테이블을 디버거가 쓰는 법, DWARF와 build ID`.
- `cs/os/03-interrupts-traps-faults/2-summary.md` — 장애 절의 "코어 덤프를 `gdb`로 열어 `bt`·`x/i $pc`" 줄(271행 부근)과 관련 주제의 후속에: `43 — int3으로 만드는 브레이크포인트, 코어 덤프에 들어 있는 것`.
- `cs/os/06-signals/2-summary.md` — 기본 동작을 말하는 자리나 관련 주제에: `43 — Core 동작이 쓰는 파일과 core_pattern`.
- `cs/os/09-address-space/2-summary.md` — "이 환경의 `core_pattern`은 apport로 넘긴다"(181행 부근)와 장애의 "코어 덤프로 크래시 지점을 찾는다" 줄에 43번.
- `cs/os/02-system-calls/2-summary.md` — `ptrace_scope`를 적은 문단(160행 부근)에: `43 — 접근 검사의 세 문과 ptrace_scope의 네 값`. `cs/os/31-os-observability-tools/2-summary.md`의 strace 줄에도.
- `cs/os/19-deadlock/2-summary.md` — `gdb -p … thread apply all bt`와 `gcore`를 적은 줄(197 · 273행 부근)에 43번.
- `cs/os/37-os-symptom-index/2-summary.md` — 종료 코드 표의 "코어 `bt`" 칸이나 표 아래에: `코어가 없거나 ??뿐일 때 → 43`. `cs/architecture/22-arch-symptom-index/2-summary.md`도 같다.
- `cs/architecture/10-calling-convention-and-stack-frame/2-summary.md` — "디버거(gdb)는 프레임 포인터 없이도 DWARF 되감기 정보(`.eh_frame`)로 스택을 복원한다 [?]"(150행 부근)에 43번. 이 글의 CFI 문단(DWARF 5 6.4절 · LSB 10.6절)이 그 `[?]`의 근거가 될 수 있다 — 고치는 일은 검증 작업의 몫이다.
- `cs/engineering-practice/21-debugging-methodology/2-summary.md` — "7. 디버거 · 로그 · 추적 가운데 고르기"에: `디버거와 코어 덤프가 무엇을 읽는지는 os/43`.
- `cs/security/32-container-and-sandbox-isolation/2-summary.md` — `core_pattern`을 말하는 줄(238행 부근)에: `os/43 — 코어를 프로그램에 넘기는 설정의 동작`.
- `cs/os/40-users-permissions-and-capabilities/2-summary.md` — setuid가 ptrace 아래에서 무시된다는 줄이나 관련 주제에: `43 — dumpable 플래그와 ptrace 접근 검사`.

### 확인하지 못한 것

- gdb가 심볼을 뗀 파일의 프레임을 거슬러 갈 때 실제로 `.eh_frame`을 썼는지는 gdb의 소스로 확인하지 않았다. 글은 "세 파일에 모두 그 절이 있다"와 DWARF · LSB가 적는 용도만 말한다.
- `PTRACE_POKETEXT`가 쓰기 금지된 코드 페이지에 써지는 커널 안의 경로(사유 사본을 만드는지)는 열지 않았다. 글에는 "써진다"는 실험 결과만 있다.
- GDB Wiki의 브레이크포인트 글은 2015년의 것이다. 되돌리고 한 명령을 실행하고 다시 심는 차례는 실험의 tracer로 같은 결과를 보았으나, 지금의 gdb가 모든 경우에 그 차례를 쓰는지(자리를 옮겨 실행하는 방식 등)는 확인하지 않았다.
- HotSpot Serviceability 문서는 오래됐다. 동적 attach의 리눅스 쪽 차례는 JDK 21에서 `strace`로 확인했지만, Serviceability Agent가 "주로 ptrace"라는 서술은 `jhsdb`의 오류 문구(`PTRACE_ATTACH`)로만 뒷받침된다.
- 장애 시나리오 4 · 5의 증상(헬스 체크 실패 · 재시작 루프에서 코어가 쌓임)은 장치에서 끌어낸 것이고 사례의 출처는 없다.
- 컨테이너 런타임의 기본 seccomp 프로필이 `ptrace`를 어떻게 다루는지는 출처를 열지 않아 글에서 뺐다.

### 출처 대조 (2026-12-24)

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 130개로 나누어 원문을 새로 받아 대조했다(man7.org의 man-pages 6.20 · 커널 `v7.0` 태그의 문서와 소스 · gdb 15 소스 · DWARF 5 · LSB 5.0 · GDB와 ld 매뉴얼 · OpenJDK와 JDK 21 문서). 실험은 모두 다시 빌드해 돌렸고 주소와 build ID처럼 돌릴 때마다 달라지는 값 말고는 글과 같았다. 고친 것은 열둘이다. ① "tracer가 죽으면 tracee는 다시 돈다"에 예외가 있다. gdb가 직접 시작한 대상은 `PTRACE_O_EXITKILL`로 함께 죽고, 브레이크포인트를 심고 돌리던 gdb를 죽이면 붙었던 대상도 SIGTRAP으로 죽는다(둘 다 돌려 확인). 장애 4의 대처와 2번 질문 · 정답도 맞췄다. ② `systemd-coredump`는 죽은 프로세스의 `RLIMIT_CORE`가 모자라면 저장하지 않는다. 8번이 "0이어도 있을 수 있다"는 까닭을 커널 쪽만으로 설명하던 것을 로그인 셸과 서비스의 상한이 다르다는 것으로 고쳤다. ③ apport가 저장하지 않은 까닭을 설치된 스크립트에서 확인해 추측을 단정으로 바꿨다. ④ 권한이 바뀐 프로세스의 코어에 `suid_dumpable`을 더했다. ⑤ `ptrace_scope` 1의 예외에 `CAP_SYS_PTRACE`를 더했다. ⑥ dumpable을 꺼도 `CAP_SYS_PTRACE`가 있으면 붙는다. ⑦ 파일에서 온 사유 매핑도 쓴 적이 있으면 코어에 담긴다. ⑧ 브레이크포인트를 되돌리고 다시 심는 차례는 all-stop에서만 맞다. ⑨ build ID는 빌드 폴더가 다르면 `-g` 빌드에서 달라진다. ⑩ 실험의 빌드 옵션에서 빠진 `-O1`과 `-fno-inline`을 적었다. ⑪ `%e`는 comm 이름이다. ⑫ GDB 매뉴얼의 절차는 둘째 줄부터다. 돌리지 않았다고 적었던 셋(이미 추적 중인 대상에 붙기 · `gcore` · debug link)은 돌려 확인하고 목록을 고쳤다.

남은 약한 곳: `systemd-coredump` · `ptrace_scope` 0 · 2 · 3 · 컨테이너 안의 코어는 문서와 소스로만 보았다. 디버그 레지스터의 접근 종류는 커널 헤더의 이름을 옮긴 것이고 CPU 제조사의 매뉴얼은 열지 않았다. 장애 4 · 5의 증상 서술에는 사례의 출처가 없다.

## 44-block-devices-partitions-lvm-mount — 블록 장치 · 파티션 · LVM · mount (2026-12-24)

### 범위

- 디스크와 경로 사이의 층을 아래에서부터 정의했다. 블록 장치(major · minor · 섹터 · 이름이 바뀌는 까닭과 UUID · PARTUUID), 파티션(MBR의 32비트 한계 · GPT의 헤더 두 벌 · CRC · 보호용 MBR), LVM(PV · VG · LV · PE · device mapper의 구간 표 · 늘리기 · `pvmove` · COW 스냅샷과 thin), 파일 시스템을 만드는 일(장치의 크기와 파일 시스템의 크기는 따로 · `resize2fs` · `xfs_growfs` · discard), mount(가려지는 내용 · 플래그의 두 층 · 다섯 가지 동작 · mountinfo의 칸 · `EBUSY`), fstab(여섯 칸 · systemd의 mount 유닛과 `local-fs.target` · `nofail` · `findmnt --verify`), I/O 스케줄러(자리 · 넷의 비교 · 처음 고르는 기준), 디스크 상태 점검(SMART의 판정이 뜻하는 것).
- 읽는 자리는 21 · 40 뒤, 22 앞이다. 폴더 번호는 44라 커리큘럼의 5.4 소절에서 21번 줄 바로 아래에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 44 → 45).
- 파일: `1-question.md`(10문항 — 질문마다 쓰는 표 · 명령 · 출력이 그 질문의 몸 안에 있다) · `2-summary.md`(455줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합 · 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`의 정리 글에서 LVM · 논리 볼륨 · fstab · 마운트 · `mount(2)` · 파티션 · GPT · `lsblk` · `blkid` · device mapper · I/O 스케줄러 · `mq-deadline` · SMART · `smartctl` · TRIM · discard를 찾았다. LVM · device mapper · fstab을 설명하는 정리 글은 `cs/`에 없었다(LVM은 `database/20` · `database/57`에 GitLab 사고의 스냅숏 이름으로만 나온다). 마운트는 `os/22`(슈퍼블록을 "마운트할 때 가장 먼저 읽는다") · `os/23`(`errors=remount-ro` · 마운트 옵션) · `os/28`(Mount namespace 한 줄) · `os/39`(initramfs가 루트를 마운트 · ESP · GPT라는 낱말)에 쓰임으로만 나왔다.
- 다시 정의하지 않고 가리킨 것: 슈퍼블록 · inode · VFS(`os/22`) · 경로와 inode 번호(`os/21`) · 요청 정렬 알고리즘(SCAN · SSTF)과 `none`의 뜻(`architecture/16` — 이 글의 스케줄러 절은 자리 · 넷의 비교 · 고르는 기준만 짧게 두었다) · fsck와 `errors=remount-ro`(`os/23`) · RAID(`os/32`) · 재할당 · 보류 섹터와 스크럽(`os/32` · `os/33` — SMART 절은 판정의 뜻만) · `iostat`(`os/31`) · mount namespace와 전파(`os/28` — 한 문장) · ESP와 루트를 붙이는 차례(`os/39`) · 유닛의 의존(`os/45`) · `CAP_SYS_ADMIN`(`os/40`).
- 뺀 것: dm-crypt · LUKS(target의 이름만 한 번) · LVM RAID · 캐시 · VDO · btrfs와 ZFS의 볼륨 관리 · 새 마운트 API(`fsopen` · `fsmount`) · autofs와 `x-systemd.automount` · swap · NFS 마운트 · 멀티패스 · NVMe namespace · zoned 장치 · `ionice`와 cgroup io 제어기. 출처를 열지 않았거나 범위 밖이다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- mount(2) · umount(2) · proc_pid_mountinfo(5) · mount_namespaces(7)(man-pages 6.20) — 다섯 가지 동작, 마운트 지점마다 · 슈퍼블록마다의 플래그, `relatime`, bind의 읽기 전용 다시 마운트, `EBUSY` · `MNT_DETACH`, mountinfo의 열한 칸, systemd가 shared로 바꾼다는 것. <https://man7.org/linux/man-pages/man2/mount.2.html>
- mount(8) · fstab(5) · findmnt(8) · lsblk(8) · blkid(8) · fstrim(8) · sfdisk(8) · losetup(8) · swapon(8)(util-linux, man7.org) — 가려지는 내용, 여섯 칸과 `UUID=` 권장, `defaults`, `--verify`, discard. 설치된 util-linux 2.39.3의 `umount(8)` · `blockdev(8)` · `sfdisk(8)` · `fuser(1)`도 읽었다.
- systemd.mount(5) · systemd-fstab-generator(8) · systemd.unit(5)(man7.org) — fstab에서 mount 유닛으로, `local-fs.target`과의 `Requires=` · `Wants=`, `nofail`, `RequiresMountsFor=`. 설치된 systemd 255의 `local-fs.target` · `emergency.service` 유닛 파일(`OnFailure=emergency.target`).
- lvm(8) · pvcreate(8) · vgcreate(8) · lvcreate(8) · lvextend(8) · lvresize(8) · lvconvert(8) · pvmove(8) · lvmthin(7) · dmsetup(8)(lvm2, man7.org) — 세 낱말의 정의, 라벨과 메타데이터의 자리, 첫 PE 1 MiB, `-s`의 두 방식과 20%, `--resizefs`, 체크포인트에서 이어 가는 `pvmove`, thin pool이 가득 찼을 때(60초 큐), 표의 꼴. lvm2 저장소 `lib/config/defaults.h`(main)에서 PE 4096 KB · 자동 확장 임계값 100.
- resize2fs(8) · xfs_growfs(8) · partprobe(8).
- 커널 문서(docs.kernel.org) — admin-guide/devices(major 7 · 8 · 9 · 259), admin-guide/device-mapper의 linear · snapshot · thin-provisioning · dm-crypt · 목록, block의 blk-mq · switching-sched · deadline-iosched · kyber-iosched · bfq-iosched. ABI/stable/sysfs-block은 `v7.0` 태그의 원문.
- 커널 소스(태그 v7.0, `gh api`) — block/partitions/efi.h(`gpt_header` · `gpt_entry` · `EFI_PMBR_OSTYPE_EFI_GPT` · `PARTITION_LINUX_LVM_GUID`) · efi.c(`find_valid_gpt`의 주석 — 첫 헤더가 깨지면 `gpt` 옵션 없이는 사본을 보지 않는다 · `compare_gpts`의 경고 문구) · core.c · include/linux/msdos_partition.h · block/elevator.c(처음 고르는 스케줄러의 주석) · block/Kconfig.iosched · include/uapi/linux/dm-ioctl.h.
- smartctl(8) — smartmontools 저장소의 `src/smartctl.8.in`(`-H`의 뜻 · 속성과 임계값 · `-t` · NVMe의 Critical Warning).

### 돌린 실험과 돌리지 못한 것

리눅스 7.0 · Ubuntu 24.04 · x86-64 · util-linux 2.39.3 · e2fsprogs 1.47.0 · systemd 255, 일반 사용자, sudo 없이.

- `lsblk` · `/proc/partitions` · `/sys/block/<장치>/size` · 파티션의 `start` · `stat`으로 장치 번호와 섹터 수. NVMe의 `queue/scheduler`(`[none] mq-deadline`)와 하드웨어 큐 24개 · `logical_block_size` 512.
- `/proc/self/mountinfo`의 루트와 `/dev/shm` 줄 · `findmnt`의 마운트마다 · 슈퍼블록 옵션 열.
- 64 MiB 이미지 파일에 `sfdisk`로 GPT와 파티션 둘. `xxd`로 LBA 0의 보호용 MBR · LBA 1의 헤더 · 마지막 섹터의 사본 헤더 · 첫 칸. LBA 1을 0으로 덮은 뒤와 마지막 섹터까지 덮은 뒤의 `sfdisk -l`. 128 MiB로 키운 뒤의 경고, `sfdisk -N 2`로 2번 파티션을 끝까지 늘림.
- 1번 파티션의 자리에 `mke2fs -d … -E offset=`으로 ext4. `blkid -p`를 맨 앞과 오프셋에서. `debugfs`로 마운트 없이 파일 읽기.
- 32 MiB 이미지의 ext4를 64 MiB로 키우기 전후와 `resize2fs` 뒤의 `Block count`, 48 MiB로 줄인 뒤의 `e2fsck -fn`.
- 없는 UUID와 없는 마운트 지점을 적은 시험용 fstab에 `findmnt --verify --tab-file`.
- 돌리지 못한 것: `mount` · `umount` · bind · 다시 마운트(root가 필요하고, 일반 사용자의 user namespace 만들기도 이 PC에서 막혀 있다). LVM 명령 전부와 `dmsetup`(LVM이 설치돼 있지 않고 root가 필요). `smartctl`(설치돼 있지 않다). 스케줄러 바꾸기 · `partprobe` · fstab 오류로 비상 셸에 들어가는 부팅 · `fstrim`. 글에는 이것들을 매뉴얼과 커널 문서에서 옮겼다고 적었다.
- 글의 출력에서 호스트의 UUID는 `<UUID>`로 바꾸거나 뺐고, 이미지의 GUID는 앞 여덟 글자만 남겼다. device mapper 표와 10번 질문의 `lsblk` · `df` 출력은 꾸민 것이라고 그 자리에 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 검증 브랜치가 병합된 뒤에 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/os/21-files-and-descriptors/2-summary.md` — "관련 주제·근거"의 후속에: `[44-block-devices-partitions-lvm-mount](../44-block-devices-partitions-lvm-mount/2-summary.md) — 파일 시스템이 올라앉는 장치와 경로에 붙이는 일(mount)`.
- `cs/os/22-file-system-implementation/2-summary.md` — 슈퍼블록을 "마운트할 때 가장 먼저 읽는다"는 줄(52행 부근)이나 선행에: `44 — 파티션 · LVM · mount, 장치를 키운 뒤 파일 시스템 키우기`.
- `cs/os/23-crash-consistency-and-journaling/2-summary.md` — `errors=remount-ro`와 `e2fsck`를 적은 줄(205 · 257행 부근)에: `44 — 마운트 옵션의 두 층과 fstab의 fsck 차례 칸`.
- `cs/os/32-raid/2-summary.md` · `cs/os/33-data-integrity-checksums/2-summary.md` — `smartctl -a`를 적은 줄(각각 201 · 205행 부근)에: `44 — SMART 판정이 뜻하는 것, LVM과 RAID의 다름`.
- `cs/architecture/16-storage-media-workload/2-summary.md` — "Linux blk-mq에서는 스케줄러를 고를 수 있다"(118행 부근)에: `os/44 — 네 스케줄러의 비교와 커널이 처음 고르는 기준`.
- `cs/os/39-boot-and-init-systemd/2-summary.md` — initramfs가 루트를 마운트한다는 줄(50행 부근)과 ESP의 정의(63행 부근)에: `44 — GPT와 파티션, fstab이 실패하면 emergency.target으로 가는 길`.
- `cs/os/28-containers-namespaces-cgroups/2-summary.md` — namespace 표의 Mount 줄(67행 부근)에: `44 — mount가 하는 일과 mountinfo`.
- `cs/os/45-linux-service-management/2-summary.md` — 유닛의 의존을 말하는 자리에: `44 — fstab의 줄이 mount 유닛이 되고 local-fs.target이 필요로 한다`.
- `cs/os/37-os-symptom-index/2-summary.md` — `ENOSPC` · `EROFS` 줄(127 · 128행 부근)이나 표 아래에: `볼륨을 키웠는데 그대로일 때 · 마운트가 안 된 채 쓴 데이터 → 44`.
- `cs/os/31-os-observability-tools/2-summary.md` — `iostat` 줄에: `44 — 장치 이름이 가리키는 층(디스크 · 파티션 · dm)`.

### 확인하지 못한 것

- UEFI 명세의 GPT 장은 사이트가 자동 요청을 막아 열지 못했다. GPT의 구조는 커널 소스(efi.h · efi.c)와 `sfdisk` · `xxd`의 실험으로만 뒷받침된다. "칸 128개 · 128바이트"는 `sfdisk`가 만든 표의 값이고 명세의 최소값으로 적지 않았다.
- LVM 절 전체가 매뉴얼과 커널 문서의 설명이다. `pvmove`가 서비스 중에 되는지, thin pool이 가득 찼을 때의 실제 증상(파일 시스템 쪽에서 보이는 오류)은 돌려 보지 못했다. device mapper 표의 예는 꾸민 것이고 섹터 셈은 손으로 했다.
- lvm2의 기본값(PE 4 MiB · 자동 확장 임계값 100)은 저장소의 main 가지에서 읽었다. 배포판이 싣는 `lvm.conf`의 값은 다를 수 있고 확인하지 않았다.
- fstab의 한 줄이 실패했을 때 비상 셸로 가는 길은 systemd.mount(5)의 의존 설명과 설치된 `local-fs.target` 유닛 파일(`OnFailure=emergency.target`)을 이어 적은 것이다. 실제 부팅으로 보지는 않았다. 장치를 기다리는 시간(기본 시간 제한)은 글에 수치를 적지 않았다.
- "종류 GUID가 쓸 수 있는 것을 가르지 않는다"는 efi.c에 그런 검사가 없다는 것에서 끌어낸 말이다(RAID 종류에 표시를 다는 줄은 있다).
- I/O 스케줄러 표의 "맞는 자리" 열은 문서의 설명과 커널의 기본 선택에서 미뤄 적은 것이고 측정이 아니다. bfq 문서의 1.9 µs · 0.7 µs는 문서가 옛 CPU에서 잰 값이다. kyber가 v7.0에 그대로 있는지는 `block/kyber-iosched.c`가 있는 것으로만 확인했다.
- `mount`가 마운트 지점의 내용을 가린다는 것, bind 마운트의 읽기 전용 다시 마운트, `umount`의 `EBUSY`는 매뉴얼의 설명이다.
- 장애 시나리오의 증상 문구(비상 셸의 화면 · `umount`의 메시지)는 원문 그대로를 확인하지 못해 풀어 적었다.

### 출처 대조 (2026-12-24)

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 130개로 나누어 원문을 새로 받아 대조했다(man7.org의 man-pages 6.20 · util-linux · systemd · lvm2 · e2fsprogs · 커널 `v7.0` 태그의 문서와 소스 · lvm2와 smartmontools 저장소 · OSTEP 차례). 실험은 이미지 만들기부터 다시 돌렸고 GUID와 CRC처럼 돌릴 때마다 달라지는 값 말고는 글과 같았다. 고친 것은 열둘이다. ① `smartctl -H`의 통과를 "속성이 임계값을 넘지 않았다"로 적었는데, 매뉴얼에서 이 판정은 장치가 스스로 돌려주는 값이다(정규화된 값은 임계값 이하일 때 실패라 방향도 헷갈린다). ② 커널이 처음 고르는 스케줄러에 예외 둘(태그를 큐끼리 나눠 쓰는 장치 · 드라이버가 끈 경우)을 더했다. ③ 요청이 언제나 소프트웨어 큐에 모이는 것은 아니다. 스케줄러도 합칠 것도 없으면 곧바로 하드웨어 큐로 간다. ④ systemd는 fstab의 여섯째 칸에서 차례를 버리고 검사 여부로만 읽는다. ⑤ `relatime`의 조건은 "이르거나 같을 때"다. ⑥ major 8은 첫 16대까지다. NVMe는 디스크 자체도 259다. ⑦ GPT 종류 가운데 RAID는 커널이 따로 표시한다. ⑧ 마운트 지점이 없으면 systemd가 만든다. 단계 학습의 7번 바꾼 질문이 이 점에서 틀린 답을 부르기 쉬워 답을 달았다. ⑨ 1번 질문의 "없어도 되는 층"은 답이 둘이라(파티션 없이 디스크를 통째로 쓸 수도 있다) LVM을 짚어 묻게 바꿨다. ⑩ 4번 질문의 minor 설명이 2번의 답을 미리 말해 뺐다. ⑪ 9번 질문의 `sda`를 SATA라고 한 것은 커널 문서에 없어 뺐다. ⑫ 이 기록의 "LVM이 `cs/`에 없다"를 바로잡았고, OSTEP의 장 번호는 차례에서 확인해 `[?]`를 뗐다.

남은 약한 곳: LVM · mount · umount · fstab 오류로 멈추는 부팅은 root가 없어 매뉴얼과 소스로만 보았다. `pvmove`와 `lvextend`가 서비스 중에 된다는 말은 매뉴얼의 동작 순서와 구간 표에서 끌어낸 것이고, 매뉴얼에 "쓰는 중에"라고 적힌 문장은 찾지 못했다. 장애 시나리오의 증상 서술에는 사례의 출처가 없다.
