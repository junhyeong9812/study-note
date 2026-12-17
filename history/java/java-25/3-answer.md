# history/java/java-25 — 정답

## 정답

### 1. 같은 갈래, 다른 단계

- Scoped Values는 스레드(특히 가상 스레드) 간 불변 데이터를 `ThreadLocal` 보다 안전하고 효율적으로 공유한다. 21~24의 여러 프리뷰를 거쳐 이 LTS에서 정식이 되었다.
- `where(...).run(...)` 으로 바인딩한 불변 값이 동적 범위 안의 호출 트리 하위로 자동 전파되어, 명시적으로 인자를 넘기지 않고도 하위 메서드에서 `get()` 으로 읽는다 — 도식대로 셋이 읽는 것은 값 하나다.
- 같은 Project Loom의 구조적 동시성은 이 편에서 여전히 프리뷰(5차)다.
- 「시대적 배경」의 마지막 문단은 이것으로 이 편의 성격을 보여 준다 — 갈래 이름이 아니라 기능 하나하나가 각자의 단계를 갖는다.
- 근거: 「시대적 배경」 · 「Scoped Values (JEP 506, 정식)」 · 「그 외 변경」

### 2. 클래스도, `String[] args` 도, import 줄도 없이

- 컴팩트 소스 파일과 인스턴스 main 메서드가 정식이 되어, 클래스 선언과 `String[] args` 없이 인스턴스 `main` 메서드만으로 프로그램을 쓸 수 있다.
- 콘솔 입출력 헬퍼 `java.lang.IO` 를 제공해 `IO.println("Hello, Java 25!")` 로 출력한다.
- 모듈 임포트가 정식이 되어, `import module java.base;` 한 줄이 모듈이 export하는 모든 패키지를 임포트한다 — 원문 주석대로 `List.of(1, 2, 3)` 의 `java.util.*` 가 자동 가용이다.
- 이 진입점은 여러 차례 프리뷰를 거치며 이름이 바뀌었고, 여기서 "Compact Source Files"로 확정되었다.
- 근거: 「Module Import Declarations (JEP 511, 정식)」 · 「Compact Source Files and Instance Main Methods (JEP 512, 정식)」

### 3. 가진 비밀에서 쓸 키를 뽑는 표준

- 키 유도 함수(KDF)는 이미 가진 비밀에서 실제로 쓸 키를 뽑아내는 함수다. 이 편은 HKDF 등 KDF를 위한 표준 API를 정식화했다(24 프리뷰 → 25 정식).
- 이 편의 예에서 `KDF.getInstance("HKDF-SHA256")` 으로 HKDF를 얻고, `hkdf.deriveKey("AES", params)` 로 키를 뽑는다.
- 원문은 이것이 포스트양자 암호 등 현대 프로토콜에 필요한 키 파생을 표준화한다고 적는다.
- 근거: 「Key Derivation Function API (JEP 510, 정식)」

### 4. 앞머리를 줄이면, 객체 수만큼 곱해진다

- 컴팩트 객체 헤더는 객체 헤더를 (보통) 12바이트에서 8바이트로 줄여 힙 메모리 사용량을 절감한다.
- 객체 헤더는 객체 하나하나에 딸린 관리용 앞머리라, 개수가 많을수록 그 크기가 통째로 곱해진다.
- 그래서 원문이 적은 대로 수백만 객체를 다루는 애플리케이션에서 메모리 · 캐시 효율이 향상된다 — 객체가 적은 도구에서는 줄어드는 양도 적다.
- 24의 실험적 기능에서 이 LTS에서 제품(정식) 기능으로 승격되었고, 이 편의 예는 `-XX:+UseCompactObjectHeaders` 로 켠다.
- 근거: 「Compact Object Headers (JEP 519, 정식)」

### 5. LTS여도 미완은 미완이다

- 원시 타입 패턴 매칭은 LTS에서도 여전히 프리뷰(3차)다.
- Vector API는 Valhalla 의존성으로 인해 LTS에서도 여전히 인큐베이터(10차)에 머문다.
- 「영향과 의의」는 구조적 동시성 · 원시 타입 패턴 · Vector API · String Templates(보류) 등이 여전히 미완으로 남아, 다음 LTS(예정상 Java 29)로 숙제를 넘긴다고 적는다.
- 근거: 「그 외 변경」 · 「영향과 의의」
