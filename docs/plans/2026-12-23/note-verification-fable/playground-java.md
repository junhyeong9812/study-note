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
