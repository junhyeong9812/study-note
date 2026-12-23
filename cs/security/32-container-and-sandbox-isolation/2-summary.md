# security/32-container-and-sandbox-isolation — 컨테이너는 보안 경계인가: user namespace·capability·seccomp·읽기 전용 루트·샌드박스 런타임·이미지 검사 — 정리 (힌트)

## 해결하는 문제

[os/28](../../os/28-containers-namespaces-cgroups/2-summary.md)은 컨테이너를 "보이는 것을 줄이고(namespace) 쓰는 양을 묶은(cgroup) 보통 프로세스"로 설명했다. 그 글은 서비스끼리 부딪치지 않게 하는 쪽을 다뤘다.\
이 글은 같은 장치를 **공격자의 눈**으로 다시 본다. 컨테이너 안의 코드가 악의를 품었거나 침해당했을 때, 호스트와 옆 컨테이너는 무엇으로 지켜지는가.\
앞 주제는 os/28과 [01-security-principles](../01-security-principles/2-summary.md)(최소 권한 · 심층 방어)이고, 이미지 안에 무엇이 들어 있는지는 [25-supply-chain-security](../25-supply-chain-security/2-summary.md)가 이어서 다룬다.

컨테이너는 커널을 호스트와 함께 쓴다. 그래서 안에서 밖으로 나가는 길이 네 갈래로 남는다.

```text
   컨테이너 안의 프로세스 (공격자가 코드를 돌릴 수 있다고 가정)
        |
        |  (가) 커널의 시스템 콜      커널 버그 하나가 곧 호스트 전체다
        |  (나) 런타임(runc 등)       컨테이너를 만드는 순간의 실수 · 경합
        |  (다) 넘겨받은 것           --privileged · 호스트 경로 · Docker 소켓 · 남는 capability
        |  (라) 이미지 안의 내용      이미 알려진 취약 버전 · 섞여 든 비밀값
        v
   호스트 커널 (하나) ---- 옆 컨테이너 · 호스트의 파일 · 다른 테넌트
```

- *보안 경계(security boundary)*: 한쪽이 침해돼도 다른 쪽으로 넘어가지 못하게 막는다고 **약속할 수 있는** 선. 넘어가면 그것을 취약점으로 다룬다.
- *컨테이너 탈출(container escape)*: 컨테이너 안의 코드가 호스트나 다른 컨테이너의 자원에 손대게 되는 것.
- NIST SP 800-190(2017-09) 2.2절은 이렇게 적는다: "While containers provide a strong degree of isolation, they do not offer as clear and concrete of a security boundary as a VM." 까닭으로는 커널을 함께 쓴다는 것과, 컨테이너가 저마다 다른 capability와 권한으로 띄워질 수 있다는 것을 든다.
- gVisor README는 더 짧게 말한다: "Containers are not a sandbox." 커널 하나를 함께 쓰므로 "container escape is possible with a single vulnerability"라고 잇는다.

쉬운 예: os/28의 공유 오피스를 다시 쓴다.\
칸막이(namespace)는 옆 팀 책상을 **안 보이게** 한다. 그런데 건물의 배전반 · 출입 시스템(커널)은 하나다. 한 팀이 배전반의 결함을 찾아내면 칸막이는 아무것도 막지 못한다.\
그래서 건물 주인은 세 가지를 한다. 팀에게 주는 열쇠를 줄이고(capability · user namespace), 배전반에 닿는 길을 좁히고(seccomp), 믿기 어려운 팀은 아예 다른 건물에 둔다(샌드박스 런타임 · VM).

똑같은 구조다.\
컨테이너의 격리는 "켜면 끝나는 스위치"가 아니라 **설정의 묶음**이다. 묶음의 어느 줄을 풀었느냐에 따라 같은 `docker run`이 꽤 단단한 격리도 되고 호스트의 root 셸도 된다.

실무 예:
- CI 작업이 이미지를 빌드하려고 Docker 소켓을 컨테이너에 넘겨받는다. 그 컨테이너를 침해한 쪽은 호스트의 root와 같은 힘을 갖는다(장애 1).
- 학습 사이트의 채점기가 제출된 코드를 컨테이너에서 돌린다. 제출물은 남의 코드다. 커널 취약점 하나가 채점 서버 전체로 번진다(적용 4).
- 보안 설정을 켰더니 앱이 `Read-only file system`이나 `Operation not permitted`로 죽는다(장애 4).

## 동작·원리

### 1. 경계가 놓이는 자리 — 커널을 함께 쓰는가

```text
   runc (기본)               gVisor                     Kata · Firecracker (경량 VM)
  +-----------+            +-----------+               +-----------+
  |    앱     |            |    앱     |               |    앱     |
  +-----------+            +-----------+               +-----------+
        | 시스템 콜              | 시스템 콜                   | 시스템 콜
        |                  +-----------+               +-----------+
        |                  |  Sentry   | 사용자 공간    | 게스트 커널 |
        |                  | (Go 커널) | 커널           +-----------+
        |                  +-----------+                     | 가상 하드웨어
        |                        | 줄인 시스템 콜       +-----------+
        v                        v                     | VMM + KVM |
  +---------------------------------------------------------------+
  |                     호스트 커널 (하나)                          |
  +---------------------------------------------------------------+
   앱이 호스트 커널을          앱은 Sentry만 부른다          앱은 게스트 커널만 부른다
   직접 부른다
```

- 왼쪽이 보통의 컨테이너다. 앱이 내는 시스템 콜이 그대로 호스트 커널에 닿는다. 2 ~ 6절의 장치는 모두 이 그림 **안에서** 닿는 면을 줄이는 것이다.
- 가운데와 오른쪽은 앱과 호스트 커널 사이에 커널을 한 겹 더 둔다(7절). 닿는 면이 바뀐다.
- VM이 커널을 통째로 따로 두는 방식은 [os/35](../../os/35-virtualization-hypervisor/2-summary.md)가 다룬다. NIST SP 800-190 3.5.2절은 컨테이너의 격리 수준이 하이퍼바이저만큼 높지 않다고 적는다("the level of isolation provided by container runtimes is not as high as that provided by hypervisors").

### 2. 컨테이너 안의 root는 호스트에서 누구인가 — user namespace

os/28의 namespace 표에 User(`CLONE_NEWUSER`)가 한 줄로 있었다. 격리의 관점에서는 이 한 줄이 가장 무겁다.

```text
   기본(rootful)               user namespace를 쓸 때
   컨테이너 uid 0  ==  호스트 uid 0        컨테이너 uid 0     ->  호스트 uid 231072
                                          컨테이너 uid 1     ->  호스트 uid 231073
                                          ...  (/etc/subuid 의 `testuser:231072:65536`)
   탈출하면 호스트의 root          탈출해도 호스트에서는 권한 없는 높은 번호의 사용자
```

