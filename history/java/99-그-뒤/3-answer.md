# history/java/99-그-뒤 — 정답

## 정답

### 1. 정식 넷은 새로 왔고, 다섯은 한 차수씩만 올랐다

- 27의 정식 넷(JEP 523 · 527 · 534 · 536) 가운데 하나도 26의 프리뷰 목록에서 올라온 것이 아니다.
- 26에서 프리뷰 · 인큐베이터였던 다섯은 다섯 다 그대로 프리뷰 · 인큐베이터로 한 차수씩만 올라갔다 — Lazy Constants 3차 프리뷰(531), 원시 타입 패턴 5차 프리뷰(532), 구조적 동시성 7차 프리뷰(533), Vector API 12차 인큐베이터(537), PEM Encodings 3차 프리뷰(538).
- 이 편은 그 차수를 JEP 제목의 괄호 표기(**Third Preview** 등) 그대로 옮긴다.
- 근거: 「JDK 27 의 JEP 9개 — 정식 4 / 프리뷰·인큐베이터 5」

### 2. 코드는 그대로, 범위는 TLS 1.3 · `javax.net.ssl` 까지

- 하이브리드 키 교환은 양자 내성 알고리즘과 기존 알고리즘을 함께 써서 키를 교환하는 방식이다 — JEP 527의 셋은 ML-KEM(양자 내성)과 기존 ECDHE를 결합한 것이다(X25519MLKEM768 · SecP256r1MLKEM768 · SecP384r1MLKEM1024).
- 기본 선호 방식이 X25519MLKEM768로 바뀌므로, `javax.net.ssl` API를 쓰는 애플리케이션은 코드를 고칠 필요가 없다.
- 적용 범위는 좁다 — JEP의 Non-Goals가 `javax.net.ssl` 밖의 API와 TLS 1.3 밖의 버전은 대상이 아니라고 적는다.
- 근거: 「정식 ① 포스트 양자 하이브리드 키 교환 (JEP 527)」

### 3. 성능이 아니라 고르는 규칙이 바뀌었다

- JDK 9의 JEP 248 이래 G1은 서버 환경에서만 기본이었고, CPU가 하나이거나 물리 메모리가 1792MB 미만인 자원이 빠듯한 환경에서는 JVM이 Serial 컬렉터를 골랐다.
- JEP 523은 그 특례를 없앴다 — 명령줄에 GC를 지정하지 않으면 HotSpot JVM은 늘 G1을 고른다.
- 조건은 전에 Serial이 선택되던 상황에서 처리량 · 지연 · 메모리 사용량 · 시작 시간이 크게 나빠지지 않아야 한다는 것이다("should not degrade significantly").
- 26의 JEP 522는 G1의 처리량을 개선한 것이고, 27의 JEP 523은 기본값 선택 규칙을 바꾼 것이다 — 다른 이야기다.
- 근거: 「정식 ③ G1 이 모든 환경의 기본 GC (JEP 523)」

### 4. 목록이 닫힌 것과 판이 나온 것은 다르다

- JDK 28은 2026-12-03 에 Rampdown Phase One에 들어가 기능 목록이 닫혔다 — 더 이상 JEP이 대상으로 오르지 않는다.
- 그러나 JDK 28은 2026-12-10 기준 아직 나오지 않았다 — GA는 2027-03-09 예정이다.
- 그래서 `Closed / Delivered` 가 붙은 535 · 541도 JDK 28이 나오기 전이라 2026-12-10 기준 아직 출시된 기능이 아니다.
- 이 편은 상태 표기를 해석하지 않고 옮긴다 — `Closed / Delivered` 는 JEP 1에 정의가 없어 뜻을 적지 않는다.
- 근거: 「2026-09-20 뒤 — JDK 28 의 기능 목록이 닫혔다 (2026-12-03)」

### 5. 제안과 확정을 갈랐고, 확정은 그 뒤에 왔다

- JEP 543은 처음으로 정식화를 제안했다 — "We here propose to finalize Structured Concurrency in JDK 28, without further change."
- 그러나 2026-09-20 에는 Status가 `Candidate` 였고, JDK 28 프로젝트 페이지의 대상 JEP 목록(2026-08-27 갱신분)에 올라 있지 않았다 — 그래서 첫 판은 "정식이 된다"가 아니라 그렇게 하자는 제안이 올라왔다고 적었다. `Candidate` 는 대상 확정이 아니라 빠질 수 있다.
- 2026-12-10 에는 Status가 `Integrated`, Release가 28이고, 2026-12-03 에 닫힌 JDK 28 목록에 올라 있다.
- 제안 문장대로 7차 프리뷰(JEP 533)의 API를 바꾸지 않고 정식으로 하겠다는 것이다 — 7차에서도 API가 또 손질되었고(`R_X` · 새 정적 `open` 등), 그 7차의 모양이 그대로 정식이 된다.
- 근거: 「구조적 동시성 — 7차 프리뷰, 그리고 처음으로 「정식화 제안」이 나왔다」

