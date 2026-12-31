# security/38-secrets-delivery-and-rotation — 비밀값의 전달과 회전: 환경 변수 · 파일 · 비밀 저장소, 끊김 없는 회전, CI의 비밀값, 유출 검사 — 정리 (힌트)

## 해결하는 문제

[09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md)의 6절은 비밀값을 코드 밖에 두고 버전과 함께 관리하라는 원칙을 다뤘다.\
[software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md)의 4절은 이미지에 넣은 비밀값이 지워도 레이어에 남는 것을 보였다.\
이 글은 그 원칙 다음의 운영을 다룬다. 코드 밖에 둔 값을 **실행 중인 프로세스에 어떤 길로 건네는가**, 그리고 서비스를 멈추지 않고 **그 값을 어떻게 바꾸는가**다.\
같은 물음이 배포 파이프라인에서도 나온다. CI는 남이 쓴 코드가 도는 자리이고, 저장소는 비밀값이 실수로 들어가는 자리다.\
뒤로는 침해 뒤에 무엇을 어떤 차례로 바꾸는지를 다루는 [37-security-incident-response-and-forensics](../37-security-incident-response-and-forensics/2-summary.md)의 5절, 값 대신 신원으로 인증하는 [36-federation-sso-and-workload-identity](../36-federation-sso-and-workload-identity/2-summary.md)로 이어진다.

```text
  만든다 ──> 둔다 ──────> 건넨다 ─────────────> 쓴다 ──────────> 받는 쪽이 검사한다
  (난수)    (저장소)      환경 변수 · 파일 · API   (프로세스 메모리)   (DB · 외부 API)
               ▲                                                      │
               └───────────── 바꾼다(회전): 새 값을 더하고 → 쓰는 쪽을 옮기고 → 옛 값을 뺀다
```

- *비밀값(secret)*: 가진 것만으로 권한이 생기는 값. DB 비밀번호 · API 키 · 토큰 · 개인 키가 그 예다.
- *전달(delivery)*: 저장된 비밀값이 그것을 쓸 프로세스에 닿는 길. 이 글은 환경 변수 · 파일 · 비밀 저장소의 API 세 가지를 견준다.
- *회전(rotation)*: 쓰고 있는 비밀값을 새 값으로 바꾸고 옛 값을 못 쓰게 만드는 일.
  - 흔한 오해: 저장소의 값을 새것으로 고치면 회전이 끝난다 → 값을 검사하는 쪽(DB)과 값을 들고 있는 쪽(실행 중인 프로세스)이 따로 있다. 셋이 같은 값을 가리키게 될 때까지가 회전이다.

쉬운 예: 사무실 현관의 번호 자물쇠.\
번호를 바꾸려면 자물쇠의 번호를 바꾸고 직원들에게 새 번호를 알려야 한다. 자물쇠를 먼저 바꾸면 아직 새 번호를 못 들은 사람이 문 앞에 선다. 번호를 알리는 방법도 문제다. 게시판에 붙이면 지나가는 사람이 다 본다. 한 사람씩 쪽지로 주면 그 쪽지가 어디에 남는지가 문제다.

똑같은 구조다. 실무 예:

- DB 비밀번호를 바꿨더니 인스턴스 넷 가운데 하나만 인증 오류를 낸다. 그 하나는 비밀번호를 환경 변수로 받아 띄울 때의 값을 그대로 들고 있었다.
- 오류를 조사하려고 켠 디버그 로그가 프로세스의 환경을 통째로 찍었고, 그 로그가 로그 수집 서비스로 나갔다.
- 바깥 기여자의 풀 리퀘스트가 빌드 스크립트 한 줄을 고쳤다. 그 워크플로에는 배포용 클라우드 키가 들어 있었다.

## 동작·원리

### 1. 비밀값이 지나는 길 — 놓이는 자리마다 볼 수 있는 사람이 다르다

비밀값은 한 곳에 있지 않다. 만든 뒤 쓰일 때까지 여러 자리를 지나고, 자리마다 그 값을 읽을 수 있는 주체가 다르다.

| 자리 | 읽을 수 있는 쪽 | 남는 기간 |
|---|---|---|
| 소스 저장소 · 이미지 레이어 | 저장소나 이미지를 받은 사람 전부 | 지워도 이력과 레이어에 남는다(09의 6절 · software-design/48의 4절) |
| 배포 선언(매니페스트 · 유닛 파일 · CI 설정) | 그 선언을 읽거나 고칠 수 있는 사람 | 선언이 지워질 때까지 |
| 프로세스의 환경 | 그 프로세스 · 그것이 띄운 자식 · `/proc/PID/environ`을 읽을 수 있는 쪽 | 프로세스가 사는 동안 |
| 메모리 파일 시스템의 파일 | 파일 권한이 허락한 사용자 | 떼어 낼 때까지 |
| 프로세스의 메모리 | 그 프로세스 · 덤프를 뜰 수 있는 쪽 | 프로세스가 사는 동안(덤프 파일에는 더 오래) |
| 로그 · 오류 보고 | 로그를 읽는 사람 전부 | 로그 보존 기한까지 |

전달 길을 고르는 일은 이 표에서 **값이 지나는 줄을 줄이고, 지나는 줄마다 읽을 수 있는 쪽을 좁히는** 일이다. OWASP Secrets Management Cheat Sheet 2.3은 사람과 기계의 접근을 워크로드마다 필요한 비밀값과 동작으로 좁히라고 적는다.

### 2. 환경 변수로 건네기 — 띄울 때 굳고 자식에게 번진다

Twelve-Factor App의 Config 절은 설정을 환경 변수에 두라고 적는다. 까닭은 배포마다 코드를 바꾸지 않고 값을 바꿀 수 있고, 설정 파일과 달리 저장소에 실수로 들어갈 가능성이 작으며, 언어와 운영체제를 가리지 않는 표준이라는 것이다. 설정을 코드에서 떼어 내는 데는 맞는 길이다. 비밀값에는 약점이 있다.

- **자식에게 번진다.** systemd의 Credentials 문서는 환경 변수가 문제인 까닭을 "by default they are inherited down the process tree"라고 적는다. 앱이 띄운 셸 명령 · 진단 도구 · 플러그인이 같은 값을 받는다(환경이 사본으로 넘어가는 구조는 [os/41-shell-pipes-and-process-environment](../../os/41-shell-pipes-and-process-environment/2-summary.md)).
- **프로세스 밖에서 읽힌다.** `/proc/PID/environ`은 프로그램이 시작할 때 받은 환경을 담고, ptrace 읽기 접근 검사를 지난 쪽이 읽는다(proc_pid_environ(5)). 컨테이너를 실행한 설정도 관리 권한이 있는 쪽에 그대로 보인다(software-design/48의 실험 B).
- **통째로 찍힌다.** Docker 문서는 환경 변수가 "can also be printed in logs when debugging errors without your knowledge"라고 적는다. OWASP 2.7은 프로세스 목록 · 자식 프로세스 상속 · 크래시 덤프 · 진단 로그를 노출 경로로 든다.
- **띄울 때 굳는다.** 환경은 `execve` 때 넘겨받는 사본이라 바깥에서 고칠 길이 없다. 쿠버네티스 문서도 Secret을 환경 변수로 쓰는 컨테이너는 "a Secret update will not be seen by the container unless it is restarted"라고 적는다. 값을 바꾸려면 프로세스를 다시 띄워야 한다.

OWASP 5.1은 환경 변수를 다른 방법이 불가능할 때가 아니면 권하지 않는다고 적는다. 그렇다고 쓸 수 없다는 뜻은 아니다. 재시작으로 회전해도 되는 서비스, 자식 프로세스를 띄우지 않는 프로세스에서는 가장 단순한 길이다(해석).

### 3. 파일로 건네기 — 권한이 걸리고 다시 읽을 수 있다

