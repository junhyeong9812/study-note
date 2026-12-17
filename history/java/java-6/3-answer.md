# history/java/java-6 — 정답

## 정답

### 1. 표준 스크립팅 프레임워크와 기본 탑재된 Rhino

- 스크립팅 API(JSR 223)는 JVM 위에서 스크립트 언어를 실행하는 표준 프레임워크다.
- Mozilla Rhino 기반 JavaScript 엔진이 기본 탑재되어, 별도 라이브러리 없이 Java에서 스크립트를 평가할 수 있게 되었다(원문 코드의 `manager.getEngineByName("JavaScript")`로 꺼낸 엔진에 `engine.eval("var x = 10; x * 2;")`).
- 자바 값을 스크립트에 넘기는 일은 원문 코드 주석이 "Java 변수를 스크립트로 바인딩"이라 적은 `engine.put("name", "Mustang")`이다 — 그 뒤 스크립트가 `name`을 쓴다.
- 근거: 「스크립팅 API (Scripting for the Java Platform, JSR 223)」

### 2. 바깥 명령을 부르던 것을 API로

- 이전에는 임시 `.java` 파일을 만들고 `javac`를 외부 프로세스로 호출하거나 내부 API를 해킹해야 했다.
- 컴파일러 API(JSR 199)로 런타임에 Java 소스를 프로그래밍 방식으로 컴파일할 수 있다 — 원문 코드의 `ToolProvider.getSystemJavaCompiler()`로 얻은 컴파일러를 `compiler.run(...)`으로 부른다.
- 원문은 이 API가 동적 코드 생성, JSP 컨테이너, 어노테이션 처리 도구의 기반이 되었다고 적는다.
- 근거: 「컴파일러 API (Java Compiler API, JSR 199)」

### 3. 컴파일 시점의 표준 처리 API

- Java SE 6은 컴파일 시점에 어노테이션을 처리하는 표준 API(`javax.annotation.processing`, `javax.lang.model`)를 도입했다(JSR 269).
- 이 API는 별도 도구였던 `apt`를 대체했다.
- 원문은 이것이 이후 Lombok · Dagger · MapStruct 같은 코드 생성 도구의 토대가 된다고 적는다.
- 근거: 「플러그인 가능한 어노테이션 처리 (Pluggable Annotation Processing, JSR 269)」

### 4. 클래스패스에 있으면 자동 로딩

- JDBC 4.0(JSR 221)은 드라이버 자동 로딩을 들여 `Class.forName`이 필요 없게 했다.
- 그 조건은 원문 코드 주석대로 "드라이버가 클래스패스에 있으면 자동 로딩됨"이다 — 그래서 도입 후 코드는 `DriverManager.getConnection(url, user, pw)` 한 줄로 시작한다.
- 다른 개선으로 `SQLException` 계층 개선(`SQLException`이 `Iterable`을 구현, 원인별 서브클래스 추가)과 `SQLXML` · `RowId` · `NClob` 등 새 SQL 타입 지원이 추가되었다.
- 근거: 「JDBC 4.0 (JSR 221)」

### 5. 별도 다운로드에서 JDK 본체로, 그리고 어노테이션 하나로

- SOAP/WSDL 기반 웹서비스가 엔터프라이즈 표준으로 자리 잡던 시기라, 그동안 별도 다운로드로 쓰던 JAXB · JAX-WS 같은 웹서비스 스택을 JDK 본체에 포함했다.
- XML 바인딩(JAXB 2.0)과 SOAP 웹서비스(JAX-WS 2.0, JSR 224)가 JDK에 내장되어 어노테이션만으로 웹서비스를 만들 수 있게 되었다.
- 원문 코드에서 "어노테이션만으로"에 해당하는 것은 클래스 위의 `@WebService` 한 줄이고, 나머지는 평범한 클래스와 메서드다.
- 근거: 「시대적 배경」 · 「JAXB 2.0 (JSR 222) 및 웹서비스 스택」

### 6. 문법 대신 성능과 통합

- 5.0이 언어 문법을 한꺼번에 갈아엎은 직후라, Sun은 Java SE 6에서 의도적으로 언어 변경을 최소화하고 JVM 성능, 진단 도구, 라이브러리 통합에 집중했다.
- 새 문법으로 개발자를 흥분시키진 않았지만, 눈에 띄는 성능 향상과 웹서비스 · 스크립팅 · 컴파일러 API의 플랫폼 통합으로 엔터프라이즈 현장에서 매우 오래 사랑받았다.
- Java 7 출시가 Sun의 경영난과 Oracle 인수로 지연되면서, Java 6은 여러 해 동안 사실상의 산업 표준 JDK로 장기 군림했다.
- 근거: 「시대적 배경」 · 「영향과 의의」
