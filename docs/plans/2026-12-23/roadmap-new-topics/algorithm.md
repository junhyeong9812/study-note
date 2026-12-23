# 로드맵의 새 주제 — algorithm 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 37-automata-and-chomsky-hierarchy — 오토마타와 촘스키 계층 (2026-12-24)

### 범위

- 기계의 기억 장치로 본 사다리(유한 오토마타 → 푸시다운 오토마타 → 선형 유계 오토마타 → 튜링 기계), 칸을 가르는 증명(비둘기집 · 정규 언어와 문맥 자유 언어의 펌핑 보조정리 · 닫힘 성질), 문법의 네 유형(Type 0~3), 칸마다 결정 가능한 질문(소속 · 공집합 · 전체 · 동치), 실무의 적용(형식이 어느 칸인지 정하기 · 역참조가 든 "정규식" · 가장 약한 충분한 형식 고르기).
- 읽는 자리는 39 뒤, 40 앞이다. 폴더 번호는 37이라 커리큘럼의 3.6 소절에서 39 앞줄에 두고 요지 칸에 읽는 자리를 적었다. 영역 표(`cs/algorithm/curriculum.md`)는 생성기로 다시 만들었다(초안 43 → 44).
- 파일: `1-question.md`(9문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합, 새 질문 1개) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 촘스키 · 푸시다운 · 펌핑 · 문맥 의존 · 선형 유계를 찾았다.
- `cs/language/02`: 정규식의 세 연산 · DFA · NFA · Thompson 구성 · 부분집합 구성 · 백트래킹과 상태 집합 실행 · ReDoS를 깊게 다룬다. 이 주제는 DFA · NFA · 비결정성을 다시 정의하지 않고 가리켰고, 역참조는 "어느 칸인가"만 썼다(시간 폭증과 방어는 그 글).
- `cs/language/03`: BNF · 문맥 자유 문법 · 재귀 하강 · 깊이 상한 · LL과 LR을 다루고, "유한 오토마타는 괄호를 못 센다"를 세 줄로 적는다. 이 주제는 그 세 줄의 까닭(비둘기집 · 펌핑)을 풀어 썼고, 문법 · 파서 · 깊이에 따른 런타임 한계는 그 글로 보냈다.
- `cs/algorithm/41`: 튜링 기계의 뜻 · 결정 가능과 인식 가능 · 정지 문제 · 라이스 정리. 이 주제는 튜링 기계의 특징 다섯과 "끝나지 않는 실행이 처음 생기는 칸"까지만 쓰고 나머지는 가리켰다.
- `cs/math/03`(집합 · 곱집합) · `cs/math/05`(비둘기집): 정의를 다시 쓰지 않고 가리켰다.
- `playground/cse/04-discrete-mathematics` 10절: 촘스키 위계의 표(유형 · 기계 · 예)와 유한 오토마타의 소개가 있다. 표 한 장과 외울 목록의 꼴이고 칸을 가르는 까닭 · 결정 가능성 · 실험은 없다. `cs/` 밖의 다른 꼴의 글이라 원고로 옮기지 않았고, 사실은 아래 출처에서 새로 확인했다. 그 표는 Type 1의 기계를 "선형유한 오토마타"로 적는데 이 주제는 "선형 유계 오토마타"로 적었다(같은 것 — linear bounded automaton).
- `playground/cse/16-plt`: "토큰은 정규, 구문은 CFG와 푸시다운"의 한 줄. 어긋나는 곳이 없다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- Michael Sipser, MIT OpenCourseWare 18.404J Theory of Computation(Fall 2020) 강의 슬라이드 1~10(pptx를 받아 글자를 뽑아 읽음). 쓴 것: 강의 3(정규식과 DFA의 동치 · 펌핑 보조정리 · 정규가 아닌 언어의 세 예 · "01과 10의 수가 같은 문자열은 정규"), 강의 4(PDA · `wwᴿ`의 비결정성 · CFG와 PDA의 동치), 강의 5(문맥 자유 언어의 펌핑 · 닫힘 성질 · 튜링 기계의 특징과 `aᵏbᵏcᵏ` 기계 · 네 겹 그림), 강의 7(A · E · EQ의 결정 가능성, EQ_CFG · AMBIG_CFG), 강의 9(E_TM · EQ_TM), 강의 10(LBA · A_LBA · E_LBA · ALL_CFG). <https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/lecture-notes/>
  - 슬라이드는 글자를 0 · 1 · 2로 적는다. 글은 a · b · c로 옮겨 적었고 그렇게 밝혔다.
