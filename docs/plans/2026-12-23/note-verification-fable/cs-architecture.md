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

## 묶음 03 (2026-12-23 · 기준 `9441238`)

### 11-memory-hierarchy-and-locality

본 것: `2-summary.md` 304줄 · `1-question.md` 19줄 · `3-answer.md` 62줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:11 | 이해 | 머리 그림의 "256MB 무작위 사슬 ~170~195 사이클" → "~182~195 사이클" — 실험 1 표의 256MB 행(P코어)은 182~195 다(170 근처는 64MB 행의 168~176) | 글 안의 어긋남(같은 글 110행 · 정답 4 의 "약 182~195사이클") | 고침 |
| 3-answer.md:7(질문 1) | 질문정답 | "약 170~195사이클(약 200ns, …)" → "약 182~195사이클(220~233ns, …)" | 정리 글 실험 1 표의 256MB 행 "220~233 ns ≈ 182~195" | 고침 |
| 3-answer.md:23(질문 3) | 질문정답 | "8MB 이후 145~195사이클" → "8MB 이후 135~195사이클" | 정리 글 실험 1 표의 8MB 행 "≈ 135~152" | 고침 |
| 2-summary.md:97 · 112 · 132 · 160 · 301 | 구조 | "사실 점검 재실행 1회 포함" · "E코어 재실행(cpu18, 사실 점검)" — 글을 만든 과정의 말이 실험 조건에 섞여 있다(묶음 02 의 07 · 08 · 10 과 같은 꼴). "따로 한 번 더 돌린 것 포함" 꼴이면 과정의 말 없이 같은 뜻이다 | `cs/README.md` §5 | 제안 |
| 2-summary.md:67 (13 의 88 · 93행 · 14 의 30행 · 15 의 194 · 236 · 243행도) | 구조 | "⚠ 칸의 두 증상" — "⚠ 칸"은 이 글 밖(주제 목록의 표)의 칸이라 이 글만 읽는 사람은 무엇을 가리키는지 알 수 없다. 처음 나올 때 "주제 목록 표의 ⚠(장애 증상) 칸"처럼 한 번 풀어 쓰면 닫힌다(영역을 한꺼번에 정리할 거리) | 논리 | 제안 |
| 3-answer.md:29 · 51(질문 4 · 8) | 구조 | 정답의 "(9.7ns)"와 `HashMap$Node` 는 정리 글에 없다(정리 글은 순차 사슬을 "약 8 사이클"로만, 히스토그램 예를 `Long·Integer, LinkedList$Node` 로 적는다). 정리 글에 한 낱말씩 더하면 닫힌다 | 논리 | 제안 |
| 2-summary.md:173 | 사실 | 글이 스스로 `[?]` 를 단 "`Integer` 객체당 16B" — JOL 을 돌릴 Java 21 이 이 자리에 없다 | — | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Drepper 2007: "3.3.2 Measurements of Cache Effects" · 그림 3.10 "Sequential Read Access, NPAD=0" · 3.11 "Sequential Read for Several Sizes" · 3.15 "Sequential vs Random Read, NPAD=0" · "6.3.1 Hardware Prefetching"의 "With contemporary hardware, strides are recognized as well" · "Currently prefetch units do not recognize non-linear access patterns"(`drepper-cpumemory-flow.txt` 7195 · 7234행).
  - Intel "Data Dependent Prefetcher"(Internet Archive 사본 — 글이 적은 대로 원 주소 대신): "preventing recursive dereferencing (meaning the DDP will not use the contents of dereferenced memory addresses for further prefetches)"(`intel-ddp-wayback.txt` 88 · 99행).
  - 커널 문서 "Concepts overview": "Whenever a file is read, the data is put into the page cache" · "The read accesses will result in creation of a page table entry that references a special physical page filled with zeroes"(`kernel-mm-concepts.txt` 174 ~ 190행) · CS:APP 6.1 · 6.2 · 6.3 · 6.5 · 6.6.1 · 6.6.2 의 절 제목(`csapp-preface.txt` 378 ~ 408행).
  - 이 호스트에서 다시 읽은 것(같은 기계): `lscpu -C` 의 L1d 48K 12-way 64집합 · L2 2048집합 10-way · L3 30M 12-way · E코어 L2 2048K 16-way `16-19` 공유 · `taskset -c 2 getconf LEVEL1_DCACHE_SIZE` = 49152 · `-c 18` = 32768 · THP `madvise`.
  - 다시 돌린 것(글의 발췌로 다시 지은 `chase.c` · gcc 13.3.0 `-O2` · 클록 약 0.87GHz): P코어 16KB 4.9 · 40KB 5.1 · 64KB 14.6 · 2MB 53 · 256MB 169 사이클, 256MB 순차 7.8 사이클, E코어 32KB 2.8 → 40KB 19.0 사이클 — 꺾이는 자리와 자릿수가 글과 같다(큰 크기의 값은 글의 범위보다 조금 낮게 나왔다 — 다시 지은 판 · 한 번 돌림).
  - 계산: 64B ÷ 4B = 16 · 8MB ÷ 4KB = 2048 · 열/행 비 · `int[]` 대비 배수(11 ~ 12 · 35 ~ 40) · 무작위/순차 20배 남짓 · L1 대비 30배 남짓.
  - 실험 2(`rowcol.c`)는 다시 돌리지 않았고 표의 수와 풀이 문장을 서로 대조했다. 실험 3(Java 21)은 다시 돌리지 못했다.
- 질문 · 정답: 열 모두 정리 글로 풀린다. 위의 둘(질문 1 · 3 의 수) 밖에는 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 3 · 확인하지 못함 1.

### 12-cache-organization

