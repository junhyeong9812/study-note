# Kotlin 탄생 ~ 1.0 (2010 ~ 2016)

> 기준일은 **2026-12-22**이다. 이 편은 2010년 개발 시작부터 2016-02-15의 1.0까지를 다룬다.\
> 이 갈래에는 다시 쓸 원본 저장소가 없다. 그래서 이 편은 「그 뒤」 편과 같은 방식으로 썼다 — 사실 문장마다 1차 출처를 괄호로 달았고, 영문 인용은 출처의 글자 그대로다.\
> 「한눈에」의 비유와 ASCII 도식, 용어 블록의 「예:」, 「용어 풀이」는 출처에 없는 보충이다.\
> 출처 링크는 같은 절 안에서 처음 나올 때만 주소를 적고, 뒤에서는 맨 끝 「출처」 표의 번호(예: [S6])로 가리킨다.

## 한눈에 — 쉽게 말하면

사람이 살고 있는 집을 고치는 목수는 집을 허물고 새로 짓지 못한다.\
방 하나씩 고치고, 고친 방과 안 고친 방이 같은 복도로 이어져 있어야 한다.\
**Kotlin이 1.0까지 걸은 길도 똑같은 구조다** — JetBrains는 10년 된 Java 코드 위에서 새 언어를 "조금씩" 들이려 했고([S2] · [S5]), 그래서 Java와 섞여 돌아가는 것을 다른 무엇보다 먼저 지켰다.

| 비유 | 실체 |
|------|------|
| 사람이 사는 집 | JetBrains의 IntelliJ 기반 IDE들 — 거의 전부 Java로 쓰여 있었다 [S2] |
| 방 하나씩 고치기 | "점진적 이주(gradual migration)" — 설계자 Andrey Breslav가 이 언어의 쓰임새로 꼽은 말 [S5] |
| 같은 복도 | Java 라이브러리를 그대로 쓰고 Java 쪽에 API를 내주는 상호운용 [S5][S6] |
| 고친 방을 다시 뜯지 않는다는 약속 | 1.0의 장기 하위 호환 약속 [S6] |

```text
2010년 무렵 JetBrains 앞의 선택지 (보충 — 아래 「시대적 배경」과 2)·4)절의 출처를 두 칸에 놓은 것)

JVM 위의 다른 언어를 쓴다                  새 언어를 만든다 (Kotlin)
+--------------------------------------+   +--------------------------------------+
| Groovy · JRuby: 동적 타입             |   | 정적 타입 — 오류를 컴파일 때 더 잡고 |
|   -> 오류를 실행해야 안다             |   |   IDE가 코드를 정확히 읽는다         |
| Scala: 정적 타입이지만 강력하고 어렵다 |   | 기능 목록을 일부러 짧게 둔다         |
|   자체 컬렉션 -> Java 경계에서 변환   |   | JDK 컬렉션을 그대로 쓴다             |
| Java 그대로: 람다는 Java 8(2014)부터  |   | 컴파일 속도를 javac보다 늦추지 않는다|
+--------------------------------------+   +--------------------------------------+
```

- 왼쪽 칸의 평가(동적 · 강력하고 어렵다 · 컬렉션 변환)는 Breslav의 2013년 인터뷰[S5]에서 왔다. JetBrains 자신의 평가이지 중립적인 비교가 아니다.
- 오른쪽 칸 마지막 줄은 2011-08 JetBrains 블로그의 "compilation speed" 조건[S2]에서 왔다.

## 연표 정보

