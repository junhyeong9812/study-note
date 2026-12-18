# history/java/java-11 — 정답

## 정답

### 1. 기다리는 호출과 자리만 받아 오는 호출

- 동기 `send()`는 응답이 올 때까지 호출 스레드가 블로킹된다 — 원문 그림의 라벨대로 "HttpResponse 반환 (이때까지 대기)"다.
- 비동기 `sendAsync()`는 즉시 `CompletableFuture`를 반환하고, 요청은 논블로킹 I/O에 등록되어 스레드를 점유하지 않는다.
- 논블로킹 I/O가 완료된 뒤 `thenApply` 콜백이 실행되는데, 그 콜백은 원래 호출 스레드가 아니라 완료를 수행한 스레드에서 실행될 수 있다.
- 호출 스레드 실행을 보장하려면 `thenApplyAsync(fn, executor)`를 쓴다.
- 근거: 「표준 HTTP 클라이언트 (JEP 321)」

### 2. 컴파일 단계 없이 바로

- Java 11부터는 컴파일(`javac`) 없이 단일 `.java` 파일을 `java` 런처로 바로 실행할 수 있다 — `java Hello.java`.
- 원문은 이것이 학습 · 스크립팅 · 프로토타이핑에 유용하다고 적는다.
- 근거: 「단일 파일 소스 코드 실행 (JEP 330)」

### 3. 유니코드 공백을 더 정확히, 파일 ↔ 문자열은 한 줄로

- `strip()`은 유니코드 인지 공백 제거로, 원문 주석대로 "trim보다 유니코드 공백을 더 정확히 처리"한다.
- `Files.readString(Path)`, `Files.writeString(Path, CharSequence)`가 추가되어 파일 ↔ 문자열 변환이 한 줄로 가능해졌다 — 원문의 `Files.readString(Path.of("data.txt"))` · `Files.writeString(Path.of("out.txt"), "Hello, Java 11")`.
- 근거: 「새로운 String / Files 메서드 (API)」

### 4. 몇 대에 한 번, 오래 타도 되는 열차

- 모든 릴리스가 다음 릴리스까지만(6개월) 지원되면 기업이 따라가기 어렵다.
- 그래서 Oracle은 3년마다 한 번씩(이후 2년으로 단축) LTS 릴리스를 지정해 수년간 보안 패치를 제공하기로 했다.
- Java 11이 6개월 케이던스 도입 이후 첫 LTS로, Java 8을 잇는 사실상의 "기업 표준" 버전이 되었다.
- 원문은 Java 11을 Java 8 이후 가장 중요한 LTS로 평가받는다고 적는다.
- 근거: 「시대적 배경」 · 「영향과 의의」

### 5. 유료가 된 것은 Oracle의 자사 빌드

- 이 버전부터 Oracle은 자사 빌드(Oracle JDK)를 상용 OTN 라이선스로 배포해 운영/상업적 사용에 유료 구독을 요구했다.
- 무료로 쓰려면 OpenJDK 기반 빌드(Adoptium/Temurin, Amazon Corretto, Azul Zulu 등)를 선택하는 흐름이 자리 잡았다.
- 원문은 이 라이선스 변화를 가장 큰 파장으로 꼽고, 생태계가 OpenJDK 기반 무료 배포판으로 다변화되었다고 적는다.
- 오늘날 "어떤 JDK 배포판을 쓸 것인가"라는 질문이 보편화된 출발점이 Java 11이다.
- 근거: 「시대적 배경」 · 「영향과 의의」

### 6. 외부 라이브러리 없이 현대적 HTTP 통신

- Java 9/10에서 incubator였던 `jdk.incubator.http`가 Java 11에서 표준 `java.net.http` 패키지로 승격해 정식 기능이 되었다.
- HTTP/1.1과 HTTP/2, WebSocket을 지원하며 동기/비동기 호출이 모두 가능하고, 오래된 `HttpURLConnection`을 대체한다.
- 원문은 표준 HTTP 클라이언트가 외부 라이브러리(Apache HttpClient, OkHttp) 없이도 현대적 HTTP 통신을 가능하게 했다고 평가한다.
- 근거: 「표준 HTTP 클라이언트 (JEP 321)」 · 「영향과 의의」

### 7. 레거시 청산

- JEP 320으로 Java EE 및 CORBA 모듈(`java.xml.ws`, `java.xml.bind`, `java.activation`, `java.corba` 등)이 제거되었다.
- JavaFX도 JDK에서 분리되어 별도 오픈소스(OpenJFX)로 제공되었다.
- Nashorn 자바스크립트 엔진(JEP 335)과 Pack200 도구/API(JEP 336)는 deprecate되었다 — Nashorn의 실제 제거는 Java 15의 JEP 372다.
- 원문은 Java EE/CORBA/JavaFX 제거와 Nashorn deprecate를 "레거시 청산"의 신호라 부른다.
- 근거: 「그 외 변경 / API 추가」 · 「영향과 의의」
