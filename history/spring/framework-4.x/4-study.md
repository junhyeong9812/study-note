# history/spring/framework-4.x — 학습

## 절

### 시대적 배경
- 읽기 전 질문: 한 프레임워크의 새 판이 몇 달 뒤에 나올 자바 새 버전의 문법과 표준 라이브러리를 첫날부터 제대로 받아들이고 싶다. 언어가 정식으로 나오기 전에 무엇을 기준으로 코드를 맞춰 둘 수 있겠는가? 그 지원을 운영 환경에서 믿고 써도 된다고 말할 수 있는 때는 언제이겠는가? 같은 판에서 아주 오래된 자바 · 서블릿 버전들은 어떻게 다루겠는가?
- 퀴즈: Q1

### Java 8 1급 지원
- 읽기 전 질문: 앞 절대로 Java 8은 람다 · 메서드 참조 · `java.time` · `Optional`을 들여왔다. 1.x 편의 `JdbcTemplate`처럼 프레임워크가 "이 자리에 넣을 처리"를 인터페이스 구현으로 받던 곳에서, 람다는 어떻게 쓰일 수 있겠는가? 요청으로 들어온 문자열을 날짜 객체로 바꾸는 자리와, 있을 수도 없을 수도 있는 요청 파라미터를 받는 자리에서는 각각 무엇을 지원하면 되겠는가?
- 퀴즈: Q2

### @RestController
- 읽기 전 질문: 3.x 편의 REST 컨트롤러는 메서드마다 `@ResponseBody`를 붙여 반환 객체를 응답 본문으로 보냈다. API만 내는 컨트롤러에서 이 반복을 줄이려면 어떻게 하겠는가? 반환 객체를 JSON으로 바꾸는 변환기는, 요청을 처음 받아 넘기는 입구와 핸들러를 실제로 실행한 쪽 가운데 어디서 부르는 것이 자연스럽겠는가? 왜 그렇게 보는가?
- 퀴즈: Q3

### @Conditional — 조건부 빈 등록
- 읽기 전 질문: Redis가 떠 있는 환경에서만 Redis 캐시 매니저 빈을 등록하고, 없는 환경에서는 등록하지 않게 하고 싶다. 3.x 편의 `@Profile`처럼 환경 이름을 미리 정해 켜는 방식 말고, 실행 환경의 사실을 그때그때 보고 판단하게 하려면 프레임워크는 무엇을 일반화해 내주어야 하겠는가? 그런 장치가 있다면, 그 위에 어떤 것을 지을 수 있겠는가?
- 퀴즈: Q4

### WebSocket / SockJS / STOMP
- 읽기 전 질문: 채팅처럼 서버가 먼저 클라이언트에 메시지를 보내야 하는 기능을 만든다. 브라우저나 네트워크 사정으로 표준 연결 방식을 쓸 수 없는 사용자도 있다면 무엇을 준비하겠는가? 프레임워크가 이 기능의 설정을 메서드가 여럿인 인터페이스로 받는다면, 쓰지 않는 메서드까지 다 구현하지 않으려면 어떤 길이 있겠는가?
- 퀴즈: Q5

### 설정 스타일의 변화
- 읽기 전 질문: 4.x에서는 XML, 클래스의 표시와 스캔, 자바 설정 클래스에 더해 또 하나의 빈 정의 방법까지 쓸 수 있었다. 방법이 이렇게 많아졌을 때, 실무 개발자가 실제로 적는 설정의 양을 크게 줄인 것은 방법을 하나 더 보태는 일이었겠는가, 다른 무엇이었겠는가? 앞 절들에서 본 장치 가운데 그 "다른 무엇"이 기댈 만한 것은 무엇이겠는가?
- 퀴즈: Q6

## 힌트

### Q1
1. 정식 출시 전의 언어 버전에도 개발자가 내려받아 쓸 수 있는 형태가 있다는 것을 떠올려라.
2. 4.0은 정식 출시 전의 Java 8에 맞춰 코드를 미리 손봤다. 실전용이라는 딱지는 Java 8 정식 출시 뒤의 한 패치 릴리스에서 붙었다.
3. 4.0은 출시 전 Java 8 빌드를 기준으로 코드베이스를 미리 정비해 1급으로 지원했고, Java 8 GA 직후의 4.0.3(2014-03)에서 그 지원이 production-ready가 됐다. 남은 한 걸음: 같은 판에서 4.0이 정리한 낡은 의존성은 무엇인가.

