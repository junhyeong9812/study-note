# 로드맵의 새 주제 — languages/spring 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 01-bean-lifecycle-and-scopes — 빈의 수명과 범위 (2026-12-31)

### 범위

- 빈 하나가 쓸 수 있게 되기까지의 차례(생성자 · 주입 · Aware · 초기화 콜백 셋 · 후처리기), 초기화 콜백이 프록시를 입히기 전의 객체에서 도는 것, 싱글턴의 기동 때 생성과 `@Lazy`, 초기화 실패 때의 기동 중단, 소멸 콜백의 차례와 `close` · 셧다운 훅, `@Bean` 의 소멸 메서드 추론, 범위 여섯과 프로토타입의 수명, 싱글턴이 프로토타입을 쓰는 세 길(`ObjectProvider` · `@Lookup` · 범위 프록시).
- 제안에는 주제 이름만 있어 범위를 여기서 정했다. 축은 "컨테이너가 내 객체에 언제 무엇을 하는가"이고, Spring Boot 없이 `AnnotationConfigApplicationContext` 로만 보였다.
- 갈래의 첫 주제라 `languages/spring/README.md` 를 함께 만들었다(주제 목록에는 쓰인 01번 줄만 — 뒤 주제는 쓰는 워커가 줄을 더한다). 뿌리 이름은 작업 목록의 `area_path` 대로 `languages/spring` 으로 두었고, `languages/config-formats` 처럼 `syntax/` 단 없이 주제 폴더를 바로 둔다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합 · 새 질문 하나) · `metadata.md`.

### 꼴에서 정한 것

- 정리 글 · 정답 글의 절 골격은 `languages/shell/syntax`(그 바탕인 `languages/go/syntax`)를 따랐다. 세 층의 이름은 「문서의 보장 / 구현(이 판) / 이 PC의 관찰」로 두었다 — Spring 에는 표준이 없고 참조 문서와 Javadoc 이 약속의 자리이기 때문이다.
- 질문 글은 번호 줄 하나에 질문 하나이고, 질문이 쓰는 소스는 그 질문의 몸 안에 코드 블록으로 넣었다. 질문의 소스는 정리 글의 실험과 글자가 조금 달라(찍는 글자가 답을 미리 말하지 않게) 질문마다 따로 돌렸다.
- `languages/` 는 `check_notes.py --all` 이 보지 않는다. 그래서 질문과 정답의 번호(1 ~ 9) · 단계 학습의 절 이름과 꼴(검사기의 `study_errors` 를 불러 오류 0) · 코드 블록의 언어 이름 · 상대 링크의 실존 · 정답 글로 가는 링크가 없는 것을 따로 대조했다. `check_question_form.py` 는 이 폴더를 본다(PASS).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `history/` · `opensource/` · `issue/` 에서 `PostConstruct` · `BeanPostProcessor` · `@Scope` · `ObjectProvider` · `DisposableBean` · prototype 을 찾았다. 판정은 (나) — 일부가 다뤄져 있어 그 부분은 짧게 쓰고 가리켰다.
- `cs/software-design/25-dependency-injection-and-composition-root` 4절과 실험 B 가 Captive Dependency 의 원리와 "싱글턴이 스레드 범위 빈을 붙잡는" 실험(직접 주입 · `ObjectProvider` · 범위 프록시)을 다룬다. 여기서는 그 원리와 스레드 범위 실험을 다시 쓰지 않고 가리켰다. 대신 거기에 없는 것 — 프로토타입을 싱글턴에 주입한 경우 · `@Lookup` · 프로토타입에 건 범위 프록시 · 프로토타입의 소멸 콜백 — 을 돌렸다.
- `cs/software-design/32-inversion-of-control-and-framework-flow` 가 `@PostConstruct` 를 후처리기가 부르는 호출 스택을 싣는다. 스택은 다시 싣지 않고 가리켰다.
- `opensource/spring-framework/architecture/bean-creation` · `container-refresh` 가 같은 차례를 소스로 따라간다. 소스의 길은 가리키기만 하고, 구현 층의 근거로 쓴 세 자리만 이름을 적었다.
- `issue/java/spring/framework-default-contracts` 의 "`@PostConstruct` 는 바깥 시스템의 준비를 보장하지 않는다"는 사례는 한 문장으로 가리켰다.
- 순환 참조 · 생성자 주입과 필드 주입의 비교는 `cs/software-design/25` 가 다루므로 쓰지 않았다. 빈을 등록하는 법과 조건부 빈은 02번, 프록시가 만들어지는 법과 자기 호출은 03번의 몫이라 한 줄씩만 두었다.

### 연 출처

원문을 받아 읽었다(받은 날의 시계는 2027-01-02).

