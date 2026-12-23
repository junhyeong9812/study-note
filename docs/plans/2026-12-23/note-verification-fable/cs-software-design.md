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

## 묶음 04 (2026-12-23) — 16 ~ 20

기준: 앞선 묶음의 끝 b81a8f77(`origin/main` 에서 갈라진 작업 가지) · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.

### 16-error-strategy-exceptions-vs-results

본 것: `2-summary.md` 324줄 · `1-question.md` 18줄 · `3-answer.md` 89줄.

대조한 출처: Wlaschin "Railway Oriented Programming" <https://fsharpforfunandprofit.com/rop/>("I presented on this topic at NDC London 2014" · "Relationship to the Either monad and Kleisli composition" 절의 "this post is not trying to be a monad tutorial" · "Most people coming to F# are not familiar with monads") · "Against Railway-Oriented Programming" <https://fsharpforfunandprofit.com/posts/against-railway-oriented-programming/>(20 Dec 2019 · 소제목 #1 ~ #8 · 세 부류 Domain Errors · Panics · Infrastructure Errors 와 "Sometimes handling these should be modeled as part of the domain, and sometimes they can be treated as panics") · Spring 문서 "Rolling Back a Declarative Transaction"(기본은 `RuntimeException` 과 `Error` 에서만 롤백 · "support for Vavr's Try method") · Spring Framework 6.2.x 소스 `EnableTransactionManagement.java`(`rollbackOn()` `@since 6.2` · 기본값 `RollbackOn.RUNTIME_EXCEPTIONS`) · Vavr v0.10.5 소스 `Either.java`(`NoSuchElementException("get() on Left")`) · `Try.java`(`Failure.get()` 이 `sneakyThrow(cause)`) · RFC 9457(3.1.4 의 `detail` 문장 · "Obsoletes: 7807" · July 2023) · refactoring.com "Introduce Special Case"("aliases Introduce Null Object") · PoEAA 카탈로그 "Special Case"("occupant"). 실험 출력의 수(1000건 가운데 300건 × 추가 3번 = 900 → 1900 · 1.9배 · 여섯 방식의 남은 행 수와 풀이)는 다시 계산해 맞았다. Rust 의 `unwrap` 메시지는 이번에 열지 않았다(글이 "소스로만 확인"이라 밝힌 줄 — 고치지 않았다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:232 | 사실 | "결과 안에 예외 객체·스택 트레이스를 담지 않는다(Wlaschin: "Don't use Result to reinvent exceptions")" → "…담지 않는다. 에러 위치·스택 트레이스 같은 진단 정보가 필요하면 Result를 쓰지 말라는 것이 Wlaschin의 첫 항목이다("Don't use Result if you need diagnostics"). 둘째 항목은 예외로 다루는 편이 나은 것까지 Result로 다뤄 try-catch를 다시 만들지 말라는 것이다("Don't use Result to reinvent exceptions")" | 원문에서 스택 트레이스를 담지 말라는 말은 #1 아래에 있다 — "#1 – Don't use Result if you need diagnostics … don't use Result as a substitute for exceptions but then store a stack trace or a whole exception inside a Result". #2 는 "I've see people use Result indiscriminately for all kinds of error handling, including things that would be better handled with exceptions. Don't reinvent "try-catch"!". 글은 #1 의 내용에 #2 의 제목을 붙였다. 이 고침으로 7번 질문("세 가지 들라")의 답 셋(#1 · #2 · 적용 1절의 I/O)이 정리 글에 모두 있게 됐다 — 앞에는 둘뿐이었다. | 고침 |
| `2-summary.md`:249 | 이해 | 진단 명령 아래에 한 줄 더함 — "첫 명령은 후보만 뽑는다. `rollbackFor`를 `throws`와 같은 줄에서만 거르므로, 애너테이션과 시그니처가 다른 줄이면(실험 C의 `checkedFailWithRule`처럼) `rollbackFor`가 있어도 나온다. 나온 줄은 눈으로 거른다." | 글의 실험 C 와 같은 꼴(애너테이션 한 줄 · 시그니처 다음 줄)의 작은 파일로 명령을 돌렸더니 `rollbackFor` 가 있는 `checkedFailWithRule` 줄도 나왔다. 명령의 주석은 "rollbackFor가 없는 곳"이라 적는다. 코드 블록 안의 주석 줄은 건드리지 않고(`# ` 로 시작해 제목 줄의 기계 확인에 걸린다) 블록 아래에 풀이를 두었다. | 고침 |

그대로 둔 것: 실험 C 의 출력에서 "반환값:" 줄과 "(바깥이 잡음 …)" 줄이 그 메서드의 요약 줄보다 앞에 찍힌다 — 실험 코드가 그 차례로 찍은 기록이라 고치지 않았다(값은 줄마다 맞는다). 7번 정답의 "8개 소제목"과 번호(#1 · #2 · #3 · #6)는 원문과 맞다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 17-error-messages-and-log-level-policy

본 것: `2-summary.md` 271줄 · `1-question.md` 18줄 · `3-answer.md` 74줄.

대조한 출처: RFC 5424(6.2.1 의 "Facility and Severity values are not normative but often used." · "Table 2. Syslog Message Severities" · March 2009) · RFC 9457(3.1.4 의 "Consumers SHOULD NOT parse the "detail" member for information" · 5절의 "avoid making implementation details such as a stack dump available through the HTTP interface") · OWASP Error Handling Cheat Sheet("can also be used to identify injection points" · "here the Struts2 and Tomcat versions" · "a generic response is returned by the application but the error details are logged server side") · OWASP Logging Cheat Sheet("Note B: Each organization should ensure it has a consistent, and documented, approach to classification of events (type, confidence, severity)" · "Data to exclude" 의 목록 · "carriage return (CR), line feed (LF) and delimiter characters" · "CWE-117") · Oracle JDK 15 릴리스 노트("Enable ShowCodeDetailsInExceptionMessages by default" · "This could give remote attackers valuable hints" · JDK-8233014) · H2 `version-2.3.232` 소스 `ErrorCode.java`(`TABLE_OR_VIEW_NOT_FOUND_DATABASE_EMPTY_1 = 42104`) · Spring 문서 "Error Responses"(판 7.1.1 · "ProblemDetail — representation for an RFC 9457 problem detail") · 공식 저장소 main 갈래의 `ProblemDetail.java`(`@since 6.0` · `forStatusAndDetail(HttpStatusCode, String)` · `setProperty`). 실험 출력의 수(952 + 39 + 3 + 4 + 2 = 1000 · 정책 A 의 ERROR 48 = 39 + 3 + 4 + 2 · 정책 B 의 INFO 994 = 952 + 39 + 3 · 2/48 ≈ 4%)와 15 의 실험을 가리키는 수(SEVERE 4건 · 62줄 · 1건 · 16줄 · `connection reset` 4번)는 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:189 | 낡음 | "`ProblemDetail`은 Spring Framework 6.x의 RFC 9457 표현이다(Spring 문서 "Error Responses")" → "…6.0부터 있는 RFC 9457 표현이다(Spring 문서 "Error Responses", 2026-12에 연 7.1.1판). 6.0이 나온 때의 소스는 앞선 표준인 RFC 7807로 적었고, RFC 9457이 그것을 대신했다. 위 코드가 쓰는 `forStatusAndDetail`·`setProperty`는 지금의 소스(main 갈래)에도 그대로 있다" | 15 와 같은 꼴(묶음 03 이 남긴 말). 지금의 문서는 7.1.1판이고 클래스는 `@since 6.0` 이다. "6.x의"는 6.x 에만 있는 것으로 읽힌다. 두 메서드는 main 갈래의 `ProblemDetail.java` 에서 확인했다. `v6.0.0` 태그의 같은 파일은 "Representation for an RFC 7807 problem detail"이라 적어(RFC 9457 은 그 뒤인 2023-07 에 나왔다) 15 와 같은 한 문장을 더했다. | 고침 |
| `2-summary.md`:160 | 구조 | 절 제목 `### 2. 코드 (Spring Framework 6.x)` 의 "6.x"를 "6.0 이상"으로 바꾸는 안. | 같은 근거. 제목은 바꾸지 않는 자리라 고치지 않았다(본문의 189줄이 범위를 밝힌다). | 제안 |

그대로 둔 것: 5번 정답의 "DB 에러 코드가 보인다"와 정리 글의 "DB 제품 버전 단서(`[42104-232]`)"는 같은 꼬리표의 두 조각(42104 = 에러 코드 · 232 = 빌드 번호)을 각각 가리킨다 — 어긋남이 아니다. H2 의 SQLState `42S04` 는 실험 기록이라 다시 돌리지 못했고 그대로 두었다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 18-absence-and-null-design

본 것: `2-summary.md` 289줄 · `1-question.md` 18줄 · `3-answer.md` 80줄.

대조한 출처: InfoQ 의 Hoare 발표 쪽(날짜 "Aug 25, 2009" · "QCon London 2009" · 요약문 "Tony Hoare introduced Null references in ALGOL W back in 1965 "simply because it was so easy to implement", says Mr. Hoare. He talks about that decision considering it "my billion-dollar mistake".") · 『Effective Java』 3판 Pearson 목차(Item 54 "Return empty collections or arrays, not nulls" · Item 55 "Return optionals judiciously") · 저자 저장소 `chapter8/item55/Max.java` · JDK 21 API 문서 `Optional`("API Note: Optional is primarily intended for use as a method return type … A variable whose type is Optional should never itself be null; it should always point to an Optional instance" · value-based) · `Map`("They disallow null keys and values. Attempts to create them with null keys or values result in NullPointerException.") · JEP 358(Release 14 · "the variable name if a local variable table is available, otherwise "<parameter i>" or "<local i>"" · "if debug information is included in the class file (via javac -g), then local variable names are printed") · JDK 15 릴리스 노트(기본 켜짐) · jspecify.dev("Our 1.0.0 release is the first tool-neutral, library-neutral artifact for these annotations") · openjdk/jdk21u `List.java`(`of()` 가 `ImmutableCollections.EMPTY_LIST` 를 돌려준다) · refactoring.com "Introduce Special Case"("aliases Introduce Null Object"). 실험(JDK 21)은 다시 돌리지 못해 출력과 풀이를 읽어 대조했다 — 어긋남이 없었다.

| 파일:줄 | 갈래 | 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:135 · 152 | 구조 | `### 실험 E: NPE 메시지는 무엇을 알려 주나 (JEP 358)` 가 `### 실험 D: Optional 필드와 직렬화` 보다 앞에 있다. D 는 2절(Optional — "필드: `Serializable`이 아니다(실험 D)")이 가리키는 실험이라 2절 바로 뒤로 옮기면 글자 차례(A · B · C · D · E)와 가리키는 자리가 함께 맞는다. | 절의 차례를 바꾸는 일이라 고치지 않았다. | 제안 |

본 것 · 고칠 것 없음.

그대로 둔 것: 실험 라벨이 "(실험 A, …)" 꼴로 글자를 함께 적는다 — 규칙 글의 "(실험, 환경, 날짜)"와 조금 다르지만 검사기가 통과시키고 뜻이 분명해 두었다. JSpecify 의 "도구별 지원 범위 [?]"는 글이 스스로 단 표시라 그대로 두었다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 19-immutability-and-value-objects

본 것: `2-summary.md` 303줄 · `1-question.md` 18줄 · `3-answer.md` 80줄.

대조한 출처: Fowler bliki "ValueObject" <https://martinfowler.com/bliki/ValueObject.html>(14 November 2016 · "This is an example of an Aliasing Bug" · "To avoid aliasing bugs I follow a simple but important rule: value objects should be immutable") · Oracle Java Tutorial "A Strategy for Defining Immutable Objects"(규칙 넷 · "Not all classes documented as "immutable" follow these rules") · 저자 저장소의 `Complex.java`("Pages 81-82") · `Period.java`("Broken "immutable" time period class (Pages 231-3)" · `private final Date`) · `Attacks.java`(`end.setYear(78)`) · JDK 21 API 문서 `Record`("a shallowly immutable, transparent carrier") · `Set`("The behavior of a set is not specified if the value of an object is changed in a manner that affects equals comparisons while the object is an element in the set") · `Collections.unmodifiableList`("Returns an unmodifiable view of the specified list") · Error Prone 문서와 소스 `ReturnValueIgnored.java`(`severity = ERROR` · `"java.math.BigInteger", "java.math.BigDecimal", "java.nio.file.Path"`) · JEP 395. 실험 출력의 수는 다시 계산해 맞았다 — `BigDecimal("2.0")` 의 해시 31 × 20 + 1 = 621 · `"2.00"` 은 31 × 200 + 2 = 6202 · 동시 실행 8회의 범위 194596 ~ 198092(집필 3회의 최솟값 194596 · 점검 5회의 최댓값 198092).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:171 · 259 · 300 · 301 | 이해 | "(실험 5절)" → "(동작·원리 3절의 실험 — 출력 머리 번호 5)" · "(실험 5절, 8회 실행)" → "(동작·원리 3절의 실험 — 출력 머리 번호 5, 8회 실행)" · 실험 목록의 "5절 스레드 4 × 5만 증가" → "출력 머리 번호 5(동작·원리 3절) 스레드 …" · "6절 영속 리스트 꼬리 공유" → "출력 머리 번호 6(동작·원리 4절) 영속 리스트 …" | 이 글에 5절 · 6절은 없다(동작·원리는 4절까지). 5 · 6 은 실험 출력의 머리 번호(`== 5.` · `== 6.`)이고, 그 실험은 3절(동시성)과 4절(영속 자료구조)에 있다. 18 이 같은 일을 "번호는 출력의 머리 번호"라고 밝힌 것과 같은 꼴로 맞췄다. | 고침 |

문장 다듬기: 1줄 · 대표: `2-summary.md`:41 "`Period`는 `final Date` 필드를 가졌지만 생성자에 넘긴 `Date`를 밖에서 `setYear`로 바꿔 내부를 공격한다" → "`Period`는 필드가 `final Date`인데도, 생성자에 넘긴 `Date`를 밖에서 `setYear`로 바꾸면 내부 값이 함께 바뀐다(같은 폴더의 예제 `Attacks`)"(주어가 `Period` 인데 "공격한다"로 끝나 `Period` 가 공격하는 것처럼 읽혔다 — 공격하는 쪽은 예제 `Attacks` 다).

그대로 둔 것: 8번 정답의 "엔티티를 해시 키로 쓰지 말고 불변 ID를 키로"는 정리 글의 장애 2 대처에 있다. 9번 정답의 "재시작하면 캐시가 다시 채워져"는 정리 글의 현상 줄에서 끌어낸 풀이다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 20-oop-fundamentals

본 것: `2-summary.md` 297줄 · `1-question.md` 18줄 · `3-answer.md` 84줄.

대조한 출처: Artima 의 Gamma 대담 <https://www.artima.com/articles/design-principles-from-design-patterns>("by Bill Venners June 6, 2005" · 두 원칙의 문장) · 출판사의 『Clean Architecture』 목차("Chapter 5: Object-Oriented Programming 33 Encapsulation? 34 Inheritance? 37 Polymorphism? 40") · Fowler bliki "TellDontAsk"(5 September 2013 · "This principle is most often associated with Andy Hunt and "Prag" Dave Thomas") · JVMS SE 21 6.5절 · JEP 213(Release 9 · "interfaces be allowed to have private methods") · openjdk/jdk21u `klassVtable.hpp`("A klassVtable abstracts the variable-length vtable that is embedded in InstanceKlass" · `class klassItable`) 와 `code/compiledIC.hpp`(있음) · 『Effective Java』 3판 Pearson 목차(Item 19 · Item 20) · 이 저장소의 `foundations/oop-basics`(§11 의 "-3000이 나오는데" · §15 의 `Police` 와 `Gun` · §17) · `22-solid` 의 실험(`setWidth(5); setHeight(4)` → `Square area=16`). 파이썬 실험 둘은 이 PC 의 Python 3.12.3 으로 다시 돌려 글의 출력과 글자까지 같았다(`5000` · `{'user': 'greg', '_Account__balance': 5000, '__balance': -3000}` · `-3000` · `TypeError Can't instantiate abstract class A without an implementation for abstract method 'eat'`). Java 실험은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:151 · 290 | 사실 | "추상 클래스 대신 인터페이스를 권하는 항목은 Item 20이다(요약 저장소로 번호만 확인 [?])" → "…Item 20 "Prefer interfaces to abstract classes"다(두 제목 모두 Pearson 목차로 확인, 본문 미열람)" · 근거 목록의 줄에 "Item 19·20 — 제목은 Pearson 목차"와 그 주소를 더함 | Pearson 목차 PDF <https://www.pearson.de/media/muster/toc/toc_9780134686073.pdf> 에 "Item 19: Design and document for inheritance or else prohibit it" · "Item 20: Prefer interfaces to abstract classes". 확인하지 못했다는 표시(`[?]`)를 1차 출처로 풀었다 — 16 · 18 · 19 가 같은 목차를 근거로 쓴다. | 고침 |

그대로 둔 것: 남은 `[?]` 셋(GoF 의 쪽 번호 · 『Clean Architecture』 5장 절의 결론 · Meyer 의 책)은 이번에도 본문을 열지 못해 그대로 두었다. "통합(aggregation)"은 원본 노트의 낱말을 따른 것이라 두었다. 실험 B 의 "세 곳 모두 선언 타입 `Animal`"은 출력 네 줄 가운데 `Animal` 이 적힌 셋을 가리킨다(넷째는 `Greeter`) — 맞다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 합

- 본 줄: 1,981줄(다섯 주제 · 세 파일씩).
- 고침 6: 사실 2 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 1. 구조 제안 2 · 확인하지 못함 0.
- 질문의 글을 고친 곳: 없음. 정답 글도 고치지 않았다 — 고친 곳은 모두 정리 글(16 · 17 · 19 · 20)이다. 18 은 고친 것이 없다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 다섯 주제 모두 9/9 로 앞뒤 같음 · 파일 목록 같음 · `1-question.md` 변경 없음.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 04 뒤)

