# java/syntax/62 — Gradle 빌드와 의존성 해소: 작업 그래프·`UP-TO-DATE`·의존성 구성·버전의 충돌 — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. ★ 이 빌드 파일로 `gradle report` 와 `gradle help` 를 돌리면 어떤 글자가 어떤 차례로 찍히는가 (예측)

```kotlin
// build.gradle.kts
println("A")
file("stamp.txt").writeText("stamped")

tasks.register("report") {
    println("B")
    doFirst { println("C") }
    doLast { println("D") }
}

tasks.register("archive") {
    println("E")
    doLast { println("F") }
}

println("G")
```

조건 — `settings.gradle.kts` 에는 `rootProject.name` 한 줄만 있다. `help` 는 Gradle 이 늘 갖고 있는 작업이고 이 빌드 파일의 어떤 작업에도 기대지 않는다.

- `gradle report` 는 A ~ G 가운데 무엇을 어떤 차례로 찍는가? `> Task :report` 줄은 그 글자들 사이 어디에 오는가?
- `gradle help` 는 A ~ G 가운데 무엇을 찍는가?
- `stamp.txt` 를 지우고 `gradle help` 를 돌리면 이 파일은 다시 생기는가? 그 까닭은 무엇인가?
- E 와 F 를 찍게 하려면 무엇을 불러야 하는가? 그때 B 는 찍히는가?

2. ★ 테스트가 실패하는 이 프로젝트에서 세 명령은 각각 어떤 작업을 돌리고 어떻게 끝나는가 (예측)

```kotlin
// build.gradle.kts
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
Java 플러그인이 놓는 작업과 그것이 기대는 작업 (User Manual 의 목록)
compileJava       —
processResources  —
classes           compileJava, processResources
jar               classes
compileTestJava   classes
testClasses       compileTestJava, processTestResources
test              testClasses
assemble          jar
check             test
build             check, assemble
```

조건 — `src/main/java` 에 `Cart.java` 하나가, `src/test/java` 에 `CartTest.java` 하나가 있다. `Cart.total()` 에 버그가 있어 `CartTest` 의 테스트 하나가 실패한다. 리소스 폴더는 없다. 명령마다 `build` 폴더를 지우고 돌린다(셋째만 둘째에 이어서 돌린다).

- `gradle jar` 는 어떤 작업을 돌리는가? 이 명령은 성공하는가?
- `gradle build` 는 어떻게 끝나는가? 끝난 뒤 `build/libs/` 에 jar 가 있는가?
- 이어서 `gradle build -x test` 를 돌리면 마지막 줄은 `BUILD SUCCESSFUL` 인가 `BUILD FAILED` 인가?
- 셋째 명령의 마지막 줄은 이 프로젝트에 관해 무엇을 확인해 준 것이고 무엇을 확인하지 않은 것인가?

3. 이 빌드 파일에서 세 명령을 차례로 돌리면 명령마다 어떤 작업이 어떤 차례로 도는가 (예측)

```kotlin
// build.gradle.kts
val lint = tasks.register("lint") { doLast { println("lint") } }
val fetchFonts = tasks.register("fetchFonts") { doLast { println("fetchFonts") } }
val notifyTeam = tasks.register("notifyTeam") { doLast { println("notifyTeam") } }

val render = tasks.register("render") {
    dependsOn(fetchFonts)
    mustRunAfter(lint)
    finalizedBy(notifyTeam)
    val source = layout.projectDirectory.file("docs/guide.md")
    val target = layout.buildDirectory.file("guide.html")
    inputs.file(source)
    outputs.file(target)
    doLast {
        target.get().asFile.writeText("<h1>" + source.asFile.readText().trim() + "</h1>")
        println("render")
    }
}

tasks.register<Zip>("zipDocs") {
    from(render)
    archiveFileName = "docs.zip"
    destinationDirectory = layout.buildDirectory.dir("dist")
}
```

```text
$ gradle render          (build 폴더가 없는 처음)
$ gradle render lint     (바꾼 것 없이 이어서)
$ gradle zipDocs         (바꾼 것 없이 이어서)
```

