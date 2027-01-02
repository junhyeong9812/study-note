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

## 32-parallel-algorithms-fork-join — 병렬 알고리즘과 fork-join (2026-12-24)

### 범위

- 계산 DAG로 본 fork와 join, 일(work) · 스팬(span) · 병렬도와 두 법칙, 탐욕 스케줄러의 한계 `T1/P + T∞`와 그 증명의 뼈대, 작업 훔치기(덱의 두 끝 · 무작위 상대 · 기대 시간과 공간의 한계), 잎의 크기의 식, 병렬 병합 정렬(차례대로 하는 병합과 나눈 병합의 점화식), 병렬 누적합(올라가기 · 내려가기와 결합 법칙), Java의 `Arrays.parallelSort` · `Arrays.parallelPrefix`가 그 구조라는 것, 장애 넷.
- 읽는 자리는 24 뒤다. 폴더 번호는 32다. 커리큘럼 번호 32는 이미 `bit-manipulation`이 쓰고 있어(폴더는 29) 영역 표에 32가 두 줄이다. 31 · 37과 같은 방식으로 3.3 소절의 `divide-conquer` 줄 아래에 두고 요지 칸에 읽는 자리를 적었다. 영역 표(`cs/algorithm/curriculum.md`)는 생성기로 다시 만들었다(초안 45 → 46). 등급은 심화다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(448줄) · `3-answer.md` · `4-study.md`(절 10개 + 통합, 새 질문 없음) · `metadata.md`.
- 낱말: work는 "일", span은 "스팬", work stealing은 기존 글(`data-structure/04` · `29`, `language/16`, `os/08`)을 따라 "작업 훔치기", grain은 "잎의 크기"로 적고 처음 나오는 자리에 원어를 붙였다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 fork-join · ForkJoin · 작업 훔치기 · work stealing · Amdahl · parallelPrefix · RecursiveTask를 찾았다. 일과 스팬, 탐욕 스케줄러의 한계, 병렬 병합, 병렬 누적합을 다룬 글은 없었다.
- `cs/language/16-concurrency-design-patterns`: 공용 풀의 병렬도 기본값, 공용 풀에서의 블로킹(장애 2), 작업 훔치기 덱 한 줄. 이 주제는 풀의 설정과 블로킹을 다시 쓰지 않고 가리켰다(적용 3).
- `cs/language/14-concurrency-models`: 가상 스레드의 스케줄러가 `ForkJoinPool`이라는 것. 스레드 모델은 그 글의 것으로 두었다.
- `cs/data-structure/29-concurrent-data-structures` · `04-queue-deque`: 작업 훔치기 덱의 구조(Chase–Lev). 이 주제는 덱의 구현을 쓰지 않고 "어느 끝에서 무엇을 가져가는가와 그 까닭"만 썼다.
- `cs/os/08-cpu-scheduling` · `cs/architecture/20-multicore-and-numa`: CPU별 큐와 작업 훔치기 한 줄. 어긋나는 곳이 없다.
- `cs/reliability/20-performance-method-and-amdahl`: Amdahl의 법칙과 실험. 이 주제는 식을 다시 쓰지 않고 "비율을 재는 것과 구조에서 계산하는 것의 차이"만 한 문단으로 적었다.
- `cs/math/15-numerical-stability`: 병렬 `reduce`에서 부동소수점 합의 끝자리가 병렬도에 따라 달라지는 실험. 가리키기만 했다(적용 3).
- `cs/algorithm/24-divide-conquer`(마스터 정리) · `02-merge-sort` · `10-prefix-sum` · `06-binary-search`: 정의를 다시 쓰지 않고 가리켰다.
- `languages/java/syntax/49-parallel-streams`: 병렬 스트림의 쓰임새, `Spliterator`, 공용 풀의 공유. 이 주제는 스트림 API를 쓰지 않았다.
- `playground/cse/17-parallel-computing`: Amdahl · Gustafson의 계산 문제. 일 · 스팬은 없다.
- 넣지 않은 것: PRAM 모형의 갈래(EREW · CRCW)의 설명, Gustafson의 법칙, 병렬 퀵 정렬과 표본 정렬, 병렬 그래프 알고리즘, 맵리듀스, GPU, `CountedCompleter`와 `ManagedBlocker`, 가상 스레드. 범위를 "나누고 → 나란히 풀고 → 합치기, 일과 스팬, 작업 훔치기, 병렬 정렬 · 누적합"으로 지켰다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다.