값을 파일에 놓고 프로세스에는 **경로만** 건넨다. 값이 환경에 없으므로 자식에게 번지지 않고, 파일 권한이 읽을 수 있는 쪽을 정한다.

- **쿠버네티스의 Secret 볼륨**: kubelet은 Secret의 사본을 `tmpfs`에 두어 "the confidential data is not written to durable storage"가 되게 하고, 그 파드가 지워지면 사본을 지운다. 파일 권한의 기본값은 `0644`이고 `defaultMode`로 `0400`처럼 좁힐 수 있다.
- **갱신**: Secret이 바뀌면 쿠버네티스가 볼륨의 파일을 고친다. 문서의 표현은 "eventually-consistent"이고, 늦어지는 시간은 kubelet의 동기화 주기에 캐시 전파 지연을 더한 만큼까지다. `subPath`로 붙인 볼륨은 자동 갱신을 받지 못한다.
- **바꾸는 법**: kubelet의 `AtomicWriter`는 새 내용을 시각이 붙은 새 폴더에 다 쓴 뒤, `..data`라는 심볼릭 링크를 새 폴더로 `rename`해 한 번에 바꾼다(소스의 주석: "rename is atomic"). 사용자에게 보이는 파일은 `..data/<이름>`을 가리키는 링크다. rename(2)는 대상이 이미 있으면 원자적으로 갈아 끼워, 다른 프로세스가 그 이름을 찾지 못하는 순간이 없다고 적는다.
- **systemd의 서비스 자격 증명**: `LoadCredential=`로 건넨 값은 `$CREDENTIALS_DIRECTORY` 아래의 파일이 된다. 문서는 환경 변수와 달리 프로세스 트리를 따라 내려가지 않고, 접근할 때마다 커널이 권한을 검사하며, 스왑되지 않는 메모리에 놓인다고 적는다. 다만 서비스가 도는 동안은 바뀌지 않는다("immutable during the service runtime") — 이 길은 번짐은 막지만 재시작 없는 회전은 주지 않는다. 유닛 파일은 누구나 읽을 수 있으므로 `SetCredential=`에 민감한 값을 적지 말라는 경고도 있다(유닛은 [os/45-linux-service-management](../../os/45-linux-service-management/2-summary.md)).
- **Docker Compose의 secrets**: `/run/secrets/<이름>` 파일로 붙고, 서비스마다 따로 허락한다.

파일이 풀지 못하는 것도 있다. 쿠버네티스 문서의 경고 셋이다.

- Secret은 기본으로 etcd에 **암호화되지 않은 채** 저장된다. 저장 시 암호화를 따로 켜야 한다.
- 매니페스트의 `data`는 base64이고, 문서는 "Base64 encoding is *not* an encryption method"라고 적는다. 매니페스트를 저장소에 올리면 값을 올린 것이다.
- 네임스페이스에 파드를 만들 수 있는 사람은 그 권한으로 그 네임스페이스의 Secret을 읽을 수 있다. Secret을 직접 읽는 권한이 없어도 그렇다.

그리고 파일이 바뀌어도 **앱이 다시 읽지 않으면 소용없다.** OWASP 2.4.1은 전달된 파일을 고쳐도 실행 중인 애플리케이션이 메모리에 잡아 둔 자격 증명은 저절로 바뀌지 않으므로, 워크로드가 설정을 다시 읽거나 재시작을 맞춰야 한다고 적는다.

### 실험: 환경 변수와 파일 — 바뀐 값을 누가 보는가

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · bash 5.2.21, 2027-01-01 — Java 프로세스 하나에 같은 값 `pw-v1-…`을 환경 변수 `DB_PASSWORD`와 권한 `0400`의 파일 두 길로 건넸다. 프로세스가 도는 동안 바깥에서 파일을 새로 써서 `rename`하고, 띄운 셸의 `DB_PASSWORD`도 `pw-v2-…`로 다시 `export`했다. 값은 앞 여섯 글자만 찍었다)

```text
--- (1) 시작할 때
환경 변수        : pw-v1-…
파일             : pw-v1-…  권한 r--------
--- (2) 바깥에서 값을 v2 로 바꾼 뒤 (프로세스는 그대로)
환경 변수        : pw-v1-…
파일(다시 읽음)  : pw-v2-…
/proc/self/environ 의 줄: DB_PASSWORD=pw-v1-…
--- (3) 이 프로세스가 띄운 자식이 받는 것
그냥 띄운 손자의 환경에 DB_PASSWORD= 줄 수   : 1
환경에서 지우고 띄운 손자                    : 0
손자의 환경에 파일의 내용이 있는가(v2 로 찾음): 0
```

- 관찰 1: 환경 변수는 띄울 때의 값 그대로다. 띄운 셸에서 다시 `export`한 것은 이미 도는 프로세스에 닿지 않는다. 파일은 다시 읽은 순간 새 값이다.
- 관찰 2: 프로세스가 아무것도 하지 않아도 `sh`가 띄운 `sh`(손자)까지 `DB_PASSWORD`가 갔다. 막으려면 자식을 띄우는 자리마다 환경에서 지워야 한다(`ProcessBuilder.environment().remove`).
- 관찰 3: 파일로 받은 값은 자식의 환경에 없다. 자식이 받은 것은 경로(`DB_PASSWORD_FILE`)뿐이고, 읽으려면 파일 권한을 지나야 한다. 같은 사용자로 도는 자식은 여전히 읽을 수 있다 — 파일은 번짐을 기본값에서 빼 줄 뿐 같은 사용자를 막지는 않는다.

### 실험: 파일을 바꾸는 두 방법

(실험, 같은 PC · ext4, 2027-01-01 — 16KB짜리 키 파일을 2,000번 바꾸는 동안 다른 스레드가 쉬지 않고 읽었다. 한쪽은 같은 파일에 덮어쓰고(`Files.writeString`의 기본 옵션은 길이를 0으로 줄인 뒤 쓴다), 다른 쪽은 옆에 새 파일을 쓰고 `ATOMIC_MOVE`로 이름을 바꿨다. 열 번 돌린 범위)

```text
제자리에 덮어쓰기   읽기 2,662 ~ 6,706번   온전함 286 ~ 811   빈 파일 1,988 ~ 5,495   잘림 314 ~ 505   섞임 1 ~ 10
새로 쓰고 rename    읽기 2,008 ~ 5,215번   온전함 전부        빈 파일 0              잘림 0           섞임 0
```

- 관찰 1: 제자리에 덮어쓰면 읽는 쪽이 빈 파일 · 앞부분만 있는 파일 · 두 값이 섞인 파일을 본다. 이 실험에서는 읽기의 대부분이 온전하지 않았다. 읽는 쪽이 쉬지 않고 읽게 만든 조건이라 실제 빈도는 이보다 훨씬 낮겠지만 0은 아니다.
- 관찰 2: 새로 쓰고 `rename`한 쪽은 열 번 모두 온전하지 않은 읽기가 0이었다. 읽는 쪽은 옛 파일 전체나 새 파일 전체를 본다. kubelet이 `..data` 링크를 `rename`하는 까닭이다.
- 한계: 이것은 **파일 하나**의 원자성이다. 인증서와 개인 키처럼 짝이 맞아야 하는 두 파일을 따로 `rename`하면 읽는 쪽이 새 인증서와 옛 키를 볼 수 있다. kubelet은 폴더 전체를 링크 하나로 바꾸므로 디스크에 놓인 짝은 늘 맞는다. 그래도 읽는 쪽이 두 파일을 차례로 여는 사이에 링크가 바뀌면 어긋난 짝을 읽을 수 있다. 같은 PC에서 재 보니, 두 파일을 따로 `rename`하면 읽기의 약 43%가 어긋났고, 링크 하나로 바꾸고 `..data/<이름>`으로 두 번 읽으면 약 5%가 어긋났으며, 링크가 가리키는 폴더를 먼저 확정하고(`toRealPath`) 그 안에서 둘을 읽으면 0이었다(5,000번 바꾸기를 다섯 번 · 쉬지 않고 읽은 조건). 마지막 방법은 읽는 도중 옛 폴더가 지워지면 "파일 없음"이 나므로 처음부터 다시 읽는다. 크래시 뒤의 지속성은 [os/23-crash-consistency-and-journaling](../../os/23-crash-consistency-and-journaling/2-summary.md)이 다룬다.

