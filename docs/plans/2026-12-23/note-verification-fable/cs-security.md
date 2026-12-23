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
