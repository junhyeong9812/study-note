# history/spring/framework-7.x — 학습

## 절

### JSpecify 기반 널 안정성 (org.springframework.lang → org.jspecify)
- 읽기 전 질문: 앞 절대로 7.0은 Spring 5 때 만든 자체 널 표시를 업계 표준으로 옮긴다. 코드의 모든 자리에 "여기는 null이 아님"을 붙이기는 번거롭다. 표시를 줄이려면 기본값을 어떻게 정하고, 무엇만 따로 표시하게 하겠는가? "목록은 있지만 그 안의 원소는 비어 있을 수 있다"처럼 한 선언 안에서 바깥과 안쪽의 널 가능성을 따로 적으려면, 표시가 어떤 자리에 붙을 수 있어야 하겠는가?
- 퀴즈: Q2

### 코어 내장 회복성 — @Retryable · @ConcurrencyLimit
- 읽기 전 질문: 실패한 호출을 다시 해 보는 기능을 지금까지는 별도 프로젝트를 들여와 썼다. 이것을 프레임워크의 핵심 모듈로 들인다면, 개발자가 "이 메서드는 실패하면 몇 번까지, 어떤 간격으로 다시"를 적는 길을 어떤 두 가지 모양으로 열어 두겠는가? 다시 부를 때마다 곧바로 부르지 않고 기다린다면, 기다리는 시간을 시도마다 어떻게 잡겠는가? 같은 메서드가 한꺼번에 너무 많이 불리는 문제는 이 모듈에서 어떻게 다룰 수 있겠는가?
- 퀴즈: Q3, Q4, Q5

### REST API 버저닝 (version 속성)
- 읽기 전 질문: 같은 경로의 옛 판 응답과 새 판 응답을 함께 내보내야 한다. 요청이 어느 판을 원하는지 서버가 알려면, 요청의 어디어디에 판 번호를 실을 수 있겠는가? 새 판이 나올 때마다 핸들러를 하나씩 늘리지 않고 한 핸들러가 여러 판을 맡게 하려면, 핸들러에 판 번호를 어떻게 적게 하겠는가?
- 퀴즈: Q6

### Jackson 3 기본 지원
- 읽기 전 질문: JSON 라이브러리가 새 메이저 판에서 패키지 이름을 바꿨다. 프레임워크가 새 판을 기본으로 삼는다면, 아직 옛 판에 기대는 앱을 위해 무엇을 남겨 두겠는가? 앱 코드 가운데 그 라이브러리의 어떤 부분을 쓰는 코드가 영향을 받고, 어떤 부분은 그대로일 수 있겠는가?
- 퀴즈: Q7

## 힌트

### Q2
1. 표시의 기본값을 어디에 한 번 정할 수 있는지와, 표시가 붙는 자리가 선언인지 타입인지를 나눠 생각하라.
2. 패키지 단위의 기본을 non-null로 두는 표시가 있고, null 표시는 타입이 쓰이는 자리마다 붙을 수 있다 — 그래서 같은 배열 선언에서 붙는 위치가 뜻을 가른다.
3. `package-info.java`에 `@NullMarked`를 붙여 기본을 non-null로 두고, 배열 자체만 nullable이면 `Object @Nullable [] array`로 적으며, 이것은 JSpecify가 `@Target(TYPE_USE)`이기 때문이다. 남은 한 걸음: `org.springframework.lang`의 옛 애노테이션들은 7.0에서 어떤 처지가 되었나.

### Q3
1. 그동안 이 기능이 어디에 있었는지와, 7.0이 그것을 어느 모듈로 옮겼는지를 떠올려라.
2. 켜는 애노테이션이 하나 있고, 쓰는 길은 애노테이션으로 적는 쪽과 객체를 만들어 부르는 쪽 둘이다. 리액티브 반환 타입은 따로 다뤄진다.
3. 재시도와 동시성 제한은 `spring-context` 코어에 내장되었고, `@EnableResilientMethods`로 켜며, 선언적으로 `@Retryable` · `@ConcurrencyLimit`, 프로그래밍 방식으로 `RetryTemplate` + `RetryPolicy`를 쓴다. 남은 한 걸음: `Mono`/`Flux`를 돌려주는 메서드에서는 재시도가 무엇으로 걸리나.

