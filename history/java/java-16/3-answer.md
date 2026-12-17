# history/java/java-16 — 정답

## 정답

### 1. 괄호 없이 여는 생성자 자리에 검사를 넣는다

- record는 생성자 · 접근자 · `equals`/`hashCode`/`toString`을 자동 생성한다. 16에서 14 · 15의 두 차례 preview를 거쳐 정식이 되었다.
- 자동으로 만든 생성자에 검증 로직을 더하는 자리가 컴팩트 생성자다 — record 이름만 적고 괄호 없이 여는 생성자(`Range { … }`)다.
- 원문 코드에서는 그 안에서 `if (lo > hi) throw new IllegalArgumentException("lo > hi");`로 잘못된 값을 막는다.
- 근거: 「record 정식화 (JEP 395)」

### 2. 검사 · 캐스팅 · 변수 선언이 한 줄에, 그 변수를 조건식에서 바로

- 원문 코드는 `if (obj instanceof String s && s.length() > 5)`이고, 블록 안에서 `s.toUpperCase()`를 출력한다.
- 16의 instanceof 패턴 매칭은 `instanceof` 검사와 캐스팅, 바인딩 변수 선언을 한 번에 처리한다.
- 원문 주석대로 패턴 변수를 조건식에서 바로 활용할 수 있어, 같은 조건식 뒤쪽에서 `s.length() > 5`를 쓴다.
- 근거: 「instanceof 패턴 매칭 정식화 (JEP 394)」

### 3. 한 명령으로 여러 값을 — SIMD

- Vector API는 SIMD(Single Instruction Multiple Data) 하드웨어 명령으로 벡터 연산을 표현하는 API다. 16에서 incubator로 처음 등장했다.
- SIMD는 하나의 명령으로 여러 개의 값을 한꺼번에 처리하는 CPU 기능이다(원문 코드의 `va.mul(vb)`가 벡터 곱이다).
- CPU의 벡터 유닛을 활용해 수치 계산 성능을 끌어올린다.
- 근거: 「Vector API (JEP 338, incubator)」

### 4. 기본값이 `permit`에서 `deny`로 — 레거시의 이전 압박

- 16은 `sun.misc.Unsafe` 등 일부 예외를 빼고, JDK 내부 API에 대한 리플렉션 접근을 기본적으로 차단(strong encapsulation)하도록 정책을 전환했다.
- 구체적으로 `--illegal-access` 기본값이 `permit`에서 `deny`로 바뀌었다.
- 이것은 모듈 시스템(Java 9) 이후 오래 끌어온 과제인 JDK 내부 API 캡슐화를 기본 정책으로 전환한 것이다.
- 그 결과 내부 API에 의존하던 레거시 코드의 마이그레이션을 압박했다.
- 원문은 이 기본화가 단기적으로 호환성 통증을 유발했지만, 모듈 시스템이 약속한 캡슐화를 현실로 만든 중요한 전환이었다고 본다.
- 근거: 「시대적 배경」 · 「그 외 변경」 · 「영향과 의의」

### 5. LTS 앞의 채비 — 데이터 중심 · 패턴 중심의 완성형으로

- 16은 다음 LTS(Java 17)를 6개월 앞둔 버전이다.
- 여러 차례 preview를 거치며 다듬어 온 핵심 언어 기능을 정식화해, LTS에서 안정적으로 제공할 채비를 갖추는 성격이 강하다 — record와 instanceof 패턴 매칭이 이 버전에서 동시에 정식이 된 것이 그 증거다.
- 원문은 이 둘의 정식화가 곧 나올 17의 sealed 정식화 · switch 패턴 매칭과 맞물려, Java의 데이터 중심 · 패턴 중심 프로그래밍이 완성형에 다가섰다고 적는다.
- 근거: 「시대적 배경」 · 「record 정식화 (JEP 395)」 · 「instanceof 패턴 매칭 정식화 (JEP 394)」 · 「영향과 의의」
