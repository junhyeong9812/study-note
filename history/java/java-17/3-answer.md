# history/java/java-17 — 정답

## 정답

### 1. 하위 타입마다 문을 닫을지 열지 밝힌다 — 닫힌 집합

- `final`은 더 이상 확장 불가다.
- `sealed`는 다시 제한된 확장을 허용한다.
- `non-sealed`는 봉인을 풀어 자유 확장을 허용한다.
- `Shape`는 `permits`로 허용한 하위 타입(`Circle` · `Rectangle`)만 구현할 수 있어, 타입 집합이 닫혀 있음을 컴파일러가 보장한다 — 설계자가 타입 계층을 닫힌 집합으로 통제한다.
- 이것은 상속을 통째로 금지하는 장치가 아니다. 막히는 것은 허용 목록 밖뿐이다. 17에서 sealed는 15 · 16의 preview를 거쳐 정식이 되었다.
- 근거: 「sealed 클래스 정식화 (JEP 409)」

### 2. 닫힌 계층이면 컴파일러가 빠짐없음을 따진다

- 17의 switch 패턴 매칭은 switch에서 타입 패턴(`case Circle c`처럼 `case` 자리에 타입을 적는 것)으로 분기하게 한다.
- `Shape`가 sealed이고 모든 하위 타입을 다뤘다면 `default`가 필요 없다(원문 주석).
- sealed 타입과 결합하면 컴파일러가 모든 경우를 다뤘는지(exhaustiveness) 검사해 줘, 안전한 분기를 쓸 수 있다.
- 17에서 이 기능은 preview라 `--enable-preview`가 필요하다. 정식화는 Java 21의 JEP 441에서 이뤄진다.
- 근거: 「sealed 클래스 정식화 (JEP 409)」 · 「switch 패턴 매칭 (JEP 406, preview)」

### 3. 한 인터페이스 아래로 묶고, 이름으로 고른다

- 17은 `RandomGenerator` 인터페이스를 새로 도입하고, 다양한 PRNG 알고리즘(예: Xoshiro, LXM 계열)을 통합된 API로 제공한다.
- 기존 `Random`/`SplittableRandom`/`ThreadLocalRandom`을 이 인터페이스 아래로 통합했다.
- 그래서 알고리즘을 이름으로 선택하고 일관되게 사용할 수 있다 — 예: `RandomGenerator.of("Xoshiro256PlusPlus")`.
- 스트림 기반 생성과 점프(jump) · 분할(split) 기능도 표준화했다.
- 근거: 「새 의사난수 생성기 API (JEP 356, 정식)」

### 4. 풀 수 있는 길 자체가 사라진다

- 17은 16에서 기본값으로 전환했던 JDK 내부 캡슐화를 한 단계 더 밀어붙여, `--illegal-access` 옵션으로 캡슐화를 풀 수 있는 길 자체를 없앴다.
- `sun.misc.Unsafe` 등 일부 중요한 내부 API는 여전히 접근 가능하다.
- 그래서 내부 API에 의존하던 코드는 표준 대안으로의 이전이 사실상 강제됐다.
- 근거: 「강한 캡슐화의 완성 (JEP 403)」

### 5. 바깥이 이미 끊었고, 쓰임은 적고 비용은 컸다

- Applet API: 브라우저 플러그인 시대의 유물인 `java.applet.Applet`을 제거 예정으로 표시했다 — 대부분의 브라우저가 이미 플러그인 지원을 끊은 상황을 반영했다.
- Security Manager: 25년 가까이 쓰였지만 실제 활용도가 낮고 유지 비용이 컸던 권한 기반 보안 모델이라, 단계적으로 퇴출하기로 했다.
- 둘 다 이 편에서는 제거 예정 표시(지원 중단)까지이고, 실제로 뺀 것이 아니다.
- 근거: 「지원 중단(deprecation)·제거」

### 6. 3년 만의 LTS, 문법의 완비, 생태계의 최소 버전

- 17은 Java 11 이후 3년 만에 등장한 LTS — 수년간 장기 지원 · 보안 패치를 제공하는 기준 버전이다.
- 6개월 주기 릴리스(12~16)가 쌓아 올린 언어 기능이 17에서 정식 형태로 수렴했다 — switch 표현식 · 텍스트 블록 · record · instanceof 패턴 매칭 · sealed가 모두 정식으로 모였다.
- Spring Framework 6 / Spring Boot 3가 Java 17을 최소 요구 버전으로 채택하면서, 17은 엔터프라이즈 생태계의 사실상 기본값(베이스라인)이 됐다.
- LTS답게 Applet · Security Manager · RMI Activation · 실험적 AOT 제거, 강한 캡슐화 완성 같은 장기 운영을 위한 정리에 무게를 두었다.
- 근거: 「시대적 배경」 · 「영향과 의의」
