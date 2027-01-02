# kotlin/syntax/60 — Gradle Kotlin DSL 과 컴파일러 플러그인: 접근자·all-open·KSP — 정리 (힌트)

이 주제는 이 목록의 「뺀 것」 표가 「빌드 도구 층」이라며 비워 둔 자리를 메운다. 앞의 주제들은 `kotlinc` 를 손으로 불러 컴파일했고, [59번 주제](../59-kotlin-test-and-junit/)는 클래스패스의 jar 셋을 손으로 맞추면서 「빌드 도구를 쓰면 이 조각 맞추기를 도구가 한다」고만 적었다. 실제 Kotlin 프로젝트에서 그 일을 하는 파일이 `build.gradle.kts` 이고, 그 파일에는 소스를 아무리 읽어도 보이지 않는 결정이 들어 있다 — [19번 주제](../19-inheritance-open-final-override/)가 배운 「클래스는 기본이 `final`」을 되돌리는 all-open, 소스에 없는 함수를 만들어 넣는 KSP 가 그렇다. 앞에서는 [37번 주제](../37-lambdas-with-receiver-and-type-safe-builders/)의 리시버 지정 람다(빌드 파일의 `dependencies { … }` 가 그것이다)와 19번의 `final` 기본값에서 이어지고, 뒤로는 Spring 같은 프레임워크의 빌드 파일을 읽는 일로 넘어간다. 작업 그래프와 의존성 해소는 Java 갈래의 62번 주제(`languages/java/syntax/62-gradle-build-and-dependency-resolution`)가 맡고, 여기는 **빌드 파일을 Kotlin 코드로 읽는 법과, 빌드 파일이 컴파일 결과를 바꾸는 두 장치**까지다.

## 한눈에 — 쉽게 말하면

**`build.gradle.kts` 는 Gradle 이 컴파일해서 돌리는 Kotlin 코드이고, 그 안의 플러그인 몇 줄이 「소스에 적힌 대로」가 아닌 클래스 파일을 만든다.** 컴파일러 플러그인(compiler plugin)은 컴파일러에 끼워 컴파일 도중에 코드를 살피거나 바꾸는 jar 이고, KSP(Kotlin Symbol Processing — Kotlin 기호 처리)는 소스의 선언을 읽어 새 소스 파일을 만드는 도구다.

- **빌드 파일도 컴파일된다.** → 본문에 적은 이름의 오타는 본문의 어느 줄도 돌기 전에 한꺼번에 걸린다
- **`implementation(…)` 같은 이름은 `plugins { }` 가 적용한 플러그인에서 만들어진다.** → 플러그인을 다른 길로 적용하면 같은 이름이 「없는 이름」이 된다
- **all-open 은 정해 둔 애너테이션이 붙은 클래스에서 `final` 을 뗀다.** → 소스에 `open` 이 없는데 상속이 된다. 애너테이션 이름이 어긋나면 아무 말 없이 `final` 로 남는다
- **KSP 는 새 파일만 만든다.** → 있는 클래스는 한 글자도 바뀌지 않고, 만든 코드는 `build/generated/ksp/` 에 있다

```text
 build.gradle.kts ──(Gradle 이 컴파일)──> 구성: 플러그인 적용 · 작업 등록
                                              │
      kotlin("jvm")              ─────────────┤  compileKotlin 이 컴파일러를 부른다
      kotlin("plugin.allopen")   ─────────────┤    -Xplugin=…allopen….jar  -P plugin:…:annotation=…
      id("com.google.devtools.ksp") ──────────┘  kspKotlin 이 compileKotlin 보다 먼저 돈다

 소스(.kt) ──> kspKotlin ──> build/generated/ksp/main/kotlin/*.kt   (새 파일만 · 있는 파일은 못 고친다)
      └──────────┬───────────────┘
                 ▼
          compileKotlin (+ all-open: 표시된 클래스의 final 을 뗀다) ──> .class
```

## 이 주제가 답하려는 질문

1. **`build.gradle.kts` 의 이름들은 어디서 오나** — 왜 어떤 빌드 파일에서는 `implementation` 이 「없는 이름」인가.
2. **빌드 파일의 플러그인 한 줄은 컴파일러에게 무엇으로 전해지나** — all-open 은 클래스 파일의 무엇을 바꾸나.
3. **KSP 가 만든 코드는 어디에 있고, 무엇을 할 수 없나** — 컴파일러 플러그인과 어디가 다른가.

## 동작 방식

### (1) `build.gradle.kts` 는 Gradle 이 컴파일하는 Kotlin 코드다 — 오타는 본문이 돌기 전에 걸린다

Gradle 의 Kotlin DSL(빌드 파일을 Kotlin 으로 적는 방식) 문서는 「Everything in a Kotlin DSL script is Kotlin code, compiled and executed by Gradle」라고 적고, 스크립트가 빌드의 구성 단계에 컴파일된다고 적는다. 파일 이름이 `.gradle.kts` 로 끝나면 Kotlin DSL 이고 `.gradle` 이면 Groovy DSL 이다. 같은 내용의 빌드 파일을 두 방식으로 쓰고 오타를 둘씩 넣었다(`implementaton` · `maxParalelForks`).

```kotlin
// build.gradle.kts
plugins {
    java
}
println("플러그인 다음 줄")

dependencies {
    implementaton("org.example:lib:1.0")
}
tasks.named<Test>("test") {
    maxParalelForks = 2
}
```

```text
===== (Kotlin DSL) gradle help =====
e: build.gradle.kts:7:5: Unresolved reference 'implementaton'.
e: build.gradle.kts:10:5: Unresolved reference 'maxParalelForks'.
Script compilation errors:
2 errors
(exit 1)
===== (Groovy DSL — 같은 내용의 build.gradle) gradle help =====
> Configure project :
플러그인 다음 줄
Build file 'build.gradle' line: 7
> Could not find method implementaton() for arguments [org.example:lib:1.0] on object of type …DefaultDependencyHandler.
(exit 1)
===== (Groovy DSL — implementaton 만 고친 뒤) gradle help =====
플러그인 다음 줄
> Task :help
(exit 0)
===== (Groovy DSL — 같은 파일) gradle test =====
> Could not create task ':test'.
   > Could not set unknown property 'maxParalelForks' for task ':test' of type org.gradle.api.tasks.testing.Test.
(exit 1)
```

