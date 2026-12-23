# cs/software-design — 학습 글 검증 기록

- 무엇을: `cs/software-design/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다. 이 영역의 주제에는 `4-study.md` 가 없어 세 파일만 보았다.
- 어떻게: 글이 근거로 든 1차 출처(논문 PDF · 저자가 공개한 발췌 · 공식 문서 · 공식 저장소 · 사이트 원문)를 직접 받아 글의 인용 · 수 · 이름과 대조했다. 실험 기록(JDK 21 컨테이너)은 다시 돌리지 못해, 출력 안의 수끼리와 출력 아래 풀이의 수를 손으로 다시 계산해 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 고치는 범위: 출처로 확인된 틀림 · 글 안의 어긋남 · 뜻이 통하지 않는 가리킴말만 고쳤다. 제목 · 질문 번호와 수 · 파일 이름은 그대로다. 구조에 관한 것은 제안으로만 남겼다.

## 묶음 01 (2026-12-23) — 01 ~ 05

기준: `origin/main` a6b11ef7 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.

### 01-complexity

본 것: `2-summary.md` 296줄 · `1-question.md` 18줄 · `3-answer.md` 75줄.

대조한 출처: Ousterhout · Martin 대담 README(복잡도의 정의 · "far-away piece of code" 대목) · nchelluri 의 장별 인용 노트(2.1 ~ 2.5 — 정의 · 세 증상 · 두 원인 · Σcₚtₚ · "zero tolerance 는 3장") · Lebrero 요약 · JDK 21 `jdeps` 문서(`-filter:package` 가 기본) · 저자 사이트의 2판 소개. 실험 출력의 수(환불 10182 = round(11200/1.10) · 보고 10181 = 11200×10/11 의 정수 나눗셈 · diff 의 줄 수 합 · jdeps 간선 5 → 10)는 다시 계산해 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:194 | 문장 | "바뀐 노드로 **들어오는 간선의 역방향 도달 집합** 크기로 근사한다" → "바뀐 노드에서 **간선을 거꾸로 따라가 닿는 노드의 집합(역방향 도달 집합)** 크기로 근사한다" | "들어오는 간선의 역방향"이 방향을 두 번 뒤집는 것처럼 읽힌다. 뜻은 같다(바로 아래 줄의 "간선을 뒤집은 그래프에서 B부터 BFS"와 같은 말). | 고침 |
| `2-summary.md`:168 | 구조 | `### 실험: 도구에는 어떤 의존이 보이나 (jdeps)` 의 환경 표기 줄이 출력 블록 **뒤**에 있다 — 규칙 글(`cs/README.md` 3절)은 출력 블록 **앞**의 `(실험, 환경, 날짜)` 꼴. 줄을 블록 앞으로 옮기고 꼴을 맞추는 안. | 규칙 글 3절 "출력 블록 앞에 라벨" | 제안 |

문장 다듬기: 1줄(위 표의 것). 그 밖에 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 02-modularity-coupling-cohesion

본 것: `2-summary.md` 268줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

대조한 출처: Parnas 1972 원문 PDF("responsibility assignment rather than a subprogram" · "its knowledge of a design decision which it hides from all others" · "to reveal as little as possible about its inner workings") · Wikipedia "Coupling (computer programming)"(단계 여섯의 이름과 차례) · "Cohesion (computer science)"(단계 일곱 · "ordinal" · "the first two types of cohesion are inferior, communicational and sequential cohesion are very good, and functional cohesion is superior" · 기능적 응집의 예 "Lexical analysis") · Crossref(Stevens 외 1974 — 13(2):115–139) · Lebrero 요약(4장의 형식 + 비형식 인터페이스 · 5장의 "slightly larger" · 시간 순 분해) · JDK 21 `jdeps` 문서. 실험의 diff 줄 수 합(A1 10/8 · A2 와 B 6/4)과 오류 수(5건 · 호출자 4파일)는 출력과 표 · 정답이 서로 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:55 | 사실 | 결합도 정의의 인용 "the measure of the strength of association established by a connection from one module to another" — 글도 "원문 미열람, 인용 2차 출처로 확인"이라고 적었다 | Stevens 외 1974 의 본문은 열지 못했다(서지만 Crossref 로 확인). 지금의 Wikipedia "Coupling" 글에는 이 문구가 없다. | 확인하지 못함 |

본 것 · 고칠 것 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 03-deep-modules-and-abstraction

본 것: `2-summary.md` 275줄 · `1-question.md` 18줄 · `3-answer.md` 73줄.

