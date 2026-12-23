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

## 묶음 02 (2026-12-23) — 06 ~ 10

기준: `origin/main` a6b11ef7 · 묶음 01 의 끝 ab7be9e7 위에서 시작 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 실험(JDK 21 · PMD 7.28.0 · google-java-format 1.37.0 컨테이너)은 다시 돌리지 못해, 출력 안의 수끼리와 출력 아래 풀이 · 정답의 수를 손으로 다시 계산해 대조했다.

### 06-clean-code

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 75줄.

대조한 출처: pragprog 의 『Beyond Legacy Code』 쪽(목차 "Practice 5: Create CLEAN Code" 와 "Quality Code is Cohesive / Loosely Coupled / Encapsulated / Assertive / Non-Redundant" · "Published: July 2015") · 『The Pragmatic Programmer』 20주년판 Topic 9 발췌 PDF("Every piece of knowledge must have a single, unambiguous, authoritative representation within a system." · "Not All Code Duplication is Knowledge Duplication" · `validate_age` 와 `validate_quantity` · "That's a coincidence, not a duplication.") · Fowler bliki "TellDontAsk"(5 September 2013 · "But personally, I don't use tell-dont-ask. I do look to co-locate data and behavior") · "AnemicDomainModel"(25 November 2003) · PMD 7.28.0 design 규칙 문서(`CouplingBetweenObjects` threshold 20 · `GodClass` 의 WMC · ATFD · TCC) · CPD 문서(`--minimum-tokens` Required · `--ignore-identifiers`) · i-programmer 서평(부록 "Code Qualities"). 실험 A 의 diff 합(Ask 2+3+3+2 = 10 줄 추가 · 3 줄 삭제 · 4 파일 / Tell 4+3 = 7 · 2 · 2 파일)과 실험 B · C 의 수는 출력 · 풀이 · 정답이 서로 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:20 | 구조 | 쉬운 예가 "다섯 항목으로 점검"이라 하고 넷(C · L · E · N)만 든다 — A(단정적)에 맞는 공구함의 예를 하나 더하는 안. | 글 안의 수와 든 것의 어긋남. 새 비유를 지어 넣는 일이라 고치지 않았다. | 제안 |

본 것 · 고칠 것 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 07-naming

본 것: `2-summary.md` 252줄 · `1-question.md` 17줄 · `3-answer.md` 65줄.

대조한 출처: APOSD 2판 커뮤니티 번역 사이트의 영문 14장(절 제목 14.1 ~ 14.4 · 14.6 · 14.7 과 결론의 "their first guess about its behavior, made without much thought, will be correct")과 요약 쪽("Vague Name: the name of a variable or method is so imprecise that it doesn't convey much useful information" · "Hard to Pick Name: it is difficult to come up with a precise and intuitive name for an entity") · Gerrand "What's in a name?"(October 2014 · "The greater the distance between a name's declaration and its uses, the longer the name should be." · "Prefer i to index" · "Prefer b to buffer" · `RuneCount` 안의 `count`) · Fowler bliki "UbiquitousLanguage"(31 October 2006 · "a common, rigorous language between developers and users") · PMD 7.28.0 codestyle 규칙 문서(`ShortVariable` 의 XPath `string-length(@Name) < $minimum` 과 for · catch · 람다 제외 · `LongVariable` 의 `> $minimum` · minimum 17 · `LinguisticNaming`) · Crossref(Arnaoudova 외 — doi 10.1007/s10664-014-9350-8 · Empirical Software Engineering 21(1)) · Manning 의 Hermans 8장 쪽(장 제목 · 8.4.1 · 8.5.1 의 제목) · Google eng-practices 의 Naming 절. 실험 A 의 7건(출력을 줄마다 세었다)과 실험 B 의 금액(10,000원의 15% = 1,500 · 10% 적용가 9,000 · 15% 적용가 8,500)은 출력 · 풀이 · 정답이 서로 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:119 | 사실 | 실험 B 출력의 이름표에 적힌 명령 `grep -rhoiE '\b(customer\|member\|user)\b' src \| sort \| uniq -c` 는 대소문자를 그대로 내보내므로 타입 이름 `Customer` 가 따로 한 줄 나와야 하는데, 출력에는 소문자 `customer` 8 한 줄뿐이다 — 실험 스크립트가 소문자로 바꾸는 단계(진단 명령 절의 `tr 'A-Z' 'a-z'`)를 거쳤고 이름표에서만 빠진 것으로 보인다. | 실험 스크립트가 저장소에 없어 확인할 수 없다. 실험 기록은 지어 고치지 않는다. | 확인하지 못함 |

