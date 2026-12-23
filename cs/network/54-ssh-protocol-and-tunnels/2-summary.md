# network/54-ssh-protocol-and-tunnels — SSH: 전송 · 인증 · 채널 세 층, 호스트 키의 신뢰, 포트 포워딩과 점프 호스트 — 정리 (힌트)

## 해결하는 문제

[15](../15-tcp-handshake-and-backlog/2-summary.md)에서 TCP 연결을 맺었고, [29](../29-tls-handshake/2-summary.md) ~ [32](../32-mtls-and-cert-operations/2-summary.md)에서 그 위에 TLS를 올려 서버의 신원을 인증서 사슬로 확인했다.\
이 주제는 같은 문제를 **인증 기관 없이** 푸는 다른 프로토콜, 서버에 들어갈 때 날마다 쓰는 SSH(Secure Shell)를 다룬다.\
서명은 [security/06](../../security/06-public-key-and-signatures/2-summary.md), 키 교환과 전방 비밀성은 [security/07](../../security/07-key-exchange-forward-secrecy/2-summary.md)의 것을 그대로 쓴다. 읽는 자리는 32 뒤, [33](../33-http-semantics/2-summary.md) 앞이다.\
TLS 주제들은 "브라우저가 처음 보는 서버를 어떻게 믿나"를 물었다. 이 글은 "내가 관리하는 서버에 어떻게 안전하게 들어가고, 그 연결 하나로 무엇까지 할 수 있나"를 묻는다.

원격 서버의 셸을 네트워크로 쓰려면 세 가지를 풀어야 한다.\
지금 붙은 상대가 **진짜 그 서버**인지 알아야 하고, 서버는 내가 **누구인지** 알아야 하고, 한 번 맺은 안전한 연결로 셸 · 파일 전송 · 다른 포트로 가는 길을 **함께** 실어야 한다.\
RFC 4251은 앞서 쓰던 telnet · rlogin을 보안 수준이 SSH보다 훨씬 낮은 옛 방법으로 든다(RFC 4251 §4.1). 그리고 SSH를 "안전하지 않은 네트워크 위의 안전한 원격 로그인과 그 밖의 안전한 네트워크 서비스를 위한 프로토콜"이라고 적는다(RFC 4251 §1).

쉬운 예: 은행의 대여 금고를 쓰러 간다.\
먼저 이 건물이 진짜 그 은행인지 본다. 처음 온 날 간판과 직원의 얼굴을 기억해 두고, 다음에 올 때 달라졌으면 들어가지 않는다.\
다음으로 직원이 내 열쇠가 등록된 열쇠인지 확인한다. 열쇠를 건네지는 않고, 열쇠로만 할 수 있는 일을 해 보인다.\
들어가고 나면 한 번의 방문으로 금고도 열고, 서류도 맡기고, 안쪽 창구에 전할 말도 부탁한다.

똑같은 구조다.\
간판을 기억하는 일이 호스트 키와 `known_hosts`, 열쇠로 해 보이는 일이 공개키 인증의 서명, 한 번의 방문에 여러 볼일을 보는 것이 채널이다.

실무 예:
- 서버를 다시 설치했더니 `REMOTE HOST IDENTIFICATION HAS CHANGED` 경고가 뜨고 접속이 거절된다(장애 1).
- 공개키를 서버에 올렸는데도 `Permission denied (publickey)`가 난다(장애 2).
- 사설 망 안쪽의 DB에 내 PC의 도구로 붙어야 하는데 밖으로 열린 것은 점프 호스트의 22번뿐이다(적용 2).

## 동작·원리

프로토콜은 RFC 4251 ~ 4254(2006)를, 구현의 기본값은 OpenSSH 10.6(2026-10-06 릴리스, 포터블 10.6p2는 2026-11-05)의 매뉴얼을 따라 적는다.\
실험은 이 PC에 깔린 OpenSSH 9.6p1로 돌렸다. 두 버전에서 값이 다른 곳은 그렇게 적고, 그 가운데 몇 가지는 10.6p2를 소스에서 빌드해 확인했다.

### 1. 세 층 — 전송 · 인증 · 채널

SSH는 세 프로토콜이 층으로 쌓인 것이다(RFC 4251 §1).

```text
  +---------------------------------------------------------------+
  | 연결 (RFC 4254)        채널 0: 셸 · 채널 1: 포트 포워딩 · …         |
  | 사용자 인증 (RFC 4252)  "이 사용자가 맞는가"                        |
  | 전송 층 (RFC 4253)     서버 인증(호스트 키) · 키 교환 · 암호화 · 무결성 |
  | TCP (기본 포트 22)                                              |
  +---------------------------------------------------------------+
```

- **전송 층** — 서버를 인증하고, 기밀성과 무결성을 준다. 보통 TCP 위에서 돌고, IANA에 등록된 포트는 22다(RFC 4251 §1, RFC 4253 §4.1).
- **사용자 인증** — 클라이언트 쪽 사용자를 서버에 인증한다. 전송 층 위에서 돈다.
- **연결** — 암호화된 터널 하나를 여러 논리 채널로 나눈다. 사용자 인증 위에서 돈다.
- 차례가 중요하다. 서버의 신원 확인과 암호화가 **먼저** 끝나고, 그 안에서 사용자 인증이 오간다. 비밀번호든 서명이든 암호화된 뒤에 나간다.
- 층을 넘어가는 자리가 "서비스"의 이름이다. 키 교환 뒤 클라이언트가 `ssh-userauth` 서비스를 요청하고(RFC 4253 §10), 인증 요청마다 인증이 끝나면 시작할 서비스의 이름(`ssh-connection`)을 싣는다(RFC 4252 §5).

TLS(29 ~ 32)와 견주면 다른 곳이 셋이다.\
서버 신원의 근거가 인증 기관의 인증서 사슬이 아니라 **클라이언트가 기억해 둔 호스트 키**다. 클라이언트 인증이 선택 사항(mTLS)이 아니라 프로토콜의 한 층이다. 한 연결에 여러 흐름을 싣는 일(TLS에서는 위의 HTTP/2가 한다)을 프로토콜이 스스로 한다.

### 2. 전송 층 — 버전 줄, 알고리즘 협상, 키 교환

```text
  클라이언트                                              서버
     | ---- "SSH-2.0-OpenSSH_10.6" (글자 한 줄) ---------> |   (가) 버전 교환
     | <--- "SSH-2.0-OpenSSH_10.6" ----------------------- |
     | ---- KEXINIT: 내가 아는 알고리즘 목록 --------------> |   (나) 알고리즘 협상
     | <--- KEXINIT: 서버가 아는 알고리즘 목록 ------------- |
     | ---- 키 교환: 내 임시 공개값 -----------------------> |   (다) 키 교환
     | <--- 호스트 공개키 + 서버 임시 공개값 + H의 서명 ----- |        서버 인증이 여기서 끝난다
     | ---- NEWKEYS ---------> <--------- NEWKEYS -------- |   (라) 이 뒤부터 암호화
```

