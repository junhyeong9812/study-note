# history/spring/kotlin-and-spring — 정답

## 정답

### 1. 생성기에서 먼저, 코루틴은 그 다음 단계로

- 코틀린이 Spring 진영에 처음 들어온 자리는 Boot 2.0이 아니라 start.spring.io다 — 2016년 초 Kotlin 언어 옵션이 실험적으로 추가됐고, 이것이 Spring Framework 5.0 발표보다 앞섰다.
- 원문 「주의」의 순서는 "프로젝트 생성기에서 먼저 실험 → 프레임워크 본체(5.0)에서 1급 지원 → Spring Boot 2.0에서 스타터·플러그인까지 정식 지원"이다.
- 코루틴(`suspend`) 1급 지원은 그 다음 단계인 Spring Framework 5.2(2019)에서 별도로 추가됐다 — 그래서 "Boot 2.0에서 코틀린 지원이 모두 끝났다"는 뜻이 아니다.
- Spring Framework 5.2부터 컨트롤러/핸들러에서 `suspend` 함수와 `Flow`를 직접 쓸 수 있다.
- 근거: 「타임라인: Spring의 Kotlin 채택」 · 「코루틴 지원 (suspend 함수, Spring 5.2+ / WebFlux 코루틴)」

### 2. Spring이 달아 둔 메타데이터, 그리고 타입으로 적는 required

- Spring은 모든 패키지에 `@NonNull`/`@Nullable` 메타데이터를 선언했다.
- 덕분에 코틀린 컴파일러가 Spring API의 널 가능성을 인식해, 자바 타입을 "플랫폼 타입"으로 두루뭉술 넘기지 않고 정확한 코틀린 타입(`String` vs `String?`)으로 다룬다.
- 컨트롤러 파라미터는 `name: String`이면 `required=true`, `name: String?`이면 `required=false`로 자동 해석된다 — Spring이 required 여부를 코틀린 널 가능성으로 추론한다.
- 자바에서는 `@RequestParam(required=false)`를 명시해야 하는 부분이 코틀린에서는 타입으로 표현된다.
- 근거: 「널 안정성(null-safety)과 플랫폼 타입」

### 3. 기존 API는 두고, 확장 함수와 reified로

- Spring은 기존 API를 건드리지 않고 코틀린 확장 함수로 더 관용적인 사용법을 제공한다.
- 확장 함수는 남이 만든 타입에 함수를 덧붙여, 원래 그 타입의 메서드였던 것처럼 쓰게 한다.
- `Class<T>` 인자를 없앤 것은 reified 타입 파라미터다 — 제네릭 타입을 실행 시점까지 남겨 두어 타입을 인자로 따로 넘기지 않아도 된다.
- 근거: 「코틀린 확장 함수 (Spring이 추가한 확장들)」

### 4. 위 둘은 타입 브리지, 리포지토리는 그 위의 별도 추상화

- `suspend ↔ Mono`, `Flow ↔ Flux`는 양방향으로 변환되는 타입 브리지다(`awaitSingle()`, `asFlow()`, `asFlux()` 등).
- `CoroutineCrudRepository`는 `ReactiveCrudRepository`와 서로 변환되는 관계가 아니다.
- 그것은 코루틴 API를 노출하는 별도 추상화로서 리액티브 인프라 위에서 동작한다.
- 근거: 「코루틴 지원 (suspend 함수, Spring 5.2+ / WebFlux 코루틴)」

### 5. 같은 바이트코드라서

- 코틀린은 자바 바이트코드로 컴파일되므로, 한 프로젝트에 자바 클래스와 코틀린 클래스를 섞어 둘 수 있다.
- 코틀린에서 자바 빈을 주입받거나 자바에서 코틀린 빈을 주입받는 데 제약이 거의 없어, 점진적 마이그레이션(자바 → 코틀린 부분 전환)이 가능하다.
- 같은 사실 덕분에 기존 자바 라이브러리/프레임워크를 그대로 쓸 수 있다 — 원문은 이것이 Spring이 코틀린을 빠르게 받아들일 수 있었던 토대라고 적는다.
- 근거: 「코틀린 언어 약사」 · 「같은 프로젝트에서 혼용 (상호운용성)」

### 6. 닫혀 있는 클래스는 상속해서 대역을 만들 수 없다

- 코틀린은 클래스와 멤버가 기본적으로 `final`이다.
- Spring은 `@Configuration`, `@Transactional`, AOP 등에서 CGLIB 프록시(서브클래싱)를 만들기 때문에, final 클래스는 프록시를 만들 수 없어 문제가 된다.
- `kotlin-spring`(all-open) 플러그인은 Spring 스테레오타입 애너테이션(`@Component` 메타 애너테이션이 붙은 것 — `@Service` 등)이 달린 클래스와 그 멤버를 자동으로 `open` 처리한다.
- 그래서 개발자가 일일이 `open class`라고 쓰지 않아도 프록시가 동작한다.
- 근거: 「코틀린에서 Spring 어노테이션 사용 시 주의점 — final class 문제와 all-open」

### 7. 생성자는 생기지만 클래스는 열리지 않는다

- `kotlin-jpa`(no-arg)는 `@Entity` 등에 인자 없는 생성자를 합성해 Hibernate가 인스턴스를 만들 수 있게 하지만, 클래스를 `open`으로 만들지는 않는다.
- `@Entity`는 Spring 스테레오타입이 아니어서 `kotlin-spring`(all-open)의 기본 대상에도 포함되지 않는다.
- 그래서 지연 로딩(프록시 서브클래싱)을 위해 엔티티를 non-final로 두려면, `allOpen` 설정에 JPA 애너테이션(`jakarta.persistence.Entity`/`MappedSuperclass`/`Embeddable`)을 직접 지정하거나 클래스에 `open`을 붙여야 한다.
- 근거: 「코틀린에서 Spring 어노테이션 사용 시 주의점 — final class 문제와 all-open」

### 8. 같은 API · 같은 컨테이너, 줄어든 것은 판박이 코드

- 애너테이션은 그대로다 — 컨트롤러의 `@RestController` · `@RequestMapping("/users")` · `@GetMapping("/{id}")`이 두 언어에서 같다.
- 생성자 주입은 자바의 필드 선언 + 생성자 대신 코틀린 주 생성자 `(private val service: UserService)` 하나로 더 간결해진다.
- 엔티티의 게터/세터는 프로퍼티 선언(`var name: String` 등)이 대신하고, 자바의 `protected User() {}`(JPA용 기본 생성자)는 `kotlin-jpa`가 합성한다.
- 원문이 적은 핵심은 둘이 같은 Spring API와 같은 빈 컨테이너 위에서 동작한다는 점이다.
- 근거: 「엔티티 (Entity)」 · 「컨트롤러 (Controller)」 · 「서비스 (Service)」
