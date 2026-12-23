# os/40-users-permissions-and-capabilities — 정답

## 정답

### 1. status의 Uid 네 숫자

- 차례는 real · effective · saved set-user-ID · filesystem UID다(proc_pid_status(5)).
- `1000 0 0 0`은 "uid 1000인 사용자가 띄웠고, 지금 root의 신원으로 일하는" 프로세스다.
- 커널이 권한을 정할 때 쓰는 것은 effective UID다. 리눅스에서 파일 권한 검사는 filesystem UID를 쓰는데, effective UID가 바뀌면 커널이 같은 값으로 따라 바꾸므로 보통 둘은 같다(credentials(7)).
- real UID는 "누구의 프로세스인가"를 남긴다. 신원을 빌려 일하는 동안에도 원래 주인을 알 수 있어야 한다. `sudo`가 호출자를 real UID로 판단하는 것이 그 쓰임이다.
- saved set-user-ID는 실행될 때의 effective UID 사본이다. 프로그램이 effective UID를 real로 내렸다가 saved 값으로 되돌릴 수 있게 한다.
- `fork`한 자식은 부모의 ID를 그대로 물려받는다. `execve`는 real ID와 보조 그룹을 그대로 두고, effective와 saved는 (setuid 비트가 있으면) 바꿀 수 있다.

### 2. 소유자 칸과 디렉터리의 r · x

- `077` 파일의 `cat`은 `Permission denied`다.
  - 커널은 소유자 · 그룹 · 그 밖 세 묶음 가운데 **하나만** 쓴다. 프로세스가 소유자면 소유자 칸에서 끝난다.
  - 소유자 칸이 `---`이므로 그 밖 칸이 `rwx`여도 거부된다.
- 디렉터리 `400`(`r`만)
  - `ls 디렉터리`는 이름 `known`을 보여 준다. `r`은 이름 목록을 읽는 권한이다.
  - `cat 디렉터리/known`은 실패한다. 그 아래 이름으로 들어가는 search 권한(`x`)이 없다.
- 디렉터리 `100`(`x`만)
  - `ls 디렉터리`는 실패한다. 목록을 읽는 `r`이 없다.
  - `cat 디렉터리/known`은 성공한다. 이름을 알면 `x`만으로 들어간다.
- 정리 글의 실험 A · C가 이 결과다.

### 3. 지우기는 디렉터리의 일

- 파일을 지우는 것은 디렉터리에서 이름을 지우는 일이다. 그래서 파일의 `w`가 아니라 **디렉터리의 `w`**가 정한다. 디렉터리에 `w`(와 `x`)가 있으면 `444` 파일도 지워진다(실험 C2).
- `/tmp`에는 sticky 비트(`1000`)가 붙어 있다. sticky 디렉터리에서는 파일의 소유자 · 디렉터리의 소유자 · 특권 프로세스만 그 파일을 지우거나 이름을 바꾼다(inode(7)).
- sticky가 없다면 누구나 쓸 수 있는 디렉터리에서 누구나 남의 파일을 지울 수 있다. sticky 비트는 그 구멍을 막는다.

### 4. umask 계산과 상속

- 계산은 `mode & ~umask`다.
  - 파일: `0666 & ~027 = 0640`(`rw-r-----`).
  - 디렉터리: `0777 & ~027 = 0750`(`rwxr-x---`).
- umask는 프로세스마다 하나이고, `fork`로 자식에게 물려지며 `execve`로 바뀌지 않는다(umask(2)).
- 그래서 스크립트가 만드는 파일의 권한은 스크립트를 띄운 쪽의 umask가 정한다. 내 셸의 umask와 배포 도구 프로세스의 umask가 다르면 같은 스크립트가 다른 권한의 파일을 만든다.
- 고칠 때는 파일을 만드는 쪽에서 권한을 명시한다. umask를 넓히면 그 프로세스가 만드는 다른 파일도 함께 열린다.