- 코드 블록 안의 `# ` 로 시작하는 주석 줄(셸 · 파이썬)을 고치면 제목 줄의 기계 확인(`^[-+]#{1,6} `)에 걸린다. 주석은 두고 블록 아래의 글머리표로 풀이를 단다.
- 외부 글의 번호 붙은 항목(#1 · #2 …)을 옮긴 줄은 **항목의 제목과 그 아래의 내용이 같은 항목의 것인지** 원문으로 대조한다(16 — #1 의 내용에 #2 의 제목).
- 실험 출력의 머리 번호(`== 5.`)를 "5절"이라 부른 가리킴말이 있었다(19). 21 이후에도 "N절"이 실제 절 번호인지 본다.
- `[?]` 가운데 『Effective Java』의 항목 제목은 Pearson 목차 PDF 로 풀 수 있다. 21(상속보다 합성 — Item 18) · 22 가 같은 책을 든다면 같은 목차로 대조한다.

## 묶음 05 (2026-12-23) — 21 ~ 25

기준: `origin/main` a6b11ef7 · 묶음 시작 때의 작업 브랜치 끝 635bc8d5 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 · sync 테스트 · 생성 문서 일치는 아래 "묶음 05 의 합"에 적었다. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다.

### 21-composition-over-inheritance

본 것: `2-summary.md` 328줄 · `1-question.md` 17줄 · `3-answer.md` 70줄.

대조한 출처: openjdk/jdk21u `AbstractCollection.java`(`addAll` 의 본문 `for (E e : c) if (add(e)) modified = true;` · `@implSpec` "This implementation iterates over the specified collection, and adds each object returned by the iterator to this collection, in turn.") · `HashSet.java`(`addAll` 재정의 없음 — 생성자가 부르는 한 줄뿐) · 저자 저장소 `chapter4/item18`(`InstrumentedHashSet` 의 "Broken - Inappropriate use of inheritance! (Page 87)" · `InstrumentedSet` 의 "Wrapper class - uses composition in place of inheritance (Page 90)" · `ForwardingSet.java` 30줄 · `InstrumentedSet.java` 29줄) · `chapter4/item19`(`Super` 의 "NEVER DO THIS!" · `Sub` 의 `private final Instant instant`) · 『Effective Java』 3판 Pearson 목차("Item 18: Favor composition over inheritance" · "Item 19: Design and document for inheritance or else prohibit it") · Artima 의 Gamma 대담("we know that it's brittle" · "defining that a method can be overridden is a stronger commitment than defining that a method can be called" · "We call this black box reuse" · 리스너 대목 · June 6, 2005) · Wikipedia "Design Patterns" 원문(white-box · black-box 문장) · Crossref(Mikhajlov · Sekerinski — ECOOP'98 · LNCS · 355-382 / Snyder — OOPSLA '86 · 38-45) · Kotlin 문서 "Delegation"("…Kotlin supports it natively requiring zero boilerplate code" · "members overridden in this way do not get called from the members of the delegate object") · "Inheritance"("By default, Kotlin classes are final") · JEP 409(Release 17) · refactoring.com 의 두 카탈로그 쪽 · Lieberman 의 글 원문 <https://web.media.mit.edu/~lieber/Lieberary/OOP/Delegation/Delegation.html>. 실험 출력의 수는 손으로 다시 셌다 — A 의 6 = 3 + 3 · B 의 7 = `addAll` 3 + 자기 호출 3 + `add` 1 · C 의 `count=0 size=2`. Java 실험(JDK 21)은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:152 · 320 | 이해 | (없음) → SELF 문제 풀이 아래에 한 줄을 더함: "이름은 Lieberman(OOPSLA '86)의 글에서 왔다. 그 글의 위임은 요청을 넘길 때 처음 요청을 받은 객체도 함께 넘긴다(…). 자바의 래퍼는 그 객체를 넘기지 않아 … 엄밀히 가르면 이 노트의 래퍼는 위임이 아니라 전달이고, SELF 문제는 그 차이에서 나온다." · 근거 목록에 Lieberman 의 글 한 줄 | 21줄이 "엄밀한 구분은 아래 "SELF 문제""라고 가리키는데, 그 절에는 위임과 전달을 가르는 말이 없었다(가리킴이 빈 곳을 가리킴). Lieberman 원문: "whenever a message is delegated, it must also pass along the object that originally received the message" · 그림 제목 "The SELF Problem" 과 점선 거북이의 예("then self will be bound to the solid-line turtle"). 서지는 Crossref(OOPSLA '86 · 214-223 · doi:10.1145/28697.28718). | 고침 |

그대로 둔 것: 7번 정답의 "Kotlin 은 클래스·멤버가 기본 final"은 정리 글("클래스가 기본 final")보다 한 낱말 넓지만 Kotlin 문서와 맞고 질문의 답을 바꾸지 않는다. Item 18 의 요지("본문 미열람")와 GoF 의 white-box · black-box("Wikipedia 요약으로 확인")는 글이 스스로 범위를 밝혀 두었다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 22-solid

본 것: `2-summary.md` 304줄 · `1-question.md` 18줄 · `3-answer.md` 71줄.

대조한 출처: Martin 블로그 "The Single Responsibility Principle"(08 May 2014 · "each software module should have one and only one reason to change" · "the reasons for change are people" · Parnas 1972 를 드는 대목) · "The Open Closed Principle"(12 May 2014 · "In 1988 Bertrand Meyer defined…" · "It should yield modules that are both open and closed" · "You should be able to extend the behavior of a system without having to modify that system.") · 출판사의 『Clean Architecture』 목차(7장 "Symptom 1: Accidental Duplication" · "Symptom 2: Merges" · 9장 "The Square/Rectangle Problem" · "LSP and Architecture" · 10장 "ISP and Language" · "ISP and Architecture" · 11장 "Stable Abstractions" · "Factories" · "Concrete Components") · Liskov 1987 원문 PDF(치환 성질의 문장 · "October 1987 OOPSLA") · Crossref(Liskov — SIGPLAN Notices 23(5) · 17-34 / Liskov · Wing — TOPLAS 16(6) · 1811-1841 · 1994-11) · openjdk/jdk21u `Collection.java`("Certain methods are specified to be optional. If a collection implementation doesn't implement a particular operation, it should define the corresponding method to throw UnsupportedOperationException.") · `List.java`("(optional operation)") · `ImmutableCollections.java`(142줄 `uoe()` · 147줄 `add` — 글의 스택 트레이스와 줄 번호가 같다) · ArchUnit 사용자 가이드("version 1.5.1" · `noClasses().that().resideInAPackage(..).should().dependOnClassesThat().resideInAPackage(..)`) 와 공식 저장소의 릴리스 목록(v1.5.1 — 2026-09-25, 지금의 가장 새 판) · 이 저장소의 `engineering/solid-principles`(가리킨 절 「대가」 · 「계약 관점의 정확한 규칙」의 네 가지 · 「좋은 instanceof와 나쁜 instanceof…」 표의 "컴파일 시점에 드러난다" · 「instanceof를 아예 없애는 방법」 · 「충돌하는 지점」의 DIP ↔ 생산성 · `Cancellable` · `UserReader`/`UserWriter`/`UserSearcher` · 8개). 실험 출력의 수(변경1 — 3 files · 3 + · 1 − / 2 files · 7 + · 1 − · 변경2 — 1 file · 9 + / 4 files · 4 +)는 줄마다 더해 맞았다.

| 파일:줄 | 갈래 | 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:64 · 117 | 구조 | `### 실험 B`(2절 OCP)가 `### 실험 A`(3절 LSP)보다 앞에 있다. 글자를 절의 차례(A = OCP · B = LSP · C = DIP)에 맞추거나 그대로 두고 첫 실험 앞에 "글자는 돌린 차례"라고 한 줄 밝히는 안. | 실험의 이름은 `###` 제목이라 바꾸지 않는 자리다. 질문 2 · 3 과 정답 · 장애 절이 "실험 B"를 이름으로 가리켜, 바꾸면 여러 곳이 함께 바뀐다. | 제안 |

본 것 · 고칠 것 없음.

그대로 둔 것: 표의 ISP · DIP 원 출처 칸이 "—" 다 — 글이 확인하지 않은 것을 비워 둔 것이라 채우지 않았다. 5번 정답의 "넷 다 컴파일은 통과한다"는 그 정답이 옮긴 출력 네 줄을, 정리 글 142줄의 "넷 다 `List` 타입"은 목록 넷을 가리킨다 — 둘 다 맞다. `[?]`(7장의 액터 정의)는 본문을 열지 못해 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 23-design-by-contract

본 것: `2-summary.md` 288줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

대조한 출처: Meyer 1992 저자 PDF("Either you have the condition in the Require, or you have it in an If instruction in the body of the routine, but never in both." · "ranging from "demanding" ones where the precondition is strong … to "tolerant" ones where it is weak" · "the key criterion is to maximize the overall simplicity of the architecture" · "Adding possibly redundant code "just in case" only contributes to the software's complexity — the single worst obstacle to software quality in general, and to reliability in particular" · 하청 대목 "guaranteeing that subcontractors honor the prime contractor's promises" · "fooling clients" · "require else new_pre ensure then new_post … new_pre or else original_precondition · new_post and then original_postcondition" · "The notion of class invariant comes directly from Hoare's data invariants") · Crossref(Computer 25(10) · 40-51 · 1992-10) · Eiffel 문서 "Design by Contract and Assertions"("the invariant must be true before and after the execution of every exported routine" · "The contract tells us whose fault it is" · 「Replacing Inherited Feature Assertions」) · Hoare 1969 원문(스캔 PDF 의 577쪽을 눈으로 읽음 — "we introduce a new notation: P {Q} R. This may be interpreted "If the assertion P is true before initiation of a program Q, then the assertion R will be true on its completion."") · Crossref(CACM 12(10) · 576-580) · Oracle "Programming With Assertions"("are disabled by default" · "Do not use assertions for argument checking in public methods." · "Preconditions, Postconditions, and Class Invariants" · 사후조건을 위해 상태를 저장하는 inner class) · JEP 395(Release 16). 실험(JDK 21)은 다시 돌리지 못해 코드와 출력을 읽어 대조했다 — 어긋남이 없었다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:123 · 280 | 사실 | "`ensure then`은 원래 사후조건과 **and** 된다(Eiffel 문서)" → "…**and** 된다(두 키워드의 꼴은 Meyer 1992 — "require else new_pre"·"ensure then new_post". Eiffel 문서는 `require else`와 or·and로 합쳐진다는 것을 적고, 사후조건 쪽 키워드는 "and then"이라고만 적는다)" · 근거 목록의 Eiffel 문서 줄 "(…, `require else`·`ensure then`)" → "(…, 재정의에서 사전조건은 or·사후조건은 and로 합쳐짐 — `ensure then`이라는 키워드 꼴은 위 Meyer 1992에서 확인)" | Eiffel 문서의 그 대목은 "Likewise use "and then" to add conditions to a postcondition. The added conditions will be "and-ed" to the original." 이고 `ensure then` 이라는 글자는 그 쪽에 없다. `ensure then` 은 Meyer 1992 에 있다. 규칙(or · and)은 그대로이고 출처의 자리만 바로잡았다. | 고침 |
| `2-summary.md`:181 | 사실 | "(지금 쓰는 표기, Hoare 1969 원문은 `P {S} Q`)" → "(지금 쓰는 표기. Hoare 1969 원문은 중괄호를 프로그램 쪽에 쳐 `P {Q} R`로 적었다 — 원문의 P가 사전조건, Q가 프로그램, R이 결과)" | 원문 577쪽: "a precondition (P), a program (Q) and a description of the result of its execution (R), we introduce a new notation: P {Q} R." 글의 `P {S} Q` 는 지금의 글자로 바꿔 적은 것이라 "원문은"이라는 말과 맞지 않았다. | 고침 |
| `2-summary.md`:50 · 102 · 126 · 161 | 구조 | 실험의 차례가 A · D · B · C 다(`### 실험 D` 가 3절에, B 가 4절에, C 가 5절에). 글자를 절의 차례에 맞추는 안. | 실험의 이름은 `###` 제목이고 질문 5 · 정답 · 장애 절이 "실험 D"를 이름으로 가리킨다. 묶음 04 의 18 과 같은 꼴. | 제안 |

그대로 둔 것: 91줄의 "커리큘럼 ⚠ 칸"은 영역의 주제 표(정본 `curriculum.md`)의 칸을 가리킨다 — 07 · 25 도 같은 말을 쓰고 그 표의 23 줄에 "서로 검증 미룸 → 무효 상태 진입"이 있다. 실험 A 의 출력 "…, n=5, qty=2"는 예외 메시지(`…, n=5`) 뒤에 실험 코드가 `qty` 를 덧붙여 찍은 것으로 읽었다(코드 발췌에는 그 줄이 없다 — 실험 기록이라 고치지 않았다).

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 24-types-as-invariants

본 것: `2-summary.md` 352줄 · `1-question.md` 18줄 · `3-answer.md` 83줄.

대조한 출처: King "Parse, don't validate"(2019-11-05 · `validateNonEmpty :: [a] -> IO ()` · "a parser is just a function that consumes less-structured input and produces more-structured output" · "Use a data structure that makes illegal states unrepresentable." · "Push the burden of proof upward as far as possible, but no further." · "use an abstract newtype with a smart constructor to "fake" a parser from a validator" · "a phenomenon that the language-theoretic security field calls shotgun parsing") · Minsky "Effective ML Revisited"(Mar 09, 2011 · "I gave a version of the Effective ML talk that I gave last year to the same class" · "Make illegal states unrepresentable" 절의 `connection_info` 와 `option` 필드) · 출판사의 『Refactoring』 2판 목차("Chapter 3: Bad Smells in Code 71 … Primitive Obsession 78") · refactoring.com "Replace Primitive with Object"("aliases Replace Data Value with Object, Replace Type Code with Class") · Crossref(Strom · Yemini — IEEE TSE SE-12(1) · 157-171 · 1986-01) · 출판사의 『Domain Modeling Made Functional』 쪽("Published: January 2018" · 장 이름 셋과 절 이름 둘) · JEP 395("if the canonical constructor is explicitly declared then its access modifier must provide at least as much access as the record class" · Release 16) · JEP 409(Release 17) · JEP 441(Release 21) · openjdk/jdk21u `Objects.java`(259줄 `throw new NullPointerException(message)`) · `LocalDate.java`(323줄 `Objects.requireNonNull(instant, "instant")` — 글의 스택 트레이스와 줄 번호가 같다) · PostgreSQL 의 판 표(17 의 지금 판 17.12 — 글의 실험은 17.11 로 그때의 기록). Java 실험(JDK 21)과 PostgreSQL 실험은 다시 돌리지 못해 읽어서 대조했다. 실험 A 의 조회(주문 10 = 사용자 1 · 주문 1 = 사용자 2 → 뒤바뀐 호출은 `ORDERS.get(1)`)는 손으로 따라가 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:198 | 이해 | "첫 블록: 인증 전 값을 넘기는 호출이 컴파일 오류(…). 둘째 줄: 그 호출을 지운 뒤 …" → "앞의 다섯 줄(`1 error`까지): 인증 전 값을 넘기는 호출이 컴파일 오류(…). 마지막 줄: 그 호출을 지운 뒤 …" | 실험 D 의 출력은 블록 하나에 여섯 줄이다(오류 다섯 줄 + `reset link -> …`). "첫 블록"에 짝이 되는 둘째 블록이 없고, "둘째 줄"은 오류가 난 소스 줄이지 `reset link` 줄이 아니다. | 고침 |
| `2-summary.md`:302 · 304 | 구조 | 장애 3 의 끝 두 글머리표("`NOT VALID`는 기존 행 검사를 미루고 …" · "먼저 불법 행을 보정하거나, `NOT VALID`로 …")가 같은 말을 두 번 한다. 하나로 합치는 안. | 뜻은 맞고 겹칠 뿐이라 고치지 않았다(글의 줄기를 줄이는 일). | 제안 |

그대로 둔 것: 실험 C 의 "(오류 메시지의 파일명은 실험 중 고치기 전 `Parse.java`)"는 글이 스스로 밝힌 것이다. `[?]`(직렬화 · ORM 변환기 설정)는 그대로다. 6번 정답의 "일반 `final` 클래스"는 정리 글의 "일반 클래스"보다 한 낱말 많지만 어긋남이 아니다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 25-dependency-injection-and-composition-root

본 것: `2-summary.md` 321줄 · `1-question.md` 19줄 · `3-answer.md` 93줄.

대조한 출처: Fowler "Inversion of Control Containers and the Dependency Injection pattern"(23 January 2004 · "Inversion of Control is too generic a term" · "The choice between them is less important than the principle of separating configuration from use") · Seemann "Composition Root"("A Composition Root is a (preferably) unique location in an application where modules are composed together." · "As close as possible to the application's entry point" · Pure DI) · "Service Locator is an Anti-Pattern"("it hides a class' dependencies, causing run-time errors instead of compile-time errors … unclear when you would be introducing a breaking change") · "Captive Dependency"("A Captive Dependency is a dependency with an incorrectly configured lifetime." · "This effect is transitive" · 댓글의 Simple Injector "lifestyle mismatches") · Manning livebook 의 4 · 5 · 6 · 8장 쪽(장 머리의 "In this chapter" 목록과 절 목차) · Spring Framework 문서 「Dependency Injection」("The Spring team generally advocates constructor injection, as it lets you implement application components as immutable objects and ensures that required dependencies are not null … in a fully initialized state" · 「Circular dependencies」의 "unresolvable circular dependency scenario" · `BeanCurrentlyInCreationException`) · 「Bean Scopes」(「Scoped Beans as Dependencies」 · `ObjectProvider` · JSR-330 · `SimpleThreadScope`) · Spring Boot 2.6 릴리스 노트("Circular References Prohibited by Default" · `spring.main.allow-circular-references`) · 공식 저장소 `v3.5.6` 의 `SpringApplication.java`(`prepareContext` 안의 `setAllowCircularReferences(this.properties.isAllowCircularReferences())`) · `v6.2.11` 의 `DefaultSingletonBeanRegistry.java`(`singletonsCurrentlyInCreation`) · 릴리스 날짜(Spring Framework 6.2.11 — 2025-09-11 · Mockito 5.20.0 — 2025-09-20) · openjdk/jdk21u `LocalDate.java`(`now()` 의 본문 `return now(Clock.systemDefaultZone());`). 실험 D 의 수는 다시 셌다 — 2026년에 31일이 있는 달은 일곱(1 · 3 · 5 · 7 · 8 · 10 · 12월) → 버그 판 7회 · 고친 판 12회. Spring · Mockito 실험은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:157 · 261 · `3-answer.md`:68 | 사실 | "5.3.1절 제목이 "Accessing time through Ambient Context"다(목차 확인). 시간 접근이 이 안티패턴의 대표 예라는 뜻이다." → "5.3.1절 제목이 "Example: Accessing time through Ambient Context"다(목차 확인). 책이 이 안티패턴의 예로 드는 둘(5.3.1 시간, 5.3.2 "Example: Logging through Ambient Context") 가운데 첫째가 시간 접근이다." · 261줄 `6.3.1 "Dependency cycle caused by an SRP violation"` → `6.3.1 "Example: Dependency cycle caused by an SRP violation"` · 7번 정답의 5.3.1 제목도 같게 | livebook 의 절 목차: "5.3.1 Example: Accessing time through Ambient Context · 5.3.2 Example: Logging through Ambient Context" · "6.3.1 Example: Dependency cycle caused by an SRP violation". "절 제목이 …다"라고 따옴표로 옮긴 글이 원문보다 짧았고, 예가 둘이라 "대표 예"는 목차로 댈 수 있는 말보다 넓었다. 6.3.5 의 제목은 글자까지 맞다. | 고침 |
| `2-summary.md`:46 | 사실 | "용어는 5장 목차("Making a Volatile Dependency globally available")에서 확인했고" → "용어는 5장 서두의 "In this chapter" 목록("Making a Volatile Dependency globally available with Ambient Context")에서 확인했고" | 그 문장은 절 목차가 아니라 5장 머리의 "In this chapter" 목록에 있다(같은 글의 표는 4장의 같은 목록을 "4장 서두"라고 부른다). 절 목차에는 "Volatile Dependency"가 없다. | 고침 |
| `2-summary.md`:265 | 구조 | 실험 E 가 「장애 시나리오와 대처」 3번 안에 있다. 규칙 글(3절)은 실험을 「동작·원리」나 「적용」의 `### 실험: …` 절로 둔다 — 동작·원리 3절(실험 A)의 뒤로 옮기는 안. | 절을 옮기는 일이라 고치지 않았다. | 제안 |

그대로 둔 것: 44줄의 "JDK 21 javadoc: `now(Clock.systemDefaultZone())`와 같음"은 javadoc("This will query the system clock in the default time-zone" — `Clock#systemDefaultZone()` 으로 이어짐)과 소스의 본문을 함께 줄인 말로 읽었다. 장애 절 제목의 "(⚠ 커리큘럼)"은 제목이라 건드리지 않았다. 9번 정답의 `mockStatic(LocalDate.class, CALLS_REAL_METHODS)` 는 정리 글보다 자세하지만 실험 기록이고 답을 바꾸지 않는다. `[?]` 둘(변동 의존의 세부 기준 · 정적 호출의 분류)은 책 본문을 열지 못해 그대로다. Spring 6.2.11 · Boot 3.5.6 · Mockito 5.20.0 은 실험을 돌린 판으로 적혀 있어 낡음으로 보지 않았다.

문장 다듬기: 0줄.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 05 의 합

- 본 줄: 2,076줄(다섯 주제 · 세 파일씩).
- 고침 6: 사실 4 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0. 구조 제안 4 · 확인하지 못함 0.
- 질문의 글을 고친 곳: 없음. 정답 글은 한 곳(25 의 7번 — 정리 글과 같은 절 제목을 목차 그대로). 22 는 고친 것이 없다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 8/8(21) · 9/9(22 · 23 · 24) · 10/10(25)으로 앞뒤 같음 · 파일 목록 같음 · `1-question.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · 생성 문서 일치. sync 테스트 35 개는 이 PC 의 부하가 높을 때(부하 평균 40 안팎) 시간에 기대는 테스트 하나 · 둘이 실패했고, 손대지 않은 `origin/main` 의 `scripts/sync` 를 따로 풀어 돌려도 같은 테스트가 같은 꼴로 실패했다 — 이 묶음은 `scripts/` 를 건드리지 않았다. 몇 번 다시 돌려 35 OK 를 한 번 확인했다.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 05 뒤)

- 책의 절 제목을 따옴표로 옮긴 줄은 목차의 글자와 대조한다 — "Example: " 같은 머리말이 빠져 있었다(25). Manning livebook 은 장마다의 쪽(`…/chapter-N`)을 그냥 받아도 장 머리의 "In this chapter" 목록과 절 목차가 글로 들어 있다. 26 이후가 같은 책(Seemann–van Deursen)을 든다면 같은 식으로 본다.
- "(○○ 문서)"라고 출처를 단 키워드 · 문법은 그 문서에 그 글자가 실제로 있는지 본다 — 규칙은 맞는데 글자는 다른 출처(논문)에만 있었다(23 의 `ensure then`).
- "원문은 …"이라고 옛 표기를 적은 곳은 원문의 글자까지 대조한다(23 의 Hoare — 스캔 PDF 는 글자가 뽑히지 않아 쪽을 그림으로 읽었다).
- "아래 ○○ 에서 엄밀히 가른다" 같은 앞쪽의 가리킴말은 가리킨 자리에 그 말이 실제로 있는지 본다(21).
- 실험의 글자가 절의 차례와 어긋난 주제가 이어진다(18 · 22 · 23). 제목이라 고치지 않고 제안으로만 남긴다.
- sync 테스트는 부하가 높으면 시간 때문에 실패한다 — 실패하면 `origin/main` 의 `scripts/sync` 를 저장소 밖에 풀어 같은 실패인지 보고, 잠시 뒤 다시 돌린다.

## 묶음 06 (2026-12-23) — 26 ~ 30

기준: `origin/main` a6b11ef7 · 묶음 시작 때의 작업 브랜치 끝 ce2c69f6 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 나머지 검사는 아래 "묶음 06 의 합"에 적었다. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다.

### 26-functional-core-imperative-shell

본 것: `2-summary.md` 270줄 · `1-question.md` 18줄 · `3-answer.md` 70줄.

대조한 출처: Destroy All Software 의 발표 쪽("Boundaries — A talk by Gary Bernhardt from SCNA 2012 … using simple values (as opposed to complex objects) not just for holding data, but also as the boundaries between components and subsystems") · 스크린캐스트 쪽("Functional Core, Imperative Shell was published on 2012-07-12. It uses Ruby 1.9.3 and Vim 7.3.") · Seemann "Dependency rejection"("functional programming must reject the notion of dependencies" · "the type of refactoring I demonstrate here can surprisingly often be performed. I don't want to claim that it's always possible to do it like this.") · "Impureim sandwich"("Since January 2017 I've been singing the praise of the impure/pure/impure sandwich, but I've never published an article that defines the term.") · Manning livebook 7장 쪽(제목 "Refactoring toward valuable unit tests" · "This chapter covers — Recognizing the four types of code · Understanding the Humble Object pattern · Writing valuable tests" · "Chapter 4 covered … the four attributes: protection against regressions, resistance to refactoring, fast feedback, and maintainability.") · JEP 441("requiring that pattern switch statements cover all possible input values" · "exhaustiveness is required of any switch statement that uses pattern or null labels …"). 실험(JDK 21 · Mockito)은 다시 돌리지 못해 읽어서 대조했다 — 할인 계산(10,000 → VIP 9,000 → 쿠폰 8,000)과 `InOrder` 실패의 꼴(고객 다음에 쿠폰을 기다리는 검증 · 바뀐 순서)은 손으로 따라가 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:139 | 질문정답 | "(livebook 7장 서두가 4장의 네 속성을 다시 든다)" → "(livebook 7장 서두가 4장의 네 속성 — 회귀 방지, 리팩터링 내성, 빠른 피드백, 유지보수성 — 을 다시 든다)" | 6번 질문이 "네 속성 중"이라고 묻고 정답이 넷의 이름을 다 적는데, 정리 글에는 리팩터링 내성 하나만 있었다. livebook 7장 머리의 문장(위)으로 넷을 확인했다. | 고침 |

그대로 둔 것: 장애 1 의 "보이는 형태"에 든 `TooManyActualInvocations` 는 실험 A 의 출력에는 없는 이름이다(실험은 `VerificationInOrderFailure` 만 보였다) — 일반적인 꼴을 함께 든 것으로 읽었다. 「해결하는 문제」의 "쉬운 예 → 똑같은 구조다 → 실무 예" 석 줄은 이 영역의 주제들이 함께 쓰는 틀이라 손대지 않았다. `[?]`(Khorikov 의 축 이름)는 본문을 열지 못해 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 27-design-patterns-gof

본 것: `2-summary.md` 281줄 · `1-question.md` 18줄 · `3-answer.md` 85줄.

대조한 출처: Wikipedia "Design Patterns" 원문(`"Program to an interface, not an implementation." (Gang of Four 1995:18)` · `"Favor 'object composition' over 'class inheritance'." (Gang of Four 1995:20)` · `publication_date = 1994` · `pages = 395`) · Fowler 의 책 소개 글("how to evolve most of the popular Gang of Four patterns, showing that they need not be designed in up front, but evolved to as a system grows") · Industrial Logic 카탈로그("Below are 27 refactorings from Joshua Kerievsky's book" · 9번 Inline Singleton) · Spring `SimpleApplicationEventMulticaster` javadoc(지금 판과 6.2.x — "By default, all listeners are invoked in the calling thread." · `setErrorHandler`: "Default is none, with a listener exception stopping the current multicast and getting propagated to the publisher of the current event.") · JEP 441(옛 `switch` 문은 그대로 컴파일된다는 대목) · 이 저장소의 `engineering/design-patterns-gof`(「14. Command」 · 「19. Observer」의 `AFTER_COMMIT` · 「23. Visitor」의 sealed 대안 · 「우선순위」 표의 높음 넷 · 「관련 자료」의 "Martin Fowler, "Refactoring to Patterns"의 관점" 줄). 실험 출력의 수는 다시 셌다 — 변경 2 의 여섯 파일(3 + 6 + 9 + 2 + 2 + 3 = 25 = 19 + 6) · 스택 깊이 3 과 5(팩토리 `create()` 는 계산 때 스택에 없다) · B2 보충의 `hasNext()`(끝에서 두 번째를 지우면 `cursor == size`). 실험(JDK 21 · Spring)은 다시 돌리지 못해 읽어서 대조했다.

본 것 · 문제 없음.

그대로 둔 것: 9번 정답의 "Inline Singleton처럼 패턴에서 멀어지는 것도 있다"는 정리 글(적용 5 의 "29의 패턴에서 멀어지기")보다 한 낱말 자세하지만 질문의 답을 바꾸지 않는다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 28-taming-conditionals

본 것: `2-summary.md` 248줄 · `1-question.md` 19줄 · `3-answer.md` 73줄.

대조한 출처: InformIT 의 『Refactoring』 2판 목차("Repeated Switches 79" · "Chapter 10: Simplifying Conditional Logic 259 · Decompose Conditional 260 · Consolidate Conditional Expression 263 · Replace Nested Conditional with Guard Clauses 266 · Replace Conditional with Polymorphism 272 · Introduce Special Case 289 · Introduce Assertion 302") · Microsoft Press 샘플 PDF 의 목차("18 Table-Driven Methods … 411") · JEP 361("The cases of a switch expression must be exhaustive … (Obviously switch statements are not required to be exhaustive.) … in the case of an enum switch expression that covers all known constants, a default clause is inserted by the compiler" · Release 14) · JEP 441 · PMD 7.17.0 의 design 규칙 문서("1-4 denote low complexity, 5-7 denote moderate complexity, 8-10 denote high complexity, and 11+ is very high complexity" · `methodReportLevel 10` · `classReportLevel 80` · CognitiveComplexity `reportLevel 15` · SonarSource 백서 링크) · PMD 공식 저장소의 `pmd_releases/7.17.0` 꼬리표(2025-09-12 · `CycloVisitor.java` 의 `visit(ASTThrowStatement …) { data.increment(); }` · `quickstart.xml` 136 · 139줄의 주석 처리된 두 규칙). 실험(JDK 21 · PMD)은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:37 | 이해 | "위로 갈수록 바꾸기 쉬운 것이 늘지만, …" → "단이 올라갈수록(1 → 5) 바꾸기 쉬운 것이 늘지만, …" | 그림은 1단을 맨 위 줄에, 5단을 맨 아래 줄에 적는다. "위로 갈수록"을 그림의 위쪽으로 읽으면 뜻이 뒤집힌다(2번 정답의 그림은 5단을 위에 그린다). 뜻은 그대로 두고 방향만 밝혔다. | 고침 |
| `2-summary.md`:85 · 97 | 사실 | "`IfLadder`의 11 = 1 + `if` 10" · 인지 복잡도 31 | `IfLadder` 의 코드는 GOLD · SILVER 가지가 "…"로 줄여져 있어 `if` 의 수와 중첩을 다시 셀 수 없었다(보이는 가지만으로는 `if` 가 일곱). PMD 의 세는 규칙(`if` + 1 · `throw` + 1)과 `Table` 의 3 = 1 + 1 + 1 은 소스로 확인했다. 실험 기록이라 고치지 않았다. | 확인하지 못함 |

그대로 둔 것: 7번 정답의 "(컴파일 후 enum이 바뀌었을 때용)"은 정리 글에 없는 풀이지만 JEP 361 의 문장("to indicate that the enum definition has changed between compile-time and runtime")과 맞고 답을 바꾸지 않는다. javac 가 오류를 한 곳씩만 알린 것과 `-XDshould-stop.ifError=GENERATE` 는 실험 기록이다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 29-refactoring-to-patterns

본 것: `2-summary.md` 298줄 · `1-question.md` 18줄 · `3-answer.md` 87줄.

대조한 출처: Industrial Logic 카탈로그와 항목 쪽 여섯(Replace Type Code With Class — "A field's type (e.g. a String or int) fails to protect it from unsafe assignments and invalid equality comparisons." · Replace Conditional Logic With Strategy — "Conditional logic in a method controls which of several variants of a calculation are executed." · Replace State-Altering Conditionals with State — "The conditional expressions that control an object's state transitions are complex." · Introduce Null Object — "Logic for dealing with a null field or variable is duplicated throughout your code." · Move Accumulation To Collecting Parameter — "You have a single bulky method that accumulates information to a local variable." · Inline Singleton — "Code needs access to an object but doesn't need a global point of access to it. … Move the Singleton's features to a class that stores and provides access to the object. Delete the Singleton.") · Fowler 의 책 소개 글 · InformIT 의 2판 목차("Replace Conditional with Polymorphism 272" · "Introduce Special Case 289" · "Replace Type Code with Subclasses 362") · openjdk/jdk21u `klassVtable.hpp` 32줄("A klassVtable abstracts the variable-length vtable that is embedded in InstanceKlass"). 실험 출력의 수는 다시 셌다 — step1 26 + 1 + 11 = 38 = 18 + 20 · step2 15 + 17 + 8 = 40 = 19 + 21(관찰의 "약 40줄" · "약 80줄") · `<local3>`(정적 메서드의 인자 `String` 0 · `long` 1 ~ 2 → 지역 변수 3) · `AccountType$4`(넷째 상수). 실험(JDK 21)은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:233 | 질문정답 | "리팩터링 커밋과 기능 커밋을 나눈다(14 tidy-first). 실험 A도 …" → 그 사이에 두 문장을 더함: "나누면 리팩터링 커밋은 "동작이 같은가"만, 기능 커밋은 "무엇이 바뀌었나"만 보면 된다. 섞으면 둘을 한꺼번에 봐야 하고, 되돌릴 때도 함께 되돌려진다." | 9번 질문이 "나누는 이유"를 묻는데 정리 글은 나눈다고만 하고 까닭을 14 로 넘겼다. 더한 말은 9번 정답과 14 의 정리 글(리뷰 · 되돌리기 — 관찰 1 · 3)에 있는 것이다. | 고침 |
| `2-summary.md`:189 | 구조 | `### 실험 C` 가 「쓰이는 자료구조·알고리즘」 안에 있다. 규칙 글은 실험을 「동작·원리」나 「적용」에 둔다 — 「동작·원리」 3절(실험 B) 뒤로 옮기는 안. | 절을 옮기는 일이라 고치지 않았다. | 제안 |

그대로 둔 것: 관찰 2 의 "숫자로는 둘 다 4줄"은 v0 의 3 + 1(더한 줄 셋 · 지운 줄 하나)과 뒤 판의 4 + 0 을 함께 가리킨다. 9번 정답의 명령(`-- '*Test.java'`)은 정리 글의 것과 경로 꼴이 다르지만 같은 것을 본다. 8번 정답의 절차는 정리 글의 장애 3 과 적용 1 의 2 · 5 를 이은 것이다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 30-pattern-languages-and-catalogs

본 것: `2-summary.md` 282줄 · `1-question.md` 17줄 · `3-answer.md` 70줄.

대조한 출처: Fowler "Writing Software Patterns"(01 August 2006 · "forces are a way of exploring the indications and contra-indications for the pattern" · "I try to think about when I would not use the pattern" · "I like to make my pattern names be noun phrases" · "Every author tends to make his own particular pattern form" · 형식 여섯의 풀이 — APL 을 옮긴 Alexandrian 의 차례 · GOF 의 열한 칸 · Portland 의 "the word "therefore" emphasized typographically" · Coplien 의 "Problem, Context, Forces, and Solution" · POSA 의 열세 칸 · P of EAA 의 "how it works, when to use it, and one or more examples") · Wikipedia "A Pattern Language" 원문("All 253 patterns together form a language." · "the patterns are still hypotheses, all 253 of them") · "Software design pattern" 원문(Name 부터 Related Patterns 까지 열세 칸) · "Pattern-Oriented Software Architecture" 원문(1996 · 2000 · 2004 · 2007 · 2007 · 5권 "On Patterns and Pattern Languages") · "Martin Fowler" 원문("2002. Patterns of Enterprise Application Architecture") · "Domain-driven design" 원문(August 22, 2003) · martinfowler.com 의 Repository 쪽("Mediates between the domain and data mapping layers using a collection-like interface" · "another layer of abstraction over the mapping layer where query construction code is concentrated" · "a good write-up of this pattern in Domain Driven Design" · 05 March 2003) · Gateway 쪽(아래) · DDD 레퍼런스 PDF 의 Repositories 항("Therefore: For each type of aggregate that needs global access, create a service that can provide the illusion of an in-memory collection of all objects of that aggregate's root type. … Provide repositories only for aggregate roots that actually need direct access.") · microservices.io 의 API Gateway 쪽("the single entry point for all clients" · Context · Problem · Forces · Solution · Resulting context · Related patterns · "The Microservice architecture pattern creates the need for this pattern" · Discovery · Circuit Breaker) 과 패턴 목록 쪽(제목 "A pattern language for microservices") · Enterprise Integration Patterns 사이트("This pattern language consisting of 65 integration patterns") · Azure Architecture Center 「Cloud design patterns」(「Combine patterns」의 네 줄 · Well-Architected 기둥). 실험 A 의 수(변경 1 — 3 대 4 파일 · 변경 3 — 1 대 2 파일 · 10,000 + 3,000 + 2,500 = 15,500)는 다시 셌다. 실험(JDK 21)은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:88 | 사실 | "PoEAA: 외부 시스템·자원 접근을 감싸는 **객체**. 특수 API를 평범한 메서드 호출로 번역" → "…**객체**. 평범한 메서드 호출을 그 자원의 특수 API 호출로 번역" | Gateway 쪽: "Other objects access the resource through this Gateway, which translates the simple method calls into the appropriate specialized API." 번역의 방향이 거꾸로 적혀 있었다. | 고침 |
| `3-answer.md`:25 · `2-summary.md`:62 · 278 | 질문정답 | 정답 "EIP: 65개 패턴을 메시지 흐름(채널 → 라우팅 → 변환)을 따라 배열한 패턴 언어." → "EIP: 65개 패턴. 각 패턴 끝의 Next 칸이 이어서 볼 패턴을 잇고, 분류는 대체로 메시지 흐름(채널 → 라우팅 → 변환)을 따른다." · 정리 글에 같은 두 문장과 출처를 더함 | 정답의 말이 정리 글에 없었다. 처음에는 정답에서 "메시지 흐름"을 뺐으나, 그 말은 틀리지 않았고(Wikipedia "Enterprise Integration Patterns": "structured into 9 categories, which largely follow the flow of a message from one system to the next through channels, routing, and transformations") 빼면 3번 질문의 "관계는 어떻게 드러나나"에 답이 없어져 되살렸다. 관계가 드러나는 자리는 책의 Introduction 쪽으로 확인했다("Next – This section lists other patterns to be considered after applying the current one. … This is what makes the collection a pattern language and not just a pattern catalog."). | 고침 |

그대로 둔 것: 형식 표의 GoF 줄이 "Collaborations"(책의 칸 이름)로 적고 Wikipedia 는 "Collaboration"으로 적는다 — Fowler 의 목록도 복수형이라 그대로 두었다. `[?]` 둘(POSA 1권의 패턴 목록)은 출판사 목차를 열지 못해 그대로다. 2번 정답이 드는 Portland 형식은 정리 글 형식 표의 Alexandrian 줄 괄호에 있다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 06 의 합

- 본 줄: 1,854줄(다섯 주제 · 세 파일씩).
- 고침 5: 사실 1 · 질문정답 3 · 낡음 0 · 이해 1 · 문장 0. 구조 제안 1 · 확인하지 못함 1.
- 질문의 글을 고친 곳: 없음. 정답 글은 한 곳(30 의 3번 — EIP 풀이. 정리 글에도 같은 말을 더했다). 27 은 고친 것이 없다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 9/9(26 · 27 · 29) · 10/10(28) · 8/8(30)으로 앞뒤 같음 · 파일 목록 같음(바뀐 파일만 있고 더하거나 지운 파일 없음) · `1-question.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 06 뒤)

- "(연결)" · "(경계)" 질문이 묻는 까닭 · 목록이 정리 글에서는 다른 주제로 넘기는 한 줄뿐인 곳이 있다(26 의 네 속성 · 29 의 커밋을 나누는 까닭). 정답의 글머리표마다 정리 글에 같은 말이 있는지 본다.
- 외부 쪽의 한 문장을 줄여 옮긴 표의 칸은 주어와 목적어의 방향까지 원문과 맞춘다(30 의 Gateway — "A 를 B 로 번역"이 거꾸로였다).
- 그림에 "위 · 아래"로 방향을 말한 줄은 그림이 실제로 그 차례로 그려져 있는지 본다(28).
- 실험의 코드가 "…"로 줄여진 주제는 출력의 수를 다시 세지 못한다 — 세는 규칙만 도구의 소스로 확인하고 "확인하지 못함"으로 적는다(28 의 PMD 수).
- 31 이후가 같은 카탈로그(Industrial Logic · martinfowler.com `eaaCatalog` · microservices.io · Azure 「Cloud design patterns」)를 든다면 이번에 받아 둔 원문과 같은 식으로 본다. `engineering/design-patterns-gof` 의 「관련 자료」에는 『Refactoring to Patterns』의 저자가 아직 Fowler 로 적혀 있다(다른 영역 — 27 이 그 틀림을 밝혀 둔다).

## 묶음 07 (2026-12-23) — 31 ~ 35

기준: `origin/main` a6b11ef7 · 묶음 시작 때의 작업 브랜치 끝 0d407ca4 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 나머지 검사는 아래 "묶음 07 의 합"에 적었다. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다.

### 31-antipatterns

본 것: `2-summary.md` 314줄 · `1-question.md` 17줄 · `3-answer.md` 73줄.

대조한 출처: Wikipedia "Anti-pattern" 원문("The term, coined in 1995 by Andrew Koenig" · "The 1998 book AntiPatterns popularized the idea" · 참고 문헌의 `Journal of Object-Oriented Programming` `volume=8 |issue=1|pages=46–48` · 인용문 "An antipattern is just like a pattern, except that instead of a solution it gives something that looks superficially like a solution, but isn't one.") · Wikipedia "God object" 원문(아래 표 · Riel 의 3.2 인용 "Do not create god classes/objects in your system. Be very suspicious of an abstraction whose name contains Driver, Manager, System, or Subsystem.") · Foote · Yoder "Big Ball of Mud" <http://www.laputan.org/mud/mud.html>("A BIG BALL OF MUD is haphazardly structured, sprawling, sloppy, duct-tape and bailing wire, spaghetti code jungle" · "Information is shared promiscuously among distant elements of the system, often to the point where nearly all the important information becomes global or duplicated." · "the de-facto standard software architecture" · "this most frequently deployed of software architectures" · 힘 여덟 Time · Cost · Experience · Skill · Visibility · Complexity · Change · Scale · "Technical Report #WUCS-97-34" · "Chapter 29 Pattern Languages of Program Design 4") · JDK 21 `HashMap` API 문서("Note that this implementation is not synchronized. If multiple threads access a hash map concurrently, and at least one of the threads modifies the map structurally, it must be synchronized externally.") · openjdk/jdk21u 의 `jdk-21.0.12-ga` 꼬리표 `HashMap.java`(스레드 덤프의 줄 번호 여섯 — 618 `putVal(…)` · 669 `resize()` · 720 `split(…)` · 2104 `balanceInsertion(…)` · 2339 `treeify(tab)` · 2398 이 모두 그 줄에 그 호출로 있다) · ArchUnit 사용 안내(`slices().matching("com.myapp.(*)..").should().beFreeOfCycles()`) · JDK 21 `jdeps` 문서(`-verbose:package` 가 있고 순환을 알리는 옵션은 없다). 실험의 수는 다시 셌다 — 카운트의 40회 범위(219,162 ~ 303,651 과 215,829 ~ 327,778 → 약 21.6만 ~ 32.8만) · `size()` 의 범위(3,464 ~ 5,450 과 3,641 ~ 6,468 → 3,464 ~ 6,468) · 출력 다섯 줄의 값이 범위 안 · 21 + 20 = 41회 · 테스트 넷(둘 + 둘) 가운데 실패 하나. 30 을 가리키는 수(변경 3 — 1파일 대 2파일)는 30 의 실험 출력과 같다. 실험(JDK 21 · git)은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:52 | 사실 | "너무 많은 종류를 참조하고, 서로 관련 없는 메서드를 많이 가진 객체" → "서로 다른 타입을 너무 많이 참조하거나, 서로 관련 없는 메서드를 너무 많이 가졌거나, 둘 다인 객체" | Wikipedia "God object": "an object that references a large number of distinct types, has too many unrelated or uncategorized methods, or some combination of both". 원문은 "또는"인데 옮긴 글은 둘을 다 갖춰야 하는 것으로 좁혀 읽혔다. | 고침 |
| `2-summary.md`:23 | 구조 | 제목의 넷(God Object · 싱글턴 남용 · Big Ball of Mud · 과설계) 가운데 Big Ball of Mud 만 제 절이 없고, 그 정의가 1절 "안티패턴이 생기는 이유" 안에 있다. 1절을 "생기는 이유"와 "Big Ball of Mud" 둘로 나누는 안. | 절을 나누는 일이라 고치지 않았다. | 제안 |

그대로 둔 것: 근거 목록의 "Wikipedia 「Anti-pattern」 … 원문 미열람"은 Koenig 의 칼럼을 열지 못했다는 뜻으로 읽었다(이번에도 칼럼은 열지 못했고 Wikipedia 의 인용으로만 대조했다). 8번 정답의 "멈춘 인스턴스는 재시작이 당장의 대처다"는 정리 글에 없는 말이지만, 정리 글이 "영영 돈다"고 적은 것에서 따라 나오고 질문의 답(원인 · 좁히기 · 고치기)을 바꾸지 않는다. 7번 정답의 "함께 바뀌는 책임을 억지로 쪼갤 때"는 적용 2 의 "함께 바뀌는 필드·메서드 묶음"을 뒤집어 말한 것이다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 32-inversion-of-control-and-framework-flow

본 것: `2-summary.md` 281줄 · `1-question.md` 17줄 · `3-answer.md` 84줄.

대조한 출처: Fowler "InversionOfControl" <https://martinfowler.com/bliki/InversionOfControl.html>(26 June 2005 · "A library is essentially a set of functions that you can call" · "A framework embodies some abstract design, with more behavior built in." · "some people confuse the general principle here with the specific styles of inversion of control (such as dependency injection) that these containers use" · "the term Inversion of Control first came to light in Johnson and Foote's paper Designing Reusable Classes" · "'Hollywood Principle' seems to originate in a paper by Richard Sweet on Mesa in 1983") · Johnson · Foote "Designing Reusable Classes" <http://www.laputan.org/drc/drc.html>("June/July 1988, Volume 1, Number 2, pages 22-35" · "the methods defined by the user to tailor the framework will often be called from within the framework itself … The framework often plays the role of the main program … This inversion of control gives frameworks the power to serve as extensible skeletons." · "We call these white-box frameworks because their implementation must be understood to use them." · "in white-box frameworks, the state of each instance is implicitly available to all the methods in the framework … In a black-box framework, any information passed to constituents of the framework must be passed explicitly.") · Spring Boot 3.5 문서 「Endpoints」(`beans` — "Displays a complete list of all the Spring beans in your application."). 실험 E 의 수(방식 1 — 한 줄 · 3/3 · 방식 2 — 석 줄 · 1/3)와 실험 C 의 스택 차례(안쪽 → 바깥)는 정답 4 · 6 · 8 과 맞는다. 실험(JDK 21 · Spring)은 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:197 | 질문정답 | "… 마지막 선택지로 둔다." → 그 뒤에 한 문장을 더함: "바뀌는 축이 여럿이라 조합이 필요하면(형식 + 압축 + 암호화처럼) 상속으로는 조합마다 하위 클래스가 하나씩 필요하므로 콜백·전략(합성)으로 간다." | 7번 질문이 "콜백·전략을 고를 신호"를 묻고 정답이 셋을 든다. 앞의 둘(하위마다 다른 요구가 잦다 · 하위가 상위의 안쪽에 기댄다)은 정리 글의 장애 2 와 적용 1 에 있는데, 셋째("하위 조합이 필요하다 — CSV + 압축 + 암호화처럼 축이 여럿")는 정리 글에 없었다. 더한 문장은 정답의 말을 옮긴 것이고, 범위를 "상속으로는"으로 한정했다(한 클래스가 상위를 하나만 두므로 조합 하나에 하위 하나). | 고침 |

그대로 둔 것: 7번 정답의 "공통 헤더 인코딩 수정"은 정리 글의 "줄바꿈 문자 통일"과 같은 갈래의 예다. 8번 정답의 "스케줄·리스너 등록을 한 곳(설정 클래스)에 모은다"는 정리 글에 없는 권고지만 질문이 묻는 "무엇을 남기나"의 답(누가 언제 부르는지를 적는다)은 정리 글에 있다. 진단 3 의 "Spring Boot 3.5 문서"는 판을 밝혀 적은 것이라 그대로다. GoF 책은 글이 스스로 "열람하지 못했다"고 적었다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 33-aop-and-proxies

본 것: `2-summary.md` 384줄 · `1-question.md` 17줄 · `3-answer.md` 99줄.

대조한 출처: Kiczales 외 "Aspect-Oriented Programming"(ECOOP 1997 — 글이 단 PDF: "whenever two properties being programmed must compose differently and yet be coordinated, we say that they cross-cut each other … leading to complexity and tangling in the code") · spring-framework `v6.2.11` 꼬리표의 소스 넷(`DefaultAopProxyFactory.createAopProxy` — `isOptimize() || isProxyTargetClass() || !hasUserSuppliedInterfaces()` 이면 CGLIB, 그 안에서 `targetClass == null || isInterface() || Proxy.isProxyClass(…) || ClassUtils.isLambdaClass(…)` 이면 JDK · `CglibAopProxy.doValidateClass` — `logger.warn("Unable to proxy interface-implementing method [...] because it is marked as final, consider using interface-based JDK proxies instead.")` 와 `logger.debug("Final method [...] cannot get proxied via CGLIB: Calls to this method will NOT be routed to the target instance and might lead to NPEs against uninitialized fields in the proxy instance.")` · `ReflectiveMethodInvocation` 의 `currentInterceptorIndex` · `AdvisedSupport` 의 `methodCache`) · Spring Framework 문서(지금 판 7.1.1) 「Proxying Mechanisms」("repackaged into spring-core" · "final classes cannot be proxied" · "final methods cannot be advised" · "private methods cannot be advised" · "package-private methods in a parent class from a different package – cannot be advised because they are effectively private" · "The constructor of your proxied object will not be called twice, since the CGLIB proxy instance is created through Objenesis." · "This last approach is highly discouraged" · "AspectJ compile-time weaving and load-time weaving do not have this self-invocation issue") · 「Declaring Advice」("The highest precedence advice runs first "on the way in" … "On the way out" from a join point, the highest precedence advice runs last" · "unless you specify otherwise, the order of execution is undefined") · 「AOP Concepts」("In Spring AOP, a join point always represents a method execution.") · 「Using @Transactional」의 설정 표(`order` — `Ordered.LOWEST_PRECEDENCE`) · Spring Boot 3.5 문서 「Aspect-Oriented Programming」("By default, Spring Boot's auto-configuration configures Spring AOP to use CGLib proxies. To use JDK proxies instead, set spring.aop.proxy-target-class to false.") · JDK 21 `Proxy` API 문서(`hashCode` · `equals` · `toString` 이 핸들러로 간다) · TypeScript 5.0 릴리스 노트("This new decorators proposal is not compatible with `--emitDecoratorMetadata`, and it does not allow decorating parameters.") · TS 핸드북 「Decorators」("evaluated top-to-bottom" · "called as functions from bottom-to-top") · tc39/proposal-decorators README 와 tc39/proposals · 2026-05-19 회의록(아래 표). 이 저장소의 `database/24`(「2. 자기 호출 …」 · 장애 1 · 장애 5 의 `UnexpectedRollbackException`) · `reliability/10`(Retry 가 가장 바깥)과도 맞는다.

다시 돌린 것: 실험 F — 정리 글의 코드를 그대로 옮겨 TypeScript 7.0.2(`tsc --target ES2022`) · Node 18.19.1 로 돌리니 출력 열아홉 줄이 글과 한 글자도 다르지 않았고, 내놓은 JS 에 `__esDecorate` 가 있었다. 실험 A ~ E(JDK 21 · Spring)는 다시 돌리지 못해 읽어서 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:217 · 378 | 낡음 | "TypeScript 5.0부터 `--experimentalDecorators` 없이 표준(TC39 Stage 3) 데코레이터를 쓴다." → "… 표준 데코레이터를 쓴다. 여기서 "표준"은 TC39의 데코레이터 제안을 TS 5.0이 구현한 판을 가리킨다 — 제안은 TS 5.0이 나올 때 Stage 3이었고, 2026-05 TC39 회의에서 Stage 2.7로 내려가 아직 ECMAScript 표준에 들어 있지 않다(tc39/proposal-decorators README · TC39 2026-05-19 회의록)." · 근거 목록에 제안과 회의록의 주소를 더함(회의록은 출처 대조 때 더했다 — README 는 지금의 단계만 적고 내려간 때를 적지 않는다) | tc39/proposal-decorators 의 README 머리가 "**Stage**: 2.7"이다(2026-06-19 커밋 "doc: Update readme to set stage to 2.7"). tc39/proposals 의 README 도 Decorators 를 "Stage 2.7" 표에 둔다. 2026-05-19 회의록 「Decorators for Stage 2.7」: "Is there any objection to moving this back to stage 2.7? … this is being demoted back to 2.7." 같은 README 의 "Since decorators have reached stage 3 …" 대목과 TS 5.0 이 나온 때(2023-03)로 "그때는 Stage 3"을 확인했다. | 고침 |
| `2-summary.md`:372 ~ 374 | 낡음 | Spring Framework 문서의 주소 셋 `…/reference/6.2/core/aop/proxying.html` · `…/6.2/core/aop/ataspectj/advice.html` · `…/6.2/data-access/transaction/declarative/annotations.html` → 판 마디를 뺀 지금 판의 주소 + "6.2판의 쪽은 2026-12에 열리지 않는다. 지금 판(7.1.1)의 같은 쪽 주소이고, 이 노트가 옮긴 대목은 그대로 있다" | 세 주소가 모두 404 였다(`…/reference/6.2/index.html` 도 404 · 쪽의 판 고르기에는 7.0 과 7.1 만 남아 있다). 지금 판의 세 쪽에서 글이 옮긴 대목을 하나씩 찾아 그대로 있음을 확인했다(위 "대조한 출처"). 본문의 "Spring 6.2 문서"라는 말은 글이 쓰인 때의 판을 밝힌 것이라 두었다. | 고침 |

그대로 둔 것: 6번 정답의 "재시도 애스펙트가 삼킨 예외는 바깥 트랜잭션 인터셉터가 보지 못해 그 자체로는 롤백을 일으키지 않는다"는 정리 글보다 한 걸음 자세하지만 정리 글의 "첫 시도의 쓰기가 남은 채로"와 같은 말이다. 8번 정답의 "private 메서드"는 정리 글 3절의 한계 목록에 있다. 실험 B 의 `$Proxy19` 같은 번호는 글이 스스로 "환경에 따라 다를 수 있다"고 적었다. Lombok jar 안의 실제 경로는 이 주제가 아니라 35 의 것이다. 질문과 정답의 "TS 표준 데코레이터"라는 말은 정리 글이 이제 뜻을 밝혀 두었으므로 그대로 두었다(질문의 글은 고치지 않았다).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 34-middleware-filter-interceptor-chains

본 것: `2-summary.md` 321줄 · `1-question.md` 17줄 · `3-answer.md` 87줄.

대조한 출처: Jakarta Servlet 6.0 명세 §6.2.1("Alternatively, the filter chain can block the request by not making the call to invoke the next entity, leaving the filter responsible for filling out the response object." · 서블릿의 `service` 는 필터와 같은 스레드) · §6.2.2(요청 · 응답 래퍼) · §6.2.3("… of the filter chain must execute in the same invocation thread.") · §6.2.4(URL 패턴이 맞는 매핑을 배포 기술자에 나온 차례로, 다음에 서블릿 이름이 맞는 매핑을 그 차례로) · Express 문서 「Using middleware」 · 「Writing middleware」("If the current middleware function does not end the request-response cycle, it must call next() … Otherwise, the request will be left hanging." · "middleware functions that are loaded first are also executed first") · 「Error handling」("error-handling functions have four arguments instead of three" · "You define error-handling middleware last, after other app.use() and routes calls") · koajs/compose `4.1.0` 의 `index.js`(`dispatch(i)` 가 `dispatch.bind(null, i + 1)` 을 넘기고 `if (i <= index) return Promise.reject(new Error('next() called multiple times'))`) · spring-framework `v6.2.11` 의 `HandlerInterceptor` Javadoc(아래 표 · "Interceptors are not ideally suited as a security layer due to the potential for a mismatch with annotated controller path matching. Generally, we recommend using Spring Security, or alternatively a similar approach integrated with the Servlet filter chain") · `HandlerExecutionChain.applyPreHandle`(`preHandle` 이 false 면 `triggerAfterCompletion` 을 부르고 `return false` · 통과했을 때만 `interceptorIndex = i`) · `OncePerRequestFilter`(`ALREADY_FILTERED_SUFFIX = ".FILTERED"` · 이름 + 접미사) · apache/tomcat `10.1.46` 의 `ApplicationFilterChain`(`ApplicationFilterConfig[] filters` · `int pos` · `filters[pos++]`) 과 `WebFilter`(속성 열하나 — 순서에 관한 것은 없다) · Spring Boot 3.5 문서 「Servlets, Filters, and Listeners」("You cannot configure the order of a Filter by annotating its bean method with @Order." · `FilterRegistrationBean` 의 `setOrder(int)` · "@FilterRegistration and set the order attribute" · "Avoid configuring a filter that reads the request body at Ordered.HIGHEST_PRECEDENCE" · `logging.level.web=debug`) · Spring Security 6.5 문서 「Architecture」(주소가 열린다 — "the Filter that performs authentication should be invoked before the Filter that performs authorization" · "you can check the FilterOrderRegistration code" · "invoked twice, once by the container and once by Spring Security and in a different order" · `registration.setEnabled(false)`) · NestJS 문서 저장소의 `request-lifecycle.md`(요약의 열 단계 · "the response side … is resolved from route to controller to global") · npm 의 `express@5.2.1` · `koa@2.16.4`(있는 판이다). 실험(Tomcat · Express · Koa)은 코드가 일부만 실려 있어 다시 돌리지 못했고 읽어서 대조했다 — 출력의 차례는 위 소스의 규칙과 맞는다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:67 | 질문정답 | "… 요청·응답 객체를 바꿔 넘길 수 없다." → 그 뒤에 한 문장을 더함: "필터는 multipart 폼·GZIP 압축처럼 요청·응답의 내용을 다루는 일에 맞고, 특정 콘텐츠 유형이나 요청 전체에 매핑할 때 쓴다." | 7번 질문이 "인터셉터와 필터는 무엇이 다른가"를 묻고 정답이 "특정 콘텐츠 유형이나 요청 전체에 매핑하기 좋다(Javadoc의 지침: multipart·GZIP …)"를 드는데 정리 글에는 그 말이 없었다. `HandlerInterceptor` Javadoc: "a Filter is well-suited for request content and view content handling, like multipart forms and GZIP compression. This typically shows when one needs to map the filter to certain content types (for example, images), or to all requests." | 고침 |

그대로 둔 것: 8번 정답의 둘째 원인 후보("같은 필터를 다른 이름으로 두 번 등록 — `FilterRegistrationBean` 둘")는 정리 글의 장애 3 에 없다. 틀린 말은 아니지만(등록 하나가 체인의 한 칸이다) 그 꼴을 적은 1차 출처를 찾지 못해 정리 글에 더하지 않았다 — 아래 "확인하지 못함". 4번 정답의 "첫 번째 순서는 … 처리 비용이 앞쪽 고리에서 생긴다"는 장애 1 의 말이다.

| 파일:줄 | 갈래 | 내용 | 판정 |
|---|---|---|---|
| `3-answer.md`:83 | 질문정답 | 정답에만 있는 둘째 원인 후보(같은 필터를 다른 이름으로 두 번 등록). Servlet 명세 §6.2.4 로 "선언 하나가 체인의 한 칸"임은 읽히지만, Spring Boot 에서 그렇게 등록했을 때 실제로 두 번 도는지를 적은 문서를 찾지 못했고 다시 돌려 보지도 못했다. 정답은 그대로 두었다. | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 35-annotation-and-metadata-programming

본 것: `2-summary.md` 441줄 · `1-question.md` 19줄 · `3-answer.md` 91줄.

대조한 출처: JDK 21 `RetentionPolicy` API 문서("Annotations are to be discarded by the compiler." · "… recorded in the class file by the compiler but need not be retained by the VM at run time. This is the default behavior." · "… retained by the VM at run time, so they may be read reflectively.") · `Processor`("Annotation processing happens in a sequence of rounds.") · `Filer`("In general, processors must not knowingly attempt to overwrite existing files that were not generated by some processor." · API Note "Some of the effect of overwriting a file can be achieved by using a decorator-style pattern. Instead of modifying a class directly, the class is designed so that either its superclass is generated by annotation processing or subclasses of the class are generated by annotation processing.") · jcp.org 의 JSR 269 쪽(Final Release — 11 Dec, 2006) · JDK 23 릴리스 노트("Annotation processing in javac disabled by default (JDK-8321314) — As of JDK 23, annotation processing is only run with some explicit configuration … In JDK 21 and 22, javac prints a note identifying such invocations. To preserve the old behavior, "-proc:full" can be passed to javac.") · mapstruct `1.6.3` 꼬리표의 `Mapper.java`(`@Retention(RetentionPolicy.CLASS)`) · lombok `v1.18.42` 의 `Getter.java`(`@Retention(RetentionPolicy.SOURCE)`) · MapStruct 문서(stable — 지금도 "MapStruct 1.6.3 Reference Guide" · "14.2. Lombok" · "Lombok 1.18.16 introduces a breaking change (changelog). The additional annotation processor lombok-mapstruct-binding (Maven) must be added otherwise MapStruct stops working with Lombok." · Maven 예의 차례 `mapstruct-processor` → `lombok` → `lombok-mapstruct-binding`) · spring-framework `v6.2.11` 의 `ClassPathScanningCandidateComponentProvider`("MetadataReader facility, backed by an ASM ClassReader") 와 `CandidateComponentsIndex`(`META-INF/spring.components` · "@deprecated as of 6.1, in favor of the AOT engine." · `@Deprecated(since = "6.1", forRemoval = true)`) · GraalVM latest 문서 「Reachability Metadata」("determining dynamically-accessed application elements via static analysis is infeasible as reachability of those elements depends on data that is available only at run time" · `reachability-metadata.json` · `--exact-reachability-metadata` · "will become the default in future releases of GraalVM" · "throwing MissingReflectionRegistrationError which extends java.lang.Error" — 2026-12 에도 "앞으로 기본값"이라 적혀 있어 글의 "아직 옵션"이 그대로 맞다). 실험 B 의 범위는 다시 셌다(101개 87 · 123 · 129 → 87 ~ 129 · 1001개 322 · 448 · 580 · 5001개 921 · 1347 · 1184 → 921 ~ 1347 · 여섯 번을 합친 범위도 맞다). 실험(JDK 21 · record · Lombok · MapStruct)은 다시 돌리지 못해 읽어서 대조했다.

본 것 · 문제 없음.

그대로 둔 것: 이 주제는 "어노테이션", 33 은 "애너테이션"으로 적는다 — 주제 안에서는 한결같고 제목(파일의 H1)에 든 낱말이라 손대지 않았다. 7번 정답의 "(forRemoval)"은 정리 글에 없는 한 낱말이지만 소스와 맞는다. `[?]`(네이티브 이미지 기본 모드의 실패 꼴)는 네이티브 빌드를 돌리지 못해 그대로다. Lombok jar 안의 핸들러 이름은 글이 "jar 목록 확인"이라고 밝힌 실험 기록이다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 07 의 합

- 본 줄: 2,262줄(다섯 주제 · 세 파일씩).
- 고침 5: 사실 1 · 질문정답 2 · 낡음 2 · 이해 0 · 문장 0. 구조 제안 1 · 확인하지 못함 1.
- 질문의 글을 고친 곳: 없음. 정답 글을 고친 곳도 없다(고친 곳은 모두 정리 글이다). 35 는 고친 것이 없다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 8/8(31 ~ 34) · 10/10(35)으로 앞뒤 같음 · 파일 목록 같음(바뀐 파일은 31 ~ 34 의 `2-summary.md` 넷뿐이고 더하거나 지운 파일 없음) · `1-question.md` · `3-answer.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다른 영역에 알릴 것 (묶음 07)

- TC39 의 데코레이터 제안이 2026-05 에 Stage 3 에서 Stage 2.7 로 내려갔다. `languages/ts/syntax/47-decorators`(질문 글에 "데코레이터는 stage 3 이라 어느 ES 판에도 없다"가 있다)와 `languages/ts/syntax/README.md` 의 47번 줄 · `history/js` 의 데코레이터 대목은 그 영역의 묶음에서 대조해야 한다.
- Spring Framework 문서의 `…/reference/6.2/…` 주소는 이제 404 다(판 고르기에 7.0 · 7.1 만 남았다). 같은 꼴의 주소를 단 다른 영역의 글(`database/24` 등)도 같은지 볼 일이다.

### 다음 묶음이 알아야 할 것 (묶음 07 뒤)

- 판 마디가 든 문서 주소(`docs.spring.io/spring-framework/reference/6.2/…`)는 먼저 열어 본다. 404 면 판 마디를 뺀 지금 판의 쪽에서 글이 옮긴 대목을 하나씩 다시 찾고, 그대로 있을 때만 주소를 바꾼다. `spring-boot/3.5/…` · `spring-security/reference/6.5/…` 는 2026-12 에 열린다.
- "표준" · "Stage N" · "아직 옵션"처럼 표준화의 단계를 적은 말은 제안 저장소의 README 와 회의록으로 본다(이번의 데코레이터). GraalVM 의 `--exact-reachability-metadata` 는 아직 기본값이 아니다.
- 원문의 "A or B, or both"를 "A 하고 B"로 좁혀 옮긴 정의가 있었다(31). 한 줄 정의는 접속사까지 원문과 맞춘다.
- TypeScript · Node 로 된 실험은 이 PC 에서 다시 돌릴 수 있다(TS 7.0.2 가 npm 에 있다). 36 이후에 TS 실험이 있으면 코드를 그대로 옮겨 돌려 본다.
- 정답이 Javadoc · 문서의 지침을 정리 글보다 한 줄 더 옮긴 곳이 있다(34 의 필터 쓰임새). 그 문서를 열어 맞으면 정리 글에 한 문장으로 더한다.

## 묶음 08 (2026-12-23) — 36 ~ 40

기준: `origin/main` a6b11ef7 · 묶음 시작 때의 작업 브랜치 끝 4c769c90 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 나머지 검사는 아래 "묶음 08 의 합"에 적었다. 다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다.

### 36-extension-points-and-plugins

본 것: `2-summary.md` 336줄 · `1-question.md` 19줄 · `3-answer.md` 98줄.

대조한 출처: JDK 21 `ServiceLoader` API 문서("Service providers are loaded and instantiated lazily, that is, on demand." · "the stream method to obtain a stream of providers that can be inspected and filtered without instantiating them" · "A provider constructor is a public constructor with no formal parameters." · "When processing the service loader's stream then ServiceConfigurationError may be thrown by any method that causes a service provider to be located or loaded.") · openjdk/jdk21u 의 `ServiceLoader.java`(클래스패스 제공자를 찾는 `hasNextService` 안에서 `service.isAssignableFrom(clazz)` 가 아니면 `fail(service, clazz.getName() + " not a subtype")` — 생성자를 얻기 전이다 · `fail` 의 `throw` 가 593행이라 글의 스택 줄 `ServiceLoader.java:593` 과 맞는다) · Fowler 의 PoEAA 카탈로그 두 쪽("Links classes during configuration rather than compilation." · "Defines an interface in a separate package from its implementation.") · Spring Boot 「Creating Your Own Auto-configuration」(지금 판 4.2.0 의 쪽 — "Auto-configurations must be loaded only by being named in the imports file … never the target of component scanning" · "we recommend using only @ConditionalOnBean and @ConditionalOnMissingBean annotations on auto-configuration classes (since these are guaranteed to load after any user-defined bean definitions have been added)" · "When placed on a @Bean method, the target type defaults to the return type of the method" · "provide as much type information as possible in the method's return type … the bean method's return type should be the concrete class and not the interface … their evaluation can only rely upon to type information that is available in the method signature") · Spring Boot 속성 부록(`spring.main.allow-bean-definition-overriding` 기본 `false`) · Spring Boot 「Endpoints」("By default, only the health endpoint is exposed over HTTP and JMX.") · Spring Framework 「Additional Capabilities of the ApplicationContext」("by default, event listeners receive events synchronously. This means that the publishEvent() method blocks until all listeners have finished processing the event … it operates inside the transaction context of the publisher if a transaction context is available") · Maven Shade 플러그인 「Resource Transformers」("ServicesResourceTransformer — Relocated class names in META-INF/services resources and merges them."). 실험 A 의 2) 와 5) 는 같은 꼴의 작은 코드를 JDK 21.0.5 로 다시 돌려 확인했다 — 5) 는 생성자도 정적 초기화도 불리지 않은 채 `fail(ServiceLoader.java:593)` ← `LazyClassPathLookupIterator.hasNextService(ServiceLoader.java:1244)` ← `ProviderSpliterator.tryAdvance` 로 `stream()` 을 도는 중에 던져졌다. 실험 A 의 나머지와 B · C(Spring Boot 3.5.6)는 읽어서만 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:106 | 이해 | "관찰 5 — 계약을 지키지 않은 제공자는 순회 중 `ServiceConfigurationError`로 실패했다." → "… `ServiceConfigurationError`로 실패했다. 출력에 "발견한 구현 클래스" 줄이 없으므로, `for` 반복까지 가기 전에 `stream()`이 제공자 클래스를 찾는 단계에서 던져졌다. JDK 21에서 클래스패스 제공자는 서비스 타입의 하위 타입인지를 생성 전에 검사받는다(`ServiceLoader.java`의 `not a subtype` 분기)." | 실험 출력의 5) 에는 `stream()` 뒤에 찍는 "발견한 구현 클래스" 줄이 없고 예외만 있다. 같은 실험의 관찰 2 가 "`stream()`은 생성하지 않고, 생성은 반복할 때"라고 갈라 적었는데 관찰 5 의 "순회 중"은 어느 쪽인지 읽히지 않았다. jdk21u 소스의 그 분기와 API 문서의 위 문장으로 확인했다. 범위는 "JDK 21 · 클래스패스 제공자"로 한정해 적었다(모듈의 제공자 메서드는 다른 분기다). | 고침 |
| `2-summary.md`:26 | 이해 | "이 노트는 "찾는 방법" 네 가지를 다룬다. Java `ServiceLoader`, Spring Boot 자동 설정(조건부 빈), 이벤트 리스너, 그리고 그 바탕인 PoEAA의 Separated Interface·Plugin이다." → "이 노트는 "찾는 방법" 셋과 그 바탕을 다룬다. 찾는 방법은 Java `ServiceLoader`, Spring Boot 자동 설정(조건부 빈), 이벤트 리스너이고, 바탕은 PoEAA의 Separated Interface·Plugin이다." | 넷째로 센 Separated Interface · Plugin 은 구현을 찾는 방법이 아니라 그 바탕이라고 같은 문장이 스스로 적는다. 5절의 표가 넷째로 드는 것은 "DI 직접 조립"이라 "네 가지"가 표와도 어긋났다. | 고침 |