- **Kotlin DSL 은 오타 둘을 한 번에 알렸고 `println` 은 돌지 않았다.** 본문의 컴파일이 실패하면 본문의 어느 줄도 실행되지 않는다. 다만 `plugins { }` 블록은 본문보다 먼저 따로 컴파일되고 실행되므로((2)) 이미 돈 뒤다 — 그 블록 안에 둔 `println` 은 본문의 오류가 나오기 전에 찍혔다.
- **Groovy DSL 은 그 줄에 닿아야 안다.** 첫 오타 앞의 `println` 은 돌았고, 둘째 오타는 `gradle help` 에서는 드러나지 않다가 `test` 작업이 구성되는 `gradle test` 에서야 드러났다. 이름을 실행할 때 찾기 때문이다.
- **스크립트의 맨 위에서 쓰는 이름은 `Project` 의 것이다.** `build.gradle.kts` 에 `version = "1.0"` 과 `println("name=$name")` 을 적으면 그 프로젝트의 `version` 과 `name` 이 쓰인다(돌려서 `name=shop` 을 봤다). 문서는 스크립트 뒤에 선 객체가 빌드 파일은 `Project`, 설정 파일은 `Settings` 라고 적는다. `dependencies { … }` 나 `tasks.named("test") { … }` 의 `{ … }` 는 [37번 주제](../37-lambdas-with-receiver-and-type-safe-builders/)의 리시버 지정 람다다.
- **Gradle 은 자기 안에 든 Kotlin 으로 스크립트를 컴파일한다.** 이 글의 Gradle 9.9.4 는 `gradle --version` 에 `Kotlin: 2.4.21` 을 찍는다. 프로젝트의 소스를 컴파일하는 Kotlin 의 판((5))과는 따로다.

### (2) `plugins { }` 가 먼저 돌고, 접근자는 그 결과로 만들어진다

Groovy DSL 에서 `implementation` 은 실행할 때 이름으로 찾는다. Kotlin 은 컴파일할 때 그 이름이 있어야 하므로, Gradle 은 플러그인이 보탠 것(의존성 구성 · 확장 · 작업)마다 Kotlin 코드를 만들어 스크립트에 보이게 한다. 문서는 이것을 타입 안전 접근자(type-safe model accessors)라 부르고, 어떤 접근자가 있는지는 「right before evaluating the script body, immediately after the `plugins {}` block」에 정해진다고 적는다. 빌드 파일 넷을 `gradle help` 로 돌렸다.

```kotlin
// (가) 플러그인 없음            // (나) plugins 블록
dependencies {                   plugins { java }
    implementation("…:lib:1.0")  dependencies { implementation("…:lib:1.0") }
}

// (다) 본문에서 적용            // (라) 본문에서 만든 구성
apply(plugin = "java")           plugins { java }
dependencies {                   configurations.create("codegen")
    implementation("…:lib:1.0")  dependencies { codegen("…:gen:1.0") }
}
```

```text
(가) e: build.gradle.kts:2:5: Unresolved reference 'implementation'.   (exit 1)
(나) (exit 0)
(다) e: build.gradle.kts:4:5: Unresolved reference 'implementation'.   (exit 1)
(라) e: build.gradle.kts:7:5: Unresolved reference 'codegen'.          (exit 1)
```

- **`implementation` 은 Kotlin 의 낱말도 Gradle 의 기본 함수도 아니다.** Java 플러그인이 만든 의존성 구성의 이름이고, 그 플러그인이 `plugins { }` 로 적용됐을 때만 접근자가 생긴다((가) · (나)).
- **같은 플러그인을 `apply(plugin = "java")` 로 적용하면 접근자가 없다**((다)). 실행하면 플러그인은 적용되지만, 본문은 그 줄이 돌기 전에 이미 컴파일돼야 한다. 문서는 접근자가 없는 경우로 `apply(plugin = "id")` 로 적용한 플러그인 · 빌드 스크립트 자신이 만든 것 · `apply(from = …)` 의 스크립트 플러그인 · 다른 프로젝트가 밖에서 적용한 플러그인을 든다.
- **본문에서 만든 구성에도 접근자가 없다**((라)). 접근자는 `plugins { }` 직후의 상태로 만들어지고 그 뒤에 더한 것은 모른다.
- **`plugins { }` 는 본문보다 먼저 따로 컴파일된다.** 본문에 `val pluginName = "java"` 를 두고 `plugins { id(pluginName) }` 이라 쓰면 `Unresolved reference 'pluginName'` 하나만 나왔다 — 같은 파일의 본문에 있던 `testImplementation` 의 줄까지는 가지도 않았다.
- `kotlin("jvm")` 은 `id("org.jetbrains.kotlin.jvm")` 의 줄임이다. Kotlin 문서가 두 꼴을 Kotlin DSL 과 Groovy DSL 의 같은 자리에 나란히 적는다.

### (3) 접근자가 없을 때 — 문자열 이름·`configure<T>`·`named<T>`

접근자를 쓸 수 없는 자리에서는 이름을 문자열로, 타입을 타입 인자로 직접 적는다. 문서가 보이는 꼴을 돌렸다.

```kotlin
apply(plugin = "java")

dependencies {
    "implementation"("org.example:lib:1.0")
}
configure<JavaPluginExtension> {
    toolchain.languageVersion = JavaLanguageVersion.of(21)
}
tasks.named("test") {
    useJUnitPlatform()
}
```

```text
e: build.gradle.kts:10:5: Unresolved reference 'useJUnitPlatform'.
(exit 1)
```

- **`"implementation"(…)` 과 `configure<JavaPluginExtension> { … }` 은 컴파일됐다.** 앞은 구성의 이름을 문자열로, 뒤는 확장의 타입을 적은 것이다. `the<JavaPluginExtension>()` 은 구성하지 않고 그 확장을 꺼내기만 한다.
- **막힌 것은 `tasks.named("test") { … }` 다.** 타입을 적지 않으면 블록의 리시버가 `Task` 이고 `useJUnitPlatform` 은 `Test` 의 것이다. `tasks.named<Test>("test") { … }` 로 적으면 컴파일된다. `plugins { java }` 로 적용했다면 접근자 `tasks.test { … }` 가 이미 `Test` 타입이다.
- **문자열 이름은 컴파일러가 봐주지 않는다.** `"testImplementaton"("…")` 은 컴파일되고 구성 단계에서 `Configuration with name 'testImplementaton' not found.` 로, `tasks.named("tset") { … }` 은 `Task with name 'tset' not found in root project 'shop'.` 로 실패했다. (1)에서 얻은 것을 문자열을 쓰는 자리에서는 잃는다.
- 어떤 이름과 타입이 있는지는 `gradle kotlinDslAccessorsReport`(접근자의 Kotlin 코드를 찍는다)나 `gradle help --task <이름>`(작업의 타입)으로 찾는다고 문서가 적는다. 이 글은 두 명령을 돌리지 않았다.

