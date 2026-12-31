# api-design/31-api-caller-authentication-schemes — API 호출자 인증 방식: API 키 · 요청 서명 · 클라이언트 자격 증명 · mTLS 가운데 고르기 — 정리 (힌트)

## 해결하는 문제

[14-rate-limit-and-quota-contracts](../14-rate-limit-and-quota-contracts/2-summary.md)는 "인증된 요청은 API 키 · 사용자 · 테넌트로 센다"고 했고, 그 키가 어떻게 생겨 어디에 실려 오는지는 묻지 않았다.
[09-async-apis-and-webhooks](../09-async-apis-and-webhooks/2-summary.md)는 서버가 보내는 웹훅에 서명을 붙였고, [security/14-oauth2-and-oidc](../../security/14-oauth2-and-oidc/2-summary.md)는 **사용자가** 앱에 권한을 넘기는 흐름을 다뤘다.
이 주제는 그 사이에 남은 물음을 다룬다. 사용자 없이 API를 부르는 프로그램(다른 회사의 서버 · 사내의 다른 서비스 · 배치 작업)이 누구인지를 어떻게 확인하고, 방식 넷 가운데 무엇을 고르나.
여기서 고른 방식은 [19-api-gateway-and-bff](../19-api-gateway-and-bff/2-summary.md)에서 게이트웨이가 대신 검사하는 일(오프로딩)의 내용이 된다.

방식을 고를 때 답해야 하는 물음은 셋이다.

- **요청에 무엇이 실려 가나.** 비밀 그 자체인가, 비밀로 만든 증명인가.
- **그것이 새면 무엇을 할 수 있나.** 로그 한 줄 · 가로챈 요청 하나 · 서버의 저장소가 새는 경우를 따로 본다.
- **어떻게 바꾸나.** 호출자를 멈추지 않고 비밀을 갈아 끼울 수 있나.

- *호출자(caller)*: API에 요청을 보내는 프로그램이다. 이 주제에서는 사람이 아니라 서버 · 배치 · 다른 회사의 시스템을 가리킨다.
- *bearer 자격 증명*: 들고 있기만 하면 쓸 수 있는 문자열이다. 누가 내놓았는지는 묻지 않는다. API 키와 bearer 토큰이 여기에 든다.
- *소유 증명(proof of possession)*: 비밀을 보내지 않고, 그 비밀로만 만들 수 있는 값을 보내 "나는 이 키를 갖고 있다"를 보이는 것이다. 서명과 TLS 핸드셰이크의 클라이언트 인증이 여기에 든다.

쉬운 예: 창고에 물건을 넣고 빼는 거래처를 확인하는 방법 넷이 있다.
열쇠를 복사해 준다. 열쇠를 주운 사람도 문을 연다.
주문서마다 거래처의 도장을 찍게 한다. 도장은 거래처가 갖고 있고, 주문서의 수량을 고치면 도장 자국과 맞지 않는다.
거래처가 관리실에서 신분을 확인받고 그날만 쓰는 방문증을 받아 온다. 방문증을 잃어버려도 내일이면 못 쓴다.
거래처 전용 출입구에서 사원증과 본인을 대조한 뒤 들여보낸다.

똑같은 구조다.
열쇠가 API 키, 도장 찍은 주문서가 서명한 요청, 방문증이 클라이언트 자격 증명으로 받은 access token, 전용 출입구가 mTLS(상호 TLS)다.

실무 예:
- 저장소에 올라간 설정 파일에 API 키가 들어 있었고, 며칠 뒤 모르는 주소에서 그 키로 호출이 들어온다(아래 장애 1).
- 키를 새것으로 바꾸면서 옛 키를 바로 지웠더니, 아직 옛 키를 쓰던 호출자 절반이 401을 받는다(아래 장애 3).

## 동작·원리

### 1. 호출자가 내놓는 것 — bearer와 소유 증명

HTTP는 인증의 틀만 정한다. 서버는 `401`과 `WWW-Authenticate`로 무엇을 내놓으라고 알리고, 클라이언트는 `Authorization` 헤더에 자격 증명을 싣는다(RFC 9110 §11.3 · §11.4).
RFC 9110은 인증 스킴을 스스로 정하지 않고, 이 틀 밖의 방법(전송 계층의 인증 · 다른 헤더)도 쓸 수 있다고 적는다(§11.1 · §11.4).
그래서 네 방식은 요청의 서로 다른 자리에 선다.

```text
                     요청에 비밀이 실린다            요청에 증명만 실린다
                     (bearer)                        (소유 증명)
 오래 쓰는 것        ① API 키                        ② 요청 서명 (요청마다 서명)
                        X-API-Key: sk_...               Signature: ...
 짧게 쓰는 것        ③ 클라이언트 자격 증명          ④ mTLS (연결마다 핸드셰이크)
                        → 받은 access token              + 인증서에 묶은 토큰
                        Authorization: Bearer ...
```

- 왼쪽 칸은 **가로챈 문자열이 곧 호출 권한**이다. 그 문자열의 범위 안에서는 어떤 요청이든 새로 만들 수 있다.
- 오른쪽 칸은 가로챈 것이 증명일 뿐이다. 증명은 그 요청이나 그 연결에만 맞는다.
- 아래 줄은 새더라도 쓸 수 있는 시간이 짧다.

OWASP API Security Top 10(2023)의 API2 "Broken Authentication"은 인증 방식을 뜻대로 이해하고 쓰라고 적는다. "OAuth is not authentication, and neither are API keys." API 키는 사용자 인증에 쓰지 말고 API 클라이언트의 인증에만 쓰라는 것도 같은 글의 예방책이다.

### 2. API 키 — 발급 · 범위 · 회전

API 키는 서버가 만들어 호출자에게 건네는 긴 무작위 문자열이다. 호출자는 요청마다 그것을 그대로 싣는다.

```text
 발급   서버: 무작위 문자열 생성 ──(화면에 한 번)──> 호출자가 비밀 저장소에 보관
        서버 저장소: 키의 해시 · 범위 · 만료 · 주인
 사용   호출자 ── X-API-Key: sk_live_ab12..._9f3k... ──> 서버: 해시해서 찾는다 → 범위 확인
 회전   새 키 발급 → 둘 다 받는 겹침 기간 → 옛 키의 호출이 0이 되면 옛 키 만료
```

**키가 가리키는 것.** 키가 무엇을 가리키는지는 내주는 쪽이 정한다. 프로젝트일 수도 있고 서비스의 계정일 수도 있다.
Google Cloud 문서는 표준 API 키가 요청을 과금과 쿼터를 위해 프로젝트에 잇는 수단이고, 주체(principal)를 식별하지 않는다고 적는다. 주체가 없으니 IAM으로 권한을 확인할 수 없다. 서비스 계정에 묶은 키(authorization key)는 따로 있고, 그 키는 그 서비스 계정으로 인증된다.

**만드는 법.** 키의 꼴에 정보를 넣어 두면 새는 것을 찾기 쉽다.

