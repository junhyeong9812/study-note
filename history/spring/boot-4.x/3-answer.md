# history/spring/boot-4.x — 정답

## 정답

### 1. 바닥과 1급은 다른 칸

- 4.0의 최소 자바 버전은 Java 17(호환 유지)이므로, Java 17만 깔린 팀도 4.0을 쓸 수 있다.
- 그와 별개로 원문은 최신 LTS Java 25를 1급(first-class) 지원한다고 적는다 — 바닥이 17이라는 말과, 25를 공식으로 받아들였다는 말은 서로 다른 칸이다.
- 4.0의 다른 baseline은 Kotlin 2.2+와 네이티브 이미지의 GraalVM 25+다 — Kotlin 2.1과 25보다 낮은 GraalVM으로 네이티브 빌드를 해 온 팀은 Kotlin을 2.2 이상으로, GraalVM을 25 이상으로 먼저 올려야 한다.
- 근거: 「릴리스 정보」

### 2. 한 덩어리에서 기술별 모듈로

- Boot 3.x에서는 모든 기술의 자동 설정이 `spring-boot-autoconfigure` 한 jar에 들어 있었다 — 2014년 1.0의 182 KiB에서 3.5의 약 2 MiB까지 비대해진 그 jar를, 이 서비스도 통째로 싣고 있었다.
- 4.0은 이 단일 자동 설정 jar를 기술별 작은 모듈들로 분리하고(2차 출처 기준 약 47개) 각 모듈이 자체 스타터를 갖는다 — 이 서비스는 `spring-boot-data-jdbc` · `spring-boot-flyway`처럼 필요한 기술 모듈만 끌어온다.
- 원문은 이 분리가 사용하지 않는 기술의 메타데이터를 싣지 않아 의존성 트리 · 시작 시간 · 네이티브 이미지가 개선된다고 적는다.
- 근거: 「코드베이스 모듈화 (모놀리식 자동 설정 jar의 분리)」

### 3. 프로퍼티로 켜고, 속성으로 판을 밝힌다

- 4.0은 Spring Framework 7의 API 버저닝을 자동 설정으로 통합해, `spring.mvc.apiversion.*` / `spring.webflux.apiversion.*` 프로퍼티로 켠다 — 예: `spring.mvc.apiversion.use.header=API-Version`은 판 번호를 `API-Version` 헤더에서 읽으라는 줄이다.
- 컨트롤러 메서드는 `@GetMapping(path = "/account/{id}", version = "1.1")`처럼 `version` 속성으로 자기가 맡는 판을 밝힌다.
- 고급 설정은 `ApiVersionResolver` · `ApiVersionParser` · `ApiVersionDeprecationHandler` 빈으로 한다.
- 부르는 쪽의 HTTP Interface Client(`@HttpExchange`)도 버전 속성을 지원하고, Boot가 classpath에 따라 RestClient 또는 WebClient 백엔드로 그 인터페이스의 구현체를 자동 생성한다.
- 근거: 「HTTP 엔드포인트 API 버저닝 (자동 설정)」

### 4. 기본 non-null, 예외만 `@Nullable`

- 4.0은 포트폴리오 전반이 JSpecify(`org.jspecify.annotations`)를 채택하고, Spring 자체 `org.springframework.lang` 애노테이션은 deprecated된다.
- `package-info.java`에 `@NullMarked`를 선언해 기본을 non-null로 두고, null 가능한 곳만 `@Nullable`로 표시한다.
- 원문의 주의: Kotlin 프로젝트는 기존에 non-null로 가정하던 Spring API가 nullable로 표기되면서 타입 불일치 컴파일 오류가 날 수 있다 — 내 코드를 고치지 않았어도 Spring API 쪽 표기가 바뀐 것이 원인이다.
- 근거: 「JSpecify 널 안정성」

### 5. 좌표의 앞자리와 클래스 이름이 바뀐다

- 4.0에서 Jackson 3.0이 기본이 된다.
- groupId가 `com.fasterxml.jackson` → `tools.jackson`으로 바뀌므로 빌드 파일의 좌표를 고쳐야 한다.
- 일부 클래스가 리네임되므로 코드도 고쳐야 한다 — 원문 예가 바로 `Jackson2ObjectMapperBuilderCustomizer` → `JsonMapperBuilderCustomizer`다.
- 당장 옮기지 못하면 Jackson 2는 `spring-boot-jackson2` 모듈로 남아 있지만, deprecated 형태(마이그레이션 유예용)로만 제공된다.
- 근거: 「Jackson 3 기본화」 · 「마이그레이션 관점 (3.x → 4.0)」

### 6. 새 스타터 하나, 옮겨 간 테스트 자동 설정

- OTLP로 메트릭 · 트레이스를 내보내려는 팀은 4.0에 신설된 `spring-boot-starter-opentelemetry`를 쓴다.
- 테스트 자동 설정도 모듈별로 분리되어, `@AutoConfigureDataJdbc` 등이 대응 모듈로 이동했다.
- 테스트 쪽 변화는 자동 설정을 기술별 모듈로 나눈 4.0의 모듈화와 같은 방향이다 — 모듈별 분리가 테스트까지 간 것이다.
- 근거: 「그 외 변경」 · 「코드베이스 모듈화 (모놀리식 자동 설정 jar의 분리)」

### 7. 3.5.x에서 경고부터 지운다

- 원문의 권장 경로는 먼저 최신 3.5.x로 올려 deprecation 경고를 모두 제거한 뒤 4.0으로 가는 것이다.
- 까닭은 3.x에서 deprecated였던 클래스 · 메서드 · 프로퍼티가 4.0에서 제거되기 때문이다 — 3.x에서는 경고로 보이던 것이 4.0에서는 사라진다.
- 근거: 「마이그레이션 관점 (3.x → 4.0)」

### 8. 모듈마다 스타터가 생기며 이름이 갈렸다

- 4.0에서 `spring-boot-starter-web`은 `spring-boot-starter-webmvc`로 리네임된다(같은 꼴로 AOP 스타터 → `spring-boot-starter-aspectj`, `spring-boot-data-mongodb` → `spring-boot-mongodb`, 테스트는 `spring-boot-starter-<tech>-test`).
- 모듈화 절은 4.0이 단일 자동 설정 jar를 기술별 모듈로 나누고 각 모듈이 자체 스타터를 갖는다고 적고, 원문 그림의 웹 MVC 모듈은 `spring-boot-webmvc`다 — 새 스타터 `spring-boot-starter-webmvc`와 이름의 `webmvc`가 겹친다. 다만 본문은 이 모듈의 스타터가 무엇인지를 따로 적지 않으므로, 둘을 짝이라고까지 말할 근거는 없다.
- 원문은 점진적 마이그레이션을 위해 Classic Starter POM도 제공된다고 적는다.
- 근거: 「마이그레이션 관점 (3.x → 4.0)」 · 「코드베이스 모듈화 (모놀리식 자동 설정 jar의 분리)」
