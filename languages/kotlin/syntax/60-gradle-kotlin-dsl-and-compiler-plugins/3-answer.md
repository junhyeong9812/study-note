# kotlin/syntax/60 — Gradle Kotlin DSL 과 컴파일러 플러그인: 접근자·all-open·KSP — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. (가)는 오류 둘을 한 번에 알리고 본문은 한 줄도 돌지 않는다 — (나)는 줄에 닿을 때마다 하나씩 알린다

**출력**

```text
===== (가) gradle help =====
e: build.gradle.kts:8:5: Unresolved reference 'testImplementaton'.
e: build.gradle.kts:11:5: Unresolved reference 'maxHeapSiz'.
(exit 1)
===== (나) gradle help =====
구성을 시작한다
> Could not find method testImplementaton() for arguments [org.example:check:1.0] on object of type …DefaultDependencyHandler.
(exit 1)
===== (나) — testImplementaton 만 고친 뒤 gradle help =====
구성을 시작한다
> Task :help
(exit 0)
===== (나) — 같은 파일 gradle test =====
구성을 시작한다
> Could not create task ':test'.
   > Could not set unknown property 'maxHeapSiz' for task ':test' of type org.gradle.api.tasks.testing.Test.
(exit 1)
```

**왜 그런가**

- ★ **(가)는 오류 둘이 함께 나오고 `구성을 시작한다` 는 찍히지 않는다.** `build.gradle.kts` 는 Gradle 이 컴파일하는 Kotlin 코드이고, 본문의 컴파일이 실패하면 본문의 어느 줄도 실행되지 않는다(`plugins { }` 블록만 그보다 먼저 따로 컴파일되고 실행된다).
- **(나)는 오류 하나가 나오고 `구성을 시작한다` 는 찍힌다.** Groovy DSL 은 위에서부터 실행하다가 없는 이름에 닿은 줄에서 멈춘다. 그 앞의 줄은 이미 돌았다.
- ★ **첫 오타만 고치면 `gradle help` 는 성공하고 `gradle test` 에서 둘째 오타가 드러난다.** `tasks.named('test') { … }` 의 블록은 `test` 작업이 구성될 때만 돈다. `help` 는 그 작업을 구성하지 않으므로 틀린 줄에 닿지 않는다.
- **차이는 이름을 찾는 때다.** Kotlin DSL 은 컴파일할 때 모든 이름이 있어야 하고, Groovy DSL 은 실행이 그 줄에 닿았을 때 이름으로 찾는다.

### 2. (나)만 성공한다 — `testImplementation` 은 `plugins { }` 가 적용한 플러그인에서 만들어진 접근자다

**출력**

```text
(가) e: build.gradle.kts:3:5: Unresolved reference 'testImplementation'.   (exit 1)
(나) > Task :help                                                          (exit 0)
(다) e: build.gradle.kts:5:8: Unresolved reference 'pluginName'.           (exit 1)
(라) e: build.gradle.kts:9:5: Unresolved reference 'generator'.            (exit 1)
```

**왜 그런가**

- **(가)는 `testImplementation`, (다)는 `pluginName`, (라)는 `generator` 에서 막힌다.**
- ★ **`testImplementation` 은 Java 플러그인이 만든 의존성 구성의 이름이다.** Kotlin 의 낱말도 Gradle 이 늘 주는 함수도 아니다. Gradle 은 `plugins { }` 로 적용된 플러그인이 보탠 것마다 Kotlin 코드(타입 안전 접근자)를 만들어 스크립트에 보이게 한다. 플러그인이 없는 (가)에는 그 이름이 없다.
- ★ **(다)의 오류는 하나다.** `plugins { }` 블록은 본문보다 먼저 따로 컴파일되고 실행된다. 그 블록에서는 본문의 `val pluginName` 이 보이지 않고, 블록이 실패했으므로 본문의 컴파일까지 가지 않았다. 갔다면 플러그인이 적용되지 않은 `testImplementation` 도 함께 걸렸을 것이다.
- **(라)의 `generator` 는 접근자가 만들어진 뒤에 생긴다.** 접근자의 목록은 `plugins { }` 직후, 본문을 돌리기 전에 정해진다. 본문이 실행하면서 만든 구성은 본문을 컴파일할 때는 아직 없는 이름이다. 같은 파일의 `testImplementation` 은 통과했다.

