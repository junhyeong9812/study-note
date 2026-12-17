# history/java/java-7 — 정답

## 정답

### 1. 닫는 일을 try 괄호의 선언으로 옮겼다

- 도입 전 코드에 원문이 단 주석은 "수동 닫기, 예외 처리 번거로움"이고, 본문은 이것을 "자원 누수와 장황한 finally"라고 적는다.
- try-with-resources에서는 `finally` 안의 `if (br != null) br.close();`가 사라지고, 그 역할이 `try (...)` 괄호 안의 `BufferedReader br = ...` 선언으로 옮겨 간다.
- 블록이 끝나면 자동으로 `close()`가 호출되고, 원문 주석대로 "예외가 나도 보장"된다.
- 그렇게 닫히려면 자원이 `AutoCloseable`을 구현해야 한다.
- 근거: 「try-with-resources (Project Coin, JSR 334)」

### 2. 줄인 것은 적는 수고이지 타입 검사가 아니다

- 다이아몬드는 제네릭 인스턴스를 만들 때 우변의 타입 인자를 생략하게 해 준다 — 좌변의 `Map<String, List<Integer>>`는 그대로 남고, 우변에서 반복되던 `<String, List<Integer>>`만 `<>`가 된다.
- 원문은 이것을 "타입 추론으로 간결"해진 것으로 적는다.
- 생략해 주는 것은 적는 수고이지 타입 검사 자체가 아니다.
- 같은 시리즈 `java-5` 편은 제네릭이 컴파일 시점에만 타입을 검사하고 바이트코드에서는 타입 인자를 지운다(type erasure)고 적는다 — 그러니 실행 중까지 타입이 남아 지켜 준다는 말은 틀렸다.
- 근거: 「다이아몬드 연산자 (Diamond Operator, `<>`)」

### 3. 같은 처리를 두 번 적던 catch를 한 줄로

- 도입 전 코드에 원문이 단 주석은 "동일 처리인데 중복"이다.
- 멀티 catch로 고치면 따로 적히던 `catch (IOException e)`와 `catch (SQLException e)`가 `catch (IOException | SQLException e)` 한 줄로 합쳐진다.
- `doWork()`와 `log(e)`는 그대로다.
- 근거: 「멀티 catch (Multi-catch)」

### 4. 성공 · 실패만 알던 것에서 실패의 종류를 아는 것으로

- `file.delete()`는 성공 · 실패를 `boolean`으로만 돌려준다 — 원문 주석대로 "실패 사유를 알기 어려움"이다.
- `Files.delete(path)`는 실패하면 구체적 예외(`NoSuchFileException` 등)를 던져, 실패의 종류가 예외 타입으로 갈라진다.
- NIO.2는 `java.nio.file` 패키지의 새 파일 시스템 API로, `Path`/`Files` · 심볼릭 링크 · 파일 속성 · 디렉터리 변경 감시(`WatchService`)를 지원한다.
- 1.4의 NIO는 채널 · 버퍼 · 셀렉터 기반의 고성능 · 논블로킹 I/O였다 — 이름은 이어지지만 대상이 다르다.
- 근거: 「NIO.2 — 새 파일 시스템 API (JSR 203)」

### 5. 쪼개서 맡기고, 받아서 합친다

- Fork/Join은 분할 정복 작업을 멀티코어에서 병렬 실행하는 프레임워크다 — 큰 합을 작은 구간의 합으로 쪼개 따로 구하고 다시 합치는 일이 그런 작업이다.
- `SumTask`는 구간 길이(`hi - lo`)가 1000 이하면 직접 더하고, 그보다 크면 `mid`에서 둘로 쪼갠다.
- 왼쪽 조각은 `left.fork()`로 맡기고, 오른쪽 조각은 `right.compute()`로 직접 푼 뒤 `left.join()`으로 받아 온 답과 더한다.
- `SumTask`는 `RecursiveTask`를 상속하고, 전체 작업은 `ForkJoinPool`이 `invoke`로 받아 돌린다.
- 근거: 「Fork/Join 프레임워크 (JSR 166y)」

### 6. 바이트코드에 새 명령을 넣었다

- Java 7은 JVM 바이트코드에 동적 메서드 호출을 위한 새 명령 `invokedynamic`을 추가했다.
- 함께 `java.lang.invoke`(`MethodHandle`) API가 추가되었다.
- 이것이 정적 타입에 묶이지 않은 호출을 효율적으로 지원해, JRuby · Groovy 같은 JVM 동적 언어의 성능을 끌어올렸다.
- 근거: 「invokedynamic (JSR 292)」

### 7. 람다는 미뤘지만, 그 밑바닥은 먼저 깔았다

- Java 6 이후 약 5년의 공백 끝에 Oracle은 "기능을 다 채우고 늦게 내기보다, 준비된 것부터 내자"는 Plan B를 택해, 람다는 Java 8로, 모듈은 Java 9로 미루고 완성된 기능으로 7을 먼저 냈다.
- 7에 실린 `invokedynamic`은 Java 8 람다 구현의 기반이 되었다.
- 7에 실린 Fork/Join은 후일 Java 8 병렬 스트림의 엔진이 된다.
- 그래서 원문은 Fork/Join과 invokedynamic이 그 자체로도 유용했지만, Java 8의 람다와 스트림을 떠받치는 인프라로서 더 큰 의미를 가진다고 적는다.
- 근거: 「시대적 배경」 · 「Fork/Join 프레임워크 (JSR 166y)」 · 「invokedynamic (JSR 292)」 · 「영향과 의의」