본 것 · 고칠 것 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 08-function-design

본 것: `2-summary.md` 305줄 · `1-question.md` 18줄 · `3-answer.md` 73줄.

대조한 출처: Fowler bliki "CommandQuerySeparation"(5 December 2005 · "Meyer likes to use command-query separation absolutely, but there are exceptions. Popping a stack is a good example" · "the next method both gives the next item in the collection and advances the iterator. Personally I'd much prefer a style that has separate advance and current methods") · "FlagArgument"(23 June 2011 · `book(martin, false)` 와 `regularBook(martin)` · "Tangled Implementation" 절의 숨긴 구현) · "FunctionLength"(30 November 2016 · "the separation between intention and implementation") · refactoring.com 카탈로그(글이 든 리팩터링 이름 일곱이 모두 있다) · APOSD 2판 영문 9장(9.8 의 Martin 인용 · "once a function gets down to a few dozen lines" · "conjoined functions" · "Depth is more important than length" · 각주 "Pearson Education, Inc., Boston, MA 2009") · Ousterhout · Martin 대담 README("between September 2024 and February 2025" · `isMultipleOfNthPrimeFactor` 의 부작용과 "Now that you've pointed it out I don't like it much" · Method Length Summary 의 "lacks guardrails" · "applied with judgment" · "we disagree on the relative weighting of those two values") · SonarSource 백서("29 August 2023, Version 1.7" · "Increment (add one) for each break in the linear flow of the code" · "Increment when flow-breaking structures are nested") · PMD 7.28.0 design 규칙 문서(`ExcessiveParameterList` minimum 10 · `CyclomaticComplexity` ">= 10" 과 클래스 합 80 · "decision points in a method, plus one for the method entry" · `CognitiveComplexity` 15 · `NPathComplexity` 200). 실험 A 의 흐름(끔: 판정이 옛값 10,000 → 500원 · 켬: 로그가 옛값을 먼저 읽어 판정은 10,100 → 0원) · 실험 B 의 인자 자리 · 실험 C 의 수(순환 합 2+1+4+5 = 12 · 최댓값 5 · 5 · 6 · `sql()` 의 1+2+1 = 4)는 출력 · 풀이 · 정답이 서로 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:82 | 이해 | "흐름 단절마다 +1" → "흐름 단절(`if`·반복문·`catch`처럼 위에서 아래로 곧게 읽히던 흐름이 끊기는 곳. 조기 `return`은 세지 않는다)마다 +1" | "흐름 단절"은 백서의 "break in the linear flow" 를 옮긴 낱말인데 풀이 없이 나왔다. 백서 <https://www.sonarsource.com/docs/CognitiveComplexity.pdf> 의 "Increment for breaks in the linear flow" 절이 드는 것(조건문 · 반복문 · catch 등)으로 한 번 풀었다. 처음 풀이는 "끊기는 곳마다"만 적어 바로 앞의 가드 절 `return`도 세는 것으로 읽힐 수 있어, 출처 대조에서 예외를 덧붙였다(같은 백서 "Jumps to labels" 절: "because an early return can often make code much clearer, no other jumps or early exits cause an increment"). | 고침 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 09-comments-and-conventions

본 것: `2-summary.md` 286줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

