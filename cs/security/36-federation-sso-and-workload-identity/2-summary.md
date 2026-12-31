# security/36-federation-sso-and-workload-identity — 연합 · SSO · 워크로드 신원: SAML과 OIDC, 서비스 계정과 SPIFFE, 제로 트러스트 — 정리 (힌트)

## 해결하는 문제

[14-oauth2-and-oidc](../14-oauth2-and-oidc/2-summary.md)는 앱 하나가 인가 서버 하나와 인가 코드 흐름을 돌고 ID 토큰을 검증하는 법을 다뤘다.\
[network/32-mtls-and-cert-operations](../../network/32-mtls-and-cert-operations/2-summary.md)는 클라이언트 인증서로 상대를 확인하고, 인증서의 SAN에서 신원을 꺼내 인가에 쓰는 법을 다뤘다.\
이 글은 그 둘 사이의 빈자리를 다룬다. 신원을 확인하는 곳과 그 신원을 쓰는 곳이 **서로 다른 조직 · 다른 시스템**일 때 둘이 무엇을 미리 맞추고, 무엇을 주고받고, 받은 쪽은 무엇을 검사하는가. 사람의 로그인(SAML · OIDC)과 사람이 아닌 호출자(서비스 계정 · SPIFFE)를 같은 틀로 본다.\
뒤로는 판정 자체를 다루는 [15-access-control-models](../15-access-control-models/2-summary.md), 발급자의 키를 바꾸는 [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md), 메시가 mTLS를 대신 맺어 주는 [reliability/50-sidecar-ambassador-and-service-mesh](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md)로 이어진다.

```text
  신원을 확인하는 쪽                    신원을 쓰는 쪽
  (IdP · 발급자 · 신뢰 도메인)          (SP · RP · 자원)
        │  ① 미리 맞춘다: 서로의 이름 · 서명 키 · 주소
        │  ② 서명한 주장을 보낸다: "이 주체는 누구다 · 누구에게 주는 것이다 · 언제까지다"
        └────────────────────────────────>  ③ 서명 · 발급자 · 대상 · 기한을 검사하고 자기 세션 · 판정을 만든다
```

- *연합(federation)*: NIST SP 800-63C-4의 정의로, 신원과 인증 정보를 여러 시스템에 걸쳐 전달하게 해 주는 절차다. 비밀번호를 확인한 시스템과 그 결과를 믿고 들여보내는 시스템이 다르다.
- *IdP(identity provider)*: 주체를 인증하고 그 결과를 서명해 내주는 쪽. *SP(service provider)* · *RP(relying party)*: 그 주장을 받아 믿는 쪽. SAML은 SP, OIDC는 RP라고 부른다.
- *SSO(single sign-on)*: IdP에 한 번 로그인한 세션으로 여러 SP에 다시 인증 없이 들어가는 것.
  - 흔한 오해: SSO면 로그아웃도 한 번에 된다 → 아니다. SP마다 자기 세션을 따로 만든다(4절).
- *워크로드(workload)*: 사람이 아닌 호출자. 서비스 프로세스 · 배치 · CI 작업 등이다. *워크로드 신원*은 그 호출자가 "나는 누구다"를 증명하는 수단이다.

쉬운 예: 다른 학교의 도서관에 들어갈 때.\
도서관은 내 얼굴을 모른다. 내 학교가 낸 학생증을 보고 들여보낸다. 도서관이 확인하는 것은 넷이다. 학생증을 낸 학교가 협약을 맺은 곳인가, 위조가 아닌가, 이 도서관에서 쓰라고 낸 것인가, 기한이 남았는가.\
도서관이 학교 이름만 보고 "도장이 찍힌 종이면 된다"로 받으면, 도장 찍힌 종이 옆에 다른 이름을 적어 넣은 사람도 들어온다.

똑같은 구조다. 실무 예:

- 회사가 SaaS 열 개를 쓴다. 직원이 퇴사하면 열 곳의 계정을 하나씩 지워야 하고, 하나라도 빠지면 그 계정은 계속 산다. 회사 IdP 하나에 연합해 두면 IdP의 계정 하나를 막는 것으로 새 로그인이 전부 막힌다.
- 배포 파이프라인이 클라우드에 접근하려고 2년 전에 만든 키를 저장소 비밀값에 넣어 두었다. 누가 복사해 갔는지 알 수 없고 기한도 없다. 파이프라인이 "나는 이 저장소의 이 작업이다"라는 서명된 토큰을 내고 클라우드가 그것을 믿게 하면 넣어 둘 키가 없어진다.

## 동작·원리

### 1. 연합 — 신원을 확인한 곳과 쓰는 곳이 다르다

연합은 세 걸음이다. 프로토콜이 달라도 걸음은 같다.

| 걸음 | SAML 2.0 | OIDC | SPIFFE |
|---|---|---|---|
| ① 미리 맞추기 | 메타데이터 XML(entityID · 서명 인증서 · 주소) | discovery 문서 + JWKS(13번) | 신뢰 도메인 이름 + 번들 |
| ② 주장 | 어서션(XML, XML 서명) | ID 토큰(JWT, JWS) | SVID(X.509 인증서 또는 JWT) |
| ③ 검사 | 서명 · Issuer · Audience · Recipient · 기한 · InResponseTo | 서명 · `iss` · `aud` · `exp` · `nonce`(14번) | 서명 · 신뢰 도메인 · `aud` · `exp` |

- *어서션(assertion)*: 발급자가 주체에 관해 서명해 내놓은 주장 묶음. 누구인지, 어떻게 인증했는지, 어떤 속성을 가졌는지를 담는다.
- 미리 맞추는 것이 **신뢰의 범위**를 정한다. 받는 쪽은 "서명이 맞는가"만이 아니라 "이 서명 키가 이 발급자의 것이라고 내가 미리 등록했는가"를 본다. 키를 메시지 안에서 꺼내 그것으로 검증하면 누가 서명했든 통과한다.
- 받는 쪽은 자기 세션을 만든다. 어서션이나 ID 토큰은 로그인 순간에 한 번 쓰이고, 그 뒤의 요청은 SP가 만든 세션 쿠키([11-sessions-and-cookie-security](../11-sessions-and-cookie-security/2-summary.md))로 간다.
- 주체를 가리키는 값은 발급자 안에서만 뜻이 있다. 14번이 `(iss, sub)` 쌍을 키로 쓰라고 한 까닭이 이것이고, SAML에서는 `(Issuer, NameID)` 쌍이다. 이메일만 키로 쓰면 다른 IdP가 같은 이메일을 적어 보낸 주장이 같은 계정으로 이어진다.
- 연합은 값을 치른다. 맞바꿈:

| 고르는 것 | 얻는 것 | 치르는 것 |
|---|---|---|
| 앱마다 계정과 비밀번호 | 다른 시스템에 기대지 않는다 | 계정 정리가 앱 수만큼 늘고, 비밀번호가 앱 수만큼 흩어진다 |
| IdP 하나에 연합 | 인증(MFA 포함)과 계정 정리가 한 곳에 모인다 | IdP가 멈추면 전부 못 들어가고, IdP의 서명 키가 새면 전부가 열린다 |

### 2. SAML — 서명된 XML 어서션을 브라우저로 나른다

SAML 2.0은 2005년 3월에 OASIS 표준이 됐다. 웹 브라우저 SSO 프로파일(Profiles §4.1)에서 SP가 시작하는 흐름은 이렇다.

```text
  브라우저                      SP (https://app.example)                 IdP (https://idp.example)
     │ ① GET /reports ──────────>  세션 없음
     │ <── 302 IdP 로 ───────────  <AuthnRequest ID="_req1"> 를 만들어 싣는다 (HTTP Redirect 바인딩)
     │ ② ──────────────────────────────────────────────────────────────>  로그인(이미 세션이 있으면 생략)
     │ <── 200 자동 제출되는 form ────────────────────────────────────────  <Response> 안에 서명된 <Assertion>
     │ ③ POST /saml/acs  SAMLResponse=<base64> ──>  서명 · 대상 · 기한 · InResponseTo 검사
     │ <── 302 /reports + 세션 쿠키 ──  SP 자기 세션을 만든다
```

