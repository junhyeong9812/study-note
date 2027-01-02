# security/36-federation-sso-and-workload-identity — 질문

## 질문

1. (왜) 사내 앱이 회사 IdP의 SAML 응답을 받아 로그인시킨다. 받는 쪽 코드의 뼈대가 아래와 같다. ㉮와 ㉯ 두 줄이 각각 어떤 위조나 계정 탈취를 통과시키는지 설명하고, 각각 무엇으로 바꿔야 하는지 적어라. 연합에서 "미리 맞춘 것"이 신뢰의 범위를 정한다는 말이 ㉮와 어떻게 이어지는지도 적어라.

```java
Document doc = parse(samlResponse);
X509Certificate cert = certificateInside(doc);                 // ㉮ 응답 안의 <KeyInfo> 에 실려 온 인증서를 꺼낸다
if (!verifySignature(doc, cert.getPublicKey())) return reject();
String email = attribute(doc, "email");
User user = users.findByEmail(email);                          // ㉯ 여러 IdP 를 붙일 수 있는 앱이다
return login(user);
```

2. (예측) SP 둘이 같은 SAML 응답들을 받는다. 두 SP의 규칙과 여섯 가지 입력이 아래와 같다. ㉠ ~ ㉥ 각각에서 두 SP가 누구로 로그인시키는지, 또는 거절하는지 적어라. ㉡과 ㉣은 둘 다 "admin으로 보이게 고친 것"인데 느슨한 SP에서 결과가 갈린다. 그 까닭을 "서명이 유효하다"와 "읽은 것이 서명된 것이다"의 차이로 설명하라.

```text
느슨한 SP   ① 문서에서 처음 만난 <Signature> 가 있으면 IdP 의 공개키로 검증한다(없으면 건너뛴다)
            ② ①이 실패가 아니면 문서에서 처음 만난 <Assertion> 의 NameID 로 로그인시킨다
엄격한 SP   ① <Assertion> 이 정확히 하나인지 본다   ② 그 안에 <Signature> 가 있는지 본다
            ③ 서명의 Reference 가 그 Assertion 의 ID 를 가리키는지 보고 검증한다
            ④ 그 Assertion 안의 Recipient · Audience · NotOnOrAfter · InResponseTo 를 보고, ID 를 처음 보는지 확인한다

R = IdP 가 mallory 에게 내준 정상 응답
    (Assertion ID="_a1", 서명의 Reference URI="#_a1", 이 SP 가 보낸 요청 _req1 에 대한 것, 기한 안)

㉠ R 그대로
㉡ R 의 서명된 Assertion 은 손대지 않고, 그 앞에 서명 없는 Assertion(ID="_evil", NameID=admin) 을 끼운 것
㉢ R 에서 <Signature> 를 떼어 내고 NameID 를 admin 으로 바꾼 것
㉣ R 의 서명은 그대로 두고, 서명된 Assertion 안의 NameID 만 admin 으로 바꾼 것
㉤ IdP 가 mallory 에게 다른 SP(wiki) 용으로 내준 정상 응답을 이 SP 의 주소로 보낸 것
㉥ ㉠ 을 받은 뒤에 같은 것을 한 번 더 보낸 것
```

3. (왜) 같은 일(IdP가 서명한 주장을 받는 쪽이 검사한다)을 하는 두 흐름이다. ① SAML 프로파일이 (가)의 어서션에는 서명을 요구하는 까닭을, 주장이 지나는 길을 (나)와 견줘 설명하라. ② 서명된 것 옆에 서명 없는 것을 끼워 넣는 공격이 (가)의 서명 형식에서는 생기고 (나)의 형식에서는 생기지 않는 까닭을 서명이 덮는 범위로 설명하라. ③ 사용자가 IdP의 포털에서 앱 아이콘을 눌러 들어오는 방식에서는 (가)의 검사 가운데 하나를 할 수 없다. 무엇이고 왜인가?

```text
(가) SAML, HTTP POST 바인딩
     IdP ── <Response><Assertion ID="_a1"> … <Signature><Reference URI="#_a1"/></Signature> … ──> 브라우저 ── form POST ──> SP

(나) OIDC, 인가 코드 흐름
     IdP ── code ──> 브라우저 ──> RP          RP ── code ──> IdP 의 토큰 엔드포인트(서버끼리, TLS)
                                             RP <── id_token = base64(header).base64(payload).signature ──
```

