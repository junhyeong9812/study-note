# history/spring/boot-3.x — 정답

## 정답

### 1. 네 변화를 한꺼번에 흡수했다

- Java LTS의 세대교체 — Java 8/11 시대에서 Java 17 LTS(2021)가 새 기준점이 되어, record · sealed class · 패턴 매칭 · `var` 등 현대 문법을 전제할 수 있게 되었다.
- Java EE → Jakarta EE 전환 — Oracle이 Java EE를 Eclipse Foundation에 이관하면서 상표 문제로 패키지 네임스페이스가 `javax.*` → `jakarta.*`로 강제 변경되었고, 생태계 전체가 이를 따라야 했다.
- 서버리스/컨테이너 비용 압박 — 빠른 기동과 낮은 메모리 사용이 비용으로 직결되며 네이티브 이미지(GraalVM)와 빠른 스타트업이 핵심 경쟁력이 되었다.
- 관측성 표준화 — 메트릭에 더해 분산 추적까지 표준 요구사항이 되었다.
- Boot 3.0은 Spring Framework 6.0을 기반으로 이 변화들을 한꺼번에 흡수했고, 원문은 그래서("그만큼") 마이그레이션 비용이 큰 메이저 버전이라 적는다.
- 근거: 「시대적 배경 (왜 3.0인가)」

### 2. 내 코드 밖의 `javax`

- 3.x에서는 모든 Java EE API import가 `jakarta.*`로 바뀌었고, 원문은 이것을 3.x 마이그레이션에서 가장 광범위한 변화라 부른다.
- 범위는 내 코드만이 아니다 — JPA · 서블릿 · Bean Validation · JMS 등을 쓰는 모든 코드와 서드파티 라이브러리가 Jakarta 호환 버전이어야 한다. 그래서 쓰는 라이브러리가 아직 `javax`를 쓰면 마이그레이션은 끝나지 않는다.
- 이 변경은 기술적 개선이 아니라, Oracle이 Java EE를 Eclipse Foundation에 이관하면서 생긴 상표 문제로 강제된 것이다.
- 근거: 「Jakarta EE 9 (`javax` → `jakarta`)」 · 「시대적 배경 (왜 3.0인가)」

### 3. 실행해 봐야 알던 것을 빌드 때 계산한다

- Boot 3.x는 Spring Framework 6의 AOT(Ahead-of-Time) 처리 엔진을 내장해, GraalVM Native Image로 OS 네이티브 실행 파일을 빌드할 수 있다(`mvn -Pnative native:compile`, 또는 Buildpacks로 네이티브 컨테이너 이미지).
- 빌드 시점에 빈 구성과 프록시를 미리 계산해, 실행 중의 리플렉션/동적 프록시 사용을 최소화한다.
- 그 결과 기동 시간이 수십 밀리초로 줄고 메모리 사용량과 이미지 크기가 크게 감소한다 — 원문은 이것이 서버리스 · 콜드스타트 민감 워크로드에 적합하다고 적는다.
- 근거: 「GraalVM 네이티브 이미지 1급 지원 (AOT)」

### 4. 한 지점에서 메트릭과 트레이스를 함께

- Boot 3.x는 2.x의 Micrometer 메트릭에 더해, Micrometer Observation API와 Micrometer Tracing(구 Spring Cloud Sleuth의 후신)을 통합했다.
- 하나의 `Observation`으로 메트릭과 트레이스를 함께 생산한다 — 원문 코드 주석이 그 자리를 "메트릭 + 트레이스 동시 계측"이라 부른다.
- 메트릭은 MeterRegistry를 거쳐 Prometheus 등 메트릭 백엔드로, 분산 추적(trace / span)은 OpenTelemetry / Zipkin으로 나간다.
- 근거: 「관측성 통합 (Observability — Micrometer Tracing)」 · 「시대적 배경 (왜 3.0인가)」

### 5. 코드는 두고 스레드를 바꾼다

- 3.2는 Java 21의 가상 스레드(Project Loom)를 설정 한 줄로 활성화한다 — `spring.threads.virtual.enabled=true`.
- 원문은 이것으로 블로킹 MVC 코드를 거의 그대로 두고도 높은 동시성을 얻을 수 있다고 적는다.
- 3.x의 최소 자바 버전은 Java 17이지만, 원문은 "가상 스레드 등 일부 기능은 Java 21 필요"라는 단서를 붙인다 — JDK 17 서버라면 이 한 줄 앞에 Java 21부터 확인해야 한다.
- 근거: 「가상 스레드 (Virtual Threads, 3.2 / Java 21)」 · 「릴리스 정보」

### 6. 동기이면서 이어 쓰는 클라이언트

- 3.2에서 `RestTemplate`을 대체하는 현대적 동기 HTTP 클라이언트 `RestClient`가 도입되었다.
- 플루언트 API라 `client.get().uri(...).retrieve().body(User.class)`처럼 호출을 한 문장으로 이어 쓰고, 원문은 사용감이 WebClient와 유사하다고 적는다.
- Boot가 `RestClient.Builder`를 자동 구성한다. 같은 3.2에 간결한 `JdbcClient`도 들어왔다.
- 근거: 「RestClient / JdbcClient (3.2)」

### 7. `compose.yaml`과 `@ServiceConnection`

- 3.1의 Docker Compose 지원으로, 프로젝트에 `compose.yaml`이 있으면 `bootRun` 시 의존 컨테이너(DB 등)를 자동 기동/종료한다.
- 테스트 쪽은 3.1의 Testcontainers 1급 통합으로, 컨테이너 기반 의존성을 선언적으로 구성한다 — 원문이 드는 표시는 `@ServiceConnection`이다.
- 근거: 「개발/테스트 생산성 (3.1)」

### 8. 총비용과 그중 한 몫

- 두 말은 같은 크기가 아니다 — 「시대적 배경」의 "마이그레이션 비용이 큰"은 Java 17 · Jakarta · 네이티브 · 관측성의 변화들을 "한꺼번에 흡수했다"는 문장에 붙은 총비용 쪽이다.
- 「영향과 의의」의 "의존성 전수 점검"은 그 총비용 가운데 Jakarta 한 축에서 나온 몫이다.
- Jakarta 축이 의존성 전수 점검을 낳는 까닭은 범위다 — JPA · 서블릿 · Bean Validation · JMS 등을 쓰는 모든 코드와 서드파티 라이브러리가 Jakarta 호환 버전이어야 하므로, 내 코드만 고쳐서는 끝나지 않고 쓰는 의존성을 하나하나 확인해야 한다.
- 원문은 이를 생태계 전체가 `javax`→`jakarta`로 넘어가는 강제 분기점이라 부르고, 3.x로의 이동이 단순 버전 업이 아니라고 적는다.
- 근거: 「시대적 배경 (왜 3.0인가)」 · 「Jakarta EE 9 (`javax` → `jakarta`)」 · 「영향과 의의」
