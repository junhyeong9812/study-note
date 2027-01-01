# 로드맵의 새 주제 — languages/java 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 61-junit-jupiter-tests-and-assertions — JUnit Jupiter 테스트와 단언 (2026-12-31)

### 범위

- 테스트를 쓰고 실패 출력을 읽는 법: 테스트 메서드의 꼴과 통과의 뜻 · 콘솔 런처의 출력(네 상태 · 요약 · 종료 코드 · 실패 블록의 스택) · `assertEquals` 의 메시지와 인자의 자리 · 같음의 종류(`equals` · 배열 · `double` 의 오차 · `assertSame`) · `assertThrows` 와 그것이 놓치는 통과 · `assertAll` · 테스트마다 새 인스턴스와 `@BeforeEach` · `@ParameterizedTest` · 돌지 않은 테스트(표시 없는 메서드 · 규칙을 어긴 `@Test` · 런처의 클래스 이름 무늬).
- 도구의 문법과 출력까지만 맡았다. 무엇을 검사할 것인가 · 테스트 대역 · 픽스처 전략은 `cs/testing` 을 가리켰다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(401줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`. 영역 목록(`languages/java/syntax/README.md`)에 61번 줄 · 주제 수 · 분류 설명 · 겹침 표 한 줄 · 「더한 주제」 한 줄을 더했다.

### 꼴에서 정한 것

- 정리 글의 절 골격은 Java 갈래의 기존 주제(58 · 60번)를 따랐다(한눈에 · 답하려는 질문 · 동작 방식 `(N)` · 문법 · 어디서 틀리나 · 구현 세부사항 대 언어 보장 · 언제 쓰고 언제 안 쓰나 · 핵심 문장 · 관련 자료 · 용어 풀이 · 더 들어가면 · 실행 환경). 분량은 이 작업의 기준(300 ~ 450줄)을 따라 기존 주제(650 ~ 850줄)보다 짧다.
- 질문 글은 Java 갈래의 꼴(`N. 제목 (유형)` 한 줄 + 소스 + 작은 물음들)로 쓰고, 질문이 쓰는 소스를 질문마다 그 몸 안에 넣었다. 문항 수는 10(기존 Java 주제는 12 안팎)으로 두어 단계 학습의 절 아홉과 통합 하나에 하나씩 맞췄다.
- 분류 칸에 `도구`를 새로 썼다. 기존 분류(`문법` · `표준 API` · `관용구`) 어디에도 JDK 밖의 테스트 라이브러리가 들지 않아서다.
- 「구현 세부사항 대 언어 보장」의 층은 「Java 언어 / JUnit 의 문서가 약속한 것 / 소스에서 읽은 것 / 이 판의 관찰」로 두었다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `junit` · `jupiter` · `assertEquals` · `assertThrows` 를 찾았다. Jupiter 의 문법과 출력 읽기를 맡은 글은 없었다.
- `cs/testing/11-test-data-and-fixtures` 가 테스트마다 새 인스턴스 · 기본 실행 순서 · 공유 픽스처의 실험을 깊게 다룬다. 이 글은 새 인스턴스를 짧은 실험 하나로만 보이고 순서와 픽스처 전략은 가리켰다.
- `cs/testing/12-test-smells-and-xunit-patterns` 가 단언 스타일 여덟 가지(`assertAll` · 반복문 · 매개변수 테스트 포함)의 비교 실험을 싣는다. 이 글은 `assertAll` 과 `@ParameterizedTest` 의 문법과 출력만 두고 「몇 개를 둘 것인가」는 가리켰다.
- `playground/java/java-testing/04-junit5-nested` 가 `@Nested` 와 `@BeforeEach` 가 쌓이는 차례를 다룬다. `@Nested` 는 쓰지 않고 가리켰다.
- `languages/java/syntax/16`(애너테이션의 유지 범위) · `25`(예외의 전파와 `throws`) · `27`(`equals`) · `34`(`import static`) · `60`(인자가 먼저 평가됨)이 정의한 것은 다시 설명하지 않고 가리켰다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다).

- JUnit User Guide 6.1.3 — Overview(세 하위 프로젝트 · Java 17 이상) · Annotations · Test Classes and Methods(가시성 규칙 · 표준 테스트 클래스의 예) · Display Names · Assertions(메시지는 마지막 인자 · `Supplier` 는 실패할 때만 · `assertAll` 의 예 · 미리 끊는 시간 제한의 경고 · 다른 단언 라이브러리) · Assumptions(`TestAbortedException`) · Exception Handling(잡히지 않은 예외는 실패 · `throws` 절 · Jupiter 는 두 실패를 가르지 않음 · `assertThrows` 와 `assertThrowsExactly`) · Disabling Tests · Test Execution Order(「deterministic but intentionally nonobvious」) · Test Instance Lifecycle · Parameterized Classes and Tests(행마다 따로 보고 · `@ValueSource` · `@CsvSource` · `@MethodSource` · 인자 수의 검증 · 필요한 의존성) · Console Launcher(종료 코드 · `--include-classname` 의 기본 무늬 · `--fail-if-no-tests` · `--details`). <https://docs.junit.org/6.1.3/overview.html> 아래의 쪽들.
- 저장소 `junit-team/junit-framework` 태그 `r6.1.3` 의 `junit-jupiter-api/src/main/java/org/junit/jupiter/api/` — `Test.java`(javadoc · `@Retention(RUNTIME)`) · `Assertions.java`(클래스 javadoc의 Object Equality 문단) · `AssertionFailureBuilder.java`(`expected: <%s> but was: <%s>` · ` ==> ` · 글자가 같을 때의 `클래스@해시<값>`) · `AssertionUtils.java`(`double` 비교 · `objectsAreEqual`) · `AssertEquals.java` · `AssertThrows.java` · `AssertAll.java` · `AssertSame.java` · `AssertArrayEquals.java`(받아 두고 메시지의 근거로는 실행 출력을 썼다). <https://github.com/junit-team/junit-framework/tree/r6.1.3>
- 판의 확인 — Maven Central 의 `junit-platform-console-standalone` 메타데이터와 저장소의 릴리스 목록: 정식 판 6.1.3(2026-08-07) · 6.2.0-M1(2026-11-15) · 5.14.5(2026-11-27).
- `org.opentest4j.AssertionFailedError` · `MultipleFailuresError` 가 `AssertionError` 를 잇는 것은 받은 jar 에 `javap` 를 돌려 확인했다.

### 돌린 실험과 돌리지 못한 것

- 환경: Temurin JDK 21.0.5 · `junit-platform-console-standalone-6.1.3.jar` · 리눅스 x86-64. `javac` 로 컴파일하고 콘솔 런처의 `execute --disable-ansi-colors --details-theme=ascii --scan-classpath` 로 돌렸다.
- 돌린 것: 네 상태가 섞인 실행과 XML 보고서(`e1`) · 단언 열여덟 줄의 메시지와 `Supplier` 의 호출 수(`e2`) · `assertThrows` 열 가지(`e3`) · 줄줄이 단언 · `assertAll` · `record` 비교(`e4`) · 생명 주기와 준비의 실패(`e5`) · 반복문 대 매개변수 테스트 · 남는 인자(`e6`) · 표시 없는 메서드와 규칙을 어긴 `@Test`(`e7`) · 이름이 무늬에 맞지 않는 클래스의 네 가지 실행(`e7b`) · `@DisplayName` 과 XML 의 이름(`e8`) · `NaN` 과 `-0.0`(`e9`) · 질문 글의 소스 그대로(`q1` · `q5` · `q7` · `q8` · `q10a` ~ `q10c`) · 단계 학습의 바꾼 질문 둘(`E1_ENV=CI` · 람다 셋이 모두 어긋난 `assertAll`).
- 출력에서 뺀 것: 엔진 셋의 줄 · `MethodSource […]` 줄 · 컨테이너의 수 · 걸린 시간 · 후원 안내 줄.
- 돌리지 않은 것: `assertTimeout` · `assertTimeoutPreemptively` · `@TestInstance(PER_CLASS)` · `@RepeatedTest` · `@TestFactory` · AssertJ · Gradle · Maven 에서의 실행 · JDK 17 · 25 에서의 실행 · JUnit 5.x 에서의 실행.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/java/syntax/16-annotations/2-summary.md` 의 「관련 자료」 — "런타임 애너테이션을 엔진이 읽어 메서드를 부르는 예: `../61-junit-jupiter-tests-and-assertions/`".
- `languages/java/syntax/25-exceptions/2-summary.md` 의 「관련 자료」 — "예외가 나와야 하는 경우를 테스트로 쓰는 법(`assertThrows`): `../61-junit-jupiter-tests-and-assertions/`".
- `cs/testing/12-test-smells-and-xunit-patterns/2-summary.md` 의 「관련 주제·근거」 — "JUnit Jupiter 의 단언 문법과 실패 메시지 읽기: `languages/java/syntax/61-junit-jupiter-tests-and-assertions`".
- `playground/java/java-testing/04-junit5-nested/2-summary.md` 의 「관련 자료」 — "`@Test` · 단언 · 런처 출력의 기본: `languages/java/syntax/61-junit-jupiter-tests-and-assertions`".
- `cs/README.md` 8절의 「Java · Kotlin의 기본」 줄 — "JUnit Jupiter 로 쓴 테스트를 읽는 법: `languages/java/syntax/61-junit-jupiter-tests-and-assertions`".

### 확인하지 못한 것

- 사이트의 실습 러너가 쓰는 JUnit 의 판과 런처의 옵션. 글에는 `cs/README.md` 8절이 적은 것(클래스 이름으로 줍는다 · 결과의 테스트 이름 꼴)만 옮겼다. 러너의 판이 6.1.3 과 다르면 메시지의 글자와 경고 문구가 다를 수 있다.
- `@BeforeEach` 가 던진 뒤에도 `@AfterEach` 가 도는 것, 콘솔의 실패 목록이 스택을 열 줄에서 자르는 것, XML 보고서가 중단을 `skipped` 로 세는 것은 돌려서 본 것이다. 문서에서 해당 문장을 찾아 대조하지 않았고 글에 「이 판의 관찰」로 적었다.
- 규칙을 어긴 `@Test` 메서드가 「경고와 함께 빠진다」는 6.1.3 의 실행 결과다. 5.x 에서 같은지는 보지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 아홉이 정리 글의 제목과 같은 것 · 상대 링크의 실재 · 울타리의 짝은 따로 대조했다. `check_notes.py` 를 이 폴더에 직접 걸면 `cs/` 전용 규칙(7절 골격 · 제목의 경로)에서만 걸린다 — 같은 꼴의 기존 주제(`languages/c/syntax/58`)와 같다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조

정리 글의 문장과 표 줄 약 200개(기계로 센 수 — 안내 문장도 들어 있다)를 읽으며 사실을 적은 것을 User Guide 6.1.3 의 쪽 · 태그 `r6.1.3` 의 소스 · Maven Central 과 릴리스 목록을 새로 받아 대조하고, 정답 글과 단계 학습은 정리 글과 견줬다. 질문 열 개의 소스를 질문 글에서 그대로 뽑아 JDK 21.0.5 · 6.1.3 으로 다시 돌렸다(출력 · 요약의 수 · 종료 코드가 해시를 빼고 모두 같았다). 정리 글에서 열 곳을 바로잡았다 — 앞 주제의 글자와 다른 인용 · 중단의 유니코드 표시 `■` 가 빠진 것 · 중단이 되는 예외가 하나뿐이라고 한 것(JUnit 4 의 예외도 중단이다) · 메시지의 자리에 관한 User Guide 의 말(본문은 「third parameter」, 예제의 글이 「last parameter」) · 받은 쪽이 엔진이 아니라 단언인 것 · 오차 없는 `double` 비교(비트가 다른 `NaN` 둘도 통과한다) · `assertAll` 이 모으지 않는 `OutOfMemoryError` · `@MethodSource` 의 반환 · 남는 인자에 관한 경고의 뜻 · `assertTimeoutPreemptively` 가 끊는 방식. 정답 글은 두 곳(잡히지 않은 예외와 중단 · `double` 비교), 단계 학습은 답의 수를 미리 말하던 힌트 넷을 고쳤다. `assertEquals(1L, 1)` 은 컴파일한 클래스에서 `assertEquals(long, long)` 호출임을 `javap` 로 확인해 「확인하지 못한 것」에서 뺐다. 남은 약한 곳은 위 「확인하지 못한 것」의 나머지 — 러너의 판, `@AfterEach` · 스택 열 줄 · XML 의 `skipped` 는 이 판의 실행 결과에만 기댄다.

## 62-gradle-build-and-dependency-resolution — Gradle 빌드와 의존성 해소 (2026-12-31)

### 범위

- Gradle 의 빌드 파일을 읽고 출력에서 까닭을 찾는 법: 빌드의 세 단계(맨 위의 코드와 `doLast`) · Java 플러그인의 작업 그래프(묶음 작업 · `--dry-run` · `--task-graph` · `-x`) · 작업 사이의 관계 셋과 입력이 만드는 의존 · `UP-TO-DATE` 를 정하는 지문과 꼬리표 다섯 · `test` 작업(찾은 테스트가 없을 때 · 콘솔에 찍히는 것 · 건너뛴 테스트) · 의존성 구성(선언하는 통과 해소되는 클래스패스) · `api` 대 `implementation` · 버전의 충돌(가장 높은 버전 · `strictly` · 제약 · `failOnVersionConflict` · `dependencyInsight`) · 움직이는 버전과 잠금 파일.
- 도구의 출력 읽기까지만 맡았다. 빌드가 DAG 인 까닭 · 캐시 키 · 재현 가능 빌드와 버전을 고르는 규칙의 생태계별 비교는 `cs/` 의 두 글을 가리켰다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(417줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`. 영역 목록(`languages/java/syntax/README.md`)에 62번 줄 · 주제 수 · 분류 설명 · 겹침 표 한 줄 · 「더한 주제」에 한 마디를 더했다.

### 꼴에서 정한 것

- 절의 골격 · 문항 수(10) · 질문의 꼴은 앞 편(61번)을 따랐다. 분류는 61번이 만든 `도구`, 우선은 분석의 등급대로 B 로 적었다.
- 빌드 파일은 Kotlin DSL(`build.gradle.kts`)로 적었다. User Manual 이 두 DSL 을 나란히 싣는다는 것과 Groovy DSL 의 한 줄 꼴만 「문법」 절에 적었다. Kotlin DSL 의 문법 자체와 Kotlin 컴파일러 플러그인은 Kotlin 갈래의 짝 주제(분석의 N13 둘째 편)의 몫으로 남겼다.
- 「구현 세부사항 대 언어 보장」의 층은 「Java 와 JVM / Gradle 의 문서가 약속한 것 / 이 버전의 관찰」로 두었다.
- 낱말: task 는 「작업」, dependency configuration 은 「의존성 구성」 또는 「통」, version 은 「버전」(글쓰기 규칙의 낱말 표를 따랐다 — 앞 편 61번은 「판」으로 적어 두 편의 낱말이 다르다), lock file 은 「잠금 파일」, 콘솔의 `UP-TO-DATE` 같은 표시는 「꼬리표」로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `gradle` 을 찾았다(주제 스무 곳 남짓). Gradle 의 빌드 파일 · 작업 그래프 · 의존성 나무를 읽는 법을 맡은 글은 없었다.
- `cs/engineering-practice/07-build-systems-and-reproducibility` 가 빌드 = 의존 DAG + 위상 정렬 · 시각 대 내용 해시(`make` 실험) · 작업 기반 대 산출물 기반 · 캐시 키 · 재현 가능 빌드를 Maven 실험으로 깊게 다룬다. Gradle 은 문서 인용 두 곳(빌드 캐시 · 컴파일 피하기)뿐이다. 이 글은 DAG 와 해시의 까닭을 다시 설명하지 않고 가리켰고, 빌드 캐시는 「더 들어가면」에 한 줄만 두었다.
- `cs/language/19-modules-and-dependency-resolution` 이 버전을 고르는 규칙의 비교(Maven 가까운 선언 · Gradle 가장 높은 버전 · npm · Go MVS) · `NoSuchMethodError` 의 까닭(JVM 이 이름으로 다시 찾는다) · 잠금 파일의 원리를 다룬다. Gradle 은 표의 한 줄과 명령 한 줄이다. 이 글은 그 규칙이 Gradle 의 나무와 보고서에 어떻게 찍히는지와 바꾸는 선언만 다루고, 까닭과 비교는 가리켰다.
- `cs/data-structure/34-dependency-resolver`(위상 정렬) · `languages/java/syntax/61`(테스트의 문법과 콘솔 런처) · `10`(공개 범위)이 정의한 것은 다시 설명하지 않고 가리켰다.
- `playground/java/java-spring/15-spring-test` 등 `gradle` 이 걸린 나머지 글은 빌드 파일의 의존성 한 줄을 예로 보인 것이어서 겹치지 않는다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다).

- Gradle User Manual 9.9.4 — Build Lifecycle(세 단계 · 「Gradle builds the task graph before executing any task(s)」 · 부탁받은 작업만 구성) · Understanding Tasks(꼬리표 다섯의 뜻) · Controlling Task Execution(`dependsOn` · 차례 규칙은 무엇이 도는지를 바꾸지 않는다 · 끝맺음 작업 · `-x` 를 피하라는 말) · Incremental build(지문의 내용 · 「Inferred task dependencies」) · Task configuration avoidance(`register`) · The Java Plugin(작업과 그 의존의 목록 · 의존성 구성의 표 · Compilation avoidance) · The Java Library Plugin(`api` 대 `implementation` · 「Prefer the `implementation` configuration」 · POM 의 범위) · Testing in Java & JVM projects(따로 띄운 JVM · Test logging 의 표 · JUnit Platform 에서의 클래스 거르기 · 「Using JUnit 5」 · `--rerun`) · Upgrading to Gradle 9(찾은 테스트가 없으면 실패 · `failOnNoDiscoveredTests`) · Graph Resolution(충돌에서 가장 높은 버전) · Declaring Versions and Ranges(required version · `strictly` 가 내릴 수 있다) · Declaring Dependency Constraints(제약의 정의) · Platforms(`platform` · `enforcedPlatform`) · Viewing Dependencies(`(*)` · `(c)` · `dependencyInsight` 의 옵션과 고른 까닭의 표) · Locking Versions(잠금은 `strictly` 제약으로 들어간다 · `--write-locks` · `--update-locks`) · Dependency Caching(움직이는 버전의 24시간 캐시 · `--refresh-dependencies`) · Command-Line Interface(`--dry-run` · `--task-graph` 는 9.1.0 부터) · Gradle Wrapper(파일 셋의 구실 · `distributionUrl`). <https://docs.gradle.org/9.9.4/userguide/userguide.html> 아래의 쪽들.
- 버전의 확인 — <https://services.gradle.org/versions/current> 의 응답: 9.9.4 · 빌드 시각 2026-12-10.

### 돌린 실험과 돌리지 못한 것

- 환경: Gradle 9.9.4(Kotlin DSL · `--console=plain`) · Temurin JDK 21.0.5 · 리눅스 x86-64. Gradle 의 사용자 홈을 실험 폴더 안에 따로 두었다. JUnit 6.1.3 은 Maven Central 에서 받았고, 의존성 실험의 모듈(`demo:money` 1.0 · 2.0 · 2.1 · `demo:lib-a` · `demo:lib-b` · `demo:rates` 1.0 · 1.1)은 `javac` 와 `jar` 로 폴더에 Maven 꼴 저장소를 만들어 썼다.
- 돌린 것: 세 단계와 등록만 한 작업(`e1`) · Java 플러그인의 그래프와 열세 가지 실행 — `--dry-run` · `--task-graph` · `touch` · 주석 · 틀린 몸 · `-x test` · `--rerun`(`e2`) · 관계 셋과 입력 · 출력 선언(`e3`) · 두 프로젝트의 `implementation` 대 `api` 와 컴파일 피하기(`e4`) · 버전의 충돌 여섯 시나리오(`e5`) · 움직이는 버전과 잠금(`e6`) · `test` 가 테스트를 찾는 법 여섯 가지(`e7`) · `testLogging`(`e8`) · 질문 글의 소스 그대로(`q1` ~ `q10`) · 단계 학습의 「바꾼 질문」 열한 개(`alt`).
- 출력에서 뺀 것: 빈 줄 · 걸린 시간 · 구성 캐시 안내 줄 · `dependencyInsight` 의 속성 표 · `* Try:` 안내 · 폴더의 절대 경로.
- 돌리지 않은 것: 빌드 캐시(`FROM-CACHE`) · 구성 캐시 · `platform` · `enforcedPlatform` · 버전 카탈로그 · `exclude` · `onlyIf` · 래퍼(`./gradlew`)의 생성과 실행 · Groovy DSL · 병렬 실행 · 원격 저장소의 움직이는 버전 캐시(24시간) · JDK 17 · 25 와 Gradle 8.x 에서의 실행 · Maven 과의 나란한 실행.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/java/syntax/61-junit-jupiter-tests-and-assertions/2-summary.md` 의 「더 들어가면」 가운데 「Gradle · Maven 에서 돌리기」 줄 — "Gradle 의 `test` 작업이 테스트를 찾고 찍는 법: `../62-gradle-build-and-dependency-resolution/` (5)".
- `cs/engineering-practice/07-build-systems-and-reproducibility/2-summary.md` 의 「관련 주제·근거」 — "같은 원리가 Gradle 의 작업 줄(`UP-TO-DATE`)로 보이는 모습: `languages/java/syntax/62-gradle-build-and-dependency-resolution`".
- `cs/language/19-modules-and-dependency-resolution/2-summary.md` 의 「적용」 절에서 `gradle dependencyInsight` 를 적은 줄 곁이나 「관련 주제·근거」 — "Gradle 의 나무와 `dependencyInsight` 읽기 · `strictly` · 제약 · 잠금 파일의 실행 예: `languages/java/syntax/62-gradle-build-and-dependency-resolution` (8) · (9)".
- `cs/data-structure/34-dependency-resolver/2-summary.md` 에서 Gradle 의 작업 그래프를 실무 예로 든 줄 — "Gradle 이 그 그래프를 찍는 명령(`--dry-run` · `--task-graph`): `languages/java/syntax/62-gradle-build-and-dependency-resolution` (2)".

### 확인하지 못한 것

- 사이트의 실습 러너가 Gradle 을 쓰는지와 쓰는 버전. 글에는 적지 않았다.
- 실패한 `build` 에서 `jar` 가 `test` 보다 먼저 돈 것 · `actionable tasks` 의 수가 묶음 작업과 `NO-SOURCE` 를 세지 않은 것 · 같은 줄 끝의 주석과 줄 끝의 빈칸이 `.class` 를 바꾸지 않은 것 · 폴더 저장소의 새 버전이 캐시 없이 곧바로 보인 것은 돌려서 본 것이다. 문서에서 해당 문장을 찾아 대조하지 않았고 글에 「이 버전의 관찰」로 적었다. 꼬리표 `SKIPPED` 의 뜻은 문서의 두 쪽이 달리 적는다(꼬리표의 표는 `-x` 로 뺀 작업을 `SKIPPED` 에 넣고, 테스트 쪽은 그런 작업이 목록에 나타나지 않는다고 적는다) — 글은 돌려 본 쪽을 적었다.
- 찾은 테스트가 없을 때의 실패는 9.0 의 업그레이드 안내와 9.9.4 의 실행으로 확인했다. 8.x 에서 어떻게 끝나는지는 돌리지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 아홉이 정리 글의 제목과 같은 것 · 상대 링크의 실재 · 울타리의 짝은 따로 대조했다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조

정리 글의 문장과 표 줄 약 270개(기계로 센 수 — 안내 문장도 들어 있다)를 읽으며 사실을 적은 것을 User Manual 9.9.4 의 쪽들과 `services.gradle.org` 의 현재 버전을 새로 받아 대조했다. 영문 인용은 받은 쪽과 글자가 모두 같았다. 정리 글의 실험 여덟 묶음과 질문 열 개의 소스, 단계 학습의 바꾼 질문을 Gradle 9.9.4 · JDK 21.0.5 로 다시 돌렸고 걸린 시간을 빼고 작업 줄과 결과가 같았다. 정리 글에서 바로잡은 것 — `doLast` 밖의 코드가 어떤 작업을 부르든 돈다고 한 두 곳(작업의 구성 블록은 그 작업이 필요할 때만 돈다) · 실행 단계가 `doLast` 안뿐이라고 한 것(`doFirst` 도 그렇다) · `dependsOn` 만 무엇이 도는지를 바꾼다고 한 것(`finalizedBy` 도 작업을 넣는다) · `DefaultTask` 를 묶음 작업의 표시라고 한 것 · 테스트 소스가 다시 컴파일되는 때를 공개된 모양의 변화로만 적은 것(패키지 안에 보이는 메서드를 더해도 다시 돌았다) · 지문은 시각을 보지 않는다고만 한 것(수정 시각과 크기가 둘 다 그대로면 지난번 지문을 다시 쓴다 — 문서의 말이고 돌려 보니 내용을 고쳐도 `UP-TO-DATE` 였다) · 빌드 캐시가 나누는 것(지문이 아니라 출력) · JUnit 이 「jar 쪽에」 들어가지 않는다고 한 것(클래스패스) · 제약의 뜻(보통 「이 버전 이상」) · 앞 주제의 글자와 다른 인용. 공개 메서드의 반환 타입이 쓰는 쪽의 컴파일에 필요하다는 것을 (7)에 더했다(질문 7의 답이 기대는 사실이다). 질문 6에는 빠져 있던 `Main` 을 넣었고, 정답 10의 출력에서 뺀 작업 줄을 실행 환경에 밝혔고, 답을 먼저 말하던 힌트 여덟을 고쳤다. 주석 한 줄이 `.class` 를 바꾸는 까닭은 두 클래스를 `javap` 로 견줘 줄 번호 표만 달라진 것을 확인했고, `-x` 로 뺀 `test` 가 목록에 나타나지 않는 것과 JUnit Platform 에서 이름으로 거르지 않는 것은 문서의 테스트 쪽에서 해당 문장을 찾아, 셋을 「확인하지 못한 것」에서 뺐다. 남은 약한 곳은 위 「확인하지 못한 것」의 나머지와, 돌리지 않고 문서로만 적은 것(빌드 캐시 · `platform` · 래퍼 · 24시간 캐시)이다.

## 63-jdbc-statements-and-transactions — JDBC 문장과 트랜잭션 (2026-12-31)

### 범위

- `java.sql` 의 타입과 메서드가 무엇을 돌려주고 언제 던지는가: 연결 얻기(`DriverManager` 가 드라이버를 찾는 법 · `No suitable driver` · `DataSource`) · 실행 메서드 셋의 반환값 · `PreparedStatement` 의 자리표(1 부터 · 값의 자리에만 · 남는 값) · `ResultSet` 의 커서와 `NULL`(`getInt` 의 0 · `wasNull` · `getObject`) · 닫히는 차례(문장을 닫거나 다시 실행하면 결과가 닫힌다) · 자동 커밋과 `setAutoCommit(false)` · `commit` / `rollback` 의 관용구와 세이브포인트 · `SQLException` 의 `SQLState` 와 하위 클래스 · 생성된 키와 묶어 보내기.
- API 의 계약까지만 맡았다. 원자성과 격리 수준 · 연결 풀 · `@Transactional` · 인젝션의 방어 · 묶음의 성능은 `cs/` 의 글을 가리켰다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합) · `metadata.md`. 영역 목록(`languages/java/syntax/README.md`)에 63번 줄 · 주제 수 · 겹침 표 한 줄 · 「더한 주제」에 한 마디를 더했다.

### 꼴에서 정한 것

- 절의 골격 · 문항 수(10) · 질문의 꼴은 앞의 두 편(61 · 62번)을 따랐다. 분류는 `표준 API`(JDK 의 `java.sql` 모듈이다 — 실험에 쓴 드라이버만 JDK 밖이다), 우선은 분석의 등급대로 B, 선행은 작업 목록대로 26 이다.
- 「구현 세부사항 대 언어 보장」의 층은 「Java 언어 / JDBC 의 문서와 명세가 약속한 것 / 문서가 구현에 맡긴 것 / 이 드라이버와 DB 의 관찰」로 두었다. 실험의 DB 가 하나뿐이라 드라이버에 달린 결과를 이 표와 본문의 괄호로 갈라 적었다.
- 낱말: connection 은 「연결」(`cs/database` 의 글은 「커넥션」으로 적는다), statement 는 「문장」, placeholder 는 「자리표」, batch 는 「묶음」 · 「묶어 보내기」, auto-commit 은 「자동 커밋」, savepoint 는 「세이브포인트」로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `jdbc` · `PreparedStatement` 를 찾았다(예순 곳 남짓). JDBC 의 타입과 메서드 자체를 맡은 글은 없었다.
- `cs/database/13-transactions-acid` 가 자동 커밋이 기본이라는 것과 「롤백했는데 남았다」의 사고, 실패한 트랜잭션을 PostgreSQL 과 MySQL 이 달리 다루는 것을 다룬다(JDBC 는 적용 절의 코드 한 토막). 이 글은 원자성의 까닭과 DB 별 차이를 다시 설명하지 않고 가리켰다.
- `cs/database/21-connection-pooling`(풀) · `24-transaction-boundaries-in-app-code`(`@Transactional`) · `14-isolation-levels-and-anomalies`(격리 수준) · `22-database-side-timeouts`(시간 제한)는 한 줄씩 가리키기만 했다. 풀은 `DataSource` 를 소개하는 불릿 하나, 격리 수준은 상수의 이름 하나까지다.
- `cs/security/18-injection` 이 이어 붙임 대 `PreparedStatement` 를 PostgreSQL 의 서버 로그로 보이고 자리표가 안 되는 곳과 허용 목록을 다룬다. 이 글은 같은 대비를 결과의 행 수로 짧게 보이고(자리의 번호 · 남는 값 같은 API 의 규칙이 본론이다) 까닭과 방어는 가리켰다.
- `cs/reliability/40-batching-and-round-trips` 가 `addBatch` / `executeBatch` 의 성능과 부분 실패를 pgjdbc 로 다룬다. 이 글은 반환 배열과 `BatchUpdateException` 의 읽는 법만 다루고 가리켰다. 두 글의 관찰이 다르다(pgjdbc 는 자동 커밋에서도 묶음 전체가 실패, H2 는 나머지를 계속) — 글에 그 차이를 적었다.
- `languages/java/syntax/26-try-with-resources` 가 닫히는 차례와 눌린 예외를 정의한다. 다시 정의하지 않고 가리켰다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다).

