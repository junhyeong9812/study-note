# playground/python — 학습 글 검증 기록

무엇을: `playground/python/` 의 주제를 다섯씩 묶어, 주제마다 세 파일(`2-summary.md` · `1-question.md` · `3-answer.md` — 이 갈래에는 `4-study.md` 가 없다)을 읽고 사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장을 본다.\
어떻게: 의심되는 사실은 1차 출처(CPython 저장소의 문서 원문 · SciPy 의 함수 설명글 · OWASP 안내서 · NIST 문서)를 직접 받아 대조하고, 돌릴 수 있는 코드는 저장소 밖 임시 자리에서 돌렸다(Python 3.12.3 · 리눅스 x86-64). 받아 둔 출처 원문은 저장소에 싣지 않았다.\
이 갈래의 특징: 글이 「검수 전 초안」이라 확인하지 못한 문장에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 표시가 달려 있다. 출처나 실행으로 확인한 문장은 표시를 떼고 근거를 적었고, 확인하지 못한 문장은 표시를 그대로 두었다. 원본 예제 코드와 정답 코드의 블록은 `playground/README.md` 의 규칙대로 고치지 않았다.

## 묶음 01 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.

### python-advanced/04-ast-manipulation

본 것: `2-summary.md` 389줄 · `1-question.md` 277줄 · `3-answer.md` 716줄. 원본 예제의 클래스(`CodeAnalyzer` · `DebugTransformer` · `generate_dataclass`)를 꺼내 퀴즈 1 · 4 · 7 · 8 의 장면과 「문법」 절의 예를 돌려 답과 맞는지 보았다 — 모두 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:192 · 3-answer:70 | 사실 | 「숫자 · 문자열 · 튜플 · 리스트 · 딕셔너리 · 집합 · 불 · `None` 리터럴만」 → 바이트열과 `...`(Ellipsis)을 더함 | CPython `Doc/library/ast.rst`(3.14) `literal_eval`: "strings, bytes, numbers, tuples, lists, dicts, sets, booleans, ``None`` and ``Ellipsis``" | 고침 |
| 2-summary:387 | 사실 | 「아주 깊게 중첩된 입력에서는 인터프리터를 멈추게 할 수 있다는 경고(확인 필요)」 → 문서가 작은 입력으로도 메모리 · C 스택을 바닥낼 수 있다고 경고하고 믿을 수 없는 데이터에 쓰기를 권하지 않는다는 것까지 | 같은 글: "A relatively small input can lead to memory exhaustion or to C stack exhaustion, crashing the process. … Calling it on untrusted data is thus not recommended." | 고침 |
| 2-summary:290 | 사실 | 「`"1 + 2"` · `"x"` 는 기대한 대로 되지 않을 수 있다(확인 필요)」 → 둘 다 `ValueError` | 실행(3.12.3): `malformed node or string` | 고침 |
| 2-summary:326 · 329 | 낡음 | 노드 종류 · `dump` 모양이 「버전마다 다를 수 있다(확인 필요)」 → 3.8 의 `Constant` 통합 · 3.13 의 `show_empty` 를 예로 | 같은 글: "versionchanged:: 3.8 Class ast.Constant is now used for all constants" · `dump` "versionchanged:: 3.13 Added the *show_empty* option" | 고침 |
| 2-summary:330 · 332 · 381 ~ 388 | 사실 | `(확인 필요)` 여덟 곳의 표시를 뗌(`literal_eval` 의 호출 거부 · 함수 안의 `exec` · `dump` 의 `indent` 3.9 · `parse` 의 선택 인자 · `walk` · `copy_location` · `AsyncFunctionDef` · 인자 필드 · bytes/Ellipsis) | 같은 글의 해당 대목 · 실행(함수 안 `exec("zz = 1")` 뒤 `NameError` · `async def` 가 `functions` 에 안 잡힘 · `1+2j` 통과) | 고침 |
| 3-answer:51 · 79 | 질문정답 | 추론 표시 둘 → 실행으로 확인한 값(`body` 가 빔 · `IndentationError`) | 실행(3.12.3): `expected an indented block after function definition on line 8` | 고침 |
| 2-summary:351 「핵심 문장」 5 | 질문정답 | 「믿을 수 없는 문자열은 `literal_eval` 로 바꾼다」가 고친 387줄(믿을 수 없는 데이터에는 권하지 않음)과 어긋났다 → 「코드는 실행되지 않지만 자원 고갈까지 막지는 못한다」는 한정을 넣음 | 위 문서 대목 | 고침(출처 대조 때) |
| 2-summary (5) 절 | 구조 | 제목 「리터럴만 받는 안전한 평가」의 「안전한」에도 같은 한정이 필요하다 — 제목은 바꾸지 않았다 | 위 문서 대목 | 제안 |
| 2-summary:296 | 사실 | 「3.8 이하에서는 `AttributeError`」 — 3.8 로 돌리지 못했다 | — | 확인하지 못함 |

