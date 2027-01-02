# java/syntax/62 — Gradle 빌드와 의존성 해소: 작업 그래프·`UP-TO-DATE`·의존성 구성·버전의 충돌 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. `gradle report` 는 A · G · B 다음에 C · D, `gradle help` 는 A · G 뿐 — `doFirst`/`doLast` 밖은 구성 단계다

**출력**

```text
$ gradle report                $ gradle help               $ gradle archive
> Configure project :          > Configure project :       > Configure project :
A                              A                           A
G                              G                           G
B                              > Task :help                E
> Task :report                 …                           > Task :archive
C                                                          F
D
```

**왜 그런가**

- ★ **빌드 파일의 맨 위는 구성 단계에 위에서 아래로 돈다.** 그래서 어떤 작업을 부르든 A 와 G 가 찍힌다.
- **B 가 G 뒤에 온다.** `register` 는 작업을 등록만 하고 구성 블록은 그 작업이 필요해질 때 돌린다. 스크립트를 끝까지 읽은 뒤(G) `report` 가 부탁받은 작업이라 그때 구성 블록(B)이 돌았다.
- **C 와 D 는 실행 단계다.** `> Task :report` 줄 아래에 찍힌다. `doFirst` 가 `doLast` 보다 먼저다.
- ★ **`gradle help` 는 E 도 B 도 찍지 않는다.** 부탁받지 않았고 부탁받은 작업이 기대지도 않는 작업은 구성되지 않는다.
- ★ **`stamp.txt` 는 `gradle help` 에도 다시 생긴다.** `file(…).writeText(…)` 가 작업 안이 아니라 맨 위에 있어 구성 단계마다 돈다. 「할 일」은 `doLast` 안에 둬야 그 작업을 불렀을 때만 돈다.
- **E 와 F 는 `gradle archive` 로 본다.** 그때 B 는 찍히지 않는다 — `report` 는 구성되지 않는다.

### 2. `jar` 는 성공, `build` 는 `test` 에서 실패하지만 jar 는 남고, `build -x test` 는 성공한다

**출력**

```text
$ gradle jar                       $ gradle build                       $ gradle build -x test
> Task :compileJava                > Task :compileJava                  > Task :compileJava UP-TO-DATE
> Task :processResources NO-SOURCE > Task :processResources NO-SOURCE   > Task :processResources NO-SOURCE
> Task :classes                    > Task :classes                      > Task :classes UP-TO-DATE
> Task :jar                        > Task :jar                          > Task :jar UP-TO-DATE
BUILD SUCCESSFUL                   > Task :assemble                     > Task :assemble UP-TO-DATE
                                   > Task :compileTestJava              > Task :check
                                   > Task :processTestResources NO-SOURCE   > Task :build
                                   > Task :testClasses                  BUILD SUCCESSFUL
                                   > Task :test FAILED
                                   BUILD FAILED
$ ls build/libs  →  q2.jar
```

**왜 그런가**

- **`gradle jar` 는 `jar` 가 기대는 것만 돌린다** — `classes` 와 그 아래의 `compileJava` · `processResources`. 테스트 쪽 작업은 그래프에 없으므로 버그가 있어도 성공한다. 리소스 폴더가 없어 `processResources` 는 `NO-SOURCE` 다.
- ★ **`gradle build` 는 실패하지만 jar 는 이미 만들어졌다.** `build` 는 `assemble` 과 `check` 에 기대고 둘은 서로 기대지 않는다. 이 실행에서는 `jar` → `assemble` 이 먼저 돌고 그 뒤에 `test` 가 실패했다. 틀린 코드의 jar 가 `build/libs/` 에 남는다.
- ★ **`build -x test` 는 `BUILD SUCCESSFUL` 이다.** `test` 와 `test` 만 기대던 작업(`compileTestJava` · `testClasses`)이 그래프에서 빠졌다. `check` 는 기댈 것이 없어진 묶음 작업으로 그냥 지나간다.
- ★ **그 성공이 확인한 것은 「본 코드가 컴파일되고 jar 로 묶였다」까지다.** 테스트가 통과했다는 것도, 테스트가 컴파일된다는 것도 확인하지 않았다. `build` · `check` · `assemble` 은 스스로 하는 일이 없는 묶음이어서, 그 이름이 성공했다는 말은 「그래프에 남은 작업이 실패하지 않았다」와 같다.

