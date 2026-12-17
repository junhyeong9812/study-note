# history/spring/framework-7.x — 학습

## 절

### JSpecify 기반 널 안정성 (org.springframework.lang → org.jspecify)
- 읽기 전 질문: 앞 절대로 7.0은 Spring 5 때 만든 자체 널 표시를 업계 표준으로 옮긴다. 배열 선언 하나에는 "배열 자체"와 "그 안의 요소"라는 두 자리가 있다. 같은 null 표시 하나를 이 선언의 앞에 두느냐 대괄호 앞에 두느냐에 따라 뜻이 어떻게 갈라질 수 있겠는가? 그리고 이제 쓰지 않을 옛 자체 표시는 새 판에서 바로 지우겠는가, 어떻게 넘어가겠는가?
- 퀴즈: Q2

### 코어 내장 회복성 — @Retryable · @ConcurrencyLimit
- 읽기 전 질문: 실패한 호출을 다시 해 보는 기능을 지금까지는 별도 프로젝트를 들여와 썼다. 이것을 프레임워크의 핵심 모듈로 들인다면, 개발자가 "이 메서드는 실패하면 몇 번까지, 어떤 간격으로 다시"를 적는 길을 어떤 두 가지 모양으로 열어 두겠는가? 다시 부를 때마다 곧바로 부르지 않고 기다린다면, 기다리는 시간을 시도마다 어떻게 잡겠는가? 같은 메서드를 동시에 몇 개까지 돌릴지 상한을 둘 수 있다면, 그 상한을 1로 두는 것은 무엇과 같은 뜻이 되겠는가?
- 퀴즈: Q3, Q4, Q5

### REST API 버저닝 (version 속성)
- 읽기 전 질문: 같은 경로의 판이 1.0, 1.1, 1.2, 1.3으로 늘어 간다. 판마다 핸들러를 하나씩 두지 않고, 한 핸들러가 어느 판부터 그 뒤의 판들을 모두 맡게 하려면 핸들러에 판 번호를 어떤 꼴로 적게 하겠는가? 그 표기가 통하려면 서버는 요청의 판 번호를 어떤 꼴의 값으로 읽어야 하겠는가?
- 퀴즈: Q6

### Jackson 3 기본 지원
- 읽기 전 질문: JSON 라이브러리가 새 메이저 판에서 패키지 이름을 바꿨고, 프레임워크의 전체 스택이 그 새 판을 기본으로 삼는다. 앱 코드 가운데 그 라이브러리의 설정 객체를 직접 만들고 다루던 코드는 어떤 일을 겪겠는가?
- 퀴즈: Q7

## 힌트

### Q2
1. 표시가 선언에 붙는지, 타입이 쓰이는 자리에 붙는지를 먼저 생각하라.
2. 타입이 쓰이는 자리마다 붙는 표시라면, 배열 선언에서는 요소 타입 앞과 대괄호 앞이 서로 다른 자리다. 옛 표시는 지워지지 않고 앞날이 예고된 상태다.
3. `@Nullable Object[] array`는 요소 nullable · 배열 non-null, `Object @Nullable [] array`는 요소 non-null · 배열 nullable이고, 이는 JSpecify가 `@Target(TYPE_USE)`이기 때문이다. 남은 한 걸음: `org.springframework.lang`의 옛 애노테이션들은 7.0에서 어떤 처지가 되었나.

### Q3
1. 그동안 이 기능이 어디에 있었는지와, 7.0이 그것을 어느 모듈로 옮겼는지를 떠올려라.
2. 켜는 애노테이션이 하나 있고, 쓰는 길은 애노테이션으로 적는 쪽과 객체를 만들어 부르는 쪽 둘이다. 리액티브 반환 타입은 따로 다뤄진다.
3. 재시도와 동시성 제한은 `spring-context` 코어에 내장되었고, `@EnableResilientMethods`로 켜며, 선언적으로 `@Retryable` · `@ConcurrencyLimit`, 프로그래밍 방식으로 `RetryTemplate` + `RetryPolicy`를 쓴다. 남은 한 걸음: `Mono`/`Flux`를 돌려주는 메서드에서는 재시도가 무엇으로 걸리나.

### Q4
1. 흐름도의 첫 화살표와, 마름모 갈림길에서 나가는 세 갈래를 보라.
2. 호출은 먼저 프로그래밍 방식의 실행 메서드로 넘어간다. 예외가 나면 시도 수에 따라 한 갈래는 기다린 뒤 되돌아가고, 다른 갈래는 밖으로 나간다.
3. `@Retryable` 호출은 `RetryTemplate.invoke()`로 넘어가고, 예외 & 시도 < `maxRetries`이면 `delay` · `jitter` · `multiplier`를 적용해 대기한 뒤 `RetryTemplate.invoke()`로 되돌아간다. 남은 한 걸음: 시도가 `maxRetries`에 이르면 무엇이 일어나나.