- *바인딩(binding)*: SAML 메시지를 실어 나르는 방법. HTTP Redirect 바인딩은 메시지를 DEFLATE로 압축해 URL의 `SAMLRequest` 인자에 싣고, HTTP POST 바인딩은 base64로 form의 칸에 싣는다(Bindings §3.4 · §3.5). 프로파일은 응답에 HTTP Redirect 바인딩을 쓰면 안 된다고 적는다(MUST NOT, §4.1.2). 응답이 대개 브라우저가 받는 URL 길이를 넘기 때문이다. 그래서 응답은 POST(또는 Artifact)로 온다.
- *ACS(assertion consumer service)*: SP가 응답을 받는 주소.
- OIDC의 인가 코드 흐름과 다른 점: 응답이 **브라우저를 지나** SP에 닿는다. 14번의 코드는 브라우저를 지나도 그 뒤에 서버끼리의 교환이 한 번 더 있지만, POST 바인딩의 어서션은 그것 자체가 로그인 증서다. 그래서 프로파일은 POST 바인딩이면 어서션에 서명해야 한다(MUST)고 적는다(§4.1.4.5). 2012년의 승인된 정오표(Errata 05, E26)는 이 문장을 어서션마다 서명으로 보호해야 하고 어서션에 걸든 그것을 담은 `<Response>`에 걸든 된다고 고쳐 적었다.
- 어서션의 뼈대(실험이 만든 것을 줄여 적었다 — 서명의 안쪽은 `…`로 줄이고 `ds:` 접두어를 붙였으며 속성의 차례를 읽기 쉽게 바꿨다):

```xml
<saml:Assertion ID="_a1" Version="2.0" IssueInstant="2027-01-01T00:00:00Z">
  <saml:Issuer>https://idp.example</saml:Issuer>
  <ds:Signature>…<ds:Reference URI="#_a1">…</ds:Reference>…</ds:Signature>
  <saml:Subject>
    <saml:NameID>mallory@corp.example</saml:NameID>
    <saml:SubjectConfirmation Method="urn:oasis:names:tc:SAML:2.0:cm:bearer">
      <saml:SubjectConfirmationData Recipient="https://app.example/saml/acs"
          InResponseTo="_req1" NotOnOrAfter="2027-01-01T00:05:00Z"/>
    </saml:SubjectConfirmation>
  </saml:Subject>
  <saml:Conditions><saml:AudienceRestriction>
    <saml:Audience>https://app.example/saml/metadata</saml:Audience>
  </saml:AudienceRestriction></saml:Conditions>
  <saml:AuthnStatement AuthnInstant="2027-01-01T00:00:00Z" SessionIndex="_s1"/>
</saml:Assertion>
```

- SP가 해야 하는 검사(Profiles §4.1.4.3 · §4.1.4.5 — 전부 MUST):
  - 어서션이나 응답에 있는 서명을 검증한다.
  - `Recipient`가 응답이 실제로 도착한 자기 ACS 주소와 같은지 본다.
  - `NotOnOrAfter`가 지나지 않았는지 본다(두 쪽 시계의 차이는 감안한다).
  - `InResponseTo`가 자기가 보낸 `AuthnRequest`의 ID와 같은지 본다.
  - POST 바인딩이면 쓴 어서션 ID를 기한 동안 기억해 같은 어서션을 두 번 받지 않는다.
- `Audience`도 조건이다. IdP는 베어러 어서션에 SP의 식별자를 `<Audience>`로 넣어야 하고(§4.1.4.2), SP는 자기가 대상이 아닌 어서션을 받지 않는다. 14번의 `aud` 검사와 같은 일이다.
- *IdP가 시작하는 SSO*: 사용자가 IdP의 포털에서 앱 아이콘을 누르면 IdP가 요청 없이 응답을 보낸다. 프로파일은 이것을 요청받지 않은 응답(unsolicited response)이라 부르고, 이때는 `InResponseTo`가 없어야 한다고 적는다(§4.1.5). SP가 "내가 시작한 흐름인가"를 확인할 수단이 하나 없어지는 것이다. 정오표는 이 방식이 CSRF 취약점으로 이어질 수 있다고 적고, SP가 이런 응답을 받지 않게 끄는 수단을 갖추라고 한다(SHOULD). 14번의 `state`가 없는 콜백과 같은 자리다(해석).
- 약한 곳은 **서명 형식**이다. XML 서명은 문서의 일부에만 걸 수 있고, 서명이 어느 요소를 덮는지는 서명 안의 `Reference URI="#_a1"`가 ID로 가리킨다(Core §5.4.2). "서명이 유효하다"와 "내가 읽은 요소가 서명된 그 요소다"는 다른 사실이다.
  - Somorovsky 등(USENIX Security 2012)은 SAML 프레임워크 14개 가운데 11개에서 이 틈을 쓰는 서명 포장(XML signature wrapping) 취약점을 찾았다. 논문은 원인을 둘로 든다. 서명과 서명된 내용의 위치가 바뀔 수 있다는 것, 그리고 서명을 검증하는 부분과 주장을 읽는 부분이 문서를 따로 보고 참 · 거짓만 주고받는다는 것.
  - 2025년의 ruby-saml 취약점(CVE-2025-25291 · 25292)도 같은 틈이다. GitHub Security Lab의 글은 서명 검증 경로에서 XML 파서 둘(REXML · Nokogiri)이 같은 문서를 다르게 읽어, 유효한 서명 하나를 가진 공격자가 아무 사용자로나 로그인할 수 있었다고 적는다. 1.18.0에서 고쳤다.
  - SAML 응답은 XML이므로 파서 공격도 그대로 온다. DTD와 외부 엔티티는 [23-deserialization-and-parser-attacks](../23-deserialization-and-parser-attacks/2-summary.md)가 다룬다.

### 실험: 같은 SAML 응답을 두 가지 SP에 넣는다

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin, 2027-01-01 — JDK의 `javax.xml.crypto.dsig`로 어서션에 RSA-SHA256 서명을 걸고, 받는 쪽을 둘로 짰다. "느슨한 SP"는 문서에서 처음 만난 서명이 유효하면 처음 만난 어서션의 이름을 읽는다. "엄격한 SP"는 서명이 가리킨 요소만 읽고 위의 검사를 다 한다. 모형이고 실제 IdP · SAML 라이브러리가 아니다)

```text
--- (0) IdP 가 낸 응답: 크기 1966B, base64 로 실으면 2624자
--- (1) 같은 응답들을 두 SP 에 넣는다 (요청 ID=_req1, 지금=2027-01-01T00:00:00Z)
정상 응답(mallory 본인)                   느슨한 SP: 로그인: mallory@corp.example                 엄격한 SP: 로그인: mallory@corp.example
서명 포장: 위조 Assertion 을 앞에 끼움         느슨한 SP: 로그인: admin@corp.example                   엄격한 SP: 거절(Assertion 이 하나가 아님)
서명 제거: Signature 를 떼고 이름을 바꿈        느슨한 SP: 로그인: admin@corp.example                   엄격한 SP: 거절(서명 없음)
서명된 뒤 이름만 고침(서명은 그대로)               느슨한 SP: 거절(서명 불일치)                                엄격한 SP: 거절(서명 불일치)
다른 SP 용 응답을 여기로 보냄                  느슨한 SP: 로그인: mallory@corp.example                 엄격한 SP: 거절(Recipient 가 내 ACS 가 아님)
기한(NotOnOrAfter)이 지난 응답             느슨한 SP: 로그인: mallory@corp.example                 엄격한 SP: 거절(NotOnOrAfter 지남)
다른 요청에 대한 응답(InResponseTo=_req9)    느슨한 SP: 로그인: mallory@corp.example                 엄격한 SP: 거절(InResponseTo 가 내 요청이 아님)
같은 응답을 한 번 더 보냄                     느슨한 SP: 로그인: mallory@corp.example                 엄격한 SP: 거절(이미 쓴 Assertion ID)
```

