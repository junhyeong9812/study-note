# ai-engineering/39-mcp-authorization-and-remote-servers — MCP 인가와 원격 서버: 인가 서버 찾기, 클라이언트 등록, 범위 올리기, Tasks 확장, 도구가 너무 많을 때 — 정리 (힌트)

## 해결하는 문제

이 글은 [21편](../21-mcp-protocol/2-summary.md) 뒤에 읽는다. 21편은 MCP의 메시지 · 판 협상 · 오류 코드 · 전송을 다뤘다. 인가는 캐시 범위(`cacheScope`)를 말할 때 "같은 접근 토큰"으로만 나왔고, 긴 작업은 "tasks 확장을 검토한다"는 한 줄로 남겼다. [security 14편](../../security/14-oauth2-and-oidc/2-summary.md)은 인가 코드 + PKCE 흐름을 다뤘지만 클라이언트가 인가 서버를 미리 알고 등록해 둔 경우였다. [32편](../32-agent-sandboxing-permissions-and-identity/2-summary.md) 4절은 MCP 서버가 받은 토큰으로 **하류 API**를 부를 때의 문제(받은 토큰 그대로 넘기기 · 서버 계정 · 토큰 교환)를 다뤘다. 여기서는 그 사이의 빈 자리 셋을 본다. 서버가 내 PC 밖에 있을 때 클라이언트가 그 서버의 토큰을 얻는 길, 한 번의 HTTP 요청보다 오래 걸리는 도구 호출, 서버를 여럿 붙여 도구가 수십 · 수백 개가 됐을 때다. 이 뒤로는 에이전트 쪽 주제([20편](../20-agent-loop-and-tool-safety/2-summary.md) · [29편](../29-context-engineering-and-agent-memory/2-summary.md))로 이어진다.

사내 에이전트에 원격 MCP 서버 다섯 개를 붙였다. 세 가지 일이 생긴다.

- 파일 서버의 쓰기 도구를 부를 때마다 브라우저의 동의 화면이 다시 뜬다.
- 보고서를 만드는 도구는 90초가 걸리는데 30초쯤에 연결이 끊기고, 서버 로그에는 같은 보고서를 네 번 만든 기록이 있다.
- 도구가 115개가 되자 첫 질문을 읽기도 전에 문맥의 큰 몫이 도구 정의로 차고, 모델이 이름이 비슷한 다른 서버의 도구를 부른다.

쉬운 예: 처음 가 보는 건물의 출입.
- 내 방의 서랍은 열쇠가 필요 없다. 남의 건물에 들어가려면 안내 데스크가 어디인지부터 알아야 하고, 거기서 방문증을 받는다. 방문증에는 갈 수 있는 층이 적혀 있고, 다른 층에 가려면 데스크에 다시 간다.
- 오래 걸리는 민원은 창구 앞에 서서 기다리지 않는다. 접수 번호를 받고 나중에 번호로 묻는다.
- 건물마다 창구가 수십 개면 창구 목록을 다 외우지 않고 안내판에서 필요한 창구를 찾는다.

똑같은 구조다.\
건물 = 원격 MCP 서버, 안내 데스크 = 인가 서버, 데스크의 위치를 알려 주는 안내문 = 401 응답의 `resource_metadata`, 방문증 = 접근 토큰, 층 = 범위(scope), 접수 번호 = `taskId`, 안내판 = 도구 검색이다.

실무 예:
- 클라이언트가 인가 서버의 주소를 설정에 박아 두었다가 서버가 인가 서버를 옮기자 전원이 실패한다.
- 범위 부족(403)을 받을 때 새 범위만 요청해 앞서 받은 권한을 잃고, 읽기와 쓰기를 오갈 때마다 동의 화면이 뜬다.
- 긴 도구 호출을 한 요청으로 기다리다 중간 장비의 타임아웃에 걸려 다시 보내고, 부작용이 있는 일이 여러 번 실행된다.
- 서버 다섯 개의 도구 정의가 대화가 시작되기 전에 수만 토큰을 쓴다.

## 동작·원리

### 1. 로컬 서버와 원격 서버 — 무엇이 달라지나

```text
                 로컬(stdio)                          원격(Streamable HTTP)
  띄우는 쪽      클라이언트가 자식 프로세스로          남이 운영, 클라이언트는 URL만 안다
  자격 증명      환경(환경 변수 · 설정 파일)에서       요청마다 Authorization 헤더의 접근 토큰
  사용자         프로세스를 띄운 사람 하나             여러 사용자 · 여러 클라이언트
  요청 사이      같은 프로세스                         부하 분산기 뒤의 여러 인스턴스, 중간 장비의 타임아웃
  도구 수        내가 고른 서버 몇 개                  조직이 붙인 서버 여럿이 모인다
```

- MCP 명세 2026-07-28 "Authorization"의 Protocol Requirements: 인가는 MCP 구현에서 선택(OPTIONAL)이다. 지원한다면 HTTP 기반 전송은 이 명세를 따르는 것이 권장이고(SHOULD), stdio 전송은 이 명세를 따르지 말고 환경에서 자격 증명을 얻으라고 한다(SHOULD NOT).
- 그래서 이 글의 인가는 원격 서버의 이야기다. 로컬 서버가 쓰는 자격 증명의 위험(격리 밖에서 사용자 권한으로 돈다)은 32편 3 · 5절이 다뤘다.
- 21편 2절의 무상태화가 여기서 뜻을 가진다. 서버는 앞 요청에 기대지 않으므로 토큰은 **매 요청**에 실리고(MUST, "Access Token Usage"), 요청 사이에 이어지는 것은 클라이언트가 넘기는 명시적 식별자뿐이다. 7절의 `taskId`가 그 식별자의 한 예다.

### 2. 인가 서버를 찾는 길 — 401에서 메타데이터 두 장까지

security 14편의 네 역할을 그대로 쓴다. MCP 서버는 자원 서버, MCP 클라이언트는 OAuth 클라이언트다. 인가 서버는 MCP 서버와 같이 있을 수도 따로 있을 수도 있고, 그 구현은 명세의 범위 밖이다("Roles").

```text
  클라이언트 ── 토큰 없이 MCP 요청 ──────────────► MCP 서버
             ◄─ 401  WWW-Authenticate: Bearer
                     resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/mcp",
                     scope="files:read"
  ① 보호 자원 메타데이터(PRM, RFC 9728)를 받는다 ─► MCP 서버
             ◄─ {"resource": "https://mcp.example.com/mcp",
                 "authorization_servers": ["https://auth.example.com"], "scopes_supported": [...]}
  ② 인가 서버 메타데이터(RFC 8414 또는 OIDC Discovery)를 받는다 ─► 인가 서버
             ◄─ {"issuer": "https://auth.example.com", "authorization_endpoint": ...,
                 "token_endpoint": ..., "code_challenge_methods_supported": ["S256"], ...}
  ③ 등록(3절) → 인가 코드 + PKCE(security 14편) → 토큰(4절) → Authorization 헤더로 다시 요청
```

  - *보호 자원 메타데이터(Protected Resource Metadata, PRM)*: 자원 서버가 "나를 쓰려면 어느 인가 서버에서 토큰을 받아라"를 적어 내놓는 JSON 문서. RFC 9728(2025-04)이 정한다.
  - *도전(challenge)*: 401 · 403 응답의 `WWW-Authenticate` 헤더. 무엇이 모자란지를 클라이언트에 알린다(RFC 6750 3절).