### Q2
1. 세 바람이 각각 Java 8이 들인 기능 가운데 어느 것에 닿는지 짝지어 보라.
2. 콜백 자리에는 짧은 함수를 그대로 넘기고, 날짜 필드에는 형식을 밝히는 표시를 붙이며, 파라미터는 래퍼 타입으로 받는다.
3. `jdbcTemplate.query`에 `(rs, rowNum) -> new Account(…)` 람다를 `RowMapper`로 넘기고, `@DateTimeFormat(iso = ISO.DATE)`를 붙인 `LocalDate` 필드로 날짜를 받는다. 남은 한 걸음: 검색어 파라미터는 어떤 타입으로 받나.

### Q3
1. `@RestController`가 새 종류의 컨트롤러인지, 이미 있던 표시들을 묶은 것인지부터 보라.
2. 묶음 덕에 모든 반환값이 본문이 된다. 원문은 그림 앞에서 컨버터를 부르는 쪽이 입구가 아니라고 못 박았다.
3. `@RestController`는 `@Controller` + `@ResponseBody`의 합성이라 모든 반환값이 응답 본문으로 처리되고, `HttpMessageConverter`(Jackson)가 객체를 JSON으로 바꾸며, 그 컨버터는 `RequestMappingHandlerAdapter`의 반환값 처리기(`RequestResponseBodyMethodProcessor`)가 부른다. 남은 한 걸음: 요청 본문의 JSON은 무엇이 어떻게 처리하나.

### Q4
1. 빈을 등록할지 말지를 빈 정의 자리에서 무엇에 맡길 수 있는지 생각하라.
2. 빈 정의에 붙이는 표시 하나가 조건 클래스를 가리킨다. 이 장치는 특정 경우만이 아니라 여러 종류의 조건을 받는 일반 장치이고, 어떤 상위 프로젝트가 이것을 엔진으로 썼다.
3. `@Bean` 메서드에 `@Conditional(RedisAvailableCondition.class)`를 붙이고, `@Conditional`은 환경/클래스패스/프로퍼티 등 조건에 따라 빈 등록 여부를 결정하는 일반화된 메커니즘이다. 남은 한 걸음: Boot의 어떤 어노테이션들이 이 위에 구현되었나.

### Q5
1. 인터페이스를 구현할 때 모든 메서드를 적어야 하는 것은, 그 인터페이스의 메서드들에 무엇이 없을 때인지 떠올려라.
2. 4.x의 그 인터페이스는 모든 메서드가 추상이었다. 원문 예시는 인터페이스를 직접 구현하지 않고 다른 것을 상속했다.
3. 4.x의 `WebSocketMessageBrokerConfigurer`에는 default 메서드가 없어 직접 구현하면 모든 추상 메서드를 구현해야 하고, 원문 예시는 `AbstractWebSocketMessageBrokerConfigurer`를 상속해 필요한 메서드만 재정의한다. 남은 한 걸음: `spring-websocket`이 지원하는 세 가지와 함께 들인 메시징 인프라 모듈은 무엇인가.

### Q6
1. 원문이 이 시대의 설정 방법을 몇 가지로 세고, 그 가운데 어느 쪽으로 무게가 쏠렸다고 하는지 보라.
2. 넷이 공존했지만 무게는 둘로 쏠렸다. 바깥의 프로젝트는 4.x의 장치 셋을 써서 설정을 거의 적지 않는 모델을 내놓았다.
3. XML / 어노테이션 / Java Config / Groovy DSL 4종이 공존하되 무게중심이 Java Config + 어노테이션으로 옮겼고, Spring Boot가 4.x의 `@Conditional` · `@Enable*` · Java Config로 "설정을 거의 작성하지 않는" 자동 구성 모델을 제시했다. 남은 한 걸음: 그래서 실무 표준은 무엇에서 무엇으로 바뀌었나.

