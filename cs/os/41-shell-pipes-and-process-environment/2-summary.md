# os/41-shell-pipes-and-process-environment — 셸은 fork와 exec 사이에서 fd · 환경 · 프로세스 그룹을 맞춰 놓고, 터미널은 그 그룹 단위로 키 입력과 끊김을 전한다 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.\
[05-fork-exec-wait](../05-fork-exec-wait/2-summary.md)는 fork와 exec가 나뉘어 있어 그 사이에 fd를 바꿀 수 있다고 했다.\
[21-files-and-descriptors](../21-files-and-descriptors/2-summary.md)는 fd 표를, [30-ipc](../30-ipc/2-summary.md)는 파이프를, [06-signals](../06-signals/2-summary.md)는 시그널을 따로 다뤘다.\
여기서는 그 넷을 날마다 조합해 쓰는 프로그램인 **셸**의 눈으로 한 줄에 놓는다. 여기에 앞 주제들에 정의가 없던 세션 · 프로세스 그룹 · 제어 터미널 · SIGHUP · 환경 변수를 더한다.\
뒤로는 [31-os-observability-tools](../31-os-observability-tools/2-summary.md)의 `ps` 열 읽기와, 서버 프로그램을 터미널에서 떼어 서비스 관리자에 맡기는 [45-linux-service-management](../45-linux-service-management/2-summary.md)로 이어진다.\
셸의 문법(인용 · 확장 · 종료 상태 · 엄격 모드)은 이 글의 범위가 아니다. `languages/shell` 묶음과 [issue/shell](../../../issue/shell/README.md)의 카드가 맡는다.

터미널에 `sort access.log | uniq -c > out.txt 2>&1 &` 한 줄을 친다.\
프로그램 `sort`와 `uniq`는 파이프도, 파일 `out.txt`도, 백그라운드도 모른다. 둘 다 fd 0에서 읽고 fd 1에 쓸 뿐이다.\
누군가 두 프로그램이 뜨기 전에 fd를 이어 놓고, Ctrl+C가 누구에게 갈지 정해 놓아야 한다. 그 누군가가 셸이다.

쉬운 예: 공연장의 무대 감독이다.
- 배우(프로그램)는 "내 앞 마이크에 말한다"만 안다. 마이크가 어느 스피커에 꽂혔는지는 감독이 막이 오르기 전에 정한다(리다이렉션 · 파이프).
- 감독은 배우에게 쪽지 묶음을 건넨다. 배우는 받은 사본을 고쳐 써도 감독의 원본은 그대로다(환경 변수).
- 한 장면에 서는 배우들은 한 조다. 객석의 신호(박수 · 야유)는 지금 무대에 선 조에게만 간다(프로세스 그룹 · 포그라운드).
- 공연장 문이 닫히면 감독이 남은 조들에게 철수를 알린다(SIGHUP).

똑같은 구조다.\
셸은 명령마다 `fork`로 자식을 만들고, `exec` 전에 자식의 fd 표와 프로세스 그룹을 맞춘 뒤 프로그램으로 갈아 끼운다.

```text
  터미널(pty) ── 세션 ─┬─ 프로세스 그룹 A: 셸 (세션 리더)
                      ├─ 프로세스 그룹 B: sort | uniq    <- 작업 하나 = 그룹 하나
                      └─ 프로세스 그룹 C: 다른 백그라운드 작업

  셸이 자식마다 하는 일
     fork ─> [자식] setpgid · 파이프 끝과 파일을 dup2 로 fd 0/1/2 에 · 안 쓰는 fd 닫기 ─> execve(프로그램, 인자, 환경)
     [부모] 파이프 끝 닫기 · (포그라운드면) 터미널을 그 그룹에 넘기기 · wait
```

실무 예:
- SSH가 끊기자 돌려 두던 배치가 함께 죽었다.
- `cmd 2>&1 > err.log`로 돌렸는데 오류가 파일에 없다.
- 셸에서는 되는 스크립트가 서비스로 띄우면 "명령을 찾을 수 없다"로 죽는다. 환경이 다르다.

## 동작·원리

### 명령 한 줄이 프로세스가 되기까지

- 셸은 명령 이름을 함수 → 내장 명령(builtin) → `$PATH`의 실행 파일 차례로 찾는다. 찾지 못하면 종료 상태 127이다(Bash 매뉴얼 3.7.2).
- 실행 파일이면 셸은 **따로 떨어진 실행 환경**에서 띄운다(Bash 매뉴얼 3.7.2). 리눅스에서는 자식 프로세스를 만들어 `execve`하는 것이다. 05번의 시간표 그대로다.
- 자식이 물려받는 것은 열린 파일 · 작업 디렉터리 · umask · export된 변수다. 셸이 무시하는 시그널도 무시된 채 넘어간다. 그렇게 띄운 명령은 셸의 실행 환경을 바꾸지 못한다(Bash 매뉴얼 3.7.3).
  - *내장 명령*: 셸 프로세스 안에서 도는 명령이다. 자식을 만들지 않는다.
- `cd`가 내장 명령인 까닭이 이것이다. 작업 디렉터리는 프로세스마다 하나라서, 자식 프로세스에서 바꾸면 셸의 것은 그대로다. POSIX도 `cd`는 현재 셸 실행 환경을 바꾸므로 내장으로 둔다고 적는다(POSIX cd, RATIONALE).
- 괄호로 묶은 명령 · 명령 치환 · `&`로 띄운 명령 · 파이프라인의 각 칸은 *서브셸*에서 돈다. 서브셸은 셸 프로세스의 사본이고, 거기서 바꾼 것은 셸에 돌아오지 않는다(Bash 매뉴얼 3.7.3).

### 리다이렉션 — fd 표의 칸을 바꿔 끼운다

```text
  cmd > out.txt 2>&1          자식의 fd 표 (execve 전)
                              처음        open 뒤       dup2(3,1) · close(3)    dup2(1,2)
     0 ─ 터미널                0 터미널    0 터미널       0 터미널                 0 터미널
     1 ─ 터미널                1 터미널    1 터미널       1 out.txt               1 out.txt
     2 ─ 터미널                2 터미널    2 터미널       2 터미널                 2 out.txt
                                         3 out.txt
```

