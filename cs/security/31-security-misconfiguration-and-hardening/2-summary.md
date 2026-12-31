# security/31-security-misconfiguration-and-hardening — 보안 설정 오류와 하드닝: 기본 계정·열린 관리 포트·디버그 엔드포인트·자세한 에러·보안 헤더·베이스라인 점검 — 정리 (힌트)

## 해결하는 문제

[01-security-principles](../01-security-principles/2-summary.md)은 "모르는 것은 막는다"(fail-safe 기본값)와 최소 권한을 원칙으로 세웠고, [02-threat-modeling](../02-threat-modeling/2-summary.md)은 무엇이 밖에 드러나 있는지 그리는 법을 다뤘다.\
[18-injection](../18-injection/2-summary.md)부터 [23](../23-deserialization-and-parser-attacks/2-summary.md)까지는 **코드가 틀려서** 뚫리는 공격이었다.\
이 글은 코드는 맞는데 **설정이 열어 준** 길을 다룬다. 같은 원칙을 배포된 서버 한 대에 적용하는 운영 편이다.\
뒤로는 실행 설정을 컨테이너에 좁혀 보는 [32-container-and-sandbox-isolation](../32-container-and-sandbox-isolation/2-summary.md)과 들여온 구성 요소를 다루는 [25-supply-chain-security](../25-supply-chain-security/2-summary.md)로 이어진다.

설정 오류는 네 자리에서 생긴다.

```text
   인터넷 ----------------------------------------------+
      |                                                 |
      |  (가) 바뀌지 않은 기본값     기본 계정 · 기본 비밀번호 · 기본으로 켜진 기능
      |  (나) 남아 있는 기능         관리 포트 · 디버그 엔드포인트 · 샘플 앱 · 디렉터리 목록
      |  (다) 새는 정보              스택 트레이스 · 버전 배너 · 설정값
      |  (라) 빠진 지시              브라우저에게 보내는 보안 헤더
      v                                                 |
   [프록시] --> [앱 서버] --> [DB · 캐시 · 관리 도구] <---+  (직접 열려 있으면 프록시를 건너뛴다)
```

- *보안 설정 오류(security misconfiguration)*: 시스템 · 애플리케이션 · 클라우드 서비스가 보안의 관점에서 잘못 설정돼 취약점이 생긴 것(OWASP Top 10:2025 A02의 정의).
- *하드닝(hardening)*: 호스트의 운영체제와 애플리케이션을 설정해 보안 약점을 줄이는 일(NIST SP 800-123 용어집: "Configuring a host's operating system and applications to reduce the host's security weaknesses").
- *공격 표면(attack surface)*: 외부에서 닿을 수 있는 입력 지점 전체([02](../02-threat-modeling/2-summary.md)의 정의). 열린 포트 · 엔드포인트 · 계정이 하나씩 표면을 넓힌다.
- OWASP Top 10:2025에서 이 항목은 2021년의 5위에서 2위로 올랐다. A02 문서는 "100% of the applications tested were found to have some form of misconfiguration"이라고 적고, 평균 발생률 3.00% · 해당 CWE 발견 719,084건을 든다. 소개 글은 까닭을 애플리케이션의 동작 가운데 설정에 달린 몫이 늘고 있어서라고 설명한다.

쉬운 예: 새 사무실에 이사했다.\
출입문 비밀번호는 시공사가 정한 `0000` 그대로다(가). 공사 때 쓰던 뒷문이 잠기지 않은 채 남아 있다(나). 벽에는 배선도와 금고 위치가 적힌 도면이 붙어 있다(다). 방문객에게 "이 문으로만 다니세요"라고 알려 주는 안내판은 달지 않았다(라).\
문과 자물쇠는 멀쩡하다. 고장 난 것은 없는데 누구나 들어온다.

똑같은 구조다.\
프레임워크 · 서버 · 데이터베이스는 설치한 순간의 상태가 개발하기 편한 쪽으로 맞춰져 있는 경우가 있고, 운영에 올리는 쪽이 그것을 닫아야 한다. 닫아야 할 것이 수십 줄의 설정에 흩어져 있어서 한 줄을 놓치기 쉽다.

실무 예:
- 사내용으로 띄운 관리 도구가 모든 주소에서 듣고 있고 계정은 설치 문서에 적힌 값 그대로다(장애 1).
- 모니터링을 붙이려고 Actuator 엔드포인트를 전부 열고 값 가리기까지 풀었더니 설정값이 인증 없이 읽힌다(장애 2).
- 프록시 설정에 한 줄을 더한 뒤 특정 경로에서만 보안 헤더가 빠진다(장애 3).

## 동작·원리

### 1. 네 자리와 공통된 뿌리 — 안전한 상태가 기본값이 아니다

OWASP A02가 드는 조건을 네 자리로 묶으면 아래와 같다.

| 자리 | A02 문서의 조건 | 이 글의 절 |
|---|---|---|
| (가) 바뀌지 않은 기본값 | 기본 계정과 비밀번호가 켜진 채 그대로다 | 2 |
| (나) 남아 있는 기능 | 필요 없는 포트 · 서비스 · 페이지 · 계정 · 테스트 프레임워크가 켜져 있다 | 3 · 4 |
| (다) 새는 정보 | 오류 처리가 스택 트레이스 같은 자세한 메시지를 사용자에게 보인다 | 5 |
| (라) 빠진 지시 | 서버가 보안 헤더를 보내지 않거나 값이 안전하지 않다 | 6 |

네 자리의 뿌리는 하나다. **안전한 상태를 누군가 골라서 켜야 하는 구조**에서는 한 번의 누락이 곧 구멍이 된다.\
반대로 기본값이 닫혀 있으면 누락은 "기능이 안 된다"로 드러나고, 여는 쪽이 이유를 대야 한다. 이것이 01의 fail-safe 기본값이다.\
그래서 방어도 두 갈래다. 제품이 기본값을 닫는 쪽(2 ~ 4절의 Redis · Elasticsearch · Spring Boot 사례)과, 운영자가 닫힌 상태를 글로 적고 기계로 견주는 쪽(7절)이다.

### 2. 기본 계정과 기본 비밀번호 — 모두가 아는 열쇠

- *기본 자격 증명(default credentials)*: 제품이 처음부터 갖고 나오는 계정 · 비밀번호 · 키. CWE-1392는 "The product uses default credentials (such as passwords or cryptographic keys) for potentially critical functionality"로 정의한다.
- 약한 비밀번호는 맞혀야 하지만 기본 비밀번호는 **설치 문서에 적혀 있다**. NIST SP 800-123 4.2.2절은 "Default account names and passwords are commonly known in the attacker community"라고 적는다.
- 같은 절의 권고: 필요 없는 기본 계정은 지우거나 끈다. 남겨야 하는 계정은 이름(가능하면)과 비밀번호를 바꾸고 접근을 좁힌다.
- OWASP A02의 시나리오 1: 운영 서버에 샘플 애플리케이션이 지워지지 않은 채 남아 있고, 그 가운데 하나가 관리 콘솔이며 기본 계정이 그대로다. 공격자는 기본 비밀번호로 로그인해 서버를 넘겨받는다.

