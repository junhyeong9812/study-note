# kotlin/syntax/60 — Gradle Kotlin DSL 과 컴파일러 플러그인: 접근자·all-open·KSP — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. ★ 오타가 둘 든 같은 빌드 파일을 Kotlin DSL 과 Groovy DSL 로 돌리면 (예측)

```kotlin
// (가) build.gradle.kts
plugins {
    java
}
println("구성을 시작한다")

dependencies {
    testImplementaton("org.example:check:1.0")
}
tasks.named<Test>("test") {
    maxHeapSiz = "512m"
}
```

```groovy
// (나) build.gradle
plugins {
    id 'java'
}
println "구성을 시작한다"

dependencies {
    testImplementaton 'org.example:check:1.0'
}
tasks.named('test') {
    maxHeapSiz = '512m'
}
```

조건 — 바른 이름은 `testImplementation` 과 `maxHeapSize` 다. 두 파일을 각각 다른 폴더에 두고 `gradle help` 를 돌린다.

- (가)에서 알려지는 오류는 몇 개인가? `구성을 시작한다` 는 찍히는가?
- (나)에서 알려지는 오류는 몇 개인가? `구성을 시작한다` 는 찍히는가?
- (나)에서 `testImplementaton` 만 고치고 `gradle help` 를 다시 돌리면 성공하는가? 이어서 `gradle test` 를 돌리면 어떻게 되는가?
- 두 DSL 의 이 차이는 「이름을 언제 찾는가」의 어떤 차이에서 오는가?

2. ★ 네 빌드 파일 가운데 `gradle help` 가 성공하는 것은 어느 것이고, 실패하는 것은 어느 이름에서 막히나 (예측)

```kotlin
// (가) build.gradle.kts
dependencies {
    testImplementation("org.example:check:1.0")
}
```

```kotlin
// (나) build.gradle.kts
plugins {
    java
}

dependencies {
    testImplementation("org.example:check:1.0")
}
```

```kotlin
// (다) build.gradle.kts
val pluginName = "java"

plugins {
    id(pluginName)
}

dependencies {
    testImplementation("org.example:check:1.0")
}
```

```kotlin
// (라) build.gradle.kts
plugins {
    java
}
configurations.create("generator")

dependencies {
    testImplementation("org.example:check:1.0")
    generator("org.example:gen:1.0")
}
```

- 네 파일은 각각 성공하는가? 실패한다면 오류가 가리키는 이름은 무엇인가?
- `testImplementation` 은 Kotlin 의 낱말인가, Gradle 이 늘 주는 함수인가, 다른 무엇인가?
- (다)에서 알려지는 오류는 하나인가 둘인가? 그 수는 빌드 파일이 컴파일되는 차례에 대해 무엇을 말해 주는가?
- (라)의 `generator` 는 실행하면 분명히 만들어지는 구성이다. 그런데도 막히는 까닭은 무엇인가?

3. 플러그인을 `apply(plugin = …)` 으로 적용한 두 빌드 파일은 어디서 어떻게 실패하나 (경계)

```kotlin
// (가) build.gradle.kts
apply(plugin = "java")

dependencies {
    "testImplementation"("org.example:check:1.0")
}
configure<JavaPluginExtension> {
    toolchain.languageVersion = JavaLanguageVersion.of(21)
}
tasks.named("test") {
    useJUnitPlatform()
}
```

```kotlin
// (나) build.gradle.kts
apply(plugin = "java")

dependencies {
    "testImplementation"("org.example:check:1.0")
    "testImplementaton"("org.example:check2:1.0")
}
tasks.named<Test>("test") {
    useJUnitPlatform()
}
```

조건 — 두 파일을 각각 `gradle help` 로 돌린다. `useJUnitPlatform` 은 `Test` 타입의 함수다.

- (가)는 어느 줄에서 막히는가? 스크립트의 컴파일에서인가, 컴파일된 뒤 실행에서인가? 고치려면 그 줄을 어떻게 적는가?
- (가)에서 `"testImplementation"(…)` 과 `configure<JavaPluginExtension> { … }` 은 왜 이런 꼴로 적었는가? `plugins { java }` 로 적용했다면 어떻게 적을 수 있었는가?
- (나)는 어느 줄에서 막히는가? 스크립트의 컴파일에서인가, 실행에서인가?
- (가)와 (나)의 실패가 드러나는 때가 다르다. 문자열로 이름을 적는 꼴은 무엇을 잃는가?

