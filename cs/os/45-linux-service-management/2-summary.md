# os/45-linux-service-management — 서비스 관리자는 선언을 읽어 프로세스를 띄우고 지킨다: 유닛의 의존과 차례 · 재시작과 멈춤 · 타이머 · 저널과 로그 회전 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.\
[39-boot-and-init-systemd](../39-boot-and-init-systemd/2-summary.md)는 PID 1이 된 systemd가 `default.target`을 목표로 삼는 데서 끝났다. [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md)는 "서비스 관리자에게 그룹 단위로 끄게 한다"고만 했다.\
그 PID 1이 서비스 하나를 무엇으로 정의하고, 어떤 차례로 띄우고, 죽으면 어떻게 하고, 출력을 어디에 모으는지는 어느 글도 말하지 않았다. 여기서 호스트 한 대의 서비스 관리를 잇는다.\
뒤로는 [05-fork-exec-wait](../05-fork-exec-wait/2-summary.md) · [06-signals](../06-signals/2-summary.md)가 이 글의 "띄운다 · 멈춘다"가 쓰는 시스템 콜과 시그널을 푼다. 종료 신호를 받은 프로그램이 할 일은 [reliability/14-graceful-shutdown](../../reliability/14-graceful-shutdown/2-summary.md), 감독이라는 생각 자체는 [reliability/49-steady-state-fail-fast-and-supervision](../../reliability/49-steady-state-fail-fast-and-supervision/2-summary.md)에 있다. 여러 대의 로그를 모으고 저장하는 일은 이 글의 범위가 아니다.

서버 프로그램은 사람이 터미널에서 띄운 채로 둘 수 없다.\
재부팅하면 다시 떠야 하고, 데이터베이스보다 먼저 뜨면 안 되고, 죽으면 누군가 다시 띄워야 하고, 찍은 로그는 디스크를 채우기 전에 지워져야 한다.\
서비스 관리자는 이 네 가지를 프로그램 밖에서 맡는다.

```text
  사람이 하던 일                          서비스 관리자가 읽는 선언
  부팅 뒤 로그인해 프로그램을 띄운다           [Install] WantedBy=multi-user.target
  "DB 가 뜬 뒤에 띄워라"                    [Unit] Wants= · After=
  죽었는지 보다가 다시 띄운다                 [Service] Restart= · RestartSec=
  새벽마다 정리 스크립트를 돌린다              [Timer] OnCalendar=
  출력을 파일로 돌리고 오래된 파일을 지운다      저널(크기 상한) · logrotate
```

쉬운 예: 상가 건물의 관리실이다.
- 가게마다 "몇 시에 열고, 어느 가게가 연 뒤에 열고, 문이 닫히면 누구를 부를지"를 적은 **카드**가 관리실에 있다.
- 관리인은 카드를 읽고 문을 연다. 가게가 갑자기 닫히면 카드에 적힌 대로 다시 연다. 하루에 몇 번씩 닫히는 가게는 더 열지 않고 주인을 부른다.
- 관리인은 일지를 한 권에 적는다. 책장이 차면 오래된 권부터 버린다.

똑같은 구조다.\
카드가 유닛 파일, 관리인이 systemd, 일지가 저널이다. 가게 주인(프로그램)은 "언제 열지"를 스스로 정하지 않는다.

실무 예:
- 배포한 서비스가 계속 죽더니 `Start request repeated too quickly.` 뒤로는 다시 뜨지 않는다.
- `systemctl stop`이 90초 동안 멈춰 있다가 끝난다. 로그에는 `State 'stop-sigterm' timed out. Killing.`이 남는다.
- 디스크가 가득 차 애플리케이션이 `java.io.IOException: No space left on device`를 던진다.

## 동작·원리

### 유닛 — 관리자가 읽는 선언 하나

- *유닛(unit)*: systemd가 관리하는 대상 하나다. 종류는 열한 가지이고 파일 이름의 접미사가 종류를 정한다(systemd(1)). 이 글은 셋만 쓴다.
  - *서비스(`.service`)*: 데몬과 그것을 이루는 프로세스를 띄우고 다룬다.
  - *타깃(`.target`)*: 유닛을 묶거나 부팅 중의 이정표가 된다(39번).
  - *타이머(`.timer`)*: 시각이 되면 다른 유닛을 띄운다.
- 유닛 파일은 `[절]` 아래 `이름=값`을 적는 글 파일이다. `[Unit]`과 `[Install]`은 종류에 상관없이 쓰고(systemd.unit(5)), `[Service]` · `[Timer]`는 그 종류만 쓴다.

```ini
[Unit]
Description=주문 API
Wants=network-online.target
After=network-online.target
[Service]
Type=exec
ExecStart=/opt/orders/bin/orders --port 8080
Restart=on-failure
[Install]
WantedBy=multi-user.target
```

- 파일을 두는 자리는 여럿인데 주로 보는 것은 셋이고 앞의 것이 우선한다. `/etc/systemd/system`(관리자가 만든 것) → `/run/systemd/system`(실행 중에만 있는 것) → `/usr/lib/systemd/system`(배포판 패키지가 깐 것)이다(systemd.unit(5)의 표).
- *드롭인(drop-in)*: `이름.service.d/*.conf`에 둔 조각이다. 본 파일을 읽은 **뒤에** 파일 이름 차례로 합쳐진다(systemd.unit(5)). 패키지가 깐 유닛을 복사하지 않고 한두 줄만 바꾸는 길이다. `systemctl edit`가 이 조각을 만든다(systemctl(1)).
- 파일을 고친 뒤에는 `systemctl daemon-reload`를 해야 한다. 관리자가 유닛 파일을 전부 다시 읽고 의존 나무를 다시 만든다. `systemctl edit`와 `enable`은 끝날 때 이 일까지 한다(systemctl(1)). 서비스의 설정을 다시 읽게 하는 `reload`와는 다른 명령이다.
- **enable과 start는 다른 일이다.** `start`는 지금 띄운다.
  - `enable`은 `[Install]`에 적힌 대로 심볼릭 링크를 만든다. `WantedBy=multi-user.target`이면 `multi-user.target.wants/`에 링크가 생기고, 그 타깃이 이 유닛을 `Wants=`로 끌어온 것과 같아진다(systemd.unit(5)). 그래서 다음 부팅부터 뜬다. `enable`만으로는 지금 뜨지 않는다(systemctl(1)).
- 유닛의 상태는 주로 `inactive` · `activating` · `active` · `deactivating`과 `failed`다. `failed`는 `inactive`와 비슷하되 어떤 식으로든 실패해서 들어간 상태다(systemd(1)).
- systemd는 띄운 프로세스를 유닛 이름의 **cgroup**에 넣고 그것으로 프로세스를 따라간다(systemd(1)). 프로세스가 fork를 몇 번 하든 유닛에 든 것이 무엇인지 커널이 알고 있다. cgroup 자체는 [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md).

