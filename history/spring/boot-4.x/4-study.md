# history/spring/boot-4.x — 학습

## 절

### 릴리스 정보
- 읽기 전 질문: 「한눈에」대로 4.0은 Java 17 baseline을 유지하면서 Java 25를 1급 지원한다. 최소 버전과 1급 지원을 따로 적는다면, Java 17 서버만 가진 팀과 Java 25로 올린 팀에게 각각 무슨 뜻이겠는가? 자바 말고도 앱을 짜고 빌드하는 데 버전을 맞춰 두어야 할 것이 있다면 무엇이 떠오르는가?
- 퀴즈: Q1

### 코드베이스 모듈화 (모놀리식 자동 설정 jar의 분리)
- 읽기 전 질문: 「한눈에」의 공구 통 그림대로 3.x까지는 모든 기술의 자동 설정이 한 jar에 들어 있었다. 이것을 기술별로 쪼갠다면, 사용자가 자기에게 필요한 조각만 고르게 하는 수단으로 1.x 편의 무엇을 다시 쓰겠는가? 쪼갠 뒤에도 옛날처럼 한꺼번에 받고 싶은 팀을 위해서는 무엇을 마련하겠는가?
- 퀴즈: Q2

### HTTP 엔드포인트 API 버저닝 (자동 설정)
- 읽기 전 질문: 한 엔드포인트의 응답 모양을 바꿔야 하는데, 옛 클라이언트들은 아직 옛 모양을 기대한다. 같은 주소에 판을 둘 두려면, 요청이 어느 판을 원하는지를 무엇에 실어 알리게 하겠는가? Boot가 이 기능을 켜는 일을 맡는다면, 사용자에게 어디에 무엇을 적게 하겠는가?
- 퀴즈: Q3

### JSpecify 널 안정성
- 읽기 전 질문: API가 자리마다 "여기에 null이 올 수 있다 / 없다"를 표시해 둔다고 하자. 패키지 안의 거의 모든 자리가 null을 받지 않는다면, 표시를 어느 쪽에 붙이는 것이 적게 들겠는가? 그 표시가 바뀌면, 그 API를 부르던 다른 언어의 코드는 어떤 영향을 받을 수 있겠는가?
- 퀴즈: Q4

### Jackson 3 기본화
- 읽기 전 질문: 「시대적 배경」대로 4.0은 직렬화 스택의 세대 교체를 한다. 라이브러리의 대버전이 바뀌면서 좌표의 앞자리와 일부 클래스 이름까지 바뀐다면, 앱 쪽에서 고쳐야 할 곳은 어디어디겠는가? 당장 옮기지 못하는 팀을 위해 프레임워크는 무엇을 어떤 조건으로 남겨 둘 수 있겠는가?
- 퀴즈: Q5

### 그 외 변경
- 읽기 전 질문: 앞 절들에서 4.0은 자동 설정을 기술별 모듈과 그 스타터로 나눴다. 메트릭 · 트레이스를 표준 규약으로 내보내는 기능, 테스트에서만 쓰는 자동 설정 — 이 둘은 이 새 구조 안에서 각각 어떤 꼴로 자리를 잡겠는가?
- 퀴즈: Q6

### 마이그레이션 관점 (3.x → 4.0)
- 읽기 전 질문: 앞 절에서 deprecated는 아직 동작하지만 앞으로 없앨 예정이라는 표시였다. 3.x에서 그 표시가 붙은 클래스 · 프로퍼티를 쓰는 앱이 대버전을 건너면 그것들은 어떻게 될 수 있겠는가? 3.2를 쓰는 팀이라면 4.0으로 곧장 뛰겠는가, 중간에 한 곳을 들르겠는가 — 들른다면 거기서 무엇을 하겠는가?
- 퀴즈: Q7

## 힌트