그대로 둔 것: 9번 정답의 "기동 로그에 발견한 구현 목록을 남긴다"는 정리 글에 없는 한 줄이지만 질문이 묻는 원인 둘과 확인 방법(`unzip -l`)은 정리 글에 있다. 실험 라벨의 `scratchpad/sd/35/e36/…` 는 실험 기록이다. `ServicesResourceTransformer` 없이 합쳤을 때의 결과는 글이 스스로 `[?]` 로 두었다. Spring Boot 문서의 주소는 판 마디가 없는 지금 판(4.2.0)의 쪽이고, 글이 옮긴 대목 넷이 그대로 있다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 37-architecture-styles

본 것: `2-summary.md` 264줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: Richards · Ford 『Fundamentals of Software Architecture』 1장(Thoughtworks 가 배포하는 무료 장 PDF — "Everything in software architecture is a tradeoff. —1st Law of Software Architecture" · "If an architect thinks they have discovered something that isn't a tradeoff, more likely they just haven't identified the tradeoff yet. —Corollary 1" · "Architecture characteristics refers to the "-ilities" that the system must support" · "The architecture characteristics define the success criteria of a system, which is generally orthogonal to the functionality of the system.") · Richards 『Software Architecture Patterns』 의 O'Reilly 공개 발췌("The 80-20 rule is usually a good practice to follow to determine whether or not you are experiencing the architecture sinkhole anti-pattern. It is typical to have around 20 percent of the requests as simple pass-through processing … if you find that this ratio is reversed … you might want to consider making some of the architecture layers open, keeping in mind that it will be more difficult to control change due to the lack of layer isolation.") · 이 저장소의 원본 글 `cs/systems/architecture-styles/2-summary.md`(글이 가리키는 절 · 인용 다섯 곳).

