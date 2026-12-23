# os/39-boot-and-init-systemd — 부팅은 이어달리기다: 펌웨어가 부트로더를, 부트로더가 커널과 initramfs를 올리고, 커널이 PID 1을 직접 만든다 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.\
[01-kernel-and-user-mode](../01-kernel-and-user-mode/2-summary.md)는 "트랩 테이블은 부팅 때 커널이 등록한다"고만 했다. [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md)는 "고아는 init(PID 1)에 입양된다"고만 했다.\
그 커널이 어떻게 메모리에 올라오고 PID 1이 어디서 생기는지는 어느 글도 말하지 않았다. 여기서 전원이 들어온 때부터 PID 1이 서비스를 띄우기 직전까지를 잇는다.\
뒤로는 [05-fork-exec-wait](../05-fork-exec-wait/2-summary.md)로 이어진다. PID 1과 커널 스레드처럼 커널이 직접 만드는 것을 빼면, 프로세스는 다른 프로세스의 fork로 생기고 exec로 프로그램을 바꾼다. PID 1이 된 systemd가 서비스를 어떻게 띄우고 지키는지는 뒤 편(os/45 서비스 관리)의 몫이다.

전원이 들어온 순간 메모리는 비어 있다. 커널은 디스크의 **파일**이다.\
파일을 읽으려면 디스크 드라이버와 파일 시스템 코드가 있어야 하는데, 그 코드는 아직 올라오지 않은 커널 안에 있다.\
부팅은 이 "닭과 달걀"을 세 번 푸는 일이다.

```text
  막히는 것                                       푸는 것
  커널 파일을 읽을 코드가 메모리에 없다                 메인보드 플래시의 펌웨어가 단순한 파일 시스템 하나(FAT)를 읽는다
  루트 디스크의 드라이버가 루트 디스크 안에 있다          필요한 모듈을 담은 작은 루트(initramfs)를 커널과 함께 메모리에 올린다
  첫 프로세스를 fork 해 줄 부모가 없다                 커널이 PID 1을 손으로 만들고 그 안에서 프로그램을 실행한다
```

쉬운 예: 이어달리기다.
- 주자마다 아는 것이 다르다. 첫 주자는 운동장 입구만 알고, 마지막 주자만 결승선을 안다.
- 주자는 **다음 주자를 찾아** 바통을 넘기면 할 일이 끝난다. 바통에는 "어디로 뛰라"는 쪽지가 붙어 있다.
- 한 구간에서 바통이 떨어지면 그 뒤 구간은 시작도 못 한다.

똑같은 구조다.\
펌웨어 → 부트로더 → 커널 → initramfs → PID 1의 다섯 구간이고, 바통은 "메모리에 올린 다음 단계의 코드와 그 인자"다.

실무 예:
- 커널을 올린 뒤 재부팅하자 `ALERT!  UUID=… does not exist.  Dropping to a shell!`에서 멈춘다.
- 듀얼 부팅 서버가 다른 운영체제의 업데이트 뒤로 그 운영체제로만 켜진다.
- 화면에 `Kernel panic - not syncing: Attempted to kill init!`가 찍히고 멈춘다.

## 동작·원리

### 다섯 단계 — 각 단계는 다음 단계를 찾아 올리고 넘긴다

```text
  단계         어디에 들어 있나            다음 단계를 어떻게 찾나                 넘기는 것
  ---------   ----------------------   --------------------------------   ---------------------------
  펌웨어       메인보드의 플래시            NVRAM 변수 BootOrder · Boot####      부트로더(EFI 실행 파일)
  부트로더      ESP(FAT 파티션)의 파일      설정 파일(grub.cfg)                  커널 + initramfs + 명령줄
  커널         /boot 의 vmlinuz 파일       rootfs 의 /init, 없으면 root=        PID 1 (아직 /init)
  initramfs    /boot 의 initrd.img 파일    명령줄의 root=                       진짜 루트 + 진짜 init
  PID 1        진짜 루트의 /sbin/init       default.target 의 의존 관계          서비스들 (뒤 편)
```

- 전원이 들어오면 펌웨어가 최소한의 하드웨어 초기화를 하고 저장 장치의 부트로더에 제어를 넘긴다. 부트로더는 디스크나 네트워크에서 커널을 불러 실행한다(bootup(7)).
- 커널과 initramfs 이미지를 **메모리에 올리는 것은 부트로더나 펌웨어**이고, 그것을 파일 시스템으로 **해석하는 것은 커널**이다(bootup(7)).
- 루트 파일 시스템을 찾아 마운트하면 initramfs는 그 안의 시스템 관리자에게 제어를 넘긴다. 시스템 관리자가 나머지 하드웨어를 살피고 파일 시스템을 마운트하고 서비스를 띄운다(bootup(7)).
- 단계마다 "이해하는 것"이 넓어진다. 펌웨어가 읽는 것은 FAT 파티션이고, 작성 환경의 GRUB은 ext4 루트 파티션에서 자기 설정과 커널을 읽으며(아래 실험), 진짜 루트를 마운트하는 것은 커널이다. 다음 단계의 파일은 앞 단계가 읽을 수 있는 자리에 있어야 한다.

### 펌웨어(UEFI) — NVRAM의 목록을 보고 ESP의 파일 하나를 실행한다

- *UEFI(Unified Extensible Firmware Interface)*: 펌웨어와 운영체제 사이의 약속을 정한 규격이다. 이 글은 2.11판(2024-12)을 읽었다(uefi.org의 규격 목록).
- *부트 매니저*: 펌웨어 안의 정책 엔진이다. 전역 NVRAM 변수가 정한 차례대로 UEFI 드라이버와 응용 프로그램(운영체제 부트로더 포함)을 올린다(UEFI 3장).
  - *NVRAM(non-volatile RAM)*: 전원이 꺼져도 남는 펌웨어의 변수 저장소다. 디스크가 아니라 **메인보드에** 있다.
- 변수 셋이 차례를 정한다(UEFI 3.1 · 3.3).
  - `Boot####`(네 자리 16진수): 부팅 항목 하나다. 화면에 보일 이름, 장치와 그 장치 안의 파일(올릴 UEFI 이미지)을 가리키는 경로, 이미지에 그대로 넘길 옵션이 들어 있다.
  - `BootOrder`: `Boot####` 번호의 차례 목록이다. 앞에서부터 시도하고, 실패하면 다음 항목으로 간다.
  - `BootNext`: **다음 한 번만** 먼저 시도할 항목이다. 부트 매니저는 그 항목에 제어를 넘기기 전에 이 변수를 지운다. 되풀이를 막으려는 것이다.
