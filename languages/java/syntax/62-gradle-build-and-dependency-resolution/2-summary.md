# java/syntax/62 — Gradle 빌드와 의존성 해소: 작업 그래프·`UP-TO-DATE`·의존성 구성·버전의 충돌 — 정리 (힌트)

이 주제는 [61번](../61-junit-jupiter-tests-and-assertions/)이 「Gradle · Maven 에서 돌리기」로 적어 두고 다루지 않은 자리를 메운다. 앞의 주제들은 `javac` 와 `java` 를 손으로 불렀고 61번은 테스트를 콘솔 런처로 돌렸다. 실제 Java 프로젝트는 그 일을 빌드 도구에 맡기는데, 이 목록에는 `build.gradle.kts` 를 읽고 「왜 이 작업은 돌지 않았나」 · 「왜 이 버전의 jar 가 올라왔나」에 답하는 주제가 없었다. 빌드가 의존 그래프라는 **원리**는 [`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/)이, 버전을 고르는 규칙이 생태계마다 다르다는 **비교**는 [`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/)가 정본이다. 여기는 그 둘이 **Gradle 이라는 도구에서 어떤 출력으로 보이는가**까지다. 이 글을 읽고 나면 프레임워크를 쓰는 프로젝트의 빌드 파일에서 작업과 의존성의 줄을 가려 읽을 수 있다.

## 한눈에 — 쉽게 말하면

**빌드 파일은 「할 일」을 하는 스크립트가 아니라 「할 일의 그래프」를 만드는 스크립트다. Gradle 은 그 그래프에서 부탁받은 작업에 필요한 것만, 바뀐 것만 돌린다.**

- **빌드 파일을 다 읽은 뒤에야 작업이 돈다.** → 빌드 파일의 맨 위에 적은 코드는 어떤 작업을 부르든 매번 돈다
- **작업 하나를 부르면 그것이 기대는 작업이 먼저 돈다.** → `build` 는 스스로 하는 일이 없고 다른 작업을 묶을 뿐이다
- **입력과 출력이 지난번과 같으면 그 작업은 건너뛴다.** → `UP-TO-DATE` 는 「통과」가 아니라 「다시 돌리지 않았다」다
- **의존성은 「어느 클래스패스에 올릴 것인가」를 함께 적는다.** → 컴파일할 때 보이는 것과 실행할 때 올라오는 것이 다르다
- **같은 모듈의 버전이 둘 요구되면 높은 쪽 하나만 올라온다.** → 선언에 적은 버전과 실제로 올라온 버전이 다를 수 있다

```text
초기화 ───────────> 구성 ─────────────────────────> 실행
settings 를 읽는다    build 파일을 읽어 작업 그래프를 만든다    부탁받은 작업과 그것이 기대는 작업만

 gradle build
      └─ build ─┬─ assemble ── jar ── classes ── compileJava   <── compileClasspath (의존성 해소)
                └─ check ── test ─┬─ testClasses ── compileTestJava
                                  └─ (testRuntimeClasspath 를 해소해 따로 띄운 JVM 에서 돌린다)
```

> **작업(task)** — Gradle 이 돌리는 일의 단위. 컴파일 · jar 만들기 · 테스트 돌리기가 각각 작업 하나다.

> **의존성 구성(configuration)** — 의존성을 담는 이름 붙은 통. `implementation` 에 담으면 컴파일과 실행 양쪽 클래스패스에 올라간다.

## 이 주제가 답하려는 질문

원고가 없는 도구 주제라 「문제」 대신 이 세 질문을 둔다.

1. **`gradle build` 한 줄은 어떤 작업들을 어떤 차례로 돌리나.**
2. ★ **작업 옆의 `UP-TO-DATE` · `NO-SOURCE` 는 무엇을 보고 붙나** — 그 줄은 「테스트가 통과했다」를 말해 주나.
3. ★ **선언한 버전과 다른 버전이 올라왔을 때 어디를 보고, 무엇으로 바꾸나.**

## 동작 방식

### (1) 빌드의 세 단계 — 빌드 파일은 그래프를 만들고, 작업은 그 뒤에 돈다

**언제 쓰나** — 빌드 파일에 적은 코드가 「언제」 도는지 헷갈릴 때. 아무 작업이나 불러도 찍히는 줄이 있을 때.

`settings.gradle.kts` 에도 `println("settings: 초기화 단계")` 한 줄을 두었다.

```kotlin
println("build.gradle.kts 의 맨 위: 구성 단계")

tasks.register("hello") {
    println("hello 의 구성 블록: 구성 단계")
    doLast {
        println("hello 의 doLast: 실행 단계")
    }
}

tasks.register("unused") {
    println("unused 의 구성 블록")
    doLast { println("unused 의 doLast") }
}
```

```text
$ gradle hello                                  $ gradle help
settings: 초기화 단계                            settings: 초기화 단계
> Configure project :                           > Configure project :
build.gradle.kts 의 맨 위: 구성 단계              build.gradle.kts 의 맨 위: 구성 단계
hello 의 구성 블록: 구성 단계                     > Task :help
> Task :hello                                   …
hello 의 doLast: 실행 단계
```