- **(가) 버전 교환** — 연결하면 양쪽이 `SSH-protoversion-softwareversion` 꼴의 글자 한 줄을 보낸다. 프로토콜 버전은 `2.0`이어야 한다(RFC 4253 §4.2). 그림의 버전 줄은 예시다.
- **(나) 알고리즘 협상** — 양쪽이 `SSH_MSG_KEXINIT`에 키 교환 · 호스트 키 · 암호 · MAC · 압축 알고리즘의 목록을 선호 차례로 싣는다. 클라이언트 목록에서 서버도 지원하는 **첫** 알고리즘을 고르고, 없으면 양쪽이 연결을 끊는다(RFC 4253 §7.1).
- **(다) 키 교환** — Diffie-Hellman류의 교환으로 공유 비밀 `K`와 교환 해시 `H`를 만든다. 원리는 security/07에 있다.
  - *교환 해시(exchange hash) H*: 양쪽의 버전 줄, 양쪽의 KEXINIT, 서버의 호스트 공개키, 양쪽의 임시 공개값, `K`를 이어 붙여 해시한 값이다(RFC 4253 §8).
  - 서버는 `H`를 **호스트 개인키로 서명**해 보낸다. 클라이언트는 그 호스트 공개키가 정말 이 서버의 것인지 확인하고 서명을 검증한다(RFC 4253 §8). 키 교환과 서버 인증이 한 메시지에 묶여 있다.
  - 협상에 쓴 목록이 `H`에 들어가므로, 중간에서 목록을 고치면 양쪽의 `H`가 달라져 서명 검증이 실패한다(해석 — security/07의 다운그레이드 절과 같은 생각이다).
  - *세션 식별자(session identifier)*: 첫 키 교환의 `H`다. 이 연결을 가리키는 고유한 값이고, 키를 다시 교환해도 바뀌지 않는다(RFC 4253 §7.2). 4절의 사용자 인증이 이 값을 쓴다.
- **(라) 키 유도와 암호화** — 암호화 키와 무결성 키는 `K`와 `H`에서 해시로 뽑는다(RFC 4253 §7.2). `SSH_MSG_NEWKEYS` 뒤의 패킷은 암호화된다.
- **패킷의 꼴** — 길이 4바이트, 패딩 길이 1바이트, 페이로드, 무작위 패딩, MAC이다(RFC 4253 §6). [24](../24-application-protocol-framing/2-summary.md)의 길이 접두 프레이밍이다.
- **키 다시 교환** — 연결을 오래 쓰면 키를 바꾼다. RFC는 1기가바이트를 보냈거나 1시간이 지났을 때를 권한다(RFC 4253 §9).
- **OpenSSH의 기본값** — 클라이언트의 `KexAlgorithms` 기본 목록은 `mlkem768x25519-sha256`으로 시작한다(ssh_config(5), 10.6).
  - 이 알고리즘은 양자 컴퓨터에 대비한 방식(ML-KEM)과 X25519를 함께 쓰는 하이브리드이고, 9.9에서 들어와 10.0부터 기본이 됐다(9.9 · 10.0 릴리스 노트).
  - 10.1부터 클라이언트는 그런 방식이 아닌 키 교환이 골라지면 경고를 낸다. "지금 모아 두고 나중에 푼다"는 공격 때문이라고 적혀 있다(10.1 릴리스 노트, `WarnWeakCrypto`).
- **초기 핸드셰이크의 보강** — 9.6은 "strict KEX" 확장을 넣었다. 키 교환 도중에 필요 없는 메시지가 오면 연결을 끊고, 키 교환이 끝날 때마다 MAC 계산에 쓰는 카운터를 되돌린다. 암호화 전에 메시지를 끼워 넣고 암호화 직후의 메시지를 같은 수만큼 지우는 공격(Terrapin)을 막으려는 것이고, 양쪽이 모두 지원하면 저절로 켜진다(9.6 릴리스 노트).

### 3. 호스트 키 — 첫 접속의 신뢰

키 교환의 서명은 "이 공개키의 주인과 말하고 있다"까지만 증명한다.\
그 공개키가 **내가 가려던 서버의 것**인지는 클라이언트가 미리 알고 있어야 한다(RFC 4251 §4.1).

  - *호스트 키(host key)*: 서버가 자기 신원을 증명하는 데 쓰는 공개키 쌍이다. 알고리즘마다 하나씩 여럿을 가질 수 있다(RFC 4251 §4.1).

- RFC는 신뢰 모델을 둘 적는다(RFC 4251 §4.1).
  - **로컬 표** — 클라이언트가 "호스트 이름 → 호스트 공개키"의 표를 갖는다. 중앙의 기반 시설이 필요 없지만 표를 관리하는 일이 짐이 된다.
  - **인증 기관** — 인증 기관(CA)이 호스트 키를 보증하고 클라이언트는 CA의 키만 안다. 관리는 쉬워지지만 중앙에 많은 신뢰가 실린다.
- OpenSSH의 기본은 로컬 표다. 표가 `~/.ssh/known_hosts`이고, 모르는 호스트에 붙을 때마다 그 키를 이 파일에 더한다(sshd(8) "SSH_KNOWN_HOSTS FILE FORMAT").
  - *첫 접속의 신뢰(trust on first use)*: 처음 붙을 때는 확인 없이 키를 받아 저장하고, 다음부터 그 키와 견주는 방식이다. RFC는 이것을 "가능한 전략의 한 예"로 든다(RFC 4251 §4.1).
  - 첫 접속에서 키를 확인하지 않으면 수동적인 도청은 막지만 능동적인 중간자에는 열려 있다(RFC 4251 §4.1). 중간자가 자기 키를 내밀어도 견줄 것이 없기 때문이다.
- 그래서 **첫 접속의 한 번**을 다른 길로 확인한다.
  - 서버의 콘솔이나 구축 도구에서 `ssh-keygen -l -f /etc/ssh/ssh_host_ed25519_key`로 지문을 보고, 클라이언트가 보여 주는 지문과 견준다(ssh(1) "VERIFYING HOST KEYS").
  - DNS의 SSHFP 레코드에 지문을 올려 두고 `VerifyHostKeyDNS`(기본 `no`)로 견줄 수도 있다(같은 절, RFC 4255). 서버가 많으면 호스트 인증서를 쓴다. `known_hosts`에 `@cert-authority` 표시와 함께 CA의 키 한 줄을 넣으면, 그 CA가 서명한 호스트 인증서를 내는 서버를 받아들인다(sshd(8)).
- 클라이언트의 `StrictHostKeyChecking`이 표에 없는 키와 바뀐 키를 어떻게 다룰지 정한다(ssh_config(5)).

| 값 | 처음 보는 키 | 바뀐 키 |
|---|---|---|
| `ask`(기본) | 사용자에게 묻고 더한다 | 거절 |
| `accept-new` | 묻지 않고 더한다 | 거절 |
| `yes` | 거절 | 거절 |
| `no` | 묻지 않고 더한다 | 일부 제한을 두고 진행 |

- 서버가 호스트 키를 바꿀 때는 `UpdateHostKeys`가 돕는다. 인증이 끝난 뒤 서버가 자기의 다른 호스트 키들을 알려 주면 클라이언트가 `known_hosts`에 더한다. 그 연결을 인증한 키를 이미 믿고 있을 때만 받는다(ssh_config(5)).

### 실험: 처음 보는 호스트 키와 바뀐 호스트 키

루프백의 22022번 포트에 `sshd`를 일반 사용자로 띄우고, 빈 `known_hosts`로 붙었다.\
그다음 서버의 호스트 키를 새로 만들어 다시 붙었다.\
출력의 사용자 이름은 `user`로, 실험 폴더의 경로는 `<실험 폴더>`로 바꿨다. 아래 실험들도 같은 스크립트의 한 실행이다.

(실험, OpenSSH 9.6p1 Ubuntu-3ubuntu13.20 · Ubuntu 24.04 · Linux 7.0.0, 2026-12-23 — 5번 돌려 지문과 키 값만 달랐다)