4. (장애 진단) 회사 IdP 담당자가 서명 인증서의 만료를 앞두고 새 인증서로 바꿨다. 관찰이 아래와 같다. 원인을 적고, SaaS-B만 멀쩡한 까닭을 추정하라. 다음에 인증서를 바꿀 때 지켜야 할 차례를 세 걸음으로 적고, 그 차례가 JWKS의 키 회전과 왜 같은 꼴인지 설명하라.

```text
- 09:00 IdP 의 서명 인증서를 새것으로 교체
- 09:00 부터 SaaS-A · SaaS-C · 사내 위키의 SSO 로그인이 전부 실패. 오류는 "signature validation failed"
- IdP 의 로그인 화면과 MFA 는 정상. IdP 로그에는 응답을 정상으로 냈다고 남음
- SaaS-B 는 정상. SaaS-B 의 설정 화면에는 "IdP 메타데이터 URL" 이 적혀 있고, 나머지 셋은 2년 전에 올린 메타데이터 파일을 쓴다
```

5. (장애 진단) 퇴사 처리와 그 뒤의 기록이 아래와 같다. 계정을 막았는데 변경이 계속된 까닭을 세션의 수로 설명하라. "SSO를 쓰니 IdP에서 로그아웃시키면 전부 끝난다"는 말이 어디서 틀렸는지 적어라. 대처를 셋 들고, 그 가운데 IdP가 SP의 주소로 로그아웃 토큰을 직접 보내는 방식이 브라우저를 거치는 방식에 견줘 얻는 것과 SP가 떠안는 일을 하나씩 적어라.

```text
- 12-01 18:00  퇴사자 kim 의 IdP 계정을 비활성으로 바꿈
- 12-04 11:20  SaaS-A 의 감사 로그: kim 이 공유 폴더의 권한을 바꿈
- IdP 로그: 12-01 18:00 뒤로 kim 의 로그인 기록 없음
- SaaS-A 의 설정: 세션 수명 30일. kim 의 마지막 SSO 로그인은 11-20
```

6. (경계) 결제 서비스가 원장 서비스를 부를 때 쓸 자격 증명을 세 안 가운데 고른다. 어느 날 결제 서비스의 디버그 로그에 요청 헤더가 통째로 찍혀 로그 수집기로 나갔고, 그 로그를 다른 팀의 보고서 서비스 담당자가 읽을 수 있었다고 하자. 세 안 각각에서 그 로그를 본 쪽이 무엇을 할 수 있는지를 기한 · 대상 · 다시 쓸 수 있는가로 견줘라. 그리고 ㉯의 짧은 수명이 운영 부담이 되지 않으려면 무엇이 갖춰져야 하는지 적어라.

```text
㉮ 2년 전에 만든 API 키를 환경 변수로 넣어 주고, 요청마다 X-Api-Key 헤더에 싣는다
㉯ 플랫폼이 파일로 넣어 주는 JWT(수명 1시간, aud=ledger)를 Authorization: Bearer 헤더에 싣는다
㉰ 플랫폼이 내준 X.509 인증서(수명 1시간)와 개인키로 mTLS 를 맺는다. 헤더에는 자격 증명을 싣지 않는다
```

7. (장애 진단) 쿠버네티스에 새로 배포한 서비스의 관찰이 아래와 같다. 원인을 적고, 파일과 프로세스 가운데 어느 쪽이 낡았는지 밝혀라. 동료가 "토큰 수명을 30일로 늘리자"고 한다. 이 제안이 잃는 것과 바른 수정을 적어라.

```text
- 배포 직후 하류 API 호출은 정상
- 시작하고 1시간쯤 지나면 그 파드의 하류 호출이 전부 401. 하류의 로그: "token expired"
- 파드를 재시작하면 다시 1시간쯤 정상
- 401 이 나는 동안 파드 안에서 토큰 파일을 열어 exp 를 보면 40분 뒤의 시각이다
- 애플리케이션 코드: 시작할 때 토큰 파일을 읽어 static 필드에 넣고, 요청마다 그 필드를 헤더에 싣는다
```

