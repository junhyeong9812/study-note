# api-design/31-api-caller-authentication-schemes — 질문

## 질문

1. (왜) 두 API의 디버그 로그에 요청이 헤더까지 통째로 남았고, 공격자가 그 로그를 읽었다. 위는 API 키를 받는 API의 로그이고 아래는 요청 서명을 받는 API의 로그다. 공격자가 각 로그를 갖고 할 수 있는 일은 어떻게 다른가? "요청에 무엇이 실려 가나"로 까닭을 설명하고, 아래쪽에서도 남는 위험 하나를 말하라.

   ```text
   POST /v1/transfers   body={"to":"acct-1","amount":10}
     X-API-Key: sk_live_9f2c41aa_Qm8rT...

   POST /v1/transfers   body={"to":"acct-1","amount":10}
     Signature-Input: sig1=("@method" "@path" "content-digest");created=1800000000;keyid="client-7"
     Signature: sig1=:kJ3v...=:
   ```

2. (예측) API 키를 받는 서버의 저장소가 아래와 같다. 지금 시각은 `12:30`이다. 네 요청의 상태 코드를 각각 적고 까닭을 한 줄씩 붙여라.

   ```text
   key_id     key_hash(SHA-256)   owner        scopes          expires_at
   8a7ba181   14bb28d1…           billing-svc  [orders:read]   12:00  (11:00에 회전함)
   c03e77d2   9e51f0aa…           billing-svc  [orders:read]   없음

   (가) GET  /orders   키 = c03e77d2 의 올바른 원문
   (나) POST /orders   키 = c03e77d2 의 올바른 원문   (orders:write 가 필요한 일)
   (다) GET  /orders   키 자리에 저장소에서 빼낸 문자열 "sk_demo_c03e77d2_9e51f0aa…" 을 넣음
   (라) GET  /orders   키 = 8a7ba181 의 올바른 원문
   ```

3. (왜) API 키를 내주는 서버를 설계하면서 아래 넷을 정했다. 각각이 무엇을 막거나 쉽게 하는지 하나씩 설명하라. 키를 URL의 쿼리가 아니라 헤더로만 받기로 한 까닭도 말하라.

   ```text
   ① 키의 꼴:  sk_live_ + 찾기용 ID 8자 + _ + 무작위 32자
   ② 키의 원문은 만든 직후 화면에 한 번만 보여 준다
   ③ 저장소에는 키의 SHA-256 해시만 둔다
   ④ 키마다 주인과 범위(scopes)를 따로 둔다 — 서비스 여럿이 키 하나를 함께 쓰지 않는다
   ```

4. (예측) 서버가 요청 서명을 아래 규칙으로 검증한다. 호출자가 시각 `1000`에 올바르게 서명한 요청 하나를 공격자가 통째로 가로챘다. 공격자가 한 다섯 가지 시도의 결과를 각각 적고 까닭을 붙여라.

   ```text
   서버의 규칙
     서명 원문 = 메서드 · 경로 · 본문의 SHA-256 · created · nonce · keyid   (헤더는 넣지 않는다)
     |서버 시각 − created| 가 300초를 넘으면 거절
     nonce 를 기억하는 기능은 (다)에서만 켜져 있다

   가로챈 요청
     POST /transfers    X-Dry-Run: true    body={"to":"acct-1","amount":10}
     created=1000  nonce=n-41  keyid=client-7  signature=(올바른 값)

   (가) 본문의 amount 를 9000 으로 바꿔 시각 1010 에 보낸다
   (나) 아무것도 바꾸지 않고 시각 1120 에 다시 보낸다
   (다) (나)와 같은 일을, 원래 요청을 이미 처리했고 nonce 를 기억하는 서버에 한다
   (라) 아무것도 바꾸지 않고 시각 1400 에 다시 보낸다
   (마) X-Dry-Run 헤더를 false 로 바꿔 시각 1010 에 보낸다
   ```

5. (경계) 아래 요청은 RFC 9421의 서명을 달고 있고, 서명 범위에 `content-digest`가 들어 있다. 서버는 서명이 맞는지만 확인하고 본문을 처리한다. 이 서버가 놓친 검사는 무엇이고, 그 틈으로 어떤 요청이 통과하는가? TLS를 쓰는데도 이런 서명을 따로 두는 까닭을 RFC 9421의 설명으로 말하라.

   ```text
   POST /v1/payouts HTTP/1.1
   Host: api.example.com
   Content-Digest: sha-256=:Ix3/ynW3TnvRL8H8aYar0cFcOEyV12x76s3upaidC9M=:
   Signature-Input: sig1=("@method" "@authority" "@path" "content-digest");created=1800000000;keyid="partner-3"
   Signature: sig1=:mV2x...=:

   {"to":"acct-1","amount":10}
   ```