- GitHub는 2021년에 토큰의 꼴을 바꾸며 종류마다 접두사(`ghp` · `gho` · `ghs` 등)를 붙였다. 접두사 뒤의 구분자 `_`는 Base64 글자가 아니어서, SHA 같은 무작위 문자열과 우연히 겹치지 않는다.
- 같은 글은 끝 6자리에 32비트 체크섬(CRC32를 Base62로)을 넣었다고 적는다. 스캐너가 데이터베이스에 묻지 않고도 가짜를 걸러 낸다.
- Stripe의 키도 접두사로 종류를 구별한다. 공개해도 되는 키는 `pk_`, 전체 권한의 비밀 키는 `sk_`, 권한을 줄인 키는 `rk_`로 시작한다.
- Stripe는 라이브 모드의 비밀 키를 만들 때 **한 번만** 보여 준다. 나중에 다시 볼 수 없고, 잃어버리면 회전하거나 지우고 새로 만든다.
- 서버는 키의 원문 대신 해시를 저장한다. 저장소가 새도 해시로는 호출할 수 없다(아래 실험 E1). 같은 원리를 refresh 토큰에 쓴 것이 [security/17-refresh-token-rotation-and-revocation](../../security/17-refresh-token-rotation-and-revocation/2-summary.md)에 있다. 키는 길고 무작위라서 비밀번호처럼 느린 KDF를 쓰지 않아도 된다는 것은 [security/08-password-storage-and-kdf](../../security/08-password-storage-and-kdf/2-summary.md)의 "낮은 엔트로피 입력"이라는 조건에서 끌어낸 풀이다.

**싣는 자리.** URL이 아니라 헤더에 싣는다.

- OWASP REST Security Cheat Sheet는 비밀번호 · 토큰 · API 키가 URL에 나오면 안 된다고 적는다. 웹 서버 로그에 남기 때문이다.
- Google Cloud 문서도 쿼리 파라미터 대신 `x-goog-api-key` 헤더를 쓰라고 한다. Stripe는 비밀 키를 `Authorization` 헤더의 값으로 받는다.
- bearer 토큰도 같다. RFC 6750 §2.3은 URI 쿼리에 싣는 방법을 "URL이 로그에 남을 가능성이 크다"는 까닭으로 쓰지 말라고 한다(SHOULD NOT).

**범위를 줄인다.** 키 하나가 할 수 있는 일을 줄여 두면 샜을 때의 피해가 줄어든다.

- Stripe는 서비스나 쓰임마다 비밀 키를 따로 만들고 필요한 권한만 주라고 권한다. 서비스 하나가 뚫렸을 때의 영향을 줄이려는 것이다.
- Google Cloud는 제한 둘을 함께 걸라고 권한다. 어느 API를 부를 수 있나(API 제한)와 어디서 부를 수 있나(웹사이트 · IP 주소 · 앱 — 애플리케이션 제한)다. 제한 없는 키는 안전하지 않다고 적는다.

**회전.** 키는 호출자와 서버 양쪽에 있어서 한순간에 바꿀 수 없다. 그래서 둘 다 통하는 기간이 필요하다.

- Stripe 대시보드에서 키를 회전하면 옛 키와 새 키가 **최대 7일** 함께 통한다. 옛 키를 만료시키기 전에 그 키의 요청 로그를 보고, 요청이 0이 된 뒤에 만료하라고 문서가 적는다.
- Google Cloud 문서는 주기적으로 새 키를 만들고 앱을 옮긴 뒤 옛 키를 지우라고 한다.
- 비밀을 코드 밖에 두는 법과 유출 뒤의 차례는 [security/09-randomness-and-key-management](../../security/09-randomness-and-key-management/2-summary.md) 6절에 있다.

API 키의 한계는 bearer라는 데서 나온다. 키는 요청의 내용과 아무 관계가 없어서, 키 하나를 본 사람은 그 키의 범위 안에서 어떤 요청이든 만든다.
OWASP REST Security Cheat Sheet는 민감하거나 값진 자원을 API 키에만 기대어 지키지 말라고 적는다.

### 3. 요청 서명 — 비밀을 보내지 않고 요청마다 증명한다

호출자는 비밀 키를 보내지 않는다. 요청에서 뽑은 글자들을 키로 서명해 그 값만 싣는다. 서버는 같은 글자들을 스스로 뽑아 서명을 다시 계산하거나 공개키로 검증한다.

```text
 호출자                                             서버
 서명 원문 = 메서드 · 경로 · 본문의 해시            같은 규칙으로 서명 원문을 다시 만든다
            · 만든 시각 · nonce · 키 ID                    │
      │                                                    ▼
      ▼                                             서명을 검증한다 ── 다르면 401
 서명 = HMAC(비밀 키, 서명 원문)                    만든 시각이 허용 창 안인가 ── 아니면 401
      또는 개인키 서명                              nonce를 본 적이 있나 ── 있으면 401
 요청 + 서명 + 키 ID ─────────────────────────────> 통과
```

- *서명 원문(signature base)*: 서명의 입력이 되는 글자들이다. 요청의 어느 부분을 어떤 차례와 꼴로 이어 붙일지를 정한 것이다.
- *정규화(canonicalization)*: 두 쪽이 같은 요청에서 글자 하나까지 같은 서명 원문을 만들게 하는 규칙이다. 헤더 이름의 대소문자 · 공백 · 쿼리의 차례를 두 쪽이 다르게 다루면 서명이 맞지 않는다.

표준과 널리 쓰이는 회사 규칙이 하나씩 있다.

**HTTP Message Signatures(RFC 9421, 2024-02).** HTTP 메시지의 일부에 전자서명이나 MAC을 붙이는 표준이다.

- 서명에 넣을 부분을 고른다(covered components). 헤더 필드 이름과, `@method` · `@authority` · `@path`처럼 메시지에서 끌어낸 값을 쓴다(§2).
- 서명 파라미터는 `created`(만든 시각, 권장) · `expires` · `nonce` · `alg` · `keyid` · `tag`다. 이것도 서명 원문의 마지막 줄 `@signature-params`에 들어가 함께 서명된다(§2.3).
- 서명은 `Signature` 필드에, 무엇을 서명했는지는 `Signature-Input` 필드에 싣는다(§4).
- 본문은 그대로는 서명 범위에 들지 않는다. 본문의 다이제스트를 `Content-Digest` 필드(RFC 9530)에 싣고 그 필드를 서명한다. 검증하는 쪽은 서명만이 아니라 **다이제스트가 실제 본문과 맞는지도** 확인해야 한다. 하지 않으면 본문을 바꾸고 필드를 그대로 둔 요청이 통과한다(§7.2.8).
- TLS가 있는데 서명을 따로 두는 까닭을 §1이 적는다. TLS는 연결 하나에서만 무결성을 지키는데, 호출자와 애플리케이션 사이에는 TLS를 끝내는 게이트웨이처럼 독립된 연결이 여럿 있을 수 있다.

**AWS Signature Version 4.** AWS API가 쓰는 규칙이다.

