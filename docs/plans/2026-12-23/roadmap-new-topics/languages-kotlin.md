# 로드맵의 새 주제 — languages/kotlin 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 59-kotlin-test-and-junit — kotlin-test 와 JUnit (2026-12-31)

### 범위

- 테스트를 쓰고 실패 출력을 읽는 법: kotlin-test 와 JUnit 의 일 나눔(어댑터의 typealias · 클래스패스의 세 조각) · 콘솔 런처의 출력과 스택에서 내 줄 찾기 · `Asserter` 가 정하는 메시지와 예외 클래스 · `assertEquals` 의 타입 검사(`@OnlyInputTypes`)와 같음의 종류(`data class` · 배열과 `assertContentEquals` · 실수의 오차) · `assertFailsWith` 가 돌려주는 것과 놓치는 통과 · 단언 뒤의 스마트 캐스트(`assertNotNull` · `assertIs` · `assertTrue` 의 계약) · 테스트마다 새 객체와 `@BeforeTest` · `lateinit` · 돌지 않는 테스트(값을 돌려주는 함수 · 최상위 함수 · `inner` 없는 `@Nested` · 클래스 이름) · 실습의 테스트 파일이 쓰는 꼴(`@Nested inner class` · 백틱 이름 · 매개변수 테스트).
- 도구의 문법과 출력까지만 맡았다. 무엇을 검사할 것인가 · 테스트 대역 · 픽스처 전략은 `cs/testing` 을 가리켰다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`. 영역 목록(`languages/kotlin/syntax/README.md`)에 59번 줄 · 주제 수 · 분류 설명 · 겹침 표 한 줄을 더했다.

### 꼴에서 정한 것

- 정리 글의 절 골격은 Kotlin 갈래의 기존 주제(51 · 58번)를 따랐다(한눈에 · 답하려는 질문 · 동작 방식 `(N)` · 문법 · 어디서 틀리나 · 구현 세부사항 대 언어 보장 · 언제 쓰고 언제 안 쓰나 · 핵심 문장 · 관련 자료 · 용어 풀이 · 더 들어가면 · 실행 환경). 분량을 이 작업의 기준(300 ~ 450줄)에 맞추느라 기존 주제가 앞에 두는 「세 층」 · 「이 판」 절은 「구현 세부사항 대 언어 보장」과 「실행 환경」에 합쳤고, 소스는 import 와 검사 대상을 줄여 보인 곳이 있다(그렇게 적었다).
- 질문 글은 질문이 쓰는 소스를 질문마다 그 몸 안에 넣었다. 문항 수는 10(기존 Kotlin 주제는 11 안팎)으로 두어 단계 학습의 절 아홉과 통합 하나에 하나씩 맞췄다. 테스트 이름이 답을 말하지 않도록 질문 글의 소스는 정리 글의 것과 이름을 다르게 둔 곳이 있다(5번 · 8번).
- 분류 칸에 `도구`를 새로 썼다. 기존 분류(`문법` · `표준 API` · `관용구`) 어디에도 stdlib 밖의 테스트 라이브러리가 들지 않아서다. 목록의 26번 뒤 줄들은 링크가 없는 꼴이지만 새 줄은 01 ~ 25번처럼 폴더 링크를 달았다.
- 이 갈래의 기존 글은 별표(★)로 무게를 나타낸다. 새 글은 정리 글에서는 쓰지 않고 질문 글과 정답 글에서만 핵심 문항 · 핵심 까닭에 하나씩 썼다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `kotlin.test` · `kotlin-test` · `assertFailsWith` · `assertEquals` · `junit` 을 찾았다. kotlin-test 의 문법과 출력 읽기를 맡은 글은 없었다(`languages/kotlin/syntax/34` 가 `kotlin.test.fail` 을 `Nothing` 의 예로 한 번 쓴다).
- Java 갈래의 61번 주제(JUnit Jupiter 테스트와 단언 — 이 브랜치에는 아직 없고 다른 브랜치에 있다)가 콘솔 런처의 네 상태와 요약 · `assertThrows` · `assertAll` · 매개변수 테스트의 공급원 · 런처의 클래스 이름 무늬를 깊게 다룬다. 이 글은 그 가운데 Kotlin 에서 달라지는 것(어댑터 · 타입 검사 · 계약 · 식 본문과 최상위 함수 · `inner`)에 무게를 두고, 공통인 것은 짧게 쓰고 경로를 글자로 가리켰다(폴더가 이 브랜치에 없어 링크로 만들지 않았다).
- `cs/testing/11-test-data-and-fixtures`(픽스처) · `cs/testing/12-test-smells-and-xunit-patterns`(단언 스타일) · `playground/java/java-testing/04-junit5-nested`(`@Nested` 의 준비가 쌓이는 차례)는 다시 쓰지 않고 가리켰다.
- `languages/kotlin/syntax/04`(스마트 캐스트의 조건) · `16`(`lateinit`) · `22`(`data class` 의 `equals`) · `27`(`inner`) · `51`(계약 · `require` 와 `check`)이 정의한 것은 다시 설명하지 않고 가리켰다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다).

- kotlin-test 의 소스 — kotlinc 2.4.20 배포본의 `kotlin-test-sources.jar` · `kotlin-test-junit5-sources.jar` 를 풀어 읽었다: `Annotations.kt`(네 typealias · `Test` 의 KDoc) · `JUnitSupport.kt`(`JUnit5Contributor` · `JUnit5Asserter`) · `AsserterLookup.kt`(`ServiceLoader` · `DefaultAsserter`) · `Assertions.kt`(시그니처 · 계약 · `@OnlyInputTypes` · `lazyMessage` 오버로드의 `@SinceKotlin("2.4")` · `assertFailsWith` · `Asserter` 의 기본 구현과 메시지) · `AssertionsImpl.kt`(`checkResultIsFailure` 의 `isInstance` 와 메시지) · `Utils.kt`(`messagePrefix` · 실수 비교) · `AssertContentEqualsImpl.kt`. 같은 파일이 저장소의 태그 `v2.4.20` 아래에 있는 것을 목록으로 확인했다. <https://github.com/JetBrains/kotlin/tree/v2.4.20/libraries/kotlin.test>
- kotlin-test 의 모듈 문서(`Module.md`, 태그 `v2.4.20`) — 「independently of the test framework being used」와 모듈의 목록.
- Kotlin 문서 — Gradle 설정의 「Set dependencies on test libraries」(기본은 JUnit 4 용 · `useJUnitPlatform()`) · 「Test Java code using Kotlin and JUnit」 · 코딩 규약의 「Names for test methods」. <https://kotlinlang.org/docs/gradle-configure-project.html> · <https://kotlinlang.org/docs/coding-conventions.html>
- JUnit User Guide 6.1.3 — Test Classes and Methods(값을 돌려주지 않는다 · `private` 금지 · Kotlin 의 `suspend` 와 `runTest`) · Nested Tests(「Only non-static nested classes …」) · Test Instance Lifecycle(per-method · Kotlin 에서의 per-class) · Test Execution Order(「deterministic but intentionally nonobvious」) · Console Launcher(클래스 이름의 기본 무늬 · 종료 코드 · `--fail-if-no-tests`) · Stack Trace Pruning · Discovery Issues · Assertions(Kotlin Assertion Support). <https://docs.junit.org/6.1.3/overview.html> 아래의 쪽들.
- 판의 확인 — Maven Central 의 `junit-platform-console-standalone` · `kotlin-test-junit5` 메타데이터(JUnit 정식 판 6.1.3 · 6.2.0-M1, Kotlin 2.5.0 · 2.5.20-Beta1)와 저장소의 릴리스 목록(v2.4.20 2026-09-07 · v2.5.0 2026-12-02).

### 돌린 실험과 돌리지 못한 것

- 환경: kotlinc 2.4.20 · Temurin JDK 21.0.5 · `junit-platform-console-standalone-6.1.3.jar` · 리눅스 x86-64. `kotlinc` 로 컴파일하고 콘솔 런처의 `execute --disable-ansi-colors --disable-banner --details-theme=ascii --scan-classpath` 로 돌렸다.
- 돌린 것: 클래스패스 셋으로의 컴파일과 `javap`(`q1`) · 상태 셋과 스택(`e1` · `s2`) · 두 `Asserter` 의 메시지(`e2` · `q3`) · 메시지의 평가 횟수와 `lazyMessage` 의 옵트인 오류(`e9`) · 타입 검사의 컴파일 오류(`e3c` · `s4`) · 같음의 종류 열 가지(`e3` · `q4`) · `assertFailsWith` 여덟 가지(`e4` · `s5` · `q5`) · 스마트 캐스트(`e5` · `s6`) · 생명 주기와 `lateinit`(`e6` · `s7` · `q7`) · 돌지 않는 테스트 아홉 가지와 `--select-class` · `--fail-if-no-tests`(`e7` · `s8` · `s8b` · `q8`) · `@Nested` 와 매개변수 테스트(`e8` · `s9`) · 통합 문항과 고친 파일(`q10` · `v10`) · 단계 학습의 바꾼 질문(`v1` · `v2` · `v5` · `v8` · `v9` · `w1` · `w4` · `w4b` · `w5` · `w10`).
- 질문 글의 소스 블록 열여섯 개는 돌린 파일과 글자까지 같은 것을 기계로 대조했다.
- 출력에서 뺀 것: 엔진 셋의 줄 · `MethodSource […]` 줄 · 경고의 시각 줄과 `Source:` 줄 · 실패 목록의 일부 · 컨테이너의 수와 요약의 일부 줄 · 걸린 시간 · 컴파일 오류의 소스 인용 줄.
- 돌리지 않은 것: Gradle · Maven 에서의 실행 · Kotlin 2.5.0 · JUnit 5.x · JUnit 4 와 TestNG 어댑터 · `@BeforeAll` 과 per-class 생명 주기 · `assertAll` 등 JUnit 의 Kotlin 용 단언 · `suspend` 테스트와 `runTest` · 멀티플랫폼(JS · Native).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/kotlin/syntax/34-exceptions-nothing-and-try-expression/2-summary.md` 의 「관련 자료」 — "예외가 나와야 하는 경우를 테스트로 쓰는 법(`assertFailsWith`): `../59-kotlin-test-and-junit/`".
- `languages/kotlin/syntax/51-preconditions-require-check-error-todo/2-summary.md` 의 「관련 자료」 — "`require` · `check` 를 테스트로 확인하는 법과 단언의 계약: `../59-kotlin-test-and-junit/`".
- `languages/kotlin/syntax/27-nested-and-inner-classes/2-summary.md` 의 「관련 자료」 — "`inner` 가 없으면 JUnit 의 `@Nested` 묶음이 돌지 않는 예: `../59-kotlin-test-and-junit/`".
- `cs/testing/12-test-smells-and-xunit-patterns/2-summary.md` 의 「관련 주제·근거」 — "kotlin-test 의 단언 문법과 실패 메시지 읽기: `languages/kotlin/syntax/59-kotlin-test-and-junit`".
- `cs/README.md` 8절의 「Java · Kotlin의 기본」 줄 — "kotlin-test 로 쓴 테스트를 읽는 법: `languages/kotlin/syntax/59-kotlin-test-and-junit`".
- Java 갈래의 61번 주제가 병합되면 — 이 글의 (2) · (9) · 「실행 환경」에서 경로를 글자로 적은 세 곳을 링크로 바꾸고, 목록의 「Java 와 짝으로 볼 때」 표에 "59 kotlin-test | 61 JUnit Jupiter" 줄을 더한다.