### 의존과 차례 — 끌어오기와 줄 세우기는 따로다

```text
  "함께 띄운다" (requirement)                    "차례를 둔다" (ordering)
  Wants=B     A 를 띄우면 B 도 띄운다.              After=B    B 의 시작이 끝난 뒤 A 를 시작
              B 가 실패해도 A 는 뜬다               Before=B   A 의 시작이 끝난 뒤 B 를 시작
  Requires=B  A 를 띄우면 B 도 띄운다.              멈출 때는 거꾸로
              B 를 멈추거나 재시작하면 A 도 따라간다
  BindsTo=B   Requires 에 더해, B 가 갑자기
              inactive 가 돼도 A 를 멈춘다
```

- 두 축은 서로 상관이 없다. `Wants=`나 `Requires=`만 적고 `After=`를 적지 않으면 두 유닛은 **동시에** 시작된다(systemd.unit(5) `Wants=`, systemd(1)). 거꾸로 `After=`만 적으면 차례만 있고 끌어오지는 않는다. 다른 까닭으로 둘 다 뜰 때에만 차례가 지켜진다.
- `Requires=`의 뜻은 생각보다 좁다(systemd.unit(5)).
  - B의 시작이 실패했을 때 A를 띄우지 않는 것은 `After=B`가 **함께 있을 때**다.
  - B가 스스로 끝난 것(서비스 프로세스가 깨끗이 종료한 경우 등)은 A에 전해지지 않는다. 그것까지 묶으려면 `BindsTo=`와 `After=`를 함께 쓴다.
  - 문서는 실패에 더 견디는 시스템을 만들려면 `Requires=`보다 `Wants=`가 나은 경우가 많다고 적는다.
- 적지 않아도 붙는 의존이 있다. 서비스는 `DefaultDependencies=no`가 아니면 `sysinit.target`에 `Requires=` · `After=`, `basic.target`에 `After=`, `shutdown.target`에 `Conflicts=` · `Before=`를 갖는다(systemd.service(5)). 39번의 타깃 그림에서 보통 서비스가 `basic.target` 뒤에 놓이는 까닭이다.
- `network.target`과 `network-online.target`은 다르다(systemd.special(7)).
  - `network-online.target`은 설정된 네트워크 연결이 꼭 있어야 하는 유닛이 `Wants=`로 끌어오고 `After=`로 뒤에 서는 타깃이다. 네트워크가 충분히 설정될 때까지 기다리는 서비스를 끌어온다. `network.target`은 기다림을 거의 더하지 않는 수동적인 타깃이라, 여기에 `After=`를 걸어도 연결이 된 뒤라는 보장은 생기지 않는다.

### 실험: Wants만 있을 때와 After를 더했을 때

사용자 관리자(`systemctl --user`)에 유닛 둘을 두었다. `db`는 준비에 2초가 걸리는 `Type=oneshot`이고, `app`은 `Wants=nt006-db.service`만 적었다. 둘째 실행은 드롭인으로 `After=nt006-db.service` 한 줄을 더했다.

(실험, 리눅스 7.0 · systemd 255 · 일반 사용자의 `systemctl --user`, 2026-12-23 — `journalctl --user -o short-monotonic`에서 줄 발췌, 유닛 설명 글은 뺐다)

```text
--- Wants 만
[ 2256.487605] systemd[4494]: Starting nt006-app.service
[ 2256.489211] systemd[4494]: Starting nt006-db.service
[ 2256.489409] sh[324037]: app: started
[ 2258.498533] sh[324039]: db: ready
--- 드롭인으로 After= 를 더한 뒤
[ 2260.765664] systemd[4494]: Starting nt006-db.service
[ 2262.769510] sh[324407]: db: ready
[ 2262.770534] systemd[4494]: Finished nt006-db.service
[ 2262.789320] systemd[4494]: Starting nt006-app.service
[ 2262.791813] sh[324468]: app: started
```

- `Wants=`만으로는 `app`이 `db`의 "ready"보다 2초 **먼저** 끝났다. `db`는 끌려오기만 했다.
- `After=`를 더하자 `app`의 시작이 `db`의 `Finished` 뒤로 밀렸다. `systemctl --user cat`은 본 파일 아래에 드롭인 파일을 따로 보여 주었다.

### 시작이 끝났다는 것 — Type=이 정한다

`After=`로 뒤에 선 유닛이 언제 출발하는지, `systemctl start`가 언제 돌아오는지는 서비스의 `Type=`에 달렸다(systemd.service(5)). 여덟 값 가운데 다섯만 적는다.

| `Type=` | 관리자가 "시작됐다"고 보는 때 |
|---|---|
| `simple` | 주 프로세스를 fork한 직후. execve를 부르기도 전이다 |
| `exec` | 서비스 바이너리의 execve가 성공한 직후 |
| `forking` | 띄운 프로세스가 끝난 때(자식이 남아 주 프로세스가 된다). 문서는 쓰지 말라고 한다 |
| `oneshot` | 주 프로세스가 **끝난** 때 |
| `notify` | 서비스가 `READY=1` 알림을 보낸 때 |

- `ExecStart=`만 적고 `Type=`을 적지 않으면 `simple`이다. 문서는 대개 `exec`가 낫다고 적는다. `simple`에서는 바이너리가 없거나 `User=`의 사용자가 없어도 `systemctl start`가 성공을 보고하기 때문이다.
- `simple`과 `exec`는 "프로세스가 떴다"까지만 안다. 포트를 열고 요청을 받을 준비가 됐는지는 표의 다섯 가운데 `notify`만 안다. 프로그램이 직접 알려 주기 때문이다(표에 없는 `notify-reload` · `dbus`도 프로그램이 알린다).
- `oneshot`은 끝날 때까지가 시작이다. 위 실험의 `db`가 2초 뒤에야 `Finished`가 된 까닭이다. `RemainAfterExit=`가 없으면 끝난 뒤 `active`로 남지 않는다.

- 없는 경로를 `ExecStart=`에 적은 유닛 둘을 `Type=`만 바꿔 띄워 보았다(실험, 같은 환경). `simple`은 `systemctl --user start`가 0을 돌려주었고 `exec`는 `Job for … failed`와 함께 1을 돌려주었다. 유닛은 둘 다 `failed`였고 `ExecMainStatus=203`이었다. 203은 `EXIT_EXEC`, execve가 실패했다는 뜻이다(systemd.exec(5)의 표).

