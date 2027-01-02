# security/35-post-quantum-and-crypto-agility — 양자 내성 암호와 암호 민첩성: ML-KEM·ML-DSA·혼합 키 교환·알고리즘을 갈아 끼울 수 있게 두기 — 정리 (힌트)

## 해결하는 문제

[06-public-key-and-signatures](../06-public-key-and-signatures/2-summary.md)는 공개키 암호가 "한 방향은 쉽고 반대 방향은 어려운 문제"(소인수분해 · 이산 로그) 위에 서 있다고 했다.\
[07-key-exchange-forward-secrecy](../07-key-exchange-forward-secrecy/2-summary.md)는 녹음해 둔 트래픽이 **나중에 새어 나간 장기 키**로 풀리는 것을 임시 키(ECDHE)로 막았다.\
이 글은 그다음 물음을 다룬다. 키가 새는 것이 아니라 **어려운 문제 자체가 풀리면** 어떻게 되는가, 그리고 그날이 오기 전에 알고리즘을 바꿔 둘 수 있게 시스템을 어떻게 짜 두는가.\
뒤로는 TLS의 `key_share` 협상을 다루는 [network/29-tls-handshake](../../network/29-tls-handshake/2-summary.md), 키의 수명과 회전을 다루는 [09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md) · [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md)으로 이어진다.

```text
  07번이 막은 것                              이 글이 다루는 것
  녹음한 트래픽 + 나중에 샌 서버 개인키        녹음한 트래픽 + 나중에 나온 "문제를 푸는 기계"
  → ECDHE면 못 푼다(임시 키는 지워졌다)        → ECDHE여도 푼다(녹음된 공개값에서 임시 비밀을 계산한다)
```

- *양자 내성 암호(post-quantum cryptography, PQC)*: 양자 컴퓨터를 가진 공격자에게도 버티도록 설계한 공개키 알고리즘. 돌리는 쪽은 보통의 컴퓨터다.
  - 흔한 오해: 양자 컴퓨터가 있어야 쓸 수 있다 → 아니다. tldr.fail의 설명대로 이 암호는 양자가 아닌 보통의 컴퓨터만으로 설계하고 만들고 검증한다.
- *CRQC(cryptanalytically relevant quantum computer)*: 지금의 공개키 암호를 실제로 깰 만큼 큰 양자 컴퓨터. NIST IR 8547은 그런 기계가 아직 없다고 적는다.
- *지금 모으고 나중에 푼다(harvest now, decrypt later)*: 암호문을 지금 모아 두었다가 그런 기계가 생긴 뒤에 푸는 공격. 07번의 "record now, decrypt later"와 같은 꼴이고 푸는 수단만 다르다.
- *암호 민첩성(crypto agility)*: NIST CSWP 39의 정의로, 보안과 운영을 유지하면서 프로토콜 · 애플리케이션 · 라이브러리 · 하드웨어 등에서 암호 알고리즘을 바꾸고 맞추는 데 필요한 능력이다.

쉬운 예: 아파트 현관의 자물쇠.\
열쇠를 잃어버리는 것(키 유출)과 그 자물쇠 종류를 여는 만능 도구가 나오는 것(알고리즘이 깨짐)은 다른 사고다. 앞의 것은 그 집의 열쇠만 바꾸면 되고, 뒤의 것은 같은 종류의 자물쇠를 단 모든 집이 자물쇠를 통째로 바꿔야 한다.\
문틀을 자물쇠 하나의 치수에 맞춰 깎아 두었다면 새 자물쇠를 달 때 문까지 바꿔야 한다. 규격에 맞는 자리를 미리 파 두었다면 자물쇠만 갈면 된다.

똑같은 구조다. 실무 예:

- 서비스의 TLS 트래픽을 누군가 통째로 저장하고 있다. 연결마다 ECDHE를 썼으므로 서버 개인키가 새도 풀리지 않는다. 그러나 X25519의 이산 로그를 푸는 기계가 나오면 저장된 연결 하나하나의 공개값에서 세션 키가 계산된다.
- 문서 서명 검증 코드에 `Signature.getInstance("SHA256withRSA")`가 서른 군데 박혀 있고, 저장된 서명에는 무슨 알고리즘인지 적혀 있지 않다. 알고리즘을 바꾸려면 코드 서른 군데와 저장된 서명 전부를 한 번에 바꿔야 한다.

## 동작·원리

### 1. 무엇이 깨지고 무엇이 남나

| 갈래 | 예 | 양자 컴퓨터 앞에서 | 근거 |
|---|---|---|---|
| 공개키 키 합의 · 키 전송 | DH · ECDH(X25519 · P-256) · RSA | 깨진다 | IR 8547 §2.1.2 |
| 공개키 서명 | RSA · ECDSA · EdDSA | 깨진다 | IR 8547 §2.1.1 |
| 대칭 암호 · 해시 · KDF | AES · SHA-2 · SHA-3 · HKDF | 훨씬 덜 취약하다 | IR 8547 §4.1.3 |

- 06번의 세 문제(소인수분해 · 이산 로그 · 타원곡선 이산 로그)가 한꺼번에 무너진다. NIST IR 8547은 FIPS 186의 서명 알고리즘과 SP 800-56A · 56B의 키 합의 방식이 "vulnerable to Shor's Algorithm on a cryptanalytically relevant quantum computer"라고 적는다.
- 키를 늘려서 버티는 길이 없다. RSA-2048을 RSA-4096으로, P-256을 P-384로 올리는 것은 06번의 보안 강도 표에서 더 센 줄로 옮기는 일이지만, 여기서는 표의 공개키 쪽 전체가 대상이다. 다른 수학 문제 위에 선 알고리즘으로 옮겨야 한다.
- 대칭 쪽은 사정이 다르다. IR 8547 §4.1.3은 NIST의 대칭 암호 표준(해시 · 블록 암호 · KDF · AEAD)이 알려진 양자 공격에 "significantly less vulnerable"이고, 고전 보안 강도가 128비트 이상인 것은 양자 내성 보안 범주 1 이상을 충족한다고 본다고 적는다.
- 그래서 바꿔야 하는 것은 [03-symmetric-encryption-and-aead](../03-symmetric-encryption-and-aead/2-summary.md)의 AES-GCM이 아니라, 그 키를 **정하는** 단계(키 합의)와 상대를 **확인하는** 단계(서명)다.
- 언제 깨지는지는 아무도 모른다. Mosca는 2015년 글에서 RSA-2048이 2031년까지 깨질 가능성을 1/2로 어림했는데(ePrint 2015/1075), 이것은 한 연구자의 추정이지 예정표가 아니다.

### 2. 지금 모으고 나중에 푼다 — 키 합의가 서명보다 급하다

```text
  2026년                       20xx년(CRQC 등장)
  ──┬──────────────────────────────┬─────────────────────────────>
    │ 공격자: TLS 연결을 녹음        │ 녹음된 공개값에서 X25519 비밀을 계산
    │ (ClientHello · ServerHello의  │ → 그날의 세션 키 → 그날의 본문
    │  key_share + 암호문)          │
    │                              │
    │ 공격자: 서명된 인증서를 봄      │ 옛 서명을 깨도 그날의 핸드셰이크에 끼어들 수는 없다
    │                              │ (그 연결은 이미 끝났다)
```