### 5. setuid 비트

- `/usr/bin/passwd`는 root 소유이고 set-user-ID 비트(`-rwsr-xr-x`)가 있다. 이 비트가 있으면 `execve` 때 effective UID가 파일 소유자(root)로 바뀐다(execve(2)).
- 도는 동안 real UID는 사용자 그대로(예: 1000), effective UID는 0이다. 정리 글의 실험에서 `Uid: 1000 0 0 0`이었다.
- 커널이 비트를 무시하는 경우(execve(2))
  - 호출한 스레드에 `no_new_privs`가 켜져 있다.
  - 파일이 `nosuid`로 마운트된 파일 시스템에 있다.
  - 호출한 프로세스가 ptrace로 추적되고 있다.
  - 스크립트(`#!` 파일)에 붙은 비트.
- `LD_PRELOAD`를 지우는 까닭: 환경 변수는 실행한 사용자가 정한다. 그대로 두면 사용자가 자기 라이브러리를 root의 신원으로 도는 프로그램에 끼워 넣을 수 있다. real과 effective ID가 다르면 동적 링커가 보안 실행 모드로 들어가 이런 변수를 지운다(ld.so(8)).

### 6. capability를 쪼갠 까닭과 세 집합

- 전통 유닉스는 effective UID가 0이면 권한 검사를 전부 건너뛴다. 80번 포트 하나가 필요한 서비스도 root 전체를 받아야 한다. 뚫렸을 때 내주는 것이 커진다.
- capability는 그 힘을 따로 켜고 끄는 단위로 나눈 것이다. 필요한 조각(`CAP_NET_BIND_SERVICE`)만 줄 수 있다.
- 세 집합
  - **effective**: 커널이 권한 검사에 실제로 쓰는 집합이다.
  - **permitted**: effective가 될 수 있는 한계다.
  - **bounding**: `execve` 때 파일에서 얻을 수 있는 capability의 상한이다. 식에서 `F(permitted) & P(bounding)`으로 걸린다.
- real · effective · saved UID 가운데 0이 있다가 셋 다 0이 아니게 되면 permitted · effective · ambient 집합이 모두 비워진다(capabilities(7)). `setuid()`로 내려온 서비스는 `CAP_NET_BIND_SERVICE`도 잃었으므로 80번 포트를 열지 못한다.
- 그래서 포트는 내려오기 전에 열거나, 내려온 뒤에도 남게 capability를 따로 준다(적용 2).

### 7. no_new_privs 아래의 세 실행

- (a) `passwd`: 실행은 되지만 effective UID가 바뀌지 않는다. 실험에서 `Uid: 1000 1000 1000 1000`, capability 0이었다. root가 아니므로 암호 파일을 고치지 못한다.
- (b) `sudo`: `The "no new privileges" flag is set, which prevents sudo from running as root.`로 실패한다. `sudo`도 setuid root 바이너리이기 때문이다.
- (c) `ping`: 파일 capability가 permitted에 더해지지 않아 RAW 소켓을 못 연다(`socket: Operation not permitted`).
- 끌 수 없다. 켜면 `fork` · `clone` · `execve`로 물려지고 되돌리는 길이 없다(커널 문서 no_new_privs).
- 막지 않는 것: `execve`를 거치지 않는 변화다. 알맞은 특권이 이미 있는 태스크는 여전히 `setuid(2)`를 부를 수 있다. 이 비트는 "지금 가진 것보다 늘지 않게"이지 "지금 가진 것을 빼앗기"가 아니다.

### 8. seccomp가 묻는 것

