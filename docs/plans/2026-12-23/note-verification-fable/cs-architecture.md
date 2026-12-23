# cs/architecture — 학습 글 검증 기록

- 무엇을: `cs/architecture/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 본다. 이 영역의 주제에는 `4-study.md` 가 아직 없다.
- 어떻게: 의심되는 사실과 글이 든 출처를 1차 출처 원문으로 직접 열어 대조하고(받아 둔 원문은 저장소에 싣지 않았다 — 아래 괄호 속 파일 이름은 그 원문을 받아 둔 이름이다), 돌릴 수 있는 코드와 계산은 gcc 13.3.0 · Python 3.12.3 으로 다시 돌렸다(그 코드도 저장소에 싣지 않았다). Java 21 · Node 22 실험은 이 자리에 그 판이 없어(JDK 8 · Node 18 · Docker 금지) 다시 돌리지 못했고, 같은 값을 Python · gcc 로 계산해 맞춘 것만 적는다.
- 고친 것은 틀림 · 어긋남 · 뜻이 통하지 않는 문장 · 어색한 문장뿐이다. 절의 제목 · 질문의 번호와 수 · 파일 이름은 그대로다(주제마다 `git diff origin/main` 으로 확인). 구조에 관한 것은 제안으로만 남긴다.

## 묶음 01 (2026-12-23 · 기준 `bc4f44b`)

### 01-number-systems-twos-complement

본 것: `2-summary.md` 328줄 · `1-question.md` 17줄 · `3-answer.md` 90줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:264 | 이해 | "반대로 `max`가 `size_t`면 … `len > max`가 참이다. 이번엔 정상 경로가 엉뚱하게 막힌다." → "… 이번엔 걸러지기는 하지만, 부호를 검사해서가 아니라 −1이 가장 큰 양수로 읽혀서다." | 논리: `len = -1` 은 정상 입력이 아니다. 음수가 아닌 `len` 은 `size_t` 로 바뀌어도 값이 같아 막히지 않는다(N1570 §6.3.1.8 · §6.3.1.3 ¶1). gcc 13.3 으로 `int len=-1; size_t max=100;` 의 `len>max` = 1, `len=5` 는 0 임을 확인 | 고침 |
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

## 묶음 02 (2026-12-23 · 기준 `5c4adde` · 대조 기준 `origin/main` = `bc4f44b`)

### 06-byte-order-and-alignment

본 것: `2-summary.md` 293줄 · `1-question.md` 17줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:93 | 이해 | "투명하게 처리하지만 성능 비용이 큰 것." → "프로그램이 따로 손쓰지 않아도 알아서 처리하지만(transparently) 성능 비용이 큰 것."(직역한 낱말이 풀이 없이 나옴 — 한 번 풀어 씀) | 커널 문서 "Unaligned Memory Accesses": "Some architectures are able to perform unaligned memory accesses transparently, but there is usually a significant performance cost."(`kernel-unaligned.txt` 108 ~ 109행 · <https://docs.kernel.org/core-api/unaligned-memory-access.html>) | 고침 |
| 2-summary.md:124 | 구조 | 실험 출력 앞의 표시가 `(실험, 환경, 날짜)` 한 줄이 아니라 "환경:" 불릿이다(묶음 01 의 01 ~ 05 와 같은 꼴 · 07 · 08 도 같다) | `cs/README.md` §3 "실험" | 제안 |
| 2-summary.md:293 | 구조 | 실험 목록 끝의 "파일 위치: scratchpad `arch/01/e06/`"는 읽는 사람이 열 수 없는 자리다(07 · 08 의 같은 줄도). 지우거나 `practice/` 로 옮긴 뒤 그 자리를 가리키는 것이 맞다 | `cs/README.md` §5(cs = 지식 본문만) | 제안 |
| 2-summary.md:98 · 99(두 곳) | 사실 | 글이 스스로 `[?]` 를 단 셋(#AC 의 "켜져 있음"이 CR0.AM 과 EFLAGS.AC 두 비트라는 것 · AArch64 의 비정렬 규칙 · FEAT_LSE2) — SDM 3권과 Arm 매뉴얼 원문을 이번에도 열지 못했다(Arm 문서 사이트는 스크립트로 그려진다) | — | 확인하지 못함 |

- 문장 다듬기: 2줄 — 2-summary.md:92 "비정렬 접근을 했을 때 아키텍처마다 다르다" → "비정렬 접근을 했을 때 일어나는 일은 아키텍처마다 다르다"(주어가 빠진 문장) · 2-summary.md:191 "1/256로" → "1/256으로".
- 출처로 확인해 맞았던 것(고치지 않음)
  - 커널 문서 "Unaligned Memory Accesses": 자연 정렬의 정의 "addr % N == 0" · 네 가지 결과 · "subtle code bug that is hard to detect"(`kernel-unaligned.txt` 94 ~ 118행). "Memory alignment"(ARM): 비트 0 = 메시지 · 비트 1 = 고쳐 주기("slow … not recommended for production use") · 비트 2 = `SIGBUS`(`kernel-arm-memalign.txt` 100 ~ 116행).
  - `byteorder(3)`: "On the i386 the host byte order is Least Significant Byte first, whereas the network byte order, as used on the Internet, is Most Significant Byte first."(이 자리의 man-pages).
  - Java 21 `ByteBuffer`: "The initial order of a byte buffer is always BIG_ENDIAN." · `DataInput.readInt` 의 식 `(((a & 0xff) << 24) | …`(`java21-ByteBuffer.txt` 106행 · `java21-DataInput.txt` 431행).
  - Intel `MOV` 의 #AC(0)(비공식 사본): "If alignment checking is enabled and an unaligned memory reference is made while the current privilege level is 3."(`felix-mov.txt` 332행) · RFC 791 "APPENDIX B: Data Transmission Order"(`rfc791.txt` 2481행) · N1570 §6.2.6.1 ¶6 "the bytes of the object representation that correspond to any padding bytes take unspecified values"(`n1570.txt` 2551행) · CS:APP 2.1.3 · 3.9.3(`csapp-preface.txt`).
  - 다시 돌린 것(gcc 13.3.0 `-O2`): `__builtin_bswap32` · 손으로 쓴 교환 → `bswap %eax` · `htons` → `rol $0x8,%ax` · `memcpy(&v, p+1, 4)` → `mov 0x1(%rdi),%eax` · `-m64` 24 / 16 / 8 과 `-m32` 20 / 12 / 4(`gcc -S` 의 상수) · EFLAGS.AC 를 켠 비정렬 load 가 `SIGBUS`(종료 7), 정렬된 주소는 그대로 끝남. 계산: 0x901F = 36895 · 0.1 의 바이트열 · 길이 256 의 두 바이트열.
  - Java 실험(`Endian.java` · `KeyOrder.java`)은 Java 21 이 없어 다시 돌리지 못했고, 출력의 값을 손으로 계산해 맞춤(부호 비트 뒤집기 뒤의 순서 포함).
- 질문 · 정답: 여덟 모두 정리 글로 풀리고 정답이 정리 글 · 실험 출력과 맞는다. 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 2 · 구조 제안 2 · 확인하지 못함 3.

### 07-logic-gates-to-adder

본 것: `2-summary.md` 315줄 · `1-question.md` 19줄 · `3-answer.md` 77줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:115 | 이해 | "… 1 다른 것은, 이 입력의 캐리가 a0·b0의 AND(1단)에서 시작하고 최장 경로는 a0⊕b0을 거치는 XOR→AND→OR(3단)에서 시작하기 때문이다." → "… 1 다른 것은, 첫 캐리 c1에 닿는 길이 다르기 때문이다. 이 입력의 c1은 a0·b0의 AND→OR(2단)로 나오고, 최장 경로는 … XOR→AND→OR(3단)로 c1에 닿는다. 그 뒤로는 둘 다 비트마다 2단씩 늘어난다." — 앞 글은 1단과 3단을 견주어 차이가 2 로 읽힌다(실제 차이는 1) | 논리 + 다시 돌림: 글의 회로(`c' = OR(g, AND(p, c))`)를 같은 단위 지연 모델로 옮겨 돌리면 0xFFFF + 1 은 c1 이 t=2 · cout 이 t=32, 구조적 최장 경로는 33 | 고침 |
| 2-summary.md:282 | 이해 | "결과를 S·V(부호)로 읽느냐" → "결과를 N·V(부호 — x86 이름으로는 SF·OF)로 읽느냐" — 6절은 플래그를 C · V · Z · N 으로 불렀고 S 는 풀이 없이 여기서 처음 나온다 | 글 안의 어긋남(6절의 플래그 그림) | 고침 |
| 3-answer.md:66(질문 8) | 질문정답 | "주기를 16 단위 이하로 줄이자 12 단위에서 …" → "주기를 16 단위보다 짧게 줄이자(16 단위까지는 오답 0) 12 단위에서 …" — 정리 글 장애 1 과 08 의 실험 3 은 16 단위에서 오답 0 | 08 정리 글 96행 "주기 40·20·17·16 단위: … 0" · 다시 돌림(아래) | 고침 |
| 2-summary.md:275 | 구조 | "실험 8의 `INT32_MAX + 1 → -2147483648`"이 가리키는 출력이 발췌(212행까지)에 없다(묶음 01 의 04 · 05 와 같은 꼴) | 논리 | 제안 |
| 2-summary.md:314 · 315 | 구조 | 실험 목록의 "(2차 검토 보강)"은 글을 만든 과정의 말이고, "파일 위치: scratchpad …"는 열 수 없는 자리다 | `cs/README.md` §5 | 제안 |
| 3-answer.md:71(질문 9) | 구조 | 정답의 "모든 단계에 로깅을 켜 호스트를 찾고" · "`taskset -c 59`로 코어를 고정해 재현"은 정리 글 장애 2 에 없다. 사실은 원문과 맞다 — 정리 글의 "보이는 형태"에 한 줄을 더하면 정리 글만으로 정답 전부가 나온다 | Dixit 외: "logging was enabled across all the individual worker …" · `for x in {0..2}; do taskset -c 59 ./bitflip_repro.sh; done`(`dixit2021.txt` 204 · 248행) | 제안 |
| 2-summary.md:146 · 304 | 사실 | 글이 스스로 `[?]` 를 단 둘(실제 CPU 의 가산기 구조 · Patterson & Hennessy 부록의 장 번호) — 열 수 있는 1차 출처를 찾지 못했다 | — | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Ginosar 2011(Internet Archive 사본 — 원 주소는 이 자리에서 이어지지 않았다): "an ASIC designed for a 28-nm high-performance CMOS process" · "S = T_C − t_pCQ(FF1) − t_SETUP(FF2) − t_PD(wire)"(`ginosar2011.txt` 396 ~ 409행).
  - Dixit 외(arXiv:2102.11245): §3.1 "uncertainty in the arrival time for signals … One example of such failure is a timing path error" · §3.2 Early Life Failures · §3.3 Degradation · §3.4 End-of-Life Wear-out · "file size computation is now 0, the file was not written" · "clean system event logs and clean kernel logs" · 단일 스레드로 줄이자 "consistent for a certain subset of data values on one particular core" · "Int(1.1^53) = 0" · "Int(1.1^52) = 142" · Core 59 · §7.1 Opportunistic · §7.2 Periodic · §7.3 Production Friendly(`dixit2021.txt`).
  - Hochschild 외(HotOS 2021): "We refer to these cores as "mercurial."" · "on the order of a few mercurial cores per several thousand machines"(`hochschild2021.txt` 51 · 62행).
  - OpenJDK 21u `BigInteger.add(int[] x, int[] y)`: `(y[--yIndex] & LONG_MASK) + (sum >>> 32)`(`jdk21u-BigInteger.java` 1448행) · N1570 §6.2.5 ¶9 · §6.5 ¶5 · JLS §15.18.2(묶음 01 에서 받은 원문) · CS:APP 2.1.6 · 4.2 · 4.2.1 ~ 4.2.3 · 4.2.5 의 절 제목(`csapp-preface.txt` 171 · 296 ~ 302행).
  - 다시 돌린 것 — 글의 리플 회로를 Python 으로 옮긴 단위 지연 모델: 게이트 수 20 · 40 · 80 · 160 · 320 과 최장 경로 9 · 17 · 33 · 65 · 129 · 입력별 안정 시각 3 · 17 · 31 · 32 · 2 · 0xFFFF + 1 의 t=2 · 9 · 25 · 31 · 32 의 합 비트 — 모두 글과 같다. gcc 13.3.0 `-O2`: `add` + `seto` / `setb` · `cmp` + `setl` / `setb`.
  - Kogge–Stone 은 원 소스가 없어 다시 돌리지 못했다. 게이트 수 다섯은 "2n + 3·Σ(n − d) + n + 2" 로 세면 29 · 77 · 197 · 485 · 1157 이 나와 표와 맞는다(이 식은 표에 맞춰 본 셈이고 글의 주장은 아니다). 0xFFFF + 1 의 10 단위 · 무작위 10만 쌍의 24,986 은 읽어서만 대조(무작위 두 16비트 수의 부호 있는 넘침은 이론으로 1/4).
- 질문 · 정답: 열 모두 정리 글로 풀린다. 위의 둘(질문 8 의 경계 · 질문 9 의 좁히기 단계) 밖에는 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 3 · 확인하지 못함 2.

### 08-sequential-logic-clock

본 것: `2-summary.md` 306줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:45(질문 5) | 질문정답 | "옛 캐리(비트 0→1)가 사라지기 전에 새 전달 비트(비트 1~5)가 켜져, 짧은 캐리 펄스(글리치)가 위로 번졌다." → "… 사라지기 전에 비트 1의 전달이 새로 켜졌고, 비트 2~5의 전달은 61일 때부터 켜져 있었다. 그래서 짧은 캐리 펄스(글리치)가 비트 1에서 위로 번졌다." — 새로 켜지는 전달 비트는 비트 1 하나다 | 논리: 61 = `00111101`, 62 = `00111110` 이고 더하는 쪽이 0 이라 전달 p = 입력 비트 — 61 에서 p 는 비트 0 · 2 ~ 5, 62 에서 비트 1 ~ 5. 다시 돌림: 같은 모델(+1 을 캐리 입력으로)에서 합 출력이 `62, 61, 61, 59, 59, 55, 55, 47, 47, 31, 31, 127, 127, 63` — 글의 추적과 같다 | 고침 |
| 2-summary.md:303 · 306 | 구조 | 실험 목록의 "2차 검토에서 다시 돌려 같은 출력"은 글을 만든 과정의 말이고, "scratchpad …" 두 줄은 열 수 없는 자리다 | `cs/README.md` §5 | 제안 |
| 2-summary.md:294 · 191 · 298 | 사실 | 글이 스스로 `[?]` 를 단 Patterson & Hennessy 부록의 장 번호 · Intel Quartus 문서의 `set_max_skew`(글도 Internet Archive 사본으로 보았다고 적음) — 이번에 원문을 받지 못했다 | — | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Ginosar 2011: 도입 예화(J 우주선 — "metastability failure in a supposedly good synchronizer … turned on too many units simultaneously … overloaded the power supply") · "that was the problem that grounded the J spacecraft"(같은 입력을 두 동기화기로) · "Rate(failures) = T_W F_C F_D × e^(−S/τ)" · MTBF 식 · "τ = 10 ps, T_W = 20 ps … F_C = 1 GHz" · "2 million times/s" · "4 × 10^29 years" · "the output will most likely be either 0 or 1 … may (or may not) toggle at some later time" · "the two flip-flops should be placed near each other" · "some bits might pass through after one cycle, while others might take two cycles … a complete loss of data" · "MTBF decreases roughly linearly with the number of synchronizers. Thus, if your system uses 1,000 synchronizers …" · 그림 10(두 방향 제어 · 데이터 동기화기) · 그림 12(두 클록 FIFO) · 포인터의 Gray 부호(`ginosar2011.txt`).
  - 커널 문서 "CPU Performance Scaling": "different clock frequency and voltage configurations, often referred to as Operating Performance Points or P-states"(`kernel-cpufreq.txt`) · CS:APP 4.2.5 · 4.3 · 4.3.1 의 절 제목.
  - 계산(Python): 진입률 2×10^6 · MTBF 0.011초 · 243초 · 2.59×10^15초 · 1.34×10^37초 = 4.26×10^29년 · "1011" 감지기의 출력 `000010000100001` · 5 GHz → 0.2 ns · 800 MHz → 1.25 ns.
  - 다시 돌린 것 — 8비트 카운터를 같은 단위 지연 모델로 옮김(+1 은 캐리 입력): 주기 40 · 20 · 17 · 16 에서 오답 0, 12 에서 10(처음 #62: 62 → 127), 8 에서 46(#14: 14 → 31), 4 에서 172(#2: 2 → 7) — 글과 같다. +1 을 b0 에 넣은 모델에서도 오답 수와 처음 틀린 자리는 같고 시각별 추적만 다르다(글리치 펄스의 너비가 1) — 글의 추적은 캐리 입력 쪽 모델의 것이다.
  - SR 래치 · D 래치 / 플립플롭 파형 · FSM · Gray 열거(Java 21 · 원 스크립트)는 다시 돌리지 못했고 읽어서 대조: 동시 해제의 `11 00 11 00` · 어긋난 해제의 `01` · 상승 에지 t=10 · 30 · 50 · 70 과 D 파형의 글리치(14 ~ 16) · 하강(33) · 3 → 4 의 2진(세 비트 모두 바뀜)과 Gray(`010` → `110`).
- 질문 · 정답: 열 모두 정리 글로 풀린다. 위의 한 곳 밖에는 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### 09-isa-and-machine-code

본 것: `2-summary.md` 308줄 · `1-question.md` 18줄 · `3-answer.md` 82줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:25(질문 2) | 문장 | "대가의 교환: 가변 길이는 …" → "서로 맞바꾸는 것: 가변 길이는 …"(trade-off 를 한자어로 직역한 말 — 07 정리 글은 "맞바꾼다"로 쓴다) | 문체 | 고침 |
| 2-summary.md:91 | 구조 | 제목 "아키텍처는 18번째 바이트에 적혀 있다" — `e_machine` 은 오프셋 0x12 = 18(0 부터 센 자리)이라 1 부터 세면 19번째 바이트다. 본문은 "오프셋 0x12"로 바르게 적는다. 제목을 "오프셋 18" 꼴로 바꾸면 맞는다 | `/usr/include/elf.h` 의 `Elf64_Ehdr`(e_ident 16바이트 + e_type 2바이트 뒤) — 제목은 학습 기록이 붙는 자리라 고치지 않음 | 제안 |
| 3-answer.md:51(질문 5) | 구조 | 정답의 `tonistiigi/binfmt` · Docker Desktop VM 의 QEMU · Rosetta 설정은 정리 글에 없다. 사실은 원문과 맞다 — 정리 글 4절에 한 줄을 더하면 닫힌다 | Docker 문서: "the builder uses the QEMU that's bundled within the Docker Desktop VM" · "Use the tonistiigi/binfmt image" · 설정 문서 "Use Rosetta for x86_64/amd64 emulation on Apple Silicon"(`docker-multiplatform.txt` 472 ~ 481행 · `docker-desktop-settings.txt`) | 제안 |
| 2-summary.md:296 · 87 | 낡음 | "AAPCS64(2025Q4)" — 오늘 저장소 `main` 의 판은 2026Q3 이다. 글이 기대는 문장("thirty-one, 64-bit, general-purpose (integer) registers … labeled r0-r30" · SP)은 그대로다. 판을 박아 둔 인용이라 글은 그대로 | `aapcs64.rst` 6행 `2026Q3` · 830행 | 제안(그대로 둠) |
| 2-summary.md:81 | 사실 | 글이 스스로 `[?]` 를 단 "A64 = 고정 길이 32비트" — Arm 매뉴얼 원문을 받지 못했다(실험 출력의 명령은 모두 4바이트) | — | 확인하지 못함 |

- 문장 다듬기: 위 표의 1줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - System V AMD64 ABI "Draft Version 0.99.6": "The AMD64 architecture provides 16 general purpose 64-bit registers." · "Figure 3.4: Register Usage"(`sysv-amd64-abi-0.99.txt` 3 · 513 · 758행).
  - 커널 소스 v7.0: `fs/exec.c` 의 `search_binary_handler` 와 `list_for_each_entry(fmt, &formats, lh)` · `fs/binfmt_elf.c` 의 `e_type != ET_EXEC && … != ET_DYN` 과 `elf_check_arch` · `fs/binfmt_misc.c` 의 `insert_binfmt(&misc_format)` · `binfmt_elf` · `binfmt_script` 의 `register_binfmt` · `include/linux/binfmts.h` 의 "adds a new binfmt at the top of the list" · `arch/x86/kernel/traps.c` 의 `"%s[%d] %s%s ip:%lx sp:%lx error:%lx"`(`show_unhandled_signals` · `printk_ratelimit`)와 `"invalid opcode"` → `SIGILL`(`linux-v7.0-*`).
  - `execve(2)`: "An executable is not in a recognized format, is for the wrong architecture, or has some other format error" · `elf.h` 의 `EM_X86_64 62` · `EM_AARCH64 183`.
  - Docker 문서 Multi-platform builds: "share the host kernel" · "can't run a linux/amd64 container on an arm64 host (without using emulation)" · "manifest list" · "Emulation with QEMU can be much slower than native builds, especially for compute-heavy tasks like compilation and compression or decompression. Use multiple native nodes or cross-compilation instead, if possible."(`docker-multiplatform.txt` 423 ~ 472행) — 글이 따옴표로 옮긴 대목이 오늘도 같다.
  - Apple 문서(문서 JSON 으로 받음): "translated apps launch or run more slowly at times" · "doesn't support running AVX512 vector instructions"(`apple-rosetta.json`) · Kubernetes: "The Kubelet populates this with runtime.GOARCH as defined by Go."(`k8s-labels.txt` 1035행) · OpenJDK 21u `os_linux.cpp`: `" (Possible cause: can't load %s .so on a %s platform)"` · `"AMD 64"` · `"AARCH64"`(1694 · 1714 · 1791행) · CS:APP 3.2 · 3.4.1.
  - 다시 돌린 것(gcc 13.3.0 `-O2` · clang 18 `--target=aarch64-linux-gnu -O2`): `add` · `add_mem` · `big` 의 두 ISA 바이트가 글과 글자까지 같다 · `20 00` 을 x86-64 로 풀면 `and %al,(%rax)` · `gcc -Q --help=common` 의 `-fcf-protection=full` · `ld.so --help` 의 v2 · v3 `(supported, searched)` 와 v4 는 표시 없음.
  - Docker 실행 · Java 21 실험(`exec format error` · exit 255 · `UnsatisfiedLinkError` · `UseAVX`)은 다시 돌리지 못했다(Docker 금지 · Java 21 없음) — 메시지의 꼴만 소스와 대조.
- 질문 · 정답: 아홉 모두 정리 글로 풀린다(질문 5 의 덧붙은 사실은 위 제안). 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0(제안 1) · 이해 0 · 문장 1 · 구조 제안 2 · 확인하지 못함 1.

### 10-calling-convention-and-stack-frame

본 것: `2-summary.md` 313줄 · `1-question.md` 18줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:199 | 문장 | "그래서 지역 배열을 넘친 길이가 충분하면 자기 프레임의 반환 주소까지 덮인다." → "그래서 지역 배열의 끝을 넘겨 쓴 길이가 충분히 길면 …"(무엇이 넘치는지 읽히지 않는 말) | 문체 | 고침 |
| 2-summary.md:166 · 189 · 3-answer.md:67 | 구조 | "집필 때 실행과 점검 재실행(행마다 3회)을 합친 범위" · "점검 재실행에서는 9,081·3,372" — 글을 만든 과정의 말이 실험의 조건 설명에 섞여 있다. "두 번의 측정 묶음" 꼴로 바꾸면 과정의 말 없이 같은 뜻이다(정답에도 같은 말이 있어 함께 바꿔야 한다) | `cs/README.md` §5 | 제안 |
| 2-summary.md:53 · 302 | 낡음 | "AAPCS64(2025Q4)" — 오늘의 판은 2026Q3. 글이 따옴표로 옮긴 대목("at any point at which memory is accessed via SP" · "SP mod 16 = 0" · "frame record of two 64-bit values" · "x[NGRN] and x[NGRN+1]")과 "Registers r19-r29 and SP are Callee-saved"는 그대로다 | `aapcs64.rst` 6 · 873 · 1214 ~ 1228 · 2051행 | 제안(그대로 둠) |
| 2-summary.md:53 · 150 | 사실 | 글이 스스로 `[?]` 를 단 둘(지금의 리눅스 gcc 32비트 코드가 16바이트 정렬을 쓴다 · gdb 가 `.eh_frame` 으로 되감는다) — 개정판 i386 psABI 와 GDB 문서를 이번에 열지 않았다 | — | 확인하지 못함 |

- 문장 다듬기: 위 표의 1줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - System V AMD64 ABI 0.99.6: "Figure 3.3: Stack Frame with Base Pointer" · "the value (%rsp + 8) is always a multiple of 16" · "red zone" · "leaf functions may use this area for their entire stack frame" · A.2.2 "The Linux kernel does not honor the red zone … with the option -mno-red-zone" · `__int128` 의 INTEGER 분류(`sysv-amd64-abi-0.99.txt` 547 ~ 578 · 640 · 4590행).
  - i386 ABI 4판: "Registers %ebp, %ebx, %edi, %esi, and %esp "belong" to the calling function" · "requires that the stack be aligned on a word boundary" · "Argument words are pushed onto the stack in reverse order"(`abi386-4.txt` 1849 · 1866 · 1878행).
  - OpenJDK 21u: `globals_linux_x86.hpp` 의 `ThreadStackSize 1024` · `globals_linux_aarch64.hpp` 의 `ThreadStackSize 2040` 과 주석 "we set them to 2 pages less than 2MB" · `java` 도구 문서 "Linux/x64: 1024 KB" · "Linux/Aarch64: 2048 KB" · `Thread` Javadoc "may have no effect whatsoever" · `pthread_create(3)` 의 `RLIMIT_STACK` 대목 · CS:APP 3.7 · 3.7.1 · 3.7.6 · 3.10.3.
  - 다시 돌린 것(gcc 13.3.0 `-fno-inline -fcf-protection=none` · clang 18): `-O0` `adder`(인자를 `-0x14` ~ `-0x1c(%rbp)` 에 · `sub` 없음) · `-O2` `adder` 의 `lea` + `imul` · `-O2` `caller` 의 `push $0x7` … `pop %rdx` 와 `sum7` 의 `add 0x8(%rsp),%r9d` · `-O0` `caller` 의 `mov %eax,%ebx` · `-m32 -O0` 의 `push $0x2` → `$0x14` → `$0xa` 와 `add $0xc,%esp` · `add $0x1c,%esp` · ARM64 `-O0` `caller` — 글과 같다. `gcc -Q --help=common -O2` 의 `-fomit-frame-pointer [enabled]` · `dpkg-buildflags --get CFLAGS` 의 두 플래그.
  - 재귀 깊이: 원 `recurse.c` 가 없어 글의 발췌로 다시 지은 판을 돌렸다 — `-O1` · PAD 0 에서 261,887(글의 범위 안) · 16 MiB 에서 524,136(글의 범위에서 26 밖 — 다시 지은 판이라 프레임의 짜임이 다르다) · PAD 1000 은 프레임이 달라(1,040 B) 수가 다르고 자릿수만 맞는다. 계산: 8 MiB ÷ 32 · 48 · 1,056 · 1,072 = 262,144 · 174,762 · 7,943 · 7,825 · 262,144 ÷ 7,943 ≈ 33.
  - `fpwalk.c` · `Deep.java` 의 출력은 다시 돌리지 못했다(읽어서 대조).
- 질문 · 정답: 아홉 모두 정리 글로 풀리고 정답이 정리 글 · 다시 돌린 디스어셈블과 맞는다. 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0(제안 1) · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 2.

### 묶음 02 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK · `scripts/sync/tests` — 35 OK · `check_notes.py --all` — 869 PASS / 0 FAIL · `gen_area_readme.py --check` — 같음.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(8 · 10 · 10 · 9 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다. 질문 글(`1-question.md`)은 한 줄도 고치지 않았다.
- 바뀐 줄: 06 = 3 · 07 = 3(정답 1 포함) · 08 = 1(정답) · 09 = 1(정답) · 10 = 1 — 어느 주제도 정리 글의 2할에 한참 못 미친다.
- 묶음의 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 3 · 문장 4 · 제안 11(구조 9 · 낡음을 그대로 둠 2) · 확인하지 못함 10.

### 다음 묶음이 알아야 할 것(묶음 02 뒤)

- 06 ~ 10 에서도 틀린 사실은 나오지 않았다. 찾은 것은 (1) 실험의 수를 풀이하는 문장이 수와 맞지 않는 곳(07 의 "1단 대 3단" · 08 정답의 "비트 1~5") (2) 정답과 정리 글의 경계 값이 한 끗 어긋난 곳("16 단위 이하") (3) 앞 절과 다른 이름으로 불린 플래그다. 실험의 수는 거의 다 맞으니, 수 옆의 풀이 문장을 작은 스크립트로 따로 따져 보는 쪽이 얻는 것이 많다.
- 단위 지연 회로 실험(07 · 08)은 글의 식만으로 Python 에 옮겨 다시 돌릴 수 있다. 08 의 카운터는 +1 을 캐리 입력으로 넣은 모델이다(b0 에 넣으면 추적의 글리치 너비가 달라진다).
- 실험 목록에 "2차 검토" · "점검 재실행" 같은 과정의 말과 "scratchpad …" 자리가 되풀이된다(06 ~ 08 · 10) — 제안으로만 남겼다. 영역을 한꺼번에 정리할 거리다.
- 글이 스스로 단 `[?]` 가운데 Arm 매뉴얼 · Intel SDM 3권에 기대는 것은 이 자리에서 원문을 받지 못한다(스크립트로 그리는 사이트 · 큰 PDF). AAPCS64 는 GitHub 의 rst 원문으로 받을 수 있고 오늘의 판은 2026Q3 이다.
- `webee.technion.ac.il` 은 이어지지 않아 Internet Archive 사본으로 받았다 · Apple 개발자 문서는 `…/tutorials/data/documentation/….json` 으로 본문이 온다 · `raw.githubusercontent.com` 이 429 를 내면 `gh api …/contents/<경로>?ref=<태그>` 에 `Accept: application/vnd.github.raw` 로 받는다.