- 관찰 1: 둘째 줄이 서명 포장이다. 공격자는 자기 계정으로 받은 정상 응답에서 서명된 어서션을 **그대로 둔 채** 그 앞에 서명 없는 어서션(`admin`)을 끼웠다. 서명은 여전히 원래 어서션을 가리키므로 유효하다. 느슨한 SP는 유효하다는 답만 듣고 다른 어서션을 읽었다.
- 관찰 2: 넷째 줄처럼 서명된 요소를 직접 고치면 느슨한 SP도 거절한다. 그래서 "서명 검증을 한다"는 시험만으로는 둘째 · 셋째 줄이 드러나지 않는다.
- 관찰 3: 셋째 줄은 "서명이 **있으면** 검증한다"의 결과다. 서명이 없는 것을 실패로 다루지 않으면 서명을 떼는 것만으로 통과한다.
- 관찰 4: 다섯째 ~ 여덟째 줄의 응답은 전부 IdP가 정상으로 서명한 것이다. 서명만 보는 SP는 다른 SP에 준 것 · 기한이 지난 것 · 다른 요청의 것 · 이미 쓴 것을 가리지 못한다.
- 한계: 엄격한 SP가 시험받은 것은 이 여덟 입력뿐이다. 어서션이 하나인 응답만 받는 것도 실험의 선택이다. 프로파일은 어서션이 여럿인 응답을 허용한다(§4.1.4.2). 서명 포장에는 변형이 많다(논문). 직접 짜지 말고 검증된 라이브러리를 쓰고 판을 올린다.

### 3. SAML과 OIDC — 같은 일을 하는 두 규약

두 규약은 "IdP가 서명한 주장을 RP가 검사한다"는 같은 일을 다른 형식으로 한다.

| 견줄 것 | SAML 2.0 | OIDC |
|---|---|---|
| 주장의 형식 | XML 어서션 + XML 서명 | JSON(JWT) + JWS |
| RP에 닿는 길 | 브라우저가 form으로 POST(어서션이 브라우저를 지난다) | 브라우저는 코드만 나르고 토큰은 서버끼리 받는다(14번) |
| 미리 맞추기 | 메타데이터 XML을 서로 주고받는다 | discovery 주소 하나 + 클라이언트 등록 |
| 키 바꾸기 | 메타데이터의 `KeyDescriptor`를 새로 받는다 | JWKS를 다시 받는다(13번) |
| 요청과 응답의 묶기 | `InResponseTo`(IdP가 시작하면 없다) | `state` · `nonce` · PKCE |
| API 호출용 토큰 | 없다(로그인까지) | access token이 함께 온다 |

- 서명이 덮는 범위가 다르다. JWS는 토큰 전체를 한 덩어리로 서명한다. XML 서명은 문서 안의 한 요소를 ID로 가리켜 서명한다. 2절의 서명 포장은 뒤의 방식에서만 생긴다. JWT의 위험은 다른 곳에 있다([12-tokens-and-jwt](../12-tokens-and-jwt/2-summary.md)의 `alg` 혼동).
- 둘 다 RP가 주체를 다른 RP와 이어 보지 못하게 하는 식별자를 둔다. SP 800-63C-4는 쌍별 가명 식별자(pairwise pseudonymous identifier)를 쓸 때 IdP가 RP마다(또는 정해 둔 RP 묶음마다) 다른 식별자를 만들어야 한다고 적는다. SAML의 persistent NameID(Core §8.3.7 — IdP와 SP의 쌍에만 통하는 불투명한 값)와 OIDC의 pairwise `sub`(OIDC Core §8)가 그것이다.

### 4. SSO 세션과 로그아웃 — 한 번 들어온 뒤가 더 길다

```text
  IdP 세션 (8시간)   ████████████████████
  SP-A 세션 (30일)     ██████████████████████████████████████████ …
  SP-B 세션 (1시간)      ████
                        ↑ 로그인                  ↑ 이 시점에 IdP 에서 계정을 막아도
                                                   SP-A 의 세션은 SP-A 가 끝내기 전까지 산다
```

- 세션은 하나가 아니다. IdP의 세션 하나와 SP마다의 세션이 있어, 위의 그림처럼 SP가 둘이면 셋이다. 어서션과 ID 토큰은 로그인 순간의 사실이고, 그 뒤 SP의 세션이 얼마나 사는지는 SP가 정한다.
- IdP가 SP 세션의 끝을 알려 줄 수는 있다. SAML의 `AuthnStatement`에 `SessionNotOnOrAfter`가 있으면 SP는 그 시각에 세션을 버려야 한다(SHOULD, Profiles §4.1.4.3).
- 한꺼번에 끝내는 규약이 따로 있다. SAML의 Single Logout 프로파일(§4.4)과 OIDC Back-Channel Logout 1.0이다. 뒤의 것은 OP가 RP의 주소로 로그아웃 토큰(JWT)을 직접 보낸다. 토큰에는 `events` 클레임이 있고 `sub`나 `sid` 가운데 하나 이상이 있어야 하며, ID 토큰으로 오인되지 않게 `nonce`는 금지다.
  - 같은 명세가 적는 맞바꿈: 서버끼리 보내므로 사용자의 브라우저가 열려 있지 않아도 닿지만, 브라우저의 쿠키나 로컬 저장소를 쓸 수 없으므로 RP는 토큰의 `sub`나 `sid`로 자기 세션을 찾아 끝내는 수단을 직접 만들어야 한다.
- 로그아웃 규약이 없는 SP가 많다(해석). 그래서 계정을 막는 일과 세션을 끝내는 일을 나눠 본다. 민감한 SP는 세션을 짧게 두고 다시 IdP를 거치게 한다. 토큰 쪽의 폐기는 [17-refresh-token-rotation-and-revocation](../17-refresh-token-rotation-and-revocation/2-summary.md).

### 5. 워크로드 신원 — 사람이 아닌 호출자는 무엇으로 자기를 증명하나

사람은 비밀번호를 외우고 휴대폰을 들고 있다. 프로세스는 그렇지 못하다. 그래서 오래 쓴 방법이 "키를 파일이나 환경 변수에 넣어 준다"다.

| 방법 | 누가 만드나 | 기한 | 대상 | 새면 |
|---|---|---|---|---|
| 고정 API 키 · 서비스 계정 키 파일 | 사람이 만들어 넣어 준다 | 없거나 길다 | 키에 적혀 있지 않다(그 키를 받는 곳이면 어디서든 통한다) | 바꿀 때까지 계속 쓰인다 |
| 플랫폼이 넣어 주는 짧은 토큰 | 플랫폼이 실행 중에 넣고 바꿔 준다 | 짧다(시간 단위) | `aud`로 정한다 | 기한까지만, 그 대상에만 |
| X.509 인증서 + 개인키(mTLS) | 플랫폼이 발급하고 바꿔 준다 | 짧다 | 연결마다 개인키로 증명한다 | 인증서만으로는 못 쓴다(개인키가 필요하다) |

- *서비스 계정(service account)*: 쿠버네티스 문서의 정의로, 클러스터 안에서 구별되는 신원을 주는 사람이 아닌 계정이다.
- 쿠버네티스가 파드에 넣어 주는 토큰이 둘째 줄의 예다. kubelet이 TokenRequest API로 토큰을 받아 파일로 넣는다. 수명은 기본 1시간이고 파드가 지워지면 끝난다. kubelet은 토큰이 수명의 80%를 넘기거나 24시간을 넘기면 새로 받는다. 문서는 이 방식이 **기한이 없던** 옛 Secret 방식을 대신했다고 적는다.
  - 토큰은 JWT다. 문서의 예에서 `sub`는 `system:serviceaccount:my-namespace:my-serviceaccount`이고 `aud` · `exp` · `iss`와, 어느 파드에 준 것인지(`kubernetes.io` 아래의 `pod`)가 들어 있다.
  - 파드가 지워지면 끝난다는 것은 API 서버에 물을 때의 이야기다. 문서는 공개키로 JWT만 검증하는 쪽은 파드가 없어진 것을 모르고 `exp`까지 유효하게 본다고 적으며, 그것까지 확인하려면 TokenReview API를 쓰라고 한다.
  - 파드에 저절로 붙는 API 서버용 토큰은 예외가 있다. API 서버의 `--service-account-extend-token-expiration`(기본 켜짐)이 옛 방식에서 옮겨 오는 동안의 실패를 막으려고 이 토큰의 기한을 1년까지 늘린다. 다른 서비스에 낼 토큰은 `audience`를 적어 따로 받는다(적용 3).
  - 문서가 적는 책임: "The application is responsible for reloading the token when it rotates." 파일은 바뀌지만 프로세스가 처음 읽은 값을 들고 있으면 바뀐 것을 모른다.