- Java SE 21 API 문서 — `java.sql` 의 `DriverManager`(드라이버를 올리는 두 길 · `DataSource` 가 권하는 길이라는 말 · URL 의 꼴) · `Driver` · `Connection`(자동 커밋이 기본 · `setAutoCommit` 이 커밋하는 때 · `commit` / `rollback` 의 `Throws` · `close` 와 끝내지 않은 트랜잭션 · `setSavepoint` · `rollback(Savepoint)` · `setTransactionIsolation`) · `Statement`(열린 결과는 하나 · 실행 메서드 셋의 반환과 `Throws` · `close` 가 결과를 닫는다 · `setQueryTimeout` · `getGeneratedKeys` · `executeBatch`) · `PreparedStatement`(정의 · 자리의 번호 · `clearParameters`) · `ResultSet`(커서의 처음 자리 · 앞으로만 · 열 번호와 이름 · `getInt` 의 `NULL` · `wasNull` · 저절로 닫히는 때) · `SQLException` 과 하위 클래스 여섯 · `BatchUpdateException` · `Savepoint` · `javax.sql.DataSource`. <https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/package-summary.html> 아래의 쪽들.
- JDBC 4.3 명세(2017-07 · 유지 보수 판) — 8.5절(`SQLState` 의 앞 두 글자와 하위 클래스의 표 둘) · 9.4절(`Class.forName` 으로 올리던 코드는 그대로 돈다) · 9.6절(`DataSource`) · 9.6.4.1절(연결을 닫으면 문장이 닫힌다) · 10.1절(트랜잭션을 여는 API 는 없다 · 자동 커밋이 커밋하는 때) · 13.1.4절 · 15.2.5절(결과가 닫히는 때). <https://download.oracle.com/otn-pub/jcp/jdbc-4_3-mrel3-spec/jdbc4.3-fr-spec.pdf>
- H2 — Features(메모리 DB 는 마지막 연결이 닫히면 사라진다 · `DB_CLOSE_DELAY=-1`) · Tutorial(들어 있는 연결 풀) · 첫 쪽(버전과 날짜). <https://www.h2database.com/html/features.html>
- 다른 드라이버의 소스(출처 대조에서 더함) — pgjdbc `REL42.7.15` 의 `PSQLException.java` · `QueryExecutorImpl.java`, Connector/J `26.10.0` 의 `StatementImpl.java`.
- 버전의 확인 — Maven Central 의 `com/h2database/h2/maven-metadata.xml`: 최신 2.6.260. jar 의 SHA-1 을 같은 곳의 `.sha1` 과 맞춰 봤다.