### 재시작 정책 — 어떤 끝에 다시 띄우고 언제 포기하나

`Restart=`는 서비스 프로세스가 끝나거나, 시그널로 죽거나, 타임아웃이 났을 때 다시 띄울지를 정한다. 기본은 `no`다(systemd.service(5)).

| 끝난 까닭 | `always` | `on-success` | `on-failure` | `on-abnormal` |
|---|---|---|---|---|
| 깨끗한 종료(종료 코드 0, 또는 SIGHUP · SIGINT · SIGTERM · SIGPIPE로 죽음 — `oneshot`은 종료 코드 0만) | 재시작 | 재시작 | 해당 없음 | 해당 없음 |
| 0이 아닌 종료 코드 | 재시작 | 해당 없음 | 재시작 | 해당 없음 |
| 그 밖의 시그널(코어 덤프 포함) · 타임아웃 · 워치독 | 재시작 | 해당 없음 | 재시작 | 재시작 |

- `oneshot`에는 `always`와 `on-success`를 쓸 수 없다. 문서는 오래 도는 서비스에 `on-failure`를 권한다. 스스로 끝낼 수 있어야 하는 서비스라면 `on-abnormal`이 대안이다.
- **관리자가 멈춘 것은 다시 띄우지 않는다.** `systemctl stop`으로 끝난 서비스는 어느 설정에서도 재시작되지 않는다.
- `RestartSec=`는 다시 띄우기 전에 쉬는 시간이다. 기본은 100ms다. `RestartSteps=`와 `RestartMaxDelaySec=`를 함께 주면 쉬는 시간이 단계마다 늘어난다(254판부터).
- *시작 한도*: `StartLimitIntervalSec=` 안에 `StartLimitBurst=`번보다 많이 시작된 유닛은 더 시작되지 않는다(systemd.unit(5)). 기본은 10초에 5번이다(systemd-system.conf(5)).
  - 이 한도는 `Restart=`의 재시작뿐 아니라 손으로 한 시작에도 걸린다. 한도에 닿은 유닛은 저절로 재시작되지 않는다. 구간이 지나면 손으로 다시 시작할 수 있고(systemd.unit(5)), 기다리지 않으려면 `systemctl reset-failed`로 횟수를 지운다(systemctl(1)).
- 프로세스가 살아 있는데 일을 못 하는 경우는 종료가 없어 `Restart=`가 보지 못한다. `WatchdogSec=`를 주면 서비스가 그 시간 안에 `WATCHDOG=1`을 보내지 않을 때 관리자가 `SIGABRT`로 끝낸다(systemd.service(5)).
- `OnFailure=`에 적은 유닛은 이 유닛이 `failed`가 될 때 뜬다(systemd.unit(5)). 알림을 보내는 유닛을 거는 자리다.

### 실험: 재시작과 시작 한도

0.2초 뒤 `exit 1` 하는 서비스에 `Restart=on-failure`만 적었다. 나머지는 기본값이다(`RestartUSec=100ms` · `StartLimitIntervalUSec=10s` · `StartLimitBurst=5`).

(실험, 같은 환경 — 줄 발췌: `Started`와 한도에 닿은 줄만)

```text
[ 2297.092762] systemd[4494]: Started nt006-crash.service.
[ 2297.487443] systemd[4494]: nt006-crash.service: Scheduled restart job, restart counter is at 1.
[ 2297.503581] systemd[4494]: Started nt006-crash.service.
      (2298.005646 · 2298.502615 · 2299.001434 에 같은 줄 셋)
[ 2299.487412] systemd[4494]: nt006-crash.service: Scheduled restart job, restart counter is at 5.
[ 2299.487584] systemd[4494]: nt006-crash.service: Start request repeated too quickly.
[ 2299.487712] systemd[4494]: Failed to start nt006-crash.service.
```

- 2.4초 사이에 다섯 번 시작됐고 여섯 번째가 거절됐다. 그 뒤로 서비스는 `failed`로 남았다. 곧바로 손으로 한 `start`도 `Job for … failed`와 함께 1을 돌려주었다. `reset-failed` 뒤에는 `NRestarts=0` · `inactive`로 돌아왔다.

- 끝나는 까닭만 바꿔 보았다(실험, 같은 환경 — `sleep 600`에 `Restart=on-failure` · `RestartSec=1`). `exit 0`과 `kill -TERM`과 `systemctl stop` 뒤에는 `inactive` · `NRestarts=0`이었고, `kill -KILL` 뒤에만 `active` · `NRestarts=1`이었다. SIGTERM으로 죽은 것은 "깨끗한 종료"라 `on-failure`가 다시 띄우지 않는다.

### 멈춤 — cgroup 전체에 SIGTERM, 기다린 뒤 SIGKILL

```text
  systemctl stop
      |  ExecStop= 이 있으면 먼저 실행
      v
  SIGTERM (KillSignal=)  --->  유닛의 cgroup 에 남은 프로세스 전부   (KillMode=control-group, 기본)
      |
      |  TimeoutStopSec= 만큼 기다린다 (기본 90초)
      v
  SIGKILL                --->  아직 남은 프로세스 전부
```

- `KillMode=`의 기본은 `control-group`이다. 유닛의 cgroup에 남은 프로세스를 전부 끝낸다. `mixed`는 SIGTERM을 주 프로세스에만 보내고 SIGKILL은 남은 전부에 보낸다. `process`(주 프로세스만)와 `none`은 프로세스가 관리자의 손을 벗어나게 하므로 권하지 않는다(systemd.kill(5)).
- 먼저 `SIGTERM`을 보내고, `TimeoutStopSec=`이 지나도 남아 있으면 `SIGKILL`을 보낸다(systemd.kill(5)). 기본 타임아웃은 90초다(systemd-system.conf(5) `DefaultTimeoutStopSec=`).
- 시그널이 무엇이고 프로그램이 어떻게 받는지는 [06-signals](../06-signals/2-summary.md), 받은 뒤 할 일은 [reliability/14-graceful-shutdown](../../reliability/14-graceful-shutdown/2-summary.md).

(실험, 같은 환경 — `SIGTERM`을 무시하는 셸 스크립트, `TimeoutStopSec=2`)

```text
$ time systemctl --user stop nt006-stubborn.service     ->  2.15s
[ 2307.588320] systemd[4494]: Stopping nt006-stubborn.service...
[ 2307.588520] sh[329191]: stubborn: got TERM, ignoring
[ 2309.737251] systemd[4494]: nt006-stubborn.service: State 'stop-sigterm' timed out. Killing.
[ 2309.737669] systemd[4494]: nt006-stubborn.service: Killing process 329323 (sleep) with signal SIGKILL.
[ 2309.737792] systemd[4494]: nt006-stubborn.service: Failed with result 'timeout'.
```