### 4. 비밀 저장소에서 받기 — 값 대신 신원을 건넨다

셋째 길은 프로세스가 비밀 저장소에 직접 묻는 것이다. 프로세스에는 값이 아니라 **자기가 누구인지 증명할 수단**을 건네고, 저장소가 그 신원을 보고 값을 내준다.

```text
  앱(또는 곁의 에이전트) ── "나는 orders 서비스다"(워크로드 신원) ──> 비밀 저장소 ── 정책 확인 · 감사 로그
            ▲                                                          │
            └────────── 값 + 수명(lease) ◄─────────────────────────────┘
```

- **받는 꼴 셋**: 앱이 저장소 API를 직접 부른다. 곁에 붙은 에이전트나 사이드카가 받아 파일로 놓는다(OWASP 5.2 — 앱은 저장소를 몰라도 된다). 쿠버네티스의 Secrets Store CSI Driver처럼 kubelet이 바깥 저장소의 값을 볼륨으로 붙인다. 뒤의 둘은 앱이 보기에는 3절의 파일과 같다.
- **첫 비밀값의 문제**: 저장소에 인증하려면 또 자격 증명이 필요하다. 그것을 환경 변수로 넣으면 문제를 한 칸 옮긴 것이다. 플랫폼이 내주는 짧은 수명의 신원(서비스 계정 토큰 · 클라우드의 역할)으로 인증하는 것이 답이고, 그 구조는 36번이 다룬다.
- **동적 비밀값(dynamic secret)**: 저장소가 값을 보관하는 대신 요청을 받을 때 받는 쪽에 계정을 **새로 만들어** 준다. Vault의 database secrets engine 문서는 서비스마다 고유한 자격 증명으로 DB에 접근하므로, 의심스러운 접근을 SQL 사용자 이름으로 특정 인스턴스까지 좇을 수 있다고 적는다. 값마다 수명(lease)이 붙고, 수명이 끝나면 Vault가 폐기한다. 문서의 역할 설정 화면은 TTL의 기본을 1시간, 최대를 24시간으로 적는다.
  - *lease*: 값과 함께 오는 수명 정보. Vault 문서는 영원히 써도 되는 값이라도 lease를 붙여, 쓰는 쪽이 주기적으로 저장소에 들르게 만든다고 적는다.
  - 동적 비밀값은 회전을 "하는 일"에서 "늘 일어나는 일"로 바꾼다. 유출된 값은 수명이 끝나면 죽는다. 다만 저장소의 수명만 끝나서는 안 되고, 받는 쪽이 유효 기간을 검사하거나 저장소가 받는 쪽의 자격 증명을 실제로 폐기해야 한다(OWASP 2.7).
  - 한계: OWASP 6.2는 동적 비밀값을 만들려면 대개 그것을 만드는 장기 정적 비밀값이 따로 필요하다고 적는다. 2.4는 클라이언트 프로세스를 재시작해도 받는 쪽이 내준 자격 증명은 폐기되지 않으므로 수명을 짧게 두고 명시적으로 폐기하라고 적는다.
- **맞바꿈**: 저장소가 서비스의 기동 경로에 들어온다. OWASP 2.1은 비밀 저장소의 지연과 장애가 의존 서비스를 떨어뜨리고 기동을 늦추며, 사고 대응자가 비상 자격 증명을 꺼내는 일까지 막는다고 적는다. 2.9는 저장소가 죽었을 때 쓸 비상 자격 증명(break-glass)을 **다른** 저장 수단에 두라고 적는다.

| | 환경 변수 | 파일 | 저장소에서 직접 |
|---|---|---|---|
| 자식 프로세스로 번짐 | 기본으로 번진다 | 경로만 간다 | 앱이 넘기지 않으면 없다 |
| 읽는 쪽을 좁히는 수단 | 없음(같은 환경을 보는 쪽 전부) | 파일 권한 · 마운트 격리 | 저장소의 정책 |
| 재시작 없이 새 값 | 안 된다 | 다시 읽으면 된다 | 다시 물으면 된다 |
| 누가 언제 읽었는지 기록 | 없다 | 기본으로는 없다(운영체제의 감사 기능을 따로 켜야 한다) | 저장소의 감사 로그 |
| 더해지는 고장 지점 | 없다 | 볼륨 · 갱신 지연 | 저장소 자체 |

### 5. 끊김 없는 회전 — 새 값을 더하고, 옮기고, 옛 값을 뺀다

회전이 어려운 까닭은 값을 아는 곳이 셋이라는 데 있다. 받는 쪽(DB), 저장소, 쓰는 쪽(인스턴스 여럿). 셋을 같은 순간에 바꿀 수 없으므로, 그사이에 **옛 값과 새 값이 둘 다 통하는 구간**을 만든다.

```text
  받는 쪽이 받는 값   v1 ────────────┬── v1, v2 ───────────────┬── v2
  저장소가 내주는 값  v1 ────────────┴── v2 ─────────────────────────
  쓰는 쪽(인스턴스)   v1 v1 v1 ──────── v2 v1 v1 → v2 v2 v1 → v2 v2 v2
                                   ① 더한다        ② 옮긴다       ③ 뺀다(옛 값이 더 쓰이지 않는 것을 보고)
```

OWASP 2.4.1은 받는 쪽이 값 둘을 함께 받는지에 따라 두 꼴로 가른다.

- **두 값을 겹치는 회전**: 새 자격 증명을 들이고, 정한 겹침 구간 동안 쓰는 쪽을 옮기고, 옮김이 끝나면 옛것을 폐기한다. 서명 키의 "새 키를 먼저 알리고 옛 키를 나중에 뺀다"([13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md))와 같은 구조다.
- **값 하나만 받는 곳의 회전**: 바꾸는 순간 옛 값이 죽을 수 있다. 문서는 겹칠 수 있는 자격 증명이나 따로 된 신원을 쓰는 쪽을 권한다. 피할 수 없으면 차례를 지킨다 — 새 값을 저장소에 "대기"로 올리고, 받는 쪽을 바꾸고, 인증을 시험하고, 시험이 지난 뒤에만 그 값을 "현재"로 올리고, 쓰는 쪽에 다시 읽으라고 알린다.

AWS Secrets Manager의 회전 함수가 둘째 꼴의 구현이다. 버전에 붙는 표시 셋(`AWSCURRENT` · `AWSPENDING` · `AWSPREVIOUS`)과 걸음 넷으로 돈다.

| 걸음 | 하는 일 |
|---|---|
| `createSecret` | 새 값을 만들어 `AWSPENDING`으로 저장한다. 중간에 실패해도 같은 값으로 다시 할 수 있다(멱등) |
| `setSecret` | DB나 서비스의 자격 증명을 `AWSPENDING`의 값으로 바꾼다 |
| `testSecret` | `AWSPENDING`의 값으로 실제로 접속해 본다 |
| `finishSecret` | `AWSCURRENT` 표시를 새 버전으로 옮긴다. 앞 버전에는 `AWSPREVIOUS`가 붙는다 |

같은 문서의 전략 둘이 위의 두 꼴에 맞는다.