- Blumofe · Leiserson, "Scheduling Multithreaded Computations by Work Stealing"(Journal of the ACM 46권 5호, 1999-09, 720–748쪽 — 권 · 쪽은 PDF에 있다). 초록 · 서론 · Theorem 1 · 4절의 규칙 · Theorem 13 · 14. 받은 곳은 대학 강의 자료 사이트의 사본이다(MIT의 원래 주소는 404였다). <https://www.csd.uwo.ca/~mmorenom/CS433-CS9624/Resources/Scheduling_multithreaded_computations_by_work_stealing.pdf>
- MIT OpenCourseWare 6.172(Fall 2018) 강의 7 · 8의 슬라이드 PDF(글자를 뽑아 읽음 — 코드가 든 칸은 글꼴 때문에 글자가 깨져 나온다). 쓴 것: 가닥과 DAG의 정의, 두 법칙, 직렬 · 병렬 합성, 탐욕 스케줄링의 정리와 증명, 따름정리 둘, 작업 훔치기의 한계와 증명 뼈대, 스택 공간, 잎의 크기의 식, 성능 조언, 병합 정렬과 병렬 병합의 점화식과 표. <https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/>
- Brent, "The Parallel Evaluation of General Arithmetic Expressions"(JACM 21권 2호, 1974-04) — Lemma 2. 저자 사이트의 스캔 PDF. <https://maths-people.anu.edu.au/~brent/pd/rpb022.pdf>
- Lea, "A Java Fork/Join Framework" — 저자 사이트의 PDF. 2.1절. <https://gee.cs.oswego.edu/dl/papers/fj.pdf>
- Blelloch, "Prefix Sums and Their Applications" — 저자 사이트의 PDF. 정의 · 1.2절 · 그림 1.2 · 1.4 · Theorem 1.1. <https://www.cs.cmu.edu/~guyb/papers/Ble93.pdf>
- Java SE 21 API: `ForkJoinTask` · `ForkJoinPool` · `RecursiveTask` · `Arrays`.
- OpenJDK jdk21u master의 소스: `Arrays.java` · `ArraysParallelSortHelpers.java` · `DualPivotQuicksort.java` · `ArrayPrefixHelpers.java` · `ForkJoinPool.java`.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64, 2026-12-24, 컨테이너 없이. Java 실험은 `taskset`으로 서로 다른 물리 코어 8개에 고정했다(성능 코어와 효율 코어가 섞인 CPU라 성능 코어만 썼다). 같은 기계에서 다른 프로세스가 돌고 있어 시간에는 잡음이 있다.

