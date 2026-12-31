# security/37-security-incident-response-and-forensics — 보안 사고 대응과 포렌식: 격리 · 증거 보존 · 키 회전 · 알림 의무 — 정리 (힌트)

## 해결하는 문제

[26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md)는 사건이 나기 전에 무엇을 남겨 둘지를 다뤘다.\
[reliability/26-incident-response-and-postmortem](../../reliability/26-incident-response-and-postmortem/2-summary.md)는 장애가 났을 때의 지휘 · 완화 우선 · 포스트모템을 다뤘다.\
이 글은 그 둘 사이의 빈자리를 다룬다. 고장이 아니라 **침해**를 알았을 때, 곧 누군가 우리 시스템 안에 들어와 있다는 것을 알았을 때 무엇을 어떤 차례로 하는가.\
장애 대응의 습관(재시작 · 롤백 · 빨리 원래대로)을 그대로 쓰면 세 가지를 잃는다. 무슨 일이 있었는지 말해 줄 증거, 공격자가 이미 복사해 간 열쇠를 바꿀 기회, 법이 정한 통지 기한이다.\
뒤로는 키를 바꾸는 절차 자체인 [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md) · [17-refresh-token-rotation-and-revocation](../17-refresh-token-rotation-and-revocation/2-summary.md), 실제 사건을 읽는 [30-security-incidents](../30-security-incidents/2-summary.md)로 이어진다.

```text
  장애                                   침해
  원인: 고장 · 실수                        원인: 사람(공격자) — 내 대응을 보고 움직인다
  목표: 서비스를 되살린다                   목표: 넓어지지 않게 막고 · 쫓아내고 · 무슨 일이 있었는지 안다
  재시작 · 롤백 = 좋은 완화                 재시작 = 증거를 지운다 · 롤백해도 복사해 간 열쇠는 그대로다
  끝: 지표가 돌아왔다                      끝: 남은 접근이 없다 + 알릴 곳에 알렸다
```

- *침해(compromise)*: 권한 없는 쪽이 시스템이나 자격 증명을 실제로 손에 넣은 상태. 이 글의 "사고"는 침해가 일어났거나 의심되는 보안 사고다.
- *격리(containment)*: 사고가 넓어지지 않게 막는 것(NIST SP 800-61r3 RS.MI-01). 고치는 것이 아니다.
- *디지털 포렌식(digital forensics)*: 공격자가 장치에서 한 일을 전부 알아내는 과정(Building Secure and Reliable Systems 17장). NIST SP 800-86은 데이터의 무결성을 지키면서 식별 · 수집 · 검사 · 분석하는 일이라고 적는다.
  - 흔한 오해: 포렌식은 법정에 갈 때만 한다 → SP 800-61r3은 관리 연속성 절차를 갖춘 정식 증거 수집을 사고마다 하지는 않을 수 있다고 적으면서도, 모은 사고 데이터는 그래도 증거라고 적는다. 범위를 정하고 통지할 내용을 채우는 데 쓰인다.

쉬운 예: 집에 도둑이 든 것을 알았을 때.\
창문을 고치고 어질러진 방을 치우면 집은 금방 원래대로 보인다. 그런데 도둑이 현관 열쇠를 복사해 갔다면 창문을 고쳐도 다시 들어온다. 방을 먼저 치웠다면 무엇이 없어졌는지, 어디로 들어왔는지 알 길이 없다. 옆집에 맡아 둔 물건이 없어졌다면 옆집에 알려야 한다.

똑같은 구조다. 실무 예:

- 웹 서버에서 모르는 프로세스가 돈다는 경보가 왔다. 담당자가 서버를 지우고 새로 띄웠다. 그 서버의 환경 변수에 있던 DB 비밀번호와 API 키가 나갔는지, 언제부터였는지 답할 자료가 없다.
- 결제 API 키가 밖에서 쓰였다. 그 키 하나를 바꿨다. 같은 서버에 있던 서명 키로 공격자가 만든 관리자 토큰은 계속 통한다.

## 동작·원리

### 1. 장애 대응과 다른 점 — 반대편에 사람이 있다

지휘자 · 역할 나눔 · 사고 문서 · 인수인계는 reliability/26의 것을 그대로 쓴다. 다시 정의하지 않는다. 달라지는 것은 넷이다.

| 달라지는 것 | 장애 | 침해 |
|---|---|---|
| 원인의 성질 | 고장은 내 대응을 보지 않는다 | 공격자는 내 대응을 보고 숨거나, 다른 길을 만들거나, 망가뜨린다 |
| 증거 | 원인을 찾는 데 쓰고 끝난다 | 범위 산정 · 통지 · 고소의 근거다. 다루는 방식까지 기록한다 |
| 자격 증명 | 그대로 둔다 | 뚫린 곳이 들고 있던 것은 복사됐다고 보고 바꾼다 |
| 바깥의 시계 | 없다(내부 SLO) | 법과 계약이 정한 통지 기한이 있다 |

- 첫 줄이 나머지를 낳는다. Building Secure and Reliable Systems 18장의 문장: "there’s a human on the other side of the attack who is reacting to your incident response."
- 그래서 대응을 감추는 일이 따로 생긴다. 같은 책 17장은 이를 *운영 보안(operational security, OpSec)*이라 부르고 대응 활동을 비밀로 지키는 실천이라고 정의한다.
- 17장이 드는 흔한 실수 가운데 넷:
  - 공격자가 볼 수 있는 매체(예: 이메일)로 사고를 이야기하거나 기록한다.
  - 침해된 서버에 로그인한다. 쓸 만한 자격 증명을 공격자에게 내주는 일이다.
  - 조사가 끝나기 전에 계정을 잠그거나 비밀번호를 바꾼다.
  - 공격의 범위를 알기 전에 시스템을 내린다.
- 뒤의 둘은 "빨리 막아라"와 부딪친다. 3절이 그 맞바꿈이다.

### 2. 대응의 흐름 — 탐지에서 복구까지

```text
  준비 ─> 탐지 · 분석 ─> 격리 ─> 근절 ─> 복구 ─> 사후 활동
   ↑            │           │                       │
   │            └ 증거 수집은 여기서 시작해 격리와 나란히 간다(4절)
   │                        └ 통지 기한의 시계는 "알게 된 때"에 이미 돌고 있다(6절)
   └────────────── 배운 것을 준비로 되돌린다 ──────────┘
```