제품 쪽에서 기본 자격 증명을 없애는 방법은 셋이고 서로 맞바꿈이 있다.

| 방법 | 얻는 것 | 내는 것 |
|---|---|---|
| 첫 실행 때 값을 정하게 강제한다 | 공통된 값이 아예 없다 | 자동 설치 스크립트가 값을 넣어 줘야 한다 |
| 실행할 때마다 무작위로 만들어 로그에 찍는다 | 손댈 것이 없고 값이 서로 다르다 | 로그를 읽을 수 있는 쪽이 값을 안다. 운영용이 아니다 |
| 인증이 없으면 로컬에서만 받는다 | 밖에서 인증 없이 쓰이지 않는다 | 원격에서 쓰려면 설정을 한 번 더 해야 한다 |

- 둘째의 예: Spring Security를 넣고 사용자를 설정하지 않은 앱을 세 번 띄웠더니 로그의 `Using generated security password:` 줄에 매번 다른 값이 찍혔다(실험, Spring Boot 4.2.1 · Spring Security 7.2.1, 2026-12-31). 같은 로그가 "This generated password is for development use only"라고 덧붙인다.
- 첫째와 둘째 사이의 예: Elasticsearch 8.0의 릴리스 하이라이트는 "Starting in Elasticsearch 8.0, security is enabled and configured by default when you start Elasticsearch for the first time"이라고 적는다. `elastic` 사용자의 비밀번호는 처음 띄울 때 한 번 만들어 터미널에 보여 준다(8.0 문서). 그 전에는 인증 · 인가 · TLS를 운영자가 직접 켜야 했다. 셋째의 예는 3절의 Redis protected mode다.
- 환경마다 다른 값을 쓴다. A02의 예방 항목은 개발 · QA · 운영을 같은 방식으로 설정하되 "with different credentials used in each environment"라고 적는다. 개발 환경의 값이 새도 운영이 함께 열리지 않는다.

### 3. 열린 관리 포트 — 어느 주소에서 듣는가

서버 프로그램은 `listen`할 때 주소를 고른다. 이 선택이 "누가 연결을 시도해 볼 수 있는가"를 정한다.

```text
   듣는 주소               ss -ltn 의 표시         연결을 시도할 수 있는 쪽
   ---------------------  ---------------------  --------------------------------
   루프백만               127.0.0.1:포트          같은 호스트의 프로세스
   특정 인터페이스 하나     <그 주소>:포트          그 네트워크에 닿는 쪽
   전부(와일드카드)         *:포트 · 0.0.0.0:포트   호스트의 어느 인터페이스로든 닿는 쪽
                          · [::]:포트(IPv6만)
```

- 앱 포트는 밖에서 받아야 하지만 **관리용 포트**(DB · 캐시 · 메시지 브로커 · 관리 콘솔 · 컨테이너 데몬의 API)는 그럴 까닭이 없다. 이런 서비스 가운데에는 연결한 쪽을 믿도록 설계된 것이 있어 포트가 열린 것이 곧 권한이 된다.
- Redis 문서: "Redis is designed to be accessed by trusted clients inside trusted environments." Redis 포트는 믿는 클라이언트 말고는 접근하지 못하게 해야 하고, 막지 못하면 "a single `FLUSHALL` command can be used by an external attacker to delete the whole data set". 실제로 밖에 열린 인스턴스가 많아서 3.2.0부터 **protected mode**가 들어갔다 — 기본 설정(모든 인터페이스에서 듣고 비밀번호 없음)으로 뜨면 루프백에서 온 질의에만 답하고 다른 주소에는 설정법을 알리는 오류를 돌려준다. 저장소의 예시 설정 `redis.conf`는 `bind 127.0.0.1 -::1`과 `protected-mode yes`로 시작한다.
- Docker 문서: 데몬을 TCP로 여는 설정에는 "it's possible for remote non-root users to gain root access on the host"라는 경고가 붙어 있다. 기본 포트는 TLS를 쓰면 2376, 아니면 2375다. 데몬의 API가 왜 호스트 root와 같은지는 [32](../32-container-and-sandbox-isolation/2-summary.md)의 장애 1이 다룬다.
- 방화벽은 둘째 층이다. 듣는 주소를 좁히는 것과 방화벽으로 막는 것을 함께 둔다(01의 심층 방어). 방화벽 규칙 하나가 풀려도 루프백에서만 듣는 서비스는 열리지 않는다. SSH처럼 열어 둘 수밖에 없는 관리 포트는 [network/54](../../network/54-ssh-protocol-and-tunnels/2-summary.md)의 "서버 설정 굳히기"가 다룬다.

### 4. 디버그 엔드포인트 — 운영에 남은 개발 도구

- *디버그 엔드포인트*: 개발 · 진단을 위해 앱 안쪽의 상태(설정값 · 메모리 · 스레드 · 요청 경로)를 보여 주거나 바꾸는 HTTP 경로. CWE-489는 "The product is released with debugging code still enabled or active"를 약점으로 정의한다.
- 문제는 이 경로가 **앱과 같은 포트**에 붙는다는 점이다. 앱을 밖에 열면 따라 열린다.

Spring Boot Actuator(4.2.1 문서)는 이 위험을 세 층으로 나눠 기본값을 닫아 둔다.

| 층 | 설정 | 기본값 |
|---|---|---|
| 접근(access) — 엔드포인트가 있는가 | `management.endpoint.<id>.access` | `shutdown`과 `heapdump`만 막혀 있고 나머지는 허용 |
| 노출(exposure) — HTTP로 닿는가 | `management.endpoints.web.exposure.include` | `health`만 |
| 값 가리기(sanitization) | `management.endpoint.env.show-values` 등 | `never` — 값이 `******`로 바뀐다 |

- 문서의 문장: "For security purposes, only the `/health` endpoint is exposed over HTTP by default." 그리고 `include`를 바꾸기 전에 노출할 엔드포인트가 민감한 정보를 담지 않는지, 방화벽 뒤에 있는지, Spring Security 같은 것으로 지켜지는지 확인하라고 적는다.
- 세 층이 따로라서 한 줄로는 전부 열리지 않는다. 설정값이 그대로 나가려면 **노출과 값 가리기 둘을**, 힙 덤프가 나가려면 **접근과 노출 둘을** 풀어야 한다(아래 실험).
- 관리 포트를 따로 둘 수 있다. `management.server.port`로 포트를 나누고 `management.server.address`로 듣는 주소를 정한다. 주소는 포트가 앱 포트와 다를 때만 바꿀 수 있다(같은 문서).

다른 스택도 같은 꼴이다.