6. (맞바꿈) 사내 서비스 40개가 API 12개를 부른다. 지금은 호출자마다 API마다 API 키를 하나씩 나눠 줬다. 이것을 OAuth의 클라이언트 자격 증명 방식으로 바꾸려 한다. 아래 흐름을 보고 답하라. 긴 비밀을 아는 곳은 어떻게 달라지는가? API 서버가 하는 일은 무엇으로 바뀌는가? 새로 치르는 값은 무엇인가? 받은 토큰에 남는 위험은 무엇인가?

   ```text
   호출자 ── POST /token  grant_type=client_credentials + 클라이언트 인증 ──> 인가 서버
   호출자 <── access_token (expires_in=300) ──────────────────────────────── 인가 서버
   호출자 ── GET /reports   Authorization: Bearer <access_token> ──────────> API
   ```

7. (예측) 인가 서버가 클라이언트 `reporting-svc`의 공개키를 등록해 두고, 토큰 엔드포인트에서 개인키로 서명한 JWT(`private_key_jwt`)로 클라이언트를 인증한다. 인가 서버의 발급자 식별자는 `https://as.example.com`이고, 인가 서버는 받아들인 단언의 `jti`를 `exp`까지 기억한다. 지금 시각은 `5000`이다. 아래 네 단언이 차례로 도착한다. 각각 받아들여지는지 적고 까닭을 붙여라. 이 방식에서 인가 서버의 저장소가 통째로 샜을 때 공격자가 `reporting-svc` 행세를 할 수 있는지도 말하라.

   ```text
   (가) iss=sub=reporting-svc  aud=https://as.example.com     exp=5060  jti=a1   서명: 등록된 키의 짝인 개인키
   (나) (가)와 글자까지 같은 JWT 를 한 번 더
   (다) iss=sub=reporting-svc  aud=https://other.example.net  exp=5060  jti=a2   서명: 등록된 키의 짝인 개인키
   (라) iss=sub=reporting-svc  aud=https://as.example.com     exp=5060  jti=a3   서명: 공격자가 새로 만든 개인키
   ```

8. (예측) API가 mTLS를 쓰고, access token의 `cnf` 클레임을 연결의 클라이언트 인증서와 대조한다. 이 서버는 핸드셰이크에서 인증서를 요청하되, 클라이언트가 내지 않아도 연결은 맺고 판단은 API가 한다. 아래 토큰은 아직 만료 전이고, 공격자가 이것을 훔쳤다. 세 연결에서 이 토큰을 냈을 때의 결과를 각각 적어라. `cnf`가 없는 토큰이었다면 (나)의 결과는 어떻게 달라지는가? API 서버가 "토큰을 읽어 본 뒤에 인증서를 요구할지 정한다"고 할 수 없는 까닭도 말하라.

   ```text
   access token 의 payload
     { "sub": "reporting-svc", "aud": "https://api.example.com", "exp": 1800000300,
       "cnf": { "x5t#S256": "<인증서 A 의 SHA-256 지문>" } }

   (가) 인증서 A 로 맺은 연결
   (나) 인증서 B 로 맺은 연결   (B 도 같은 사설 CA 가 내준 정상 인증서다)
   (다) 클라이언트 인증서 없이 맺은 연결
   ```

9. (장애 진단) 월요일 10:00에 제휴사의 API 키를 새것으로 바꿨다. 아래는 그 뒤의 지표다. 무슨 일이 일어났는지 추측하고, 이런 일 없이 키를 바꾸는 차례를 적어라. 옛 키를 언제 만료시켜도 되는지는 무엇을 보고 정하는가?

   ```text
   시각     키 ID 8a7ba181(옛 키)      키 ID c03e77d2(새 키)
   09:55    200: 1,240건/분            (없음)
   10:00    ── 새 키 발급, 옛 키 즉시 삭제 ──
   10:05    401: 610건/분              200: 630건/분
   10:30    401: 590건/분              200: 650건/분
   ```

10. (연결) 아래 세 API에 호출자 인증 방식을 하나씩(섞어도 된다) 고르고 까닭을 말하라. 각 선택에서 "가로챈 요청 하나로 무엇을 할 수 있나"와 "새로 치르는 값"을 함께 적어라.

    ```text
    ① 지도 타일 조회 API — 읽기 전용, 호출자는 수천 곳의 웹사이트(브라우저에서 부른다), 요금은 호출 수로
    ② 제휴 은행이 부르는 출금 API — 되돌릴 수 없다, 요청은 CDN 과 게이트웨이 둘을 거쳐 앱에 도착하고 그 사이에서 TLS 가 두 번 끝난다
    ③ 사내 서비스 40개가 서로 부르는 API — 한 조직, 워크로드마다 인증서를 자동으로 내주는 기반이 있다
    ```