### 확인하지 못한 것

- 사이트의 실습 러너가 쓰는 Kotlin · JUnit 의 판과 런처의 옵션. 글에는 `cs/README.md` 8절이 적은 것(쓸 수 있는 라이브러리 · 클래스 이름으로 줍는다)만 옮겼다. 러너의 판이 다르면 메시지의 글자와 경고 문구가 다를 수 있다.
- Kotlin 2.5.0 의 kotlin-test 가 2.4.20 과 같은지. 소스도 실행도 2.4.20 만 봤다.
- 값을 돌려주는 `@Test` 와 `inner` 없는 `@Nested` 가 「경고와 함께 빠진다」는 JUnit 6.1.3 의 실행 결과다(규칙 자체는 User Guide 에 있다). JUnit 5.x 에서 경고가 같은 꼴인지는 보지 않았다.
- `object` 안의 테스트가 돈 것 · 스택에 `kotlin.test` 의 프레임이 남는 것 · 테스트가 도는 차례는 이 판의 실행 결과다. 글에 관찰로 적었다.
- `assertEquals(1L, 1)` 이 컴파일되는 까닭을 「리터럴이 `Long` 으로 읽힐 수 있어서」라고 적은 것은 실행 결과(컴파일되고 통과한다)에 붙인 설명이다. 언어 명세의 해당 문장과 대조하지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 아홉이 정리 글의 제목과 같은 것 · 상대 링크의 실재 · 울타리의 짝 · 정답 글로 가는 링크가 없는 것은 따로 대조했다. `check_notes.py` 를 이 폴더에 직접 걸면 `cs/` 전용 규칙(7절 골격 · 제목의 경로)에서만 걸린다 — 같은 꼴의 기존 주제(`languages/shell/syntax/03`)와 같다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조