- **단계는 셋이다.** User Manual 은 빌드가 초기화(Initialization) · 구성(Configuration) · 실행(Execution)을 차례로 거친다고 적는다. 초기화는 `settings.gradle.kts` 를 읽어 어떤 프로젝트가 있는지 정하고, 구성은 빌드 파일을 읽어 작업 그래프를 만들고, 실행은 고른 작업을 돌린다.
- ★ **그래프가 먼저다.** 문서의 말로 「Gradle builds the task graph before executing any task(s)」다. 빌드 파일을 위에서 아래로 읽는 동안에는 어떤 작업도 돌지 않는다.
- ★ **`doFirst` · `doLast` 안이 실행 단계다.** 빌드 파일의 맨 위와 작업의 구성 블록은 구성 단계에 돈다. `gradle help` 를 불러도 맨 위의 `println` 이 찍혔다 — 맨 위에 파일을 지우거나 네트워크를 부르는 코드를 두면 어떤 작업을 부르든 매번 돈다.
- **`register` 한 작업은 필요할 때만 구성된다.** `unused` 의 구성 블록은 두 실행 어디에도 찍히지 않았다. 문서는 「Gradle only configures requested tasks and their prerequisites」라고 적는다.
- **작업 그래프는 방향 있는 비순환 그래프(DAG)다.** 순환이 있으면 차례를 정할 수 없다는 까닭은 [`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/) 1절이 정본이다.

### (2) Java 플러그인의 작업 그래프 — `build` 는 무엇을 부르나

**언제 쓰나** — `gradle build` · `gradle test` · `gradle jar` 가운데 무엇을 부를지 고를 때. 출력의 작업 줄을 읽을 때.

```kotlin
plugins {
    java
}

repositories {
    mavenCentral()
}

dependencies {
    testImplementation("org.junit.jupiter:junit-jupiter:6.1.3")
    testRuntimeOnly("org.junit.platform:junit-platform-launcher:6.1.3")
}

tasks.test {
    useJUnitPlatform()
}
```

```text
$ gradle build --dry-run          $ gradle build --task-graph
:compileJava SKIPPED              \--- :build (org.gradle.api.DefaultTask)
:processResources SKIPPED              +--- :assemble (org.gradle.api.DefaultTask)
:classes SKIPPED                       |    \--- :jar (org.gradle.api.tasks.bundling.Jar)
:jar SKIPPED                           |         +--- :classes (org.gradle.api.DefaultTask)
:assemble SKIPPED                      |         |    +--- :compileJava (…JavaCompile)
:compileTestJava SKIPPED               |         |    \--- :processResources (…ProcessResources)
:processTestResources SKIPPED          |         \--- :compileJava (*)
:testClasses SKIPPED                   \--- :check (org.gradle.api.DefaultTask)
:test SKIPPED                               \--- :test (org.gradle.api.tasks.testing.Test)
:check SKIPPED                                   +--- :compileTestJava (…JavaCompile)
:build SKIPPED                                   \--- :testClasses (org.gradle.api.DefaultTask)  …
```

- **작업은 플러그인이 놓는다.** 위 빌드 파일에는 작업을 만드는 줄이 없다. `java` 플러그인이 `compileJava` · `jar` · `test` 같은 작업과 그 사이의 의존을 더한다. 소스는 `src/main/java`, 테스트는 `src/test/java` 에 두는 것이 이 플러그인의 약속이다.
- ★ **`build` · `check` · `assemble` · `classes` 는 하는 일이 없는 묶음 작업이다.** 문서는 `classes` 를 「an aggregate task that just depends on other tasks」라고 적고, `build` 는 `check` 와 `assemble` 에, `check` 는 `test` 에, `assemble` 은 `jar` 에 기댄다고 적는다. 그래프에서 이것들의 타입은 `DefaultTask` 다 — 타입을 주지 않고 `register` 한 작업도 같은 타입이라, 타입만 보고 묶음이라고 읽지는 않는다.
- **부른 작업에 필요한 것만 돈다.** `gradle jar` 는 `compileJava` · `processResources` · `classes` · `jar` 넷만 돌렸고 테스트 쪽은 건드리지 않았다. `gradle test` 는 `jar` 를 돌리지 않았다.
- ★ **`build` 가 실패해도 jar 는 이미 만들어져 있었다.** `Cart.total()` 을 틀리게 고치고 `gradle build` 를 돌리자 `jar` → `assemble` 이 먼저 돌고 그 뒤에 `test FAILED` 가 났다. `build/libs/` 에는 틀린 코드의 jar 가 남았다(이 버전의 관찰). 「빌드 실패」가 「산출물 없음」은 아니다.
- **`--dry-run` 은 돌릴 작업의 차례를, `--task-graph` 는 의존을 나무로 찍는다.** 앞쪽의 `SKIPPED` 는 「동작을 끄고 이름만 찍었다」는 뜻이다. `--task-graph` 는 문서가 9.1.0 부터라고 적는다.
- **`-x test` 는 `test` 를 그래프에서 뺀다.** 틀린 코드로 `gradle build -x test` 를 돌리자 `BUILD SUCCESSFUL` 이었다. 문서는 이 옵션을 「a practice that should be avoided, although still commonly observed」라고 적는다.

### (3) 작업 사이의 관계 셋 — `dependsOn` · `mustRunAfter` · `finalizedBy` 와 입력이 만드는 의존

**언제 쓰나** — 빌드 파일에서 작업끼리 잇는 줄을 읽을 때. 「이 작업을 부르면 저 작업도 도는가」를 가를 때.

```kotlin
tasks.register("pack") {
    dependsOn(prepare)
    mustRunAfter(verify)
    finalizedBy(cleanup)
    doLast { println("pack") }
}
```

```text
$ gradle pack            prepare → pack → cleanup                 (verify 는 돌지 않는다)
$ gradle pack verify     verify → prepare → pack → cleanup
$ gradle verify pack     verify → prepare → pack → cleanup
```

- ★ **`dependsOn` 은 「무엇이 도는가」를 바꾼다.** `pack` 을 부르면 `prepare` 가 그래프에 들어온다.
- ★ **`mustRunAfter` 는 차례만 정한다.** 문서의 말로 차례 규칙은 「does not influence which tasks will be executed, only the order in which they will be executed」다. `pack` 만 부르면 `verify` 는 돌지 않았고, 둘을 함께 부르면 명령줄에 적은 차례와 상관없이 `verify` 가 먼저였다.
- **`finalizedBy` 는 뒤에 붙는 작업을 그래프에 넣는다.** 문서는 끝맺음 작업이 「automatically added to the task graph when the finalized task is scheduled to run」이라고 적고, 빌드가 실패하든 성공하든 치워야 하는 자원에 쓴다고 한다.
- ★ **한 작업의 출력을 다른 작업의 입력으로 주면 의존이 저절로 생긴다.** `Copy` 작업에 `from(upper)` 만 적고 `dependsOn` 은 적지 않았는데 `gradle publishText` 는 `upper` 를 먼저 돌렸다. 문서가 「Inferred task dependencies」라고 부르는 것이다. `compileJava` 의 출력이 `jar` 의 입력인 것도 같은 방식이다.

### (4) 다시 돌지 않는 작업 — `UP-TO-DATE` 는 입력과 출력의 지문으로 정한다

**언제 쓰나** — 작업 줄 끝의 꼬리표를 읽을 때. 「고쳤는데 왜 안 도나」 · 「안 고쳤는데 왜 도나」를 따질 때.

`Cart.java` 하나와 그 테스트가 있는 (2)의 프로젝트에서 차례로 돌렸다.

```text
무엇을 바꿨나                  compileJava   jar          compileTestJava   test
(처음)                        돌았다        돌았다        돌았다            돌았다
바꾼 것 없음                   UP-TO-DATE   UP-TO-DATE   UP-TO-DATE        UP-TO-DATE
touch 로 시각만                UP-TO-DATE   UP-TO-DATE   UP-TO-DATE        UP-TO-DATE
return 줄의 끝에 주석           돌았다        UP-TO-DATE   UP-TO-DATE        UP-TO-DATE
주석 한 줄을 더함               돌았다        돌았다        UP-TO-DATE        돌았다
메서드의 몸을 틀리게            돌았다        돌았다        UP-TO-DATE        FAILED
```

- ★ **견주는 것은 시각이 아니라 내용의 지문이다.** 문서는 작업을 돌리기 전에 입력의 지문을 뜨고 그것이 「the paths of input files and a hash of the contents of each file」을 담는다고 적는다. 새 지문이 지난번과 같으면 작업을 건너뛴다. `touch` 로 수정 시각만 바꾼 파일은 다시 컴파일되지 않았다 — 시각을 견주는 `make` 와 다른 점이다([`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/) 2절). 다만 수정 시각과 크기가 **둘 다** 그대로면 Gradle 은 내용을 다시 읽지 않고 지난번 지문을 쓴다고 문서가 적는다 — 내용을 같은 크기로 고치고 시각을 되돌려 놓자 `UP-TO-DATE` 였다.
- ★ **앞 작업이 돌아도 출력이 같으면 뒤 작업은 멈춘다.** 같은 줄의 끝에 주석을 붙이자 `compileJava` 는 돌았지만 만들어진 `.class` 가 전과 같아 `jar` 와 `test` 는 `UP-TO-DATE` 였다. 줄을 하나 더하는 주석은 `.class` 를 바꿔(줄 번호가 밀린다) `jar` 와 `test` 가 다시 돌았다.
- **본 코드를 고쳤을 때 테스트 소스의 컴파일은 바깥에서 보이는 모양(ABI)이 바뀌어야 다시 돈다.** 몸을 고쳐도 `compileTestJava` 는 `UP-TO-DATE` 였다. `private` 메서드를 더해도 같았고, 접근 제어자 없는(패키지 안에 보이는) 메서드를 더하자 다시 돌았다. 문서의 「Compilation avoidance」 — 기대는 쪽이 ABI 에 맞게만 바뀌면(메서드의 몸 · 주석 · `private` 멤버) 다시 컴파일하지 않는다.
- **꼬리표는 다섯이다.** 없음(돌았다) · `UP-TO-DATE`(입력과 출력이 그대로) · `FROM-CACHE`(빌드 캐시에서 출력을 꺼냄) · `SKIPPED`(동작을 돌리지 않음 — `onlyIf` 가 거짓일 때 등) · `NO-SOURCE`(입력 파일이 없음 — `src/main/resources` 가 없는 `processResources`). `-x test` 로 뺀 `test` 는 이 버전에서 줄이 아예 찍히지 않았다.
- **묶음 작업의 꼬리표는 기대는 작업을 따른다.** 문서는 동작 없는 작업이 기대는 작업이 모두 `UP-TO-DATE` 면 자기도 `UP-TO-DATE` 가 된다고 적는다. 마지막 줄 `4 actionable tasks: 3 executed, 1 up-to-date` 의 4 는 이 프로젝트에서 `compileJava` · `jar` · `compileTestJava` · `test` 였다 — 묶음 작업과 `NO-SOURCE` 는 들어가지 않았다(이 버전의 관찰).
- ★ **입력과 출력을 적지 않은 작업은 매번 돈다.** `doLast` 에서 파일을 읽고 쓰기만 한 작업은 두 번째에도 돌았다. `inputs.file(…)` 과 `outputs.file(…)` 을 적자 두 번째는 `UP-TO-DATE`, 입력을 바꾸면 다시 돌았다. 출력 파일을 손으로 고쳐도 다시 돌아 출력을 되돌렸다.
- 작업의 출력을 저장해 두고 다른 빌드에서 꺼내 쓰는 빌드 캐시(`FROM-CACHE`)는 켜지 않았다. 캐시 키의 원리는 [`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/)이 다룬다.

### (5) `test` 작업 — 찾는 법 · 찍는 것 · 돌지 않은 테스트

**언제 쓰나** — [61번](../61-junit-jupiter-tests-and-assertions/)의 테스트를 Gradle 로 돌릴 때. 콘솔 런처와 다른 점을 알아야 할 때.

```text
무엇을 했나                                 결과
useJUnitPlatform() 이 있다                   > Task :test                       BUILD SUCCESSFUL
useJUnitPlatform() 을 지웠다                  > Task :test FAILED — … did not discover any tests to execute
클래스 이름을 CartCheck 로 바꿨다              > Task :test   (결과 XML: tests="1")   BUILD SUCCESSFUL
@Test 를 지웠다                               > Task :test FAILED — … did not discover any tests to execute
gradle test --tests 'NoSuch*'                > Task :test FAILED — No tests found for given includes: [NoSuch*]…
바꾼 것 없이 gradle test 를 한 번 더            > Task :test UP-TO-DATE            BUILD SUCCESSFUL
```

```text
> Task :test FAILED

CartTest > sumsPrices() FAILED
    org.opentest4j.AssertionFailedError at CartTest.java:12

1 test completed, 1 failed
```

- **`useJUnitPlatform()` 이 JUnit Platform 으로 돌리라는 설정이다.** 의존성에는 Jupiter 와 함께 `junit-platform-launcher` 를 `testRuntimeOnly` 로 적는다(User Manual 의 「Using JUnit 5」). 테스트는 빌드와 다른 JVM 에서 돈다 — 문서의 말로 「a separate ('forked') JVM」이다.
- ★ **테스트를 하나도 못 찾으면 빌드가 실패한다.** `useJUnitPlatform()` 을 빠뜨리거나 `@Test` 를 모두 지우자 `test` 가 실패했다. 9.0 의 업그레이드 안내가 이 동작을 적는다 — 테스트 소스가 있고 거르는 조건이 없는데 찾은 테스트가 없으면 오류이고, `failOnNoDiscoveredTests` 를 `false` 로 두면 꺼진다. 콘솔 런처가 「0 tests found · exit 0」으로 끝나던 것([61번](../61-junit-jupiter-tests-and-assertions/) (9))과 다르다.
- **클래스 이름으로 거르지 않았다.** 콘솔 런처의 스캔이 줍지 않던 `CartCheck` 를 Gradle 은 돌렸다. 문서는 JUnit Platform 에서는 `includes` 와 `excludes` 만 클래스를 거르는 데 쓰인다고 적는다.
- ★ **통과한 테스트는 콘솔에 한 줄도 찍히지 않는다.** 기본 로그 수준에서 찍히는 것은 실패뿐이고 예외는 짧은 꼴이다(문서의 「Test logging」 표). 실패해도 `expected: <3000> but was: <2000>` 은 콘솔에 없었다 — 메시지와 스택은 `build/reports/tests/test/index.html` 과 `build/test-results/test/*.xml` 에 있다. `testLogging { exceptionFormat = TestExceptionFormat.FULL }` 을 주자 콘솔에도 메시지가 찍혔다.
- ★ **`test UP-TO-DATE` 는 「이번에는 돌리지 않았다」다.** 입력(클래스 · 클래스패스)이 그대로라 지난번의 결과를 믿은 것이다. 실패한 `test` 는 다음에 다시 돌았다. 바깥 상태(DB · 시각)에 기대는 테스트를 꼭 다시 돌리려면 `gradle test --rerun` 이다.

### (6) 의존성 구성 — 선언하는 통과 해소되는 클래스패스

**언제 쓰나** — `dependencies { }` 의 줄 앞에 붙은 낱말을 읽을 때. 「컴파일은 되는데 실행에서 없다」를 따질 때.

| 선언하는 통 | 컴파일 클래스패스 | 실행 클래스패스 | 쓰는 자리 |
|---|---|---|---|
| `implementation` | 올라간다 | 올라간다 | 대부분의 의존성 |
| `compileOnly` | 올라간다 | — | 컴파일에만 필요한 것 |
| `runtimeOnly` | — | 올라간다 | 실행에만 필요한 것 |
| `testImplementation` · `testRuntimeOnly` | 테스트 쪽에만 | 테스트 쪽에만 | JUnit 같은 테스트 라이브러리 |
| `annotationProcessor` | (따로 둔 경로) | — | 컴파일 때 도는 애너테이션 처리기 |

- ★ **선언하는 통과 해소되는 통이 따로 있다.** `implementation` 같은 통에는 의존성을 적기만 한다. 실제로 버전을 고르고 jar 를 모으는 것은 `compileClasspath` · `runtimeClasspath` 같은 통이다 — 문서의 표는 `compileClasspath` 가 `compileOnly` 와 `implementation` 을, `runtimeClasspath` 가 `runtimeOnly` 와 `implementation` 을 잇는다고 적는다.
- ★ **통마다 따로 해소한다.** `lib-a`(→ `money:1.0`)를 `implementation` 에, `lib-b`(→ `money:2.0`)를 `runtimeOnly` 에 적자 `compileClasspath` 의 `money` 는 1.0, `runtimeClasspath` 의 `money` 는 `1.0 -> 2.0` 이었다. 컴파일할 때 본 버전과 실행할 때 올라오는 버전이 다를 수 있다. `compileOnly` 로 적은 클래스를 실행에서 쓰면 `NoClassDefFoundError`, `runtimeOnly` 로 적은 클래스를 소스에서 쓰면 `package … does not exist` 였다.
- **작업은 해소되는 통을 쓴다.** `compileJava` 는 `compileClasspath`, `test` 는 `testRuntimeClasspath` 를 쓴다. 그래서 `gradle dependencies --configuration runtimeClasspath` 처럼 통의 이름을 줘서 나무를 본다.
- **`testImplementation` 은 `implementation` 을 잇는다.** 본 코드의 의존성은 테스트에도 보이고, 테스트의 의존성(JUnit)은 본 코드의 클래스패스에 올라가지 않는다.
- **의존성은 `묶음:이름:버전` 으로 적고 `repositories { }` 에 적은 곳에서 찾는다.** `mavenCentral()` 이 Maven Central 이고, `maven { url = uri("…") }` 로 다른 저장소나 폴더를 적는다((8)의 실험이 폴더를 썼다).

### (7) `api` 와 `implementation` — 내 의존성이 나를 쓰는 쪽의 컴파일에 보이는가

**언제 쓰나** — 프로젝트를 여럿으로 나눴을 때. 라이브러리를 만들어 남에게 줄 때.

`lib` 프로젝트가 `demo:money:2.0` 을 쓰고, `app` 이 `implementation(project(":lib"))` 으로 `lib` 에 기댄다.

```text
lib 이 money 를 implementation 으로                 lib 이 money 를 api 로
app 의 compileClasspath                           app 의 compileClasspath
\--- project ':lib'                               \--- project ':lib'
                                                       \--- demo:money:2.0
app 의 runtimeClasspath
\--- project ':lib'
     \--- demo:money:2.0
app 이 Money 를 직접 쓰면
error: package money does not exist               total = 3000 · direct = 500
```

- ★ **`implementation` 으로 적은 의존성은 나를 쓰는 쪽의 컴파일에 보이지 않는다.** 실행 클래스패스에는 올라간다 — 없으면 `lib` 이 돌 수 없다. 문서는 이런 의존성이 「not be exposed to consumers」라고 적는다.
- **`api` 는 `java-library` 플러그인이 더하는 통이다.** `api` 로 적은 것은 쓰는 쪽의 컴파일 클래스패스에도 올라간다. 문서는 상위 클래스와 인터페이스 · 공개 메서드의 매개변수 · 공개 필드에 나오는 타입의 라이브러리를 여기에 적으라고 하고, 목록이 이것뿐은 아니라고 덧붙인다([10번](../10-access-modifiers/)의 공개 범위). 공개 메서드의 반환 타입도 그렇다 — 쓰는 쪽이 그 타입의 이름을 적지 않고 메서드만 이어 불러도 컴파일러가 그 클래스 파일을 찾는다.
- ★ **기본은 `implementation` 이다.** 문서의 첫 규칙이 「Prefer the `implementation` configuration over `api` when possible」이다. 쓰는 쪽이 우연히 내 의존성에 기대는 일을 컴파일러가 막아 주고, 내가 그 의존성을 바꿔도 쓰는 쪽을 다시 컴파일하지 않아도 된다.
- **프로젝트 사이에도 작업 그래프가 이어진다.** `gradle :app:run --dry-run` 은 `:lib:compileJava` 를 `:app:compileJava` 앞에 놓았다. `lib` 의 메서드 몸만 바꾸자 `:app:compileJava` 는 `UP-TO-DATE` 였고, 공개 메서드를 하나 더하자 다시 돌았다((4)의 컴파일 피하기).
- **저장소에서 받은 jar 는 다르게 보일 수 있다.** Maven 으로 올린 라이브러리의 POM 은 대개 모든 의존성을 `compile` 범위에 적어, 그것에 기대면 그 의존성들이 내 컴파일 클래스패스에 함께 올라온다고 문서가 적는다.

### (8) 버전의 충돌 — 가장 높은 버전 하나를 고르고, 선언으로 바꾼다

**언제 쓰나** — 나무의 `->` 를 읽을 때. `NoSuchMethodError` 가 나서 「어느 버전이 올라왔나」를 찾을 때.

폴더에 만든 저장소에 `lib-a:1.0`(→ `money:1.0`) · `lib-b:1.0`(→ `money:2.0`) 이 있다. `money` 2.0 에는 1.0 에 없는 `plus` 메서드가 있고 `lib-b` 가 그것을 부른다.

```text
$ gradle dependencies --configuration runtimeClasspath
+--- demo:lib-a:1.0
|    \--- demo:money:1.0 -> 2.0
\--- demo:lib-b:1.0
     \--- demo:money:2.0

$ gradle dependencyInsight --dependency money --configuration runtimeClasspath
demo:money:2.0
   Selection reasons:
      - By conflict resolution: between versions 2.0 and 1.0
```

| 선언을 이렇게 바꾸면 | 올라온 버전 | 나무와 보고서에 찍힌 것 |
|---|---|---|
| (위 그대로) | 2.0 | `money:1.0 -> 2.0` · By conflict resolution |
| `implementation("demo:money:1.0")` 을 직접 더함 | 2.0 | `+--- demo:money:1.0 -> 2.0` |
| `money` 에 `version { strictly("1.0") }` | 1.0 | `money:2.0 -> 1.0` · (by ancestor) — 실행하면 `NoSuchMethodError` |
| `constraints { implementation("demo:money:2.1") }` | 2.1 | `demo:money:2.1 (c)` · By constraint |
| `resolutionStrategy.failOnVersionConflict()` | 실패 | `Conflict found for module 'demo:money': between versions 2.0 and 1.0` |

- ★ **한 클래스패스에 한 모듈은 한 버전만 올라온다.** 문서는 Gradle 이 그래프 전체에서 요구된 버전을 모두 보고 「by default, selects the highest version」이라고 적는다. 나무의 `1.0 -> 2.0` 은 「1.0 을 요구했는데 2.0 이 골라졌다」다.
- ★ **직접 적은 버전도 이기지 못한다.** `money:1.0` 을 내 빌드 파일에 직접 적어도 2.0 이 올라왔다. 짧게 적은 버전은 문서의 말로 required version 이고 최소값으로 읽힌다 — 「it can be optimistically upgraded by the engine」. 가까운 선언이 이기는 Maven 과 갈리는 자리다([`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/) 3절).
- **버전을 내리는 선언이 `strictly` 다.** 문서 — 「If used on a declared dependency, `strictly` can downgrade a version」. 1.0 으로 내리자 컴파일은 통과하고 실행에서 `lib-b` 가 `NoSuchMethodError: 'money.Money money.Money.plus(money.Money)'` 로 죽었다. 내리는 것은 「높은 버전에 맞춰 컴파일된 코드가 낮은 버전 위에서 돈다」를 내가 떠맡는 일이다.
- ★ **제약(constraint)은 버전만 말하고 의존성을 더하지 않는다.** 문서의 정의가 「sets version requirements for a module without adding that module as a dependency」다. 그래프에 없는 모듈(`rates`)에 제약을 걸자 나무에 `rates` 는 나타나지 않았다. 남이 끌어온 모듈의 버전을 올릴 때 쓰는 길이다.
- **`platform(…)` 은 제약의 묶음이다.** BOM 을 `platform` 으로 들이면 그 안의 버전들이 제약이 되어 버전 없이 의존성을 적을 수 있고, `enforcedPlatform` 은 그 버전들을 `strictly` 로 바꾼다고 문서가 적는다. 돌리지 않았다.
- **`dependencyInsight` 는 「왜 이 버전인가」를 답한다.** 고른 까닭(Selection reasons)과, 그 모듈을 요구한 길을 모두 거꾸로 찍는다.

### (9) 움직이는 버전과 잠금 파일 — 같은 빌드 파일이 다른 버전을 올린다

**언제 쓰나** — 버전에 `1.+` 나 범위가 적혀 있을 때. 「어제는 됐는데 오늘은 안 된다」를 막을 때.

```text
implementation("demo:rates:1.+")

저장소에 1.0 뿐                          rates 1.0
저장소에 1.1 이 올라옴 (빌드 파일은 그대로)    rates 1.1
dependencyLocking { lockAllConfigurations() } 를 더하고 gradle dependencies --write-locks
  gradle.lockfile:  demo:rates:1.0=compileClasspath,runtimeClasspath,testCompileClasspath,testRuntimeClasspath
저장소에 1.1 이 올라옴 (잠금 있음)           rates 1.0
  나무:  +--- demo:rates:1.+ -> 1.0
         \--- demo:rates:{strictly 1.0} -> 1.0 (c)
선언을 1.1 로 올림 (잠금은 1.0)             실패 — Dependency version enforced by Dependency Locking
gradle dependencies --update-locks demo:rates     gradle.lockfile 이 1.1 로 바뀐다
```

- ★ **`1.+` 는 「그때 저장소에 있는 가장 높은 1.x」다.** 빌드 파일을 고치지 않았는데 올라온 버전이 1.0 에서 1.1 로 바뀌었다. 폴더 저장소라 곧바로 보였고, 원격 저장소라면 문서가 적는 대로 움직이는 버전의 조회 결과가 기본 24시간 동안 캐시된다(`--refresh-dependencies` 가 캐시를 건너뛴다).
- ★ **잠금 파일은 해소한 결과를 적어 두고 다음 해소를 거기에 묶는다.** 문서는 잠금이 켜져 있고 잠금 상태가 있으면 잠긴 버전을 「`strictly` dependency constraints」로 더한다고 적는다 — 나무에 `{strictly 1.0} (c)` 가 그대로 보였다.
- **잠금 파일은 소스와 함께 커밋한다.** 만들어진 파일의 머리에 「This file is expected to be part of source control」이 적혀 있다. 손으로 고치지 말라는 줄도 함께다.
- **선언을 올리면 잠금도 고쳐야 한다.** 잠긴 1.0 보다 높은 1.1 을 직접 적자 해소가 실패했다. `--write-locks` 나 `--update-locks 묶음:이름` 으로 잠금을 다시 쓴다.
- 잠금 파일이 왜 재현 가능한 빌드의 조건인가는 [`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/) 7절이 정본이다.

## 문법 — 형태와 규칙

이 글에 나온 빌드 파일의 블록과 명령을 한 표로 모은다. 빌드 파일은 Kotlin DSL(`build.gradle.kts`)로 적었다. User Manual 은 Groovy DSL(`build.gradle`)을 나란히 싣고, 같은 줄이 `implementation 'a:b:1.0'` 꼴로 적힌다.

| 이름 | 하는 일 | 자리 |
|---|---|---|
| `settings.gradle.kts` 의 `rootProject.name` · `include(…)` | 빌드의 이름과 들어 있는 프로젝트 | (1) · (7) |
| `plugins { java }` · `` `java-library` `` · `application` | 작업과 의존성 구성을 더한다 | (2) · (7) · (8) |
| `repositories { mavenCentral() }` | 의존성을 찾을 곳 | (6) |
| `dependencies { implementation("묶음:이름:버전") }` | 통에 의존성을 적는다 | (6) |
| `tasks.register("이름") { … doLast { … } }` | 작업을 등록한다. `doLast` 안이 실행 단계 | (1) · (3) |
| `tasks.test { useJUnitPlatform() }` | 이미 있는 작업을 설정한다 | (5) |
| `gradle 작업…` · `-x 작업` · `--dry-run` · `--task-graph` · `--rerun` | 돌릴 작업과 돌리는 방식 | (2) · (5) |
| `gradle dependencies --configuration 통` | 해소된 나무 | (8) |
| `gradle dependencyInsight --dependency 이름 --configuration 통` | 한 모듈의 버전이 골라진 까닭 | (8) |
| `gradle dependencies --write-locks` | 잠금 파일을 쓴다 | (9) |

- **나무의 표시** — `A -> B` 는 요구한 버전 A 대신 B 가 골라졌다, `(c)` 는 의존성이 아니라 제약이다, `(*)` 는 앞에서 이미 펼친 가지다, `FAILED` 는 해소하지 못했다.
- **`./gradlew`** — 저장소에 함께 넣어 두는 래퍼(wrapper) 스크립트다. `gradle/wrapper/gradle-wrapper.properties` 의 `distributionUrl` 에 적힌 버전의 Gradle 을 받아 그것으로 돌린다. 문서는 프로젝트를 정해진 Gradle 버전에 맞추는 것을 래퍼의 이점으로 든다. 이 글은 래퍼 없이 같은 버전의 `gradle` 을 직접 불렀다.

## 어디서 틀리나

### 1. ★ 빌드 파일의 맨 위나 구성 블록에 「할 일」을 적는다

둘 다 구성 단계에 돈다. 맨 위의 코드는 `gradle help` 에도, 다른 작업을 부를 때도 돌고, 구성 블록의 코드는 그 작업이 필요해지면 `doLast` 보다 먼저 — 작업이 `UP-TO-DATE` 로 건너뛰어질 때도 — 돈다((1)).

### 2. ★ `UP-TO-DATE` 를 「통과」로 읽는다

`test UP-TO-DATE` 는 이번에 테스트를 돌리지 않았다는 뜻이다((5)). `BUILD SUCCESSFUL` 도 부른 작업이 실패하지 않았다는 것까지다 — `-x test` 로 돌린 빌드는 틀린 코드로도 성공한다((2)).

### 3. 빌드 파일에 적은 버전이 올라왔다고 믿는다

다른 의존성이 더 높은 버전을 요구하면 그쪽이 올라온다((8)). 올라온 버전은 `dependencies` 의 나무에서 `->` 로, 까닭은 `dependencyInsight` 로 본다.

### 4. ★ 버전을 내리려고 `strictly` 를 쓰고 실행해 보지 않는다

컴파일은 통과한다. 높은 버전에 맞춰 컴파일된 라이브러리가 실행 중에 없는 메서드를 찾다 죽는다((8)).

### 5. 실행에 필요한 것을 `compileOnly` 에, 쓰는 쪽에 보여야 할 것을 `implementation` 에 적는다

앞쪽은 실행에서 클래스를 찾지 못하고, 뒤쪽은 쓰는 쪽이 컴파일되지 않는다((6) · (7)).

### 6. 입력과 출력을 적지 않은 작업을 만든다

매번 돈다. 그 작업의 출력을 받는 작업도 차례를 알 수 없어 `dependsOn` 을 손으로 적게 된다((3) · (4)).

## 구현 세부사항 대 언어 보장

이 주제의 규칙은 Java 언어가 아니라 **빌드 도구**의 것이다. 어디에 적힌 규칙인지를 갈라 둔다.

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| **Java 와 JVM** | 컴파일 때 본 메서드를 실행 때 이름으로 다시 찾는다 — 버전이 내려가면 `NoSuchMethodError` | [`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/) 4절 |
| ★ **Gradle 의 문서가 약속한 것** | 세 단계와 「그래프가 먼저」 · Java 플러그인의 작업과 그 의존 · 꼬리표 다섯의 뜻 · 지문이 같으면 건너뛴다 · 차례 규칙은 무엇이 도는지를 바꾸지 않는다 · 통들의 이음 · 충돌에서 가장 높은 버전 · `strictly` 와 제약의 뜻 · 잠금은 `strictly` 제약으로 들어간다 · 찾은 테스트가 없으면 실패(9.0 부터) | User Manual 9.9.4 |
| **이 버전의 관찰** | 실패한 `build` 에서 `jar` 가 `test` 보다 먼저 돈 것 · 같은 줄 끝의 주석이 `.class` 를 바꾸지 않은 것 · 실패 줄과 오류 문구의 글자 · `CartCheck` 를 돌린 것 · 폴더 저장소의 새 버전이 곧바로 보인 것 | (2) · (4) · (5) · (9) |

문서의 의존 목록에서 `assemble` 과 `check` 는 서로 기대지 않는다. 둘 가운데 `assemble` 이 먼저 돈 것은 이 버전에서 본 차례일 뿐이라, 스크립트가 「실패한 빌드에도 jar 가 있다」에 기대면 안 된다.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 무엇이 돌지 미리 본다 | `--dry-run` · `--task-graph` | 돌려 보고 짐작하기 |
| 테스트를 꼭 다시 돌린다 | `gradle test --rerun` | `clean` 으로 전부 지우기 |
| 테스트 없이 jar 만 | `gradle jar` · `gradle assemble` | `gradle build -x test` |
| 보통의 의존성 | `implementation` | 습관으로 `api` |
| 내 공개 API 에 나오는 타입의 라이브러리 | `api`(`java-library`) | `implementation` |
| 남이 끌어온 모듈의 버전을 올린다 | `constraints { }` · `platform(…)` | 쓰지도 않는 의존성을 직접 더하기 |
| 버전을 내려야 한다 | `strictly` + 실행 확인 | 짧게 적은 낮은 버전 |
| 왜 이 버전인가 | `dependencyInsight` | 빌드 파일만 읽기 |
| 빌드마다 같은 버전 | 정확한 버전 · 잠금 파일 | `1.+` · `latest.release` 만 |

## 핵심 문장

1. ★ **빌드 파일은 작업 그래프를 만들고, 작업은 그 뒤에 돈다. 빌드 파일 맨 위의 코드는 어떤 작업을 부르든 돈다.**
2. **`build` · `check` · `assemble` 은 묶음일 뿐이다. 부른 작업이 기대는 것만 그래프에 들어온다.**
3. **`dependsOn` 은 무엇이 도는지를, `mustRunAfter` 는 차례만 바꾼다. 출력을 입력으로 이으면 의존은 저절로 생긴다.**
4. ★ **작업은 입력과 출력의 지문이 지난번과 같으면 건너뛴다. `UP-TO-DATE` 는 「다시 돌리지 않았다」다.**
5. ★ **Gradle 의 `test` 는 통과한 테스트를 찍지 않고, 실패 메시지는 보고서에 있으며, 찾은 테스트가 없으면 실패한다.**
6. **의존성은 통에 적고 클래스패스로 해소된다. `implementation` 은 나를 쓰는 쪽의 컴파일에 보이지 않는다.**
7. ★ **같은 모듈의 버전이 둘 요구되면 가장 높은 버전 하나가 올라온다. 직접 적은 버전도 최소값일 뿐이다.**
8. ★ **제약은 버전만 올리고, `strictly` 는 내릴 수 있고, 잠금 파일은 해소한 결과를 `strictly` 제약으로 되돌려 넣는다.**

## 관련 자료

- [61번 — JUnit Jupiter 테스트와 단언](../61-junit-jupiter-tests-and-assertions/) — `test` 작업이 돌리는 테스트의 문법과 실패 메시지.
- [10번 — 접근 제어자](../10-access-modifiers/) — `api` 로 적을 의존성을 가르는 「공개된 모양」.
- [`cs/engineering-practice/07` — 빌드 시스템과 재현 가능 빌드](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/) — 의존 DAG · 시각 대 내용 해시 · 캐시 키 · 작업 기반 대 산출물 기반.
- [`cs/language/19` — 모듈과 의존성 해소](../../../../cs/language/19-modules-and-dependency-resolution/) — Maven · Gradle · npm · Go 가 버전을 고르는 규칙의 비교, `NoSuchMethodError` 의 까닭, 잠금 파일.
- [`cs/data-structure/34` — 의존성 해결기](../../../../cs/data-structure/34-dependency-resolver/) — 위상 정렬로 차례를 정하는 자료구조.
- [`cs/engineering-practice/06` — CI/CD 파이프라인](../../../../cs/engineering-practice/06-ci-cd-pipelines/) — 이 빌드를 자동으로 돌리는 자리.

## 용어 풀이

> **묶음 작업(lifecycle task)** — 스스로 하는 일 없이 다른 작업에 기대기만 하는 작업. `build` · `check` · `assemble` 이 그 예다.

> **지문(fingerprint)** — 작업의 입력이나 출력을 요약한 값. 파일의 경로와 내용의 해시로 만든다.

> **전이 의존성(transitive dependency)** — 내가 적은 의존성이 다시 기대는 의존성. `lib-a` 가 끌어온 `money` 가 그 예다.

> **제약(dependency constraint)** — 모듈의 버전에 거는 조건. 보통 「이 모듈이 그래프에 들어온다면 이 버전 이상」이라는 뜻이다. 모듈을 그래프에 넣지는 않는다.

> **BOM(bill of materials)** — 함께 쓰도록 맞춘 버전의 목록만 담은 POM 파일.

## 더 들어가면

- **빌드 캐시와 구성 캐시** — 앞쪽은 작업의 출력을 입력의 키로 저장해 다른 빌드가 꺼내 쓰게 하고(`FROM-CACHE`), 뒤쪽은 구성 단계의 결과를 저장한다. 실험의 출력 끝마다 구성 캐시를 켜 보라는 안내 줄이 찍혔다. 둘 다 켜지 않았다.
- **버전 카탈로그(`gradle/libs.versions.toml`)** — 버전을 한 파일에 모으는 길이다. 다루지 않았다.
- **`exclude` 와 capability 충돌** — 전이 의존성을 빼는 것, 이름이 다른 두 모듈이 같은 기능을 줄 때의 충돌이다. 다루지 않았다.
- **Maven** — 같은 자리의 다른 도구다. 버전은 가까운 선언이 이긴다. [`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/)과 [`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/)의 실험이 Maven 으로 돌린 것이다.
- **작업을 클래스로 쓰기(`@InputFile` · `@OutputDirectory`) · 병렬 실행 · 여러 저장소의 우선순위** — 이 글의 범위 밖이다.

## 실행 환경

**기준 소스** — [Gradle User Manual 9.9.4](https://docs.gradle.org/9.9.4/userguide/userguide.html) 의 [Build Lifecycle](https://docs.gradle.org/9.9.4/userguide/build_lifecycle.html) · [Understanding Tasks](https://docs.gradle.org/9.9.4/userguide/more_about_tasks.html)(꼬리표) · [Controlling Task Execution](https://docs.gradle.org/9.9.4/userguide/controlling_task_execution.html) · [Incremental build](https://docs.gradle.org/9.9.4/userguide/incremental_build.html) · [Task configuration avoidance](https://docs.gradle.org/9.9.4/userguide/task_configuration_avoidance.html) · [The Java Plugin](https://docs.gradle.org/9.9.4/userguide/java_plugin.html) · [The Java Library Plugin](https://docs.gradle.org/9.9.4/userguide/java_library_plugin.html) · [Testing in Java & JVM projects](https://docs.gradle.org/9.9.4/userguide/java_testing.html) · [Upgrading to Gradle 9](https://docs.gradle.org/9.9.4/userguide/upgrading_major_version_9.html) · [Graph Resolution](https://docs.gradle.org/9.9.4/userguide/graph_resolution.html) · [Declaring Versions and Ranges](https://docs.gradle.org/9.9.4/userguide/dependency_versions.html) · [Declaring Dependency Constraints](https://docs.gradle.org/9.9.4/userguide/dependency_constraints.html) · [Platforms](https://docs.gradle.org/9.9.4/userguide/platforms.html) · [Viewing Dependencies](https://docs.gradle.org/9.9.4/userguide/viewing_debugging_dependencies.html) · [Locking Versions](https://docs.gradle.org/9.9.4/userguide/dependency_locking.html) · [Dependency Caching](https://docs.gradle.org/9.9.4/userguide/dependency_caching.html) · [Command-Line Interface](https://docs.gradle.org/9.9.4/userguide/command_line_interface.html) · [Gradle Wrapper](https://docs.gradle.org/9.9.4/userguide/gradle_wrapper.html) 를 받아 읽었다.
**실행 검증** — 이 글의 출력은 **Gradle 9.9.4**(Kotlin DSL) · Temurin **JDK 21.0.5** · 리눅스 x86-64 에서 `gradle --console=plain …` 으로 실제로 돌려 받은 것이다. (5)의 테스트는 Maven Central 에서 받은 JUnit 6.1.3 으로, (7) ~ (9)의 의존성은 `javac` 와 `jar` 로 폴더에 만든 Maven 꼴 저장소(`demo:money` 1.0 · 2.0 · 2.1 등)로 돌렸다. 출력에서는 빈 줄 · 걸린 시간 · 구성 캐시 안내 줄 · `dependencyInsight` 의 속성 표 · 보고서의 경로를 뺐고, (2)의 `--task-graph` 는 되풀이되는 가지를 줄였고, (4)와 (5) · (8)의 표는 여러 실행의 작업 줄을 모아 옮긴 것이다.
**버전** — 2026-12-31 에 `services.gradle.org/versions/current` 로 확인한 현재 정식 버전이 9.9.4(빌드 시각 2026-12-10)다.
**경계** — 빌드가 DAG 인 까닭 · 캐시 키 · 재현 가능 빌드는 [`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/), 버전을 고르는 규칙의 생태계별 비교와 잠금 파일의 원리는 [`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/)가 정본이다. 여기는 **Gradle 의 빌드 파일을 읽고, 작업 줄과 의존성 나무를 읽어 까닭을 찾는 법**만 다룬다. Kotlin DSL 의 문법 자체와 Kotlin 컴파일러 플러그인은 다루지 않았다.
선행 — [61번](../61-junit-jupiter-tests-and-assertions/).