- 이 그림의 단계 이름은 NIST SP 800-61 개정 2판(2012-08)의 생명주기다. 준비 / 탐지 · 분석 / 격리 · 근절 · 복구 / 사후 활동의 네 묶음이다.
- 개정 3판(2025-04)은 2판을 대체했고 틀을 바꿨다. 사고 대응을 CSF 2.0의 여섯 기능(Govern · Identify · Protect · Detect · Respond · Recover)에 얹는다. 3판이 드는 까닭: 2판 때는 사고가 드물고 대응과 복구가 대개 하루 이틀에 끝났지만, 지금은 자주 일어나고 복구에 흔히 몇 주나 몇 달이 걸린다. 그래서 배운 것을 복구가 끝난 뒤로 미루지 않고 찾는 대로 나눈다.
- 3판은 어느 모형을 쓰든 조직에 맞는 것을 쓰라고 적는다. 이 글은 차례가 눈에 보이는 2판의 이름으로 설명한다.
- *근절(eradication)*: 지속 수단과 들어온 길을 없애는 것. 3판의 예는 악성 코드 삭제, 침해된 계정 비활성화, 쓰인 취약점 전부의 식별과 완화다(RS.MI-02).
- *지속 수단(persistence)*: 처음 들어온 길이 막혀도 다시 들어오려고 공격자가 심어 둔 것. 손에 넣은 계정의 자격 증명이나 권한 그룹을 고쳐 접근을 이어 가는 것이 한 예다(MITRE ATT&CK T1098 Account Manipulation).

### 3. 격리 — 넓어지는 것을 막되 증거와 맞바꾼다

격리는 결정이다. SP 800-61r2 §3.3.1은 격리의 핵심이 결정(시스템을 내릴지, 네트워크에서 뗄지, 기능을 끌지)이고, 미리 정해 둔 전략과 절차가 있으면 훨씬 쉽다고 적는다. 같은 절이 드는 기준 여섯:

- 자원의 피해와 도난 가능성 · **증거 보존의 필요** · 서비스 가용성 · 전략을 실행하는 데 드는 시간과 자원 · 전략의 효과(부분 격리인가 전부인가) · 그 조치를 유지할 기간

| 격리 수단 | 얻는 것 | 잃는 것 |
|---|---|---|
| 전원을 끈다 · 인스턴스를 지운다 | 그 서버로는 더 못 한다 | 메모리 · 프로세스 · 연결 목록이 사라진다. 복사해 간 자격 증명은 그대로다 |
| 네트워크에서 뗀다(방화벽 규칙 · 격리망) | 바깥과의 통로가 끊기고 메모리는 남는다 | 열려 있던 연결의 목록을 잃을 수 있다. 공격자가 알아챈다. 끊긴 것을 보고 지우게 만든 프로그램이 있을 수 있다 |
| 계정 잠금 · 자격 증명 폐기 | 그 열쇠로는 더 못 들어온다 | 공격자가 알아챈다. 다른 열쇠와 지속 수단은 남는다 |
| 지켜보며 미룬다 | 범위를 더 안다 | 그동안 피해가 는다 |

- 네트워크에서 떼는 것도 무해하지 않다. SP 800-61r2는 침해된 호스트의 악성 프로세스가 다른 호스트에 주기적으로 핑을 보내다가, 격리로 핑이 실패하면 디스크를 덮어쓰거나 암호화할 수 있다는 예를 든다. RFC 3227 §2.2도 네트워크에서 떨어진 것을 알아채 증거를 지우는 "deadman switches"를 경고한다.
- 미루는 것도 위험하다. SP 800-61r2는 격리를 미루는 전략이 위험하다고 적는다. 공격자가 권한을 올리거나 다른 시스템을 침해할 수 있기 때문이다. 3판도 같은 경고를 싣고, 공격자를 샌드박스로 돌려 지켜보는 전략은 법무와 먼저 상의하라고 적는다(RS.MI). 2판은 더 세게 적는다. 샌드박스가 아닌 방식으로 공격자를 지켜보는 것은 쓰지 말아야 하고, 침해를 알고도 내버려 둔 시스템이 다른 시스템의 공격에 쓰이면 조직이 책임을 질 수 있다.
- 무게를 두는 곳이 다른 출처도 있다. Building Secure and Reliable Systems 18장은 공격을 다 이해할 때까지 쫓아내기를 기다리라는 것이 요즘의 합의라고 적은 뒤, 바로 조건을 단다. 공격자가 이미 위험한 일(민감한 데이터를 가져가기 · 시스템 파괴)을 하고 있으면 전체 그림이 없어도 움직일 수 있다. 다만 그때는 공격자가 내 수를 보고 다음 수를 두는 판에 들어간다는 것을 알고 준비하라고 한다.
- 정리하면 물음은 둘이다(해석). 지금 피해가 늘고 있는가. 내가 끊으려는 길이 공격자가 가진 길의 전부인가. 앞이 "예"면 뒤를 몰라도 끊는다. 앞이 "아니오"면 뒤를 "예"로 만든 다음 한꺼번에 끊는다.
- 기본으로 고를 만한 것은 **끄지 않고 떼기**다(해석). 메모리와 디스크를 남긴 채 통로를 끊는다. 4절의 수집이 그 뒤에 온다. 다만 떼면 연결 목록을 모을 기회가 사라질 수 있으므로(4절), 피해가 늘고 있지 않으면 연결과 로그인 세션의 목록을 먼저 뜨고 뗀다.

### 4. 증거 보존 — 사라지는 차례로 모으고 사본으로 일한다

```text
  빨리 사라진다                                                           오래 남는다
  레지스터 · 캐시 > 라우팅 표 · ARP 캐시 · 프로세스 표 · 커널 통계 · 메모리 > 임시 파일 시스템 > 디스크
      > 그 시스템에 관한 원격 로그 · 모니터링 데이터 > 물리 구성 · 네트워크 토폴로지 > 보관 매체
```

- *휘발성 순서(order of volatility)*: 증거를 모으는 차례. 빨리 사라지는 것부터 모은다. 위의 목록은 RFC 3227 §2.1이 "전형적인 시스템"의 예로 든 것이다.
- *휘발성 데이터(volatile data)*: 전원이 꺼지거나 시간이 지나면 사라지는 살아 있는 시스템의 데이터(SP 800-86 §3.1.2). 같은 문서 §5.2.1의 문장이 격리와의 충돌을 그대로 말한다. 전원을 끄는 것은 물론 **네트워크에서 떼는 것만으로도** 중요할 수 있는 정보를 모을 기회가 사라질 수 있다.
- SP 800-86 §5.2.1.3이 권하는 휘발성 데이터의 수집 차례: 네트워크 연결 → 로그인 세션 → 메모리 내용 → 실행 중인 프로세스 → 열린 파일 → 네트워크 설정 → 운영체제 시각. 연결과 세션이 앞인 까닭은 시간이 지나면 끊기거나 바뀌기 때문이다.
- 지킬 것 다섯(RFC 3227 §2 · §2.2 · §5, SP 800-86 §4.2):
  - **수집이 끝나기 전에 끄지 않는다.** 많은 증거가 사라지고, 공격자가 시작 · 종료 스크립트를 고쳐 증거를 지우게 해 두었을 수 있다.
  - **그 시스템의 프로그램을 믿지 않는다.** 수집 도구는 보호된 매체에서 가져와 돌린다. 그래도 커널 모듈로 심긴 루트킷이 있으면 도구가 보여 주는 것이 전부가 아닐 수 있다.
  - **수집 먼저, 분석 나중.** 둘 가운데 골라야 하면 모으는 것이 먼저다.
  - **데이터를 덜 바꾼다.** 내용만이 아니라 파일과 폴더의 접근 시각도 바꾸지 않게 한다. RFC는 파일 전부의 접근 시각을 바꾸는 프로그램(`tar` 등)을 돌리지 말라고 적는다.
  - **사본으로 일한다.** 증거 사본에서 분석하지 않고 그것의 사본을 또 만들어 분석한다. SP 800-86은 원본 사본(master copy)과 작업 사본(working copy)을 두라고 적는다.