- MCP 서버는 PRM을 구현해야 하고(MUST) 문서의 `authorization_servers`에 인가 서버가 하나 이상 있어야 한다(MUST, "Authorization Server Discovery"). 클라이언트는 인가 서버를 찾는 데 PRM을 써야 한다(MUST).
- PRM의 위치를 알리는 길은 둘이고 서버는 하나 이상을 구현한다(MUST): 401의 `WWW-Authenticate`에 `resource_metadata`를 싣거나, 잘 알려진 경로에 둔다. 경로는 MCP 끝점의 경로를 붙인 것(`/.well-known/oauth-protected-resource/public/mcp`)이 먼저, 뿌리(`/.well-known/oauth-protected-resource`)가 다음이다. 클라이언트는 둘 다 지원하고, 헤더에 URL이 있으면 그것을 쓰고 없으면 이 차례로 경로를 만들어 요청한다(MUST).
- 인가 서버 메타데이터는 인가 서버가 RFC 8414나 OpenID Connect Discovery 1.0 가운데 하나 이상으로 내놓고(MUST), 클라이언트는 둘 다 지원한다(MUST). 발급자 URL에 경로가 있으면(`https://auth.example.com/tenant1`) 세 주소를 이 차례로 시도한다: `/.well-known/oauth-authorization-server/tenant1` → `/.well-known/openid-configuration/tenant1` → `/tenant1/.well-known/openid-configuration`.
- **받은 문서를 그대로 믿지 않는다.** 검증이 셋이다.
  - PRM의 `resource`: `WWW-Authenticate`가 알려 준 URL에서 받은 PRM이면 그 `resource` 값이 클라이언트가 자원 서버에 요청할 때 쓴 URL과 같아야 하고, 다르면 그 문서를 쓰면 안 된다(MUST NOT, RFC 9728 3.3절). 헤더 없이 잘 알려진 경로를 만들어 받았다면 그 경로를 끼워 넣기 전의 자원 식별자와 같아야 한다(같은 절).
  - 메타데이터의 `issuer`: 잘 알려진 URL을 만들 때 쓴 발급자 식별자와 글자까지 같아야 하고, 다르면 쓰면 안 된다(MUST NOT, RFC 8414 3.3절 · MCP 명세). 명세의 예: `https://attacker.example/...`에서 받은 문서가 `"issuer": "https://honest.example"`이라고 적었으면 거부한다.
  - PKCE 지원: 메타데이터에 `code_challenge_methods_supported`가 없으면 클라이언트는 진행을 거부한다(MUST, "Authorization Security Considerations"). OAuth 2.1과 PKCE 명세에는 지원 여부를 알아내는 장치가 없어 메타데이터에 기대는 것이다.
- 인가 서버가 여럿 적혀 있으면 고르는 것은 클라이언트의 몫이고, 자격 증명과 토큰은 인가 서버마다 따로 둔다(MUST).

### 3. 클라이언트 등록 — 처음 보는 서버에 자기를 알리는 세 가지

security 14편의 클라이언트는 인가 서버에 미리 등록돼 `client_id`를 갖고 있었다. MCP에서는 사용자가 어제 알게 된 서버의 URL을 붙여 넣는다. 클라이언트와 인가 서버는 서로를 모른다.

| 방식 | `client_id`가 생기는 법 | 쓰는 때 | 인가 서버가 바뀌면 |
|---|---|---|---|
| 사전 등록 | 클라이언트에 박아 두거나 사용자가 등록한 값을 입력 | 이미 관계가 있을 때 | 다른 인가 서버에는 쓸 수 없다 — 오류로 알린다(SHOULD) |
| Client ID Metadata Document(CIMD) | 클라이언트가 자기 HTTPS URL에 메타데이터 JSON을 올리고 **그 URL을 `client_id`로** 쓴다 | 서로 모를 때(가장 흔한 경우) | 다시 등록할 것이 없다 |
| 동적 클라이언트 등록(DCR, RFC 7591) | 인가 서버의 등록 끝점에 POST해 받는다 | CIMD를 지원하지 않는 인가 서버와의 호환 | 옛 값을 쓰면 안 되고 다시 등록한다(MUST) |

- 고르는 차례(SHOULD, "Client Registration"): 사전 등록한 정보가 있으면 그것 → 인가 서버 메타데이터에 `client_id_metadata_document_supported`가 있으면 CIMD → `registration_endpoint`가 있으면 DCR → 없으면 사용자에게 입력을 청한다.
- CIMD의 요구: `client_id` URL은 `https`이고 경로가 있어야 한다. 문서에는 `client_id` · `client_name` · `redirect_uris`가 있어야 하고 `client_id` 값은 문서의 URL과 글자까지 같아야 한다(MUST). 인가 서버는 URL 꼴의 `client_id`를 보면 문서를 받아 오고(SHOULD), 문서의 `client_id`가 URL과 같은지와 요청의 리디렉션 URI가 문서의 목록에 있는지를 검증한다(MUST).
- **DCR은 2026-07-28판에서 폐기 예정(deprecated)이 됐다.** 그 판이 나온 뒤 적어도 12개월은 명세에 남고, 새 구현은 CIMD를 쓰라고 적는다("Client Registration"의 경고문 · Key Changes).
- CIMD가 새로 만드는 위험 둘(명세 "Client ID Metadata Document Security").
  - 인가 서버가 남이 준 URL로 요청을 보낸다. 내부망 주소로 요청하게 만드는 공격([security 22편](../../security/22-ssrf/2-summary.md))을 고려하라고 한다(SHOULD).
  - `localhost`로 돌아오는 리디렉션 URI는 같은 PC의 다른 프로그램도 쓸 수 있다. CIMD만으로는 이 사칭을 막지 못한다. 인가 서버는 동의 화면에 리디렉션 URI의 호스트 이름을 분명히 보여야 하고(MUST) `localhost`뿐이면 경고를 더 보이라고 한다(SHOULD).
- 표준의 상태(2026-12-31 확인): CIMD는 아직 RFC가 아닌 IETF 작업 그룹 초안이다. 명세는 00판을 가리키고 Datatracker의 최신 판은 03(2026-11-02)이다. 명세가 기대는 OAuth 2.1도 초안이다(명세는 13판을 가리키고 최신 판 번호는 18).

### 4. 토큰을 받고 쓰기 — resource · iss · 매 요청의 헤더

인가 코드 + PKCE의 흐름 자체는 security 14편 2절과 같다. MCP 명세가 더 정하는 것만 적는다.

- **PKCE는 필수**다. 클라이언트는 PKCE를 구현하고(MUST) 기술적으로 가능하면 `S256`을 쓴다(MUST).
- **`resource` 인자로 토큰의 대상을 밝힌다.** 인가 요청과 토큰 요청 **둘 다**에 MCP 서버의 정식 URI를 넣는다(MUST, RFC 8707). 인가 서버가 이 인자를 지원하는지와 상관없이 보낸다(MUST). 정식 URI는 스킴이 있고 조각(`#...`)이 없다 — `https://mcp.example.com/mcp`는 되고 `mcp.example.com`은 안 된다.
- MCP 서버는 토큰이 자기를 대상으로 발급된 것인지 검증하고(MUST) 그 밖의 토큰을 받거나 넘기지 않는다(MUST NOT). 이것이 없을 때 벌어지는 일은 32편 4절이 실험으로 보였다.
- **`iss`로 인가 응답의 발급자를 확인한다**(RFC 9207, 2022-03).
  - *혼동(mix-up) 공격*: 클라이언트가 인가 서버 여럿을 상대할 때, 공격자가 통제하는 인가 서버가 정직한 인가 서버의 인가 코드를 자기에게 보내게 만드는 공격(RFC 9207 1절). 붙이는 MCP 서버마다 인가 서버가 다를 수 있는 MCP 클라이언트는 이 조건에 든다.
  - 클라이언트는 브라우저를 보내기 전에 검증한 메타데이터의 `issuer`를 PKCE 검증값과 같은 기록에 적어 둔다(MUST). 돌아온 응답에 `iss`가 있으면 적어 둔 값과 글자 그대로 견준다. 메타데이터가 `authorization_response_iss_parameter_supported: true`인데 `iss`가 없으면 거부한다. 표시도 없고 `iss`도 없으면 진행한다("Authorization Response Validation"의 표).
  - 견줄 때 대소문자 · 기본 포트 · 끝의 `/`를 정규화하지 않는다(MUST NOT). 이 검증은 인가 코드를 토큰 끝점에 보내기 **전에** 한다.