- `BootOrder`가 없거나, 없는 항목만 가리키거나, 어느 항목도 실행하지 못하면 기본 동작으로 간다(UEFI 3.4.3). 파일 이름이 없는 장치에서는 `\EFI\BOOT\BOOT{기계 종류}.EFI`를 붙여 찾는다. x64면 `BOOTx64.EFI`다(UEFI 3.5.1.1).
- *ESP(EFI System Partition)*: 펌웨어가 읽는 파티션이다. 파일 시스템은 FAT이고 시스템 파티션에는 FAT32를 쓴다(UEFI 13.3).
  - 뿌리에 `EFI` 디렉터리가 있고, 부트로더는 그 아래 **벤더마다의 하위 디렉터리**에 둔다. 벤더는 서로 겹치지 않는 이름을 골라야 한다(UEFI 13.3.1.3). 한 ESP에 운영체제 여럿의 부트로더가 함께 사는 까닭이다.
  - 옛 방식(레거시 BIOS)은 파티션의 첫 섹터에 든 코드를 메모리에 올려 실행했다. UEFI 펌웨어는 파일 시스템 드라이버를 갖고 있어 매체의 코드를 실행하지 않고도 파일을 읽는다(UEFI 13.3.1 · 13.3.1.1).
- 펌웨어가 주는 기능은 둘로 나뉜다(UEFI 7장 · 2.2.2).
  - *부트 서비스*: 장치 접근 · 메모리 할당 같은 기능이다. 부트로더가 이것으로 파일을 읽는다. 운영체제가 `ExitBootServices()`를 부르면 전부 끝난다.
  - *런타임 서비스*: 그 뒤에도 부를 수 있는 기능이다. 변수를 읽고 쓰는 `GetVariable()` · `SetVariable()`이 여기에 든다. 리눅스의 `efibootmgr`는 커널이 내놓는 EFI 변수 접근으로 부팅 항목과 차례를 고친다(efibootmgr(8)).

### 실험: 이 PC의 펌웨어는 무엇을 실행하나

(실험, 리눅스 7.0 · Ubuntu 24.04 · efibootmgr 18 · 일반 사용자, 2026-12-23 — 파티션의 UUID는 가렸다)

```text
$ cat /sys/firmware/efi/fw_platform_size
64
$ efibootmgr
BootCurrent: 0002
Timeout: 0 seconds
BootOrder: 0002,2001,3002,2002,2004
Boot0002* ubuntu	HD(1,GPT,<UUID>,0x800,0x219800)/File(\EFI\ubuntu\shimx64.efi)
Boot2001* EFI USB Device	RC
Boot3002* Internal Hard Disk or Solid State Disk	RC
$ ls /boot/efi/EFI/BOOT /boot/efi/EFI/ubuntu
/boot/efi/EFI/BOOT:
BOOTX64.EFI  fbx64.efi	mmx64.efi

/boot/efi/EFI/ubuntu:
BOOTX64.CSV  grub.cfg  grubx64.efi  mmx64.efi  shimx64.efi
$ cmp /boot/efi/EFI/BOOT/BOOTX64.EFI /boot/efi/EFI/ubuntu/shimx64.efi && echo same
same
$ cat /boot/efi/EFI/ubuntu/grub.cfg
search.fs_uuid <UUID> root 
set prefix=($root)'/boot/grub'
configfile $prefix/grub.cfg
```

- `/sys/firmware/efi`가 있으면 UEFI로 부팅한 것이다. `BootCurrent`가 이번에 쓰인 항목(0002)이다.
- `Boot0002`는 "GPT 디스크의 1번 파티션에 있는 `\EFI\ubuntu\shimx64.efi`"를 가리킨다. 리눅스의 `/boot/efi/EFI/ubuntu/shimx64.efi`가 그 파일이다.
- 기본 경로의 `BOOTX64.EFI`는 같은 shim의 사본이었다. NVRAM의 항목이 사라져도 펌웨어가 기본 경로로 이 파일을 찾는다(장애 3).
- ESP의 `grub.cfg`는 세 줄뿐이다. UUID로 루트 파티션을 찾아 그 안의 `/boot/grub/grub.cfg`를 읽으라는 내용이다. 진짜 메뉴와 커널 파일은 ext4 파티션에 있다.

### Secure Boot — 서명이 맞는 것만 다음 단계가 된다

- *Secure Boot*: 펌웨어가 올릴 이미지의 서명을 확인해, 허가된 것만 실행하는 장치다. 서명과 해시 자체는 [security/06-public-key-and-signatures](../../security/06-public-key-and-signatures/2-summary.md).
- 펌웨어는 두 목록을 변수로 가진다. 허가 목록 `db`와 금지 목록 `dbx`다(EDK II `ImageAuthentication.h`). 이미지의 서명이 허가 목록에 없거나 금지 목록에 있으면 그 이미지는 시작되지 않는다(UEFI 32.4.2 — `AuditMode==0`일 때).
- 목록을 누가 고칠 수 있나는 열쇠 둘이 정한다(UEFI 32.3).
  - *PK(Platform Key)*: 플랫폼의 주인과 펌웨어 사이의 신뢰를 세운다.
  - *KEK(Key Exchange Key)*: 운영체제와 펌웨어 사이의 신뢰를 세운다.
  - PK가 등록되지 않은 동안은 `SetupMode`가 1이고, 그동안 펌웨어는 인증 없이 PK · KEK · 목록을 고치게 둔다. PK가 등록되면 0이 되고 인증을 요구한다.
- 리눅스 배포판은 보통 *shim*을 맨 앞에 둔다. shim은 다른 프로그램을 열어 실행하는 작은 EFI 응용 프로그램이다. 펌웨어의 표준 호출로 올리다가 실패하면(Secure Boot가 켜져 있고 서명이 맞지 않는 경우 등) 자기 안에 든 인증서로 검증한 뒤 실행한다(shim README).
- shim은 둘째 단계 부트로더가 같은 검증을 부를 수 있게 프로토콜을 내놓는다(shim README). GRUB은 Secure Boot가 켜져 있으면 `shim_lock` 검증기를 걸고, 커널을 비롯해 자기가 올리는 것에 서명을 요구한다(GRUB 매뉴얼 19.4).
- 작성 환경은 Secure Boot가 꺼져 있고 PK가 없는 상태였다(`mokutil --sb-state`: `SecureBoot disabled` · `Platform is in Setup Mode`). 켠 상태의 거부는 보지 못했다(돌리지 않음).

### 부트로더 — 커널과 initramfs를 메모리에 올리고 명령줄을 건넨다

```text
  grub.cfg 의 항목 하나 (꼴 — GRUB 매뉴얼 5.4.2)
     linux   /vmlinuz root=/dev/sda1      <- 커널 파일. 줄의 나머지가 그대로 커널 명령줄
     initrd  /initrd                      <- initramfs 파일(들)
     boot                                 <- 명령줄에서 손으로 칠 때만. 메뉴 항목의 끝에서는 저절로 실행된다
```