- Gul Agha · Mahesh Viswanathan, UIUC CS 373(Fall 2010) 강의 노트 19 — Type 0~3 규칙의 꼴과 표, 정리 5 · 10 · 12 · 16, 명제 14. <https://courses.grainger.illinois.edu/cs373/fa2010/lectures/notes19.pdf>
  - 이 노트는 대학 강의 노트다. 촘스키의 1959년 원문을 열지 못해 유형의 정의를 여기서 확인했다.
- Noam Chomsky, "Three Models for the Description of Language"(1956) — 저자 사이트의 PDF(스캔본, 글자 인식이 거칠다). 초록과 2절(유한 상태로 안 되는 세 언어 · 길이 상한과 "목록도 유한 상태 문법")을 읽었다. <https://chomsky.info/wp-content/uploads/195609-.pdf>
- Russ Cox, "Regular Expression Matching Can Be Simple And Fast"(2007) — 역참조 대목. <https://swtch.com/~rsc/regexp/regexp1.html>
- RE2 `doc/syntax.txt`(main) — 역참조 줄들의 "NOT SUPPORTED". Go 1.27.1 `go doc regexp` — 선형 시간 보장.
- Java SE 21 API `java.util.regex.Pattern` — "Back references".
- W3C TAG Finding "The Rule of Least Power"(2006-02-23) 전문. <https://www.w3.org/2001/tag/doc/leastPower.html>
- RFC 8259 — `value` · `object` · `array`의 문법.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64, 2026-12-24, 컨테이너 없이.

- `Ladder.java`(OpenJDK 21.0.5 Temurin, 외부 라이브러리 없음, 세 번 돌려 출력이 같음): 상태 1~4개의 DFA 전부(1,054,474개)를 `aⁿbⁿ`에 대 봄 / 3까지만 세는 DFA의 상태 열 / 스택 하나로 `aⁿbⁿ`, 하나씩 지우는 테이프로 `aⁿbⁿcⁿ`(머리 이동 수) / 역참조 패턴 둘과 전방 탐색 + 역참조 패턴 / 곱 오토마타 BFS로 DFA 동치.
- `Extras.java`(같은 JDK): 깊이 1 · 2 · 3까지의 괄호 패턴을 길이 14까지의 괄호 문자열 전부와 대조 / 로그 줄에서 JSON 객체를 뽑는 패턴 셋.
- `main.go`(Go 1.27.1): 역참조가 든 패턴의 `regexp.Compile` 오류.
- 처음에는 "가장 오래 버틴 DFA의 첫 오답 길이가 상태 수와 함께 는다"를 보이려 했으나 k=3과 k=4가 둘 다 4로 나왔다. 나온 대로 적고, 글에는 논증의 상한(`2k−1`) 안쪽이라는 것만 썼다.
- 돌리지 않은 것: 상태 5개 이상의 DFA 전수(3억 개를 넘는다), RE2 라이브러리 자체(Go의 `regexp`로 대신함), 문맥 자유 문법의 동치나 모호성을 시도하는 도구, 파서 생성기.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/language/02-lexing-and-regular-languages/2-summary.md` — "관련 주제·근거"의 "후속·연결"에: `[algorithm/37-automata-and-chomsky-hierarchy](../../algorithm/37-automata-and-chomsky-hierarchy/2-summary.md) — 정규 언어의 한계의 증명(비둘기집 · 펌핑)과 그 위의 칸들`. 2절의 "역참조는 이 세 연산 밖이다" 줄 끝에도 `algorithm/37 적용 2`.
- `cs/language/03-parsing-grammars-ast/2-summary.md` — "해결하는 문제"의 "유한 오토마타는 상태가 유한하다 → 깊이가 상태 수를 넘으면 셀 수 없다" 그림 아래나 "쓰이는 자료구조·알고리즘"의 "푸시다운(스택)" 줄에: `algorithm/37 — 푸시다운 오토마타와 스택 하나로도 안 되는 것`.
- `cs/algorithm/41-computability-and-halting/2-summary.md` — "관련 주제·근거"의 "선행"에: `[37-automata-and-chomsky-hierarchy](../37-automata-and-chomsky-hierarchy/2-summary.md) — 튜링 기계 아래의 칸들과 칸마다 결정 가능한 질문`. 적용 1의 "언어 자체를 제한하는 방법도 있다" 줄 끝에도 `37 적용 3`.
- `cs/algorithm/40-complexity-p-np/2-summary.md` — "관련 주제·근거"의 선행에 37(읽는 자리가 40 앞).
- `cs/ai-engineering/14-structured-output-and-tool-calling/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "문법 상태 기계(유한 오토마톤·푸시다운 오토마톤…)" 줄에: `algorithm/37`.
- `cs/security/23-deserialization-and-parser-attacks/2-summary.md` — "관련 주제·근거"에: `algorithm/37 — 형식의 칸과 가장 약한 충분한 형식`.
- `cs/algorithm/42-alg-symptom-index/2-summary.md` — 증상 표에 "정규식으로 뽑은 JSON이 어떤 줄에서만 깨짐" · "패턴을 Go로 옮기니 `invalid escape sequence`" 줄을 넣을 때 37번으로.
- 학습 경로 설정에서 이 주제의 읽는 자리는 39 뒤 · 40 앞이다(설정은 이 작업 밖).