4. 이 두 빌드 파일에서 `=` 는 무엇을 하고, 작업의 구성 블록은 언제 도나 (예측)

```kotlin
// (가) build.gradle.kts
plugins {
    java
}

java {
    toolchain {
        languageVersion = 21
    }
}
```

```kotlin
// (나) build.gradle.kts
plugins {
    java
}

java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(21)
    }
}

val report = tasks.register("report") {
    println("report 를 구성한다")
    doLast { println("report 를 실행한다: 자바 " + java.toolchain.languageVersion.get()) }
}
val summary by tasks.registering {
    dependsOn(report)
}
```

조건 — `languageVersion` 은 `val` 이고 타입은 `Property<JavaLanguageVersion>` 이다. (가)는 `gradle help` 로, (나)는 `gradle help` 와 `gradle summary` 로 돌린다.

- (가)는 컴파일되는가? 오류가 난다면 그 글은 「`val` 에 대입할 수 없다」인가, 다른 무엇인가?
- `val` 인 프로퍼티에 `=` 를 쓸 수 있게 해 주는 것은 Kotlin 언어인가, 다른 무엇인가?
- (나)의 `gradle help` 에서 `report 를 구성한다` 는 찍히는가? `gradle summary` 에서는 무엇이 어떤 차례로 찍히는가?
- (나)의 `val summary by tasks.registering { … }` 줄에는 이 판의 Gradle 이 무엇을 알리는가? 같은 뜻을 지금 권하는 꼴로 적으면 무엇인가?

5. ★ 같은 소스를 세 가지로 컴파일하면 클래스 파일의 판 번호는 각각 무엇이고, 실패하는 것은 어느 것인가 (예측)

```kotlin
// Greeter.kt
class Greeter(val name: String) {
    fun greet(): String = "Hello, " + name
}
```

```text
(가) kotlinc Greeter.kt
```

```kotlin
// (나) build.gradle.kts — gradle compileKotlin
plugins {
    kotlin("jvm") version "2.4.20"
}

repositories {
    mavenCentral()
}
```

```kotlin
// (다) build.gradle.kts — gradle compileKotlin
import org.jetbrains.kotlin.gradle.dsl.JvmTarget

plugins {
    kotlin("jvm") version "2.4.20"
}

repositories {
    mavenCentral()
}

kotlin {
    compilerOptions {
        jvmTarget = JvmTarget.JVM_17
    }
}
```

조건 — kotlinc 는 2.4.20 이고, Gradle 은 JDK 21 위에서 돈다. 클래스 파일의 `major version` 은 Java 8 이 52, 17 이 61, 21 이 65 다.

- (가)와 (나)의 `major version` 은 각각 무엇인가? 소스가 같은데 다른 까닭은 무엇인가?
- (다)는 성공하는가? 실패한다면 어느 두 작업의 무엇이 어긋났다고 하는가?
- 17 용 클래스 파일을 얻으려면 `kotlin { }` 블록에 무엇을 적는가? 그 한 줄이 함께 정하는 것은 무엇인가?
- (나)의 `version "2.4.20"` 은 무엇의 판인가? 빌드 파일 자신을 컴파일하는 Kotlin 의 판과 같은 것인가?

6. ★ 같은 파일을 다섯 가지로 컴파일하면 어느 실행에서 클래스가 열리나 (예측)

```kotlin
// Pay.kt
package shop

annotation class Proxied

@Proxied
class PayService {
    fun pay(): String = "paid"
}
```

```text
(가) kotlinc Pay.kt
(나) kotlinc -Xplugin=allopen-compiler-plugin.jar Pay.kt
(다) kotlinc -P plugin:org.jetbrains.kotlin.allopen:annotation=shop.Proxied Pay.kt
(라) kotlinc -Xplugin=allopen-compiler-plugin.jar -P plugin:org.jetbrains.kotlin.allopen:annotation=shop.Proxied Pay.kt
(마) kotlinc -Xplugin=allopen-compiler-plugin.jar -P plugin:org.jetbrains.kotlin.allopen:annotation=Proxied Pay.kt
```

- 다섯 실행 가운데 오류나 경고가 나오는 것이 있는가?
- `javap -p` 로 볼 때 `PayService` 가 `final` 이 아닌 것은 어느 실행인가?
- `-Xplugin` 과 `-P` 는 각각 컴파일러에게 무엇을 주는가?
- 빌드 파일에 `kotlin("plugin.allopen")` 과 `allOpen { annotation("shop.Proxied") }` 를 적으면 위의 어느 실행과 같은 일이 일어나는가? 빌드 파일의 그 두 줄과 클래스 파일을 실제로 바꾸는 것은 어떤 사이인가?

