# cs/security — 학습 글의 검증 기록

- 무엇을: `cs/security/` 주제의 정리 글 · 질문 · 정답(이 영역의 앞 다섯 주제에는 `4-study.md` 가 없다)을 끝까지 읽어 사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장을 보았다.
- 어떻게: 글이 단 1차 출처(표준 · RFC · 공식 문서 · 논문의 전재본)를 직접 받아 글의 문장과 대조했다. 받아 둔 원문은 저장소에 싣지 않았다. 돌릴 수 있는 것(해시 값 · HMAC 테스트 벡터 · JSON 재직렬화)은 이 PC 의 OpenSSL 3.0.13 · Python 3 으로 다시 계산했다.
- 돌리지 못한 것: 글의 Java 21 실험(E1 ~ E5)은 이 PC 에 JDK 21 이 없어 다시 돌리지 못했다. 출력과 그 아래 풀이의 수가 서로 맞는지만 읽어서 대조했다.

## 묶음 01 (2026-12-23) — 01 ~ 05

기준 `origin/main` = `a6b11ef7`. 검사: 검사기 테스트 둘 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 다섯 주제 모두 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록이 `origin/main` 과 같다(질문 파일은 한 글자도 바꾸지 않았다).

### 01-security-principles

본 것: `2-summary.md` 270줄 · `1-question.md` 18줄 · `3-answer.md` 79줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:165 | 사실 | "`AuthorizationFilter`는 요청마다가 아니라 디스패치마다" → "요청마다 한 번만이 아니라 디스패치마다" | Spring Security Reference "Authorize HttpServletRequests": "The AuthorizationFilter runs not just on every request, but on every dispatch." — 요청마다 도는 것을 부정하는 문장이 아니다 <https://docs.spring.io/spring-security/reference/servlet/authorization/authorize-http-requests.html> | 고침 |
| `2-summary.md`:164 · 268, `3-answer.md`:78 | 낡음 | "레퍼런스(7.1판)" → "(7.2판)" (세 곳) | 같은 주소가 지금 7.2.1 문서를 낸다(쪽의 판 표시 `7.2.1`). 글이 옮긴 두 문장("This is a good strategy if you do not want to accidentally forget to update your authorization rules." · 위의 디스패치 문장)은 7.2.1 에도 그대로 있다 | 고침 |
| `2-summary.md`:141 | 이해 | "커리큘럼 🔧 칸이 비어 있다" → "커리큘럼 표의 🔧 칸(그 주제 안에서 쓰이는 자료구조·알고리즘을 적는 칸)이 비어 있다" | 풀이 없이 나온 안쪽 낱말 — 커리큘럼 글의 표 머리 "🔧 = 이 주제 안에서 쓰이는 자료구조·알고리즘" | 고침 |
| `2-summary.md`:61 ~ 62 · 124 | 구조 | 심층 방어의 뜻과 "흔한 오해"가 2절(원칙 여덟)의 표 아래에 있고, 이름에 심층 방어가 든 5절에는 그림뿐이다. 뜻과 오해를 5절로 옮기는 안 | 절의 이름과 내용의 자리가 어긋남(읽는 차례의 논리) | 제안 |

대조해 맞은 것: Saltzer–Schroeder 의 원칙 여덟과 덧붙인 둘 · 옮긴 문장 셋(fail-safe 기본값 · 완전한 중재 · 기억해 둔 판정) · 위반의 세 범주 / FIPS 199 의 세 정의 / OWASP Top 10:2025 A10(새 범주 · CWE 24개 · Notable CWE 다섯에 CWE-636) / CWE-636 의 이름 / Stripe 글의 fail open / NIST SP 800-162 의 환경 조건 / 정답 6 의 PostgreSQL `pg_read_file`(기본은 superuser 만) · 뷰의 기본 권한(뷰 소유자) · OWASP SQL Injection Prevention Cheat Sheet(표 · 열 이름 · 정렬 방향은 허용 목록) / 다른 글을 가리키는 자리 둘(`reliability/11` 의 fail closed 문장 · `engineering-practice/15` 의 장애 5).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 02-threat-modeling

본 것: `2-summary.md` 213줄 · `1-question.md` 18줄 · `3-answer.md` 70줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:76 | 이해 | "자기 예제(실험 E2)" → "직접 만든 예제(실험 E2)" | 풀이 없이 나온 직역 낱말(스스로 만든 예라는 뜻이 "자기"만으로는 읽히지 않는다) | 고침 |
| `2-summary.md`:72 · 206 | 사실 | STRIDE-per-element 의 요소별 배정(Shostack 2014, 3장) — 글이 이미 `[?]` 로 표시해 두었다 | 책의 본문을 열지 못했다 | 확인하지 못함 |

대조해 맞은 것: OWASP Top 10 2021 A04 의 문장("cannot be fixed by a perfect implementation …") · refinement 회의 · 시나리오 셋 / 2025판의 A06 Insecure Design / Threat Modeling Manifesto 의 정의 · 네 질문 · 저자 15인(Shostack 포함) / OWASP Threat Modeling Cheat Sheet 의 설계 단계 · 지속 갱신 · DFD 요소 / Microsoft 의 STRIDE 여섯 범주 / AWS IMDSv2(`X-Forwarded-For` 가 붙은 `PUT` 거부 · 홉 제한 기본 1 · 계정 기본값이면 2 · AMI `ImdsSupport: v2.0` 이면 2 · 컨테이너 권장 2 · 블로그 글의 제목) / Azure Gateway Offloading 의 두 문장. 그림 · 질문 2 · 정답 2 의 "경계를 건너는 흐름 3개"가 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 03-symmetric-encryption-and-aead

본 것: `2-summary.md` 291줄 · `1-question.md` 19줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:103 | 문장 | "Java 21에서 둘 다 JDK 기본(…)이다(실험 E3)" → "Java 21에서는 둘 다 JDK에 기본으로 들어 있다(… — 실험 E3)" | "JDK 기본"이 기본값(모드를 안 적었을 때 고르는 것 — 바로 앞 절의 ECB)으로도 읽힌다 | 고침 |
| `2-summary.md`:151 · 282 | 사실 | 패딩 오라클의 원리 = Vaudenay, EUROCRYPT 2002 | 논문의 본문을 열지 못했다(POODLE 쪽은 NVD 의 CVE-2014-3566 설명으로 확인) | 확인하지 못함 |

대조해 맞은 것: SP 800-38D 의 §5.2.1.1(96비트 IV 권장 · `len(P) ≤ 2^39−256`) · 태그 길이(128 ~ 96 · 특정 용도 64 · 32) · §8("almost as important as the secrecy of the key" · 확률 2^−32) · §8.3(2^32회) · 부록 A("it is likely … determine the hash subkey" · "the authentication assurance essentially is lost" · CTR 의 가변성이 인증을 붙인 동기) / RFC 8439(7539 대체 · §4 의 nonce 반복) / RFC 8452 §9 / SP 800-38A(CBC 의 IV 는 예측 불가능) / Java 21 `Cipher` 문서("provider-specific default values") / NVD 의 POODLE 설명 / OSTEP 56 / CWE-323 · 649 의 이름. 실험 [C] 의 XOR 줄은 손으로 다시 계산해 풀이("transfer 100 to alice")와 맞았고, 질문 6 의 자리(인덱스 7 = `'1'`)와 [H] 의 길이(12+17+16)도 맞다.

최신성: NIST 는 SP 800-38D 를 고치기로 정했다고 적어 두었다(2024-03-06 알림). 지금의 최종판은 글이 쓴 2007년 판이라 고칠 것이 없다 — 새 판이 나오면 태그 길이의 줄을 다시 본다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 04-hash-functions-and-digests

본 것: `2-summary.md` 212줄 · `1-question.md` 18줄 · `3-answer.md` 63줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:37 | 이해 | "2^33비트(1GiB) 메시지의 SHA-256은 232비트" → "2^33비트(1GiB) 메시지에서 SHA-256의 2차 역상 강도는 256비트가 아니라 232비트다" | 무엇이 232비트인지가 빠져 있었다. SP 800-107 Rev.1 부록 A: "(L – M) = (256 – 24) = 232 bits … the amount of work required to find a second preimage is 2^232" <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-107r1.pdf> | 고침 |
| `2-summary.md`:206 | 낡음 | 근거 줄에 덧붙임: "NIST는 이 문서를 철회하기로 정했다고 적어 두었다(2022-12-20 알림 — 다른 표준에 없는 요구를 새 구현 지침으로 옮긴 뒤 철회)" + 문서 쪽의 주소 | CSRC 의 문서 쪽 "Planning Note (12/20/2022): NIST has decided to withdraw SP 800-107 Rev. 1. … Once the new IG has been published, NIST will withdraw SP 800-107 Rev. 1." <https://csrc.nist.gov/pubs/sp/800/107/r1/final> | 고침 |

대조해 맞은 것: 생일 경계의 기대값 둘(5,134 · 82,137 — 다시 계산) / `SHA-256("abc")` · `("abb")` · `openssl dgst` 의 세 출력과 이름표(이 PC 에서 다시 계산) / FIPS 180-4 의 블록 · 워드 · 입력 길이 / 위조 CA(2008-12-30 · PS3 200대 이상 · 2004년 8월로 되돌린 유효기간) / Microsoft 권고 2718704(2012-06-03) · MSRC 글 / SHAttered 의 수 넷(보관본과 Google 글) / Shambles 와 CVE-2019-14855(NVD: "GnuPG versions before 2.2.18") / NIST 의 2022-12-15 공지(2030-12-31 · 그 뒤에도 쓸 수 있다는 단서) / Git 2.13.0 릴리스 노트 / CWE-328 의 이름 / 원본(`foundations`)을 가리키는 자리 넷(§2 · §3 의 "약 9경" · "수만 배" · §6 · 맨 끝 [Claude 추가]). `shattered.io` 는 오늘도 다른 주체의 사이트이고 "thousands of times faster" 문구가 실려 있어 글의 "주의" 줄이 그대로 맞다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 05-mac-and-hmac

본 것: `2-summary.md` 240줄(고친 뒤 241줄) · `1-question.md` 19줄 · `3-answer.md` 64줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:39(새 줄) | 질문정답 | MAC 의 풀이 아래에 한 줄을 더함: "HMAC은 대칭 키라 검증자도 같은 태그를 만들 수 있다. 그래서 제3자에게 "상대가 보냈다"를 증명하는 부인 방지는 주지 못한다. 공개 키 서명은 검증자가 서명을 만들 수 없어 부인 방지를 뒷받침할 수 있다(원본 §4, 06번)." | 질문 1 의 뒤쪽 물음("HMAC이 증명하지 못하는 성질")의 답이 정답에만 있고 정리 글의 본문에는 없었다(끝의 링크 한 줄에 낱말만). 내용은 정답 1 과 원본 §4("검증자가 서명을 위조할 수 없다" · "제3자에게 부인 방지 증명 가능")에서 옮겼고, "뒷받침"은 정답이 든 NIST SP 800-57 Part 1 Rev.5 §3.5("A real determination of non-repudiation is a legal decision …")와 맞춘 낱말이다 | 고침 |
| `2-summary.md`:43 | 문장 | "…호스트 openssl로 세 번 계산했다" → "…세 구현으로 계산했다: JDK `Mac`, … 손계산, 호스트 openssl(openssl은 TC1·TC2만)" | 세 번 되풀이한 것이 아니라 세 구현으로 계산했다(바로 아래 "세 구현이 같은 값을 낸다"). openssl 은 TC1 · TC2 만 돌렸다(글의 실험 절 · 정답 3) | 고침 |
| `2-summary.md`:94 · 102 | 이해 | 3절 그림의 재직렬화 결과는 `"memo": "가"` 인데 바로 아래 실험 B 의 출력은 `"memo": "\uac00"` 이다. 그림을 실험과 같은 바이트로 맞추거나 그림에 "(직렬화기에 따라 다르다)"를 적는 안 | 그림과 실험 출력의 어긋남. 그림은 일반 직렬화기를, 실험은 Python 기본값을 보여 틀린 것은 아니어서 고치지 않았다 | 제안 |

대조해 맞은 것: RFC 2104 §2(ipad · opad) · §3("strongly discouraged" · 긴 키는 강도를 크게 늘리지 않음) · §5(절반 이상 · 80비트 이상 · HMAC-SHA1-80) / RFC 4231 의 절 번호와 TC1 · TC2 · TC6 의 값(이 PC 에서 다시 계산 — openssl 의 두 명령과 출력 이름표도 글과 같다) / Java 21 `MessageDigest.isEqual` 의 Implementation Note / GitHub 문서의 네 가지(`X-Hub-Signature-256` · `sha256=` · "Never use a plain == operator" · UTF-8) / Node `timingSafeEqual`(길이가 다르면 오류) / 실험 `canon.py` 의 네 줄(Python 3 으로 다시 돌려 같은 결과) / CWE-208 의 이름 / 원본을 가리키는 자리(§1 의 TLS 문장 · §3 · §4 · §8 · [Claude 추가]). 시간 재기 표의 수와 그 아래 풀이 · 정답 4 · 5 의 수가 서로 맞다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 의 합

본 줄 1,669 · 고침: 사실 1 · 질문정답 1 · 낡음 2 · 이해 3 · 문장 2 · 제안 2 · 확인하지 못함 2. 질문의 글을 고친 곳은 없다.

### 다음 묶음이 알아야 할 것

- 이 영역의 글은 쓸 때 이미 출처 대조를 한 번 거쳐(글 안의 "참고:" · "주의:" 줄) 사실의 틀림이 드물다. 남은 결함은 ① 영어 원문의 한정어를 옮기다 뜻이 뒤집힌 문장("not just A, but B" → "A가 아니라 B") ② 주소는 "지금의 판"을 내는데 글에 박힌 판 번호(Spring Security · 다음 묶음의 JDK · OWASP 문서) ③ 정답에만 있고 정리 글에는 원본(`foundations`)으로 넘긴 답 ④ 집필 지시의 낱말이 본문에 남은 것("자기 예제" — `09-randomness-and-key-management` 는 이 낱말이 `###` 제목에 들어 있어 고치지 말고 제안으로)이다.
- `04` · `05` 처럼 원본을 가리키는 주제는 가리킨 절 번호와 옮긴 문구가 원본에 그대로 있는지 `cs/foundations/security/` 를 열어 본다.
- NIST 문서는 CSRC 의 문서 쪽 "Planning Note"에 철회 · 개정 결정이 적힌다(SP 800-107 Rev.1 철회 결정 · SP 800-38D 개정 결정). 뒤 주제가 같은 문서를 근거로 들면 그 쪽을 한 번 연다.

