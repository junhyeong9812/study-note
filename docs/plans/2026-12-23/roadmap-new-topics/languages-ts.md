# 로드맵의 새 주제 — languages/ts (언어 특성) 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 언어-특성 — TypeScript 의 언어 특성 (2026-12-31)

### 범위

- `languages/ts/언어-특성/README.md` 한 파일. TypeScript 가 무엇을 사고 무엇을 내는가를 아홉 절로 적었다: 출발점 · 지워지는 타입 · 건전성 · 구조적 타입 · 점진적 도입과 설정 · 검사와 실행의 분업 · 검사의 값 · 호환성과 판 · 어디에 서나.
- `languages/README.md` 의 「노트 목록」 표에 TypeScript 줄 하나를 더했다(표의 맨 끝, Rust 다음). 그 밖의 줄과 문단은 그대로다 — "다섯 노트" 같은 기존 문장과 비교 표 ① ~ ③ 에는 TypeScript 칸을 더하지 않았다.

### 꼴에서 정한 것

- **질문 글 · 정답 글 · 단계 학습 · `metadata.md` 를 쓰지 않았다.** 기존 언어 특성 글 넷(Go · Java · Kotlin · Rust)이 모두 `README.md` 한 파일이고, 사이트는 이 폴더를 질문 글이 없는 읽기 글로 다룬다. 같은 작업의 Python 편도 한 파일로 썼다. 영역의 꼴을 따르는 쪽을 골랐다.
- 절 골격은 Go 편과 같은 작업의 Python 편을 따랐다(한눈에 · 이 문서가 답하려는 질문 · 전체 흐름 · 번호 절 · 핵심 문장 · 관련 자료 · 용어 풀이 · 실행 환경 · 출처). 기존 넷은 옮겨 온 원고가 있는 글이라 절마다 `> 출처: 원고 §N` 줄과 `[Claude 추가]` 절이 있다. 이 글은 원고가 없어 그 둘을 두지 않았고, 「출처」 절에 새로 쓴 글임과 초안 날짜 · 모델을 적었다(`metadata.md` 가 없는 꼴이라 초안 표시를 거기에 두었다).
- 직접 돌려 받은 출력과 수치는 기존 글의 `[측정]` 표시를 따랐다.

### 이미 있어 뺀 것과 가리킨 글

쓰기 전에 `languages/ts/syntax` · `languages/js` · `cs/language` · `history/typescript` · `history/js` · `playground` 에서 타입 지우기 · 건전성 · 구조적 타입 · `strict` · 타입 스트리핑 · 네이티브 포트를 찾았다. 규칙 하나하나는 `syntax/` 가 실험과 함께 깊게 다룬다. TypeScript 를 "고를 때의 손익"으로 묶은 글은 없었다. 그래서 규칙의 설명은 짧게 두고 가리켰다.

- 무엇이 지워지고 무엇이 남나 · `enum` 같은 지울 수 없는 문법: `syntax/01` · `31`. 이 글은 경계의 값이 검사 밖이라는 결과만 실험 하나로 적었다.
- 검사와 방출의 분리 · `noEmitOnError` · `isolatedModules` · `verbatimModuleSyntax`: `syntax/02` · `36`. 이 글은 플래그를 설명하지 않고 "돌리는 쪽은 검사하지 않는다"의 손익만 적었다.
- 구조적 타입의 규칙 · 브랜드 타입: `syntax/05`. `any` 와 `unknown`: `syntax/04` · `13`. 단언과 `!`: `syntax/30`.
- `strict` 가 켜는 플래그 · `noUncheckedIndexedAccess`: `syntax/39` · `41`. JavaScript 파일의 검사: `syntax/48`. 선언 파일이 구현과 어긋날 때: `syntax/37`.
- 타입 수준 계산의 검사 시간 · 7.0 의 검사기 병렬화: `syntax/45`. 이 글의 §7 측정은 단순한 코드 18만 줄의 전체 검사 시간 하나뿐이다.
- 탄생의 경위(Strada · 0.8 · 1.0): `history/typescript/01`. 공변 배열과 `ArrayStoreException`: `cs/language/05`.
- JavaScript 실행기의 성질(이벤트 루프 · 단일 스레드)은 쓰지 않았다 — `languages/js/syntax` 와 `cs/language/14` 의 몫이고, §9 에 "타입을 더해도 실행 모형은 바뀌지 않는다"는 한 줄만 두었다.

### 연 출처

모두 2026-12-31 에 원문을 받아 읽었다.

