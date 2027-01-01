# playground/java — 학습 글 검증 기록

- 무엇을: `playground/java/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 봤다. 이 갈래의 주제에는 `4-study.md` 가 없다.
- 어떻게: 정답 글에 실린 정답 코드와 정리 글의 최소 예제를 저장소 밖 임시 자리에서 JDK 21.0.5(Temurin)로 컴파일해 돌려, 글의 예상 출력 · 수치 · "컴파일 에러" 서술과 맞춰 봤다. API 의 뜻과 판 번호는 1차 출처의 원문을 `curl` 로 받아 글자 그대로 대조했다(받은 날 2026-12-24).
- 고친 것: 명세의 "바로 고친다"에 드는 것만. 제목 · 질문 번호 · 질문의 글 · 파일 이름은 그대로다. 받아 둔 원문과 돌려 본 코드는 저장소에 싣지 않았다.

## 묶음 01 (2026-12-24) — advanced-patterns 02 · 04 · 09 · coding-patterns 14 · data-processing 02

대조한 출처(모두 2026-12-24 에 받음):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| Java SE 21 API `org.xml.sax.ContentHandler` <https://docs.oracle.com/en/java/javase/21/docs/api/java.xml/org/xml/sax/ContentHandler.html> | `ContentHandler.html` | "qName - the qualified name (with prefix), or the empty string if qualified names are not available" · "SAX parsers may return all contiguous character data in a single chunk, or they may split it into several chunks" · "Validating Parsers must use this method to report each chunk of whitespace in element content"(`ignorableWhitespace`) |
| Java SE 21 API `javax.xml.parsers.SAXParserFactory` <https://docs.oracle.com/en/java/javase/21/docs/api/java.xml/javax/xml/parsers/SAXParserFactory.html> | `SAXParserFactory.html` | `setNamespaceAware` 의 "By default the value of this is set to false" |
| JDK 21 `java` 명령 문서 <https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html> | `java-command.html` | `-Xss size` — "The default value depends on the platform. For example: Linux/x64: 1024 KB … Windows: The default value depends on virtual memory" |
| JEP 361 Switch Expressions <https://openjdk.org/jeps/361> · JEP 378 Text Blocks <https://openjdk.org/jeps/378> | `jep361.html` · `jep378.html` | Release 14 · Release 15 |
| Lombok `@Builder` 문서 <https://projectlombok.org/features/Builder> | `lombok-builder.html` | 문서에 단계(step · staged) 빌더를 만드는 기능의 말이 없음(없다는 것만 확인) |

돌려 본 것(JDK 21.0.5 · 기본 설정): 다섯 주제의 정답 코드 전부와 정리 글의 최소 예제 넷(`Range` · `half` 등 · `SumDemo` · `NameHandler`) · 퀴즈의 발췌 코드. 다섯 주제 모두 정답 코드의 출력이 원본 `// 출력:` 주석 · 글의 예상과 같았다(아래에 적은 빈 줄 · 빠진 줄 말고는).

### java-advanced-patterns/02-type-safe-builder

본 것: `2-summary.md` 274줄 · `1-question.md` 142줄 · `3-answer.md` 284줄.

돌려서 맞춰 본 것: 정답 코드의 출력(이메일1 · 이메일2 · 빈 줄 · 마지막 문장) · 퀴즈 3 의 두 줄(`body='first', html=false` / `body='first', html=true`) · `SubjectStep` 에 `build()` 가 없다는 컴파일 에러(`cannot find symbol … location: interface SubjectStep`) · `((Email.SubjectStep) Email.builder()).subject("y").build()` 가 컴파일 · 실행되고 `from='null', to='null'` 이 됨 · `from(null)` · `to("")` 가 그대로 들어감 · 정리 글의 `Range` 최소 예제가 컴파일됨.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:57–58 | 이해 | "`OptionalStep` 은 `subject()` 만 돌려준다. `subject()` 는 `SubjectStep` 에만, `SubjectStep` 은 `to()` 만, `ToStep` 은 `from()` 만 돌려준다." → "캐스팅을 쓰지 않으면(7번 참고) 바깥에서 `OptionalStep` 을 처음 얻는 길은 `subject()` 의 반환값뿐이다. `subject()` 는 `SubjectStep` 에만 있고, `SubjectStep` 을 돌려주는 것은 `to()` 뿐이며, `to()` 가 있는 `ToStep` 을 돌려주는 것은 `from()` 뿐이다." | 앞 문장은 주어와 목적어가 뒤바뀌어 "`OptionalStep` 이 `subject()` 를 돌려준다"로 읽힌다(코드는 반대 — `subject()` 가 `OptionalStep` 을 돌려준다). `body()` 등도 `OptionalStep` 을 돌려주므로 "처음 얻는 길"로 한정했다. 출처 대조에서 "캐스팅을 쓰지 않으면"을 더했다 — `((Email.OptionalStep) Email.builder()).build()` 는 `subject()` 없이도 컴파일 · 실행된다(돌려 확인 · 정답 7 과 맞춤) | 고침 |
| `2-summary.md`:217 | 이해 | "마지막 줄 주석에 `타입 안전: …` 이 바로 이어져 찍힌다고 적혀 있다" → "코드 끝의 `// 출력:` 주석에는 `이메일2: …` 줄 바로 다음 줄에 `타입 안전: …` 이 적혀 있다" | "마지막 줄 주석"이 어느 주석인지 글만으로 알 수 없었다. 정답 코드 끝의 `// 출력:` 주석 셋째 줄을 가리킨다. 돌려 보니 글의 추론대로 그 앞에 빈 줄이 하나 찍힌다 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 "JDK 21 로 돌려 확인함"으로 바꾸고 예상을 출력으로 바꾸는 안 | 이번에 돌린 결과가 예상과 모두 같았다. 글이 스스로 단 실행 기록이라 이 묶음에서는 그대로 뒀다 | 제안 |
| `2-summary.md`:195 · 228 | 사실 | "Lombok `@Builder` 는 스텝 빌더를 지원하지 않는다" | Lombok 문서에 그런 기능의 말이 없음까지만 확인했다. "지원하지 않는다"를 적은 원문은 찾지 못했다 — 글이 이미 "(확인 필요)"로 적고 있어 그대로 뒀다 | 확인하지 못함 |

문장 다듬기: 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### java-advanced-patterns/04-interpreter

본 것: `2-summary.md` 297줄 · `1-question.md` 196줄 · `3-answer.md` 359줄.

돌려서 맞춰 본 것: 정답 코드의 출력 일곱 줄(`sqrt(((x * x) + (y * y)))` · 5.0 · 13.0 · `(price * (1 - (discount / 100)))` · 40000.0원 · 27000.0원 — 부동소수 오차 없이 원본 주석과 같음) · 퀴즈 3(`RuntimeException: 정의되지 않은 변수: y`) · `NumberExpression` 의 표기(`1` · `2.5` · `1e10` 은 `1.0E10`) · `1.0/0` 은 `Infinity`, `0.0/0` 은 `NaN` · `Map.of` 에 `null` 값은 `NullPointerException`, `put` 은 `UnsupportedOperationException` · 모르는 연산자 `"%"` 는 `interpret` 때 예외. "더 들어가면"의 "(확인 필요)" 가운데 넷(0 나눗셈 · `(int)` 범위 · `Map.of` · 표기)은 이렇게 확인됐다 — 글의 표기는 그대로 뒀다. `switch` 식이 Java 14 라는 것은 JEP 361 로 확인.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안(퀴즈 2 의 "40000 근처" · "으로 예상"도 `40000.0` 으로) | 돌린 결과가 예상과 같았다. 글의 실행 기록이라 그대로 뒀다 | 제안 |

문장 다듬기: 1줄 — `2-summary.md`:228 "읽기 싫어 괄호를 줄이려면 연산자 우선순위 비교 로직을 따로 넣어야 한다." → "읽기 번거로운 괄호를 줄이려면 연산자 우선순위를 비교하는 코드를 따로 넣어야 한다."(정답 5 의 말에 맞춤).

그 밖에는 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### java-advanced-patterns/09-functional-java

본 것: `2-summary.md` 296줄 · `1-question.md` 263줄 · `3-answer.md` 450줄.

돌려서 맞춰 본 것: 정답 코드의 출력 전부(원본 주석과 같음 — `Failure(For input string: "not_a_number")` · `Success(Infinity)` · 에러 다섯의 차례 · `Valid(signup)`) · 정리 글의 문법 예제(`Right(2)` · `Left(홀수: 3)` · `Success(8)` · `Invalid([b 틀림])`) · `map` 으로 이으면 `Right(Right(성인))` · `Either.map` 안의 예외는 그대로 던져짐 · `Try.map` · `Try.flatMap` 안의 예외는 `Failure` · `Validation.invalid(new ArrayList<>())` 는 `isValid() == true` 이고 `Valid(null)` · `Try.failure(null)` 은 성공으로 판정 · 메시지 없는 예외는 `Failure(null)` · 검사 예외를 던지는 람다는 `unreported exception IOException` 으로 컴파일 에러.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:181 | 사실 | "감싸지 않으면 `of` 에 들어가기 전에 이미 예외가 난다" → "`of` 는 `Supplier` 만 받으므로 `Try.of(Integer.parseInt("7"))` 처럼 값을 내는 식을 그대로 넘기면 컴파일되지 않고, 식을 `of` 밖에서 먼저 계산해 두면 `of` 에 들어가기 전에 이미 예외가 난다" | 이 구현의 `Try.of(Supplier<T>)` 에 `Try.of(Integer.parseInt("x"))` 를 넘기면 `method of in class Try<T> cannot be applied to given types … required: Supplier<T>` 로 컴파일이 실패한다(돌려 확인). 앞 문장은 실행 중 예외가 나는 것처럼 읽혔다. 출처 대조에서 "값을 내는 식"으로 좁혔다 — 식의 타입이 `Supplier` 이면 `Try.of(식)` 도 컴파일되고 `of` 에 들어가기 전에 예외가 난다(돌려 확인) | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 돌린 결과가 예상과 같았다. 글의 실행 기록이라 그대로 뒀다 | 제안 |

문장 다듬기: 없음.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### java-coding-patterns/14-recursion-patterns

본 것: `2-summary.md` 375줄 · `1-question.md` 190줄 · `3-answer.md` 325줄.