- Go의 `net/http/pprof`는 패키지 문서가 말하듯 "typically only imported for the side effect of registering its HTTP handlers"다. import 한 줄이 `DefaultServeMux`에 `/debug/pprof/` 아래 경로를 등록하고, `http.ListenAndServe`에 핸들러로 `nil`을 주면 그 `DefaultServeMux`가 쓰인다(net/http 문서). 그래서 앱의 경로와 같은 포트에 붙는다. 문서의 예는 `localhost:6060`에 따로 연 서버를 쓴다.
- Django의 `DEBUG`는 기본값이 `False`이고 문서는 "Never deploy a site into production with `DEBUG` turned on"이라고 적는다. 켜면 예외가 났을 때 소스 코드 일부 · 지역 변수 · 설정이 담긴 페이지가 나온다.
- Spring Boot devtools는 `spring.web.error.include-stacktrace=always` 같은 개발용 기본값을 넣는다. 패키징한 앱(`java -jar`)에서는 저절로 꺼지고, 문서는 운영에서 강제로 켜는 것을 "security risk"라고 적는다.

### 실험: Actuator의 기본값과 층을 하나씩 푼 뒤

(실험, Ubuntu 24.04.5 · JDK 21.0.5 temurin · Spring Boot 4.2.1(webmvc + actuator) · curl 8.5.0, 2026-12-31 — `application.properties`에 가짜 값 `app.payment.api-key=example-not-a-real-key`를 두고 같은 jar를 설정만 바꿔 띄웠다)

```text
--- (1) 기본값                          로그: Exposing 1 endpoint beneath base path '/actuator'
GET /actuator            -> 링크: self, health, health-path
GET /actuator/env        -> 404
--- (2) exposure.include=* 만 더함       로그: Exposing 12 endpoints beneath base path '/actuator'
GET /actuator/env/app.payment.api-key   -> "value": "******"
--- (3) (2)에 management.endpoint.env.show-values=always 를 더함
GET /actuator            -> 링크: beans, conditions, configprops, env, health, info, loggers,
                            mappings, metrics, sbom, scheduledtasks, threaddump (heapdump 없음)
GET /actuator/env/app.payment.api-key   -> "value": "example-not-a-real-key"
GET /actuator/heapdump   -> 404
--- (4) 기본값에 exposure.include=heapdump · management.endpoint.heapdump.access=unrestricted 를 더함
GET /actuator/heapdump   -> 200 (약 32MB)
```

- 관찰 1: 기본값에서는 `health`만 닿았다. `env`는 접근이 허용돼 있어도 노출되지 않아 404였다.
- 관찰 2: `*`로 노출을 풀어도 값은 가려져 있었다. 그래도 노출된 12개에 `mappings` · `beans` · `configprops`가 들어 있다 — 값이 없어도 앱의 구조를 그리는 데 쓰이는 정보다.
- 관찰 3: 값 가리기까지 풀자 설정값이 인증 없이 그대로 나왔다. 운영에서 이 값은 DB 비밀번호나 API 키다. `heapdump`는 노출을 `*`로 풀어도 접근이 막혀 있어 404였고, 접근까지 푼 (4)에서는 인증 없이 내려받아졌다.
- (2)는 `management.server.port=18081` · `management.server.address=127.0.0.1`을 함께 준 실행이다. 앱 포트의 `/actuator/env`는 404, 관리 포트는 200이었고 `ss -ltn`은 앱 포트를 `*:18080`, 관리 포트를 `[::ffff:127.0.0.1]:18081`로 보여 줬다.

### 실험: import 한 줄이 여는 `/debug/pprof`

(실험, Go 1.27.1 · 리눅스 7.0.0, 2026-12-31 — `/hello` 하나를 가진 서버에 `import _ "net/http/pprof"`를 넣고 `http.ListenAndServe(os.Args[1], nil)`로 띄웠다. 실행 인자에 가짜 값 `--db-password=example-not-a-real-password`를 줬다)

```text
$ ./app :18070 --db-password=example-not-a-real-password &
$ curl -s localhost:18070/debug/pprof/cmdline | tr '\0' ' '
./app :18070 --db-password=example-not-a-real-password
$ ss -ltn | grep 18070
LISTEN 0      4096                    *:18070            *:*
$ ./app 127.0.0.1:18070 &          # 주소만 바꿔 다시 띄움
$ ss -ltn | grep 18070
LISTEN 0      4096            127.0.0.1:18070      0.0.0.0:*
```

- 관찰: 핸들러를 등록하는 코드를 한 줄도 쓰지 않았는데 앱 포트에서 프로세스의 실행 인자가 읽혔다. 인자로 넘긴 비밀값이 그대로 나간다. `/debug/pprof/`도 200이었다.
- 같은 바이너리가 주소 인자 하나로 `*:18070`(전부)과 `127.0.0.1:18070`(루프백)으로 갈렸다. 3절의 표 그대로다.

### 5. 자세한 에러 — 응답은 줄이고 로그에 남긴다

- CWE-209: "The product generates an error message that includes sensitive information about its environment, users, or associated data."
- 스택 트레이스 한 장에는 프레임워크와 버전을 짐작하게 하는 패키지 이름, 소스 파일과 줄 번호, 테이블 이름이 든 예외 메시지가 담긴다. A02의 시나리오 3은 이것이 "component versions that are known to be vulnerable"을 드러낸다고 적는다. 공격자는 이 정보로 [25](../25-supply-chain-security/2-summary.md)의 알려진 취약점 목록과 맞춰 본다.
- 원칙은 **같은 사건을 두 곳에 다르게 적는다**이다. OWASP Error Handling Cheat Sheet는 예상하지 못한 서버 오류에 대해 응답에는 고정된 문구와 참조 번호만, 보호된 로그에는 요청 참조 · 예외 종류 · 스택 트레이스를 남기라고 적는다. 참조 번호가 둘을 잇는다. 로그 쪽의 규칙은 [26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md).
- 한 곳에서 처리한다. 같은 문서는 예상 밖의 예외가 전부 중앙 핸들러 하나에 닿게 하라고 권한다. A02도 "central configuration to intercept excessive error messages"가 없는 것을 조건으로 든다. 핸들러마다 따로 막으면 새 핸들러가 빠진다.
- Spring Boot의 기본값은 닫혀 있다. 4.2.1의 `ErrorProperties`에서 `includeStacktrace` · `includeMessage` · `includeBindingErrors`의 기본값은 `NEVER`다.

(실험, 같은 환경, 2026-12-31 — 컨트롤러가 `IllegalStateException("orders_2026 테이블 조회 실패: id=42")`를 던지게 하고 `GET /orders/42`를 보냈다. 아래는 응답 JSON의 칸을 줄여 옮긴 것이다)

```text
--- 기본값
{"timestamp":"...","status":500,"error":"Internal Server Error","path":"/orders/42"}
--- spring.web.error.include-message=always · include-stacktrace=always
{"timestamp":"...","status":500,"error":"Internal Server Error",
 "message":"orders_2026 테이블 조회 실패: id=42","path":"/orders/42",
 "trace":"java.lang.IllegalStateException: orders_2026 테이블 조회 실패: id=42\n\tat demo.App.order(App.java:17)\n\tat java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)\n ..."}   (trace 48줄)
```

