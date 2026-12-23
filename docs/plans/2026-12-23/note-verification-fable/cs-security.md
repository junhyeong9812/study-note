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
