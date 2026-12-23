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

## 묶음 02 (주제 06 ~ 10) — 2026-12-23

기준: `origin/main` a6b11ef7 · 묶음 01 의 끝 55f9e71f 위에서 · 검사기 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL. 이 다섯 주제에도 `4-study.md` 는 없다(세 파일만 보았다).

돌리지 못한 것: Java 21 실험(`Rec06.java` · `Bayes.java` · `Tails.java` · `Dist.java` · `Queue.java`)은 다시 돌리지 않았다(이 PC 에는 JDK 8 뿐이다). 결정적인 수(일 카운트 · 호출 수 · 이론값 · 공식의 값)는 Python 3.12 로 다시 계산해 대조했고, 시드에 달린 시뮬레이션 값은 이론값 · 표본 오차와 맞는지만 보았다. 실험 기록은 고치지 않았다.

이 묶음에서 새로 연 출처(MCS 는 묶음 01 의 표와 같다):

| 줄임 | 출처 |
|---|---|
| Bose | Bose 외, "On the false-positive rate of Bloom filters" 저자 사본 <https://cglab.ca/~morin/publications/ds/bloom-submitted.pdf> |
| Graham | <https://paulgraham.com/spam.html> |
| Crossref | Crossref 의 서지 · 초록(`api.crossref.org/works/<doi>`) — Axelsson 2000 · Bloom 1970 · Bose 2008 · Breslau 1999 · Little 1961 · Little 2011 |
| Guava | <https://guava.dev/releases/snapshot-jre/api/docs/com/google/common/hash/BloomFilter.html> |
| OpenIntro | <https://www.openintro.org/book/os/> 의 목차 |
| jdk21u | 공식 저장소 `openjdk/jdk21u` 의 `HashMap.java`(묶음 01 에서 받은 것) |
| Paxson | Paxson · Floyd 1995 <https://web.stanford.edu/class/cs244/papers/paxson1995.pdf> |
| Breslau | 저자 페이지의 초록 <http://pages.cs.wisc.edu/~cao/papers/zipf-implications.html> |
| 6.263 | MIT 6.263 Lecture 5 <https://web.mit.edu/6.263/www/l5.pdf> |
| Little 2011 | "Little's Law as Viewed on Its 50th Anniversary" 공개 사본(대학 강의 자료 자리의 PDF) |
| walkccc | CLRS 연습문제 원문을 옮긴 풀이 사이트 <https://walkccc.me/CLRS/>(2차 — 문제 번호와 제목만 대조) |

### 06-recurrences-and-asymptotics

본 것: `2-summary.md` 262줄 · `1-question.md` 18줄 · `3-answer.md` 75줄(전부).

대조해 맞은 것: MCS 식 (14.2) · 정리 14.1.1 · 14.4.2 의 식 (14.21) · 22.3 · 22.4.1(Akra-Bazzi) · 22.4.2 "Two Technical Issues"("the solution to T(n) = 2T(n/2) is either Θ(n) or zero, depending on whether T(1) is zero") · 22.4.4 의 정리 22.4.2(세 경우 — 경우 2 에 log^k 포함 · 경우 3 의 "a g(n/b) < c g(n) for some constant c < 1 and sufficiently large n") · 22.5 의 표와 "Merge Sorting n = 64 items takes a few hundred comparisons, while moving n = 64 disks takes more than 10^19 steps" · "shifting to the variation of Towers of Hanoi increased the last term from +1 to +n, but the solution only doubled" · 경험칙의 "usually" · "most often exponential". walkccc 로 CLRS 문제 7-4 의 제목("Stack depth for quicksort")과 연습문제 4.6-2 의 번호.

다시 계산해 같았던 수: 일 카운트 열두 값(2n² − n · n(log₂n + 1) · log₂n + 1) · 피보나치 호출 수 넷(2·F(n+1) − 1)과 배율 6.8544 → 6.8541 → 6.8541 · 원소 이동 n(n−1)/2 넷 · 30만의 어림(20만의 2.25배 = 10.8 ~ 16.0초) · 4.5×10¹⁰ / (2×10¹⁰ / 4.8 ~ 7.1초) · n / log n 의 층별 일 n/(log n − i) 와 합 Θ(n log log n) · 병합 정렬 n = 64 의 비교 수 321 · 정답 9 의 1 + 2 + … + n/2 = n − 1.