### 돌린 실험과 돌리지 못한 것

- 환경: Temurin JDK 21.0.5 · H2 2.6.260(메모리 DB · jar 하나) · 리눅스 x86-64 · `java -cp h2-2.6.260.jar 파일.java`.
- 돌린 것: 연결과 드라이버 없는 실행(`E1`) · 실행 메서드 셋(`E2`) · 자리표의 규칙과 이어 붙임(`E3`) · `ResultSet` 의 커서 · `NULL` · 열 이름 · 다시 실행(`E4`) · 닫히는 차례와 `isClosed`(`E5`) · 연결 둘로 본 자동 커밋 일곱 가지(`E6`) · 이체 관용구 · 끝내지 않고 닫기 · 잡고 커밋 · 세이브포인트(`E7`) · 오류 아홉 가지의 `SQLState` 와 클래스 · 사슬 · 시간 제한(`E8`) · 생성된 키와 묶음 넷(`E9`) · H2 의 `JdbcDataSource` 와 `JdbcConnectionPool`(`E10`) · 질문 글의 소스 그대로(`q1` ~ `q10` — 질문 글에서 다시 뽑아 돌려 출력이 같은 것을 확인했다) · 정답과 단계 학습의 「고친 코드」 · 「바꾼 질문」(`alt`).
- 출력에서 뺀 것: 긴 메시지의 뒤쪽(`SQL statement:` 다음과 `[코드-260]`) · 행마다 찍은 값 가운데 일부. 여러 줄을 옆으로 나란히 놓거나 표로 옮긴 곳이 있다.
- 돌리지 않은 것: PostgreSQL · MySQL 과 그 드라이버(Docker 를 쓰지 않았다) · `CallableStatement` · 스크롤과 갱신이 되는 `ResultSet` · `setFetchSize` · `java.time` 타입의 대응 · `BLOB` · `CLOB` · 격리 수준 넷의 비교 · HikariCP · JDK 17 · 25 에서의 실행.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/java/syntax/26-try-with-resources/2-summary.md` 에서 `Connection` → `PreparedStatement` → `ResultSet` 을 예로 든 줄 곁이나 「관련 자료」 — "그 세 타입의 계약과 `rollback` 을 적는 자리: `../63-jdbc-statements-and-transactions/` (5) · (7)".
- `cs/database/13-transactions-acid/2-summary.md` 의 「적용」 1절(경계를 코드에서 명시한다 — JDBC) 끝이나 「관련 주제·근거」 — "`setAutoCommit` · `commit` · `rollback` 의 계약과 잡고 넘어간 예외가 남기는 것: `languages/java/syntax/63-jdbc-statements-and-transactions` (6) · (7)".
- `cs/database/24-transaction-boundaries-in-app-code/2-summary.md` 의 「관련 주제·근거」 — "프록시가 대신 부르는 JDBC 호출 자체: `languages/java/syntax/63-jdbc-statements-and-transactions`".
- `cs/security/18-injection/2-summary.md` 의 「적용」 1절(SQL — 연결 → 바인딩) 곁이나 「관련 주제·근거」 — "`PreparedStatement` 의 자리 번호 · 남는 값 같은 API 의 규칙: `languages/java/syntax/63-jdbc-statements-and-transactions` (3)".
- `cs/reliability/40-batching-and-round-trips/2-summary.md` 의 「배치의 부분 실패」 절 곁 — "`executeBatch` 의 반환 배열과 `BatchUpdateException.getUpdateCounts` 읽기, 드라이버에 따라 갈리는 결과: `languages/java/syntax/63-jdbc-statements-and-transactions` (9)".
- `cs/database/21-connection-pooling/2-summary.md` 의 「관련 주제·근거」 — "`DataSource` 와 `Connection.close()` 의 계약: `languages/java/syntax/63-jdbc-statements-and-transactions` (1) · (5)".

### 확인하지 못한 것

- 실험의 DB 가 H2 하나다. 글이 「이 드라이버의 관찰」로 적은 것 — 자동 커밋에서 `commit()` · `rollback()` 이 던지지 않은 것, 실패한 문장 뒤에도 트랜잭션이 열려 있던 것, 끝내지 않고 닫은 트랜잭션이 되돌려진 것, `executeQuery` 에 준 `UPDATE` 가 적용되지 않은 것, 묶음이 실패 뒤에도 계속된 것, 닫힌 연결의 문장이 `isClosed()` 에 `false` 를 답한 것, `AS` 를 붙인 열을 원래 이름으로 읽은 것, 풀이 돌려받으며 되돌린 것 — 이 PostgreSQL · MySQL 의 드라이버에서 어떤지는 돌리지 않았다. pgjdbc 가 하위 클래스를 던지지 않는 것과 Connector/J 가 키를 달라고 하지 않은 문장의 `getGeneratedKeys()` 에서 던지는 것은 소스로만 봤다. PostgreSQL 과 MySQL 이 실패한 트랜잭션을 달리 다룬다는 것은 `cs/database/13` 의 실험에 기댔다.
- `SQLState` 가 다섯 글자이고 앞 두 글자가 갈래라는 것은 명세 8.5절의 표(「SQL State Class」)와 실행에서 본 값까지다. SQL 표준의 본문은 열지 않았다.
- `setString(자리, null)` 이 `NULL` 을 넣는 것과 H2 가 자리표 문장의 문법을 `prepareStatement` 에서 확인하는 것은 이 드라이버의 실행 결과다.
- 질문 7의 (가)는 다른 메서드와 한 클래스에 두면 그 클래스 전체가 컴파일되지 않으므로 (가)만 든 파일로 컴파일 오류를 확인했다. 질문 글에는 다섯 메서드를 한 클래스의 꼴로 실었다.
- `languages/` 는 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 아홉이 정리 글의 제목과 같은 것 · 상대 링크의 실재 · 울타리의 짝은 따로 대조했다. `check_question_form.py` 는 이 폴더에서 PASS 다.

### 출처 대조

정리 글의 문장과 표 줄 약 300개(기계로 센 수 — 안내 문장도 들어 있다)를 읽으며 사실을 적은 것을 Java SE 21 API 문서 · JDBC 4.3 명세 · H2 의 문서와 Maven Central 을 새로 받아 대조했다. 출처의 영문 인용은 받은 쪽과 글자가 모두 같았다. 정리 글의 실험 열 묶음, 질문 열 개의 소스, 정답 10의 고친 메서드, 단계 학습의 바꾼 질문을 JDK 21.0.5 · H2 2.6.260 으로 다시 돌렸고 글에 실린 출력과 같았다. 정리 글에서 바로잡은 것 — 26번의 글자와 다른 인용 · `SQLException` 에 담긴 것의 수(넷이라 적고 다섯을 꼽았다) · 하위 클래스가 드라이버를 넘어 같다고 한 것(명세는 그렇게 요구하지만 pgjdbc 42.7.15 의 소스는 `PSQLException` 하나로 던진다 — 불릿을 더하고 표 둘과 핵심 문장을 맞췄다) · 키를 달라고 하지 않은 `getGeneratedKeys()` 의 빈 결과를 드라이버의 관찰로 옮긴 것(Connector/J 는 던진다) · 출력의 일부만 실은 절을 실행 환경에 다 적지 않은 것. 질문 7의 답이 기대는 사실(PostgreSQL 은 실패한 트랜잭션의 `COMMIT` 을 되돌림으로 끝낸다)을 (7)에 더했다. 질문 1의 조건에서 답을 먼저 말하던 문장을 뺐다. 정답은 8 · 9를 위의 것에 맞추고, 10의 고친 메서드가 커밋하기 전에 「주문 완료」를 찍던 차례를 바꿨다. 단계 학습은 답을 흘리던 힌트 넷, 그대로는 컴파일되지 않던 바꾼 질문 하나(Q1 의 `Class.forName`), 위의 것에 맞춘 둘을 고쳤다. 예외의 사슬이 도는 차례는 `SQLException.iterator` 의 문서에서 해당 문장을 찾아 「확인하지 못한 것」에서 뺐다. 남은 약한 곳은 실험의 DB 가 H2 하나라는 것과, 다른 두 드라이버의 동작을 소스로만 본 것이다.

## 64-slf4j-and-logback-basics — SLF4J 와 Logback 기초 (2026-12-31)

### 범위

- 로그 호출 한 줄이 어느 로거에서 나와 어떻게 걸러지고 어느 어펜더로 가는가: 파사드와 제공자(`ServiceLoader` 로 찾기 · 제공자가 없을 때의 NOP · 둘일 때의 경고) · 로거의 이름과 나무(같은 이름이면 같은 객체 · 점으로 정해지는 조상) · 유효 레벨과 고르는 규칙 · `{}` 메시지(수가 안 맞을 때 · 글자가 되는 때 · 인자 자리의 호출) · 예외를 마지막 인자로 넘기기 · 설정 파일을 찾는 차례와 기본 설정 · 틀린 설정과 상태 메시지 · 어펜더의 쌓임과 `additivity` · 패턴의 변환 낱말과 저절로 붙는 스택 트레이스.
- 작업 목록의 범위는 「로깅 파사드(SLF4J)와 Logback 의 기초」 한 줄이다. 로그의 운영(구조화 · MDC 의 전파 · 비동기 어펜더 · 레벨 정책)이 `cs/` 에 이미 있어, API 와 설정 파일을 읽는 규칙으로 좁혔다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(431줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 영역 목록(`languages/java/syntax/README.md`)에 64번 줄 · 주제 수 · 분류의 설명 · 겹침 표 한 줄 · 「더한 주제」에 한 마디를 더했다.

### 꼴에서 정한 것

- 절의 골격 · 문항 수(10) · 질문의 꼴은 앞의 세 편(61 ~ 63번)을 따랐다. 분류는 `도구`(JDK 밖의 라이브러리 — 61 · 62번과 같은 까닭), 우선은 분석의 등급대로 B 다.
- 선행은 25(예외)로 적었다. 작업 목록은 짝인 63번과 함께 26 을 적었지만, 이 글이 기대는 것은 `catch` 와 스택 트레이스이고 `try` 의 자원 닫기는 쓰지 않는다.
- 「구현 세부사항 대 언어 보장」의 층은 「Java 언어와 JDK / SLF4J 가 약속한 것 / Logback 이 약속한 것 / 문서가 정해지지 않았다고 적은 것 / 이 판의 관찰」로 두었다.
- 낱말: facade 는 「파사드」, provider 는 「제공자」, appender 는 「어펜더」(`cs/reliability/15` 는 appender 로 적는다), effective level 은 「유효 레벨」, additivity 는 절 이름에서 「어펜더는 쌓인다」로 풀고 속성 이름은 그대로, conversion word 는 「변환 낱말」, fluent API 는 「흐름식 API」, status message 는 「상태 메시지」로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` · `history/` 에서 `slf4j` · `logback` · `MDC` 를 찾았다. SLF4J 의 API 와 Logback 의 설정 파일 자체를 맡은 글은 없었다.
- `cs/reliability/15-logging` 이 구조화 로그(JSON 인코더) · MDC 와 스레드풀 경계 · 레벨의 비용(`isDebugEnabled` · 람다 인자를 한 줄로) · 비동기 어펜더의 유실과 멈춤 · 샘플링을 실험으로 다룬다. 이 글은 MDC 를 패턴의 `%X` 한 줄, 키와 값을 `%kvp` 한 줄, 비동기 어펜더를 「더 들어가면」 한 줄로만 두고 가리켰다. `{}` 가 글자가 되는 때는 거기서 한 줄이라 이 글이 호출 수를 세는 실험으로 다뤘다.
- `cs/software-design/17-error-messages-and-log-level-policy` 가 어느 일을 어느 레벨로 적는가와 잡아서 찍고 다시 던지기를 다룬다. 레벨의 뜻은 다시 쓰지 않고 가리켰다.
- `cs/security/26-security-logging-and-audit`(로그 주입 · 남기면 안 되는 것) · `cs/data-structure/25-ring-buffer`(`AsyncAppender` 의 큐) · `cs/engineering-practice/16-operational-standards`(로그 필드의 표준)는 본문에서 다루지 않았다. 앞의 것만 「관련 자료」에 두었다.
- `cs/software-design/36-extension-points-and-plugins` 가 `ServiceLoader` 의 등록 파일을 다룬다. 방식은 다시 설명하지 않고 가리켰다.
- `languages/java/syntax/25-exceptions` 의 정답이 `log.error("… id={}", id, e)` 를 「실무 형태」로 한 줄 보인다. 이 글이 그 규칙(마지막 인자)을 맡았다. `62` 의 의존성 구성(`runtimeOnly`)과 `63` 의 드라이버 찾기는 한 줄씩 가리켰다.