### Q1
1. 원문이 이 절에서 "최소"와 "1급"을 어떻게 나눠 적었는지, 그리고 자바 말고 어떤 도구에 선을 그었는지 보라.
2. 자바의 바닥은 그대로 두었고, 최신 LTS는 따로 받아들였다. 언어와 네이티브 빌드 도구에도 바닥이 있다.
3. 최소 자바는 Java 17(호환 유지)이고 Java 25는 그와 별개로 1급 지원이므로, Java 17 팀도 4.0을 쓸 수 있다. 남은 한 걸음: Kotlin 2.1로 네이티브 빌드를 하는 팀은 원문의 어느 baseline 두 개 때문에 무엇을 올려야 하나.

### Q2
1. 3.x와 4.0에서 자동 설정이 각각 몇 덩어리로 실려 오는지 그려 보라.
2. 3.x는 모든 기술의 것이 한 jar에, 4.0은 기술마다 모듈과 스타터가 따로다. 이득은 안 쓰는 기술의 몫을 싣지 않는 데서 온다.
3. 3.x는 `spring-boot-autoconfigure` 한 jar(3.5에서 약 2 MiB)에 모든 기술의 자동 설정을 담았고, 4.0은 이를 기술별 모듈로 나눠 이 서비스는 `spring-boot-data-jdbc` · `spring-boot-flyway`만 끌어온다. 남은 한 걸음: 무엇을 싣지 않아 무엇 셋이 개선되나.

### Q3
1. 기능을 켜는 자리와, 메서드가 자기 판을 밝히는 자리를 나눠 보라.
2. 켜는 것은 설정 파일의 프로퍼티이고, 판은 매핑 애너테이션의 속성으로 밝힌다. 부르는 쪽도 같은 속성을 쓰고, 그 구현은 Boot가 만든다.
3. `spring.mvc.apiversion.*`(예: `use.header=API-Version`)로 켜고, `@GetMapping(..., version = "1.1")`로 메서드가 맡는 판을 밝힌다. 남은 한 걸음: `@HttpExchange` 인터페이스만 선언한 쪽에 Boot는 무엇을 해 주나.

### Q4
1. 표시를 붙이는 기본값이 어느 쪽인지, 그리고 그 표시의 주인이 바뀌었는지 보라.
2. 패키지 전체를 한 번에 "null 아님"으로 선언하고 예외에만 표시한다. 그 바람에 전에는 표시가 없던 Spring API가 null 가능으로 드러난다.
3. 4.0은 JSpecify를 채택해 `@NullMarked`로 기본 non-null을 두고 null 가능한 곳만 `@Nullable`로 표시하며, `org.springframework.lang`은 deprecated된다. 남은 한 걸음: 원문의 주의는 Kotlin 프로젝트에 무엇이 왜 생긴다고 적나.

### Q5
1. 빌드 파일의 좌표와 코드의 클래스 이름, 두 곳을 따로 보라.
2. 좌표의 앞자리가 새 이름으로 바뀌고, 일부 클래스는 이름이 바뀐다. 옛 판은 모듈 하나로 남지만 표시가 붙어 있다.
3. groupId가 `com.fasterxml.jackson` → `tools.jackson`으로, `Jackson2ObjectMapperBuilderCustomizer`가 `JsonMapperBuilderCustomizer`로 바뀐다. 남은 한 걸음: Jackson 2는 어느 모듈로, 어떤 상태로 남나.

### Q6
1. 새로 생긴 스타터 하나와, 자리를 옮긴 테스트 애너테이션을 찾아라.
2. 내보내기는 새 스타터가 맡고, 테스트 자동 설정은 자기 기술의 모듈로 갔다. 그 이동은 4.0 첫 축과 모양이 같다.
3. OTLP로 내보내려면 `spring-boot-starter-opentelemetry`를 쓰고, `@AutoConfigureDataJdbc` 등 테스트 자동 설정은 대응 모듈로 이동했다. 남은 한 걸음: 테스트 쪽 변화는 4.0의 어느 방향과 같은가.