- 토큰은 `Authorization: Bearer <토큰>` 헤더로 **요청마다** 싣고 URI의 질의 문자열에 넣지 않는다(MUST NOT). 무효이거나 만료된 토큰에는 401이 온다(MUST).
- 인가 서버는 짧게 사는 접근 토큰을 내라고 권한다(SHOULD). 공개 클라이언트의 갱신 토큰은 회전해야 한다(MUST — 회전과 재사용 탐지는 [security 17편](../../security/17-refresh-token-rotation-and-revocation/2-summary.md)). 클라이언트는 갱신 토큰이 발급된다고 가정하면 안 된다(MUST NOT).

### 5. 범위를 단계로 올리기 — 401과 403의 도전

처음부터 모든 범위를 요청하면 토큰 하나가 새었을 때 열리는 것이 많다(32편 4절의 범위 최소화). 명세는 처음에는 적게 받고 필요할 때 올리는 길을 정한다.

```text
  401 (토큰 없음 · 무효)          403 (토큰은 유효, 범위가 모자람)
  WWW-Authenticate: Bearer        WWW-Authenticate: Bearer error="insufficient_scope",
    resource_metadata="...",        scope="files:write",
    scope="files:read"              resource_metadata="...", error_description="..."
        │                               │
        ▼                               ▼
  처음 인가: 도전의 scope          다시 인가: (앞서 요청한 범위) ∪ (도전의 scope)
  (없으면 PRM의 scopes_supported)  → 원래 요청을 다시 보낸다(몇 번까지만)
```

- 처음 고르는 차례(SHOULD, "Scope Selection Strategy"): 401 도전의 `scope`가 있으면 그것, 없으면 PRM의 `scopes_supported` 전부, 그것도 없으면 `scope` 인자를 뺀다. `scopes_supported`는 기본 기능에 필요한 최소 집합을 뜻하도록 의도됐다.
- 도전의 범위와 `scopes_supported`의 포함 관계를 가정하면 안 된다(MUST NOT). 도전의 범위가 **지금 하려는 일**의 기준이다(MUST).
- 범위가 모자라면 서버는 403과 `error="insufficient_scope"`로 답하는 것이 권장이다(SHOULD, RFC 6750 3.1절). 서버는 그 일에 필요한 범위를 **한 도전에 모두** 적는다(SHOULD). 하나씩 알려 주면 일 하나에 인가가 여러 번 돈다. 서버는 클라이언트가 전에 받은 범위를 도전에 넣을 의무가 없다.
- 그래서 **범위를 쌓는 것은 클라이언트의 책임**이다. 다시 인가할 때 요청할 집합은 앞서 요청한 범위와 이번 도전의 범위의 합집합이다("Step-Up Authorization Flow" 2단계). 도전의 범위로 바꿔치우면 앞의 권한을 잃는다. 토큰이 만료돼 401을 받고 다시 인가할 때도 같다 — 다시 인가할 때는 도전의 범위를 앞서 받은 범위와 함께 요청하라고 한다(SHOULD, "Scope Selection Strategy").
- 원래 요청의 재시도는 몇 번까지만 하고, 그래도 실패하면 영구적인 인가 실패로 본다. 같은 자원 · 같은 일에 대한 범위 올리기 시도를 기록하라고 한다(SHOULD).
- 서버는 넓은 범위가 좁은 범위를 품는 계층을 고려해 토큰이 충분한지 판정한다(MUST).
- HTTP 상태는 셋이다: 401 = 인가가 필요하거나 토큰이 무효, 403 = 범위가 틀리거나 권한이 모자람, 400 = 인가 요청의 꼴이 틀림("Error Handling").

### 실험: 인가 흐름 모형 — 범위를 합치는 클라이언트와 바꿔치우는 클라이언트

환경: Python 3.12.3 표준 라이브러리(`python3 -I a_auth.py`), 2026-12-31. **소켓 없이 함수 호출로 HTTP 교환을 흉내 낸 모형**이다 — 실제 인가 서버도 공식 SDK도 아니다. 토큰은 `iss` · `aud` · `scope` · `sub`에 HMAC-SHA256 서명을 붙인 것이고 사용자는 늘 동의한다고 두었다. MCP 서버의 `read_file`은 `files:read`를, `write_file`은 `files:write`를 요구한다. 클라이언트는 읽기 → 쓰기 → 읽기 → 쓰기 → 읽기를 차례로 부른다. 두 클라이언트의 차이는 도전을 받았을 때의 한 줄이다 — `self.scopes = (self.scopes | asked) if self.union else asked`.

(실험, Python 3.12.3, 2026-12-31 — 2 · 3절의 도구마다의 줄은 줄이고 요약 줄만 실었다)

```text
== 1. 첫 요청: 토큰 없음 → 401 과 도전(challenge)
   401 Bearer resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/mcp", scope="files:read"
   PRM = {"resource": "https://mcp.example.com/mcp", "authorization_servers": ["https://auth.example.com"], "scopes_supported": ["files:read"]}
== 2. 범위를 합쳐서 다시 인가하는 클라이언트
  HTTP 상태 차례 = 401 200 403 200 200 200 200
  인가 요청(사용자 동의 화면) 수 = 2
== 3. 도전의 범위로 바꿔치우는 클라이언트
  HTTP 상태 차례 = 401 200 403 200 403 200 403 200 403 200
  인가 요청(사용자 동의 화면) 수 = 5
== 4. 발견 단계의 검증 세 가지
  PRM 의 resource 가 다른 서버 → 멈춤: PRM resource 'https://other.example.com/mcp' != 요청한 URL — 쓰지 않음
  메타데이터의 issuer 가 다름 → 멈춤: issuer 'https://honest.example' != 'https://auth.example.com' — 메타데이터를 쓰지 않음
  code_challenge_methods_supported 없음 → 멈춤: PKCE 지원 표시 없음 — 진행 거부
== 5. 다른 서버용 토큰
   401 Bearer resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/mcp", error="invalid_token"
```

- 2절: 합치는 클라이언트는 인가가 두 번이다(처음 401, 첫 쓰기의 403). 그 뒤 세 번의 호출은 같은 토큰으로 200이다.
- 3절: 바꿔치우는 클라이언트는 쓰기 토큰을 받으면서 읽기 범위를 잃는다. 도구를 바꿀 때마다 403이 오고 호출 다섯 번에 인가가 다섯 번이다. 요청 하나하나는 "403 → 다시 인가 → 200"으로 성공하므로 실패한 호출로는 드러나지 않고 사용자만 동의 화면을 계속 본다.
- 4절: 세 검증은 모두 인가 서버에 사용자를 보내기 **전에** 멈췄다. 5절: 서명이 맞고 범위도 충분한 토큰이지만 `aud`가 다른 서버라 401이다.
- 한계: 이 모형의 인가 서버는 요청한 범위를 그대로 준다. 실제 인가 서버는 사용자가 일부만 동의하거나 정책으로 줄일 수 있다.

### 6. 사람이 없는 클라이언트와 회사의 IdP — 인가 확장 둘

4 · 5절의 흐름은 사용자가 브라우저에서 동의하는 경우다. 그렇지 않은 두 경우는 핵심 명세가 아니라 공식 확장(`ext-auth` 저장소)이 정한다. 확장의 이름과 쓰임만 적는다.

- *OAuth Client Credentials*(`io.modelcontextprotocol/oauth-client-credentials`): 예약 작업 · CI처럼 사용자가 없는 클라이언트가 애플리케이션의 자격 증명(클라이언트 ID와 비밀값, 또는 서명한 JWT 단언)으로 토큰을 받는다. 문서는 JWT 단언 쪽을 권한다.
- *Enterprise-Managed Authorization*(`io.modelcontextprotocol/enterprise-managed-authorization`): 직원이 서버마다 동의하는 대신 회사의 신원 제공자(IdP)가 어느 MCP 서버에 갈 수 있는지를 정책으로 정한다. 클라이언트는 IdP에서 받은 단언(ID-JAG)을 MCP 서버의 인가 서버에 내고 접근 토큰으로 바꾼다.
- 두 확장 모두 클라이언트가 지원해야 쓸 수 있고 기본으로 켜져 있지 않다("Authorization Extensions").

