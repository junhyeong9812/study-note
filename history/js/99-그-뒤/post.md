# JavaScript — 그 뒤 (2026-12 기준)

---

## 원본이 멈춘 자리

원문 6편은 갈래마다 멈춘 자리가 다르다. 한 지점으로 묶이지 않으므로 갈래별로 적는다.

| 갈래 | 원문이 다룬 마지막 사건 | 원문 위치 |
|------|------------------------|-----------|
| 언어(ECMAScript) | **ES2023**까지 열거(`Array.findLast`·`toSorted`). TC39 단계는 2024년 신설된 **Stage 2.7**까지 | `02-ES6-모던.md` 294·314행 |
| 런타임 | **Deno 1.0**(2020.05)·**Bun 0.1**(2022.07). Bun의 Zig→Rust 재작성은 "2026년 들어 … 진행 중"으로 | `03-Node-런타임.md` 16\~17·204행 |
| 빌드·도구 | **Next.js 16**(2025)부터 Turbopack 기본. Rolldown은 "Vite의 미래 번들 코어"로 | `05-빌드-생태계.md` 320·323행 |
| 프레임워크 | **Svelte 5**(2024.10) runes. React Compiler는 "응수하는 중" | `06-프레임워크-진화.md` 192·202행 |

그래서 이 문서가 메우는 간격도 갈래마다 다르다.

- **언어는 간격이 크다** — ES2024·ES2025·ES2026 세 버전이 통째로 비어 있다.
- **런타임·도구·프레임워크는 간격이 작다** — 원문이 2026년 초의 진행형 서술까지 닿아 있어, 여기서는 그 "진행 중"이 어떻게 됐는지만 본다.

**분량을 간격에 맞춘다.** 언어 절이 길고 나머지가 짧은 것은 그 때문이다.

기준일은 **2026-12-22**이다.\
처음 판은 **2026-09-20**까지를 담았고, 그 뒤의 일은 「2026-09-20 뒤」 소제목(5절)과 「예정」 절에 덧붙인 표로 이었다.\
2026-12-10 판 뒤의 열이틀은 「2026-12-10 뒤」 소제목(6절)과 문단 머리의 같은 표시로 한 번 더 이었다 — 그 표시가 없는 문장은 2026-12-10 판 그대로다.\
1\~4절은 2026-09-20 판의 기록이다 — 사실이 바뀐 자리에만 5절을 가리키는 줄을 달았다.\
「**정정(2026-12-10)**」은 2026-12-10 에 이미 틀렸거나 낡은 문장을 고친 자리, 「**보충(2026-12-10)**」은 틀리지 않았지만 빠뜨린 사실을 더한 자리다.

> **정본(正本)** — 여럿 중 기준이 되는 원본 문서.\
> 예: 01\~06편의 정본은 `~/project/js-history/`의 같은 이름 파일이고, 이 편에는 그런 정본이 없다.

---

## 그 뒤 무슨 일이 있었나

### 1. 언어 — ES2024·ES2025·ES2026 세 버전이 나왔다

원문이 적은 규칙은 그대로다 — **"Stage 4에 도달한 제안만 그해 에디션에 실린다"**, 그리고 매년 6\~7월 Ecma 총회 비준.
그 규칙대로 세 버전이 차례로 비준됐다.

| 판 | ECMA-262 | 비준 |
|----|----------|------|
| ECMAScript 2024 | 15th edition | 2024년 6월 |
| ECMAScript 2025 | 16th edition | 2025년 6월 |
| ECMAScript 2026 | 17th edition | 2026년 6월 30일, 제131차 총회(제네바) |