### 3. 첫째 `fetchFonts → render → notifyTeam`, 둘째 `lint` 가 앞서고 `render` 는 `UP-TO-DATE`, 셋째 `zipDocs` 가 `render` 를 끌어온다

**출력**

```text
$ gradle render           $ gradle render lint            $ gradle zipDocs
> Task :fetchFonts        > Task :lint                    > Task :fetchFonts
> Task :render            > Task :fetchFonts              > Task :render UP-TO-DATE
> Task :notifyTeam        > Task :render UP-TO-DATE       > Task :notifyTeam
                          > Task :notifyTeam              > Task :zipDocs
```

**왜 그런가**

- ★ **첫 명령에서 `lint` 는 돌지 않는다.** `mustRunAfter(lint)` 는 「둘 다 돌 때의 차례」만 정하고 `lint` 를 그래프에 넣지 않는다. 그래프에 넣는 것은 `dependsOn(fetchFonts)` 와 `finalizedBy(notifyTeam)` 다.
- **둘째 명령은 `lint` 가 먼저다.** 명령줄에는 `render lint` 로 적었지만 차례 규칙이 이긴다.
- ★ **세 작업의 「다시 도는가」는 입력과 출력을 적었는가로 갈린다.** `render` 는 `inputs.file` 과 `outputs.file` 을 적었고 둘 다 그대로여서 `UP-TO-DATE` 다. `fetchFonts` 와 `notifyTeam` 은 아무것도 적지 않아 Gradle 이 「그대로」라고 판단할 근거가 없으므로 매번 돈다. `render` 가 건너뛰어져도 끝맺음 작업 `notifyTeam` 은 돌았다.
- ★ **`zipDocs` 는 `from(render)` 로 `render` 의 출력을 입력으로 받았다.** 출력을 만드는 작업이 먼저 돌아야 하므로 Gradle 이 의존을 스스로 더한다. `render` 가 들어오면 그것에 붙은 `fetchFonts` 와 `notifyTeam` 도 따라 들어온다.
- `docs/guide.md` 를 고치고 `gradle zipDocs` 를 돌리자 `render` 와 `zipDocs` 가 모두 다시 돌았다.

### 4. 시각만 바뀌면 아무것도 돌지 않고, 출력이 같으면 뒤 작업이 멈추고, 공개된 모양이 바뀌어야 테스트를 다시 컴파일한다

**출력**

```text
                          compileJava   jar          compileTestJava   test
(가) touch 만              UP-TO-DATE   UP-TO-DATE   UP-TO-DATE        UP-TO-DATE
(나) 줄 끝에 빈칸           돌았다        UP-TO-DATE   UP-TO-DATE        UP-TO-DATE
(다) 반복문을 다른 꼴로      돌았다        돌았다        UP-TO-DATE        돌았다
(라) 공개 메서드를 더함      돌았다        돌았다        돌았다            돌았다
(마) 테스트 파일만 고침      UP-TO-DATE   UP-TO-DATE   돌았다            돌았다
```

**왜 그런가**

- ★ **(가) 견주는 것은 파일 내용의 해시다.** 수정 시각이 바뀌어도 내용의 지문이 지난번과 같으면 입력이 그대로라고 본다.
- ★ **(나)와 (다)를 가른 것은 `compileJava` 의 출력이다.** 둘 다 소스가 바뀌어 `compileJava` 는 돈다. (나)는 빈칸뿐이라 만들어진 `.class` 가 전과 같고, 그래서 `.class` 를 입력으로 받는 `jar` 와 `test` 가 멈춘다. (다)는 바이트코드가 달라져 둘 다 다시 돈다. 뒤 작업은 앞 작업이 「돌았는가」가 아니라 앞 작업의 **출력이 바뀌었는가**를 본다.
- ★ **(다)와 (라)를 가른 것은 `Cart` 의 공개된 모양(ABI)이다.** 메서드의 몸만 바뀐 (다)에서는 `Cart` 를 쓰는 테스트 소스를 다시 컴파일할 까닭이 없다. 공개 메서드가 더해진 (라)에서는 다시 컴파일한다. 테스트의 **실행**은 둘 다 다시 한다 — 실행에는 몸이 쓰인다.
- **(마)** 본 코드 쪽은 입력이 그대로라 멈추고 테스트 쪽만 돈다.
- 「고쳤는데 `test` 가 `UP-TO-DATE` 다」는 (나)처럼 고친 것이 결과물을 바꾸지 않았다는 뜻일 수 있다.

