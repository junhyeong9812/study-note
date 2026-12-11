# history/js/99-그-뒤 — 정답

## 정답

### 1. 연도가 아니라 판이 굳는 시점

- 원문 02편이 적은 대로 Stage 4는 "완료(Finished)"이지 "이미 릴리스됐다"가 아니다 — Stage 4에 닿은 제안은 다음 연간 스냅샷에 실린다.
- Temporal은 Stage 4이지만(완료 제안 목록이 "for stage 4"라 적는 회의는 2026-03) 발행 예정은 ES2027이다. ES2026(17판) 본문에 `Temporal`이라는 글자는 나오지만, 그것은 날짜 문자열 문법의 기호 이름(`TemporalDecimalFraction` 등)이고 Temporal API가 아니다.
- 같은 목록에서 Upsert는 2026-01 회의에서 Stage 4가 됐는데 ES2026(17판)에 실렸다 — "2026년에 Stage 4 = ES2027"로 읽으면 Upsert가 설명되지 않는다.
- 그러니 가르는 것은 "몇 년도에 Stage 4가 됐나"가 아니라, 그해 판의 내용이 굳는 시점보다 앞이냐 뒤냐다.
- 근거: 「1. 언어 — ES2024·ES2025·ES2026 세 버전이 나왔다」

### 2. 동기는 메모리 안전, 233 → 120은 Bun끼리

- 재작성 글이 동기로 적은 것은 메모리 안전이다 — 버그 목록의 상당수가 use-after-free · double-free · 에러 경로에서의 해제 누락이고, 글은 "In safe Rust, these are compiler errors"라고 적는다.
- 속도는 동기가 아니라 이식 결과로 따로 보고된다 — 전반적으로 2~5%, `Bun.serve`는 169.6k → 177.7k req/s(+4.8%)다.
- Fastify 서버의 233MB는 Bun 1.3, 120MB는 Bun 1.4다 — 이 쌍은 Zig판과 Rust판의 Bun 내부 비교다.
- 같은 표에는 Node.js 26 열도 있다(fastify 156MB). 그 표의 조건 줄은 "Peak memory under load (1,000,000 requests with 64 connections; …)" 하나뿐이다 — 100만 요청 · 64연결 부하에서 잰 최대 메모리다.
- 근거: 「2. 런타임 — Node·Deno·Bun」

### 3. Go로, 이식으로, 특정 코드베이스의 전체 빌드로

- TypeScript 컴파일러는 원문 05편이 묶은 "Rust 물결"에 합류하지 않았다 — Go로 갔다.
- TypeScript 7은 재작성(rewrite)이 아니라 이식(port)이다 — 공지는 "the structure and logic of the original codebase"를 유지해 두 컴파일러의 결과가 일치하도록 했다고 적는다.
- 공지가 드는 전체 빌드 속도 향상은 7.7배 ~ 11.9배이고, 그 값은 특정 코드베이스의 전체 빌드를 잰 것이다 — VS Code 125.7초 → 10.6초(11.9배), Sentry 139.8초 → 15.7초(8.9배), Playwright 12.8초 → 1.47초(8.7배).
- 근거: 「3. 빌드·도구 — Rolldown이 실제로 들어왔고, TypeScript는 Go로 갔다」

### 4. 회사별 수치, 그리고 한 릴리스에 담긴 두 축

- Vite 8 공지가 드는 숫자(Linear 46초 → 6초 등)는 베타 · 프리뷰 단계에서 각 회사가 자기 프로젝트를 재 본 값이고, 공지에 측정 환경 · 설정이 적혀 있지 않다 — 그래서 이 편은 그 수치를 "일반적으로 몇 배 빨라진다"로 옮기지 않는다.
- Vite 8(2026-03-12)은 Rolldown을 기본 번들러로 싣고 나왔다 — 공지의 표현은 "Vite 8 ships with Rolldown as its single, unified, Rust-based bundler"다.
- 원문 05편은 1세대 파편화가 "네이티브 언어 + 통합" 두 축으로 흡수되는 중이라 적었는데, Vite 8은 그 두 축을 한 릴리스에 같이 담았다 — 번들러 코어가 Rust로 쓰였고(네이티브), 공지가 감사를 표한 두 전임자(개발 서버의 esbuild, 프로덕션의 Rollup)가 맡던 자리를 하나로 합쳤다(통합).
- 근거: 「3. 빌드·도구 — Rolldown이 실제로 들어왔고, TypeScript는 Go로 갔다」

### 5. 새 앱은 zoneless, 기존 앱은 마이그레이션

- 공식 가이드의 문장은 "Zoneless is the default in Angular v21+ so you do not need to do anything to enable it"이고, v20에서는 `provideZonelessChangeDetection()`으로 직접 켜야 한다고 적는다.
- 그러나 "v21로 올리면 Zone.js가 저절로 빠진다"로 읽으면 안 된다 — 변경 로그의 표현이 갈라져 있다.
- `angular/angular-cli` 21.0.0의 "Applications are zoneless by default"는 새로 만드는 애플리케이션이 zoneless로 생성된다는 쪽이다.
- `angular/angular` 21.0.0의 "Add migration for zoneless by default"는 이미 있는 앱에는 마이그레이션이 따로 준비돼 있다는 쪽이다.
- 근거: 「4. 프레임워크 — React가 Meta를 떠났고, Angular는 zoneless를 기본값으로 했다」

### 6. 불완전했던 패치와 그 뒤의 권고

