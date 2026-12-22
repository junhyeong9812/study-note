# cs/architecture — 학습 글 검증 기록

- 무엇을: `cs/architecture/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 본다. 이 영역의 주제에는 `4-study.md` 가 아직 없다.
- 어떻게: 의심되는 사실과 글이 든 출처를 1차 출처 원문으로 직접 열어 대조하고(받아 둔 원문 = 작업 트리 밖 `review/vf-src/architecture/`), 돌릴 수 있는 코드와 계산은 gcc 13.3.0 · Python 3.12.3 으로 다시 돌렸다(`review/vf-tmp/architecture/`). Java 21 · Node 22 실험은 이 자리에 그 판이 없어(JDK 8 · Node 18 · Docker 금지) 다시 돌리지 못했고, 같은 값을 Python · gcc 로 계산해 맞춘 것만 적는다.
- 고친 것은 틀림 · 어긋남 · 뜻이 통하지 않는 문장 · 어색한 문장뿐이다. 절의 제목 · 질문의 번호와 수 · 파일 이름은 그대로다(주제마다 `git diff origin/main` 으로 확인). 구조에 관한 것은 제안으로만 남긴다.

## 묶음 01 (2026-12-23 · 기준 `bc4f44b`)

### 01-number-systems-twos-complement

본 것: `2-summary.md` 328줄 · `1-question.md` 17줄 · `3-answer.md` 90줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:264 | 이해 | "반대로 `max`가 `size_t`면 … `len > max`가 참이다. 이번엔 정상 경로가 엉뚱하게 막힌다." → "… 이번엔 걸러지기는 하지만, 부호를 검사해서가 아니라 −1이 가장 큰 양수로 읽혀서다." | 논리: `len = -1` 은 정상 입력이 아니다. 음수가 아닌 `len` 은 `size_t` 로 바뀌어도 값이 같아 막히지 않는다(N1570 §6.3.1.8 · §6.3.1.3 ¶1). gcc 13.3 으로 `int len=-1; size_t max=100;` 의 `len>max` = 1, `len=5` 는 0 임을 확인(`vf-tmp/architecture/c/lenmax.c`) | 고침 |
| 2-summary.md:262 | 구조 | 장애 1 의 제목은 "`-1 > 0u` — 음수 길이가 경계 검사를 통과"인데 본문의 첫 현상은 `int` 끼리의 비교를 통과한 뒤 `memcpy` 인자에서 바뀌는 경로다. 제목을 "음수 길이가 무부호 자리로 들어감" 꼴로 바꾸면 본문과 맞는다 | 논리(제목은 학습 기록이 붙는 자리라 고치지 않음) | 제안 |
| 2-summary.md:169 | 구조 | 실험 출력 앞의 표시가 규칙의 `(실험, 환경, 날짜)` 한 줄이 아니라 "환경:" 불릿이다(02 ~ 05 도 같다). 검사기는 통과한다 | `cs/README.md` §3 "실험" | 제안 |

- 문장 다듬기: 1줄 — 2-summary.md:94 "그 결과가 무부호로도, 2의 보수로도 "2⁴로 나눈 나머지" 의미에서 맞다." → "그 결과는 무부호로 읽어도 2의 보수로 읽어도 "2⁴로 나눈 나머지"라는 뜻에서 맞다."
- 출처로 확인해 맞았던 것(고치지 않음)
  - N2412 "WG14 has not yet found consensus for these points, so we leave them as they are" — 넘침을 모듈로로 정하지 않았다는 대목(`n2412.txt` 33 ~ 37행).
  - GCC "Integers implementation": "reduced modulo 2^N … no signal is raised" · 음수 `>>` 는 "sign extension"(`gcc-integers.txt`).
  - JLS SE 21 §4.2 "signed two's-complement integers" · §4.2.2 "do not indicate overflow" · §15.18.2(`jls-4.txt` · `jls-15.txt`).
  - CS:APP 3판 절 번호 여섯(2.1.1 · 2.2.2 ~ 2.2.6) — 머리말 PDF 목차(`csapp-preface.txt`).
  - `man 3 exit` "status & 0xFF" · `return -1` → `$?` 255(다시 돌림).
  - 다시 돌린 것(gcc 13.3.0): `-Wall` 경고 0 · `-Wall -Wextra` 경고 2 · `-1 > 0u` = 1 · `strlen > -1` = 0 · `movsbl` / `movzbl` · "café" 해시 94414350 / 94422542(Python 으로 같은 식).
- 질문 · 정답: 여덟 모두 정리 글로 풀리고 정답이 정리 글 · 실험 출력과 맞는다. 문제 없음.

### 02-integer-overflow-and-truncation

본 것: `2-summary.md` 296줄 · `1-question.md` 17줄 · `3-answer.md` 90줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:57 | 문장 | "넘침 전용 지원을 두지 않고 분기로 검사한다" → "넘침 검사 전용 명령을 두지 않고 분기로 검사한다"(명사만 늘어선 직역) | RISC-V 비특권 명세 RV32I: "We did not include special instruction-set support for overflow checks on integer arithmetic operations in the base instruction set, as many overflow checks can be cheaply implemented using RISC-V branches." (`riscv-rv32.adoc` 237 ~ 239행 · <https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/rv32.adoc>) | 고침 |
| 3-answer.md:68(질문 6) | 질문정답 | 정답의 "예비 SRI 1 은 직전 데이터 주기(72ms)에 멈춰 있었다" · "SRI 2" 구분은 정리 글에 없다(정리 글은 "예비 · 주 SRI 가 거의 동시에"까지). 어긋나지는 않는다 — 정리 글 장애 2 의 현상에 한 줄을 더하면 정리 글만으로 정답 전부가 나온다 | 보고서 2.1: "had already ceased to function during the previous data cycle (72 milliseconds period) for the same reason as SRI 2"(`ariane5.txt` 166 ~ 168행) — 정답의 사실은 맞다 | 제안 |
| 2-summary.md:57 | 사실 | 글이 스스로 `[?]` 를 단 "AArch64 는 플래그를 갱신하는 `ADDS` 를 `ADD` 와 따로 둔다" — Arm 문서를 원문으로 받지 못했다(문서 사이트가 스크립트로 그려진다) | — | 확인하지 못함 |

- 문장 다듬기: 2줄 — 2-summary.md:16 "64비트 `double`을 16비트 정수로 옮기면 언어마다 달라진다." → "… 옮긴 결과는 언어마다 다르다." · 2-summary.md:238 "설계가 결합해 사고가 됐다" → "설계가 겹쳐 사고가 됐다".
- 출처로 확인해 맞았던 것(고치지 않음)
  - Ariane 5 보고서(텍스트 사본 · Internet Archive 로 받음 — 원 주소는 인증서 오류): 36.7초 · H0 + 39초 · 72ms · 변수 7개 가운데 4개 보호 · 작업량 목표 80% · EEPROM · "It was the decision to cease the processor operation which finally proved fatal" · "a large correction"(3.1 h) · "full nozzle deflections"(2.1) · R3 · R5 · R10 · "Paris, 19 July 1996"(`ariane5.txt`).
  - FAA AD 2015-09-07: Federal Register 2015-05-01 · 문서 2015-10066 · Amendment 39-18153 · Docket FAA-2015-0936 · "a software counter internal to the GCUs that will overflow after 248 days of continuous power" · "We consider this AD interim action" · "Within 120 days"(`fr-2015-10066.json` · `fr-2015-10066-full.txt`).
  - JDK 21u `Math.addExact` 본문과 주석 "HD 2-12 Overflow iff both arguments have the opposite sign of the result" · `Math.clamp(long value, int min, int max)` · `vmIntrinsics.hpp` 의 `_addExactI`(`jdk21u-Math.java`).
  - `CVTTSD2SI`: "the indefinite integer value (80000000H) is returned"(`cvttsd2si.txt`) · GCC "Integer Overflow Builtins"의 "infinite precision" · "hardware instructions" · JLS §5.1.3 · §15.26.2 · `malloc(3)` 의 `calloc` · `reallocarray` 넘침 검사.
  - 다시 돌린 것(gcc 13.3.0): `x + 1 < x` 가 `-O0` 에서 `mov $0x0,%eax` · `-O2` 에서 `xor %eax,%eax` · `-fsanitize=undefined` 에서 runtime error 와 1 · `add` + `seto` / `setb` · `(int)1e10` = −2147483648 · `(short)40000.7` = −25536 · `-fsanitize=float-cast-overflow` 의 두 메시지. 계산(Python): 2,134,720,512 · −1,994,967,296 · 248.55일 · 24.86일 · `1073741825*4` = 4.
- 최신성: "제조사는 GCU 소프트웨어 개선판을 개발 중이었다"는 AD 를 낸 때의 일로 적혀 있어 낡지 않는다. 문제 없음.

### 03-floating-point-ieee754

본 것: `2-summary.md` 309줄 · `1-question.md` 18줄 · `3-answer.md` 128줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:103 · 3-answer.md:108 | 이해 | "끈적한(sticky) 상태 플래그를 세우고 …" → "상태 플래그를 세우고 … 이 플래그는 한 번 서면 직접 지울 때까지 남는다(sticky)."(직역한 낱말이 풀이 없이 나옴 — 한 번 풀어 씀. 정답도 같은 꼴로) | Goldberg 1991: "The flags are "sticky" in that once set, they remain set until explicitly cleared."(`goldberg.txt` 371행) | 고침 |
| 2-summary.md:172 ~ 200 | 구조 | 관찰의 번호가 1 · 2 · 3 · 4-1 · 4 · 5 차례다(4-1 이 4 보다 앞). 번호를 다시 매기거나 4-1 을 4 뒤로 | 논리 | 제안 |
| 2-summary.md:308 | 구조 | 실험 목록의 "(2차 리뷰 판정 재실험)"은 글을 만든 과정의 말이다. `cs/README.md` §5(cs = 지식 본문만)에 따라 "다시 돌린 실험"쯤으로 바꾸는 것이 맞다 | `cs/README.md` §5 | 제안 |

- 문장 다듬기: 2줄 — 2-summary.md:247 "로그의 `…0000004`, `…9999998` 꼬리." → "로그 값 끝에 붙은 `…0000004`, `…9999998`." · 2-summary.md:261 "값의 긴 꼬리(`4.3499999999999996…`)" → "값 뒤에 길게 붙은 자릿수(`4.3499999999999996…`)".
- 출처로 확인해 맞았던 것(고치지 않음)
  - Goldberg: hidden bit · "biased representation … 127 (for double precision it is 1023)" · "TABLE D-2 IEEE 754 Special Values" · 상태 플래그의 읽기 · 쓰기 요구(`goldberg.txt`).
  - JLS SE 21 §15.4 "round to nearest … roundTiesToEven" · "round toward zero" · §15.20.1 "negative zero as being strictly smaller than positive zero" · §5.1.3(NaN → 0)(`jls-15.txt` · `jls-5.txt`).
  - Java 21 `Double` 문서의 "representation equivalence" · `HashSet` · `SortedSet` 대목(`java21-Double.txt`).
  - CS:APP 2.4.2 · 2.4.3 · 2.4.4 · 2.4.6(`csapp-preface.txt`).
  - 계산(Python 3.12.3): `Decimal(4.35)` · `4.35*100` = 434.99999999999994 · `0.29*100` = 28.999999999999996 · `Decimal(0.1)` · `struct.pack` 의 두 바이트열 · 0.1 + 0.2 의 정확한 합이 `…3333` 과 `…3334` 의 정가운데(`fractions`).
- 질문 · 정답: 아홉 모두 정리 글 · 실험 출력과 맞는다. 문제 없음.

### 04-character-encoding-unicode

본 것: `2-summary.md` 319줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:275 | 질문정답 | "… 767바이트 인덱스는 `utf8mb3` 255자, `utf8mb4` 191자다. … 3072바이트까지라 각각 1024자, 768자다(같은 절). 변환 전에 인덱스 정의를 확인한다(매뉴얼 12.9.8 …)." → "… 768자다(이 글자 수들은 매뉴얼 12.9.8 "Converting Between 3-Byte and 4-Byte Unicode Character Sets"). 변환 전에 인덱스 정의를 확인한다(같은 절)." — 앞의 "같은 절"이 바로 앞에 든 13.3.2 를 가리켜, 12.9.8 이라 적은 정답(3-answer.md 질문 8)과 어긋났다 | MySQL 8.0 매뉴얼 12.9.8: "InnoDB has a maximum index length of 767 bytes for tables that use COMPACT or REDUNDANT row format, so for utf8mb3 or utf8mb4 columns, you can index a maximum of 255 or 191 characters, respectively." · "index key prefixes longer than 767 bytes (up to 3072 bytes) … a maximum of 1024 or 768 characters"(`mysql80-conv.txt` 295 ~ 323행 — Internet Archive 사본. 원 주소는 403). 13.3.2(`mysql80-char.txt`)에는 767 · 3072 가 나오지 않는다 | 고침 |
| 2-summary.md:242 · 274 · 312 | 낡음 | MySQL 8.0 매뉴얼을 근거로 든다(8.0 은 지원이 끝난 판). `utf8` = `utf8mb3` 의 별칭 · BMP 만 · 3바이트 · 폐기 예정은 8.4 매뉴얼에서도 같은 글이다 — 글은 그대로 두고, 근거의 판을 8.4 로 올리는 것은 절 번호가 바뀌므로 따로 | 8.4 매뉴얼 "The utf8 Character Set (Deprecated alias for utf8mb3)" · "Supports BMP characters only" · "The utf8mb3 character set is deprecated."(`mysql84-utf8mb3.txt` — Internet Archive 사본) | 제안 |
| 2-summary.md:147 ~ 185 | 구조 | 정리 글이 "실험 4" · "실험 5" · "실험 6"을 가리키는데 출력 발췌에는 1 · 2 · 3 · 7 · 8 · 9 만 있다. 4 ~ 6 의 출력을 발췌에 더하면 표(4절) · 정규화(5절) · 장애 4 의 근거가 글 안에서 닫힌다(원 출력 파일이 있어야 한다 — 지어 넣지 않음) | 논리 | 제안 |
| 1-question.md:11(질문 7) | 질문정답 | 질문은 "이름으로 찾으면 하나만 찾힌다", 정리 글 장애 3 은 "이름으로 찾으면 없다고 나온다". 서로 다른 상황으로 읽을 수 있어 틀리지는 않다 — 질문을 고칠 만큼은 아님 | 논리(불변식 2) | 제안 |
| 2-summary.md:126 · 273 | 사실 | 글이 스스로 `[?]` 를 단 둘(NFD 이름이 macOS 에서 온다 · 1366 의 값 자리 표기) — 이번에도 1차 출처로 닫지 못했다 | — | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 최신성: "Unicode 18.0 핵심 명세" · "UAX #15 (18.0.0, rev. 58)" — 오늘 `versions/latest` 가 18.0.0 이고 UAX #15 는 Revision 58 이다(`unicode-latest.txt` · `tr15.txt`). 맞다.
- 출처로 확인해 맞았던 것(고치지 않음)
  - RFC 3629: §1 "The octet values C0, C1, F5 to FF never appear" · "byte-value lexicographic sorting order" · §3 바이트 틀 · §6 · §10 의 `2F C0 AE 2E 2F`(`rfc3629.txt`).
  - Unicode 핵심 명세 3장: D9(0 ~ 10FFFF) · D71 ~ D75 · D90 ~ D92 · C10 "shall treat ill-formed code unit sequences as an error condition"(`unicode-ch3.txt`).
  - UAX #15 §7 Design Goals "All of the transformations are idempotent"(`tr15.txt` 927 ~ 943행).
  - Java 21 `String`: "This method always replaces malformed-input and unmappable-character sequences"(`java21-String.txt`) · JEP 400 의 `COMPAT`(`jep400.txt`) · 커널 ext4 문서 "normalizing the strings to the Canonical decomposition form"(`kernel-ext4.txt` 142 ~ 155행).
  - 계산(Python): 한글 음절 11,172 · `0xFF61 − 0xD83D` = 10020 · 😀 · 𠜎 의 UTF-8 / UTF-16 · "한é" NFC 5바이트 / NFD 12바이트 · `ｶﾞ①ﬁ` → NFKC `ガ1fi`.
- 질문 · 정답: 열 모두 정리 글로 풀린다. 위의 근거 자리 하나 밖에는 문제 없음.

### 05-text-length-segmentation-and-case

본 것: `2-summary.md` 333줄 · `1-question.md` 19줄 · `3-answer.md` 88줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:132 | 사실 | "(U+1D2E … 수식용 대문자)" → "(U+1D2E … 위첨자 꼴 대문자, modifier letter)" — U+1D2E 는 수식(수학) 기호가 아니다 | UnicodeData.txt(18.0): `1D2E;MODIFIER LETTER CAPITAL B;Lm;0;L;<super> 0042;…`(`unicodedata-lines.txt` · <https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt>) | 고침 |
| 2-summary.md:286 | 문장 | "정규 사용자명 도출에 문제가 있다고 짐작했다" → "정규 사용자명을 만드는 과정에 문제가 있다고 짐작했다"(한자어 명사로 뭉친 말) | 원문: "it appeared to be a problem with how we derived a canonical username from the username the user chooses at registration"(`spotify.txt` 25행) | 고침 |
| 2-summary.md:173 ~ 188 | 구조 | 정리 글이 "실험 1 · 3 · 5 · 6"을 가리키는데 출력 발췌에는 2 · 4 · JS 만 있다. 04 와 같은 꼴 — 발췌에 더하기(원 출력 파일이 있어야 한다) | 논리 | 제안 |
| 2-summary.md:95 · 209 · 264 · 156 | 사실 | 글이 스스로 `[?]` 를 단 네 곳(DB 의 "문자" = 코드 포인트 두 곳 · Spring 의 예외 번역 · ICU4J `SpoofChecker`) — DB 를 띄우지 않았고 1차 출처로 닫지 못했다 | PostgreSQL 문서는 "n characters (not bytes)"까지만 적는다(`pg17-char.txt` 88행) | 확인하지 못함 |
| 2-summary.md:93 · 326 | 낡음 | "PostgreSQL 17" 문서를 근거로 든다. 오늘의 `current` 는 19 이고 8.3 의 같은 대목("n characters (not bytes)" · "code zero")은 그대로다 — 판을 박아 둔 인용이라 글은 그대로 | `pg-current-char.txt`("Documentation: 19: 8.3. Character Types") | 제안(그대로 둠) |

- 문장 다듬기: 1줄 — 2-summary.md:16 "각각은 맞는데 합쳐서 틀린다." → "하나하나는 맞는데 합치면 틀린다."
- 최신성: "UAX #29 (Unicode 18.0.0, rev. 49, 2026-09-01)" · "rev. 49 는 GB9c 를 고쳤다" · "UTS #39 (18.0.0, rev. 34)" — 오늘의 원문과 맞다(`tr29.txt` 6 ~ 21 · 2049 ~ 2053행 "Change Rule GB9c in UAX #29 to …" · `tr39.txt` 6 ~ 21행).
- 출처로 확인해 맞았던 것(고치지 않음)
  - Spotify 원문(Internet Archive): "Some years ago" · "within minutes the manager's account had a new playlist added and a new password" · `BIGBIRD` → `bigbird` · "X==canonical_username(X)" · "fixed as of twisted version 11.0.0" · "upgrading from python 2.4 to python 2.5" · "the account bigbird was not among the attacked accounts"(`spotify.txt`).
  - UTS #39 §5.2: "Latin and any one other Recommended script, except Cyrillic, Greek"(`tr39.txt` 963 ~ 972행).
  - Java 21 `String`: `"TITLE".toLowerCase() in a Turkish locale` · `toLowerCase(Locale.ROOT)` · `Character.toLowerCase(Character.toUpperCase(int))` · `BreakIterator` "Extended Grapheme Cluster breaks"(`java21-String.txt` · `java21-BreakIterator.txt`).
  - PostgreSQL 17 8.3 의 네 대목 · MySQL 8.0 13.3.2 의 strict 모드와 끝 공백(`pg17-char.txt` · `mysql80-char.txt`).
  - 계산(Python `unicodedata` 15.0.0): 네 개의 자 표의 여섯 줄 · `NFKC(lower(x))` 가 멱등이 아닌 코드 포인트 629개(Java 실험과 같은 수) · 옴 기호의 NFC.
- 질문 · 정답: 열 모두 정리 글로 풀리고 정답이 정리 글 · 원문과 맞는다. 문제 없음.

### 묶음 01 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK · `scripts/sync/tests` — 35 OK · `check_notes.py --all` — 869 PASS / 0 FAIL · `gen_area_readme.py --check` — 같음.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(8 · 8 · 9 · 10 · 10)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다.
- 바뀐 줄: 01 = 2 · 02 = 3 · 03 = 4(정답 1 포함) · 04 = 1 · 05 = 3 — 어느 주제도 정리 글의 2할에 한참 못 미친다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 실험 출력 · 출처 인용이 촘촘하고 앞선 점검을 이미 거쳐, 틀린 사실이 드물다. 찾은 것은 거의가 (1) 직역한 낱말이 풀이 없이 나온 곳("끈적한" · "수식용" · "전용 지원") (2) "같은 절" 같은 가리킴말이 엉뚱한 출처를 가리키는 곳 (3) 장애 절의 한 줄이 논리로 맞지 않는 곳이다.
- 정리 글이 "실험 N"으로 가리키는 출력이 발췌에 없는 꼴이 04 · 05 에서 되풀이된다(제안으로만).
- `docs.oracle.com` 은 가끔 이름 풀이에 실패한다(다시 받으면 된다) · `dev.mysql.com` 은 403 이라 Internet Archive 사본으로 · Ariane 보고서의 텍스트 사본도 인증서 오류라 Internet Archive 로 받았다.