### 5. 첫째는 「찾은 테스트 없음」으로 실패, 둘째는 테스트 하나가 실패, 셋째는 아무것도 찍지 않고 성공, 넷째는 `UP-TO-DATE`

**출력**

```text
첫째  > Task :test FAILED
      > There are test sources present and no filters are applied, but the test task did not discover any tests to execute. …
둘째  > Task :test FAILED
      ShippingCheck > freeFromFiftyThousand() FAILED
          org.opentest4j.AssertionFailedError at ShippingCheck.java:9
      2 tests completed, 1 failed
      (결과 XML)  tests="2" failures="1" · message="… expected: <0> but was: <3000>"
셋째  > Task :test
      BUILD SUCCESSFUL
넷째  > Task :test UP-TO-DATE
      BUILD SUCCESSFUL
```

**왜 그런가**

- ★ **첫째 — 돈 테스트는 0개이고 빌드는 실패한다.** `useJUnitPlatform()` 이 없으면 `test` 작업은 JUnit Platform 으로 돌리지 않아 Jupiter 의 `@Test` 를 찾지 못한다. Gradle 9 는 테스트 소스가 있는데 찾은 테스트가 없으면 실패시킨다. 테스트 소스는 컴파일까지는 됐다(`compileTestJava` 는 돌았다).
- **둘째 — 클래스 이름은 문제가 되지 않았다.** `ShippingCheck` 의 테스트 둘이 돌았다. 이름의 무늬로 클래스를 줍는 것은 콘솔 런처의 스캔이고, 이 `test` 작업은 이름으로 거르지 않았다.
- ★ **둘째 — 콘솔에는 두 값이 없다.** 예외의 타입과 줄(`ShippingCheck.java:9`)뿐이다. `expected: <0> but was: <3000>` 은 `build/reports/tests/test/index.html` 과 `build/test-results/test/` 의 XML 에 있다. 콘솔에서 보려면 `testLogging` 의 `exceptionFormat` 을 `FULL` 로 둔다.
- **셋째 — 통과한 테스트의 이름은 찍히지 않는다.** 기본 로그 수준에서 `test` 가 찍는 것은 실패뿐이다. 꼬리표 없는 `> Task :test` 와 `BUILD SUCCESSFUL` 이 「돌았고 실패가 없었다」의 전부다.
- ★ **넷째 — `UP-TO-DATE` 이고 돈 테스트는 0개다.** 클래스와 클래스패스가 그대로라 지난번 결과를 믿고 건너뛰었다. 꼭 다시 돌리려면 `gradle test --rerun` 이다(돌려 보니 `> Task :test` 로 다시 돌았다).

### 6. 통마다 올라오는 것이 다르고 `money` 의 버전도 다르다 — (ㄱ)은 실행에서, (ㄴ)은 컴파일에서 실패한다

**출력**

```text
compileClasspath              runtimeClasspath                testCompileClasspath        testRuntimeClasspath
+--- demo:rates:1.0           +--- demo:lib-a:1.0             +--- demo:lib-a:1.0         +--- demo:lib-a:1.0
\--- demo:lib-a:1.0           |    \--- demo:money:1.0 -> 2.0 |    \--- demo:money:1.0    |    \--- demo:money:1.0 -> 2.0
     \--- demo:money:1.0      \--- demo:lib-b:1.0             \--- org.junit.jupiter:…    +--- demo:lib-b:1.0
                                   \--- demo:money:2.0                                    |    \--- demo:money:2.0
                                                                                          \--- org.junit.jupiter:…

(ㄱ) price = 1000
     Exception in thread "main" java.lang.NoClassDefFoundError: rates/Rates
(ㄴ) Main.java:6: error: package libb does not exist
     > Task :compileJava FAILED
```

**왜 그런가**