- *user namespace*: 사용자 · 그룹 ID와 capability를 프로세스 묶음마다 따로 보이게 하는 namespace. 한 프로세스가 namespace 안에서는 uid 0이고 밖에서는 보통 사용자일 수 있다(user_namespaces(7): "the process has full privileges for operations inside the user namespace, but is unprivileged for operations outside the namespace").
- *ID 매핑*: `/proc/<pid>/uid_map` · `gid_map`에 적는 "안의 번호 구간 → 밖의 번호 구간" 표. 매핑이 없는 ID는 overflow ID로 보이고 기본값은 65534다(user_namespaces(7)).
- capability는 **namespace에 딸린 것**이 된다. 새 user namespace에 들어간 프로세스는 그 안에서 capability 전부를 얻지만 부모 namespace에서는 하나도 없다(같은 문서). 그 capability로 할 수 있는 일은 그 user namespace가 소유한 자원(그 안에서 만든 UTS · 네트워크 · 마운트 namespace)에 한정된다.
- namespace로 나뉘지 않은 자원은 처음 user namespace의 권한이 있어야 한다. 문서가 드는 예는 시스템 시각 바꾸기(`CAP_SYS_TIME`), 커널 모듈 올리기(`CAP_SYS_MODULE`), 장치 만들기(`CAP_MKNOD`)다.
  - 흔한 오해: "컨테이너 안에서 root가 아니면 user namespace는 필요 없다." 둘은 다른 층이다. 이미지의 `USER`로 root가 아닌 사용자로 돌리는 것은 프로세스의 uid를 낮춘다. user namespace는 **uid 0조차** 호스트의 0이 아니게 만든다. 앞의 것이 더 값싸고 먼저 할 일이며(Docker userns-remap 문서 "The best way to prevent privilege-escalation attacks from within a container is to configure your container's applications to run as unprivileged users"), 뒤의 것은 root로 돌아야 하는 프로세스와 탈출 뒤의 피해를 위한 것이다.

세 가지 운영 꼴이 있다.

| 꼴 | 데몬 | 컨테이너의 uid 0 | 근거 |
|---|---|---|---|
| rootful(기본) | 호스트 root | 호스트 uid 0 | Docker 문서: user namespace 지원은 "available but not enabled by default" |
| `userns-remap` | 호스트 root | `/etc/subuid`의 높은 번호 | "With `userns-remap`, the Docker daemon still runs as root" |
| rootless | 보통 사용자 | 그 사용자의 subuid 구간 | "both the daemon and the container are running without root privileges" |

- 쿠버네티스는 파드 단위로 `spec.hostUsers: false`를 적어 user namespace를 켠다. 기능 게이트 `UserNamespacesSupport`는 1.33부터 기본 켜짐(beta), 1.36부터 stable이다(쿠버네티스 feature gate 문서. 2026-12-23의 최신 안정판은 v1.38.0).
- 쿠버네티스 문서는 효과를 이렇게 적는다: user namespace 없이 root로 도는 컨테이너는 탈출하면 노드의 root 권한을 갖고, 준 capability도 호스트에서 유효하다. user namespace를 쓰면 둘 다 성립하지 않는다. 예로 `CAP_SYS_MODULE`은 줘도 커널 모듈을 올릴 수 없다.

### 실험: 매핑 없는 user namespace와 배포판의 제한

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · util-linux 2.39.3, 권한 없는 사용자, 2026-12-23 — 실험을 돌린 셸에 AppArmor 프로필이 붙어 있어, 앞의 두 명령은 `aa-exec -p unconfined`로 프로필 없는 상태로 바꿔 돌렸다)

```text
$ aa-exec -p unconfined -- unshare -U sh -c 'id; cat /proc/self/uid_map; echo "[uid_map end]"'
uid=65534(nobody) gid=65534(nogroup) groups=65534(nogroup)
[uid_map end]
$ aa-exec -p unconfined -- unshare -Ur id
unshare: write failed /proc/self/uid_map: Operation not permitted
$ sysctl kernel.apparmor_restrict_unprivileged_userns
kernel.apparmor_restrict_unprivileged_userns = 1
$ unshare -Ur --uts sh -c 'id -u; grep CapEff /proc/self/status; cat /proc/self/uid_map; hostname userns-demo; hostname'
0
CapEff:	000001ffffffffff
         0       1000          1
userns-demo
$ unshare -Ur sh -c 'hostname userns-demo'
hostname: you must be root to change the host name
$ unshare -Ur sh -c 'date -s 2030-01-01'
date: cannot set date: Operation not permitted
Tue Jan  1 00:00:00 KST 2030
```

- 마지막 줄은 `date`가 설정에 실패한 뒤에도 인자로 받은 시각을 찍은 것이다(종료 코드 1). 시스템 시각은 바뀌지 않았다.

- 관찰 1(프로필 없는 프로세스): user namespace를 **만드는 것**은 됐다. 매핑을 쓰지 않았으므로 `uid_map`은 비어 있고 `id`는 overflow ID 65534(nobody)를 보여 준다. 그런데 자기 자신을 uid 0으로 매핑하는 `-r`은 `EPERM`으로 실패했다.
- 까닭: Ubuntu 24.04는 AppArmor로 권한 없는 user namespace를 제한한다. 릴리스 노트는 프로필 없는 프로그램에게 user namespace의 사용은 허용하되 "will deny the subsequent use of any capabilities within the user namespace"라고 적는다. 위 sysctl이 그 스위치다. 매핑을 쓰는 데 필요한 namespace 안의 capability가 거부된 것이다.
- 관찰 2(프로필이 붙은 프로세스): 같은 호스트에서도 프로필이 붙은 셸에서는 매핑이 됐다. `uid_map`의 `0 1000 1`은 "안의 0번 = 밖의 1000번, 길이 1"이고, `CapEff`는 전부 켜져 있다. 새 UTS namespace와 함께 만들면 그 안의 hostname을 바꿀 수 있었다(호스트의 이름은 그대로였다).
- 관찰 3: 그 "전부 켜진" capability로도 호스트의 UTS namespace에 속한 hostname과 시스템 시각은 바꾸지 못했다. capability가 자기 user namespace가 소유한 자원에만 통한다는 앞의 설명 그대로다.
- 이 제한이 말해 주는 맞바꿈: user namespace는 탈출 뒤의 피해를 줄이지만, 권한 없는 사용자에게 평소에는 root만 닿던 커널 코드(마운트 · 네트워크 설정 등)를 열어 준다. Ubuntu 블로그는 "they expose kernel interfaces that are normally restricted to processes with privileged capabilities"라고 쓴다. CVE-2022-0185(파일시스템 컨텍스트의 힙 오버플로)의 NVD 설명이 그 꼴이다 — 권한 없는 user namespace가 켜져 있으면 권한 없는 로컬 사용자가, 꺼져 있으면 namespace 안의 `CAP_SYS_ADMIN`을 가진 사용자가 권한을 올릴 수 있었다.

