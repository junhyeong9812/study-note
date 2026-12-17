# history/java/java-9 — 정답

## 정답

### 1. 공개는 `exports`, 들여다보기는 `opens`, 이어진 의존은 `transitive`

- 다른 모듈이 쓸 수 있는 것은 `exports`한 `com.example.app.service`뿐이다 — 원문 주석대로 "이 패키지만 외부에 공개 (강한 캡슐화)"다.
- `opens com.example.app.model;`이 그 패키지에 리플렉션 접근을 허용한다 — 원문 주석의 예가 "직렬화/프레임워크"다.
- `requires transitive com.example.api;`는 추이 의존이다 — 원문 주석대로 "이 모듈을 쓰는 쪽도 자동 의존"하므로 따로 적지 않아도 된다.
- 근거: 「Java 플랫폼 모듈 시스템 (Project Jigsaw / JSR 376, JEP 261 등)」

### 2. 바꿀 수 없는 목록을 한 줄로

- `List.of(...)`가 돌려준 컬렉션은 변경 불가(immutable)여서, `list.add(...)`를 부르면 `UnsupportedOperationException`이 난다.
- Java 8에서는 `Collections.unmodifiableList(Arrays.asList("a", "b", "c"))`처럼 감싸서 만들어야 했다(`Map`이면 `new HashMap<>()` + `put` + `Collections.unmodifiableMap`).
- 원문은 Before 코드를 "장황한 불변 컬렉션 생성", After 코드를 "팩토리 메서드 한 줄"이라 부른다.
- 근거: 「컬렉션 팩토리 메서드 (JEP 269)」

### 3. default 메서드들이 나눠 쓸, 바깥에 보이지 않는 자리

- Java 8은 인터페이스에 `default`/`static` 메서드를 들였지만, 그 메서드들 사이의 공통 로직을 인터페이스 안에 숨겨 둘 자리는 없었다.
- Java 9는 그 공통 로직을 캡슐화하려고 인터페이스에 `private` 및 `private static` 메서드를 허용했다.
- `logInfo`와 `logError`가 똑같이 부르는 `log(...)`가 그 공통 로직이고, 원문 주석대로 "default 메서드들의 공통 로직 캡슐화 (외부 비공개)"다 — `private`이어서 인터페이스 바깥에는 드러나지 않는다.
- 근거: 「private 인터페이스 메서드 (Milling Project Coin, JEP 213)」

### 4. 예측 가능한 짧은 정지로

- Java 9는 32비트/64비트 서버 구성에서 G1(Garbage-First) GC를 기본 GC로 채택해, 기존 기본값이던 Parallel GC를 대체했다.
- 그 방향은 큰 힙에서도 예측 가능한 짧은 정지 시간(low-pause)을 우선하는 것이었다.
- 근거: 「G1을 기본 가비지 컬렉터로 (JEP 248)」

### 5. 조건으로 자르고, 조건으로 멈춘다

- `takeWhile(n -> n < 4)`의 결과는 원문 주석대로 `[1, 2, 3]`이다 — 조건 기반 자르기다.
- `Stream.iterate(1, n -> n <= 100, n -> n * 2)`처럼 적는다.
- 이것은 종료 조건을 받는 3인자 `iterate(seed, hasNext, next)` 오버로드다.
- 근거: 「Stream / Optional API 개선」

### 6. 통째로 묶인 JDK를 나누고, 쓰는 것만 골라 묶는다

- JDK 자체가 거대한 모놀리식 `rt.jar` 하나로 묶여 있어, 작은 애플리케이션조차 전체 런타임을 끌고 다녀야 했다.
- `jlink`는 애플리케이션이 실제로 쓰는 모듈만 골라 최소 크기의 전용 JRE 이미지를 만드는 링커 도구다.
- 원문은 이것이 모듈 시스템이 있어서 가능해진 기능이라고 적는다.
- 컨테이너 · 임베디드 배포에 유용하다.
- 근거: 「시대적 배경」 · 「jlink — 모듈 기반 커스텀 런타임 이미지 (JEP 282)」

### 7. 내부 API를 막은 값

- 그 전까지는 public이지만 내부용인 API(`sun.misc.Unsafe` 등)에 외부 코드가 자유롭게 접근할 수 있어 강한 캡슐화가 불가능했다.
- 모듈 시스템은 모듈 단위의 강한 캡슐화를 제공했다.
- 그 강한 캡슐화로 인해 리플렉션에 의존하던 다수의 라이브러리 · 프레임워크가 깨졌고, 애플리케이션 레벨의 모듈 도입은 기대만큼 빠르게 확산되지 않았다.
- 그럼에도 JDK 자체의 모듈화와 내부 API 차단은 이후 자바의 보안 · 진화 전략의 핵심이 되었다.
- 근거: 「시대적 배경」 · 「Java 플랫폼 모듈 시스템 (Project Jigsaw / JSR 376, JEP 261 등)」 · 「영향과 의의」

### 8. 옛 모델의 마지막 버전

- Oracle은 거대 릴리스를 수년에 한 번 내던 방식을 버리고, 6개월마다 정기 피처 릴리스를 내며 3년마다 LTS를 지정하는 새 모델로의 전환을 발표했다.
- 그에 따라 Java 9는 옛 모델의 마지막 메이저 릴리스가 되었고, 6개월 뒤 Java 10이 새 모델의 첫 릴리스로 나왔다.
- Java 9는 비LTS로 짧은 지원 기간을 가진 채 빠르게 Java 10 · 11로 대체되었다.
- 실무에서는 많은 조직이 모듈 마이그레이션 부담 때문에 Java 8에 머무르거나, Java 9~10을 건너뛰고 곧바로 LTS인 Java 11로 이동했다.
- 근거: 「시대적 배경」 · 「영향과 의의」