```text
--- 1. 처음 보는 호스트 키 ---
[서버에서 직접 본 지문]
256 SHA256:855Vykhnp/DteoGvJOln23+whlnn8qEN86ijlyGYmgE host-a (ED25519)
[네트워크로 받아 온 키의 지문 — ssh-keyscan]
256 SHA256:855Vykhnp/DteoGvJOln23+whlnn8qEN86ijlyGYmgE [127.0.0.1]:22022 (ED25519)
[StrictHostKeyChecking=accept-new]
Warning: Permanently added '[127.0.0.1]:22022' (ED25519) to the list of known hosts.
로그인됨
  exit=0

--- 3. 호스트 키가 바뀌었을 때 ---
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
IT IS POSSIBLE THAT SOMEONE IS DOING SOMETHING NASTY!
Someone could be eavesdropping on you right now (man-in-the-middle attack)!
It is also possible that a host key has just been changed.
The fingerprint for the ED25519 key sent by the remote host is
SHA256:DbTHJIe3u1LHo6WbhbU2fNeauGkiR6N1902sa8/sVGI.
(… 다섯 줄 줄임 — 옛 줄의 위치와 지우는 명령 …)
Host key for [127.0.0.1]:22022 has changed and you have requested strict checking.
Host key verification failed.
  exit=255
```

- `accept-new`는 처음 보는 키를 묻지 않고 더한 뒤에 로그인했다. 같은 스크립트에서 `yes`는 `No ED25519 host key is known … and you have requested strict checking.`으로 거절했다(출력은 싣지 않았다).
- 서버에서 본 지문과 `ssh-keyscan`으로 네트워크에서 받아 온 키의 지문이 같다. 둘을 견주는 것이 첫 접속의 확인이다. `ssh-keyscan`의 출력만 믿고 `known_hosts`에 넣으면 확인한 것이 아니다. 그 출력도 같은 네트워크를 건너왔다.
- 키가 바뀌자 `accept-new`인데도 거절됐다. 표의 "바뀐 키" 열 그대로다. 클라이언트는 서버를 다시 설치한 것과 중간자를 구별하지 못하고, 메시지도 두 가능성을 함께 적는다.

### 4. 사용자 인증 — 서버가 방법을 정하고, 키는 서명으로 증명한다

- **서버가 이끈다.** 서버가 지금 쓸 수 있는 인증 방법의 목록을 알려 주고, 클라이언트는 그 가운데서 골라 시도한다(RFC 4252 §4). 클라이언트가 `none` 방법으로 요청을 보내는 주된 까닭이 이 목록을 받는 것이다(RFC 4252 §4 · §5.2).
- **비밀번호(`password`)** — 비밀번호가 평문 그대로 메시지에 실린다(RFC 4252 §8). 전송 층이 암호화하므로 네트워크에서는 보이지 않지만(ssh(1) "AUTHENTICATION"), **서버는 비밀번호를 받는다**. 호스트 키를 확인하지 않고 가짜 서버에 붙었다면 비밀번호가 그 서버로 간다(해석).
- **공개키(`publickey`)** — 개인키를 가졌다는 것을 서명으로 증명한다. 프로토콜이 필수로 정한 방법은 이것 하나다(RFC 4252 §7).

```text
  클라이언트                                             서버
     | -- USERAUTH_REQUEST(publickey, 서명 없음, 공개키) --> |  "이 키로 해도 되나?"
     | <-- USERAUTH_PK_OK ------------------------------- |  authorized_keys 에 있다
     | -- USERAUTH_REQUEST(publickey, 공개키, 서명) ------> |  서명 = 개인키로(세션 식별자 + 요청 내용)
     | <-- USERAUTH_SUCCESS ----------------------------- |  키가 허용돼 있고 서명이 맞다
```

- 먼저 서명 없이 "이 키를 받아 주겠는가"를 묻는다. 개인키는 passphrase로 잠겨 있을 수 있고 서명은 비싼 연산이므로, 쓸모없는 서명과 입력을 피하려는 것이다(RFC 4252 §7).
- 서명하는 데이터의 맨 앞이 **세션 식별자**다(RFC 4252 §7). 그래서 그 서명은 이 연결의 키 교환에 묶인다. 가짜 서버가 받은 서명을 진짜 서버와의 다른 연결에 다시 내밀어도 세션 식별자가 달라 맞지 않는다(해석).
- 서버는 두 가지를 본다. 그 키가 이 사용자에게 허용된 키인가, 서명이 맞는가(RFC 4252 §7).
- 허용된 키의 목록이 서버의 `~/.ssh/authorized_keys`다. 한 줄에 키 하나이고, 줄 앞에 옵션을 붙여 그 키로 할 수 있는 일을 좁힌다(sshd(8) "AUTHORIZED_KEYS FILE FORMAT").
  - `from="…"` — 그 키를 쓸 수 있는 출발 주소를 좁힌다. 키를 도둑맞아도 아무 데서나 쓰지 못하게 한다.
  - `command="…"` — 그 키로는 정해 둔 명령 하나만 돌게 한다. 포워딩까지 막지는 않으므로 필요하면 `restrict`를 함께 적는다.
  - `restrict` — 포트 · 에이전트 · X11 포워딩, PTY 할당, `~/.ssh/rc` 실행을 모두 끈다. 필요한 것만 다시 켠다.
- 이 파일이나 `~/.ssh`, 홈 디렉터리를 다른 사용자가 쓸 수 있으면 `sshd`는 그 파일을 쓰지 않는다(`StrictModes`의 기본값 `yes` — sshd(8) "FILES").
- **키의 종류** — `ssh-keygen`이 기본으로 만드는 키는 Ed25519다(ssh-keygen(1), 9.5 릴리스 노트). RSA 키는 쓸 수 있지만 SHA-1로 서명하는 `ssh-rsa` 서명 방식은 8.8부터 기본으로 꺼져 있고, 같은 키로 `rsa-sha2-256` · `rsa-sha2-512` 서명을 한다(8.8 릴리스 노트, RFC 8332). DSA는 10.0에서 없어졌다(10.0 릴리스 노트).
- 개인키 파일은 passphrase로 암호화해 둘 수 있다(ssh-keygen(1)). passphrase에서 키를 뽑는 KDF의 뜻은 [security/08](../../security/08-password-storage-and-kdf/2-summary.md)에 있다.

### 실험: 세 층을 `ssh -v`로 본다

`ssh -v`의 디버그 출력에서 세 층에 해당하는 줄만 골랐다. 원격 명령은 `echo hello; exit 3`이다.

(실험, 위와 같은 실행, 2026-12-23)

```text
--- 2. 세 층을 ssh -v 로 본다 ---
hello
  원격 명령의 출력 위 · ssh 의 exit=3
  Local version string SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.20
  Remote protocol version 2.0, remote software version OpenSSH_9.6p1 Ubuntu-3ubuntu13.20
  kex: algorithm: sntrup761x25519-sha512@openssh.com
  kex: client->server cipher: chacha20-poly1305@openssh.com MAC: <implicit> compression: none
  Server host key: ssh-ed25519 SHA256:855Vykhnp/DteoGvJOln23+whlnn8qEN86ijlyGYmgE
  Host '[127.0.0.1]:22022' is known and matches the ED25519 host key.
  SSH2_MSG_NEWKEYS received
  Authentications that can continue: publickey,password,keyboard-interactive
  Offering public key: <실험 폴더>/work/cli/id_ed25519 ED25519 SHA256:DODKmsQT6K0P2syl9jtA7bosAsa+X4aE+zTZpHhrCOQ explicit
  Server accepts key: <실험 폴더>/work/cli/id_ed25519 ED25519 SHA256:DODKmsQT6K0P2syl9jtA7bosAsa+X4aE+zTZpHhrCOQ explicit
Authenticated to 127.0.0.1 ([127.0.0.1]:22022) using "publickey".
  channel 0: new session [client-session] (inactive timeout: 0)
  client_input_channel_req: channel 0 rtype exit-status reply 0
```