돌려서 맞춰 본 것: 정답 코드의 출력(값은 원본 주석과 같음 · 절 사이 빈 줄과 끝의 여섯 줄이 더 찍힘) · `removeParentheses("a(b(c)d)e")` 는 `ae`, `")ab"` 는 빈 문자열 · `maxSubarrayDC({-3,-1,-2})` 는 −1 · `20!` = 2432902008176640000, `21!` 은 음수로 넘침 · 절반을 두 번 부르는 `power` 의 호출 수(지수 1024 에 3071 · 1000 에 2023 · 2^20 에 3145727 — 지수에 비례) · 같은 `HashMap` 을 재귀 안에서 `computeIfAbsent` 로 고치면 `ConcurrentModificationException`(JDK 21). 스택 깊이는 이 기계(Linux x64 · 기본 스택 1024 KB)에서 `factorial` 꼴이 약 13,000(JIT) · 약 8,400(`-Xint`)에서 넘쳤다 — 글의 "약 5000~10000 · 환경에 따라 다르다"와 어긋나지 않는다(한 기계의 값이라 글에는 옮기지 않았다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:309–310 | 사실 | "마지막에 「재귀 설계 원칙」 다섯 줄도 찍는다. 원본 끝의 출력 주석에는 그 빈 줄과 다섯 줄이 빠져 있다" → "마지막에 `=== 재귀 설계 원칙 ===` 제목 줄과 원칙 다섯 줄도 찍는다. … 그 빈 줄들과 이 여섯 줄이 빠져 있다" | 정답 코드의 `main` 은 제목 줄 하나와 원칙 다섯 줄을 찍고(돌려 확인), 원본의 출력 주석은 `이동 횟수: 7` 에서 끝난다 — 빠진 줄은 여섯이다 | 고침 |
| `2-summary.md`:300 | 이해 | "6번 절의 제목이 「재귀 -> 반복 변환」이다" → "원본 코드에서 `hanoi` 위에 붙은 6번 주석의 제목이 「재귀 -> 반복 변환」이다" | "6번 절"이 정리 글의 절(6)로 읽히는데, 정리 글의 (6) 제목은 그 말이 아니다. 가리키는 것은 정답 코드의 `// 6. 재귀 -> 반복 변환 (하노이 탑)` 주석이다 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 돌린 결과가 예상과 같았다. 글의 실행 기록이라 그대로 뒀다 | 제안 |

문장 다듬기: 없음.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### java-data-processing/02-xml-sax

본 것: `2-summary.md` 354줄(고친 뒤 355) · `1-question.md` 233줄 · `3-answer.md` 595줄(고친 뒤 596).

돌려서 맞춰 본 것: 정답 코드의 출력(원본 주석과 같음 · 주석에 없는 통계는 요소 21 · 속성 12 · 텍스트 89자) · 퀴즈 1(스킵 둘 · 수집 둘 · `2`) · 퀴즈 2(요소 7 · 속성 3 · 텍스트 10자) · 기본 팩토리의 파서는 네임스페이스 처리가 꺼져 있고 `localName` 이 빈 문자열, `qName` 은 `p:r` 처럼 접두사까지 온다 · 정리 글의 `NameHandler` 가 컴파일되고 동작함 · `"36,000"` 은 `NumberFormatException` · `currentBook == null` 검사를 지운 핸들러로 예제 XML 을 읽으면 예외가 나지 않고, 책 바깥에 `<title>` 을 둔 XML 에서는 `NullPointerException`.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:338(용어 풀이) | 사실 | "**qName** — 정규화된 태그 이름. 예제에서는 `"book"` 같은 태그 이름 그대로." → "**qName** — 한정 이름(qualified name). 네임스페이스 접두사가 있으면 `p:book` 처럼 접두사까지 붙은 태그 이름이다(원본 주석은 「정규화된 태그 이름」이라 옮겼다). 예제에는 접두사가 없어 …" | `ContentHandler.startElement` 의 문서: "qName - the qualified name (with prefix), or the empty string if qualified names are not available". qualified 는 "정규화(normalized)"가 아니다. 돌려 보니 `<p:r xmlns:p=…>` 의 `qName` 은 `p:r` 이다. 정답 코드 안의 원본 주석은 옮긴 코드라 그대로 뒀다 | 고침 |
| `3-answer.md`:71–73 | 질문정답 | "그다음 `</bookstore>` 가 오면, 이 검사가 없을 때 `switch` 에는 걸리지 않더라도 … 위험이 있다 — 예컨대 책 바깥에 `<title>` 같은 요소가 있으면 … 예외가 난다." → 책 바깥에서 `switch` 가 다루는 이름의 종료 태그가 올 때 예외가 난다 · 이 예제의 XML 그대로라면 `</bookstore>` 는 어느 갈래에도 걸리지 않아 검사를 지워도 예외가 나지 않는다 · 제목은 "책 바깥에 `<title>` 같은 요소가 있는 XML 이라면"으로 좁혀 읽는다 | 검사를 지운 핸들러로 예제 XML 을 읽으면 끝까지 통과하고, 바깥에 `<title>` 을 둔 XML 에서만 `NullPointerException: Cannot assign field "title" because "this.currentBook" is null` 이 난다(돌려 확인). 정답의 제목("`</bookstore>` 에서 … 난다")과 본문이 어긋나 있었다 | 고침 |
| `2-summary.md`:261–263 | 질문정답 | "`</bookstore>` 같은 바깥 종료 태그에서 `currentBook` 을 건드리면 `NullPointerException` 이 난다." → "책 바깥의 종료 태그에서 … 난다. 이 예제의 `</bookstore>` 는 `switch` 의 어느 갈래에도 걸리지 않아 검사가 없어도 예외가 나지 않는다 — 터지는 것은 책 바깥에 `<title>` · `<author>` 처럼 `switch` 가 다루는 이름의 요소가 있을 때다. … XML 의 모양이 어떻든 이 일을 막는다." | 위와 같은 실행. 질문 5 를 정리 글만으로 풀 때 "`</bookstore>` 에서 난다"로 답하게 되던 것을 막는다 | 고침 |
| `3-answer.md`:68(정답 5 의 제목) | 구조 | 제목 "`</bookstore>` 에서 `NullPointerException` 이 난다" → "책 바깥에 `switch` 가 다루는 이름의 종료 태그가 오면 `NullPointerException` 이 난다" 로 바꾸는 안 | 예제 그대로는 `</bookstore>` 에서 예외가 나지 않는다(위 실행). 제목 줄은 이 작업에서 바꾸지 않으므로 본문에서 좁혀 읽게 했다 | 제안 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 돌린 결과가 예상과 같았다. 글의 실행 기록이라 그대로 뒀다 | 제안 |

"더 들어가면"의 "(확인 필요)" 가운데 출처로 확인된 것(글의 표기는 그대로 뒀다): 기본 팩토리의 네임스페이스 처리가 꺼져 있음(`SAXParserFactory.setNamespaceAware`) · 텍스트 블록은 Java 15(JEP 378) · 검증 파서는 요소 사이 공백을 `ignorableWhitespace()` 로 알림(`ContentHandler`).

문장 다듬기: 1줄 — `3-answer.md`:366 "위 정답 코드가 원본의 줄 · 주석을 고쳐 써서 원본의 줄 가운데 글에 없는 것이 있다. 원본 그대로 싣는다:" → "위 정답 코드는 원본의 줄 · 주석을 고쳐 쓴 것이라, 원본의 줄 가운데 이 글에 없는 것이 있다. 그래서 원본도 그대로 싣는다:".

갈래별 수: 사실 1 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.

### 묶음 01 의 합과 다음 묶음에 알릴 것

- 합: 본 줄 4,633 · 사실 3 · 질문정답 2 · 낡음 0 · 이해 3 · 문장 2 · 구조 제안 6 · 확인하지 못함 1.
- 이 갈래의 글은 원본 예제 하나를 풀어 쓴 꼴이라 틀림이 적다. 되풀이될 만한 결함의 꼴: ① 원본 주석의 낱말을 그대로 옮긴 용어 풀이(qualified 를 "정규화된") ② 정답의 제목이 본문보다 넓게 단정함(예제 그대로는 일어나지 않는 일) ③ "원본의 출력 주석에서 빠진 줄"의 수 ④ "6번 절" 처럼 원본 코드의 주석 번호를 정리 글의 절 번호처럼 가리킴 ⑤ 주어와 목적어가 뒤바뀐 "A 는 B 만 돌려준다".
- "원본 예제의 조각 … 원본 그대로 싣는다:" 문장은 이 갈래의 다른 주제 여럿에 같은 꼴로 있다(이번에는 맡은 주제의 한 곳만 다듬었다).
- JDK 21 이 있으면 정답 코드를 정답 글에서 뽑아 그대로 돌릴 수 있다 — 예상 출력 · "컴파일 에러" 서술 · 경계 질문의 답을 모두 실행으로 확인할 수 있었다.

## 묶음 02 (2026-12-24) — data-processing 03 · 05 · 06 · 07 · design-patterns 06

대조한 출처(모두 2026-12-24 에 받음 — 받은 원문은 저장소에 싣지 않았다):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| OpenCSV 5.9 의 소스 jar(Maven Central) <https://repo1.maven.org/maven2/com/opencsv/opencsv/5.9/opencsv-5.9-sources.jar> | `opencsv-5.9-sources.jar` | `CSVParserBuilder.withIgnoreLeadingWhiteSpace` 의 문서 "if true, white space in front of a quote in a field is ignored" · `ICSVParser.DEFAULT_IGNORE_LEADING_WHITESPACE = true` · `CsvToBeanBuilder.build()` 의 `if (csvReader != null) { bean.setCsvReader(csvReader); } else { CSVParser parser = buildParser(); …` · `AbstractMappingStrategy.createBean()` 의 `T rootBean = type.newInstance();` · `CsvDataTypeMismatchException extends CsvFieldAssignmentException`(이것이 `extends CsvException`) · `CsvToBean<T> implements Iterable<T>` · `FieldAccess` 의 setter 찾기 · `HeaderColumnNameMappingStrategy` 의 `toUpperCase()` |
| Jakarta XML Binding API 4.0.0 의 소스 jar <https://repo1.maven.org/maven2/jakarta/xml/bind/jakarta.xml.bind-api/4.0.0/jakarta.xml.bind-api-4.0.0-sources.jar> | `jakarta.xml.bind-api-4.0.0-sources.jar` | `XmlAccessType.PUBLIC_MEMBER` — "Every public getter/setter pair and every public field will be automatically bound to XML, unless annotated by XmlTransient" · `XmlType` — "a class must either have a public no-arg constructor or a static no-arg factory method" · `XmlValue` — "At most one field or property can be annotated with the …" |
| JEP 320 <https://openjdk.org/jeps/320> | `jep320.html` | Release 11 · 지운 모듈에 `java.xml.bind (JAXB)` |
| Apache POI `poi-ooxml` 5.2.5 · 5.3.0 · 5.5.1 의 소스 jar <https://repo1.maven.org/maven2/org/apache/poi/poi-ooxml/> | `poi-ooxml-<판>-sources.jar` | `SXSSFWorkbook.close()` — 5.2.5 에는 `dispose()` 호출이 없고, 5.3.0 · 5.5.1 에는 "// Dispose of any temporary files backing this workbook on disk" 아래 `dispose();` 가 있다 · `dispose()` 의 문서(5.3.0 ~) "@deprecated use close() to close the workbook instead which also disposes of the temporary files" · `StylesTable.MAXIMUM_STYLE_ID = SpreadsheetVersion.EXCEL2007.getMaxCellStyles()` |
| Apache POI 변경 기록 <https://poi.apache.org/changes.html> | `poi-changes.html` | "68183 SXSSF SXSSFWorkbook now removes temp files when closed - removing need for a separate dispose call" |

돌려 본 것(JDK 21.0.5 · 의존성은 글에 적힌 판 — `jakarta.xml.bind-api` 4.0.0 + `jaxb-runtime` 4.0.3 · `opencsv` 5.9 · `poi-ooxml` 5.2.5, POI 는 5.5.1 로도): 다섯 주제의 정답 코드 전부 · 정리 글의 최소 예제(`Note` · 템플릿 한 줄 · `ObjectAdapter` / `ClassAdapter`) · 퀴즈의 발췌 코드 · 경계 질문의 답. CSV 말고 네 주제는 정답 코드의 출력이 글의 예상과 같았다.

### java-data-processing/03-xml-jaxb

본 것: `2-summary.md` 333줄 · `1-question.md` 226줄 · `3-answer.md` 513줄.

돌려서 맞춰 본 것: 정답 코드의 출력(도서 수 2 · 두 줄의 `Book{…}` · 3권 · `<book>` 셋 · 새 서점의 XML — 자식 요소의 차례 `title → author → price → year` · 들여쓰기 네 칸 · `standalone="yes"` 까지 글의 예상과 같음) · `Note` 최소 예제 · 기본 생성자가 없으면 `IllegalAnnotationsException`("인수가 없는 기본 생성자가 없습니다") · `@XmlValue` 둘이면 같은 예외("클래스당 하나만 허용") · XML 에 없는 요소의 필드는 기본 생성자가 남긴 값 그대로 · API jar 만 두면 실행 때 `JAXBException: Implementation of Jakarta XML Binding-API has not been found` · XML 선언 앞에 공백이 있으면 `UnmarshalException`.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:110–111 · 247–249 · `3-answer.md`:73 | 사실 | "필드에 `@XmlElement` 를 붙이고 public getter 도 두면 같은 값이 두 번 매핑되는 문제가 생길 수 있다" → "… 같은 이름의 public getter/setter 쌍도 두면 같은 값이 두 번 매핑 대상으로 잡힌다" + 예제의 `Bookstore` 에서 `FIELD` 를 빼면 `JAXBContext.newInstance` 가 「같은 이름의 속성이 둘」 예외로 멈추고, getter 만 있는 `JaxbBook` 은 겹치지 않았다는 것 | `XmlAccessType.PUBLIC_MEMBER` 의 문서는 "getter/setter pair" 를 대상으로 든다. 돌려 보니(`jaxb-runtime` 4.0.3) 세 클래스에서 `@XmlAccessorType` 을 지우면 `Bookstore` 만 `IllegalAnnotationsException`("동일한 이름 "books" 을 사용하는 속성이 두 개")이고 `JaxbBook` · `BookPrice` 는 통과했다. getter 만 둔 `String` · `int` · `List` 필드도 통과(세 경우를 돌린 범위의 말이라 글에는 예제의 두 클래스로 한정해 적었다) | 고침 |
| `1-question.md`:55 (질문 5) | 질문정답 | "필드 어노테이션과 public getter 가 함께 있을 때" 를 "public getter/setter 쌍이 함께 있을 때" 로 바꾸는 안 | getter 만으로는 겹치지 않는다(위). 정답과 정리 글을 쌍으로 맞췄고, 질문은 답이 달라지지 않아 그대로 뒀다 | 제안 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 돌린 결과가 예상과 같았다. 글의 실행 기록이라 그대로 뒀다 | 제안 |

"(확인 필요)" · "(추론)" 가운데 확인된 것(글의 표기는 그대로 뒀다): XML 에 없는 요소의 필드는 기본값 그대로(실행) · 기본 생성자의 예외 경로는 "static no-arg factory method"(`XmlType`) · 선언 앞 공백은 거부됨(실행) · Java 11 에서 제거(JEP 320).

문장 다듬기: 1줄 — `3-answer.md`:87 "인터페이스는 있어 코드는 맞춰지지만" → "인터페이스는 있어 컴파일은 되지만".

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.

### java-data-processing/05-csv-opencsv

본 것: `2-summary.md` 325줄 · `1-question.md` 185줄 · `3-answer.md` 457줄.

돌려서 맞춰 본 것: **정답 코드를 그대로 돌리면 끝까지 돌지 않는다** — `=== CsvToBean: CSV -> 객체 ===` 머리 줄 다음 `parse()` 가 `RuntimeException` 을 던진다(원인 `CsvBeanIntrospectionException` ← `IllegalAccessException: … cannot access a member of class Employee with modifiers "public"`). `Employee` 를 `public class` 로 바꿔 따로 두면 끝까지 돌고, 그때의 출력은 글의 예상과 같다(퀴즈 1 · 2 · 3 의 줄 · 개발팀 `7167만원` · 부서 줄의 차례는 디자인팀 → 기획팀 → 개발팀으로 CSV 의 차례와 다름). 그 밖에: `CSVWriter` 는 기본으로 모든 값을 큰따옴표로 감쌈 · `writeNext(배열, false)` 는 필요한 값만 · 손으로 따옴표를 붙인 `"a"` 는 `"""a"""` · `StatefulBeanToCsv` 의 헤더는 `"부서","연봉","이름","입사년도","직급"`(이름순 · 영문 `column` 은 대문자로) · setter 가 없어도 필드에 값이 들어감 · 기본 생성자가 없으면 `CsvBeanIntrospectionException` · `for (Employee e : csvToBean)` 가능 · 열 차례를 바꾼 CSV 도 이름 매핑으로 맞게 읽힘.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:100 · 223–225 · `3-answer.md`:447 | 사실 | (없음) → Bean 클래스도 `public` 이어야 한다 · 원본처럼 `class Employee` 로 두면 opencsv 5.9 · JDK 21 에서 `parse()` 가 `RuntimeException`(원인은 `CsvBeanIntrospectionException`)을 던지며 멈추고, `public class` 로 따로 두면 끝까지 돈다 | 위 실행 · `AbstractMappingStrategy.createBean()` 이 `type.newInstance()` 를 그대로 부른다(접근 열기 없음). 정답 코드 · 시작 코드의 글은 원본을 옮긴 것이라 그대로 두고 풀이로 알렸다. 처음에는 던져지는 타입을 `CsvBeanIntrospectionException` 으로 적었는데, `parse()` 를 `catch` 로 받아 보니 `RuntimeException` 이 그것을 감싸고 있어 바로잡았다 | 고침 |
| `2-summary.md`:102–103 · 254–258 | 사실 | "`withIgnoreLeadingWhiteSpace(true)` 는 셀 앞쪽 공백을 지운다" → "따옴표로 감싼 값에서 여는 따옴표 앞의 공백을 무시하게 하는 설정이다. 따옴표 없는 값의 앞 공백은 그대로 남는다" + 「어디서 틀리나 8」에 원본 주석과 다른 점 · 기본값 `true` · 빌더에 `CSVReader` 를 넘기면 쓰이지 않는다는 것 | `CSVParserBuilder` 의 문서 "white space in front of a quote in a field is ignored" · 기본값 상수 · `build()` 의 갈래(위 표). 돌려 보니 `  홍,  개,…` 의 앞 공백은 설정과 무관하게 남고, `   "홍"` 은 `Reader` 를 넘긴 빌더에서 `true` 면 `홍`, `false` 면 `   "홍`, `CSVReader` 를 넘긴 빌더에서는 두 값 모두 `홍` | 고침 |
| `2-summary.md`:241 | 사실 | (원본 주석의 `CsvException` 만 적음) → opencsv 5.9 에서 `parse()` 가 던지는 것은 `RuntimeException` 이고 원인이 `CsvException` 의 하위 `CsvDataTypeMismatchException` 이다 — `catch (CsvException e)` 로는 잡히지 않는다 | 실행(`RuntimeException: Error parsing CSV line: 2` ← `CsvDataTypeMismatchException: Conversion of 칠천 to int failed`) · 소스의 상속 줄 | 고침 |
| `3-answer.md`:20 | 질문정답 | "여섯 번째 호출에서 `null`" → "루프 조건의 여섯 번째 호출(헤더까지 세면 일곱 번째 `readNext()`)에서 `null`" | 정리 글 「동작 방식 (1)」의 그림은 "readNext() 7번째 → null" 로 센다 — 세는 기준이 달라 어긋나 보였다 | 고침 |
| `3-answer.md`:67 | 이해 | "「어어디서 틀리나 2」" → "「어디서 틀리나 2」" | 깨진 가리킴 | 고침 |
| `1-question.md`:89 (실습의 단계 6) | 구조 | "셀 앞쪽 공백을 무시한다" 를 "따옴표 앞의 공백을 무시한다" 로 바꾸는 안 | 정리 글의 고친 설명과 말이 다르다. 쓸 설정은 달라지지 않아 그대로 뒀다 | 제안 |
| `1-question.md` 의 시작 코드 · 정답 코드 · 원본 조각의 `class Employee` | 구조 | `public class Employee` 로 바꾸고 파일을 나누는 안(실습의 "확인 방법"에도 한 줄) | 지금의 시작 코드를 채워 돌리면 위 예외로 멈춘다. 원본(study-practice 의 기준 코드)과 같이 고쳐야 해서 이 묶음에서는 풀이로만 알렸다 | 제안 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): setter 가 없으면 필드에 직접 넣는다 · `StatefulBeanToCsv` 의 헤더는 대문자 · 이름순 · `CSVWriter` 는 기본으로 모든 값을 감싸고 `writeNext(배열, false)` 로 끈다 · `CsvToBean` 은 `Iterable`.