### 3. root의 힘을 덜어 낸다 — capability 기본 목록과 `--privileged`

capability의 정의와 집합(permitted · effective · bounding)은 `os/40-users-permissions-and-capabilities`의 몫이다(같은 묶음의 새 주제 — 이 글을 쓸 때 아직 없어 링크하지 않는다). 여기서는 "root 권한을 쪼갠 조각"이라는 것만 쓰고, 컨테이너 런타임이 어느 조각을 남기는지를 본다.

```text
   Docker가 기본으로 남기는 14개 (moby daemon/pkg/oci/caps/defaults.go)
   CHOWN  DAC_OVERRIDE  FSETID  FOWNER  MKNOD  NET_RAW  SETGID  SETUID
   SETFCAP  SETPCAP  NET_BIND_SERVICE  SYS_CHROOT  KILL  AUDIT_WRITE

   기본으로 없는 것의 예        막히는 일
   CAP_SYS_ADMIN               mount · 여러 namespace 조작 등
   CAP_SYS_MODULE              커널 모듈 올리기
   CAP_SYS_PTRACE              다른 프로세스 들여다보기
   CAP_SYS_TIME                시스템 시각 바꾸기
```

- 방식은 허용 목록이다. Docker 문서: "By default Docker drops all capabilities except those needed, an allowlist instead of a denylist approach." 새 capability가 커널에 생겨도 목록에 넣기 전에는 주어지지 않는다.
- 그래서 rootful 컨테이너의 root도 호스트의 root와 같지 않다. 같은 문서는 컨테이너 안의 root가 진짜 root보다 "much less privileges"를 갖는다고 적는다.
- 남은 14개도 앱에게는 대개 많다. Docker 문서의 권고는 필요한 것만 남기는 것이다("remove all capabilities except those explicitly required for their processes"). 쿠버네티스의 Restricted 정책은 `capabilities.drop`에 `ALL`이 들어 있을 것을 요구하고, 더할 수 있는 것은 `NET_BIND_SERVICE`뿐이다(Pod Security Standards).
- `--privileged`는 이 절과 5 · 6절을 한꺼번에 되돌린다. Docker CLI 문서의 목록: capability 전부를 켠다 · 기본 seccomp 프로필을 끈다 · 기본 AppArmor 프로필을 끈다 · SELinux 프로세스 라벨을 끈다 · 호스트의 장치 전부에 접근하게 한다 · `/sys`를 읽기-쓰기로 만든다 · cgroup 마운트를 읽기-쓰기로 만든다. 문서는 "A container with `--privileged` is not a securely sandboxed process"라고 경고한다.

### 4. 권한이 다시 늘지 못하게 — no_new_privs

capability를 덜어 내도 `execve`가 구멍으로 남는다. setuid 비트가 붙은 프로그램이나 파일 capability가 붙은 프로그램을 실행하면 새 프로그램이 부모에게 없던 권한을 얻는다.

- *no_new_privs*: 프로세스에 한 번 켜면 끌 수 없는 비트. `fork` · `clone` · `execve`를 거쳐 상속된다. 켜진 뒤의 `execve`는 그 호출이 없었다면 못 했을 일을 하게 해 주지 않는다 — setuid · setgid 비트가 uid · gid를 바꾸지 못하고 파일 capability가 permitted 집합에 더해지지 않는다(커널 문서 "No New Privileges Flag", 리눅스 3.5부터).
- 켜는 법: `prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)`. Docker는 `--security-opt no-new-privileges`, OCI 런타임 명세는 `process.noNewPrivileges`, 쿠버네티스는 `allowPrivilegeEscalation: false`가 이 비트를 켠다.
- 한계: `execve`를 거치지 않는 권한 변경은 막지 않는다. 이미 권한이 있는 프로세스는 `setuid(2)`를 부를 수 있다(같은 문서).

### 실험: setuid 프로그램이 권한을 얻지 못한다

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · util-linux 2.39.3의 `setpriv`, 2026-12-23 — setuid-root인 `/usr/bin/passwd`를 입력 대기 상태로 띄워 두고 그 프로세스의 `/proc/<pid>/status`를 읽었다)

```text
--- plain
Uid:	1000	0	0	0
NoNewPrivs:	0
--- no_new_privs            (setpriv --no-new-privs /usr/bin/passwd)
Uid:	1000	1000	1000	1000
NoNewPrivs:	1
```

- `Uid` 줄의 네 칸은 real · effective · saved · filesystem uid다.
- 관찰: 보통 때는 setuid 비트 덕에 effective uid가 0이 됐다. no_new_privs를 켠 뒤에는 같은 파일을 실행해도 1000 그대로다. 컨테이너 안에 setuid 프로그램이 남아 있어도 그것을 발판으로 쓸 수 없다.

### 5. 커널에 닿는 길을 좁힌다 — seccomp 프로필

capability는 "권한이 필요한 일"을 막는다. 그런데 커널 버그는 권한 없이 부를 수 있는 시스템 콜에도 있다. seccomp는 **어떤 시스템 콜을 부를 수 있는지** 자체를 거른다([os/02-system-calls](../../os/02-system-calls/2-summary.md)).

```text
   앱 --시스템 콜 번호 · 인자--> [seccomp 필터(BPF 프로그램)] --ALLOW--> 커널의 구현
                                        |
                                        +--ERRNO--> 커널 코드에 닿기 전에 오류로 돌려보낸다
                                        +--KILL --> 프로세스를 죽인다
```

- *seccomp 필터*: 프로세스에 붙이는 작은 BPF 프로그램. 시스템 콜마다 커널이 이 프로그램을 돌려 허용 · 오류 반환 · 종료 등을 정한다(seccomp(2) `SECCOMP_SET_MODE_FILTER`).
- 붙인 필터는 떼어 낼 수 없고 내려간다. `fork` · `clone`으로 만든 자식은 같은 필터에 묶이고 `execve` 뒤에도 필터가 남는다(seccomp(2)).
- 설치하려면 호출자가 자기 user namespace에서 `CAP_SYS_ADMIN`을 갖거나 no_new_privs가 켜져 있어야 한다. 아니면 `EACCES`다. 까닭은 권한 없는 프로세스가 악의적인 필터를 건 뒤 setuid 프로그램을 실행해 그 프로그램을 속이는 것을 막기 위해서다. 문서가 드는 예는 `setuid(2)`가 실제로는 아무것도 하지 않고 0을 돌려주게 하는 필터다(seccomp(2)). 4절의 비트가 이 절의 전제다.
- Docker의 기본 프로필은 허용 목록이다. `defaultAction`이 `SCMP_ACT_ERRNO`이고 허용할 호출만 `SCMP_ACT_ALLOW`로 적는다. 문서는 "disables around 44 system calls out of 300+"라고 적고 기본 프로필을 바꾸지 말 것을 권한다.
  - 2026-12-23에 받은 `moby/profiles`의 `default.json`에는 조건 없이 허용하는 호출이 359개 한 묶음으로 있고, 나머지는 조건부다. 예: `mount` · `setns` · `unshare` 등 26개는 `CAP_SYS_ADMIN`이 있을 때만, `init_module` 등 셋은 `CAP_SYS_MODULE`이 있을 때만 허용한다. capability를 더하면 프로필도 따라 열린다.