문제 없음.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:86 · 101 · 232 · 260 | 확인하지 못함 | CLRS 3판 4.4 · 4.5 의 본문 서술과 정리 번호 · 문제 7-4 의 본문 | 교재 본문을 열 수 없다(글도 정리 번호에 `[?]`). 문제의 번호와 제목만 2차 자료로 같음을 보았다. 고치지 않음 | 확인하지 못함 |

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 07-probability-and-bayes

본 것: `2-summary.md` 303줄 · `1-question.md` 18줄 · `3-answer.md` 80줄(전부).

대조해 맞은 것: MCS 17.5 · 정의 17.5.2("Pr[ω] ≥ 0 for all ω ∈ S" · 합 1) · 규칙 17.5.3 Sum Rule · 18.3 · 18.4 · 정리 18.4.1 Bayes' Rule · 18.5 · 18.7 · 18.8.2 Pairwise Independence(동전 셋의 "coin 1 matches coin 2" 사건 셋 · 1/4 ≠ 1/8). Crossref 의 Axelsson 초록 "for a reasonable set of assumptions, the false alarm rate is the limiting factor for the performance of an intrusion detection system" · 서지(3(3):186–205 · 2000). Bose 1절 기여 3 "pk is actually a strict lower bound on the false-positive rate for any k ≥ 2" · 결론 "for large enough values of m with small values of k, the difference between pk and the actual false-positive rate is negligible" · 서지(108(4):210–213 · 2008). Bloom 1970 의 서지(CACM 13(7)). Guava "a default expected false positive probability of 3%"(오늘 문서 그대로). Graham "the most interesting fifteen tokens" · "probability of more than .9 of being spam". OpenIntro 목차의 "Chapter 3: Probability".

다시 계산해 같았던 수: 알람 10,980 · PPV 9.02 · 50.00 · 91.67% · 시뮬레이션 표의 비 셋(9788/110142 등) · PPV 의 표본 오차 약 ±0.09%p · m = 958,506 · 117KiB · k = 6.64 · 블룸 표의 켜진 비트 비율 넷과 공식 값 넷 · 실측과의 차이(0.0003 · 0.016 · 0.016 · 0.119%p) · 비회원 100만 개의 표본 오차 ±0.05%p · 나이브 베이즈 0.9979 · 두 번째 탐지기 90.75% · 정답 6 의 약 15배 · 정답 2 의 "기저율 = 1 − 특이도이면 1/2".

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:253 | 이해 | "(1절 그림, 실험 A)" → "(「해결하는 문제」의 그림, 실험 A)" | 정상 쪽 1% 가 진짜 알람의 10배(9,990 대 990)임을 보이는 그림은 「해결하는 문제」에 있다. 「동작·원리」 1절의 그림은 표본 공간이다 | 고침 |
| 2-summary.md:185 | 이해 | "선형이 아니라 k제곱으로 커진다." → "삽입 수에 비례하는 것이 아니라 켜진 비트 비율의 k제곱으로 커진다." | 무엇의 k제곱인지가 빠져 "삽입 수의 k제곱"으로 읽힌다. 식은 (켜진 비율)^k 다(같은 글 260줄과 정답 6 의 0.77^7 / 0.52^7) | 고침 |
| 3-answer.md:63 | 이해 | "k칸이 모두 1일 확률을 k번 곱한다" → "한 칸이 1일 확률을 k번 곱해 k칸이 모두 1일 확률을 얻는다" | 곱하는 것은 한 칸의 확률이다(정리 글 153줄 "칸마다 '1일 확률'을 k번 곱한다") | 고침 |
| 2-summary.md:104 · 167 · 302 | 이해 | "scratchpad/math/07/e07/Bayes.java" → "Bayes.java"(세 곳) | 읽는 이가 갈 수 없는 작업 자리 낱말(묶음 01 과 같은 꼴 — 06 · 10 은 파일 이름만 적는다) | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 6 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 08-expectation-variance-tails

본 것: `2-summary.md` 299줄 · `1-question.md` 18줄 · `3-answer.md` 65줄(전부).