### 3. (가)는 컴파일에서, (나)는 실행에서 막힌다 — 문자열 이름은 컴파일러가 봐주지 않는다

**출력**

```text
===== (가) gradle help =====
e: build.gradle.kts:11:5: Unresolved reference 'useJUnitPlatform'.
(exit 1)
===== (나) gradle help =====
Build file 'build.gradle.kts' line: 6
Configuration with name 'testImplementaton' not found.
(exit 1)
```

**왜 그런가**

- **(가)는 `useJUnitPlatform()` 줄에서 스크립트의 컴파일이 막힌다.** `tasks.named("test") { … }` 는 타입을 적지 않아 블록의 리시버가 `Task` 이고, `useJUnitPlatform` 은 `Test` 의 함수다. `tasks.named<Test>("test") { … }` 로 적으면 컴파일된다((나)가 그 꼴이다).
- ★ **`apply(plugin = "java")` 로 적용한 플러그인에는 접근자가 없다.** 본문은 그 줄이 돌기 전에 컴파일되므로 플러그인이 무엇을 보탤지 컴파일러가 모른다. 그래서 구성은 문자열 이름으로(`"testImplementation"(…)`), 확장은 타입으로(`configure<JavaPluginExtension> { … }`) 적었다. `plugins { java }` 였다면 `testImplementation(…)` · `java { … }` · `tasks.test { … }` 로 적을 수 있다.
- **(나)는 컴파일되고 실행에서 막힌다.** `"testImplementaton"` 은 컴파일러에게 그냥 문자열이다. 구성 단계에서 그 이름의 구성을 찾다가 `Configuration with name 'testImplementaton' not found.` 로 실패한다.
- ★ **문자열로 적는 꼴은 「오타가 컴파일에서 걸린다」를 잃는다.** Kotlin DSL 이어도 이름이 문자열인 자리에서는 Groovy DSL 처럼 실행해 봐야 안다.

### 4. (가)의 오류는 `assign` 을 말한다 — `=` 는 Gradle 이 건 컴파일러 플러그인이 함수 호출로 바꾼 것이다

**출력**

```text
===== (가) gradle help =====
e: build.gradle.kts:8:9: None of the following candidates is applicable:
fun <T : Any> Property<T>.assign(value: T?): Unit:
  Argument type mismatch: actual type is 'Int', but 'JavaLanguageVersion?' was expected.
e: build.gradle.kts:8:25: No applicable 'assign' function found for '=' overload.
(exit 1)
===== (나) gradle help =====
w: build.gradle.kts:16:22: 'fun <T : Any, C : NamedDomainObjectContainer<T>> C.registering(action: T.() -> Unit): …' is deprecated. Use 'val element = register(name) { }' instead. See the Gradle 9.6 upgrading guide.
> Task :help
(exit 0)
===== (나) gradle summary =====
report 를 구성한다
> Task :report
report 를 실행한다: 자바 21
> Task :summary
(exit 0)
```

**왜 그런가**