- 무결성은 해시로 보인다. SP 800-86 §4.2.2는 이미지를 뜨기 전에 원본의 다이제스트를 계산해 적고, 뜬 뒤 사본의 다이제스트와 견주라고 적는다. 2006년의 이 문서는 MD5와 SHA-1을 든다. 지금은 두 함수의 충돌이 알려져 있으므로([04-hash-functions-and-digests](../04-hash-functions-and-digests/2-summary.md)) SHA-256을 쓴다(해석).
- *관리 연속성(chain of custody)*: 증거가 발견된 뒤 누구의 손을 어떻게 거쳤는지의 기록. RFC 3227 §4.1이 적으라는 것은 넷이다. 어디서 · 언제 · 누가 발견하고 모았나. 어디서 · 언제 · 누가 다루거나 살폈나. 누가 어느 기간에 보관했고 어떻게 저장했나. 보관자가 바뀔 때 언제 어떻게 넘겼나. SP 800-61r2 §3.3.2도 증거마다 식별 정보, 다룬 사람, 다룬 시각(시간대 포함), 보관한 곳을 적은 기록을 두라고 적는다.
- 시각을 적을 때는 시스템 시계와 UTC의 차이를 적고, 시각마다 UTC인지 현지 시각인지 밝힌다(RFC 3227 §2). 타임라인을 여러 서버의 로그로 맞출 때 쓰인다.
- 증거는 살아 있는 서버 밖에도 있다. 위 목록의 다섯째가 원격 로그다. 26번이 감사 기록과 그 고정점을 다른 신뢰 영역에 두라고 한 까닭이 여기서 값을 낸다. 공격자는 흔적을 골라 지우거나 고친다(ATT&CK T1070 Indicator Removal).
- 살아 있는 시스템에서 모으는 일 자체에도 값이 있다. SP 800-86 §5.2.1은 모으는 동안 파일과 휘발성 데이터가 바뀔 수 있고, 루트킷이 거짓 정보를 돌려줄 수 있다고 적는다. 모을지 말지를 미리 문서로 정해 두라는 것이 같은 절의 권고다.
- 법정에서 증거로 인정받는 절차와 규칙은 이 글의 범위가 아니다. RFC 3227도 자기 지침이 모든 관할에 맞지는 않을 수 있으니 절차를 그 관할의 수사 기관에 확인받으라고 적는다.

### 실험: 재시작이 지우는 것

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · ext4, 2027-01-01 — `/bin/sleep`을 `updater`라는 이름으로 복사해 띄우고, 그 프로세스가 파일 하나(`staged.txt`)를 연 채로 두었다. 그 뒤 실행 파일과 그 파일을 디스크에서 지웠다. 공격자가 도구를 띄운 뒤 파일을 지우는 흔한 꼴을 흉내 낸 것이다. 해시는 앞 16자만 적었다)

```text
$ sha256sum updater
8ac215ec4c1ce4a9  updater
$ rm updater staged.txt ; ls
(빈 폴더)
$ ls -l /proc/PID/exe /proc/PID/fd/3   (경로의 앞부분은 줄였다)
lrwxrwxrwx /proc/PID/exe -> …/w/updater (deleted)
l-wx------ /proc/PID/fd/3 -> …/w/staged.txt (deleted)
$ sha256sum /proc/PID/exe
8ac215ec4c1ce4a9
$ cat /proc/PID/fd/3
export batch 1: rows=5000
$ cp /proc/PID/exe ../evidence/updater.bin ; cat /proc/PID/fd/3 > ../evidence/staged.txt
$ kill PID  (또는 재부팅)
$ ls -l /proc/PID/exe
ls: '/proc/PID/exe'에 접근할 수 없음: 그런 파일이나 디렉터리가 없습니다
$ ls ; ls ../evidence
staged.txt
updater.bin
```

- 관찰 1: 디스크의 폴더는 비었는데 실행 파일과 열린 파일은 프로세스를 통해 그대로 읽혔다. 해시도 지우기 전과 같다. `proc_pid_exe(5)`는 경로가 지워졌으면 링크에 `(deleted)`가 붙는다고 적는다. 이름이 지워져도 열어 둔 프로세스가 있는 동안 내용이 남는 까닭은 [os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md)가 다룬다.
- 관찰 2: 프로세스를 죽이자 두 길이 함께 사라졌다. 마지막 `ls`의 첫 줄(작업 폴더)은 비어 있고, 남은 것은 죽이기 전에 떠 둔 사본뿐이다. "일단 재시작"이 지우는 것이 이것이다.
- 한계: 같은 사용자의 프로세스라서 읽을 수 있었다. 다른 사용자의 프로세스면 권한이 필요하다(`proc_pid_exe(5)` — ptrace 읽기 권한 검사). 메모리 전체를 뜨는 일은 돌리지 않았다.

### 실험: 조사하는 손이 증거를 바꾼다

(실험, 같은 PC · ext4(`rw,relatime`) · coreutils 9.4, 2027-01-01 — `host/`에 로그 한 줄과 스크립트 하나를 2026-12-27의 시각으로 만들어 두고, 조사자가 하는 일을 차례로 했다. 주소는 문서용 예시 대역이다)

```text
--- (1) 처음 상태
host/.cache.sh  access=2026-12-27 03:14:02  modify=2026-12-27 03:14:02
--- (2) dd iflag=noatime 으로 읽은 뒤
host/.cache.sh  access=2026-12-27 03:14:02  modify=2026-12-27 03:14:02
--- (3) cat 으로 한 번 읽은 뒤
host/.cache.sh  access=2027-01-01 02:05:26  modify=2026-12-27 03:14:02
--- (4) 사본의 시각: cp 와 cp -p
host/auth.log  modify=2026-12-27 03:12:44
evidence/auth.log.plain  modify=2027-01-01 02:05:26
evidence/auth.log  modify=2026-12-27 03:12:44
--- (5) 모은 직후의 해시 목록
6271b6f7a1f637ee  auth.log
a82de010818a1774  cache.sh
--- (6) 분석 중에 원본 사본에 한 글자가 바뀜(203.0.113.7 → 203.0.113.8)
evidence/auth.log  modify=2026-12-27 03:12:44
크기 69B (바뀌기 전과 같음)
auth.log: 실패
cache.sh: 성공
sha256sum: 경고: 처리한 검사합 1개가 일치하지 않습니다
```