## 묶음 02 (2026-12-23) — 06 ~ 10

기준 `origin/main` = `a6b11ef7`(앞 묶음의 커밋 위에서 이어 작업). 검사: 검사기 테스트 335개 · 동기화 스크립트 테스트 35개 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 다섯 주제 모두 제목 줄 · 질문과 정답의 번호와 수(9 · 9 · 10 · 9 · 9) · 파일 목록이 `origin/main` 과 같다(질문 파일은 한 글자도 바꾸지 않았다). 이 다섯 주제에도 `4-study.md` 가 없다.

다시 돌린 것: 이 PC 의 Python 3 · OpenSSL 3.0.13 · JRE 8(`jjs` — 컴파일러가 없어 스크립트로)로 돌릴 수 있는 것은 다시 계산했다. Java 21 · Bouncy Castle · Spring Security 를 쓰는 실험은 돌리지 못해 출력과 풀이의 수가 서로 맞는지만 읽어서 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

### 06-public-key-and-signatures

본 것: `2-summary.md` 310줄 · `1-question.md` 18줄 · `3-answer.md` 76줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:67 | 이해 | "이 차이가 아래 §4의 핵심이다" → "아래 §5의 핵심이다" | 같은 메시지를 두 번 서명했을 때의 차이(난수 k)를 푸는 절은 "5. ECDSA와 Ed25519 — 서명마다 쓰는 비밀 난수 k"이고, 4절은 타원곡선의 점 덧셈이다(글 안의 가리킴 어긋남) | 고침 |
| `2-summary.md`:66 | 문장 | "RSA-3072은 384바이트" → "RSA-3072는 384바이트" | 조사(삼천칠십이 + 는) | 고침 |

대조해 맞은 것: RFC 8446 §4.4.3(`Transcript-Hash(Handshake Context, Certificate)` 에 서명) / SP 800-57 Part 1 Rev.5 표 2(112: k=2048 · f=224-255 / 128: k=3072 · f=256-383)와 설명 5("f (the size of n, where n is the order of the base point G)") / RFC 7748 §4.1 의 위수(2^252 + …) · §7("slightly under the standard 128-bit level. This is acceptable …") · RFC 8032("around the 128-bit security level") / RFC 8017 §8("Although no attacks are known against RSASSA-PKCS1-v1_5, … RSASSA-PSS is REQUIRED in new applications") · §7(RSAES-OAEP REQUIRED · v1_5 는 호환용) · §7.2(Bleichenbacher 대책 should) / RFC 6979 §1("Even slight biases in that process may be turned into attacks") · §3.2 의 HMAC_DRBG / RFC 8032 §5.1.6(`SHA-512(dom2(F, C) || prefix || PH(M))`) / Debian DSA-1571-1(2008-05-13 — "all DSA keys ever used on affected Debian systems for signing or authentication purposes should be considered compromised") / PS3 의 2차 보도(SiliconANGLE 2011-01-03 — 27C3 · fail0verflow · 서명마다 달라야 할 값이 고정). 장난감 RSA(n=3233 · φ=3120 · d=2753 · 65^d=588 · 588^17=65)와 장난감 곡선(1G ~ 20G · 위수 19)은 Python 으로 다시 계산해 글과 같았다. `openssl` 의 네 명령과 출력 문구(`Signature Verified Successfully` · `Signature Verification Failure` · `Verified OK` · `Verification failure` · 종료 코드 1 · Ed25519 서명 64바이트)는 이 PC 의 OpenSSL 3.0.13 에서 다시 돌려 같았다. 질문 3 · 5 · 6 의 수와 식이 정리 글 · 정답과 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 07-key-exchange-forward-secrecy

본 것: `2-summary.md` 244줄 · `1-question.md` 18줄 · `3-answer.md` 63줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:49 | 이해 | (그림 안) "이산 로그로 a·b를 구하면 풀리지만" → "이산 로그로 a나 b를 구하면 풀리지만" | 같은 그림이 `g^(ab)` 를 쓰고 있어 "a·b"가 곱으로 읽힌다. 풀리는 조건은 비밀 지수 둘 가운데 하나를 아는 것이다(정답 2: "이산 로그로 a 또는 b를 구하면 풀리고") | 고침 |
| `2-summary.md`:201 | 문장 | "DHE_EXPORT가 켜져 있으면(클라이언트는 아니어도)" → "(클라이언트에는 꺼져 있어도)" | NVD CVE-2015-4000: "when a DHE_EXPORT ciphersuite is enabled on a server but not on a client" — 무엇이 "아닌지"가 빠져 있었다 <https://nvd.nist.gov/vuln/detail/CVE-2015-4000> | 고침 |
| `2-summary.md`:172 | 낡음 | 코드 주석 "JDK 21에는 HKDF 공개 API가 없어 HMAC으로 구현하거나 라이브러리 사용"에 "JDK 25부터는 `javax.crypto.KDF` 가 있다"를 덧붙이는 안 | JEP 510 "Key Derivation Function API" — Status: Closed / Delivered · Release 25 <https://openjdk.org/jeps/510>. 글의 문장은 JDK 21 에 한정돼 있어 틀리지 않으므로 고치지 않았다 | 제안 |

대조해 맞은 것: RFC 8446 §1.2("Static RSA and Diffie-Hellman cipher suites have been removed; all public-key based key exchange mechanisms now provide forward secrecy") · 부록 E.1("as long as the session key itself has been erased" · "not satisfied when PSK is used in the \"psk_ke\" PskKeyExchangeMode") · §8.1("the corresponding PSKs are deleted upon use, then connections established using PSKs enjoy forward secrecy") · §4.1.3("provides limited protection against downgrade attacks … It does not provide downgrade protection when static RSA is used") · §4.4.3 / RFC 7748 §6.1(테스트 벡터의 K · "Both MAY check … whether K is the all-zero value" · "a key-derivation function that includes K, K_A, and K_B") / RFC 7919 의 `ffdhe2048` · `ffdhe3072` / RFC 5246 §7.4.7.1 · §7.4.2(DH_DSS · DH_RSA) · RFC 4279 / SP 800-57 Part 1 Rev.5 표 1(임시 키 합의 키 "One key-agreement transaction" · 정적 키 합의 키 "1 to 2 years") / NVD 의 CVE-2015-4000 · CVE-2014-0160 설명("as demonstrated by reading private keys"). 장난감 DH(8 · 19 · 2)는 다시 계산해 같았고, `openssl ciphers -v 'HIGH:!aNULL'` 의 `Kx=RSA` 줄(`AES256-GCM-SHA384` …)과 `'ECDHE+AESGCM'` 의 0줄도 이 PC 의 OpenSSL 3.0.13 에서 같았다. `s_server` / `s_client` 실험은 다시 돌리지 않았다(출력과 풀이 · 정답 4 가 서로 맞는다).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 08-password-storage-and-kdf

본 것: `2-summary.md` 300줄 · `1-question.md` 19줄 · `3-answer.md` 72줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:20 | 사실 | "(OWASP Password Storage Cheat Sheet 첫 문단)" → "(… 머리말)" | 빠른 해시가 맞지 않는다는 문장은 지금의 문서에서 머리말(Introduction)의 둘째 문단에 있다: "Fast hashing algorithms such as SHA‑256 are not suitable for password storage because they allow attackers to perform large numbers of guesses quickly." <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html> | 고침 |

대조해 맞은 것: OWASP 문서의 네 권고(Argon2id 19 MiB · t=2 · p=1 / scrypt 2^17 · r=8 · p=1 / bcrypt 는 레거시 · 10 이상 · 72바이트 / PBKDF2-HMAC-SHA256 600,000 — 오늘도 같다) · pepper("alone, it provides no additional secure characteristics" · "Peppers cannot be changed without knowledge of a user's password") · 두 방식 · "Upgrading the Work Factor" · "Upgrading Legacy Hashes" · bcrypt 선해시의 NUL 바이트와 password shucking / RFC 9106 §3.1(16바이트 RECOMMENDED) · §4(2 GiB · 64 MiB · 128비트 salt · 256비트 태그) · §1(Argon2id 의 첫 패스 앞 절반) · §5.3 태그 / RFC 7914 §12 벡터(Python `hashlib.scrypt` 로 다시 계산 — `fdbabe1c…cc0640`) / SP 800-63B-4 §3.1.1.2(15자 · 8자 · 64자 · 조합 규칙과 주기 변경 SHALL NOT · salt 32비트 · SP 800-132 SHOULD · 키 있는 해시 SHOULD · 하드웨어 보호 영역 SHOULD) / Okta 공지(2024-07-23 유입 · 2024-10-30 발견 · PBKDF2 · 52자 · 조건 넷) / NVD CVE-2025-22228(게시 2025-03-20 · 7.4 · CNA) · spring.io 공지(2025-03-19 · 수정판 일곱) / PyPI bcrypt 5.0.0(2025-09-25 · 변경 기록의 문장) / Spring Security 소스: `BCrypt.java` 의 6.4.4(모든 경로) · 6.5.0 · 7.1.1 · 지금의 `main`(`!for_check` — 검증 경로는 자른다) · `BCryptPasswordEncoder` 기본 강도 10 · `Argon2PasswordEncoder` 의 기본값(16 · 32 · 1 · 1<<14 · 2)과 클래스 주석 · `PasswordEncoderFactories` 의 `bcrypt` · `DelegatingPasswordEncoder` 의 예외. bcrypt 72바이트 실험은 이 PC 의 python3-bcrypt 3.2.2 로 다시 돌려 같았다(72 · 73 · 97 → True · 71 → False · 선해시 64바이트). 풀이의 셈(cost +2 ≈ 4배 · 약 60만 번 × 0.19초 ≈ 11만 배 · 100건 × 0.19초 ≈ 코어 19개 · 100 × 19 MiB ≈ 1.9 GiB · 한글 64자 = 192바이트)도 맞다.

돌리지 못한 것: Java 21 + Bouncy Castle 의 시간 재기와 Spring `BCrypt.java` 단독 컴파일 실험(소스의 검사 줄을 읽어 출력과 대조했다).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 09-randomness-and-key-management

본 것: `2-summary.md` 284줄 · `1-question.md` 18줄 · `3-answer.md` 75줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:93 · 94, `3-answer.md`:53 | 사실 | 키 수명 표의 대칭 데이터 암호화 키 · 키 포장 키: "2년 미만 / OUP + 3년 미만" → "2년 이하 / OUP + 3년 이하" (세 곳) | SP 800-57 Part 1 Rev.5 표 1 은 "≤ 2 years" · "≤ OUP + 3 years"다. PDF 에서 글자만 뽑으면 밑줄이 떨어져 "< 2 years"로 나오지만, 쪽을 그림으로 바꿔 보면 밑줄 친 "<"(≤)이고 본문 §5.3.6 도 대칭 데이터 암호화 키를 두고 "an originator-usage period of up to two years. A recipient-usage period of no more than three years beyond the end of the originator-usage period is recommended"라고 적는다 <https://doi.org/10.6028/NIST.SP.800-57pt1r5> | 고침 |
| `2-summary.md`:56 | 구조 | 절 제목 "2. 예측 가능한 난수가 보이는 모습 (자기 예제)"의 "(자기 예제)"를 "(직접 만든 예제)"로 바꾸거나 떼는 안 | 집필 지시의 낱말이 제목에 남았다(`02-threat-modeling` 에서 본문의 같은 낱말을 고쳤다). 제목은 학습 기록이 붙는 자리라 고치지 않았다 | 제안 |
| `2-summary.md`:53 · 274 | 사실 | SP 800-90A 가 Hash_DRBG · HMAC_DRBG · CTR_DRBG 를 정의한다 — 글이 이미 `[?]` 로 표시해 두었다 | 본문 PDF 를 열지 않았다(문서 쪽은 본문 없이 틀만 받아졌다) | 확인하지 못함 |

대조해 맞은 것: Java SE 21 `Random`("uses a 48-bit seed, which is modified using a linear congruential formula") · `SecureRandom`("The seed supplements, rather than replaces, the existing seed" · "A PRNG SecureRandom will not seed itself automatically if setSeed is called before any nextBytes or reseed calls" · `getInstanceStrong` 의 RSA 키 대목 · "may block … if the entropy source is /dev/random" · 스레드 안전) · `UUID.randomUUID` / `random(7)` 의 "Choice of random source" / SP 800-57 표 1 의 나머지 줄(서명 개인키 1 to 3 years · 마스터 키 About 1 year · 임시 키 합의 키) · §5.5.1 / AWS KMS "Rotate AWS KMS keys"(현재 키 재료만 · "does not rotate the data keys … or re-encrypt any data … will not mitigate the effect of a compromised data key" · 기본 365일 · CloudTrail 의 `RotateKey`) / GitHub 문서("first revoke or rotate the secret … you generally don't need to rewrite repository history" · 포크와 다른 사람의 클론) / FTC 보도자료(2018-04-12 — 수 셋 · 접근 키 · 2016년 11월 · 2017년 11월. 원 주소는 자동 요청을 막아 보관본으로 읽었다) / Debian DSA-1571-1(영향받은 키의 종류 · 0.9.8c-1 · "recreated from scratch") / FindSecBugs 의 `PREDICTABLE_RANDOM`. 실험 가운데 `Random(42)` 의 세 수(431130 · 392763 · 211248)와 `SHA1PRNG` + `setSeed(42)` 의 `d50ac288b90ede2e`, 기본 알고리즘 `NativePRNG` · 강한 알고리즘 `NativePRNGBlocking` 은 이 PC 의 JRE 8 에서도 같은 값이 나왔다(알고리즘이 판과 무관하다). 암호문 길이(평문 38 + 태그 16 = 54 · 포장 32 → 40)와 후보 수(1분 = 6만)도 맞다.