- **single user**: 계정 하나의 비밀번호를 바꾼다. 문서는 열려 있는 DB 연결은 끊기지 않고, DB의 비밀번호가 바뀐 때와 저장소가 갱신된 때 사이의 짧은 동안 거부될 위험이 낮게 있으며, 알맞은 재시도로 줄일 수 있다고 적는다.
- **alternating users**: 첫 회전에서 계정을 복제해 둘을 만들고, 회전마다 **쉬고 있는 쪽**의 비밀번호를 바꾼다. 문서는 회전 뒤에 두 계정의 자격 증명이 모두 유효하고, 고가용성이 필요한 애플리케이션에 맞다고 적는다. 옛 값의 겹침 구간이 다음 회전까지인 셈이다.

회전을 끝내는 물음은 "옛 값이 아직 쓰이는가"다. OWASP 2.11은 비밀값마다 주인 · 쓰는 애플리케이션 · 마지막으로 쓰인 시각을 메타데이터로 좇으라고 적는다. 마지막 걸음(옛 값을 뺀다)은 달력이 아니라 이 관측을 보고 한다(해석). 연결 풀은 이미 맺은 연결을 계속 쓰므로([database/21-connection-pooling](../../database/21-connection-pooling/2-summary.md)), 옛 값을 뺀 뒤 새 연결을 맺는 순간에야 실패가 보일 수 있다.

### 실험: 회전의 차례와 겹침

(실험, 같은 PC · JDK 21.0.5 temurin, 2027-01-01 — 인스턴스 넷이 틱마다 요청을 하나씩 보내는 모형이다. 인스턴스는 저장소의 값을 5틱마다 다시 읽고, 읽는 틱은 인스턴스마다 한 틱씩 어긋난다. 20틱에 회전을 시작한다. 한 틱 안의 차례는 회전의 걸음 → 다시 읽기 → 요청이다. 정의에서 따라 나오는 셈이고 실제 DB가 아니다. 대괄호는 인스턴스별 실패 수다)

```text
--- 한 번에 바꾼다 (DB 는 값 하나만 받는다)
A 한 번에 바꿈                                    실패   6 [0, 1, 2, 3]  재시도 0  처음 실패 20틱  v1 의 마지막 성공 19틱
B 한 번에 바꿈 + 실패하면 다시 읽고 재시도                   실패   0 [0, 0, 0, 0]  재시도 3  처음 실패 없음  v1 의 마지막 성공 19틱
C DB 를 바꾸고 2틱 뒤 저장소 + 재시도                    실패   8 [2, 2, 2, 2]  재시도 11  처음 실패 20틱  v1 의 마지막 성공 19틱
--- 겹친다 (20틱에 v2 를 더하고 저장소를 v2 로, 뒤에 v1 을 뺀다)
D 겹침 10틱 (30틱에 v1 을 뺌)                       실패   0 [0, 0, 0, 0]  재시도 0  처음 실패 없음  v1 의 마지막 성공 22틱
E 겹침 2틱 (22틱에 v1 을 뺌)                        실패   1 [0, 0, 0, 1]  재시도 0  처음 실패 22틱  v1 의 마지막 성공 21틱
F 겹침 10틱, 한 대는 띄울 때 한 번만 읽음                  실패  30 [0, 0, 0, 30]  재시도 0  처음 실패 30틱  v1 의 마지막 성공 29틱
G F + 재시도                                    실패  30 [0, 0, 0, 30]  재시도 0  처음 실패 30틱  v1 의 마지막 성공 29틱
--- 계정 둘을 번갈아 쓴다 (20틱 · 40틱에 회전)
H 번갈아 쓰기                                     실패   0 [0, 0, 0, 0]  재시도 0  처음 실패 없음  v1 의 마지막 성공 22틱
I 번갈아 쓰기, 한 대는 띄울 때 한 번만 읽음                  실패  20 [0, 0, 0, 20]  재시도 0  처음 실패 40틱  v1 의 마지막 성공 39틱
```

- 관찰 1: 겹침 없이 바꾸면(A) 다시 읽는 주기만큼 실패가 난다. 재시도(B)는 실패를 감추지만, 받는 쪽과 저장소가 어긋난 동안(C)에는 다시 읽어도 옛 값이라 소용없다. AWS 문서가 single user 전략에 적은 "짧은 동안"이 이 틈이다.
- 관찰 2: 겹침이 다시 읽는 주기(5틱)보다 길면 실패가 없고(D), 짧으면 아직 다시 읽지 못한 인스턴스가 떨어진다(E). **겹침 구간은 쓰는 쪽이 새 값을 집어 가는 데 걸리는 가장 긴 시간보다 길어야 한다.**
- 관찰 3: 한 번만 읽는 인스턴스(F)는 겹침이 아무리 길어도 옛 값을 빼는 순간부터 끝까지 실패한다. 재시도도 돕지 못한다(G) — 다시 읽을 길이 없다. 환경 변수로 받은 프로세스가 이 인스턴스다.
- 관찰 4: F에서 옛 값은 빼기 직전인 29틱까지 성공하고 있었다. D에서는 22틱이 마지막이다. "옛 값의 마지막 사용"을 봤다면 F의 30틱에 빼지 않았을 것이다.
- 관찰 5: 계정 둘을 번갈아 쓰면(H) 실패가 없다. 한 번만 읽는 인스턴스도 첫 회전은 넘긴다(I). 옛 계정이 그대로 살아 있기 때문이다. **둘째 회전**이 그 계정의 비밀번호를 바꾸는 40틱에 떨어진다. 고장이 원인보다 한 회전 늦게 나타난다.

### 6. CI의 비밀값 — 남의 코드가 도는 자리

CI 러너는 저장소의 코드와 그 코드가 끌어오는 의존성 · 액션을 실행한다. 거기에 건넨 비밀값은 그 코드 전부가 읽을 수 있다. GitHub Actions의 문서를 예로 든다.

- **건넨 것만 간다**: 워크플로가 비밀값을 명시해 넣을 때만 Actions가 읽는다. 다만 문서는 저장소에 쓰기 권한이 있는 사용자는 그 저장소에 설정된 비밀값 전부를 읽을 수 있는 셈이라고 적는다(워크플로를 고쳐 찍을 수 있다). 그래서 워크플로의 자격 증명 자체를 최소 권한으로 둔다.
- **포크에서 온 풀 리퀘스트**: `GITHUB_TOKEN`을 빼고는 비밀값이 러너에 건네지지 않고, 그 토큰도 읽기 전용이다. 바깥 사람의 코드가 도는 자리이기 때문이다. 비공개 저장소에는 포크의 풀 리퀘스트에 비밀값이나 쓰기 토큰을 보내도록 바꾸는 설정이 있다. 켜면 이 보호가 없어진다.
- **그 보호를 푸는 트리거**: `pull_request_target`은 풀 리퀘스트의 코드가 아니라 기본 브랜치의 맥락에서 돌고, 저장소 쓰기 권한과 비밀값을 가질 수 있다. 문서는 이 트리거에서 믿지 못할 풀 리퀘스트의 코드를 체크아웃하지 말라고 적는다. 체크아웃한 코드를 빌드나 테스트로 실행하면 바깥 코드가 비밀값이 있는 자리에서 돈다.
  - 2026년에 기본값이 바뀌었다. `actions/checkout`은 v7(6월 18일)부터 이 트리거에서 포크의 풀 리퀘스트 코드를 받아 오기를 거부하고, 같은 변경이 7월 20일 v2 ~ v6에도 들어갔다. `@v4`처럼 큰 판의 태그를 쓰면 저절로 받지만 SHA나 작은 판으로 고정한 워크플로는 올려야 받는다. 12월 2일부터 GitHub.com의 공개 저장소에서는 이벤트 정책으로 허용하지 않는 한 `pull_request_target` 자체가 막힌다. 비공개 저장소는 이 정책의 대상이 아니고, `git fetch`로 직접 받아 온 코드는 `actions/checkout`이 막지 못한다.