대조한 출처: APOSD 2판 영문 12장(12.6 의 Martin 인용 · "comments do not represent failures" · `isLeastRelevantMultipleOfNextLargerPrimeFactor`) · 13장(제목 · 13.8 의 "'obvious' is from the perspective of someone reading your code for the first time (not you)" · "if a reader thinks it's not obvious, then it's not obvious") · 16장(16.5 의 제목) · 17장("similar things are done in similar ways, and dissimilar things are done in different ways" · "cognitive leverage" · 17.4 의 "work to decide on conventions, work to create automated checkers") · 대담 README 의 Comments Summary("5-10x more lines of comments" · "You agree for public APIs, but see little need to comment interfaces that are internal to the team" · "missing comments are a much greater cause of lost productivity" · "implementation code only needs comments when the code is nonobvious") · Boswell · Foucher 5장 발췌 PDF("Don't comment on facts that can be derived quickly from the code itself." · `CleanReply` → `EnforceLimitsFromRequest` · "director commentary" · TODO · FIXME · HACK · XXX · "do whatever helps the reader understand the code more easily" · "Don't Comment Just for the Sake of Commenting") · Google eng-practices `looking-for.md`(Comments · Style 절) · 『The Pragmatic Programmer』 발췌 PDF 의 "Duplication in Documentation"("The intent of this function is given twice") · 『Refactoring』 1판 샘플 PDF 의 Comments 절 · google-java-format 의 README(지금의 판과 `v1.37.0` 태그의 판 · 커밋 이력) · Google Java Style("Block indentation: +2 spaces" · "Column limit: 100"). 실험 A 의 합(31+25 = 56 · 22+16 = 38)과 실험 B 의 대기(100+200+400+800 = 1,500ms · 주석 기준 100+200 = 300ms)는 출력 · 풀이 · 정답이 서로 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:79 · 282 | 낡음 | "알고리즘 설정을 일부러 두지 않는다("There is no configurability … a deliberate design decision", README)" → "포매팅 알고리즘의 설정을 일부러 거의 두지 않는다. 실험에 쓴 1.37.0의 README는 "There is no configurability …"이라고 적었다. 2026-11-02에 고친 README는 "almost no configurability"로 바꾸고 몇 안 되는 옵션(`--style=google\|aosp`, `--max-line-length` 등)을 적는다. 줄을 어디서 나누는지 같은 핵심 결정은 지금도 설정할 수 없다("deliberately not configurable")." · 근거 목록의 "설정 없음 원칙"도 "설정을 거의 두지 않는 원칙 — 1.37.0 태그와 2026-11-02 뒤의 판을 대조"로. | <https://github.com/google/google-java-format> 의 README — `v1.37.0` 태그: "There is no configurability as to the formatter's algorithm for formatting." · 지금(커밋 056a0ac101 · 2026-11-02 "Document configuration options in the google-java-format README."): "There is almost no configurability as to the formatter's algorithm for formatting. This is a deliberate design decision … See Configuration for the few options that are available." · Configuration 절: "Its core formatting decisions, like where lines break and how much continuation lines are indented, are deliberately not configurable." | 고침 |

그대로 둔 것: 9번 질문은 "리뷰어에게 요구하는 두 가지"라 묻는데 둘째(큰 스타일 변경을 따로 보낸다)는 원문에서 "The author of the CL should not …"로 작성자를 주어로 쓴다. 리뷰어 지침 글 안의 문장이고 답이 하나로 정해져 질문은 고치지 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 10-code-smells