### 7. 오래 걸리는 작업 — Tasks 확장

21편 6절: 끊긴 응답 스트림의 요청은 잃은 것이고 새 요청 ID로 다시 보내야 한다. 90초가 걸리는 도구를 한 요청으로 기다리면 클라이언트나 중간 장비의 타임아웃이 먼저 온다(Tasks 개요: 그런 타임아웃 때문에 막고 기다리기는 몇 초를 넘으면 실용적이지 않다). 요청을 받고 핸들을 돌려준 뒤 나중에 묻게 하는 일반 설계는 [api-design 13편](../../api-design/13-long-running-operations/2-summary.md)이 다뤘다. Tasks는 그 설계를 MCP의 도구 호출에 넣은 것이다.

```text
  클라이언트 ─ tools/call (_meta 의 clientCapabilities.extensions 에 io.modelcontextprotocol/tasks) ─► 서버
             ◄─ result { resultType: "task", taskId, status: "working", ttlMs, pollIntervalMs }
  (pollIntervalMs 마다)
             ─ tasks/get { taskId } ─►   ◄─ { status: "working" }
             ─ tasks/get { taskId } ─►   ◄─ { status: "input_required", inputRequests: {...} }
             ─ tasks/update { taskId, inputResponses } ─►   ◄─ 빈 확인
             ─ tasks/get { taskId } ─►   ◄─ { status: "completed", result: <원래의 CallToolResult> }
```

- **자리**: Tasks는 핵심 명세가 아니라 공식 확장 `io.modelcontextprotocol/tasks`다. 2025-11-25판에 실험 기능으로 있던 것을 2026-07-28판이 핵심에서 빼 확장으로 옮기면서 다시 설계했다(Key Changes 주요 변경 6 · SEP-2663). 옛 실험 기능과 이 확장은 전송되는 메시지가 호환되지 않는다. 확장 저장소(`ext-tasks`)의 README는 2026-07-28 스키마를 Stable로 적는다(2026-12-31 확인).
- **협상**: 클라이언트는 요청마다 `_meta`의 능력에 확장을 적고, 서버는 `server/discover`의 능력에 적는다. 빈 객체가 지원의 표시다.
- **만들지는 서버가 정한다.** 확장을 협상한 서버는 요청마다 자기 판단으로 보통의 결과 대신 `CreateTaskResult`를 돌려줄 수 있다(MAY). 클라이언트는 요청에 "작업으로 해 달라"를 표시하지 않는다. 확장을 알린 클라이언트는 두 꼴의 결과를 모두 다룰 수 있어야 한다(MUST).
  - 확장을 알리지 않은 클라이언트에는 작업을 돌려주면 안 된다(MUST NOT). 작업 없이는 처리할 수 없는 요청이면 `-32021`(MissingRequiredClientCapability)로 거부한다(MUST).
  - 지금 작업이 될 수 있는 메서드는 `tools/call` 하나다.
- **두 결과를 구분하는 값은 `resultType`**이다(21편 1절의 그 필드). `"task"`면 작업의 핸들이다. `tasks/get`의 응답은 그 메서드의 보통 결과이므로 `resultType`이 `"complete"`이고 상태는 `status`에 있다.
- **상태**는 다섯이다. `completed` · `failed` · `cancelled`는 끝 상태이고 한번 닿으면 바뀌지 않는다.

| `status` | 뜻 | 함께 오는 것 |
|---|---|---|
| `working` | 진행 중 | — |
| `input_required` | 서버가 클라이언트의 입력을 기다린다 | `inputRequests`(사용자 확인 요청 등) |
| `completed` | 요청이 끝났다 — **`isError: true`인 도구 결과도 여기** | `result`(원래 요청이 돌려줬을 결과) |
| `failed` | 실행 중 JSON-RPC 오류가 났다 | `error`(그 JSON-RPC 오류) |
| `cancelled` | 끝나기 전에 취소됐다 | — |

- 21편 5절의 두 경로가 그대로 이어진다. 도구 실행 오류는 `completed` + `result.isError`, 프로토콜 오류는 `failed` + `error`다. `failed`를 JSON-RPC 오류가 아닌 것에 쓰면 안 된다(MUST NOT).
- **만들어진 뒤에 돌려준다.** 서버는 `tasks/get`이 그 `taskId`를 찾을 수 있게 된 뒤에만 `CreateTaskResult`를 돌려준다(MUST NOT 그 전에). 그래서 클라이언트는 "아직 안 만들어졌나"를 추측해 다시 물을 필요가 없다. 처음 돌려주는 상태는 보통 `working`이지만 어느 상태든 될 수 있다(이미 `completed`일 수도 있다).
- **묻는 간격과 수명**: 클라이언트는 `pollIntervalMs`를 지키고(SHOULD) 끝 상태가 될 때까지 묻는다. `ttlMs`는 만든 때부터의 수명(밀리초, `null`이면 무제한)이고 서버는 그 뒤에 작업을 `failed`로 표시하거나 버릴 수 있다. 버린 작업의 `tasks/get`에는 `-32602`가 온다. 클라이언트는 다시 떴을 때 이어 물을 수 있게 `taskId`를 지워지지 않는 곳에 적어 둔다(SHOULD).
- **입력**: `input_required`이면 `inputRequests`의 요청에 `tasks/update`의 `inputResponses`로 답한다. 확인은 빈 결과이고, 답이 반영됐는지는 다음 `tasks/get`으로 본다. 읽기(`tasks/get`)와 쓰기(`tasks/update`)를 나눈 까닭은 읽기를 다시 보내도 안전하게(멱등) 두기 위해서다(SEP-2663 Rationale).
- **취소는 협조적이다.** `tasks/cancel`에 서버는 빈 결과로 확인만 한다(MUST). 일을 실제로 멈출 의무는 없고, 취소보다 먼저 일이 끝나면 `completed`로 끝날 수 있다. 21편의 `notifications/cancelled`는 작업 취소에 쓰면 안 된다(MUST NOT).
- **밀어 보내기**: 서버는 `notifications/tasks`로 상태를 보낼 수도 있다(MAY). 클라이언트가 `subscriptions/listen`으로 청한 `taskId`에만 오고, 묻기(폴링)가 기본이다.
- **HTTP의 라우팅**: Streamable HTTP에서 `tasks/get` · `tasks/update` · `tasks/cancel`은 `Mcp-Name` 헤더에 `taskId`를 넣는다(MUST). 부하 분산기가 그 작업의 상태를 가진 인스턴스로 보내게 하려는 것이다.
- **보안**: 서버는 작업에 대한 요청마다 인증과 인가를 확인한다(MUST). `taskId`는 제삼자가 나열하거나 추측할 수 없게 충분한 엔트로피로 만든다(MUST — 식별자 열거는 [security 16편](../../security/16-identifiers-and-enumeration/2-summary.md)). 옛 실험 기능에 있던 `tasks/list`는 없앴다 — 세션이 사라져 "누구의 작업 목록인가"를 서버가 정할 범위가 없기 때문이다(SEP-2663 Motivation 3).

### 실험: Tasks 모형 — 막고 기다리기와 핸들로 묻기

환경: Python 3.12.3 표준 라이브러리(`python3 -I b_tasks.py`), 2026-12-31. **확장의 꼴을 흉내 낸 모형**이다 — 공식 SDK가 아니고 시계는 가상이며 소켓이 없다. 도구의 일은 95초가 걸린다. 1절의 "중간 장비가 30초에 끊는다"는 설명용으로 정한 값(예시)이다.

(실험, Python 3.12.3, 2026-12-31 — 3절의 `taskId`는 실행마다 다른 난수라 `<hex 32자>`로 가렸다)

