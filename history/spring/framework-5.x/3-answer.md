# history/spring/framework-5.x — 정답

## 정답

### 1. 빠르다가 아니라 적은 스레드로 많은 요청을

- 원문이 적은 수요는 "적은 스레드로 높은 동시성을 처리하려는 수요"다 — "빠르다"는 원문이 리액티브의 이점으로 든 말이 아니다.
- Spring은 기존 서블릿 기반 `spring-webmvc`를 고치지 않고, 그와 별개로 논블로킹 웹 스택 `spring-webflux`를 새로 만들었다.
- 근거: 「한눈에 — 쉽게 말하면」 · 「시대적 배경」

### 2. 반환 타입이 바뀌고, 스레드는 기다리지 않고 돌아간다

- `@GetMapping`과 메서드 이름은 같고, 달라지는 자리는 반환 타입이다 — `Account` 대신 `Mono<Account>`(여럿이면 `Flux<Account>`)를 돌려준다.
- 메서드가 `Mono`를 돌려준 그 순간에 조회가 도는 것이 아니다 — 원문 주석대로 "구독 시점에 비동기 실행"이다.
- MVC는 요청당 스레드 1개를 점유하고, DB/IO 호출 동안 그 스레드가 블록되어 기다린 뒤 결과를 돌려주고서야 반납한다.
- WebFlux는 Netty/Undertow 이벤트 루프의 소수 스레드가 Mono/Flux 파이프라인을 구성하고, 논블로킹 IO를 등록한 뒤 스레드를 즉시 반환한다 — 데이터가 준비되면 콜백/구독으로 재개된다.
- 근거: 「Spring WebFlux — 리액티브 웹 스택」

### 3. 언어 기능에 맞춘 API와 DSL

- 원문은 Spring 5가 단순히 "Kotlin에서 호출 가능"한 수준이 아니라, Kotlin 언어 기능에 맞춰 API와 DSL을 설계했다고 적는다.
- 함수형 빈 정의 DSL은 `@Configuration`/`@Bean` 없이 람다로 빈을 등록한다 — `beans { bean<AccountServiceImpl>() … }` 모양이다.
- 라우터 DSL은 WebFlux 라우팅을 Kotlin DSL로 적는다 — `router { "/accounts".nest { GET("/{id}", handler::get) … } }` 모양이다.
- 근거: 「Kotlin 1급 지원 — Spring 5의 또 다른 핵심」

### 4. 모양은 명령형, 아래는 Reactor

- 컨트롤러/핸들러를 `suspend` 함수로 작성하면 Spring이 내부적으로 Reactor와 연결한다.
- 원문이 `suspend fun get(...)`에 단 주석은 "suspend, 논블로킹"이다 — 명령형 MVC로 돌아가는 것이 아니다.
- 그래서 개발자는 "리액티브를 명령형처럼" 작성할 수 있다.
- 근거: 「Kotlin 1급 지원 — Spring 5의 또 다른 핵심」

### 5. 함수형 DSL이라는 넷째 선택지

- Java 쪽은 `RouterFunction`로 라우팅을 함수로 표현한다.
- Kotlin 쪽은 `beans { }` DSL과 `router { }` DSL로, 어노테이션 없이도 컨테이너와 웹 라우팅을 선언적으로 구성한다.
- 원문이 Kotlin 쪽에 든 이점은 시작 속도다 — 리플렉션·어노테이션 처리 비용을 줄이기 때문이다.
- 근거: 「설정 스타일의 변화」

### 6. 받는 쪽 · 부르는 쪽 · DB 쪽이 모두 논블로킹으로

- 원문이 든 풀 논블로킹 스택의 부품은 WebFlux · WebClient · R2DBC · RSocket이다.
- 요청을 받는 자리는 WebFlux, 다른 서버를 부르는 자리는 WebClient, 관계형 DB를 읽는 자리는 R2DBC("리액티브 관계형 DB", 5.2에서 초기 통합)다. RSocket은 5.2에서 지원, 5.3에서 안정화된 부품이다.
- WebClient는 블로킹 `RestTemplate`을 대체하는 논블로킹 클라이언트다.
- 그 차이는 반환 타입에 드러난다 — WebClient의 호출 결과가 `Mono<Account>`다.
- 근거: 「WebClient — 리액티브 HTTP 클라이언트」 · 「기타」 · 「영향과 의의」

### 7. 어노테이션 처리를 덜고, 코어를 함수형으로 다듬었다

- 함수형 빈/라우터 DSL은 어노테이션 없이 컨테이너와 라우팅을 구성해, 리플렉션·어노테이션 처리 비용을 줄이고 시작 속도에 유리하다.
- Java 8 baseline 정비로 코어에 인터페이스 default 메서드와 `@FunctionalInterface`가 다수 들어왔고, 코드베이스는 람다·`CompletableFuture`를 적극 활용했다.
- 원문은 이 둘을 6.x의 AOT·네이티브 이미지 최적화로 가는 사전 작업이라 적는다.
- 근거: 「시대적 배경」 · 「기타」 · 「설정 스타일의 변화」 · 「영향과 의의」