돌리지 못한 것: Java 21 의 봉투 암호화 실험과 git 이력 실험(출력과 풀이가 서로 맞는다).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 10-authentication-basics

본 것: `2-summary.md` 322줄 · `1-question.md` 18줄 · `3-answer.md` 87줄. 문제 없음.

대조해 맞은 것: OSTEP 54(principal · credential · what you know / have / are) / 23andMe 8-K/A(0.1% · 다른 사이트와 같은 아이디 · 비밀번호 · 서명일 2023-12-01 — 원 주소는 자동 요청을 막아 보관본으로 읽었다) / SP 800-63B-4(표지 July 2025) §3.2.5("Authenticators that involve the manual entry of an authenticator output (e.g., out-of-band and OTP authenticators) SHALL NOT be considered phishing-resistant" · 채널 바인딩과 검증자 이름 바인딩) · §3.1.3.3 · §3.2.9 · §3.2.2("no more than 100") · §3.1.3.2(푸시 수 제한 SHOULD · 인증 비밀 "at least six decimal digits (or equivalent)" SHALL) · §3.1.4.1 · §3.1.1.2 / RFC 4226 §5.3("masking the most significant bit … signed vs. unsigned modulo computations" · "MUST extract a 6-digit code at a minimum") · §7.3("MUST be across login sessions") · 부록 D / RFC 6238 §4 · §5.2("We RECOMMEND that at most one time step is allowed" · "MUST NOT accept the second attempt") · §6 · 정오표 2866(Verified — 32 · 64바이트 비밀) / WebAuthn Level 3(W3C Recommendation, 25 August 2026 · §1 "This scoping is enforced jointly by conforming User Agents and authenticators" · §4 의 Passkey · §6.1.1 의 서명 카운터) · Level 2(8 April 2021) / Uber 발표(September 19 — 구매했을 가능성 · 반복 로그인 · "Eventually, however, the contractor accepted one". 원 주소가 막혀 보관본으로 읽었다) / HIBP 의 범위 조회(해시의 앞 5글자) / Spring Security `main` 의 `hideUserNotFoundExceptions = true` · `"userNotFoundPassword"` · `mitigateAgainstTimingAttack`. 실험 표의 TOTP 24개 값(부록 B 의 18개 + 20바이트 키 열 6개)과 HOTP 셋은 Python 으로 다시 계산해 모두 같았다. 계정 열거 실험의 수(중앙값 차 0.8 ms · 흔들림 약 14 ms)와 풀이 · 정답 6 이 서로 맞는다.

돌리지 못한 것: Java 21 의 계정 열거 시간 재기(읽어서 대조).

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 02 의 합

본 줄 1,924 · 고침: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 2 · 제안 2 · 확인하지 못함 1. 질문의 글을 고친 곳은 없다.

### 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- NIST PDF 의 표에서 "≤"가 밑줄 친 "<"로 조판돼 있어 글자만 뽑으면 "<"로 읽힌다(SP 800-57 표 1). "미만 / 이하"가 걸린 수는 쪽을 그림으로 바꿔 보거나 본문의 문장("no more than")으로 다시 확인한다.
- `sec.gov` · `uber.com` · `ftc.gov` 는 자동 요청을 막는다 — 보관본(web.archive.org)으로 읽고 그렇게 적는다.
- 이 영역의 Java 실험 가운데 `java.util.Random` · `SHA1PRNG` · HMAC 계산처럼 판과 무관한 것은 JRE 8 의 `jjs` 나 Python 으로 다시 계산할 수 있다. 글 안에서 다른 절을 가리키는 번호("아래 §4")는 절 제목과 하나씩 맞춰 본다.

## 묶음 03 (2026-12-23) — 11 ~ 15

기준 `origin/main` = `a6b11ef7`(앞 묶음의 커밋 위에서 이어 작업). 검사: 검사기 테스트 · 동기화 스크립트 테스트 통과 · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 다섯 주제 모두 제목 줄 · 질문과 정답의 번호와 수(9 · 9 · 9 · 9 · 10) · 파일 목록이 `origin/main` 과 같다(질문 파일과 정답 파일은 한 글자도 바꾸지 않았다). 이 다섯 주제에도 `4-study.md` 가 없다.

다시 돌린 것: PKCE 의 S256 계산(Python 3) · JWT payload 를 읽는 셸 한 줄 · JCA 의 알고리즘 이름(`jjs`, JRE 8)은 다시 돌렸다. Java 21 실험(검증기 비교 · JWKS 캐시 · 가상 인가 서버 · `AccessDemo`)과 Chrome 실험은 돌리지 못해 출력과 그 아래 풀이의 수가 서로 맞는지만 읽어서 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.

### 11-sessions-and-cookie-security

본 것: `2-summary.md` 306줄 · `1-question.md` 18줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:91 | 이해 | "SOP와 쿠키의 경계가 다르다" → "동일 출처 정책(SOP, 21번)과 쿠키의 경계가 다르다" | 이 글에서 풀이 없이 처음 나온 줄임말 — 풀이는 `21-same-origin-and-cors` 에 있다 | 고침 |
| `2-summary.md`:47 | 질문정답 | "유휴 만료: 마지막 요청 뒤 일정 시간." → "마지막 요청 뒤 일정 시간이 지나면 끝. 자리를 비운 채 열려 있는 세션을 닫는다." | 질문 8 이 "각각 무엇을 막나"를 묻는데 정리 글에는 절대 만료가 막는 것만 있었다. 정답 8 의 문장("자리를 비운 공용 PC의 세션을 닫는다")에 맞춤 | 고침 |

대조해 맞은 것: 6265bis 초안은 오늘도 22판(2025-12-01)이고 IESG 상태가 "RFC Ed Queue"(편집자 상태 "In Final Review")라 "RFC 편집 대기 중"이 그대로 맞다 <https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/> — §4.1.3 접두 · 알 수 없는 `SameSite` 값의 기본 강제 모드 · §5.6.7.2 "a cookie age of 2 minutes or less to be a reasonable limit"(MAY · SHOULD) · `https` 와 `localhost` 의 예 / RFC 6265 §8.5 "Cookies do not provide isolation by port" / Chromium "SameSite Updates"의 2020-07-14 · 2020-08-11 문장과 Lax + POST 임시 조치 / OWASP Session Management Cheat Sheet(64비트 · 이름 `id` · 권한 수준이 바뀔 때 재발급 · `__Host-` 권장 · 유휴와 절대 만료) / Spring Security Session Management(`changeSessionId` 가 Servlet 3.1 이상의 기본) / Spring Boot 공통 프로퍼티(`server.servlet.session.timeout` 기본 `30m` · `tracking-modes` · `cookie.same-site`). 실험 출력과 "관찰" 줄 · 정답 4 의 표가 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 12-tokens-and-jwt

본 것: `2-summary.md` 278줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:149 | 사실 | 취약 예의 `Mac.getInstance("Hmac" + alg.substring(2))`(= `"Hmac256"`) → `"HmacSHA" + alg.substring(2)`(= `"HmacSHA256"`) | `Hmac256` 은 JCA 에 없는 이름이다 — JRE 8 에서 `Mac.getInstance("Hmac256")` 은 `NoSuchAlgorithmException`, `"HmacSHA256"` 은 통과(다시 돌림). 바로 아랫줄도 `"HmacSHA256"` 을 쓴다 | 고침 |
| `2-summary.md`:136 · 188 | 이해 | 차단 목록의 TTL 이 글 안에서 어긋남 — 115줄과 표(109줄)는 "exp + 시계 여유", 136줄은 "남은 수명 · `EX <exp-now>`", 188줄의 주석은 "TTL = exp − now" → 두 곳을 "남은 수명에 시계 여유를 더한 값 · `EX <exp-now+여유>`" · "TTL = exp − now + 시계 여유"로 | 115줄이 스스로 "`exp`에 바로 지우면 여유 구간 동안 폐기 토큰이 다시 통과한다"고 적고, 정답 7 도 "TTL(= exp − 지금 + 시계 여유)"다 | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:115 의 문장 차례("…지워도 된다. `exp`에 바로 지우면 … 다시 통과한다. 그래서 크기가 … 제한된다." → "…지워도 된다. 그래서 크기가 … 제한된다. `exp`에 바로 지우면 … 다시 통과하므로 여유까지 기다린다." — "그래서"가 앞앞 문장을 받고 있었다).

대조해 맞은 것: RFC 7519 §4.1.4 · §4.1.5("usually no more than a few minutes") · §7.2(MUST 거부 · 알고리즘 SHOULD) / RFC 8725 §2.1 · §2.2 · §2.7 · §3.1("each key MUST be used with exactly one algorithm") · §3.5 · §3.8 ~ §3.12 의 절 번호와 내용 / NVD CVE-2015-9235(설명 문장 · CVSS 3.0 9.8) · CVE-2022-21449(17.0.2 · 18 · CVSS 3.1 7.5) / Spring Security main 소스(`JwtValidators.createDefault` 의 셋 · `createAtJwtValidator` · `JwtTimestampValidator` 의 60초 · `allowEmptyExpiryClaim = true` · 오류 문구 둘 · `NimbusJwtDecoder` 의 기본 `RS256`) / 진단용 셸 한 줄(다시 돌려 payload 가 나옴). RFC 8725 를 고쳐 쓰는 초안(`draft-ietf-oauth-rfc8725bis` 10판)이 "RFC Ed Queue"에 있다 — 아직 RFC 가 아니라 글의 절 번호는 그대로 두었다. 새 RFC 로 나오면 절 번호를 다시 맞춰야 한다 <https://datatracker.ietf.org/doc/draft-ietf-oauth-rfc8725bis/>.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 13-jwks-and-key-rotation

본 것: `2-summary.md` 272줄 · `1-question.md` 18줄 · `3-answer.md` 69줄. 문제 없음.

대조해 맞은 것: OIDC Core §10.1("multiple keys … a kid value MUST be provided") · §10.1.1(재량 · 낯선 `kid` 재페치 · "SHOULD retain recently decommissioned signing keys for a reasonable period") / OIDC Discovery 의 `jwks_uri`(REQUIRED · https MUST · 서명과 암호화 키가 함께면 `use` REQUIRED) / RFC 7517 §4.5 · RFC 7515 §4.1.4 · RFC 7518 §6.3.1 / RFC 8725 §2.9 · §3.10 / Nimbus `JWKSourceBuilder`(master — 5분 · 15초 · 30초 · 30초, 기본 켜짐 셋 · 꺼짐 둘) · `JWKSetBasedJWKSource.get`(`referenceComparison`) · `DefaultJWTProcessor` 의 문구 / Spring Security main 의 `jwkSource()`(`refreshAheadCache(false)` · `rateLimited(false)`) · 오류 문구의 틀 / 원본 `foundations/security/jwks.md` 의 §1 ~ §6 과 `[Claude 추가]` 의 문장. 실험 A ~ D 의 출력과 풀이의 수(500건 · t=600 · 페치 1 · 2회 · t=2590 · 1400건) · 정답 3 · 5 의 수가 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 14-oauth2-and-oidc

본 것: `2-summary.md` 297줄 · `1-question.md` 18줄 · `3-answer.md` 79줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:258 | 질문정답 | "비교를 느슨하게 바꾸지 않는다." 뒤에 "접두·정규화 비교를 허용하면 같은 접두를 쓰는 다른 발급자(여러 테넌트를 두는 IdP의 다른 테넌트 등)의 토큰을 받아들일 수 있다."를 덧붙임 | 질문 9 가 "느슨하게 바꾸면 안 되는 이유"를 묻는데 그 답(정답 9)이 정리 글에 없었다 | 고침 |

문장 다듬기: 1줄 — `2-summary.md`:15("서명 생략(`alg=none`)은 인가 코드 흐름처럼 인가 엔드포인트가 ID 토큰을 주지 않고, 클라이언트가 등록 때 명시 요청한 경우에만 허용된다" → "…은 두 조건이 모두 맞을 때만 허용된다. 인가 코드 흐름처럼 인가 엔드포인트가 ID 토큰을 주지 않는 흐름이고, 클라이언트가 등록 때 `none`을 명시해 요청한 경우다" — 두 조건이 한 문장에 엉켜 읽혔다. OIDC Core §2 의 문장과 뜻이 같다).

대조해 맞은 것: RFC 9700 §2.1(정확 일치 MUST · localhost 포트 예외 · CSRF 의 세 갈래) · §2.1.1(공개 MUST · 기밀 RECOMMENDED · "S256 is the only such method" · AS 는 PKCE 지원 MUST · 다운그레이드) · §2.1.2 · §2.3 · §2.4 · §4.11 / RFC 6749 §4.1.2(10분 RECOMMENDED · 재사용 MUST 거부 · SHOULD 폐기) · §4.1.2.1 · §5.1 · §5.2 / RFC 7636 §4.1 과 부록 B(다시 계산해 challenge 일치) / RFC 6750 §3.1 / OIDC Core §2(`alg` none 의 조건 · `iat` REQUIRED · `auth_time` · `amr`) · §3.1.3.7 의 항목 / Spring Security 소스(main · 7.0.x 의 `requireProofKey = true` · 6.5.x 는 기본 false · 6.4.x 에는 `ClientSettings` 가 없음 · 인가 코드가 아니면 false · `DefaultOAuth2AuthorizationRequestResolver` 의 nonce 해시와 PKCE 조건 · `OidcIdTokenValidator` 의 문구) / 원본 `foundations/security/oidc.md` 의 절과 `[Claude 추가]`. 글이 "main = 7.2.0-SNAPSHOT, 2026-10-07 조회"라고 날짜를 달아 적은 곳은 그대로 두었다(오늘의 main 은 7.3.0-SNAPSHOT 이지만 적힌 사실은 오늘의 main 에서도 같다).

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 0 · 확인하지 못함 0.

### 15-access-control-models

