# os/40-users-permissions-and-capabilities — 커널은 숫자 신원과 비트로 허락하고, root의 힘은 capability로 쪼개며, seccomp와 LSM이 그 앞뒤를 막는다 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.\
[01-kernel-and-user-mode](../01-kernel-and-user-mode/2-summary.md)는 "root여도 유저 모드이고, 커널이 uid·capability를 보고 허락한다"까지만 말했다.\
[21-files-and-descriptors](../21-files-and-descriptors/2-summary.md)는 inode에 "권한"이 들어 있다고만 했다.\
여기서는 그 검사에 쓰이는 장치(사용자 ID · 권한 비트 · setuid · capability · seccomp · LSM)가 각각 무엇인지 정의한다.\
[02-system-calls](../02-system-calls/2-summary.md)와 [34-zero-copy-and-io-uring](../34-zero-copy-and-io-uring/2-summary.md)은 seccomp · `CAP_SYS_ADMIN` 같은 낱말을 정의 없이 쓴다.
뒤로는 [22-file-system-implementation](../22-file-system-implementation/2-summary.md)의 inode, [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md)의 격리로 이어진다. 이 장치들을 조합해 무엇을 막는지는 security 영역의 몫이다.

한 서버에 사람 여럿과 서비스 여럿이 함께 산다.\
커널은 시스템 콜이 올 때마다 "이 프로세스가 이 대상에 이 동작을 해도 되나"에 답해야 한다.\
답하지 못하면 웹 서버의 버그 하나로 다른 사용자의 파일과 암호 파일까지 열린다.

쉬운 예: 아파트다.
- 입주민 카드에는 이름이 아니라 **세대 번호**가 적혀 있다(UID).
- 문마다 "주인 · 같은 동 · 그 밖"이 무엇을 할 수 있는지 적힌 **표**가 붙어 있다(권한 비트).
- 관리소장은 **만능 열쇠**를 가졌다(root). 만능 열쇠 하나를 통째로 빌려주면 위험하니, 전기실 열쇠 · 옥상 열쇠로 **쪼개서** 필요한 것만 준다(capability).
- 경비실에는 "열쇠가 있어도 이 사람은 지하 2층에 못 간다"는 **별도 명부**가 있다(seccomp · LSM).

똑같은 구조다.\
리눅스는 한 번의 시스템 콜을 아래 네 층으로 거른다.

```text
  프로세스: open("/var/log/app.log", O_WRONLY)
       |
  (1) seccomp 필터       이 시스템 콜 번호와 인자를 들여보내나?      막으면 필터가 고른 errno 또는 SIGSYS
       |
  (2) 신원 + 권한 비트     소유자 · 그룹 · 그 밖 가운데 내 칸에 w 가 있나?  없으면 (3)으로
       |
  (3) capability         CAP_DAC_OVERRIDE 가 effective 집합에 있나?   없으면 EACCES
       |
  (4) LSM(AppArmor 등)   정책이 이 프로세스의 이 쓰기를 허용하나?       아니면 거부
       |
     허용 -> fd
```

실무 예:
- 서비스를 root에서 일반 사용자로 바꾸자 80번 포트를 못 연다.
- 컨테이너 안에서 `sudo`가 "no new privileges" 오류로 실패한다.
- 파일 권한은 `rw-r--r--`인데 읽을 수 없다. 위쪽 디렉터리에 `x`가 없다.

## 동작·원리

### 프로세스의 신원 — 숫자 UID와 GID

```text
  /etc/passwd 한 줄   name:password:UID:GID:GECOS:directory:shell          이름 <-> 숫자
  프로세스(커널)      real UID · effective UID · saved set-UID · filesystem UID
                    real GID · effective GID · saved set-GID · filesystem GID · 보조 그룹 목록
```

- 커널은 사용자를 **숫자**로만 안다. 이름과 숫자를 잇는 것은 `/etc/passwd`의 줄이고, 필드는 `name:password:UID:GID:GECOS:directory:shell` 일곱 개다. root는 UID 0이다(passwd(5)).
- 프로세스는 사용자 ID를 네 가지 가진다(credentials(7)).
  - *real UID*: 프로세스의 주인이다.
  - *effective UID*: 커널이 권한을 정할 때 쓰는 신원이다.
  - *saved set-user-ID*: set-user-ID 프로그램이 실행될 때의 effective UID 사본이다. 프로그램은 effective UID를 real과 saved 사이에서 오가며 특권을 내려놓았다가 되찾는다.
  - *filesystem UID*: 리눅스가 파일 권한 검사에 쓰는 ID다. effective UID가 바뀌면 커널이 같은 값으로 따라 바꾸므로 보통 둘은 같다.
- 그룹도 같은 네 가지가 있고, 여기에 **보조 그룹**(supplementary group) 목록이 붙는다. 리눅스 2.6.4부터 보조 그룹은 65536개까지다(credentials(7)).
- `fork`한 자식은 부모의 ID를 물려받는다. `execve`는 real ID와 보조 그룹을 그대로 두고, effective와 saved는 바꿀 수 있다(credentials(7)). 바꾸는 경우가 아래의 setuid다.
- `/proc/<pid>/status`의 `Uid:` 줄은 real · effective · saved · filesystem 차례다(proc_pid_status(5)).

### 권한 비트 — 세 칸 가운데 한 칸만 본다

```text
  mode = 12비트(8진수 네 자리)
     4000 setuid   2000 setgid   1000 sticky
     0400 r  0200 w  0100 x    소유자(u)
     0040 r  0020 w  0010 x    그룹(g)
     0004 r  0002 w  0001 x    그 밖(o)

  고르는 차례 (한 칸이 걸리면 뒤 칸은 보지 않는다)
     프로세스의 UID == 파일 소유자?        -> 소유자 칸
     아니면, GID 나 보조 그룹 == 파일 그룹?  -> 그룹 칸
     아니면                               -> 그 밖 칸
```

