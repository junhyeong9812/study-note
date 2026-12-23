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
