# history/spring/boot-2.x — 정답

## 정답

### 1. 바뀐 생태계를 자동 설정으로 흡수했다

- 리액티브 프로그래밍의 부상 — 고동시성 · 논블로킹 I/O 수요가 커지며 Reactor/RxJava 기반 모델이 주목받았다.
- 관측성 요구 증가 — 마이크로서비스가 보편화되며 Prometheus · Datadog 등 다양한 모니터링 백엔드와의 연동이 필수가 되었다.
- Kotlin의 약진 — 2016년 Kotlin 1.0, 2017년 안드로이드 1급 언어 채택으로 JVM 진영에서 급부상했다.
- 기반 변화 — Spring Framework 5.0(2017)이 Reactor 기반 리액티브 스택과 Kotlin 지원을 정식 도입했다.
- Boot 2.0은 이 Framework 5의 새 능력을 자동 설정으로 흡수해, 명령형(MVC)과 리액티브(WebFlux)를 한 프레임워크에서 선택할 수 있게 했다.
- 근거: 「시대적 배경 (왜 2.0인가)」

### 2. 같은 Boot 위의 다른 사슬

- WebFlux는 서블릿 블로킹 모델 대신 Reactor 기반 논블로킹 스택을 제공하고, 컨트롤러는 `Mono`/`Flux`를 반환값으로 쓴다(목록은 `Flux<User>`, 하나는 `Mono<User>`).
- 사슬로 놓으면 MVC는 Spring MVC → 서블릿 API → Tomcat(서블릿 컨테이너 + 스레드풀)이고, WebFlux는 `Mono`/`Flux` → Reactor(논블로킹) → Netty다 — WebFlux의 기본 서버는 Netty다.
- Boot는 WebFlux의 애너테이션 방식과 함수형(WebFlux.fn) 방식을 모두 자동 설정한다.
- 원문이 드는 선택 기준은 워크로드 특성이다 — 같은 Boot 위에서 워크로드 특성에 따라 블로킹(MVC)과 논블로킹(WebFlux) 스택을 선택한다.
- 근거: 「Spring WebFlux (리액티브 웹 스택)」

### 3. 계측은 한 번, 내보낼 곳만 갈아 끼운다

- 2.0은 자체 메트릭 API를 버리고 Micrometer로 전면 교체했다 — 원문은 Micrometer를 메트릭 파사드, "메트릭계의 SLF4J"라 부른다.
- 하나의 계측 코드로 Prometheus · Datadog · Influx · Graphite · JMX · New Relic 등 다양한 백엔드에 내보내므로, 백엔드를 바꾼다고 계측 코드를 다시 짤 필요가 없다.
- 전송 방식은 백엔드마다 다르다 — Datadog에는 애플리케이션이 push하지만, Prometheus는 애플리케이션이 노출한 `/actuator/prometheus` 엔드포인트를 Prometheus 서버가 scrape(pull)한다.
- 근거: 「Actuator 재설계 + Micrometer」

### 4. 주소가 옮겨졌고, 켜야 열린다

- 2.0에서 Actuator 엔드포인트 경로가 `/actuator/*` 아래로 통일되었다 — 1.x의 `/metrics` 자리에서 찾으면 받지 못한다.
- 노출 정책이 명시적(opt-in)으로 바뀌었다 — 기본은 꺼 두고, 켜겠다고 적은 것만 열린다.
- 그래서 앱 설정의 `management.endpoints.web.exposure.include`에 `metrics`(Prometheus로 긁는다면 `prometheus`)가 들어 있는지 확인하고, 스크립트는 `/actuator/*` 아래의 주소를 보게 해야 한다.
- 근거: 「Actuator 재설계 + Micrometer」

### 5. 만드는 순간부터 갖춰 준다

- Boot 2.x는 Spring Framework 5의 Kotlin 지원을 Boot 차원에서 흡수했다.
- start.spring.io의 언어 선택지에 Kotlin이 정식 포함되었고, 생성 시 `kotlin-spring`/`kotlin-jpa` 컴파일러 플러그인과 Kotlin용 스타터 의존성이 자동 구성된다.
- 앱 진입점도 Boot가 제공하는 Kotlin 최상위 함수 `runApplication<DemoApplication>(*args)`로 쓸 수 있다.
- 그래서 Boot 쪽의 "1급"은 곁다리로 되는 정도가 아니라 공식 선택지로 넣고 필요한 설정까지 갖춰 준 것이다 — Framework의 언어 지원 위에, 프로젝트를 만들고 구성하는 단계를 더했다.
- 근거: 「Kotlin 1급 지원」 · 「시대적 배경 (왜 2.0인가)」

### 6. 생성자로만 들어오는 값

- 2.2에서 `@ConstructorBinding`을 통한 불변(immutable) 설정 객체 바인딩이 추가되었다.
- 필드를 `private final`로 두고 값은 생성자로만 받으므로, 한 번 만들어진 뒤 값이 바뀌지 않는다(원문 예: `AppProperties(String name, int retries)`).
- 그보다 앞서 2.0은 타입 안전 바인딩 엔진(Binder API)을 새로 작성해 relaxed binding 규칙을 정리했다.
- 근거: 「설정 프로퍼티 바인딩 개선」

### 7. 쿠버네티스에 맞춘 세 가지

- Dockerfile 없이 이미지를 만드는 것은 2.3의 OCI 이미지 빌드다 — Cloud Native Buildpacks로 컨테이너 이미지를 생성한다(`mvn spring-boot:build-image`).
- 처리 중인 요청을 마무리한 뒤 내려가는 것은 2.3의 Graceful shutdown이다.
- 바깥에서 살아 있는지 · 요청을 받아도 되는지를 묻는 점검은 2.3의 Liveness · Readiness 프로브다 — 원문은 이것들을 묶어 쿠버네티스 환경 대응이라 적는다.
- 근거: 「그 외」 · 「마이너 버전별 변화」

### 8. 되던 것이 기본값에서 막혔다

- 두 빈이 서로를 필요로 하는 상태가 순환 참조다 — 만드는 순서를 정할 수 없다.
- 2.6은 순환 참조를 기본 금지로 바꿨다 — 2.5에서 되던 구성이 2.6의 기본값에서는 막힌다.
- 즉 새 기능이 아니라, 되던 것을 기본값에서 막은 변화라 마이너 업그레이드만으로 기동 실패가 드러난다.
- 근거: 「마이너 버전별 변화」

### 9. 둘 중 하나가 아니라 둘 다

- 「시대적 배경」 — 고동시성 · 논블로킹 I/O 수요가 커졌고, Framework 5.0이 Reactor 기반 리액티브 스택을 정식 도입했으며, Boot 2.0은 그것을 자동 설정으로 흡수해 MVC와 WebFlux를 한 프레임워크에서 선택할 수 있게 했다.
- 「Spring WebFlux」 — 원문 그림은 MVC(Spring MVC → 서블릿 API → Tomcat)와 WebFlux(`Mono`/`Flux` → Reactor → Netty)를 두 사슬로 나란히 놓고, 같은 Boot 위에서 워크로드 특성에 따라 둘 중 하나를 고른다고 적는다.
- 리액티브가 명령형을 대신한 것이 아니다 — 원문의 말은 "선택"이고 "한 지붕 아래"이며, MVC는 그대로 한 방으로 남는다. 「영향과 의의」가 표준화했다고 한 것은 그 선택이다.
- 근거: 「시대적 배경 (왜 2.0인가)」 · 「Spring WebFlux (리액티브 웹 스택)」 · 「영향과 의의」