### Q7
1. 그 꼴의 세 부분을 하나씩 떼어, 각각이 4.x의 몇 번째 마이너 판에서 온 것인지 찾아라.
2. 클래스 쪽 표시는 4.0의 합성 어노테이션이고, 메서드 쪽 표시와 생성자 쪽의 생략은 4.3의 것이다. 합성을 쉽게 한 바탕은 「기타」 첫머리에 있다.
3. `@RestController`는 `@Controller` + `@ResponseBody`의 합성(4.0)이고, `@GetMapping`은 4.3의 합성 매핑 어노테이션이며, 생성자 위 `@Autowired` 생략은 4.3의 암묵적 생성자 주입이고, 바탕은 핵심 어노테이션의 메타 어노테이션화다. 남은 한 걸음: 원문은 `@RestController`와 합성 매핑 어노테이션이 무엇을 확정했다고 하나.

## 정답의 요소

### Q1
- 4.0은 출시 전 Java 8 빌드를 기준으로 람다 · 메서드 참조 · `java.time` · `Optional`에 맞춰 코드베이스를 미리 정비해 Java 8을 1급으로 지원했다.
- 그 지원은 Java 8 GA 직후의 4.0.3(2014-03)에서 production-ready가 됐다.
- 동시에 낡은 의존성(Java 5, Servlet 2.4 등)에 대한 지원을 정리했다.

### Q2
- 람다/메서드 참조를 콜백 인터페이스에 직접 쓴다(`JdbcTemplate`에 `RowMapper`를 람다로 넘긴다).
- `java.time` 타입을 컨버전 · 포매팅에서 지원한다(`@DateTimeFormat`을 붙인 `LocalDate` 필드).
- `Optional`을 컨트롤러 파라미터/주입에 쓴다(`@RequestParam Optional<String> keyword`).

### Q3
- `@RestController`는 `@Controller` + `@ResponseBody`를 합친 합성 어노테이션이라, 모든 반환값이 뷰가 아닌 응답 본문으로 처리된다.
- 객체를 JSON으로 바꾸는 것은 `HttpMessageConverter`(Jackson)다.
- 그 컨버터는 `DispatcherServlet`이 아니라 `RequestMappingHandlerAdapter`의 반환값 처리기(`RequestResponseBodyMethodProcessor`)가 사용한다.
- 요청 본문(JSON)도 같은 컨버터로 객체로 역직렬화된다.

### Q4
- 빈 정의에 `@Conditional(조건 클래스)`를 붙여 등록 여부를 조건에 맡긴다(예: `@Conditional(RedisAvailableCondition.class)`).
- `@Conditional`은 환경/클래스패스/프로퍼티 등 조건에 따라 빈 등록 여부를 결정하는 일반화된 메커니즘이다.
- Spring Boot의 `@ConditionalOnClass` · `@ConditionalOnMissingBean` 등이 모두 이 위에 구현되어, 원문은 이것을 Boot 자동 구성의 핵심 엔진이라 부른다.

### Q5
- 4.x의 `WebSocketMessageBrokerConfigurer`에는 default 메서드가 없어, 직접 구현하면 모든 추상 메서드를 구현해야 한다.
- 원문 예시는 `AbstractWebSocketMessageBrokerConfigurer`를 상속해 필요한 메서드만 재정의한다(인터페이스 default화는 5.0부터).
- 4.x는 `spring-websocket`으로 표준 WebSocket(JSR-356) · SockJS 폴백 · STOMP 메시징을 지원하고, 메시징 인프라 `spring-messaging`을 들였다.

### Q6
- 설정 스타일은 XML / 어노테이션 / Java Config / Groovy DSL 4종이 공존하되, 무게중심이 완전히 Java Config + 어노테이션으로 이동했다.
- Spring Boot가 4.x의 `@Conditional` · `@Enable*` · Java Config를 활용해 "설정을 거의 작성하지 않는" 자동 구성 모델을 제시했다.
- 그래서 실무 표준이 "XML 작성"에서 "스타터 의존성 추가 + 프로퍼티 몇 줄"로 바뀌었다.