- **남의 액션**: 문서는 워크플로 안의 액션 하나가 침해되면 그 액션이 저장소에 설정된 비밀값 전부에 닿을 수 있다고 적는다. 액션을 전체 길이의 커밋 SHA로 고정하는 것이 대응이다(공급망은 [25-supply-chain-security](../25-supply-chain-security/2-summary.md)).
- **로그 마스킹은 보장이 아니다**: Actions는 로그에 찍힌 비밀값을 마스킹한다. 문서는 값이 변형되는 길이 여럿이라 "this redaction is not guaranteed"라고 적고, 마스킹이 값과 정확히 같은 글자를 찾는 데 기대므로 JSON 같은 구조화된 데이터를 비밀값으로 쓰지 말라고 적는다. base64나 URL 인코딩으로 바뀐 값, 비밀값에서 만들어 낸 값은 따로 등록해야 마스킹된다(`::add-mask::`).
- **환경 비밀값과 승인**: 환경(environment)에 둔 비밀값은 그 환경을 쓰는 작업이 시작할 때 읽히고, 필수 검토자를 걸면 승인 전에는 작업이 그 값에 닿지 못한다.
- **오래 사는 키를 없앤다**: OIDC를 쓰면 클라우드 키를 Actions의 비밀값으로 복제해 둘 필요가 없다. 작업마다 GitHub가 서명한 토큰을 내고, 클라우드가 그 주장(어느 저장소의 어느 환경인가)을 검사해 그 작업 동안만 유효한 접근 토큰을 준다. 4절의 "값 대신 신원"을 파이프라인에 쓴 것이다.

OWASP는 한 걸음 더 나간다. 될 수 있으면 애플리케이션의 실행 시점 비밀값을 파이프라인에 두지 말고, 배포된 서비스가 스스로 받아 가게 하라고 적는다(Secrets Management Cheat Sheet 3절). 파이프라인이 가진 것은 "배포할 권한"이지 "DB 비밀번호"가 아니게 된다.

### 7. 유출 검사 — 들어가기 전에 막고, 들어간 것은 이력에서 찾는다

비밀값이 저장소에 들어가는 것은 대개 실수다. 검사는 세 자리에 건다.

```text
  개발자 PC ── 커밋 전 훅 ──> 푸시 ── 푸시 보호(서버가 거절) ──> 저장소 ── 이력 전체 검사 · 새 규칙이 생기면 다시 검사
   가장 싸다 · 건너뛸 수 있다        들어가기 전의 마지막 문             이미 들어간 것 — 찾으면 회전이 먼저다
```

- **커밋 전**: gitleaks 같은 도구를 pre-commit 훅으로 건다. 개발자 PC에서 막으므로 값이 어디에도 나가지 않는다. 훅은 개발자가 끌 수 있으므로(`SKIP=gitleaks`) 이것만으로는 모자란다.
- **푸시 때**: GitHub의 푸시 보호는 사후에 알리는 대신 비밀값이 든 푸시를 저장소에 닿기 **전에** 막는다.
- **이력 전체**: GitHub의 secret scanning은 저장소의 모든 브랜치의 Git 이력 전체를 스캔하고, 새 비밀값 종류가 더해지면 주기적으로 다시 스캔한다.

찾는 법은 셋을 겹친 것이다(gitleaks 8.30.1의 기본 설정 기준 — 규칙은 222개다).

- **꼴**: 발급처가 정한 접두어와 길이. AWS 액세스 키 ID 규칙은 `AKIA` 같은 접두어 뒤에 `[A-Z2-7]` 16글자를 찾는다. 꼴이 정해진 값은 잘못 잡는 일이 적다.
- **이름과 무작위성**: 꼴이 없는 값은 `key` · `secret` · `token` · `password` 같은 이름 뒤에 오는 값을 잡고, 그 값의 섀넌 엔트로피가 임계값(일반 API 키 규칙은 3.5)을 넘는지 본다. 엔트로피는 [math/14-information-theory-basics](../../math/14-information-theory-basics/2-summary.md)의 그 값이다. 16진수 글자만 쓴 값은 글자당 4비트가 상한이다(직접 계산: log₂16).
- **빼는 목록**: 예시 키 · 흔한 낱말 · 줄 끝의 `gitleaks:allow` 표시 · 이미 아는 결과를 담은 baseline.

검사가 둘 다 틀릴 수 있다는 것이 요점이다. OWASP 8.1은 꼴이 일정한 비밀값은 찾기 쉽고 오탐이 적지만, 규칙에 맞지 않는다는 까닭만으로 사람이 지은 비밀번호를 놓치고 싶지는 않을 것이라고 적는다. 찾았을 때 할 일은 09의 적용 4 그대로다. GitHub 문서도 경보를 받으면 곧바로 그 자격 증명을 회전하라고 적고, 이력에서 지우는 일은 품이 많이 들며 이미 폐기했다면 대개 필요 없다고 적는다.

### 실험: 스캐너가 찾는 것과 놓치는 것

(실험, 같은 PC · gitleaks 8.30.1 · git 2.43.0, 2027-01-01 — 일회용 저장소에 아래 일곱 줄이 든 설정 파일을 커밋하고, 다음 커밋에서 그 파일을 지웠다. 값은 전부 고정한 글의 SHA-256에서 뽑은 가짜이고 `--redact`로 마스킹했다. ①은 `AKIA` + `[A-Z2-7]` 16글자, ②는 AWS 문서의 예시 키 ID, ③ · ⑦은 이름에 `api_key`가 든 16진수 32글자, ④는 `db.password=` 뒤의 사람이 지은 16글자(낱말 `backup`이 들어 있다), ⑤는 이름이 `build.commit`인 16진수 40글자, ⑥은 ③과 같은 꼴의 줄을 base64로 한 번 감싼 것, ⑦은 줄 끝에 `# gitleaks:allow`를 붙인 것이다. ①은 2번 줄 · ③은 6번 줄 · ⑥은 12번 줄 · ⑦은 14번 줄이다)

```text
== (1) 지금의 작업 폴더만: gitleaks dir repo
  exit=0
  (찾은 것 없음)
== (2) 이력 전체: gitleaks git repo
  exit=1
  aws-access-token   줄 2  entropy 3.48  REDACTED
  generic-api-key    줄 6  entropy 3.69  payment.api_key=REDACTED
  generic-api-key    줄 12 entropy 3.66  api_key = "REDACTED" decoded:base64,decode-depth:1
== (3) 이력 전체, 디코딩 끔: --max-decode-depth 0
  exit=1
  aws-access-token   줄 2  entropy 3.48  REDACTED
  generic-api-key    줄 6  entropy 3.69  payment.api_key=REDACTED
== (4) 표시를 무시: --ignore-gitleaks-allow
  exit=1
  aws-access-token   줄 2  entropy 3.48  REDACTED
  generic-api-key    줄 6  entropy 3.69  payment.api_key=REDACTED
  generic-api-key    줄 12 entropy 3.66  api_key = "REDACTED" decoded:base64,decode-depth:1
  generic-api-key    줄 14 entropy 3.72  test.api_key=REDACTED
== (5) (2)의 결과를 baseline 으로 주고 다시
  exit=0
  (찾은 것 없음)
```