- 관찰: 기본값의 응답에는 상태와 경로만 있다. 두 줄을 켜자 테이블 이름 · 클래스와 줄 번호 · JDK 내부 클래스 이름이 나갔다.
- 버전 배너도 같은 종류의 정보다. nginx의 `server_tokens`는 기본값이 `on`이라 오류 페이지와 `Server` 헤더에 버전을 싣는다. OWASP HTTP Headers Cheat Sheet는 `Server`를 지우거나 뜻 없는 값으로 두고 `X-Powered-By`를 지우라고 권하면서, 공격자에게는 서버를 알아낼 다른 방법도 있다고 덧붙인다. 배너를 지우는 것은 값싼 한 겹이지 패치를 대신하지 않는다.

### 6. 보안 헤더 — 브라우저에게 보내는 지시

브라우저는 서버가 말해 주지 않으면 옛 웹과 호환되는 쪽으로 동작한다. 보안 헤더는 "이 응답은 더 엄격하게 다뤄 달라"는 지시이고, **보내지 않으면 느슨한 쪽이 기본값**이다.

| 헤더 | 지시 | 빠지면 | 본문이 있는 곳 |
|---|---|---|---|
| `Strict-Transport-Security` | 이 호스트는 HTTPS로만 | 다시 들를 때에도 첫 요청이 HTTP로 나가 가로채일 수 있다 | [network/49](../../network/49-what-happens-when-url/2-summary.md) |
| `Content-Security-Policy: frame-ancestors` | 이 페이지를 담을 수 있는 출처 | 남의 페이지가 프레임에 담아 클릭을 가로챈다 | 이 절 |
| `X-Content-Type-Options: nosniff` | `Content-Type`을 그대로 믿어라 | 스크립트가 아닌 응답이 스크립트로 실행될 수 있다 | 이 절 |
| `Content-Security-Policy`의 나머지 | 스크립트 · 자원의 출처 | 주입된 스크립트가 제한 없이 돈다 | [19-xss-and-csp](../19-xss-and-csp/2-summary.md) |
| `Set-Cookie`의 속성 | 쿠키를 언제 보내나 | 세션 쿠키가 새거나 딸려 간다 | [11](../11-sessions-and-cookie-security/2-summary.md) · [20](../20-csrf-and-samesite/2-summary.md) |

**HSTS(HTTP Strict Transport Security, RFC 6797)** — 정의와 브라우저의 동작은 network/49가 다뤘다. 여기서는 설정을 정할 때의 결정만 본다.

- `max-age`(필수)는 브라우저가 이 호스트를 HTTPS 전용으로 기억하는 초 수다. 받을 때마다 갱신된다(6.1.1 · 11.2절). `max-age=0`은 기억을 지우라는 뜻이다.
- `includeSubDomains`는 정책을 하위 도메인 전부로 넓힌다(6.1.2절). HTTPS가 준비되지 않은 하위 도메인이 하나라도 있으면 그 브라우저에서 접속이 끊긴다(장애 4). 인증서도 같은 위험이다 — OWASP HTTP Headers Cheat Sheet는 `max-age`가 긴데 인증서가 만료되거나 폐기되면 정상 사용자가 기간이 끝날 때까지 접속하지 못할 수 있다고 적는다.
- HTTP 응답에 실린 HSTS 헤더는 효력이 없다. 서버는 평문 응답에 이 헤더를 넣으면 안 되고(7.2절 "MUST NOT"), 브라우저는 평문으로 받은 것을 무시해야 한다(8.1절). 그래서 처음 한 번은 보호되지 않는다(14.6절 "Bootstrap MITM Vulnerability"). 이 틈을 메우는 것이 브라우저에 미리 넣어 두는 **preload 목록**이다(12.3절).
- preload의 조건(hstspreload.org): 유효한 인증서, 같은 호스트에서 HTTP를 HTTPS로 리디렉션(80번 포트를 열고 있다면), 하위 도메인 전부를 HTTPS로 제공, 헤더에 `max-age` 31536000초(1년) 이상 · `includeSubDomains` · `preload`. 내부용 하위 도메인에도 적용되고, 새 항목이 안정 버전에 닿는 데 "several months"가 걸리며, 빼는 일은 "slow and painful"이라고 적혀 있다. 같은 글은 `max-age`를 조금씩 올리라고 권하고, HSTS를 켜 주는 도구가 `preload`를 기본값으로 넣지 말라고 요청한다.

**`frame-ancestors`(CSP Level 3, 2026-12-08 Working Draft 6.4.2절)** — 클릭재킹을 막는다.

- *클릭재킹(clickjacking)*: 공격자의 페이지가 피해 사이트를 보이지 않는 프레임에 담고 그 위에 미끼를 겹쳐, 사용자의 클릭이 피해 사이트의 버튼에 떨어지게 하는 공격. 명세는 UI Redressing이라 부른다.
- 명세: "The frame-ancestors directive restricts the URLs which can embed the resource using frame, iframe, object, or embed." `'none'`은 아무도 담지 못하게, `'self'`는 같은 출처만 담게 한다.
- 두 가지 함정이 명세에 적혀 있다. 이 지시어는 `default-src`로 넘어가지 않는다 — "a policy that declares `default-src 'none'` will still allow the resource to be embedded by anyone". 그리고 `<meta>` 요소로 준 정책에서는 무시된다. HTTP 헤더로 보내야 한다.
- 옛 헤더 `X-Frame-Options`(RFC 7034, 2013-10, Informational)의 `DENY`는 `'none'`, `SAMEORIGIN`은 `'self'`와 대략 같다. 둘이 함께 오면 enforce 상태의 `frame-ancestors`가 이기고 `X-Frame-Options`는 무시된다(6.4.2.2절). 옛 브라우저를 위해 둘을 함께 보내되 뜻을 같게 맞춘다.

**`X-Content-Type-Options: nosniff`(Fetch 표준 3.6절)** — 이 헤더가 있으면 브라우저는 스크립트로 쓰려는 응답의 MIME 타입이 JavaScript가 아닐 때, 스타일로 쓰려는 응답이 `text/css`가 아닐 때 응답을 막는다. 사용자가 올린 파일을 내려주는 서비스에서 `text/plain`으로 내려가는 파일이 스크립트로 실행되는 길을 닫는다. `image/*` · `audio/*` · `video/*` · `text/csv`는 이 헤더가 없어도 스크립트로는 막힌다(같은 표준).

### 실험: Spring Security의 기본 헤더와 프록시 뒤의 HSTS

(실험, 같은 환경 · Spring Boot 4.2.1 · Spring Security 7.2.1 · 내장 Tomcat 11.0.30, 2026-12-31 — `anyRequest().permitAll()`만 둔 앱에 `curl -s -D -`로 응답 헤더를 받았다. `Date`와 본문 헤더는 뺐다)

```text
--- 평문 HTTP 요청
X-Content-Type-Options: nosniff
X-XSS-Protection: 0
Cache-Control: no-cache, no-store, max-age=0, must-revalidate
Pragma: no-cache
Expires: 0
X-Frame-Options: DENY
--- 같은 앱에 X-Forwarded-Proto: https 를 붙여 요청 (전달 헤더 설정은 기본값)
(Strict-Transport-Security 없음)
--- server.request.header.forwarded.strategy=web-server 로 띄우고 X-Forwarded-Proto: https
Strict-Transport-Security: max-age=31536000 ; includeSubDomains
```