문장 다듬기: 없음(문장은 읽기에 걸리는 곳이 없었다).\
갈래별 수 — 사실 12 · 질문정답 3 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-advanced/05-ctypes-basics

본 것: `2-summary.md` 442줄 · `1-question.md` 235줄(시작 코드는 문법 검사만) · `3-answer.md` 567줄. 퀴즈 1 · 2 · 3 의 장면을 리눅스에서 돌려 답과 맞는지 보았다 — 모두 맞았다(`42 13` · `b'AAAAAAAAAA'` / `b'Hello!AAAA'` · `[5, 4, 3, 2, 1]`).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:324 · 3-answer:84 | 사실 | 원본 주석 「첫 인자만 변환 후 나머지는 그대로 전달」이 「의심스럽다 … 으로 알려져 있다(확인 필요)」 → 틀렸다(인자마다 기본 규칙으로 변환) | CPython `Doc/library/ctypes.rst`(3.14): "``None`` is passed as a C ``NULL`` pointer, bytes objects and strings are passed as pointer to the memory block … Python integers are passed as the platform's default C :c:expr:`int` type" | 고침 |
| 2-summary:326 · 3-answer:85 | 사실 | 가변 인자가 「어디서나 안전하다고 단정할 수 없다(확인 필요)」 → 애플 ARM64 의 예와 문서의 권고(`argtypes` 를 늘 적으라) | 같은 글 「Calling variadic functions」: "in particular ARM64 for Apple Platforms … it is advised to always specify argtypes for all variadic functions" | 고침 |
| 2-summary:331 · 437 | 사실 | `Flags` 의 크기 「1바이트로 줄어든다고 보기 어렵다(확인 필요)」 → `sizeof(Flags)` 는 4 | 실행(리눅스 x86-64 · 3.12.3) | 고침 |
| 2-summary:332 · 364 | 사실 | 비트필드 배치가 「컴파일러마다 다를 수 있어」 → C 표준이 정하지 않는다는 문서의 말 | 같은 글: "bit field allocation and layout in memory are not defined as a C standard; their implementation is compiler-specific" | 고침 |
| 2-summary:306 · 3-answer:64 | 질문정답 | 「정확한 예외 이름은 확인 필요」(정답도 그렇게 적음) → `ctypes.ArgumentError` | 실행: `argument 1: TypeError: wrong type` | 고침 |
| 2-summary:64 | 사실 | `find_library` 가 「실제 파일 경로를 찾아 준다」 → 리눅스에서는 파일 이름(`libc.so.6`)을 돌려준다 | 같은 글: "It returns the filename of the library file." · 실행 | 고침 |
| 2-summary:58 · 59 · 406 | 질문정답 | 그림과 용어 풀이의 「경로」가 고친 64줄(리눅스에서는 파일 이름)과 어긋났다 → 「파일 이름이나 경로」 | 같은 글: 리눅스는 "returns the filename of the library file" · macOS 는 "returns a full pathname if successful" | 고침(출처 대조 때) |
| 2-summary:89 | 이해 | 원본 주석 「인자를 `c_int` 로 가정」을 그대로 옮긴 줄에 한정을 더함(정수 인자에만 맞다) — 같은 글의 「어디서 틀리나 5」와 어긋나 있었다 | 위 문서 대목 | 고침 |
| 2-summary:337 · 436 · 438 ~ 441 | 사실 | `(확인 필요)` 여섯 곳을 확인한 값으로(`find_library` 의 `None` · `use_errno` · `printf` 와 `print` 의 차례 · 콜백 안의 예외 · `from_buffer` · libffi) | 같은 글("If no library can be found, returns ``None``" · `use_errno` · `from_buffer`) · 실행(파이프에 이으니 `print` 가 먼저 · `Exception ignored on calling ctypes callback function` · `_ctypes` 가 libffi 에 링크) | 고침 |
| 2-summary:439 | 사실 | 「콜백 예외 때 기본 반환값이 쓰인다」 — 예외가 stderr 로만 가는 것은 확인했고 C 가 받는 반환값은 확인하지 못해 그렇게 적었다 | 실행 | 확인하지 못함 |
| 2-summary:338 · 344 · 366 · 434 · 435 | 사실 | libm 의 「리눅스 한정」 · `time_t` 의 크기 · 호출 규약이 하나뿐인 플랫폼 · 64bit Windows 의 `c_long` · 32bit Windows 의 stdcall — 출처를 열지 못해 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary:320 · 328 · 3-answer:81 | 구조 | 제목 「… 원본 주석이 의심스럽다」가 이제 본문의 「틀린 까닭」과 결이 다르다 — 제목을 「… 원본 주석이 틀렸다」로 바꾸는 안(제목은 바꾸지 않았다) | 위 고침 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 15 · 질문정답 3 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 6.