### Q5
1. 7.0이 코어로 들인 회복성 둘 가운데 재시도가 아닌 쪽을 떠올려라.
2. 메서드에 붙이는 애노테이션 하나로 동시 실행 수의 상한을 정한다. 원문 주석은 상한을 1로 둘 때의 뜻도 따로 적는다.
3. `@ConcurrencyLimit(10)`처럼 붙여 동시 실행 수를 제한하고, 원문은 이것이 가상 스레드 환경에서 특히 유용하다고 적는다. 남은 한 걸음: 값을 1로 두면 무엇이 되나.

### Q6
1. 요청의 판 번호가 몇 자리로 끊겨 읽히는지와, 핸들러의 판 번호 뒤에 붙은 기호 하나를 보라.
2. 판 번호는 세 자리 표기로 파싱되고, 뒤에 기호가 붙은 판은 범위를 뜻한다. 헤더에서 읽겠다는 결정은 웹 설정 클래스의 한 메서드에서 한다.
3. 요청 버전은 `major.minor.patch` 시맨틱 버전으로 파싱되고, `"1.2+"`는 그 이후 버전까지 커버하는 baseline 버전이라 `1.3` 요청을 받는다. 남은 한 걸음: 헤더 `API-Version`에서 읽게 하려면 `configureApiVersioning`에서 무엇을 부르나.

### Q7
1. Jackson 3에서 이름이 바뀐 패키지와 바뀌지 않은 패키지를 나눠 보라.
2. 라이브러리 본체의 패키지는 바뀌었고, 애노테이션 클래스의 패키지는 남았다. 영향은 본체를 직접 다루는 코드에 간다.
3. Jackson 3은 패키지가 `tools.jackson`으로 바뀌었지만 애노테이션 클래스 `com.fasterxml.jackson.annotation`은 잔존한다. 남은 한 걸음: 그래서 원문이 영향을 받는다고 적은 코드는 무엇인가.

### Q1
1. 원문이 6.0과 7.0에 각각 붙인 역할을 한 마디씩 찾고, 「영향과 의의」의 마지막 불릿을 보라.
2. 6.0은 큰 전환으로 바닥을 깔았고, 7.0은 그 위에서 바깥 생태계에 맞춰 줄을 맞췄다. 그 위에 다시 무언가가 빌드된다.
3. 6.0은 네임스페이스 전환과 AOT/네이티브 이미지의 토대를 놓았고, 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬했다. 남은 한 걸음: 「영향과 의의」는 무엇이 7.0 위에 빌드되어 새 세대의 베이스라인을 형성한다고 하나.

### Q8
1. 원문의 마이그레이션 목록 끝에 붙은 기조 한 줄을 찾고, 그 안의 낱말 하나가 널 애노테이션에 붙은 표시와 같은지 보라.
2. 기조는 파괴적 변경을 피하는 쪽이고, 널 애노테이션은 그 기조의 낱말 그대로 처리되었다. 지운 쪽은 앞 세대가 남겨 둔 것이다.
3. 기조는 파괴적 변경보다 관리된 deprecation을 통한 부드러운 업그레이드 경로이고, `org.springframework.lang`의 널 애노테이션은 deprecated로 표시되어 JSpecify로 대체된다. 남은 한 걸음: 지운 `javax.annotation` · `javax.inject`는 원문의 말로 무엇이었나.

## 정답의 요소

### Q2
- `@Nullable Object[] array`는 요소가 nullable이고 배열 자체는 non-null이라는 뜻이다.
- `Object @Nullable [] array`는 요소가 non-null이고 배열 자체가 nullable이라는 뜻이다.
- JSpecify가 `@Target(TYPE_USE)`라서 제네릭 타입 인자 · 배열 요소 · varargs의 nullability까지 정밀하게 지정할 수 있다.
- `org.springframework.lang`의 옛 애노테이션들은 deprecated되고 JSpecify로 대체된다.

### Q3
- 재시도와 동시성 제한이 별도 프로젝트에서 `spring-context` 코어로 들어왔다.
- `@EnableResilientMethods`로 활성화한다.
- 선언적으로는 `@Retryable` · `@ConcurrencyLimit`, 프로그래밍 방식으로는 `RetryTemplate` + `RetryPolicy`를 쓴다.
- `Mono`/`Flux` 같은 리액티브 반환 타입은 Reactor의 retry 기능으로 파이프라인이 자동 데코레이트된다.

### Q4
- `@Retryable` 메서드 호출은 `RetryTemplate.invoke()`로 넘어간다.
- 예외가 나고 시도가 `maxRetries`보다 적으면 `delay` · `jitter` · `multiplier`를 적용해 대기한 뒤 `RetryTemplate.invoke()`로 되돌아간다.
- 시도가 `maxRetries`에 이르면 마지막 예외가 전파된다.