대조해 맞은 것: MCS 따름정리 19.5.3(Linearity of Expectation) · 19.5.3 절의 "Linearity of Expectation and Theorem 19.5.4 do not assume any independence" · 19.5.4 "The Coupon Collector Problem" · 정리 20.1.1(Markov) · 20.2.3(Chebyshev) · 20.3.4(Square Multiple Rule) · 20.3.8(Pairwise Independent Additivity of Variance) · 따름정리 20.4.2("pairwise independent variables with the same mean μ, and the same finite deviation") · 정리 20.5.1("mutually independent random variables such that 0 ≤ Ti ≤ 1 … for all c ≥ 1 … β(c) ::= c ln c − c + 1") · 20.5.3 의 "= e^(−(0.0187…)·500) < 0.0000834". OpenIntro 목차.

다시 계산해 같았던 수: n·H_n 셋(29.29 · 518.74 · 7485.47) · 이항 꼬리의 정확값 셋(0.031012 · 0.000865 · 1.364×10⁻¹⁰ — `fractions` 로) · 마르코프 · 체비셰프 · 체르노프 값 아홉 · 로그정규의 평균 32.97 · p99 204.80 · 평균보다 느린 비율 30.85% · 마르코프 0.161 · 공통 원인 5.0025×10⁻⁴(곱의 500배) · β(1.2) = 0.018786 과 6.9×10⁻⁹ · (1 − 1/1000)^1000 = 0.3677.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:279 | 질문정답 | "분산의 덧셈은 (쌍별) 독립이 필요하다." → "분산의 덧셈은 무상관(쌍별 공분산 0)이면 성립하고, (쌍별) 독립은 그 충분조건이다." | 정답 2("무상관이면 성립한다. 쌍별 독립은 그 충분조건이다")와 어긋났다. 일반식의 공분산 항이 0 이면 되므로 독립은 필요조건이 아니다(MCS 정리 20.3.8 은 충분조건을 말한다). 쌍별 공분산 0 도 변수가 셋 이상이면 필요조건이 아니라 충분조건이다(아래 줄의 반례) | 고침 |
| 2-summary.md:109 | 사실 | "분산의 덧셈에는 무상관(쌍별 공분산 0)이 필요하다." → "두 변수의 분산을 그냥 더하려면 무상관(공분산 0)이어야 한다. 변수가 여럿이면 쌍별 공분산이 모두 0이면 된다." | 두 변수에서만 필요조건이다. 셋 이상이면 공분산의 합만 0 이면 된다 — 독립인 ±1 동전 A · B · C 로 X = A, Y = A + B, Z = C − B 를 두면 공분산이 1 · 0 · −1 인데 Var[X+Y+Z] = 5 = 1 + 2 + 2 다(직접 계산) | 고침 |
| 2-summary.md:94 | 질문정답 | "p99는 평균의 1.5~2.3배다." → "p99는 평균의 약 1.6~2.2배다." | 표의 값으로 66/29.4 = 2.24 · 916/517.3 = 1.77 · 11664/7501.1 = 1.55. 정답 4 는 "약 2.2, 1.8, 1.6배"라 적는다 | 고침 |
| 2-summary.md:93 | 이해 | "평균이 n·H_n과 0.3% 안으로 맞는다" → "평균이 n·H_n과 표의 값으로 0.4% 안에서 맞는다" | 표의 값으로 29.4 대 29.3 은 0.34% 차이다(나머지 둘은 0.27% · 0.21%). 관찰의 수가 출력보다 좁았다 | 고침 |
| 2-summary.md:79 · 298 | 이해 | "scratchpad/math/07/e08/Tails.java" → "Tails.java"(두 곳) | 작업 자리 낱말 | 고침 |
| 2-summary.md:47 · 60 · 210 · 293 | 확인하지 못함 | CLRS 3판 5.2 · 11.2 의 서술(지시 확률 변수 · 단순 균등 해싱의 정의에 독립이 든다) | 교재 본문을 열 수 없다(글도 "장 단위 인용 · 본문 미대조"). 고치지 않음 | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 2 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 09-common-distributions

본 것: `2-summary.md` 326줄 · `1-question.md` 18줄 · `3-answer.md` 68줄(전부).