7. ★ Spring 프리셋으로 컴파일하면 어느 클래스와 함수가 `final` 로 남나 (예측)

```kotlin
// Annotations.kt
package org.springframework.stereotype

annotation class Component

@Component
annotation class Repository
```

```kotlin
// Transactional.kt
package org.springframework.transaction.annotation

annotation class Transactional
```

```kotlin
// Library.kt
package library

import org.springframework.stereotype.Component
import org.springframework.stereotype.Repository
import org.springframework.transaction.annotation.Transactional

@Repository
class BookRepository {
    fun find(): String = "book"
    final fun count(): Int = 1
}

@Transactional
class LoanService {
    fun lend(): String = "lent"
}

class ReturnService {
    @Transactional
    fun giveBack(): String = "returned"
}

class ArchiveRepository : BookRepository() {
    fun archive(): String = "archived"
}

@Component
data class Shelf(val label: String)
```

```text
kotlinc -Xplugin=allopen-compiler-plugin.jar -P plugin:org.jetbrains.kotlin.allopen:preset=spring *.kt
```

조건 — Spring 은 클래스패스에 없다. 위의 두 애너테이션 파일은 이름만 같게 직접 선언한 것이다. `spring` 프리셋에는 `org.springframework.stereotype.Component` 와 `org.springframework.transaction.annotation.Transactional` 이 들어 있다.

- 이 명령은 컴파일되는가? 플러그인 없이 `kotlinc *.kt` 로 컴파일하면 어떻게 되는가?
- 다섯 클래스 `BookRepository` · `LoanService` · `ReturnService` · `ArchiveRepository` · `Shelf` 가운데 `final` 로 남는 것은 어느 것인가?
- 함수 `find` · `count` · `lend` · `giveBack` · `archive` 가운데 `final` 로 남는 것은 어느 것인가?
- `ReturnService` 에 프레임워크가 하위 클래스를 만들어 `giveBack` 을 가로채려 한다면, 이 결과는 무엇을 뜻하는가? 컴파일러는 그것을 알려 주는가?

8. ★ KSP 를 쓰는 이 모듈에서 `summary()` 는 어디에 있고, `ksp(…)` 줄을 지우면 무엇이 실패하나 (예측)

```kotlin
// app/build.gradle.kts
plugins {
    kotlin("jvm")
    id("com.google.devtools.ksp")
    application
}

dependencies {
    implementation(project(":annotations"))
    ksp(project(":processor"))
}

application {
    mainClass = "shop.MainKt"
}
```

```kotlin
// app/src/main/kotlin/shop/Order.kt
package shop

@Summary
class Order(val id: Long, val memo: String?)
```

```kotlin
// app/src/main/kotlin/shop/Main.kt
package shop

fun main() {
    println(Order(7, null).summary())
    println(orderFields)
}
```

조건 — `:processor` 는 KSP 처리기다. `@Summary` 가 붙은 클래스마다 같은 패키지에 `<클래스 이름>Summary.kt` 를 만들고, 그 안에 확장 함수 `summary()`(`클래스이름(프로퍼티=값, …)` 꼴의 문자열을 돌려준다)와 `<클래스 이름의 첫 글자를 소문자로>Fields`(「이름: 타입」의 목록)를 넣는다. `app` 의 소스는 위의 두 파일이 전부다.

- `gradle :app:run` 에서 `kspKotlin` 과 `compileKotlin` 은 어느 쪽이 먼저 도는가? 그 차례여야 하는 까닭은 무엇인가?
- 만들어진 파일은 어느 폴더에 있는가? 프로그램이 찍는 두 줄은 무엇인가?
- `javap -p shop.Order` 에 `summary` 가 있는가? 없다면 어느 클래스의 어떤 메서드인가?
- `ksp(project(":processor"))` 줄만 지우고 돌리면 어느 작업이 어떤 오류로 실패하는가?
- 처리기가 `Order` 클래스 안에 `summary()` 를 멤버로 넣어 주게 만들 수 있는가?

9. 처리기의 `process` 는 몇 번 불리고, 소스를 바꿀 때마다 무엇이 다시 처리되나 (예측)