### 6. 방향은 적혀 있지만 시점은 없다

- JDK 28에서 JEP 401(Value Objects)은 프리뷰로 목록에 올랐지만, Vector API는 프리뷰가 아니라 JEP 548 · 13차 인큐베이터다.
- JEP 537은 Vector API가 Valhalla의 필요한 기능이 프리뷰로 제공될 때까지 인큐베이트한다고 적고, JEP 548은 그 조건을 Valhalla의 필요한 프리뷰 기능을 "채택할(adopt)" 때까지로 적는다.
- 그 조건이 풀리면 인큐베이터에서 프리뷰로 올린다 — 정식이 아니다.
- JEP 537은 JEP 401을 가리키지만(벡터 클래스를 값 클래스로 선언할 것을 기대한다), 537도 548도 프리뷰로 올릴 릴리스 번호를 적지 않는다 — 그래서 이 편은 "다음엔 Vector API가 프리뷰가 된다"고 쓰지 않는다.
- 근거: 「Vector API — 왜 12차까지 인큐베이터인가」

### 7. 찾지 못한 것과 없는 것은 다르다

- 확인한 것: JEP 색인에서 JEP 465는 `Closed / Withdrawn` 이고 Release 칸이 없으며, 2026-12-10 에는 제목이 `String Templates (Preview Removed)` 로 바뀌어 `Withdrawn JEPs` 절에 있다.
- 확인한 것: 색인 전문에서 `String Template` 은 430 · 459 · 465 세 행에만 나오고 `interpolat` 은 0회다 — 후속 JEP을 찾지 못했다.
- 확인하지 못한 것: 제목이 왜 바뀌었는지는 페이지에 적혀 있지 않아 확인하지 못했고, 설계 논의가 메일링 리스트에서 계속되는지는 이 조사 범위에서 판단하지 않았다.
- 그러니 이 편이 말할 수 있는 것은 "후속 JEP을 확인하지 못했다"까지이고, "다시는 나오지 않는다"는 이 편의 근거로 말할 수 없다.
- 근거: 「String Templates — 여전히 철회 상태, 후속 JEP 을 확인하지 못했다」

### 8. 바뀔 수 있다고 스스로 적은, 한 벤더의 예정

- Oracle의 Java SE 지원 로드맵("Updated October 20, 2026")은 `27 (non-LTS)` · `28 (non-LTS)` · `29 (LTS)` 를 적고, 29의 GA를 September 2027로 적는다.
- 그러나 세 행 모두 별표(`***`)가 붙어 있고, 각주는 "LTS/non-LTS designation and dates are subject to change." 다 — 바뀔 수 있다고 스스로 적은 예정이다.
- OpenJDK의 JDK 27 · 28 · 29 프로젝트 페이지는 LTS를 적지 않는다 — LTS 지정은 벤더의 지원 정책이라, 이 근거는 Oracle 한 곳의 것이다.
- 근거: 「LTS」

### 9. 하나는 바꿀 것 없이 정식으로, 하나는 다음 JEP조차 없다

- PEM Encodings: JEP 542는 제목에 프리뷰 표기가 없고, "We here propose to finalize the API without further change."라고 적는다. Status는 `Completed`, Release는 28이며 2026-12-03 에 닫힌 JDK 28 목록에 들어 있다(이력 470 → 524 → 538 → 정식).
- 원시 타입 패턴: 27의 JEP 532는 "We here propose to preview it for a fifth time, without change."이고, JDK 28의 기능 목록(12개)에는 이 기능이 없다.
- 원시 타입 패턴에 대한 근거는 색인이다 — JEP 색인에서 `Primitive Types in Patterns` 는 455 · 488 · 507 · 530 · 532 다섯 행에만 나오고 다섯 다 `Delivered` 절에 있다 — `In-flight` · `Submitted` · `Draft` 절에 6차 프리뷰나 정식화 JEP이 없다.
- JDK 28 목록이 2026-12-03 에 닫혔으므로, JDK 28에는 이 기능이 프리뷰로도 들어가지 않는다.
- 근거: 「PEM Encodings — 2026-09-20 에 다섯 중 정식화 JEP 이 `Completed` 인 것은 이것뿐이었다」 · 「원시 타입 패턴 — 5차, 변경 없음」 · 「2026-09-20 뒤 — JDK 28 의 기능 목록이 닫혔다 (2026-12-03)」