- **다른 플랫폼의 자원**에 갈 때가 연합이다. 워크로드가 자기 플랫폼이 서명한 토큰을 내면 상대 플랫폼이 그 발급자를 미리 등록해 두었다가 자기 쪽의 짧은 자격 증명으로 바꿔 준다.

```text
  CI 작업 · 파드                 상대 클라우드의 토큰 서비스(STS)                    자원
     │ ① 내 플랫폼이 서명한 JWT (iss=내 플랫폼, sub=이 작업, aud=상대)
     │ ───────────────────────────>  발급자의 JWKS 로 서명 검증
     │                               등록해 둔 조건과 대조: iss · aud · sub(· 그 밖의 클레임)
     │ <── ② 짧은 자격 증명 ────────
     │ ③ ─────────────────────────────────────────────────────────────────────>  API 호출
```

- 이 교환의 표준 부품: RFC 7523은 JWT를 OAuth의 인가 그랜트나 클라이언트 인증으로 내는 법을 정하고, 그 JWT에 `iss` · `sub` · `aud` · `exp`가 있어야 한다고 적는다. RFC 8693은 토큰을 다른 토큰으로 바꾸는 요청을 정한다. 위임과 `act` 클레임은 [ai-engineering/32-agent-sandboxing-permissions-and-identity](../../ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md)의 4절이 다룬다.
- 구현의 예: Google Cloud의 Workload Identity Federation 문서는 이 기능이 서비스 계정 키 대신 연합 신원을 쓰게 하며 OAuth 2.0 토큰 교환 명세를 따른다고 적는다. AWS의 `AssumeRoleWithWebIdentity`는 임시 자격 증명을 돌려주고 기본 수명이 1시간이다(15분까지 줄일 수 있다).
- 서명이 맞는 것으로는 모자란다. 공용 발급자(여러 조직이 함께 쓰는 CI의 OIDC 발급자)의 토큰은 **남의 저장소의 것도** 서명이 맞다. 그래서 받는 쪽은 `sub` 같은 클레임에 조건을 건다. Google 문서는 누구나 쓸 수 있는 IdP를 쓴다면 속성 조건으로 고른 신원만 받게 좁힐 수 있다고 적는다. 클레임마다 무엇을 닫는지와 `sub` 문자열 대조의 함정은 [foundations/security/oidc.md](../../foundations/security/oidc.md)의 4 ~ 5절이 다룬다.

### 6. SPIFFE — 이름 · 증서 · 받아 가는 길

5절의 방법들은 플랫폼마다 이름의 꼴과 받는 법이 다르다. SPIFFE는 그것을 셋으로 표준화한다(SPIFFE 명세 §1).

```text
  ① SPIFFE ID      spiffe://prod.example/billing/api
                   └ 신뢰 도메인 ┘└── 경로(뜻은 운영자가 정한다) ──┘
  ② SVID           그 ID 를 담고 신뢰 도메인의 키로 서명된 문서 — X.509 인증서 또는 JWT
  ③ Workload API   워크로드가 자기 SVID 와 번들을 받아 가는 로컬 API(보통 유닉스 소켓)
```

- *신뢰 도메인(trust domain)*: 한 시스템의 신뢰 뿌리에 해당한다. 이름은 스스로 정하고 등록 기관이 없다. 그래서 겹치지 않게 가진 도메인 이름을 붙여 짓기를 권한다(SPIFFE-ID §2.1).
- *SVID(SPIFFE verifiable identity document)*: SPIFFE ID를 담은 검증 가능한 문서. X.509-SVID는 SAN의 URI 한 칸에 ID를 넣는다(꼴과 검증은 network/32의 2절). JWT-SVID는 `sub`에 ID를 넣고, `aud`와 `exp`가 없으면 검증자가 거절해야 한다(MUST, JWT-SVID §3).
- *번들(bundle)*: 한 신뢰 도메인의 서명 키 모음. 그 도메인의 SVID를 검증할 때 쓴다.
- Workload API의 특이한 점은 **워크로드가 비밀을 내지 않는다**는 것이다. 명세는 이 API가 워크로드의 인증 핸드셰이크나 인증 토큰을 일부러 두지 않으며, 구현이 유닉스 소켓을 부른 프로세스의 속성을 운영체제에서 얻는 식으로 부른 쪽을 확인할 수 있다고 적는다. 5절 표의 첫 줄에서 "사람이 넣어 주는 첫 비밀"이 없어지는 자리다.
  - *증명(attestation)*: 구현 SPIRE의 용어로, 에이전트가 노드의 신원을 서버에 증명하는 것(노드 증명)과, 에이전트가 소켓을 부른 프로세스의 속성을 운영체제에 물어 등록 항목의 셀렉터와 대조하는 것(워크로드 증명)이다(SPIRE Concepts).
- 두 SVID의 맞바꿈: X.509-SVID는 mTLS에 쓰고 개인키가 있어야 쓸 수 있다. JWT-SVID는 TLS가 중간에서 끝나는 구간(L7)을 넘길 수 있지만 베어러 토큰이라 가로챈 쪽이 다시 낼 수 있다. JWT-SVID 명세는 이 위험을 이해하는 것이 매우 중요하다고 적고 `exp`를 짧게 두기를 권한다(§7.1).
- 신뢰 도메인 사이의 연합은 **번들을 주고받는 것**이다(SPIFFE Federation). 번들 주소는 OIDC의 `jwks_uri`와 닮았다고 명세가 적는다. 규칙 하나가 중요하다. 다른 도메인의 번들을 하나로 합치면 안 된다(MUST NOT). 합치면 검증자의 눈에 한 도메인이 다른 도메인의 신원을 위조할 수 있게 된다.
- 표준의 상태(2026-12-31 확인): SPIFFE 명세는 SVID의 문서 유형으로 X.509 · JWT에 더해 WIT(workload identity token)를 든다. IETF WIMSE 작업반의 문서들(`draft-ietf-wimse-arch-09` 등)은 인터넷 초안이고 RFC가 아니다(IETF Datatracker).

### 실험: SPIRE로 워크로드에 신원을 준다

(실험, 같은 PC · SPIRE 1.17.0(2026-12-21 릴리스) 서버 하나 · 에이전트 하나, 2027-01-01 — 신뢰 도메인 `prod.example`, 에이전트는 조인 토큰으로 노드 증명, 워크로드 증명은 `unix` 플러그인의 `unix:path` 셀렉터(`discover_workload_path = true`로 켜야 쓸 수 있다 — 기본은 꺼짐). 같은 바이너리를 `billing-api` · `report-batch` · `unknown-tool` 세 경로에 복사해 놓고 앞의 둘만 등록했다. 셋 다 같은 사용자로 돌렸고 아무 비밀도 넘기지 않았다. 시각은 UTC)

```text
$ wl/billing-api api fetch x509
SPIFFE ID:		spiffe://prod.example/billing/api
SVID Valid Until:	2026-12-31 17:34:03 +0000 UTC
$ openssl x509 -in svid.0.pem -noout -ext subjectAltName,keyUsage,basicConstraints
X509v3 Key Usage: critical
    Digital Signature, Key Encipherment, Key Agreement
X509v3 Basic Constraints: critical
    CA:FALSE
X509v3 Subject Alternative Name: 
    URI:spiffe://prod.example/billing/api
$ wl/report-batch api fetch x509
SPIFFE ID:		spiffe://prod.example/report/batch
$ wl/unknown-tool api fetch x509
rpc error: code = PermissionDenied desc = no identity issued
$ wl/billing-api api fetch jwt -audience spiffe://prod.example/ledger     (받은 토큰을 풀어 본 것)
header : {"alg": "ES384", "kid": "ATHas1Thts9X35dgFCcZEkH7isVWnjsN", "typ": "JWT"}
payload: {"aud": ["spiffe://prod.example/ledger"], "exp": 1798735157, "iat": 1798734857, "sub": "spiffe://prod.example/billing/api"}
$ api validate jwt -audience spiffe://prod.example/ledger
SVID is valid.
$ api validate jwt -audience spiffe://prod.example/report
SVID is not valid: expected audience in ["spiffe://prod.example/report"] (audience=["spiffe://prod.example/ledger"])
$ TTL 60초로 등록한 short-job 이 15초마다 fetch x509 (0 · 30 · 60초의 줄)
t=0s   serial=…97499A8F  notAfter=Dec 31 16:35:29 2026 GMT
t=30s  serial=…2720257E  notAfter=Dec 31 16:35:55 2026 GMT
t=60s  serial=…85E3F741  notAfter=Dec 31 16:36:25 2026 GMT
```

