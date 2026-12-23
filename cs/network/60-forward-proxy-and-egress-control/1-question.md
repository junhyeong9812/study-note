# network/60-forward-proxy-and-egress-control — 질문

## 질문

1. (왜) 아래 세 구성에는 모두 "프록시"라고 부르는 장비가 있다. ① 구성마다, 이 장비를 고른 것은 누구이고 클라이언트는 이 장비가 있다는 것을 아는가? ② 표준(RFC 9110)의 낱말로는 셋을 각각 무엇이라고 부르는가? ③ (다)의 장비는 사용자마다 계정으로 인증을 받게(프록시 인증) 만들 수 없다. 까닭은 무엇인가? ④ 운영에서 (다)를 "투명 프록시"라고 부를 때의 "투명"은 무엇이 없다는 뜻인가?

   ```text
   (가) 사무실 PC 의 브라우저 설정에 "프록시 서버: proxy.corp.example:3128" 이 적혀 있다.
        브라우저는 바깥 사이트로 가는 요청을 전부 그 주소로 보낸다.
   (나) 쇼핑몰이 www.shop.example 의 DNS 를 자기 장비의 주소로 걸어 두었다.
        그 장비는 요청을 받아 뒤쪽의 앱 서버 여러 대에 나눠 준다.
   (다) 카페의 무선망 라우터가 TCP 80 으로 나가는 패킷의 방향을 옆 장비로 돌린다.
        손님의 노트북에는 아무 설정도 없다.
   ```

2. (예측) 클라이언트가 프록시(`proxy.corp.example:3128`)에 아래 요청을 보냈다. 클라이언트의 DNS로는 `api.partner.example`이 풀리지 않고, 프록시의 DNS로는 풀린다. ① 요청 줄이 원 서버에 직접 보낼 때와 어떻게 다르고, 그렇게 적어야 하는 까닭은 무엇인가? ② 이 요청은 성공하는가, 실패하는가? 그렇게 보는 까닭은 무엇인가? ③ 프록시는 원 서버에 어떤 요청 줄과 `Host`를 보내는가 — 받은 `Host`가 요청 줄의 호스트와 다르다는 점에 주의하라. ④ 원 서버가 보는 상대 주소는 누구의 것이고, 원 서버는 무엇을 보고 중개자를 거쳤음을 알 수 있는가?

   ```text
   GET http://api.partner.example/v1/orders?id=42 HTTP/1.1
   Host: other.partner.example
   Authorization: Bearer 7f3a
   ```

3. (예측) 프록시의 허용 목록에는 `api.partner.example` 하나뿐이다. 프록시는 TLS를 끊어 읽지 않는다. 같은 클라이언트가 아래 네 요청을 프록시를 거쳐 보낸다. ① (가)와 (나)에 대해 프록시가 로그에 남길 수 있는 것을 각각 적어라 — URL의 경로와 쿼리, `Authorization` 헤더, 응답 본문 가운데 무엇이 보이고 무엇이 보이지 않는가? ② (나)에서 프록시가 볼 수 없는 것이 있는데도 프록시가 셀 수 있는 것은 무엇인가? ③ (다)와 (라)는 둘 다 거절된다. 거절이 클라이언트에 닿는 꼴이 어떻게 다른가 — 클라이언트는 각각 HTTP 상태 코드가 있는 응답을 받는가? ④ 앱이 "나가는 호출이 정책으로 거절됐다"를 한 가지 로그로 남기려면 두 꼴을 어떻게 다뤄야 하는가?

   ```text
   (가) http://api.partner.example/v1/orders?id=42      헤더 Authorization: Bearer 7f3a
   (나) https://api.partner.example/v1/orders?id=42     헤더 Authorization: Bearer 7f3a
   (다) http://files.unknown.example/upload
   (라) https://files.unknown.example/upload
   ```

4. (경계) 프록시의 정책이 아래와 같다. 한 클라이언트가 프록시에 아래 요청을 보냈다. ① 프록시는 이 요청에 어떻게 답하고, 그 뒤 이 연결에서 무슨 일이 일어나는가? ② 프록시는 터널로 지나가는 것이 TLS인지 확인하는가? `CONNECT`가 요청하는 것은 정확히 무엇인가? ③ 표준이 예로 드는 위험은 포트 25다. 무엇이 문제가 되는가? ④ 정책에 무엇을 더해야 하는가 — 두 가지를 적어라. 이름 허용 목록이 있는데도 포트를 따로 제한해야 하는 까닭도 적어라.

   ```text
   [프록시의 정책]
   - 허용하는 호스트: git.partner.example, api.partner.example
   - 포트: 제한 없음

   [요청]
   CONNECT git.partner.example:22 HTTP/1.1
   Host: git.partner.example:22
   ```

5. (예측) 원 서버 한 대가 `api.partner.example`과 `drop.partner.example` 두 사이트를 같은 주소 · 같은 인증서로 내준다. 어느 사이트를 내줄지는 HTTP의 `Host` 헤더로 정한다. 프록시의 허용 목록에는 `api.partner.example`만 있다. 클라이언트가 보낸 요청 셋에서, 목적지 이름이 적힌 세 곳의 값은 아래와 같다. 프록시 P1은 `CONNECT`의 대상만 보고, 프록시 P2는 거기에 더해 터널의 첫 TLS 메시지에서 SNI를 읽어 `CONNECT`의 대상과 견준다. 둘 다 TLS를 끊어 읽지 않는다. ① 요청 A · B · C가 P1과 P2에서 각각 통과하는지 적어라. ② P2가 SNI를 복호화 없이 읽을 수 있는 까닭은 무엇인가? ③ 두 프록시 모두가 놓치는 요청은 어느 것이고, 그것을 프록시에서 막으려면 프록시가 무엇을 해야 하는가? 그 대가는 무엇인가? ④ 프록시를 건드리지 않고 원 서버 쪽에서 막는 길은 무엇인가?

   ```text
   요청   CONNECT 의 대상             TLS 의 SNI               HTTP 의 Host
   A      api.partner.example:443     api.partner.example      api.partner.example
   B      api.partner.example:443     drop.partner.example     drop.partner.example
   C      api.partner.example:443     api.partner.example      drop.partner.example
   ```