- `stop`은 타임아웃만큼 걸렸고 유닛은 `Result=timeout`의 `failed`로 끝났다. 주 프로세스인 셸(위에서 뺀 줄)과 셸이 띄운 `sleep`이 같은 cgroup이라 함께 SIGKILL을 받았다.
- 다른 실험에서 자식 둘을 둔 서비스의 주 프로세스만 SIGKILL로 죽였더니, 관리자가 남은 자식 둘도 정리했다(`sleep` 0개).

### 타이머 — 시각이 되면 유닛을 띄운다

- 타이머 유닛은 때가 되면 **다른 유닛을 띄울 뿐**이다. 기본으로 접미사만 다른 같은 이름의 서비스를 띄운다(`foo.timer` → `foo.service`). `Unit=`으로 바꾼다(systemd.timer(5)).
- 때를 적는 법이 둘이다(systemd.timer(5)).
  - *단조 타이머*: 어느 시점부터 얼마 뒤. `OnBootSec=`(부팅 뒤) · `OnActiveSec=`(타이머가 켜진 뒤) · `OnUnitActiveSec=`(띄울 유닛이 마지막으로 활성화된 뒤).
  - *달력 타이머*: `OnCalendar=`에 벽시계의 때를 적는다. 꼴은 `요일 연-월-일 시:분:초`이고 `*`는 "어느 값이든"이다. `daily`는 `*-*-* 00:00:00`의 줄임말이다(systemd.time(7)).
- `AccuracySec=`의 기본은 1분이다. 타이머는 적힌 때부터 그 폭 안의 어느 때에 울린다. CPU를 깨우는 횟수를 줄이려는 절전 장치다(systemd.timer(5)).
- `RandomizedDelaySec=`는 반대 목적이다. 0부터 그 값 사이의 무작위 지연을 더해 비슷한 타이머가 한꺼번에 울리지 않게 한다(systemd.timer(5)).
- `Persistent=true`는 마지막으로 띄운 때를 디스크에 적어 둔다. 타이머가 켜질 때, 꺼져 있던 동안 한 번이라도 울렸어야 했다면 곧바로 띄운다. `OnCalendar=`에만 듣는다(systemd.timer(5)). 밤마다 꺼지는 기계에서 새벽 작업이 빠지지 않게 하는 설정이다.
- **겹쳐 돌지 않는다.** 타이머가 울렸을 때 띄울 유닛이 이미 활성이면 다시 시작하지 않고 그대로 둔다. 새 인스턴스를 띄운다는 개념이 없다(systemd.timer(5)).

(실험, 같은 환경 — 3초 걸리는 `oneshot` 작업에 `OnActiveSec=1` · `OnUnitActiveSec=2` · `AccuracySec=100ms` 타이머)

```text
[ 2319.503432] systemd[4494]: Starting nt006-job.service...
[ 2322.507907] systemd[4494]: Finished nt006-job.service.
[ 2322.528403] systemd[4494]: Starting nt006-job.service...
[ 2325.532706] systemd[4494]: Finished nt006-job.service.
[ 2325.544468] systemd[4494]: Starting nt006-job.service...
```

- 주기를 2초로 적었지만 작업은 3초 간격으로 돌았다. 앞의 실행이 끝난 뒤에야 다음이 시작됐고 둘이 겹친 적이 없다.
- `systemd-analyze calendar`는 식을 정규형으로 바꾸고 다음에 울릴 때를 알려 준다. `Mon..Fri 03:00`을 넣자 `Mon..Fri *-*-* 03:00:00`과 다음 때(`Thu 2026-12-24 03:00:00 UTC`)가 나왔다(같은 환경, `TZ=UTC`).

### 저널 — 서비스의 출력을 레코드로 모으는 곳

```text
  커널 메시지(kmsg) ----------\
  syslog(3) 호출 -------------\
  저널의 자체 API -------------+--> systemd-journald --> /var/log/journal/<기계 ID>/*.journal  (디스크)
  서비스의 stdout · stderr ----/         |               /run/log/journal/…                   (메모리 — 재부팅에 사라진다)
  audit 레코드 ---------------/          `-- 레코드마다 메타데이터를 붙인다 (_PID · _SYSTEMD_UNIT · _BOOT_ID …)
```

- `systemd-journald`는 다섯 곳에서 로그를 받아 구조가 있고 색인이 달린 저널에 적는다(systemd-journald.service(8)).
- 관리자는 서비스 프로세스의 표준 출력과 표준 에러를 기본으로 저널에 잇는다. 저널은 이 바이트 흐름을 줄바꿈에서 끊어 레코드 하나씩으로 만든다(같은 문서). 서비스는 로그 파일을 열지 않고 `stdout`에 쓰기만 해도 된다.
- 레코드는 `이름=값` 필드의 묶음이다. 밑줄로 시작하는 필드는 저널이 스스로 붙인 것이고 보낸 프로그램이 바꿀 수 없다(systemd.journal-fields(7)). `journalctl -u 유닛`이 믿을 수 있는 까닭이다.
- 줄 머리에 `<3>` 같은 접두사를 붙이면 그 줄의 우선순위가 된다. 수는 syslog의 수준과 같다(0 `emerg` … 3 `err` … 6 `info` · 7 `debug`). 접두사는 지워지고 저장된다(sd-daemon(3), systemd.exec(5) `SyslogLevelPrefix=` — 기본 켜짐).
- 어디에 저장하나(journald.conf(5) `Storage=`): 255판의 기본 `auto`는 `/var/log/journal`이 있으면 디스크에, 없으면 메모리(`/run/log/journal`)에 둔다. 259판부터는 기본이 `persistent`다. 디렉터리가 없으면 만들어 디스크에 둔다.
- 얼마나 쓰나(journald.conf(5) — 255판의 기본값).
  - `SystemMaxUse=`는 저널이 쓸 최대 크기이고 기본은 파일 시스템의 10%다. `SystemKeepFree=`는 다른 용도로 남겨 둘 크기이고 기본은 15%다(262판 문서부터는 5%로 적는다). 둘 다 4G를 넘지 않고, journald는 두 한도를 모두 지킨다.
  - 파일 하나의 최대 크기 `SystemMaxFileSize=`는 `SystemMaxUse=`의 8분의 1(128M까지)이다. 파일이 차면 저널이 **스스로 회전**하고, 지울 때는 보관된(archived) 파일만 지운다.
  - `MaxRetentionSec=`(기간으로 지우기)의 기본은 0, 꺼짐이다. 기본 설정에서 저널은 날짜가 아니라 크기로 지워진다(파일 수의 상한 `SystemMaxFiles=` 100개도 있다).
- 한 서비스가 `RateLimitIntervalSec=` 안에 `RateLimitBurst=`보다 많이 찍으면 그 구간의 나머지는 **버려지고**, 버린 수를 알리는 메시지가 남는다. 기본은 30초에 10000건이다(journald.conf(5)). 한도는 서비스마다 따로 센다. 저널이 더 쓸 수 있는 공간이 클수록 상한이 곱해진다. 문서의 표는 1MB까지 1배, 16MB까지 2배, 4GB까지 4배다. 그래서 실제로 버려지기 시작하는 수는 대개 10000보다 크다.

(실험, 같은 환경 — 한 서비스가 `stdout`에 두 줄(둘째는 `<3>` 접두사), `stderr`에 한 줄을 썼다. 아래는 `-o json`에서 고른 필드)

```text
$ journalctl --user -u nt006-log.service -p err -o cat
line with prefix 3

