# history/java/java-8 — 정답

## 정답

### 1. 넘기는 것은 "어떻게 비교할지"라는 동작

- 둘째 인자로 넘어가는 것은 값이 아니라 "어떻게 비교할지"라는 동작이다 — 할 일 자체를 인자로 넘기는 동작 파라미터화다.
- Java 7에서는 그 동작 하나를 넘기려고 `new Comparator<String>() { ... }` 익명 클래스를 여섯 줄로 적어야 했다.
- 람다는 함수를 값처럼 전달할 수 있게 하는 익명 함수 문법이어서, 같은 일이 `(a, b) -> a.compareTo(b)` 한 줄이 된다.
- 원문은 람다가 동작 파라미터화를 가능하게 하여 익명 클래스의 장황함을 제거했다고 적는다.
- 근거: 「람다 표현식 (JSR 335, JEP 126)」

### 2. 람다의 타입은 놓인 자리가 정한다

- 람다는 그것을 적은 자리가 요구하는 타입(타깃 타입)의 인스턴스로 변환된다 — 이 코드에서 람다가 놓인 자리의 타입이 `Calculator`다.
- 람다의 타깃 타입이 될 수 있는 것은 추상 메서드가 정확히 하나인 인터페이스(SAM), 곧 함수형 인터페이스다.
- 람다의 파라미터 · 반환 형태가 그 단일 추상 메서드(`int apply(int a, int b)`)의 시그니처와 일치할 때 그 인터페이스 타입으로 추론된다.
- `@FunctionalInterface`를 붙이면 함수형 인터페이스로 쓰겠다는 의도를 명시하고 컴파일러 검증을 받는다.
- 근거: 「함수형 인터페이스와 java.util.function」

### 3. 최종 연산이 부르기 전까지는 아무것도 돌지 않는다

- `filter` · `map` · `sorted`는 중간 연산이고 지연(lazy) 평가되므로, 최종 연산이 호출되기 전까지는 실제로 실행되지 않는다 — `filter`의 람다는 불리지 않는다.
- `collect`를 붙이면 그 최종 연산이 실행 트리거가 되어 파이프라인 전체를 한 번에 흐르게 한다.
- Before 코드는 `for` 루프로 돌리는 절차를 적는 명령형 루프이고, 이 파이프라인은 무엇을 원하는지를 적는 선언적 방식이다 — `if (name.length() > 3)`가 `.filter(...)`, `result.add(name.toUpperCase())`가 `.map(String::toUpperCase)`, `Collections.sort(result)`가 `.sorted()`다.
- 근거: 「Stream API (JEP 107)」

### 4. 몸통 있는 메서드를 인터페이스에 허락했다

- 기존 인터페이스에 새 메서드를 넣으면 그 인터페이스를 구현하던 코드가 깨진다.
- Java 8은 인터페이스에 구현(body)을 가진 `default` 메서드(와 `static` 메서드)를 둘 수 있게 했다 — 구현체가 오버라이드하지 않아도 그것이 쓰인다.
- 그래서 `Collection` · `List`에 `forEach` · `stream` · `removeIf` 같은 새 메서드를 기존 구현체를 깨뜨리지 않고 넣을 수 있었다(인터페이스 진화).
- 원문은 이것이 Stream API 도입의 전제 조건이기도 했다고 적는다.
- 근거: 「인터페이스의 default 메서드와 static 메서드 (JSR 335)」

### 5. 바뀌지 않는 날짜 객체

- 원문은 `Date`/`Calendar`의 고질적 문제로 가변성 · 0부터 시작하는 month · 스레드 안전성 부재 · 빈약한 API를 든다.
- "헷갈림"은 month가 0부터 시작해 3월이 `2(=March)`가 되는 것을 가리키고, "스레드 안전하지 않음"은 `SimpleDateFormat`에 붙은 주석이다.
- `java.time`은 불변(immutable) · 스레드 안전 API로 이 문제들을 풀었고, `LocalDate.of(2014, 3, 18)`처럼 month를 그대로 3으로 적는다.
- `date.plusWeeks(1)`은 원래 객체를 바꾸지 않고 새 객체를 반환한다.
- 근거: 「새 날짜·시간 API: java.time (JSR 310, JEP 150)」

### 6. "없앤다"가 아니라 "줄이고 의도를 명시한다"

- 원문은 `Optional`을 값이 있을 수도/없을 수도 있음을 타입으로 표현하여 `NullPointerException`을 "줄이고" 의도를 명시하는 컨테이너라고 적는다 — 없앤다고 적지 않는다.
- Before 코드의 `if` 세 겹(`user` · `addr` · `city`)은 `.map` 세 번(`User::getAddress` · `Address::getCity` · `City::getName`)이 된다.
- 마지막 `return "Unknown";`은 `.orElse("Unknown")`이 된다.
- 근거: 「Optional<T> (별도 JEP 아님, JSR 335 / Java SE 8 라이브러리 API, java.util.Optional @since 1.8)」

### 7. 힙 안에서 네이티브 메모리로

- 원문이 든 PermGen의 문제는 둘이다 — 크기를 튜닝하기 어렵다는 것, 그리고 `OutOfMemoryError: PermGen space`를 자주 유발한다는 것.
- Java 8은 클래스 메타데이터를 보관하던 힙 내부 영역 PermGen을 완전히 제거하고, 메타데이터를 네이티브 메모리 영역인 Metaspace로 옮겼다.
- Metaspace는 기본적으로 가용 네이티브 메모리까지 자동 확장되고, 상한은 `-XX:MaxMetaspaceSize`로 지정할 수 있다.
- 근거: 「PermGen 제거 → Metaspace (JEP 122)」

### 8. 기다려 꺼내는 대신 이어서 할 일을 적는다

- 원문이 든 기존 `Future`의 한계는 블로킹 `get()`과 조합 불가다.
- `CompletableFuture`는 `supplyAsync(...)`로 결과를 기다리지 않고 돌아오고, 그 뒤 할 일을 `thenApply` · `thenAccept` · `thenCompose` 같은 콜백 체이닝으로 이어 적게 한다.
- 여러 작업의 조합(`thenCombine` · `allOf` · `anyOf`)과 예외 처리(`exceptionally` · `handle`)도 선언적으로 표현한다.
- 근거: 「CompletableFuture (java.util.concurrent)」

### 9. 장황함에는 람다로, 멀티코어에는 Stream으로

- 2000년대 후반 Scala · Clojure · Groovy 같은 JVM 언어들이 함수형 스타일과 간결한 문법을 무기로 자바의 장황함을 비판했다 — 익명 클래스로 콜백 하나를 넘기는 데 5~6줄을 써야 했다.
- 원문은 그 boilerplate가 멀티코어 시대의 병렬 처리 요구와도 맞지 않았다고 적는다.
- 람다는 동작 파라미터화를 가능하게 하여 익명 클래스의 장황함을 제거했다.
- Stream의 `parallelStream()`은 손쉬운 병렬 처리를 주어, 멀티코어 활용을 데이터 구조 수준에서 추상화했다.
- 근거: 「시대적 배경」 · 「람다 표현식 (JSR 335, JEP 126)」 · 「Stream API (JEP 107)」