- **`implementation` 은 컴파일과 실행 양쪽에, `compileOnly` 는 컴파일에만, `runtimeOnly` 는 실행에만 올라간다.** 그래서 `rates` 는 `compileClasspath` 에만, `lib-b` 는 실행 쪽 둘에만 있다.
- **테스트 쪽 통은 `implementation` 과 `runtimeOnly` 를 잇지만 `compileOnly` 는 잇지 않았다.** `testCompileClasspath` 에 `rates` 가 없다. JUnit 은 테스트 쪽 둘에만 있다.
- ★ **`money` 는 컴파일에서 1.0, 실행에서 2.0 이다.** 클래스패스마다 따로 해소하기 때문이다. `compileClasspath` 에는 `money` 를 요구하는 것이 `lib-a` 뿐이라 1.0 이고, `runtimeClasspath` 에는 `lib-b` 가 2.0 을 요구해 높은 쪽이 골라진다. 컴파일할 때 본 버전과 실행에 올라오는 버전이 다를 수 있다.
- ★ **(ㄱ) 컴파일은 되고 실행에서 죽는다.** `Rates` 는 컴파일 클래스패스에 있어 `javac` 는 통과하지만 실행 클래스패스에 없다. 앞줄 `price = 1000` 이 찍힌 뒤 그 클래스를 처음 쓰는 줄에서 `NoClassDefFoundError` 가 난다.
- ★ **(ㄴ) 컴파일에서 막힌다.** `LibB` 는 실행 클래스패스에만 있어 `javac` 가 패키지를 찾지 못한다. `compileJava` 가 실패해 `run` 까지 가지 않는다.
- 같은 잘못이라도 컴파일에서 막히는 (ㄴ)이 실행에서야 드러나는 (ㄱ)보다 싸다.

### 7. `core` 는 컴파일되고 `:web:compileJava` 가 실패한다 — 공개 메서드의 반환 타입이 `web` 의 컴파일에 필요하다

**출력**

```text
web 의 compileClasspath        web 의 runtimeClasspath
\--- project ':core'           \--- project ':core'
                                    +--- demo:money:2.0
                                    \--- demo:rates:1.0

$ gradle :web:run
web/src/main/java/web/Main.java:9: error: cannot access Money
        System.out.println(order.total().amount());
  class file for money.Money not found
> Task :web:compileJava FAILED

(core 에서 money 를 api 로 바꾼 뒤)
rates 1.0
3000
```

**왜 그런가**

- ★ **`implementation` 으로 적은 의존성은 나를 쓰는 쪽의 컴파일 클래스패스에 올라가지 않는다.** `web` 의 `compileClasspath` 에는 `core` 뿐이다. 실행 클래스패스에는 둘 다 있다 — 없으면 `core` 가 돌 수 없다.
- **`core` 자신은 잘 컴파일된다.** 자기 `compileClasspath` 에 `money` 와 `rates` 가 있다.
- ★ **오류는 `order.total().amount()` 줄이다.** `web` 은 `Money` 를 `import` 하지 않았지만 `total()` 의 반환 타입이 `Money` 라서, 그 뒤의 `.amount()` 를 풀려면 컴파일러가 `Money` 의 클래스 파일을 읽어야 한다. `order.rateSource()` 는 `String` 을 돌려주고 `Rates` 는 메서드의 몸 안에서만 쓰이므로 `web` 의 컴파일에 필요하지 않다.
- ★ **`money` 만 `api` 로 바꾼다.** `api("demo:money:2.0")` 으로 적으면 `web` 의 `compileClasspath` 에 `money` 가 올라온다. `rates` 는 `core` 의 공개된 모양에 나오지 않으므로 `implementation` 으로 둔다 — 그래야 `core` 가 `rates` 를 다른 것으로 바꿔도 `web` 이 영향을 받지 않는다.
- `web` 의 빌드 파일에 `money` 를 직접 적어도 컴파일은 되지만, 그러면 `core` 가 공개 API 로 내놓는 타입의 버전을 쓰는 쪽마다 따로 적게 된다.

### 8. 선언 1은 2.0, 선언 2는 1.0(실행에서 죽는다), 선언 3은 2.1 — 짧게 적은 버전은 최소값이다

**출력**

```text
선언 1                              선언 2                                    선언 3
+--- demo:money:1.0 -> 2.0          +--- demo:money:{strictly 1.0} -> 1.0     +--- demo:money:1.0 -> 2.1
\--- demo:lib-b:1.0                 \--- demo:lib-b:1.0                       +--- demo:lib-b:1.0
     \--- demo:money:2.0                 \--- demo:money:2.0 -> 1.0           |    \--- demo:money:2.0 -> 2.1
                                                                              \--- demo:money:2.1 (c)
money 2.0                           money 1.0                                 money 2.1
3000                                NoSuchMethodError: 'money.Money           3000
                                      money.Money.plus(money.Money)'

선언 1의 dependencyInsight          - By conflict resolution: between versions 2.0 and 1.0
선언 3에서 제약만 남기면             runtimeClasspath … No dependencies
```