- 기밀성은 **소급해서** 깨진다. RFC 9954는 암호 가정이 깨지면 핸드셰이크와 암호문을 수동적으로 녹음해 둔 공격자 누구나 기밀성을 소급해 깰 수 있다고 적는다.
- 인증은 소급되지 않는다. 같은 RFC는 "session authentication cannot be retroactively broken"이라고 적는다. 서명 위조는 그 기계가 **있는 시점의** 연결에만 쓸 수 있다.
- 07번의 전방 비밀성은 여기서 도움이 되지 않는다. 전방 비밀성은 장기 키와 세션 키를 떼어 놓은 것이고, 임시 키 합의의 공개값은 여전히 선 위를 지나간다. 그 공개값에서 비밀을 구하는 문제가 풀리면 임시 키를 지웠어도 소용없다.
- 언제 시작해야 하는지를 IR 8547은 "Mosca's theorem"으로 설명한다.

```text
  X = 데이터를 비밀로 지켜야 하는 햇수        Y = 옮겨 가는 데 걸리는 햇수
  Z = CRQC가 만들어질 때까지의 햇수

  X + Y > Z 이면 이미 늦었다 — Z 뒤에도 비밀이어야 할 데이터가 옛 암호로 나가 있다.

  (예시) X = 10년(의료 기록)  Y = 5년  →  Z가 15년보다 가까우면 지금 시작해도 일부가 노출된다
```

- Z를 모르므로 정할 수 있는 것은 X와 Y뿐이다. X가 긴 데이터부터, 그리고 Y를 줄이는 것(민첩성, 6절)이 할 일이다.
- 서명도 미룰 수는 없다. IR 8547은 서명이 이 공격에 취약하지는 않지만, 옮기는 기간이 더 길고 과정이 복잡하며 더 많은 당사자가 맞춰야 해서 서명의 전환도 급하다고 적는다. 같은 문서는 과거의 암호 전환에 10년 넘게 걸렸다고 적는다.
- NIST의 일정(IR 8547, 2026년 10월 확정): 양자에 취약한 공개키 암호를 2030년 뒤에 폐기 예정(deprecated)으로, 2035년 뒤에 NIST 표준과 지침 아래에서 금지(disallowed)로 둔다. 이것은 NIST 표준의 일정이다. 같은 문서는 미국 연방 정부의 가장 민감한 시스템에는 더 이른 기한이 걸려 있다고 적는다(키 합의 2030년 말 · 서명 2031년 말). 다른 조직에는 참고할 눈금이다.

### 3. 표준이 된 알고리즘 — ML-KEM · ML-DSA · SLH-DSA

NIST는 2024년 8월 13일에 세 표준을 냈다(FIPS 203 · 204 · 205의 표지, NIST 보도 자료).

| 표준 | 이름 | 하는 일 | 옛 이름 | 기대는 문제 |
|---|---|---|---|---|
| FIPS 203 | ML-KEM | 키 합의(키 캡슐화) | CRYSTALS-Kyber | 격자(Module Learning With Errors) |
| FIPS 204 | ML-DSA | 서명 | CRYSTALS-Dilithium | 격자 |
| FIPS 205 | SLH-DSA | 서명 | SPHINCS+ | 해시 함수 |

- *격자 문제(MLWE)*: FIPS 203은 ML-KEM의 안전이 Module Learning With Errors 문제의 계산적 어려움에 관련된다고 적는다. 쉽게 말해 "작은 오차를 섞은 연립 일차방정식에서 숨긴 값을 찾기"다. 오차가 없으면 소거법으로 풀리지만 오차가 섞이면 알려진 방법으로는 풀기 어렵다(해석).
- 단정이 아니다. FIPS 203의 표현은 "At present, ML-KEM is believed to be secure, even against adversaries who possess a quantum computer"다. 믿음이지 증명이 아니다. RSA와 타원곡선도 같은 처지였지만 훨씬 오래 검증받았다.
- 그래서 **다른 문제에 기댄 예비**를 함께 둔다. NIST 보도 자료는 SLH-DSA가 ML-DSA와 다른 수학에 기대며 ML-DSA가 취약한 것으로 드러날 때의 예비라고 적는다. 2025년 3월 11일에는 ML-KEM의 예비로 오류 정정 부호에 기댄 HQC를 골랐고 확정 표준은 2027년으로 예정했다.
- 매개변수 묶음마다 보안 범주가 있다. 범주 1 · 3 · 5는 깨는 일이 적어도 AES-128 · AES-192 · AES-256의 키 찾기만큼 어렵다는 뜻이고, 범주 2는 SHA-256의 충돌 찾기에 견준다(IR 8547 표 1 · FIPS 203 §8).

| 묶음 | 보안 범주 | 비고 |
|---|---|---|
| ML-KEM-512 · ML-KEM-768 · ML-KEM-1024 | 1 · 3 · 5 | IR 8547은 ML-KEM-768을 기본으로 권한다 |
| ML-DSA-44 · ML-DSA-65 · ML-DSA-87 | 2 · 3 · 5 | FIPS 204 |
| SLH-DSA(열두 묶음) | 1 · 3 · 5 | 서명이 7,856 ~ 49,856바이트(FIPS 205 표 2). FIPS 205의 각주는 SP 800-230이 묶음을 더 정한다고 적는다 — 이 글의 크기는 이 열두 묶음의 것이다 |

- FALCON을 바탕으로 한 넷째 서명 표준(FN-DSA, FIPS 206)은 NIST의 사업 페이지에 표준화가 진행 중이라고 적혀 있다. 초안의 상태는 확인하지 못했다.

### 4. KEM — 키 합의의 꼴이 달라진다

```text
  Diffie-Hellman (07번)                         KEM (FIPS 203)
  Alice                 Bob                     Alice                          Bob
  a, A=g^a  ── A ──>                            (ek, dk)=KeyGen()  ── ek ──>
            <── B ──   b, B=g^b                                   <── ct ──    (K, ct)=Encaps(ek)
  K=B^a                K=A^b                    K=Decaps(dk, ct)

  두 쪽의 일이 대칭이다                          두 쪽의 일이 다르다
  공개값 둘은 서로 몰라도 만들 수 있다            ct는 ek를 받은 뒤에야 만들 수 있다
```

- *KEM(key-encapsulation mechanism, 키 캡슐화 방식)*: 세 알고리즘의 묶음이다 — 키 쌍을 만드는 KeyGen, 공개키로 공유 비밀과 암호문을 함께 만드는 Encaps, 개인키로 암호문에서 같은 공유 비밀을 꺼내는 Decaps(FIPS 203 §3).
  - *캡슐화 키 · 역캡슐화 키*: KEM의 공개키와 개인키를 FIPS 203이 부르는 이름.
- 07번의 "키 전송"과 겉모습이 닮았지만 다르다. 정적 RSA 키 전송은 **오래 쓰는** 서버 키로 비밀을 감쌌다. TLS에서 KEM은 클라이언트가 연결마다 새 키 쌍을 만들어 캡슐화 키를 보내고 서버가 암호문으로 답한다. 임시 키이므로 전방 비밀성은 그대로다. 다만 키 쌍을 연결마다 새로 만들 때의 이야기다 — RFC 9954 §2는 TLS 1.3이 임시 공개키를 한 번만 쓰도록 요구하지는 않으며, 다시 쓰는 구현은 전방 비밀성이 제한된다고 적는다.
- TLS 1.3의 틀에는 그대로 들어간다. RFC 9954는 `KeyShareEntry`의 자리에 클라이언트 쪽은 KEM 공개키를, 서버 쪽은 KEM 암호문을 넣는다. DH도 KEM으로 본뜰 수 있다고 적는다.
- 달라지는 것은 **크기**다. 아래 실험.