- **전송 층**(버전 줄 ~ `NEWKEYS`): 버전 줄 둘, 골라진 키 교환과 암호 알고리즘, 서버가 내민 호스트 키와 그것이 `known_hosts`와 맞는다는 확인이 차례로 나온다. 9.6의 기본 키 교환은 `sntrup761x25519-sha512@openssh.com`이었다. 10.0부터는 2절의 `mlkem768x25519-sha256`이 먼저 골라진다(10.6p2를 빌드해 같은 PC에서 붙여 보니 그랬다).
- **사용자 인증**(`Authentications that can continue` ~ `Authenticated`): 서버가 계속할 수 있는 방법의 목록을 주고, 클라이언트가 키를 내밀고(`Offering`), 서버가 받겠다고 한 뒤(`Server accepts key`)에 인증이 끝난다. 그림의 네 줄과 같다.
- **연결**(`channel 0` 이하): 채널 0번이 세션으로 열리고, 그 채널에서 돈 명령의 종료 코드가 `exit-status` 요청으로 돌아왔다. `ssh`의 종료 코드 3이 원격 명령의 것이다.

### 5. 에이전트 — 개인키를 한 곳에 두고 서명만 시킨다

접속할 때마다 passphrase를 치지 않으려고 개인키를 풀어서 들고 있는 프로그램이 에이전트다.

  - *에이전트(ssh-agent)*: 개인키를 메모리에 갖고 있다가 SSH 클라이언트의 요청을 받아 서명 같은 개인키 연산을 대신 해 주는 프로그램이다(RFC 9987 §1, ssh-agent(1)).

- 클라이언트는 유닉스 도메인 소켓으로 에이전트에 "이 키로 이 데이터에 서명해 달라"고 요청하고 서명을 받는다(RFC 9987 §5.6). 개인키 자체는 에이전트 밖으로 나오지 않는다.
- 에이전트 프로토콜에는 인증이 없다. 에이전트와 말할 수 있으면 개인키 연산을 시킬 수 있다. 그래서 에이전트를 주인과 주인이 허락한 쪽에만 열어 두는 것이 결정적으로 중요하다. 유닉스 계열에서는 소켓의 파일 권한이나 붙어 온 쪽의 신원 검사로 한다(RFC 9987 §10).
- **에이전트 포워딩**(`ssh -A`, `ForwardAgent`)은 원격 서버에서도 내 PC의 에이전트를 쓰게 한다. 기본은 꺼져 있다(ssh_config(5)).
  - 위험은 매뉴얼에 적혀 있다. 원격 호스트에서 파일 권한을 건너뛸 수 있는 사용자(root)는 넘겨진 소켓으로 내 에이전트를 쓸 수 있다. 키를 꺼내 가지는 못해도, 그 연결이 살아 있는 동안 내 키로 **다른 서버에 로그인**할 수 있다(ssh(1) `-A`).
  - 매뉴얼이 권하는 더 안전한 길이 7절의 점프 호스트다(같은 곳).
- 에이전트를 쓸 때 줄이는 법: 키에 수명을 준다(`ssh-add -t`), 쓸 때마다 확인을 받는다(`ssh-add -c`)(ssh-add(1)).

### 6. 채널 — 한 연결 위의 여러 흐름

인증이 끝나면 연결 프로토콜이 암호화된 연결 하나를 채널로 나눈다.

- 어느 쪽이든 채널을 열 수 있다. 여는 쪽이 채널의 종류, 자기 쪽 채널 번호, **처음 윈도우 크기**, 최대 패킷 크기를 보내고 상대가 받아들이거나 거절한다(RFC 4254 §5.1).
- 채널마다 흐름 제어가 따로다. 윈도우만큼만 보낼 수 있고, 받는 쪽이 `WINDOW_ADJUST`로 늘려 준다(RFC 4254 §5.2). 느린 채널 하나가 연결의 메모리를 다 쓰지 못하게 한다(해석). 같은 생각이 TCP의 수신 윈도우([17](../17-tcp-flow-control/2-summary.md))와 HTTP/2의 스트림 윈도우([36](../36-http2-multiplexing/2-summary.md))에 있다.
- 채널의 종류는 다음과 같다.
  - `session` — 원격 프로그램 하나다. 요청에 따라 셸(`shell`), 명령 하나(`exec`), 이름 붙은 하위 시스템(`subsystem`)이 된다. 채널 하나에는 셋 가운데 하나만 된다(RFC 4254 §6.5). SFTP가 하위 시스템으로 돈다(ssh(1) `-s`). 명령이 끝나면 종료 코드가 `exit-status`로 돌아온다(§6.10).
  - `direct-tcpip` — "받는 쪽이 이 호스트의 이 포트로 TCP 연결을 맺어 이 채널에 이어 달라"는 채널이다(RFC 4254 §7.2). 로컬 포워딩과 점프 호스트가 쓴다.
  - `forwarded-tcpip` — 미리 요청해 둔 포트로 연결이 들어왔을 때 상대가 여는 채널이다(RFC 4254 §7.2). 원격 포워딩이 쓴다. 포워딩 채널은 세션과 따로여서, 세션 채널을 닫아도 포워딩된 연결이 닫히는 것은 아니다(같은 절).

### 7. 포트 포워딩과 점프 호스트

채널에 TCP 연결을 실으면 SSH 연결이 다른 프로토콜의 터널이 된다.

```text
 -L 5433:db.internal:5432      로컬 포워딩 — 듣는 곳은 클라이언트, 나가는 곳은 서버
   내 PC                           SSH 서버                    db.internal
   앱 --> 127.0.0.1:5433 ==(direct-tcpip 채널)==> sshd ---TCP---> :5432

 -R 8080:127.0.0.1:3000        원격 포워딩 — 듣는 곳은 서버, 나가는 곳은 클라이언트
   내 PC                           SSH 서버
   127.0.0.1:3000 <--- ssh <==(forwarded-tcpip 채널)== 127.0.0.1:8080 <-- 서버 쪽의 누군가

 -J bastion inner              점프 호스트 — 채널 안에 SSH 연결을 하나 더
   내 PC ==(SSH ①)==> bastion ---TCP---> inner:22
        `==(SSH ②: ①의 direct-tcpip 채널 안에서 inner 와 끝에서 끝까지)==>'
```

- **로컬 포워딩(`-L`)** — 클라이언트가 포트를 듣고, 연결이 오면 SSH 서버가 그 자리에서 목적지로 TCP 연결을 맺는다(ssh(1) `-L`). 채널을 여는 메시지에 목적지의 이름이나 주소가 실리고, 연결은 받는 쪽이 맺는다(RFC 4254 §7.2). 그래서 그림의 `db.internal`은 **서버 쪽에서** 닿으면 되고 내 PC에서는 닿지 않아도 된다.
- **원격 포워딩(`-R`)** — 서버가 포트를 듣고, 연결이 오면 클라이언트 쪽에서 목적지로 맺는다(ssh(1) `-R`). 클라이언트가 `tcpip-forward` 요청으로 미리 부탁해야 한다(RFC 4254 §7.1).
- **동적 포워딩(`-D`)** — 클라이언트가 SOCKS 프록시로 듣고, 연결마다 SOCKS로 받은 목적지를 서버 쪽에서 맺는다(ssh(1) `-D`).
- **듣는 주소의 기본은 루프백이다.** 로컬 포워딩은 클라이언트의 루프백에(ssh_config(5) `GatewayPorts`), 원격 포워딩은 서버의 루프백에 묶인다. 원격 포워딩을 다른 주소로 열려면 서버의 `GatewayPorts`가 허용해야 한다(sshd_config(5)). 터널의 입구를 같은 망의 다른 기계에 열지 않으려는 기본값이다.
- **암호화되는 구간은 SSH 연결까지다.** 그림에서 `sshd`와 `db.internal` 사이는 보통의 TCP다.
- **점프 호스트(`-J`, `ProxyJump`)** — 먼저 점프 호스트에 SSH로 붙고, 거기서 목적지로 가는 TCP 포워딩을 맺은 뒤, 그 안으로 목적지와 SSH 연결을 하나 더 맺는다(ssh_config(5) `ProxyJump`).
  - 둘째 SSH 연결의 양 끝은 내 PC와 목적지다. 호스트 키 확인과 사용자 인증도 내 PC가 목적지와 직접 한다. 점프 호스트는 암호화된 바이트를 나를 뿐이다(해석 — 아래 실험의 두 로그).
  - 그래서 점프 호스트에 내 개인키도 에이전트도 둘 필요가 없다. 5절의 에이전트 포워딩이 하던 일을 에이전트를 넘기는 위험 없이 대신한다.
  - 명령줄에 준 설정은 대체로 목적지에만 적용되고 점프 호스트에는 적용되지 않는다. 점프 호스트의 설정은 `~/.ssh/config`에 적는다(ssh(1) `-J`).

### 실험: 포워딩과 점프 호스트

루프백에 `sshd` 둘을 띄웠다. 22022번이 점프 호스트 노릇을, 22023번이 안쪽 서버 노릇을 한다.\
18080번에는 "연결해 온 상대의 주소"를 돌려주는 작은 HTTP 서버를 두었다.\
모두 한 PC의 루프백이라 "내 PC에서는 닿지 않는 안쪽"은 흉내 내지 못했다. 보인 것은 누가 어디서 연결을 맺는가다. 실행마다 다른 출발 포트는 `N`으로 바꿨다.

(실험, 위와 같은 실행 · curl 8.5.0 · Python 3.12.3, 2026-12-23)

```text
--- 5. 포트 포워딩 ---
[-L 18081:127.0.0.1:18080 — 클라이언트의 18081 로 붙으면 서버 쪽에서 18080 으로 잇는다]
안쪽 서비스가 본 상대 = 127.0.0.1 port N
  서버 로그: server_request_direct_tcpip: originator 127.0.0.1 port N, target 127.0.0.1 port 18080
