# Rust — 그 뒤 (2026-12 기준)

> 기준일은 **2026-12-22**이다. 처음 판은 **2026-09-20**까지, 두 번째 판은 **2026-12-10**까지를 담았다.\
> 2026-12-10 뒤의 열이틀은 「**2026-12-10 뒤**」라고 표시한 소제목과 문단으로 한 번 더 이었다 — 그 표시가 없는 문장은 2026-12-10 판 그대로다.\
> 이어 쓴 자리는 소제목·표의 열·문단 머리에 「**2026-09-20 뒤**」라고 표시했다. 표시가 없는 문장은 2026-09-20 판 그대로이고, 그 뒤 사실이 바뀐 문장만 고쳤다.\
> 「**정정(2026-12-10)**」은 그날 이미 틀렸거나 낡은 문장을 고친 자리, 「**보충(2026-12-10)**」은 틀리지 않았지만 빠뜨린 사실을 더한 자리다.

---

## 원본이 멈춘 자리

원문에서 **릴리스로 서술된 마지막 사건은 Rust 1.85.0 / Rust 2024 에디션**(2025년 2월 20일)이다.

| 갈래 | 원문이 다룬 마지막 사건 | 원문 위치 |
|------|------------------------|-----------|
| 릴리스·에디션 | **Rust 1.85 + 2024 에디션**(2025-02-20). `unsafe extern`·`if let` 임시값 수명·RPIT `use<>`·`gen` 예약·resolver v3 | `02-에디션.md` 229·235·296·307행 (resolver v3은 296행, 나머지는 307행 표) |
| 빌림 검사기 | **Polonius**가 나이틀리에서 `-Zpolonius` 플래그로 실험 가능, Project Goals 2025 H1/H2로 "진행 중" | `03-소유권-시스템.md` 196행 |
| async | **Rust 1.75**(2023-12-21) AFIT/RPITIT 안정화. `dyn` 호환 불가와 `Send` 경계 전파는 **미완**으로 남김 | `04-비동기-동시성.md` 19·258~262행 |
| 생태계 | 2026년 3월 OpenAI의 Astral 인수, 2025년 11월 Android 보안 블로그, 2025 Stack Overflow 설문 | `05-생태계-도구.md` 170·185·194행 (Android 170·200행과 215행 링크, Stack Overflow 185행, Astral 194행) |

그러니까 원문은 **생태계 쪽 곁가지는 2026년 초까지 닿아 있지만, 언어 본체의 서술은 1.85에서 멈춰 있다.**
이 문서가 메우는 간격은 주로 **Rust 1.86(2025-04-03) \~ 1.98.1(2026-09-03)** 구간이고, 2026-09-20 뒤로 **1.99.0(2026-10-01) \~ 1.100.1(2026-11-27)** 구간을 이었다.

### 먼저 갈라 놓을 두 가지 — 에디션과 릴리스

원문 02편이 이미 적은 구분이지만, 이 문서에서 특히 중요하므로 다시 세운다.

| | 릴리스 | 에디션 |
|---|--------|--------|
| 주기 | 6주 | 약 3년 |
| 정하는 것 | 언제 쓸 수 있게 되는가 | 이 크레이트의 소스를 어느 규칙으로 읽는가 |
| 고르는 곳 | 설치한 툴체인 | `Cargo.toml`의 `edition` |
| 이 문서의 범위 | 1.86 \~ 1.100.1 | 2024 (변동 없음) |

**둘이 만나는 자리가 있다.** 어떤 기능은 *릴리스*에서 안정화되면서 *특정 에디션에서만* 켜진다 — 아래 `let` 체인이 그 예다.

**2026-09-20 현재 최신 에디션은 여전히 Rust 2024였다.** 그 다음 에디션에 대한 공식 발표는 확인하지 못했다.\
2026-09-20 뒤 — **2026-12-10에도 마찬가지다.** 에디션 가이드의 목차에는 여전히 Rust 2024까지만 있고, 그 사이 Rust 블로그·Inside Rust 블로그에도 다음 에디션을 발표한 글은 없었다(어디를 열어 봤는지는 「확인하지 못해 뺀 것」).\
다만 에디션과 릴리스가 만나는 자리가 둘 더 생겼다(아래 6절).\
1.99.0은 Cargo의 워크스페이스 의존성 `default-features` 덮어쓰기를 **2024 에디션 패키지에만** 열었고, 1.100.0은 **이전 에디션들(2015·2018·2021)의 동작 하나를 2024 에디션 쪽으로 맞췄다** — never 타입 폴백이다.

---

## 그 뒤 무슨 일이 있었나

### 1. 릴리스 — 1.86부터 1.98.1까지

6주 주기가 그대로 지켜졌다. 원문이 멈춘 1.85 이후의 정식 릴리스는 이렇다.

| 버전 | 날짜 | 버전 | 날짜 |
|------|------|------|------|
| 1.86.0 | 2025-04-03 | 1.93.0 | 2026-01-22 |
| 1.87.0 | 2025-05-15 | 1.94.0 | 2026-03-05 |
| 1.88.0 | 2025-06-26 | 1.95.0 | 2026-04-16 |
| 1.89.0 | 2025-08-07 | 1.96.0 | 2026-05-28 |
| 1.90.0 | 2025-09-18 | 1.97.0 | 2026-07-09 |
| 1.91.0 | 2025-10-30 | 1.98.0 | 2026-08-20 |
| 1.92.0 | 2025-12-11 | **1.98.1** | **2026-09-03** |