본 것: `2-summary.md` 273줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: Pearson 의 2판 목차 PDF(3장의 절 스물넷을 차례대로 대조) · 1판 샘플 PDF("In our experience no set of metrics rivals informed human intuition." · "Divergent change is one class that suffers many kinds of changes, and shotgun surgery is one change that alters many classes." · "a one-to-one link between common changes and classes" · "it's easy to miss an important change" · "Brian Foote suggested this name" · Collapse Hierarchy · Inline Class · Remove Parameter · Rename Method · Strategy 와 Visitor · "comments often are used as a deodorant" · Comments 절의 끝 문단) · Fowler bliki "CodeSmell"(9 February 2006 · "A code smell is a surface indication that usually corresponds to a deeper problem in the system. The term was first coined by Kent Beck while helping me with my Refactoring book.") · Mäntylä 의 분류 쪽(다섯 묶음의 스멜을 하나씩 대조 · 인용 논문 "vol. 11, no. 3, 2006, pp. 395-431" · Message Chains 와 Middle Man 의 설명) · Crossref(Mäntylä · Lassenius 2006 — 11(3):395–431) · JDeodorant README("Feature Envy, Type/State Checking, Long Method, God Class and Duplicated Code") · refactoring.com 카탈로그(처방 표의 이름) · PMD 7.28.0 규칙 문서(`UnusedFormalParameter` 의 "by default, this rule only considers private methods" 와 `checkAll` false · `LawOfDemeter` 의 getter 차수 · `DataClass` · `ExcessiveParameterList` · Java 규칙 목록에 "Envy" 가 든 이름 없음). 1판 22 − 2 + 4 = 24 와 이름 바뀐 넷 · 실험 A 의 파일 수(src 5 와 8) · 실험 B 의 심은 여덟과 잡힌 넷(타입 정보를 주면 다섯)은 목록 · 출력 · 정답이 서로 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:145 | 질문정답 | "못 잡은 것: Feature Envy, Repeated Switches(…" → "못 잡은 것: Feature Envy(PMD 7.28.0 Java 규칙 목록에 이 스멜을 직접 찾는 규칙이 없다. 판정하려면 메서드가 어느 클래스의 데이터를 더 쓰는지 봐야 한다), Repeated Switches(…" | 7번 질문이 "못 잡은 것과 그 이유"를 묻고 정답은 Feature Envy 의 이유를 적는데 정리 글에는 그 이유가 없었다(다른 셋만 이유가 있다). PMD 7.28.0 의 Java 규칙 목록 <https://docs.pmd-code.org/pmd-doc-7.28.0/pmd_rules_java.html> 에 Feature Envy 를 이름으로 한 규칙이 없음을 확인. | 고침 |
| `2-summary.md`:84 | 질문정답 | Comments 의 풀이에 "그래서 먼저 리팩터링(Extract Method·Rename Method·Introduce Assertion)으로 주석이 필요 없게 해 보라고 한다. 주석을 쓰기 좋은 때로는 무엇을 해야 할지 모를 때 확신이 없는 곳을 적는 것과, 왜 그렇게 했는지 적는 것을 든다"를 덧붙임 | 10번 정답이 드는 리팩터링 셋과 "무엇을 해야 할지 모를 때"가 정리 글에 없었다. 1판 샘플 PDF <https://ptgmedia.pearsoncmg.com/images/9780201485677/samplepages/9780201485677.pdf> 의 Comments 절: "try Extract Method … use Rename Method … use Introduce Assertion" · "A good time to use a comment is when you don't know what to do. In addition to describing what is going on, comments can indicate areas in which you aren't sure. A comment is a good place to say why you did something." 처음에는 "제자리인 때는 둘이다"라고 적었으나 원문은 수를 한정하지 않아 출처 대조에서 바로잡았다. | 고침 |

그대로 둔 것: 61줄의 2003 → 2006 분류 변경은 글이 스스로 "2003 논문 원문 미열람 [?]"로 표시했다 — 이번에도 2003 논문은 열지 못했고 표시를 그대로 두었다(수에 넣지 않았다).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 02 의 합

- 본 줄: 1,872줄(다섯 주제 · 세 파일씩).
- 고침 4: 사실 0 · 질문정답 2 · 낡음 1 · 이해 1 · 문장 0. 구조 제안 1 · 확인하지 못함 1.
- 질문의 글을 고친 곳: 없음. 고친 곳은 모두 정리 글이다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 9/9 · 8/8 · 9/9 · 9/9 · 10/10 으로 앞뒤 같음 · 파일 목록 같음.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- 06 ~ 10 은 실험 이름을 A · B · C 로 일관되게 써서 묶음 01 의 "실험 N" 어긋남이 없었다. 대신 **정답이 1판 원문에서 더 가져온 것**(리팩터링 이름 · 한 가지 경우 더)이 정리 글에 없는 꼴이 있었다 — 정답의 줄을 하나씩 정리 글에서 찾아본다.
- 글이 따옴표로 옮긴 **도구 README 의 문장**은 판이 올라가며 바뀐다(google-java-format 은 2026-10-30 에 2.0.0 이 나오고 11-02 에 README 가 바뀌었다). 태그의 판과 지금의 판을 둘 다 받아 대조한다. PMD 는 글이 7.28.0 문서를 판 번호가 든 주소로 가리켜 그대로 맞았다(지금의 판은 7.30.0).
- APOSD 2판 커뮤니티 번역 사이트의 영문판은 장마다 도입과 몇 절의 본문만 싣는다(나머지는 절 제목뿐). 요약 쪽 주소는 `summary.html` 이다.

## 묶음 03 (2026-12-23) — 11 ~ 15