- 관찰 1: 라이브러리를 넣은 것만으로 헤더 여섯이 붙었다. Spring Security 문서의 "Default Security HTTP Response Headers" 목록에서 HSTS를 뺀 것과 같다. 프레임워크가 (라)의 자리를 기본값으로 닫아 준 예다.
- 관찰 2: HSTS는 평문 요청에 붙지 않았다. 문서도 "Strict-Transport-Security is added only on HTTPS requests"라고 적고, RFC 6797 7.2절과 맞는다.
- 관찰 3: 프록시가 TLS를 끝내고 앱에는 평문으로 넘기면 앱은 요청을 HTTP로 본다. 전달 헤더를 읽도록 설정하기 전에는 `X-Forwarded-Proto`를 보내도 HSTS가 나가지 않았다(장애 5). Spring Boot 문서에 따르면 이 설정의 기본값은 지원하는 클라우드 플랫폼 밖에서는 `none`이다.

### 7. 하드닝 베이스라인 — 닫힌 상태를 적고 기계로 견준다

- *베이스라인(baseline)*: "이 종류의 서버는 이렇게 설정돼 있어야 한다"를 항목으로 적은 기준 문서. 실제 설정을 여기에 견주어 다른 곳을 찾는다.
- 직접 다 쓰지 않는다. NIST SP 800-123 4.2절은 운영체제 하드닝의 뼈대를 셋으로 든다 — 필요 없는 서비스 · 애플리케이션 · 네트워크 프로토콜 제거, 사용자 인증 설정, 자원 제어 설정. 4.2.1절은 가능하면 최소 구성으로 설치한 뒤 필요한 것을 더하라고 권한다. 지우는 스크립트가 완전하지 않으므로 "it is better not to install unnecessary services"라는 것이 까닭이다.
- *CIS Benchmarks*: 제품별 보안 설정 권고 모음. CIS의 설명으로는 전문가들의 합의 과정으로 만들고 PDF는 무료로 받을 수 있다. 권고마다 프로필이 붙는다.
  - Level 1은 빠르게 적용할 수 있고 성능에 큰 영향을 주지 않게 설계된 기본 권고다. 쓸모를 해치지 않으면서 공격 표면을 줄이는 것이 목적이다. Level 2는 보안이 가장 중요한 환경을 위한 심층 방어이고, 주의 없이 적용하면 조직에 나쁜 영향을 줄 수 있다고 CIS가 스스로 적는다.
- 베이스라인의 값은 **견주기를 자동으로 돌릴 때** 생긴다. A02의 예방 항목은 "An automated process to verify the effectiveness of the configurations and settings in all environments"를 들고, 자동이 아니면 적어도 해마다 손으로 확인하라고 적는다. 사람이 한 번 닫은 설정은 다음 변경에서 다시 열린다.
- 프레임워크가 주는 점검 도구가 있으면 먼저 쓴다. Django는 `manage.py check --deploy`가 배포 점검표의 일부를 자동으로 본다. 설정을 코드로 두면 베이스라인과 실제를 같은 저장소에서 견줄 수 있다. 설정 변경을 안전하게 내보내는 절차는 [reliability/56-configuration-change-safety](../../reliability/56-configuration-change-safety/2-summary.md), 설정을 환경과 나누는 법은 [software-design/48](../../software-design/48-configuration-and-12factor/2-summary.md).

### 실험: 베이스라인 점검 스크립트가 두 앱을 가른다

(실험, 같은 환경 · sh · curl 8.5.0, 2026-12-31 — 응답 헤더 둘과 "200이면 안 되는 경로" 셋을 보는 스크립트를 두 앱에 돌렸다. 18080은 4절의 앱에 `exposure.include=*`를 준 것, 18090은 6절의 Spring Security 앱이다. 스크립트는 적용 5에 있다)

```text
$ ./check-baseline.sh http://localhost:18080; echo "exit=$?"
FAIL  X-Content-Type-Options (없거나 기준과 다름)
FAIL  X-Frame-Options (없거나 기준과 다름)
FAIL  /actuator/env 가 열려 있음 (200)
PASS  /actuator/heapdump 닫힘 (404)
PASS  /debug/pprof/ 닫힘 (404)
exit=1
$ ./check-baseline.sh http://localhost:18090; echo "exit=$?"
PASS  X-Content-Type-Options
PASS  X-Frame-Options
PASS  /actuator/env 닫힘 (404)
PASS  /actuator/heapdump 닫힘 (404)
PASS  /debug/pprof/ 닫힘 (404)
exit=0
```

- 관찰: 스무 줄쯤 되는 스크립트가 열린 엔드포인트와 빠진 헤더를 종료 코드로 알렸다. 파이프라인은 이 코드로 배포를 멈출 수 있다.
- 한계 1: 스크립트는 적어 둔 항목만 본다. 목록에 없는 경로와 포트는 통과한다.
- 한계 2: 이 실행은 같은 호스트에서 요청했다. 밖에서 닿는지는 밖에서 돌려야 알 수 있다(장애 6).
- 한계 3: 둘째 앱의 `/actuator/env`가 닫혀 있던 것은 Actuator를 넣지 않았기 때문이다. "닫힘"은 지금의 상태일 뿐 다음 변경을 막아 주지 않으므로 변경마다 다시 돌린다.

## 쓰이는 자료구조·알고리즘

- **허용 목록(집합)** — `exposure.include`는 노출할 엔드포인트 ID의 집합이고, 요청마다 "이 ID가 집합에 있는가"를 본다. `*`는 집합을 전체로 바꾼다. 포함 검사는 [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md)의 해시 집합이다.
- **계층 설정의 상속** — nginx의 `http` → `server` → `location`은 트리이고, 지시어는 가까운 조상의 값을 물려받는다. `add_header`는 "현재 수준에 하나라도 있으면 조상의 것을 전부 버린다"는 규칙이라 장애 3이 생긴다.
- **만료 시각이 붙은 캐시** — 브라우저의 HSTS 목록은 호스트 이름을 키로, `max-age`로 계산한 만료 시각을 값으로 갖는다. [network/49](../../network/49-what-happens-when-url/2-summary.md)가 같은 꼴(키로 찾고 시간이 지나면 버린다)로 설명한다.
- **집합의 차** — 베이스라인 점검은 "있어야 하는 것 − 실제로 있는 것"과 "실제로 열린 것 − 열려도 되는 것"을 구하는 일이다. 앞의 차는 빠진 지시이고 뒤의 차는 남아 있는 기능이다.

## 적용 — 풀어나가는 법

### 1. 순서 — 밖에서 보이는 것부터 센다