### 연 출처

모두 원문을 받아 읽었다(요약 도구를 쓰지 않았다).

- SLF4J — 매뉴얼(제공자 없는 실행의 경고 · 제공자의 목록 · 2.0 의 `ServiceLoader` · 「Basic rule」 · 흐름식 API 의 예) <https://www.slf4j.org/manual.html> · FAQ(2.0 에서 바뀐 것 · `{}` 와 막기 · 예외가 마지막 인자일 때와 아닐 때 · 꺼진 줄의 비용) <https://www.slf4j.org/faq.html> · 경고 문서(제공자 없음 · 여럿 · 1.7 의 바인딩만 있을 때) <https://www.slf4j.org/codes.html> · `Logger` · `LoggerFactory` · `MessageFormatter` · `LoggingEventBuilder` 의 API 문서 · legacy 쪽(다른 API 를 SLF4J 로 돌리는 jar) · 소식 쪽(판의 날짜).
- Logback 매뉴얼 — Architecture(이름의 나무 · 유효 레벨 · 고르는 규칙 · 같은 이름이면 같은 객체 · 어펜더의 쌓임 · `{}`) <https://logback.qos.ch/manual/architecture.html> · Configuration(찾는 차례 · `BasicConfigurator` 와 기본 패턴 · `logback-test.xml` 의 쓰임 · 상태 메시지와 `debug="true"` · `scan`) · XML syntax(`<configuration>` 의 뼈대 · `<logger>` · `<root>` · `<appender>` 의 속성 · 태그의 대소문자 · 겹쳐 찍히는 예) <https://logback.qos.ch/manual/configuration-xml.html> · Layouts(변환 낱말 · 이름 줄이기 · 저절로 붙는 스택 트레이스 · `%nopex`) · Appenders 와 Console and File(`target` · `append`) · 소식 쪽(1.6.x 가 쓰는 SLF4J 와 JDK).
- 버전의 확인 — Maven Central 의 `maven-metadata.xml`: `logback-classic` · `logback-core` 최신 1.6.10, `slf4j-api` 최신 2.1.0-alpha1 과 안정판 2.0.20. `logback-parent` 1.6.10 의 POM(`slf4j.version` 2.0.19 · `jdk.version` 11). jar 넷의 SHA-1 을 같은 곳의 `.sha1` 과 맞춰 봤다. `logback-classic` jar 안의 `META-INF/services/org.slf4j.spi.SLF4JServiceProvider` 를 꺼내 읽었다.
- 「더 들어가면」의 한 줄에만 쓴 것 — Spring Boot 의 로깅 문서(스타터의 기본이 Logback 인 것 · `logback-spring.xml` 의 권고) <https://docs.spring.io/spring-boot/reference/features/logging.html>. Java 언어 명세 21 의 §15.12.4(인자의 식이 계산되는 때) · §15.18.1(문자열의 `+`).