다시 계산한 것: 실험 B 의 모형을 작은 스크립트로 옮겨 돌리니 동기 700/1000 · 전달 1000 · 최대 큐 301 · 최대 지연 300 으로 글과 같았다. 실험 A 의 `git diff --stat` 은 줄마다의 `+` `-` 수를 더해 합계 줄(2 · 6/5 · 7 · 7/7)과 맞춰 보았고, 수수료(200 · 100 → 300 · 200)도 맞다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:139 | 이해 | "마이크로커널이 계약·커널·**모든 플러그인**을 고쳤다(5개). 계층형은 층마다 한 곳씩 4개였다." → "마이크로커널이 계약·커널·**모든 플러그인**과 `Main`을 고쳤다(5개). 계층형은 세 층에서 한 곳씩과 `Main`으로 4개였다." | 바로 위 출력: kernel r2 의 다섯 파일은 `Main` · `Kernel` · `PaymentPlugin` · `CardPlugin` · `KakaoPlugin`, layered r2 의 네 파일은 `Main` · `PaymentService` · `PaymentRepository` · `PaymentController` 다. 층은 셋뿐이라 "층마다 한 곳씩 4개"는 수가 맞지 않았다. 4번 정답은 이미 "컨트롤러·서비스·리포지토리·Main" · "계약·커널·Main + 모든 플러그인"으로 적고 있다. | 고침 |
| `2-summary.md`:224 | 이해 | "원본 1.3 "코어 계약을 정확히 그을 수 있을 때만 유효"" → "원본 「현장에서 만나는 상황 (마이크로커널)」 "코어 계약을 정확히 그을 수 있을 때만 유효"" | 원본 글에서 그 문장은 1.3 이 아니라 `## 적용` 아래의 `### 현장에서 만나는 상황 (마이크로커널)` 에 있다. 1.3 에 있는 것은 표의 "계약을 바꾸면 모든 플러그인이 깨진다"다(정리 글 141줄이 그것을 1.3 으로 바르게 가리킨다). | 고침 |
| `3-answer.md`:63 | 질문정답 | "원본 1.3: 코어 계약을 정확히 그을 수 있을 때만 유효하다. 계약을 바꾸면 모든 플러그인이 깨진다." → "원본: 코어 계약을 정확히 그을 수 있을 때만 유효하다(「현장에서 만나는 상황 (마이크로커널)」). 계약을 바꾸면 모든 플러그인이 깨진다(1.3의 표)." | 위와 같다. 두 문장이 원본의 서로 다른 절에 있다. | 고침 |

그대로 둔 것: 7번 질문의 글은 "(원본 1.3)"이라고 적는다 — 전제의 문장은 원본의 적용 절에, 그것을 어겼을 때의 결과는 1.3 에 있어 가리킴이 반만 맞지만, 정리 글만으로 풀 수 있고 답이 달라지지 않아 질문의 글은 고치지 않았다. 핵심 문장의 "마이크로커널에서 새 파일 하나"는 등록 파일 한 줄을 뺀 말이지만 관찰 1 이 그것을 따로 적는다. 2판(2025)은 장 번호가 다를 수 있으나 글의 8 · 10 · 12장은 1판의 것으로 읽었다.

| 파일:줄 | 갈래 | 내용 | 판정 |
|---|---|---|---|
| `2-summary.md`:41 · 260 | 사실 | Richards · Ford 책의 8장(기술 분할 · 도메인 분할) · 10장 · 12장(마이크로커널이 두 분할을 다 준다는 평가) · 2부의 장 구성. 무료 장은 1장뿐이고 O'Reilly 의 책 쪽은 403 이라 목차를 열지 못했다. 글도 스스로 "독자 노트로 확인" · `[?]` 로 적었다. | 확인하지 못함 |

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 38-layered-hexagonal-clean

본 것: `2-summary.md` 257줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

대조한 출처: Martin "The Clean Architecture"(13 August 2012 — "This rule says that source code dependencies can only point inwards. Nothing in an inner circle can know anything at all about something in an outer circle. In particular, the name of something declared in an outer circle must not be mentioned by the code in the an inner circle. That includes, functions, classes. variables, or any other named software entity." · "So we have the use case call an interface (Shown here as Use Case Output Port) in the inner circle, and have the presenter in the outer circle implement it.") · Cockburn "Hexagonal Architecture"("HaT Technical Report 2005.02 Date: 2005-09-04 (v 0.9 to be updated after reader comments)" · "Intent: Allow an application to equally be driven by users, programs, automated test or batch scripts, and to be developed and tested in isolation from its eventual run-time devices and databases.") · InformIT 의 『Clean Architecture』 목차("Part V: Architecture" · "Chapter 22: The Clean Architecture" · "Chapter 25: Layers and Boundaries" · "Chapter 26: The Main Component" · "Chapter 28: The Test Boundary") · ArchUnit User Guide(`layeredArchitecture()` · `onionArchitecture()` 의 예) · Maven Central 의 ArchUnit 판 목록(1.4.1 이 있다). 실험 A · B 는 다시 돌리지 못해 읽어서 대조했다 — `git diff --stat` 의 줄마다 수와 합계(9/4 · 9/2), 위반 건수와 나열된 줄 수(3 · 3 · 4 · 2), jdeps 간선과 관찰의 말이 서로 맞다.