1. **듣는 포트를 센다.** 호스트에서 `ss -ltn`으로 주소와 포트를 뽑고, 줄마다 "밖에서 받아야 하는가"를 적는다. 아니라고 적은 줄이 `*` · `0.0.0.0` · `[::]`이면 고칠 것이다.
2. **밖에서 응답을 받아 본다.** 앱의 주소로 헤더와 알려진 디버그 경로를 요청한다(2절의 명령).
3. **기본값을 닫는다.** 기본 계정 → 관리 포트의 주소 → 디버그 엔드포인트 → 에러 응답 → 헤더의 차례다. 앞의 것일수록 뚫렸을 때 피해가 크다.
4. **닫은 상태를 베이스라인으로 적고 점검을 자동으로 돌린다**(5절).
5. **깨진 것은 층으로 가른다.** 헤더가 빠졌으면 앱이 안 보냈는지 프록시가 버렸는지부터 본다(장애 3 · 5).

### 2. 듣는 주소와 응답을 읽는다

```bash
ss -ltn                                   # Local Address:Port 칸이 * · 0.0.0.0 · [::] 이면 전부에서 듣는다
curl -s -D - -o /dev/null https://app.example/            # 응답 헤더만
curl -s -o /dev/null -w '%{http_code}\n' https://app.example/actuator/env    # /debug/pprof/ 등 알려진 경로마다
```

- 헤더는 경로마다 따로 본다. 정적 파일 · API · 오류 응답이 서로 다른 `location`에서 나가면 헤더도 다를 수 있다.

### 3. Spring Boot 운영 설정의 꼴

```yaml
# application-prod.yml — 속성 이름은 Spring Boot 4.2.1 기준(4 · 5절 실험에서 쓴 것과 같다)
management:
  server:
    port: 8081            # 앱 포트와 나눈다
    address: "127.0.0.1"  # 같은 호스트의 수집기만 닿는다
  endpoints:
    web:
      exposure:
        include: "health,info,metrics"   # "*" 를 쓰지 않는다
  endpoint:
    env:
      show-values: never
spring:
  web:
    error:
      include-stacktrace: never
      include-message: never
```

- 기본값과 같은 줄(`never`)을 굳이 적는 까닭은 공용 설정 파일(`application.yml`)이 다른 값을 넣었을 때 운영 프로필이 이기게 하려는 것이다. 환경 변수와 명령줄 인자는 프로필 파일보다 우선하므로 이 줄로 막지 못한다 — `SPRING_WEB_ERROR_INCLUDEMESSAGE=always`를 주면 프로필에 `never`가 있어도 메시지가 나갔다(실험, 2026-12-31). 그래서 응답을 밖에서 보는 점검(5절)이 따로 필요하다. 예외 응답은 `@RestControllerAdvice` 하나에서 고정 문구와 참조 번호로 바꾸고, 예외 자체는 로그에 남긴다(5절).

### 4. 프록시에서 헤더를 붙일 때

```nginx
# 예시 — 443과 인증서는 돌리지 않았다. 상속 · always · merge 는 평문 포트에서 돌려 확인했다(장애 3)
server {
    listen 443 ssl;
    server_tokens off;
    add_header Strict-Transport-Security "max-age=86400" always;   # 짧게 시작해 올린다
    add_header X-Content-Type-Options "nosniff" always;
    add_header Content-Security-Policy "frame-ancestors 'none'" always;
    add_header X-Frame-Options "DENY" always;

    location /api/ {
        add_header_inherit merge;          # 1.29.3부터. 없으면 아래 한 줄이 위의 넷을 지운다
        add_header Cache-Control "no-store" always;
        proxy_pass http://127.0.0.1:8080;
    }
}
```

- `always`가 없으면 `add_header`는 200 · 301 · 304 같은 정해진 상태 코드에만 헤더를 붙인다(nginx 문서). 4xx · 5xx 오류 페이지에서 헤더가 빠진다.
- 헤더는 한 층에서만 붙인다. 앱과 프록시가 같은 헤더를 각자 붙이면 응답에 두 벌이 실리고 값이 다를 수 있다(OWASP HTTP Headers Cheat Sheet). 프록시가 맡는다면 `proxy_hide_header`로 앱의 것을 지운다.

### 5. 베이스라인을 파이프라인에 넣는다

```bash
#!/bin/sh
# check-baseline.sh <기준 주소> — 7절 실험에서 돌린 스크립트
base="$1"; fail=0
headers=$(curl -s -D - -o /dev/null "$base/")
need() {  # need <이름> <정규식>
  if printf '%s' "$headers" | grep -qiE "^$1: *$2"; then echo "PASS  $1"
  else echo "FAIL  $1 (없거나 기준과 다름)"; fail=1; fi
}
closed() {  # closed <경로> — 200 이면 실패
  code=$(curl -s -o /dev/null -w '%{http_code}' "$base$1")
  if [ "$code" = 200 ]; then echo "FAIL  $1 가 열려 있음 ($code)"; fail=1
  else echo "PASS  $1 닫힘 ($code)"; fi
}
need X-Content-Type-Options nosniff
need X-Frame-Options '(DENY|SAMEORIGIN)'
closed /actuator/env
closed /actuator/heapdump
closed /debug/pprof/
exit $fail
```

- 배포 뒤 단계에서 **밖의 주소로** 돌리고, 실패하면 배포를 되돌린다. 항목은 사고와 변경에서 자란다. 새 관리 도구를 들이면 그 경로와 포트를 목록에 더한다.
- 호스트와 제품의 설정은 CIS Benchmarks의 Level 1을 출발점으로 삼고, 적용하지 않는 항목은 까닭과 함께 적는다. 까닭 없는 예외가 쌓이면 베이스라인이 실제를 따라가는 문서가 된다.

## 장애 시나리오와 대처

### 1. 관리 콘솔이 기본 비밀번호로 열려 있다

- **현상**: 관리 도구에 낯선 계정이 생기고 설정이 바뀌어 있다.
- **보이는 형태**: 접근 로그에 사내 대역이 아닌 주소의 로그인 성공. 계정은 설치 문서의 기본 이름이다. `ss -ltn`에 그 포트가 `*`로 보인다.
- **원인**: (가)와 (나)가 겹쳤다. 기본 자격 증명이 그대로였고 포트가 모든 주소에서 들었다. 둘 가운데 하나만 닫혀 있었어도 이 길은 없었다.
- **대처**: 기본 계정을 끄거나 비밀번호를 바꾼다. 듣는 주소를 루프백이나 내부 인터페이스로 좁히고 방화벽을 둘째 층으로 둔다. 이미 로그인된 흔적이 있으면 그 도구가 가진 자격 증명을 전부 바꾼다.

### 2. 전부 연 Actuator에서 설정값이 나간다

- **현상**: 밖의 누군가가 DB 접속 정보나 API 키를 알고 있다.
- **보이는 형태**: 접근 로그에 `/actuator/env` · `/actuator/configprops` · `/actuator/heapdump`의 200 응답. 설정에 `exposure.include: "*"`와 `show-values: always`, 또는 `heapdump`의 접근을 푼 줄이 있다.
- **원인**: 모니터링을 붙이면서 노출을 전부 풀고 값 가리기나 `heapdump`의 접근까지 풀었다. 엔드포인트가 앱 포트에 붙어 있어 앱과 함께 밖에 열렸다. 힙 덤프는 값 가리기와 상관없이 메모리의 값을 통째로 담는다.
- **대처**: 노출을 필요한 ID로 좁히고 값 가리기를 되돌린다. 관리 포트를 나눠 루프백이나 내부 주소에서만 듣게 한다. 나간 값은 새 값으로 바꾼다 — 닫는 것으로는 이미 읽힌 값이 돌아오지 않는다.