- 정규 요청(canonical request)은 여섯 줄이다: HTTP 메서드 · 경로 · 쿼리 · 헤더들 · 서명한 헤더의 이름 · 본문의 해시.
- 비밀 접근 키로 바로 서명하지 않는다. 날짜 · 리전 · 서비스를 차례로 HMAC에 넣어 **그날 그 리전 그 서비스에만 통하는 서명 키**를 끌어낸다.
- 재전송을 막으려고 시각을 넣는다. 문서는 대부분의 경우 요청이 타임스탬프의 시각에서 5분 안에 도착해야 한다고 적는다.

서명이 스스로 막지 못하는 것을 RFC 9421의 보안 절이 적는다.

- **서명에 넣지 않은 부분은 바뀌어도 통과한다**(§7.2.1). 넣을 수 있는 만큼 넣고, 검증하는 쪽은 서명된 부분만 믿는다.
- **같은 요청을 그대로 다시 보내는 것은 서명만으로 막지 못한다**(§7.2.2). `nonce`로 한 번만 받고, `created` · `expires`로 쓸 수 있는 시간을 줄인다.
- **서명은 감추지 않는다.** TLS는 그대로 필요하고, TLS가 서명이 가로채이는 것을 막아 재전송도 어렵게 한다(§7.1.2).
- **대칭 키(HMAC)면 검증하는 쪽도 서명을 만들 수 있다.** 검증 서버가 뚫리면 공격자가 호출자 행세를 한다. 할 수 있으면 비대칭 방식을 쓰라고 권한다(§7.3.3).

웹훅의 서명([09](../09-async-apis-and-webhooks/2-summary.md) 4절)은 같은 원리를 반대 방향으로 쓴 것이다. HMAC 자체와 상수 시간 비교는 [security/05-mac-and-hmac](../../security/05-mac-and-hmac/2-summary.md)에 있다.

### 4. 클라이언트 자격 증명 — 긴 비밀을 짧은 토큰으로 바꾼다

OAuth 2.0의 클라이언트 자격 증명 방식(client credentials grant)은 사용자 없이 클라이언트가 **자기 이름으로** access token을 받는 흐름이다(RFC 6749 §4.4).

```text
 호출자(클라이언트)              인가 서버                       API(자원 서버)
   │ POST /token                   │                               │
   │ grant_type=client_credentials │                               │
   │ + 클라이언트 인증 ───────────>│ 클라이언트를 인증한다         │
   │<── access_token, expires_in ──│                               │
   │                                                               │
   │ GET /reports   Authorization: Bearer <access_token> ─────────>│ 토큰을 검증한다
   │<──────────────────────────────────────────────── 200 ─────────│ (서명 · exp · aud · scope)
```

- 이 방식은 기밀 클라이언트만 써야 한다(MUST). 응답에 refresh 토큰을 넣지 않는 것이 권고다(SHOULD NOT, §4.4 · §4.4.3). 토큰이 끝나면 클라이언트가 자기 자격 증명으로 다시 받는다(아래 실험 E3). 기밀 클라이언트의 뜻은 [security/14](../../security/14-oauth2-and-oidc/2-summary.md) 1절에 있다.
- 긴 비밀은 인가 서버에만 간다. API 서버 · 게이트웨이 · 그 로그에는 짧게 사는 토큰만 지나간다.
- 토큰 서버는 한 시간 이하의 짧은 bearer 토큰을 내주고, 쓰일 곳(audience)을 토큰에 적어 범위를 좁히라는 것이 RFC 6750 §5.3의 권고다(SHOULD).
- API는 토큰만 검증한다. JWT의 검증 차례는 [security/12-tokens-and-jwt](../../security/12-tokens-and-jwt/2-summary.md) 3절, 공개키를 받아 오는 법은 [security/13-jwks-and-key-rotation](../../security/13-jwks-and-key-rotation/2-summary.md)에 있다.

"클라이언트 인증"을 하는 방법이 다시 여럿이다. OpenID Connect Core §9와 RFC 8705가 이름을 붙인 방법들이다.

| 방법 | 토큰 엔드포인트에 내놓는 것 | 인가 서버가 저장하는 것 |
|---|---|---|
| `client_secret_basic`(기본값) | HTTP Basic에 실은 `client_secret` | 공유 비밀(해시로 둘 수 있다) |
| `client_secret_post` | 본문에 실은 `client_secret` | 공유 비밀(해시로 둘 수 있다) |
| `client_secret_jwt` | 공유 비밀로 HMAC한 JWT | 공유 비밀의 원문(HMAC을 다시 계산해야 한다) |
| `private_key_jwt` | 개인키로 서명한 JWT | 공개키 |
| `tls_client_auth`(RFC 8705) | TLS 핸드셰이크의 클라이언트 인증서 | 기대하는 인증서의 이름 |

- 인가 서버는 자격 증명을 평문으로 두지 말고 해시로 두거나 암호화하라는 것이 RFC 6819 §5.1.4.1.3의 권고다. 비밀의 원문이 있어야 하는 방식은 해시만으로는 되지 않는다고 같은 절이 적는다.
- 본문에 `client_secret`을 싣는 방법은 권하지 않는다(RFC 6749 §2.3.1, NOT RECOMMENDED). 비밀번호 방식이므로 토큰 엔드포인트를 무차별 대입에서 지켜야 한다(MUST).
- `private_key_jwt`의 JWT는 `iss`와 `sub`가 `client_id`이고, `aud`가 인가 서버를 가리키며, `exp`와 `jti`가 있어야 한다. 이 JWT는 다시 써도 된다고 따로 합의하지 않았으면 한 번만 써야 한다(OpenID Connect Core §9). 인가 서버는 서명이 틀린 JWT를 거절해야 하고(MUST), `exp`까지 쓴 `jti`를 기억해 재사용을 막을 수 있다(MAY)(RFC 7523 §3).
- `aud`에 적는 값은 2026-11에 바뀌었다. RFC 7523은 토큰 엔드포인트의 URL을 써도 된다고 했고 OpenID Connect Core §9는 그것을 권했다(SHOULD). RFC 7523을 고친 RFC 10070 §4는 클라이언트 인증의 `aud`가 **인가 서버의 발급자 식별자(issuer) 하나뿐**이어야 하고 토큰 엔드포인트의 URL을 쓰면 안 된다고 정한다(MUST NOT). 인가 서버는 그렇지 않은 JWT를 거절해야 한다(MUST). `aud`의 값이 모호한 틈을 타는 공격이 발견됐기 때문이다(§1).
- RFC 9700 §2.5는 클라이언트 인증에 비대칭 암호(mTLS나 `private_key_jwt`)를 권한다(RECOMMENDED). 인가 서버가 민감한 대칭 키를 저장하지 않아도 돼서 키 유출에 더 강하다는 것이 까닭이다.

받은 access token은 여전히 bearer다. 짧게 살 뿐이고, 사는 동안에는 훔친 쪽이 쓸 수 있다. 이것을 막는 것이 다음 절의 "묶기"다.

### 5. mTLS — 연결에서 증명한다

mTLS는 TLS 핸드셰이크에서 클라이언트도 인증서를 내고 그 개인키로 서명해 소유를 증명하는 방식이다. 핸드셰이크의 흐름 · 인증서에서 신원을 꺼내는 법 · 발급과 갱신은 [network/32-mtls-and-cert-operations](../../network/32-mtls-and-cert-operations/2-summary.md)에 있다. 여기서는 API의 호출자 인증으로 쓸 때의 것만 본다.

