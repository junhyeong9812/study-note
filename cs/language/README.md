# 프로그래밍 언어·컴파일러 — `cs/language/` 커리큘럼

> **생성 문서** — `docs/plans/2026-09-27/cs-fundamentals-roadmap/curriculum.md` §6에서 `scripts/notes/gen_area_readme.py`로 만든다. 직접 고치지 말고 커리큘럼을 고친 뒤 재실행한다.
> 번호 = 권장 학습 순서. 상태: `미작성` · `원고 있음` · `초안(Claude)` · `검수 완료`. ⚠ 깨지면·🔧·📚 세부는 커리큘럼 본문에 있다.
> 현황: 미작성 0 · 원고 있음 0 · 초안(Claude) 32 · 검수 완료 0

> **언어 중립 원리**만 둔다(문법 레퍼런스는 CS 밖 — §19 판정). 코드가 실행되기까지(어휘→구문→의미→코드), 타입, 메모리 관리, 동시성 모델, 의존성.
> 뼈대: Aho 외 『Compilers』(Dragon Book, 장 번호 `[?]`), Pierce 『TAPL』 [?], Jones 외 『The Garbage Collection Handbook』 [?], JSR-133(JMM), CS2023 FPL.

## 6.1 실행 모델과 컴파일 파이프라인

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 01 | `compile-interpret-jit` | 컴파일·인터프리트·바이트코드·JIT | 필수 | 초안(Claude) | [01-compile-interpret-jit](01-compile-interpret-jit/) · [../foundations/compiler-pipeline](../foundations/compiler-pipeline/) |
| 02 | `lexing-and-regular-languages` | 토큰화·정규식·유한 오토마타 | 필수 | 초안(Claude) | [02-lexing-and-regular-languages](02-lexing-and-regular-languages/) · [../foundations/compiler-pipeline](../foundations/compiler-pipeline/) |
| 03 | `parsing-grammars-ast` | BNF·CFG·재귀 하강·AST | 필수 | 초안(Claude) | [03-parsing-grammars-ast](03-parsing-grammars-ast/) · [../foundations/compiler-pipeline](../foundations/compiler-pipeline/) |
| 04 | `semantic-analysis-and-scopes` | 심벌 테이블·스코프·바인딩 | 권장 | 초안(Claude) | [04-semantic-analysis-and-scopes](04-semantic-analysis-and-scopes/) · [../foundations/compiler-pipeline](../foundations/compiler-pipeline/) · [../foundations/variables-and-memory](../foundations/variables-and-memory/) |
| 22 | `ir-and-optimization` | IR·SSA·인라이닝·데드 코드 제거·레지스터 할당 | 심화 | 초안(Claude) | [22-ir-and-optimization](22-ir-and-optimization/) |
| 28 | `bytecode-reading-and-asm` | 바이트코드 읽기·쓰기(ASM): 클래스 파일 구조, 로드 없이 읽기(ClassReader·ClassVisitor·ClassWriter, 이벤트 vs 트리 API) vs 리플렉션, Class 속성 = 이름 문자열과 ClassLoader 선택, 클래스 파일 버전 따라잡기, Class-File API(JEP 484) | 심화 | 초안(Claude) | [28-bytecode-reading-and-asm](28-bytecode-reading-and-asm/) |
| 29 | `interpreter-and-bytecode-vm` | 인터프리터와 바이트코드 VM: 트리를 걸으며 평가(후위 순회 · 중간 값은 호스트 스택에), 환경 사슬과 클로저(부모 = 만들어진 자리의 환경), 번역(이름 → 칸 번호 · 뒤채움), 스택 기계의 실행 루프와 프레임, 상자(cell)와 업밸류, 가르기(switch · computed goto)와 레지스터 기계, 실행 전 검증(읽는 자리: 04 뒤 · 05 앞) | 권장 | 초안(Claude) | [29-interpreter-and-bytecode-vm](29-interpreter-and-bytecode-vm/) |
| 32 | `static-analysis-and-dataflow` | 정적 분석과 데이터 흐름: 분석이 보는 표현의 층(글자 · AST · 스코프 · 타입 · 제어 흐름 · 호출 그래프), 데이터 흐름 분석의 틀(추상 값 · 전달 함수 · 합류 · 고정점), 앞 · 뒤와 may · must, 정밀도의 축(차례 · 경로 · 호출 문맥 · 별칭), 건전함과 놓침의 트레이드오프(최적화 · 확정 대입 · 결함 찾기 도구 · TypeScript · soundy)(읽는 자리: 04 뒤 · 05 앞) | 심화 | 초안(Claude) | [32-static-analysis-and-dataflow](32-static-analysis-and-dataflow/) |