### Q4
1. 원문의 참고 블록이 초기 블로그와 무엇을 갈라 적는지, 그리고 흐름도의 갈림길이 몇 갈래인지 보라.
2. 정본은 GA 공식 레퍼런스의 표기다. 흐름도에서 예외가 나면 시도 수에 따라 한 갈래는 기다린 뒤 되돌아가고, 다른 갈래는 밖으로 나간다.
3. 정본은 `maxRetries`/`invoke()`이고, 예외 & 시도 < `maxRetries`이면 `delay` · `jitter` · `multiplier`를 적용해 대기한 뒤 `RetryTemplate.invoke()`로 되돌아간다. 남은 한 걸음: 시도가 `maxRetries`에 이르면 무엇이 일어나나.

### Q5
1. 7.0이 코어로 들인 회복성 둘 가운데 재시도가 아닌 쪽을 떠올려라.
2. 메서드에 붙이는 애노테이션 하나로 동시 실행 수의 상한을 정한다. 원문 주석은 상한을 1로 둘 때의 뜻도 따로 적는다.
3. `@ConcurrencyLimit(10)`처럼 붙여 동시 실행 수를 제한하고, 원문은 이것이 가상 스레드 환경에서 특히 유용하다고 적는다. 남은 한 걸음: 값을 1로 두면 무엇이 되나.

### Q6
1. 서버가 판 번호를 읽을 자리를 정하는 설정과, 클라이언트가 그 자리에 번호를 넣는 설정이 각각 있다.
2. 두 설정은 같은 헤더 이름을 쓴다. 핸들러 쪽 판 번호는 시맨틱 버전으로 읽히고, 뒤에 붙은 기호 하나가 범위를 뜻한다.
3. 서버는 `ApiVersionConfigurer`로 `useRequestHeader("API-Version")`을, 클라이언트는 `RestClient`에 `ApiVersionInserter.useHeader("API-Version")`과 `.apiVersion(...)`을 쓰며, 요청 버전은 `major.minor.patch`로 파싱된다. 남은 한 걸음: `"1.2+"`는 무엇을 뜻해 `1.3`을 받게 되고, 이 기능은 MVC 말고 어디서도 쓰나.

### Q7
1. Jackson 3에서 이름이 바뀐 패키지와 바뀌지 않은 패키지를 나눠 보라.
2. 라이브러리 본체의 패키지는 바뀌었고, 애노테이션 클래스의 패키지는 남았다. 프레임워크는 옛 판으로 되돌아갈 길도 두었다.
3. Jackson 3은 패키지가 `tools.jackson`으로 바뀌었지만 애노테이션 클래스 `com.fasterxml.jackson.annotation`은 잔존해, 직렬화 커스터마이저 · `ObjectMapper` 설정 코드만 영향을 받는다. 남은 한 걸음: Jackson 3을 기본으로 쓰는 스택은 무엇으로 폴백할 수 있나.

### Q1
1. 원문이 6.0과 7.0에 각각 붙인 역할을 한 마디씩 찾고, 「릴리스 정보」의 자바 줄을 보라.
2. 6.0은 큰 전환으로 바닥을 깔았고, 7.0은 그 위에서 바깥 생태계에 맞춰 줄을 맞췄다. 자바는 최소 버전과 권장 버전이 따로 적혀 있다.
3. 6.0은 네임스페이스 전환과 AOT/네이티브 이미지의 토대를 놓았고 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬했으며, 자바는 baseline 17 유지에 Java 25 권장(17~25 범위)이다. 남은 한 걸음: 원문이 든 동인 넷은 무엇인가.