[-R 0.0.0.0:18082:127.0.0.1:18080 — 서버의 GatewayPorts 는 기본값(no)]
  서버 쪽에서 듣는 주소: 127.0.0.1:18082
  서버 쪽에서 듣는 주소: [::1]:18082
안쪽 서비스가 본 상대 = 127.0.0.1 port N
[서버에 AllowTcpForwarding no]
  curl exit=56
  ssh: channel 2: open failed: administratively prohibited: open failed

--- 6. 점프 호스트 — ssh -J bastion inner ---
[키를 명령줄의 -i 로만 줬을 때]
user@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
  exit=255
[설정 파일의 Host 절에 IdentityFile 을 적은 뒤]
inner 에서 실행됨
  exit=0
[점프 호스트(22022)의 로그]
  Accepted publickey for user from 127.0.0.1 port N ssh2: ED25519 SHA256:…
  server_request_direct_tcpip: originator 127.0.0.1 port N, target 127.0.0.1 port 22023
[안쪽 서버(22023)의 로그]
  Accepted publickey for user from 127.0.0.1 port N ssh2: ED25519 SHA256:…
  Starting session: command for user from 127.0.0.1 port N id 0
```

- `-L`: `curl`이 18081로 붙자 서버의 로그에 `direct-tcpip` 요청이 남았다. 목적지(18080)로의 TCP 연결은 `sshd`가 맺었다.
- `-R`: 듣는 주소로 `0.0.0.0`을 청했지만 서버는 루프백(`127.0.0.1` · `[::1]`)에만 묶었다. 서버의 `GatewayPorts no`가 클라이언트의 청보다 우선한다.
- `AllowTcpForwarding no`: 클라이언트 쪽 포트는 여전히 열리고 `curl`의 연결도 받아진다. 거절은 **채널을 열 때** 난다(`administratively prohibited`). `curl`은 받은 것 없이 연결이 닫혀 종료 코드 56으로 끝났다(curl(1) "Failure in receiving network data").
- 점프 호스트 ①: 명령줄의 `-i`는 점프 호스트로 가는 연결에 쓰이지 않았다. 거절한 것은 점프 호스트다. 설정 파일에 키를 적자 됐다.
- 점프 호스트 ②: 점프 호스트의 로그에는 인증과 `direct-tcpip`(목적지 22023)만 있고 세션이 없다. 명령을 돌린 세션은 안쪽 서버의 로그에만 있다. 안쪽 서버도 같은 사용자의 키를 **직접** 받아 인증했다.

## 쓰이는 자료구조·알고리즘

- **이름 → 공개키의 표** — `known_hosts`와 `authorized_keys`는 줄마다 키 하나인 글 파일이다. 호스트 이름을 해시해 저장하는 `HashKnownHosts`는 파일이 새어 나갔을 때 접속한 서버의 목록이 드러나지 않게 한다(ssh_config(5)). 기본은 `no`다. 해시의 성질은 [security/04](../../security/04-hash-functions-and-digests/2-summary.md) 참고.
- **키 합의와 전자서명** — 임시 키로 하는 Diffie-Hellman류 교환(security/07)에 호스트 키의 서명(security/06)을 묶는다. 교환 해시가 둘을 잇는다.
- **길이 접두 프레이밍과 채널의 윈도우** — 전송 층의 패킷은 길이를 앞에 둔다(24). 연결 하나가 채널 번호로 흐름을 나누고, 채널마다 남은 윈도우를 센다(17, 36).
- **무작위 조기 거절** — `MaxStartups`의 기본값 `10:30:100`은 인증 전 연결이 10개면 새 연결을 30% 확률로 거절하고, 수가 늘수록 확률을 올려 100개에서 전부 거절한다(sshd_config(5)).
- **출발지별 벌점** — `PerSourcePenalties`는 인증에 실패한 출발 주소마다 벌점 시간을 쌓고, 쌓인 시간이 최소값을 넘으면 그 주소의 새 연결을 한동안 거절한다(sshd_config(5), 9.8부터 기본으로 켜짐). 묶는 단위는 `PerSourceNetBlockSize`이고 기본은 주소 하나씩이다. 한도를 두는 다른 방식은 [security/28](../../security/28-dos-and-abuse/2-summary.md) 참고.

## 적용 — 풀어나가는 법

### 1. 접속이 안 될 때 — 어느 층에서 막혔나

메시지가 층을 말해 준다. 표는 이 글의 실험들에서 본 문구를 층에 맞춘 것이다(첫 줄의 둘은 실험 출력에 없는, TCP 연결이 실패할 때의 문구다).

| 보이는 문구 | 막힌 층 | 먼저 볼 것 |
|---|---|---|
| `Connection refused` · `Connection timed out` | TCP — SSH가 시작도 안 했다 | 포트 · 방화벽([48](../48-firewalls-and-network-policy/2-summary.md)) · `sshd`가 떠 있나 |
| `Host key verification failed` | 전송 층(호스트 키) | `known_hosts`의 그 줄, 서버의 지문 |
| `Permission denied (publickey)` | 사용자 인증 | 어떤 키를 냈나, 서버의 `authorized_keys`와 그 권한 |
| `Too many authentication failures` | 사용자 인증 | 에이전트의 키 수 |
| `administratively prohibited` | 연결(채널) | 서버의 포워딩 허용 설정 |

- 클라이언트에서는 `ssh -v`가 층의 차례대로 줄을 낸다(위 "세 층" 실험). 어디까지 나오고 멎는지를 본다.
- 서버에서는 `sshd`의 로그를 본다. 인증이 왜 거절됐는지는 서버만 안다. 클라이언트에는 `Permission denied`까지만 간다.
- `Permission denied (…)`의 괄호 안은 서버가 아직 받는 인증 방법의 목록이다. `(publickey)`뿐이면 비밀번호 인증이 꺼진 서버다.

### 실험: 키 인증이 거절되는 세 경우

(실험, 위와 같은 실행, 2026-12-23)

```text
--- 4. 키 인증이 거절되는 세 경우 ---
[서버의 authorized_keys 에 없는 키]
user@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
  exit=255