- 첫 명령에서 `lint` 는 도는가? 도는 작업을 차례대로 적어라.
- 둘째 명령에서 `lint` 와 `render` 가운데 무엇이 먼저 나오는가? 명령줄에 적은 차례와 같은가?
- 둘째와 셋째 명령에서 `render` · `fetchFonts` · `notifyTeam` 은 각각 다시 도는가, 건너뛰는가? 셋이 서로 다르다면 무엇이 그 차이를 만드는가?
- `zipDocs` 에는 `dependsOn` 이 없다. 셋째 명령에서 `render` 쪽 작업들이 그래프에 들어오는 까닭은 무엇인가?

4. ★ 다섯 가지로 고친 뒤 `gradle build` 를 돌리면 네 작업은 각각 다시 도는가 (예측)

```java
// src/main/java/shop/Cart.java
package shop;

import java.util.ArrayList;
import java.util.List;

public class Cart {
    private final List<Integer> prices = new ArrayList<>();

    public void add(int price) {
        prices.add(price);
    }

    public int total() {
        int sum = 0;
        for (int price : prices) sum += price;
        return sum;
    }
}
```

```java
// src/test/java/shop/CartTest.java
package shop;

import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class CartTest {
    @Test
    void sumsPrices() {
        Cart cart = new Cart();
        cart.add(1000);
        cart.add(2000);
        assertEquals(3000, cart.total());
    }
}
```

```text
한 번 gradle build 가 성공한 뒤, 아래를 차례로 하나씩 더해 가며 그때마다 gradle build 를 돌린다.
(가) 두 파일에 touch 를 한다 — 내용은 그대로, 수정 시각만 바뀐다
(나) Cart.java 의 「int sum = 0;」 줄 끝에 빈칸 셋을 붙인다
(다) total() 의 반복문을 「for (int i = 0; i < prices.size(); i++) sum += prices.get(i);」 로 바꾼다
(라) Cart 에 「public int count() { return prices.size(); }」 를 더한다
(마) CartTest 의 단언에 셋째 인자로 메시지 문자열을 더한다 — Cart.java 는 건드리지 않는다
```

조건 — Java 플러그인만 쓴 프로젝트다. 볼 작업은 `compileJava` · `jar` · `compileTestJava` · `test` 넷이다.

- (가) ~ (마)마다 네 작업이 「돌았다」인지 `UP-TO-DATE` 인지 표로 적어라.
- (가)에서 Gradle 이 다시 컴파일하지 않는 것은 무엇을 견줬기 때문인가?
- (나)와 (다)는 둘 다 `Cart.java` 를 고쳤고 공개된 모양은 그대로다. 두 경우에 `jar` 와 `test` 의 결과가 갈린다면 무엇이 갈랐는가?
- (다)와 (라)에서 `compileTestJava` 의 결과가 갈린다면 무엇이 갈랐는가?

5. ★ 이 프로젝트에서 `gradle test` 를 네 번 돌리면 그때마다 어떻게 끝나는가 (예측)

```kotlin
// build.gradle.kts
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
```

```java
// src/main/java/shop/Shipping.java
package shop;

public class Shipping {
    public static int fee(int orderTotal) {
        if (orderTotal > 50000) return 0;
        return 3000;
    }
}
```

```java
// src/test/java/shop/ShippingCheck.java
package shop;

import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class ShippingCheck {
    @Test
    void freeFromFiftyThousand() {
        assertEquals(0, Shipping.fee(50000));
    }

    @Test
    void chargesBelowFiftyThousand() {
        assertEquals(3000, Shipping.fee(49999));
    }
}
```

```text
첫째  위 그대로 gradle test
둘째  빌드 파일의 끝에 「tasks.test { useJUnitPlatform() }」 를 더하고 gradle test
셋째  Shipping 의 조건을 「orderTotal >= 50000」 으로 고치고 gradle test
넷째  아무것도 바꾸지 않고 gradle test
```