- 관찰 1: `cat` 한 번에 접근 시각이 조사한 시각으로 바뀌었다. "공격자가 이 파일을 마지막으로 읽은 때"라는 단서가 조사자의 손으로 덮였다. `mount(8)`은 `relatime`에서 앞선 접근 시각이 수정 시각보다 이르거나 같을 때, 그리고 하루 넘게 묵었을 때 접근 시각을 고친다고 적는다. 그래서 묵은 파일은 한 번 읽는 것만으로 바뀐다.
- 관찰 2: 접근 시각을 고치지 않고 읽는 길이 있다((2) — 파일의 소유자가 쓸 수 있는 `O_NOATIME`). 쓰기를 막은 채 붙이거나 디스크 사본을 떠서 일하는 것이 같은 목적의 큰 수단이다.
- 관찰 3: 그냥 복사한 사본은 수정 시각이 복사한 때가 된다. `cp -p`는 시각을 지킨다.
- 관찰 4: 사본의 한 글자가 바뀌었는데 크기와 수정 시각은 그대로였다. 모은 직후에 적어 둔 해시 목록만이 그것을 드러냈다. 해시 목록은 증거와 다른 곳에 두어야 한다 — 같은 곳에 두면 함께 고쳐진다(26번의 고정점과 같은 까닭이다).

### 5. 키 회전 — 닿은 것 전부를, 쫓아낸 뒤에

뚫린 자산이 들고 있던 자격 증명은 복사됐다고 본다. Building Secure and Reliable Systems 18장은 공격자가 그 파일을 볼 수 있었는지를 따지라고 적고(실제로 열어 봤는지는 증명하지 못할 수 있다), 그런 서비스 키는 보수적으로 바꾸라고 적는다.

```text
  web-1(뚫림) ── 들고 있다 ──> db-password ── 연다 ──> orders-db ── 들고 있다 ──> partner-webhook-secret
       │                      payment-api-key ──> 결제사
       └────────────────────> jwt-signing-key ──> admin-api ── 들고 있다 ──> cloud-deploy-token ──> 아티팩트 버킷
```

- 회전할 범위는 경보에 찍힌 키 하나가 아니라 **뚫린 곳에서 닿는 것 전부**다. 자산이 든 자격 증명, 그 자격 증명이 여는 자산, 그 자산이 든 자격 증명으로 이어 간다. 그래프에서 닿는 것을 모으는 일이다.
- 바꾸는 것만으로는 모자란 것이 둘 있다.
  - **이미 내준 것**: 키를 바꿔도 옛 키로 내준 세션과 토큰이 살아 있을 수 있다. 세션은 [11-sessions-and-cookie-security](../11-sessions-and-cookie-security/2-summary.md), refresh 토큰은 17번, 서명 키로 만든 토큰은 13번의 "옛 키를 뺀다"가 그 일이다. 클라우드의 예: AWS IAM은 역할의 세션을 무효로 만드는 수단을 따로 둔다. `AWSRevokeOlderSessions`라는 인라인 정책을 역할에 붙여, 정한 시각 전에 그 역할을 맡은 세션의 모든 권한을 거부한다. 문서는 그 시각 뒤에 역할을 맡은 쪽에는 이 정책이 걸리지 않는다고 적는다.
  - **공격자가 만든 것**: 공격자가 심은 계정 · 토큰 · SSH 키는 우리 회전 목록에 없다. SP 800-61r3 RS.AN-08은 표적으로 알려진 자산만이 아니라 다른 잠재 표적에서도 침해 지표와 지속의 흔적을 찾으라고 적는다.
- 차례가 결과를 바꾼다. 공격자가 아직 읽을 수 있는 자리에 새 키를 놓으면 새 키가 또 나간다. AWS의 예에서도 역할을 다시 맡을 수 있는 발판이 남아 있으면 새 세션을 받는다.
- 여럿을 바꿀 때의 우선순위: 같은 책 18장은 관리자 자격 증명, 침해가 확인된 계정, 민감한 자원을 여는 계정을 앞에 두라고 적는다.
- 저장소에 올라간 비밀값도 같다. GitHub 문서는 먼저 폐기하거나 회전하라고 적고, 그러고 나면 대개 이력을 다시 쓸 필요가 없다고 적는다. 유출된 키 하나를 바꾸는 순서는 [09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md)의 적용 4에 있다.

### 실험: 회전 목록과 대응의 차례

(실험, 같은 PC · JDK 21.0.5 temurin, 2027-01-01 — 위 그림의 자산과 자격 증명을 그래프로 적고 `web-1`에서 닿는 것을 너비 우선으로 모았다. 이어서 대응의 차례를 여섯 가지로 바꿔 가며, 방어자가 한 걸음 할 때마다 공격자도 한 번 움직이게 했다. 공격자는 발판이 있는 자산의 값을 다시 읽는다. 탐지 시점에 공격자는 `web-1`에 웹셸을 두었고 관리 API에 자기 토큰 하나를 심어 두었다. `db-password`는 안쪽 망에서만 쓸 수 있다고 두었다. 정의에서 따라 나오는 셈이고 실제 시스템이 아니다)

```text
--- (1) web-1 이 뚫렸을 때 닿는 것
경보에 찍힌 키        : 1개 [payment-api-key]
닿는 자격 증명(회전) : 5개 [db-password, payment-api-key, jwt-signing-key, partner-webhook-secret, cloud-deploy-token]
닿는 자산(조사)      : 6개 [web-1, orders-db, payment-provider, admin-api, partner-callback, artifact-bucket]
닿지 않는 자격 증명  : [ops-ssh-key]
--- (2) 대응의 차례 (탐지 시점: web-1 에 웹셸, 관리 API 에 공격자가 심은 토큰 하나)
A 경보의 키만 회전                        남은 접근 6개 [web-1 의 웹셸, 심어 둔 토큰, payment-api-key, jwt-signing-key, cloud-deploy-token, db-password]
B 격리 → 경보의 키만 회전                   남은 접근 3개 [심어 둔 토큰, jwt-signing-key, cloud-deploy-token]
C 격리 → 닿는 것 전부 회전                  남은 접근 2개 [심어 둔 토큰, cloud-deploy-token]
D 닿는 것 전부 회전 → 격리                  남은 접근 4개 [심어 둔 토큰, payment-api-key, jwt-signing-key, cloud-deploy-token]
E 격리 → 지속 수단 제거 → 전부 회전            남은 접근 0개 []
F 격리 → 전부 회전 → 지속 수단 제거            남은 접근 1개 [cloud-deploy-token]
```

- 관찰 1: 경보가 말한 것은 키 하나인데 닿는 자격 증명은 다섯이다. `ops-ssh-key`는 `web-1`에서 닿지 않으므로 목록에 없다. 범위는 그래프가 정한다.
- 관찰 2: A는 바꾼 키까지 남았다. 웹셸이 살아 있어 새 값을 다시 읽었기 때문이다. D도 같다. 전부 바꿨지만 격리 전에 바꿨으므로 새 값 넷 가운데 밖에서 쓸 수 있는 셋이 나갔다.
- 관찰 3: C는 목록이 맞고 격리도 먼저 했는데 둘이 남았다. 공격자가 심은 토큰은 우리 목록에 없었고, 그 토큰으로 관리 API에 들어가 새 `cloud-deploy-token`을 읽었다.
- 관찰 4: E와 F는 같은 세 걸음이고 차례만 다르다. 지속 수단을 없애기 전에 회전한 F는 새 키 하나를 잃었다. 차례는 **발판을 끊고 → 심은 것을 없애고 → 그다음에 바꾼다**이다.
- 한계: 모형의 공격자는 `web-1`과 관리 API의 값만 읽고 `orders-db`는 읽지 않는다. 실제로는 웹셸에서 `db-password`로 `partner-webhook-secret`까지 갈 수 있으므로, 그 키를 바꾸지 않은 A와 B의 남은 접근은 더 많을 수 있다. 또 공격자의 수를 "다시 읽는다" 하나로 두었다. 실제 공격자는 격리를 보고 새 지속 수단을 만들 수 있다. 그래서 3절의 "가진 길 전부를 한꺼번에"가 필요하다.