본 것: `2-summary.md` 316줄 · `1-question.md` 19줄 · `3-answer.md` 73줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:97 | 사실 | "(Drepper §6.3.1: 일정 stride도 프리페치 대상)" → "(Drepper §6.3.1: 일정 stride도 프리페치 대상. 다만 같은 절은 그때의 하드웨어 프리페처가 페이지 경계를 넘지 못한다고도 적는다 — 4096B 간격은 라인마다 페이지가 달라, 이 문서의 서술만으로는 이 가설이 서지 않는다)" — 근거의 한 줄 요약이 원문보다 넓었다 | Drepper §6.3.1: "The drawbacks, as just described, are that the access patterns must be trivial and that prefetching cannot happen across page boundaries." · §3.3.2: "a limitation of hardware prefetching: it cannot cross page boundaries"(`drepper-cpumemory-flow.txt` 7261 · 2510행 · <https://people.freebsd.org/~lstewart/articles/cpumemory.pdf>) | 고침 |
| 2-summary.md:310 | 사실 | "(저자 PDF로 확인, 학회명 RAID 2015는 PDF 본문에 표기 없음 [?])" → "(저자 PDF로 확인. PDF 본문에는 학회명이 없고, DOI 10.1007/978-3-319-26362-5_3의 등록 정보가 실린 곳을 『Research in Attacks, Intrusions, and Defenses』(RAID) 2015, LNCS로 적는다)" | Crossref 에 등록된 DOI 정보: container-title "Lecture Notes in Computer Science" · "Research in Attacks, Intrusions, and Defenses" · 2015 · 48 ~ 65쪽(`crossref-maurice-raid15.json` · <https://api.crossref.org/works/10.1007/978-3-319-26362-5_3>) | 고침 |
| 2-summary.md:269 | 이해 | "크기는 2.4%밖에 안 늘었다." → "한 변은 2.4%(원소 수로는 약 4.9%)밖에 안 늘었다." — 1000×1000 → 1024×1024 에서 2.4% 는 한 변의 비율이다 | 계산: 1024 ÷ 1000 = 1.024 · 1024² ÷ 1000² = 1.0486 | 고침 |
| 1-question.md:8(질문 4) | 구조 | "3번 실험의 64개 라인" — 질문 3 의 실험(정리 글의 실험 1)을 뜻하는데, 정리 글에는 "실험 3"(false sharing)이 따로 있어 헷갈린다. "64개 라인(4KB어치)"로 가려지기는 해 질문은 고치지 않았다. "3번 질문의 실험"으로 바꾸면 분명하다 | 논리(불변식 2 — 질문은 틀렸을 때만) | 제안 |
| 2-summary.md:101 · 201 · 315 | 구조 | "1번은 사실 점검 재실행" 꼴의 과정의 말(11 과 같음) · 24 · 183행의 "⚠ 칸" | `cs/README.md` §5 | 제안 |
| 2-summary.md:78 · 97 · 140 · 150 · 187 · 285 | 사실 | 글이 스스로 `[?]` 를 단 여섯(CS:APP 6.4.5 의 본문 · Intel 이 이 CPU 에 쓰는 교체 정책 · L2 의 단순 비트 인덱싱 가정 · Raptor Lake 의 L3 해시 · 저장 버퍼 전달로 본 풀이 · JLS 가 필드 순서를 메모리 순서로 보장하지 않는다) — 열 수 있는 1차 출처가 없거나(공개되지 않은 설계) 책 본문이다 | — | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Drepper 2007: §3.3.1 의 그림 3.5 "Fully Associative" · 3.6 "Direct-Mapped" · 3.7 "Set-Associative Cache Schematics" · 표 3.1 · "it only works well if the addresses used by the program are evenly distributed with respect to the bits used for the direct mapping" · §3.3.3 "Write-back caches have the chance to be significantly better performing, which is why most memory in a system with a decent processor is cached this way" · §3.3.4 "The data sent to the second processor is also received and processed by the memory controller which stores the content in memory" · §3.3.5 "Most caches evict the Least Recently Used (LRU) element first … maintaining the LRU list becomes more and more expensive and we might see different strategies adopted" · "If the cache is using physical address tags there is no way to find out how the virtual addresses correlate with the cache sets" · §6.4.1 "The machine has four P4 processors" · "390%, 734%, and 1,147% respectively" · 그림 6.11 "single processor, quad core machine (Intel Core 2 QX 6700). Even with this processor's two separate L2s … it does not increase with the number of cores"(`drepper-cpumemory-flow.txt`).
  - Wikipedia "Pseudo-LRU"(원문 위키텍스트): "with A, C, B, D cache lines, if the access pattern was: C, B, D, A, on an eviction, B would be chosen instead of C. This is because both A and C are in the same half …" — 글의 두 배치((A, C \| B, D)는 B · (A, B \| C, D)는 C)를 손으로 따라가도 같다.
  - Maurice 외: 초록의 "Sandy Bridge, Ivy Bridge and Haswell micro-architectures" · §2.1 "Contrary to the slices, the sets are directly addressed." · 그림 2(`maurice-raid15.txt` 29 · 168 · 201행).
  - OpenJDK 21u(`jdk-21.0.12-ga`): `HashMap.hash` 주석 "Because the table uses power-of-two masking, sets of hashes that vary only in bits above the current mask will always collide." · `Striped64` 의 `@jdk.internal.vm.annotation.Contended static final class Cell` · `globals.hpp` 의 `ContendedPaddingWidth, 128` · `EnableContended, true` · `RestrictContended, true`("Restrict @Contended to trusted classes").
  - 다시 돌린 것(gcc 13.3.0 `-O2` · cpu2): 글의 발췌로 다시 지은 `stride.c` — stride 4096 에서 K=12 6.0ns → K=13 11.5ns → K=14 13.1ns · K=64 11.5ns, stride 4160 은 K=13 · 64 모두 약 6ns(12 까지 히트 · 13 에서 꺾임은 글과 같고, K=13 의 값은 글의 9.3 ~ 9.9ns 보다 조금 높게 나왔다 — 다시 지은 판 · 한 번 돌림). `__atomic_fetch_add` → `lock addq $0x1,(%rdi)`.
  - 계산: 48KB ÷ (12 × 64B) = 64 · L2 2048집합 = 인덱스 11비트(6 ~ 16) · 4096B 간격이면 비트 12 ~ 16 의 32집합 × 10칸 = 320 · 4160B 간격이면 L1 은 집합마다 16개 · L2 는 1024개가 모두 다른 집합(65·i mod 2048) · TwoC 의 280 − 144 = 136.
  - 실험 2 · 3(코어 쌍 넷) · 4(Java 21)는 다시 돌리지 않았고 표와 풀이 문장을 대조했다.
- 질문 · 정답: 열 모두 정리 글로 풀리고 정답이 정리 글과 맞는다(질문 7 의 "3~5배(E코어 쌍은 최대 약 6배)"는 정리 글의 "3~6배"와 같은 범위다). 질문 4 의 가리킴말은 위 제안.
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 6.

### 13-latency-numbers

본 것: `2-summary.md` 246줄 · `1-question.md` 19줄 · `3-answer.md` 61줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:35 · 55 · 238 | 낡음 | gist 의 제목을 따옴표로 옮긴 세 곳 "Latency Comparison Numbers (~2012)" → "Latency Comparison Numbers (~2012 except when noted)" · 55행 `제목에 "~2012"를 달고` → `제목에 "~2012 except when noted"를 달고`, 같은 줄의 "LLM 토큰 생성 같은 줄이 덧붙어 있다"에 `"(2026)" 표시와 함께` 와 "(위 막대에는 2012년 무렵의 줄만 옮겼다)"를 더함 | 오늘의 gist: 첫 줄 "Latency Comparison Numbers (~2012 except when noted)" · "Local LLM, generate 1 token 15,000,000 ns … Small model on consumer GPU (2026)" 들 · "By Jeff Dean: https://x.com/JeffDean" · "Originally by Peter Norvig: http://norvig.com/21-days.html#answers"(`jboner-gist.txt` 70 ~ 103행 · <https://gist.github.com/jboner/2841832>) | 고침 |
| 2-summary.md:83 | 이해 | "(11번 실험 2의 행 우선 합: 원소당 1.2~1.5 ns)" → "… 1.1~1.5 ns" | 11 정리 글 146행 "원소당 약 1.1~1.5ns" · 실험 2 표(4000 · 4096 의 1.1 ~) | 고침 |
| 2-summary.md:143 | 이해 | 실험 2 출력 옆 풀이 "← 왕복 1회 ≈ 60~142 µs" → "≈ 59~142 µs" | 같은 줄의 "59~142 ms" ÷ 1000번 | 고침 |
| 2-summary.md:163 | 이해 | "주문 목록 API가 주문 100건마다 고객 조회 1번(… 0.5ms 가정, 예시) → 50ms" → "주문 100건 각각에 고객 조회 1번" — 앞 글은 "100건에 한 번"으로 읽혀 50ms 가 나오지 않는다 | 계산: 100 × 0.5ms = 50ms | 고침 |
| 2-summary.md:75 · 140 · 244 | 구조 | "5회 중 2회는 사실 점검 재실행" 꼴의 과정의 말(11 과 같음) | `cs/README.md` §5 | 제안 |
| 2-summary.md:114 · 241 | 사실 | 글이 스스로 `[?]` 를 단 "Hennessy·Patterson 부록 B" — 책 본문을 열 수 없다 | — | 확인하지 못함 |

- 문장 다듬기: 0줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - gist 의 2012 무렵 열네 줄(0.5ns · 5 · 7 · 25 · 100ns · 3µs · 10µs · 150µs · 250µs · 500µs · 1ms · 10ms · 20ms · 150ms)이 글의 막대와 같다.
  - Norvig "Teach Yourself Programming in Ten Years": "Approximate timing for various operations on a typical PC" · "fetch from L1 cache memory 0.5 nanosec" · "branch misprediction 5" · "fetch from L2 cache memory 7" · "Mutex lock/unlock 25" · "fetch from main memory 100" · "send 2K bytes over 1Gbps network 20,000 nanosec" · "fetch from new disk location (seek) 8,000,000 nanosec"(`norvig-21-days.txt` 187 ~ 198행).
  - `ss(8)`: "rtt:<rtt>/<rttvar> rtt is the average round trip time, rttvar is the mean deviation of rtt, their units are millisecond"(이 자리의 man-pages) · CS:APP 6.1 · 6.4.7 의 절 제목 · Drepper "6.3 Prefetching".
  - 계산: AMAT 7.25 · 9.5(31% 증가) · 0.15ms → 0.35ms(2.3배) · 500µs ÷ 1ns = 50만 · ÷ 100ns = 5천 · 루프백 ÷ DRAM = 146 ~ 190배 · 10만 × 2.6 ~ 2.9ms = 4.3 ~ 4.8분 · 미스율 1% 를 경계로 한 p99 의 풀이.
  - 다른 주제를 옮긴 수: L1 · L2 · DRAM 행은 11 의 실험 1 표와 같고, `os/02-system-calls` 의 `getppid` 는 "~109 ns"다.
  - 실험 1(`lat.c`)은 원 소스가 없어 다시 돌리지 않았고, 실험 2(Java 21 · Docker)는 다시 돌리지 못했다.
- 질문 · 정답: 열 모두 정리 글로 풀리고 정답의 수가 정리 글과 같다. 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 14-cache-coherence-and-memory-ordering

본 것: `2-summary.md` 348줄 · `1-question.md` 19줄 · `3-answer.md` 84줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:193 | 이해 | "(12번 실험 3: 같은 라인 원자적 증가 3~5배)" → "… 3~6배" | 12 정리 글 24 · 183 · 264행 "3~6배"(표의 1437~2341 ÷ 390~498 · 1708~2457 ÷ 412~472) | 고침 |
| 2-summary.md:67 | 문장 | "순차적으로 끼워 넣으면 r0 == 0 && r1 == 0 은 불가능해 보인다" → "각 스레드 안의 순서는 지킨 채 두 스레드의 명령을 어떤 순서로 한 줄에 섞어 세워도 r0 == 0 && r1 == 0 은 불가능해 보인다"(무엇을 어디에 끼우는지 읽히지 않는 말. 처음 고친 글 "두 스레드의 명령을 어떤 순서로 …"는 "순차적으로"가 품던 "스레드마다 프로그램 순서를 지킨다"는 조건을 떨어뜨려, 문자 그대로면 r0 = y · r1 = x 를 먼저 세워 0 · 0 이 나온다 — 교차 대조에서 조건을 되살림) | 문체 | 고침 |
| 2-summary.md:114 | 구조 | "아키텍처별 (Cookbook 표)"의 x86 CAS 칸 `lock cmpxchg` — Cookbook 의 칸은 "CAS: cmpxchg"다(`lock` 접두는 아래 `objdump` 가 보여 준다). 근거 목록(336행)은 "CAS = cmpxchg"로 바르게 적는다. 표를 원문대로 두고 싶으면 `cmpxchg` 로 | Cookbook 표의 x86 행: "no-op · no-op · no-op · mfence or cpuid or locked insn · yes · CAS: cmpxchg · xchg, locked insn · full"(`jsr133-cookbook.txt` 514 ~ 545행) | 제안 |
| 2-summary.md:244 | 구조 | DCL 을 고치는 법 한 불릿에 조건 넷(volatile · JDK4 이하 · 불변 객체와 `this` 유출 · 한 번만 읽기)이 이어져 있다. 하위 불릿 넷으로 나누면 읽힌다(뜻은 그대로) | 논리 | 제안 |
| 2-summary.md:96 · 101 · 152 · 197 · 344 | 구조 | 같은 코어의 하드웨어 스레드 쌍에서 0회 — 글은 "관찰일 뿐 보장으로 읽지 않는다"고 바르게 한정한다. 이번에 다시 지은 판에서는 같은 쌍(cpu2 · cpu3)에서도 나왔으니(아래) 그 한정을 "출발을 맞추는 방식에 따라 나올 수 있다"로 굳혀도 된다 · "2번째는 사실 점검 재실행" 꼴의 과정의 말 | 다시 돌림(아래) · `cs/README.md` §5 | 제안 |
| 2-summary.md:58 · 341 | 사실 | 글이 스스로 `[?]` 를 단 둘(실제 CPU 가 MESIF · MOESI 같은 변형을 쓴다 · Sorin 외의 책) — 1차 출처를 열지 못했다 | — | 확인하지 못함 |

- 문장 다듬기: 위 표의 1줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Drepper 2007 §3.3.3 "Caches are supposed to be coherent and this coherency is supposed to be completely transparent for the userlevel code" · §3.3.4 그림 3.18 "MESI Protocol Transitions" · "There are two situations when RFO messages are necessary: A thread is migrated from one processor to another … A cache line is truly needed in two different processors" · "A MESI transition cannot happen until it is clear that all the processors in the system have had a chance to reply to the message" · "the E→M transition is much faster than the S→M transition" · "6.4.2 Atomicity Optimizations".
  - Sewell 외("Final version of CACM Research Highlights paper, May 17, 2010"): SB 예의 "Allowed Final State: Proc 0:EAX=0 ∧ Proc 1:EBX=0" · "each processor effectively has a FIFO buffer of pending memory writes" · "An MFENCE instruction flushes the store buffer of that thread"(`sewell-cacm.txt` 33 ~ 36 · 315행).
  - JSR-133 Cookbook: x86 "current specs are nearly identical to TSO" · arm "Version 7+" · 표의 arm 행 "dmb (see below) · dmb (see below) · dmb-st · dmb · LL/SC: ldrex/strex" · "StoreLoad barriers are needed on nearly all recent multiprocessors, and are usually the most expensive kind" · Notes 의 "StoreStore barriers ("sfence") are needed with WriteCombining (WC) caching mode" · "require LoadLoad "lfence" only only in connection with these streaming instructions" · "Last modified: Tue Mar 22 07:11:36 EDT 2011"(`jsr133-cookbook.txt`).
  - JSR-133 FAQ: "They must also ensure that after they are written, they are flushed out of the cache to main memory"(`jsr133-faq.txt` 393행) · DCL 선언문: 서명한 사람들(Bacon · Bloch · … · Lea · Pugh) · "the processor or the memory system may reorder those writes" · "When run on a system using the Symantec JIT, it doesn't work" · "Under the new Java Memory Model" · "As of JDK5 …" · "Double-Checked Locking Immutable Objects"(`dcl-declaration.txt`).
  - JLS SE21: §17.3 의 `while (!this.done) Thread.sleep(1000);` 과 "The compiler is free to read the field this.done just once" · 표 17.4-B 와 "r2 == 2 and r1 == 1" · §17.4.4 의 synchronizes-with 목록(모니터 · volatile · 스레드 시작 · 기본값 쓰기 · 종료 감지 · 인터럽트) · §17.4.5 "a happens-before edge from the end of a constructor of an object to the start of a finalizer" · §17.5 "do not write a reference to the object being constructed in a place where another thread can see it before the object's constructor is finished" · §12.4.2 "initialization lock LC"(`jls21-17.txt` · `jls21-12.txt`).
  - OpenJDK 21u(`jdk-21.0.12-ga`) `assembler_x86.cpp` `Assembler::membar`: "We only have to handle StoreLoad" · "much faster than the alternative of using cpuid instruction. We use here a locked add [esp-C],0."(233 ~ 237행) · CS:APP 12.4.1 · 12.5 의 절 제목.
  - 다시 돌린 것(gcc 13.3.0 `-O2`): `atomic_store(release)` → `mov` · `atomic_store`(seq_cst) → `xchg` · `atomic_load(acquire)` → `mov` · `atomic_fetch_add` → `lock xadd` · `atomic_compare_exchange_strong` → `lock cmpxchg` · `atomic_thread_fence(seq_cst)` → `lock orq $0x0,(%rsp)` · `atomic_signal_fence` → 명령 없음 — 글과 같다.
  - SB 리트머스: 원 `sb.c` 가 없어 글의 발췌로 다시 지었다(두 스레드를 회마다 깃발 변수로 출발시키는 판). cpu2 · cpu4 에서 컴파일러 펜스만이면 200만 회 가운데 14만 ~ 28만 회, seq_cst 펜스면 0회(2번) — "펜스 없이는 나오고 펜스를 넣으면 0"이 글과 같다. 빈도는 출발을 맞추는 방식이 달라 글의 9 ~ 4905 와 견줄 수 없다. 같은 판을 cpu2 · cpu3(같은 코어)에서 돌리면 63만 회가 나왔다 — 글의 "0회는 관찰일 뿐 보장으로 읽지 않는다"는 한정이 옳다.
  - 계산: 2천만 − 19,578,627 = 421,373 · − 15,928,396 = 4,071,604 · − 19,995,088 = 4,912 · 4905 ÷ 9 ≈ 545배.
  - 다른 글을 가리킨 곳: `languages/java/syntax/33` 의 (3)에 `-Xint` 와 "17 · 21 · 25 세 JDK 에서 같았다"가, (1)에 `int++` 이 더 자주 맞은 풀이가 있다.
  - Java 실험 둘 · `javap -c` 는 다시 돌리지 못했다(Java 21 없음).
- 질문 · 정답: 열 모두 정리 글로 풀리고 정답이 정리 글 · 출처와 맞는다. 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 3 · 확인하지 못함 2.

### 15-io-devices-interrupts-dma

본 것: `2-summary.md` 303줄 · `1-question.md` 18줄 · `3-answer.md` 66줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:38(질문 5) | 이해 | "드라이버: 완료 칸을 꺼내 sk_buff로 올림" → "… 커널의 패킷 구조체(sk_buff)로 올림" — `sk_buff` 는 정리 글에 없고 풀이 없이 나온다 | 논리(정리 글 137행은 "완료 칸을 꺼내 처리"로만 적는다) | 고침 |
| 2-summary.md:12 | 문장 | "이것이 없으면 CPU는 장치를 기다리느라 …" → "인터럽트와 DMA가 없으면 CPU는 …" — "이것"이 가리킬 말이 앞에 없다(바로 앞은 "두 가지 질문"이다) | 문체 | 고침 |
| 3-answer.md:22 · 59(질문 3 · 8) | 구조 | 정답의 poll p99 "4.0~22.6µs"의 4.0 과 `softnet_stat` 의 `dropped` 는 정리 글에 없다(정리 글의 범위 줄은 poll 의 p99 를 적지 않고, `softnet_stat` 은 `time_squeeze` 만 든다). 정리 글의 범위 줄과 확인 표에 하나씩 더하면 닫힌다 | 논리 | 제안 |
| 2-summary.md:165 · 194 · 236 · 243 | 구조 | "점검 재실행(1회)"의 과정의 말 · "⚠" 칸을 가리키는 말(11 의 제안과 같음) | `cs/README.md` §5 | 제안 |

- 문장 다듬기: 위 표의 1줄.
- 출처로 확인해 맞았던 것(고치지 않음)
  - OSTEP 36장(© 2008–25 판): 절 번호 36.1 System Architecture · 36.2 A Canonical Device · 36.3 The Canonical Protocol · 36.4 Lowering CPU Overhead With Interrupts · 36.5 More Efficient Data Movement With DMA · 36.6 Methods Of Device Interaction · 그림 36.1 ~ 36.3 · "physics, and cost. The faster a bus is, the shorter it must be" · "Intel's Z270 Chipset" · "The CPU connects to an I/O chip via Intel's proprietary DMI" · "hard drives connect to the system via the eSATA interface" · USB 의 키보드 · 마우스 · §36.3 "By reading and writing these registers, the operating system can control device behavior"(글의 "OSTEP 36.3"이 맞다) · "a hybrid that polls for a little while and then, if the device is not yet finished, uses interrupts. This two-phased approach" · "it is possible for the OS to livelock" · coalescing · "Such instructions are usually privileged" · "the hardware then routes the load/store to the device instead of main memory" · 참고문헌 "[MR96] … USENIX '96, San Diego, CA, January 1996"(`ostep-file-devices.txt`).
  - 커널 문서 `block/blk-mq`: "the bottleneck of having a single lock for multiple processors" · "software staging queues and hardware dispatch queues" · "the number of queues is defined by a per-CPU or per-node basis" · "used by device drivers to map the device submission queues (or device DMA ring buffer)" · "it will not be more than the number of cores of the system"(`kernel-blk-mq.txt` 78 ~ 145행).
  - `networking/statistics`: "rx_missed_errors: Count of packets missed by the host." · "rx_dropped … may include packets discarded due to L2 address filtering but should not include packets dropped by the device due to buffer exhaustion which are counted separately in rx_missed_errors"(`kernel-net-statistics.txt` 237 ~ 259행) · `networking/scaling`: "a 4-tuple hash over IP addresses and TCP ports" · "RPS selects the CPU to perform protocol processing above the interrupt handler" · `networking/napi` 의 budget.
  - 이 호스트에서 다시 읽은 것(같은 기계 · 부팅은 다름): `/proc/interrupts` 의 `nvme0q` 25줄(q0 + 24) · `eno1` 의 `queues` = `rx-0 tx-0` · `rps_cpus` = `000000` · `io_poll` = 0 · `irqbalance` `inactive` · `smp_affinity_list` = `0-23` 에 `effective_affinity_list` 는 CPU 하나(오늘은 19 — IRQ 번호와 받는 CPU 는 부팅마다 달라, 글의 136 · CPU16 은 그때의 기록이다).
  - 계산: 0x740e = 29,710 · 100.9 − 82.6 = 18.3 · 94.2 − 77.2 = 17.0 · 96.4 − 88.4 = 8 · 읽기 수와 IRQ 증가의 차(1 · 1 · 9 · 4).
  - 실험 셋(Java 21 · Docker · `O_DIRECT` 읽기 · 6일 누적 카운터)은 다시 돌리지 않았고 출력과 "관찰" 줄을 대조했다.
- 질문 · 정답: 아홉 모두 정리 글로 풀린다(질문 3 · 8 의 덧붙은 값은 위 제안). 위의 한 곳 밖에는 문제 없음.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.

### 묶음 03 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301 OK · `scripts/sync/tests` — 35 OK · `check_notes.py --all` — 869 PASS / 0 FAIL · `gen_area_readme.py --check` — 같음.
- 불변식 1: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었고, 질문 수(10 · 10 · 10 · 10 · 9)와 정답 제목 수가 고치기 전과 같고, 파일 목록이 같다. 질문 글(`1-question.md`)은 한 줄도 고치지 않았다.
- 바뀐 줄: 11 = 3(정답 2 포함) · 12 = 3 · 13 = 6 · 14 = 2 · 15 = 2(정답 1 포함) — 어느 주제도 정리 글의 2할에 한참 못 미친다.
- 묶음의 수: 사실 2 · 질문정답 2 · 낡음 1 · 이해 7 · 문장 2 · 제안 11(모두 구조) · 확인하지 못함 10.

### 다음 묶음이 알아야 할 것(묶음 03 뒤)

- 11 ~ 15 는 실험이 많은 글이고, 찾은 것의 대부분이 **같은 수를 다른 자리에서 다시 적을 때의 어긋남**이다: 머리 그림 · 정답이 실험 표와 다름(11) · 다른 주제의 수를 옮기며 한 끗 다름(13 의 "1.2~1.5" · 14 의 "3~5배"). 16 번부터도 "N번 실험 M"을 가리키는 수는 그 주제의 표를 열어 대조한다.
- 바깥 문서의 제목을 따옴표로 옮긴 곳은 오늘의 원문과 글자까지 대조한다(jboner gist 의 제목이 "(~2012 except when noted)"로 바뀌고 2026 의 줄이 붙었다). 근거 괄호의 한 줄 요약은 같은 절의 반대쪽 문장까지 읽는다(Drepper §6.3.1 — stride 인식과 "페이지 경계를 넘지 못한다"가 한 절에 있다).
- 받아 둔 원문: Drepper 는 두 단 짜임이라 `pdftotext`(짜임 옵션 없이)로 푼 것이 읽힌다 · Internet Archive 의 `id_` 주소는 gzip 그대로 온다 · OpenJDK 21u 는 `gh api …/contents/<경로>?ref=jdk-21.0.12-ga` · 이 기계가 글의 실험 호스트(i7-13700HX)라 `lscpu` · `/sys` · `/proc` 의 읽기와 C 실험(포인터 사슬 · stride · 원자 연산의 `objdump`)은 다시 돌릴 수 있다. "⚠ 칸" · "사실 점검 재실행"은 영역 전체에 되풀이되는 제안 거리다.

## 묶음 04 (2026-12-23 · 기준 `5f72ec8` · 대조 기준 `origin/main` = `bc4f44b`)

이 묶음은 일곱 주제다(16 · 18 ~ 23 — 17번은 `systems/nand-flash` 가 맡아 이 영역에 폴더가 없다).

### 16-storage-media-workload

본 것: `2-summary.md` 275줄 · `1-question.md` 19줄 · `3-answer.md` 68줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:115 | 이해 | "헤드가 그 트랙을 지나는 sweep에서 처리되므로" → "… sweep(한 방향으로 한 번 쓸고 가는 길)에서 처리되므로" — 영어 낱말이 풀이 없이 처음 나오고 같은 줄에서 세 번 더 쓰인다 | OSTEP 37.5: "Let’s call a single pass across the disk (from outer to inner tracks, or inner to outer) a sweep."(`ostep-file-disks.txt` 637 ~ 638행) | 고침 |
| 2-summary.md:57 | 문장 | "… QD별로 재야 한다. 원고 §1·수치 출처." → "… QD별로 재야 한다(수치의 출처는 원고 §1과 그 글의 "수치 출처")." — 명사만 남은 끊긴 문장 | 논리(원고 `systems/storage-media-workload` 에 "수치 출처" 절이 있고 168 · 170 · 212 가 거기에 있다) | 고침 |
| 2-summary.md:96 · 101 · 3-answer.md:29 | 구조 | "(점검 재실행 1회, 같은 코드)" — 글을 만든 과정의 말(앞 묶음과 같은 꼴). "따로 한 번 더 돌린 것"이면 같은 뜻이다 | `cs/README.md` §5 | 제안 |
| 1-question.md:14 · 3-answer.md:62 · 67(질문 9 · 10) | 구조 | 질문 10 의 정답(지우기 단위 · 쓰기 증폭)은 정리 글에 "쓰기 쪽 비용은 nand-flash 가 정본" 한 줄뿐이라 가리킨 글을 읽어야 풀린다(질문이 그 글을 직접 가리키므로 고치지 않음). 정답 9 의 "메모리 · 파일 디스크립터도 든다"는 정리 글에 없다 — 적용 3 에 한 구절을 더하면 닫힌다 | 논리 | 제안 |

- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.
- 출처로 확인해 맞았던 것(고치지 않음)
  - OSTEP 37(오늘 받은 PDF): 37.2 "one such head per surface" · 37.3 정착 "0.5 to 2 ms" · 37.4 식과 Figure 37.5 · 37.6(0.66 · 0.31 MB/s, "almost a factor of 200 or so … more than a factor 300") · Aside 의 "one-third the full distance" · 37.5 의 F-SCAN "freezes the queue" · "favors the middle tracks" · "say 16" · "33, then 8, then 34" · anticipatory(`ostep-file-disks.txt`).
  - 커널 문서 `block/blk-mq`: "without mechanical parts nor random access penalty" · NONE 스케줄러(`kernel-blk-mq.txt`). 커널 v7.0 `block/mq-deadline.c` 의 `struct rb_root sort_list[DD_DIR_COUNT]` · `block/elevator.c` 의 `elv_rb_add` 가 `blk_rq_pos` 로 비교.
  - CS:APP 3판 6.1.2 · 6.1.3(목차) · 원고의 168 · 170 · 212 · He10 탐색 8.0ms.
  - 다시 계산한 것(Python): 8.33 / 4.17 / 0.016 / 12.2ms / 82 IOPS / 0.33MB/s · 1/550 ~ 1/900 · IOPS × 지연 = 큐 깊이(31.9 · 16.0 · QD1 1.0 · QD4 4.0) · IOPS × 4KiB = MB/s 여섯 행 · 1.4 ~ 2.1배 · 40 ~ 48배 · FCFS 평균 3,512 / 3,573 / 3,009 · 상주 15.7 ~ 16.0% = 약 2.1만 페이지(무작위 2.2만 번의 기대 고유 페이지 약 2.03 ~ 2.06만과 맞음) · M/M/1 84ms · 이용률 0.71 ~ 0.88.
- 다시 돌리지 못한 것: NVMe 실험(파일을 만들고 `O_DIRECT` 로 읽는 일이라 하지 않음) · `Elevator.java`(원본 코드가 글에 없음 — LOOK 의 총 이동은 "위로 약 4,950 + 아래로 약 9,900"으로 어림해 표의 14,7xx ~ 14,8xx 와 맞음).

### 18-pipelining-and-branch-prediction

본 것: `2-summary.md` 235줄 · `1-question.md` 18줄 · `3-answer.md` 65줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:114 | 이해 | "브랜치리스 판은 데이터 순서와 무관하게 비슷하다." → "브랜치리스(branchless — 분기 없이 마스크로 고르는 `sumBranchless`) 판은 …" — 이 글에서 열 번 넘게 쓰는 낱말이 처음 나오는 자리에 풀이가 없었다(풀이는 62줄 뒤 적용 3 에 있다) | 논리 | 고침 |
| 2-summary.md:104 · 129 · 142 · 205 · 3-answer.md:35 · 65 | 구조 | "집필 3회 + 점검 재실행 2회" · "점검 3회" — 과정의 말 | `cs/README.md` §5 | 제안 |
| 3-answer.md:59(질문 8) | 구조 | 정답의 "같음 검사를 먼저 하면 비교 분기가 하나 더 생긴다 · 대부분 '같지 않음'이라 잘 맞지만 본문이 길어진다"는 정리 글에 없다(정리 글은 34 · 154행의 한 줄씩). 자료구조 절의 이진 탐색 줄에 한 문장을 더하면 닫힌다 | 논리 | 제안 |

- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.
- 출처로 확인해 맞았던 것(고치지 않음)
  - CS:APP 3판 목차: 3.6.6 · 4.4 · 4.4.1 Computational Pipelines · 4.5 · 4.5.4 Next PC Prediction · 4.5.5 Pipeline Hazards · 5.11.2(`csapp-preface.txt`).
  - 다시 돌린 것(gcc 13.3.0 · 같은 꼴의 C): `-O1` 은 `cmp $0x7f` + `cmovg` · `-O2` 는 `pcmpgtd` → `pand` → `paddq` 와 "loop vectorized using 16 byte vectors" · `-fno-if-conversion -fno-if-conversion2 -fno-tree-vectorize` 는 `cmp $0x7f,%eax ; jle`.
  - 다시 돌린 것(Python 3.12.3 · 글의 풀이대로 다시 짠 예측기, 시드 42): 무작위 50.28 / 50.25 / 50.27 / 50.66 · 정렬 100.0 / 99.99 / 99.99 / 99.98 · TTTN 50.0 / 74.99 / 74.98 / 99.97 · TN 0.0 / 50.0 / 99.99 / 99.99 — 글의 표와 소수 둘째 자리에서만 다르다(카운터의 첫 상태 차이).
  - 다시 계산한 것: 마스크 식의 넘침 주석(`v < MIN_VALUE + 128` 에서 마스크 −1) · 20ns · 29ns · 27ns · 1.1 ~ 1.3ns · 5 ~ 6사이클. 이 기계의 `lscpu -e` 최대 클록(P 4800 · E 3700) · `perf_event_paranoid` = 4.
- 다시 돌리지 못한 것: `Branch.java`(Java 21 없음) · C 의 시간 측정(같은 부하 조건이 아니라 비율만 읽어 대조).

### 19-out-of-order-and-speculation

본 것: `2-summary.md` 261줄 · `1-question.md` 18줄 · `3-answer.md` 68줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:161 | 이해 | "작업 집합이 10 MB를 넘으면" → "작업 집합(working set — 일정 시간 동안 프로그램이 실제로 만지는 데이터)이 10 MB를 넘으면" — 이 글에서 풀이 없이 나온다(풀이는 11번 글에 있다) | Gregg 2018: "Working set size (hot data): more than 10 Mbytes will cost additional overhead due to TLB flushing"(`gregg-kpti.txt`) · 풀이의 글귀는 11번 정리 글 53행 | 고침 |
| 2-summary.md:74 · 259 · 3-answer.md:19 | 구조 | "집필 각 3회 + 점검 재실행 각 9회" — 과정의 말 | `cs/README.md` §5 | 제안 |

- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Spectre 논문: II-A Out-of-order Execution · II-B Speculative Execution 의 "may be in a different (but valid) state" · "192 micro-ops" · IV 의 "up to 188 simple instructions" · 초록의 containerization · JIT · JavaScript(`spectre.txt`).
  - Meltdown 논문: "3.2 KB/s to 503 KB/s" · "6.3 Limitations on ARM and AMD" · Exynos M1(`meltdown.txt`).
  - 커널 문서(오늘 판): x86/pti 의 "23.3. Overhead" · "on the order of a hundred cycles" · "On systems without PCID support, each CR3 write flushes the entire TLB" · hw-vuln/spectre 의 `usercopy/swapgs barriers …` 문구 · "no guarantee that all possible attack vectors for Spectre variant 1 are covered" · "Hardware-focused mitigation" · "Use IBPB on SECCOMP or indirect branch restricted tasks" · 매개변수 문서의 `mitigations=off` 문장 · `pti=`("Not specifying this option is equivalent to pti=auto") · `spec_store_bypass_disable=` 의 "Default mitigations: X86: "prctl""(`kernel-x86-pti.txt` · `kernel-hw-vuln-spectre.txt` · `kernel-parameters.txt` · `kernel-spec-ctrl.txt`).
  - Gregg 2018-02-09: "At 50k syscalls/sec per CPU the overhead may be 2%" · "more than 10 Mbytes … a 1% overhead … into a 7% overhead" · "pcid, fully available in Linux 4.14" · MySQL OLTP(`gregg-kpti.txt`).
  - 이 기계에서 다시 읽은 것(커널은 그 사이 7.0.0-44 로 올랐다): `meltdown` · `spectre_v1` · `spectre_v2` · `spec_store_bypass` · `reg_file_data_sampling` · `vmscape` 의 값이 글과 같다 · `pti` 플래그 0개 · CPU 플래그 일곱 · `Speculation_Store_Bypass: thread vulnerable`. os/02 의 `getppid` 약 109ns.
- 다시 돌리지 못한 것: `ilp.c` 의 시간(표의 비율만 다시 계산) · 컨테이너 안에서 읽기(Docker 금지).

### 20-multicore-and-numa

본 것: `2-summary.md` 289줄 · `1-question.md` 19줄 · `3-answer.md` 64줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:48(질문 7) | 질문정답 | "2개 96,535~105,211이 최고 → 8·32개 64,138~79,457. 같은 회차 2개 대비 약 7~39% 감소." → "… → 4개 79,894~92,396 → 8·32개 64,138~79,457. 4·8·32개에서 같은 회차 2개 대비 약 7~39% 감소." — 8 · 32개만으로는 감소가 17% 아래로 내려갈 수 없다(79,457 / 96,535 = 0.82). "약 7%"는 4개 줄에서만 나오는 값이고, 정리 글 183행도 "4·8·32개로 늘리자 … 약 7~39%"다 | 정리 글 실험 표(176 ~ 179행) · 다시 계산 | 고침 |
| 2-summary.md:64 | 이해 | "(작업 집합이 겹치지 않을 때의 모형 —" → "(두 스레드의 작업 집합, 곧 각자 실제로 만지는 데이터가 겹치지 않을 때의 모형 —" — 풀이 없이 나온 용어 | Drepper §3.3.4 의 하이퍼스레드 대목(`drepper-cpumemory.txt` 2040 ~ 2077행) | 고침 |
| 2-summary.md:91 · 254 · 3-answer.md:31 | 구조 | "점검 재실행에서는" — 과정의 말 | `cs/README.md` §5 | 제안 |

- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.
- 출처로 확인해 맞았던 것(고치지 않음)
  - Drepper 2007: §3.3.4 의 "Hyper-threads are therefore only useful in a limited range of situations" · "has a hit rate of 95% then the multi-threaded code needs a hit rate of at least 80%"(정답 2) · §5.1 NUMA factor · §5.4 의 "2-hop reads and writes are 30% and 49% (respectively) slower than 0-hop reads" · Figure 5.2 `numa_maps` · §6.5(`drepper-cpumemory.txt`).
  - 커널 문서(오늘 판): `numa_memory_policy` 의 "local allocation" · "during boot up, the system default policy will be set to interleave" · `numastat` 의 `numa_hit` · `numa_miss` · `other_node` 풀이 · `sysctl/kernel` 의 `numa_balancing`("periodically unmapping pages and later trapping a page fault") · `mm/numa` 의 fallback(`kernel-numa-memory-policy.txt` · `kernel-numastat.txt` · `kernel-sysctl-kernel.txt` · `kernel-mm-numa.txt`).
  - GNU Coreutils `nproc`: "available to the current process" · JDK 21u `globals.hpp` 의 `UseNUMA` 기본 `false` · CS:APP 3판 12.6 · 1.9.2(목차).
  - 이 기계에서 다시 읽은 것: `lscpu -e` 의 CORE · L2 번호(E코어 16 ~ 19 가 8번 · 20 ~ 23 이 9번) · MAXMHZ · `cpu_core/cpus` 0-15 · `cpu_atom/cpus` 16-23 · `thread_siblings_list` 0-1 · `numactl -H`(1 노드 · 37775 MB · 거리 10) · `numastat` 의 `numa_miss 0` · `other_node 0` · `numa_balancing` 0. 15번 글의 "약 17 ~ 18µs · 재실행 약 8µs"(장애 4 의 "약 8~18µs").
  - 다시 계산한 것: chain 18 ~ 30% · wide 15 ~ 28% · 40 ~ 57ns · 3 ~ 6% · 39%.
- 다시 돌리지 못한 것: `cores.c` 의 시간 · `Oversub.java`(Java 21 · Docker 없음).

### 21-simd-and-gpu

본 것: `2-summary.md` 284줄 · `1-question.md` 19줄 · `3-answer.md` 67줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:165 | 사실 | "값은 ±1~100이라 8번 곱해도(최대 약 3,900만)" → "… (절댓값이 최대 약 4,000만)" — 갈래 B(`x * 5 - 11` 여덟 번)에 −100 을 넣으면 −40,136,716 이다. 3,900만(= 100 × 5⁸ = 39,062,500)은 `- 11` 을 뺀 값이다. `int` 범위 안이라는 결론은 그대로다 | 다시 계산(Python: 갈래 A 100 → 679,060 · 갈래 B −100 → −40,136,716) | 고침 |
| 2-summary.md:154 · 3-answer.md:57(질문 8) | 사실 | "(경계에서 어긋나면 128바이트가 세그먼트 5개에 걸쳐 5개가 든다)"를 가이드 §2.3.4.1 로 달았는데, 오늘 판(v13.5)의 그 절에는 이 문장이 없다(같은 절의 "from the same 32-byte segments" 규칙에서 계산으로 따라 나오기는 한다 — 오프셋 4 에서 시작하면 4 ~ 131 이 세그먼트 다섯에 걸친다). 글이 읽은 판(v13.4.2)은 받지 못했다 | <https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html>(`cuda-guide-writing-kernels.txt` 1012 ~ 1057행) | 확인하지 못함 |
| 2-summary.md:53 ~ 54 | 구조 | 질문 2 는 어려운 루프의 조건을 "셋 이상" 묻는데 정리 글의 ✘ 줄은 둘이다(정답은 ✔ 줄을 뒤집어 셋을 채운다). ✘ 줄에 "앞 반복 결과를 쓰는 의존" 한 줄을 더하면 정리 글만으로 닫힌다 | 논리 | 제안 |
| 2-summary.md:86 · 131 | 구조 | "점검 재실행 1회" — 과정의 말 | `cs/README.md` §5 | 제안 |

- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.
- 출처로 확인해 맞았던 것(고치지 않음)
  - CUDA Programming Guide(오늘 판은 v13.5 — 글이 읽은 v13.4.2 와 절 번호 · 아래 문장이 같다): §1.2.2.2 "groups of 32 threads called warps" · "will be masked off" · "warp divergence" · "utilization of the GPU is maximized when threads within a warp follow the same control flow path" · §2.3.4.1 "32-byte memory transactions" · "four 32-byte memory transactions … 100% utilization" · "128 / 1024 = 12.5%"(`cuda-guide-programming-model.txt` · `cuda-guide-writing-kernels.txt`).
  - GCC 13.3 Optimize-Options: `-ftree-loop-vectorize` 가 `-O2` 목록에 있음 · "The 'very-cheap' model only allows vectorization if the vector code would entirely replace the scalar code" · `-fassociative-math` 의 "This violates the ISO C and C++ language standard by possibly changing computation result"(`gcc133-optimize-options.txt`).
  - JLS SE 21 §15.7.3("algebraic identities such as the associative law") · Vector API 는 오늘도 인큐베이터다(JDK 27 의 JEP 목록 "Vector API (Twelfth Incubator)" — `openjdk-jdk27.txt`).
  - 다시 돌린 것(gcc 13.3.0): `gcc -Q -O2 --help=optimizers` 의 `very-cheap` · `-O3` 의 `dynamic` · `-O3 -march=native` 의 `add` 가 `vmovdqu` / `vpaddd … ymm` · `-O3` 만이면 `movdqu` / `paddd` · `fsum` 이 "32 byte vectors"로 보고되고도 `vaddss` 로만 더함 · `-ffast-math` 에서 `vaddps` + `vextractf128` · `branchy` 와 `diverge` 의 `vpcmpgtd` · `vpblendvb` · 스칼라 판의 `jle`(cmov 없음) · `-march=x86-64-v3` 의 `__AVX2__` · `__FMA__` · `/proc/cpuinfo` 의 `avx2` · `fma` · `avx_vnni` 있음 · `avx512f` 없음.
  - 다시 계산한 것: 4 ~ 5배 · 1.1 ~ 1.3배 · 약 9배 · 2.3배 · 4.5 ~ 5배 · 3.6 ~ 3.8배 · 4.9배 · 4.1배.
- 다시 돌리지 못한 것: 시간 측정(부하 조건이 다름) · `SimdJava.java` · `UseAVX` · `MaxVectorSize`(Java 21 없음).

### 22-arch-symptom-index

본 것: `2-summary.md` 489줄 · `1-question.md` 18줄 · `3-answer.md` 75줄. 색인의 행마다 가리키는 주제의 장애 절 번호와 옮겨 온 수 · 메시지를 그 주제의 글과 대조했다(01 ~ 16 · 18 ~ 21 의 장애 절 제목 전부, 그리고 수가 든 행).

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:322 | 낡음 | "그 노트의 "평소 100µs가 GC와 겹치면 수 ms" 같은 수치는 그 노트 안에서 출처가 밝혀져 있지 않다. 이 색인은 …" → "그 노트도 스파이크의 크기를 "페이지 읽기는 수십 µs인데 블록 지우기는 수 ms"(OSTEP 44장)까지만 적고, 실제 폭은 장치마다 다르다고 둔다. 이 색인도 …" — `systems/nand-flash` 가 그 사이 고쳐져 그 문장이 없다(지금의 §8 은 OSTEP 44장을 달고 "실제 스파이크 폭은 장치마다 다름 `[?]`"으로 적는다) | `cs/systems/nand-flash/2-summary.md` 151행 · OSTEP 44.4 "10s of microseconds" · "a few milliseconds"(`ostep-file-ssd.txt`) | 고침 |
| 3-answer.md:64(질문 8) | 낡음 | "그 노트의 "100µs → 수 ms" 같은 수치는 출처가 밝혀져 있지 않아 이 색인의 근거로 쓰지 않았다." → "그 노트도 스파이크의 크기는 같은 OSTEP 44장을 달아 "페이지 읽기는 수십 µs인데 블록 지우기는 수 ms"까지만 적는다(실제 폭은 장치마다 다르다)." | 위와 같다 | 고침 |
| 2-summary.md:357 | 이해 | "database/56(`1366`·`1292` 등 DB 오류 코드)" → "(`1292` 등 DB 오류 코드)" — `database/56` 에는 1366 이 없다(1366 은 이 영역의 04-4 에 있다) | `cs/database/56-db-symptom-index/2-summary.md` 를 읽음(1292 는 109행) | 고침 |
| 2-summary.md:147 | 구조 | "오래 켜 둔 장비만 고장(248일 등) → 02-4 · 23 사건 5" — 23번의 사건 5 는 2038년(가동 시간과 무관한 날짜)이고, "오래 켜 두면 드러난다"는 사건 1(Patriot)이다(23번도 사건 1 에서 02-4 를 가리킨다). "23 사건 1 · 5"로 적으면 맞물린다 | 23번 정리 글 131 · 304행 | 제안 |

- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.
- 출처로 확인해 맞았던 것(고치지 않음)
  - 색인 행 ↔ 주제: 가리키는 장애 번호 전부가 그 주제의 장애 절 제목과 맞는다. 옮겨 온 수(10번의 26만 · 약 7,900 · 1,024줄 · 12번의 3 ~ 6배 · 3 ~ 7배 · 14번의 10회 중 9회 · 42만 ~ 407만 · 11번의 2 ~ 16배 · 15 ~ 35배 · 10 ~ 40배 · 13번의 2.6 ~ 2.9ms · 15번의 30,278 · 06번의 36895 · 24 / 20바이트 · 16 · 18 ~ 21번의 수 전부)가 원래 글과 같다.
  - OSTEP 44(오늘 받은 PDF): 44.4 Flash Performance And Reliability · 44.8 Garbage Collection 의 "garbage collection can be expensive"(`ostep-file-ssd.txt`).
  - bash 매뉴얼 Exit Status "Bash uses the value 128+N as the exit status" · signal(7) 의 번호(SIGILL 4 · SIGBUS 7, MIPS 는 다름) · execve(2) 의 `ENOEXEC` · iostat(1) 의 await("time spent by the requests in queue and the time spent servicing them") · Clang UBSan 문서의 `unsigned-integer-overflow` · `implicit-integer-sign-change` · Ada RM 4.6 의 `Constraint_Error` · JLS §12.8 · CS:APP 8.5 Signals.
  - 다시 돌린 것(gcc 13.3.0 `-O0` · bash `LC_ALL=C`): `sig.c` 세 경우의 메시지와 exit 139 · 132 · 135 가 글의 출력과 글자까지 같다 · `ud2` 하나. 이 기계의 `discard_max_bytes` 2199023255040 · `rotational` 0 · `fstrim.timer` enabled · `ext4 rw,relatime`.
- 질문 · 정답: 아홉 모두 정리 글로 풀린다. 정답 8 의 한 줄(위 표)만 고쳤다.
- 교차 대조: 322행과 정답 8 이 따옴표로 옮긴 nand-flash 의 대목을 그 글 151행의 글자 그대로("페이지 읽기는 수십 µs인데 블록 지우기는 수 ms")로 맞췄다(처음 고친 문장은 따옴표 안을 줄여 옮겼다).

### 23-arch-incidents

본 것: `2-summary.md` 530줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:482 | 이해 | "시스템 수준에서 정한다(R3·R6)." → "… (R3, 그리고 예외를 작업 단위로 가두고 대체 수단을 마련하라는 R6)." — 사실 절은 R3 · R5 · R10 만 풀어 적어 R6 이 풀이 없이 나온다 | Ariane 501 보고서 4장: "R6 Wherever technically feasible, consider confining exceptions to tasks and devise backup capabilities."(`ariane5.txt` 565 ~ 566행) | 고침 |

- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.
- 출처로 확인해 맞았던 것(고치지 않음)
  - GAO/IMTEC-92-26(Internet Archive 사본 · 스캔본의 글자 층): 28명 · "an inaccurate tracking calculation that became worse the longer the system operated" · 100시간 · "registers are only 24 bits long" · 02-11 이스라엘 자료의 20% · 50% · 약 20시간 · "60 to 90 seconds" · 02-16 배포 · 02-26 도착 · "MACH 5 (3750 mph)" · "very long run times" · endurance test · 부록 II 의 오차 칸(.0034 · .0687 · .2472 · .3433)과 각주 둘(`gao-imtec-92-26.txt`).
  - Ariane 501 보고서: "about 40 seconds" · 3700 m · H0 + 36.7초 · "Approx. 0.05 seconds later" · H0 + 39초 · BH · 일곱 가운데 넷 · 80% · "physically limited or that there was a large margin of safety" · EEPROM · R3 · R5 · R10(`ariane5.txt`).
  - Intel 백서(Internet Archive 사본 3 · 4 · 7절): "1 in 9 billion" · "12th bit position to the right of the binary point … or in the 4th significant decimal digit" · "a few missing entries in a lookup table" · "shift and subtract" · radix 4 SRT · PLA 로 내려받는 스크립트 · "The 5 critical entries" · "0 instead of +2" · 다섯 비트 패턴 · "long string of 1's" · Figure 4-1 · 4-3 · "27,000 years"(`intel-fdiv-wp-3.txt` · `-4.txt` · `-7.txt`).
  - Nicely FAQ · 원 메일(Internet Archive 사본): 1994-10-04 · Pentium-60 과 486DX-33 · `1/824633702441.0` 과 "beyond the eighth significant digit" · Coe 의 두 값 · "only 12 matching bits and 14 significant bits" · 12-20 교체 발표 · 01-17 의 4억 7,500만 달러 · x87 과 ultraprecision 두 방법(`nicely-pentbug.html` · `nicely-bugmail1.txt`).
  - Edelman 1997: 3절의 "popular misconception" · 4절 Figure 4.1 의 별 다섯 · "unreachable"로 오인하는 대목(`edelman-pentiumbug.txt`).
  - Project Zero 2018-01-03: 세 변형과 CVE 번호 · 2017-06-01 보고 · 각주 [1](`pzero-2018.txt`). Kocher 초록의 "processor designs as well as updates to instruction set architectures" · Lipp 초록의 "independent of the operating system … does not rely on any software vulnerabilities" · KAISER. 커널 hw-vuln/spectre 의 CVE 셋과 "nospec accessor macros".
  - 2038: 커널 `core-api/timekeeping` 의 "have been replaced because the tv_sec member overflows in year 2038 on 32-bit architectures" · 커널 v7.0 `time64.h` 의 `typedef __s64 time64_t;` · glibc 2.34 공지(2021-08-02)의 `_TIME_BITS` · `_FILE_OFFSET_BITS=64` · 5.1 · glibc 매뉴얼 원본(`manual/creature.texi` 오늘 판)의 "Currently it defaults to 64 bits on most architectures … (i686, ARM), this is planned to change" · "stops working in the year 2038" · "immune to the Y2038 problem" — 오늘도 같은 문장이다 · LWN 643234 · time(2) 의 `EOVERFLOW` · database/27 의 13.2.2 와 1292.
  - 다시 돌린 것(Python 3.12.3): 실험 A 의 23비트 여섯 행과 24비트 두 행 · 2001 m/s · 1676 m/s · `patriot2` 의 360000.0 · 359999.999987987 · float32 347024.78125(−12975.2초 · ulp 0.03125) · 실험 C 의 정확값 30자리 · 6.101e-5 ≈ 2^−14.0 · 잔차 −1e-23 / 256.0 · 0x2FFFFF 22비트 · 1.0111 뒤의 1 열일곱 · 열두째 비트에서 갈림(`…0111…` / `…0110…`) · 2038 · 1901 · 2106 의 네 시각 · 24855.13일 · 약 2920억 년 · `divisionChecks` 의 true / false · `Math.round(40000.7)` 포화.
- 다시 돌리지 못한 것: `Y2038.java` · 적용 2 의 `main`(Java 21 · Docker 없음 — 같은 값을 Python 으로 계산해 맞춤).
- 질문 · 정답: 아홉 모두 정리 글로 풀리고 정답의 수가 정리 글 · 실험 출력과 같다. 문제 없음.

### 다음 묶음이 알아야 할 것(묶음 04 뒤 — 이 영역의 마지막 묶음)

- 16 · 18 ~ 23 에서 찾은 것은 (1) 다른 글을 옮겨 적은 문장이 그 글이 고쳐진 뒤에도 남은 곳(22번이 `systems/nand-flash` 의 옛 문장을 "출처가 없다"고 적음) (2) 정답이 정리 글의 범위를 좁혀 옮기며 수가 맞지 않게 된 곳(20번 정답 7) (3) 코드의 식에서 한 항을 빼고 어림한 수(21번의 3,900만) (4) 풀이 없이 나온 낱말(sweep · 브랜치리스 · 작업 집합 · R6)이다. 색인 글(22)과 사건 글(23)은 행마다 가리키는 글을 열어 대조하는 것이 가장 얻는 것이 많다.
- 영역 전체에 남은 제안 거리: 실험 조건에 섞인 "집필 · 점검 재실행" 같은 과정의 말(16 · 18 ~ 21) · 10번 글이 표의 PAD 1000(프레임 1,056 B)을 본문에서 "지역 배열 1 KiB"로 적는 곳(22번이 그대로 옮김 — 수는 맞다).
- 받아 둔 원문: `gao.gov` · Intel 옛 주소 · Nicely 의 글은 Internet Archive 의 `id_` 주소로 받는다 · Nicely FAQ 는 본문에 `<` 가 섞여 태그를 지우면 문장이 잘리니 HTML 그대로 찾는다 · glibc 매뉴얼의 HTML 은 이 자리에서 받아지지 않아 GitHub 거울의 `manual/creature.texi` 로 받았다 · CUDA 가이드는 판이 v13.5 로 올랐다.