- 19.2.3은 12월 11일에 두 번 올라온 패치 가운데 둘째 것이다(먼저 19.2.2). 그 둘째 패치도 불완전했다는 것은 2026-01-26 갱신으로 공지에 붙은 문장이다 — "If you updated to 19.0.3, 19.1.4, and 19.2.3, these are incomplete, and you will need to update again". 19.2.3으로 올린 팀은 다시 올려야 했다.
- 2026-01-26 에 공지된 CVE-2026-23864(서비스 거부, 7.5)는 12월 패치로 막히지 않은 서비스 거부가 더 남아 있었다는 것이고, 그 수정판이 19.0.4 · 19.1.5 · 19.2.4다.
- 4절의 RSC 보안 표는 2026-01-26 에서 끝나지만, 4절 표 아래의 둘째 「정정」은 2026-09-20 전에 권고가 셋 더 있었다고 적는다(2026-04-08 · 05-06 · 07-21, 모두 서비스 거부) — 그 셋과 9-20 뒤의 두 건은 5절에 있다.
- 근거: 「4. 프레임워크 — React가 Meta를 떠났고, Angular는 zoneless를 기본값으로 했다」

### 7. 27은 Alpha, 27부터는 모든 계열이 LTS

- 2026-12-10 의 nodejs/Release 일정표에서 27.x는 「Current」가 아니라 「Alpha」 단계로 시작했다 — 27.x 행은 Alpha Start 2026-10-28, Current Start 2027-04-22, LTS Start 2027-10-20, End-of-life 2030-04-30이고, 첫 알파 릴리스는 2026-10-29다.
- 일정 문서는 이제 "Starting with Node.js 27, a new release line is branched from `main` once a year, in October", "every release line is promoted to LTS", "Release lines up to and including Node.js 26 follow the previous schedule"라고 적는다.
- 같은 문서는 "Every release line receives 30 months of Long Term Support"라 적고, 27부터의 계열은 'Maintenance' 단계를 거치지 않고 30개월 내내 'Active LTS'에 머문다고 적는다.
- 주기 변경은 2026-03-10 공지(「Evolving the Node.js Release Schedule」, "Starting with 27.x, Node.js will move from two major releases per year to one.")로 이미 정해진 것이었다 — 2026-09-20 판이 놓친 결정이다.
- 근거: 「5. 2026-09-20 뒤 — 2026-12-10 까지」

### 8. 런타임은 1년, Deploy는 여섯 달, JSR은 계속

- 2026년 10월 9일, Ryan Dahl은 Deno 팀 전체가 Cloudflare에 합류한다고 알렸다.
- 런타임: "We will support the Deno runtime for another year with monthly releases containing bug fixes and security updates." 그리고 "After that year we will end our development of the Deno runtime." — "Deno will remain open source, and we welcome others who want to continue its development."
- Deno Deploy: "Deno Deploy will continue operating for six months before shutting down." 유료 고객에게는 Cloudflare Workers로의 이전을 돕는다고 적는다.
- JSR: "JSR will continue operating, with its infrastructure moving to Cloudflare."
- 근거: 「5. 2026-09-20 뒤 — 2026-12-10 까지」

### 9. 런타임이 표준보다 먼저 켠다

- Temporal과 `Iterator.zip`(Joint Iteration)은 Stage 4이지만 발행 예정이 2027이라 ES2026(17판) 본문에 없다.
- 그런데 Node.js 26(2026-05-05)은 Temporal API를 기본 켜짐으로 들여왔고("The Temporal API is now enabled by default in Node.js 26"), Node.js 27 알파(2026-10-29)는 `Iterator.zip`을 기본으로 켠 새 언어 기능으로 적는다 — 원문 02편이 적은 "Stage 3부터 선제 구현"의 구조가 되풀이된 것이다.
- 2026-11-24 의 ES2027 초안 본문에는 `Iterator.zip`이 들어갔지만 Temporal API는 아직 없다.
- 초안은 판(edition)이 아니다 — ES2027(18판)의 비준은 원문의 규칙대로라면 2027년 6~7월 Ecma 총회이고, 「ES2027에 Temporal이 빠졌다」도 「들어갔다」도 아직 말할 수 없다.
- 근거: 「1. 언어 — ES2024·ES2025·ES2026 세 버전이 나왔다」 · 「2. 런타임 — Node·Deno·Bun」 · 「5. 2026-09-20 뒤 — 2026-12-10 까지」 · 「아직 안 끝난 것」

### 10. 척도가 다른 두 점수와 좁혀 적은 범위

- 5절은 2026-10-14 의 두 건이 CVSS 4.0으로 매겨져 있다고 적고, 그 점수가 4절 표의 v3 점수(10.0 · 7.5 등)와 같은 척도가 아니라고 적는다 — 그러니 10.0과 9.5를 한 눈금에 놓고 "조금 덜 심각하다"고 견줄 수 없다.
- CVE-2026-126187은 Critical, CVSS 4.0 9.5의 무인증 원격 코드 실행이고, 4절 표의 CVE-2025-55182는 CVSS 10.0의 무인증 원격 코드 실행이다.
- 이번 권고는 범위를 좁히는 문장을 함께 적는다 — "This only affects extremely rare cases where responses transport multiple typed arrays and an attacker-controlled value."
- 근거: 「4. 프레임워크 — React가 Meta를 떠났고, Angular는 zoneless를 기본값으로 했다」 · 「5. 2026-09-20 뒤 — 2026-12-10 까지」