[StrictModes yes — authorized_keys 가 든 폴더가 누구나 쓸 수 있는 777]
user@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
  exit=255
  서버 로그: Authentication refused: bad ownership or modes for directory <실험 폴더>/work/a
[에이전트에 키가 일곱 — 맞는 키는 일곱째, MaxAuthTries 는 기본값]
  에이전트의 키 수: 7
Received disconnect from 127.0.0.1 port 22022:2: Too many authentication failures
  exit=255
  서버 로그: maximum authentication attempts exceeded for user from 127.0.0.1 port N ssh2 [preauth]
[같은 에이전트, 쓸 키를 공개키 파일로 지정 + IdentitiesOnly yes]
로그인됨
  exit=0
  서버 로그: Accepted publickey for user from 127.0.0.1 port N ssh2: ED25519 SHA256:DODKmsQT6K0P2syl9jtA7bosAsa+X4aE+zTZpHhrCOQ
```

- 첫째와 둘째는 클라이언트에서 **같은 문구**다. 키가 목록에 없는 것과 목록 파일을 서버가 믿지 않는 것은 서버의 로그로만 구별된다.
  - 이 PC의 패키지는 폴더가 그룹 쓰기 가능(775)일 때는 통과시켰다. Debian · Ubuntu의 패키지에는 그룹에 파일 주인만 들어 있으면 그룹 쓰기를 허용하는 패치가 있다(Debian `user-group-modes.patch`). 그래서 실험은 777로 했다.
- 셋째: 클라이언트는 에이전트의 키를 차례로 낸다. 실험에서 서버는 맞는 키(일곱째)의 차례가 오기 전에 연결을 끊었다. 한 연결에 허용되는 인증 시도의 수가 `MaxAuthTries`(기본 6)다(sshd_config(5)).
  - 10.6의 서버는 다르게 센다. "이 키로 해도 되나"를 물었다가 거절된 것은 여섯 번까지 `MaxAuthTries`에 넣지 않고, 그 뒤부터 실패로 센다(`PubkeyAuthOptions`의 `max-pk-ok`, 10.6 릴리스 노트). 10.6p2에서 돌려 보니 틀린 키 여섯 뒤의 맞는 키는 통과했고, 틀린 키가 열한 개일 때까지 통과하다가 열두 개에서 같은 문구로 끊겼다(출력은 싣지 않았다).
- 넷째: 쓸 키를 정해 주고 `IdentitiesOnly yes`를 켜자 그 키만 냈다. 이때 개인키 파일은 다른 곳으로 치워 두었다. 공개키 파일은 "어느 키인가"만 알려 주고 서명은 에이전트가 했다.

### 2. 클라이언트 설정 — 안쪽 서버와 안쪽 서비스에 닿기

`~/.ssh/config`에 호스트마다의 설정을 적는다. 키워드마다 처음 얻은 값이 쓰이므로 좁은 `Host` 절을 위에, 넓은 절을 아래에 둔다(ssh_config(5)).

```text
Host app-*.internal
  ProxyJump bastion

Host bastion app-*.internal
  User deploy
  IdentityFile ~/.ssh/id_ed25519_work
  IdentitiesOnly yes
  ServerAliveInterval 30

Host bastion
  HostName bastion.example.com
```

- `ssh app-1.internal` 한 줄이 점프 호스트를 거친다. 목적지로 가는 TCP 연결은 점프 호스트가 맺으므로(7절) `app-1.internal`은 점프 호스트에서 닿는 이름이면 된다.
- 안쪽 DB에 내 PC의 도구로 붙을 때는 `ssh -N -L 5433:db.internal:5432 bastion`을 띄우고 도구를 `127.0.0.1:5433`에 붙인다. `-N`은 원격 명령 없이 포워딩만 하게 한다.
- `ServerAliveInterval 30` — 가만히 둔 세션이 멎었다가 끊기는 일을 막는다. 경로의 NAT나 방화벽은 조용한 연결의 상태를 지우는데([11](../11-nat-and-conntrack/2-summary.md)의 idle timeout), SSH의 살아 있음 확인은 기본으로 꺼져 있다(기본값 0). 켜면 그 시간 동안 받은 것이 없을 때 암호화된 채널로 응답을 청하는 메시지를 보내고, 답 없이 `ServerAliveCountMax`(기본 3)번을 보내면 끊는다. 암호화된 채널 안으로 가므로 위조할 수 없다는 점이 TCP keepalive([21](../21-tcp-keepalive-and-user-timeout/2-summary.md))와 다르다(ssh_config(5)).
- `ssh -G <호스트>`는 `Host` 절을 다 적용한 뒤의 설정을 찍는다(ssh(1)). 어느 절의 값이 쓰였는지 헷갈릴 때 본다.
- 프로그램에서 SSH로 명령을 돌리는 법(Python의 paramiko)은 [playground의 SSH 원격 명령 실행](../../../playground/python/python-networking/07-ssh-remote/2-summary.md)에 있다. 거기서 쓰는 `AutoAddPolicy`(처음 보는 서버 키를 묻지 않고 받는다)가 3절의 첫 접속의 신뢰에 해당한다.

### 3. 서버 설정 굳히기

적지 않았을 때의 값부터 본다.\
비밀번호 인증(`PasswordAuthentication yes`), 키보드 대화형 인증, TCP 포워딩(`AllowTcpForwarding yes`), 에이전트 포워딩(`AllowAgentForwarding yes`)이 기본으로 **켜져** 있다. root는 `PermitRootLogin prohibit-password`, 곧 키로는 들어올 수 있다(sshd_config(5)).\
한 연결의 인증 시도는 6번(`MaxAuthTries`), 인증을 기다리는 시간은 120초(`LoginGraceTime`)다(같은 곳). 설정 파일 없이 찍은 9.6p1의 `sshd -T` 출력도 같은 값이었다(`prohibit-password`는 옛 이름 `without-password`로 찍힌다).

굳히는 차례는 "들어오는 길을 줄이고 → 들어온 뒤 할 수 있는 일을 줄인다"다.

- **비밀번호를 끈다**(`PasswordAuthentication no` · `KbdInteractiveAuthentication no`) — PAM을 쓰는 시스템에서는 키보드 대화형 인증이 비밀번호 인증과 같은 구실을 한다(sshd_config(5) `UsePAM`). 그래서 비밀번호 로그인을 없애려면 둘을 함께 끈다(해석). 끈 뒤의 모습이 아래 출력이다. 괄호 안에 `publickey`만 남는다.
- **들어올 수 있는 사용자를 적는다** — `PermitRootLogin no`로 root를 막고, `AllowUsers deploy admin`처럼 적으면 적힌 사용자만 로그인된다(sshd_config(5)).
- **포워딩은 필요한 사용자에게만** — 전체에는 `AllowTcpForwarding no` · `AllowAgentForwarding no`를 주고, `Match User deploy` 절 아래에 `AllowTcpForwarding local`과 `PermitOpen db.internal:5432`를 두는 식으로 사용자마다 연다. 매뉴얼은 셸을 쓸 수 있는 사용자에게는 포워딩을 꺼도 보안이 나아지지 않는다고 적는다. 그 사용자가 자기 전달 프로그램을 돌릴 수 있기 때문이다(sshd_config(5) `AllowTcpForwarding` · `AllowAgentForwarding`). 셸 없이 터널만 쓰는 계정에서 뜻이 있다.
- **바꾸는 차례** — `sshd -t`로 설정을 검사하고(sshd(8)), 설정을 다시 읽힌 뒤, **지금 세션을 닫지 않은 채** 새 창에서 접속을 확인한다. 이미 인증된 세션은 설정을 다시 읽혀도 이어지므로 되돌릴 길이 남는다. 9.6p1에서 `PubkeyAuthentication no`를 더하고 `sshd`에 SIGHUP을 보내 보니, 새 접속은 거절됐고 열어 둔 세션의 명령은 끝까지 돌았다(출력은 싣지 않았다).

(실험, 위와 같은 실행, 2026-12-23)

```text
--- 7. 서버 설정 — 기본값과 굳힌 뒤 ---
[PasswordAuthentication no · KbdInteractiveAuthentication no 를 넣은 서버에 비밀번호로 붙으려 하면]
user@127.0.0.1: Permission denied (publickey).
  exit=255
