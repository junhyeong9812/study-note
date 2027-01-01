# ai-engineering/39-mcp-authorization-and-remote-servers — 질문

## 질문

1. (왜) 같은 MCP 서버 프로그램을 두 가지로 쓴다. MCP 명세는 인가 절차(OAuth 기반)를 가에는 쓰지 말라고 하고 나에는 쓰라고 권한다. 가에서는 자격 증명을 어디서 얻으라고 하는가? 두 경우의 무엇이 달라서 이렇게 나뉘는가(누가 서버를 띄우는가, 사용자가 몇인가로 설명하라)? 나에서 클라이언트가 접근 토큰을 첫 요청에만 싣고 그 뒤 요청에서는 빼면 왜 안 되는가? 2026-07-28판의 MCP 서버가 요청을 다루는 방식과 이어 답하라.

```text
가  클라이언트가 내 PC에서 서버를 자식 프로세스로 띄우고 표준 입출력으로 말한다
나  서버는 다른 회사가 운영하고, 클라이언트는 URL 하나만 알고 HTTP로 말한다
```

2. (경계) 클라이언트가 `https://mcp.example.com/mcp`에 토큰 없이 요청해 401을 받았다. 그 뒤에 받은 문서가 아래 세 경우 가운데 하나였다고 하자(경우마다 나머지는 정상이다). 경우마다 클라이언트가 사용자를 인가 화면으로 보내도 되는지 판정하고, 보내면 어떤 위험이 있는지 적어라. 그리고 401 응답에 메타데이터의 주소가 실려 있지 않았다면 클라이언트는 그 문서를 어디서 어떤 차례로 찾는가?

```text
경우 A  보호 자원 메타데이터(401의 헤더가 알려 준 주소에서 받음)
        {"resource": "https://other.example.com/mcp",
         "authorization_servers": ["https://auth.example.com"]}

경우 B  인가 서버 메타데이터(https://auth.example.com/.well-known/oauth-authorization-server 에서 받음)
        {"issuer": "https://login.example.net",
         "authorization_endpoint": "https://login.example.net/authorize",
         "token_endpoint": "https://login.example.net/token",
         "code_challenge_methods_supported": ["S256"]}

경우 C  인가 서버 메타데이터(같은 주소에서 받음)
        {"issuer": "https://auth.example.com",
         "authorization_endpoint": "https://auth.example.com/authorize",
         "token_endpoint": "https://auth.example.com/token"}
```

3. (비교) 데스크톱 MCP 클라이언트를 만든다. 사용자는 어제 처음 알게 된 서버의 URL을 붙여 넣는다. 그 서버의 인가 서버 메타데이터에 아래 두 항목이 모두 있다. 클라이언트에는 이 인가 서버용으로 미리 넣어 둔 `client_id`가 없다. 어느 방식으로 `client_id`를 마련해야 하고, 그 차례의 근거는 무엇인가? 석 달 뒤 이 MCP 서버가 인가 서버를 다른 것으로 바꿨다. 두 방식 각각에서 클라이언트가 해야 하는 일은 어떻게 다른가? 고른 방식이 인가 서버에 새로 지우는 위험 하나와, 이 방식만으로는 막지 못하는 사칭 하나를 적어라.

```text
"client_id_metadata_document_supported": true
"registration_endpoint": "https://auth.example.com/register"
```

4. (경계) 클라이언트는 사용자를 인가 화면으로 보내기 전에 발급자 `https://auth.example.com`을 적어 두었다. 브라우저가 돌아오면서 가져온 인가 응답이 아래 다섯 경우였다고 하자. 경우마다 클라이언트가 인가 코드를 토큰 끝점에 보내도 되는지 판정하라. 이 확인이 막으려는 공격은 어떤 상황에서 성립하는가? 확인을 토큰을 받은 뒤가 아니라 코드를 보내기 전에 하는 까닭은 무엇인가?

```text
경우   메타데이터의 authorization_response_iss_parameter_supported   응답의 iss
가     true                                                          https://auth.example.com
나     true                                                          (없음)
다     (항목 없음)                                                    (없음)
라     (항목 없음)                                                    https://evil.example
마     true                                                          https://auth.example.com/
```

5. (예측) 원격 파일 서버의 도구 둘은 아래 범위를 요구한다. 서버는 토큰이 없으면 401과 `scope="files:read"`를, 범위가 모자라면 403과 그 도구에 필요한 범위를 도전에 적어 돌려준다. 인가 서버는 요청한 범위를 그대로 준다. 클라이언트는 토큰 없이 시작해 도구를 아래 차례로 다섯 번 부르고, 401이나 403을 받으면 인가를 다시 받아 같은 호출을 다시 보낸다. 클라이언트 X와 Y 각각에 대해 서버가 돌려주는 HTTP 상태의 차례와 인가 요청(사용자가 보는 동의 화면)의 횟수를 적어라. Y의 사용자는 무엇을 겪는가? 이 문제가 서버의 오류 로그만 봐서는 잘 드러나지 않는 까닭은 무엇인가?

```text
도구          요구하는 범위
read_file     files:read
write_file    files:write

부르는 차례   read_file → write_file → read_file → write_file → read_file

클라이언트 X  다시 인가할 때 요청하는 범위 = 지금까지 요청한 범위에 도전의 범위를 더한 것
클라이언트 Y  다시 인가할 때 요청하는 범위 = 도전에 적힌 범위
```

6. (경계) 원격 MCP 서버가 아래 세 응답을 돌려줬다. 응답마다 클라이언트가 다음에 할 일을 적어라. 나에서 다시 인가를 받아 보는 것이 소용없는 까닭은 무엇인가? 다에서 서버가 고쳐야 할 것은 무엇이고, 고치지 않으면 사용자는 무엇을 겪는가? 처음 인가를 받을 때 401의 도전에 `scope`가 없었다면 클라이언트는 어느 범위를 요청하는가?