### (4) `=` 로 넣는 지연 프로퍼티와 작업의 등록 — Gradle 이 스크립트에 거는 컴파일러 플러그인

Gradle 의 설정값은 대부분 `Property<T>` 다 — 값을 지금 정하지 않고 나중에 읽을 때 계산하게 하는 그릇이다. 문서는 Kotlin DSL 에서 「Using the `=` operator is the preferred way to call `set()`」이라고 적는다.

```kotlin
plugins {
    java
}

java {
    toolchain {
        languageVersion = 21
    }
}
```

```text
e: build.gradle.kts:7:9: None of the following candidates is applicable:
fun <T : Any> Property<T>.assign(value: T?): Unit:
  Argument type mismatch: actual type is 'Int', but 'JavaLanguageVersion?' was expected.
e: build.gradle.kts:7:25: No applicable 'assign' function found for '=' overload.
(exit 1)
```

- **이 `=` 는 대입이 아니라 `assign` 이라는 함수의 호출이다.** `languageVersion` 은 `val` 이고 타입이 `Property<JavaLanguageVersion>` 이다. Kotlin 은 `val` 에 대입을 허락하지 않으므로 보통이라면 다른 오류가 나왔어야 한다. 오류가 `assign` 의 후보를 말하는 것은 Gradle 이 스크립트를 컴파일할 때 **assignment 컴파일러 플러그인**을 걸기 때문이다 — Gradle 의 소스(`BtaCompiler.kt`, 태그 `v9.9.4`)가 이 플러그인을 `org.gradle.api.SupportsKotlinAssignmentOverloading` 애너테이션과 함께 등록하고, `Property<T>.assign` 은 `PropertyExtensions.kt` 에 「@since 8.2」로 들어 있다. 컴파일러 플러그인((6))의 첫 예가 빌드 파일 자신이다.
- **고친 꼴은 `languageVersion = JavaLanguageVersion.of(21)` 이다.** 타입이 맞아야 하는 것은 그대로다. `languageVersion.set(…)` 도 같은 뜻이다. 문서는 이 `=` 가 밖에서 보기에 세터가 없고 타입이 `Property` 나 `ConfigurableFileCollection` 인 프로퍼티에서 된다고 적는다.
- **작업은 `tasks.register("이름") { … }` 로 등록한다.** `register` 한 작업의 구성 블록은 그 작업이 필요할 때만 돈다 — 블록 안에 `println` 을 두면 `gradle help` 에서는 찍히지 않고 그 작업을 부를 때 찍혔다. 까닭과 `doLast` 는 Java 갈래의 62번 주제가 다룬다.
- **`val hello by tasks.registering { … }` 은 지금 경고가 나오는 꼴이다.** [17번 주제](../17-delegated-properties/)의 위임 프로퍼티로 변수 이름을 작업 이름으로 쓰는 문법인데, 돌리면 `'…registering…' is deprecated. Use 'val element = register(name) { }' instead. See the Gradle 9.6 upgrading guide.` 가 찍혔다. Gradle 9 의 업그레이드 안내서는 Kotlin DSL 의 위임 프로퍼티(`by registering` · `by creating` · `by existing` · `by getting` · `by project` · `by extra` 등)가 「deprecated and will be removed in Gradle 10」이라고 적는다. 오래된 빌드 파일에서 자주 보이므로 읽을 줄은 알아야 한다.

### (5) Kotlin Gradle 플러그인 — `kotlin { }` 의 `jvmToolchain` 과 `compilerOptions`

`kotlin("jvm") version "2.4.20"` 한 줄이 Kotlin Gradle 플러그인(KGP)을 적용한다. Kotlin 문서는 「The Kotlin Gradle plugin (KGP) and Kotlin share the same version numbering」이라고 적는다 — 따로 정하지 않으면 이 줄의 숫자가 소스를 컴파일하는 Kotlin 의 판이다(문서는 실험 기능인 `compilerVersion` 으로 다른 판을 고르는 길도 적는다. 이 글은 돌리지 않았다). 플러그인은 `compileKotlin` 작업과 `kotlin { }` 확장을 만든다. 같은 `Greeter.kt` 하나를 세 가지로 컴파일해 클래스 파일의 판 번호를 `javap -v` 로 봤다(Gradle 은 JDK 21 위에서 돌렸다). 아래는 (다)의 빌드 파일이고, (나)는 여기서 `kotlin { }` 블록을 뺀 것이다.

```kotlin
plugins {
    kotlin("jvm") version "2.4.20"
}
repositories { mavenCentral() }

kotlin {
    jvmToolchain(17)
    compilerOptions {
        allWarningsAsErrors = true
        freeCompilerArgs.add("-Xjsr305=strict")
    }
}
```

```text
(가) kotlinc Greeter.kt                                  major version: 52
(나) gradle compileKotlin  (kotlin { } 블록 없이)          major version: 65      -jvm-target 21
(다) gradle compileKotlin  (jvmToolchain(17))             major version: 61      -jvm-target 17  -jdk-home …/17.0.13-tem
```