본 것 · 문제 없음.

| 파일:줄 | 갈래 | 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:134 | 구조 | `### 3. 규칙을 테스트로 강제 — ArchUnit` 절이 코드 블록 하나뿐이다. 규칙 세 벌(v1 계층 규칙 · 업무 → 영속 금지 · v2 양파 규칙)이 저마다 무엇을 막는지와 `withOptionalLayers(true)` · `ignoreDependency` 가 왜 있는지를 한 줄씩 블록 앞에 두는 안. 지금은 그 풀이가 다음 절(실험 B 의 관찰)에 가서야 나온다. | 절 안의 글을 새로 쓰는 일이라 고치지 않았다. | 제안 |

그대로 둔 것: 9번 정답의 "실행: `DB_URL`이 없으면 그 경로에서 실패, 있으면 그냥 동작"은 정리 글의 "컴파일은 되지만"보다 한 걸음 자세하나 실험 A 의 `Db.connect` 설명에서 따라 나온다. 6번 정답의 "포트·조립·매핑"에서 "매핑"은 장애 4 의 말이다. `consideringOnlyDependenciesInLayers()` 는 User Guide 의 예(`consideringAllDependencies()`)와 다른 선택지이고 실험 기록의 코드라 그대로 두었다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 39-component-principles

본 것: `2-summary.md` 267줄 · `1-question.md` 19줄 · `3-answer.md` 85줄.

대조한 출처: Martin "Granularity"("This is the fifth of my Engineering Notebook columns for The C++ Report." · REP "THE GRANULE OF REUSE IS THE GRANULE OF RELEASE. ONLY COMPONENTS THAT ARE RELEASED THROUGH A TRACKING SYSTEM CAN BE EFFECTIVELY REUSED." · CCP "THE CLASSES IN A PACKAGE SHOULD BE CLOSED TOGETHER AGAINST THE SAME KINDS OF CHANGES. A CHANGE THAT AFFECTS A PACKAGE AFFECTS ALL THE CLASSES IN THAT PACKAGE." · CRP "THE CLASSES IN A PACKAGE ARE REUSED TOGETHER. IF YOU REUSE ONE OF THE CLASSES IN A PACKAGE, YOU REUSE THEM ALL." · ADP "THE DEPENDENCY STRUCTURE BETWEEN PACKAGES MUST BE A DIRECTED ACYCLIC GRAPH (DAG)." · "the morning after syndrome" · 「Breaking the Cycle」의 두 방법 · "the package dependency structure jitters and grows. Thus the dependency structure must always be monitored for cycles.") · "Stability"("This is the sixth …" · SDP · SAP 의 정의 · 앞선 칼럼 목록의 "Nov/Dec, 1996" · "The area around (0,0) is a zone of exclusion … An example would be a database schema." · "Packages in the (1,1) zone … this too is a zone of exclusion." · "The Main Sequence") · "OO Design Quality Metrics"("October 28,1994" · Ca · Ce · "I : Instability : (Ce ÷ (Ca+Ce))" · "D : Distance … ranges from [0,~0.707]. (One can normalize this metric to range between [0,1] by using the simpler form |(A+I-1)|. I call this metric Dn)") · InformIT 목차(4부 12 · 13 · 14장) · Maven Central 의 `apache-maven` 판 목록(3.9.16 이 있다) · ArchUnit 판 목록.

다시 계산한 것: 실험 A 의 표 여덟 줄에서 I = Fo/(Fi+Fo) 와 D = |A+I−1| 을 다시 셈해 모두 맞았다(0.17 = 1/6 · 0.67 = 2/3 · 0.33). 실험 B 의 순환 넷은 표의 의존 대상에서 손으로 뽑아 보니 e→w→e · e→w→u→e · e→w→d→e · e→w→d→u→e 로 넷이고 모두 `entities → web` 을 지난다. 적용 5 의 awk 한 줄은 폴더 셋을 건드린 커밋 둘짜리 임시 저장소에서 `p[3]` 으로 돌려 `2 3` 이 나왔다. 실험 A · B · C 자체(JDK 21 · ArchUnit · Maven 컨테이너)는 다시 돌리지 못했다.

본 것 · 문제 없음.

그대로 둔 것: 8번 정답의 "추상 클래스 2개는 `MoneyFormat`·`OrderPolicy` 인터페이스다"는 정리 글에 없는 세부지만 질문의 답(꼭 나쁘지 않다 · 지표는 질문거리)을 바꾸지 않는다. 9번 정답의 "인터페이스를 의존받는 쪽에 두고"는 Martin 의 예(인터페이스를 `MyDialogs` 에 두고 `MyApplication` 이 상속)와 같은 방향이다. 긴장 삼각형과 지대 이름(고통 · 쓸모없음)은 글이 스스로 `[?]` 로 두었고 책 본문은 이번에도 열지 못했다. Gradle 의 순환 처리도 글의 `[?]` 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 40-codebase-structure

본 것: `2-summary.md` 302줄 · `1-question.md` 18줄 · `3-answer.md` 87줄.

대조한 출처: Simon Brown 의 `simonbrown.je/modular-monolith`("This is a republish of a blog post that was originally published on the "Coding the Architecture" blog in 2016 … A version of this was also published as "The missing chapter" in Clean Architecture." · "customers being able to view the status of their orders" · "a "component" - a grouping of related functionality behind a well-defined interface, which resides inside an execution environment (i.e. an application). This definition comes from the C4 model." · "if you make all types in your Java application public, the packages are simply an organisation mechanism (a grouping, like folders) rather than being used for encapsulation." · 배치 넷의 가시성 대목("the OrdersController provides the sole entry point into the package …" · "the OrdersComponent interface has an inbound dependency from the controller, but everything else can be made package protected") · "relaxed layered architecture" · "perhaps if you're trying to follow the CQRS pattern" · "This benefit is much less relevant with the navigation facilities of modern IDEs" · "you can make a distinction between types that are public and types that are published" · "Périphérique anti-pattern of ports and adapters") · Martin "Screaming Architecture"(30 September 2011 — "do they scream: Health Care System, or Accounting System, or Inventory Management System? Or do they scream: Rails, or Spring/Hibernate, or ASP?") · JEP 261(Release 9 · "to add a readability edge from the source module to the target module") · InformIT 목차("Chapter 21: Screaming Architecture" · "Chapter 34: The Missing Chapter"). 실험(JDK 21 의 `javac` · JPMS · jdeps)은 다시 돌리지 못해 읽어서 대조했다 — `--dirstat` 의 25% 넷과 100%, 4파일 4줄, jdeps 의 "마지막에서 두 번째 줄"이 출력과 맞다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:51 | 이해 | "그러면 네 가지 배치는 의존 화살표가 똑같아진다." → "그러면 Brown이 견주는 네 가지 배치(위의 셋과 포트와 어댑터)는 의존 화살표가 똑같아진다." | 1절의 제목과 그림은 배치를 셋으로 소개하는데 바로 다음 절이 풀이 없이 "네 가지"라고 한다. 넷째(포트와 어댑터)는 그 아래 표에 가서야 이름이 나온다. Brown 의 글은 by layer · by feature · ports and adapters · by component 넷을 견준다. | 고침 |
| `2-summary.md`:196 | 이해 | "`requires`가 가독성(readability) 간선, …" → "`requires`가 "읽는다" 간선(JEP 261의 readability edge — 한 모듈이 다른 모듈을 읽을 수 있다는 뜻이지, 글이 잘 읽힌다는 뜻의 가독성이 아니다), …" | 풀이 없이 나온 직역 낱말이다. 우리말의 "가독성"은 글이 잘 읽히는 정도인데 JPMS 의 readability 는 모듈 사이의 "reads" 관계다. JEP 261: "add a readability edge from the source module to the target module". | 고침 |
| `2-summary.md`:294 | 사실 | "장 번호(21장 …, 34장 …)는 독자 요약 저장소 목차로만 확인, 본문 미열람 [?] <…github.com/serodriguez68/clean-architecture>" → "장 번호(…)는 InformIT 목차로 확인, 본문 미열람 <…informit.com/store/clean-architecture-…>" | 틀린 것을 바로잡은 것이 아니라 확인 표시를 갱신한 것이다. 출판사 쪽 목차에 "Chapter 21: Screaming Architecture 195" · "Chapter 34: The Missing Chapter 303" 이 그대로 있다. 규칙 글 1절: `[?]` 는 확인하지 못한 것에만 붙인다. 같은 책을 단 38 · 39 가 이미 이 주소를 근거로 쓴다. | 고침 |
| `2-summary.md`:178 ~ 193 | 구조 | `## 쓰이는 자료구조·알고리즘` 안에 실험 출력 블록(jdeps 패키지 그래프)과 그 풀이가 들어 있다. 규칙 글 3절은 실험을 `## 동작·원리` 나 `## 적용` 안의 `### 실험: …` 절로 두라고 한다. 이 블록을 실험 A 바로 뒤의 새 절로 옮기고, 이 자리에는 "우회 경로는 간선 하나로 보인다(실험 …)"만 남기는 안. | 절을 더하고 옮기는 일이라 고치지 않았다. | 제안 |

그대로 둔 것: 6번 정답의 "프레임워크는 도구로 팔 길이만큼 떨어뜨린다"는 정리 글의 "프레임워크는 도구이고"보다 한 구절 길다(Martin 의 글에 있는 말이다). 9번 정답의 "dependency-cruiser `no-circular`"는 41 의 내용을 미리 든 것이다. 실험 A 의 "alice"는 출력에 보이지 않지만 실험의 설정이다. Spring 의 package-private 빈은 글의 `[?]` 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 08 의 합

- 본 줄: 1,966줄(다섯 주제 · 세 파일씩).
- 고침 8: 사실 1 · 질문정답 1 · 낡음 0 · 이해 6 · 문장 0. 구조 제안 2 · 확인하지 못함 1.
- 질문의 글을 고친 곳: 없음. 정답 글을 고친 곳은 37 의 7번 하나다. 38 · 39 는 고친 것이 없다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 10/10(36 ~ 39) · 9/9(40)로 앞뒤 같음 · 파일 목록 같음(바뀐 파일은 36 · 37 · 40 의 `2-summary.md` 와 37 의 `3-answer.md` 뿐이고 더하거나 지운 파일 없음) · `1-question.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다른 영역에 알릴 것 (묶음 08)

- 판 마디가 없는 Spring Boot 문서 주소(`docs.spring.io/spring-boot/reference/…`)는 이제 4.2.0 의 쪽을 연다. 36 이 옮긴 대목은 그대로였지만, 본문이 "Spring Boot 3.5" 라고 판을 밝히고 판 없는 주소를 단 다른 영역의 글은 대목이 그대로인지 볼 일이다.
- JPMS 의 readability 를 "가독성"으로만 옮긴 곳이 다른 영역(`languages/java` 의 모듈 주제 등)에도 있을 수 있다.

### 다음 묶음이 알아야 할 것 (묶음 08 뒤)

- 이 글들은 원본 글(`cs/systems/architecture-styles` · `cs/engineering/…`)의 절 번호와 인용을 자주 가리킨다. 가리킨 절을 열어 그 문장이 정말 그 절에 있는지 본다(37 은 적용 절의 문장을 1.3 의 것으로 가리켰다).
- 실험 출력 아래 "관찰" 줄이 파일 · 층의 수를 말하면 출력의 파일 이름을 하나씩 세어 맞춘다(37 의 "층마다 한 곳씩 4개"는 층 셋 + `Main` 이었다). 출력에 **없는** 줄도 본다(36 의 5) 에는 `stream()` 뒤의 줄이 없었다).
- 『Clean Architecture』 의 장 번호는 InformIT 목차로 확인된다 — "독자 요약으로만 확인 [?]" 이 남은 주제(41 이후)는 그 목차로 갈아 끼울 수 있다. Richards · Ford 책은 1장만 공개라 다른 장 번호는 확인하지 못한다.
- Martin 의 옛 칼럼 셋(Granularity · Stability · OO Design Quality Metrics)은 글이 단 주소에서 PDF 로 열린다. 41 이후가 같은 정의를 옮기면 대문자로 된 원문 정의와 접속사까지 맞춘다.
- 모형 실험(논리 시간 · 결정적)은 코드가 글에 다 있으면 작은 스크립트로 옮겨 다시 셈할 수 있다.

## 묶음 09 (2026-12-23) — 41 ~ 45

기준: `origin/main` a6b11ef7 · 시작할 때의 HEAD 5d7b281e · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.

### 41-architecture-fitness-rules

본 것: `2-summary.md` 325줄 · `1-question.md` 18줄 · `3-answer.md` 86줄.

대조한 출처: ArchUnit User Guide(지금 열리는 판이 "version 1.5.1" — "It does so by analyzing given Java bytecode, importing all classes into a Java code structure." · 4.7 Cycle Checks · 8.2.1 의 설정 예("# default is 100 cycles.maxNumberToDetect" · "# default is 20 cycles.maxNumberOfDependenciesPerEdge") · 8.2.2 `CycleDetector` · 8.6 "If violations are fixed, FreezingArchRule will automatically reduce the known stored violations to prevent any regression." · 8.6.1 "By default FreezingArchRule will ignore line numbers" · 8.6.2 "a CI build should probably never create a new the violation store" · `freeze.refreeze=true` · 9 "extended support for writing tests with JUnit 4, JUnit 5, and JUnit 6") · Maven Central 의 ArchUnit 판 목록(1.5.1 이 있다) · npm 의 dependency-cruiser(18.5.0 은 2026-09-30 에 올라왔다) · Node 배포 목록(v22.23.2) · import-linter 저장소의 `docs/contract_types/` · `docs/get_started/configure.md` · `docs/release_notes.md` · JLS 21 13장("A reference to a field that is a constant variable (§4.12.4) must be resolved at compile time to the value V denoted by the constant variable's initializer." · 13.4.9 "final Fields and static Constant Variables") · Simon Brown 의 글("I'd personally like to use the compiler to enforce my architecture if at all possible." · "they are fallible, and the feedback loop is longer than it should be" · "perhaps if you're trying to follow the CQRS pattern") · O'Reilly 의 『Building Evolutionary Architectures』 2판 목차(2장 "Fitness Functions" · 책의 날짜 2022-11-22).

다시 계산한 것: 실험 A 의 간선(웹 → 서비스 → 리포지토리 → 도메인 · 웹 → 리포지토리 우회 · 서비스 → 도메인 · 도메인 → 웹)에서 순환을 손으로 뽑으니 출력의 셋과 같다. 계층 규칙의 위반 3건(도메인 → 웹 1 · 우회 2)과 동결 뒤의 새 2건, 실험 C 의 남은 2건이 서로 맞다. JS 쪽의 "3 modules, 3 dependencies" → "4 modules, 4 dependencies"도 간선을 세어 맞았다. 실험 자체(JDK 21 · ArchUnit · node 22 컨테이너)는 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:221 | 낡음 | "계약 종류: Forbidden, Layers, Independence, Protected, Acyclic siblings" → "계약 종류: Forbidden, Protected, Layers, Independence, Private modules(2.17부터), Acyclic siblings" | import-linter 의 계약 종류 문서가 지금 여섯을 든다("Forbidden" · "Protected" · "Layers" · "Independence" · "Private modules" · "Acyclic siblings"). 릴리스 노트 "2.17 (2026-11-18) … Add `private_modules` contract type." — 글을 쓴 10월 뒤에 생겼다. | 고침 |
| `2-summary.md`:256 | 낡음 | "(설정: setup.cfg·.importlinter·pyproject.toml — …)" → "(설정: setup.cfg·.importlinter·pyproject.toml·importlinter.toml(2.18부터) — …)" | 설정 문서: "`setup.cfg` (INI format) · `.importlinter` (INI format) · `pyproject.toml` (TOML format) · `importlinter.toml` (TOML format)". 릴리스 노트 "2.18 (2026-12-17) … Add support for `importlinter.toml` configuration files." | 고침 |
| `2-summary.md`:127 | 이해 | "6단계: 기존 위반을 고치자 저장소가 3줄 → 0줄이 됐다." 뒤에 "3줄 가운데 도메인 → 웹 1건은 5단계(아래 실험 C의 Java 쪽)에서, 우회 2건은 이 6단계에서 고쳤다."를 더함 | 출력의 6단계 제목은 "기존 우회 고친 뒤"인데 우회는 위반 셋 가운데 둘뿐이다. 남은 하나(도메인 → 웹)는 실험 목록이 "C — `run2.sh` 5단계"로 적은 단계에서 고쳤고, 실험 C 의 출력에 우회 2건만 남은 것이 그것을 보인다. 그 설명 없이는 3 → 0 이 맞지 않는다. | 고침 |
| `2-summary.md`:318 | 사실 | "2장 "Fitness Functions" — O'Reilly 장 페이지 제목으로 확인, 본문 미열람 [?]" → "… O'Reilly 목차로 확인, 본문 미열람" | 틀린 것을 바로잡은 것이 아니라 확인 표시를 갱신한 것이다. O'Reilly 의 목차에 "2. Fitness Functions"가 있다(장 쪽 자체는 403). 규칙 글 1절: `[?]` 는 확인하지 못한 것에만. | 고침 |
| `3-answer.md`:8 | 이해 | "② 패키지·모듈 사이 순환(같은 컴파일 단위 안)" → "② 패키지·모듈 사이 순환(한꺼번에 컴파일되는 한 묶음 안의 패키지 순환은 컴파일러가 막지 않는다. Java 모듈 시스템(JPMS)의 `requires` 순환만은 컴파일 오류다)" | Java 에서 "컴파일 단위"는 소스 파일 하나를 가리키는 말(JLS 7.3)이라 "파일 하나 안의 순환"으로 읽힌다. 뜻한 것은 함께 컴파일되는 묶음이다. 출처 대조에서 범위를 좁혔다 — 처음 고친 글은 모듈까지 막지 않는다고 읽히는데, JLS 21 7.7.1절은 모듈이 "directly or indirectly expresses a dependence on itself"이면 해석이 실패해 컴파일 오류라고 적는다. | 고침 |

그대로 둔 것: 정리 글 10줄의 "패키지·모듈 사이 순환"에서 JPMS 모듈끼리의 순환은 컴파일러가 막지만, 글은 가시성으로 막히지 않는 것을 말하는 자리라 두었다. 8번 정답의 "5번" 가리킴은 맞다. `consideringOnlyDependenciesInLayers()` 는 실험 기록의 코드다. Checkstyle `ImportControl` 은 글의 `[?]` 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 2 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 42-ui-architecture-patterns

본 것: `2-summary.md` 260줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

대조한 출처: Fowler "GUI Architectures"("18 July 2006" · "I've lost count of the times I've seen something described as MVC which turned out to be nothing like it." · "At the heart of MVC, and the idea that was the most influential to later frameworks, is what I call Separated Presentation." · "the only way I could see what was going on was via a debugger and trace statements. Observer behavior is hard to understand and debug because it's implicit behavior." · "MVP is an architecture that first appeared in IBM and more visibly at Taligent during the 1990's. It's most commonly referred via the Potel paper." · "remove any view/controller separation" · "packaging all the edits to the model in a command - this provides a good foundation for providing undo/redo behavior") · PoEAA 카탈로그("A controller that handles all requests for a Web site." · "An object that handles a request for a specific page or action on a Web site." · "Renders information into HTML by embedding markers in an HTML page.") · Gossman 의 글(쪽의 날짜 2005-10-08 · "The term means "Model of a View" … the ViewModel contains data-transformers that convert Model types into View types, and it contains Commands the View can use to interact with the Model.") · Flux "In-Depth Overview"("We found that two-way data bindings led to cascading updates, where changing one object led to another object changing, which could also trigger more updates.") · `Dispatcher.js`("Dispatch.dispatch(...): Cannot dispatch in the middle of a dispatch." · `_isDispatching` · `_isHandled` · `_isPending`) · 저장소는 보관 상태 · npm 의 flux(4.0.4) · Spring Framework 문서("designed around the front controller pattern where a central Servlet, the DispatcherServlet, provides a shared algorithm for request processing") · React 블로그("May 06, 2014 by Bill Fisher and Jing Chen") · Elm 가이드(Model · View · Update).

다시 돌린 것: 양방향 바인딩 실험을 글의 코드 그대로 작은 스크립트로 옮겨 Node 18 에서 돌렸다. 8000 은 갱신 2회, 12000 은 4회, 10500 은 `RangeError` 이고 처음 여섯 줄이 글과 글자까지 같다. 넘치기까지의 횟수는 2165회로 글의 2058회와 다른데, 글이 스스로 "스택 크기가 다르면 숫자도 달라진다"고 적은 대로다(판이 다르다). flux 패키지를 쓰는 단방향 쪽은 돌리지 않고 `Dispatcher.js` 의 문구와 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:252 | 낡음 | Reenskaug 자료 페이지의 주소 뒤에 "(2026-12-23 현재 이 주소는 404 — 2023-12-13 보관본 <https://web.archive.org/web/20231213040901/https://folk.universitetetioslo.no/trygver/themes/mvc/mvc-index.html>)"를 더함 | 그 주소와 그 위 폴더가 모두 404 이고, 안내 쪽은 옮기지 않은 개인 쪽이라고 적는다. 처음에는 Internet Archive 가 "Temporarily Offline"이어서 보관본을 찾지 못했으나, 출처 대조 때 2023-12-13 보관본이 열려 그 주소를 달았다. | 고침 |
| `2-summary.md`:236 | 문장 | "Flux 자체가 강제하는 것은 디스패치 중 디스패치 거부다 — 디스패처는 디스패치 중 디스패치를 거부해 연쇄를 막는다." → "Flux 자체가 강제하는 것은 따로 있다 — 디스패처가 디스패치 도중의 디스패치를 거부해 연쇄를 막는다." | 같은 말이 줄표 앞뒤로 두 번 나왔다. 뜻은 같다. | 고침 |
| `2-summary.md`:29 · 41 · 252 | 사실 | Smalltalk MVC 의 "1978–79 Xerox PARC"(Reenskaug 자료 페이지가 근거). 원래 쪽은 404 다. | 보관본의 제목이 "MVC XEROX PARC 1978-79"이고 본문이 "from the summer og 1978 to the summer of 1979"라고 적는다. 글이 맞다. | 문제 없음 |

그대로 둔 것: Elm Architecture 의 시작 연도는 글이 스스로 확인하지 않았다고 적었다. 120줄과 4번 정답의 "`--stack-size=2000`에서 4190회"는 그때의 재실행 기록이다. 정답 5 의 `waitFor([토큰…])` 는 정리 글의 `waitFor()` 와 같은 것이다.

문장 다듬기: 1줄(위 표).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 43-data-across-boundaries

본 것: `2-summary.md` 258줄 · `1-question.md` 18줄 · `3-answer.md` 84줄.

대조한 출처: PoEAA "Data Transfer Object"("An object that carries data between processes in order to reduce the number of method calls." · "It needs to be serializable to go across the connection. Usually an assembler is used on the server side to transfer data between the DTO and any domain objects.") · "Remote Facade"("Provides a coarse-grained facade on fine-grained objects to improve efficiency over a network." · "Within a single address space fine-grained interaction works well, but this happy state does not exist when you make calls between processes." · "the Remote Facade contains no domain logic. All the Remote Facade does is translate coarse-grained methods onto the underlying fine-grained objects.") · Fowler "LocalDTO"("21 October 2004" · "Not just do you not need them in a local context, they are actually harmful both because a coarse-grained API is more difficult to use and because you have to do all the work moving data from your domain or data source layer into the DTOs." · "As my contributor Randy Stafford says in P of EAA "Don't underestimate the cost of [using DTOs].... It's significant, and it's painful - perhaps second only to the cost and pain of object-relational mapping"." · "Another argument I've heard is using them in case you want to distribute later. This kind of speculative distribution boundary is what I rail against with the FirstLaw." · "One case where it is useful to use something like a DTO is when you have a significant mismatch between the model in your presentation layer and the underlying domain model.") · jackson-core 2.18 `StreamWriteConstraints`(`DEFAULT_MAX_DEPTH = 1000` · `@since 2.16`) · jackson-databind 2.15 `BeanSerializerBase`("Infinite recursion (StackOverflowError)") · MapStruct `Mapper.java` · `MapperConfig.java`(`unmappedTargetPolicy() default ReportingPolicy.WARN`) · Spring Boot `JpaBaseConfiguration`(main 은 `module/spring-boot-jpa/…` · 3.5.x 는 `spring-boot-project/spring-boot-autoconfigure/…` — 둘 다 `@ConditionalOnWebApplication(type = Type.SERVLET)` · `matchIfMissing = true` · "spring.jpa.open-in-view is enabled by default.") · Maven Central 의 판 목록(hibernate-core 7.4.11.Final · h2 2.5.252 · jackson-databind 2.22.3 이 있다).

다시 계산한 것 · 돌린 것: 왕복 `3 + 2N` 은 N = 1 · 10 · 50 에서 5 · 23 · 103 으로 출력과 같고, 5ms 를 곱한 값(25 · 115 · 515)이 출력의 시간(26 · 119 · 527)과 어긋나지 않는다. 진단 명령은 임시 폴더에 패키지 깊이가 둘인 소스를 두고 bash 에서 돌려 보았다(아래 표). Hibernate · Jackson · 레코드 실험(JDK 21)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:190 | 사실 | 진단 명령의 둘째 줄 앞에 `shopt -s globstar   # bash: 이것을 켜야 아래의 ** 가 여러 단계 폴더에 맞는다(끄면 한 단계만 맞아 "No such file"이 나오거나 더 깊은 폴더가 말없이 빠진다)` 한 줄을 더함 | `src/main/java/**/web` 은 bash 의 기본 설정에서 `**` 가 `*` 처럼 한 단계에만 맞는다. `src/main/java/com/shop/web/` 을 둔 임시 폴더에서 글의 명령은 "그런 파일이나 디렉터리가 없습니다"로 끝났고(종료 코드 1), `globstar` 를 켜니 `public ResponseEntity<Member` · `public Member` 두 줄이 나왔다. 출처 대조에서 끈 상태로 한 단계 폴더(`x/web`)를 함께 두니 그 한 줄만 나오고 `com/shop/web` 은 오류 없이 빠졌다(종료 코드 0) — 주석에 그 경우도 적었다. | 고침 |
| `2-summary.md`:116 | 질문정답 | "… 도메인에서 DTO로 옮기는 매핑 일이 생긴다." 뒤에 ""나중에 분산할지 모르니" 미리 둔다는 주장도, 추측으로 원격 경계를 긋는 일이라며 받아들이지 않는다."를 더함 | 6번 정답이 이 반론을 답의 하나로 드는데 정리 글에 없었다. 원문: "Another argument I've heard is using them in case you want to distribute later. This kind of speculative distribution boundary is what I rail against with the FirstLaw." | 고침 |
| `3-answer.md`:58 | 이해 | ""나중에 분산할지 몰라서"도 투기적이라고 본다." → ""나중에 분산할지 몰라서" 미리 두는 것도 추측으로 원격 경계를 긋는 일이라고 본다." | "투기적"은 speculative 의 직역이라 뜻이 통하지 않는다(여기서는 추측에 기댄다는 뜻). 정리 글에 더한 문장과 말을 맞췄다. | 고침 |