### Q7
- `@RestController`는 `@Controller` + `@ResponseBody`를 합친 합성 어노테이션이다(4.0).
- `@GetMapping`은 4.3의 합성 매핑 어노테이션이고, 생성자 위 `@Autowired` 생략은 4.3의 암묵적 생성자 주입(단일 생성자 시 생략 가능)이다.
- 핵심 어노테이션이 메타 어노테이션이 되면서 합성 어노테이션을 만들기 쉬워졌다.
- 원문은 `@RestController`와 합성 매핑 어노테이션이 오늘날 REST API 코드의 표준 형태를 확정했다고 평가한다.

## 바꾼 질문

### Q1
- Java 8 GA 직후 Spring의 Java 8 지원이 production-ready가 된 릴리스는? — 답: 4.0.3(2014-03)이다.
- 4.0이 Java 8을 받아들이며 함께 지원을 정리한 낡은 의존성의 예를 둘 들라. — 답: Java 5와 Servlet 2.4다.

### Q2
- 4.x에서 `JdbcTemplate.query`에 행 매핑을 넘길 때 Java 8에서 달라진 점은? — 답: `RowMapper` 콜백 인터페이스 자리에 `(rs, rowNum) -> …` 람다를 직접 넘길 수 있다.
- 원문이 `Optional`의 쓰임으로 든 두 자리는? — 답: 컨트롤러 파라미터와 주입이다.

### Q3
- 원문의 시퀀스 그림에서 "객체 → JSON 직렬화" 메시지를 보내는 칸은 어디인가? — 답: `HandlerAdapter / ReturnValueHandler`다 — `DispatcherServlet`이 아니다.
- `@RestController` 컨트롤러로 JSON 본문이 담긴 요청이 오면 그 본문은 어떻게 객체가 되나? — 답: 응답에 쓰는 것과 같은 `HttpMessageConverter`로 역직렬화된다.

### Q4
- Boot의 `@ConditionalOnMissingBean`은 4.x의 무엇 위에 구현되었나? — 답: `@Conditional`이다.
- `@Conditional`이 빈 등록 여부를 정할 때 보는 조건으로 원문이 든 세 가지는? — 답: 환경 · 클래스패스 · 프로퍼티다.

### Q5
- 원문 예시의 `WsConfig`가 인터페이스 대신 추상 클래스를 상속한 까닭은? — 답: 4.x의 `WebSocketMessageBrokerConfigurer`에는 default 메서드가 없어, 필요한 메서드만 재정의하려면 `AbstractWebSocketMessageBrokerConfigurer`를 상속해야 했기 때문이다.
- 원문 예시에서 표준 WebSocket을 쓸 수 없을 때의 차선책을 켜는 호출은? — 답: `registry.addEndpoint("/ws").withSockJS()`의 `withSockJS()`다 — SockJS 폴백이다.

### Q6
- 4.x 시대에 공존한 설정 스타일 넷은? — 답: XML · 어노테이션 · Java Config · Groovy DSL이다.
- 원문이 Boot 이후의 실무 표준으로 든 모습은? — 답: "스타터 의존성 추가 + 프로퍼티 몇 줄"이다.

### Q7
- 원문의 `Optional` 파라미터 예시가 `@GetMapping` 대신 `@RequestMapping(value = "/search", method = RequestMethod.GET)`을 쓴 까닭은? — 답: `@GetMapping`은 4.3부터라, 그 예시가 대상으로 한 4.1/4.2에서는 `@RequestMapping`을 써야 했기 때문이다.
- 4.3부터 생성자가 하나뿐인 클래스에서 생략할 수 있게 된 어노테이션은? — 답: `@Autowired`다(암묵적 생성자 주입).

## 통합
- 연결 쓰기: 「시대적 배경」의 위아래 두 칸 그림과 「@Conditional — 조건부 빈 등록」을 이어, Boot의 `@ConditionalOnClass` · `@ConditionalOnMissingBean`이 4.x의 무엇 위에 구현되었는지로 그림의 "떠받친다" 화살표를 설명하라.
- 퀴즈: Q7