### 6. 알림 의무 — 시계는 알게 된 때부터 돈다

SP 800-61r3은 사고의 소통을 넷으로 나눈다. 대응하는 쪽끼리의 조율, 영향을 받은 고객 · 직원 · 협력사 · 규제 기관에 공식으로 알리는 **통지(notification)**, 언론 대응 같은 공개 소통, 위협 정보의 자발적 공유다. 법이 기한을 다는 것은 둘째다.

- 3판의 권고(RS.CO): 통지는 조직의 업종 · 소재지 · 고객의 소재지에 걸리는 지금의 법과 규정에 맞게 한다. 같은 자리에 "Incident notification is an evolving topic"이라고 적는다. 그래서 런북에 기한을 숫자로만 적어 두지 않고 근거 조문과 확인한 날을 함께 적는다.
- 기한이 법에 어떻게 적히는지의 예로 EU의 GDPR을 본다.

| 누구에게 | 언제 | 조건 | 조문 |
|---|---|---|---|
| 감독 기관 | 부당한 지체 없이, 가능하면 **알게 된 때부터 72시간 안에** | 개인의 권리와 자유에 위험을 낳을 것 같지 않은 경우는 빼고 | 33조 1항 |
| (수탁자가) 위탁한 쪽에게 | 알게 된 뒤 부당한 지체 없이 | — | 33조 2항 |
| 정보주체 | 부당한 지체 없이 | 높은 위험을 낳을 것 같을 때 | 34조 1항 |

- 이 표는 2027-01-01에 EUR-Lex에서 본 현행 조문이다. 유럽 위원회는 2025-11-19의 Digital Omnibus 제안에서 감독 기관 통지의 기한을 96시간으로 늘리고 문턱을 위험이 높은 사고 쪽으로 옮기자고 했다. 유럽 의회의 절차 기록(2025/0360(COD))은 같은 날 "Awaiting committee decision"이므로 아직 법이 아니다.
- 72시간을 넘기면 통지에 늦은 까닭을 붙여야 한다(33조 1항). 다 모이지 않은 정보는 나눠서 낼 수 있다(33조 4항). 기다렸다가 완성본을 내라는 구조가 아니다.
- 통지에 넣을 것(33조 3항): 침해의 성격(가능하면 정보주체와 레코드의 범주와 대략의 수), 연락처, 예상되는 결과, 취했거나 취할 조치.
- 통지하지 않는 침해도 **기록은 남긴다**(33조 5항). 사실 · 영향 · 조치를 적고, 감독 기관이 준수를 확인할 수 있어야 한다.
- 암호화가 통지 범위를 줄인다. 34조 3항 (a)는 권한 없는 쪽이 알아볼 수 없게 하는 조치(암호화 등)가 그 데이터에 적용돼 있었으면 정보주체에게 알릴 필요가 없다고 적는다. 5절의 "키가 함께 나갔는가"가 여기서 법의 물음이 된다. 키가 나갔으면 암호화돼 있었다는 말이 성립하지 않는다(해석).
- "알게 된 때"가 기산점이다. EDPB Guidelines 9/2022(2.0판, 2023-03-28 채택)는 보안 사고가 일어나 개인정보가 침해됐다고 **합리적인 수준으로 확신**하게 된 때라고 풀이한다. 제보나 탐지 뒤에 침해가 맞는지 확인하는 짧은 조사 기간에는 아직 알게 된 것으로 보지 않을 수 있지만, 그 초기 조사는 되도록 빨리 시작해야 한다고 적는다.
- 그래서 사건 기록에 세 시각을 따로 적는다. 침입이 일어난 때(나중에 되짚은 것), 탐지한 때, 알게 된 때(누가 무엇을 보고 그렇게 판단했는지와 함께).
- 한국의 개인정보 유출 통지 · 신고(72시간)와 2026-09-11부터의 유출 가능성 통지는 [engineering-practice/17-legal-standards](../../engineering-practice/17-legal-standards/2-summary.md)가 조문과 함께 다룬다. 여기서 다시 적지 않는다.
- 법만이 아니다. 3판은 규제 · 법 · **계약**의 요구에 따라 영향을 받은 제3자에게 알리라고 적는다(RS.CO). 고객사와의 계약에 더 짧은 기한이 적혀 있을 수 있다.

### 실험: 세 시각과 72시간

(실험, 같은 PC · JDK 21.0.5, 2027-01-01 — `java.time`으로 세 시각에서 기한을 셌다. 시각은 지어낸 예다)

```text
침입(되짚음)   2027-01-04 (월) 03:12 KST
경보           2027-01-08 (금) 09:05 KST
알게 된 때     2027-01-08 (금) 18:40 KST
기한(+72시간)  2027-01-11 (월) 18:40 KST  = 2027-01-11T09:40 UTC
침입에서 세면  2027-01-07 (목) 03:12 KST  → 경보보다 29시간 앞
월요일 09:00 에 남은 시간  9시간 40분
```

- 관찰 1: 금요일 저녁에 알게 되면 72시간의 대부분이 주말에 흐른다. 월요일 아침에 시작하면 남은 것은 9시간 40분이다. 이 계산은 72시간을 이어지는 시간으로 센 것이다.
- 관찰 2: 기산점을 침입 시각으로 잘못 잡으면 경보가 울리기도 전에 기한이 지난 것이 된다. 기산점은 침입이 아니라 알게 된 때다.
- 한계: 기간을 세는 규칙의 세부(EDPB 지침이 가리키는 Regulation 1182/71)는 확인하지 않았다. 실제 기한은 법무가 정한다.

### 7. 근절과 복구 — 고치지 않고 새로 짓는다

- 악성 코드만 지우고 계속 쓸 것인가, 새로 설치할 것인가. Building Secure and Reliable Systems 18장은 공격자가 여러 종류를 심었고 그것을 다 알지 못한다면 지우는 쪽은 빠뜨릴 수 있다고 적고, 대개는 알려진 좋은 이미지와 소프트웨어로 처음부터 다시 설치하는 것이 가장 좋다고 적는다.
- 다시 지을 재료가 깨끗한지부터 본다. 같은 장의 경고 둘:
  - 시스템 스냅숏으로 만든 "골든 이미지"에 취약점이나 공격자의 변경이 들어 있으면 복구가 그것을 되살린다. 시스템을 다시 올리기 전에 이미지를 고치고 침해된 스냅숏을 지운다.
  - 백업에도 공격자의 변경이 백업돼 있을 수 있다. 그런 백업은 없애거나, 나중의 분석을 위해 따로 떼어 둔다.