- 개발 시작: 2010년 — Open Source 공개 글이 "developed by JetBrains since 2010"이라 적는다([S3](https://blog.jetbrains.com/kotlin/2012/02/kotlin-goes-open-source-2/)) · 공식 FAQ도 "The project started in 2010"이라 적는다([S8](https://kotlinlang.org/docs/faq.html))
- 공개: 2011-07-19 — JVM Language Summit에서 발표([S1](https://blog.jetbrains.com/kotlin/2011/07/hello-world-2/))
- 오픈 소스: 2012-02-14 — Apache 2 라이선스로 컴파일러와 IDE 플러그인 소스 공개([S3])
- 첫 마일스톤 M1: 2012-04-12([S4](https://blog.jetbrains.com/kotlin/2012/04/kotlin-m1-is-out/))
- 1.0: 2016-02-15 블로그 발표([S6](https://blog.jetbrains.com/kotlin/2016/02/kotlin-1-0-released-pragmatic-language-for-jvm-and-android/)) · 저장소 태그 `build-1.0.0`의 태그 시각은 2016-02-14T21:14:19Z(UTC)([S7](https://github.com/JetBrains/kotlin/releases/tag/build-1.0.0))
- 이름: Oracle의 인터뷰 기사 머리말은 "a Russian island off the coast of St. Petersburg"에서 따왔다고 적는다([S5](https://www.oracle.com/technical-resources/articles/java/breslav.html)) — 기사를 쓴 Oracle 편집자의 문장이다.

## 시대적 배경

*(이 절은 「왜 생겼나」에 해당한다.)*

2010년의 Java는 7이 나오기 전이었다.\
Java 7의 정식 출시(General Availability)는 2011-07-28이다([S13](https://openjdk.org/projects/jdk7/)).\
Java 언어에 람다 식이 들어온 것은 그보다 뒤인 Java 8이고, Java 8의 정식 출시는 2014-03-18이다([S14](https://openjdk.org/projects/jdk8/) · [JEP 126](https://openjdk.org/jeps/126)).\
그러니 Kotlin이 공개된 2011년의 Java 언어에는 람다 식이 없었다(JEP 126이 람다를 Java에 "Add"한다고 적은 것에서 나온 추론이다).

> **람다 식(lambda expression)** — 이름 없는 함수를 값처럼 만들어 다른 함수에 넘기는 문법.\
> 예: 아래 3)절의 `users.filter { it.age < 21 }`에서 중괄호 부분이 람다다.

JVM 위에 다른 언어가 없었던 것은 아니다.\
Oracle 인터뷰 기사의 머리말은 Groovy · Jython · JRuby, 그리고 "more recently, the rise of Scala"를 꼽는다([S5]).\
Breslav는 같은 인터뷰에서 Groovy · Jython · Ruby를 "primarily dynamic"이라 부르고, Kotlin은 정적 타입이라 "the ability to catch more errors at compile time (type safety), faster execution, and smarter tools"를 얻는다고 답했다([S5]).\
Scala에 대해서는 "we've learned a lot from Scala's design"이라 하면서도 "much more powerful and much harder for people as well as machines to really understand"라고 했다([S5]).

> **정적 타입(static typing)** — 변수와 함수의 타입을 컴파일할 때 정해 두고 검사하는 방식. 동적 타입 언어는 그 검사를 실행 중에 한다.\
> 예: 정적 타입이면 문자열을 숫자 자리에 넘기는 실수를 프로그램을 돌리기 전에 컴파일러가 막는다.

> **JVM(Java Virtual Machine, 자바 가상 머신)** — Java 바이트코드를 읽어 실행하는 실행기. 바이트코드만 맞으면 Java가 아닌 언어로 쓴 프로그램도 여기서 돈다.\
> 예: Groovy · Scala · Kotlin 모두 JVM 바이트코드로 컴파일된다.

## 주요 변화 (언제·왜)

*(각 절은 「무엇이 있었나 → 무엇을 정했나 → 왜 그렇게 갔나」 순서로 읽으면 된다.)*

### 1) 공개 — JVM Language Summit (2011-07-19)

2011-07-19, JetBrains의 Dmitry Jemerov는 Kotlin 블로그의 첫 글 「Hello World」를 올렸다([S1](https://blog.jetbrains.com/kotlin/2011/07/hello-world-2/)).\
글은 "Today at the JVM Language Summit, JetBrains is unveiling the new project we’ve been working on for almost a year now"로 시작한다([S1]).\
JetBrains는 그 프로젝트를 "a new statically typed programming language for the JVM"이라 소개했다([S1]).\
목표로는 "productive enough for today’s environment and at the same time simple enough for every programmer to learn"인 언어를 들었다([S1]).

공개는 했지만 쓸 수 있는 언어는 아직 아니었다.\
글은 Kotlin이 "nowhere near mature enough to be used by anyone outside of the development team"이라고 스스로 적고, 지금 할 수 있는 일은 문서를 읽고 설계에 의견을 주는 것이라 했다([S1]).\
그리고 IDE 지원을 언어와 "in parallel"로 만든다는 것, 베타(당시 계획은 2011년 말)에 이르면 컴파일러와 개발 도구를 Apache 2 라이선스로 오픈 소스로 낸다는 것을 함께 밝혔다([S1]).

> **IDE(Integrated Development Environment, 통합 개발 환경)** — 편집 · 자동 완성 · 오류 표시 · 디버깅을 한 프로그램에 모은 개발 도구.\
> 예: JetBrains의 IntelliJ IDEA가 IDE다 — Kotlin을 만든 회사가 IDE 회사라는 점이 이 편 내내 되풀이된다.

IDE를 언어와 함께 만든 까닭은 회사의 정체에서 나온다.\
글의 표현으로는 "since we’re a development tools company"이다([S1]).\
Breslav는 2013년 인터뷰에서 컴파일러와 IntelliJ IDEA 플러그인을 "simultaneously" 시작했고 둘이 많은 코드를 함께 쓴다고 했다 — 그래서 IDE의 분석이 정확해지고, IntelliJ IDEA가 Java용으로 가진 기반("existing infrastructure for Java")을 쓸 수 있다는 것이다([S5]).

### 2) JetBrains는 왜 언어가 필요했나 (2011-08-02)

공개 두 주 뒤, Jemerov는 「Why JetBrains needs Kotlin」에서 동기를 세 가지로 밝혔다([S2](https://blog.jetbrains.com/kotlin/2011/08/why-jetbrains-needs-kotlin/)).

첫째는 JetBrains 자신의 생산성이다.\
글은 JetBrains가 여러 JVM 언어의 도구를 만들면서도 "we are still writing all of our IntelliJ-based IDEs almost entirely in Java"라고 적는다([S2]).\
그래서 "a more expressive language"로 바꿔 생산성을 올리고 싶었다([S2]).\
다만 두 가지는 양보할 수 없다고 했다 — Java 상호운용과 컴파일 속도다([S2]).\
상호운용이 필요한 까닭은 새 언어를 "introduced gradually" 하려면 기존 코드와 매끄럽게 맞물려야 해서였고, 컴파일 속도는 "our code base takes long enough to compile with javac, and we cannot afford making it any slower"였기 때문이다([S2]).

둘째는 사업이다.\
글은 "we expect Kotlin to drive the sales of IntelliJ IDEA"라고 숨기지 않고 적는다([S2]).\
Kotlin 자체의 도구는 무료 · 오픈 소스로 두되, Spring · Hibernate 같은 엔터프라이즈 프레임워크 지원은 상용판인 IntelliJ IDEA Ultimate에 남긴다는 계산이다([S2]).\
여기서 중요한 문장은 "we do not plan to replace the entire ecosystem of libraries that have been built for the JVM"이다 — 새 언어가 자기 생태계를 따로 세우지 않겠다는 뜻이다([S2]).

셋째는 회사에 대한 신뢰와 관심이다.\
새 언어는 많은 사람이 이야기하고 싶어 하는 주제이고, 그 관심이 JetBrains의 사업과 도구로 사람을 모을 것이라 보았다([S2]).\
글은 끝에서 Kotlin 작업이 Scala 플러그인 같은 다른 도구에 대한 투자를 줄이지 않는다고 덧붙였다([S2]).

> **상호운용(interoperability)** — 두 언어가 서로의 코드를 그대로 불러 쓰는 성질.\
> 예: Kotlin 클래스가 Java의 `ArrayList`를 받고, Java 클래스가 Kotlin 함수를 부르는 것.

### 3) 오픈 소스와 마일스톤 (2012 ~ 2013)

2012-02-14, JetBrains는 「Kotlin Goes Open Source!」를 올렸다([S3](https://blog.jetbrains.com/kotlin/2012/02/kotlin-goes-open-source-2/)).\
이때 Apache 2 라이선스로 연 것은 컴파일러, JDK 컬렉션 등을 다듬는 라이브러리, Ant · Maven 연동, IntelliJ IDEA 플러그인이었다([S3]).\
같은 글은 Kotlin을 "a modern programming language for Java and JavaScript platforms"라고 불렀다 — JavaScript 쪽 목표가 이미 이때 있었다([S3]).\
다만 글은 "Kotlin is still under development"라고 적어, 아직 정식판이 아님을 밝혔다([S3]).

두 달 뒤인 2012-04-12, Andrey Breslav는 「Kotlin M1 is Out!」에서 "the first milestone release of Kotlin"을 발표했다([S4](https://blog.jetbrains.com/kotlin/2012/04/kotlin-m1-is-out/)).\
M1은 독립 컴파일러와 IntelliJ IDEA 플러그인으로 나왔고, 플러그인은 공식 플러그인 저장소에 올라갔다([S4]).\
그 글이 표준 라이브러리의 예로 든 코드가 이것이다([S4]).

```kotlin
val minors = users.filter { it.age < 21 }
```

`filter`는 Java 컬렉션에 원래 없는 함수다.\
Kotlin은 JDK의 컬렉션 클래스를 바꾸지 않고 그 위에 함수를 덧붙이는 방식(확장 함수)으로 이것을 얹었다 — Breslav는 2013년 인터뷰에서 `map()` · `filter()`를 "extension functions for collection classes"의 예로 들었다([S5](https://www.oracle.com/technical-resources/articles/java/breslav.html)).\
M1 글이 "The previous post provides some details on the following features"라며 나열한 기능에는 "Assert not null" 연산자 `!!`도 있다([S4]).

> **확장 함수(extension function)** — 어떤 클래스의 정의를 고치지 않고 그 클래스에 함수를 덧붙여 부를 수 있게 하는 문법.\
> 예: JDK의 `java.io.File`은 Kotlin이 고칠 수 없지만, M1 글의 `file.readText("UTF-8")`처럼 부를 수 있다([S4]).

그 뒤 1.0까지는 마일스톤이 이어졌다.\
2013년 인터뷰에서 Breslav는 "Kotlin reached the M5 milestone in early February 2013"이라고 했다([S5]).\
같은 인터뷰에서 그는 1.0의 날짜를 일부러 정하지 않는다고 했다 — 기능이 안정되면 1.0이 아니라 베타라 부르고, 베타는 "no guarantee of backward compatibility for the updates"인 채로 실제 쓰임에서 설계의 문제를 찾겠다는 것이다([S5]).\
까닭은 "practice always brings surprises overlooked by theory"였다([S5]).

> **마일스톤(milestone) 릴리스** — 정식판 전에 개발 단계마다 내놓는 중간판. 다음 판에서 문법이 바뀔 수 있다.\
> 예: M1(2012-04)에서 M5(2013-02)로 가는 동안의 판들.

### 4) 무엇을 넣고 무엇을 넣지 않았나 — Scala와의 거리

Breslav는 2013년 인터뷰에서 Kotlin과 Scala의 차이를 접근의 차이로 설명했다.\
Scala는 "aims to give library designers as much power as possible"이고 정교한 타입 시스템에 크게 기대는 반면, Kotlin의 목표는 "to be a good tool for the end user"이라 "we put a lot of effort into keeping the list of features relatively short"라고 했다([S5]).\
그가 꼽은 "Scala has and Kotlin does not"의 예는 암묵적 매개변수 · 암묵적 변환, (경로) 의존 타입, 매크로 등이었다([S5]).

컬렉션이 이 선택을 가장 잘 보여 준다.\
Breslav는 Scala의 경험을 들어, 자기만의 컬렉션 라이브러리는 이점이 크지만 Java와 맞물릴 때 "all the data needs to be converted/wrapped"라는 대가가 있고, 그래서 코드가 보기 나빠지며 성능이 크게 깎이기도 한다고 했다([S5]).\
그래서 Kotlin은 "we use vanilla Java collections"를 고르고, 그 위에 읽기 전용 인터페이스를 따로 뽑고 선언 지점 변성(declaration-site variance)을 들였다고 했다([S5]).\
그 읽기 전용 인터페이스는 "virtual"이다 — 실행 중에는 JDK의 클래스를 그대로 쓰고, 컴파일 때에만 그 인터페이스가 들어온다([S5]).\
1.0 발표문도 같은 결정을 되짚는다 — JDK 호환 컬렉션 인터페이스에 공을 들인 까닭은 "tons and tons of Java code work with JDK collections, and converting data on the boundary would be a pain"이기 때문이다([S6](https://blog.jetbrains.com/kotlin/2016/02/kotlin-1-0-released-pragmatic-language-for-jvm-and-android/)).

> **변성(variance)** — `List<String>`을 `List<Object>` 자리에 넘겨도 되는지처럼, 타입 매개변수의 상하 관계가 감싼 타입에도 이어지는지를 정하는 규칙.\
> 예: Breslav의 설명대로 Kotlin의 읽기 전용 `List<String>`은 `List<Object>`가 필요한 자리에 넘길 수 있다([S5]).

안전성 쪽에서 Breslav가 첫째로 든 것은 null이다.\
그는 Kotlin이 nullable 타입으로 null 안전을 밀고, 읽기 전용 컬렉션과 data class로 데이터 수정을 통제하며, 스마트 캐스트로 실행 중 검사를 안전하게 한다고 답했다([S5]).\
지금의 공식 문서는 null 안전을 "The Billion-Dollar Mistake"라 불리는 null 참조의 위험을 줄이는 기능으로 설명한다([S10](https://kotlinlang.org/docs/null-safety.html)).\
문서의 예는 이렇다 — `?`가 없는 타입에는 null을 넣을 수 없고, `?`를 붙인 타입만 null을 받는다([S10]).

```kotlin
var a: String = "abc"
a = null          // 컴파일 오류 — 문서의 주석: Null can not be a value of a non-null type String

var b: String? = "abc"
b = null          // 된다
```

(위 코드는 지금 문서[S10]의 예를 줄인 것이다. 1.0 당시 문법과 같은지는 1.0 문서를 열어 대조하지 못했다 — 「확인하지 못해 뺀 것」.)

> **nullable 타입** — 값이 없을 수도 있음(null)을 타입 이름에 `?`로 적은 타입.\
> 예: `String`에는 null이 들어갈 수 없고, `String?`에는 들어갈 수 있다.

null 안전에도 Java와 맞물리는 자리에서는 끝이 있다.\
지금 문서는 Java의 참조가 모두 null일 수 있어 엄격한 null 안전이 Java 쪽 객체에는 "impractical"하다고 적고, Java 선언의 타입을 "platform types"로 다루며 그 타입에서는 null 검사가 느슨해진다고 설명한다([S15](https://kotlinlang.org/docs/java-interop.html)).\
Null safety 문서도 Kotlin에서 NPE(NullPointerException)가 날 수 있는 경우의 하나로 "Java interoperation"을 들고, 그 첫 항목으로 "Attempts to access a member of a null reference of a platform type"을 적는다([S10]).\
상호운용을 먼저 지킨다는 결정이 null 안전의 경계를 정한 것이다(이 문장은 위 두 사실을 이은 해석이다).

> **플랫폼 타입(platform type)** — Kotlin이 Java에서 온 값에 붙이는 타입. null일 수 있는지 모르므로 컴파일러가 검사를 느슨하게 한다.\
> 예: Java 메서드가 돌려준 `String`은 Kotlin에서 `String`도 `String?`도 아닌 플랫폼 타입이다.

검사 예외(checked exception)도 들이지 않았다.\
지금의 「Comparison to Java」 문서는 Kotlin이 고친 Java의 문제 목록에 "Kotlin does not have checked exceptions"를 넣는다([S9](https://kotlinlang.org/docs/comparison-to-java.html)).\
예외 문서는 "Kotlin treats all exceptions as unchecked by default"라고 적는다([S11](https://kotlinlang.org/docs/exceptions.html)).\
이 결정이 1.0 전 언제 내려졌는지는 열어 본 출처에서 찾지 못했다.

> **검사 예외(checked exception)** — 던질 수 있는 예외를 함수 선언에 적고, 부르는 쪽이 반드시 잡거나 다시 선언해야 하는 Java의 예외 규칙.\
> 예: Java에서 `IOException`을 던지는 메서드를 부르면 `try`로 감싸거나 `throws IOException`을 적어야 컴파일된다.

### 5) Kotlin 1.0 — "실용"과 하위 호환의 약속 (2016-02-15)

2016-02-15, Breslav는 「Kotlin 1.0 Released: Pragmatic Language for the JVM and Android」를 올렸다([S6]).\
글은 Kotlin을 "a pragmatic programming language for the JVM and Android that combines OO and functional features and is focused on interoperability, safety, clarity, and tooling support"라고 정의했다([S6]).\
그리고 설계를 한 낱말로 고르라면 "it would be pragmatism"이라고 했다([S6]).

"실용"이 무엇을 뜻하는지를 글은 문답 셋으로 보였다([S6]).

| 물음 (1.0 발표문) | 답 (1.0 발표문) |
|------|------|
| 왜 자체 패키지 관리자 · 빌드 시스템이 없나 | "Because Maven and Gradle already exist, and reusing their huge number of plugins is crucial for many projects" |
| 왜 JDK 호환 컬렉션 인터페이스에 공을 들였나 | JDK 컬렉션을 쓰는 Java 코드가 아주 많아 경계에서 변환하면 고통이라서 |
| 왜 Java 6 바이트코드를 지원하나 | "many people are still running Java 6 (Android, most notably, but not only)" |

글은 언어 설계의 결정들이 "Won’t this impede incremental compilation?", "What if this increases APK method counts?", "How will the IDE highlight this as you type?" 같은 제약 아래에서 내려졌다고 적는다([S6]).\
Java 상호운용 · Maven 연동 · Android 호환이 없었다면 설계와 개발이 훨씬 쉬웠고 여러 면에서 더 우아했을 것이라고도 했다 — 그래도 "the primary goal is being useful"이라는 것이다([S6]).

> **APK** — Android 앱을 설치하려고 묶은 파일. 발표문이 "APK method counts"를 걱정한 것은 앱에 들어가는 메서드 수가 늘어나는 것을 신경 썼다는 뜻이다.\
> 예: 언어가 숨은 도우미 메서드를 많이 만들어 내면 그만큼 앱이 커진다.

1.0이 내놓은 가장 큰 것은 호환 약속이다.\
발표문은 "As of 1.0, we are committed to long-term backward compatibility of the language and its standard library (kotlin-stdlib)"라고 적었다([S6]).\
약속의 내용은 두 가지였다 — 새 컴파일러는 옛 바이너리와 함께 동작하고, 옛 바이너리는 실행 중에 새 바이너리와 함께 계속 동작한다([S6]).\
범위도 밝혔다 — "This applies to JVM/Android support only"이고, JavaScript 지원은 실험 단계로 남았다([S6]).

1.0이 늦어진 까닭도 이 약속에 있었다.\
발표문은 1.0까지 오래 걸린 이유 하나로 설계 결정을 실제로 검증하는 데 공을 들인 것을 들고, "future versions of Kotlin must not break existing code"이기 때문이라고 적는다([S6]).\
그리고 바로 이어 "As such, whatever choices we’ve made, we must stick to them"이라고 덧붙였다([S6]).\
JetBrains는 이미 지난 두 해 동안 실제 프로젝트에서 Kotlin을 넓게 써 왔다고 했다([S6]).\
2013년 인터뷰의 "날짜를 정하지 않는다"는 방침[S5]이 1.0 발표문의 이 문장으로 이어진다.

> **하위 호환(backward compatibility)** — 새 판이 나와도 예전 판으로 쓴 코드와 컴파일된 결과물이 계속 동작하는 성질.\
> 예: 1.0 발표문의 말로 "A newer compiler will work with older binaries"([S6]).

발표문은 1.0 이후의 길도 적었다.\
작은 수정은 1.0.X로, 큰 변화는 EAP(Early Access Program)를 거쳐 1.1로 낸다고 했다([S6]).\
가까운 목표로는 툴체인 성능, JavaScript 지원(가능하면 JVM과 JS 양쪽으로 컴파일), Java 8 바이트코드 생성을 꼽았다([S6]).\
설계 제안과 논의를 위한 "a centralized venue"를 만들 계획이고, 표준화는 아직 시작하지 않았다고도 적었다([S6]).

## 그 결정이 뒤에 남긴 것

*(이 절은 「남긴 것」에 해당한다 — 이 갈래의 다음 편들이 이어받는 실마리다. 해석이 섞인 문장은 그렇다고 밝힌다.)*

**Android로 가는 길이 1.0에 이미 놓여 있었다.**\
1.0 발표문은 제목부터 "for the JVM and Android"였고, Java 6 바이트코드 지원의 이유로 Android를 들었으며, APK 메서드 수를 설계 제약으로 꼽았다([S6]).\
안드로이드가 Kotlin을 공식으로 받아들인 이야기는 다음 편 `02-안드로이드-채택`(준비 중)의 몫이다.

**서버 쪽은 Java 프레임워크 위에 올라섰다.**\
2011년 글은 Kotlin으로 만든 프로젝트에서도 Spring · Hibernate를 계속 쓰게 될 것이라 했고([S2]), 1.0 발표문은 같은 날 Spring Boot의 Kotlin 지원이 나왔다고 적었다([S6]).\
Spring이 Kotlin을 받아들인 과정은 이 저장소의 [Kotlin과 Spring](../spring/kotlin-and-spring.md)에 있으니 여기서 되풀이하지 않는다.

**JavaScript는 1.0의 약속 밖에 남았다.**\
2012년 오픈 소스 글이 이미 "Java and JavaScript platforms"를 말했지만([S3]), 1.0의 호환 약속은 JVM/Android에만 걸렸다([S6]).\
"JVM 언어"가 JVM 밖으로 나간 이야기는 `04-멀티플랫폼`(준비 중)에서 다룬다.

**호환 약속은 언어를 바꾸는 절차를 낳았다.**\
지금의 「Kotlin evolution principles」 문서는 호환되지 않는 변경을 미리 알리고, deprecated로 표시하고, 자동 이주 도구를 준 뒤에 바꾼다고 적는다([S12](https://kotlinlang.org/docs/kotlin-evolution-principles.html)).\
같은 문서는 새 설계를 Experimental · Alpha · Beta 같은 "pre-stable statuses"로 먼저 내놓아 실제로 써 보게 한다고 적는다([S12]).\
2013년의 "베타에서 실제로 써 보고 고친다"는 방침[S5]이 1.0 뒤에는 기능 단위의 안정화 단계로 옮겨 간 것으로 읽을 수 있다(해석 — 이 문서가 언제 처음 쓰였는지는 확인하지 못했다).

**고르지 않은 것들도 남았다.**\
Breslav는 기능 목록을 짧게 두려 했고[S5], 지금의 「Comparison to Java」 문서는 "What Java has that Kotlin does not" 목록에 검사 예외와 삼항 연산자 `a ? b : c`(Kotlin은 `if` 식으로 대신한다) 등을 적는다([S9]).\
이 기능들이 왜 그런 기본값인지는 [Kotlin 언어 특성](../../languages/kotlin/언어-특성/README.md)이 기능마다 다룬다.

## 다른 글과 겹치는 것

- [Kotlin과 Spring](../spring/kotlin-and-spring.md) 「코틀린 언어 약사」 — 2011 공개 ~ 2.0을 표 하나로 요약한다. 이 편은 그 가운데 1.0까지를 출처와 함께 넓혔다.
- [Kotlin 언어 특성](../../languages/kotlin/언어-특성/README.md) — null · sealed · 검사 예외 폐지 · Java 상호운용이 "무엇을 사고팔았나". 이 편은 "언제 · 무엇에 대한 반작용이었나"만 쓴다.
- `languages/kotlin/syntax/` — 문법 하나씩(예: `03-null-safe-types` · `05-platform-types` · `13-extension-functions-and-properties`).

## 용어 풀이

본문에서 인용 블록으로 이미 푼 말(람다 식 · 정적 타입 · JVM · IDE · 상호운용 · 확장 함수 · 마일스톤 릴리스 · 변성 · nullable 타입 · 플랫폼 타입 · 검사 예외 · APK · 하위 호환)은 그 자리에 두고 여기서 되풀이하지 않았다.

- **JVM Language Summit** — JVM 위의 언어를 만드는 사람들이 모이는 행사. Kotlin은 2011년 이 자리에서 공개됐다[S1].
- **Apache 2 라이선스(Apache License 2.0)** — 소스를 고치고 상용으로 써도 되는 오픈 소스 라이선스. Kotlin의 컴파일러와 플러그인이 이 라이선스로 열렸다[S3].
- **바이트코드(bytecode)** — JVM이 읽는 명령 목록. "Java 6 바이트코드를 지원한다"는 Java 6 JVM에서도 돌아가는 결과물을 만든다는 뜻이다.
- **EAP(Early Access Program)** — 정식판 전에 미리 써 보게 내놓는 판. 1.0 발표문은 큰 변화를 EAP를 거쳐 내겠다고 적었다[S6].
- **스마트 캐스트(smart cast)** — 타입을 검사한 뒤에는 따로 형 변환을 쓰지 않아도 그 타입으로 다루게 해 주는 컴파일러의 기능. Breslav가 안전성의 예로 들었다[S5].

## 출처

모두 2026-12-22에 열었다.\
1차는 JetBrains · OpenJDK의 공식 글 · 문서 · 저장소다.\
[S5]는 Oracle이 펴낸 인터뷰 기사라 매체로는 2차지만, 인용한 문장은 설계자 Breslav 본인의 답이다 — 머리말의 이름 유래 문장만 Oracle 편집자의 글이다.

| # | 제목 | URL | 발행일 |
|---|------|-----|--------|
| S1 | Kotlin Blog — Hello World (Dmitry Jemerov) | https://blog.jetbrains.com/kotlin/2011/07/hello-world-2/ | 2011-07-19 |
| S2 | Kotlin Blog — Why JetBrains needs Kotlin (Dmitry Jemerov) | https://blog.jetbrains.com/kotlin/2011/08/why-jetbrains-needs-kotlin/ | 2011-08-02 |
| S3 | Kotlin Blog — Kotlin Goes Open Source! | https://blog.jetbrains.com/kotlin/2012/02/kotlin-goes-open-source-2/ | 2012-02-14 |
| S4 | Kotlin Blog — Kotlin M1 is Out! (Andrey Breslav) | https://blog.jetbrains.com/kotlin/2012/04/kotlin-m1-is-out/ | 2012-04-12 |
| S5 | Oracle — The Advent of Kotlin: A Conversation with JetBrains' Andrey Breslav | https://www.oracle.com/technical-resources/articles/java/breslav.html | 2013-04 ("Published April 2013") |
| S6 | Kotlin Blog — Kotlin 1.0 Released: Pragmatic Language for the JVM and Android (Andrey Breslav) | https://blog.jetbrains.com/kotlin/2016/02/kotlin-1-0-released-pragmatic-language-for-jvm-and-android/ | 2016-02-15 |
| S7 | JetBrains/kotlin — 태그 `build-1.0.0`(GitHub API의 tagger 시각) | https://github.com/JetBrains/kotlin/releases/tag/build-1.0.0 | 2016-02-14T21:14:19Z |
| S8 | Kotlin 문서 — FAQ | https://kotlinlang.org/docs/faq.html | 상시 갱신 |
| S9 | Kotlin 문서 — Comparison to Java | https://kotlinlang.org/docs/comparison-to-java.html | 상시 갱신(페이지 표기 14 October 2026) |
| S10 | Kotlin 문서 — Null safety | https://kotlinlang.org/docs/null-safety.html | 상시 갱신 |
| S11 | Kotlin 문서 — Exceptions | https://kotlinlang.org/docs/exceptions.html | 상시 갱신 |
| S12 | Kotlin 문서 — Kotlin evolution principles | https://kotlinlang.org/docs/kotlin-evolution-principles.html | 상시 갱신 |
| S13 | OpenJDK — JDK 7 | https://openjdk.org/projects/jdk7/ | GA 2011-07-28 |
| S14 | OpenJDK — JDK 8 · JEP 126 Lambda Expressions & Virtual Extension Methods | https://openjdk.org/projects/jdk8/ · https://openjdk.org/jeps/126 | GA 2014-03-18 |
| S15 | Kotlin 문서 — Calling Java from Kotlin | https://kotlinlang.org/docs/java-interop.html | 상시 갱신 |

### 확인하지 못해 뺀 것

| 주장 | 열어 본 곳 | 못 찾은 것 |
|------|-----------|-----------|
| 1.0 Beta(2015-11)와 RC(2016-02)의 날짜 · 내용 | Kotlin 블로그의 해당 글 주소 | 블로그가 자동 요청에 202를 돌려주어 본문을 열지 못했다. 그래서 베타 · RC의 날짜를 적지 않았다 |
| 2011년 당시의 Kotlin 문서(설계 근거 문서) | 인터넷 아카이브 | 아카이브가 일시 중단 상태였다. 그래서 2011년 문서의 문장을 인용하지 않았다 |
| 1.0 당시의 null 안전 문법이 지금 문서의 예와 같은가 | 지금의 Null safety 문서[S10] | 1.0 당시 문서를 열지 못했다. 코드 예는 지금 문서의 것이라 밝혔다 |
| 검사 예외를 빼기로 한 때 | S1 · S2 · S5 · S6 | 네 글 어디에도 그 결정의 날짜가 없다 |
| 저장소의 첫 커밋 날짜 | GitHub API의 커밋 목록 | 다른 저장소에서 옮겨 온 2008년 커밋이 섞여 있어 Kotlin 자체의 첫 커밋을 가려내지 못했다. 그래서 "2010년 시작"은 [S3][S8]의 문장으로만 적었다 |