- **같은 소스가 어디서 컴파일하느냐에 따라 다른 클래스 파일이 된다.** `kotlinc` 를 손으로 부르면 기본 `-jvm-target` 이 1.8 이라 52 이고(이 목록의 「실행 환경」이 적은 그대로다), Gradle 로는 아무것도 적지 않아도 65 였다. 오른쪽의 옵션은 `--debug` 로그의 `Kotlin compiler args:` 줄에서 옮긴 것이다(Kotlin 문서가 이 문자열을 찾으라고 적는다). 문서는 `jvmTarget` 을 적지 않으면 컴파일러가 기본값 1.8 로 읽는다고 적는데 이 실행은 21 을 넘겼다 — 관찰로 적는다.
- **`jvmToolchain(17)` 은 컴파일에 쓸 JDK 와 목표 판을 함께 정한다.** 문서는 툴체인이 `-jdk-home` 을 정하고, `jvmTarget` 을 따로 적지 않았으면 툴체인의 판으로 맞추고, Java 컴파일 · 테스트 작업의 툴체인도 함께 정한다고 적는다. (다)의 61 이 그것이다.
- **`jvmTarget` 만 17 로 적으면 빌드가 실패했다.** `kotlin { compilerOptions { jvmTarget = JvmTarget.JVM_17 } }` 만 두면 `Inconsistent JVM-target compatibility detected for tasks 'compileJava' (21) and 'compileKotlin' (17).` 이 나왔다. 문서는 이 검사가 Gradle 8.0 이상에서 기본으로 빌드를 실패시킨다고 적는다. 그래서 판은 툴체인으로 맞춘다.
- **컴파일러 옵션은 `compilerOptions { }` 에 타입을 가진 값으로 적는다.** `allWarningsAsErrors = true` 를 두고 `@Deprecated` 함수를 부르는 줄을 넣으면 `e: warnings found and -Werror specified` 로 실패했고, `false` 로 바꾸면 같은 줄이 `w:` 로 찍히고 통과했다. 이름이 없는 옵션은 `freeCompilerArgs.add("…")` 로 넘긴다. 문서는 이 블록을 확장 · 타깃 · 작업의 세 층에 둘 수 있고 아래 층이 위 층을 덮는다고 적는다.
- **`kotlinOptions { jvmTarget = "21" }` 은 옛 꼴이다.** 문서는 `kotlinOptions` 가 2.0.0 부터 폐기 예정이었다고 적고, 2.4.20 에서 돌리면 `'fun kotlinOptions(…)' is deprecated. Please migrate to the compilerOptions DSL.` 이 `e:` 로 나와 스크립트가 컴파일되지 않았다. 새 블록에 `jvmTarget = "21"` 이라 적어도 (4)와 같은 `assign` 오류가 난다 — 값의 타입이 문자열이 아니라 `JvmTarget` 이다.

### (6) 컴파일러 플러그인은 컴파일러에 끼우는 jar 다 — Gradle 플러그인은 `-Xplugin` 과 `-P` 를 넘긴다

Kotlin 문서는 컴파일러 플러그인을 「hook into the compilation process to analyze or change code while it's being compiled, without modifying the compiler itself」라고 적는다. Kotlin 팀이 관리하는 것으로 all-open · no-arg · kapt · Serialization · Power-assert · SAM with receiver 등을 들고, 직접 만드는 것은 「the Kotlin compiler plugin API is unstable」이라 마지막 수단으로만 하라고 적는다. 이름이 같아 헷갈리는 둘을 나눈다.

```text
 Gradle 플러그인  kotlin("plugin.allopen")        빌드 파일에서 적용한다 · allOpen { } 블록을 만든다
        │  compileKotlin 이 컴파일러를 부를 때 아래 둘을 덧붙인다
        ▼
 컴파일러 플러그인  -Xplugin=…/kotlin-allopen-compiler-plugin-embeddable-2.4.20.jar
 그 옵션           -P plugin:org.jetbrains.kotlin.allopen:annotation=shop.Proxied
```

- **위 두 줄은 실제로 넘어간 것이다.** 빌드 파일에 `kotlin("plugin.allopen") version "2.4.20"` 과 `allOpen { annotation("shop.Proxied") }` 를 두고 `gradle compileKotlin --debug` 의 `Kotlin compiler args:` 줄에서 옮겼다(jar 의 경로는 줄였다). Gradle 플러그인은 jar 를 받아 오고 옵션을 글자로 바꿔 넘기는 껍데기이고, 클래스 파일을 바꾸는 것은 컴파일러 안에서 도는 jar 다.
- **그래서 `kotlinc` 로도 똑같이 된다.** kotlinc 배포본의 `lib/` 에 `allopen-compiler-plugin.jar` 가 들어 있고, 그 jar 의 `META-INF/services/` 에는 옵션을 읽는 클래스(`CommandLineProcessor`)와 컴파일러에 확장을 등록하는 클래스(`CompilerPluginRegistrar`)의 이름이 적혀 있다(jar 를 열어 봤다). 아래 (7)은 Gradle 없이 `kotlinc` 로 돌렸다.
- **jar 와 옵션은 둘 다 있어야 하고, 하나가 빠져도 오류가 없다.** `@Proxied` 가 붙은 클래스 하나를 다섯 가지로 컴파일했다 — 플러그인 없이 · `-Xplugin` 만 · `-P …annotation=shop.Proxied` 만 · 둘 다 · 둘 다이되 이름을 `annotation=Proxied` 로. 다섯 번 모두 경고 없이 종료 코드 0 이었고, 클래스가 열린 것은 「둘 다 · 패키지까지 맞는 이름」 하나뿐이었다.

### (7) all-open — 애너테이션이 붙은 클래스의 `final` 을 뗀다

Kotlin 의 클래스와 멤버는 기본이 `final` 이다([19번 주제](../19-inheritance-open-final-override/)). 하위 클래스를 실행 중에 만들어 끼워 넣는 프레임워크(Spring 의 프록시가 그렇다 — 19번의 「더 들어가면」)는 클래스가 열려 있어야 한다. all-open 문서는 이 플러그인이 「makes classes and their members open at compile time without requiring the `open` keyword」라고 적고, 어떤 클래스를 열지는 옵션에 등록한 애너테이션으로 정한다고 적는다.

```kotlin
package shop

annotation class Proxied

@Proxied
annotation class Service            // 메타 애너테이션 — Proxied 가 붙은 애너테이션

@Proxied
class OrderService {
    val limit: Int = 10
    fun place(item: String): String = "placed " + item
    final fun audit(): String = "audit"
}

@Service
class PayService { fun pay(): String = "paid" }

class PlainService { fun run(): String = "run" }

@Proxied
open class Base
class Derived : Base() { fun work(): String = "work" }
```

```text
===== kotlinc Shop.kt → javap -p =====            ===== kotlinc -Xplugin=… -P …annotation=shop.Proxied Shop.kt → javap -p =====
public final class shop.OrderService              public class shop.OrderService
  public final int getLimit();                      public int getLimit();
  public final String place(String);                public String place(String);
  public final String audit();                      public final String audit();
public final class shop.PayService                public class shop.PayService
  public final String pay();                        public String pay();
public final class shop.PlainService              public final class shop.PlainService
public final class shop.Derived extends shop.Base public class shop.Derived extends shop.Base
  public final String work();                       public String work();
```