기준: `origin/main` a6b11ef7 · 묶음 02 의 끝 44cd2d8d 위에서 시작 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 실험(JDK 21 · git 2.43.0 · PMD 7.28.0 컨테이너)은 다시 돌리지 못해, 출력 안의 수끼리(`git diff --stat` 의 파일별 줄 수와 합 · 영수증의 줄 합 · 할인 계산)와 출력 아래 풀이 · 정답의 수를 손으로 다시 계산해 대조했다.

### 11-when-to-abstract

본 것: `2-summary.md` 289줄 · `1-question.md` 18줄 · `3-answer.md` 89줄.

대조한 출처: Metz "The Wrong Abstraction" <https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction>("Posted on January 20, 2016" · "I originally wrote the following for my Chainline Newsletter" · "My RailsConf 2014 "all the little things" talk included a section where I asserted: duplication is far cheaper than the wrong abstraction" · "prefer duplication over the wrong abstraction" · "sunk cost fallacy" · "If you find yourself passing parameters and adding conditional paths through shared code, the abstraction is incorrect. It may have been right to begin with, but that day has passed." · "Although it occasionally makes sense to accumulate a few conditionals to gain insight into what's going on" · 되돌리는 세 단계 "Re-introduce duplication by inlining … Within each caller, use the parameters being passed to determine the subset … Delete the bits that aren't needed") · 『The Pragmatic Programmer』 20주년판 발췌 PDF("Tip 15 DRY—Don't Repeat Yourself" · "we did a poor job of explaining" · "it's a tiny and fairly trivial part" · "Here's the acid test: when some single facet of the code has to change, do you find yourself making that change in multiple places, and in multiple different formats?" · "That's a coincidence, not a duplication.") · 『Refactoring』 2판 출판사 미리보기 PDF 의 목차(2장 "When Should We Refactor?") · 글이 2차 출처로 밝힌 두 곳(Don Roberts 의 지침 인용 · "Three strikes, then you refactor.") · Wikipedia "Rule of three"("Three strikes and you refactor" 표기) · refactoring.com 카탈로그(Inline Function · Extract Function). 실험 출력의 `git diff --stat` 은 파일별 줄 수와 합이 맞았다(12 = 9+3 · +12/−6 · 되돌리기 +17/−21) · 12,000/11 = 1,090.9 → 1,091.

본 것 · 문제 없음.

그대로 둔 것: 8번 질문의 `XxxHelper2` 와 정리 글의 `XxxUtil2` · `XxxHelper` 는 이름만 조금 다르고 뜻이 같아 고치지 않았다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 12-simple-design-and-yagni

본 것: `2-summary.md` 236줄 · `1-question.md` 18줄 · `3-answer.md` 85줄.

대조한 출처: Fowler bliki "BeckDesignRules" <https://martinfowler.com/bliki/BeckDesignRules.html>(2 March 2015 · "in the late 1990's" · "Passes the tests / Reveals intention / No duplication / Fewest elements" · "the first edition of The White Book (p 57)" 와 그 판의 네 줄 · "I've always seen their order as unimportant, since they feed off each other" · 각주 "In the rare case they are in conflict (in tests are the only examples I can recall), empathy wins over some strictly technical metric." · "Ironically the extra complexity of all of these elements usually made the system harder to modify") · "Yagni" <https://martinfowler.com/bliki/Yagni.html>(26 May 2015 · "three classes of presumptive features, and four kinds of costs" · "your odds are at least ⅔" 와 각주의 Kohavi "only ⅓ of them improved the metrics" · "Using lookup tables for error messages rather than inline literals" · "without them yagni turns from a beneficial practice into a curse" · "Yagni requires (and enables) malleable code." · "the second edition refers to the related notion of "incremental design"") 와 그 글의 그림 `images/yagni/sketch.png`. 실험 출력의 수(spec-v2 +20/−8 의 파일별 합 · VIP 20,000 → 19,000 → 18,050 · 대조 30,000 → 29,000 → 28,130 · 2^20 = 1,048,576)는 다시 계산해 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:54 ~ 63 · 69 · `3-answer.md`:19 ~ 24 | 사실 | 세 부류와 비용의 짝 — "필요 없었다 → build + carry · 맞게 만들었다 → delay + carry · 틀린 모양 → repair" → "필요 없었다 → build + delay + carry · 맞게 만들었다 → delay + carry · 틀린 모양 → repair + delay + carry". 정리 글의 그림에 두 줄을 더하고 출처 줄에 "글의 그림은 delay·carry를 세 부류 모두에 잇는다. build는 필요 없던 기능에만, repair는 틀리게 만든 기능에만 잇는다"를 덧붙임. 2번 정답의 그림과 풀이도 같게. | Fowler "Yagni" 의 그림(`sketch.png`): "Wrong feature" → "Cost of building" 과 묶음 [Cost of carry + Cost of delay] · "Right feature, built wrong" → "Cost of repair" 와 같은 묶음 · "Right feature, built right" → 같은 묶음. 본문도 "Should we never need the piracy-pricing software, we'll incur a cost of carry on every feature built until we remove the piracy-pricing feature". 글은 Fowler 의 짝이라고 밝히고 delay 와 carry 를 일부 부류에서 뺐다. | 고침 |