- **(가)는 컴파일되지 않는다.** 오류는 「`val` 에 대입할 수 없다」가 아니라 「`Int` 를 받는 `assign` 이 없다」다. `21` 은 `Int` 이고 이 프로퍼티가 받는 값은 `JavaLanguageVersion` 이다.
- ★ **`val` 인 `Property` 에 `=` 를 쓸 수 있는 것은 Kotlin 언어가 아니라 컴파일러 플러그인 덕이다.** Gradle 은 스크립트를 컴파일할 때 assignment 플러그인을 걸고, 그 플러그인이 `=` 를 `Property<T>.assign(…)` 의 호출로 바꾼다. 그래서 타입이 맞는 (나)의 `languageVersion = JavaLanguageVersion.of(21)` 은 `set(…)` 과 같은 뜻으로 통과한다.
- **`gradle help` 에서는 `report 를 구성한다` 가 찍히지 않는다.** `register` 한 작업의 구성 블록은 그 작업이 필요할 때만 돈다. `gradle summary` 에서는 `summary` 가 `report` 에 기대므로 `report` 가 구성되고(`report 를 구성한다`), 실행 단계에 `doLast` 가 돌고(`report 를 실행한다: 자바 21`), 그 뒤에 `summary` 가 돈다.
- **`by tasks.registering` 줄에는 폐기 예정 경고가 나온다.** Gradle 9 의 업그레이드 안내서가 Kotlin DSL 의 위임 프로퍼티를 Gradle 10 에서 없앤다고 적는다. 지금 권하는 꼴은 `val summary = tasks.register("summary") { dependsOn(report) }` 다(경고는 같은 자리에 세 줄 나오고 위에는 하나만 옮겼다).

### 5. (가) 52 · (나) 65 · (다)는 실패한다 — 판은 `jvmToolchain` 으로 맞춘다

**출력**

```text
===== (가) kotlinc Greeter.kt =====
  major version: 52
===== (나) gradle compileKotlin =====
> Task :compileKotlin
(exit 0)
  major version: 65
===== (다) gradle compileKotlin =====
> Task :compileKotlin FAILED
> ⛔ Inconsistent JVM Target Compatibility Between Java and Kotlin Tasks
  Inconsistent JVM-target compatibility detected for tasks 'compileJava' (21) and 'compileKotlin' (17).
(exit 1)
```

**왜 그런가**

- ★ **(가)는 52, (나)는 65 다.** `kotlinc` 를 손으로 부르면 기본 `-jvm-target` 이 1.8 이다. Gradle 에서는 Kotlin Gradle 플러그인이 컴파일러를 부르면서 옵션을 넘기는데, 이 실행에서는 아무것도 적지 않았는데도 `-jvm-target 21`(Gradle 이 도는 JDK 의 판)이 넘어갔다. 소스가 같아도 컴파일러에게 가는 옵션이 다르다.
- **(다)는 실패한다.** Kotlin 쪽 목표 판만 17 로 적었고 Java 쪽(`compileJava`)은 Gradle 의 JDK 를 따라 21 이다. 플러그인은 두 작업의 목표 판이 다르면 알리고, Gradle 8.0 이상에서는 기본으로 빌드를 실패시킨다.
- ★ **`kotlin { jvmToolchain(17) }` 을 적는다.** 툴체인은 컴파일에 쓸 JDK(`-jdk-home`)와 Kotlin 의 목표 판을 함께 정하고 Java 컴파일 · 테스트 작업의 툴체인도 같이 맞춘다. 그렇게 돌리면 `major version: 61` 이 나온다.
- **`version "2.4.20"` 은 Kotlin Gradle 플러그인의 판이고, 따로 정하지 않으면 곧 소스를 컴파일하는 Kotlin 의 판이다.** 빌드 파일 자신은 Gradle 에 들어 있는 Kotlin 이 컴파일하고(Gradle 9.9.4 는 2.4.21), 이 숫자와 따로다.

### 6. 다섯 번 모두 조용히 성공하고, 열리는 것은 (라)뿐이다 — jar 와 옵션과 이름이 다 맞아야 한다

**출력**

```text
(가) (exit 0)   public final class shop.PayService    public final java.lang.String pay();
(나) (exit 0)   public final class shop.PayService    public final java.lang.String pay();
(다) (exit 0)   public final class shop.PayService    public final java.lang.String pay();
(라) (exit 0)   public class shop.PayService          public java.lang.String pay();
(마) (exit 0)   public final class shop.PayService    public final java.lang.String pay();
```

**왜 그런가**