(그 사이 패치 릴리스 1.91.1·1.93.1·1.94.1·1.96.1·1.97.1이 있었다. 출처: [rust-lang/rust — RELEASES.md](https://github.com/rust-lang/rust/blob/master/RELEASES.md), 1차)

**2026-09-20 기준 최신 stable은 1.98.1이었다.** (2026-12-10 기준은 1.100.1 — 6절)\
1.98.1은 기능 릴리스가 아니라 **버그 수정 한 건짜리 패치**다 — RELEASES.md의 항목은 "rustc: fix miscompilation in generating vtables" 한 줄뿐이다.\
무엇이 잘못됐었나 — 공지의 표현으로 "In Rust 1.98.0, in some circumstances, rustc would incorrectly generate a trait object vtable with a null pointer where a function pointer should be"이고, 그 결과는 **정의되지 않은 동작**(UB)이다("This leads to undefined behavior in the emitted code"). (출처: [Rust 1.98.1](https://blog.rust-lang.org/2026/09/03/Rust-1.98.1/), 2026-09-03, 1차)

#### 그중 눈에 띄는 안정화 항목

모두 **stable로 안정화된 것**이다 — 나이틀리 전용 항목은 아래 「아직 안 끝난 것」에 따로 모았다.

| 릴리스 | 안정화된 것 | 한 줄 |
|--------|------------|-------|
| 1.86.0 | **트레이트 객체 업캐스팅** | `dyn Sub`를 `dyn Super`로 올려 쓸 수 있다 |
| 1.86.0 | 안전한 함수에 `#[target_feature]` | |
| 1.87.0 | `asm_goto` | 인라인 어셈블리에서 레이블로 분기 |
| 1.87.0 | 트레이트 안 RPIT의 `use<...>` 한정 | `use<...>` 자체는 1.82.0에서 에디션과 무관하게 안정화됐고, 여기서 **쓸 수 있는 자리가 트레이트 안까지** 넓어졌다 |
| **1.88.0** | **`let` 체인** | `if`·`while` 안에서 `let`을 `&&`로 이어 쓸 수 있다 — **2024 에디션에서만** |
| 1.88.0 | naked 함수(`feature(naked_functions)`) | 컴파일러가 만드는 앞뒤 코드 없이 어셈블리를 직접 씀 |
| 1.88.0 | `cfg` 조건에 불리언 리터럴(`#[cfg(true)]`) | |
| 1.89.0 | `#[repr(u128)]`·`#[repr(i128)]`, avx512 타깃 기능 | |
| 1.91.0 | `sysv64`·`win64`·`efiapi`·`aapcs` ABI의 C 가변 인자 **선언** | 선언만 되고 정의는 안 된다 — C ABI와 같은 규칙 |
| 1.94.0 | 유니코드 17 반영 | |
| 1.95.0 | **`if let` guard** — `match` 팔의 가드에 `if let` | |
| 1.97.0 | 심볼 맹글링 기본값이 **v0**로 | 디버거·프로파일러가 옛 버전이면 심볼을 못 풀 수 있다(호환성 주의로 명시됨) |
| 1.98.0 | `String::from_utf16le`/`be` 계열, `bool::ok_or` 등 | |

(출처: [rust-lang/rust — RELEASES.md](https://github.com/rust-lang/rust/blob/master/RELEASES.md)의 각 버전 Language·Stabilized APIs·Compatibility Notes 절, 1차)

> **`use<>`는 에디션 기능이 아니다** — 여기서 갈라 둘 것이 있다.\
> 정밀 캡처 문법 `use<...>` 자체는 **1.82.0(2024-10-17)에서 에디션과 무관하게** 안정화됐다 — RELEASES.md의 항목은 "Stabilize `+ use<'lt>` opaque type precise capturing (RFC 3617)"이다.\
> 2024 에디션이 바꾼 것은 그 문법이 아니라 **RPIT의 기본 캡처 규칙**이고, 1.87.0이 더한 것은 그 문법을 **트레이트 안 RPIT에서도** 쓸 수 있게 한 것이다("Stabilize `feature(precise_capturing_in_traits)` allowing `use<...>` bounds on return position `impl Trait` in `trait`s").\
> 원문 02편의 표현을 그대로 이어받으면 "`use<>`가 2024 에디션 기능"으로 읽히기 쉬우므로 여기서 구분해 둔다. (출처: 같은 곳, 1차)

#### `let` 체인 — 에디션과 릴리스가 만나는 자리

릴리스 노트의 문장은 "**Stabilize `#![feature(let_chains)]` in the 2024 edition**"이다.
즉 **Rust 1.88.0(릴리스)에서 안정화됐지만, 2024 에디션(에디션)에서만 켜진다.**

```rust
// Rust 1.88+, edition = "2024" 에서만
if let Some(x) = opt && x > 3 {
    // ...
}
```

같은 1.88.0 컴파일러를 쓰더라도 `edition = "2021"` 크레이트에서는 이 문법이 안 된다.
**"컴파일러를 올렸는데 왜 안 되지"의 답이 여기 있다** — 올려야 할 것이 하나 더 있다.

(출처: [RELEASES.md — Version 1.88.0](https://github.com/rust-lang/rust/blob/master/RELEASES.md), 1차)

> **`let` 체인(let chains)** — `if`/`while`의 조건 안에서 `let` 패턴 매칭과 불리언 조건을 `&&`로 이어 쓰는 문법.\
> 예: `if let Some(x) = opt && x > 3 { ... }` — 예전에는 `if let` 안에 `if`를 한 겹 더 써야 했다.

---

### 2. 빌림 검사기 — Polonius가 나이틀리 기본값이 됐다 (아직 stable 아님)

원문 03편은 Polonius를 "나이틀리에서 `-Zpolonius` 플래그로 실험 가능"하고 "안정화 가능한 수준으로 끌어올리는 작업이 진행 중"이라고 적었다.
**그 작업이 한 칸 나아갔다 — 하지만 stable에는 아직 오지 않았다.**

**2026년 8월 4일, Polonius Alpha가 나이틀리에서 기본으로 켜졌다.** 끄려면 `-Zpolonius=off`를 준다.
글의 저자는 Jack Huey이고, Polonius working area를 대표해 썼다. (출처: [Enabling the next iteration of the borrow checker on nightly](https://blog.rust-lang.org/2026/08/04/enabling-polonius-alpha-on-nightly/), 2026-08-04, 1차)

무엇이 달라지는가 — Polonius Alpha는 수명 관계를 **흐름 민감(flow-sensitive)** 하게 본다.
글이 드는 대표 예가 `HashMap::get_mut()`을 쓴 `match`다: NLL은 빌림의 범위를 모든 갈래로 늘려 잡아 거절했지만, Polonius Alpha는 관련 있는 갈래로만 좁힌다.\
「보충(2026-12-10)」 — 글의 코드는 `Some(value) => value` 갈래가 **빌린 참조를 그대로 돌려주는** 함수(`get_mut_or_default`, 반환 타입 `&'r mut V`)다. 글은 바로 이 `Some(value) => value` 갈래 때문에 NLL이 `map.get_mut(&key)`의 빌림을 함수 전체에 걸쳐 산다고 본다고 적는다. 03편 「2단계 — NLL: Non-Lexical Lifetimes (RFC 2094, 2018)」가 NLL이 통과시킨다고 든 `get_mut` + `match`는 갈래 안에서만 빌림을 쓰고 돌려주지 않는 꼴이라 이것과 다르다 — 이 글의 예는 03편 「3단계 — Polonius (진행 중)」이 NLL이 여전히 거절한다고 적은 "조건부로 빌린 참조를 반환하는" 꼴 쪽이다.

**"정식이 됐다"로 읽으면 안 되는 이유가 셋 있다.**

1. **나이틀리 전용**이다. stable 채널에는 없다.
2. **이름이 Alpha인 이유가 있다** — 원래 Polonius 구현에서는 컴파일되던 프로그램 중 일부가 Polonius Alpha에서는 컴파일되지 않는다고 글이 직접 적는다.
3. **성능 작업이 남았다** — 상위 1만 크레이트 기준으로 큰 회귀는 드물었지만, 최악의 경우 2~3배 느려지는 사례가 있다고 적는다. 안정화 전에 최적화하겠다는 계획이다.

안정화 목표는 **2026년 말**로 적혀 있다 — 즉 **예정**이다. (출처: 같은 글, 1차)\
2026-09-20 뒤 — 2026-12-10 현재도 stable에 오지 않았다(「아직 안 끝난 것」).\
같은 방향이 프로젝트 목표 쪽에도 있다 — 2026년 목표 목록에 "**Stabilize and model Polonius Alpha**"가 **Large**로 올라 있다. (출처: [Rust Project Goals 2026 — Goals](https://goals.rust-lang.org/2026/goals.html), 1차)

---

### 3. 트레이트 해결기 — "컴파일러 출시 이래 가장 큰 단일 변경"이 나이틀리에 들어갔다

원문에 없는 갈래이고, 위 Polonius와 **별개의** 작업이다.

**2026년 8월 21일, 차세대 트레이트 해결기(next-generation trait solver)가 나이틀리에서 기본으로 켜졌다.**
글은 이것을 "the largest single change to the Rust compiler since its initial release"라고 적고, where 절 증명과 연관 타입 정규화를 **완전히 교체**한다고 설명한다. 약 4년의 개발을 거쳤다.

- **아직 stable이 아니다.** 나이틀리에 기본으로 켜 남은 문제를 드러내는 단계이고, 글은 "plan to stabilize it in the next months"라고 적는다 — **예정**이다.\
  2026년 목표 목록에도 "**Stabilize the next-generation trait solver**"가 **Large**로 올라 있다. (출처: [Rust Project Goals 2026 — Goals](https://goals.rust-lang.org/2026/goals.html), 1차)
- GitHub 이슈 **200건 이상**이 이 변경으로 고쳐진다고 적는다.
- 옛 구현이 빠지면 **Type Alias Impl Trait**과 **Return Type Notation** 같은 기능이 풀리고, `Move`·`Forget` 같은 새 암묵 기본 트레이트 경계를 넣을 길이 열리며, 남은 타입 시스템 unsoundness를 고칠 수 있다고 적는다.
- 컴파일 시간 효과의 예로 `datafusion` 크레이트가 **8배 이상 빠르게 컴파일된다**고 적는다. 이 값은 **그 크레이트 하나를 잰 것**이므로, 일반적인 배수로 읽으면 안 된다.

(출처: [Enabling the next-generation trait solver on nightly](https://blog.rust-lang.org/2026/08/21/enabling-next-solver-on-nightly/), 2026-08-21, lcnr / The Rustc Trait System Refactor Initiative, 1차)

2026-09-20 뒤 — 이 「예정」은 안정화 **결정**까지 왔다. stable 도착은 1.102 예정이다(7절).

> **unsoundness(불건전성)** — 타입 검사를 통과했는데도 안전하지 않은 코드가 만들어질 수 있는 구멍.\
> 예: 컴파일러가 "이 코드는 안전하다"고 보증했는데 실제로는 메모리 규칙을 깰 수 있는 경우.

---

### 4. async — 원문이 「미완」이라 적은 것은 아직 미완이다

원문 04편은 Rust 1.75의 AFIT 이후에도 두 가지가 남았다고 적었다 — **`dyn` 호환 불가**와 **`Send` 경계 전파**.

**1.86부터 1.98.1까지의 릴리스 노트에서 이 둘을 푸는 안정화 항목을 찾지 못했다.**
그리고 Rust 프로젝트의 2026년 목표 목록에는 "**Native async fn dynamic dispatch in traits**"가 아직 *목표*로 올라 있고, 분류는 **Medium**이다.\
2026년 목표 페이지는 목표를 **Large / Medium / Small** 셋으로만 나눈다 — Large는 팀 전체의 관여가 필요한 것, Medium은 팀 챔피언 한 사람의 지원이 필요한 것, Small은 팀의 평상시 절차로 감당되는 것이다. (출처: [Rust Project Goals 2026 — Goals](https://goals.rust-lang.org/2026/goals.html), 1차)

즉 **"트레이트의 `async fn`을 `dyn`으로 쓰는 것"은 2026-09 현재도 stable에 없다.** 원문이 적은 대로 동적 디스패치가 필요하면 여전히 박싱(`async-trait`)이 필요하다.\
2026-09-20 뒤 — 2026-12-10에도 stable에 없다(「아직 안 끝난 것」).

같은 목록에 async 관련 목표가 둘 더 있다 — "Async Future Memory Optimisation", "Async statemachine optimisation". 둘 다 *목표*이지 완료가 아니다. (출처: 같은 곳, 1차)

---

### 5. 생태계 — 공급망 공격이 실제로 일어났다

원문 05편은 crates.io를 "처음부터 통합된" 도구 사슬의 성공 사례로 적었다. 그 사슬에 **실제 공격**이 왔다.

#### arrayref 공급망 공격 (2026-08-20)

- 유지보수자의 자격 증명이 탈취된 것으로 보이며, 악성 크레이트가 crates.io에 올라왔다.
- 악성 버전과 그 노출 시간이 공지에 적혀 있다 — `arrayref@0.3.10`(86분), `internment@0.8.7`(90분), `append-only-vec@0.1.9`(107분). 그 밖에 `proc-macro1`·`proc-macro-en`·`aovine`·`arone`·`aronenao`·`tinymember`는 전 버전이 대상이다.
- 수법은 **빌드 스크립트**였다 — `proc-macro1`이라는 악성 크레이트의 build script가 악성 페이로드를 내려받았고, `arrayref`가 그 크레이트에 의존하도록 재발행됐다.
- 대응: 악성 버전 삭제, 정당하게 yank된 버전 복원, 해당 계정 잠금.

(출처: [Supply chain attack on arrayref](https://blog.rust-lang.org/2026/08/20/supply-chain-attack-on-arrayref/), 2026-08-20, 1차)

> **빌드 스크립트(build script, `build.rs`)** — 크레이트를 빌드하기 전에 **빌드 머신에서 실행되는** Rust 코드.\
> 예: C 라이브러리를 찾아 링크 설정을 내보내는 용도로 쓰인다 — 그래서 악성 크레이트가 있으면 `cargo build`만으로 코드가 실행된다.

공지가 적는 사실만 따로 떼면 이렇다 — **`build.rs`는 `cargo build`를 돌리는 것만으로 빌드 머신에서 실행되고**, 이번 사건에서는 악성 크레이트의 build script가 페이로드를 내려받았으며, `arrayref`가 그 크레이트에 의존하도록 재발행됐다.

여기서 원문의 한 문장이 다시 읽힌다.\
원문은 Cargo가 "빌드·의존성·테스트·문서·배포를 하나의 명령으로" 통합한 것을 장점으로 적었다.\
이번 사건은 **원문이 장점으로 적은 그 통합 안에서** 일어났다 — 다만 "통합이 곧 공격 표면"이라는 일반 명제는 공지에 없는 말이므로, 여기서는 그 대비만 적어 둔다.

#### 유지보수자를 노린 사회공학 (2026-09-17)

「정정(2026-12-10)」 2026-09-20 판을 쓰기 사흘 전(2026-09-17)의 공지다.\
Rust 언어 유지보수자와 인기 크레이트 소유자를 노려, **화상 통화로 접근해 악성 프로그램 설치나 명령 실행을 유도**하는 수법이 보고됐다.\
가짜 LinkedIn 프로필로 회사를 사칭한다.\
공지는 2026년 6월에도 비슷한 시도가 있었고 8월 `arrayref` 사건이 있었다고 적으며, 이들이 하나의 캠페인인지는 **단정하지 않는다**.\
권고는 먼저 연락받은 통화에 응하지 말 것, 신뢰하는 플랫폼에서 직접 통화를 걸 것, MFA를 켜고 로그인 기록을 확인할 것이다. (출처: [Be alert: targeted attacks on prominent Rustaceans](https://blog.rust-lang.org/2026/09/17/targeted-attacks/), 2026-09-17, 1차)

#### 그 밖에

- **Maintainers in Residence** — 2026년 8월 26일, Rust 프로젝트가 첫 "Maintainers in Residence"를 발표했다. (출처: [Rust Blog 피드](https://blog.rust-lang.org/feed.xml), 1차. 2026-09-20 판은 제목·날짜만 확인했고 본문은 열지 않았다 — 무엇인지는 10절에 이었다.)
- **Cargo** — 1.94.0에서 설정 `include` 키와 레지스트리 인덱스의 `pubtime` 필드가 안정화됐고, Cargo가 매니페스트·설정 파일을 **TOML v1.1**로 파싱하게 됐다.\
  1.97.0에서는 `build.warnings`와 `resolver.lockfile-path` 설정이 안정화됐다. (출처: [RELEASES.md](https://github.com/rust-lang/rust/blob/master/RELEASES.md)의 해당 Cargo 절, 1차)

---

### 2026-09-20 뒤 — 2026-12-10 까지

여기부터가 2026-12-10 판에서 이은 부분이다.\
줄기는 넷이다 — 1.99·1.100 두 기능 릴리스(never 타입이 10년 만에 stable이 됐다), 차세대 트레이트 해결기의 안정화 결정, 병렬 프런트엔드의 나이틀리 기본값, 그리고 도구 쪽 보안 대응 둘.

### 6. 2026-09-20 뒤 — 릴리스 1.99.0부터 1.100.1까지

6주 주기는 그대로였다. 2026-09-20 뒤의 릴리스는 기능 릴리스 둘과 패치 릴리스 둘이다.

| 버전 | 날짜 | 종류 |
|------|------|------|
| 1.99.0 | 2026-10-01 | 기능 릴리스 |
| 1.99.1 | 2026-10-15 | 패치 — 회귀 세 건 |
| 1.100.0 | 2026-11-12 | 기능 릴리스 |
| **1.100.1** | **2026-11-27** | 패치 — 회귀 한 건. 2026-12-10 기준 최신 stable |

(출처: [rust-lang/rust — RELEASES.md](https://github.com/rust-lang/rust/blob/master/RELEASES.md)의 각 Version 머리, 1차. 2026-12-10에 연 RELEASES.md의 맨 위 항목은 1.100.1이다 — 1.101.0은 아직 없다.)

두 패치 릴리스가 고친 것은 모두 **회귀**다 — 1.99.1 공지는 "regressions from prior releases"라 적는다.

- **1.99.1** — 일부 타깃에서 `wcslen` 심볼이 없어 링크가 깨지던 것(특히 UEFI 타깃), x86_64에서 FFI로 `bool`을 돌려줄 때 반환 레지스터의 위쪽 비트가 정해지지 않던 **잘못된 컴파일**, macOS에서 `rust-lld`가 `libLLVM`을 못 찾던 것. (출처: [Announcing Rust 1.99.1](https://blog.rust-lang.org/2026/10/15/Rust-1.99.1/), 2026-10-15, 1차)
- **1.100.1** — 1.100.0에서 일부 타입이 `Iterator`를 구현하고 있는데도 구현하지 않은 것으로 추론되던 회귀. 공지는 그 원인을 stable 코드에서는 쓸 수도 없는 unstable `const` 버전 `Iterator`의 변경으로 적고, 그 변경을 되돌렸다. (출처: [Announcing Rust 1.100.1](https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/), 2026-11-27, 1차)

#### 1.99.0 (2026-10-01)

- **C 가변 인자 함수를 Rust로 정의할 수 있게 됐다.** `"C"`·`"C-unwind"` ABI에서 `...` 인자를 받는 함수를 Rust 안에서 쓸 수 있고, `...`의 타입은 `VaList`다. 그 전에는 바깥에서 정의된 가변 인자 함수(예: `libc::printf`)를 *부르는* 것만 됐다. 공지가 정의를 안정화했다고 적는 ABI는 `"C"`·`"C-unwind"`이고, 그 밖의 ABI는 naked 가변 인자 함수를 정의하는 것이 안정화됐다 — 이쪽은 인라인 어셈블리로 써야 한다.
- **raw 포인터에서 크기·정렬을 얻는 함수** `Layout::for_value_raw`·`mem::size_of_val_raw`·`mem::align_of_val_raw`가 안정화됐다.
- **`Box::leak` 문서의 권고가 바뀌었다** — 언어 의미의 변화는 없지만, leak한 메모리를 나중에 다시 해제하는 패턴을 쓰지 말고 `Box::into_non_null`·`Box::into_raw`를 쓰라고 적는다. 공지는 그 이유로 현재와 미래의 컴파일러 최적화와의 문제, 그리고 곧 올 사용자 정의 할당자 안정화를 든다.

(출처: [Announcing Rust 1.99.0](https://blog.rust-lang.org/2026/10/01/Rust-1.99.0/), 2026-10-01, 1차)

RELEASES.md 쪽에서 더 볼 것은 이렇다. 내부 변경 절에 **LLVM 23으로 갱신**, 플랫폼 절에 `riscv64-unknown-linux-musl`의 Tier 2(host tools 포함) 승격, Cargo 절에 새 내장 프로필 `debug`가 있다 — Cargo는 이것을 `dev` 프로필을 디버깅 용도에서 떼어 내기 위한 준비라고 적고, 지금은 `dev`와 차이가 없다고 적는다. 호환성 절에는 Cargo가 CI 환경(`CI` 환경 변수로 판별)에서 증분 컴파일을 기본으로 끈다는 항목이 있다. (출처: [RELEASES.md — Version 1.99.0](https://github.com/rust-lang/rust/blob/master/RELEASES.md), 1차)

**1.99.0에도 에디션과 릴리스가 만나는 자리가 있다 — `let` 체인과 같은 방향이다.**\
RELEASES.md 1.99.0의 Cargo 절은 "Workspace members on edition 2024 or later can now override an inherited workspace dependency's `default-features` field."라 적고, 이전 에디션에서는 `default-features = false`가 경고와 함께 무시된다고 적는다(RFC 3945).\
에디션 가이드도 이것을 Rust 2024 장의 Cargo 절에 「Cargo: Override inherited default-features」로 올렸고, "Starting with Rust 1.99, `default-features` on an inherited dependency in a 2024 Edition package overrides the value from `[workspace.dependencies]`."라 적는다.\
같은 쪽은 2024 에디션의 원래 동작이 Rust 1.85\~1.98에서는 이 조합을 거절했다고 적는다 — 즉 1.99.0이 2024 에디션 패키지에서만 동작을 바꿨다. (출처: [RELEASES.md — Version 1.99.0](https://github.com/rust-lang/rust/blob/master/RELEASES.md), [Edition Guide — Cargo: Override inherited default-features](https://doc.rust-lang.org/edition-guide/rust-2024/cargo-inherited-default-features.html), 1차)

```toml
# 에디션 가이드의 예 — edition = "2024" 패키지
[dependencies]
regex = { workspace = true, default-features = false }
```

#### 1.100.0 (2026-11-12) — never 타입

공지의 첫 문장이 이 릴리스를 요약한다 — "After 10 years and 5 failed stabilization attempts, the never type is finally stable!" (출처: [Announcing Rust 1.100.0](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/), 2026-11-12, 1차)

`!`는 전에도 함수 반환 타입(`-> !`)에는 쓸 수 있었다. 1.100.0부터는 **어디에나 타입 이름으로 쓸 수 있다** — 공지의 예는 `Result<T, !>`다. 그리고 `Infallible`이 `!`의 **별칭**이 됐다.

**대가는 호환성 변경 하나다.** `Infallible`을 바꾸려고, 2024보다 앞선 에디션들("in editions before 2024 (i.e. 2015, 2018, and 2021)")에서도 never 타입 폴백을 `()`에서 `!`로 바꿨다. 2024 에디션은 이미 그렇게 돼 있었다.\
**에디션과 릴리스가 만나는 자리가 1.99.0의 Cargo 항목에 이어 또 생긴 셈인데, 이번에는 방향이 `let` 체인과 반대다** — `let` 체인과 1.99.0의 `default-features` 덮어쓰기는 릴리스가 새 동작을 2024 에디션에만 열었고, never 타입 폴백은 릴리스가 2024 에디션의 동작을 **모든 에디션으로** 넓혔다. RELEASES.md의 호환성 절도 "The never type fallback was changed to `!` on all editions"라고 적는다. 공지는 대부분은 눈에 띄지 않겠지만 드문 경우 코드에 영향이 있을 수 있고, 의존성이 이 때문에 깨지면 그 의존성을 올려 보라고 적는다.

```rust
// Rust 1.100+ — 공지의 예
fn infallible_unwrap<T>(res: Result<T, !>) -> T {
    // ^^ writing `Result<_, !>` was not allowed before
    let Ok(v) = res;
    v
}
```

> **never 타입(`!`)** — 값이 하나도 없는 타입. "여기서 계산이 끝나지 않는다(돌아오지 않는다)"를 타입으로 나타낸다.\
> 예: `return`·`break`·`std::process::exit` 같은 식의 타입이 `!`이고, `!`는 어떤 타입으로든 바뀔 수 있어서 `match`의 한 갈래에 `None => return`을 쓸 수 있다.

> **never 타입 폴백(fallback)** — 타입 추론이 어떤 식의 타입을 정하지 못했을 때, 그 자리가 diverging 식에서 온 것이면 컴파일러가 대신 채워 넣는 기본 타입.\
> 예: 2024 에디션 전에는 `()`로 채웠고, 1.100.0부터는 모든 에디션에서 `!`로 채운다.

같은 릴리스의 나머지 표제는 이렇다.

| 무엇 | 한 줄 |
|------|-------|
| **`Allocator` API** | 사용자 정의 할당자의 핵심(`Allocator` 트레이트)이 안정화됐다. 지금 함께 쓸 수 있는 표준 타입은 `Vec`과 `Box`다 |
| **`DropGuard`** | 변수와 클로저를 받아, 가드가 drop될 때 클로저를 실행한다. `dismiss`로 실행 없이 변수를 돌려받는다 |
| **`std::mem::conjure_zst`** | 크기가 0인 타입의 값을 만드는 전용 함수. 그런 타입이 안전 보증에 쓰이는 경우가 있어 `unsafe`다 |
| **Cargo 린트 체계** | `[lints.cargo]` 표로 조정한다. 표제로 소개된 린트는 쓰지 않는 의존성을 알리는 `cargo::unused_dependencies`(기본 `warn`). 공지는 다른 린트도 함께 들어왔다고 적는다 |
| **build-dir 배치 변경** | 빌드 설정 해시를 모든 산출물에 일관되게 붙이도록 중간 산출물 디렉터리 구조를 바꿨다 |
| **min-publish-age** | 아래 따로 |

(출처: [Announcing Rust 1.100.0](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/), 1차)

- `Allocator` 쪽은 공지가 "This is the foundation of the Allocators 1.0 project goal."이라 적고, 더 많은 컬렉션·포인터 타입으로 넓히는 일은 남았다고 적는다.
- build-dir 배치는 공지가 내부 변경이라고 하면서도, 빠진 기능을 우회하던 빌드 절차·테스트가 깨질 수 있다고 적는다. RELEASES.md의 Cargo 절은 이 배치가 안정된 인터페이스가 아니므로 산출물 위치는 Cargo의 JSON 메시지로 찾으라고 적는다.
- 그 밖에 RELEASES.md에는 `extern "custom"` 안정화, `box` 패턴이 문법에서 빠짐, 표준 라이브러리의 **Unicode 18.0.0** 반영, `wasm32-wasip3`의 Tier 2 승격이 있다. (출처: [RELEASES.md — Version 1.100.0](https://github.com/rust-lang/rust/blob/master/RELEASES.md), 1차)

#### 1.100.0 — Cargo의 min-publish-age (dependency cooldown)

5절의 `arrayref` 사건과 **같은 종류의 위험**을 겨냥한 기능이 Cargo에 들어왔다.\
공지는 이 기능을 이렇게 설명한다 — 악성 버전은 발행 뒤 몇 시간이나 며칠 안에 자동 스캐너나 커뮤니티에 잡히는 일이 많으니, 그 기간이 지날 때까지 새로 발행된 버전을 고르지 않고 기다린다. 공지가 `arrayref`를 직접 들어 이 기능의 이유로 말하지는 않는다 — 여기서는 둘을 나란히 놓기만 한다.

```toml
# .cargo/config.toml — 공지의 예
[registry]
global-min-publish-age = "3 days"
```

- 버전을 고를 때 그보다 최근에 발행된 버전은 건너뛰고, 무엇을 보류했는지 알려 준다. 당장 필요하면 한 번의 업데이트에 한해 검사를 끌 수 있다.
- **레지스트리가 발행 시각을 적어 둬야 동작한다** — 인덱스에 `pubtime` 필드가 없는 버전은 보류되지 않는다. 그 `pubtime` 필드는 위 「그 밖에」의 1.94.0에서 안정화된 것이다.
- `cargo install`은 이 설정을 무시한다.
- 공지가 한계를 직접 적는다 — "Cooldowns reduce the risk from some supply chain attacks but are not a complete defense on their own."

(출처: [Announcing Rust 1.100.0](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/), 1차. RELEASES.md의 Cargo 절은 이것을 RFC 3923으로 적는다.)

> **dependency cooldown(의존성 쿨다운)** — 새로 발행된 패키지 버전을 일정 기간 동안 일부러 쓰지 않고 기다리는 관행.\
> 예: `global-min-publish-age = "3 days"`면 발행된 지 3일이 안 된 버전은 `cargo update`가 고르지 않는다.

#### 1.100.0 — 32비트 Windows 호스트 도구 중단

2026-10-02 공지가 1.100.0부터 32비트 Windows 타깃의 등급을 내린다고 알렸다 — `i686-pc-windows-msvc`는 Tier 1 with host tools에서 **Tier 1 without host tools**로, `i686-pc-windows-gnu`는 Tier 2 with host tools에서 **Tier 2 without host tools**로.\
표준 라이브러리는 계속 배포되지만 컴파일러 같은 호스트 도구는 더 이상 나오지 않는다. 공지의 표현으로 "After Rust 1.100, it will no longer be possible to install toolchains on 32-bit Windows hosts." (출처: [Demoting i686 Windows targets to std-only](https://blog.rust-lang.org/2026/10/02/demoting-i686-windows-targets-to-std-only/), 2026-10-02, Mateusz Mikuła·Ralf Jung, 1차)

**두 1차 출처가 담은 범위가 다르다.** 공지는 두 타깃을 다 적지만, RELEASES.md 1.100.0의 Platform Support 절에는 `i686-pc-windows-gnu`의 항목 한 줄만 있고 `i686-pc-windows-msvc`의 항목은 찾지 못했다. 여기서는 공지의 서술을 따르고, 릴리스 노트에는 한 줄뿐이라는 것을 함께 적어 둔다.

> **Tier / host tools** — Rust가 타깃(플랫폼)마다 매기는 지원 등급과, 그 타깃 **위에서** 컴파일러·Cargo를 돌릴 수 있게 배포하는지의 구분.\
> 예: "Tier 1 without host tools"면 그 타깃용 바이너리는 만들 수 있지만(다른 호스트에서 교차 컴파일), 그 타깃에 컴파일러를 설치할 수는 없다.

---

### 7. 2026-09-20 뒤 — 차세대 트레이트 해결기: 안정화가 결정됐다 (stable 도착은 1.102 예정)

3절에서 "next months"에 안정화하겠다고 적었던 일이 **결정 단계까지 왔다**.

- **2026-10-12** — 안정화 PR([rust-lang/rust#164209](https://github.com/rust-lang/rust/pull/164209), "stabilize `-Znext-solver=globally`")이 열렸다. 같은 날 목표 추적 이슈에 lcnr가 "Stabilization PR and FCP for 1.101 is in"이라고 적었다. (출처: [rust-lang/goals#113 — 2026-10-12 댓글](https://github.com/rust-lang/goals/issues/113#issuecomment-6126237828), 1차)
- **2026-12-04 (UTC)** — 이 PR이 병합됐다(API 값 `2026-12-04T22:54:37Z`). 라벨은 `finished-final-comment-period`·`disposition-merge`이고, 마일스톤은 **1.102.0**이다. (출처: [rust-lang/rust#164209](https://github.com/rust-lang/rust/pull/164209), GitHub API로 상태·병합 시각·마일스톤 확인, 1차)

**stable에 오는 버전은 1.101이 아니라 1.102로 적혀 있다.** 10월 댓글은 "for 1.101"이라 했지만, PR 본문은 새 해결기를 beta와 stable에서 쓰게 되는 시점을 "starting in version 1.102"로 적고 마일스톤도 1.102.0이다. 두 값을 다 적어 두고, 여기서는 나중 값(PR 본문·마일스톤)을 따른다. **2026-12-10 현재 1.102는 나오지 않았으므로 아직 예정이다.**

PR 본문은 이 변경을 "It is the largest single change to Rust since version 1.0."이라고 적는다. 3절의 나이틀리 공지가 쓴 표현("the largest single change to the Rust compiler since its initial release")과 비슷하지만 같은 문장은 아니다.\
그리고 남은 문제를 숨기지 않는다 — "Right now there are still some hangs, performance is on average worse, there are quite a few poor diagnostics and minor remaining bugs."\
그런데도 지금 안정화하는 이유로, 두 해결기를 함께 두는 복잡도와, 옛 해결기가 기본인 동안 새 크레이트가 의도적으로 깨진 동작에 기대게 되는 문제 등을 든다. 3절이 적은 "**TAIT·RTN을 풀어 준다**"는 전망은 PR 본문에도 있다 — "The most immediate impact will likely be the stabilization of TAIT/RTN". (출처: [rust-lang/rust#164209 본문](https://github.com/rust-lang/rust/pull/164209), 1차)

**stable에 먼저 들어간 조각도 하나 있다.** 1.100.0 RELEASES.md의 Compiler 절에 "Enable next solver by default in orphanck"가 있다 — 고아 규칙 검사(orphan check)에서 새 해결기를 기본으로 쓴다는 항목이다. 2026년 목표 페이지는 그보다 앞서 Rust 1.84에서 새 해결기를 "coherence checking"에 쓰는 것을 안정화했다고 적는다(1.84의 범위와 1.100.0의 orphanck 항목이 어떻게 나뉘는지는 두 출처가 설명하지 않아 여기서 더 적지 않는다).\
즉 새 해결기는 **조금씩 stable에 들어오고 있고, 1.102 예정분이 "전부"(`globally`)다.** (출처: [RELEASES.md — Version 1.100.0](https://github.com/rust-lang/rust/blob/master/RELEASES.md), [Rust Project Goals 2026 — Stabilize the next-generation trait solver](https://goals.rust-lang.org/2026/next-solver.html), 1차)

> **FCP(final comment period)** — Rust 팀이 결정을 내리기 전에 두는 마지막 의견 수렴 기간. 팀원들이 찬성한 뒤 이 기간이 끝나면 결정이 확정된다.\
> 예: #164209의 `finished-final-comment-period` 라벨은 "병합하기로 한 결정의 의견 수렴이 끝났다"는 뜻이다.

> **고아 규칙(orphan rule) 검사** — 남의 크레이트의 트레이트를 남의 크레이트의 타입에 구현하지 못하게 막는 검사. coherence(트레이트 구현이 겹치지 않게 하는 규칙)의 한 부분이다.\
> 예: 내 크레이트에서 `impl Display for Vec<u8>`을 쓰면 이 검사에 걸린다.

---

### 8. 2026-09-20 뒤 — 병렬 프런트엔드가 나이틀리 기본값이 됐다

원문에 없는 갈래이고, 3절의 트레이트 해결기와는 **또 다른** 작업이다.

**`nightly-2026-11-14`부터 컴파일러의 병렬 프런트엔드가 나이틀리에서 기본으로 켜졌다.** 목적은 안정화에 앞서 실제 사용에서 남은 문제를 찾는 것이다. (출처: [Enabling the parallel frontend on nightly](https://blog.rust-lang.org/2026/11/16/enabling-parallel-frontend-on-nightly/), 2026-11-16, Jakub Beránek / Compiler Team, 1차)

- **무엇이 병렬이 되나** — 백엔드(LLVM)는 오래전부터 여러 스레드를 썼지만, 타입 검사·빌림 검사를 포함한 프런트엔드는 한 스레드에서 차례로 돌았다.
- **이번이 첫 계획은 아니다** — 공지는 3년 전 나이틀리에서 옵트인을 열 때 2024년 안정화를 계획했지만 이루지 못했다고 직접 적는다.
- **수치는 조건과 함께 읽는다** — 공지의 표는 *크레이트 하나를 처음부터 빌드할 때* 순차 프런트엔드 대비 실제 경과 시간(wall-time)의 평균 변화다. 8스레드 `check` 프로필이 -44.23 %다. 반면 크레이트 그래프 전체를 `cargo check`한 경우(`cargo` 크레이트, 8코어 머신)는 1스레드 36.7s → 8스레드 30.8s로, 공지가 "~15%"라 적는다. CPU 코어가 이미 다른 병렬성으로 차 있으면 효과가 줄어든다고 공지가 직접 설명한다.
- **기본 스레드 수는 2**다. 메모리 사용량을 크게 늘리지 않으려는 보수적인 값이라고 적는다. `--jobs-frontend`로 바꿀 수 있다.
- **알려진 한계** — 진단 메시지의 순서가 결정적이지 않을 수 있고, 생성된 바이너리가 재현 가능하지 않은 경우가 있다(공지는 이를 버그로 본다고 적는다).

stable과 섞으면 안 된다 — "If you are using the stable toolchain, you will still be using the sequential frontend by default." 안정화는 문제가 없다는 확신이 생긴 뒤의 **계획**이다. (출처: 같은 글, 1차)

> **프런트엔드 / 백엔드(컴파일러)** — 프런트엔드는 소스를 읽어 파싱·이름 해석·타입 검사·빌림 검사까지 하는 앞단, 백엔드는 그 결과로 기계어를 만드는 뒷단(Rust에서는 주로 LLVM).\
> 예: `cargo check`는 백엔드를 거의 돌리지 않으므로 프런트엔드 병렬화의 효과가 가장 크게 보이는 자리다.

---

### 9. 2026-09-20 뒤 — 보안: Miri의 환경 변수 저장, rustup의 인증서 대응

#### Miri가 환경 변수를 `target/`에 저장하던 문제 (2026-09-21)

Rust 보안 대응 팀이 알린 내용은 이렇다 — **Miri가 모든 환경 변수를 `target/`에 저장하고 있었다.**\
공지는 이것 자체가 꼭 취약점은 아니라고 적으면서, GitHub Actions의 캐시와 겹치면 비밀값이 PR에 드러날 수 있다고 설명한다. `cargo miri`를 CI에서 돌리고, 그 단계가 비밀값을 환경 변수로 받고, `target` 디렉터리를 캐시하고, 그 캐시를 PR이 읽을 수 있으면 해당한다.

- **조치** — 단기적으로 Miri가 `CARGO_*`(단 `CARGO_*_TOKEN` 제외)와 `OUT_DIR` 환경 변수만 남기게 고쳤고, 공지는 2026-09-22 나이틀리의 Miri부터 이 문제가 없을 것이라고 적는다(같은 공지가 이 수정이 아직 나이틀리에 없을 수 있다고도 적는다).
- **생태계 스캔** — GitHub 저장소를 스캔해 이 문제가 있는 저장소 1곳과, 취약해 보이지는 않지만 주의가 필요한 저장소 7곳을 찾아 연락했다고 적는다.
- **공지가 밝힌 한계** — Cargo·Miri·Rust는 환경 변수가 `target/`에 복사되지 않는다고 **보장하지 않는다**고 적는다. 이번 수정은 조심하는 차원이고, 거기에 기대지 말라는 뜻이다.

(출처: [GitHub Actions leaking secrets when Miri output is cached](https://blog.rust-lang.org/2026/09/21/github-actions-leaking-secrets-when-miri-output-is-cached/), 2026-09-21, Manish Goregaokar / security-response, 1차)

> **Miri** — Rust 코드를 컴파일하지 않고 해석 실행하면서 정의되지 않은 동작(UB)을 찾아내는 도구.\
> 예: `unsafe` 코드가 들어간 크레이트를 CI에서 `cargo miri test`로 돌려 메모리 규칙 위반을 잡는다.

#### rustup 1.29.2 — eMudhra 중간 인증서 (2026-10-20)

2026-10-20에 권고가 나온 인증 기관(eMudhra/emSign) 중간 인증서 사고에 Rust 쪽에서 대응 릴리스를 낸 곳은 **rustup**이다.\
rustup 1.29.2 공지는 이 릴리스가 "only updates the rustls-webpki and webpki-root-certs dependencies to address the problematic eMudhra intermediate certificates issue described in CVE-2026-111943."라고 적고, RUSTSEC-2026-0382를 함께 가리킨다. (출처: [Announcing rustup 1.29.2](https://blog.rust-lang.org/2026/10/20/Rustup-1.29.2/), 2026-10-20, The Rustup Team, 1차)

RustSec 권고 RUSTSEC-2026-0382(2026-10-20 발행, 패키지 `rustls-webpki`)는 영향받는 버전이 신뢰가 취소된 emSign 중간 인증서의 공개키가 들어간 인증서 경로를 받아들일 수 있다고 적고, 그 이유를 "The private keys corresponding to these intermediates are now well known."이라 적는다. 고친 버전은 0.103.16과 0.104.0-alpha.8이다. (출처: [RUSTSEC-2026-0382](https://rustsec.org/advisories/RUSTSEC-2026-0382.html), 1차)

2주 뒤의 **rustup 1.29.3**(2026-11-03)은 1.29.2의 회귀 둘을 고쳤다 — SSE4.1이 없는 일부 x86_64 CPU에서 나던 "Illegal instruction" 오류와, Solaris에서 나던 "`lock()` not supported" 오류. (출처: [Announcing rustup 1.29.3](https://blog.rust-lang.org/2026/11/03/Rustup-1.29.3/), 2026-11-03, 1차)

**컴파일러·Cargo 쪽 보안 권고는 이 기간에 없었다.** rust-lang/rust 저장소의 GitHub 보안 권고 목록의 가장 최근 항목은 2025-10-01(CVE-2025-11233)이고, rust-lang/cargo는 2026-05-25가 가장 최근이다. 이 기간의 비정기 릴리스인 1.99.1·1.100.1도 위에서 본 대로 회귀 수정이지 보안 릴리스가 아니다. (출처: GitHub API `repos/rust-lang/rust/security-advisories`·`repos/rust-lang/cargo/security-advisories`, 2026-12-10 조회, 1차)

---

### 10. 2026-09-20 뒤 — 그 밖에

- **Maintainer in Residence, Cargo 팀에** — 2026-09-22 공지가 8월 말의 첫 Maintainers in Residence를 "Rust Project contributors who are funded for their upstream contributions and maintenance work from the Rust Foundation Maintainers Fund (RFMF)"라고 설명하고, Cargo 팀을 돕는 새 전업 자리에 **Scott Schafer**를 소개한다(적어도 12개월). 공지는 Cargo 팀이 최근 구성원이 떠나고 지원금을 잃으면서 유지보수 기준을 맞추기 어려워졌다고 적는다. (출처: [Announcing a Maintainer in Residence: Scott Schafer for the Cargo team](https://blog.rust-lang.org/2026/09/22/announcing-a-maintainer-in-residence-scott-schafer-for-the-cargo-team/), 2026-09-22, 1차)\
  2026-09-28 Leadership Council 소식은 Funding 팀이 그 돈으로 기여자 일곱 명 — Maintainers in Residence 다섯과 Maintenance Grantees 둘 — 을 지원한다고 적는다. (출처: [Leadership Council update — September 2026](https://blog.rust-lang.org/inside-rust/2026/09/28/leadership-council-update/), 2026-09-28, 1차)
- **LLM 정책** — 같은 Council 소식이 `rust-lang/rust` 저장소에 공식 LLM 정책이 생겼고, 프로젝트 전체 정책을 맡을 LLM policy 팀을 새로 만들었다고 적는다. (출처: 같은 글, 1차)
- **Rust All Hands 2027** — 2027년 5월 27\~29일, 네덜란드 위트레흐트에서 RustWeek 2027의 일부로 열린다. 프로젝트 관계자용 비공개 행사다. (출처: [Rust All Hands 2027](https://blog.rust-lang.org/inside-rust/2026/11/23/all-hands-2027/), 2026-11-23, Mara Bos, 1차)

---

### 2026-12-10 뒤 — 2026-12-22 까지

여기부터가 2026-12-22 판에서 이은 부분이다.\
열이틀 사이에 **stable 릴리스는 없었다** — 최신 stable 은 여전히 1.100.1(2026-11-27)이다.\
대신 이 편이 「예정」으로 남긴 Polonius Alpha 에 안정화 PR 이 열렸고, 도구 쪽 공지가 둘 나왔다.

### 11. 2026-12-10 뒤 — Polonius Alpha: 안정화 PR 이 열렸다 (2026-12-21, 초안)

2절과 「아직 안 끝난 것」이 "안정화 목표 2026년 말(예정)"이라 적고, 2026-12-10 판이 "안정화 PR도 찾지 못함"이라 적은 자리다.

- **2026-12-16** — 목표 추적 이슈에 lqd 가 7월 뒤 처음으로 진행 소식을 올렸다. 퍼징으로 찾은 건전성(soundness) 문제들을 고쳤고, 컴파일 시간 부담은 남아 있지만 "low enough to be acceptable in our opinion" 이라 적은 뒤, 마지막 건전성 PR 이 들어가면 "we plan to open a stabilization PR soon" 이라고 했다. (출처: [rust-lang/goals#118 — 2026-12-16 댓글](https://github.com/rust-lang/goals/issues/118#issuecomment-7776584874), 1차)
- **2026-12-21 (UTC)** — 안정화 PR [rust-lang/rust#167995](https://github.com/rust-lang/rust/pull/167995)("Stabilize Polonius Alpha")가 열렸다(API 값 `2026-12-21T17:17:18Z`). 본문 첫 문장이 "This PR stabilizes Polonius Alpha." 다. (출처: 같은 PR, GitHub API 로 상태·생성 시각 확인, 1차)

⚠️ **2026-12-22 현재 이 PR 은 병합 전이고, 초안(draft)이다** — 상태 `open`, `draft: true`, 라벨에 `S-waiting-on-author` 가 붙어 있다.\
7절의 차세대 트레이트 해결기와 견주면 그 PR 이 FCP 를 마치고 병합되기 전의 자리다. 어느 stable 버전에 들어갈지는 PR 에 마일스톤이 없어 적지 않는다.

PR 본문은 2절이 적은 「되돌림」을 그대로 적는다 — "It is not fully equivalent to original formulations of Polonius, since there are known programs that we would like to compile that don't."\
그리고 안정화해도 되는 까닭을 이렇게 적는다 — 나이틀리에서 찾은 건전성 문제는 고쳤고 "seemingly all were found artificially rather than in real-world code", 남은 성능 회귀는 "should not block stabilization".

> **두 1차 출처의 날짜가 이틀 다르다.** 2절의 블로그 글은 2026-08-04 자이고, 이 PR 본문은 "Polonius Alpha has been enabled on nightly since August 6th." 라 적는다.\
> 이 문서는 2절에서 블로그 글의 날짜를 썼고, 두 날짜를 맞추는 설명은 찾지 못했다.

### 12. 2026-12-10 뒤 — 1.101.0 은 RELEASES.md 에 먼저 올라왔다 (날짜 2026-12-24)

2026-12-22 에 연 RELEASES.md 의 맨 위 항목은 `Version 1.101.0 (2026-12-24)` 이다.\
⚠️ **날짜가 2026-12-22 뒤라 아직 나오지 않은 릴리스다** — Rust 블로그 피드에도 1.101.0 공지가 없다. 그래서 이 문서는 그 항목의 내용을 옮기지 않는다.\
7절의 트레이트 해결기와 2절의 Polonius 는 그 항목에서 찾지 못했다(`solver`·`polonius` 0회) — 해결기의 stable 도착이 1.102 예정이라는 7절과 어긋나지 않는다.\
(출처: [RELEASES.md](https://github.com/rust-lang/rust/blob/master/RELEASES.md) · [Rust 블로그 피드](https://blog.rust-lang.org/feed.xml), 2026-12-22 열람, 1차)

### 13. 2026-12-10 뒤 — 도구 쪽: rustup 1.29.4, crates.io API 의 바뀌는 기본값

- **rustup 1.29.4 (2026-12-17)** — 공지가 첫 항목으로 "rustls and OpenSSL are updated to make rustup use post-quantum cryptography key exchange algorithms whenever possible." 를 든다. 9절의 1.29.2 가 인증서 사고에 대응한 릴리스였다면, 이번은 키 교환 쪽이다. 둘째 항목은 Windows 에서 MSVC 를 자동으로 설치할 때 Visual Studio 2026 을 기본으로 쓰고 ARM64 호스트를 지원한다는 것이다. (출처: [Announcing rustup 1.29.4](https://blog.rust-lang.org/2026/12/17/Rustup-1.29.4/), 2026-12-17, 1차)
- **crates.io API (2026-12-18 공지 · 2027-02-01 적용 예정)** — 공지의 요약 첫 줄이 "On 2027-02-01, GET /api/v1/crates/{name} will stop returning versions, keywords and categories by default." 이고, 같은 날 `/versions` 는 기본 10개씩 나눠 준다. 공지는 "API clients that ignore meta.next_page will silently miss versions after this change." 라 경고하면서, "cargo does not use these endpoints and is unaffected." 라 적는다. 까닭으로 이 엔드포인트가 주당 약 6,200만 요청("roughly 62 million requests per week")을 받는 가장 바쁜 API 라는 점을 든다. ⚠️ 2027-02-01 은 **예정**이다. (출처: [crates.io: API changes for crate versions](https://blog.rust-lang.org/2026/12/18/crates-io-api-crate-versions/), 2026-12-18, 1차)

---

## 원문이 「예정」·「진행 중」이라 한 것은 어떻게 됐나

| 원문의 서술 | 원문 위치 | 그 뒤 (2026-09-20) | 2026-09-20 뒤 (2026-12-10) |
|------------|-----------|-------|------|
| Polonius가 나이틀리 `-Zpolonius` 플래그로 실험 가능, 안정화 가능 수준으로 끌어올리는 작업 **진행 중** | `03-소유권-시스템.md` 196행 | **한 칸 나아갔다.** 2026-08-04 Polonius Alpha가 **나이틀리 기본값**. 여전히 **stable 아님**, 안정화 목표는 2026년 말(예정) | **아직 stable 아님.** 1.99·1.100에 항목 없음, 안정화 PR도 찾지 못함 |
| 트레이트의 `async fn`을 `dyn`으로 못 쓴다 — **미완** | `04-비동기-동시성.md` 259행 | **여전히 미완이다.** 2026 프로젝트 목표에 "Native async fn dynamic dispatch in traits"로 올라 있다 | **여전히 미완이다.** 목표 추적 이슈의 마지막 소식(2026-10-15)은 로컬의 첫 거친 구현 |
| `Send` 경계 전파가 까다롭다 — **미완** | `04-비동기-동시성.md` 260행 | 1.86\~1.98.1 릴리스 노트에서 이를 푸는 안정화 항목을 **찾지 못했다** | 1.99·1.100에서도 **찾지 못했다** |
| 2024 에디션이 `gen`을 **예약**했다(미래 문법 공간 확보) | `02-에디션.md` 307행 | 1.86\~1.98.1에서 `gen` 블록의 stable 안정화 항목을 **찾지 못했다** — 예약된 채로 남아 있다 | 1.99·1.100에서도 **찾지 못했다** |
| RPIT `use<>`(2024 에디션) | `02-에디션.md` 307행 | **확장됐다.** 1.87.0에서 트레이트 안 RPIT에도 `use<...>`를 쓸 수 있게 안정화 | 변동 없음 |

### 2026-09-20 판이 「예정」이라 적은 것은 어떻게 됐나

2026-09-20 판 스스로가 「예정」으로 남긴 것들을 2026-12-10에 다시 본 결과다.

| 2026-09-20 판의 「예정」 | 2026-12-10 현재 | 근거 |
|--------------------------|-----------------|------|
| 차세대 트레이트 해결기 — "next months"에 안정화 | **결정됐다, 도착은 아직.** 안정화 PR #164209가 FCP를 마치고 2026-12-04(UTC) 병합, stable은 **1.102 예정** | 7절 |
| Polonius Alpha — 2026년 말 안정화 | **아직이다.** 1.99·1.100 릴리스 노트에 없고, 안정화 PR을 찾지 못했으며, 목표 추적 이슈의 마지막 소식은 2026-07-02다. 남은 3주 안에 될지는 알 수 없다 | 아래 표 |
| TAIT·RTN — 해결기 안정화 뒤 | **여전히 해결기 다음 차례.** #164209 본문이 "The most immediate impact will likely be the stabilization of TAIT/RTN"이라 적는다 | 7절 |
| 다음 에디션 | **여전히 발표 없음** | 「확인하지 못해 뺀 것」 |

2026-12-10 뒤 — 2026-12-22 에 다시 본 것.\
**Polonius Alpha** 는 안정화 PR(#167995)이 2026-12-21 에 초안으로 열렸다 — 아직 병합 전이고 stable 이 아니다(11절).\
**차세대 트레이트 해결기**는 그대로 1.102 예정이다 — 1.102 는 나오지 않았고, 먼저 올라온 1.101.0 항목(2026-12-24 자)에도 해결기 항목이 없다(12절).

---

## 아직 안 끝난 것

「정식이 됐다」로 읽히면 안 되는 것들이다. **나이틀리에 있는 것과 stable에 있는 것을 섞지 마라.**\
2026-09-20 뒤 — 맨 오른쪽 열이 2026-12-10에 다시 본 상태다. 2026-09-20 판의 두 열은 그대로 두었다.

| 항목 | 지금 어디까지 (2026-09-20) | 다음 (2026-09-20) | 2026-09-20 뒤 (2026-12-10) |
|------|--------------|------|------|
| **Polonius Alpha** | 나이틀리 **기본값**(2026-08-04). stable 아님 | 안정화 목표 2026년 말 — **예정**. 2026 프로젝트 목표 "Stabilize and model Polonius Alpha"(**Large**) | 변동을 확인하지 못함 — 여전히 나이틀리 기본값, stable 아님 |
| **차세대 트레이트 해결기** | 나이틀리 **기본값**(2026-08-21). stable 아님 | "next months"에 안정화 계획 — **예정**. 2026 프로젝트 목표 "Stabilize the next-generation trait solver"(**Large**) | 안정화 PR 병합(2026-12-04, UTC). stable 도착은 **1.102 예정**. 1.100.0에서 orphanck에만 먼저 기본 적용 |
| **병렬 프런트엔드** | 해당 없음(2026-09-20 판에 없던 줄) | 해당 없음 | 나이틀리 **기본값**(`nightly-2026-11-14`, 2스레드). stable 아님, 안정화는 계획 |
| **트레이트의 `async fn` 동적 디스패치** | stable 없음 | 2026 프로젝트 목표 "Native async fn dynamic dispatch in traits"(**Medium**) | 여전히 stable 없음 |
| **`gen` 블록** | 2024 에디션이 키워드를 **예약**만 함 | stable 안정화 항목 확인 못 함 | 1.99·1.100에서도 확인 못 함 |
| **Type Alias Impl Trait · Return Type Notation** | 트레이트 해결기 교체가 풀어 줄 것이라고 적힘 | 해결기 안정화 뒤 — **예정** | 해결기의 stable 도착(1.102 예정) 뒤 — 여전히 **예정** |
| **다음 에디션** | 최신은 여전히 **2024** | 공식 발표 **확인하지 못했다** | 여전히 **2024**, 공식 발표 확인 못 함 |

- Polonius Alpha에는 **되돌림도 있다** — 원래 Polonius에서는 통과하던 일부 프로그램이 Alpha에서는 통과하지 않는다. 그래서 "NLL의 모든 한계가 풀렸다"로 읽으면 안 된다.
- 위 두 나이틀리 항목은 **서로 다른 작업**이다. 하나는 빌림 검사기(수명), 하나는 트레이트 해결기(where 절·연관 타입). 같은 날짜 근처에 발표됐다는 이유로 묶으면 안 된다.
- 2026-09-20 뒤 — 병렬 프런트엔드는 **셋째 작업**이다. 앞의 둘이 "무엇을 받아들이나"를 바꾸는 일이라면, 이것은 같은 검사를 **여러 스레드로 돌리는** 일이다.
- 2026-12-10 뒤 — **Polonius Alpha 의 「PR 이 열렸다」도 「stable 에 있다」가 아니다.** 2026-12-22 현재 #167995 는 초안이고 병합 전이다(11절). 트레이트 해결기는 같은 날에도 결정만 됐고 stable 에 오지 않았다.
- 2026-09-20 뒤 — **"결정됐다"와 "stable에 있다"를 섞지 마라.** 차세대 트레이트 해결기는 2026-12-10 현재 병합은 됐지만, 그 변경이 실린 stable 릴리스(1.102)는 아직 나오지 않았다.

---

## 용어 풀이

본문에서 처음 쓴 말 중, 그 자리에서 풀지 않은 것만 모았다.

> **stable / beta / nightly** — Rust의 세 배포 채널. 기능은 nightly에서 실험되고 beta를 거쳐 stable에 도착한다.\
> 예: Polonius Alpha는 2026-12 현재도 nightly에만 있고, `rustup default stable`로 쓰는 컴파일러에는 없다.

> **안정화(stabilize)** — 실험 플래그 뒤에 있던 기능을 stable 채널에서 플래그 없이 쓸 수 있게 여는 일.\
> 예: `let` 체인은 Rust 1.88.0에서 안정화됐다 — 단, 2024 에디션에서만 켜진다.

> **흐름 민감(flow-sensitive)** — 프로그램의 실행 경로(분기·반복)를 구분해서 분석하는 성질.\
> 예: `match`의 어느 갈래로 갔느냐에 따라 빌림이 살아 있는지를 따로 보는 것 — Polonius Alpha가 하는 일이다.

> **공급망 공격(supply chain attack)** — 내가 쓰는 라이브러리·빌드 도구를 오염시켜, 그것을 쓰는 쪽까지 감염시키는 공격.\
> 예: `arrayref`가 악성 크레이트에 의존하도록 재발행된 2026년 8월 사건.

> **yank** — crates.io에서 이미 발행한 버전을 "새로 쓰지 말라"고 표시하는 일. 파일 자체를 지우는 것은 아니다.\
> 예: 공지는 악성 버전은 **삭제**했고, 정당하게 yank돼 있던 버전은 **복원**했다고 적는다.

2026-09-20 뒤에 더한 말이다.

> **회귀(regression)** — 앞 버전에서 되던 것이 새 버전에서 안 되게 된 것.\
> 예: 1.100.0에서 일부 타입이 `Iterator`를 구현하지 않은 것으로 추론되던 문제 — 1.100.1이 고쳤다.

> **중간 인증서(intermediate certificate)** — 루트 인증 기관과 웹사이트 인증서 사이에서 서명을 이어 주는 인증서. 그 개인키가 새면 그 아래로 아무 인증서나 서명할 수 있게 된다.\
> 예: RUSTSEC-2026-0382는 개인키가 알려진 emSign 중간 인증서의 공개키가 들어간 경로를 `rustls-webpki`가 거부하도록 고친 권고다.

> **RustSec** — Rust 크레이트의 보안 권고를 모으는 데이터베이스. `RUSTSEC-연도-번호`로 권고를 매긴다.\
> 예: `cargo audit`가 `Cargo.lock`을 이 데이터베이스와 대조한다.

---

## 출처

이 문서는 **재서술이 아니라 새로 쓴 것**이다.\
앞의 01~06편은 `~/project/rust-history/`의 원문을 정본으로 두고 옮긴 것이지만, 이 편에는 대조할 원문이 없다.\
그래서 원문 대조가 하던 자리를 **출처**가 대신한다 — 아래 모든 사실 주장에는 출처가 붙어 있고, 확인하지 못한 것은 적지 않았다.\
기준일은 **2026-12-22**이다(처음 판은 2026-09-20, 두 번째 판은 2026-12-10). 이 날 이후의 일은 담기지 않았다.

### 1차 출처 (릴리스 노트 · 공식 블로그 · 프로젝트 문서)

| # | 제목 | URL | 발행일 |
|---|------|-----|--------|
| 1 | rust-lang/rust — RELEASES.md (1.86.0 ~ 1.98.1) | https://github.com/rust-lang/rust/blob/master/RELEASES.md | 상시 갱신 (2026-09-20 열람) |
| 2 | Rust Blog — Enabling the next iteration of the borrow checker on nightly (Polonius Alpha) | https://blog.rust-lang.org/2026/08/04/enabling-polonius-alpha-on-nightly/ | 2026-08-04 |
| 3 | Rust Blog — Enabling the next-generation trait solver on nightly | https://blog.rust-lang.org/2026/08/21/enabling-next-solver-on-nightly/ | 2026-08-21 |
| 4 | Rust Blog — Supply chain attack on arrayref | https://blog.rust-lang.org/2026/08/20/supply-chain-attack-on-arrayref/ | 2026-08-20 |
| 5 | Rust Blog — Be alert: targeted attacks on prominent Rustaceans | https://blog.rust-lang.org/2026/09/17/targeted-attacks/ | 2026-09-17 |
| 6 | Rust Blog 피드 (릴리스·공지 목록과 날짜) | https://blog.rust-lang.org/feed.xml | 2026-09-20 열람 |
| 7 | Rust Project Goals 2026 — Goals | https://goals.rust-lang.org/2026/goals.html | 2026-09-20 열람 |
| 8 | Rust Project Goals 2026 — 개요(81개 목표) | https://goals.rust-lang.org/2026/index.html | 2026-09-20 열람 |
| 9 | Rust Blog — Rust 1.98.1 (vtable miscompile 수정) | https://blog.rust-lang.org/2026/09/03/Rust-1.98.1/ | 2026-09-03 |

2026-09-20 뒤에 더한 출처다(모두 2026-12-10 열람).

| # | 제목 | URL | 발행일 |
|---|------|-----|--------|
| 10 | rust-lang/rust — RELEASES.md (1.99.0 \~ 1.100.1) | https://github.com/rust-lang/rust/blob/master/RELEASES.md | 상시 갱신 (2026-12-10 열람) |
| 11 | Rust Blog — Announcing Rust 1.99.0 | https://blog.rust-lang.org/2026/10/01/Rust-1.99.0/ | 2026-10-01 |
| 12 | Rust Blog — Announcing Rust 1.99.1 | https://blog.rust-lang.org/2026/10/15/Rust-1.99.1/ | 2026-10-15 |
| 13 | Rust Blog — Announcing Rust 1.100.0 | https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/ | 2026-11-12 |
| 14 | Rust Blog — Announcing Rust 1.100.1 | https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/ | 2026-11-27 |
| 15 | Rust Blog — Demoting i686 Windows targets to std-only | https://blog.rust-lang.org/2026/10/02/demoting-i686-windows-targets-to-std-only/ | 2026-10-02 |
| 16 | Rust Blog — Enabling the parallel frontend on nightly | https://blog.rust-lang.org/2026/11/16/enabling-parallel-frontend-on-nightly/ | 2026-11-16 |
| 17 | Rust Blog — GitHub Actions leaking secrets when Miri output is cached | https://blog.rust-lang.org/2026/09/21/github-actions-leaking-secrets-when-miri-output-is-cached/ | 2026-09-21 |
| 18 | Rust Blog — Announcing rustup 1.29.2 | https://blog.rust-lang.org/2026/10/20/Rustup-1.29.2/ | 2026-10-20 |
| 19 | Rust Blog — Announcing rustup 1.29.3 | https://blog.rust-lang.org/2026/11/03/Rustup-1.29.3/ | 2026-11-03 |
| 20 | RustSec — RUSTSEC-2026-0382 (rustls-webpki) | https://rustsec.org/advisories/RUSTSEC-2026-0382.html | 2026-10-20 |
| 21 | Rust Blog — Announcing a Maintainer in Residence: Scott Schafer for the Cargo team | https://blog.rust-lang.org/2026/09/22/announcing-a-maintainer-in-residence-scott-schafer-for-the-cargo-team/ | 2026-09-22 |
| 22 | Inside Rust — Leadership Council update — September 2026 | https://blog.rust-lang.org/inside-rust/2026/09/28/leadership-council-update/ | 2026-09-28 |
| 23 | Inside Rust — Rust All Hands 2027 | https://blog.rust-lang.org/inside-rust/2026/11/23/all-hands-2027/ | 2026-11-23 |
| 24 | rust-lang/rust#164209 — stabilize `-Znext-solver=globally` (본문·상태·마일스톤) | https://github.com/rust-lang/rust/pull/164209 | 2026-10-12 열림 · 2026-12-04 병합 |
| 25 | rust-lang/goals#113 — Stabilize the next-generation trait solver (2026-10-12 댓글) | https://github.com/rust-lang/goals/issues/113#issuecomment-6126237828 | 2026-10-12 |
| 26 | Rust Project Goals 2026 — Stabilize the next-generation trait solver | https://goals.rust-lang.org/2026/next-solver.html | 2026-12-10 열람 |
| 27 | rust-lang/goals#625 — Native async fn dynamic dispatch in traits (2026-10-15 댓글) | https://github.com/rust-lang/goals/issues/625#issuecomment-6201586704 | 2026-10-15 |
| 28 | rust-lang/goals#118 — Stabilize and model Polonius Alpha (댓글 목록) | https://github.com/rust-lang/goals/issues/118 | 2026-12-10 열람 |
| 29 | Rust Blog · Inside Rust 블로그 목록 (2026-09-20 \~ 2026-12-10의 글 제목·날짜) | https://blog.rust-lang.org/ · https://blog.rust-lang.org/inside-rust/ | 2026-12-10 열람 |
| 30 | rust-lang/edition-guide — SUMMARY.md(목차) | https://github.com/rust-lang/edition-guide/blob/master/src/SUMMARY.md | 2026-12-10 열람 |
| 31 | GitHub 보안 권고 목록 — rust-lang/rust · rust-lang/cargo | https://github.com/rust-lang/rust/security/advisories · https://github.com/rust-lang/cargo/security/advisories | 2026-12-10 열람 |
| 32 | Edition Guide — Cargo: Override inherited default-features | https://doc.rust-lang.org/edition-guide/rust-2024/cargo-inherited-default-features.html | 2026-12-10 열람 |

2026-12-10 뒤에 더한 출처다(모두 2026-12-22 열람).

| # | 제목 | URL | 발행일 |
|---|------|-----|--------|
| 33 | rust-lang/goals#118 — Stabilize and model Polonius Alpha (2026-12-16 댓글) | https://github.com/rust-lang/goals/issues/118#issuecomment-7776584874 | 2026-12-16 |
| 34 | rust-lang/rust#167995 — Stabilize Polonius Alpha (본문·상태·초안 여부) | https://github.com/rust-lang/rust/pull/167995 | 2026-12-21 열림 |
| 35 | rust-lang/rust — RELEASES.md (맨 위 `Version 1.101.0 (2026-12-24)`) | https://github.com/rust-lang/rust/blob/master/RELEASES.md | 상시 갱신 (2026-12-22 열람) |
| 36 | Rust Blog · Inside Rust 블로그 피드 (2026-12-10 \~ 2026-12-22 의 글 제목·날짜) | https://blog.rust-lang.org/feed.xml · https://blog.rust-lang.org/inside-rust/feed.xml | 2026-12-22 열람 |
| 37 | Rust Blog — Announcing rustup 1.29.4 | https://blog.rust-lang.org/2026/12/17/Rustup-1.29.4/ | 2026-12-17 |
| 38 | Rust Blog — crates.io: API changes for crate versions | https://blog.rust-lang.org/2026/12/18/crates-io-api-crate-versions/ | 2026-12-18 |
| 39 | GitHub 보안 권고 목록 — rust-lang/rust · rust-lang/cargo (다시 열람) | https://github.com/rust-lang/rust/security/advisories · https://github.com/rust-lang/cargo/security/advisories | 2026-12-22 열람 |

### 2차 출처

본문의 사실 주장에 쓴 2차 출처는 **없다**. 검색은 1차로 가는 길잡이로만 썼다.

### 확인하지 못해 뺀 것

- **2024 다음 에디션** — `doc.rust-lang.org/edition-guide`에서 2024 이후 에디션의 챕터나 일정 서술을 찾지 못했다. 그래서 "다음 에디션은 2027"이라고 적지 않았다.
- **`gen` 블록·`Send` 경계 전파의 안정화 여부** — 1.86~1.98.1 릴리스 노트에서 해당 항목을 찾지 못했다. "아직 안 됐다"가 아니라 "**찾지 못했다**"로 적어 둔다.
- **Maintainers in Residence 본문** — 2026-09-20 판은 제목과 날짜만 피드에서 확인했고 글을 열지 않았다. 2026-09-20 뒤 — 8월 26일 글 자체는 이번에도 열지 않았지만, 9월 22일 글이 그 제도를 설명하고 있어 10절에 그 글로 적었다. 8월에 뽑힌 사람이 누구인지는 적지 않았다.
- **2025~2026년의 채택률·설문 수치** — 원문 05편이 적은 Stack Overflow 2025 설문 이후의 값은 1차로 확인하지 못해 적지 않았다.
- **Rust Foundation·Linux 커널 쪽 진행** — 이 기간의 1차 자료를 확인하지 못해 적지 않았다.

2026-09-20 뒤에 더한 것이다. 「찾지 못했다」를 쓴 자리마다 어디를 열어 무엇을 못 찾았는지 적는다.

| 주장 | 열어 본 곳 | 못 찾은 것 |
|------|-----------|-----------|
| 다음 에디션 발표는 확인 못 함 | 에디션 가이드 `src/SUMMARY.md`(목차) · Rust 블로그와 Inside Rust 블로그의 2026-09-20 \~ 2026-12-10 글 제목 · rust-lang/rfcs PR 검색("edition 2027") | 목차는 Rust 2024에서 끝난다. 블로그 두 곳에 에디션을 발표한 글이 없다. RFC 저장소 검색에 해당 PR이 없다 |
| Polonius Alpha는 아직 stable 아님 | RELEASES.md 1.99.0·1.99.1·1.100.0·1.100.1 · rust-lang/rust PR 검색(`gh search prs --repo rust-lang/rust "stabilize polonius"`, `gh search prs --repo rust-lang/rust "polonius stabiliz in:title"`) · goals#118 댓글 | 릴리스 노트에 Polonius 항목이 없다. 두 질의 모두 결과가 0건이다. 추적 이슈의 마지막 댓글이 2026-07-02다 |
| `gen` 블록·`Send` 경계 전파·트레이트의 `async fn` 동적 디스패치는 stable 아님 | RELEASES.md 1.99.0 \~ 1.100.1 · goals#625 | 해당 안정화 항목이 없다. goals#625의 2026-10-15 댓글은 로컬의 첫 거친 구현을 적는다 |
| 이 기간 컴파일러·Cargo의 보안 권고 없음 | GitHub API로 rust-lang/rust·rust-lang/cargo 보안 권고 목록 | 2026-09-20 \~ 2026-12-10에 발행된 권고가 없다(rust는 2025-10-01, cargo는 2026-05-25가 가장 최근) |
| eMudhra 사고에 대응한 곳은 rustup | Rust 블로그 피드 · 이 기간의 Rust 블로그 글 전부 | eMudhra를 언급한 글은 rustup 1.29.2 공지 하나다. 컴파일러·Cargo의 릴리스 노트에서는 찾지 못했다 |
| 1.101.0은 아직 없음 | RELEASES.md(2026-12-10) · Rust 블로그 목록 | 맨 위 항목이 1.100.1이다 |
| 차세대 트레이트 해결기의 stable 도착 날짜 | PR #164209 · goals#113 | 버전(1.102)만 있고, 1.102의 릴리스 날짜를 적은 1차 출처는 열어 보지 않았다 |
| 2026-12-10 뒤 — 이 열이틀에 stable 릴리스가 없었다 | RELEASES.md · Rust 블로그 피드(2026-12-22) | 맨 위 항목 1.101.0 의 날짜가 2026-12-24 이고, 피드에 1.101.0 공지가 없다 |
| 2026-12-10 뒤 — 컴파일러·Cargo 보안 권고 없음 | GitHub API 로 rust-lang/rust·rust-lang/cargo 보안 권고 목록(2026-12-22) | 가장 최근이 여전히 2025-10-01(rust)·2026-05-25(cargo)다 |

---

> 이 문서는 여기서 멈춘다. 2026-12-22 이후의 일은 다시 「그 뒤」가 필요하다.