### 확인하지 못한 것

- Chomsky, "On Certain Formal Properties of Grammars"(1959) 원문을 열지 못했다(출판사 쪽이 자동 요청을 막는다). Type 0~3이라는 이름이 그 논문의 것이라는 문장에 `[?]`를 달았고, 유형의 정의는 UIUC 강의 노트로 확인했다.
- Chomsky 1956이 실린 학술지의 권 · 쪽은 받은 PDF에 없어 Crossref의 서지(DOI 10.1109/TIT.1956.1056813)로 채웠다. 학술지의 지면은 열지 않았다.
- 8절의 표에서 두 칸(DFA의 "모든 문자열을 받는가", 튜링 기계의 "모든 문자열을 받는가")과 2절의 상한 `2k−1`은 출처에 그대로 있는 문장이 아니라 출처의 정리에서 직접 따진 것이다. 글에 그렇게 적었다.
- 5절의 "여는 태그와 닫는 태그의 이름이 같다 · 선언한 이름만 쓴다는 `ww`와 같은 꼴"은 `ww`가 문맥 자유가 아니라는 정리에 기댄 견줌이고, 그 조건들 자체를 다룬 출처는 열지 않았다.
- Type 1 문법에서 빈 문자열을 만드는 규칙의 처리(UIUC 노트는 Type 2를 Type 1의 특수한 꼴로 적지만 `A → ε`은 길이 조건과 맞지 않는다)는 글에서 "넘어간다"고만 적었다.
- 프로그래밍 언어의 문법이 LL · LR 같은 결정적인 꼴로 짜인다는 문장은 `cs/language/03`의 5절에 기댔고 새 출처를 열지 않았다.

### 출처 대조

(2026-12-24) 정리 글 본문(동작·원리부터 핵심 문장까지)의 문장과 표 줄 약 285개를 읽고, 그 가운데 출처나 실험을 이름으로 든 75줄은 새로 받은 원문(18.404 강의 3 · 4 · 5 · 7 · 9 · 10, UIUC 노트 19, Chomsky 1956, Cox 2007, RE2 문법 문서, `go doc regexp`, Java 21 `Pattern`, W3C TAG, RFC 8259)이나 다시 돌린 출력과 견줬다. 나머지는 설명과 유도라 논증과 반례로 따졌다. 세 프로그램을 다시 돌려 출력이 글과 같음을 확인했다(DFA 전수는 k = 3까지, 3까지 세는 DFA와 역참조 패턴은 Python으로 따로 짜서도 확인). 정리 글에서 고친 것은 열 곳이다. 역참조가 들면 늘 정규 밖이라고 읽히던 세 곳(반례 `(cat|dog)\1`), 깊이 상한만으로 정규가 된다던 두 곳(이름이 같아야 하는 조건이 있으면 아니다), 조건 트리의 규칙끼리는 견줄 수 없는 것처럼 읽히던 한 곳, `([ab]+)\1`의 w가 비지 않는다는 조건 · 문자열 검색의 시간 · Chomsky 1956의 옮김 · 그 서지가 한 곳씩이다. 정답 6 · 9번을 이에 맞췄고, 단계 학습에서는 답을 그대로 적던 힌트 둘(Q6 · Q8)과 앞 질문의 자료에 기대던 바꾼 질문 셋을 고쳤다. 남은 약한 곳: Type 0~3이라는 이름의 1차 출처(1959년 논문)는 열지 못했고, 조건 트리가 정규 칸에 남는다는 문장과 "태그 이름이 같아야 한다는 `ww` 꼴"은 출처의 정리에서 따진 것이다.