- 리다이렉션은 셸이 **명령을 실행하기 전에** 처리한다. 파일을 열고, 그 fd를 원하는 번호로 복제하고, 임시 번호를 닫는다(Bash 매뉴얼 3.6, 아래 실험).
- 프로그램은 이 일을 모른다. 셸은 리다이렉션으로 알아본 낱말(숫자 · 연산자 · 파일 이름)을 따로 떼어 두고, 남은 낱말만 명령 이름과 인자로 삼는다(Bash 매뉴얼 3.7.1 · POSIX 셸 2.9.1).
- 쓰는 시스템 콜은 `dup2(oldfd, newfd)`다. `newfd`가 `oldfd`와 **같은 열린 파일 기술(open file description)**을 가리키게 한다. 둘은 파일 오프셋과 상태 플래그를 함께 쓴다(dup(2)). 열린 파일 기술은 21번에서 정의했다.
- 리다이렉션이 여럿이면 **왼쪽부터 차례로** 처리한다(Bash 매뉴얼 3.6 · POSIX 셸 2.7). 그래서 두 줄의 뜻이 다르다.
  - `> out.txt 2>&1`: fd 1을 파일로 바꾼 뒤, fd 2를 "지금의 fd 1"(파일)로 복제한다. 둘 다 파일이다.
  - `2>&1 > out.txt`: fd 2를 "지금의 fd 1"(터미널)로 복제한 뒤, fd 1만 파일로 바꾼다. 오류는 터미널로 간다.
  - 흔한 오해: `2>&1`은 "fd 2를 fd 1에 **묶는다**". 묶지 않는다. 그 순간 fd 1이 가리키던 것을 **복사**할 뿐이라, 뒤에 fd 1을 바꿔도 fd 2는 따라가지 않는다.
- 같은 파일을 두 번 여는 `> f 2> f`는 `> f 2>&1`과 다르다. 열린 파일 기술이 둘이라 오프셋도 둘이고, 서로의 출력을 덮어쓴다(아래 실험 A3).

### 실험: 리다이렉션의 시스템 콜과 차례

(실험, 리눅스 7.0 · Ubuntu 24.04 · bash 5.2.21 · strace 6.8 · 메시지는 `LC_ALL=C`, 2026-12-23 — A1은 자식 프로세스의 줄 발췌 · `==` 줄은 돌린 명령을 적은 것 · `<dir>`는 실험 디렉터리를 가린 것)

```text
== A1. strace -f bash -c '/bin/ls /nonexistent > out.txt 2>&1'
593273 openat(AT_FDCWD, "out.txt", O_WRONLY|O_CREAT|O_TRUNC, 0666) = 3
593273 dup2(3, 1)                       = 1
593273 close(3)                         = 0
593273 dup2(1, 2)                       = 2
593273 execve("/bin/ls", ["/bin/ls", "/nonexistent"], 0x63fddf330700 /* 73 vars */) = 0
== A2. bash -c 'readlink /proc/self/fd/1 /proc/self/fd/2' > o1.txt 2>&1 ; cat o1.txt
<dir>/o1.txt
<dir>/o1.txt
== 같은 명령을 2>&1 > o2.txt 로 ; cat o2.txt
<dir>/o2.txt
pipe:[2238698]
== A3. bash -c 'echo aaaaaaaa; echo bb >&2' > f 2> f ; cat f
bb
aaaaa
== 같은 명령을 > f 2>&1 로 ; cat f
aaaaaaaa
bb
```

- A1: 자식은 `execve` 전에 `open` → `dup2(3, 1)` → `close(3)` → `dup2(1, 2)`를 했다. `ls`가 받은 인자는 두 개뿐이다(`73 vars`는 함께 넘긴 환경 문자열의 수다).
- A2: 두 줄은 차례로 fd 1 · fd 2가 가리키는 곳이다. 실험의 표준 출력은 파이프였다. `2>&1`을 먼저 쓰자 fd 2는 그 파이프를 복사했고 파일로 가지 않았다. A3: 두 번 연 쪽은 `bb`가 오프셋 0에 다시 쓰여 첫 줄의 앞 세 바이트를 덮었다.

### 파이프라인 — 파이프 하나에 자식 둘, 그리고 닫기

- 셸은 파이프라인의 각 명령을 **자기만의 서브셸**(따로 떨어진 프로세스)에서 띄우고, 앞 명령의 표준 출력을 파이프로 뒤 명령의 표준 입력에 잇는다(Bash 매뉴얼 3.2.3). 예외로 `lastpipe` 옵션을 켰고 작업 제어가 꺼져 있으면 마지막 칸은 셸 안에서 돌 수 있다(같은 절). 파이프 자체의 동작(버퍼 · EOF · SIGPIPE)은 30번이다.
- 파이프를 잇는 일은 각 명령의 리다이렉션보다 **먼저** 한다(Bash 매뉴얼 3.2.3 · POSIX 셸 2.9.2). 그래서 `a 2>&1 | b`에서 `2>&1`이 복사하는 "지금의 fd 1"은 이미 파이프다.
- 셸은 `&`로 띄우지 않은 파이프라인의 명령이 모두 끝나기를 기다린다. 종료 상태는 `pipefail`을 켜지 않았다면 **마지막** 명령의 것이다(Bash 매뉴얼 3.2.3). 앞 칸의 실패가 가려지는 문제는 [issue/shell/exit-status-semantics](../../../issue/shell/exit-status-semantics/2-summary.md)가 다룬다.
- 부모(셸)는 자식을 만든 뒤 파이프의 두 끝을 **닫아야** 한다. 쓰기 끝이 하나라도 열려 있으면 읽는 쪽에 EOF가 오지 않는다(30번의 EOF 규칙).

아래는 셸이 `echo hello | wc -c`를 띄울 때 하는 일을 C로 옮긴 것이다(오류 처리는 줄였다).

```c
int p[2];
pid_t pgid = 0;
char *left[]  = { "echo", "hello", NULL };
char *right[] = { "wc", "-c", NULL };
char **cmd[]  = { left, right };

pipe2(p, O_CLOEXEC);
for (int i = 0; i < 2; i++) {
    pid_t pid = fork();
    if (pid == 0) {                              /* 자식 */
        setpgid(0, pgid);                        /* 첫 자식이면 새 그룹, 아니면 그 그룹에 */
        dup2(i == 0 ? p[1] : p[0], i == 0 ? STDOUT_FILENO : STDIN_FILENO);
        execvp(cmd[i][0], cmd[i]);               /* p[0], p[1] 은 O_CLOEXEC 라 여기서 닫힌다 */
        perror("execvp"); _exit(127);
    }
    if (i == 0) pgid = pid;                      /* 그룹 ID = 첫 자식의 PID */
    setpgid(pid, pgid);                          /* 부모도 같은 호출을 한다(경쟁 방지) */
    fprintf(stderr, "child %d: pid=%d pgid=%d\n", i, (int)pid, (int)getpgid(pid));
}
close(p[0]); close(p[1]);                        /* 부모가 쓰기 끝을 열어 두면 wc 가 EOF 를 못 본다 */
/* 대화형 셸이라면 여기서 tcsetpgrp(tty_fd, pgid) 로 터미널을 이 그룹에 넘긴다 */
int status;
while (waitpid(-pgid, &status, 0) > 0) { }
fprintf(stderr, "shell pid=%d pgid=%d\n", (int)getpid(), (int)getpgrp());
```