```text
 (가) mTLS만                   호출자 ═══ mTLS ═══> API     인증서의 이름 = 호출자
 (나) 인증서에 묶은 토큰       호출자 ═══ mTLS ═══> 인가 서버 : 토큰에 인증서의 해시를 적는다
                               호출자 ═══ mTLS ═══> API       : 연결의 인증서와 토큰의 해시를 대조
```

RFC 8705(2020-02)가 OAuth에서의 쓰임 둘을 정한다.

- **클라이언트 인증.** 방법이 둘이다. PKI 방식은 인증서 체인을 검증하고 인증서의 이름(DN이나 SAN 하나)이 그 클라이언트에 등록된 것과 같은지 본다. 같은 이름으로 새 인증서를 받으면 인가 서버의 설정을 바꾸지 않고 인증서를 회전할 수 있다(§2.1). 자체 서명 방식은 체인을 검증하지 않고, 낸 인증서가 미리 등록한 인증서 가운데 하나인지 본다. PKI를 운영하지 않아도 된다(§2.2).
- **인증서에 묶은 access token.** 인가 서버가 토큰의 `cnf` 클레임에 인증서의 SHA-256 해시(`x5t#S256`)를 넣는다(§3.1). API는 TLS 층에서 클라이언트 인증서를 꺼내 토큰의 것과 대조해야 하고, 다르면 `401`과 `invalid_token`으로 거절해야 한다(§3, MUST).
- API 서버는 mTLS가 쓰일 것을 미리 알고 있어야 한다. 토큰은 핸드셰이크가 끝난 뒤에 오는 데이터라서, 토큰을 보고 인증서를 요구할지를 정할 수 없다. 그래서 한 서버의 자원 전부에 mTLS를 요구하거나, mTLS를 쓰는 자원과 보통 자원을 다른 호스트 이름 · 포트에 두는 구성이 흔할 것이라고 명세가 적는다(§3).

- *sender-constrained 토큰*: 특정 보낸 쪽만 쓸 수 있게 묶은 토큰이다. 보낸 쪽은 어떤 비밀을 안다는 것을 보여야 토큰이 받아들여진다(RFC 9700 §2.2.1). 같은 절은 훔친 토큰의 오용을 막기 위해 mTLS나 DPoP 같은 묶기를 쓰라고 권한다(SHOULD).
- *DPoP*: TLS 층을 쓸 수 없을 때의 애플리케이션 층 묶기다(RFC 9449, 2023-09). 클라이언트가 요청마다 개인키로 서명한 JWT를 `DPoP` 헤더에 싣고, 토큰은 그 공개키의 해시(`cnf.jkt`)에 묶인다. DPoP는 토큰을 묶는 장치이고 클라이언트 인증에 쓰는 것이 아니라고 명세가 적는다(§1).

mTLS의 값은 TLS를 끝내는 자리에서 치른다. 게이트웨이나 로드 밸런서가 TLS를 끝내면 그 뒤의 앱은 인증서를 직접 보지 못한다. 신원을 헤더로 넘길 때의 위조 문제는 network/32의 3절에 있다.

### 실험: 네 방식에 같은 공격을 건다

Node 표준 라이브러리로 네 방식의 검증을 짧게 짜고, 저장소 유출 · 가로챈 요청 · 훔친 토큰을 차례로 넣었다. 시계는 손으로 돌리는 변수다. 인증서는 `openssl`로 만든 사설 CA와 클라이언트 인증서 둘(A · B)이다.

```javascript
// auth31.mjs — 서명 검증: 서명 → 만든 시각 → nonce 의 차례
function verifySigned(request, seenNonces) {
  const secret = signingSecrets.get(request.keyId);
  if (!secret) return '401(unknown keyid)';
  const expected = crypto.createHmac('sha256', secret).update(signatureBase(request, request.covered)).digest();
  const given = Buffer.from(request.signature, 'hex');
  if (given.length !== expected.length || !crypto.timingSafeEqual(given, expected)) return '401(signature mismatch)';
  if (Math.abs(now - request.created) > WINDOW) return `401(created ${now - request.created}s old)`;
  if (seenNonces) {
    if (seenNonces.has(request.nonce)) return '401(nonce reused)';
    seenNonces.add(request.nonce);
  }
  return '200';
}
```

(실험, Node v18.19.1 · OpenSSL 3.0.13 · Linux 7.0.0 · 루프백, 2027-01-01 — 두 번 돌려 무작위 값(키 · 해시) 말고는 같은 출력. E3의 인가 서버는 RFC 10070대로 `aud`가 발급자 식별자 `https://as.example.com`일 때만 받는다)

```text
[E1] API 키 — 해시로 저장 · 범위 · 회전의 겹침 기간
  발급된 키의 꼴: sk_demo_8a7ba181_…(길이 49) | 서버가 저장한 것: sha256 14bb28d1c1f8e8d3…
  올바른 키 + orders:read  → 200(billing-svc)
  올바른 키 + orders:write → 403(scope orders:write missing)
  저장소에서 빼낸 해시를 키 자리에 넣음 → 401(bad key)
  회전 직후(유예 3600초): 옛 키 200(billing-svc) · 새 키 200(billing-svc)
  3601초 뒤:               옛 키 401(expired key) · 새 키 200(billing-svc)
[E2] 공격자가 요청 하나를 통째로 가로챘다(로그 · 프록시에서)
  API 키: 가로챈 키로 전혀 다른 요청(POST /keys)을 새로 만듦 → 200(billing-svc)
  서명: 원래 요청 → 200
  서명: 본문의 amount 를 10 → 9000 으로 바꿈 → 401(signature mismatch)
  서명: 경로를 /transfers → /keys 로 바꿈 → 401(signature mismatch)
  서명: 60초 뒤 그대로 다시 보냄(nonce 기억 없음) → 200
  서명: 같은 일을 nonce 를 기억하는 서버에 → 첫 번째 200 · 두 번째 401(nonce reused)
  서명: 360초 뒤 그대로 다시 보냄(창 300초) → 401(created 360s old)
  서명: query 를 서명 범위에서 뺀 요청의 dry=1 을 dry=0 으로 바꿈 → 200
[E3] 클라이언트 자격 증명 — 개인키로 서명한 단언을 토큰으로 바꾼다
  인가 서버가 이 클라이언트에 대해 저장한 것: ed25519 공개키(개인키 · 공유 비밀 없음)
  새 단언(exp = 60초 뒤) → 토큰 발급(expires_in 300)
  같은 단언을 한 번 더 → invalid_client(jti reused)
  aud 가 다른 서버인 단언 → invalid_client(aud mismatch)
  aud 가 이 서버의 토큰 엔드포인트 URL 인 단언 → invalid_client(aud mismatch)
  등록된 공개키만 아는 공격자가 다른 키로 서명한 단언 → invalid_client(bad signature)
  받은 토큰으로 API 호출 → 200
  301초 뒤 같은 토큰 → 401(invalid_token(expired)) | 새 단언으로 다시 받음 → 토큰 발급(expires_in 300)
[E4] mTLS — 연결에서 호출자를 알아내고, 토큰을 인증서에 묶는다
  /mtls-only  인증서 A 로 연결 → 200 caller=client-a
  /mtls-only  인증서 없이 연결 → 401 client certificate required
  /reports    묶지 않은 토큰을 훔쳐 인증서 없이 → 200 caller=reporting-svc
  /reports    A 에 묶은 토큰 + 인증서 A → 200 caller=reporting-svc
  /reports    A 에 묶은 토큰을 훔쳐 인증서 B 로 → 401 invalid_token(certificate does not match cnf)
  /reports    A 에 묶은 토큰을 훔쳐 인증서 없이 → 401 invalid_token(certificate does not match cnf)
```

