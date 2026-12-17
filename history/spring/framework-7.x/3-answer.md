# history/spring/framework-7.x — 정답

## 정답

### 1. 토대 위에서 표준에 맞춰 정렬한 세대

- 6.0은 `javax.*` → `jakarta.*` 네임스페이스 전환과 AOT/네이티브 이미지의 토대를 놓은 세대였고, 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬한 "새 세대의 시작"이다.
- 자바 요구는 baseline Java 17 유지이고, 최신 LTS인 Java 25를 권장하며 최적화한다 — "Java 25 필수"가 아니라 17~25 범위 지원이다.
- 원문이 든 동인은 넷이다 — 널 안정성의 생태계 표준(JSpecify) 수렴, 회복성(재시도 · 동시성 제한)의 코어 내장, REST API 버저닝의 1급화, 최신 OSS 생태계 정렬(Jakarta EE 11 · Kotlin 2.2 · GraalVM 25 · Jackson 3).
- 근거: 「릴리스 정보」 · 「시대적 배경」

### 2. 패키지에 `@NullMarked`, 배열 기호 앞에 `@Nullable`

- `package-info.java`에 `@NullMarked`를 붙여 패키지 전체 기본을 non-null로 두고, null이 가능한 곳만 `@Nullable`로 표시한다.
- "배열 자체는 nullable, 요소는 non-null"은 `Object @Nullable [] array`로 적는다 — `@Nullable Object[] array`는 그 반대(요소 nullable, 배열 non-null)다.
- 이렇게 갈라 적을 수 있는 것은 JSpecify가 `@Target(TYPE_USE)`라서, 제네릭 타입 인자 · 배열 요소 · varargs의 nullability까지 정밀하게 지정할 수 있기 때문이다.
- Spring 5의 `@Nullable`/`@NonNull`/`@NonNullApi`/`@NonNullFields`(`org.springframework.lang`)는 deprecated되고 JSpecify(`org.jspecify.annotations`)로 대체된다.
- 근거: 「JSpecify 기반 널 안정성 (org.springframework.lang → org.jspecify)」

### 3. 별도 프로젝트에서 `spring-context` 코어로

- 7.0은 재시도와 동시성 제한을 `spring-context` 코어에 내장했다.
- `@EnableResilientMethods`로 활성화한다.
- 선언적으로는 `@Retryable` · `@ConcurrencyLimit`를, 프로그래밍 방식으로는 `RetryTemplate` + `RetryPolicy`를 쓴다.
- `Mono`/`Flux` 같은 리액티브 반환 타입은 Reactor의 retry 기능으로 파이프라인이 자동 데코레이트된다.
- 근거: 「코어 내장 회복성 — @Retryable · @ConcurrencyLimit」

### 4. 정본은 `maxRetries` / `invoke()`, 끝나면 마지막 예외

- RC 이전 초기 블로그는 `maxAttempts`/`execute()` 표기를 썼으나, GA 공식 레퍼런스는 `maxRetries`/`invoke()`가 정본이다(기본값 maxRetries=3 — 총 4회 시도 — · delay 1초).
- 호출이 예외를 던지고 시도가 `maxRetries`보다 적으면, `delay` · `jitter` · `multiplier`를 적용해 대기한 뒤 `RetryTemplate.invoke()`로 되돌아간다 — 흐름도의 재시도 고리다.
- 시도가 `maxRetries`에 이르면 마지막 예외가 전파된다.
- 근거: 「코어 내장 회복성 — @Retryable · @ConcurrencyLimit」

### 5. `@ConcurrencyLimit`로 상한을

- `@ConcurrencyLimit(10)`처럼 메서드에 붙여 동시 실행 수를 제한한다 — 원문 주석대로 "동시 10개로 제한"이고, 이 기능은 `spring-context` 코어에 내장되어 외부 라이브러리가 필요 없다.
- 원문은 이것이 가상 스레드 환경에서 특히 유용하다고 적는다.
- 값을 1로 두면 인스턴스 단위 직렬화가 된다.
- 근거: 「코어 내장 회복성 — @Retryable · @ConcurrencyLimit」

### 6. 헤더에서 읽고, `1.2+`가 그 뒤 판을 받는다

- 서버는 `WebMvcConfigurer`의 `configureApiVersioning`에서 `ApiVersionConfigurer`로 `configurer.useRequestHeader("API-Version")`을 설정한다.
- 클라이언트는 `RestClient`에 `ApiVersionInserter.useHeader("API-Version")`을 달고 `.apiVersion(...)`으로 판을 실어, 버전 헤더가 자동 삽입된다.
- 요청 버전은 `major.minor.patch` 시맨틱 버전으로 파싱되고, `"1.2+"`는 해당 핸들러가 그 이후 버전까지 커버하는 baseline 버전이다 — 그래서 `1.3` 요청은 `"1.2+"` 핸들러가 받는다.
- 이 기능은 Spring MVC와 WebFlux 양쪽을 지원한다.
- 근거: 「REST API 버저닝 (version 속성)」

### 7. 바뀐 것은 본체 패키지, 애노테이션은 그대로

- Jackson 3은 패키지가 `tools.jackson`으로 바뀌었지만, 애노테이션 클래스 `com.fasterxml.jackson.annotation`은 잔존한다 — 그래서 도메인 클래스의 애노테이션 import는 그대로 둘 수 있다.
- 직렬화 커스터마이저 · `ObjectMapper` 설정 코드는 영향을 받는다.
- 전체 스택이 Jackson 3.x를 기본으로 쓰되, Jackson 2.x로 폴백할 수 있다.
- 근거: 「Jackson 3 기본 지원」

### 8. 6.x가 남겨 둔 것은 지우고, 이번에 갈아탈 것은 예고했다

- `javax.annotation` · `javax.inject` 애노테이션은 6.x가 남겨 둔 잔여 `javax.*`였다 — 7.0은 그것을 마저 정리해 지원을 완전히 제거했고, `jakarta.annotation.*` · `jakarta.inject.*`로의 전환이 필수가 됐다.
- 반면 Spring 5가 도입한 `org.springframework.lang`의 널 애노테이션은 7.0에서 지우지 않고 deprecated로 표시해, JSpecify로 대체한다.
- 원문이 마이그레이션에 붙인 기조는 파괴적 변경보다 관리된 deprecation을 통한 부드러운 업그레이드 경로다 — 7.0의 널 애노테이션 처리가 그 기조의 모습이고, 지운 `javax.*`는 앞 세대가 이미 남겨 두었던 잔여분이다.
- 근거: 「JSpecify 기반 널 안정성 (org.springframework.lang → org.jspecify)」 · 「그 외 변경」 · 「마이그레이션 관점 (6.x → 7.0)」