## 31-edit-distance-lcs-and-diff — 편집 거리 · LCS · diff (2026-12-24)

### 범위

- 편집 그래프 한 장으로 본 세 문제(최장 공통 부분수열 · 삽입과 삭제만의 최단 편집 스크립트 · 편집 거리)와 `D = N + M − 2L`, LCS 표와 되짚기, 레벤슈타인 거리와 교체 비용, Myers의 O(ND) 탐색(대각선 · 스네이크 · 가장 멀리 간 길), 길까지 내놓을 때의 공간(두 줄 · Hirschberg · 가운데 스네이크), diff의 품질(git의 `myers` · `minimal` · `patience` · `histogram`과 탐색을 일찍 끊는 지름길), 적용(세는 단위 · 거리의 종류와 임계값 · 띠와 길이 상한).
- 읽는 자리는 21 뒤, 22 앞이다. 폴더 번호는 31이다. 커리큘럼 번호 31은 이미 `number-theory`가 쓰고 있어(폴더는 28) 영역 표에 31이 두 줄이다. 37번과 같은 방식으로 3.3 소절의 `dp-basics` 줄 아래에 두고 요지 칸에 읽는 자리를 적었다. 영역 표(`cs/algorithm/curriculum.md`)는 생성기로 다시 만들었다(초안 44 → 45). 등급은 이 묶음의 다른 영역과 같은 규칙(S 필수 · A 권장 · B 심화)으로 심화로 적었다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(446줄) · `3-answer.md` · `4-study.md`(절 9개 + 통합, 새 질문 없음) · `metadata.md`.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 LCS · 최장 공통 · 편집 거리 · Levenshtein · Myers · patience · difflib를 찾았다. 깊게 다룬 글은 없었다.
- `cs/algorithm/21-dp-basics`: "쓰이는 자료구조·알고리즘"에 diff = LCS · Myers O(ND) · 편집 거리 · patience diff가 한 줄씩 있고 정답 글에 두 줄이 있다. 표 · 점화식 · 메모이제이션 · 최적 부분 구조 · LIS의 정의는 그 글의 것을 가리키고 다시 정의하지 않았다. 낱말은 그 글의 "최장 공통 부분수열"을 따랐다.
- `cs/engineering-practice/03` · `05` · `cs/software-design/09`: "git diff의 기본은 Myers"를 한 줄로 적는다. `05`는 "가장 작은 diff를 보장하려면 `--diff-algorithm=minimal`"까지 적는다. 이 주제의 6절 · 장애 2와 어긋나지 않는다.
- `cs/engineering-practice/17` · `cs/testing/17`: 낱말 · 줄 단위 LCS diff를 실험의 도구로 쓴다(알고리즘 설명은 없다).
- `cs/web-platform/18`: 트리 편집 거리의 복잡도. 이 주제는 열의 편집 거리만 다루고 트리는 넣지 않았다.
- `cs/architecture/04` · `05`: 코드 유닛 · 코드 포인트 · 서로게이트 · 정규화. 용어를 다시 정의하지 않고 가리켰다.
- `playground/cse/10-algorithms`: 낱말만 나온다.
- 넣지 않은 것: 전치(Damerau)를 넣은 거리, 서열 정렬의 점수 행렬(Needleman–Wunsch), 비트 병렬 알고리즘, 세 갈래 병합(diff3)의 알고리즘, Hunt–Szymanski. 범위를 "LCS · 편집 거리 · diff의 최단 편집 경로"로 지켰다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- Eugene W. Myers, "An O(ND) Difference Algorithm and Its Variations" — 저자 원고본 PDF. 초록 · 1 ~ 3절 · 4절 일부 · 4b절. <http://www.xmailserver.org/diff2.pdf> 권 · 쪽 · 연도(Algorithmica 1, 251–266, 1986)는 PDF에 없어 Crossref(DOI 10.1007/BF01840446)로 채웠다.
- D. S. Hirschberg, "A Linear Space Algorithm for Computing Maximal Common Subsequences"(CACM 18권, 1975-06) — 저자 사이트의 스캔 PDF(글자 인식이 거칠다). 초록 · Algorithm A · B · C. <https://www.ics.uci.edu/~dan/pubs/p341-hirschberg.pdf>
- Jurafsky · Martin, 『Speech and Language Processing』 3판 초안(2026-08-19 판) 2장 2.9절. <https://web.stanford.edu/~jurafsky/slp3/2.pdf>
- Backurs · Indyk, arXiv 1412.0348 — 초록 쪽만. <https://arxiv.org/abs/1412.0348>
- git 저장소 master(`GIT-VERSION-GEN`의 `DEF_VER=v2.98.0`): `Documentation/diff-algorithm-option.adoc` · `diff-options.adoc` · `config/diff.adoc` · `xdiff/xdiffi.c` · `xdiff/xpatience.c` · `xdiff/xhistogram.c`.
- Python 3 문서 `difflib`(Junk heuristic · The difflib algorithm · `ratio()` · Differ). <https://docs.python.org/3/library/difflib.html>
- Elasticsearch 문서 common options의 "Fuzziness"(current). <https://www.elastic.co/guide/en/elasticsearch/reference/current/common-options.html>
- Java SE 21 API `String.length()`.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64, 2026-12-24, 컨테이너 없이.

