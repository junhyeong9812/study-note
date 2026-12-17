# history/spring/framework-4.x — 정답

## 정답

### 1. 출시 전 빌드에 맞춰 두고, GA 직후에 굳혔다

- Java 8은 2014년 3월 출시를 앞두고 람다 표현식 · 메서드 참조 · `java.time`(JSR-310) · `Optional`이라는 대형 언어 변화를 예고하고 있었다.
- Spring 4.0(2013-12)은 출시 전 Java 8 빌드를 기준으로 이 변화에 맞춰 코드베이스를 미리 정비해 Java 8을 1급으로 지원했다.
- 그 지원은 Java 8 GA 직후의 4.0.3(2014-03)에서 production-ready가 됐다.
- 동시에 4.0은 낡은 의존성(Java 5, Servlet 2.4 등)에 대한 지원을 정리했다.
- 근거: 「시대적 배경」

### 2. 콜백엔 람다, 날짜엔 `java.time`, 빈 값엔 `Optional`

- 람다/메서드 참조를 콜백 인터페이스에 직접 쓴다 — `jdbcTemplate.query(…, (rs, rowNum) -> new Account(…))`처럼 `RowMapper`를 람다로 넘긴다.
- `java.time` 타입을 컨버전 · 포매팅에서 지원한다 — `@DateTimeFormat(iso = ISO.DATE) private LocalDate openDate;`.
- `Optional`을 컨트롤러 파라미터/주입에 쓴다 — `@RequestParam Optional<String> keyword`.
- 근거: 「Java 8 1급 지원」

### 3. 합성 어노테이션, 그리고 컨버터를 부르는 쪽

- `@RestController`는 `@Controller` + `@ResponseBody`를 합친 합성 어노테이션이다 — 그래서 모든 반환값이 뷰가 아닌 응답 본문으로 처리된다.
- 객체를 JSON으로 바꾸는 것은 `HttpMessageConverter`(Jackson)다 — 뷰 해석 없이 데이터를 직렬화한다.
- 실제로는 `DispatcherServlet`이 직접 컨버터를 호출하지 않고, `RequestMappingHandlerAdapter`의 반환값 처리기(`RequestResponseBodyMethodProcessor`)가 컨버터를 사용한다.
- 요청 본문(JSON)도 같은 컨버터로 객체로 역직렬화된다.
- 근거: 「@RestController」

### 4. 빈마다 붙이는 조건, 그리고 그 위에 지은 Boot

- 판단은 그 빈 정의에 `@Conditional`로 적는다 — 원문 예시는 `@Bean` 메서드 `redisCacheManager()`에 `@Conditional(RedisAvailableCondition.class)`를 붙여 조건 클래스를 가리킨다.
- `@Conditional`은 환경/클래스패스/프로퍼티 등 조건에 따라 빈 등록 여부를 결정하는 일반화된 메커니즘이다.
- Spring Boot의 `@ConditionalOnClass` · `@ConditionalOnMissingBean` 등은 모두 이 위에 구현되었다 — 그래서 원문은 이것을 Spring Boot 자동 구성의 핵심 엔진이라 부른다.
- 근거: 「@Conditional — 조건부 빈 등록」

### 5. default 메서드가 없던 인터페이스와 추상 클래스

- 4.x의 `WebSocketMessageBrokerConfigurer` 인터페이스에는 default 메서드가 없어, 직접 구현하면 모든 추상 메서드를 구현해야 한다.
- 필요한 메서드만 재정의하려면 `AbstractWebSocketMessageBrokerConfigurer`를 상속한다 — 원문 예시의 `WsConfig`가 그렇게 `registerStompEndpoints`와 `configureMessageBroker`만 재정의한다(인터페이스 default화는 5.0부터).
- 4.x는 `spring-websocket` 모듈로 표준 WebSocket(JSR-356)과 SockJS 폴백, STOMP 메시징을 지원하고, 실시간 양방향 통신을 위한 메시징 인프라(`spring-messaging`)를 들였다.
- 근거: 「WebSocket / SockJS / STOMP」

### 6. 넷이 공존했지만, 바뀐 것은 바깥에서 왔다

- 설정 스타일은 XML / 어노테이션 / Java Config / Groovy DSL 4종이 공존하되, 무게중심이 완전히 Java Config + 어노테이션으로 이동했다.
- 결정적 변화는 외부에서 왔다 — Spring Boot가 4.x의 `@Conditional` · `@Enable*` · Java Config를 활용해 "설정을 거의 작성하지 않는" 자동 구성 모델을 제시했다.
- 그래서 실무 표준이 "XML 작성"에서 "스타터 의존성 추가 + 프로퍼티 몇 줄"로 바뀌었다.
- 근거: 「설정 스타일의 변화」

### 7. 합칠 수 있게 된 어노테이션이 표준 꼴을 만들었다

- `@RestController`: `@Controller` + `@ResponseBody`를 합친 합성 어노테이션으로, 4.0에 들어왔다.
- `@GetMapping`: 4.3의 합성 매핑 어노테이션(`@GetMapping`/`@PostMapping`/`@PutMapping`/`@DeleteMapping`)이다.
- 생성자 위 `@Autowired` 생략: 4.3에서 단일 생성자면 `@Autowired`를 생략할 수 있게 된 것(암묵적 생성자 주입)이다.
- 바탕: 핵심 어노테이션의 메타 어노테이션화로 합성 어노테이션 작성이 쉬워졌다.
- 원문은 `@RestController`와 합성 매핑 어노테이션이 오늘날 REST API 코드의 표준 형태를 확정했다고 평가한다.
- 근거: 「@RestController」 · 「기타」 · 「마이너 버전별 변화」 · 「영향과 의의」