- 관찰 1 (E1) — 서버는 해시만 갖고 있어서, 저장소에서 빼낸 값을 키 자리에 넣어도 401이다. 범위에 없는 일은 키가 맞아도 403이다. 회전한 뒤 유예 기간에는 두 키가 다 통하고, 기간이 지나면 옛 키만 401이 된다.
- 관찰 2 (E2 첫 줄) — API 키를 실은 요청 하나를 본 공격자는 그 키로 **전혀 다른 요청**을 만들어 200을 받았다. 키는 요청의 내용에 묶여 있지 않다.
- 관찰 3 (E2) — 서명한 요청은 본문이나 경로를 바꾸면 401이다. 그대로 다시 보낸 것은 창(300초) 안에서 200이었고, nonce를 기억하는 서버만 두 번째를 막았다. 창이 지나면 nonce 기억이 없어도 401이다.
- 관찰 4 (E2 마지막 줄) — 쿼리를 서명 범위에서 뺀 요청은 `dry=1`을 `dry=0`으로 바꿔도 200이었다. 서명이 맞다는 것은 서명에 넣은 부분이 그대로라는 뜻일 뿐이다.
- 관찰 5 (E3) — 인가 서버에는 공개키만 있다. 공개키를 아는 것만으로는 단언을 만들지 못했다. 같은 단언의 재사용(`jti`)과 다른 서버를 겨냥한 단언(`aud`)도 거절됐다. 이 서버의 것이어도 토큰 엔드포인트의 URL을 `aud`로 적은 단언은 거절됐다. 토큰은 300초 뒤 401이 됐고 호출자는 새 단언으로 다시 받았다.
- 관찰 6 (E4) — 묶지 않은 토큰은 훔친 쪽이 인증서 없이 써도 200이었다. 인증서 A에 묶은 토큰은 인증서 B의 연결에서도, 인증서 없는 연결에서도 401이었다.

실험의 서명 원문은 RFC 9421의 꼴을 줄인 직접 짠 것이고, 인가 서버는 access token을 HS256으로 서명하는 축소판이다. RFC 9421 · SigV4의 라이브러리나 실제 인가 서버 제품을 돌려 본 것은 아니다.

### 6. 네 방식을 견준다

같은 물음에 네 방식이 내는 답을 표로 모은다.

| 물음 | API 키 | 요청 서명 | 클라이언트 자격 증명 | mTLS |
|---|---|---|---|---|
| 요청에 실리는 것 | 비밀 그 자체 | 요청마다의 서명 | 짧게 사는 토큰 | 실리는 것 없음(연결이 증명) |
| 서버가 저장하는 것 | 키의 해시 | 공유 비밀이나 공개키 | 공유 비밀이나 공개키(인가 서버만) | 믿는 CA와 기대하는 이름 |
| 가로챈 요청 하나로 | 키의 범위 안에서 어떤 요청이든 | 창 안의 재전송, 서명에 넣지 않은 부분의 변조 | 토큰이 끝날 때까지 토큰의 범위 안에서 어떤 요청이든 | 다시 쓸 것이 없다 |
| 회전 | 두 키의 겹침 기간 | 키 ID로 두 키를 함께 받는다 | 토큰은 저절로, 클라이언트 비밀은 따로 | 인증서의 발급과 갱신 |
| 치르는 값 | 거의 없다 | 정규화 · 시계 · nonce 저장 | 인가 서버를 운영한다 | 인증서 운영 · TLS를 끝내는 자리 |

- 방식은 섞어 쓴다. 클라이언트 자격 증명의 클라이언트 인증을 mTLS나 `private_key_jwt`로 하고, 받은 토큰을 인증서에 묶을 수 있다. 묶는 법은 RFC 8705가 정하고, 비대칭 클라이언트 인증과 토큰 묶기는 RFC 9700이 권한다(§2.2.1 · §2.5).
- 어느 방식이든 인증은 "누구인가"까지만 답한다. "무엇을 해도 되나"는 범위와 정책을 따로 본다([security/15-access-control-models](../../security/15-access-control-models/2-summary.md)).

실패했을 때의 응답도 계약이다.

- 자격 증명이 없거나 틀리면 `401`이고 `WWW-Authenticate`를 함께 보내야 한다(RFC 9110 §15.5.2, MUST). 자격 증명은 맞는데 그 일을 할 권한이 없으면 `403`이다(§11.4 · §15.5.4). 실험 E1의 두 줄이 이 차이다.
- bearer 토큰의 오류 코드는 RFC 6750 §3.1이 정한다. 만료 · 폐기 · 깨진 토큰은 `invalid_token`과 401, 범위가 모자라면 `insufficient_scope`와 403이다.
- 키가 없거나 틀렸을 때 빈 본문의 `200`을 돌려주면 안 된다. 클라이언트가 "데이터 없음"과 "인증 안 됨"을 구별하지 못한다(OWASP REST Security Cheat Sheet). 상태 코드 고르기의 나머지는 [03-status-codes-for-apis](../03-status-codes-for-apis/2-summary.md)에 있다.

## 쓰이는 자료구조·알고리즘

- **해시 표 — 키 ID로 행을 찾는다.** 키의 앞부분에 찾는 데 쓰는 ID를 넣어 두면 서버는 그 ID로 한 행을 찾고 해시 하나만 견준다. 구조는 [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)에 있다.
- **암호학적 해시** — 키의 원문 대신 저장하는 값, 본문의 다이제스트, 인증서의 지문(`x5t#S256`)이 모두 SHA-256이다([security/04-hash-functions-and-digests](../../security/04-hash-functions-and-digests/2-summary.md)).
- **HMAC과 전자서명** — 요청 서명과 단언의 서명이다. 대칭은 [security/05-mac-and-hmac](../../security/05-mac-and-hmac/2-summary.md), 비대칭은 [security/06-public-key-and-signatures](../../security/06-public-key-and-signatures/2-summary.md)에 있다.
- **TTL이 있는 집합** — 본 `nonce`는 `created`에 허용 창을 더한 시각까지, `jti`는 `exp`까지 기억한다. 그 시각이 지난 값은 시각 검사가 걸러 내므로 지워도 된다. 중복을 걸러 내는 같은 구조가 [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md)에 있다.
- **키 유도 사슬** — SigV4는 비밀 키에서 날짜 · 리전 · 서비스를 차례로 HMAC해 좁은 범위의 서명 키를 만든다. 앞 단계의 출력이 다음 단계의 키가 된다.