```text
가  HTTP 401   (토큰 없이 보낸 첫 요청)
    WWW-Authenticate: Bearer resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource",
                             scope="files:read"

나  HTTP 403   (보낸 토큰의 범위: files:read files:write)
    WWW-Authenticate: Bearer error="insufficient_scope", scope="files:write",
                             resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource"

다  export_folder 도구는 files:read 와 files:export 가 모두 있어야 한다. 범위가 없는 토큰으로 부르면
    첫 응답   HTTP 403  error="insufficient_scope", scope="files:read"
    (다시 인가하고 다시 부르면)
    둘째 응답 HTTP 403  error="insufficient_scope", scope="files:export"
```

7. (예측) 보고서를 만드는 도구는 서버에서 95초가 걸린다. 아래 두 방식 각각에 대해, 서버가 보고서 만들기를 시작한 횟수와 클라이언트가 결과를 받았는지를 적어라. 방식 나에서 클라이언트가 결과를 받을 때까지 보내는 `tasks/get`은 몇 번쯤인가? 방식 나의 클라이언트가 핸들을 받은 지 15초 만에 죽었다가 2분 뒤에 다시 떴다. 보고서를 다시 만들지 않고 결과를 받으려면 무엇이 남아 있어야 하는가? 12분 뒤에 처음 물었다면 무엇이 돌아오는가?

```text
방식 가  tools/call 한 요청으로 결과를 기다린다.
         클라이언트와 서버 사이의 장비가 30초 동안 응답이 없는 요청을 끊는다.
         끊기면 클라이언트는 같은 인자로 새 요청을 보낸다(첫 요청까지 합쳐 네 번).
         서버는 새 요청을 받을 때마다 일을 처음부터 시작한다.

방식 나  클라이언트가 Tasks 확장을 알리고 tools/call 을 보낸다.
         서버는 곧바로 아래 결과를 돌려주고 일을 이어 간다.
         {"resultType": "task", "taskId": "…", "status": "working", "ttlMs": 600000, "pollIntervalMs": 5000}
```

8. (경계) Tasks 확장을 쓰는 클라이언트가 `tasks/get`으로 아래 네 응답을 받았다(가 · 나 · 다는 서로 다른 작업이다). 가와 나는 둘 다 일이 잘못된 경우인데 `status`가 다르다. 무엇이 이 둘을 나누고, 클라이언트는 각각을 어떻게 다뤄야 하는가? 다를 받은 클라이언트가 같은 요청을 5초마다 되풀이하기만 하면 어떻게 되고, 무엇을 해야 하는가? 라는 클라이언트가 `tasks/cancel`을 보내 확인을 받은 뒤에 온 응답이다. 서버가 명세를 어긴 것인가? 마지막으로, 이 확장에는 내 작업의 목록을 달라는 메서드가 없다. 그 까닭을 2026-07-28판에서 사라진 것과 이어 설명하라.

```text
가  {"status": "completed",
     "result": {"content": [{"type": "text", "text": "invalid input"}], "isError": true}}

나  {"status": "failed",
     "error": {"code": -32603, "message": "API rate limit exceeded"}}

다  {"status": "input_required",
     "inputRequests": {"confirm-1": {"method": "elicitation/create"}}}

라  {"status": "completed",
     "result": {"content": [{"type": "text", "text": "report ready"}], "isError": false}}
```

9. (왜) 에이전트에 MCP 서버 다섯 개를 붙였더니 도구가 아래와 같이 됐다. 사용자가 "안녕"이라고만 해도 이 정의가 요청에 실린다. 도구가 늘 때 나빠지는 것 둘을 적어라. 대처 네 갈래(줄인다 · 이름을 나눈다 · 검색으로 늦게 싣는다 · 코드로 부른다) 가운데 "검색으로 늦게 싣는다"가 얻는 것과 내주는 것을 적어라. 이 방식에서 자주 쓰는 도구 몇 개는 처음부터 실어 두라고 하는 까닭은 무엇인가? 도구의 설명에 `issue`라고만 적혀 있는데 사용자가 "버그 하나 열어 줘"라고 하면 어떤 일이 생길 수 있고, 무엇을 고치는가?

```text
서버      도구 수    도구 정의의 크기(어림)
GitHub    35        26K 토큰
Slack     11        21K 토큰
Sentry     5         3K 토큰
Grafana    5         3K 토큰
Splunk     2         2K 토큰
합        58        약 55K 토큰
```

10. (연결) 회사가 원격 MCP 서버 여러 개를 하나로 모아 주는 게이트웨이를 만든다. 사용자 alice의 토큰에는 `files:read`만, bob의 토큰에는 `files:read`와 `files:write`가 있다. 아래 세 설계 제안을 하나씩 평가하라. 제안마다 받아들일 수 있는 부분과 모자란 부분을 나누고, 모자란 부분을 무엇으로 채우는지 적어라.

```text
제안 1  alice에게는 도구 목록에서 write_file을 뺀다. 목록에 없으니 쓰기 권한은 따로 검사하지 않는다.

제안 2  90초가 걸리는 export 도구는 작업(task)으로 돌려준다. taskId는 1, 2, 3 … 으로 매기고,
        taskId를 아는 요청이면 누구에게나 상태와 결과를 돌려준다.

제안 3  여러 서버의 도구를 이름을 키로 한 표 하나에 모은다. 같은 이름이 또 들어오면 나중 것으로 덮는다.
        서버를 가려야 하면 서버가 스스로 알려 준 이름(serverInfo의 name)을 쓴다.
```