본 것: `2-summary.md` 324줄 · `1-question.md` 19줄 · `3-answer.md` 81줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:222 · 322 | 낡음 | "Spring Security 7.1 문서 Method Security" → "7.2 문서" (두 곳) | 같은 주소가 지금 7.2.1 문서를 낸다(쪽의 판 표시 `7.2.1`). 글이 든 내용(`@PostAuthorize("returnObject.owner == authentication.name")` · 거부 시 `AccessDeniedException` → 403 · "@PostAuthorize is not recommended for classes that perform database writes" · `@EnableTransactionManagement` 를 앞에)은 7.2.1 에도 그대로 있다 <https://docs.spring.io/spring-security/reference/servlet/authorization/method-security.html> | 고침 |
| `2-summary.md`:315 | 사실 | 근거 목록의 "55.6 RBAC" → "55.6 접근 제어 장치의 실제(RBAC가 여기서 나온다)" | OSTEP 55장의 55.6 절 이름은 "Practicalities Of Access Control Mechanisms"이고 RBAC 는 그 절 안의 한 대목이다 <https://pages.cs.wisc.edu/~remzi/OSTEP/security-access.pdf> | 고침 |

대조해 맞은 것: OWASP Top 10 2021 A01("Moving up from the fifth position, 94% of applications were tested …" · 3.81% · CWE 34) · 2025 A01("100% of the applications tested were found to have …" · 최대 커버리지 100.00% · 3.74% · CWE 40 · CWE-918) · 예방 항목 셋과 기록 항목 / OWASP API 2023 API1 · API5 와 "Write tests to evaluate …" / OWASP Authorization Cheat Sheet / CWE-639 의 이름 / RFC 9562 §8("MUST NOT be used as security capabilities") / RFC 9110 §15.5.4(MAY) / Saltzer–Schroeder 의 두 문장 / OSTEP 55.3 · 55.4(열쇠 · 표의 비유 · 회수의 쉬움과 어려움) / NIST SP 800-162 의 PEP · PDP / NIST RBAC 쪽(2000 통합 모델 · 359-2004 · 359-2012) / Zanzibar 논문(초록의 수 · 표 1 · 그림 1 · §2.2 의 예 A · B 와 zookie · §2.3.1 의 합집합 · 교집합 · 제외). 실험 출력과 "관찰" 줄 · 정답 4 · 5 가 서로 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 다음 묶음이 알아야 할 것 (묶음 03 뒤)

- 이 묶음의 결함은 사실의 틀림보다 **글 안의 어긋남**이었다 — 한 절이 고쳐 적은 규칙(차단 목록의 TTL 에 시계 여유를 더한다)이 같은 글의 다른 절 · 코드 주석에는 옛 꼴로 남은 것, 질문이 묻는 "왜"의 답이 정답에만 있는 것. 수 · 식이 글 안에 두 번 넘게 나오면 서로 맞춰 본다.
- 초안 둘이 "RFC Ed Queue"에 있다 — `draft-ietf-httpbis-rfc6265bis`(22판) · `draft-ietf-oauth-rfc8725bis`(10판). RFC 로 나오면 `11` · `12` · `13` 과 뒤의 `17` · `20` 이 든 절 번호와 "초안"이라는 말을 다시 맞춰야 한다. 뒤 주제가 이 둘을 들면 datatracker 의 상태를 한 번 연다.
- Spring 문서 주소는 "지금의 판"을 낸다(오늘 7.2.1). 글에 "7.1 문서"라고 박힌 곳은 내용이 그대로인지 보고 판 번호만 고친다. "main, 2026-10-07 조회"처럼 날짜를 단 소스 인용은 그대로 둔다.
- 코드 예의 JCA 이름 · 셸 한 줄은 JRE 8 의 `jjs` 와 bash 로 돌려 볼 수 있다.

## 묶음 04 (2026-12-23) — 16 ~ 20

기준 `origin/main` = `a6b11ef7`. 검사: 검사기 테스트 둘 통과(335 · 35) · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 다섯 주제 모두 제목 줄 · 질문과 정답의 번호와 수(10 · 10 · 9 · 9 · 9) · 파일 목록이 `origin/main` 과 같다(질문 파일과 정답 파일은 한 글자도 바꾸지 않았다). 다섯 주제에 `4-study.md` 는 없다. 받아 둔 원문은 저장소에 싣지 않았다.

돌리지 못한 것: 글의 Java 21 · PostgreSQL 17 · headless Chrome 실험은 다시 돌리지 못했다(출력과 "관찰" 줄 · 정답의 수가 서로 맞는지만 읽어 대조). 다시 계산한 것: 16번의 생일 경계 표(비트 다섯의 50% 지점과 k=10⁶ 의 확률) · 기대 충돌 쌍 1.16 · 69% · 5.4×10⁻¹¹ · 23명의 50.7% · v7 의 앞 48비트 `01a113a8ec00` = 2026-10-07T00:00:00Z(Python 3) · 18번의 JNDI 필터 치환 `(uid=\2a\29\28objectClass=\2a)` 와 `LIKE` 이스케이프 한 줄(JRE 8 `jjs`).

### 16-identifiers-and-enumeration

본 것: `2-summary.md` 275줄 · `1-question.md` 19줄 · `3-answer.md` 80줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:142 | 사실 | "카운터 넘침 때 타임스탬프를 실제보다 앞당기는 것도 허용(MAY)" → "실제 시각보다 큰 값으로 올리는 것도 허용(MAY)" | RFC 9562 §6.2 "Counter Rollover Handling": "implementations MAY increment the timestamp ahead of the actual time and reinitialize the counter" — 값을 키우는 쪽인데 "앞당기다"는 이른 쪽으로 읽힌다 <https://www.rfc-editor.org/rfc/rfc9562> | 고침 |
| `2-summary.md`:161 | 사실 | 코드 주석 "20비트 남짓" → "약 20비트" | log₂(10⁶) = 19.93 — 20 에 조금 못 미친다("남짓"은 넘는 쪽). 정답 7 은 "≈ 20비트" | 고침 |
| `2-summary.md`:26 | 이해 | "접근 제어 코드 오류로 인터넷에 노출된 API가 우회됐다고 주장했다" → "인터넷에 노출된 API의 접근 제어가 코드 오류로 약해져 우회됐다고 주장했다" | 우회된 것은 API 가 아니라 접근 제어다 — iTnews: "The ACMA alleges that Optus did have access controls in place for the API, but inadvertently weakened one with a code change, allowing it to be bypassed." <https://www.itnews.com.au/news/optus-breach-allegedly-enabled-by-access-control-coding-error-608985> | 고침 |
| `2-summary.md`:26 · 213 · 273 | 사실 | Optus 의 "고객 식별자가 순차" — 글이 이미 `[?]` 로 표시해 두었다 | ACMA 의 소장 원문을 열지 못했다(보도에는 순차 식별자 대목이 없다) | 확인하지 못함 |

대조해 맞은 것: RFC 9562 §5.4 · §5.7(74비트 · 밀리초 미만 시각과 카운터 MAY) · §6.7(영향이 큰 충돌의 예) · §6.9(CSPRNG SHOULD) · §8(SHOULD NOT · MUST NOT · "very small attack surface" · 보안 용도면 v4 SHOULD) / ULID 명세(48 + 80비트 · 26자 · I L O U 제외 · "Within the same millisecond, sort order is not guaranteed" · 단조 모드의 +1 과 예 둘) / NIST SP 800-107 Rev.1 §4.1(충돌 저항 L/2) / git 문서 hash-function-transition(2017-02-23 SHAttered · "Git v2.13.0 and later … hardened SHA-1 … but SHA-1 is still weak") / PostgreSQL 시퀀스 함수 문서(롤백 · `ON CONFLICT` 로 빈 번호) / OWASP API1:2023("random and unpredictable values as GUIDs") · Authorization Cheat Sheet 의 절 이름 / Java 21 `UUID.randomUUID()` 의 문장 / iTnews 보도의 "dormant and not in use" · "tens of thousands of different IP addresses" / RFC 6749 §10.4. 실험 출력과 "관찰" 줄 · 정답 3 · 4 · 5 의 수가 서로 맞는다.

갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 17-refresh-token-rotation-and-revocation

본 것: `2-summary.md` 344줄 · `1-question.md` 19줄 · `3-answer.md` 74줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:228 ~ 229 | 낡음 | "열람한 이 클래스에는 재사용 시 패밀리 전체를 폐기하는 분기가 없었다 … (2026-10-07 열람)" 아래에 한 줄을 덧붙임 — 2026-12-23 의 main 에는 `OAuth2TokenSingleUseRegistry`(`@since 7.0.9`)가 있어, 같은 refresh 토큰이 처리 중에 한 번 더 오면 뒤의 요청을 `invalid_grant` 로 거부하고 먼저 온 요청이 방금 발급한 토큰도 무효로 한다. 동시 사용에 한한 분기이고, 처리가 끝난 뒤의 재사용에 패밀리를 폐기하는 분기는 여전히 없다 | Spring Security main `OAuth2RefreshTokenAuthenticationProvider`: "The refresh token MUST NOT be processed more than once at any time, including when it is used concurrently." · "The refresh token was used concurrently. Revoke the tokens that were just issued." · `OAuth2TokenSingleUseRegistry` 의 주석 "The default Cache is in-memory and therefore only works in a single-node setup." 이 클래스를 더한 커밋은 2026-10-08 에 쓰여 2026-10-16 에 커밋됐고(글이 연 날보다 뒤) 7.1.4 · 7.2.1 태그에도 있다(7.2.0 에는 없다). 날짜를 단 옛 문장은 그대로 두었다 <https://github.com/spring-projects/spring-security> | 고침 |
| `2-summary.md`:172 | 이해 | 폐기 목록 "항목을 토큰의 남은 수명만큼만 둔다" 뒤에 "(검증기가 `exp`에 시계 여유를 두면 그 여유만큼 더 — 12번)" | `12-tokens-and-jwt` 는 같은 목록의 TTL 을 "남은 수명 + 시계 여유"로 적는다(`exp` 에 바로 지우면 여유 구간에 폐기 토큰이 다시 통과) — 두 글이 어긋나 있었다 | 고침 |
| `2-summary.md`:76 · 298, `3-answer.md`:47 | 구조 | 그림과 장애 3 · 정답 7 의 "TTL = 남은 수명" 세 곳도 "+ 시계 여유"로 맞추는 안(정답 글과 그림까지 바꾸는 일이라 이번에는 풀이가 있는 172줄에만 적었다) | 위와 같음 | 제안 |
| `2-summary.md`:155 · 165, `3-answer.md`:48 | 사실 | 실험 4 의 "539초"가 "비밀번호 변경 1초 뒤에 남은 시간"이라는 풀이 | 실험 코드가 저장소에 없어 다시 계산하지 못했다(출력의 수와 글의 수는 서로 맞는다) | 확인하지 못함 |

대조해 맞은 것: RFC 10017 은 실제로 발행된 문서다(BCP 212 · 2026-08) — §5.1.2 · §5.1.3(숨은 iframe · 짧은 수명 · 회전 · DPoP 가 듣지 않음) · §6("decreasing order of security") · §6.1.2.2 · §6.1.2.3 · §6.1.3.2(MUST 둘 · SHOULD 넷 · `__Host-Http-` · 쿠키 내용 암호화 SHOULD) · §6.3.2.3(MUST NOT 과 10분 · 8시간 · 7시간 50분의 예) · §8.4 · §8.5 <https://www.rfc-editor.org/rfc/rfc10017> / RFC 9700 §4.14.1 · §4.14.2(public client MUST · 구현 노트의 MUST · 보안 사건 MAY · 비활성 만료 SHOULD) / RFC 6749 §5.2 · §6(MUST discard) · §10.4 / RFC 7009 §2(MUST · SHOULD) · §2.1(SHOULD also invalidate) · §3 / Auth0 문서(패밀리 무효화 · 재사용 로그 · leeway: "By default leeway is disabled. Configurable in seconds." · "Only the previous token can be reused") / MDN Web Locks(보안 컨텍스트 · 워커) / Spring Security main `TokenSettings`(5분 · 60분 · `reuseRefreshTokens(true)`) · `OAuth2RefreshTokenGenerator`(`issuedAt.plus(refreshTokenTimeToLive)`). 실험 출력과 "관찰" 줄 · 정답 4 · 6 이 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 18-injection

본 것: `2-summary.md` 253줄 · `1-question.md` 18줄 · `3-answer.md` 69줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:104 | 이해 | "문자열 매칭(정적 분석 도구가 "…흐름"을 찾는 것)은 데이터 흐름 분석이다" → "정적 분석 도구가 "…흐름"을 찾는 일은 글자를 맞춰 보는 문자열 매칭이 아니라 데이터 흐름 분석이다" | 앞 문장은 "문자열 매칭 = 데이터 흐름 분석"으로 읽혀 뜻이 엇갈린다. 가리키는 글 `engineering-practice/15` 가 이 검출을 오염 분석(데이터 흐름 그래프의 추적)으로 풀고, 바인딩한 쪽은 걸리지 않았다고 적는다 | 고침 |

대조해 맞은 것: OWASP Top 10 2021 A03(나열된 인젝션의 종류 · CWE-79 · 89 · 77 · 78 · 90 이 목록에 있음 · "This is not a complete defense as many applications require special characters" · "SQL structures such as table names, column names, and so on cannot be escaped" · ORM) · 2025 의 A05 Injection / RFC 4515 §3(다섯 글자의 `\2a` · `\28` · `\29` · `\5c` · `\00`) / PostgreSQL 17 문서 53.2.3("Query planning typically occurs when the Bind message is processed") · 9.7.1("The default escape character is the backslash") / pgjdbc 문서(`preferQueryMode` 기본 `extended` · `simple` 은 parse · bind 없음) / Jakarta Persistence 3.2 §3.11.11.4("The use of named parameters is not defined for native SQL queries. Only positional parameter binding …") / FindSecBugs 의 규칙 이름 둘. JNDI 필터 인자의 치환과 `LIKE` 이스케이프는 다시 돌려 글과 같았다. 실험 A · B 의 출력과 풀이 · 정답 2 · 4 · 5 가 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 19-xss-and-csp