- **클래스와 그 멤버(함수 · 프로퍼티의 게터)에서 `final` 이 빠졌다.** 소스는 한 글자도 같다. 다른 파일에서 `class LoggingOrderService : OrderService() { override fun place(…) … }` 를 컴파일하면 왼쪽의 클래스 파일에 대해서는 `this type is final, so it cannot be extended.` 와 `'place' in 'OrderService' is final and cannot be overridden.` 이, 오른쪽에 대해서는 통과하고 실행하면 `[log] placed book` 이 찍혔다.
- **소스에 직접 적은 `final` 은 남는다**(`audit`). 플러그인이 바꾸는 것은 「아무것도 적지 않았을 때의 기본값」이다.
- **메타 애너테이션과 상위 클래스로도 열린다.** `@Service` 는 `@Proxied` 가 붙은 애너테이션이라 `PayService` 가 열렸고, `Derived` 는 자신에게는 표시가 없지만 상위 클래스 `Base` 에 있어서 열렸다. 문서가 「If a class or any of its superclasses is annotated」와 메타 애너테이션을 둘 다 적는다. 표시가 없는 `PlainService` 는 그대로다.
- **`kotlin-spring` 은 all-open 에 Spring 의 애너테이션 목록을 미리 넣은 것이다.** 문서의 말로 「a preconfigured wrapper around the all-open plugin」이고, 적용하는 줄은 `kotlin("plugin.spring")` 이다. 목록은 소스(`AllOpenPluginNames.kt`, `v2.4.20`)의 `spring` 프리셋에 여섯 개로 적혀 있다 — `@Component` · `@Transactional` · `@Async` · `@Cacheable` · `@SpringBootTest` · `@Validated`(문서의 목록에는 앞의 다섯만 있다). `@Service` · `@Repository` · `@Controller` · `@Configuration` 은 Spring 이 `@Component` 를 붙여 둔 메타 애너테이션이라 함께 열린다고 문서가 적는다.
- **플러그인은 애너테이션의 이름만 본다.** Spring 없이 `org.springframework.stereotype.Component` 와 `org.springframework.transaction.annotation.Transactional` 이라는 이름의 빈 애너테이션을 직접 선언하고 `-P plugin:org.jetbrains.kotlin.allopen:preset=spring` 으로 컴파일했더니 그 표시가 붙은 클래스가 열렸다.
- **표시를 메서드에만 붙인 클래스는 열리지 않았다.** 같은 실행에서 클래스에는 아무것도 없고 함수 하나에만 `@Transactional` 을 붙인 `ReportService` 는 `public final class` 로 남았고 그 함수도 `final` 이었다. 문서의 규칙은 「클래스에 그 애너테이션이 있을 때」다. `@Component` 를 붙인 `data class` 도 열렸다(만들어 준 `copy` 와 `component1` 은 `final` 로 남았다).
- **`object` 는 표시를 붙여도 `final` 로 남았다.** 표시한 클래스 안에 둔 중첩 클래스와 `companion object` 도 열리지 않았다 — 문서에는 이 경우의 설명이 없어 이 판의 관찰로 적는다.

### (8) KSP — 소스를 읽어 새 파일을 만들고, 있는 코드는 고치지 못한다

KSP 문서는 KSP 를 「a framework for Kotlin source code generation」이라 적고, KSP 로 만든 것을 기호 처리기(symbol processor — 이하 처리기)라 부른다. 처리기는 클래스 · 함수 · 프로퍼티 같은 선언을 읽어 새 파일을 만든다. 문서가 적는 한계는 둘이다 — 「KSP-based processors can't examine expressions or statements, and they can't modify the source code」. 문서의 길잡이대로 모듈 셋(`annotations` · `processor` · `app`)을 만들었다. 처리기는 `@Summary` 가 붙은 클래스마다 `<클래스>Summary.kt` 를 만들어 확장 함수 `summary()` 와 프로퍼티의 이름 · 타입 목록을 넣는다.

```kotlin
// app/build.gradle.kts                       // app/src/main/kotlin/shop/Order.kt
plugins {                                     @Summary
    kotlin("jvm")                             class Order(val id: Long, val memo: String?)
    id("com.google.devtools.ksp")
    application                               // app/src/main/kotlin/shop/Main.kt
}                                             fun main() {
dependencies {                                    println(Order(7, null).summary())
    implementation(project(":annotations"))       println(orderFields)
    ksp(project(":processor"))                }
}
```

```text
===== gradle :app:run =====
> Task :app:kspKotlin
> Task :app:compileKotlin
> Task :app:run
Order(id=7, memo=null)
[id: Long, memo: String?]
===== app/build/generated/ksp/main/kotlin/shop/OrderSummary.kt =====
package shop

val orderFields: List<String> = listOf("id: Long", "memo: String?")

fun Order.summary(): String = "Order(id=$id, memo=$memo)"
===== javap -p shop.Order shop.OrderSummaryKt =====
public final class shop.Order {                 … 생성자 · getId · getMemo 뿐이다
public final class shop.OrderSummaryKt {
  public static final java.lang.String summary(shop.Order);
```

- **`Main.kt` 가 부르는 `summary()` 는 손으로 쓴 소스 어디에도 없다.** `kspKotlin` 이 `compileKotlin` 보다 먼저 돌아 `build/generated/ksp/main/kotlin/` 에 파일을 만들고, 컴파일러가 원래 소스와 그 파일을 함께 컴파일한다. 문서가 적는 차례 그대로다 — 처리기를 돌린다 → 새 파일을 만든다 → 원래 소스와 만든 코드를 함께 컴파일한다.
- **`Order` 의 클래스 파일은 바뀌지 않았다.** `summary` 는 `Order` 의 메서드가 아니라 만든 파일(`OrderSummaryKt`)의 정적 메서드, 곧 확장 함수([13번 주제](../13-extension-functions-and-properties/))다. 처리기가 있는 클래스에 멤버를 더할 길이 없어서 이런 꼴이 된다. 확장 함수라서 `Order` 를 상속한 클래스의 객체에 불러도 `Order` 용으로 만든 그 함수가 돈다 — 하위 클래스가 더한 프로퍼티는 찍히지 않았다(all-open 으로 `Order` 를 열고 하위 클래스를 둔 모듈에서 돌려 봤다). (7)의 all-open 이 `Order` 자신의 클래스 파일을 바꾼 것과 반대다.
- **처리기는 Kotlin 의 타입을 그대로 본다.** 만든 목록에 `memo: String?` 의 `?` 가 남아 있다. Java 애너테이션 처리기를 쓰게 해 주는 kapt 는 Kotlin 소스를 Java 의 빈 껍데기(stub)로 옮긴 뒤 그 처리기를 돌린다. 문서는 그 과정이 「expensive, significantly increases build time, and loses some Kotlin-specific features in translation」이라고 적고 KSP 로 옮기는 길잡이를 둔다. 이 글은 kapt 를 돌리지 않았다.
- **`ksp(…)` 는 의존성 구성의 이름이다.** KSP 의 Gradle 플러그인이 만든 접근자라 (2)의 규칙을 따른다. 이 줄을 지우고 돌리면 `kspKotlin` 은 그대로 지나가고 `compileKotlin` 이 `Unresolved reference 'summary' on receiver of type 'Order'.` 로 실패했다. IDE 에서 만든 코드가 빨갛게 보이는 것도 같은 까닭이다 — 문서가 빌드하기 전에는 「unresolved reference」로 보이는 것이 정상이라고 적는다.
- 처리기 쪽의 꼴은 이렇다 — `SymbolProcessorProvider` 를 구현한 클래스의 이름을 `META-INF/services/com.google.devtools.ksp.processing.SymbolProcessorProvider` 에 적어 두면 KSP 가 찾아 `create` 를 부르고, 돌려받은 `SymbolProcessor` 의 `process(resolver)` 를 부른다. 이 글의 처리기는 `resolver.getSymbolsWithAnnotation("shop.Summary")` 로 클래스를 찾아 `codeGenerator.createNewFile(…)` 로 파일을 만든다(60줄쯤이고 여기에는 싣지 않았다).