```kotlin
// 처리기의 process — 파일을 만드는 부분은 줄였다
private var round = 0

override fun process(resolver: Resolver): List<KSAnnotated> {
    round++
    val classes = resolver.getSymbolsWithAnnotation("shop.Summary")
        .filterIsInstance<KSClassDeclaration>()
        .toList()
    val newFiles = resolver.getNewFiles().map { it.fileName }.toList()
    logger.warn("round $round: newFiles=$newFiles found=${classes.map { it.simpleName.asString() }}")

    for (declaration in classes) {
        // <클래스 이름>Summary.kt 를 만든다 — Dependencies(aggregating = false, 그 클래스의 파일)
    }
    return emptyList()
}
```

```kotlin
// app 의 소스 셋
// Order.kt
@Summary
class Order(val id: Long, val memo: String?)

// Coupon.kt
@Summary
class Coupon(val code: String, val rate: Int)

// Main.kt
fun main() {
    println(Order(7, null).summary())
    println(orderFields)
    println(Coupon("NEW10", 10).summary())
}
```

```text
(가) 처음으로 gradle :app:run
(나) 아무것도 바꾸지 않고 다시
(다) Main.kt 의 println(orderFields) 를 println(orderFields.size) 로 고치고 다시
(라) Order.kt 에 프로퍼티 val paid: Boolean = false 를 더하고 다시
```

```kotlin
// (마) process 의 return 앞에 이 줄을 더하고 처음부터 다시
codeGenerator.createNewFile(Dependencies(aggregating = true), "shop", "SummaryIndex").use {
    it.write("package shop\n\nval summaryCount: Int = ${classes.size}\n".toByteArray())
}
```

- (가)에서 `round …` 줄은 몇 번 찍히는가? 줄마다 `found` 에는 무엇이 들어 있는가? 라운드는 무엇을 보고 끝나는가?
- (나) · (다) · (라)에서 `kspKotlin` 은 각각 도는가? 돈다면 `found` 에 무엇이 들어 있는가?
- (라)에서 `Coupon` 이 다시 처리되지 않아도 되는 까닭은 처리기가 무엇을 알려 줬기 때문인가?
- (마)는 성공하는가? 실패한다면 몇째 라운드에서 무슨 까닭으로인가?

10. ★ all-open 과 KSP 를 함께 쓰는 이 모듈에서, 소스만 읽어서는 알 수 없는 것은 무엇인가 (연결)

```kotlin
// app/build.gradle.kts
plugins {
    kotlin("jvm")
    kotlin("plugin.allopen")
    id("com.google.devtools.ksp")
    application
}

dependencies {
    implementation(project(":annotations"))
    ksp(project(":processor"))
}

allOpen {
    annotation("shop.Proxied")
}

application {
    mainClass = "shop.MainKt"
}
```

```kotlin
// app/src/main/kotlin/shop/Order.kt
package shop

@Summary
@Proxied
class Order(val id: Long, val memo: String?)

class GiftOrder(id: Long, val wrap: String) : Order(id, "gift")
```

```kotlin
// app/src/main/kotlin/shop/Main.kt
package shop

fun main() {
    println(Order(7, null).summary())
    println(GiftOrder(8, "red").summary())
}
```

조건 — `:annotations` 에는 `annotation class Summary` 와 `annotation class Proxied` 가 있다. `:processor` 는 `@Summary` 가 붙은 클래스마다 `<클래스 이름>Summary.kt` 에 확장 함수 `summary()`(클래스 이름과 그 클래스의 프로퍼티를 `이름(프로퍼티=값, …)` 꼴로 찍는다)를 만드는 KSP 처리기다.

- `Order.kt` 에는 `open` 이 없는데 `GiftOrder` 가 `Order` 를 상속한다. 이 빌드는 성공하는가? 그 까닭은 어느 파일의 어느 줄에 있는가?
- 컴파일된 `Order` · `GiftOrder` 는 각각 `final` 인가? `summary` 는 두 클래스 가운데 어느 쪽의 메서드인가?
- 프로그램이 찍는 두 줄은 무엇인가? 둘째 줄에 `wrap` 이 나오는가?
- `allOpen` 블록의 이름을 `annotation("Proxied")` 로 바꾸면 어느 작업이 어떤 오류로 실패하는가? `GiftOrder` 가 없었다면 그 실수는 언제 드러났겠는가?
- all-open 과 KSP 가 컴파일 결과에 끼어드는 방식은 어떻게 다른가? 각각 끼어든 흔적을 어디서 확인하는가?