그대로 둔 것: 8번 정답의 "서비스 테스트는 직렬화를 안 하니 통과한다"는 정리 글의 관찰 2 에서 따라 나온다. 관찰 1 의 "깊이 1000 에서 중단"과 오류 문구의 "(1001) exceeds … (1000"은 같은 말이다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 44-architecture-in-code

본 것: `2-summary.md` 275줄 · `1-question.md` 19줄 · `3-answer.md` 70줄.

대조한 출처: Cockburn "Hexagonal Architecture"(의도문 · "ports and adapters show up in two flavors, which I'll call primary and secondary … They could be also called driving adapters and driven adapters." · FIT 와 목의 예) · Martin "The Clean Architecture"("the name of something declared in an outer circle must not be mentioned by the code in the an inner circle" · "By the same token, data formats used in an outer circle should not be used by an inner circle, especially if those formats are generate by a framework in an outer circle." · "the source code dependencies oppose the flow of control at just the right points across the boundary") · Graça 의 글("November 16, 2017" · "it is of utmost importance that the Ports are created to fit the Application Core needs and not simply mimic the tools APIs") · Simon Brown 의 글("this is very much an idealistic solution, because there are real-world performance, complexity, and maintenance issues associated with breaking your source code up in this way") · InformIT 의 『Clean Architecture』 목차("Chapter 22: The Clean Architecture").

다시 계산한 것: 실험 B 의 `git diff --stat` 을 줄마다 `+` `-` 로 세어 합계 줄과 맞춰 보았다 — C1 6/1 · 6/1, C2 2/1 · 4/3 · 5/4, C3 1/0 · 1/0 · 1/1 이 모두 맞고, 그 아래 "정리" 표와 관찰 2 의 "+5 −1, 영속 모델 +1", 관찰 3 의 "2 → 4"도 맞다. 실험 A 의 파일 수 · 줄 수는 핵심 문장 · 4번 정답과 같다. 실험(JDK 21 · ArchUnit)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:46 | 질문정답 | 의존성 규칙의 풀이 끝에 "바깥 원에서 쓰는 데이터 형식(특히 프레임워크가 만든 것)도 안쪽 원에서 쓰지 않는다."를 더함 | 3번 질문이 "의존성 규칙은 무엇을 금지하나"를 묻고 정답이 이것을 답의 하나로 드는데 정리 글에 없었다. 원문: "data formats used in an outer circle should not be used by an inner circle, especially if those formats are generate by a framework in an outer circle." | 고침 |
| `2-summary.md`:105 | 이해 | 실험 표기 줄 끝에 "— 계층형의 위반 5건 가운데 3줄만 옮겼다"를 더함 | 출력의 머리는 "was violated (5 times)"인데 아래에 위반 줄이 셋뿐이고, 줄였다는 표시가 없었다. 빠진 두 줄을 지어 넣지 않고 줄였다는 것만 밝혔다. | 고침 |
| `2-summary.md`:269 | 사실 | "22장 … — 장 번호는 독자 요약 저장소 목차로만 확인, 본문 미열람 [?] <…github.com/serodriguez68/clean-architecture>" → "… 장 번호는 InformIT 목차로 확인, 본문 미열람 <…informit.com/store/clean-architecture-…>" | 확인 표시를 갱신한 것이다. 출판사 쪽 목차에 "Chapter 22: The Clean Architecture"가 있다. 같은 책을 단 38 · 40 과 같은 주소다. | 고침 |
| `2-summary.md`:87 ~ 93 | 구조 | `### 3. 코드 핵심` 끝의 실행 출력이 "실험 B의 변경 C1~C3을 모두 적용한 뒤"의 것이라, C2 가 더하는 `grade` 가 C2 를 소개하기(127줄) 전에 먼저 나온다. 이 출력을 실험 B 의 끝으로 옮기거나, 이 자리에는 변경 전(base)의 출력을 두는 안. | 출력을 옮기거나 바꾸는 일이라 고치지 않았다(base 의 출력은 글에 없다). | 제안 |

그대로 둔 것: 3번 정답의 "테스트 하네스(FIT)" · "목"은 Cockburn 의 예이고 정리 글의 "테스트" · "DB, 외부 API"보다 자세할 뿐이다. 5번 정답의 "새 영속 객체를 만들면 버전이 사라진다"는 관찰 2 와 같은 말이다. 진단 명령의 jdeps 줄은 읽어서만 보았다.

문장 다듬기: 0줄.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 45-monolith-vs-microservices

본 것: `2-summary.md` 323줄 · `1-question.md` 18줄 · `3-answer.md` 94줄.

대조한 출처: Lewis · Fowler "Microservices"("25 March 2014" · "a suite of small services, each running in its own process and communicating with lightweight mechanisms, often an HTTP resource API. These services are built around business capabilities and independently deployable by fully automated deployment machinery. There is a bare minimum of centralized management of these services, which may be written in different programming languages and use different data storage technologies.") · "MicroservicePrerequisites"("28 August 2014" · "Rapid provisioning: you should be able to fire up a new server in a matter of hours." · "Basic Monitoring" · "detecting a drop in orders" · "a DeploymentPipeline that can execute in no more than a couple of hours" · "if you don't have certain baseline competencies, you shouldn't consider using the microservice style") · "MicroservicePremium"("13 May 2015" · "don't even consider microservices unless you have a system that's too complex to manage as a monolith") · "MonolithFirst"("3 June 2015" · 두 관찰 · "The first reason for this is classic Yagni." · "Any refactoring of functionality between services is much harder than it is in a monolith." · "anybody's advice on these topics must be seen as tentative") · Newman 의 두 책 쪽(2판의 "Chapter 2, How to Model Microservices" · "Chapter 3, Splitting the Monolith" · 『Monolith to Microservices』 의 "Chapter 4: Decomposing The Database · Pattern: The Shared Database") · microservices.io("Services must be loosely coupled so that they can be developed, deployed and scaled independently" · "Keep each microservice's persistent data private to that service and accessible only via its API.") · Shopify 의 글("Published on Feb 21, 2019" · "A modular monolith is a system where all of the code powers a single application and there are strictly enforced boundaries between different domains.") · Prime Video 의 글(글이 단 보관본 — "Marcin Kolny Mar 22, 2023" · "hit a hard scaling limit at around 5% of the expected load" · "AWS Step Functions charges users per state transition" · S3 를 거치는 프레임 전달) · Spring Modulith 의 검증 문서(세 규칙) · OpenJDK 21u `ServerConfig.java`(`noDelay = Boolean.getBoolean("sun.net.httpserver.nodelay")` — 기본 false) · 이 저장소의 `cs/reliability/01-…`(99.5010% · 99.4957%).

다시 계산한 것 · 돌린 것: 0.999⁵ = 0.99501. 실험 B 의 `git diff --stat` 세 벌(5/5 · 3/3 · 3/3)을 줄마다 세어 합계와 맞았다. 진단의 awk 한 줄은 폴더 셋을 건드린 커밋 셋짜리 임시 저장소에서 돌려 `2 a b` · `1 a c` 가 나왔다(mawk). 실험 A(JDK 21 의 `HttpServer`)는 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:44 | 이해 | "경계 없이 나누면 오른쪽 위가 아니라 왼쪽 아래(분산 모놀리스)로 간다." → "경계 없이 나누면 오른쪽 아래(마이크로서비스)가 아니라 왼쪽 아래(분산 모놀리스)로 간다." | 바로 위 2×2 표에서 오른쪽 위는 모듈러 모놀리스(배포 단위 1개)다. 서비스로 나누며 바란 칸은 오른쪽 아래의 마이크로서비스다. 1번 정답의 표도 같은 배치다. | 고침 |
| `2-summary.md`:319 | 낡음 | "…"Verifying Application Module Structure"(2.1.1)" → "…(2.1.1 때 읽음 — 2026-12-23 현재 이 주소는 2.2.0의 쪽을 열고, 규칙 세 줄은 그대로다)" | 판 마디가 없는 주소가 지금은 2.2.0 을 연다(쪽의 `version` 2.2.0). 규칙 세 줄("No cycles on the application module level" · "Efferent module access via API packages only" · "Explicitly allowed application module dependencies only (optional)")은 글이 옮긴 것과 같다. 본문 237줄의 "문서(2.1.1)"는 읽은 판을 적은 것이라 두었다. | 고침 |

그대로 둔 것: 3번 정답의 "같은 조건으로 다시 돌린 2회는 1.2~1.7μs, 3324~3443μs"는 정리 글에 없는 재실행 기록이나 답(수천 배)을 바꾸지 않는다. Newman 2판의 "분산 모놀리스" 정의 자리는 글의 `[?]` 그대로다(본문은 이번에도 열지 못했다). Prime Video 글은 글이 단 보관본 주소로 열렸다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 09 의 합