(실험, 리눅스 7.0 · gcc 13.3 · x86-64, 2026-12-23)

```text
child 0: pid=605411 pgid=605411
child 1: pid=605412 pgid=605411
6
shell pid=605410 pgid=605410
```

- 두 자식이 한 그룹(605411)에 들어갔고 띄운 쪽은 다른 그룹이다. `setpgid`와 그룹의 뜻은 아래 "세션 · 프로세스 그룹 · 제어 터미널" 절에서 푼다. 부모의 `close(p[1])`을 빼고 2초 제한(`timeout 2`)으로 돌리자 그 2초 안에 끝나지 않았다(종료 상태 124).
- bash도 같은 일을 한다. 다만 쓰기 끝은 첫 자식을 만든 직후에 닫는다. `strace -f bash -c '/bin/echo hello | /usr/bin/wc -c'`에서 부모는 `pipe2([3, 4], 0)` → `clone` → `close(4)` → `clone` → `close(3)` → `wait4` 두 번을 했고, 두 자식은 각각 `dup2(4, 1)` · `dup2(3, 0)` 뒤에 `execve`했다(같은 환경, bash 5.2.21 · strace 6.8).

### 환경 변수 — execve가 넘겨주는 문자열 배열

```text
  execve(path, argv, envp)
     envp ─> [ "PATH=/usr/bin:/bin", "HOME=/home/app", "LANG=C", NULL ]     "이름=값" 문자열의 배열

  부모 셸 ── fork ──> 자식(사본) ── execve(envp) ──> 새 프로그램의 environ
     A=1 (셸 변수)        넘어가지 않는다
     export B=2          넘어간다
```

- *환경(environment)*: 프로세스가 가진 `이름=값` 문자열의 배열이다. 끝은 NULL 포인터다. `execve`가 새 프로그램에 넘겨주고, `fork`한 자식은 부모 환경의 **사본**을 물려받는다(environ(7) · execve(2)). 커널에게 환경은 인자와 같은 문자열 묶음일 뿐이고, `PATH` · `HOME`의 뜻은 그것을 읽는 프로그램이 정한다.
- 셸 변수와 환경 변수는 다르다. 셸은 시작할 때 자기 환경의 이름마다 변수를 만들고 export 표시를 붙인다. 그 뒤 `export`한 변수만 자식의 환경에 들어간다(Bash 매뉴얼 3.7.4).
- `이름=값 명령` 꼴로 쓰면 그 대입은 **그 명령의 환경에만** 들어간다(Bash 매뉴얼 3.7.4 · environ(7)).
- 방향은 부모 → 자식 한쪽이다. 자식이 자기 환경을 고쳐도 부모의 것은 그대로다. 사본이기 때문이다.
- `/proc/<pid>/environ`은 그 프로그램이 `execve`로 시작할 때 받은 **처음 환경**이다. 뒤에 `setenv` 등으로 고친 것은 보이지 않는다(proc_pid_environ(5)).
- 환경은 숨겨지는 자리가 아니다. `/proc/<pid>/environ`은 ptrace 읽기 접근 검사를 통과하는 프로세스가 읽을 수 있다(proc_pid_environ(5)). 설정을 환경 변수로 넘기는 설계의 값은 [software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md).
- 환경과 인자를 합친 크기에는 커널 상한이 있고 넘으면 `execve`가 `E2BIG`로 실패한다(execve(2)). 수치와 사례는 [issue/shell/argument-size-limit](../../../issue/shell/argument-size-limit/2-summary.md).

### 실험: 환경은 사본이다

(실험, 리눅스 7.0 · bash 5.2.21 · Python 3.12.3, 2026-12-23 — `env -i PATH=/usr/bin:/bin`으로 비운 환경에서 시작 · `env`의 출력은 `A` · `B` · `C`의 줄만 추린 것 · `==` 줄은 그때 한 일을 적은 것)

```text
== E1. A=1; export B=2 뒤에 env 가 본 것
B=2
== C=3 env 가 본 것, 그 뒤 셸의 C
C=3
B=2
after: C=[unset]
== E2. 자식이 export B=changed; cd / 를 한 뒤
child: B=changed pwd=/
parent: B=2 pwd=new-021
== E3. type cd; type env
cd is a shell builtin
env is /usr/bin/env
== E4. Python 에서 os.environ["LATER"]="yes" 를 한 뒤
child sees LATER=yes
in /proc/self/environ: False | B there: True
```

- E1: export하지 않은 `A`는 `env`에 보이지 않았다. `C=3 env`의 `C`는 그 명령에만 있었다. E2: 자식이 바꾼 변수와 작업 디렉터리는 부모에 돌아오지 않았다.
- E4: 실행 중에 더한 변수는 그 뒤에 띄운 자식에게 넘어갔지만 자기의 `/proc/self/environ`에는 없었다.

### 세션 · 프로세스 그룹 · 제어 터미널

```text
  세션 (SID = 세션 리더의 PID)                 제어 터미널 하나 ── 포그라운드 그룹 ID 하나를 기억한다
   ├─ 프로세스 그룹 (PGID = 그룹 리더의 PID)   <- 셸
   ├─ 프로세스 그룹                            <- 작업 1: sleep 100 | sleep 101
   └─ 프로세스 그룹                            <- 작업 2: 포그라운드
```

- *프로세스 그룹*: 같은 프로세스 그룹 ID(PGID)를 가진 프로세스의 모음이다. 셸은 명령 하나나 파이프라인 하나를 돌리는 프로세스들을 새 그룹 하나에 넣는다. 그래서 그룹을 "작업(job)"이라고도 부른다(credentials(7)). PID가 PGID와 같은 프로세스가 그룹 리더다.
- *세션*: 같은 세션 ID(SID)를 가진 프로세스의 모음이다. 한 그룹의 구성원은 모두 같은 세션에 속해서, 세션과 그룹은 엄격한 두 단 계층을 이룬다(credentials(7)).
- 둘 다 셸의 작업 제어를 받치려고 만든 추상이다. `fork`한 자식은 부모의 SID와 PGID를 물려받고 `execve`로 바뀌지 않는다(credentials(7)).
- `setsid()`는 새 세션을 만든다. 부른 프로세스가 세션 리더이자 새 그룹의 리더가 되고, 새 세션에는 처음에 제어 터미널이 없다. 이미 그룹 리더인 프로세스가 부르면 `EPERM`이다(setsid(2)).
- `setpgid(pid, pgid)`는 프로세스를 다른 그룹으로 옮긴다. 두 그룹은 같은 세션에 있어야 한다. 자식이 이미 `execve`를 했으면 부모가 그 자식의 그룹을 바꾸지 못한다(`EACCES`, setpgid(2)).
  - 그래서 셸은 자식과 부모 **양쪽에서** `setpgid`를 부른다. 어느 쪽이 먼저 돌든 자식이 새 프로그램을 시작하기 전에 그룹에 들어가 있게 하려는 것이다(glibc 매뉴얼 29.5.3). 위 C 코드의 두 줄이 이것이다.
