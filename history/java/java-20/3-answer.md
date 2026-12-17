# history/java/java-20 — 정답

## 정답

### 1. 더하고, 다듬고, 빼는 라운드

- 20의 레코드 패턴 2차 프리뷰는 향상된 `for` 루프 헤더에서의 레코드 패턴 사용을 추가했다.
- 제네릭 레코드 패턴의 타입 추론을 다듬었다.
- 명명된 레코드 패턴(named record patterns) 지원은 제거했다 — 프리뷰 단계에서는 들어왔던 것이 도로 빠지기도 한다.
- 이것은 LTS 직전 비-LTS 릴리스에서 프리뷰 기능을 한 번 더 검증 · 정련해 피드백을 흡수한 뒤, LTS에서 안정적으로 정식화하는 전략의 한 라운드다. 레코드 패턴의 정식화는 21(JEP 440)이다.
- 근거: 「시대적 배경」 · 「레코드 패턴 (JEP 432, Second Preview/2차 프리뷰)」

### 2. 레코드 패턴과 함께 자라도록

- switch 패턴 매칭은 레코드 패턴(JEP 432)과의 공진화를 위해 한 라운드 더 프리뷰로 유지되었다.
- 이 라운드에서 전체성(exhaustiveness) 검사 방식과 패턴이 적용되는 타입 처리 등이 정련되었다.
- 정식화는 21(JEP 441)이다.
- 근거: 「Pattern Matching for switch (JEP 433, Fourth Preview/4차 프리뷰)」

### 3. 합치고, 봉인하고, 나눴다 — 패턴 매칭과 어울리게

- 합친 것: `MemorySegment`와 `MemoryAddress` 추상화를 하나로 통합했다.
- 봉인한 것: `MemoryLayout` 계층을 sealed로 만들었다 — 패턴 매칭과 잘 어울리게 하려는 것이다.
- 나눈 것: `MemorySession`을 `Arena`와 `SegmentScope`로 분리했다.
- FFM API의 정식화는 22(JEP 454)에서 이루어진다(21에서는 3차 프리뷰).
- 근거: 「Foreign Function & Memory API (JEP 434, Second Preview/2차 프리뷰)」

### 4. 정해진 범위 안에서만, 바뀌지 않는 값으로

- `ThreadLocal`은 가변 · 상속 비용 · 생명주기 관리가 문제다.
- 그 문제는 가상 스레드가 수천~수만 개 존재하는 환경에서 특히 부담이 크다.
- Scoped Value는 정해진 동적 범위(바운드 영역) 안에서만 값이 유효하고 불변이라 가볍고 안전하다.
- 원문 코드는 `ScopedValue.where(CURRENT_USER, loggedInUser).run(() -> handleRequest())`로 범위를 열고, 그 안에서 불린 `handleRequest()`가 명시적 인자 전달 없이 `CURRENT_USER.get()`으로 값에 접근한다 — 이 범위 안에서만 `get()`이 유효하다.
- 근거: 「가상 스레드 (JEP 436, Second Preview/2차 프리뷰) ⭐」 · 「Scoped Values (JEP 429, Incubator/1차 인큐베이터)」

### 5. 자식 스레드로 넘어가는 값을, 작업을 묶는 쪽도 넘긴다

- 20의 구조적 동시성 2차 인큐베이터는 API를 거의 그대로 유지하되, `StructuredTaskScope`가 scoped values를 상속 · 전파하도록 업데이트했다.
- Scoped Value는 스레드(특히 가상 스레드) 내부와 자식 스레드로 불변 데이터를 안전하게 공유하는 메커니즘이다.
- 그래서 `StructuredTaskScope`로 다루는 작업들 사이에서도 scoped value가 상속 · 전파된다 — 원문은 Scoped Values가 가상 스레드 시대에 맞는 컨텍스트 전달 방식을 제시했다고 적는다.
- 근거: 「Scoped Values (JEP 429, Incubator/1차 인큐베이터)」 · 「구조적 동시성 (JEP 437, Second Incubator/2차 인큐베이터)」 · 「영향과 의의」

### 6. LTS 앞의 마지막 점검 — 의도된 작동

- 20은 다음 LTS(Java 21)를 위한 최종 점검 릴리스의 성격이 강하다 — 7개 JEP 모두가 기존 기능의 새로운 프리뷰 라운드이거나 인큐베이터 단계였다.
- 원문은 이것이 6개월 케이던스 모델의 의도된 작동 방식이라 적는다. LTS 직전 비-LTS 릴리스에서 프리뷰 기능을 한 번 더 검증 · 정련해 피드백을 흡수한 뒤, LTS에서 안정적으로 정식화하는 전략이다.
- 가상 스레드는 이 편에서 19 대비 의미 있는 API 변경 없이, 프리뷰 기간 피드백을 반영한 사소한 정련과 안정화에 집중했다.
- 원문은 가상 스레드 · 레코드 패턴 · switch 패턴 매칭이 여기서 마지막 프리뷰 라운드를 거치며 다듬어졌고, 그 결과 21에서 안심하고 정식화될 수 있었다고 본다 — 20을 Java 21 LTS의 품질을 떠받친 핵심 릴리스라 부른다.
- 근거: 「시대적 배경」 · 「가상 스레드 (JEP 436, Second Preview/2차 프리뷰) ⭐」 · 「영향과 의의」