- 복구에 드는 일의 목록(SP 800-61r3 RC): 깨끗한 백업에서 되살리기, 시스템 다시 짓기, 침해된 파일을 깨끗한 판으로 바꾸기, 패치, 비밀번호 바꾸기, 보안 통제 조이기. 백업과 복구 시간의 설계는 [reliability/46-disaster-recovery](../../reliability/46-disaster-recovery/2-summary.md).
- 증거는 복구 뒤에도 둔다. SP 800-61r2 §3.4.3은 대부분의 조직이 사고가 끝난 뒤 몇 달에서 몇 해 동안 증거를 둔다고 적고, 기간을 정할 때 볼 것으로 기소 가능성 · 데이터 보존 정책 · 비용을 든다. 디스크 이미지에는 개인정보가 들어 있으므로 [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md)의 보존 기한과 부딪친다. 둘 다 적어 두고 정한다.
- 사후 검토는 reliability/26의 포스트모템을 쓴다. 들어온 길(진입 결함)과 닿은 범위(피해 반경)를 따로 고친다(30번의 적용 3).

## 쓰이는 자료구조·알고리즘

- **그래프의 도달 가능성(BFS)**: 회전 목록은 "자산 → 든 자격 증명 → 여는 자산"의 간선을 따라 뚫린 곳에서 닿는 정점을 모은 것이다([algorithm/11-bfs](../../algorithm/11-bfs/2-summary.md) · [data-structure/08-graph](../../data-structure/08-graph/2-summary.md)). 평소에 이 그래프가 그려져 있지 않으면 사고 중에 손으로 그리게 된다.
- **암호 해시**: 사본이 원본과 같다는 것, 모은 뒤 바뀌지 않았다는 것을 다이제스트의 일치로 보인다([04-hash-functions-and-digests](../04-hash-functions-and-digests/2-summary.md)).
- **덧붙이기만 하는 기록**: 관리 연속성 기록과 사건 기록은 고치지 않고 덧붙인다. 고친 흔적을 드러내는 해시 체인과 고정점은 [reliability/18-logs-traces-audit-roles](../../reliability/18-logs-traces-audit-roles/2-summary.md).
- **시각 기준 합치기**: 타임라인은 서버마다 시각순으로 쌓인 로그 여럿을 하나로 합친 것이다([algorithm/11-external-sort-and-k-way-merge](../../algorithm/11-external-sort-and-k-way-merge/2-summary.md)). 합치기 전에 시간대와 시계의 차이를 맞춘다([distributed/04-physical-clocks-and-ntp](../../distributed/04-physical-clocks-and-ntp/2-summary.md)).

## 적용 — 풀어나가는 법

### 1. 순서

1. **사고를 선언하고 사건 기록을 연다.** 침해된 범위 밖의 채널과 문서에서 한다(1절의 OpSec). 탐지한 시각을 적는다. 관련 로그의 자동 삭제를 멈춘다(장애 4).
2. **지금 피해가 늘고 있는지 본다.** 늘고 있으면 바로 끊는다. 아니면 공격자가 가진 길을 먼저 센다(3절).
3. **끄지 않고 뗀다.** 바로 끊어야 하는 때가 아니면 연결과 세션의 목록을 먼저 뜬다. 인스턴스는 살려 둔 채 네트워크를 끊고, 클라우드면 디스크 스냅숏을 뜬다.
4. **사라지는 차례로 모은다.** 연결 · 세션 · 프로세스 · 메모리, 그다음 디스크와 원격 로그. 모으자마자 해시를 적고 누가 언제 모았는지 적는다(4절).
5. **닿는 것을 그린다.** 뚫린 자산이 든 자격 증명과 그것이 여는 곳을 이어 회전 목록과 조사 목록을 만든다(5절).
6. **개인정보가 닿는 범위에 있는지 판단하고, 알게 된 시각을 적는다.** 그때부터 통지 기한을 센다(6절). 법무 · 개인정보 담당에게 넘긴다.
7. **발판을 끊고 → 심은 것을 없애고 → 바꾼다.** 옛 키로 내준 세션과 토큰도 끝낸다.
8. **깨끗한 재료로 다시 짓는다.** 이미지와 백업이 침입 시각보다 앞선 것인지 확인한다(7절).
9. **증거의 보존 기한을 정하고 사후 검토를 연다.**

### 2. 증거를 모으는 명령 (셸)

```bash
# 살아 있는 리눅스 호스트에서 — 결과는 그 호스트의 디스크가 아닌 곳(여기서는 붙여 둔 $OUT)에 쓴다
date -u +"%Y-%m-%dT%H:%M:%SZ" > "$OUT/collected-at.txt"   # 시각은 UTC 로, 시스템 시계와의 차이도 따로 적는다
ss -tanp      > "$OUT/connections.txt"                     # 네트워크 연결
who -a        > "$OUT/sessions.txt"                        # 로그인 세션
ps -eo pid,ppid,user,lstart,cmd > "$OUT/processes.txt"     # 실행 중인 프로세스
ls -l /proc/[0-9]*/exe 2>/dev/null | grep '(deleted)' > "$OUT/deleted-exe.txt"   # 지워진 실행 파일로 도는 프로세스
cp /proc/"$PID"/exe "$OUT/pid-$PID.bin"                    # 그 실행 파일의 사본
( cd "$OUT" && sha256sum * > ../MANIFEST.sha256 )          # 모은 직후의 해시 목록 — 증거와 다른 곳에 둔다
```

- 이 명령들은 그 호스트에 깔린 프로그램을 쓴다. 4절이 적은 대로 그것들은 믿을 수 없을 수 있다. 원리를 보이려는 예이고, 운영에서는 미리 준비한 수집 도구를 쓴다.
- `$OUT`과 `$PID`는 예시다. 메모리 전체와 디스크 이미지는 플랫폼의 수단(하이퍼바이저 · 클라우드 스냅숏)으로 호스트 밖에서 뜬다.

### 3. 회전 목록 구하기 (Java 21 — 실험의 발췌)

```java
/** 뚫린 자산에서 닿는 자산과 자격 증명을 너비 우선으로 모은다. */
static void closure(String start, Set<String> assets, Set<String> creds) {
    Deque<String> queue = new ArrayDeque<>(List.of(start));
    assets.add(start);
    while (!queue.isEmpty()) {
        String asset = queue.poll();
        for (String cred : HOLDS.getOrDefault(asset, List.of())) {        // 자산이 들고 있는 자격 증명
            if (!creds.add(cred)) continue;
            for (String next : OPENS.getOrDefault(cred, List.of()))        // 그 자격 증명이 여는 자산
                if (assets.add(next)) queue.add(next);
        }
    }
}
```

- `HOLDS`와 `OPENS`를 채우는 것이 일의 대부분이다. 시크릿 저장소의 접근 정책, 배포 설정의 환경 변수, 클라우드의 역할 정책이 재료다. 자격 증명마다 소유자와 쓰는 곳을 적어 두라는 09번의 권고가 이 표가 된다.