### python-advanced/09-hashlib-security

본 것: `2-summary.md` 351줄 · `1-question.md` 240줄 · `3-answer.md` 538줄(원본 조각은 문법 검사와 고친 줄의 자리만). 원본 예제는 한 줄을 고쳐야 돌았다 — 고쳐 돌려 퀴즈 1 · 2 · 3 의 값(`True` · `64` / `False True` / `3 600000 64 64`)과 퀴즈 8 을 확인했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 1-question:99 · 200 · 2-summary:246 아래 · 3-answer:522 아래 | 사실 | 글이 「예제 코드를 읽지 못했다(문법 오류)」라고만 적고 자리를 밝히지 않았고, 실습의 요구 조건과 시작 코드가 그 틀린 줄(`message = b'중요한 메시지'`)을 그대로 시켰다 → 자리와 까닭을 적고, 요구 조건 11 과 시작 코드를 `'중요한 메시지'.encode('utf-8')` 로 | 실행(3.12.3): `SyntaxError: bytes can only contain ASCII literal characters` · 고친 뒤 끝까지 돎. 원본 · 정답 코드 블록은 그대로 두고 아래에 바로잡는 글을 덧붙였다 | 고침 |
| 2-summary:282 · 291 · 349 | 사실 | `compare_digest` 가 길이 차이까지 상수 시간인지 「따로 확인해야 한다(확인 필요)」 → 길이가 다르면 타입 · 길이는 드러날 수 있고 값은 드러나지 않는다 | CPython `Doc/library/hmac.rst`(3.14): "If *a* and *b* are of different lengths, or if an error occurs, a timing attack could theoretically reveal information about the types and lengths of *a* and *b*—but not their values." | 고침 |
| 2-summary:283 · 296 | 사실 | 「NIST 권장 600000」의 숫자 출처(확인 필요) → 600000 은 OWASP 안내서의 값이고 NIST 는 횟수를 정하지 않는다 | OWASP Password Storage Cheat Sheet: "PBKDF2-HMAC-SHA256: 600,000 iterations" · NIST SP 800-63B-4: "The chosen cost factor SHOULD be as high as practical without negatively impacting verifier performance." | 고침 |
| 2-summary:269 | 이해 | 「오류가 난다」 → `TypeError: Strings must be encoded before hashing` | 실행 | 고침 |
| 2-summary:346 ~ 351 | 사실 | `(확인 필요)` 다섯 곳을 확인한 값으로(`scrypt` · `usedforsecurity` 3.9 · `algorithms_guaranteed` · Argon2 의 2015년 PHC · bcrypt 72바이트) | CPython `Doc/library/hashlib.rst`("versionchanged:: 3.9 All hashlib constructors take a keyword-only argument *usedforsecurity*") · OWASP 같은 글("winner of the 2015 Password Hashing Competition" · "maximum input length of 72 bytes for most implementations") | 고침 |
| 2-summary:351 아래 | 낡음 | 파일 해시를 손으로 청크 읽기 하는 것만 실려 있었다 → 3.11 의 `hashlib.file_digest` 한 줄을 「더 들어가면」에 더함 | 같은 글 `file_digest`: "versionadded:: 3.11" | 고침 |
| 1-question:23 | 구조 | 퀴즈 2 의 제목 「솔트 없이 두 번 저장하면」은 「솔트를 넘기지 않고」가 정확하다(함수가 솔트를 스스로 만든다) — 질문의 글이라 고치지 않았다 | 원본 `hash_password_simple` | 제안 |
| 2-summary:72 · 172 | 사실 | SHAttered 의 해(2017) · bcrypt `rounds=12` 의 0.25초 — 출처를 열지 않았다(뒤의 것은 글이 이미 기계마다 다르다고 적는다) | — | 확인하지 못함 |

