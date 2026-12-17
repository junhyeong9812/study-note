# history/java/java-8 — 질문

## 질문

1. (왜) 원문의 Java 7 코드는 이름 목록을 정렬하려고 `Collections.sort`의 둘째 인자로 익명 `Comparator` 클래스를 여섯 줄에 걸쳐 넘긴다. 이 둘째 인자로 넘어가는 것이 값이 아니라 무엇인지 말하고, 람다가 무엇을 할 수 있게 해 그 여섯 줄을 한 줄로 줄였는지 말하라.
2. (경계) `Calculator add = (a, b) -> a + b;`에서 람다 `(a, b) -> a + b`는 왜 `Calculator` 타입이 되는가? 어떤 인터페이스가 람다를 받을 수 있는지 그 조건을 말하고, 그 인터페이스에 `@FunctionalInterface`를 붙이면 무엇을 얻는지 말하라.
3. (예측) `names.stream().filter(name -> name.length() > 3).map(String::toUpperCase).sorted()`까지만 적고 최종 연산을 붙이지 않았다. 이 줄이 실행될 때 `filter`에 넘긴 람다는 불리는가? `.collect(Collectors.toList())`를 붙이면 무엇이 달라지는지 말하고, 원문의 Before 코드와 견주어 이 파이프라인이 무엇을 적는 방식인지 말하라.
4. (왜) Stream API를 들이려면 이미 널리 구현된 `Collection` · `List` 같은 인터페이스에 `stream()` · `forEach` 같은 메서드를 새로 넣어야 했다. 몸통 없는 메서드로 넣었다면 무슨 일이 생겼을지 말하고, Java 8이 인터페이스에 무엇을 허락해 이것을 피했는지, 원문은 그것을 Stream API와 어떤 관계로 적는지 말하라.
5. (왜) `Calendar`로 2014년 3월 18일을 적는 원문의 Before 코드에는 "헷갈림"과 "스레드 안전하지 않음"이라는 주석이 붙어 있다. 두 주석이 가리키는 문제가 무엇인지 말하고, `java.time`은 어떤 성질로 이 문제들을 풀었는지 `date.plusWeeks(1)`이 돌려주는 것과 함께 말하라.
6. (경계) 동료가 "`Optional`로 바꾸면 이제 NPE는 없다"고 말한다. 원문이 `Optional`을 무엇이라고 설명하는지로 이 말을 바로잡고, 원문의 `getCityName`에서 `if` 세 겹과 마지막 `return "Unknown";`이 `Optional` 체이닝에서 각각 무엇이 되는지 말하라.
7. (왜) 클래스를 많이 올리는 애플리케이션이 Java 7까지 `OutOfMemoryError: PermGen space`로 자주 죽었다. 원문이 PermGen의 문제로 든 것을 말하고, Java 8이 클래스 메타데이터를 어디로 옮겼으며 그 영역의 크기는 기본적으로 어떻게 정해지는지 말하라.
8. (왜) 다른 서버에서 사용자를 받아 온 뒤 이름을 꺼내 출력하는 일을 기존 `Future`로 짜면 무엇이 불편했는지 원문이 든 두 한계로 말하고, `CompletableFuture`가 "받아 오면 이것을 하고 그다음 저것을 하라"와 실패 처리를 어떻게 적게 하는지 말하라.
9. (연결) 2000년대 후반 자바는 두 방향에서 압박을 받았다 — 간결한 JVM 언어들의 비판과 멀티코어 시대의 요구. 「시대적 배경」으로 두 압박이 각각 무엇이었는지 말하고, Java 8의 람다와 Stream이 각 압박에 어떻게 답했는지 말하라.