본 것: `2-summary.md` 245줄 · `1-question.md` 18줄 · `3-answer.md` 55줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:165 · 170 ~ 171 | 낡음 | "Spring Security가 nonce를 만들어 넣지 않는다 … 직접 둔다" → "7.1까지는"으로 한정하고, 7.2 부터의 동작을 한 줄 덧붙임(`policyDirectives` 의 `{nonce}` 자리를 요청마다의 nonce 로 바꾼다 · 요청 속성 `_csp` · `{random}` 같은 다른 글자는 지금도 그대로) | Spring Security 7.2.1 `ContentSecurityPolicyHeaderWriter` 의 주석 "this class replaces the {nonce} placeholder in the policyDirectives with a real nonce value read from a servlet request attribute" · `ContentSecurityPolicyNonceGeneratingFilter`(`@since 7.2` · "a secure random nonce value with 128-bit entropy and encode it as a Base64 string without padding" · 속성 이름 `_csp`) · `HeadersConfigurer` 가 CSP 를 설정하면 이 필터를 넣는다. 7.1.1 태그의 같은 클래스에는 자리표가 없다 <https://github.com/spring-projects/spring-security> | 고침 |
| `2-summary.md`:149 | 이해 | "실험 3에서 봤듯" → "동작·원리 2절의 실험에서 봤듯" | 이 글에 "실험 3"은 없다 — `javascript:` 가 통과한 실험은 동작·원리 2절(실험 목록의 B)에 있다 | 고침 |
| `2-summary.md`:138 | 사실 | "이름에 "danger/bypass/unsafe"가 들어간다" → "`v-html`을 빼면 이름에 …" | 같은 문장이 든 넷 가운데 Vue 의 `v-html` 에는 그 낱말이 없다(글 안의 반례) | 고침 |
| `2-summary.md`:245 | 구조 | 실험 목록의 "코드: `scratchpad/…`" 줄을 지우는 안 — 저장소에 없는 자리를 가리킨다(`20` 의 같은 줄도) | `cs/README.md` §2(리프 폴더에는 실험 코드를 두지 않는다) — 읽는 사람이 따라갈 수 없는 경로 | 제안 |

대조해 맞은 것: OWASP XSS Prevention Cheat Sheet(HTML 본문의 다섯 글자 · "Always surround attribute values with … quotation marks" · 속성 이름 고정 · `textContent` 는 일반 요소에 · "Used as a defense-in-depth technique") · CSP Cheat Sheet 의 "defense in depth" / OWASP DOM Based XSS(쿼리 문자열의 예 · "URI fragments … is not sent to the server") / MDN 호환성 데이터 `api/TrustedHTML.json`(Chrome 83 · Firefox 148 · Safari 26) / W3C Trusted Types §2.3.5 · §3.5(기본 정책) / CSP Level 3(`'strict-dynamic'` 이 있으면 `'unsafe-inline'` 이 무시됨 · Report-Only 헤더) / WHATWG HTML 의 tokenization / Jakarta Tags 3.0 §4.1(`<c:out>` 의 기본 escape 와 `escapeXml` 을 `false` 로 끄기). 실험 출력과 풀이 · 정답 3 · 4 · 5 가 서로 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 20-csrf-and-samesite

본 것: `2-summary.md` 226줄 · `1-question.md` 18줄 · `3-answer.md` 52줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:54 ~ 55 | 사실 | "Chrome 80 롤아웃부터 SameSite 미지정 쿠키는 Lax로 취급된다" 아래에 풀이 한 줄 — 이 기본값은 Chrome 계열의 동작이고 Firefox 는 설정을 켜야 하며 Safari 는 지원하지 않는다 | MDN 호환성 데이터 `http/headers/Set-Cookie.json` 의 `SameSite.Lax_default`: chrome 80 · firefox 69(설정 `network.cookie.sameSite.laxByDefault`) · safari `false`. 브라우저를 가리지 않는 규칙처럼 읽혔다 <https://github.com/mdn/browser-compat-data> | 고침 |
| `2-summary.md`:167 | 이해 | 장애 1 의 원인("GET 상태 변경 + SameSite 미설정 … `<img>` 로 유발") 뒤에 조건을 덧붙임 — 미지정 쿠키가 `<img>` 요청에 붙으려면 브라우저에 Lax 기본값이 없고 제3자 쿠키도 막지 않아야 하며, Chrome 에서는 `SameSite=None` 이거나 최상위 내비게이션 GET 일 때다 | 같은 글의 실험이 Chrome 에서 미지정 쿠키 `s_default` 가 `<img>` GET 에 붙지 않았다고 적는다 — 장애의 원인과 실험이 어긋나 읽혔다. 처음 고친 문장은 "Lax 기본값이 없는 브라우저에서다"로만 적어 Safari · Firefox 에서는 늘 붙는 것처럼 읽혔다 — 출처 대조에서 제3자 쿠키 조건을 더했다. WebKit: "Cookies for cross-site resources are now blocked by default across the board." <https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/> · MDN: Firefox 의 기본 설정은 "gives third-party cookies a separate cookie jar per site" <https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies> | 고침 |
| `2-summary.md`:222 | 낡음 | "Spring Security Reference(7.0.x)" → "(7.2판)" | 같은 주소가 지금 7.2.1 문서를 낸다. 글이 든 내용(기본 `HttpSessionCsrfTokenRepository` · `XorCsrfTokenRequestAttributeHandler` 와 BREACH · `X-CSRF-TOKEN` · `_csrf` · `csrf.spa()`)은 7.2.1 에도 그대로 있다 <https://docs.spring.io/spring-security/reference/servlet/exploits/csrf.html> | 고침 |
| `2-summary.md`:227 | 구조 | 실험 목록의 "코드: `scratchpad/…`" 줄을 지우는 안(`19` 와 같음) | 저장소에 없는 자리 | 제안 |

대조해 맞은 것: 6265bis 초안은 오늘도 22판이고 IESG 상태가 "RFC Ed Queue"다(2026-12-23 조회) — §4.1.2.5("secure" 는 사용자 에이전트가 정한다) · §5.2 · 기본 강제 모드와 "Lax-allowing-unsafe" / WHATWG HTML 의 Sites 절 번호는 오늘도 7.1.1.1 / Chromium SameSite FAQ("This behavior will become the default during the Chrome 80 rollout" · "a cookie that is at most 2 minutes old will be sent on a top-level cross-site POST request" · "purely a temporary solution and will be removed in the future") / OWASP CSRF Prevention Cheat Sheet("Cross-Site Scripting (XSS) can defeat all CSRF mitigation techniques!" · 토큰의 세 성질 · "should not be transmitted in a cookie for synchronized patterns" · GET 으로 새는 자리 · `example.org.attacker.com` · "Custom Headers and CORS" · 로그인 폼 · 서명된 double-submit) / Spring Security main `CsrfFilter`(GET · HEAD · TRACE · OPTIONS) / RFC 6749 §10.12. 실험 출력과 풀이 · 정답 3 · 4 가 서로 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 다음 묶음이 알아야 할 것 (묶음 04 뒤)

- 이 묶음에서 가장 큰 것은 **날짜를 단 소스 인용이 그 사이 바뀐 것**이었다. "main, 2026-10-07 열람"이라고 적은 Spring Security 의 두 클래스가 그 뒤 몇 주 사이에 바뀌어(7.2 의 CSP nonce 자리표 · refresh 토큰의 동시 사용 분기) "직접 만들어야 한다"는 글의 결론이 낡았다. 날짜가 달려 있어도 "없다 · 해 주지 않는다 · 직접 붙여야 한다"는 문장은 오늘의 main 과 최신 태그를 한 번 연다. 옛 문장은 지우지 않고 판으로 한정한 뒤 오늘 본 것을 날짜와 함께 덧붙였다.
- 브라우저 동작을 한 브라우저(Chrome)의 실험으로 적은 문장은 MDN 호환성 데이터(`browser-compat-data` 의 JSON)로 다른 브라우저를 대조한다 — 뒤의 `21`(CORS) · `22` 에도 같은 꼴이 있을 수 있다.
- 6265bis 는 오늘도 22판 · "RFC Ed Queue"다. RFC 10017 이 `__Host-Http-` 의 근거로 다른 초안(`draft-ietf-httpbis-layered-cookies`)을 든다 — 쿠키 접두를 다루는 뒤 주제는 어느 문서를 근거로 드는지 본다.
- `19` · `20` 의 실험 목록 끝에 저장소에 없는 `scratchpad/…` 경로가 있다(제안으로 남김). 같은 날 쓴 뒤 주제(`21` ~ )에도 있으면 같은 제안으로 묶는다.
- 다른 영역에 알릴 것: `cs/foundations/security/identity-and-ids.md` 가 드는 GitHub OIDC 문서에 "2026-07-15 뒤에 만든 저장소는 소유자 · 저장소 ID 가 든 불변 `sub` 꼴을 기본으로 쓴다"는 대목이 생겼다(글의 "이름 claim 대신 수치 ID claim" 권고와 맞닿는다 — 고치지 않았다).

## 묶음 05 (2026-12-23) — 21 ~ 25

기준 `origin/main` = `a6b11ef7` · 묶음을 시작할 때의 작업 트리 = `46333d1d`. 검사: 검사기 테스트 둘 통과(335 · 35) · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 다섯 주제 모두 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록이 `origin/main` 과 같다(질문 파일은 한 글자도 바꾸지 않았다). 다섯 주제 모두 `4-study.md` 가 없다.

돌려 본 것: `24` 의 실험 넷(카나리 · `GNU_STACK` · PIE · over-read 와 UAF 의 일반 빌드와 ASan 빌드)을 이 PC 의 gcc 13.3.0 으로 다시 돌려 글의 출력 · exit 코드와 같았다. `25` 의 실험(락파일의 integrity 기록 · 내용을 바꾼 tarball 의 `EINTEGRITY` · 같은 캐시에서는 경보 없이 옛 바이트 설치)은 Node 18.19.1 / npm 9.2.0 으로 다시 돌려 같은 동작을 보았다(글은 Node 22 · npm 10 — 판이 달라 경고 줄의 머리말 `npm WARN` · `npm ERR!` 만 다르다). 돌리지 못한 것: `21` 의 headless Chrome 실험 · `22` · `23` 의 Java 21 실험(이 PC 에 JDK 가 없다) — 출력과 풀이가 서로 맞는지만 읽어서 대조했다.

### 21-same-origin-and-cors

본 것: `2-summary.md` 209줄 · `1-question.md` 18줄 · `3-answer.md` 50줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:164 | 사실 | "쿠키 자체는 `SameSite=None; Secure`여야 교차 사이트에 실린다" 뒤에 한 문장 — 제3자 쿠키를 막는 브라우저(Safari 의 기본 설정 등)에서는 그렇게 해도 실리지 않는다 | 이 속성은 필요한 조건이지 넉넉한 조건이 아니다 — WebKit: "Cookies for cross-site resources are now blocked by default across the board." <https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/> (`20` 의 묶음 04 고침과 같은 근거) | 고침 |
| `2-summary.md`:15 | 문장 | "`http`·`https` 같은 URL 기준이다" → "이 세 요소로 출처가 정해지는 것은 `http`·`https` 같은 URL이다" | 무엇의 기준인지가 빠진 문장 — RFC 6454 §4 는 이름 권한(호스트)이 없는 URI 뿐 아니라 구현이 지원하지 않는 스킴에도 고유 식별자를 주고 `file` 은 구현에 맡긴다. 그래서 처음 고친 "호스트가 있는 URL"은 넓어 뺐다(Node 의 `new URL("foo://a.b/x").origin` 은 `null`) <https://www.rfc-editor.org/rfc/rfc6454> | 고침 |
| `2-summary.md`:209 | 구조 | 실험 목록의 "코드: `scratchpad/…`" 줄을 지우는 안(`19` · `20` 과 같은 제안) | 저장소에 없는 자리 | 제안 |

대조해 맞은 것: WHATWG Fetch(2026-12-23 받음) — credentials mode "Unless stated otherwise, it is "same-origin"" · "If max-age is failure or null, then set max-age to 5" · 그 다음 줄의 "imposed limit"(브라우저마다의 상한) · CORS-preflight cache 는 오늘도 §4.9 이고 항목이 (network partition key · origin · URL · max-age · credentials · method · header name) · preflight 는 "ok status"(200 ~ 299)여야 한다 <https://fetch.spec.whatwg.org/> / Spring Framework 문서의 "Wildcards are not authorized in allowedOrigins, but alternatively the allowedOriginPatterns property may be used" <https://docs.spring.io/spring-framework/reference/web/webmvc-cors.html> / RFC 6454 §4. 실험 출력과 풀이 · 정답 2 · 4 · 5 · 6 이 서로 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 22-ssrf

본 것: `2-summary.md` 219줄 · `1-question.md` 18줄 · `3-answer.md` 50줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:23 | 질문정답 | "실험 `guarded=DENY host=...`" → "실험에서 같은 호스트의 `https` URL이 `guarded=DENY host=...`로 거부됐다(질문의 `http` URL은 `https`만 허용하는 가드에서 그보다 앞선 스킴 단계에 걸린다)" | 질문 4 의 URL 은 `http://` 이고 실험의 줄은 `https://` 다. 정리 글의 가드는 스킴을 먼저 보므로(`2-summary.md` 의 실험: `http://169.254.169.254/…` 가 `DENY scheme=http`) 질문의 URL 이 `host=` 로 거부된 것처럼 읽히면 실험과 어긋난다 | 고침 |
| `2-summary.md`:51 | 이해 | "`naive`(…)는 허용 목록을 쉽게 속는다: `...attacker.test`가 `partner.example`을 포함하면 통과" → "…는 쉽게 속는다: `...attacker.test`로 끝나는 호스트라도 문자열에 `partner.example`이 들어 있으면 통과한다" | "허용 목록을 속는다"는 말이 서지 않는다(깨진 문장) | 고침 |
| `2-summary.md`:37 | 구조 | 절 제목 "방어는 "요청/객체를 거부하는 것"을 보인다"의 "객체"는 이 주제에 없는 낱말이다(`23` 과 함께 쓴 틀의 흔적으로 보인다) — "방어는 "요청을 거부하는 것"으로 보인다" 꼴로 바꾸는 안 | 제목은 불변식 1 의 자리 | 제안 |
| `2-summary.md`:219 | 구조 | 실험 목록의 "코드: `scratchpad/…`" 줄을 지우는 안 | 저장소에 없는 자리 | 제안 |