- Spring Framework 참조 문서(쪽의 `version` 이 7.1.1) — Customizing the Nature of a Bean(콜백의 차례 · 날 객체에서의 호출 · 싱글턴 생성 잠금 · `Lifecycle` · 셧다운 훅) · Bean Scopes(범위 여섯 · 프로토타입의 수명 · 범위 프록시) · Container Extension Points(`BeanPostProcessor`) · Lazy-initialized Beans · Using depends-on · Method Injection(`@Lookup`) · Using the @Bean Annotation(소멸 메서드 추론 · `proxyMode`) · Using @PostConstruct and @PreDestroy · Classpath Scanning(`@SessionScope` 의 정의). <https://docs.spring.io/spring-framework/reference/core/beans/factory-nature.html> 과 같은 자리의 쪽들.
- Javadoc `BeanFactory` — 초기화 · 소멸 메서드의 전체 차례. <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/beans/factory/BeanFactory.html>
- 소스(`spring-projects/spring-framework` 태그 `v7.1.1`) — `DisposableBeanAdapter`(소멸 메서드 추론) · `DefaultSingletonBeanRegistry.destroySingletons`(등록의 거꾸로) · `AbstractApplicationContext.refresh`(실패 때 `destroyBeans`) · `AbstractAutowireCapableBeanFactory.initializeBean` · `RequestScope`(기본 `proxyMode`) · `SimpleThreadScope`.
- Spring Boot 참조 문서 원본(`spring-projects/spring-boot` 태그 `v4.2.1` 의 `spring-application.adoc`) — Application Exit 의 셧다운 훅 문장.
- JDK 21 `Runtime` 의 Javadoc — 종료 절차가 시작되는 경우와 `halt`. <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Runtime.html>
- Maven Central 의 `spring-context` 메타데이터 — 지금의 최신 판이 7.1.1 임을 확인.

### 돌린 실험과 돌리지 못한 것

- 환경: Spring Framework 7.1.1 · jakarta.annotation-api 3.0.0 · Temurin 21.0.5 · Ubuntu 24.04.5 LTS. `javac` 로 엮고 `java -cp` 로 돌렸다(빌드 도구 없음).
- 돌린 것: 콜백의 차례(`E1Order`) · 날 객체와 대리 객체(`E2Raw`) · 기동 때 생성과 `@Lazy`(`E3Eager`) · 프로토타입과 세 길(`E4Prototype`) · 생성과 소멸의 차례(`E5Destroy`) · 초기화 실패(`E6Fail`) · 셧다운 훅(`E7Hook`) · 프로토타입의 범위 프록시와 등록되지 않은 범위(`E8Scope`) · 소멸 메서드 추론(`E9Infer`) · 질문의 소스 일곱(`Q1` ~ `Q8`) · 단계 학습의 바꾼 질문에 적은 답의 확인(`VMore`).
- 출력은 표준 출력만 실었고 글자를 고치지 않았다.
- 돌리지 않은 것: Spring Boot(셧다운 훅을 스스로 건다는 문장) · 웹 범위 넷(`request` · `session` · `application` · `websocket`)의 실제 동작 · `SmartLifecycle` 의 단계와 30초 · XML 설정. 문서의 문장만 옮기고 글에 "돌리지 않음"을 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/software-design/25-dependency-injection-and-composition-root/2-summary.md` 의 「4. 객체 수명(lifestyle)과 Captive Dependency」 끝 또는 관련 자료 — "Spring 에서 범위와 콜백을 쓰는 법 · 프로토타입의 수명은 `languages/spring/01-bean-lifecycle-and-scopes`".
- `cs/software-design/32-inversion-of-control-and-framework-flow/2-summary.md` 의 수명 주기 상태 기계 줄 아래 — 같은 주제로 가는 링크(콜백의 차례와 소멸).
- `opensource/spring-framework/architecture/bean-creation/README.md` 의 「다루지 않는 것」 — "쓰는 쪽에서 본 차례는 `languages/spring/01-…`".
- `languages/java/syntax/16-annotations` · `58-reflection` 의 「관련 자료」 — "애너테이션을 읽어 객체를 만들고 치우는 컨테이너는 `languages/spring/01-…`".
- `languages/README.md` 의 「축 ② 문법·API」 — Spring 갈래(`spring/`)를 더한다(지금은 "대상 언어 11개"로 적혀 있고 이 갈래는 언어가 아니며 `syntax/` 단이 없다).

### 확인하지 못한 것

- `@Component` 로 등록한 빈의 `close()` 가 `AutoCloseable` 일 때만 불린다는 것은 7.1.1 의 소스와 출력에서 본 것이다. 참조 문서에서 같은 문장을 찾지 못해 구현 층에 넣었다.
- 기동이 실패했을 때 이미 만든 싱글턴을 치우는 것도 같다(소스의 주석과 출력).
- "잡을 수 없는 시그널로 죽으면 셧다운 훅이 돌지 않는다"는 JDK 문서에서 그 문장을 찾지 못해 글에 쓰지 않았다. `halt` 가 종료 절차를 거치지 않는다는 데까지만 적고 시그널은 `cs/os/06-signals` 를 가리켰다.
- 작업 지시의 오늘(2026-12-31)과 이 PC의 시계(2027-01-02)가 다르다. 초안 날짜는 지시대로 2026-12-31 로 적었고, 글에는 실험을 돌린 날짜를 적지 않았다.