- *제어 터미널*: 세션에 붙은 터미널이다. 세션 리더가 터미널을 처음 열 때 정해지고(`O_NOCTTY`를 주면 아니다), 한 터미널은 많아야 한 세션의 제어 터미널이다(credentials(7)). `/dev/tty`는 "이 프로세스의 제어 터미널"의 다른 이름이다(tty(4)).
  - SSH 접속과 터미널 창의 "터미널"은 의사 터미널(pty)이다. 한 쌍의 가상 장치이고, 한쪽 끝에 쓴 것이 반대쪽 끝에서 터미널 입력처럼 읽힌다(pty(7)).
- *포그라운드 프로세스 그룹*: 터미널이 기억하는 그룹 ID 하나다. 세션의 그룹 가운데 많아야 하나가 포그라운드이고 나머지는 백그라운드다(credentials(7)). 셸이 `tcsetpgrp()`로 바꾼다(tcgetpgrp(3)).
- 터미널에서 시그널을 만드는 키를 누르면 그 시그널은 **포그라운드 그룹의 프로세스 모두**에게 간다(credentials(7)). `ISIG`가 켜져 있을 때 Ctrl+C는 SIGINT, Ctrl+\는 SIGQUIT, Ctrl+Z는 SIGTSTP다(termios(3)).
  - Ctrl+D는 시그널이 아니다. 줄 첫머리에서 누르면 읽는 쪽의 `read`가 0을 돌려준다. 파일의 끝이다(termios(3) `VEOF`).
- 대화형 bash는 작업 제어를 켜고, 자신은 SIGTTIN · SIGTTOU · SIGTSTP를 무시한다. 대화형이면 SIGTERM도 무시한다(Bash 매뉴얼 3.7.6). 포그라운드 작업이 도는 동안 셸은 그 그룹에 없으므로 키로 만든 시그널을 받지 않는다(같은 절).

### 실험: 대화형 셸의 작업과 Ctrl+C

pty를 하나 만들어 그 안에서 `bash -i`를 띄우고, `sleep 100 | sleep 101 &`와 `sleep 200 | sleep 201`을 차례로 넣었다. 그동안 바깥에서 `ps`로 그 세션을 보았다.

(실험, 리눅스 7.0 · bash 5.2.21 · procps-ng 4.0.4 · Python 3.12.3의 `pty` 모듈, 2026-12-23 — 바깥에서 돌린 `ps -o pid,ppid,pgid,sid,tpgid,stat,args --sid <셸의 PID>`의 출력 두 번 · 괄호 줄은 설명)

```text
    PID    PPID    PGID     SID   TPGID STAT COMMAND
 597617  597615  597617  597617  597790 Ss   bash --norc --noprofile -i
 597781  597617  597781  597617  597790 S    sleep 100
 597782  597617  597781  597617  597790 S    sleep 101
 597790  597617  597790  597617  597790 S+   sleep 200
 597791  597617  597790  597617  597790 S+   sleep 201
(pty 에 ^C 를 쓴 뒤 — 셸에서 echo status=$? 는 status=130 을 찍었다)
 597617  597615  597617  597617  597617 Ss+  bash --norc --noprofile -i
 597781  597617  597781  597617  597617 S    sleep 100
 597782  597617  597781  597617  597617 S    sleep 101
```

- 다섯 프로세스의 SID가 같다(셸의 PID). 파이프라인마다 PGID가 하나씩이고, 그 값은 첫 프로세스의 PID다.
- `TPGID`(터미널의 포그라운드 그룹)는 597790이었고 그 그룹의 두 줄에만 `+`가 붙었다.
- Ctrl+C 한 번에 포그라운드 그룹의 **둘 다** 죽었다(130 = 128 + SIGINT 2). 셸과 백그라운드 작업은 그대로였고 `TPGID`가 셸의 그룹으로 돌아왔다.

### 작업 제어가 꺼진 셸 — 스크립트

- bash는 대화형이 아니면 작업 제어를 기본으로 켜지 않는다(Bash 매뉴얼 3.7.6). 스크립트가 띄운 명령은 새 그룹을 받지 않고 셸의 그룹에 남는다.
- 그래서 스크립트를 터미널에서 돌리다 Ctrl+C를 누르면 셸과 명령이 **함께** SIGINT를 받는다. 이때 bash는 포그라운드 명령이 끝나기를 기다렸다가, 명령이 SIGINT로 죽었으면 자기도 SIGINT를 받은 것으로 처리한다(Bash 매뉴얼 3.7.6).
- 작업 제어가 꺼진 셸에서 `&`로 띄운 명령은 표준 입력이 `/dev/null`이 되고(Bash 매뉴얼 3.7.3), SIGINT와 SIGQUIT를 무시한다(Bash 매뉴얼 3.7.6).
- 작성 환경에서 `sleep 2 &`와 `sleep 2 | sleep 2 &`를 띄우는 스크립트를 표준 입력 `/dev/zero`로 돌렸다. 세 `sleep`의 PGID가 스크립트 셸의 PID와 같았고, 첫 백그라운드 명령의 fd 0은 `/dev/null`이었다(bash 5.2.21, 2026-12-23).

### 터미널 접근 — 포그라운드만 읽는다

- 터미널에서 읽을 수 있는 것은 포그라운드 작업뿐이다. 백그라운드 프로세스가 읽으려 하면 그 **그룹**에 SIGTTIN이 가고 작업이 멈춘다(credentials(7)). 읽는 쪽이 SIGTTIN을 무시하거나 막아 두었거나 고아 프로세스 그룹이면(아래 SIGHUP 절) 시그널 없이 `read`가 `EIO`로 실패한다(POSIX 11.1.4). SIGTTIN · SIGTTOU · SIGTSTP의 기본 동작은 정지다(signal(7)).
- 쓰기는 기본으로 허용된다. 터미널에 `TOSTOP` 플래그를 켰을 때만 백그라운드의 쓰기에 SIGTTOU가 간다(credentials(7) · termios(3)). 작성 환경의 pty는 `stty -a`에 `-tostop`(꺼짐)으로 나왔다.