- `greedy_dag.py`(Python 3.12.3): 단위 시간 가닥의 DAG 다섯을 만들어 일 · 스팬을 세고 P = 1 ~ 64의 탐욕 스케줄을 흉내 냄. 모든 경우에 걸음 수가 두 한계 사이(`assert`). 병합을 나눈 판은 두 조각이 절반씩 갈린다고 놓은 모형이다.
- `ForkJoinLab.java`(OpenJDK 21.0.5 Temurin, 세 번 돌려 같은 모양 — 글에는 첫 회의 출력): 잎의 크기 일곱 가지와 시간 · 훔친 수 / join의 자리 / 병렬도 1 ~ 8의 합 / 원소마다 무거운 계산을 넣은 합 / 직접 짠 병합 정렬(병합은 차례대로)과 `Arrays.sort` · `Arrays.parallelSort` / `Arrays.parallelPrefix`의 시간과 뺄셈을 넘긴 결과.
- `CpuUse.java`: join의 자리에 따른 CPU 시간(두 번 돌림).
- `PrefixShape.java`: 길이 8 ~ 1,000에 뺄셈을 넘긴 결과(공용 풀의 병렬도 7 · 1 · 23).
- `scan_trace.py` · `question_check.py`(Python 3.12.3): 올라가기 · 내려가기의 따라가기, 질문 1 · 4 · 8과 바꾼 질문의 값.
- 실험을 고친 일 하나. 처음에는 정렬을 원소 838만 개로 돌렸으나 한 번에 2분을 넘겨 419만 개로 줄였다. 장애 2는 처음에 "코어 하나만 일한다"로 적었다가 CPU 시간을 재 보니 3코어분쯤을 쓰고 있어 "한 줄로만 풀린다"로 고쳤다.
- 돌리지 않은 것: 병렬 병합의 직접 구현, Cilk, 메모리 대역폭의 측정, 코어 8개를 넘는 병렬도, 프로파일러와 스레드 덤프.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/algorithm/24-divide-conquer/2-summary.md` — "관련 주제·근거"의 후속에: `[32-parallel-algorithms-fork-join](../32-parallel-algorithms-fork-join/2-summary.md) — 나눈 조각을 나란히 풀 때의 일과 스팬`.
- `cs/algorithm/02-merge-sort/2-summary.md` — "쓰이는 자료구조·알고리즘"이나 "관련 주제"에: `32 — 병합이 스팬을 정한다(병렬 병합 정렬)`.
- `cs/algorithm/10-prefix-sum/2-summary.md` — "관련 주제"에: `32 7절 — 병렬 누적합(트리를 두 번 지나기)`.
- `cs/language/16-concurrency-design-patterns/2-summary.md` — "쓰이는 자료구조·알고리즘"의 "작업 훔치기 덱" 줄 끝에: `algorithm/32 — 작업 훔치기의 시간 한계와 잎의 크기`.
- `cs/language/14-concurrency-models/2-summary.md` — "work-stealing 덱" 줄 끝에 같은 링크.
- `cs/data-structure/29-concurrent-data-structures/2-summary.md` — "작업 훔치기 deque" 줄 끝에: `algorithm/32 4절 — 왜 반대쪽 끝에서 가져가는가`.
- `cs/reliability/20-performance-method-and-amdahl/2-summary.md` — "관련 주제·근거"에: `algorithm/32 — 직렬 비율을 재지 않고 알고리즘에서 계산하는 일과 스팬`.
- `cs/math/15-numerical-stability/2-summary.md` — 병렬 합 실험의 자리에: `algorithm/32 7절 · 적용 3 — 나눠 합치는 계산과 결합 법칙`.
- `languages/java/syntax/49-parallel-streams/2-summary.md` — "작업 훔치기" 풀이 줄에: `cs/algorithm/32`.
- `cs/algorithm/42-alg-symptom-index/2-summary.md` — 증상 표에 "병렬로 바꿨더니 더 느림" · "코어를 늘려도 정렬이 안 빨라짐" · "병렬 누적합이 에러 없이 틀림" 줄을 넣을 때 32번으로.
- 학습 경로 설정에서 이 주제의 읽는 자리는 24 뒤다(설정은 이 작업 밖).

### 확인하지 못한 것

- Cilk-5 논문(Frigo · Leiserson · Randall)과 CLRS의 다중 스레드 알고리즘 장은 열지 못했다. "Cilk는 부모를 덱에 두고 자식을 푼다"는 Blumofe · Leiserson 4절의 규칙 1로만 썼다.
- Lea의 논문이 실린 학회와 연도는 PDF에 없다. PDF의 작성일(2000-04)만 적었다. 이 논문이 다루는 것은 `java.util.concurrent` 이전의 `FJTask` 프레임워크다. JDK의 `ForkJoinPool`이 같은 규칙(주인은 push · pop, 다른 스레드는 poll)이라는 것은 JDK 21 소스의 주석으로 확인했다.
- 덧셈만 하는 합이 P = 4에서 8로 갈 때 줄지 않은 까닭을 "메모리에서 읽어 오는 속도"로 본 것은 재지 않은 풀이다(원소마다 계산을 무겁게 하면 P = 8까지 준다는 대조 실험만 있다). 글에 그렇게 적었다.
- join이 먼저인 차례에서 CPU 시간이 3코어분쯤 드는 까닭(일 없는 일꾼이 작업을 찾는 것)은 훔친 수(약 987번/회)에서 미룬 것이고 프로파일러로 확인하지 않았다.
- `parallelPrefix`에 뺄셈을 넘겼을 때 앞의 31칸만 맞는 까닭은 `LongCumulateTask`의 흐름을 따라가 확인했다(맨 왼쪽 두 조각은 차례대로 이어진다). "원소 32개까지 맞는다"는 이 JDK(21.0.5)에서 본 값이다.
- 탐욕 실험의 [5](병합을 나눈 정렬)는 고르게 갈린다고 놓은 모형이라 일이 2.6배라는 수는 그 모형의 값이다. 실제 구현의 상수는 재지 않았다.
- 정렬 실험의 속도 향상(1.87 · 3.05 · 3.75배, `parallelSort` 4.5배)은 가장 빠른 회끼리의 비이고 다른 프로세스가 도는 기계에서 잰 값이다.
- 병합의 스팬 점화식에서 강의는 `T∞(n) ≤ T∞(3n/4) + Θ(lg n)`으로 적는다. 글도 `≤`로 적었다.
- 합의 실험에서 잎이 배열 전체일 때와 P = 1일 때가 반복문보다 느린 까닭은 재지 않아 글에서 풀이를 뺐다.

### 출처 대조

(2026-12-24) 정리 글에서 출처나 실험을 이름으로 든 문장과 표 줄 약 95개를 새로 받은 원문(Blumofe · Leiserson 1999, MIT 6.172 강의 7 · 8, Brent 1974, Lea, Blelloch, Java SE 21 API 셋, jdk21u 소스 다섯)이나 다시 돌린 출력과 견줬다. 나머지는 설명과 유도라 논증과 반례로 따졌다. 자바 셋과 파이썬 셋을 모두 다시 돌렸다. 걸음 수와 누적합의 값, 틀린 칸의 수는 글과 같았고 시간은 같은 모양이었다. 크게 고친 것은 셋이다. 첫째, `Arrays.parallelSort`가 병합을 나눈다는 말은 객체 배열에만 맞다. 실험의 입력은 `int[]`이고 공용 풀의 병렬도가 7이라 병렬 퀵 정렬로 돌았다(`getDepth`는 병렬도 8부터 나눠 병합한다). 4.5배는 병합을 나눈 효과가 아니다. 둘째, `parallelPrefix`에 뺄셈을 넘긴 테스트의 조건을 "임계값보다 큰 입력"으로 적었으나 17 ~ 32개는 임계값 16을 넘고도 맞는다. 조각이 셋 이상으로 갈려야 틀린다. 셋째, 무거운 합에서 P = 4가 4.4배로 일의 법칙을 넘은 값에 설명이 없었다(다른 세 번은 3.9 ~ 4.1배). 그 밖에 재지 않은 풀이 둘을 뺐고, Blelloch의 글이 실린 책을 저자의 목록에서 찾아 적었으며, 답을 좁혀 주던 6번의 힌트를 고쳤다. 남은 약한 곳: 병합을 나눈 정렬의 시간은 재지 않아 모형으로만 보였고, 덧셈만 하는 합이 P = 8에서 멈춘 까닭(메모리)도 재지 않은 풀이다.

## 35-similarity-hashing-minhash-simhash — 유사도 해시: MinHash · SimHash · LSH (2026-12-31)

### 범위

- 문서를 집합으로 바꾸는 슁글과 자카드 유사도 · 포함도, MinHash(무작위 차례의 최솟값이 같을 확률 = 자카드, 서명과 추정의 표준편차), 순열을 대신하는 해시 함수와 min-wise 독립(선형 순열의 치우침), LSH의 정의와 띠 · 버킷(`1 − (1 − s^r)^b`, 임계값, 일반 정리의 `n^ρ`), SimHash(무작위 초평면의 부호 · 해밍 거리 · 실무의 계산 절차), 가까운 지문을 블록으로 찾기(비둘기집), 적용 다섯, 장애 다섯.
- 읽는 자리는 12-hash-functions 뒤다. 폴더 번호는 35다. 커리큘럼 정본의 3.2 소절에서 `12-hash-functions` 줄 아래에 두고 요지 칸에 읽는 자리를 적었다(31 · 32 · 37과 같은 방식). 영역 표(`cs/algorithm/curriculum.md`)는 생성기로 다시 만들었다(초안 46 → 47). 등급은 심화다.
- 파일: `1-question.md`(10문항) · `2-summary.md`(420줄) · `3-answer.md` · `4-study.md`(절 11개 + 통합, 새 질문 없음) · `metadata.md`(초안 2026-12-31).
- 낱말: shingle은 "슁글", signature는 "서명", fingerprint는 "지문", band는 "띠", bucket은 기존 글(`algorithm/12`)을 따라 "버킷", candidate pair는 "후보 쌍", hyperplane은 "초평면"으로 적고 처음 나오는 자리에 원어를 붙였다. min-wise independent는 옮기지 않고 "min-wise 독립"으로 적었다.
- 선수로 적힌 `cs/algorithm/12-dfs`는 번호만 같은 다른 주제라 이 글에서 가리키지 않았다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 MinHash · SimHash · LSH · locality sensitive · 자카드 · Jaccard · shingle · 슁글 · 유사도 해시를 찾았다. 깊게 다룬 글은 없었다(범위를 좁히지 않았다).
- `cs/security/04-hash-functions-and-digests`(정답 글): "비슷한 문서 찾기에는 암호 해시가 아니라 유사도 해시(SimHash 등)"라는 한 줄. 이 글의 들머리가 그 한 줄을 받는다.
- `cs/data-structure/18-bitset`: 자카드 유사도의 정의와 비트 연산으로 정확히 구하는 실습. 이 글은 정의를 한 줄로 다시 쓰고(읽는 자리에서 필요) 정확한 계산은 그 글로 가리켰다.
- `cs/data-structure/19-probabilistic-counting`(정답 글): "교집합이 필요하면 MinHash"라는 한 줄(그 글이 근거 없는 추론이라고 표시해 둔 줄). 이 글은 HyperLogLog를 다시 쓰지 않고 "확률적 요약의 한 갈래"로만 가리켰다.
- `cs/data-structure/25-spatial-index` · `cs/math/13-linear-algebra-essentials`: "고차원에서는 LSH · HNSW로 간다"는 이름만. 코사인 · 내적의 정의는 `math/13`이 단일 출처라 다시 정의하지 않았다.
- `cs/ai-engineering/16-vector-index-ann`: HNSW · IVFFlat과 재현율 · 지연의 맞바꿈. LSH는 다루지 않는다. 이 글은 벡터 인덱스의 설정을 쓰지 않고 "같은 문제를 그래프와 군집으로 푼다"로 가리켰다.
- `cs/algorithm/12-hash-functions`: 유니버설 해싱의 정의와 CPython의 해시 랜덤화 실험. 다시 정의하지 않고 가리켰다(3절 · 장애 3).
- `cs/math/05-counting-and-birthday-bound`(비둘기집) · `cs/math/08-expectation-variance-tails`(이항 분포의 흔들림) · `cs/algorithm/27-string-hashing`(롤링 해시) · `cs/algorithm/29-bit-manipulation`(1의 수 세기): 가리키기만 했다.
- `cs/database/47-autocomplete-and-typeahead`: 검색 엔진의 shingle 하위 필드(낱말 묶음 토큰). 쓰임이 달라 가리키지 않았다.
- 넣지 않은 것: b-bit minwise hashing, one-permutation hashing, 가중 MinHash, p-stable 분포의 유클리드 거리 LSH, multi-probe LSH, 데이터에 맞춰 배우는 해시, 벡터 양자화(PQ), 이미지의 지각 해시(pHash), ssdeep · TLSH 같은 파일 유사도 해시, HyperMinHash. 범위를 "MinHash · SimHash · LSH의 띠와 블록"으로 지켰다.

### 연 출처

모두 2026-12-31에 원문을 받아 읽었다(PDF는 글자를 뽑아 읽음).

- Broder, "On the resemblance and containment of documents" — 대학 강의 자료 사이트의 PDF(9쪽). 서론 · 2절 · 3절 · 4.1 · 4.2절. 실린 곳과 연도는 이 PDF에 없고 Broder 외의 참고 문헌 목록에서 확인했다. <https://www.cs.princeton.edu/courses/archive/spring13/cos598C/broder97resemblance.pdf>
- Broder · Charikar · Frieze · Mitzenmacher, "Min-Wise Independent Permutations" — 같은 사이트의 PDF(36쪽짜리 전체판). 초록 · 서론(식 (1) ~ (7)) · Table 1 · 2절의 하한 · 4절(Theorem 10 · 11 · 12). <https://www.cs.princeton.edu/courses/archive/spr04/cos598B/bib/BroderCFM-minwise.pdf>
- Charikar, "Similarity Estimation Techniques from Rounding Algorithms"(STOC 2002 — PDF 첫 쪽에 학회와 날짜) — 초록 · 1절 · 1.1절 · 2절(Lemma 1 · Dice와 Overlap의 반례) · 3절. <https://www.cs.princeton.edu/courses/archive/spr04/cos598B/bib/CharikarEstim.pdf>
- Har-Peled · Indyk · Motwani, "Approximate Nearest Neighbor: Towards Removing the Curse of Dimensionality"(Theory of Computing 8권, 2012) — 초록 · 서론 · 3.2절(Definition 3.3 · Theorem 3.4와 증명). 1998년 STOC 판의 스캔 PDF도 받았으나 글자가 깨져 2012년 판으로 읽었다. <https://www.theoryofcomputing.org/articles/v008a014/v008a014.pdf>
- Manku · Jain · Das Sarma, "Detecting Near-Duplicates for Web Crawling"(WWW 2007) — 초록 · 1절 · 2절 · 3절(3.1 · Example 3.1 · 3.1.2 · 3.2) · 4.1절. <https://www.wwwconference.org/www2007/papers/paper215.pdf>
- Leskovec · Rajaraman · Ullman, Mining of Massive Datasets 3장의 강의 슬라이드(저자 사이트, 59쪽) — 슁글 · MinHash · 띠와 행 · S자 곡선의 표. 책의 3장 PDF(스탠퍼드 주소 셋)는 응답하지 않아 열지 못했다. <http://www.mmds.org/mmds/v2.1/ch03-lsh.pdf>
- Elasticsearch Reference, "MinHash token filter" — 12-24에 받아 둔 사본과 12-31에 새로 받은 것의 본문이 같았다. <https://www.elastic.co/docs/reference/text-analysis/analysis-minhash-tokenfilter>

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64, 2026-12-31, 컨테이너 없이, 난수의 씨앗을 고정. Python 3.12.3(표준 라이브러리만)과 OpenJDK 21.0.5 Temurin.

- `shingle_lab.py`: 배포판에 들어 있는 GPL 3판 · GPL 2판 · Apache 2.0 라이선스 전문으로 슁글의 크기(글자 1 ~ 9, 낱말 1 ~ 7)와 자카드 / 앞 10%와 전체의 자카드 · 포함도 · 서명의 추정값 / 씨앗이 다른 서명의 일치 칸.
- `minhash_lab.py`: 합집합 300개, 자카드 0.10 ~ 0.90, 해시 함수 51,200개를 16 ~ 1,024칸으로 끊은 추정값의 평균 · 표준편차.
- `linear_perm.py` · `linear_where.py` · `linear_mixed_check.py`: 선형 순열 `(a·x + b) mod p`에서 0이 최솟값이 되는 비율, 연속한 정수 집합의 추정값(0.2870), 최솟값이 나온 구간, 섞은 원소의 추정값(p 둘 · 원소 묶음 셋 · 순열 40,000개씩 — 0.3281 ~ 0.3332).
- `farey_exact.py`: p가 아주 클 때 0이 최솟값이 되는 확률을 패리 수열로 계산(k = 100에서 0.0205, k = 1,000에서 0.00275).
- `containment_from_jaccard.py`: 자카드의 추정값과 두 집합의 크기로 어림한 포함도(씨앗 20개, 128칸과 1,024칸).
- `LinearCell.java` · `LinearMixedCheck.java`: 질문 4의 코드를 그대로 돌림(p = 2³¹ − 1, 칸 200,000개 — 0.2831과 0.3336).
- `lsh_bands.py`: 띠 셋의 식과 잰 비율 / 만든 문서 3,000개에서 후보 쌍의 수와 심은 쌍의 검출.
- `simhash_lab.py`: 정규 분포 초평면 6,400개의 부호 일치 비율 / 라이선스 전문의 편집과 64비트 지문의 해밍 거리(씨앗 20개) / 짧은 글 / SHA-256.
- `hamming_blocks.py`: 무작위 지문 100만 개, 16비트 블록 넷, 3비트 · 4비트를 뒤집은 질의 2,000개씩.
- `SimilarityHash.java`: 본문의 `minHash`와 SimHash를 문장 셋에 돌림.
- `builtin_hash.py`: 프로세스를 두 번 띄워 `hash()`와 서명의 앞 칸이 달라지는 것, `PYTHONHASHSEED=0`이면 같은 것.
- `question_check.py`: 질문 1의 값(서명 60칸 10,000번)과 바꾼 질문의 수.
- 실험을 고친 일. (1) 문서의 낱말을 바꿀 때 처음에는 지어낸 글자열을 넣었는데, 글자 슁글에서 사본의 자카드가 낱말 슁글보다 낮게 나오는 엉뚱한 결과가 됐다(지어낸 글자열이 새 글자 묶음을 많이 만든다). 다른 글에 실제로 나오는 낱말로 바꾸도록 고쳤다. (2) 후보 쌍 실험의 바탕 문서를 처음에는 서로 겹치지 않게 만들었더니 r = 2에서도 잘못 든 후보가 없었다. 낱말 400개짜리 사전에서 뽑아 바탕 쌍의 자카드가 0.14쯤 되게 고쳤다. (3) 짧은 글의 SimHash는 낱말 6개로 시작했으나 합이 0이 되는 비트가 많아(둘 다 0으로 처리) 낱말 7개로 바꿨다.
- 돌리지 않은 것: Elasticsearch의 `min_hash` 필터(Docker를 쓰지 않음), 실제 웹 문서의 모음, 정규 분포 초평면과 ±1 초평면의 직접 비교, 지문 10억 개 크기의 표, Rabin 지문.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/algorithm/12-hash-functions/2-summary.md` — "관련 주제·근거"의 후속에: `[35-similarity-hashing-minhash-simhash](../35-similarity-hashing-minhash-simhash/2-summary.md) — 비슷한 입력이 같은 값을 갖게 하는 해시(MinHash · SimHash · LSH)`.
- `cs/security/04-hash-functions-and-digests/3-answer.md` — "유사도 해시(SimHash 등)를 쓴다" 줄 끝에: `algorithm/35`. 같은 주제의 `2-summary.md` "관련 주제·근거"에도 한 줄.
- `cs/math/05-counting-and-birthday-bound/2-summary.md` — "후속·연결"에: `algorithm/35 6절 — 비둘기집으로 "3비트 이하로 다른 지문"을 빠짐없이 찾기`.
- `cs/ai-engineering/16-vector-index-ann/2-summary.md` — "관련 주제·근거"의 선행에: `algorithm/35 — 근사 최근접을 해시로 푸는 방법(LSH)`.
- `cs/ai-engineering/05-embeddings-and-similarity/2-summary.md` — 코사인을 다루는 자리에: `algorithm/35 5절 — 각도를 비트로 줄이는 SimHash`.
- `cs/data-structure/18-bitset/2-summary.md` — 자카드 유사도 실습 문제의 자리에: `algorithm/35 — 집합이 커서 통째로 견줄 수 없을 때의 추정(MinHash)`.
- `cs/data-structure/19-probabilistic-counting/3-answer.md` — "교집합이 필요하면 MinHash" 줄(근거 없는 추론으로 표시된 줄)에: `algorithm/35 2절`. 그 줄의 표시를 어떻게 할지는 그 글의 검증에서 정한다.
- `cs/data-structure/25-spatial-index/2-summary.md` · `cs/math/13-linear-algebra-essentials/2-summary.md` — "LSH · HNSW"라는 이름이 나오는 줄에: `algorithm/35 4절`.
- `cs/algorithm/31-edit-distance-lcs-and-diff/2-summary.md` — "관련 주제"에: `35 — 두 글을 하나하나 견주기 전에 비슷한 쌍부터 고르기`.
- `cs/algorithm/42-alg-symptom-index/2-summary.md` — 증상 표에 "중복 제거 배치가 끝나지 않음(후보 쌍 폭증)" · "배포 뒤 중복이 한 건도 안 잡힘" 줄을 넣을 때 35번으로.
- 학습 경로 설정에서 이 주제의 읽는 자리는 12-hash-functions 뒤다(설정은 이 작업 밖).

