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