대조해 맞은 것: jdk21u `HashMap.java` 주석("a parameter of about 0.5 on average for the default resizing threshold of 0.75, although with a large variance because of resizing granularity" · "8: 0.00000006" · "tree bins are rarely used") · `putVal` 의 `binCount >= TREEIFY_THRESHOLD - 1` · `MIN_TREEIFY_CAPACITY = 64`. Paxson 머리의 "Poisson processes are valid only for modeling the arrival of user sessions (TELNET connections, FTP control connections)" · "well-modeled as Poisson with fixed hourly rates" · 서지(3(3) · 226쪽부터 · 1995-06). Breslau 초록 "does not follow Zipf's law precisely, but instead follows a Zipf-like distribution" · 서지(126–134 vol.1 · 1999). OpenIntro 목차의 4장.

다시 계산해 같았던 수: 이항(524,288 · 2⁻²⁰) 대 포아송(0.5) 표의 여섯 값 · 포아송(0.5) 의 k = 0 ~ 8 아홉 값 · 포아송(100) 의 p99 = 124 · p99.9 = 132 · P(X > 124) = 0.877%(실측 0.89%와 맞는다) · 버스트 분산 22,600 · 로그정규 표준편차 43.22 와 133.5ms · 1.53배 · H(10⁵, 1) = 12.090 과 8.27% · 4.1% · 2.8% · H(10⁵, 0.8) 의 2.19% · 상위 k 확률 합 여섯(61.91 · 75.22 · 80.96 · 33.95 · 50.54 · 59.50) · 0.7⁵ = 0.1681 · 65.7% · 76.0% · 97.3% · 균등분포의 ±1σ 57.7%.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:69 · 325 | 이해 | "scratchpad/math/07/e09/Dist.java" → "Dist.java"(두 곳) | 작업 자리 낱말 | 고침 |

문장 다듬기: 0줄. Breslau 의 본문은 글이 스스로 "대조하지 않았다"고 적은 그대로다(초록과 서지만 대조).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 10-queueing-and-littles-law

본 것: `2-summary.md` 343줄 · `1-question.md` 18줄 · `3-answer.md` 75줄(전부).

대조해 맞은 것: Crossref 의 Little 1961 초록 "if the three means are finite and the corresponding stochastic processes strictly stationary, and, if the arrival process is metrically transitive with nonzero mean, then L = λW" · 서지(9(3):383–387). Little 2011 의 3.1.1 "Little's Law (sample path version): Theorem. If limits λ and W exist and are finite, L exists and is finite, and L = λW" · 2절(유한 구간 — "LL.1 holds under nonstationary conditions") · 서지(59(3):536–549) · Stidham 1974 "A last word on L = λW". 6.263 L5 의 M/M/1 쪽 "Independent identically distributed (IID) service times" · "Interarrival times and service times are independent". 같은 저장소의 `reliability/22`(600 → 1,500/s 에서 p99 2배 · 한계 초과에서 약 20배) · `reliability/21`(N = 64 행 66.20 대 63.99).