### 확인하지 못한 것

- Mining of Massive Datasets 책의 3장은 열지 못했다. 띠와 S자 곡선은 저자의 강의 슬라이드와 Har-Peled · Indyk · Motwani의 정리, 직접 돌린 실험으로 썼다.
- Broder(1997)가 실린 곳(Compression and Complexity of SEQUENCES 1997)과 Broder 외의 STOC 1998은 서로의 참고 문헌 목록("to appear")에서 읽은 것이다. 학회의 자료집을 직접 열지는 않았다. 받은 "Min-Wise Independent Permutations"는 36쪽짜리 전체판이고 어느 판(학회 · 학술지)인지는 PDF에 없다.
- "Manku 외의 계산 절차는 ±1 무작위 방향의 초평면 부호와 같은 꼴"이라는 대응은 이 글의 풀이다. Manku 외는 Charikar의 SimHash라고만 적는다. ±1 방향에서 `1 − θ/π`는 정확한 식이 아니다(반례 `(1, 0)`과 `(1, 0.5)`를 글에 적었다). 특징이 많을 때 얼마나 가까운지를 말하는 정리는 찾지 않았고, 실험 [2]에서 식의 값과 평균이 가깝다는 것만 봤다(낱말 5%를 바꾼 줄은 식 4.1에 평균 4.8로 조금 벗어난다).
- 섞은 원소에 선형 순열을 쓴 추정값은 대부분 참값의 표준오차 두 배 안이었으나, `java.util.Random`으로 a · b를 뽑은 첫 실행(칸 20,000개)에서 0.3466(약 4배)이 한 번 나왔다. 같은 씨앗으로 칸을 200,000개까지 늘리면 0.3346이었고, 난수 생성기를 `SplittableRandom`으로 바꾸면 0.3336이었다. 그 한 번의 까닭은 가리지 못했다. 글의 수는 `SplittableRandom` 판과 Python 판의 것이다.
- "선형 순열에서 구간의 끝이 유리해 교집합에서 최솟값이 덜 나온다"는 잰 값(교집합 구간 0.2866, 양 끝 20개에서 0.0316)에 기댄 설명이다. 논문은 `{0, …, k}`의 0과 `{−k/2, …, k/2}`의 0에 대한 극한만 준다.
- SimHash 실험의 특징은 낱말 2개 묶음과 나온 횟수다. Manku 외가 쓴 특징과 가중치(검색 엔진의 것)는 논문에 자세히 없다. "3비트 이하"가 알맞다는 것은 그 논문의 자료에서의 결론이고 이 글의 실험으로 다시 보인 것이 아니다.
- Elasticsearch의 `min_hash` 필터는 문서만 읽었다. 문서에 판 번호가 따로 적혀 있지 않아 "2026-12-31에 받은 문서"로만 적었다. 버킷이 비었을 때의 채우기(`with_rotation`)는 글에 쓰지 않았다.
- 표준편차 `sqrt(J(1 − J)/k)`는 칸끼리 독립이라고 놓은 식이다. 실험에서 자카드 0.9 · k = 1,024의 잰 값(0.0077)은 식(0.0094)보다 작았는데 횟수가 50번뿐이라 차이의 뜻은 가리지 못했다.