- 관찰 1: 같은 소켓에 같은 명령을 보냈는데 부른 프로세스의 **실행 파일 경로**에 따라 다른 신원이 나왔고, 등록되지 않은 경로에는 `no identity issued`가 돌아왔다. 워크로드는 토큰도 비밀번호도 내지 않았다.
- 관찰 2: X.509-SVID는 SAN에 URI 하나, `CA:FALSE`, `Digital Signature`다. network/32가 명세에서 인용한 꼴 그대로다. 수명은 등록한 1시간이다(위에서 줄인 `Valid After`는 16:33:53이었다).
- 관찰 3: JWT-SVID의 수명은 300초(`exp - iat`)이고 클레임은 `sub` · `aud` · `exp` · `iat` 넷뿐이다. 같은 토큰이 `ledger`를 대상으로는 유효하고 `report`를 대상으로는 유효하지 않다.
- 관찰 4: 수명 60초의 인증서가 30초쯤마다 새 일련번호로 바뀌었다. SPIRE 에이전트 문서가 적는 기본 교체 시점(수명의 절반)과 맞는다. 워크로드가 한 일은 다시 받아 가는 것뿐이다. 짧은 수명이 운영 부담이 되지 않는 까닭이 이 자동 교체다.
- 한계: `unix:path`는 같은 노드에서 그 경로의 파일을 실행할 수 있는 쪽이면 같은 신원을 받는다. 셀렉터가 얼마나 좁은지가 신원의 세기다. 이 실험은 에이전트를 `insecure_bootstrap`으로 띄웠다. 에이전트가 서버를 확인하지 않고 붙는 설정이라, SPIRE 에이전트 문서는 안전한 설정이 아니며 시험과 개발에 쓸모가 있어 둔다고 적는다.

### 실험: 신뢰 도메인마다의 번들과 대상

(실험, 같은 PC · JDK 21.0.5, 2027-01-01 — ES256으로 서명한 JWT 꼴의 토큰을 직접 만들었다. 발급자는 `prod.example`과 연합한 `partner.example` 둘이다. 검증자 `ledger`를 둘로 짰다. 하나는 `sub`의 신뢰 도메인으로 번들을 고르고, 하나는 두 번들을 합쳐 `kid`로만 키를 찾는다. 모형이고 SPIRE가 아니다)

```text
--- (1) 번들을 도메인마다 두는 검증자와 하나로 합친 검증자 (검증자 = ledger)
prod 가 낸 prod 의 이름              도메인마다: 통과(prod.example/billing/api)        합친 번들: 통과(prod.example/billing/api)
partner 가 낸 partner 의 이름        도메인마다: 통과(partner.example/sync)            합친 번들: 통과(partner.example/sync)
partner 가 낸 prod 의 이름(위조)       도메인마다: 거절(prod.example 의 번들에 그 키가 없음)      합친 번들: 통과(prod.example/billing/api)
--- (2) 대상(aud)과 기한
report 가 받은 토큰(aud=report)을 ledger 에 다시 냄         : 거절(aud 에 내가 없음)
report 가 받은 토큰(aud=report,ledger)을 ledger 에 다시 냄  : 통과(prod.example/billing/api)
기한이 1초 지난 토큰                                     : 거절(기한 지남)
```

- 관찰 1: 셋째 줄이 번들을 합치면 안 되는 까닭이다. 연합은 "partner가 **partner의 이름**을 말하는 것을 믿는다"이지 "partner의 키를 믿는다"가 아니다. 합친 번들은 partner의 키로 서명한 prod의 이름을 받았다.
- 관찰 2: 그래서 검증의 차례가 정해진다. 이름에서 신뢰 도메인을 꺼내고, 그 도메인의 번들을 고르고, 그 안에서만 키를 찾는다. Workload API 명세가 JWT-SVID 검증에 요구하는 것(MUST)이 이 차례다.
- 관찰 3: 대상이 둘인 토큰은 받은 쪽이 다른 대상에게 다시 낼 수 있었다. JWT-SVID §7.2가 든 예 그대로이고, 명세는 대상을 하나로 두기를 강하게 권한다.

### 7. 제로 트러스트 — 네트워크 위치를 근거로 삼지 않는다

```text
  경계 모형                                  제로 트러스트
  ┌──────────── 사내망 ────────────┐         요청 ─> [PEP] ─> 자원      요청마다:
  │  방화벽 안이면 서로 믿는다       │                  │                 누구인가(사람 · 워크로드의 신원)
  │  web ─ billing ─ ledger ─ db   │               [PDP]                 기기 · 워크로드의 상태는 어떤가
  └────────────────────────────────┘          정책 + 신원 + 상태           이 자원에 이 일을 해도 되나
   한 곳이 뚫리면 안쪽 전부에 닿는다            한 곳이 뚫려도 그 신원에 허용된 것까지만
```

- *제로 트러스트(zero trust)*: NIST SP 800-207(2020-08)의 정의로, 방어를 고정된 네트워크 경계에서 사용자 · 자산 · 자원으로 옮기는 보안 패러다임의 묶음이다. 같은 문서는 물리적 위치나 네트워크 위치, 자산의 소유만을 근거로 한 암묵적 신뢰를 주지 않는다고 적는다.
  - 흔한 오해: 경계 방어를 없애는 것이 곧 제로 트러스트다 → 문서는 경계를 없애는 것을 앞세우는 정의가 많지만 그 정의들도 마이크로 세그멘테이션처럼 경계에 기대어 자신을 설명한다고 적고, 무엇을 빼느냐가 아니라 지킬 원칙으로 정의한다. 그 원칙들은 이상적인 목표이고 전부를 순수한 꼴로 구현하지 못할 수 있다고도 적는다.
- *PDP(policy decision point)*: 요청을 허용할지 정하는 곳. 문서는 이를 정책 엔진(PE — 판정을 내리고 기록한다)과 정책 관리자(PA — 판정대로 연결을 열고 닫게 한다)로 나눈다. *PEP(policy enforcement point)*: 주체와 자원 사이의 연결을 열고 지켜보고 끊는 곳.
- *암묵적 신뢰 구역(implicit trust zone)*: PEP를 지난 뒤, 더는 검사받지 않는 구간. 문서는 공항의 보안 검색대를 예로 든다. 검색대를 지난 탑승 구역이 이 구역이다. 문서의 결론은 이 구역을 가능한 한 작게 두라는 것, 곧 PDP · PEP를 자원 가까이로 옮기라는 것이다.
- 일곱 원칙 가운데 이 글과 닿는 것(SP 800-207 §2.1):
  - 원칙 2: 네트워크 위치와 무관하게 통신을 지킨다. 사내망에서 온 요청도 다른 망에서 온 요청과 같은 요건을 채워야 한다.
  - 원칙 3: 자원 하나하나에 세션 단위로 접근을 준다. 한 자원의 인증 · 인가가 다른 자원의 접근을 자동으로 주지 않는다.
  - 원칙 4: 접근은 동적 정책으로 정한다. 정책의 입력은 클라이언트의 신원(사용자 계정이나 **서비스의 신원**)과 요청한 자산의 상태 등이다.
  - 원칙 6: 인증과 인가는 동적이고 접근 전에 엄격히 집행한다.