조건 — Gradle 9.9.4 다. 배송비의 규칙은 「5만 원 이상 무료」다.

- 첫째 실행은 성공인가 실패인가? 테스트는 몇 개가 돌았는가?
- 둘째 실행에서 테스트 클래스의 이름이 `Test` 로 끝나지 않는 것은 문제가 되는가? 콘솔에는 기대한 값과 실제 값이 찍히는가, 찍히지 않는다면 어디에 있는가?
- 셋째 실행의 콘솔에는 통과한 테스트 둘의 이름이 찍히는가?
- 넷째 실행의 `test` 줄에는 무엇이 붙는가? 이 실행에서 테스트는 몇 개가 돌았는가? 꼭 돌리고 싶으면 무엇을 주는가?

6. 이 선언에서 네 클래스패스에 올라오는 것은 무엇이고, `Main` 을 두 가지로 바꾸면 각각 어디서 실패하는가 (예측)

```kotlin
// build.gradle.kts
plugins {
    application
}

repositories {
    maven { url = uri("../repo") }
    mavenCentral()
}

application {
    mainClass = "app.Main"
}

dependencies {
    implementation("demo:lib-a:1.0")
    compileOnly("demo:rates:1.0")
    runtimeOnly("demo:lib-b:1.0")
    testImplementation("org.junit.jupiter:junit-jupiter:6.1.3")
}
```

```text
저장소의 모듈
demo:lib-a:1.0    demo:money:1.0 에 기댄다     클래스 liba.LibA
demo:lib-b:1.0    demo:money:2.0 에 기댄다     클래스 libb.LibB
demo:rates:1.0    기대는 것 없음               클래스 rates.Rates
demo:money        1.0 · 2.0 · 2.1 이 있다
```

```java
// src/main/java/app/Main.java
package app;

public class Main {
    public static void main(String[] args) {
        System.out.println("price = " + liba.LibA.price());
    }
}
```

```java
// (ㄱ) main 의 마지막에 이 줄을 더한다
System.out.println(rates.Rates.version());

// (ㄴ) 또는 이 줄을 더한다
System.out.println("sum = " + libb.LibB.sum());
```

- `compileClasspath` · `runtimeClasspath` · `testCompileClasspath` · `testRuntimeClasspath` 마다 `lib-a` · `lib-b` · `rates` · JUnit 가운데 무엇이 올라오는가?
- `compileClasspath` 와 `runtimeClasspath` 에서 `money` 는 각각 어느 버전인가? 두 답이 다르다면 까닭은 무엇인가?
- (ㄱ)으로 바꾸고 `gradle run` 을 돌리면 컴파일에서 실패하는가 실행에서 실패하는가? 어떤 오류인가?
- (ㄴ)으로 바꾸고 `gradle run` 을 돌리면 어느 쪽에서 실패하는가? 어떤 오류인가?

7. ★ `web` 은 `Money` 를 한 번도 `import` 하지 않았다. 이 빌드는 어디서 실패하고 어떻게 고치는가 (예측)

```kotlin
// settings.gradle.kts
rootProject.name = "shop"
include("core", "web")
```

```kotlin
// core/build.gradle.kts
plugins {
    `java-library`
}

repositories {
    maven { url = uri("../../repo") }
}

dependencies {
    implementation("demo:money:2.0")
    implementation("demo:rates:1.0")
}
```

```java
// core/src/main/java/core/Order.java
package core;

import money.Money;
import rates.Rates;

public class Order {
    public Money total() {
        return Money.of(1000).plus(Money.of(2000));
    }

    public String rateSource() {
        return Rates.version();
    }
}
```

```kotlin
// web/build.gradle.kts
plugins {
    application
}

repositories {
    maven { url = uri("../../repo") }
}

application {
    mainClass = "web.Main"
}

dependencies {
    implementation(project(":core"))
}
```

```java
// web/src/main/java/web/Main.java
package web;

import core.Order;

public class Main {
    public static void main(String[] args) {
        Order order = new Order();
        System.out.println(order.rateSource());
        System.out.println(order.total().amount());
    }
}
```

