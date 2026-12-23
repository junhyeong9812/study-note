# cs/language — 글 검증 기록

- 무엇을: `cs/language/` 의 주제를 다섯씩 묶어, 주제마다 세 파일(`2-summary.md` · `1-question.md` · `3-answer.md` — 이 영역의 첫 다섯 주제에는 `4-study.md` 가 없다)을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다.
- 어떻게: 사실은 1차 출처(명세 · 공식 문서 · 공식 저장소의 소스)를 직접 받아 글자 그대로 대조했고, 이 PC 에서 돌릴 수 있는 예(Python 3.12.3 · Node 18 · JDK 8 의 `jjs`)는 저장소 밖 임시 자리에서 돌려 보았다. Java 21 · Go · Docker 실험은 처음에는 읽어서만 대조했고, 출처 대조 때 JDK 21.0.5 로 일부를 돌렸다(묶음의 끝에 적음. 실험 기록의 수는 고치지 않았다).
- 남긴 것: 고친 것은 주제마다의 표에 앞 → 뒤와 근거를 적었다. 받아 둔 출처 원문은 저장소에 싣지 않았다. 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름은 바꾸지 않았다.

## 묶음 01 (2026-12-23) — 01 ~ 05

기준 `origin/main` = `a6b11ef7`. 검사기 기준 수(시작 전) 873 PASS / 0 FAIL.

### 01-compile-interpret-jit

본 것: `2-summary.md` 300줄 · `1-question.md` 18줄 · `3-answer.md` 90줄.

**본 것 · 문제 없음.** 대조한 것은 아래와 같다.

