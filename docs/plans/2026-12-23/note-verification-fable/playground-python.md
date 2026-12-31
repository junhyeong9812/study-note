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

## 묶음 02 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a` · 묶음 01 의 커밋 위에 이었다. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
다섯 주제 모두 원본 예제가 코드를 세 따옴표 문자열로 찍기만 해서 글에 실제 계산값이 없었다. 정답 코드의 조각을 꺼내 저장소 밖에서 돌렸다(Python 3.12.3 · NumPy 2.5.5 · SciPy 1.18.1 · SymPy 1.14.0 · scikit-learn 1.10.0 — PyPI 의 휠을 풀어 씀). 근거는 그 판의 함수 설명글(docstring)과 scikit-learn 저장소의 문서 원문(`doc/whats_new/v1.2.rst` · `v1.6.rst` · `doc/modules/ensemble.rst` · `doc/glossary.rst`)이다. 받아 둔 원문은 저장소에 싣지 않았다.

### python-data-science/02-scipy-optimize

본 것: `2-summary.md` 346줄 · `1-question.md` 198줄 · `3-answer.md` 438줄. 조각 넷을 돌려 퀴즈 1 · 2 · 3 · 5 · 7 · 8 과 「문법」 절의 예를 대조했다 — 퀴즈 3 의 `fsolve(f, x0=1.5)` 만 원본 주석(근 2)과 달랐고(3.0000), 글은 이미 「장담할 수 없다」고 적고 있었다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:248 · 286 · 343 · 3-answer:36 ~ 37 | 사실 | `fsolve(f, x0=1.5)` 가 어느 근에 닿는지 「확인 필요」 → 돌려 본 판에서는 근 3(`근 2: 3.0000`) | 실행(SciPy 1.18.1). 뉴턴 한 걸음도 1.5 − 0.375 / (−0.25) = 3.0 | 고침 |
| 2-summary:253 · 3-answer:68 | 사실 | `brentq` 가 부호가 같은 구간에서 내는 「오류의 종류는 확인 필요」 → `ValueError`(`f(a) and f(b) must have different signs`) | 실행(`brentq(f, 0.5, 0.9)` · `brentq(f, 0.5, 2.5)`) · `brentq` 설명글: "f(a) and f(b) must have opposite signs" | 고침 |
| 2-summary:289 · 342 | 사실 | 기울기를 주지 않으면 「함수값 차이로 어림한다(확인 필요)」 → 2점 유한차분 | `minimize` 설명글 `jac`: "If None or False, the gradient will be estimated using 2-point finite difference estimation with an absolute step size." | 고침 |
| 2-summary:341 | 사실 | `method` 를 주지 않을 때의 고르기(확인 필요) → 표시를 뗌 | 같은 글: "If not given, chosen to be one of ``BFGS``, ``L-BFGS-B``, ``SLSQP``, depending on whether or not the problem has constraints or bounds." · 소스(`constraints` → SLSQP · `bounds` → L-BFGS-B · 그 밖 BFGS) | 고침 |
| 2-summary:343 | 사실 | `fsolve` 가 `hybrd` 를 「쓴다고 알려져 있다」 → `hybrd` · `hybrj` 를 감싼 함수 | `fsolve` 설명글: "``fsolve`` is a wrapper around MINPACK's hybrd and hybrj algorithms." | 고침 |
| 2-summary:344 | 사실 | `curve_fit` 의 `p0` 기본값 · `bounds` 를 주면 바뀌는 방법(확인 필요 둘) → 모두 1 · `'lm'` 에서 `'trf'` 로 | `curve_fit` 설명글: "If None, then the initial values will all be 1" · "Default is 'lm' for unconstrained problems and 'trf' if `bounds` are provided." | 고침 |
| 2-summary:345 · 346 | 사실 | 전역 최적화 함수 · `root_scalar` 의 method(확인 필요 둘) → 표시를 뗌 | `basinhopping`: "Find the global minimum of a function using the basin-hopping algorithm." · `root_scalar` 의 method 목록에 `bisect` · `newton` · `secant` | 고침 |
| 2-summary:287 | 사실 | `np.random.seed` 의 「버전 간 동일성은 확인 필요」 → NumPy 문서의 약속 | NumPy 2.5.5 `RandomState` 설명글 「Compatibility Guarantee」: "A fixed bit generator using a fixed seed and a fixed series of calls to 'RandomState' methods using the same parameters will always produce the same results up to roundoff error except when the values were incorrect." | 고침 |
| 3-answer:10 · 23 · 35 | 질문정답 | 「예상 (실행하지 않음 …)」 셋 → 돌려 본 값을 덧붙임(`3.0000, 5.0000` · `[5. 5.]` `75.0000` · `1.0000` `3.0000` `3.0000`) | 실행 | 고침 |
| 3-answer:33 | 구조 | 정답 3 의 제목 「… 1.5 → 장담할 수 없다」 — 돌려 본 판의 값(근 3)을 제목에 넣는 안. 제목은 바꾸지 않았다 | 위 실행 | 제안 |
| 2-summary:289 | 사실 | 「`Nelder-Mead` 가 알맞은 것은 함수가 매끄럽지 않을 때(원본에 근거 없음 — 추론)」 — 출처를 열지 않아 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary:345 | 사실 | 「`p0` 를 주지 않으면 모든 파라미터를 1 로 두고 시작」 — `bounds` 가 있으면 맞지 않는다 → `p0` 도 `bounds` 도 없을 때로 좁히고, 경계가 있으면 시작값이 경계 안의 값이라는 것을 더함 | SciPy 1.18.1 의 `curve_fit` 소스: `p0 = _initialize_feasible(lb, ub)` · 실행: 경계 2 ~ 10 이면 6, 경계가 없으면 1 | 고침(출처 대조 때) |

문장 다듬기: 없음.\
갈래별 수 — 사실 13 · 질문정답 3 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-data-science/03-scipy-interpolate

본 것: `2-summary.md` 358줄 · `1-question.md` 196줄 · `3-answer.md` 459줄. 조각 넷을 돌려 퀴즈 1 · 3 · 4 · 6 · 7 과 「문법」 절의 예를 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:130 | 사실 | 「y 는 0.9 에서 0.1, -0.8 로 내려가므로, x=2~3 사이에서 곡선이 0 을 지난다」 → x=3(0.1) 과 x=4(-0.8) 사이 · 첫 점 (0, 0) 도 근 | 원본 데이터 `y = [0, 0.8, 0.9, 0.1, -0.8, -1.0]` — 부호가 바뀌는 곳은 x=3 과 4 사이다 · 실행: 근 `3.0963` | 고침 |
| 2-summary:130 아래 · 3-answer:92 | 사실 | `roots()` 가 데이터 범위 밖의 근까지 돌려준다는 말이 없었다 → 더함(`[-2.6905  0.  3.0963]` · `extrapolate=False`) | 실행 · `CubicSpline.roots` 설명글: "extrapolate … If bool, determines whether to return roots from the polynomial extrapolated based on first and last intervals" | 고침 |
| 2-summary:76 | 사실 | 「`kind` 의 값은 다섯 가지다」 → 원본이 꼽는 값이 다섯이고 문서에는 아홉 가지와 정수 차수 | `interp1d` 설명글: "The string has to be one of 'linear', 'nearest', 'nearest-up', 'zero', 'slinear', 'quadratic', 'cubic', 'previous', or 'next'." | 고침 |
| 2-summary:293 · 355 | 사실 | not-a-knot 에서 3차 미분이 이어지는 이음매가 「일부로 한정될 가능성이 크다(확인 필요)」 → 양 끝에서 하나씩 안쪽의 두 곳 · 점 4개 이상이면 3차 이하 다항식을 되살림 | `CubicSpline` 설명글: "'not-a-knot' (default): The first and second segment at a curve end are the same polynomial." · 실행(원본 여섯 점: x=1 · 4 에서만 3차 미분의 좌우가 같다 · 3차식 데이터 4점 · 6점을 그대로 되살리고 `'natural'` 은 어긋난다) | 고침 |
| 2-summary:299 · 300 | 사실 | `interp1d` 의 기본 동작 · `griddata` 의 `NaN`(확인 필요 둘) → 문서의 말 | `interp1d`: "If True, a ValueError is raised any time interpolation is attempted on a value outside of the range of x … By default, an error is raised unless ``fill_value=\"extrapolate\"``." · `griddata`: "Value used to fill in for requested points outside of the convex hull of the input points. If not provided, then the default is ``nan``. This option has no effect for the 'nearest' method." | 고침 |
| 2-summary:104 · 3-answer:35 | 사실 | 범위 밖의 「에러」 → `ValueError` | 위 문서 · 실행 | 고침 |
| 2-summary:353 | 낡음 | `interp1d` 를 레거시로 둔다고 「알려져 있다(확인 필요)」 → 1.18.1 문서가 `interp1d` 와 `UnivariateSpline` 둘 다 레거시로 표시(`UnivariateSpline` 은 `make_splrep` 을 권함) | `interp1d` 설명글: "Interpolate a 1-D function (legacy). .. legacy:: class For a guide to the intended replacements for `interp1d` see …" · `UnivariateSpline`: ".. legacy:: class Specifically, we recommend using `make_splrep` instead." | 고침 |
| 2-summary:354 · 356 · 357 · 358 | 사실 | `bc_type` 의 `'periodic'` 과 미분값 · `s` 의 기본값 · `RBFInterpolator` · 들로네(확인 필요 넷) → 표시를 뗌(`s` 는 「가중치의 개수」로 바로잡음) | `CubicSpline` `bc_type` · `UnivariateSpline`: "If `s` is None, `s` will be set as `len(w)`" · `RBFInterpolator`: "Radial basis function interpolator in N ≥ 1 dimensions." · `griddata`: "tessellate the input point set to N-D simplices" · `LinearNDInterpolator` 의 `points` 가 "a precomputed Delaunay triangulation" 을 받음 | 고침 |
| 2-summary:302 | 사실 | `np.random.seed` 의 재현 범위(확인 필요) → NumPy 문서의 약속 | 02 와 같은 대목 | 고침 |
| 2-summary:170 | 이해 | 「잔차 — 차이를 모은 크기」에 `get_residual()` 이 돌려주는 것(차이의 제곱합)을 덧붙임 | `get_residual` 설명글: "Return weighted sum of squared residuals of the spline approximation." | 고침 |
| 2-summary:287 아래 | 사실 | 「주석의 값은 예상」이라는 절에 돌려 본 결과를 더함 — 2.5 · 2.25 · 6.25 · 25.0 은 맞고 `spline(np.pi)` 는 「≈ 0」이 아니라 `-0.0920` | 실행 | 고침 |
| 3-answer:43 · 54 | 질문정답 | 퀴즈 4 의 예상 출력이 `0.0000` 둘인데 돌리면 첫 줄이 `-0.0000` 이다(값 `-4.44e-16`) → 그렇게 적음(「가능성은 있다 — 추론」을 실제 값으로) | 실행 | 고침 |
| 3-answer:10 · 75 · 85 | 질문정답 | 「예상 (실행하지 않음 …)」 둘과 `[3. 6.]` 의 추론 표시 → 돌려 확인한 값 | 실행 | 고침 |
| 3-answer:45 ~ 48 | 구조 | 퀴즈 4 의 예상 블록의 첫 줄을 `-0.0000` 으로 바꾸는 안 — 판과 플랫폼에 따라 다를 수 있어 블록은 두고 글로 적었다 | 위 실행 | 제안 |
| 2-summary:158 | 구조 | (4) 의 그림이 `spline(np.pi)` 를 「원본 주석: ≈ 0」으로만 보인다 — 돌려 본 값(-0.0920 · 매듭점 2 와 28 · 잔차 0.8172)을 그림 옆에 싣는 안 | 위 실행 | 제안 |
| 2-summary:295 | 사실 | 「3차 미분이 이어지는 이음매는 … 두 곳뿐」 — `x²` 처럼 데이터가 3차 이하 다항식이면 모든 이음매에서 이어진다 → 「이 조건이 3차 미분까지 잇는 이음매는」으로 좁힘 | 실행: `x³` · `x²` 의 여섯 점은 조각 다섯의 3차 계수가 모두 같다 | 고침(출처 대조 때) |
| 2-summary:303 | 사실 | 표가 f(π)≈0 의 차이를 「끝자리」 문제로만 적어 위에서 더한 `-0.0920` 과 어긋났다 → 평활 때문에 0 에서 벗어난다는 말을 더함 | 실행 | 고침(출처 대조 때) |
| 3-answer:54 | 질문정답 | 「값은 0 이고 부호만 남은 것」이 바로 앞의 「정확히 0 이 아닌 `-4.44e-16`」과 어긋났다 → 넷째 자리까지 반올림하면 0 이 되고 음수 부호만 남는다 | 실행 | 고침(출처 대조 때) |

문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 5 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### python-data-science/04-sympy-basics

본 것: `2-summary.md` 340줄 · `1-question.md` 199줄 · `3-answer.md` 441줄. 조각 다섯을 돌려 주석의 값 전부와 퀴즈 1 · 2 · 3 · 7 · 8 · 9 를 대조했다. 정답 파일의 「실행 결과」 블록은 정답 코드를 다시 돌린 출력과 글자까지 같았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:134 · 140 아래 | 질문정답 | (5) 의 그림이 `diff(f, x, y) ──▶ 2y` 라고 적어, 같은 주제의 정답 3(「원본 주석 2y 는 틀렸고 2x + 3y² 이다」)과 어긋났다 → `2x + 3y²` 로 고치고 원본 주석이 틀렸다는 줄을 더함 | 손계산 ∂/∂y(2xy + y³) = 2x + 3y² · 실행(SymPy 1.14.0): `2*x + 3*y**2` | 고침 |
| 2-summary:45 | 이해 | 깨진 글자 「언제 �르나」 → 「언제 쓰나」(다른 절의 같은 자리와 맞춤) | 같은 글의 (2) ~ (8) 절 첫 줄 | 고침 |
| 2-summary:217 | 이해 | 「문법」 예의 `print(integrate(x**2, (x, 0, oo)) if False else integrate(x**2, x))` — 늘 뒤쪽만 도는 뜻 없는 조건식 → `print(integrate(x**2, x))` | 실행: 두 꼴의 출력이 같다(`x**3/3`) | 고침 |
| 3-answer:45 ~ 55 | 이해 | 정답 3 의 풀이가 「… 가 아니라, 원본 주석은 2y 라 적는다」로 갔다가 되돌아와 읽기 어려웠다 → 계산 → 원본의 주장 → 왜 틀렸나의 차례로 정리(결론은 그대로 `2x + 3y²`) | 위 실행 | 고침 |
| 3-answer:42 | 구조 | 정답 3 의 제목 「`2*x*y + y**3` 꼴과 `2*y` 꼴」이 본문의 결론(`2x + 3y²`)과 어긋난다 — 제목을 「… 과 `2*x + 3*y**2` 꼴」로 바꾸는 안. 제목은 바꾸지 않고 본문 첫 줄에 그 사정을 적었다 | 위 실행 | 제안 |
| 2-summary:242 · 3-answer:83 | 사실 | `NameError`(코드를 읽어 추론) → 돌려 확인(`name 'sin' is not defined`) | 실행 | 고침 |
| 2-summary:250 · 255 · 334 · 3-answer:91 | 사실 | `collect` 와 부등식 해가 찍히는 꼴(확인 필요 셋) → `x**2*(y + 1) + x*(y + 1)` · `(-2 < x) & (x < 2)` | 실행 | 고침 |
| 2-summary:274 · 275 | 사실 | `sqrt(8)` · `solve` 의 답 꼴(확인 필요 둘) → 1.14.0 에서 돌린 값(다른 판의 꼴은 확인하지 않았다고 적음) | 실행 | 고침 |
| 2-summary:335 ~ 340 | 사실 | `solveset` · `eigenvals` · 복소근의 꼴 · `.evalf(n)` · `lambdify` · `ln`(확인 필요 여섯) → 돌린 값(`Interval.open(-2, 2)` · `{2, 3}` · `{5/2 - sqrt(33)/2: 1, 5/2 + sqrt(33)/2: 1}` · `[1, -1/2 - sqrt(3)*I/2, -1/2 + sqrt(3)*I/2]` · `2.8284` · `ln is log`) | 실행 · `solveset` 설명글: "Set — A set of values for `symbol` for which `f` is True or is equal to zero." | 고침 |
| 2-summary:200 | 사실 | 「→ 값들은 원본 주석이 적은 값」에 돌려 본 결과를 더함 — 주석의 값은 `diff(f, x, y)` 의 `2y` 하나만 빼고 모두 맞다 | 실행(조각 다섯) | 고침 |
| 3-answer:33 · 44 | 질문정답 | 「예상 (실행하지 않음 …)」 둘 → 돌려 본 값 | 실행 | 고침 |
| 2-summary:267 · 290 · 3-answer:69 | 사실 | `import *` 의 이름 충돌 · 「큰 배열은 수치 계산 도구」(원본에 근거 없음 — 추론) — 출처를 열지 않아 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary:335 | 사실 | 앞 글의 「`solveset` 은 더 새 인터페이스」 — 언제 들어왔는지 확인하지 않아 그 말을 빼고 돌려 본 값만 적었다 | — | 확인하지 못함 |
| 2-summary:335 | 사실 | `solve` 가 부등식에 「논리곱 꼴을 돌려준다」 — 구간이 둘로 갈리면 맞지 않는다 → 한 구간이면 논리곱, 둘로 갈리면 `\|` 로 이은 꼴 | 실행: `solve(x**2 - 4 > 0, x)` 는 `(-oo < x) & (x < -2)` 와 `(2 < x) & (x < oo)` 를 `\|` 로 이은 식 | 고침(출처 대조 때) |

문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 3 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### python-data-science/09-sklearn-preprocessing

본 것: `2-summary.md` 338줄 · `1-question.md` 144줄 · `3-answer.md` 538줄. 조각 일곱을 소스에서 꺼내 돌려 주석의 값 전부(`[1 2 1 0 2 0]` · `['bird' 'cat' 'dog']` · 원-핫 다섯 행 · `[0. 1. 2. 1.]` · `yellow` 의 `[0. 0. 0.]`)와 퀴즈 1 · 2 · 3 을 대조했다 — 모두 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:247 · 333 | 사실 | `handle_unknown` 없이는 「안전하게 처리하지 않는다」 · 기본값 `'error'`(확인 필요) → `transform` 에서 `ValueError` | `OneHotEncoder` 설명글: "handle_unknown : {'error', 'ignore', 'infrequent_if_exist', 'warn'}, default='error'" · 실행: `Found unknown categories ['yellow'] in column 0 during transform` | 고침 |
| 2-summary:278 · 334 | 낡음 | `sparse_output` 이 「버전에 따라 다르다 · 예전에는 `sparse`(확인 필요)」 → 1.2 에서 이름이 바뀜 · 1.4 에서 없앤다고 예고 · 1.10.0 에서 `sparse=` 는 `TypeError` | 같은 글: ".. versionadded:: 1.2 `sparse` was renamed to `sparse_output`" · `doc/whats_new/v1.2.rst`: "The `sparse` parameter of :class:`preprocessing.OneHotEncoder` is now deprecated and will be removed in version 1.4. Use `sparse_output` instead." · 실행 | 고침 |
| 2-summary:335 | 사실 | 표준편차가 n 으로 계산된다(확인 필요) → 문서의 말과 원본 데이터의 값(111.80 · n−1 이면 129.10) | `StandardScaler` 설명글: "We use a biased estimator for the standard deviation, equivalent to `numpy.std(x, ddof=0)`." · 실행 | 고침 |
| 2-summary:332 | 사실 | `LabelEncoder` 가 타깃용으로 「안내된다(확인 필요)」 → 문서의 말 | `LabelEncoder` 설명글: "This transformer should be used to encode target values, *i.e.* `y`, and not the input `X`." | 고침 |
| 2-summary:336 | 사실 | 열 이름을 쓰려면 `DataFrame` 이어야 한다(확인 필요) → 확인 | `ColumnTransformer` 설명글: "strings can reference DataFrame columns by name" · 실행: `Specifying the columns using strings is only supported for dataframes.` | 고침 |
| 2-summary:337 · 338 | 사실 | `단계이름__인자` · `OrdinalEncoder` 의 기본 순서(확인 필요 둘) → 표시를 뗌(기본 순서면 `high=0, low=1, medium=2` 가 된다는 것을 더함) | `Pipeline` 설명글: "setting parameters of the various steps using their names and the parameter name separated by a `'__'`" · 실행: `categories_` = `['high', 'low', 'medium']` | 고침 |
| 2-summary:277 | 사실 | `classes_` · `categories_` 의 정렬 「(원본 주석 기준)」 → 돌려 확인 | 실행 | 고침 |
| 2-summary:217 | 사실 | 「메서드는 넷이다」 — `Normalizer` 에는 `inverse_transform` 이 없다는 한정을 더함 | 실행: `hasattr(Normalizer(), 'inverse_transform')` 가 `False` | 고침 |
| 2-summary:264 ~ 266 | 사실 | 주석의 값은 「주석이 주장하는 값」 → 돌려 보니 모두 맞았다는 것 · 화면에 찍힌 글자를 복사해 돌리면 `\n` 이 줄바꿈이 되어 `SyntaxError` 가 난다는 것을 더함 | 실행: `unterminated f-string literal` | 고침 |
| 3-answer:10 · 21 | 질문정답 | 「예상 (실행하지 않음 …)」 둘 → 돌려 본 값 | 실행 | 고침 |
| 2-summary:249 | 구조 | `ColumnTransformer` 예의 `OneHotEncoder()` 에 `handle_unknown` 이 없다는 줄 — 그 예는 `fit` 을 부르지 않는 조각이라 「실제로 터지는 자리」를 보이려면 작은 `DataFrame` 예가 하나 있으면 좋다 | — | 제안 |
| 2-summary:337 | 사실 | 열 이름을 쓰려면 「pandas `DataFrame` 이어야 한다」 — 1.4 부터 polars 도 받는다 → `DataFrame` 이면 된다(pandas 가 흔하고 1.4 부터 polars 도) | `doc/whats_new/v1.4.rst`: "Adds polars input support to :class:`compose.ColumnTransformer` through the DataFrame Interchange Protocol" · 실행(1.10.0 에서 polars 2.2.0 의 `DataFrame` 에 열 이름을 줌) | 고침(출처 대조 때) |

문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 2 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-data-science/10-sklearn-models

본 것: `2-summary.md` 370줄 · `1-question.md` 244줄 · `3-answer.md` 576줄. 조각 다섯을 따로따로, 그리고 한 이름 공간에서 이어 돌렸다(그리드 탐색 180번 학습 포함). 퀴즈 3 · 7 · 10 을 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:112 · 125 아래 | 사실 | (3) 의 트리 그림 둘째 질문 「petal width <= 1.75 ?」 → 「petal length <= 4.75 ?」(원본 설정으로 학습한 트리의 둘째 층) | 실행(scikit-learn 1.10.0 · `export_text`): `petal length (cm) <= 2.45` → `petal length (cm) <= 4.75` → 셋째 층에서 `petal width (cm) <= 1.55` · `<= 1.75` | 고침 |
| 2-summary:268 아래 · 311 · 3-answer:80 아래 | 낡음 | `AdaBoostClassifier(..., algorithm='SAMME')` 가 받아들여지는지 「버전에 따라 다르다(확인 필요)」 → 1.6 에서 폐기 예고 · 1.10.0 에서 `TypeError`. 조각을 새 판에서 돌리려면 그 인자를 빼야 한다는 것을 「어디서 틀리나 2」와 정답 7 에 더함 | `doc/whats_new/v1.6.rst`: "The parameter `algorithm` of :class:`ensemble.AdaBoostClassifier` is deprecated and will be removed in 1.8." · 실행: `AdaBoostClassifier.__init__() got an unexpected keyword argument 'algorithm'` | 고침 |
| 2-summary:275 | 사실 | `random_state` 없는 `train_test_split` 이 「같게 나올 가능성이 높다(확인 필요)」 → 전역 난수 생성기를 쓰므로 조각을 처음부터 다시 돌리면 같다 · 같은 프로세스에서 다시 부르면 다르다 | `doc/glossary.rst` `random_state`: "None (default) Use the global random state instance from :mod:`numpy.random`. Calling the function multiple times will reuse the same instance, and will produce different results." · 실행(두 번 돌려 계수가 같음 · 잇따라 두 번 부르면 분할이 다름) | 고침 |
| 2-summary:365 ~ 370 | 사실 | 중요도의 합 1 · 확률 평균 · 순열 중요도 · `refit` · `oob_score` 와 `bootstrap` · 음수 R²(확인 필요 여섯) → 표시를 떼고 근거를 적음 | `feature_importances_`: "computed as the (normalized) total reduction of the criterion brought by that feature" · "… high cardinality features (many unique values). See :func:`sklearn.inspection.permutation_importance` as an alternative." · `doc/modules/ensemble.rst`: "the scikit-learn implementation combines classifiers by averaging their probabilistic prediction, instead of letting each classifier vote for a single class." · `GridSearchCV` `refit`: "default=True — Refit an estimator using the best found parameters on the whole dataset." · `oob_score`: "Only available if `bootstrap=True`." · `score`: "The best possible score is 1.0 and it can be negative" · 실행(합 1.0 · `ValueError: Out of bag estimation only available if bootstrap=True` · R² −3.0) | 고침 |
| 3-answer:74 | 질문정답 | 정답 6 의 「성능이 멈춘다는 부분은 원본에 근거 없음 — 추론」 → 사용자 안내서의 말 | `doc/modules/ensemble.rst`: "The larger the better, but also the longer it will take to compute. In addition, note that results will stop getting significantly better beyond a critical number of trees." | 고침 |
| 3-answer:45 · 100 · 107 | 질문정답 | 정답 3 의 예상 → 돌려 본 값(`[ 3.0278  1.9842 -0.943 ]`) · 정답 10 의 「한 번 더 학습하는 단계(추론)」 → `refit=True` 가 기본이고 넣으면 181번 · 101번 | 실행 · 위 `refit` 대목 | 고침 |
| 2-summary:309 | 사실 | 「`random_state` 를 고정해도 버전이 다르면 숫자가 달라질 수 있다(확인 필요)」 — 다른 판으로 돌리지 않아 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary:285 | 사실 | 「학습 · 예측 시간은 트리 수에 비례」 — 한 번 재 보니 50그루 1.2초 · 500그루 12.3초(3000행 · 20열 · 코어 하나)로 맞았으나, `n_jobs` 를 쓰는 경우와 예측 시간은 재지 않았다 | 실행(한 가지 크기) | 확인하지 못함 |
| 2-summary:149 · 3-answer:62 ~ 65 | 구조 | 본문은 「투표」라고 쓰고 「더 들어가면」은 「확률 평균」이라고 쓴다 — (4) 절에 「scikit-learn 은 표를 세지 않고 확률을 평균한다」는 한 줄을 두는 안(정답 5 의 뜻이 달라지지는 않는다) | 위 `ensemble.rst` 대목 | 제안 |
| 2-summary 「어디서 틀리나 4」 ~ 「7」 | 구조 | 제목이 원본 팁의 문장을 따옴표째 옮긴 것이라 「틀리는 곳」이 아니라 「팁」으로 읽힌다 — 제목을 틀리는 읽기(「트리를 늘리면 끝없이 좋아진다고 읽는다」 꼴)로 바꾸는 안. 제목은 바꾸지 않았다 | — | 제안 |
| 2-summary:367 | 사실 | 중요도의 「합이 1 이 된다」에 예외를 더함 — 한 번도 나누지 못한 트리면 모두 0 | `RandomForestClassifier.feature_importances_`: "The values of this array sum to 1, unless all trees are single node trees consisting of only the root node, in which case it will be an array of zeros." · 실행(`[0.]`) | 고침(출처 대조 때) |

문장 다듬기: 없음.\
갈래별 수 — 사실 9 · 질문정답 4 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### 묶음 02 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(15 · 26 · 32 · 18 · 28)와 `3-answer.md` 의 `### N.` 수(9 · 9 · 9 · 9 · 10)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 12 · 17 · 17 · 13 · 11 줄 — 모두 정리 글의 2할에 한참 못 미친다.

### 다음 묶음이 알아야 할 것

- `python-data-science` 의 글은 원본이 코드를 문자열로 찍기만 해서 값이 모두 「원본 주석」에 기댄다. 조각을 꺼내 돌리면 주석이 틀린 곳(SymPy 의 `2y` · `fsolve` 의 근 2)과 글이 주석을 옮기다 생긴 어긋남(보간의 「x=2~3 사이」 · 트리 그림의 둘째 질문)이 드러난다. 조각은 **소스에서** 꺼낸다 — 찍힌 출력은 `\n` 이 줄바꿈이 되어 문법 오류가 난다.
- 정리 글의 그림(```text 블록)과 정답의 풀이가 같은 값을 다르게 적은 곳이 있었다(04 의 `diff(f, x, y)`). 정답이 「원본 주석이 틀렸다」고 적은 값은 정리 글의 그림에서도 찾아본다.
- 라이브러리의 인자가 없어진 곳이 있다(`AdaBoostClassifier(algorithm=)` · `OneHotEncoder(sparse=)`). scikit-learn 을 쓰는 남은 주제(05 ~ 08 · 11 ~)에서도 「버전에 따라 다르다(확인 필요)」는 `doc/whats_new/` 로 풀린다.
- 조각을 돌리는 데 든 휠: numpy · scipy · sympy · mpmath · scikit-learn · joblib · threadpoolctl · cloudpickle · narwhals.

## 묶음 03 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a` · 이 묶음을 시작한 자리 `1a09064e1`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
돌린 판: Python 3.12.3 · seaborn 0.13.2 · matplotlib 3.11.2 · pandas 3.1.2 · numpy 2.5.5 · plotly 7.2.0 · statsmodels 0.15.0 · Pillow 13.0.0(리눅스 x86-64). Dash 와 pmdarima 는 깔지 않아 저장소의 코드와 변경 기록만 읽었다.\
정답 글의 「정답 코드」 블록은 다섯 주제 모두 꺼내 돌려, 찍힌 것이 「실행 결과」 블록과 글자까지 같은지 스크립트로 견주었다(다섯 모두 같았다). 그래서 이 두 블록은 줄마다 읽지 않고, 문자열 속 조각을 따로 떼어 라이브러리와 함께 돌려 보는 데 품을 썼다.

### python-data-science/11-seaborn-plots

본 것: `2-summary.md` 364줄 · `1-question.md` 186줄 · `3-answer.md` 557줄. 원본이 문자열로만 찍는 조각을 `tips` · `iris` · `fmri` 로 실제로 그려 보았다(그림 파일은 보지 않고 경고 · 예외 · 그려진 요소의 수를 보았다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:281 · 306 | 사실 | 수염 끝이 「경계 안쪽의 가장 먼 실제 값까지만 그려진다(확인 필요)」 → 표시를 떼고 문서의 말과 실행 값을 적음(「왜 의심스러운가」 → 「왜 틀렸나」) | seaborn 0.13.2 `boxplot` 의 `whis`: "If scalar, whiskers are drawn to the farthest datapoint within *whis * IQR* from the nearest hinge." · 실행: Q1=10 · Q3=20 에 34 · 36 을 넣으면 수염 끝 34 · 점 36 | 고침 |
| 2-summary:286 · 305 · 360 · 3-answer:549 | 낡음 | `ci=95` 가 「최근 버전에서 다른 이름으로 바뀌어 경고가 날 수 있다(확인 필요)」 → 0.12.0 에서 물러났고 0.13.2 에서 `FutureWarning` 과 함께 그려진다 | `lineplot` 설명글: "ci … deprecated:: 0.12.0 Use the new `errorbar` parameter" · 실행: "The `ci` parameter is deprecated. Use `errorbar=('ci', 95)` for the same effect." | 고침 |
| 2-summary:363 · 3-answer:84 | 낡음 | `hue` 없는 `split=True` · 범주 셋 이상의 동작이 「버전마다 다르다(확인 필요)」 → 0.13.0 을 경계로 적음. 정답 7 의 「정리에서 다루지 않는다」를 그 대목을 가리키게 고침 | `violinplot` 의 `split`: "versionchanged:: v0.13.0 Previously, this option required a `hue` variable with exactly two levels." · [v0.13.0 변경 기록](https://github.com/mwaskom/seaborn/blob/v0.13.2/doc/whatsnew/v0.13.0.rst): "can be set to `True` regardless of the number of `hue` variable levels (or even without `hue`)" · v0.12.2 코드의 "There must be exactly two hue levels to use `split`." · 실행 | 고침 |
| 2-summary:234 | 사실 | 「`heatmap` 은 `data=` 꼴이 아니라 행렬을 첫 인자로 받는다」 → 「`x` · `y` 에 열 이름을 받는 꼴이 아니다」(`heatmap` 의 첫 인자 이름이 바로 `data` 다) | 실행: `inspect.signature(sns.heatmap)` = `(data, *, vmin=None, …)` | 고침 |
| 2-summary:359 · 361 · 362 · 364 | 사실 | `(확인 필요)` 넷의 표시를 떼고 확인한 값을 적음(그림판을 스스로 만드는 함수 · `load_dataset` 의 인터넷과 캐시 · 한글 글꼴 · KDE 대역폭) | [함수 개관](https://github.com/mwaskom/seaborn/blob/v0.13.2/doc/_tutorial/function_overview.ipynb)의 axes-level / figure-level · `load_dataset`: "Load an example dataset from the online repository (requires internet)." · 실행(`pairplot(ax=…)` 이 `TypeError` · "Glyph … missing from font(s) DejaVu Sans") · `kdeplot` Notes: "an under-smoothed curve can create false features out of random variability" | 고침 |
| 3-answer:44 · 55 | 질문정답 | 정답 2 · 3 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 | 실행: 수염 34 · 점 36 / 상자 8개(범례를 끄고 `ax.patches` 를 셈) | 고침 |
| 2-summary (4) 절의 그림 | 구조 | 그림이 수염 끝을 「원본 기준: Q3 + 1.5×IQR」로 그려 두고 바로잡음은 「어디서 틀리나 7」에 있다 — 그림을 「경계 안쪽의 가장 먼 값」으로 바꾸고 경계를 점선으로 따로 그리는 안 | 위 `whis` 대목 | 제안 |
| 1-question 7 | 구조 | 「`split=True` 는 그룹을 몇 개까지 … 나눠 보여 주게 되어 있나」는 0.13.0 뒤로 범주 수 제한이 없어져 물음의 뜻이 좁아졌다(바이올린 하나의 반쪽이 둘이라는 답은 그대로 맞아 고치지 않았다) — 「범주가 둘일 때 한 바이올린에 어떻게 그려지나」로 바꾸는 안 | 위 `split` 대목 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 7 · 질문정답 2 · 낡음 6 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### python-data-science/12-plotly-interactive

본 것: `2-summary.md` 374줄 · `1-question.md` 225줄 · `3-answer.md` 674줄. 원본의 Express · Graph Objects · Subplots 블록 넷을 문자열에서 꺼내 plotly 7.2.0 으로 돌렸다(`show` 는 불린 횟수만 세게 바꿔 끼웠다) — 넷 다 예외 없이 돌았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:283 | 사실 | `'xy'` 칸에 파이를 넣으면 「어떤 오류가 나는지는 확인 필요」 → `ValueError` 와 그 말 | 실행: "Trace type 'pie' is not compatible with subplot type 'xy' at grid position (1, 2)" | 고침 |
| 2-summary:156 · 3-answer:77 | 사실 | 「축이 없어서」는 풀이(추론) → `make_subplots` 설명글의 말을 옮기고 풀이임을 남김 | `make_subplots` 의 `specs`: "'xy': 2D Cartesian subplot type for scatter, bar, etc." · "'domain': Subplot type for traces that are individually positioned. pie, parcoords, parcats, etc." | 고침 |
| 2-summary:96 | 사실 | 세로축 범위를 고정하는 까닭(추론) → 문서의 말 | [plotly.py 애니메이션 안내](https://github.com/plotly/plotly.py/blob/main/doc/python/animations.md): "Plotly Express will *not* automatically compute the union of all x/y/color ranges, so these must be specified manually to avoid scale jumps across frames" | 고침 |
| 2-summary:307 | 사실 | `fig.show()` 가 「노트북 등에서는 다르게 뜰 수 있음(확인 필요)」 → 기본 렌더러와 자동 고르기 | [렌더러 안내](https://github.com/plotly/plotly.py/blob/main/doc/python/renderers.md): "`plotly.py` attempts to autodetect an appropriate renderer at startup" | 고침 |
| 2-summary:369 ~ 372 · 374 | 사실 | `(확인 필요)` 다섯의 표시를 떼고 확인한 값을 적음(`px` 가 `go.Figure` 를 돌려줌 · `update_traces` · `include_plotlyjs` · kaleido · `@callback` 의 두 꼴) | 실행(`isinstance(px.scatter(…), go.Figure)` 참 · 저장 크기 4,829,188 / 13,524 바이트 · "Image export requires the Kaleido package, v1.0.0 or greater") · `write_html` 설명글 · Dash `_callback.py`: "`@dash.callback` is an alternative to `@app.callback` … introduced in Dash 2.0." | 고침 |
| 2-summary:373 | 낡음 | `run_server` → `run` 의 「버전 경계는 확인 필요」 → 2.4.0 에서 이름이 생기고 3.0.0 에서 옛 이름이 없어짐 | [Dash 변경 기록](https://github.com/plotly/dash/blob/dev/CHANGELOG.md) 2.4.0: "Rename `app.run_server` to `app.run` while preserving `app.run_server` for backwards compatibility." · 3.0.0: "`Dash.run_server` has been removed in favor of `Dash.run`." | 고침 |
| 3-answer:56 | 질문정답 | 정답 3 의 「예상(실행하지 않음)」 → 원본 블록을 돌려 `show` 가 한 번, 마지막 산점도에서 불린 것을 확인 | 실행 | 고침 |
| 2-summary (5) 절 · 「구현 세부사항」의 주소 줄 | 사실 | Dash 조각은 돌리지 못했다 — 기본 주소 `127.0.0.1:8050` 은 `dash.py` 의 코드(`host or "127.0.0.1"` · `os.getenv("PORT", "8050")`)로만 맞음을 보았고, 콜백이 실제로 도는지는 보지 못했다 | Dash 저장소의 `dash/dash.py` | 확인하지 못함 |
| 2-summary 「더 들어가면」의 `run_server` 줄 | 구조 | Dash 3 부터는 옛 글의 `app.run_server` 가 곧바로 오류다 — 「어디서 틀리나」로 올리는 안 | 위 변경 기록 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-data-science/13-time-series

본 것: `2-summary.md` 345줄 · `1-question.md` 204줄 · `3-answer.md` 722줄. 정답 코드의 함수를 꺼내 노이즈를 뺀 데이터 · 기울기를 바꾼 데이터 · 트렌드만 남긴 데이터로 다시 돌리고, 같은 데이터를 statsmodels 의 `adfuller` · `seasonal_decompose` · `acf` · `ARIMA` · `SARIMAX` 에 넣어 견주었다. 퀴즈 1 ~ 5 의 값과 「문법」 절의 손 계산은 모두 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:154 · 3-answer:64 | 사실 | 「트렌드가 있으면 … 모든 lag 에 양의 상관이 얹힌다」 → lag 가 작을 때로 한정(이 예제의 lag 1 ~ 24 에서는 양수 · 120개에서 lag 44 부터 음수). 정답 3 의 같은 말과 추론 표시도 함께 | 실행: 트렌드만 남긴 120개의 이 예제 ACF — lag 6 0.8502 · lag 24 0.416 · lag 43 0.017 · lag 44 −0.0015 · lag 60 −0.2501. 트렌드를 뺀 데이터의 lag 6 은 −0.8716 | 고침 |
| 2-summary:258 · 264 · 3-answer:120 | 사실 | 반 칸 치우침의 크기 「약 0.25 · 약 3(추론)」 → 0.25(기울기의 절반) · 3 으로 확정 | 실행: 노이즈를 뺀 데이터에서 `trend[6]` − 참값 = −0.25 · 계절성 12개의 합 3.0. 기울기 2.0 이면 −1.0 · 12.0, 기울기 −1.0 이면 +0.5 · −6.0 | 고침 |
| 2-summary:276 | 사실 | `lag=24` 가 작은 데에 분모의 몫이 있다(추론) → `n - lag` 로 나눈 값을 적음 | 실행: lag 12 0.7451 → 0.8279 · lag 24 0.5221 → 0.6526 | 고침 |
| 2-summary:282 | 사실 | 「버전이 달라도 `gauss` 수열이 같다는 보장은 없다(확인 필요)」 → 문서가 보장하는 것은 `random()` 뿐 | [CPython `random.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/random.rst): "Most of the random module's algorithms and seeding functions are subject to change across Python versions, but two aspects are guaranteed not to change: … The generator's `random()` method will continue to produce the same sequence when the compatible seeder is given the same seed." | 고침 |
| 2-summary:286 | 사실 | 「라이브러리의 표준 분해 · ACF 와 정의가 다를 수 있다(확인 필요)」 → 분해는 다르고(13칸 창 · 합 0) ACF 의 분모는 같다 | statsmodels 0.15.0 `seasonal_decompose` 코드: `filt = np.array([0.5] + [1] * (period - 1) + [0.5]) / period` · `period_averages -= np.mean(period_averages, axis=0)` · `acf` 의 `adjusted`: "If True, then denominators for autocovariance are n-k, otherwise n." · 실행: 같은 데이터의 `acf` 여섯 값이 이 예제와 같고 계절성 합은 0 | 고침 |
| 2-summary:288 | 사실 | API 가 「버전마다 달라질 수 있다(확인 필요)」 → statsmodels 쪽은 돌려 확인 · `auto_arima` 는 정의만 읽음 | 실행(0.15.0) · pmdarima 저장소 `pmdarima/arima/auto.py` 의 `def auto_arima(… m=1, seasonal=True, …)` | 고침 |
| 2-summary:340 ~ 345 | 사실 | `(확인 필요)` 여섯의 표시를 떼고 확인한 값을 적음(ADF 의 귀무가설 · 2×12 이동 평균 · 합을 0 으로 · 곱셈 모형 · pandas 의 `rolling` · `ewm` · PACF) | `adfuller` Notes: "The null hypothesis of the Augmented Dickey-Fuller is that there is a unit root" · 실행: 이 데이터의 p 0.92 · 한 번 차분하면 4e-13 · [Forecasting: Principles and Practice 3판](https://otexts.com/fpp3/classical-decomposition.html): "If m is an even number, compute the trend-cycle component using a 2×m-MA" · "adjusted to ensure that they add to zero" · [같은 책의 ARIMA 장](https://otexts.com/fpp3/non-seasonal-arima.html): "there is a significant spike at lag p in the PACF, but none beyond lag p" · 실행(pandas 3.1.2): `ewm(alpha=0.3)` 의 둘째 값 105.37 · `adjust=False` 면 102.39 | 고침 |
| 2-summary:288 | 사실 | `auto_arima` 는 돌리지 못했다(pmdarima 를 깔지 않음) — `best_model.order` · `seasonal_order` 는 그 저장소의 `arima.py` 에 속성이 있는 것만 보았다 | pmdarima 저장소 | 확인하지 못함 |
| 2-summary 「어디서 틀리나 6 · 7」 | 구조 | 틀린 곳(반 칸 치우침 · 합이 0 이 아님)과 고치는 법(2×12 이동 평균 · 평균 빼기)이 「더 들어가면」에 떨어져 있다 — 6 · 7 의 끝에 고치는 법을 한 줄씩 잇는 안 | — | 제안 |
| 2-summary (5) 절 | 구조 | `lag=6` 이 작은 까닭을 말로만 푼다 — 「트렌드만 · 트렌드를 뺀 것 · 원본」 세 줄의 ACF 표(0.85 · −0.87 · 0.16)를 두는 안 | 위 실행 값 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 13 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### python-data-science/14-image-processing

본 것: `2-summary.md` 392줄(고친 뒤 393) · `1-question.md` 233줄 · `3-answer.md` 570줄. 퀴즈 1 ~ 3 의 조각과 「어디서 틀리나」의 장면(JPEG 로 저장 · 회전 · 마스크 없는 `paste` · 크기가 다른 `blend` · `with`)을 Pillow 13.0.0 으로 돌렸다 — 답은 모두 맞았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:295 · 330 | 낡음 | 「`LANCZOS` 가 품질이 가장 좋다」(원본 팁 · 「Pillow 문서와 일반적 평가(확인 필요)」) → 12 까지 맞고 13.0.0 에서 더해진 `MKS2021` 이 문서의 비교 표에서 더 높다 | [Pillow 13.0.0 `concepts.rst`](https://github.com/python-pillow/Pillow/blob/13.0.0/docs/handbook/concepts.rst): `Resampling.MKS2021` "versionadded:: 13.0.0" · 「Filters comparison table」의 LANCZOS 별 넷 · MKS2021 별 다섯(속도는 둘 다 별 하나) | 고침 |
| 2-summary:318 · 332 | 사실 | 원본 팁 「with문은 지원하지 않는다」가 「의심스럽다(확인 필요)」 → 틀렸다 | [Pillow 문서 `Image.rst`](https://github.com/python-pillow/Pillow/blob/13.0.0/docs/reference/Image.rst)의 예제 `with Image.open("hopper.jpg") as im:` · 실행 | 고침 |
| 2-summary:323 · 334 | 사실 | 원본 주석 「`textbbox` (Pillow 10+)」가 「의심스럽다(확인 필요)」 → 8.0.0 에서 들어왔고 10.0.0 에서는 `textsize` 가 없어짐(그 자리를 잇는 것은 `textbbox` 와 너비만 재는 `textlength`) | `ImageDraw.rst` 의 `textbbox`: "versionadded:: 8.0.0" · `deprecations.rst` 「Font size and offset methods」: "deprecated:: 9.2.0 · versionremoved:: 10.0.0 … `ImageDraw.textsize()`" · 실행(13.0.0 에 `textsize` 없음) | 고침 |
| 2-summary:333 | 사실 | `Image.Resampling` · `Image.Transpose` 가 「특정 버전 이후(확인 필요)」 → 9.1.0 | `releasenotes/9.1.0.rst` 「Constants」: "Instead, `enum.IntEnum` classes have been added." | 고침 |
| 2-summary:268 · 331 | 사실 | 「JPEG 로 저장할 이미지는 `RGB`(또는 `L`) 모드여야 한다」 → 저장되는 모드와 안 되는 모드를 실행 값으로(`CMYK` · `1` 도 저장된다) · 오류의 이름 | 실행: `RGBA` · `LA` · `P` 는 "OSError: cannot write mode … as JPEG" · `L` · `CMYK` · `1` 은 저장됨 | 고침 |
| 2-summary:308 | 사실 | `blend` 의 「에러가 난다」 → 오류의 이름과 모드가 달라도 같다는 것 | 실행: "ValueError: images do not match" | 고침 |
| 2-summary:387 ~ 393 | 사실 | `(확인 필요)` 일곱의 표시를 떼고 확인한 값을 적음(`thumbnail` 의 `None` · 키우지 않음 · `format` 이 `None` · 지연 로딩 · `exif_transpose` · `ImageOps.fit` · `numpy.array`) | `Image.py` 의 `thumbnail`: "modifies the image to contain a thumbnail version of itself, no larger than the given size" · `open`: "This is a lazy operation; this function identifies the file, but the file remains open and the actual image data is not read from the file until you try to process the data" · 실행 | 고침 |
| 3-answer:10 · 24 · 38 | 질문정답 | 정답 1 ~ 3 의 「예상(실행하지 않음)」 → 돌려 같은 값을 확인한 것으로 | 실행: `(200, 100)` · `(1600, 1200) (800, 600)` · `(350, 150, 650, 450)` | 고침 |
| 2-summary (2) 절의 리샘플링 표 | 구조 | 표가 「원본의 설명」(최고 품질 · 빠름 · 가장 빠름)만 싣는다 — Pillow 문서의 비교 표(줄이기 · 키우기 · 속도의 별)를 옮겨 싣고 `BICUBIC`(`resize` · `thumbnail` 의 기본값) · `MKS2021` 줄을 더하는 안 | 위 `concepts.rst` · 실행(`thumbnail` 의 `resample` 기본값 `BICUBIC`) | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 15 · 질문정답 3 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-data-structures/07-bisect

본 것: `2-summary.md` 347줄 · `1-question.md` 219줄 · `3-answer.md` 377줄(셋 다 끝까지 읽음). (2) 절의 손 흐름 · 퀴즈 1 ~ 4 · 정답 6 의 값을 3.12.3 으로 확인했다 — 모두 맞았다. `1-question.md` · `3-answer.md` 는 고친 곳이 없다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:344 | 사실 | 연습 파일을 `bisect.py` 로 지으면 「그 파일을 가져올 수 있다 — 다르게 짓는 편이 안전하다(확인 필요)」 → 실제로 오류가 나고, 정답 글의 실행은 파일 이름이 `example.py` 라 만나지 않았다는 것(`-I` 로 돌리면 `bisect.py` 라는 이름이어도 오류가 없다) | 실행(3.12.3): 정답 코드를 `bisect.py` 로 저장해 돌리면 "AttributeError: partially initialized module 'bisect' has no attribute 'bisect_left' (most likely due to a circular import)" · `python3 -I` 로는 끝까지 돎 | 고침 |
| 2-summary:343 | 사실 | `key` 인자가 3.10 부터 「생겼다고 알려져 있다(확인 필요)」 → 문서로 확정하고 `bisect_*` 와 `insort_*` 가 `x` 를 다르게 다루는 것을 더함 | [CPython `bisect.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/bisect.rst): "versionchanged:: 3.10 Added the *key* parameter." · "the key function is not applied to the *x* value" · `insort`: "the *key* function (if any) is applied to *x* for the search step but not for the insertion step" | 고침 |
| 2-summary:347 | 사실 | 내림차순 리스트(확인 필요) → 돌린 값 | 실행: `bisect_left([9, 7, 5, 3, 1], 7)` = 5 · 부호를 뒤집은 리스트에서 1 · `key=lambda v: -v` 에 `-7` 을 넘기면 1 | 고침 |
| 2-summary:342 · 345 · 346 | 사실 | `(확인 필요)` 셋의 표시를 떼고 근거를 적음(`lo` · `hi` · sortedcontainers 의 구조 · `heapq`) | `bisect.rst`: "The parameters *lo* and *hi* may be used to specify a subset of the list" · [sortedcontainers 구현 설명](https://github.com/grantjenks/python-sortedcontainers/blob/master/docs/implementation.rst): "using only one list and `bisect.insort` would produce sluggish behavior for lengths exceeding ten thousand. So the implementation … uses a list of lists" · [`heapq.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/heapq.rst): "its smallest element is always the root, `heap[0]`" · "This is clearly logarithmic on the total number of items in the tree." | 고침 |
| 2-summary:289 · 290 | 사실 | 「C 로 구현」 줄에 CPython 코드가 하는 일을 적음(순수 Python 판을 정의한 뒤 C 판으로 덮어씀) · O(n) 삽입 줄에 문서의 말을 더함 | CPython `Lib/bisect.py`: `try: from _bisect import *` / `except ImportError: pass` · `bisect.rst`: "the *O*(log *n*) search is dominated by the slow *O*(*n*) insertion step" | 고침 |
| 2-summary:289 | 사실 | 다른 구현(PyPy)에서 어떤지 — PyPy 저장소의 그 자리를 열지 못해 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary 「더 들어가면」의 `bisect.py` 줄 | 구조 | 정답 코드의 파일 이름이 바로 `reference/bisect.py` 라 그대로 받아 돌리면 곧바로 이 오류를 만난다 — 「어디서 틀리나」로 올리는 안(질문 글의 「확인 방법」은 이미 다른 이름으로 저장하라고 적는다) | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 8 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 03 의 출처 대조

사실 · 낡음 · 질문정답으로 고친 것을 모두 출처를 새로 받거나 다시 돌려 견주었다. 틀렸거나 넓게 말한 둘을 바로잡았다.

- 07-bisect `2-summary.md` 의 `bisect.py` 줄: 정답 글의 실행이 오류를 비켜 간 까닭을 `-I` 하나로 적었으나, 정답 글의 명령은 `python3 -I example.py` 라 파일 이름만으로도 이미 비켜 간다 → 두 까닭을 나누어 적음.
- 14-image-processing `2-summary.md` 「어디서 틀리나 10」: 「10 부터는 `textbbox()` 를 써야 한다」 → `textlength()` 도 대신할 수 있음을 더함(`deprecations.rst` 의 「Use instead」 칸: `textbbox` · `textlength` · `multiline_textbbox`).

### 묶음 03 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험 387 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(17 · 16 · 24 · 18 · 27)와 `3-answer.md` 의 `### N.` 수(10 · 9 · 10 · 10 · 10)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 11 · 10 · 13 · 17 · 8 줄 — 모두 정리 글의 2할에 한참 못 미친다.
- 커밋: 주제 11 은 둘(정답 2 · 3 의 실행 확인을 나중에 더함), 나머지는 하나씩.

### 다음 묶음이 알아야 할 것

- 원본 팁 · 주석이 「지금의 판」에서 틀린 곳이 주제마다 하나씩 있었다(seaborn 의 `ci` · Pillow 의 「with 를 지원하지 않는다」 · 「LANCZOS 가 가장 좋다」). 글은 이것을 「의심스럽다(확인 필요)」로 남겨 두었고, 라이브러리의 설명글과 변경 기록으로 모두 풀렸다. 새 판이 낸 새 기능(Pillow 13.0.0 의 `MKS2021`)이 「가장 ~ 하다」는 말을 낡게 만든 곳도 있었다 — 최상급 표현은 지금 판의 문서와 견준다.
- 글이 스스로 단 「추론」 가운데 넓게 말한 것이 하나 틀렸다(13 의 「모든 lag 에 양의 상관」). 추론 표시는 조건을 바꿔(노이즈를 빼고 · 한 성분만 남겨) 돌려 보면 맞는 범위가 드러난다.
- 정답 글의 「정답 코드」와 「실행 결과」는 스크립트로 꺼내 돌려 견주면 한 번에 확인된다(이 묶음의 다섯은 글자까지 같았다).
- 표준 모듈과 같은 이름의 정답 코드 파일(`reference/bisect.py`)은 그대로 돌리면 자기 자신을 가져와 오류가 난다 — `python-data-structures` 의 남은 주제(`heapq` · `collections` 따위)에서도 같은 일이 있는지 본다.
- 더 든 휠: pandas · matplotlib(contourpy · cycler · fonttools · kiwisolver · pyparsing · pillow · packaging · python-dateutil · six) · seaborn · plotly · statsmodels · patsy · tzdata · pytz. Dash · pmdarima · kaleido 는 깔지 않았다.

## 묶음 04 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a` · 이 묶음을 시작한 자리 `4cc1f9c79`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
돌린 판: Python 3.12.3(이 PC) · 3.11.18(이 PC) · 3.13.18 · 3.14.11 · 3.15.3(python-build-standalone 의 2026-12-15 배포본을 저장소 밖에 풀어 씀) · requests 2.31.0 · urllib3 2.0.7(리눅스 x86-64).\
정답 글의 「정답 코드」 블록은 다섯 주제 모두 꺼내 돌렸다. 「실행 결과」 블록이 있는 넷은 찍힌 것이 글자까지 같았고(3.12.3), `02-requests-advanced` 는 블록이 없어 찍힌 것을 퀴즈 1 ~ 3 의 답과 견주었다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-data-structures/11-linked-list

본 것: `2-summary.md` 333줄 · `1-question.md` 238줄 · `3-answer.md` 426줄(셋 다 끝까지 읽음). (3) ~ (5) 절의 손 흐름(중간 노드 · 사이클에서 만나는 자리 4 · 시작점 3 · a=2, b=1, c=3)과 퀴즈 1 ~ 4 · 8 의 값을 돌려 확인했다 — 모두 맞았다. `1-question.md` 는 고친 곳이 없다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:279 | 사실 | 「`list` 는 동적 배열」 줄의 「언어 명세가 내부 구조를 정하는지는 (확인 필요)」 → 문서의 설계 FAQ 가 CPython 의 구현으로 답한다는 것 | [CPython `Doc/faq/design.rst`](https://github.com/python/cpython/blob/3.14/Doc/faq/design.rst) 「How are lists implemented in CPython?」: "CPython's lists are really variable-length arrays, not Lisp-style linked lists. The implementation uses a contiguous array of references to other objects" | 고침 |
| 2-summary:328 | 사실 | 앞쪽 중간을 주는 조건이 「흔하다(확인 필요)」 → 돌려 본 범위(길이 1 ~ 11)와 빈 리스트에서 나는 오류 | 실행(3.12.3): 길이 2 · 4 · 6 · 8 · 10 에서 1 · 2 · 3 · 4 · 5 번째, 홀수에서는 한가운데 · `head=None` 이면 "AttributeError: 'NoneType' object has no attribute 'next'" | 고침 |
| 2-summary:330 | 사실 | 재귀 역전이 한도에 「걸릴 수 있다(확인 필요)」 → 돌린 값 | 실행(3.12.3 · 한도 1000): 노드 990개는 뒤집힘 · 1000개는 "RecursionError: maximum recursion depth exceeded" | 고침 |
| 2-summary:331 | 사실 | `deque` 의 「내부가 블록을 이은 구조라는 설명이 있다(확인 필요)」 → 문서의 O(1) 과 CPython 코드의 주석 | [`collections.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/collections.rst): "memory efficient appends and pops from either side of the deque with approximately the same O(1) performance in either direction" · [`Modules/_collectionsmodule.c`](https://github.com/python/cpython/blob/3.14/Modules/_collectionsmodule.c): "#define BLOCKLEN 64" · "Data for deque objects is stored in a doubly-linked list of fixed length blocks." | 고침 |
| 2-summary:332 | 사실 | `__slots__` 가 메모리를 「줄일 수 있다는 이야기가 있다(확인 필요)」 → 문서의 말과 잰 값 | [`datamodel.rst`](https://github.com/python/cpython/blob/3.14/Doc/reference/datamodel.rst): "The space saved over using `__dict__` can be significant." · 실행(3.12.3 · `tracemalloc` · 노드 10만 개): 노드 하나에 약 80 → 약 48바이트(`val` 에 같은 정수를 담아 이어 잰 값 — 노드마다 새 정수를 담고 리스트에 넣어 재면 정수 32 · 리스트 칸 8 이 함께 세어져 120 → 88) | 고침 |
| 3-answer:42 | 질문정답 | 정답 3 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 | 실행: `3 -> 2 -> 1` · `1` | 고침 |
| 2-summary:333 | 사실 | Brent 의 방법(확인 필요) — 1차 출처(Brent 1980 의 논문)를 열지 못해 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary 「어디서 틀리나 8」 · (1) 절의 첫 문단 | 구조 | (1) 절 51줄의 「바꿀 자리의 노드 참조를 쥐고 있으면 참조 몇 개만 바꾸면 되고」가 「어디서 틀리나 8」(단일 연결의 삭제는 **직전** 노드를 쥐고 있어야 O(1))보다 넓게 읽힌다 — 51줄에 「삭제는 직전 노드를」 한 마디를 더하는 안 | 정답 코드의 `delete`(직전 노드에서 멈춤) | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 5 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-data-structures/15-two-pointers

본 것: `2-summary.md` 354줄 · `1-question.md` 157줄 · `3-answer.md` 354줄(셋 다 끝까지 읽음). (1) · (3) ~ (6) 절의 손 흐름과 「어디서 틀리나 3 ~ 8」의 장면을 정답 코드의 함수로 돌렸다 — `target=16` 의 `(2, 5)` · 최소 길이 2 · `"abba"` 의 `('ab', 2)`(검사를 빼면 `('bba', 3)`) · `{0: 1}` 을 빼면 3 이 2 · `None` 을 받은 출력 줄의 `TypeError` 까지 글과 같았다. 틀린 곳은 하나였다. `1-question.md` 는 고친 곳이 없다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:281 | 사실 | 「`i` 중복을 건너뛰지 않으면 `[-1, -1, 2]` 같은 조합이 두 번 들어간다」 → 예제 입력에서 두 번 들어가는 것은 `[-1, 0, 1]` | 실행(3.12.3): `i` 건너뛰기만 뺀 `three_sum([-1, 0, 1, 2, -1, -4])` = `[[-1, -1, 2], [-1, 0, 1], [-1, 0, 1]]`(`[-1, -1, 2]` 가 겹치려면 `-1` 이 셋 있어야 한다 — `[-1, -1, -1, 2]` 에서 겹침) | 고침 |
| 2-summary:260 · 266 · 3-answer:68 · 75 | 질문정답 | 「(손으로 따라간 것 — 실행 아님)」 넷 → 정답 코드의 함수로 돌려 확인한 것으로 | 실행: `min_subarray_len(4, [2, -5, 4])` = 0 · `remove_duplicates([1, 2, 1])` = 3, 리스트는 그대로 | 고침 |
| 2-summary:300 | 사실 | dict 의 평균 O(1) 줄의 「(확인 필요)」 → 설계 FAQ 의 말(가정까지) | [`Doc/faq/design.rst`](https://github.com/python/cpython/blob/3.14/Doc/faq/design.rst) 「How are dictionaries implemented in CPython?」: "CPython's dictionaries are implemented as resizable hash tables." · "Assuming that you're storing keys that all have different hash values, this means that dictionaries take constant time -- O(1), in Big-O notation -- to retrieve a key." · 최악의 경우는 [`Doc/builtins/time-complexity.rst`](https://github.com/python/cpython/blob/3.14/Doc/builtins/time-complexity.rst): "In the worst case, when every key hashes to the same value, each of the *O*(1) operations below instead takes *O*(*n*) time." | 고침 |
| 2-summary:301 | 사실 | `list.sort()` 가 제자리 · 안정 정렬이라는 줄의 「(확인 필요)」 → 문서의 두 문장 | [`Doc/builtins/stdtypes.rst`](https://github.com/python/cpython/blob/3.14/Doc/builtins/stdtypes.rst)(3.14 가지에서는 이 자리로 옮겨져 있다): "This method sorts the list in place, using only `<` comparisons" · "The `sort()` method is guaranteed to be stable." | 고침 |
| 2-summary:302 | 사실 | Timsort 줄의 「(확인 필요)」 → CPython 이 Timsort 를 쓴다는 것과 O(n log n) 이라는 수치를 모두 문서로 확정 | [`Doc/howto/sorting.rst`](https://github.com/python/cpython/blob/3.14/Doc/howto/sorting.rst): "The Timsort algorithm used in Python does multiple sorts efficiently" · [`Objects/listsort.txt`](https://github.com/python/cpython/blob/3.14/Objects/listsort.txt) · [`Doc/builtins/time-complexity.rst`](https://github.com/python/cpython/blob/3.14/Doc/builtins/time-complexity.rst): "Sort (`l.sort()`)" 가 "*O*(*n* log *n*)" · "This is the worst case scenario. Sorting is adaptive and input that is already sorted or reverse-sorted takes only *O*(*n*) comparisons." | 고침 |
| 2-summary:350 ~ 354 | 사실 | 「더 들어가면」의 다섯 줄(해시맵 두 수의 합 · 빈도 dict 윈도우 · 단조 덱 · 4Sum · 사이클의 slow/fast) — 「흔하다」 · 「기법이 있다」는 말을 받칠 1차 출처가 없어 표시를 그대로 둠 | — | 확인하지 못함 |
| 2-summary 「어디서 틀리나 7」 | 구조 | 고친 줄이 길어졌다 — 「`i` 를 건너뛰지 않은 결과」와 「답을 찾은 뒤 `left`/`right` 를 건너뛰지 않은 결과」를 (7) 절의 그림 아래 두 줄짜리 표로 옮기는 안 | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 4 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 5(「더 들어가면」 다섯).

### python-data-structures/17-recursion

본 것: `2-summary.md` 410줄(고친 뒤 415) · `1-question.md` 199줄 · `3-answer.md` 393줄(셋 다 끝까지 읽음). 퀴즈 1 ~ 3 · 5 · 6 · 9 와 (5) ~ (8) 절의 손 흐름을 돌려 확인했다 — 모두 맞았다. 깊은 재귀는 다섯 판(3.11.18 ~ 3.15.3)으로 돌렸다. `1-question.md` 는 고친 곳이 없다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:316 ~ 320 · 3-answer:92 | 낡음 | 「한도를 너무 크게 잡으면 스택 오버플로로 프로세스가 죽을 위험」 뒤에, 실제로 어떻게 끝나는지가 버전과 호출 경로에 달렸다는 다섯 줄을 더함(순수 Python 재귀는 한도를 올리면 깊이 999,950 까지 돎 · C 내장 함수를 거치는 재귀는 3.11.18 에서 죽고 3.12 부터 `RecursionError`). 정답 7 에 그 대목을 가리키는 말을 더함 | [3.11 의 새 기능 글](https://github.com/python/cpython/blob/3.14/Doc/whatsnew/3.11.rst) 「Inlined Python function calls」: "Most Python function calls now consume no C stack space … This also means recursive functions can recurse significantly deeper (if the user increases the recursion limit with `sys.setrecursionlimit`)." · [3.12 의 새 기능 글](https://github.com/python/cpython/blob/3.14/Doc/whatsnew/3.12.rst): "The recursion limit now applies only to Python code. Builtin functions do not use the recursion limit, but are protected by a different mechanism that prevents recursion from causing a virtual machine crash." · [`sys.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/sys.rst) `setrecursionlimit`: "a too-high limit can lead to a crash" · 실행: 한도 1,000,100 에서 `depth(999950)` 이 다섯 판 모두 0.5초쯤에 끝남 · `max([n-1], key=f)` 로 자신을 부르는 깊이 10^5 재귀는 3.11.18 세그멘테이션 오류 · 3.12.3 · 3.13.18 "maximum recursion depth exceeded" · 3.14.11 · 3.15.3 "Stack overflow (used 8152 kB)" 라는 `RecursionError` | 고침 |
| 2-summary:412 | 낡음 | 「최근 CPython 버전에서 … 따로 다루도록 바뀌었다는 이야기가 있다 — 버전별 동작은 확인 필요」 → 3.11 · 3.12 의 두 변경 | 위 두 새 기능 글 | 고침 |
| 2-summary:331 | 사실 | 절반을 두 번 부르면 이점이 사라진다(추론) → 센 값 | 실행: `exp = 1024` 에서 호출 12번 / 3071번(`exp = 4096` 은 14 / 12287) | 고침 |
| 2-summary:336 · 3-answer:106 | 질문정답 | `<` 로 바꾸면 차례가 안 지켜진다(추론) · 정답 9 의 「예상(실행하지 않음)」 → 표시를 단 값으로 돌려 확인 | 실행: `<=` 는 `[1R, 2L, 5L, 5R, 9R]` · `<` 는 `[1R, 2L, 5R, 5L, 9R]` | 고침 |
| 2-summary:344 · 359 | 사실 | 큰 `int` 의 곱셈 비용(확인 필요) 둘 → 잰 값 | 실행(3.12.3): 10자리 수의 제곱 0.7 µs · 1만 자리 1.0 ms · 10만 자리 37 ms · 100만 자리 1.55 s | 고침 |
| 2-summary:351 | 사실 | 기본 한도 1000 이 「CPython 구현의 기본값(확인 필요)」 → 코드의 상수와 문서가 수를 적지 않는다는 것 | [`Include/internal/pycore_ceval.h`](https://github.com/python/cpython/blob/3.14/Include/internal/pycore_ceval.h): "#  define Py_DEFAULT_RECURSION_LIMIT 1000" · `sys.rst`: "The highest possible limit is platform-dependent." · 실행: 다섯 판 모두 1000 | 고침 |
| 2-summary:352 | 사실 | `RecursionError` 가 「CPython 구현」 → 문서의 내장 예외 설명(다른 구현이 언제 알아채는지는 표시를 남김) | [`Doc/builtins/exceptions.rst`](https://github.com/python/cpython/blob/3.14/Doc/builtins/exceptions.rst): "It is raised when the interpreter detects that the maximum recursion depth (see `sys.getrecursionlimit()`) is exceeded. … versionadded:: 3.5 Previously, a plain `RuntimeError` was raised." | 고침 |
| 2-summary:410 · 411 · 413 · 414 | 사실 | `(확인 필요)` 넷의 표시를 떼고 근거를 적음(`lru_cache` · `threading.stack_size` · 너무 낮은 한도 · Timsort 와 안정 정렬) | [`functools.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/functools.rst)의 `fib` 예 · 실행(`fib(25)` 의 본문 실행 242,785 → 26) · [`threading.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/threading.rst) `stack_size`: "must be 0 (use platform or configured default) or a positive integer value of at least 32,768 (32 KiB)" · `sys.rst`: "If the new limit is too low at the current recursion depth, a `RecursionError` exception is raised. … versionchanged:: 3.5.1" · 실행: "cannot set the recursion limit to 10 at the recursion depth 52: the limit is too low" · 정렬은 15-two-pointers 의 근거와 같음 | 고침 |
| 3-answer:54 · 77 | 질문정답 | 정답 3 의 「예상(실행하지 않음)」 · 정답 5 의 추론 표시 → 돌려 확인한 것으로 | 실행: `exp` 가 `[10, 5, 4, 2, 1, 0]` 여섯 번 · `reversed` 를 뺀 판은 `[8, 7, 6, 5, 4, 3, 2, 1]` | 고침 |
| 2-summary:353 | 사실 | 「꼬리 재귀도 프레임을 쌓는다 — 다른 Python 구현의 동작은 확인 필요」 — CPython 은 `factorial_tail(100000)` 이 `RecursionError` 인 것을 돌려 보았고, 다른 구현은 보지 못해 표시를 그대로 둠 | 실행(3.12.3) | 확인하지 못함 |
| 2-summary (4) 절의 그림 · 1-question 7 | 구조 | (4) 절의 그림은 「한도는 높지만 실제 스택이 모자람 → 스택 오버플로」를 한 갈래로만 그린다 — 3.12 부터의 세 갈래(순수 Python 호출은 돎 · C 를 거치면 `RecursionError` · 그래도 문서는 크래시를 경고)로 나누는 안. 질문 7 「한도를 `10**6` 으로 올리면 깊이 `10**6` 의 재귀가 안전해지는가」는 답(「안전해지지 않는다」)이 문서의 경고로는 맞지만 지금 판에서 순수 Python 재귀는 실제로 돈다 — 「무엇이 여전히 보장되지 않는가」로 물음을 좁히는 안 | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 9 · 질문정답 4 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2(다른 구현의 `RecursionError` · TCO).

### python-interview/13-memory-management

본 것: `2-summary.md` 335줄(고친 뒤 339) · `1-question.md` 280줄 · `3-answer.md` 409줄(셋 다 끝까지 읽음). 정답 코드를 다섯 판으로 돌려 출력을 줄마다 견주었다 — 3.11.18 · 3.12.3 은 글의 「실행 결과」와 같고, 3.14.11 · 3.15.3 은 임계값 줄 하나, 3.13.18 은 임계값 줄과 「수집된 객체」 줄이 달랐다. `1-question.md` 는 고친 곳이 없다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:64 · 218 · 230 ~ 236 · 3-answer:30 · 396 | 낡음 | 「`getrefcount` 는 … 늘 실제보다 1 크게 보인다」 → 「늘」을 떼고, 3.14 부터 함수 안에서는 1 · 2 · 5 가 나온다는 것과 문서의 한정을 「어디서 틀리나 1」에 더함. 정답 2 에도 한 마디 | [3.14 의 새 기능 글](https://github.com/python/cpython/blob/3.14/Doc/whatsnew/3.14.rst): "The interpreter internally avoids some reference count modifications when loading objects onto the operands stack by borrowing references when possible. This can lead to smaller reference count values compared to previous Python versions." · [`sys.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/sys.rst) `getrefcount`: "The count returned is generally one higher than you might expect" · "do not rely on the returned value to be accurate, other than a value of 0 or 1" · 실행: 1절의 코드를 함수에 넣으면 3.11.18 · 3.12.3 · 3.13.18 은 `(2, 3, 6)`, 3.14.11 · 3.15.3 은 `(1, 2, 5)` · 모듈 최상위에서는 다섯 판 모두 2 | 고침 |
| 2-summary:273 ~ 275 · 283 · 3-answer:112 | 낡음 | 「CPython 의 버전에 따라 세대 구조나 기본 임계값이 달라질 수 있다(확인 필요)」 → 임계값이 3.13 부터 `(2000, 10, 10)`(3.14.0 ~ 3.14.4 는 `(2000, 10, 0)`) · 세대가 3.14.0 ~ 3.14.4 에서 둘이었다가 3.14.5 · 3.15 에서 셋으로 돌아옴 | 실행: `gc.get_threshold()` 가 3.11.18 · 3.12.3 `(700, 10, 10)` · 3.13.18 · 3.14.11 · 3.15.3 `(2000, 10, 10)` · [3.14 의 새 기능 글](https://github.com/python/cpython/blob/3.14/Doc/whatsnew/3.14.rst): "Python 3.14.0-3.14.4 shipped with a new incremental GC. However, due to a number of reports of significant memory pressure in production environments, it has been reverted back to the generational GC from 3.13. This is the GC now used in Python 3.14.5 and later." · "There are now only two generations: young and old."(3.14.0 ~ 3.14.4 의 설명) · "The third value is now meaningless and is always zero."(같은 자리의 `get_threshold` 설명 · v3.14.0 의 `Modules/gcmodule.c` 도 셋째 칸에 `0` 을 적어 돌려준다) · [3.15 의 새 기능 글](https://github.com/python/cpython/blob/3.15/Doc/whatsnew/3.15.rst): "This is the GC now used in Python 3.14.5 and later and Python 3.15." · [`gc.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/gc.rst): "versionchanged:: 3.14.5 Generation 1 is reintroduced to maintain GC behavior from 3.13." | 고침 |
| 2-summary:339 | 낡음 | 「점진적 GC 가 진행됐다(확인 필요)」 → 실렸다가 되돌려진 판 | 위 두 새 기능 글 | 고침 |
| 2-summary:284 · 3-answer:55 | 사실 | `gc.collect()` 의 2 가 「버전에 따라 다를 수 있다(확인 필요)」 → 문서의 말과 판마다의 값(3.13.18 의 첫 호출은 9) | `gc.rst`: "The sum of collected objects and uncollectable objects is returned." · 실행: 3절의 호출이 3.11.18 · 3.12.3 · 3.14.11 · 3.15.3 은 2, 3.13.18 은 9(4절의 호출은 다섯 판 모두 2) | 고침 |
| 2-summary:281 | 사실 | 「언어 명세는 해제 시점을 약속하지 않는다(확인 필요)」 → 데이터 모델 장의 말 | [`datamodel.rst`](https://github.com/python/cpython/blob/3.14/Doc/reference/datamodel.rst): "CPython currently uses a reference-counting scheme with (optional) delayed detection of cyclically linked garbage … Other implementations act differently and CPython may change. Do not depend on immediate finalization of objects when they become unreachable" | 고침 |
| 2-summary:258 · 269 · 3-answer:83 · 401 | 질문정답 | 추론 표시 넷(꺼낸 값을 이름에 담으면 강한 참조 · 6절의 `gc.collect()` 는 안전장치 · 꺼진 동안의 즉시 해제 · 풀이 요점) → 돌려 확인한 것으로 | 실행(3.12.3): `h = w()` 를 쥔 채 `del o` 하면 `w()` 가 객체, `del h` 에서 `__del__` · `WeakValueDictionary` 는 `gc.collect()` 없이 `del` 바로 뒤 `len` 0 · `gc.disable()` 뒤 `del` 한 객체의 `__del__` 이 그 자리에서 불림 | 고침 |
| 2-summary:332 ~ 338 | 사실 | `(확인 필요)` 일곱의 표시를 떼고 근거를 적음(PEP 442 · 약한 참조를 못 받는 타입 · `finalize` · 끝날 때의 `__del__` · 꺼 둔 채 `collect` · PyPy · 불멸 객체) | `gc.rst` `garbage`: "versionchanged:: 3.4 Following PEP 442, objects with a `__del__()` method don't end up in `gc.garbage` anymore." · [`weakref.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/weakref.rst): "Several built-in types such as `list` and `dict` do not directly support weak references but can add support through subclassing" · "Other built-in types such as `tuple` and `int` do not support weak references even when subclassed."(CPython 구현 세부) · `finalize(obj, func, /, *args, **kwargs)`: "Return a callable finalizer object which will be called when *obj* is garbage collected." · `datamodel.rst`: "It is not guaranteed that `__del__()` methods are called for objects that still exist when the interpreter exits." · "Without a `__weakref__` variable for each instance, classes defining `__slots__` do not support weak references to its instances." · `gc.rst` `disable`: "Disable automatic garbage collection." · [PyPy `cpython_differences.rst`](https://github.com/pypy/pypy/blob/main/pypy/doc/cpython_differences.rst): "The garbage collectors used or implemented by PyPy are not based on reference counting, so the objects are not freed instantly when they are no longer reachable." · "PyPy does not implement that[`sys.getrefcount`]" · `sys.rst`: "versionchanged:: 3.12 Immortal objects have very large refcounts that do not match the actual number of references to the object." · 실행: `weakref.ref(5)` · `[1]` · `(1,)` 는 `TypeError`, `list` 의 하위 클래스는 됨, `int` · `tuple` 의 하위 클래스는 안 됨 · `sys.getrefcount(None)` 4294967295(3.12.3 · 3.13.18) · 3221225472(3.14.11 · 3.15.3) | 고침 |
| 1-question 2 의 제목 「`sys.getrefcount` 가 늘 하나 크게 보이는 까닭」 · 2-summary (1) 절의 표 | 구조 | 「늘」이 3.14 부터 함수 안에서는 맞지 않는다(질문의 두 물음은 모듈 최상위의 예제를 두고 물어 답이 그대로 맞으므로 고치지 않았다) — 제목의 「늘」을 「이 예제에서」로 바꾸는 안. (1) 절의 표에 「함수 안(3.14 부터)」 열을 더하는 안 | 위 실행 | 제안 |
| 3-answer 「실행 결과」 · 2-summary (4) 절 135줄 | 구조 | 「실행 결과」가 3.12.3 의 것 하나다 — 임계값 줄이 `(2000, 10, 10)` 으로 찍히는 판(3.13 부터)의 것을 나란히 싣는 안(실험 기록은 지어 고치지 않았다) | 위 실행 | 제안 |
| 2-summary:284 | 사실 | 3.13.18 에서 첫 `gc.collect()` 가 9 를 돌려주는 까닭(이 예제의 두 `Node` 말고 무엇이 세어졌는지) | — | 확인하지 못함 |

문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 4 · 낡음 7 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### python-libraries/02-requests-advanced

본 것: `2-summary.md` 384줄(고친 뒤 385) · `1-question.md` 175줄 · `3-answer.md` 353줄(셋 다 끝까지 읽음). 글은 「실행하지 않음」으로 적혀 있었다 — 정답 코드를 requests 2.31.0 · urllib3 2.0.7 로 돌려 끝까지 도는 것(exit 0)과 퀴즈 1 ~ 3 의 답을 확인했고, 재시도 · 타임아웃은 이 PC 안에 세운 작은 HTTP 서버(늘 503 · `Retry-After` 를 단 429 · 한 바이트씩 흘려보내기)로 돌려 보았다. `1-question.md` 는 고친 곳이 없다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:282 ~ 284 · 114 | 사실 | 원본 주석 「`backoff_factor=1` 이면 1초, 2초, 4초…」가 「의심스럽다 — 첫 재시도에 기다리지 않는 버전이 있는 것으로 안다(확인 필요)」 → 틀렸다: 0초, 2초, 4초(1.26 · 2.x 가 같다). 114줄의 「의심점」도 「틀린 까닭」으로 | [urllib3 `util/retry.py`](https://github.com/urllib3/urllib3/blob/main/src/urllib3/util/retry.py): "A backoff factor to apply between attempts after the second try (most errors are resolved immediately by a second try without a delay). … if the backoff_factor is 0.1, then `Retry.sleep` will sleep for [0.0s, 0.2s, 0.4s, 0.8s, ...] between retries. No backoff will ever be longer than `backoff_max`." · `get_backoff_time`: `if consecutive_errors_len <= 1: return 0` · [1.26.x 의 같은 파일](https://github.com/urllib3/urllib3/blob/1.26.x/src/urllib3/util/retry.py): `backoff_value = self.backoff_factor * (2 ** (consecutive_errors_len - 1))` · 실행(2.0.7): `get_backoff_time()` 이 `[0, 2.0, 4.0]` · 늘 503 인 서버에 요청 넷, 6.0초 | 고침 |
| 2-summary:292 ~ 294 · 319 | 사실 | 「`ConnectTimeout` 은 두 부모를 둔다고 알려져 있다(확인 필요)」 → 코드로 확정 · 원본 그림에 없는 클래스의 이름 | [requests `exceptions.py`](https://github.com/psf/requests/blob/main/src/requests/exceptions.py): `class ConnectTimeout(ConnectionError, Timeout):` · `class ProxyError(ConnectionError):` · `class SSLError(ConnectionError):` · `class RetryError(RequestException):` · 실행(2.31.0): 닿지 않는 주소에 `timeout=(0.5, 1)` → `except ConnectionError` 절이 `ConnectTimeout` 을 잡음 | 고침 |
| 2-summary:308 | 사실 | 내장 `ConnectionError` 로는 「놓칠 수 있다(확인 필요)」 → 놓친다 | 같은 파일: `class RequestException(IOError):` · `class ConnectionError(RequestException):` · 실행: `issubclass(requests.exceptions.ConnectionError, builtins.ConnectionError)` 거짓 · `except ConnectionError:`(내장)가 `ConnectTimeout` 을 못 잡음 | 고침 |
| 2-summary:316 · 380 | 낡음 | 「매개변수 이름은 버전마다 다를 수 있다(확인 필요)」 · 「예전에는 `method_whitelist`(확인 필요)」 → 바뀐 판 | [urllib3 `CHANGES.rst`](https://github.com/urllib3/urllib3/blob/main/CHANGES.rst) 1.26.0: "Deprecated `Retry` options … `Retry(method_whitelist=...)` in favor of … `Retry(allowed_methods=...)`" · 2.0.0: "Removed deprecated `Retry` options `method_whitelist`, …" · 실행(2.0.7): "TypeError: Retry.__init__() got an unexpected keyword argument 'method_whitelist'" | 고침 |
| 2-summary:315 · 379 | 사실 | read timeout 이 「침묵 한도로 알려져 있다(확인 필요)」 → 문서의 말과 돌린 값. 「`timeout` 을 안 주면」 줄에 문서의 말 | [requests `quickstart.rst`](https://github.com/psf/requests/blob/main/docs/user/quickstart.rst): "`timeout` is not a time limit on the entire response download; rather, an exception is raised if the server has not issued a response for `timeout` seconds (more precisely, if no bytes have been received on the underlying socket for `timeout` seconds). If no timeout is specified explicitly, requests do not time out." · 실행: 0.3초마다 한 바이트씩 여섯 바이트 · `timeout=0.5` → 1.8초에 끝까지 받음 | 고침 |
| 2-summary:381 ~ 383 | 사실 | `(확인 필요)` 셋의 표시를 떼고 확인한 값을 적음(기본 재시도 메서드 · `Retry-After` · 재시도를 다 썼을 때) | `retry.py`: `DEFAULT_ALLOWED_METHODS = frozenset(["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE"])` · `RETRY_AFTER_STATUS_CODES = frozenset([413, 429, 503])` · "By default, we only retry on methods which are considered to be idempotent" · 실행: `POST` 는 한 번만 감 · `Retry-After: 1` 을 단 429 에 1.0초 기다림 · 다 쓰면 `RetryError`(요청 셋) · `raise_on_status=False` 면 503 응답을 돌려줌(요청 셋) | 고침 |
| 2-summary:384 | 낡음 | 멱등 키(확인 필요) → IETF 초안의 이름과 지금의 지위(판 번호는 적지 않음) | IETF datatracker 의 문서 목록(`draft-ietf-httpapi-idempotency-key-header` — 「The Idempotency-Key HTTP Header Field」 · 2026-11-21 에 고쳐진 초안 · RFC 번호 없음) | 고침 |
| 3-answer:10 · 24 · 40 | 질문정답 | 정답 1 ~ 3 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 | 실행: `HTTP 에러: 404 Not Found` · 세 줄의 `{'user': 'admin'}` · `Timeout 발생! 재시도 또는 fallback 처리` | 고침 |
| 2-summary:5 · 3-answer 「실행 결과」 · 「실행 검증」 | 구조 | 세 자리의 「실행하지 않음 — `requests` 없이 만들어」는 그대로 두었다(글의 실험 기록) — 이번에 돌린 출력(requests 2.31.0 · 36줄 · exit 0)을 「실행 결과」 블록으로 싣고 머리 줄을 고치는 안 | 실행 | 제안 |
| 2-summary (6) 절의 계층 그림 · 3-answer 9 | 구조 | 계층 그림이 `ConnectTimeout` 을 `Timeout` 아래에만 그린다 — 「원본이 보인 계층」 아래에 「실제 코드의 계층」(`ConnectTimeout` 이 두 부모 아래)을 하나 더 두고, 정답 9 에 「연결 타임아웃은 `ConnectionError` 로도 잡힌다」를 잇는 안 | 위 `exceptions.py` | 제안 |
| 2-summary:125 ~ 126 | 구조 | 「지수 백오프 — 예: 1초 → 2초 → 4초」는 일반 뜻풀이로는 맞지만 바로 위의 `Retry` 가 실제로 내는 값(0 · 2 · 4초)과 다르다 — 예를 「2초 → 4초 → 8초」처럼 `Retry` 와 겹치지 않는 수로 바꾸는 안 | 위 실행 | 제안 |
| 2-summary 전체 | 사실 | 가장 새 판(requests 2.34.2 · urllib3 2.x 의 지금 판)으로는 돌리지 않았다 — 코드와 문서는 두 저장소의 `main` 으로 읽었고 실행은 이 PC 에 깔린 2.31.0 · 2.0.7 이다 | [requests `HISTORY.md`](https://github.com/psf/requests/blob/main/HISTORY.md): "2.34.2 (2026-05-14)" | 확인하지 못함 |

문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 3 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 3 · 확인하지 못함 1.

### 묶음 04 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험 387 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(31 · 17 · 20 · 21 · 18)와 `3-answer.md` 의 `### N.` 수(10 · 9 · 9 · 9 · 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 5 · 6 · 16 · 21 · 17 줄 — 모두 정리 글의 2할에 한참 못 미친다.
- 커밋: 주제마다 하나씩.

### 묶음 04 의 출처 대조

사실 · 낡음 · 질문정답으로 고친 것을 모두 출처를 새로 받거나 다시 돌려 견주었다. 틀렸거나 넓게 말한 셋을 바로잡고, 못 찾았다던 출처 하나를 채우고, 고치다 빠뜨린 두 줄을 맞췄다.

- 13-memory-management `2-summary.md` 「어디서 틀리나 8」 · 보장 표 · `3-answer.md` 정답 9: 「임계값은 3.13 부터 `(2000, 10, 10)`」은 3.14.0 ~ 3.14.4 에서 맞지 않는다(`(2000, 10, 0)`) → 그 판들을 따로 적음.
- 13-memory-management `2-summary.md` 218줄 · `3-answer.md` 「풀이 요점」 첫 줄: 고친 「어디서 틀리나 1」과 달리 「1 크다」 · 「늘 더해져」로 남아 있었다 → 「대개」와 모듈 최상위라는 조건을 더함.
- 11-linked-list `2-summary.md` 의 `__slots__` 줄: 120 → 88바이트에는 값으로 담은 정수(32)와 담아 둔 리스트의 칸(8)이 섞여 있었다 → 노드만 잰 80 → 48바이트.
- 15-two-pointers `2-summary.md` 302줄: `list.sort()` 의 O(n log n) 은 파이썬 문서의 「Time complexity of operations on built-in types」에 있다 → 표시를 떼고 적음. 300줄의 최악의 경우도 같은 쪽의 말로 채움.

### 다음 묶음이 알아야 할 것

- 「CPython 구현 · 버전 의존(확인 필요)」이라고만 적힌 줄이 실제로 그 사이 바뀐 곳이 둘 있었다 — `gc` 의 기본 임계값(3.13 부터 `(2000, 10, 10)` · 3.14.0 ~ 3.14.4 는 `(2000, 10, 0)`)과 `sys.getrefcount` 의 「늘 하나 크다」(3.14 부터 함수 안에서는 아니다). 글의 「실행 결과」는 3.12.3 의 것이라 지금 판(3.14 · 3.15)의 배포본을 저장소 밖에 받아 정답 코드를 다시 돌려 견주면 달라진 줄이 바로 드러난다. 한 번 실렸다가 되돌려진 변경(3.14.0 ~ 3.14.4 의 점진적 GC)은 새 기능 글이 두 시기를 나란히 적는다 — 「바뀌었다」로만 고치지 말고 패치 판까지 본다.
- CPython 3.14 가지에서는 내장 타입 · 내장 예외의 문서가 `Doc/library/` 가 아니라 `Doc/builtins/`(`stdtypes.rst` · `exceptions.rst`)에 있다 — 옛 경로로 받으면 404 다.
- 원본 주석의 수치가 틀린 곳이 또 있었다(`backoff_factor=1` 의 「1초, 2초, 4초」 → 0 · 2 · 4초). 라이브러리 주제는 「실행하지 않음」이라고 적혀 있어도 이 PC 에 깔린 판으로 돌고, 네트워크가 필요한 동작은 `http.server` 로 세운 작은 서버로 볼 수 있다.
- 「~ 같은 조합이 두 번 들어간다」처럼 예를 든 줄은 그 예가 예제 입력에서 실제로 나오는지 돌려 본다(15 의 `[-1, -1, 2]` 는 `[-1, 0, 1]` 이었다).
- 다른 영역에 알릴 것: `cs/language/09-memory-management-models/2-summary.md` 83줄이 기본 임계값 `(700, 10, 10)` 을 3.12 의 실험 값으로 적는다(3.12 로 한정해 적어 틀리지는 않다) — 3.13 부터 `(2000, 10, 10)` 이라는 것과 3.14.0 ~ 3.14.4 의 세대 구조를 한 줄 더할 만하다. `cs/foundations/variables-and-memory/README.md` 256 ~ 262줄의 `sys.getrefcount(None)  # 4294967295` 는 3.12 · 3.13 의 값이고 3.14 · 3.15 에서는 3221225472 다.

## 묶음 05 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a` · 이 묶음을 시작한 자리 `6c47a6db7`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
이 묶음은 모두 `python-libraries/` 의 라이브러리 주제다. 글에 `(확인 필요)` 로 남아 있던 줄을 라이브러리의 문서 원문(저장소의 `docs/` 원본 · 변경 기록 · 코드)과 실행으로 확인했다.\
실행 환경: 저장소 밖에 지금 판을 받아 돌렸다 — FastAPI 0.168.4 · Starlette 1.11.2 · Pydantic 2.14.4 · SQLAlchemy 2.1.10 · Click 8.5.1(Python 3.13.18 · 리눅스 x86-64). FastAPI 는 `TestClient` 로, Click 은 `CliRunner` 로 불렀다(실제 서버 · 실제 터미널은 띄우지 않았다). 다섯 주제 모두 `1-question.md` 는 고친 곳이 없다.

### python-libraries/03-fastapi-basics

본 것: `2-summary.md` 300줄(고친 뒤 303) · `1-question.md` 197줄 · `3-answer.md` 426줄(셋 다 끝까지 읽음). 원본 예제가 문자열로 찍는 FastAPI 코드를 실제 앱으로 옮겨 퀴즈 2 · 3 · 6 · 7 · 9 의 답과 「문법」 절의 예를 돌려 보았다 — 모두 글과 맞았다(`/items?limit=12&q=1` → 셋 · `limit=-3` → 빈 목록 200 · `skip=-1` → 422 · 모델에 없는 키 `secret` 은 응답에서 빠짐 · 기본값 없는 `Optional[str]` 쿼리는 빠지면 422).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:223 ~ 226 · 3-answer:417 | 사실 | 「`class Config` 는 낡은 꼴로 남겨 둔 것으로 알려져 있다(확인 필요)」 → v2 에서 물러난 꼴이다 · 나오는 경고 · v2 의 꼴 | [Pydantic `docs/migration.md`](https://github.com/pydantic/pydantic/blob/main/docs/migration.md): "In Pydantic V2, to specify config on a model, you should set a class attribute called `model_config` to be a dict" · 실행(2.14.4): "PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0." | 고침 |
| 2-summary:296 | 사실 | 검증 실패의 422 (확인 필요) → 실제 응답 본문 | 실행: `GET /users/abc` → 422 · `{"detail":[{"type":"int_parsing","loc":["path","user_id"],…}]}` · FastAPI `exception_handlers.py` 의 `status_code=422` | 고침 |
| 2-summary:297 | 사실 | 기본 상태 코드 200 (확인 필요) | [FastAPI `tutorial/response-status-code.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/response-status-code.md): "`200` is the default status code, which means everything was \"OK\"." · 실행: `@app.post` 가 200 | 고침 |
| 2-summary:298 | 낡음 | 204 의 본문이 「버전에 따라 다를 수 있다(확인 필요)」 → 0.79.0 부터 본문을 뺀다(응답 객체를 직접 돌려주면 그대로 나간다) | [FastAPI `release-notes.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/release-notes.md) 0.79.0: "Setting `status_code` to `204`, `304`, or any code below `200` (1xx) will remove the body from the response." · 실행: `DELETE /items/3` → 204 · 본문 0바이트 | 고침 |
| 2-summary:299 | 사실 | `response_model` 의 필수 필드가 빠지면 (확인 필요) → `ResponseValidationError` · 500 | [FastAPI `tutorial/response-model.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/response-model.md): "If the data is invalid (e.g. you are missing a field), it means that *your* app code is broken, not returning what it should, and it will return a server error instead of returning incorrect data." · 실행: `{"id": 1}` 만 돌려주면 `ResponseValidationError`(빠진 필드 다섯 — `description` 포함) · 클라이언트는 500 | 고침 |
| 2-summary:300 | 사실 | `list[str]` 은 3.9 부터 (확인 필요) | CPython `Doc/whatsnew/3.9.rst`: "PEP 585, type hinting generics in standard collections" | 고침 |
| 2-summary:301 | 낡음 | 「요즘 FastAPI 는 `Annotated` 꼴을 권한다(확인 필요)」 → 0.95.0 부터 | [FastAPI `tutorial/query-params-str-validations.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/query-params-str-validations.md): "FastAPI added support for `Annotated` (and started recommending it) in version 0.95.0." · "**Using `Annotated` is recommended** instead of the default value in function parameters" | 고침 |
| 2-summary:302 | 사실 | `def` 핸들러는 스레드 풀 (확인 필요) | [FastAPI `async.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/async.md): "When you declare a *path operation function* with normal `def` instead of `async def`, it is run in an external threadpool that is then awaited, instead of being called directly (as it would block the server)." | 고침 |
| 2-summary:303 | 사실 | `datetime` 의 직렬화 (확인 필요) → 두 쪽의 실제 결과 | 실행: `json.dumps` 는 "TypeError: Object of type datetime is not JSON serializable" · FastAPI 는 `"2026-01-02T03:04:05"` · [FastAPI `tutorial/encoder.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/encoder.md): "a `datetime` object would have to be converted to a `str` containing the data in ISO format" | 고침 |
| 3-answer:31 · 48 · 51 | 질문정답 | 정답 2 · 3 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 · 422 의 문구 | 실행: `{"items":[{"id":1,"name":"Item 1"},{"id":10,"name":"Item 10"},{"id":11,"name":"Item 11"}],"total":3}` · `description` `None` · `tags` `[]` · `price=0` 은 422 "Input should be greater than 0", 핸들러 호출 0 번 | 고침 |
| 3-answer:418 | 질문정답 | 「import 만 되고 쓰이지 않는다(원본에 근거 없음 — 추론)」 → 정답 코드에서 세 이름이 import 줄 말고는 나오지 않는다 | 정답 코드를 읽어 확인 | 고침 |
| 2-summary 「어디서 틀리나 7」 | 구조 | 제목 「`class Config` 는 v2 방식이 맞나」가 물음 꼴로 남는다 — 본문이 답을 확정했으니 「`class Config` 는 v2 에서 물러난 꼴이다」로 바꾸는 안(제목은 바꾸지 않았다) | 위 경고 | 제안 |
| 3-answer 「실행 결과」 | 구조 | 실행 결과가 「문자열을 찍는 스크립트」의 것뿐이다 — 조각을 실제 앱으로 옮겨 부른 응답 몇 줄(422 · 201 · 204)을 「실행 결과」 아래에 싣는 안 | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 7 · 질문정답 4 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### python-libraries/04-fastapi-advanced

본 것: `2-summary.md` 313줄(고친 뒤 316) · `1-question.md` 166줄 · `3-answer.md` 511줄(셋 다 끝까지 읽음). 원본 조각을 실제 앱으로 옮기고(`decode_token` · `SessionLocal` 은 가짜로 채움) 미들웨어 · 의존성 · 백그라운드 작업이 도는 차례를 기록해 퀴즈 3 · 4 · 6 · 9 의 답과 맞춰 보았다 — 모두 맞았다. 「문법」 절의 예(`ping`)도 돌았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:225 ~ 227 · 3-answer:81 ~ 82 | 사실 | 「`"*"` 와 `allow_credentials=True` 는 충돌한다(원본 주석)」뿐이던 자리에 무엇이 실제로 일어나는지를 더함 — 문서의 규칙 · 브라우저의 동작 · 서버는 오류를 내지 않고 요청의 `Origin` 을 그대로 돌려준다 · 예제의 `allow_methods` · `allow_headers` 의 `"*"` 가 나가는 꼴. 정답 7 의 「(원본에 근거 없음 — 추론)」을 문서의 말로 | [FastAPI `tutorial/cors.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/cors.md): "None of `allow_origins`, `allow_methods` and `allow_headers` can be set to `['*']` if `allow_credentials` is set to `True`. All of them must be explicitly specified." · [MDN 의 CORS 안내(원문 저장소)](https://github.com/mdn/content/blob/main/files/en-us/web/http/guides/cors/index.md): "If a request includes a credential (most commonly a `Cookie` header) and the response includes an `Access-Control-Allow-Origin: *` header (that is, with the wildcard), the browser will block access to the response" · [Starlette `middleware/cors.py`](https://github.com/Kludex/starlette/blob/main/starlette/middleware/cors.py): "If credentials are allowed, then we must respond with the specific origin instead of '*'." · `if "*" in allow_methods: allow_methods = ALL_METHODS` · 실행(1.11.2): `allow_origins=["*"]` + `allow_credentials=True` 에 `Origin: http://evil.example` → `access-control-allow-origin: http://evil.example` · `access-control-allow-credentials: true`(사전 요청도 200) · 사전 요청의 `access-control-allow-methods` 는 메서드 여덟의 목록, `access-control-allow-headers` 는 요청이 물은 이름 그대로 | 고침 |
| 2-summary:254 · 3-answer:42 · 47 | 사실 | 미들웨어의 등록 역순 (확인 필요) → 문서의 말. 정답 3 의 「예상」 → 돌린 결과 | [FastAPI `tutorial/middleware.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/middleware.md): "The last middleware added is the *outermost*, and the first is the *innermost*. On the request path, the *outermost* middleware runs first." · 실행: 기록된 차례 `log in → time in → (의존성 · 경로 함수) → time out → log out` · `app.user_middleware` 는 나중에 더한 것이 앞에 온다(함수 미들웨어 둘 · `CORSMiddleware` 의 차례) | 고침 |
| 2-summary:255 · 312 | 낡음 | `yield` 의존성의 정리가 응답 앞인지 뒤인지 「버전에 따라 바뀐 적이 있다(확인 필요)」 → 바뀐 판 셋(0.106.0 · 0.118.0 · 0.121.0)과 지금의 기본 | [FastAPI `advanced/advanced-dependencies.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/advanced/advanced-dependencies.md): "Before FastAPI 0.106.0, … the exit code in dependencies with `yield` was executed *after* the response was sent" · "Before FastAPI 0.118.0, if you used a dependency with `yield`, it would run the exit code after the *path operation function* returned but right before sending the response." · "This behavior was reverted in 0.118.0, to make the exit code after `yield` be executed after the response is sent." · "In version 0.121.0, FastAPI added support for `Depends(scope=\"function\")`" · "With `scope=\"request\"`, the default, it runs after the response is sent." · 실행(0.168.4): `… → time out → log out → db.close` | 고침 |
| 2-summary:311 | 사실 | 의존성 결과의 재사용 · `use_cache=False` (확인 필요) | [FastAPI `tutorial/dependencies/sub-dependencies.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/dependencies/sub-dependencies.md): "it will save the returned value in a \"cache\" and pass it to all the \"dependants\" that need it in that specific request" · "you can set the parameter `use_cache=False` when using `Depends`" · 실행: 두 의존성을 함께 받는 경로에서 `get_current_user` 가 한 번만 불림 | 고침 |
| 2-summary:313 | 사실 | 동기 백그라운드 작업은 스레드 풀 (확인 필요) → 코드와 돌린 결과 · 작업이 차례대로 하나씩 돈다는 것 | [Starlette `background.py`](https://github.com/Kludex/starlette/blob/main/starlette/background.py): `if self.is_async: await self.func(...)` `else: await run_in_threadpool(self.func, …)` · `for task in self.tasks: await task()` · 실행: `send_email` 의 스레드 이름 `AnyIO worker thread` · 기록 `handler return → time out → log out → send_email start → send_email done → audit` | 고침 |
| 2-summary:314 | 낡음 | `HTTPBearer` 의 상태 코드가 「버전에 따라 다르다(확인 필요)」 → 0.122.0 에서 403 → 401 | [FastAPI `release-notes.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/release-notes.md) 0.122.0 (2025-11-24): "Use `401` status code in security classes when credentials are missing." · "If your code depended on these classes raising the old (less correct) `403` status code, …" · 실행(0.168.4): 401 · `{"detail":"Not authenticated"}` · `www-authenticate: Bearer` · 의존성 함수는 불리지 않음 | 고침 |
| 2-summary:315 | 사실 | 닫힌 연결에 `send_text` (확인 필요) → 예외의 종류와 문구 · 그 뒤 차례의 연결이 못 받는다는 것(반복문이 예외에서 끊긴다) | 실행(Starlette 1.11.2): 서버가 `close()` 한 뒤 `send_text` → `Cannot call "send" once a close message has been sent.` · [FastAPI `advanced/websockets.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/advanced/websockets.md): "When a WebSocket connection is closed, the `await websocket.receive_text()` will raise a `WebSocketDisconnect` exception" | 고침 |
| 2-summary:316 | 사실 | `app.dependency_overrides` (확인 필요) | [FastAPI `advanced/testing-dependencies.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/advanced/testing-dependencies.md): "your **FastAPI** application has an attribute `app.dependency_overrides`, it is a simple `dict`." | 고침 |
| 3-answer:53 ~ 54 | 질문정답 | 정답 4 의 「예상」 → 돌린 결과 | 실행: 역할이 `user` 인 토큰으로 `DELETE /users/7` → 403 · `{"detail":"Admin only"}` · 틀린 토큰은 401 `{"detail":"Invalid token"}` · 관리자는 200 `{"deleted":7}` | 고침 |
| 2-summary 「어디서 틀리나 3」 의 제목 · 1-question 7 | 구조 | 「충돌한다」는 말이 「오류가 난다」로 읽히기 쉽다 — 실제로는 조용히 모든 출처에 열린다. 제목을 「…를 함께 쓰면 모든 출처에 인증 정보가 열린다」로 바꾸는 안(제목 · 질문은 바꾸지 않았다 — 질문 7 의 답 「충돌한다 · 출처를 콕 집어 적는다」는 그대로 맞다) | 위 실행 | 제안 |
| 2-summary (2) 절 | 구조 | (2) 절의 그림이 「요청 처리가 끝나면 여기로 돌아옴」이라고만 적는다 — 「응답을 보낸 뒤」라는 지금의 기본과 `scope="function"` 을 한 줄 잇는 안 | 위 문서 | 제안 |
| 2-summary:315 | 사실 | 클라이언트가 끊은 연결에 `send_text` 를 했을 때 나는 예외의 종류 — 처음에는 서버가 닫은 경우만 돌려 보았고, 출처 대조 때 실제 서버로 확인해 글에 적었다 | 실행(Starlette 1.11.2 · Uvicorn 0.58.0 · websockets 17.4): 클라이언트가 닫은 뒤 → `WebSocketDisconnect` · 소켓을 갑자기 끊은 뒤 → 첫 번째는 오류 없음, 두 번째에 `WebSocketDisconnect` | 고침 |

문장 다듬기: 없음.\
갈래별 수 — 사실 7 · 질문정답 2 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### python-libraries/05-sqlalchemy-basics

본 것: `2-summary.md` 407줄 · `1-question.md` 167줄 · `3-answer.md` 450줄(셋 다 끝까지 읽음). 글은 「실행하지 않음」으로 적혀 있었다 — 정답 코드를 SQLAlchemy 2.1.10 으로 돌려 끝까지 도는 것(exit 0 · 경고는 끝날 때의 `ResourceWarning` 뿐)과 퀴즈 1 ~ 3 · 6 · 8 의 답을 확인했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:126 · 135 · 270 · 283 ~ 284 · 390 · 3-answer:44 | 사실 | 「`sessionmaker` 는 Session **클래스**(팩토리)를 돌려준다」 → 클래스가 아니라 부르면 세션을 만들어 주는 `sessionmaker` 객체(팩토리)다. `SessionLocal.add(...)` 는 「쓰면 안 된다」 → `AttributeError` | [SQLAlchemy `orm/session.py`](https://github.com/sqlalchemy/sqlalchemy/blob/main/lib/sqlalchemy/orm/session.py): `class sessionmaker(_SessionClassMethods, Generic[_S]):` "A configurable `Session` factory. The `sessionmaker` factory generates new `Session` objects when called" · 실행(2.1.10): `type(SessionLocal).__name__` 은 `sessionmaker` · `isinstance(SessionLocal, type)` 거짓 · "AttributeError: 'sessionmaker' object has no attribute 'add'" | 고침 |
| 2-summary:292 · 404 | 사실 | 원본 주석 「자동 close(rollback 은 별도)」가 「의심스럽다(확인 필요)」 → close 는 남은 트랜잭션을 되돌린다 · 주석을 읽는 법 | [SQLAlchemy `orm/session_basics.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/session_basics.rst) 「Closing」: "The `close()` method issues a `expunge_all()` which removes all ORM-mapped objects from the session, and releases any transactional/connection resources … When connections are returned to the connection pool, transactional state is rolled back as well." · 실행: `with` 안에서 `add` · `flush` 뒤 `commit` 없이 나오면 다음 세션의 `count()` 가 넷 → 셋 | 고침 |
| 2-summary:310 | 사실 | `default=datetime.now()` 는 한 시각으로 굳는다(원본에 근거 없음 — 추론) → 돌려 확인 | 실행: `default=datetime.now()` 인 컬럼의 값이 세 행 모두 같고 `created_at` 과 다름 | 고침 |
| 2-summary:347 | 사실 | `metadata.tables.keys()` 의 차례 (확인 필요) | 실행: `['users', 'products']` · [SQLAlchemy `core/metadata.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/core/metadata.rst): "the `sorted_tables` accessor which returns a list of each `Table` object in order of foreign key dependency" | 고침 |
| 2-summary:402 | 사실 | 인메모리 SQLite 의 풀이 「재사용하는 풀을 고른다고 알려져 있다(확인 필요)」 → `SingletonThreadPool` · 다른 스레드에서는 빈 DB · 문서가 권하는 길 | [SQLAlchemy `dialects/sqlite/pysqlite.py`](https://github.com/sqlalchemy/sqlalchemy/blob/main/lib/sqlalchemy/dialects/sqlite/pysqlite.py): "When a `:memory:` SQLite database is specified, the dialect by default will use `SingletonThreadPool`. This pool maintains a single connection per thread … other threads would access a different `:memory:` database." · "The recommended approach for multithreaded or async in-memory use is the shared-cache URI feature" · "An older approach for sharing a `:memory:` database among threads is to force all checkouts to return the same DBAPI connection using `StaticPool`. This approach does not support any form of concurrency" · 실행: `type(engine.pool).__name__` 은 `SingletonThreadPool` · 다른 스레드에서 `no such table: users` | 고침 |
| 2-summary:403 | 사실 | `expire_on_commit` · `DetachedInstanceError` (확인 필요) | 같은 `session.py`: `expire_on_commit: bool = True` · 실행: 세션을 닫은 뒤 속성을 읽으면 "DetachedInstanceError: Instance <User …> is not bound to a Session; attribute refresh operation cannot proceed" · commit 뒤 `user1.id` 를 읽을 때 SELECT 가 한 번 나감 | 고침 |
| 2-summary:405 ~ 406 | 사실 | 2.0 의 타입 힌트 꼴 모델 · 2.0 의 벌크 갱신 (확인 필요) → 돌려 확인. 타입 힌트 꼴의 예에 빠져 있던 속성 이름(`id:`)을 채움. 2.0 꼴 벌크 갱신도 객체 단위 이벤트를 부르지 않는다는 것 | 실행: `class T(B2): id: Mapped[int] = mapped_column(primary_key=True)` 가 만들어짐 · `session.execute(update(User).where(…).values(…))` 의 `rowcount` 1 · `before_update` 이벤트는 속성 할당 때만 불림(벌크 둘 다 0 번) · [SQLAlchemy `orm/queryguide/dml.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/queryguide/dml.rst): "In order to intercept ORM-enabled UPDATE and DELETE operations with event handlers, use the `SessionEvents.do_orm_execute()` event." | 고침 |
| 2-summary:407 | 사실 | 마이그레이션은 Alembic (확인 필요) | 같은 `core/metadata.rst`: "the ability to alter those constructs … is outside of the scope of SQLAlchemy itself." · "The SQLAlchemy project offers the Alembic migration tool for this purpose." | 고침 |
| 3-answer:10 · 13 · 22 · 34 | 질문정답 | 정답 1 ~ 3 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로(「id 가 1 · 2 · 3 이라고 가정」 → 「붙었다」) | 실행: `나이 내림차순 상위 2: [User(id=3, name='Charlie', …), User(id=1, name='Alice', …)]` · `age >= 30, name != Charlie: [User(id=1, …)]` · 벌크 update 가 바꾼 행 1 · `남은 사용자: [Alice, Bob]` · `add` 뒤 commit 앞의 `user1.id` 는 `None` | 고침 |
| 3-answer 4 의 제목 「…세션을 찍어 내는 클래스를 준다」 · 정답 코드의 주석 「SessionLocal은 클래스이며」 | 구조 | 제목과 정답 코드의 주석에 「클래스」가 남는다(제목 · 코드 블록은 바꾸지 않았다 — 본문에 「제목은 클래스라고 했지만 정확히는 부를 수 있는 `sessionmaker` 객체」라고 적었다) — 제목을 「…세션을 찍어 내는 팩토리를 준다」로 바꾸는 안 | 위 실행 | 제안 |
| 2-summary:5 · 3-answer 「실행 결과」 · 「실행 검증」 | 구조 | 세 자리의 「실행하지 않음」은 그대로 두었다(글의 실험 기록) — 이번에 돌린 출력(SQLAlchemy 2.1.10 · 24줄 · exit 0)을 「실행 결과」 블록으로 싣고 머리 줄을 고치는 안 | 실행 | 제안 |
| 2-summary (6) 절 · 「어디서 틀리나 8」 | 구조 | `session.query` 가 「1.x 꼴」이라고만 적는다 — 「없어지지 않는 레거시이고 2.1 에서도 경고 없이 돈다」를 한 줄 잇는 안(06 의 「더 들어가면」에는 적었다) | 06 의 표 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 8 · 질문정답 3 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 3 · 확인하지 못함 0.

### python-libraries/06-sqlalchemy-relationships

본 것: `2-summary.md` 338줄(고친 뒤 339) · `1-question.md` 177줄 · `3-answer.md` 344줄(셋 다 끝까지 읽음). 글은 「실행하지 않음」으로 적혀 있었다 — 정답 코드를 SQLAlchemy 2.1.10 으로 돌려 끝까지 도는 것(exit 0)을 보았고, 엔진의 `before_cursor_execute` 이벤트로 나가는 문장을 세어 퀴즈 1 · 2 의 쿼리 수를 확인했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:269 | 사실 | cascade 기본값이 「`merge` 도 포함한 묶음으로 알려져 있어(확인 필요)」 → `save-update, merge` | [SQLAlchemy `orm/cascades.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/cascades.rst): "The default value of `relationship.cascade` is `save-update, merge`." · 실행: `CascadeOptions('merge,save-update')` | 고침 |
| 2-summary:257 | 낡음 | `backref` 와 `back_populates` 를 나란히만 적던 자리에 2.0 문서의 권고를 더함 | [SQLAlchemy `orm/backref.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/backref.rst) 「Using the legacy 'backref' relationship parameter」: "The `relationship.backref` keyword should be considered legacy, and use of `relationship.back_populates` with explicit `relationship()` constructs should be preferred." | 고침 |
| 2-summary:196 | 낡음 | `subqueryload` 를 「복잡한 관계에」(원본)로만 적던 자리에 2.0 문서의 자리매김을 더함 | [SQLAlchemy `orm/queryguide/relationships.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/queryguide/relationships.rst): "The `subqueryload()` eager loader is mostly legacy at this point, superseded by the `selectinload()` strategy which is of much simpler design" | 고침 |
| 2-summary:279 | 사실 | id 가 1, 2, 3 … (확인 필요) → SQLite 문서의 말 · 넣는 차례는 SQLAlchemy 가 정한다는 것(이 예제에서 과목 「데이터분석」의 id 는 3) | [SQLite 「Autoincrement」](https://www.sqlite.org/autoinc.html): "it will be filled automatically with an unused integer, usually one more than the largest ROWID currently in use." · 실행(세 번 · 해시 씨앗을 바꿔): `김철수의 과목: [Course(id=1, title='Python 기초'), Course(id=3, title='데이터분석')]` | 고침 |
| 2-summary:280 | 사실 | 컬렉션의 순서 (확인 필요) | [SQLite 「SELECT」](https://www.sqlite.org/lang_select.html): "If a SELECT statement that returns more than one row does not have an ORDER BY clause, the order in which the rows are returned is undefined." | 고침 |
| 2-summary:281 | 사실 | 인메모리 SQLite 의 풀 (확인 필요) | 05 의 표와 같은 출처(`pysqlite.py` 의 `SingletonThreadPool`) · 같은 실행 | 고침 |
| 2-summary:333 | 낡음 | `session.query` 는 레거시 (확인 필요) → 문서의 말 · `select()` 꼴에서 컬렉션 `joinedload` 에 `.unique()` 가 필요하다는 것 | [SQLAlchemy `orm/queryguide/query.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/queryguide/query.rst) 「Legacy Query API」: "As of version 2.0, an all new way of working is now the standard approach … the majority of the `Query` API is **not being removed from SQLAlchemy**. The `Query` object behind the scenes now translates itself into a 2.0 style `select()` object when the `Query` object is executed" · 실행: `session.scalars(select(Department).options(joinedload(Department.employees))).all()` → "InvalidRequestError: The unique() method must be invoked on this Result, as it contains results that include joined eager loads against collections" · `session.query(…).options(joinedload(…)).all()` 은 부서 셋 | 고침 |
| 2-summary:334 | 낡음 | `declarative_base` 의 경로 (확인 필요) → 1.4 부터 `sqlalchemy.orm` · 2.0 에서 `DeclarativeBase` 가 넘겨받음 | [SQLAlchemy `changelog/migration_14.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/changelog/migration_14.rst): "the `sqlalchemy.ext.declarative` package is now integrated into the `sqlalchemy.orm` namespace" · [`orm/decl_api.py`](https://github.com/sqlalchemy/sqlalchemy/blob/main/lib/sqlalchemy/orm/decl_api.py): "versionchanged:: 2.0 Note that the `declarative_base()` function is superseded by the new `DeclarativeBase` class" · 실행: 2.1.10 에서 정답 코드가 경고 없이 돎 | 고침 |
| 2-summary:335 | 낡음 | `lazy="dynamic"` 은 레거시 · `write_only` (확인 필요) | [SQLAlchemy `orm/large_collections.rst`](https://github.com/sqlalchemy/sqlalchemy/blob/main/doc/build/orm/large_collections.rst): "The \"dynamic\" lazy loader strategy is the legacy form of what is now the \"write_only\" strategy" | 고침 |
| 2-summary:336 | 사실 | `cascade="all, delete-orphan"` (확인 필요) | 같은 `cascades.rst`: "The `all` symbol is a synonym for `save-update, merge, refresh-expire, expunge, delete`" · 실행: 이 값을 주고 부서를 지우면 직원 행 수가 0 | 고침 |
| 2-summary:337 | 사실 | `joinedload` + LIMIT 의 서브쿼리 (확인 필요) | 같은 `relationships.rst`: "if the query contains a modifier that impacts the rows returned externally to the joins, such as when using DISTINCT, LIMIT, OFFSET or equivalent, the completed statement is first wrapped inside a subquery, and the joins used specifically for joined eager loading are applied to the subquery." · 실행: `SELECT anon_1.departments_id … FROM (SELECT … LIMIT ? OFFSET ?) AS anon_1 LEFT OUTER JOIN employees …` | 고침 |
| 2-summary:338 ~ 339 | 사실 | `relationship(order_by=…)` · `echo=True` (확인 필요) | 실행: `order_by="Employee.name.desc()"` 로 `['Bob', 'Amy', 'Alice']` · `echo=True` 인 엔진이 `INFO sqlalchemy.engine.Engine select 1` 을 찍음 · [SQLAlchemy `engine/create.py`](https://github.com/sqlalchemy/sqlalchemy/blob/main/lib/sqlalchemy/engine/create.py): "`echo=False`: if True, the Engine will log all statements as well as a `repr()` of their parameter lists" | 고침 |
| 3-answer:10 · 21 · 31 · 43 · 45 | 질문정답 | 정답 1 ~ 4 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 | 실행: 부서 셋 · 기본 lazy 는 문장 4 · `selectinload` 는 문장 2(둘째 `… WHERE employees.department_id IN (?, ?, ?)`) · `c1.students` 는 김철수 · 이영희, `student_course` 4행 · Charlie 의 `department_id` 2(`add` 앞에는 세션에 없다가 부서를 `add_all` 하면 따라 들어감) | 고침 |
| 3-answer:86 | 질문정답 | 정답 9 의 「필터 메서드 이름 등 세부는 원본에 근거 없음 — 추론」 → 돌린 꼴 | 실행: `lazy="dynamic"` 관계를 읽으면 `AppenderQuery` · `.filter(Employee.name.like("A%")).all()` 이 `['Alice', 'Amy']` | 고침 |
| 1-question:76(실습의 준비물) | 구조 | 「`sqlalchemy.orm` 에서 `declarative_base` 를 가져올 수 있는 버전 (확인 필요)」 — 1.4 이상으로 확인됐다(위 `migration_14.rst`). 질문 글은 틀리지 않아 고치지 않았다 — 「1.4 이상」으로 적는 안 | 위 문서 | 제안 |
| 2-summary 「문법」 의 표 · (6) 절 | 구조 | 다섯 전략을 나란히 싣는 표에 「레거시」 표시가 없다(`subqueryload` · `lazy="dynamic"`) — 표에 「2.0 의 자리」 열을 더하는 안 | 위 문서 둘 | 제안 |
| 2-summary:5 · 3-answer 「실행 결과」 · 「실행 검증」 | 구조 | 「실행하지 않음」 세 자리는 그대로 두었다 — 이번에 돌린 출력(2.1.10 · 20줄 · exit 0)을 싣는 안 | 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 7 · 질문정답 2 · 낡음 5 · 이해 0 · 문장 0 · 구조 제안 3 · 확인하지 못함 0.

### python-libraries/12-click-cli

본 것: `2-summary.md` 400줄(고친 뒤 402) · `1-question.md` 196줄 · `3-answer.md` 412줄(셋 다 끝까지 읽음). 원본 예제가 문자열로 찍는 Click 조각 넷을 실제 명령으로 옮겨 Click 8.5.1 의 `CliRunner` 로 불러 퀴즈 2 · 3 · 4 · 7 · 8 의 답과 「문법」 절의 예를 확인했다 — 모두 맞았다. 정답 코드를 돌린 출력은 글의 「실행 결과」와 줄 끝 공백 다섯 곳(원본 예제의 docstring 줄 뒤 공백)만 달랐다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:308 ~ 310 | 사실 | `prompt` 와 `required` 를 함께 쓰면 「어떻게 다르게 동작하는지 원본은 밝히지 않는다(확인 필요)」 → 빠졌을 때 오류가 아니라 묻는다 | 실행(8.5.1): `@click.option('--pw', prompt=True, required=True)` 를 값 없이 부르면 `Pw:` 를 묻고 입력을 받음(「Missing option」 없음) · [Click `docs/prompts.md`](https://github.com/pallets/click/blob/main/docs/prompts.md) 「Optional Prompts」: "If `required=True`, then the option will still prompt if it is not given, but it will also prompt if only the flag is given." | 고침 |
| 2-summary:321 · 345 · 3-answer:64 · 69 | 낡음 | 이름 변환이 「버전에 따라 다를 수 있다(확인 필요)」 → 7.0 부터 밑줄 → 하이픈 · 8.2.0 부터 네 접미사도 뗌 · 틀린 이름을 쳤을 때의 문구 | [Click `CHANGES.md`](https://github.com/pallets/click/blob/main/CHANGES.md) 7.0: "Subcommands that are named by the function now automatically have the underscore replaced with a dash. If you register a function named `my_command` it becomes `my-command` in the command line interface." · 8.2.0: "When generating a command's name from a decorated function's name, the suffixes `_command`, `_cmd`, `_group`, and `_grp` are removed." · 실행: `--help` 의 목록에 `list-projects` · `sync`(함수 `sync_cmd`) · `Error: No such command 'list_projects'. Did you mean 'list-projects'?`(exit 2) | 고침 |
| 2-summary:346 · 397 | 사실 | `echo` 가 안전하다는 「Click 구현의 주장(확인 필요)」 · 색 코드를 뗀다고 「알려져 있다(확인 필요)」 → 문서의 말과 돌린 값 | [Click `docs/utils.md`](https://github.com/pallets/click/blob/main/docs/utils.md): "The main difference is that it works the same in many different terminal environments." · "It can output both text and binary data." · "`echo` uses click's intelligent internal output streams to stdout and stderr which support unicode output on the Windows console." · "It will automatically strip ANSI color codes if the stream is not connected to a terminal." · 실행: `secho('성공!', fg='green', file=io.StringIO())` 에 담긴 글자 `'성공!\n'` · `color=True` 를 주면 `'\x1b[32m성공!\x1b[0m\n'` | 고침 |
| 2-summary:348 | 사실 | `click.edit` 가 여는 편집기 「`$EDITOR`」 → `$VISUAL` 을 먼저 봄 | Click 8.5.1 `_termui_impl.py` 의 `Editor.get_editor`: `for key in "VISUAL", "EDITOR":` | 고침 |
| 2-summary:270 | 낡음 | 「`@click.command()` 은 괄호까지 붙여 쓴다」 → 8.1.0 부터 괄호 없이도 된다는 것을 더함 | 같은 `CHANGES.md` 8.1.0: "The `command` and `group` decorators can be applied with or without parentheses." · 실행: `@click.command` 로 꾸민 함수가 돎 | 고침 |
| 2-summary:278 | 질문정답 | 「원본 조각에는 마지막 호출 줄이 없다(원본에 근거 없음 — 추론)」 → 조각 여섯을 읽어 확인한 것으로 | 정답 코드의 조각에 `greet()` · `cli()` 를 부르는 줄이 없다 | 고침 |
| 2-summary:398 | 사실 | `confirmation_option` 이 `--yes` 를 「함께 만든다고 알려져 있다(확인 필요)」 → `--yes` 가 확인 그 자체다 · 거절했을 때의 출력과 종료 코드 | [Click `decorators.py`](https://github.com/pallets/click/blob/main/src/click/decorators.py) `confirmation_option`: "Add a `--yes` option which shows a prompt before continuing if not passed." · 실행: `delete --help` 에 `--yes   Confirm the action without prompting.` · `n` → `Aborted!` exit 1 · `--yes` → 묻지 않고 `Deleted: x` | 고침 |
| 2-summary:399 ~ 400 | 사실 | `CliRunner` · `multiple=True` 의 빈 튜플 (확인 필요) | [Click `docs/testing.md`](https://github.com/pallets/click/blob/main/docs/testing.md): `assert result.exit_code == 0` · `assert result.output == 'Hello Peter!\n'` · 실행: `--tags` 없이 `Tags: ()` | 고침 |
| 2-summary:401 | 사실 | `IntRange` 의 끝값 · 자르기 「문서를 볼 것(확인 필요)」 → 끝값 포함 · `min_open` · `max_open` · `clamp` | [Click `types.py`](https://github.com/pallets/click/blob/main/src/click/types.py) `IntRange`: "If `min_open` or `max_open` are enabled, the corresponding boundary is not included in the range. If `clamp` is enabled, a value outside the range is clamped to the boundary instead of failing. versionchanged:: 8.0 Added the `min_open` and `max_open` parameters." · 실행: `--port 1024` · `65535` 통과 · `--port 80` → "80 is not in the range 1024<=x<=65535." · `clamp=True` 면 1024 | 고침 |
| 2-summary:402 | 사실 | 검사에 걸리면 「0 이 아닌 종료 코드(확인 필요)」 → 2 · 찍히는 세 줄 | 실행: `Usage: greet [OPTIONS]` / `Try 'greet --help' for help.` / `Error: Missing option '--name' / '-n'.` · exit 2(`Choice` · `IntRange` · `Path(exists=True)` · 빠진 인자도 2) · Click 8.5.1 `exceptions.py` 의 `UsageError.exit_code = 2` | 고침 |
| 3-answer:27 · 40 · 45 ~ 46 · 90 | 질문정답 | 정답 2 · 3 · 4 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 · 정답 7 의 「오류 문구는 확인 필요」 → 문구 | 실행: `hello, Alice!` 세 줄 · `Password:` 를 물은 뒤 `Port: 3000` / `Tags: ('web', 'api')` / `상세 모드 활성화` · `create --debug myproject` → `Error: No such option '--debug'.`(exit 2) | 고침 |
| 2-summary (5) 절의 표 · 「용어 풀이」 의 `$EDITOR` | 구조 | 두 자리에 `$EDITOR` 만 남아 있다(보장 표는 고쳤다) — `$VISUAL` 을 함께 적는 안 | 위 코드 | 제안 |
| 3-answer 「실행 결과」 | 구조 | 「코드 동작은 원본 예제와 같다」는 주석판의 출력이 글의 「실행 결과」(원본 예제의 것)와 줄 끝 공백 다섯 곳에서 다르다 — 뜻에는 영향이 없다. 그대로 두었다 | 실행 | 제안 |
| 2-summary:308 ~ 310 | 사실 | Click 8.5.1 보다 앞선 판에서 `prompt` + `required` 가 같은 꼴로 도는지 — 처음에는 견주지 못했고(8.1.6 에서 시험 스크립트가 멈춤), 출처 대조 때 확인했다. 글은 바꿀 것이 없다 | 실행(7.1.2 · 8.0.4 · 8.1.8 · 8.2.0): 네 판 모두 오류 없이 `Pw:` 를 묻고 입력을 받음 | 문제 없음 |

문장 다듬기: 없음.\
갈래별 수 — 사실 7 · 질문정답 2 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 묶음 05 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험 387 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(22 · 16 · 26 · 24 · 23)와 `3-answer.md` 의 `### N.` 수(9 · 10 · 10 · 9 · 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 9 · 8 · 15 · 12 · 13 줄 — 모두 정리 글의 2할에 한참 못 미친다.
- 커밋: 주제마다 하나씩.

### 묶음 05 의 출처 대조

사실 · 낡음 · 질문정답으로 고친 것을 모두 출처를 새로 받거나 새로 쓴 스크립트로 다시 돌려 견주었다. 넓게 말한 둘과 옮겨 적은 SQL 하나를 바로잡고, 확인하지 못했던 둘을 확인했다.

- 03-fastapi-basics `2-summary.md` 298줄: 「204 일 때는 핸들러가 무엇을 돌려주든 본문 없이 나간다」는 너무 넓다 — `status_code=204` 인 경로에서 `JSONResponse({"x": 1}, status_code=204)` 를 돌려주면 본문 `{"x":1}` 이 그대로 나간다(FastAPI 0.168.4 로 확인) → 「`None` 이나 dict 같은 값을 돌려주면」으로 좁히고 응답 객체의 경우를 더함.
- 04-fastapi-advanced `2-summary.md` 315줄: 「이미 닫혀 있으면 `send_text` 가 예외를 내고」는 늘 그렇지는 않다 — 갑자기 끊긴 연결에서는 첫 `send_text` 가 오류 없이 지나갔다 → 「낼 수 있고」로 되돌리고, 클라이언트가 닫은 연결에서 나는 예외(`WebSocketDisconnect`)를 더함.
- 06-sqlalchemy-relationships `2-summary.md` 337줄: 옮겨 적은 SQL 의 `LIMIT ?` 는 실제로 `LIMIT ? OFFSET ?` 다 → 글자를 맞춤.
- 12-click-cli: `prompt` + `required` 가 앞선 판(7.1.2 · 8.0.4 · 8.1.8 · 8.2.0)에서도 같다는 것을 확인함(글은 그대로).

### 다음 묶음이 알아야 할 것

- 라이브러리 주제의 「버전에 따라 다르다(확인 필요)」는 거의 모두 변경 기록에서 판 번호가 나온다 — FastAPI 는 `docs/en/docs/release-notes.md`, Click 은 `CHANGES.md`(`.rst` 가 아니다), SQLAlchemy 는 `doc/build/changelog/` 와 함수 설명글의 `versionchanged`. 문서 원문은 사이트가 아니라 저장소의 `docs/` 를 받으면 글자 그대로 온다.
- 원본 주석이 「충돌한다」 · 「다르게 동작할 수 있다」고만 적은 자리는 돌려 보면 「오류가 난다」가 아니라 「조용히 다른 일이 일어난다」인 경우가 둘 있었다(`allow_origins=["*"]` + `allow_credentials=True` → 요청의 `Origin` 을 그대로 돌려줌 · `prompt` + `required` → 오류 대신 물음). 이런 줄은 문구만 고치지 말고 실제 응답을 적는다.
- 초안이 「클래스」 · 「함수」라고 부른 것의 실제 종류를 `type()` 으로 확인한다(`sessionmaker(...)` 의 결과는 클래스가 아니라 `sessionmaker` 객체였다 — 정답 코드의 주석에서 온 말이다).
- 문자열로 코드를 찍기만 하는 예제(03 · 04 · 12)는 조각을 실제 앱 · 명령으로 옮겨 `TestClient` · `CliRunner` 로 부르면 퀴즈의 「예상」이 모두 확인된다. 다만 WebSocket 두 연결을 `TestClient` 로 함께 열거나, 입력을 주지 않은 `prompt` 를 옛 Click(8.1.6)으로 부르면 끝나지 않는다 — 시간 제한을 걸고 돌린다.
- 다른 영역에 알릴 것: 이 묶음에서는 찾지 못했다(FastAPI · SQLAlchemy · Click 을 다루는 `cs/` 의 글은 대조하지 않았다).

## 묶음 06 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a` · 이 묶음을 시작한 자리 `d5abe5262`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-libraries/` 의 셋(Rich · HTTPX · Celery)과 `python-networking/` 의 둘(SMTP · FTP/SFTP)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 줄을 라이브러리 저장소의 문서 원문 · 코드 · 인터넷 표준 문서(RFC)와 실행으로 확인했다.\
실행 환경: 저장소 밖에 지금 판을 받아 돌렸다 — Rich 15.0.0 · httpx 0.29.0(h2 4.4.1) · Celery 5.7.0 · paramiko 5.1.0 · aiosmtpd 1.4.6 · pyftpdlib 2.2.0(Python 3.13.18 · 리눅스 x86-64). 바깥 서버에는 붙지 않았다 — HTTP · SMTP · FTP · SSH 는 로컬에 띄운 작은 서버로, Celery 는 Redis 대신 메모리 브로커 · 메모리 백엔드와 같은 프로세스 안의 워커로 돌렸다. TLS 를 쓰는 경로(`starttls` · `SMTP_SSL` · `FTP_TLS` · HTTP/2)와 SFTP 의 파일 연산은 돌리지 않고 문서와 코드로 대조했다. 다섯 주제 모두 `1-question.md` 는 고친 곳이 없다.

### python-libraries/13-rich-output

본 것: `2-summary.md` 355줄 · `1-question.md` 179줄 · `3-answer.md` 317줄(셋 다 끝까지 읽음). 정답 코드를 Rich 15.0.0 으로 돌렸다(exit 0 · 102줄 — 표 · 트리 · 상자가 그려지고 Progress · Logging 절은 코드 글자로 찍힘). 퀴즈 1 ~ 4 의 답은 따로 스크립트로 확인했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:349 | 사실 | `[/]` 가 최근 스타일을 닫는다고 「알려져 있다(확인 필요)」 → 문서의 말 · 돌린 결과 · 닫을 것이 없을 때의 `MarkupError` | [Rich `docs/source/markup.rst`](https://github.com/Textualize/rich/blob/master/docs/source/markup.rst): "If you omit the style name from the closing tag, Rich will close the last style." · 실행: `"[bold][red]a[/]b[/]c"` 의 색 코드가 `\x1b[1;31ma\x1b[0m\x1b[1mb\x1b[0mc` · `"no tags[/]"` → `MarkupError: closing tag '[/]' at position 7 has nothing to close` | 고침 |
| 2-summary:350 | 사실 | `escape` · `\[` (확인 필요) → 돌린 결과 | 같은 문서: "You can *escape* a tag by preceding it with a backslash." · "The function `escape` will handle escaping of text for you." · 실행: `[bold]y[/bold] [bold]z` 가 글자 그대로 | 고침 |
| 2-summary:351 | 사실 | 터미널이 아니면 색 코드를 뺀다고 「알려져 있다(확인 필요)」 → 문서의 말 · `force_terminal` | [Rich `docs/source/console.rst`](https://github.com/Textualize/rich/blob/master/docs/source/console.rst) 「Terminal detection」: "If Rich detects that it is not writing to a terminal it will strip control codes from the output. If you want to write control codes to a regular file then set `force_terminal=True` on the constructor." · 실행: `Console(file=io.StringIO())` 의 출력에 제어 코드 없음(`is_terminal` 거짓) | 고침 |
| 2-summary:352 · 3-answer:36 | 사실 | `total` 을 넘긴 `advance` (확인 필요) · 정답 3 의 「그때 어떻게 보이는지는 원본으로 알 수 없다」 → 돌린 값 | 실행: `total=10` 에 `advance=25` → `completed` 25 · `percentage` 100.0 · `finished` 참 · 퀴즈 3 의 `task2` 는 `completed` 약 60 · 퍼센트 100 · Rich 15.0.0 `progress.py` 의 `percentage`: `min(100.0, max(0.0, completed))` | 고침 |
| 2-summary:353 ~ 355 | 사실 | `Text.stylize` · `traceback.install()` · `track` (확인 필요) → 문서의 예 | [Rich `docs/source/text.rst`](https://github.com/Textualize/rich/blob/master/docs/source/text.rst): `text.stylize("bold magenta", 0, 6)`(실행: `Span(0, 6, 'bold magenta')`) · [`traceback.rst`](https://github.com/Textualize/rich/blob/master/docs/source/traceback.rst): "Rich can be installed as the default traceback handler so that all uncaught exceptions will be rendered with highlighting." · [`progress.rst`](https://github.com/Textualize/rich/blob/master/docs/source/progress.rst): "For basic usage call the `track` function" · `for i in track(range(20), description="Processing..."):` | 고침 |
| 2-summary:185 · 297 | 사실 | `Syntax` 가 Pygments 기반이라는 「원본 주석의 주장」 → README 의 말 | [Rich `README.md`](https://github.com/Textualize/rich/blob/master/README.md): "Rich uses the pygments library to implement syntax highlighting." · [`syntax.rst`](https://github.com/Textualize/rich/blob/master/docs/source/syntax.rst): "a `theme` attribute which should be the name of a Pygments theme" | 고침 |
| 2-summary:256 | 사실 | 머리 줄에 색이 입혀지지 않는다고 「보는 것이 맞다(추론)」 → 돌린 결과 | 실행: 정답 코드의 `=== Rich 기본 출력 ===` 줄은 내장 `print` 가 꾸밈 없이 찍음 | 고침 |
| 2-summary:288 | 사실 | Jupyter 에서 「잘 동작한다(원본 팁)」 → 문서가 적는 두 조건을 덧붙임 | [Rich `docs/source/introduction.rst`](https://github.com/Textualize/rich/blob/master/docs/source/introduction.rst): "If you intend to use Rich with Jupyter then there are some additional dependencies which you can install with … `pip install "rich[jupyter]"`" · `progress.rst`: "Progress works with Jupyter notebooks, with the caveat that auto-refresh is disabled. You will need to explicitly call `refresh()` … Or use the `track` function" | 고침 |
| 2-summary:263 | 사실 | 반환값을 안 받으면 `src/` 밑에 자식을 「달 길이 없다」 → `tree.children` 에서 다시 찾아야 한다 | 실행: `t.children[0] is r` 가 참 · `t.children[0].add("late")` 로 자식이 달림 | 고침 |
| 2-summary:127 | 이해 | 「받아 두지 않은 노드는 그 뒤로 손댈 수 없으니 변수가 필요 없다」(까닭과 결론이 이어지지 않음) → 「밑에 더 달 것이 없는 노드는 변수에 받아 둘 필요가 없다」 | 논리 — 잎을 받지 않는 까닭은 더 달 것이 없어서다(정답 6 과 같은 말) | 고침 |
| 3-answer:10 · 20 · 29 ~ 30 · 35 · 40 | 질문정답 | 정답 1 ~ 4 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로 · 정답 3 의 「약 200번째」 → 167번째 · 200번째 · 「약 4초(추론)」 → 잰 값 | 실행: 「에러:」 `\x1b[1;31m` · 나머지 `\x1b[1m` · `pyproject.toml` 이 뿌리 밑 · 반복 200번(`task2` 는 167번째에 끝남) · 4.16초 · Progress 절은 코드 글자 | 고침 |
| 2-summary:5 · 3-answer 「실행 결과」 · 「실행 검증」 | 구조 | 「실행하지 않음」 세 자리는 그대로 두었다 — 이번에 돌린 출력(15.0.0 · 102줄 · exit 0)을 싣는 안 | 실행 | 제안 |

문장 다듬기: 1줄 — 「Rich 도 똑같은 구조다 — 우리는 …」 → 「곧 우리는 …」(Rich 를 Rich 에 견준 꼴이었다).\
갈래별 수 — 사실 11 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### python-libraries/14-httpx

본 것: `2-summary.md` 358줄(고친 뒤 359) · `1-question.md` 195줄 · `3-answer.md` 521줄(셋 다 끝까지 읽음). 원본 예제는 httpx 를 부르지 않는다(문자열로 찍기만) — 조각의 동작은 httpx 0.29.0 에 가짜 전송 계층(`MockTransport`)과 로컬 HTTP 서버를 붙여 확인했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:182 · 270 · 290 · 3-answer:66 ~ 69 | 사실 | 기본 timeout 5초가 「원본 주석의 주장 · 버전에 따라 다를 수 있음(확인 필요)」 → 문서의 말 · 5초가 재는 것(요청 전체가 아니라 움직임 없는 시간) | [httpx `docs/advanced/timeouts.md`](https://github.com/encode/httpx/blob/master/docs/advanced/timeouts.md): "The default behavior is to raise a `TimeoutException` after 5 seconds of network inactivity." · "The **read** timeout specifies the maximum duration to wait for a chunk of data to be received" · 실행: `httpx.Client().timeout` 이 `Timeout(timeout=5.0)` · 0.4초마다 한 조각씩 1.7초 동안 보내는 서버에 `timeout=1.0` 으로 요청하면 성공 · 첫 응답이 늦으면 `ReadTimeout` | 고침 |
| 2-summary:179 · 3-answer:75 | 사실 | `pool` 타임아웃의 뜻 (추론) → 문서의 말 · `PoolTimeout` | 같은 문서: "The **pool** timeout specifies the maximum duration to wait for acquiring a connection from the connection pool. If HTTPX is unable to acquire a connection within this time frame, a `PoolTimeout` exception is raised." · 실행: `max_connections=1` · `pool=0.3` 에 1초짜리 요청 셋 → `[200, PoolTimeout, PoolTimeout]` | 고침 |
| 2-summary:289 | 사실 | 함수형 API 가 클라이언트를 새로 만든다 (확인 필요) → 코드와 문서 | [httpx `_api.py`](https://github.com/encode/httpx/blob/master/httpx/_api.py) 의 `request`: `with Client(…) as client: return client.request(…)` · [`docs/advanced/clients.md`](https://github.com/encode/httpx/blob/master/docs/advanced/clients.md): "HTTPX has to establish a new connection _for every single request_ (connections are not reused)." | 고침 |
| 2-summary:263 · 292 · 353 | 사실 | `http_version` 이 협상 결과라는 것 (추론 · 확인 필요) → 문서의 말 · 돌린 값 | [httpx `docs/http2.md`](https://github.com/encode/httpx/blob/master/docs/http2.md): "Enabling HTTP/2 support on the client does not *necessarily* mean that your requests and responses will be transported over HTTP/2, since both the client *and* the server need to support HTTP/2." · `print(response.http_version)  # "HTTP/1.0", "HTTP/1.1", or "HTTP/2".` · 실행: HTTP/1.1 로컬 서버에 `AsyncClient(http2=True)` → `'HTTP/1.1'` | 고침 |
| 2-summary:157 | 사실 | extras 가 `h2` 를 깐다는 「원본 주석」 → 패키지 정의 | [httpx `pyproject.toml`](https://github.com/encode/httpx/blob/master/pyproject.toml): `http2 = ["h2>=3,<5"]` | 고침 |
| 2-summary:352 | 사실 | HTTP/2 다중화 (확인 필요) → 문서의 말 | 같은 `http2.md`: "where HTTP/1.1 requires one TCP stream for each concurrent request, HTTP/2 allows a single TCP stream to handle multiple concurrent requests." | 고침 |
| 2-summary:354 | 사실 | `Timeout(10.0)` (확인 필요) → 돌린 값 · 일부만 주면 `ValueError` | 실행: `Timeout(10.0, connect=60.0)` → `Timeout(connect=60.0, read=10.0, write=10.0, pool=10.0)` · `Timeout(connect=5.0)` → `ValueError: httpx.Timeout must either include a default, or set all four parameters explicitly.` · 같은 `timeouts.md` 의 예 | 고침 |
| 2-summary:355 | 사실 | `Semaphore` 로 묶는 「경우가 많다(확인 필요)」 → 묶지 않으면 생기는 일 · 돌린 값 | 실행: 위 `PoolTimeout` 실험을 `asyncio.Semaphore(1)` 로 감싸면 `[200, 200, 200]` · 한도 안에 끝나는 짧은 요청(0.02초짜리 여덟)은 묶지 않아도 모두 200 | 고침 |
| 2-summary:356 ~ 358 | 사실 | `raise_for_status` · `aiter_text` · 동기 스트리밍 (확인 필요) → 돌린 값 · 문서 | 실행: 404 응답의 `is_success` 거짓 · `raise_for_status()` → `HTTPStatusError` · `aiter_text()` · `iter_lines()` 가 본문을 내놓음 · [httpx `docs/async.md`](https://github.com/encode/httpx/blob/master/docs/async.md): "`Response.aiter_bytes()` … `Response.aiter_text()` … `Response.aiter_lines()`" | 고침 |
| 2-summary:110 · 3-answer:34 ~ 41 | 질문정답 | 직렬 · `gather` 의 시간 (추론 · 「예상」) → 잰 값 | 실행(다섯 번씩): `serial()` 0.0314 ~ 0.0319초 · `together()` 0.0110 ~ 0.0111초 | 고침 |
| 2-summary:301 | 사실 | 동기 requests 가 「루프를 막는다(추론)」 → Python 문서의 말 | [CPython `Doc/library/asyncio-dev.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/asyncio-dev.rst) 「Running Blocking Code」: "Blocking code, whether CPU-bound or I/O-bound, should not be called directly from the event loop thread. For example, if a function performs a CPU-intensive calculation for 1 second, all concurrent asyncio Tasks and IO operations would be delayed by 1 second." | 고침 |
| 2-summary:246(새 줄) | 사실 | `async with` 를 못 쓰는 자리의 닫는 법을 한 줄 더함 | 같은 `async.md`: "Alternatively, use `await client.aclose()` if you want to close a client explicitly" · 실행: `aclose()` 뒤 `is_closed` 참 | 고침 |
| 3-answer:24 ~ 26 | 질문정답 | 정답 2 의 「예상」 → 돌려 확인한 것으로 · 닫힌 뒤의 요청 | 실행: 요청 주소 `https://api.example.com/users` · 블록 뒤 `client.is_closed` 참 · 닫힌 뒤 요청 → `RuntimeError: Cannot send a request, as the client has been closed.` | 고침 |
| 2-summary (6) 절 · 정답 코드의 「고급 설정」 | 구조 | 원본이 적은 `Limits(max_connections=100, max_keepalive_connections=20)` 은 httpx 의 기본값과 같다 — 「기본값을 다시 적은 예」임을 알리는 안 | [httpx `docs/advanced/resource-limits.md`](https://github.com/encode/httpx/blob/master/docs/advanced/resource-limits.md): "`max_keepalive_connections` … (Defaults 20)" · "`max_connections` … (Default 100)" | 제안 |
| 2-summary 「어디서 틀리나 9」 | 구조 | 타임아웃 예외의 네 갈래(`ConnectTimeout` · `ReadTimeout` · `WriteTimeout` · `PoolTimeout`)를 `Timeout` 의 네 칸과 나란히 적는 표를 더하는 안 | 같은 `timeouts.md` | 제안 |

문장 다듬기: 1줄(`3-answer.md`) — 「본문 전체를 메모리에 올려 메모리에서 깨진다」 → 「본문 전체를 메모리에 올리므로 메모리가 모자라 깨진다」.\
갈래별 수 — 사실 18 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 2 · 확인하지 못함 0.

### python-libraries/15-celery-basics

본 것: `2-summary.md` 453줄 · `1-question.md` 171줄 · `3-answer.md` 456줄(셋 다 끝까지 읽음). 원본 예제는 Celery 를 부르지 않는다 — 조각의 태스크를 Celery 5.7.0 에 메모리 브로커(`memory://`) · 메모리 백엔드(`cache+memory://`)를 붙이고 같은 프로세스 안의 워커(`celery.contrib.testing.worker.start_worker` · `solo` 풀)로 돌렸다. Redis · 프리포크 풀 · Beat · Flower 는 돌리지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:339 · 386 · 3-answer:94 | 사실 | `PENDING` 이 「기록 없음」과 구별되지 않는다는 것 (추론) → 문서의 말 · 돌린 값 | [Celery `docs/userguide/tasks.rst`](https://github.com/celery/celery/blob/main/docs/userguide/tasks.rst) 의 `PENDING`: "Task is waiting for execution or unknown. Any task id that's not known is implied to be in the pending state." · 실행: `app.AsyncResult('no-such-id').state` 가 `'PENDING'` | 고침 |
| 2-summary:388 | 사실 | `time_limit` 이 「풀 종류에 따라 다를 수 있다(확인 필요)」 → 받쳐 주는 풀 | [Celery `docs/userguide/workers.rst`](https://github.com/celery/celery/blob/main/docs/userguide/workers.rst) 「Time Limits」: ":pool support: *prefork/gevent (see note below)*" · "the maximum number of seconds a task may run before the process executing it is terminated and replaced by a new process" · "Time limits don't currently work on platforms that don't support the SIGUSR1 signal." · "The gevent pool does not implement soft time limits. Additionally, it will not enforce the hard time limit if the task is blocking." | 고침 |
| 2-summary:389 | 사실 | `--concurrency` 가 「다른 풀이면 뜻이 다를 수 있다(확인 필요)」 → 문서의 말 | 같은 문서 「Concurrency」: "The number of worker processes/threads can be changed using the `--concurrency` argument and defaults to the number of CPUs available on the machine." · `configuration.rst` 의 `worker_concurrency`: "The number of concurrent worker processes/threads/green threads executing tasks." | 고침 |
| 2-summary:390 | 사실 | Beat 중복 발행 「원본 주석」 → 문서의 말 | [Celery `docs/userguide/periodic-tasks.rst`](https://github.com/celery/celery/blob/main/docs/userguide/periodic-tasks.rst): "You have to ensure only a single scheduler is running for a schedule at a time, otherwise you'd end up with duplicate tasks." | 고침 |
| 2-summary:446 | 사실 | JSON 을 거치면 튜플이 리스트로 (확인 필요) → 돌린 값 | 실행(JSON 직렬화): 인자 `(1, 2)` 를 그대로 돌려주는 태스크의 결과 `[1, 2]` · `{'t': (1, 2), 1: 'k'}` → `{'t': [1, 2], '1': 'k'}` | 고침 |
| 2-summary:447 ~ 448 | 사실 | 멱등 · `acks_late` (확인 필요 · 「알려져 있다」) → 문서의 말 · 자식 프로세스만 죽은 경우 | 같은 `tasks.rst`: "Ideally task functions should be idempotent" · "the default behavior is to acknowledge the message in advance, just before it's executed" · "If your task is idempotent you can set the `acks_late` option to have the worker acknowledge the message *after* the task returns instead." · "the worker will acknowledge the message if the child process executing the task is terminated (either by the task calling `sys.exit`, or by signal) even when `acks_late` is enabled." · "If you really want a task to be redelivered in these scenarios you should consider enabling the `task_reject_on_worker_lost` setting." | 고침 |
| 2-summary:449 | 사실 | `max_retries` 를 다 쓰면 (알려져 있다 · 확인 필요) → 돌린 값 · 문서 | 실행: 늘 `ValueError` 를 내는 `max_retries=3` 태스크 — 실행 때의 `request.retries` 가 `[0, 1, 2, 3]`(네 번) · 상태 `FAILURE` · `get()` 이 `ValueError` · 같은 `tasks.rst`: "the current exception will be re-raised if the max number of retries has been exceeded, but this won't happen if: An `exc` argument wasn't given. In this case the `MaxRetriesExceededError` exception will be raised." | 고침 |
| 2-summary:450 | 사실 | `task_always_eager` (확인 필요) → 문서의 말 · 돌린 값 | [Celery `docs/userguide/configuration.rst`](https://github.com/celery/celery/blob/main/docs/userguide/configuration.rst): "Default: Disabled. If this is True, all tasks will be executed locally by blocking until the task returns. `apply_async()` and `Task.delay()` will return an `EagerResult` instance" · 실행: `delay([5])` 가 `EagerResult` | 고침 |
| 2-summary:451 | 사실 | `chain` · `group` · `chord` (확인 필요) → 가져오는 자리 | 실행: `from celery import chain, group, chord` · [Celery `docs/userguide/canvas.rst`](https://github.com/celery/celery/blob/main/docs/userguide/canvas.rst) | 고침 |
| 2-summary:452 | 사실 | `revoke()` 하면 「그때 상태가 `REVOKED` 가 된다(확인 필요)」 → 취소 요청을 받은 워커가 적는다(부른 직후에는 그대로일 수 있고, 실행 시각까지 기다리지는 않는다) · 만료도 `REVOKED` | 같은 `workers.rst`: "A worker that isn't running the task marks it `REVOKED`, unless it has finished or another worker has started it." · Celery 5.7.0 `celery/worker/control.py` 의 `_revoke` 가 `backend.mark_as_revoked(…)` 를 부름 · 실행: `countdown=6` 으로 보내고 1초 뒤 `revoke()` — 직후 `PENDING` · 보낸 지 2.0초에 `REVOKED`(`solo` · `threads` 풀 모두) · [Celery `docs/userguide/calling.rst`](https://github.com/celery/celery/blob/main/docs/userguide/calling.rst): "When a worker receives an expired task it will mark the task as `REVOKED` (`TaskRevokedError`)." | 고침 |
| 2-summary:453 | 사실 | Windows 에서 「다른 풀을 고른다는 말이 있다(확인 필요)」 → FAQ 의 말 | [Celery `docs/faq.rst`](https://github.com/celery/celery/blob/main/docs/faq.rst) 「Does Celery support Windows?」: "**Answer**: No. Since Celery 4.x, Windows is no longer supported due to lack of resources. But it may still work and we are happy to accept patches." | 고침 |
| 3-answer:10 · 16 · 26 · 40 | 질문정답 | 정답 1 ~ 3 의 「예상(실행하지 않음)」 → 돌려 확인한 것으로(정답 2 는 `countdown` 을 2초로 줄여 돌렸다고 적음) | 실행: 워커 없이 `delay` → `AsyncResult` · `PENDING` · `ready()` 거짓 · `task_track_started=True` 면 `PENDING` → `STARTED` → `SUCCESS`, 끄면 `PENDING` → `SUCCESS` · `countdown=2` 직후 `ready()` 거짓, 2.5초 뒤 `{'status': 'sent', 'to': …}` · `process_data.delay([1, 2, 3]).get()` → `{'processed': [2, 4, 6], 'count': 3}` | 고침 |
| 2-summary (3) 절 · 「어디서 틀리나」 | 구조 | 원본은 `queue='high-priority'` 로 보내지만 실행 명령의 워커(`celery -A celery_app worker`)는 그 큐를 받겠다고 하지 않는다 — 「보낸 큐를 받는 워커가 있어야 한다(`-Q high-priority`)」를 「어디서 틀리나」에 더하는 안 | [Celery `docs/userguide/routing.rst`](https://github.com/celery/celery/blob/main/docs/userguide/routing.rst): `celery -A proj worker -Q feeds` · `-Q feeds,celery` — 돌려서는 확인하지 않았다(메모리 브로커 · 한 워커) | 제안 |
| 2-summary (4) 절의 상태 표 | 구조 | `REVOKED` 의 원본 설명 「취소됨」에 「만료된 태스크도 이 상태가 된다」를 덧붙이는 안(표는 「원본의 설명」 칸이라 그대로 두었다) | 위 `calling.rst` | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 13 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### python-networking/05-smtp-email

본 것: `2-summary.md` 398줄(고친 뒤 400) · `1-question.md` 217줄 · `3-answer.md` 431줄(셋 다 끝까지 읽음). 정답 코드를 Python 3.12.3 · 3.13.18 로 돌려 글의 「실행 결과」와 글자까지 같음을 확인했다. 보내는 쪽은 로컬에 띄운 SMTP 서버(aiosmtpd 1.4.6)로 받아 배달 대상(`RCPT TO`)과 받은 글을 견주었다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:186 · 283 ~ 286 · 334 · 3-answer:57 ~ 60 | 사실 | 「`msg['Bcc']` 를 넣으면 숨은 참조 명단이 드러난다」(무조건) → `sendmail` 에 글을 그대로 넘기면 드러나고, `send_message` 는 `Bcc` 헤더를 지우고 보낸다 | [CPython `Doc/library/smtplib.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/smtplib.rst) `send_message`: "Regardless of the values of *from_addr* and *to_addrs*, `send_message` does not transmit any Bcc or Resent-Bcc headers that may appear in *msg*." · 실행: `Bcc` 헤더가 든 메시지를 `send_message(msg)` → 받은 글에 `Bcc:` 없음 · `sendmail(…, msg.as_string())` → 받은 글에 `Bcc:` 있음 | 고침 |
| 2-summary:215 · 289 · 331 · 391 ~ 392 · 3-answer:87 | 사실 | `send_message` 가 「헤더의 To/Cc 를 자동으로 쓴다」(원본 주석) · 「Bcc 헤더까지 읽는다고 알려져 있다(확인 필요)」 → 문서의 말 · `Bcc` 헤더도 없고 `to_addrs` 도 안 넘기면 BCC 에 배달되지 않는다 | 같은 문서: "*to_addrs* combines the values (if any) of the To, Cc, and Bcc fields from *msg*." · 실행: `Bcc` 헤더가 든 메시지 → 배달 대상에 `secret@ex.com` 있음 · 헤더 없는 메시지를 `send_message(msg)` → `['a@ex.com', 'b@ex.com', 'cc@ex.com']` 뿐 · `send_message(msg, to_addrs=all_recipients)` → 넷 모두 | 고침 |
| 2-summary:330 · 3-answer:64 | 사실 | `alternative` 는 마지막 파트가 우선 「MIME 규격의 권고(확인 필요)」 → 규격의 문장 | [RFC 2046](https://www.rfc-editor.org/rfc/rfc2046.txt) 5.1.4: "the alternatives appear in an order of increasing faithfulness to the original content. In general, the best choice is the LAST part of a type supported by the recipient system's local environment." | 고침 |
| 2-summary:274 | 사실 | 텍스트/HTML 을 `mixed` 에 넣으면 (추론) → 규격의 뜻 | 같은 RFC 5.1.3: "The "mixed" subtype of "multipart" is intended for use when the body parts are independent and need to be bundled in a particular order." | 고침 |
| 2-summary:321 · 3-answer:73 | 사실 | 8비트 전송 확장이 「있다고 알려져 있어 … 지나칠 수 있다(확인 필요)」 → `8BITMIME` | [RFC 6152](https://www.rfc-editor.org/rfc/rfc6152.txt) 「SMTP Service Extension for 8-bit MIME Transport」: "the EHLO keyword value associated with the extension is 8BITMIME" · "a MIME message … containing arbitrary octet-aligned material" · "this extension does NOT provide a means for transferring unencoded binary via SMTP" · 실행: 로컬 SMTP 서버의 `EHLO` 응답에 `8bitmime` | 고침 |
| 2-summary:306 | 사실 | base64 없이 둔 바이트가 「깨질 수 있다」에 돌린 결과를 덧붙임 | 실행: `MIMEBase` 에 `set_payload(bytes(range(256)))` 만 한 파트 — `Content-Transfer-Encoding` 헤더 없음 · `as_string()` 의 끝이 대체 문자(`�`) | 고침 |
| 2-summary:329 | 사실 | `MIMEMultipart()` 의 기본 하위 형식 (확인 필요) → 문서 · 돌린 값 | [CPython `Doc/library/email.mime.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/email.mime.rst): "*_subtype* … defaults to `mixed`" · 실행: `MIMEMultipart().get_content_type()` → `'multipart/mixed'` | 고침 |
| 2-summary:332 | 사실 | 587 · 465 가 「관례 · 설정」 → 표준 문서의 권고를 덧붙임 | [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.txt) 3.3: "clients and servers SHOULD implement both STARTTLS on port 587 and Implicit TLS on port 465 for this transition period." | 고침 |
| 2-summary:333 | 낡음 | Gmail 앱 비밀번호 「바뀔 수 있다(확인 필요)」 → 2026-12 의 도움말이 적는 조건 | [Google 계정 도움말 「Sign in with app passwords」](https://support.google.com/accounts/answer/185833?hl=en)(2026-12-24 에 받음): "An app password is a 16-digit passcode that gives a less secure app or device permission to access your Google Account. App passwords can only be used with accounts that have 2-Step Verification turned on." · "App passwords aren't recommended and are unnecessary in most cases." | 고침 |
| 2-summary:393 | 사실 | `starttls()` 가 `ehlo` 를 먼저 부른다고 「알려져 있어 … 경우가 많다(확인 필요)」 → 문서의 말 | 같은 `smtplib.rst` `starttls`: "If there has been no previous EHLO or HELO command this session, this method tries ESMTP EHLO first."(`login` · `sendmail` 에도 같은 문장) | 고침 |
| 2-summary:394 ~ 395 | 사실 | base64 본문 · 인코딩된 제목이 「보이지 않을 수 있다 · 찍힐 수 있다(확인 필요)」 → 글의 「실행 결과」가 이미 보여 주는 것으로 | `3-answer.md` 「실행 결과」 1절: `Content-Transfer-Encoding: base64` · `Subject: =?utf-8?b?7YWM7Iqk7Yq4IOydtOuplOydvA==?=` — 이번에 다시 돌려 같은 출력 | 고침 |
| 2-summary:396 ~ 397 | 사실 | `EmailMessage` API 「최신 Python 에는(확인 필요)」 · `mimetypes.guess_type` (확인 필요) → 들어온 판 · 돌린 값 | [CPython `Doc/library/email.message.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/email.message.rst): "versionadded:: 3.6" · `email.mime.rst`: "This module is part of the legacy (`Compat32`) email API." · 실행: `set_content` → `add_alternative` → `add_attachment` 의 `walk()` 가 `mixed` · `alternative` · `plain` · `html` · `octet-stream` · `mimetypes.guess_type('report.pdf')` → `('application/pdf', None)` | 고침 |
| 2-summary:158 · 3-answer:103 | 질문정답 | 겹쳐 담은 구조 (추론) → 돌려 확인한 것으로 | 실행: `mixed` 에 `alternative`(텍스트 → HTML)와 첨부를 붙여 `walk()` → 다섯 형식이 그림의 차례대로 | 고침 |
| 3-answer:10 · 27 · 41 | 질문정답 | 정답 1 ~ 3 의 「예상(질문용 발췌는 실행하지 않음)」 → 돌려 확인한 것으로 | 실행: 발췌 셋의 출력이 정답의 글자와 같음(없는 경로를 넘긴 경우도 `['multipart/mixed', 'text/plain']`) | 고침 |
| 2-summary (6) 절 · 「어디서 틀리나」 | 구조 | `starttls()` 와 `SMTP_SSL` 은 `context` 를 주지 않으면 서버 인증서와 호스트 이름을 확인하지 않는 컨텍스트를 쓴다 — 「암호화된다」 옆에 「`context=ssl.create_default_context()` 를 넘겨야 상대가 진짜 서버인지도 확인한다」를 더하는 안 | CPython 3.13 · 3.14 `Lib/smtplib.py`: `if context is None: context = ssl._create_stdlib_context()` · 실행: 그 컨텍스트의 `verify_mode` 0(`CERT_NONE`) · `check_hostname` 거짓 | 제안 |
| 1-question:54(질문 4) | 구조 | 「`msg['Bcc']` 헤더에 넣으면 왜 안 되나」의 전제는 `send_message` 로 보낼 때는 맞지 않는다 — 질문은 그대로 두고 정답과 정리 글에 두 경우를 적었다. 질문을 「헤더가 그대로 전송되면 왜 문제인가」로 좁히는 안 | 위 `smtplib.rst` | 제안 |
| 2-summary:68 · 257 · 387 | 구조 | 「RFC 822 형식」은 원본 주석의 말이다 — 지금의 규격 이름(RFC 5322)을 용어 풀이에 덧붙이는 안 | 같은 `smtplib.rst` 가 메시지 헤더의 규격으로 RFC 5322 를 든다 | 제안 |
| 2-summary:400 | 사실 | 네이버 SMTP 를 쓰려면 메일 설정에서 SMTP 사용을 켜야 하는지 — 네이버의 도움말을 열지 않았다. `(확인 필요)` 를 그대로 두었다 | — | 확인하지 못함 |

문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 2 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 3 · 확인하지 못함 1.

### python-networking/06-ftp-sftp

본 것: `2-summary.md` 417줄(고친 뒤 419) · `1-question.md` 223줄 · `3-answer.md` 432줄(셋 다 끝까지 읽음). 정답 코드를 Python 3.12.3 과 `paramiko` 를 깔지 않은 3.14.11 로 돌려 글의 「실행 결과」와 글자까지 같음을 확인했다. 정답 코드의 `FTPClient` 는 로컬에 띄운 FTP 서버(pyftpdlib 2.2.0)에 붙여 돌렸고, SSH 접속 · 인증은 paramiko 5.1.0 으로 만든 로컬 SSH 서버에 붙여 확인했다(SFTP 의 `put` · `get` 과 FTPS 는 돌리지 않았다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:199 | 사실 | 「인증은 비밀번호와 키 파일 둘 다 된다」에 원본 주석의 `key_filename='~/.ssh/id_rsa'` 가 그대로는 돌지 않는다는 것을 더함 | 실행: 로컬 SSH 서버에 `connect(…, key_filename='~/.ssh/id_rsa')` → `FileNotFoundError: [Errno 2] No such file or directory: '~/.ssh/id_rsa'` · `os.path.expanduser` 로 펼쳐 넘기면 인증 성공 · [paramiko `client.py`](https://github.com/paramiko/paramiko/blob/main/paramiko/client.py): `expanduser` 는 `known_hosts` 와 기본 키 경로에만 쓰이고 `key_filename` 은 그대로 연다 | 고침 |
| 2-summary:224 · 333 · 3-answer:95 | 사실 | `prot_p()` 를 빼면 데이터 채널이 보호되지 않은 채 「남을 수 있다」 → 남는다 | [CPython `Doc/library/ftplib.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/ftplib.rst) `FTP_TLS`: "Connect to port 21 implicitly securing the FTP control connection before authenticating." · "The user must explicitly secure the data connection by calling the `prot_p` method." | 고침 |
| 2-summary:287 | 사실 | `storlines` 에 `'rb'` 파일을 넘기는 까닭 「으로 보인다(확인 필요)」 → 문서의 말 · 텍스트 모드의 오류 | 같은 문서 `storlines`: "Lines are read until EOF from the file object *fp* (opened in binary mode) using its `readline()` method" · 실행: `'r'` 로 연 파일 → `TypeError: a bytes-like object is required, not 'str'` | 고침 |
| 2-summary:302 ~ 303 | 사실 | 이진 파일을 `storlines` 로 보내면 생기는 일을 돌린 결과로 덧붙임 | 실행: `\r` · `\n` 이 섞인 1128바이트를 `storlines` 로 올리면 서버의 파일이 원본과 다름(`storbinary` 로 올린 것은 같음) · 줄바꿈 없는 9000바이트 → `ftplib.Error: got more than 8192 bytes` | 고침 |
| 2-summary:307 · 312 · 3-answer:46 · 52 | 사실 | 「부를 수 없다」 · 「바이트다」에 실제 오류를 적음 | 실행: `retrbinary('RETR …', f)` → `TypeError: '_io.BufferedWriter' object is not callable` · 텍스트 모드 파일을 `storbinary` 에 → `TypeError: a bytes-like object is required, not 'str'` · `bytes` 를 그대로 → `AttributeError: 'bytes' object has no attribute 'read'` | 고침 |
| 2-summary:324 ~ 325 · 3-answer:73 ~ 74 | 질문정답 | 로그인이 실패하면 `__exit__` 가 불리지 않는다 (추론) → 돌려 확인한 것으로 | 실행: 틀린 비밀번호 → `error_perm: 530 Authentication failed.` · `__exit__` 를 센 하위 클래스의 호출 수 0 | 고침 |
| 2-summary:246 · 342 · 3-answer:38 | 사실 | 한글이 두 칸으로 그려진다는 것 (추론) → 유니코드의 너비 속성 · 센 값 | 실행: `unicodedata.east_asian_width('암')` → `'W'`(넓음) · `len(줄)` 44 · 넓은 글자를 2로 세면 56 | 고침 |
| 2-summary:410 | 사실 | `AutoAddPolicy` (알려져 있다 · 확인 필요) → paramiko 의 설명 · 기본 정책 | [paramiko `client.py`](https://github.com/paramiko/paramiko/blob/main/paramiko/client.py) `AutoAddPolicy`: "Policy for automatically adding the hostname and new host key to the local `HostKeys` object, and saving it." · `set_missing_host_key_policy`: "`RejectPolicy` (the default)" · 실행: 정책을 안 바꾸고 모르는 서버에 `connect` → `SSHException: Server '[127.0.0.1]:…' not found in known_hosts` | 고침 |
| 2-summary:411 ~ 412 | 사실 | 패시브가 기본 · 패시브의 뜻 (확인 필요) → 문서 · 규격 | 같은 `ftplib.rst` `set_pasv`: "Passive mode is on by default." · 실행: `ftp.passiveserver` 참 · [RFC 959](https://www.rfc-editor.org/rfc/rfc959.txt) `PASV`: "This command requests the server-DTP to "listen" on a data port (which is not its default data port) and to wait for a connection rather than initiate one upon receipt of a transfer command." | 고침 |
| 2-summary:413 ~ 414 | 사실 | `blocksize` · `callback` · `quit` 과 `close` (확인 필요) → 문서 · 돌린 값 | 같은 문서: `FTP.storbinary(cmd, fp, blocksize=8192, callback=None, rest=None)` · `quit`: "This is the "polite" way to close a connection, but it may raise an exception if the server responds with an error to the QUIT command." · `close`: "Close the connection unilaterally." · 실행: 20000바이트의 조각 `[8192, 8192, 3616]` · 서버가 먼저 끊은 뒤 `quit()` → `EOFError` | 고침 |
| 2-summary:415 | 사실 | `FTP_TLS` 가 명시적 방식 「이라고 알려져 있다(확인 필요)」 → 문서 · 규격 | 같은 문서: "An FTP subclass which adds TLS support to FTP as described in RFC 4217." · [RFC 4217](https://www.rfc-editor.org/rfc/rfc4217.txt): "'234' is the server response to an 'AUTH TLS' command" · CPython 3.13 `Lib/ftplib.py` 의 `auth()`: `self.voidcmd('AUTH TLS')` | 고침 |
| 2-summary:416 ~ 417 | 사실 | `put` · `get` 의 콜백 · `pyftpdlib` (확인 필요) → 함수 설명글 · 이번 확인에 쓴 것 | [paramiko `sftp_client.py`](https://github.com/paramiko/paramiko/blob/main/paramiko/sftp_client.py) `put`: "optional callback function (form: `func(int, int)`) that accepts the bytes transferred so far and the total bytes to be transferred" | 고침 |
| 3-answer:10 · 22 · 58 | 질문정답 | 정답 1 · 2 · 5 의 「예상」 → 돌려 확인한 것으로 | 실행: `paramiko` 없는 3.14 에서 exit 0 · 셋째 줄 `len()` 44 · `list_files('/logs')` 뒤 `pwd()` 가 `/logs` 이고 `upload('a.txt', 'a.txt')` 의 파일이 서버의 `/logs/a.txt` 에 생김(`/a.txt` 는 없음) | 고침 |
| 2-summary (6) 절의 그림 182줄 · 정답 코드의 주석 | 구조 | `key_filename='~/.ssh/id_rsa'` 가 그림과 정답 코드에 그대로 남아 있다(코드 블록은 고치지 않았다) — `os.path.expanduser(…)` 로 적는 안 | 위 실행 | 제안 |
| 2-summary (6) 절 | 구조 | 본문의 흐름이 `AutoAddPolicy()` 를 경고 없이 쓴다(경고는 「더 들어가면」에만 있다) — 그림 해설에 한 줄 옮기는 안 | 위 paramiko 설명 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 묶음 06 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험 387 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(25 · 23 · 19 · 23 · 26)와 `3-answer.md` 의 `### N.` 수(9 · 9 · 9 · 10 · 10)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 14 · 18 · 13 · 24 · 19 줄 — 모두 정리 글의 2할에 한참 못 미친다.
- 커밋: 주제마다 하나씩.

### 묶음 06 의 출처 대조

고친 것을 출처 원문 · 실행으로 다시 견주어 다음 다섯 자리를 바로잡았다(위 표도 고친 뒤의 내용이다).

- `15-celery-basics` 2-summary:452 — 「워커가 그 태스크를 받아 건너뛸 때 `REVOKED` 가 적힌다」는 틀렸다. 취소 요청을 받은 워커가 실행 시각을 기다리지 않고 적는다.
- `15-celery-basics` 2-summary:389 — 「다른 풀이면 스레드 수」는 gevent · eventlet 풀(그린 스레드)에 맞지 않아 나누어 적었다.
- `15-celery-basics` 2-summary:448 — 자식 프로세스가 죽으면 다시 돌리지 않는 것은 기본 설정일 때다. `task_reject_on_worker_lost` 를 덧붙였다.
- `14-httpx` 2-summary:356 — 묶지 않으면 늘 `PoolTimeout` 이 나는 것처럼 읽혔다. 기다림이 풀 대기 한도를 넘을 때로 좁혔다.
- `05-smtp-email` 2-summary:323 — `8BITMIME` 이 있어도 줄 길이 제한이 남아 바이너리를 인코딩 없이 실을 수는 없다는 것을 더했다.

### 다음 묶음이 알아야 할 것

- 원본 주석이 「자동으로 ~ 한다」 · 「~ 하면 안 된다」고 적은 자리는 문서와 견주면 절반만 맞는 경우가 있다 — `send_message` 는 To/Cc 만이 아니라 Bcc 헤더도 읽고, 그 헤더를 지우고 보낸다. 그래서 「Bcc 헤더를 넣으면 드러난다」는 `sendmail` 에만 맞고, 「목록에만 넣는다」는 `to_addrs` 를 넘기지 않으면 배달이 빠진다. 받는 쪽 서버를 로컬에 띄워 배달 대상과 받은 글을 직접 보면 갈린다.
- 문자열 안의 코드 조각도 그대로 돌려 본다 — `key_filename='~/.ssh/id_rsa'` 는 paramiko 가 `~` 를 펼치지 않아 `FileNotFoundError` 였다. 다음 주제 `python-networking/07-ssh-remote` 도 paramiko 를 쓰므로 같은 꼴(`~` 경로 · `AutoAddPolicy`)이 있는지 먼저 본다.
- 바깥 서비스가 있어야 도는 주제는 로컬 대역으로 돌릴 수 있다 — Celery 는 `memory://` 브로커 + `cache+memory://` 백엔드 + `celery.contrib.testing.worker.start_worker(app, perform_ping_check=False, pool='solo')`, SMTP 는 `aiosmtpd`, FTP 는 `pyftpdlib`, SSH 는 paramiko 의 `ServerInterface`. 돌리지 못한 경로(TLS · 프리포크 · Redis)는 기록에 그렇게 적는다.
- 오류를 일부러 낸 뒤의 FTP 연결은 명령 채널의 응답이 밀려 다음 호출이 엉뚱한 오류(`error_reply: 200 …`)를 낸다 — 오류 실험은 연결을 새로 열어 하나씩 한다.
- 시스템 Python 3.12 에는 `paramiko` 가 깔려 있다 — 「없는 환경」을 확인할 때는 따로 받은 3.14 를 쓴다.
- 다른 영역에 알릴 것: `smtplib` 의 `starttls()` · `SMTP_SSL` 이 `context` 없이 쓰이면 인증서를 확인하지 않는다는 것은 `cs/security` · `cs/network` 의 TLS 글과 닿는다(그 글들은 대조하지 않았다).

## 묶음 07 (2026-12-24)

기준 `origin/main` = `8f8ba0c5a` · 이 묶음을 시작한 자리 `7e2668cb6`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-networking/` 의 넷(SSH 원격 실행 · DNS 조회 · 프로세스 관리 · 시스템 정보)과 `python-oop/` 의 하나(Pydantic 기초)다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 줄을 Python 문서 원문 · 라이브러리 저장소의 문서와 코드 · 리눅스 매뉴얼과 실행으로 확인했다.\
실행 환경: 표준 라이브러리만 쓰는 것은 시스템의 Python 3.12.3(리눅스 x86-64)으로, 바깥 라이브러리는 저장소 밖에 지금 판을 받아 돌렸다 — paramiko 5.1.0 · sshtunnel 0.5.1 · dnspython 2.9.2 · psutil 7.2.2 · pydantic 2.14.4(Python 3.13.18). SSH 는 paramiko 로 만든 로컬 서버(명령 실행 요청을 받아 `subprocess` 로 돌리는 것)에 붙였다 — 바깥 SSH 서버에는 붙지 않았다. DNS 조회만 바깥 네트워크로 나갔다(공개 이름 둘과 문서용 주소 대역). Windows · macOS 에서의 동작은 돌리지 못해 문서로만 대조했고, 문서로도 못 가린 것은 표시를 그대로 두었다. 다섯 주제 모두 `1-question.md` 는 고친 곳이 없다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-networking/07-ssh-remote

본 것: `2-summary.md` 363줄(고친 뒤 366) · `1-question.md` 196줄 · `3-answer.md` 342줄(셋 다 끝까지 읽음). 정답 코드가 글의 코드 블록과 글자까지 같음을 확인하고, `paramiko` 가 없는 Python 3.14.11 과 3.12.3 으로 돌렸다(둘 다 exit 0 · 104줄 — 1 ~ 4 구획은 설명 문자열만 찍고 5구획의 `subprocess` 만 실제로 돈다). `SSHManager` 는 로컬 SSH 서버에 붙여 따로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:255 ~ 256 | 사실 | 「채널 3개」가 「의심스럽다 (확인 필요)」 → 세 객체가 한 채널의 세 흐름임을 돌린 결과로 | 실행: `exec_command` 가 돌려준 셋의 `stdin.channel is stdout.channel is stderr.channel` 이 참(타입은 `ChannelStdinFile` · `ChannelFile` · `ChannelStderrFile`) | 고침 |
| 2-summary:262 ~ 264 | 사실 | 라이브러리가 `~` 를 풀어 주는지 「확실하지 않으니 (확인 필요)」 → paramiko 는 풀지 않고 sshtunnel 은 푼다 | 실행: `RSAKey.from_private_key_file('~/.ssh/id_rsa')` → `FileNotFoundError: [Errno 2] No such file or directory: '~/.ssh/id_rsa'`(`key_filename` 은 묶음 06 에서 같은 결과) · [sshtunnel `sshtunnel.py`](https://github.com/pahaz/sshtunnel/blob/master/sshtunnel.py): `ssh_pkey_expanded = os.path.expanduser(str(ssh_pkey))` · 없는 `~/…` 키 경로로 `SSHTunnelForwarder` 를 만들어도 그 자리에서 오류가 나지 않음 | 고침 |
| 2-summary:275 ~ 276 · 3-answer:81 | 질문정답 | 연결이 실패하면 `SSHClient` 가 닫히지 않고 남는다 (추론) → 돌려 확인한 것으로 | 실행: 틀린 비밀번호 → `AuthenticationException: Authentication failed.` · `__exit__` 를 센 하위 클래스의 호출 수 0 · `client.get_transport().is_active()` 가 0.5초 뒤에도 참, `close()` 뒤 거짓 · OpenSSH 9.6 서버(`LoginGraceTime 6`)에서는 `close()` 없이도 9초 뒤에 거짓 | 고침 |
| 2-summary:287 | 사실 | 예외를 잡지 않으면 뒤 서버의 결과가 찍히지 않는다 (추론) → 돌린 결과 | 실행: 세 작업 가운데 둘째가 `ConnectionError` 를 내면 첫째 결과만 찍히고 `for` 가 그 예외로 끝남 · `with` 를 나온 뒤 셋째 `Future` 는 `done()` 이 참 | 고침 |
| 2-summary:292 | 사실 | 이미 쓰이는 포트는 열 수 없다 (추론) → 실제 오류 | 실행: 다른 소켓이 듣고 있는 포트를 `local_bind_address` 로 주면 `HandlerSSHTunnelForwarderError: An error occurred while opening tunnels.` | 고침 |
| 2-summary:359 | 사실 | `load_system_host_keys()` + `RejectPolicy()` (확인 필요) → 읽는 파일 · 기본 정책 · 돌린 결과 | [paramiko `client.py`](https://github.com/paramiko/paramiko/blob/main/paramiko/client.py) `load_system_host_keys`: "an attempt will be made to read keys from the user's local "known hosts" file, as used by OpenSSH" · `set_missing_host_key_policy`: "`RejectPolicy` (the default)" · 실행: 모르는 서버 → `SSHException: Server '[127.0.0.1]:…' not found in known_hosts`, 그 키를 known_hosts 에 적은 뒤 접속 성공 | 고침 |
| 2-summary:360 | 사실 | `timeout` 이 「채널에서 데이터를 기다리는 시간 제한으로 동작한다고 알려져 있다 (확인 필요)」 → 문서의 말 · 잰 값 | 같은 `client.py` `exec_command`: "set command's channel timeout. See `.Channel.settimeout`" · [paramiko `channel.py`](https://github.com/paramiko/paramiko/blob/main/paramiko/channel.py) `settimeout`: "subsequent channel read/write operations will raise a timeout exception if the timeout period value has elapsed before the operation has completed" · 실행: `timeout=1` + `sleep 3` → 1.04초 뒤 `TimeoutError` · 0.7초마다 한 줄씩 네 번 찍는 명령은 2.82초 걸려 끝까지 읽힘 | 고침 |
| 2-summary:361 | 사실 | `stderr` 가 많으면 서로 기다린다 (확인 필요) → 잰 경계와 푸는 길 | 실행: `stdout.read()` 를 먼저 부를 때 `stderr` 100,000 · 1,000,000바이트는 읽히고 2,097,152 · 2,200,000 · 5,000,000바이트는 4초 타임아웃(`paramiko.common.DEFAULT_WINDOW_SIZE` 가 2,097,152) · `set_combine_stderr(True)` 를 건 채널은 5,000,000바이트를 0.12초에 읽음 · `channel.py` `set_combine_stderr`: "Set whether stderr should be combined into stdout on this channel." · `recv_exit_status` 의 경고: "receiving remote output larger than the current `Transport` or session's `window_size` … will cause `recv_exit_status` to hang indefinitely" | 고침 |
| 2-summary:361 | 사실 | `get_pty=True` 로도 풀린다 (확인 필요) → 돌린 결과 | 실행(로컬에 띄운 OpenSSH 9.6 서버): `get_pty=True` 로 `stderr` 에 5,000,000바이트를 쓰는 명령을 `stdout.read()` 가 0.06초에 다 읽음 · `echo out; echo err >&2` → `stdout` 이 `out\r\nerr\r\n`, `stderr` 는 비어 있음 | 고침 |
| 2-summary:362 | 사실 | `ssh -R` 의 방향 (확인 필요) → 매뉴얼의 말 | [OpenSSH `ssh(1)`](https://man7.org/linux/man-pages/man1/ssh.1.html) `-R`: "Specifies that connections to the given TCP port or Unix socket on the remote (server) host are to be forwarded to the local side." | 고침 |
| 2-summary:363 | 사실 | 포트 0 (확인 필요) → 돌린 결과 · 주지 않았을 때 | 실행: `local_bind_address=('127.0.0.1', 0)` → `local_bind_port` 에 그때 고른 번호 · [sshtunnel `README.rst`](https://github.com/pahaz/sshtunnel/blob/master/README.rst): "By default it will listen in all interfaces (0.0.0.0) and choose a random port." | 고침 |
| 2-summary:364 | 사실 | `shlex.quote` (확인 필요) → 돌린 결과 · 문서의 한계 | 실행: `'echo ' + 'x; echo INJECTED'` 를 셸로 → 두 줄, `shlex.quote` 로 감싸면 `x; echo INJECTED` 한 줄 · [CPython `Doc/library/shlex.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/shlex.rst): "The `quote` function is not guaranteed to be correct on non-POSIX compliant shells or shells from other operating systems such as Windows." | 고침 |
| 2-summary:366 | 사실 | 「Fabric · Ansible 같은 도구가 이 패턴을 감싸 준다 (확인 필요)」 → Fabric 은 paramiko 위, Ansible 은 기본이 OpenSSH | [Fabric `README.rst`](https://github.com/fabric/fabric/blob/main/README.rst): "It builds on top of Invoke … and Paramiko (SSH protocol implementation)" · [Ansible 문서 `connection_details.rst`](https://github.com/ansible/ansible-documentation/blob/devel/docs/docsite/rst/inventory_guide/connection_details.rst): "By default, Ansible uses native OpenSSH" | 고침 |
| 3-answer:10 · 28 · 40 ~ 43 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 것으로(정답 3 에는 실제 값을 더함) | 실행: `stdout: Hello from shell` · `exit_code: 0` · `connect` 가 받은 인자 `{'hostname': 'srv', 'port': 22, 'username': 'admin', 'key_filename': '/keys/id_rsa'}` · `execute('ls /no-such-dir')` → `{'stdout': '', 'stderr': "ls: cannot access '/no-such-dir': No such file or directory", 'exit_code': 2}`, 예외 없음 | 고침 |
| 2-summary:302 · 365 | 사실 | Windows 의 셸에서 따옴표가 어떻게 되는가 | Windows 가 없어 돌리지 못했다 — 표시를 그대로 둠 | 확인하지 못함(둘) |
| 2-summary:5 · 3-answer:327 · 340 | 구조 | 머리와 「실행 결과」의 「`paramiko` 가 있어야 도는 예제다 — 실행하지 않음」이 사실과 다르다(`paramiko` 없이 exit 0 이고, 같은 글의 「풀이 요점」도 그렇게 적는다). `metadata.md` 의 「실행」 칸과 `playground/README.md` 의 까닭별 수에 묶여 있어 고치지 않았다 — 셋을 함께 바꾸는 안 | 위 실행 | 제안 |
| 2-summary (5) · (6) 절의 그림과 정답 코드의 문자열 | 구조 | `key_file='~/.ssh/deploy_key'` · `from_private_key_file('~/.ssh/id_rsa')` 가 그대로는 돌지 않는다(코드 블록은 고치지 않았다) — `os.path.expanduser(…)` 로 적는 안 | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 2.

### python-networking/08-dns-lookup

본 것: `2-summary.md` 367줄(고친 뒤 369) · `1-question.md` 200줄 · `3-answer.md` 350줄(셋 다 끝까지 읽음). 정답 코드를 Python 3.12.3 으로 돌렸다(exit 0 — 다섯 구역이 차례로 찍히고 5구역이 `[DNS 조회]` → `[캐시 히트]` → `[DNS 조회]` · 항목 2개. 주소와 호스트명은 기계마다 달라 싣지 않았다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:125 | 사실 | `proto` 를 안 주면 같은 IP 가 여러 번 나온다는 것에 돌린 결과를 더함 | 실행: `getaddrinfo('localhost', 80)` → `127.0.0.1` 이 `SOCK_STREAM` · `SOCK_DGRAM` · `SOCK_RAW` 세 줄 · `proto=IPPROTO_TCP` 면 한 줄 | 고침 |
| 2-summary:257 ~ 258 | 사실 | `gethostbyname_ex` 의 목록이 IPv4 (확인 필요) → 문서의 말 · IPv6 글자를 넘겼을 때 | [CPython `Doc/library/socket.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/socket.rst) `gethostbyname_ex`: "*ipaddrlist* is a list of IPv4 addresses for the same interface on the same host … `gethostbyname_ex` does not support IPv6 name resolution" · 실행: `gethostbyname('::1')` · `gethostbyname_ex('::1')` → `gaierror(-9, 'Address family for hostname not supported')` | 고침 |
| 2-summary:264 | 사실 | `gethostbyaddr` 가 `gaierror` 를 내는지 「원본에 없다 (확인 필요)」 → 낸다 | 실행: `gethostbyaddr('192.0.2.1')` → `herror(1, 'Unknown host')` · `gethostbyaddr('no-such-host.invalid')` → `gaierror(-2, 'Name or service not known')` · 두 예외의 바로 위 클래스가 `OSError` · 같은 문서: `herror` 와 `gaierror` 모두 "A subclass of `OSError`" | 고침 |
| 2-summary:275 ~ 277 | 사실 | 「닫힘」의 세 갈래 (추론) · 시간 초과 때 값인지 예외인지 「원본에 없다 (확인 필요)」 → 잰 값 | 실행(`settimeout(0.5)`): 듣는 프로그램이 없는 포트 → `111`(`ECONNREFUSED`) 곧바로 · 응답 없는 주소 둘 → 0.5초 뒤 `11`(`EAGAIN`), 예외 없음 · `('::1', 80)` → `gaierror(-9, …)` 예외 · 풀리지 않는 이름 → `gaierror(-2, …)` 예외 · 같은 문서 `connect_ex`: "return an error indicator instead of raising an exception for errors returned by the C-level `connect()` call (other problems, such as "host not found," can still raise exceptions)" | 고침 |
| 2-summary:284 | 사실 | 레코드가 바뀐 뒤에도 옛 IP 를 「줄 수 있다 (추론)」 → 돌린 결과 | 실행: 조회 함수가 두 번째부터 다른 IP 를 주게 바꾸고 시각을 옮겨 가며 — 59초 뒤 `[캐시 히트]` 옛 IP, 60초 뒤 `[캐시 만료]` → 새 IP | 고침 |
| 2-summary:308 | 사실 | UDP `connect` 가 패킷 없이 주소만 정한다 (확인 필요) → 매뉴얼의 말 | [리눅스 `connect(2)`](https://man7.org/linux/man-pages/man2/connect.2.html): "If the socket *sockfd* is of type `SOCK_DGRAM`, then *addr* is the address to which datagrams are sent by default, and the only address from which datagrams are received. If the socket is of type `SOCK_STREAM` or `SOCK_SEQPACKET`, this call attempts to make a connection" | 고침 |
| 2-summary:309 | 사실 | 오류 번호가 「운영체제마다 다르다 (확인 필요)」 → 두 OS 의 값 | 실행: 리눅스의 `errno.ECONNREFUSED` 111 · [XNU `bsd/sys/errno.h`](https://github.com/apple-oss-distributions/xnu/blob/main/bsd/sys/errno.h): `#define ECONNREFUSED 61` | 고침 |
| 2-summary:321 | 사실 | `gethostbyname(gethostname())` 을 피하라 (추론) → 돌린 결과 | 실행: 우분투에서 `127.0.1.1`(UDP `connect` + `getsockname` 은 사설 대역의 주소) | 고침 |
| 2-summary:362 ~ 363 | 사실 | IPv6 `sockaddr` 네 칸 · `family=` (확인 필요) → 문서 · 돌린 결과 | 같은 `socket.rst` `getaddrinfo`: "a `(address, port)` 2-tuple for `AF_INET`, a `(address, port, flowinfo, scope_id)` 4-tuple for `AF_INET6`" · 실행: `getaddrinfo('localhost', 80, family=AF_INET6, proto=IPPROTO_TCP)[0][4]` → `('::1', 80, 0, 0)`, 결과의 family 가 모두 `AF_INET6` | 고침 |
| 2-summary:364 | 사실 | 문서가 `getaddrinfo` 를 권한다 (확인 필요) → 문서의 말 | 같은 문서 `gethostbyname`: "`gethostbyname` does not support IPv6 name resolution, and `getaddrinfo` should be used instead for IPv4/v6 dual stack support." | 고침 |
| 2-summary:365 | 사실 | `time.monotonic()` (확인 필요) → 문서의 말 | [CPython `Doc/library/time.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/time.rst) `monotonic`: "a clock that cannot go backwards. The clock is not affected by system clock updates. The reference point of the returned value is undefined, so that only the difference between the results of two calls is valid." | 고침 |
| 2-summary:366 | 사실 | `dnspython` 으로 실제 TTL (확인 필요) → 돌린 결과 | 실행(dnspython 2.9.2): `dns.resolver.resolve('www.python.org', 'A')` 의 `rrset.ttl` 이 양의 정수 · `expiration` 이 지금보다 뒤의 시각 · [dnspython `dns/resolver.py`](https://github.com/rthalley/dnspython/blob/main/dns/resolver.py): `self.expiration = time.time() + self.chaining_result.minimum_ttl` · [`dns/message.py`](https://github.com/rthalley/dnspython/blob/main/dns/message.py) `minimum_ttl`: "It is the smallest of all the CNAME TTLs and either the answer TTL if it exists or the SOA TTL and SOA minimum values for negative answers." | 고침 |
| 2-summary:367 | 사실 | `create_connection` (확인 필요) → 문서의 말 | 같은 `socket.rst` `create_connection`: "it will try to resolve it for both `AF_INET` and `AF_INET6`, and then try to connect to all possible addresses in turn until a connection succeeds" | 고침 |
| 3-answer:10 · 33 · 48 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 것으로 | 실행: 정답 코드의 5구역 출력 · `DNSCache(ttl=60).resolve('no-such-host.invalid')` → 찍힌 줄 없음 · `None 0` · `time.time` 을 61초 뒤로 옮기면 `[DNS 조회]` → `[캐시 만료]` → `[DNS 조회]`, 항목 1개 | 고침 |
| 3-answer:91 ~ 92 · 100 | 질문정답 | 정답 7 · 8 의 (추론) → 잰 값으로 | 위 `connect_ex` · 캐시 실행 | 고침 |
| 2-summary:368 ~ 369 | 사실 | 포트 확인의 원칙 · 스레드나 `asyncio` 로 동시에 | 출처로 가릴 문장이 아니거나(원칙) 재지 않았다 — 표시를 그대로 둠 | 확인하지 못함(둘) |
| 2-summary (2) 절 · 「문법」 표 | 구조 | 역방향 조회의 실패 예외를 `herror` 하나로만 적는다(그림 · 표 · 정답 9). 이름을 넘기면 `gaierror` 라는 것은 「어디서 틀리나 2」에만 있다 — (2) 절의 해설에 한 줄 옮기는 안 | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### python-networking/11-process-management

본 것: `2-summary.md` 417줄(고친 뒤 418) · `1-question.md` 239줄 · `3-answer.md` 398줄(셋 다 끝까지 읽음). 정답 코드를 Python 3.12.3 으로 다시 돌려 글의 「실행 결과」와 글자까지 같음을 확인했다(exit 0).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:333 | 사실 | 부모가 파이프를 안 닫으면 앞 단계가 남는다는 것에 잰 결과를 더함 | 실행: `yes` → `head -1` 로 이어 — `p1.stdout.close()` 를 부르면 `p1.wait()` 가 `-13`(`SIGPIPE` 는 13), 안 부르면 2초 뒤에도 `p1` 이 돎 · [CPython `Doc/library/subprocess.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/subprocess.rst): "The `p1.stdout.close()` call after starting the p2 is important in order for p1 to receive a SIGPIPE if p2 exits before p1." · [리눅스 `pipe(7)`](https://man7.org/linux/man-pages/man7/pipe.7.html): "If all file descriptors referring to the read end of a pipe have been closed, then a `write(2)` will cause a `SIGPIPE` signal to be generated for the calling process." | 고침 |
| 2-summary:353 | 사실 | `timeout` 초과 때의 `SIGKILL` (확인 필요) → 문서 · 코드 · 돌린 결과 | 같은 `subprocess.rst` `run`: "If the timeout expires, the child process will be killed and waited for." · `Popen.kill`: "On POSIX OSs the function sends SIGKILL to the child. On Windows `kill()` is an alias for `terminate()`." · CPython 3.14 `Lib/subprocess.py` 의 `run`: `except TimeoutExpired as exc: process.kill()` · 실행: `SIGTERM` 핸들러가 `got TERM` 을 찍게 한 자식을 `timeout=1` 로 — 붙잡힌 출력이 `ready` 한 줄뿐 | 고침 |
| 2-summary:354 | 사실 | `false` 의 종료 코드 (확인 필요) → 규격의 말 | [POSIX `false`](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/false.html) EXIT STATUS: "The *false* utility shall always exit with a value other than zero." · 실행: GNU coreutils 의 `false` → 1 | 고침 |
| 2-summary:355 | 사실 | `SIGUSR1` 의 번호가 OS 마다 「다를 수 있어 (확인 필요)」 → 매뉴얼의 표 | [리눅스 `signal(7)`](https://man7.org/linux/man-pages/man7/signal.7.html) 의 번호 표: `SIGUSR1` 이 x86/ARM 10 · Alpha 30 · MIPS 16 | 고침 |
| 2-summary:358 | 사실 | `sort` 순서와 로케일 (확인 필요) → 매뉴얼의 말 | [GNU `sort(1)`](https://man7.org/linux/man-pages/man1/sort.1.html): "*** WARNING *** The locale specified by the environment affects sort order. Set LC_ALL=C to get the traditional sort order that uses native byte values." | 고침 |
| 2-summary:411 | 사실 | `Popen` 의 `with` (확인 필요) → 문서 · 잰 값 | 같은 `subprocess.rst`: "Popen objects are supported as context managers via the `with` statement: on exit, standard file descriptors are closed, and the process is waited for." · 실행: `with Popen(['sleep', '1.5']) as p: pass` 가 1.5초 뒤 나옴 · `returncode` 0 | 고침 |
| 2-summary:412 ~ 413 | 사실 | 저수준 핸들러 · 메인 스레드 (확인 필요) → 문서 · 돌린 결과 | [CPython `Doc/library/signal.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/signal.rst): "A Python signal handler does not get executed inside the low-level (C) signal handler. Instead, the low-level signal handler sets a flag which tells the virtual machine to execute the corresponding Python signal handler at a later point (for example, at the next bytecode instruction)." · 실행: 다른 스레드에서 `signal.signal(...)` → `ValueError: signal only works in main thread of the main interpreter` | 고침 |
| 2-summary:414 | 사실 | 윈도우의 `terminate` 와 `kill` 「이라고 알려져 있다 (확인 필요)」 → 문서의 말 | 위 `Popen.kill` 의 문장 | 고침 |
| 2-summary:415 | 사실 | 파이프에 이어진 출력의 버퍼링 (확인 필요) → 문서 · 잰 값 | [CPython `Doc/library/sys.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/sys.rst) `sys.stdout`: "When interactive, the `stdout` stream is line-buffered. Otherwise, it is block-buffered like regular text files." · 실행: 0.3초마다 한 줄씩 세 줄 — `flush` 없이 `[0.9, 0.9, 0.9]`초, `flush=True` 면 `[0.0, 0.3, 0.6]`초, `python3 -u` 도 `[0.0, 0.3, 0.6]`초 | 고침 |
| 2-summary:416 | 사실 | `chr(10)` 을 쓴 까닭 (확인 필요) → 3.12 의 바뀐 점 · 원본의 뜻은 모른다고 적음 | [CPython `Doc/whatsnew/3.12.rst`](https://github.com/python/cpython/blob/3.14/Doc/whatsnew/3.12.rst): "Backslashes and unicode characters: before Python 3.12 f-string expressions couldn't contain any `\` character." | 고침 |
| 2-summary:417 | 사실 | `wait()` 의 교착 (확인 필요) → 문서 · 잰 경계. 「`stdout=PIPE` 와 `stderr=PIPE` 를 함께」를 문서대로 「`stdout=PIPE` 나 `stderr=PIPE`」로 | 같은 `subprocess.rst` `Popen.wait`: "This will deadlock when using `stdout=PIPE` or `stderr=PIPE` and the child process generates enough output to a pipe such that it blocks waiting for the OS pipe buffer to accept more data. Use `Popen.communicate()` when using pipes to avoid that." · 실행: 자식이 60,000바이트를 쓰면 `wait(timeout=2)` 가 0 을 돌려주고 70,000 · 1,000,000바이트면 `TimeoutExpired`, 이어 부른 `communicate()` 가 전부 읽음 | 고침 |
| 2-summary:418 | 사실 | `start_new_session` + `os.killpg` (확인 필요) → 문서 · 돌린 결과 | 같은 문서: "If *start_new_session* is true the `setsid()` system call will be made in the child process prior to the execution of the subprocess." · 실행: `sh -c 'sleep 30 & …; wait'` 를 `terminate()` 만 하면 손자 `sleep` 이 살아 있고, `start_new_session=True` + `os.killpg(p.pid, SIGTERM)` 이면 손자도 끝남 | 고침 |
| 3-answer:23 | 질문정답 | `shell=True` 를 뺐을 때 (추론) → 실제 오류 | 실행: `FileNotFoundError: [Errno 2] No such file or directory: 'echo "Hello" \| tr a-z A-Z'` | 고침 |
| 3-answer:38 | 질문정답 | 로케일에 따른 정렬 「차이가 나지 않을 것으로 본다 (추론)」 → 잰 두 로케일로 한정 | 실행: `hello` · `world` · `python` 을 `LC_ALL=C` 와 `LC_ALL=ko_KR.utf8` 로 정렬 — 둘 다 `hello python world`(이 기계에 깔린 로케일이 둘뿐이라 다른 로케일은 재지 못함) | 고침 |

그대로 둔 것: 정답 10 의 「두 패턴을 견주는 대목은 원본에 근거 없음 — 추론」(사실이 아니라 견줌이라 가릴 출처가 없다) · 정답 1 ~ 3 의 「예상 (… 실행 결과의 같은 줄과 맞는다)」 꼬리표.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### python-networking/14-system-info

본 것: `2-summary.md` 383줄 · `1-question.md` 185줄 · `3-answer.md` 351줄(셋 다 끝까지 읽음). 정답 코드를 Python 3.12.3 으로 돌렸다(exit 0 — 일곱 절이 차례로 찍히고 6절은 코드 글자가 중괄호째, 7절은 들여쓰기 2칸 JSON 에 `load_avg` 가 배열. 기계의 값이라 출력은 싣지 않았다).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:318 | 사실 | 재귀 제한 1000 에 확인한 판을 더함 | 실행: CPython 3.12.3 · 3.13.18 · 3.14.11 의 `sys.getrecursionlimit()` 이 1000 | 고침 |
| 2-summary:320 | 사실 | `ru_maxrss` 의 단위 (원본 주석) 에 두 OS 의 매뉴얼을 더함 | [리눅스 `getrusage(2)`](https://man7.org/linux/man-pages/man2/getrusage.2.html): "ru_maxrss (since Linux 2.6.32) This is the maximum resident set size used (in KiB)." · [XNU `bsd/man/man2/getrusage.2`](https://github.com/apple-oss-distributions/xnu/blob/main/bsd/man/man2/getrusage.2): "the maximum resident set size utilized (in bytes)." | 고침 |
| 2-summary:322 | 사실 | `MemAvailable` 이 「커널 버전에 따라 없을 수 있다 (확인 필요)」 → 들어온 판 | [리눅스 `proc_meminfo(5)`](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html): "MemAvailable %lu (since Linux 3.14) An estimate of how much memory is available for starting new applications, without swapping." | 고침 |
| 2-summary:325 | 사실 | 기본 인코딩이 「Python 3 에서 언제나 그런지는 (확인 필요)」 → 언제나 `'utf-8'` | [CPython `Doc/library/sys.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/sys.rst) `getdefaultencoding`: "Return `'utf-8'`. This is the name of the default string encoding, used in methods like `str.encode()`." | 고침 |
| 2-summary:377 | 사실 | `os.cpu_count()` 의 `None` (확인 필요) → 문서의 말 | [CPython `Doc/library/os.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/os.rst) `cpu_count`: "Return the number of logical CPUs in the **system**. Returns `None` if undetermined." | 고침 |
| 2-summary:378 | 사실 | 친화도가 걸린 프로세스의 `cpu_count` (확인 필요) → 잰 값. 컨테이너는 재지 못해 그 대목만 표시를 남김 | 실행: 24코어 기계에서 `taskset -c 0,1 python3 …` → `os.cpu_count()` 24 · `len(os.sched_getaffinity(0))` 2 | 고침 |
| 2-summary:379 | 사실 | `os.process_cpu_count()` 가 「추가되었다는 말이 있다 (확인 필요 — 버전 포함)」 → 3.13 | 같은 `os.rst` `process_cpu_count`: "Get the number of logical CPUs usable by the calling thread of the **current process**. … It can be less than `cpu_count()` depending on the CPU affinity." · `.. versionadded:: 3.13` · 실행: 3.13.18 에서 두 코어로 묶으면 2 · 3.12.3 의 `os` 에는 이 이름이 없음 | 고침 |
| 2-summary:380 | 사실 | `platform.processor()` (확인 필요) → 문서 · 돌린 결과. 「Linux 에서」라는 한정은 문서에 없어 뺌 | [CPython `Doc/library/platform.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/platform.rst) `processor`: "An empty string is returned if the value cannot be determined. Note that many platforms do not provide this information or simply return the same value as for `machine()`." · 실행: 우분투에서 `processor()` 와 `machine()` 이 둘 다 `'x86_64'`(3.12.3 · 3.14.11) | 고침 |
| 2-summary:381 | 사실 | `cpu_percent()` 의 첫 호출 (확인 필요) → 문서 · 돌린 결과 | [psutil `docs/api.rst`](https://github.com/giampaolo/psutil/blob/master/docs/api.rst) `cpu_percent`: "returns the utilization since the last call or module import, returning immediately. That means the first time this is called it will return a meaningless `0.0` value which you are supposed to ignore." · 실행(psutil 7.2.2): import 직후의 첫 호출 네 번 — `0.0` 셋 · `33.3` 하나 | 고침 |
| 2-summary:383 | 사실 | `ru_maxrss` 는 줄지 않는다 · `VmRSS` (확인 필요) → 잰 값 | 실행: 200MB 를 잡았다 놓으면 `ru_maxrss` 12 → 212 → 212MB · `/proc/self/status` 의 `VmRSS` 212 → 12MB | 고침 |
| 3-answer:10 · 31 · 62 | 질문정답 | 정답 1 · 2 · 4 의 「예상」 → 돌려 확인한 것으로 | 실행: `psutil` 이 없는 3.12.3 · 3.14.11 에서 빈 줄 · 코드 글자 한 줄 · 빈 줄 · `MemTotal 16384000 16000.0` · 글의 JSON 과 같은 출력, `default` 에 넣은 함수의 호출 수 0. 정답 8 도 돌려 봄(`MemAvailable` 없으면 `100.0%` · `MemTotal` 없으면 `ZeroDivisionError: float division by zero`) — 글과 같아 고치지 않음 | 고침 |
| 2-summary:382 · 3-answer:51 · 58 | 사실 | Windows 에서 `shutil.disk_usage('/')` 가 가리키는 곳 · 정답 3 의 Windows 진행 | Windows 가 없어 돌리지 못했고 `shutil` 문서에도 이 경우의 말이 없다 — 표시와 「예상」을 그대로 둠 | 확인하지 못함 |
| 2-summary:378 | 사실 | 컨테이너의 CPU 제한이 `os.cpu_count()` 에 어떻게 보이는가 | Docker 를 쓰지 않아 재지 못함 — 그 대목에 `(확인 필요)` 를 남김 | 확인하지 못함 |
| 2-summary (6) 절 | 구조 | 「한 줄은 『키: 값 kB』 꼴」이라고 하지만 실제 파일에는 단위가 없는 줄도 있다(`HugePages_Total` 같은 개수 줄 — 원본의 파싱은 첫 토큰만 써서 깨지지 않는다). 그림 해설에 한 줄 덧붙이는 안 | 실행: 이 기계의 `/proc/meminfo` 에서 `kB` 로 끝나지 않는 줄 넷 | 제안 |

그대로 둔 것: 정답 9 의 「`sys.platform` 이 조금 더 가볍다 (원본에 근거 없음 — 추론)」(견줌이라 가릴 출처가 없다).\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### python-oop/19-pydantic-basics

본 것: `2-summary.md` 438줄(고친 뒤 440 — 줄 수는 2026-12-31 의 고침 뒤에도 같다) · `1-question.md` 241줄 · `3-answer.md` 530줄(셋 다 끝까지 읽음). 정답 코드를 pydantic 2.14.4(Python 3.13.18)로 돌렸다(exit 0 · 일곱 장면이 모두 찍힘 — `email-validator` 를 지운 뒤에도 출력이 같다). pydantic 이 없는 3.12.3 에서는 안내와 개념 설명 넉 줄을 찍고 exit 0 이다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:140 · 3-answer:34 | 질문정답 | 정답 2 의 「`quantity` 는 기본값 0 이 `ge=0` 을 만족하고」 → 기본값은 검증되지 않는다. 정리 글에도 한 줄 | [Pydantic `docs/concepts/fields.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/fields.md): "By default, Pydantic will *not* validate default values. The `validate_default` field parameter (or the `validate_default` configuration value) can be used to enable this behavior" · 실행: `Field(ge=0, default=-5)` 인 모델을 값 없이 만들면 `quantity=-5`, `validate_default=True` 면 `ValidationError`(`greater_than_equal`) | 고침 |
| 2-summary:320 | 사실 | 「변환은 그 타입으로 읽을 수 있을 때만」에 돌린 경계를 더함 | 실행: `age=25.0` → 25 · `age=25.5` → `int_from_float` 오류 · `name=123` → `string_type` 오류 | 고침 |
| 2-summary:328 ~ 329 | 사실 | `return v` 를 빠뜨리면 「`None` 이 들어가거나 검증이 실패한다 (추론)」 → `None` 이 들어간다. `self` 를 안 돌려줄 때도 돌린 결과로 | 실행: 값을 돌려주지 않는 `field_validator` → 필드가 `None`, 오류 없음 · `self` 를 돌려주지 않는 `model_validator(mode='after')` → `Model(...)` 은 객체를 만들고 `UserWarning` "A custom validator is returning a value other than `self`." 만 뜨며, `Model.model_validate(...)` · `model_validate_json(...)` 은 경고 없이 `None`(2026-12-31 에 다시 돌려 두 길을 갈라 적음 — 앞서는 한 문장에 섞여 있었다. 경고를 내는 자리는 `pydantic/main.py` 의 `__init__`) | 고침 |
| 2-summary:340 · 3-answer:96 | 질문정답 | `= []` 를 복사해 준다는 「설명이 있어 … 없을 수 있다 (확인 필요)」 → 복사한다 | 같은 `fields.md` 「Mutable default values」: "In the event that the default value is not hashable, Pydantic will create a deep copy of the default value when creating each instance of the model" · 실행: `skills: list[str] = []` 인 모델 둘 — 한쪽에 `append` 해도 다른 쪽은 `[]`, 두 리스트가 다른 객체 | 고침 |
| 2-summary:346 | 사실 | frozen 이 막는 것에 안 막는 것을 더함 | 실행: frozen 모델의 리스트 필드에 `append` 가 됨 · `del cfg.host` 는 대입과 같은 `frozen_instance` 오류 · [Pydantic `docs/concepts/models.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/models.md) 의 frozen 예(`foobar.b['apple'] = 'grape'` 가 통과) | 고침 |
| 2-summary:353 · 372 | 사실 | Rust 기반 (원본 팁) 에 문서의 말을 더함 | [Pydantic `docs/index.md`](https://github.com/pydantic/pydantic/blob/main/docs/index.md): "Pydantic's core validation logic is written in Rust." | 고침 |
| 2-summary:359 | 사실 | FastAPI 가 요청 본문을 모델로 받는다 (추론) → 문서의 말 | [FastAPI `docs/en/docs/tutorial/body.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/body.md): "To declare a **request** body, you use Pydantic models with all their power and benefits." | 고침 |
| 2-summary:371 | 사실 | 자동 변환이 「설정에 따라 달라질 수 있다 — 확인 필요」 → 엄격 모드 | [Pydantic `docs/concepts/strict_mode.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/strict_mode.md): "When strict mode is enabled, Pydantic will be much less lenient when coercing data, and will instead error if the data is not of the correct type." · 실행: `ConfigDict(strict=True)` 에 `age='25'` → `int_type` 오류 | 고침 |
| 2-summary:375 · 3-answer:81 | 질문정답 | frozen 예외의 「정확한 종류는 버전에 따라 확인 필요」 → `ValidationError` | 실행: `cfg.host = "remote"` → `ValidationError`, `errors()[0]['type']` 이 `frozen_instance`, 메시지 `Instance is frozen` · 정답 코드의 출력 `frozen 에러: ValidationError` | 고침 |
| 2-summary:434 | 사실 | `mode='before'` (확인 필요) → 문서 · 돌린 결과 | [Pydantic `docs/concepts/validators.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/validators.md): "***Before* validators**: run before Pydantic's internal parsing and validation (e.g. coercion of a `str` to an `int`)." · 실행: `B(years='7')` 의 before 검증기가 `dict {'years': '7'}` 을 받고, `{'age': '7'}` 로 돌려주면 `age=7` | 고침 |
| 2-summary:435 | 사실 | 엄격 모드 (확인 필요) → 돌린 결과 | 위 `strict_mode.md` · 실행: `User.model_validate({... 'age': '25' ...}, strict=True)` → `int_type` 오류 · 엄격 모드의 `float` 필드에 `1` → `1.0` | 고침 |
| 2-summary:436 | 사실 | `EmailStr` 과 `email-validator` 「라는 설명이 있다 (확인 필요)」 → 언제 오류가 나는가 | 실행: `email-validator` 없이 `from pydantic import EmailStr` 는 됨 · `email: EmailStr` 인 모델의 정의에서 `ImportError: email-validator is not installed, run ``pip install 'pydantic[email]'``` · 깐 뒤 `M(email='test')` → `ValidationError` · [Pydantic `pydantic/networks.py`](https://github.com/pydantic/pydantic/blob/main/pydantic/networks.py) `import_email_validator` | 고침 |
| 2-summary:437 | 사실 | v1 의 데코레이터 이름 (확인 필요) → 옮겨 가기 안내 · `.dict()` 의 지금 | [Pydantic `docs/migration.md`](https://github.com/pydantic/pydantic/blob/main/docs/migration.md): "`@validator` has been deprecated, and should be replaced with `@field_validator`" · "`@root_validator` has been deprecated, and should be replaced with `@model_validator`" · 실행: `.dict()` → `PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0.` | 고침 |
| 2-summary:438 | 사실 | `BaseSettings` (확인 필요) → 돌린 결과 | 같은 `migration.md`: "`BaseSettings` has moved to `pydantic-settings`" · 실행: `from pydantic import BaseSettings` → `PydanticImportError: `BaseSettings` has been moved to the `pydantic-settings` package.` | 고침 |
| 2-summary:439 | 사실 | `model_json_schema()` 와 FastAPI (확인 필요) → 돌린 결과 · 문서의 말 | 실행: `User.model_json_schema()` 의 키가 `properties` · `required` · `title` · `type` · 위 FastAPI `body.md`: "The JSON Schemas of your models will be part of your OpenAPI generated schema, and will be shown in the interactive API docs" | 고침 |
| 2-summary:440 | 사실 | `model_copy(update=…)` (확인 필요) → 돌린 결과 · 검증하지 않는다는 것 | 위 `models.md`: "The `model_copy()` method allows models to be duplicated (with optional updates that *aren't* validated), which is particularly useful when working with frozen models." · 실행: frozen 모델의 `model_copy(update={'host': 'remote'})` 가 새 객체 · 원본은 그대로 · `update={'port': 'not-int'}` 가 오류 없이 문자열을 넣음 | 고침 |
| 3-answer:10 · 24 · 40 · 54 | 질문정답 | 정답 1 ~ 4 의 「예상」 → 돌려 확인한 것으로 | 실행: `타입 변환: age = 25 (int)` · `Field 검증: ValidationError`(`error_count()` 2 — `string_too_short` · `greater_than`) · `Account: username='alice123' password='securepass' email='alice@test.com'` · `1 validation error for User` / `age` / `int_parsing` | 고침 |
| 2-summary:354 · 373 | 사실 | 「매우 빠르다」의 수치 | 재지 않았다. Pydantic 문서(`docs/why.md`)에는 JSON 해석과 URL 검증을 견준 예 하나(순수 파이썬 코드의 3.45배)만 있어 두루 쓸 수치가 아니다 — 표시를 그대로 둠 | 확인하지 못함 |
| 1-question:80 · 3-answer:109 의 실습 제목 | 구조 | 제목은 「여덟 장면」인데 「만들 것」이 드는 장면 · 정답 코드의 제목 줄 · 「확인 방법」의 「장면 제목 일곱 개」는 모두 일곱이다. 제목 줄이라 고치지 않았다 — 「일곱 장면」으로 맞추는 안 | 실행: 정답 코드가 찍는 `=== … ===` 줄이 일곱 | 제안 |
| 2-summary (3) 절의 그림 | 구조 | 「`quantity` 없음 → default 0 (ge=0 은 만족)」이 기본값도 검사되는 것처럼 읽힌다 — 「(기본값은 검증하지 않는다)」로 적는 안(그림은 손대지 않고 아래 해설에 한 줄을 더해 두었다) | 위 `fields.md` | 제안 |

그대로 둔 것: 「언제 쓰고 언제 안 쓰나」의 「보통 클래스 · `dataclass` (원본에 근거 없음 — 추론)」(권고라 가릴 출처가 없다).\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 5 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 묶음 07 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험 387 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(25 · 26 · 26 · 21 · 29)와 `3-answer.md` 의 `### N.` 수(10 · 9 · 10 · 10 · 10)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 16 · 17 · 13 · 10 · 18 줄 — 모두 정리 글의 2할에 한참 못 미친다.
- 커밋: 주제마다 하나씩.
- 2026-12-31 에 이어서 확인한 것: 다섯 커밋의 바뀐 줄을 모두 읽고, 표준 라이브러리로 도는 실행(07 의 `shlex.quote` · 08 의 `getaddrinfo` · `gethostbyaddr` · `connect_ex` · 11 의 `SIGPIPE` · `timeout` · 버퍼링 · `wait` 의 경계 · 프로세스 그룹 · 14 의 친화도 · `ru_maxrss`)과 pydantic 2.14.4(Python 3.12.3)의 실행 열넷을 다시 돌렸다 — 19 의 한 줄(위 표의 `model_validator` 줄)만 달랐고 나머지는 기록과 같았다. 받아 둔 원문에서 따온 대목 스물둘도 다시 찾아 대조했다. paramiko · sshtunnel · dnspython · psutil 의 실행은 다시 돌리지 않았다.
- 이어서 한 뒤의 검사(2026-12-31 · `origin/main` 을 합친 뒤): `check_notes.py --all` 901 PASS / 0 FAIL · `check_question_form.py --all` 은 위와 같은 수 · 검사기 시험 450 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과. 제목 줄 · 질문의 번호와 수 · 파일 목록도 다시 재어 위와 같다.

### 묶음 07 의 출처 대조

고친 것을 새로 받은 출처 원문과 실행으로 다시 견주었다(SSH 는 로컬에 띄운 OpenSSH 9.6 서버에 paramiko 5.1.0 으로 붙였다). 다음 다섯 자리를 바로잡았고, 위 표도 고친 뒤의 내용이다.

- `07-ssh-remote` 2-summary:276 — 인증에 실패한 연결이 「`close()` 를 직접 부를 때까지」 남는다는 말은 지나쳤다. 서버가 로그인 대기 시간을 넘겨 먼저 끊기도 한다.
- `07-ssh-remote` 2-summary:361 — 확인하지 못했다고 남긴 `get_pty=True` 를 의사 터미널을 만드는 서버로 돌려 확인했다.
- `08-dns-lookup` 2-summary:366 — `expiration` 은 A 레코드의 TTL 만이 아니라 거쳐 온 CNAME 의 TTL 까지 견준 최솟값으로 셈한다.
- `19-pydantic-basics` 2-summary:346 — frozen 모델은 대입뿐 아니라 속성을 지우는 것도 막는다.
- `19-pydantic-basics` 2-summary:435 — 엄격 모드가 「타입이 정확히 맞을 때만」 받는 것은 아니다. `float` 필드는 정수를 받는다.

### 다음 묶음이 알아야 할 것

- 「실행하지 않음 — 외부 라이브러리가 있어야 도는 예제다」라는 머리가 사실과 다른 주제가 있다(07 은 `paramiko` 없이 끝까지 돈다 — import 가 부르지 않는 함수 안에 있다). 머리는 `metadata.md` · `playground/README.md` 의 수와 묶여 있어 고치지 않고 제안으로 남겼다. 다음 주제도 먼저 돌려 본다.
- 시스템 Python 3.12 에 깔린 것과 안 깔린 것을 먼저 본다 — `paramiko` 는 있고 `psutil` · `pydantic` 은 없다. 「없는 환경」은 따로 받은 3.14 로 확인한다.
- 「기본값이 제약을 만족해서 통과한다」 꼴의 풀이는 의심한다 — Pydantic 은 기본값을 검증하지 않는다. 같은 꼴이 `python-oop` 의 다른 Pydantic · dataclass 주제에 있을 수 있다.
- 문서의 말과 지금 판의 동작이 어긋나는 곳은 둘 다 적는다 — psutil 문서는 첫 `cpu_percent()` 가 `0.0` 이라 하지만 7.2.2 에서는 다른 값도 나왔다.
- 운영체제마다 다른 값(오류 번호 · 시그널 번호 · `ru_maxrss` 의 단위)은 리눅스 매뉴얼과 XNU 저장소의 매뉴얼 · 헤더로 양쪽을 댈 수 있다. Windows 쪽은 돌릴 길이 없어 표시를 남긴다.
- 다른 영역에 알릴 것: `shell=True` 와 셸 인젝션 · `shlex.quote` 가 POSIX 셸에서만 보장된다는 것은 `cs/security` 의 명령 주입 글과 닿는다. 「`SIGPIPE` 를 받으려면 부모가 파이프의 읽는 끝을 닫아야 한다」 · 파이프에 이어진 표준 출력의 덩어리 버퍼링은 `cs/os` 의 파이프 · 시그널 글과 닿는다(그 글들은 대조하지 않았다).

## 묶음 08 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `b7486d64c`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-patterns/` 의 셋(설정 관리 · 테스팅 패턴 · 데이터 검증)과 `python-project-structures/` 의 하나(FastAPI CRUD), `python-security/` 의 하나(hashlib)다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 쉰두 줄을 Python 문서 원문 · 라이브러리 저장소의 문서와 코드 · 규격 문서(RFC 9110 · NIST SP 800-132 · SP 800-63B-4 · OWASP 안내서 · 12-Factor 원문)와 실행으로 확인했다.\
실행 환경: 시스템의 Python 3.12.3(리눅스 x86-64 · OpenSSL 3.0.13). 바깥 라이브러리는 저장소 밖에 지금 판을 받아 돌렸다 — pydantic 2.14.4 · pydantic-settings 2.16.4 · python-dotenv 1.2.5 · pytest 9.2.0 · FastAPI 0.170.8(Starlette 1.11.2 · httpx 0.29.0). FastAPI 는 서버를 띄우지 않고 테스트 클라이언트로 돌렸다. 다섯 주제 모두 `1-question.md` 는 고친 곳이 없고, 정답 코드와 원본 예제의 코드 블록도 고치지 않았다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-patterns/11-config-management

본 것: `2-summary.md` 437줄(고친 뒤 450) · `1-question.md` 218줄 · `3-answer.md` 564줄(고친 뒤 565 — 셋 다 끝까지 읽음). 질문 1 · 4 의 발췌와 「어디서 틀리나 5」의 꼴을 Python 3.12.3 으로 돌렸고, 원본의 `Settings` 예(문자열로만 찍히는 코드)를 pydantic-settings 2.16.4 로 실제 클래스로 만들어 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:117 · 321 ~ 327 · 3-answer:64 ~ 66 | 사실 · 질문정답 | `database: DatabaseConfig = DatabaseConfig()` 로 두면 「모든 `AppConfig` 가 그 한 객체를 같이 쓴다」 → 3.11 부터는 정의할 때 `ValueError` 로 막히고, 같이 쓰이는 것은 3.10 까지와 보통 클래스의 인스턴스일 때라고 | 실행(3.12.3): `ValueError: mutable default <class '__main__.DatabaseConfig'> for field database is not allowed: use default_factory` · 보통 클래스의 인스턴스를 기본값으로 두면 한 인스턴스에서 고친 값이 다른 인스턴스에서 보임 · [CPython `Doc/library/dataclasses.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/dataclasses.rst): "versionchanged:: 3.11 Instead of looking for and disallowing objects of type `list`, `dict`, or `set`, unhashable objects are now not allowed as default values. Unhashability is used to approximate mutability." · 같은 문서: "This is a partial solution, but it does protect against many common errors." | 고침 |
| 2-summary:362 ~ 363 · 380 · 436 | 낡음 | `class Config` 가 예전 방식이라 「알려져 있다 (확인 필요)」 → pydantic 1 의 꼴이고 지금은 경고와 함께 받는다 | 실행(pydantic-settings 2.16.4 · pydantic 2.14.4): 원본의 `Settings` 를 그대로 정의하면 ``PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0.`` · [pydantic 이행 안내서](https://github.com/pydantic/pydantic/blob/main/docs/migration.md): "to specify config on a model, you should set a class attribute called `model_config`" · [pydantic-settings 문서](https://github.com/pydantic/pydantic-settings/blob/main/docs/index.md)의 예가 모두 `model_config = SettingsConfigDict(...)` | 고침(셋) |
| 2-summary:379 | 사실 | `load_dotenv` 의 덮어쓰기 「버전별 차이는 확인 필요」 → README 의 말과 돌린 결과 | [python-dotenv `README.md`](https://github.com/theskumar/python-dotenv/blob/main/README.md): "**Not override** existing environment variables (`override=False`). Pass `override=True` to override existing variables." · 실행(1.2.5): 셸 값이 있을 때 `load_dotenv('.env')` 뒤에도 셸 값, `load_dotenv('.env.local', override=True)` 뒤에는 파일 값 | 고침 |
| 2-summary:437 ~ 438 | 사실 | 불린 변환이 넓다고 「알려져 있다」 → 받는 문자열의 목록과 그 밖의 값은 오류라는 것 | [pydantic `docs/api/standard_library_types.md`](https://github.com/pydantic/pydantic/blob/main/docs/api/standard_library_types.md) Booleans: "A string, which when converted to lowercase is one of `'0'`, `'off'`, `'f'`, `'false'`, `'n'`, `'no'`, `'1'`, `'on'`, `'t'`, `'true'`, `'y'`, `'yes'`." · 실행: `DEBUG=1 · yes · on · TRUE · t · y` → `True`, `0 · no · off` → `False`, `2 · enabled` → `bool_parsing` 오류 | 고침 |
| 2-summary:439 | 사실 | 복합 타입이 JSON 으로 해석된다고 「알려져 있다」 → 문서 · 돌린 결과 | 같은 pydantic-settings 문서: "Complex types like `list`, `set`, `dict`, and sub-models are populated from the environment by treating the environment variable's value as a JSON-encoded string." · "an environment variable whose value is not valid JSON raises a `SettingsError`" · 실행: `ALLOWED_HOSTS='["a","b"]'` → `['a', 'b']`, `a,b` → `SettingsError` | 고침 |
| 2-summary:440 | 사실 | `env_nested_delimiter` 「알려져 있다」 → 돌린 결과 | 실행: `SettingsConfigDict(env_prefix="DB_", env_nested_delimiter="__")` + `DB_SUB__A=3` → `sub=Sub(a=3)` | 고침 |
| 2-summary:441 ~ 442 | 사실 | `SecretStr` 의 `repr` 「알려져 있다」 → 찍히는 글자와 꺼내는 메서드 | [pydantic `types.py`](https://github.com/pydantic/pydantic/blob/main/pydantic/types.py) `SecretStr`: "When the secret value is nonempty, it is displayed as `'**********'` instead of the underlying value in calls to `repr()` and `str()`." · 실행: `secret=SecretStr('**********')`, `.get_secret_value()` 가 원래 값 | 고침 |
| 2-summary:443 ~ 444 | 사실 | 검증 실패의 예외 (확인 필요) → 예외의 부모와 오류 종류 | 실행: `ValidationError` 의 MRO 둘째가 `ValueError` · 환경변수 없이 `Settings()` → `database_url` · `secret_key` 가 `missing` · `PORT=abc` → `int_parsing` · 짧은 `SECRET_KEY` → `string_too_short` | 고침 |
| 2-summary:445 ~ 446 | 사실 | `dataclass` 의 3.11 규칙 「알려져 있다」 → 문서의 변경 기록 | 위 `dataclasses.rst` | 고침 |
| 2-summary:447 ~ 448 | 사실 | `os.environ` 을 고친 것이 보이는 범위 (확인 필요) → 돌린 결과 | 실행: `os.environ['ZZ_T']='1'` 뒤 `subprocess.run(['sh','-c','echo $ZZ_T'])` 가 `1` · [CPython `Doc/library/os.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/os.rst) `putenv`: "Such changes to the environment affect subprocesses started with `os.system`, `popen` or `fork` and `execv`." | 고침 |
| 2-summary:449 ~ 450 | 사실 | (없던 줄) 「12-Factor 원칙」 다섯 가운데 환경별 묶음(원칙 4)과 `.env` · `.env.example` 은 12-Factor 원문에 없다는 것을 더함 — 한 줄 요약이 원문보다 넓었다 | [12-Factor 「III. Config」](https://github.com/heroku/12factor/blob/master/content/en/config.md): "In a twelve-factor app, env vars are granular controls, each fully orthogonal to other env vars. They are never grouped together as "environments", but instead are independently managed for each deploy." · 같은 글에 `.env` 라는 낱말이 없음 | 고침 |
| 3-answer:10 · 50 | 질문정답 | 정답 1 · 4 의 「예상」 → 돌려 확인한 「결과」 | 실행: `true True` · `TRUE True` · `1 False` · `yes False` / `postgresql://old` | 고침 |
| 3-answer 의 정답 코드와 2-summary (4) 의 그림 | 구조 | `class Config:` 꼴의 예가 그대로 남아 있다(코드 블록은 고치지 않았다) — `model_config = SettingsConfigDict(...)` 꼴을 나란히 싣는 안. 원본이 「중첩 설정」이라 부른 `DatabaseSettings` 를 `env_nested_delimiter` 의 예로 바꾸는 안 | 위 실행 | 제안 |

문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 3 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-patterns/13-testing-patterns

본 것: `2-summary.md` 380줄(고친 뒤 390) · `1-question.md` 216줄 · `3-answer.md` 584줄(셋 다 끝까지 읽음). 정답 코드와 원본 예제를 pytest 9.2.0 이 있는 Python 3.12.3 으로 돌렸다(둘 다 exit 0 · `PASSED:` 네 줄 — 두 출력의 차이는 원본의 독스트링 줄 끝 공백 다섯 곳뿐). 문자열로만 찍히는 fixture · parametrize · 스코프 · 마커 예는 실제 테스트 파일로 옮겨 pytest 로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:214 | 사실 | `0.1 + 0.2` 가 `0.3` 과 「같지 않을 수 있다」 → 같지 않다 | 실행: `0.1 + 0.2 != 0.3` 이 참, `0.1 + 0.2 == pytest.approx(0.3)` 이 참 | 고침 |
| 2-summary:292 ~ 293 | 사실 | (없던 줄) `match` 가 정규식이라 생기는 일을 돌린 결과로 | 실행: `match="a.b@x.com"` 이 `"이메일 중복: aXb@xYcom"` 에 걸림 · `match="중복 (alice)"` 가 같은 글자의 메시지에 걸리지 않고 ``Did you mean to `re.escape()` the regex?`` 가 붙음 · [pytest `doc/en/how-to/assert.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/assert.rst): "The `match` parameter is matched with the `re.search` function" | 고침 |
| 2-summary:300 ~ 302 | 사실 | 이 파일을 `python` 으로 돌리는 데모로 읽는 편이 맞다 (확인 필요) → 돌린 결과 | 실행: `pytest testing-patterns.py -v` 와 이름을 `test_example.py` 로 바꾼 것 모두 `collected 0 items` · `no tests ran` · 종료 코드 5, `python testing-patterns.py` 는 종료 코드 0 | 고침 |
| 2-summary:320 | 사실 | `dict` 의 순서 (3.7 이후, 확인 필요) → 문서의 말 | [CPython `Doc/builtins/stdtypes.rst`](https://github.com/python/cpython/blob/3.14/Doc/builtins/stdtypes.rst): "versionchanged:: 3.7 Dictionary order is guaranteed to be insertion order. This behavior was an implementation detail of CPython from 3.6." | 고침 |
| 2-summary:323 | 사실 | IEEE 754 를 「대부분의 구현이 쓴다 (확인 필요)」 → 튜토리얼의 말 | [CPython `Doc/tutorial/floatingpoint.rst`](https://github.com/python/cpython/blob/3.14/Doc/tutorial/floatingpoint.rst): "almost all machines use IEEE 754 binary floating-point arithmetic, and almost all platforms map Python floats to IEEE 754 binary64 "double precision" values" | 고침 |
| 2-summary:376 ~ 377 | 사실 | `spec=` 이 시그니처를 확인하지 않는다 (확인 필요) → 돌린 결과 | 실행: `MagicMock(spec=UserRepository).find_by_email(1, 2, 3, x=4)` 가 오류 없이 지나감 · `create_autospec(UserRepository).find_by_email(1, 2, 3)` → `TypeError: too many positional arguments` | 고침 |
| 2-summary:378 ~ 380 | 사실 | `patch` 의 경로 (확인 필요) → 문서의 말 · 돌린 결과 | [CPython `Doc/library/unittest.mock.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/unittest.mock.rst) 「Where to patch」: "The basic principle is that you patch where an object is *looked up*, which is not necessarily the same place as where it is defined." · 실행: `b.py` 가 `from a import f` 일 때 `patch('a.f')` 안에서 `b.g()` 가 `real`, `patch('b.f')` 안에서 `fake` | 고침 |
| 2-summary:381 ~ 382 | 사실 | `conftest.py` 가 하위 디렉토리에도 보인다 (확인 필요) → 돌린 결과 · 문서 | 실행: 하위 디렉토리의 테스트가 위 `conftest.py` 의 `user_service` 를 받아 통과 · [pytest `doc/en/reference/fixtures.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/reference/fixtures.rst): "each directory can have its own `conftest.py` with its own fixtures, adding on to the ones provided by the `conftest.py` files in parent directories" | 고침 |
| 2-summary:383 | 사실 | `assert_called_once_with(User(...))` (확인 필요) → 돌린 결과 | 실행: 가짜 `add` 에 `assert_called_once_with(User(name="Zed", email="zed@x.com"))` 가 통과 | 고침 |
| 2-summary:384 ~ 385 | 사실 | `-O` 에서 `assert` 가 사라진다 (확인 필요) → 문서의 말 · 돌린 결과. 「아무것도 검사하지 않게 된다」는 넓어서 「`assert` 로 하던 검사」로 한정했다 | [CPython `Doc/reference/simple_stmts.rst`](https://github.com/python/cpython/blob/3.14/Doc/reference/simple_stmts.rst): "The current code generator emits no code for an `assert` statement when optimization is requested at compile time." · 실행: `python -O testing-patterns.py` 도 `PASSED:` 네 줄 | 고침 |
| 2-summary:386 | 사실 | pytest 가 `assert` 를 다시 쓴다 (확인 필요) → 문서 · 돌린 결과 | 같은 `assert.rst`: "Reporting details about a failing assertion is achieved by rewriting assert statements before they are run." · 실행: `assert [1, 2, 3] == [1, 2, 4]` 의 실패에 `At index 2 diff: 3 != 4` | 고침 |
| 2-summary:387 | 사실 | `AsyncMock` (확인 필요) → 문서 · 돌린 결과 | 같은 `unittest.mock.rst`: "An asynchronous version of `MagicMock`. The `AsyncMock` object will behave so the object is recognized as an async function, and the result of a call is an awaitable." · 실행: `asyncio.run(AsyncMock(return_value=3)(1))` 이 `3`, `assert_awaited_once_with(1)` 통과 | 고침 |
| 2-summary:388 | 사실 | 등록하지 않은 마커에 경고가 「날 수 있다 (확인 필요)」 → 난다 | [pytest `doc/en/how-to/mark.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/mark.rst): "Unregistered marks applied with the `@pytest.mark.name_of_the_mark` decorator will always emit a warning" · 실행: `PytestUnknownMarkWarning: Unknown pytest.mark.slow - is this a typo?`, `-m "not slow"` 는 1 deselected | 고침 |
| 2-summary:389 ~ 390 | 사실 | 내장 fixture (확인 필요) → 돌린 결과 · 스코프 `package` 를 더함 | 실행: `tmp_path` · `monkeypatch` 를 받는 테스트 통과 · [pytest `doc/en/how-to/fixtures.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/fixtures.rst): "Possible values for `scope` are: `function`, `class`, `module`, `package` or `session`." | 고침 |
| 3-answer:10 · 21 · 32 · 75 | 질문정답 | 정답 1 · 2 · 3 · 8 의 「예상」 → 돌려 확인한 「결과」 | 실행: `ValueError('name과 email은 필수')` · `result.name == 'Test'` 와 `Expected: find_by_email('test@test.com')` / `Actual: find_by_email('zed@x.com')` · 호출 기록 `create · clear · clear · clear · drop` · 세 경우 가운데 둘째만 실패(`[Alice--WRONG]`) | 고침 |
| 2-summary:5 · 3-answer:568 · 582 | 구조 | 「실행 결과」가 비어 있다 — `pytest` 가 깔린 환경에서 돌린 출력(116줄 · exit 0)을 싣는 안. 머리의 「실행」 칸은 `metadata.md` 와 `playground/README.md` 의 수에 묶여 있어 고치지 않았다 | 위 실행 | 제안 |

정답 6 의 「독립 테스트에서는 예외가 안 난다」도 돌려 보았다(`Failed: DID NOT RAISE ValueError`, `sample_user` 를 함께 받으면 통과하고 `user_service.repo is user_repo` 가 참) — 글이 맞아 고치지 않았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-patterns/20-data-validation

본 것: `2-summary.md` 394줄(고친 뒤 402) · `1-question.md` 236줄 · `3-answer.md` 501줄(고친 뒤 502 — 셋 다 끝까지 읽음). 정답 코드와 원본 예제를 pydantic 2.14.4 · Python 3.12.3 으로 돌렸다(둘 다 종료 코드 1 — `=== Validator ===` 뒤 `sku="prd-001"` 줄에서 `ValidationError`). 입력만 `"PRD-001"` 로 바꾼 사본은 종료 코드 0 으로 끝까지 돌았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:105 ~ 106 · 3-answer:50 ~ 52 | 사실 · 질문정답 | `default_factory=list` 가 「인스턴스끼리 한 리스트를 나눠 쓰지 않게 한다」 → Pydantic 은 `= []` 로 적어도 나눠 쓰지 않는다(깊은 복사). `= []` 를 오류로 막는 것은 `dataclass` 쪽 | [pydantic `docs/concepts/fields.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/fields.md) 「Mutable default values」: "While the same thing can be done in Pydantic, it is not required. In the event that the default value is not hashable, Pydantic will create a deep copy of the default value when creating each instance of the model" · 실행: `tags: list[str] = []` 인 모델 둘 가운데 하나에 값을 넣어도 다른 쪽이 `[]` | 고침 |
| 2-summary:179 | 사실 | frozen 대입의 오류에 종류와 문구를 더함 | 실행: `frozen_instance` · `Instance is frozen` | 고침 |
| 2-summary:214 ~ 218 · 222 ~ 223 | 사실 | JSON Schema 의 꼴 「실제 키 구성은 확인 필요」 → 뽑은 것으로 | 실행: 맨 위 키 `['$defs', 'properties', 'required', 'title', 'type']` · `required` 가 `['name', 'email', 'age']` · `name` 이 `{'maxLength': 50, 'minLength': 2, 'title': 'Name', 'type': 'string'}` · `address` 가 `anyOf` 안의 `$ref` | 고침 |
| 2-summary:301 ~ 303 · 3-answer:23 ~ 26 · 490 | 사실 · 질문정답 | 스크립트가 `Product` 줄에서 「멈춘다고 읽힌다」 · 「(원본에 근거 없음 — 추론)」 → 돌린 결과 | 실행: `pydantic_core._pydantic_core.ValidationError: 1 validation error for Product` · `Value error, SKU는 PRD-로 시작해야 합니다 [type=value_error, input_value='prd-001', input_type=str]` · 종료 코드 1 / 입력을 바꾼 사본은 `Product: Python Book, 30000.0, SKU: PRD-001` · `가격 검증 실패: Value error, 할인가는 정가보다 낮아야 합니다` · `Frozen: Instance is frozen` | 고침 |
| 2-summary:341 | 사실 | 「5~50배」 (확인 필요) → 만든 쪽의 글이 적은 수 | [pydantic.dev 「Pydantic V2 Plan」](https://pydantic.dev/articles/pydantic-v2): "Looking at the pydantic-core benchmarks today, pydantic V2 is between 4x and 50x faster than pydantic V1." · "In general, pydantic V2 is about 17x faster than V1 when validating a model containing a range of common fields." | 고침 |
| 2-summary:341 | 사실 | 「5배」라는 아래 끝의 출처 | [pydantic.dev 「Pydantic v2 Pre Release」](https://pydantic.dev/articles/pydantic-v2-alpha)의 소개 문구(페이지의 `description`): "What’s new in Pydantic v2: 5-50x faster than Pydantic v1 and with substantial architecture improvements" | 고침 |
| 2-summary:342 · 3-answer:10 ~ 13 | 사실 · 질문정답 | `msg` 문구 (확인 필요) · 정답 1 의 「예상」 → 실제 세 줄 | 실행: `('name',): String should have at least 2 characters` · `('email',): String should match pattern '^[\w.-]+@[\w.-]+\.\w+$'` · `('age',): Input should be greater than or equal to 0` | 고침 |
| 2-summary:394 | 사실 | `Optional[int]` 이 필수 (확인 필요) → 문서 · 돌린 결과 | [pydantic 이행 안내서](https://github.com/pydantic/pydantic/blob/main/docs/migration.md): "A field annotated as `typing.Optional[T]` will be required, and will allow for a value of `None`." · 실행: `x: Optional[int]` 만 둔 모델을 인자 없이 만들면 `missing` | 고침 |
| 2-summary:395 | 사실 | `field_validator` 의 기본 모드 (확인 필요) → 문서 · 돌린 결과 | [pydantic `docs/concepts/validators.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/validators.md): "`'after'` is the default mode for the decorator, and can be omitted." · 실행: `int` 칸에 `"5"` → 기본 모드 검증기가 `5`, `mode='before'` 검증기가 `'7'`(문자열)을 받음 | 고침 |
| 2-summary:396 | 사실 | `"Value error, "` 머리말 「알려져 있다」 → 돌린 결과 · 모델 검증기 오류의 `loc` | 실행: 위 출력 · 모델 검증기가 낸 오류의 `loc` 이 `()` | 고침 |
| 2-summary:397 | 사실 | 설정이 중첩 모델로 넘어가지 않는다 (확인 필요) → 문서 · 돌린 결과 | [pydantic `docs/concepts/config.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/config.md) 「Configuration propagation」: "For Pydantic models and dataclasses, configuration will *not* be propagated, each model has its own "configuration boundary"" · 실행: 바깥 모델에 두 설정을 걸어도 중첩 모델의 `street` 는 `'  x  '` 그대로, `''` 도 통과 | 고침 |
| 2-summary:398 | 사실 | `EmailStr` 의 의존 패키지 (확인 필요) → 코드의 오류 문장 | [pydantic `networks.py`](https://github.com/pydantic/pydantic/blob/main/pydantic/networks.py) `import_email_validator`: ``raise ImportError("email-validator is not installed, run `pip install 'pydantic[email]'`")`` | 고침 |
| 2-summary:399 ~ 400 | 사실 | 「`strict=True` 설정으로 이런 변환(정수 → `float`)을 막을 수 있다 (확인 필요)」 → 막지 않는다. 엄격 모드가 막는 것은 `int` 칸의 문자열 같은 변환 | 실행: `ConfigDict(strict=True)` 인 모델의 `price: float` 에 `30000` → `30000.0`, `n: int` 에 `"1"` → `int_type` · 같은 `standard_library_types.md` Floats: "In strict mode, only float values and inputs having a `__float__()` or `__index__()` method are valid." | 고침 |
| 2-summary:401 | 사실 | `model_copy(update=...)` (확인 필요) → 돌린 결과 · 검증되지 않는다는 한정 | 실행: frozen 모델의 `model_copy(update={'host': 'other'})` 가 새 인스턴스, 원래 것은 그대로 · [pydantic `docs/concepts/models.md`](https://github.com/pydantic/pydantic/blob/main/docs/concepts/models.md): "allows models to be duplicated (with optional updates that *aren't* validated), which is particularly useful when working with frozen models" | 고침 |
| 2-summary:402 | 사실 | `model_dump(mode='json')` (확인 필요) → 돌린 결과 | 실행: 기본 `{'role': <R.USER: 'user'>, 'at': datetime.datetime(2026, 1, 2, 3, 4, 5), …}` / `mode='json'` 은 `{'role': 'user', 'at': '2026-01-02T03:04:05', …}` | 고침 |
| 3-answer:36 | 질문정답 | 정답 3 의 「예상」 → 입력을 바꿔 끝까지 돌린 「결과」 | 실행: `model_dump` 의 키 여덟 · `exclude_none` 의 키 일곱(`id` 가 빠짐) | 고침 |
| 정답 코드 · 원본 예제 · 2-summary:5 | 구조 | 정답 코드가 `sku="prd-001"` 줄에서 멈춰 3 ~ 5 단계가 돌지 않는다(원본 그대로라 고치지 않았다) — 입력을 `"PRD-001"` 로 바꾼 판의 출력을 「실행 결과」에 싣는 안. 머리의 「실행」 칸은 `metadata.md` 에 묶여 있다 | 위 실행 | 제안 |

정답 7 · 8 도 돌려 보았다(`discount_price=0.0` · `None` 은 통과, `ImmutableConfig(host="other")` 는 만들어짐) — 글이 맞아 고치지 않았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 5 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-project-structures/01-crud-fastapi

본 것: `2-summary.md` 339줄(고친 뒤 349) · `1-question.md` 176줄 · `3-answer.md` 294줄(셋 다 끝까지 읽음). 정답 코드를 모듈로 불러 FastAPI 0.170.8 의 테스트 클라이언트로 열 질문의 요청을 모두 보냈다(서버는 띄우지 않았다 — `uvicorn.run` 줄은 돌리지 않음).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:112 | 이해 | 「(1)처럼 함수 실행 전에 거절된다」 → 「(2)의 ① 처럼」 — 함수 실행 전의 검증을 적은 자리는 (1)이 아니라 (2)의 ① 이다(가리킴말이 어긋남) | 같은 글 (2)의 「① 본문 검증은 FastAPI 가 함수 실행 **전에** 한다」 | 고침 |
| 2-summary:249 | 사실 | (없던 줄) `ErrorResponse` 가 문서에도 없다는 것을 돌린 결과로 | 실행: `app.openapi()['components']['schemas']` 의 키가 `HTTPValidationError` · `TodoCreate` · `TodoResponse` · `TodoUpdate` · `ValidationError` | 고침 |
| 2-summary:265 | 사실 | 두 시각이 「조금 다를 수 있다」에 돌린 값을 더함 | 실행: 생성 응답의 `created_at` `…29.431741` · `updated_at` `…29.431764` | 고침 |
| 2-summary:335 ~ 337 · 3-answer:68 | 사실 · 질문정답 | 검증 실패의 422 (확인 필요) → 실제 본문 · `loc` 의 첫 칸 · `detail` 의 두 꼴 | 실행: `GET /todos?limit=500` → 422 · `{"detail":[{"type":"less_than_equal","loc":["query","limit"],"msg":"Input should be less than or equal to 100","input":"500","ctx":{"le":100}}]}` · 빈 본문 `POST` → `["body","title"]` `missing` · `GET /todos/abc` → `["path","todo_id"]` `int_parsing` · 404 는 `{"detail":"Todo #7 not found"}` | 고침 |
| 2-summary:338 ~ 339 | 사실 | `def` 라우트가 스레드풀에서 돈다 (확인 필요) → 문서의 말 | [FastAPI `docs/en/docs/async.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/async.md): "When you declare a *path operation function* with normal `def` instead of `async def`, it is run in an external threadpool that is then awaited, instead of being called directly (as it would block the server)." | 고침 |
| 2-summary:339 ~ 340 | 사실 | 전역 `db` · `id_counter` 의 경쟁 조건 | 실행(httpx 의 ASGI 전송으로 같은 제목의 `POST` 여덟을 한꺼번에, 서른 번): 항목 20만 개 · 기본 전환 간격에서 240 요청 가운데 63 이 `RuntimeError: dictionary changed size during iteration` · 전환 간격 10마이크로초(항목 20개)에서 같은 제목의 201 이 둘 이상인 회가 셋. 같은 id 가 두 번 나오는 것은 보지 못했다 | 고침 |
| 2-summary:341 ~ 342 | 사실 | `exclude_unset=True` 가 「흔히 쓰인다 (확인 필요)」 → 문서가 권하는 방식 · 돌린 결과 | [FastAPI `docs/en/docs/tutorial/body-updates.md`](https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/body-updates.md): "If you want to receive partial updates, it's very useful to use the parameter `exclude_unset` in Pydantic's model's `.model_dump()`." · 실행: `{}` → `{}`, `{"title": null}` → `{'title': None}`, `{"done": true}` → `{'done': True}` | 고침 |
| 2-summary:343 | 사실 | `ErrorResponse` 를 잇는 방법 (확인 필요) → 돌린 결과 | 실행: `@app.exception_handler(HTTPException)` + `JSONResponse` 로 404 본문이 `{'detail': 'no', 'error_code': 'E404'}` · `responses={404: {'model': ErrorResponse}}` 를 준 라우트의 문서 404 응답이 `#/components/schemas/ErrorResponse` 를 가리킴 | 고침 |
| 2-summary:344 ~ 346 | 사실 | 미뤄진 주석과 함수 안 스키마 「찾지 못할 수 있다 (확인 필요)」 → 돌린 결과 | 실행: `from __future__ import annotations` 가 있는 모듈에서 함수 안에 만든 스키마를 본문 타입으로 쓰면 요청이 422(`"loc":["query","body"]`), `app.openapi()` 가 `PydanticUserError`(「is not fully defined」) · 그 import 를 빼면 200 과 바른 `requestBody` | 고침 |
| 2-summary:347 ~ 348 | 사실 | 204 에 본문이 없어야 한다 (확인 필요) → 규격의 말 · 돌린 결과 | [RFC 9110 §15.3.5](https://www.rfc-editor.org/rfc/rfc9110.txt): "A 204 response is terminated by the end of the header section; it cannot contain content or trailers." · 실행: `status_code=204` 인 라우트가 `{'x': 1}` 을 돌려줘도 응답 본문이 `''` | 고침 |
| 2-summary:349 | 사실 | `Location` 헤더가 「REST 관례다 (확인 필요)」 → 규격의 말 | 같은 RFC 9110 §15.3.2: "The primary resource created by the request is identified by either a Location header field in the response or, if no Location header field is received, by the target URI." · 실행: 이 항목의 `POST /todos` 응답 헤더에 `Location` 없음 | 고침 |
| 3-answer:10 · 21 · 31 · 41 | 질문정답 | 정답 1 · 2 · 3 · 4 의 「예상」 → 돌려 확인한 「결과」 | 실행: `done=true&skip=1&limit=1` → `[4]` · 둘째 `POST` 가 409 `{"detail":"Todo '장보기' already exists"}` · 셋째 `POST` 의 `id` 가 3 · `PATCH {"done": true}` 앞뒤로 `done` 과 `updated_at` 만 다름 | 고침 |
| 2-summary:5 · 3-answer:278 · 292 | 구조 | 「실행 결과」가 비어 있다 — 테스트 클라이언트로 보낸 요청과 응답 몇 줄을 싣는 안. 머리의 「실행」 칸은 `metadata.md` 에 묶여 있어 고치지 않았다 | 위 실행 | 제안 |

정답 9 의 「(Repository 의 구체 꼴은 원본에 근거 없음 — 추론)」은 원본에 없는 설계를 말하는 줄이라 표시를 그대로 두었다.\
정답 8 · 10 도 돌려 보았다(다른 항목의 제목으로 `PATCH` 해도 200 · `{"title": null}` 과 `{}` 는 `updated_at` 만 바뀜 · `{"title": ""}` 는 422 · 404 본문에 `error_code` 없음) — 글이 맞아 고치지 않았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 5 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-security/01-hashlib-basics

본 것: `2-summary.md` 378줄(고친 뒤 390) · `1-question.md` 220줄 · `3-answer.md` 304줄(셋 다 끝까지 읽음). 정답 코드를 Python 3.12.3 으로 두 번 돌렸다(exit 0 — 두 출력에서 다른 줄은 솔트 · 솔트 해시 · PBKDF2 솔트 · 키 넷뿐).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:312 ~ 317 · 331 | 사실 | 「60만 회 반복이 2024 NIST 가이드」라는 원본의 주장이 「출처 불분명 (확인 필요)」 → 600,000 은 OWASP 의 수이고 NIST 의 두 문서가 적은 것은 다르다 | [OWASP Password Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md): "PBKDF2-HMAC-SHA256: 600,000 iterations (recommended)" · [NIST SP 800-132](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-132.pdf) §5.2: "A minimum iteration count of 1,000 is recommended. For especially critical keys, or for very powerful systems or systems where user-perceived performance is not critical, an iteration count of 10,000,000 may be appropriate." · [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html): "The chosen cost factor SHOULD be as high as practical without negatively impacting verifier performance." — 이 문서에 600,000 이라는 수가 없음 | 고침 |
| 2-summary:306 ~ 307 | 사실 | (없던 줄) 원본 끝 `# 출력:` 주석의 값이 맞는지 · 돌릴 때마다 달라지는 줄 | 실행: SHA-256 `dffd6021…986f` · MD5 `65a8e27d8879283831b664bd8b7f0ad4` 가 주석과 같음 · SHA-512 는 주석이 앞 64글자, 실제 출력은 앞 40글자와 `(128자)` | 고침 |
| 2-summary:326 ~ 327 | 사실 | `algorithms_guaranteed` 의 보장을 「원본 주석이 적음」 · 그 밖의 알고리즘 (확인 필요) → 문서의 말 | [CPython `Doc/library/hashlib.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/hashlib.rst): "A set containing the names of the hash algorithms guaranteed to be supported by this module on all platforms." · "Additional algorithms may also be available if your Python distribution's `hashlib` was linked against a build of OpenSSL that provides others. Others *are not guaranteed available* on all installations and will only be accessible by name via `new`." | 고침 |
| 2-summary:379 | 사실 | `hmac.compare_digest` 권고 (확인 필요) → 문서의 말 | [CPython `Doc/library/hmac.rst`](https://github.com/python/cpython/blob/3.14/Doc/library/hmac.rst): "it is recommended to use the `compare_digest` function instead of the `==` operator to reduce the vulnerability to timing attacks" | 고침 |
| 2-summary:381 ~ 382 | 사실 | `algorithms_available` (확인 필요) → 문서 · 돌린 결과 | 같은 `hashlib.rst`: "`algorithms_guaranteed` will always be a subset." · 실행(3.12.3 · OpenSSL 3.0.13): 14개와 19개 — 더 있는 것 `md5-sha1` · `ripemd160` · `sha512_224` · `sha512_256` · `sm3` · `hashlib.sm3` 은 `AttributeError`, `hashlib.new('sm3', …)` 는 됨 | 고침 |
| 2-summary:383 | 사실 | `file_digest` 가 3.11 부터 (확인 필요) → 문서 · 돌린 결과 | 같은 문서 `file_digest`: "versionadded:: 3.11" · "*fileobj* must be a file-like object opened for reading in binary mode." · 실행: `file_digest(io.BytesIO(b"Hello, World!"), "sha256")` 의 값이 `sha256(b"Hello, World!")` 과 같음 | 고침 |
| 2-summary:384 | 사실 | `usedforsecurity` 가 3.9 부터 (확인 필요) → 문서의 말 | 같은 문서: "versionchanged:: 3.9 All hashlib constructors take a keyword-only argument *usedforsecurity* with default value `True`. A false value allows the use of insecure and blocked hashing algorithms in restricted environments." | 고침 |
| 2-summary:385 ~ 390 | 사실 | `scrypt` 가 빌드 환경에 따라 없을 수 있다 (확인 필요) → 코드의 꼴 · `pbkdf2_hmac` 도 OpenSSL 빌드에만 있다는 것 · 파이썬 문서의 반복 횟수 안내 · 잰 시간 · OWASP 가 먼저 권하는 것을 더함 | [CPython `Lib/hashlib.py`](https://github.com/python/cpython/blob/3.14/Lib/hashlib.py): `try: from _hashlib import scrypt … except ImportError: pass`(주석 "OpenSSL's scrypt requires OpenSSL 1.1+") · 같은 `hashlib.rst` `pbkdf2_hmac`: "As of 2022, hundreds of thousands of iterations of SHA-256 are suggested." · "versionchanged:: 3.12 Function now only available when Python is built with OpenSSL. The slow pure Python implementation has been removed." · 실행: PBKDF2-HMAC-SHA256 600,000회가 0.15 ~ 0.17초, 솔트 + SHA-256 한 번이 약 0.49마이크로초 · 같은 OWASP 안내서: "Use Argon2id …" · "If Argon2id is not available, use scrypt …" · "If FIPS-140 compliance is required, use PBKDF2 with a work factor of 600,000 or more" | 고침 |
| 3-answer:10 · 20 · 33 · 39 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 · 솔트가 겹칠 가능성 「(원본에 근거 없음 — 추론)」 → 32바이트가 256비트라는 셈으로 | 실행: `True` / `64` · `128` · `64` / `False` · `True` | 고침 |
| 3-answer 의 정답 코드 | 구조 | 정답 코드의 독스트링 「(NIST 권장)」과 주석 「60만 회 반복 (2024 NIST 가이드)」가 사실과 다르다(코드 블록은 고치지 않았다) — 주석을 「OWASP 안내서의 수」로 고친 판을 나란히 싣는 안 | 위 출처 | 제안 |

정답 8 의 「반복 횟수가 다르면 키가 달라진다」도 돌려 보았다(1,000회와 1,001회의 키가 다름) — 글이 맞아 고치지 않았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 08 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험 450 · 동기화 시험 35 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(28 · 29 · 32 · 25 · 25)와 `3-answer.md` 의 `### N.` 수(10 · 10 · 10 · 10 · 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 12 · 13 · 16 · 8 · 9 줄을 고치거나 지웠고 25 · 23 · 24 · 17 · 21 줄이 들어왔다 — 모두 사실을 확정한 줄이고 다듬기는 없다.
- 커밋: 주제마다 하나씩.

### 묶음 08 의 출처 대조

고친 것을 새로 받은 출처 원문과 실행으로 다시 견주었다(위와 같은 판의 라이브러리를 따로 받아 돌렸다). 다음 자리를 바로잡았고, 위 표도 고친 뒤의 내용이다.

- `11-config-management` 2-summary:117 — 「`default_factory` 말고 다른 길이 없다」는 지나쳤다. `DatabaseConfig` 를 `frozen=True` 로 두거나 `__post_init__` 에서 만들어도 돈다.
- `11-config-management` 2-summary:450 — 12-Factor 원문이 말하는 것이 「~ 까지다」는 좁았다. 원문은 저장소에 넣지 않는 설정 파일도 다룬다("This is a huge improvement over using constants which are checked into the code repo, but still has weaknesses").
- `13-testing-patterns` 2-summary:311 · 3-answer:92 — `0.1 + 0.2` 가 `0.3` 과 「같지 않을 수 있다」가 두 자리에 남아 고친 2-summary:214 와 어긋났다.
- `13-testing-patterns` 2-summary:382 · 388 — 이름이 같은 fixture 는 더해지지 않고 아래쪽 것이 쓰인다는 것, `--strict-markers` 에서는 경고가 아니라 오류라는 것을 더했다.
- `20-data-validation` 2-summary:106 — 함수 인자에는 `default_factory` 가 없다. `dataclass` 만 남겼다.
- `20-data-validation` 2-summary:341 — 「5배」의 출처가 있었다(위 표).
- `20-data-validation` 3-answer:39 — 「멈춘다면」을 돌려 확인한 결과에 맞췄다.
- `01-crud-fastapi` 2-summary:336 ~ 337 — 본문이 아예 없으면 `loc` 이 `["body"]` 다. `title` 의 경우로 한정했다. `HTTPException` 의 `detail` 이 문자열인 것도 이 코드의 경우로 한정했다.
- `01-crud-fastapi` 2-summary:339 ~ 340 — 확인하지 못했다고 남긴 경쟁 조건을 돌려 확인했다(위 표).
- `01-hashlib-basics` 2-summary:331 · 387 — 「NIST 문서에는 그 수가 없다」를 열어 본 두 문서로, `pbkdf2_hmac` 이 OpenSSL 빌드에만 있다는 것을 3.12 부터로 한정했다.

### 다음 묶음이 알아야 할 것

- 「~ 라고 알려져 있다 (확인 필요)」 가운데 틀린 것이 섞여 있다 — 이 묶음에서는 `strict=True` 가 정수 → `float` 변환을 막는다는 줄, 60만 회가 NIST 의 수라는 원본 주석, 가변 기본값이 Pydantic 모델에서도 나눠 쓰인다는 풀이가 그랬다. 표시를 떼기 전에 반드시 돌려 본다.
- 「기본값으로 객체 하나를 두면 인스턴스끼리 나눠 쓴다」 꼴의 풀이는 셋으로 갈린다 — 함수 인자와 보통 클래스 속성은 나눠 쓰고, `dataclass` 는 3.11 부터 정의할 때 `ValueError` 로 막고, Pydantic 모델은 깊은 복사를 한다. 같은 꼴이 `python-oop` 의 dataclass 주제에 있을 수 있다.
- 원본이 「~ 원칙」 · 「~ 권장」으로 이름을 빌려 적은 목록은 그 원문을 연다 — 「12-Factor 원칙」 다섯 가운데 둘은 원문에 없고 하나는 원문과 반대였고, 「NIST 권장」의 수는 OWASP 의 것이었다.
- 문자열로만 찍히는 예제 코드(pytest · pydantic-settings 의 예)는 실제 파일로 옮겨 돌려야 확인된다 — 정답 코드를 돌리는 것만으로는 그 문자열 안의 코드가 도는지 알 수 없다.
- 시스템 Python 3.12 에 `pip` 가 없다 — `pip` 의 wheel 을 받아 `python3 pip.whl/pip install --target <자리>` 로 저장소 밖에 깔고 `PYTHONPATH` 로 잇는다.
- 다른 영역에 알릴 것: PBKDF2 의 반복 횟수 600,000 을 NIST 의 수로 적은 글이 `cs/security` 의 비밀번호 저장 글이나 `playground/python/python-security` 의 다른 주제(`bcrypt-password` 계열)에 있을 수 있다 — OWASP 안내서의 수다. Pydantic 의 `class Config` · 엄격 모드 · 가변 기본값은 `python-oop/19-pydantic-basics`(묶음 07)와 같은 사실이라 두 글의 말이 어긋나지 않는지 대조 워커가 함께 본다.

## 묶음 09 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `eb45e46d9`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-security/` 의 다섯(secrets · Fernet · RSA · SSL/TLS · 입력 검증)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 쉰일곱 자리를 Python 문서와 코드(3.14 가지) · `cryptography` 저장소의 문서와 코드 · Fernet 명세 · RFC 8017 · RFC 8996 · RFC 8446 · NIST SP 800-57 Part 1 Rev. 5 · FIPS 186-5 · OWASP 안내서 · SQLite 문서 · 드라이버와 템플릿 엔진의 저장소와 실행으로 확인했다. 다섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64 · OpenSSL 3.0.13 · SQLite 3.45.1). 바깥 라이브러리는 저장소 밖에 지금 판을 받아 돌렸다 — cryptography 51.0.1 · requests 2.34.2 · certifi 2026.11.20. 08 의 TLS 연결은 실제 서버(`www.google.com` · `httpbin.org` · badssl.com 의 시험 서버)에 붙어 확인했다. 04 · 06 · 07 · 08 의 정답 코드는 처음부터 끝까지 돌려 `exit 0` 을 보았다(글의 「실행하지 않음」 기록 줄은 그때의 기록이라 고치지 않았다). 다섯 주제 모두 `1-question.md` 는 고친 곳이 없고, 정답 코드와 원본 예제의 코드 블록도 고치지 않았다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-security/04-secrets-module

본 것: `2-summary.md` 295줄(고친 뒤 301) · `1-question.md` 190줄 · `3-answer.md` 288줄(셋 다 끝까지 읽음). 질문 1 · 2 · 3 의 발췌와 정답 코드 전체를 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:89 | 사실 | (없음) → `randbelow` 가 치우치지 않는 까닭: 필요한 비트 수만큼 뽑아 n 이상이면 버리고 다시 뽑는다 | [CPython `Lib/random.py`](https://github.com/python/cpython/blob/3.14/Lib/random.py) `_randbelow_with_getrandbits`: `k = n.bit_length()` · `r = self.getrandbits(k)` · `while r >= n: r = self.getrandbits(k)` · [`Lib/secrets.py`](https://github.com/python/cpython/blob/3.14/Lib/secrets.py): `return _sysrand._randbelow(exclusive_upper_bound)` | 고침 |
| 2-summary:110 · 3-answer:69 | 사실 | 끼워 넣어 고치면 무늬가 생긴다 「(원본에 근거 없음 — 추론)」 → 셈: 숫자가 없을 확률 (84/94)¹⁶ ≈ 0.165, 첫 자리를 숫자로 고치면 그 자리가 숫자일 확률 0.106 → 약 0.27 | 셈(10/94 + (84/94)¹⁶ = 0.2717) | 고침 |
| 2-summary:149 · 3-answer:53 | 사실 | 「출력 624개」 → 32비트 출력을 잇달아 본 경우의 수라는 한정 · 일부 비트만 드러나면 더 든다 | 실행: `getrandbits(32)` 624개에서 상태를 되살려 만든 생성기가 다음 다섯 값을 그대로 냄 | 고침 |
| 2-summary:150 | 사실 | (없음) → 파이썬 문서의 경고 | [`random` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/random.rst): "The pseudo-random generators of this module should not be used for security purposes. For security or cryptographic uses, see the secrets module." | 고침 |
| 2-summary:211 | 사실 | (없음) → 128비트가 곧 뚫린다는 뜻은 아니다 — OWASP 의 수 | [OWASP 세션 관리 안내서](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Session_Management_Cheat_Sheet.md): "Session identifiers must have at least `64 bits` of entropy" · "use a … CSPRNG with a size of at least 128 bits" | 고침 |
| 2-summary:243 | 사실 | 난수원 (확인 필요) → 문서의 차례 | [`os` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/os.rst) `urandom`: "random bytes from an OS-specific randomness source" · "On Linux, if the `getrandom()` syscall is available, it is used in blocking mode" · "If none of these functions can be used, random bytes are read from the `/dev/urandom` device" · "On Windows, it will use `BCryptGenRandom()`." | 고침 |
| 2-summary:246 · 3-answer:63 | 사실 | 길이가 다를 때 「단정할 수 없다 (확인 필요)」 → 문서의 주의: 타입과 길이는 드러날 수 있고 값은 아니다 | [`hmac` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/hmac.rst) `compare_digest`: "designed to prevent timing analysis by avoiding content-based short circuiting behaviour" · "If *a* and *b* are of different lengths, or if an error occurs, a timing attack could theoretically reveal information about the types and lengths of *a* and *b*—but not their values." | 고침 |
| 2-summary:248 | 사실 | (없음) → 32바이트 권장의 문서 근거 | [`secrets` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/secrets.rst): "As of 2015, it is believed that 32 bytes (256 bits) of randomness is sufficient for the typical use-case expected for the secrets module." | 고침 |
| 2-summary:255 | 이해 | 「`token_hex` 를 URL 인코딩 없이 쓸 이유도 없지만, `+` `/` 가 섞이는 일반 Base64」(뜻이 통하지 않는 칸) → 「`+` `/` 가 섞이는 일반 Base64 (`token_hex` 는 16진수 글자뿐이라 URL 에 그대로 넣어도 된다)」 | 「쓰지 말 것」 칸의 글이 깨져 있었다 | 고침 |
| 2-summary:235 · 276 | 이해 | 목록 바로 뒤에 붙은 문단 · 제목 앞의 빈 줄 없음 → 빈 줄 | 목록의 마지막 항목에 다음 문단이 이어 붙어 그려진다 | 고침 |
| 2-summary:295 | 낡음 | 기본값은 「버전에 따라 바뀔 수 있다 (확인 필요)」 → 지금 32 · 문서: 유지보수 릴리스에서도 바뀔 수 있다 | 같은 `secrets` 문서 `DEFAULT_ENTROPY`: "The exact value is subject to change at any time, including during maintenance releases." · `secrets.py`: `DEFAULT_ENTROPY = 32` · 실행: 인자 없는 세 함수가 32바이트 · 64자 · 43자 | 고침 |
| 2-summary:296 | 사실 | `SystemRandom` 위 (확인 필요) → 코드의 꼴 | `secrets.py`: `_sysrand = SystemRandom()` · `choice = _sysrand.choice` · `return _sysrand.randbytes(nbytes)` · `random` 문서: `SystemRandom` 은 "uses the system function os.urandom()" | 고침 |
| 2-summary:297 | 사실 | ASCII 아닌 `str` 은 「거부될 수 있다 (확인 필요)」 → `TypeError` | 같은 `hmac` 문서: "must both be of the same type: either str (ASCII only …), or a bytes-like object" · 실행: `compare_digest("é", "é")` → `TypeError: comparing strings with non-ASCII characters is not supported` · `str` 과 `bytes` 를 섞어도 `TypeError` | 고침 |
| 2-summary:298 | 사실 | 빈 시퀀스에 예외 (확인 필요) → `IndexError` | `random.py` `choice`: `raise IndexError('Cannot choose from an empty sequence')` · 실행 | 고침 |
| 2-summary:299 | 사실 | 「길이 16 에서는 대개 몇 번 안에 (확인 필요)」 → 셈과 잰 값 | 포함 · 배제로 셈한 통과 확률 0.823(16) · 0.461(8) · 0.067(4) · 2만 번씩 돌린 평균 1.22 · 2.18 · 14.84 번 | 고침 |
| 2-summary:300 ~ 301 | 사실 | 다시 내보낸 것 (확인 필요) → 코드 · `token_urlsafe` 의 글자 수 | `secrets.py`: `from hmac import compare_digest` · `base64.urlsafe_b64encode(tok).rstrip(b'=')` · 문서: "On average each byte results in approximately 1.3 characters." · 실행: 16 → 22 · 31 → 42 · 32 → 43 · 33 → 44 · 48 → 64 | 고침 |
| 3-answer:10 · 24 · 39 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: `32 64 32` / `43 64`(`+` `/` `=` 는 토큰 2만 개에서 한 번도 안 나옴) / `000042 6` | 고침 |

`0~255 % 10` 의 치우침(0 ~ 5 가 26번, 6 ~ 9 가 25번)도 세어 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 6 · 낡음 1 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### python-security/06-fernet-encryption

본 것: `2-summary.md` 302줄(고친 뒤 306) · `1-question.md` 212줄 · `3-answer.md` 313줄(셋 다 끝까지 읽음). 질문 1 · 2 · 3 의 발췌와 정답 코드 전체를 cryptography 51.0.1 로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:107 · 268 · 3-answer:34 · 55 | 사실 | 「`decrypt` 는 먼저 HMAC 을 검사한다」 · 「HMAC 부터 본다」 → 「풀기 전에 HMAC 을 검사한다」 + 명세의 일곱 단계(HMAC 앞에 Base64 · 버전 · `ttl` 검사) | [Fernet 명세](https://github.com/fernet/spec/blob/master/Spec.md) Verifying: "1. base64url decode the token. 2. Ensure the first byte of the token is 0x80. 3. If the user has specified a maximum age … ensure the recorded timestamp is not too far in the past. 4. Recompute the HMAC … 5. Ensure the recomputed HMAC matches … 6. Decrypt … 7. Unpad" · [라이브러리 코드](https://github.com/pyca/cryptography/blob/main/src/rust/src/fernet.rs) `decrypt_data`: `is_valid_at` 검사가 `verify_signature` 앞 · 실행: 토큰이 아닌 바이트 · 한 바이트 바꾼 토큰 모두 `InvalidToken` | 고침 |
| 2-summary:82 | 사실 | (없음) → `str` 을 넘기면 `TypeError` | 실행 · [문서](https://github.com/pyca/cryptography/blob/main/docs/fernet.rst): "raises TypeError: … if `data` is not bytes-like" | 고침 |
| 2-summary:128 | 사실 | (없음) → 만료의 조건 「발급 시각 + `ttl` < 지금」 | 같은 코드 `is_valid_at`: `!(ts + ttl < now \|\| now + skew < ts)` | 고침 |
| 2-summary:224 | 사실 | `InvalidToken` 을 직접 잡는다 「(원본에 근거 없음 — 추론)」 → 들여오는 꼴 | 같은 문서의 `cryptography.fernet.InvalidToken` · 실행 | 고침 |
| 2-summary:240 ~ 242 | 사실 | 44글자 「(추론)」 · 「32가 아닐 것이다」 → 돌린 값 44 | 실행: `len(key)` 44 · Base64 를 푼 바이트 32 · 정답 코드의 출력 `키 길이: 44 bytes` | 고침 |
| 2-summary:300 | 사실 | 타임스탬프가 평문 (확인 필요) → 명세와 문서 | 명세: "Version ‖ Timestamp ‖ IV ‖ Ciphertext ‖ HMAC" · "Timestamp, 64 bits" · 문서: "The encrypted message contains the current time when it was generated in *plaintext*, the time a message was created will therefore be visible to a possible attacker." · 실행: 푼 토큰의 첫 바이트 다음 8바이트 = `extract_timestamp` 의 값 | 고침 |
| 2-summary:301 | 사실 | 곧바로 `ttl=0` 이면 「통과할 수도 있다 (확인 필요)」 → 2,000번 가운데 2,000번 통과 · 초가 넘어가는 순간은 예외라는 한정 | 실행 · 위 조건식 | 고침 |
| 2-summary:302 | 사실 | (없음) → 60초 넘게 앞선 시각의 토큰도 거부 | 같은 코드: `const MAX_CLOCK_SKEW: i64 = 60;` · 실행: 120초 뒤 시각으로 만든 토큰이 `ttl=1000` 에서 `InvalidToken`, `ttl` 없이는 풀림 | 고침 |
| 2-summary:303 | 사실 | `rotate` 가 타임스탬프를 이어받는다고 「알려져 있다 (확인 필요)」 → 문서 · 실행 | 문서 `rotate`: "This preserves the timestamp that was originally saved with the token." · 실행: 옛 시각의 토큰을 `rotate` 한 뒤 `extract_timestamp` 가 같은 값 · `ttl=60` 에서 `InvalidToken` | 고침 |
| 2-summary:304 | 낡음 | `os.urandom` 으로 만든다 (확인 필요) → 50.x 까지는 `os.urandom(32)`, 51.0.0 부터 OpenSSL 의 난수 함수 | 시스템에 깔린 41.0.7 의 `fernet.py`: `return base64.urlsafe_b64encode(os.urandom(32))` · 저장소의 `src/rust/src/fernet.rs`(태그 51.0.0 부터 있고 50.0.0 에는 없다): `cryptography_openssl::rand::rand_bytes(&mut key)?` | 고침 |
| 2-summary:305 | 사실 | 큰 파일에 맞지 않는다 (확인 필요) → 문서의 「한계」 절 | 문서 Limitations: "Fernet is ideal for encrypting data that easily fits in memory. As a design feature it does not expose unauthenticated bytes. This means that the complete message contents must be available in memory, making Fernet generally unsuitable for very large files at this time." | 고침 |
| 2-summary:306 | 사실 | 앞 16바이트가 서명 키 (확인 필요) → 명세 · 실행 | 명세: "Signing-key ‖ Encryption-key" · 코드: `let (signing_key, encryption_key) = key.split_at(KEY_LEN / 2);` · 실행: 키 앞 16바이트로 계산한 HMAC-SHA256 이 토큰 끝 32바이트와 같고 뒤 16바이트로는 다름 | 고침 |
| 3-answer:10 · 26 · 41 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: `False` · `True` / `InvalidToken` / 마지막 줄에서 `InvalidToken` | 고침 |
| 3-answer:20 | 질문정답 | (없음) → 같은 초에 만들어 타임스탬프가 같아도 IV 가 다르다 | 정답이 든 두 까닭(IV · 타임스탬프) 가운데 타임스탬프는 같은 초면 같다 | 고침 |
| 2-summary 「동작 방식 (3)」의 제목 | 구조 | 제목 「복호화 — HMAC 검사부터」는 `ttl` 을 준 경우의 차례와 어긋난다 — 「복호화 — 풀기 전에 검사부터」 쯤으로 바꾸는 안 | 위 명세의 차례 | 제안 |

정답 코드의 주석 「토큰 = 0x80(버전) + 8바이트 타임스탬프 + 16바이트 IV + 암호문 + 32바이트 HMAC」은 명세와 맞다. 본보기 평문(46바이트)의 토큰이 140바이트인 것도 돌려 보았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 6 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-security/07-rsa-encryption

본 것: `2-summary.md` 346줄(고친 뒤 348) · `1-question.md` 196줄 · `3-answer.md` 324줄(셋 다 끝까지 읽음). 질문 1 · 2 · 3 의 발췌와 정답 코드 전체를 cryptography 51.0.1 로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:266 · 281 | 사실 | 「2048비트: NIST 최소 권장 (~2030년까지)」 (확인 필요 · 두 자리) → SP 800-57 Part 1 Rev. 5 의 표 2 · 표 4 | [NIST SP 800-57 Part 1 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf) 표 2: 보안 강도 112 ↔ `k = 2048`, 128 ↔ `k = 3072` · 표 4 "Security strength time frames": 112 는 "Through 2030" Acceptable, "2031 and Beyond" 는 Applying protection Disallowed · Processing Legacy use | 고침 |
| 2-summary:267 | 사실 | 「성능 저하 ~5배」 (확인 필요) → 연산마다 잰 값 | 실행(이 기계): 서명 0.558 → 3.994밀리초 · 복호화 0.582 → 4.094밀리초(약 7배) · 검증 0.0242 → 0.0721밀리초 · 암호화 0.0231 → 0.0699밀리초(약 3배) · 키 만들기 0.04 → 0.39초 | 고침 |
| 2-summary:276 | 사실 | `BestAvailableEncryption` 의 방식 (확인 필요) → 문서의 말 · 열어 본 값 | [문서](https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/serialization.rst): "This is a curated encryption choice and the algorithm may change over time. The encryption algorithm may vary based on which version of OpenSSL the library is compiled against." · 실행: 만든 PEM 을 `openssl asn1parse` 로 보면 PBES2 · PBKDF2 · hmacWithSHA256 · aes-256-cbc | 고침 |
| 2-summary:280 | 사실 | 65537 「수학이 다른 값을 막지는 않는다」 → 이 라이브러리는 막는다는 것을 더함 | [코드](https://github.com/pyca/cryptography/blob/main/src/cryptography/hazmat/primitives/asymmetric/rsa.py) `_verify_rsa_parameters`: "public_exponent must be either 3 (for legacy compatibility) or 65537" · "key_size must be at least 1024-bits." · 실행: 17 → `ValueError`, 512비트 → `ValueError` | 고침 |
| 2-summary:239 | 사실 | (없음) → RFC 8017 이 새 응용에 OAEP · PSS 를 요구한다 | [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.txt): "RSAES-OAEP is REQUIRED to be supported for new applications; RSAES-PKCS1-v1_5 is included only for compatibility with existing applications." · "RSASSA-PSS is REQUIRED in new applications." | 고침 |
| 2-summary:342 | 사실 | 190바이트 「로 계산된다 (확인 필요)」 → 규격의 조건 | RFC 8017 7.1.1: "mLen <= k - 2hLen - 2" · 실행: 190바이트는 암호화됨 | 고침 |
| 2-summary:343 | 사실 | 한도를 넘으면 예외 「종류는 확인이 필요 (확인 필요)」 → `ValueError` | 실행: 191바이트 → `ValueError: Encryption failed` · [문서](https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/rsa.rst) `encrypt`: "raises ValueError: The data could not be encrypted." | 고침 |
| 2-summary:344 · 3-answer:56 · 57 | 사실 | `TypeError` · `ValueError` 가 「나는 것으로 알려져 있다 (확인 필요)」 → 돌린 결과 · 정답 6 에 예외 이름 | 실행: `password=None` → `TypeError: Password was not given but private key is encrypted` · 틀린 비밀번호 → `ValueError: Incorrect password, could not decrypt key` · 잠기지 않은 PEM 에 비밀번호 → `TypeError` · 문서 `load_pem_private_key` 의 `raises` 두 줄 | 고침 |
| 2-summary:345 | 사실 | (없음) → 패딩이 어긋날 때의 예외 | 실행: SHA-1 OAEP 로 복호화 → `ValueError: Decryption failed` · `DIGEST_LENGTH` 솔트로 검증 → `InvalidSignature` | 고침 |
| 2-summary:346 | 사실 | `DIGEST_LENGTH` 를 권하는 표준이 「있다 (확인 필요)」 → FIPS 186-5 · RFC 8017 · 문서 | [FIPS 186-5](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf) 5.4 (g): "the length (in bytes) of the salt (sLen) shall satisfy 0 ≤ sLen ≤ hLen" · RFC 8017 9.1 주 4: "Typical salt lengths in octets are hLen … and 0." · 문서 `PSS`: "It is recommended that this be set to `PSS.DIGEST_LENGTH` or `PSS.MAX_LENGTH`." · `DIGEST_LENGTH`: "versionadded:: 37.0.0" | 고침 |
| 2-summary:347 | 사실 | `Prehashed` 의 쓰임 (확인 필요) → 문서 · 실행 | 문서: "If your data is too large to be passed in a single call, you can hash it separately and pass that value using Prehashed." · 실행: SHA-256 다이제스트에 `Prehashed` 로 한 서명이 원래 데이터의 보통 `verify` 를 통과 | 고침 |
| 2-summary:348 | 사실 | 공개키의 주인은 인증서로 (확인 필요) → `verify` 가 보는 것으로 풀고 08 로 잇는 링크 | 논리(`verify` 의 인자는 서명 · 데이터 · 패딩 · 해시뿐이다) | 고침 |
| 3-answer:10 · 20 · 30 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: `False` · `True` / `256 256` / 변조 감지 문구(`InvalidSignature`) | 고침 |
| 3-answer 의 정답 코드 | 구조 | 주석 「성능 저하 ~5배」 · 「2048: 2030년까지 안전」과 출력 문구 「4096비트: 장기 보안 권장」에 3072비트가 없다(코드 블록은 고치지 않았다) — 2031년부터의 하한(3072비트)을 적은 판을 나란히 싣는 안 | 위 NIST 의 두 표 | 제안 |

`verify` 가 성공하면 `None` 을 돌려주는 것 · 같은 데이터의 두 서명이 다른 것 · PEM 의 세 머리 줄도 돌려 보았다 — 글이 맞다. 라이브러리 문서는 `key_size` 가 「512 보다 작으면 안 된다」고 적는데 코드와 실행은 1024 미만을 막는다 — 글에는 실행한 값을 적었다.\
문장 다듬기: 4줄 · 대표 셋 — 「열린다; 원본 주석대로」 → 「열린다. 원본 주석대로」 · 「넘겨야 한다; 다르면」 → 「넘겨야 한다. 다르면」 · 「넣지 않는다; 키는 2048비트 이상이다」 → 「넣지 않는다. 키는 2048비트 이상이다」(쌍반점으로 이은 문장을 둘로).\
갈래별 수 — 사실 13 · 질문정답 5 · 낡음 0 · 이해 0 · 문장 4 · 구조 제안 1 · 확인하지 못함 0.

### python-security/08-ssl-tls

본 것: `2-summary.md` 347줄(고친 뒤 354) · `1-question.md` 183줄 · `3-answer.md` 279줄(셋 다 끝까지 읽음). 질문 1 · 2 · 3 의 발췌와 정답 코드 전체를 돌렸다(바깥 연결 포함 · 2026-12-31).

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:49 | 이해 | 「**언제 �르나**」(깨진 글자) → 「**언제 쓰나**」 | `origin/main` 의 그 줄에 U+FFFD 가 들어 있었다 · 같은 글의 다른 다섯 절이 「언제 쓰나」 | 고침 |
| 2-summary:277 ~ 279 · 293 · 3-answer:10 ~ 12 | 사실 | 열거형이 f-string 에 찍히는 꼴 「버전에 따라 다르다 (확인 필요)」 → 3.12.3 에서 `프로토콜: 16` · `검증 모드: 2` · `최소 TLS 버전: -2` · 3.11 에서 바뀐 것은 `str()` 뿐 | 실행(3.12.3 · 3.10.16 — f-string 은 두 판 모두 `16` · `2`, `str()` 은 3.10.16 에서 `VerifyMode.CERT_REQUIRED`) · [`enum` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/enum.rst) `IntEnum`: "versionchanged:: 3.11 \_\_str\_\_() is now int.\_\_str\_\_() …" · "\_\_format\_\_() was already int.\_\_format\_\_() for that same reason." · 실행: 세 값의 클래스가 `IntEnum` · `repr` 은 `<VerifyMode.CERT_REQUIRED: 2>` | 고침 |
| 2-summary:71 ~ 72 · 292 · 349 | 사실 | 최소 TLS 버전 「파이썬 · OpenSSL 버전에 따라 다르다 (확인 필요)」 · 「3.10 무렵부터 … 알려져 있다」 → 빌드 설정에 달렸다 · 우분투의 3.12.3 은 `MINIMUM_SUPPORTED` · 그래도 TLS 1.0 · 1.1 서버에는 못 붙는다 | [`ssl` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/ssl.rst) 3.10: "PROTOCOL_TLS, PROTOCOL_TLS_CLIENT, and PROTOCOL_TLS_SERVER use TLS 1.2 as minimum TLS version." · [빌드 옵션 문서](https://github.com/python/cpython/blob/3.14/Doc/using/configure.rst) `--with-ssl-default-suites`: "`openssl`: leave OpenSSL's defaults untouched" · "versionchanged:: 3.10 The settings `python` and *STRING* also set TLS 1.2 as minimum protocol version." · `Modules/_ssl.c`(v3.12.3): `PY_SSL_MIN_PROTOCOL` 이 그 두 설정에서만 정의됨 · 실행: 이 파이썬의 빌드 인자에 `--with-ssl-default-suites=openssl` · `ctx.minimum_version` 이 `TLSVersion.MINIMUM_SUPPORTED` · TLS 1.0 · 1.1 시험 서버에 `[SSL: UNSUPPORTED_PROTOCOL]`, TLS 1.2 서버에는 `TLSv1.2` | 고침 |
| 2-summary:99 | 사실 | 「이 헤더가 없는 요청을 막기 때문」 → 헤더는 빠지지 않고 기본 값 `Python-urllib/3.12` 가 나간다 | [`urllib.request` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/urllib.request.rst): "urllib's default user agent string is "Python-urllib/2.6" (on Python 2.6)" · 실행: `build_opener().addheaders` 가 `[('User-agent', 'Python-urllib/3.12')]` | 고침 |
| 2-summary:131 | 사실 | `subject` 의 꼴 「(원본에 근거 없음 — 코드에서 추론)」 → 문서 · 받은 값 | 같은 `ssl` 문서 `getpeercert`: "The subject and issuer fields are tuples containing the sequence of relative distinguished names (RDNs) …, and each RDN is a sequence of name-value pairs." · 실행: `((('commonName', 'www.google.com'),),)` | 고침 |
| 2-summary:158 | 사실 | (없음) → 갓 만든 컨텍스트의 CA 수 0 · 검증과 이름 대조는 이미 켜져 있다 | 실행: `cert_store_stats()` 가 `{'x509': 0, 'crl': 0, 'x509_ca': 0}` · `verify_mode` 2 · `check_hostname` `True` | 고침 |
| 2-summary:159 · 348 | 사실 | `set_ciphers` 와 TLS 1.3 (확인 필요) → 문서 · 실행 | 같은 문서 `set_ciphers`: "TLS 1.3 cipher suites cannot be disabled with set_ciphers()." · 실행: `set_ciphers('ECDHE+AESGCM')` 뒤 `get_ciphers()` 에 `TLS_AES_256_GCM_SHA384` · `TLS_CHACHA20_POLY1305_SHA256` · `TLS_AES_128_GCM_SHA256` 이 남음 · 그 컨텍스트로 붙으면 `TLSv1.3` · [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.txt) B.4: "A symmetric cipher suite defines the pair of the AEAD algorithm and hash algorithm to be used with HKDF." | 고침 |
| 2-summary:263 ~ 265 · 3-answer:24 | 사실 | 예외 이름이 「실패 원인에 달렸다 (원본에 근거 없음 — 추론)」 → HTTPS 요청 절에서는 이름까지 같다(`URLError`) | 실행: 없는 호스트 → `URLError`(`reason` 이 `gaierror`) · 만료된 인증서 · 이름이 다른 인증서의 시험 서버 → `URLError`(`reason` 이 `SSLCertVerificationError`) · 소켓으로 직접 감싸면 `SSLCertVerificationError`("Hostname mismatch …" · "certificate has expired" · "self-signed certificate") | 고침 |
| 2-summary:347 | 사실 | `ValueError` (확인 필요) → 돌린 글 · 거꾸로 차례의 동작 | 실행: `ValueError: Cannot set verify_mode to CERT_NONE when check_hostname is enabled.` · 같은 문서 `check_hostname`: "Enabling hostname checking automatically sets verify_mode from CERT_NONE to CERT_REQUIRED. It cannot be set back to CERT_NONE as long as hostname checking is enabled." · "versionchanged:: 3.7" | 고침 |
| 2-summary:350 | 사실 | (없음) → TLS 1.0 · 1.1 이 폐기된 문서와 까닭 | [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996.txt): "This document formally deprecates Transport Layer Security (TLS) versions 1.0 (RFC 2246) and 1.1 (RFC 4346)." · "Technical reasons for deprecating these versions include: …" | 고침 |
| 2-summary:351 | 낡음 | (없음) → 3.13 부터 기본 컨텍스트가 더 켜는 두 검증 플래그 | 같은 `ssl` 문서 `create_default_context`: "versionchanged:: 3.13 The context now uses VERIFY_X509_PARTIAL_CHAIN and VERIFY_X509_STRICT in its default verify flags." · "may reject pre-RFC 5280 or malformed certificates" | 고침 |
| 2-summary:352 | 사실 | `timeout` 을 빠뜨리면 (확인 필요) → 두 문서 | `urllib.request` 문서: "if not specified, the global default timeout setting will be used" · [`socket` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/socket.rst) `getdefaulttimeout`: "A value of None indicates that new socket objects have no timeout. When the socket module is first imported, the default is None." | 고침 |
| 2-summary:353 | 사실 | `CERT_NONE` 이면 빈 dict (확인 필요) → 문서 · 실행 | 같은 문서: "If the certificate was not validated, the dict is empty." · 실행: `{}` | 고침 |
| 2-summary:354 | 사실 | `certifi` (확인 필요) → `requests` 문서 | [`requests` 문서](https://github.com/psf/requests/blob/main/docs/user/advanced.rst): "Requests uses certificates from the package certifi." · 실행: `requests.certs.where() == certifi.where()` | 고침 |
| 3-answer:20 · 33 | 질문정답 | 정답 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행 | 고침 |
| 2-summary 「동작 방식 (1)」의 그림 · 3-answer 의 정답 코드 | 구조 | 그림의 `minimum_version : (보통 TLS 1.2 이상)` 과 정답 코드 끝의 `# 출력:` 주석(`<_SSLMethod.PROTOCOL_TLS_CLIENT: 16>` · `VerifyMode.CERT_REQUIRED`)이 실제 출력(`16` · `2`)과 다르다(코드 블록은 고치지 않았다) — `!r` 로 찍는 판과 3.12 의 출력을 나란히 싣는 안 | 위 실행 | 제안 |

`requests` 가 기본으로 검증하고 `verify=False` 가 이름 불일치 · 만료를 모두 받아들인다는 것은 `requests` 문서와 맞다. 3.10 보다 앞선 파이썬에서 열거형이 어떻게 찍히는지는 돌려 보지 않아 글에 적지 않았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 17 · 질문정답 4 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-security/09-input-validation

본 것: `2-summary.md` 343줄 · `1-question.md` 225줄 · `3-answer.md` 572줄(셋 다 끝까지 읽음). 글의 「실행 결과」(2026-12-02 의 기록)는 그대로 두고, 질문 1 · 3 의 발췌와 아래 표의 경우들을 따로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary:134 · 338 | 사실 | 「`$` 는 끝을 뜻해」 · 「줄바꿈 하나 앞에서도 맞는다고 알려져 있다 (확인 필요)」 → 문서 · `validate_username("alice\n")` 이 `True` | [`re` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/re.rst) `$`: "Matches the end of the string or just before the newline at the end of the string" · 실행: `^…$` 는 `True`, `re.fullmatch` 와 `\Z` 는 `False`, 줄바꿈 둘이면 `^…$` 도 `False` | 고침 |
| 2-summary:339 | 사실 | `int()` 가 공백 · `_` 를 받는다고 「알려져 있다 (확인 필요)」 → 문서 · 돌린 값 · 문자열 아닌 값 | [내장 함수 문서 `int`](https://docs.python.org/3.14/library/functions.html#int): "the string can be preceded by + or - (with no space in between), have leading zeros, be surrounded by whitespace, and have single underscores interspersed between digits" · "The values 0–9 can be represented by any Unicode decimal digit." · 실행: `" 42 "` · `"4_2"` · `"+42"` · `"42\n"` · `"４２"` → 42, `42.9` → 42, `True` → 1 | 고침 |
| 2-summary:107 · 3-answer:42 | 사실 | 기본값이 따옴표를 바꾸는 쪽 「(원본 주석의 예상 결과가 이를 보인다)」 → 문서의 함수 꼴 | [`html` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/html.rst): "escape(s, quote=True)" · "If the optional flag *quote* is true (the default), the characters (") and (') are also translated" | 고침 |
| 2-summary:249 · 3-answer:51 | 사실 | `javascript:` 는 스킴을 따로 검사 「(원본에 근거 없음 — 추론)」 → 실행 · OWASP | 실행: `html.escape('javascript:alert(1)')` 이 넣은 글자 그대로 · [OWASP XSS 방지 안내서](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md): "Attributes containing URLs, CSS, HTML, or JavaScript need controls for those additional contexts." · "This does not validate URLs or encode JavaScript, CSS, or HTML contained in an attribute." | 고침 |
| 2-summary:255 · 286 | 사실 | 드라이버마다 「다를 수 있다 (확인 필요)」 → 두 드라이버의 실제 | [PyMySQL `cursors.py`](https://github.com/PyMySQL/PyMySQL/blob/main/pymysql/cursors.py) `_mogrify`: `args = tuple(map(escape, args))` · `return query % args` · [psycopg 3 문서](https://github.com/psycopg/psycopg/blob/master/docs/basic/from_pg2.rst): "Psycopg 3 sends the query and the parameters to the server separately, instead of merging them on the client side." | 고침 |
| 2-summary:265 | 사실 | 「표기를 바꾼 입력(링크 · 다른 구분자)에 뚫릴 수 있다」 → `..` 가 없는 두 입력(절대 경로 · 안쪽의 심볼릭 링크) | [`os.path` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/os.path.rst) `join`: "If a segment is an absolute path …, then all previous segments are ignored" · 실행: `/etc/passwd` 와 `link/passwd`(바깥을 가리키는 링크) 모두 `'..' in` 검사는 지나가고 `safe_file_path` 는 막음 | 고침 |
| 2-summary:272 ~ 273 | 사실 | `..\windows\system32` 「해석될 수 있다 (추론)」 · Windows 에서는 「(확인 필요)」 → 글의 실행 결과 · `ntpath` 의 계산 | 글의 「실행 결과」 마지막 줄 · 실행: `ntpath.normpath(ntpath.join("C:\\app\\uploads", "..\\windows\\system32"))` → `C:\app\windows\system32`(리눅스에서 문자열 계산만 — Windows 에서 예제를 돌리지는 않았고 글에도 그렇게 적었다) | 고침 |
| 2-summary:278 | 사실 | 엔티티가 잘린다 「(원본에 근거 없음 — 추론)」 → 46자 · `&#x2` | 실행: 이스케이프 결과의 길이 46 · 글의 「실행 결과」 520번째 줄 | 고침 |
| 2-summary:288 | 사실 | `shlex.quote` 와 Windows (확인 필요) → 문서의 경고 | [`shlex` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/shlex.rst): "The shlex module is **only designed for Unix shells**. The quote() function is not guaranteed to be correct on non-POSIX compliant shells or shells from other operating systems such as Windows." | 고침 |
| 2-summary:290 | 사실 | 큰따옴표 문자열 (확인 필요) → SQLite 문서 | [SQLite 「Quirks」 문서](https://sqlite.org/quirks.html): "The SQL standard requires double-quotes around identifiers and single-quotes around string literals." · "SQLite will also interpret a double-quotes string as string literal if it does not match any valid identifier. This misfeature means …" · "can be disabled at run-time" · 실행(SQLite 3.45.1): `SELECT "usernamee" FROM users` 가 오류 없이 문자열을 돌려줌 | 고침 |
| 2-summary:340 | 사실 | 「웹 템플릿 엔진 다수는 자동 이스케이프를 켜 둔다 (확인 필요)」 → 엔진마다 다르다(Jinja 는 기본으로 꺼져 있다) | [Django 문서](https://github.com/django/django/blob/main/docs/ref/templates/language.txt): "By default in Django, every template automatically escapes the output of every variable tag." · [Jinja 문서](https://github.com/pallets/jinja/blob/main/docs/api.rst): "autoescaping is not yet enabled by default though this will most likely change in the future" · [Flask 문서](https://github.com/pallets/flask/blob/main/docs/templating.rst): "autoescaping is enabled for all templates ending in `.html`, `.htm`, `.xml`, `.xhtml`, as well as `.svg` when using render_template" | 고침 |
| 2-summary:341 | 사실 | CSP (확인 필요) → W3C 문서 · OWASP 의 자리매김 | [W3C CSP Level 3](https://www.w3.org/TR/CSP3/): 개발자가 통제하는 것으로 "The execution of inline script" · 「Does a source list allow all inline behavior」: `'unsafe-inline'` 이 없거나 nonce · 해시가 있으면 "Does Not Allow" · 같은 OWASP 안내서: "it should not be your primary defense mechanism. Use a CSP as an additional layer of defense" | 고침 |
| 2-summary:342 | 사실 | `is_relative_to` 로 「검사할 수 있다 (확인 필요)」 → 문자열만 본다는 한정 | [`pathlib` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/pathlib.rst): "This method is string-based; it neither accesses the filesystem nor treats ".." segments specially." · "versionadded:: 3.9" · 실행: `PurePosixPath("/app/uploads/../../etc/passwd").is_relative_to("/app/uploads")` 가 `True`, `/app/uploads_evil/x` 는 `False`, 링크를 지나는 경로는 `resolve()` 뒤에야 `False` | 고침 |
| 2-summary:343 | 사실 | 경쟁 조건 (확인 필요) → 코드의 꼴에서 따진 풀이(돌려 재현하지 않았다고 글에 적음) | 논리: `safe_file_path` 는 경로 문자열을 돌려주고 여는 것은 그 뒤의 다른 호출이다 | 고침 |
| 3-answer:10 · 33 · 62 | 질문정답 | 정답 1 · 3 · 6 의 「예상」 → 돌려 확인한 「결과」(6 은 글의 실행 결과와 맞춤) | 실행: 정답 1 의 SQL 문자열 · 정답 3 의 두 줄 · 글의 「실행 결과」의 `[O]` · `[X]` | 고침 |
| 3-answer 의 정답 코드 · 풀이 요점 | 구조 | `validate_username` · `validate_email` 이 `re.match` + `^…$` 라 끝의 줄바꿈 하나를 받아들인다(코드 블록은 고치지 않았다) — `re.fullmatch` 로 바꾼 판을 나란히 싣고 풀이 요점의 「정규식은 `^ … $` 로 전체를 묶는다」를 그에 맞추는 안 | 위 `re` 문서와 실행 | 제안 |

f-string 쿼리를 실제로 실행하면 두 행이 모두 나오는 것 · 값을 튜플로 싸지 않으면 `ProgrammingError`(글자 수만큼의 값으로 읽힘) · `shlex.quote` 로 감싼 값이 셸에서 한 인자로 읽히는 것 · `/app/uploads_evil` 이 `startswith("/app/uploads")` 에 참인 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 5 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 09 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험과 동기화 시험 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(22 · 20 · 25 · 20 · 24)와 `3-answer.md` 의 `### N.` 수(다섯 모두 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 12 · 12 · 14 · 15 · 17 줄을 고치거나 지웠고 18 · 16 · 16 · 22 · 17 줄이 들어왔다 — 다듬기는 07 의 세 줄뿐이고 나머지는 사실을 확정한 줄이다.
- 커밋: 주제마다 하나씩.

### 묶음 09 의 출처 대조

고친 것을 새로 받은 출처 원문과 실행으로 다시 견주었다(cryptography 51.0.1 · requests 2.34.2 · certifi 2026.11.20 을 따로 받아 돌렸고, 열거형은 Python 3.10.16 도 받아 돌렸다). 다음 자리를 바로잡았고, 위 표도 고친 뒤의 내용이다.

- `08-ssl-tls` 2-summary:278 · 293 · 3-answer:12 — 「3.11 부터 `IntEnum` 은 f-string 에서 값을 낸다」는 틀렸다. `format()` 과 f-string 은 그 앞에도 값을 냈고, 3.11 에서 바뀐 것은 `str()` 이다.
- `06-fernet-encryption` 2-summary:300 — 발급 시각의 자리 「1 ~ 8번째 바이트」는 0부터 센 수라 「첫 바이트가 버전」이라는 같은 글의 말과 어긋났다. 「첫 바이트(버전) 다음 8바이트」로 바꿨다.

### 다음 묶음이 알아야 할 것

- 「~ 라고 알려져 있다 (확인 필요)」 가운데 이 묶음에서 틀렸거나 좁았던 것: 「웹 템플릿 엔진 다수는 자동 이스케이프를 켜 둔다」(Jinja 는 기본으로 꺼져 있다) · 「`is_relative_to` 로 경로 포함을 검사할 수 있다」(문자열만 본다) · 「`decrypt` 는 HMAC 부터 본다」(`ttl` 검사가 앞선다) · 「`compare_digest` 는 항상 일정한 시간」(길이는 드러날 수 있다).
- 원본의 `# 출력:` 주석에 적힌 열거형의 꼴은 f-string 의 출력이 아니다 — `IntEnum` 은 3.10 에서도 3.12 에서도 f-string 에서 숫자로 찍힌다. 3.11 에서 바뀐 것은 `str()`(과 그것을 쓰는 `print`)이 이름 대신 값을 내는 것이다. `ssl` · `socket` · `signal` · `http.HTTPStatus` 의 값을 f-string 으로 찍는 예제가 다른 주제에 있으면 같은 어긋남이 있다.
- 시스템 파이썬이 우분투의 것이라 `ssl` 의 기본값이 파이썬 문서와 다르게 보인다(`--with-ssl-default-suites=openssl` 빌드) — 문서의 말과 돌린 값이 다르면 빌드 인자(`sysconfig.get_config_var('CONFIG_ARGS')`)부터 본다.
- `cryptography` 는 51.0.0 에서 Fernet 구현이 Rust 로 옮겨졌다 — 저장소의 `fernet.py` 에는 코드가 없고 `src/rust/src/fernet.rs` 를 읽어야 한다. 시스템에 깔린 41.0.7 과 지금 판의 동작이 같은지는 둘 다 돌려 본다.
- 깨진 글자(U+FFFD)가 `origin/main` 의 글에 들어 있을 수 있다 — 주제를 열기 전에 `grep -rn $'\xef\xbf\xbd'` 로 한 번 본다(이 묶음에서는 08 의 한 줄).
- `raw.githubusercontent.com` 에서 `Doc/library/functions.rst` 가 404 다(가지를 바꿔도 같다) — 내장 함수의 설명은 docs.python.org 의 페이지를 받아 읽었다.
- 다른 영역에 알릴 것: 「2048비트 RSA 는 2030년까지」와 3072비트 하한은 `cs/security` 의 공개키 암호 글과 같은 사실이다(NIST SP 800-57 Part 1 Rev. 5 의 표 2 · 표 4). TLS 1.0 · 1.1 의 폐기(RFC 8996)와 TLS 1.3 의 스위트가 키 교환을 이름에 적지 않는다는 것은 `cs/network` 의 TLS 글과 같은 사실이다. `re` 의 `$` 가 끝의 줄바꿈을 봐주는 것은 `playground/python` 의 정규식 주제와 `languages/python` 의 정규식 글에 같은 예제가 있을 수 있다.

## 묶음 10 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `049f33307`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-stdlib/` 의 셋(unittest · pytest 기초 · struct)과 `python-testing-deep/` 의 둘(pytest 파라미터화 · Mock과 Patch)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 쉰아홉 자리를 Python 문서(3.14 가지의 `unittest` · `unittest.mock` · `struct` · 튜토리얼) · pytest 저장소의 문서와 코드(`main` 가지) · pytest-mock 저장소의 문서와 실행으로 확인했다. 다섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64 · 리틀 엔디안). 바깥 라이브러리는 저장소 밖에 받아 돌렸다 — pytest 9.2.0 · pytest-mock 3.17.0. 다섯 주제의 정답 코드는 처음부터 끝까지 돌렸다(14 는 `python` 과 `pytest` 로, 15 · 02 · 03 은 `pytest -v` 와 `python` 으로, 20 은 원본 예제와 주석판을 돌려 글의 「실행 결과」와 글자까지 같은 것을 보았다). 글 머리의 「실행하지 않음」 기록 줄은 그때의 기록이고 `metadata.md` 와 짝이라 고치지 않았다. 다섯 주제 모두 `1-question.md` 는 고친 곳이 없고, 정답 코드와 원본 예제의 코드 블록도 고치지 않았다. 다섯 주제에 `4-study.md` 는 없다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-stdlib/14-unittest

본 것: `2-summary.md` 432줄 · `1-question.md` 232줄 · `3-answer.md` 570줄(셋 다 끝까지 읽음). 정답 코드를 `python` 으로 돌리고, `unittest.py` 로 이름을 바꿔 돌리고, `test_calc.py` 로 저장해 pytest 로도 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 8」 | 사실 | 「왜 의심스러운가」(16개 · 이름순 「확인 필요」 · 줄의 꼴 「확인 필요」) → 돌린 결과(`Ran 16 tests` · 이름순으로 도는 `TestCalculator` 의 여섯 · `test_add (__main__.TestCalculator.test_add) ... ok` 꼴 · `skipped '조건부 스킵'` · 표준 출력과 표준 오류로 갈리는 줄) | 실행(Python 3.12.3) · [`unittest` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/unittest.rst): "The order in which the various tests will be run is determined by sorting the test method names with respect to the built-in ordering for strings." | 고침 |
| 2-summary 「어디서 틀리나 9」 · 3-answer 풀이 요점 | 사실 | 「`unittest.TestCase` 를 찾지 못할 수 있다 (추론)」 → 둘째 import 줄에서 `ModuleNotFoundError: No module named 'unittest.mock'; 'unittest' is not a package` | 실행: 정답 코드를 `unittest.py` 로 저장해 돌림 | 고침 |
| 2-summary 「동작 방식 (4)」 · 「어디서 틀리나 3」 | 사실 | 「`a.py` 가 `b` 모듈을 쓰면 `'a.b'`」 한 줄 → 문서의 두 갈림(`from b import f` 면 `'a.f'` · `import b` 뒤 `b.f()` 면 `'b.f'`)과, 뒤의 경우에는 원본의 `'a.b'` 도 먹힌다는 것을 보탬 | [`unittest.mock` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/unittest.mock.rst) 「Where to patch」: "you patch where an object is *looked up*, which is not necessarily the same place as where it is defined" · "module b does ``import a`` and ``some_function`` uses ``a.SomeClass`` … In this case … we have to patch ``a.SomeClass`` instead" | 고침 |
| 2-summary 「어디서 틀리나 3」 | 사실 | `'__main__.…'` 경로가 스크립트로 돌릴 때만 맞다는 말에 돌린 결과를 보탬 — pytest 로 돌리면 `test_process_user` 만 `AttributeError: <module 'pytest.__main__' …> does not have the attribute 'get_user_data'` | 실행(pytest 9.2.0): `1 failed, 13 passed, 2 skipped, 4 subtests passed` | 고침 |
| 2-summary 「동작 방식 (3)」 | 사실 | `assert_has_calls` 의 풀이에 「붙어서 이 차례로」와 반례를 보탬 | 같은 `unittest.mock` 문서: "If *any_order* is false then the calls must be sequential. There can be extra calls before or after the specified calls." · 실행: `1`, `2`, `3` 뒤 `[call(1), call(3)]` 은 실패 | 고침 |
| 2-summary:177 · 3-answer 정답 8 | 사실 | `len(Mock())` 이 `TypeError` 「(추론)」 → `TypeError: object of type 'Mock' has no len()` | 실행 | 고침 |
| 2-summary 「구현 세부사항」 표 두 줄 | 사실 | 이름순 「바꿀 수 있다(확인 필요)」 → `sortTestMethodsUsing` · 한 줄의 꼴 「버전마다 다르다(확인 필요)」 → 문서가 꼴을 정하지 않았고 3.12.3 의 꼴만 적음 | 같은 `unittest` 문서 `sortTestMethodsUsing`: "Function to be used to compare method names when sorting them in getTestCaseNames() and all the loadTestsFrom* methods." | 고침 |
| 2-summary 「더 들어가면」 여덟 줄 | 사실 | `(확인 필요)` 여덟 → 문서와 실행 | `unittest` 문서 `tearDown`: "This method will only be called if the setUp() succeeds" · `addCleanup`: "If setUp() fails, meaning that tearDown() is not called, then any cleanup functions added will still be called." · "``python -m unittest`` is the equivalent of ``python -m unittest discover``" · "Pattern to match test files (``test*.py`` default)" · `TextTestRunner`: "If *stream* is ``None``, the default, sys.stderr is used" · `unittest.mock` 문서 `unsafe`: "accessing any attribute whose name starts with *assert*, *assret*, *asert*, *aseert* or *assrt* will raise an AttributeError" · "Before 3.5, tests with a typo in the word assert would silently pass" · CPython 소스 `Lib/unittest/mock.py`: 3.5 ~ 3.9 는 `('assert', 'assret')`, 3.10 부터 `asert` · `aseert` · `assrt` 가 더해짐 · 실행: `setUp` 이 실패한 테스트의 기록이 `setUp` · `cleanup` 뿐 · `create_autospec` 의 `TypeError: missing a required argument: 'b'` | 고침 |
| 3-answer:10 · 22 · 32 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: 정답 코드의 `test_process_user` 통과 · 네 번째 호출의 `StopIteration` · 호출 기록 `C s s s` | 고침 |
| 3-answer 풀이 요점 | 질문정답 | 「목록 차례 · 빠진 줄도 의심스럽다」 → 「돌려 보면 `Ran 16 tests` 에 차례 · 줄의 꼴도 다르다」 | 위 실행 | 고침 |
| 3-answer 의 정답 코드 끝 | 구조 | `# 출력:` 주석(「Ran 15 tests」 · 정의한 차례 · `test_add ... ok` 꼴 · 열한 줄)이 실제 출력과 다르다(코드 블록은 고치지 않았다) — 3.12.3 의 실제 출력을 「실행 결과」로 싣고 머리의 「실행하지 않음」을 실행 기록으로 바꾸는 안 | 위 실행 | 제안 |
| 2-summary 「구현 세부사항」 표 | 사실 | 3.12 가 아닌 판의 `verbosity=2` 출력 꼴은 돌려 보지 않았다 — 글에 그렇게 적음 | — | 확인하지 못함 |

subTest 가 있으면 뒤 케이스도 돌고 없으면 첫 실패에서 멈추는 것(정답 7) · `skipIf(True)` 가 `skipped` 로만 세어지는 것(정답 10) · `places=4` 에서 `0.0003` 이 남는 것(정답 6) · 맨 `assert` 문의 실패에 양쪽 값이 실리지 않는 것(정답 9) · `@classmethod` 를 뺀 `setUpClass` 가 `TypeError` 로 끝나는 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 20 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-stdlib/15-pytest-basics

본 것: `2-summary.md` 421줄 · `1-question.md` 236줄 · `3-answer.md` 609줄(셋 다 끝까지 읽음). 정답 코드와 원본 예제를 pytest 9.2.0 으로 돌리고, pytest 가 없는 시스템 파이썬으로도 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 4」 · 「구현 세부사항」 표 | 사실 | 「assert 문을 다시 쓰는 방식으로 알려져 있다(확인 필요)」 → 문서의 말 · 다시 쓰는 대상이 직접 모은 테스트 모듈이라는 것 | [pytest 문서 `how-to/assert`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/assert.rst): "Reporting details about a failing assertion is achieved by rewriting assert statements before they are run." · "``pytest`` only rewrites test modules directly discovered by its test collection process, so **asserts in supporting modules which are not themselves test modules will not be rewritten**." | 고침 |
| 2-summary 「어디서 틀리나 9」 | 사실 | 「성공하는 경우의 표시는 별도이며 설정에 따라 다르다(확인 필요)」 → `XPASS` 로 따로 세고 기본으로는 실패가 아니며 `strict=True` 면 `FAILED … [XPASS(strict)]` | [pytest 문서 `how-to/skipping`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/skipping.rst): "Both ``XFAIL`` and ``XPASS`` don't fail the test suite by default." · "This will make ``XPASS`` ("unexpectedly passing") results from this test to fail the test suite." · 실행: `1 xpassed` · `FAILED … [XPASS(strict)] r` | 고침 |
| 2-summary 「어디서 틀리나 2」 | 사실 | pytest 없이 돌린 결과를 보탬 — `=== pytest 기본 ===` 한 줄 뒤 `ModuleNotFoundError`(원본의 `import pytest` 는 첫 `print` 와 `test_addition` 다음 줄에 있다) | 실행: pytest 가 없는 Python 3.12.3 | 고침 |
| 2-summary 「어디서 틀리나 3」 | 사실 | pytest 로 돌린 수(23개 · `20 passed, 2 skipped, 1 xfailed`)와 `# 출력:` 주석의 괄호 줄이 실제로 찍히는 줄이 아니라는 것을 보탬 | 실행(pytest 9.2.0 · `python` 직접 실행) | 고침 |
| 2-summary 「문법」 | 사실 | `scope` 가 넷 「중 하나다」 → 원본이 보인 넷이고 `'package'` 도 있다 | [pytest 문서 `how-to/fixtures`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/fixtures.rst): "Possible values for ``scope`` are: ``function``, ``class``, ``module``, ``package`` or ``session``." | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | IEEE 754 「(확인 필요)」 → 튜토리얼의 말 | [파이썬 튜토리얼](https://github.com/python/cpython/blob/3.14/Doc/tutorial/floatingpoint.rst): "almost all platforms map Python floats to IEEE 754 binary64 "double precision" values" | 고침 |
| 2-summary 「더 들어가면」 일곱 줄 | 사실 | `(확인 필요)` 일곱 → 문서와 실행. `approx` 는 「둘 중 큰 쪽」이 아니라 「기본은 상대 `1e-6` 과 절대 `1e-12` · `abs` 만 주면 상대 오차를 보지 않음 · 둘 다 주면 하나만 맞아도 같다」로 고침 | [pytest 문서 `explanation/goodpractices`](https://github.com/pytest-dev/pytest/blob/main/doc/en/explanation/goodpractices.rst): "search for ``test_*.py`` or ``*_test.py`` files" · "``test`` prefixed test functions or methods inside ``Test`` prefixed test classes (without an ``__init__`` method)" · [`approx` 의 설명(`src/_pytest/approx.py`)](https://github.com/pytest-dev/pytest/blob/main/src/_pytest/approx.py): "If you specify ``abs`` but not ``rel``, the comparison will not consider the relative tolerance at all." · "If you specify both ``abs`` and ``rel``, the numbers will be considered equal if either tolerance is met" · `reference` 의 `strict_xfail`: "Renamed from ``xfail_strict`` to ``strict_xfail``." · [`how-to/capture-stdout-stderr`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/capture-stdout-stderr.rst): "capture at the file descriptor level you can use the capfd fixture … allows to also capture output from libraries or subprocesses" · 실행: `PytestUnknownMarkWarning` 한 건 · `-m 'not slow'` 의 `1 deselected` · `-s` 에서만 보이는 맨 위 `print` · 실패한 테스트 뒤에도 도는 teardown · `os.system("echo sub")` 이 `capfd` 에만 잡힘 | 고침 |
| 3-answer:10 · 23 · 36 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: 두 테스트가 서로 다른 `Database` 를 받고 앞의 것은 닫혀 있음 · `-v` 의 `test_is_positive[1-True]` … `test_string_length[korean] PASSED` · `assert 3.3333333333333335 == 3.333` | 고침 |
| 3-answer 정답 5 · 6 | 질문정답 | 돌린 요약 줄(`20 passed, 2 skipped, 1 xfailed`)과 실패 문구(`Failed: DID NOT RAISE ValueError`)를 보탬 | 실행 | 고침 |
| 3-answer 의 정답 코드 주석 | 구조 | 주석 「어셈블리 분석으로 상세한 diff」 · 「실패해도 통과로 처리」 · 「pytest 미설치 환경에서도 일부 동작 확인용」이 틀리거나 좁다(코드 블록은 고치지 않았다 — 정리 글의 「어디서 틀리나 2 · 4 · 9」가 바로잡는다) — 주석판의 세 주석을 고쳐 싣는 안 | 위 문서와 실행 | 제안 |

`match="Cannot"` 으로도 통과하는 것(정답 6) · `module` scope 의 리스트가 다음 테스트에 넘어가는 것(정답 7) · `monkeypatch` 가 테스트 뒤에 `os.path.exists` 와 환경 변수를 되돌리는 것 · `readouterr()` 를 잇달아 부르면 둘째가 빈 문자열인 것(정답 10) · `rel=1e-3` 의 허용 폭이 `3.333 ± 0.003333` 으로 찍히는 것(정답 3)도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 5 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-stdlib/20-struct-pack

본 것: `2-summary.md` 343줄 · `1-question.md` 221줄 · `3-answer.md` 546줄(셋 다 끝까지 읽음). 원본 예제와 주석판을 다시 돌려 글의 「실행 결과」(2026-11-28 의 기록)와 글자까지 같은 것을 보았다 — 그 기록은 고치지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「문법」 | 사실 | 「대문자는 unsigned, 소문자는 signed」 → 정수 칸에 한정(`f` · `d` · `s` · `?` 는 상관없다) | [`struct` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/struct.rst)의 포맷 문자 표(`f` float · `d` double · `s` char[] · `?` _Bool) | 고침 |
| 2-summary 「구현 세부사항」 표 다섯 줄 | 사실 | `(확인 필요)` 다섯 → 문서와 실행 | 같은 문서의 접두사 표(`=` · `<` · `>` · `!` 의 Size 가 standard, Alignment 가 none) · "No padding is added when using non-native size and alignment, e.g. with '<', '>', '=', and '!'." · "the packed representation uses the IEEE 754 binary32, binary64 or binary16 format (for 'f', 'd' or 'e' respectively), regardless of the floating-point format used by the platform" · `iter_unpack` 의 "versionadded:: 3.4" · `Struct`: "Creating a ``Struct`` object once and calling its methods is more efficient than calling module-level functions with the same format since the format string is only compiled once." · 실행: `calcsize('@l')` 8 · `calcsize('=l')` 4 · `python3 -m timeit` 으로 잰 값(모듈 함수 57 ~ 59나노초 · `Struct` 50나노초) | 고침 |
| 2-summary 「더 들어가면」 | 사실 | `(확인 필요)` 일곱 → 문서와 실행 · 두 줄을 보탬(차례에 따라 달라지는 `@` 의 크기 · `unpack_from` 도 모자라면 실패) | 같은 문서: "The buffer's size in bytes must be a multiple of the size required by the format" · "Padding is only automatically added between successive structure members. No padding is added at the beginning or the end of the encoded struct." · "it is better to use a zero-repeat format like ``'0l'``" · "The compiled versions of the most recent format strings passed to the module-level functions are cached, so programs that use only a few format strings needn't worry about reusing a single Struct instance." · 실행: `unpack requires a buffer of 3 bytes` · `'B' format requires 0 <= number <= 255` · `argument for 's' must be a bytes object` · `iterative unpacking requires a buffer of a multiple of 4 bytes` · `pack('>BxH', 1, 2)` 가 `01000002` · `e` 로 담은 `3.14` 가 `3.140625` · `calcsize('llh')` 18 · `calcsize('llh0l')` 24 · `calcsize('@hi')` 8 · `calcsize('@ih')` 6 · `memoryview` 와 `mmap` 에 `pack_into` · `bytes` 에 `pack_into` 하면 `TypeError` | 고침 |
| 3-answer 정답 10 | 질문정답 | 「(두 흐름을 견준 것은 원본에 근거 없음 — 추론)」 → 두 흐름이 같은 목록을 내는 것을 돌려 확인 | 실행: `Struct('>ff').iter_unpack(buf)` 와 `i * size` 마다의 `unpack_from` 이 같다 | 고침 |
| 2-summary:315 | 이해 | 「관련 자료」 목록과 `## 용어 풀이` 제목 사이에 빈 줄이 없었다 → 빈 줄 하나(제목 줄은 그대로) | 다른 주제의 꼴 | 고침 |
| 2-summary 「문법」의 포맷 문자 표 | 구조 | 표의 「크기」가 표준 크기라는 것이 표 아래 「구현 세부사항」에만 있다 — 표에 네이티브 크기 열(`l` 의 4 와 8 같은 차이)을 더하거나 표 머리에서 밝히는 안 | 위 문서와 실행 | 제안 |
| 3-answer 정답 8 | 사실 | 빅 엔디안 플랫폼에서 `=` 가 `>` 와 같다는 것은 문서의 표로만 확인했다(빅 엔디안 기계에서 돌리지 못했다) | 같은 문서의 접두사 표(`=` 는 native byte order) | 확인하지 못함 |

`'10s'` 에 긴 바이트를 넣으면 조용히 잘리는 것(`pack('4s', b'Hello!!')` 이 `b'Hell'`) · 길이가 긴 바이트도 `unpack` 이 받지 않는 것(정답 6) · 포맷 가운데의 접두사가 `bad char in struct format` 인 것 · 공백이 든 `'> H 4s f'` 가 그대로 도는 것 · `f` 로 담은 `3.14` 가 `==` 로 같지 않고 `d` 는 같은 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 15 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-testing-deep/02-pytest-parametrize

본 것: `2-summary.md` 343줄 · `1-question.md` 191줄 · `3-answer.md` 274줄(셋 다 끝까지 읽음). 정답 코드를 `pytest -v` 로 돌려 36개가 통과하는 것(질문 글의 「6 + 8 + 5 + 2 + 3 + 2 + 10 = 36」)과 `python` 직접 실행의 요약 문장을 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 8」 · 「구현 세부사항」 표 | 사실 | 「`\uXXXX` 꼴로 보여 줄 수 있다 (확인 필요)」 → 문서의 기본 동작 · 돌린 줄 · 끄는 설정과 문서의 경고 | [pytest 문서 `reference`](https://github.com/pytest-dev/pytest/blob/main/doc/en/reference/reference.rst) `disable_test_id_escaping_and_forfeit_all_rights_to_community_support`: "pytest by default escapes any non-ascii characters used in unicode strings for the parametrization because it has several downsides." · "versionadded:: 4.4" · "this might cause unwanted side effects and even bugs depending on the OS used and plugins currently installed, so use it at your own risk" · 실행: `test_email_validation[\uc815\uc0c1_\uc774\uba54\uc77c]` · 설정 뒤 `test_email_validation[정상_이메일]` | 고침 |
| 2-summary 「동작 방식 (2)」 | 사실 | 그림의 조합 목록이 도는 차례처럼 읽힌다 → 실제 차례와 이름(`test_power[0-2]` · `[0-10]` · `[1-2]` …)을 보탬 | 실행(pytest 9.2.0) · [pytest 문서 `how-to/parametrize`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/parametrize.rst): "exhausting parameters in the order of the decorators" | 고침 |
| 2-summary 「어디서 틀리나 1」 · 3-answer 정답 4 | 사실 | `ids` 가 케이스와 어긋난다는 말에 한정을 보탬 — 길이가 다르면 모으는 단계의 오류, 조용히 어긋나는 것은 길이가 같을 때 | 실행: `2 parameter sets specified, with different number of ids: 1` | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 | 사실 | `(확인 필요)` 여섯 → 실행(자동 이름의 꼴 `d0` · 100자를 넘는 문자열의 `s2` · 예외 클래스의 이름 · `ids` 함수 · `indirect=["a"]` · `'SubRequest' object has no attribute 'param'` · 케이스 하나의 `XFAIL` · `params` 를 준 fixture 의 네 케이스) | 실행(pytest 9.2.0) · 같은 `reference` 의 `parametrize_long_str_id_strategy`: "Values over 100 characters are replaced with ``<argname><index>``" · "versionadded:: 9.1" | 고침 |
| 2-summary 「동작 방식 (3)」 | 이해 | `"user@.com"` 이 맞지 않는 까닭의 문장이 뜻이 통하지 않았다(「점 앞에 와야 할 글자 하나 이상을 채울 다른 점이 없어」) → 두 경우로 갈라 풀고, 점이 둘인 `"user@..com"` 은 맞는다는 것을 보탬 | 실행: `re.match` 가 `user@.com` 에 `None`, `user@..com` 에 일치 | 고침 |
| 3-answer:10 · 21 · 33 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: 여섯 줄(`test_pair[a-1]` … `[b-3]`) · `assert 1 in (10, 20)` · 열 케이스 통과와 `(2, "infant")` 만의 실패 | 고침 |
| 3-answer 정답 6 · 8 | 질문정답 | 실패 문구(`Failed: DID NOT RAISE ZeroDivisionError`)를 보태고, 「(첫 `assert` 실패에서 멈춘다는 점은 추론)」 → 돌려 확인 | 실행 | 고침 |
| 3-answer 의 정답 코드 | 구조 | `test_age_category` 의 목록에 `(2, "infant")` · `(3, "child")` 가 빠져 있다는 것을 정리 글과 정답 3 이 짚지만 정답 코드는 그대로다 — 두 줄을 넣은 판을 나란히 싣는 안 | 실행: 두 줄을 넣으면 바꾼 `categorize` 가 드러난다 | 제안 |

`"a" / 1` 에 `ValueError` 를 기대하면 `TypeError` 가 퍼져 실패하는 것(정답 6) · `indirect` 를 뺀 케이스가 fixture 를 거치지 않는 것(정답 2)도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 6 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-testing-deep/03-pytest-mock

본 것: `2-summary.md` 365줄 · `1-question.md` 250줄 · `3-answer.md` 521줄(셋 다 끝까지 읽음). 정답 코드와 원본 예제를 `pytest -v` 로 돌려 여덟 개가 통과하는 것을 보았고, 질문 3 의 `mymodule.py` 를 만들어 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (7)」 · 3-answer 정답 5 | 사실 | `PropertyMock` 이 읽기를 호출처럼 다룬다 「(추론)」 → 문서의 말 · 읽은 뒤 `assert_called_once_with()` 가 통과 | [`unittest.mock` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/unittest.mock.rst) `PropertyMock`: "A mock intended to be used as a property, or other descriptor, on a class." · "Fetching a PropertyMock instance from an object calls the mock, with no args." · 실행 | 고침 |
| 2-summary 「어디서 틀리나 5」 | 사실 | 인스턴스에 걸었을 때와 `new_callable` 을 뺐을 때의 실제 결과를 보탬 | 실행(Python 3.12.3): `AttributeError: property 'debug_mode' of '…Config' object has no deleter` · 읽은 값이 `MagicMock` 객체 | 고침 |
| 2-summary 「동작 방식 (3)」 | 사실 | `assert_has_calls` 「차례대로 불렸는지」 → 붙어서 이 차례로 · 앞뒤의 다른 호출은 괜찮다 | 같은 문서: "If *any_order* is false then the calls must be sequential. There can be extra calls before or after the specified calls." | 고침 |
| 2-summary 「더 들어가면」 여덟 줄 | 사실 | `(확인 필요)` 여덟 → 문서와 실행. 「최근 버전은 … 어느 버전부터인지는 (확인 필요)」 → `assert` · `assret` 는 3.5, 나머지 셋은 3.10 부터 | 같은 문서: `side_effect` "until the iterable is exhausted and a StopIteration is raised" · "If the function returns DEFAULT then the mock will return its normal value (from the return_value)." · "If *any_order* is true then the calls can be in any order, but they must all appear in mock_calls." · "the decorators are applied from the bottom upwards" · `unsafe` 의 "versionadded:: 3.5" · CPython 3.9 와 3.10 의 `Lib/unittest/mock.py` 가 견주는 머리말 · `wraps`: "calling the Mock will pass the call through to the wrapped object (returning the real result)" · [pytest-mock 문서](https://github.com/pytest-dev/pytest-mock/blob/main/docs/usage.rst): "The ``mocker.spy`` object acts exactly like the original method in all cases, except the spy also tracks function/method calls, return values and exceptions raised." · 실행: `return_value` 를 빠뜨린 `register` 의 `ValueError` · `[call(1), call(3)]` 과 `[call(2), call(1)]` 의 실패 · 겹친 `@patch` 의 인자 차례 · `create_autospec` 의 `AttributeError` 와 `TypeError` · `spy_return`(pytest-mock 3.17.0) | 고침 |
| 3-answer:10 · 22 · 36 | 질문정답 | 정답 1 · 2 · 3 의 「예상」 → 돌려 확인한 「결과」 | 실행: `(10, 20, 11, 2)` · `create_user.call_count == 0` · `patch('os.path.exists')` 안에서 `mymodule.has_config()` 뒤 mock 의 호출 0번(`import os.path` 로 쓰는 모듈은 1번) | 고침 |
| 2-summary 전체 | 구조 | 주제의 이름이 `pytest-mock` 인데 플러그인의 `mocker` 가 「더 들어가면」 한 줄뿐이다 — `mocker.patch` · `mocker.spy` 를 보이는 절을 더하는 안. 「동작 방식 (6)」의 경로 규칙은 `python-stdlib/14-unittest` 「어디서 틀리나 3」 · `python-patterns/13-testing-patterns` 와 겹친다 — 서로 가리키게 하는 안 | 읽어서 대조 | 제안 |

`ANY` 가 `timestamp` 자리만 봐주고 `name` 이 다르면 실패하는 것 · 마지막 호출만 보는 `assert_called_with`(정답 7) · `return_value` 에 리스트를 주면 매번 리스트 전체가 돌아오는 것(정답 6) · 두 번 불린 mock 의 `assert_called_once_with` 가 `Expected 'f' to be called once. Called 2 times.` 로 실패하는 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 4 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 10 의 출처 대조

고친 것을 새로 받은 출처 원문과 실행으로 다시 견주었다(pytest 9.2.0 · pytest-mock 3.17.0 을 따로 받아 Python 3.12.3 으로 돌렸고, `unittest.mock` 은 CPython 3.4 ~ 3.14 의 소스도 견주었다). 다음 자리를 바로잡았고, 위 표도 고친 뒤의 내용이다.

- `14-unittest` 2-summary 「더 들어가면」 · `03-pytest-mock` 2-summary 「더 들어가면」 — 다섯 머리말을 모두 「3.5 부터」라고 적은 것은 틀렸다. 3.5 가 막은 것은 `assert` · `assret` 둘이고, `asert` · `aseert` · `assrt` 는 3.10 에 더해졌다.
- `14-unittest` 2-summary 「어디서 틀리나 3」 — `import b` 로 쓰는 모듈은 `'b.f'` 를 「고쳐야 한다」는 지나쳤다. 원본의 `'a.b'` 도 모듈 이름을 통째로 바꿔 먹힌다(돌려 확인). 앞줄의 「`'b.…'` 가 아니라」와도 어긋나 함께 고쳤다.
- `02-pytest-parametrize` 2-summary 「더 들어가면」 — 문자열은 값을 이름으로 쓴다는 말에 100자를 넘는 문자열의 예외(pytest 9.1 부터의 기본)를 보탰다.
- `20-struct-pack` 2-summary 「구현 세부사항」 표 — 적힌 시간(0.14초 · 0.09초)이 다시 재면 나오지 않았다. 누구나 다시 돌릴 수 있는 `python3 -m timeit` 의 값으로 바꿨다.

### 묶음 10 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험(450)과 동기화 시험(35) 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(29 · 30 · 21 · 17 · 27)와 `3-answer.md` 의 `### N.` 수(10 · 10 · 10 · 9 · 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯 모두 `origin/main` 과 같다).
- 정리 글에서 바뀐 줄: 18 · 12 · 13 · 9 · 11 줄을 고치거나 지웠고 26 · 17 · 16 · 13 · 12 줄이 들어왔다 — 모두 사실을 확정하거나 보탠 줄이고 다듬기만 한 줄은 없다.
- 커밋: 주제마다 하나씩.

### 다음 묶음이 알아야 할 것

- 「~ 라고 알려져 있다 (확인 필요)」 가운데 이 묶음에서 틀렸거나 좁았던 것: 「`approx` 는 상대 · 절대 가운데 큰 쪽을 쓴다」(`abs` 만 주면 상대 오차를 보지 않는다) · 「`scope` 는 넷 중 하나」(`package` 가 있다) · 「대문자는 unsigned」(정수 칸에서만) · 「`unittest.py` 로 저장하면 `TestCase` 를 못 찾는다」(둘째 import 에서 `ModuleNotFoundError`) · 「`ids` 가 조용히 어긋난다」(길이가 다르면 pytest 가 오류로 알린다).
- 원본의 `# 출력:` 주석은 실제 출력이 아닌 경우가 많다 — 14 는 수(15 대 16) · 차례 · 줄의 꼴이 모두 달랐고, 15 는 괄호 안의 설명 줄이었다. pytest · unittest 로 도는 예제는 「실행하지 않음」이라 적혀 있어도 저장소 밖의 pytest 로 돌려 볼 수 있다.
- `'__main__.이름'` 을 `patch` 하는 예제는 pytest 로 돌리면 그 테스트만 실패한다(그때의 `__main__` 은 pytest 의 시작 모듈이다) — 같은 꼴의 예제가 다른 주제에 있으면 같은 한정이 필요하다.
- `assert_has_calls` 를 「차례대로 불렸는지」로만 푼 글이 여럿이다 — 문서의 말은 「붙어서(sequential)」이고 사이에 다른 호출이 끼면 실패한다. `python-testing-deep/07-test-doubles` · `08-test-patterns` 에 같은 문장이 있는지 본다.
- pytest 9 는 `unittest` 의 `subTest` 를 따로 세어 요약에 `4 subtests passed` 처럼 적고, `xfail_strict` 설정의 이름이 `strict_xfail` 로 바뀌었다(옛 이름도 받는다) — 옛 이름을 적은 글은 틀린 것이 아니다.
- pytest 문서의 `approx` 설명은 `doc/` 이 아니라 `src/_pytest/approx.py` 의 문서 문자열에 있다(`python_api.py` 는 지금 `main` 에 없다).
- 다른 영역에 알릴 것: `patch` 의 경로 규칙(「찾는 곳을 고친다」와 `import a` 일 때의 반대 경우) · `assert` · `assret` 오타가 3.5 부터(나머지 셋은 3.10 부터) 막힌 것 · pytest 가 ASCII 아닌 `ids` 를 이스케이프하는 것은 `languages/python` 의 테스트 글에 같은 사실이 있을 수 있다. `struct` 의 표준 크기와 네이티브 정렬 · 네트워크 바이트 순서는 `cs/network` · `cs/os` 의 바이트 순서 글과 같은 사실이다.

## 묶음 11 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `b06f1add8`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-testing-deep/` 의 다섯(pytest 마커 · 테스트 더블 · 테스트 패턴 · 코드 커버리지 · Property 기반 테스트)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 예순 자리 남짓을 pytest 저장소의 문서(`main` 가지) · Python 문서(3.14 가지의 `unittest.mock` · `sys`) · coverage.py 저장소의 문서와 변경 기록 · pytest-cov 저장소의 문서 · hypothesis 6.179.0 의 소스 · xUnit Patterns 웹판과 실행으로 확인했다. 다섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64). 바깥 라이브러리는 저장소 밖에 받아 돌렸다 — pytest 9.2.0 · pytest-cov 7.1.0 · coverage 7.18.1 · hypothesis 6.179.0(받은 날 PyPI 의 최신판). 다섯 주제의 정답 코드는 `python` 과 `pytest` 로 처음부터 끝까지 돌렸고, 원본 예제의 조각을 따로 싣는 세 주제(07 · 08 · 11)는 그 조각도 돌려 정답 코드와 출력 · 테스트 결과가 같은 것을 보았다. 글 머리의 「실행하지 않음」 기록 줄과 「실행 검증」 표는 그때의 기록이고 `metadata.md` 와 짝이라 고치지 않았다. 정답 코드와 원본 예제의 코드 블록은 고치지 않았다. 다섯 주제에 `4-study.md` 는 없다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-testing-deep/06-pytest-markers

본 것: `2-summary.md` 420줄 · `1-question.md` 217줄 · `3-answer.md` 279줄(셋 다 끝까지 읽음). 정답 코드를 `python` 과 `pytest -v -rsxX` 로 돌리고, `-m` 식 다섯과 「더 들어가면」의 옵션들을 작은 테스트 파일로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 1」 · 「구현 세부사항」 표 · 3-answer 「풀이 요점」 | 사실 | 미등록 마커에 「경고가 날 것이다 (추론)」 · 「경고의 정확한 이름은 (확인 필요)」 → `PytestUnknownMarkWarning` 이 데코레이터 줄마다 네 줄(`slow` 둘 · `integration` 둘)이고 판정과 종료 코드는 그대로 | 실행(pytest 9.2.0): `PytestUnknownMarkWarning: Unknown pytest.mark.slow - is this a typo?` · [pytest 문서 `how-to/mark.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/mark.rst): "Unregistered marks applied with the ``@pytest.mark.name_of_the_mark`` decorator will always emit a warning in order to avoid silently doing something surprising due to mistyped names." | 고침 |
| 2-summary 「어디서 틀리나 3」 · 3-answer 정답 1 · 「풀이 요점」 | 사실 · 질문정답 | `(-1, 1)` 케이스가 「XPASS 가 된다 (추론)」 · 정답 1 의 「예상」 → 돌린 결과(`[1-1] PASSED` · `[0-0] SKIPPED` · `[-1-1] XPASS` · `[2-4] PASSED` · 종료 코드 0 · 요약 `8 passed, 4 skipped, 2 xfailed, 1 xpassed, 4 warnings`) | 실행 | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | `sys.platform` 의 값 `(확인 필요)` → 문서의 표 | [`sys` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/sys.rst)의 `sys.platform` 표: macOS ``'darwin'`` · Windows ``'win32'`` | 고침 |
| 2-summary 「더 들어가면」 `-k` | 사실 | 「테스트 이름(함수 · 클래스 이름 등)의 부분 문자열」 → 키워드(자신의 이름 · 파일과 클래스의 이름 · 마커의 이름)에 맞춘다 — `-k slow` 는 `slow` 마커가 붙은 테스트도 고른다 | [pytest 문서 `example/markers.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/example/markers.rst): "A test's own name is only one of its keywords. The others are: the names of the test's parents, usually the file and class it is in … the names of the markers applied to it or to its parents" · 실행: `-k slow` 가 `test_heavy_computation` · `test_full_workflow` 를 고른다 | 고침 |
| 2-summary 「더 들어가면」 `xfail_strict` | 낡음 | `xfail_strict = true` `(확인 필요)` → pytest 9 의 문서는 `strict_xfail` 이라는 이름으로 싣고 9.2.0 은 두 이름을 다 받는다 | [pytest 문서 `how-to/skipping.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/skipping.rst): "You can change the default value of the ``strict`` parameter using the ``strict_xfail`` ini option" · 실행: 두 이름 모두 XPASS 를 `[XPASS(strict)]` 실패로 바꾼다 | 고침 |
| 2-summary 「더 들어가면」 나머지 여섯 줄 | 사실 | `(확인 필요)` 여섯 → `--strict-markers` 의 오류 문구와 `strict_markers` 설정 · `--runxfail` · `raises` · `run=False` 의 `[NOTRUN]` · `--markers` 가 내장 · 플러그인 마커까지 보이는 것 · 파일 경로를 직접 주면 모이고 폴더만 주면 모이지 않는 것 | 같은 `skipping.rst`: "Then the test will be reported as a regular failure if it fails with an exception not mentioned in ``raises``." · "If a test should be marked as xfail and reported as such but should not even be executed, use the ``run`` parameter as ``False``" · "you can force the running and reporting of an ``xfail`` marked test as if it weren't marked at all" · `reference.rst`: "Show all available markers (builtin, plugin, and per-project markers defined in configuration)." · 실행(pytest 9.2.0) | 고침 |
| 3-answer 정답 2 · 3 · 9 | 질문정답 | 「예상」 → 「결과」(정답 3 의 `-m` 식 셋, 정답 9 의 출력) | 실행 | 고침 |
| 3-answer 정답 2 의 macOS 쪽 | 질문정답 | 조건부 xfail 이 macOS 에서 XPASS 인 것은 돌리지 못했다 — 조건 없는 xfail 을 붙인 `assert True` 가 `XPASS` 인 것으로 대신 확인했다고 정답에 적었다 | macOS 기계 없음 | 확인하지 못함 |
| 2-summary 「동작 방식」 | 구조 | 정답 코드를 실제로 돌린 요약(`8 passed, 4 skipped, 2 xfailed, 1 xpassed`)과 `-rsxX` 의 이유 줄을 보이는 실행 결과 절을 더하는 안 — 지금은 판정 기호만 있고 실제 보고의 꼴이 없다 | 실행 | 제안 |

`strict=True` 인 xfail 이 통과하면 `[XPASS(strict)]` 로 실패하는 것 · `importorskip` 이 `minversion` 보다 낮은 판을 건너뛰는 것(`module 'fakenp' has __version__ '1.19', required is: '1.20'`) · `pytest.skip()` 뒤의 줄이 돌지 않는 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 7 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-testing-deep/07-test-doubles

본 것: `2-summary.md` 392줄 · `1-question.md` 244줄 · `3-answer.md` 538줄(셋 다 끝까지 읽음 — 정답의 원본 예제 조각은 돌려서 정답 코드와 견주었다). 정답 코드와 원본 조각을 `python` 과 `pytest` 로 돌려 다섯씩 통과하는 것을 보고, 질문 1 · 2 · 3 · 4 · 7 · 9 를 테스트로 옮겨 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (5)」 | 이해 | 「감싸지 않은 메서드(`multiply`)」 → 「예제가 부르지 않은 메서드(`multiply`)」 — `wraps` 는 객체를 통째로 감싸므로 감싸지 않은 메서드는 없다 | [`unittest.mock` 문서](https://github.com/python/cpython/blob/3.14/Doc/library/unittest.mock.rst): "*wraps*: Item for the mock object to wrap. … Attribute access on the mock will return a Mock object that wraps the corresponding attribute of the wrapped object" · 실행(질문 4) | 고침 |
| 2-summary 「어디서 틀리나 2 · 5 · 6」 · 3-answer 정답 5 | 사실 | `(추론)` 넷 → 두 번 불린 Mock 의 실패 문구 · `reduce_stock("P1", 99)` 뒤 재고 `-89` · 문서가 적는 `wraps` 의 동작 | 실행(Python 3.12.3): `Expected 'check_stock' to be called once. Called 2 times.` · 같은 문서: "calling the Mock will pass the call through to the wrapped object (returning the real result)" | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | `unittest.mock` 이 들어온 버전 `(확인 필요)` → 3.3 | 같은 문서 머리의 "versionadded:: 3.3" | 고침 |
| 2-summary 「더 들어가면」 Meszaros | 사실 | 「널리 퍼진 분류로 알려져 있다 (확인 필요)」 → 책의 분류이고 「Test Double」도 그 책의 이름 · 그 책의 Test Spy 에는 진짜 구현을 실행한다는 조건이 없다 · Dummy 는 엄밀히는 테스트 더블이 아니라고 적는다 | [xUnit Patterns 웹판 「Test Double」](http://xunitpatterns.com/Test%20Double.html): "a Dummy Object isn't really a Test Double per se" · "which may be as simple as a null object reference" · [「Test Spy」](http://xunitpatterns.com/Test%20Spy.html): "The Test Spy is designed to act as an observation point by recording the method calls made to it by the SUT as it is exercised." · [Fowler 「Mocks Aren't Stubs」](https://martinfowler.com/articles/mocksArentStubs.html): "Meszaros uses the term Test Double as the generic term for any kind of pretend object used in place of a real object for testing purposes." | 고침 |
| 2-summary 「더 들어가면」 나머지 다섯 줄 | 사실 | `(확인 필요)` 다섯 → `spec` 과 `create_autospec` 이 막는 것의 차이 · 막는 머리말 다섯과 들어온 판 · `__bool__` 의 기본값 · `patch` 가 되돌리는 때 · `-s` 없이는 모듈 최상위 `print` 도 보이지 않는 것 | 같은 문서: "Accessing any attribute not in this list will raise an AttributeError." · "accessing any attribute whose name starts with *assert*, *assret*, *asert*, *aseert* or *assrt* will raise an AttributeError" · "``__bool__``: ``True``" · "the patch is undone" · 실행: `Mock object has no attribute 'sned'` · `TypeError: missing a required argument: 'b'` · `MagicMock(spec=…)` 이 인자 하나짜리 호출을 받는 것 · `pytest` 와 `pytest -s` 의 출력 | 고침 |
| 3-answer 정답 1 · 2 · 3 · 4 · 10 | 질문정답 | 「예상」 → 「결과」(정답 4 에 실패 문구 `Expected 'add' to be called once. Called 2 times.`) | 실행 | 고침 |
| 2-summary 「동작 방식 (5)」 · 「용어 풀이」 | 구조 | 이 글의 Spy(진짜를 실행하며 기록)가 Meszaros 의 Test Spy 보다 좁다는 것을 지금은 「더 들어가면」에만 적었다 — (5) 절의 정의 상자에 한 줄로 올리는 안. `assert_called_once_with` 로 뒤에 검증하는 이 글의 Mock 은 그 책의 말로는 Test Spy 에 가깝다는 것도 함께 | 위 웹판 | 제안 |

`MagicMock(return_value="PAY")` 의 `charge(...)` 가 `MagicMock` 객체를 돌려주는 것(정답 9) · 없는 상품의 `check_stock` · `get_price` · `place_order`(정답 7) · 빈 클래스와 `None` 의 `AttributeError`(「어디서 틀리나 4」) · 비교표의 세로줄이 한글 때문에 어긋나는 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 6 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-testing-deep/08-test-patterns

본 것: `2-summary.md` 330줄 · `1-question.md` 219줄 · `3-answer.md` 515줄(셋 다 끝까지 읽음 — 정답의 원본 예제 조각은 돌려서 정답 코드와 견주었다). 정답 코드와 원본 조각을 `python` 과 `pytest -v` 로 돌리고, 질문 1 · 2 · 3 을 테스트로 옮겨 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 1-question 실습 1 「확인 방법」 | 질문정답 | 「테스트 13개가 모두 통과하는지」 → 12개 | 실행(pytest 9.2.0): `12 passed` — `TestAAAPattern` 3 · `TestGivenWhenThen` 3 · `TestIsolation` 2 · `TestOneConcept` 4. 시작 코드의 테스트 메서드도 열둘이다 | 고침 |
| 2-summary 「어디서 틀리나 6」 · 「구현 세부사항」 표 · 3-answer 「풀이 요점」 | 사실 | 「이 값에서는 맞아떨어진다고 추론하지만 (확인 필요)」 → `900000.0` 으로 맞아떨어지고, 같은 식의 1000원 · 7% 는 `929.9999999999999` 라 `== 930` 이 거짓 | 실행(Python 3.12.3) | 고침 |
| 2-summary 「더 들어가면」 `pytest-randomly` | 이해 | 「`pytest -p no:randomly` 같은 플러그인 이름이나 `pytest-randomly` 는 테스트 순서를 섞어」 — 섞는 것은 플러그인이고 `-p no:randomly` 는 그것을 끄는 명령이라 뜻이 거꾸로 읽혔다 → 둘을 갈라 적음 | [pytest-randomly README](https://github.com/pytest-dev/pytest-randomly/blob/main/README.rst): "Randomly shuffles the order of test items. This is done first at the level of modules, then at the level of test classes (if you have them), then at the order of functions." · "To disable it altogether, you can use the ``-p`` argument, for example: pytest -p no:randomly" | 고침 |
| 2-summary 「더 들어가면」 나머지 넷 | 사실 | `(확인 필요)` 넷 → `approx` 가 위의 어긋난 값을 받는 것 · fixture 범위에 `package` 를 보탬(문서의 다섯 값) · 나머지 둘은 같은 폴더의 글로 이음 | [pytest 문서 `how-to/fixtures.rst`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/fixtures.rst): "Possible values for ``scope`` are: ``function``, ``class``, ``module``, ``package`` or ``session``." · 실행: `929.9999999999999 == pytest.approx(930)` 이 참 | 고침 |
| 3-answer 정답 1 · 2 · 3 | 질문정답 | 「예상」 → 「결과」(`5 49000` · `49000.0` 과 `0.0` · `assert 1 == 0`) | 실행 | 고침 |
| 2-summary 「동작 방식 (7)」 | 구조 | 한 절에 FIRST · 테스트 피라미드 · 좋은 테스트의 조건 · 두 가지 실행 넷이 들어 있다 — 실행 방식(`pytest` 대 `python`)을 따로 떼는 안. FIRST 와 피라미드의 출처(책)를 다는 안은 책을 열지 못해 적지 않았다 | 읽어서 대조 | 제안 |

`with pytest.raises` 밖에서 부른 `apply_discount(150)` 이 테스트를 깨는 것 · 같은 이름 둘이 `remove_item` 한 번에 다 사라지는 것 · `TestOneConcept.__doc__` 이 첫 문자열 하나뿐인 것 · `match` 가 `re.search` 로 견주는 것(pytest 소스의 문서 문자열)도 확인했다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 6 · 질문정답 6 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-testing-deep/10-coverage

본 것: `2-summary.md` 395줄 · `1-question.md` 204줄 · `3-answer.md` 317줄(셋 다 끝까지 읽음). 정답 코드를 `test_calculator.py` 로 저장해 `pytest --cov=. --cov-branch --cov-report=term-missing` 으로 돌리고, 질문 2 · 3 · 4 와 제외 패턴 · 설정 파일의 여러 꼴을 작은 모듈로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 3」 · 3-answer 정답 8 | 사실 | `"pass"` 패턴이 다른 줄까지 「빠질 수 있다 (확인 필요)」 → 빠진다 — 매개변수에 `password` 가 든 `def` 줄이 걸리면 함수가 통째로 빠져, 작은 모듈에서 실행 가능한 줄 12줄 · 50% 가 3줄 · 100% 가 된다. 줄을 고정한 `^\s*pass\s*$` 는 `pass` 만 있는 줄만 뺀다 | [coverage.py 문서 `config.rst`](https://github.com/coveragepy/coveragepy/blob/main/doc/config.rst) `[report] exclude_lines`: "A list of regular expressions. Any line of your source code containing a match for one of these regexes is excluded from being reported as missing." · 실행(coverage 7.18.1) | 고침 |
| 2-summary 「동작 방식 (5)」 | 사실 | (보탬) `exclude_lines` 를 쓰면 기본 패턴이 통째로 바뀌어, 목록에 `"pragma: no cover"` 를 다시 적지 않으면 그 주석이 듣지 않는다 | 같은 절: "If you use this option, you are replacing all the exclude regexes, so you'll need to also supply the "pragma: no cover" regex if you still want to use it." · 실행: 그 줄을 뺀 설정에서 `# pragma: no cover` 를 단 함수의 줄이 `Missing` 에 나온다 | 고침 |
| 2-summary 「어디서 틀리나 5」 | 사실 | `.coveragerc` 의 절 이름 `(확인 필요)` · TOML 의 `"\.\.\."` 를 「써야 할 수 있다 (확인 필요)」 → `.coveragerc` 에 `[tool.coverage.report]` 를 적으면 오류 없이 무시된다 · 큰따옴표 그대로면 `Unescaped '\' in a string` 으로 멈춘다 | 같은 `config.rst`: "Configuration must be within the ``[tool.coverage]`` section"(TOML 쪽) · 실행(coverage 7.18.1 · Python 3.12.3 의 `tomllib`) | 고침 |
| 2-summary 「어디서 틀리나 5」 | 낡음 | (보탬) coverage.py 7.10 부터 `...` 만 있는 줄은 기본으로 빠진다 | [coverage.py 문서 `excluding.rst`](https://github.com/coveragepy/coveragepy/blob/main/doc/excluding.rst): "Any line with only ``...`` in the code, for excluding placeholder function bodies." · "version-added:: 7.10 the ``...`` and ``TYPE_CHECKING`` defaults." | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | 블록 제외 `(확인 필요)` → 문서화된 동작 | 같은 `excluding.rst`: "If that line introduces a clause, for example, an ``if`` clause, or a function or class definition, then the entire clause is also excluded." | 고침 |
| 2-summary 「더 들어가면」 갈래 세기 | 사실 | 「arc 단위로 센다고 알려져 있다 … 5개와 다르게 셀 수 있다 (확인 필요)」 → `grade` 는 8 · `divide` 는 2 · 빠진 갈래의 표기 `2->4` | [coverage.py 문서 `branch.rst`](https://github.com/coveragepy/coveragepy/blob/main/doc/branch.rst): "Where a line in your program could jump to more than one next line, coverage.py tracks which of those destinations are actually visited" · 실행: JSON 리포트의 `num_branches` | 고침 |
| 2-summary 「더 들어가면」 함수 단위 표 · `exclude_also` | 낡음 | 「최근 버전의 HTML 리포트에 추가됐다는 이야기가 있다」 · 「최근 버전에 있다」 → 7.5.0(2024-04-23) · 7.2.0(2023-02-22) | [coverage.py 변경 기록](https://github.com/coveragepy/coveragepy/blob/main/CHANGES.rst) 7.5.0: "Added initial support for function and class reporting in the HTML report." · 7.2.0: "Added a new setting ``[report] exclude_also`` to let you add more exclusions" · `config.rst`: "This setting is preferred, because it will preserve the default exclude patterns" | 고침 |
| 2-summary 「더 들어가면」 나머지 셋 | 사실 | `(확인 필요)` 셋 → `pytest-cov` 와 `coverage.py` 의 관계 · 여러 프로세스의 결과를 합치는 두 길 · `mutmut` | [pytest-cov README](https://github.com/pytest-dev/pytest-cov/blob/master/README.rst): "All features offered by the coverage package should work" · [pytest-cov 문서 `xdist.rst`](https://github.com/pytest-dev/pytest-cov/blob/master/docs/xdist.rst): "Distributed testing with dist mode set to "load" will report on the combined coverage of all workers." · coverage.py `subprocess.rst`: "the :ref:`coverage combine <cmd_combine>` command to combine them together before reporting" · [mutmut README](https://github.com/boxed/mutmut): "Mutmut is a mutation testing system for Python" | 고침 |
| 3-answer 정답 1 · 2 · 3 · 4 · 「풀이 요점」 둘 | 질문정답 | 「예상」 → 「결과」 · 「실패할 것으로 읽힌다 (추론)」 → `1 failed, 10 passed` · 비율 61%(`Missing` 은 메인 가드의 줄들) · `coverage.py` 라는 파일 이름이 「꼬일 수 있다 (확인 필요)」 → `pytest --cov` 로 돌리면 `'coverage' is not a package` 로 멈춘다 | 실행(pytest 9.2.0 · pytest-cov 7.1.0 · coverage 7.18.1) | 고침 |
| 2-summary 「어디서 틀리나 4」 · 「문법」 | 구조 | 정답 코드를 그대로 재면 61% 라 원본이 권하는 `--cov-fail-under=80` 에 걸린다(메인 가드 안의 42문장이 분모에 든다) — 실제 리포트 표를 싣고 `"if __name__"` 제외와 잇는 절을 두는 안. 원본의 「함수 커버리지」는 `pytest-cov` 의 터미널 표에 칸이 없다는 것도 「문법」의 종류 표에 한 줄로 | 실행 | 제안 |

`--cov-fail-under=80` 이 테스트가 모두 통과해도 실패로 끝내는 것(`FAIL Required test coverage of 80% not reached. Total coverage: 66.67%` · 종료 코드 1) · `assert` 없이 부르기만 한 테스트가 줄을 채우는 것 · 브랜치를 켜면 `Branch` · `BrPart` 칸이 더해지는 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 7 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-testing-deep/11-property-testing

본 것: `2-summary.md` 366줄 · `1-question.md` 232줄 · `3-answer.md` 452줄(셋 다 끝까지 읽음 — 정답의 원본 예제 조각은 돌려서 정답 코드와 견주었다). 정답 코드를 `python` 과 `pytest` 로 세 번 돌리고, 질문 2 · 3 과 「문법」의 예 · 「더 들어가면」의 여섯을 테스트로 옮겨 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 4」 · 3-answer 정답 6 | 사실 | 「`a` 가 큰 정수면 실수로 바꾸는 순간 아래 자리가 잘리고」 → 오차는 몫과 곱의 반올림에서 오고 값의 크기에 비례한다 — `a` 가 실수로 정확히 옮겨지는 여섯 자리 수에서 이미 `1e-10` 을 넘는다(`a=548875, b=67` · hypothesis 가 보고한 `a=705991, b=85`). 「반례를 찾아낼 가능성이 높다」 → 원본 그대로 돌리면 대개 실패한다(100번 가운데 88번) | 실행(Python 3.12.3 · hypothesis 6.179.0): `assert 1.1641532182693481e-10 < 1e-10` · 저장된 반례 없이 100번 돌려 88번 실패 · 12번 통과, 반례는 매번 다르고 `a` 는 여섯~열일곱 자리 · 45만 아래에서 무작위 300만 쌍은 모두 통과 | 고침 |
| 2-summary 「어디서 틀리나 4」 | 사실 | `OverflowError` 「를 낼 수 있다 (확인 필요)」 → Python 은 낸다(`10**400 / 3`) · 다만 `st.integers()` 로 뽑은 2000개 가운데 가장 큰 값이 127비트라 이 예외는 보지 못했다고 한정 | 실행: `OverflowError: integer division result too large for a float` | 고침 |
| 2-summary 「어디서 틀리나 5」 · 3-answer 정답 7 | 사실 | `assume` 에 걸린 `@example` 을 「조용히 넘기는지 오류로 다루는지는 버전에 따라 (확인 필요)」 → 6.179.0 은 조용히 넘긴다 · 「건강 검사로 경고하거나 실패로 다룰 수 있다 (확인 필요)」 → 원본 테스트는 `FailedHealthCheck` 로 실패한다 | hypothesis 6.179.0 `core.py` 의 주석: "Odd though it seems, we deliberately support explicit examples that are then rejected by a call to `assume()`." · `_settings.py` 의 `filter_too_much`: "Check for when the test is filtering out too many test cases, either through use of assume or .filter" · 실행: `0 inputs were generated successfully, while 50 inputs were filtered out` · `st.integers(min_value=0)` 2000개 가운데 30 이하 1% | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | 기본 100회 `(확인 필요)` → `settings().max_examples == 100` · `deadline` 200밀리초 | 실행(hypothesis 6.179.0) · `_settings.py`: "Since Hypothesis generates 100 (by default) inputs per test execution" | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 | 사실 | `(확인 필요)` 여섯 → `.hypothesis/examples` · 서로게이트를 빼는 `st.text()` · `isclose` 와 `Fraction` 으로 다시 쓴 속성이 통과하는 것 · `stateful` · `st.data()` · `st.builds` | hypothesis 6.179.0 `strategies/_internal/core.py` 의 `text` 설명글: "The default alphabet strategy can generate the full unicode range but excludes surrogate characters because they are invalid in the UTF-8 encoding." · `data` 설명글: "Provides an object ``data`` with a ``data.draw`` function" · `configuration.py`: `Path.cwd() / ".hypothesis"` · 실행 | 고침 |
| 2-summary 「더 들어가면」 | 낡음 | (보탬) 원본의 `whitelist_categories` 는 옛 이름이고 지금 이름은 `categories` 다 — 6.179.0 은 옛 이름도 경고 없이 받는다 | 같은 `core.py` 의 `characters`: "these arguments are deprecated aliases for backwards compatibility" · 실행: 두 이름 모두 돈다 | 고침 |
| 3-answer 정답 1 · 2 · 3 · 8 · 「풀이 요점」 | 질문정답 | 「예상」 → 「결과」(`lst=[]` 와 `ValueError: max() iterable argument is empty`) · 「테스트가 실패하면」 → 대개 `2 failed, 7 passed` 이고 실패하는 둘이 나눗셈과 피보나치(나눗셈이 통과해 `1 failed, 8 passed` 인 때가 100번 가운데 12번) · 정답 8 의 `(추론)` 표시를 「원본에는 없는 이야기」로 | 실행(pytest 9.2.0 · hypothesis 6.179.0) | 고침 |
| 3-answer 의 정답 코드 · 2-summary 「어디서 틀리나 4 · 5」 | 구조 | 원본의 두 테스트가 그대로는 실패한다(나눗셈은 대개) — 상한을 둔 strategy(`st.integers(min_value=0, max_value=30)`)와 상대 오차로 고친 판을 정답 코드 옆에 나란히 싣는 안. `whitelist_categories` 를 `categories` 로 바꾼 판도 함께 | 실행: 고친 꼴 셋이 통과 | 제안 |

`@given` 에 `assert add(a, b) == 5` 를 쓰면 `a=0, b=0` 으로 줄어 실패하는 것 · `'L'` 분류가 `Ll` · `Lm` · `Lo` · `Lu` 의 글자를 만드는 것 · 「문법」의 `clamp` 예가 통과하는 것 · `fib(0) == 0` 도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 7 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 11 의 출처 대조

- 다섯 주제의 고친 자리를 출처(pytest · CPython · coverage.py · pytest-cov · pytest-randomly · mutmut 저장소의 문서, xUnit Patterns 웹판, Fowler 의 글)를 새로 받아 견주고, 정답 코드와 작은 테스트를 같은 판의 라이브러리로 처음부터 다시 돌렸다.
- 바로잡은 것 하나: `11-property-testing` 의 나눗셈 테스트를 「원본 그대로 돌리면 실패한다 · 반례는 여섯~여덟 자리」로 단정한 자리 셋(2-summary 「어디서 틀리나 4」 · 3-answer 정답 6 · 「풀이 요점」) → 대개 실패한다(100번 가운데 88번)로. 반례의 `a` 는 열일곱 자리까지 나왔다. 위 표도 맞추어 고쳤다.
- `08-test-patterns` 질문 글의 13개 → 12개는 다시 돌려 `12 passed` 를 보았다 — 맞다.

### 묶음 11 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험(450) 통과 · `gen_area_readme.py --check` 통과. 동기화 시험(35)은 첫 번에 한 건이 떨어졌고 이어서 세 번 다시 돌려 세 번 다 통과했다(시간을 재는 시험 — 글과 무관하다).
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(23 · 24 · 27 · 25 · 23)와 `3-answer.md` 의 `### N.` 수(9 · 10 · 10 · 10 · 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: `08-test-patterns/1-question.md` 의 실습 1 「확인 방법」 한 줄(13개 → 12개 — 틀린 수). 번호 붙은 질문의 글은 다섯 주제 모두 그대로다.
- 정리 글에서 바뀐 줄: 13 · 11 · 7 · 11 · 12 줄을 고치거나 지웠고 13 · 11 · 7 · 14 · 14 줄이 들어왔다 — 모두 사실을 확정하거나 보탠 줄이고 다듬기만 한 줄은 없다.
- 커밋: 주제마다 하나씩.

### 다음 묶음이 알아야 할 것

- 「실행하지 않음」이라 적힌 정답 코드가 실제로는 실패하는 주제가 둘이었다 — `10-coverage`(`1 failed, 10 passed`)와 `11-property-testing`(대개 `2 failed, 7 passed`). 글이 「실패할 것으로 읽힌다」고 적은 자리는 돌려서 수까지 확정한다.
- 내가 새로 쓴 일반화가 한 번 틀렸다 — 나눗셈 속성의 「가장 작은 반례」를 `b` 여섯 값으로만 찾고 적었다가, `b` 를 넓히자 더 작은 쌍이 나왔다. 「가장 작은」 같은 말은 찾은 범위를 함께 적거나 쓰지 않는다.
- 무작위 입력을 쓰는 테스트는 서너 번 돌린 결과로 「실패한다」고 적지 않는다 — 나눗셈 테스트를 세 번 돌려 세 번 실패한 것을 보고 그렇게 적었다가, 100번 돌리니 12번은 통과했다. 저장된 반례(`.hypothesis`)를 지우고 여러 번 돌려 비율을 센다.
- hypothesis 가 보고하는 반례는 돌릴 때마다 다를 수 있다(나눗셈 테스트) — 글에 반례를 적을 때는 「같은」을 붙이고 판을 적는다.
- 원본 설정 예의 `"\.\.\."` 처럼 TOML 로는 읽히지 않는 조각이 있다 — 설정 파일의 예는 `tomllib` 로 한 번 읽혀 본다.
- 다른 영역에 알릴 것: pytest 9 에서 `xfail_strict` 의 문서 이름이 `strict_xfail` 로 바뀐 것 · `-k` 가 마커 이름에도 맞는 것 · coverage.py 의 `exclude_lines` 가 기본 패턴을 지우는 것(`exclude_also` 는 7.2.0 부터) · hypothesis 의 `whitelist_categories` 가 `categories` 의 옛 이름인 것은 `languages/python` 의 테스트 글과 `python-patterns/13-testing-patterns` 에 같은 사실이 있을 수 있다. Meszaros 의 Test Spy 정의(진짜 구현의 실행을 요구하지 않는다)는 다른 언어의 테스트 더블 글(Mockito 의 `spy`)과 견줄 자리다.

## 묶음 12 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `3d2127674`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-web-deep/` 의 다섯(Django 시그널 · Django Admin · Django 테스팅 · Django + Celery · Flask Blueprint)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 예순 자리 남짓을 Django 저장소의 문서와 소스(`stable/6.1.x` 가지) · Django REST framework 문서 · pytest-django 문서 · factory_boy 문서와 변경 기록 · Celery 5.7.0 의 문서와 소스 · Flask 3.1.3 의 문서와 소스 · Python 문서(용어집 · 내장 자료형)와 실행으로 확인했다. 다섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64). 바깥 라이브러리는 저장소 밖에 받아 돌렸다 — Django 6.1.4 · Django REST framework 3.18.3 · pytest 9.2.0 · pytest-django 4.14.0 · factory_boy 3.3.3 · Celery 5.7.0 · Flask 3.1.3 · Flask-SQLAlchemy 3.1.1 · Flask-Migrate 4.1.0 · Flask-Cors 6.1.0(받은 날 PyPI 의 최신판). DB 는 SQLite 뿐이고, Celery 는 브로커와 결과 저장소를 메모리에 두고 같은 프로세스의 worker 로 돌렸다 — Redis · RabbitMQ 와 여러 프로세스의 worker 는 돌리지 못했고 그 부분은 문서로만 대조했다. 다섯 주제의 정답 코드와 원본 예제를 처음부터 끝까지 돌려 출력이 서로 같고 글에 실린 출력과도 같은 것을 보았다(02 는 `id` 값만 다르다). 원본이 문자열로만 찍는 진짜 Django · Celery · Flask 코드는 모델과 뷰를 만들어 실제 프레임워크에 옮겨 돌렸다. 글 머리의 실행 기록 줄과 「실행 검증」 표는 그때의 기록이고 `metadata.md` 와 짝이라 고치지 않았다. 정답 코드와 원본 예제의 코드 블록은 고치지 않았다. 다섯 주제에 `4-study.md` 는 없다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-web-deep/02-django-signals

본 것: `2-summary.md` 364줄 · `1-question.md` 306줄 · `3-answer.md` 601줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 출력이 같은 것을 보고(`id` 값 빼고), 질문 6 · 7 · 8 의 바꾼 꼴을 돌렸다. 실제 Django 6.1.4 에 모델 셋(`Order` · 그것을 상속한 모델 · 프록시 모델)을 만들어 시그널의 동작 열여섯 가지를 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 7」 · 「구현 세부사항」 표 | 사실 | `providing_args` 가 「4.0+ 에서 deprecated」인지 「불분명하다 (확인 필요)」 → 폐기 예고는 3.1, 제거는 4.0 — 4.0 부터는 쓸 수 없는 인자다(6.1.4 에서 `TypeError`) | [Django 3.1 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/3.1.txt): "The purely documentational ``providing_args`` argument for :class:`~django.dispatch.Signal` is deprecated." · [4.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/4.0.txt): "The ``providing_args`` argument for ``django.dispatch.Signal`` is removed." · 실행: `Signal.__init__() got an unexpected keyword argument 'providing_args'` | 고침 |
| 2-summary 「구현 세부사항」 표(수신자 순서) | 사실 | 실제 Django 가 순서를 약속하는지 `(확인 필요)` → 문서가 약속한다. 비동기 수신자가 섞이면 동기 · 비동기끼리 묶여 차례가 달라질 수 있다 | [Django 문서 `topics/signals`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/signals.txt): "All of the signal's receiver functions are called one at a time, in the order they were registered." · "an asynchronous receiver registered before a synchronous receiver may be executed after the synchronous receiver" · 실행 | 고침 |
| 2-summary 「구현 세부사항」 표(`sender` 비교) | 사실 | 실제 Django 의 비교 방식 `(확인 필요)` → `id(sender)` 를 열쇠로 찾는다 — 글자가 같아도 다른 객체인 문자열 발신자에는 반응하지 않는다 | Django 6.1.4 `django/dispatch/dispatcher.py`: `lookup_key = (_make_id(receiver), _make_id(sender))` · 실행: 리터럴로 건 수신자가 `''.join([...])` 로 만든 같은 글자의 문자열에 불리지 않았다 | 고침 |
| 2-summary 「구현 세부사항」 표(새 줄) | 사실 | (보탬) 실제 Django 의 `created` 는 pk 가 `None` 이었는지가 아니라 새 레코드를 만들었는지로 정해진다 | 실행: DB 에 없는 pk 를 직접 넣어 저장한 객체가 `created=True` 로 왔다 | 고침 |
| 2-summary 「동작 방식 (3)」 · 「언제 쓰고 언제 안 쓰나」 표 | 사실 | `post_delete` 는 「이미 pk 가 지워진 뒤」 → 시뮬레이션에서만 그렇다. 실제 Django 는 `post_delete` 수신자가 불릴 때까지 pk 를 남겨 두고 `delete()` 가 돌아온 뒤 `None` 으로 바꾼다 | Django 6.1.4 `django/db/models/deletion.py`: 맨 끝의 `setattr(instance, model._meta.pk.attname, None)` · 실행: `pre_delete` · `post_delete` 수신자 모두 `pk=1` 을 보았고 돌아온 뒤 `None` | 고침 |
| 2-summary 「어디서 틀리나 3」 | 사실 | (보탬) `DEBUG` 가 켜져 있으면 `connect` 가 `**kwargs` 없는 수신자를 `ValueError` 로 거절한다 | 같은 `dispatcher.py`: "Signal receivers must accept keyword arguments (**kwargs)." · 실행 | 고침 |
| 2-summary 「어디서 틀리나 4」 · 3-answer 정답 7 | 사실 | 실제 Django 의 동작은 「별개다(확인 필요)」 → 같다 — 상속한 모델과 프록시 모델의 저장은 `sender=Order` 수신자에 닿지 않는다 | Django 6.1.4 `django/db/models/base.py`: `cls = origin = self.__class__` · `pre_save.send(sender=origin, ...)` · 실행 | 고침 |
| 2-summary 「어디서 틀리나 5」 | 사실 | 수신자가 끝없이 자기를 부른다는 것 「(원본에 근거 없음 — 코드를 읽어 추론)」 → `RecursionError` 로 멈춘다 | 실행(Django 6.1.4) | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 | 사실 | `(확인 필요)` 여섯 → 약한 참조와 `weak=False` · 같은 함수는 한 번만 등록되는 것과 `dispatch_uid` 의 쓸모 · `send` 와 `send_robust` · `disconnect` 의 반환값 · `update()` 와 `bulk_create()` · `transaction.on_commit` | 같은 `topics/signals`: "Django stores signal receivers as weak references by default." · "Django identifies each receiver using its Python object identity and registers it only once." · "``send()`` does *not* catch any exceptions raised by receivers" · "The method returns ``True`` if a receiver was disconnected and ``False`` if not." · [`ref/models/querysets`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/querysets.txt): "the ``pre_save`` and ``post_save`` signals will not be sent" · [`topics/db/transactions`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/db/transactions.txt): "the callback will be discarded, and never called" · 실행 | 고침 |
| 2-summary 「더 들어가면」 | 낡음 | 비동기 수신자와 `asend` 가 「최근 Django 에 들어왔다 — 버전은 (확인 필요)」 → 5.0 · 6.1 부터는 `asyncio.TaskGroup` 으로 함께 돌린다 | [Django 5.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/5.0.txt): "The new :meth:`.Signal.asend` and :meth:`.Signal.asend_robust` methods allow asynchronous signal dispatch." · `topics/signals` 의 "versionchanged:: 6.1" | 고침 |
| 3-answer 정답 1 · 2 · 3 · 6 | 질문정답 | 「예상」 → 「결과」 · 정답 6 의 「(원본에 근거 없음 — 추론)」 → 영수증 · 재고 두 줄 뒤 `TypeError: notify_seller() got an unexpected keyword argument 'amount'` | 실행(Python 3.12.3) | 고침 |
| 2-summary 「동작 방식」 전체 | 구조 | 시뮬레이션과 실제 Django 가 갈리는 다섯 자리(`sender` 비교 · `created` 의 판정 · `post_delete` 때의 pk · 같은 함수의 겹친 등록 · `providing_args`)가 표와 「더 들어가면」에 흩어져 있다 — 「시뮬레이션과 실제 Django 의 차이」 표 하나로 모으는 안 | 위 실행 | 제안 |

질문 8(지운 객체를 다시 저장하면 `created=True`) · 질문 7 의 `sender` 를 비운 수신자 · `send` 가 돌려주는 쌍의 리스트도 돌려 보았다 — 글이 맞다. 질문 8 은 실제 Django 에서도 `created=True` 다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 5 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/03-django-admin

본 것: `2-summary.md` 354줄 · `1-question.md` 199줄 · `3-answer.md` 775줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 글에 실린 출력과 같은 것을 보았다. 원본이 문자열로 찍는 여섯 섹션의 Admin 코드를 Django 6.1.4 프로젝트(모델 여섯)에 옮겨 시스템 검사를 돌리고, 테스트 클라이언트로 목록 · 검색 · 필터 · 정렬 · 액션 넷을 불렀다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 4」 · 3-answer 「풀이 요점」 | 사실 | `return queryset` 이 빠지면 아무것도 안 고른 상태를 「처리하지 못한다」 → 실제 Django 는 `None` 을 거르지 않은 것으로 다뤄 깨지지 않는다. 적어 두는 것은 읽기 쉬움 때문이다 | Django 6.1.4 `django/contrib/admin/views/main.py`: `new_qs = filter_spec.queryset(request, qs)` · `if new_qs is not None: qs = new_qs` · [Django 문서 `ref/contrib/admin/filters`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/contrib/admin/filters.txt) 의 예제도 마지막 `return` 이 없다 · 실행: 그 줄을 뺀 필터로 목록에 상품 넷이 모두 나왔다 | 고침 |
| 2-summary 「구현 세부사항」 표(액션과 트랜잭션) | 사실 | 「트랜잭션 단위」가 「의심스럽다(확인 필요)」 → Django 는 액션을 트랜잭션으로 감싸지 않는다 | Django 6.1.4 `django/contrib/admin/options.py`: `transaction.atomic` 은 `changeform_view` · `delete_view` · `_save_formset` 에만 있다 · 실행: `update()` 뒤 예외를 던진 액션이 500 을 내고도 다섯 주문의 상태가 바뀐 채 남았다 | 고침 |
| 2-summary 「어디서 틀리나 8」 | 사실 | (보탬) 여섯 섹션을 실제 `admin.py` 에 옮기면 그대로는 돌지 않는 곳 셋 — 겹친 등록(`AlreadyRegistered`) · 섹션 5 의 `admin.E040` · 섹션 4 의 `admin.E039` | [Django 문서 `ref/checks`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/checks.txt): "**admin.E040**: ``<modeladmin>`` must define ``search_fields``, because it's referenced by ``<other_modeladmin>.autocomplete_fields``." · 실행: `The model Product is already registered in app 'shop'.` · `CustomerAdmin must define "search_fields", because it's referenced by CustomerAdmin.autocomplete_fields.` | 고침 |
| 2-summary 「구현 세부사항」 표(`search_fields`) | 사실 | 대소문자 무시가 백엔드에 「따를 수 있다(확인 필요)」 → 문서의 기본 조회는 `icontains` · SQLite 에서는 ASCII 밖의 글자가 든 문자열의 `iexact` 가 대소문자를 가린다 | [Django 문서 `ref/contrib/admin/index`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/contrib/admin/index.txt): "By default, the :lookup:`icontains` lookup is used for text fields." · [`ref/databases`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/databases.txt): "For strings containing characters outside the ASCII range, all exact string matches are performed case-sensitively" · 실행: `q=django` 가 「Django 마스터」를 찾았다 | 고침 |
| 2-summary 「동작 방식 (6)」 · 3-answer 정답 8 | 사실 | `collapse` 는 「접을 수 있게 한다」 → 처음에 접힌 채로 보이고 눌러 펼친다 | 같은 `admin/index`: "Fieldsets with a name and the ``collapse`` style will be initially collapsed, using an expandable widget with a toggle for switching their visibility." | 고침 |
| 2-summary 「더 들어가면」 다섯 줄 | 사실 | `(확인 필요)` 다섯 → `list_editable` 의 두 조건(`admin.E122` ~ `E124`) · `autocomplete_fields` 의 조건 · 액션의 반환값(`None` 이면 302) · `update()` 와 시그널 · 검색 접두 기호 `^` `=` | `ref/checks` 의 E122 ~ E124 · [`ref/contrib/admin/actions`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/contrib/admin/actions.txt): "To provide an intermediary page, return an :class:`~django.http.HttpResponse` (or subclass) from your action." · `admin/index` 의 접두 표(`^` → `istartswith` · `=` → `iexact`) · 실행 | 고침 |
| 2-summary 「더 들어가면」 | 낡음 | `@admin.display` · `@admin.action` 이 3.2 에 들어왔다는 것 `(확인 필요)` → 확정 · 함수 속성 방식도 지금 듣는다 | [Django 3.2 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/3.2.txt): "The new :func:`~django.contrib.admin.display` decorator allows for easily adding options to custom display functions" · `admin/index`: "This is equivalent to setting some attributes (with the original, longer names) on the function directly" | 고침 |
| 3-answer 정답 3 · 9 | 질문정답 | 「예상」 → 「결과」(메시지 `2개 주문이 취소됨`) · 인라인의 외래 키가 「코드에서 읽은 추론」 → Django 가 요구한다(`admin.E202`) | 실행(Django 6.1.4) · `ref/checks`: "**admin.E202**: ``<model>`` has no ``ForeignKey`` to ``<parent model>``." | 고침 |
| 3-answer 의 원본 코드 섹션 5 | 구조 | `CustomerAdmin` 에 `search_fields` 를 넣고 등록을 모델마다 하나로 모은, 그대로 도는 `admin.py` 를 원본 옆에 나란히 싣는 안 | 실행: 섹션 2 와 4 를 함께 두면 검사를 통과한다 | 제안 |

계산 컬럼에 `ordering` 을 준 것만 머리글이 정렬 가능해지는 것(`sortable` 클래스) · `stock_range=low` 가 「Django 마스터」만 남기는 것 · CSV 액션의 `Content-Disposition` 도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 4 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/06-django-testing

본 것: `2-summary.md` 332줄 · `1-question.md` 169줄 · `3-answer.md` 840줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 글에 실린 출력과 같은 것을 보았다. 원본이 문자열로 찍는 네 섹션(`TestCase` · `Client` · factory_boy · pytest-django)을 Django 6.1.4 + Django REST framework 프로젝트에 옮겨 `pytest` 로 돌렸다 — 열넷 가운데 셋이 실패한다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 2」 · 「구현 세부사항」 표 | 사실 | 세션 인증에서는 `403` 이 「나올 수 있다 (확인 필요)」 → Django REST framework 는 첫 번째 인증 클래스로 정하고 세션 인증은 `403` 이다 — 원본 테스트는 `403 != 401` 로 실패한다 | [DRF 문서 `api-guide/authentication`](https://github.com/encode/django-rest-framework/blob/main/docs/api-guide/authentication.md): "**The first authentication class set on the view is used when determining the type of response**." · "Unauthenticated responses that are denied permission will result in an `HTTP 403 Forbidden` response." · 실행(DRF 3.18.3 기본 설정) | 고침 |
| 2-summary 「어디서 틀리나 1」 · 3-answer 정답 8 | 사실 | 둘 중 하나는 실패한다 「(원본에 근거 없음 — 추론)」 → 생성에 `201` 을 돌려주는 API 에서 유효 가격 두 행이 `assert 201 == 200` 으로 실패한다 | 실행 | 고침 |
| 2-summary 「어디서 틀리나 3」 · 3-answer 정답 7 | 사실 | `spec` 이 인자 수를 막지 않는다고 「알려져 있다 (확인 필요)」 → 막지 않는다 · `create_autospec(..., instance=True)` 는 `TypeError: too many positional arguments` | 실행(Python 3.12.3) | 고침 |
| 2-summary 「어디서 틀리나 5」 | 사실 | 격리의 근거 「(원본에 근거 없음 — 추론)」 → `atomic()` 두 겹(클래스에 하나 · 테스트마다 하나) | [Django 문서 `topics/testing/tools`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/testing/tools.txt): "Wraps the tests within two nested :func:`~django.db.transaction.atomic` blocks: one for the whole class and one for each test." | 고침 |
| 2-summary 「구현 세부사항」 표(`TestCase`) | 사실 | 트랜잭션을 지원하는 DB 가 전제 `(확인 필요)` → 지원하지 않는 DB 에서는 데이터를 모두 지우는 방식으로 되돌린다 | 같은 문서: "``TestCase`` running on a database that does not support rollback (e.g. MySQL with the MyISAM storage engine) ... will roll back at the end of the test by deleting all data from the test database." | 고침 |
| 2-summary 「더 들어가면」 아홉 줄 | 사실 | `(확인 필요)` 아홉 → `db` · `client` fixture · `--reuse-db` 와 `--create-db` · `-x` `-v` · `on_commit` 과 `captureOnCommitCallbacks` · `Client` 의 JSON 변환 · `setUpTestData` · `patch` · `build()` | [pytest-django 문서 `helpers`](https://github.com/pytest-dev/pytest-django/blob/main/docs/helpers.rst): "This fixture will ensure the Django database is set up. Only required for fixtures that want to use the database themselves." · "An instance of a :class:`django.test.Client`." · [`database`](https://github.com/pytest-dev/pytest-django/blob/main/docs/database.rst): "after the test run, the test database will not be removed" · Django `testing/tools`: "the ``data`` is serialized using :func:`json.dumps` if it's a dict, list, or tuple" · "Returns a context manager that captures :func:`transaction.on_commit()` callbacks" · factory_boy 문서 `reference`: "Provides a new object, using the 'build' strategy." · Python 문서 `unittest.mock`: "When the function/with statement exits the patch is undone." · 실행 | 고침 |
| 2-summary 「어디서 틀리나 6」 | 사실 | Faker 값으로 흔들린다는 것 「(원본에 근거 없음 — 추론)」 → 값 101가지 가운데 하나가 `0` 이라는 데서 나온다고 근거를 적음 | 논리(`random_int(min=0, max=100)`) | 고침 |
| 2-summary 「더 들어가면」(새 줄) | 낡음 | (보탬) 원본 `UserFactory` 의 `PostGenerationMethodCall('set_password', ...)` 는 factory_boy 가 생성 뒤 한 번 더 저장해 주는 데 기대는데, 그 저장은 없어질 예정이다 — 끄면 `client.login` 이 `False` | [factory_boy 변경 기록](https://github.com/FactoryBoy/factory_boy/blob/master/docs/changelog.rst) 3.3.0: ":class:`~factory.django.DjangoModelFactory` will stop issuing a second call to :meth:`~django.db.models.Model.save` on the created instance when :ref:`post-generation-hooks` return a value." · 실행(3.3.3): `DeprecationWarning` · `skip_postgeneration_save = True` 에서 DB 의 사용자가 `testpass` 로 확인되지 않는다 | 고침 |
| 2-summary 「동작 방식 (4)」 그림 | 질문정답 | `client` 아래의 딱지 「pytest 내장」 → 「pytest-django」 — 정답 9 와 「더 들어가면」은 pytest-django 가 준다고 적는다 | 같은 `helpers` · 실행: `django.test.client.Client` | 고침 |
| 3-answer 정답 3 · 4 | 질문정답 | 「예상」 → 「결과」(`admin@example.com` · 네 테스트 통과, `unittest` 는 메서드를 이름순으로 돌려 `test_out_of_stock` 이 먼저 돈다) | 실행 | 고침 |
| 2-summary 「어디서 틀리나」 | 구조 | factory_boy 의 두 번째 저장 이야기는 「더 들어가면」의 한 줄보다 「어디서 틀리나」의 한 절이 맞다(원본 fixture 의 로그인이 깨지는 길이다) — 절을 새로 두는 안. `set_password` 를 `_create` 나 저장하는 생성 후 처리로 옮긴 `UserFactory` 를 함께 싣는다 | 위 실행 | 제안 |

`UserFactory()` 의 첫 이름이 `user_0` 인 것 · `create_batch(10)` · `OrderFactory(items=[...])` 가 상품 둘을 붙이는 것 · `db` 없이 DB 를 건드리면 `RuntimeError` 인 것 · `TestCase` 안의 `on_commit` 함수가 불리지 않는 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 5 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/07-django-celery

본 것: `2-summary.md` 412줄 · `1-question.md` 209줄 · `3-answer.md` 771줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 다섯 번 돌려 출력이 서로 같고 글에 실린 출력과도 같은 것을 보았다. 질문 2 · 3 의 조각을 300번씩 돌렸다. 원본이 문자열로 찍는 재시도 · Canvas 코드를 Celery 5.7.0(메모리 브로커 · 같은 프로세스의 worker)에 옮겨 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 6」 · 「동작 방식 (7)」 | 사실 | `exc=` 를 넘기면 원래 예외를 다시 던진다고 「알려져 있다 (확인 필요)」 → 그렇다 — 원본의 `except MaxRetriesExceededError` 는 잡지 못하고 태스크는 네 번 실행된 뒤 원래 예외로 `FAILURE` 가 된다. `exc=` 를 빼면 잡힌다 | Celery 5.7.0 `celery/app/task.py` 의 `retry` 설명글: "exc (Exception): Custom exception to report when the max retry limit has been exceeded (default: :exc:`~@MaxRetriesExceededError`)." · "we use `raise` in front of the retry to convey that the rest of the block won't be executed" · 실행: `calls [0, 1, 2, 3]` 뒤 `FAILURE` / `exc=` 없이 `{'status': 'failed', 'error': 'down'}` | 고침 |
| 2-summary 「동작 방식 (7)」 · 「어디서 틀리나 7」 · 「구현 세부사항」 표 · 3-answer 정답 7 | 사실 | `acks_late` 면 worker 가 죽을 때 다시 실행된다(조건 없이) · 「브로커 · 설정에 따라 다를 수 있음 — 확인 필요」 → 자식 프로세스만 죽으면 `acks_late` 여도 ACK 한다 · 다시 받으려면 `task_reject_on_worker_lost` · 기본은 실행 직전에 ACK | [Celery 문서 `userguide/tasks`](https://github.com/celery/celery/blob/v5.7.0/docs/userguide/tasks.rst): "the default behavior is to acknowledge the message in advance, just before it's executed" · "Note that the worker will acknowledge the message if the child process executing the task is terminated (either by the task calling :func:`sys.exit`, or by signal) even when :attr:`~Task.acks_late` is enabled." · "consider enabling the :setting:`task_reject_on_worker_lost` setting" (돌리지 못함 — 문서로만) | 고침 |
| 2-summary 「문법」 | 사실 | 그냥 부르면 그 자리에서 실행된다는 것이 진짜 Celery 도 「같다고 알려져 있다 — 확인 필요」 → 같다 | [Celery 문서 `userguide/calling`](https://github.com/celery/celery/blob/v5.7.0/docs/userguide/calling.rst): "the task will not be executed by a worker, but in the current process instead (a message won't be sent)" · 실행 | 고침 |
| 2-summary 「문법」 설정 표 · 「동작 방식 (3)」 용어 상자 · 「더 들어가면」 | 사실 | `CELERY_TASK_TRACK_STARTED` `(확인 필요)` → 기본은 꺼져 있고, 끄면 `PENDING` → `SUCCESS`, 켜면 `STARTED` 가 사이에 보인다 | [Celery 문서 `userguide/configuration`](https://github.com/celery/celery/blob/v5.7.0/docs/userguide/configuration.rst) `task_track_started`: "Default: Disabled." · 실행: `['PENDING', 'SUCCESS']` / `['PENDING', 'STARTED', 'SUCCESS']` | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 | 사실 | `(확인 필요)` 여섯 → `chain` 의 첫 인자 · `apply_async` 의 옵션 · 모르는 id 의 `PENDING` · beat 는 하나만 · visibility timeout(기본 1시간) · 시간대(기본 UTC — Django 설정을 읽는 앱은 `TIME_ZONE`) | [`userguide/canvas`](https://github.com/celery/celery/blob/v5.7.0/docs/userguide/canvas.rst): "The linked task will be applied with the result of its parent task as the first argument." · `calling`: "Shortcut to send a task message, but doesn't support execution options." · `tasks`: "Any task id that's not known is implied to be in the pending state." · [`userguide/periodic-tasks`](https://github.com/celery/celery/blob/v5.7.0/docs/userguide/periodic-tasks.rst): "You have to ensure only a single scheduler is running for a schedule at a time, otherwise you'd end up with duplicate tasks." · "The periodic task schedules uses the UTC time zone by default" · "For Django users the time zone specified in the ``TIME_ZONE`` setting will be used" · [`backends-and-brokers/redis`](https://github.com/celery/celery/blob/v5.7.0/docs/getting-started/backends-and-brokers/redis.rst): "The default visibility timeout for Redis is 1 hour." · 실행(앞의 셋) | 고침 |
| 2-summary 「더 들어가면」(GIL 과 worker) | 사실 | worker 가 기본으로 여러 프로세스를 쓴다 `(확인 필요)` → 기본 풀은 `prefork`, 프로세스 수의 기본값은 CPU 코어 수 | `configuration` 의 `worker_pool`: "Default: ``"prefork"``" · `worker_concurrency`: "Default: Number of CPU cores." | 고침 |
| 2-summary 「더 들어가면」(GIL) | 낡음 | 「CPython 의 GIL 때문에」 → 3.13 부터 GIL 을 끈 빌드를 만들 수 있지만 기본 빌드에는 있다고 한정 · GIL 을 한 번 풀어 씀 | [Python 문서 용어집](https://github.com/python/cpython/blob/3.14/Doc/glossary.rst) `global interpreter lock`: "As of Python 3.13, the GIL can be disabled using the :option:`--disable-gil` build configuration." | 고침 |
| 2-summary 「더 들어가면」(새 줄) | 사실 | (보탬) 원본 5절의 `group(send_email.s(email) ...)` 는 1절의 `send_email(to, subject, body)` 와 인자 수가 맞지 않아 `apply_async()` 에서 `TypeError` | 실행(Celery 5.7.0): `send_email() missing 2 required positional arguments: 'subject' and 'body'` | 고침 |
| 3-answer 정답 2 · 3 | 질문정답 | 「예상」 → 「결과」 — 정답 2 는 새로 띄운 프로그램의 첫 `delay` 면 `STARTED None`, 쉬는 일꾼이 있을 때 이어 부르면 `PENDING None` 도 자주(까닭을 적음) · 정답 3 은 300번 모두 `FAILURE | 잘못된 값` · 「충분히 끝나 있을 것이다」 → 「대개 끝나 있다(보장은 아니다)」 | 실행(Python 3.12.3) | 고침 |
| 3-answer 의 원본 코드 4 · 5절 | 구조 | 재시도 예를 `raise self.retry(exc=exc, countdown=...)` 한 줄로 고친 판(마지막 실패는 `on_failure` 나 호출한 쪽에서 다룬다)과, 인자를 다 채운 `group` 예를 원본 옆에 싣는 안. 질문 7 의 「worker 가 죽었을 때」도 자식 프로세스와 worker 전체를 가르는 문장으로 다듬을 만하다(질문의 글이라 손대지 않았다) | 위 실행 · 문서 | 제안 |

`crontab(hour=9, minute=0, day_of_week='mon-fri')` 와 `day_of_week='sunday'` 가 읽히는 것 · JSON 으로 못 바꾸는 객체를 넘기면 `kombu.exceptions.EncodeError` 인 것 · `chord` 의 콜백이 결과 리스트를 받는 것 · `delay.__name__` 이 `send_email` 인 것도 돌려 보았다 — 글이 맞다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 17 · 질문정답 5 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/09-flask-blueprint

본 것: `2-summary.md` 392줄 · `1-question.md` 288줄 · `3-answer.md` 707줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 글에 실린 출력과 같은 것을 보고, 질문 3 · 4 · 8 · 10 의 조각을 시뮬레이션 클래스로 돌렸다. 같은 꼴의 Blueprint 둘과 팩토리를 Flask 3.1.3 에 만들어 테스트 클라이언트로 불렀고, 순환 임포트는 파일 셋짜리 패키지 세 벌로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「더 들어가면」 여섯 줄 · 「구현 세부사항」 표 두 줄 | 사실 | `(확인 필요)` 여섯 → 등록할 때 붙는 접두사(`/v2/auth/login`) · 같은 이름에 나는 `ValueError` 와 `name=` · `'auth.login'` 과 `url_for` · `flask` 명령이 찾는 차례(`app` · `application` → 이름이 다른 앱 객체 → `create_app` · `make_app`) · `current_app` · `before_request` 와 `before_app_request` | [Flask 문서 `blueprints`](https://github.com/pallets/flask/blob/3.1.3/docs/blueprints.rst): "the blueprint will record the intention of registering the function ``show`` on the application when it's later registered" · "The blueprint's name does not modify the URL, only the endpoint." · [`cli`](https://github.com/pallets/flask/blob/3.1.3/docs/cli.rst): "then any application instance" · "the command looks for a factory function named ``create_app`` or ``make_app`` that returns an instance" · [`patterns/appfactories`](https://github.com/pallets/flask/blob/3.1.3/docs/patterns/appfactories.rst) 의 `current_app` 예 · Flask 3.1.3 `sansio/blueprints.py` 의 `before_app_request`: "Like :meth:`before_request`, but before every request, not only those handled by the blueprint." · 실행: `The name 'auth' is already registered for a different blueprint. Use 'name=' to provide a unique name.` | 고침 |
| 2-summary 「동작 방식 (5)」 · 「어디서 틀리나 6」 · 3-answer 정답 6 · 7 | 사실 | 순환 임포트가 실패하는 과정 「(원본에 근거 없음 — 추론)」 → 줄의 차례에 달려 있다: `db = …` 가 모델 import 보다 위면 되고 아래면 `ImportError` | 실행(Python 3.12.3): `cannot import name 'db' from partially initialized module 'app' (most likely due to a circular import)` · `extensions.py` 를 둔 꼴은 차례와 상관없이 된다 | 고침 |
| 2-summary 「구현 세부사항」 표(dict 순서) | 사실 | 「3.7 이후 — 확인 필요」 → 3.7 부터 언어가 보장한다 | [Python 문서 「Built-in Types」](https://docs.python.org/3/library/stdtypes.html)(지금은 `builtins/stdtypes.html` 로 옮겨 준다): "Changed in version 3.7: Dictionary order is guaranteed to be insertion order. This behavior was an implementation detail of CPython from 3.6." | 고침 |
| 2-summary 「더 들어가면」(새 줄 셋) | 사실 | (보탬) Blueprint 의 `errorhandler(404)` 는 없는 주소에는 불리지 않는다 · `<int:id>` 는 정수로 바꿔 넘기고 끝 `/` 없는 요청은 308 · 확장 객체 하나를 여러 앱에 묶을 수 있다 | `blueprints`: "they are not invoked by, e.g., an invalid URL access. This is because the blueprint does not "own" a certain URL space" · `appfactories`: "no application-specific state is stored on the extension object, so one extension object can be used for multiple apps" · 실행: `/auth/nope` 는 핸들러 없이 404 · `/api/products` → 308 · 같은 `db` 가 두 앱의 `extensions` 에 든다 | 고침 |
| 3-answer 정답 3 · 4 · 8 | 질문정답 | 「예상」 → 「결과」 · 정답 3 · 8 에 실제 Flask 의 결과(`/v2/auth/login` · `ValueError`)를 한 줄씩 | 실행 | 고침 |
| 2-summary 「동작 방식 (1)」 ~ 「(3)」 | 구조 | 시뮬레이션이 실제 Flask 와 갈리는 자리(경로가 굳는 때 · 같은 이름의 등록 · 훅이 불리는가 · `<int:id>`)를 「시뮬레이션과 실제 Flask」 표 하나로 맞대는 안 — 지금은 「어디서 틀리나」 · 표 · 「더 들어가면」 세 곳을 오가야 한다 | 위 실행 | 제안 |

`create_app('staging')` 의 `app.config` 가 `{}` 인 것 · 같은 이름의 Blueprint 둘을 시뮬레이션에 넘기면 나중 것만 남는 것 · 데코레이터를 붙인 `login()` 이 원래 dict 를 돌려주는 것 · `'development'.capitalize()` 가 `Development` 인 것도 돌려 보았다 — 글이 맞다. `flask` 명령이 앱과 팩토리를 저절로 찾는 것은 출처를 대조하면서 `flask routes` 로 돌려 보았다.\
문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 7 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 12 의 출처 대조

- 다섯 주제의 고친 자리를 출처(Django `stable/6.1.x` 문서와 6.1.4 소스 · Django REST framework 3.18.3 · pytest-django 4.14.0 · factory_boy 3.3.3 · Celery 5.7.0 · Flask 3.1.3 · Python 문서)를 새로 받아 견주고, 정답 코드와 원본의 Django · Celery · Flask 코드를 같은 판의 라이브러리로 처음부터 다시 돌렸다.
- 바로잡은 것 셋(사실):
  - `07-django-celery` 정답 2 의 「300번 모두 `STARTED None` · 돌려 보면 `STARTED` 쪽이 나온다」 → 첫 `delay` 에서만 그렇다. 쉬는 일꾼이 있을 때 이어 부르면 `PENDING None` 도 자주 나왔다(출력을 파이프로 받아 200번 가운데 198번, 버퍼 없이 131번. 터미널에서는 87번으로 `STARTED` 113번과 섞였다). 풀이 새 스레드를 만들 때만 `Thread.start` 가 스레드의 시작을 기다리기 때문이다.
  - `07-django-celery` 의 「시간표는 기본으로 UTC」 → Django 설정을 읽는 앱은 `CELERY_TIMEZONE` 이 없으면 Django 의 `TIME_ZONE` 을 따른다(`periodic-tasks` 의 「Django Users」 · 실행: `TIME_ZONE='Asia/Tokyo'` 만 두면 `app.timezone` 이 `Asia/Tokyo`).
  - `09-flask-blueprint` 의 `flask` 명령이 찾는 차례에 빠진 단계 「이름이 다른 앱 객체」를 넣었다(실행: `other = Flask(...)` 와 `create_app` 이 함께 있으면 `other` 를 쓴다).
- 말을 다듬은 것 넷: `06-django-testing` 의 「`results` 키로 보아 Django REST framework 로 만든 것」(원본에 없는 단정)을 「같은 꼴」로 · `07` 의 `raise self.retry(...)` 를 문서의 예가 「대개」 쓴다로(`raise` 없는 예가 하나 있다) · `07` 「동작 방식 (7)」에서 「기본은 반대다」를 견줄 대상인 `acks_late` 줄 뒤로 · `02-django-signals` 핵심 문장 2 의 pk 판정에 「이 시뮬레이션의」를 붙임(실제 Django 는 다르다고 같은 글이 적는다).
- 돌리지 못한 것: worker 의 자식 프로세스가 죽는 경우와 Redis 의 visibility timeout — 문서의 글자로만 대조했다.

### 묶음 12 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험(450) · 동기화 시험(35) 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다. `06-django-testing` 에서는 「어디서 틀리나」에 절 하나를 새로 넣었다가 이 확인에 걸려 「더 들어가면」의 한 줄로 옮기고, 절로 두는 것은 제안으로 남겼다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(29 · 22 · 20 · 26 · 25)와 `3-answer.md` 의 `### N.` 수(다섯 모두 10)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯은 한 줄도 바뀌지 않았다).
- 정리 글에서 바뀐 줄: 14 · 10 · 18 · 15 · 9 줄을 고치거나 지웠고 20 · 18 · 21 · 22 · 17 줄이 들어왔다 — 모두 사실을 확정하거나 보탠 줄이고 다듬기만 한 줄은 없다.
- 커밋: 주제마다 하나씩.

### 다음 묶음이 알아야 할 것

- 이 폴더의 글은 「프레임워크를 흉내 낸 순수 파이썬」과 「문자열로만 찍는 진짜 코드」 두 겹이다. 글이 시뮬레이션의 동작을 진짜 프레임워크의 동작처럼 적은 자리가 주제마다 있었다 — `post_delete` 때의 pk(02) · 필터가 `None` 을 돌려줄 때(03) · `acks_late` 의 재실행(07) · 같은 이름의 Blueprint(09). 진짜 프레임워크를 받아 같은 코드를 돌려 가른다.
- 문자열로만 찍는 진짜 코드는 한 번도 돌지 않은 코드다 — 모델과 뷰를 만들어 옮기면 그대로는 돌지 않는 곳이 나온다: `search_fields` 없는 `autocomplete_fields`(03) · `201` 과 어긋나는 parametrize 와 `401`(06) · `exc=` 를 넘겨 잡히지 않는 `MaxRetriesExceededError` 와 인자 수가 안 맞는 `group`(07).
- 시스템 검사(`django.core.checks.run_checks()`)가 원본 코드의 틀린 곳을 문구째 알려 준다 — Admin · 모델 코드는 먼저 검사부터 돌린다.
- Celery 는 `memory://` 브로커 · `cache+memory://` 결과 저장소 · `celery.contrib.testing.worker.start_worker` 로 Redis 없이 돌릴 수 있다. 메모리 브로커는 worker 가 메시지를 잡기까지 1초쯤 걸리므로 상태를 한 번만 읽지 말고 바뀌는 차례를 모은다(`task_track_started` 는 앱을 만들 때 넣어야 듣는다). worker 프로세스가 죽는 경우와 Redis 의 visibility timeout 은 이 길로는 돌리지 못한다.
- 절을 새로 넣으면 제목 줄 확인에 걸린다 — 보탤 이야기는 있는 절의 줄로 넣고, 절로 둘 만한 것은 제안으로 적는다.
- Python 문서의 「Built-in Types」 는 주소가 `library/stdtypes.html` 에서 `builtins/stdtypes.html` 로 옮겨졌고, CPython 저장소의 `Doc/library/stdtypes.rst` 는 3.13 · 3.14 가지에서 받아지지 않았다 — 웹 문서를 받아 대조했다.
- 다른 영역에 알릴 것: Django 시그널의 `providing_args`(3.1 예고 · 4.0 제거)와 `asend`(5.0) · `TestCase` 의 두 겹 `atomic` 과 `captureOnCommitCallbacks` · Django REST framework 의 `401` / `403` 규칙 · Celery 의 `acks_late` 와 `task_reject_on_worker_lost` · `retry(exc=...)` 뒤에 `MaxRetriesExceededError` 가 오지 않는 것 · Flask 의 같은 이름 Blueprint 와 Blueprint 의 404 핸들러는 `cs/` 의 메시지 큐 · 테스트 · 웹 글과 `languages/python` 에 같은 사실이 있을 수 있다. `spec` 과 `create_autospec` 의 차이는 묶음 10 · 11 의 `python-testing-deep` 글과 같은 결론이다.

## 묶음 13 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `e46b1c5c4`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-web-deep/` 의 넷(Flask-SQLAlchemy · Flask 인증 · Flask 테스팅 · Rate Limiting)과 `python-web/` 의 첫 주제(Django Models)다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 쉰 자리 남짓을 SQLAlchemy 2.1.10 의 문서와 소스 · Flask-SQLAlchemy · Flask-Migrate · Alembic 문서 · Flask 3.1.3 문서 · Flask-Login · Flask-JWT-Extended · PyJWT · Werkzeug 3.1.9 의 문서와 소스 · pytest 문서 · `limits` · flask-limiter · Django REST framework 문서 · Django `stable/6.1.x` 문서 · Python 문서 · RFC(6585 · 7519 · 8725 · 9110 · 9700)와 IETF 초안 · PostgreSQL · SQLite · Redis · nginx 문서 · OWASP 안내서와 실행으로 확인했다. 다섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64). 바깥 라이브러리는 저장소 밖에 받아 돌렸다 — Flask 3.1.3 · Werkzeug 3.1.9 · SQLAlchemy 2.1.10 · Flask-SQLAlchemy 3.1.1 · Flask-Migrate 4.1.0 · Alembic 1.20.1 · Flask-Login 0.6.3 · Flask-JWT-Extended 4.7.4 · PyJWT 2.15.1 · flask-limiter 4.1.1 · pytest 9.2.0 · Django 6.1.4 · Django REST framework 3.18.3 · Pillow 10.2.0. DB 는 SQLite 뿐이다 — PostgreSQL · MySQL 의 동작(격리 수준의 기본값 · NULL 의 정렬 자리 · 유일 제약의 NULL)은 그 문서와 소스로만 대조했다. Redis 도 돌리지 못했다. 다섯 주제의 정답 코드와 원본 예제를 처음부터 끝까지 돌려 출력이 서로 같고 글에 실린 출력과도 같은 것을 보았다(11 은 시각과 무작위 솔트에 달린 세 줄만 다르고, 01 은 원본이 Django 프로젝트 안에서만 도는 `models.py` 라 프로젝트를 만들어 옮겼다). 원본이 문자열로만 찍는 진짜 Flask · pytest 코드는 모델과 앱을 만들어 실제 라이브러리에 옮겨 돌렸다. 글 머리의 실행 기록 줄과 「실행 검증」 표는 그때의 기록이고 `metadata.md` 와 짝이라 고치지 않았다. 정답 코드와 원본 예제의 코드 블록은 고치지 않았다. 다섯 주제에 `4-study.md` 는 없다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-web-deep/10-flask-sqlalchemy

본 것: `2-summary.md` 376줄 · `1-question.md` 169줄 · `3-answer.md` 814줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 출력이 글에 실린 것과 같은 것을 보고, 질문 3 의 두 줄을 이어 돌렸다. 원본이 문자열로 찍는 모델 넷과 CRUD 쿼리를 Flask-SQLAlchemy 3.1.1 + SQLAlchemy 2.1.10 에 옮겨 두 가지로 돌렸다 — 원본 그대로(가리킨 `Profile` · `Tag` · `product_tags` 없이)와 그 셋을 채운 판. Flask-Migrate 로 `init` → `migrate` → `upgrade` → 컬럼 이름 바꾸기 → `history` · `current` · `downgrade` 도 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (1)」 · 「문법」 표 · 「구현 세부사항」 표 | 사실 | `unique=True` 는 「UNIQUE 인덱스」 · 제약의 꼴은 `(확인 필요)` → UNIQUE 제약이다. 인덱스는 그 제약을 지키려고 DB 가 만든다 · `index=True` 를 함께 주면 `CREATE UNIQUE INDEX` | [SQLAlchemy `Column` 의 설명글](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/lib/sqlalchemy/sql/schema.py): "indicates that a :class:`_schema.UniqueConstraint` construct will be automatically generated for this :class:`_schema.Column`" · [PostgreSQL 문서 5.5](https://www.postgresql.org/docs/current/ddl-constraints.html): "Adding a unique constraint will automatically create a unique B-tree index" · [SQLite 문서](https://www.sqlite.org/lang_createtable.html): "UNIQUE and PRIMARY KEY constraints are implemented by creating a unique index in the database" · 실행: `CREATE TABLE users (... UNIQUE (username), UNIQUE (email))` | 고침 |
| 2-summary 「동작 방식 (2)」 · 「어디서 틀리나 4」 · 3-answer 정답 7 | 사실 | 정의되지 않은 대상의 오류 「정확한 시점과 메시지는 확인 필요」 → 클래스 정의와 `create_all()` 은 지나가고 모델을 처음 쓸 때 `InvalidRequestError` · 한 모델이 깨지면 다른 모델도 못 쓴다 | 실행: `expression 'Profile' failed to locate a name ('Profile')` · `One or more mappers failed to initialize` | 고침 |
| 2-summary 「동작 방식 (3)」 · 「어디서 틀리나 6」 | 사실 | 「부모 방향이 정해지지 않는다」 → SQLAlchemy 는 적지 않으면 「하나 → 여럿」으로 본다 · `backref` 에서 `remote_side` 를 빼면 `ArgumentError` · `parent` 만 두고 빼면 리스트가 된다 | [SQLAlchemy 문서 `orm/self_referential`](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/doc/build/orm/self_referential.rst): "is assumed by default to be one-to-many. To establish the relationship as many-to-one, an extra directive is added known as :paramref:`_orm.relationship.remote_side`" · 실행: `Category.children and back-reference Category.parent are both of the same direction` | 고침 |
| 2-summary 「동작 방식 (5)」 그림 | 사실 | `flask db history` 는 「적용 이력 보기」 → 마이그레이션 파일의 목록(적용하지 않은 것도 나온다) · 적용된 자리는 `flask db current` | [Flask-Migrate 문서](https://github.com/miguelgrinberg/Flask-Migrate/blob/main/docs/index.rst): "Shows the list of migrations. If a range isn't given then the entire history is shown." · "Shows the current revision of the database." · 실행: `upgrade` 전에도 `history` 에 첫 파일이 나왔다 | 고침 |
| 2-summary 「어디서 틀리나 3」 | 사실 | 결과를 얻으려면 「`.all()` 같은 실행 메서드를 불러야 한다」 → `for` 로 돌아도 된다 · `len()` 은 `TypeError` | 실행: `list(user.orders)` 는 되고 `len(user.orders)` 는 `object of type 'AppenderQuery' has no len()` | 고침 |
| 2-summary 「어디서 틀리나 7」 · 「구현 세부사항」 표 · 3-answer 정답 10 | 사실 | 제품별 격리 수준 `(확인 필요)` → PostgreSQL 은 READ COMMITTED · MySQL(InnoDB)은 REPEATABLE READ · SQLite 는 SERIALIZABLE | [PostgreSQL 문서 13.2](https://www.postgresql.org/docs/current/transaction-iso.html): "Read Committed is the default isolation level in PostgreSQL." · [MySQL 8.4 소스 `sql/sys_vars.cc`](https://github.com/mysql/mysql-server/blob/8.4/sql/sys_vars.cc): `"transaction_isolation", "Default transaction isolation level", ... DEFAULT(ISO_REPEATABLE_READ)`(설명서 쪽은 403 으로 받지 못해 소스로 대조했다) · [SQLite 문서](https://www.sqlite.org/isolation.html): "all transactions in SQLite show "serializable" isolation" | 고침 |
| 2-summary 「구현 세부사항」 표(`flask db migrate`) | 사실 | 「모든 변경을 잡는다는 보장이 없어」 → 테이블 이름 · 컬럼 이름 바꾸기와 이름 없는 제약은 못 잡는다 · 컬럼 이름을 바꾸면 추가 + 삭제로 나온다 | [Alembic 문서 `autogenerate`](https://github.com/sqlalchemy/alembic/blob/main/docs/build/autogenerate.rst): "Autogenerate **can not detect**: Changes of table name. ... Changes of column name. ... Anonymously named constraints." · 실행: `phone` → `mobile` 이 `add_column('mobile')` + `drop_column('phone')` | 고침 |
| 2-summary 「구현 세부사항」 표(사전 순서) | 사실 | 도입 버전 `(확인 필요)` → 3.7 부터 언어가 보장 | Python 문서 「Built-in Types」: "Changed in version 3.7: Dictionary order is guaranteed to be insertion order. This behavior was an implementation detail of CPython from 3.6." | 고침 |
| 2-summary 「더 들어가면」 세 줄 + 새 줄 | 사실 | `(확인 필요)` 셋 → 연관 객체(`quantity` 는 두 행 모두 기본값 1) · `synchronize_session`(기본 `'auto'` · `False` 면 옛 값이 남는다 · 일괄 수정에도 `onupdate` 가 듣는다) · 비교 연산자가 만드는 `BinaryExpression` · (보탬) 컬럼 기본값은 INSERT 때 들어간다 | [SQLAlchemy 문서 `orm/basic_relationships`](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/doc/build/orm/basic_relationships.rst): "it's used when an association table contains additional columns beyond those which are foreign keys" · [`orm/queryguide/dml`](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/doc/build/orm/queryguide/dml.rst): "``'auto'`` - this is the default." · 실행 | 고침 |
| 2-summary 「구현 세부사항」 표 · 「더 들어가면」 세 줄 | 낡음 | `Query.get` · `lazy='dynamic'` · `datetime.utcnow` 의 `(확인 필요)` → 앞 둘은 SQLAlchemy 2.0 부터 옛 방식(legacy) · `utcnow` 는 3.12 부터 폐기 예정 | [SQLAlchemy `orm/query.py`](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/lib/sqlalchemy/orm/query.py): "The ORM :class:`.Query` object is a legacy construct as of SQLAlchemy 2.0." · [`orm/large_collections`](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/doc/build/orm/large_collections.rst): "The "dynamic" lazy loader strategy is the legacy form of what is now the "write_only" strategy" · [Flask-SQLAlchemy 문서](https://github.com/pallets-eco/flask-sqlalchemy/blob/main/docs/legacy-query.rst): "The query interface is considered legacy in SQLAlchemy. Prefer using ``session.execute(select(...))`` instead." · [Python 문서 `datetime`](https://github.com/python/cpython/blob/3.14/Doc/library/datetime.rst): "deprecated:: 3.12 Use :meth:`datetime.now` with :const:`UTC` instead." · 실행: `LegacyAPIWarning` · `DeprecationWarning` | 고침 |
| 3-answer 정답 3 | 질문정답 | 「예상」 → 「결과」 | 실행(Python 3.12.3) | 고침 |
| 3-answer 의 원본 코드 섹션 1 ~ 3 | 구조 | 원본은 SQLAlchemy 1.x 방식(`Model.query` · `db.Column` · `lazy='dynamic'`)만 싣는다 — 2.0 방식(`db.session.execute(db.select(...))` · `mapped_column` · `write_only`)으로 옮긴 판을 나란히 싣고, 「어디서 틀리나」에 「옛 방식의 API」 절을 두는 안 | 위 문서들 | 제안 |

돌려 본 것 가운데 글이 맞았던 것: `filter_by` · `first_or_404`(`NotFound` 404) · `and_` / `or_` / `between` / `contains` 가 만드는 SQL · 집계와 그룹화 · 일괄 수정과 삭제의 반환값 · `flask db downgrade` 가 한 단계만 되돌리는 것.\
문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 3 · 낡음 4 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/11-flask-auth

본 것: `2-summary.md` 401줄 · `1-question.md` 181줄 · `3-answer.md` 668줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 시각 · 솔트에 달린 세 줄 말고는 출력이 같은 것을 보고, 질문 1 · 2 · 3 · 10 의 꼴을 돌렸다. 원본이 문자열로 찍는 Flask-Login 패턴과 Flask-JWT-Extended 패턴을 실제 앱에 옮겨 테스트 클라이언트로 불렀다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (1)」 | 사실 | 세션은 「로그인 상태를 서버 쪽에 두고」 → Flask 의 기본 세션은 서버에 저장되지 않는다. 내용을 쿠키에 담고 서명만 한다 — 서버 쪽에 있어야 하는 것은 사용자 저장소다 | [Flask 문서 `quickstart`](https://github.com/pallets/flask/blob/3.1.3/docs/quickstart.rst): "This is implemented on top of cookies for you and signs the cookies cryptographically. What this means is that the user could look at the contents of your cookie but not modify it, unless they know the secret key used for signing." · 실행: 세션 쿠키를 키 없이 풀어 `{"_fresh":true,...,"_user_id":"1"}` 을 읽었다 | 고침 |
| 2-summary 「동작 방식 (1)」 | 사실 | (보탬) 원본의 `login_view = 'auth.login'` 은 앱에 바로 단 `login` 라우트와 맞지 않아 보호된 주소가 500 을 낸다 · 정하지 않으면 401 · `user_loader` 의 id 는 문자열 · `remember=True` 는 `remember_token` 쿠키를 따로 심는다 | [Flask-Login 문서](https://github.com/maxcountryman/flask-login/blob/main/docs/index.rst): "(If the login view is not set, it will abort with a 401 error.)" · 실행(Flask-Login 0.6.3): `BuildError: Could not build url for endpoint 'auth.login'. Did you mean 'login' instead?` · `'login'` 으로 고치면 `302 /login?next=%2Fdashboard` | 고침 |
| 2-summary 「동작 방식 (3)」 | 사실 | (보탬) `exp` 가 없는 토큰도 만료로 본다 | 실행: `payload.get('exp', 0)` 이 0 이라 `None` | 고침 |
| 2-summary 「동작 방식 (6)」 | 사실 | (보탬) 원본의 `identity=user.id`(정수)는 발급은 되지만 그 토큰을 내는 요청이 모두 422 다 · `/refresh` 가 만든 새 access 토큰에는 `role` 이 없다 · 기본 수명은 15분과 30일 · 종류가 안 맞는 토큰은 422 | [PyJWT 변경 기록](https://github.com/jpadilla/pyjwt/blob/master/CHANGELOG.rst) 2.10.0: "Added validation for 'sub' (subject) and 'jti' (JWT ID) claims in tokens" · [Flask-JWT-Extended 문서 `options`](https://github.com/vimalloc/flask-jwt-extended/blob/main/docs/options.rst): "The ``sub`` claim MUST be a ``str`` according the the JWT spec." · "Default: ``datetime.timedelta(minutes=15)``" · "Default: ``datetime.timedelta(days=30)``" · 실행(4.7.4 + PyJWT 2.15.1): `422 {'msg': 'Subject must be a string'}` · `Only non-refresh tokens are allowed` | 고침 |
| 2-summary 「어디서 틀리나 7」 | 사실 | 헤더 검사를 건너뛴 까닭 「(원본에 근거 없음 — 추론)」 → 까닭의 짐작을 지우고 돌려 본 동작을 적음: `alg` 를 `none` 으로 바꾸고 서명을 비우면 거절, `alg` 에 무엇이 적혀도 HMAC 서명만 맞으면 통과 | 실행 · [RFC 8725 3.1](https://www.rfc-editor.org/rfc/rfc8725.txt): "The library MUST ensure that the "alg" or "enc" header specifies the same algorithm that is used for the cryptographic operation." · PyJWT 실행: `It is required that you pass in a value for the "algorithms" argument when calling decode().` | 고침 |
| 2-summary 「어디서 틀리나 8」 · 「구현 세부사항」 표 | 사실 | 남는 `=` 를 받아 주는지 `(확인 필요)` → CPython 3.12.3 의 디코더는 받아 준다 · 붙이지 않는 식은 `-len(data) % 4` | 실행: `urlsafe_b64decode('QUJD====')` → `b'ABC'` · payload 길이를 바꿔 가며 만든 토큰 여섯이 모두 풀렸다 · [Python 문서 `binascii`](https://github.com/python/cpython/blob/3.14/Doc/library/binascii.rst): 엄격 모드의 조건 "Contains no excess data after padding (including excess padding, newlines, etc.)." | 고침 |
| 2-summary 「구현 세부사항」 표(`compare_digest`) | 사실 | 「얼마나 줄이는지의 정도는 확인 필요」 → 문서가 적은 두 가지(내용에 따라 일찍 멈추지 않는다 · 길이가 다르면 길이와 타입은 드러날 수 있다) | [Python 문서 `hmac`](https://github.com/python/cpython/blob/3.14/Doc/library/hmac.rst): "designed to prevent timing analysis by avoiding content-based short circuiting behaviour" · "If *a* and *b* are of different lengths, or if an error occurs, a timing attack could theoretically reveal information about the types and lengths of *a* and *b*—but not their values." | 고침 |
| 2-summary 「더 들어가면」 다섯 줄 | 사실 | `(확인 필요)` 다섯 → 차단 목록(`token_in_blocklist_loader`) · 회전(RFC 9700) · `alg: none`(RFC 8725) · HttpOnly 쿠키와 CSRF · Werkzeug 의 기본이 scrypt 인 것과 `compare_digest` 비교 | [Flask-JWT-Extended 문서 `blocklist_and_token_revoking`](https://github.com/vimalloc/flask-jwt-extended/blob/main/docs/blocklist_and_token_revoking.rst): "This function is called whenever a valid JWT is used to access a protected route." · [RFC 9700 2.2.2](https://www.rfc-editor.org/rfc/rfc9700.txt): "Refresh tokens for public clients MUST be sender-constrained or use refresh token rotation" · RFC 8725 2.1: "The algorithm can be changed to "none" by an attacker, and some libraries would trust this value" · [같은 문서 `token_locations`](https://github.com/vimalloc/flask-jwt-extended/blob/main/docs/token_locations.rst): "They are stored in an http-only cookie, which prevents XSS attacks from being able to steal the underlying JWT." · [Werkzeug 변경 기록](https://github.com/pallets/werkzeug/blob/3.1.9/CHANGES.rst) 3.0.0: "``generate_password_hash`` uses scrypt by default." · 실행: `scrypt:32768:8:1$...` | 고침 |
| 2-summary 「더 들어가면」(pbkdf2 반복 횟수) | 낡음 | 「권장값은 시간이 지나며 올라간다 (확인 필요)」 → 예제의 100,000회는 지금 권장값보다 낮다. OWASP 는 600,000회, Werkzeug 3.1 의 기본은 1,000,000회 | [OWASP 비밀번호 저장 안내서](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Password_Storage_Cheat_Sheet.md): "PBKDF2-HMAC-SHA256: 600,000 iterations (recommended)" · Werkzeug 변경 기록 3.1.0: "Increase default work factor for PBKDF2 to 1,000,000 iterations." | 고침 |
| 3-answer 정답 1 · 2 · 3 | 질문정답 | 「예상」 → 「결과」 · 정답 2 의 「우연히 통과할 수 있어」 → 「통과해 버려」(돌려 보면 늘 통과한다) | 실행(Python 3.12.3) | 고침 |
| 2-summary 「한눈에」 · 「동작 방식 (1)」 | 구조 | 「세션 = 서버가 장부를 든다」는 비유가 Flask 의 기본 세션(쿠키에 담긴다)과 어긋난다 — 한눈에의 표와 그림을 「쿠키에는 서명된 id · 서버에는 사용자 저장소」로 다시 그리고, 서버 쪽 세션(Flask-Session)과 견주는 안. Flask-JWT-Extended 패턴은 `str(user.id)` 와 `additional_claims` 를 넣은, 그대로 도는 판을 원본 옆에 싣는 안 | 위 실행 | 제안 |

글이 맞았던 것: 서명 → payload → 만료의 차례 · 위조 토큰과 다른 키의 `None` · 뒤집은 데코레이터의 403 · `@wraps` 를 빼면 `decorated` · 같은 비밀번호의 두 해시가 다른 것.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 4 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/12-flask-testing

본 것: `2-summary.md` 363줄 · `1-question.md` 244줄 · `3-answer.md` 808줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 출력이 글에 실린 것과 같은 것을 보고, 질문 4 · 7 · 8 의 꼴을 돌렸다. 원본이 문자열로 찍는 `conftest.py` 와 `test_products.py` 를 글자 그대로 실제 Flask 앱(Flask-SQLAlchemy · SQLite)에 옮겨 pytest 9.2.0 으로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 4」 · 「동작 방식 (4)」 | 사실 | `commit()` 이 SAVEPOINT 만 닫는지는 「버전 · 설정에 달려 있다(확인 필요)」 → SQLAlchemy 2.x 의 `commit()` 은 가장 바깥 트랜잭션까지 확정한다. 원본의 격리는 깨진다 — 일곱 테스트 가운데 둘만 통과하고 다섯이 준비 단계에서 멈춘다 | [SQLAlchemy `orm/session.py` 의 `commit` 설명글](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/lib/sqlalchemy/orm/session.py): "The outermost database transaction is committed unconditionally, automatically releasing any SAVEPOINTs in effect." · 실행: `2 passed, 5 errors` · `IntegrityError: UNIQUE constraint failed: user.username` · UNIQUE 를 떼면 `assert 4 == 1` · 하나씩 따로 돌리면 통과 | 고침 |
| 2-summary 「동작 방식 (3)」 · 3-answer 정답 10 | 사실 | (보탬) fixture 가 만들어지는 실제 차례 — `app` → `_database` → `client` → `db` → `user` → `auth_client` | [pytest 문서 `reference/fixtures`](https://github.com/pytest-dev/pytest/blob/main/doc/en/reference/fixtures.rst): "Higher-scoped fixtures are executed first" · 실행: `pytest --setup-show` | 고침 |
| 2-summary 「어디서 틀리나 3」 · 3-answer 정답 9 | 사실 | 「왜 의심스러운가」 · 「오류로 보인다」 → 틀렸다고 확정: API 가 201 이면 `assert 201 == 200`, 200 이면 `test_create_product` 가 실패 | 실행(두 경우 모두) | 고침 |
| 2-summary 「어디서 틀리나 7」 | 사실 | 토큰이 새는 것 「(원본에 근거 없음 — 추론)」 → 함께 쓰는 클라이언트에서 401 대신 200 | 실행: `scope='session'` 클라이언트에 토큰을 심은 뒤의 테스트가 `assert 200 == 401` | 고침 |
| 2-summary 「구현 세부사항」 표 세 줄 | 사실 | 404 「같다고 보장하지 않음」 → 진짜 Flask 는 메서드가 없으면 405 · SAVEPOINT 지원 `(확인 필요)` → 설명글이 요구 · `environ_base` `(확인 필요)` → 돌려 확인 | 실행(Flask 3.1.3): `delete('/p')` 가 405 · `environ_base['HTTP_AUTHORIZATION']` 이 다음 요청의 헤더로 왔다 · 같은 `session.py` 의 `begin_nested` 설명글: "The target database(s) and associated drivers must support SQL SAVEPOINT for this method to function correctly." | 고침 |
| 2-summary 「더 들어가면」 일곱 줄 + 새 줄 | 사실 | `(확인 필요)` 일곱 → 기본 scope · scope 다섯 · `TestClient` 의 수집 경고 · 「Where to patch」 · 기본이 `MagicMock`(비동기면 `AsyncMock`) · `--cov` 는 pytest-cov · `TESTING` · (보탬) `Product.create` 는 Flask-SQLAlchemy 의 메서드가 아니다 | [pytest 문서 `how-to/fixtures`](https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/fixtures.rst): "Possible values for ``scope`` are: ``function``, ``class``, ``module``, ``package`` or ``session``." · [Python 문서 `unittest.mock`](https://github.com/python/cpython/blob/3.14/Doc/library/unittest.mock.rst): "The basic principle is that you patch where an object is *looked up*" · "If *new* is omitted, then the target is replaced with an :class:`AsyncMock` if the patched object is an async function or a :class:`MagicMock` otherwise." · [Flask 문서 `config`](https://github.com/pallets/flask/blob/3.1.3/docs/config.rst): "Exceptions are propagated rather than handled by the the app's error handlers. ... You should enable this in your own tests." · 실행: `PytestCollectionWarning: cannot collect test class 'TestClient' because it has a __init__ constructor` · `unrecognized arguments: --cov=app` | 고침 |
| 3-answer 정답 4 · 8 · 10 | 질문정답 | 「예상」 → 「결과」 · 「코드를 읽어 추론한 것」 → 「돌려 확인했다」 · 정답 10 끝의 「(원본에 근거 없음 — 추론)」을 지움(준비물을 본문 밖으로 꺼낸다는 풀이는 fixture 의 정의 그대로다) | 실행 | 고침 |
| 2-summary 「어디서 틀리나 4」 | 사실 | (보탬) `commit()` 을 부르는 코드까지 되돌리는 방법으로 SQLAlchemy 문서의 「Joining a Session into an External Transaction」 절을 가리킴 · SQLite 에서는 드라이버의 옛 트랜잭션 방식 때문에 그대로는 듣지 않고, `isolation_level = None` 과 직접 보내는 `BEGIN` 이 필요하다 | [SQLAlchemy 문서 `orm/session_transaction`](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/doc/build/orm/session_transaction.rst) · [`dialects/sqlite/base.py` 의 설명글](https://github.com/sqlalchemy/sqlalchemy/blob/rel_2_1_10/lib/sqlalchemy/dialects/sqlite/base.py): "a new SAVEPOINT emitted before a BEGIN will function on its own but fails to participate in the enclosing transaction" · 실행: 그대로는 둘째 바퀴에서 `IntegrityError`, 두 설정을 넣으면 남은 행 0 | 고침 |
| 3-answer 의 원본 코드 섹션 2 · 3 | 구조 | 원본 `conftest.py` 는 그대로는 격리가 서지 않는다 — `commit()` 까지 되돌리는 `db` fixture 를 PostgreSQL 같은 DB 에서 돌려 확인한 뒤 원본 옆에 싣고 `(1000, 200)` 을 `(1000, 201)` 로 고친 판을 나란히 두는 안 | 위 실행 | 제안 |

글이 맞았던 것: 빈 JSON 의 400 과 남는 count · `id` 가 「개수 + 1」 · `call(50000, 'tok_test')` · `items_db.clear()` 를 뺀 둘째 실행의 `AssertionError` · 패치 밖의 `RuntimeError`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 5 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web-deep/15-api-rate-limit

본 것: `2-summary.md` 383줄 · `1-question.md` 231줄 · `3-answer.md` 833줄(셋 다 끝까지 읽음). 정답 코드와 원본 조각을 돌려 출력이 글에 실린 것과 같은 것을 보았다. 정답 코드의 `time` 을 가짜 시계로 바꿔 끼워 쉬는 길이 · 경계 · 다단계의 거부를 돌렸고, 원본이 문자열로 찍는 `flask-limiter` 설정과 Django REST framework 의 throttle 설정을 실제 라이브러리에 옮겨 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 1」 · 「구현 세부사항」 표 | 사실 | 「429 에는 반드시 `Retry-After`」(원본 팁)에 명세의 말을 붙임 → RFC 6585 는 MAY · 429 는 RFC 6585, `Retry-After` 는 RFC 9110(초는 0 이상의 정수) · 도구의 기본값: `flask-limiter` 의 429 에는 두 헤더가 없고 DRF 에는 `Retry-After` 만 있다 | [RFC 6585 4](https://www.rfc-editor.org/rfc/rfc6585.txt): "The response representations SHOULD include details explaining the condition, and MAY include a Retry-After header" · [RFC 9110 10.2.3](https://www.rfc-editor.org/rfc/rfc9110.txt): "delay-seconds = 1*DIGIT" · [flask-limiter 문서 `configuration`](https://github.com/alisaifee/flask-limiter/blob/master/doc/source/configuration.rst): "Enables returning :ref:`ratelimit-headers`. Defaults to ``False``" · 실행(flask-limiter 4.1.1 · DRF 3.18.3) | 고침 |
| 2-summary 「어디서 틀리나 2」 · 3-answer 정답 8 | 사실 | 올림을 쓰면 「이런 일이 없다(원본에 근거 없음 — 추론)」 → 늘 그렇지는 않다. `retry_after` 가 먼저 소수 첫째 자리로 반올림되어, 남은 시간이 0.05초 미만이면 올림을 써도 0 (1.04초가 남으면 `1.0` 이 되어 올림을 써도 조금 이르다) — 반올림하기 전의 값을 올려야 한다 | 실행(가짜 시계): 남은 0.03초 → `retry_after 0.0` → `math.ceil` 0 · 남은 1.04초 → `1.0` → 1초 뒤의 재시도가 거부 | 고침 |
| 2-summary 「구현 세부사항」 표(`time.sleep(1)`) | 사실 | 「정확히 1초라는 보장은 … (확인 필요)」 → 1초 이상 1.5초 미만이라는 데 기댄다 — 1.5초를 넘으면 남은 토큰이 2 | [Python 문서 `time`](https://github.com/python/cpython/blob/3.14/Doc/library/time.rst): "The suspension time may be longer than requested by an arbitrary amount" · "The function now sleeps at least *seconds*" · 실행(가짜 시계): 0.99 → 0 · 1.0 ~ 1.49 → 1 · 1.5 → 2 | 고침 |
| 2-summary 「동작 방식 (4)」 | 사실 | (보탬) 뒤 단계가 거부한 요청이 앞 단계를 채우는 실제 모습 — 1초에 9번씩 보내면 101번째가 「분당」으로 거부되며 초당 목록이 10 이 되고 그다음부터 사유가 「초당」으로 바뀐다 | 실행(가짜 시계) | 고침 |
| 2-summary 「문법」 두 줄 | 사실 | (보탬) `capacity` 보다 큰 `consume(n)` 은 영영 거부인데 `retry_after` 는 유한 · 원본 주석의 「추가 제한」과 달리 라우트의 제한은 기본 제한을 대신한다 | 실행: `consume(6)` → `retry_after: 0.5` · flask-limiter 4.1.1 의 `limit` 설명글: "whether the decorated limit overrides the default limits (Default: ``True``)" · 실행: `100 per minute` 를 붙인 라우트는 60번을 모두 통과했고, 제한을 붙이지 않은 라우트는 기본 제한 `50 per hour` 로 51번째에 걸렸다 | 고침 |
| 2-summary 「어디서 틀리나 7」 · 「어디서 틀리나 9」 | 사실 | 「목록은 비워져도 키는 남아」 → 다시 오지 않는 키는 시각도 남는다 · 「(원본에 근거 없음 — 추론)」 → 코드의 구조로 풀어 적음 | 실행: 한 번씩만 온 키 1000개의 목록이 모두 차 있었다 | 고침 |
| 2-summary 「구현 세부사항」 표(설정 문법) | 사실 | 「버전에 따라 다를 수 있다 (확인 필요)」 → 두 설정이 지금 판에서 그대로 듣는다 | 실행(flask-limiter 4.1.1 · DRF 3.18.3) | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 | 사실 | `(확인 필요)` 여섯 → 고정 윈도우의 경계(돌려 확인 · flask-limiter 의 기본이 고정 윈도우) · 이름의 갈래(`limits` 의 「Moving Window」 와 「Sliding Window Counter」 · DRF 는 log 쪽) · 메모리 · 단조 시계의 기준점 · Redis 스크립트와 DRF 가 밝힌 경쟁 · 누수 버킷(nginx `limit_req`) | [`limits` 문서 `strategies`](https://github.com/alisaifee/limits/blob/master/doc/source/strategies.rst): "This strategy adds each request's timestamp to a log" · "This strategy approximates the moving window while using less memory by maintaining two counters" · "Burst traffic that bypasses the rate limit may occur at window boundaries." · Python 문서 `time`: "The reference point of the returned value is undefined, so that only the difference between the results of two calls is valid." · [Redis 문서](https://github.com/redis/docs/blob/main/content/develop/programmability/eval-intro.md): "Redis guarantees the script's atomic execution. While executing the script, all server activities are blocked during its entire runtime." · [DRF 문서 `throttling`](https://github.com/encode/django-rest-framework/blob/main/docs/api-guide/throttling.md): "The built-in throttle implementations are open to race conditions, so under high concurrency they may allow a few extra requests through." · [nginx 문서](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html): "The limitation is done using the "leaky bucket" method." · "Excessive requests are delayed until their number exceeds the maximum burst size in which case the request is terminated with an error." · 실행: 분당 5번에 59초 · 60초 다섯 번씩 → 고정 윈도우 10번 통과 · 슬라이딩 5번 | 고침 |
| 2-summary 「구현 세부사항」 표(`X-RateLimit-*`) | 낡음 | 「업계 관례다 (확인 필요)」 → 관례가 맞다. 표준으로 만드는 IETF 초안은 2026-11 의 12판이고 `X-` 없는 `RateLimit` · `RateLimit-Policy` 를 정의한다. 아직 RFC 가 아니다 | [`draft-ietf-httpapi-ratelimit-headers-12`](https://www.ietf.org/archive/id/draft-ietf-httpapi-ratelimit-headers-12.txt)(2026-11-20): "This document defines the RateLimit-Policy and RateLimit HTTP header fields" · 부록: "Commonly used header field names are: X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset" · 13판은 아직 없다(404) | 고침 |
| 2-summary 「동작 방식 (2)」 · 「더 들어가면」 | 구조 | 클래스 이름이 「Counter」인데 동작은 log 라는 이야기가 맨 끝 「더 들어가면」에만 있다 — 「동작 방식 (2)」로 올리고, `flask-limiter` 의 기본값 둘(고정 윈도우 · 헤더 꺼짐)을 「어디서 틀리나」의 한 절로 두는 안 | 위 실행 | 제안 |

글이 맞았던 것: 여섯째부터의 거부와 `0.5` · 둘 다 `10.0` · `200 200 200 429 429` · 열한째의 「초당」 · `reset` 이 늘 지금이라는 것(가짜 시계 2000.7 에 `reset` 2000) · `@wraps` 로 남는 이름.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 1 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web/01-django-models

본 것: `2-summary.md` 452줄 · `1-question.md` 190줄 · `3-answer.md` 328줄(셋 다 끝까지 읽음). 정답 코드를 Django 6.1.4 프로젝트의 `blog/models.py` 로 옮겨 시스템 검사 · `makemigrations` · `sqlmigrate` · `migrate` 를 돌리고, 질문 1 · 2 · 3 · 6 · 8 의 꼴과 삭제 · 검증 · 정렬을 돌렸다. `on_delete` 의 검사와 `RESTRICT` 는 따로 모델을 만들어 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 6」 · 「구현 세부사항」 표 · 3-answer 정답 8 | 사실 | `unique_for_date` 가 `save()` 에서 검사되지 않는 것 「으로 안다 (확인 필요)」 → 검증 때만 지켜진다 · 「시각마다 하나」의 `(추론)` 과 NULL 초안의 `(확인 필요)` → 돌려 확정 · `nulls_distinct` 는 PostgreSQL 에서만 | [Django 문서 `ref/models/fields`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/fields.txt): "This is enforced by :meth:`Model.validate_unique` during model validation but not at the database level." · [`ref/models/constraints`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/constraints.txt): "Unique constraints with ``nulls_distinct`` are ignored for databases besides PostgreSQL." · PostgreSQL 문서 5.5: "By default, two null values are not considered equal in this comparison." · 실행: `full_clean()` 은 `Slug must be unique for Published at date.` · `save()` 는 저장 · 시각까지 같으면 `UNIQUE constraint failed: blog_post.slug, blog_post.published_at` · 같은 슬러그의 초안 둘 저장 | 고침 |
| 2-summary 「어디서 틀리나 8」 | 사실 | `default=0.00` 이 「뜻과 맞는다 (확인 필요)」 → 만든 직후에는 `float`, 다시 읽으면 `Decimal` · (보탬) 자릿수도 검증 때만 — SQLite 에서 `10.00` 이 저장되고 다시 읽을 때 터진다 | 실행: `rating` 이 `0.0` → `refresh_from_db()` 뒤 `Decimal('0.00')` · `Ensure that there are no more than 3 digits in total.` · `decimal.InvalidOperation` | 고침 |
| 2-summary 「어디서 틀리나 11」 | 사실 | `RESTRICT` 의 「함께 가능」이 「설명이 없다 (확인 필요)」 → 문서의 설명과 예를 옮김 | 같은 `ref/models/fields`: "Unlike :attr:`PROTECT`, deletion of the referenced object is allowed if it also references a different object that is being deleted in the same operation, but via a :attr:`CASCADE` relationship." · 실행: 앨범만 지우면 `RestrictedError`, 아티스트를 지우면 셋이 지워진다. `PROTECT` 면 `ProtectedError` | 고침 |
| 2-summary 「어디서 틀리나 2 · 3 · 4 · 10」 | 사실 | `(추론)` 셋을 확정하고 검사의 이름을 보탬 — `fields.E320` · `fields.E321` · `on_delete` 없는 `TypeError` · `excerpt=None` 의 `IntegrityError` · `fields.E304` · 빈 `str(author)` | 실행: `Field specifies on_delete=SET_NULL, but cannot be null.` · `NOT NULL constraint failed: blog_post.excerpt` · `Reverse accessor 'Folder.c_set' for 'app.C.x' clashes with reverse accessor for 'app.C.y'.` · 같은 `ref/models/fields`: "The Django convention is to use an empty string, not ``NULL``, as the "no data" state for string-based fields." | 고침 |
| 2-summary 「동작 방식 (4) · (6)」 | 사실 | 기본 역참조 이름의 `(추론)` 확정 · (보탬) `db_table = 'blog_category'` 는 기본값과 같다 · `SlugField` 에 `Index(fields=['slug'])` 를 더하면 인덱스가 둘 | [Django 문서 `ref/models/options`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/options.txt): "joining the model's "app label" ... to the model's class name, with an underscore between them" · `ref/models/fields` 의 `SlugField`: "Implies setting :attr:`Field.db_index` to ``True``." · 실행: `sqlmigrate` 에 `blog_post_slug_b95473f2` 와 `blog_post_slug_cdb902_idx` | 고침 |
| 2-summary 「구현 세부사항」 표 넷 | 사실 | `(확인 필요)` 넷 → `CASCADE` 는 Django 가 흉내 낸다(외래 키에 `ON DELETE` 절 없음) · NULL 의 정렬 자리(SQLite 는 가장 작게, PostgreSQL 은 가장 크게) · 3.0 과 3.1 · `TextChoices` 멤버는 `str` | `ref/models/fields`: "Django emulates the behavior of the SQL constraint ``ON DELETE CASCADE``" · [SQLite 문서](https://www.sqlite.org/lang_select.html): "SQLite considers NULL values to be smaller than any other values for sorting purposes." · [PostgreSQL 문서 7.5](https://www.postgresql.org/docs/current/queries-order.html): "By default, null values sort as if larger than any non-null value" · [Django 3.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/3.0.txt): "Custom enumeration types ``TextChoices``, ``IntegerChoices``, and ``Choices`` are now available" · [3.1 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/3.1.txt): "The new :class:`~django.db.models.RESTRICT` option" · 실행: `-published_at` 에서 초안이 맨 뒤(SQLite) · `Post.Status.DRAFT == 'DF'` | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 + 새 줄 | 사실 | `(확인 필요)` 여섯 → `update()` 와 `auto_now` · `F()` · `AUTH_USER_MODEL` · `through` · `abstract` · `select_related` · (보탬) 파일 끝의 `print` 가 `manage.py` 명령마다 찍힌다 | `ref/models/fields`: "The field isn't updated when making updates to other fields in other ways such as :meth:`QuerySet.update()`" · [`ref/models/expressions`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/expressions.txt): "having the database - rather than Python - update a field's value avoids a *race condition*" · [`topics/auth/customizing`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/auth/customizing.txt) · [`topics/db/models`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/db/models.txt): "This model will then not be used to create any database table." · 실행 | 고침 |
| 2-summary 「동작 방식 (1)」 두 곳 · 「문법」 · 「더 들어가면」 | 낡음 | `id` 의 `(추론)` → 6.0 부터 기본이 `BigAutoField` · `max_length` 가 「필수」 → PostgreSQL(4.2) · SQLite(5.2)에서는 빼도 된다 · `DecimalField` 의 두 인자도 6.1 부터 세 DB 에서 빼도 된다 · 「새 버전에 … 생겼다는 이야기가 있다」 → 6.1 의 `DB_CASCADE` · `DB_SET_NULL` · `DB_SET_DEFAULT` | [Django 6.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/6.0.txt): "``DEFAULT_AUTO_FIELD`` setting now defaults to ``BigAutoField``" · `ref/models/fields`: "It's required for all database backends included with Django except PostgreSQL and SQLite, which supports unlimited ``VARCHAR`` columns." · [6.1 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/6.1.txt): ":attr:`.ForeignKey.on_delete` now supports database-level delete options" · "the :attr:`~django.db.models.DB_CASCADE` option does not trigger the ``pre_delete`` or ``post_delete`` signals" · "are no longer required to be set on Oracle, PostgreSQL, and SQLite" · 실행: `max_length` 없는 `CharField` 가 SQLite 에서 검사를 통과 | 고침 |
| 3-answer 정답 1 · 2 · 3 · 5 · 9 | 질문정답 | 「예상」 셋 → 「결과」 · 정답 3 에 저장 전의 값이 멤버 그대로라는 것을 보탬 · 정답 5 · 9 의 `(추론)` 을 떼고 만들어진 테이블의 칸으로 확정 | 실행: `sqlmigrate` 의 `author_id` · `category_id` · `user_id ... UNIQUE` · `blog_post_tags` | 고침 |
| 2-summary 「어디서 틀리나 6」 | 구조 | 유일성의 세 겹(`unique_for_date` 는 검증만 · `UniqueConstraint` 는 시각까지 · NULL 은 통과)이 한 절의 세 줄에 몰려 있다 — 「누가 · 언제 · 무엇을 막나」 표로 풀고, 날짜 단위를 DB 에서 지키는 제약을 함께 싣는 안(그 제약은 돌려 보지 않았다) | 위 실행 | 제안 |

글이 맞았던 것: `publish()` 뒤의 `'PB'` 와 바뀌는 두 시각 · `['django', 'web', 'python']` · `label` `'초안'` · `SET_NULL` 로 남는 글 · 사용자 하나를 지우면 프로필과 글까지 지워지는 것(`blog.Post: 6 · blog.Author: 1 · auth.User: 1`).\
문장 다듬기: 없음.\
갈래별 수 — 사실 24 · 질문정답 6 · 낡음 4 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 13 의 출처 대조

- 다섯 주제의 고친 자리를 출처(SQLAlchemy 2.1.10 · Alembic · Flask 3.1.3 · Flask-JWT-Extended · Werkzeug 3.1.9 · `limits` · Django REST framework · Django `stable/6.1.x` · Python 3.14 문서 · RFC 6585 · 8725 · 9110 · 9700 · IETF 초안 12판 · PostgreSQL · SQLite · MySQL 소스 · Redis · nginx · OWASP)를 새로 받아 견주고, 정답 코드와 원본의 Flask · pytest · Django 코드를 같은 판의 라이브러리로 처음부터 다시 돌렸다.
- 바로잡은 것 넷(사실):
  - `15-api-rate-limit` 의 단조 시계 「프로세스가 다르면 값을 견줄 수 없다」 → 한 컴퓨터 안에서는 모든 프로세스가 같은 시계를 본다(Python 문서 `time.monotonic`: "the clock is now the same for all processes"). 견줄 수 없는 것은 컴퓨터가 다를 때다.
  - 같은 글 「어디서 틀리나 2」 · 정답 8 의 「빈틈없이 막으려면 `max(1, math.ceil(...))`」 → 1.04초가 남으면 `retry_after` 가 `1.0` 이 되어 1초 뒤의 재시도가 거부된다. 반올림하기 전의 값을 올려야 한다. 「0.1초 이상 남았을 때는 `'1'`」도 1초가 넘으면 맞지 않아 `0.5` 의 예로 좁혔다.
  - `10-flask-sqlalchemy` 표의 「PostgreSQL 에서만 맞는 말」 → 견준 제품은 셋뿐이라 「모든 제품에 맞는 말이 아니다」로 좁혔다.
  - 같은 글의 「부를 때마다 `LegacyAPIWarning`」 → 파이썬의 기본 거르개는 같은 자리의 경고를 되풀이해 보이지 않는다(실행: 세 번 불러 한 번). 「낸다」로 고쳤다.
- 말을 좁히거나 보탠 것 여섯: `10` 의 `synchronize_session=False` 에 옛 값이 남는 기한(만료되어 다시 읽을 때까지) · `12` 의 「따로 돌리면 통과」에서 `(1000, 200)` 묶음을 뺌 · `12` 의 바깥 트랜잭션 방법이 SQLite 에서 듣는 조건(확인하지 못함이던 것을 돌려 확정) · `15` 의 다단계 예에 「같은 1초 안에 몰아서」(초당 9번을 고르게 이으면 사유가 「초당」으로 바뀌지 않는다) · `15` 의 flask-limiter 창은 첫 요청부터 잰다(`limits` 문서 `strategies`) · `01` 정답 8 의 `unique_for_date` 에 폼 검증을 더함.
- 돌리지 못한 것: PostgreSQL · MySQL · Redis · nginx 의 동작 — 문서와 소스의 글자로만 대조했다.

### 묶음 13 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험(450) · 동기화 시험(35) 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(18 · 21 · 28 · 30 · 34)와 `3-answer.md` 의 `### N.` 수(10 · 10 · 10 · 10 · 9)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯은 한 줄도 바뀌지 않았다).
- 정리 글에서 바뀐 줄: 21 · 14 · 17 · 16 · 27 줄을 고치거나 지웠고 27 · 23 · 21 · 19 · 32 줄이 들어왔다 — 모두 사실을 확정하거나 보탠 줄이고 다듬기만 한 줄은 없다.
- 갈래별 수는 고친 자리로 센 것이다(표의 한 줄이 여러 자리를 묶는다). 다섯 주제를 더하면 사실 83 · 질문정답 19 · 낡음 10 · 구조 제안 5 · 확인하지 못함 0 이다.
- 커밋: 주제마다 하나씩.

### 다음 묶음이 알아야 할 것

- 문자열로만 찍는 진짜 코드를 옮겨 돌리면 이번에도 주제마다 그대로는 돌지 않는 곳이 나왔다 — 정의되지 않은 `Profile` · `Tag`(10) · 없는 뷰를 가리키는 `login_view` 와 정수 `identity`(11) · `commit()` 이 깨는 롤백 격리와 `(1000, 200)`(12). 원본의 주석이 라이브러리의 동작과 어긋나는 자리도 있다 — 「UNIQUE 인덱스」(10) · 「추가 제한」(15) · 「서버에 로그인 상태 저장」(11).
- 라이브러리의 기본값이 글의 권고와 반대인 자리를 본다 — flask-limiter 의 고정 윈도우와 꺼진 헤더 · Flask 의 쿠키 세션 · Werkzeug 의 scrypt · Flask-JWT-Extended 의 15분.
- 새로 쓰는 「~ 하면 이런 일이 없다」는 반례를 찾는다 — 올림으로도 0 이 남는 0.05초 미만이 그렇게 나왔다. 시간에 달린 코드는 모듈의 `time` 을 가짜 시계로 바꿔 끼우면 쉬는 길이를 마음대로 돌릴 수 있다.
- Django 의 「필수」 · 「기본」은 판마다 움직인다 — 6.0 의 `BigAutoField` · 6.1 의 DB 단계 `on_delete` 와 `DecimalField` · 5.2 의 SQLite `max_length`. 릴리스 노트를 `stable/6.1.x` 가지에서 받아 낱말로 찾는다.
- SQLite 로만 돌린 결과는 그렇게 적는다 — NULL 의 정렬 자리와 `DecimalField` 의 넘친 값은 DB 마다 다르다. 넘친 `Decimal` 을 저장하면 그 줄을 읽는 모든 조회가 터지므로, 시험용 DB 는 다시 만든다.
- pytest 를 저장소 밖 라이브러리 폴더로 돌릴 때 함께 깔린 플러그인(pytest-django · faker)이 끼어든다 — `-p no:django -p no:faker` 로 끈다.
- MySQL 설명서(`dev.mysql.com`)는 403 으로 받아지지 않았다 — 서버 소스(`sql/sys_vars.cc`)로 기본값을 대조했다.
- 다른 영역에 알릴 것: SQLAlchemy 2.x 의 `commit()` 이 SAVEPOINT 가 아니라 바깥 트랜잭션까지 확정한다는 것 · `Query` 와 `lazy='dynamic'` 이 옛 방식이라는 것 · 격리 수준의 제품별 기본값 · Flask 의 기본 세션이 서명된 쿠키라는 것 · PyJWT 2.10 부터 `sub` 가 문자열이어야 한다는 것 · pbkdf2 의 600,000회 · 429 의 `Retry-After` 가 MAY 라는 것과 `RateLimit` 헤더 초안이 12판이라는 것 · Django 6.0 의 `BigAutoField` 와 6.1 의 `DB_CASCADE` 는 `cs/` 의 DB · 보안 · 네트워크 글과 `languages/python` · 이 폴더의 Django 글(`python-web` 의 나머지)에 같은 사실이 있을 수 있다.

## 묶음 14 (2026-12-31)

기준 `origin/main` = `b782cfc32` · 이 묶음을 시작한 자리 `d63275a84`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-web/` 의 다섯(Django Views · Django Forms · Django REST Framework · Flask 기초 · Flask RESTful API)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 여든 자리 남짓을 Django `stable/6.1.x` 문서와 6.1.4 소스 · Django REST framework 문서와 3.18.3 소스 · Flask 3.1.3 문서와 소스 · Werkzeug 3.1.9 의 바뀐 내용 기록 · marshmallow 의 바뀐 내용 기록과 올리기 안내 · Flask-RESTful 0.3.10 소스 · Flask-JWT-Extended 문서와 4.7.4 소스 · Flask-SQLAlchemy 문서 · PyPI 의 판 기록과 실행으로 확인했다. 다섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64). 바깥 라이브러리는 저장소 밖에 받아 돌렸다 — Django 6.1.4 · Django REST framework 3.18.3 · django-filter 26.2 · Flask 3.1.3 · Werkzeug 3.1.9 · Flask-RESTful 0.3.10 · marshmallow 4.4.0 과 3.26.2 · Flask-JWT-Extended 4.7.4 · PyJWT 2.15.1 · Flask-SQLAlchemy 3.1.1 · SQLAlchemy 2.1.10. DB 는 SQLite 뿐이다 — PostgreSQL 의 `ILIKE` 는 SQLAlchemy 가 만든 SQL 글자로만 보았다. 다섯 주제의 정답 코드는 모두 프로젝트 안에서만 도는 조각이라, Django 셋은 [01 의 모델](../../../../playground/python/python-web/01-django-models/2-summary.md)과 템플릿 · URL 설정을 붙인 프로젝트로, Flask 둘은 파일 그대로 불러와 테스트 클라이언트로 요청을 보내 돌렸다. 개발 서버는 리로더가 모듈을 몇 번 읽는지 볼 때만 로컬 포트에 4초씩 띄웠다. 글 머리의 실행 기록 줄과 「실행 검증」 표는 그때의 기록이고 `metadata.md` 와 짝이라 고치지 않았다. 정답 코드와 원본 예제의 코드 블록 · `1-question.md` 는 고치지 않았다. 다섯 주제에 `4-study.md` 는 없다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

### python-web/02-django-views

본 것: `2-summary.md` 417줄 · `1-question.md` 250줄 · `3-answer.md` 575줄(셋 다 끝까지 읽음). 정답 코드를 `blog/views.py` 로 옮기고 `PostForm` · 템플릿 · 루트 URLconf 를 붙여, 질문 1 · 2 · 3 · 4 · 7 · 8 · 10 의 요청을 테스트 클라이언트로 보냈다. `DEBUG` 를 켠 채와 끈 채로 한 번씩 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (5)」 · 3-answer 풀이 요점 | 사실 | (보탬) 원본의 `PostDeleteView` 는 `get_queryset` 을 좁히지 않아 로그인만 하면 남의 글을 지운다 | 실행: A 가 B 의 글 삭제 주소를 열어 200, POST 뒤 302 이고 그 글이 없어짐 · 같은 글의 수정 주소는 404 | 고침 |
| 2-summary 「어디서 틀리나 4」 | 사실 | Mixin 을 오른쪽에 두면 인증 검사가 「먼저 돌지 않을 수 있다」 → 아예 돌지 않는다(`View.dispatch` 가 `super()` 를 부르지 않는다) · (보탬) 클래스에 `@login_required` 를 붙이면 `AttributeError`, 데코레이터는 `method_decorator` 로 | [Django 문서 `topics/auth/default`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/auth/default.txt): "This mixin should be at the leftmost position in the inheritance list." · [`topics/class-based-views/intro`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/class-based-views/intro.txt): "@method_decorator(login_required, name="dispatch")" · 실행: MRO 가 `… View, LoginRequiredMixin, AccessMixin` 이고 미로그인 요청이 200 · `'function' object has no attribute 'as_view'` | 고침 |
| 2-summary 「어디서 틀리나 3」 · 3-answer 정답 10 | 사실 | (보탬) `select_related('author', 'category')` 로는 01 의 `Author.__str__`(이름이 `User` 에 있다)이 내는 질의가 남는다 · 정답의 「1 + 10」에 `Paginator` 의 개수 질의를 밝힘 | 실행: 10개 한 페이지에 질의 22번(관계를 안 가져올 때) · 12번(`author`, `category`) · 2번(`author__user`, `category`) | 고침 |
| 2-summary 「어디서 틀리나 7」 | 사실 | 「준비되기 전에 계산될 수 있다」에 실제로 나는 오류를 보탬 | 실행: `success_url = reverse('post-list')` 를 둔 뷰 모듈을 URLconf 가 불러오면 `ImproperlyConfigured: … does not appear to have any patterns in it … probably caused by a circular import.` · [`ref/urlresolvers`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/urlresolvers.txt): "It is useful for when you need to use a URL reversal before your project's URLConf is loaded." | 고침 |
| 2-summary 「동작 방식 (3) · (5) · (7)」 · 「구현 세부사항」 표 | 사실 | (보탬) 405 와 `Allow` 헤더 · `LOGIN_URL` 의 기본값과 `?next=` · 핸들러는 루트 URLconf 에만 · `redirect` 의 「(원본 주석 기준)」 → 기본 302, `permanent=True` 면 301 | [`topics/http/decorators`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/http/decorators.txt): "These decorators will return a :class:`django.http.HttpResponseNotAllowed` if the conditions are not met." · [`topics/http/urls`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/http/urls.txt): "Such values can be set in your root URLconf. Setting these variables in any other URLconf will have no effect." · [`topics/http/shortcuts`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/http/shortcuts.txt): "By default, a temporary redirect is issued with a 302 status code. If ``permanent=True``, a permanent redirect is issued with a 301 status code." · 실행: `Allow: GET, POST` · `/accounts/login/?next=/posts/create/` · 끼워 넣은 URLconf 에만 둔 핸들러는 불리지 않음 | 고침 |
| 2-summary 「더 들어가면」 여덟 줄 + 새 두 줄 | 사실 | `(확인 필요)` 여덟 → `get_page`(숫자가 아니면 첫 페이지 · 음수 · 0 · 넘는 번호는 마지막) · `select_related` 와 `prefetch_related` · `DEBUG` 가 꺼져야 불리는 핸들러 · `get_success_url` · 405 둘 · `F()` · CSRF 의 403 · (보탬) 프로필 없는 사용자의 500 · `[:5]` 의 「최신」은 모델의 정렬에서 온다 | [`ref/paginator`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/paginator.txt): "If the page isn't a number, it returns the first page. If the page number is negative or greater than the number of pages, it returns the last page." · [`ref/models/querysets`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/querysets.txt): "``prefetch_related``, on the other hand, does a separate lookup for each relationship, and does the 'joining' in Python." · [`ref/models/expressions`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/models/expressions.txt): "avoids a *race condition*" · 실행: `PostAPIView` 의 `Allow: GET, POST, HEAD, OPTIONS` · 토큰 없는 POST 가 403 · 같은 글을 둘이 읽고 저장하면 1 → 2, `F` 식은 2 → 4 · `DEBUG=False` 에서만 `C404` · `C500` 화면 | 고침 |
| 2-summary 「어디서 틀리나 10」 · 「구현 세부사항」 표 | 낡음 | 「최근 Django 는 ASGI 로도 … (확인 필요)」 둘 → 3.0 부터 ASGI | [Django 3.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/3.0.txt)의 "ASGI support" 절 · [`howto/deployment`](https://github.com/django/django/blob/stable/6.1.x/docs/howto/deployment/index.txt): "Django currently supports two interfaces: WSGI and ASGI." | 고침 |
| 3-answer 정답 1 · 2 · 3 · 4 · 7 · 8 | 질문정답 | 「예상」 넷 → 「결과」 · 정답 4 에 로그인한 뒤의 405 를 보탬 · 정답 7 의 `(추론)` → 돌린 결과(A 의 글 200, B 의 글 404) · 정답 8 의 `custom_404` 에 `DEBUG = False` 라는 조건 | 실행: 미로그인 `PUT` 302 → 로그인 뒤 405 · `DEBUG=True` 의 `/posts/abc/` 는 Django 의 디버그 화면 | 고침 |
| 2-summary 「동작 방식 (8)」 | 구조 | N+1 의 풀이와 `select_related` 가 「URL 이름과 reverse_lazy」 절 끝에 붙어 있다 — 「질의의 시점」을 따로 떼어 (2) 의 목록 뷰 옆에 두는 안. 정답 10 의 근거도 「(8) 아래」로 가리켜 찾기 어렵다 | 읽기 | 제안 |

글이 맞았던 것: 비공개 글의 404 와 그대로인 조회수 · 검증 실패 때 오류가 담긴 폼 · `object_list` 와 `post_list` · `commit=False` 뒤 `save_m2m()` · `safe=False` 없는 리스트의 `TypeError` · `/posts/create/` 가 `<int:pk>` 에 맞지 않는 것.\
문장 다듬기: 없음.\
갈래별 수 — 사실 16 · 질문정답 10 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web/04-django-forms

본 것: `2-summary.md` 424줄 · `1-question.md` 237줄 · `3-answer.md` 373줄(셋 다 끝까지 읽음). 정답 코드에 모델과 `django.shortcuts` 의 import 를 붙여 질문 1 · 2 · 3 · 4 · 7 · 8 을 돌렸다. 원본 파일을 그대로도 돌려 어디서 멈추는지 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 5」 · 「구현 세부사항」 표 | 사실 | `' 123 '` 이 「통과하고 … `'123'` 이 저장될 수 있다 · 기본으로 벗긴다면 닫힌다(확인 필요)」 → `CharField` 의 기본값이 `strip=True` 라 틈은 닫혀 있고 끝의 `name.strip()` 은 하는 일이 없다. 열리는 것은 `strip=False` 일 때 | [Django 문서 `ref/forms/fields`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/forms/fields.txt): "If ``True`` (default), the value will be stripped of leading and trailing whitespace." · 실행: `' 123 '` 이 `이름에 숫자만 사용할 수 없습니다.` 로 막힘 · `' 홍 '` 은 `Ensure this value has at least 2 characters (it has 1).` · `strip=False` 면 통과하고 `'123'` | 고침 |
| 2-summary 「어디서 틀리나 1」 | 사실 | (보탬) `clean()` 은 아무것도 돌려주지 않아도 `cleaned_data` 가 남는다 — 값이 사라지는 것은 `clean_<필드명>()` 쪽 | Django 6.1.4 `django/forms/forms.py` 의 `_clean_form`: `if cleaned_data is not None: self.cleaned_data = cleaned_data` · 실행: `return` 없는 `clean()` 뒤에도 두 칸이 남음 · `return` 없는 `clean_name` 은 `None` | 고침 |
| 2-summary 「어디서 틀리나 8」 | 사실 | 이름 오류의 `(추론)` → `NameError: name 'Post' is not defined` 이고 끝의 `print` 는 찍히지 않는다 | 실행: 원본 파일을 그대로 돌림 | 고침 |
| 2-summary 「동작 방식 (5)」 | 사실 | (보탬) 수정만 하는 원본에서는 `form.save()` 로 되지만 같은 폼으로 새 글을 저장하면 `author` 가 비어 멈춘다 | 실행: `IntegrityError: NOT NULL constraint failed: blog_post.author_id` | 고침 |
| 2-summary 「구현 세부사항」 표 두 줄 · 3-answer 정답 1 | 사실 | `clean_<필드명>()` 이 불리는 조건의 `(확인 필요 — 공식 문서 문구)` → 소스의 한 `try` · 기본 문구의 `(확인 필요)` → 6.1.4 의 영어와 한국어 문구 | 같은 `forms.py` 의 `_clean_fields`(필드 검사와 `clean_%s` 가 한 `try` 안) · 실행: `clean_name` 이 `'007'` 에서만 불림 · `값이 최소 2자 이상이어야 합니다 (현재 1자).` | 고침 |
| 2-summary 「더 들어가면」 일곱 줄 | 사실 | `(확인 필요)` 일곱 → 폼셋의 관리 폼 · `add_error` · 부모의 `clean()` 을 불러야 남는 유일성 검사 · 두 단계의 검사 · 폼으로만 막는 중복 · CBV · CSRF 의 403 | [`topics/forms/modelforms`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/forms/modelforms.txt): "There are two main steps involved in validating a ``ModelForm``" · "If you would like to override the ``clean()`` method and maintain this validation, you must call the parent class's ``clean()`` method." · [`ref/forms/api`](https://github.com/django/django/blob/stable/6.1.x/docs/ref/forms/api.txt): "This method allows adding errors to specific fields from within the ``Form.clean()`` method" · 실행: 관리 폼 없이 보내면 `ManagementForm data is missing or has been tampered with.` · 같은 제목의 폼 둘이 모두 통과하고 글이 둘 저장됨 · 토큰 없는 POST 가 403 | 고침 |
| 2-summary 「더 들어가면」 렌더 방식 | 낡음 | 「최근 버전에는 `as_div` 도 있다고 알려져 있다」 → 4.1 에 들어왔고 5.0 부터 `{{ form }}` 의 기본 | [Django 4.1 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/4.1.txt): ":attr:`.Form.template_name_div` attribute, and matching :meth:`.Form.as_div`" · [5.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/5.0.txt): "The default form and formset rendering style is changed to the div-based." · 실행: `str(form)` 이 `<div>` 로 시작 | 고침 |
| 3-answer 정답 1 · 2 · 3 · 4 | 질문정답 | 「예상」 넷 → 「결과」 | 실행: `{'__all__': ['버그 리포트는 최소 30자 이상 상세히 작성해주세요.']}` · `부적절한 단어가 포함되어 있습니다: spam` · `scam` · `None` · 실패한 POST 가 200 과 입력이 남은 폼 | 고침 |
| 2-summary 「어디서 틀리나 5」 | 구조 | 이 절의 제목 「`isdigit()` 검사 뒤에 `strip()` 한다」는 기본 설정에서는 틀리는 자리가 아니다 — 제목을 「`strip=False` 일 때만 열리는 틈」 쪽으로 바꾸거나 「더 들어가면」으로 옮기는 안(제목은 고치지 않았다) | 위 실행 | 제안 |

글이 맞았던 것: 검사의 차례 · `clean()` 의 오류가 폼 전체에 붙는 것 · 실패한 칸이 `cleaned_data` 에서 빠져 대괄호가 `KeyError` 인 것 · 자기 자신을 빼지 않으면 제목을 그대로 둔 수정이 막히는 것 · 저장 전 객체에 태그를 붙이지 못하는 것(`ValueError`) · `isdigit()` 이 `'１２３'` · `'²³'` 에도 참인 것.\
문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 5 · 낡음 1 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web/05-django-rest

본 것: `2-summary.md` 439줄 · `1-question.md` 277줄 · `3-answer.md` 573줄(셋 다 끝까지 읽음). 정답 코드에서 `REST_FRAMEWORK` 만 설정 파일로 옮기고 나머지를 `blog/api.py` 로 두어, 질문 1 · 2 · 3 · 6 · 7 · 8 · 9 의 요청을 `APIClient` 로 보냈다. 커스텀 페이지네이션과 권한은 뷰에 붙여 한 번 더 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (3)」 · 3-answer 정답 5 | 사실 | (보탬) `author` 가 `Meta.fields` 에 쓰기 가능한 채 남아 있다 — 생성에서는 빼면 400 이고 넣은 값은 덮어써지지만, 수정에서는 `PATCH {"author": …}` 로 작성자가 바뀐다. `read_only_fields` 에 넣으면 둘 다 풀린다 | 실행: `{"slug": ["This field is required."], "author": […], "tag_ids": […]}` · `author=A` 로 보낸 글의 작성자가 B · PATCH 뒤 작성자가 B 로 바뀜 · `read_only_fields` 에 더한 뒤에는 201 이고 PATCH 의 `author` 가 무시됨 | 고침 |
| 2-summary 「동작 방식 (1)」 | 사실 | (보탬) `read_only` 이고 `default` · `allow_null` 이 없는 필드는 `source` 의 길 중간이 `None` 이면 그 키가 응답에서 빠진다 | 실행: 카테고리 없는 글의 응답 키에 `category_name` 이 없음(있는 글은 `"c1"`) | 고침 |
| 2-summary 「어디서 틀리나 5」 | 사실 | 「예외가 나 서버 오류가 된다 `(추론)`」 → `RelatedObjectDoesNotExist` 와 500 | 실행 | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | SQL 모양의 `(확인 필요)` → SQLite 에서 잰 질의 수 | 실행: 20개 한 페이지에 3번(개수 · JOIN 한 목록 · 태그) · `select_related` · `prefetch_related` 를 빼면 82번 | 고침 |
| 2-summary 「더 들어가면」 일곱 줄 + 새 두 줄 | 사실 | `(확인 필요)` 일곱 → 다섯 믹스인 · `ReadOnlyModelViewSet` · `get_serializer_class` · `authtoken` · 첫 인증 클래스가 가르는 401 과 403 · `CursorPagination` · 프로세스마다 따로인 쓰로틀 캐시와 429 · (보탬) `unique_for_date` 검사가 빈 날짜에서 내는 500 · 필수인 `slug` 와 `tag_ids` | [DRF 문서 `viewsets`](https://github.com/encode/django-rest-framework/blob/master/docs/api-guide/viewsets.md): "The actions provided by the `ModelViewSet` class are `.list()`, `.retrieve()`, `.create()`, `.update()`, `.partial_update()`, and `.destroy()`." · [`authentication`](https://github.com/encode/django-rest-framework/blob/master/docs/api-guide/authentication.md): "The first authentication class set on the view is used when determining the type of response" · [`pagination`](https://github.com/encode/django-rest-framework/blob/master/docs/api-guide/pagination.md): "ensures that the client will never see the same item twice when paging through records" · [`throttling`](https://github.com/encode/django-rest-framework/blob/master/docs/api-guide/throttling.md): "The throttle classes provided by REST framework use Django's cache backend." · [Django 문서 `topics/cache`](https://github.com/django/django/blob/stable/6.1.x/docs/topics/cache.txt): "each process will have its own private cache instance" · 실행: 세션 인증이 첫째면 403, 토큰 인증이 첫째면 401 과 `WWW-Authenticate: Token` · 한도 3 에서 넷째 요청이 429 와 `Retry-After: 3600` · `published_at` 이 빈 글의 생성과 수정이 `'NoneType' object has no attribute 'day'` 로 500(`rest_framework/validators.py` 의 `UniqueForDateValidator.filter_queryset`) | 고침 |
| 3-answer 정답 1 · 2 · 3 · 7 · 요구 조건 20 | 질문정답 | 「예상」 셋 → 「결과」 · 정답 2 의 거절에 403 과 문구 · 정답 7 에 돌린 결과(붙이기 전 200 · 204, 붙인 뒤 403) · 표의 「`print(...)` 일곱 줄」 → 여덟 줄 | 실행: `summary` 203자와 200자 · 공개글 25개 가운데 20개와 `next` · `GET …/publish/` 405(`Allow: POST, OPTIONS`) · 정답 코드와 시작 코드의 `print` 가 여덟 줄 | 고침 |
| 1-question 질문 5 · 2-summary 「동작 방식 (3)」 | 구조 | 질문 5 는 「글쓴이를 요청 본문에서 받지 않고」를 전제로 묻는데 정답 코드는 `author` 를 본문에서 필수로 받는다 — 정답 코드의 `read_only_fields` 에 `author` 를 넣거나(코드 블록은 고치지 않았다) 질문의 전제를 「서버가 덮어쓴다」로 바꾸는 안 | 위 실행 | 제안 |

글이 맞았던 것: 부분 수정에서 헛걸리는 `validate()`(카테고리가 있는 글의 `status` 만 보내면 400) · 목록과 `popular` 에서 불리지 않는 `has_object_permission` · `popular` 가 `search` 를 무시하고 리스트만 주는 것 · `SAFE_METHODS` · 붙이지 않아 쓰이지 않는 `CustomPagination`(`?page_size=3` 을 보내도 20개).\
문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 7 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web/06-flask-basics

본 것: `2-summary.md` 415줄 · `1-question.md` 288줄 · `3-answer.md` 383줄(셋 다 끝까지 읽음). 정답 코드를 그대로 불러와 템플릿이 없는 채와 만든 채로 한 번씩 테스트 클라이언트로 돌리고, 데코레이터의 차례 · `@wraps` · 디버그 모드 · 리로더는 작은 앱으로 따로 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 7」 · 3-answer 정답 1 | 사실 | (보탬) 404 핸들러의 템플릿이 없으면 모든 404 가 500 으로 바뀐다 | 실행: 템플릿 없이 `/user/abc` · 없는 주소가 `{"error": "서버 오류"}` 와 500, `errors/404.html` 을 만든 뒤에는 404 | 고침 |
| 2-summary 「동작 방식 (6)」 · 3-answer 정답 5 · 6 | 사실 | 순서를 뒤집었을 때의 `(추론)` → 돌린 결과 · 「라우팅에 문제가 생긴다」에 실제 오류를 보탬 | 실행: 뒤집은 뷰가 로그인 없이 200 · 감싼 뷰 하나는 `decorated_function` 엔드포인트로 등록, 둘째에서 `AssertionError: View function mapping is overwriting an existing endpoint function: decorated_function` | 고침 |
| 2-summary 「어디서 틀리나 8」 · 「구현 세부사항」 표 · 「더 들어가면」 | 사실 · 낡음 | `get_json()` 이 깨지는 꼴의 `(확인 필요)` 셋 → 415 · 400 · 500 의 세 갈래와 판(2.1.0 부터 400, 2.3.0 부터 415) · (보탬) `silent=True` 는 `None` | [Werkzeug 바뀐 내용 기록](https://github.com/pallets/werkzeug/blob/3.1.9/CHANGES.rst) 2.3.0: "``Request.get_json()`` will raise a ``415 Unsupported Media Type`` error if the ``Content-Type`` header is not ``application/json``, instead of a generic 400." · 2.1.0: "will raise a 400 ``BadRequest`` error" · 실행: 폼 본문 · `text/plain` 415 · 깨진 JSON 400 · `[1, 2]` 와 `null` 은 `AttributeError` 로 500 | 고침 |
| 2-summary 「동작 방식 (1)」 | 사실 | 「`methods` 를 주지 않으면 GET 만」에 스스로 더해지는 `HEAD` · `OPTIONS` 와 405 를 보탬 · `int` 는 부호 없이 숫자로만 적은 정수(0 은 맞고 -1 은 맞지 않는다) | [Flask 문서 `quickstart`](https://github.com/pallets/flask/blob/3.1.3/docs/quickstart.rst): "``int``    accepts positive integers" · 실행: 규칙의 메서드가 `GET, HEAD, OPTIONS` · `POST /hello/x` 405 · `/user/0` 은 200 · `/user/-1` 은 맞지 않음 | 고침 |
| 2-summary 「동작 방식 (3) · (6) · (8)」 · 「어디서 틀리나 2 · 3」 · 표 두 줄 · 3-answer 정답 3 · 7 · 9 | 사실 | `(추론)` · `(확인 필요)` 여덟 → PRG · 쿠키에서 읽히는 세션 내용 · `ConfigAttribute` 인 `secret_key` 와 덮이는 값 · 쿼리스트링으로 붙는 인자 · `BuildError` 와 두 요청의 500 · `session_interface` | Flask 3.1.3 `src/flask/sansio/app.py`: `secret_key = ConfigAttribute[…]("SECRET_KEY")` · 실행: 설정 뒤 `secret_key` 가 `dev-secret` · 세션 쿠키의 첫 토막 `eyJ1c2VyX2lkIjoxfQ` · `url_for('posts', next=…, page=2)` 가 `/posts?next=…&page=2` · `Could not build url for endpoint 'login'` · `NameError: name 'find_item' is not defined` | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | (보탬) `g` 는 문서로는 애플리케이션 컨텍스트에 속한다 — 요청마다 함께 만들어지고 버려져 결과가 같다 | [Flask 문서 `appcontext`](https://github.com/pallets/flask/blob/3.1.3/docs/appcontext.rst): "When a Flask application begins handling a request, it pushes an application context and a :doc:`request context </reqcontext>`. When the request ends it pops the request context then the application context." · 실행: 앞 요청에서 넣은 `g.v` 가 다음 요청에 없음 | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 | 사실 | `(확인 필요)` 여섯 → Blueprint 의 엔드포인트 이름 · 디버거의 위험 · 디버그 모드에서 불리지 않는 500 핸들러 · 개발 서버의 경고 · `flask --app … run` 의 `__name__` · 두 번 찍히는 최상위 `print` | `quickstart`: "The debugger allows executing arbitrary Python code from the browser. It is protected by a pin, but still represents a major security risk." · [`errorhandling`](https://github.com/pallets/flask/blob/3.1.3/docs/errorhandling.rst): "In debug mode, a handler for "500 Internal Server Error" will not be used." · 실행: `url_for('blog.blog_detail', post_id=7)` 이 `/blog/7` · 디버그를 켜면 `ZeroDivisionError` 가 핸들러로 가지 않음 · `flask --app … run` 에서 `__name__` 이 모듈 이름이고 끝의 줄이 찍힘 · 「Restarting with stat」 앞뒤로 한 번씩 | 고침 |
| 2-summary 「어디서 틀리나 9」 · 표 | 낡음 | Django 의 ASGI 와 Flask 의 `async def` 뷰가 「알려져 있다 (확인 필요)」 → Django 3.0 · 3.1, Flask 2.0.0 | [Flask 바뀐 내용 기록](https://github.com/pallets/flask/blob/3.1.3/CHANGES.rst) 2.0.0: "Support async views, error handlers, before and after request, and teardown functions." · [Django 3.1 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/3.1.txt)의 "Asynchronous views and middleware support" 절 | 고침 |
| 3-answer 정답 1 · 2 · 3 · 4 | 질문정답 | 「예상」 넷 → 「결과」 | 실행: `User ID: 42` · `/blog/7` · 직접 실행한 서버가 도는 4초 동안 끝의 줄이 찍히지 않음, import 하면 아홉 줄이 바로 찍힘 | 고침 |
| 2-summary 「어디서 틀리나 3 · 7」 | 구조 | 원본 그대로는 실패하는 경로가 두 절에 나뉘어 있고 결과(500)가 겹친다 — 「주소 · 무엇이 없어서 · 받는 응답」 표 하나로 모으는 안 | 위 실행 | 제안 |

글이 맞았던 것: 변환기의 타입과 맞지 않는 주소 · 등록해야 살아나는 Blueprint · 서버가 도는 동안 닿지 않는 끝의 `print` · `after_request` 가 응답을 돌려줘야 하는 것(돌려주지 않으면 `TypeError`) · 한 번만 보이는 `flash` · 비밀 키 없는 `flash` 의 `RuntimeError`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 20 · 질문정답 10 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web/07-flask-api

본 것: `2-summary.md` 429줄 · `1-question.md` 266줄 · `3-answer.md` 428줄(셋 다 끝까지 읽음). 정답 코드를 그대로 불러와 가입 → 로그인 → 글 쓰기 · 고치기 · 지우기 → 갱신을 테스트 클라이언트로 돌렸다. marshmallow 4.4.0 과 3.26.2 로, `debug` 를 끈 채와 켠 채로 한 번씩 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (2)」 · 「더 들어가면」 · 3-answer 정답 1 | 낡음 | 「marshmallow 4 에서는 … 바뀌었다는 변경이 있다 (확인 필요)」 → 4.0.0 부터 `@validates` 메서드가 `data_key` 를 받아야 하고, 원본 그대로는 `username` 이 길이 규칙을 통과한 가입마다 500 이다 | [marshmallow 바뀐 내용 기록](https://github.com/marshmallow-code/marshmallow/blob/dev/CHANGELOG.rst) 4.0.0 (2025-04-16): "*Backwards-incompatible*: Decorated methods now receive ``data_key`` as a keyword argument." · 실행: 4.4.0 에서 `TypeError: UserSchema.validate_username() got an unexpected keyword argument 'data_key'` 와 500, 인자를 받게 고치면 통과 · 3.26.2 에서 201 | 고침 |
| 2-summary 「구현 세부사항」 표 · 「더 들어가면」 · 3-answer 정답 3 | 사실 | 토큰 거절의 상태 코드 `(확인 필요)` 셋 → 401 과 422 · (보탬) `debug` 가 꺼진 앱에서는 Flask-RESTful 이 그 거절을 500 으로 바꾼다 | Flask-JWT-Extended 4.7.4 `default_callbacks.py`(없는 토큰 `HTTPStatus.UNAUTHORIZED`, 맞지 않는 토큰 `HTTPStatus.UNPROCESSABLE_ENTITY`) · Flask-RESTful 0.3.10 `__init__.py` 의 `_handle_flask_propagate_exceptions_config`(`if not isinstance(e, HTTPException) and propagate_exceptions: raise`) · 실행: 디버그를 켜면 `Missing Authorization Header` 401 · `Only non-refresh tokens are allowed` 422 · `Only refresh tokens are allowed` 422, 끄면 셋 다 `{"message": "Internal Server Error"}` 500, `PROPAGATE_EXCEPTIONS = True` 면 다시 401 | 고침 |
| 2-summary 「동작 방식 (4)」 · 「더 들어가면」 두 줄 | 사실 | 「요청으로 정할 수 없다」에 400 을 보탬 · `unknown` 과 `fields.Method` 의 `(확인 필요)` 둘 | [marshmallow 올리기 안내](https://github.com/marshmallow-code/marshmallow/blob/dev/docs/upgrading.rst): "Schemas raise ``ValidationError`` when deserializing data with unknown keys" · 실행: `{"errors": {"author_id": ["Unknown field."]}}` · `id` · `author_name` 도 같은 400 | 고침 |
| 2-summary 「어디서 틀리나 6 · 7 · 8 · 9」 · 3-answer 정답 8 | 사실 · 낡음 | 500 의 `(추론)` 둘 → `IntegrityError` 와 500 · (보탬) 16바이트 키의 경고 · JSON 이 아닌 로그인의 `(확인 필요)` → 415 · 리로더의 `(확인 필요)` → 두 번 도는 것은 `app.run` 앞의 줄 | 실행: 같은 이메일 500 · 같은 사용자명 400 · `InsecureKeyLengthWarning: The HMAC key is 16 bytes long, which is below the minimum recommended length of 32 bytes for SHA256.` · 폼 본문의 로그인 415 · Werkzeug 바뀐 내용 기록(묶음의 06 과 같은 대목) | 고침 |
| 2-summary 「구현 세부사항」 표 두 줄 | 사실 | 해시 형식의 `(확인 필요)` → scrypt · `ilike` 에 DB 마다의 SQL | 실행: 저장된 값이 `scrypt:32768:8:1$…` · SQLAlchemy 2.1.10 이 만든 SQL — SQLite `lower(post.title) LIKE lower(?)`, PostgreSQL `post.title ILIKE …`(PostgreSQL 은 돌리지 않았다) | 고침 |
| 2-summary 「더 들어가면」 나머지 다섯 줄 · 「동작 방식 (6)」 | 사실 · 낡음 | `(확인 필요)` 다섯 → `LegacyAPIWarning` 을 내는 `Query.get_or_404` · 정수 identity 의 422 · 404 를 내는 쪽 번호와 없는 `max_per_page` · Flask-RESTful 의 마지막 판 · 차단 목록 콜백의 이름 · (보탬) `?page=abc` 는 기본값 | [Flask-SQLAlchemy 문서 `queries`](https://github.com/pallets-eco/flask-sqlalchemy/blob/main/docs/queries.rst): "user = db.get_or_404(User, id)" · PyPI 의 판 기록(0.3.10 이 2023-05-21) · [Flask-JWT-Extended 문서 `blocklist_and_token_revoking`](https://github.com/vimalloc/flask-jwt-extended/blob/main/docs/blocklist_and_token_revoking.rst): "token_in_blocklist_loader" · 실행: `The Query.get() method is considered legacy` · `Subject must be a string` 422 · `?page=9` · `?page=0` · `?per_page=0` 404 · 글 30개에 `?per_page=10000` 이 한 쪽에 30개 | 고침 |
| 3-answer 정답 1 · 2 · 3 | 질문정답 | 「예상」 셋 → 「결과」(돌린 판을 적음) | 실행: `{"id": 1, "username": "kim", "email": "kim@ex.com"}` 201 · 제목만 보낸 PUT 이 200 과 원래 본문 · 남의 글 403 · 없는 글 404 | 고침 |
| 1-question 준비물 · 2-summary 「어디서 틀리나」 | 구조 | 준비물의 `pip install … marshmallow` 가 지금은 4.x 를 깔아 정답 코드가 가입에서 멈춘다 — 준비물에 `marshmallow<4` 를 적거나 정답 코드의 `validate_username` 에 `**kwargs` 를 받게 하고, 「어디서 틀리나」에 한 절로 올리는 안(질문 글과 코드 블록은 고치지 않았다) | 위 실행 | 제안 |

글이 맞았던 것: 응답에서 빠지는 `password` · `partial=True` 와 그대로인 본문 · 남의 글의 403 · identity 를 `int` 로 바꿔 견주는 까닭 · 같은 메시지의 401 둘 · import 하면 뜨지 않는 서버와 바로 찍히는 여덟 줄.\
문장 다듬기: 없음.\
갈래별 수 — 사실 13 · 질문정답 6 · 낡음 6 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 14 의 출처 대조

- 다섯 주제의 고친 자리를 출처(Django `stable/6.1.x` 문서와 6.1.4 소스 · Django REST framework 문서와 3.18.3 소스 · Flask 3.1.3 문서와 소스 · Werkzeug 3.1.9 와 marshmallow 의 바뀐 내용 기록 · Flask-SQLAlchemy · Flask-JWT-Extended 문서 · PyPI)를 새로 받아 견주고, 다섯 정답 코드를 같은 판의 라이브러리로 처음부터 다시 돌렸다. 기록에 옮긴 인용문은 모두 원문에 그대로 있었다.
- 바로잡은 것 넷(사실):
  - `06-flask-basics` 의 「`int` 는 양의 정수만」 → `/user/0` 이 200 이다. 문서의 말은 "accepts positive integers" 이지만 실제로는 부호 없이 숫자로만 적은 정수를 받는다.
  - 같은 글의 「모듈 최상위의 `print` 가 두 번 찍힌다」 → `flask --app … run --debug` 일 때의 이야기다. 원본처럼 직접 실행하면 `app.run` 앞의 줄만 두 번 찍히고 끝의 줄은 찍히지 않는다(실행: 두 방법으로 띄움). 같은 글 「동작 방식 (8)」 · 정답 4 와 어긋나 있었다.
  - `02-django-views` 의 클래스 속성 `reverse` 가 「서버가 뜨지 못한다」 → `runserver` 와 `check` 는 멈추지만, WSGI 애플리케이션은 만들어지고 요청이 500 으로 끝난다(실행).
  - `07-flask-api` 의 「가입 요청마다 `TypeError`」 → `username` 이 길이 규칙에 걸리면 `@validates` 가 불리지 않아 400 이다(실행: marshmallow 4.4.0 에서 한 글자 이름).
- 말을 좁히거나 보탠 것 다섯: `05` 의 빠지는 키에 `read_only` · `default` · `allow_null` 조건(실행: `allow_null=True` 면 `null`) · `05` 의 초안은 「만들지도 고치지도 못한다」(읽기는 된다) · `06` 의 415 에 `application/…+json` 예외(실행: `application/vnd.api+json` 은 201) · `07` 의 같은 이메일 응답은 `debug` 를 껐을 때의 본문이고 켜면 디버거 화면 · `04` 「어디서 틀리나 1」에서 끼어든 줄 때문에 「까닭이다」가 엉뚱한 문장을 가리키던 차례.
- 돌리지 못한 것: PostgreSQL 의 `ILIKE` — SQLAlchemy 가 만든 SQL 글자로만 대조했다.

### 묶음 14 의 검사

- `check_notes.py --all`: 901 PASS / 0 FAIL(고치기 전과 같다) · `check_question_form.py --all`: cs 814 · playground 243 · languages 722 · history 87 PASS / 0 FAIL · 검사기 시험(450) · 동기화 시험(35) 통과 · `gen_area_readme.py --check` 통과.
- 제목 줄: 다섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다.
- 질문의 번호와 수: `1-question.md` 의 번호 줄 수(31 · 25 · 30 · 35 · 33)와 `3-answer.md` 의 `### N.` 수(10 · 9 · 10 · 10 · 10)가 고치기 전과 같다. 파일 목록도 같다(주제마다 넷).
- 질문의 글을 고친 곳: 없다(`1-question.md` 다섯은 한 줄도 바뀌지 않았다).
- 정리 글에서 바뀐 줄: 15 · 15 · 9 · 23 · 18 줄을 고치거나 지웠고 21 · 17 · 13 · 27 · 21 줄이 들어왔다 — 모두 사실을 확정하거나 보탠 줄이고 다듬기만 한 줄은 없다.
- 갈래별 수는 고친 자리로 센 것이다(표의 한 줄이 여러 자리를 묶는다). 다섯 주제를 더하면 사실 74 · 질문정답 38 · 낡음 12 · 구조 제안 5 · 확인하지 못함 0 이다.
- 커밋: 주제마다 하나씩.

### 다음 묶음이 알아야 할 것

- 이 폴더의 정답 코드는 프로젝트의 한 조각이다 — 모델 · 템플릿 · 설정을 붙여 실제로 요청을 보내면 「정의만 하고 붙이지 않은 것」과 「한쪽만 막은 것」이 나온다. 이번에 나온 것: 수정만 좁히고 삭제는 좁히지 않은 뷰(02) · `perform_create` 로 덮어쓰지만 수정에서는 열려 있는 `author`(05) · 템플릿이 없어 404 를 500 으로 바꾸는 핸들러(06).
- 「그대로 깔면 최신판」인 준비물은 판을 본다 — marshmallow 4 는 `@validates` 의 인자 꼴을 바꿔 07 의 정답 코드가 가입에서 멈춘다. 주판(major)이 오른 라이브러리는 옛 판과 새 판으로 한 번씩 돌린다.
- 라이브러리 둘이 만나는 자리의 오류 응답은 한쪽 문서로 알 수 없다 — Flask-RESTful 은 `debug` 가 꺼져 있으면 Flask-JWT-Extended 의 401 · 422 를 500 으로 바꾼다. 디버그를 끈 채와 켠 채로 한 번씩 돌린다.
- 01 의 모델에 다른 주제의 코드를 붙이면 그 모델의 성질이 따라온다 — `unique_for_date` 가 DRF 의 검사로 옮겨 가 빈 날짜에서 500 이 되고, `Author.__str__` 이 `User` 를 읽어 `select_related('author')` 로는 N+1 이 남는다.
- 「~ 할 수 있다 (확인 필요)」는 기본값을 먼저 본다 — `CharField` 의 `strip=True` 가 04 의 「틈」을 처음부터 닫고 있었다.
- 테스트 클라이언트는 기본으로 CSRF 검사를 건너뛴다 — 403 을 보려면 `enforce_csrf_checks=True` 로 만든다. `r.context` 는 `setup_test_environment()` 를 부른 뒤에만 채워진다.
- 개발 서버를 띄워 볼 때는 `timeout` 으로 몇 초만 돌리고 출력을 파일로 받는다(인터럽트 신호를 보내면 셸까지 끊긴다).
- 다른 영역에 알릴 것: Werkzeug 2.3.0 부터 JSON 이 아닌 요청의 `get_json()` 이 415 라는 것 · marshmallow 4.0.0 의 `@validates` 인자 · Flask-RESTful 과 Flask-JWT-Extended 를 함께 쓸 때의 `PROPAGATE_EXCEPTIONS` · Django 5.0 의 `<div>` 기본 렌더와 4.1 의 `as_div` · DRF 에서 첫 인증 클래스가 401 과 403 을 가른다는 것은 `cs/` 의 네트워크 · 보안 글과 `languages/python` · 이 폴더의 나머지(`python-web` 08 부터 · `python-web-deep`)에 같은 사실이 있을 수 있다.

## 묶음 15 (2026-12-31)

기준 `origin/main` = `b7b9fd2e1` · 이 묶음을 시작한 자리 `7abee41b7`. 고치기 전 `check_notes.py --all` 901 PASS / 0 FAIL.\
`python-web/` 의 여섯(Selenium · Scrapy · Jinja2 · CORS & CSRF · OAuth2 & JWT · GraphQL)이다. 글에 `(확인 필요)` · `(원본에 근거 없음 — 추론)` 로 남아 있던 예순일곱 자리를 Selenium 문서와 4.55.0 소스 · WebDriver 명세 · Chrome 의 헤드리스 안내 · Scrapy 2.20 문서와 소스 · Jinja 3.1.6 문서와 소스 · Flask 3.1.3 문서 · Django `stable/6.1.x` 문서 · django-cors-headers 안내문 · Flask-WTF 문서 · Fetch 표준 · CSP 3 · RFC 6797 · RFC 6749 · RFC 7519 · RFC 9700 · 구글의 OAuth 문서 · python-jose 3.5.0 소스 · PyPI 의 판 기록 · GraphQL 명세(2021-10 판과 2025-09 판) · Strawberry 문서 · Relay 의 Connection 규약과 실행으로 확인했다. 여섯 주제에 그 표시는 남지 않았다.\
실행 환경: 시스템의 Python 3.12.3(우분투 · 리눅스 x86-64) · Chrome 159(헤드리스). 바깥 라이브러리는 저장소 밖에 받아 돌렸다 — selenium 4.55.0 · webdriver-manager 4.1.2 · Scrapy 2.20.0 · itemloaders 1.5.0 · Jinja2 3.1.6 · MarkupSafe 3.0.4 · Flask 3.1.3 · flask-cors 6.1.0 · Flask-WTF 1.3.0 · Django 6.1.4 · django-cors-headers 4.9.0 · python-jose 3.5.0 · cryptography 51.0.1 · strawberry-graphql 0.350.5 · graphql-core 3.3.3 · FastAPI 0.170.8 · graphene 3.4.3. 여섯 주제의 원본 예제를 모두 파일 그대로 돌렸고(Jinja2 는 `Markup` 의 import 한 줄을 고친 판도), 브라우저가 필요한 것(Selenium 의 질문들 · CSP)은 로컬에 만든 페이지를 헤드리스 Chrome 으로 열어 보았다. Scrapy 는 로컬 HTTP 서버에 원본 스파이더와 Pipeline 을 그대로 돌렸다. 구글의 OAuth 흐름은 자격 증명이 없어 돌리지 못했다 — URL 을 만드는 데까지만 돌리고 나머지는 구글 문서로 읽었다.\
정답 코드 블록과 「원본 예제의 조각」 블록은 주석을 뗀 토큰 단위로 견주어 여섯 주제 모두 같음을 확인했다(코드 블록은 고치지 않았다).

### python-web/09-selenium

본 것: `2-summary.md` 414줄 · `1-question.md` 205줄 · `3-answer.md` 622줄(셋 다 끝까지 읽음). 질문 1 · 2 · 3 · 5 · 7 · 9 를 로컬 페이지로 돌렸고(질문 2 는 가정대로 맨 아래에서 네 항목이 한 번 붙는 페이지를 만들었다), 원본 예제를 그대로도 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 6」 | 사실 | `class` 속성이 없으면 `get_attribute` 가 `None` 을 줄 수 있고 `TypeError`(확인 필요) → 빈 문자열 `''` 이 와서 `False` 이고 대기는 `TimeoutException`. `None` 은 프로퍼티도 속성도 없는 이름이나 `get_dom_attribute` 쪽 | selenium 4.55.0 `webelement.py` 의 `get_attribute` 설명글: "This method will first try to return the value of a property with the given name. If a property with that name doesn't exist, it returns the value of the attribute with the same name." · 실행: `get_attribute('class')` → `''` · `get_dom_attribute('class')` → `None` · `get_attribute('nope')` → `None` | 고침 |
| 2-summary 「동작 방식 (7)」 · 「더 들어가면」 | 사실 | `save_screenshot` 이 「브라우저 화면」 · 「보통 뷰포트만 찍는다는 설명이 많다(확인 필요)」 → 뷰포트만 찍는다. 원본 주석의 「전체 페이지」는 맞지 않는다 | [WebDriver 명세](https://www.w3.org/TR/webdriver2/): "WebDriver provides the Take Screenshot command to capture the top-level browsing context's visual viewport" · 실행: 높이 1898 인 페이지를 1920×1080 창에서 찍은 PNG 가 1920×937 | 고침 |
| 2-summary 「어디서 틀리나 1」 | 사실 | 「정확한 합산 방식은 확인 필요」 → 문서의 경고와 잰 값(암시적 3초에 명시적 2 · 5 · 7초 → 3.0 · 6.5 · 10.1초) | [Selenium 문서 waits](https://github.com/SeleniumHQ/seleniumhq.github.io/blob/trunk/website_and_docs/content/documentation/webdriver/waits.en.md): "Do not mix implicit and explicit waits. Doing so can cause unpredictable wait times. For example, setting an implicit wait of 10 seconds and an explicit wait of 15 seconds could cause a timeout to occur after 20 seconds." · 실행 | 고침 |
| 2-summary 「어디서 틀리나 8」 | 사실 | `CSS_SELECTOR` 가 빠르다는 말의 `(확인 필요)` → Python 바인딩이 `By.ID` · `By.NAME` · `By.CLASS_NAME` 을 CSS 선택자로 바꿔 보낸다 | selenium 4.55.0 `remote/locator_converter.py`: `if by == By.ID: return By.CSS_SELECTOR, f'[id="{value}"]'` · 실행: 원본의 오류 문구가 `{"method":"css selector","selector":"[id="username"]"}` | 고침 |
| 2-summary 「어디서 틀리나 2」 · 「어디서 틀리나 8」 · 3-answer 풀이 요점 | 사실 | (보탬) 크기를 주지 않은 헤드리스 창은 이 환경에서 780×580(안쪽 780×437) · 원본을 그대로 돌리면 두 줄을 찍고 10초 뒤 `find_element(By.ID, 'username')` 에서 멈춘다 | 실행(Chrome 159): `window.innerWidth/innerHeight` · `현재 URL: https://example.com/` · `페이지 제목: Example Domain` · `NoSuchElementException` | 고침 |
| 2-summary 「더 들어가면」 넷 + 새 한 줄 | 사실 | `(확인 필요)` 넷 → 4.6 부터의 Selenium Manager(드라이버를 주지 않았을 때만) · `NoSuchElementException` 하나만 무시하고 0.5초마다 · 복수형 찾기에도 걸리는 암시적 대기 · `StaleElementReferenceException` · (보탬) 알림창이 뜬 채 다른 명령을 보내면 `UnexpectedAlertPresentException` | [Selenium Manager 문서](https://github.com/SeleniumHQ/seleniumhq.github.io/blob/trunk/website_and_docs/content/documentation/selenium_manager.en.md): "shipped out of the box with each Selenium release as of version 4.6" · "Selenium Manager only operates as a fallback: if no driver is provided" · selenium 4.55.0 `support/wait.py`: `POLL_FREQUENCY: float = 0.5` · `IGNORED_EXCEPTIONS … = (NoSuchElementException,)` · WebDriver 명세: "stale element reference … A command failed because the referenced element is no longer attached to the DOM." · "Defaults to "dismiss and notify"" · 실행 | 고침 |
| 2-summary 「더 들어가면」 · 「구현 세부사항」 표 | 낡음 | 「최근 Chrome 은 `--headless=new` … 다르다고 한다(확인 필요)」 → 109 부터 `--headless=new`, 132 부터 옛 모드는 `chrome-headless-shell` 로 떨어져 `--headless` 가 새 모드 | [Chrome 의 헤드리스 안내](https://developer.chrome.com/docs/chromium/headless): "Since Chrome 132.0.6793.0 the old Headless mode is only available as a standalone binary named chrome-headless-shell" · [Selenium 블로그](https://github.com/SeleniumHQ/seleniumhq.github.io/blob/trunk/website_and_docs/content/blog/2023/headless-is-going-away.md): "`--headless=chrome`, after version 109 `--headless=new`" | 고침 |
| 3-answer 정답 1 · 2 · 3 · 7 · 9 | 질문정답 | 「예상」 넷 → 「결과」 · 정답 1 에 복수형도 기다린 뒤 빈 리스트라는 것 · 정답 2 에 돌린 차례 · 정답 3 의 `(추론)` → 실행 · 정답 7 의 「찾기가 실패한다」 → `NoSuchElementException` | 실행: 길이 0(3.0초 뒤) · 두 바퀴에 8개 · `None` 과 4 · `perform()` 전에는 hover 가 일어나지 않음 | 고침 |
| 2-summary 「어디서 틀리나 6」 | 구조 | 이 절은 「틀리는 자리」가 아니게 되었다(`class` 는 빈 문자열이 온다) — 제목을 「`get_attribute` 가 `None` 을 주는 이름」 쪽으로 바꾸거나 「더 들어가면」으로 옮기는 안(제목은 고치지 않았다) | 위 실행 | 제안 |
| 여섯 주제의 머리말 · 「실행 검증」 표 | 구조 | 「실행 — 실행하지 않음」 줄과 표가 그대로다 — 이번에 여섯 주제를 모두 돌렸으니 앞선 묶음들과 함께 한 번에 고쳐 쓰는 안(앞선 묶음들의 관례대로 손대지 않았다) | 읽기 | 제안 |
| 2-summary 「어디서 틀리나 7」 | 확인하지 못함 | `--no-sandbox` 가 Docker · CI 에서 필요한지, `--disable-gpu` 가 지금도 뜻이 있는지 | Docker 를 쓰지 못해 돌리지 못함 | 확인하지 못함 |

글이 맞았던 것: 두 바퀴에 8개인 무한 스크롤 · `return` 없는 스크립트의 `None` · 숨은 버튼에 `presence` 만 참 · 새 탭을 열어도 옛 탭을 보는 드라이버 · `quit()` 과 `close()`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 9 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### python-web/10-scrapy-basics

본 것: `2-summary.md` 351줄 · `1-question.md` 214줄 · `3-answer.md` 528줄(셋 다 끝까지 읽음). 질문 1 · 3 · 7 · 8 을 `HtmlResponse` 로, 질문 2 · 6 을 로컬 서버에 원본 스파이더를 돌려 확인했다. 링크 없는 카드를 섞은 목록 · `kill -9` · SIGINT · `FEEDS` 와 겹친 저장도 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 2」 | 사실 | 「요청을 만들지 못하고 오류가 난다(추론)」 → `ValueError: url can't be None` 이고, `parse` 가 그 자리에서 멈춰 뒤의 카드와 다음 페이지 요청까지 사라진다 | 실행: 카드 넷 가운데 셋째에 링크가 없는 목록 — 앞의 두 상세만 요청되고 넷째 카드와 `?page=2` 는 요청되지 않음, 로그 `Spider error processing` | 고침 |
| 2-summary 「어디서 틀리나 8」 | 사실 | 「비정상으로 끝나 … 잃을 수 있다(추론)」 → `kill -9` 면 0바이트, SIGINT 한 번이나 콜백의 예외로는 저장된다 · `-o output.json` 과 겹치면 배열 둘이 붙은 파일 | 실행: SIGKILL 뒤 0바이트 · SIGINT 뒤 두 건 저장 · `FEEDS` 와 함께 돌린 파일이 `Extra data` 로 읽히지 않음 | 고침 |
| 2-summary 「동작 방식 (6)」 ② · 「구현 세부사항」 표 | 사실 | 「요청 사이에 1초」 · 「정확히 1초인지 확인 필요」 → 같은 도메인의 요청 사이, 기본으로 ±50% | [Scrapy 2.20 settings](https://github.com/scrapy/scrapy/blob/2.20/docs/topics/settings.rst): "Minimum seconds to wait between 2 consecutive requests to the same domain." · "This setting is also affected by the DOWNLOAD_DELAY_JITTER setting, which randomizes delays by ±50% by default." · 실행: 잰 간격 0.89 ~ 1.27초 | 고침 |
| 2-summary 「더 들어가면」 | 낡음 | 「`RANDOMIZE_DOWNLOAD_DELAY` 에 의해 … 흔들린다(확인 필요)」 → 2.19 부터 `DOWNLOAD_DELAY_JITTER`, 옛 설정은 폐기 예고 | [Scrapy news](https://github.com/scrapy/scrapy/blob/2.20/docs/news.rst) 2.19.0: "The `RANDOMIZE_DOWNLOAD_DELAY` setting is deprecated. Use the new `DOWNLOAD_DELAY_JITTER` setting instead." · settings: ".. versionadded:: 2.19.0 … Default: `0.5`" | 고침 |
| 2-summary 「더 들어가면」(새 줄) | 낡음 | (보탬) Pipeline 메서드의 `spider` 인자는 폐기 예고되었다 — 2.20 문서는 `process_item(self, item)` | [Scrapy 2.20 item-pipeline](https://github.com/scrapy/scrapy/blob/2.20/docs/topics/item-pipeline.rst): ".. method:: process_item(self, item)" · 실행: `ScrapyDeprecationWarning: JsonWriterPipeline.open_spider() requires a spider argument, this is deprecated and the argument will not be passed in future Scrapy versions.` | 고침 |
| 2-summary 「더 들어가면」 여섯 줄 + 새 한 줄 | 사실 | `(확인 필요)` 여섯 → `cb_kwargs` 가 권장 · `Identity()` · `None` 과 빈 문자열만 건너뛰는 `TakeFirst`(0 은 남고, 값이 없는 필드는 Item 에 없다) · 틀에는 `True` 이고 기본값은 `False` 인 `ROBOTSTXT_OBEY` · 다운로더 미들웨어 · `FEEDS` 와 `-o` · `-O` · (보탬) `articles_v2` 의 `url` 은 상대 주소로 남는다 | [request-response](https://github.com/scrapy/scrapy/blob/2.20/docs/topics/request-response.rst): "`Request.cb_kwargs` is the recommended way to pass your own data to a callback. Use `Request.meta` only for data aimed at components" · itemloaders 1.5.0 `processors.py`: "Returns the first non-null/non-empty value from the values received" · settings: "While the default value is `False` for historical reasons, this option is enabled by default in settings.py file generated by `scrapy startproject` command." · item-pipeline: "If you really want to store all scraped items in a JSON file, you should use the Feed exports." · [commands](https://github.com/scrapy/scrapy/blob/2.20/docs/topics/commands.rst): "`--overwrite-output FILE` or `-O FILE`: dump scraped items into FILE, overwriting any existing file." · 실행: `TakeFirst()([None, '', 0, 'x'])` → `0` · `item['author']` 가 `KeyError` · `url` 이 `/a/4` | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | (보탬) `custom_settings` 보다 명령줄 `-s` 가 위 | settings: "1. Command-line settings (highest precedence) 2. Spider settings 3. Project settings" | 고침 |
| 2-summary 「어디서 틀리나 7」 | 이해 | 「`'0'` 같은 문자열 외의 거짓 값을 「없음」과 섞어 판단한다」 — 뜻이 통하지 않던 문장 → 정수 0 · `None` · 빈 문자열은 건너뛰고 `'0'` 은 0 으로 바뀌며, `.views` 가 없으면 `None` 이 그대로 저장된다 | 실행: `'1234'` → 1234 · `'0'` → 0 · `0` → 0 · `None` → `None` · `re_first` 가 맞는 것이 없으면 `None` | 고침 |
| 3-answer 정답 1 · 2 · 3 · 8 | 질문정답 | 「예상」 셋 → 「결과」 · 정답 2 에 로그의 `Dropped:` 줄 · 정답 8 에 오류 없이 빈 본문이 저장된다는 것 | 실행: `'첫 글'` · `'/a/1'` · `''` · `None` / 딕셔너리에 300 · 100 · 200 차례로 적어도 Validation 만 불림 / `'첫 글'` · `'가\n나'` | 고침 |
| 2-summary 「어디서 틀리나 8」 | 구조 | 한 절에 다른 두 일(저장이 끝에서야 일어난다 · `-o` 와 파일 이름이 겹친다)이 들어 있다 — 뒤의 것을 따로 떼거나 「더 들어가면」의 `FEEDS` 줄 옆으로 옮기는 안 | 읽기 | 제안 |
| 2-summary 「문법」 표의 `scrapy shell` · `scrapy view` | 확인하지 못함 | 두 명령의 동작 | 대화형 셸과 브라우저가 열리는 명령이라 돌리지 않음(문서의 명령 목록에 있는 것만 봄) | 확인하지 못함 |

글이 맞았던 것: 숫자가 작은 Pipeline 이 먼저 · `DropItem` 뒤로는 가지 않는 Item · `custom_settings` 의 8 과 다른 스파이더의 16 · `allowed_domains` 밖의 링크는 요청되지 않는 것 · `//` 와 `.//` · `@class` 의 문자열 전체 일치 · robots.txt 가 막은 주소를 요청하지 않는 것.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 5 · 낡음 2 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-web/12-jinja2

본 것: `2-summary.md` 420줄 · `1-question.md` 258줄 · `3-answer.md` 571줄(셋 다 끝까지 읽음). 질문 1 · 2 · 3 과 「문법」 절의 예를 돌렸고, 원본을 그대로(첫 줄에서 `ImportError`)와 `Markup` 의 import 를 고친 판으로 한 번씩 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「더 들어가면」 · 「동작 방식 (5)」 표 · 3-answer 풀이 요점 | 사실 | 「`truncate(20)` 이 실제로 자르는지 버전에 따라 다를 수 있다(확인 필요)」 → `long_text` 는 25자이고 기본 여유 폭이 5 라 잘리지 않는다 | [Jinja 3.1.6 api](https://github.com/pallets/jinja/blob/3.1.6/docs/api.rst): "`truncate.leeway`: Configures the leeway default for the `truncate` filter. Leeway as introduced in 2.9 … The default is `5`." · `filters.py`: `if len(s) <= length + leeway: return s` · 실행: 고친 원본의 「자르기」 줄이 「…잘려야 합니다.」까지 통째로 · `truncate(19)` → `이것은 매우 긴...` | 고침 |
| 2-summary 「어디서 틀리나 9」 · 「어디서 틀리나 7」 · 3-answer 정답 7 | 사실 | (보탬) 로더 없는 `extends` 는 `render()` 에서 `TypeError: no loader for this environment specified` · 없는 필터는 템플릿을 만드는 줄에서 `TemplateAssertionError: No filter named 'currency'.` | 실행(Jinja2 3.1.6) | 고침 |
| 2-summary 「어디서 틀리나 10」 | 사실 | (보탬) 미래 시각은 `days=-1` 이 되어 「23시간 전」, 1분 안은 「0분 전」 | 실행: `datetime.now() - (지금 + 60초)` → `-1 day, 23:59:00` → `23시간 전` | 고침 |
| 2-summary 「동작 방식 (8)」 · 「구현 세부사항」 표 둘 · 3-answer 정답 3 | 사실 | 따옴표 엔티티의 `확인 필요` 둘 → `"` 는 `&#34;`, `'` 는 `&#39;` · `Template` 의 자동 이스케이프 기본값 「버전마다 확인 필요」 → 3.1.6 에서도 꺼짐, 문서는 기본값에 기대지 말라고 적는다 | [MarkupSafe `_native.py`](https://github.com/pallets/markupsafe/blob/3.0.3/src/markupsafe/_native.py): `.replace("'", "&#39;").replace('"', "&#34;")` · api: "In future versions of Jinja we might enable autoescaping by default for security reasons. As such you are encouraged to explicitly configure autoescaping now instead of relying on the default." · 실행 | 고침 |
| 2-summary 「더 들어가면」 넷 + 새 한 줄 | 사실 | `(확인 필요)` 넷 → `StrictUndefined` 의 `UndefinedError` · `from_string` 에도 켜지는 `select_autoescape` · Flask 가 켜는 확장자 다섯과 `render_template_string` · `{% import %}` 와 보이지 않는 컨텍스트 · (보탬) `:,.0f` 의 반올림과 문자열의 `ValueError` | [Flask 3.1.3 templating](https://github.com/pallets/flask/blob/3.1.3/docs/templating.rst): "autoescaping is enabled for all templates ending in `.html`, `.htm`, `.xml`, `.xhtml`, as well as `.svg` when using `render_template()`" · [Jinja templates](https://github.com/pallets/jinja/blob/3.1.6/docs/templates.rst): "imported templates don't have access to the current template variables, just the globals by default" · 실행: `select_autoescape` 의 `default_for_string=True` · `1.5` 와 `2.5` 가 둘 다 `₩2` | 고침 |
| 1-question 질문 2 의 첫 줄 | 질문정답 | 「변수 표현식 다섯 줄을 렌더하면」 → 「네 줄」 — 발췌와 그 아래 물음(「네 줄의 콜론 뒤에는」) · 정답이 모두 넷이다 | 읽기 · 실행(네 줄이 찍힘) | 고침 |
| 3-answer 정답 1 · 2 · 3 · 풀이 요점 | 질문정답 | 「예상」 셋 → 「결과」 · 정답 1 의 「꼴은 … 다를 수 있다」 → 맨 앞에 빈 줄 하나, 나머지는 같다 · 풀이 요점에 한 줄만 고치면 3.1.6 에서 끝까지 돈다는 것 | 실행: `'\n  1. 노트북 - 1200000원 (첫 번째!)\n  2. 마우스 - 35000원\n  3. 키보드 - 89000원 (마지막!)\n총 3개 상품'` | 고침 |
| 2-summary 「어디서 틀리나 6」 | 구조 | 제목 「… 원본의 주장 → 왜 의심스러운가」는 3.1.2 · 3.1.6 에서 확정된 사실에 맞지 않는다 — 「Jinja2 3.1 부터 `jinja2.Markup` 은 없다」 쪽으로 바꾸는 안(제목은 고치지 않았다) | 실행: `ImportError: cannot import name 'Markup' from 'jinja2'` | 제안 |

글이 맞았던 것: 3.1.0 에서 빠진 `jinja2.Markup` · 번호와 첫 · 마지막 표시 · `reverse` · `unique` 가 목록이 아닌 것 · 비어 있는 부모 블록의 `super()` · `trim_blocks` 와 `lstrip_blocks` · 소문자 `true` · `false`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 12 · 질문정답 9 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### python-web/13-cors-csrf

본 것: `2-summary.md` 374줄 · `1-question.md` 196줄 · `3-answer.md` 525줄(셋 다 끝까지 읽음). 원본 파일을 그대로 불러와 Flask 의 테스트 클라이언트로 질문 1 · 2 와 preflight · CSRF 를 보냈고, Django 쪽 설정은 같은 값으로 작은 프로젝트를 꾸려 미들웨어의 차례를 바꿔 가며 돌렸다. 질문 7 의 CSP 는 같은 꼴의 정책을 로컬 서버에 걸고 헤드리스 Chrome 으로 열었다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 3」 | 사실 | (보탬) 두 방식이 겹치는 `frontend.example.com` 에서는 수동 훅이 이겨 `Access-Control-Expose-Headers` 와 `Vary: Origin` 이 빠진다 | Flask 3.1.3 `app.py`: "the functions registered for after request execution are called in reverse order of registration" · flask-cors 6.1.0 `extension.py`: `if resp.headers is not None and resp.headers.get(ACL_ORIGIN): LOG.debug("CORS have been already evaluated, skipping")` · 실행: `localhost:3000` 의 응답에는 둘 다 있고 `frontend.example.com` 의 응답에는 없음 | 고침 |
| 2-summary 「동작 방식 (3)」 Flask 쪽 · 3-answer 풀이 요점 | 사실 | 「모든 POST/PUT/DELETE」 → PATCH 도 · 유효 시간의 기본값도 3600 · (보탬) `SECRET_KEY` 가 없는 원본은 면제된 `/webhook` 만 200 이고 나머지 POST 와 `/api/csrf-token` 이 500 | [Flask-WTF config](https://github.com/pallets-eco/flask-wtf/blob/main/docs/config.rst): "`WTF_CSRF_METHODS` … Default is `{'POST', 'PUT', 'PATCH', 'DELETE'}`" · "`WTF_CSRF_TIME_LIMIT` … Default is `3600`" · 실행: `RuntimeError: A secret key is required to use CSRF.` · 키를 넣으면 400 `The CSRF token is missing.` · `The CSRF token is invalid.` | 고침 |
| 2-summary 「동작 방식 (2)」 · 3-answer 정답 9 | 사실 | 미들웨어 차례의 `(확인 필요)` 둘 → 안내문의 문장과 잰 결과 | [django-cors-headers README](https://github.com/adamchainz/django-cors-headers/blob/main/README.rst): "`CorsMiddleware` should be placed as high as possible, especially before any middleware that can generate responses such as Django's `CommonMiddleware` … If it is not before, it will not be able to add the CORS headers to these responses." · 실행: 맨 아래에 두면 `CommonMiddleware` 의 301 에 CORS 헤더가 없고 맨 위에 두면 있음 | 고침 |
| 2-summary 「동작 방식 (3)」 `CSRF_TRUSTED_ORIGINS` | 사실 | (보탬) `Origin` 헤더가 호스트와 다르면 토큰이 맞아도 403, 목록에 넣으면 통과 | [Django settings](https://github.com/django/django/blob/stable/6.1.x/docs/ref/settings.txt): "For requests that include the `Origin` header, Django's CSRF protection requires that header match the origin present in the `Host` header." · 실행: 목록 없이 403, 있으면 200 | 고침 |
| 2-summary 「동작 방식 (4)」 표 · 「어디서 틀리나 7」 · 「구현 세부사항」 표 | 낡음 | `SECURE_BROWSER_XSS_FILTER` 가 「`X-XSS-Protection` 헤더」 · 「빠졌다는 말이 있다(확인 필요)」 → 4.0 에서 없어졌고 6.1 에서 켜도 헤더가 붙지 않는다 | [Django 4.0 릴리스 노트](https://github.com/django/django/blob/stable/6.1.x/docs/releases/4.0.txt): "The `SecurityMiddleware` no longer sets the `X-XSS-Protection` header if the `SECURE_BROWSER_XSS_FILTER` setting is `True`. The setting is removed. Most modern browsers don't honor the `X-XSS-Protection` HTTP header." · 실행: Django 6.1.4 의 응답에 그 헤더가 없음 | 고침 |
| 2-summary 「어디서 틀리나 6」 | 사실 | SameSite 풀이의 `(확인 필요)` → Django 문서의 풀이 | settings `SESSION_COOKIE_SAMESITE`: "the session cookie would be allowed when following a regular link from an external website and be blocked in CSRF-prone request methods (e.g. `POST`)" | 고침 |
| 2-summary 「어디서 틀리나 4」 | 사실 | (보탬) `api_endpoint` 도 불리면 `ValueError`(응답을 돌려주지 않는다) · 파일 자체는 끝까지 돈다 | 실행: `The view … didn't return an HttpResponse object. It returned None instead.` · `NameError: name 'JsonResponse' is not defined` · 정리 문장 여덟 줄이 찍힘 | 고침 |
| 2-summary 「더 들어가면」 일곱 줄 + 새 두 줄 | 사실 | `(확인 필요)` 일곱 → `*` 과 자격 증명 · preflight 없는 요청 · `after_request` 의 역순 · 브라우저마다 다른 Max-Age 상한 · 문서와 거꾸로인 `@csrf.exempt` 의 자리(글은 「문서가 위에 둔 꼴을 보인다」고 적었으나 문서는 아래에 둔다) · Report-Only · `includeSubDomains` · (보탬) 글꼴 파일은 `fonts.gstatic.com` · 인라인 이벤트 핸들러도 막힌다 | [Fetch 표준](https://fetch.spec.whatwg.org/)의 CORS check: "If request's credentials mode is not "include" and origin is `*`, then return success." · "A CORS-safelisted method is a method that is `GET`, `HEAD`, or `POST`." · Chromium `preflight_result.cc`: `kMaxTimeout = base::Hours(2)` · Firefox `nsCORSListenerProxy.cpp`: `age = std::min(age, 86400U)` · WebKit `CrossOriginPreflightResultCache.cpp`: `maxPreflightCacheTimeout = 600_s` · [Flask-WTF csrf](https://github.com/pallets-eco/flask-wtf/blob/main/docs/csrf.rst): `@app.route('/foo', methods=('GET', 'POST'))` 아래 `@csrf.exempt` · [CSP 3](https://www.w3.org/TR/CSP3/): "allows web developers to experiment with policies by monitoring (but not enforcing) their effects" · [RFC 6797](https://www.rfc-editor.org/rfc/rfc6797) 6.1.2 · 11.4 · 실행: 구글 폰트의 스타일시트가 가리키는 주소가 `fonts.gstatic.com` · `CORS_ALLOW_ALL_ORIGINS` 와 자격 증명을 함께 켠 응답이 요청의 오리진을 되돌려 줌 | 고침 |
| 3-answer 정답 1 · 2 · 5 · 7 | 질문정답 | 「예상」 셋 → 「결과」 · 정답 1 의 「따로 허용할 수 있다」 → `/api/*` 에는 flask-cors 가 붙이고 그 밖에는 없다 · 정답 5 의 `(추론)` → Flask-JWT-Extended 문서 · 정답 7 에 콘솔 문구와 실행되는 쪽 | 실행(Chrome 159): 인라인 스크립트와 목록 밖 스크립트는 실행되지 않고, 자기 오리진 · 목록의 출처 · 인라인 `style` 은 됨 · [Flask-JWT-Extended token_locations](https://github.com/vimalloc/flask-jwt-extended/blob/main/docs/token_locations.rst): "when using cookies you also need to do some additional work to prevent Cross Site Request Forgery (CSRF) attacks" | 고침 |
| 2-summary 「어디서 틀리나 9」 | 구조 | 두 줄뿐이고 「동작 방식 (2)」의 설명과 겹친다 — (2) 로 합치거나, 잰 결과(301 에 헤더가 붙지 않음)를 이 절로 옮겨 채우는 안 | 읽기 | 제안 |
| 2-summary 「더 들어가면」 Max-Age · 「어디서 틀리나 6」 | 확인하지 못함 | Safari 가 실제로 10분에서 끊는지 · 브라우저가 Lax 쿠키를 실제로 어떻게 싣는지 | 소스의 상수와 Django 문서로만 봄 — Safari 가 없고, 사이트를 가르는 실험은 로컬 주소로 꾸리지 못함 | 확인하지 못함 |

글이 맞았던 것: 목록에 없는 오리진과 `Origin` 이 없는 요청에 헤더를 붙이지 않는 훅 · preflight 의 `Access-Control-Max-Age: 3600` · 면제된 `/webhook` · `JsonResponse` 가 빠진 `get_csrf` 의 `NameError` · 일곱 보안 헤더의 값 · HttpOnly 가 꺼진 CSRF 쿠키와 `Lax`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 14 · 질문정답 8 · 낡음 3 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-web/14-oauth-jwt

본 것: `2-summary.md` 311줄 · `1-question.md` 208줄 · `3-answer.md` 631줄(셋 다 끝까지 읽음). 원본을 그대로 돌렸고(끝까지 돈다), 질문 1 · 2 · 3 과 고친 리프레시 토큰 · 바꿔치기한 payload · `exp` 없는 토큰 · 여유 시간을 돌렸다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「동작 방식 (3)」 · 「어디서 틀리나 6」 · 「구현 세부사항」 표 · 3-answer 정답 2 | 사실 | `iss` 가 없을 때의 `(확인 필요)` 셋과 `(추론)` → `Invalid issuer` 로 실패하고, 예제의 리프레시 토큰은 `verify_token` 을 한 번도 통과하지 못한다 | python-jose 3.5.0 `jwt.py` 의 `_validate_iss`: `if claims.get("iss") not in issuer: raise JWTClaimsError("Invalid issuer")` · 실행: (가) · (나) 모두 `ValueError: 유효하지 않은 토큰: Invalid issuer` · `iss` 를 넣으면 (가) 는 `잘못된 토큰 타입: refresh`, (나) 는 통과 | 고침 |
| 2-summary 「동작 방식 (3)」 options | 사실 | (보탬) `verify_exp` · `verify_iss` 는 기본이 켜짐, `require_exp` 는 꺼짐 — 켜지 않으면 `exp` 없는 토큰이 통과한다 | 같은 `jwt.py` 의 기본 옵션(`'require_exp': False`) · 실행: `exp` 없는 토큰이 기본 옵션으로는 디코딩되고 `verify_token` 에서는 `missing required key "exp" among claims` | 고침 |
| 2-summary 「구현 세부사항」 표 · 「더 들어가면」(새 두 줄) | 사실 | `datetime` 을 숫자로 바꾸는 것의 `(확인 필요)` → 소스 · (보탬) 시간대 없는 지역 시각은 UTC 로 읽혀 UTC+9 에서 9시간 어긋난다 · `timedelta(0)` 은 거짓이라 1시간이 된다 | `jwt.py`: `claims[time_claim] = timegm(claims[time_claim].utctimetuple())` · 실행(KST): `datetime.now() + 5분` 의 `exp` 가 지금보다 32,700초 뒤, `datetime.now(timezone.utc)` 면 300초 뒤 · `timedelta(0) or timedelta(hours=1)` → `1:00:00` | 고침 |
| 2-summary 「동작 방식 (5)」 · 「구현 세부사항」 표 | 사실 | `access_type='offline'` 의 「(코드 주석 기준)」 → 구글 문서 · `state` 줄에 RFC 6749 의 문장 | [구글 OAuth 문서](https://developers.google.com/identity/protocols/oauth2/web-server): "Valid parameter values are `online`, which is the default value, and `offline`. … This value instructs the Google authorization server to return a refresh token and an access token the first time that your application exchanges an authorization code for tokens." · [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749) 4.1.1: "state RECOMMENDED. … The parameter SHOULD be used for preventing cross-site request forgery" | 고침 |
| 2-summary 「더 들어가면」 PKCE · 회전 · `id_token` · leeway | 사실 | `(확인 필요)` 넷 → RFC 9700 의 요구 · 회전이 유출을 드러내는 까닭 · 구글이 서명한 JWT · RFC 7519 의 여유 시간과 `options={'leeway': 10}` | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700) 2.1.1: "Public clients MUST use PKCE … For confidential clients, the use of PKCE is RECOMMENDED" · 4.14: "one of them will present an invalidated refresh token, which will inform the authorization server of the breach" · [구글 OpenID Connect 문서](https://developers.google.com/identity/openid-connect/openid-connect): "A JWT that contains identity information about the user that is digitally signed by Google." · [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519) 4.1.4: "Implementers MAY provide for some small leeway, usually no more than a few minutes, to account for clock skew." · 실행: 5초 전에 만료된 토큰이 `leeway` 10 으로 통과 | 고침 |
| 2-summary 「더 들어가면」 `utcnow` · python-jose | 낡음 | 「폐기 예정 경고가 붙었다고 알려져 있다」 → 3.12 부터 폐기 예고, 원본에서 다섯 번 뜬다 · 「유지보수가 뜸하다는 평」 → 판의 날짜(3.3.0 2021-06 · 3.4.0 2025-02 · 3.5.0 2025-05, 그 뒤 없음) | 실행(Python 3.12.3): `DeprecationWarning: datetime.datetime.utcnow() is deprecated` 다섯 건 · [PyPI 의 python-jose 판 기록](https://pypi.org/project/python-jose/#history) | 고침 |
| 3-answer 정답 1 · 3 | 질문정답 | 「예상」 둘 → 「결과」 · 정답 3 의 「문구는 확인 필요」 → `Signature has expired.` | 실행: `ValueError: 유효하지 않은 토큰: Signature has expired.` · 원본의 차례로는 `토큰이 만료되었습니다.` | 고침 |
| 3-answer 정답 2 의 제목 | 구조 | 「… 발급자 검사에서 걸릴 것으로 읽힌다」 — 돌려서 확정되었으니 「걸린다」로 바꾸는 안(제목 줄이라 고치지 않았다). 2-summary 「어디서 틀리나 6」의 제목 「통과하기 어렵다」도 같다 | 위 실행 | 제안 |
| 2-summary 「동작 방식 (5)」 | 확인하지 못함 | 구글의 인가 · 토큰 · 사용자 정보 엔드포인트의 실제 응답(`id_token` 이 오는지 · `prompt=consent` 의 화면) | 자격 증명이 없어 돌리지 못함 — 인가 URL 을 만드는 데까지만 돌리고 구글 문서로 읽음 | 확인하지 못함 |

글이 맞았던 것: 바뀌지 않는 `user_data` · `JWTError` 의 하위 클래스인 `ExpiredSignatureError` · payload 를 바꾸면 `Signature verification failed.` · `HS256` 만 허용하면 RS256 토큰이 `The specified alg value is not allowed` 로 막히는 것 · 32글자인 `token_hex(16)` · 액세스 토큰에 없는 `jti`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 11 · 질문정답 4 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### python-web/15-graphql-python

본 것: `2-summary.md` 358줄 · `1-question.md` 253줄 · `3-answer.md` 735줄(셋 다 끝까지 읽음). 원본을 그대로 돌렸고, 질문 1 · 2 · 3 · 7 · 8 · 9 의 쿼리와 세 mutation 을 `execute_sync` 로, HTTP 쪽은 FastAPI 의 테스트 클라이언트와 잠깐 띄운 uvicorn 으로 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary 「어디서 틀리나 1」 · 「구현 세부사항」 표 · 3-answer 정답 7 | 사실 | null 이 「번질 수 있다(전파 세부는 확인 필요)」 셋 → null 이 될 수 있는 가장 가까운 부모에서 멈춘다 — 글 하나면 `post` 가 통째로 null, 목록이면 멈출 자리가 없어 `data` 전체가 null | [GraphQL 명세](https://spec.graphql.org/September2025/): "If the parent field may be null then it resolves to null, otherwise if it is a Non-Null type, the field error is further propagated to its parent field." · "If every response position from the root of the request to the source of the execution error has a Non-Null type, then the "data" entry in the execution result should be null." · 실행: `{'post': None}` + `Cannot return null for non-nullable field Post.author.` · 목록은 `data` 가 `None` | 고침 |
| 2-summary 「어디서 틀리나 9」 uvicorn | 사실 | 「`-` 가 든 이름은 모듈로 불러올 수 없다」 → `import` 문으로는 못 불러오지만 `uvicorn graphql-python:fastapi_app` 은 그대로 뜬다 | 실행: 파일을 `graphql-python.py` 로 두고 띄워 `/graphql` 에 POST → 200 | 고침 |
| 2-summary 「어디서 틀리나 9」 · 「동작 방식 (6)」 · 「구현 세부사항」 표 | 낡음 | 「Playground … 판에 따라 다를 수 있다(확인 필요)」 둘 → 0.350 의 기본은 GraphiQL, `graphql_ide` 로 고른다 | [Strawberry 문서 fastapi](https://github.com/strawberry-graphql/strawberry/blob/main/docs/integrations/fastapi.md): "`graphql_ide`: optional, defaults to `"graphiql"`, allows to choose the GraphQL IDE interface (one of `graphiql`, `apollo-sandbox` or `pathfinder`) or to disable it by passing `None`." · 실행: 브라우저 요청에 `<title>Strawberry GraphiQL</title>` | 고침 |
| 2-summary 「구현 세부사항」 표 | 사실 | 「바꿀 설정이 있는지 확인 필요」 → `StrawberryConfig(auto_camel_case=False)` | [Strawberry 문서 schema-configurations](https://github.com/strawberry-graphql/strawberry/blob/main/docs/types/schema-configurations.md): "By default Strawberry will convert the field names to camel case" · 실행: 끄면 `posts(author_id: 2) { total_count }` 가 됨 | 고침 |
| 2-summary 「더 들어가면」 다섯 줄 + 새 한 줄 | 사실 | `(확인 필요)` 다섯 → 차례로 도는 Mutation 의 맨 위 필드 · 통째로는 실행되지 않는 `queries` · 비동기로만 쓰는 DataLoader 와 키 `[1, 2]` 로 한 번인 조회 · `edges` 와 `pageInfo` · Graphene 의 선언과 `resolve_` · (보탬) HTTP 는 오류에도 200 이고 GET 의 mutation 은 400 | 명세 6.2.2: "This selection set should be executed serially." · 6.3.4: "Normally the executor can execute the entries in a collected fields map in whatever order it chooses (normally in parallel)." · [Strawberry 문서 dataloaders](https://github.com/strawberry-graphql/strawberry/blob/main/docs/guides/dataloaders.md): "DataLoaders provide an async API, so they only work in async context" · [Relay Connection 규약](https://github.com/facebook/relay/blob/main/website/spec/Connections.md): "Connection types must have fields named `edges` and `pageInfo`." · 실행: `This anonymous operation must be the only defined operation.` 세 건 · 같은 글을 두 번 지우는 mutation 의 `삭제 완료` 와 `게시글을 찾을 수 없습니다.` · graphene 3.4.3 의 `{'hello': 'Hello a', 'postCount': 3}` | 고침 |
| 3-answer 정답 1 · 2 · 3 · 풀이 요점 | 질문정답 | 「예상」 셋 → 「결과」 · 정답 2 의 키 차례 `(추론)` → 명세 · 풀이 요점의 파일 이름 | 명세 7.2.2: "the serialized Map of results should preserve this order by writing the map entries in the same order as those fields were requested" · 실행: `{'post': {'title': 'GraphQL 입문', 'status': 'PUBLISHED'}}` · `{'posts': {'totalCount': 2, 'hasNextPage': True, 'items': [{'id': 1}]}}` · `{'post': {'summary': '작성 중....'}}` | 고침 |
| 2-summary 「동작 방식 (5)」 | 구조 | N+1 을 푸는 DataLoader 가 말로만 나온다 — 「더 들어가면」에 적은 돌린 결과(키 `[1, 2]` 로 한 번)와 짧은 코드를 이 절로 옮기는 안 | 읽기 | 제안 |
| (글에 넣지 않음) | 확인하지 못함 | 이름 붙은 operation 둘을 담고 이름을 주지 않은 문서에 `execute_sync` 가 첫 operation 의 결과를 돌려주었다 — 명세가 이때 오류를 요구하는지와 Strawberry 의 뜻한 동작인지 | 한 번 돌려 본 것뿐이라 글에는 적지 않음 | 확인하지 못함 |

글이 맞았던 것: 세 질문의 출력 · `authorId: 0` 이 필터 없음과 같은 것(3건) · 빈 문자열로 바뀌는 제목 · `global` 이 필요한 자리 · 값이 아니라 이름으로 쓰는 enum(`Value 'published' does not exist in 'PostStatus' enum.`) · 글 셋에 세 번 도는 `author` 리졸버 · Query 에서는 못 부르는 `createPost`.\
문장 다듬기: 없음.\
갈래별 수 — 사실 10 · 질문정답 6 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 15 의 출처 대조

- 여섯 주제의 고친 자리를 출처(위에 적은 문서 · 소스 · 표준 · RFC · 명세)를 새로 받아 견주고, 여섯 정답 코드와 질문을 같은 판의 라이브러리와 Chrome 159 로 처음부터 다시 돌렸다. 받아 둔 원문은 저장소에 싣지 않았다. 기록에 옮긴 인용문은 핵심 대목을 원문에서 찾아 확인했다.
- 바로잡은 것 넷(사실):
  - `10-scrapy-basics` 의 「`-o output.json` 과 겹치면 배열 둘이 이어 붙는다」 → `FEED_MODE` 가 없을 때의 이야기다. 2.20 의 `startproject` 는 `FEED_MODE = "create"` 를 넣으므로 그 프로젝트에서는 Pipeline 의 것만 남고 `-o` 쪽은 버려진다(실행: `Not writing output.json because it already exists and the feed mode is 'create'; its items are lost.` · [feed-exports](https://github.com/scrapy/scrapy/blob/2.20/docs/topics/feed-exports.rst): "Default: `"create"` (fallback: `None`)"). 「더 들어가면」의 두 줄에도 더했다.
  - `13-cors-csrf` 의 「원본의 `/api/*` 에 `https://evil.example` 로 보내면 CORS 헤더만 없는 200」 → 원본에서 200 인 `/api/public` 은 `@cross_origin(origins='*')` 이라 헤더가 붙는다. `SECRET_KEY` 를 넣은 `/api/csrf-token` 의 결과로 고쳤다(실행).
  - 같은 글의 「다른 POST · PUT 은 500」 → 원본에 있는 POST 라우트는 면제된 `/webhook` 하나뿐이다. 라우트를 더했을 때의 이야기로 고쳤다(3-answer 풀이 요점도 — 실행: 더한 라우트는 500, `/api/public` 에 POST 하면 405).
  - `15-graphql-python` 의 `deletePost(id: 4)` 두 번 → `id: 3`. 원본 자료의 id 는 1 ~ 3 이라 4 는 둘 다 `게시글을 찾을 수 없습니다.` 다(실행).
- 말을 좁히거나 보탠 것 둘(`13-cors-csrf`): `Expose-Headers` 와 `Vary` 가 빠지는 것은 보통의 `/api/*` 응답이고 `/api/public` 은 예외이며, preflight 의 `Access-Control-Max-Age` 도 빠진다(실행) · 「아무 사이트나 쿠키를 실어」 → 쿠키가 `SameSite` 에 걸리지 않고 실릴 때.
- 질문의 글을 고친 한 곳(`12-jinja2` 질문 2 의 「다섯 줄」 → 「네 줄」)은 발췌가 네 줄이라 틀린 것을 고친 것이 맞다.
- 돌리지 못한 것: 구글의 OAuth 응답 · Firefox 와 Safari 의 preflight 캐시 · 브라우저의 SameSite 동작 — 문서와 소스의 글자로만 대조했다.

### 묶음 15 의 불변식 1 확인과 검사

- 여섯 주제 모두 `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 가 비었다(제목 줄이 바뀌지 않음).
- 질문의 수: 10 · 10 · 9 · 9 · 9 · 10 — 고치기 전과 같다. 정답의 `### 번호.` 줄도 같은 수다. 파일은 더해지거나 빠지지 않았고 `metadata.md` 는 건드리지 않았다.
- 질문의 글을 고친 곳은 하나다 — Jinja2 질문 2 의 첫 줄 「다섯 줄」 → 「네 줄」.
- 정리 글에서 바뀐 줄: 18 · 20 · 13 · 25 · 15 · 15(주제마다 350 ~ 420줄 가운데 — 문장 다듬기는 없고 모두 사실 · 낡음 · 이해의 고침이다).
- 검사: 검사기 테스트 450개 OK · 동기화 스크립트 테스트 35개 OK · `check_notes.py --all` 901 PASS / 0 FAIL(고치기 전과 같음) · `check_question_form.py --all` 은 네 갈래 모두 0 FAIL · `gen_area_readme.py --check` 통과.
- 커밋: 주제마다 하나씩.

### 다음 묶음이 알아야 할 것

- 「~ 할 수 있다 (확인 필요)」 가운데 틀린 것이 넷 나왔다 — `class` 속성이 없을 때의 `None`(빈 문자열이 온다) · 하이픈이 든 파일 이름과 uvicorn(뜬다) · Flask-WTF 문서의 `@csrf.exempt` 자리(문서는 아래에 둔다) · `truncate(20)`(25자는 잘리지 않는다). 표시를 떼기 전에 반드시 돌려 본다.
- 원본 예제에 빠진 설정이 실행에서야 드러난다 — `SECRET_KEY` 없는 Flask CSRF 는 전부 500 · `iss` 없는 리프레시 토큰은 검증 함수를 통과하지 못함 · `JsonResponse` 와 응답이 빠진 Django 뷰. 「정의만 하고 부르지 않는」 함수는 한 번씩 불러 본다.
- 한 앱에 같은 일을 하는 장치가 둘이면 어느 쪽이 이기는지 잰다 — Flask 의 `after_request` 는 등록의 역순이라 나중에 등록한 수동 CORS 훅이 flask-cors 를 이겼다.
- 브라우저의 동작을 적은 문장은 헤드리스 Chrome 으로 볼 수 있다(이 기계에 Chrome 과 드라이버가 있다) — 로컬 서버에 헤더를 걸고 `goog:loggingPrefs` 로 콘솔 문구까지 받는다.
- 시각을 다루는 예는 이 기계의 시간대(UTC+9)에서 돌리면 UTC 를 가정한 코드의 어긋남이 그대로 보인다(`datetime.now()` 로 만든 `exp` 가 9시간 뒤).
- 다른 영역에 알릴 것: Chrome 132 부터 `--headless` 가 새 모드라는 것 · Selenium 4.6 의 Selenium Manager · Scrapy 2.19 의 `DOWNLOAD_DELAY_JITTER` 와 Pipeline 의 `spider` 인자 폐기 예고 · Jinja 의 `truncate` 여유 폭 5 · Django 4.0 에서 없어진 `SECURE_BROWSER_XSS_FILTER` · preflight 캐시의 브라우저별 상한(Chromium 2시간 · Firefox 24시간 · WebKit 600초) · python-jose 의 `iss` 누락 처리와 판 기록 · RFC 9700 의 PKCE 요구 · non-null 필드의 null 이 `data` 전체로 번지는 것은 `cs/` 의 네트워크 · 보안 글, `languages/python`, 이 폴더의 `python-web-deep` 에 같은 사실이 있을 수 있다.