그대로 둔 것: 3번 질문의 "(가) 아직 없는 해적 보험 가격 계산"은 Fowler 의 예인데 정리 글에는 이 예가 없다. "아직 없는"이라는 말로 추정 기능임을 알 수 있어 질문은 고치지 않았다. 9번 정답의 "저주(curse)"와 1번 정답의 "그가 떠올린 예는 테스트 코드뿐"은 정리 글에 없는 덧붙임이지만 원문과 맞고, 질문이 묻는 답(인용 문장 · "empathy wins")은 정리 글에 있다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 13-refactoring

본 것: `2-summary.md` 263줄 · `1-question.md` 18줄 · `3-answer.md` 77줄.

대조한 출처: Fowler bliki "DefinitionOfRefactoring" <https://martinfowler.com/bliki/DefinitionOfRefactoring.html>(1 September 2004 · 명사 · 동사 정의 둘 다 "without changing its observable behavior") · 『Refactoring』 2판 출판사 미리보기 PDF(목차의 2장 절 다섯 · "Chapter 4: Building Tests" · 1장 본문 "Before you start refactoring, make sure you have a solid suite of tests. These tests must be self-checking." · "Refactoring changes the programs in small steps, so if you make a mistake, it is easy to find where the bug is." · "I commit after each successful refactoring … I then squash changes into more significant commits before I push" · "I'll revert to my last good commit and redo what I just did with smaller steps. That works because I commit so frequently and because small steps are the key to moving quickly") · refactoring.com 카탈로그(글이 든 리팩터링 다섯). 실험 출력의 수(영수증 #8 의 줄 합 30,378 + 67,696 + 106,696 = 204,770 · 범인 커밋 +2/−1 = 3줄과 +18/−8 = 26줄 · 호출처 18 + 선언 1 = +19/−19 와 7파일 · migrate 의 6파일 × 3줄 + `BulkService` 1줄)는 다시 계산해 맞았다.

본 것 · 문제 없음.

그대로 둔 것: 실험 B 끝의 "기능 1·3의 변경이 사라진다"는 기능 커밋 셋 가운데 어느 둘이 기존 줄을 고쳤는지 글에 적혀 있지 않아 번호를 대조할 수 없었다(실험 스크립트가 저장소에 없다). 어긋남이 드러난 것은 아니어서 수에 넣지 않았다. 「The Two Hats」의 풀이는 글이 스스로 "본문은 열지 못했다 [?]"로 표시했고 이번에도 미리보기에 그 절의 본문이 없어 표시를 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 14-tidy-first

본 것: `2-summary.md` 224줄 · `1-question.md` 18줄 · `3-answer.md` 86줄.