### 3. `location`에 `add_header` 한 줄을 더했더니 보안 헤더가 사라졌다

- **현상**: 점검 도구가 `/api/` 아래에서만 HSTS와 `nosniff`가 없다고 알린다. 첫 화면은 정상이다.
- **보이는 형태**: `curl -s -D -`로 `/`와 `/api/`를 받으면 헤더 목록이 다르다. 설정 변경 이력에는 `location /api/`에 캐시 헤더를 더한 줄뿐이다.
- **원인**: nginx의 `add_header`는 현재 수준에 `add_header`가 하나도 없을 때에만 앞 수준의 것을 물려받는다. 한 줄을 더하는 순간 `server`의 헤더 전부가 그 `location`에서 빠진다. 이것과 따로, `always`가 없는 `add_header`는 200 · 301 · 304 같은 정해진 상태 코드에만 붙으므로 404 같은 오류 응답에서는 어느 수준에서든 빠진다. nginx 1.28.3에서 이 꼴의 설정을 돌리니 `/`의 200에는 셋이 다 있고 `/`의 404와 `/api/`의 200에는 하나도 없었다(실험, 2026-12-31).
- **대처**: 보안 헤더를 파일 하나에 모아 `include`하거나 그 `location`에 다시 적는다. nginx 1.29.3부터는 `add_header_inherit merge;`로 앞 수준의 값을 이어 붙일 수 있다(1.30.9에서 `always`와 함께 돌리니 `/api/`의 200과 404에 셋이 다 있었다). 헤더 점검을 경로마다 돌린다.

### 4. `includeSubDomains`를 켰더니 내부 하위 도메인이 열리지 않는다

- **현상**: 본 사이트에 한 번 들어갔던 브라우저에서 사내 도구(`http://tool.corp.example`)가 열리지 않는다. 처음 쓰는 브라우저에서는 된다.
- **보이는 형태**: 브라우저가 주소를 `https://`로 바꾸고 연결 실패나 인증서 오류를 낸다. 그 도구의 HTTP 접근 로그에는 요청이 없다.
- **원인**: 상위 도메인의 응답이 `includeSubDomains`를 실었고, 브라우저가 하위 도메인 전부를 HTTPS 전용으로 기억했다. 그 도구는 HTTP만 받는다.
- **대처**: 하위 도메인을 전부 HTTPS로 올리는 것이 바른 해결이다. 급하면 상위 도메인에서 `includeSubDomains` 없이 다시 보내 브라우저의 기억을 갱신하게 한다(RFC 6797 8.1절 — 값이 다르면 갱신한다). 사용자가 그 응답을 다시 받아야 풀리고, preload까지 했다면 목록에서 빠지는 데 몇 달이 걸린다. 그래서 `max-age`는 짧게 시작하고 하위 도메인을 다 센 뒤에 넓힌다.

### 5. TLS를 프록시에서 끝냈더니 앱의 HSTS가 나가지 않는다

- **현상**: 앱 단독으로 HTTPS를 받던 때에는 있던 `Strict-Transport-Security`가 프록시 뒤로 옮긴 뒤 사라졌다.
- **보이는 형태**: 밖에서 받은 응답에 `nosniff` · `X-Frame-Options`는 있는데 HSTS만 없다.
- **원인**: 프록시가 앱에 평문으로 넘기므로 앱은 요청을 HTTP로 본다. Spring Security는 HTTPS 요청에만 HSTS를 붙인다(6절의 실험).
- **대처**: 둘 가운데 하나를 고른다. 프록시가 HSTS를 붙이거나, 앱이 전달 헤더를 읽게 하고(`server.request.header.forwarded.strategy`) 프록시가 `X-Forwarded-Proto`를 보내게 한다. 뒤의 것은 앱이 믿는 프록시의 범위를 좁혀 둬야 한다 — 누구나 그 헤더를 보낼 수 있으면 클라이언트가 스킴을 속인다.

### 6. 점검은 통과했는데 밖에서는 열려 있다

- **현상**: 파이프라인의 베이스라인 점검이 초록인데 외부 점검에서 디버그 경로가 열려 있다고 나온다.
- **보이는 형태**: 점검 로그의 대상 주소가 `localhost`이거나 내부 주소다. 밖의 주소로 같은 요청을 보내면 결과가 다르다.
- **원인**: 점검이 공격자와 다른 자리에서 돌았다. 내부 주소로는 프록시를 건너뛰므로 프록시가 붙이는 헤더와 막는 경로를 보지 못하고, 다른 포트나 다른 가상 호스트는 아예 보지 않았다.
- **대처**: 같은 점검을 밖의 주소로 한 번 더 돌린다. 포트는 호스트의 `ss -ltn`과 밖에서의 연결 시도를 둘 다 본다. 점검 항목에 "어디에서 돌렸나"를 적는다.

## 핵심 문장

- 보안 설정 오류는 코드가 아니라 설정이 연 길이다. 바뀌지 않은 기본값 · 남아 있는 기능 · 새는 정보 · 빠진 지시의 네 자리에서 생긴다.
- 기본 자격 증명은 설치 문서에 적혀 있어 맞힐 필요가 없다. 없애는 길은 첫 실행 때 정하게 하기 · 무작위로 만들기 · 인증 없으면 로컬만 받기다.
- 관리 포트와 디버그 엔드포인트는 "닿으면 믿는" 기능이다. 듣는 주소와 포트를 앱과 나누는 것이 첫째 방어다.
- 오류는 응답에는 고정 문구와 참조 번호만, 로그에는 전부를 남긴다. 한 곳의 핸들러가 맡아야 새 경로가 빠지지 않는다.
- 보안 헤더는 보내지 않으면 느슨한 쪽이 기본값이다. HSTS의 `includeSubDomains`와 preload는 되돌리기 어려우므로 짧은 `max-age`부터 올린다.
- 하드닝은 한 번의 작업이 아니다. 닫힌 상태를 베이스라인으로 적고, 공격자의 자리에서 자동으로 견줘야 다음 변경이 다시 열지 못한다.

## 관련 주제·근거

- 선행
  - [01-security-principles](../01-security-principles/2-summary.md) — fail-safe 기본값 · 최소 권한 · 심층 방어
  - [02-threat-modeling](../02-threat-modeling/2-summary.md) — 밖에 드러난 것을 그리는 법
