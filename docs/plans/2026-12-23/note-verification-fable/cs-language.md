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