- 그래서 앞의 절들이 재료다. 원칙 4의 "신원"이 사람에게는 연합 SSO(1 ~ 4절), 워크로드에게는 서비스 계정 토큰과 SVID(5 ~ 6절)다. 신원이 없으면 정책이 판정에 쓸 것이 IP 주소밖에 남지 않는다.
- 사례: Google의 BeyondCorp 글(2014)은 특권 있는 사내망을 없애고, 접근이 사용자의 네트워크 위치와 무관하게 기기와 사용자의 자격 증명에만 달려 있는 새 모형으로 옮겨 가는 중이라고 적는다.
- 값을 치르는 곳: 판정이 요청 경로에 들어온다. SP 800-207 §5.2는 PE나 PA에 닿지 못하게 되면 운영 실수 하나로 조직 전체가 멈출 수 있다고 적는다. §5.3은 네트워크 위치를 믿지 않으므로 공격자가 발판을 얻으려면 기존 계정이나 기기를 탈취해야 하고, 그래서 노리는 자원에 접근할 수 있는 계정이 주된 표적이 된다고 적는다. 신원을 훔친 쪽은 그 신원에 허용된 만큼 한다.

### 실험: 한 곳이 뚫렸을 때 닿는 범위

(실험, 같은 PC · JDK 21.0.5, 2027-01-01 — 서비스 여섯 개와 "일에 필요한 호출" 다섯 줄을 정책으로 적고, 한 곳이 뚫렸을 때 그 신원으로 직접 부를 수 있는 자원을 셌다. 정의에서 따라 나오는 셈이고 실제 네트워크가 아니다. 출력의 앞 네 줄이다)

```text
뚫린 곳      경계 모형(안이면 허용)          신원 정책(요청마다 판정)
web         5곳 [billing, ledger, report, user-db, admin-api]  2곳 [billing, report]
report      5곳 [web, billing, ledger, user-db, admin-api]  1곳 [ledger]
billing     5곳 [web, ledger, report, user-db, admin-api]  2곳 [ledger, user-db]
```

- 관찰 1: 경계 모형에서는 어디가 뚫리든 나머지 다섯 곳 전부에 닿는다. 신원 정책에서는 뚫린 워크로드에 허용된 것까지만 닿는다.
- 관찰 2: 0곳이 되지는 않는다. `billing`이 뚫리면 `user-db`에 닿는다. 제로 트러스트는 침해를 없애는 것이 아니라 범위를 그 신원의 권한으로 줄이는 것이다. 권한을 좁게 적는 일([01-security-principles](../01-security-principles/2-summary.md)의 최소 권한)이 그대로 남는다.

## 쓰이는 자료구조·알고리즘

- **전자 서명과 발급자 키의 조회**: 어서션 · ID 토큰 · SVID 모두 발급자의 개인키로 서명하고 받는 쪽이 공개키로 검증한다. 서명은 [06-public-key-and-signatures](../06-public-key-and-signatures/2-summary.md), 키 집합과 `kid`는 [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md).
- **신뢰 도메인 → 번들의 맵**: 검증자는 이름에서 도메인을 꺼내 맵에서 번들을 찾는다([data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)). 키가 도메인이라는 것이 요점이다. 키 ID 하나로 평평하게 찾으면 실험의 위조가 통과한다.
- **XML 정규화(canonicalization)와 ID 참조**: XML 서명은 요소를 정해진 바이트 꼴로 바꾼 뒤 다이제스트를 낸다. 서명과 서명된 요소는 ID 문자열로 이어져 있다. 2절의 틈이 이 간접 참조에서 나온다.
- **일회성 집합(TTL)**: SP는 쓴 어서션 ID를 `NotOnOrAfter`까지 기억한다. 14번의 인가 코드 일회성 맵과 같은 구조다.

## 적용 — 풀어나가는 법

### 1. 순서

1. **호출자를 사람과 워크로드로 나눠 적는다.** 누가(어느 IdP의 사용자 · 어느 플랫폼의 어느 작업) 무엇을 부르는지를 표로 만든다. 고정 키로 이어진 줄에 표시한다.
2. **사람은 IdP 하나에 모은다.** 앱이 지원하면 OIDC, 상대가 SAML만 하면 SAML. 앱의 계정 키는 `(발급자, 주체)` 쌍으로 둔다.
3. **받는 쪽의 검사를 라이브러리에 맡기고 끄지 않는다.** SAML은 서명된 어서션을 요구하고 2절의 다섯 검사가 켜져 있는지 확인한다. IdP가 시작하는 SSO는 필요할 때만 켠다.
4. **세션의 끝을 정한다.** 계정을 막았을 때 SP 세션이 언제 끝나는지를 SP마다 적는다(4절).
5. **워크로드의 고정 키를 플랫폼이 주는 짧은 신원으로 바꾼다.** 같은 플랫폼 안이면 서비스 계정 토큰이나 SVID, 다른 플랫폼이면 연합(5절).
6. **받는 쪽에서 발급자 · 대상 · 주체의 조건을 건다.** 서명만 보지 않는다.
7. **신원으로 인가한다.** "우리 CA면 통과" · "사내망이면 통과"를 신원마다의 정책으로 바꾼다(7절).

### 2. SAML 응답을 받는 쪽 (Java 21 — 실험의 발췌, 어서션과 서명 요소를 찾는 반복문은 뺐다)

```java
// 서명 검증의 결과를 참 · 거짓으로만 넘기지 않는다 — 서명이 덮은 요소(as)를 얻고, 그 안에서만 읽는다
if (assertions.size() != 1 || doc.getElementsByTagNameNS(SAML, "Assertion").getLength() != 1) return "거절(Assertion 이 하나가 아님)";
Element as = assertions.get(0);
as.setIdAttribute("ID", true);
if (sig == null) return "거절(서명 없음)";                                   // 없으면 실패다
DOMValidateContext vc = new DOMValidateContext(idpKey.getPublic(), sig);   // 키는 메타데이터에서 — 문서 안의 KeyInfo 를 믿지 않는다
XMLSignature s = f.unmarshalXMLSignature(vc);
List<?> refs = s.getSignedInfo().getReferences();
if (refs.size() != 1 || !("#" + as.getAttribute("ID")).equals(((Reference) refs.get(0)).getURI())) return "거절(서명이 이 Assertion 을 가리키지 않음)";
if (!s.validate(vc)) return "거절(서명 불일치)";
Element scd = (Element) as.getElementsByTagNameNS(SAML, "SubjectConfirmationData").item(0);
if (!ACS.equals(scd.getAttribute("Recipient"))) return "거절(Recipient 가 내 ACS 가 아님)";
String aud = as.getElementsByTagNameNS(SAML, "Audience").item(0).getTextContent();
if (!SP_ENTITY.equals(aud)) return "거절(Audience 가 내가 아님)";
if (!NOW.isBefore(Instant.parse(scd.getAttribute("NotOnOrAfter")))) return "거절(NotOnOrAfter 지남)";
if (!expectedRequestId.equals(scd.getAttribute("InResponseTo"))) return "거절(InResponseTo 가 내 요청이 아님)";
if (!seen.add(as.getAttribute("ID"))) return "거절(이미 쓴 Assertion ID)";
```

- 이 코드는 원리를 보이려는 것이다. 운영 코드는 검증된 SAML 라이브러리를 쓴다. 라이브러리를 쓸 때 확인할 설정이 위의 줄 하나하나다.
- 파서는 DTD를 받지 않게 한다(`disallow-doctype-decl` — 23번).

### 3. 워크로드 토큰을 쓰는 쪽과 받는 쪽

```java
// 쓰는 쪽 — 플랫폼이 바꿔 주는 토큰 파일은 요청 때마다(또는 짧은 주기로) 다시 읽는다. 시작할 때 한 번만 읽지 않는다
String token = Files.readString(Path.of("/var/run/secrets/tokens/ledger-token")).trim();
request.header("Authorization", "Bearer " + token);

// 받는 쪽 — 이름에서 신뢰 도메인을 꺼내 그 도메인의 번들에서만 키를 찾는다(실험의 발췌)
String td = sub.substring("spiffe://".length()).split("/", 2)[0];
Map<String, PublicKey> bundle = map.get(td);
if (bundle == null) return "거절(모르는 신뢰 도메인 " + td + ")";
PublicKey k = bundle.get(h.get("kid"));
if (k == null) return "거절(" + td + " 의 번들에 그 키가 없음)";
```