- `EditLab.java`(OpenJDK 21.0.5 Temurin, 네 번 돌림 — 수는 같고 시간만 달랐다): LCS 표와 되짚기(`ABCABBA` · `CBABAC`) / 편집 거리 표(`intention` · `execution`) / 무작위 쌍 20만 개에서 `N+M−2·LCS` = Myers D = 교체 비용 2의 거리, 두 거리의 부등식, 띠 폭 3의 표 / 줄 20,000개에서 탐색과 두 줄 표의 일의 양과 시간 / 세는 단위(이모지 · NFD).
- `FullTable.java`(`-Xmx256m`): 5,000줄은 전체 표가 잡히고 20,000줄은 `OutOfMemoryError`.
- `myers_trace.py` · `difflib_lab.py` · `question_check.py`(Python 3.12.3): 탐색의 끝점 / 길이 4인 공통 부분수열 전수 / `SequenceMatcher`가 맞춘 수와 LCS의 대조(무작위 10만 쌍) / autojunk / 질문 2 · 3 · 5 · 9와 바꾼 질문의 값.
- git 2.43.0 `git diff --no-index`: 작은 C 파일 한 쌍에서 네 알고리즘의 출력 / 무작위 3,000줄과 20,000줄에서 줄 수와 시간.
- 실험을 고친 일 둘. 처음의 C 파일은 함수 사이에 빈 줄을 두었는데, patience의 diff에 `-`만 있는 줄이 생겨 검사기가 빈 불릿으로 읽었다. 빈 줄을 구분 주석 한 줄로 바꿔 다시 돌렸다(줄 수는 같다). autojunk는 처음에 `abab…` 문자열을 자기 자신과 견줬으나 1.0이 나와 예로 쓰지 않았다.
- 돌리지 않은 것: Hirschberg의 알고리즘과 가운데 스네이크의 직접 구현, Elasticsearch, git master 판(문서와 소스는 master, 실험은 설치된 2.43.0).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/algorithm/21-dp-basics/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "diff · 버전 관리" 줄과 "편집 거리 · 맞춤법 교정" 줄 끝에: `[31-edit-distance-lcs-and-diff](../31-edit-distance-lcs-and-diff/2-summary.md) — 표를 실제로 채우고 Myers의 탐색까지`. "관련 주제·근거"의 후속에도 한 줄.
- `cs/algorithm/22-dp-advanced/2-summary.md` — "관련 주제·근거"의 선행에 31(읽는 자리가 22 앞).
- `cs/engineering-practice/03-version-control-and-git-internals/2-summary.md` — "쓰이는 자료구조·알고리즘" 표의 "최장 공통 부분수열 / Myers diff" 줄의 링크를 21에서 31로 바꾸거나 31을 덧붙인다. "관련 주제·근거"의 `diff = LCS, Myers` 줄도 같다.
- `cs/engineering-practice/05-code-review/2-summary.md` — "diff = 최장 공통 부분수열(LCS)" 줄 끝에: `algorithm/31 — 가장 짧은 diff와 읽기 좋은 diff(patience · histogram)`.
- `cs/software-design/09-comments-and-conventions/2-summary.md` — "최장 공통 부분 수열(LCS) 기반 diff" 줄에 31.
- `cs/testing/17-characterization-tests-legacy/2-summary.md` — "줄 단위 diff" 줄의 "LCS 기반 diff"에 31.
- `cs/architecture/05-text-length-segmentation-and-case/2-summary.md` — "관련 주제"에: `algorithm/31 적용 1 — 편집 거리를 세는 단위`.
- `cs/algorithm/42-alg-symptom-index/2-summary.md` — 증상 표에 "큰 파일 비교에서 `OutOfMemoryError`" · "유사도 점수가 200줄부터 떨어짐" 줄을 넣을 때 31번으로.
- 학습 경로 설정에서 이 주제의 읽는 자리는 21 뒤 · 22 앞이다(설정은 이 작업 밖).