- root여도 막힌다. 필터가 정한 처분대로 errno를 받거나(`SECCOMP_RET_ERRNO`) SIGSYS로 죽는다(`SECCOMP_RET_KILL_PROCESS`, 실험에서 exit 159).
- 권한 비트와 capability는 "이 **신원**이 이 동작을 해도 되나"를 묻는다. seccomp는 신원과 무관하게 "이 **시스템 콜**(번호와 인자)이 들어와도 되나"를 묻는다. 그래서 capability를 더 주어도 풀리지 않는다.
- 필터는 포인터를 따라가지 못하고 인자 값만 본다. `open`의 경로는 포인터 뒤의 문자열이라 필터가 내용을 볼 수 없다. 경로로 가르는 일은 권한 비트나 LSM의 몫이다.
- `no_new_privs`를 먼저 켜야 하는 까닭: 필터는 `execve` 뒤에도 남는다. 특권 없는 프로세스가 악의적인 필터(예: `setuid(2)`를 실제로 부르지 않고 성공한 척 0을 돌려주는 필터)를 걸고 setuid 프로그램을 실행하면 그 프로그램을 속일 수 있다. `no_new_privs`가 켜져 있으면 그 뒤에 실행한 프로그램이 특권을 얻지 못하므로 속여도 얻을 것이 없다(seccomp(2)). 켜지 않으면 `EACCES`다.

### 9. root도 못 여는 파일

- 있을 수 있다.
- 권한 비트는 임의 접근 제어(DAC)다. 접근을 줄지를 **소유자**가 정한다. root는 `CAP_DAC_OVERRIDE`로 이 검사를 건너뛴다.
- 강제 접근 제어(MAC)는 결정의 일부를 **관리 주체**가 정하고 소유자가 뒤집지 못한다. SELinux · AppArmor 같은 LSM이 이것을 한다.
- 파일 접근에서 커널은 권한 비트와 capability 검사를 먼저 하고, 통과한 뒤에 LSM 훅(`security_inode_permission`)을 부른다(fs/namei.c). 비트가 허용했거나 root가 비트를 건너뛰었어도 정책이 거부하면 열리지 않는다.
- 반대는 안 된다. 비트가 거부한 것을 LSM이 되살리지는 못한다.
- seccomp 필터가 `open` 계열을 막아도 같은 결과가 난다. 이것도 신원을 보지 않는다.

### 10. 일반 사용자로 바꾼 뒤의 두 고장

- ① 80번 포트 — **capability 층**이다.
  - 1024 미만 포트의 bind에는 `CAP_NET_BIND_SERVICE`가 필요하다. root일 때는 capability가 전부 있어 드러나지 않았다.
  - 확인: 서비스 프로세스의 `/proc/<pid>/status`에서 `Uid`와 `CapEff`를 본다.
- ② 설정 파일 — **권한 비트 층**(또는 LSM)이다.
  - root는 `CAP_DAC_OVERRIDE`로 비트를 건너뛰었으므로 문제가 없었다. 이제 비트가 일한다.
  - 파일이 `rw-r--r--`여도 위쪽 디렉터리 어딘가에 그 계정의 `x`가 없으면 `EACCES`다. 또는 계정이 걸리는 칸(소유자 · 그룹)에 권한이 없다.
  - 확인: `namei -l <경로>`로 마디마다 보고, 프로세스의 `Uid` · `Groups`를 본다. 둘 다 맞으면 LSM 프로필(`/proc/<pid>/attr/current`)을 본다.
- ①을 푸는 세 길
  - 서비스 관리자가 capability 하나만 준다(`AmbientCapabilities=CAP_NET_BIND_SERVICE`). 값: 서비스 관리자 설정에 묶인다.
  - 실행 파일에 capability를 붙인다(`setcap`). 값: 그 파일을 실행할 수 있는 누구에게나 주어지고, 런타임 바이너리에 붙이면 그 런타임으로 도는 프로그램 전부가 받는다.
  - 앱은 높은 포트에서 듣고 앞에서 넘겨준다. 값: 구성 요소가 하나 는다. 대신 앱에는 capability가 필요 없다.
- root로 되돌리면 포트 하나를 위해 나머지 capability 40개를 함께 준다.