### Q8
1. 지운 것이 언제부터 남아 있던 것인지와, 남긴 것이 어떤 표시를 달았는지를 나눠 보라.
2. 지운 것은 앞 세대가 정리하다 남긴 조각이고, 남긴 것은 이번 세대가 새 표준으로 갈아타며 예고만 한 것이다. 원문은 마이그레이션 목록 끝에 기조 한 줄을 붙인다.
3. `javax.annotation` · `javax.inject`는 6.x가 남겨 둔 잔여 `javax.*`여서 7.0이 마저 정리했고, `org.springframework.lang`의 애노테이션은 deprecated로 표시되어 JSpecify로 대체된다. 남은 한 걸음: 원문이 마이그레이션 전체에 붙인 기조는 무엇인가.

## 정답의 요소

### Q2
- `package-info.java`에 `@NullMarked`를 붙여 패키지 전체 기본을 non-null로 두고, null이 가능한 곳만 `@Nullable`로 표시한다.
- 배열 자체만 nullable이고 요소는 non-null이면 `Object @Nullable [] array`로 적는다(`@Nullable Object[] array`는 그 반대다).
- JSpecify가 `@Target(TYPE_USE)`라서 제네릭 타입 인자 · 배열 요소 · varargs의 nullability까지 정밀하게 지정할 수 있다.
- `org.springframework.lang`의 `@Nullable`/`@NonNull`/`@NonNullApi`/`@NonNullFields`는 deprecated되고 JSpecify로 대체된다.

### Q3
- 재시도와 동시성 제한이 별도 프로젝트에서 `spring-context` 코어로 들어왔다.
- `@EnableResilientMethods`로 활성화한다.
- 선언적으로는 `@Retryable` · `@ConcurrencyLimit`, 프로그래밍 방식으로는 `RetryTemplate` + `RetryPolicy`를 쓴다.
- `Mono`/`Flux` 같은 리액티브 반환 타입은 Reactor의 retry 기능으로 파이프라인이 자동 데코레이트된다.

### Q4
- RC 이전 초기 블로그의 `maxAttempts`/`execute()`가 아니라, GA 공식 레퍼런스의 `maxRetries`/`invoke()`가 정본이다.
- 예외가 나고 시도가 `maxRetries`보다 적으면 `delay` · `jitter` · `multiplier`를 적용해 대기한 뒤 `RetryTemplate.invoke()`로 되돌아간다.
- 시도가 `maxRetries`에 이르면 마지막 예외가 전파된다.

### Q5
- `@ConcurrencyLimit`를 메서드에 붙여 동시 실행 수를 제한한다(예: `@ConcurrencyLimit(10)`은 동시 10개로 제한).
- 이것은 `spring-context` 코어에 내장된 회복성 기능이어서 외부 라이브러리가 필요 없고, 원문은 가상 스레드 환경에서 특히 유용하다고 적는다.
- 값을 1로 두면 인스턴스 단위 직렬화가 된다.

### Q6
- 서버는 `ApiVersionConfigurer`로 `configurer.useRequestHeader("API-Version")`을 설정해 그 헤더에서 판 번호를 읽는다.
- 클라이언트는 `RestClient`에 `ApiVersionInserter.useHeader("API-Version")`을 달고 `.apiVersion(...)`으로 판을 실어, 버전 헤더가 자동 삽입된다.
- 요청 버전은 `major.minor.patch` 시맨틱 버전으로 파싱되고, `"1.2+"`는 그 이후 버전까지 커버하는 baseline 버전이라 `1.3` 요청을 받는다.
- 이 기능은 Spring MVC와 WebFlux 양쪽을 지원한다.

### Q7
- Jackson 3은 패키지가 `tools.jackson`으로 바뀌었지만, 애노테이션 클래스 `com.fasterxml.jackson.annotation`은 잔존한다.
- 그래서 직렬화 커스터마이저 · `ObjectMapper` 설정 코드는 영향을 받고, 애노테이션 import는 그대로 둘 수 있다.
- 전체 스택이 Jackson 3.x를 기본으로 쓰되 Jackson 2.x로 폴백할 수 있다.

