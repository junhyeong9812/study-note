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