## 6.2 타입·값·추상화

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 05 | `type-systems` | 정적/동적·강/약·명목/구조·제네릭·변성 | 필수 | 초안(Claude) | [05-type-systems](05-type-systems/) |
| 06 | `values-references-passing` | 값/참조, 전달 방식, 얕은/깊은 복사, 동일성 vs 동등성 | 필수 | 초안(Claude) | [06-values-references-passing](06-values-references-passing/) · [../foundations/variables-and-memory](../foundations/variables-and-memory/) |
| 07 | `scope-closures-first-class-functions` | 1급 함수·클로저·람다 | 권장 | 초안(Claude) | [07-scope-closures-first-class-functions](07-scope-closures-first-class-functions/) · [../foundations/variables-and-memory](../foundations/variables-and-memory/) |
| 08 | `error-handling-models` | 예외·에러 값·Result/Option·panic | 필수 | 초안(Claude) | [08-error-handling-models](08-error-handling-models/) |
| 17 | `dispatch-and-polymorphism-mechanics` | 정적/동적 디스패치·vtable·단형화·인라인 캐시 | 권장 | 초안(Claude) | [17-dispatch-and-polymorphism-mechanics](17-dispatch-and-polymorphism-mechanics/) |
| 18 | `functional-concepts` | 불변·순수 함수·고차 함수·지연 평가 | 권장 | 초안(Claude) | [18-functional-concepts](18-functional-concepts/) |

## 6.3 메모리 관리

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 09 | `memory-management-models` | 수동·참조 카운팅·추적 GC·소유권 | 필수 | 초안(Claude) | [09-memory-management-models](09-memory-management-models/) · [../foundations/variables-and-memory](../foundations/variables-and-memory/) |
| 10 | `garbage-collection` | mark-sweep·copying·세대·동시 GC(G1·ZGC) | 필수 | 초안(Claude) | [10-garbage-collection](10-garbage-collection/) |
| 13 | `language-memory-model` | happens-before·data race·volatile·final | 권장 | 초안(Claude) | [13-language-memory-model](13-language-memory-model/) |
| 30 | `ffi-abi-and-language-interop` | FFI · ABI · 언어 사이의 호출: C ABI라는 공용어(이름 맹글링 · 호출 규약 · 구조체의 배치), 부르는 길 셋(미리 만든 접착 코드 · 실행 중에 꾸미는 호출 · 같은 ABI로 직접), 값 옮기기와 검사되지 않는 선언, 소유권의 경계(빌려준다 · 넘겨준다 · 복사해 준다), GC와의 경계(핸들 · 고정 · 힙 밖 메모리), GIL · 세이프포인트 · 고루틴 스택, 경계를 넘지 못하는 예외와 호출의 값(읽는 자리: 13 뒤 · 14 앞) | 심화 | 초안(Claude) | [30-ffi-abi-and-language-interop](30-ffi-abi-and-language-interop/) |