- 위의 파일 경로는 예시다. 쿠버네티스에서는 파드 명세의 projected 볼륨에 `audience`와 `expirationSeconds`를 적어 대상마다 다른 토큰을 받는다.
- 받는 쪽은 그 뒤에 서명 · `aud`(자기 자신) · `exp`를 보고, 마지막으로 그 신원이 이 일을 해도 되는지를 정책에 비춘다. 인증이 끝난 것은 인가가 끝난 것이 아니다(network/32의 2절).

## 장애 시나리오와 대처

### 1. 서명이 유효한 응답으로 다른 사람이 로그인했다

- **현상**: 일반 직원의 계정으로 받은 SAML 응답을 고쳐 관리자로 로그인했다는 제보가 왔다.
- **보이는 형태**: SP 로그에 정상 로그인으로 남는다. 응답을 열어 보면 `<Assertion>`이 둘이거나, 서명이 가리키는 ID와 SP가 읽은 어서션의 ID가 다르다.
- **원인**: 서명을 검증하는 코드와 이름을 읽는 코드가 문서의 서로 다른 요소를 봤다(실험의 둘째 줄). 또는 서명이 없는 응답을 실패로 다루지 않았다(셋째 줄).
- **대처**: SAML 라이브러리를 고친 판으로 올린다(ruby-saml이라면 1.18.0 이상). 서명된 어서션을 요구하도록 설정한다. 그 기간의 로그인 가운데 IdP의 발급 기록에 없는 것을 찾는다([26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md)).

### 2. IdP의 서명 인증서를 바꾼 날 SSO가 전부 멈췄다

- **현상**: IdP 쪽에서 서명 인증서를 새것으로 바꿨다. 그 시각부터 여러 SP의 로그인이 전부 실패한다.
- **보이는 형태**: SP의 오류는 서명 검증 실패다. IdP의 로그인 화면까지는 정상이다.
- **원인**: SP가 가진 메타데이터에는 옛 인증서만 있다. SAML 메타데이터에는 `validUntil` · `cacheDuration`으로 다시 받을 때를 알리는 수단이 있지만, 한 번 올려 둔 파일을 쓰는 SP는 스스로 다시 받지 않는다.
- **대처**: 차례를 지킨다. 새 인증서를 메타데이터에 **먼저 더하고**, SP들이 받아 간 뒤에 서명을 새 키로 바꾸고, 그 뒤에 옛것을 뺀다. 13번의 키 회전과 같은 차례다. SPIFFE Federation도 새 키는 쓰기 전에 번들에 공개해야 한다(MUST)고 적는다. SP마다 메타데이터를 자동으로 받는지 손으로 올리는지를 목록으로 둔다.

### 3. IdP의 서명 키가 새어 위조된 어서션이 통과한다

- **현상**: 침해 조사에서 공격자가 MFA를 거치지 않고 여러 SaaS에 임원 계정으로 들어간 것이 나왔다.
- **보이는 형태**: SP에는 유효한 서명의 로그인이 남는데 IdP에는 그 시각의 인증 기록이 없다. MITRE ATT&CK T1606.002는 이것을 탐지의 단서로 든다 — 서명은 유효한데 앞서 있어야 할 인증 이벤트가 없다.
- **원인**: IdP의 토큰 서명 개인키가 유출됐다. 같은 문서는 유효한 서명 인증서를 가진 쪽이 어떤 권한 클레임과 수명으로든 SAML 토큰을 위조할 수 있다고 적는다. 2절의 검사로는 가려내지 못한다.
- **대처**: 서명 키를 바꾼다. 같은 문서는 옛 인증서로 만든 토큰을 무효로 하려면 AD FS(마이크로소프트의 IdP)의 토큰 서명 인증서를 연달아 두 번 바꾸라고 적는다. 키를 파일로 두지 않고 꺼낼 수 없는 곳에 둔다([09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md)). 연합이 한 곳에 모은 것은 편의만이 아니라 위험이기도 하다(1절의 표).

### 4. 워크로드가 시작한 지 한 시간 뒤부터 401을 받는다

- **현상**: 배포 직후에는 정상이다. 한 시간쯤 지나면 그 파드의 하류 호출이 전부 실패하고, 재시작하면 다시 한 시간 동안 된다.
- **보이는 형태**: 하류 서비스의 로그에 토큰 만료. 파드 안의 토큰 파일을 열어 보면 `exp`가 미래다.
- **원인**: 애플리케이션이 시작할 때 토큰 파일을 한 번 읽어 메모리에 들고 있다. kubelet은 파일을 바꿨지만 프로세스는 다시 읽지 않았다. 쿠버네티스 문서가 적는 대로 다시 읽는 것은 애플리케이션의 책임이다.
- **대처**: 요청 때마다 또는 짧은 주기로 파일을 다시 읽는다(문서의 예는 5분마다). 클라이언트 라이브러리가 대신 해 주는지 확인한다. "수명을 길게"로 고치지 않는다 — 짧은 수명이 이 방식의 요점이다.

### 5. 연합한 발급자의 다른 주체가 우리 자원에 들어왔다

- **현상**: 클라우드의 감사 로그에, 우리 CI가 쓰는 역할을 **모르는 저장소의 작업**이 받아 간 기록이 있다.
- **보이는 형태**: 토큰의 서명과 `iss` · `aud`는 정상이다. `sub`가 우리 저장소가 아니다.
- **원인**: 받는 쪽의 조건이 발급자와 대상까지만 보고 주체를 보지 않았다. 공용 발급자는 그 플랫폼을 쓰는 모든 조직에 서명해 준다(5절). 또는 실험처럼 두 신뢰 도메인의 번들을 합쳐 두었다.
- **대처**: 주체(`sub`나 그에 해당하는 클레임)에 조건을 건다. 문자열 앞부분만 견주는 조건은 피한다(foundations/security/oidc.md의 5절). 번들은 신뢰 도메인마다 따로 둔다. 등록된 연합 조건을 주기적으로 읽어 본다 — 설정은 [25-supply-chain-security](../25-supply-chain-security/2-summary.md)의 파이프라인 권한과 함께 본다.

### 6. 퇴사자의 계정을 막았는데 요청이 계속 들어온다

- **현상**: 퇴사일에 IdP의 계정을 비활성으로 바꿨다. 사흘 뒤에도 그 사용자의 이름으로 SaaS에 변경 기록이 남는다.
- **보이는 형태**: IdP에는 그 뒤의 로그인 기록이 없다. SP의 세션은 퇴사 전에 만들어진 것이다.
- **원인**: IdP의 계정을 막으면 **새 로그인**이 막힌다. SP가 이미 만든 세션은 SP의 수명대로 산다(4절의 그림).
- **대처**: 민감한 SP의 세션을 짧게 두거나 `SessionNotOnOrAfter`를 지키게 한다. 로그아웃 규약(SAML SLO · OIDC Back-Channel Logout)을 지원하는 SP는 켠다. 지원하지 않는 SP는 퇴사 절차에 "SP에서 세션 끊기"를 따로 넣는다.

## 핵심 문장

- 연합은 신원을 확인한 곳이 서명한 주장을 다른 곳이 믿는 것이다. 미리 맞춘 발급자와 키가 신뢰의 범위를 정한다.
- 받는 쪽은 서명만이 아니라 발급자 · 대상 · 기한 · 요청과의 짝 · 재사용을 본다. 서명이 유효하다는 것과 읽은 것이 서명된 것이라는 것은 따로 확인한다.
- SAML은 XML의 한 요소에 서명하고 브라우저로 어서션을 나른다. OIDC는 토큰 전체에 서명하고 토큰은 서버끼리 받는다. 하는 일은 같다.
- SSO는 로그인을 한 곳에 모은다. 세션은 SP마다 따로 살므로 계정을 막는 일과 세션을 끝내는 일은 다른 일이다.
- 워크로드에는 사람이 넣어 주는 고정 키 대신, 플랫폼이 실행 환경을 확인하고 내주는 짧고 대상이 정해진 신원을 준다.
- 제로 트러스트는 네트워크 위치를 근거에서 빼고 요청마다 신원과 정책으로 판정한다. 침해를 없애는 것이 아니라 닿는 범위를 그 신원의 권한으로 줄인다.

## 관련 주제·근거