**왜 그런가**

- ★ **선언 1 — 직접 적은 1.0 이 지고 2.0 이 올라온다.** Gradle 은 그래프에서 요구된 버전을 모두 모아 가장 높은 것을 고른다. 짧게 적은 버전은 「이 버전 이상」이라는 요구라서 누가 적었는지는 따지지 않는다. 나무의 `1.0 -> 2.0` 이 그 표시다.
- ★ **선언 2 — 컴파일은 되고 실행의 둘째 줄에서 죽는다.** `strictly` 는 버전을 내릴 수 있다. `Main` 이 직접 쓰는 `Money.version()` 은 1.0 에도 있어 컴파일되고 첫 줄도 찍힌다. `lib-b` 는 2.0 에 맞춰 컴파일된 jar 라서 실행 중에 `Money.plus` 를 찾다가 `NoSuchMethodError` 를 낸다. 버전을 내리는 것은 이 위험을 내가 떠맡는 일이다.
- **선언 3 — 제약이 더 높은 요구를 하나 더한다.** 2.1 · 1.0 · 2.0 가운데 가장 높은 2.1 이 골라진다. 나무의 `(c)` 줄은 의존성이 아니라 제약이라는 표시다.
- ★ **제약만 남기면 `money` 는 올라오지 않는다.** 제약은 「그래프에 들어온다면 이 버전 이상」일 뿐 모듈을 그래프에 넣지 않는다.
- **까닭은 `gradle dependencyInsight --dependency money --configuration runtimeClasspath` 가 알려 준다.** 고른 까닭과 그 모듈을 요구한 길이 모두 나온다.

### 9. (1) 1.0 · (2) 1.0 · (3) 1.1 · (4) 실패 · (5) 1.1 — 잠금은 해소한 버전을 `strictly` 제약으로 되돌려 넣는다

**출력**

```text
gradle.lockfile (1)   demo:rates:1.0=compileClasspath,runtimeClasspath,testCompileClasspath,testRuntimeClasspath
(1) rates 1.0
(2) rates 1.0         +--- demo:rates:1.+ -> 1.0
                      \--- demo:rates:{strictly 1.0} -> 1.0 (c)
(3) rates 1.1
(4) > Cannot find a version of 'demo:rates' that satisfies the version constraints:
         Dependency path: root project 'q9' (compileClasspath) --> 'demo:rates:1.1'
         Constraint path: root project 'q9' (compileClasspath) --> 'demo:rates:{strictly 1.0}' because of the following reason: Dependency version enforced by Dependency Locking
(5) rates 1.1         gradle.lockfile:  demo:rates:1.1=compileClasspath,…
```

**왜 그런가**

- **잠금 파일에는 정확한 버전이 적힌다.** `1.+` 가 아니라 그때 해소된 `1.0` 과, 그 버전이 쓰이는 통들의 이름이다.
- ★ **(2) 저장소에 1.1 이 올라와도 1.0 이다.** 잠금이 켜져 있고 잠금 상태가 있으면 Gradle 은 잠긴 버전을 `strictly` 제약으로 해소에 더한다. 나무의 둘째 줄 `{strictly 1.0} (c)` 가 그것이다.
- ★ **(3) 잠금이 없으면 같은 빌드 파일이 1.1 을 올린다.** `1.+` 는 해소하는 순간 저장소에 있는 가장 높은 1.x 다. 빌드 파일은 한 글자도 바뀌지 않았다.
- ★ **(4) 선언의 1.1 과 잠금의 `strictly 1.0` 이 맞부딪친다.** 직접 적은 버전은 「1.1 이상」이고 잠금은 「1.0 만」이라 둘을 함께 채우는 버전이 없다. 선언을 올릴 때는 잠금도 함께 다시 써야 한다.
- **(5) `--update-locks demo:rates` 가 그 모듈의 잠금만 다시 쓴다.** 그 뒤로는 1.1 에 묶인다.
- **커밋한다.** 만들어진 파일의 머리에 소스 관리에 넣으라는 줄이 있다. 커밋해야 다른 사람과 빌드 서버가 같은 버전을 올린다.

### 10. `-x test` 가 그 오류를 낼 유일한 작업을 뺐고, `strictly` 가 버전을 내렸고, 맨 위의 `delete` 가 증거를 지웠다

**출력**