### 4. 사건 기록의 시각과 통지 기한 (Java 21)

```java
ZonedDateTime aware = ZonedDateTime.of(2027, 1, 8, 18, 40, 0, 0, ZoneId.of("Asia/Seoul"));  // 알게 된 때
ZonedDateTime deadline = aware.plus(Duration.ofHours(72));                                  // 이어지는 72시간
Duration left = Duration.between(ZonedDateTime.now(ZoneId.of("Asia/Seoul")), deadline);
```

- 시각은 시간대와 함께 저장한다. 사건 기록의 줄마다 "누가 · 무엇을 보고"를 함께 적어 기산점을 나중에 설명할 수 있게 한다.
- 72라는 수를 코드에 박아 두지 않고 근거 조문 · 확인한 날과 함께 설정으로 둔다(6절).

## 장애 시나리오와 대처

### 1. 뚫린 서버를 재시작해 증거가 사라졌다

- **현상**: 모르는 프로세스가 CPU를 다 쓴다는 경보에 담당자가 서버를 재시작했다(또는 오토스케일링 그룹이 인스턴스를 갈아 끼웠다). 지표는 돌아왔다.
- **보이는 형태**: 며칠 뒤 같은 프로세스가 다른 서버에 나타난다. 처음 서버에서 무엇이 돌았는지, 어디와 통신했는지, 어떻게 들어왔는지 물어도 답할 자료가 없다.
- **원인**: 장애 대응의 완화(재시작 · 교체)를 침해에 썼다. 메모리 · 프로세스 · 연결과, 지워진 채 돌던 실행 파일이 함께 사라졌다(실험 1).
- **대처**: 침해가 의심되면 끄지 않고 뗀다. 자동 교체가 도는 환경이면 의심 인스턴스를 그룹에서 떼어 내 살려 두는 절차를 런북에 넣는다([reliability/44-runbooks-and-operational-readiness](../../reliability/44-runbooks-and-operational-readiness/2-summary.md)). 남은 증거는 서버 밖의 로그다(26번).

### 2. 키를 바꿨는데 같은 공격자가 돌아왔다

- **현상**: 밖에서 쓰인 API 키를 폐기하고 새로 냈다. 일주일 뒤 관리 API에 모르는 호출이 다시 보인다.
- **보이는 형태**: 호출은 유효한 토큰을 달고 있다. 토큰을 낸 기록이 우리 발급 로그에 없거나, 사고 기간에 만들어진 모르는 서비스 계정의 것이다.
- **원인**: 셋 가운데 하나다. 같은 서버에 있던 다른 자격 증명(서명 키)을 바꾸지 않았다. 공격자가 심은 계정 · 토큰이 남았다. 발판이 살아 있는 동안 바꿔서 새 값이 다시 나갔다(실험 3의 B · C · D).
- **대처**: 회전 목록을 닿는 것 전부로 다시 만든다. 사고 기간에 만들어지거나 권한이 바뀐 계정 · 키 · 토큰을 감사 로그에서 전부 뽑아 확인한다. 차례를 지킨다 — 끊고, 없애고, 바꾼다. 옛 키로 내준 세션과 토큰도 끝낸다.

### 3. 통지 기한을 넘겼다

- **현상**: 침해 조사가 3주 걸렸고, 유출된 회원 수가 확정된 날 감독 기관에 통지했다.
- **보이는 형태**: 감독 기관이 "언제 알았는가"를 묻는다. 사건 기록에는 경보 시각과 조사 완료 시각만 있고, 개인정보가 나갔다고 판단한 시각이 없다.
- **원인**: 범위가 확정된 때를 기산점으로 삼았다. GDPR의 기한은 알게 된 때부터이고, 모자란 정보는 나눠서 내게 돼 있다(6절).
- **대처**: 사건 기록에 알게 된 시각과 그 근거를 적는다. 첫 통지는 아는 만큼으로 내고 이어서 보탠다. 늦었으면 늦은 까닭을 붙인다. 통지 담당 · 근거 조문 · 연락처를 사고 전에 런북에 적어 둔다. 한국의 조문은 engineering-practice/17.

### 4. 조사하는 동안 로그가 지워졌다

- **현상**: 침입 시각을 되짚으려는데 필요한 날짜의 로그가 없다.
- **보이는 형태**: 로그 저장소의 가장 오래된 날이 침입 추정일보다 뒤다. 또는 서버의 로그 파일에서 특정 시간대만 비어 있다.
- **원인**: 둘 가운데 하나다. 보존 기한(예시: 14일)이 탐지까지 걸린 시간보다 짧아 정책대로 지워졌다. 또는 공격자가 그 서버의 로그를 골라 지웠다(ATT&CK T1070).
- **대처**: 사고를 선언하는 순간 관련 로그의 자동 삭제를 멈춘다(보존 잠금). 이것을 순서의 첫 걸음들에 넣는다. 로그는 생긴 서버 밖으로 내보내 두고, 그 서버의 권한으로는 지울 수 없게 한다(26번 · reliability/18).

### 5. 대응 계획이 공격자에게 보였다

- **현상**: 격리 계획을 사내 메신저에서 의논한 다음 날, 공격자의 발판이 계획에 없던 서버로 옮겨 가 있다.
- **보이는 형태**: 격리하려던 서버들에서는 흔적이 지워져 있고, 새 서버에 새 계정이 생겼다.
- **원인**: 침해된 계정으로 볼 수 있는 채널에서 대응을 의논했다. 또는 조사자가 침해된 서버에 관리자 계정으로 로그인해 그 자격 증명까지 내줬다(1절의 실수 목록).
- **대처**: 사고 채널을 침해 범위 밖에 둔다. Building Secure and Reliable Systems 17장은 범위를 모르는 침해라면 평소 장비와 다른 새 기기와 임시 환경을 대응자의 소통용으로 따로 세우는 예를 든다. 침해된 호스트에는 평소 계정으로 들어가지 않는다.

### 6. 복구한 서버가 다시 뚫렸다

- **현상**: 서버를 전부 새로 지어 올렸는데 한 달 안에 같은 흔적이 다시 나온다.
- **보이는 형태**: 새 서버의 설정에 사고 때 본 것과 같은 계정이나 예약 작업이 들어 있다.
- **원인**: 다시 짓는 재료가 오염돼 있었다. 침입 뒤에 뜬 이미지 · 스냅숏 · 백업이거나, 공격자가 고친 설정 저장소다(7절). 또는 들어온 길(취약점)을 고치지 않았다.
- **대처**: 재료의 날짜를 침입 추정 시각과 견준다. 그보다 뒤의 이미지와 스냅숏은 쓰지 않고 따로 떼어 둔다. 설정 저장소의 사고 기간 변경을 전부 읽는다([25-supply-chain-security](../25-supply-chain-security/2-summary.md)). 진입에 쓰인 취약점이 같은 소프트웨어를 쓰는 다른 곳에도 있는지 찾아 고친다.

## 핵심 문장