MESSAGE=line with prefix 3
PRIORITY=3
_TRANSPORT=stdout
_SYSTEMD_USER_UNIT=nt006-log.service
_SYSTEMD_CGROUP=/user.slice/user-1000.slice/user@1000.service/app.slice/nt006-log.service
30 fields
```

- 프로그램은 글 한 줄만 썼는데 `-o json`의 레코드에는 필드가 서른 개였다(저널이 내보낼 때 더하는 `__` 주소 필드까지 센 수). `-p err`는 접두사를 붙인 줄만 골랐다.

### 로그 회전 — 파일 이름과 열린 파일은 따로다

저널을 쓰지 않고 파일에 직접 쓰는 프로그램의 로그는 누군가 잘라 주어야 한다. *logrotate*가 그 일을 한다. 파일을 회전하고 압축하고 지운다(logrotate(8)).

- 작성 환경에서 logrotate는 데몬이 아니다. `logrotate.timer`(`OnCalendar=daily` · `Persistent=true`)가 `Type=oneshot`인 `logrotate.service`를 띄운다. 타이머와 `oneshot`의 쓰임 그대로다.
- 회전하는 법 가운데 둘을 견준다. 맞바꿈이 다르다(logrotate(8)).

```text
  create (이름을 바꾸고 새 파일)                    copytruncate (복사하고 비우기)
  app.log   --rename-->  app.log.1                app.log  --copy-->  app.log.1
  새 app.log 를 만든다                             app.log 를 길이 0 으로 자른다
  쓰던 프로그램의 fd 는 app.log.1 을 가리킨다         쓰던 프로그램의 fd 는 그대로 app.log
  -> 프로그램이 파일을 다시 열어야 한다               -> 복사와 자르기 사이에 쓴 것은 잃을 수 있다
     (postrotate 스크립트로 신호를 보낸다)