- `gradle :web:dependencies` 로 본 `web` 의 `compileClasspath` 와 `runtimeClasspath` 에는 각각 무엇이 있는가?
- `gradle :core:compileJava` 는 성공하는가? `gradle :web:run` 은 어느 작업에서 실패하는가?
- `Main` 의 두 `println` 줄 가운데 어느 줄이 오류를 내는가? 다른 줄은 왜 괜찮은가?
- `core` 의 빌드 파일에서 무엇을 어떻게 바꾸면 되는가? `money` 와 `rates` 를 둘 다 바꿔야 하는가?

8. ★ `money:1.0` 이라고 적었는데 실행에 올라온 `money` 는 어느 버전인가 — 세 가지 선언을 견줘라 (예측)

```kotlin
// build.gradle.kts 의 dependencies — 선언 1
dependencies {
    implementation("demo:money:1.0")
    implementation("demo:lib-b:1.0")
}
```

```kotlin
// 선언 2
dependencies {
    implementation("demo:money") {
        version { strictly("1.0") }
    }
    implementation("demo:lib-b:1.0")
}
```

```kotlin
// 선언 3
dependencies {
    implementation("demo:money:1.0")
    implementation("demo:lib-b:1.0")
    constraints {
        implementation("demo:money:2.1")
    }
}
```

```java
// src/main/java/app/Main.java
package app;

import money.Money;

public class Main {
    public static void main(String[] args) {
        System.out.println(Money.version());
        System.out.println(libb.LibB.sum());
    }
}
```

조건 — 저장소에 `demo:money` 1.0 · 2.0 · 2.1 이 있고 `Money.version()` 은 자기 버전을 글로 돌려준다. `demo:lib-b:1.0` 은 `demo:money:2.0` 에 기대고, `LibB.sum()` 은 `money` 2.0 에서 생긴 메서드 `Money.plus` 를 불러 3000 을 돌려준다.

- 선언마다 `gradle run` 의 첫 줄에 찍히는 버전은 무엇인가?
- 선언 1에서 `gradle dependencies --configuration runtimeClasspath` 의 `money` 줄들은 어떻게 찍히는가? 「내가 직접 적은 버전이 이긴다」는 짐작은 맞는가?
- 선언 2는 컴파일되는가? 실행하면 둘째 줄에서 무슨 일이 일어나는가?
- 선언 3의 `constraints` 를 그대로 두고 `lib-b` 줄과 `money:1.0` 줄을 지우면 `money` 는 클래스패스에 올라오는가?
- 올라온 버전이 왜 그 버전인지를 알려 주는 명령은 무엇인가?

9. 움직이는 버전 `1.+` 와 잠금 파일 — 다섯 실행은 각각 어느 버전을 올리는가 (예측)

```kotlin
// build.gradle.kts 의 일부
dependencies {
    implementation("demo:rates:1.+")
}

dependencyLocking {
    lockAllConfigurations()
}
```

```text
(1) 저장소에 rates 1.0 뿐이다. gradle dependencies --write-locks 를 돌린 뒤 gradle run
(2) 저장소에 rates 1.1 이 올라온다. 빌드 파일과 잠금 파일은 그대로 두고 gradle run --refresh-dependencies
(3) 잠금 파일을 지우고 dependencyLocking 블록도 지운 뒤 gradle run --refresh-dependencies
(4) 블록과 (1)의 잠금 파일을 되돌리고, 선언을 「demo:rates:1.1」 로 바꿔 gradle run
(5) 선언을 「demo:rates:1.+」 로 되돌리고 gradle dependencies --update-locks demo:rates 를 돌린 뒤 gradle run
```

조건 — `Main` 은 `rates.Rates.version()` 을 찍는다. 이 메서드는 `rates 1.0` 이나 `rates 1.1` 처럼 자기 버전을 돌려준다.