- GRUB의 `linux` 명령은 커널 이미지를 올리고 **줄의 나머지를 그대로** 커널 명령줄로 넘긴다. `initrd` 명령은 initramfs를 차례로 올리고 `linux` 뒤에만 쓸 수 있다(GRUB 매뉴얼 `linux` · `initrd`).
- `grub.cfg`는 `grub-mkconfig`가 만든다. `/etc/default/grub`의 `GRUB_DEFAULT`(기본 항목) · `GRUB_TIMEOUT`(기다리는 초, 기본 5) · `GRUB_CMDLINE_LINUX`(명령줄에 더할 인자)가 그 입력이다(GRUB 매뉴얼 6.1). 작성 환경은 `GRUB_TIMEOUT=0` · `GRUB_TIMEOUT_STYLE=hidden`이라 메뉴가 보이지 않는다.
- *커널 명령줄*: 부트로더가 커널에 넘기는 한 줄의 문자열이다. 켜진 뒤 `/proc/cmdline`에서 읽는다(proc_cmdline(5)).

| 인자 | 뜻 | 근거 |
|---|---|---|
| `root=` | 루트 파일 시스템이 있는 장치 | kernel-parameters |
| `ro` · `rw` | 루트를 읽기 전용 · 읽고 쓰기로 마운트. `ro`는 파일 시스템 검사가 조용한 상태에서 돌게 하려는 것 | bootparam(7) |
| `init=` | `/sbin/init` 대신 실행할 프로그램 | kernel-parameters |
| `rdinit=` | initramfs의 `/init` 대신 실행할 프로그램 | kernel-parameters |
| `quiet` | 로그 메시지 대부분을 끈다 | kernel-parameters |
| `panic=` | 패닉 뒤의 동작. 양수면 그 초 뒤 재부팅, 0이면 기다린다 | kernel-parameters |
| `systemd.unit=` | systemd가 `default.target` 대신 띄울 유닛 | systemd(1) |

- 커널이 모르는 인자는 대개 PID 1로 넘어간다. `이름=값` 꼴이면 환경 변수가 되고, 나머지는 PID 1의 인자가 된다(bootparam(7)). 작성 환경의 PID 1이 `/sbin/init splash`로 보이는 까닭이다.
  - 예외: 이름에 점(`.`)이 들어 있으면 커널은 쓰이지 않은 모듈 인자로 보고 넘기지 않는다(init/main.c `unknown_bootoption`). `systemd.unit=`이 그런 꼴이다. 이런 인자도 `/proc/cmdline`에는 남는다.
- 부트로더가 꼭 따로 있어야 하는 것은 아니다. 커널 이미지는 EFI 실행 파일(PE/COFF) 행세를 할 수 있어, 펌웨어가 커널을 바로 올릴 수 있다. 이 부분을 *EFI 부트 스텁*이라 한다(커널 문서 efi-stub). 부트 스텁에 커널을 넣고 initramfs와 명령줄까지 PE 섹션으로 함께 묶을 수 있게 한 EFI 실행 파일이 UKI(Unified Kernel Image)다(UAPI 규격 — 이름만 적는다).

### 커널 — 스스로를 세운 뒤 PID 1을 직접 만든다

```text
  start_kernel()            trap_init · mm_core_init · sched_init · init_IRQ … 커널 자신을 세운다 (01번의 트랩 테이블도 이때)
     |
  rest_init()
     |-- kernel_init  스레드를 만든다  -> pid 1
     |-- kthreadd     스레드를 만든다  -> pid 2   (작성 환경에서 PPID 가 2 인 320여 개가 모두 커널 스레드였다)
     `-- 자기는 idle 스레드로 남는다    -> pid 0
            |
  kernel_init (pid 1, 아직 커널 안)
     드라이버 초기화 · initramfs 풀기 · 다 쓴 초기화 코드의 메모리 반납
     run_init_process("/init")          <- execve. pid 1 이 그대로 유저 프로그램이 된다
```

- 커널은 init을 **먼저** 만들어 pid 1을 받게 하고, 그 뒤에 `kthreadd`를 만든다(init/main.c `rest_init`의 주석). 그래서 `ps`에서 두 프로세스의 PPID가 모두 0이다(아래 실험). 번호 0은 부팅을 해 온 커널 자신의 태스크다(kernel/pid.c `init_struct_pid`의 `.nr = 0`).
- PID 1은 fork로 생기지 않는다. 어느 프로세스가 fork(2)를 부른 것이 아니라 커널이 내부 함수 `user_mode_thread()`로 만든다. 복제를 맡는 안쪽 코드(`kernel_clone()`)는 fork(2)와 같다(kernel/fork.c). 커널 안에서 돌던 `kernel_init`이 `kernel_execve()`로 프로그램을 **갈아 끼워** 첫 유저 프로세스가 된다(init/main.c `run_init_process`). exec가 pid를 바꾸지 않는다는 것은 [05번](../05-fork-exec-wait/2-summary.md)과 같다.
- 실행할 프로그램은 차례대로 찾는다(init/main.c `kernel_init`).
  1. rootfs의 `/init`(`rdinit=`으로 바꿀 수 있다). 실행에 성공하면 여기서 끝이다.
  2. 없으면 커널이 `root=`의 장치를 직접 마운트하고, `init=`이 있으면 그것. 실패하면 `Requested init … failed`로 패닉이다. initramfs의 `/init`으로 켜질 때는 그 스크립트가 `init=`을 읽어 진짜 init으로 쓴다(작성 환경의 `init` 스크립트).
  3. 빌드 설정 `CONFIG_DEFAULT_INIT`.
  4. `/sbin/init` → `/etc/init` → `/bin/init` → `/bin/sh`.
  5. 모두 실패하면 `No working init found.`로 패닉이다.

### initramfs — 진짜 루트를 찾아 마운트할 만큼만 든 임시 루트

- *rootfs*: 커널에 늘 있는 메모리 속 파일 시스템(ramfs 또는 tmpfs)이다(커널 문서 ramfs-rootfs-initramfs). ramfs는 페이지 캐시를 그대로 파일 시스템으로 내놓은 것이다(같은 문서) → [14-mmap-and-page-cache](../14-mmap-and-page-cache/2-summary.md).
- *initramfs*: cpio 형식의 묶음이다. 커널이 켜질 때 rootfs에 풀고, 그 안에 `init`이 있으면 PID 1로 실행한다. 이 init이 진짜 루트 장치를 찾아 마운트하는 일까지 맡는다(커널 문서 ramfs-rootfs-initramfs).
  - 흔한 오해: "initrd와 initramfs는 같은 것". 옛 initrd는 **파일 시스템 이미지**라 그 형식의 드라이버가 커널에 들어 있어야 했고 램디스크 블록 장치 위에 올랐다. initramfs는 묶음을 rootfs에 푸는 것이라 블록 장치가 없다(같은 문서). 파일 이름과 부트로더 명령에는 `initrd`라는 옛 이름이 남아 두 가지를 다 가리킨다(bootup(7)).
- 왜 필요한가. 작성 환경의 커널은 NVMe 드라이버가 모듈이다(`CONFIG_BLK_DEV_NVME=m`). 루트 디스크가 NVMe이므로 커널만으로는 루트를 읽지 못한다. 그 모듈 파일은 루트 디스크 안에 있다. initramfs가 그 모듈을 담아 와 이 고리를 끊는다. 암호화 · 볼륨 관리 · 네트워크 루트처럼 "마운트 전에 할 일"이 있을 때도 같다.
- 부트로더가 건넨 바깥 묶음도 같은 길로 풀린다. 커널은 형식을 스스로 알아보고 rootfs에 푼 뒤 `/init`을 실행한다(같은 문서 "External initramfs images"). 묶음은 여럿을 이어 붙일 수 있다. 맨 앞에 압축하지 않은 cpio로 CPU 마이크로코드를 두면 커널이 부팅 초기에 그것을 적용한다(커널 문서 x86 microcode).
- `/init`이 하는 일(작성 환경은 initramfs-tools의 셸 스크립트다 — initramfs-tools(7), 풀어 본 `init`).

```text
  /init (pid 1, 셸 스크립트)
     /sys · /proc · /dev 마운트
     init-top                     udev 를 띄워 /dev 를 채운다
     (모듈 올리기) init-premount
     local-top · local-block      이 뒤에는 루트 장치가 보여야 한다 (기다림의 기본 30초)
     local-premount               루트를 마운트하기 직전
     mountroot                    root= 의 장치를 /root 에 마운트
     local-bottom · init-bottom   udev 를 멈춘다
     exec run-init /root /sbin/init "$@"
            initramfs 의 파일을 지운다 -> /root 를 루트로 옮긴다 -> chroot -> init 을 실행