```text
== 1. 막고 기다리는 호출 — 중간 장비가 30초에 끊는다(예시), 일은 95초
  요청 4번, 서버가 일을 시작한 횟수 4, 받은 결과 0
== 2. 확장을 알리지 않은 클라이언트
   {"error": {"code": -32021, "message": "Missing required client capability", "data": {"requiredCapabilities": {"extensions": {"io.modelcontextprotocol/tasks": {}}}}}}
== 3. 확장을 알린 클라이언트 — 핸들을 받고 5초마다 묻는다
   tools/call → {'resultType': 'task', 'taskId': '<hex 32자>', 'status': 'working', 'ttlMs': 600000, 'pollIntervalMs': 5000}
   상태 = working → completed | tasks/get 19번 | 일 시작 1번
   결과 = {'content': [{'type': 'text', 'text': 'report ready'}], 'isError': False}
== 4. 도중에 입력이 필요한 일(40초 지점) — 답하지 않으면 멈춰 있다
   답 없음: tasks/get 40번(200초) 뒤 상태 = input_required
   tasks/update 로 답함: 상태 = working → input_required → working → completed | tasks/get 19번
== 5. 클라이언트가 죽었다 살아남 — 적어 둔 taskId 로 이어 묻는다
   다시 뜬 뒤 첫 tasks/get → status = completed | 일 시작 1번
   ttlMs 가 지난 뒤 → {'code': -32602, 'message': 'Failed to retrieve task: Task has expired'}
== 6. 도구가 오류를 돌려준 일 · 취소 · 남의 핸들
   도구 오류: status = completed, result.isError = True
   tasks/cancel → {'resultType': 'complete'} | 그 뒤 상태 = working → completed
   bob 이 alice 의 taskId 로 tasks/get → {'code': -32602, 'message': 'Failed to retrieve task: Task not found'}
```

- 1 · 3절: 막고 기다리는 쪽은 네 번을 보내도(이 모형은 네 번에서 멈춘다) 결과를 받지 못했고 서버는 같은 일을 네 번 시작했다. 핸들 쪽은 일이 한 번 시작됐고 짧은 요청 19번으로 결과를 받았다(95초 ÷ 5초).
- 4절: `input_required`를 다루지 않는 클라이언트는 끝나지 않는 작업을 계속 묻는다. 상태가 `working`이 아니라는 것을 보고 `tasks/update`로 답해야 나아간다.
- 5절: 적어 둔 `taskId`로 다시 물으면 일은 다시 시작되지 않는다. `ttlMs`가 지나면 같은 핸들이 `-32602`가 된다 — 결과를 가져가는 데도 기한이 있다.
- 6절: 도구 오류는 `completed`다. `status`만 보고 성공으로 넘기면 21편 실험 3절과 같은 실수가 된다. 취소는 확인을 받았지만 일은 끝까지 갔다(이 모형의 일꾼은 취소를 보지 않게 만들었다 — 명세가 허용하는 경우다). 다른 사용자의 요청에는 작업이 있는지조차 알려 주지 않았다(없는 작업과 같은 오류).

### 8. 도구가 너무 많을 때 — 정의의 값과 고르는 정확도

도구 정의(이름 · 설명 · 입력 스키마)는 요청마다 문맥에 실리는 토큰이다([14편](../14-structured-output-and-tool-calling/2-summary.md)). 서버를 붙일수록 두 가지가 나빠진다.

- **문맥의 값**: Anthropic의 글 "Advanced tool use"(2025-11-24)는 서버 다섯 개(GitHub 35개 · Slack 11개 · Sentry 5개 · Grafana 5개 · Splunk 2개)의 도구 58개가 대화가 시작되기 전에 약 55K 토큰을 쓴다고 적고, 자기 회사에서 최적화 전에 134K 토큰을 쓴 것을 봤다고 적는다. 이 토큰은 매 요청의 입력값과 지연에 들어간다.
- **고르는 정확도**: 같은 글은 가장 흔한 실패가 틀린 도구 고르기와 틀린 인자이고, 이름이 비슷한 도구가 있을 때 특히 그렇다고 적는다. Claude API 문서 "Tool search tool"은 쓸 수 있는 도구가 30 – 50개를 넘으면 맞는 도구를 고르는 능력이 떨어진다고 적는다. 둘 다 한 제공자가 자기 모델로 본 것이고 수치는 모델마다 다를 수 있다.

대처는 네 갈래이고 서로 겹쳐 쓴다.

```text
  ① 줄인다       쓰지 않는 서버 · 도구를 끈다, 비슷한 도구를 합친다       (정의 자체가 준다)
  ② 이름을 나눈다 서버 이름을 도구 이름에 붙인다                          (충돌 · 혼동이 준다)
  ③ 늦게 싣는다   검색 도구 하나만 싣고, 찾은 도구의 정의만 그때 싣는다    (정의의 대부분이 문맥 밖에 남는다)
  ④ 코드로 부른다 도구를 코드의 함수로 두고 모델이 코드를 쓴다             (정의와 중간 결과가 문맥 밖에 남는다)
```

- ① **줄인다.** "Writing effective tools for agents"(2025-09-11): 도구가 많다고 결과가 좋아지지 않는다. API 끝점을 하나씩 감싼 도구 대신 자주 이어 쓰는 여러 단계를 한 도구로 합치라고 권한다. 겹치는 도구가 많으면 에이전트가 효율적인 길을 놓친다.
- ② **이름을 나눈다.** MCP "Tools": 도구 이름은 한 서버 안에서만 유일하다(SHOULD). 여러 서버의 도구를 모으는 클라이언트나 프록시는 이름이 충돌할 수 있으므로 서버 식별자를 앞에 붙이는 식의 구분을 두라고 한다(SHOULD). `serverInfo`의 `name`은 서버 사이에서 유일하다고 보장되지 않아 구분에 기대지 말라고 한다(SHOULD NOT). 같은 글("Writing effective tools")은 접두와 접미 가운데 어느 쪽으로 붙이느냐가 평가 결과에 영향을 줬고 모델마다 달랐다고 적는다.
- ③ **늦게 싣는다.** 문맥 밖에 두고 필요할 때 가져오는 29편의 방법을 도구 정의에 쓴 것이다. Claude API의 도구 검색이 한 구현이다(문서 확인 2026-12-31).
  - 도구 정의는 전부 요청에 넣되 `defer_loading: true`를 붙인 도구는 처음 문맥에 싣지 않는다. 모델이 검색 도구를 부르면 API가 이름 · 설명 · 인자 이름 · 인자 설명에서 찾아 기본 5개까지를 돌려주고 그 정의를 문맥에 편다. 검색은 정규식과 BM25([17편](../17-hybrid-search-and-reranking/2-summary.md)) 두 가지다.
  - 문서는 도구가 10개 이상이거나 정의가 10K 토큰을 넘을 때 쓰라고 하고, 가장 자주 쓰는 3 – 5개는 검색을 거치지 않고 바로 부를 수 있게 늦게 싣지 않고 두라고 권한다.
  - "Advanced tool use"는 도구 50여 개의 정의 약 72K 토큰이 검색 도구 약 500 토큰 + 찾은 도구 약 3K 토큰으로 준다고 견주고, 내부 시험에서 도구가 많은 MCP 평가의 정확도가 Opus 4는 49% → 74%, Opus 4.5는 79.5% → 88.1%로 올랐다고 적는다(한 회사의 내부 시험).
  - 늦게 싣는 도구는 처음 프롬프트에 없으므로 앞쪽의 캐시 접두([12편](../12-prompt-and-semantic-caching/2-summary.md))가 유지된다.
  - 맞바꿈: 부르기 전에 검색 한 단계가 더 든다. 그리고 **검색에 걸리지 않는 도구는 없는 도구다** — 사용자의 낱말이 이름과 설명에 없으면 찾지 못한다.