### (9) KSP 의 라운드와 증분 처리 — `process` 는 여러 번 불리고, 바뀐 파일만 다시 본다

문서는 「KSP runs processors in rounds」라고 적는다. 한 라운드에서 새 파일이 만들어지면 그 파일을 대상으로 `process` 가 또 불리고, 「Multiple-round processing ends when an entire round generates no new files」다. 위 처리기의 `process` 첫머리에 라운드 번호 · 새 파일 · 찾은 클래스를 찍는 줄을 두고(`logger.warn`), `@Summary` 가 붙은 `Coupon.kt` 를 하나 더 둔 뒤 소스를 바꿔 가며 돌렸다.

```text
(가) 처음            > Task :app:kspKotlin
                     w: [ksp] round 1: newFiles=[Coupon.kt, Main.kt, Order.kt] found=[Coupon, Order]
                     w: [ksp] round 2: newFiles=[CouponSummary.kt, OrderSummary.kt] found=[]
(나) 그대로 다시      > Task :app:kspKotlin UP-TO-DATE
(다) Main.kt 만 고침  w: [ksp] round 1: newFiles=[Main.kt] found=[]
(라) Order.kt 를 고침 w: [ksp] round 1: newFiles=[Order.kt] found=[Order]
                     w: [ksp] round 2: newFiles=[OrderSummary.kt] found=[]
```

- **`process` 는 두 번 불렸다.** 첫 라운드가 파일 둘을 만들었으므로 둘째 라운드가 열렸고, 거기서 아무것도 만들지 않아 끝났다. 문서는 둘째 라운드부터 `getSymbolsWithAnnotation` 이 새로 만들어진 파일과 미뤄 둔 기호에서만 찾는다고 적는다 — 둘째 라운드의 `found=[]` 가 그것이다.
- **라운드마다 같은 이름의 파일을 만들면 실패한다.** `process` 끝에 찾은 것이 없어도 `SummaryIndex.kt` 를 만드는 줄을 더했더니 둘째 라운드에서 `e: [ksp] kotlin.io.FileAlreadyExistsException: …/SummaryIndex.kt` 로 `kspKotlin` 이 실패했다. 찾은 것이 있을 때만 만들게 고치면 통과했다.
- **바뀐 것이 없으면 작업이 돌지 않고, 바뀌면 바뀐 파일만 다시 본다**((나) ~ (라)). `Order.kt` 를 고쳤을 때 `Coupon` 은 다시 처리되지 않았다. 문서는 증분 처리가 기본으로 켜져 있고(`ksp.incremental=false` 로 끈다), 처리기가 출력마다 「어느 소스에서 나왔는가」를 `Dependencies` 로 알려야 한다고 적는다. 위 처리기는 `Dependencies(aggregating = false, 그 클래스의 파일)` 을 넘겼다 — 문서의 말로 isolating 출력(정해 준 소스에만 기대는 출력)이다.
- **출력이 기대는 소스를 덜 알리면 증분 빌드의 결과가 조용히 틀린다.** 찾은 클래스의 수를 `SummaryIndex.kt` 에 적는 출력을 `Dependencies(aggregating = true)` 로 소스 없이 만들었다. 처음에는 `summaryCount = 2` 였고, `Order.kt` 만 고쳐 다시 돌리니 `found=[Order]` 로 파일이 다시 만들어져 `summaryCount = 1` 이 됐다. 오류도 경고도 없었다. 문서는 aggregating 출력이 「등록한 소스와 새로 생기거나 바뀐 소스」를 다시 처리하게 한다고 적는데, 이 출력에는 `Coupon.kt` 가 등록돼 있지 않았다.
- 처리기는 아직 처리할 수 없는 기호를 `process` 의 반환값으로 돌려줘 다음 라운드로 미룰 수 있다(`validate()` 로 가린다). 이 글의 처리기는 늘 빈 목록을 돌려줬고 미루는 것은 돌리지 않았다.

## 문법 — 형태와 규칙

**형태** — Kotlin 프로젝트의 빌드 파일에서 이 글이 다룬 줄은 다음이 전부다.

| 줄 | 뜻 | 어디서 |
|---|---|---|
| `plugins { kotlin("jvm") version "2.4.20" }` | Kotlin Gradle 플러그인 · 숫자가 Kotlin 의 판 | (2) · (5) |
| `kotlin { jvmToolchain(21); compilerOptions { … } }` | 컴파일에 쓸 JDK 와 목표 판 · 컴파일러 옵션 | (5) |
| `kotlin("plugin.allopen")` + `allOpen { annotation("패키지.이름") }` | all-open 과 그 옵션 | (6) · (7) |
| `kotlin("plugin.spring")` | all-open + Spring 의 애너테이션 목록 | (7) |
| `id("com.google.devtools.ksp") version "2.3.16"` + `ksp(처리기)` | KSP 와 돌릴 처리기 | (8) |
| `"이름"(…)` · `configure<T> { }` · `tasks.named<T>("이름") { }` | 접근자가 없을 때 | (3) |

**주의할 꼴** — 컴파일은 되지만 뜻이 다른 꼴이 넷 있고 모두 위에서 돌렸다: 패키지를 뺀 `annotation("Proxied")`((6)) · 메서드에만 붙인 `@Transactional`((7)) · 문자열로 적은 틀린 이름 `"testImplementaton"(…)`((3)) · 소스를 등록하지 않은 aggregating 출력((9)).

## 어디서 틀리나