- ★ **오류도 경고도 없다.** 플러그인이 없어도, 플러그인은 있는데 옵션이 없어도, 옵션만 있고 플러그인이 없어도, 옵션의 이름이 틀려도 컴파일은 종료 코드 0 으로 끝난다.
- **`final` 이 빠진 것은 (라)뿐이다.** (마)는 애너테이션의 이름에서 패키지를 뺐다. 플러그인은 `shop.Proxied` 라는 전체 이름으로 견주므로 `Proxied` 는 어느 클래스에도 맞지 않는다.
- **`-Xplugin` 은 컴파일러에 끼울 jar 를, `-P plugin:<플러그인 id>:<옵션>=<값>` 은 그 플러그인에게 줄 옵션을 넘긴다.** 둘 가운데 하나만으로는 아무 일도 일어나지 않는다.
- ★ **빌드 파일의 두 줄은 (라)와 같은 일을 한다.** Gradle 플러그인 `kotlin("plugin.allopen")` 은 컴파일러 플러그인의 jar 를 받아 오고, `allOpen { … }` 에 적은 것을 `-P` 옵션으로 바꿔 `compileKotlin` 이 컴파일러를 부를 때 덧붙인다. 클래스 파일을 바꾸는 것은 컴파일러 안에서 도는 jar 이고, 빌드 파일의 줄은 그것을 넘기는 껍데기다.

### 7. `ReturnService` 와 `giveBack` · `count` 가 `final` 로 남는다 — 표시를 메서드에만 붙이면 열리지 않는다

**출력**

```text
===== kotlinc -Xplugin=… -P …preset=spring *.kt =====
(exit 0)
public class library.BookRepository
  public java.lang.String find();
  public final int count();
public class library.LoanService
  public java.lang.String lend();
public final class library.ReturnService
  public final java.lang.String giveBack();
public class library.ArchiveRepository extends library.BookRepository
  public java.lang.String archive();
public class library.Shelf
  public java.lang.String getLabel();
  public final library.Shelf copy(java.lang.String);
===== kotlinc *.kt (플러그인 없이) =====
Library.kt:24:27: error: this type is final, so it cannot be extended.
(exit 1)
```

**왜 그런가**

- **플러그인과 함께면 컴파일되고, 없이는 `ArchiveRepository : BookRepository()` 에서 막힌다.** 이 소스는 플러그인이 `BookRepository` 를 열어 준다는 데 기대고 있다.
- ★ **`final` 로 남는 클래스는 `ReturnService` 하나다.** `BookRepository` 는 `@Repository` 가 `@Component` 를 붙인 메타 애너테이션이라 열리고, `LoanService` 는 클래스에 `@Transactional` 이 있어 열리고, `ArchiveRepository` 는 자신에게 표시가 없지만 상위 클래스에 있어 열리고, `Shelf` 는 `data class` 인데도 `@Component` 로 열렸다. `ReturnService` 는 표시가 함수에만 있다 — 플러그인이 보는 것은 클래스(와 상위 클래스)의 애너테이션이다.
- **`final` 로 남는 함수는 `count` 와 `giveBack` 이다.** `count` 는 소스에 `final` 을 직접 적었고 플러그인은 적은 것을 바꾸지 않는다. `giveBack` 은 클래스가 열리지 않았으므로 멤버도 그대로다.
- ★ **`ReturnService` 는 상속할 수 없으므로 하위 클래스를 만들어 `giveBack` 을 가로채는 방식이 통하지 않는다.** 컴파일러는 아무것도 알리지 않는다 — 종료 코드 0 이다. `@Transactional` 이라고 적혀 있으니 될 것처럼 읽히지만 클래스 파일은 그렇게 말하지 않는다. 클래스에 표시를 붙이거나 `open` 을 적어야 하고, `javap` 로 확인할 수 있다.
- 이 실행에는 Spring 이 없다. 플러그인은 애너테이션의 이름만 보기 때문에 이름이 같은 빈 애너테이션으로도 같은 결과가 난다.

### 8. `summary()` 는 만들어진 파일 `OrderSummaryKt` 의 정적 메서드다 — KSP 는 `Order` 를 고치지 못한다