- 비트 값은 inode(7)의 표 그대로다. `S_ISUID` 04000, `S_ISGID` 02000, `S_ISVTX` 01000, 그 아래 9비트가 rwx 세 묶음이다.
- 커널은 세 묶음 가운데 **하나만** 쓴다. 소유자면 첫 묶음, 그룹이 맞으면 둘째, 둘 다 아니면 셋째다(path_resolution(7) "Permissions").
  - 그래서 소유자 칸이 비어 있으면 그 밖 칸이 `rwx`여도 소유자는 거부된다. 커널 코드도 소유자가 맞으면 그 자리에서 결과를 돌려준다(fs/namei.c `acl_permission_check`).
  - 흔한 오해: "세 칸 가운데 하나라도 허용이면 된다". 아래 실험 A가 반례다.
- 같은 비트가 파일과 디렉터리에서 뜻이 다르다. 디렉터리의 `x`를 search 권한이라 부르는 것은 path_resolution(7)이고, 이름을 만들고 지우고 바꿀 때 디렉터리의 쓰기 권한이 걸린다는 것은 open(2) · unlink(2) · rename(2)의 `EACCES` 설명이다. `r`이 이름 목록에 걸리는 것은 아래 실험 C로 보였다.

| 비트 | 보통 파일 | 디렉터리 |
|---|---|---|
| `r` | 내용을 읽는다 | 이름 목록을 읽는다 |
| `w` | 내용을 고친다 | 이름을 만들고 지우고 바꾼다 |
| `x` | 실행한다 | 그 아래 이름으로 들어간다(search) |

- 경로를 풀 때 커널은 거쳐 가는 디렉터리마다 search 권한을 본다. 없으면 `EACCES`다(path_resolution(7)).
- 파일을 지우는 것은 디렉터리에서 이름을 지우는 일이다(21번의 unlink). 그래서 파일의 `w`가 아니라 디렉터리의 **쓰기 비트**가 정한다(unlink(2)).
- sticky 비트가 붙은 디렉터리에서는 파일의 소유자 · 디렉터리의 소유자 · 특권 프로세스만 그 파일을 지우거나 이름을 바꾼다(inode(7)). 작성 환경의 `/tmp`가 `drwxrwxrwt`(1777)다. setgid 비트가 붙은 디렉터리에서는 새 파일이 만든 프로세스의 그룹이 아니라 **디렉터리의 그룹**을 물려받는다(inode(7)).

### 실험: 권한 비트와 umask

(실험, 리눅스 7.0 · Ubuntu 24.04 · coreutils 9.4 · 일반 사용자 uid 1000, 2026-12-23 — 종료 코드 줄은 뺐다)

```text
== A. 소유자 칸이 먼저 걸리면 뒤 칸을 보지 않는다
----rwxrwx 77
cat: f: Permission denied
== B. umask
umask 022 -> file 644, dir 755
umask 077 -> file 600, dir 700
umask 027 -> file 640, dir 750
== C. 디렉터리의 r 과 x
[dir 400]
known
cat: d/known: Permission denied
[dir 100]
ls: cannot open directory 'd': Permission denied
secret
== C2. 지우기는 디렉터리의 w
rm (file 444, dir 755) exit=0
rm: cannot remove 'g/rw': Permission denied
rm (file 666, dir 500) exit=1
```

- A: 내가 소유자인 파일을 `chmod 077`로 바꿨다. 그 밖 칸이 `rwx`인데도 소유자인 나는 읽지 못했다.
- C: 디렉터리가 400(`r`만)이면 `ls`로 이름은 보이지만 그 아래 파일을 열지 못했다. 100(`x`만)이면 `ls`는 실패하고 이름을 아는 파일은 열렸다.
- C2: 읽기 전용(444) 파일은 지워졌고, 쓰기 가능한(666) 파일은 디렉터리가 500이라 지워지지 않았다.

### umask — 새 파일에서 끄는 비트

- *umask*: 프로세스마다 하나 있는 "파일 생성 마스크"다. 파일을 만드는 시스템 콜이 넘긴 mode에서 umask에 켜진 비트를 끈다(umask(2)).
- 계산은 `mode & ~umask`다. 프로그램이 0666으로 만들고 umask가 022면 `0666 & ~022 = 0644`다(umask(2)). 실험 B의 세 줄이 이 계산이다. 흔한 기본값은 022이고(umask(2)) 작성 환경의 셸은 0002였다.
- umask는 `fork`로 자식에게 물려지고 `execve`로 바뀌지 않는다(umask(2)). 그래서 서비스를 띄운 쪽의 umask가 서비스가 만드는 파일의 권한을 정한다. 부모 디렉터리에 기본 ACL이 있으면 umask는 무시되고 그 ACL을 물려받는다(umask(2)).

### setuid — 실행하는 동안 파일 주인의 신원으로

```text
  일반 사용자(uid 1000)가 passwd 를 실행한다
     /usr/bin/passwd   -rwsr-xr-x root:root   (s = setuid 비트)
     /etc/shadow       -rw-r----- root:shadow (일반 사용자는 읽지도 못한다)

  execve("/usr/bin/passwd")
     real UID      1000  (그대로)
     effective UID 1000 -> 0   (파일 소유자로)
     saved set-UID       -> 0   (effective 의 사본)
```

- 프로그램 파일에 set-user-ID 비트가 있으면 `execve` 때 effective UID가 **파일 소유자**로 바뀐다. set-group-ID 비트는 effective GID를 파일의 그룹으로 바꾼다(execve(2)).
- 암호를 바꾸는 `passwd`가 예다. 사용자는 `/etc/shadow`를 못 열지만 `passwd`는 실행되는 동안 root로 그 파일을 고친다.
- 커널이 이 비트를 **무시하는** 경우가 있다(execve(2)).
  - 호출한 스레드에 `no_new_privs`가 켜져 있다.
  - 파일이 `nosuid`로 마운트된 파일 시스템에 있다.
  - 호출한 프로세스가 ptrace로 추적되고 있다.
  - 스크립트(`#!` 파일)의 이 비트도 리눅스는 무시한다(execve(2)).
