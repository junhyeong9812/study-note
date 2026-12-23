# 로드맵의 새 주제 — language 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 29-interpreter-and-bytecode-vm — 인터프리터와 바이트코드 VM (2026-12-24)

### 범위

- 트리를 걸으며 평가하기(후위 순회 · 중간 값과 제어 흐름이 호스트에 얹힌다), 환경 사슬과 클로저를 인터프리터가 드는 법(호출의 부모 = 만들어진 자리의 환경), 번역(같은 순회로 명령을 적는다 · 이름 → 칸 번호 · 뒤채움), 스택 기계의 실행 루프와 프레임, 스택 기계에서 클로저(상자와 Lua의 업밸류 · Java의 값 복사는 가리킴), 가르기의 비용(switch · computed goto)과 레지스터 기계, 실행 전 검증(없는 이름 · 스택 깊이).
- 한 편으로 썼다(나누지 않음). 범위의 세 덩어리가 같은 작은 언어 하나를 두 방식으로 돌리는 실험으로 이어져, 나누면 실험과 질문이 갈린다.
- 읽는 자리는 04 뒤, 05 앞이다. 폴더 번호는 29라 커리큘럼 6.1 소절의 28 뒤에 줄을 두고 요지 칸에 읽는 자리를 적었다. 영역 README는 생성기로 다시 만들었다(초안 28 → 29). 커리큘럼의 "권장 학습 순서" 줄은 고치지 않았다.
- 파일: `1-question.md`(10문항 — 자료는 질문의 몸 안에) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 9개 + 새 질문 1 + 통합) · `metadata.md`. 초안 날짜는 쓴 날(한국 시각 2026-12-24)이다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/`에서 트리 워킹 · tree-walk · computed goto · 디스패치 루프 · 업밸류 · 레지스터 기계 · 스택 프레임을 찾았다. 트리 워킹 평가 · 업밸류 · 레지스터 기계를 설명하는 글은 없었다.
- `language/01` 3절이 바이트코드 · 스택 머신 · 평가 루프 · computed goto를 한 대목으로 소개한다. 그 낱말은 다시 정의하지 않고 가리켰고, 이 글은 그 루프의 안(프레임 · 가르는 모양 · 실험)을 썼다.
- 다시 정의하지 않고 가리킨 것: 환경 레코드 · 스코프 체인 · Java 람다의 값 복사(`language/07`) · 심벌 테이블과 "해시 테이블의 스택"(`language/04`) · 재귀 하강과 호스트 스택(`language/03`) · 스택(`data-structure/03`) · 표현식 트리의 후위 순회(`data-structure/06`) · 호출 규약과 프레임(`architecture/10`) · 분기 예측(`architecture/18`) · 캐시 지역성(`architecture/11`) · 클래스 파일과 판 오류(`language/28`) · JIT(`language/23`) · GIL(`language/15`) · 방문자 패턴(`software-design/27`).
- 루프 변수의 캡처(마지막 값만 본다)는 `language/04` · `07`의 장애 절에 있어 쓰지 않았다. 바이트코드 사이에 스레드가 바뀌는 문제는 `language/15`에 있어 가리키기만 했다.

### 연 출처

모두 2026-12-24에 원문을 받아 읽었다(HTML은 글자만 뽑아, PDF는 `pdftotext`로).

- Crafting Interpreters 웹판 — "A Map of the Territory"(2.2.2 트리 워킹 · VM의 뜻) · "Evaluating Expressions"(후위 순회) · "Statements and State"(8.5 환경의 `enclosing`) · "Functions"(10.6 클로저) · "Resolving and Binding"(hops · 한 번만 푼다) · "Chunks of Bytecode"(14.1.1 트리의 지역성) · "A Virtual Machine"(가르기 · 레지스터 기반 바이트코드 노트) · "Calls and Functions"(24.3 호출 프레임 · `FRAMES_MAX`) · "Closures"(25.2 업밸류와 한 번 훑는 번역기). <https://craftinginterpreters.com/contents.html>
- "The Implementation of Lua 5.0" — 5절(업밸류의 열림 · 닫힘 · 변수마다 하나) · 7절(레지스터 기계 · 명령 35종 · 4바이트 · Lua 4.0의 49종 · 그림 10의 시간). <https://www.lua.org/doc/jucs05.pdf>
- Python 3.12 문서 — `dis`(셀 관련 명령 · 구현 세부 경고) · 데이터 모델(`__closure__` · `cell_contents`) · import 시스템(5.4.6 캐시된 바이트코드) · `importlib`(`MAGIC_NUMBER`) · `marshal`(경고) · What's New 3.11("Inlined Python function calls") · 3.12(`sys.setrecursionlimit`).
- CPython v3.12.3 `Python/ceval_macros.h`(`USE_COMPUTED_GOTOS` · `DISPATCH_GOTO`). `Python/ceval.c`도 받아 두었으나 글의 근거로 쓰지 않았다.
- JVMS SE 21 — 2장(2.5.2 · 2.6 · 2.6.2) · 4장(4.7.3의 `max_stack` · 4.10 첫머리). 3장도 받아 두었으나 쓰지 않았다.
- GCC 13.3 설명서 6.3 "Labels as Values". <https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Labels-as-Values.html>
- Ertl · Gregg(JILP 2003)와 Rohou · Swamy · Seznec(CGO 2015) — 둘 다 **초록과 들머리만** 읽고 그 문장만 옮겼다.

### 돌린 실험과 돌리지 못한 것

Linux 7.0 x86-64 · i7-13700HX(절전 설정) · 일반 사용자, 2026-12-24.

- Mini(Java 한 파일 · Temurin 21.0.5): `demo`(스택 추적 · 카운터 · 번역 결과) · `dynamic`(호출 환경의 부모를 바꾼 판) · `count`(일의 양) · `deep`(기본 스택으로 3회, `-Xss64m`으로 1회) · `verify` · `time`(fib(27) · loop(3e6) 8회씩 두 번).
- 세 실행기(C 한 파일 · gcc 13.3.0 `-O2`): N = 1000만으로 3회 × 5라운드, N = 1억으로 1회 × 5라운드, 세는 판(`-DCOUNT`)으로 반복 한 번의 노드 방문 14 · 명령 17을 확인.
- CPython 3.12.3: 카운터의 `dis` · `__closure__`, `.pyc`의 앞 2바이트 바꾸기(소스 없이 · 소스와 함께), `for` 문과 `sum(range)` 각 5회, 재귀 상한(기본 1000 · 100만으로 올린 뒤 깊이 200000).
- 돌렸으나 싣지 않은 것: Mini를 `-Xint`로 돌린 시간(fib(22)에서 트리 약 3.4초, VM 약 0.2초). 트리 평가기의 패턴 매칭 `switch`가 해석 모드에서 유난히 느린 탓으로 보이나 까닭을 확인하지 않아 글에 넣지 않았다.
- 돌리지 못한 것: Lua의 업밸류와 레지스터 기계(논문 인용), JVM 검증기의 거절(명세 인용), 분기 예측 실패 수의 계측(`perf` 없이 시간만 쟀다).
- 시간의 크기는 PC의 절전 상태에 묶인 값이라 글에는 범위와 비율만 읽으라고 적었다.

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 한 줄씩 넣으면 좋다.

- `cs/language/01-compile-interpret-jit/2-summary.md` — "관련 주제·근거"의 후속(이 영역)에: `[29-interpreter-and-bytecode-vm](../29-interpreter-and-bytecode-vm/2-summary.md) — 평가 루프의 안: 프레임 · 가르기 · 클로저`. 본문 3절의 "평가 루프는 … 꺼내기 → 분기 → 실행을 반복한다" 대목이 이 주제로 이어진다.
- `cs/language/04-semantic-analysis-and-scopes/2-summary.md` — "관련 주제·근거"의 후속에: `29 — 스코프 체인이 실행 때의 환경 사슬과 칸 번호로 바뀌는 과정`.
- `cs/language/07-scope-closures-first-class-functions/2-summary.md` — "관련 주제·근거"에: `29 — 인터프리터와 VM이 클로저를 드는 법(환경 · 상자 · 업밸류)`.
- `cs/language/03-parsing-grammars-ast/2-summary.md` — 장애 1(깊은 중첩) 뒤의 관련 주제에: `29 — 트리 평가기도 같은 까닭으로 호스트 스택에 묶인다`.
- `cs/language/22-ir-and-optimization/2-summary.md` · `23-jit-tiered-compilation-and-warmup/2-summary.md` — 선행 목록에: `29 — 최적화 전의 실행(인터프리터)`.
- `cs/language/28-bytecode-reading-and-asm/2-summary.md` — 관련 주제에: `29 — 스택 기계와 검증이 지키는 것(스택 깊이)`.

### 확인하지 못한 것

- Ertl · Gregg와 Rohou 외의 본문 수치(구성별 표)는 읽지 않았다. 글에는 초록의 문장만 있다.
- "JVM · CPython이 스택 기계"는 `language/01`의 서술과 JVMS 2.6.2(피연산자 스택) · `dis` 문서의 명령 설명에 기댔다. CPython을 스택 기계라고 부르는 문장을 문서에서 따로 찾지는 않았다.
- Mini의 시간이 트리와 VM에서 비슷한 까닭(JIT · `Long` 박싱)은 해석이고 계측하지 않았다 — 글에도 해석이라고 적었다.
- 기본 스택 크기의 JVM에서 트리 평가기가 죽는 깊이(300과 1000 사이)는 이 구현 · 이 JDK의 값이다. 스택의 기본 크기 자체는 글에 적지 않았다.
- 같은 영역의 첫 묶음 브랜치가 따로 기록 글(`language.md`)을 만들었다면 병합 때 두 파일을 합쳐야 한다(이 브랜치에는 없었다).

### 출처 대조

다른 모델이 정리 글 · 질문 · 정답 · 단계 학습의 사실 문장을 약 90개로 나누어 2026-12-24에 원문을 새로 받아 대조했다(Crafting Interpreters 아홉 장 · Lua 5.0 논문 · Python 3.12 문서 · CPython v3.12.3 소스 · GCC 13.3 설명서 · JVMS SE 21의 2장과 4장 · 두 논문의 초록). 영문 인용은 원문과 글자가 같았다. 실험은 같은 코드로 다시 돌렸고 값 · 명령 수 · 노드 방문 수 · 오류는 글과 같았다. 시간은 비슷한 범위였다(C의 세 실행기 N = 1000만: 트리 1.015 ~ 1.090초 · `switch` 0.948 ~ 0.989초 · computed goto 0.481 ~ 0.528초, 파이썬 `for` 문은 0.999 ~ 1.226초로 글의 범위보다 조금 길었다). 고친 것은 여덟이다: ① "번역기는 없는 이름을 실행 전에 잡는다"는 일반 규칙이 아니었다(CPython과 clox는 실행 때에야 안다) — Mini의 이야기로 좁히고 반례를 돌려 적었고 질문 9의 조건도 분명히 했다 ② 파이썬 반복문의 "명령 7개"는 `dis`에 보이는 수이고 3.12가 실제로 가르는 수는 6이다 ③ VM의 해시 조회 0은 센 값이 아니라 코드에 해시 맵이 없다는 뜻이다(질문 4에서도 바로잡음) ④ CPython이 바이트코드를 검증하지 않는다는 문장에 직접 근거(`bogus_code_obj.py`)를 달았다 ⑤ `Unsupported class file major version`은 JVM이 아니라 바이트코드를 읽는 라이브러리의 오류다(`language/28`) ⑥ 단계 학습 Q4의 바꾼 질문(`1 + 2 * 3`)의 답이 틀렸다 — 그 식에는 이름도 제어 흐름도 없다 ⑦ 단계 학습 Q1의 "괄호 식"은 괄호만으로는 트리가 깊어지지 않을 수 있어 중첩된 덧셈으로 바꿨다 ⑧ 커리큘럼 줄이 `RecursionError`를 트리 평가기의 것으로 적었다.

남은 약한 곳: Mini의 시간이 두 방식에서 비슷한 까닭은 여전히 해석이다. Lua의 업밸류와 레지스터 기계, JVM 검증기의 거절은 돌려 보지 않고 인용만 했다. 두 논문은 초록과 들머리만 보았다. computed goto의 약 2배는 CPU 한 대 · 컴파일러 하나 · 반복문 하나의 값이다.