- 관찰 1: 파일을 지운 뒤의 작업 폴더에는 아무것도 없다(1). 이력을 스캔하면 지운 파일의 값이 나온다(2). gitleaks의 `git` 명령은 `git log -p`의 패치를 스캔한다.
- 관찰 2: 일곱 가운데 셋을 찾았다. ②는 `EXAMPLE`로 끝나는 값을 빼는 규칙의 허용 목록에, ④는 값 안의 낱말 `backup`이 일반 규칙의 제외 낱말 목록(stopwords)에 걸렸다. ⑤는 이름에 키워드가 없어 규칙이 보지 않았다. ⑦은 표시 때문에 빠졌다.
- 관찰 3: ④가 놓친 쪽의 예다. 사람이 지은 비밀번호는 진짜인데 통과했다. ⑤는 반대쪽을 보여 준다 — 커밋 해시 같은 무작위 값을 다 잡으면 오탐이 쏟아지므로 규칙은 이름을 본다. 그래서 이름을 `build.commit`처럼 붙인 진짜 키도 지나간다.
- 관찰 4: 이 판은 base64로 한 번 감싼 값을 기본으로 풀어 찾았다(실행 파일의 도움말은 `--max-decode-depth`의 기본을 5로 적는다. 저장소 `master`의 README는 0이라고 적어 둘이 다르다). 디코딩을 끄면 놓친다(3).
- 관찰 5: baseline을 주면 이미 아는 결과는 빠지고 종료 코드가 0이 된다(5). 오래된 저장소에 검사를 들일 때 새로 생긴 것만 막는 길이다. 그러나 baseline에 넣는 것은 **검사에서 빼는 것**이지 값을 죽이는 것이 아니다. 빼기 전에 회전했는지가 따로 남는다.

## 쓰이는 자료구조·알고리즘