### Q7
1. 3.x에서 경고만 내던 것이 4.0에서 어떻게 되는지 보라.
2. 원문은 3.x 라인의 마지막 판에 먼저 들르라고 하고, 거기서 할 일을 하나 정해 둔다.
3. 먼저 최신 3.5.x로 올려 deprecation 경고를 모두 제거한 뒤 4.0으로 간다. 남은 한 걸음: 이 순서를 권하는 까닭은 3.x의 deprecated가 4.0에서 어떻게 되기 때문인가.

### Q8
1. 4.0의 스타터 리네임 목록과, 모듈화 절의 그림에 나온 기술 모듈 이름을 나란히 놓아 보라.
2. 웹 MVC 앱의 스타터는 새 이름을 얻었고, 모듈화 절은 기술 모듈마다 자체 스타터가 있다고 적는다. 그림에도 웹 MVC 모듈이 있다.
3. `spring-boot-starter-web`은 `spring-boot-starter-webmvc`로 바뀌고, 모듈화 절의 그림에는 기술 모듈 `spring-boot-webmvc`가 있어 둘이 `webmvc`로 짝을 이룬다. 남은 한 걸음: 점진적 마이그레이션을 위해 원문이 함께 제공된다고 적은 스타터는 무엇인가.

## 정답의 요소

### Q1
- 4.0의 최소 자바는 Java 17(호환 유지)이어서 Java 17 서버에서도 쓸 수 있다.
- Java 25는 최소 버전과 별개로 1급 지원되는 최신 LTS다 — 바닥과 1급 지원은 서로 다른 칸이다.
- Kotlin 2.2+와 GraalVM 25+가 baseline이므로, Kotlin 2.1로 네이티브 빌드를 하던 팀은 둘을 먼저 올려야 한다.

### Q2
- 3.x에서는 모든 기술의 자동 설정이 `spring-boot-autoconfigure` 한 jar에 들어 있었다(1.0의 182 KiB → 3.5의 약 2 MiB).
- 4.0은 이를 기술별 작은 모듈로 나누고 각 모듈이 자체 스타터를 가져, 이 서비스는 `spring-boot-data-jdbc` · `spring-boot-flyway` 같은 필요한 모듈만 끌어온다.
- 사용하지 않는 기술의 메타데이터를 싣지 않아 의존성 트리 · 시작 시간 · 네이티브 이미지가 개선된다.

### Q3
- 4.0은 Framework 7의 API 버저닝을 자동 설정으로 통합해, `spring.mvc.apiversion.*` / `spring.webflux.apiversion.*` 프로퍼티로 켠다(예: `spring.mvc.apiversion.use.header=API-Version`).
- 컨트롤러 메서드는 매핑의 `version` 속성(`version = "1.1"`)으로 자기가 맡는 판을 밝힌다.
- `@HttpExchange` 인터페이스도 버전 속성을 지원하고, Boot가 classpath에 따라 RestClient 또는 WebClient 백엔드로 구현체를 자동 생성한다.

### Q4
- 4.0은 JSpecify를 채택해 `@NullMarked`로 기본을 non-null로 두고 null 가능한 곳만 `@Nullable`로 표시한다(`org.springframework.lang`은 deprecated).
- Kotlin 프로젝트에서는 기존에 non-null로 가정하던 Spring API가 nullable로 표기되면서 타입 불일치 컴파일 오류가 날 수 있다.

### Q5
- 4.0에서 Jackson 3.0이 기본이 되고, groupId가 `com.fasterxml.jackson` → `tools.jackson`으로 바뀐다.
- 일부 클래스가 리네임된다 — `Jackson2ObjectMapperBuilderCustomizer` → `JsonMapperBuilderCustomizer`.
- Jackson 2는 `spring-boot-jackson2` 모듈로 남지만 deprecated 형태(마이그레이션 유예용)로만 제공된다.

### Q6
- OTLP로 메트릭 · 트레이스를 내보내는 데는 4.0에 신설된 `spring-boot-starter-opentelemetry`를 쓴다.
- 테스트 자동 설정도 모듈별로 분리되어 `@AutoConfigureDataJdbc` 등이 대응 모듈로 이동했다.
- 테스트 쪽 변화는 자동 설정을 기술별 모듈로 나눈 모듈화와 같은 방향이다.