- (1) ~ (5)마다 찍히는 버전은 무엇인가? 실패하는 실행이 있다면 어느 것인가?
- (1)이 만든 `gradle.lockfile` 에는 `rates` 가 어떤 꼴로 적히는가 — `1.+` 인가 정확한 버전인가?
- (2)에서 `gradle dependencies` 의 나무에는 내가 적은 `rates:1.+` 줄 말고 어떤 줄이 하나 더 보이는가?
- (4)가 그렇게 끝나는 까닭을 잠금이 해소에 끼어드는 방식으로 설명하라.
- 이 파일은 저장소에 커밋하는가, 무시 목록에 넣는가?

10. ★ 배포 파이프라인은 초록불이었는데 서버에서 `NoSuchMethodError` 가 났다 — 이 빌드의 어디가 그것을 가렸는가 (연결)

```kotlin
// build.gradle.kts
plugins {
    application
}

repositories {
    maven { url = uri("../repo") }
    mavenCentral()
}

application {
    mainClass = "app.Main"
}

delete(layout.buildDirectory.dir("reports"))
println("옛 보고서를 지웠다")

dependencies {
    implementation("demo:money") {
        version { strictly("1.0") }
    }
    implementation("demo:lib-b:1.0")
    testImplementation("org.junit.jupiter:junit-jupiter:6.1.3")
    testRuntimeOnly("org.junit.platform:junit-platform-launcher:6.1.3")
}

tasks.test {
    useJUnitPlatform()
}
```

```java
// src/main/java/app/Main.java
package app;

public class Main {
    static int orderTotal() {
        return libb.LibB.sum();
    }

    public static void main(String[] args) {
        System.out.println("total = " + orderTotal());
    }
}
```

```java
// src/test/java/app/MainTest.java
package app;

import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    void totalIsSumOfItems() {
        assertEquals(3000, Main.orderTotal());
    }
}
```

조건 — `demo:lib-b:1.0` 은 `demo:money:2.0` 에 기대고, `LibB.sum()` 은 `money` 2.0 에서 생긴 `Money.plus` 를 부른다. 파이프라인은 「빨리 끝내려고」 `gradle build -x test` 를 돌리고 마지막 줄이 `BUILD SUCCESSFUL` 이면 jar 를 배포한다. 서버에서 난 오류는 `java.lang.NoSuchMethodError: 'money.Money money.Money.plus(money.Money)'` 다.

- `gradle build -x test` 는 왜 성공했는가? 이 명령이 돌린 작업 가운데 `LibB.sum()` 을 실제로 부르는 것이 있는가?
- `-x test` 를 빼고 `gradle build` 를 돌리면 어떻게 끝나는가? 콘솔의 실패 줄에서 볼 수 있는 것과 볼 수 없는 것은 무엇인가?
- 실패의 까닭을 찾으려고 `gradle dependencyInsight --dependency money --configuration runtimeClasspath` 를 돌렸다. 이 명령은 무엇을 알려 주는가? 그런데 이 명령을 돌린 뒤 방금 만들어진 테스트 보고서(`build/reports/`)는 어떻게 되는가, 왜 그런가?
- 이 빌드 파일에서 고칠 곳 둘과 파이프라인에서 고칠 곳 하나를 적어라.

## 실행 환경

**환경** — Gradle 9.9.4(Kotlin DSL) · Temurin JDK 21.0.5 · JUnit 6.1.3 · `gradle --console=plain`.

`demo:` 로 시작하는 모듈은 실험용으로 폴더에 만든 Maven 꼴 저장소의 것이다. 질문마다 그 모듈이 무엇에 기대는지를 적어 두었다.
예측 문항은 **빌드 파일과 소스만 보고 도는 작업과 올라오는 버전을 적은 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 줄은 무엇을 확인해 주고 무엇을 확인해 주지 않나」** 를 먼저 적는다.
오류 문구의 글자 하나하나를 외우는 것은 묻지 않는다 — 어느 작업에서, 어떤 종류의 실패가 나는지를 묻는다.
선행 — [61번](../61-junit-jupiter-tests-and-assertions/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
