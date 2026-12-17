# history/java/java-12 — 정답

## 정답

### 1. 값을 돌려주는 switch, 흘러내리지 않는 화살표

- 원문이 든 기존 `switch`의 문제는 둘이다 — 문(statement)일 뿐이라는 것, 그리고 fall-through(break 누락 시 다음 case로 흘러내림) 버그가 잦았다는 것.
- JEP 325는 switch를 값을 돌려주는 표현식으로도 쓸 수 있게 했다 — `int numLetters = switch (day) {...}`처럼 그 자체가 값이 된다.
- 화살표(`->`) 문법을 도입해 fall-through를 없앴다 — `break;`가 사라진다.
- 여러 레이블을 콤마로 묶을 수 있어, 세 줄의 `case`가 `case MONDAY, FRIDAY, SUNDAY -> 6;` 한 줄이 된다.
- 근거: 「switch 표현식 (JEP 325)」

### 2. 켜는 옵션은 양쪽에, `--release`는 컴파일 쪽에만

- 이 버전의 switch 표현식은 미리보기(Preview)여서, 켜야만 쓸 수 있다.
- 컴파일 시에는 `javac --enable-preview --release 12 ...`, 실행 시에는 `java --enable-preview ...`가 필요하다 — `javac Foo.java`에는 `--enable-preview`와 `--release 12`가 빠졌다.
- `--release 12`는 javac 컴파일 옵션이며 java 실행 옵션이 아니다 — 실행 명령에는 `--release 12` 대신 `--enable-preview`를 붙여야 한다.
- 근거: 「switch 표현식 (JEP 325)」

### 3. 힙 크기와 무관하게 짧고 일정하게

- Shenandoah는 Red Hat이 주도한 저지연 GC로, 이 버전에서는 실험적(Experimental) 상태다.
- 목표는 힙 크기와 무관하게 짧고 일정한 일시정지다.
- 그 목표를 위해 애플리케이션 스레드와 동시에(concurrent) 객체를 정리한다 — compaction 포함이다.
- 근거: 「Shenandoah GC (JEP 189)」

### 4. 측정 도구를 JDK 소스 안에

- JEP 230은 JMH(Java Microbenchmark Harness) 기반의 마이크로벤치마크 모음을 JDK 소스에 포함시켰다.
- 그래서 JDK 자체의 성능 회귀를 쉽게 측정하고 새 벤치마크를 추가할 수 있게 되었다.
- 근거: 「마이크로벤치마크 스위트 (JEP 230)」

### 5. preview → 안정화 → 정식

- 6개월 케이던스가 안정적으로 자리 잡으면서, Oracle은 큰 언어 기능을 preview(미리보기) 형태로 먼저 출시해 커뮤니티 피드백을 받고 이후 릴리스에서 다듬어 정식화하는 패턴을 도입했다.
- Java 12의 switch 표현식이 그 첫 사례다 — 원문의 말로 "정식화 전에 실험하고 피드백받는" 절차를 처음 적용했다.
- 이 "preview → 안정화 → 정식" 프로세스는 이후 텍스트 블록, records, sealed classes, pattern matching 등 자바 언어 진화의 표준 절차가 된다.
- 원문은 이것이 이후 자바가 안전하게 빠른 문법 혁신을 이어 가는 틀이 되었다고 적는다.
- 근거: 「시대적 배경」 · 「영향과 의의」

### 6. G1은 다듬고, 저지연 선택지는 넓히고

- JEP 344(G1의 중단 가능한 혼합 컬렉션)는 일시정지 목표를 초과할 것 같으면 혼합 GC를 중단해 지연 목표를 더 잘 지킨다.
- JEP 346(G1의 미사용 메모리 즉시 반환)은 유휴 시점에 커밋된 힙 메모리를 OS에 더 신속히 돌려준다.
- 원문은 Shenandoah가 합류하면서 ZGC와 함께 저지연 GC 선택지가 넓어졌다고 평가한다.
- 근거: 「그 외 변경 / API 추가」 · 「Shenandoah GC (JEP 189)」 · 「영향과 의의」