kotlin-test 의 소스(태그 `v2.4.20`) · JUnit User Guide 6.1.3 · Kotlin 문서 · Maven Central 과 저장소의 릴리스 목록을 새로 받아 정리 글의 사실 문장 약 90개를 대조했고, 질문 글의 소스 전부와 단계 학습의 바꾼 질문 대부분을 다른 자리에서 다시 돌렸다. 인용 · 판 번호 · 실행 결과의 상태와 수는 맞았다. 고친 것은 정리 글의 열한 대목, 정답 글의 여섯 대목, 단계 학습의 두 줄이다 — `inner` 없는 `@Nested` 도 이름이 무늬에 맞으면 따로 돈다는 것 · 런처의 실패 목록은 스택을 예외마다 열 줄에서 자르므로 내 줄이 안 보일 수 있다는 것(`MutableTestExecutionSummary` 의 기본값 10) · `assertEquals` 가 막는 것은 무관한 타입의 비교뿐이라는 것 · 비교까지 `Asserter` 에게 넘긴다고 모든 단언에 대해 말한 문장 · 파일 이름이 `Test` 로 시작하면 최상위 함수에도 경고가 나온다는 것 · 블록이 값을 낼 때의 `assertFailsWith` 메시지 · 컴파일 오류와 결과 줄의 차례를 줄여 옮기고 밝히지 않은 곳 · 5번의 `fourth` 가 출금이 막힌다는 것 자체는 확인한다는 것. 남은 약한 곳 — 「확인하지 못한 것」의 항목은 그대로이고, 본문이 가리키는 Java 갈래의 61번 주제는 그 브랜치가 병합되기 전까지 열리지 않는다. 영역 목록의 「진행 — 25 / 58」 줄은 이 주제 전부터 실제 폴더 수와 맞지 않아 손대지 않았다.