- real과 effective ID가 다르면 동적 링커는 보안 실행 모드로 들어가 `LD_LIBRARY_PATH` · `LD_PRELOAD` 같은 환경 변수를 지운다(ld.so(8)). 사용자가 root로 도는 프로그램에 자기 라이브러리를 끼워 넣지 못하게 하려는 것이다([29-linking-and-loading](../29-linking-and-loading/2-summary.md)).
- `sudo`도 이 장치 위에 있다. `sudo` 바이너리는 root 소유에 set-user-ID 비트가 있어야 하고, 호출자의 **real** UID로 누구인지 판단해 보안 정책(sudoers)이 허락한 명령을 다른 사용자로 실행한다(sudo 매뉴얼). 인증은 터미널마다 5분 동안 기억된다(sudoers 정책의 기본값, sudo 매뉴얼).

### capability — root의 힘을 조각으로 나눈다

전통 유닉스는 프로세스를 둘로만 나눴다. effective UID가 0이면 커널의 권한 검사를 전부 건너뛰고, 아니면 전부 받는다(capabilities(7)).\
이러면 80번 포트 하나를 열려는 서비스가 디스크 포맷까지 할 수 있는 힘을 얻는다.

- *capability*: superuser의 특권을 따로 켜고 끌 수 있는 단위로 나눈 것이다. 리눅스 2.2부터 있고 **스레드마다** 가진다(capabilities(7)).
  - 흔한 오해: [security/15-access-control-models](../../security/15-access-control-models/2-summary.md)의 capability(주체가 들고 다니는 "이 객체에 이 권한" 표)와 같은 것. 리눅스의 capability는 객체를 가리키지 않는다. "특권 동작의 종류"다.
- 리눅스 7.0에는 41개가 있다. 마지막 번호가 40(`CAP_CHECKPOINT_RESTORE`)이다(include/uapi/linux/capability.h `CAP_LAST_CAP`). 작성 환경의 `/proc/sys/kernel/cap_last_cap`도 40이었다.

자주 만나는 capability(capabilities(7)):

| 이름 | 허락하는 것 |
|---|---|
| `CAP_DAC_OVERRIDE` | 파일의 읽기 · 쓰기 · 실행 권한 검사를 건너뛴다 |
| `CAP_CHOWN` | 파일의 UID · GID를 마음대로 바꾼다 |
| `CAP_KILL` | 시그널을 보낼 때의 권한 검사를 건너뛴다 |
| `CAP_SETUID` | 프로세스의 UID를 마음대로 바꾼다 |
| `CAP_NET_BIND_SERVICE` | 1024 미만 포트에 bind한다 |
| `CAP_NET_RAW` | RAW · PACKET 소켓을 쓴다 |
| `CAP_SYS_ADMIN` | mount · sethostname 등 넓은 관리 동작 |

- `CAP_SYS_ADMIN`은 너무 많은 검사에 쓰여 man 페이지가 "the new root"라고 부른다. 새 기능에 이것을 고르지 말라고 커널 개발자에게 적어 둔다(capabilities(7) "Notes to kernel developers").
- root(파일 시스템 UID 0)가 파일 권한 비트를 건너뛰는 것도 이제는 `CAP_DAC_OVERRIDE` 때문이다. 단 실행은 세 실행 비트 가운데 하나는 켜져 있어야 허용된다(path_resolution(7)).

스레드는 capability 집합을 다섯 개 가진다(capabilities(7)).

| 집합 | 뜻 |
|---|---|
| permitted | effective가 될 수 있는 한계다. 여기서 뺀 것은 특권 프로그램을 `execve`하지 않는 한 되찾지 못한다 |
| effective | 커널이 권한 검사에 **실제로 쓰는** 집합이다 |
| inheritable | `execve`를 건너 보존되는 집합이다 |
| bounding | `execve` 때 파일에서 얻을 수 있는 것의 상한이다. inheritable 집합에 이미 있는 것은 가리지 않는다 |
| ambient | 특권 없는 프로그램을 `execve`해도 유지되는 집합이다(리눅스 4.3부터) |