문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### python-concurrency/08-multiprocessing-queue

본 것: `2-summary.md` 325줄 · `1-question.md` 209줄(시작 코드는 문법 검사만) · `3-answer.md` 327줄. 정답 코드를 리눅스 · 3.12.3(fork 방식)에서 돌렸고 퀴즈 1 · 2 · 3 · 6 의 장면을 따로 돌려 답과 맞는지 보았다 — 모두 맞았다(퀴즈 3 은 여섯 줄 뒤 2.1초 만에 종료 코드 0).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:164 ~ 165 · 264 · 315 · 3-answer:75 | 낡음 | `__main__` 보호가 「특히 Windows」 · 「플랫폼마다 다르다(확인 필요)」 → macOS 는 3.8 부터 spawn, POSIX 는 3.14 부터 forkserver 가 기본이라 지금은 어디서나 필요하다. 용어 풀이에 forkserver 를 더함 | CPython `Doc/library/multiprocessing.rst`(3.14): "versionchanged:: 3.14 On POSIX platforms the default start method was changed from *fork* to *forkserver*" · "versionchanged:: 3.8 On macOS, the *spawn* start method is now the default" · 「Safe importing of main module」: "using the *spawn* or *forkserver* start method running the following module would fail with a RuntimeError" | 고침 |
| 2-summary:147 · 319 | 사실 | 여러 생산자의 차례가 「추론」 · 「적는 것으로 안다(확인 필요)」 → 문서의 말로 | 같은 글: "If multiple processes are enqueuing objects, it is possible for the objects to be received at the other end out-of-order. However, objects enqueued by the same process will always be in the expected order" | 고침 |
| 2-summary:261 · 320 · 321 · 323 | 사실 | `(확인 필요)` 네 곳의 표시를 뗌(파이프와 잠금 · feeder 스레드 · `join` 의 멈춤 · `poll`) | 같은 글: "a process shared queue implemented using a pipe and a few locks/semaphores. When a process first puts an item on the queue a feeder thread is started" · 「Joining processes that use queues」 · `poll([timeout])` | 고침 |
| 2-summary:322 | 사실 | 부모가 두 끝을 쥐고 있어 `EOFError` 가 나지 않는다(확인 필요) → 돌려 확인한 것으로 | 실행(fork): 송신자가 `close` 만 하면 수신자가 계속 기다렸다. 부모가 수신자를 띄우기 **전에** 보내는 쪽 끝을 닫으면 `EOFError` 가 났고, 두 자식을 띄운 **뒤에** 닫으면 수신자가 물려받은 사본 때문에 계속 기다렸다 — 이 조건을 본문에 한 문장 더함(출처 대조 때) | 고침 |
| 2-summary:230 | 이해 | 「깨진다(추론)」 → `AttributeError: 'Queue' object has no attribute 'Empty'` | 실행 | 고침 |
| 3-answer:52 | 질문정답 | 퀴즈 3 의 「예상(실행하지 않음)」 → 돌려 본 결과를 덧붙임 | 실행 | 고침 |
| 2-summary:263 · 324 · 325 | 사실 | Pipe 가 Queue 보다 빠르다(수치 없음) · Pool 이 더 간단할 때가 많다 · 공유 메모리 — 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary:322 | 구조 | 3.14 의 forkserver 에서는 자식이 부모의 파일 설명자를 물려받지 않아 `EOFError` 의 조건이 fork 때와 다르다 — 부모가 자식을 띄운 뒤에 두 끝을 닫아도 `EOFError` 가 난다. 이것을 한 줄 더하는 안 | 위 문서의 forkserver 설명("No unnecessary resources are inherited") · 실행(3.12.3 에서 forkserver · spawn 을 골라 돌림: 부모가 닫으면 `EOFError`, 닫지 않으면 계속 기다림) | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 7 · 질문정답 1 · 낡음 4 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 3.

### python-data-science/01-scipy-stats