- 본 줄: 1,935줄(다섯 주제 · 세 파일씩).
- 고침 15: 사실 3 · 질문정답 2 · 낡음 4 · 이해 5 · 문장 1. 구조 제안 1 · 확인하지 못함 0.
- 질문의 글을 고친 곳: 없음. 정답 글을 고친 곳은 41 의 1번 · 43 의 6번 둘이다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 9/9(41 · 42 · 43 · 45) · 10/10(44)로 앞뒤 같음 · 파일 목록 같음(바뀐 파일은 다섯 주제의 `2-summary.md` 와 41 · 43 의 `3-answer.md` 뿐이고 더하거나 지운 파일 없음) · `1-question.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다른 영역에 알릴 것 (묶음 09)

- import-linter 는 2.17(2026-11-18)에 `private_modules` 계약을, 2.18(2026-12-17)에 `importlinter.toml` 설정 파일과 `ignored_imports`(옛 `ignore_imports` 는 경고와 함께 아직 동작)를 더했다. 계약 종류 · 설정 파일 · 그 옵션 이름을 적은 다른 영역의 글(`languages/python` 등)이 있으면 볼 일이다.
- 판 마디가 없는 Spring Modulith 문서 주소(`docs.spring.io/spring-modulith/reference/…`)는 지금 2.2.0 을 연다.
- Reenskaug 의 MVC 자료 쪽(`folk.universitetetioslo.no/trygver/…`)은 404 다(보관본 <https://web.archive.org/web/20231213040901/https://folk.universitetetioslo.no/trygver/themes/mvc/mvc-index.html>). 같은 주소를 단 글(변천사 · `web-platform` 등)이 있으면 볼 일이다.
- bash 에서 `**` 를 쓰는 진단 명령은 `shopt -s globstar` 없이는 한 단계에만 맞는다. 다른 영역의 진단 명령에도 같은 꼴이 있을 수 있다.

### 다음 묶음이 알아야 할 것 (묶음 09 뒤)

- O'Reilly 의 책은 장 쪽이 403 이어도 목차 API(`/api/v2/epubs/urn:orm:book:<ISBN>/table-of-contents/`)가 열린다 — "장 제목만 확인 [?]"이 남은 O'Reilly 책(Richards · Ford 포함)은 이것으로 장 번호와 제목을 확인할 수 있다.
- 글 안의 표 · 그림의 칸을 "오른쪽 위" 같은 말로 가리키면 그림에서 그 칸을 짚어 본다(45). 출력 머리의 "(N times)"와 아래에 옮긴 줄 수가 다르면 줄였다는 표시가 있는지 본다(44).
- 셸 진단 명령은 임시 폴더에서 한 번 돌려 본다(43 의 `**`). 정답이 "~도 든다"로 더한 항목은 정리 글에 있는지 본다(43 · 44).

## 묶음 10 (2026-12-23) — 46 ~ 50

기준: `origin/main` a6b11ef7 · 시작할 때의 HEAD 24608ea5 · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK(아래 "묶음 10 의 합"의 덧말) · 생성 문서 일치.

### 46-quality-attributes-and-tradeoffs

본 것: `2-summary.md` 253줄 · `1-question.md` 18줄 · `3-answer.md` 85줄.

대조한 출처: iso25000.com 의 ISO/IEC 25010 해설 쪽(쪽 셋 — "comprises the nine quality characteristics" · 하위 특성 40개의 이름: Functional completeness / correctness / appropriateness · Time behaviour / Resource utilization / Capacity · Co-existence / Interoperability · Appropriateness recognizability … Self-descriptiveness 여덟 · Faultlessness / Availability / Fault tolerance / Recoverability · Confidentiality … Resistance 여섯 · Modularity … Testability 다섯 · Adaptability / Scalability / Installability / Replaceability · Operational constraint … Safe integration 다섯 · "Modularity - Degree to which a system or computer program is composed of discrete components such that a change to one component has minimal impact on other components.") · ATAM 기술 보고서 CMU/SEI-2000-TR-004("August 2000" · 아홉 단계와 "5. Generate quality attribute utility tree" · "the stakeholders cannot reliably and repeatably make finer distinctions than High, Medium, and Low" · "by the importance of each node to the success of the system and the degree of perceived risk posed by the achievement of this node (i.e., how easy the architecture teams feel this level … will be to achieve)" · "A sensitivity point is a property of one or more components (and/or component relationships) that is critical for achieving a particular quality attribute response." · "A tradeoff point is found in the architecture when a parameter of an architectural construct is host to more than one sensitivity point where the measurable quality attributes are affected differently by changing that parameter. For example, if increasing the speed of the communication channel mentioned above improves throughput but reduces its reliability, then the speed of that channel is a tradeoff point.") · 『Software Architecture in Practice』 2판 4장의 강의용 사본("It consists of six parts." · Source of stimulus / Stimulus / Environment / Artifact / Response / Response measure) · O'Reilly 의 4판 목차(2021-08-03 · "3. Understanding Quality Attributes" · "3.3 Specifying Quality Attribute Requirements: Quality Attribute Scenarios") · 이 저장소의 `cs/engineering/engineering-axes/README.md`("A를 위해 B를 얼마만큼 내줬고, 그 판단 근거는 C였습니다.").

다시 계산한 것: 2114.5 ÷ 56.6 = 37.4("약 37배") · TTL 0 의 읽기 수(3초 ÷ (2.1ms + 0.2ms) ≈ 1,300 — 출력 1,252) · TTL 10 의 읽기당 DB 호출 0.0264 가 1% 를 넘어 p99 가 2.1ms 에 남고 TTL 100 의 0.0027 은 1% 아래라 p99 가 2.2μs 로 내려가는 것 · 말하기 틀의 "p99 2.2ms → 2μs대 · 낡은 값 약 89%"(TTL 0 의 2223.1μs · TTL 100 의 2.2μs · 89.7%)가 표와 맞다. 실험(JDK 21)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:251 | 낡음 | "… 6요소(강의용 사본으로 열람). 최신판의 장 번호·변경 내용은 확인하지 못했다 [?]" → "… 6요소(강의용 사본으로 열람). 4판(2021)에서는 3장 "Understanding Quality Attributes"의 3.3절 "Specifying Quality Attribute Requirements: Quality Attribute Scenarios"로 옮겨졌다(O'Reilly 목차로 장·절 제목만 확인, 4판 본문은 열지 못했다)" | 확인 표시를 갱신한 것이다. O'Reilly 의 목차 API(`/api/v2/epubs/urn:orm:book:9780136885979/table-of-contents/`)에 "Part II: Quality Attributes" 아래 "3. Understanding Quality Attributes" 와 그 3.3절이 있다. 4판에서 요소의 수와 이름이 그대로인지는 본문을 열지 못해 적지 않았다. | 고침 |

그대로 둔 것: ISO 표준 본문은 글이 스스로 밝힌 대로 해설 쪽으로만 대조했다(해설 쪽의 9특성 · 하위 특성은 글의 그림과 모두 맞다). 4번 정답의 "성능·가용성·보안·수정성"은 보고서의 "performance, modifiability, security, and availability"와 같다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 47-architecture-decision-records

본 것: `2-summary.md` 289줄 · `1-question.md` 18줄 · `3-answer.md` 98줄.

대조한 출처: Nygard "Documenting Architecture Decisions"("Blindly accept the decision." · "Blindly change it." · "the development team becomes afraid to change anything and the project collapses under its own weight" · "(E.g., the decision supported a non-functional requirement that hasn't been tested yet.)" · "those that affect the structure, non-functional characteristics, dependencies, interfaces, or construction techniques" · "We will keep ADRs in the project repository under doc/arch/adr-NNN.md" · "Numbers will not be reused." · "it may be marked as "deprecated" or "superseded" with a reference to its replacement" · "ADR 9: LDAP for Multitenant Integration" · "technological, political, social, and project local" · "All consequences should be listed here, not just the "positive" ones." · "one or two pages long") · adr-tools 저장소(커밋 `b3279ba` 2020-03-30 — 저장소의 가장 새 커밋 · `src/adr-new` 103행 `slug=$(echo -n $title | tr -Ccs [:alnum:] - | …)` · 117행 `"Superceded by"` · 119행 `"Supercedes"`) · MADR 저장소(릴리스 4.0.0 2024-09-17 — 지금도 가장 새 릴리스 · `template/adr-template.md` 의 메타데이터 다섯과 절 이름 · `adr-template-minimal.md` 의 절 넷 · Confirmation 의 안내 "E.g., a design/code review or a test with a library such as ArchUnit can help validate this.") · adr.github.io(AD · ASR · ADR · decision log 의 정의) · Thoughtworks Radar("Nov 2017 Adopt" · "May 2018 Adopt" · "We recommend storing these details in source control, instead of a wiki or website, as then they can provide a record that remains in sync with the code itself.").

돌려 본 것: `printf '결제 abc' | tr -Ccs '[:alnum:]' -` → `-abc`(GNU coreutils 9.4 · ko_KR.UTF-8 — 관찰 2 와 같다). 「진단·점검 스크립트」의 역링크 검사는 ADR 둘짜리 임시 폴더에서 돌려 글의 출력과 같은 두 경우(정상 — 출력 없음 · 역링크를 지운 뒤 — `역링크 없음: doc/adr/0002-.md -> doc/adr/0004-2.md`)가 나왔다. adr-tools 로 만드는 실험과 git 실험은 다시 돌리지 않고 소스와 대조했다(한글 제목 둘의 slug `""` · `2`, 영문이 섞인 제목의 `redis`).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:158 | 질문정답 | MADR 을 소개하는 줄 끝에 "대안을 적어 두면 같은 대안을 다시 꺼내 다시 기각하는 일이 줄고, 확인 방법(템플릿의 예: 설계·코드 리뷰, ArchUnit 같은 테스트)을 적어 두고 실제로 돌리면 결정이 코드에서 조용히 어겨지는 것을 알아챌 수 있다(이 노트의 풀이)."를 더함 | 7번 질문이 "어떤 실패를 막나"를 묻고 정답이 이 둘을 답하는데, 정리 글에는 두 절의 이름만 있었다. 예는 MADR 4.0.0 템플릿의 Confirmation 안내문에서 옮겼고, 막는 실패의 풀이는 출처의 말이 아니라서 "이 노트의 풀이"라고 밝혔다. 출처 대조에서 "적어 두면 … 잡는다"를 "적어 두고 실제로 돌리면 … 알아챌 수 있다"로 좁혔다 — 적기만 하고 돌리지 않으면 잡지 못하고, 템플릿도 "can help validate"라고만 적는다. | 고침 |

그대로 둔 것: 7번 질문의 "절 두 가지"는 정리 글이 굵게 든 둘(검토한 대안 · 확인 방법)로 답이 정해지고, 정답이 전체판의 나머지 둘(Decision Drivers · Pros and Cons)을 따로 밝혀 둔다. 2번 정답의 제목 예와 "기술·정치·사회·프로젝트"는 Nygard 원문 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 48-configuration-and-12factor

본 것: `2-summary.md` 296줄 · `1-question.md` 19줄 · `3-answer.md` 98줄.

대조한 출처: 12factor.net 의 네 쪽(바닥글 "Written by Adam Wiggins • Last updated 2017" — 지금도 같다 · Background 의 "via our work on the Heroku platform" · III 의 설정 세 가지 · "A litmus test … whether the codebase could be made open source at any moment, without compromising any credentials." · "does not include internal application config, such as config/routes.rb in Rails, or how code modules are connected in Spring. This type of config does not vary between deploys, and so is best done in the code." · 환경 변수의 근거 세 가지 · "new environment names are necessary, such as staging or qa … joes-staging, resulting in a combinatorial explosion of config" · "env vars are granular controls, each fully orthogonal to other env vars" · V 의 "it is impossible to make changes to the code at runtime, since there is no way to propagate those changes back to the build stage" · "Releases are an append-only ledger and a release cannot be mutated once it is created. Any change must create a new release." · X 의 "The tools gap") · Spring Boot 레퍼런스 "Externalized Configuration"(지금 여는 판 4.2.0 — "Later property sources can override the values defined in earlier ones." · 소스 열다섯의 순서 · 설정 데이터 파일 넷의 순서 · "Replace dots (.) with underscores (_)." "Remove any dashes (-)." "Convert to uppercase." · `SPRING_MAIN_LOGSTARTUPINFO`) · Maven Central 의 `spring-boot-dependencies-4.1.1.pom`(`<spring-framework.version>7.0.9</spring-framework.version>` — 실험 표기와 같다).

돌려 본 것: 「진단 — 환경 사이 드리프트」의 스크립트를 예시 설정 두 벌로 돌려 `FEATURE_NEW_CHECKOUT` 과 `PAYMENT_RETRY_MAX: 2 vs 5` 가 나왔다(허용 목록의 `DB_URL` 은 빠진다). 한 키가 다른 키의 앞머리인 경우(`A` · `A_B` · `A-C`)도 C 로캘과 ko_KR 로캘에서 맞게 나왔다. Spring Boot 실험과 Docker 실험은 다시 돌리지 못해 출력 안의 값끼리 대조했다(1000 → 3000 → 4000 → 5000 · 키 길이 23 = `sk_test_FAKE_0123456789` 의 글자 수).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:291 | 낡음 | "…환경 변수 이름 규칙(2026-10-02 열람, 현재판)" → "…환경 변수 이름 규칙(2026-10-02 열람 — 2026-12-23 현재 이 주소는 4.2.0의 쪽을 열고, 소스의 순서와 이름 규칙 세 줄은 그대로다)" | 판 마디가 없는 주소가 지금은 4.2.0 을 연다(쪽의 `version` 4.2.0). "현재판"은 읽는 때에 따라 달라지는 말이다. 글이 옮긴 순서(기본 속성 → `@PropertySource` → 설정 데이터 → OS 환경 변수 → 시스템 속성 → … → 명령줄 인자 → 테스트용)와 이름 규칙은 4.2.0 의 쪽에서도 같다. | 고침 |

그대로 둔 것: 우선순위 그림은 "발췌"라고 밝혀 두었고 설정 데이터와 OS 환경 변수 사이의 `RandomValuePropertySource` 를 뺀 것은 순서를 바꾸지 않는다. 8번 정답의 "프로세스 환경을 덤프하는 로그·진단 도구"와 10번 정답의 "캐시·레지스트리의 옛 태그"는 정리 글보다 자세할 뿐 답을 바꾸지 않는다. whiteout 과 레이어의 설명은 글이 밝힌 대로 실험 출력이 근거다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 49-multi-tenancy

본 것: `2-summary.md` 262줄 · `1-question.md` 19줄 · `3-answer.md` 90줄.

대조한 출처: AWS SaaS Lens "Silo, Pool, and Bridge Models"("tenants are provided dedicated resources" · "a fully independent infrastructure stack. Or, perhaps each tenant of your system has a separate database" · "a silo environment still relies on a shared identity, onboarding, and operational experience … This differentiates SaaS from a managed service model" · "including compute, storage, messaging, etc." · "The regulatory profile of a service's data and its noisy neighbor attributes might steer a microservice to a silo model. Meanwhile the agility, access patterns, and cost profile of another microservice could tip it toward a pool model.") · Azure "Tenancy models"("Automated single-tenant deployments" · "Fully multitenant deployments" · "Vertically partitioned deployments" — "most of your customers' data and application tiers on multitenant infrastructures, but you deploy single-tenant infrastructures for customers who require higher performance or data isolation") · Azure "Noisy Neighbor antipattern"("also occurs when each individual tenant consumes only a small portion of the system's capacity. However, the combined resource usage of many tenants can result in a peak in overall usage" · "In most cases, individual tenants don't intend to cause noisy neighbor problems." · "Regardless of the cause, it's important to treat these problems as resource governance problems and to apply usage quotas, throttling, and governance controls" · "Be transparent with clients about any throttling mechanisms or usage quotas that you enforce.") · Spring Framework 레퍼런스의 캐시 쪽(지금 여는 판 7.1.1 — "If no parameters are given, return SimpleKey.EMPTY." "If only one parameter is given, return that instance." "If more than one parameter is given, return a SimpleKey that contains all parameters.") · 이 저장소의 `cs/systems/multi-tenancy/2-summary.md`(「새는 경로 여덟」의 L1 ~ L8).

다시 계산한 것: 실험 B — A 의 200개 × 20ms ÷ 워커 4 = 1,000ms(출력 1,026) · 동시 3개로 묶으면 200 × 20 ÷ 3 ≈ 1,333ms(출력 1,367) · B 가 0 ~ 95ms 에 낸 작업이 A 의 줄 끝(약 1초)을 기다리므로 920 ~ 1,011ms. 실험(JDK 21)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:129 | 이해 | "**쿼터는 공정함을 사고 최대 처리량을 낸다.**" → "**쿼터는 최대 처리량을 내주고 공정함을 산다.**" | "처리량을 낸다"는 "처리량을 만들어 낸다"로 읽혀 바로 앞 문장(A 의 배치가 1026ms → 1367ms 로 늦어졌다 · "워커 하나를 B 몫으로 남겨 둔 비용")과 거꾸로다. 값을 치른다는 뜻이 드러나게 고쳤다. | 고침 |
| `3-answer.md`:58 | 이해 | "쿼터는 공정함을 사고 큰 테넌트의 최대 처리량을 낸다." → "쿼터는 큰 테넌트의 최대 처리량을 내주고 공정함을 산다." | 위와 같은 문장이다. | 고침 |
| `3-answer.md`:75 | 이해 | "그 밖에 조건 누락 경로(L1·L3·L4)도 점검한다." → "그 밖에 조건 누락 경로도 점검한다 — 원본의 L1(조회에 소유자 조건 누락)·L3(목록은 막았는데 집계·통계 경로가 안 막힘)·L4(조인한 반대편 테이블에 조건 없음)." | 정리 글은 L1 · L6 · L8 만 풀어 쓰고 L3 · L4 가 무엇인지 적지 않는다. 원본의 표("L3 집계·통계 경로 — 목록은 막았는데 합계 API가 안 막혔다" · "L4 조인의 반대편 — 계좌는 필터했는데 조인한 거래 테이블은 안 했다")에서 옮겨 한 번 풀었다. | 고침 |
| `2-summary.md`:259 | 낡음 | "Spring Framework 7.0.9 레퍼런스, Cache Abstraction "Default Key Generation"" → "…"Default Key Generation"(7.0.9 때 읽음 — 2026-12-23 현재 이 주소는 7.1.1의 쪽을 열고, 기본 키 규칙 세 줄은 그대로다)" | 판 마디가 없는 주소가 지금은 7.1.1 을 연다(쪽의 `version` 7.1.1). 규칙 세 줄은 글이 옮긴 것과 같다. 본문 94줄과 5번 정답의 "Spring Framework 7.0.9 레퍼런스"는 읽은 판을 적은 것이라 두었다. | 고침 |

그대로 둔 것: 59줄의 "참고"(원본의 "절반(L6·L8)"은 여덟 중 둘)는 원본이 지금도 그렇게 적혀 있어 맞는 말이다 — 원본 쪽을 고칠 일이라 아래 "다른 영역에 알릴 것"에 적었다. 2번 정답의 "스키마 분리는 … 중간"은 정리 글의 "행 단위가 풀, DB·인스턴스 분리가 사일로 쪽"에서 따라 나온다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 50-legacy-migration-strangler-fig

본 것: `2-summary.md` 281줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

대조한 출처: Fowler "Strangler Fig"("22 August 2024" · "we've seen this simple-sounding plan go down in flames most of the time. Replacing a serious IT system takes a long time, and the users can't wait for new features. Replacements seem easy to specify, but often it's hard to figure out the details of existing behavior. What's worse, much of that behavior is stuff that isn't really wanted, so building it is a waste." · 네 활동의 첫째 "Understand the outcomes you want to achieve" · "While this may appear to be a waste, the reduced risk and earlier value from the gradual approach outweigh its costs.") · 원 글("29 June 2004") · "BranchByAbstraction"("7 January 2014" · "Paul Hammant introduced the term "Branch by Abstraction" while arguing in favor of Trunk Based Development (he credits Stacy Curl with originally coming up with it)" · 순서 다섯과 "We may also choose to delete the abstraction layer once we no longer need it for migration.") · "DarkLaunching"("29 April 2020" · "to assess the additional load and performance impacts" · "Dark launching can also enable parallel running of a re-implemented feature.") · "Patterns of Legacy Displacement"(요인 셋 — "the organization; specifically it's leadership, structure and ways of working" · "a widening gap between what the business actually needed and what was actually signed off at the start of the programme" · "A third key factor in several of the failures was the desire for Feature Parity … it led to a plan for a large single "big bang" cut-over release.") · GitHub Scientist README("`experiment.run` will always return whatever the `use` block returns" · 뒤에서 하는 일 여섯 · "it *does not* protect you from timeouts" · "running the experiment on a low percentage" · "modify both the existing and new systems simultaneously anywhere writes happen, and verify the results at read time" · "data reconciliation scripts" · `compare` · `compare_errors` · `ignore`) · Azure "Strangler Fig pattern"(그림 넷의 설명 · "you typically remove the strangler fig façade. Alternatively, you can maintain the façade as an adapter for legacy clients" · "Make sure that the façade keeps up with the migration." · "Make sure that the façade doesn't become a single point of failure or a performance bottleneck." · "Without this adapter, cross-system dependencies can break components or force the new system to adopt legacy conventions." · 맞지 않는 경우 넷 · 데이터베이스 세 단계 · "You can roll back to the monolithic database during phase 2 and at the start of phase 3 … you must restore those objects and replay data changes … Treat the removal of legacy objects as a deliberate final step") · microservices.io 의 쪽(열림).

다시 계산한 것: 실험 A 의 입력 범위 전체(금액 1,000 ~ 99,999 × 할인 1 ~ 30% — 2,970,000 쌍)를 정수 셈으로 세어 보았다. 금액 × 할인율이 정확히 x.5 인 쌍은 2.63%, 그 가운데 x 가 짝수인 쌍은 1.32% 다 — 무작위 10만 건의 ".5 입력 2,629건 · 짝수 1,279건 · 불일치 1,289건(1.29%)"과 맞는 크기다. 같은 범위에서 `double` 나눗셈 뒤 올림(`Math.round` 의 셈)이 정수 셈의 반올림과 어긋나는 쌍은 0 이라, v2(HALF_UP)의 불일치 0 도 범위 전체에서 성립한다. 샘플 셋(14446.5 · 9768.5 · 15304.5)은 모두 정수부가 짝수다. 해시 버킷의 "9.98% · 9980/9980"은 서로 맞는다. 실험 자체(JDK 21 · 고객 ID 의 꼴은 글에 없다)는 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:48 | 질문정답 | "Azure 문서의 주의: 퍼사드가 단일 장애 지점이나 성능 병목이 되지 않게 한다. 요청을 가로챌 수 없거나, 시스템이 작아 통째로 바꾸는 편이 쉬우면 이 패턴이 맞지 않는다." → "… 되지 않게 한다. 퍼사드가 이전의 진행을 따라가게 유지한다. 요청을 가로챌 수 없거나, 시스템이 작아 통째로 바꾸는 편이 쉽거나, 원 시스템을 빨리 완전히 없애야 하면 이 패턴이 맞지 않는다." | 2번 질문이 "퍼사드에 대해 Azure 문서가 주의하라는 것 두 가지"를 묻고 정답의 둘째("퍼사드가 이전 진행을 따라가게 유지한다")와 "원 시스템을 빨리 없애야 할 때"가 정리 글에 없었다. 원문: "Make sure that the façade keeps up with the migration." · "You need to fully decommission the original solution quickly." | 고침 |
| `1-question.md`:6 | 구조 | 2번 질문의 "주의하라는 것 두 가지"를 "퍼사드에 대해 주의하라는 것은"으로 바꾸는 안. Azure 문서의 "Problems and considerations"에는 퍼사드에 관한 두 줄 말고도 공유 자원 · 교차 의존 · 고칠 수 없는 구 컴포넌트에 관한 줄이 더 있어, "두 가지"는 퍼사드에 관한 두 줄을 가리킨다는 것을 알아야 답이 하나로 정해진다. | 정리 글을 맞춘 뒤에는 정리 글만으로 풀 수 있어 질문의 글은 고치지 않았다(불변식 2). | 제안 |

그대로 둔 것: Azure 의 "맞지 않는 경우"에는 넷째(구 시스템의 소스를 고칠 수 없고 다른 연결 자리도 없을 때)가 더 있으나, 정리 글과 정답은 모두를 든다고 하지 않는다. 1번 정답의 "다른 요인"(조직 · 요구의 격차)은 원문의 첫째 · 둘째 요인과 같고 답을 바꾸지 않는다. 3번 정답의 Stacy Curl 은 Fowler 의 글 그대로다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 10 의 합

- 본 줄: 1,934줄(다섯 주제 · 세 파일씩).
- 고침 8: 사실 0 · 질문정답 2 · 낡음 3 · 이해 3 · 문장 0. 구조 제안 1 · 확인하지 못함 0.
- 질문의 글을 고친 곳: 없음. 정답 글을 고친 곳은 49 의 6번 · 9번 둘이다.
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 9/9(46 · 47) · 10/10(48 · 49 · 50)으로 앞뒤 같음 · 파일 목록 같음(바뀐 파일은 다섯 주제의 `2-summary.md` 와 49 의 `3-answer.md` 뿐이고 더하거나 지운 파일 없음) · `1-question.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · 생성 문서 일치.
- sync 테스트의 덧말: 35 OK 이나, 되풀이해 돌리면 열 번에 한 번쯤 `test_실제_요청_연결이_안_되면_열_번_뒤_실패한다` 하나가 떨어진다. 이 테스트는 "아무도 듣지 않는 포트"를 잡았다 놓고 거기로 요청을 보내는데, 같은 PC 에서 다른 작업이 나란히 돌 때 그 포트를 다른 프로세스가 다시 잡으면 기대한 기다림(60초 × 9)과 달라진다. 이 테스트는 학습 글을 읽지 않고, 스크립트와 테스트는 고치지 않았다.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다른 영역에 알릴 것 (묶음 10)

- `cs/systems/multi-tenancy/2-summary.md` 의 「새는 경로 여덟」에 "저장소만 보면 절반(L6·L8)은 안 보인다"가 있다 — 여덟 중 둘이라 "절반"이 아니다(`software-design/49` 의 59줄이 이것을 참고로 적어 둔다).
- 판 마디가 없는 Spring Boot 문서 주소(`docs.spring.io/spring-boot/reference/…`)는 지금 4.2.0 을, Spring Framework 문서 주소(`docs.spring.io/spring-framework/reference/…`)는 7.1.1 을 연다. "현재판" · 판 번호와 함께 이 주소를 단 다른 영역의 글이 있으면 볼 일이다.
- 『Software Architecture in Practice』 4판(2021)은 품질 속성 시나리오를 3장 3.3절에 둔다(2판은 4장). 이 책을 단 다른 글(`reliability/48` · `software-design/02` · `37`)이 판과 장을 밝혀 두었는지 볼 일이다.
- `scripts/sync/tests` 의 연결 실패 테스트는 놓은 포트를 다른 프로세스가 다시 잡으면 떨어진다(나란히 도는 작업이 많을 때).

### 다음 묶음이 알아야 할 것 (묶음 10 뒤)

- 질문이 "두 가지" · "어떤 실패를 막나"처럼 수나 까닭을 물으면, 정답의 항목마다 정리 글에 그 말이 있는지 하나씩 짚는다(47 · 50 — 이름만 있고 까닭이 없거나, 둘 중 하나만 있었다).
- 정답이 원본 주제의 번호(L3 · L4 같은 것)로만 가리키면 정리 글에 그 번호의 풀이가 있는지 본다(49).
- "A 를 사고 B 를 낸다" 꼴의 맞교환 문장은 어느 쪽이 값인지 거꾸로 읽히지 않는지 본다(49). 판 마디가 없는 docs.spring.io 주소는 쪽의 `<meta name="version">` 으로 지금 여는 판을 알 수 있다.

## 묶음 11 (2026-12-23) — 51 ~ 56

기준: `origin/main` a6b11ef7 · 시작할 때의 HEAD f406735c · 검사 `check_notes.py --all` 시작 873 PASS / 0 FAIL → 끝 873 PASS / 0 FAIL · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치. 이 묶음은 영역의 마지막 여섯 주제다.

### 51-legacy-change-techniques

본 것: `2-summary.md` 327줄 · `1-question.md` 19줄 · `3-answer.md` 92줄.

대조한 출처: 『Working Effectively with Legacy Code』 출판사 공개 샘플(목차 — 2장 "Working with Feedback" 안의 "The Legacy Code Change Algorithm … 18" · 3장 "Sensing and Separation" · 6장의 Sprout Method 59 · Sprout Class 63 · Wrap Method 67 · Wrap Class 71 · 11장 "Reasoning About Effects" · "Effect Propagation" · 12장 "Interception Points" · "Judging Design with Pinch Points" · 23장 "Lean on the Compiler … 315" · 25장의 기법 이름을 세어 24개 / 머리말 "To me, legacy code is simply code without tests." · "The refactorings in Dependency-Breaking Techniques are special in that they are meant to be done without tests, in the service of putting tests in place." / 4장 "A seam is a place where you can alter behavior in your program without editing in that place." · "Every seam has an enabling point, a place where you can make the decision to use one behavior or another." · "Let's look at a Java example: cell.Recalculate();" · `buildMartSheet()` 예와 "Is the call to Recalculate an object seam? No. There is no enabling point." · "the enabling point is the argument list of buildMartSheet" · "If you use link seams, make sure that the difference between test and production environments is obvious." · "If we can replace behavior at seams, we can selectively exclude dependencies in our tests. We can also run other code where those dependencies were if we want to sense conditions in the code") · Agile in a Flash 의 글(다섯 단계 — identify change points · find test points · break dependencies · write tests · make changes and refactor) · Mark Needham 의 글(sprout method / class · wrap method / class 의 한 줄 풀이, "Typically the decorator pattern") · Danilo Sato "ParallelChange"("13 May 2014" · "also known as expand and contract" · 세 단계의 풀이 · "in the case of external clients, this will be the longest phase" · "The migrate phase can be short, but it is an alternative to leaning on the compiler to find all the usages that need to be fixed." · "A variant implementation … is to implement the old method in terms of the new API" · "If the contract phase is not executed you might end up in a worse state than you started" · "Adding deprecation notes, documentation or TODO notes").

다시 계산한 것: 실험 C 의 수끼리(A1 + A2 = 41파일 · B 의 1 + 10 × 4 + 1 = 42 번의 파일 변경 가운데 `Billing.java` 가 두 번 · 이른 contract 의 20건 = 남은 두 묶음 × 10)와 관찰 · 6번 정답의 "점검한 지점(B1 · B2-1 · B2-3 · B3)"이 출력의 줄임 표기와 맞다. 실험(JDK 21 · git)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:24 | 이해 | "50(Strangler Fig)이 시스템을 통째로 옮기는 법이라면, 이 노트는 그 안의 코드 한 줄을 바꾸는 법이다." → "50(Strangler Fig)이 시스템 하나를 기능 단위로 조금씩 옮기는 법이라면, …" | 50번 정리 글은 Strangler Fig 를 "통째로 다시 짓는 대신, 방 하나씩 고치며"(쉬운 예) · "기능을 하나씩 옮기고 … 점진 이전"(핵심 문장)으로 풀고, "통째로 바꾸는" 쪽을 이 패턴이 맞지 않는 경우로 든다. "통째로 옮기는 법"은 그 반대(한 번에 갈아 끼우기)로 읽힌다. 크기의 대비(시스템 하나 ↔ 코드 한 줄)는 남겼다. | 고침 |

그대로 둔 것: 3번 질문의 `buildMartSheet()` 라는 메서드 이름은 정리 글에 없지만(정리 글은 "메서드 안에서 `new FormulaCell(...)`"), 묻는 것은 정리 글의 두 줄로 풀린다. 9번 정답의 "404"와 2번 정답의 "깊은 private 메서드"는 정리 글보다 자세할 뿐 답을 바꾸지 않는다. 「동작·원리」 100줄의 3장 풀이는 글이 스스로 `[?]` 로 밝혀 두었다(3장 본문은 샘플에 없다).

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 52-complexity-metrics

본 것: `2-summary.md` 285줄 · `1-question.md` 18줄 · `3-answer.md` 90줄.

대조한 출처: McCabe "A Complexity Measure"(1976 — "v(G) = e − n + p" · 프로그램에는 "v = e − n + 2p" · 성질 여섯("v(G) ≥ 1" · "the maximum number of linearly independent paths in G; it is the size of a basis set" · "Inserting or deleting functional statements to G does not affect v(G)" · "Inserting a new edge in G increases v(G) by unity" · "depends only on the decision structure of G") · "a 50 line program consisting of 25 consecutive "IF THEN" constructs. Such a program could have as many as 33.5 million distinct control paths" · "10 which seems like a reasonable, but not magical, upper limit" · "The only situation in which this limit has seemed unreasonable is when a large number of independent cases followed a selection function (a large case statement)" · "compound predicates such as IF "c1 AND c2" THEN are treated as contributing two to complexity … more convenient to count conditions instead of predicates" · "v is only the minimal number of independent paths that should be tested. There are often additional paths to test.") · SonarSource 백서(지금도 "29 August 2023, Version 1.7" — 세 규칙의 원문 · "it accurately calculates the minimum number of test cases required to fully cover a method" · "each method has a minimum Cyclomatic Complexity score of one …" · "A switch and all its cases combined incurs a single structural increment." · 논리 연산자 열 · 람다 · 중첩 메서드는 중첩 단계만 올림) · PMD 저장소의 `pmd_releases/7.28.0` 규칙 소스(`CyclomaticComplexityRule` — `defaultValue(80)` · `defaultValue(10)` · `classWmc >=` · `cyclo >=` / `CognitiveComplexityRule` — `defaultValue(15)` · `cognitive >= reportLevel` / `NPathComplexityRule` — `defaultValue(200)` · `npath >= reportLevel` / `AvoidDeeplyNestedIfStmtsRule` — `defaultValue(3)`) · 같은 파일의 `pmd_releases/7.30.0`(가장 새 릴리스 2026-11-27 — 이 네 규칙과 `NcssCountRule` 의 기본값과 비교식이 그대로다) · PMD 규칙 문서("The NPath complexity of a method is the number of acyclic execution paths through that method … That metric grows exponentially, as it multiplies the complexity of statements in the same block." · "A threshold of 200 is generally considered the point …") · sonar-java master 의 `CognitiveComplexityMethodCheck`(`@Rule(key = "S3776")` · `DEFAULT_MAX = 15` · `if (total > max)`) · `MethodComplexityCheck`(`S1541` · `DEFAULT_MAX = 10` · `if (size > max)`).

다시 계산한 것: `fee` 의 N 7 · E 8 → V 3 · NPath 4 · 인지 4(`if` 둘 + `else` 둘) · 실험 b 의 11(1 + 2 + 3 + 4 + `else` 1) · 4 · 실험 c 의 14(`if` 8 + `&&` 5 + 1) · 쪼갠 쪽 순환 3 + 4 + 7 + 5 = 19 · 인지 2 + 3 + 6 + 4 = 15 · 백서 예의 합 9(1 + 2 + 3 + 1 + 2) · 2^25 = 33,554,432("3,350만"). 실험(PMD · JDK 21)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:279 | 낡음 | "… · 문서 <https://docs.pmd-code.org/latest/pmd_rules_java_design.html>" → 끝에 "(2026-12-23 현재 이 주소는 7.30.0의 쪽을 연다 — 위 다섯 규칙의 기본값은 7.30.0 소스에서도 그대로고, 앞의 네 규칙은 여전히 `>=`로 비교한다)"를 더함 | 같은 줄이 "PMD 7.28.0"의 설명이라고 적는데 `latest` 주소는 지금 7.30.0 의 쪽을 연다(쪽 안의 판 표기 "7.30.0" · 릴리스 2026-11-27). 다섯 규칙(`NcssCountRule` 의 60 · 1500 포함)의 `defaultValue` 는 7.30.0 소스에서도 같다. `>=` 로 비교하는 것은 앞의 네 규칙이고, `AvoidDeeplyNestedIfStmtsRule` 은 두 판 모두 `depth + 1 == depthLimit` 로 한 번만 보고한다(처음에는 "네 규칙의 기본값과 `>=` 비교"라고 적었던 것을 소스와 다시 대조해 바로잡았다). 두 판 사이에 바뀐 것은 방문자 메서드의 반환 꼴뿐이다. 본문의 "PMD 7.28.0"은 실험에 쓴 판이라 두었다. | 고침 |