- ④ **코드로 부른다.** "Code execution with MCP"(2025-11-04): 도구를 파일 트리의 코드로 두고 에이전트가 필요한 파일만 읽어 코드를 쓰게 하면, 글의 예에서 150,000 토큰이 2,000 토큰으로 줄었다고 적는다. 중간 결과도 모델을 거치지 않고 코드 안에서 흐른다. 대신 모델이 쓴 코드를 돌릴 격리 환경이 필요하다(32편).
- 프로토콜이 이미 주는 것: `tools/list`는 페이지로 나뉘고 결정적인 차례가 권장이며(21편 적용 2절), 도구 목록이 바뀌면 `notifications/tools/list_changed`가 온다. 목록이 인가에 따라 달라질 수 있으므로(21편 장애 5) 범위가 좁은 토큰에는 도구도 적게 보이게 할 수 있다. 다만 목록에서 빼는 것은 문맥을 줄이는 수단이다. 권한 통제는 호출을 받을 때의 토큰 검증(5절)이 한다.

### 실험: 도구 115개 — 정의의 크기, 이름 충돌, 검색이 놓치는 질의

환경: Python 3.12.3 표준 라이브러리(`python3 -I c_tools.py`), 2026-12-31. 모델 호출이 없다. 서버 여섯 개의 도구 정의를 틀(동사 다섯 × 자원)로 만들어 넣었고, **크기는 토큰이 아니라 JSON의 글자 수**다. 검색은 질의와 도구 글(이름 · 설명 · 인자)의 겹치는 낱말 수로 매기는 모형이고 위 5개를 돌려준다.

(실험, Python 3.12.3, 2026-12-31)

```text
== 1. 서버를 붙일수록 — 도구 수와 정의의 글자 수(누적)
  + github   도구  30개  정의  10782자
  + slack    도구  50개  정의  17860자
  + jira     도구  70개  정의  24873자
  + drive    도구  85개  정의  30189자
  + sentry   도구 100개  정의  35475자
  + grafana  도구 115개  정의  40881자
== 2. 이름 충돌 — 서버 이름을 붙이지 않고 모으면
  전체 115개 가운데 겹치는 이름 5가지: create_issue, delete_issue, get_issue, search_issue, update_issue
  이름 → 서버 표에 남은 항목 105개, search_issue 는 sentry 의 것만 남음
  서버 이름을 앞에 붙이면 겹침 0가지, 항목 115개
== 3. 처음부터 다 싣기 대 검색 도구 하나만 싣고 필요할 때 싣기
  처음부터 다: 도구 115개, 41741자
  검색 'create jira sprint'                   → 5개, 문맥  1945자 (5%)  찾는 도구 jira__create_sprint: 있음 (1위 jira__create_sprint)
  검색 'delete slack reaction'                → 5개, 문맥  1964자 (5%)  찾는 도구 slack__delete_reaction: 있음 (1위 slack__delete_reaction)
  검색 'find the ticket about login failure'  → 5개, 문맥  1956자 (5%)  찾는 도구 jira__search_issue: 없음 (1위 drive__create_file)
  검색 'open a bug'                           → 5개, 문맥  1956자 (5%)  찾는 도구 jira__create_issue: 없음 (1위 drive__create_file)
```

- 1절: 정의의 크기는 도구 수에 거의 비례해 는다. 사용자의 질문이 무엇이든 매 요청에 같은 값이 든다.
- 2절: `issue`를 다루는 서버가 셋(github · jira · sentry)이라 다섯 이름이 세 번씩 나온다. 이름을 키로 모으면 열 개가 말없이 덮이고 `search_issue`는 마지막에 넣은 서버의 것만 남는다. 모델이 Jira를 뜻하고 불러도 Sentry로 간다.
- 3절: 검색 도구와 찾은 다섯 개만 실으면 문맥에 드는 글자가 5%쯤이다. 그런데 뒤의 두 질의는 찾는 도구가 결과에 없다. 도구의 글에는 `issue`만 있고 사용자는 "ticket" · "bug"라고 했기 때문이다. 겹친 낱말은 `a` · `the` 같은 것뿐이어서 무관한 도구가 1위다.
- 한계: 글자 수는 토큰 수가 아니고, 실제 검색(BM25 · 정규식 · 임베딩)은 이 모형보다 낫다. 그래도 "설명에 없는 낱말로는 못 찾는다"는 같은 종류의 실패이고, 문서가 설명에 사용자가 쓰는 낱말을 넣으라고 권하는 까닭이다.

## 쓰이는 자료구조·알고리즘

- **해시(SHA-256)로 만드는 도전값**: PKCE의 `code_challenge`는 검증값의 해시다. 해시에서 원문을 되찾을 수 없어 인가 코드를 가로챈 쪽이 검증값을 낼 수 없다 — [security 04편](../../security/04-hash-functions-and-digests/2-summary.md) · security 14편.
- **집합의 합**: 범위 올리기의 요청 집합 = 앞서 요청한 범위 ∪ 도전의 범위. 바꿔치우기(대입)와 합치기의 차이가 실험 2 · 3절이다.
- **상태 기계**: 작업의 다섯 상태와 끝 상태 셋. 끝 상태에서는 나가는 전이가 없다 — api-design 13편 3절.
- **핸들 → 상태의 해시맵과 TTL**: 서버는 `taskId`로 작업을 찾고 `ttlMs`가 지나면 지운다. 핸들은 추측할 수 없는 난수다 — [data-structure 05편](../../data-structure/05-hashmap/2-summary.md).
- **역색인과 BM25**: 도구 검색은 도구의 글을 문서로 본 검색이다 — [data-structure 32편](../../data-structure/32-inverted-index/2-summary.md) · 17편.

## 적용 — 풀어나가는 법

### 1. 증상에서 볼 것으로

| 증상 | 먼저 볼 것 | 원리 |
|---|---|---|
| 원격 서버에 붙지 못한다(401이 되풀이) | 401의 `WWW-Authenticate`에 `resource_metadata`가 있는가, PRM의 `resource`와 내가 요청한 URL이 같은가 | 2절 |
| 인가 화면까지 가지 않고 클라이언트가 멈춘다 | 인가 서버 메타데이터의 `issuer`와 `code_challenge_methods_supported` | 2절 |
| 로그인은 되는데 토큰이 401 | 토큰의 대상(`aud`)과 MCP 서버의 정식 URI, 요청에 `resource`를 넣었는가 | 4절 |
| 동의 화면이 자꾸 뜬다 | 403 도전의 `scope`와 클라이언트가 다시 요청한 `scope`(합집합인가) | 5절 |
| 긴 도구가 끊기고 같은 일이 여러 번 돈다 | 클라이언트가 Tasks 확장을 알렸는가, 서버가 그 도구를 작업으로 돌려주는가 | 7절 |
| 작업이 끝나지 않는다 | `status`가 `input_required`인가, `ttlMs`가 지났는가 | 7절 |
| 엉뚱한 도구를 부른다 · 첫 응답이 느리다 | 요청에 실린 도구 수와 정의의 토큰, 이름이 겹치는 도구 | 8절 |

### 2. 도전 헤더를 읽고 다음 행동 정하기 (Java 21)

401과 403을 같은 "인가 오류"로 묶어 도전의 범위로만 다시 로그인시키면 5절의 잘못이 나온다. 도전을 읽어 셋으로 나눈다.

```java
record Challenge(String error, Set<String> scope, String resourceMetadata) {}

sealed interface Next permits Authorize, Reauthorize, GiveUp {}
record Authorize(Set<String> scope) implements Next {}          // 첫 인가, 또는 토큰이 무효가 된 뒤의 인가
record Reauthorize(Set<String> scope) implements Next {}        // 범위를 올려 다시 인가
record GiveUp(String why) implements Next {}

static Next decide(int status, String header, Set<String> granted, int stepUpsForThisCall) {
    Challenge c = parse(header);                                // Bearer k="v", k="v" 를 맵으로
    Set<String> union = new TreeSet<>(granted);
    union.addAll(c.scope());                                    // 바꿔치우지 않고 합친다
    if (status == 401) return new Authorize(union);             // 비어 있으면 PRM의 scopes_supported를 쓴다(5절)
    if (status == 403 && "insufficient_scope".equals(c.error())) {
        if (stepUpsForThisCall >= 2) return new GiveUp("같은 호출에서 범위 올리기를 2번 했다");
        if (union.equals(granted)) return new GiveUp("요구한 범위를 이미 갖고 있다 — 범위 문제가 아니다");
        return new Reauthorize(union);
    }
    return new GiveUp("인가로 풀 수 없는 상태 " + status);
}
```