- [TypeScript Design Goals](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals)(위키의 원문 파일) — 목표 열하나와 비목표 일곱.
- [TypeScript: JavaScript Development at Application Scale](https://learn.microsoft.com/en-us/archive/blogs/somasegar/typescript-javascript-development-at-application-scale)(2012-10-01) — 풀려는 문제 · "All JavaScript is TypeScript" · 선언 파일 · 타입은 선택.
- 핸드북(TypeScript-Website 저장소의 원문 파일): [The Basics](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)(Erased Types · Emitting with Errors) · [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)(구조적 타입의 까닭 · A Note on Soundness) · [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)(`any` · `noImplicitAny`).
- [TSConfig — strict](https://www.typescriptlang.org/tsconfig/#strict)(같은 저장소의 원문 파일) — 6.0 부터 기본 켜짐 · 판을 올리면 새 오류가 날 수 있다.
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/)(2026-03-23) · [7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/)(2026-07-08) · [7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/)(2026-12-17) — 기본값의 변화 · 폐기 예고와 오류 · API 가 없는 7.0 과 새 API 의 7.1 · 검사기 병렬화와 메모리.
- [A 10x Faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/)(2025-03-11) — 규모의 한계를 인정한 대목 · VS Code 77.8초 → 7.5초.
- [Node.js — Modules: TypeScript](https://nodejs.org/api/typescript.html)(node 저장소 main 의 원문 파일) — type stripping 의 판 이력 · 검사하지 않음 · 받지 못하는 문법.
- [tc39/proposal-type-annotations](https://github.com/tc39/proposal-type-annotations) · [tc39/proposals 의 Stage 1 목록](https://github.com/tc39/proposals/blob/main/stage-1-proposals.md) — 제안의 단계.
- [microsoft/TypeScript#14116](https://github.com/microsoft/TypeScript/issues/14116) — 시맨틱 버저닝에 대한 답 둘(2017-02-16 · 2017-02-17).
- [DefinitelyTyped README](https://github.com/DefinitelyTyped/DefinitelyTyped#support-window) — 두 해의 지원 창.
- npm 레지스트리의 `typescript` — `latest` 가 7.1.2(2026-12-17), 6.0.2 와 7.0.2 의 공개 시각.
- 받았으나 본문에 쓰지 않은 것: "Ten Years of TypeScript" 글 · "TypeScript for JavaScript Programmers".

### 돌린 실험과 돌리지 못한 것

이 PC(`tsc` 7.0.2 · Node.js 18.19.1 · Linux x86-64)에서 돌렸다.

- 경계: `JSON.parse` 의 결과를 `Transfer` 로 받으면 오류 없이 컴파일되고 `10010` 이 나온다. 방출된 파일에 타입이 없다.
- 건전성: `Dog[]` 을 `Animal[]` 로 넘겨 넣은 뒤 `bark()` 에서 `TypeError` · 빈 배열의 0번이 `number` 로 통과해 `TypeError` · `--noUncheckedIndexedAccess` 를 켜면 `TS2322`.
- 구조적 타입: `Won` 과 `Dollar` 가 섞여 `{ amount: 15003 }`.
- 설정: 같은 파일이 기본 설정에서 `TS18047` · `TS7006`, `--strict false` 에서 오류 0 뒤 실행 중 `TypeError`.
- 검사의 값: 만들어 낸 파일 600개 · 182,398줄의 `--noEmit` 시간과 최대 메모리(기본과 `--singleThreaded` 세 번씩) · 한 줄짜리 파일의 `tsc` 와 `node` 시간.
- 측정은 같은 PC 에서 다른 작업이 돌고 있을 때 했다. 글에도 그렇게 적었다.
- **돌리지 않음**: Node.js 의 type stripping(이 PC 는 18 — 공식 문서를 인용) · TypeScript 7.1(이 PC 는 7.0.2 — 공지를 인용) · 6.0 이전 컴파일러와의 시간 비교(공식 블로그의 표를 인용).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 글로 가는 링크 한 줄을 넣으면 좋다.

- `languages/ts/syntax/README.md` 의 들머리: 「이 언어를 고를 때 보는 글은 `../언어-특성/README.md`」.
- `languages/ts/syntax/01-what-ts-adds-and-erases/2-summary.md` 의 「관련 자료」: 지워지는 타입이 무엇을 사고 무엇을 내는가 — 이 글 §2.
- `languages/ts/syntax/05-structural-typing/2-summary.md` 의 「관련 자료」: 구조적 타입을 고른 까닭과 값 — 이 글 §4.
- `cs/language/21-language-choice-tradeoffs/2-summary.md` 의 「관련 주제·근거」: 원고로 쓰는 언어 특성 글 목록에 TypeScript 편.
- `cs/language/05-type-systems/2-summary.md` 의 「관련 주제·근거」: 건전성을 목표에서 뺀 언어의 예 — 이 글 §3.
- `history/typescript/README.md`: 「지금 무엇을 사고파나」는 이 글.
- `languages/README.md`: 「읽는 순서(권장)」에 TypeScript, 비교 표 ① ~ ③ 에 TypeScript 칸, "다섯 노트"의 수(목록의 줄만 더했고 이 셋은 손대지 않았다).
- 다른 언어 특성 글 넷의 「관련 자료 — 같은 컬렉션」: TypeScript 편. 같은 작업의 Python 편(`languages/python/언어-특성`)과는 서로 링크가 없다 — 이 작업 트리에 그 글이 없어 걸지 않았다.

### 확인하지 못한 것

- `languages/ts/syntax/README.md` 는 `strict` 의 기본값이 7.0 에서 `true` 가 됐다고 적는다. TSConfig 문서와 6.0 공지는 **6.0 부터**라고 적는다. 이 글은 출처대로 6.0 으로 적었고 기존 글은 고치지 않았다.
- §2 의 "타입 정보가 실행 중에도 남는 언어라면 그 자리에서 확인할 수 있다"와 §6 의 "컴파일이 실패하면 실행 파일이 나오지 않는 언어에서는 없는 종류의 사고"는 일반 지식으로 쓴 대비이고 출처를 달지 않았다.
- §7 의 측정은 만들어 낸 단순한 코드다. 실제 프로젝트의 검사 시간 · 메모리와의 관계는 재지 않았다. 6.0 이전 컴파일러는 이 PC 에 없어 "옮기기 전과 후"는 공식 블로그의 표만 인용했다.
- §8 의 이슈 답 가운데 첫째(2017-02-16)를 쓴 사람이 당시 TypeScript 팀원이었는지는 GitHub 의 지금 표시(CONTRIBUTOR)로는 확인되지 않아 "저장소 쪽의 답"이라고만 적었다. 둘째를 쓴 사람은 MEMBER 로 표시된다. 두 답 모두 2017년의 것이다 — 그 뒤 방침이 글로 바뀌었는지는 찾지 않았다.
- §8 의 "검사기가 나아지면 어제 통과하던 코드가 오늘 오류가 된다"를 타입 검사기의 성질로 묶은 것, §9 의 서는 자리와 서지 않는 자리, 여러 성질을 "JavaScript 를 바꾸지 않는다"는 한 조건으로 묶은 것은 이 글의 해석이다.
- §9 의 "화면과 서버가 같은 타입 정의를 나눠 쓰는 자리"는 출처 없이 쓴 쓰임새다.
- `languages/python/언어-특성` 을 쓰는 다른 가지도 `languages/README.md` 의 같은 표에 줄을 더했다 — 병합할 때 그 표에서 충돌이 날 수 있다(이 가지는 Rust 줄 다음, 그 가지는 Kotlin 줄 다음).
- §3 의 `noUncheckedIndexedAccess` 가 기본으로 꺼져 있는 **까닭**은 출처를 찾지 못했다. 글에서는 까닭으로 적은 말을 지우고 켰을 때의 비용만 남겼다.

### 출처 대조

다른 모델이 정리 글의 사실 문장 약 70개를 원문을 새로 받아 대조했다(설계 목표 · 2012년 공개 글 · 핸드북 세 쪽 · TSConfig 의 `strict` · 6.0 · 7.0 · 7.1 공지 · 네이티브 포트 글 · Node.js 문서 · TC39 두 저장소 · 이슈 #14116 의 댓글 · DefinitelyTyped README · npm 레지스트리). 예제 다섯과 §7 의 측정(600개 · 182,398줄)은 `tsc` 7.0.2 · Node.js 18.19.1 로 다시 돌렸다. 예제의 출력은 글과 같았고 측정은 같은 크기로 나왔다(기본 1.78 ~ 1.85초 · `--singleThreaded` 5.19 ~ 5.40초). 고친 곳은 본문과 용어 풀이 17곳이다. 크게 고친 것은 넷이다. ① §8 의 "`^2.1` 처럼 둘째 자리까지 고정" — 이슈의 답에 있는 말 그대로지만 npm 에서 `^2.1` 은 2.9 도 받는다(semver 로 확인). `~2.1` 이라야 한다고 더했다. ② §8 의 "깨진 쪽은 언어가 아니라 도구" — 7.0 공지는 "거의 모든" TypeScript 코드라고 적고 JavaScript 파일의 검사는 바뀌었다고 따로 적는다. Vue 등이 6.0 에 머문다는 말에는 7.1 의 content mapper 를 더했다. ③ §9 에서 "실행 모형은 바뀌지 않는다"의 근거를 비목표(성능 최적화)에서 목표(실행 중 동작의 보존)로 바꿨다. ④ 단정이 넘친 문장에 예외를 달았다(`any` 는 `never` 에 들어가지 못한다 · 타입 정보가 있어야 하는 `const enum` 변환 · 상위 집합이어도 타입 오류는 날 수 있다 — 셋 다 돌려 확인). 질문 글 · 정답 글 · 단계 학습은 없어 대조하지 않았다. 남은 약한 곳: §2 · §6 · §9 의 다른 언어와의 대비와 쓰임새는 출처 없는 일반 지식과 해석이고, Node.js 의 type stripping 과 TypeScript 7.1 은 돌리지 않고 문서로만 보았다.