문장 다듬기: 없음.

갈래별 수: 사실 3 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 3 · 확인하지 못함 0.

### java-data-processing/06-excel-poi

본 것: `2-summary.md` 372줄 · `1-question.md` 200줄 · `3-answer.md` 567줄.

돌려서 맞춰 본 것(5.2.5): 정답 코드의 출력 — `행 수: 10`(글의 추론대로, 원본 주석의 11 이 아님) · 데이터 다섯 줄 · `  null	null	합계:	[수식:SUM(D4:D8)]	` · 평균 줄. 그 밖에: 같은 이름의 시트는 `IllegalArgumentException` · `=` 로 시작하는 수식은 `FormulaParseException` · 색만 주고 패턴을 안 주면 `getFillPattern()` 이 `NO_FILL` · `getLastCellNum()` 은 열 2 · 3 뿐일 때 4 · 빈 행이 낀 시트에서 `getLastRowNum()+1` 과 `getPhysicalNumberOfRows()` 가 다름 · POI 로 쓴 수식 셀의 저장된 값은 `0.0` 이고 `FormulaEvaluator` 로 계산하면 값이 나옴 · `#,##0` 셀은 값 `7500.0` · `DataFormatter` 로는 `7,500` · `createCellStyle()` 은 64,000 번째 다음에서 `IllegalStateException`("You can define up to 64000 style in a .xlsx Workbook") · SXSSF 에서 창 밖의 행은 `getRow(0)` 이 `null`, `createRow(0)` 은 `IllegalArgumentException`("already written to disk") · `dispose()` 없이 `close()` 만 하면 5.2.5 는 임시 파일이 남고 5.5.1 은 지워진다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:373–376 | 낡음 | "POI 버전에 따라 `SXSSFWorkbook.close()` 가 임시 파일을 지우는지가 다를 수 있다 — `dispose()` 를 명시적으로 부르는 편이 안전하다(확인 필요)" → 5.2.5 의 `close()` 는 지우지 않아 `dispose()` 를 따로 부른다 · 5.3.0 부터는 `close()` 가 안에서 `dispose()` 를 부르고 `dispose()` 는 deprecated — `try-with-resources` 만으로 정리된다 | 세 판의 `SXSSFWorkbook.java`(위 표) · 변경 기록의 68183 · 두 판으로 돌린 임시 파일의 수 | 고침 |
| `2-summary.md`:202 · `3-answer.md`:98–99 | 낡음 | (없음) → "이것은 원본이 쓴 5.2.5 의 동작이다 — 5.3.0 부터는 `close()` 가 임시 파일도 함께 지운다" 한 줄씩(정답 10 의 근거에 「더 들어가면」 더함) | 위와 같음. 질문 10 은 원본 코드(5.2.5)의 까닭을 묻는 것이라 그대로 뒀다 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안(퀴즈 3 의 "찍힐 것으로 본다" · 「어디서 틀리나 10」의 "(추론)"도) | 위 실행 | 제안 |
| `2-summary.md`:309 | 구조 | "워크북당 `CellStyle` 64,000개 제한"의 "누가 보장하나"를 "POI 가 xlsx 의 한도로 둔 값(`SpreadsheetVersion.EXCEL2007`)"으로 적는 안 | `StylesTable.MAXIMUM_STYLE_ID` · 위 실행. 글이 "(확인 필요)"로 적고 있어 그대로 뒀다 | 제안 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): 엑셀로 열지 않은 파일의 수식 셀에는 계산된 값이 없다(0.0) · `FormulaEvaluator` · `getCachedFormulaResultType()` · `DataFormatter.formatCellValue` · `getPhysicalNumberOfRows()` · 64,000 한도.