### 출처 대조

(2026-12-31) 정리 글에서 출처나 실험을 이름으로 든 문장과 표 줄 약 100개를 새로 받은 원문(Broder 1997, Broder 외, Charikar 2002, Har-Peled · Indyk · Motwani 2012, Manku 외 2007, MMDS 3장 슬라이드, Elasticsearch 문서)이나 다시 돌린 출력과 견줬다. 나머지는 설명과 유도라 논증과 반례로 따졌다. 파이썬 열과 자바 셋을 모두 다시 돌렸고, 시간과 실행마다 달라지는 `hash()`의 값 말고는 출력이 같았다. 정리 글에서 고치거나 보탠 것은 열세 곳이다. 크게는 넷이다. 첫째, 포함도에는 크기에 비례하는 요약이 있어야만 하는 것처럼 읽혔다. Broder는 정밀도를 내주면 크기를 묶을 수 있다고 적고, 자카드의 추정값과 두 집합의 크기로도 어림할 수 있다(재 보니 많이 흔들린다). 둘째, 선형 순열을 12번 글의 유니버설 해시 함수와 같은 것이라 적었으나 마지막 `mod m`이 없는 꼴이다. 셋째, SimHash의 ±1 방향에서 `1 − θ/π`는 어림이라는 것을 반례와 함께 적었다. 넷째, Theorem 11의 식과 잰 값이 다른 까닭을 패리 수열로 계산해 확인했다. 식의 수렴이 느린 것이고 계산값은 k = 1,000에서 0.00275다. 나머지는 min-wise 독립인 모임의 크기에 빠진 조건(고르게 뽑을 때), Manku 외의 수(2¹⁸개, 2³⁴은 80억이 아니라 약 172억), 횟수를 다루는 Broder의 Option A, r = 2의 후보 수, 관계없는 실제 글의 각도, 표의 한 칸, 핵심 문장 하나, `mix64`의 설명, 실험 목록이다. 정답 5 · 6 · 9번과 단계 학습의 힌트 셋(Q8 · Q9 · Q10), 정답의 요소 하나, 앞 질문의 자료에 기대던 바꾼 질문 넷을 고쳤다. 이웃 글 가운데 `data-structure/18-bitset`의 정답 글(MinHash 한 줄)과 `data-structure/25-spatial-index`의 정답 글(LSH의 짧은 정의)도 이 주제를 말하는데 어긋나는 곳은 없었다. 남은 약한 곳: 책의 3장과 학회 자료집은 열지 못했고, Elasticsearch의 필터는 돌려 보지 않았으며, SimHash의 "3비트"는 Manku 외의 자료에서만 확인된 기준이다.