다시 계산해 같았던 수: M/M/1 표의 스무 값 · 시뮬레이션의 벗어남 −1.9% ~ +6.0% · H2 의 E[S²] = 6.5 · Cs² = 5.5 · P-K 2 · 4 · 13 · Erlang C(10, 8) = 0.4092 와 Wq 0.2046 · 풀 크기 표의 일곱 줄(대기 확률 · 평균 대기) · `poolSize(1000, 0.2, 0.001)` = 221(c = 220 → 1.09 ms · 221 → 0.91 ms) · 3.982 / 0.203 = 19.6배.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:29 | 낡음 | "원고 §2 식당 예의 '초당 2명 × 30분 = 60명'은 단위가 어긋났다. 분당 2명 × 30분이면 평균 60명이고, … 또 '항상 60명'이 아니라 **평균** 60명이다" → "원고 §2 식당 예는 손님이 분당 2명 들어오고 평균 30분 머물면 평균 60명이 앉아 있다는 계산이다. 도착률과 체류 시간의 단위를 맞춰야 한다 — 초당 2명이면 2 × 1,800초 = 평균 3,600명이다. 그리고 60명은 어느 순간에나 있는 수가 아니라 **평균**이다" | 원고 `systems/server-design/01-scaling-principles.md` 가 이 글보다 하루 뒤(2026-10-08 커밋 03c58a44)에 고쳐져 지금은 "분당 2명 … 평균 60명이 앉아 있다(2명/분 × 30분)"라 적는다. 글이 지적한 문장이 원고에 더는 없다 | 고침 |
| 2-summary.md:210 | 낡음 | "원고 §2의 'L = 1000 × 0.2 = 200 → 워커 스레드가 200개 필요'는 **평균 동시 처리 수**다. … 원고의 '또는 비동기로 200건 동시 진행'도 같은 여유가 필요하다." → "원고 §2의 'L = 1000 × 0.2 = 200'은 **평균 동시 처리 수**다. … 그래서 원고도 '200개 + 여유분'이라 적는다. 비동기로 동시에 진행할 때도 같은 여유가 필요하다." | 원고의 지금 문장은 "워커 스레드는 200개 + 여유분 필요 (또는 비동기로 200건 + 여유분 동시 진행)"이다. 따옴표로 옮긴 두 문장이 원고에 더는 없다 | 고침 |
| 2-summary.md:326 | 낡음 | "원고 §2의 '200개 필요'는 평균이라는 점을 4절 참고에 적었다" → "원고 §2의 200은 평균 동시 처리 수이고 여유분이 따로 든다는 점을 4절 참고에 적었다" | 위와 같음 | 고침 |
| 3-answer.md:60 | 낡음 | "원고 §2의 '200개 필요'는 평균값이다." → "원고 §2의 200은 평균 동시 처리 수다(원고도 '200개 + 여유분'이라 적는다)." | 위와 같음 | 고침 |
| 2-summary.md:22 ~ 23 | 구조 | 제안: "똑같은 구조다.\" 바로 뒤에 "실무 예:"가 와서 무엇이 똑같은지를 말하는 문장이 없다(다른 주제는 그 사이에 한 문장이 있다). "서버·풀도 노는 시간을 저축하지 못하고 몰려온 순간에 줄이 생긴다" 같은 다리 문장을 한 줄 넣는 안 | 06 ~ 09 의 같은 자리와 견줌 | 제안 |
| 2-summary.md:74 · 151 · 340 · 341 | 확인하지 못함 | Harchol-Balter 의 부 구성과 Kleinrock 1권에서 M/M/1 · P-K 가 실린 장 | 책 본문을 열 수 없다(출판사 목차 쪽은 받았으나 목차 글을 뽑지 못했다 · 글도 `[?]`). 고치지 않음 | 확인하지 못함 |

문장 다듬기: 0줄. 근거 목록의 Little 1961 줄은 "원문은 열지 못했다 — 2011 회고로 대조"라 적혀 있는데, 조건 문장은 Crossref 의 초록으로도 같음을 보았다(줄은 그대로 두었다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 4 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 02 의 합

- 본 줄 수 1,986(다섯 주제의 세 파일).
- 고침: 사실 1 · 질문정답 2 · 낡음 4 · 이해 11 · 문장 0. 구조 제안 1 · 확인하지 못함 3. 질문의 글은 고치지 않았다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변화 없음 · 질문과 정답의 번호 수 같음(다섯 주제 모두 9) · 파일 목록 같음.
- 검사: 검사기 테스트 335 OK · 동기화 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL · 영역 표 생성기 `--check` 통과.

### 다음 묶음이 알아야 할 것(묶음 02 뒤)

- 06 ~ 10 에서도 MCS 의 번호와 계산된 수는 전부 맞았다. 고칠 것은 수가 아니라 글 사이의 가리킴에서 나왔다 — 다른 글(원고 · 다른 영역)을 따옴표로 옮겨 "틀렸다"고 적은 문장은 그 글의 지금 판을 열어 본다(10 의 넷이 이 꼴이었다).
- 실험 코드 머리 주석과 "실험 목록"의 `scratchpad/math/…` 경로가 07 ~ 09 에 있었다 — 11 부터도 같은 날 쓴 글이면 남아 있을 수 있다(파일 이름만 남긴다).
- 「핵심 문장」의 한 줄 요약이 본문 · 정답보다 세게 적힌 곳(08 의 "독립이 필요하다")과, 관찰 줄의 배율 · 오차 범위가 표의 값과 조금 어긋난 곳을 표의 값으로 다시 나눠 본다.