## 적용 — 풀어나가는 법

### 1. 방식을 고르는 차례

1. **호출자가 사람인지 프로그램인지 먼저 구별한다.** 사람이 로그인해 쓰는 것이면 이 주제가 아니라 세션이나 OAuth의 인가 코드 흐름이다([security/14](../../security/14-oauth2-and-oidc/2-summary.md)). API 키로 사용자를 인증하지 않는다.
2. **호출자가 비밀을 지킬 수 있는 곳에서 도는지 본다.** 브라우저나 모바일 앱에 넣은 키는 비밀이 아니다. 그런 키는 공개해도 되는 식별자로만 쓰고, 드러나도 괜찮은 일만 허용한다(Stripe의 `pk_`는 한정된 API 조작만 된다).
3. **요청 하나가 샜을 때의 피해를 적어 본다.** 읽기 전용이고 한도만 세면 되는 공개 API면 범위를 줄인 API 키로 충분하다. 돈이 움직이거나 되돌릴 수 없는 일이면 비밀이 요청에 실리지 않는 쪽으로 간다.
4. **호출자와 API 사이에 무엇이 있는지 본다.** TLS를 끝내는 중간 장비가 여럿이고 요청의 내용까지 지켜야 하면 요청 서명이다. 양쪽이 한 조직이고 인증서를 자동으로 내주는 기반이 있으면 mTLS다.
5. **호출자가 많고 API가 여럿이면 클라이언트 자격 증명을 쓴다.** 긴 비밀을 아는 곳이 인가 서버 하나로 줄고, API들은 토큰만 검증한다.
6. **값진 자원이면 토큰을 묶는다.** 클라이언트 인증을 비대칭으로 하고 access token을 인증서나 DPoP 키에 묶는다.
7. **회전하는 법을 발급하는 날에 정한다.** 두 자격 증명을 함께 받는 기간 · 옛것의 사용량을 보는 화면 · 만료시키는 차례를 문서에 적는다.

### 2. API 키를 내주는 서버가 정할 것

아래는 키를 저장하는 표의 꼴을 보이려는 예다. 이 PC에서 돌리지 않았다.

```sql
CREATE TABLE api_keys (
  key_id      char(8)      PRIMARY KEY,   -- 키 원문의 앞부분에 드러나 있는 찾기용 ID
  key_hash    char(64)     NOT NULL,      -- SHA-256(키 원문). 원문은 저장하지 않는다
  owner       text         NOT NULL,      -- 어느 서비스 · 어느 고객의 키인가
  scopes      text[]       NOT NULL,      -- 이 키로 할 수 있는 일
  created_at  timestamptz  NOT NULL,
  expires_at  timestamptz,                -- 회전하면 옛 키에 유예 기간의 끝을 적는다
  last_used   timestamptz                 -- 옛 키의 호출이 0이 됐는지 보는 데 쓴다
);
```

- 꼴: 종류를 알리는 접두사 + 찾기용 ID + CSPRNG로 만든 비밀. 무작위 값을 만드는 법은 [security/09](../../security/09-randomness-and-key-management/2-summary.md)에 있다.
- 원문은 만든 직후 한 번만 보여 주고 해시만 저장한다. 비교는 상수 시간으로 한다.
- 키마다 주인과 범위를 둔다. 서비스 여럿이 키 하나를 함께 쓰지 않게 한다.
- 로그에는 키의 원문을 남기지 않고 찾기용 ID만 남긴다.
- 회전 API는 새 키를 내주고 옛 키에 유예 기간을 건다(실험 E1).

### 3. 서명을 검증하는 서버가 정할 것

- 서명에 **꼭 들어 있어야 하는 부분의 목록**을 서버가 정하고, 빠진 요청은 서명이 맞아도 거절한다. 메서드 · 호스트 · 경로 · 쿼리 · 본문의 다이제스트 · 만든 시각이 기본이다. 실험의 `verifySigned`는 요청이 적어 온 범위를 그대로 믿어서 E2의 마지막 줄이 통과했다.
- 본문은 받은 바이트 그대로로 다이제스트를 계산한다. 파싱한 뒤 다시 직렬화한 것으로 계산하면 공백 하나로 값이 달라진다([security/05](../../security/05-mac-and-hmac/2-summary.md) 3절).
- 허용 창과 nonce의 보관 기간을 함께 정한다. nonce는 그 요청의 `created`에 창을 더한 시각까지 기억해야 한다. 창이 ±300초이고 호출자의 시계가 300초 앞서 있으면 받은 때부터 600초다.
- 키 ID로 키를 찾고, 회전 때는 한 호출자에 키 둘을 함께 둔다.
- 서버가 여러 대면 nonce 집합을 함께 써야 한다. 함께 쓰는 상태가 없으면 한 번만 받기를 엄격히 지키기 어렵다는 것을 RFC 9449 §11.1이 DPoP의 `jti`에 대해 적는다.

### 4. 진단 — 401이 날 때 보는 차례

아래 명령은 꼴을 보이려는 예다. 이 PC에서 돌리지 않았다.

```bash
curl -si https://api.example.com/v1/reports -H 'X-API-Key: sk_demo_xxxxxxxx_...' | head -n 12
curl -si https://api.example.com/v1/reports --cert client.crt --key client.key -H 'Authorization: Bearer ...'
```

- 응답의 `WWW-Authenticate`와 오류 본문을 먼저 읽는다. `invalid_token`인지, 인증서가 맞지 않는 것인지, 범위가 모자란 403인지가 거기에 있다.
- API 키: 키의 접두사와 찾기용 ID로 어느 환경의 누구 키인지 본다. 만료됐는지, 회전의 유예 기간이 끝났는지 본다.
- 서명: 두 쪽의 서명 원문을 글자 그대로 견준다. 가장 먼저 볼 것은 본문의 바이트 · 경로의 인코딩 · 헤더의 값 · 시계의 차이다.
- 토큰: `exp` · `aud` · `scope`를 읽는다. 묶인 토큰이면 `cnf`의 지문과 지금 연결의 인증서 지문을 견준다.
- mTLS: TLS를 어디서 끝내는지부터 확인한다. 진단 명령은 network/32의 적용 3절에 있다.
- 지표: 401과 403을 키 ID · 클라이언트 ID마다 센다. 회전 뒤에 한 호출자만 401이 늘면 그 호출자가 옛 자격 증명을 쓰고 있는 것이다.

## 장애 시나리오와 대처

### 1. 저장소에 올라간 API 키로 모르는 곳에서 호출이 들어온다

- **현상**: 평소에 없던 주소에서 정상 키로 호출이 들어온다. 사용량과 요금이 갑자기 는다.
- **보이는 형태**: 요청은 모두 200이다. 인증 실패 로그에는 아무것도 없다. 키의 주인을 찾아가면 공개 저장소의 설정 파일에 키가 있다.
- **원인**: API 키는 bearer다. 문자열을 본 쪽은 주인과 똑같이 호출한다(실험 E2 첫 줄). git에서 지워도 이력에 남는다([security/09](../../security/09-randomness-and-key-management/2-summary.md) 6절).
- **대처**: 먼저 그 키를 만료시키고 새 키를 낸다. 키에 접두사를 두어 스캐너가 찾게 하고, 키마다 범위와 부를 수 있는 곳을 줄여 둔다. 키를 클라이언트 코드나 저장소에 넣지 않는다(Google Cloud 문서).