(실험, JDK 21.0.5 temurin, 2026-12-31 — 다섯 경우를 차례로 넣음: 첫 401 · 첫 403 · 이미 가진 범위의 403 · 세 번째 403 · 두 범위를 가진 토큰이 만료된 401)

```text
Authorize[scope=[files:read]]
Reauthorize[scope=[files:read, files:write]]
GiveUp[why=요구한 범위를 이미 갖고 있다 — 범위 문제가 아니다]
GiveUp[why=같은 호출에서 범위 올리기를 2번 했다]
Authorize[scope=[files:read, files:write]]
```

- 셋째 줄: 요구한 범위를 이미 가진 토큰에 403이 오면 범위가 아닌 까닭(흔히 사용자의 권한)으로 막힌 것으로 본다. 다시 인가해도 같은 범위의 토큰이므로 멈춘다.
- 넷째 줄: 상한 2는 이 예에서 정한 값(예시)이다. 명세는 "몇 번까지만"이라고만 적는다.
- 다섯째 줄: 도전에는 `files:read`만 있었지만 앞서 받은 `files:write`를 함께 요청한다.
- `parse`는 값 안의 쉼표와 이스케이프를 다루지 않는 모형이다. 실제 헤더 파싱은 쓰는 HTTP 라이브러리의 것을 쓴다.

### 3. 원격 서버를 붙이기 전 점검표

| 쪽 | 항목 | 기준 |
|---|---|---|
| 서버 | 인가 서버의 위치 | PRM을 내놓고 401에 `resource_metadata`와 `scope`를 싣는다 |
| 서버 | 토큰 검증 | 서명 · 만료 · 대상(`aud`)이 자기인가 → 범위 → 사용자의 권한(32편 적용) |
| 서버 | 범위 부족 | 403 + `insufficient_scope` + 그 일에 필요한 범위 전부를 한 번에 |
| 서버 | 긴 도구 | 확장을 알린 클라이언트에만 작업을 돌려주고, 작업마다 소유자를 적어 요청마다 확인한다 |
| 서버 | 도구 이름과 설명 | 사용자가 쓰는 낱말을 설명에 넣고, 비슷한 도구는 합친다 |
| 클라이언트 | 발견의 검증 | PRM의 `resource` · 메타데이터의 `issuer` · PKCE 표시 · 응답의 `iss` |
| 클라이언트 | 등록 | 사전 등록 → CIMD → DCR의 차례, 자격 증명은 발급자별로 |
| 클라이언트 | 범위 | 도전의 범위를 쓰고 다시 인가할 때는 합집합, 재시도 상한 |
| 클라이언트 | 작업 | 두 꼴의 결과를 다루고, `taskId`를 적어 두고, `input_required`와 끝 상태 셋을 나눠 처리한다 |
| 클라이언트 | 도구 수 | 서버 이름을 접두로, 자주 쓰는 몇 개만 처음부터 싣고 나머지는 검색으로 |

## 장애 시나리오와 대처

### 1. 쓰기 도구를 부를 때마다 동의 화면이 뜬다

- 현상: 읽기와 쓰기를 오가는 작업에서 브라우저가 몇 번이고 열린다.
- 보이는 형태: 도구 호출은 결국 성공한다. 접근 로그에 403과 200이 번갈아 나오고 인가 서버에는 같은 사용자의 인가 요청이 쌓인다.
- 원인: 클라이언트가 403 도전의 `scope`만으로 다시 인가해 앞서 받은 범위를 잃었다(실험 3절).
- 대처: 다시 인가할 때 앞서 요청한 범위와 도전의 범위를 합친다. 서버는 그 일에 필요한 범위를 한 도전에 모두 적는다. 같은 호출의 범위 올리기에 상한을 둔다.

### 2. 인가 서버를 옮긴 뒤 기존 클라이언트가 모두 인가에 실패한다

- 현상: MCP 서버가 인가 서버를 새 것으로 바꾼 날부터 기존 사용자 전원이 인가에 실패한다.
- 보이는 형태: 새 인가 서버가 그 `client_id`를 모른다는 오류를 낸다. 새로 설치한 클라이언트는 된다.
- 원인: 동적 등록으로 받은 `client_id`를 인가 서버와 묶지 않고 저장했다. PRM은 새 인가 서버를 가리키는데 옛 인가 서버가 준 값을 보냈다.
- 대처: 자격 증명을 발급자(`issuer`)를 키로 저장하고, PRM의 인가 서버가 바뀌면 다시 등록한다(MUST). 사전 등록 값이면 조용히 쓰지 말고 오류로 알린다. 새 인가 서버도 CIMD를 지원하면 `client_id`가 자기 URL이라 이 문제가 없다.

### 3. 긴 도구 호출이 끊기고 같은 일이 여러 번 실행됐다

- 현상: 보고서 도구가 가끔 실패하고, 실패한 날에는 같은 보고서가 여러 벌 만들어져 있다.
- 보이는 형태: 클라이언트 쪽은 타임아웃이나 끊긴 스트림, 서버 쪽은 같은 인자의 `tools/call`이 여러 번.
- 원인: 한 요청으로 기다리다 타임아웃이 났고, 끊긴 요청은 이어받을 수 없어(21편 6절) 새 요청을 보냈다. 서버는 새 요청마다 일을 처음부터 했다(실험 1절).
- 대처: 서버는 오래 걸리는 도구를 작업으로 돌려주고 클라이언트는 확장을 알린다. 확장을 쓸 수 없으면 도구의 인자에 멱등 키를 넣어 다시 온 요청이 같은 일을 가리키게 한다([api-design 05편](../../api-design/05-idempotency-keys/2-summary.md)).

### 4. 다시 띄운 뒤 작업의 결과를 찾지 못한다

- 현상: 에이전트를 다시 띄웠더니 돌려 둔 작업의 결과를 받을 길이 없다. 또는 다음 날 물었더니 작업이 없다고 한다.
- 보이는 형태: 앞의 경우는 클라이언트가 `taskId`를 모른다. 뒤의 경우는 `tasks/get`에 `-32602`와 "Task has expired".
- 원인: `taskId`를 메모리에만 두었거나, `ttlMs`보다 늦게 물었다. 목록을 달라는 메서드(`tasks/list`)는 이 확장에 없다.
- 대처: `CreateTaskResult`를 받는 즉시 `taskId`를 지워지지 않는 곳에 적는다. `ttlMs` 안에 결과를 가져가고, 만료된 작업은 다시 요청해야 하므로 부작용이 있는 도구에는 멱등 키를 함께 쓴다.

### 5. 서버를 붙일수록 엉뚱한 도구를 부르고 요청이 비싸졌다

- 현상: MCP 서버를 다섯 개째 붙인 뒤부터 모델이 다른 서비스의 비슷한 도구를 부르고, 요청마다 입력 토큰이 크게 늘었다.
- 보이는 형태: 추적([23편](../23-llm-observability-and-cost/2-summary.md))의 입력 토큰에서 도구 정의의 몫이 대화 내용보다 크다. 실패한 호출의 도구 이름이 다른 서버의 것이다.
- 원인: 도구 정의가 모두 매 요청에 실리고, 이름과 설명이 비슷한 도구가 여럿이다(8절).
- 대처: 쓰지 않는 서버와 도구를 끈다 → 서버 이름을 접두로 붙인다 → 자주 쓰는 몇 개만 처음부터 싣고 나머지는 검색으로 싣는다. 바꾼 뒤에는 도구 고르기의 정확도를 평가로 다시 잰다([30편](../30-agent-evaluation/2-summary.md)) — 검색에 걸리지 않아 못 부르는 도구가 생겼는지를 본다.

### 6. 게이트웨이가 모은 도구 가운데 하나가 다른 서버로 간다