- 침해에는 반대편에 사람이 있다. 장애의 완화(재시작 · 롤백)는 증거를 지우고, 복사해 간 열쇠를 그대로 둔다.
- 격리는 넓어지는 것을 막는 결정이고 증거 · 가용성 · 공격자에게 들키는 것과 맞바꾼다. 기본은 끄지 않고 떼는 것이다.
- 증거는 빨리 사라지는 것부터 모으고, 모은 직후 해시를 적고, 사본의 사본으로 일한다. 누가 언제 다뤘는지도 증거의 일부다.
- 회전할 것은 경보에 찍힌 키가 아니라 뚫린 곳에서 닿는 자격 증명 전부다. 차례는 발판을 끊고, 심은 것을 없애고, 그다음에 바꾼다.
- 통지 기한은 조사가 끝난 때가 아니라 알게 된 때부터 센다. 그 시각과 근거를 사건 기록에 따로 적는다.
- 복구는 깨끗한 재료로 다시 짓는 것이다. 이미지와 백업이 침입보다 앞선 것인지부터 본다.

## 관련 주제·근거

- 선행
  - [26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md) — 사건 전에 남겨 둘 것, 로그의 무결성
  - [reliability/26-incident-response-and-postmortem](../../reliability/26-incident-response-and-postmortem/2-summary.md) — 지휘 · 역할 · 사고 문서 · 포스트모템
- 후속 · 연결
  - [09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md) · [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md) · [17-refresh-token-rotation-and-revocation](../17-refresh-token-rotation-and-revocation/2-summary.md) · [11-sessions-and-cookie-security](../11-sessions-and-cookie-security/2-summary.md) — 키를 바꾸는 절차, 이미 내준 토큰과 세션을 끝내기
  - [30-security-incidents](../30-security-incidents/2-summary.md) — 실제 사건의 타임라인과 통제 · [25-supply-chain-security](../25-supply-chain-security/2-summary.md) — 다시 짓는 재료의 출처
  - [27-pii-classification-masking-retention](../27-pii-classification-masking-retention/2-summary.md) · [engineering-practice/17-legal-standards](../../engineering-practice/17-legal-standards/2-summary.md) — 보존 기한, 한국의 유출 통지 · 신고 조문
  - [reliability/18-logs-traces-audit-roles](../../reliability/18-logs-traces-audit-roles/2-summary.md) · [reliability/44-runbooks-and-operational-readiness](../../reliability/44-runbooks-and-operational-readiness/2-summary.md) · [reliability/46-disaster-recovery](../../reliability/46-disaster-recovery/2-summary.md)
  - [04-hash-functions-and-digests](../04-hash-functions-and-digests/2-summary.md) · [os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md) · [algorithm/11-bfs](../../algorithm/11-bfs/2-summary.md) · [data-structure/08-graph](../../data-structure/08-graph/2-summary.md) · [algorithm/11-external-sort-and-k-way-merge](../../algorithm/11-external-sort-and-k-way-merge/2-summary.md) · [distributed/04-physical-clocks-and-ntp](../../distributed/04-physical-clocks-and-ntp/2-summary.md)
- 사고 대응(2027-01-01에 받음)
  - NIST SP 800-61r3 "Incident Response Recommendations and Considerations for Cybersecurity Risk Management"(2025-04) — §2.1 생명주기 모형과 표 1 · 표 3의 RS.AN-07 · RS.AN-08 · RS.CO · RS.MI-01 · RS.MI-02 · RC <https://doi.org/10.6028/NIST.SP.800-61r3>
  - NIST SP 800-61r2 "Computer Security Incident Handling Guide"(2012-08, 3판이 대체) — §3.3.1 격리 전략 · §3.3.2 증거 수집과 취급 · §3.4.3 증거 보존 기간 <https://doi.org/10.6028/NIST.SP.800-61r2>
  - "Building Secure and Reliable Systems"(Google의 엔지니어들이 쓴 책, O'Reilly) 17장 Crisis Management(OpSec · 포렌식) · 18장 Recovery and Aftermath(쫓아내는 때 · 다시 설치 · 골든 이미지 · 자격 증명 회전) <https://google.github.io/building-secure-and-reliable-systems/raw/ch17.html> · <https://google.github.io/building-secure-and-reliable-systems/raw/ch18.html>
  - MITRE ATT&CK T1098 Account Manipulation <https://attack.mitre.org/techniques/T1098/> · T1070 Indicator Removal <https://attack.mitre.org/techniques/T1070/>
- 증거
  - RFC 3227 (BCP 55) "Guidelines for Evidence Collection and Archiving"(2002-02) — §2 원칙 · §2.1 휘발성 순서 · §2.2 피할 것 · §4.1 관리 연속성 · §5 도구 <https://www.rfc-editor.org/rfc/rfc3227>
  - NIST SP 800-86 "Guide to Integrating Forensic Techniques into Incident Response"(2006-08) — §3.1.2 휘발성 · §4.2 원본 사본과 작업 사본 · §4.2.2 다이제스트 · §5.2.1 휘발성 OS 데이터 · §5.2.2 종료의 두 방법 <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf>
  - `proc_pid_exe(5)` <https://man7.org/linux/man-pages/man5/proc_pid_exe.5.html> · `proc_pid_fd(5)` <https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html> · `open(2)`의 `O_NOATIME` <https://man7.org/linux/man-pages/man2/open.2.html> · `mount(8)`의 `relatime` <https://man7.org/linux/man-pages/man8/mount.8.html>
- 자격 증명
  - AWS IAM User Guide "Revoke IAM role temporary security credentials"(`AWSRevokeOlderSessions`) <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html>
  - GitHub 문서 "Removing sensitive data from a repository"(먼저 폐기 · 회전) <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>
- 통지
  - Regulation (EU) 2016/679 (GDPR) 4조 12호 · 33조 · 34조 <https://eur-lex.europa.eu/eli/reg/2016/679/oj>
  - 유럽 의회 절차 기록 2025/0360(COD) "Digital Omnibus"(기한을 96시간으로 바꾸자는 제안의 요약과 진행 상태) <https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1866785> · <https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)>
  - EDPB Guidelines 9/2022 on personal data breach notification under GDPR, Version 2.0(2023-03-28 채택) — 31 · 34 · 35항 <https://www.edpb.europa.eu/system/files/2023-04/edpb_guidelines_202209_personal_data_breach_notification_v2.0_en.pdf>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64, 2027-01-01)
  - 셸: 지워진 실행 파일과 지워진 채 열린 파일을 `/proc`에서 읽고 프로세스를 죽인 뒤와 견주기
  - 셸(coreutils 9.4 · ext4 `relatime`): `cat`과 `dd iflag=noatime`의 접근 시각, `cp`와 `cp -p`의 수정 시각, `sha256sum -c`로 바뀐 사본 찾기
  - JDK 21.0.5 temurin: 자격 증명 그래프의 도달 가능성과 대응 차례 여섯 가지(모형) · `java.time`으로 센 72시간
  - 돌리지 않은 것: 메모리 전체 덤프 · 디스크 이미지와 쓰기 방지 장치 · 클라우드의 격리와 스냅숏 · AWS의 세션 무효화 · 실제 악성 코드(권한과 장비가 필요하거나 Docker를 쓰지 않는 조건)