```

- fd는 이름이 아니라 inode를 가리킨다. 이름을 바꿔도 열린 fd는 같은 파일에 계속 쓴다 → [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md).
- `postrotate` … `endscript`의 스크립트는 회전 뒤에 실행된다. 프로그램에 "다시 열어라"는 신호를 보내는 자리다. `delaycompress`는 직전 파일의 압축을 다음 회전으로 미룬다. 프로그램이 옛 파일에 얼마 동안 더 쓸 수 있을 때를 위한 것이다(logrotate(8)).

(실험, 같은 환경 · logrotate 3.21.0 · Python 3.12 — 파일을 한 번 열고 0.05초마다 한 줄을 쓰는 프로그램. 회전 전과 회전 0.6초 뒤)

```text
=== create
회전 전     app.log   inode=25590748 size=87
0.6초 뒤    app.log   inode=25590749 size=0      app.log.1 inode=25590748 size=191
쓰는 프로그램의 fd -> app.log.1
=== copytruncate
회전 전     app.log   inode=25722617 size=87
0.6초 뒤    app.log   inode=25722617 size=104    app.log.1 inode=25722618 size=87
쓰는 프로그램의 fd -> app.log
```

- `create`에서 새 `app.log`는 0바이트로 남았다(0.5초 더 지난 뒤에도 0이었고 `app.log.1`은 271바이트로 자랐다). 프로그램은 이름이 바뀐 `app.log.1`에 계속 썼다. 다시 열게 하지 않으면 "회전은 됐는데 새 파일이 비어 있고 옛 파일이 계속 자라는" 상태가 된다.
- `copytruncate`에서는 inode가 그대로이고 프로그램이 같은 파일에 이어 썼다. 이 실행에서는 잃은 줄이 없었다(1 ~ 12줄이 `.1`에, 13줄부터 `app.log`에). 잃을 수 있다는 것은 문서의 경고다.

## 쓰이는 자료구조·알고리즘

- **의존 그래프와 위상 정렬** — 유닛이 정점, `After=` · `Before=`가 간선이다. 관리자는 요청을 작업(job)으로 만들어 큐에 넣고 차례 의존에 따라 실행한다(systemd(1)). 간선이 없는 유닛끼리는 동시에 뜬다 → [data-structure/34-dependency-resolver](../../data-structure/34-dependency-resolver/2-summary.md) · [algorithm/12-dfs](../../algorithm/12-dfs/2-summary.md).
- **상태 기계** — 유닛은 `inactive → activating → active → deactivating → inactive`를 돌고 실패하면 `failed`로 빠진다. `Type=`은 `activating`에서 `active`로 넘어가는 조건을 고르는 것이다 → [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md)의 프로세스 상태 기계.
- **구간마다 세는 한도** — 시작 한도(10초에 5번)와 저널의 속도 제한(30초에 10000건)은 같은 꼴이다. 구간 안의 횟수를 세고 넘으면 거절한다 → [reliability/11-rate-limiter](../../reliability/11-rate-limiter/2-summary.md).
- **백오프와 지터** — `RestartSteps=`는 재시작 간격을 늘리고, `RandomizedDelaySec=`는 타이머를 흩는다 → [reliability/06-retry-backoff-jitter](../../reliability/06-retry-backoff-jitter/2-summary.md).
- **프로세스 집합의 추적** — 유닛의 프로세스는 PID 목록이 아니라 cgroup으로 따라간다. fork한 자식이 저절로 같은 집합에 든다 → [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 서비스가 안 뜬다 — 상태 · 저널 · 유닛 파일의 차례로

```bash
systemctl status orders.service          # Active 줄 · 주 프로세스의 종료 상태 · cgroup 의 프로세스 · 마지막 로그 몇 줄
journalctl -u orders.service -b          # 이번 부팅에서 이 유닛의 로그 (-p err = 에러 이상만, -f = 따라가기)
systemctl cat orders.service             # 실제로 읽힌 유닛 파일과 드롭인
systemctl show orders.service -p Restart -p NRestarts -p Result -p ExecMainStatus
```

| `status`에 보이는 것 | 뜻 | 볼 곳 |
|---|---|---|
| `status=203/EXEC` | execve 실패. 경로가 틀렸거나 실행 권한이 없다 | `ExecStart=`의 경로 |
| `Result: exit-code` · `status=1/FAILURE` | 프로그램이 스스로 0이 아닌 값으로 끝났다 | `journalctl -u`의 프로그램 로그 |
| `Result: signal` · `status=9/KILL` | 누군가 SIGKILL을 보냈다. OOM 킬러면 `Result: oom-kill`이다(systemd.exec(5)) | OOM이면 [13-oom-and-memory-limits](../13-oom-and-memory-limits/2-summary.md) |
| `Result: timeout` | 시작이나 멈춤이 제한 시간을 넘겼다 | `Type=` · `TimeoutStartSec=` · 장애 3 |
| `Start request repeated too quickly` | 시작 한도에 닿았다 | 장애 1 |

### 2. 유닛 하나를 쓰는 차례

1. **주 프로세스를 포그라운드로 돌린다.** 프로그램이 스스로 백그라운드로 가지 않게 하고 `Type=exec`(준비를 알릴 수 있으면 `notify`)를 쓴다. `forking`은 문서가 권하지 않는다.
2. **끌어오기와 차례를 함께 적는다.** 꼭 있어야 뜻이 있는 것은 `Wants=`와 `After=`를 둘 다. 네트워크 연결이 필요하면 `network-online.target`에 건다.
3. **재시작은 `on-failure`에서 시작한다.** `RestartSec=`와 시작 한도는 함께 정한다. 기본 한도(10초에 5번)에서는 재시작 간격이 2초를 넘으면 10초 안의 시작이 5번을 넘지 못해 한도에 닿지 않는다(계산: 10초 ÷ 5번 = 2초). 바로 죽는 서비스로 돌려 보니 1.5초에서는 다섯 번 시작된 뒤 거절됐고 2.1초에서는 열두 번 재시작하도록 거절되지 않았다. 포기하게 할지, 끝없이 다시 띄울지를 이 두 값이 정한다.
4. **로그는 `stdout`에 쓴다.** 파일로 써야 하면 회전 설정까지가 한 묶음이다.
5. **힘을 줄인다.** `User=`와 capability를 줄이는 설정은 [40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md)의 "서비스의 힘을 줄이는 차례".
6. **`enable --now`로 지금 띄우고 다음 부팅에도 뜨게 한다.** 재부팅 뒤에 뜨는지는 따로 확인한다.

- 패키지가 깐 유닛을 바꿀 때는 `/usr/lib`의 파일을 고치지 않는다. `systemctl edit`로 드롭인을 둔다. 패키지를 올려도 조각이 남는다.

### 3. 주기 작업을 타이머로

- 작업은 `Type=oneshot` 서비스로, 때는 같은 이름의 `.timer`로 적는다. `enable`하는 것은 서비스가 아니라 **타이머**다. `systemctl list-timers`가 다음에 울릴 때와 마지막으로 울린 때를 보여 준다.
- 얻는 것은 셋이다. 실행마다의 출력과 종료 상태가 저널에 남고, 앞의 실행이 끝나지 않으면 겹쳐 뜨지 않고, `Persistent=`로 꺼져 있던 동안의 실행을 따라잡는다. 기계 여러 대에서 한 번만 돌아야 하는 작업은 타이머로 풀리지 않는다 → [reliability/30-scheduler-and-cron-ha](../../reliability/30-scheduler-and-cron-ha/2-summary.md).

### 4. 디스크가 찼을 때 — 무엇이 보이고 어디부터 보나

(실험, 같은 환경 · JDK 21.0.5 — `/dev/full`은 쓰기가 `ENOSPC`로 실패하는 장치다(full(4)). 디스크를 채우지 않고 증상만 본다)

```text
$ python3 -c ... os.write(fd, b"x")           ->  ENOSPC 28 No space left on device
$ java Full.java
java.io.IOException: No space left on device
$ stat -f /        (ext4)
block size=4096  total=122512118  free=14358346  available(non-root)=8116695
```

- write(2)는 장치에 자리가 없으면 `ENOSPC`를 돌려준다. Java에서는 `IOException`의 메시지로 보인다.
- `free`와 `available`의 차는 23.8GiB, 전체의 5.1%였다(계산: (14358346 − 8116695) × 4096바이트). ext 계열 파일 시스템은 블록의 5%를 슈퍼유저 몫으로 떼어 둔다. 일반 프로세스가 쓰지 못하게 된 뒤에도 root의 데몬이 계속 돌게 하려는 것이다(mke2fs(8) `-m`). 일반 사용자의 서비스가 먼저 `ENOSPC`를 만난다.

보는 차례:

```bash
df -h                                    # 어느 파일 시스템이 찼나
journalctl --disk-usage                  # 저널이 쓰는 크기
du -xsh /var/log/* | sort -h | tail      # 저널 밖의 로그 파일
journalctl --vacuum-size=1G              # 보관된 저널 파일을 오래된 것부터 지운다 (root)
```

- 저널은 상한이 있어 스스로 디스크를 다 채우지는 않는다. 작성 환경의 부팅 로그에는 `System Journal (…) is 2.9G, max 4.0G, 1.0G free.`가 찍혀 있었다. 468G 파일 시스템의 10%가 아니라 4G 상한이 걸린 것이다. 다만 다른 것이 디스크를 채우면 journald는 더 쓰지 않을 뿐, 이미 있는 파일을 지워 자리를 내주지는 않는다(journald.conf(5)).
- `--vacuum-size=`는 보관된 파일만 지운다. 지금 쓰는 파일까지 넘기려면 `--rotate`와 함께 쓴다(journalctl(1)).
- 파일을 지웠는데 `df`가 줄지 않으면, 지운 파일을 어느 프로세스가 아직 열고 있는 것이다 → [21번](../21-files-and-descriptors/2-summary.md)의 "지웠는데 공간이 안 돌아온다".

## 장애 시나리오와 대처

### 1. 재시작을 되풀이하다 멈춘 채로 남는다

- **현상**: 배포 뒤 서비스가 내려가 있다. 모니터링에는 짧은 시간에 여러 번 떴다 죽은 흔적이 있다.
- **보이는 형태**: 저널에 `Scheduled restart job, restart counter is at 5.` · `Start request repeated too quickly.` · `Failed to start …`. `systemctl start`도 곧바로 실패한다.
- **원인**: 프로그램이 뜨자마자 죽는다(설정 오류 · 의존 서비스에 연결 실패 등). `Restart=`가 기본 100ms 간격으로 다시 띄워 10초 안에 5번의 시작 한도를 썼다. 한도에 닿으면 관리자는 더 띄우지 않는다.
- **대처**
  - 먼저 죽는 까닭을 `journalctl -u`에서 찾는다. 한도는 증상이고 원인은 그 앞의 줄에 있다. 고친 뒤 `systemctl reset-failed`로 횟수를 지우고 띄운다.
  - 잠깐의 의존 장애에 견디게 하려면 `RestartSec=`를 늘린다. "끝까지 다시 띄우기"가 맞는 서비스라면 `StartLimitIntervalSec=0`으로 한도를 끈다(systemd.unit(5)). 끄면 죽는 프로그램이 로그와 CPU를 끝없이 쓴다는 것이 맞바꿈이다.
  - `failed`가 된 것을 알 수 있게 `OnFailure=`나 바깥 알림을 건다 → [reliability/43-alerting-and-on-call](../../reliability/43-alerting-and-on-call/2-summary.md).

### 2. 재부팅 뒤에만 연결 오류로 죽는다

- **현상**: 손으로 재시작하면 잘 뜨는 서비스가 부팅 직후에만 실패한다.
- **보이는 형태**: 부팅 직후의 저널에 `Connection refused` · 이름 풀이 실패 같은 애플리케이션 오류. 조금 뒤의 재시작은 성공한다.
- **원인** — 셋 가운데 하나인 경우가 많다.
  - `Wants=`나 `Requires=`만 적고 `After=`가 없다. 둘이 동시에 떴다(실험).
  - `After=network.target`에 걸었다. 이 타깃은 연결이 됐다는 뜻이 아니다.
  - 차례는 맞지만 앞 서비스가 `Type=simple`이다. 프로세스를 fork한 순간 "시작됐다"가 되어, 포트를 열기 전에 뒤 서비스가 출발했다.
- **대처**
  - `systemctl show -p After -p Wants`로 실제 의존을 본다.
  - `After=`를 더하고, 네트워크는 `network-online.target`을 `Wants=`와 `After=`로 건다. 앞 서비스가 준비를 알릴 수 있으면 `Type=notify`로 바꾼다.
  - 그래도 다른 기계의 서비스는 차례로 묶을 수 없다. 프로그램이 연결을 다시 시도하게 하는 쪽이 근본이다 → [reliability/06](../../reliability/06-retry-backoff-jitter/2-summary.md).

### 3. 멈추는 데 90초가 걸리고 강제로 죽는다

- **현상**: 배포나 재부팅이 서비스마다 한참 멈춘다. 끝난 뒤 데이터가 덜 쓰였거나 요청이 끊겼다.
- **보이는 형태**: `State 'stop-sigterm' timed out. Killing.` · `Killing process … with signal SIGKILL.` · `Failed with result 'timeout'.`
- **원인**: 프로세스가 `SIGTERM`에 끝나지 않았다. 신호를 무시하거나(실험), 핸들러가 정리를 끝내지 못하고 멈춰 있거나, 하던 일을 마치는 데 `TimeoutStopSec=`(기본 90초)보다 오래 걸린다. 핸들러가 없는 프로그램은 여기 들지 않는다. SIGTERM의 기본 동작이 종료라 곧바로 끝난다.
- **대처**
  - 프로그램이 `SIGTERM`을 받아 정리하고 끝나게 한다 → [reliability/14](../../reliability/14-graceful-shutdown/2-summary.md).
  - `KillMode=mixed`라면 SIGTERM이 주 프로세스에만 간다. 셸 스크립트가 주 프로세스이면 자식인 프로그램은 정리할 틈 없이 SIGKILL을 받는다(실험). 스크립트의 마지막에 `exec`로 프로그램을 실행해 주 프로세스가 프로그램 자신이 되게 한다. 기본인 `control-group`에서는 자식도 SIGTERM을 직접 받는다 → [05번](../05-fork-exec-wait/2-summary.md).
  - 정리에 정말 오래 걸리면 `TimeoutStopSec=`를 그 시간보다 길게 잡는다. 짧게 잡아 빨리 죽이는 것은 정리를 포기하는 것이다.

### 4. 로그가 디스크를 채운다

- **현상**: 서비스가 쓰기에서 실패하고, 데이터베이스가 멈추거나 새 연결을 받지 못한다.
- **보이는 형태**: `No space left on device`(`ENOSPC`). `df -h`에서 `/`나 `/var`가 100%.
- **원인** — 로그 쪽에서 흔한 셋.
  - 파일에 직접 쓰는 로그에 회전 설정이 없다.
  - 회전은 되지만 프로그램이 파일을 다시 열지 않아, 이름이 바뀐 옛 파일이 계속 자란다. 그 파일이 지워져도 열려 있는 동안은 공간이 돌아오지 않는다(21번).
  - 재시작 루프나 오류 폭주로 평소의 몇 배가 찍힌다.
- **대처**
  - 급한 불: 지워도 되는 것부터 줄인다. `journalctl --vacuum-size=`, 압축된 옛 로그. 지운 파일을 쥔 프로세스는 재시작한다.
  - 회전: `postrotate`로 다시 열게 하거나, 그럴 수 없는 프로그램이면 `copytruncate`를 쓰고 유실 가능성을 받아들인다.
  - 예방: 로그를 `stdout`으로 보내 저널의 상한에 맡긴다. 디스크 사용률에 알림을 건다. 로그가 쌓이는 파일 시스템을 데이터와 나누는 것은 설계의 선택이다.

## 핵심 문장

- 서비스 관리자는 유닛이라는 선언을 읽어 프로세스를 띄우고, cgroup으로 따라가고, 끝나면 정책대로 다룬다.
- "함께 띄운다"(`Wants=` · `Requires=`)와 "차례를 둔다"(`After=`)는 따로다. 하나만 적으면 동시에 뜨거나 끌려오지 않는다.
- `After=`가 기다리는 "시작됐다"는 `Type=`이 정한다. `simple`은 fork 직후이고, 준비가 됐다는 것은 `notify`만 안다.
- `Restart=`는 끝난 까닭을 보고 다시 띄우고, 시작 한도(기본 10초에 5번)에 닿으면 포기한다. 관리자가 멈춘 것은 다시 띄우지 않는다.
- 멈춤은 cgroup 전체에 `SIGTERM`, `TimeoutStopSec=`(기본 90초) 뒤 `SIGKILL`이다.
- 저널은 크기 상한 안에서 스스로 회전한다. 파일에 쓰는 로그는 이름을 바꿔도 열린 fd가 옛 파일을 가리키므로, 다시 열게 하거나 `copytruncate`의 유실을 받아들여야 한다.

## 관련 주제·근거

- 선행
  - [39-boot-and-init-systemd](../39-boot-and-init-systemd/2-summary.md) — PID 1이 생기는 길, 타깃의 차례
  - [04-process-and-lifecycle](../04-process-and-lifecycle/2-summary.md) — 고아와 입양, `KillMode=control-group` · [01-kernel-and-user-mode](../01-kernel-and-user-mode/2-summary.md)
- 후속 · 연결
  - [05-fork-exec-wait](../05-fork-exec-wait/2-summary.md) · [06-signals](../06-signals/2-summary.md) — 띄움과 멈춤이 쓰는 시스템 콜과 시그널
  - [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md) — 이름과 inode, 지웠는데 공간이 안 돌아온다
  - [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md) · [40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md) · [13-oom-and-memory-limits](../13-oom-and-memory-limits/2-summary.md)
  - [reliability/14-graceful-shutdown](../../reliability/14-graceful-shutdown/2-summary.md) · [reliability/49-steady-state-fail-fast-and-supervision](../../reliability/49-steady-state-fail-fast-and-supervision/2-summary.md) · [reliability/15-logging](../../reliability/15-logging/2-summary.md) · [reliability/30-scheduler-and-cron-ha](../../reliability/30-scheduler-and-cron-ha/2-summary.md)
- systemd 문서 — 작성 환경에 깔린 255판의 man 페이지를 읽었고, 기본값은 최신 263판(freedesktop.org)과 견주었다. 다른 것은 `SystemKeepFree=`(262판부터 5%)와 `Storage=`(259판부터 `persistent`)의 기본값이었다
  - systemd(1) — 유닛의 열한 종류, 상태, 작업 큐, cgroup으로 프로세스를 따라간다 <https://www.freedesktop.org/software/systemd/man/latest/systemd.html>
  - systemd.unit(5) — 유닛 파일의 자리와 우선순위, 드롭인, `Wants=` · `Requires=` · `BindsTo=` · `Before=` · `After=` · `OnFailure=` · `StartLimitIntervalSec=` · `WantedBy=` <https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html>
  - systemd.service(5) — `Type=` · `Restart=`와 표 · `RestartSec=` · `RestartSteps=` · `TimeoutStopSec=` · `WatchdogSec=` · 기본 의존 <https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html>
  - systemd.kill(5) — `KillMode=` · SIGTERM 뒤 SIGKILL <https://www.freedesktop.org/software/systemd/man/latest/systemd.kill.html> · systemd.timer(5) · systemd.time(7) — 단조 · 달력 타이머, `AccuracySec=` · `RandomizedDelaySec=` · `Persistent=`, 달력 식 <https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html>
  - systemd-system.conf(5) — `DefaultTimeoutStopSec=`(90초) · `DefaultRestartSec=`(100ms) · `DefaultStartLimitIntervalSec=`(10초) · `DefaultStartLimitBurst=`(5) <https://www.freedesktop.org/software/systemd/man/latest/systemd-system.conf.html>
  - systemd.special(7) — `network.target`과 `network-online.target` · systemd.exec(5) — `SyslogLevelPrefix=`, 종료 상태 203 `EXIT_EXEC` · systemctl(1) — `enable` · `daemon-reload` · `reset-failed` · `edit`
  - systemd-journald.service(8) — 받는 곳 다섯, 표준 출력의 흐름을 레코드로 <https://www.freedesktop.org/software/systemd/man/latest/systemd-journald.service.html> · journald.conf(5) — `Storage=` · `SystemMaxUse=` · `SystemKeepFree=` · `SystemMaxFileSize=` · `MaxRetentionSec=` · `RateLimitBurst=` <https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html>
  - journalctl(1) — 읽을 수 있는 그룹, `-u` · `-p` · `-b` · `--disk-usage` · `--vacuum-size=` · `--rotate` · systemd.journal-fields(7) — 밑줄 필드 · sd-daemon(3) — `<3>` 접두사
- 그 밖의 man 페이지
  - logrotate(8) 3.21.0 — `create` · `copytruncate` · `postrotate` · `delaycompress` · 상태 파일 <https://man7.org/linux/man-pages/man8/logrotate.8.html>
  - write(2)의 `ENOSPC` <https://man7.org/linux/man-pages/man2/write.2.html> · full(4) · statfs(2)(`f_bfree` · `f_bavail`) · mke2fs(8) `-m`(기본 5%) <https://man7.org/linux/man-pages/man8/mke2fs.8.html>
- 실험 목록(리눅스 7.0 · Ubuntu 24.04 · systemd 255.4 · 일반 사용자의 `systemctl --user`, sudo 없이, 2026-12-23 — 유닛은 `$XDG_RUNTIME_DIR/systemd/user/`에 두었다가 지웠다)
  - 유닛: `Wants=`만 있을 때와 드롭인으로 `After=`를 더했을 때의 시작 차례, `Type=simple`과 `exec`에서 없는 바이너리의 `start` 결과
  - 재시작과 멈춤: `exit 1`의 되풀이와 시작 한도 · `reset-failed`, 끝난 까닭 넷(`exit 0` · SIGTERM · SIGKILL · `stop`), 재시작 간격 1.5초와 2.1초에서 한도에 닿는지, SIGTERM을 무시하는 서비스의 `TimeoutStopSec=2`, 셸 래퍼의 자식이 `control-group`과 `mixed`에서 받는 신호, 주 프로세스가 죽은 뒤 남은 자식의 정리
  - 타이머와 저널: 주기보다 오래 걸리는 작업이 겹치지 않는 것, `systemd-analyze calendar`, 접두사와 우선순위 · 레코드의 필드, `journalctl --disk-usage`와 부팅 로그의 상한 줄
  - 회전과 디스크: logrotate 3.21.0의 `create`와 `copytruncate`에서 쓰는 프로그램의 fd와 inode(Python 3.12), `/dev/full`에 쓰기(Python 3.12 · JDK 21.0.5), `stat -f /`의 free와 available
  - 돌리지 않은 것: 시스템 관리자(PID 1)의 유닛 · `enable`과 재부팅 뒤의 시작 · `/etc/systemd/system`의 드롭인 · `network-online.target` · `Type=notify` · `WatchdogSec=` · `OnFailure=` · `Persistent=`의 따라잡기 · 저널의 속도 제한과 `--vacuum-size=` · 실제로 가득 찬 디스크(root가 필요하거나 시스템을 바꾼다)