- 문서의 "막는 호출" 표가 까닭을 준다. `keyctl` · `add_key`는 커널 키링이 namespace로 나뉘지 않아서, `io_uring_*` 셋은 컨테이너 탈출에 쓰일 수 있는 취약점 때문에, `open_by_handle_at`은 "Cause of an old container breakout"이라서 막는다. 표는 자란다 — `socket`의 `AF_ALG`는 CVE-2026-31431 때문에 더해졌다.
- `--security-opt seccomp=unconfined`는 이 층을 통째로 끈다.

### 실험: 필터 하나로 `unshare`를 막고, `execve` 뒤에도 남는지 본다

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · gcc 13.3.0 · x86_64, 2026-12-23 — `unshare(2)`만 `EPERM`으로 돌려보내는 BPF 필터를 C로 직접 건 뒤 셸을 `execve`했다)

```text
1) 필터 없음:            unshare(CLONE_NEWUSER) = 0 (ok)
2) no_new_privs 없이 설치:   seccomp() = -1 (Permission denied)
3) no_new_privs 뒤 설치:     seccomp() = 0 (ok)
4) 필터 있음:            unshare(CLONE_NEWUSER) = -1 (Operation not permitted)
5) execve 뒤의 새 프로그램:
NoNewPrivs:	1
Seccomp:	2
Seccomp_filters:	1
unshare: unshare failed: Operation not permitted
   unshare -U 종료 코드 = 1
```

- 관찰 2 · 3: no_new_privs 없이는 `EACCES`(Permission denied)로 설치가 거절됐고, 비트를 켠 뒤에는 됐다.
- 관찰 4 · 5: 같은 호출이 필터 뒤에는 `EPERM`이다. `execve`로 바뀐 셸과 그 자식 `unshare`에도 필터가 남았다(`Seccomp: 2`는 필터 모드).
- 필터의 뼈대(실험에 쓴 코드의 일부 — 아키텍처를 확인하고, 시스템 콜 번호가 `unshare`면 오류를, 아니면 허용을 돌려준다):

```c
struct sock_filter f[] = {
    BPF_STMT(BPF_LD | BPF_W | BPF_ABS, offsetof(struct seccomp_data, arch)),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, AUDIT_ARCH_X86_64, 1, 0),
    BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),
    BPF_STMT(BPF_LD | BPF_W | BPF_ABS, offsetof(struct seccomp_data, nr)),
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_unshare, 0, 1),
    BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ERRNO | EPERM),
    BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ALLOW),
};
```

- 이 실험의 필터는 거부 목록(하나만 막음)이다. 운영의 프로필은 위에서 본 대로 허용 목록으로 짠다 — 새로 생긴 시스템 콜이 저절로 열리지 않게.

### 6. 쓸 수 있는 곳을 줄인다 — 읽기 전용 루트와 가린 경로

```text
   /            읽기 전용 (이미지 층 + 쓰기 층을 읽기 전용으로 마운트)
   /tmp         tmpfs (쓰기 가능 · 필요하면 noexec · 크기 상한)
   /data        볼륨 (쓰기 가능 — 앱이 실제로 쓰는 곳만)
   /proc/kcore  가림(maskedPaths)        /proc/sys  읽기 전용(readonlyPaths)
```

- *읽기 전용 루트*: 컨테이너의 루트 파일시스템을 읽기 전용으로 마운트하는 것. Docker는 `--read-only`(문서: 지정한 볼륨 밖의 위치에는 쓰기가 금지된다), OCI 런타임 명세는 `root.readonly`, 쿠버네티스는 `readOnlyRootFilesystem`이다.
- 막는 것: 침입자가 내려받은 도구를 루트에 남기거나 앱의 바이너리 · 설정을 바꿔 놓는 일. 쓸 수 있는 곳이 tmpfs와 볼륨으로 좁혀지므로 "어디를 봐야 하나"도 좁아진다. 이것은 침입 뒤의 움직임을 어렵게 하는 것이지 침입 자체를 막지는 않는다(해석).
- *가린 경로(maskedPaths)* · *읽기 전용 경로(readonlyPaths)*: OCI 런타임 명세의 두 칸. 앞의 것은 컨테이너 안에서 그 경로를 읽지 못하게 덮고, 뒤의 것은 읽기 전용으로 만든다. runc의 권고문(GHSA-9493-h29p-rfm2)은 `maskedPaths`의 목적을, user namespace를 쓰지 않는 컨테이너의 root가 `/proc/kcore` · `/proc/keys` 같은 파일로 호스트 정보를 얻거나 호스트에 파괴적인 일을 하지 못하게 하는 것이라고 적는다.
- `/proc` 아래에는 namespace로 나뉘지 않은 커널 설정이 있다. 같은 권고문의 예: `/proc/sys/kernel/core_pattern`에 쓸 수 있으면 코어 덤프 도우미를 바꿔 호스트에서 전체 권한으로 프로그램을 돌릴 수 있다("kernel upcalls are not namespaced"). 가림과 읽기 전용이 이 길을 막고 있다.

### 7. 커널을 한 겹 더 둔다 — 샌드박스 런타임

2 ~ 6절은 호스트 커널에 닿는 면을 **줄인다**. 남의 코드를 돌릴 때는 줄이는 것으로 모자랄 수 있다 — 허용한 시스템 콜 가운데 하나에 버그가 있으면 끝이기 때문이다. 샌드박스 런타임은 1절 그림의 가운데 · 오른쪽처럼 닿는 대상을 **바꾼다**.

| | 앱이 부르는 커널 | 호스트 커널에 닿는 것 | 근거 |
|---|---|---|---|
| runc | 호스트 커널 | 앱의 시스템 콜 그대로(프로필이 거른 뒤) | 1절 |
| gVisor(`runsc`) | Sentry — Go로 쓴 사용자 공간 커널 | Sentry가 내는 줄인 시스템 콜 | gVisor README · Security Model |
| Kata Containers | VM 안의 게스트 커널 | VMM과 KVM | Kata README: "lightweight Virtual Machines (VMs) that feel and perform like containers" |
| Firecracker | microVM 안의 게스트 커널 | KVM + seccomp와 jailer로 묶은 VMM 프로세스 | Firecracker design 문서 |