- **원자적 이름 바꾸기**: 새 내용을 옆에 다 쓴 뒤 이름 하나를 바꿔 읽는 쪽이 중간 상태를 보지 못하게 한다 — [os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md) · [os/23-crash-consistency-and-journaling](../../os/23-crash-consistency-and-journaling/2-summary.md).
- **버전 표시의 이동**: 값의 버전을 여럿 두고 "현재"라는 표시만 옮긴다. 표시를 옮기는 일이 한 번의 갱신이라 되돌리기도 표시를 되옮기는 것이다 — 배포의 블루-그린과 같은 구조([reliability/23-deployment-strategies](../../reliability/23-deployment-strategies/2-summary.md)).
- **수명(TTL)과 갱신**: 값에 만료를 붙이고 쓰는 쪽이 주기적으로 다시 받게 한다. 캐시의 TTL과 같은 맞바꿈이다 — 짧으면 저장소에 부하와 의존이 늘고, 길면 유출된 값이 오래 산다.
- **섀넌 엔트로피**: 문자열의 글자 분포로 무작위성을 어림한다 — [math/14-information-theory-basics](../../math/14-information-theory-basics/2-summary.md).
- **패턴 매칭**: 키워드로 먼저 거르고 정규식으로 확인한다 — [algorithm/25-string-matching](../../algorithm/25-string-matching/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 순서

1. 비밀값의 목록을 만든다. 값마다 주인 · 쓰는 서비스 · 받는 쪽 · 전달 길 · 마지막 회전일을 적는다(값 자체는 적지 않는다).
2. 값마다 전달 길을 고른다. 쓰는 프로세스가 자식을 띄우는가, 재시작 없이 바꿔야 하는가, 누가 읽었는지 기록이 필요한가로 4절의 표에서 고른다.
3. 받는 쪽이 값 둘을 함께 받는지 확인한다. 받으면 겹치는 회전, 아니면 계정 둘을 번갈아 쓰거나 5절의 네 걸음을 쓴다.
4. 쓰는 쪽이 새 값을 집어 가는 방법과 가장 긴 시간을 잰다(다시 읽는 주기 · 재시작 주기 · 연결의 최대 수명). 겹침 구간은 그보다 길게 잡는다.
5. 회전을 평소에 돌린다. 09의 장애 2가 적은 대로 한 번도 해 보지 않은 회전은 비상시에도 못 한다.
6. 파이프라인에는 오래 사는 키 대신 OIDC를 쓰고, 남는 비밀값은 환경과 승인으로 좁힌다.
7. 커밋 전 훅(스테이징한 변경만 보는 `gitleaks git --pre-commit --staged`) · 푸시 보호 · 이력 검사(`gitleaks git`)를 셋 다 건다. 찾으면 회전이 먼저다. baseline에 넣은 값마다 회전했는지를 따로 적는다 — 검사에서 뺀 것과 죽인 것은 다르다.

### 2. 파일에서 다시 읽는 자격 증명 (Java 21)

```java
/** 파일로 받은 비밀값. 인증이 실패하면 파일을 다시 읽어 한 번만 더 해 본다. */
public final class ReloadingSecret {
    private final Path file;
    private volatile String cached;

    public ReloadingSecret(Path file) throws IOException {
        this.file = file;
        this.cached = read();
    }

    private String read() throws IOException {
        String value = Files.readString(file).strip();
        if (value.isEmpty()) throw new IOException("비밀값 파일이 비어 있다: " + file.getFileName());
        return value;                                   // 값은 예외 글과 로그에 넣지 않는다
    }

    /** attempt 는 비밀값으로 인증을 해 보고 성공하면 true 를 돌려준다. */
    public boolean withSecret(Predicate<String> attempt) throws IOException {
        String used = cached;                           // 이 요청이 쓴 값을 붙잡아 둔다
        if (attempt.test(used)) return true;
        String fresh = read();                          // 실패했다 — 그사이 회전됐는지 본다
        if (fresh.equals(used)) return false;           // 값이 그대로면 회전 탓이 아니다. 다시 두드리지 않는다
        cached = fresh;
        return attempt.test(fresh);
    }
}
```

- 돌려 본 결과(같은 PC, 2027-01-01): 회전 뒤 첫 요청은 두 번째 시도에서 성공했고, 파일이 바뀌지 않은 실패는 한 번만 시도하고 끝났다.
- 새로 읽은 값을 `cached`가 아니라 `used`와 견주는 까닭: 여러 스레드가 함께 쓰면, 이 요청이 옛 값으로 실패하는 사이에 다른 스레드가 `cached`를 새 값으로 바꿔 놓을 수 있다. 그때 `cached`와 견주면 "값이 그대로"로 잘못 보고 다시 해 보지 않는다.
- 값이 그대로일 때 다시 두드리지 않는 까닭: 틀린 비밀번호로 되풀이하면 받는 쪽의 계정 잠금이나 속도 제한에 걸린다. 재시도의 일반 규칙은 [reliability/06-retry-backoff-jitter](../../reliability/06-retry-backoff-jitter/2-summary.md).
- 연결 풀을 쓰면 `attempt`는 "새 연결 맺기"다. 풀의 연결에 최대 수명을 두면 옛 값으로 맺은 연결이 그 시간 안에 사라져, 옛 값의 마지막 사용 시각이 뜻을 갖는다.

### 3. 겹치는 회전의 런북

```text
  0. 시작 조건: 쓰는 쪽 전부가 "다시 읽기"를 한다(한 번만 읽는 프로세스가 있으면 먼저 그것을 고치거나 재시작 계획에 넣는다)
  1. 새 값을 만든다 — 받는 쪽에 더한다(옛 값은 그대로 둔다)
  2. 새 값으로 실제 접속을 시험한다
  3. 저장소의 "현재"를 새 값으로 옮긴다
  4. 기다린다 — 받는 쪽의 로그에서 옛 값(옛 계정)의 마지막 사용 시각이 더 늘지 않는 것을 본다
  5. 옛 값을 뺀다
  6. 되돌리기: 4 까지는 저장소의 "현재"를 되옮기면 끝난다. 5 뒤에는 되돌릴 옛 값이 없다
```

- 침해가 의심될 때는 4의 기다림이 없다. 옛 값을 바로 빼고 실패를 감수한다. 그때의 범위와 차례는 37번의 5절이다. 절차를 문서로 두는 법은 [reliability/44-runbooks-and-operational-readiness](../../reliability/44-runbooks-and-operational-readiness/2-summary.md).

### 4. 워크플로의 비밀값 (GitHub Actions)

```yaml
on:
  pull_request:            # 포크의 코드가 도는 자리 — 비밀값이 건네지지 않는다
  push:
    branches: [main]
permissions:
  contents: read           # GITHUB_TOKEN 의 권한을 필요한 만큼으로

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<전체 길이의 커밋 SHA>
      - run: ./gradlew test                    # 비밀값 없이 도는 단계
  deploy:
    if: github.event_name == 'push'
    needs: test
    runs-on: ubuntu-latest
    environment: production                    # 환경의 비밀값 · 필수 검토자
    permissions:
      id-token: write                          # OIDC 토큰을 받는다 — 클라우드 키를 비밀값으로 두지 않는다
      contents: read
    steps:
      - uses: actions/checkout@<전체 길이의 커밋 SHA>
      - run: ./deploy.sh                       # 클라우드가 준 짧은 수명의 토큰으로 배포
```

- 돌리지 않음: 이 워크플로는 문서의 규칙을 모아 쓴 뼈대이고 실행해 보지 않았다. 파이프라인의 단계 구성은 [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md).

## 장애 시나리오와 대처

### 1. 회전 뒤 일부 인스턴스만 인증에 실패한다

- **현상**: DB 비밀번호를 회전하고 옛 값을 뺀 뒤, 인스턴스 가운데 일부만 오류를 낸다. 또는 회전하고 한참 뒤 그 인스턴스가 연결을 새로 맺는 순간에 오류가 시작된다.
- **보이는 형태**: `password authentication failed for user "app"`(PostgreSQL의 예). 같은 버전의 다른 인스턴스는 정상이다.
- **원인**: 그 인스턴스가 띄울 때 한 번만 값을 읽었다(환경 변수 · 기동 때 읽고 다시 읽지 않는 설정 객체). 겹침 구간에는 옛 값이 통해 드러나지 않다가 옛 값을 빼는 순간 드러났다(실험의 F · I).
- **대처**: 그 인스턴스를 재시작해 급한 불을 끈다. 옛 값을 빼기 전에 받는 쪽의 로그로 옛 값의 마지막 사용을 본다. 값을 파일이나 저장소에서 다시 읽게 고치거나, 재시작을 회전 절차의 한 걸음으로 넣는다.

### 2. 새 인스턴스가 빈 비밀값을 읽고 죽는다

- **현상**: 회전 스크립트가 도는 시각에 뜬 인스턴스만 기동에 실패한다. 다시 띄우면 된다.
- **보이는 형태**: 기동 로그의 "비밀번호가 비어 있다" · 키 파일 파싱 오류. 재현되지 않는다.
- **원인**: 스크립트가 비밀값 파일을 제자리에 덮어썼다. 길이를 0으로 줄인 뒤 쓰는 사이에 읽은 프로세스가 빈 파일이나 잘린 파일을 봤다(실험 2).
- **대처**: 옆에 새 파일을 다 쓰고 `rename`한다. 짝이 맞아야 하는 파일들은 폴더째로 바꾸고, 읽는 쪽은 폴더를 먼저 확정한 뒤 그 안에서 읽는다. 읽는 쪽은 빈 값을 유효한 값으로 받지 않고 오류로 다룬다(적용 2의 `read`).

### 3. 포크의 풀 리퀘스트가 배포 키를 가져갔다

- **현상**: 바깥 기여자의 풀 리퀘스트가 열린 직후 클라우드 감사 로그에 모르는 주소의 호출이 보인다.
- **보이는 형태**: 워크플로 실행 기록에 풀 리퀘스트가 고친 빌드 스크립트가 돌았고, 그 작업의 환경에 배포 키가 있었다.
- **원인**: 워크플로가 `pull_request_target`으로 돌면서 풀 리퀘스트의 코드를 체크아웃해 실행했다. 2026년에 바뀐 기본값(6절)이 닿지 않는 워크플로다 — 옛 판으로 고정한 `actions/checkout`, `git fetch`로 받은 코드, 정책으로 허용한 트리거. 기본 브랜치의 권한과 비밀값이 있는 자리에서 바깥 코드가 돌았다(6절).
- **대처**: 그 키를 바로 폐기하고 회전한다. `actions/checkout`을 새 판의 SHA로 올린다. 바깥 코드를 빌드하는 워크플로는 `pull_request`로 돌려 비밀값 없이 둔다. 배포 키는 OIDC로 바꾸고 환경과 필수 검토자 뒤에 둔다.

### 4. 로그 마스킹을 지나 비밀값이 찍혔다

- **현상**: CI 로그나 애플리케이션 로그에서 비밀값이 발견된다. 마스킹 기능은 켜져 있었다.
- **보이는 형태**: 값이 base64로 감싸인 채 찍혔거나, JSON 한 덩어리로 등록한 비밀값의 일부 필드만 찍혔거나, 오류 글에 접속 문자열이 통째로 들어 있다.
- **원인**: 마스킹은 등록된 값과 같은 글자를 찾는다. 변형된 값과 값에서 만들어 낸 값은 다른 글자다(6절).
- **대처**: 그 로그를 지우고 값을 회전한다(Actions 문서의 권고 그대로다). 비밀값은 값 하나씩 따로 등록하고, 변형해서 쓰는 값은 따로 마스킹에 등록한다. 애플리케이션 쪽은 [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md)의 로그 마스킹과 같은 규칙을 쓴다.

### 5. 비밀 저장소가 죽자 새 인스턴스가 뜨지 못한다

- **현상**: 비밀 저장소에 장애가 난 동안 이미 돌던 인스턴스는 멀쩡한데, 오토스케일링이 띄운 새 인스턴스와 재배포한 인스턴스가 기동에 실패한다.
- **보이는 형태**: 기동 로그에 저장소 호출의 타임아웃. 트래픽이 느는 시간대에 용량이 모자란다. 동적 비밀값을 쓰면 수명이 끝난 인스턴스부터 차례로 인증에 실패한다.
- **원인**: 저장소가 기동 경로와 갱신 경로에 있다(4절). 저장소의 가용성이 서비스의 가용성을 누른다.
- **대처**: 저장소를 그만한 가용성으로 운영한다. 수명은 저장소의 복구 시간보다 넉넉히 잡는다(해석). 갱신에 실패하면 가진 값을 수명 끝까지 쓰면서 경보를 낸다. 저장소가 죽었을 때 쓸 비상 자격 증명을 다른 수단에 두고, 꺼내는 절차를 연습한다.

### 6. 검사를 켰는데 비밀번호가 저장소에 들어갔다

- **현상**: 커밋 전 훅과 CI 검사가 초록인데, 설정 파일에 운영 DB 비밀번호가 올라가 있다.
- **보이는 형태**: 값이 사람이 지은 낱말 조합이거나, 변수 이름에 `key` · `password` 같은 낱말이 없거나, 줄 끝에 허용 표시가 붙어 있거나, baseline 파일에 들어 있다.
- **원인**: 스캐너는 꼴 · 이름 · 무작위성으로 찾는다. 셋 다 벗어난 값은 지나간다(실험 4의 ④ · ⑤ · ⑦).
- **대처**: 값을 회전한다. 비밀값을 기계가 만든 무작위 값으로 통일하고, 조직의 값에 맞는 꼴(접두어)을 정해 규칙을 더한다. 허용 표시와 baseline의 변경을 코드 리뷰에서 본다. 검사는 그물 하나이고, 값을 저장소에 두지 않는 전달 길이 본래의 방어다.

## 핵심 문장

- 전달 길을 고르는 일은 비밀값이 지나는 자리를 줄이고, 자리마다 읽을 수 있는 쪽을 좁히는 일이다.
- 환경 변수는 띄울 때 굳고 자식에게 번진다. 파일은 경로만 건네고 다시 읽을 수 있다. 저장소는 값 대신 신원을 건네고 그 대가로 기동 경로에 들어온다.
- 회전은 새 값을 더하고, 쓰는 쪽을 옮기고, 옛 값을 빼는 세 걸음이다. 겹침 구간은 쓰는 쪽이 새 값을 집어 가는 가장 긴 시간보다 길어야 한다.
- 옛 값은 달력이 아니라 "마지막으로 쓰인 때"를 보고 뺀다. 다시 읽지 않는 프로세스 하나가 회전 전체를 깬다.
- CI에 건넨 비밀값은 거기서 도는 코드 전부가 읽는다. 바깥 코드가 도는 자리에는 건네지 않고, 오래 사는 키는 짧은 수명의 신원으로 바꾼다.
- 유출 검사는 들어가기 전과 들어간 뒤에 모두 걸고, 놓치는 것이 있다는 전제로 쓴다. 찾으면 지우기보다 회전이 먼저다.

## 관련 주제·근거

- 선행
  - [09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md) — 키 수명 · 봉투 암호화 · 시크릿을 코드 밖에(6절) · 유출 대응 순서(적용 4)
  - [software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md) — 설정을 환경으로 · 이미지 레이어에 남는 비밀(4절)
- 후속 · 연결
  - [37-security-incident-response-and-forensics](../37-security-incident-response-and-forensics/2-summary.md) — 침해 뒤의 회전 범위와 차례 · [36-federation-sso-and-workload-identity](../36-federation-sso-and-workload-identity/2-summary.md) — 값 대신 신원(서비스 계정 토큰 · 워크로드 연합)
  - [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md) · [17-refresh-token-rotation-and-revocation](../17-refresh-token-rotation-and-revocation/2-summary.md) — 서명 키와 토큰의 회전
  - [25-supply-chain-security](../25-supply-chain-security/2-summary.md) · [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) · [engineering-practice/15-security-standards](../../engineering-practice/15-security-standards/2-summary.md) — 파이프라인과 자동 검사
  - [os/41-shell-pipes-and-process-environment](../../os/41-shell-pipes-and-process-environment/2-summary.md) · [os/45-linux-service-management](../../os/45-linux-service-management/2-summary.md) · [os/40-users-permissions-and-capabilities](../../os/40-users-permissions-and-capabilities/2-summary.md) — 환경의 상속 · 유닛 · 파일 권한
  - [reliability/54-container-orchestration-and-reconciliation](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md) · [reliability/56-configuration-change-safety](../../reliability/56-configuration-change-safety/2-summary.md) · [database/21-connection-pooling](../../database/21-connection-pooling/2-summary.md) · [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md)
- 전달(2027-01-01에 받음)
  - The Twelve-Factor App, III. Config <https://12factor.net/config>
  - systemd "System and Service Credentials"(환경 변수의 문제 · 특징 1 ~ 6 · `LoadCredential=` · `SetCredential=`의 경고) <https://systemd.io/CREDENTIALS/>
  - Kubernetes 문서 "Secrets"(etcd에 암호화되지 않은 저장 · 파드를 만들 수 있으면 읽을 수 있다 · `tmpfs` · 볼륨의 갱신과 `subPath`) <https://kubernetes.io/docs/concepts/configuration/secret/> · "Good practices for Kubernetes Secrets"(base64 · Secrets Store CSI Driver) <https://kubernetes.io/docs/concepts/security/secrets-good-practices/> · "Distribute Credentials Securely Using Secrets"(`0644` · `defaultMode` · 환경 변수는 재시작해야 바뀐다) <https://kubernetes.io/docs/tasks/inject-data-application/distribute-credentials-secure/>
  - Kubernetes 소스 `pkg/volume/util/atomic_writer.go`(`Write`의 주석 1 ~ 12 · `..data` · `..data_tmp`, `master` 브랜치) <https://github.com/kubernetes/kubernetes/blob/master/pkg/volume/util/atomic_writer.go>
  - Docker 문서 "Secrets in Compose"(`/run/secrets/<이름>` · 환경 변수의 위험) <https://docs.docker.com/compose/how-tos/use-secrets/>
  - proc_pid_environ(5) <https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html> · rename(2) <https://man7.org/linux/man-pages/man2/rename.2.html>
- 저장소와 회전
  - OWASP Secrets Management Cheat Sheet — 2.1 · 2.3 · 2.4 · 2.4.1 · 2.7(노출 경로 · 만료) · 2.9 · 2.11 · 3 · 5.1 · 5.2 · 6.2 · 8.1 <https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html>
  - AWS Secrets Manager User Guide "Lambda rotation functions"(걸음 넷) <https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_lambda-functions.html> · "Lambda function rotation strategies"(single user · alternating users) <https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotation-strategy.html> · "What's in a Secrets Manager secret?"(버전의 표시 셋) <https://docs.aws.amazon.com/secretsmanager/latest/userguide/whats-in-a-secret.html>
  - HashiCorp Vault 문서(v2.x) "Database secrets engine"(동적 자격 증명 · 고유한 사용자 이름 · TTL의 기본값) <https://developer.hashicorp.com/vault/docs/secrets/databases> · "Lease, renew, and revoke" <https://developer.hashicorp.com/vault/docs/concepts/lease>
- CI와 유출 검사
  - GitHub 문서 "Secrets"(명시해야 읽는다 · 환경 비밀값의 검토자 · 마스킹은 보장이 아니다) <https://docs.github.com/en/actions/concepts/security/secrets> · "Secrets reference"(읽는 때 · 자동으로 마스킹하는 것) <https://docs.github.com/en/actions/reference/security/secrets> · "Secure use reference"(쓰기 권한과 비밀값 · 구조화된 데이터 · `pull_request_target` · 남의 액션 · SHA 고정) <https://docs.github.com/en/actions/reference/security/secure-use>
  - GitHub 문서 "Events that trigger workflows"(포크의 풀 리퀘스트 · `pull_request_target`) <https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows> · "Securely using pull_request_target"(기본 정책 · `actions/checkout`의 보호) <https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target> · "Managing GitHub Actions settings for a repository"(비공개 저장소의 포크 설정) <https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository> · "OpenID Connect" <https://docs.github.com/en/actions/concepts/security/openid-connect> · "Workflow commands"(`::add-mask::`) <https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands>
  - GitHub Changelog(2026) — `actions/checkout`의 새 기본값 <https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout/> · 공개 저장소의 `pull_request_target` 기본 차단 <https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/>
  - GitHub 문서 "Push protection" <https://docs.github.com/en/code-security/concepts/secret-security/push-protection> · "Secret scanning"(이력 전체 · 회전이 먼저) <https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning>
  - gitleaks README와 v8.30.1의 기본 설정 `config/gitleaks.toml`(규칙 `aws-access-token` · `generic-api-key` · 허용 목록 · stopwords) <https://github.com/gitleaks/gitleaks> · <https://github.com/gitleaks/gitleaks/blob/v8.30.1/config/gitleaks.toml>
  - OWASP CI/CD Security Cheat Sheet "Secrets Management" <https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · ext4, 2027-01-01)
  - JDK 21.0.5 temurin · bash 5.2.21: 환경 변수와 파일로 건넨 값의 갱신 · 자식 프로세스로의 번짐 · `/proc/self/environ`
  - JDK 21.0.5 temurin: 제자리 덮어쓰기와 `rename`을 읽는 쪽에서 세기(열 번) · 짝이 맞아야 하는 두 파일을 바꾸는 방법 셋(다섯 번) · 회전 모형 아홉 가지 · `ReloadingSecret`
  - gitleaks 8.30.1 · git 2.43.0: 일회용 저장소의 작업 폴더 검사와 이력 검사 · 디코딩 · 허용 표시 · baseline
  - 돌리지 않은 것: 쿠버네티스의 Secret 볼륨과 갱신 지연 · systemd의 `LoadCredential=`(권한 필요) · Vault · AWS Secrets Manager · GitHub Actions의 워크플로와 푸시 보호 · 실제 DB의 비밀번호 회전(Docker를 쓰지 않는 조건). 이들은 문서의 문장으로만 적었다
