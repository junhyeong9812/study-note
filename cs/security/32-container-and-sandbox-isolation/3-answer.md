# security/32-container-and-sandbox-isolation — 정답

## 정답

### 1. 컨테이너가 VM만큼의 경계가 아닌 까닭과 네 갈래

- 컨테이너는 호스트와 **커널 하나를 함께 쓴다**. 앱의 시스템 콜이 그대로 호스트 커널에 닿으므로 커널 버그 하나가 호스트 전체로 이어진다. 또 컨테이너는 저마다 다른 capability와 권한으로 띄워질 수 있어 격리의 세기가 설정에 달려 있다(NIST SP 800-190 2.2절).
- 네 갈래와 막는 수단:
  - (가) 커널의 시스템 콜 — 닿는 면을 줄이거나(seccomp · capability) 닿는 대상을 바꾼다(샌드박스 런타임).
  - (나) 런타임(runc 등)의 취약점 — 설정으로 못 막는다. 런타임을 올린다. user namespace가 탈출 뒤의 피해를 줄인다.
  - (다) 넘겨받은 것(`--privileged` · 호스트 경로 · Docker 소켓 · 남는 capability) — 넘기지 않는다.
  - (라) 이미지 안의 내용 — 실행 전에 이미지 검사로 본다.
- 수단이 다른 까닭: (가)는 커널의 결함, (나)는 컨테이너를 만드는 코드의 결함, (다)는 운영자가 스스로 연 문, (라)는 들여온 내용물이다. 결함이 있는 자리가 달라서 한 장치가 다른 갈래를 대신하지 못한다.

### 2. 세 가지 꼴과 `USER`의 차이

| 꼴 | 데몬 | 컨테이너의 uid 0 |
|---|---|---|
| rootful(기본) | 호스트 root | 호스트 uid 0 |
| `userns-remap` | 호스트 root | `/etc/subuid`의 높은 번호 |
| rootless | 보통 사용자 | 그 사용자의 subuid 구간 |

- `USER`는 프로세스의 uid를 낮춘다. 컨테이너 안에서도 root가 아니다.
- user namespace는 uid 0조차 호스트의 0이 아니게 한다. 안에서는 root로 보이지만 탈출해도 호스트에서는 권한 없는 번호다.
- `USER`가 더 값싸고 먼저 할 일이다. user namespace는 root로 돌아야 하는 프로세스와 탈출 뒤의 피해를 위한 층이다.

### 3. 매핑 없는 user namespace와 Ubuntu의 제한

- `id`는 `uid=65534(nobody) gid=65534(nogroup)`을 보여 줬다. 매핑이 없는 ID는 overflow ID(기본 65534)로 보이기 때문이다. `uid_map`은 비어 있었다.
- 프로필 없는 프로세스의 `unshare -Ur`는 `write failed /proc/self/uid_map: Operation not permitted`로 실패했다. Ubuntu 24.04는 AppArmor로 권한 없는 user namespace를 제한한다 — 프로필 없는 프로그램은 namespace를 만들 수는 있지만 그 안에서 capability를 쓰지 못한다(`kernel.apparmor_restrict_unprivileged_userns = 1`). 매핑을 쓰는 데 필요한 capability가 거부된 것이다.
- 같은 호스트에서도 프로필이 붙은 셸에서는 매핑이 됐고(`uid_map`이 `0 1000 1`, `CapEff` 전부 켜짐) namespace 안의 hostname을 바꿀 수 있었다. 그래도 호스트의 hostname과 시각은 바꾸지 못했다 — capability는 자기 user namespace가 소유한 자원에만 통한다.
- 맞바꿈: user namespace는 탈출 뒤의 피해를 줄이지만, 권한 없는 사용자에게 평소 root만 닿던 커널 코드를 열어 준다. CVE-2022-0185가 그 꼴이었다(권한 없는 user namespace가 켜져 있으면 권한 없는 로컬 사용자가 권한을 올릴 수 있었다). 배포판은 그 면을 좁히려고 제한을 둔 것이다.

### 4. 허용 목록과 `--privileged`

- 허용 목록이면 적은 것만 주어진다. 커널에 새 capability가 생겨도 목록에 넣기 전에는 컨테이너에 주어지지 않는다. 거부 목록이었다면 새로 생긴 것이 저절로 열린다.
- Docker는 14개만 남긴다. `CAP_SYS_ADMIN` · `CAP_SYS_MODULE` · `CAP_SYS_PTRACE` · `CAP_SYS_TIME` 같은 것은 기본으로 없다. 그래서 rootful 컨테이너의 root도 호스트의 root보다 할 수 있는 일이 적다.
- `--privileged`가 더 푸는 것: 기본 seccomp 프로필 · 기본 AppArmor 프로필 · SELinux 프로세스 라벨을 끄고, 호스트의 장치 전부에 접근하게 하고, `/sys`와 cgroup 마운트를 읽기-쓰기로 만든다. capability 한 층이 아니라 여러 층을 한 번에 되돌린다.

### 5. no_new_privs와 setuid 프로그램

- 실험에서 보통 때는 `Uid: 1000 0 0 0`(effective uid가 0)이었고, no_new_privs를 켠 뒤에는 `Uid: 1000 1000 1000 1000`이었다. setuid 비트가 uid를 바꾸지 못했다.
- 이 비트는 `fork` · `clone` · `execve`를 거쳐 상속되고 끌 수 없다. 파일 capability도 permitted 집합에 더해지지 않는다.
- 막지 못하는 것: `execve`를 거치지 않는 권한 변경이다. 이미 권한이 있는 프로세스는 `setuid(2)`를 부를 수 있다.

### 6. seccomp를 따로 두는 까닭과 no_new_privs 전제