- gVisor는 스스로를 시스템 콜 필터도 VM도 아닌 세 번째 길이라고 적는다. 앱이 호스트의 시스템 API와 직접 주고받는 것을 Sentry가 가로채 대신 구현하고, Sentry 자신이 쓸 수 있는 호스트 시스템 콜도 줄인다(Security Model의 두 원칙). 파일은 Gofer라는 별도 프로세스가 맡아 파일 디스크립터를 건넨다.
  - 가로채는 방법이 platform이다. 기본인 `systrap`은 seccomp의 `SECCOMP_RET_TRAP`으로 시스템 콜을 가로챈다(2023년 중반부터 기본). KVM platform도 있다(gVisor Platform Guide).
- Firecracker는 층을 겹친다. 첫 층은 KVM과 가상화 경계이고, 그 VMM 프로세스를 다시 seccomp 필터 · cgroup · namespace · 권한 내려놓기(jailer)로 묶는다(design 문서 "defense in depth").
- 맞바꾸는 것은 비용과 호환성이다. gVisor Security Model은 샌드박스를 드나드는 전환이 비교적 비싸다고 적고("transitions in and out of the sandbox are relatively expensive"), Performance Guide는 platform마다 성능 · 호환성 · 보안의 맞바꿈이 다르다고 적는다(예: KVM platform은 시스템 콜 가로채기의 오버헤드가 낮지만 중첩 가상화에서는 잘 돌지 않는다). 수치는 워크로드에 따라 달라 이 글에서는 재지 않았다.
- 쿠버네티스에서는 RuntimeClass로 파드마다 런타임을 고른다. 문서는 이것을 성능과 보안 사이의 균형을 파드별로 잡는 장치로 설명한다.
- 그래도 한계가 있다. gVisor 문서: "A sandbox is not a substitute for a secure architecture." 샌드박스 안에 넘겨준 데이터와 네트워크는 여전히 안의 코드 손에 있다.

### 8. 이미지 안을 본다 — 이미지 검사가 찾는 것과 못 찾는 것

앞의 절은 실행할 때의 격리다. (라)의 길 — 이미지에 이미 들어 있는 것 — 은 실행 전에 본다.

- *이미지 검사(image scanning)*: 이미지의 층을 풀어 들어 있는 OS 패키지와 언어 의존성의 목록을 만들고, 그 버전을 취약점 권고 데이터베이스와 맞춰 보는 것.
- Trivy README의 분류로는 대상(컨테이너 이미지 · 파일시스템 · git 저장소 · VM 이미지 · 쿠버네티스)과 스캐너(쓰이는 패키지 목록(SBOM) · 알려진 취약점(CVE) · IaC의 잘못된 설정 · 비밀값 · 라이선스)가 따로 있다.
- 맞춰 보는 방식이 한계를 정한다.
  - OS 패키지는 그 배포판의 권고 데이터베이스로 판정한다. 배포판이 수정을 옛 버전에 옮겨 넣으므로(backport) 업스트림 버전 번호만으로 판정하면 오탐이 난다(Trivy 취약점 문서).
  - Trivy는 "prioritizes precision ... while potentially accepting some false negatives"라고 밝힌다. 목록에 잡히지 않은 것 — 패키지 관리자 밖에서 복사해 넣은 바이너리, 권고가 아직 없는 취약점 — 은 "없음"으로 나온다.
  - 수정판이 아직 없는 취약점은 `--ignore-unfixed`로 숨길 수 있다. 숨긴 것이 사라진 것은 아니다.
- 검사가 답하지 못하는 물음: 이 컨테이너가 어떤 capability로, 어떤 마운트와 함께 도는가. 그것은 실행 설정의 문제다(3 ~ 6절). SBOM과 서명 · 업데이트 운영은 [25-supply-chain-security](../25-supply-chain-security/2-summary.md), 이미지에서 셸과 패키지 관리자를 빼 공격 도구를 줄이는 베이스 고르기는 [engineering-practice/08](../../engineering-practice/08-container-image-optimization/2-summary.md)에 있다.

## 쓰이는 자료구조·알고리즘