## 60-gradle-kotlin-dsl-and-compiler-plugins — Gradle Kotlin DSL 과 컴파일러 플러그인 (2026-12-31)

### 범위

- 빌드 파일을 Kotlin 코드로 읽는 법: `build.gradle.kts` 가 컴파일된다는 것과 Groovy DSL 과의 차이(오타가 드러나는 때) · `plugins { }` 와 타입 안전 접근자(언제 생기고 언제 없나) · 접근자가 없을 때의 꼴(문자열 이름 · `configure<T>` · `named<T>`) · `=` 로 넣는 `Property` 와 그것을 가능하게 하는 assignment 컴파일러 플러그인 · 폐기 예정인 위임 프로퍼티(`by registering` 등) · Kotlin Gradle 플러그인의 `jvmToolchain` 과 `compilerOptions`.
- 빌드 파일이 컴파일 결과를 바꾸는 두 장치: 컴파일러 플러그인이 컴파일러에게 전해지는 꼴(`-Xplugin` · `-P`) · all-open 이 클래스 파일에서 바꾸는 것(메타 애너테이션 · 상위 클래스 · 직접 적은 `final` · `spring` 프리셋 · 메서드에만 붙인 표시) · KSP 의 자리(새 파일만 만든다 · 만든 파일의 위치 · 확장 함수로 컴파일되는 꼴) · 라운드와 증분 처리(`Dependencies` · 같은 이름의 파일을 두 번 만드는 실패 · 소스를 덜 등록한 aggregating 출력의 조용한 오답).
- 파일: `1-question.md`(10문항) · `2-summary.md`(415줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`. 영역 목록(`languages/kotlin/syntax/README.md`)에 60번 줄 · 주제 수 · 분류 설명 · 겹침 표 한 줄을 더했고, 「뺀 것」 표의 두 줄(컴파일러 플러그인 · Gradle Kotlin DSL)에 「60 으로 넣었다」를 덧붙였다.

### 꼴에서 정한 것

- 59번 주제의 꼴을 그대로 따랐다(절 골격 · 질문마다 그 몸 안에 소스 · 별표는 질문 글과 정답 글에서만 · 분류 `도구`). 우선 칸은 분석의 등급대로 B 로 두었다.
- 질문 글의 빌드 파일에는 첫 줄에 `// (가) build.gradle.kts` 같은 주석을 두었다. 정답 글의 오류 줄 번호는 그 주석까지 든 파일을 돌린 것이다(질문 글의 코드 블록을 기계로 꺼내 파일로 만들어 돌렸다 — 1 ~ 8번 · 10번). 9번의 처리기 소스는 줄여 보였고 돌린 것은 전체 소스다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `all-open` · `allopen` · `KSP` · `kapt` · `Kotlin DSL` · `build.gradle.kts` · `컴파일러 플러그인` 을 찾았다. 깊게 다룬 글은 없었다 — `languages/kotlin/syntax/19` 의 「더 들어가면」과 `languages/kotlin/언어-특성/README.md` 9절이 all-open 과 kapt · KSP 를 한두 문장으로 언급하고, 영역 목록의 「뺀 것」 표가 둘을 뺀 주제로 적고 있었다.
- Java 갈래의 62번 주제(Gradle 의 작업 그래프와 의존성 해소 — 이 브랜치에는 없고 다른 브랜치에 있다)가 빌드의 세 단계 · `register` 의 지연 구성 · `UP-TO-DATE` · 의존성 구성과 버전 충돌을 깊게 다루고 「Kotlin DSL 의 문법 자체와 Kotlin 컴파일러 플러그인은 다루지 않았다」고 적는다. 이 글은 그 자리만 맡았고, 지연 구성과 `doLast` 는 한 문장으로 쓰고 경로를 글자로 가리켰다(폴더가 이 브랜치에 없어 링크로 만들지 않았다).
- `cs/engineering-practice/07`(빌드가 그래프인 까닭 · 재현 가능 빌드) · `cs/language/19`(의존성 해소)는 다시 쓰지 않고 가리켰다.
- `languages/kotlin/syntax/13`(확장 함수의 컴파일 꼴과 정적 디스패치) · `17`(위임 프로퍼티) · `19`(`final` 기본값과 Spring 의 프록시) · `35`(애너테이션) · `37`(리시버 지정 람다)이 정의한 것은 다시 설명하지 않고 가리켰다.
- `languages/kotlin/syntax/39` 와 영역 목록이 링크하는 `history/spring/kotlin-and-spring.md` 는 이 브랜치에 없어서 가리키지 않았다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다. HTML 은 태그만 걷어 내고 읽었다).