- 15·16·17판의 발행 시점이 각각 2024년 6월·2025년 6월·2026년 6월이라는 것은 Ecma의 ECMA-262 표준 페이지가 판별로 적어 두고 있다. (출처: [ECMA-262 — Ecma International](https://ecma-international.org/publications-and-standards/standards/ecma-262/), 1차)
- ES2026이 17판이고 2026년 6월 30일 제131차 Ecma 총회에서 승인됐다는 것은 Ecma International의 승인 공지에 적혀 있다.\
  같은 총회에서 ECMA-402(국제화 API)는 **13판 = ECMAScript 2025 판**이 승인됐다 — 본체와 국제화 API는 판 번호가 따로 간다. (출처: [Ecma International approves new standards](https://ecma-international.org/news/ecma-international-approves-new-standards-14/), 1차)
- ES2026 명세 본문 표지에도 "ECMA-262, 17th edition, June 2026"과 "seventeenth edition"이 적혀 있다. (출처: [ECMAScript 2026 Language Specification](https://262.ecma-international.org/17.0/index.html), 1차)

#### ES2024 (15판)에 들어간 것

명세 서문이 직접 열거하는 항목은 이렇다 — ArrayBuffer·SharedArrayBuffer의 **크기 변경과 소유권 이전**, 문자열 집합을 다루는 **정규식 `/v` 플래그**, `Promise.withResolvers`, 데이터를 묶는 `Object.groupBy`·`Map.groupBy`, 공유 메모리 변화를 비동기로 기다리는 `Atomics.waitAsync`, 그리고 문자열이 올바른 유니코드인지 보고 고치는 `String.prototype.isWellFormed`·`toWellFormed`. (출처: [ECMA-262 17판 Introduction](https://262.ecma-international.org/17.0/index.html), 1차)

#### ES2025 (16판)에 들어간 것

명세 서문이 열거하는 항목 — **`Iterator` 전역**과 그에 딸린 정적/프로토타입 메서드, `Set.prototype`의 집합 연산 메서드들, **JSON 모듈 import**와 **import attributes 문법**, `RegExp.escape`, 정규식 안에서 플래그를 켜고 끄는 **modifiers 문법**, `Promise.try`, 그리고 `Float16Array`와 `DataView.prototype.getFloat16`·`setFloat16`·`Math.f16round`. (출처: [ECMA-262 17판 Introduction](https://262.ecma-international.org/17.0/index.html), 1차)

여기서 **import attributes**는 원문 05편이 다룬 ESM 이야기의 뒷이야기다 — 모듈을 들여올 때 그것이 무엇인지(예: JSON) 문법으로 밝히는 장치이고, JSON 모듈이 그 첫 소비자다.

> **import attributes** — `import` 문에 그 모듈의 종류 같은 속성을 덧붙이는 문법.\
> 예: `import data from "./d.json" with { type: "json" };`

#### ES2026 (17판)에 들어간 것

「정정(2026-12-10)」 ES2026 명세(17판)의 서문에는 "ECMAScript 2026이 무엇을 들여왔다"는 문단이 없다(서문의 판별 설명은 ES2025에서 끝난다).
대신 TC39의 완료 제안 목록이 ES2026 소속으로 적는 7건은 다음과 같고, 7건 모두 17판 본문에 실제로 들어 있는 것을 확인했다.

| 제안 | 본문에 생긴 것 |
|------|---------------|
| Upsert | `Map.prototype.getOrInsert`·`getOrInsertComputed` |
| JSON.parse source text access | `JSON.rawJSON`·`JSON.isRawJSON` |
| Iterator Sequencing | `Iterator.concat` |
| Uint8Array to/from Base64 | `Uint8Array.prototype.toBase64`·`fromBase64` 계열 |
| Math.sumPrecise | `Math.sumPrecise` |
| Error.isError | `Error.isError` |
| Array.fromAsync | `Array.fromAsync` |

(출처: [tc39/proposals — finished-proposals.md](https://github.com/tc39/proposals/blob/main/finished-proposals.md), 1차 / 본문 확인: [ECMA-262 17판](https://262.ecma-international.org/17.0/index.html), 1차)

「보충(2026-12-10)」 17판 서문에 없던 그 문단은 다음 판의 초안에 생겼다 — 2026-11-24 의 ES2027 초안 서문은 "ECMAScript 2026, the 17th edition, added Math.sumPrecise …"로 시작하는 문단을 싣고, 그 항목은 위 표의 일곱 건과 맞는다. (출처: [ECMA-262 초안](https://tc39.es/ecma262/), 2026-11-24 판, 1차)

#### ★ Stage 4인데 아직 안 나온 것 — Temporal·Explicit Resource Management

여기가 이 절에서 가장 헷갈리기 쉬운 자리다.

원문 02편이 적은 대로 **Stage 4는 "완료(Finished)"이지, "이미 릴리스됐다"가 아니다.**
Stage 4에 닿은 제안은 *다음* 연간 스냅샷에 실린다. 그래서 "Stage 4다"와 "ES2026에 있다"는 다른 말이다.

2026-09 시점에 Stage 4이면서 **발행 예정 연도가 2027**로 적힌 제안이 넷 있다.\
괄호 안은 완료 제안 목록의 「Meeting Notes」 열이 "for stage 4"라고 적는 회의다.

- **Temporal** — 날짜·시각 API (**2026-03** 회의)
- **Explicit Resource Management** — `using` / `await using` (2025-05 회의에 "for stage 4" 항목이 있고, 2026-03·2026-05에 후속 보고가 이어진다)
- **Atomics.pause** (**2026-05** 회의)
- **Joint Iteration** (**2026-05** 회의)

**가르는 것은 "몇 년도에 Stage 4가 됐나"가 아니다.**\
같은 목록에서 **Upsert는 2026-01 회의에서 Stage 4가 됐는데 ES2026(17판)에 실렸다** — 위 Temporal(2026-03)보다 두 달 앞선다.\
즉 기준은 **그해 판의 내용이 굳는 시점보다 앞이냐 뒤냐**이지 연도가 아니다.\
"2026년에 Stage 4 = ES2027"로 읽으면 Upsert가 설명되지 않는다.

(출처: [tc39/proposals — finished-proposals.md](https://github.com/tc39/proposals/blob/main/finished-proposals.md), 1차)

> 2026-09-20 뒤 이 넷에 **다섯이 더 붙었다** — Iterator Chunking·Iterator Includes·Iterator Join·Dynamic Code Brand Checks(2027 발행 예정), 그리고 발행 예정 연도가 아직 비어 있는 Import Text. 5절의 「언어」에 잇는다.

ES2026 명세 본문을 실제로 뒤져 확인했다 — `DisposableStack`·`AsyncDisposableStack`·`Atomics.pause`·`Iterator.zip`은 **17판에 없다**.
`Temporal`이라는 글자는 17판에 나오지만, 그것은 날짜 문자열 문법의 기호 이름(`TemporalDecimalFraction` 등)이고 **Temporal API가 아니다**. (출처: [ECMA-262 17판 전문 검색](https://262.ecma-international.org/17.0/index.html), 1차)

> 흔한 오해와 대조 — "Temporal은 Stage 4니까 ES2026에 들어갔겠지"는 성립하지 않는다.\
> 위의 1차 확인이 말하는 것은 이렇다: 둘은 Stage 4이지만 **발행 예정은 ES2027**이고, 17판 본문에 없다.\
> 즉 "표준으로 확정됐다"와 "ES2026 판에 실렸다"는 지금 서로 다른 문장이다.

#### Stage 3 — 아직 표준이 아닌 것들

원문이 "Stage 3부터 Babel로 먼저 쓴다"고 적은 그 칸에는 2026-09 현재 이런 제안들이 있다: Source Phase Imports, Deferring Module Evaluation, Import Text, Iterator Chunking, Iterator Includes, Iterator Join, Error Stack Accessor, RegExp Buffer Boundaries, Await Dictionary, Dynamic Code Brand Checks, Non-extensible Applies to Private, Legacy RegExp features. (출처: [tc39/proposals — README](https://github.com/tc39/proposals), 1차)

**이 목록은 "곧 표준이 된다"는 뜻이 아니다.** 원문이 적은 대로 Stage 3는 구현·피드백 단계이고, 여기서 철회되거나 되돌아가는 일도 있다.

> 이 12건은 2026-09-20 의 목록이다. 2026-12-10 에는 다섯이 Stage 4로 올라가고 하나가 새로 들어와 8건이다 — 5절.

---

### 2. 런타임 — Node·Deno·Bun

**언어와 런타임은 다르다.** 위 1절은 Ecma TC39가 매년 비준하는 *언어 표준*이고, 이 절은 그 언어를 돌리는 *프로그램*들이다.
결정 주체도(위원회 vs 각 프로젝트) 주기도(연 1회 vs 프로젝트마다) 다르므로 섞어 읽으면 안 된다.

#### Node.js — 2026-09-20 에는 26이 Current, 24가 Active LTS

원문 03편은 Node의 버전 번호를 따라가지 않았다. 2026-09-20 현재 공식 릴리스 일정표의 상태는 이렇다.

| 계열 | 상태 | 최초 릴리스 | EOL |
|------|------|-------------|-----|
| 26.x | Current | 2026-05-05 | 2029-04-30 |
| 24.x (Krypton) | Active LTS (2025-10-28\~) | 2025-05-06 | 2028-04-30 |
| 22.x (Jod) | Maintenance LTS (2025-10-21\~) | 2024-04-24 | 2027-04-30 |
| 20.x (Iron) | End-of-life | 2023-04-18 | 2026-04-30 |

(출처: [nodejs/Release — README](https://github.com/nodejs/Release/blob/main/README.md), 1차. 일정표에는 "Dates are subject to change"가 함께 적혀 있다.)

> 이 표는 2026-09-20 의 상태다. 그 뒤 26.x가 Active LTS로, 24.x가 Maintenance LTS로 넘어갔고, 27.x는 「Alpha」라는 새 단계로 시작했다 — 5절.

여기서 언어 절과 **엇갈리는 지점**이 하나 있고, 그게 이 문서에서 가장 조심해야 할 자리다.

- **Node.js 26(2026-05-05)은 Temporal API를 기본 켜짐으로 들여왔다.** 릴리스 노트의 표현 그대로 "The Temporal API is now enabled by default in Node.js 26"이다. (출처: [Node.js 26.0.0 릴리스 노트](https://nodejs.org/en/blog/release/v26.0.0), 1차)
- 그런데 위 1절에서 확인했듯 **Temporal은 ES2026(17판)에 없다** — 발행 예정은 ES2027이다.

즉 **런타임이 언어 표준보다 먼저 켠다.** 원문 02편이 "브라우저·Node·Babel이 Stage 3부터 선제 구현하므로 표준 비준 전에 이미 그 기능을 쓰는 경우가 많다"고 적은 그 구조가, Temporal에서 그대로 재현된 것이다.
"내 Node에서 `Temporal`이 돌아간다"는 "Temporal이 ES2026에 실렸다"를 뜻하지 않는다.

Node 26이 얹은 V8 14.6(Chromium 146)에는 위 ES2026 항목 중 Upsert(`getOrInsert`·`getOrInsertComputed`)와 Iterator sequencing(`Iterator.concat`)이 들어 있다. (출처: [Node.js 26.0.0 릴리스 노트](https://nodejs.org/en/blog/release/v26.0.0), 1차)

한 계열 앞의 Node.js 24(2025-05-06)는 V8 13.6과 함께 `Float16Array`·`using`(Explicit Resource Management)·`RegExp.escape`·`Error.isError`를 들여왔고, npm 11을 묶었으며, 실험 플래그였던 `--experimental-permission`을 `--permission`으로 줄였다. (출처: [Node.js 24.0.0 릴리스 노트](https://nodejs.org/en/blog/release/v24.0.0), 1차)

Node의 TypeScript 지원에는 **되돌림**이 하나 있다 — Node 26은 `--experimental-transform-types` 플래그를 **제거**했다(SEMVER-MAJOR). (출처: [Node.js 26.0.0 릴리스 노트](https://nodejs.org/en/blog/release/v26.0.0), 1차)

#### Deno — 2.0에서 노선을 틀었고, 2.9까지 왔다

원문이 적은 Deno의 초기 노선은 "Node와 비호환"이었다(원문 03편 184행이 Bun의 Node 호환성과 대비해 적는다).
**그 노선이 뒤집혔다.**

- **Deno 2.0**(2024년 10월 9일) — Node.js·npm 하위 호환을 전면에 내세웠다.\
  `package.json`·`node_modules` 네이티브 지원, `deno install`·`deno add`·`deno remove` 명령, 워크스페이스/모노레포 지원이 함께 왔다.\
  공지는 그러면서도 "Deno's goal is not to become a Node clone"이라고 못 박는다. (출처: [Announcing Deno 2](https://deno.com/blog/v2.0), 1차)
- **Deno 2.9**(2026년 6월 25일) — Node.js 26 호환(보고 버전 v26.3.0), npm·pnpm·yarn·Bun 락파일을 그대로 읽는 `deno install`, import attributes를 쓴 CSS 모듈 import, 웹 암호 API의 post-quantum 알고리즘(ML-KEM·ML-DSA·SLH-DSA). (출처: [Deno 2.9](https://deno.com/blog/v2.9), 1차)

> **락파일(lockfile)** — 의존성의 정확한 버전을 고정해 적어 두는 파일.\
> 예: `package-lock.json`·`pnpm-lock.yaml`처럼 도구마다 형식이 달라, 도구를 갈아타면 보통 다시 해석해야 한다.

> 2026-09-20 뒤인 2026-10-09 에 Deno 팀 전체가 Cloudflare에 합류한다고 알렸다 — 5절.

#### Bun — 0.1에서 1.4까지, 그리고 Zig에서 Rust로

원문은 Bun을 0.1(2022.07)에서 멈춰 세우고, 마지막에 "2026년 들어 Zig에서 Rust로의 재작성을 진행 중"이라고만 덧붙였다.
**그 "진행 중"이 끝났다.**

| 시점 | 사건 |
|------|------|
| 2023-09-08 | Bun 1.0 — "production-ready" 선언 |
| 2025-10-10 | Bun 1.3 — 무설정 프론트엔드 개발, 통합 SQL API, 내장 Redis 클라이언트 |
| 2025-12-02 | Bun이 Anthropic에 인수됨 |
| 2026-05-03 \~ 05-14 | Zig → Rust 이식 작업 |
| 2026-07-08 | Jarred Sumner이 재작성기를 공개 |
| 2026-08-20 | **Bun 1.4 — Rust로 쓰인 첫 릴리스** |

- Bun 1.0은 2023년 9월 8일 공개됐다. (출처: [Bun 1.0](https://bun.com/blog/bun-v1.0), 1차)
- Bun 1.3은 2025년 10월 10일. (출처: [Bun 블로그 목록](https://bun.com/blog), 1차)
- Anthropic 인수는 2025년 12월 2일 Bun 블로그의 "Bun is joining Anthropic"에 적혀 있다. (출처: [Bun 블로그 목록](https://bun.com/blog), 1차)
- 재작성기 본문의 숫자는 이렇다 — 주석을 뺀 Zig 코드 **535,496줄**, 기간 **11일**(5월 3일 시작 → 5월 14일 머지), **머지 포함 6,778 커밋**(머지를 뺀 수는 6,502로 따로 적혀 있다).\
  동기로 적힌 것은 **메모리 안전**이다 — 글은 버그 목록의 상당수가 use-after-free·double-free·에러 경로에서의 해제 누락이고 "In safe Rust, these are compiler errors"라고 적는다.\
  **속도는 동기가 아니라 이식 결과로 따로 보고된다** — 전반적으로 2\~5%, `Bun.serve`는 169.6k → 177.7k req/s(+4.8%)다.\
  글은 "Bun v1.3.14 was the last version of Bun written in Zig. Bun v1.4.0 will be the first version of Bun written in Rust"라고 적는다. (출처: [Rewriting Bun in Rust](https://bun.com/blog/bun-in-rust), 1차)
- Bun 1.4는 2026년 8월 20일 릴리스됐다.\
  공지는 "Bun 1.4 adds +1,517 tests from the Node.js test suite"라고 적는다.\
  「정정(2026-12-10)」 같은 글의 본문은 그 테스트를 "We've added +1,517 tests from the Node.js test suite to run on every commit of Bun."이라고 적고, 같은 글의 통계 칸은 이 수에 "+1,517 newly passing tests"라는 이름을 붙인다 — 매 커밋 돌리도록 더한 테스트이면서, 통계 칸의 이름으로는 새로 통과한 테스트다. (출처: [Bun 1.4](https://bun.com/blog/bun-v1.4), 1차)

Bun 1.4가 적은 성능 수치는 **그 수치가 실린 표에 물리적으로 붙어 있는 조건과 함께**만 옮긴다.\
Fastify 서버의 최대 메모리 **233MB → 120MB**가 실린 표에 붙은 조건 줄은 하나뿐이다 — "Peak memory under load (1,000,000 requests with 64 connections; 100,000 for Next.js and Vite)".\
즉 **100만 요청·64연결 부하에서 잰 최대 메모리**이고, 하드웨어나 측정 도구를 적은 줄은 그 표에 없다. (출처: [Bun 1.4](https://bun.com/blog/bun-v1.4), 1차)

> 주의 — 233MB는 **Bun 1.3**, 120MB가 **Bun 1.4**다.\
> 즉 이 쌍은 Zig판과 Rust판의 비교다.\
> 다만 **같은 표에는 Node.js 26 열도 있다**(fastify 156MB). 그러니 "Node와 나란히 놓지 않은 표"는 아니다 — 표는 비교하고, 위의 233→120 **쌍만** Bun 내부 비교다.\
> 원문 03편이 적은 "벤치마크 조건에 따라 Node·Deno 대비 수 배"와는 다른 비교다.

> **한 공지 안에서도 절마다 조건 줄이 다르다.** 같은 Bun 1.4 공지의 패키지 설치 벤치마크에는 "Linux x64, EPYC 9R14 … medians of 3, peak memory is the largest of the 3 runs"가, 스트림·바디 벤치마크에는 "AMD EPYC 9R14, Linux x64 … Median of 3 runs, one process per run, peak RSS from `/usr/bin/time -v`"가 따로 붙어 있다.\
> **다른 절의 조건 줄을 이 표의 수치에 옮겨 붙이면 안 된다.** (출처: 같은 글, 1차)

#### "JavaScript" 상표 다툼 — 아직 안 끝났다

원문에는 없는 갈래다.\
Deno가 Oracle의 "JavaScript" 상표 취소를 미국 특허상표청(USPTO)에 청구한 날은 **2024년 11월 22일**이다 — 청구 사실을 알린 글이 "On November 22, 2024, Deno formally filed a petition with the USPTO to cancel Oracle's"라고 적는다. (출처: [Deno v. Oracle: Canceling the JavaScript Trademark](https://deno.com/blog/deno-v-oracle), 2024-11-25, 1차)\
근거는 셋 — **일반명칭화(genericness)·포기(abandonment)·사기(fraud)**. (출처: 같은 글, 1차)

이 중 **사기 주장은 2025년 6월 18일 상표심판원(TTAB)이 각하**했고, 나머지 둘은 계속된다.\
그 글은 이어질 일정도 적는다 — **8월 7일 Oracle이 청구서의 각 항목에 답변**("On August 7, Oracle must respond to every paragraph of our cancellation petition"), **9월 6일 디스커버리 개시**("Discovery begins September 6."). 연도는 글이 발행된 2025년이다. (출처: [JavaScript™ Trademark Update](https://deno.com/blog/deno-v-oracle4), 2025-06-27, 1차)

**2026-09-20 판은 최종 결론을 확인하지 못했다.**\
그 판은 "Deno 측의 마지막 공개 업데이트가 2025년 6월 글"이라고 적었다.\
「정정(2026-12-10)」 **그 뒤 글이 하나 더 있었다.** 2025-09-18의 모금 글이고, 2026-09-20 판이 놓친 것이다(5절).\
2026-12-10 판에서 USPTO의 사건 기록(TTABVUE)을 직접 열어 그 뒤를 이었다 — 사건은 결론 없이 **중지(suspended)** 상태다. 5절.

---

### 3. 빌드·도구 — Rolldown이 실제로 들어왔고, TypeScript는 Go로 갔다

#### Vite 8 — Rolldown이 기본 번들러가 됐다

원문 05편은 Rolldown을 "Vite의 미래 번들 코어"라고만 적었다. **그 미래가 도착했다.**

- **Vite 8**(2026년 3월 12일)이 Rolldown을 기본 번들러로 싣고 나왔다.\
  공지의 표현은 "Vite 8 ships with Rolldown as its single, unified, Rust-based bundler"다.\
  공지는 Vite의 자리를 "빌드 도구(Vite) · 번들러(Rolldown) · 컴파일러(Oxc)"가 맞물린 **엔드투엔드 툴체인의 입구**로 설명한다. (출처: [Announcing Vite 8](https://vite.dev/blog/announcing-vite8), 1차)
- 그 사이 블로그에 공지된 릴리스는 Vite 6(2024-11-26) → Vite 7(2025-06-24) → Vite 8(2026-03-12) → Vite 8.1(2026-06-23)이다. (출처: [Vite 블로그 목록](https://vite.dev/blog), 1차)\
  「정정(2026-12-10)」 블로그 글 없이 GitHub 릴리스로만 나온 8.2(2026-07-30)·8.3(2026-09-10)이 2026-09-20 전에 이미 있었다. 그 뒤의 8.4는 5절. (출처: [npm 레지스트리 — vite](https://registry.npmjs.org/vite)의 게시 시각, 1차)

**여기서 원문의 구도가 하나 완성된다.** 원문은 1세대 파편화(도구마다 별개 + 전부 JS라 느림)가 "네이티브 언어 + 통합" 두 축으로 흡수되는 중이라고 적었는데, Vite 8은 그 두 축을 한 릴리스에 같이 담았다 — 번들러 코어가 Rust로 쓰였고(네이티브), 공지가 감사를 표한 두 전임자(개발 서버의 esbuild, 프로덕션의 Rollup)가 맡던 자리를 하나로 합쳤다(통합).

빌드 시간 수치에 대해서는 조심해야 한다.\
Vite 8 공지가 드는 숫자(Linear 46초 → 6초 등)는 **베타·프리뷰 단계에서 각 회사가 자기 프로젝트를 재 본 값**이고, 공지에 측정 환경·설정이 적혀 있지 않다.\
그래서 이 문서는 그 수치를 "일반적으로 몇 배 빨라진다"로 옮기지 않는다. (출처: [Announcing Vite 8](https://vite.dev/blog/announcing-vite8), 1차)

#### TypeScript 7 — Rust가 아니라 **Go**다

원문 05편은 "Rust 물결"이라는 제목으로 swc·oxc·Turbopack·Rspack·Rolldown·Biome을 묶었다.
**TypeScript 컴파일러는 그 물결에 합류하지 않았다 — Go로 갔다.** 여기서 "빠른 도구 = Rust"라는 오해가 깨진다.

| 판 | 날짜 | 무엇 |
|----|------|------|
| TypeScript 6.0 | 2026-03-23 | JavaScript 코드베이스에 기반한 **마지막** 릴리스 |
| TypeScript 7.0 RC | 2026-06-18 | Go 기반 컴파일러 |
| **TypeScript 7.0** | 2026-07-08 | Go로 만든 네이티브 판 정식 |

- TypeScript 7은 **재작성(rewrite)이 아니라 이식**(port)이다 — 공지는 "the structure and logic of the original codebase"를 유지해 두 컴파일러의 결과가 일치하도록 했다고 적는다. (출처: [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/), 2026-07-08, 1차)
- 공지가 드는 전체 빌드 속도 향상은 **7.7배\~11.9배**이고, 그 값은 **특정 코드베이스의 전체 빌드**를 잰 것이다 — VS Code 125.7초 → 10.6초(11.9배), Sentry 139.8초 → 15.7초(8.9배), Playwright 12.8초 → 1.47초(8.7배). 메모리는 프로젝트에 따라 6\~26% 감소. (출처: 같은 글, 1차)
- **아직 안 끝난 부분이 있다.** TypeScript 7.0에는 **안정된 프로그래매틱 API가 없다.**\
  그래서 TypeScript를 자기 컴파일러 안에 끼워 쓰는 도구들(공지는 Volar를 예로 든다)은 당분간 6.0에 머물러야 한다.\
  API는 7.1에 예정돼 있다. (출처: 같은 글, 1차)\
  → 2026-12-10 현재 7.1은 **RC까지** 나왔고, 그 RC에 새 API가 들어 있다. 정식은 아직이다 — 5절.

> **프로그래매틱 API(programmatic API)** — 명령줄로 실행하는 대신, 다른 프로그램이 코드로 불러 쓰는 진입점.\
> 예: 에디터의 언어 서버가 `tsc`를 프로세스로 띄우는 대신 컴파일러를 라이브러리처럼 불러 쓰는 경우.

#### Next.js — 16에서 Turbopack이 기본이 됐고, 2026-09-20 에 16.3까지 왔다

원문은 "Next.js 16(2025)부터 기본 번들러"라고만 적었다. 그 릴리스의 실제 날짜와 내용은 이렇다.

- **Next.js 16**(2025년 10월 21일) — Turbopack이 **stable**이 되어 모든 앱의 기본 번들러가 됐고, `use cache`와 PPR을 쓰는 Cache Components 모델, React Compiler 지원(stable), React 19.2 지원이 함께 왔다. 16.0 릴리스에서 Build Adapters API는 **alpha**, Turbopack 파일시스템 캐싱은 **beta**로 표시돼 있었다.
- 그 뒤 **16.2**(2026-03-18), **16.3**(2026-08-03)이 나왔다. (출처: [Next.js 블로그 목록](https://nextjs.org/blog), 1차)\
  「보충(2026-12-10)」 그 앞에 16.1(2025-12-18)이 있었다(아래).\
  2026-09-20 뒤의 16.4·16.5는 5절.
- 「정정(2026-12-10)」 그 두 「alpha·beta」는 **2026-09-20 전에 이미 stable이 됐다.**\
  `next dev`의 Turbopack 파일시스템 캐싱은 16.1(2025-12-18)에서 "now stable and on by default"가 됐고(출처: [Next.js 16.1](https://nextjs.org/blog/next-16-1), 1차), Adapter API는 16.2에서 stable이 됐다 — 공지의 문장은 "Next.js 16.2 ships with a stable, public" 뒤에 Adapter API 링크가 붙는 꼴이다(출처: [Next.js Across Platforms](https://nextjs.org/blog/nextjs-across-platforms), 2026-03-25, 1차).\
  16.1 공지는 `next build`의 파일시스템 캐싱은 그 뒤에 안정화하겠다고 적는다.\
  2026-09-20 판은 16.0의 표시를 그대로 「아직 안 끝난 것」에 옮겼었다.\
  「보충(2026-12-10)」 16.1이 예고한 `next build` 쪽 캐싱은 16.3(2026-08-03)에서 기본으로 켜졌다 — 16.3 공지는 "The disk caching feature that's been speeding up dev since 16.1 now works with next build and is enabled by default"라고 적는다(그 문장에 stable이라는 낱말은 없다). (출처: [Next.js 16.3](https://nextjs.org/blog/next-16-3), 1차)

---

### 4. 프레임워크 — React가 Meta를 떠났고, Angular는 zoneless를 기본값으로 했다

> 「정정(2026-12-10)」 이 절의 제목은 2026-09-20 판에서 「Angular는 Zone.js를 뺐다」였다 — 아래 「Angular」대로 v21은 새 앱을 zoneless로 만들고 기존 앱에는 마이그레이션을 따로 둔 것이어서, 제목을 본문에 맞췄다.

#### React 19와 그 뒤

- **React 19**(2024년 12월 5일)에서 Actions·`use`·**Server Components**·`ref`를 그냥 prop으로 받기·문서 메타데이터 지원이 **stable**로 들어갔다.\
  단, 공지는 **Server Components의 구현용 내부 API는 semver를 따르지 않으며 19.x 마이너 사이에서도 깨질 수 있다**고 명시한다 — 프레임워크는 React 버전을 고정하라고 적는다. (출처: [React v19](https://react.dev/blog/2024/12/05/react-19), 1차)
- 이후 **19.2**(2025-10-01), **19.3**(2026-09-09)이 나왔다.\
  2026-09-20 현재 React 20은 없다(2026-12-10 에도 없다 — 5절). (출처: [React 블로그 목록](https://react.dev/blog), 1차)

원문 06편이 "RSC는 서버/클라이언트 경계라는 새 멘탈 모델이 진입 장벽을 높였다"고 적은 반작용에는 **보안 쪽 후속담**도 붙었다.

2025년 12월부터 React Server Components에서 취약점이 잇달아 공지됐다.\
**시작은 CVSS 10.0짜리 무인증 원격 코드 실행이다** — 이 첫 항목을 빼고 뒤의 것들만 세면 사건의 크기를 통째로 잘못 읽는다.

| 공지일 | CVE | 무엇 | CVSS | 수정판 |
|--------|-----|------|------|--------|
| **2025-12-03** | **CVE-2025-55182** | **무인증 원격 코드 실행** | **10.0** | 19.0.1 · 19.1.2 · 19.2.1 |
| 2025-12-11 | CVE-2025-55183 | 소스 코드 노출 | 5.3 | 19.0.4 · 19.1.5 · 19.2.4 |
| 2025-12-11 | CVE-2025-55184 | 서비스 거부 | 7.5 | 19.0.4 · 19.1.5 · 19.2.4 |
| 2025-12-11 | CVE-2025-67779 | 서비스 거부 | 7.5 | 19.0.4 · 19.1.5 · 19.2.4 |
| 2026-01-26 | CVE-2026-23864 | 서비스 거부 | 7.5 | 19.0.4 · 19.1.5 · 19.2.4 |

- **12월 3일 — CVE-2025-55182(CVSS 10.0).** 공지의 표현은 "An unauthenticated attacker could craft a malicious HTTP request to any Server Function endpoint that, when deserialized by React, achieves remote code execution on the server"다.\
  영향 범위는 `react-server-dom-webpack`·`react-server-dom-parcel`·`react-server-dom-turbopack`의 19.0·19.1.0·19.1.1·19.2.0이고, 수정판은 **19.0.1·19.1.2·19.2.1**이다. (출처: [Critical Security Vulnerability in React Server Components](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components), 2025-12-03, 1차)
- **12월 11일 — 세 건이 한꺼번에.** 소스 코드 노출 CVE-2025-55183(5.3, 12월 3일 보고), 서비스 거부 CVE-2025-55184(7.5, 12월 4일 보고), 내부에서 찾은 누락 케이스 CVE-2025-67779(7.5).\
  소스 코드 노출 쪽에는 범위를 좁히는 단서가 붙어 있다 — "Secrets hardcoded in source code may be exposed, but runtime secrets such as `process.env.SECRET` are not affected".
- **2026년 1월 26일 — CVE-2026-23864(7.5).** 12월 패치로 막히지 않은 서비스 거부가 더 남아 있었다.\
  영향 범위는 `19.0.0`\~`19.0.3`·`19.1.0`\~`19.1.3`·`19.2.0`\~`19.2.3`, 수정판은 19.0.4·19.1.5·19.2.4다.

> 「정정(2026-12-10)」 12월 11일(UTC)에는 패치가 두 번 올라왔다 — 먼저 19.0.2·19.1.3·19.2.2가 나왔고, 같은 날 뒤이어 19.0.3·19.1.4·19.2.3이 나왔다. 둘째 패치를 낸 권고는 첫 패치를 두고 "the fix to address CVE-2025-55184 in React Server Components was incomplete"라고 적는다.\
> 그 둘째 패치도 **불완전했다**는 것은 2026-01-26 갱신으로 공지에 붙은 문장이다 — "If you updated to 19.0.3, 19.1.4, and 19.2.3, these are incomplete, and you will need to update again". 그래서 위 표의 수정판이 19.0.4·19.1.5·19.2.4다.\
> (출처: [Denial of Service and Source Code Exposure in React Server Components](https://react.dev/blog/2025/12/11/denial-of-service-and-source-code-exposure-in-react-server-components), 2025-12-11 발행·2026-01-26 갱신 · [GHSA-2m3v-v2m8-q956](https://github.com/react/react/security/advisories/GHSA-2m3v-v2m8-q956) · [GHSA-7gmr-mq3h-m5h9](https://github.com/react/react/security/advisories/GHSA-7gmr-mq3h-m5h9) · [npm 레지스트리 — react-server-dom-webpack](https://registry.npmjs.org/react-server-dom-webpack)의 게시 시각, 1차)

> 「정정(2026-12-10)」 이 표는 2026-01-26 에서 끝나지만, **2026-09-20 전에 권고가 셋 더 있었다**(2026-04-08·05-06·07-21, 모두 서비스 거부). 2026-09-20 판이 놓친 것이다. 그 셋과 9-20 뒤의 두 건은 5절의 「React」에 있다.

#### React Compiler — "응수하는 중"이 1.0이 됐다

원문은 React Compiler를 "응수하는 중"이라고 적었다. **2025년 10월 7일 v1.0이 나왔다.**

- 빌드 타임에 **자동 메모이제이션**을 하는 컴파일러이고, 조기 반환 뒤에도 조건부로 메모할 수 있다 — 손으로 쓰는 메모이제이션이 못 하는 일이다. React 17 이상과 호환된다.
- 컴파일러 기반 린트 규칙이 `eslint-plugin-react-hooks`의 권장 프리셋에 들어갔다.
- 공지가 적는 수치는 **Meta Quest Store 같은 앱에 적용한 결과로 적힌 값**이다 — 문장은 "The compiler has already shipped in apps like Meta Quest Store. We've seen initial loads and cross-page navigations improve by up to 12%, while certain interactions are more than 2.5× faster"다.\
  즉 **초기 로드·페이지 간 이동이 최대 12%, 일부 상호작용이 2.5배 이상**이고, 공지는 그 값을 어떤 환경에서 어떻게 쟀는지까지는 적지 않는다. (출처: [React Compiler v1.0](https://react.dev/blog/2025/10/07/react-compiler-1), 1차)

#### React Foundation — 소유권이 Meta에서 재단으로 넘어갔다

원문에 없는, 그리고 프레임워크 역사에서는 드문 종류의 사건이다.

**2026년 2월 24일, React·React Native·JSX의 소유권이 Meta에서 React Foundation으로 넘어갔다.** 재단은 Linux Foundation이 호스팅하고, 플래티넘 창립 멤버는 여덟 곳(Amazon·Callstack·Expo·Huawei·Meta·Microsoft·Software Mansion·Vercel), 초대 상임이사는 Seth Webster다. (출처: [The React Foundation](https://react.dev/blog/2026/02/24/the-react-foundation), 1차)

#### Angular — 옵셔널 zoneless가 기본값이 됐다

원문은 Angular signals를 두고 "세분 반응성·옵셔널 zoneless로 이동 중"이라고 적었다.\
**Angular v21부터 zoneless가 기본값이다.**\
공식 가이드의 문장은 "Zoneless is the default in Angular v21+ so you do not need to do anything to enable it"이고, v20에서는 `provideZonelessChangeDetection()`으로 직접 켜야 한다고 적는다. (출처: [Zoneless — Angular](https://angular.dev/guide/zoneless), 1차)

- **v21.0.0은 2025년 11월 19일**에 나왔고, 그 뒤 **v22.0.0이 2026년 6월 3일**에 나왔다 — 2026-09 현재 zoneless 기본값은 두 메이저째 이어지고 있다. (출처: [Angular — Releases](https://angular.dev/reference/releases), 1차)
- **"v21로 올리면 Zone.js가 저절로 빠진다"로 읽으면 안 된다.** 변경 로그의 표현이 갈라져 있다.\
  `angular/angular-cli` 21.0.0에는 "**Applications are zoneless by default**"가 적혀 있다 — **새로 만드는 애플리케이션**이 zoneless로 생성된다는 쪽이다. (출처: [angular/angular-cli — CHANGELOG.md, 21.0.0 (2025-11-19)](https://github.com/angular/angular-cli/blob/main/CHANGELOG.md), 1차)\
  `angular/angular` 21.0.0에는 "**Add migration for zoneless by default**"가 적혀 있다 — **이미 있는 앱**에는 마이그레이션이 따로 준비돼 있다는 쪽이다. (출처: [angular/angular — CHANGELOG.md, 21.0.0 (2025-11-19)](https://github.com/angular/angular/blob/main/CHANGELOG.md), 1차)

> **Zone.js** — 비동기 작업이 끝나는 순간을 가로채서 "이제 화면을 다시 그릴 때"라고 Angular에 알려 주던 라이브러리.\
> 예: `setTimeout`이 끝나면 Zone.js가 그것을 알아채고 변경 감지를 돌렸다 — zoneless는 그 알림을 시그널이 대신한다.

---

### 5. 2026-09-20 뒤 — 2026-12-10 까지

여기부터가 2026-12-10 판에서 이은 부분이다.\
가장 큰 사건은 둘이다 — **Deno 팀이 Cloudflare로 가면서 Deno 런타임 개발의 끝을 예고했고**, **Node.js 27이 새 릴리스 주기의 「Alpha」 단계로 시작했다.**\
나머지는 1\~4절이 따라가던 줄기의 다음 걸음과, 이 기간에 유난히 잦았던 보안 릴리스다.\
**2026-09-20 판이 놓친 일**(그 날보다 앞서 있었던 일)도 이 절에서 바로잡는다 — 「2026-09-20 판이 놓친」이라고 표시한 곳이다.

#### 언어 — Stage 4가 다섯 늘었고, ES2027 초안에 들어가기 시작했다

이 기간의 tc39/proposals 커밋 기록에 단계 변경으로 나오는 TC39 회의는 둘이다 — 2026-09-29\~30, 그리고 2026-12-01\~02.\
날짜는 커밋 메시지가 적는 "per 2026.09.29 TC39"·"per 2026.12.01 TC39" 꼴의 표기에서 읽었다. (출처: [tc39/proposals 커밋 기록](https://github.com/tc39/proposals/commits/main), 1차)

Stage 4로 올라간 것은 다섯이다.

| 제안 | Stage 4가 된 회의 | 발행 예정 연도 |
|------|------------------|---------------|
| Iterator Join | 2026-09-29 | 2027 |
| Iterator Includes | 2026-09-29 | 2027 |
| Iterator Chunking | 2026-09-29 | 2027 |
| Dynamic Code Brand Checks | 2026-09 | 2027 |
| Import Text | 2026-12-01 (커밋) / 2026-11 (표) | 비어 있음 |

- 앞의 셋은 커밋 메시지가 직접 적는다 — "Iterator Join to stage 4, per 2026.09.29 TC39" 등. (출처: [tc39/proposals 커밋 기록](https://github.com/tc39/proposals/commits/main), 1차)
- Dynamic Code Brand Checks는 Stage 4를 알리는 커밋 메시지가 따로 없다.\
  2026-10-14 의 "more proposal data updates" 커밋에서 Stage 3 표에서 빠지고 완료 표로 옮겨졌고, 완료 표의 회의 칸 맨 위가 `2026-09`다. (출처: [tc39/proposals — finished-proposals.md](https://github.com/tc39/proposals/blob/main/finished-proposals.md), 1차)
- Import Text는 **두 1차 표기가 어긋난다.** 커밋 메시지는 "Import Text to stage 4, per 2026.12.01 TC39"이고, 완료 표의 회의 칸은 `2026-11`이다.\
  같은 표에서 Import Text만 「Expected Publication Year」 칸이 비어 있다. (출처: 같은 표·커밋, 1차)

**Stage 3 목록은 12건에서 8건이 됐다.**\
2026-09-20 판의 12건에서 위의 다섯이 빠지고, "Curtailing the power of "Thenables""가 새로 들어왔다 — 커밋 메시지는 "Thenable curtailment to stage 3, per 2026.09.30 TC39"다.\
2026-12-10 의 Stage 3 표: Legacy RegExp features in JavaScript, Source Phase Imports, Deferring Module Evaluation, Non-extensible Applies to Private, Error Stack Accessor, RegExp Buffer Boundaries, Await Dictionary, Curtailing the power of "Thenables". (출처: [tc39/proposals — README](https://github.com/tc39/proposals), 1차)

**ES2027 초안에는 Stage 4 제안들이 들어가기 시작했다.**\
2026-12-10 에 연 명세 초안의 표지는 "Draft ECMA-262 / November 24, 2026"·"ECMAScript® 2027 Language Specification"이다.\
그 초안 본문을 글자로 검색하면 `DisposableStack`·`Atomics.pause`·`Iterator.zip`·`Iterator.prototype.chunks`·`Iterator.prototype.windows`·`Iterator.prototype.includes`·`Iterator.prototype.join`이 나온다.\
**Temporal API는 아직 없다** — `Temporal`로 시작하는 글자는 17판과 같이 날짜 문자열 문법의 `TemporalDecimalSeparator`·`TemporalDecimalFraction`뿐이다. (출처: [ECMA-262 초안](https://tc39.es/ecma262/), 2026-11-24 판, 1차)

> 초안은 판(edition)이 아니다 — ES2027(18판)의 비준은 원문의 규칙대로라면 2027년 6\~7월 Ecma 총회다.\
> 그러니 「ES2027에 Temporal이 빠졌다」도 「들어갔다」도 아직 말할 수 없다. 2026-11-24 초안 본문에 아직 없다는 것만이 확인한 사실이다.

#### 런타임 — Node.js

**27부터는 릴리스 주기가 다르다 — 이것은 2026-09-20 판이 놓친 결정이다.**\
결정은 2026-09-20 보다 앞서 공지됐다. 공지 「Evolving the Node.js Release Schedule」의 첫 문장은 "Starting with 27.x, Node.js will move from two major releases per year to one."이다.\
페이지에는 "Last Updated Mar 10, 2026"이 보이고, nodejs.org 저장소의 원본 파일 머리말 날짜도 `2026-03-10`이다. (출처: [Evolving the Node.js Release Schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule), 2026-03-10, 1차)\
2026-09-20 뒤에 실제로 일어난 것은 그 결정이 일정 문서에 들어가고(2026-10-21), 첫 알파가 나온 것(2026-10-29)이다.

nodejs/Release의 일정 문서는 이제 이렇게 적는다 — "Starting with Node.js 27, a new release line is branched from `main` once a year, in October", "every release line is promoted to LTS", "Release lines up to and including Node.js 26 follow the previous schedule".\
같은 문서에 "Every release line receives 30 months of Long Term Support"가 있고, 27부터의 계열은 'Maintenance' 단계를 거치지 않고 30개월 내내 'Active LTS'에 머문다고 적는다. (출처: [nodejs/Release — README](https://github.com/nodejs/Release/blob/main/README.md), 2026-12-10 열람, 1차)\
그 문서에 Alpha 단계와 27 일정을 적은 커밋은 2026-10-21의 "doc: document the Alpha phase and v27 schedule (#1188)"이다. 문서는 자세한 내용을 위 공지로 넘긴다. (출처: [nodejs/Release 커밋 기록](https://github.com/nodejs/Release/commits/main/README.md), 1차)\
그래서 27.x는 「Current」가 아니라 **「Alpha」** 단계로 시작했다 — 일정표의 27.x 행은 Alpha Start 2026-10-28, Current Start 2027-04-22, LTS Start 2027-10-20, End-of-life 2030-04-30이다.

| 계열 | 2026-12-10 의 상태 | 바뀐 날 |
|------|--------------------|---------|
| 27.x | Alpha | 2026-10-28 (일정표) / 첫 알파 릴리스 2026-10-29 |
| 26.x (Lithium) | Active LTS | 2026-10-28 |
| 24.x (Krypton) | Maintenance LTS | 2026-10-20 |
| 22.x (Jod) | Maintenance LTS | (2025-10-21, 그대로) |

(출처: [nodejs/Release — README](https://github.com/nodejs/Release/blob/main/README.md), 1차)

- **26이 LTS가 됐다.** 26.13.0 릴리스 노트의 첫 문장은 "This release marks the transition of Node.js 26.x into Long Term Support (LTS) with the codename 'Lithium'"이고, 머리줄은 "2026-10-28, Version 26.13.0 'Lithium' (LTS)"다. (출처: [Node.js 26.13.0](https://nodejs.org/en/blog/release/v26.13.0), 1차)
- **27의 첫 알파는 2026-10-29**다 — 릴리스 노트 머리줄은 "2026-10-29, Version 27.0.0-alpha.0.0.0 (Alpha)".\
  **일정표의 Alpha Start(2026-10-28)와 하루 다르다** — 두 값 모두 nodejs 쪽 1차 문서의 것이다.\
  V8은 "updated to version 15.6.75.13, up from 14.6 in Node.js 26"이고, 기본으로 켜진 새 언어 기능으로 `Math.sumPrecise()`·`Iterator.prototype.join()`·`Iterator.prototype.includes()`·`Iterator.zip()`·`Iterator.zipKeyed()` 등이 적혀 있다. (출처: [Node.js 27.0.0-alpha.0.0.0](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.0.0), 1차)
- 그 알파 노트에는 SEMVER-MAJOR 변경으로 "build: require OpenSSL 3 or later"와 OpenSSL 4.1.0 소스로의 갱신이 있고, `--max-old-space-size`를 주지 않을 때의 기본 힙 한도가 바뀐다는 항목도 있다. (출처: 같은 노트, 1차)

> 여기서도 2절의 「런타임이 언어 표준보다 먼저 켠다」가 되풀이된다.\
> Node 27 알파가 기본으로 켠 `Iterator.zip`·`join`·`includes`는 Stage 4이지만 **ES2026(17판)에는 없고**, 발행 예정은 2027이다.

**보안 릴리스가 세 번 있었다** — 2026-10-21, 11-11, 12-09. 세 번 모두 22.x·24.x·26.x를 함께 고쳤고, 세 공지 모두 가장 높은 심각도를 HIGH로 적는다.

| 공지일 | 고친 판 | 공지 표의 CVE 수 | 눈에 띄는 것 |
|--------|---------|-----------------|--------------|
| 2026-10-21 | 26.12.1 · 24.22.1 · 22.23.4 | 10 | 의존성 갱신에 "ca-cert (eMudhra Intermediate CA Compromise)"가 있다(아래) |
| 2026-11-11 | 26.13.1 · 24.22.3 · 22.23.5 | 16 | HTTP/2·TLS 항목이 대부분 |
| 2026-12-09 | 26.15.0 · 24.24.0 · 22.24.0 | 17 | 앞선 수정이 불완전했다는 항목("Incomplete fix for CVE-2026-106072" 등)이 섞여 있다 |

(출처: [October 2026](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases)·[November 2026](https://nodejs.org/en/blog/vulnerability/november-2026-security-releases)·[December 2026](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) Security Releases, 1차. CVE 수는 각 공지의 표를 직접 센 값이다.)

12월 보안 릴리스는 패치 번호가 아니라 **마이너 번호**를 올렸다(26.15.0·24.24.0·22.24.0) — 공지의 「Downloads」 목록에 그 번호로 적혀 있다. (출처: [December 2026 Security Releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases), 1차)

#### 런타임 — Deno 팀이 Cloudflare로 간다

**2026년 10월 9일, Ryan Dahl이 Deno 팀 전체가 Cloudflare에 합류한다고 알렸다.**\
글의 문장은 "Today we're announcing that the entire Deno team is joining Cloudflare to take that work further."다.\
같은 글이 런타임·서비스의 앞날을 이렇게 적는다.

- 런타임 — "We will support the Deno runtime for another year with monthly releases containing bug fixes and security updates." 그리고 "After that year we will end our development of the Deno runtime."
- 오픈소스 — "Deno will remain open source, and we welcome others who want to continue its development."
- Deno Deploy — "Deno Deploy will continue operating for six months before shutting down." 유료 고객에게는 Cloudflare Workers로의 이전을 돕는다고 적는다.
- JSR — "JSR will continue operating, with its infrastructure moving to Cloudflare."

(출처: [Deno is joining Cloudflare](https://deno.com/blog/cloudflare), 2026-10-09, 1차)

2절은 Deno가 2.0에서 「Node 호환」으로 노선을 틀었다고 적었다.\
그 노선의 끝은 기능의 끝이 아니라 **개발 주체의 퇴장**으로 왔다 — 글은 런타임 개발을 1년 뒤 끝낸다고 적고, 그 뒤를 이을 사람은 열어 둔다.\
글에는 런타임의 라이선스나 거버넌스를 따로 적은 문장이 없다.

그 사이의 릴리스는 2.9의 패치뿐이다 — 2.9.8(2026-10-21), 2.9.9.\
2.9.9는 **두 1차 표기가 어긋난다** — GitHub 릴리스 본문의 머리줄은 "2.9.9 / 2026.12.07"이고, 그 릴리스의 게시 시각은 2026-12-09다. (출처: [denoland/deno 릴리스](https://github.com/denoland/deno/releases), 1차)

#### 런타임 — Bun 1.4.x

Bun 1.4(2026-08-20) 뒤로는 1.4.1(09-04)·1.4.2(09-05)가 나왔고, 2026-09-20 뒤로는 **1.4.3(10-10)·1.4.4(10-22)·1.4.5(11-19)** 세 번이다. (출처: [Bun 블로그 목록](https://bun.com/blog), 1차)

- **1.4.3 — `bun check`.** 공지는 "`bun check` is an incredibly fast TypeScript type checker that passes 100% of TypeScript 7.0.2's conformance test suite."라고 적고, 이어서 "It's a port of typescript-go."라고 적는다.\
  즉 3절의 TypeScript 7(Go 판)을 Bun 쪽으로 옮긴 타입 검사기다. (출처: [Bun v1.4.3](https://bun.com/blog/bun-v1.4.3), 1차)
- **1.4.4 — `bun fmt`.** 공지의 첫 항목은 "`bun fmt`: a formatter built into Bun"이다.\
  같은 공지에 "root certificates are updated to NSS 3.131.1"과 "This release includes security fixes for TLS, WebSocket, the database clients and the package manager."가 있다. (출처: [Bun v1.4.4](https://bun.com/blog/bun-v1.4.4), 1차)
- **1.4.5 — 보안 릴리스.** 공지는 "This is a security release."라고 적고, 고친 영역을 "HTTP/3, TLS and DNS"로 든다. (출처: [Bun v1.4.5](https://bun.com/blog/bun-v1.4.5), 1차)

#### 2026-10 의 인증서 사고 — Node와 Deno에 닿았다

2026년 10월, 인증 기관 eMudhra의 중간 인증서가 위험해진 일(Node 공지의 표현은 "eMudhra Intermediate CA Compromise")이 이 갈래의 런타임에도 닿았다.\
**이 갈래에서 1차 출처로 확인한 것은 Node와 Deno 둘이다.**

- **Node.js** — 2026-10-21 보안 릴리스의 의존성 갱신 목록에 "ca-cert (eMudhra Intermediate CA Compromise) on 26.x, 24.x, 22.x"가 있다.\
  공지는 그 항목을 더 설명하지 않는다. (출처: [October 2026 Security Releases](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases), 1차)\
  같은 날의 26.12.1 릴리스 노트에는 "crypto: update root certificates to NSS 3.131.1" 커밋이 있고, 같은 노트의 Notable Changes에는 "tls: reject chains containing blocked public keys"도 있다 — 두 줄 모두 eMudhra라는 글자가 없어서 이 문서는 사고와 잇지 않는다. (출처: [Node.js 26.12.1](https://nodejs.org/en/blog/release/v26.12.1), 1차)
- **Deno** — 2.9.8(2026-10-21)의 변경 목록에 "fix(tls): distrust compromised eMudhra certificate authorities (#37046)"가 있다. (출처: [denoland/deno v2.9.8](https://github.com/denoland/deno/releases/tag/v2.9.8), 1차)
- **Bun** — 1.4.3·1.4.4·1.4.5 공지에서 eMudhra·emSign이라는 글자를 찾지 못했다.\
  1.4.4가 루트 인증서를 NSS 3.131.1로 올린 것은 위에 적었지만, 공지가 그것을 이 사고와 잇지 않으므로 이 문서도 잇지 않는다.

> **"Node도 Deno도 고쳤다"를 같은 일로 읽으면 안 된다.**\
> Node 공지는 「ca-cert 의존성 갱신」으로, Deno는 「해당 인증 기관을 신뢰하지 않게(distrust)」로 적는다 — 각자 무엇을 어떻게 바꿨는지는 그 표현 이상으로 이 문서가 확인하지 않았다.

#### 빌드·도구 — TypeScript 7.1이 RC까지 왔다

3절이 「7.1에 예정」이라 적은 프로그래매틱 API가 7.1에 실렸다.

| 판 | 날짜 |
|----|------|
| TypeScript 7.1 Beta | 2026-10-20 |
| TypeScript 7.1 RC | 2026-12-04 |
| TypeScript 7.1 정식 | 2026-12-10 현재 **아직 없다** |

(출처: [TypeScript 블로그 목록](https://devblogs.microsoft.com/typescript/)·[microsoft/TypeScript 릴리스](https://github.com/microsoft/TypeScript/releases), 1차)

- RC 공지의 문장은 "TypeScript 7.1 ships a new API that allows building powerful tools and utilities using our syntactic and semantic analyses."다.\
  API는 하나로 묶이지 않고 `typescript/sync`·`typescript/async`·`typescript/fs`·`typescript/ast` 같은 진입점으로 나뉜다. (출처: [Announcing TypeScript 7.1 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/), 1차)
- 베타 공지가 적는 한계가 하나 있다 — "If you need to provide some level of file watching, that currently needs to be done separately." (출처: [Announcing TypeScript 7.1 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/), 1차)
- 3절이 「6.0에 머물러야 한다」고 적은 Volar에 대해 RC 공지는 "In fact, with TypeScript 7.1, Volar's core model is now a first-class citizen."이라고 적는다 — 그 장치가 「content mappers」라는 새 플러그인 지점이다. (출처: RC 공지, 1차)
- RC 공지는 7.1이 "feature-complete"라 적고 정식을 약 2주 뒤로 내다보지만, 날짜를 박지는 않는다. (출처: RC 공지, 1차)

> 그러니 「TypeScript 7에 이제 API가 있다」는 2026-12-10 현재 **RC 기준의 문장**이다.\
> RC 공지도 그 API가 stable이라고 적지 않는다 — 파트너 팀과 함께 다듬는 중이라고 적는다.

#### 빌드·도구 — Vite 8.4, 그리고 Vite의 보안 권고

- **Vite 8.4**가 2026-11-26에 나왔다. 그 앞의 8.2(2026-07-30)·8.3(2026-09-10)은 블로그 글 없이 GitHub 릴리스로만 나왔다. (출처: [Vite 블로그 목록](https://vite.dev/blog)·[vitejs/vite 릴리스](https://github.com/vitejs/vite/releases), 1차)\
  8.4 공지가 드는 항목에는 "Allow-list Based File Serve Check"와 "Highly Experimental Bundled Dev Mode for SSR" 등이 있다. (출처: [Announcing Vite 8.4](https://vite.dev/blog/announcing-vite8-4), 1차)
- **2026-11-10 에 critical 권고(CVE-2026-140097)가 공개됐다** — 제목은 "Remote code execution using `__vite-browser-external` virtual module", CVSS 4.0 9.1.\
  영향 범위는 vite 4.0.0부터 8.3.6까지(계열별), 수정판은 8.3.7·8.2.5·8.1.7·7.3.8·6.4.6이다. 같은 권고가 `vite-plus` 1.5.0 이하에도 닿고, 그쪽 수정판은 1.5.1이다.\
  **조건이 붙는다** — 개발 서버를 `--host`·`server.host`로 네트워크에 드러낸 경우에만 해당한다. (출처: [GHSA-p4f5-76q4-ffq7](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7), 1차)
- 2026-09-20 뒤 vitejs/vite의 보안 권고는 이 critical 한 건을 포함해 여섯 건이다. (출처: [vitejs/vite 보안 권고](https://github.com/vitejs/vite/security/advisories), 1차)
  - 2026-10-06 — 여러 계열(8.3.3·8.2.4·8.1.6·7.3.7·6.4.4)을 한꺼번에 고친 세 건(low 1·medium 2).
  - 2026-10-21 — medium 한 건(CVE-2026-118662, "`server.fs.deny` bypassed with queries for v6"). v6 계열만 해당하고 수정판은 6.4.5다.
  - 2026-11-26 — medium 한 건(CVE-2026-140098). 제목이 "[beta only]"로 시작하고, 영향 판은 8.4.0-beta.1, 수정판은 8.4.0-beta.2다.

#### 빌드·도구 — Next.js 16.4·16.5, 그리고 보안 릴리스

- **Next.js 16.4**(2026-10-06) — 공지는 Cache Components를 두고 "it will become the default in Next.js 17"이라 적고, 이 릴리스부터 `create-next-app`으로 새로 만드는 앱에 Cache Components가 기본으로 켜진다고 적는다. React 19.3을 싣는다. (출처: [Next.js 16.4](https://nextjs.org/blog/next-16-4), 1차)
- **Next.js 16.5**(2026-12-02) — 실험 기능으로 Go Route Handler(`route.go`)를 들였다. 공지의 문장은 "Next.js 16.5 introduces experimental native Route Handler support, starting with Go."다. (출처: [Next.js 16.5](https://nextjs.org/blog/next-16-5), 1차)\
  같은 공지의 빌드 속도 수치(콜드 컴파일 약 4.2배 등)는 **Vercel 대시보드를 30코어·60GB 빌드 머신에서 컴파일한** 값이다 — "we benchmarked compilation of Vercel's dashboard on a 30-core, 60 GB build machine".
- **보안 릴리스가 정기·비정기로 이어졌다.** Next.js의 보안 글 목록에 정기 보안 릴리스(2026-09-30·11-03, 그리고 2026-12-01 글이 예고한 12-15)와 비정기(out-of-band) 업데이트 두 번(2026-09-22·10-14)이 있다. (출처: [Next.js 보안 글 목록](https://nextjs.org/blog/security), 1차)\
  10-14 업데이트는 critical 두 건을 고쳤고, 그중 하나가 아래 React 권고를 상류로 둔 「`use cache` 함수가 typed array를 돌려줄 때의 무인증 원격 코드 실행」이다. (출처: [Next.js Security Update for Upstream Vulnerabilities](https://nextjs.org/blog/nextjs-security-update-october-14-2026), 1차)\
  9-22 업데이트는 `next/og`의 Node.js `ImageResponse`가 쓰는 Satori 쪽 문제로, 영향 범위는 ">=16.2.0 <16.3.6"이다. (출처: [Next.js Security Update for a Critical Upstream Issue](https://nextjs.org/blog/nextjs-security-update-september-22-2026), 1차)

#### 프레임워크 — React: RSC 원격 코드 실행이 한 번 더

4절의 RSC 보안 표는 2026-01-26 에서 끝났다.\
**2026-09-20 판이 놓친 세 줄**이 먼저 있다 — 모두 서비스 거부, CVSS v3 7.5다.

| 공지일 | CVE | 무엇 | 심각도 | 수정판 |
|--------|-----|------|--------|--------|
| 2026-04-08 | CVE-2026-23869 | 서비스 거부(RSC) | High, CVSS v3 7.5 | 19.0.5 · 19.1.6 · 19.2.5 |
| 2026-05-06 | CVE-2026-23870 | 서비스 거부(RSC) | High, CVSS v3 7.5 | 19.0.6 · 19.1.7 · 19.2.6 |
| 2026-07-21 | CVE-2026-44907 | 서비스 거부(Server Functions) | High, CVSS v3 7.5 | 19.0.8 · 19.1.9 · 19.2.8 |

(출처: [react/react 보안 권고](https://github.com/react/react/security/advisories) — [GHSA-479c-33wc-g2pg](https://github.com/react/react/security/advisories/GHSA-479c-33wc-g2pg)·[GHSA-rv78-f8rc-xrxh](https://github.com/react/react/security/advisories/GHSA-rv78-f8rc-xrxh)·[GHSA-wx67-qw84-cm4g](https://github.com/react/react/security/advisories/GHSA-wx67-qw84-cm4g), 1차)

그리고 2026-09-20 뒤에 **두 줄이 더 붙는다.**\
이 두 건의 점수는 **CVSS 4.0**으로 매겨져 있다 — 위·4절 표의 v3 점수(10.0·7.5 등)와 같은 척도가 아니다.

| 공지일 | CVE | 무엇 | 심각도 | 수정판 |
|--------|-----|------|--------|--------|
| 2026-10-14 | CVE-2026-126187 | 무인증 원격 코드 실행 | Critical, CVSS 4.0 9.5 | 19.0.9 · 19.1.10 · 19.2.9 · 19.3.1 |
| 2026-10-14 | CVE-2026-130165 | 서비스 거부(Server Functions) | High, CVSS 4.0 8.2 | 19.0.9 · 19.1.10 · 19.2.9 · 19.3.1 |

- CVE-2026-126187의 영향 범위는 `react-server-dom-webpack`·`-parcel`·`-turbopack`의 "19.0.0 through 19.0.8, 19.1.0 through 19.1.9, 19.2.0 through 19.2.8 and 19.3.0"이다.\
  권고는 범위를 좁히는 문장을 함께 적는다 — "This only affects extremely rare cases where responses transport multiple typed arrays and an attacker-controlled value." (출처: [GHSA-xqc2-xf4c-x3h3](https://github.com/react/react/security/advisories/GHSA-xqc2-xf4c-x3h3), 1차)
- 서비스 거부 쪽은 같은 날 같은 수정판으로 나왔다. (출처: [GHSA-h3gv-c5rc-p453](https://github.com/react/react/security/advisories/GHSA-h3gv-c5rc-p453), 1차)
- 수정판 네 개의 GitHub 릴리스가 모두 2026-10-14다. 2025-12의 사건과 달리 **react.dev 블로그에는 이 건의 글이 없다** — 2026-12-10 에 연 블로그 목록의 마지막 글은 "React 19.3"(2026-09-09)이다. (출처: [react/react 릴리스](https://github.com/react/react/releases)·[React 블로그 목록](https://react.dev/blog), 1차)

React 20은 2026-12-10 에도 없다. (출처: 같은 블로그 목록·릴리스 목록, 1차)

#### 프레임워크 — Angular 22.x

- 이 기간의 Angular는 v22의 마이너만 냈다 — **v22.2.0(2026-09-23)**, **v22.3.0(2026-11-18)**. (출처: [angular/angular 릴리스](https://github.com/angular/angular/releases), 1차)
- **2026-09-20 판이 놓친 변경 — Angular의 메이저 주기가 6개월에서 12개월로 바뀌었다.**\
  공식 릴리스 페이지는 다음 메이저 v23.0을 "\~ June 2027"로 두고, 주기를 "A major release every 12 months"로 적는다. (출처: [Angular — Releases](https://angular.dev/reference/releases), 2026-12-10 열람, 1차)\
  그 문서를 바꾼 커밋은 "docs: add v23 release and change to yearly release cycle"이다(작성 2026-07-16, 반영 2026-07-24) — 9-20 보다 앞이다.\
  같은 커밋이 "A major release every 6 months"를 "every 12 months"로, 지원 기간 "supported for 18 months"를 "supported for 24 months"로, Active 기간 6개월을 12개월로 바꿨다. (출처: [angular/angular 커밋 25dbe79507](https://github.com/angular/angular/commit/25dbe79507), 1차)
- angular/angular의 보안 권고 목록에는 2026-09-20 뒤 공개된 항목이 7건 있고, 그중 high가 4건이다 — high 넷 가운데 셋이 서버 사이드 렌더링(SSR)의 서비스 거부다. (출처: [angular/angular 보안 권고](https://github.com/angular/angular/security/advisories), 1차)

#### 프레임워크 — Solid 2.0 정식

원문 06편이 시그널(7-1절)을 이야기하며 1.0(2021)으로 다룬 Solid가 **2026-11-17에 2.0 정식**을 냈다.\
GitHub 릴리스 `solid-js@2.0.0`의 제목은 "v2.0.0 - The Long Hold"이고, 본문은 "Solid 2.0 takes the next step, and today it reaches stable."이라 적는다. (출처: [solidjs/solid 릴리스 solid-js@2.0.0](https://github.com/solidjs/solid/releases/tag/solid-js@2.0.0), 2026-11-17, 1차)

#### "JavaScript" 상표 다툼 — 합의 협상으로 중지됐다

2절이 「결론을 확인하지 못했다」고 둔 사건이다.\
USPTO 상표심판원의 사건 기록(취소 사건 92086835)을 직접 열면 그 뒤가 이렇다.

| 기록 번호 | 날짜 | 기록 문구 |
|-----------|------|-----------|
| 16 | 2025-08-06 | ANSWER |
| 17 | 2025-10-22 | STIPULATED PROTECTIVE ORDER |
| 19\~26 | 2025-12-18 \~ 2026-07-28 | 기한 연장 신청과 허가가 네 번 |
| 27 · 28 | 2026-08-28 | D MOT TO SUSP W/ CONSENT PEND SETTL NEGOTIATIONS · SUSPENDED |
| 29 · 30 | 2026-11-23 | D MOT TO SUSP W/ CONSENT PEND SETTL NEGOTIATIONS · SUSPENDED |

(출처: [TTABVUE — Cancellation 92086835](https://ttabvue.uspto.gov/ttabvue/v?pno=92086835&pty=CAN), 2026-12-10 열람, 1차)

- 2025-06-27 글이 예고한 「8월 7일 답변」은 기록상 **2025-08-06의 ANSWER**로 남아 있다.
- **2026-09-20 판이 놓친 Deno 글이 하나 있다.** 2025-09-18 Ryan Dahl의 "Help Us Raise $200k to Free JavaScript from Oracle"이다.\
  글은 "On August 6th, 2025, Oracle for the first time addressed the validity of the trademark."라고 적어 위 ANSWER와 날짜가 맞고, "Ten months in, we're finally reaching the crucial discovery phase."라고 적는다. (출처: [Help Us Raise $200k to Free JavaScript from Oracle](https://deno.com/blog/javascript-tm-gofundme), 2025-09-18, 1차)\
  즉 **Deno 측은 디스커버리 단계에 들어선다고 적었다.** 디스커버리가 실제로 어디까지 갔는지는 위 사건 기록의 문구로는 알 수 없다.
- 사건은 **2026-08-28 부터 합의 협상(settlement negotiations)을 이유로 중지**됐고, 2026-11-23 에 같은 이유로 다시 중지됐다.\
  2026-08-28은 2026-09-20 판의 기준일보다 앞이다 — 그 판은 Deno 블로그만 보고 이 기록을 보지 않았다.
- 기록의 문구는 「합의 협상 중」이지 「합의했다」가 아니다. **결론은 2026-12-10 에도 없다.**\
  Deno 블로그의 이 사건 글은 2025-09-18의 모금 글이 마지막이고, 10-09의 Cloudflare 글은 이 사건을 다루지 않는다. (출처: [Deno 블로그 목록](https://deno.com/blog)·[Deno is joining Cloudflare](https://deno.com/blog/cloudflare), 1차)
### 6. 2026-12-10 뒤 — 2026-12-22 까지

여기부터가 2026-12-22 판에서 이은 부분이다.\
열이틀 사이의 큰 일은 둘이다 — **TypeScript 7.1 이 정식이 됐고**, **Temporal 이 Baseline 브라우저 넷에 모두 들어갔다**.\
나머지는 런타임의 새 판과 정기·비정기 보안 릴리스다.

#### 빌드·도구 — TypeScript 7.1 정식 (2026-12-17)

5절이 「RC까지」라고 적은 7.1 이 정식이 됐다.\
공지 「Announcing TypeScript 7.1」의 게시 시각은 2026-12-17이고, GitHub 릴리스는 같은 날의 `v7.1.2`("TypeScript 7.1.2")다 — RC 가 "TypeScript 7.1.1 RC" 였으므로 정식의 첫 번호는 7.1.2 다. (출처: [Announcing TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/)·[microsoft/TypeScript 릴리스](https://github.com/microsoft/TypeScript/releases), 1차)

- 공지는 끝에서 "TypeScript 7.1 is now officially stable and ready for use in all your projects" 라고 적는다.
- 프로그래매틱 API 는 RC 와 같은 문장("TypeScript 7.1 ships a new API that allows building powerful tools and utilities using our syntactic and semantic analyses.")과 같은 진입점(`typescript/sync`·`typescript/async`·`typescript/fs`·`typescript/ast` 등)으로 실렸다. 베타가 적은 한계도 정식 공지에 그대로 있다 — "If you need to provide some level of file watching, that currently needs to be done separately."
- 베타 뒤에 더해진 것으로 공지는 실험 기능인 WebAssembly 패키지를 든다(RC 공지에도 이미 있던 항목이다) — "TypeScript 7.1 introduces experimental wasip1/wasm support", 패키지 이름은 `@typescript/typescript-wasip1-wasm` 이다.
- 공지는 7.1 이 `es2026` 을 "a stable --target and --lib option" 으로 받는다고 적는다.
- 다음 판에 대해서는 "TypeScript 7.2 will have a strong emphasis on unlocking improvements in build speed and memory efficiency." 라고만 적고 날짜는 없다.

> 공지가 "officially stable" 이라 부르는 것은 **7.1 이라는 릴리스**다.\
> 공지 본문에서 `stable` 은 이 문장과 `--target es2026` 의 문장 두 곳에만 나온다 — API 를 따로 안정판이라 부르는 문장은 찾지 못했다.

#### 런타임 — Node.js 26.15.1: JSON.parse 의 critical 취약점 (2026-12-17)

12-09 보안 릴리스(5절) 여드레 뒤, 26.x 에만 critical 하나가 더 나왔다.\
공지는 "Node.js 26.15.1 fixes a critical memory corruption vulnerability in JSON.parse() that affects every earlier release of the 26.x line." 이라 적고, CVE 는 CVE-2026-143945 다.\
**24·22 는 해당하지 않는다** — "Node.js 24 and 22 are not affected." 공지는 그 까닭을 두 계열이 그 코드가 없는 옛 V8 을 싣고 있어서라고 적는다.

이 공지는 릴리스보다 **뒤에** 나왔다 — "The fix shipped in Node.js 26.15.1, a regular release, on December 17th. The full security impact was confirmed by the project only after that release was prepared."\
5절의 세 번은 미리 날을 잡은 보안 릴리스였는데, 이번은 공지의 표현으로 "This vulnerability is rated critical, so it did not follow our regular security release schedule." 이다.\
(출처: [Node.js 26.15.1 fixes a critical vulnerability in JSON.parse](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability), 2026-12-17, 1차)

#### 런타임 — Bun 1.5 (2026-12-18)

Bun 1.4.5(5절) 다음 판은 1.5.0 이다 — 공지 「Bun 1.5」의 날짜가 December 18, 2026 이다.

- 공지의 첫 문장이 "Bun 1.5 compiles TypeScript and JavaScript to machine code, ahead of time." 이다 — 새 명령은 `bun compile` 이다.
- 공지는 "Bun also has a built-in type checker, linter and formatter now" 라 적고 세 명령을 `bun check`·`bun lint`·`bun fmt` 로 든다 — 앞의 둘(`bun check`·`bun fmt`)은 5절의 1.4.3·1.4.4 에서 들어온 것이다.
- "Bun 1.5 has breaking changes." — 예로 `Bun.serve()` 와 `bun build` 가 기본으로 production 이 됐다고 든다.
- "Bun 1.5 includes security fixes for TLS, HTTP, WebSocket, archive extraction, the database clients and the package manager."

(출처: [Bun 1.5](https://bun.com/blog/bun-v1.5), 2026-12-18, 1차)

Deno 는 이 열이틀에 릴리스가 없었다 — GitHub 릴리스 목록의 맨 위가 여전히 2.9.9(게시 2026-12-09)이고, 블로그 피드의 마지막 글도 10-09 의 Cloudflare 글이다. (출처: [denoland/deno 릴리스](https://github.com/denoland/deno/releases)·[Deno 블로그 피드](https://deno.com/feed), 1차)

#### 빌드·도구 — Next.js 12월 정기 보안 릴리스 (2026-12-15)

5절이 「12-01 글이 예고한 12-15」라고 적은 정기 보안 릴리스가 그날 나왔다.\
공지는 "Updates are now available in v16.5.2 (Active LTS) and v15.5.31 (Maintenance LTS) to address these issues." 라 적고, 고친 항목은 여덟이다 — High 다섯(서버 액션 리다이렉트로 플랫폼 자격 증명이 새는 것, 안전하지 않은 `distDir`, 스트리밍 Route Handler 의 HEAD 처리와 이미지 최적화 두 건의 서비스 거부), Medium 셋.\
(출처: [December 2026 Security Release](https://nextjs.org/blog/december-2026-security-release), 2026-12-15, 1차 · [vercel/next.js 보안 권고](https://github.com/vercel/next.js/security/advisories), 1차)

같은 공지가 **분류 방식 하나를 바꿨다** — "Starting with this release, we no longer classify Proxy (middleware) bypasses as vulnerabilities."\
까닭은 "Proxy is not an authorization boundary." 이고, 예고 글에서 센 두 건을 그래서 버그로 돌렸다고 적는다.\
⚠️ 그런데 같은 공지의 Medium 셋 가운데 하나가 "Authorization bypass in Next.js middleware (proxy) via duplicate query parameters" 다 — 이 문서는 두 문장을 맞추는 설명을 공지에서 찾지 못했다.

#### 프레임워크·도구 — Angular · Vite 의 권고

- **Angular** — v22.3.4(2026-12-16)가 나왔고, angular/angular 의 보안 권고 목록에 2026-12-10 뒤 공개된 항목이 셋 더해졌다 — high 하나("Angular: SSR XSS via Split Text Nodes and Unterminated Comments in Fallback Raw-Content Elements")와 medium 둘이다. 5절이 적은 high 셋처럼 서버 사이드 렌더링(SSR) 쪽이다 — 다만 이번 high 는 서비스 거부가 아니라 XSS 다. (출처: [angular/angular 릴리스](https://github.com/angular/angular/releases)·[보안 권고](https://github.com/angular/angular/security/advisories), 1차)
- **Vite** — 8.4 계열의 수정판 8.4.3(12-14)·8.4.4(12-15)·8.4.5(12-21)가 나왔다. 2026-12-22 에 `@vitejs/plugin-legacy` 의 medium 권고("DOM clobbering of the injected loader enables XSS or blocks the app from loading") 하나가 공개됐다 — vite 본체가 아니라 같은 저장소의 플러그인이다. (출처: [vitejs/vite 릴리스](https://github.com/vitejs/vite/releases)·[보안 권고](https://github.com/vitejs/vite/security/advisories), 1차)

React 는 이 열이틀에 새 권고도 블로그 글도 없었다. (출처: [react/react 보안 권고](https://github.com/react/react/security/advisories)·[React 블로그 목록](https://react.dev/blog), 1차)

#### 언어 — TC39 회의는 없었고, Temporal 은 Baseline 브라우저 넷에 다 들어갔다

tc39/proposals 에 2026-12-09 뒤 커밋이 없다 — 단계가 바뀐 제안이 없다. (출처: [tc39/proposals 커밋 기록](https://github.com/tc39/proposals/commits/main), 1차)\
TC39 안건 저장소에서 117번째 회의는 2026-11-30 \~ 12-03 이고, 다음 118번째 회의는 2027-02-01 에 시작한다 — 이 열이틀에 회의가 없었다. (출처: [tc39/agendas](https://github.com/tc39/agendas), 1차)

명세 초안은 한 번 더 갱신돼 표지가 "Draft ECMA-262 / December 17, 2026" 이다.\
**Temporal API 는 이 초안에도 없다** — `Temporal` 로 시작하는 글자는 이번에도 `TemporalDecimalSeparator`·`TemporalDecimalFraction` 뿐이다. (출처: [ECMA-262 초안](https://tc39.es/ecma262/), 2026-12-17 판, 1차)

그런데 **브라우저 쪽은 한 걸음 더 갔다.**\
WebKit 블로그의 「WebKit Features for Safari 27.3」(2026-12-14)이 "Safari 27.3 adds support for Temporal, the new built-in API for dates and times." 라 적고, webstatus.dev 의 `temporal` 항목은 Safari 27.3 을 마지막 합류로 세어 **Baseline newly(2026-12-14)** 로 적는다 — 같은 항목에 Chrome 144(2026-01-13)·Firefox 139(2025-05-27)의 구현 날짜가 있다.\
같은 날 newly 가 된 항목에는 `explicit-resource-management`·`iterator-join`·`iterator-includes`·`iterator-zip-zipkeyed` 도 있다.\
(출처: [WebKit Features for Safari 27.3](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/), 2026-12-14, 1차 · [webstatus.dev — temporal](https://api.webstatus.dev/v1/features/temporal)·[`baseline_date:2026-12-11..2026-12-22` 질의](https://api.webstatus.dev/v1/features?q=baseline_date:2026-12-11..2026-12-22), 1차)

> 「아직 안 끝난 것」의 「"런타임에서 쓸 수 있다"와 "현재 판 표준에 실려 있다"가 갈라져 있다」가 더 벌어졌다.\
> Temporal 은 이제 Baseline 이 세는 브라우저 모두에 있지만, 2026-12-17 초안 본문에도 아직 없다 — 어느 판에 실리는지는 2027 년 Ecma 총회의 일이다(5절).

---

## 원문이 「예정」·「진행 중」이라 한 것은 어떻게 됐나

원문이 마침표를 찍지 못하고 넘긴 것들이다. 이 문서의 가장 큰 값이 여기 있다.

| 원문의 서술 | 원문 위치 | 그 뒤 |
|------------|-----------|-------|
| Bun이 Zig에서 Rust로 "재작성을 **진행 중**" | `03-Node-런타임.md` 204행 | **끝났다.** 2026-05-03\~05-14 이식, 2026-08-20 Bun 1.4가 Rust로 쓰인 첫 릴리스 |
| Rolldown은 "Vite의 **미래** 번들 코어" | `05-빌드-생태계.md` 323행 | **도착했다.** 2026-03-12 Vite 8의 기본 번들러 |
| React Compiler로 "**응수하는 중**" | `06-프레임워크-진화.md` 202행 | **1.0이 나왔다.** 2025-10-07 |
| Angular signals가 "옵셔널 zoneless로 **이동 중**" | `06-프레임워크-진화.md` 193행 | **기본값이 됐다.** Angular v21+(v21.0.0 = 2025-11-19, 그 뒤 v22.0.0 = 2026-06-03). CLI 변경 로그는 "새 애플리케이션이 zoneless 기본", 프레임워크 쪽은 기존 앱용 마이그레이션 추가로 적는다 |
| Turbopack이 "Next.js 16(2025)부터 기본 번들러" | `05-빌드-생태계.md` 320행 | **맞다.** 실제 날짜는 2025-10-21, 그 릴리스에서 stable |
| Babel의 변환이 "swc·oxc로 옮겨가고 있다" | `05-빌드-생태계.md` 226행 | Vite 8이 Oxc를 툴체인의 컴파일러 자리에 놓았다. 다만 **TypeScript 컴파일러 자체는 Rust가 아니라 Go로 갔다**(TypeScript 7.0) |

위 표는 원문의 「진행 중」을 2026-09-20 에 본 결과다.\
그 판이 스스로 「예정」·「진행 중」이라 적은 것을 2026-12-10 에 다시 보면 이렇다(근거는 5절).

| 2026-09-20 판의 서술 | 2026-12-10 에 다시 보니 |
|---------------------|------------------------|
| TypeScript 7의 프로그래매틱 API는 "7.1에 **예정**" | **RC까지 왔다.** 7.1 Beta(10-20)·RC(12-04)에 새 API가 실렸다. 정식은 아직이다 |
| 「JavaScript」 상표 취소 청구 — "결론은 **확인하지 못했다**" | **중지됐다.** 2026-08-28·11-23 두 번, 합의 협상을 이유로 suspended. 결론은 아직 없다 |
| Temporal 등 Stage 4 넷은 "발행 **예정** 2027" | **아직 예정이다.** 2026-11-24 ES2027 초안에 `DisposableStack`·`Atomics.pause`·`Iterator.zip`은 들어갔고, Temporal API는 아직 없다 |
| Stage 3 12건 — "표준 편입이 보장된 단계가 아니다" | 다섯이 Stage 4로 올라갔다(Iterator Chunking·Includes·Join, Dynamic Code Brand Checks, Import Text). 하나가 새로 들어와 8건 |
| Next.js 16의 Build Adapters API **alpha**, 파일시스템 캐싱 **beta** | **2026-09-20 전에 이미 stable이었다** — 그 판의 잘못이다. 캐싱(`next dev`)은 16.1, Adapter API는 16.2 |
| Node.js 26 = Current, 24 = Active LTS | **예정대로 넘어갔다.** 26 → Active LTS(10-28, 'Lithium'), 24 → Maintenance LTS(10-20) |

2026-12-10 뒤 — 2026-12-10 판이 「예정」이나 「아직」으로 적은 것을 2026-12-22 에 다시 보면 이렇다(근거는 6절).

| 2026-12-10 판의 서술 | 2026-12-22 에 다시 보니 |
|---------------------|------------------------|
| TypeScript 7.1 — RC(12-04), 정식은 **아직** | **정식이 됐다.** 2026-12-17, 첫 번호 7.1.2 |
| Next.js — 12-15 정기 보안 릴리스 **예고** | **나왔다.** 16.5.2 · 15.5.31, 여덟 항목 |
| Temporal API — 2026-11-24 ES2027 초안에 **아직 없다** | 2026-12-17 초안에도 **없다**. 브라우저 쪽은 Safari 27.3 으로 Baseline newly(2026-12-14) |

---

## 아직 안 끝난 것

「정식이 됐다」로 읽히면 안 되는 것들이다.

- **Stage 4인데 ES2026에 없는 것** — Temporal · Explicit Resource Management(`using`) · Atomics.pause · Joint Iteration · Iterator Chunking · Iterator Includes · Iterator Join · Dynamic Code Brand Checks는 **발행 예정 연도가 2027**이고, Import Text는 그 칸이 비어 있다.\
  ES2026(17판) 본문에는 없다. 2026-11-24 의 ES2027 초안에는 `DisposableStack`·`Atomics.pause`·`Iterator.zip`·`chunks`·`includes`·`join`이 들어갔지만 **Temporal API는 아직 없다.**\
  다만 **런타임에는 이미 있다** — Node.js 26은 Temporal을 기본으로 켜고, Node.js 24는 `using`을 들여왔고, Node.js 27 알파는 `Iterator.zip`·`join`·`includes`를 기본으로 켰다.\
  "런타임에서 쓸 수 있다"와 "현재 판 표준에 실려 있다"가 지금 갈라져 있다.
- **Stage 3 제안 8건** — Legacy RegExp features, Source Phase Imports, Deferring Module Evaluation, Non-extensible Applies to Private, Error Stack Accessor, RegExp Buffer Boundaries, Await Dictionary, Curtailing the power of "Thenables". 구현·피드백 단계이고, 표준 편입이 보장된 단계가 아니다.
- **TypeScript 7.1** — 프로그래매틱 API를 실은 7.1은 2026-12-10 현재 **RC**다. 정식 날짜는 RC 공지에 박혀 있지 않고, RC 공지도 그 API를 stable이라 부르지 않는다.\
  2026-12-10 뒤 — 7.1 은 2026-12-17 에 정식이 됐다(6절). 이 줄은 이제 「안 끝난 것」이 아니다 — 다만 정식 공지도 API 를 따로 안정판이라 부르지는 않는다.
- **"JavaScript" 상표 취소 청구** — 사기 주장은 2025-06-18 각하, 일반명칭화·포기 주장은 남아 있다. 2026-08-28 부터 합의 협상을 이유로 **중지(suspended)** 상태이고, **결론은 없다.**
- **Deno 런타임** — Deno 팀은 Cloudflare로 간다. 「정정(2026-12-10)」 공지(2026-10-09)는 런타임을 "another year" — 1년 더 — 버그 수정·보안 업데이트를 담은 월간 릴리스로 지원한 뒤 그 팀의 개발을 끝낸다고 적는다(1년을 언제부터 세는지는 적지 않는다). 그 뒤를 누가 잇는지는 정해지지 않았다(글은 "we welcome others"라고만 적는다).
- **Node.js 27** — 알파 단계다. 일정표의 Current Start는 2027-04-22이고, 일정표는 "Dates are subject to change"를 함께 적는다.
- **Next.js 17** — 16.4 공지가 「Cache Components가 17에서 기본이 된다」고 적었을 뿐, 2026-12-10 현재 17은 나오지 않았다. 12-15 정기 보안 릴리스가 예고돼 있다.\
  2026-12-10 뒤 — 2026-12-22 에도 17 은 없다. 12-15 보안 릴리스는 16.5.2 · 15.5.31 로 나왔다(6절).
- **ES2026의 판별 설명** — 「정정(2026-12-10)」 17판 서문에는 없고, 2026-11-24 의 ES2027 초안 서문에 실려 있다(초안이라 판이 아니다). 이 문서의 ES2026 목록은 TC39 완료 제안 목록과 본문 확인에 근거한 것이다.

---

## 용어 풀이

본문에서 처음 쓴 말 중, 그 자리에서 풀지 않은 것만 모았다.

> **Stage 4 (Finished)** — TC39 제안 절차의 마지막 단계. "이 제안은 완료됐다"는 뜻이지 "이번 판에 실렸다"는 뜻이 아니다.\
> 예: Temporal은 2026-09 현재 Stage 4이지만 ES2026이 아니라 ES2027 발행 예정이다.

> **연간 스냅샷(yearly snapshot)** — 매년 한 번 그 시점까지 완료된 것을 모아 찍어 내는 판.\
> 예: ES2026(17판)이 2026년의 스냅샷이고, 그 뒤 Stage 4에 닿은 것은 다음 스냅샷으로 간다.

> **LTS (Long-Term Support)** — 오래 고쳐 주기로 약속한 버전 계열.\
> 예: Node.js는 26까지 짝수 계열만 LTS로 들어갔고, 27부터는 모든 계열이 LTS가 된다(5절). 26.x는 2026-10-28부터 Active LTS다.

> **이식(port) vs 재작성(rewrite)** — 이식은 원래 코드의 구조·논리를 유지한 채 다른 언어로 옮기는 것, 재작성은 설계부터 새로 하는 것.\
> 예: TypeScript 7은 스스로를 Go로의 **이식**이라 부르고, 원본과 결과가 일치하도록 구조를 유지했다고 적는다.

> **일반명칭화(genericness)** — 상표가 그 물건의 일반 이름이 되어 버려 상표로서의 힘을 잃는 것.\
> 예: Deno가 "JavaScript"는 브랜드가 아니라 언어 이름이라며 취소를 청구한 근거 중 하나다.

> **Alpha 단계(Node.js)** — Node.js 27부터 생긴, 첫 Current 릴리스 전의 여섯 달.\
> 예: 27.x는 2026-10에 알파로 시작해 일정표상 2027-04-22에 Current가 된다.

> **out-of-band 보안 업데이트** — 정해 둔 정기 보안 릴리스 날짜를 기다리지 않고 따로 내는 보안 업데이트.\
> 예: Next.js의 2026-09-22·10-14 업데이트가 이것이고, 2026-09-30·11-03은 정기 보안 릴리스다.

> **중간 인증서(intermediate CA)** — 루트 인증서 아래에서 실제 서버 인증서에 서명하는 인증서.\
> 예: Node.js의 2026-10 보안 공지는 이 사고를 "eMudhra Intermediate CA Compromise"라 부르고, 같은 날 Deno 2.9.8은 그 인증 기관을 신뢰하지 않게 했다("distrust").

> **중지(suspended)** — 심판 절차가 끝나지 않은 채 멈춰 있는 상태. 기각·인용 같은 결론이 아니다.\
> 예: "JavaScript" 상표 취소 사건은 2026-08-28 부터 합의 협상을 이유로 중지돼 있다.

---

## 출처

이 문서는 **재서술이 아니라 새로 쓴 것**이다.\
앞의 01\~06편은 `~/project/js-history/`의 원문을 정본으로 두고 옮긴 것이지만, 이 편에는 대조할 원문이 없다.\
그래서 원문 대조가 하던 자리를 **출처**가 대신한다 — 아래 모든 사실 주장에는 출처가 붙어 있고, 확인하지 못한 것은 적지 않았다.\
기준일은 **2026-12-22**이다. 이 날 이후의 일은 담기지 않았다.\
처음 판의 기준일은 2026-09-20이었고, 아래 표의 1\~31은 그 판의 출처, 32\~73은 2026-12-10 판에서 더한 출처, 74부터는 2026-12-22 판에서 더한 출처다(74번부터는 모두 2026-12-22 에 열었다).\
32번부터는 모두 2026-12-10 에 열었다(70\~73번만은 2026-12-11 에 열었다 — 2026-12-10 판의 「정정」·「보충」을 받치려고 더한 출처다). 1\~31번의 「2026-09-20 열람」 표기는 그 판에서 연 날이며, 그중 이 판에서 다시 연 것은 표 아래에 따로 적었다.

### 1차 출처 (표준 문서 · 릴리스 노트 · 공식 블로그)

| # | 제목 | URL | 발행일 |
|---|------|-----|--------|
| 1 | ECMA-262, 17th edition — ECMAScript 2026 Language Specification | https://262.ecma-international.org/17.0/index.html | 2026-06 |
| 2 | Ecma International approves new standards (제131차 총회) | https://ecma-international.org/news/ecma-international-approves-new-standards-14/ | 2026-06-30 |
| 3 | tc39/proposals — finished-proposals.md | https://github.com/tc39/proposals/blob/main/finished-proposals.md | 상시 갱신 (2026-09-20 열람) |
| 4 | tc39/proposals — README (Stage 2·3 목록) | https://github.com/tc39/proposals | 상시 갱신 (2026-09-20 열람) |
| 5 | nodejs/Release — 릴리스 일정표 | https://github.com/nodejs/Release/blob/main/README.md | 상시 갱신 (2026-09-20 열람) |
| 6 | Node.js 26.0.0 (Current) 릴리스 노트 | https://nodejs.org/en/blog/release/v26.0.0 | 2026-05-05 |
| 7 | Node.js 24.0.0 (Current) 릴리스 노트 | https://nodejs.org/en/blog/release/v24.0.0 | 2025-05-06 |
| 8 | Announcing Deno 2 | https://deno.com/blog/v2.0 | 2024-10-09 |
| 9 | Deno 2.9 | https://deno.com/blog/v2.9 | 2026-06-25 |
| 10 | JavaScript™ Trademark Update (Deno v. Oracle) | https://deno.com/blog/deno-v-oracle4 | 2025-06-27 |
| 11 | Bun 1.0 | https://bun.com/blog/bun-v1.0 | 2023-09-08 |
| 12 | Bun 블로그 목록 (1.3·1.4·Anthropic 인수) | https://bun.com/blog | 2026-09-20 열람 |
| 13 | Rewriting Bun in Rust (Jarred Sumner) | https://bun.com/blog/bun-in-rust | 2026-07-08 |
| 14 | Bun 1.4 | https://bun.com/blog/bun-v1.4 | 2026-08-20 |
| 15 | Announcing Vite 8 | https://vite.dev/blog/announcing-vite8 | 2026-03-12 |
| 16 | Vite 블로그 목록 | https://vite.dev/blog | 2026-09-20 열람 |
| 17 | Announcing TypeScript 7.0 | https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/ | 2026-07-08 |
| 18 | TypeScript 블로그 목록 (6.0·7.0 RC 날짜) | https://devblogs.microsoft.com/typescript/ | 2026-09-20 열람 |
| 19 | Next.js 블로그 목록 (15·16·16.2·16.3) | https://nextjs.org/blog | 2026-09-20 열람 |
| 20 | React v19 | https://react.dev/blog/2024/12/05/react-19 | 2024-12-05 |
| 21 | React Compiler v1.0 | https://react.dev/blog/2025/10/07/react-compiler-1 | 2025-10-07 |
| 22 | The React Foundation | https://react.dev/blog/2026/02/24/the-react-foundation | 2026-02-24 |
| 23 | React 블로그 목록 (19.2·19.3·RSC 보안 공지) | https://react.dev/blog | 2026-09-20 열람 |
| 24 | Denial of Service and Source Code Exposure in React Server Components | https://react.dev/blog/2025/12/11/denial-of-service-and-source-code-exposure-in-react-server-components | 2025-12-11 |
| 25 | Zoneless — Angular 공식 가이드 | https://angular.dev/guide/zoneless | 2026-09-20 열람 |
| 26 | ECMA-262 — Ecma International 표준 페이지(판별 발행 시점) | https://ecma-international.org/publications-and-standards/standards/ecma-262/ | 2026-09-20 열람 |
| 27 | Critical Security Vulnerability in React Server Components (CVE-2025-55182) | https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components | 2025-12-03 |
| 28 | Deno v. Oracle: Canceling the JavaScript Trademark (청구일 2024-11-22) | https://deno.com/blog/deno-v-oracle | 2024-11-25 |
| 29 | Angular — Releases (v21.0.0·v22.0.0 날짜) | https://angular.dev/reference/releases | 2026-09-20 열람 |
| 30 | angular/angular — CHANGELOG.md (21.0.0, 2025-11-19) | https://github.com/angular/angular/blob/main/CHANGELOG.md | 2026-09-20 열람 |
| 31 | angular/angular-cli — CHANGELOG.md (21.0.0, 2025-11-19) | https://github.com/angular/angular-cli/blob/main/CHANGELOG.md | 2026-09-20 열람 |
| 32 | tc39/proposals — 커밋 기록 (단계 변경과 회의 날짜) | https://github.com/tc39/proposals/commits/main | 2026-12-10 열람 |
| 33 | ECMA-262 초안 (ECMAScript 2027, Draft 2026-11-24) | https://tc39.es/ecma262/ | 2026-11-24 |
| 34 | nodejs/Release — 커밋 기록 (#1188 Alpha 단계·v27 일정) | https://github.com/nodejs/Release/commits/main/README.md | 2026-12-10 열람 |
| 35 | Node.js 26.13.0 'Lithium' (LTS) | https://nodejs.org/en/blog/release/v26.13.0 | 2026-10-28 |
| 36 | Node.js 27.0.0-alpha.0.0.0 (Alpha) | https://nodejs.org/en/blog/release/v27.0.0-alpha.0.0.0 | 2026-10-29 |
| 37 | Node.js 26.12.1 (Current) | https://nodejs.org/en/blog/release/v26.12.1 | 2026-10-21 |
| 38 | Wednesday, October 21, 2026 Security Releases | https://nodejs.org/en/blog/vulnerability/october-2026-security-releases | 2026-10-21 |
| 39 | Wednesday, November 11, 2026 Security Releases | https://nodejs.org/en/blog/vulnerability/november-2026-security-releases | 2026-11-11 |
| 40 | Wednesday, December 9, 2026 Security Releases | https://nodejs.org/en/blog/vulnerability/december-2026-security-releases | 2026-12-09 |
| 41 | Deno is joining Cloudflare (Ryan Dahl) | https://deno.com/blog/cloudflare | 2026-10-09 |
| 42 | Deno 블로그 목록 | https://deno.com/blog | 2026-12-10 열람 |
| 43 | denoland/deno 릴리스 (v2.9.8·v2.9.9) | https://github.com/denoland/deno/releases | 2026-12-10 열람 |
| 44 | Bun v1.4.3 | https://bun.com/blog/bun-v1.4.3 | 2026-10-10 |
| 45 | Bun v1.4.4 | https://bun.com/blog/bun-v1.4.4 | 2026-10-22 |
| 46 | Bun v1.4.5 | https://bun.com/blog/bun-v1.4.5 | 2026-11-19 |
| 47 | Announcing TypeScript 7.1 Beta | https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/ | 2026-10-20 |
| 48 | Announcing TypeScript 7.1 RC | https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/ | 2026-12-04 |
| 49 | microsoft/TypeScript 릴리스 | https://github.com/microsoft/TypeScript/releases | 2026-12-10 열람 |
| 50 | Announcing Vite 8.4 | https://vite.dev/blog/announcing-vite8-4 | 2026-11-26 |
| 51 | vitejs/vite 릴리스 · 보안 권고 | https://github.com/vitejs/vite/releases · https://github.com/vitejs/vite/security/advisories | 2026-12-10 열람 |
| 52 | GHSA-p4f5-76q4-ffq7 (CVE-2026-140097, Vite) | https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7 | 2026-11-10 |
| 53 | Next.js 16.1 | https://nextjs.org/blog/next-16-1 | 2025-12-18 |
| 54 | Next.js Across Platforms: Adapters, OpenNext, and Our Commitments | https://nextjs.org/blog/nextjs-across-platforms | 2026-03-25 |
| 55 | Next.js 16.4 | https://nextjs.org/blog/next-16-4 | 2026-10-06 |
| 56 | Next.js 16.5 | https://nextjs.org/blog/next-16-5 | 2026-12-02 |
| 57 | Next.js Security Update for a Critical Upstream Issue | https://nextjs.org/blog/nextjs-security-update-september-22-2026 | 2026-09-22 |
| 58 | Next.js Security Update for Upstream Vulnerabilities | https://nextjs.org/blog/nextjs-security-update-october-14-2026 | 2026-10-14 |
| 59 | GHSA-xqc2-xf4c-x3h3 (CVE-2026-126187, React) | https://github.com/react/react/security/advisories/GHSA-xqc2-xf4c-x3h3 | 2026-10-14 |
| 60 | GHSA-h3gv-c5rc-p453 (CVE-2026-130165, React) | https://github.com/react/react/security/advisories/GHSA-h3gv-c5rc-p453 | 2026-10-14 |
| 61 | react/react 릴리스 (19.0.9·19.1.10·19.2.9·19.3.1) | https://github.com/react/react/releases | 2026-12-10 열람 |
| 62 | angular/angular 릴리스 · 보안 권고 | https://github.com/angular/angular/releases · https://github.com/angular/angular/security/advisories | 2026-12-10 열람 |
| 63 | TTABVUE — Cancellation 92086835 (Deno v. Oracle 사건 기록) | https://ttabvue.uspto.gov/ttabvue/v?pno=92086835&pty=CAN | 2026-12-10 열람 |
| 64 | Help Us Raise $200k to Free JavaScript from Oracle (Ryan Dahl) | https://deno.com/blog/javascript-tm-gofundme | 2025-09-18 |
| 65 | Evolving the Node.js Release Schedule | https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule | 2026-03-10 |
| 66 | angular/angular 커밋 25dbe79507 (연 1회 메이저 주기) | https://github.com/angular/angular/commit/25dbe79507 | 2026-07-16 작성 · 2026-07-24 반영 |
| 67 | GHSA-479c-33wc-g2pg · GHSA-rv78-f8rc-xrxh · GHSA-wx67-qw84-cm4g (React) | https://github.com/react/react/security/advisories | 2026-04-08 · 2026-05-06 · 2026-07-21 |
| 68 | solidjs/solid 릴리스 solid-js@2.0.0 | https://github.com/solidjs/solid/releases/tag/solid-js@2.0.0 | 2026-11-17 |
| 69 | Next.js 보안 글 목록 | https://nextjs.org/blog/security | 2026-12-10 열람 |
| 70 | GHSA-2m3v-v2m8-q956 · GHSA-7gmr-mq3h-m5h9 (CVE-2025-55184 · CVE-2025-67779, React) | https://github.com/react/react/security/advisories/GHSA-2m3v-v2m8-q956 · https://github.com/react/react/security/advisories/GHSA-7gmr-mq3h-m5h9 | 2025-12-11 · 2025-12-12 (UTC 게시) |
| 71 | Next.js 16.3 | https://nextjs.org/blog/next-16-3 | 2026-08-03 |
| 72 | npm 레지스트리 — vite (판별 게시 시각) | https://registry.npmjs.org/vite | 2026-12-11 열람 |
| 73 | npm 레지스트리 — react-server-dom-webpack (판별 게시 시각) | https://registry.npmjs.org/react-server-dom-webpack | 2026-12-11 열람 |
| 74 | Announcing TypeScript 7.1 | https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/ | 2026-12-17 |
| 75 | microsoft/TypeScript 릴리스 (v7.1.2) | https://github.com/microsoft/TypeScript/releases | 2026-12-17 |
| 76 | Node.js 26.15.1 fixes a critical vulnerability in JSON.parse | https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability | 2026-12-17 |
| 77 | Bun 1.5 | https://bun.com/blog/bun-v1.5 | 2026-12-18 |
| 78 | December 2026 Security Release (Next.js) | https://nextjs.org/blog/december-2026-security-release | 2026-12-15 |
| 79 | vercel/next.js 보안 권고 (2026-12-15 공개 여덟) | https://github.com/vercel/next.js/security/advisories | 2026-12-15 |
| 80 | angular/angular 릴리스 · 보안 권고 (다시 열람) | https://github.com/angular/angular/releases · https://github.com/angular/angular/security/advisories | 2026-12-22 열람 |
| 81 | vitejs/vite 릴리스 · 보안 권고 (다시 열람) | https://github.com/vitejs/vite/releases · https://github.com/vitejs/vite/security/advisories | 2026-12-22 열람 |
| 82 | ECMA-262 초안 (표지 "December 17, 2026") | https://tc39.es/ecma262/ | 2026-12-17 판 |
| 83 | WebKit Features for Safari 27.3 | https://webkit.org/blog/18661/webkit-features-for-safari-27-3/ | 2026-12-14 |
| 84 | webstatus.dev — temporal · `baseline_date:2026-12-11..2026-12-22` 질의 | https://api.webstatus.dev/v1/features/temporal · https://api.webstatus.dev/v1/features?q=baseline_date:2026-12-11..2026-12-22 | 2026-12-22 열람 |
| 85 | Deno 블로그 피드 | https://deno.com/feed | 2026-12-22 열람 |
| 86 | tc39/agendas — 117번째(2026-11) · 118번째(2027-02) 회의 안건 | https://github.com/tc39/agendas | 2026-12-22 열람 |

2026-12-22 판에서 다시 연 앞 번호의 목록 페이지는 tc39/proposals 커밋 기록 · denoland/deno 릴리스 · react/react 보안 권고 · React 블로그 목록 · USPTO 사건 기록(마지막 기록이 여전히 2026-11-23 의 29·30번)이다.

1\~31번 가운데 이 판에서 다시 연 것은 3·4·5·12·16·18·19·23·29번(목록·일정 페이지)이다 — 2026-12-10 에 다시 열어 그 뒤의 항목을 읽었다. 표의 열람일 칸은 처음 판의 것을 그대로 두었다.

### 2차 출처

본문의 사실 주장에 쓴 2차 출처는 **없다**. 검색은 1차로 가는 길잡이로만 썼다.

### 확인하지 못해 뺀 것

- **"JavaScript" 상표 다툼의 2025-06 이후 경과** — 2026-09-20 판은 2025-06-27 글이 예고한 일정(8/7 답변·9/6 디스커버리)까지만 적었다.\
  「정정(2026-12-10)」 그 판은 2025-09-18 의 Deno 글("we're finally reaching the crucial discovery phase")을 놓쳤다. 그래서 「Deno 측 1차 업데이트가 더 없다」는 그 판의 서술은 틀렸다.\
  2026-12-10 판에서 그 글과 USPTO 사건 기록으로 그 뒤를 이었다(5절). 다만 기록은 문구 한 줄씩이라, **합의 협상의 내용과 디스커버리가 실제로 어디까지 갔는지는 확인하지 못했다.**
- **Angular v21 공지 본문** — `blog.angular.dev`(Medium 호스팅)가 403을 반환해 열지 못했다.\
  대신 열리는 1차 표면으로 대체했다 — `angular.dev/reference/releases`(날짜)와 `angular/angular`·`angular/angular-cli`의 CHANGELOG(21.0.0 항목).\
  그래도 공지 본문에만 있을 Signal Forms 같은 v21의 다른 항목은 여전히 적지 않았다.
- **ES2026 서문의 판별 설명** — 17판 서문은 ES2025에서 끝난다. ES2026 항목은 TC39 완료 목록 + 본문 존재 확인으로 대신했다.\
  「보충(2026-12-10)」 그 설명은 2026-11-24 의 ES2027 초안 서문에 실렸다 — 1절.

2026-12-10 판에서 더 확인하지 못한 것은 이렇다.

| 주장하지 않은 것 | 어디를 열었나 | 무엇을 못 찾았나 |
|------------------|--------------|------------------|
| Bun이 eMudhra 사고에 대응했다 | Bun v1.4.3·v1.4.4·v1.4.5 공지 전문 | eMudhra·emSign·distrust라는 글자 |
| eMudhra 사고에서 Node가 무엇을 어떻게 바꿨나 | Node 10월 보안 공지, 26.12.1 릴리스 노트 | 「ca-cert」 한 줄 밖의 설명. 26.12.1 노트에는 "tls: reject chains containing blocked public keys" 줄도 있지만 eMudhra라는 글자가 없어 사고와 잇지 않았다 |
| Deno 인수의 라이선스·거버넌스 | Deno is joining Cloudflare 전문 | 라이선스(MIT 등)·거버넌스 문장 |
| TypeScript 7.1 정식 | TypeScript 블로그 목록·microsoft/TypeScript 릴리스 | 7.1 정식 글·태그(RC가 마지막이다) |
| React 쪽의 2026-10-14 권고 해설 글 | react.dev 블로그 목록 | 2026-09-09 「React 19.3」 뒤의 글 |
| Next.js 2026-09-30·11-03 정기 보안 릴리스의 내용 | Next.js 보안 글 목록(제목·날짜만) | 각 글의 본문은 열지 않았다 — 그래서 본문에서는 날짜만 적었다 |

---

> 이 문서는 여기서 멈춘다. 2026-12-22 이후의 일은 다시 「그 뒤」가 필요하다.