- capability는 "권한이 필요한 일"을 막는다. 커널 버그는 권한 없이 부를 수 있는 시스템 콜에도 있다. seccomp는 부를 수 있는 시스템 콜 자체를 줄여 커널에 닿는 면을 좁힌다. Docker 기본 프로필이 `keyctl`(커널 키링은 namespace로 나뉘지 않음) · `io_uring_*`(탈출에 쓰일 수 있는 취약점)을 막는 것이 그 예다.
- 두 층은 이어져 있기도 하다. 기본 프로필은 `mount` · `unshare` 등을 `CAP_SYS_ADMIN`이 있을 때만 허용한다. capability를 더하면 프로필도 따라 열린다.
- 전제의 까닭: 권한 없는 프로세스가 악의적인 필터(예: `setuid(2)`가 실제로는 아무것도 하지 않고 0을 돌려주게 하는 필터)를 건 뒤 setuid 프로그램을 실행하면 그 권한 있는 프로그램을 속일 수 있다. no_new_privs가 켜져 있으면 그 뒤의 `execve`가 권한을 주지 않으므로 속일 대상이 없다. 그래서 `CAP_SYS_ADMIN`이 없으면 이 비트가 먼저여야 하고, 아니면 `EACCES`다(실험의 2 · 3번 줄).

### 7. 샌드박스 런타임이 바꾸는 것과 대가

- runc: 앱의 시스템 콜이 (프로필이 거른 뒤) 호스트 커널에 그대로 닿는다.
- gVisor: 앱은 Go로 쓴 사용자 공간 커널 Sentry만 부른다. 호스트 커널에는 Sentry가 내는 줄인 시스템 콜만 닿는다.
- Kata · Firecracker: 앱은 VM 안의 게스트 커널만 부른다. 호스트에는 VMM과 KVM이 닿는다. Firecracker는 그 VMM 프로세스를 다시 seccomp와 jailer로 묶는다.
- 대가: 비용과 호환성이다. 샌드박스를 드나드는 전환이 비교적 비싸고, platform마다 성능 · 호환성 · 보안의 맞바꿈이 다르다.
- 낼 만한 워크로드: 남의 코드를 돌리는 곳(제출물 채점 · CI의 빌드 스크립트 · 플러그인 · 여러 테넌트). 허용한 시스템 콜 가운데 하나의 버그로 끝나는 구조를 피하려는 것이다. 우리 팀의 서비스는 대개 굳힌 runc로 충분하다(해석).
- 한계: 샌드박스 안에 넘겨준 데이터와 네트워크는 여전히 안의 코드 손에 있다.

### 8. 이미지 검사의 결과가 말하는 것

- 말해 주는 것: 검사 도구가 **목록으로 잡은** OS 패키지 · 언어 의존성 가운데, 검사한 날의 권고 데이터베이스 기준으로 HIGH · CRITICAL에 해당하는 알려진 취약점이 없다.
- 말해 주지 않는 것:
  - 목록에 잡히지 않은 것(패키지 관리자 밖에서 넣은 바이너리 등)과 아직 권고가 없는 취약점. Trivy는 미탐을 얼마간 받아들이고 오탐을 줄이는 쪽이라고 밝힌다.
  - `--ignore-unfixed`로 숨긴, 수정판이 없는 취약점.
  - 실행 설정 — 어떤 capability · 마운트 · 소켓과 함께 도는가.
  - 내일 공개될 취약점. 이미지는 그대로여도 데이터베이스가 자라므로 다시 검사해야 한다.

### 9. Docker 소켓을 넘겨받은 컨테이너

- 소용없었던 까닭: Docker 데몬은 (rootless가 아니면) root로 돈다. 소켓으로 API를 부를 수 있는 쪽은 호스트의 `/`를 마운트한 컨테이너를 **새로 띄울 수 있다**. 침해된 컨테이너 자신의 capability와 seccomp는 그 새 컨테이너에 걸리지 않는다. 소켓에 접근할 수 있다는 것은 호스트 root와 같다("The `docker` group grants root-level privileges to the user").
- 네 갈래로는 (다) 넘겨받은 것이다. 커널이나 런타임의 결함이 아니라 운영자가 연 문이다.
- 바꿀 것: 소켓을 넘기지 않는다. 이미지 빌드가 목적이면 데몬 없이 빌드하는 도구나 rootless 데몬을 쓴다. 넘겨야 한다면 그 컨테이너를 호스트 root와 같은 신뢰 등급으로 다루고 바깥에 노출하지 않는다.

### 10. 굳힌 뒤 앱이 뜨지 않을 때

- `Read-only file system`(`EROFS`) — 읽기 전용 루트. 앱이 로그 · 임시 파일 · PID 파일을 루트에 쓴다. 쓰는 경로를 tmpfs나 볼륨으로 내준다.
- `Operation not permitted`(`EPERM`) — 덜어 낸 capability이거나 seccomp가 돌려보낸 오류다. 어느 시스템 콜인지부터 본다.
- `Permission denied`(`EACCES`) — 대개 파일 권한이다. root가 아닌 uid로 바꾸었는데 파일의 소유자가 root다. 이미지에서 소유권을 맞춘다. 포트를 여는 자리에서 났다면 1024 아래 포트를 capability 없이 연 것이다 — `NET_BIND_SERVICE` 하나만 더하거나 높은 포트로 옮긴다.
- 푸는 순서: 한꺼번에 켜지 말고 한 줄씩 켜서 어느 줄이 깨뜨리는지 가른다.
- 하지 말아야 할 것: 오류를 없애려고 `--privileged`나 `seccomp=unconfined`로 가는 것. 한 층이 아니라 여러 층을 한 번에 푼다.