### 실험: 선 위로 가는 것의 크기를 잰다

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 25.0.1 temurin, 2027-01-01 — JDK의 `KeyPairGenerator` · `KEM` · `Signature`로 키를 만들고, 공개키는 X.509 포장을 벗긴 바이트 수를 쟀다)

```text
--- (1) 키 합의: 선 위로 가는 것의 크기
X25519       보내는 쪽 공개값=  32B  답하는 쪽 공개값=  32B  공유 비밀=32B
ML-KEM-512   캡슐화 키= 800B       암호문= 768B          공유 비밀=32B  양쪽 같음=true
ML-KEM-768   캡슐화 키=1184B       암호문=1088B          공유 비밀=32B  양쪽 같음=true
ML-KEM-1024  캡슐화 키=1568B       암호문=1568B          공유 비밀=32B  양쪽 같음=true
--- (2) 서명: 공개키와 서명의 크기
Ed25519    공개키=  32B  서명=  64B  검증=true
ML-DSA-44  공개키=1312B  서명=2420B  검증=true
ML-DSA-65  공개키=1952B  서명=3309B  검증=true
ML-DSA-87  공개키=2592B  서명=4627B  검증=true
RSA-2048   공개키(모듈러스)=256B  서명= 256B
```

- 관찰 1: 잰 값이 표준의 표와 같다(FIPS 203 표 3 · FIPS 204 표 2). 길이가 고정이라 한 번 재면 된다.
- 관찰 2: 공유 비밀은 어느 쪽이든 32바이트다. 커진 것은 선 위로 가는 것이다. ML-KEM-768은 X25519에 견줘 보내는 쪽이 37배, 답하는 쪽이 34배다.
- 관찰 3: 서명 쪽이 더 크다. ML-DSA-65의 서명은 Ed25519의 약 52배, 공개키는 61배다. 인증서 한 장에는 공개키 하나와 서명 하나가 들고, TLS 핸드셰이크는 흔히 인증서 여러 장과 서명을 나른다([network/30-x509-and-chain-validation](../../network/30-x509-and-chain-validation/2-summary.md)).

### 5. 혼합(하이브리드) 키 교환 — 둘을 함께 쓴다

```text
  X25519MLKEM768 (RFC 10024)

  ClientHello.key_share   = ML-KEM-768 캡슐화 키 1184B || X25519 공개값 32B      = 1216B
  ServerHello.key_share   = ML-KEM-768 암호문    1088B || X25519 공개값 32B      = 1120B
  공유 비밀               = ML-KEM 공유 비밀 32B || X25519 공유 비밀 32B          = 64B
                            └────────────── TLS 1.3 키 스케줄(HKDF)의 (EC)DHE 자리에 그대로 넣는다
```

- *혼합(PQ/T hybrid)*: RFC 9794의 정의로, 양자 내성 알고리즘 하나 이상과 기존(traditional) 알고리즘 하나 이상을 함께 쓰는 방식이다. 설계의 목표는 "requiring successful breaking of all component algorithms to break the PQ/T hybrid scheme's security properties" — 구성 알고리즘을 **전부** 깨야 깨지게 하는 것이다.
- 왜 새것만 쓰지 않는가. RFC 9954는 양자 내성 알고리즘의 다수가 비교적 새것이라 RSA나 DH만큼 깊이 연구되지 않았고, 그래서 근본 안전성과 매개변수의 실제 보안 수준에 대한 확신이 그만큼은 아니라고 적는다.
- 실제로 그런 일이 있었다. NIST 표준화 4라운드까지 올라간 후보 SIKE는 2022년에 보통의 컴퓨터로 깨졌다. 공격 논문의 초록은 범주 1을 겨냥한 SIKEp434를 코어 하나로 약 10분에 깼다고 적는다(ePrint 2022/975). 양자 컴퓨터는 필요 없었다.
- 방법은 단순한 이어 붙이기다. RFC 9954는 공개값도 공유 비밀도 길이 칸 없이 그대로 이어 붙이고, 그 결과를 TLS 1.3 키 스케줄에서 (EC)DHE 공유 비밀이 들어가던 자리에 넣는다. 조건은 알고리즘이 정해지면 길이가 **고정**이어야 한다는 것이다.
- 협상에서는 조합 하나가 **그룹 하나**다. `X25519MLKEM768`은 `supported_groups`에 실리는 식별자 하나(4588)이고 안쪽 구조는 식별자에 드러나지 않는다(RFC 9954 §3.1). 그래서 TLS 1.3의 기존 협상 절차를 고치지 않고 들어간다.
- 값을 치르는 곳은 둘이다.
  - 크기: 위 그림대로 ClientHello의 `key_share`가 1216바이트 늘어난다. RFC 9954는 ML-KEM의 공개키와 암호문이 TLS의 한도 안에 들지만 ClientHello가 패킷 하나보다 커질 수 있다고 적는다.
  - 복잡도: IR 8547은 혼합이 구현과 구조를 복잡하게 해 보안 위험과 비용을 늘릴 수 있고, 쓰더라도 양자 내성 알고리즘만 쓰는 쪽으로 가는 **둘째 전환**을 앞둔 임시 조치로 보통 여긴다고 적는다.
- 2026년 말의 기본값(각 구현의 릴리스 노트와 소스):

| 구현 | 양자 내성 혼합 그룹이 기본이 된 판 | 근거 |
|---|---|---|
| Go `crypto/tls` | 1.24(`X25519MLKEM768`), 1.26부터 `SecP256r1MLKEM768` · `SecP384r1MLKEM1024`도 | Go 1.24 릴리스 노트 · `Config.CurvePreferences` 문서 |
| OpenSSL | 3.5.0(2025-04-08) — 기본으로 `X25519MLKEM768`과 `X25519`의 key share를 보낸다 | OpenSSL 3.5 `NEWS.md` · `CHANGES.md` |
| JDK | 27 — 기본 목록의 맨 앞이 `X25519MLKEM768` | JEP 527 |
| OpenSSH | 10.0 — `mlkem768x25519-sha256` | [network/54-ssh-protocol-and-tunnels](../../network/54-ssh-protocol-and-tunnels/2-summary.md) |

- 이어 붙인 비밀로 만든 키는 한쪽 절반만 알아서는 같게 나오지 않는다(실험, JDK 25.0.1, 2027-01-01 — ML-KEM-768과 X25519의 공유 비밀을 이어 붙여 HKDF-SHA256에 넣었다. 16진수는 돌릴 때마다 다르다).

```text
--- (3) 하이브리드: 두 공유 비밀을 이어 붙여 KDF 에 넣는다
이어 붙인 비밀=64B (ML-KEM-768 32B || X25519 32B)
정상 양 끝의 키          = f768d6a868139e64…
X25519 절반만 아는 쪽의 키 = 0d0e9c5968da33b6…  같은가=false
둘 다 아는 쪽의 키        = f768d6a868139e64…  같은가=true
```