- **비트 집합** — capability 집합은 비트마스크다. `/proc/<pid>/status`의 `CapEff: 000001ffffffffff`(실험의 "전부 켜짐")가 그 16진 표기이고, 덜어 내기는 비트를 끄는 일이다. [data-structure/18-bitset](../../data-structure/18-bitset/2-summary.md)
- **구간 매핑 표** — `uid_map`의 한 줄은 "안의 시작 번호 · 밖의 시작 번호 · 길이"다. ID 변환은 구간 찾기 + 덧셈이다. 리눅스 4.16부터 340줄까지 적을 수 있다(user_namespaces(7)).
- **BPF 프로그램(거르는 작은 기계)** — seccomp 필터는 시스템 콜 번호와 인자를 읽어 판정 값을 돌려주는 명령의 나열이다. 실험의 7줄짜리가 그 예다. [os/02-system-calls](../../os/02-system-calls/2-summary.md)
- **허용 목록과 거부 목록** — capability 기본 목록과 seccomp 기본 프로필이 둘 다 허용 목록이다. "모르는 것은 막는다"는 [01-security-principles](../01-security-principles/2-summary.md)의 fail-safe 기본값이다.
- **겹친 파일시스템** — 읽기 전용 루트는 os/28의 overlayfs 쓰기 층까지 읽기 전용으로 두는 것이다. [os/28](../../os/28-containers-namespaces-cgroups/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 순서 — 누구의 코드를 돌리는지부터 정한다

1. **코드의 출처를 가른다.** 우리 팀이 쓴 서비스인가, 남이 낸 코드(제출물 · 플러그인 · 빌드 스크립트)인가. 뒤의 것이면 2 ~ 6절로 굳힌 뒤에도 7절을 검토한다.
2. **넘겨주는 것을 센다.** `--privileged` · 호스트 경로 마운트 · Docker 소켓 · 호스트 namespace 공유(`--pid=host` · `--network=host`) · 더한 capability. 하나하나가 (다)의 길이다.
3. **기본값에서 더 덜어 낸다.** root가 아닌 사용자 → capability 전부 빼기 → no_new_privs → 읽기 전용 루트 → (가능하면) user namespace. 값싸고 깨질 일이 적은 것부터다.
4. **이미지를 검사하고 런타임을 올린다.** (라)와 (나)는 설정으로 막지 못한다. 패치가 방어다.
5. **깨진 것을 증상으로 가른다**(장애 4).

### 2. 돌고 있는 프로세스의 격리 상태를 읽는다

```bash
# 호스트에서, 컨테이너의 프로세스 pid를 안다고 할 때
grep -E '^(Uid|CapEff|CapBnd|NoNewPrivs|Seccomp)' /proc/<pid>/status
cat /proc/<pid>/uid_map            # "0 0 4294967295" 면 호스트와 같은 user namespace
readlink /proc/<pid>/ns/user       # 호스트 프로세스의 값과 같은지 비교
```

- 이 PC의 보통 셸에서 읽은 값(실험, 같은 환경, 2026-12-23): `CapEff: 0000000000000000` · `NoNewPrivs: 0` · `Seccomp: 0`, `uid_map`은 `0 0 4294967295`. 굳힌 컨테이너라면 `NoNewPrivs: 1` · `Seccomp: 2`가 보여야 한다.
- `Seccomp` 칸의 뜻: 0 = 꺼짐, 1 = strict, 2 = filter(proc_pid_status(5)).

### 3. 굳힌 실행의 꼴

Docker의 예(이 글에서는 돌리지 않았다 — 옵션의 뜻은 Docker CLI 문서와 3 ~ 6절의 근거에 따른다):

```bash
docker run --read-only --tmpfs /tmp \
  --cap-drop ALL --security-opt no-new-privileges \
  --user 10001:10001 \
  --pids-limit 256 --memory 512m \
  my-app:1.4.2
```

- 기본 seccomp 프로필은 따로 적지 않아도 걸린다. `--pids-limit` · `--memory`는 os/28의 cgroup 한도다 — 격리는 "무엇을 할 수 있나"와 "얼마나 쓰나"를 함께 묶어야 한다(자원 고갈도 공격이다).

쿠버네티스의 같은 뜻(Restricted 정책이 요구하는 칸 + 읽기 전용 루트. 돌리지 않았다):

```yaml
securityContext:
  runAsNonRoot: true
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities:
    drop: ["ALL"]
  seccompProfile:
    type: RuntimeDefault
```

- Restricted 정책은 seccomp 프로필이 `RuntimeDefault`나 `Localhost`로 **명시**될 것을 요구한다. `Unconfined`와 "적지 않음" 둘 다 금지다(Pod Security Standards).
- 파드 단위로 `hostUsers: false`를 더하면 2절의 user namespace가 켜진다. 볼륨의 파일시스템이 idmap 마운트를 지원해야 한다(장애 5).

### 4. 남의 코드를 돌릴 때 — 채점기 · CI · 플러그인

```text
   제출물  ->  [샌드박스 런타임 또는 VM]  안에서  [굳힌 컨테이너 설정]  으로 실행
               네트워크 없음 · 읽기 전용 루트 · 쓰기는 크기 제한 tmpfs
               CPU · 메모리 · 프로세스 수 · 실행 시간 상한
               실행마다 새로 만들고 끝나면 버린다 · 비밀값을 넣지 않는다
```

- 생각의 순서: 탈출을 막는 층(샌드박스)과 탈출해도 얻을 것이 없게 하는 층(권한 · 네트워크 · 비밀값)을 따로 센다. 한 층이 뚫린다고 가정하고 다음 층이 무엇을 막는지 적어 본다(01번의 심층 방어).
- 컨테이너를 쓰지 않는 도구도 같은 부품을 쓴다. bubblewrap은 user namespace와 `PR_SET_NO_NEW_PRIVS`로 샌드박스를 짓는 도구인데, README는 "bubblewrap is not a complete, ready-made sandbox with a specific security policy"라고 적는다 — 보호 수준은 넘긴 인자가 정한다. 부품이 있다는 것과 경계가 서 있다는 것은 다르다.

### 5. 이미지 검사를 빌드에 넣는다

```bash
# 예시 — 이 글에서는 돌리지 않았다
trivy image --severity HIGH,CRITICAL --exit-code 1 my-app:1.4.2
```

- 빌드 때 한 번으로 끝나지 않는다. 이미지는 그대로여도 권고 데이터베이스가 자란다. 배포된 이미지를 주기적으로 다시 검사한다(25번의 SCA와 같은 까닭).

## 장애 시나리오와 대처

### 1. Docker 소켓을 넘겨받은 컨테이너가 침해됐다

- **현상**: 웹 관리 도구나 CI 러너 컨테이너가 침해된 뒤 호스트의 파일이 바뀌고 낯선 컨테이너가 떠 있다.
- **보이는 형태**: 컨테이너 설정에 `-v /var/run/docker.sock:/var/run/docker.sock`. 침해된 컨테이너의 capability는 기본값 그대로다.
- **원인**: Docker 데몬은 (rootless가 아니면) root로 돌고, API를 부를 수 있는 쪽은 호스트의 `/`를 마운트한 컨테이너를 새로 띄울 수 있다(Docker 문서 "Docker daemon attack surface"). 소켓에 접근할 수 있다는 것은 3 ~ 6절의 굳히기와 상관없이 호스트 root와 같다. 문서는 "The `docker` group grants root-level privileges to the user"라고 적는다.
- **대처**: 소켓을 컨테이너에 넘기지 않는다. 이미지 빌드가 목적이면 데몬 없이 빌드하는 도구나 rootless 데몬을 쓴다. 넘겨야 한다면 그 컨테이너를 호스트 root와 같은 신뢰 등급으로 다루고 바깥에 노출하지 않는다.

### 2. `--privileged`로 띄운 컨테이너

- **현상**: 컨테이너 안에서 호스트의 디스크를 마운트하거나 커널 설정을 바꿀 수 있다.
- **보이는 형태**: `/proc/<pid>/status`의 `CapEff`가 `CapBnd`와 같고 `Seccomp: 0`. 컨테이너의 `/dev`에 호스트의 장치가 보인다.
- **원인**: "장치 하나가 필요해서" · "권한 오류가 나서" 통째로 연 것. `--privileged`는 capability · seccomp · AppArmor · 장치 제한을 한 번에 푼다(3절).
- **대처**: 필요한 것만 더한다 — 권한은 `--cap-add`로 하나씩(Docker CLI 문서의 `--privileged` 경고가 권하는 길), 장치는 `--device`로 그 장치만 내준다(같은 문서의 `--device` 절). 쿠버네티스에서는 Baseline 정책이 privileged 파드와 호스트 namespace 공유, hostPath 볼륨을 금지한다.

### 3. 런타임의 취약점으로 탈출

- **현상**: 설정은 기본값인데 악성 이미지를 실행하거나 침해된 컨테이너에 `exec`한 것만으로 호스트가 넘어간다.
- **보이는 형태**: 보안 권고와 버전을 견주어야만 미리 안다. `runc --version`이 수정판보다 낮다.
- **원인**: 컨테이너를 **만드는** 코드는 호스트 권한으로 돌면서 공격자가 고른 이미지 · 경로를 다룬다((나)의 길).
  - CVE-2019-5736: 컨테이너 안의 root가 `/proc/self/exe`에 얽힌 파일 디스크립터 처리 실수를 이용해 호스트의 runc 바이너리를 덮어쓸 수 있었다(NVD, runc 1.0-rc6까지).
  - CVE-2024-21626: runc 안에서 새어 나간 파일 디스크립터 때문에 컨테이너 프로세스의 작업 디렉터리가 호스트의 파일시스템에 놓일 수 있었다(runc 1.1.12에서 수정 — GHSA-xr7r-f8xq-vfvv).
  - 2025-11-05에는 가린 경로 · `/dev/console` 마운트 · procfs 쓰기의 경합을 이용한 탈출 셋(CVE-2025-31133 · CVE-2025-52565 · CVE-2025-52881)이 함께 공개됐다(runc 1.2.8 · 1.3.3 · 1.4.0-rc.3에서 수정).
- **대처**: 런타임과 커널을 의존성처럼 추적해 올린다. 믿지 못하는 이미지를 돌리지 않는다. user namespace는 탈출 뒤의 신원을 낮춰 피해를 줄인다(쿠버네티스 문서는 심각도 HIGH · CRITICAL인 취약점 여럿이 user namespace가 켜져 있으면 악용되지 않았다고 적는다). 파일 디스크립터가 새는 원리는 [os/21](../../os/21-files-and-descriptors/2-summary.md).

### 4. 굳혔더니 앱이 뜨지 않는다

- **현상**: 보안 설정을 더한 배포부터 컨테이너가 시작하다 죽거나 특정 기능만 실패한다.
- **보이는 형태**: 오류 문구가 층을 알려 준다.
  - `Read-only file system`(`EROFS`) — 읽기 전용 루트. 앱이 로그 · 임시 파일 · PID 파일을 루트에 쓴다.
  - `Operation not permitted`(`EPERM`) — 덜어 낸 capability이거나 seccomp가 돌려보낸 오류다. Docker 기본 프로필의 거부 동작과 실험의 필터가 둘 다 이 오류를 낸다.
  - `Permission denied`(`EACCES`) — 대개 파일 권한이다. root가 아닌 uid로 바꾸었는데 파일의 소유자가 root다. 다만 1024 아래 포트를 `CAP_NET_BIND_SERVICE` 없이 여는 `bind`도 이 오류를 낸다(bind(2): "The address is protected, and the user is not the superuser" — 이 PC의 보통 사용자로 127.0.0.1의 80번을 열어 `[Errno 13] Permission denied`를 확인했다).
- **원인**: 앱이 필요로 하는 것을 적어 두지 않은 채 한꺼번에 덜어 냈다.
- **대처**: 한 번에 한 줄씩 켠다. 쓰는 경로는 tmpfs나 볼륨으로 내준다. 파일 소유권은 이미지에서 새 uid에 맞춘다. `EPERM`이면 어느 시스템 콜인지부터 본다(`strace`는 [os/31](../../os/31-os-observability-tools/2-summary.md)). `EACCES`가 포트를 여는 자리에서 났고 1024 아래 포트가 필요하면 `NET_BIND_SERVICE` 하나만 더하거나 높은 포트로 옮긴다. 오류를 없애려고 `--privileged`나 `seccomp=unconfined`로 가지 않는다(장애 2).

### 5. rootless · user namespace로 바꿨더니 볼륨 권한과 네트워크가 맞지 않는다

- **현상**: 컨테이너는 뜨는데 마운트한 디렉터리에 쓰지 못하거나, `ping`이 안 되거나, 80번 포트를 열지 못하거나, 자원 한도가 먹지 않는다.
- **보이는 형태**: 호스트에서 본 파일 소유자가 낯선 높은 번호다. 쿠버네티스에서는 `failed to set MOUNT_ATTR_IDMAP ... (maybe the filesystem used doesn't support idmap mounts on this kernel?)`.
- **원인**: uid가 매핑되므로 호스트의 파일 소유자와 컨테이너가 보는 소유자가 달라진다. Docker rootless 문서의 알려진 제한: cgroup 한도는 cgroup v2 + systemd일 때만, AppArmor와 overlay 네트워크는 지원하지 않음, `ping`과 1024 아래 포트는 따로 설정. 쿠버네티스의 user namespace 파드는 볼륨의 파일시스템이 idmap 마운트를 지원해야 하고 NFS 볼륨은 쓸 수 없다. Ubuntu 24.04에서는 실험에서 본 AppArmor 제한 때문에 rootless 도구에 프로필이 따로 필요하다(Docker rootless troubleshooting).
- **대처**: 볼륨의 소유권을 매핑된 번호에 맞춰 미리 잡는다(Docker 문서 "file ownership must be pre-arranged"). `docker info`의 Cgroup Driver가 `none`이면 한도 옵션이 무시되고 있다는 뜻이다. 지원하지 않는 기능에 기대는 워크로드는 rootful에 두되 3 ~ 6절로 굳힌다.

### 6. 검사는 깨끗했는데 침해됐다

- **현상**: 이미지 검사에서 HIGH · CRITICAL이 0건이던 서비스가 침해됐다.
- **보이는 형태**: 사고 뒤에 보니 (가) 권고가 나오기 전의 취약점이었거나 (나) 패키지 목록에 없는 바이너리였거나 (다) 취약점이 아니라 실행 설정(소켓 · privileged)이 길이었다.
- **원인**: 검사는 "목록에 있는 패키지의 알려진 취약점"만 본다(8절). `--ignore-unfixed`로 숨긴 것도 남아 있다.
- **대처**: 검사 결과를 "알려진 것이 없다"로만 읽는다. 실행 설정은 따로 점검한다(적용 2). 배포된 이미지를 주기적으로 다시 검사한다. 탈출해도 얻을 것이 적도록 2 ~ 6절을 함께 둔다.

## 핵심 문장

- 컨테이너는 호스트와 커널을 함께 쓰므로 VM만큼 분명한 보안 경계가 아니다. 격리의 세기는 설정의 묶음이 정한다.
- user namespace는 컨테이너의 uid 0을 호스트의 권한 없는 번호로 바꿔 탈출 뒤의 피해를 줄인다. 대신 권한 없는 사용자에게 커널의 권한 코드 경로를 열어 주는 면이 있다.
- capability 기본 목록과 seccomp 기본 프로필은 둘 다 허용 목록이고, no_new_privs는 `execve`로 권한이 다시 늘지 못하게 한다. `--privileged`는 이것들을 한 번에 푼다.
- Docker 소켓 · 호스트 경로 · 호스트 namespace를 넘겨주면 굳힌 설정과 상관없이 길이 열린다.
- 남의 코드를 돌릴 때는 닿는 면을 줄이는 것에 더해 닿는 대상을 바꾼다(gVisor · 경량 VM). 비용과 호환성을 내고 커널 한 겹을 산다.
- 이미지 검사는 패키지 목록을 알려진 취약점과 맞춰 보는 일이다. 실행 설정과 아직 알려지지 않은 취약점은 보지 못한다.

## 관련 주제·근거

- 선행
  - [os/28-containers-namespaces-cgroups](../../os/28-containers-namespaces-cgroups/2-summary.md) — namespace · cgroup · overlayfs · PID 1
  - [01-security-principles](../01-security-principles/2-summary.md) — 최소 권한 · 심층 방어 · fail-safe 기본값
  - `os/40-users-permissions-and-capabilities` — uid · 권한 비트 · capability의 정의(같은 묶음의 새 주제. 이 글을 쓸 때 아직 없다)
- 연결
  - [os/35-virtualization-hypervisor](../../os/35-virtualization-hypervisor/2-summary.md) — 커널까지 나누는 격리
  - [os/02-system-calls](../../os/02-system-calls/2-summary.md) · [os/01-kernel-and-user-mode](../../os/01-kernel-and-user-mode/2-summary.md) — 시스템 콜 경로, `EPERM` · `EACCES`가 나오는 층
  - [os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md) — 새어 나간 파일 디스크립터
  - [25-supply-chain-security](../25-supply-chain-security/2-summary.md) — SBOM · 서명 · 업데이트 운영
  - [24-memory-safety-exploits](../24-memory-safety-exploits/2-summary.md) — 커널 버그가 권한 상승이 되는 원리
  - [02-threat-modeling](../02-threat-modeling/2-summary.md) — "누구의 코드를 돌리나"를 먼저 묻는 법
  - [engineering-practice/08-container-image-optimization](../../engineering-practice/08-container-image-optimization/2-summary.md) — 최소 베이스 이미지
- Linux man-pages · 커널 문서
  - user_namespaces(7) — 안과 밖의 권한, capability의 범위, 매핑과 overflow ID 65534, 권한 없는 생성(3.8부터), 매핑 340줄(4.16부터) <https://man7.org/linux/man-pages/man7/user_namespaces.7.html>
  - seccomp(2) — `SECCOMP_SET_MODE_FILTER`, 상속과 `execve` 뒤 유지, `CAP_SYS_ADMIN` 또는 no_new_privs 요구와 `EACCES` <https://man7.org/linux/man-pages/man2/seccomp.2.html>
  - "No New Privileges Flag" — 3.5부터, 상속 · 끌 수 없음 · setuid와 파일 capability 무효 <https://docs.kernel.org/userspace-api/no_new_privs.html>
- Docker 문서 · 소스
  - Docker Engine security — 데몬의 공격 면, capability 허용 목록, user namespace는 기본 꺼짐 <https://docs.docker.com/engine/security/>
  - 기본 capability 14개 — moby `daemon/pkg/oci/caps/defaults.go` <https://github.com/moby/moby/blob/master/daemon/pkg/oci/caps/defaults.go>
  - bind(2) — 1024 아래 포트의 `EACCES` <https://man7.org/linux/man-pages/man2/bind.2.html>
  - Seccomp security profiles — "around 44 system calls out of 300+", 막는 호출 표 <https://docs.docker.com/engine/security/seccomp/> · 기본 프로필 `default.json`(2026-12-23에 받은 판) <https://github.com/moby/profiles/blob/main/seccomp/default.json>
  - userns-remap <https://docs.docker.com/engine/security/userns-remap/> · Rootless mode와 알려진 제한 <https://docs.docker.com/engine/security/rootless/>
  - `docker container run` — `--privileged`가 푸는 것, `--read-only`, `--security-opt no-new-privileges` <https://docs.docker.com/reference/cli/docker/container/run/> · Linux post-installation(`docker` 그룹) <https://docs.docker.com/engine/install/linux-postinstall/>
- OCI runtime-spec — `root.readonly` · `process.noNewPrivileges` · `linux.seccomp` · `maskedPaths` · `readonlyPaths` <https://github.com/opencontainers/runtime-spec/blob/main/config-linux.md>
- 쿠버네티스 문서
  - Pod Security Standards(Privileged · Baseline · Restricted) <https://kubernetes.io/docs/concepts/security/pod-security-standards/>
  - User Namespaces — `hostUsers`, idmap 마운트, NFS 제한 <https://kubernetes.io/docs/concepts/workloads/pods/user-namespaces/> · feature gate `UserNamespacesSupport`(1.33 기본 켜짐 · 1.36 stable)
  - Configure a Security Context(`allowPrivilegeEscalation` · `readOnlyRootFilesystem`) <https://kubernetes.io/docs/tasks/configure-pod-container/security-context/> · RuntimeClass <https://kubernetes.io/docs/concepts/containers/runtime-class/>
- 샌드박스 런타임
  - gVisor README · Security Model · Platform Guide · Performance Guide <https://github.com/google/gvisor> <https://gvisor.dev/docs/architecture_guide/security/>
  - Kata Containers README <https://github.com/kata-containers/kata-containers> · Firecracker design 문서 <https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md>
  - bubblewrap README("Sandbox security") <https://github.com/containers/bubblewrap>
- 취약점 · 권고
  - NVD CVE-2019-5736(runc, CVSS 3.1 8.6) <https://nvd.nist.gov/vuln/detail/CVE-2019-5736> · CVE-2022-0185(커널 파일시스템 컨텍스트, 8.4) <https://nvd.nist.gov/vuln/detail/CVE-2022-0185>
  - runc 보안 권고 — GHSA-xr7r-f8xq-vfvv(CVE-2024-21626) · GHSA-9493-h29p-rfm2(CVE-2025-31133) · GHSA-qw9x-cqr3-wc7r(CVE-2025-52565) · GHSA-cgrx-mc8f-2prm(CVE-2025-52881) <https://github.com/opencontainers/runc/security/advisories>
- NIST SP 800-190 "Application Container Security Guide"(2017-09) 2.2 · 3.4 · 3.5.2절 <https://doi.org/10.6028/NIST.SP.800-190>
- Ubuntu — 24.04 릴리스 노트 "Unprivileged user namespace restrictions" <https://discourse.ubuntu.com/t/39890> · 블로그 "Restricted unprivileged user namespaces are coming to Ubuntu 23.10" <https://ubuntu.com/blog/ubuntu-23-10-restricted-unprivileged-user-namespaces>
- Trivy README · 취약점 스캐너 문서 <https://github.com/aquasecurity/trivy>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64, 권한 없는 사용자, 2026-12-23)
  - 프로필 없는 프로세스: `unshare -U`의 overflow ID 65534와 빈 `uid_map`, `unshare -Ur`의 `EPERM`(AppArmor의 user namespace 제한). 프로필이 붙은 프로세스: `unshare -Ur --uts`에서 uid 0 · `CapEff` 전부 · namespace 안의 hostname 바꾸기는 되고, 호스트의 hostname과 시각 바꾸기는 거절
  - `setpriv --no-new-privs`로 setuid 프로그램의 effective uid가 오르지 않음
  - C로 건 seccomp BPF 필터 — no_new_privs 없이는 `EACCES`, 필터 뒤 `unshare`가 `EPERM`, `execve` 뒤에도 유지
  - 돌리지 않은 것: Docker · 쿠버네티스 · gVisor · Trivy의 명령(문서의 뜻만 옮겼다)