### 돌린 실험과 돌리지 못한 것

- 환경: Temurin JDK 21.0.5 · SLF4J 2.0.20 · Logback 1.6.10 · (제공자 둘의 실험에만) `slf4j-simple` 2.0.20 · 리눅스 x86-64 · `java -cp "jar들:설정 폴더" 파일.java`.
- 돌린 것: 제공자 없음 · 하나 · 둘(차례를 바꿔서도)(`E1`) · 로거의 이름과 같은 객체(`E2`) · 레벨 셋이 적힌 설정에서 로거 여섯의 준 레벨과 유효 레벨(`E3`) · `{}` 의 열두 가지와 예외 넷(`E4`) · 설정 파일 없음 · 하나 · 둘 · 시스템 속성 · 없는 파일을 가리킨 시스템 속성 · 없는 어펜더를 가리킨 설정 · 닫는 태그가 빠진 설정 · `debug="true"`(`E5`) · 겹친 어펜더 · `additivity="false"` · 파일 어펜더와 두 번 실행(`E6`) · 패턴 다섯과 MDC · 흐름식 API 의 키와 값(`E7`) · 질문 글의 소스와 설정 그대로(`q1` ~ `q10` — 질문 글은 이 파일들을 끼워 넣어 만들었다) · 정답 10의 고친 소스와 설정 · 단계 학습의 「바꾼 질문」(`alt` 와 질문 폴더의 `v` 들).
- 출력에서 뺀 것: 상태 메시지의 시각과 대부분의 줄 · 소스를 곧바로 실행하는 런처의 스택 프레임 · 긴 스택 트레이스의 뒤쪽. 여러 실행을 옆으로 나란히 놓거나 표로 옮긴 곳이 있다.
- 돌리지 않은 것: `RollingFileAppender` · `AsyncAppender` · JSON 인코더 · 필터와 마커 · 설정의 변수와 조건 · `scan` · 다른 제공자(Log4j 2 · `slf4j-jdk14`) · SLF4J 1.7 과 2.0 을 섞은 클래스패스 · Gradle 로 묶은 실행 · Spring Boot · JDK 17 · 25 에서의 실행. 꺼진 줄에서 `{}` 가 이어 붙임보다 30배 넘게 빠르다는 매뉴얼의 수는 재지 않았다.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/java/syntax/25-exceptions/3-answer.md` 에서 `log.error("회원 조회 실패 id={}", id, e)` 를 보이는 「실무 형태」 줄 곁, 또는 같은 폴더 `2-summary.md` 의 「관련 자료」 — "마지막 인자의 예외가 스택 트레이스가 되는 규칙과 그것이 사라지는 꼴: `../64-slf4j-and-logback-basics/` (5)".
- `cs/reliability/15-logging/2-summary.md` 의 「1. 로그 한 줄이 가는 길」 끝이나 「관련 주제·근거」 — "로거의 이름 · 유효 레벨 · 어펜더의 쌓임 · `logback.xml` 을 찾는 차례: `languages/java/syntax/64-slf4j-and-logback-basics` (2) · (3) · (6) · (7)".
- `cs/reliability/15-logging/2-summary.md` 의 「5. 레벨」에서 `{}` 와 인자의 실행을 말하는 줄 곁 — "호출 수로 본 실험: `languages/java/syntax/64-slf4j-and-logback-basics` (4)".
- `cs/software-design/17-error-messages-and-log-level-policy/2-summary.md` 의 「관련 주제·근거」 — "레벨이 로거마다 어떻게 정해지고 걸러지는가: `languages/java/syntax/64-slf4j-and-logback-basics` (3)".
- `cs/software-design/36-extension-points-and-plugins/2-summary.md` 의 「2. Java `ServiceLoader`」 곁 — "등록 파일로 구현을 찾는 실제 예(SLF4J 의 제공자): `languages/java/syntax/64-slf4j-and-logback-basics` (1)".
- `languages/java/syntax/62-gradle-build-and-dependency-resolution/2-summary.md` 의 (6) 의존성 구성 곁 — "`implementation` 의 API 와 `runtimeOnly` 의 구현이 갈리는 예: `../64-slf4j-and-logback-basics/` (1)".

### 확인하지 못한 것

- 실험의 제공자가 Logback 하나(와 제공자 둘의 실험에 쓴 `slf4j-simple`)다. 글이 「이 판의 관찰」로 적은 것 — 제공자 둘 가운데 클래스패스의 앞의 것이 뽑힌 것, 틀린 설정 파일이 기본 설정으로 넘어가지 않은 것, 시스템 속성이 가리킨 파일이 없는데도 경고가 없던 것, 자리가 남아도 마지막 인자의 예외가 빠진 것, `%ex{short}` 가 두 줄인 것, 상태 메시지와 경고의 글자 — 이 다른 판이나 다른 제공자에서 어떤지는 돌리지 않았다.
- `ServiceLoader` 로 찾는다는 것은 SLF4J 의 문서와 jar 안의 등록 파일로 확인했다. SLF4J 의 소스는 열지 않았다.
- Logback 1.6.10 의 POM 은 SLF4J 2.0.19 를 적는다. 글의 실험은 2.0.20 과 함께 돌렸다(소식 쪽은 1.6.x 가 2.0.x 를 쓴다고 적는다).
- `languages/` 는 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 절 이름 여덟이 정리 글의 제목과 같은 것 · 힌트 · 정답의 요소 · 바꾼 질문이 Q1 ~ Q10 의 차례인 것 · 상대 링크의 실재 · 울타리의 짝 · 영문 인용 스물여덟이 받은 원문에 글자 그대로 있는 것은 따로 대조했다. `check_question_form.py` 는 이 폴더와 `--all` 에서 PASS 다.

### 출처 대조

정리 글의 문장과 표 줄 약 300개(기계로 센 수 — 안내 문장도 들어 있다)를 읽으며 사실을 적은 것을 SLF4J 의 매뉴얼 · FAQ · 경고 문서 · API 문서, Logback 매뉴얼의 여섯 쪽과 소식 쪽, Maven Central 을 새로 받아 대조했다. 영문 인용 스물여덟은 받은 쪽과 글자가 모두 같았다. 정리 글의 실험 대부분과 질문 열 개의 소스 · 설정, 정답 10의 고친 소스, 단계 학습의 바꾼 질문 대부분을 JDK 21.0.5 · SLF4J 2.0.20 · Logback 1.6.10 으로 다시 돌렸고 글에 실린 출력과 같았다. 정리 글에서 바로잡은 것 — 설정을 찾는 차례의 맨 앞(직접 등록한 `Configurator`)이 빠져 있던 것(등록해 돌려 시스템 속성보다 먼저인 것을 확인했다) · `%ex{2}` 와 `%ex{3}` 을 「두 줄」 · 「세 줄」이라 적은 것(예외의 줄 아래의 프레임 수다) · `%ex{short}` 를 「첫 줄」이라 적은 것 · `INHERITED` 가 `<root>` 에는 안 되는 것 · 없는 파일을 가리킨 시스템 속성이 다음 차례로 넘어가는 것을 관찰로만 적은 것(매뉴얼의 차례에 있다) · 닫는 태그가 빠진 실행에서 콘솔에 찍히는 `JoranException` 을 적지 않은 것 · 어펜더마다 인코더가 하나라고 한 것 · (8)의 출력에서 뺀 줄의 설명 · Spring Boot 의 한 줄(문서를 받아 근거를 바꿨다). 인자의 식이 계산되는 때는 Java 언어 명세에서 찾아 근거로 달았고, 이 둘은 「확인하지 못한 것」에서 뺐다. 질문 4의 제목이 꺼진 `debug` 를 넷이라 적은 것(셋이고, 꺼졌다는 것이 답을 먼저 말했다)을 고쳤다. 정답 7에 `JoranException` 이 프로그램으로 던져지지 않는다는 것을 더했다. 단계 학습은 답을 흘리던 힌트 둘(Q8 · Q10)을 고쳤다. 남은 약한 곳은 실험의 제공자가 사실상 Logback 하나라는 것과, 「이 판의 관찰」로 적은 것을 다른 판에서 돌리지 않은 것이다.
