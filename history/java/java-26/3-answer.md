# history/java/java-26 — 정답

## 정답

### 1. 고르면 시도하고, 안 되면 내려간다

- 기본 협상 버전은 여전히 HTTP/2이고, HTTP/3은 명시적으로 선택한다 — 올리기만 해서 HTTP/3이 되는 것이 아니다.
- 고르는 자리는 둘이다 — 클라이언트 레벨(`HttpClient.newBuilder().version(HttpClient.Version.HTTP_3)`)과 요청 레벨(`HttpRequest.newBuilder().version(HttpClient.Version.HTTP_3)`).
- 요청에만 HTTP/3을 지정하면 QUIC 연결을 시도하고, 실패하면 기존 TCP 기반 HTTP/2(또는 1.1)로 내려간다 — 도식대로 HTTP/2 협상이 안 되면 HTTP/1.1이다.
- HTTP/3은 TCP가 아니라 QUIC(UDP 기반) 위에서 동작해 연결 수립 지연과 head-of-line blocking을 줄인다.
- 근거: 「HTTP/3 for the HTTP Client API (JEP 517, 정식)」

### 2. GC 중립적인 꼴로 담는다

- 26 이전의 AOT 캐시는 특정 GC에 묶여 있었다 — 원문 괄호대로 "이전엔 비-세대형 전제"였다.
- 26은 객체 캐싱을 일반화해 AOT 캐시가 모든 GC(ZGC 포함)에서 동작하게 했다.
- 캐시된 힙 객체를 GC 중립적인 포맷으로 순차 로딩해, 시작 · 워밍업 시간을 단축한다.
- 이것은 Java 25의 AOT 작업(JEP 514 · 515)을 GC 선택과 무관하게 쓸 수 있게 넓힌 후속이다.
- 근거: 「Ahead-of-Time Object Caching with Any GC (JEP 516, 정식)」

### 3. 하나는 경고 단계, 하나는 끝까지 왔다

- deep reflection으로 `final` 필드를 변경(mutate)하려 하면, 이 편에서는 런타임 경고가 발생한다 — 이 편의 `final` 은 아직 막히지 않았다.
- 향후 릴리스에서는 기본적으로 예외를 던질 예정이고, 이 편은 "integrity by default"(무결성 기본화)를 향한 준비 단계다 — 직렬화 프레임워크 · 테스트 도구 등이 final 필드를 우회 수정하던 관행을 점진적으로 막는다.
- Applet API는 이 편에서 완전히 제거되었다 — 브라우저 플러그인 시대의 유물인 `java.applet` API다(`java-17.md` 의 JEP 398이 제거 예정으로 표시했었다).
- 근거: 「Prepare to Make Final Mean Final (JEP 500, 정식)」 · 「그 외 변경」 · 「영향과 의의」

### 4. 만드는 법만 건네 두고, 처음 읽을 때 만든다

- Lazy Constants는 `final` 의 불변성과 지연 초기화의 유연성을 결합한 "단 한 번만 설정되는" 컨테이너다(Java 25의 Stable Values가 개명 · 진전한 것).
- `static final LazyConstant<ExpensiveObject> INSTANCE = LazyConstant.of(ExpensiveObject::new);` 처럼 만드는 법만 건네 두고 선언한다 — 원문 주석대로 Holder 패턴을 대체한다.
- 객체는 `INSTANCE.get()` 이 처음 불릴 때 1회 초기화되고, 그 뒤로는 상수처럼 취급된다 — 내부적으로 JVM의 `@Stable` 의미론에 저장돼 JIT가 상수처럼 최적화한다.
- 프리뷰(2차) 기능이므로 `--enable-preview` 가 필요하다.
- 근거: 「Lazy Constants (JEP 526, 2차 프리뷰)」

### 5. 잃는 것이 없을 때만 맞는다

- 이 기능의 핵심 개념은 exactness(정확 변환)다 — 손실 없는 변환일 때만 바인딩되어 컴파일 타임 안전성을 준다.
- 그래서 `x instanceof byte b` 는 `x` 가 손실 없이 `byte` 범위에 들어갈 때만 `b` 를 바인딩한다 — 범위 안의 값이면 바인딩되고, 범위를 넘는 값이면 바인딩되지 않는다.
- 이 편에서 이 기능은 4차 프리뷰다.
- 근거: 「Primitive Types in Patterns, instanceof, and switch (JEP 530, 4차 프리뷰)」