대조한 출처: Beck "Structure & Behavior" <https://newsletter.kentbeck.com/p/structure-and-behavior>(Feb 09, 2021 · "one thing separates them and it's not a little thing: reversibility" · "Don't like my extracted helper function? Inline it." · "Reversible decisions don't need the same level of scrutiny" · "expensive-to-reverse structure changes, like extracting a service") · "Management: Separate Tidying" <https://newsletter.kentbeck.com/p/management-separate-tidying>(Mar 15, 2022 · 공개된 도입부 "Reviewers complain that my PRs are too long.") · Fowler "An example of preparatory refactoring" <https://martinfowler.com/articles/preparatory-refactoring-example.html>(05 January 2015) · Beck 의 트윗(2012-09-25 — 공개 끼워 넣기 주소로 본문 확인) · 글이 2차 출처로 밝힌 독자 요약 두 곳(1 ~ 3부의 장 이름 · "Never / Later / After / First" 의 기준 · "Constantine's equivalence: cost(sw) ~= cost(changes) ~= cost(big changes) ~= coupling" · "with as few tidying per PR as possible"). 출판사 쪽의 목차는 이번에도 열리지 않아(403) 글의 `[?]` 표시를 그대로 두었다. 실험 출력의 수(섞은 커밋 21 + 23 = 44줄 · 정리 커밋 43줄 · 회원 40일 × 100 = 4,000 → 상한 3,000 · 비회원 40일 × 200 = 8,000 → 상한 5,000)는 다시 계산해 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:69 | 사실 | "Fowler …(2015-01-05)이 이 문장을 인용하며" → "…이 이 트윗을 "make the change easy, then make the easy change"로 줄여 인용하며" → 처음 문장으로 되돌림 | Fowler 의 글은 두 번 인용한다. 앞부분에서는 "as Kent Beck pithily put it "make the change easy, then make the easy change""로 줄여 옮기고, 끝의 "Final Thoughts" 절에서는 "for each desired change, make the change easy (warning: this may be hard), then make the easy change"를 인용 상자로 그대로 싣는다 <https://martinfowler.com/articles/preparatory-refactoring-example.html>. 처음 문장이 맞았다. | 되돌림 |
| `2-summary.md`:58 | 구조 | 절 제목 `### 3. 언제 정리하나 — 먼저·나중·나중에 따로·안 함 (Part II)` 의 "나중"이 본문 · 질문 · 정답의 "바로 뒤(After)"와 다르다. 제목을 "먼저·바로 뒤·나중에 따로·안 함"으로 맞추는 안. | 같은 절의 그림과 3번 질문 · 정답 · 핵심 문장이 모두 "바로 뒤"라 쓴다. 제목은 바꾸지 않는 자리라 고치지 않았다. | 제안 |
| `2-summary.md`:196 | 이해 | 장애 4 의 원인 예("`d > 0`의 반대를 … `d < 0`으로 써서 d = 0이 본문으로 들어감")는 이 글의 연체료 함수에서는 숫자를 바꾸지 않는다 — d = 0 이면 본문이 0 × 일당 = 0 을 내어 가드 절의 0 과 같다. "현상: 숫자가 달라졌다"와 이어지게, 본문이 0일 때 0 이 아닌 값을 내는 예(예: 기본 수수료를 더하는 본문)로 바꾸거나 "본문이 0일 때도 0을 내면 드러나지 않는다"를 덧붙이는 안. | 글의 `lateFee` 코드로 계산: `Math.min(0 * perDay, CAP)` = 0. 일반론으로는 맞는 문장이고 새 예를 지어 넣는 일이라 고치지 않았다. | 제안 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0. (사실로 고쳤던 1은 되돌렸다)

### 15-error-handling-design

본 것: `2-summary.md` 279줄 · `1-question.md` 18줄 · `3-answer.md` 74줄.