- 이 출력은 KDF의 입력이 둘 다여야 한다는 것만 보인다. "하나가 깨져도 안전하다"의 증명은 아니다. RFC 10024는 이 안전성 분석이 TLS 1.3의 메시지 기록(transcript)에 크게 기대며, 다른 프로토콜에서 비슷하게 섞은 것이 안전하다고 가정할 수 없다고 적는다. 직접 만든 프로토콜에 이어 붙이기를 옮겨 쓰지 않는다.

### 실험: 그룹마다의 핸드셰이크

(실험, 같은 PC · Go 1.27.1 `crypto/tls`, 2027-01-01 — 루프백에서 자체 서명 인증서로 TLS 1.3 핸드셰이크를 하고, 클라이언트가 쓴 첫 레코드의 크기와 협상된 그룹을 찍었다. 줄 머리는 "클라이언트 설정 ↔ 서버 설정"이고 "기본"은 `CurvePreferences`를 비운 것이다. "받은 것"은 ECDSA 서명의 길이 때문에 돌릴 때마다 몇 바이트 달라진다)

```text
--- (1) 그룹마다의 핸드셰이크 (클라이언트 설정 ↔ 서버 설정)
X25519 만 ↔ 기본                      ClientHello= 253B  보낸 것= 317B  받은 것= 702B  그룹=X25519             HelloRetryRequest=false
기본 ↔ 기본                            ClientHello=1485B  보낸 것=1549B  받은 것=1789B  그룹=X25519MLKEM768     HelloRetryRequest=false
기본 ↔ X25519 만                      ClientHello=1485B  보낸 것=1549B  받은 것= 702B  그룹=X25519             HelloRetryRequest=false
기본 ↔ P-256 만                       ClientHello=1485B  보낸 것=1847B  받은 것= 827B  그룹=CurveP256          HelloRetryRequest=true
X25519MLKEM768 만 ↔ X25519 만        ClientHello=1437B  실패: client=remote error: tls: handshake failure / server=tls: no key exchanges supported by both client and server
X25519MLKEM768 만 ↔ 기본              ClientHello=1437B  보낸 것=1501B  받은 것=1790B  그룹=X25519MLKEM768     HelloRetryRequest=false
--- (2) ClientHello 를 1460바이트씩 나눠 보낼 때 (세그먼트 하나의 크기를 흉내)
read 한 번만 하는 서버, X25519 만 : read() 한 번에 253B, 레코드는 253B → 계속
read 한 번만 하는 서버, 기본     : read() 한 번에 1460B, 레코드는 1485B → 깨진 메시지로 보고 끊음
길이만큼 읽는 서버,    기본     : 레코드 1485B 를 다 읽음 → 계속
```

- 관찰 1: ClientHello가 253바이트에서 1485바이트로 커졌다. 늘어난 1232바이트 가운데 1216바이트가 5절 그림의 `key_share`다. 서버의 답도 약 1088바이트 커졌다(ML-KEM 암호문).
- 관찰 2: 기본 클라이언트는 혼합 그룹과 `X25519`의 key share를 **함께** 보낸다. 그래서 혼합을 모르는 서버(`X25519` 만)와도 추가 왕복 없이 `X25519`로 맺어졌다. 낡은 상대와 계속 말이 통하는 것은 협상 덕이다.
- 관찰 3: 서버가 `P-256`만 받으면 클라이언트가 보낸 두 key share 가운데 쓸 것이 없어 `HelloRetryRequest`가 나갔고 ClientHello가 한 번 더 갔다(보낸 것 1847바이트). 왕복 한 번이 는다([network/29](../../network/29-tls-handshake/2-summary.md)의 "추측이 틀리면").
- 관찰 4: 혼합 그룹**만** 남긴 클라이언트는 혼합을 모르는 서버와 맺지 못했다. 겹치는 그룹이 없으면 협상은 실패로 끝난다.
- 관찰 5: (2)는 흉내다. ClientHello를 1460바이트씩 나눠 쓰게 하고, `read()`를 한 번만 부르는 서버를 직접 짜서 붙였다. 253바이트는 한 번에 다 읽혔고 1485바이트는 한 번에 1460바이트만 읽혔다. tldr.fail이 적은 실제 버그가 이 꼴이다 — 큰 ClientHello가 패킷 하나를 넘으면 `read()` 한 번이 전체를 돌려주지 않을 수 있고, 그것에 대비하지 않은 서버가 연결을 거부한다. TCP에서 읽기 한 번이 메시지 하나가 아니라는 것은 [network/24-application-protocol-framing](../../network/24-application-protocol-framing/2-summary.md)의 주제다.

### 6. 암호 민첩성 — 갈아 끼울 수 있게 두기

- 전제는 "어떤 알고리즘이든 언젠가 낡는다"다. RFC 7696(BCP 201)은 프로토콜 설계자가 계산 능력이나 암호 분석의 발전이 결국 어떤 알고리즘이든 쓸모없게 만든다고 가정해야 한다고 적는다. CSWP 39는 이번 전환이 마지막도 아닐 것이라고 적는다.
- 민첩하지 못했을 때 걸린 시간(CSWP 39 · RFC 7696):

| 전환 | 걸린 시간 | 근거 |
|---|---|---|
| Triple DES → AES | 23년(AES 표준 2001년 ~ Triple DES 금지 2024년) | CSWP 39 §2.1 |
| SHA-1 → SHA-256 | 명세에서 널리 쓰이기까지 5년 넘게 | RFC 7696 §3.3 |
| 암호 전환 일반 | 표준화에서 정보 시스템에 다 들어가기까지 10 ~ 20년 | IR 8547 §1 |

- 민첩성을 이루는 부품은 넷이다(RFC 7696 · CSWP 39의 정리).

```text
  ① 식별자      데이터와 메시지에 "무슨 알고리즘인가"가 실려 있다
  ② 협상        두 쪽이 함께 아는 것 가운데 가장 좋은 것을 고르고, 그 고름이 무결성으로 지켜진다
  ③ 구현의 분리  애플리케이션은 암호 API를 부르고, 알고리즘은 그 뒤에서 갈아 끼운다
  ④ 측정과 정책  무엇이 실제로 쓰이는지 세고, 무엇을 받을지를 설정으로 정한다
```

- ① 식별자. RFC 7696은 프로토콜이 쓰는 알고리즘이나 묶음을 식별할 장치를 두어야 한다(MUST)고 적고, 식별자가 없으면 알고리즘을 바꾸는 데 프로토콜 판 번호를 올리는 것 같은 큰 변경이 필요하다고 적는다. 식별자를 싣는 것이 "a minimal step toward cryptographic algorithm agility"다.
- ② 협상의 무결성. 같은 RFC는 알고리즘의 선택이나 협상이 무결성으로 보호되어야 하며(SHOULD) 그렇지 않으면 다운그레이드 공격에 열린다고 적는다. 받는 쪽이 지원하는 것 가운데 가장 약한 것으로 끌어내릴 수 있기 때문이다.
- ③ 구현의 분리. CSWP 39는 암호 API가 애플리케이션의 구현과 알고리즘의 구현을 떼어 놓아, 같은 호출로 다른 알고리즘을 쓰게 한다고 적는다. 위 크기 실험의 `KEM.getInstance(…)` · `Signature.getInstance(…)`가 그런 API다 — 이름 문자열만 바꿔 서명 넷(Ed25519 · ML-DSA 세 묶음)을 같은 코드로 돌렸다.
- ④ 측정. RFC 7696은 구현된 알고리즘이 실제로 쓰이는지 측정해야 하고(SHOULD) 쓰이지 않으면 뒤의 릴리스에서 빼야 한다고 적는다. 같은 문서의 말로 "eliminate the cruft".
- 민첩성에도 값이 있다. 맞바꿈:

