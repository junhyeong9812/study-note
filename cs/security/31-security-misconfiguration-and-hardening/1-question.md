# security/31-security-misconfiguration-and-hardening — 질문

## 질문

1. (왜) 코드에는 결함이 없는데 서버가 뚫리는 길을 보안 설정 오류라고 부른다. 이 오류가 생기는 자리 넷을 들고, 넷에 공통된 뿌리가 무엇인지 설명하라. 그 뿌리를 제품을 만드는 쪽과 운영하는 쪽은 각각 무엇으로 막는가?
2. (왜) 설치할 때 정해져 나오는 계정과 비밀번호는 "사용자가 고른 약한 비밀번호"와 무엇이 달라서 더 위험한가? 제품이 그런 값을 갖고 나오지 않게 하는 방법 셋을 들고, 방법마다 무엇을 얻고 무엇을 내는지 적어라.
3. (예측) 아래 Go 프로그램을 `./app :18070 --db-password=example-not-a-real-password`로 띄운 뒤 `curl -s localhost:18070/debug/pprof/cmdline`을 보내면 무엇이 돌아오는가? 코드에 그 경로를 등록한 줄이 없는데 왜 그런가? `ss -ltn`에서 이 포트의 주소 칸은 어떻게 보이고, 실행 인자를 `127.0.0.1:18070`으로 바꾸면 무엇이 달라지는가?

```go
package main

import (
	"fmt"
	"net/http"
	_ "net/http/pprof"
	"os"
)

func main() {
	http.HandleFunc("/hello", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "hello")
	})
	if err := http.ListenAndServe(os.Args[1], nil); err != nil {
		fmt.Println(err)
	}
}
```

4. (경계) Spring Boot 4.2.1 앱(webmvc + actuator)에 아래 설정만 더했다. 인증은 붙이지 않았다. 이때 `GET /actuator/env/app.payment.api-key`가 돌려주는 값과 `GET /actuator/heapdump`의 응답은 각각 어떻게 되는가? 결과를 Actuator가 나눠 둔 층으로 설명하고, 설정값이 그대로 나가려면 무엇이 더 바뀌어야 하는지 적어라.

```yaml
management:
  endpoints:
    web:
      exposure:
        include: "*"
```

5. (예측) 아래 컨트롤러가 있는 Spring Boot 4.2.1 앱에 `GET /orders/42`를 보낸다. 오류 관련 설정을 건드리지 않았을 때 응답 JSON에는 어떤 칸이 있는가? `spring.web.error.include-message=always`와 `spring.web.error.include-stacktrace=always`를 주면 무엇이 더 나가고, 그 가운데 공격자에게 쓸모 있는 것은 무엇인가? 운영에서는 이 사건을 어디에 어떻게 나눠 적어야 하는가?

```java
@RestController
public class OrderController {
    @GetMapping("/orders/{id}")
    String order(@PathVariable String id) {
        throw new IllegalStateException("orders_2026 테이블 조회 실패: id=" + id);
    }
}
```

6. (경계) 지금까지 HSTS를 쓰지 않던 `shop.example`의 응답에 아래 헤더를 넣으려 한다. 넣기 전에 무엇을 확인해야 하는가? 잘못 넣었다는 것을 알았을 때 되돌리는 수단은 무엇이고 어떤 한계가 있는가? 그래서 어떤 차례로 켜는 것이 좋은가?

```text
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
```

7. (왜) 로그인한 사용자의 "송금" 버튼이 있는 페이지가 아래 헤더 하나만 보낸다. 다른 사이트가 이 페이지를 프레임에 담을 수 있는가? 까닭은 무엇인가? 같은 지시를 HTML의 `<meta>` 요소로 주면 어떻게 되는가? `X-Frame-Options`와 `frame-ancestors`를 함께 보내면 브라우저는 어느 쪽을 따르는가?

```text
Content-Security-Policy: default-src 'none'
```

8. (장애 진단) 아래 nginx 설정(nginx 1.28)으로 운영 중이다. 점검 도구가 `/api/` 아래의 응답에는 보안 헤더 셋이 하나도 없다고 알린다. `/`의 200 응답에는 셋이 다 있다. 까닭은 무엇이고 어떻게 고치는가? 또 `/`에서도 404 응답에는 셋이 없다. 이것은 무엇 때문인가?

```nginx
server {
    listen 443 ssl;
    add_header Strict-Transport-Security "max-age=31536000";
    add_header X-Content-Type-Options "nosniff";
    add_header X-Frame-Options "DENY";

    location / {
        root /srv/www;
    }
    location /api/ {
        add_header Cache-Control "no-store";
        proxy_pass http://127.0.0.1:8080;
    }
}
```

9. (장애 진단) Spring Security를 쓰는 앱이 직접 HTTPS를 받다가, TLS를 끝내는 프록시 뒤로 옮겨 평문 8080 포트로 요청을 받게 됐다. 옮긴 뒤 밖에서 받은 응답 헤더가 아래와 같다. 옮기기 전에 있던 보안 헤더 하나가 없다. 어느 헤더이고 왜 사라졌는가? 다시 나가게 하는 길 둘과 각각 조심할 점을 적어라.

```text
HTTP/1.1 200
X-Content-Type-Options: nosniff
X-XSS-Protection: 0
Cache-Control: no-cache, no-store, max-age=0, must-revalidate
Pragma: no-cache
Expires: 0
X-Frame-Options: DENY
Content-Type: text/plain;charset=UTF-8
```

10. (연결) 배포 파이프라인의 점검 단계가 아래처럼 끝났다. 그런데 며칠 뒤 외부 점검에서 이 서비스의 디버그 경로가 인터넷에 열려 있다는 보고가 왔다. 아래 결과가 말해 주지 않는 것을 셋 들고, 점검을 어디에서 어떻게 돌려야 하는지 적어라. 호스트의 설정 기준을 CIS Benchmarks의 Level 1에서 시작하고 Level 2를 한꺼번에 켜지 않는 까닭도 설명하라.

```text
$ ./check-baseline.sh http://localhost:18090; echo "exit=$?"
PASS  X-Content-Type-Options
PASS  X-Frame-Options
PASS  /actuator/env 닫힘 (404)
PASS  /actuator/heapdump 닫힘 (404)
PASS  /debug/pprof/ 닫힘 (404)
exit=0
```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