- 선행
  - [14-oauth2-and-oidc](../14-oauth2-and-oidc/2-summary.md) — 인가 코드 흐름, ID 토큰 검증, `(iss, sub)`
  - [network/32-mtls-and-cert-operations](../../network/32-mtls-and-cert-operations/2-summary.md) — 클라이언트 인증서, X.509-SVID의 꼴, 인증 뒤의 인가
- 후속 · 연결
  - [12-tokens-and-jwt](../12-tokens-and-jwt/2-summary.md) · [13-jwks-and-key-rotation](../13-jwks-and-key-rotation/2-summary.md) — JWT 검증, 발급자 키의 회전
  - [11-sessions-and-cookie-security](../11-sessions-and-cookie-security/2-summary.md) · [17-refresh-token-rotation-and-revocation](../17-refresh-token-rotation-and-revocation/2-summary.md) — SP 세션, 폐기
  - [15-access-control-models](../15-access-control-models/2-summary.md) · [01-security-principles](../01-security-principles/2-summary.md) — 신원을 받은 뒤의 판정, 최소 권한
  - [23-deserialization-and-parser-attacks](../23-deserialization-and-parser-attacks/2-summary.md) — XML 파서 공격 · [09-randomness-and-key-management](../09-randomness-and-key-management/2-summary.md) — 서명 키의 보관
  - [foundations/security/oidc.md](../../foundations/security/oidc.md) — CI의 OIDC 토큰과 클레임 검증 행렬
  - [ai-engineering/32-agent-sandboxing-permissions-and-identity](../../ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md) — 토큰 교환과 위임(`act`)
  - [reliability/50-sidecar-ambassador-and-service-mesh](../../reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md) — 메시의 사이드카 · [06-public-key-and-signatures](../06-public-key-and-signatures/2-summary.md) · [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md) · [25-supply-chain-security](../25-supply-chain-security/2-summary.md) · [26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md)
- SAML · OIDC(2027-01-01에 받음)
  - OASIS SAML V2.0(2005-03-15) Profiles — §4.1 Web Browser SSO(§4.1.2 응답에 Redirect 금지 · §4.1.4.2 응답의 요건 · §4.1.4.3 SP의 처리 규칙 · §4.1.4.5 POST · §4.1.5 요청받지 않은 응답 · §4.1.6 메타데이터) · §4.4 Single Logout <https://docs.oasis-open.org/security/saml/v2.0/saml-profiles-2.0-os.pdf>
  - Core — §5.4 XML 서명 프로파일(enveloped · `Reference`가 ID를 가리킴) · §8.3.7 persistent 식별자 <https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf> · Bindings — §3.4 HTTP Redirect(DEFLATE · `SAMLRequest`) · §3.5 HTTP POST <https://docs.oasis-open.org/security/saml/v2.0/saml-bindings-2.0-os.pdf> · Metadata — `validUntil` · `cacheDuration` <https://docs.oasis-open.org/security/saml/v2.0/saml-metadata-2.0-os.pdf> · Errata 05(2012-05-01) — E26(POST 바인딩의 서명) · §4.1.5에 더한 글(요청받지 않은 응답과 CSRF) <https://docs.oasis-open.org/security/saml/v2.0/errata05/os/saml-v2.0-errata05-os.html>
  - J. Somorovsky 외 "On Breaking SAML: Be Whoever You Want to Be" USENIX Security 2012(초록 · 1절 · 7절) <https://www.usenix.org/system/files/conference/usenixsecurity12/sec12-final91.pdf>
  - GitHub Security Lab "Sign in as anyone: Bypassing SAML SSO authentication with parser differentials"(CVE-2025-25291 · 25292, ruby-saml 1.18.0) <https://github.blog/security/sign-in-as-anyone-bypassing-saml-sso-authentication-with-parser-differentials/>
  - OpenID Connect Back-Channel Logout 1.0(errata set 1, 2023-12-15) — 로그아웃 토큰의 클레임 · 맞바꿈 <https://openid.net/specs/openid-connect-backchannel-1_0.html> · OpenID Connect Core 1.0 §8(pairwise) <https://openid.net/specs/openid-connect-core-1_0.html>
  - NIST SP 800-63C-4(2025) — 연합의 정의 · 쌍별 가명 식별자 <https://pages.nist.gov/800-63-4/sp800-63c.html>
  - MITRE ATT&CK T1606.002 "Forge Web Credentials: SAML Tokens" <https://attack.mitre.org/techniques/T1606/002/>
- 워크로드 신원
  - Kubernetes 문서 "Service Accounts" · "Managing Service Accounts"(bound token · 기본 1시간 · 옛 Secret 방식) · "Configure Service Accounts for Pods"(80% · 다시 읽기의 책임 · issuer discovery) <https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/> · <https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/> · kube-apiserver 옵션(`--service-account-extend-token-expiration`) <https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/>
  - RFC 7523 JWT Profile for OAuth 2.0 Client Authentication and Authorization Grants — §2.1 · §2.2 · §3 <https://www.rfc-editor.org/rfc/rfc7523> · RFC 8693 OAuth 2.0 Token Exchange <https://www.rfc-editor.org/rfc/rfc8693>
  - Google Cloud "Workload Identity Federation"(서비스 계정 키 대신 · 토큰 교환 · 속성 조건) <https://cloud.google.com/iam/docs/workload-identity-federation> · AWS STS `AssumeRoleWithWebIdentity`(기본 1시간 · 최소 900초) <https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html> · GitHub 문서 "OpenID Connect"(오래 사는 비밀값 없이 · `sub` 조건) <https://docs.github.com/en/actions/concepts/security/openid-connect>
  - SPIFFE 명세(`spiffe/spiffe` 저장소 main, 2027-01-01) — SPIFFE.md · SPIFFE-ID.md §2 · X509-SVID.md · JWT-SVID.md §3 · §7 · SPIFFE_Workload_API.md(번들 고르기) · SPIFFE_Trust_Domain_and_Bundle.md · SPIFFE_Federation.md(번들을 합치지 않는다 · 새 키를 먼저 공개) <https://github.com/spiffe/spiffe/tree/main/standards>
  - SPIRE Concepts(노드 증명 · 워크로드 증명 · 셀렉터) <https://spiffe.io/docs/latest/spire-about/spire-concepts/> · SPIRE 1.17.0의 `spire_agent.md`(교체 시점 · `insecure_bootstrap`) · `plugin_agent_workloadattestor_unix.md`(`discover_workload_path`) <https://github.com/spiffe/spire/tree/v1.17.0/doc> · SPIRE 1.17.0 릴리스 <https://github.com/spiffe/spire/releases/tag/v1.17.0> · IETF Datatracker의 WIMSE 문서 목록 <https://datatracker.ietf.org/wg/wimse/documents/>
- 제로 트러스트
  - NIST SP 800-207 Zero Trust Architecture(2020-08) — 초록 · §2 암묵적 신뢰 구역 · §2.1 원칙 · §3 PE · PA · PEP · §5.2 · §5.3 <https://doi.org/10.6028/NIST.SP.800-207>
  - R. Ward, B. Beyer "BeyondCorp: A New Approach to Enterprise Security" ;login: 2014-12 <https://www.usenix.org/system/files/login/articles/login_dec14_02_ward.pdf>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64, 2027-01-01)
  - JDK 21.0.5 temurin `javax.xml.crypto.dsig`: 서명된 SAML 응답 하나와 그 변형 일곱 가지를 느슨한 SP · 엄격한 SP에 넣기
  - SPIRE 1.17.0(서버 · 에이전트 · 조인 토큰 · `unix:path` 셀렉터): 경로에 따른 X.509-SVID · JWT-SVID 발급과 거절, `aud`에 따른 검증, 수명 60초 인증서의 교체
  - JDK 21.0.5: 신뢰 도메인마다의 번들과 합친 번들, 대상이 둘인 토큰의 재사용, 기한 · 여섯 서비스의 경계 모형과 신원 정책에서 닿는 자원 수(셈)
  - 돌리지 않은 것: 실제 IdP와 SAML 라이브러리 · 쿠버네티스의 토큰 교체 · 클라우드의 연합 교환 · 두 SPIRE 서버 사이의 번들 연합 · X.509-SVID로 맺는 mTLS(Docker와 클러스터를 쓰지 않았다)