(실험, 같은 pty 방법 · bash 5.2.21, 2026-12-23 — 줄 발췌, 작업 번호와 상태 변화를 알리는 줄은 뺐다)

```text
$ cat &
$ jobs -l
[1]+ 599574 Stopped (tty input)     cat
$ echo bg-write &
$ bg-write
$ stty tostop; echo bg-write &
$ jobs -l
[2]+ 599971 Stopped (tty output)    echo bg-write
```

### SIGHUP — 터미널이 끊기면

```text
  터미널이 끊긴다(SSH 단절 · 터미널 창 닫기)
     커널 ── SIGHUP ──> 세션 리더(셸)
     bash ── SIGHUP ──> 자기 작업 표의 모든 작업 (멈춘 작업에는 SIGCONT 도)
     bash 종료 ──> 커널 ── SIGHUP ──> 끊길 때의 포그라운드 그룹
```

- SIGHUP은 "제어 터미널의 끊김, 또는 제어 프로세스의 죽음"을 알리는 시그널이고 기본 동작은 종료다(signal(7)).
  - *제어 프로세스*: 제어 터미널과의 연결을 세운 세션 리더다(POSIX 3.86). 보통 로그인 셸이다.
- 끊김이 감지되면 SIGHUP은 먼저 **제어 프로세스**에게 간다(POSIX 11.1.10). 리눅스의 해당 코드도 세션 리더에게 SIGHUP과 SIGCONT를 보낸다(drivers/tty/tty_jobctrl.c `tty_signal_session_leader`, v7.0).
- 그다음은 셸의 일이다. bash는 SIGHUP을 받으면 끝나는데, 대화형 셸은 끝나기 전에 **자기 작업 모두에게 SIGHUP을 다시 보낸다**. 멈춘 작업에는 SIGCONT도 보낸다(Bash 매뉴얼 3.7.6).
- 제어 프로세스가 끝나면 커널은 그 터미널의 포그라운드 그룹에 SIGHUP을 보내고, 터미널을 세션에서 뗀다(POSIX `_exit()`).
- 끊긴 터미널에 남은 프로세스가 쓰면 `write`는 `EIO`로 실패하고, 읽으면 0(파일의 끝)을 받는다(POSIX 11.1.10).
- 그러니 터미널에서 띄운 프로세스를 살려 두는 방법은 "SIGHUP을 받지 않거나, 받아도 죽지 않게" 하는 것이다.
  - `nohup 명령`: SIGHUP을 무시하게 해 놓고 명령을 실행한다. 표준 출력이 터미널이면 `nohup.out`에 이어 쓰게 바꾼다(nohup(1)). 무시 설정이 `execve`를 건너 남는다는 06번의 규칙에 기대는 도구다.
  - `disown`: 작업을 셸의 작업 표에서 뺀다. 셸이 그 작업에 SIGHUP을 다시 보내지 않는다(Bash 매뉴얼 3.7.6).
  - `setsid 명령`: 새 세션에서 실행한다(setsid(1)). 원래 터미널의 세션이 아니므로 그 터미널의 끊김과 무관해진다.
- 셸을 `exit`로 **정상 종료**할 때는 다르다. bash는 `huponexit` 옵션을 켠 대화형 로그인 셸이 끝날 때만 작업에 SIGHUP을 보낸다(Bash 매뉴얼 3.7.6). 작성 환경의 기본값은 꺼짐이었다. 그래서 `cmd &` 뒤에 `exit`로 나가면 작업이 살아남는 일이 많다. 끊겼을 때와 결과가 달라지는 까닭이다.
- *고아 프로세스 그룹*: 구성원 모두의 부모가 그룹 안에 있거나 세션 밖에 있는 그룹이다(POSIX 3.247). 프로세스가 끝나면서 그룹이 고아가 되고 그 안에 멈춘 프로세스가 있으면, 커널이 그 그룹에 SIGHUP과 SIGCONT를 보낸다(POSIX `_exit()`). 깨워 줄 셸이 사라진 채 멈춰 있는 프로세스를 남기지 않으려는 것이다.

### 실험: 터미널을 끊었을 때 살아남는 것

pty 안의 대화형 bash에서 다섯 가지 방법으로 `sleep`을 띄운 뒤 pty의 반대쪽 끝을 닫았다.

(실험, 리눅스 7.0 · bash 5.2.21 · coreutils 9.4 · util-linux의 setsid, 2026-12-23 — 바깥에서 돌린 `ps`의 출력 · 끊기 전 표의 맨 오른쪽 칸은 띄운 명령을 덧붙인 것 · 대괄호 줄은 설명 · PPID 4494는 작성 환경의 `systemd --user`)

```text
[끊기 전]
    PID    PPID    PGID     SID TT       STAT COMMAND
 600237  600197  600237  600197 pts/1    S    sleep 301      sleep 301 &
 600248  600197  600248  600197 pts/1    S    sleep 302      nohup sleep 302 >/dev/null 2>&1 &
 600261    4494  600261  600261 ?        Ss   sleep 303      setsid sleep 303 &
 600270  600197  600270  600197 pts/1    S    sleep 304      sleep 304 & disown
 600421  600197  600421  600197 pts/1    S    sleep 305      (trap "" HUP; exec sleep 305) &
[끊은 뒤]  셸의 wait 상태: 시그널 1(SIGHUP)로 종료
 600248    4494  600248  600197 ?        S    sleep 302
 600261    4494  600261  600261 ?        Ss   sleep 303
 600270    4494  600270  600197 ?        S    sleep 304
 600421    4494  600421  600197 ?        S    sleep 305
```

- 아무것도 하지 않은 301만 죽었다.
- `nohup`(302)과 `trap "" HUP`(305)은 SIGHUP을 무시해 살았다. `disown`(304)은 셸이 다시 보내지 않아 살았다. `setsid`(303)는 처음부터 SID가 달랐고 터미널(`TT`)이 `?`였다.
- 살아남은 넷은 부모가 죽어 다른 프로세스에 입양됐고(04번), 터미널 칸이 `?`가 됐다. 같은 방법으로 SIGHUP을 무시한 서브셸이 끊긴 뒤에 `echo hi`를 하게 했더니 `bash: line 1: echo: write error: Input/output error`로 실패했다(종료 상태 1). 살아남아도 끊긴 터미널에는 쓰지 못한다.

## 쓰이는 자료구조·알고리즘