그대로 둔 것: sonar-java 의 "2026-10-02 조회"는 날짜를 밝힌 기록이고 master 의 값도 지금 같다. 「동작·원리」 2절의 백서 문장 풀이("완전히"는 기저 경로 기준)는 글이 "해석"이라고 밝혀 두었다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 53-code-forensics-hotspots

본 것: `2-summary.md` 268줄 · `1-question.md` 19줄 · `3-answer.md` 77줄.

대조한 출처: code-maat README(git2 로그 꼴 `--pretty=format:'--%h--%ad--%aN' --no-renames` · 제외 경로 `-- . ":(exclude)vendor/*"` · 옵션 표의 기본값 `--min-revs 5` · `--min-shared-revs 5` · `--min-coupling 30` · `--max-changeset-size 30` "Maximum number of modules in a change set if it shall be included in a coupling analysis" · 분석 이름 `main-dev` · `main-dev-by-revs` · `authors` · `revisions` · `summary` · "the coupling analysis also supports `--verbose-results`") · 소스 `logical_coupling.clj`("revisions divided by the average number of revisions" — `(m/as-percentage (/ shared-revs average-revs))` · `:average-revs (math/ceil average-revs)`) · 릴리스 목록(가장 새 것이 v1.0.4 2023-02-20) · 출판사 쪽의 『Your Code as a Crime Scene, Second Edition』("Pages: 336" · "Published: February 2024" · 목차 "Be Aware That Hotspots Reflect Probabilities" · "Calculate Complexity Trends from Your Code's Shape" · "Understand Change Coupling Algorithms" · "Measure the Truck Factor in Unhealthy Code" · "Build a Knowledge Map of Your System") · 『Software Design X-Rays』("Published: March 2018" · 목차의 둘째 장 "Identify Code with High Interest Rates" 와 그 아래 "Prioritize Technical Debt with Hotspots" · 셋째 장 "Coupling in Time").

다시 계산한 것: 핫스팟 점수 여섯(40/60 × 2141/7000 = 0.20 · 60/60 × 811/7000 = 0.12 · 3/60 × 7000/7000 = 0.05 · 55/60 × 236/7000 = 0.03 · 10/60 × 410/7000 = 0.01 · 30/60 × 81/7000 = 0.01) · degree 55 ÷ 57.5 = 95.7 → 95 · 평균 57.5 의 올림 58 · 지지도 55/203 = 0.271 · 신뢰도 55/60 = 0.92 · 55/55 = 1.00 · `main-dev` 의 비율 넷(202/213 = 0.95 · 602/643 = 0.94 · 302/363 = 0.83 · 122/178 = 0.69) · `main-dev-by-revs` 의 비율 넷(10/12 = 0.83 · 30/42 = 0.71 · 19/62 = 0.31 · 17/57 = 0.3) · 40 × 39 ÷ 2 = 780 · `git shortlog` 의 10 + 1 + 1 = 12 가 `authors` 의 `3,12` 와 맞다. 실험(합성 저장소 · JDK 21 · code-maat jar)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:41 | 문장 | "- Tornhill 2판 목차 절 「Be Aware That Hotspots Reflect Probabilities」, 『X-Rays』 목차 「…」·「…」. 핫스팟은 **확률적 우선순위**다. 결함이 거기 있다는 증명이 아니다." → "- 핫스팟은 **확률적 우선순위**다. 결함이 거기 있다는 증명이 아니다. 근거로 본 것은 목차의 제목이다 — Tornhill 2판 목차의 「…」, 『X-Rays』 목차의 「…」·「…」." | 첫 문장이 서술어 없이 목차의 제목만 늘어놓고 끝나, 무엇을 말하려는 줄인지가 둘째 문장에서야 나온다. 말하려는 것을 앞에 두고 목차의 제목을 근거로 뒤에 붙였다("Identify Code with High Interest Rates"는 절이 아니라 장의 제목이라 "절 제목"이라 하지 않는다). 제목 셋과 "목차로만 보았다"는 한정은 그대로다. | 고침 |
| `2-summary.md`:92 · 121 | 이해 | 코드 주석은 "'아는 사람 0명' 파일이 절반을 넘을 때의 인원", 출력 줄은 "파일 절반 이상이 '아는 사람 0명'이 될 때까지"다 — "넘을 때"와 "이상"이 다르다. | 분석 코드(`Forensics.java`)가 저장소에 없어 어느 쪽이 맞는지 알 수 없다. 파일 40개에서 정확히 20개가 되는 경우에만 결과가 갈린다. 출력 줄은 실험 기록이라 손대지 않았다. | 확인하지 못함 |

그대로 둔 것: 「적용」 1절의 명령 예 `--after=2025-10-01` 은 쓴 때(2026-10)의 "최근 12개월"을 든 예다. 『X-Rays』의 "저자 인터뷰로 확인"은 어느 인터뷰인지 글에 없어 대조하지 않았고, 그 줄이 옮긴 것은 절 제목뿐이다.

문장 다듬기: 1줄 · 대표 하나(위 표의 41줄).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 54-designing-for-deletion

본 것: `2-summary.md` 328줄 · `1-question.md` 19줄 · `3-answer.md` 111줄.

대조한 출처: tef "Write code that is easy to delete, not easy to extend."("2016-02-13" · EWD 1036 인용 "we should not regard them as "lines produced" but as "lines spent"" · "If we see 'lines of code' as 'lines spent', then when we delete lines of code, we are lowering the cost of maintenance." · "repeat yourself to avoid creating dependencies, but don't repeat yourself to manage them" · "The more consumers of an API you have, the more code you must rewrite to introduce changes." · "The programmers using your function will not rely on what you document, but what they observe. It's simpler to delete the code inside a function than it is to delete a function." · Parnas 인용 · "it is more important that 'each hard problem is only handled by one module'" · "Loose coupling is about being able to change your mind without changing too much code." · "Code that is loosely coupled isn't necessarily easy-to-delete, but it is much easier to replace, and much easier to change too." · "A single util file will always grow until it is too big and yet too hard to split apart." · "Writing extensible code is hoping that in three months time, you got everything right. Writing code you can delete is working on the opposite assumption.") · Hodgson "Feature Toggles"("09 October 2017" · 절 이름 "De-coupling decision points from decision logic" · "Inversion of Decision" · "Managing the carrying cost of Feature Toggles" · Toggle Point · Toggle Router · "adding a toggle removal task onto the team's backlog whenever a Release Toggle is first introduced" · "expiration dates" · ""time bombs" which will fail a test (or even refuse to start an application!)" · "placing a limit on the number of feature flags") · JEP 277("Release 9" · `forRemoval()` — "earmarked for removal in a future release" · `since()` · "removal warnings" · `@SuppressWarnings("deprecation")` 로 막아 둔 자리에도 removal 경고가 나오게 한 까닭) · JDK 21 의 `jdeps` 문서("-filter:package Filters dependences within the same package. This is the default." · "-filter:none") · 이 저장소의 `cs/reliability/24-feature-flag-lifecycle/2-summary.md`(Knight Capital — 플래그 재사용 · 여덟 대 중 한 대).

다시 계산한 것: 실험 F2 의 제거 커밋(scattered — 다섯 파일이 각각 +1 −5 · `Flags.java` +1 −1 → "6 insertions(+), 26 deletions(-)" / central — +1 −3 과 −1 → "1 insertion(+), 4 deletions(-)") · 실험 F1 의 정적 후보 셋에서 적재된 하나를 빼면 둘. 실험(JDK 21)은 다시 돌리지 못했다 — `jdeps` 와 `javac` 의 출력 줄은 문서 · JEP 과 대조했다.

본 것 · 문제 없음. 고친 곳이 없다.

그대로 둔 것: 정리 글이 `jdeps --help` 의 말로 옮긴 "Filter dependences …"는 온라인 문서의 "Filters dependences …"와 한 글자 다르다 — 글이 근거로 든 것은 도구의 도움말 출력이고 이 PC 에는 JDK 21 이 없어 그 출력을 보지 못했다(뜻은 같다). tef 의 "It's simpler to delete …"를 "쉽다"로 옮긴 것은 뜻이 같다. 10번 정답의 "기동을 거부하는"은 Hodgson 의 괄호 안 말이고 정리 글의 "시한폭탄"을 더 풀었을 뿐이다. 실험 F3 의 주석 "2026-12 제거 예정"은 예시 코드의 글이다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 55-design-symptom-index

본 것: `2-summary.md` 488줄 · `1-question.md` 19줄 · `3-answer.md` 95줄.

대조한 것: 이 주제는 다른 주제의 「장애 시나리오와 대처」를 `NN-k` 로 가리키는 색인이다. 정리 글과 정답의 `NN-k` 를 모두 뽑아(링크 꼴과 글자 꼴 — 정리 글 약 200줄에 걸쳐 있다) 가리키는 주제에 그 번호의 시나리오가 있는지와 링크의 폴더 이름이 번호와 맞는지를 기계로 보았다 — 없는 번호 0 · 어긋난 폴더 0. 그다음 줄마다 색인의 증상 · 원인 칸과 가리킨 시나리오의 제목을 나란히 놓고 읽었다(의심한 넷 — `49-1` 의 캐시 키 · `02-2` 의 내부 컬렉션 · `45-1` 의 `NoSuchFieldError` · `10-1` 의 사본 — 은 그 시나리오의 본문까지 읽어 맞음을 확인했다). 색인이 옮긴 수와 메시지는 가리킨 주제의 정리 글에서 찾아 대조했다 — 32 의 "3/3" · 10 의 "8개 중 4개 … 타입 정보를 주면 5개" · 34 의 Express 5.2.1 "1505" · Koa 2.16.4 · 43 의 "103" · "1001" · Jackson 2.22.3 · Hibernate ORM 7.4.11 · 27 의 "6 files changed, 19 insertions" 대 "1 file changed, 10 insertions" · 44 의 4파일 · 12 의 "7 files changed, 20 insertions(+), 8 deletions(-)" · 29 의 `6 pass, 0 fail` · `label=?` · 45 의 서비스 3개 · 09 의 "31 insertions(+), 25 deletions(-)" · 21 의 "최대 2배" · 25 의 6.3.5절 · 실험 E · 36 의 `overriding is disabled` · `주입된 구현=Default` · 24 의 `NOT VALID` · 33 의 C3 · `cannot get proxied via CGLIB` · 39 의 `package comp.web does not exist` · 40 의 `cyclic dependence involving a` · 「관련 주제·근거」의 도구 판 열한 가지. 바깥 출처는 JEP 358("the variable name if a local variable table is available, otherwise "<parameter i>" or "<local i>"" · Release 14)과 커리큘럼 §12 머리말("크래시가 아니라 **변경 비용 폭증·조용한 결합**으로 보인다").

돌려 본 것: 「적용」 2절의 git 명령 가운데 변경 빈도 줄 · 공동 변경 awk · 작성자 분포 줄을 커밋 다섯 개짜리 임시 저장소(두 파일이 네 번 함께 바뀌게 만든 것)에서 돌려 `4 Order.java + OrderMapper.java` 꼴의 출력이 글과 같게 나왔다. JDK 21 실험(보존 정책 · helpful NPE · sealed `switch`)은 다시 돌리지 못했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:428 | 이해 | "바뀐 파일을 사본과 통과 계층으로 분류한다(§동작·원리 결정 트리)." → "… 분류한다(「쓰이는 자료구조·알고리즘」의 "파일 N개" 결정 트리 그림)." | "파일 N개" 결정 트리 그림은 「동작·원리」가 아니라 「쓰이는 자료구조·알고리즘」에 있다(271 ~ 278줄 — 같은 절의 266줄이 "아래 "파일 N개" 그림이 그렇다"고 가리킨다). 「동작·원리」에는 표만 있다. | 고침 |

그대로 둔 것: 7번 질문(`@Audited` 가 조용히 꺼짐)의 칸은 정리 글의 6절 줄("404, 오류·경고 없음")과 「실행 확인」의 관찰에서 따라 나온다. 8번 정답의 둘째 줄이 `25-4` 를 함께 드는 것은 정리 글의 옆 줄("테스트에 DB·mock 도배")의 leaf 다. 4번 정답의 대처("final 을 떼거나 … JDK 프록시")는 33번의 내용이고 질문이 묻는 것은 아니다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 56-design-incidents

본 것: `2-summary.md` 410줄 · `1-question.md` 19줄 · `3-answer.md` 90줄.

대조한 출처: Leveson–Turner 논문의 원 지면 스캔(24쪽 — "Between June 1985 and January 1987, six known accidents involved massive overdoses" · "Eleven Therac-25s were installed: five in the US and six in Canada" · "The machine was recalled in 1987 for extensive design changes, including hardware safeguards against software errors." · "there is no guarantee that the documentation itself is correct" · "AECL claims proprietary rights to its software design … we can build a rough picture of it" · "decided not to duplicate all the existing hardware safety mechanisms and interlocks" · "the software allows concurrent access to shared memory, that there is no real synchronization aside from data stored in shared variables, and that the "test" and "set" for such variables are not indivisible operations" · "The quality assurance manager was apparently unaware that some Therac-20 routines were also used in the Therac-25" · 여섯 사고의 날짜와 수(June 3, 1985 "one or two doses of radiation in the 15,000- to 20,000-rad range" · "Typical single therapeutic doses are in the 200-rad range" / July 26, 1985 "H-tilt" · "no dose" · "treatment pause" · "repeated this process four times after the original attempt" · "between 13,000 and 17,000 rads" · "at least five orders of magnitude" / March 21, 1986 "Malfunction 54" · "dose input 2" · "6 monitor units delivered, whereas the operator had requested 202" · "16,500 to 25,000 rads in less than 1 second over an area of about 1 cm" · April 7 복귀 / April 11 · May 1, 1986 · Fritz Hager · "(at the center of the field) to be 25,000 rads" / April 15 의 키캡 · 절연 테이프 서한 / May 2, 1986 FDA / January 17, 1987 "4 and 3 rads, plus a 79-rad" · "86 rads" · "4,000 to 5,000" · "8,000 to 10,000" · "The patient died in April" / February 10, 1987 "Notice of Adverse Findings" / "On July 21, 1987, AECL issued the fifth and final") · Tyler 결함(MEOS 의 상위 · 하위 바이트 · "takes about 8 seconds" · Ptime · "only indicates that the cursor has been down to the command line, not that it is still there. A potential race condition is set up." · 두 가지 수정) · Yakima 결함("Since the Class3 variable is 1 byte, it can only contain a maximum value of 255 decimal. Thus, on every 256th pass …" · "the Class3 variable is set to some fixed nonzero value each time through Set-Up Test instead of being incremented" · "would have prevented the Yakima accident") · "five to three" · Miller 의 1987-01-26 회의 기록과 "operator action within very narrow time-frame windows was necessary" · "The Therac-25 software "lied" to the operators" · "the reasons for design decisions should be recorded so that decisions are not inadvertently undone in future modifications" · 기여 요인 넷 · "Both conclusions are overly pessimistic. We must approach the problem of accidents in complex systems from a system-engineering point of view and consider all possible contributing factors.") · GAO-14-694 전문(66쪽 — "when key technical requirements were unknown, including the number and composition of states to be supported and, importantly, the number of potential enrollees" · "From September 2011 to February 2014, FFM obligations increased from $56 million to more than $209 million. Similarly, data hub obligations increased from $30 million to nearly $85 million." · "moving an assessment of FFM readiness from March to September 2013 … and did not receive required approvals. As a result, CMS launched Healthcare.gov without verification that it met performance requirements." · "only 65 percent of the FFM and 75 percent of the data hub would be ready by September 2013" · "In April 2013, CMS extended the requirements analysis and design phase." · "In April and November 2013, CMS provided written concerns" · "about $267,000" · "$91 million in January 2014 … over $175 million" as of June 2014 · "only one of the three key components … the plan management module was complete") · HHS OIG OEI-06-14-00350 전문("of the 60 Federal Marketplace contracts, 55 were awarded under previously established contracts" 13쪽 · "only four contractors submitted proposals for the FFM build, and only that of CGI Federal was deemed technically acceptable" · "January 2012 Technical Direction Letter (TDL) … cannot alter the contract cost" 17쪽 · 가족 신원 확인 19쪽 · 시스템 통합 책임자 22쪽 · "36 States, including 7 State-partnership marketplaces" 27쪽 · "did not request additional time or formally request that CMS delay the launch" 28쪽 · "250,000 concurrent users" · "within 2 hours of launch" · "five times the number of simultaneous users anticipated" · "only six consumers" 32쪽 · "a small, one-lane onramp to a major highway" · "did not know that all visitors to the website would have to enter through the EIDM system" · anonymous shopper 와 CMS 의 확인 · "The FFM was actually the bigger problem …" 33쪽 · "responsible for monitoring their own systems and unable to see other systems" 34쪽 · "42 percent in early November to over 90 percent" · "more than 35,000 concurrent users" · "waiting rooms" 39쪽 · "Most critical was the absence of clear leadership" · "5.4 million" · "You can't test what is not built." · "ruthless prioritization").

출처를 연 길: GAO 사이트는 자동 요청을 막아(403) `curl` 로는 열리지 않았다 — 가져오기 도구로 Highlights 쪽을 읽고, 같은 도구가 내려받아 둔 전문 PDF 를 글자로 풀어 대조했다. 논문의 재수록 HTML 주소는 본문을 열지 못했다(아래 표). 받아 둔 원문은 저장소에 싣지 않았다.

다시 계산한 것: 1,024 ÷ 256 = 4(모형의 "check skipped on 4 passes") · 처방 4 + 3 + 79 = 86 rad. 모형(JDK 21)은 다시 돌리지 못했다(이 PC 에는 컴파일러가 없다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:152 | 질문정답 | "Leveson–Turner의 결론은 "소프트웨어 버그 하나"가 아니다. 논문은 기여 요인으로 …" → 두 문장 사이에 "논문은 원인을 소프트웨어 오류로 돌리면 남는 결론이 "완벽한 소프트웨어를 만든다"와 "이런 시스템에 소프트웨어를 쓰지 않는다" 둘뿐이고 둘 다 지나치게 비관적이라고 적는다. 그래서 사고를 시스템 공학의 눈으로 보고 기여 요인을 모두 따지라고 한다."를 더함 | 5번 질문이 "왜 경계했나"를 묻고 정답이 이 까닭을 답하는데, 정리 글에는 기여 요인 넷만 있고 까닭이 없었다. 원문: "If we assign software error as the cause of the Therac-25 accidents, we are forced to conclude that the only way to prevent such accidents in the future is to build perfect software … or not to use software at all in these types of systems. Both conclusions are overly pessimistic. We must approach the problem of accidents in complex systems from a system-engineering point of view and consider all possible contributing factors." | 고침 |
| `2-summary.md`:406 | 낡음 | "… 저자 허락 재수록 HTML(같은 본문) <…/Therac_1.html>(1~5쪽)." → "(1~5쪽 — 2026-12-23 현재 이 주소는 학과 첫 화면으로 넘어가 본문이 열리지 않는다. 원 지면 스캔은 열린다)." | 그 주소는 지금 https 로 넘어간 뒤 `Therac_1` ~ `Therac_5` 가 모두 같은 학과 첫 화면을 돌려준다(쪽 제목 "Computer Science and Engineering | College of Engineering | Michigan State University"). 서버 인증서를 이 PC 가 확인하지 못해 인증서 확인을 끄고 열어 본 결과다. 원 지면 스캔(24쪽)은 열리고 이 묶음의 대조는 모두 그것으로 했다. | 고침 |
| `2-summary.md`:408 | 낡음 | "… <https://oig.hhs.gov/oei/reports/oei-06-14-00350.pdf> — 요약 …" → 주소 뒤에 "(2026-12-23 현재 이 주소는 PDF가 아니라 보고서 소개 쪽으로 넘어간다. 전문 PDF는 그 쪽에 걸린 <https://oig.hhs.gov/documents/evaluation/2981/OEI-06-14-00350-Complete%20Report.pdf>이고, 아래 쪽 번호는 이 PDF의 인쇄 쪽 번호와 맞다)"를 더함 | 옛 주소는 301 로 `/reports/all/2016/healthcaregov-case-study-of-cms-management-of-the-federal-marketplace/` 로 넘어간다. 그 쪽에 걸린 PDF 에서 글이 든 쪽 번호 열(13 · 17 · 19 · 22 · 27 · 28 · 32 · 33 · 34 · 39쪽)이 인쇄 쪽 번호와 맞는 것을 쪽마다 확인했다. | 고침 |

그대로 둔 것: GAO 의 주소는 사람이 여는 브라우저에서 열리는지 이 PC 에서 볼 수 없어 손대지 않았다(자동 요청에만 403). 7번 정답의 "시험 환경도 부족했다" · "제때 출시를 시험·문제 해결보다 우선했다"와 8번 정답의 "필요한 승인을 받지 않았다"는 OIG · GAO 원문에 있는 말이고 정리 글의 답("부품이 너무 늦게 도착")을 바꾸지 않는다. 해석 표의 leaf 대응(`13-1` 을 "부품 단위 초록" 줄에 든 것 등)은 글이 "해석"이라고 밝혀 둔 것이라 두었다. Tphase 의 값(1 · 3 · 2)은 본문의 "from 1 (Data Entry) to 3 (Set-Up Test)"까지만 글자로 확인했고 2(Set-Up Done)는 그림 안의 글이라 스캔에서 글자로 읽히지 않았다 — 본문은 Set-Up Test 다음이 Set-Up Done 임을 적는다.

문장 다듬기: 0줄.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 11 의 합

- 본 줄: 2,774줄(여섯 주제 · 세 파일씩).
- 고침 7: 사실 0 · 질문정답 1 · 낡음 3 · 이해 2 · 문장 1. 구조 제안 0 · 확인하지 못함 1.
- 질문의 글을 고친 곳: 없음. 정답 글을 고친 곳도 없다(바뀐 파일은 다섯 주제의 `2-summary.md` 뿐이고 54 는 고친 곳이 없다).
- 불변식 1: 주제마다 `git diff origin/main` 의 제목 줄 변경 0 · 질문 / 정답 수 10/10(51 · 53 · 54 · 55 · 56) · 9/9(52)로 앞뒤 같음 · 파일 목록 같음 · `1-question.md` 변경 없음.
- 검사: `check_notes.py --all` 873 PASS / 0 FAIL(시작과 같음) · 검사기 테스트 335 OK · sync 테스트 35 OK · 생성 문서 일치.
- 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 다른 영역에 알릴 것 (묶음 11)

- `oig.hhs.gov/oei/reports/….pdf` 꼴의 옛 주소는 보고서 소개 쪽으로 넘어간다(전문 PDF 는 `oig.hhs.gov/documents/…` 아래). OIG 보고서를 이 꼴로 단 다른 글이 있으면 볼 일이다.
- `gao.gov` 는 자동 요청을 403 으로 막는다 — GAO 보고서를 근거로 단 글을 대조할 때 `curl` 로는 열리지 않는다.
- `docs.pmd-code.org/latest/…` 는 지금 PMD 7.30.0 의 쪽을 연다. "7.28.0"과 이 주소를 함께 단 글이 다른 영역에 있으면 볼 일이다(이 저장소를 찾아본 바로는 `software-design/52` 뿐이다).
- Therac-25 논문의 재수록 HTML(`cse.msu.edu/~cse470/…/Therac_N.html`)은 본문이 열리지 않는다. 이 주소를 단 글은 이 저장소에 `software-design/56` 하나다.

### 다음 묶음이 알아야 할 것 (묶음 11 뒤)

- 이 영역의 주제는 56 까지다 — 남은 묶음이 없다.
- 색인 꼴의 주제(다른 주제의 시나리오를 번호로 가리키는 글)는 가리킴 번호를 모두 뽑아 "그 번호의 시나리오가 있는가 · 폴더 이름이 번호와 맞는가"를 기계로 먼저 보고, 그다음 증상 칸과 시나리오 제목을 나란히 읽는다(55 — 어긋난 번호는 없었고, 어긋난 것은 글 안의 절을 가리키는 말 하나였다).
- 정부 · 대학 사이트의 주소는 그 사이 옮겨 간 것이 많다 — 근거 줄의 주소는 열리는지와 여는 것이 그 문서인지를 함께 본다(56 — 둘이 옮겨 갔다).