### Q5
- `@ConcurrencyLimit`를 메서드에 붙여 동시 실행 수를 제한한다(예: `@ConcurrencyLimit(10)`은 동시 10개로 제한).
- 이것은 `spring-context` 코어에 내장된 회복성 기능이어서 외부 라이브러리가 필요 없고, 원문은 가상 스레드 환경에서 특히 유용하다고 적는다.
- 값을 1로 두면 인스턴스 단위 직렬화가 된다.

### Q6
- 요청 버전은 `major.minor.patch` 시맨틱 버전으로 파싱된다.
- `"1.2+"`는 그 이후 버전까지 커버하는 baseline 버전이어서 `1.3` 요청을 받는다.
- 서버는 `configureApiVersioning`에서 `ApiVersionConfigurer`로 `configurer.useRequestHeader("API-Version")`을 불러 그 헤더에서 판 번호를 읽는다.

### Q7
- Jackson 3은 패키지가 `tools.jackson`으로 바뀌었지만, 애노테이션 클래스 `com.fasterxml.jackson.annotation`은 잔존한다.
- 그래서 영향을 받는 것은 직렬화 커스터마이저 · `ObjectMapper` 설정 코드이고, 도메인 클래스의 애노테이션 import는 그대로 둘 수 있다.

### Q1
- 6.0은 `javax.*` → `jakarta.*` 전환과 AOT/네이티브 이미지의 토대를 놓은 세대다.
- 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬한 새 세대의 시작이다.
- Spring Boot 4.0이 7.0 위에 빌드되어, 자동 설정 · 모듈화와 함께 새 세대의 베이스라인을 형성한다.

### Q8
- 원문이 마이그레이션에 붙인 기조는 파괴적 변경보다 관리된 deprecation을 통한 부드러운 업그레이드 경로다.
- `org.springframework.lang`의 널 애노테이션은 지우지 않고 deprecated로 표시해 JSpecify로 대체한다 — 기조의 deprecation 경로다.
- 지운 `javax.annotation` · `javax.inject`는 6.x가 남겨 둔 잔여 `javax.*`였고, 7.0이 그것을 마저 정리했다.

## 바꾼 질문

### Q2
- `List<@Nullable String>`처럼 제네릭 인자에 널 표시를 붙일 수 있는 까닭은? — 답: JSpecify 애노테이션이 `@Target(TYPE_USE)`라서다.
- 배열 자체는 반드시 있지만 요소 몇 개가 비어 있을 수 있는 배열 필드를 JSpecify로 적으면 어느 줄인가? — 답: `@Nullable Object[] array`다.

### Q3
- 7.0에서 `@Retryable`을 쓰려면 설정 클래스에 무엇을 붙이나? — 답: `@EnableResilientMethods`를 붙인다.
- `Flux`를 돌려주는 메서드의 재시도는 무엇으로 이루어지나? — 답: Reactor의 retry 기능으로 파이프라인이 자동 데코레이트된다.

### Q4
- 원문 흐름도에서 일직선이 아니라 고리를 만드는 화살표는 어디에서 어디로 가나? — 답: 대기 칸("delay·jitter·multiplier 적용 후 대기")에서 `RetryTemplate.invoke()`로 되돌아간다.

### Q5
- `@ConcurrencyLimit(1)`을 붙인 메서드는 어떻게 실행되나? — 답: 인스턴스 단위로 직렬화된다.

### Q6
- 핸들러 하나가 `1.2` 이후의 모든 판을 맡게 하려면 판 번호를 어떻게 적나? — 답: `"1.2+"`처럼 baseline 버전으로 적는다.
- 같은 서버에 `"1.2+"` 핸들러만 있을 때 `1.5` 요청은 그 핸들러가 받나? — 답: 받는다 — `"1.2+"`는 그 이후 버전까지 커버한다.

### Q7
- Jackson 3에서 이름이 바뀐 본체 패키지와 그대로 남은 애노테이션 패키지는 각각 무엇인가? — 답: 본체는 `tools.jackson`, 애노테이션은 `com.fasterxml.jackson.annotation`이다.

### Q1
- 원문은 6.0과 7.0을 각각 어떤 세대라 부르나? — 답: 6.0은 토대를 놓은 세대, 7.0은 그 위에서 생태계 표준에 맞춰 한 단계 더 정렬한 새 세대의 시작이다.

### Q8
- 7.0의 `org.springframework.lang` 처리를 원문의 마이그레이션 기조와 이어 한 줄로 말하라. — 답: 파괴적으로 지우지 않고 deprecated로 표시해 JSpecify로 옮기게 했다 — 관리된 deprecation을 통한 부드러운 업그레이드 경로다.

## 통합
- 연결 쓰기: 「JSpecify 기반 널 안정성 (org.springframework.lang → org.jspecify)」과 「REST API 버저닝 (version 속성)」을 이어, 7.0이 옛것과 새것을 한동안 함께 두는 장치를 하나는 프레임워크 자신의 애노테이션에, 하나는 사용자의 API에 어떻게 마련했는지 써라.
- 퀴즈: Q1, Q8