대조한 출처: 저자가 공개한 2판 발췌 PDF(그림으로 된 PDF 라 쪽을 눈으로 읽었다 — 6.1 "somewhat general-purpose" · "The word 'somewhat' is important" · 6.2 `backspace(Cursor)` · `delete(Cursor)` · `deleteSelection(Selection)` · "a large number of shallow methods" · 6.3 `insert` · `delete(Position start, Position end)` · `changePosition` · "a bit longer") · 대담 README("provide a lot of functionality but have a very simple interface" · "don't help much in terms of reducing what the programmer needs to know") · JDK 21 `Files` 문서(`newBufferedReader(Path)` = UTF-8 · `newInputStream` "will not be buffered") · jdk21u 의 `FileInputStream.java`(`read()` → 네이티브 `read0()`) · Valente "Modules Should Be Deep!"(Unix 다섯 함수) · Lebrero 요약(4장 · 7장) · Matt Duck 노트(데코레이터 · 통과 변수). 실험 B · C 의 diff 줄 수와 스택 깊이는 출력 · 표 · 정답이 서로 맞았다. 실험 A 의 범위(17 ~ 37배 · 15라운드)는 다시 돌리지 못해 글에 실린 세 라운드의 비(18.9 · 26.2 · 23.0배)가 범위 안인 것만 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `1-question.md`:8 | 질문정답 | "실험 3의 결과를" → "3번의 실험(실험 A) 결과를" | 정리 글의 실험 이름은 A · B · C 이고 "실험 3"은 없다(정리 글의 `### 3.` 은 "범용 인터페이스가 더 깊다"라 다른 것을 가리키게 된다). 질문을 하나씩 볼 때는 무엇을 가리키는지 알 수 없다. | 고침 |
| `1-question.md`:10 | 질문정답 | "실험 5에서 줄 수는" → "5번의 실험(실험 B)에서 줄 수는" | 같은 까닭 — 정리 글에 "실험 5"가 없다. | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 04-decompose-by-change

본 것: `2-summary.md` 298줄 · `1-question.md` 18줄 · `3-answer.md` 62줄.

대조한 출처: Parnas 1972 원문 PDF(두 분해의 모듈 이름 · 분해 2 의 함수 `CHAR` · `WORDS` · `CSCHAR` · `CSSETUP` · `ALPH` · `ITH` · 바뀔 결정 다섯과 판정 — "confined to one module in both" · "changes in every module" · 넷째는 분해 1 에서 정렬 · 출력도 · 다섯째는 "difficult" · 순환 이동의 차례를 정한 것이 설계 오류라는 대목과 "identify the original line" · "make each major step in the processing a module" · 실행 표현이 같을 수 있다는 대목) · InformIT 의 『Righting Software』 목차(2장의 절 셋)와 공개 발췌(2019-12-17 · "Decompose based on volatility" · "affects multiple (if not most) of the components" · "swallowing a live hand grenade") · Lebrero 요약(5장의 시간 순 분해). 실험의 diff 줄 수 합(분해 1: 9/34 · 분해 2: 6/14)과 도달 가능 집합(둘 다 5)은 간선 목록으로 다시 세어 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `1-question.md`:11 | 질문정답 | "실험 5와 어떻게 이어지나?" → "5번의 실험(변경 ②)과 어떻게 이어지나?" | 정리 글에 "실험 5"는 없다 — 가리키는 것은 실험의 "변경 ②"(원래 줄 번호)다. | 고침 |
| `3-answer.md`:52 | 질문정답 | "실험 5에서 분해 2가" → "5번의 실험(변경 ②)에서 분해 2가" | 위와 같다(같은 줄의 뒤쪽은 이미 "변경 ②"라고 부른다). | 고침 |
| `2-summary.md`:253 | 이해 | "실험의 분해 1처럼 5파일 중 5파일 수정." → "실험의 분해 1처럼 공유 형식을 아는 다섯 파일이 모두 수정된다." | 실험의 간선 목록에는 `Main` 까지 여섯 클래스가 있고 diff 에는 다섯 파일만 있다 — "5파일 중 5파일"은 실험과 어긋난다. 144줄의 말("공유 형식을 아는 다섯 파일이 모두 바뀌었다")에 맞췄다. | 고침 |
| `2-summary.md`:195 | 이해 | "실제로 바뀐 파일은 5개와 1개였다." 뒤에 "분해 1의 5개는 `Core` 자신과 그것에 의존하는 넷이고(`Main`은 바뀌지 않았다), 분해 2의 1개는 `LineStorage` 자신뿐이다."를 덧붙임 | 도달 가능 집합의 5(`Main` 포함 · `Core` 제외)와 바뀐 파일의 5(`Core` 포함 · `Main` 제외)는 수만 같고 든 것이 다르다 — 그대로 두면 "닿는 다섯이 모두 바뀌었다"로 읽힌다. diff 목록과 간선 목록에서 확인. | 고침 |
| `2-summary.md`:243 | 구조 | 장애 1 의 제목 "요구 1건에 파일 12개"의 12 가 본문에 없다(본문은 "여러 파일"). 제목은 바꾸지 못하므로, 본문에 "(예시) 12개" 한 줄을 넣거나 다음에 제목을 손볼 때 수를 빼는 안. | 제목과 본문의 어긋남(불변식 1 — 제목은 그대로 둔다) | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 05-connascence