대조해 맞은 것: OWASP Top 10 2021 A10("SSRF flaws occur whenever a web application is fetching a remote resource without validating the user-supplied URL" · "even when protected by a firewall, VPN" · "Do not send raw responses to clients" · "Disable HTTP redirections" · "Be aware of the URL consistency to avoid attacks such as DNS rebinding and … TOCTOU" · "Do not mitigate SSRF via the use of a deny list or regular expression. Attackers have payload lists, tools, and skills to bypass deny lists.") · 2025 A01 이 CWE-918 을 든다 / CWE-918 의 "expected destination" / AWS "Use IMDSv2"("PUT requests are rejected if they contain an X-Forwarded-For header" · "By default, the response to PUT requests has a response hop limit (time to live) of 1") · "Configure instance metadata options for new instances"(계정 기본값이면 2 · 무선호 + `ImdsSupport: v2.0` 이면 2 아니면 1 · 컨테이너 환경 권장 2) / OpenJDK jdk21u `HttpURLConnection.followRedirect0` 의 `if (!url.getProtocol().equalsIgnoreCase(locUrl.getProtocol())) return false;`. 코드 예 `isInternal` 은 읽어서 대조했다(100.64/10 과 fc00::/7 의 비트 식이 맞다). 실험 출력과 풀이 · 정답 5 · 6 · 7 이 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 23-deserialization-and-parser-attacks

본 것: `2-summary.md` 332줄 · `1-question.md` 17줄 · `3-answer.md` 82줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:85 | 질문정답 | "결과는 `ALLOWED`·`REJECTED`·`UNDECIDED` 셋이다" 뒤에 — 어느 패턴에도 맞지 않으면 `UNDECIDED`이고 `ObjectInputStream`은 `UNDECIDED`를 거부로 치지 않으므로 그 클래스는 그대로 읽힌다 | 질문 3("끝의 `!*`를 빼면")의 답이 정답에만 있고 정리 글에 없었다. OpenJDK jdk21u `ObjectInputStream.filterCheck`: `if (serialFilter != null && (status == null \|\| status == ObjectInputFilter.Status.REJECTED)) throw new InvalidClassException("filter status: " + status, ex);` — `UNDECIDED` 는 통과한다 <https://github.com/openjdk/jdk21u/blob/master/src/java.base/share/classes/java/io/ObjectInputStream.java> | 고침 |
| `2-summary.md`:117 · 171 | 낡음 | 관찰 2 의 JDK 21 기본 한도 뒤에 — 이 기본값은 판마다 다르다 · JDK 25 의 `java.xml` 모듈 문서에는 셋이 2,500 · 100,000 · 100,000 으로 낮아져 있다(2026-12-23 열람) / 171줄 "(JDK 64,000)" → "(JDK 21 기본 64,000)" | JDK 25 `java.xml` 모듈 문서의 표: `jdk.xml.entityExpansionLimit` 2500 · `jdk.xml.totalEntitySizeLimit` 100000 · `jdk.xml.entityReplacementLimit` 100000. JDK 21 의 같은 표는 64000 · 5x10^7 · 3x10^6(글의 값과 같다) <https://docs.oracle.com/en/java/javase/25/docs/api/java.xml/module-summary.html>. 어느 판에서 바뀌었는지는 열어 보지 않아 적지 않았다 | 고침 |
| `2-summary.md`:56 ~ 61 | 사실 | 실험 출력에서 `Job` 바이트를 두 번 읽는데(`성공: Job` 과 `ClassCastException`) `[Job.readObject 실행]` 줄은 한 번만, 그것도 첫 `Job 바이트` 줄보다 앞에 찍혀 있다 | 실험 코드가 저장소에 없고 이 PC 에 JDK 가 없어 다시 돌리지 못했다 — 출력의 차례가 버퍼링 때문인지 기록을 줄인 것인지 알 수 없다(실험 기록은 지어 고치지 않는다) | 확인하지 못함 |

대조해 맞은 것: NVD(2026-12-23 API 조회) — CVE-2021-44228 의 설명 문장 · 게시 2021-12-10 · 10.0 · KEV 2021-12-10 / 45046(9.0 · `$${ctx:loginId}`) / 45105(5.9 · "uncontrolled recursion from self-referential lookups") / 44832(6.6 · "2.17.1, 2.12.4, and 2.3.2") / CVE-2022-1471(NVD 9.8 · Google 8.3 · "upgrading to version 2.0 and beyond") / Apache 보안 페이지의 44832 표는 오늘도 "2.3.1 (for Java 6), 2.12.3 (for Java 7), or 2.17.0 (for Java 8 and later)" — 글이 적은 출처 사이의 차이가 그대로다 · "Applications using only the log4j-api JAR file without the log4j-core JAR file are not impacted by this vulnerability" <https://logging.apache.org/security.html> / OWASP XXE Prevention Cheat Sheet("Disable document type definitions (DTDs) whenever possible. Reject DOCTYPE declarations if the parser supports it." · "do not catch the exception and continue parsing") / Deserialization Cheat Sheet(`AC ED 00 05` · `rO0` · "BinaryFormatter type is dangerous and cannot be secured" · "never unpickle untrusted data" · "Only Deserialize Signed Data") / OWASP 2021 A05("Notable CWEs included are CWE-16 Configuration and CWE-611") · A08 의 직렬화 문장 · 2025 의 A08 이름 · 2017 A4 / Java 21 `ObjectInputFilter.Config`("the requested filter replaces the static JVM-wide filter, unless it has already been set" · "The first pattern that matches, working from left to right" · `.**`) / jdk21u `VersionHelper.java` 의 `trustURLCodebase` 기본 `"false"`. 실험 출력(XML · Log4j)과 풀이 · 정답 4 · 5 가 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 24-memory-safety-exploits

본 것: `2-summary.md` 254줄 · `1-question.md` 17줄 · `3-answer.md` 51줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:148 | 이해 | "위 실험의 `Shadow bytes` 출력이 그것이다" → "ASan 보고의 끝에 붙는 `Shadow bytes around the buggy address` 표가 그 테이블의 한 부분이다(위 실험 기록에서는 줄였다)" | 글의 실험 기록에는 `Shadow bytes` 줄이 없어 가리키는 것을 찾을 수 없었다. 다시 돌린 ASan 출력에 "Shadow bytes around the buggy address:" 가 있다 | 고침 |

대조해 맞은 것: 다시 돌린 실험 — 카나리 on 의 `*** stack smashing detected ***: terminated` 와 exit 134 · off 의 exit 139 · 기본 `GNU_STACK … RW 0x10` 과 `-z execstack` 의 `RWE` · `Type: DYN (Position-Independent Executable file)` · 일반 빌드의 over-read 와 UAF 가 exit 0(UAF 의 첫 바이트는 원래 글자가 아니었다) · ASan 의 `heap-buffer-overflow` · "0x502000000014 is located 0 bytes after 4-byte region" · `in memcpy` · `heap-use-after-free` · exit 1. ASLR 출력의 code 와 global 의 차이는 네 줄 모두 0x2e8b 다(다시 계산). NVD CVE-2014-0160(게시 2014-04-07 · 7.5 · KEV 2022-05-04) / heartbleed.com("OpenSSL 1.0.1 through 1.0.1f (inclusive) are vulnerable" · "1.0.1g released on 7th of April 2014" · "does not leave any trace of anything abnormal happening to the logs" · "There is no total of 64 kilobytes limitation to the attack, that limit applies only to a single heartbeat") / Chromium Memory safety("Around 70% of our high severity security bugs are memory unsafety problems … Half of those are use-after-free bugs. (Analysis based on 912 high or critical …") / GCC 문서의 `-fstack-protector`("The guards are initialized when a function is entered and then checked when the function exits") / google/sanitizers 위키("One class of bugs currently not properly detected by AddressSanitizer is intra-object-overflow"). 정답 여덟이 정리 글과 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-supply-chain-security

본 것: `2-summary.md` 256줄 · `1-question.md` 17줄 · `3-answer.md` 52줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:70 | 이해 | "…(실험, 같은 환경, 2026-10-07). 재현 설치(§1)의 "같은 입력 → 같은 바이트"를 깨는 바꿔치기(④의 일부)를 잡는다." → 마지막 문장을 "어느 쪽이든 락파일의 integrity 해시는 … 바꿔치기(④의 일부)가 설치되지 않게 한다"로 | 주어가 없어 무엇이 잡는다는 것인지 알 수 없었다. 다시 돌린 실험에서 빈 캐시는 `EINTEGRITY`, 같은 캐시는 옛 바이트 설치 — 두 경우 모두 바꾼 내용은 설치되지 않았다. 같은 캐시에서는 경보가 없었으므로 "잡는다"가 아니라 "설치되지 않게 한다"로 적었다 | 고침 |
| `2-summary.md`:104 | 문장 | "Trillian — "Verifiable Data Structures" 백서(…)를 구현한 **머클 트리** 기반(…)." → "Trillian은 … 구현한 **머클 트리** 기반 로그다(…)." | 서술어가 없는 명사 토막 | 고침 |
| `2-summary.md`:105 | 낡음 | "(SLSA v1.0 Build track)" 뒤에 — 2026-12-23 의 최신 판은 v1.2 이고 아래 L1 ~ L3 의 풀이에 옮긴 문장은 v1.2 에도 그대로 있다 | `https://slsa.dev/spec/` 가 `v1.2/` 로 넘어간다. v1.2 "Build track basics" 에 "but is trivial to bypass or forge" · "requires an explicit "attack"" · "vulnerability that is beyond the capabilities of most adversaries" 가 그대로 있다 <https://slsa.dev/spec/v1.2/build-track-basics> | 고침 |
| `2-summary.md`:27 · 123 · 251, `3-answer.md`:51 | 사실 | GAO-18-559 에서 옮긴 것(1억 4,550만 명 · 2017-03-10 · 05-13 · 약 76일 · 약 10개월 · 수신자 목록 · "the scan did not detect the vulnerability on the online dispute portal") | GAO 의 쪽과 PDF 가 이 PC 의 요청에 403 을 냈다(govinfo 의 주소도 PDF 를 주지 않았다) — 원문을 열지 못했다 | 확인하지 못함 |

대조해 맞은 것: OWASP 2025 A03 Background("the risk has grown in scope to include all supply chain failures, not just ones involving known vulnerabilities") · 2021 A08 의 SolarWinds 문장("more than 18,000 organizations, of which around 100 or so were affected") / NVD CVE-2017-5638(게시 2017-03-11 · 9.8 · KEV) · CVE-2024-3094(게시 2024-03-29 · 10.0) / oss-security 의 Andres Freund 글("logins with ssh taking a lot of CPU, valgrind errors" · "The upstream xz repository and the xz tarballs have been backdoored." · "One portion of the backdoor is *solely in the distributed tarballs*" · 5.6.0 과 5.6.1) / SLSA v1.0 levels 의 세 문장 / Sigstore 개요("an immutable, append-only ledger known as Rekor" · "short-lived certificate") · Security Model("If no third parties monitor the logs, then any misbehavior by Rekor and Fulcio might go undetected.") · Rekor 문서("Trillian, which provides Rekor's verifiable log") / Trillian README("Trillian is in maintenance mode. The next generation of transparency logs uses Tiled APIs and are better supported by Tessera" · "Verifiable Data Structures") / Renovate — 문서에는 지금 `minimumReleaseAge` 만 있고 옛 이름은 저장소의 `stability-days-migration.ts`(`stabilityDays` → `minimumReleaseAge`)로 확인 / endoflife.date(18: 2025-04-30 · 20: 2026-04-30 · 22: 2027-04-30 · 24: 2028-04-30) / Cox "Minimal Version Selection"("Our algorithms must not assume the module requirement graph is acyclic.") / npm `package-lock.json` 문서(`link`: "If this is present, no other fields are specified") / reproducible-builds.org 의 정의. 실험 출력과 풀이 · 정답 3 · 5 · 7 이 서로 맞는다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 1 · 구조 제안 0 · 확인하지 못함 1.

### 다음 묶음이 알아야 할 것 (묶음 05 뒤)

- 이 다섯 주제는 출처에서 옮긴 문장과 수치가 거의 다 맞았다. 걸린 것은 **주어 · 서술어가 빠진 문장**(실험 풀이 끝에 붙은 한 줄 · 낱말 풀이의 명사 토막)과 **질문의 예와 실험의 예가 한 글자 다른 곳**(`22` 의 `http` 와 `https`) · **정답에만 있는 답**(`23` 의 `UNDECIDED`)이었다. 질문이 "~ 를 빼면 · 바꾸면"을 물으면 그 결과가 정리 글에 있는지 먼저 본다.
- "JDK 기본 한도" · "기본값" 같은 문장은 글이 쓴 판(JDK 21)에서는 맞아도 최신 LTS(JDK 25)에서 값이 바뀌었다(XML 엔티티 한도 64,000 → 2,500). `28-dos-and-abuse` 가 같은 한도를 들면 같은 꼴로 판을 한정한다.
- GAO 의 문서(gao.gov)는 이 PC 의 요청에 403 을 낸다 — `30-security-incidents` 의 Equifax 대목도 같은 문서에 기대면 "확인하지 못함"이 된다. NVD 는 API(`services.nvd.nist.gov/rest/json/cves/2.0?cveId=…`)로 게시일 · 점수 · KEV 등재일을 한 번에 받을 수 있다.
- C 실험(gcc 13.3.0)과 npm 실험은 이 PC 에서 다시 돌릴 수 있다. `javac` 가 없어 Java 코드 예는 읽어서만 대조한다.
- `21` · `22` 의 실험 목록 끝에도 저장소에 없는 `scratchpad/…` 경로가 있다(`19` · `20` 과 같은 제안으로 묶는다). `23` ~ `25` 에는 없다.
- 다른 영역에 알릴 것: `languages/web-api/28-cors-simple-and-preflight` · `29-credentials-and-cookies` 와 `cs/web-platform/05-fetch-from-browser` 가 "`SameSite=None; Secure` 면 교차 사이트에 실린다"를 적으면 제3자 쿠키를 막는 브라우저의 한정이 빠져 있을 수 있다(열어 보지 않았다) · `cs/engineering-practice/07` 이 SLSA 를 v1.0 으로 들면 지금 판은 v1.2 다.