| 고르는 것 | 얻는 것 | 치르는 것 |
|---|---|---|
| 알고리즘 하나를 박아 둔다 | 협상이 없어 프로토콜이 단순하다. 운영자가 고를 것이 없다 | 깨졌다는 소식에 답하는 길이 명세의 다음 판을 쓰고 구현하고 배포하는 것뿐이다(RFC 7696 §3.3) |
| 여러 알고리즘을 받는다 | 새것으로 옮겨 가는 동안 옛 상대와 통한다 | 드물게 쓰이는 코드에 버그가 숨는다. 약한 것이 오래 남는다. 다운그레이드의 표면이 생긴다(§3.2 · §4) |

- 하나로 박더라도 식별자는 둔다. RFC 7696 §3.3은 가장 단순한 프로토콜에도 무슨 알고리즘을 쓰는지 알리는 판 번호가 필요하다고 적는다. §3.2는 한번 배포된 알고리즘은 누군가와의 상호 운용이 깨지므로 빼기가 매우 어렵다고 적는다.
- 그래서 목표는 "선택지를 많이"가 아니라 "**바꾸는 비용을 작게**"다. 받는 목록은 짧게 두고, 그 목록을 코드가 아니라 설정에 둔다.
- 메시지가 싣고 온 식별자를 **그대로 믿는** 것은 민첩성이 아니라 취약점이다. JWT의 `alg`를 토큰이 고르게 둔 사고가 그 예다([12-tokens-and-jwt](../12-tokens-and-jwt/2-summary.md)의 4절). 식별자는 "무엇으로 검증할지 찾는 열쇠"이고, 찾은 뒤에는 받는 쪽의 정책이 허락한 것인지 따로 본다.
- 민첩성으로 못 고치는 것도 있다. RFC 7696 §4는 알고리즘은 멀쩡한데 프로토콜이 그것을 쓰는 방식에 공격이 발견되는 경우가 대부분이고, 그때는 알고리즘을 바꾸는 것으로 모자라 프로토콜을 고쳐야 한다고 적는다.

### 실험: 식별자와 정책으로 서명 알고리즘을 바꾼다

(실험, 같은 PC · JDK 25.0.1, 2027-01-01 — 서명마다 알고리즘 식별자(1 = Ed25519, 2 = ML-DSA-65)를 싣고, "무엇으로 서명하나 · 무엇을 받나"를 정책 객체로 두어 네 단계로 바꿨다. 공격은 식별자 1의 개인키를 알아낸 쪽을 그 키로 직접 서명해 흉내 냈다)

```text
--- 1단계: Ed25519 로만 서명하고 받는다
doc-1 alg=1 → 통과(Ed25519, 서명 64B)
doc-2 alg=1 → 통과(Ed25519, 서명 64B)
doc-3 alg=1 → 통과(Ed25519, 서명 64B)
--- 2단계: 받는 쪽을 먼저 넓힌다(1 · 2 를 받음). 서명은 아직 1
doc-4 alg=1 → 통과(Ed25519, 서명 64B)
--- 3단계: 서명을 2 로 바꾼다(코드는 그대로, 정책 한 줄)
doc-1 alg=1 → 통과(Ed25519, 서명 64B)
doc-2 alg=1 → 통과(Ed25519, 서명 64B)
doc-3 alg=1 → 통과(Ed25519, 서명 64B)
doc-4 alg=1 → 통과(Ed25519, 서명 64B)
doc-5 alg=2 → 통과(ML-DSA-65, 서명 3309B)
검증에 쓰인 알고리즘의 횟수: {1=4, 2=1}
--- 4단계: 1 을 받지 않기로 한다
doc-1 alg=1 → 거절(정책이 Ed25519 를 받지 않음)
doc-2 alg=1 → 거절(정책이 Ed25519 를 받지 않음)
doc-3 alg=1 → 거절(정책이 Ed25519 를 받지 않음)
doc-4 alg=1 → 거절(정책이 Ed25519 를 받지 않음)
doc-5 alg=2 → 통과(ML-DSA-65, 서명 3309B)
--- 공격: 1 의 개인키를 알아낸 쪽이 새 문서에 식별자 1 로 서명해 보낸다 / 없는 식별자 9
3단계 정책(1 · 2 를 받음): 통과(Ed25519, 서명 64B)
4단계 정책(2 만 받음)    : 거절(정책이 Ed25519 를 받지 않음)
식별자 9                 : 거절(모르는 식별자 9)
```

- 관찰 1: 차례는 **받는 쪽 먼저, 만드는 쪽 나중**이다. 2단계에서 검증자가 2를 알게 한 뒤에 3단계에서 서명을 바꿨다. 13번의 키 회전과 같은 차례다.
- 관찰 2: 3단계에서 바뀐 것은 정책 한 줄이다. 식별자가 실려 있어 옛 서명과 새 서명이 한 저장소에 섞여도 각각 맞는 알고리즘으로 검증됐다.
- 관찰 3: 새것으로 **서명하기 시작한 것만으로는** 지켜지지 않는다. 옛 알고리즘을 받는 동안에는 그것을 깬 쪽이 옛 식별자로 만든 위조가 통과한다(3단계 정책). 받는 목록에서 빼야 닫힌다.
- 관찰 4: 그런데 빼는 순간 옛 문서 넷이 전부 거절됐다. 오래 두는 서명은 끊기 전에 새 알고리즘으로 다시 서명하거나, 끊은 뒤에도 "옛 데이터를 읽는 길"을 따로 남겨야 한다. RFC 7696 §4도 저장된 데이터를 지키는 프로토콜은 새 데이터에는 더 쓰지 않는 옛 알고리즘을 계속 지원해야 한다고 적는다.
- 관찰 5: 횟수 `{1=4, 2=1}`이 4단계로 가도 되는지를 알려 주는 재료다. 1의 횟수가 0이 아닌 동안에는 끊으면 깨지는 것이 있다. 거꾸로 0은 그 기간에 검증된 적이 없다는 뜻일 뿐이다 — 저장소에 옛 서명이 남았는지는 식별자로 따로 센다.

## 쓰이는 자료구조·알고리즘

- **격자와 오차 섞인 선형 방정식**: ML-KEM · ML-DSA가 기대는 MLWE는 행렬과 벡터의 곱에 작은 오차를 더한 꼴이다. 행렬 연산은 [math/13-linear-algebra-essentials](../../math/13-linear-algebra-essentials/2-summary.md), 나머지 연산은 [math/11-modular-arithmetic](../../math/11-modular-arithmetic/2-summary.md).
- **해시 나무**: SLH-DSA는 해시 함수만으로 서명을 만든다. FIPS 205의 그림 목록에 Merkle 해시 나무가 있다. 구조는 [data-structure/27-merkle-tree](../../data-structure/27-merkle-tree/2-summary.md).
- **키 유도 함수(HKDF)**: 이어 붙인 두 공유 비밀을 하나의 키 재료로 섞는다. TLS 1.3 키 스케줄에서의 자리는 [network/29](../../network/29-tls-handshake/2-summary.md)의 4절.
- **식별자 → 구현의 표**: 알고리즘 등록부는 해시 맵 조회 한 번이다([data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)). IANA의 "TLS Supported Groups" 등록부가 같은 구조의 공용판이다. RFC 7696은 한 번 등록한 식별자를 바꾸거나 지우지 말고 폐기 표시를 하라고 적는다.
- **받는 목록 = 집합의 교집합**: 협상은 두 쪽 목록의 교집합에서 고르는 일이다. 교집합이 비면 실패다(핸드셰이크 실험의 다섯째 줄).