```text
$ gradle build -x test
> Configure project :
옛 보고서를 지웠다
> Task :compileJava
> Task :jar
> Task :assemble
> Task :check
> Task :build
BUILD SUCCESSFUL

$ gradle build
> Task :test FAILED
MainTest > totalIsSumOfItems() FAILED
    java.lang.NoSuchMethodError at MainTest.java:9
BUILD FAILED

$ gradle -q dependencyInsight --dependency money --configuration runtimeClasspath
옛 보고서를 지웠다
demo:money:1.0 (by ancestor)
demo:money:{strictly 1.0} -> 1.0
\--- runtimeClasspath
demo:money:2.0 -> 1.0
\--- demo:lib-b:1.0
     \--- runtimeClasspath

$ ls build/reports   →  그런 파일이나 디렉터리가 없습니다
```

**왜 그런가**

- ★ **`build -x test` 가 돌린 것은 컴파일과 묶기뿐이다.** `Main` 은 `LibB.sum()` 을 부르는 코드로 **컴파일**될 뿐 실행되지 않는다. `LibB` 안에서 `Money.plus` 를 찾는 일은 실행 중에 일어나므로 컴파일은 통과한다. 그 호출을 실제로 하는 작업은 `test` 하나였고 그것을 뺐다.
- ★ **`gradle build` 는 `test` 에서 실패한다.** 테스트가 `Main.orderTotal()` 을 부르자 서버와 같은 `NoSuchMethodError` 가 났다. 콘솔에서 볼 수 있는 것은 예외의 타입과 테스트의 줄이고, 볼 수 없는 것은 메시지 — 어느 메서드를 못 찾았는지 — 다. 그것은 보고서와 결과 XML 에 있다.
- ★ **`dependencyInsight` 는 `money` 가 1.0 인 까닭을 알려 준다.** `lib-b` 는 2.0 을 요구했는데(`2.0 -> 1.0`) 빌드 파일의 `strictly 1.0` 이 내렸다(`by ancestor`).
- ★ **그런데 그 명령이 보고서를 지웠다.** `delete(…)` 가 작업 안이 아니라 빌드 파일의 맨 위에 있어, 어떤 작업을 부르든 구성 단계에서 돈다. 「옛 보고서를 지웠다」가 `dependencyInsight` 의 출력에도 찍혔다.
- **고칠 곳** — 빌드 파일: ① `strictly("1.0")` 을 걷어 내거나 `lib-b` 가 요구하는 2.0 이상으로 맞춘다. ② `delete` 를 맨 위에서 빼 작업의 `doLast` 안으로 옮긴다(보고서 폴더는 `clean` 이 지운다). 파이프라인: ③ `-x test` 를 빼고 `gradle build` 를 돌린다. 테스트 없이 jar 만 필요한 자리라면 `gradle assemble` 을 부르되, 그것을 배포의 조건으로 삼지 않는다.
- ★ **`BUILD SUCCESSFUL` 은 「부른 작업이 실패하지 않았다」까지만 말한다.** 어떤 작업이 그래프에 있었는지, 그 가운데 무엇이 실제로 돌았는지를 작업 줄에서 읽어야 한다.

## 실행 환경

이 파일의 출력은 모두 **Gradle 9.9.4**(Kotlin DSL) · Temurin **JDK 21.0.5** · JUnit 6.1.3 으로 질문 글의 빌드 파일과 소스를 그대로 돌려 받은 것이다(`gradle --console=plain`).
출력에서는 빈 줄 · 걸린 시간 · `actionable tasks` 줄 · 10번의 작업 줄 가운데 `processResources` · `classes` · `startScripts` · `distTar` · `distZip` · 구성 캐시 안내 줄 · `dependencyInsight` 의 속성 표 · 오류 뒤의 `* Try:` 안내 · 폴더의 절대 경로를 뺐고, 여러 명령의 출력을 옆으로 나란히 놓았다. JUnit 의 나무는 첫 줄만 남겼다.
작업이 찍히는 차례 가운데 서로 기대지 않는 작업 사이의 차례(2번의 `assemble` 과 `test`)와 오류 문구의 글자는 **이 버전의 관찰**이다.
10번에서 `build -x test` 가 만든 jar 가 서버와 같은 `NoSuchMethodError` 를 내는 것은, 그 jar 와 `lib-b` · `money` 1.0 을 `java -cp` 에 올려 돌려 확인했다.