- Gradle User Manual 9.9.4 — Kotlin DSL Primer(「Everything in a Kotlin DSL script is Kotlin code…」 · 스크립트가 구성 단계에 컴파일된다 · 타입 안전 접근자가 정해지는 때와 없는 네 경우 · `configure<T>` · `the<T>` · `named<T>` · 컨테이너 API · 지연 프로퍼티의 `=` · 스크립트에 쓰는 컴파일러 인자와 SAM-with-receiver) · Upgrading within Gradle 9(「Deprecation of Kotlin DSL delegated properties」와 바꿀 꼴의 표). <https://docs.gradle.org/9.9.4/userguide/kotlin_dsl.html> · <https://docs.gradle.org/9.9.4/userguide/upgrading_version_9.html>
- Gradle 저장소의 태그 `v9.9.4` — `BtaCompiler.kt`(스크립트 컴파일에 sam-with-receiver · assignment 플러그인을 등록하는 줄) · `PropertyExtensions.kt`(`Property<T>.assign`, 「@since 8.2」) · `SupportsKotlinAssignmentOverloading.java` · `KotlinBuildScript.kt`. <https://github.com/gradle/gradle/tree/v9.9.4/platforms/core-configuration/kotlin-dsl>
- Kotlin 문서 — Configure a Gradle project(KGP 와 Kotlin 의 판 번호 · KGP 와 Gradle 의 호환 표 · 목표 판 검사와 기본 모드 · 툴체인이 하는 일) · Compiler options in the Kotlin Gradle plugin(세 층 · `Kotlin compiler args:` · `kotlinOptions` 의 폐기) · Compiler plugins(정의 · 목록 · 「unstable」) · All-open · Kotlin-spring(애너테이션 목록 · 메타 애너테이션) · No-arg · kapt. <https://kotlinlang.org/docs/gradle-configure-project.html> 등.
- KSP 문서 — 개요(정의 · 한계 두 가지 · 컴파일에서의 차례 · 지원 판) · Getting started(모듈 셋의 길잡이 · 만든 파일의 위치 · IDE 의 unresolved) · Multiple-round processing · Incremental processing · Running KSP from the command line · Migrate from kapt to KSP. <https://kotlinlang.org/docs/ksp-overview.html> 등.
- Kotlin 저장소의 태그 `v2.4.20` — `AllOpenPluginNames.kt`(프리셋 넷과 그 애너테이션 목록) · `AllOpenPlugin.kt`.
- 판의 확인 — `services.gradle.org/versions/current`(9.9.4) · `JetBrains/kotlin` 과 `google/ksp` 의 릴리스 목록(v2.5.0 2026-12-02 · v2.4.21 2026-10-08 · KSP 2.3.16 2026-12-16) · Maven Central 의 KSP 아티팩트 목록.