1. **`implementation` 을 Gradle 의 기본 낱말로 안다.** 플러그인이 만든 접근자다. `plugins { }` 밖에서 적용한 플러그인에는 접근자가 없다((2)).
2. **빌드 파일의 오류 줄을 위에서부터 고친다.** `plugins { }` 는 따로 먼저 컴파일되므로 그 블록의 오류가 풀려야 본문의 오류가 보인다((2)).
3. **`languageVersion = 21` 이 왜 안 되는지 「`val` 이라서」라고 읽는다.** `=` 는 `assign` 의 호출이고, 막힌 까닭은 값의 타입이다((4) · (5)).
4. **소스에 `open` 이 없으니 `final` 이라고 믿는다.** all-open 이 걸린 모듈에서는 빌드 파일과 애너테이션을 함께 봐야 안다((7)).
5. **all-open 을 걸었으니 열렸다고 믿는다.** 이름이 어긋나거나 표시가 메서드에만 있으면 오류 없이 `final` 로 남는다. `javap` 로 확인한다((6) · (7)).
6. **KSP 가 만든 함수를 소스 폴더에서 찾는다.** `build/generated/ksp/` 에 있고, 빌드하기 전에는 없다((8)).
7. **증분 빌드가 통과했으니 만든 코드가 맞다고 믿는다.** 출력이 기대는 소스를 처리기가 덜 알리면 일부만 다시 처리된 결과가 남는다((9)).

## 구현 세부사항 대 언어 보장

이 표는 글의 사실이 문서와 소스가 약속한 것인지, 이 판에서 본 것인지를 나눠 적는다.

| 항목 | 어느 쪽인가 | 근거 |
|---|---|---|
| 스크립트는 Gradle 이 컴파일하는 Kotlin 코드 · 접근자는 `plugins { }` 직후에 정해진다 · 접근자가 없는 네 경우 | Gradle 문서(Kotlin DSL Primer, 9.9.4) | (1) \~ (3) |
| `=` 가 `Property` 의 `set` · 위임 프로퍼티의 폐기 예정 | Gradle 문서와 업그레이드 안내서 | (4) |
| 스크립트에 assignment · SAM-with-receiver 플러그인을 건다 | Gradle 의 소스(`v9.9.4`) | (4) |
| KGP 와 Kotlin 의 판 번호가 같다 · 툴체인이 하는 일 · `compilerOptions` 의 세 층 · 목표 판 검사 | Kotlin 문서 | (5) |
| all-open 이 여는 대상(클래스 · 상위 클래스 · 메타 애너테이션) · `kotlin-spring` 의 목록 | Kotlin 문서와 소스(`v2.4.20`) | (7) |
| KSP 는 새 파일만 만든다 · 식과 문장을 보지 못한다 · 라운드가 끝나는 조건 · 증분 처리의 규칙 | KSP 문서 | (8) · (9) |
| 오류와 경고의 글자 · Gradle 에서 기본으로 넘어간 `-jvm-target 21` · jar 나 옵션이 빠져도 조용한 것 · `data class` 가 열리고 `object` 는 열리지 않은 것 · `summaryCount` 가 1 이 된 것 | 이 판의 관찰 | (1) \~ (9) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고르는 것 | 왜 |
|---|---|---|
| 플러그인을 적용한다 | `plugins { }` 블록 | 접근자가 생기고 오타가 컴파일에서 걸린다((2)) |
| 바이트코드의 판을 정한다 | `kotlin { jvmToolchain(N) }` | Java 와 Kotlin 의 목표 판이 함께 맞는다((5)) |
| 프레임워크가 하위 클래스를 만들어야 한다 | `kotlin("plugin.spring")` 이나 all-open | 클래스마다 `open` 을 적지 않는다. 대신 소스만 봐서는 열린 줄 모른다((7)) |
| 몇 클래스만 열면 된다 | 소스에 `open` | 읽는 사람이 소스에서 바로 안다 |
| 선언을 보고 코드를 만든다 | KSP | 있는 코드를 바꾸지 않고, 만든 결과를 파일로 읽을 수 있다((8)) |
| 컴파일 도중에 있는 코드를 바꿔야 한다 | 이미 있는 컴파일러 플러그인 | 직접 만드는 것은 문서가 마지막 수단이라 한다((6)) |

## 핵심 문장

1. **`build.gradle.kts` 는 Gradle 이 컴파일하는 Kotlin 코드다** — 본문에 적은 이름의 오타는 본문의 어느 줄도 돌기 전에 한꺼번에 걸린다.
2. **`implementation` 같은 이름은 `plugins { }` 가 적용한 플러그인에서 만들어진 접근자다** — 다른 길로 적용했으면 문자열 이름과 타입을 직접 적는다.
3. **Gradle 플러그인은 컴파일러에게 `-Xplugin`(jar)과 `-P`(옵션)를 넘길 뿐이고, 클래스 파일을 바꾸는 것은 컴파일러 플러그인이다.**
4. **all-open 은 등록한 애너테이션이 붙은 클래스와 멤버에서 `final` 을 뗀다** — 이름이 어긋나거나 표시가 메서드에만 있으면 조용히 `final` 로 남는다.
5. **KSP 는 새 파일만 만들고 있는 코드는 고치지 못한다** — 만든 코드는 `build/generated/ksp/` 에 있고, `process` 는 라운드마다 불린다.

## 관련 자료