## 6.3b 런타임 성능 (2026-09-28 추가)

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 11 | `gc-tuning-and-gc-logs` | 수집기 선택(처리량형 vs 지연형 — Parallel·G1·ZGC), 힙 크기와 일시정지 목표(`MaxGCPauseMillis`), GC 로그 읽기, 할당률과 승격률, 컨테이너 메모리 인지(`MaxRAMPercentage`) | 권장 | 초안(Claude) | [11-gc-tuning-and-gc-logs](11-gc-tuning-and-gc-logs/) |
| 12 | `object-layout-and-allocation-reduction` | 객체 헤더·압축 참조(compressed oops)·패딩, 박싱 비용, 객체 배열 vs 원시 배열, 탈출 분석과 스칼라 치환, TLAB, 할당률 줄이기, 객체 풀링 반패턴 | 권장 | 초안(Claude) | [12-object-layout-and-allocation-reduction](12-object-layout-and-allocation-reduction/) |
| 23 | `jit-tiered-compilation-and-warmup` | 계층 컴파일(인터프리터 → C1 → C2), 프로파일 수집, 인라이닝, OSR, 역최적화(deopt), 코드 캐시, 워밍업 전략 | 권장 | 초안(Claude) | [23-jit-tiered-compilation-and-warmup](23-jit-tiered-compilation-and-warmup/) |
| 24 | `aot-native-image-and-startup` | 닫힌 세계 가정의 AOT 네이티브 이미지(GraalVM), 리플렉션·프록시 설정, AOT 캐시(CDS·Leyden)로 시작 시간 줄이기, 최고 처리량과의 트레이드오프 | 권장 | 초안(Claude) | [24-aot-native-image-and-startup](24-aot-native-image-and-startup/) |
| 25 | `lto-pgo-and-binary-size` | 링크 타임 최적화(LTO·ThinLTO), 프로파일 기반 최적화(PGO), 링크 단계 데드 코드 제거, 심볼 제거(strip), 정적·동적 링크별 바이너리 크기 | 심화 | 초안(Claude) | [25-lto-pgo-and-binary-size](25-lto-pgo-and-binary-size/) |
| 31 | `webassembly-and-sandboxed-runtimes` | WebAssembly와 격리 런타임: 격리를 코드의 형식에 두기(검증 · 구조화된 제어 흐름), 선형 메모리(주소 = 배열의 번호 · 경계 밖은 트랩, 안은 조용하다), 코드와 호출 스택은 메모리 밖(표를 거치는 간접 호출의 형 검사), import와 호스트 함수(import 목록 = 권한의 목록 · 값은 숫자와 메모리의 복사), 능력 기반 권한(WASI · 미리 열어 준 디렉터리), 호스트가 맡는 시간 · 메모리 · 런타임의 버그(읽는 자리: 24 뒤 · 25 앞) | 심화 | 초안(Claude) | [31-webassembly-and-sandboxed-runtimes](31-webassembly-and-sandboxed-runtimes/) |

## 6.4 동시성 모델

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 14 | `concurrency-models` | 스레드·액터·CSP·async/await·코루틴·가상 스레드 | 필수 | 초안(Claude) | [14-concurrency-models](14-concurrency-models/) |
| 15 | `gil-and-runtime-constraints` | GIL 같은 런타임 제약 | 권장 | 초안(Claude) | [15-gil-and-runtime-constraints](15-gil-and-runtime-constraints/) · [../foundations/process-thread](../foundations/process-thread/) |
| 16 | `concurrency-design-patterns` | Executor·스레드 풀(크기·큐·거부 정책)·Future/Promise 합성·Active Object·Monitor Object·Scoped Locking(RAII/try-with-resources)·Thread-Specific Storage·**Double-Checked Locking의 함정**·불변 스냅샷 + 원자 참조 교체 | 필수 | 초안(Claude) | [16-concurrency-design-patterns](16-concurrency-design-patterns/) |

## 6.5 빌드·생태계·선택

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 19 | `modules-and-dependency-resolution` | 모듈·패키지·semver·락파일 | 필수 | 초안(Claude) | [19-modules-and-dependency-resolution](19-modules-and-dependency-resolution/) |
| 20 | `undefined-behavior-and-memory-safety` | UB·경계 검사·메모리 안전 | 권장 | 초안(Claude) | [20-undefined-behavior-and-memory-safety](20-undefined-behavior-and-memory-safety/) · [../../languages/c-cpp-csharp.md](../../languages/c-cpp-csharp.md) |
| 21 | `language-choice-tradeoffs` | "틀렸을 때 어떻게 틀리는가"로 언어 고르기 | 권장 | 초안(Claude) | [21-language-choice-tradeoffs](21-language-choice-tradeoffs/) · [../../languages/README.md](../../languages/README.md) · [../../languages/c-cpp-csharp.md](../../languages/c-cpp-csharp.md) · [../../languages/go/언어-특성](../../languages/go/언어-특성/) · [../../languages/java/언어-특성](../../languages/java/언어-특성/) · [../../languages/kotlin/언어-특성](../../languages/kotlin/언어-특성/) · [../../languages/rust/언어-특성](../../languages/rust/언어-특성/) |

## 6.6 영역 마감

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 26 | `pl-symptom-index` | 역색인: `NoSuchMethodError`·`ClassCastException`·`NullPointerException`·`StackOverflowError`·`GC overhead`·정규식 CPU 100%·async 정지 | 필수 | 초안(Claude) | [26-pl-symptom-index](26-pl-symptom-index/) |
| 27 | `pl-incidents` | 실사건: Cloudbleed(2017, 생성된 파서 버퍼 오버런) · Heartbleed(2014, 경계 검사 누락 — 보안 관점은 security/30) · left-pad(2016, 의존성 제거로 빌드 연쇄 실패) | 권장 | 초안(Claude) | [27-pl-incidents](27-pl-incidents/) |