### 돌린 실험과 돌리지 못한 것

- 환경: Gradle 9.9.4(안에 든 Kotlin 2.4.21) · Kotlin Gradle 플러그인 2.4.20 · KSP 2.3.16 · kotlinc 2.4.20 · Temurin JDK 21.0.5(툴체인 실험은 JDK 17.0.13) · 리눅스 x86-64. Gradle 의 사용자 폴더를 실험 자리 안에 따로 두고 돌렸다.
- 돌린 것: 스크립트의 암묵 리시버(`e1`) · 접근자가 있는 경우와 없는 경우 여섯(`e2a` ~ `e2f`) · `plugins` 블록에서 본문의 변수 쓰기 · 타입 없는 `named` · 없는 작업 이름 · `by registering` 의 경고(`e3a` ~ `e3d` · `e3s`) · Kotlin DSL 과 Groovy DSL 의 오타(`e4k` · `e4g`) · KGP 의 기본 목표 판과 `--debug` 의 컴파일러 인자(`e5`) · 툴체인 17(`e5t`) · 목표 판 어긋남(`e5m`) · `allWarningsAsErrors`(`e5b`) · `jvmTarget = "21"` 의 `assign` 오류(`e5c`) · `kotlinOptions`(`e5d`) · kotlinc 로 all-open 과 하위 클래스 컴파일 · `spring` 프리셋(`e6`) · Gradle 로 all-open 과 넘어간 `-Xplugin` · `-P`(`e7`) · KSP 모듈 셋과 만든 파일 · `javap` · `ksp` 줄 지우기(`e8a`) · 라운드와 증분 네 실행(`e8`) · 같은 이름의 파일과 aggregating 출력(`e8f`) · 질문 글의 소스(`q1` ~ `q8` · `q10`) · 단계 학습의 바꾼 질문(`v1a` · `v1b` · `v2` · `v4` · `v10`).
- 출력에서 뺀 것은 정리 글의 「실행 환경」에 적었다.
- 돌리지 않은 것: Kotlin 2.5.0 과 KGP 2.5.0 · kapt · no-arg 와 `kotlin-jpa` · 실제 Spring 과 그 프록시 · Maven 에서의 설정 · 멀티플랫폼의 KSP · KSP 의 명령줄 실행 · 기호를 다음 라운드로 미루는 처리기 · `kotlinDslAccessorsReport` 와 `help --task` · 버전 카탈로그와 `buildSrc` · 컴파일러 플러그인을 직접 만드는 일.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/kotlin/syntax/19-inheritance-open-final-override/2-summary.md` 의 「더 들어가면」 첫 항목 — "(컴파일러 플러그인 자체는 이 목록에서 뺀 주제다 …)"를 "all-open 이 클래스 파일에서 무엇을 바꾸는지는 `../60-gradle-kotlin-dsl-and-compiler-plugins/`"로 바꾼다.
- `languages/kotlin/syntax/59-kotlin-test-and-junit/2-summary.md` 의 (1) 마지막 불릿 「이 글은 Gradle 로 돌리지 않았다」 뒤 — "빌드 파일을 읽는 법: `../60-gradle-kotlin-dsl-and-compiler-plugins/`".
- `languages/kotlin/syntax/39-java-interop-annotations/2-summary.md` 의 표에서 「Spring 이 클래스를 `open` 으로 요구한다」 줄의 셋째 칸 — "`../60-gradle-kotlin-dsl-and-compiler-plugins/`".
- `languages/kotlin/syntax/37-lambdas-with-receiver-and-type-safe-builders/2-summary.md` 의 「관련 자료」 — "리시버 지정 람다로 된 실제 DSL 인 Gradle 의 빌드 파일: `../60-gradle-kotlin-dsl-and-compiler-plugins/`".
- `languages/kotlin/언어-특성/README.md` 9절의 all-open · kapt 문단 — "클래스 파일과 만들어진 파일로 확인하는 법: `../syntax/60-gradle-kotlin-dsl-and-compiler-plugins/`".
- `cs/engineering-practice/07-build-systems-and-reproducibility/2-summary.md` 의 「관련 주제·근거」 — "Kotlin 프로젝트의 빌드 파일 읽기: `languages/kotlin/syntax/60-gradle-kotlin-dsl-and-compiler-plugins`".
- Java 갈래의 62번 주제가 병합되면 — 이 글의 들머리 · (4) · 「실행 환경」에서 경로를 글자로 적은 곳을 링크로 바꾸고, 62번의 「경계」 줄 「Kotlin DSL 의 문법 자체와 Kotlin 컴파일러 플러그인은 다루지 않았다」에 이 주제의 경로를 단다.

### 확인하지 못한 것

- **KGP 가 목표 판을 적지 않았을 때 넘기는 기본값.** Kotlin 문서의 한 대목은 `jvmTarget` 의 기본값이 1.8 로 옮겨진다고 적는데, 이 실행(KGP 2.4.20 · Gradle 9.9.4 · JDK 21)에서는 `-jvm-target 21` 이 넘어가 클래스 파일이 65 였다. 글에는 관찰로 적고 문서와 다르다고 밝혔다. 어느 판부터 이렇게 됐는지와 문서의 그 대목이 낡은 것인지는 확인하지 않았다.
- **Gradle 9.9.4 와 KGP 2.4.20 의 조합.** Kotlin 문서의 표는 KGP 2.4.20 ~ 2.4.21 이 완전히 지원하는 Gradle 을 9.7.0 까지로 적는다. 9.9.4 에서 경고 없이 돌았다는 것까지만 봤다. KSP 2.3.16 의 지원 범위는 문서가 2.3.15 에 대해 적은 것(KGP 2.3.20 ~ 2.4.x)을 옮겼고 2.3.16 의 표는 따로 확인하지 않았다.
- jar 나 옵션이 빠진 all-open 이 조용히 지나가는 것 · `@Component` 를 붙인 `data class` 가 열리고 `copy` 는 `final` 로 남는 것 · `kspKotlin` 이 처리기 없이도 지나가는 것 · `summaryCount` 가 1 이 되는 것은 이 판의 실행 결과다. 문서에 그 문장이 있는지는 보지 않았다(마지막 것은 증분 처리 문서의 aggregating 규칙에 붙인 설명이다).
- `languageVersion` 이 `val` 이라는 것은 Gradle 의 Java API(게터만 있는 `Property`)에서 읽은 것이다. assignment 플러그인이 없을 때 나올 오류를 따로 돌려 보지는 않았다.
- 스크립트의 맨 위 이름이 `Project` 의 것이라는 설명은 문서의 「object backing the script」와 실행 결과(`name` · `version`)에 기댔다. 스크립트 클래스가 `Project` 에 위임하는 구조(`KotlinBuildScript` 는 소스에서 폐기 예정으로 표시돼 있다)는 글에 적지 않았다.
- 단계 학습의 바꾼 질문 가운데 Q6 의 첫째(`final fun pay`) · Q7 의 첫째(클래스에도 `@Transactional`) · Q5 의 첫째(`compilerOptions` 블록 없이 `jvmToolchain(17)` 만)는 같은 규칙을 보인 다른 실행(`audit` · `LoanService` · `e5t`)에서 옮긴 답이고 그 꼴 그대로는 돌리지 않았다. Q8 의 둘째는 KSP 문서의 문장이다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 아홉이 정리 글의 제목과 같은 것(정리 글에서 기계로 옮겼다) · 상대 링크의 실재 · 울타리의 짝 · 정답 글로 가는 링크가 없는 것은 따로 대조했다. `check_notes.py` 를 이 폴더에 직접 걸면 `cs/` 전용 규칙(7절 골격 · 제목의 경로)에서만 걸린다 — 59번과 같다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조

Gradle 9.9.4 의 Kotlin DSL Primer 와 업그레이드 안내서 · Gradle 소스(태그 `v9.9.4`) · Kotlin 문서(KGP 설정 · 컴파일러 옵션 · 플러그인 목록 · all-open · kotlin-spring · kotlin-jpa · no-arg · kapt · KSP 다섯 쪽) · Kotlin 소스(태그 `v2.4.20`) · 릴리스 목록을 새로 받아 정리 글의 사실 문장 약 110개를 대조했고, 질문 글의 소스 전부(1 ~ 10번)와 단계 학습의 바꾼 질문 대부분을 다른 자리에서 새 Gradle 사용자 폴더로 다시 돌렸다. 인용 · 판 번호 · 오류의 글자 · `javap` 결과 · 라운드의 줄은 맞았다. 고친 것은 정리 글의 여덟 가지, 정답 글의 두 가지, 단계 학습의 힌트 셋이다 — 「오타는 어느 줄도 돌기 전에 걸린다」를 본문에 대한 말로 좁힌 것(`plugins { }` 안의 `println` 은 본문의 오류보다 먼저 찍혔다. 정리 글 (1)의 제목과 단계 학습의 절 이름을 함께 바꿨다) · `version` 의 숫자가 컴파일러의 판이라는 것은 `compilerVersion` 을 따로 정하지 않았을 때라는 것 · `jvmTarget` 기본값의 출처를 없는 대목 이름으로 가리킨 것 · `kotlin-jpa` 가 no-arg 뿐 아니라 all-open 도 감싼다는 것 · `object` 와 중첩 클래스는 열리지 않는다는 관찰 · `data class` 의 `component1` 도 `final` 로 남는다는 것 · 출처가 말하지 않은 「옛 방식인 kapt」 · 16번 주제의 「접근자」(게터 · 세터)와 다른 말이라는 것 · 답을 미리 말하던 Q4 · Q9 · Q10 의 셋째 힌트. Gradle 플러그인은 `plugins.gradle.org` 에서, all-open 의 컴파일러 플러그인 jar 는 Maven Central 에서 온 것을 `--debug` 로그로 확인해 「확인하지 못한 것」에서 뺐다. 남은 약한 곳 — 기본 `-jvm-target 21` 이 문서의 1.8 과 다른 까닭은 그대로 모르고, `compilerVersion` · kapt · `kotlin-jpa` 는 문서로만 적었고, Java 갈래의 62번 주제는 그 브랜치가 병합되기 전까지 열리지 않는다.