### Q7
- 원문의 권장 경로는 최신 3.5.x로 먼저 올려 deprecation 경고를 모두 제거한 뒤 4.0으로 가는 것이다.
- 3.x에서 deprecated였던 클래스 · 메서드 · 프로퍼티는 4.0에서 제거되기 때문이다.

### Q8
- 4.0에서 `spring-boot-starter-web`은 `spring-boot-starter-webmvc`로 리네임된다.
- 모듈화 절은 기술별 모듈이 각자 자체 스타터를 갖는다고 적고, 그림의 웹 MVC 모듈 `spring-boot-webmvc`와 새 스타터가 `webmvc`로 짝을 이룬다.
- 점진적 마이그레이션을 위해 Classic Starter POM도 제공된다.

## 바꾼 질문

### Q1
- Java 25로 올린 팀에게 4.0의 "1급 지원"은 무엇을 뜻하나? — 답: 최소 버전(Java 17)과 별개로, 최신 LTS인 Java 25를 공식으로 받아들였다는 뜻이다.
- 4.0으로 네이티브 이미지를 빌드하려면 GraalVM은 몇 이상이어야 하나? — 답: GraalVM 25 이상이다.

### Q2
- 원문이 든 수치로, `spring-boot-autoconfigure` jar는 1.0과 3.5 사이에 어떻게 변했나? — 답: 1.0(2014)의 182 KiB에서 3.5의 약 2 MiB로 비대해졌다.
- 4.0이 쪼갠 기술별 모듈의 수를 원문은 어떤 단서와 함께 적나? — 답: "2차 출처 기준" 약 47개다.

### Q3
- WebFlux 앱에서 API 버저닝을 켜는 프로퍼티의 앞부분은? — 답: `spring.webflux.apiversion.*`이다.
- `@HttpExchange` 인터페이스 `AccountService`에는 메서드 본문이 없는데도 호출이 된다. 왜인가? — 답: Boot가 classpath에 따라 RestClient 또는 WebClient 백엔드로 구현체를 자동 생성하기 때문이다.

### Q4
- 4.0에서 `@Nullable` 표시는 어느 패키지의 것을 쓰나? — 답: `org.jspecify.annotations`다(Spring 자체 `org.springframework.lang`은 deprecated).
- 자바로만 짠 Boot 앱과 견주어, 원문이 4.0의 널 안정성에 대해 따로 주의를 단 쪽은? — 답: Kotlin 프로젝트다 — non-null로 가정하던 Spring API가 nullable로 표기되면서 타입 불일치 컴파일 오류가 날 수 있다.

### Q5
- 4.0으로 올린 빌드 파일에서 Jackson 3의 groupId는 무엇으로 적나? — 답: `tools.jackson`이다.

### Q6
- 4.0에서 OTLP로 메트릭 · 트레이스를 내보내는 스타터의 이름은? — 답: `spring-boot-starter-opentelemetry`다.

### Q7
- 3.5.x에서 deprecation 경고가 남은 채 4.0으로 올리면, 그 경고가 가리키던 클래스는 4.0에서 어떻게 되나? — 답: 제거된다.

### Q8
- 3.x의 `spring-boot-data-mongodb`는 4.0에서 어떤 이름이 되나? — 답: `spring-boot-mongodb`다.

## 통합
- 연결 쓰기: 「JSpecify 널 안정성」 · 「Jackson 3 기본화」 · 「릴리스 정보」를 이어, 「영향과 의의」가 JSpecify 널 안정성 · Jackson 3 · Jakarta EE 11을 한데 묶어 "표준 수렴"이라 부르는 까닭을 셋이 각각 4.0에게 무엇을 기준으로 삼게 했는지로 써라(Spring 자체의 표기 · 옛 판과 견주어도 좋다).
- 퀴즈: Q8