문장 다듬기: 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### java-data-processing/07-template-engine

본 것: `2-summary.md` 346줄 · `1-question.md` 208줄 · `3-answer.md` 538줄.

돌려서 맞춰 본 것: 정답 코드의 출력 전부(메일 · 태그 셋 카드의 `<li>{{.}}</li>` 세 줄 · 빈 카드) · 퀴즈 1(`할인 적용: 10%` · 빈 줄 · `총 금액: 1,479,000원` · 끝의 개행) · 퀴즈 2(`<ul><li>{{.}}</li><li>{{.}}</li></ul>`) · 퀴즈 3(`: 노트북`) · 퀴즈 4 · 정리 글의 한 줄 예제(`민수님 주문: [A1] [B2] (일반 회원)`) · 겹친 섹션은 `X{{#b}}YZ{{/a}}` · `{{#a}}in{{/zzz}}` 는 `in` · 값이 `"yes"` 면 두 섹션 모두 빈 문자열 · 항목 값 `"{{orderId}}"` 가 바깥 3패스에서 `ORD-1` 로 다시 바뀜 · `$5 \ x` 가 글자 그대로 · `quoteReplacement` 없이 `$5` 는 `IndexOutOfBoundsException: No group 5`, 끝의 `\` 는 `IllegalArgumentException` · 한글 키 `{{이름}}` 은 잡히지 않음 · `<script>` 가 그대로 나감.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:79 | 이해 | "상품 줄마다 이름 · 수량 · 가격이 빈 줄이 된다" → "상품 줄마다 이름 · 수량 · 가격 자리가 빈 채로 찍힌다(`  -  x 개 (원)`)" | 줄이 비는 것이 아니라 값의 자리만 빈다. 변수를 먼저 지운 템플릿을 엔진에 넣어 돌린 결과가 `  -  x 개 (원)` | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 넷 · "실행 결과" · "실행 검증" 표 · 「어디서 틀리나 2 · 6」의 "(추론)" | 구조 | "실행하지 않음" · "(추론)" 표기를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### java-design-patterns/06-adapter

본 것: `2-summary.md` 300줄 · `1-question.md` 170줄 · `3-answer.md` 299줄.

돌려서 맞춰 본 것: 정답 코드의 출력(레거시 → PayPal · `$37.5` 가 오차 없이 찍힘 — `50000 * 0.00075` 는 `37.5`) · 퀴즈 1(`50000원` · `true`) · 퀴즈 3(`NumberFormatException: For input string: "PP-1700000000000"` · 취소 줄 없음) · PayPal 의 `refund` 는 늘 `true` · 정리 글의 `ObjectAdapter` · `ClassAdapter` 최소 예제 · `Arrays.asList` 의 `set` 은 배열도 바꾸고 `add` · `remove` 는 `UnsupportedOperationException`.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:287 | 이해 | "두 Adaptee 클래스는 한 줄도 고치지 않는다 — 고칠 것은 어댑터와 클라이언트뿐이다" → "… — 시작 코드에서 채워 넣을 곳은 Target · 어댑터 · 클라이언트뿐이다" | "클라이언트를 고친다"로 읽히면 "새 시스템이 와도 클라이언트는 그대로"(정답 4 · 핵심 문장 2)와 어긋난다. 실습의 시작 코드에서 `TODO` 가 있는 곳은 `PaymentProcessor` · 두 어댑터 · `processOrder` · `main` 이다 | 고침 |
| `2-summary.md`:5 · 249 · `3-answer.md`:46 · "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기와 `$37.5` 의 "(확인 필요)"를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): `Arrays.asList` 의 고정 크기 · `set` 이 배열에 비침.

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 02 의 합과 다음 묶음에 알릴 것

- 합: 본 줄 5,039 · 사실 4 · 질문정답 1 · 낡음 2 · 이해 3 · 문장 1 · 구조 제안 9 · 확인하지 못함 0.
- 바깥 라이브러리를 쓰는 주제는 글에 적힌 판의 jar 를 받아 정답 코드를 그대로 돌려야 한다 — 읽어서는 보이지 않는 결함이 나왔다(공개가 아닌 Bean 클래스에서 OpenCSV 가 멈춤). 같은 파일에 `class X` 로 둔 Bean 을 리플렉션 라이브러리에 넘기는 예제가 이 갈래에 더 있을 수 있다.
- 되풀이될 만한 결함의 꼴: ① 원본 주석이 설정의 뜻을 넓게 적음(`withIgnoreLeadingWhiteSpace` = "앞 공백 제거") ② 원본 주석의 예외 이름이 실제로 던져지는 타입의 부모 ③ 원본이 고른 판 뒤에 바뀐 동작(POI 5.3.0 의 `close()`) — 소스 jar 를 두 판 받아 견주면 바로 갈린다 ④ "getter" 라고만 적었지만 실제 조건은 getter/setter 쌍.
- 소스 jar 는 Maven Central 의 `<아티팩트>-<판>-sources.jar` 로 받는다(문서 사이트의 판별 경로는 막혀 있었다).

## 묶음 03 (2026-12-24) — design-patterns 25 · fundamentals 19 · jpa 02 · 11 · oop 09

대조한 출처(모두 2026-12-24 에 받음 — 받은 원문은 저장소에 싣지 않았다):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| Jakarta Persistence API 소스 3.1.0 · 3.2.0 `EntityNotFoundException` <https://github.com/jakartaee/persistence/blob/3.2-3.2.0-RELEASE/api/src/main/java/jakarta/persistence/EntityNotFoundException.java> | `jpa-3.1-EntityNotFoundException.java` · `jpa-3.2-EntityNotFoundException.java` | 생성자 넷 — `()` · `(Exception cause)` · `(String message)` · `(String message, Exception cause)` (두 판 모두) |
| 같은 저장소 `FetchType` <https://github.com/jakartaee/persistence/blob/3.2-3.2.0-RELEASE/api/src/main/java/jakarta/persistence/FetchType.java> | `jpa-3.2-FetchType.java` | "The EAGER strategy is a requirement on the persistence provider runtime that data must be eagerly fetched." · "The LAZY strategy is a hint … The implementation is permitted to eagerly fetch data for which the LAZY strategy hint has been specified." |
| Hibernate ORM 6.6 사용자 안내서 원문 `associations.adoc` <https://github.com/hibernate/hibernate-orm/blob/6.6/documentation/src/main/asciidoc/userguide/chapters/domain/associations.adoc> | `hibernate-6.6-associations.adoc` | "Although you might annotate the parent-side association to be fetched lazily, Hibernate cannot honor this request since it cannot know whether the association is `null` or not." · "it's much more efficient to use unidirectional `@OneToOne` associations with the `@MapsId` annotation" · "you need to enable lazy state initialization bytecode enhancement" |
| Spring Data JPA 소스(main) `EnableJpaAuditing` · `AuditingEntityListener` <https://github.com/spring-projects/spring-data-jpa/blob/main/spring-data-jpa/src/main/java/org/springframework/data/jpa/repository/config/EnableJpaAuditing.java> | `sdjpa-main-EnableJpaAuditing.java` · `sdjpa-main-AuditingEntityListener.java` | "Configures whether the entity shall be marked as modified on creation. Defaults to true." — `boolean modifyOnCreate() default true;` · 리스너의 `@PrePersist touchForCreate` · `@PreUpdate touchForUpdate` |
| Spring Data Commons 소스(main) `AuditingHandlerSupport` · `AuditorAware` <https://github.com/spring-projects/spring-data-commons/blob/main/src/main/java/org/springframework/data/auditing/AuditingHandlerSupport.java> | `sdcommons-main-AuditingHandlerSupport.java` · `sdcommons-main-AuditorAware.java` | `if (isNew) { wrapper.setCreatedBy(…) }` · `if (!isNew \|\| modifyOnCreation) { wrapper.setLastModifiedBy(…) }` · 날짜도 같은 조건 · `Optional<T> getCurrentAuditor()` |
| Spring Security 소스(main) `AnonymousAuthenticationToken` · `AnonymousAuthenticationFilter` <https://github.com/spring-projects/spring-security/blob/main/core/src/main/java/org/springframework/security/authentication/AnonymousAuthenticationToken.java> | `ss-main-AnonymousAuthenticationToken.java` · `ss-main-AnonymousAuthenticationFilter.java` | 생성자의 `setAuthenticated(true);` · 필터의 기본 주체 이름 `"anonymousUser"` |
| JEP 360 · 397 · 409 Sealed Classes <https://openjdk.org/jeps/409> · JEP 12 <https://openjdk.org/jeps/12> · JEP 213 <https://openjdk.org/jeps/213> · JEP 441 <https://openjdk.org/jeps/441> | `jep360.html` · `jep397.html` · `jep409.html` · `jep12.html` · `jep213.html` · `jep441.html` | JEP 409 "Sealed Classes were proposed by JEP 360 and delivered in JDK 15 as a preview feature. They were proposed again, with refinements, by JEP 397 and delivered in JDK 16 as a preview feature. This JEP proposes to finalize Sealed Classes in JDK 17" · JEP 12 "The mechanism is a single command-line flag, --enable-preview." · JEP 213(Release 9) "interfaces be allowed to have private methods" · JEP 441(Release 21) |

돌려 본 것(JDK 21.0.5 · 기본 설정): `event-sourcing-basics` · `enum-advanced` · `interface-evolution` 세 주제의 정답 코드 전부(뒤의 둘은 원본 조각도 — 주석판과 출력이 같다)와 정리 글의 최소 예제(`Counter` · `Shape`/`Unit` · `Greeter`/`Animal`) · 퀴즈의 발췌 코드 · 정리 글이 "컴파일 오류"라고 적은 변형들. JPA 두 주제는 Spring · DB 가 있어야 돌아 돌리지 못했다 — 읽어서 위 출처와 대조했다(퀴즈의 "예상"은 그대로 뒀다).

### java-design-patterns/25-event-sourcing-basics

본 것: `2-summary.md` 386줄 · `1-question.md` 291줄 · `3-answer.md` 479줄.

돌려서 맞춰 본 것: 정답 코드의 출력 전부(시점별 잔액 100,000 → 600,000 → 550,000 → 750,000 → 720,000 · 비교 줄 `true` · 감사 로그 다섯 줄) · 퀴즈 1 · 2(`2 / 0`) · 3(`13000.0`) · 6(0 이면 빈 목록과 `id='null'` · `balance=0` 계좌, 100 이면 전부) · 7(`getEventsUntil(…).clear()` 와 `getEvents(…).clear()` 가 저장소를 지움 · 없는 ID 의 목록에 `add` 는 `UnsupportedOperationException`) · 최소 예제 `Counter` 의 컴파일.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:272 | 사실 | "재생한 뒤 잔액이 두 배로 늘어나는 식의 오류가 그다음 재생에서 드러난다" → "저장소에 같은 기록이 두 벌 남아 감사 로그의 줄이 겹치고, 「앞 N 개」로 세는 시간 여행의 자리가 밀린다" + "이 코드에서는 둘째 벌의 `AccountCreated` 가 잔액을 초기값으로 되돌려, 전부를 재생한 잔액은 그대로 나온다 — 잔액만 봐서는 드러나지 않는다" | `fromHistory` 가 `apply` 를 부르게 바꿔 돌렸다: 이벤트 셋을 저장 → 복원 → 입금 1,000 → 저장하면 저장소는 일곱 개(생성 · 입금 · 출금이 두 벌 + 새 입금)이고, 전부 재생한 잔액은 551,000 으로 맞다. 앞 N 개의 잔액은 100,000 · 600,000 · 550,000 · 100,000 · 600,000 · 550,000 · 551,000. `handleEvent` 의 `AccountCreated` 갈래가 `balance` 를 덮어쓰기 때문이다 | 고침 |
| `3-answer.md`:55 | 사실 | "그러면 다음 재생에서 같은 입금이 두 번 반영되는 식으로 상태가 틀어진다" → 위와 같은 두 줄 | 위와 같음(정답 4 가 정리 글과 같은 말을 한다) | 고침 |
| `2-summary.md`:328 | 이해 | "Java 언어 규칙(봉인되지 않은 타입이라 모든 경우를 덮어야 함)" → "Java 언어 규칙(패턴 `switch` 는 모든 경우를 덮어야 하는데, 봉인되지 않은 타입은 하위 타입을 `case` 로 다 늘어놓을 수 없다)" | 앞 문장은 "봉인되지 않아서 덮어야 한다"로 읽힌다 — 덮어야 하는 것은 패턴 `switch` 의 규칙이고, 봉인되지 않은 것은 `default` 가 필요한 까닭이다(같은 글 260줄의 설명과 맞춤). 출처 대조에서 "하위 타입을"을 더했다 — `default` 대신 `case DomainEvent other ->` 하나로 다 받아도 컴파일되므로, 늘어놓을 수 없는 것은 하위 타입이다 | 고침 |
| `3-answer.md`:47 | 이해 | "`double` 을 `println` 하면 소수점 한 자리가 붙은 꼴로 찍힌다" → "`double` 값 13000 을 `println` 하면 `.0` 이 붙어 `13000.0` 으로 찍힌다" | 모든 `double` 에 성립하는 말이 아니다(10,000,000 이상은 `1.0E7` 꼴) — 이 값에 한정 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 · 풀이 요점의 "(코드를 읽어 추론한 값)" | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### java-fundamentals/19-enum-advanced

본 것: `2-summary.md` 358줄 · `1-question.md` 199줄 · `3-answer.md` 491줄.

돌려서 맞춰 본 것: 정답 코드와 원본 조각의 출력 전부(연산 네 줄 두 묶음 · `[GREEN] 활성` 등 세 줄 · `fromString("활성"): ACTIVE` · 평일 110,000원 · 주말 150,000원) · 퀴즈 2(`110000.0` · `150000.0`) · 3 · 5(본문 없는 `MODULO` 는 `Operation is abstract; cannot be instantiated`) · 7(`ArithmeticException: 0으로 나눌 수 없음` · `NaN`) · 8(`HOLIDAY` 를 넣어도 컴파일되고 110,000원) · `"활성 "` 은 `IllegalArgumentException: Unknown status: 활성 ` · `PLUS.getClass()` 는 `Main$Operation$1`, `getDeclaringClass()` 는 `Main$Operation` · 최소 예제 `Shape` · `Unit` 의 컴파일 · 세미콜론을 빼면 컴파일 오류.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:28 | 이해 | 갈래 그림의 윗줄 `┌──────┬──────┼──────┬───────┐` → `┌──────┬──────┼──────┐` | 상수는 넷인데 가지가 다섯으로 그려져 마지막 가지 아래에 상수가 없었다 | 고침 |
| `3-answer.md`:71 | 이해 | "덧붙여 `toString` 의 `switch (this)` 에도 `MODULO` 의 `case` 가 없어 빠진 경우가 생긴다" → "덧붙여 `MODULO` 에 본문을 채워도, `default` 없는 `toString` 의 `switch (this)` 식에 `MODULO` 의 `case` 가 없어 빠진 경우가 생기므로 거기서 다시 컴파일 오류가 난다" | "빠진 경우가 생긴다"가 무슨 결과인지 적혀 있지 않았다. `MODULO` 에 `apply` 본문을 주고 `case` 는 넣지 않으면 `the switch expression does not cover all possible input values` 로 멈춘다(본문 없는 `MODULO` 일 때는 javac 가 앞의 오류 하나만 알린다) | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): 상수별 본문이 있는 상수의 `getClass()` 가 enum 타입과 다르다 · `switch` 식은 Java 14 에서 정식(JEP 361 — 묶음 01 에서 받은 원문).

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### java-jpa/02-jpa-mapping-onetoone

본 것: `2-summary.md` 406줄 · `1-question.md` 235줄 · `3-answer.md` 337줄.

돌리지 못했다(Spring · DB 가 있어야 한다) — 읽어서 출처와 대조했다. 맞은 것: `LAZY` 는 힌트이고 `EAGER` 는 요구(`FetchType`) · `mappedBy` 쪽 일대일은 상대가 있는지 몰라 지연 로딩을 지키지 못하고 `@MapsId` 단방향이 권해진다 · 바이트코드 향상을 켜면 지연 로딩이 된다(Hibernate 안내서).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:333 | 사실 | "표준 `jakarta.persistence.EntityNotFoundException` 은 메시지 문자열 하나를 받는 꼴로 알려져 있어, 두 인자 생성자는 직접 만든 예외 클래스를 전제한 것으로 보인다 (확인 필요)" → "… 의 생성자는 인자 없음 · `(Exception)` · `(String)` · `(String, Exception)` 넷이라 문자열과 `Long` 을 받는 꼴이 없다 — 직접 만든 예외 클래스를 전제한 것으로 보인다" | Jakarta Persistence 3.1.0 · 3.2.0 소스 — 두 인자 생성자 `(String message, Exception cause)` 가 있다. "문자열 하나만"이 아니라 "`(String, Long)` 이 없다"가 맞는 까닭이다 | 고침 |
| `2-summary.md`:401 · 402 | 구조 | "(확인 필요)" 둘(`LAZY` 는 힌트 · 바이트코드 향상)을 확인된 것으로 바꾸는 안 | 위 `FetchType` · Hibernate 안내서 | 제안 |
| `3-answer.md` 퀴즈 1 ~ 3 의 "예상" · `2-summary.md`:405 · 406 | 확인하지 못함 | 프록시가 들어가는 시점 · `removeLocker()` 뒤 두 SQL 의 차례 · `optional = false` 일 때의 동작 | DB 실험을 돌리지 못했다 — 글도 "예상" · "(확인 필요)"로 적고 있어 그대로 뒀다 | 확인하지 못함 |

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### java-jpa/11-jpa-auditing

본 것: `2-summary.md` 309줄(고치기 전) · `1-question.md` 218줄 · `3-answer.md` 311줄.

돌리지 못했다(Spring · DB 가 있어야 한다) — 읽어서 출처와 대조했다. 맞은 것: 리스너가 `@PrePersist` · `@PreUpdate` 에 걸려 있다 · 스위치가 없으면 리스너의 처리기가 비어 아무것도 채우지 않는다 · `AuditorAware` 가 `Optional<T>` 를 돌려준다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:15 | 사실 | (덧붙임) "다만 Spring Data 의 기본 설정(`modifyOnCreate = true`)에서는 처음 저장될 때 수정 시각과 수정자 칸에도 같은 값이 함께 들어간다" | `EnableJpaAuditing.modifyOnCreate` 의 기본값 `true` · `AuditingHandlerSupport` 의 `if (!isNew \|\| modifyOnCreation)` — 글은 처음 저장 때 생성 칸만 채워지는 것처럼 적었다 | 고침 |
| `2-summary.md`:28 ~ 35 | 사실 | 한눈에 그림의 가운데 칸(저장 뒤)에 `updatedAt = 지금` · `updatedBy = 사용자` 를 더하고, 오른쪽 칸에 `createdBy 그대로` 를 더해 네 줄로 맞춤 + "(가운데 칸의 updatedAt · updatedBy 는 기본 설정 modifyOnCreate = true 일 때)" | 위와 같음 — 그림은 저장 뒤에도 수정 칸이 빈 것으로 그렸다 | 고침 |
| `2-summary.md`:70 ~ 71 | 사실 | (2)의 표 "persist 직전 → @CreatedDate · @CreatedBy 칸 채움" 아래에 "(기본 설정에서는 @LastModifiedDate · @LastModifiedBy 칸도 함께)" | 위와 같음 | 고침 |
| `2-summary.md`:274 | 사실 | 핵심 문장 2 "… 변경 감지로 UPDATE 가 날 때 채워진다" → "… UPDATE 가 날 때(기본 설정에서는 최초 persist 때도) 채워진다" | 위와 같음 | 고침 |
| `2-summary.md`:308 | 사실 | "… 생성 값과 같이 채워진다고 알려져 있다. … 끌 수 있다 (확인 필요)" → "Spring Data 의 기본 설정(`modifyOnCreate = true`)에서는 … 채워진다. … 끌 수 있다" | 위와 같음 — 본문에 올린 사실과 표기를 맞춤 | 고침 |
| `2-summary.md`:86 · 122 | 사실 | (출처 대조에서 더함) (3)의 그림 "persist → createdAt = 지금" 뒤에 "(기본 설정에서는 updatedAt 도)" · (4)의 "`@LastModifiedBy` 는 수정 때" 뒤에 "(기본 설정에서는 persist 때도)" | 위와 같음 — 위에서 고친 사실이 이 두 줄에는 빠져 있어 글 안에서 어긋났다 | 고침 |
| `2-summary.md`:241 | 사실 | "익명 인증 객체가 들어가고, 그 객체의 `isAuthenticated()` 가 `true` 일 수 있다 — 그러면 … 익명 사용자 이름이 기록된다 (확인 필요)" → "익명 인증 객체(`AnonymousAuthenticationToken`)가 들어가고, 이 객체는 만들어질 때 `isAuthenticated()` 가 `true` 로 맞춰진다 — 그러면 … 익명 사용자 이름(필터의 기본값은 `anonymousUser`)이 기록된다" | `AnonymousAuthenticationToken` 생성자의 `setAuthenticated(true)` · `AnonymousAuthenticationFilter` 의 기본 주체 `"anonymousUser"` | 고침 |
| `2-summary.md`:310 | 확인하지 못함 | 부모와 자식 양쪽에 같은 리스너를 붙였을 때 두 번 불리는가 | 돌리지 못했고 명세의 대목도 열지 않았다 — 글의 "(확인 필요)"를 그대로 뒀다 | 확인하지 못함 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상" 셋 | 구조 | 퀴즈 2 의 풀이에 "처음 저장 때 이미 `updatedAt` · `updatedBy` 에 값이 들어 있었고 수정 때 그것이 새 값으로 바뀐다"를 한 줄 더하는 안 | 정답은 틀리지 않지만(바뀌는 것은 수정 칸 둘) 고친 정리 글과 맞물리게 | 제안 |

줄 번호는 고친 뒤의 것이다. 정리 글에서 바뀐 줄은 18줄(더한 것 11 · 뺀 것 7)로 2할에 못 미친다.

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### java-oop/09-interface-evolution

본 것: `2-summary.md` 395줄(고치기 전) · `1-question.md` 194줄 · `3-answer.md` 484줄.

돌려서 맞춰 본 것: 정답 코드와 원본 조각의 출력 전부(둘이 같다 — 로그 세 줄 · `true` / `false` / `true` · 넓이 78.54 · 24.00 · 12.00 · 패턴 매칭 세 줄 · `A의 hello + B의 hello`) · 퀴즈 6(`types A and B are incompatible`) · 7(`class is not allowed to extend sealed class: Shape (as it is not listed in its 'permits' clause)` · `the switch expression does not cover all possible input values`) · 8(`RightTriangle` 은 `삼각형 밑변: 3.0`) · `logger.consoleLogger()` 는 `illegal static interface method call` · `sealed` 를 빼면 같은 `switch` 가 컴파일 오류 · 최소 예제 `Greeter`(`[안녕, 민수]`) · `Animal`.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:129 | 사실 | 그림의 "바깥: validator.checkNotNull(..) → 컴파일 오류" → "다른 최상위 클래스에서: validator.checkNotNull(..) → 컴파일 오류" | 정답 코드의 `main` 에 `validator.checkNotNull("a");` 를 넣어 돌렸더니 컴파일되고 돌았다 — `Validator` 가 `Main` 안에 중첩되어 있어서다. 같은 인터페이스를 최상위로 떼어 내면 `checkNotNull(String) has private access in Validator` 로 멈춘다 | 고침 |
| `2-summary.md`:134 | 사실 | (덧붙임) "다만 원본처럼 `Validator` 를 `Main` 안에 중첩해 두면, 같은 `Main` 안의 코드(`main` 등)에서는 `validator.checkNotNull(..)` 이 컴파일된다 — Java 의 `private` 은 가장 바깥 클래스의 본문 안에서는 서로 열려 있다. 그때도 구현 클래스에 물려지지는 않아, 구현 클래스 타입의 변수로 부르면 컴파일 오류다. 위 그림의 오류는 `Validator` 가 따로 떨어진 최상위 인터페이스일 때다" | 위와 같음. "그때도 …"는 출처 대조에서 더했다 — `Main` 안의 `class Impl implements Validator` 로 돌리면 `new Impl().checkNotNull("a")` 와 `Impl` 안의 `checkNotNull(s)` 는 `cannot find symbol`, `((Validator) this).checkNotNull(s)` 는 컴파일된다 | 고침 |
| `2-summary.md`:304 | 사실 | "`checkNotNull` 은 `Validator` 안의 메서드만 부를 수 있다" 뒤에 "(중첩 인터페이스라면 같은 최상위 클래스 안의 코드도 `Validator` 타입의 변수로는 부를 수 있다 — 「동작 방식 (3)」)" | 위와 같음. 처음의 "같은 최상위 클래스 안의 코드까지"는 중첩된 구현 클래스가 그냥 부를 수 있다는 뜻으로도 읽혀 출처 대조에서 좁혔다 | 고침 |
| `2-summary.md`:281 | 사실 | 버전 표의 "(프리뷰 단계)" → "Java 15 · 16 (프리뷰)" | JEP 409 의 History 대목 | 고침 |
| `2-summary.md`:322 ~ 324 | 사실 | "왜 의심스러운가 → sealed 는 Java 15 에서 처음 프리뷰로 나왔다고 알려져 있다 (확인 필요). … 프리뷰 기능은 보통 컴파일 · 실행 옵션으로 켠다 (확인 필요). … 「Java 17 정식」만 확실히 잡고 프리뷰 판은 따로 확인한다" → "왜 틀렸나 → sealed 는 Java 15 에서 처음 프리뷰로 나왔고(JEP 360), Java 16 에서 두 번째 프리뷰(JEP 397)를 거쳐 Java 17 에서 정식이 되었다(JEP 409). Java 14 에는 없었다. … 옵션 `--enable-preview` 로 켠다. 타임라인은 「Java 15 · 16 프리뷰 → Java 17 정식」으로 잡는다" | JEP 360(Release 15) · 397(Release 16) · 409(Release 17) · JEP 12 | 고침 |
| `2-summary.md`:341 | 사실 | "원본의 주장 — 의심스럽다 (확인 필요)" → "원본의 주장 — 틀렸다. 첫 프리뷰는 Java 15(JEP 360)다" | 위와 같음 | 고침 |
| `3-answer.md`:476 | 사실 | "… 사실 여부는 따로 확인할 거리다" → "… 사실과 다르다 — sealed 의 첫 프리뷰는 Java 15 다" | 위와 같음 | 고침 |
| `2-summary.md`:275 | 이해 | "의심스러운 줄은 「어디서 틀리나 6」에서 다룬다" → "틀린 줄은 「어디서 틀리나 6」에서 다룬다" | 「어디서 틀리나 6」이 "왜 틀렸나"로 바뀌었는데 가리키는 문장만 "의심스러운"으로 남아 있었다 | 고침 |
| `3-answer.md`:36 | 이해 | "빈 문자열이 공백뿐인 것으로 보아 `isBlank()` 가 `true` 이므로" → "빈 문자열에도 `isBlank()` 가 `true` 이므로(`isBlank()` 는 비었거나 공백뿐이면 `true`)" | 빈 문자열은 "공백뿐"이 아니라 "비었음"으로 `true` 다. 돌려 본 결과도 `false` | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 · 정답 코드와 시작 코드의 타임라인 줄 `Java 14: @Preview sealed interface` | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 · 타임라인 줄은 원본을 옮긴 코드라 그대로 뒀다(글이 틀렸다고 밝힌다) | 위 실행 | 제안 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): `permits` 의 생략과 같은 모듈 · 같은 패키지 제약(JEP 409) · private 인터페이스 메서드는 Java 9(JEP 213) · 패턴 매칭 `switch` 는 Java 21 정식(JEP 441).

줄 번호는 고친 뒤의 것이다.

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 03 의 합과 다음 묶음에 알릴 것

- 합: 본 줄 5,093 · 사실 17 · 질문정답 0 · 낡음 0 · 이해 6 · 문장 0 · 구조 제안 5 · 확인하지 못함 2.
- 2026-12-31 에 이어서 한 것: 주제 다섯의 고침을 받아 둔 원문과 다시 맞춰 보고(생성자 넷 · `modifyOnCreate` 의 기본값과 `if (!isNew || modifyOnCreation)` · `setAuthenticated(true)` · JEP 360 · 397 · 409 의 판), 정답 코드와 변형 셋(재생에서 `apply` 를 부를 때의 기록 두 벌 · 중첩 인터페이스의 `private` · `case` 가 빠진 `switch` 식)을 JDK 21 로 다시 돌렸다. 세 파일을 다시 읽어 남은 가리킴말 하나(interface-evolution 275줄)를 더 고쳤다.
- 되풀이될 만한 결함의 꼴: ① "이렇게 하면 이런 오류가 난다"는 서술이 이 코드에서는 성립하지 않는다(재생에서 `apply` 를 불러도 잔액은 그대로 · 중첩 인터페이스의 `private` 은 같은 최상위 클래스에서 닿는다) — 글이 말한 변형을 실제로 만들어 돌려 본다 ② 원본 팁이 기본 설정의 동작을 빠뜨린다(`modifyOnCreate = true`) — 어노테이션의 속성 기본값을 소스에서 본다 ③ "(확인 필요)"가 붙은 판 번호 · 생성자 꼴은 대개 소스 한 파일로 갈린다.
- 이 갈래의 예제는 모두 `Main` 안에 타입을 중첩한다 — `private` · `static` 의 접근 서술은 "최상위로 떼어 냈을 때"와 "중첩된 그대로"를 갈라 돌려 본다.
- JPA · Spring 주제는 돌리지 못한다. 프레임워크의 기본값과 생성자 꼴은 공식 저장소의 소스를 받아 대조한다(Jakarta Persistence 의 태그 이름은 `3.2-3.2.0-RELEASE` 꼴).

## 묶음 04 (2026-12-31) — java-project-structures 02 · 12 · java-spring 07 · 15 · java-testing 04

대조한 출처(모두 2026-12-31 에 받음 — 받은 원문은 저장소에 싣지 않았다):

| 출처 | 받은 파일 | 대조한 것 |
|---|---|---|
| RFC 9457 <https://www.rfc-editor.org/rfc/rfc9457.txt> | `rfc9457.txt` | 머리의 "Obsoletes: 7807" · "July 2023" · 제목 "Problem Details for HTTP APIs" |
| RFC 9110 <https://www.rfc-editor.org/rfc/rfc9110.txt> | `rfc9110.txt` | 15.5.2 "The 401 (Unauthorized) status code indicates that the request has not been applied because it lacks valid authentication credentials for the target resource" · 15.5.4 "The 403 (Forbidden) … If authentication credentials were provided in the request, the server considers them insufficient to grant access" · 5.1 "Field names are case-insensitive" |
| JEP 394 <https://openjdk.org/jeps/394> | `jep394.html` | Release 16(`instanceof` 패턴 매칭 정식) |
| Spring Framework 6.2.1 소스 <https://github.com/spring-projects/spring-framework/tree/v6.2.1> | `sf-6.2.1-*.java` | `RequestParam` — `boolean required() default true` · "Supplying a default value implicitly sets {@link #required} to {@code false}" · `Map<String, String>` / `MultiValueMap` 은 "populated with all request parameter names and values" / `AbstractNamedValueMethodArgumentResolver` — "Name for argument of type [%s] not specified, and parameter name information not available via reflection. Ensure that the compiler uses the '-parameters' flag." · `handleNullValue` 의 "Optional … parameter … cannot be translated into a null value due to being declared as a primitive type" / `ServletRequestBindingException` · `MethodArgumentNotValidException` 의 `getStatusCode()` 는 `HttpStatus.BAD_REQUEST` / `ProblemDetail` — "Representation for an RFC 9457 problem detail" · `@since 6.0` / `RestControllerAdvice` — `@since 4.3` / `MockitoBean` — `@since 6.2` |
| Spring Framework 6.1 Release Notes(공식 저장소의 위키) <https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-6.1-Release-Notes> | `sf-wiki-6.1-release-notes.md` | "Parameter Name Retention — `LocalVariableTableParameterNameDiscoverer` has been removed in 6.1. … you should compile your Java sources with the common Java 8+ `-parameters` flag" |
| Spring Boot 3.4.0 소스 <https://github.com/spring-projects/spring-boot/tree/v3.4.0> | `sb-3.4.0-MockBean.java` · `sb-3.4.0-DataJpaTest.java` · `sb-3.4.0-WebMvcTest.java` | `MockBean` — "@deprecated since 3.4.0 for removal in 3.6.0 in favor of {@link org.springframework.test.context.bean.override.mockito.MockitoBean}" / `DataJpaTest` — "By default, tests annotated with {@code @DataJpaTest} are transactional and roll back at the end of each test. They also use an embedded in-memory database" |
| Spring Boot 4.0.0 소스 <https://github.com/spring-projects/spring-boot/tree/v4.0.0> | `sb-4.0.0-tree-paths.txt`(저장소 파일 목록에서 고른 줄) · `sb-4.0.0-TestRestTemplate.java` · `sb-4.0.0-AutoConfigureTestRestTemplate.java` · `sb-4.0.0-DataJpaTest.java` | 파일 목록에 `MockBean.java` 가 없다 · `WebMvcTest` 는 `org/springframework/boot/webmvc/test/autoconfigure/`, `DataJpaTest` 는 `org/springframework/boot/data/jpa/test/autoconfigure/`, `TestEntityManager` 는 `org/springframework/boot/jpa/test/autoconfigure/`, `TestRestTemplate` 은 `org/springframework/boot/resttestclient/` / `TestRestTemplate` — "a {@link TestRestTemplate} can be auto-configured by adding {@link AutoConfigureTestRestTemplate @AutoConfigureTestRestTemplate} to your test class" |
| JUnit 5.11.4 사용자 안내서의 소스 <https://github.com/junit-team/junit5/blob/r5.11.4/documentation/src/docs/asciidoc/user-guide/writing-tests.adoc> | `junit-r5.11.4-writing-tests.adoc` | Nested Tests 의 NOTE — "_Only non-static nested classes_ (i.e. _inner classes_) can serve as `@Nested` test classes. … `@BeforeAll` and `@AfterAll` methods do not work _by default_. The reason is that Java does not allow `static` members in inner classes prior to Java 16. … If you are using Java 16 or higher, `@BeforeAll` and `@AfterAll` methods can be declared as `static` in `@Nested` test classes, and this restriction no longer applies." · "deterministic but intentionally nonobvious" · "Test classes, test methods, and lifecycle methods are not required to be `public`" |
| JDK 21.0.5 의 `String.java`(JDK 에 든 `src.zip`) | — | `isBlank()` 의 `@since 11` |

돌려 본 것(JDK 21.0.5 · JUnit 은 Maven Central 의 `junit-platform-console-standalone` 1.11.4): 02 · 12 · testing 04 의 정답 코드와 원본 조각(셋 다 둘의 출력이 같다) · 02 와 12 의 최소 예제(컴파일) · 아래 주제마다 적은 변형. Spring 주제 둘(07 · 15)은 Spring 이 있어야 해서 돌리지 못했다 — 소스와 읽어 대조했다.

이 묶음에서 `1-question.md` 를 고친 곳이 하나 있다(java-spring/15 의 「확인 방법」 — 번호가 붙은 질문의 글이 아니다).

### java-project-structures/02-rest-controller-full

본 것: `2-summary.md` 375줄 · `1-question.md` 261줄 · `3-answer.md` 583줄.

돌려서 맞춰 본 것: 정답 코드의 출력(상태 201 · 201 · 400 · 200 · 200 · 404 · 200 · 200 — 글의 표 · 「확인 방법」과 같다) · 퀴즈 1(`{success=false, status=400, message='상품명은 필수입니다', data=null}`) · 퀴즈 2(`id=1`) · 퀴즈 3(두 줄 그대로) · 퀴즈 6(`createProduct(null)` 은 `NullPointerException` 이 핸들러 밖으로 나간다). 목록은 이 실행에서 id 차례로 나왔다(글은 보장이 아니라고 적는다 — 맞다).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:191 | 이해 | "세 핸들러는 같은 꼴의 try-catch 를 되풀이한다" → "세 핸들러(엔드포인트 하나를 맡은 Controller 메서드)는 같은 꼴의 try-catch 를 되풀이한다" | 「핸들러」가 표의 머리(75줄)에서 풀이 없이 나와 「어디서 틀리나 2」 · 정답까지 쓰이는데 본문과 「용어 풀이」 어디에도 뜻이 없었다 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸고 출력을 싣는 안 | 위 실행 — 글이 스스로 단 실행 기록이라 그대로 뒀다 | 제안 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): `String.isBlank()` 는 Java 11 · `@RestControllerAdvice` 가 있다(Spring Framework 4.3 부터).

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### java-project-structures/12-error-handling-global

본 것: `2-summary.md` 364줄 · `1-question.md` 238줄 · `3-answer.md` 651줄.

돌려서 맞춰 본 것: 정답 코드의 출력(표준 출력 열일곱 줄 · 오류 스트림의 `[UNEXPECTED] RuntimeException: NullPointerException at line 42`) — 퀴즈 1 · 3 · 4 의 예상과 글자까지 같다 · 퀴즈 2(`ErrorResponse{code='INTERNAL_ERROR', status=500, message='DB 연결 풀 고갈: pool=main'}` — 내부 메시지가 그대로 나간다) · 퀴즈 6(체크 예외를 던지는 메서드를 `Runnable` 람다에서 부르면 `unreported exception Exception; must be caught or declared to be thrown`) · `Map.of().put(..)` 은 `UnsupportedOperationException`.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:361 | 낡음 | "표준 에러 응답 꼴로 RFC 7807(Problem Details)이 있고, Spring 6 에는 `ProblemDetail` 클래스가 있다고 알려져 있다(확인 필요)" → "표준 에러 응답 꼴로 RFC 9457(Problem Details for HTTP APIs — 2023년에 RFC 7807 을 대체했다)이 있고, Spring Framework 6.0 부터는 이 꼴을 담는 `ProblemDetail` 클래스가 있다" | RFC 9457 의 머리 "Obsoletes: 7807 … July 2023" · `ProblemDetail` 의 "Representation for an RFC 9457 problem detail" · `@since 6.0` | 고침 |
| `2-summary.md`:193 | 이해 | "성공이면 `null`, 실패면 `ErrorResponse` 를 돌려주지만 …" → "`safeExecute` 는 성공이면 `null`, 실패면 `ErrorResponse` 를 돌려주지만 …" | 앞의 세 줄이 람다 · 서비스 · 예외를 주어로 삼아, 주어 없는 이 줄이 무엇의 반환값인지 읽히지 않았다 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 넷 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |
| `2-summary.md`:264 · 282 · 313 · 358 · 359 · `3-answer.md`:93 · `1-question.md`:70 | 구조 | 확인된 자리의 "(확인 필요)" · "왜 의심스러운가"를 확인된 말로 바꾸는 안 — 「어디서 틀리나 2」는 돌려서 확인됐고(퀴즈 2), 401 · 403 의 뜻은 RFC 9110, 패턴 매칭 `instanceof` 는 Java 16(JEP 394), `Map.of()` 의 고칠 수 없음은 실행으로 확인됐다 | 위 출처 · 실행. 여러 절에 걸친 표기라 한꺼번에 바꾸는 일은 제안으로 뒀다 | 제안 |

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### java-spring/07-spring-request-params

본 것: `2-summary.md` 321줄 · `1-question.md` 200줄 · `3-answer.md` 267줄.

돌리지 못했다(Spring 이 있어야 한다). 어노테이션의 기본값과 없을 때의 동작은 Spring Framework 6.2.1 의 소스로 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:317 | 낡음 | "… `-parameters` 에 기대며, 최근 Spring 버전에서는 이 설정이 없으면 실패한다(버전 범위 확인 필요)" → "… `-parameters` 에 기댄다. Spring Framework 6.1 부터는 이 설정이 없으면 이름을 알아내지 못해 실패한다 — 바이트코드에서 이름을 읽어 내던 `LocalVariableTableParameterNameDiscoverer` 가 6.1 에서 지워졌다" | 6.1 Release Notes 의 "Parameter Name Retention" · `AbstractNamedValueMethodArgumentResolver` 의 `IllegalArgumentException` 메시지 | 고침 |
| `2-summary.md`:168 | 문장 | "「안 왔음 = `null`」을 담기 위해서로 읽힌다" → "「안 왔음 = `null`」을 담으려는 것으로 읽힌다" | 뜻은 그대로 | 고침 |
| `2-summary.md`:313 ~ 316 · 321 · `3-answer.md`:38 | 구조 | 확인된 자리의 "(확인 필요)"를 지우는 안 — `defaultValue` 를 주면 `required` 가 `false` 로 된다 · 필수 값이 빠지면 400 · `Map<String, String>` 과 `MultiValueMap` · 기본형에 `null` 을 넣지 못해 `IllegalStateException` · `@Valid` 실패는 `MethodArgumentNotValidException` 과 400 · 헤더 이름은 대소문자를 가리지 않는다(RFC 9110) | 위 출처 | 제안 |
| `2-summary.md`:258 ~ 259 · 318 ~ 319 | 확인하지 못함 | JSON 변환 라이브러리가 설정에 따른다 · Bean Validation 구현체가 클래스패스에 있어야 한다 · `@ModelAttribute` 의 생성자 바인딩과 생략 — 소스를 열어 대조하지 않았다(글도 "(확인 필요)"로 적는다) | — | 확인하지 못함 |

문장 다듬기: 1줄(위 표의 것).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### java-spring/15-spring-test

본 것: `2-summary.md` 338줄(고치기 전) · `1-question.md` 226줄 · `3-answer.md` 380줄.

돌리지 못했다(Spring Boot 가 있어야 한다). 최소 예제의 이름 가림만 Spring 없이 같은 꼴로 만들어 돌렸다 — 다른 클래스의 `static String get(String, Object...)` 를 `import static …*` 로 들여온 클래스 안에 `void get()` 을 두고 그 안에서 `get("/items/{id}", 1L)` 을 부르면 `method get in class T cannot be applied to given types; required: no arguments; found: String,long` 으로 컴파일이 멈춘다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `1-question.md`:220 | 사실 | 「확인 방법」의 "네 클래스의 테스트 메서드 여덟 개" → "일곱 개" | 정답 코드의 `@Test` 는 `UserControllerTest` 셋 · `UserIntegrationTest` 하나 · `UserServiceTest` 둘 · `UserRepositoryTest` 하나로 일곱이다. 시작 코드도 일곱이다 | 고침 |
| `2-summary.md`:211 | 사실 | 최소 예제의 `void get() throws Exception {` → `void getItem() throws Exception {` | 테스트 메서드 이름이 `get` 이면 클래스 안의 그 메서드가 정적 import 한 `MockMvcRequestBuilders.get` 을 가려, 본문의 `get("/items/{id}", 1L)` 이 컴파일되지 않는다(위 실행). 같은 절의 불릿이 `get(...)` 을 정적 import 한다고 적는다 | 고침 |
| `2-summary.md`:333 ~ 334 | 낡음 | "Spring Boot 3.4 무렵부터 `@MockBean` 이 사용 중단(deprecated) 표시를 받고, Spring Framework 쪽의 `@MockitoBean` 이 대신하는 것으로 알려져 있다 (확인 필요)" → "`@MockBean` 은 Spring Boot 3.4.0 에서 사용 중단(deprecated) 표시를 받았고 4.0.0 에서 지워졌다. 대신 Spring Framework 6.2 의 `@MockitoBean`(…)을 쓴다" + 새 줄 "Spring Boot 4.0 에서는 테스트 지원 클래스의 패키지도 옮겨졌다 — `@WebMvcTest` 는 …, `@DataJpaTest` 는 …, `TestRestTemplate` 은 … 로 갔고, `TestRestTemplate` 을 주입받으려면 테스트 클래스에 `@AutoConfigureTestRestTemplate` 을 붙인다. 이 글의 예제와 import 는 Spring Boot 3.x 까지의 꼴이다" | Spring Boot 3.4.0 의 `MockBean`(`@Deprecated(since = "3.4.0", forRemoval = true)`) · 4.0.0 의 파일 목록(없음 · 옮겨진 경로) · 4.0.0 `TestRestTemplate` 의 Javadoc · `MockitoBean` 의 `@since 6.2` | 고침 |
| `2-summary.md` 전체 · `3-answer.md` 의 정답 코드 | 구조 | 글과 정답 코드가 `@MockBean` 과 Spring Boot 3.x 의 import 로 쓰여 있다. Spring Boot 4 기준으로 옮기려면 절의 제목(「어디서 틀리나 3. 단위 테스트에 `@MockBean` 을 쓴다」)과 질문 2 · 8 의 글까지 바뀐다 — 지금은 「더 들어가면」에 판을 밝히는 데서 멈췄다 | 위 출처 | 제안 |
| `2-summary.md`:260 ~ 261 · 337 | 확인하지 못함 | 쿼리 메서드가 1차 캐시가 있어도 SELECT 를 보내고, 같은 식별자의 엔티티가 캐시에 있으면 그 인스턴스를 돌려준다 — JPA 명세 · Hibernate 문서를 열지 않았고 돌리지도 못했다(글도 "(확인 필요)"로 적는다) | — | 확인하지 못함 |
| `2-summary.md`:334 ~ 335(고친 뒤 335 ~ 336) | 확인하지 못함 | 컨텍스트 캐시 · `RANDOM_PORT` 테스트의 `@Transactional` 이 서버 쪽을 되돌리지 못한다 — 출처를 열지 않았다 | — | 확인하지 못함 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): `@DataJpaTest` 의 트랜잭션 롤백과 내장 인메모리 DB · `@AutoConfigureTestDatabase` 로 바꾼다(3.4.0 · 4.0.0 의 Javadoc). 「어디서 틀리나 6」의 빠진 import 열 개와 쓰지 않는 import 둘은 정답 코드와 하나씩 맞춰 봤다 — 맞다.

줄 번호는 고친 뒤의 것이다. 정리 글에서 바뀐 줄은 5줄(더한 것 3 · 뺀 것 2)이다.

문장 다듬기: 없음.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### java-testing/04-junit5-nested

본 것: `2-summary.md` 310줄 · `1-question.md` 183줄 · `3-answer.md` 448줄.

돌려서 맞춰 본 것(JUnit Jupiter 5.11.4): 정답 코드와 원본 조각 모두 테스트 9개 통과 · 결과 트리가 「CustomStack 테스트 → 요소가 있을 때(→ 스택이 가득 찼을 때) / 빈 스택일 때」로 묶인다(가지와 테스트의 차례는 소스에 적힌 차례와 달랐다 — 글의 "순서에 기대지 않아야 한다"와 맞다) · 퀴즈 1(`setUp` → `pushElement` → `fillStack` → 테스트 · 테스트마다 바깥 인스턴스가 새로 만들어진다) · 퀴즈 3(`third second first`, 그 뒤 빈다) · 퀴즈 6(`static class WhenNotEmpty` 는 `non-static variable stack cannot be referenced from a static context` 12곳) · 퀴즈 7(최대 크기 4 면 `Expected java.lang.IllegalStateException to be thrown, but nothing was thrown` 하나만 실패, 나머지 8개 통과) · `@AfterEach` 는 안쪽이 먼저 · `@Nested` 안의 `static` `@BeforeAll` 은 JDK 21 에서 돌고, 같은 소스를 `--release 15` 로 컴파일하면 `Illegal static declaration in inner class` · 바깥 필드를 쓰지 않는 `static` 중첩 클래스에 `@Nested` 를 붙이면 5.11.4 는 알리지 않고 건너뛴다.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:305 | 사실 | "`@Nested` 클래스 안의 `@BeforeAll` · `@AfterAll` 은 `static` 메서드 제약 때문에 예전 JUnit 5 버전에서는 `@TestInstance(Lifecycle.PER_CLASS)` 없이 쓸 수 없었고, 최근 버전에서 완화되었다고 한다 (확인 필요)" → "`@BeforeAll` · `@AfterAll` 은 기본으로 `static` 메서드여야 한다. Java 15 까지는 내부 클래스에 `static` 메서드를 둘 수 없어서, `@Nested` 클래스 안에서는 `@TestInstance(Lifecycle.PER_CLASS)` 를 붙여야만 쓸 수 있었다. Java 16 부터는 내부 클래스에도 `static` 메서드를 둘 수 있어 이 제약이 없다 — JUnit 의 버전이 아니라 Java 의 버전에 달린 일이다" | JUnit 사용자 안내서 Nested Tests 의 NOTE · 위 실행(JDK 21 통과 · `--release 15` 컴파일 오류). 출처 대조에서 "`static` 멤버"를 "`static` 메서드"로 좁혔다 — 내부 클래스의 `static final int C = 1;` 은 `--release 15` 로도 컴파일된다. JUnit Jupiter 5.0.0 · 5.4.0 도 JDK 21 에서는 `@Nested` 안의 `static` `@BeforeAll` 을 돌려, JUnit 의 판에 달린 일이 아님을 확인했다 | 고침 |
| `2-summary.md`:5 · `3-answer.md` 의 "예상 (실행하지 않음 …)" 셋 · "실행 결과" · "실행 검증" 표 | 구조 | "실행하지 않음" 표기를 돌려 확인한 것으로 바꾸는 안 | 위 실행 | 제안 |
| `2-summary.md`:307 | 확인하지 못함 | `static` 중첩 클래스의 `@Nested` 를 "조용히 건너뛰는지, 오류로 알리는지는 버전에 따라 다르다" — 5.11.4 에서 건너뛰는 것만 봤고 다른 판은 돌리지 않았다 | 위 실행 | 확인하지 못함 |

"(확인 필요)" 가운데 확인된 것(글의 표기는 그대로 뒀다): `@AfterEach` 는 안쪽이 먼저 · 테스트마다 인스턴스를 새로 만든다(둘 다 위 실행) · `public` 이 아니어도 실행된다(사용자 안내서 · 정답 코드가 패키지 전용이다) · 같은 클래스 안 테스트의 차례는 "deterministic but intentionally nonobvious".

문장 다듬기: 없음. 그 밖에는 문제 없음.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 04 의 합과 다음 묶음에 알릴 것

- 합: 본 줄 5,145 · 사실 3 · 질문정답 0 · 낡음 3 · 이해 2 · 문장 1 · 구조 제안 6 · 확인하지 못함 4.
- 되풀이될 만한 결함의 꼴: ① 「확인 방법」의 테스트 · 줄의 수가 정답 코드와 어긋난다(여덟 ↔ 일곱) — `@Test` 를 세어 본다 ② 정리 글이 직접 쓴 최소 예제의 메서드 이름이 정적 import 한 이름과 겹친다(`get`) — 테스트 예제는 메서드 이름과 `import static` 을 맞춰 본다 ③ 「더 들어가면」의 "최근 버전에서 · ~ 무렵부터 · 알려져 있다"는 판 번호가 소스의 `@since` · `@deprecated` 한 줄이나 릴리스 노트 한 대목으로 갈린다 ④ "버전이 올라가며 풀렸다"는 서술이 라이브러리가 아니라 Java 의 판에 달린 일일 수 있다.
- Spring 주제는 Spring Boot 4.0.0(공식 저장소의 릴리스 날짜 2025-11-20)에서 테스트 지원 클래스의 패키지가 옮겨지고 `@MockBean` · `@SpyBean` 이 지워졌다(태그 `v4.0.0` 의 파일 목록에 두 파일이 없다) — 이 갈래의 다른 Spring 테스트 글도 3.x 의 import 로 쓰였을 수 있다. 옮겨진 자리는 공식 저장소의 태그 `v4.0.0` 파일 목록으로 본다.
- JUnit 은 콘솔 러너 한 파일로 저장소 밖에서 돌릴 수 있다 — 테스트 주제의 정답 코드와 "깨지는 변형"은 돌려서 맞춘다.