`execve` 때 커널은 아래 식으로 새 집합을 계산한다(capabilities(7), P = 실행 전 스레드, P' = 실행 뒤, F = 파일).

```text
P'(ambient)     = (file is privileged) ? 0 : P(ambient)
P'(permitted)   = (P(inheritable) & F(inheritable)) |
                  (F(permitted) & P(bounding)) | P'(ambient)
P'(effective)   = F(effective) ? P'(permitted) : P'(ambient)
```

- **파일 capability**: 실행 파일의 확장 속성 `security.capability`에 저장하고 `setcap(8)`으로 붙인다. 리눅스 2.6.24부터다(capabilities(7)). 작성 환경의 `/usr/bin/ping`은 setuid 비트 없이 `cap_net_raw=ep`만 가졌다.
- **real이나 effective UID가 0인 프로세스가 실행하면** 커널은 파일의 inheritable · permitted를 전부 켜진 것으로 친다. 전통의 "root는 다 된다"를 흉내 내려는 특별 대접이다(capabilities(7) "Capabilities and execution of programs by root"). real과 effective가 둘 다 0이면 식은 `P'(permitted) = P(inheritable) | P(bounding)`으로 줄어든다. root는 bounding 집합이 가린 것을 뺀 전부를 얻는다(같은 절).
- **UID가 0이 아닌 프로세스**가 파일 capability 없는 보통 프로그램을 실행하면 F의 세 값이 모두 비어 있으므로 위 식에서 permitted와 effective에는 ambient에 넣어 둔 것만 남는다(해석 — capabilities(7)의 식에 대입).
- real · effective · saved UID 가운데 0이 있다가 **셋 다 0이 아니게** 되면 permitted · effective · ambient가 모두 비워진다(capabilities(7)). root로 시작해 `setuid()`로 내려온 서비스가 capability를 잃는 까닭이다.

### no_new_privs — execve로는 특권이 늘지 않게 잠근다

- *no_new_privs*: 켜면 `execve`가 "실행하지 않았다면 할 수 없었을 일"을 허락하지 않겠다고 약속하는 비트다. 리눅스 3.5부터 있다(커널 문서 no_new_privs).
- 켜진 뒤에는 set-user-ID · set-group-ID 비트가 UID · GID를 바꾸지 않고, 파일 capability가 permitted에 더해지지 않는다(커널 문서 no_new_privs).
- 어느 태스크든 켤 수 있다. `fork` · `clone` · `execve`로 물려지고 **끌 수 없다**(커널 문서 no_new_privs).
- `execve`를 거치지 않는 변화는 막지 않는다. 알맞은 특권이 있는 태스크는 여전히 `setuid(2)`를 부를 수 있다(커널 문서 no_new_privs). `/proc/<pid>/status`의 `NoNewPrivs:` 줄로 본다(리눅스 4.10부터, proc_pid_status(5)).

### 실험: setuid와 no_new_privs

`passwd`를 띄워 암호를 묻는 자리에서 멈춰 있는 동안 `/proc/<pid>/status`를 읽고, 암호를 넣지 않은 채 끝냈다.

(실험, 리눅스 7.0 · Ubuntu 24.04 · sudo 1.9.15p5 · 일반 사용자 uid 1000 · 메시지는 `LC_ALL=C`, 2026-12-23)

```text
$ passwd                                 (멈춰 있는 동안의 /proc/<pid>/status, 줄 발췌)
Uid: 1000 0 0 0
CapPrm: 000001ffffffffff
CapEff: 000001ffffffffff
NoNewPrivs: 0
$ setpriv --no-new-privs passwd          (같은 방법)
Uid: 1000 1000 1000 1000
CapPrm: 0000000000000000
CapEff: 0000000000000000
NoNewPrivs: 1
$ setpriv --no-new-privs sudo -n true
sudo: The "no new privileges" flag is set, which prevents sudo from running as root.
sudo: If sudo is running in a container, you may need to adjust the container configuration to disable the flag.
$ setpriv --no-new-privs ping -c1 -W1 localhost
ping: socktype: SOCK_RAW
ping: socket: Operation not permitted
ping: => missing cap_net_raw+p capability or setuid?
```

- 첫째: real은 1000 그대로이고 effective · saved · filesystem이 0이 됐다. effective가 0이 되자 capability 41개(`1ffffffffff` = 비트 0~40)가 전부 켜졌다.
- 둘째: 같은 파일인데 UID가 바뀌지 않았고 capability도 0이다.
- `ping`은 파일 capability(`cap_net_raw=ep`)를 못 받아 RAW 소켓을 열지 못했다. 잠그지 않고 돌리면 성공했다.

### seccomp — 시스템 콜 자체를 거른다

- *seccomp 필터*: 프로세스가 자기에게 들어오는 시스템 콜에 거는 필터다. BPF 프로그램으로 쓰고, 필터가 보는 것은 **시스템 콜 번호와 인자**다(커널 문서 seccomp_filter). BPF는 [network/50-network-diagnostics](../../network/50-network-diagnostics/2-summary.md)에서 패킷 필터로 나온 그것이다.
- 목적은 프로세스에 드러나는 커널 표면을 줄이는 것이다(커널 문서 seccomp_filter). 위의 세 장치가 "이 신원이 해도 되나"를 묻는다면 seccomp는 신원과 무관하게 "이 호출이 들어와도 되나"를 묻는다.
- 필터는 포인터를 따라가지 못한다. 인자 값만 본다(커널 문서 seccomp_filter). 그래서 "어느 경로를 여는가"처럼 포인터 뒤의 문자열로는 거르지 못한다.
- 필터가 돌려주는 값이 처분을 정한다. 우선순위 차례로 `SECCOMP_RET_KILL_PROCESS` · `KILL_THREAD` · `TRAP` · `ERRNO` · `USER_NOTIF` · `TRACE` · `LOG` · `ALLOW`다(커널 문서 seccomp_filter).
- 필터를 걸려면 `CAP_SYS_ADMIN`이 있거나 `no_new_privs`를 먼저 켜야 한다. 아니면 `EACCES`다(seccomp(2)). 특권 없는 프로세스가 악의적인 필터를 건 뒤 setuid 프로그램을 실행해 그 프로그램을 속이는 일을 막는다.
- 필터는 `fork` · `clone`한 자식에게 물려지고 `execve` 뒤에도 남는다(seccomp(2)). `/proc/<pid>/status`의 `Seccomp:` 줄은 0(없음) · 1(strict) · 2(filter)다(proc_pid_status(5)).

### 실험: mkdir만 막는 seccomp 필터

```c
/* 발췌 — x86-64. deny 는 SECCOMP_RET_ERRNO|EPERM 또는 SECCOMP_RET_KILL_PROCESS */
struct sock_filter prog[] = {
    BPF_STMT(BPF_LD | BPF_W | BPF_ABS, offsetof(struct seccomp_data, arch)),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, AUDIT_ARCH_X86_64, 1, 0),
    BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),
    BPF_STMT(BPF_LD | BPF_W | BPF_ABS, offsetof(struct seccomp_data, nr)),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_mkdir, 1, 0),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_mkdirat, 0, 1),
    BPF_STMT(BPF_RET | BPF_K, deny),
    BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ALLOW),
};
struct sock_fprog fprog = { .len = sizeof prog / sizeof prog[0], .filter = prog };
prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
syscall(SYS_seccomp, SECCOMP_SET_MODE_FILTER, 0, &fprog);
```

(실험, 리눅스 7.0 · gcc 13.3 · x86-64 · 일반 사용자 · 메시지는 `LC_ALL=C`, 2026-12-23 — 셸이 찍은 줄에서 줄 번호 · pid · 명령 이름은 뺐다)

```text
$ ./seccomp_demo errno                   (deny = SECCOMP_RET_ERRNO|EPERM, 줄 발췌)
  [before] Seccomp:	0
  [after ] Seccomp:	2
  getpid() -> ok (allowed)
  mkdir() = -1, errno=1 (Operation not permitted)
$ ./seccomp_demo kill                    (deny = SECCOMP_RET_KILL_PROCESS)
Bad system call         (core dumped)
  exit=159
$ ./seccomp_demo nonnp                   (prctl 없이 필터 설치)
  seccomp(): errno=13 (Permission denied)
$ ./seccomp_demo exec                    (필터를 건 뒤 execlp("mkdir", ...))
mkdir: cannot create directory 'seccomp-demo-dir': Operation not permitted
```

- `errno`: 권한 비트로는 만들 수 있는 자리인데 `EPERM`이 났다. 거부한 층이 다르다. 막지 않은 `getpid()`는 그대로 됐다.
- `kill`: `mkdir()`를 부르는 순간 죽었다. 159 = 128 + SIGSYS(31)다.
- `nonnp`: `no_new_privs` 없이는 필터를 걸 수 없었다(`EACCES`). `exec`: 필터는 `execve`로 갈아 끼운 새 프로그램에도 남았다.

### LSM — 비트를 통과한 뒤 정책이 한 번 더 본다

- *LSM(Linux Security Module)*: 커널의 요소요소에 보안 검사를 끼워 넣는 훅의 틀이다(커널 문서 LSM). 2003년 12월에 본 커널에 들어왔다(커널 문서 "Linux Security Modules: General Security Hooks for Linux").
- 주로 쓰는 쪽은 강제 접근 제어(MAC) 확장이다. SELinux · Smack · Tomoyo · AppArmor가 예다(커널 문서 LSM).
  - *임의 접근 제어(DAC)*: 접근을 줄지 말지를 **소유자**가 정한다. 권한 비트가 이것이다(OSTEP 55.5).
  - *강제 접근 제어(MAC)*: 접근 결정의 일부를 **관리 주체**가 정하고, 소유자는 그것을 뒤집지 못한다(OSTEP 55.5). 모델의 비교는 [security/15](../../security/15-access-control-models/2-summary.md).
- capability 모듈은 빠지지 않고 들어가고, 그 뒤에 작은 모듈 여럿과 큰 모듈 하나까지 붙는다. 켜진 목록은 `/sys/kernel/security/lsm`에 쉼표로 나온다(커널 문서 LSM). 작성 환경: `lockdown,capability,landlock,yama,apparmor,bpf,ima,evm`.
- 파일 접근에서는 권한 비트와 capability 검사가 통과한 **뒤에** LSM 훅이 불린다. `inode_permission()`이 `do_inode_permission()`을 먼저 부르고 끝에서 `security_inode_permission()`을 부른다(fs/namei.c, v7.0). 그래서 이 경로에서 LSM은 비트가 거부한 것을 되살리지 못하고, 허용된 것을 더 막을 뿐이다. `CAP_DAC_OVERRIDE`로 비트를 건너뛴 root의 접근도 이 훅을 거친다.

## 쓰이는 자료구조·알고리즘

- **비트마스크** — mode는 12비트, capability 집합은 64비트 마스크다. 검사는 `요청 & ~허용`이 0인지 보는 AND 한 번이다. umask도 `mode & ~umask`다 → [data-structure/18-bitset](../../data-structure/18-bitset/2-summary.md).
- **집합 연산** — `execve`의 capability 계산은 교집합(`&`)과 합집합(`|`) 몇 번이다. bounding은 "얻을 수 있는 것"에 거는 교집합이라 상한 노릇을 한다.
- **첫 일치 규칙** — 소유자 → 그룹 → 그 밖 차례로 보다가 처음 맞은 칸에서 멈춘다. 방화벽 규칙의 첫 일치와 같은 꼴이다 → [network/48-firewalls-and-network-policy](../../network/48-firewalls-and-network-policy/2-summary.md).
- **권한 행렬의 압축** — 주체 × 객체의 표를 파일마다 "소유자 · 그룹 · 그 밖" 세 칸으로 줄인 것이 권한 비트다. 줄인 대가로 "이 두 사람에게만" 같은 표현을 못 한다(그래서 ACL이 따로 있다) → [security/15-access-control-models](../../security/15-access-control-models/2-summary.md).
- **작은 가상 기계의 필터 프로그램** — seccomp 필터는 명령어 배열이고, 시스템 콜마다 처음부터 돌아 값 하나를 돌려준다. 위 실험의 배열 8칸이 프로그램 전체다.

## 적용 — 풀어나가는 법

### 1. Permission denied를 만나면 — 누구로, 어느 칸에서, 어느 층에서

```bash
id                                        # 나의 uid · gid · 보조 그룹
grep -E '^(Uid|Gid|Groups|Cap|NoNewPrivs|Seccomp)' /proc/<pid>/status   # 그 프로세스의 신원과 잠금
namei -l /var/app/data/file               # 경로의 디렉터리마다 권한 · 소유자
getcap /usr/bin/ping                      # 파일 capability
findmnt -no OPTIONS -T /var/app/bin       # nosuid 로 마운트됐나
cat /sys/kernel/security/lsm              # 켜진 LSM
cat /proc/<pid>/attr/current              # LSM 이 그 프로세스에 붙인 이름(AppArmor 면 프로필 이름과 방식)
```

- 셸에서 되는데 서비스에서 안 되면 **서비스 프로세스의** 신원을 본다. 내 셸의 `id`가 아니다.
- `namei -l`은 경로를 마디마다 풀어 보여 준다. 중간 디렉터리에 `x`가 없으면 그 마디에서 멈춘다(작성 환경에서 `drw-------` 디렉터리 아래 파일에 `Permission denied`가 찍혔다).
- errno가 층을 좁혀 준다. 아래는 일반 사용자로 일곱 가지를 불러 본 결과다.

(실험, 리눅스 7.0 · Python 3.12 · 일반 사용자 uid 1000, 2026-12-23)

```text
open /etc/shadow       EACCES (Permission denied)
bind localhost:80      EACCES (Permission denied)
bind localhost:8080    OK
chown f -> uid 0       EPERM (Operation not permitted)
chmod /etc/passwd      EPERM (Operation not permitted)
kill(1, SIGTERM)       EPERM (Operation not permitted)
setuid(0)              EPERM (Operation not permitted)
```

- 권한 비트에 막힌 파일 열기는 `EACCES`였다. 소유자가 아닌 파일의 `chmod`, 남에게 주는 `chown`, 남의 프로세스에 보내는 시그널, `setuid(0)`은 `EPERM`이었다. 각각 `CAP_FOWNER` · `CAP_CHOWN` · `CAP_KILL` · `CAP_SETUID`가 없어서다(chmod(2) · chown(2) · kill(2) · setuid(2)).
- 다만 errno만으로 층을 단정하지 않는다. seccomp 필터는 errno를 마음대로 고를 수 있다(위 실험은 `EPERM`을 골랐다).
- root인데 특정 시스템 콜만 `EPERM`이거나 프로세스가 exit 159로 죽으면 seccomp를 본다. `Seccomp:` 줄이 2인지 확인하고 `strace`로 실패한 호출을 찾는다([02-system-calls](../02-system-calls/2-summary.md), 증상별 색인은 [37-os-symptom-index](../37-os-symptom-index/2-summary.md)). capability를 더 주어도 풀리지 않는다.

### 2. 1024 미만 포트를 root 없이 연다

1024 미만 포트의 bind는 `CAP_NET_BIND_SERVICE`가 있는 프로세스만 할 수 있다(ip(7)).

일반 사용자로 Java의 `new ServerSocket().bind(new InetSocketAddress("localhost", 80))`과 Node의 `net.createServer().listen(80, "localhost")`를 부르면 이렇게 실패한다(Node는 오류 객체의 `code` · `syscall` · `port`를 찍었다).

(실험, JDK 21.0.5 temurin · Node 18.19.1 · 메시지는 `LC_ALL=C`, 2026-12-23)

```text
Exception in thread "main" java.net.BindException: Permission denied
code=EACCES syscall=listen port=80
```

길은 셋이고 맞바꿈이 다르다.

- **서비스 관리자가 capability 하나만 준다.** systemd는 `AmbientCapabilities=`로 "특권 없는 사용자로 돌리되 capability 몇 개는 주는" 설정을 둔다(systemd.exec(5)). 유닛의 `[Service]`에 `User=app`과 `AmbientCapabilities=CAP_NET_BIND_SERVICE`를 적는 꼴이다(돌려 보지 않았다 — root가 필요하다).
- **실행 파일에 capability를 붙인다.** `setcap`으로 붙인다(setcap(8), 돌리지 않음 — root가 필요하다). 파일에 붙은 것이라 그 파일을 실행할 수 있는 누구에게나 주어진다. `java` · `node` 같은 런타임 바이너리에 붙이면 그 런타임으로 도는 프로그램 전부가 받는다는 점이 값이다(해석 — 위 `execve` 식에서 F(permitted)는 파일의 것이다).
- **높은 포트에서 듣고 앞에서 넘겨준다.** 앱은 8080에서 듣고, 80은 리버스 프록시나 포트 전달이 받는다. 앱에는 capability가 필요 없다. 대신 구성 요소가 하나 는다.

### 3. 서비스의 힘을 줄이는 차례

장치마다 막는 층이 다르므로 바깥에서 안으로 차례로 건다.

1. **root가 아닌 사용자로 돌린다.** 권한 비트가 다시 일하게 된다. UID가 0이 아니게 되면 capability도 비워진다(위 "capability" 절).
2. **`no_new_privs`를 켠다.** setuid 파일과 파일 capability로 되돌아가는 길을 닫는다. systemd의 `NoNewPrivileges=`가 이것이고, 문서는 "프로세스와 자식이 다시는 특권을 올리지 못하게 하는 가장 단순하고 효과적인 길"이라고 적는다(systemd.exec(5)).
3. **bounding 집합을 줄인다.** root로 돌 수밖에 없는 서비스라면 얻을 수 있는 capability의 상한을 깎는다(`CapabilityBoundingSet=`, systemd.exec(5)).
4. **seccomp로 쓰지 않는 시스템 콜을 닫는다.** systemd의 `SystemCallFilter=`는 허용 목록 · 거부 목록 두 방식을 받는다(systemd.exec(5)).
5. **LSM 프로필로 경로와 동작을 묶는다.**

- 원칙의 이름은 최소 권한이다 → [security/01-security-principles](../../security/01-security-principles/2-summary.md). 컨테이너 런타임도 같은 장치를 조합한다(seccomp 프로필이 `io_uring`을 막는 예는 [34번](../34-zero-copy-and-io-uring/2-summary.md)).

## 장애 시나리오와 대처

### 1. 일반 사용자로 바꾼 서비스가 80번 포트를 못 연다

- **현상**: 보안 점검 뒤 서비스 계정을 root에서 일반 사용자로 바꿨다. 재시작하자 곧바로 죽는다.
- **보이는 형태**: Java는 `java.net.BindException: Permission denied`, Node는 `listen EACCES: permission denied <주소>:80` 꼴의 메시지이고 오류의 `code`가 `EACCES`다(위 실험).
- **원인**: 1024 미만 포트의 bind에는 `CAP_NET_BIND_SERVICE`가 필요하다(ip(7)). root일 때는 capability가 전부 있어 보이지 않던 요구다.
- **대처**: 적용 2의 세 길 가운데 고른다. root로 되돌리는 것은 80번 포트 하나를 위해 나머지 40개 capability를 함께 주는 일이다.

### 2. 컨테이너 · 서비스 안에서 sudo와 ping이 안 된다

- **현상**: 이미지에 `sudo`가 깔려 있고 파일에 setuid 비트도 있는데 실행이 안 된다. `ping`도 실패한다.
- **보이는 형태**
  - `sudo: The "no new privileges" flag is set, which prevents sudo from running as root.`
  - `ping: socket: Operation not permitted` · `ping: => missing cap_net_raw+p capability or setuid?`(위 실험)
- **원인**: 프로세스에 `no_new_privs`가 켜져 있다. `execve`가 setuid 비트와 파일 capability를 무시한다(execve(2)). sudo 매뉴얼도 이 오류의 가장 흔한 까닭으로 그 플래그를 켜는 컨테이너를 든다. `nosuid` 마운트도 setuid 비트를 무시하게 하는데, 그때 sudo는 `effective uid is not 0`으로 시작하는 다른 메시지를 낸다(sudo 매뉴얼).
- **대처**: `grep NoNewPrivs /proc/self/status`가 1인지, `findmnt`의 옵션에 `nosuid`가 있는지 먼저 본다. 잠금을 푸는 대신 일을 바꾼다. 실행 중에 특권을 올려야 하는 작업은 이미지 빌드나 서비스 설정으로 옮긴다. 잠금은 끌 수 없으므로(커널 문서 no_new_privs) 풀려면 띄우는 쪽 설정을 고쳐 다시 띄워야 한다.

### 3. 파일 권한은 맞아 보이는데 Permission denied

- **현상**: `ls -l`로 본 파일은 `rw-r--r--`이고 서비스 계정이 읽을 수 있어 보인다. 그런데 서비스는 못 연다.
- **보이는 형태**: `EACCES`. Java는 `java.nio.file.AccessDeniedException: <경로>`, Node는 `EACCES: permission denied, open '<경로>'`로 찍힌다(작성 환경 JDK 21.0.5 · Node 18.19.1에서 확인).
- **원인** — 셋 가운데 하나인 경우가 많다.
  - 위쪽 디렉터리 어딘가에 서비스 계정의 `x`가 없다(실험 C).
  - 서비스 계정이 그 파일의 **소유자**인데 소유자 칸이 비어 있다. 또는 그룹에 속해 그룹 칸이 적용되는데 그룹 칸에 권한이 없다(실험 A).
  - 권한 비트는 통과했지만 LSM 정책이 막았다.
- **대처**
  - `namei -l <경로>`로 마디마다 본다.
  - 서비스 프로세스의 `Uid` · `Groups`를 `/proc/<pid>/status`에서 본다. 사용자를 그룹에 넣은 뒤 서비스를 다시 띄우지 않았다면 프로세스의 보조 그룹은 옛것이다(보조 그룹은 프로세스가 가진 목록이다 — credentials(7)). 둘 다 맞으면 `/proc/<pid>/attr/current`로 LSM 프로필이 붙었는지 본다.

### 4. umask 때문에 다른 계정이 파일을 못 읽는다

- **현상**: 배포 스크립트가 만든 설정 파일을 서비스가 못 읽는다. 손으로 만든 파일은 읽힌다.
- **보이는 형태**: 새 파일이 `rw-------`(600)이나 `rw-r-----`(640)이다. 서비스는 `EACCES`.
- **원인**: 파일을 만든 프로세스의 umask가 077이나 027이다(실험 B). umask는 부모에게서 물려받으므로(umask(2)) 셸에서 손으로 만들 때와 배포 도구가 만들 때의 값이 다를 수 있다.
- **대처**: 파일을 만드는 쪽에서 권한을 명시한다(`install -m 0644`, 만든 뒤 `chmod`). umask를 넓히는 쪽으로 맞추면 그 프로세스가 만드는 다른 파일까지 함께 열린다.

## 핵심 문장

- 커널은 사용자를 숫자로 안다. 권한 검사에 쓰는 것은 effective(파일은 filesystem) UID이고, real UID는 "누구의 프로세스인가"다.
- 권한 비트는 소유자 · 그룹 · 그 밖 가운데 **처음 맞는 한 칸만** 본다. 디렉터리의 `r`은 이름 목록, `x`는 통과, `w`는 이름을 만들고 지우기다.
- setuid 비트는 `execve` 때 effective UID를 파일 소유자로 바꾼다. `no_new_privs` · `nosuid` 마운트 · ptrace 아래에서는 무시된다.
- capability는 root의 힘을 조각낸 것이다. 검사에 쓰이는 것은 effective 집합이고, bounding 집합은 `execve` 때 파일에서 얻는 것의 상한이다.
- seccomp는 신원과 무관하게 시스템 콜을 거르고, LSM은 권한 비트를 통과한 접근을 정책으로 한 번 더 좁힌다. 둘 다 root도 막는다.
- "Permission denied"는 누구로(프로세스의 UID · 그룹) · 어느 칸에서(경로의 마디마다) · 어느 층에서(비트 · capability · seccomp · LSM) 막혔는지 차례로 좁힌다.

## 관련 주제·근거

- 선행
  - [01-kernel-and-user-mode](../01-kernel-and-user-mode/2-summary.md) — root ≠ 커널 모드, 권한 검사는 커널의 소프트웨어 검사
  - [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md) — 프로세스가 가진 상태
  - [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md) — inode · 디렉터리 항목 · unlink
- 후속 · 연결
  - [22-file-system-implementation](../22-file-system-implementation/2-summary.md) — inode가 디스크에 놓이는 방식
  - [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md) — namespace(User namespace 포함)와 cgroup
  - [34-zero-copy-and-io-uring](../34-zero-copy-and-io-uring/2-summary.md) — seccomp · `CAP_SYS_ADMIN`으로 막힌 io_uring
  - [29-linking-and-loading](../29-linking-and-loading/2-summary.md) — 보안 실행 모드의 `LD_LIBRARY_PATH`
  - [security/15-access-control-models](../../security/15-access-control-models/2-summary.md) — ACL · capability · DAC/MAC · RBAC 모델
  - [engineering-practice/08-container-image-optimization](../../engineering-practice/08-container-image-optimization/2-summary.md)
- Linux man-pages
  - credentials(7) — real · effective · saved · filesystem ID, 보조 그룹(2.6.4부터 65536), fork · execve의 상속 <https://man7.org/linux/man-pages/man7/credentials.7.html>
  - path_resolution(7) — "Permissions"(세 묶음 가운데 하나), search 권한과 `EACCES`, `CAP_DAC_OVERRIDE` · `CAP_DAC_READ_SEARCH` <https://man7.org/linux/man-pages/man7/path_resolution.7.html>
  - inode(7) — mode 비트 표, setgid 디렉터리, sticky 디렉터리 <https://man7.org/linux/man-pages/man7/inode.7.html>
  - umask(2) — `mode & ~umask`, 기본 022, fork 상속 · execve 유지, 기본 ACL <https://man7.org/linux/man-pages/man2/umask.2.html>
  - execve(2) — set-user-ID 비트의 효과와 무시되는 세 경우, saved set-user-ID, 스크립트의 비트 무시 <https://man7.org/linux/man-pages/man2/execve.2.html>
  - capabilities(7) — 목록, 다섯 집합, 파일 capability(`security.capability`, 2.6.24), execve 변환식, root의 특별 대접, UID 변화의 효과, "the new root" <https://man7.org/linux/man-pages/man7/capabilities.7.html>
  - seccomp(2) — `SECCOMP_SET_MODE_FILTER`의 조건(`CAP_SYS_ADMIN` 또는 no_new_privs, 아니면 `EACCES`), fork · execve 상속 <https://man7.org/linux/man-pages/man2/seccomp.2.html>
  - proc_pid_status(5) — `Uid` · `Groups` · `CapInh/Prm/Eff/Bnd/Amb` · `NoNewPrivs`(4.10) · `Seccomp` <https://man7.org/linux/man-pages/man5/proc_pid_status.5.html>
  - open(2) · unlink(2) · rename(2) — 디렉터리의 쓰기 · search 권한이 없을 때의 `EACCES`
  - passwd(5) · chmod(2) · chown(2) · kill(2) · setuid(2) · ip(7)(1024 미만 포트와 `CAP_NET_BIND_SERVICE`) · ld.so(8)("Secure-execution mode") · setcap(8) · systemd.exec(5)(`AmbientCapabilities=` · `CapabilityBoundingSet=` · `NoNewPrivileges=` · `SystemCallFilter=`)
- 커널 문서 · 소스
  - No New Privileges Flag — 3.5부터, 상속되고 끌 수 없음, setuid · 파일 capability 무력화, `setuid(2)`는 막지 않음 <https://docs.kernel.org/userspace-api/no_new_privs.html>
  - Seccomp BPF — 목적(커널 표면 줄이기), 번호와 인자만, 포인터 역참조 불가, 반환값의 우선순위 <https://docs.kernel.org/userspace-api/seccomp_filter.html>
  - Linux Security Module Usage — MAC 확장의 예, capability 모듈, `/sys/kernel/security/lsm` <https://docs.kernel.org/admin-guide/LSM/index.html> · Linux Security Modules: General Security Hooks for Linux — 2003년 12월 본 커널 편입 <https://docs.kernel.org/security/lsm.html>
  - fs/namei.c(v7.0) — `acl_permission_check`(소유자면 그 자리에서 결정), `generic_permission`(capability로 건너뛰기), `inode_permission`(끝에서 `security_inode_permission`) <https://github.com/torvalds/linux/blob/v7.0/fs/namei.c>
  - include/uapi/linux/capability.h(v7.0) — `CAP_LAST_CAP` = `CAP_CHECKPOINT_RESTORE`(40) <https://github.com/torvalds/linux/blob/v7.0/include/uapi/linux/capability.h>
- sudo 매뉴얼 — real UID로 호출자 판단, 인증 캐시 5분, setuid root여야 한다는 오류와 "no new privileges" 오류의 설명 <https://www.sudo.ws/docs/man/sudo.man/>
- 교재: OSTEP 55장 "Access Control" 55.5 — 임의 · 강제 접근 제어 <https://pages.cs.wisc.edu/~remzi/OSTEP/security-access.pdf>
- 실험 목록(리눅스 7.0, Ubuntu 24.04, 일반 사용자, sudo 없이, 2026-12-23)
  - 권한 비트: 소유자 칸 우선, 디렉터리 `r`/`x`/`w`, umask 세 값(셸 · coreutils 9.4) · errno: `EACCES`와 `EPERM` 일곱 호출(Python 3.12), 80 포트 bind와 읽기 거부의 예외 메시지(JDK 21.0.5 · Node 18.19.1)
  - setuid: 멈춰 있는 `passwd`의 `/proc/<pid>/status`, `setpriv --no-new-privs` 아래의 `passwd` · `sudo` · `ping`
  - seccomp: mkdir만 막는 필터의 네 경우(gcc 13.3, x86-64)
  - 돌리지 않은 것: `setcap` · systemd 유닛 설정 · LSM 프로필의 거부(root가 필요하다)