### Q1
- 6.0은 `javax.*` → `jakarta.*` 전환과 AOT/네이티브 이미지의 토대를 놓은 세대이고, 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬한 새 세대의 시작이다.
- 자바는 baseline Java 17을 유지하고 Java 25를 권장하며 최적화한다 — 필수가 아니라 17~25 범위 지원이다.
- 동인은 널 안정성의 표준(JSpecify) 수렴 · 회복성의 코어 내장 · REST API 버저닝의 1급화 · 최신 OSS 생태계 정렬 넷이다.

### Q8
- `javax.annotation` · `javax.inject` 애노테이션은 6.x가 남겨 둔 잔여 `javax.*`였고, 7.0이 지원을 완전히 제거해 `jakarta.*`로의 전환이 필수가 됐다.
- `org.springframework.lang`의 널 애노테이션은 지우지 않고 deprecated로 표시해 JSpecify로 대체한다.
- 원문이 마이그레이션에 붙인 기조는 파괴적 변경보다 관리된 deprecation을 통한 부드러운 업그레이드 경로다.

## 바꾼 질문

### Q2
- `@Nullable Object[] array`와 `Object @Nullable [] array`는 각각 무엇이 null일 수 있다는 뜻인가? — 답: 앞은 요소가 nullable이고 배열은 non-null, 뒤는 요소가 non-null이고 배열 자체가 nullable이다.
- `List<@Nullable String>`처럼 제네릭 인자에 널 표시를 붙일 수 있는 까닭은? — 답: JSpecify 애노테이션이 `@Target(TYPE_USE)`라서다.

### Q3
- 7.0에서 `@Retryable`을 쓰려면 설정 클래스에 무엇을 붙이나? — 답: `@EnableResilientMethods`를 붙인다.
- `Flux`를 돌려주는 메서드의 재시도는 무엇으로 이루어지나? — 답: Reactor의 retry 기능으로 파이프라인이 자동 데코레이트된다.

### Q4
- 7.0 공식 레퍼런스 기준으로 `RetryTemplate`에서 재시도할 일을 실행하는 메서드 이름은? — 답: `invoke()`다(초기 블로그의 `execute()`가 아니다).
- `maxRetries`를 따로 적지 않으면 기본값과 대기는 어떻게 되나? — 답: maxRetries=3(총 4회 시도) · delay 1초다.

### Q5
- `@ConcurrencyLimit(1)`을 붙인 메서드는 어떻게 실행되나? — 답: 인스턴스 단위로 직렬화된다.

### Q6
- 핸들러 하나가 `1.2` 이후의 모든 판을 맡게 하려면 판 번호를 어떻게 적나? — 답: `"1.2+"`처럼 baseline 버전으로 적는다.
- 원문이 든 버전 해석 전략 넷은? — 답: 헤더 · 쿼리 파라미터 · 경로 세그먼트 · 미디어 타입이다.

### Q7
- Jackson 3에서 이름이 바뀐 본체 패키지와 그대로 남은 애노테이션 패키지는 각각 무엇인가? — 답: 본체는 `tools.jackson`, 애노테이션은 `com.fasterxml.jackson.annotation`이다.

### Q1
- "7.0을 쓰려면 Java 25가 필수다"라는 말을 원문으로 바로잡아라. — 답: baseline은 Java 17 그대로이고, Java 25는 권장 · 최적화 대상이다(17~25 범위 지원).
- 원문은 6.0과 7.0을 각각 어떤 세대라 부르나? — 답: 6.0은 토대를 놓은 세대, 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬한 새 세대의 시작이다.

### Q8
- 원문이 6.x → 7.0 마이그레이션 목록에 붙인 기조를 한 줄로 말하라. — 답: 파괴적 변경보다 관리된 deprecation을 통한 부드러운 업그레이드 경로다.

## 통합
- 연결 쓰기: 「JSpecify 기반 널 안정성 (org.springframework.lang → org.jspecify)」과 「REST API 버저닝 (version 속성)」을 이어, 7.0이 옛것과 새것을 한동안 함께 두는 장치를 하나는 프레임워크 자신의 애노테이션에, 하나는 사용자의 API에 어떻게 마련했는지 써라.
- 퀴즈: Q1, Q8
