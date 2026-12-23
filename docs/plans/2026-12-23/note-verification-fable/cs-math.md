# cs/math — 학습 글 검증 기록

- 무엇을: `cs/math/` 주제의 정리 글 · 질문 · 정답(`4-study.md` 는 이 영역의 01 ~ 05 에 없다)을 끝까지 읽고 사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장을 보았다.
- 어떻게: 글이 근거로 든 1차 출처를 직접 받아 절 · 식 · 정리 번호와 인용 문장을 글자로 대조했고, 계산으로 확인되는 수는 다시 계산했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 고치는 범위: 제목 · 질문 번호와 수 · 파일 이름은 그대로 두고, 틀린 사실 · 글 사이의 어긋남 · 뜻이 통하지 않는 문장만 고쳤다. 구조는 제안으로만 남긴다.

## 묶음 01 (주제 01 ~ 05) — 2026-12-23

기준: `origin/main` a6b11ef7 · 검사기 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL.

돌리지 못한 것: Java 21 실험(`Logic.java` · `Npe.java` · `Inv.java` · `Wrap.java` · `Rel.java` · `Near.java` · `Graph04.java` · `Dead.java` · `Birthday05.java`)과 gcc · git 실험은 다시 돌리지 않았다(이 PC 에는 JDK 8 뿐이다). 출력의 수는 손 계산과 논리로 대조했고 실험 기록은 고치지 않았다.

이 묶음에서 연 출처(아래 표의 "근거"가 가리킨다):

| 줄임 | 출처 |
|---|---|
| MCS | Lehman · Leighton · Meyer, *Mathematics for Computer Science*, 2018-06-06 판 <https://courses.csail.mit.edu/6.042/spring18/mcs.pdf> |
| JLS 21 | <https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html> · <https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html> |
| jdk21u | 공식 저장소 `openjdk/jdk21u` 의 `Stream.java` · `Object.java` · `Comparator.java` · `HashMap.java` · `BigDecimal.java` · `Record.java` |
| JEP 358 | <https://openjdk.org/jeps/358> |
| Surefire | <https://maven.apache.org/surefire/maven-surefire-plugin/test-mojo.html> |
| Gradle | <https://docs.gradle.org/current/dsl/org.gradle.api.tasks.testing.Test.html> |
| N1570 | C11 초안 N1570 의 HTML 판 <https://port70.net/~nsz/c/c11/n1570.html> |
| Boot 2.6 | <https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-2.6-Release-Notes> |
| Snowflake | 공식 저장소 `twitter-archive/snowflake` 의 `snowflake-2010` 가지 `README.mkd` |
| git-config | <https://git-scm.com/docs/git-config> |
| RFC 9562 | <https://www.rfc-editor.org/rfc/rfc9562.txt> |
| F-S | Flajolet · Sedgewick, *Analytic Combinatorics* 저자 공개 PDF <https://algo.inria.fr/flajolet/Publications/book.pdf> |

### 01-propositional-logic

본 것: `2-summary.md` 290줄 · `1-question.md` 18줄 · `3-answer.md` 76줄(전부).