- 후속 · 연결
  - [32-container-and-sandbox-isolation](../32-container-and-sandbox-isolation/2-summary.md) — 컨테이너의 실행 설정 · Docker 소켓
  - [25-supply-chain-security](../25-supply-chain-security/2-summary.md) — 드러난 버전과 알려진 취약점
  - [19-xss-and-csp](../19-xss-and-csp/2-summary.md) — CSP의 나머지 지시어 · [11-sessions-and-cookie-security](../11-sessions-and-cookie-security/2-summary.md) · [20-csrf-and-samesite](../20-csrf-and-samesite/2-summary.md) · [21-same-origin-and-cors](../21-same-origin-and-cors/2-summary.md) — 쿠키 속성 · CORS 설정
  - [26-security-logging-and-audit](../26-security-logging-and-audit/2-summary.md) — 오류의 자세한 내용이 가는 곳 · [30-security-incidents](../30-security-incidents/2-summary.md) — 설정 오류가 끼어 있던 실사건(Capital One 2019)
  - [network/49-what-happens-when-url](../../network/49-what-happens-when-url/2-summary.md) — HSTS의 정의와 브라우저 동작
  - [network/54-ssh-protocol-and-tunnels](../../network/54-ssh-protocol-and-tunnels/2-summary.md) — SSH 서버 설정 굳히기 · [network/46-load-balancers-and-proxies](../../network/46-load-balancers-and-proxies/2-summary.md) — TLS를 끝내는 프록시와 전달 헤더
  - [reliability/56-configuration-change-safety](../../reliability/56-configuration-change-safety/2-summary.md) · [software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md) — 설정의 변경과 관리 · [engineering-practice/15-security-standards](../../engineering-practice/15-security-standards/2-summary.md) — OWASP Top 10을 기준으로 쓰는 법 · [os/40-users-permissions-and-capabilities](../../os/40-users-permissions-and-capabilities/2-summary.md) — 호스트의 계정과 권한
- OWASP
  - Top 10:2025 A02 Security Misconfiguration — 정의 · 조건 · 예방 · 시나리오 · 수치(2026-12-31에 받음) <https://owasp.org/Top10/2025/A02_2025-Security_Misconfiguration/> · 소개 글(5위에서 2위로) <https://owasp.org/Top10/2025/0x00_2025-Introduction/>
  - API Security Top 10 2023 API8 Security Misconfiguration <https://owasp.org/API-Security/editions/2023/en/0xa8-security-misconfiguration/>
  - HTTP Headers Cheat Sheet(`Server` · `X-Powered-By` · nginx `add_header`의 상속과 두 벌) <https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html> · Error Handling Cheat Sheet <https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html> · CWE — CWE-1392 Use of Default Credentials <https://cwe.mitre.org/data/definitions/1392.html> · CWE-489 Active Debug Code <https://cwe.mitre.org/data/definitions/489.html> · CWE-209 <https://cwe.mitre.org/data/definitions/209.html>
- NIST SP 800-123 "Guide to General Server Security"(2008-07) 4.2 · 4.2.1 · 4.2.2절 · 용어집 <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-123.pdf> · CIS Benchmarks FAQ — 합의 과정 · Level 1 · Level 2 프로필 <https://www.cisecurity.org/cis-benchmarks/cis-benchmarks-faq>
- 표준
  - RFC 6797 HSTS — 6.1.1 · 6.1.2 · 7.2 · 8.1 · 11.2 · 12.3 · 14.6절 <https://www.rfc-editor.org/rfc/rfc6797> · preload 제출 조건 <https://hstspreload.org/>
  - CSP Level 3(W3C Working Draft 2026-12-08) 6.4.2절 `frame-ancestors` · 6.4.2.2절 <https://www.w3.org/TR/CSP3/> · RFC 7034 `X-Frame-Options` <https://www.rfc-editor.org/rfc/rfc7034> · Fetch 표준 3.6절 `X-Content-Type-Options` <https://fetch.spec.whatwg.org/#x-content-type-options-header>
- Spring(Boot 4.2.1 태그의 문서와 소스)
  - Actuator Endpoints — 접근 · 노출 · 값 가리기의 기본값 <https://docs.spring.io/spring-boot/reference/actuator/endpoints.html> · 관리 포트와 주소 <https://docs.spring.io/spring-boot/reference/actuator/monitoring.html>
  - `ErrorProperties`(기본값 `NEVER`) · devtools의 `spring-devtools.properties` <https://github.com/spring-projects/spring-boot/tree/v4.2.1> · "Running Behind a Front-end Proxy Server" <https://docs.spring.io/spring-boot/how-to/webserver.html> · 설정의 우선순위(환경 변수가 프로필 파일을 이긴다) <https://docs.spring.io/spring-boot/reference/features/external-config.html> · Spring Security "Security HTTP Response Headers"(기본 헤더 · HSTS는 HTTPS 요청에만) <https://docs.spring.io/spring-security/reference/features/exploits/headers.html>
- 다른 제품의 문서
  - Redis security(protected mode, 3.2.0부터) <https://redis.io/docs/latest/operate/oss_and_stack/management/security/> · `redis.conf` <https://github.com/redis/redis/blob/unstable/redis.conf> · Docker "Configure remote access for Docker daemon" · "Protect the Docker daemon socket" <https://docs.docker.com/engine/daemon/remote-access/>
  - Elasticsearch 8.0 release highlights <https://www.elastic.co/guide/en/elasticsearch/reference/8.0/release-highlights.html> · 처음 띄울 때 만드는 비밀번호 <https://www.elastic.co/guide/en/elasticsearch/reference/8.0/configuring-stack-security.html> · Go `net/http/pprof` 패키지 문서와 소스(go1.27.1) <https://pkg.go.dev/net/http/pprof>
  - Django settings `DEBUG` · Deployment checklist(`check --deploy`) <https://docs.djangoproject.com/en/stable/howto/deployment/checklist/>
  - nginx `add_header` · `add_header_inherit`(1.29.3) <https://nginx.org/en/docs/http/ngx_http_headers_module.html> · `server_tokens` <https://nginx.org/en/docs/http/ngx_http_core_module.html#server_tokens>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · Go 1.27.1 · curl 8.5.0, 2026-12-31)
  - Spring Boot 4.2.1 Actuator: 기본값 · `exposure.include=*` · `show-values=always`의 세 단계, `heapdump`의 접근과 노출을 푼 실행, 관리 포트를 루프백으로 나눈 실행. 같은 앱의 오류 응답: 기본값과 `include-message` · `include-stacktrace=always`, 운영 프로필의 `never`를 환경 변수가 이기는 것
  - Go `net/http/pprof`: import만으로 `/debug/pprof/cmdline`이 열림, 듣는 주소에 따른 `ss -ltn` 표시
  - Spring Security 7.2.1: 기본 헤더 여섯, HSTS가 평문 요청에 없음, 전달 헤더 설정 뒤 `X-Forwarded-Proto: https`에서 나타남, 생성된 비밀번호가 실행마다 다름
  - 베이스라인 점검 스크립트를 두 앱에 돌린 결과
  - nginx 1.28.3 · 1.30.9(소스에서 빌드, 평문 포트): `add_header`의 상속 · `always` · `add_header_inherit merge`
  - 돌리지 않은 것: nginx의 TLS 설정 · Redis · Docker 데몬 · Django · 브라우저에서의 HSTS · 프레임 동작