8. (예측) SPIRE 서버와 에이전트를 한 PC에 띄웠다. 같은 실행 파일을 세 경로에 복사했고 셋 다 같은 사용자가 실행한다. 어느 프로세스도 에이전트의 소켓에 토큰이나 비밀번호를 내지 않는다. 등록 항목과 명령이 아래와 같을 때 ① ~ ③의 결과와 ④ · ⑤의 판정을 예측하라. 워크로드가 비밀을 내지 않는데도 에이전트가 셋을 구별하는 방법을 설명하고, 이 구별 방법(`unix:path`)의 한계를 하나 적어라.

```text
등록 항목
  spiffe://prod.example/billing/api     셀렉터 unix:path:<작업 폴더>/wl/billing-api     JWT-SVID 수명 300초
  spiffe://prod.example/report/batch    셀렉터 unix:path:<작업 폴더>/wl/report-batch

① wl/billing-api   api fetch x509
② wl/report-batch  api fetch x509
③ wl/unknown-tool  api fetch x509
   wl/billing-api  api fetch jwt -audience spiffe://prod.example/ledger     → 토큰 T 를 받음
④ T 를  -audience spiffe://prod.example/ledger  로 검증
⑤ T 를  -audience spiffe://prod.example/report  로 검증
```

9. (예측) 신뢰 도메인 `prod.example`의 검증자 ledger가 `partner.example`과 연합했다. 두 도메인의 서명 키와 검증자 두 가지, 토큰 다섯 개가 아래와 같다. 토큰마다 두 검증자의 판정을 적어라(㉣ · ㉤은 검증자 A만). ㉢의 결과가 갈리는 까닭을 "연합이 믿기로 한 것이 정확히 무엇인가"로 설명하고, ㉤이 보여 주는 위험을 줄이는 방법을 적어라.

```text
키      prod.example 의 번들 = { prod-1 }        partner.example 의 번들 = { partner-1 }

검증자 A  sub 에서 신뢰 도메인을 꺼낸다 → 그 도메인의 번들을 고른다 → 그 번들 안에서 kid 로 키를 찾아 서명 검증 → aud 에 자기가 있는지 · exp
검증자 B  두 번들을 하나로 합쳐 둔다 → kid 로 키를 찾아 서명 검증 → aud 에 자기가 있는지 · exp

㉠ kid=prod-1     로 서명   sub=spiffe://prod.example/billing/api    aud=[ledger]           기한 안
㉡ kid=partner-1  로 서명   sub=spiffe://partner.example/sync        aud=[ledger]           기한 안
㉢ kid=partner-1  로 서명   sub=spiffe://prod.example/billing/api    aud=[ledger]           기한 안
㉣ kid=prod-1     로 서명   sub=spiffe://prod.example/billing/api    aud=[report]           기한 안   (report 가 받은 것을 ledger 에 다시 냄)
㉤ kid=prod-1     로 서명   sub=spiffe://prod.example/billing/api    aud=[report, ledger]   기한 안   (report 가 받은 것을 ledger 에 다시 냄)
```

10. (경계) 사내 서비스 여섯 개가 있고 일에 필요한 호출은 아래 다섯 줄뿐이다. (가) 경계 모형은 사내망 주소에서 온 요청이면 어느 서비스든 받는다. (나) 신원 정책은 요청마다 호출자의 신원을 확인하고 아래 다섯 줄에 있는 호출만 받는다. ① `web`이 뚫렸을 때와 `report`가 뚫렸을 때, 그 신원으로 직접 부를 수 있는 서비스의 수를 (가) · (나)에서 각각 구하라. ② (나)에서도 0이 되지 않는 것이 무엇을 뜻하는지 적어라. ③ 팀장이 "VPN 안에서 온 요청은 인증을 건너뛰게 하자, 어차피 안쪽이다"라고 한다. NIST SP 800-207의 원칙에 비춰 평가하라. ④ (나)로 옮기면서 새로 떠안는 위험을 둘 적어라.

```text
서비스   web · billing · ledger · report · user-db · admin-api

일에 필요한 호출(호출자 → 자원)
  web → billing        web → report
  billing → ledger     billing → user-db
  report → ledger
```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