```

- 마지막 줄이 `exec`인 것이 요점이다. 커널의 `kernel_init` → `/init` → `run-init` → `/sbin/init`이 **모두 같은 pid 1**이다. 프로그램만 세 번 갈아 끼웠다.
- `run-init`은 initramfs의 파일을 지우고, 진짜 루트를 루트 자리로 옮기고, chroot한 뒤 init을 실행한다(klibc `run-init.c`의 머리 주석). util-linux의 `switch_root`도 같은 일을 한다(switch_root(8)). 커널 문서는 `pivot_root`로 바꾸는 길을 권한다(v7.0의 ramfs-rootfs-initramfs).
- initramfs 안에서 systemd를 쓰는 배포판도 있다. 그때 initramfs 안의 기본 타깃은 `initrd.target`이다. 루트를 `/sysroot`에 마운트하고, 맨 마지막에 `initrd-switch-root.service`가 루트를 `/sysroot`로 바꾼다(bootup(7) "Bootup in the initrd"). 돌려 보지 않았다.

### 실험: 부팅 로그의 시간표와 initramfs의 내용물

이번 부팅의 커널 로그(`journalctl -k -b -o short-monotonic --no-hostname`)에서 단계가 바뀌는 줄만 뽑았다. 마지막 두 줄은 커널 로그에 없어 `-k`를 뺀 저널에서 가져왔다.

(실험, 리눅스 7.0 · Ubuntu 24.04 · systemd 255 · `adm` 그룹의 일반 사용자, 2026-12-23 — 줄 발췌 · UUID는 가리고 긴 줄 끝은 `…`로 잘랐다)

```text
[    0.000000] kernel: Command line: BOOT_IMAGE=/boot/vmlinuz-7.0.0-44-generic root=UUID=<UUID> ro quiet splash vt.handoff=7
[    0.000000] kernel: efi: EFI v2.8 by INSYDE Corp.
[    1.445869] kernel: Trying to unpack rootfs image as initramfs...
[    1.527017] kernel: Freeing initrd memory: 79780K
[    1.611228] kernel: Run /init as init process
[    1.611229] kernel:   with arguments:
[    1.611230] kernel:     /init
[    1.611231] kernel:     splash
[    2.077055] kernel: nvme nvme0: pci function 0000:02:00.0
[    2.105771] kernel:  nvme0n1: p1 p2
[    4.022281] kernel: EXT4-fs (nvme0n1p2): mounted filesystem <UUID> ro with ordered data mode. Quota mode: none.
[    4.229773] systemd[1]: systemd 255.4-1ubuntu8.19 running in system mode (…
[    4.386661] systemd[1]: Queued start job for default target graphical.target.
[    6.883055] systemd[1]: Reached target sysinit.target - System Initialization.
[    6.924179] systemd[1]: Reached target basic.target - Basic System.
```

- 1.61초에 커널이 `/init`을 실행했다. NVMe 디스크는 그 **뒤**인 2.08초에 잡혔다. 드라이버가 initramfs에서 올라왔다는 뜻이다.
- 4.02초에 루트가 `ro`로 마운트됐고(명령줄의 `ro`), 4.23초에 같은 pid 1이 systemd가 됐다. 커널이 모르는 `splash`는 `/init`의 인자로 넘어갔다.

(실험, 같은 환경 — `lsinitramfs`는 initramfs-tools 0.142, 푼 것은 `unmkinitramfs`)

```text
$ lsinitramfs /boot/initrd.img-7.0.0-44-generic | wc -l
2059
$ lsinitramfs /boot/initrd.img-7.0.0-44-generic | head -5
.
kernel
kernel/x86
kernel/x86/microcode
kernel/x86/microcode/AuthenticAMD.bin
$ lsinitramfs /boot/initrd.img-7.0.0-44-generic | grep -cE '\.ko(\.zst)?$'
926
$ lsinitramfs /boot/initrd.img-7.0.0-44-generic | grep 'nvme/host/nvme\.ko'
usr/lib/modules/7.0.0-44-generic/kernel/drivers/nvme/host/nvme.ko.zst
$ file main/init
main/init: POSIX shell script, ASCII text executable
$ grep -n 'run-init' main/init | tail -1
386:exec run-init ${drop_caps} "${rootmnt}" "${init}" "$@" <"${rootmnt}/dev/console" >"${rootmnt}/dev/console" 2>&1
$ ps -o pid,ppid,user,cmd -p 1,2
    PID    PPID USER     CMD
      1       0 root     /sbin/init splash
      2       0 root     [kthreadd]
```

- 맨 앞에 마이크로코드 묶음이 있고, 본 묶음에는 모듈 926개와 셸 스크립트 `init`이 들어 있었다. `init`의 386번째 줄이 `exec run-init`이다.
- pid 1과 pid 2의 PPID가 0이다. `/sbin/init`은 작성 환경에서 `../lib/systemd/systemd`로 가는 심볼릭 링크였다.

### PID 1 — 끝나면 안 되는 첫 프로세스, 그리고 넘겨받는 systemd

- PID 1의 두 의무(고아의 입양과 회수 · 핸들러를 건 시그널만 받는다)는 [04번](../04-process-and-lifecycle/2-summary.md) · [05번](../05-fork-exec-wait/2-summary.md) · [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md)에 있다. kill(2)는 까닭을 "시스템이 실수로 내려가지 않게"라고 적는다.
- 여기서 더할 것은 하나다. **호스트의 PID 1이 끝나면 커널이 패닉한다.** 전역 init의 마지막 스레드가 끝나면 커널은 `Attempted to kill init! exitcode=0x%08x`로 곧바로 패닉한다(kernel/exit.c `do_exit`).
  - 컨테이너의 PID 1이 끝나면 그 namespace의 프로세스만 SIGKILL을 받는다(28번). 호스트에는 그 위가 없으므로 시스템 전체가 멈춘다.
  - 그래서 `init=/bin/sh`로 켠 복구 셸에서 `exit`를 치면 패닉이다(해석 — 그 셸이 전역 init이다. 돌려 보지 않았다).
- systemd는 PID 1로 실행되면 init 시스템으로 일한다. 보통 `/sbin/init` 심볼릭 링크로 설치된다(systemd(1)).
- systemd는 `default.target`의 의존 관계에 든 유닛을 전부(의존의 의존까지) 띄운다. `default.target`은 보통 `graphical.target`이나 `multi-user.target`의 별명이다(bootup(7)).
  - *타깃(target)*: 유닛을 묶어 "여기까지 왔다"를 나타내는 이정표다. 유닛 자체의 설명은 뒤 편에 둔다.
  - 부팅은 크게 병렬로 돌아 타깃에 닿는 차례가 매번 같지는 않다. 다만 잘 알려진 타깃 몇이 최소한의 차례를 강제한다(bootup(7)).

```text
  local-fs.target · swap.target · (저수준 서비스: udevd · tmpfiles · sysctl …)
        |
  sysinit.target
        |
  basic.target            <- sockets · timers · paths 타깃이 여기로 모인다
        |
  multi-user.target       <- 서비스들
        |
  graphical.target        (rescue.target · emergency.target 은 옆길)
```

- 명령줄의 `systemd.unit=`으로 이번 부팅의 목표를 바꾼다. `rescue.target`이나 `emergency.service`가 예다(systemd(1)).

## 쓰이는 자료구조·알고리즘

- **차례 목록과 폴백** — `BootOrder`는 16비트 번호의 배열이고, 펌웨어는 앞에서부터 성공할 때까지 시도한다. 커널의 init 후보(`/init` → `init=` → `/sbin/init` → … → `/bin/sh`)도 같은 꼴이다. 뒤 칸에 `/bin/sh` 같은 후보를 두어 고장 난 시스템도 켤 여지를 남긴다(init/main.c의 주석). 그것마저 실패하면 패닉이다.
- **아카이브(cpio)** — initramfs는 "머리(고정 폭 16진수 글자) + 파일 이름 + 내용"을 4바이트 경계에 맞춰 이어 붙인 것이다. 묶음 여럿을 이어 붙여도 되고 묶음마다 압축이 달라도 된다(커널 문서 initramfs buffer format). 색인이 없어 처음부터 차례로 풀어야 하는데, 부팅 때는 어차피 전부 푼다. 작성 환경은 zstd로 압축한다 → [algorithm/34-modern-codecs-lz4-zstd-brotli](../../algorithm/34-modern-codecs-lz4-zstd-brotli/2-summary.md).
- **신뢰 사슬** — 펌웨어가 shim의 서명을, shim이 GRUB의 서명을, GRUB이 커널의 서명을 확인한다. 한 단계가 다음 단계만 검증하는 사슬이라 맨 앞의 열쇠 목록(`db` · `dbx`)이 뿌리가 된다 → [security/06-public-key-and-signatures](../../security/06-public-key-and-signatures/2-summary.md).
- **의존 그래프** — systemd는 유닛의 의존 관계를 따라 `default.target`에서 거슬러 올라가며 띄울 것을 모은다. 차례가 있는 그래프를 푸는 법은 [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md), 위상 정렬은 [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md).
- **파일 시스템의 단계** — 펌웨어는 FAT만 알면 되고, 진짜 루트의 파일 시스템은 커널이 안다. 단순한 것을 앞 단계에 두어 앞 단계의 코드를 작게 한다 → [22-file-system-implementation](../22-file-system-implementation/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 부팅이 멈추면 — 화면의 마지막 줄로 구간을 가른다

| 화면에 보이는 것 | 멈춘 구간 | 먼저 볼 것 |
|---|---|---|
| 펌웨어 설정 화면이나 "부팅 장치 없음" 류 | 펌웨어 | `BootOrder`의 항목이 살아 있나, ESP에 파일이 있나 |
| `grub>` 프롬프트 | 부트로더 | 설정 파일이 없으면 GRUB은 명령줄로 떨어진다(GRUB 매뉴얼 1.4). 거기서 `linux` · `initrd` · `boot`를 손으로 칠 수 있다(5.4.2) |
| `VFS: Unable to mount root fs on …` 패닉 | 커널 | initramfs 없이 커널이 직접 루트를 찾다 실패했다(init/do_mounts.c) |
| `(initramfs)` 프롬프트 · `ALERT! … does not exist` | initramfs | `root=`의 장치가 30초 안에 나타나지 않았다 |
| `No working init found.` 패닉 | 커널 → PID 1 | 루트는 마운트됐는데 init을 실행하지 못했다 |
| systemd의 유닛 줄이 흐르다 멈춤 | PID 1 | 어느 유닛을 기다리나(뒤 편) |

- 커널 문서는 `No working init found.`의 까닭을 실행 차례대로 든다. 루트 마운트 실패, 루트에 init 파일이 없음(`root=`이 다른 파티션을 가리키거나 필요한 드라이버가 없다), 콘솔 장치 문제, init이 기대는 라이브러리가 없음, 아키텍처가 맞지 않는 바이너리다(커널 문서 init).

### 2. 지난 부팅을 읽는다

```bash
cat /proc/cmdline                     # 이번 부팅의 커널 명령줄
journalctl -k -b                      # 이번 부팅의 커널 로그   (-b -1 = 바로 전 부팅)
systemd-analyze time                  # 구간마다 걸린 시간
systemd-analyze critical-chain        # 목표 타깃까지 가장 오래 걸린 사슬
efibootmgr                            # BootCurrent · BootOrder · Boot####
lsinitramfs /boot/initrd.img-$(uname -r) | grep nvme     # initramfs 에 그 모듈이 들었나
```

(실험, 리눅스 7.0 · systemd 255, 2026-12-23)

```text
$ systemd-analyze time
Startup finished in 7.940s (firmware) + 2.186s (loader) + 4.097s (kernel) + 17.199s (userspace) = 31.423s 
graphical.target reached after 17.171s in userspace.
$ systemd-analyze critical-chain          (앞의 설명 줄은 뺐고 위에서 다섯 줄만)
graphical.target @17.171s
`-multi-user.target @17.171s
  `-docker.service @10.098s +3.538s
    `-network-online.target @10.076s
      `-NetworkManager-wait-online.service @4.382s +5.692s
```

- `firmware`와 `loader` 칸은 커널 밖에서 잰 시각이다. systemd는 먼저 ACPI의 FPDT 표에서 읽고, 없으면 부트로더가 EFI 변수(`LoaderTimeInitUSec` · `LoaderTimeExecUSec`)에 적어 준 값을 쓴다(systemd v255 `src/shared/boot-timestamps.c`, Boot Loader Interface). 작성 환경에는 `/sys/firmware/acpi/tables/FPDT`가 있었다.
- 문서의 예에는 `(initrd)` 칸이 따로 있는데 위 출력에는 없다. 작성 환경의 initramfs는 systemd가 아닌 셸 스크립트라, 그 시간이 `kernel` 칸에 들어간 것으로 읽었다(해석 — 로그에서 systemd가 4.23초에 떴고 `kernel` 칸은 4.097초다).
- 이 숫자는 서비스가 **띄워진** 때까지다. 서비스가 초기화를 끝낸 때가 아니다(systemd-analyze(1)).

### 3. 한 번만 다르게 부팅한다

설정 파일을 고치지 않고 이번 한 번만 바꾸는 길이 단계마다 있다.

- **펌웨어**: `efibootmgr -n XXXX`로 `BootNext`를 적는다(efibootmgr(8)). 펌웨어가 넘기기 전에 지우므로 그다음 부팅은 `BootOrder`로 돌아온다. `systemctl reboot --firmware-setup`은 다음 부팅에 펌웨어 설정 화면으로 가게 한다(systemctl(1)). 둘 다 돌리지 않았다(NVRAM을 바꾼다).
- **부트로더**: GRUB 메뉴에서 항목을 편집기로 열어 `linux` 줄을 고치고 `Ctrl-x`로 부팅한다(GRUB 매뉴얼 14.3). 메뉴가 숨겨진 설정이면 타임아웃 동안 `ESC`나 `Shift`로 연다(GRUB 매뉴얼 6.1 `GRUB_TIMEOUT_STYLE`).
- **명령줄에 넣을 것**
  - `systemd.unit=rescue.target` — 파일 시스템은 마운트하되 가장 기본인 것 말고는 서비스를 띄우지 않고 복구 셸을 준다(systemd.special(7)).
  - `break=mount` 류 — initramfs의 정한 자리에서 셸을 띄운다(initramfs-tools(7)).
  - `init=/bin/sh` — systemd 없이 셸 하나만. 이 셸이 PID 1이므로 `exit` 하지 않는다.

### 4. 듀얼 부팅 서버 — 무엇을 함께 쓰고 누가 차례를 정하나

- **ESP 하나를 함께 쓴다.** 운영체제마다 자기 벤더 디렉터리에 부트로더를 둔다. Windows는 `\EFI\Microsoft\Boot`에 부팅 파일을 두고 NVRAM에 Windows Boot Manager 항목을 만든다(Microsoft 문서 BCDBoot).
- **차례는 NVRAM의 `BootOrder` 하나가 정한다.** 어느 운영체제든 런타임 서비스로 이 변수를 고칠 수 있다. 디스크를 그대로 두어도 차례가 바뀔 수 있다는 뜻이다(장애 3).
- **GRUB 메뉴에 다른 운영체제가 저절로 뜨지는 않는다.** `grub-mkconfig`가 `os-prober`로 다른 운영체제를 찾는 기능은 기본으로 꺼져 있다. 조용히 실행해 항목을 만드는 것이 공격 경로가 될 수 있어서다. `GRUB_DISABLE_OS_PROBER=false`로 켠다(GRUB 매뉴얼 6.1).
- **원격에서 건너갔다 오기.** `BootNext`에 다른 운영체제의 항목을 적고 재부팅하면 한 번만 그쪽으로 간다. 그쪽에서 다시 재부팅하면 `BootOrder`의 첫 항목으로 돌아온다(위 3). 다른 쪽에 있는 동안 이쪽의 서비스는 내려가 있다.
- **시계.** 하드웨어 시계(RTC)에는 시간대라는 개념이 없다. hwclock(8)은 UTC로 두는 쪽이 맞다고 적고, timedatectl(1)은 로컬 시각으로 두는 설정을 "완전히 지원되지 않는다"고 적는다. hwclock(8)은 Windows 7부터 레지스트리 값 `RealTimeIsUniversal`로 RTC를 UTC로 둘 수 있다고 적는다. 두 운영체제가 다르게 읽으면 건너갈 때마다 시각이 시간대만큼 어긋난다(해석).
- **함께 보는 NTFS 파티션.** Windows를 완전히 끄지 않으면(최대 절전 · 빠른 시작) 리눅스의 ntfs-3g는 내장 디스크의 그 파티션을 읽기 전용으로만 마운트한다. 빠른 시작은 최대 절전 파일을 읽어 켜는 방식이다(ntfs-3g(8) · Microsoft 문서). `powercfg /h off`가 둘 다 끈다(ntfs-3g(8)).

## 장애 시나리오와 대처

### 1. 커널 업데이트 뒤 initramfs 셸로 떨어진다

- **현상**: 커널 패키지를 올리고 재부팅했더니 로그인 화면이 아니라 `(initramfs)` 프롬프트다.
- **보이는 형태**: `Gave up waiting for root file system device.  Common problems:` 뒤에 `- Boot args (cat /proc/cmdline)` · `- Missing modules (cat /proc/modules; ls /dev)`가 찍히고 `ALERT!  UUID=… does not exist.  Dropping to a shell!`로 끝난다(작성 환경의 initramfs에 든 `scripts/local`).
- **원인** — 셋 가운데 하나인 경우가 많다.
  - 새 initramfs에 루트 디스크의 드라이버 모듈이 빠졌다.
  - `root=`이 가리키는 UUID가 실제 파티션과 다르다(디스크를 바꾸거나 파일 시스템을 다시 만들었다).
  - 장치가 늦게 나타났다. 기다리는 시간의 기본은 30초다(initramfs-tools(7) `roottimeout`).
- **대처**
  - 프롬프트에서 `cat /proc/cmdline`과 `ls /dev`로 `root=`의 값과 실제 장치를 견준다.
  - GRUB 메뉴에서 **앞 판 커널**로 부팅한다. 작성 환경의 `/boot`에는 앞 판의 `vmlinuz` · `initrd.img`가 `.old` 링크와 함께 남아 있었다.
  - 켜진 뒤 `lsinitramfs`로 모듈이 들었는지 보고 `update-initramfs -u`로 다시 만든다(update-initramfs(8), 돌리지 않음 — root가 필요하다).

### 2. PID 1이 없거나 끝나서 커널이 패닉한다

- **현상**: 부팅 끝 무렵이나 복구 작업 도중 화면이 멈춘다.
- **보이는 형태**
  - `Kernel panic - not syncing: No working init found.  Try passing init= option to kernel.`
  - `Kernel panic - not syncing: Attempted to kill init! exitcode=0x…`
- **원인**
  - 앞의 것: 후보를 모두 실행하지 못했다. 루트가 다른 파티션이거나, init이 기대는 라이브러리가 없거나, 아키텍처가 맞지 않는다(커널 문서 init).
  - 뒤의 것: PID 1이 **끝났다**. `init=/bin/sh`로 켠 셸에서 `exit`를 쳤거나, init으로 지정한 스크립트가 끝까지 돌고 반환했다(kernel/exit.c).
- **대처**
  - 앞의 것은 `root=`과 `init=`을 명령줄에서 고쳐 다시 부팅한다(적용 3).
  - 뒤의 것은 PID 1 자리에 끝나지 않는 프로그램을 둔다. 복구 셸은 `exit` 대신 재부팅 명령으로 나온다. 커널 인자 `panic=`에 양수를 주면 패닉 뒤 그 초만큼 기다렸다 재부팅한다(kernel-parameters). 원격 서버가 멈춘 화면에 남지 않게 하는 길이다.

### 3. 듀얼 부팅 서버가 다른 운영체제로만 켜진다

- **현상**: 다른 운영체제에서 업데이트를 한 뒤, 또는 펌웨어를 올린 뒤 리눅스가 켜지지 않는다. 디스크의 파일은 그대로다.
- **보이는 형태**: GRUB을 거치지 않고 다른 운영체제가 곧바로 뜬다. 또는 `efibootmgr`에 리눅스 항목이 없다.
- **원인**: 차례를 정하는 것은 디스크가 아니라 NVRAM의 `BootOrder`다. 다른 운영체제가 자기 항목을 맨 앞에 두었거나(Windows의 BCDBoot는 기본으로 Windows Boot Manager를 첫 자리에 둔다 — Microsoft 문서 BCDBoot), 변수가 지워져 펌웨어가 기본 경로 `\EFI\BOOT\BOOTX64.EFI`로 갔다(UEFI 3.4.3).
- **대처**
  - 펌웨어의 부팅 메뉴에서 리눅스 항목을 골라 한 번 켠 뒤 `efibootmgr -o`로 차례를 되돌린다(efibootmgr(8), 돌리지 않음 — NVRAM을 바꾼다).
  - 항목이 사라졌을 때를 위한 장치가 shim에 있다. 기본 경로로 불린 shim은 같은 디렉터리의 fallback 프로그램을 실행하고, fallback은 `\EFI\` 아래 디렉터리마다 `BOOT${ARCH}.CSV`를 읽어 부팅 항목을 다시 만든다(shim `README.fallback`). 작성 환경의 ESP에 `fbx64.efi`(shim의 빌드 설정에서 fallback의 파일 이름이 `fb` + 아키텍처다)와 `BOOTX64.CSV`가 있었다(위 실험).
  - 원격 서버라면 건너가기 전에 "돌아오는 길"을 먼저 정한다. `BootOrder`를 바꾸지 말고 `BootNext`를 쓴다(적용 4).

### 4. 부팅은 되는데 느리다

- **현상**: 재부팅 뒤 서비스가 응답하기까지 수십 초가 걸린다.
- **보이는 형태**: `systemd-analyze time`의 어느 칸이 크다. 작성 환경은 31초 가운데 firmware가 7.9초, userspace가 17초였다.
- **원인**: 칸마다 다르다. firmware는 하드웨어 초기화, loader는 메뉴의 타임아웃, kernel은 드라이버와 initramfs, userspace는 유닛의 사슬이다.
- **대처**
  - `systemd-analyze critical-chain`으로 사슬을 본다. 작성 환경에서는 네트워크가 올라오기를 기다리는 유닛 하나가 5.7초(`+5.692s`)를 썼고, 그 뒤의 서비스가 그것을 기다렸다(적용 2의 출력).
  - loader 칸은 `GRUB_TIMEOUT`을 본다(기본 5초, GRUB 매뉴얼 6.1).
  - 숫자는 "띄운 때"까지다(systemd-analyze(1)). 서비스가 요청을 받을 수 있게 된 때는 서비스마다 따로 확인한다. 유닛의 차례와 기다림을 고치는 법은 뒤 편에 둔다.

## 핵심 문장

- 부팅은 다섯 구간의 이어달리기다. 각 단계는 다음 단계를 찾아 메모리에 올리고 인자와 함께 넘긴다.
- UEFI 펌웨어의 차례는 디스크가 아니라 NVRAM의 `BootOrder`가 정한다. 펌웨어는 ESP(FAT)의 EFI 실행 파일 하나를 실행한다.
- 부트로더는 커널과 initramfs를 메모리에 올리고 명령줄 한 줄을 건넨다. 그 줄의 `root=` · `init=`이 뒤 단계가 다음을 찾는 실마리다.
- initramfs는 루트 디스크를 읽는 데 필요한 것이 루트 디스크 안에 있다는 고리를 끊는다. 메모리 속 임시 루트의 `/init`이 진짜 루트를 마운트하고 진짜 init을 exec한다.
- PID 1은 fork로 생기지 않는다. 커널이 만든 pid 1이 `/init` → `run-init` → `/sbin/init`으로 프로그램만 갈아 끼운다. 호스트의 PID 1이 끝나면 커널이 패닉한다.
- 멈춘 부팅은 화면의 마지막 줄로 구간을 가른다. `grub>` · `(initramfs)` · `No working init found` · 멈춘 유닛이 각각 다른 구간이다.

## 관련 주제·근거

- 선행
  - [01-kernel-and-user-mode](../01-kernel-and-user-mode/2-summary.md) — 부팅 때 등록하는 트랩 테이블
  - [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md) — init의 고아 입양, subreaper
- 후속 · 연결
  - [05-fork-exec-wait](../05-fork-exec-wait/2-summary.md) — exec는 pid를 바꾸지 않는다, 컨테이너의 PID 1
  - [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md) — namespace의 PID 1이 끝날 때
  - [22-file-system-implementation](../22-file-system-implementation/2-summary.md) · [14-mmap-and-page-cache](../14-mmap-and-page-cache/2-summary.md) · [reliability/14-graceful-shutdown](../../reliability/14-graceful-shutdown/2-summary.md) · [reliability/49-steady-state-fail-fast-and-supervision](../../reliability/49-steady-state-fail-fast-and-supervision/2-summary.md)(PID 1 위에서 도는 종료 신호와 감독)
  - [security/06-public-key-and-signatures](../../security/06-public-key-and-signatures/2-summary.md) — Secure Boot가 쓰는 서명
- UEFI 규격 2.11(2024-12) — uefi.org가 내려받기를 막아(HTTP 403) Wayback Machine의 사본으로 읽었다
  - 3장 Boot Manager — 부트 매니저, `Boot####` · `BootOrder` · `BootNext`, 3.4.3 기본 동작, 3.5.1.1 `\EFI\BOOT\BOOT{기계 종류}.EFI` <https://uefi.org/specs/UEFI/2.11/03_Boot_Manager.html>
  - 13.3 File System Format — ESP의 FAT, 13.3.1.3 벤더 디렉터리, 레거시의 첫 섹터 코드 <https://uefi.org/specs/UEFI/2.11/13_Protocols_Media_Access.html>
  - 7장 Boot Services(`ExitBootServices()`) · 2.2.2 Runtime Services <https://uefi.org/specs/UEFI/2.11/07_Services_Boot_Services.html>
  - 32장 Secure Boot and Driver Signing — PK · KEK · `SetupMode`, 32.5.3 허가 · 금지 목록 <https://uefi.org/specs/UEFI/2.11/32_Secure_Boot_and_Driver_Signing.html>
  - EDK II(참조 구현) `MdePkg/Include/Guid/GlobalVariable.h` · `ImageAuthentication.h` — 변수 이름 `BootOrder` · `BootNext` · `BootCurrent` · `SetupMode` · `SecureBoot` · `db` · `dbx` <https://github.com/tianocore/edk2/tree/master/MdePkg/Include/Guid>
- 리눅스 커널 문서와 소스(v7.0 태그)
  - Ramfs, rootfs and initramfs — rootfs, initramfs와 initrd의 차이, `/init`, 바깥 묶음, 루트 바꾸기 <https://github.com/torvalds/linux/blob/v7.0/Documentation/filesystems/ramfs-rootfs-initramfs.rst>
  - initramfs buffer format — cpio 머리와 이어 붙이기 <https://github.com/torvalds/linux/blob/v7.0/Documentation/driver-api/early-userspace/buffer-format.rst>
  - The kernel's command-line parameters — `root=` · `init=` · `rdinit=` · `quiet` · `panic=` · `rootwait` <https://github.com/torvalds/linux/blob/v7.0/Documentation/admin-guide/kernel-parameters.txt>
  - Explaining the "No working init found." boot hang message <https://github.com/torvalds/linux/blob/v7.0/Documentation/admin-guide/init.rst>
  - The EFI Boot Stub <https://github.com/torvalds/linux/blob/v7.0/Documentation/admin-guide/efi-stub.rst> · x86 microcode의 "Early load microcode" <https://github.com/torvalds/linux/blob/v7.0/Documentation/arch/x86/microcode.rst>
  - init/main.c — `rest_init`(pid 1 먼저, 그 뒤 kthreadd) · `kernel_init`(init 후보의 차례와 두 패닉) · `run_init_process` · `unknown_bootoption`(모르는 인자) <https://github.com/torvalds/linux/blob/v7.0/init/main.c>
  - kernel/exit.c — `Attempted to kill init!` · kernel/panic.c — `Kernel panic - not syncing:` · init/do_mounts.c — `VFS: Unable to mount root fs` · kernel/pid.c — `init_struct_pid` · kernel/fork.c — `user_mode_thread` · `kernel_clone` <https://github.com/torvalds/linux/blob/v7.0/kernel/exit.c>
- man 페이지
  - bootparam(7) — 모르는 인자는 환경 변수나 PID 1의 인자로, `ro` · `rw`, init 후보 <https://man7.org/linux/man-pages/man7/bootparam.7.html>
  - kill(2) NOTES — PID 1에는 핸들러를 건 시그널만 <https://man7.org/linux/man-pages/man2/kill.2.html>
  - switch_root(8) <https://man7.org/linux/man-pages/man8/switch_root.8.html> · proc_cmdline(5) · hwclock(8)(RTC의 UTC와 로컬 시각)
  - initramfs-tools(7) · update-initramfs(8) · lsinitramfs(8) · efibootmgr(8) · ntfs-3g(8)(Ubuntu 24.04에 깔린 판)
  - klibc `usr/kinit/run-init/run-init.c`의 머리 주석 — run-init이 하는 여섯 가지 <https://git.kernel.org/pub/scm/libs/klibc/klibc.git/tree/usr/kinit/run-init/run-init.c>
- systemd 문서(v263)
  - bootup(7) — 부팅의 구성 요소, 타깃의 차례 그림, initrd 안의 systemd <https://www.freedesktop.org/software/systemd/man/latest/bootup.html>
  - systemd(1) — PID 1로서의 systemd, `systemd.unit=` <https://www.freedesktop.org/software/systemd/man/latest/systemd.html>
  - systemd-analyze(1) — `time`이 재는 것 <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html> · systemctl(1) `--firmware-setup` · timedatectl(1) `set-local-rtc`
  - systemd.special(7) — `rescue.target` · `emergency.target` <https://www.freedesktop.org/software/systemd/man/latest/systemd.special.html>
  - The Boot Loader Interface — `LoaderTimeInitUSec` · `LoaderTimeExecUSec` <https://systemd.io/BOOT_LOADER_INTERFACE/> · v255 `src/shared/boot-timestamps.c`(ACPI FPDT가 먼저) <https://github.com/systemd/systemd/blob/v255/src/shared/boot-timestamps.c>
- GNU GRUB 매뉴얼 2.16(2026-10-30) — 1.4 GRUB features(설정 파일이 없으면 명령줄), 5.4.2 GNU/Linux, 6.1 Simple configuration handling(`GRUB_TIMEOUT` · `GRUB_DISABLE_OS_PROBER`), 14.3 Editing a menu entry, 19.4 UEFI secure boot and shim support, `linux` · `initrd` 명령 <https://www.gnu.org/software/grub/manual/grub/grub.html>
- shim — `README.md`(첫 단계 부트로더가 하는 일 · shim lock 프로토콜) · `README.fallback`(기본 경로와 `BOOT.CSV`) · `Make.defaults`(파일 이름) <https://github.com/rhboot/shim>
- UAPI Group — Unified Kernel Image 규격 <https://uapi-group.org/specifications/specs/unified_kernel_image/>
- Microsoft 문서 — BCDBoot Command-Line Options(`\EFI\Microsoft\Boot` · NVRAM의 Windows Boot Manager 항목) <https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/bcdboot-command-line-options-techref-di> · Distinguishing Fast Startup from Wake-from-Hibernation <https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/distinguishing-fast-startup-from-wake-from-hibernation>
- 실험 목록(리눅스 7.0 · Ubuntu 24.04 · UEFI 부팅 · Secure Boot 꺼짐 · 일반 사용자, sudo 없이, 2026-12-23)
  - 펌웨어: `efibootmgr`의 항목과 차례, ESP의 파일, 기본 경로의 파일이 shim과 같은지(`cmp`), `mokutil --sb-state`
  - 커널 로그: 명령줄 · initramfs 풀기 · `/init` 실행 · NVMe 인식 · 루트 마운트 · systemd 시작의 시각(`journalctl -k -b`)
  - initramfs: `lsinitramfs`의 목록과 모듈 수, `unmkinitramfs`로 푼 `init`의 마지막 `exec`, `/boot/config-*`의 `CONFIG_BLK_DEV_NVME=m`
  - PID 1 · 2의 PPID(`ps`), `systemd-analyze time` · `critical-chain`
  - 돌리지 않은 것: NVRAM을 바꾸는 `efibootmgr -n` · `-o`, `update-initramfs`, 명령줄을 바꾼 부팅(`init=/bin/sh` · `break=` · `systemd.unit=`)과 두 패닉, Secure Boot를 켠 상태의 거부, 다른 운영체제와의 듀얼 부팅(작성 환경은 리눅스 하나다), systemd가 든 initramfs