## 적용 — 풀어나가는 법

### 1. 순서

1. **어디에 무슨 암호가 쓰이는지 적는다.** CSWP 39 §5는 전략의 주요 활동 가운데 하나로 암호 사용의 목록(inventory) 만들기를 든다. 코드 · 라이브러리 · 프로토콜 · 인증서 · 저장된 암호문과 서명을 적고, 각각 알고리즘과 키 길이를 붙인다.
2. **X가 긴 것부터 고른다.** 오래 비밀이어야 하는 데이터가 지나가는 연결이 먼저다(2절). 하루 뒤면 가치가 없는 데이터의 연결은 뒤로 간다.
3. **키 합의부터 바꾼다.** 대개는 코드가 아니라 판 올림이다 — TLS 1.3과, 혼합 그룹이 기본인 라이브러리 판(5절의 표). 양 끝이 다 올라가야 혼합으로 맺어진다.
4. **맺어진 그룹을 잰다.** 올린 뒤 실제 연결이 무슨 그룹으로 맺어지는지 센다(아래 2). 세지 않으면 조용히 옛 그룹으로 맺어지는 것을 모른다.
5. **서명은 길을 먼저 닦는다.** 식별자를 싣고, 크기 가정을 없애고(3309바이트의 서명이 들어갈 자리), 받는 쪽을 먼저 넓힌다. 실제 전환 시점은 상대(인증 기관 · 클라이언트)가 준비됐는지에 달려 있다.
6. **옛것을 끊는 날을 정한다.** 연결이라면 옛 그룹의 횟수가 0이 된 뒤, 저장된 것이라면 다시 서명 · 다시 암호화를 마친 뒤.

### 2. 지금 연결이 무슨 그룹으로 맺어졌나

```go
// 핸드셰이크 뒤에 협상된 키 합의 그룹을 읽는다 — CurveID 는 Go 1.25, HelloRetryRequest 는 Go 1.26 부터 있다
st := conn.ConnectionState()
log.Printf("tls group=%v hrr=%v", st.CurveID, st.HelloRetryRequest)   // 예: group=X25519MLKEM768 hrr=false
```

(실험, 같은 PC · Go 1.27.1 서버(기본 설정) · OpenSSL 3.0.13 클라이언트와 Go 1.27.1 클라이언트, 2027-01-01 — 루프백의 한 서버에 두 클라이언트가 차례로 붙었다)

```text
$ openssl s_client -connect 127.0.0.1:18443   (OpenSSL 3.0.13)
Server Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_128_GCM_SHA256
$ Go 1.27.1 기본 클라이언트
client: 그룹=X25519MLKEM768 HelloRetryRequest=false
$ 서버가 본 것
server: 그룹=X25519 HelloRetryRequest=false
server: 그룹=X25519MLKEM768 HelloRetryRequest=false
```

- 같은 서버인데 클라이언트의 라이브러리 판에 따라 그룹이 갈렸다. 암호군 이름(`TLS_AES_128_GCM_SHA256`)에는 키 합의가 드러나지 않으므로 07번에서 본 `Server Temp Key` 줄이나 `CurveID`를 봐야 한다. OpenSSL 3.5의 `s_client`는 이 줄의 이름이 `Peer Temp Key`이고, 임시 키를 꺼낼 수 없는 그룹이면 `Negotiated TLS1.3 group:` 줄로 그룹 이름을 찍는다(3.5 소스 — 돌리지 않았다).
- 이 PC의 OpenSSL 3.0.13은 ML-KEM을 모른다. 같은 환경에서 `openssl list -kem-algorithms`는 RSA 한 줄만 냈고, `-groups X25519MLKEM768`은 `group 'X25519MLKEM768' cannot be set`으로 거절됐다. 운영체제가 싣고 온 라이브러리의 판이 곧 쓸 수 있는 알고리즘의 목록이다.
- 서버에서는 이 값을 연결마다 지표로 센다(그룹 이름을 라벨로). 혼합의 비율이 오르지 않으면 어느 쪽 끝이 낡았는지를 찾는다.

### 3. 저장하는 것에 식별자를 싣는다

```java
// 실험의 뼈대 — 식별자 → 구현의 등록부와, 무엇으로 서명하고 무엇을 받을지의 정책
record Alg(int id, String keyGen, String sig) {}
static final Map<Integer, Alg> REGISTRY = Map.of(
    1, new Alg(1, "Ed25519", "Ed25519"),
    2, new Alg(2, "ML-DSA-65", "ML-DSA"));        // 한 번 준 번호는 다시 쓰지 않는다

record Policy(int signWith, Set<Integer> accept) {}     // 설정에서 읽는다
record Signed(int alg, byte[] sig, String doc) {}

static String verify(Policy p, Signed m) throws Exception {
    Alg a = REGISTRY.get(m.alg());
    if (a == null) return "거절(모르는 식별자)";
    if (!p.accept().contains(m.alg())) return "거절(정책이 받지 않음)";    // 식별자를 믿지 않고 정책에 비춘다
    Signature s = Signature.getInstance(a.sig());
    s.initVerify(publicKeyFor(a.id()));                                  // 키도 식별자에 묶여 있다
    s.update(m.doc().getBytes(StandardCharsets.UTF_8));
    return s.verify(m.sig()) ? "통과" : "거절(서명 불일치)";
}
```

- 서명과 공개키를 담는 자리에 길이를 박아 두지 않는다. Ed25519에 맞춘 64바이트 칸에는 3309바이트가 들어가지 않는다.
- 암호문도 같다. 09번의 봉투 암호화는 암호문에 키 식별자와 판을 함께 저장한다([09](../09-randomness-and-key-management/2-summary.md)의 5절). 거기에 알고리즘 식별자가 한 칸 더 붙는다.
- 키와 알고리즘을 묶는다. 키 하나를 여러 알고리즘에 돌려 쓰게 두면 메시지가 고른 알고리즘으로 그 키가 쓰인다(12번의 HS256 · RS256 혼동).

### 4. 목록을 박지 않는다

```java
// 피할 것 — 2023년에 "안전한 목록"으로 박아 둔 설정이 2027년에 혼합 그룹을 막는다(이 메서드는 JDK 20 부터 있다)
params.setNamedGroups(new String[] {"x25519", "secp256r1"});

// JDK 27: 박지 않으면 기본 목록의 맨 앞이 X25519MLKEM768 이다(JEP 527).
// 꼭 고쳐야 하면 코드가 아니라 시스템 속성으로 둔다:  -Djdk.tls.namedGroups=X25519MLKEM768,x25519,secp256r1
```

