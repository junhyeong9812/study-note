# history/java/java-18 — 정답

## 정답

### 1. 기본 문자셋에 기대던 API만 바뀐다

- JEP 400은 표준 Java API들이 사용하는 기본 문자셋(default charset)을 운영체제 · 로케일과 무관하게 UTF-8로 고정했다 — `Charset.defaultCharset()`이 기본적으로 UTF-8을 반환한다.
- 영향을 받는 것은 default charset에 의존하던 API, 곧 charset을 명시하지 않는 API다. `new String(byte[])` · `FileReader` 등이 18부터 일관되게 UTF-8을 쓴다.
- charset을 지정하지 않은 `Files.readString`/`writeString`은 JEP 400 이전(JDK 11)부터 이미 UTF-8 고정이라 이번 변경 대상이 아니다.
- 콘솔 입출력 등은 여전히 `Console`의 별도 인코딩을 따를 수 있다.
- 근거: 「UTF-8을 기본 문자셋으로 (JEP 400, Final/정식)」

### 2. 정적 파일을 잠깐 내주는 최소 서버

- jwebserver는 정적 파일을 서빙하는 최소 기능 HTTP/1.1 서버를 JDK에 내장한 것이다. 목적은 프로토타이핑, 임시 테스트, 교육 용도다.
- GET과 HEAD 요청만 처리하며, 그 외 메서드는 405(Method Not Allowed)/501(Not Implemented)로 응답한다.
- CGI나 동적 콘텐츠는 지원하지 않는다 — 요청마다 서버가 무언가를 만들어 내는 일은 이 서버의 몫이 아니다.
- 그래서 POST를 받아 처리하는 회원가입 서비스는 jwebserver로 열 수 없다.
- 근거: 「간단한 웹서버 — jwebserver (JEP 408, Final/정식)」

### 3. 컴파일 · 검증할 수 없던 예제를 검증 가능하게

- 기존 `<pre>{@code ...}</pre>` 방식은 컴파일 · 검증이 불가능했고, 하이라이팅 · 링크가 부족했다.
- `@snippet`은 JavaDoc 표준 Doclet에 추가된 태그로, API 문서에 들어가는 예제 코드를 더 안전하고 검증 가능하게 작성하도록 했다.
- 인라인 스니펫과 외부 파일 참조 스니펫을 모두 지원하고, 영역 강조 · 정규식 하이라이팅 · 링크 마크업이 가능하다.
- 근거: 「JavaDoc 코드 스니펫 — @snippet (JEP 413, Final/정식)」

### 4. 앞의 case가 뒤의 case를 가린다 — 지배 관계

- 앞에 쓴 `case`가 뒤의 `case`를 가려 버리는 관계를 지배 관계(dominance)라 한다.
- `case Integer i`를 먼저 적으면, 그것이 뒤의 `case Integer i && i > 0`을 가려 버린다. 원문 코드가 가드 붙은 `case Integer i && i > 0`을 `case Integer i`보다 앞에 두는 까닭이다.
- 18의 2차 프리뷰는 패턴의 지배 관계 검사를 강화했다(가드 패턴 표기 정련, `null` · 전체성 처리 개선과 함께).
- 근거: 「Pattern Matching for switch (JEP 420, Second Preview/2차 프리뷰)」

### 5. 주소 해석에 내 리졸버를 끼우는 자리

- JEP 418(인터넷 주소 해석 SPI)은 호스트명 · 주소 해석에 플랫폼 내장 리졸버 대신 커스텀 리졸버를 끼울 수 있는 서비스 제공자 인터페이스(SPI)를 도입했다.
- SPI는 정해진 자리에 내가 만든 구현을 끼워 넣을 수 있게 열어 둔 인터페이스다.
- 그래서 테스트용 가짜 리졸버를 구현해 끼울 수 있다(원문은 비동기 DNS도 예로 든다).
- 근거: 「그 외 변경」

### 6. 정식은 없어도, 다음 단계로 한 칸씩

- 18은 거대한 신기능을 한 번에 터뜨리기보다 프리뷰와 인큐베이터 단계를 거쳐 점진적으로 성숙시키는 개발 방식이 확립된 시기의 릴리스다.
- 「시대적 배경」의 세 프로젝트 가운데 18은 Amber와 Panama의 진행에 초점을 맞췄고, Loom은 18에서 아직 직접적인 기능이 들어오지 않았다(다음 릴리스를 향한 준비가 한창이었다).
- Amber 쪽 switch 패턴 매칭은 17의 1차에 이은 2차 프리뷰로, 가드 패턴 표기 정련과 `null` · 전체성 처리 개선 등으로 다듬어졌다. 정식화는 21이다.
- Panama 쪽 FFM API는 2차 인큐베이터로 API 사용성과 안전성을 다듬었고, 19에서 정식 패키지 `java.lang.foreign`의 프리뷰로 승격된다.
- 원문은 이 단계적 진행이 Java 19~21에서 폭발할 가상 스레드 · 패턴 매칭 · 네이티브 상호운용의 토대를 다졌다고 적는다.
- 근거: 「시대적 배경」 · 「Pattern Matching for switch (JEP 420, Second Preview/2차 프리뷰)」 · 「Foreign Function & Memory API (JEP 419, Second Incubator/2차 인큐베이터)」 · 「영향과 의의」