### 2. URL에 실은 키가 로그와 기록에 남는다

- **현상**: 키를 준 적 없는 사람이 키를 알고 있다. 접근 로그를 볼 수 있는 사람 모두가 키를 볼 수 있었다.
- **보이는 형태**: 접근 로그의 요청 줄에 `?api_key=...`가 그대로 찍혀 있다.
- **원인**: URL은 웹 서버 로그에 그대로 남는다. 로그를 읽을 수 있는 사람과 시스템이 키도 보게 된다.
- **대처**: 키와 토큰은 헤더로만 받고, 쿼리로 온 것은 거절한다. 이미 남은 로그가 있으면 그 키를 샌 것으로 보고 회전한다. 로그에 쓰기 전에 민감한 값을 가리는 처리는 [security/26-security-logging-and-audit](../../security/26-security-logging-and-audit/2-summary.md)에 있다.

### 3. 키를 바꾸자 호출자 절반이 401을 받는다

- **현상**: 키 회전을 한 직후 일부 호출자의 요청이 전부 실패한다.
- **보이는 형태**: 특정 키 ID의 401이 회전 시각부터 급증한다. 다른 키는 멀쩡하다.
- **원인**: 옛 키를 새 키와 한순간에 바꿨다. 호출자의 서버 가운데 새 키를 아직 받지 못한 것이 옛 키로 부른다.
- **대처**: 두 키가 함께 통하는 기간을 둔다(실험 E1). 새 키를 일부 서버에 먼저 넣어 보고, 옛 키의 요청이 0이 된 것을 확인한 뒤 만료시킨다(Stripe 문서의 차례). 서명 키와 클라이언트 비밀도 같다. 키 ID를 두어 둘을 함께 받는다.

### 4. 서명은 맞는데 요청의 뜻이 바뀌어 있다

- **현상**: 시험 실행으로 보낸 요청이 실제로 실행됐다. 또는 같은 이체가 두 번 처리됐다.
- **보이는 형태**: 서명 검증은 통과했다. 로그의 쿼리나 헤더가 호출자가 보낸 것과 다르다. 또는 같은 nonce의 요청이 둘이다.
- **원인**: 서명 범위에 넣지 않은 부분이 중간에서 바뀌었다(실험 E2 마지막 줄). 또는 서버가 nonce를 기억하지 않아 창 안의 재전송을 받았다(E2의 60초 줄).
- **대처**: 꼭 서명돼 있어야 하는 부분을 서버가 정하고 빠지면 거절한다. nonce를 창 동안 기억한다. 되돌릴 수 없는 요청에는 멱등 키를 함께 받는다([05-idempotency-keys](../05-idempotency-keys/2-summary.md)).

### 5. 키 하나를 여러 서비스가 함께 써서 누가 불렀는지 모른다

- **현상**: 이상한 호출이 있는데 어느 서비스가 보냈는지 알 수 없다. 키를 바꾸려니 그 키를 쓰는 곳을 다 알지 못한다.
- **보이는 형태**: 감사 로그의 호출자 칸이 모두 같은 키 ID다. 한 서비스의 폭주가 같은 키를 쓰는 다른 서비스의 한도까지 먹는다([14](../14-rate-limit-and-quota-contracts/2-summary.md) 1절).
- **원인**: 발급이 번거로워 키 하나를 돌려 썼다. 키가 가리키는 것이 호출자 하나가 아니게 됐다.
- **대처**: 서비스나 쓰임마다 키를 따로 내고 필요한 범위만 준다(Stripe 문서). 발급과 회전을 API로 열어 번거로움을 없앤다.

### 6. 훔친 access token이 다른 곳에서 쓰인다

- **현상**: 정상 클라이언트의 토큰으로 낯선 주소에서 호출이 들어온다. 토큰이 끝날 때까지 이어진다.
- **보이는 형태**: 같은 토큰(같은 `jti`나 같은 지문)의 요청이 서로 다른 주소에서 온다. 검증은 모두 통과한다.
- **원인**: 클라이언트 자격 증명으로 받은 토큰도 bearer다. 로그나 중간 장비에서 샌 토큰은 그대로 통한다(실험 E4의 "묶지 않은 토큰" 줄).
- **대처**: 토큰의 수명을 줄이고 쓰일 곳을 `aud`로 좁힌다. 값진 API면 토큰을 인증서나 DPoP 키에 묶는다(E4의 뒤 두 줄). 묶은 뒤에는 토큰만 훔쳐서는 못 쓴다. 다만 토큰과 키를 함께 훔치면 묶기도 소용없다고 RFC 9700 §4.10.1이 적는다.

## 핵심 문장

- 호출자 인증의 네 방식은 "요청에 비밀이 실리나, 증명만 실리나"와 "오래 쓰나, 짧게 쓰나"로 나뉜다.
- API 키는 bearer다. 본 사람은 키의 범위 안에서 어떤 요청이든 만든다. 그래서 헤더에만 싣고, 해시로 저장하고, 범위를 줄이고, 두 키가 함께 통하는 기간을 두어 회전한다.
- 요청 서명은 비밀을 보내지 않고 요청의 내용에 묶인 증명을 보낸다. 서명에 넣지 않은 부분과 창 안의 재전송은 서명만으로는 막지 못한다.
- 클라이언트 자격 증명은 긴 비밀을 인가 서버에만 보이고 API에는 짧은 토큰만 보낸다. 받은 토큰은 여전히 bearer다.
- mTLS는 연결에서 개인키의 소유를 증명한다. 토큰을 인증서에 묶으면 훔친 토큰만으로는 호출하지 못한다. 값은 인증서 운영과 TLS를 끝내는 자리에서 치른다.
- 인증은 "누구인가"까지다. 자격 증명이 없거나 틀리면 401, 맞지만 권한이 없으면 403으로 답하고, 권한은 범위와 정책으로 따로 본다.

## 관련 주제·근거

- 선행
  - [security/05-mac-and-hmac](../../security/05-mac-and-hmac/2-summary.md) — HMAC · 상수 시간 비교 · 서명 원문의 바이트.
  - [security/12-tokens-and-jwt](../../security/12-tokens-and-jwt/2-summary.md) — JWT의 검증 차례와 폐기.
  - [security/14-oauth2-and-oidc](../../security/14-oauth2-and-oidc/2-summary.md) — OAuth의 역할 넷과 사용자 위임 흐름.
  - [14-rate-limit-and-quota-contracts](../14-rate-limit-and-quota-contracts/2-summary.md) — 인증된 주체를 제한 키로 쓰는 법.