```

- **구현의 취약점**은 설정으로 막지 못한다. 2024년의 xz 백도어는 배포판이 패치한 `sshd`를 거쳐 동작하게 만들어져 있었다([security/30](../../security/30-security-incidents/2-summary.md)). 9.8은 `sshd`의 경쟁 조건 때문에 root 권한으로 코드가 실행될 수 있던 문제(8.5p1 ~ 9.7p1)를 고쳤다(9.8 릴리스 노트). 패키지 갱신이 설정만큼 중요하다.

## 장애 시나리오와 대처

### 1. `REMOTE HOST IDENTIFICATION HAS CHANGED` — 접속이 거절된다

- **현상**: 어제까지 되던 서버에 접속이 안 된다. 자동화 스크립트와 배포가 함께 멈춘다.
- **보이는 형태**: 위 실험의 경고 상자와 `Host key verification failed.`, 종료 코드 255.
- **원인**: `known_hosts`에 적힌 키와 서버가 내민 호스트 키가 다르다. 서버를 다시 설치했거나, 같은 주소나 이름을 다른 서버가 쓰게 됐거나, 누군가 중간에 있다. 클라이언트는 셋을 구별하지 못한다.
- **대처**
  - 먼저 바뀐 까닭을 확인한다. 서버를 다시 만든 기록이 있는지 보고, 서버 쪽에서 본 지문과 경고의 지문을 견준다(3절).
  - 확인한 뒤에 `ssh-keygen -R <호스트>`로 옛 줄을 지우고 다시 붙는다(ssh-keygen(1)).
  - 경고를 없애려고 `StrictHostKeyChecking no`나 `UserKnownHostsFile /dev/null`을 넣지 않는다. 서버 확인을 끄는 것이다.
  - 서버를 자주 다시 만드는 환경이면 호스트 키를 구축 때 보존하거나 호스트 인증서로 바꾼다(3절).

### 2. 공개키를 올렸는데 `Permission denied (publickey)`

- **현상**: `authorized_keys`에 키를 넣었는데도 로그인이 안 되거나 비밀번호를 묻는다.
- **보이는 형태**: `Permission denied (publickey)`. 점프 호스트를 거칠 때는 어느 호스트가 거절했는지가 메시지의 `user@host`에 나온다.
- **원인**: 넷 가운데 하나인 때가 많다.
  - 클라이언트가 **다른 키**를 냈다. `ssh -v`의 `Offering public key` 줄로 본다.
  - 서버가 `authorized_keys`를 믿지 않는다. 파일이나 `~/.ssh`, 홈 디렉터리를 다른 사용자가 쓸 수 있다("세 경우" 실험의 둘째).
  - 다른 사용자의 홈에 키를 넣었다. 로그인하려는 사용자의 `authorized_keys`여야 한다.
  - 점프 호스트로 가는 연결에 키 설정이 적용되지 않았다("포워딩과 점프 호스트" 실험).
- **대처**
  - 서버의 로그에서 `Authentication refused`나 `bad ownership or modes` 줄을 찾는다.
  - 권한을 고친다. 매뉴얼이 권하는 것은 `authorized_keys`를 주인만 읽고 쓰게 하는 것이다(sshd(8) "FILES").
  - 쓸 키를 `IdentityFile`로 정하고 점프 호스트의 설정은 `~/.ssh/config`에 적는다.

### 3. `Too many authentication failures` — 맞는 키가 있는데 끊긴다

- **현상**: 키를 여럿 쓰는 사람만 어떤 서버에 못 들어간다. 비밀번호를 물어보기도 전에 끊긴다.
- **보이는 형태**: `Received disconnect from … Too many authentication failures`. 서버 로그에는 `maximum authentication attempts exceeded`.
- **원인**: 클라이언트가 에이전트의 키를 차례로 내밀었고, 맞는 키의 차례가 오기 전에 서버의 `MaxAuthTries`가 찼다("세 경우" 실험의 셋째). 10.6부터는 거절된 물음 여섯 번을 따로 봐주므로, 기본값이면 맞는 키 앞에 틀린 키가 열둘은 있어야 난다.
- **대처**
  - 호스트마다 `IdentityFile`과 `IdentitiesOnly yes`를 적는다(적용 2).
  - 서버의 `MaxAuthTries`를 올리는 것은 추측 시도의 한도도 함께 올리므로 뒤로 미룬다.
  - 9.8 이후의 서버에서는 실패가 출발 주소의 벌점으로도 쌓인다(`PerSourcePenalties`). 쌓인 시간이 기본 15초를 넘으면 그 주소의 새 연결이 한동안(기본 최대 10분) 거절된다. NAT 뒤의 사무실은 출발 주소가 하나이므로 한 사람의 실패가 모두의 접속을 막을 수 있다. 믿는 대역은 `PerSourcePenaltyExemptList`에 넣는다(sshd_config(5), 9.8 릴리스 노트).

### 4. 점프 호스트에 넘긴 에이전트로 다른 서버가 뚫린다

- **현상**: 여러 사람이 쓰는 점프 호스트가 침해됐고, 그 뒤 점프 호스트를 거쳐 가던 사람들의 키로 다른 서버에 로그인한 흔적이 나온다. 개인키 파일은 어디에서도 새지 않았다.
- **보이는 형태**: 안쪽 서버의 로그에 정상 사용자의 키 지문으로 `Accepted publickey`가 찍혀 있고, 출발지는 점프 호스트다.
- **원인**: 사용자들이 `ssh -A`로 붙었다. 점프 호스트의 root는 넘겨진 에이전트 소켓에 닿을 수 있고, 연결이 살아 있는 동안 그 에이전트에 서명을 시킬 수 있다(5절).
- **대처**
  - `ForwardAgent`를 끄고 `ProxyJump`로 바꾼다. 인증이 내 PC와 목적지 사이에서 끝난다(7절).
  - 점프 호스트의 `sshd`에서 `AllowAgentForwarding no`를 준다. 셸을 쓸 수 있는 사용자는 자기 전달 프로그램으로 돌아갈 수 있으므로(적용 3) 앞의 것을 대신하지는 못한다.
  - 에이전트가 꼭 필요하면 `ssh-add -c`로 쓸 때마다 확인을 받는다.

## 핵심 문장

- SSH는 세 층이다. 전송 층이 서버를 인증하고 암호화한 **뒤에** 사용자 인증이 오가고, 그 위에서 연결 하나가 여러 채널로 나뉜다.
- 서버의 신원은 인증 기관이 아니라 클라이언트가 기억해 둔 호스트 키로 확인한다. 그래서 첫 접속의 한 번을 다른 길로 확인해야 하고, 바뀐 키의 경고는 끄지 않는다.
- 공개키 인증은 개인키를 보내지 않는다. 세션 식별자가 든 데이터에 서명해 보이므로 그 서명은 그 연결에만 맞는다.
- 에이전트는 개인키를 내주지 않지만 서명은 해 준다. 에이전트를 넘겨받은 서버의 root는 내 키로 로그인할 수 있다. 점프 호스트(`ProxyJump`)가 그 일을 넘기지 않고 한다.
- 포트 포워딩은 채널에 TCP 연결을 싣는 것이다. 듣는 쪽의 기본은 루프백이고, 암호화되는 구간은 SSH 연결까지다.
- 서버를 굳히는 것은 들어오는 길(비밀번호 · root · 사용자 목록)과 들어온 뒤의 일(포워딩 · 에이전트)을 줄이는 것이다.

## 관련 주제·근거

- 선행
  - [15-tcp-handshake-and-backlog](../15-tcp-handshake-and-backlog/2-summary.md) — SSH가 올라타는 TCP 연결.
  - [29-tls-handshake](../29-tls-handshake/2-summary.md) · [30-x509-and-chain-validation](../30-x509-and-chain-validation/2-summary.md) — 같은 문제를 인증서 사슬로 푸는 쪽.
  - [security/06-public-key-and-signatures](../../security/06-public-key-and-signatures/2-summary.md) — 서명. [security/07-key-exchange-forward-secrecy](../../security/07-key-exchange-forward-secrecy/2-summary.md) — Diffie-Hellman, 인증 없는 키 합의와 중간자.
- 후속·연결
  - [33-http-semantics](../33-http-semantics/2-summary.md) — 읽는 차례의 다음. [32-mtls-and-cert-operations](../32-mtls-and-cert-operations/2-summary.md) — 클라이언트를 인증서로 인증하는 쪽.
  - [24-application-protocol-framing](../24-application-protocol-framing/2-summary.md) — 길이 접두 패킷. [17-tcp-flow-control](../17-tcp-flow-control/2-summary.md) · [36-http2-multiplexing](../36-http2-multiplexing/2-summary.md) — 윈도우와 다중화.
  - [11-nat-and-conntrack](../11-nat-and-conntrack/2-summary.md) · [21-tcp-keepalive-and-user-timeout](../21-tcp-keepalive-and-user-timeout/2-summary.md) — 조용한 연결이 끊기는 까닭. [48-firewalls-and-network-policy](../48-firewalls-and-network-policy/2-summary.md) — 22번을 여는 범위.
  - [security/30-security-incidents](../../security/30-security-incidents/2-summary.md) — xz 백도어. [security/28-dos-and-abuse](../../security/28-dos-and-abuse/2-summary.md) — 시도 한도. [playground의 07-ssh-remote](../../../playground/python/python-networking/07-ssh-remote/2-summary.md) — 프로그램에서 SSH 쓰기.
- 표준
  - RFC 4251 "The Secure Shell (SSH) Protocol Architecture" §1 세 구성 요소, §4.1 호스트 키와 두 신뢰 모델 <https://www.rfc-editor.org/rfc/rfc4251.html>
  - RFC 4253 "SSH Transport Layer Protocol" §4.1 포트 22, §4.2 버전 교환, §6 패킷, §7.1 알고리즘 협상, §7.2 세션 식별자와 키 유도, §8 키 교환과 서명, §9 키 다시 교환, §10 서비스 요청 <https://www.rfc-editor.org/rfc/rfc4253.html>
  - RFC 4252 "SSH Authentication Protocol" §4 서버가 이끄는 인증, §5.2 `none`, §7 공개키, §8 비밀번호 <https://www.rfc-editor.org/rfc/rfc4252.html>
  - RFC 4254 "SSH Connection Protocol" §5.1 채널 열기, §5.2 윈도우, §6.5 셸 · 명령 · 하위 시스템, §6.10 종료 코드, §7 TCP 포워딩 <https://www.rfc-editor.org/rfc/rfc4254.html>
  - RFC 9987 "Secure Shell (SSH) Agent Protocol"(2026-05) §1, §5.6 서명 요청, §10 보안 고려 <https://www.rfc-editor.org/rfc/rfc9987.html> · RFC 8332 — RSA의 SHA-2 서명 <https://www.rfc-editor.org/rfc/rfc8332.html> · RFC 4255 — SSHFP <https://www.rfc-editor.org/rfc/rfc4255.html>
- OpenSSH(openssh-portable 저장소의 태그 `V_10_6_P2`, 2026-12-23에 받은 것)
  - ssh(1) — `-A` · `-D` · `-J` · `-L` · `-R` · `-G`, "AUTHENTICATION", "VERIFYING HOST KEYS" <https://man.openbsd.org/ssh.1>
  - ssh_config(5) — `KexAlgorithms` · `StrictHostKeyChecking` · `UpdateHostKeys` · `VerifyHostKeyDNS` · `HashKnownHosts` · `ForwardAgent` · `ProxyJump` · `IdentitiesOnly` · `ServerAliveInterval` · `GatewayPorts` <https://man.openbsd.org/ssh_config.5>
  - sshd_config(5) — `PasswordAuthentication` · `PermitRootLogin` · `MaxAuthTries` · `MaxStartups` · `PerSourcePenalties` · `PerSourceNetBlockSize` · `AllowTcpForwarding` · `AllowAgentForwarding` · `GatewayPorts` · `StrictModes` · `UsePAM` · `AllowUsers` · `PermitOpen` · `PubkeyAuthOptions` <https://man.openbsd.org/sshd_config.5>
  - sshd(8) — "AUTHORIZED_KEYS FILE FORMAT", "SSH_KNOWN_HOSTS FILE FORMAT", "FILES", `-t` · `-T` <https://man.openbsd.org/sshd.8> · ssh-keygen(1) <https://man.openbsd.org/ssh-keygen.1> · ssh-agent(1) <https://man.openbsd.org/ssh-agent.1> · ssh-add(1) <https://man.openbsd.org/ssh-add.1>
  - 릴리스 노트 — 10.6(`max-pk-ok`) · 10.1(약한 키 교환 경고) · 10.0(`mlkem768x25519-sha256` 기본, DSA 삭제) · 9.9(ML-KEM 하이브리드 추가) · 9.8(`PerSourcePenalties`, 경쟁 조건 수정) · 9.6(strict KEX) · 9.5(Ed25519 기본) · 8.8(`ssh-rsa` 서명 끔) <https://www.openssh.com/releasenotes.html>
  - Debian 패키지의 `user-group-modes.patch` — 주인만 든 그룹의 쓰기를 허용 <https://salsa.debian.org/ssh-team/openssh/-/blob/master/debian/patches/user-group-modes.patch> · curl(1) "EXIT CODES" — 56(이 PC의 curl 8.5.0 매뉴얼)
- 실험 목록
  - 루프백의 `sshd` 둘(22022 · 22023)과 `ssh` · `ssh-keygen` · `ssh-keyscan` · `ssh-agent` · `ssh-add` — OpenSSH 9.6p1 Ubuntu-3ubuntu13.20, Ubuntu 24.04, Linux 7.0.0, curl 8.5.0, Python 3.12.3. `sshd`는 배포판 패키지(`openssh-server`)를 받아 풀어 일반 사용자로 띄웠다(`UsePAM no` · `StrictModes no`, 둘째 경우만 `yes`). 5회 돌려 지문과 키 값만 달랐다(2026-12-23). 글의 출력 블록 다섯은 그 한 실행의 출력을 절에 맞춰 나눈 것이다. 설정을 다시 읽힌 뒤의 세션(적용 3)은 같은 `sshd`로 따로 한 번 돌렸다.
  - OpenSSH 10.6p2는 공식 소스 묶음(릴리스 노트의 SHA256과 같음)을 받아 `--without-openssl --without-zlib`로 빌드해, 골라지는 키 교환과 에이전트의 키 수만 루프백에서 확인했다(2026-12-23). 위의 출력 블록은 모두 9.6p1의 것이다.
  - 돌리지 않은 것: 다른 기계 사이의 접속과 "내 PC에서 닿지 않는 안쪽 망"(한 PC의 루프백에서만 돌렸다), SSHFP. 에이전트 포워딩 · 호스트 인증서 · 출발지별 벌점은 10.6p2로 되는지만 한 번씩 확인했고 출력은 싣지 않았다.