- 위 두 줄은 JEP 527의 API 설명을 따른 예이고 돌리지 않았다(이 PC에 JDK 27이 없다).
- Go도 같다. `Config.CurvePreferences`를 비워 두면 판을 올릴 때 기본값이 따라 올라온다. 채워 두면 그 목록에 묶인다. Go 1.24부터 이 목록의 차례는 무시되고 무엇을 켤지만 정한다.
- 설정 파일의 그룹 · 암호군 목록에는 "왜 이 목록인가 · 언제 다시 볼 것인가"를 옆에 적는다. 까닭이 없는 목록은 아무도 지우지 못한다.

## 장애 시나리오와 대처

### 1. 클라이언트를 올렸더니 일부 서버에만 연결이 멈춘다

- **현상**: 라이브러리(Go 1.24 이상 · OpenSSL 3.5 이상 등)를 올린 뒤 특정 외부 API 하나에만 TLS 연결이 맺어지지 않는다. 다른 상대는 멀쩡하다.
- **보이는 형태**: 핸드셰이크 단계의 타임아웃이나 연결 리셋. 옛 판의 클라이언트로는 같은 서버에 붙는다.
- **원인**: ClientHello가 패킷 하나를 넘게 커졌고(실험 1485바이트), 상대 서버나 그 앞의 장비가 ClientHello를 `read()` 한 번에 다 읽는다고 가정했다(tldr.fail). 혼합을 모르는 것이 문제가 아니다 — 바르게 짠 서버는 모르는 그룹을 무시하고 아는 것을 고른다.
- **대처**: 상대에게 알리는 것이 근본 조치다. 그동안은 **그 상대에 한해** 옛 그룹만 내놓는다(Go는 그 클라이언트의 `CurvePreferences`, 프로세스 전체라면 `GODEBUG=tlsmlkem=0`). 예외에는 기한과 까닭을 적는다 — 전체에 끄면 모든 연결이 조용히 옛 그룹으로 돌아간다.

### 2. 판을 올렸는데 혼합 그룹으로 맺어지지 않는다

- **현상**: 양 끝을 혼합 그룹이 기본인 판으로 올렸다. 그런데 연결의 그룹을 세어 보니 전부 `X25519`다.
- **보이는 형태**: `ConnectionState.CurveID`나 `s_client`의 `Server Temp Key`(3.5에서는 `Peer Temp Key`)가 여전히 `X25519`. 오류는 어디에도 없다.
- **원인**: 몇 년 전에 박아 둔 그룹 목록(`CurvePreferences` · `setNamedGroups` · 웹 서버의 곡선 설정)이 기본값을 덮는다. 또는 양 끝 사이의 TLS를 끝내는 장비(로드 밸런서 · 프록시)가 낡았다. 협상은 겹치는 것 가운데서 고르므로 실패하지 않고 **조용히** 옛 그룹으로 맺어진다.
- **대처**: 박아 둔 목록을 찾아 지우거나 혼합 그룹을 더한다. 구간마다(클라이언트 ↔ 프록시, 프록시 ↔ 서버) 그룹을 따로 센다. 지표가 없었다면 이 장애는 발견되지 않는다.

### 3. 혼합 그룹만 남겼더니 옛 상대가 붙지 못한다

- **현상**: 보안 강화로 서버의 그룹을 혼합만 남겼다. 그날부터 일부 클라이언트(옛 앱 · 옛 런타임 · 배치 서버)의 요청이 전부 실패한다.
- **보이는 형태**: 클라이언트에 `handshake failure` alert, 서버 로그에 `no key exchanges supported by both client and server`(실험의 다섯째 줄).
- **원인**: 겹치는 그룹이 없다. 받는 쪽이 준비됐는지 세지 않고 옛것을 끊었다.
- **대처**: 옛 그룹을 되살리고, 그룹별 연결 수를 먼저 센다. 옛 그룹의 비율이 충분히 내려가고 남은 상대를 알아낸 뒤에 끊는다. 순서는 넓히기 → 세기 → 끊기다.

### 4. 새 알고리즘으로 바꿨는데 옛 알고리즘의 위조가 통과한다

- **현상**: 서명을 새 알고리즘으로 바꾼 지 오래됐다. 그런데 옛 알고리즘으로 서명된, 본 적 없는 문서가 검증을 통과했다.
- **보이는 형태**: 검증 로그에 옛 식별자가 찍힌 통과 기록. 발급 기록에는 그 문서가 없다.
- **원인**: 만드는 쪽만 바꾸고 받는 목록에서 옛 알고리즘을 빼지 않았다. 받는 동안에는 가장 약한 알고리즘이 전체의 보안 수준이다(서명 실험의 "3단계 정책").
- **대처**: 받는 목록에서 뺀다. 빼기 전에 옛 서명이 남은 데이터를 다시 서명하거나, 옛 데이터를 읽는 길을 따로 두고 그 길로는 새 문서를 받지 않는다. 옛 식별자의 검증 횟수를 지표로 두어 0이 아닌데 끊거나 0인데 남겨 두는 일을 막는다.

### 5. 커진 서명과 키가 자리에 들어가지 않는다

- **현상**: 시험 환경에서 서명 알고리즘을 ML-DSA로 바꾸자 저장이나 전송이 실패한다.
- **보이는 형태**: DB의 길이 초과 오류, 헤더나 쿠키의 크기 제한에 걸린 요청, 고정 길이 버퍼에 맞춘 파서의 오류.
- **원인**: 서명 64바이트 · 공개키 32바이트를 전제로 한 칸과 버퍼와 한도. ML-DSA-65는 서명 3309바이트 · 공개키 1952바이트다(크기 실험).
- **대처**: 알고리즘을 바꾸기 전에 크기 가정을 찾는다 — 칼럼의 길이, 메시지 크기 한도, 토큰을 헤더에 싣는 자리. 길이를 식별자에서 얻도록 고친다. 서명을 요청마다 헤더에 싣는 설계는 크기 때문에 다시 봐야 할 수 있다.

## 핵심 문장

- 충분히 큰 양자 컴퓨터는 지금 널리 쓰는 공개키 암호의 어려운 문제를 푼다. 대칭 암호와 해시는 훨씬 덜 취약해서, 바꿔야 하는 것은 키 합의와 서명이다.
- 기밀성은 소급해 깨지고 인증은 그렇지 않다. 그래서 지금 모으고 나중에 푸는 공격을 막는 키 합의가 먼저다.
- 전방 비밀성은 장기 키가 새도 과거의 트래픽이 풀리지 않게 할 뿐이다. 임시 키 합의의 공개값이 풀리는 것은 막지 못한다.
- 혼합 키 교환은 새 알고리즘과 옛 알고리즘의 비밀을 이어 붙여 둘을 다 깨야 풀리게 한다. 값은 커진 ClientHello와 복잡도다.
- 암호 민첩성은 선택지를 늘리는 것이 아니라 바꾸는 비용을 줄이는 것이다. 식별자 · 무결성 있는 협상 · 구현의 분리 · 측정이 부품이다.
- 전환의 차례는 받는 쪽을 넓히고, 만드는 쪽을 바꾸고, 세어 보고, 옛것을 끊는 것이다. 끊지 않으면 옛 알고리즘이 계속 전체의 약한 고리다.

## 관련 주제·근거