대조해 맞은 것: MCS 3.1.3(IMPLIES · "False Hypotheses") · 3.2.1("Expressions whose truth values always match are called equivalent") · 3.3.1(대우 · 역) · 3.3.2("F and G are equivalent precisely when the statement (F IFF G) is valid") · 3.4.1(정리 3.4.1 정규형) · 3.4.2("with just 30 variables, that's already over a billion lines") · 식 (3.14) · (3.15) · 3.5 · 3.6.5 식 (3.22). JLS 21 §15.22.2 · §15.23 · §15.24 의 문법 줄 `ConditionalOrExpression || ConditionalAndExpression`. jdk21u `Stream.java` 의 "If the stream is empty then true is returned and the predicate is not evaluated" · "vacuously satisfied". JEP 358 의 "the variable name if a local variable table is available, otherwise `<parameter i>`". 실험 2 의 반례 수(2/8 · 4/8)와 첫 반례, SQL 실험의 행 목록은 손으로 다시 따져 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:105 | 질문정답 | "전수 검사로 충분하다(아래 실험)." → 뒤에 "변수가 수십 개로 늘거나 조건이 숫자 범위·문자열을 담으면 조합을 다 적을 수 없다. 그때는 SAT 풀이 도구(숫자·문자열 조건이면 그 확장인 SMT 솔버)나 속성 기반 테스트(…)로 간다."를 덧붙임 | 질문 8 이 "한계"를 묻는데 정답 8 의 한계(숫자 범위 · 문자열)가 정리 글에 없었다. SAT 는 참·거짓 변수만 다루므로(MCS 3.5) 숫자 · 문자열은 SMT 로 적어 정답 8 과 맞춤(SMT-LIB 의 이론 목록 <https://smt-lib.org/theories.shtml>) | 고침 |
| 3-answer.md:70 | 이해 | "SAT/SMT 솔버나" → "SAT 풀이 도구(숫자·문자열 조건까지 다루는 확장이 SMT 솔버다)나" | SMT 가 풀이 없이 한 번만 나왔다 | 고침 |
| 2-summary.md:238 | 이해 | "도움말 NPE 메시지(JEP 358)" → "무엇이 null인지 알려 주는 NPE 메시지(Helpful NullPointerExceptions, JEP 358)" | JEP 358 의 제목 "Helpful NullPointerExceptions"의 직역이 "도움말"(help 문서)로 읽힌다 | 고침 |
| 3-answer.md:75 | 이해 | "도움말 NPE(JEP 358)는" → "무엇이 null인지 알려 주는 NPE 메시지(Helpful NullPointerExceptions, JEP 358)는" | 위와 같음 | 고침 |

문장 다듬기: 2줄. 대표 — `2-summary.md:24` "`required`가 비자 누구나 통과한다" → "`required`가 비어서 누구나 통과한다" · `2-summary.md:233` "허용 조건을 양(긍정)의 식으로 쓴다" → "허용 조건을 부정 없는 식으로 쓴다".

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 02-induction-and-invariants

본 것: `2-summary.md` 289줄 · `1-question.md` 19줄 · `3-answer.md` 71줄(전부).

대조해 맞은 것: MCS 5.1 · 5.2 · 6.1 · 6.2.2("Statement of the Invariant Principle") · 정의 6.2.4 · 6.2.5 · 6.3("Floyd distinguished two required properties") · 정리 6.3.2 · 6.3.3 절의 "the existence of a weakly decreasing derived variable does not guarantee…". JLS 21 §14.10 "If the assertion is disabled, execution of the assertion has no effect whatsoever". Surefire `enableAssertions` "Default: true" · Gradle `enableAssertions` "Default with java plugin: true"(오늘 문서 그대로). N1570 §6.5p5 · §6.2.5p9. 실험의 수(3,973 − 2,230 = 1,743 · `[3,1,4,1,5]` 의 14 와 9 · `unsigned` 7번째 반복의 4294967293 · `byte` 1000회 뒤 −24)는 다시 계산해 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:161 | 이해 | "그러면 루프 조건이 거짓이 될 수 없다." → "그래서 `i >= 0`처럼 그 타입의 범위 전체에서 참인 루프 조건은 거짓이 될 수 없다." | 넘어간다고 해서 어느 루프 조건이든 참으로 남는 것은 아니다 — 아래 세 예(`i >= 0` · `b < 128` · `i <= Integer.MAX_VALUE`)는 모두 타입의 범위 전체에서 참인 조건이다 | 고침 |
| 2-summary.md:236 | 이해 | "테스트 데이터가 1건이면 0이 나와 잡히지 않을 수 있다." → "테스트 데이터가 0건이거나 마지막 값이 0이면 차이가 0이라 잡히지 않는다." | 1건이면 합이 0 으로 나와 기대값과 어긋나므로 오히려 잡힌다. 잡히지 않는 것은 차이가 0 인 때다(정답 6: "n = 0이면 … 합 0도 맞다") | 고침 |
| 2-summary.md:57 · 281 | 확인하지 못함 | CLRS 3판 2.1 의 세 성질 서술 | 교재 본문을 열 수 없다(글도 "본문 미열람"이라 적었다). 고치지 않음 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 03-sets-relations-orders

본 것: `2-summary.md` 277줄 · `1-question.md` 18줄 · `3-answer.md` 68줄(전부).

대조해 맞은 것: MCS 정의 4.4.1 · 4.4.2 · 문제 4.16(역관계의 성질 표) · 정리 10.5.4 · 정의 10.6.7 · 정리 10.6.8 · 정의 10.6.9 · 10.6.12 · 10.6.13 · 10.8.1 · 10.10.1 · 10.10.3 · 정리 10.10.4 · 문제 10.58 · 10.11("A relation R: A → A is the same as a digraph with vertices A" · 비대칭과 반대칭의 그림 풀이). jdk21u `Object.java`("implements an equivalence relation" · "partitions the elements … into equivalence classes") · `Comparator.java`("consistent with equals") · `HashMap.java` 의 `key.equals(k)` 방향(`getNode` · `putVal`) · `BigDecimal.java`("natural ordering that is inconsistent with equals") · `Record.java`. `TreeSet` 넣는 차례에 따른 결과 · `Near.java` 표와 정답 9 의 수(170 ~ 174 · 0회 · 최대 1.41)는 서로 맞는다.

문제 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:214 · 268 | 확인하지 못함 | *Effective Java* 3판 Item 10 의 `Point` / `ColorPoint` 예 | 책 본문을 열 수 없다(글도 "본문 미대조"라 적었다). 고치지 않음 | 확인하지 못함 |

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 04-graph-theory-basics

본 것: `2-summary.md` 291줄 · `1-question.md` 18줄 · `3-answer.md` 70줄(전부).

대조해 맞은 것: MCS 10.1(tail · head) · 보조정리 10.1.2 · 12.2.1("We refer to Lemma 12.2.1 as the Handshaking Lemma") · 정의 10.5.1 · 10.5.2 · 10.5.3(minimal) · 정리 10.5.4 · 10.5.2 절의 "all the tasks take the same amount of time" · 정리 10.5.8 · 따름정리 10.5.9 · 보조정리 12.11.3 · 정리 12.11.4 의 네 조건 · 정리 12.11.6 의 세 조건(정답 3 의 "사이클 없음 + |V| = |E| + 1"은 (2)). Boot 2.6 의 "Circular references between beans are now prohibited by default … strongly encouraged to update your configuration to break the dependency cycle … `spring.main.allow-circular-references` … This will restore 2.5's behaviour"(오늘 문서 그대로). 사이클을 더한 그래프의 Kahn 결과(2/5 · 남은 셋)는 손으로 따라가 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:5 | 이해 | "빈 의존성 주입 컨테이너, 빌드 도구, …" → "의존성 주입 컨테이너의 빈(bean), 빌드 도구, …" | "빈"이 "비어 있는"으로 읽혀 뜻이 통하지 않는다 | 고침 |
| 2-summary.md:135 | 이해 | "`Graph04.java` 핵심(전체는 scratchpad `math/04/Graph04.java`):" → "`Graph04.java` 핵심:" | 읽는 이가 갈 수 없는 작업 자리를 가리킨다(다른 주제의 실험 머리와 같은 꼴로) | 고침 |
| 2-summary.md:237 | 이해 | "남은 목록에 사이클과 무관한 정점이 섞일 수 있다." → "남은 목록에 사이클 위에 있지 않은 정점(사이클 뒤에 매달린 정점)이 섞일 수 있다." | 남는 정점은 사이클에 걸려 진입 차수가 0 이 되지 못한 것이라 "무관"하지 않다 — 같은 글 6절 그림의 "사이클 + 사이클 뒤에 매달린 정점"과 맞춤 | 고침 |
| 2-summary.md:257 | 질문정답 | "(전순서를 따르면 간선이 한 방향뿐)" → "(정한 순서로만 잡으면 대기 사슬을 따라 기다리는 락의 순번이 계속 커지므로 한 바퀴 돌아올 수 없다)" | 대기 그래프의 간선은 스레드 사이에 있어 "한 방향뿐"이 성립하지 않는다. 정답 9 의 논증(순번이 계속 커져야 해 모순)과 맞춤 | 고침 |
| 2-summary.md:81 · 130 · 285 | 확인하지 못함 | CLRS 3판 Lemma 22.11 · 22.5 의 응축 그래프 · 부록 B 의 절 번호 | 교재 본문을 열 수 없다(글도 `[?]` 와 2차 확인 경로를 적었다). 고치지 않음 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 05-counting-and-birthday-bound

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 70줄(전부).

대조해 맞은 것: MCS 15.2 · 15.4 · 15.5 · Rule 15.8.1 · 15.8.2 · 17.4 의 식 (17.5) · (17.7) · "1 − x < e^(−x)" · Birthday Principle 과 해시 테이블 대목. Snowflake README "time - 41 bits (… gives us 69 years)" · "10 bits - gives us up to 1024 machines" · "12 bits - rolls over every 4096 per machine". git-config `core.abbrev` "hopefully is enough for abbreviated object names to stay unique for some time … The minimum length is 4"(오늘 문서 그대로). RFC 9562 §5.4(122 bits) · §5.7(`unix_ts_ms` 48-bit) · §6.7(Collision Resistance). F-S Example II.10 식 (28) "E(B) = √(πr/2) + 2/3 + O(r^(−1/2))"와 각주의 Knuth 1.2.11.3.

다시 계산해 같았던 수(Python 3.12.3 · SQLite 3.45.1): N=365 표의 세 줄 · N=2^32 표의 네 줄 · 32비트 실험 줄의 exact · expected · 50% 의 k(77,162.7) · `k for P=1e-6` 네 줄 · 2^41 ms = 69.7년 · C(2000,2)/65536 = 30.5 · C(4096,2) = 8,386,560 · 필요한 비트 58.8 · 78.7 · 98.7 · √(πN/2) = 82,137 · 다섯 시드 평균 74,679 · hex 7자리의 0.19쌍 · sqlite 첫 실패 지점 다섯(61,451 · 101,404 · 47,563 · 102,983 · 59,993 — 그대로 재현).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:39 | 질문정답 | "위 한계도 아니다(합집합 한계 0.6932보다 작을 뿐, 한계로 증명된 식이 아니다)." → "위 한계도 아니다(정리 글 표의 k=57에서는 0.9883으로 정확값 0.9901보다 작다)." | "증명되지 않았다"는 위 한계가 아니라는 근거가 못 된다. 정리 글의 N=365 표 k=57 줄이 반례다(다시 계산: 0.9883 < 0.9901) | 고침 |
| 2-summary.md:100 | 이해 | "작은 N에서 정확값보다 커질 수 있다(… k=23: 0.5155 > 0.5073)." → "작은 N에서 정확값보다 클 때도 작을 때도 있다(… k=23: 0.5155 > 0.5073, k=57: 0.9883 < 0.9901)." | "위·아래 한계 어느 쪽도 아니다"라 해 놓고 큰 쪽의 예만 들었다 | 고침 |
| 2-summary.md:295 | 이해 | "확인(scratchpad 임시 저장소)." → "확인(임시 저장소)." | 풀이 없는 작업 자리 낱말 | 고침 |
| 2-summary.md:286 | 확인하지 못함 | CLRS 3판 5.4 의 생일 역설 소절 | 교재 본문을 열 수 없다(글도 `[?]`). 고치지 않음 | 확인하지 못함 |

문장 다듬기: 1줄. 대표 — `2-summary.md:133` "다른 시드 범위는 글에)" → "다른 시드의 값은 일부만 출력 아래 관찰에)"(관찰에는 32비트 77,163개 · 48비트 · 64비트의 값만 있다).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 묶음 01 의 합

- 본 줄 수 1,888(다섯 주제의 세 파일).
- 고침: 사실 0 · 질문정답 3 · 낡음 0 · 이해 10 · 문장 3. 구조 제안 0 · 확인하지 못함 4. 질문의 글은 고치지 않았다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변화 없음 · 질문과 정답의 번호 수 같음(9 · 10 · 9 · 9 · 9) · 파일 목록 같음.
- 검사: 검사기 테스트 335 OK · 동기화 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL · 영역 표 생성기 `--check` 통과.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 MCS 의 절 · 정의 · 정리 번호를 촘촘히 달았고 01 ~ 05 에서는 전부 맞았다. 번호 대조는 PDF 를 글자로 뽑아 `Definition N.N.N` · `Theorem N.N.N` 을 찾으면 빠르다. 계산으로 나온 수는 작은 스크립트로 다시 계산하면 전부 확인된다.
- 되풀이된 결함의 꼴: 한 문장의 일반화가 넓거나 근거가 못 되는 풀이(예만 한쪽 · "증명되지 않았으니 아니다") · 정답에만 있는 답 · "scratchpad" 같은 작업 자리 낱말 · 직역 낱말.
- CLRS · *Effective Java* 의 인용은 본문을 열 수 없어 "확인하지 못함"으로 남는다(글이 이미 `[?]` 나 "본문 미열람"으로 적어 두었다).