- 현상: 여러 MCP 서버를 하나로 모아 주는 게이트웨이를 거치면 `search_issue`가 엉뚱한 시스템을 검색한다.
- 보이는 형태: 도구 목록에는 그 이름이 하나만 보인다. 서버를 붙인 차례를 바꾸면 결과가 달라진다.
- 원인: 도구 이름은 한 서버 안에서만 유일하다. 게이트웨이가 이름을 키로 모으면서 같은 이름의 도구를 덮었다(실험 2절).
- 대처: 모으는 쪽이 서버 식별자를 접두로 붙인다. 식별자는 `serverInfo`의 이름이 아니라 사용자가 설정에서 붙인 이름으로 한다 — `serverInfo`는 서버의 자기 신고이고 유일하지도 않다. 충돌을 찾으면 말없이 덮지 않고 오류로 알린다.

## 핵심 문장

- 원격 MCP 서버의 인가는 401의 도전에서 시작한다. 보호 자원 메타데이터가 인가 서버를 알려 주고, 클라이언트는 `resource` · `issuer` · PKCE 표시를 검증한 뒤에만 사용자를 보낸다.
- 처음 보는 서버에는 자기 URL을 `client_id`로 쓰는 메타데이터 문서(CIMD)가 기본이고, 동적 등록은 2026-07-28판에서 폐기 예정이 됐다. 자격 증명은 발급자별로 둔다.
- 토큰은 `resource`로 대상을 밝혀 받고 요청마다 헤더에 싣는다. 인가 응답의 `iss`는 코드를 보내기 전에 적어 둔 발급자와 견준다.
- 범위는 적게 받아 403의 도전으로 올린다. 다시 요청할 집합은 앞서 요청한 범위와 도전의 범위의 합집합이고, 쌓는 책임은 클라이언트에 있다.
- 오래 걸리는 도구는 Tasks 확장의 핸들로 받는다. 만들지는 서버가 정하고, 도구 오류는 `completed`, 취소는 협조적이며, `taskId`와 `ttlMs`를 챙기는 것은 클라이언트다.
- 도구 정의는 매 요청의 토큰이다. 줄이고, 서버 이름을 붙여 구분하고, 검색으로 늦게 싣는다 — 검색에 걸리지 않는 도구는 없는 도구가 된다.

## 관련 주제·근거

- 선행
  - [21-mcp-protocol](../21-mcp-protocol/2-summary.md) — 메시지 · 무상태화 · `resultType` · 전송
  - [security/14-oauth2-and-oidc](../../security/14-oauth2-and-oidc/2-summary.md) — 네 역할, 인가 코드 + PKCE
- 후속·연결
  - [32-agent-sandboxing-permissions-and-identity](../32-agent-sandboxing-permissions-and-identity/2-summary.md) — 받은 토큰으로 하류를 부를 때(대상 검증 · 토큰 교환) · 범위 최소화 · 로컬 서버
  - [api-design/13-long-running-operations](../../api-design/13-long-running-operations/2-summary.md) — 작업 자원과 폴링의 일반 설계 · [api-design/05-idempotency-keys](../../api-design/05-idempotency-keys/2-summary.md)
  - [29-context-engineering-and-agent-memory](../29-context-engineering-and-agent-memory/2-summary.md) — 필요할 때 불러오기 · [12-prompt-and-semantic-caching](../12-prompt-and-semantic-caching/2-summary.md) · [17-hybrid-search-and-reranking](../17-hybrid-search-and-reranking/2-summary.md)
  - [security/17-refresh-token-rotation-and-revocation](../../security/17-refresh-token-rotation-and-revocation/2-summary.md) · [security/22-ssrf](../../security/22-ssrf/2-summary.md) · [security/16-identifiers-and-enumeration](../../security/16-identifiers-and-enumeration/2-summary.md)
- 명세와 문서(모두 2026-12-31 확인 — MCP의 현재 판은 2026-07-28)
  - MCP 2026-07-28 Authorization(Protocol Requirements · Roles · Scope Selection Strategy · Authorization Response Validation · Resource Parameter Implementation · Access Token Usage · Refresh Tokens · Error Handling · Step-Up Authorization Flow) <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>
  - MCP 2026-07-28 Authorization Server Discovery <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery> · Client Registration <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration> · Authorization Security Considerations <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations>
  - MCP 2026-07-28 Key Changes — 주요 변경 6(Tasks를 확장으로), 인가 쪽 변경(`iss` 검증 · 자격 증명의 인가 서버 묶음 · DCR 폐기 예정) <https://modelcontextprotocol.io/specification/2026-07-28/changelog> · Tools(이름의 유일 범위 · 결정적 차례) <https://modelcontextprotocol.io/specification/2026-07-28/server/tools>
  - MCP Tasks 확장 — 개요 <https://modelcontextprotocol.io/extensions/tasks/overview> · 명세 `specification/2026-07-28/tasks.md`와 README(커밋 `09781e83`) <https://github.com/modelcontextprotocol/ext-tasks> · SEP-2663(Motivation · Rationale · Security Implications) <https://modelcontextprotocol.io/seps/2663-tasks-extension>
  - MCP Authorization Extensions 개요 · OAuth Client Credentials · Enterprise-Managed Authorization <https://modelcontextprotocol.io/extensions/auth/overview>
  - RFC 9728 "OAuth 2.0 Protected Resource Metadata"(2025-04) 3.3절 <https://www.rfc-editor.org/rfc/rfc9728> · RFC 8414 "OAuth 2.0 Authorization Server Metadata"(2018-06) 3.3절 <https://www.rfc-editor.org/rfc/rfc8414> · RFC 9207 "OAuth 2.0 Authorization Server Issuer Identification"(2022-03) 1절 <https://www.rfc-editor.org/rfc/rfc9207> · RFC 6750 "Bearer Token Usage"(2012-10) 3.1절 <https://www.rfc-editor.org/rfc/rfc6750> · RFC 7591 "Dynamic Client Registration"(2015-07) <https://www.rfc-editor.org/rfc/rfc7591>
  - IETF 초안 "OAuth Client ID Metadata Document" — Datatracker의 판 번호와 날짜 <https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/> · "The OAuth 2.1 Authorization Framework" 초안의 판 번호 <https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/>
  - Claude API 문서 "Tool search tool"(동작 · 한계 · 쓰는 때) <https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool>
  - Anthropic "Advanced tool use"(2025-11-24) <https://www.anthropic.com/engineering/advanced-tool-use> · "Code execution with MCP"(2025-11-04) <https://www.anthropic.com/engineering/code-execution-with-mcp> · "Writing effective tools for agents"(2025-09-11) <https://www.anthropic.com/engineering/writing-tools-for-agents>
- 실험 목록(2026-12-31, Python 3.12.3 · JDK 21.0.5 temurin · Linux x86_64 — 모두 모형이고 실제 인가 서버 · MCP SDK · 모델 호출은 없다)
  - 인가 흐름 모형(함수 호출로 흉내 낸 HTTP): 401 도전과 PRM, 범위를 합치는 클라이언트(인가 2번)와 바꿔치우는 클라이언트(인가 5번), 발견 단계의 검증 셋, 다른 서버용 토큰
  - Tasks 모형(가상 시계): 막고 기다리기(일 시작 4번 · 결과 0)와 핸들로 묻기(일 시작 1번 · `tasks/get` 19번), 확장을 알리지 않은 클라이언트의 `-32021`, `input_required`, 다시 뜬 뒤 이어 묻기와 만료, 도구 오류의 `completed`, 협조적 취소, 남의 핸들
  - 도구 115개의 정의 크기(글자 수) · 이름 충돌 · 낱말 겹침 검색이 놓치는 질의
  - 적용 2절 `decide` 실행(JDK 21)
  - 돌리지 않은 것: 실제 OAuth 인가 서버와 브라우저 흐름, CIMD 문서를 받아 가는 인가 서버, 공식 MCP SDK의 Tasks, Claude API의 도구 검색과 토큰 수, 인가 확장 둘. 이 부분은 위 문서를 인용했다