본 것: `2-summary.md` 367줄 · `1-question.md` 173줄(시작 코드는 문법 검사만) · `3-answer.md` 403줄. 원본의 문자열 안 조각을 꺼내 SciPy 1.18.1 · NumPy 2.5.5 로 돌려 글의 수(0.3989 · 0.975 · 1.96 · 252/1024 · 2.228 · 11.07 · 0.224 · 기대빈도 42.5/37.5 · 자유도 1)와 퀴즈 2 · 3 · 8 · 9 를 대조했다 — 모두 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:360 | 사실 | Yates 보정을 「적용한다고 알려져 있다(확인 필요)」 → 적용한다 + 원본 교차표의 두 값(보정 4.92 · p 0.027 / 끔 5.65 · p 0.017) | SciPy 1.18.1 `chi2_contingency` 설명글: "If True, *and* the degrees of freedom is 1, apply Yates' correction for continuity" · 실행 · 손 계산 Σ(관측−기대)²/기대 = 5.647 | 고침 |
| 2-summary:307 | 낡음 | 결과 객체로 「바뀌었어도 풀어 받기는 된다(확인 필요)」 → `TtestResult` · `Chi2ContingencyResult` · `PearsonRResult` 로 돌아오고 풀어 받기가 된다 | 실행(SciPy 1.18.1) | 고침 |
| 2-summary:361 · 363 · 364 · 365 · 367 | 사실 | `(확인 필요)` 다섯 곳의 표시를 뗌(Welch · 임계값 2.228 / 11.07 · 포아송 0.224 · `rvs` 의 전역 난수 상태 · 비모수 검정) | `ttest_ind` 설명글: "If False, perform Welch's t-test" · `rvs`: "If `random_state` is None (or `np.random`), the `numpy.random.RandomState` singleton is used" · 실행 | 고침 |
| 2-summary:282 · 3-answer:83 | 이해 | U자 관계에서 스피어만이 0 에 가깝다는 말에 「0 을 가운데 두고」라는 범위를 더함 — x 의 범위가 한쪽으로 치우치면 성립하지 않는다 | 실행: 대칭 범위에서 −0.007 · 정규 난수 500개에서 −0.013 | 고침 |
| 2-summary:287 아래 | 이해 | 짝을 버리면 어떻게 되는지 원본의 다섯 쌍으로 보인 수를 더함(`ttest_rel` p 약 0.0004 · `ttest_ind` p 약 0.26) | 실행 | 고침 |
| 3-answer:26 | 질문정답 | 퀴즈 2 의 「예상(실행하지 않음)」 → 돌려 본 값을 덧붙임 | 실행 | 고침 |
| 2-summary:337 | 이해 | `## 용어 풀이` 앞에 빈 줄이 없어 목록에 붙어 있었다 → 빈 줄을 넣음(제목 줄은 그대로) | — | 고침 |
| 2-summary:306 · 366 | 사실 | `np.random.seed` 의 결과가 NumPy 판이 달라도 같은가 · 다중 비교 보정 — 출처를 열지 않아 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary 「어디서 틀리나 1」 · 3-answer 「실행 결과」 | 구조 | 원본이 코드를 글자로만 찍어 글 전체에 실제 숫자 출력이 없다 — 조각을 꺼내 돌린 출력(위의 수)을 「더 들어가면」이나 정답의 끝에 한 블록으로 싣는 안 | 이번 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 6 · 질문정답 1 · 낡음 1 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### 묶음 01 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: playground 243 PASS / 0 FAIL.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(27 · 18 · 24 · 25 · 16)와 `3-answer.md` 의 `### N.` 수(10 · 9 · 10 · 9 · 9)가 고치기 전과 같다. 파일 목록도 같다.
- 질문의 글을 고친 곳: 퀴즈 질문은 없다. hashlib 의 실습(요구 조건 11 · 시작 코드 한 줄)만 고쳤다 — 원본의 그 줄이 문법 오류라 시킨 대로 쓰면 파일이 돌지 않는다.

### 다음 묶음이 알아야 할 것

- 이 갈래의 `(확인 필요)` 는 대개 CPython 문서 원문 하나와 짧은 실행으로 풀린다. 「원본 주석이 의심스럽다」고 적힌 곳은 문서로 보면 틀린 것으로 확정되는 일이 많았다(ctypes 둘 · hashlib 둘).
- 「실행하지 않음 — 문법 오류」라고만 적힌 주제는 정답 코드를 꺼내 돌려 자리를 찾는다. 실습의 시작 코드가 그 틀린 줄을 그대로 싣고 있을 수 있다.
- 「특히 Windows」 · 「기본은 fork」처럼 시작 방식에 기댄 문장은 3.14 의 바뀐 기본(POSIX 는 forkserver)으로 낡았을 수 있다 — `python-concurrency` 의 다른 주제에서도 본다.
- 이 기계에는 pip 이 없다. 외부 라이브러리가 필요한 주제는 PyPI 의 휠을 받아 풀어 `PYTHONPATH` 로 돌렸다.