대조한 출처: 『Effective Java』 3판 Pearson 목차 PDF(Item 49 · 73 · 75 · 76 · 77 의 제목) · Item 77 을 옮긴 2차 자료("the catch block should contain a comment explaining why it is appropriate to do so, and the variable should be named ignored") · PMD errorprone 규칙 문서 <https://pmd.github.io/pmd/pmd_rules_java_errorprone.html>(`EmptyCatchBlock` 의 `allowExceptionNameRegex` 기본값 `^(ignored|expected)$` · `allowCommentedBlocks` false) · sonar-java 소스(`@Rule(key = "S2139")` · 메시지 "Either log this exception and handle it, or rethrow it with some contextual information.") · Spring Framework 6.2.x 소스 `ExceptionHandlerMethodResolver`(`resolveExceptionMapping` 이 예외 자체의 타입으로 먼저 찾고 없을 때만 `getCause()` 로 내려간다 · `ExceptionDepthComparator` 와 `MediaType`) 와 main 갈래의 같은 파일(같은 꼴) · Spring 문서 "Exceptions"("a root exception match is generally preferred to a cause exception match" · "a cause match on a higher-priority @ControllerAdvice bean is preferred to any match (for example, root) on a lower-priority @ControllerAdvice bean") · "Error Responses"("RFC 9457" · 문서의 판 7.1.1) · `ProblemDetail.java`(`@since 6.0`) · APOSD 저자 페이지(2판의 큰 변경 셋) · 글이 2차 출처로 밝힌 요약 두 곳(기법 넷의 이름 · 파일 삭제와 `substring` 의 예 · "you can go too far says the author") · refactoring.com 카탈로그(글이 든 셋). 실험 출력의 수(20건 가운데 4의 배수 5건 · 저장 15건)는 다시 계산해 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:131 | 이해 | 기법 표의 "요청 경계의 핸들러 하나(1절의 B)" → "…(실험 1의 B)" | A · B 는 `### 실험 1` 의 두 설계 이름이고 `### 1. 세 자리` 절에는 B 가 없다. 글의 다른 곳(장애 1 의 "실험 1의 A")과 같은 가리킴말로 맞췄다. | 고침 |
| `2-summary.md`:178 · 191 | 낡음 | "`ProblemDetail`은 Spring Framework 6.x의 RFC 9457 응답 표현이다" → "…6.0부터 있는 RFC 9457 응답 표현이다(…, 2026-12에 연 7.1.1판). 6.0이 나온 때의 문서는 앞선 표준인 RFC 7807로 적었고, RFC 9457이 그것을 대신했다" · 코드 주석 "(Spring Framework 6.x)" → "(Spring Framework 6.0 이상)" | 지금의 판은 7.x 다 — 문서 <https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html> 의 판 표시가 7.1.1 이고 "ProblemDetail — representation for an RFC 9457 problem detail"이라 적는다. 클래스는 `@since 6.0`(공식 저장소 main 갈래의 `ProblemDetail.java`). 같은 파일의 v6.0.0 은 "Representation for an RFC 7807 problem detail"이라 적고, RFC 9457(2023-07)의 머리에 "Obsoletes: 7807"이 있다. "6.x의"는 6.x 에만 있는 것으로 읽힌다. | 고침 |

문장 다듬기: 1줄 · 대표: `2-summary.md`:147 "APOSD도 이 기법을 지나치게 쓸 수 있다고 경계한다고 2차 요약이 전한다(" → "2차 요약에 따르면 APOSD도 이 기법을 지나치게 쓸 수 있다고 경계한다("('~다고 ~다고'가 겹친 문장 — 뜻과 출처 표기는 그대로).

그대로 둔 것: 실험 출력의 머리 번호(`== 1` ~ `== 5`)와 실험 목록의 번호(1 ~ 4)가 다르다 — 출력은 catch-log-rethrow 의 두 설계를 1 · 2 로 따로 센다. 글 안의 가리킴말("실험 1의 A" · "실험 2: 호출 20, 저장 15")은 실험 목록의 번호와 맞아 고치지 않았다. `String.substring(2,10)` 의 예외 문장은 JDK 21 에서 돌린 기록이라 다시 돌리지 못했고 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합

- 본 줄: 1,792줄(다섯 주제 · 세 파일씩).
- 고침 4: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 1. 구조 제안 2 · 확인하지 못함 0. 14 의 사실 1은 출처 대조에서 되돌렸다.
- 질문의 글을 고친 곳: 없음. 고친 곳은 정리 글 둘(12 · 15)과 정답 하나(12 의 2번 정답 — 정리 글과 같은 짝으로)다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 다섯 주제 모두 9/9 로 앞뒤 같음 · 파일 목록 같음 · `1-question.md` 변경 없음.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 03 뒤)

- 글이 "누구의 분류 · 짝"이라고 밝힌 **그림은 원문의 그림과 대조**한다. Fowler bliki 의 그림은 글자가 그림 파일 안에 있어 본문 글만 받으면 보이지 않는다(그림 파일을 따로 받아 본다).
- `17-error-messages-and-log-level-policy` 의 160 · 189줄에도 "Spring Framework 6.x" 표기가 있다(15 와 같은 꼴 — 지금의 문서는 7.1.1판 · `ProblemDetail` 은 `@since 6.0`). 16 ~ 20 을 맡는 묶음이 본다.
- Substack 뉴스레터는 쪽 안의 `"post_date"` 로 날짜를 확인할 수 있다. 트윗의 본문은 공개 끼워 넣기(oembed) 주소로 받을 수 있다. 출판사(O'Reilly)의 책 쪽은 403 으로 막힌다.