**출력**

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
public final class shop.Order {
  public shop.Order(long, java.lang.String);
  public final long getId();
  public final java.lang.String getMemo();
public final class shop.OrderSummaryKt {
  public static final java.util.List<java.lang.String> getOrderFields();
  public static final java.lang.String summary(shop.Order);
===== ksp 줄을 지운 뒤 gradle :app:run =====
> Task :app:kspKotlin
> Task :app:compileKotlin FAILED
e: Main.kt:5:28 Unresolved reference 'summary' on receiver of type 'Order'.
e: Main.kt:6:13 Unresolved reference 'orderFields'.
(exit 1)
```

**왜 그런가**

- ★ **`kspKotlin` 이 먼저다.** `Main.kt` 가 부르는 `summary()` 와 `orderFields` 는 손으로 쓴 소스에 없다. 처리기가 먼저 돌아 파일을 만들어야 컴파일러가 원래 소스와 그 파일을 함께 컴파일할 수 있다.
- **파일은 `app/build/generated/ksp/main/kotlin/shop/OrderSummary.kt` 에 있다.** 찍히는 줄은 `Order(id=7, memo=null)` 과 `[id: Long, memo: String?]` 다. 처리기가 Kotlin 의 타입을 그대로 읽으므로 `String?` 의 `?` 가 남는다.
- ★ **`Order` 의 클래스 파일에는 `summary` 가 없다.** 확장 함수는 그 파일의 클래스(`OrderSummaryKt`)에 `Order` 를 첫 인자로 받는 정적 메서드로 컴파일된다.
- **`ksp(…)` 줄을 지우면 `compileKotlin` 이 `Unresolved reference` 로 실패한다.** `kspKotlin` 은 돌릴 처리기가 없을 뿐 실패하지 않는다. 만들어지는 파일이 없으니 두 이름이 없는 이름이 된다.
- ★ **멤버로 넣어 줄 수는 없다.** KSP 의 처리기는 새 파일을 만들 수만 있고 있는 소스를 고치지 못한다. 그래서 만든 코드는 확장 함수나 새 클래스의 꼴이 된다. 있는 클래스 자체를 바꾸는 것은 all-open 같은 컴파일러 플러그인의 일이다.

### 9. (가)에서 두 번 불린다 — 새 파일이 없는 라운드에서 끝나고, 바뀐 파일만 다시 처리된다

**출력**

```text
(가) > Task :app:kspKotlin
     w: [ksp] round 1: newFiles=[Coupon.kt, Main.kt, Order.kt] found=[Coupon, Order]
     w: [ksp] round 2: newFiles=[CouponSummary.kt, OrderSummary.kt] found=[]
(나) > Task :app:kspKotlin UP-TO-DATE
(다) > Task :app:kspKotlin
     w: [ksp] round 1: newFiles=[Main.kt] found=[]
(라) > Task :app:kspKotlin
     w: [ksp] round 1: newFiles=[Order.kt] found=[Order]
     w: [ksp] round 2: newFiles=[OrderSummary.kt] found=[]
(마) > Task :app:kspKotlin FAILED
     w: [ksp] round 1: newFiles=[Coupon.kt, Main.kt, Order.kt] found=[Coupon, Order]
     w: [ksp] round 2: newFiles=[CouponSummary.kt, OrderSummary.kt, SummaryIndex.kt] found=[]
     e: [ksp] kotlin.io.FileAlreadyExistsException: …/build/generated/ksp/main/kotlin/shop/SummaryIndex.kt
```

**왜 그런가**

- ★ **(가)에서 두 번 찍힌다.** 첫 라운드는 `found=[Coupon, Order]` 로 파일 둘을 만든다. 새 파일이 생겼으므로 둘째 라운드가 열리고, `getSymbolsWithAnnotation` 은 새로 만들어진 파일에서만 찾으므로 `found=[]` 다. 그 라운드가 새 파일을 만들지 않아서 끝난다.
- **(나)는 돌지 않는다(`UP-TO-DATE`).** (다)는 돌지만 `found=[]` 이고 한 라운드로 끝난다 — 바뀐 `Main.kt` 에는 표시가 붙은 클래스가 없다. (라)는 `found=[Order]` 로 `OrderSummary.kt` 만 다시 만든다.
- **처리기가 출력마다 그것이 기대는 소스를 알려 줬기 때문이다.** `Dependencies(aggregating = false, 그 클래스의 파일)` 은 「이 출력은 이 소스에만 기댄다」는 뜻이다. `CouponSummary.kt` 는 `Coupon.kt` 에만 기대므로 `Order.kt` 가 바뀌어도 그대로 둔다.
- ★ **(마)는 둘째 라운드에서 실패한다.** `process` 는 라운드마다 불리는데 더한 줄은 찾은 것이 없어도 같은 이름의 파일을 만든다. 첫 라운드에 이미 만든 파일이라 `FileAlreadyExistsException` 이다. 찾은 것이 있을 때만 만들게 하면 통과한다.

### 10. `open` 은 빌드 파일에 있고 `summary` 는 만들어진 파일에 있다 — 둘 다 소스에는 없다

**출력**

```text
===== gradle :app:run =====
> Task :app:kspKotlin
> Task :app:compileKotlin
> Task :app:run
Order(id=7, memo=null)
Order(id=8, memo=gift)
===== javap -p =====
public class shop.Order {
public class shop.GiftOrder extends shop.Order {
public final class shop.OrderSummaryKt {
  public static final java.lang.String summary(shop.Order);
===== allOpen 의 이름을 "Proxied" 로 바꾼 뒤 gradle :app:run =====
> Task :app:compileKotlin FAILED
e: Order.kt:8:47 This type is final, so it cannot be extended.
(exit 1)
```

**왜 그런가**

- ★ **성공한다. 까닭은 `app/build.gradle.kts` 의 `kotlin("plugin.allopen")` 과 `allOpen { annotation("shop.Proxied") }` 에 있다.** `Order` 에 `@Proxied` 가 붙어 있어 all-open 이 컴파일할 때 `final` 을 뗀다. `Order.kt` 만 읽어서는 상속이 되는 까닭을 찾을 수 없다.
- **둘 다 `final` 이 아니다.** `GiftOrder` 는 자신에게 표시가 없지만 상위 클래스에 있어 함께 열린다. `summary` 는 두 클래스 어느 쪽의 메서드도 아니고 `OrderSummaryKt` 의 정적 메서드다.
- ★ **둘째 줄은 `Order(id=8, memo=gift)` 이고 `wrap` 은 나오지 않는다.** 처리기는 `@Summary` 가 붙은 `Order` 에 대해서만 함수를 만들었고 그 함수는 `Order` 의 프로퍼티만 안다. 확장 함수는 수신 객체의 실행 시 타입이 아니라 선언된 함수 하나로 정해지므로 `GiftOrder` 에 불러도 `Order.summary()` 가 돈다.
- **이름을 `"Proxied"` 로 바꾸면 `compileKotlin` 이 `This type is final, so it cannot be extended.` 로 실패한다.** 패키지까지 맞지 않으면 플러그인은 조용히 아무것도 열지 않는다. 이 빌드에서는 `GiftOrder` 가 `Order` 를 상속하고 있어서 컴파일에서 드러났다. `GiftOrder` 가 없었다면 컴파일은 통과하고, 프레임워크가 실행 중에 하위 클래스를 만들려 할 때에야 드러났을 것이다.
- ★ **all-open 은 있는 클래스의 클래스 파일을 바꾸고, KSP 는 새 파일을 보탠다.** all-open 의 흔적은 소스에도 폴더에도 남지 않아 `javap` 로 클래스 파일을 봐야 하고, KSP 의 흔적은 `build/generated/ksp/` 의 파일로 읽을 수 있다. 어느 쪽이든 「무엇이 끼어드는가」는 빌드 파일에 적혀 있다.