- 후속·연결
  - [19-api-gateway-and-bff](../19-api-gateway-and-bff/2-summary.md) — 인증을 게이트웨이로 옮기기(오프로딩).
  - [09-async-apis-and-webhooks](../09-async-apis-and-webhooks/2-summary.md) — 반대 방향의 요청 서명(웹훅)과 재전송 창.
  - [05-idempotency-keys](../05-idempotency-keys/2-summary.md) — 재전송과 정상 재시도를 한 번으로 만드는 키.
  - [03-status-codes-for-apis](../03-status-codes-for-apis/2-summary.md) — 401 · 403 · 404의 선택.
  - [network/32-mtls-and-cert-operations](../../network/32-mtls-and-cert-operations/2-summary.md) — mTLS의 핸드셰이크 · 신원 · TLS 종단 · 인증서 운영.
  - [security/09-randomness-and-key-management](../../security/09-randomness-and-key-management/2-summary.md) — CSPRNG · 시크릿 관리 · 유출 대응.
  - [security/13-jwks-and-key-rotation](../../security/13-jwks-and-key-rotation/2-summary.md) — 공개키 배포와 서명 키의 회전.
  - [security/17-refresh-token-rotation-and-revocation](../../security/17-refresh-token-rotation-and-revocation/2-summary.md) — 토큰의 해시 저장과 sender-constrained 토큰.
  - [security/15-access-control-models](../../security/15-access-control-models/2-summary.md) — 인증 뒤의 인가.
  - [security/26-security-logging-and-audit](../../security/26-security-logging-and-audit/2-summary.md) — 로그에서 자격 증명 가리기.
  - [security/08-password-storage-and-kdf](../../security/08-password-storage-and-kdf/2-summary.md) · [security/04-hash-functions-and-digests](../../security/04-hash-functions-and-digests/2-summary.md) · [security/06-public-key-and-signatures](../../security/06-public-key-and-signatures/2-summary.md) — 저장용 해시와 서명.
  - [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md) · [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md) — 중복 억제 집합과 해시 표.
- 근거 — IETF · OpenID
  - RFC 9110 "HTTP Semantics" §11.1 · §11.3 · §11.4(인증의 틀 · 401과 403) · §15.5.2 · §15.5.4 <https://www.rfc-editor.org/rfc/rfc9110#section-11>
  - RFC 6749 "The OAuth 2.0 Authorization Framework" §2.1(클라이언트 종류) · §2.3.1(클라이언트 비밀) · §4.4(클라이언트 자격 증명) <https://www.rfc-editor.org/rfc/rfc6749#section-4.4>
  - RFC 6750 "Bearer Token Usage" §2(싣는 자리 셋) · §3.1(오류 코드) · §5.3(권고 요약) <https://www.rfc-editor.org/rfc/rfc6750>
  - RFC 7523 "JWT Profile for OAuth 2.0 Client Authentication and Authorization Grants" §2.2 · §3 <https://www.rfc-editor.org/rfc/rfc7523>
  - RFC 10070 "Updates to OAuth 2.0 JSON Web Token (JWT) Client Authentication and Assertion-Based Authorization Grants"(2026-11, RFC 7523을 고침) §1 · §4 <https://www.rfc-editor.org/rfc/rfc10070>
  - RFC 6819 "OAuth 2.0 Threat Model and Security Considerations" §5.1.4.1.3(자격 증명을 평문으로 두지 않기) <https://www.rfc-editor.org/rfc/rfc6819#section-5.1.4.1.3>
  - OpenID Connect Core 1.0(errata set 2) §9 Client Authentication — 방법의 이름 · 기본값 · `private_key_jwt`의 클레임 <https://openid.net/specs/openid-connect-core-1_0.html#ClientAuthentication>
  - RFC 8705 "OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens" §2 · §2.1 · §2.2 · §3 · §3.1 <https://www.rfc-editor.org/rfc/rfc8705>
  - RFC 9449 "OAuth 2.0 Demonstrating Proof of Possession (DPoP)" §1 · §4.2 · §6.1 · §7.1 · §11.1 <https://www.rfc-editor.org/rfc/rfc9449>
  - RFC 9700 "Best Current Practice for OAuth 2.0 Security"(2025-01) §2.2.1 · §2.5 · §4.10.1 <https://www.rfc-editor.org/rfc/rfc9700>
  - RFC 9421 "HTTP Message Signatures" §1 · §2.3 · §2.5 · §4 · §7.1.2 · §7.2.1 · §7.2.2 · §7.2.8 · §7.3.3 <https://www.rfc-editor.org/rfc/rfc9421>
  - RFC 9530 "Digest Fields" §2 — `Content-Digest` <https://www.rfc-editor.org/rfc/rfc9530#section-2>
- 근거 — OWASP
  - OWASP API Security Top 10 2023, API2:2023 Broken Authentication <https://owasp.org/API-Security/editions/2023/en/0xa2-broken-authentication/>(저장소의 원문으로 읽음)
  - OWASP REST Security Cheat Sheet — "API Keys" · "Sensitive information in HTTP requests" · "HTTP Return Code" <https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html>(저장소의 원문으로 읽음)
- 근거 — 회사의 문서(2027-01-01에 받은 판)
  - AWS IAM 사용 설명서 "AWS Signature Version 4 for API requests"(5분 · 서명하는 까닭) <https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html> · "Create a signed AWS API request"(정규 요청 여섯 줄 · 서명 키의 유도) <https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-create-signed-request.html>
  - GitHub Blog "Behind GitHub's new authentication token formats"(2021-04-05) — 접두사 · `_` · 체크섬 <https://github.blog/engineering/platform-security/behind-githubs-new-authentication-token-formats/>
  - Stripe "API keys" — `pk_` · `sk_` · `rk_`, 한 번만 보여 줌, 서비스마다 키, 회전의 7일 <https://docs.stripe.com/keys>
  - Google Cloud "Manage API keys"(표준 API 키는 주체를 식별하지 않는다 · 제한 둘. 문서의 날짜 2026-12-29) <https://cloud.google.com/docs/authentication/api-keys> · "Best practices for managing API keys" <https://cloud.google.com/docs/authentication/api-keys-best-practices>
- 실험 목록
  - E1\~E3: API 키(해시 저장 · 범위 · 회전의 유예) / 가로챈 요청 하나(키만 실은 요청과 HMAC으로 서명한 요청 — 변조 · 재전송 · 창 · 서명 범위) / 개인키로 서명한 단언을 토큰으로 바꾸는 축소판 인가 서버(`jti` · `aud` 둘 · 다른 키 · 토큰 만료) — `auth31.mjs`, Node v18.19.1, Linux 7.0.0, 표준 라이브러리만, 손으로 돌리는 시계, 2회 돌려 무작위 값 말고 같은 출력(2027-01-01).
  - E4: `node:https` 서버(`requestCert`)와 `openssl` 3.0.13으로 만든 사설 CA · 클라이언트 인증서 둘, 루프백 — mTLS만으로 호출자 알아내기, 인증서에 묶은 토큰과 묶지 않은 토큰을 훔쳐 쓰기(2027-01-01).
  - 돌리지 않은 것: RFC 9421 · AWS SigV4의 구현 라이브러리, 실제 인가 서버 제품, DPoP, 적용 2절의 SQL과 4절의 `curl` 명령, Stripe · Google Cloud · GitHub의 실제 키 발급과 회전. 문서의 서술만 옮겼다.