## 묶음 06 (2026-12-23) — 26 ~ 30

기준 `origin/main` = `a6b11ef7` · 묶음을 시작할 때의 작업 트리 = `edc06bf9`. 검사: 검사기 테스트 둘 통과(335 · 35) · `check_notes.py --all` 873 PASS / 0 FAIL(시작 전과 같다) · `gen_area_readme.py --check` 통과. 다섯 주제 모두 제목 줄 · 질문과 정답의 번호와 수 · 파일 목록이 `origin/main` 과 같다(질문 파일은 한 글자도 바꾸지 않았다). 다섯 주제 모두 `4-study.md` 가 없다.

돌려 본 것: `28` 의 토큰 버킷 실험(용량 20 · 보충 5/s · 60초)을 Python 으로 다시 계산해 세 줄(허용 60 / 319 / 31 · 429 0 / 2,681 / 269 · DB 비용 60 / 319 / 310)이 글과 같았다. `26` · `27` · `28` · `29` 의 진단 명령(`grep` · `awk` · `cut | tr | base64 -d`)은 작은 가짜 로그와 가짜 토큰으로 돌려 보았다. 돌리지 못한 것: `26` · `27` · `29` · `30` 의 Java 21 실험과 `28` 의 slowloris 실험(코드가 저장소에 없다) — 출력과 풀이가 서로 맞는지만 읽어서 대조했다.

### 26-security-logging-and-audit

본 것: `2-summary.md` 241줄 · `1-question.md` 17줄 · `3-answer.md` 52줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:175 | 사실 | `grep -E 'password=\|authorization: bearer\|[0-9]{13,16}'` → `grep -iE …` | 헤더는 보통 `Authorization: Bearer` 로 적힌다. 그 한 줄과 `password=x` 한 줄을 넣은 가짜 로그에서 앞의 명령은 1줄, `-i` 를 붙인 명령은 2줄을 잡았다(돌려 봄) | 고침 |
| `2-summary.md`:125 | 이해 | "집합(폐기·허용 목록)" → "집합(허용·거부 목록)" | 같은 줄의 풀이가 "로그 필드 필터는 허용/거부 목록"이다. "폐기 목록"은 이 주제에 없는 낱말(토큰 폐기 주제의 것)이다 | 고침 |
| `2-summary.md`:140 | 이해 | "reliability/18 … §2가 정본" → "…의 적용 §2가 정본" | 가리킨 글에는 §2 가 둘이다(동작·원리 §2 "판정" · 적용 §2 "환불과 감사를 한 트랜잭션에"). 코드가 있는 곳은 적용 §2 | 고침 |
| `2-summary.md`:37 | 이해 | "head 샘플링이면" → "head 샘플링(요청이 시작될 때 남길지 버릴지를 정하는 방식)이면" | 풀이 없이 나온 낱말 — OpenTelemetry 문서: "Head sampling is a sampling technique used to make a sampling decision as early as possible. A decision to sample or drop a span or trace is not made by inspecting the trace as a whole." <https://opentelemetry.io/docs/concepts/sampling/> | 고침 |
| `2-summary.md`:134 · 206 | 이해 | "공용 redaction" 과 "WORM 저장소" 에 한 번씩 풀이를 붙임(로그에 쓰기 전에 민감한 값을 가리거나 빼는 처리 · 한 번 쓰면 고치거나 지울 수 없는 저장소) | 풀이 없이 나온 낱말 | 고침 |

대조해 맞은 것: OWASP Top 10 2021 A09 — "This category expands beyond CWE-778 Insufficient Logging to include CWE-117 Improper Output Neutralization for Logs, CWE-223 Omission of Security-relevant Information, and CWE-532 Insertion of Sensitive Information into Log File." · "Auditable events, such as logins, failed logins, and high-value transactions, are not logged." · "Logs are only stored locally."(글의 주소는 지금 `top10.owasp.org` 로 넘어간다 — 주소는 그대로 통한다) / 2025판의 A09 이름 "Security Logging and Alerting Failures" / OWASP Logging Cheat Sheet — "The application logs must record "when, where, who and what" for each event." · "Where possible, always log" 목록(입력 검증 실패 · 인증 성공과 실패 · 인가 실패 · 관리 행위 · 민감 데이터 접근) · "Data to exclude" 목록(세션 식별 값 · 접근 토큰 · 비밀번호 · 암호 키 · 결제 카드 데이터 · 민감 개인정보) · "Build in tamper detection" · "must not be destroyed before the duration of the required data retention period, and must not be kept beyond this time" <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html> / Logback `KeyValuePairConverter` 소스 — 값을 `String.valueOf(kvp.value)` 그대로 따옴표 사이에 붙인다(개행을 바꾸지 않는다) · Logback 문서의 `JsonEncoder`("line feed, carriage return characters are escaped according to … RFC-8259") / 원본 `foundations/security/audit-enforce-rollout.md` 의 §1 · §3 · §4(틀린 서명은 두 모드 다 거절 · 기본값 enforce · 키가 없으면 audit 여도 기동 거부 · 잘못된 모드 문자열은 기동 거부)와 `reliability/18` §4 · §5 가 글이 가리킨 대로다. 실험 출력과 풀이 · 정답 여덟이 정리 글과 맞는다(정답 8 의 "끝부분을 지우면"은 덧붙인 설명이다).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 5 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 27-pii-classification-masking-retention

본 것: `2-summary.md` 251줄 · `1-question.md` 17줄 · `3-answer.md` 53줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:246 | 낡음 | "「가명정보 처리 가이드라인」(2024-02 개정판) — 가명처리 기준[?] (2025 개정안 의견수렴 중)" → "(…) (그 뒤 2026-03 개정판이 나왔다 — 2026-12-23 위원회 누리집의 지침 목록에서 확인, 개정판의 본문은 대조하지 않았다)" | 개인정보보호위원회 누리집의 지침 게시판 목록에 "가명정보 처리 가이드라인(2026.3. 개정)" 이 "가명정보 처리 가이드라인(2024.2.)" 위에 올라 있다 <https://www.pipc.go.kr/np/cop/bbs/selectBoardList.do?bbsId=BS217&mCode=D010030000> | 고침 |
| `2-summary.md`:54 · 245 | 낡음 | "PCI DSS v4.0 요건 3.4.1" 뒤에 — v4.0 은 2024-12-31 에 물러났고 뒤를 이은 v4.0.1 은 요건을 더하거나 빼지 않은 한정 개정이다 · 근거 목록에 PCI SSC 블로그 주소를 더함 | PCI SSC: "PCI DSS v4.0 will be retired on 31 December 2024. After that point, PCI DSS v4.0.1 will be the only active version of the standard supported by PCI SSC." · "There are no additional or deleted requirements in this revision." <https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1> | 고침 |
| `2-summary.md`:180 | 사실 | `grep -E '…\|bearer [A-Za-z0-9._-]+'` → `grep -iE …` | `26` 과 같은 까닭 — `Bearer` 로 적힌 줄을 놓친다(돌려 봄) | 고침 |
| `2-summary.md`:123 | 이해 | "**생일 경계** — 짧은 랜덤 ID·작은 값 공간은 충돌·열거가 쉽다(실험의 전화번호 열거)" → "**생일 경계와 값 공간의 크기** — 짧은 랜덤 ID는 충돌이 일찍 나고(생일 경계), 작은 값 공간은 후보를 다 돌리는 열거가 쉽다(… — 이쪽은 충돌이 아니라 후보 수의 문제다)" | 실험의 열거(후보 1만 개를 다 돌림)는 생일 경계(충돌의 확률)로 설명되지 않는다 — 두 성질이 한 이름 아래 섞여 있었다 | 고침 |
| `2-summary.md`:6 · 102 · 220 | 이해 | "분석 DW" · "에스크로 사본" · "k-익명성" 에 한 번씩 풀이를 붙임 | 풀이 없이 나온 낱말 | 고침 |
| `2-summary.md`:246 | 사실 | 가명정보 처리 가이드라인의 가명처리 기준(글이 `[?]` 로 둔 것) | 2026-03 개정판의 본문을 열지 않았다 — `[?]` 를 그대로 두었다 | 확인하지 못함 |

대조해 맞은 것: NIST SP 800-122(2010-04) — "The PII confidentiality impact level—low, moderate, or high—indicates the potential harm that could result to the subject individuals and/or the organization if PII were inappropriately accessed, used, or disclosed." <https://csrc.nist.gov/pubs/sp/800/122/final> / PCI SSC FAQ 1492 — "Requirement 3.4.1 requires that no more than the BIN and last four digits of the PAN are displayed … unless there is a documented business justification" · "These requirements are different and distinct" · 저장 보호의 네 방법 <https://www.pcisecuritystandards.org/faqs/1492/> / GDPR 17조 — (1) "without undue delay" · (3) 의 다섯 예외 <https://gdpr-info.eu/art-17-gdpr/> / 영국 ICO 삭제권 지침의 백업 항목 — "The key issue is to put the backup data 'beyond use', even if it cannot be immediately overwritten."(ico.org.uk 는 이 PC 의 요청에 403 — Internet Archive 2026-12-17 사본으로 읽었다) / NIST SP 800-88 은 2025-09 에 Rev. 2 가 나왔다 — "Sanitization using CE should not be trusted on ISM that have been backed up or escrowed unless the organization has a high level of confidence regarding how and where the keys were stored and managed outside of the ISM." · 암호가 뒤에 깨질 때의 한계도 같은 절에 있다(글은 판 번호 없이 "SP 800-88 Cryptographic Erase" 라고만 적어 고치지 않았다) <https://csrc.nist.gov/pubs/sp/800/88/r2/final> / NIST SP 800-38G(2016-03 — Rev. 1 은 2025-02 의 두 번째 공개 초안 그대로다). 실험 출력(거부 목록에서 샌 세 칸 · 표시 마스킹 6 + 6 + 4 자리)과 풀이 · 정답 여덟이 정리 글과 맞는다.

갈래별 수: 사실 1 · 질문정답 0 · 낡음 2 · 이해 4 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 28-dos-and-abuse

본 것: `2-summary.md` 229줄 · `1-question.md` 17줄 · `3-answer.md` 65줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:164 | 사실 | `awk '{print $7, $NF}' access.log \| sort \| tail` → `awk '{print $NF, $7}' access.log \| sort -n \| tail   # 줄의 마지막 칸이 요청 시간인 로그 형식일 때 — 느린 요청이 끝에 모인다` | 주석은 "어떤 엔드포인트가 비싼가 (요청당 시간)"인데 앞의 명령은 경로의 글자 차례로 줄을 세워 끝 열 줄을 낸다 — 느린 요청이 아니라 이름이 뒤인 경로가 나온다(세 줄짜리 가짜 로그로 돌려 봄) | 고침 |
| `2-summary.md`:94 | 이해 | "토큰 버킷의 다섯 세는 법·분산 경합·제품별 구현은" → "토큰 버킷을 비롯한 세는 방법 다섯·분산 경합·제품별 구현은" | `reliability/11` §1 의 제목이 "세는 방법 다섯"이고 토큰 버킷은 그 가운데 하나다 — "토큰 버킷의 다섯 세는 법"은 뜻이 서지 않는다 | 고침 |
| `2-summary.md`:42 · 172 | 이해 | "network/15 §4" → "network/15의 장애 시나리오 §4" (두 곳) | `network/15` 의 장애 시나리오 4 가 "SYN flood — SYN 큐가 가득 참"이고, 글이 든 `ss -tan state syn-recv` · 커널 로그 · `TcpExtSyncookiesSent` 와 SYN cookie 대처가 모두 그 절에 있다. 처음에는 번호가 없는 절로 보고 "큐가 가득 찼을 때 리눅스가 하는 일" 절로 바꿨다가 바로잡았다 | 고침 |
| `2-summary.md`:144 · 153, `3-answer.md`:78 | 이해 | "reliability/11 §2·§3" → "…의 적용 §2·§3" · "reliability/11 §4" → "reliability/11의 장애 시나리오 §4" | 가리킨 글에는 §4 가 둘이다(적용 §4 "nginx" · 장애 시나리오 §4 "IP로 세서 회사 하나가 통째로 막힌다") | 고침 |
| `2-summary.md`:118 | 이해 | "우선순위 셰딩" 에 풀이를 붙임(덜 중요한 요청부터 버려 중요한 요청을 살리는 것) | 풀이 없이 나온 낱말 | 고침 |
| `2-summary.md`:123 | 문장 | nginx 설정 예의 머리 주석 "(기본값 — 확인한 판)"을 "(아래 넷은 nginx 문서에 적힌 기본값)" 꼴로 바꾸는 안 | "확인한 판"이 무엇을 가리키는지 알 수 없다. 코드 블록 안의 `# ` 로 시작하는 줄이라 제목 줄의 기계 확인에 걸려 고치지 않았다 | 제안 |

대조해 맞은 것: GitHub 의 사후 보고 — "peaked at 1.35Tbps via 126.9 million packets per second" · "the amplification factor is up to 51,000" · "GitHub.com was unavailable from 17:21 to 17:26 UTC and intermittently unavailable from 17:26 to 17:30 UTC" · Akamai 로 옮긴 것(글의 주소는 지금 `github.blog/news-insights/company-news/ddos-incident-report/` 로 넘어간다) / NVD CVE-2023-44487(게시 2023-10-10 · 7.5 · KEV 2023-10-10 · "request cancellation can reset many streams quickly") / OWASP DoS Cheat Sheet — "Using validation that is cheap in resources first" / Apache 2.4 `mod_reqtimeout` — "Default: RequestReadTimeout handshake=0 header=20-40,MinRate=500 body=20,MinRate=500" / nginx 문서의 기본값 넷(`client_header_timeout 60s` · `client_body_timeout 60s` · `client_max_body_size 1m` · `keepalive_timeout 75s`)과 `limit_conn` 의 "a connection is counted only if it has a request being processed by the server and the whole request header has already been read". `23` 의 "641바이트 → 10^10" 이 그 글과 같다. slowloris 실험의 25바이트는 `GET / HTTP/1.1\r\nHost: x\r\n` 의 길이와 같다(16 + 9). 정답 여덟이 정리 글과 맞는다(정답 2 의 "NTP monlist · BCP 38"은 덧붙인 설명이다).

갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 29-security-symptom-index

본 것: `2-summary.md` 443줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:37 | 이해 | "급하게 "보호를 끄는" 처방을 쓰면 (나)를 만든다(장애 시나리오 1~3)" → "(장애 시나리오 2·3)" | 장애 시나리오 1 은 401 폭증을 공격으로 읽고 정상 사용자를 막은 사고다 — 보호를 끈 것이 아니고 (나)를 만들지도 않는다. 정답 1 도 2 · 3 을 든다 | 고침 |
| `2-summary.md`:160 | 이해 | "9절 표의 "`alg: none`·HS/RS 혼동 수락", "검증 생략"을 본다" → "9절 표의 "`alg: none`·HS/RS 혼동 수락"과 그 표 아래에 적은 서명 검증 생략(06 장애 1)을 본다" | 9절의 표에는 "검증 생략"이라는 줄이 없다. 서명 검증 생략은 표 아래의 문장이 `06 장애 1` 로 가리킨다 | 고침 |
| `2-summary.md`:201 | 이해 | 4절 그림 아래에 한 줄 — `ACAO` 는 `Access-Control-Allow-Origin`, `ACAC` 는 `Access-Control-Allow-Credentials` 를 줄여 쓴 것이다 | 그림에만 나오고 풀이가 없는 줄임말 | 고침 |
| `2-summary.md`:282 · 363 | 이해 | "SBOM" · "카디널리티" 에 한 번씩 풀이를 붙임 | 풀이 없이 나온 낱말. 카디널리티는 가짓수 자체를 가리키는 말이라 "…부푸는 문제"로 적었던 풀이를 "태그 값의 가짓수 — 늘면 지표 저장소가 부푼다"로 바로잡았다 | 고침 |
| `2-summary.md`:442 | 구조 | 실험 목록의 "코드 `scratchpad/…`" 를 지우는 안(`19` ~ `22` 와 같은 제안) | 저장소에 없는 자리 | 제안 |

대조해 맞은 것: 표와 그림의 leaf 가리킴(`NN 장애 k` · `NN 적용 k`) 일흔여 곳을 `01` ~ `28` 의 장애 시나리오 · 적용 절 제목과 하나씩 맞춰 보았다 — 모두 그 번호의 절이 글이 적은 내용이다. `30 사건 2`(만료 인증서) · `30 사건 3`(Capital One) · `network/52` 6절(TLS 증상)도 맞다. RFC 9110 §15.5.2("The server generating a 401 response MUST send a WWW-Authenticate header field" · "The user agent MAY repeat the request with a new or replaced Authorization header field") · §15.5.4("SHOULD NOT automatically repeat the request with the same credentials" · 404 로 숨기는 MAY) · §15.5.5 / RFC 6750 §3("the resource server SHOULD include the "error" attribute") · §3.1(`invalid_token` 과 401 · `insufficient_scope` 와 403 · "SHOULD NOT include an error code") / Nimbus JOSE+JWT 9.40 의 `DefaultJWTProcessor`(Maven Central 의 sources jar) — `Signed JWT rejected: Invalid signature` · `Signed JWT rejected: Another algorithm expected, or no matching key(s) found` / Spring Security 태그 `6.5.5` 와 오늘의 `main` 둘 다 — `NimbusJwtDecoder` 가 `RemoteKeySourceException` 을 `JwtException` 으로 · `JwtAuthenticationProvider` 가 `BadJwtException` 이 아닌 `JwtException` 을 `AuthenticationServiceException` 으로 · `AuthenticationEntryPointFailureHandler` 의 `rethrowAuthenticationServiceException = true` · `JwtValidationException extends BadJwtException`(글의 3절과 적용 2 가 오늘의 `main` 에서도 성립한다) / Jakarta Servlet 명세 본문에 "must ensure to send a response with status 500" 이 있다(저장소 검색). `13` 의 실험 수(t=600 · 1000건 → 1000회 · 30초면 1회) · `10` 의 0.0 ms 대 약 90 ms 가 그 글과 같다. 실험 출력(401 네 줄 · 403 세 줄 · 취약 판 200 과 고친 판 503)과 풀이 · 정답 열이 정리 글과 맞는다. 토큰 머리를 읽는 한 줄(`cut -d. -f1 … | tr '_-' '/+' | base64 -d`)은 가짜 토큰으로 돌려 JSON 이 나왔다.

갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 5 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 30-security-incidents

본 것: `2-summary.md` 471줄 · `1-question.md` 19줄 · `3-answer.md` 87줄.

| 파일:줄 | 갈래 | 앞 → 뒤 / 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:109 · 346 | 사실 | 흐름 그림 "3/10 스캔 → 5/13 진입" → "3/10 스캔·명령 실행 확인(반출 없음) → 5/13 별도 사건으로 진입" · 적용 1 의 ② "3/8 공개 → 5/13 진입 → 7/29 탐지" → "3/8 공개 → 3/10 첫 접근 → 5/13 추출 시작 → 7/29 탐지" | GAO-18-559: 3월 10일에 "subsequently gained unauthorized access to the Equifax portal and confirmed that they could run commands. No data was taken at this time." · 5월 13일은 "in a separate incident following the initial unauthorized access". 같은 글의 타임라인 표는 이렇게 적는데 한 줄 요약 둘이 3/10 을 "스캔"으로만 좁혔고, ②가 재려는 "공개부터 악용까지"(2일)가 가려졌다. GAO 는 두 날의 침입자가 같다고 적지 않으므로 "다시 진입"이라 적었던 것을 표 · 정답과 같은 "별도 사건으로 진입"으로 바로잡았다(Internet Archive 의 PDF 사본) <https://www.gao.gov/products/gao-18-559> | 고침 |
| `2-summary.md`:264 | 질문정답 | 실험의 한계 줄에 — 위 코드는 안에 든 항목의 이름이 `.jar` 로 끝날 때만 열고 들어간다 · `.war`·`.ear` 나 컨테이너 이미지 레이어처럼 jar 가 아닌 꼴로 든 것은 보지 않는다 | 질문 7 이 "놓칠 수 있는 경우 둘"을 묻는데 둘째(jar 가 아닌 형식)가 정답에만 있었다. 정리 글의 코드 `e.getName().endsWith(".jar")` 로 확인되는 만큼만 적었다 | 고침 |
| `2-summary.md`:206 | 질문정답 | CSRB 평가의 첫 줄에 — 보고서는 이어 나온 추가 취약점이 혼란과 "patching fatigue"를 키웠고 방어자가 연구자의 스캔과 공격자의 스캔을 가르기 어려웠다고도 적는다 | 질문 6 의 "대응을 어렵게 한 요인"에 정답이 든 둘이 정리 글에 없었다. CSRB 보고서: "security researchers quickly found additional vulnerabilities in Log4j, contributing to confusion and "patching fatigue"; defenders struggled to distinguish vulnerability scanning by bona fide researchers from threat actors"(Internet Archive 의 PDF 사본) | 고침 |
| `2-summary.md`:177 · 225 · 315 | 이해 | "egress 정책" · "셰이딩된 jar" 에 풀이를 붙이고, "(`minimumReleaseAge`)" → "(Renovate의 `minimumReleaseAge` 같은 설정)" | 풀이 없이 나온 낱말 · 어느 도구의 설정인지 없는 이름(`25` 의 묶음 05 대조에서 Renovate 의 설정으로 확인) | 고침 |
| `2-summary.md`:155 · 180, `3-answer.md`:62 | 사실 | 공소장(Case 2:19-mj-00344)의 ¶10 ~ 11 · ¶13 에서 옮긴 문장("A firewall misconfiguration permitted commands to reach and be executed by that server…" · `*****-WAF-Role` · "does not, in the ordinary course of business, invoke the List Buckets Command") | 공소장은 글이 적은 대로 스캔 PDF 라 글자로 대조하지 못했다. 같은 사건의 보도자료 둘은 맞다(아래) | 확인하지 못함 |
| `2-summary.md`:470 | 구조 | 실험 목록의 "코드 `scratchpad/…`" 를 지우는 안(`29` 와 같은 제안) | 저장소에 없는 자리 | 제안 |

대조해 맞은 것: NVD API(2026-12-23 조회) — CVE-2014-0160(게시 2014-04-07 · 7.5 · 벡터 · KEV 2022-05-04 · "as demonstrated by reading private keys") · CVE-2017-5638(2017-03-11 · 9.8 · KEV 2021-11-03 · 2.3.32 / 2.5.10.1) · CVE-2021-44228(2021-12-10 · 10.0 · KEV 2021-12-10 · 설명 문장) · CVE-2021-44832("2.17.1, 2.12.4, and 2.3.2") · CVE-2024-3094(2024-03-29 · 10.0 · KEV 표기는 오늘도 없다) / OpenSSL 권고 [07 Apr 2014] 의 네 문장(주소는 지금 `openssl-library.org` 로 넘어간다) / heartbleed.com(2011년 12월 · 2012-03-14 · Codenomicon 과 Neel Mehta · "Page updated 2025-03-07") / GAO-18-559 — 타임라인 표의 아홉 줄 · 규모(145.5 million · nearly 1 million · 209,000 · 182,000 · 2.4 million) · 네 요인과 덧붙인 하나("approximately 9,000 such queries—many more than would be needed for normal operations") · "electronic logs that had not been damaged or erased by the attackers" · "The certificate had expired about 10 months before the breach occurred" / Apache Struts S2-045("Upgrade to Struts 2.3.32 or Struts 2.5.10.1") / Capital One 의 공지(3월 22 · 23일 · 약 1억 명과 600만 명 · 140,000 · 80,000 · 약 100만 · 4,700 과 두 날짜 · 7월 17일과 19일) / 미 법무부 보도자료 2019-07-29("misconfigured web application firewall") · 2022-06-17(평결의 죄목 · "more than 30 entities" · 8천만 달러와 1억 9천만 달러) — Internet Archive 사본 / OCC NR 2020-101 의 제재 사유 문장 / Wyden · Warren 보도자료(2019-10-24)의 SSRF 문장 — Internet Archive 사본 / AWS Security Blog 2019-11-19 의 제목 / CSRB 보고서 — 2013 · 11-24 · 12-05 · 12-06 · 12-09 · 12-10 · "customer list" · 33,000시간 · "lower levels than many experts predicted" · "endemic vulnerability" · 권고 12 / Apache Logging 보안 페이지(44228 의 영향 판 · Chen Zhaojun · 44832 의 수정 판은 오늘도 2.3.1 · 2.12.3 · 2.17.0 — 글이 적은 NVD 와의 차이가 그대로다) / Freund 의 글(여덟 대목) · CISA Alert("XZ Utils 5.4.6 Stable") · Collin 의 쪽("created and signed by Jia Tan" · "New, clean XZ Utils releases were made on 2024-05-29"). `24` 의 실험(READ of size 64 · exit 0) · `23` 의 2.14.1 과 2.24.3 이 그 글과 같다. 정답 열이 정리 글과 맞는다.

갈래별 수: 사실 1 · 질문정답 2 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 06 의 합

본 줄 2,068 · 고침: 사실 4 · 질문정답 2 · 낡음 2 · 이해 21 · 문장 0 · 제안 3 · 확인하지 못함 2. 질문의 글을 고친 곳은 없다.

### 다음 묶음이 알아야 할 것 (묶음 06 뒤)

- 이 다섯 주제도 출처에서 옮긴 문장 · 수치는 거의 다 맞았다(사건 다섯의 날짜 · 규모 · 따옴표 문장은 원문과 같다). 걸린 것은 **글 안의 가리킴**(다른 글의 "§4"가 그 글에서 둘 이상인 것 · 표에 없는 줄을 가리킨 말 · 장애 시나리오 번호의 범위)과 **풀이 없이 나온 낱말**(redaction · WORM · 셰딩 · 셰이딩 · egress · 카디널리티 · 줄임말 ACAO), **진단 명령 한 줄의 결함**(`grep -E` 가 대소문자를 가려 `Bearer` 를 놓침 · `sort` 가 시간이 아니라 경로로 줄을 세움)이었다. 진단 명령은 작은 가짜 입력으로 한 번 돌려 본다.
- 코드 블록 안의 `# ` 로 시작하는 주석 줄을 고치면 제목 줄의 기계 확인(`git diff origin/main | grep -E '^[-+]#{1,6} '`)에 걸린다. 그 줄은 그대로 두고 풀이는 명령 줄 끝의 주석이나 블록 아래의 문장으로 옮긴다.
- GAO-18-559 는 Internet Archive 의 PDF 사본(옛 자산 주소 `gao.gov/assets/700/694158.pdf` 의 사본)으로 열린다. 묶음 05 가 `25` 에서 "확인하지 못함"으로 둔 값(1억 4,550만 명 · 2017-03-10 · 05-13 · 약 76일 · 약 10개월 · 수신자 목록 · "the scan did not detect the vulnerability on the online dispute portal")은 이 PDF 에 그대로 있다. `ico.org.uk` · `justice.gov` · `cisa.gov` · `wyden.senate.gov` 도 Internet Archive 사본으로 읽었다.
- 판이 박힌 문장 둘을 오늘의 것으로 한정했다 — PCI DSS v4.0(2024-12-31 은퇴 · 뒤는 v4.0.1) · 개인정보보호위원회 「가명정보 처리 가이드라인」(2026-03 개정판). NIST SP 800-88 은 Rev. 2(2025-09)가 나와 있다.
- 다른 영역에 알릴 것: 없다(가명정보 지침 · PCI DSS v4.0 · GAO-18-559 를 드는 글은 이 영역뿐이었다 — `cs/` 를 낱말로 찾아 봄).