- 선행
  - [06-public-key-and-signatures](../06-public-key-and-signatures/2-summary.md) — 공개키 암호가 기대는 어려운 문제, 서명
  - [07-key-exchange-forward-secrecy](../07-key-exchange-forward-secrecy/2-summary.md) — DH · ECDHE, 전방 비밀성, 녹음해 두고 나중에 푸는 위협
- 후속 · 연결
  - [network/29-tls-handshake](../../network/29-tls-handshake/2-summary.md) — `key_share` · `HelloRetryRequest` · 키 스케줄 · [network/30-x509-and-chain-validation](../../network/30-x509-and-chain-validation/2-summary.md) — 인증서의 서명과 공개키
  - [network/54-ssh-protocol-and-tunnels](../../network/54-ssh-protocol-and-tunnels/2-summary.md) — OpenSSH의 혼합 키 교환 기본값 · [network/24-application-protocol-framing](../../network/24-application-protocol-framing/2-summary.md) — 읽기 한 번은 메시지 하나가 아니다
  - [09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md) — 키 수명 · 봉투 암호화 · [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md) — 받는 쪽 먼저 넓히는 회전의 차례
  - [12-tokens-and-jwt](../12-tokens-and-jwt/2-summary.md) — 메시지가 알고리즘을 고르게 둔 사고 · [03-symmetric-encryption-and-aead](../03-symmetric-encryption-and-aead/2-summary.md) — 바꾸지 않아도 되는 쪽
  - [math/13-linear-algebra-essentials](../../math/13-linear-algebra-essentials/2-summary.md) · [math/11-modular-arithmetic](../../math/11-modular-arithmetic/2-summary.md) · [data-structure/27-merkle-tree](../../data-structure/27-merkle-tree/2-summary.md) · [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)
- NIST(2027-01-01에 받음)
  - FIPS 203 ML-KEM(초록 · §3 KEM의 세 알고리즘 · 표 2 · 표 3) <https://doi.org/10.6028/NIST.FIPS.203> · FIPS 204 ML-DSA(초록 · 표 2 · 보안 범주) <https://doi.org/10.6028/NIST.FIPS.204> · FIPS 205 SLH-DSA(초록 · 표 2) <https://doi.org/10.6028/NIST.FIPS.205>
  - 보도 자료 "NIST Releases First 3 Finalized Post-Quantum Encryption Standards"(2024-08-13 — 이름을 바꾼 것 · 예비) <https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards> · "NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption"(2025-03-11) <https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption> · 사업 페이지 <https://csrc.nist.gov/projects/post-quantum-cryptography>
  - NIST IR 8547 "Transition to Post-Quantum Cryptography Standards"(확정판, 2026년 10월 — §1 · §2.1 · §3 Mosca · §3.2 혼합 · §4 일정 · 표 1 · 표 5 · §4.1.3 대칭) <https://doi.org/10.6028/NIST.IR.8547>
  - NIST CSWP 39 "Considerations for Achieving Crypto Agility"(2025-12-19, 2026-06-29 고침 — 정의 · §2 과거의 전환 · §4 암호 API · §5 목록) <https://doi.org/10.6028/NIST.CSWP.39-upd1>
- RFC
  - RFC 7696(BCP 201) Guidelines for Cryptographic Algorithm Agility — §1 · §2.1 식별자 · §2.4 협상의 무결성 · §3.2 · §3.3 · §4 <https://www.rfc-editor.org/rfc/rfc7696>
  - RFC 9954 Hybrid Key Exchange in TLS 1.3(2026년 7월) — §1.2 동기 · §1.3 · §2 KEM · §3 이어 붙이기 · §4 크기 <https://www.rfc-editor.org/rfc/rfc9954> · RFC 10024(2026년 8월) — §4 key share와 공유 비밀의 크기 · §6 · §7 식별자 <https://www.rfc-editor.org/rfc/rfc10024>
  - RFC 9794 Terminology for Post-Quantum Traditional Hybrid Schemes — PQ/T hybrid의 정의 <https://www.rfc-editor.org/rfc/rfc9794> · IANA "TLS Supported Groups" <https://www.iana.org/assignments/tls-parameters/tls-parameters.xhtml#tls-parameters-8>
- 구현의 문서와 소스
  - Go 1.24 릴리스 노트(`crypto/mlkem` · `X25519MLKEM768` 기본 · `tlsmlkem=0` · 차례 무시) <https://go.dev/doc/go1.24> · Go 1.27 릴리스 노트(`crypto/mldsa`) <https://go.dev/doc/go1.27> · Go 1.27.1 `crypto/tls`의 `Config.CurvePreferences` · `ConnectionState` 문서(`go doc`)와 `api/go1.25.txt` · `api/go1.26.txt`
  - OpenSSL `openssl-3.5` 가지의 `NEWS.md` · `CHANGES.md`(3.5.0, 2025-04-08 — PQC 지원 · 기본 key share) <https://github.com/openssl/openssl/blob/openssl-3.5/NEWS.md> · `apps/lib/s_cb.c`(`s_client`가 찍는 임시 키 줄)
  - JEP 496 · JEP 497(JDK 24 — ML-KEM · ML-DSA) <https://openjdk.org/jeps/496> · <https://openjdk.org/jeps/497> · JEP 510(JDK 25 — KDF API) <https://openjdk.org/jeps/510> · JEP 527(JDK 27 — TLS 1.3 혼합 키 교환) <https://openjdk.org/jeps/527> · JDK 25 소스의 `SSLParameters.setNamedGroups`(`@since 20`)
- 그 밖
  - tldr.fail(큰 ClientHello와 `read()` 한 번의 버그 · 인증은 덜 급한 까닭) <https://tldr.fail/>
  - W. Castryck, T. Decru "An efficient key recovery attack on SIDH" ePrint 2022/975(초록) <https://eprint.iacr.org/2022/975> · M. Mosca "Cybersecurity in an era with quantum computers: will we be ready?" ePrint 2015/1075(초록) <https://eprint.iacr.org/2015/1075>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64, 2027-01-01)
  - JDK 25.0.1 temurin: X25519 · ML-KEM 세 묶음의 공개값 · 암호문 · 공유 비밀의 크기, Ed25519 · ML-DSA 세 묶음 · RSA-2048의 공개키와 서명의 크기, 두 공유 비밀을 이어 붙여 HKDF에 넣기
  - Go 1.27.1 `crypto/tls`(루프백 · 자체 서명): 그룹 설정 여섯 조합의 ClientHello 크기 · 협상된 그룹 · `HelloRetryRequest`, ClientHello를 1460바이트씩 나눠 보낼 때 `read()` 한 번만 하는 서버의 흉내
  - JDK 25.0.1: 식별자와 정책으로 Ed25519에서 ML-DSA-65로 옮기는 네 단계와 옛 식별자의 위조
  - Go 1.27.1 서버에 OpenSSL 3.0.13 `s_client`와 Go 클라이언트를 붙여 그룹 견주기, OpenSSL 3.0.13의 `list -kem-algorithms` · `-groups X25519MLKEM768`
  - 돌리지 않은 것: JDK 27의 TLS 혼합 그룹(이 PC에 없다) · OpenSSL 3.5 · 실제 네트워크에서 ClientHello가 두 패킷으로 나뉘는 것(루프백에서 쓰기를 나눠 흉내 냈다) · SLH-DSA · ML-DSA 인증서 · 양자 알고리즘