본 것: `2-summary.md` 272줄 · `1-question.md` 18줄 · `3-answer.md` 64줄.

대조한 출처: connascence.io 의 홈 · Strength · Locality · Degree · 종류 아홉 쪽 · About(원문을 받아 정의 문장과 예를 하나씩 대조) · Crossref(Page-Jones 1992 — 35(9):147–151) · Wikipedia "Connascence" · JEP 358(JDK 14 · 처음에는 기본 꺼짐) · OpenJDK 저장소(커밋 "8233014: Enable ShowCodeDetailsInExceptionMessages by default" 2020-06-18 · `globals.hpp` 의 기본값이 jdk-14-ga 에서 false · jdk-15-ga 에서 true — 버그 추적기의 쪽은 막혀 저장소로 대신 확인). 실험 A · B 의 잔액과 실험 C 의 수(grep 6줄 가운데 3곳 · javac 3건)는 출력을 줄마다 세어 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:39 | 사실 | "정적 타입 언어에서는 대개(항상은 아니다) 컴파일러가 잡는다" → "… 흔히(항상은 아니다) 컴파일러가 잡는다" | <https://connascence.io/type.html> "these issues are often (but not always) caught by the compiler" — "대개"는 원문의 often 보다 넓다. | 고침 |
| `2-summary.md`:266 | 사실 | "(Aloha on Rails, 같은 제목의 앞선 강연은 2009)" → "(Aloha on Rails, 앞선 강연 "The Grand Unified Theory"는 2009)" | <https://connascence.io/pages/about.html> 의 목록 — "Grand Unified Theory of Software Design. A 45 minute talk given at 'Aloha on Rails'." · "The Grand Unified Theory. An earlier talk from 2009." 제목이 같지 않다. | 고침 |
| `2-summary.md`:191 | 이해 | "같은 타입 인자가 셋 이상이면 의심" → "같은 타입 인자가 둘 이상이면 의심" | 바로 아랫줄이 `AccountId` 둘을 두고 "위치 커너선스 남음"이라 하고, 실험 A 도 `String` 둘로 반대 송금이 났다 — "셋 이상"은 같은 블록 · 같은 글과 어긋난다. | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 01 의 합

- 본 줄: 1,841줄(다섯 주제 · 세 파일씩).
- 고침 10: 사실 2 · 질문정답 4 · 낡음 0 · 이해 3 · 문장 1. 구조 제안 2 · 확인하지 못함 1.
- 질문의 글을 고친 곳 셋: 03 의 4번 · 6번, 04 의 7번(셋 다 없는 "실험 N"을 가리키던 것).
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 9 / 정답 9 로 앞뒤 같음 · 파일 목록 같음.

### 다음 묶음이 알아야 할 것

- 이 영역의 질문 · 정답은 "실험 N"을 **N번 질문의 실험**이라는 뜻으로 쓰는 버릇이 있다. 정리 글의 실험 이름(A · B · C 나 "변경 ②")과 맞지 않으면 "N번의 실험(정리 글의 이름)" 꼴로만 고친다.
- 도달 가능 집합 · 바뀐 파일 수처럼 **수만 같고 든 것이 다른** 비교가 있다 — 간선 목록과 diff 목록에서 원소를 직접 세어 본다.
- 저자가 공개한 APOSD 2판 발췌는 글자 층이 없는 그림 PDF 다(쪽을 그림으로 읽어야 한다). connascence.io 의 종류 쪽 주소는 `/pages/` 가 아니라 뿌리 바로 아래(`/name.html` 꼴)이고 About 만 `/pages/about.html` 이다.