- **fd 표(배열)** — 리다이렉션은 프로세스마다 있는 fd 표의 칸이 가리키는 곳을 바꾸는 일이다. `dup2`는 칸 하나를 다른 칸과 같은 열린 파일 기술로 맞춘다 → [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md).
- **참조 카운트** — 파이프의 EOF는 쓰기 끝을 가리키는 fd가 0개가 될 때 온다. 셸이 자식을 띄운 뒤 자기 쪽 끝을 닫는 까닭이다 → [30-ipc](../30-ipc/2-summary.md).
- **두 단 계층** — 세션 → 프로세스 그룹 → 프로세스. 시그널을 그룹 단위로 보내는 호출이 이 계층을 쓴다. `kill(2)`에 음수 PID를 주면 그 절댓값이 ID인 그룹의 프로세스 모두에게 보낸다(kill(2)).
- **해시 테이블** — bash는 한 번 찾은 실행 파일의 전체 경로를 해시 테이블에 기억해 `$PATH`를 매번 다시 찾지 않는다(Bash 매뉴얼 3.7.2) → [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 프로세스가 어디에 붙어 있나 본다

```bash
ps -o pid,ppid,pgid,sid,tpgid,tty,stat,args -p <pid>   # 그룹 · 세션 · 터미널 · 포그라운드 그룹
ps -o pid,pgid,stat,args --sid <sid>                   # 그 세션의 프로세스 전부
ls -l /proc/<pid>/fd                                   # fd 0 · 1 · 2 가 가리키는 곳
tr '\0' '\n' < /proc/<pid>/environ                     # 시작할 때 받은 환경
```

- `STAT`의 `s`는 세션 리더, `+`는 포그라운드 그룹에 있다는 표시다(ps(1)). `TTY`가 `?`면 제어 터미널이 없다. `PGID` · `SID` · `TPGID`는 `/proc/<pid>/stat`의 5 · 6 · 8번째 칸이다(proc_pid_stat(5)).
- fd 1이 `/dev/pts/N`이면 그 프로세스의 출력은 그 터미널이 끊길 때 갈 곳을 잃는다. `/dev/pts/N (deleted)`이면 이미 끊긴 터미널이다(작성 환경에서 pty를 닫은 뒤 이렇게 보였다). `pipe:[…]`이면 누가 반대쪽을 열고 있는지 찾는다(30번의 진단 명령).
- "셸에서는 되는데 서비스에서는 안 된다"면 두 프로세스의 `/proc/<pid>/environ`을 견준다. 내 셸의 `env`가 아니라 **그 프로세스의** 환경을 본다.

### 2. 프로그램에서 자식을 띄울 때 — 셸이 해 주던 것을 직접 정한다

셸 없이 자식을 띄우면 환경 · fd · 그룹을 띄우는 쪽이 정해야 한다.

```java
ProcessBuilder pb = new ProcessBuilder("sh", "-c", "echo out; echo err >&2; echo GREETING=$GREETING; cd /; pwd");
pb.environment().put("GREETING", "hi");        // 자식에게 줄 환경의 사본을 고친다
pb.redirectErrorStream(true);                   // 2>&1
pb.redirectOutput(new File("out.log"));         // > out.log
int code = pb.start().waitFor();
```

(실험, JDK 21.0.5 temurin, 2026-12-23 — `out.log`의 내용과 그 뒤 부모에서 찍은 값)

```text
exit=0
out
err
GREETING=hi
/
parent GREETING=null
parent cwd=new-021
System.getenv().put -> UnsupportedOperationException
```

- **환경**: `ProcessBuilder.environment()`의 처음 값은 현재 프로세스 환경의 사본이다(Java 21 API `ProcessBuilder`). 고친 것은 자식에게만 갔고 부모의 `System.getenv("GREETING")`은 `null`이었다. `System.getenv()`가 돌려주는 맵은 고칠 수 없다(Java 21 API `System.getenv`).
- Node는 `spawn`의 `env` 옵션이 기본으로 `process.env`다(Node 18 `child_process`). `process.env.LATER = 'yes'`로 고친 뒤 띄운 자식은 `LATER=yes`를 보았다(작성 환경 Node 18.19.1에서 확인).
- **fd**: Java는 표준 입출력 셋의 기본이 파이프(`Redirect.PIPE`)다(Java 21 API `ProcessBuilder`). 부모가 읽지 않으면 30번의 교착이 생긴다. 읽을 생각이 없으면 파일로 돌리거나 `inheritIO()`로 부모의 것을 물려준다.
- **그룹**: Node에서 `detached: true`를 주면(윈도우가 아닌 곳) 자식이 새 프로세스 그룹과 세션의 리더가 된다(Node 18 `child_process`). `setsid(2)`를 해 주는 옵션이다. 문서는 오래 도는 자식이라면 표준 입출력도 부모와 끊어 두라고 적는다.
- 자식이 다시 자식을 띄운다면 PID 하나에 시그널을 보내는 것으로는 손자까지 닿지 않는다. 그룹째 띄워 두었다면 `kill(2)`에 음수 PID를 주어 그룹 전체에 보낼 수 있다(kill(2)). 작성 환경에서 `sleep` 둘을 띄운 `sh`를 `setsid`로 돌렸더니, `sh`의 PID에만 SIGTERM을 보내면 두 `sleep`이 남았고 음수 PID로 보내면 둘 다 끝났다. 그룹으로 죽여도 닿지 않는 자손의 사례는 [issue/os/process-group-and-tree-termination](../../../issue/cross-cutting/os/process-group-and-tree-termination/2-summary.md)에 있다.

### 3. 로그아웃 뒤에도 돌게 한다 — 무엇을 끊을지 고른다

| 방법 | 끊는 것 | 남는 것 |
|---|---|---|
| `nohup cmd &` | SIGHUP(무시) · 터미널로 가던 출력(`nohup.out`으로) | 같은 세션 · 셸의 작업 표 |
| `cmd & disown` | 셸이 다시 보내는 SIGHUP | fd 0 · 1 · 2는 터미널 그대로 |
| `setsid cmd` | 세션과 제어 터미널 | fd 0 · 1 · 2는 터미널 그대로(따로 돌려야 한다) |
| 서비스 관리자에 맡긴다(시스템 서비스) | 로그인 세션 전체 | 해당 없음 |

- 위 셋은 시그널 · 세션 · fd 가운데 일부만 끊는다. 출력을 파일로 돌리지 않으면 끊긴 터미널에 쓰다가 `EIO`를 받는다(위 실험).
- 로그인 관리자가 따로 죽일 수도 있다. systemd-logind의 `KillUserProcesses=`를 켜면 사용자가 로그아웃할 때 그 세션의 프로세스를 모두 끝낸다(root는 기본으로 빠진다). 문서의 기본값은 `yes`이고 `screen` · `tmux`도 이 설정에 죽는다고 적는다(logind.conf(5)). 배포판이 기본값을 바꿔 두기도 한다. 작성 환경(Ubuntu 24.04)의 `/etc/systemd/logind.conf`에는 주석 줄 `#KillUserProcesses=no`가 있었다.
- 오래 도는 프로그램이면 터미널에서 띄우지 않는다. 서비스 관리자가 띄우면 환경 · 표준 입출력 · 재시작이 설정에 적히고, 시스템 서비스라면 로그인 세션과 무관해진다. 사용자 서비스 관리자에 맡긴다면 로그아웃 뒤에도 그 관리자가 남도록 `loginctl enable-linger`를 켜야 한다(loginctl(1)) → [45-linux-service-management](../45-linux-service-management/2-summary.md).

## 장애 시나리오와 대처

### 1. SSH가 끊기자 돌려 두던 작업이 죽었다

- **현상**: 원격 서버에서 `./migrate.sh &`로 긴 작업을 돌려 두었다. 네트워크가 끊겨 접속이 닫힌 뒤 다시 들어가 보니 작업이 없다.
- **보이는 형태**: 작업의 로그가 중간에서 끝난다. 오류 메시지는 없다. 띄운 쪽이 종료 상태를 받았다면 129(128 + SIGHUP 1)다.
- **원인**: 터미널이 끊기면 커널이 세션 리더인 셸에 SIGHUP을 보내고, 대화형 bash는 끝나기 전에 작업마다 SIGHUP을 다시 보낸다(Bash 매뉴얼 3.7.6). 작업은 기본 동작대로 종료한다. 전에 `exit`로 나갔을 때는 살아남았던 것은 `huponexit`가 꺼져 있었기 때문이다.
- **대처**: 적용 3의 표에서 고른다. 급하면 `nohup … > 파일 2>&1 &`, 반복되는 작업이면 서비스 관리자에 맡긴다. 이미 띄운 작업은 `disown`으로 작업 표에서 뺀다(출력이 터미널이면 아래 5번이 남는다).

### 2. 오류를 파일에 모으려 했는데 파일에 없다

- **현상**: `./job.sh 2>&1 > job.log`로 돌렸다. 실패했는데 `job.log`에는 정상 출력만 있다.
- **보이는 형태**: 오류 메시지는 터미널에 찍혔다(터미널이 없는 실행이면 어디에도 남지 않는다).
- **원인**: 리다이렉션은 왼쪽부터 처리한다. `2>&1`이 fd 1을 복사한 때에 fd 1은 아직 터미널이었다(실험 A2).
- **대처**: `> job.log 2>&1`로 쓴다. 헷갈리면 띄운 프로세스의 `ls -l /proc/<pid>/fd`로 fd 1과 2가 같은 곳을 가리키는지 본다. 같은 파일을 `> f 2> f`로 두 번 열지 않는다(실험 A3).

### 3. 셸에서는 되는데 서비스로 띄우면 환경 변수가 없다

- **현상**: 터미널에서 손으로 돌리면 되는 스크립트가 서비스로 띄우면 죽는다.
- **보이는 형태**: `command not found`(종료 상태 127), 또는 설정값이 비어 생긴 뒤쪽 오류(접속 주소가 빈 문자열 등).
- **원인**: 환경은 부모에게서 물려받는 사본이다. 내 셸의 환경은 로그인 과정과 셸 초기화 스크립트가 채운 것이다(environ(7)). 시스템 서비스 관리자가 띄운 프로세스는 서비스 관리자 자신의 환경도 기본으로 물려받지 않는다(systemd.exec(5) "Environment Variables in Spawned Processes"). 셸 안에서 `export` 없이 넣은 변수가 자식에 안 보이는 것도 같은 꼴이다(실험 E1).
- **대처**: `/proc/<pid>/environ`으로 그 프로세스가 실제로 받은 환경을 본다. 필요한 변수는 띄우는 쪽 설정에 적는다. 스크립트 안에서는 실행 파일을 전체 경로로 부르거나 `PATH`를 스스로 정한다.

### 4. 백그라운드로 보낸 작업이 멈춰 있다

- **현상**: `./tool &`로 보낸 작업이 끝나지도 진행되지도 않는다.
- **보이는 형태**: `jobs -l`에 `Stopped (tty input)`. `ps`의 `STAT`이 `T`다.
- **원인**: 백그라운드 그룹의 프로세스가 터미널에서 읽으려 했다. 커널이 그 그룹에 SIGTTIN을 보냈고 기본 동작이 정지다(credentials(7)). 확인을 묻는 프롬프트나 암호 입력이 흔한 까닭이다.
- **대처**: `fg`로 포그라운드에 올려 입력을 준다. 사람 없이 돌릴 작업이면 표준 입력을 `< /dev/null`로 돌리거나 프롬프트를 끄는 옵션을 준다. 그러면 읽기가 곧바로 파일의 끝을 받아 멈추지 않고 실패한다.

### 5. 살아남은 프로세스가 출력하다가 죽는다

- **현상**: `disown`이나 `setsid`로 띄워 접속을 끊은 뒤에도 프로세스는 한동안 돈다. 그러다 로그를 찍는 순간 끝난다.
- **보이는 형태**: `write error: Input/output error`(`EIO`). 프로그램에 따라 처리하지 않은 예외로 끝난다.
- **원인**: SIGHUP은 피했지만 fd 1 · 2가 여전히 끊긴 터미널을 가리킨다. 끊긴 터미널에 대한 `write`는 `EIO`로 실패한다(POSIX 11.1.10, 위 실험).
- **대처**: 띄울 때 표준 출력과 표준 에러를 파일이나 로그 수집기로 돌린다. `nohup`이 터미널로 가던 출력을 `nohup.out`으로 바꾸는 것이 이 때문이다(nohup(1)).

## 핵심 문장

- 리다이렉션과 파이프는 프로그램이 아니라 **셸이** `fork`와 `execve` 사이에서 한다. 프로그램은 fd 0 · 1 · 2만 안다.
- `2>&1`은 그 순간 fd 1이 가리키던 것을 fd 2에 복사한다. 리다이렉션은 왼쪽부터 처리되므로 차례가 뜻을 바꾼다.
- 환경은 `execve`가 넘기는 `이름=값` 문자열 배열이고 자식은 사본을 받는다. 자식이 바꿔도 부모는 그대로이고, export하지 않은 셸 변수는 넘어가지 않는다.
- 세션 안에 프로세스 그룹이 있고 그룹 하나가 작업 하나다. 터미널은 포그라운드 그룹 하나를 기억하고 키로 만든 시그널을 그 그룹 전체에 보낸다.
- 터미널이 끊기면 SIGHUP이 세션 리더(셸)에 가고, 대화형 bash가 자기 작업들에 다시 보낸다. `nohup` · `disown` · `setsid`는 이 사슬의 서로 다른 고리를 끊는다.
- SIGHUP을 피해도 fd가 끊긴 터미널을 가리키면 쓰기가 `EIO`로 실패한다. 오래 도는 프로그램은 터미널이 아니라 서비스 관리자가 띄운다.

## 관련 주제·근거

- 선행
  - [05-fork-exec-wait](../05-fork-exec-wait/2-summary.md) — fork · exec · wait의 시간표, fd 상속과 `O_CLOEXEC` · [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md) — 고아 프로세스의 입양
  - [06-signals](../06-signals/2-summary.md) — 시그널의 기본 동작, 무시 설정이 `execve`를 건너 남는 것, 128 + N
  - [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md) — fd 표와 열린 파일 기술 · [30-ipc](../30-ipc/2-summary.md) — 파이프의 버퍼 · EOF · SIGPIPE
- 후속 · 연결
  - [31-os-observability-tools](../31-os-observability-tools/2-summary.md) — `ps` · `/proc` 읽기 · [45-linux-service-management](../45-linux-service-management/2-summary.md) — 터미널 대신 서비스 관리자가 띄운다
  - [software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md) — 환경 변수로 넘기는 설정 · [issue/shell](../../../issue/shell/README.md) — 종료 상태 · SIGPIPE · 인자 크기 상한의 패턴 카드
  - 실전 패턴 카드: [process-group-and-tree-termination](../../../issue/cross-cutting/os/process-group-and-tree-termination/2-summary.md)(그룹 · 트리 단위로 끝내기) · [job-lifetime-bound-to-user-session](../../../issue/cross-cutting/os/job-lifetime-bound-to-user-session/2-summary.md)(`setsid` · `nohup`으로도 못 벗어나는 cgroup과 사용자 세션) · [pty-semantics](../../../issue/cross-cutting/os/pty-semantics/2-summary.md)(pty에 쓴 바이트의 뜻) · [subprocess-lifecycle-and-pipes](../../../issue/cross-cutting/os/subprocess-lifecycle-and-pipes/2-summary.md)(자식의 회수와 파이프 교착)
- Linux man-pages(6.20)
  - credentials(7) — 세션 · 프로세스 그룹 · 제어 터미널 · 포그라운드 작업 · SIGTTIN/SIGTTOU <https://man7.org/linux/man-pages/man7/credentials.7.html>
  - setsid(2) · setpgid(2)(`EACCES` · `EPERM`) · tcgetpgrp(3) · tty(4)(`/dev/tty`) · pty(7) · termios(3)(`ISIG` · `TOSTOP` · `VINTR` · `VSUSP` · `VEOF`) <https://man7.org/linux/man-pages/man2/setpgid.2.html>
  - environ(7) · execve(2)(`envp` · `E2BIG`) · proc_pid_environ(5)(처음 환경) <https://man7.org/linux/man-pages/man7/environ.7.html>
  - dup(2) — 같은 열린 파일 기술, 오프셋 공유 <https://man7.org/linux/man-pages/man2/dup.2.html>
  - signal(7)(SIGHUP · SIGTSTP · SIGTTIN · SIGTTOU의 기본 동작) · kill(2)(0과 음수 PID) · ps(1)(`STAT`의 `s` · `+`) · proc_pid_stat(5) · nohup(1) · setsid(1)
  - logind.conf(5) — `KillUserProcesses=` <https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html> · systemd.exec(5) "Environment Variables in Spawned Processes" · loginctl(1)(`enable-linger`)
- POSIX.1-2024
  - Shell Command Language 2.7 Redirection · 2.9.1 Simple Commands · 2.9.2 Pipelines · 2.13 Shell Execution Environment <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
  - General Terminal Interface 11.1.4 Terminal Access Control · 11.1.10 Modem Disconnect <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap11.html> · Definitions 3.86 Controlling Process · 3.247 Orphaned Process Group <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html>
  - `_exit()` — 제어 프로세스가 끝날 때의 SIGHUP, 새로 고아가 된 그룹의 SIGHUP · SIGCONT <https://pubs.opengroup.org/onlinepubs/9799919799/functions/_exit.html> · `cd`의 RATIONALE <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/cd.html>
- Bash Reference Manual(5.3판, 2025-05-18) — 3.2.3 Pipelines · 3.6 Redirections · 3.7.1 Simple Command Expansion · 3.7.2 Command Search and Execution · 3.7.3 Command Execution Environment · 3.7.4 Environment · 3.7.6 Signals · 7.1 Job Control Basics <https://www.gnu.org/software/bash/manual/bash.html>. 작성 환경의 bash는 5.2.21이다.
- The GNU C Library Reference Manual(2.44) 29장 Job Control — 29.5.3 Launching Jobs(양쪽에서 `setpgid`) <https://sourceware.org/glibc/manual/latest/html_mono/libc.html>
- 커널 소스 drivers/tty/tty_jobctrl.c(v7.0) — `tty_signal_session_leader` · `disassociate_ctty` <https://github.com/torvalds/linux/blob/v7.0/drivers/tty/tty_jobctrl.c>
- Java 21 API `ProcessBuilder` · `System.getenv` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ProcessBuilder.html> · Node.js 18 `child_process`(`env` · `options.detached`) <https://nodejs.org/docs/latest-v18.x/api/child_process.html>
- 교재: OSTEP 5장 "Interlude: Process API" — fork와 exec를 나눈 덕에 셸이 그 사이에서 리다이렉션과 파이프를 건다 <https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf>
- 실험 목록(리눅스 7.0, Ubuntu 24.04, 일반 사용자, sudo 없이, 2026-12-23)
  - 리다이렉션과 파이프라인: strace로 본 `open` · `dup2`의 차례, 차례를 바꾼 두 줄의 fd, 두 번 연 파일의 덮어쓰기, C로 쓴 두 자식 띄우기(bash 5.2.21 · strace 6.8 · gcc 13.3)
  - 환경: export · 명령 앞 대입 · 자식의 변경 · `/proc/self/environ`(bash · Python 3.12.3), `ProcessBuilder`(JDK 21.0.5) · `spawn`의 `env`(Node 18.19.1)
  - 세션 · 그룹 · SIGHUP: pty 안의 대화형 bash를 바깥에서 `ps`로 본 것, Ctrl+C, 백그라운드의 읽기 · 쓰기, 스크립트의 그룹, pty를 끊었을 때 다섯 가지 띄우기의 생존, 끊긴 터미널에 쓰기(Python `pty` 모듈 · procps-ng 4.0.4)
  - 돌리지 않은 것: 실제 SSH 접속의 끊김, `KillUserProcesses=yes`에서의 로그아웃, 고아가 된 그룹에 가는 SIGHUP