### 확인하지 못한 것

- Wagner · Fischer(1974)와 Levenshtein(1966)의 원문을 열지 못했다(받으려던 주소가 응답하지 않았다). 둘에 대한 문장은 Myers의 서론과 Jurafsky · Martin 2.9절이 적은 대로만 썼다.
- patience diff를 만든 Bram Cohen의 글은 받지 못했다(응답 없음). patience의 동작은 git `xpatience.c`의 머리 주석으로 확인했고 글에 `[?]`를 달았다.
- Backurs · Indyk는 초록만 읽었다. 논문 본문과 학회 발표 연도는 확인하지 않아 "arXiv 2014"로만 적었다.
- 장애 2의 무작위 3,000줄에서 걸린 지름길이 비용 한도라는 것은 자료의 성질(이어진 공통 조각이 가장 길어야 4줄, 줄의 종류 40가지가 두 파일에 모두 있음)과 소스의 조건에서 따진 것이다. git을 고쳐 돌려 보지는 않았다.
- `histogram`은 문서의 한 줄("support low-occurrence common elements")과 `xhistogram.c`의 `find_lcs` · `histogram_diff`, 작은 파일 한 쌍(두 번씩 나오는 `}`가 맞춰짐)으로만 확인했다.
- `xprepare.c`에서 `--minimal`일 때 줄 덜어 내기의 어림을 끄는 조건은 2.48.0에 없고 2.50.0과 master에 있다. 정확히 어느 판에서 들어왔는지는 찾지 않았다. 해시에 대한 문장은 `xpatience.c`의 주석 범위로만 썼다.
- "띠만 채운다"(적용 3)는 출처의 문장이 아니라 편집 그래프에서 직접 따진 것이고 무작위 쌍 20만 개로 확인했다. 글에 그렇게 적었다.
- 20,000줄에서 `myers` 0.13초 · `minimal` 3.25초는 한 번 잰 값이다.
- `DEF_VER=v2.98.0`은 받은 파일에 적힌 값 그대로다. 그 판이 배포된 판인지는 확인하지 않았다.

### 출처 대조

(2026-12-24) 정리 글에서 출처나 실험을 이름으로 든 문장과 표 줄 약 90개를 새로 받은 원문(Myers 1986, Hirschberg 1975, Jurafsky · Martin 2.9절, Backurs · Indyk 초록, git master의 문서와 `xdiff/` 소스, `difflib` 문서, Elasticsearch Fuzziness, Java 21 `String`, Crossref)이나 다시 돌린 출력과 견줬다. 나머지는 설명과 유도라 논증과 반례로 따졌다. 자바 두 프로그램, 파이썬 셋, git 비교를 다시 돌렸고 시간 말고는 출력이 글과 같았다. 정리 글에서 고친 것은 열한 곳이다. 크게는 셋이다. `histogram`이 되풀이되는 줄을 뼈대로 쓰지 않는다던 문장(`}`가 두 번씩 나오는 파일에서 `}`를 맞춘다), `minimal`이 언제나 가장 짧은 것을 낸다고 읽히던 곳(git 2.43.0에서 LCS가 1인데 0줄을 맞춘 반례), 유사도가 200줄부터 "절반으로" 떨어진다던 문장(비율은 바뀐 줄의 자리를 따라간다). 나머지는 21번 글의 인용 둘, Wagner · Fischer가 이름을 붙인 대상, 2차 시간 문장의 "최악의 경우" 조건, D가 클 때에 대한 논문의 말, 장애 2에서 걸린 지름길, 근거 목록이다. 질문 5는 D가 무엇인지 몸 안에 적었고, 정답 7 · 8 · 9번과 단계 학습의 힌트 둘 · 정답의 요소 하나 · 바꾼 질문 둘을 고쳤다. 남은 약한 곳: `minimal`의 어림이 꺼진 판에서 반례를 돌려 보지 못했고(설치된 2.43.0만 돌렸다), 20,000줄의 시간은 기계에 따라 달라지는 값이다(다시 재니 0.12초 · 2.97초).