| 글의 자리 | 대조한 출처 | 결과 |
|---|---|---|
| 계층 컴파일 임계값(200 · 2000 · 60000 · 5000 · 40000 · `TieredStopAtLevel` 4) | OpenJDK jdk21u `compiler_globals.hpp` — `product(intx, Tier3InvocationThreshold, 200, …)` 등 | 같다 |
| "level 2가 level 3보다 약 30% 빠르다" | jdk21u `compilationPolicy.hpp` — "is generally faster than level 3 by about 30%" | 같다 |
| `%` = OSR · 코드 캐시 경고의 문구 틀 | jdk21u `compileTask.cpp`(`is_osr_method ? '%' : ' '`) · `codeCache.cpp`(`"%s is full. Compiler has been disabled."`) | 같다 |
| Python 3.12 `dis` 출력(`RESUME` · `LOAD_FAST` · `BINARY_OP 0 (+)` · 오프셋 10의 `RETURN_VALUE`) | Python 3.12.3 에서 다시 돌림 | 같다 |
| computed goto | CPython 3.12 `Python/ceval_macros.h` 의 `USE_COMPUTED_GOTOS` | 있다 |
| 닫힌 세계 가정 · `MissingReflectionRegistrationError` · `reachability-metadata.json` 의 자리 | GraalVM Reachability Metadata 문서(<https://www.graalvm.org/latest/reference-manual/native-image/metadata/>) — "all classes must be known at build time (the “closed-world assumption”)" · "extends java.lang.Error and should not be handled" · "META-INF/native-image/<groupId>/<artifactId>/" | 같다 |
| 실험 표의 수에서 계산한 배율(40~210배 · 2~15배) | 표의 수로 다시 계산(6.8/0.16 = 42.5 · 11.1/0.052 = 213 · 0.35/0.16 = 2.2 · 0.77/0.052 = 14.8) | 맞다 |
| `javap -c` 의 오프셋 | JDK 21 로 다시 돌리지 못함 — 명령의 길이로 따져 봄(`iload 5` 2바이트 · `iinc` 3바이트 · `goto` 3바이트 → 43바이트) | 앞뒤가 맞다 |

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 02-lexing-and-regular-languages

본 것: `2-summary.md` 280줄 · `1-question.md` 19줄 · `3-answer.md` 81줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:135 | 사실 | "Python·node는 n이 2 늘 때마다 약 3.2~4.4배다" → "Python은 잰 구간 전체에서, node는 n=18부터 … node의 n=14→18은 네 글자에 약 2배뿐이다(4.3~5.2ms → 9.0~10.4ms). V8은 정규식의 첫 실행을 느린 바이트코드 인터프리터로 돌리고 다음 실행부터 기계어로 컴파일한다(`--regexp-tier-up`, 기본 켜짐). 맨 먼저 잰 n=14만 인터프리터로 돌아 느렸던 것으로 **해석**한다" | 같은 글의 실험 표: node n=14 4.3~5.2ms · n=18 9.0~10.4ms → 네 글자에 2.0~2.1배(지수라면 약 16배). Python 은 n=14→18 이 15~16배라 문장이 맞는다. Node 18.19.1 로 n=14 부터 차례로 돌리면 첫 n=14 는 5.4ms, 같은 프로세스의 둘째 바퀴 n=14 는 0.67ms 로 지수 기울기 위에 있다. `--no-regexp-tier-up` 이면 첫 실행도 0.9ms, `--regexp-interpret-all` 이면 늘 7ms 안팎이다. n=1 의 첫 실행은 0.2ms 뿐이라 "나눔 시도와 상관없는 시간"(처음 고친 글의 해석)으로는 설명되지 않아 바로잡았다. 플래그는 node v22 의 V8 `flag-definitions.h` 에서도 기본 켜짐 · `regexp_tier_up_ticks` 1(<https://github.com/nodejs/node/blob/v22.x/deps/v8/src/flags/flag-definitions.h>). 판이 달라 수는 글에 옮기지 않음 | 고침 |
| `3-answer.md`:44 | 질문정답 | node 줄의 경향 "같은 기울기, …" → "n=18부터 같은 기울기(n=14→18은 약 2배뿐), …" | 위와 같다(정답의 표가 n=14 → n=24 를 "같은 기울기"로 묶으면 606/4.3 = 141배 = 2^7.1 로 Python 의 2^10.2 와 다르다) | 고침 |
| `2-summary.md`:239 ↔ `3-answer.md` 10번 | 질문정답 | "검증에는 `matches()`(또는 `^…$`와 `\z`)를 쓴다" → "검증에는 `matches()`를 쓴다. `find()`를 그대로 둘 거면 패턴을 `^…\z`로 앞뒤에 고정한다. 선택이 있으면 `^(?:a\|b)\z`처럼 묶는다(…)" | 정답 10번은 "`^…\z`로 고정"이라 적는데 정리 글은 `$` 와 `\z` 를 나란히 적어 뜻이 통하지 않았다. `java.util.regex` 로 돌려 봄(JDK 8 `jjs`): `^[0-9]+$` 는 `"12\n"` 에 `find()` 가 참, `^[0-9]+\z` 는 거짓(JDK 21.0.5 도 같다). 선택이 든 패턴은 그대로 감싸면 새어 나간다 — JDK 21.0.5 에서 `^cat\|dog\z` 는 `"catx"` 에 `find()` 가 참 | 고침 |

대조했고 맞은 것: JLS 21 §3.2("The longest possible translation is used at each step, even if the result does not ultimately make a correct program while another lexical translation would" · `a--b` 예 · "contextual keywords and adjacent > characters (§3.5)") · Cox 2007("regular expressions with backreferences are not regular expressions" · "the best known implementations require exponential search algorithms" · 절 제목 "Caching the NFA to build a DFA") · Cloudflare 2019-07-02 글(13:42 · 27 minutes · "The Lua WAF uses PCRE internally, and it uses backtracking for matching and has no mechanism to protect against a runaway expression" · `.*(?:.*=.*)` · "Switching to either the re2 or Rust regex engine") · jdk21u `Pattern.java`(`hasGroupRef` · `topClosureNodes` · `Loop.match` 의 `localsPos` · 주석 "Optimize the greedy Loop to prevent exponential backtracking, IF there is no group ref in this pattern") · jdk21u `String.java` 의 `split` 빠른 경로 주석 · Go 1.23 `regexp.go`("guaranteed to run in time linear in the size of the input") · jdk21u `globals.hpp`(`MaxJavaStackTraceDepth` 1024). Python 3.12.3 에서 원자 그룹 · 소유 수량자가 빠른 것, Node 18 에서 `l` 플래그와 역참조의 "Cannot be executed in linear time" 를 다시 보았다.

문장 다듬기 2줄 · 대표:
- `2-summary.md`:75 "입력 n글자면 상태 전이 n번. 표 하나 조회로 끝난다." → "입력이 n글자면 상태 전이도 n번이다. 전이 한 번은 표를 한 번 조회하면 끝난다."(앞의 꼴은 전체가 조회 한 번으로 끝난다고 읽힌다)
- `3-answer.md`:46 경향 칸의 "평평" → "늘지 않음"

다시 돌리지 못한 것: CPython 3.12.14 · node 22 · Go 1.23 · Java 21 의 실험 표(수는 그대로 두었다). 표의 "약 3.2~4.4배"의 위쪽 끝은 250/56 = 4.46 이라 엄밀히는 4.5 에 가깝지만, 범위를 어떻게 짝지었는지에 달린 값이라 고치지 않았다.

갈래별 수: 사실 1 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 03-parsing-grammars-ast

본 것: `2-summary.md` 264줄 · `1-question.md` 19줄 · `3-answer.md` 89줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:195 · 258 | 낡음 | "jackson-core 2.15·2.17 소스 모두 기본 최대 깊이는 `DEFAULT_MAX_DEPTH = 1000`이다." 뒤에 "(Jackson 3.0부터는 500으로 낮췄다 — jackson-core 3.x 소스 주석 "was 1000 in Jackson 2.x; lowered in 3.0")" 를 덧붙임 · 근거 목록에 "(3.x 브랜치는 500)" | jackson-core `3.x` 브랜치 `tools/jackson/core/StreamReadConstraints.java`: "Note: was {@code 1000} in Jackson 2.x; lowered in 3.0." · `DEFAULT_MAX_DEPTH = 500` · 같은 브랜치 `release-notes/VERSION`: "#1233: Lower default `maxNestingDepth` of `StreamReadConstraints` / `StreamWriteConstraints` to 500 in 3.0". 2.15 · 2.17 · 2.x 브랜치는 1000 그대로(<https://github.com/FasterXML/jackson-core>) | 고침 |
| `3-answer.md` 8번 · 10번 | 낡음 | "2.15·2.17 소스 기본 1000" → "2.15·2.17 소스 기본 1000 · 3.0부터 500" | 위와 같다 | 고침 |
| `2-summary.md`:85 | 이해 | "호출 스택이 1절의 "괄호를 세는 스택" 이다" → "호출 스택이 「해결하는 문제」에서 본 "괄호를 세는 스택" 이다" | 그 스택은 `## 해결하는 문제` 에 나온다. "1절"은 이 절이 든 `동작·원리` 의 `### 1. 문법을 적는 법` 으로 읽히는데 거기에는 스택이 없다 | 고침 |
| `2-summary.md`:231 | 이해 | "(…오른쪽 결합, 실험 7)" · "(…자기 호출, 실험 `StackOverflowError`)" → "실험에서 7이 나왔다" · "실험에서 `StackOverflowError`" | "실험 7"이 일곱째 실험으로 읽힌다(글에는 번호 붙은 실험이 없다 — 7은 실험 (B)의 결과 값) | 고침 |
| `2-summary.md`:239 | 이해 | "CPython `json`은 약 1만 단계에서, V8 `JSON.parse`는 100만 단계에서도 버텼다." → "CPython `json`은 약 1만 단계에서 멈췄고, V8 `JSON.parse`는 100만 단계에서도 버텼다." | 앞의 꼴은 CPython 도 "버텼다"에 걸려 뜻이 뒤집힌다(실험: 9,997 까지 ok · 그 위는 `RecursionError`) | 고침 |
| `2-summary.md`:261 | 이해 | 실험 목록 "한계 이분 탐색 3회" → "5회(집필 3 + 점검 2)" | 같은 글 145줄 "집필 3회 + 점검 2회, 모두 같은 값" · 정답 5번 "5회 같은 값" 과 어긋났다 | 고침 |

대조했고 맞은 것: RFC 9112 §6.3("the Transfer-Encoding overrides the Content-Length. Such a message might indicate an attempt to perform request smuggling … and ought to be handled as an error") · RFC 8259 §4("the behavior of software that receives such an object is unpredictable") · §9("may set limits on the size of texts … the maximum depth of nesting") · CPython 3.12 `Include/cpython/pystate.h`(`C_RECURSION_LIMIT 10000` — 비디버그 · WASI · s390x · Windows · ASan 이 아닌 경우) · `Modules/_json.c`(`_Py_EnterRecursiveCall(" while decoding a JSON array "`) · PEP 617 "Left recursion"("PEG parsers normally do not support left recursion but we have implemented a technique … using the memoization cache … indirect left-recursion") · Clang "Introduction to the Clang AST"(`ParenExpr`) · JDK 21 `java` 도구 문서("Linux/x64: 1024 KB") · jackson-core 2.15 · 2.17 의 깊이 초과 메시지 둘 · `JsonParser.java`(`STRICT_DUPLICATE_DETECTION(false)` · `@since 2.3` · "adds 20-30% to execution time for basic parsing"). Python 3.12.3 에서 `ast.dump` 둘 · `json.loads` 이분 탐색(9,997) · `parse_qs` · `parse_qsl` · 중복 키, Node 18 에서 `URLSearchParams` · `JSON.parse` 100만 단계를 다시 보았고 글과 같았다.

문장 다듬기 2줄 · 대표:
- `2-summary.md`:169 "Transfer-Encoding이 Content-Length를 이긴다" → "Transfer-Encoding이 Content-Length보다 우선한다"(원문 "overrides")
- `3-answer.md` 9번 "TE가 이기고" → "TE가 우선하고"

다시 돌리지 못한 것: Java 21 의 깊이별 표와 한계 약 1,660단계.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 4 · 문장 2 · 구조 제안 0 · 확인하지 못함 0.

### 04-semantic-analysis-and-scopes

본 것: `2-summary.md` 240줄 · `1-question.md` 19줄 · `3-answer.md` 78줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:103 | 구조 | 절 제목 "실험: 스코프 체인 모형과 네 런타임의 경계" — 실험에 쓴 런타임은 셋(Temurin 21 · node 22 · CPython 3.12)이고 넷인 것은 실험의 수((1) ~ (4))다. "…세 런타임의 경계"나 "…언어마다의 경계"가 맞다 | 같은 절의 환경 줄과 실험 목록. 제목이라 고치지 않았다(절의 식별자가 제목에서 나온다) | 제안 |

대조했고 맞은 것: JLS 21 §6.4("It is a compile-time error if the name of a local variable v is used to declare a new variable within the scope of v, unless the new variable is declared within a class or interface declaration appearing within the scope of v") · §15.27.2("must either be final or effectively final" · "whose capture would likely introduce concurrency problems") · ECMAScript 2024 의 절 번호(14.7.4.4 CreatePerIterationEnvironment) · Python 3.12 실행 모델 §4.2.2("If a name binding operation occurs anywhere within a code block, all uses of the name within the block are treated as references to the current block" · "UnboundLocalError is a subclass of NameError"). Python 3.12.3 에서 `symtable` 세 줄 · `dis(inner)` · `UnboundLocalError` 의 글 · 늦은 바인딩 둘 · `LOAD_FAST_CHECK`, Node 18 에서 `var` · `let` · TDZ · 호이스팅 출력을 다시 보았고 글과 같았다.

문장 다듬기 2줄:
- `2-summary.md`:161 "이미 갈려 있다" → "이미 나뉘어 있다"
- `2-summary.md`:218 "늦게 바뀐 값을 본다" → "나중에 바뀐 값을 본다"

다시 돌리지 못한 것: Java 21 의 컴파일 오류 글과 `Scopes.java` 출력.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 구조 제안 1 · 확인하지 못함 0.

### 05-type-systems

본 것: `2-summary.md` 310줄 · `1-question.md` 18줄 · `3-answer.md` 77줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:256 | 이해 | "실행 중 맵이 담긴 리스트(시나리오 위 적용 3)" → "…(위 「적용」의 3번)" | 가리키는 곳은 `## 적용` 의 3번(역직렬화한 컬렉션의 CCE)인데 낱말의 차례가 깨져 있었다 | 고침 |

대조했고 맞은 것: TypeScript 핸드북("Type compatibility in TypeScript is based on structural subtyping.") · tsconfig `strictFunctionTypes`(메서드 · 생성자 선언에서 온 것은 빼고 적용) · Go 명세 "Implementing an interface" · Microsoft 문서 두 인용("reflection can query it at run time and both its actual type and its type parameter can be ascertained" · "you cannot implicitly convert `List<String>` to `List<Object>`") · Oracle 튜토리얼 "Wildcard Guidelines"("not a strict guarantee" · "You can add null." · "You can invoke clear.") · JLS 21 §14.4.1("the upward projection of T with respect to all synthetic type variables") · §4.12.2(heap pollution) · §10.5 · TAPL 목차(1.1 · 1.2 · 15 Subtyping · 22 Type Reconstruction). 타입 추론의 방정식(②③)과 실험 D 의 결과 타입은 손으로 다시 풀어 맞았다.

문장 다듬기 1줄:
- `2-summary.md`:269 "의도와 반대로 갈린다" → "의도와 반대쪽 분기로 간다"

다시 돌리지 못한 것: Java 21 · Go 실험(B · C)과 gcc 경고 글(읽어서 대조).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 01 의 합과 검사

- 합: 사실 1 · 질문정답 2 · 낡음 2 · 이해 5 · 문장 7 · 구조 제안 1 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 10 · 10 · 10 · 9)와 정답 제목 수가 앞과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기 요청 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과.

### 출처 대조 (묶음 01)

- 사실 · 질문정답 · 낡음으로 고친 다섯 줄을 출처와 실행으로 다시 대조했다. 바로잡은 것은 둘이다(둘 다 02 의 표에 반영): node n=14 가 느린 까닭의 해석, `^…\z` 로 고정할 때 선택(`|`)을 묶는 조건.
- Jackson: 태그 `jackson-core-3.0.0` · `3.1.0` 은 `DEFAULT_MAX_DEPTH = 500`, 2.15 · 2.17 브랜치와 태그 `2.20.0` 은 1000. RFC 9112 §6.3 의 "overrides" 도 원문과 같다.
- JDK 21.0.5 로 돌려 본 것: `(a+)+$` 는 n=14 ~ 30 에서 늘지 않음 · `8-3-2` 는 반복문 3, 오른쪽 재귀 7 · 작은 재귀 하강 파서는 1,000단계 통과, 5,000단계 `StackOverflowError` · `instanceof List<String>`(`Object` 에서) · `new T[1]` · `T.class` 는 컴파일 오류. gcc 의 `-Wsign-compare` 경고와 `n < sizeof(buf)` 가 거짓이 되는 것도 글과 같다.

### 다른 영역에 알릴 것

- `cs/algorithm/03-recursion`(`2-summary.md` · `3-answer.md`)도 Jackson 의 `maxNestingDepth` 기본값을 1000 으로 적는다(2.15+ 로 한정해 적어 틀리지는 않다). Jackson 3.0 부터 500 이라는 한 줄이 거기에도 필요한지 그 영역에서 본다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 출처와 실험이 꼼꼼해 사실의 틀림이 드물다. 걸리는 꼴은 (1) 실험 표 아래 "관찰" · 정답의 요약이 표의 일부 구간에서만 맞는 것 (2) 글 안의 가리킴말("1절" · "실험 7" · "시나리오 위 적용 3" · 실험 목록의 횟수) (3) 라이브러리의 큰 판이 오르며 바뀐 기본값(Jackson 3.0)이다.
- Python 3.12 · Node 의 실험은 이 PC 에서 다시 돌릴 수 있다. Java 는 기본 `java` 가 JDK 8 이지만 SDKMAN 으로 깐 JDK 17 · 21 · 25 가 있어 `javac` 까지 돌릴 수 있다.
- 낱말 표에 걸리는 말은 "갈린다 · 갈려 있다" · "이긴다" · "평평" 이 주제마다 한두 곳씩 나온다 — 문맥을 읽고 한 곳씩 고친다.

## 묶음 02 (2026-12-23) — 06 ~ 10

기준 `origin/main` = `a6b11ef7`(앞 묶음의 끝 `6466c634` 위에서 시작). 검사기 기준 수(시작 전) 873 PASS / 0 FAIL. 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 돌려 본 것은 Python 3.12.3 · Node 18.19.1 · JDK 21.0.5(SDKMAN) · gcc 13 · Go 1.27.1 · rustc 1.92.0 이다(글의 실험 기록은 그때의 판으로 돌린 것이라 수를 고치지 않았다).

### 06-values-references-passing

본 것: `2-summary.md` 288줄 · `1-question.md` 18줄 · `3-answer.md` 77줄.

**본 것 · 문제 없음.** 대조한 것은 아래와 같다.

| 글의 자리 | 대조한 출처 | 결과 |
|---|---|---|
| JLS 5.1.7 의 박싱 범위 | JLS SE 21 §5.1.7(<https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html>) — "an integer in the range -128 to 127 inclusive, then let a and b be the results of any two boxing conversions of p. It is always the case that a == b." | 같다 |
| `Integer.valueOf` 의 보장 | Java SE 21 API — "This method will always cache values in the range -128 to 127, inclusive, and may cache other values outside of this range." | 같다 |
| `AutoBoxCacheMax` 기본 128 · `Integer` 캐시만 | jdk21u `c2_globals.hpp` — `product(intx, AutoBoxCacheMax, 128, "Sets max value cached by the java.lang.Integer autobox cache")`. JDK 21.0.5 로 돌림: 기본 `127==` 참 · `128==` 거짓, `-XX:AutoBoxCacheMax=1000` 이면 `Integer` 128 은 참 · `Long` 128 은 그대로 거짓 | 같다 |
| `List.copyOf` 의 Implementation Note | Java SE 21 API `List.copyOf` — "If the given Collection is an unmodifiable List, calling copyOf will generally not create a copy." JDK 21.0.5: `List.copyOf(c) == c` 참 | 같다 |
| 기본 인자는 한 번 평가 | Python 3.12 레퍼런스 8.7 — "Default parameter values are evaluated from left to right when the function definition is executed." Python 3.12.3 으로 `__defaults__` 누적 재현 | 같다 |
| `deepcopy` 가 함수 · 클래스를 그대로 돌려줌 · 순환 처리 | Python 3.12 `copy` 문서 — "It does "copy" functions and classes (shallow and deeply), by returning the original object unchanged". 3.12.3 으로 재현(`deepcopy(f) is f` · 순환 사본) | 같다 |
| `_Py_IMMORTAL_REFCNT` = `UINT_MAX`(64비트) | CPython 3.12 `Include/object.h` | 같다 |
| PEP 683 의 "other possibilities" | PEP 683 원문 — 절 이름 "other possibilities" 아래 "mark every interned string as immortal" | 같다 |
| 3.12.7 gh-113993 의 두 항목이 어긋남 | Python 3.12 변경 기록의 "Python 3.12.7 final" 절 — Core: "Strings interned with the C function PyUnicode_InternInPlace() are still immortal." · C API: "PyUnicode_InternInPlace() no longer prevents its argument from being garbage collected." · 3.12 C API 문서: "Note that interned strings are not “immortal”." | 같다 |
| 3.12.3 의 `getrefcount` 값 | Python 3.12.3 으로 돌림: `None` · 5 · `"a"*1000` · `"abcde"` 모두 4294967295, 실행 중 만든 문자열 2(`==` 참 · `is` 거짓) | 같다(3.12.14 는 돌리지 못함) |
| `Number::sameValue` 의 절 번호와 문장 · JS 원시값 일곱 | ECMAScript 2024 6.1.6.1.14 · 6.1. Node 18 로 `NaN === NaN` 거짓 · `Object.is(NaN, NaN)` 참 · `Object.is(+0, -0)` 거짓 재현 | 같다 |
| JSON 왕복 · 구조화 복제의 한계(정답 8번) | MDN `JSON.stringify` — "{{jsxref("Map")}}, {{jsxref("Set")}}, etc. will become `"{}"`" · "undefined, Function, and Symbol values are not valid JSON values" · MDN 구조화 복제 — "The prototype chain is not walked or duplicated." Node 18 로 재현(`{"m":{},"d":1}` · `DataCloneError` · 사본 `instanceof A` 거짓) | 같다 |

정답 8번의 `Map` · `undefined` · 프로토타입 이야기는 정리 글에 없는 덧붙임이지만, 질문이 묻는 고갱이(`Date` 가 문자열로 · 함수는 `DataCloneError`)는 정리 글에 있어 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 07-scope-closures-first-class-functions

본 것: `2-summary.md` 284줄 · `1-question.md` 17줄 · `3-answer.md` 65줄.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:167 | 낡음 | "(V8 문서 "Scopes and ScopeInfos": …)" → "(V8 저장소 문서 `docs/runtime/scopes-and-scope-infos.md` — 처음 제목은 "Scopes and ScopeInfos in V8"이었고 2026-11 개정 뒤로는 "Scopes, Contexts, `ScopeInfo`, and `ContextCell`"이다: …)" | v8/v8 저장소의 그 파일은 커밋 셋을 거쳤다(2026-04-17 첫 판 · 2026-11-16 "[docs] Overhaul V8 internals docs and add holes guide" · 2026-11-27). 첫 판의 첫 줄은 "# Scopes and ScopeInfos in V8", 지금 판은 "# Scopes, Contexts, `ScopeInfo`, and `ContextCell`"(<https://github.com/v8/v8/blob/main/docs/runtime/scopes-and-scope-infos.md>). 글이 적은 제목으로는 지금 문서를 찾을 수 없고 v8.dev/docs 목록에도 없어 경로를 함께 적었다. 글이 기대는 내용은 지금 판에도 있다 — "If a variable is referenced by an inner function …, V8 allocates it inside a heap object called a **`Context`**" · `FunctionContext` · `BlockContext` | 고침 |

대조했고 맞은 것: Go 명세 "For statements"("Each iteration has its own separate declared variable (or variables) [Go 1.22].") · Go 1.22 릴리스 노트("In Go 1.22, each iteration of the loop creates new variables, to avoid accidental sharing bugs.") · Go 블로그("the new semantics will only apply in packages contained in modules that declare go 1.22 or later in their go.mod files") · JLS 21 §15.27.2 의 인용 · JDK 18 릴리스 노트("Prior to JDK 18, when javac compiles an inner class it always generates a private synthetic field with a name starting with this$ …" · "Note that the form of the inner class constructor is not affected by this change." · "Subclasses of java.io.Serializable are not affected by this change.") · `LambdaMetafactory` API 의 세 단계(Linkage · Capture · Invocation) · ECMAScript 2024 9.1 · Python FAQ 의 질문 제목. 돌려 본 것: Node 18 `var: 3,3,3` · `let: 0,1,2`, Python 3.12.3 `[2, 2, 2]` · `[0, 1, 2]` · 셀 `1` · `co_freevars ('x',)`, JDK 21.0.5 로 람다의 캡처 필드(`this` 를 쓰는 람다 `arg$1` · 안 쓰는 람다 없음 · `int` 캡처 `arg$1`) · `javap` 의 `invokedynamic` 서명 셋과 합성 메서드 셋 · `Anon$1` 에 `this$0` 없음 · `Anon$2` 에 있음 · effectively final 오류 글.

다시 돌리지 못한 것: 실험 C(node 22 의 `heapUsed` 152.6 MiB) · 실험 D(경쟁의 수) — 읽어서 대조했다(9라운드 = 8 + 1 · 12라운드 = 3 + 9).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 08-error-handling-models

본 것: `2-summary.md` 281줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:147 | 낡음 | "Python·JS도 같다. … (예외 없음)." 뒤에 "Python은 3.14부터 `finally`를 벗어나는 `return`·`break`·`continue`에 컴파일러가 `SyntaxWarning`을 낸다(PEP 765, Python 3.14 "What's New" — 3.14로 돌려 보지는 않았다)."를 덧붙임 | PEP 765(Status: Final · Python-Version: 3.14 — <https://peps.python.org/pep-0765/>) · Python 3.14 What's New "PEP 765: Control flow in finally blocks" — "The compiler now emits a SyntaxWarning when a return, break, or continue statement have the effect of leaving a finally block." 바로 위 줄이 javac 의 경고가 기본으로 꺼져 있다고 적는데, Python 쪽은 3.14 부터 기본으로 경고가 나므로 "같다"만 남기면 지금 판과 어긋난다. 반환값이 1 인 것은 그대로다(경고일 뿐 오류가 아니다) | 고침 |
| `3-answer.md`:62(7번) | 이해 | "`-XX:-OmitStackTraceInFastThrow`를 켜고 재기동한다" → "…를 주고 재기동한다(`-`가 붙었으므로 생략을 끄는 것이다)" | `-XX:-` 는 옵션을 끄는 꼴이라 "켜고"가 뜻을 뒤집는다. 정리 글 195줄은 "`-XX:-OmitStackTraceInFastThrow`로 재기동"이라 적는다. JDK 21.0.5 로 돌림: 기본은 수천 번 뒤부터 스택 0줄 · `message=null`, 이 옵션을 주면 20만 번 모두 스택 있음 | 고침 |
| `2-summary.md`:97 · 133 | 구조 | 실험의 차례가 A → C → B → D 다. 95줄이 "위 바이트코드는 실험 B의 실제 `javap -c` 출력"이라고 아직 나오지 않은 실험을 가리킨다. 안: 「4. `finally`가 예외를 지운다」와 실험 B 를 「3. 검사 예외」 앞으로 옮기거나, 실험 이름을 나오는 차례대로 다시 붙인다 | 절의 제목과 차례에 학습 기록이 붙어 있어 고치지 않았다 | 제안 |

대조했고 맞은 것: JLS 21 §11.1.1("The unchecked exception classes are the run-time exception classes and the error classes.") · §14.20.2("… (and the throw of value V is discarded and forgotten)") · JVMS 21 §2.10("its frame is popped" · "the execution of the thread in which the exception was thrown is terminated" · "The order in which the exception handlers of a method are searched for a match is important.") · jdk21u `globals.hpp`(`product(bool, OmitStackTraceInFastThrow, true, "Omit backtraces for some 'hot' exceptions in optimized code")`) · Go 블로그("Go code uses error values to indicate an abnormal state.") · Rust std `result` 문서의 절 "Results must be used" · Rust Reference "Panic"(unwind · abort 두 처리기) · Node 22 `process` 문서('uncaughtException' — "By default, Node.js handles such exceptions by printing the stack trace to stderr and exiting with code 1") · Python 3.12 실행 모델 4.3("the interpreter terminates execution of the program"). 돌려 본 것: gcc 13 으로 `atoi("12a")` 12 · `atoi("abc")` 0 · `strtol("abc")` 소비 0글자 · 큰 수 `9223372036854775807` 과 `ERANGE`, Go 1.27.1(`go.mod` 의 `go 1.23`)로 `vet exit=0` · `n = 0` · 에러 글 · panic 글, JDK 21.0.5 로 `handled` 의 예외 테이블(`0 4 5 Class java/lang/NumberFormatException`) · `swallow() = 1` · `overwrite() = 1` · `-Xlint:finally` 없이는 경고 없음 · 있으면 "[finally] finally clause cannot complete normally", Python 3.12.3 · Node 18 로 `finally` 안 `return` 이 1. 정답 4번의 "약 20배"는 표의 수(608~732 ÷ 29~36 = 17~25)로 맞다.

다시 돌리지 못한 것: 실험 C(비용 표) — 읽어서 대조했다. 실험 D 의 "약 5천 번"은 이 PC 의 JDK 21.0.5 에서 8,555번째였다(JIT 시점에 달린 값이라 글의 수를 고치지 않았다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 09-memory-management-models

본 것: `2-summary.md` 380줄 · `1-question.md` 19줄 · `3-answer.md` 68줄.

사실 · 질문정답 · 낡음 · 이해로 고칠 것은 없었다.

문장 다듬기 1줄:
- `2-summary.md`:291 "해제 직후 포인터를 `NULL`로 두면 그 변수의 재사용이 흔한 플랫폼(Linux 등)에서는 대개 즉시 크래시(null 역참조)로 드러나 …" → "해제 직후 포인터를 `NULL`로 둔다. 그러면 그 변수를 다시 썼을 때 흔한 플랫폼(Linux 등)에서는 대개 즉시 크래시(null 역참조)로 드러나 …"(앞의 꼴은 "재사용이 흔한 플랫폼"으로 읽힌다. 한정어 "대개"와 뒤의 UB 단서는 그대로다)

대조했고 맞은 것: Python 3.12 `gc` 문서("Since the collector supplements the reference counting already used in Python" · "classifies objects into three generations" · "The free lists maintained for a number of built-in types are cleared whenever a full collection …") · `sys.getrefcount` 문서("do not rely on the returned value to be accurate, other than a value of 0 or 1") · C API("Changed in version 3.12: Immortal objects are not modified.") · PEP 703("a switch from plain non-atomic reference counting to biased reference counting") · JVMS 21 §2.5.3("objects are never explicitly deallocated") · Java SE 21 `System.gc`("suggests that the Java Virtual Machine expend effort" · "has made a best effort") · JEP 421(Release 18 · "Deprecate finalization for removal in a future release") · MDN `FinalizationRegistry`("A conforming JavaScript implementation, even one that does garbage collection, is not required to call cleanup callbacks.") · google/sanitizers 위키(`quarantine_size_mb` "256 (16 on iOS or Android)") · Rust 책 4.1 의 소유권 규칙 셋 · 15.6("Preventing memory leaks entirely is not one of Rust’s guarantees, meaning memory leaks are memory safe in Rust.") · 20.1 "Unsafe Rust" · Rust Reference "Destructors"("dropped in reverse order of declaration" · 절 "Not running destructors") · 오류 색인 E0382("A variable was used after its contents have been moved elsewhere.") · JLS 21 §14.20.3("Resources are closed in the reverse order from that in which they were initialized.") · GC 핸드북 2판의 목차(1.1 · 1.2 · 5.5 — 공식 사이트가 이 PC 에서 열리지 않아 Wayback Machine 에 남은 같은 주소의 사본으로 보았다). 돌려 본 것: Python 3.12.3 으로 실험 1(20MB 남음 → `gc.collect()` 2,000 → 0.0MB · 임계값 `(700, 10, 10)`) · 불멸 값(`sys.intern` 한 실행 중 문자열 4294967295), JDK 21.0.5 로 실험 2(`System.gc()` 뒤 `false`), gcc 13 으로 실험 3(구조체 20바이트 · `same=1` · `user_002 balance=999` · `-Wall` 의 `-Wuse-after-free` 경고 · ASan 의 `heap-use-after-free` 와 exit 1), rustc 1.92.0 으로 그림의 코드가 `error[E0382]` 로 거부됨.

다시 돌리지 못한 것: CPython 3.12.14 의 값(`4` · `1` · 2,011) · 310줄의 "실험 1에서 2604"(`gc.get_count()` 의 0세대 값 — 3.12.3 에서는 2,098 이었다. 판과 스크립트의 나머지 줄에 달린 값이라 고치지 않았다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 10-garbage-collection

본 것: `2-summary.md` 302줄 · `1-question.md` 19줄 · `3-answer.md` 77줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:156 | 사실 | "`GC(15) Pause Young …` = 15번째 수집" → "= 번호 15인 수집(번호는 0부터 매기므로 16번째)" | jdk21u `src/hotspot/share/gc/shared/gcId.cpp` — `uint GCId::_next_id = 0;` · `uint GCId::create() { return _next_id++; }`. 첫 수집이 `GC(0)` 이다 | 고침 |
| `2-summary.md`:135 | 낡음 | "이후 버전에서 기본값이 바뀌었다(JEP 474)." → "이후 버전에서 기본값이 바뀌었다: JDK 23부터 세대형이 기본이고(JEP 474), JDK 24에서 비세대형이 없어졌다(JEP 490). `ZGenerational` 옵션은 JDK 24·25에서는 경고만 내고 무시되지만(JDK 25.0.1: "Ignoring option ZGenerational; support was removed in 24.0"), JDK 26부터는 옵션 자체가 없어져 그대로 두면 JVM이 뜨지 않는다(JDK 26.0.2.1: "Unrecognized VM option 'ZGenerational'")." | JEP 474(Release 23 — "Switch the default mode of the Z Garbage Collector (ZGC) to the generational mode.") · JEP 490(Release 24 — "Remove the non-generational mode by obsoleting the ZGenerational option …", <https://openjdk.org/jeps/490>). JEP 490 은 "The option will expire in a future release, at which point it will not be recognized by the HotSpot JVM, which will refuse to start."라고도 적고, JDK 26 에서 그렇게 됐다(openjdk/jdk 커밋 `d8515f084d` "8369983: Remove expired ZGC flags for JDK 26"). `-XX:+UseZGC -XX:+ZGenerational` 을 JDK 25.0.1 에 주면 경고 뒤 뜨고, 26.0.2.1 에 주면 "Unrecognized VM option"과 함께 종료 코드 1 이다. 글의 표가 "JDK 21은 `-XX:+ZGenerational`"이라 권하므로 뒤 판에서 어떻게 되는지를 적었다 | 고침 |
| `2-summary.md`:14 | 이해 | "세 질문에 대한 답을 차례로 본다" → "네 질문에 대한 답을 차례로 본다" | 바로 뒤에 넷을 늘어놓는다(무엇을 지우나 · 빈칸을 어떻게 모으나 · 어떻게 덜 훑나 · 어떻게 덜 멈추나) — `동작·원리` 의 1 ~ 4절과 하나씩 맞는다 | 고침 |
| `2-summary.md`:87 | 이해 | "동시에 하려면 장벽(barrier)이 필요하다(5절)" → "(4절)" | 장벽은 「4. 동시 GC」에 나온다. 5절은 「HotSpot 수집기 지도」다 | 고침 |
| `2-summary.md`:123 | 이해 | "이 경쟁이 앱 지연으로 보인다(실험 1의 ZGC)" → "… 보일 수 있다(실험 1의 ZGC — 거기서도 해석으로 적었다)" | 같은 글의 실험 1(159줄)과 장애 5(263줄) · 정답 5번은 "가능성이 있다는 해석" · "CPU 사용을 따로 재지 않았고 … 배제하지 못한다"라고 적는다. 123줄만 단정이었다 | 고침 |
| `2-summary.md`:214 | 이해 | "수집기를 지연형(G1 → ZGC)으로 바꾸거나" → "수집기를 지연형(멈춤 시간을 줄이는 데 맞춘 수집기 — G1 → ZGC)으로 바꾸거나" | "지연형"이 풀이 없이 처음 나온다(늦추는 수집기로 읽힐 수 있다). 제목(260줄)과 정답 8번의 같은 낱말은 그대로 두었다 | 고침 |
| `2-summary.md`:223 | 구조 | 실험 2 가 `장애 시나리오와 대처` 안, 장애 2 와 3 사이에 있다. 26줄("아래 실험 2") · 180줄 · 219줄이 먼저 가리킨다. 안: 실험 2 를 `동작·원리` 의 실험 1 뒤로 옮긴다 | 절의 차례라 고치지 않았다 | 제안 |

문장 다듬기 3줄:
- `2-summary.md`:221 "오르는지(누수) 평평한지(힙 부족)를 가르고" → "오르는지(누수) 그대로인지(힙 부족)를 가르고"
- `2-summary.md`:273 "힙 부족(평평하다)인지는" → "힙 부족(그대로다)인지는"
- `3-answer.md`:47(5번) "회차마다 값이 2배 가까이 갈려 범위로 읽는다" → "… 2배 가까이 달라져 범위로 읽는다"

대조했고 맞은 것: JEP 439("The weak generational hypothesis states that young objects tend to die young, while old objects tend to stick around." · "Generational ZGC also uses store barriers") · Java SE 21 `java.lang.ref` 패키지 문서의 두 인용 · JDK 21 GC 튜닝 가이드(Ergonomics — "The VM considers machines as server-class if the VM detects two or more processors and physical memory larger than or equal to 1792 MB." · G1 — "G1 logically partitions the heap into cards, by default 512 byte sized areas. Remembered set entries are compressed indexes of these cards." · SATB · G1 Tuning — "-XX:+ExplicitGCInvokesConcurrent or let the VM completely ignore them by setting -XX:+DisableExplicitGC. External tools may still force Full GCs") · JDK 21 문제 해결 가이드("that could be a strong indication of a memory leak" · `GC overhead limit exceeded` 의 원인과 "Action: Increase the heap size.") · JDK 21 `java` 문서("providing max pause times of a few milliseconds" · "more than 98% of the total time is spent on garbage collection and less than 2% of the heap is recovered") · jdk21u 소스(`g1CollectedHeap.cpp` 의 `update_gc_overhead_counter` 와 로그 "GC Overhead Limit exceeded too often (%zu)." · `gc_globals.hpp` 의 `GCTimeLimit` 98 · `GCHeapFreeLimit` 2 · `GCOverheadLimitThreshold` 5 · `g1BarrierSet.hpp` 의 주석 · `zPageAllocator.cpp` 의 "Allocation Stall" · `os.cpp` 의 `is_server_class_machine`) · GC 핸드북 2판의 목차(2.2 · 2.4 · 3장 · 4장 · 9.3 · 9.8 · 11.8 의 "Cards and card tables" · 15장의 "The strong and weak tricolour invariants" · 16.5 Garbage-First · 17.5 아래의 ZGC — Wayback Machine 사본). 돌려 본 것: JDK 21.0.5 `-XX:+PrintFlagsFinal`(`MaxTenuringThreshold` 15 · `GCCardSizeInBytes` 512 · `MaxGCPauseMillis` 200 · `ZGenerational` false), Node 18 `--expose-gc` 로 `Set` 의 `a` 살아 있음 · `WeakSet` 의 `b` 회수됨. 정답 5번 · 6번 · 10번의 수는 정리 글의 표 · 출력과 같다.

다시 돌리지 못한 것: 실험 1(수집기 넷의 표) · 실험 2(OOM 까지의 시간과 Full GC 횟수) — 읽어서 대조했다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 4 · 문장 3 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 02 의 합과 검사

- 합: 사실 1 · 질문정답 0 · 낡음 3 · 이해 5 · 문장 4 · 구조 제안 2 · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 8 · 9 · 10 · 10)와 정답 제목 수가 앞과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 동기 요청 스크립트 테스트 35개는 마지막에 돌렸을 때 OK 였다 — 그 앞의 몇 번은 `MainOverHttpTest` 의 둘(기다린 시간의 목록을 보는 테스트)이 실패했는데, 이 묶음의 변경을 치워 둔 상태에서도 똑같이 실패했고 글 파일과 닿지 않는 테스트다(기대한 60초 대기 사이에 0.001 ~ 0.05초의 대기가 섞였다 — 다른 작업이 함께 돌던 때였고 원인을 끝까지 따지지는 않았다).

### 출처 대조 (묶음 02)

- 사실 · 낡음으로 고친 네 줄을 출처와 실행으로 다시 대조했다. 바로잡은 것은 하나다(10 의 표에 반영): `ZGenerational` 이 "JDK 24에서 … 무시된다"는 24 · 25 에서만 맞고, JDK 26 부터는 JVM 이 뜨지 않는다.
- 맞은 것: V8 저장소 문서의 커밋 셋과 제목 둘 · Python 3.14 What's New 의 PEP 765 절(3.14 로 돌려 보지는 않았다) · `gcId.cpp` 의 `_next_id = 0` 과 JDK 21.0.5 로그의 첫 줄 `GC(0)`.
- 이해 · 문장으로 고친 아홉 줄은 전부 읽었고 뜻 · 수치 · 한정어가 그대로다. `-XX:-OmitStackTraceInFastThrow` 는 JDK 21.0.5 로 다시 돌려 20만 번 모두 스택이 있음을 보았다.

### 다른 영역에 알릴 것 (묶음 02)

- `languages/python/syntax/25-exceptions-and-finally` 는 `finally` 안 `return` 을 다루는데 Python 3.14 의 `SyntaxWarning`(PEP 765)을 적지 않는다. 그 영역에서 본다.
- `history/java/java-21` · `java-23` · `java-24` 가 `ZGenerational` 을 적는다. 이번에 읽지는 않았다 — 같은 사실(JEP 474 · 490, JDK 26 부터는 옵션을 주면 JVM 이 뜨지 않음)이 있는 자리로만 적어 둔다.
- `scripts/sync/tests` 의 `MainOverHttpTest` 두 테스트가 이 PC 에서 돌릴 때마다 결과가 달랐다(실패 넷 뒤 통과 — 글과 무관 · 변경을 치워도 같다 · 원인은 따지지 않았다).

### 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- 06 ~ 10 도 사실의 틀림은 거의 없었다. 걸린 꼴은 (1) 절 번호를 가리키는 말("5절")과 세는 말("세 질문")이 본문과 어긋남 (2) 실험이 해석으로 남긴 것을 다른 절이 단정으로 옮김 (3) 글이 적은 뒤에 바뀐 바깥 사실 — 문서의 제목(V8 저장소 문서) · 뒤 판의 기본값(ZGC 의 JEP 474 → 490) · 새 판의 경고(Python 3.14 PEP 765) (4) `-XX:-옵션` 을 "켠다"고 적은 말이다.
- 11 ~ 15 는 10 의 실험 · 옵션을 이어받는다(`-XX:+ZGenerational` · `GC(n)` 로그 읽기 · `OmitStackTraceInFastThrow`). 같은 문장이 있으면 10 · 08 에서 고친 꼴과 맞춘다.
- gchandbook.org 는 이 PC 에서 열리지 않는다 — Wayback Machine 의 사본(`web.archive.org/web/2026id_/…` — gzip 으로 온다)으로 목차를 볼 수 있다. Go 는 1.27.1 · Rust 는 1.92.0 이 깔려 있어 짧은 예는 돌릴 수 있다.

## 묶음 03 (2026-12-23) — 11 ~ 15

기준 `origin/main` = `a6b11ef7`(앞 묶음의 끝 `5bf7e7a6` 위에서 시작). 검사기 기준 수(시작 전) 873 PASS / 0 FAIL. 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 돌려 본 것은 Python 3.12.3 · Node 18.19.1 · JDK 21.0.5 · 25.0.1(SDKMAN) · gcc 13.3.0 · clang 18.1.3 · Go 1.27.1 이다(글의 실험 기록은 그때의 판으로 돌린 것이라 수를 고치지 않았다). 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 11-gc-tuning-and-gc-logs

본 것: `2-summary.md` 276줄 · `1-question.md` 20줄 · `3-answer.md` 71줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:46(새 줄) | 낡음 | (없음) → "이 판정으로 수집기를 고르는 것은 JDK 26까지다. JDK 27부터는 수집기를 지정하지 않으면 CPU 수·메모리와 상관없이 G1을 고른다(JEP 523 — "the JVM will always select G1, regardless of the number of processors and the available physical memory"). 이 노트의 실험과 아래 장애 5는 JDK 21 기준이다." | JEP 523 "Make G1 the Default Garbage Collector in All Environments"(Status Closed / Delivered · Release 27, <https://openjdk.org/jeps/523>) — "If you do not specify a garbage collector on the command line then the JVM will always select G1, regardless of the number of processors and the available physical memory." 소스로도 대조: jdk26u `gcConfig.cpp` 의 `select_gc_ergonomically` 는 `if (os::is_server_class_machine())` 로 갈리고, jdk27u 는 `#if INCLUDE_G1GC` 아래에서 조건 없이 `FLAG_SET_ERGO_IF_DEFAULT(UseG1GC, true)` 다 | 고침 |
| `2-summary.md`:247 | 낡음 | "… 1792MB 이상이면 G1, 아니면 Serial, 최대 힙은 한도의 25%." → "… 아니면 Serial(JDK 26까지 — JDK 27부터는 늘 G1), 최대 힙은 한도의 25%." | 위와 같다. `핵심 문장` 이 판을 적지 않고 "JVM 기본값은"이라고 일반으로 말한다 | 고침 |
| `1-question.md`:9 (4번) | 질문정답 | "… / `[1.445s] GC(15) 시작` / `GC(15) Old regions: 206->211`, 영역 1MB." → "… / `[1.445s] GC(15) 시작` / `GC(15) ... 474M->231M(512M)` / `GC(15) Old regions: 206->211`, 영역 1MB." | 질문은 "아래 로그로 할당률 … 을 계산하라"인데 주어진 로그에 GC(15) 가 시작할 때의 힙 사용량(474M)이 없다. 정답 4번은 "GC(15) 시작 1.445s에 474M(GC(15) 줄의 앞 값)"으로 계산한다 — 그 줄이 질문에 없었다. 더한 값은 정리 글 4절 로그의 `474M->231M(512M)` 그대로다 | 고침(질문의 글) |
| `2-summary.md`:197 | 이해 | "계산은 [os/13 §3·장애 2]" → "계산은 [os/13 적용 3·장애 2]" | os/13 의 `동작·원리` 3절은 「OOM killer는 누구를 고르나」이고, 한도의 계산은 `적용` 의 「3. 한도를 설계한다」에 있다. 같은 글의 "os/13 §5"(47 · 71줄)는 `동작·원리` 의 5절을 가리켜, "§3"만 읽으면 OOM killer 절로 간다 | 고침 |
| `2-summary.md`:266 ~ 268 | 이해 | 근거 목록에서 "8장 Garbage-First Garbage Collector Tuning — …" 줄이 "JDK 17 G1 튜닝 가이드 — … JDK 8 GC 튜닝 가이드 9장 …" 줄의 아래에 있었다 → 2장 · 7장 줄 바로 뒤(JDK 21 가이드 아래)로 올리고 JDK 17 · JDK 8 줄을 그 뒤에 두었다 | 8장의 내용(Observing Full Garbage Collections · Humongous Object Fragmentation · Tunable Defaults 의 `GCTimeRatio`=12 · `-Xmn`)은 JDK 21 가이드의 것이다(JDK 21 G1 튜닝 장 "Table 8-1 Tunable Defaults … -XX:GCTimeRatio=12"). 줄의 자리만 바꾸었고 글자는 그대로다 | 고침 |
| `2-summary.md`:189 | 이해 | 코드 블록의 주석 "(… 힙 밖 사용량을 재고 정한다, os/13 §3)"도 같은 가리킴말이다. 안: "os/13 적용 3" | `# ` 로 시작하는 줄이라 제목 줄을 보는 기계 확인(`^[-+]#{1,6} `)에 걸린다 — 그 확인을 비워 두려고 고치지 않았다 | 제안 |
| `2-summary.md`:102 ~ 114 | 구조 | 4절의 로그 덩어리에 GC(14) 의 끝 줄(`[1.318s] … 467M->226M(512M)`)이 없어, 114줄의 "직전 GC(14)가 끝난 1.318s에 226M"을 본문에서 볼 수 없다. 안: 로그 덩어리 맨 위에 그 한 줄을 더한다 | 실험 기록에 줄을 더하는 일이라 고치지 않았다(그 줄은 질문 4번에만 있다) | 제안 |
| `2-summary.md`:97 · 141 · 203 | 낡음 | `InitiatingHeapOccupancyPercent` 는 JDK 27 에서 다른 이름(`G1IHOP`)의 옛 이름이 되어 없앨 예정으로 표시됐다. 안: 97줄에 한 구절을 더한다 | jdk27u `arguments.cpp` — `{ "InitiatingHeapOccupancyPercent", JDK_Version::jdk(27), JDK_Version::jdk(28), JDK_Version::jdk(29) }` · `{"InitiatingHeapOccupancyPercent" COMMA "G1IHOP" }`. JDK 27 에서는 아직 받는 이름이고, 릴리스 노트의 문장으로는 대조하지 못해 본문에 넣지 않았다 | 제안 |

대조했고 맞은 것: JDK 21 GC 튜닝 가이드 Ergonomics("two or more processors and physical memory larger than or equal to 1792 MB" · "preferentially meet one of two goals" · "If the average plus the variance of the pause-time is greater than the maximum pause-time goal …") · G1 장("sorting them according to efficiency. More efficient regions that take less time to collect and that contain more free space …" · "generally should be as fast as other young collections" · "most objects were already moved" · "This might be very slow." · "Humongous objects are objects larger or equal the size of half a region" · "Any leftover space in the last region of the sequence will be lost for allocation until the entire object is reclaimed" · "may force an initial mark young collection immediately") · G1 튜닝 장("indicated by (Evacuation Failure) tags" · "Often concurrent marking has not been able to complete in time" · "-XX:G1ReservePercent; or, disable the adaptive calculation of the IHOP by setting it manually using -XX:-G1UseAdaptiveIHOP and -XX:InitiatingHeapOccupancyPercent" · "Avoid limiting the young generation size to particular values by using options like -Xmn" · `-XX:GCTimeRatio=12` · "Humongous Object Fragmentation" · "Humongous regions: X->Y") · JDK 17 G1 튜닝 장("indicated by to-space exhausted tags") · JDK 8 가이드 G1 장("This is why this method of garbage collection is called Garbage-First.") · `java` 문서("This is a soft goal, and the JVM will make its best effort to achieve it" · "By default, for G1 the maximum pause time target is 200 milliseconds" · `-XX:-UseContainerSupport`) · jdk21u `os.cpp`(`server_processors = 2` · `2UL * G` · `256UL * M`) · `gcConfig.cpp` 의 `select_gc_ergonomically`. 수의 계산(248MB / 0.127s ≈ 1.95GB/s · 5MB / 248MB ≈ 2% · 600KB / 1MB 영역의 낭비 약 40% · GC 횟수 2.4 ~ 2.5배 · 800KB 의 `byte[][]`)과 실험 표 · 관찰 · 정답의 수가 서로 맞는다. os/13 의 5절 · 장애 1 · 2, 10번의 장애 4 · 실험 1(149 ~ 201ms)을 가리키는 말도 맞다.

다시 돌리지 못한 것: 실험 1 ~ 3(Docker 의 한도 · 컨테이너 이미지가 있어야 한다) — 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 2 · 이해 2 · 문장 0 · 제안 3(구조 1 · 이해 1 · 낡음 1) · 확인하지 못함 0.

### 12-object-layout-and-allocation-reduction

본 것: `2-summary.md` 314줄 · `1-question.md` 19줄 · `3-answer.md` 66줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:45(새 줄) | 낡음 | (없음) → "위 그림과 이 노트의 수치는 JDK 21 기본 배치(헤더 12B)다. 그 뒤 판에서 헤더를 8B로 줄인 *compact object headers*가 들어왔다: JDK 24에서 실험 기능(JEP 450), JDK 25에서 정식 기능(JEP 519 — `-XX:+UseCompactObjectHeaders`로 켠다), JDK 27부터 기본(JEP 534)이다. 켜면 `Long`의 값이 오프셋 8에서 시작해 `Long`은 16B가 된다(JDK 25.0.1에서 이 옵션으로 확인: `Long 8 long value`)." | JEP 534 "Compact Object Headers by Default"(Closed / Delivered · Release 27 — "Make compact object headers the default object header layout in the HotSpot JVM. Compact object headers reduce object headers from 96 bits down to 64 bits on 64-bit architectures", <https://openjdk.org/jeps/534>) · JEP 519(Release 25 — "Change compact object headers from an experimental feature to a product feature." · "introduced as an alternative object-header layout by JEP 450 in JDK 24"). JDK 25.0.1 로 실험 1 의 코드를 다시 짜 돌렸다 — 기본: `Long 16 long value` · `Integer 12 int value`(글과 같다), `-XX:+UseCompactObjectHeaders`: `Long 8 long value` · `Integer 8 int value` · `Order` 는 `amount@8 qty@16 paid@20 status@21 customer@24` | 고침 |
| `2-summary.md`:288 | 낡음 | "… 그래서 `Long`은 24B, `Integer`는 16B다." → "… `Integer`는 16B다(JDK 21 기본 배치 — JDK 27부터는 8B 헤더가 기본이다)." | 위와 같다 | 고침 |
| `2-summary.md`:132 | 이해 | "재사용(풀링)은 수명을 늘려 오히려 비싸질 수 있다(5절, 실험 4)" → "(6절, 실험 4)" | 풀링은 「6. 객체 풀링은 왜 GC 언어에서 반패턴이 되나」에 있다. 5절은 「탈출 분석과 스칼라 치환」이다 | 고침 |
| `2-summary.md`:263 | 이해 | "할당률 계산(11번 §4: 이 노트의 부하는 약 1.95GB/s)" → "(11번 §4: 그 노트의 부하는 약 1.95GB/s)" | 1.95GB/s 는 11번 4절의 로그에서 계산한 값이다. 이 글(12번)의 부하가 아니다 | 고침 |
| `2-summary.md`:81 | 낡음 | "클래스 포인터 압축 `UseCompressedClassPointers`는 별도 옵션이라 켜진 채"는 JDK 21 의 실험 관찰로 맞다. 안: 그 옵션이 JDK 25 에서 없앨 예정으로 표시되고 JDK 27 에서 없어졌다는 한 구절을 더한다 | jdk27u `arguments.cpp` — `{ "UseCompressedClassPointers", JDK_Version::jdk(25), JDK_Version::jdk(27), JDK_Version::undefined() }`. 릴리스 노트의 문장으로는 대조하지 못해 본문에 넣지 않았다 | 제안 |

대조했고 맞은 것: JOL README 의 예시 출력(`0 8 (object header: mark)` · `8 4 (object header: class)`) · Shipilëv Quark #18("Hotspot does not do stack allocations per se, but it does approximate that with Scalar Replacement." · "when control flow merges before the access" · "Calling non-inlined — and thus opaque for current analysis — instance method bails. Doing some things that rely on object identity bail") · `java` 문서("By default this range is 32 GB." · "represented as 32-bit offsets instead of 64-bit pointers" · "4GB * ObjectAlignmentInBytes" · "the unused space between objects also increases") · `Long.valueOf`("This method will always cache values in the range -128 to 127, inclusive, and may cache other values outside of this range.") · G1 튜닝 장("decreasing the allocation rate in the old generation") · jdk21u `globals.hpp`(`notproduct(bool, PrintFieldLayout, …)`) · `c2_globals.hpp`(`product(bool, DoEscapeAnalysis, true, …)` · `product(bool, EliminateAllocations, true, …)` · `notproduct(bool, PrintEliminateAllocations, …)`). 수의 계산(3.5배 · 4배 · 24 B/개 · Young GC 약 20배 · 총 시간 2.5 ~ 2.6배 · Old 82개 영역 · 정답 8번의 18B)이 표와 맞는다.

다시 돌린 것(JDK 21.0.5): 실험 1 의 오프셋(압축 참조 켬 · 끔 모두 글과 같다 · `ARRAY_OBJECT_INDEX_SCALE` 4 / 8 · `-XX:+PrintFieldLayout` 의 오류 문구) · 실험 3 의 호출당 할당 바이트(기본: 1라운드 `noEscape` 0.05 · 3 · 5라운드 0.00 / `escapes` 32.00 · `-XX:-DoEscapeAnalysis` 와 `-XX:TieredStopAtLevel=1` 은 둘 다 32.00 — 정답 6번의 표가 C1 의 `escapes` 를 32.00 으로 적는데 정리 글의 실험 기록에는 그 칸이 없다. 돌려 보니 32.00 이 맞다). 실험 2 · 4 는 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 2 · 문장 0 · 제안 1(낡음) · 확인하지 못함 0.

### 13-language-memory-model

본 것: `2-summary.md` 271줄 · `1-question.md` 19줄 · `3-answer.md` 69줄.

**본 것 · 사실 · 질문과 정답 · 최신성에 문제 없음.** 문장 하나만 다듬었다.

문장 다듬기 1줄:
- `2-summary.md`:87 "plain은 다른 스레드에 대해 순서 제약이 없고" → "plain은 다른 스레드와의 사이에 순서 제약이 없고"

| 글의 자리 | 대조한 출처 | 결과 |
|---|---|---|
| synchronizes-with 여섯 간선 · hb 의 뜻 · "hb ≠ 실행 순서" · data race 의 정의 · 올바른 동기화 | JLS SE21 17.4.4 · 17.4.5 — "An unlock action on monitor m synchronizes-with all subsequent lock actions on m" · "If one action happens-before another, then the first is visible to and ordered before the second." · "does not necessarily imply that they have to take place in that order in an implementation" · "This is an extremely strong guarantee for programmers." | 같다 |
| "a data race cannot cause incorrect behavior such as returning the wrong length for an array" · 17.3 의 `while (!this.done)` · 17.5 의 final · 17.7 의 `long` · `double` | JLS SE21 17.3 · 17.4.5 · 17.5 · 17.7 — "The compiler is free to read the field this.done just once" · "A thread that can only see a reference to an object after that object has been completely initialized is guaranteed to see the correctly initialized values for that object's final fields." · "treated as two separate writes: one to each 32-bit half" | 같다 |
| C11 의 race = UB · NOTE 12 | N1570 5.1.2.4 ¶25("Any such data race results in undefined behavior.") · ¶26 NOTE 12("programs that correctly use simple mutexes and memory_order_seq_cst operations to prevent all data races … 'sequential consistency'" · "most single-threaded program transformations continue to be allowed") | 같다(단락 번호도) |
| POPL 2005 의 초록 · Figure 2 | 논문 PDF — "it guarantees sequential consistency to data-race-free programs" · "Figure 2: An Out Of Thin Air Result"(`r1 = x; y = r1;` ∥ `r2 = y; x = r2;` · "we want to disallow r1 == r2 == 42") | 같다 |
| `VarHandle` 의 접근 모드 | JDK 21 API — "Access modes control atomicity and consistency properties. Plain read (get) and write (set) accesses … impose no observable ordering constraints with respect to threads other than the executing thread. Opaque operations are bitwise atomic and coherently ordered with respect to accesses to the same variable. …" | 같다 |
| `java.util.concurrent` 의 hb | 패키지 문서 — "Actions in a thread prior to placing an object into any concurrent collection happen-before actions subsequent to the access or removal of that element from the collection in another thread." · `ExecutorService` 의 "Memory consistency effects" | 같다 |
| 실험 2(C 의 race) | gcc 13.3.0 · clang 18.1.3 으로 같은 꼴의 소스를 다시 짜 돌렸다 — `-O0` 은 `data=42` · `-O2` 는 3회 모두 exit 124 · `-O2 -DUSE_ATOMIC` 은 `data=42` · objdump 의 `10eb mov … # ready` / `10f5: jmp 10f5` · TSan 의 "Read of size 1" · "Location is global 'ready' of size 1" · exit 66 · 원자 판은 보고 없음 | 글과 같다(주소까지) |

수의 대조: 실험 1 의 표와 "15만 ~ 26만" · "6 ~ 18%" · "12만 ~ 35만" · 정답 5 · 9번의 범위가 서로 맞다. architecture/14 의 절(§2 · §6 · §7 · 실험 2 · 3 · 장애 1 · 4)과 정답 10번의 "약 1,593만 ~ 1,958만"도 그 글과 맞다. 실험 1(Java 의 SB 리트머스)은 다시 돌리지 않고 읽어서 대조했다. 132 · 241줄의 `[?]`(64비트 HotSpot 에서 실제로 찢기는가)는 글이 스스로 "확인하지 않았다"고 적은 자리라 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 14-concurrency-models

본 것: `2-summary.md` 342줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:102 | 낡음 | "(JDK 24 이후도 기본이 아닌 `LM_LEGACY` 잠금 모드에서는 고쳐지지 않았다 — JEP 491 구현 PR 설명)" → "(JDK 24·25에서도 기본이 아닌 `LM_LEGACY` 잠금 모드를 고르면 고쳐지지 않는다 — JEP 491 구현 PR 설명. 이 모드를 고르는 `LockingMode` 옵션은 JDK 24에서 없앨 예정으로 표시됐고, JDK 26부터는 이 모드 자체가 없다 — 옵션을 줘도 26은 무시하고 27은 모르는 옵션으로 본다)" | jdk25u · jdk26u `arguments.cpp` — `{ "LockingMode", JDK_Version::jdk(24), JDK_Version::jdk(26), JDK_Version::jdk(27) }`(없앨 예정 24 · 무시 26 · 끝 27). jdk25u `globals.hpp` 에는 `product(int, LockingMode, LM_LIGHTWEIGHT, …)` 가 있고 jdk26u `globals.hpp` 에는 `LockingMode` 가 없다. jdk27u `arguments.cpp` 에는 그 줄도 없다. JDK 25.0.1: "Option LockingMode was deprecated in version 24.0 and will likely be removed in a future release." PR 의 문장은 그대로다(openjdk/jdk PR 21565 — "The changes fix pinning issues when using `LM_LIGHTWEIGHT`, i.e. the default locking mode, (and `LM_MONITOR` which comes for free), but not when using `LM_LEGACY` mode. Note that the `LockingMode` flag has already been deprecated (JDK-8334299), with the intention to remove `LM_LEGACY` code in future releases.") | 고침 |
| `3-answer.md`:46 (5번) | 낡음 | "(기본 잠금 모드 기준 — 기본이 아닌 `LM_LEGACY` 모드는 제외)" → "(기본 잠금 모드 기준 — JDK 24·25에서 고를 수 있던 `LM_LEGACY` 모드는 제외)" | 위와 같다 | 고침 |

문장 다듬기 1줄:
- `2-summary.md`:31 "수첩에 적는 방식이면 종업원은 적지만," → "수첩에 적는 방식이면 종업원 수는 적어도 되지만," ("적는 … 적지만"이 쓰다 · 적다 두 뜻으로 겹쳐 읽힌다)

대조했고 맞은 것: JEP 444("Virtual threads are not faster threads" · "a work-stealing ForkJoinPool that operates in FIFO mode" · 공용 풀은 "LIFO mode" · `jdk.virtualThreadScheduler.parallelism` · `maxPoolSize` · "There are two scenarios …: When it executes code inside a synchronized block or method, or When it executes a native method or a foreign function." · "Pinning does not make an application incorrect, but it might hinder its scalability." · `-Djdk.tracePinnedThreads=short` · "jdk.VirtualThreadPinned … enabled by default, with a threshold of 20ms" · `jcmd <pid> Thread.dump_to_file -format=json <file>` · "Do not pool virtual threads" · "stored in Java's garbage-collected heap as stack chunk objects") · JEP 491("eliminate nearly all cases" · 네이티브 코드가 자바로 되부른 뒤의 블로킹은 남는다) · Go 1.14 릴리스 노트("Goroutines are now asynchronously preemptible.") · Go 명세 Channel types("unbuffered and communication succeeds only when both a sender and receiver are ready") · Effective Go("Do not communicate by sharing memory; instead, share memory by communicating." · "This approach can be taken too far. Reference counts may be best done by putting a mutex around an integer variable") · C# `await`("returns the result of the operation immediately without suspension of the enclosing method") · Rust Reference 의 await 식(`Poll::Ready`) · ECMAScript 2024 의 27.7.5.3 Await · 15.8 의 Note 1 · Netty `EventLoop`("Will handle all the I/O operations for a Channel once registered.") · Node `monitorEventLoopDelay`(`resolution` · 나노초).

다시 돌린 것: 실험 1 · 2 를 JDK 21.0.5(병렬도 2 · `maxPoolSize` 2)로 — 풀 200개 5,086ms · 가상 스레드 339ms · `synchronized` 5,011ms · `ReentrantLock` 102ms · `reason:MONITOR` 와 `<== monitors:1`. 같은 코드를 JDK 25.0.1 로 돌리면 `synchronized` 가 101ms 다(JEP 491 의 뒤). 실험 4 를 Go 1.27.1 로 — 무버퍼 1001 · 버퍼 1 은 새로 남는 고루틴 없음. 실험 3 을 Node 18 로 — 동기 판은 타이머 최대 지연이 handler 시간과 같고 비동기 판은 0ms(절대값은 판과 기계가 달라 다르다). 모두 글의 관찰과 같은 쪽이다.

열지 못한 것: 근거 목록의 core-libs-dev 메일 보관소 링크(333줄)는 이 PC 에서 403 이었다 — 같은 글(PR 의 설명)을 GitHub 의 openjdk/jdk PR 21565 에서 받아 대조했다. 링크는 그대로 두었다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 15-gil-and-runtime-constraints

본 것: `2-summary.md` 298줄 · `1-question.md` 19줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:92 | 낡음 | "켜는 법(용어집·free-threading HOWTO): `--disable-gil`로 빌드한 인터프리터를 `-X gil=0` 또는 `PYTHON_GIL=0`으로 실행한다." → "켜는 법(free-threading HOWTO·명령줄 문서): `--disable-gil`로 빌드한 인터프리터는 GIL 없이 돈다. 실행할 때 `-X gil=1` 또는 `PYTHON_GIL=1`로 GIL을 다시 켤 수 있고, `-X gil=0`·`PYTHON_GIL=0`은 꺼진 상태를 강제한다(3.13 용어집은 "`-X gil=0`으로 실행해야 한다"고 적었는데 지금 용어집에서는 그 문장이 빠졌다)." | 3.13 용어집: "After building Python with this option, code must be run with -X gil=0 or after setting the PYTHON_GIL=0 environment variable." 지금(3.15.3)의 용어집(<https://docs.python.org/3/glossary.html#term-global-interpreter-lock>)에는 이 문장이 없고 "As of Python 3.13, the GIL can be disabled using the --disable-gil build configuration. This feature enables improved performance …"로 이어진다. HOWTO: "Free-threaded builds of CPython support optionally running with the GIL enabled at runtime using the environment variable PYTHON_GIL or the command-line option -X gil." 명령줄 문서(<https://docs.python.org/3/using/cmdline.html>): "-X gil=0,1 forces the GIL to be disabled or enabled, respectively. Setting to 0 is only available in builds configured with --disable-gil." 같은 글의 장애 4("강제로 끄려면 `PYTHON_GIL=0`/`-X gil=0`")와도 이제 맞는다 | 고침 |
| `2-summary.md`:82 | 낡음 | "기본 빌드(3.12·3.13·3.14)" → "기본 빌드(3.12~3.15)"(그림의 칸 너비를 맞춰 빈칸 수를 고쳤다) | 지금의 문서가 3.15.3 이고 HOWTO 가 여전히 "the default GIL-enabled build"와 견준다 | 고침 |

대조했고 맞은 것: 용어집의 나머지 문장("the GIL is always released when doing I/O" · "designed so as to release the GIL when doing computationally intensive tasks such as compression or hashing" · "implicitly safe against concurrent access" · "at the expense of much of the parallelism afforded by multi-processor machines") · `sys.setswitchinterval`(3.12 — "the ideal duration of the "timeslices"" · "the actual value can be higher" · "The interpreter doesn't have its own scheduler.") · PEP 703(Status Final · Python-Version 3.13 · 표 "One thread 6% 5% / Multiple threads 8% 7%"(pyperformance 1.0.6 · Intel Skylake · AMD Zen 3) · "Jython and IronPython" 절) · HOWTO(3.14판과 3.15판이 같다 — "the average overhead ranges from about 1% on macOS aarch64 to 8% on x86-64 Linux systems" · "The new sys._is_gil_enabled() function" · `Py_GIL_DISABLED` · 확장을 import 하면 GIL 이 켜지고 경고 · "It's recommended to use the threading.Lock … instead of relying on the internal locks of built-in types") · 3.12 C API("A Per-Interpreter GIL" · "Changed in version 3.12: Immortal objects are not modified.") · `multiprocessing`("effectively side-stepping the Global Interpreter Lock by using subprocesses instead of threads") · CPython 3.12 `Python/bytecodes.c`(`CHECK_EVAL_BREAKER()` 14곳 — `JUMP_BACKWARD` · `INSTRUMENTED_JUMP_BACKWARD` · `CALL` 계열 12곳 · `RESUME` 은 `eval_breaker` 를 직접 읽는다) · Node 22 `worker_threads`("useful for performing CPU-intensive JavaScript operations. They do not help much with I/O-intensive work." · "Unlike `child_process` or `cluster`, `worker_threads` can share memory.").

다시 돌린 것(Python 3.12.3): 실험 2 — `plain` 3회 모두 5,000,000 · `with_call` 2,455,457 ~ 3,146,321 · `g += 1` 의 바이트코드(`LOAD_GLOBAL` · `LOAD_CONST` · `BINARY_OP 13 (+=)` · `STORE_GLOBAL`) · `sys.getswitchinterval()` 0.005 · `sys._is_gil_enabled` 없음. 실험 1 의 꼴(직렬 1.92초 · 스레드 2.14초 · 프로세스는 빨라짐 · sha256 스레드는 빨라짐 — 코어를 묶지 않아 절대값은 다르다). 실험 3 · 4 는 읽어서 대조했다(171줄의 "약 5~25%"는 1ms 로 반올림된 표의 값으로는 약 4 ~ 23% 가 나온다 — 반올림 전의 값을 알 수 없어 그대로 두었다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 03 의 합과 검사

- 합: 사실 0 · 질문정답 1 · 낡음 8 · 이해 4 · 문장 2 · 제안 4(구조 1 · 이해 1 · 낡음 2) · 확인하지 못함 0. 질문의 글(`1-question.md`)은 한 곳을 고쳤다 — 11 의 4번(계산에 쓸 로그 한 줄이 질문에 없었다).
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10 · 10 · 10)와 정답 제목 수가 앞과 같고, 파일 목록이 같다.
- 검사: 검사기 테스트 335개 OK · 동기 요청 스크립트 테스트 35개 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과.

### 다른 영역에 알릴 것 (묶음 03)

- JDK 27 의 JEP 523(수집기를 지정하지 않으면 늘 G1)은 같은 영역의 `10-garbage-collection`(131 · 134 · 203줄 — "서버급 기계 기본" · "CPU 2개 이상·메모리 1792MB 이상이면 G1, 아니면 Serial") · `26-pl-symptom-index`, `cs/ai-engineering/25-ai-symptom-index`, `history/java/99-그-뒤` 에도 닿을 수 있다. 이번 묶음 밖이라 읽거나 고치지 않았다.
- `cs/os/13-oom-and-memory-limits` 가 로컬 확인에 `-XX:MaxRAM` 을 쓴다. jdk27u `arguments.cpp` 의 표로는 `MaxRAM` 이 JDK 26 에서 없앨 예정 · JDK 27 에서 무시다(`{ "MaxRAM", JDK_Version::jdk(26), JDK_Version::jdk(27), JDK_Version::jdk(28) }`). 그 영역에서 본다.
- JDK 27 부터 객체 헤더 8B 가 기본(JEP 534)이라, `Long` 24B · `Integer` 16B · "헤더 12B"를 적은 다른 글(`languages/java` · `cs/architecture` · `cs/data-structure`)이 있으면 판을 한정해야 한다. 찾아보지는 않았다.

### 다음 묶음이 알아야 할 것 (묶음 03 뒤)

- 11 ~ 15 는 글 안의 사실 틀림이 없었고, 걸린 것은 거의 다 "글이 적힌 뒤에 바뀐 바깥 사실"이다. JDK 26 · 27 이 크게 바꿨다: 기본 수집기(JEP 523) · 객체 헤더(JEP 534) · `LockingMode` · `UseCompressedClassPointers` · `MaxRAM` · `InitiatingHeapOccupancyPercent`(→ `G1IHOP`). HotSpot 옵션이 나오는 글은 jdk26u · jdk27u `src/hotspot/share/runtime/arguments.cpp` 의 `special_jvm_flags` 표(없앨 예정 · 무시 · 끝의 판)를 한 번 보면 빠르다. JEP 는 머리의 Status · Release 와 "Relates to"(뒤의 JEP)를 본다.
- docs.python.org 의 `/3/` 는 지금 3.15.3 이다. 글이 "용어집"을 근거로 든 문장은 판마다 바뀌었을 수 있다(3.13 용어집의 `-X gil=0` 문장이 빠졌다) — `/3.13/` 같은 판 주소와 견준다.
- 코드 블록 안의 `# ` 로 시작하는 주석 줄을 고치면 제목 줄을 보는 기계 확인에 걸린다 — 그런 줄은 제안으로 남긴다. mail.openjdk.org 의 메일 보관소는 이 PC 에서 403 이다(PR 의 글은 `gh api` 로 받는다).

## 묶음 04 (2026-12-23) — 16 ~ 20

기준 `origin/main` = `a6b11ef7`(앞 묶음의 끝 `380daa13` 위에서 시작). 검사기 기준 수(시작 전) 873 PASS / 0 FAIL. 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 돌려 본 것은 JDK 21.0.5 · 25.0.1(SDKMAN) · gcc / g++ 13.3.0 · clang 18.1.3 · Python 3.12.3 · Node 18.19.1 이다(글의 실험 기록은 그때의 판으로 돌린 것이라 수를 고치지 않았다). 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 16-concurrency-design-patterns

본 것: `2-summary.md` 456줄 · `1-question.md` 18줄 · `3-answer.md` 93줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:157(새 줄) | 낡음 | (없음) → ""병렬도 2 미만이면 작업마다 새 스레드"는 **JDK 24까지**의 동작이다. JDK 25부터는 executor를 안 받는 `*Async` 메서드가 병렬도와 상관없이 늘 공용 풀에서 돈다(JDK 25 릴리스 노트 JDK-8319447 — "all async methods without an explicit Executor are performed using the ForkJoinPool common pool", 소스에서 `USE_COMMON_POOL`이 빠졌다). 이 노트의 실험 3은 JDK 21 기준이다." | JDK 25 릴리스 노트 "Updates to ForkJoinPool and CompletableFuture (JDK-8319447)" — "CompletableFuture and SubmissionPublisher are changed so that all async methods without an explicit Executor are performed using the ForkJoinPool common pool. This differs to previous releases where a new thread was created for each async task when the ForkJoinPool common pool was configured with parallelism less than 2."(<https://www.oracle.com/java/technologies/javase/25-relnote-issues.html>). 소스: jdk21u · jdk22u · jdk23u · jdk24u `CompletableFuture.java` 에는 `USE_COMMON_POOL = (ForkJoinPool.getCommonPoolParallelism() > 1)` 가 있고, jdk25u 에는 없으며 `ASYNC_POOL = ForkJoinPool.asyncCommonPool()` 이다. Java 25 API 문서의 그 문단도 "(unless it does not support a parallelism level of at least two …)" 구절이 빠졌다 | 고침 |
| `2-summary.md`:176(새 줄) | 낡음 | (없음) → "JDK 25부터는 반대다. 병렬도 1이어도 공용 풀 워커 하나가 8개를 차례로 돌린다. 같은 꼴로 다시 짠 코드를 JDK 25.0.1에서 `-XX:ActiveProcessorCount=2`로 돌리니 블로킹 8개에 약 4초가 걸렸고, 가벼운 작업도 약 4초를 기다렸다(스레드 이름 `ForkJoinPool.commonPool-worker-N`)." | 실험 3 과 같은 꼴의 코드를 다시 짜 돌렸다. JDK 21.0.5: 코어 2 → 가벼운 작업 6ms · 8건 545ms · `Thread-N`, 코어 4 → 1,044ms · 1,578ms(글의 기록과 같은 모양). JDK 25.0.1: 코어 2 → 가벼운 작업 4,030ms · 8건 4,060ms · `ForkJoinPool.commonPool-worker-N`, 코어 4 → 1,034ms · 1,572ms. "코어가 적은 쪽이 오히려 빠르다"는 글의 결론이 JDK 25 에서는 뒤집힌다 | 고침 |
| `2-summary.md`:399 | 낡음 | "코어가 적은 환경에선 증상이 안 보일 수 있으므로(병렬도 1이면 작업마다 새 스레드) 운영과 같은 코어 수로 시험한다." → "JDK 24까지는 코어가 적은 환경에서 증상이 안 보일 수 있으므로(…) 운영과 같은 코어 수로 시험한다. JDK 25부터는 코어가 적을수록 워커가 적어 더 오래 막힌다." | 위와 같다. `장애 시나리오` 의 대처가 판을 적지 않고 일반으로 말한다 | 고침 |
| `3-answer.md`:57(새 줄 — 5번) | 낡음 | (없음) → "이것은 JDK 24까지의 동작이다. JDK 25부터는 병렬도 1이어도 공용 풀을 쓰므로, 코어 2 쪽이 워커 하나로 8건을 차례로 돌려 오히려 더 느리다(가벼운 작업 대기 약 4초)." | 위와 같다 | 고침 |
| `3-answer.md`:58 (5번) | 낡음 | "교훈: 작은 개발 환경에서 안 보이던 정지가 코어 많은 서버에서 나온다. 블로킹에는 …" → "교훈: JDK 24까지는 작은 개발 환경에서 … 나온다. 어느 판이든 블로킹에는 …" | 바로 윗줄(JDK 25부터는 코어 2 쪽이 더 느리다)과 어긋났다. 출처 대조에서 더함 | 고침 |
| `1-question.md`:9 (5번) | 질문정답 | 질문이 판을 적지 않고 "왜 코어가 적은 쪽이 오히려 빠른가"를 묻는다 — JDK 25 부터는 전제가 거꾸로다. 안: 질문의 머리에 "(JDK 21 기준)" 을 넣는다 | 질문의 글은 틀렸을 때만 고친다. 글의 실험이 JDK 21 이라 지금의 질문은 그 실험을 묻는 것으로 읽히고, 정리 글과 정답에 판을 밝혀 두었다 | 제안 |

대조했고 맞은 것: Java 21 `ThreadPoolExecutor` 문서("Thus, no more than corePoolSize threads will ever be created. (And the value of the maximumPoolSize therefore doesn't have any effect.)" · 큐 전략 셋 · "simple feedback control mechanism that will slow down the rate that new tasks are submitted" · "those rare cases in which task completion is never relied upon" · "This policy is rarely acceptable" · `CallerRunsPolicy` 의 "unless the executor is shut down, in which case the task is discarded") · `Executors`("operating off a shared unbounded queue") · `CompletableFuture`(Java 21 — "a new Thread is created to run each task") · `ThreadLocal`("as long as the thread is alive") · jdk21u `ForkJoinPool.java`(`pc = Math.max(1, Runtime.getRuntime().availableProcessors() - 1)` · "push, pop, and poll (aka steal)" · "Dynamic Circular Work-Stealing Deque" by Chase and Lev) · `CompletableFuture.java`("Treiber stacks headed by field "stack"") · `LinkedBlockingQueue.java`("A variant of the "two lock queue" algorithm" · `Integer.MAX_VALUE`) · `ArrayBlockingQueue.java`(`lock` 하나 · `notEmpty` · `notFull`) · JEP 444("Virtual threads are cheap and plentiful, and thus should never be pooled" · "be wary of usages of this idiom … Change such code to use alternative caching strategies") · DCL 선언문("As of JDK5, there is a new Java Memory Model" · "Just define the singleton as a static field in a separate class") · POSA2 저자 사이트("The book presents 17 interrelated patterns" · 4장 Synchronization Patterns · 5장 Concurrency Patterns) · jcip.net 목차. 수의 계산(실험 2 의 처리량 = 400 ÷ 걸린 시간 · 2,000 × 10ms ÷ 3 ≈ 6.7초 · 블로킹 8건을 워커 3개로 3 · 3 · 2 → 1.5초, 가벼운 작업 1초)과 표 · 관찰 · 정답의 수가 서로 맞는다.

다시 돌린 것: 실험 3(위 — JDK 21.0.5 · 25.0.1). 나머지 실험(1 · 2 · 4 ~ 7)은 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 5 · 이해 0 · 문장 0 · 제안 1(질문정답) · 확인하지 못함 0.

### 17-dispatch-and-polymorphism-mechanics

본 것: `2-summary.md` 279줄 · `1-question.md` 18줄 · `3-answer.md` 66줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:158 | 낡음 | "… "[4]: Inline cache miss. We go directly to megamorphic call."" → 뒤에 "JDK 23부터는 이 주석이 그림 대신 문장으로 바뀌었다("If that speculation fails, we transition to megamorphic"). 단형에서 빗나가면 megamorphic으로 간다는 뜻은 같다." 를 더함 | jdk21u · jdk22u `src/hotspot/share/code/compiledIC.hpp` 에는 상태 전이 그림과 "[4]: Inline cache miss. We go directly to megamorphic call." 이 있고, jdk23u · jdk25u 에는 그림이 없고 "Typically an inline cache starts in the clean state … Then it typically transitions to monomorphic, assuming the first dynamic receiver will be the only one observed. If that speculation fails, we transition to megamorphic." 이다. 질문 9번이 "`compiledIC.hpp` 주석의 … 전이"를 묻는데 지금의 소스를 열면 그 그림이 없다 | 고침 |

대조했고 맞은 것: JLS SE 21 15.12.2(strict invocation · loose invocation) · 8.4.8.1 · 8.4.9 · JVMS SE 21 5.4.6 Method Selection · jdk21u `compiledIC.hpp`("The CompiledIC represents a compiled inline cache.") · `compiledIC.cpp`(`set_to_clean`) · `klassVtable.hpp`("A klassVtable abstracts the variable-length vtable that is embedded in InstanceKlass" · `Method* _method`) · `c2_globals.hpp`(`UseBimorphicInlining` true "Profiling based inlining for two receivers" · `TypeProfileMajorReceiverPercent` 90 "% of major receiver type to all profiled receivers") · `globals.hpp`(`TypeProfileWidth` 2) · `doCall.cpp`(`have_major_receiver \|\| morphism == 1 \|\| (morphism == 2 && UseBimorphicInlining)` · `optimize_virtual_call`) · GCC 13.3 `-fdevirtualize-speculatively`("Attempt to convert calls to virtual functions to speculative direct calls. … change the call into a conditional deciding between direct and indirect calls." · `-O2` 에서 켜지는 옵션 목록에 있음). C2 플래그 셋의 기본값은 jdk25u 에서도 같다. 실험 C 의 "약 10배"는 2종류 → 4종류의 min 으로 약 7 ~ 10배, 1종류 → 4종류로는 약 12 ~ 17배라 어림으로 맞다.

다시 돌린 것: 실험 B(g++ 13.3.0 `-O2` · `-fno-devirtualize-speculatively` — `mov (%rdi),%rax; jmp *(%rax)` · 기본 `-O2` 의 `lea / cmp / jne / imul / jmp *%rax` · `call_final` 의 `mov 0x8(%rdi),%eax; imul %eax,%eax` · `twice<Circle>` 의 `imul; lea; add` 가 글과 글자까지 같다). 실험 A · C 는 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 제안 0 · 확인하지 못함 0.

### 18-functional-concepts

본 것: `2-summary.md` 256줄 · `1-question.md` 17줄 · `3-answer.md` 62줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:185 | 이해 | 코드 예의 주석 "// 크기를 알 수 있으면 audit.log가 안 불릴 수 있다" → "// 앞에 filter가 있어 여기서는 불리지만, filter가 없어 크기를 알 수 있으면 audit.log가 안 불릴 수 있다" | 그 예의 `paid` 는 `orders.stream().filter(Order::isPaid)` 다. 같은 글의 실험 C 와 153줄이 "중간에 `filter`가 있으면 크기를 몰라 실제로 돈다"고 적는다 — 주석이 붙은 바로 그 줄에서는 `audit.log` 가 불린다. JDK 21.0.5 · 25.0.1 로 `List.of(1,2,3).stream().filter(x -> x > 1)` 뒤의 `map(…).count()` 를 돌려 부수효과가 남는 것(`2 [2, 3]`)을 보았다 | 고침 |
| `2-summary.md`:214 | 이해 | "실행에 따라 `ArrayIndexOutOfBoundsException`이 날 수도 있다 [?]" 의 `[?]` 를 지울 수 있다. 안: "(JDK 21.0.5 · 25.0.1 의 다른 실행에서 확인)" | 실험 C 의 병렬 `forEach(out::add)` 를 이 PC(컨테이너 밖 · 코어가 더 많다)에서 JDK 21.0.5 로 3라운드 돌리니 두 라운드가 `java.lang.ArrayIndexOutOfBoundsException` 으로 끝났고, JDK 25.0.1 에서도 한 라운드가 그랬다. 글의 실험 환경(`--cpus=2`)과 달라 실험 기록에는 넣지 않았다 | 제안 |

대조했고 맞은 것: Java 21 `Stream` 문서("A stream should be operated on (invoking an intermediate or terminal stream operation) only once. … A stream implementation may throw IllegalStateException if it detects that the stream is being reused." · `count` API Note "An implementation may choose to not execute the stream pipeline (either sequentially or in parallel) if it is capable of computing the count directly from the stream source. In such cases no source elements will be traversed and no intermediate operations will be evaluated.") · `java.util.stream` 패키지 문서("find the first String with three consecutive vowels" need not examine all the input strings · "Stateful operations may need to process the entire input before producing a result." · "Side-effects in behavioral parameters to stream operations are, in general, discouraged, …" · "a stream implementation is free to elide operations (or entire stages) from a stream pipeline if it can prove that it would not affect the result of the computation") · SICP 목차(1.3 · 2.2.1 Representing Sequences · 3.1.3 The Costs of Introducing Assignment · 3.5.1 Streams Are Delayed Lists).

다시 돌린 것(JDK 21.0.5 · 25.0.1 · Python 3.12.3 · Node 18.19.1): 실험 A 의 세로 처리(`map 1 / filter 10 / map 2 / filter 20`) · 실험 B 의 두 번째 소비(Java 의 예외 문구 · Python `[0, 10, 20] []` · JS `[1,2] []` · 배열은 두 번 다 돈다) · 실험 C 의 `count`(`3 []` · `filter` 뒤 `3 [1, 2, 3]`) · 닫힌 `Files.lines`("source already consumed or closed") · 병렬 `add` 의 원소 유실(10만 미만).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 제안 1(이해) · 확인하지 못함 0.

### 19-modules-and-dependency-resolution

본 것: `2-summary.md` 323줄 · `1-question.md` 18줄 · `3-answer.md` 80줄.

**본 것 · 사실 · 질문과 정답 · 최신성에 문제 없음.** 문장 둘만 다듬었다.

문장 다듬기 2줄:

- `2-summary.md`:257 "트리 안에서 판이 갈리면 빌드를 실패시킨다" → "트리 안에서 판이 서로 다르면 빌드를 실패시킨다"
- `3-answer.md`:51 "싱글턴·`instanceof`가 갈리고, 설치 크기가 는다" → "싱글턴·`instanceof`가 둘로 나뉘고, 설치 크기가 는다"(정리 글 130줄의 "둘로 나뉜다"와 같은 말)

"앞이 이긴다"는 절의 제목(8절)과 질문 9번에 있는 말이라 본문에서도 그대로 두었다.

대조했고 맞은 것: semver.org 2.0.0("Once a versioned package has been released, the contents of that version MUST NOT be modified." · "Major version zero (0.y.z) is for initial development. Anything MAY change at any time. The public API SHOULD NOT be considered stable.") · `node-semver` README(`^1.2.3 := >=1.2.3 <2.0.0-0` · `^0.2.3 := >=0.2.3 <0.3.0-0` · `~1.2.3 := … >=1.2.3 <1.3.0-0` · "do not modify the left-most non-zero element") · Maven 문서("A -> B -> C -> D 2.0 and A -> E -> D 1.0, then D 1.0 will be used" · "nearest definition" · "the first declaration wins") · Gradle "Graph Resolution"("by default, selects the highest version") · Go Modules Reference("Unlike other dependency management systems, the build list is not saved in a "lock" file. MVS is deterministic, and the build list doesn't change when new versions of dependencies are released") · Cox "Version SAT"(네 가정 · "Rust's Cargo uses a basic backtracking solver. It also allows multiple versions of a crate to be linked into the final binary." · "The assumptions are true of every package manager I have looked at: … Node's npmjs …" · "it just might not be the smallest possible combination (that's still NP-complete)" · "attack assumption 1 … a dependency can only specify a minimum version") · Cox "Minimal Version Selection"("the intersection of three of the six tractable SAT subproblems: 2-SAT, Horn-SAT, and Dual-Horn-SAT" · "we already have a linear-time one" · "must not assume the module requirement graph is acyclic" · import compatibility rule) · Node.js 22 `modules`("until the root of the file system is reached") · JVMS SE 21 §5.3.1 · §5.4 · §5.4.3.3("If method lookup failed, method resolution throws a NoSuchMethodError." · "any error detected during resolution must be thrown at a point in the program that (directly or indirectly) uses a symbolic reference") · Python 3.12 `-P`("Don't prepend the potentially unsafe path sys._path0 to sys.path" · Added in version 3.11 · `-I` 가 `-P` 를 포함) · Maven Enforcer `dependencyConvergence`("This rule requires that dependency versions are the same everywhere in the tree.") · npm 블로그(2016-03-23 — "Shortly after 2:30 PM (Pacific Time) on Tuesday, March 22, we began observing hundreds of failures per minute" · "unpublished his kik package and 272 other packages"(kik 을 넣어 273) · "Within ten minutes" · 1.0.0 · `line-numbers` 가 요구한 0.0.3 · "The duration of the disruption was 2.5 hours." · "Unrestricted un-publishing caused a lot of pain."). 주소는 모두 지금도 열린다(npm 블로그는 보관 판).

다시 돌린 것: 실험 1(JDK 21.0.5 로 같은 꼴을 다시 짜 — 클래스패스 끝 네 가지의 결과와 `NoSuchMethodError: 'java.lang.String com.x.Money.fmt(long, java.lang.String)'` · `NoClassDefFoundError: com/x/Money` / `Caused by: java.lang.ClassNotFoundException: com.x.Money` 가 글과 같다) · 실험 5(Python 3.12.3 — 스크립트 옆 `json.py` 가 표준 `json` 을 가리고 `-P` 로 풀린다). 실험 2 ~ 4 는 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 2 · 제안 0 · 확인하지 못함 0.

### 20-undefined-behavior-and-memory-safety

본 것: `2-summary.md` 259줄 · `1-question.md` 18줄 · `3-answer.md` 94줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:111 | 이해 | "네 축 분류는 Google "Secure by Design: Google's Perspective on Memory Safety"(2024)를 따른 원고 … 「C의 실패 계급」 절에 있다." → 그 뒤에 "Google의 글은 다섯째로 데이터 경쟁 안전(data-race safety)도 들지만, 메모리 안전과 일부만 겹치는 별개의 결함 갈래라는 등의 이유로 "엄격한 메모리 안전"(rigorous memory safety)을 따질 때는 뺀다." 를 더함 | Rebert · Kern, "Secure by Design: Google's Perspective on Memory Safety"(2024, <https://research.google/pubs/secure-by-design-googles-perspective-on-memory-safety/> 의 PDF) "Classes of Memory Safety Bugs" — Spatial Safety · Temporal Safety · Type Safety · Initialization Safety · Data-Race Safety 다섯을 든 뒤 "We currently exclude data-race safety from consideration under rigorous memory safety for the following reasons: Data-race safety is a bug class of its own, and only partially overlaps with memory safety." 앞 문장이 틀린 것은 아니고(네 축은 그 글이 실제로 따지는 넷이다) 다섯째가 왜 빠졌는지를 보탰다 | 고침 |

대조했고 맞은 것: N1570(§3.4.3 의 정의 · NOTE · EXAMPLE "the behavior on integer overflow" · J.2 의 "An array subscript is out of range, even if an object is apparently accessible with the given subscript (as in the lvalue expression a[1][7] given the declaration int a[4][5]) (6.5.6)" · 각주 102 "a null pointer, an address inappropriately aligned for the type of object pointed to, and the address of an object after the end of its lifetime" · 부록 L.2.2 · L.2.3 · L.3 의 목록) · N3220 J.2 의 (46)번(§6.5.7) · GCC 13.3(`-fdelete-null-pointer-checks` — "if a pointer is checked after it has already been dereferenced, it cannot be null. Note however that in some environments this assumption is not true." · "This option is enabled by default on most targets." · `-fwrapv` "signed arithmetic overflow of addition, subtraction and multiplication wraps around" · "The options -ftrapv and -fwrapv override each other" · Integer Overflow Builtins "infinite precision signed type") · Lattner 2011("X+1 > X" · "X*2/2" · "iterate exactly N+1 times" · `-fwrapv`) · Linux 최상위 `Makefile`(`KBUILD_CFLAGS += -fno-delete-null-pointer-checks` · `-fno-strict-overflow` — 오늘의 master) · LWN 342330(Corbet, July 20, 2009, TUN) · Clang ASan 문서("Typical slowdown introduced by AddressSanitizer is 2x.") · Cloudflare 보고서(`if ( ++p == pe ) goto _test_eof;` · "checked using the equality operator" · "Had the check been done using >= instead of ==" · "for many years but no memory was leaked because of the way the internal NGINX buffers were used" · "February 13 and February 18 with around 1 in every 3,300,000 HTTP requests … about 0.00003%" · 0032 · 0119 · "47 minutes" · `fhold` · 2017-02-13 "partially migrated") · NVD CVE-2014-0160(게시 2014-04-07 · "OpenSSL 1.0.1 before 1.0.1g") · CISA 외 "The Case for Memory Safe Roadmaps"(Publication: December 2023 · 저자 기관 여덟 · "About 70 percent of Microsoft … (based on 2006-2018 CVEs)" · Chromium 70 percent · "67 percent of zero-day vulnerabilities in 2021" · 결론의 "two-thirds" — cisa.gov 는 이 PC 에서도 막혀 Internet Archive 의 PDF 사본으로 읽었다) · Go 명세 "Integer overflow" · JLS §15.18.2.

다시 돌린 것(gcc 13.3.0 · clang 18.1.3 — 글의 실험과 같은 판): 실험 1(세 옵션의 기계어와 clang `-O2` 가 글과 같다 · `-Wnull-dereference` 에 경고 없음) · 실험 2(`will_grow` 의 여섯 조합 · gcc `-O0` 의 `mov $0x1,%eax` · `bad_guard` -2147483559 / -1 · `good_guard` 네 조합 모두 -1 · gcc `-O2` 의 `test %esi,%esi / js` · gcc 13.3 에 `<stdckdint.h>` 없음 · clang 18 에 있음 · UBSan 의 문구와 gcc 가 `will_grow` 에서 보고하지 않는 것 · `-fno-sanitize-recover=undefined` 의 exit 1). 실험 3(`overrun.c`)은 코드가 글에 없어 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 제안 0 · 확인하지 못함 0.

### 묶음 04 의 합

- 본 줄: 2,057줄(567 · 363 · 335 · 421 · 371).
- 합: 사실 0 · 질문정답 0 · 낡음 6 · 이해 2 · 문장 2 · 제안 2(질문정답 1 · 이해 1) · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다.
- 기계 확인: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 9 · 8 · 9 · 9)와 정답 절의 수 · 파일 목록이 `origin/main` 과 같다.

### 출처 대조 (묶음 04)

고친 것 아홉(낡음 5 · 이해 2 · 문장 2)을 모두 다시 보았다. 낡음과 이해는 원문을 새로 받거나 코드를 새로 짜 대조했다. 틀린 사실은 없었고 다음 넷을 바로잡았다(위 표의 "뒤"는 바로잡은 글이다).

- 16 `2-summary.md`:176 — 새로 짠 코드로 돌린 결과를 "같은 코드"라고 적었다 → "같은 꼴로 다시 짠 코드".
- 16 `3-answer.md`:58 — 새 줄(JDK 25)과 바로 아래의 교훈이 어긋났다 → 교훈에 판을 밝혔다.
- 17 `2-summary.md`:158 — "전이의 뜻은 같다"는 넓다. JDK 21 의 주석은 허용하는 전이를 정해 두고, JDK 23 의 주석은 "It's safe to transition from any state to any state" 라고 적는다 → 같은 것은 빗나갔을 때 megamorphic 으로 간다는 대목이라고 좁혔다.
- 20 `2-summary.md`:111 — 원문이 빼는 범위("from consideration under rigorous memory safety")와 까닭("only partially overlaps with memory safety" 외 하나)에 맞추고, 갈래를 사실에서 이해로 옮겼다.

다시 돌린 것: 실험 3 의 꼴 — 코어 2 에서 JDK 21.0.5 는 가벼운 작업 10ms · 8건 509ms(`Thread-N`), JDK 25.0.1 은 4,013ms · 4,013ms(`ForkJoinPool.commonPool-worker-N`). JDK 25.0.1 은 공용 풀 병렬도를 0 으로 주어도 공용 풀에서 돈다. 18 의 `filter` 뒤 `map(…).count()` 는 두 판 모두 `2 [2, 3]`.

### 다음 묶음이 알아야 할 것 (묶음 04 뒤)

- 16 ~ 20 도 글 안의 사실 틀림은 거의 없었다. 걸린 꼴은 (1) 글이 적힌 뒤 JDK 가 바꾼 동작과 소스 주석(JDK 25 의 `CompletableFuture` 기본 실행기 · JDK 23 의 `compiledIC.hpp`) (2) 코드 예의 주석이 그 예의 코드와 어긋남 (3) 근거 글의 분류를 원문보다 좁게 옮김이다.
- `26-pl-symptom-index` 의 정리 글 322줄 · 정답에 "공용 풀 병렬도 … 작업마다 새 스레드"가 있다 — 16 에서 고친 꼴(JDK 24까지 / JDK 25부터)과 맞춘다. JDK 의 `java.util.concurrent` 동작이 나오는 글은 그 판의 릴리스 노트(`…/javase/25-relnote-issues.html` 류)에서 클래스 이름을 찾아보면 빠르다.
- C · C++ 실험(gcc 13.3.0 · clang 18.1.3)은 글의 실험과 판이 같아 그대로 다시 돌릴 수 있다. cisa.gov 는 이 PC 에서 막혀 있다(Internet Archive `web/2024id_/` 사본으로 읽는다).

## 묶음 05 (2026-12-23) — 21 ~ 25

기준 `origin/main` = `a6b11ef7`. 검사기 기준 수(시작 전) 873 PASS / 0 FAIL. 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다.

### 21-language-choice-tradeoffs

본 것: `2-summary.md` 231줄 · `1-question.md` 18줄 · `3-answer.md` 85줄.

**본 것 · 사실 · 질문과 정답 · 최신성에 문제 없음.** 문장 하나만 다듬었다.

문장 다듬기 1줄:

- `2-summary.md`:183 "… "받고 잊기"는 막는다 — 막히는 것은 "아예 `_`로 버리기"가 아니다." → "… "받고 잊기"는 막는다. 그러나 "아예 `_`로 버리기"는 막지 않는다."(부정이 뒤에 붙어 한 번에 읽히지 않았다. 정답 4번의 "명시적으로 버리기는 막지 않는다"와 같은 말)

대조했고 맞은 것: JLS SE 21 §15.18.2(넘치면 2의 보수 하위 비트 · 부호가 수학적 합과 다름) · Go 명세 "Integer overflow" · "Run-time panics" · The Go Memory Model("races on multiword data structures can lead to inconsistent values not corresponding to a single write. When the values depend on the consistency of internal (pointer, length) or (pointer, type) pairs, as can be the case for interface values, maps, slices, and strings in most Go implementations, such races can in turn lead to arbitrary memory corruption.") · Data Race Detector("memory usage may increase by 5-10x and execution time by 2-20x" · "only finds races that happen at runtime, so it can't find races in code paths that are not executed") · Go FAQ("We considered adding variant types to Go, but after discussion decided to leave them out because they overlap in confusing ways with interfaces.") · Python 표준 타입("Integers have unlimited precision.") · Node.js 22 CLI `--unhandled-rejections`("v15.0.0 Changed default mode to throw. Previously, a warning was emitted.") · The Rust Book 3.2("index out of bounds: the len is 5 but the index is 10" · "The program resulted in a runtime error" · "This check has to happen at runtime, especially in this case, because the compiler can't possibly know what value a user will enter" · release 에서 "two's complement wrapping") · Rust Reference("Other kinds of builds may result in panics or silently wrapped values on overflow, at the implementation's discretion.") · Kotlin 1.6 새 소식(`when` 문의 빠진 분기는 1.6 에서 경고, `when` 식은 오류) · Clang ASan 문서의 2x(묶음 04 에서 받은 원문). 수의 계산(`MAX_SAFE_INTEGER + 2` 는 …993 을 담지 못해 …992 · `-Xshare:off` 123~198ms 는 기본 59~105ms 의 약 2배)이 표 · 정답과 맞는다.

정답 3번의 셋째 예(Python `arr[-1]`)는 정리 글에 없지만, 질문이 바란 "예 둘"(JS · Java)은 정리 글 50줄에 있어 그대로 두었다.

다시 돌린 것: 없음(실험 1 · 2 는 Docker 이미지 기준이라 읽어서 대조했다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 제안 0 · 확인하지 못함 0.

### 22-ir-and-optimization

본 것: `2-summary.md` 300줄 · `1-question.md` 19줄 · `3-answer.md` 81줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:57 | 질문정답 | "… 백엔드가 기계어로 바꾼다(01의 파이프라인 그림)." → 뒤에 "가운데에 IR을 두면 "언어 N개 × CPU M개"를 프런트엔드 N개 + 백엔드 M개로 만들 수 있고, 미들엔드의 최적화는 한 번만 만들면 된다(LLVM이 이 구조다 — 01)." 를 더함 | 질문 1번이 "IR을 두는 이유 두 가지"를 묻고 정답의 둘째가 이 재사용인데, 정리 글에는 첫째(분석하기 쉬운 표현)만 있었다. 같은 문장이 `01-compile-interpret-jit` 정리 글 66줄에 있다("가운데 IR을 두면 "언어 N개 × CPU M개"를 N+M개 부품으로 만들 수 있다. LLVM이 이 구조다") | 고침 |
| `2-summary.md`:162 | 사실 | "… 초기값과 반복 횟수만으로 정할 수 있으면 그 계산으로 바꾼다. `-O1` 이상 기본." → "… 정할 수 있으면, 그 계산이 충분히 쌀 때 그 계산으로 바꾼다. `-O1` 이상 기본." | GCC 13.3 Optimize Options `-ftree-scev-cprop` — "replace uses of the final value by such a computation, provided it is sufficiently cheap. … Enabled by default at -O1 and higher."(<https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Optimize-Options.html>). 따옴표로 옮긴 문장에서 조건 하나가 빠져 원문보다 넓었다 | 고침 |
| `2-summary.md`:293 | 사실 | "Aho 외 『Compilers』(Dragon Book) 8·9장 `[?]`" — 장 번호를 대조하지 못했다 | 책의 공식 사이트가 이 PC 에서 인증서 오류로 열리지 않았다. `[?]` 를 그대로 두었다 | 확인하지 못함 |

대조했고 맞은 것: GCC 13.3 Optimize Options(`-ftree-dce` "enabled by default at -O1 and higher" · `-finline-small-functions` "when their body is smaller than expected function call code" · `-fira-algorithm` — "'priority', which specifies Chow's priority coloring, or 'CB', which specifies Chaitin-Briggs coloring. Chaitin-Briggs coloring is not implemented for all architectures, but for those targets that do support it, it is the default" · `-fdelete-null-pointer-checks` 는 묶음 04 에서 받은 원문) · LLVM LangRef("The 'phi' instruction is used to implement the φ node in the SSA graph representing the function.") · LLVM Passes `mem2reg`("by using dominator frontiers to place phi nodes, then traversing the function in depth-first order to rewrite loads and stores as appropriate. This is just the standard SSA construction algorithm to construct "pruned" SSA form.") · LLVM Code Generator("Greedy — The default allocator.") · N1570 §6.5.3.2 ¶4 와 각주 102 · §5.1.2.4 ¶25("Any such data race results in undefined behavior."). 수의 계산(N(N−1)/2 = 19,999,999,900,000,000 · 1312~1686ms ÷ 2억 = 6.6~8.4ns · `0x3039` = 12345 · `cmp $0x1,%rdi; sbb %eax,%eax` 는 0 일 때 −1)이 맞는다.

다시 돌린 것(gcc 13.3.0 · clang 18.1.3 · opt-18 — 글의 실험과 같은 판): `opt.c` 의 `-O0` / `-O2` 기계어와 `Inlining square/0 into use_square/1.` · `-O0 -fdump-tree-gimple -fdump-rtl-expand` 의 두 덤프와 GIMPLE 의 42 · `ssa.c` 세 단계의 LLVM IR(`%x.0 = phi i32 [ %a, %if.then ], [ %b, %if.else ]` · `%b.a = select i1 %tobool.not, i32 %b, i32 %a` 가 글자까지 같다) · 반복문 2억 회(`-O0` 약 1.4~1.5초, `-O2` 는 결과를 쓰든 안 쓰든 0.003~0.004ms · `final value replacement` 의 `* 19999999900000000` · 곱셈이 두 번째 `now()` 앞뒤 어디에 놓이는지는 다시 짠 코드에서 글과 달랐다 — 글의 `bench.c` 가 저장소에 없어 실험 기록은 그대로 두었다) · `status_of(NULL)` 다섯 빌드(SIGSEGV · 0 · −1 · SIGSEGV · −1)와 역참조 결과를 쓰는 판의 SIGSEGV · ASan · UBSan 의 문구 · `wait_for_stop` 의 `jmp` 자기 자신 · `DW_AT_producer`.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 제안 0 · 확인하지 못함 1.

### 23-jit-tiered-compilation-and-warmup

본 것: `2-summary.md` 293줄 · `1-question.md` 19줄 · `3-answer.md` 83줄.

**본 것 · 문제 없음.**

대조했고 맞은 것: jdk21u `compilationPolicy.hpp` 주석(다섯 단계의 정의 · "level 2 is generally faster than level 3 by about 30%" 와 "a method compiled with full profiling (level 3) is about 30% slower than a method at level 2" · "compiling it with C1 will yield the same code. In this case the method is compiled at level 1 instead of 4." · `i > TierXInvocationThreshold * s || (i > TierXMinInvocationThreshold * s && i + b > TierXCompileThreshold * s)` · "for 3->4 transition they come from MDO" · `b > TierXBackEdgeThreshold * s` · `s = queue_size_X / (TierXLoadFeedback * compiler_count_X) + 1` · "Compile queues are implemented as priority queues") · `globals.hpp`(`PerMethodRecompilationCutoff` 400 "After recompiling N times, stay in the interpreter" · `PerMethodTrapLimit` 100 "Limit on traps (of one kind) in a method" · `UseCodeCacheFlushing` true) · `codeCache.cpp`(`report_codemem_full` 의 두 문구 · `maybe_restart_compiler`) · `compileBroker.cpp` `handle_full_code_cache`(`UseCodeCacheFlushing` 이면 `stop_compilation`, 아니면 `disable_compilation_forever`) · `deoptimization.hpp`("Action_maybe_recompile, // recompile the nmethod; need not invalidate") · `sharedRuntime.cpp`(`set_to_megamorphic`) · JDK 21 `java` 문서("The default maximum code cache size is 240 MB; if you disable tiered compilation with the option -XX:-TieredCompilation, then the default size is 48 MB.") · JEP 483(Delivered, 24) · JEP 515(Delivered, 25 — "This will enable the JIT compiler to generate native code immediately upon application startup"). 수의 계산(머리 그림의 범위는 실험 1 의 두 표를 합친 것 · 코드 캐시 세 구역의 합 245,760Kb · 사용량 1,539Kb · 혼합 첫 200회 ÷ 단형 = 10.6~17.0배 · 재컴파일 뒤 2.7~3.9배)이 본문 · 정답과 맞는다.

다시 돌린 것(JDK 21.0.5 · `-XX:ActiveProcessorCount=2` — 글은 21.0.12 의 컨테이너): `PrintFlagsFinal` 의 임계값 여덟과 `CICompilerCount = 2` · `ReservedCodeCacheSize = 251658240` · `TypeProfileWidth = 2` · `ReservedCodeCacheSize=2m` 의 거부 문구(글자까지 같다) · 실험 1 의 꼴(기본 3.4us ≈ C1만 3.9us ≪ `-Xint` 73us · 101~1000 구간에서 기본 11.6us > C1만 3.9us · `PrintCompilation` 의 여섯 줄이 같은 차례) · 실험 2 의 꼴(단형 1.7us → 혼합 첫 200회 30us → 재컴파일 뒤 10us · `trap_bci=27 class_check maybe_recompile` 두 줄 · `Deopt$Sq::area (10 bytes) inline (hot)` → `Deopt$Shape::area (0 bytes) virtual call`).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 제안 0 · 확인하지 못함 0.

### 24-aot-native-image-and-startup

본 것: `2-summary.md` 283줄 · `1-question.md` 19줄 · `3-answer.md` 73줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:87 | 낡음 | "JEP 544(열람 시 Targeted, Release 28)" → "JEP 544(2026-12 열람 시 Completed, Release 28 — JDK 28의 GA 일정은 2027-03)" | JEP 544 머리 — "Status Completed · Release 28 · Updated 2026/11/11"(<https://openjdk.org/jeps/544>). JDK 28 프로젝트 쪽 — "JDK 28 is in Rampdown Phase One. The overall feature set is frozen." · Features 에 "544: Ahead-of-Time Code Compilation" · Schedule "2027/03/09 General Availability"(<https://openjdk.org/projects/jdk/28/>) | 고침 |
| `2-summary.md`:279 | 낡음 | 근거 목록의 "JEP 544(열람 시 Targeted, Release 28)" → "JEP 544(2026-12 열람 시 Completed, Release 28)" | 위와 같다 | 고침 |
| `2-summary.md`:92 | 질문정답 | "… **클래스패스에는 JAR만**(디렉터리 불가). 사용자 정의 클래스 로더가 …" → "… **클래스패스에는 JAR만**(디렉터리 불가), 일관된 모듈 옵션. GC와 main 클래스는 달라도 된다. 사용자 정의 클래스 로더가 …" | 질문 6번("무엇을 맞춰야 하나")의 정답이 "일관된 모듈 옵션" 과 "GC와 main 클래스는 달라도 된다" 를 드는데 정리 글의 조건 줄에는 없었다. JEP 483 — "All runs must have consistent module options on the command line, and consistent module graphs." · "training and subsequent runs may use different garbage collectors. Another useful exception is that training and subsequent runs may use different main classes"(<https://openjdk.org/jeps/483>) | 고침 |
| `2-summary.md`:81 ~ 87 (표) | 구조 | 표에 JDK 26 의 줄이 없다. 안: "+ 메서드 프로파일" 과 "+ 컴파일된 코드" 사이에 "JEP 516 — Ahead-of-Time Object Caching with Any GC(JDK 26)" 한 줄 | JDK 26 프로젝트 쪽 Features 에 "516: Ahead-of-Time Object Caching with Any GC"(<https://openjdk.org/projects/jdk/26/>). 표의 줄을 더하면 질문 7번의 사슬("CDS → AppCDS → AOT 캐시 → 프로파일 → 컴파일된 코드")과 줄 수가 달라져 고치지 않았다 | 제안 |

대조했고 맞은 것: JEP 483(약 600개 JDK 클래스 · 0.031초 → 0.018초 · 42% · 11.4MB · PetClinic 3.2.0 · 약 21,000 클래스 · 4.486초 → 2.604초 · 130MB · "same JDK release … same hardware architecture … and operating system" · "Class paths must contain only JAR files" · "appended to the training class path" · "issues a warning and ignores the cache" · "-XX:AOTMode=on should be used with care" · "(Update: As of JDK 27, -XX:AOTMode=on is now -XX:AOTMode=required.)") · JEP 515 · JEP 514(Delivered, 25) · JEP 310(10) · JEP 350(13) · JEP 544("If the workload changes in production, regenerate native code dynamically") · GraalVM Native Image 문서(지금의 판 GraalVM 25 — "A native executable includes only the code required at run time, that is the application classes, standard-library classes, the language runtime, and statically-linked native code from the JDK." · "Only reachable elements are included in the final image. Once a native image is built, no new elements can be added at run time, for example, through class loading. We refer to this constraint as the closed-world assumption." · "The static class initializer of build-time initialized classes executes on the JVM running the image build." · "When native image starts up, it copies the initial image heap from the binary." · `System.getProperty("message")` 예 · "the call to Class#forName will be transformed into throw ClassNotFoundException("Foo")" · 상수의 정의 · `META-INF/native-image/<groupId>/<artifactId>/` · "MissingReflectionRegistrationError which extends java.lang.Error and should not be handled" · "Native Image is migrating to the more user-friendly implementation of reachability metadata" · `--exact-reachability-metadata` · `-XX:MissingRegistrationReportingMode=Warn` · Build Output 의 `25.5s` · `Peak RSS: 2.14GiB` · 6.88MiB · "36 available processor(s)" · "30.00GiB of memory" · "dedicated mode (which uses 85% of system memory) in containers or CI environments (when the $CI environment variable is set to true), but never more than 30GiB" · PGO 의 "it is difficult to generate machine code of the same quality as a JIT compiler" · "PGO is not available in GraalVM Community Edition.") · Spring Boot 문서("GraalVM is not directly aware of dynamic elements of your code and must be told about reflection, resources, serialization, and dynamic proxies." · "The application classpath is fixed at build time and cannot change." · "There is no lazy class loading" · "The Spring @Profile annotation and profile-specific configuration have limitations." · "Properties that change if a bean is created are not supported (for example, @ConditionalOnProperty and .enabled properties)." · 힌트 파일 셋의 이름) · JDK 21 `java` 문서("about 1300 core library classes" · "Neither the class path … nor the module path … can contain non-empty directories.").

다시 돌린 것(JDK 21.0.5 — 글은 21.0.12 의 컨테이너): 실험 1 의 꼴 — 디렉터리 클래스패스의 `[error][cds] Error: non-empty directory 'out'` · 로드된 클래스와 아카이브에서 온 수가 끔 737 / 0 · 기본 704 / 699 · AppCDS 634 / 632(글은 735 / 0 · 702 / 698 · 632 / 630 — 판이 달라 둘씩 다르고 모양은 같다) · 끔이 기본의 약 2배. 실험 2 의 모형은 코드의 일부만 글에 있어 읽어서 대조했다. Native Image 는 이 PC 에도 없다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 2 · 이해 0 · 문장 0 · 제안 1(구조) · 확인하지 못함 0.

### 25-lto-pgo-and-binary-size

본 것: `2-summary.md` 273줄 · `1-question.md` 19줄 · `3-answer.md` 71줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:182 | 이해 | "큰 프로그램에서는 디버그 정보가 크기의 약 4/5였다." → "큰 프로그램에서는 디버그 정보와 심볼이 크기의 약 4/5였다." | 바로 위 표의 주석이 "약 79%가 디버그 정보·심볼"이다. 79% 는 strip 이 지운 몫(13,309,872 → 2,762,888)이고, strip 은 디버그 절과 함께 심볼 테이블도 지운다(같은 글 87 ~ 92줄) | 고침 |

대조했고 맞은 것: GCC 13.3 Optimize Options(`-flto` — "it generates GIMPLE (one of GCC's internal representations) and writes it to special ELF sections in the object file. When the object files are linked together, all the function bodies are read from these ELF sections and instantiated as if they had been part of the same translation unit." · "-flto and optimization options should be specified at compile time and during the final link" · "Use -flto=auto to use GNU make's job server, if available, or otherwise fall back to autodetection of the number of CPU threads" · `-flto-partition` "The default value is 'balanced'" · `-ffunction-sections` "Together with a linker garbage collection (linker --gc-sections option) these options may lead to smaller statically-linked executables (after stripping)." · `-fprofile-partial-training` "With -fprofile-use all portions of programs not executed during train run are optimized agressively for size rather than speed. … This leads to better performance when train run is not representative but also leads to significantly bigger code." · `-fprofile-use` 가 켜는 옵션 목록) · GCC 13.3 Instrumentation Options(`-fprofile-arcs` "Only arcs that are not on the spanning tree have to be instrumented" · "Each object file's auxname is generated from the name of the output file, if explicitly specified and it is not the final executable" · `-fprofile-dir` "Set the directory to search for the profile data files in to path.") · Clang ThinLTO("monolithic LTO implements this by merging all input into a single module, which is not scalable in time or memory, and also prevents fast incremental compiles" · "only the summaries are read and merged into a combined summary index" · "all transformations, including function importing, occur later when the modules are optimized in fully parallel backends" · gold 플러그인) · LLVM "How To Build Clang and LLVM with Profile-Guided Optimizations"("PGO does best when the profiles gathered represent how the user plans to use the compiler. Notably, highly accurate profiles of llc building x86_64 code aren't incredibly helpful if you're going to be targeting ARM.") · GNU ld `--gc-sections` · `--gc-keep-exported`("intended to be used for executables where unreferenced sections would otherwise be garbage collected regardless of the external visibility") · GNU `size`("The Berkeley style output counts read only data in the text column"). 수의 계산(275.8초 ÷ 61 = 4.5초 · 합 276초와 204초 · 최대 RSS 184.6 ÷ 31.7 = 5.8배 · strip 이 지운 몫 79.2% · text 2,750,940 → 1,183,695 는 57.0% 감소)이 본문 · 정답과 맞는다.

다시 돌린 것(gcc 13.3.0 · clang 18.1.3 — 글의 실험과 같은 판, 코드는 글의 조각으로 다시 짰다): 실험 1(`-O2` 의 `call <scale>` 과 남은 심볼 둘 · `-flto` 의 `lea 0x1(%rdx,%rdx,2)` 와 심볼 없음 · `.gnu.lto_*` 절 15개 · `--gc-sections` 에서 `unused_helper` 만 사라짐 · ThinLTO 의 `LLVM IR bitcode` 와 `call scale` 없음 · `scale` 심볼 남음) · 실험 3(`path_b` 의 명령 수와 벡터 명령 수가 PGO 없음 37 · 20, 대표 훈련 83 · 21, 비대표 훈련 20 · 0, 부분 훈련 옵션 83 · 21 — 글은 37 · 20, 85(재빌드 83) · 21, 21 · 0, 83 · 21 · 비대표 훈련이 약 2배 느림) · 실험 4 의 작은 프로그램(strip 뒤 14,472바이트 · `-static` 약 785KB · strip 뒤 약 707KB). 실험 2(생성 파일 61개)는 글에도 생성 코드가 없어 읽어서 대조했다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 제안 0 · 확인하지 못함 0.

### 묶음 05 의 합

- 본 줄: 1,867줄(334 · 400 · 395 · 375 · 363).
- 합: 사실 1 · 질문정답 2 · 낡음 2 · 이해 1 · 문장 1 · 제안 1(구조) · 확인하지 못함 1. 질문의 글(`1-question.md`)은 고치지 않았다.
- 검사: `notes-check.yml` 의 명령 넷이 통과했다 — `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다).
- 기계 확인: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 10 · 10 · 10 · 10)와 정답 절의 수 · 파일 목록이 `origin/main` 과 같다.

### 출처 대조 (묶음 05)

고친 것 일곱(사실 1 · 질문정답 2 · 낡음 2 · 이해 1 · 문장 1)을 모두 다시 보았다. JEP 483 · JEP 544 · JDK 28 프로젝트 쪽 · GCC 13.3 Optimize Options 를 새로 받아 대조했고, 되돌린 것은 없다. 고친 줄과 이어진 곳에서 다음 셋을 바로잡았다.

- 21 `2-summary.md`:183 (사실) — 다듬은 문장의 앞부분 "받은 `err`를 안 쓰면 컴파일을 거부하므로 "받고 잊기"는 막는다"가 넓다. 앞에서 `if err != nil` 로 한 번 쓴 `err` 에 `b, err := strconv.Atoi("12a")` 로 다시 받고 확인하지 않은 코드는 컴파일되고 `0` 을 낸다(돌려서 확인. 한 번도 안 쓰면 `declared and not used: err`) → "선언한 `err`를 한 번도 안 쓰면 … 일부 막는다. 그러나 앞에서 이미 쓴 `err`에 다시 받고 잊는 것과 "아예 `_`로 버리기"는 막지 않는다."
- 21 `3-answer.md`:41 (질문정답) — 정답 4번의 같은 말을 위와 맞췄다.
- 25 `2-summary.md`:195 (이해) — "디버그 정보를 분리한다 … (실험 4: 약 79%)"가 182줄에서 고친 것과 어긋났다(79% 는 심볼까지 지운 몫) → "(실험 4: 심볼까지 strip해 약 79%)".

다시 돌린 것: gcc 13.3.0 의 `-O1 -fdump-tree-sccp-details` 에서 `final value replacement` 와 `* 19999999900000000` · strip 이 지운 몫 79.2% 와 text 감소 57.0% 의 계산.

### 다음 묶음이 알아야 할 것 (묶음 05 뒤)

- 21 ~ 25 도 사실 틀림은 없었다. 걸린 꼴은 (1) "열람 시 Targeted" 처럼 열람한 때의 상태를 적은 JEP — 머리의 Status 와 그 판의 프로젝트 쪽(`openjdk.org/projects/jdk/<판>/`)을 함께 본다 (2) 정답에만 있고 정리 글에 없는 답(질문이 "두 가지" · "무엇을 맞춰야 하나"처럼 수와 범위를 묻는 곳) (3) 따옴표로 옮긴 옵션 설명에서 조건이 빠짐이다.
- `26-pl-symptom-index` · `27-pl-incidents` 가 이 묶음의 글(JEP 544 · AOT 캐시 · `-fprofile-partial-training`)을 다시 적으면 여기서 고친 꼴과 맞춘다. 묶음 04 가 남긴 26 의 "공용 풀 병렬도" 줄도 아직 남아 있다.
- gcc 13.3.0 · clang 18.1.3 · opt-18 실험은 글과 판이 같아 글자까지 다시 나온다. JDK 실험은 21.0.5 로 꼴만 대조된다(클래스 수 같은 수는 판마다 둘씩 다르다). kotlinlang.org 의 문서 쪽은 본문이 스크립트로 그려져 `curl` 로는 비어 있다 — 문서 저장소의 마크다운 원문(`docs/topics/whatsnew/`)으로 읽는다.

## 묶음 06 (2026-12-23) — 26 ~ 28

기준 `origin/main` = `a6b11ef7`(앞 묶음의 끝 `936bc2cd` 위에서 시작). 검사기 기준 수(시작 전) 873 PASS / 0 FAIL. 이 세 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 돌려 본 것은 JDK 21.0.5 · 25.0.1(SDKMAN) · ASM 9.7.1 · 9.8 · 9.10(Maven Central 의 jar)이다(글의 실험 기록은 그때의 판으로 돌린 것이라 수를 고치지 않았다). 받아 둔 출처 원문은 저장소에 싣지 않았다.

### 26-pl-symptom-index

본 것: `2-summary.md` 551줄 · `1-question.md` 18줄 · `3-answer.md` 77줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:322 | 낡음 | "단 공용 풀 병렬도가 2 미만이면 `CompletableFuture`의 async 메서드는 작업마다 새 스레드를 만든다(Java 21 API 문서). 16 실험 3: …" → "단 JDK 24까지는 공용 풀 병렬도가 2 미만이면 … 만든다(Java 21 API 문서). JDK 25부터는 병렬도와 상관없이 늘 공용 풀에서 돈다(JDK 25 릴리스 노트 JDK-8319447). 16 실험 3(JDK 21): …" | JDK 25 릴리스 노트 "Updates to ForkJoinPool and CompletableFuture (JDK-8319447)" — "all async methods without an explicit Executor are performed using the ForkJoinPool common pool. This differs to previous releases where a new thread was created for each async task when the ForkJoinPool common pool was configured with parallelism less than 2."(<https://www.oracle.com/java/technologies/javase/25-relnote-issues.html>). jdk21u `CompletableFuture.java` 에는 `USE_COMMON_POOL` 이 있고 jdk25u 에는 없다. 묶음 04 가 16 에서 고친 꼴과 맞췄다 | 고침 |
| `3-answer.md`:71 (8번) | 낡음 | "16 실험 3처럼 코어 수에 따라 공용 풀 병렬도가 달라, 코어가 많은 서버에서만 정지가 나타날 수도 있다(…1~2ms)." → "16 실험 3(JDK 21)처럼 … JDK 24까지는 코어가 많은 서버에서만 정지가 나타날 수도 있다(…1~2ms). JDK 25부터는 병렬도 1이어도 공용 풀을 쓰므로 코어가 적을수록 더 오래 막힌다." | 위와 같다. 묶음 04 의 다시 돌린 결과(JDK 25.0.1 · 코어 2 에서 가벼운 작업 약 4초 대기)와 16 의 정리 글 · 정답에 맞췄다 | 고침 |
| `2-summary.md`:238 | 낡음 | "서버급 판정(CPU ≥ 2, 메모리 ≥ 1792MB)에서 떨어져 기본 수집기가 바뀜" → 그 뒤에 "(JDK 26까지 — JDK 27부터는 지정하지 않으면 늘 G1, JEP 523)" 을 더함 | JEP 523 "Make G1 the Default Garbage Collector in All Environments"(Closed / Delivered · Release 27 — "If you do not specify a garbage collector on the command line then the JVM will always select G1, regardless of the number of processors and the available physical memory.", <https://openjdk.org/jeps/523>). 묶음 03 이 11 에서 고친 꼴과 맞췄다 | 고침 |
| `2-summary.md`:97 | 낡음 | "배포 전 검증에서 `-XX:AOTMode=on`으로 실패하게" → "배포 전 검증에서 `-XX:AOTMode=on`(JDK 27부터는 `-XX:AOTMode=required`)으로 실패하게" | JEP 483 의 갱신 메모 — "(Update: As of JDK 27, -XX:AOTMode=on is now -XX:AOTMode=required.)"(<https://openjdk.org/jeps/483>). 같은 쪽의 "If the cache file is unusable or does not exist then HotSpot issues a warning message and continues" 는 글의 "경고만 내고 계속 실행"과 같다. 24 의 장애 6 은 이미 이 메모를 적고 있다 | 고침 |
| `2-summary.md`:43 ~ 57 (0절의 표) | 이해 | 6절 행의 노트 목록이 "(02,01,23,17,22,25)"인데 6절의 표에는 08-5 · 15-1 · 15-4 · 21-5 · 24-2 · 24-3 의 행도 있다. 안: 목록에 08 · 15 · 21 · 24 를 더하거나 "주로"를 붙인다 | 6절의 트리와 표를 leaf 번호로 세어 보았다. 표의 칸은 "단계(노트)"라 대표만 든 것으로도 읽힌다 | 제안 |
| `2-summary.md`:239 | 낡음 | "`java.lang.Long`(개당 24B) … 헤더 12B + 패딩 4B + 값 8B + 참조 4B"는 12 실험 2(JDK 21)의 수로 맞다. 안: "JDK 27부터는 헤더가 8B 라 `Long` 이 16B"라는 한 구절을 더한다(묶음 03 이 12 에 넣은 줄과 같은 꼴) | JEP 534(Release 27) — 묶음 03 의 12 절에 적은 근거. 이 행은 "(12 실험 2)"라고 실험을 밝히고 있어 틀린 글은 아니다 | 제안 |

문장 다듬기: 6줄. 대표 셋 — `2-summary.md`:92 "클래스패스 앞의 jar가 이김" → "클래스패스에서 앞에 놓인 jar가 쓰임" · :191 "바닥선은 평평한데 멈춤이 길면" → "바닥선은 그대로인데 멈춤이 길면" · :390 "같은 입력이 새 인스턴스도 같은 방식으로 묶는다(해석)" → "같은 입력이 새 인스턴스의 코어도 같은 방식으로 붙잡는다(해석)". 나머지 셋은 :247 · :510 의 "평평" → "그대로", :517 의 "묶는다" → "코어도 붙잡는다".

대조했고 맞은 것: leaf 표기 `NN-k` 전부 — 01 ~ 25 의 「장애 시나리오와 대처」 제목을 뽑아 표 · 트리의 leaf 번호와 맞춰 보았다(어긋난 번호를 찾지 못했다). 행의 수치는 leaf 의 정리 글에서 그 수를 찾아 대조했다(08 의 5,181 ~ 5,272 는 leaf 의 5181 · 5244 ~ 5272 · 14 실험 3 의 156 ~ 173ms 와 1 ~ 4ms · 11 실험 3 의 35 ~ 38회 중 35 ~ 37회 · 23 실험 2 의 1.86 ~ 2.30µs 와 5.98 ~ 8.42µs · 10 실험 2 의 61M->61M(63M) · 28초 중 27초 · 01 · 02 · 03 · 07 · 09 · 12 · 13 · 15 · 16 · 17 · 18 · 19 · 20 · 21 · 22 · 24 · 25 에서 옮긴 수도 leaf 에 그대로 있다). JEP 358(Release 14 — "the variable name if a local variable table is available, otherwise "<parameter i>" or "<local i>"") · JEP 491("eliminate nearly all cases", Release 24) · 다른 묶음이 대조한 jdk21u `globals.hpp` 의 세 기본값.

다시 돌린 것: 실험 「JDK 21에서 각 증상의 첫 줄」을 같은 꼴로 다시 짜 JDK 21.0.5 · 25.0.1 로 — CCE 의 문구와 `frames=8` · 맨 위가 꺼낸 줄 · NPE 의 `because "<local1>" is null` · ASE `java.lang.Integer` · SOE `frames=1024` 와 깊이 21,426 / 21,491 · 스트림 `frames=12` · 정규식 SOE 의 맨 위 `Pattern$Loop.match`(21) / `Pattern$GroupTail.match`(25) · `[ab]*` 10만 자 성공. 모두 글의 관찰과 같은 쪽이다(`NoSuchMethodError` 의 jar 바꿔 끼우기는 19 실험 1 과 같은 실험이라 다시 돌리지 않았다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 4 · 이해 0 · 문장 6 · 구조 제안 2(이해 1 · 낡음 1) · 확인하지 못함 0.

### 27-pl-incidents

본 것: `2-summary.md` 435줄 · `1-question.md` 18줄 · `3-answer.md` 67줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:27 (3번) | 낡음 | "16-2(코어 수에 따라 공용 풀 크기가 달라 정지가 운영에서만)." → "16-2(코어 수에 따라 공용 풀 크기가 달라 정지가 운영에서만 — JDK 24까지의 동작)." | 26 의 322줄과 같은 근거(JDK 25 릴리스 노트 JDK-8319447). JDK 25 부터는 코어가 적은 쪽이 더 오래 막혀 "운영에서만"이 성립하지 않는다 | 고침 |
| `2-summary.md`:186 | 이해 | "하위 구간(풀·슬랩·`ByteBuffer.slice` 없이 offset으로 나눈 버퍼)" → "하위 구간(풀·슬랩(slab — 같은 크기의 칸으로 미리 잘라 둔 메모리 덩어리)·…)" | "슬랩"이 이 글에서 풀이 없이 한 번 나온다 | 고침 |

문장 다듬기: 3줄 — `2-summary.md`:101 · :157 "자기 로컬 코드" → "직접 짠 로컬 코드"(둘) · :279 "**어떤 엔진·어떤 생성 코드**인지가 장애를 갈랐다" → "…인지에 따라 장애가 났다".

대조했고 맞은 것: Cloudflare 2017-02-23 보고서 — 표의 따옴표 여덟("corrupted web pages being returned by some HTTP requests" · "running past the end of a buffer and returning memory that contained private information such as HTTP cookies, authentication tokens, HTTP POST bodies, and other sensitive data" · "around 1 in every 3,300,000 HTTP requests"와 0.00003% · "reaching the end of a buffer was checked using the equality operator and a pointer was able to step past the end of the buffer" · "Had the check been done using >= instead of == jumping over the buffer end would have been caught" · "The equality check is generated automatically by Ragel and was not part of the code that we wrote" · "for many years" · "Ragel itself gives the user a lot of control of the movement of those pointers"), `p will be pe + 1 internally`, 발현 조건 셋(깨진 `script` · `img` 태그 · 4k 미만 "otherwise NGINX would crash" · 두 파서), 0.06%, `last_buf` 와 `eof`, 타임라인의 시각 아홉(0011 · 0032 · 0119 · 0424 · 0722 · 2159 · 1803 과 날짜 셋 — 원문도 "Automatic HTTP Rewrites enabled"라고 적는다), "47 minutes" 와 "3h05m later", "roughly three hours", "under 7 hours", 770 URI · 161 도메인, `SAFE_CHAR` 의 `p < pe`, 끝의 "This post was updated to reflect updated information." · Ragel 공식 쪽("Ragel compiles executable finite state machines from regular languages." · 예시의 `if ( ++p == pe ) goto out0;`) · NVD API(게시 2014-04-07T22:55 · 마지막 수정 2026-06-17 — 오늘도 같다 · "OpenSSL 1.0.1 before 1.0.1g" · "buffer over-read, as demonstrated by reading private keys, related to d1_both.c and t1_lib.c" · CWE-125 · CVSS 3.1 7.5 와 벡터 · KEV 2022-05-04) · OpenSSL 권고 원문 전체 · 수정 커밋 `96db9023`(제목 "Add heartbeat extension bounds check." · 작성 시각 `Sun, 6 Apr 2014 00:51:06 +0100` · `1 + 2 + payload + 16 > s->s3->rrec.length` 와 "silently discard per RFC 6520 sec. 4") · 1.0.1f `ssl/t1_lib.c` 의 `memcpy(bp, pl, payload)` · npm 블로그("272 other packages" · "This impacted many thousands of projects." · "Shortly after 2:30 PM (Pacific Time) on Tuesday, March 22 … hundreds of failures per minute" · "Within ten minutes" · "version 1.0.0" · "a number of dependency chains, including babel and atom, were bringing it in via line-numbers, which explicitly requested 0.0.3" · "unprecedented" · 4:05 PM · 4:55 PM · "The duration of the disruption was 2.5 hours." · "Unrestricted un-publishing caused a lot of pain." · "March 23rd, 2016 6:21pm @izs") · npm Unpublish Policy(72시간 · "no other packages in the npm Public Registry depend on it" · "less than 300 downloads over the last week" · "a single owner/maintainer" · "Once package@version has been used, you can never use it again.") · Cloudflare 2019-07-02 보고서("27 minutes" · `.*(?:.*=.*)` · "uses backtracking for matching and has no mechanism to protect against a runaway expression") · Java SE 21 `ByteBuffer.slice(int, int)`(Since 13). 글 안의 가리킴말(20 의 3 · 4 · 5절 · 02 의 3 · 6절 · 19 의 2 · 3 · 6절 · 20 실험 3 의 출력 네 줄 · leaf 번호)도 맞다.

다시 돌린 것: `Echo.java` 를 같은 꼴로 다시 짜 JDK 21.0.5 로 — (a) `ArrayIndexOutOfBoundsException: arraycopy: last source index 40 out of bounds for byte[5]` · (b) `"ping!...user_002 cookie=FAKE-SESSION-000"` · (c) `claimed 40 > actual 5` · `"ping!"` — 글자까지 같다. 적용 2 의 `LengthPrefixed` 는 `javac -Xlint:all` 경고 없이 컴파일되고 `remaining=5` · `IndexOutOfBoundsException` · `declared 40 > actual 5` · `countTags("<a<")` = 2 이며, 풀 전체를 넘기면 부풀린 선언 길이 40 이 통과한다(글의 주석과 같다). `leftpad/model.py` 는 코드 전체가 글에 없어 표의 다섯 줄을 `deps` 로 손으로 따라가 대조했다(`app_002` 는 t1 에서 `fmt_lib → pad@>=0.0.3` 에서, 1.0.0 이 생긴 t2 에서는 `editor → numbers → pad@0.0.3` 에서 막힌다 — 너비 우선의 차례로 따지면 글의 출력과 같다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 3 · 구조 제안 0 · 확인하지 못함 0.

### 28-bytecode-reading-and-asm

본 것: `2-summary.md` 358줄 · `1-question.md` 19줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:345 | 사실 | "ASM 사용처 목록에 "Byte Buddy (dynamic class generation), which Mockito uses"로 나온다." → "ASM 사용처 목록에 "Byte Buddy, to dynamically generate classes, itself used in other projects such as Mockito (to generate mock classes)"로 나온다." | ASM 공식 쪽(<https://asm.ow2.io/>) — "Byte Buddy , to dynamically generate classes , itself used in other projects such as Mockito (to generate mock classes), Gradle , to generate some classes at runtime." 따옴표 안의 글이 원문에 없는 문장이었다(뜻은 같다) | 고침 |
| `2-summary.md`:350 | 이해 | "`Class` 속성이 서술자로 저장된다는 §4.7.16.1의 원문은 이 노트에서 읽지 못했다 [?] — 대신 실험 1·4의 출력(`Ldep/OrderHandler;`)으로 확인했다." → "`Class` 속성이 서술자로 저장된다는 것은 §4.7.16.1에 있다 — `class_info_index`가 가리키는 상수 풀 항목은 "a CONSTANT_Utf8_info structure (§4.4.7) representing a return descriptor (§4.3.3)"다. 실험 1·4의 출력(`Ldep/OrderHandler;`)과 맞는다." | JVMS SE 25 §4.7.16.1 — "The class_info_index item denotes a class literal as the value of this element-value pair. … The constant_pool entry at that index must be a CONSTANT_Utf8_info structure (§4.4.7) representing a return descriptor (§4.3.3)."(<https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-4.html>) | 고침 |
| `2-summary.md`:346 | 이해 | "Javassist: 자바 소스 문자열로 메서드 본문을 줄 수 있는 바이트코드 편집 라이브러리 [?]." → "…라이브러리(Javassist README — "specify inserted bytecode in the form of source text; Javassist compiles it on the fly")." | jboss-javassist/javassist `README.md` — "You can even specify inserted bytecode in the form of source text; Javassist compiles it on the fly." | 고침 |
| `3-answer.md`:83 (10번) | 질문정답 | "소스 문자열로 메서드 본문을 주고 싶을 때: Javassist [?]." → "…: Javassist." | 위와 같다 — 정리 글에서 물음표를 뗀 것에 맞췄다 | 고침 |
| `2-summary.md`:295 | 이해 | "`net.bytebuddy.jar.asm` 등 [?])." → "`net.bytebuddy.jar.asm` 등 — Byte Buddy는 빌드 설정에서 ASM을 이 패키지로 옮겨 싣는다)." | raphw/byte-buddy `byte-buddy/pom.xml` — `<shade.asm.target>net.bytebuddy.jar.asm</shade.asm.target>`. `org.springframework.asm` 은 Spring 소스의 `package-info.java` 로 대조했다 | 고침 |
| `1-question.md`:5 (1번) | 질문정답 | 질문은 "이유 두 가지"를 묻는데 정리 글의 「해결하는 문제」는 셋(비싸다 · static 초기화가 실행된다 · 선택 의존성이 없으면 실패한다)을 들고, 정답은 앞의 둘을 하나로 묶고 비용 수치를 셋째 줄로 적는다. 안: 정답의 첫 줄 머리에 "(비용과 초기화)"처럼 묶음을 밝힌다 | 질문의 글은 틀렸을 때만 고친다. 정답의 두 묶음이 정리 글의 셋을 다 담고 있어 풀 수 없는 질문은 아니다 | 제안 |

문장 다듬기: 0줄.

대조했고 맞은 것: ASM 공식 쪽("ASM is an all purpose Java bytecode manipulation and analysis framework" · "designed and implemented to be as small and as fast as possible" · 사용처의 OpenJDK · Groovy · Kotlin · Jacoco · Byte Buddy · Gradle) · versions 쪽(9.7.1 — 6 October 2024 · V24, 9.8 — 29 March 2025 · V25, 9.9 — 4 October 2025 · V26, 9.10 — 14 May 2026 · V27, 9.11 — 4 October 2026 · V28 "(no support of preview features yet)", 맨 위가 17 October 2026 의 9.11.1 — 오늘도 그것이 최신이다) · developer guide("This package does not depend on the other ones and can be used alone." · "a DOM-like API on top of the SAX-like API provided by the core package. It can be used to implement complex class transformations, for which the core package would be too complicated to use." · "The conversion of compiled classes to visit events is done by only one class, namely the ClassReader class" · `SymbolTable` 의 "hash set of Symbol") · JEP 484(Closed / Delivered · Release 24 · "the class-file format is evolving more quickly than in the past, due to the six-month release cadence of the JDK" · "a class-file library that they can trust is up-to-date with the running JDK" · "It also bundles ASM to implement tools such as jar and jlink") · JVMS SE 25 §4.1("in the range 45 through 69, inclusive") · Java SE 25 `MethodHandles.Lookup#defineClass`("with the same class loader and in the same runtime package and protection domain as this lookup's lookup class") · spring-framework 의 상위 저장소 `main`(오늘) — `asm/package-info.java` 의 문장 · `ClassReader` 의 `SPRING PATCH: leniently try to parse newer class files as well` 과 주석 처리된 `> Opcodes.V27` · `cpInfoOffsets` · `Opcodes` 의 `ASM10_EXPERIMENTAL` 패치 · `SpringAsmInfo.ASM_VERSION` · `ClassWriter#getClassLoader` 의 패치와 `getCommonSuperClass` 의 주석("The default implementation of this method loads the two given classes") · `Class.forName(…, false, classLoader)` 와 `TypeNotPresentException` · `SymbolTable` 의 "does not contain duplicated entries" · `SimpleMetadataReader` 의 세 `SKIP_` 와 "probably due to a new Java class file version that is not supported yet" · `MergedAnnotationReadingVisitor` · `ClassFileAnnotationDelegate`(`@since 7.0` · "Non-loadable annotation type -> ignore." · `resolveTypeName`) · `spring-core.gradle` 의 `releaseVersions 21, 24` · `ClassPathScanningCandidateComponentProvider` 의 `new CachingMetadataReaderFactory(resourceLoader)` · `DebuggingClassWriter` 의 `new ClassWriter(flags)` · `TypeMappedAnnotation`(`adapt` 의 `ClassUtils.forName(str, getClassLoader())` · `getMetaSource()` · `getRoot()` 는 `this.classLoader` 를 넘기고, 메타 어노테이션으로 다시 잇는 `createIfPossible` 은 오늘도 로더 자리에 `null` 을 넘긴다 — 글의 장애 3 이 상위 저장소에서 아직 그대로다).

다시 돌린 것: 실험 1 · 3 · 4 를 같은 꼴로 다시 짜 JDK 25.0.1 + ASM 9.10 으로 — `magic=CAFEBABE major=69` · `handler = Ldep/OrderHandler; (Type) -> getClassName()=dep.OrderHandler` · static 초기화의 차례 · `TypeNotPresentException: Type dep.OrderHandler not present` · `c1 == c2 ? false` · `Cannot cast dep.OrderHandler to dep.OrderHandler` · 266 bytes · `OfClassImpl[className=Ldep/OrderHandler;]` 가 글자까지 같다. 실험 2 도 ASM 9.7.1 · 9.8 로 네 줄이 같다. 실험 5(spring-core 7.1.0-SNAPSHOT jar)는 그 jar 가 없어 돌리지 않고, 수의 앞뒤(1237 − 11 = 1226 · 401 / 63 ≒ 6.4)만 대조했다.

갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1(질문정답) · 확인하지 못함 0.

### 묶음 06 의 합

- 본 줄: 1,627줄(646 · 520 · 461).
- 합: 사실 1 · 질문정답 1 · 낡음 5 · 이해 4 · 문장 9 · 제안 3(이해 1 · 낡음 1 · 질문정답 1) · 확인하지 못함 0. 질문의 글(`1-question.md`)은 고치지 않았다.
- 기계 확인: 세 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(9 · 9 · 10)와 정답 절의 수(9 · 9 · 10) · 파일 목록이 `origin/main` 과 같다.
- 검사: `notes-check` 의 명령 넷 통과 — 검사기 테스트 335 OK · 동기화 테스트 35 OK · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 같음.

### 출처 대조 (묶음 06)

고친 것 스물(사실 1 · 질문정답 1 · 낡음 5 · 이해 4 · 문장 9)을 모두 다시 보았다. JDK 25 릴리스 노트 · JEP 483 · JEP 523 · ASM 공식 쪽 · JVMS SE 25 4장 · Javassist README · Byte Buddy `pom.xml` · jdk21u 와 jdk25u 의 `CompletableFuture.java` · jdk27u 의 `gcConfig.cpp` 를 새로 받아 대조했고, 되돌린 것은 없다. 다음 둘을 바로잡았다.

- 26 `3-answer.md`:71 (낡음) — "JDK 25부터는 … 코어가 적을수록 더 오래 막힌다"가 넓다. JDK 25.0.1 에서 1초 블로킹 4개 뒤의 가벼운 작업은 코어 1 · 2 가 똑같이 약 4초(둘 다 병렬도 1)이고, 블로킹이 1개면 코어 3 · 4 · 8 모두 기다리지 않는다 → "막는 작업 수가 같으면 워커가 적은(코어가 적은) 쪽이 더 오래 막힐 수 있다."
- 27 `2-summary.md`:279 (문장) — "…인지에 따라 장애가 났다"가 원문의 "갈랐다"를 잃었다 → "…인지에 따라 장애가 나느냐가 갈렸다."

다시 돌린 것: 공용 풀 대기를 JDK 21.0.5 · 25.0.1 에서 `-XX:ActiveProcessorCount` 1 · 2 · 3 · 4 · 8 로 — 21 은 코어 1 · 2 에서 새 `Thread-N`(약 5ms), 코어 4 에서 약 1초, 25 는 코어 2 에서 공용 풀 워커로 약 4초, 코어 4 에서 약 1초. JDK 25 는 공용 풀 병렬도를 0 으로 줘도 공용 풀에서 돈다.

### 다음 묶음이 알아야 할 것 (묶음 06 뒤)

- 26 · 27 · 28 에도 글 안의 사실 틀림은 없었다. 걸린 꼴은 (1) 색인 글이 leaf 의 옛 문장을 그대로 옮겨, leaf 에서 고친 "그 뒤의 판"(JDK 25 의 공용 풀 · JDK 27 의 기본 수집기 · `AOTMode=required`)이 색인에는 빠져 있음 — 색인 · 사건 글은 leaf 의 `git diff origin/main` 을 먼저 훑으면 빠르다 (2) 따옴표 안에 원문에 없는 요약 문장 (3) 글이 스스로 `[?]` 로 남긴 근거 — 1차 출처 한 번으로 채워지는 것이 많다.
- ASM 의 jar(9.7.1 · 9.8 · 9.10)는 Maven Central 에서 받아 JDK 25.0.1 로 글의 실험을 그대로 다시 돌릴 수 있다. Spring 소스는 `gh api repos/spring-projects/spring-framework/contents/…?ref=main` 으로 받는다(글은 "포크, main 기준"이라 적지만 인용한 주석 · 줄은 상위 저장소에서도 같다).
- 이 영역의 주제는 28 까지다(이 묶음이 끝). 26 의 표는 한 줄이 길어 줄 번호로 찾는다.