6. (장애 진단) 컨테이너에 아래 환경 변수 하나만 넣었다. 이 컨테이너에서는 프록시를 거치지 않으면 바깥 이름이 풀리지 않는다. 네 프로그램으로 `http://api.partner.example/`을 호출했더니 결과가 아래와 같았다. ① curl이 실패한 까닭은 무엇인가? 변수를 어떻게 넣어야 하는가? ② Node.js 18의 `fetch`가 실패한 까닭은 curl과 같은가? ③ JDK의 `HttpClient`는 무엇으로 프록시를 알려 줘야 하고, `http://`용 설정만 주면 `https://` 요청은 어떻게 되는가? ④ 이 결과에서 "프록시 변수를 넣었다"와 "나가는 연결이 프록시를 거친다" 사이에 무엇이 빠져 있는가? 변수와 무관하게 거치도록 강제하는 것은 무엇인가?

   ```text
   HTTP_PROXY=http://proxy.corp.example:3128

   curl 8.5                  Could not resolve host: api.partner.example
   Python urllib.request     200
   Go net/http               200
   Node.js 18 fetch          ENOTFOUND
   JDK 21 HttpClient         java.net.ConnectException
   ```

7. (왜) 결제 서버가 밖으로 나가도 되는 곳을 `pay.partner.example`과 `registry.partner.example` 둘로 제한하려 한다. 두 서비스는 CDN 뒤에 있어 IP가 수시로 바뀐다. 세 가지 안이 나왔다. ① (가)가 이 요구에 맞지 않는 까닭은 무엇인가? ② (나)만으로는 통제가 강제되지 않는다. 어떤 프로그램이 통제를 지나치는가? ③ (다)에서 방화벽과 프록시는 각각 무엇을 맡는가? 이름이 평문으로 보이는 자리는 어디인가? ④ (다)의 프록시 자신이 새 위험이 되는 경우를 하나 들고 막는 법을 적어라. ⑤ (다)에서 앱의 DNS 질의는 어떻게 다뤄야 하는가?

   ```text
   (가) 호스트 방화벽의 나가는 규칙에 두 서비스의 지금 IP 를 적고 나머지를 막는다. 프록시는 두지 않는다.
   (나) 포워드 프록시를 세우고 이름 허용 목록에 두 이름을 적는다. 앱에 프록시 환경 변수를 넣는다.
        방화벽의 나가는 규칙은 그대로(모두 허용) 둔다.
   (다) (나)에 더해, 방화벽에서 프록시 프로세스가 아닌 것의 나가는 연결을 전부 막는다.
   ```

8. (장애 진단) CI 러너에서만 빌드가 아래 오류로 실패한다. 개발자 노트북에서는 같은 명령이 된다. 러너의 나가는 연결은 사내 프록시를 거친다. 같은 러너에서 `curl -v`로 본 인증서의 발급자는 `CN=Corp Inspection CA`다. ① 이 프록시는 HTTPS 연결에 무엇을 하고 있는가? 클라이언트가 받은 인증서는 누가 만든 것인가? ② 러너의 OS 신뢰 목록에는 그 CA가 들어 있다. 그런데도 Java 빌드만 실패할 수 있는 까닭은 무엇인가? ③ 급하다고 인증서 검증을 끄면 무엇을 잃는가? ④ 올바른 대처 두 가지를 적어라 — 인증서를 고정(pinning)한 클라이언트가 섞여 있을 때의 대처를 포함하라.

   ```text
   javax.net.ssl.SSLHandshakeException: PKIX path building failed:
     sun.security.provider.certpath.SunCertPathBuilderException:
     unable to find valid certification path to requested target
   ```

9. (연결) 회사가 직원 노트북에 아무 설정도 넣지 않고, 사내 라우터에서 TCP 443으로 나가는 연결을 프록시로 돌려(가로채기) 허용 목록을 적용하려 한다. 프록시는 TLS를 끊어 읽지 않는다. ① 클라이언트 설정으로 프록시를 쓸 때는 프록시가 목적지 이름을 `CONNECT` 요청에서 얻는다. 가로챈 연결에서는 그 요청이 있는가? 프록시는 원래의 목적지 주소를 어떻게 아는가? ② 연결이 TLS 1.3일 때, 클라이언트가 보내는 것 가운데 이 프록시가 목적지 **이름**을 읽을 수 있는 곳은 어디인가? ③ 브라우저가 아래 기능을 켜면 이 통제는 어떻게 되는가? 그때 프록시에 남는 판단 근거는 무엇이고 왜 이름 허용 목록으로 쓰기 어려운가? ④ 표준 문서가 관리되는 기업 환경의 방법으로 드는 것은 무엇인가?

   ```text
   ECH (Encrypted Client Hello, RFC 9849): TLS 진짜 ClientHello 를 서버 쪽의 공개키로 암호화해 바깥 ClientHello 안에 실어 보낸다.
   ```