- [59번 주제](../59-kotlin-test-and-junit/) — 선행. 클래스패스의 jar 를 손으로 맞추던 자리. [19번](../19-inheritance-open-final-override/) — `final` 이 기본인 까닭. all-open 이 되돌리는 규칙이다.
- [37번](../37-lambdas-with-receiver-and-type-safe-builders/) · [17번](../17-delegated-properties/) · [13번](../13-extension-functions-and-properties/) · [35번](../35-annotations-and-use-site-targets/) — 빌드 파일의 `{ … }` · `by` · 만든 확장 함수 · 애너테이션 선언이 쓰는 문법.
- [`cs/engineering-practice/07`](../../../../cs/engineering-practice/07-build-systems-and-reproducibility/) · [`cs/language/19`](../../../../cs/language/19-modules-and-dependency-resolution/) — 빌드 시스템과 의존성 해소의 원리. [`../../언어-특성/README.md`](../../언어-특성/README.md) — Kotlin 을 고를 때의 빌드 비용(kapt 와 KSP).
- 출처 — [Gradle Kotlin DSL Primer 9.9.4](https://docs.gradle.org/9.9.4/userguide/kotlin_dsl.html) · [Upgrading within Gradle 9](https://docs.gradle.org/9.9.4/userguide/upgrading_version_9.html) · [Configure a Gradle project](https://kotlinlang.org/docs/gradle-configure-project.html) · [Compiler options in the Kotlin Gradle plugin](https://kotlinlang.org/docs/gradle-compiler-options.html) · [Compiler plugins](https://kotlinlang.org/docs/compiler-plugins-overview.html) · [All-open](https://kotlinlang.org/docs/all-open-plugin.html) · [Kotlin-spring](https://kotlinlang.org/docs/kotlin-spring-plugin.html) · [Kotlin-jpa](https://kotlinlang.org/docs/kotlin-jpa-plugin.html) · [Build tools API](https://kotlinlang.org/docs/build-tools-api.html) · [KSP 개요](https://kotlinlang.org/docs/ksp-overview.html) · [Getting started with KSP](https://kotlinlang.org/docs/ksp-quickstart.html) · [Multiple-round processing](https://kotlinlang.org/docs/ksp-multi-round.html) · [Incremental processing](https://kotlinlang.org/docs/ksp-incremental.html) · [Migrate from kapt to KSP](https://kotlinlang.org/docs/ksp-kapt-migration.html).

## 용어 풀이

> **Kotlin DSL** — Gradle 의 빌드 파일을 Kotlin 으로 적는 방식. 파일 이름이 `.gradle.kts` 로 끝난다.

> **접근자(type-safe model accessor)** — 플러그인이 보탠 구성 · 확장 · 작업을 Kotlin 의 이름으로 쓰게 Gradle 이 만들어 주는 코드. [16번 주제](../16-properties-backing-field-lateinit-const/)의 접근자(프로퍼티의 게터 · 세터)와는 다른 말이다.

> **툴체인(toolchain)** — 컴파일과 테스트에 쓸 JDK 를 빌드 파일에 판 번호로 적어 두는 장치. Gradle 을 돌리는 JDK 와 따로다.

> **라운드(round)** — KSP 가 처리기의 `process` 를 한 번 부르는 단위. 새 파일이 만들어지면 다음 라운드가 열린다.

## 더 들어가면

- **no-arg 와 `kotlin-jpa`** — no-arg 는 표시한 클래스에 인자 없는 생성자를 만들고, `kotlin-jpa` 는 no-arg 와 all-open 둘을 JPA 의 애너테이션(`@Entity` · `@Embeddable` · `@MappedSuperclass`)으로 미리 맞춘 것이라고 문서가 적는다. 이 글은 돌리지 않았다.
- **SAM-with-receiver** — Gradle 이 스크립트에 거는 또 하나의 컴파일러 플러그인이다. Java 로 쓴 `Action<T>` 를 받는 자리에서 `{ … }` 의 `it` 이 리시버가 되게 한다((4)의 소스가 `org.gradle.api.HasImplicitReceiver` 와 함께 등록한다).
- **버전 카탈로그와 `buildSrc`** — 플러그인과 라이브러리의 판을 한곳에 모으는 길. 이 글은 다루지 않았다.

## 실행 환경

**기준 소스** — Gradle User Manual 9.9.4 의 Kotlin DSL Primer 와 Upgrading within Gradle 9, Gradle 저장소의 태그 `v9.9.4` 에서 `BtaCompiler.kt` · `PropertyExtensions.kt` · `SupportsKotlinAssignmentOverloading.java`, Kotlin 문서의 위 쪽들, Kotlin 저장소의 태그 `v2.4.20` 에서 `AllOpenPluginNames.kt` 를 받아 읽었다.
**실행 검증** — 이 글의 출력 · 오류 · 경고는 모두 **Gradle 9.9.4 · Kotlin Gradle 플러그인 2.4.20 · KSP 2.3.16 · kotlinc 2.4.20 · Temurin JDK 21.0.5**(리눅스 x86-64)에서 실제로 얻었다((5)의 (다)는 같은 PC 의 JDK 17.0.13 을 툴체인이 찾아 썼다). Gradle 은 `gradle --console=plain <작업>` 으로, (6)의 다섯 가지와 (7)은 Gradle 없이 `kotlinc` 와 `javap -p` 로 돌렸다. 플러그인과 KSP 는 Maven Central 과 Gradle 의 플러그인 저장소에서 받았다.
**출력에서 뺀 것** — 오류의 파일 경로 앞부분 · `FAILURE:` 아래의 되풀이되는 글과 `* Try:` 줄 · `BUILD …` 줄과 걸린 시간 · `SKIPPED` · `NO-SOURCE` · `UP-TO-DATE` 인 작업 줄의 대부분 · (8)과 (9)의 `annotations` · `processor` 모듈의 작업 줄 · (8)의 `w: [ksp]` 줄((9)에서 본다) · (9)의 프로그램 출력 줄 · `javap` 의 `Compiled from` 줄과 필드 · 생성자 줄 · (4)의 둘째 `assign` 후보 · (7)의 `java.lang.` 머리. (2)의 네 파일은 줄여 나란히 놓았고 오류의 줄 번호는 실제 파일의 것이다. (5)의 (가) · (나)는 `kotlin { }` 블록이 없는 빌드 파일로, (다)는 보인 파일 그대로 돌렸다. (7) · (8)의 소스는 `package` 줄을 빼거나 한 줄로 줄여 적은 곳이 있다.
**버전** — 2026-12-31 기준 Gradle 의 현재 정식 판은 9.9.4, Kotlin 은 2.5.0(2026-12-02), KSP 는 2.3.16(2026-12-16)이다. Kotlin 은 이 갈래의 기준 판인 2.4.20 으로 돌렸다. Kotlin 문서의 표는 KGP 2.4.20 \~ 2.4.21 이 「fully supported」인 Gradle 을 7.6.3 \~ 9.7.0 으로 적고 그보다 새 Gradle 에서는 경고가 나오거나 새 기능이 안 될 수 있다고 적는다 — 9.9.4 에서 `--warning-mode all` 로 돌려 경고가 없는 것까지만 봤다. KSP 문서는 2.3.15 가 KGP 2.3.20 \~ 2.4.x 를 지원한다고 적는다. 2.5.0 에서는 돌리지 않았다.
**경계** — 작업 그래프 · `UP-TO-DATE` · 의존성 구성과 버전 충돌은 Java 갈래의 62번 주제가, 빌드가 그래프인 까닭과 재현 가능 빌드는 `cs/engineering-practice/07` 이 맡는다. Spring 의 프록시가 왜 하위 클래스를 만드는가, 멀티플랫폼의 KSP, kapt 의 설정, Maven 에서의 설정, 컴파일러 플러그인을 직접 만드는 법은 다루지 않았다.
