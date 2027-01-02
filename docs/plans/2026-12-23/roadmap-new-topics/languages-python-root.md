# 로드맵의 새 주제 — languages/python (언어 특성) 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 언어-특성 — Python 의 언어 특성 (2026-12-31)

### 범위

- `languages/python/언어-특성/README.md` 한 파일(324줄). Python 이 무엇을 사고 무엇을 내는가를 아홉 절로 적었다: 출발점 · 동적 타입 · 실행 모형 · 객체 모형 · 참조 카운트와 GIL · C 확장(접착) · 기동과 배포 · 호환성과 판 · 어디에 서나.
- `languages/README.md` 의 「노트 목록」 표에 Python 줄 하나를 더했다(Kotlin 과 Rust 사이). 그 밖의 줄과 문단은 그대로다 — "다섯 노트" 같은 기존 문장과 비교 표 ① ~ ③ 에는 Python 칸을 더하지 않았다.

### 꼴에서 정한 것

- **질문 글 · 정답 글 · 단계 학습 · `metadata.md` 를 쓰지 않았다.** 기존 언어 특성 글 넷(Go · Java · Kotlin · Rust)이 모두 `README.md` 한 파일이고, 사이트는 이 폴더를 질문 글이 없는 읽기 글("다 읽음"으로 끝내는 글)로 다룬다. 폴더 이름이 한글이라 퀴즈의 경로 규칙에도 들지 않는다. 영역의 꼴을 따르는 쪽을 골랐다.
- 절 골격은 Go 편을 따랐다(한눈에 · 이 문서가 답하려는 질문 · 전체 흐름 · 번호 절 · 핵심 문장 · 관련 자료 · 용어 풀이 · 실행 환경 · 출처). 기존 넷은 옮겨 온 원고가 있는 글이라 절마다 `> 출처: 원고 §N` 줄과 `[Claude 추가]` 절이 있다. 이 글은 원고가 없어 그 둘을 두지 않았고, 「출처」 절에 새로 쓴 글임과 초안 날짜 · 모델을 적었다(`metadata.md` 가 없는 꼴이라 초안 표시를 거기에 두었다).
- 직접 잰 수치는 기존 글의 `[측정]` 표시를 따랐다.

### 이미 있어 뺀 것과 가리킨 글

쓰기 전에 `languages/python` · `cs/language` · `history/python` · `playground/python` 에서 GIL · free-threading · 타입 힌트 · 기동 시간 · 덕 타이핑을 찾았다. Python 을 "고를 때의 손익"으로 묶은 글은 없었다.

- GIL 이 무엇을 막고 무엇을 막지 않는지 · 스레드 · 프로세스 · `asyncio` 고르기: `languages/python/syntax/53-gil-and-choosing-concurrency` 와 `cs/language/15-gil-and-runtime-constraints` 가 실험과 함께 깊게 다룬다. 이 글은 GIL 이 무엇을 사고 무엇을 내는가만 두 문단으로 적고 가리켰다.
- 이름과 객체 · 타입 힌트의 실행 중 모습 · ABC 와 Protocol: `syntax/01` · `40` · `35` 를 가리켰다.
- 탄생 · 2 → 3 전환 · 패키징의 경위: `history/python/01` · `02` · `04` 를 가리키고 날짜 몇 개만 적었다.
- 언어 사이의 기동 시간 비교 · 정수가 감기는 사고: `cs/language/21-language-choice-tradeoffs` 를 가리켰다(이 글의 기동 측정은 컨테이너 없이 이 PC 에서 따로 잰 것이라 수치가 다르다).
- 가상 환경 · `pyproject.toml` · 잠금 파일을 쓰는 법은 같은 작업의 다른 새 주제(`syntax/54`)의 몫이라 쓰지 않았다. 이 작업 트리에는 그 글이 없어 링크하지 않았다.

### 연 출처

모두 2026-12-31 에 원문을 받아 읽었다(docs.python.org 는 3.15.3 판).

- [General Python FAQ](https://docs.python.org/3/faq/general.html) — 왜 만들었나(Amoeba · ABC · 1989 · 1991-02) · 얼마나 안정적인가.
- [Design and History FAQ](https://docs.python.org/3/faq/design.html) — 들여쓰기 · 메모리 관리(참조 카운트와 순환 검출 · 파일 닫기 예) · 추적 GC 를 쓰지 않는 까닭 · 인터페이스 명세와 테스트.
- [Foreword for "Programming Python" (1st ed.)](https://www.python.org/doc/essays/foreword/) — 속도와 프로그래머 시간에 대한 1996년의 서술.
- [PEP 20](https://peps.python.org/pep-0020/) — 표어 두 줄.
- [Glossary](https://docs.python.org/3/glossary.html) — duck-typing · type hint · interpreted · bytecode · global interpreter lock · free threading.
- [PEP 484](https://peps.python.org/pep-0484/) — Non-goals 의 "동적 타입 언어로 남는다".
- [PEP 659](https://peps.python.org/pep-0659/) · [What's New 3.11](https://docs.python.org/3/whatsnew/3.11.html) — 특화 적응 인터프리터 · 10 ~ 60% · 1.25배.
- [PEP 744](https://peps.python.org/pep-0744/)(상태 Draft) · [What's New 3.13](https://docs.python.org/3/whatsnew/3.13.html) · [3.14](https://docs.python.org/3/whatsnew/3.14.html) · [3.15](https://docs.python.org/3/whatsnew/3.15.html) — JIT 의 상태와 3.15 의 수치(7 ~ 8% · 15% 느림 ~ 100% 넘게 빠름).
- [PEP 703](https://peps.python.org/pep-0703/) — Motivation 의 증언 · 참조 카운트를 스레드에 안전하게 바꿔야 한다는 대목.
- [PEP 779](https://peps.python.org/pep-0779/) · [Python support for free threading](https://docs.python.org/3/howto/free-threading-python.html) — 세 단계 · 3.14 의 공식 지원 · 단일 스레드 손해 1% ~ 8%.
- [Data model](https://docs.python.org/3/reference/datamodel.html) — 객체의 정의.
- [Extending and Embedding](https://docs.python.org/3/extending/index.html) · [Python/C API Introduction](https://docs.python.org/3/c-api/intro.html) — 확장 모듈의 목적.
- [What is NumPy?](https://numpy.org/doc/stable/user/whatisnumpy.html) — Python 반복문의 값 · 미리 컴파일된 C 코드 · 벡터화.
- [Command line and environment](https://docs.python.org/3/using/cmdline.html) — `-S` · `-X importtime`.
- [PEP 602](https://peps.python.org/pep-0602/) · [PEP 387](https://peps.python.org/pep-0387/) · [Status of Python versions](https://devguide.python.org/versions/) · [PEP 790](https://peps.python.org/pep-0790/) — 해마다 한 판 · 다섯 해 지원 · 폐기 예고 두 해 · 판마다의 지금 상태 · 3.15.0 공개일.
- [Sunsetting Python 2](https://www.python.org/doc/sunset-python-2/) — 2008 · 2014 · 2020-01-01.
- 출처 대조 때 더한 것: [Using Python as glue](https://numpy.org/doc/stable/user/c-info.python-as-glue.html)(Fortran · C 루틴을 부르기) · [Platform compatibility tags](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/)(wheel 의 플랫폼 꼬리표) · What's New 3.14 의 여러 인터프리터 절.
- 받았으나 본문에 쓰지 않은 것: "Computer Programming for Everybody" 글 · `typing` 문서.

### 돌린 실험과 돌리지 못한 것

이 PC(CPython 3.12.3 · gcc 13.3.0 · Go 1.27.1 · Linux x86-64)에서 돌렸다.

- 타입 힌트가 강제되지 않음: `total("3", 4)` 가 `'3333'`, `total("3", "4")` 가 `TypeError`.
- `dis.dis` 로 본 `a + b` 의 `BINARY_OP` 한 줄과 세 타입의 결과.
- 같은 반복문(5천만 번)의 Python · C · Go 시간, `for` 문과 `sum(range)` 의 시간.
- `sys.getsizeof` 와 `tracemalloc` 으로 본 정수 · 리스트 · `array` 의 크기.
- "hello" 프로세스의 기동 시간(C · Go · Python · `python3 -S`, 50번 평균).
- 측정은 한 번씩이고 같은 PC 에서 다른 작업이 돌고 있었다. 글에도 그렇게 적었다.
- **돌리지 않음**: NumPy(설치돼 있지 않다 — 공식 문서의 설명을 인용) · 3.13 이후의 JIT 와 GIL 없는 빌드(이 PC 는 3.12 — 릴리스 노트와 PEP 를 인용) · 정적 타입 검사기(설치하지 않았다 — 실습 제안으로만 적었다).

### 넣을 링크

기존 글은 고치지 않았다. 아래 자리에 이 글로 가는 링크 한 줄을 넣으면 좋다.

- `languages/python/syntax/README.md` 의 들머리: 「이 언어를 고를 때 보는 글은 `../언어-특성/README.md`」.
- `languages/python/syntax/53-gil-and-choosing-concurrency/2-summary.md` 의 「관련 자료」: GIL 이 무엇을 사고 무엇을 내는가 — 이 글 §5.
- `cs/language/21-language-choice-tradeoffs/2-summary.md` 의 「관련 주제·근거」: 원고로 쓰는 언어 특성 글 목록에 Python 편.
- `cs/language/15-gil-and-runtime-constraints/2-summary.md` 의 「관련 주제·근거」: Python 의 다른 청구서와 함께 보기 — 이 글.
- `history/python/README.md`: 「지금 무엇을 사고파나」는 이 글.
- `languages/README.md`: 「읽는 순서(권장)」에 여섯째로 Python, 비교 표 ① ~ ③ 에 Python 칸, "다섯 노트"를 "여섯 노트"로(목록의 줄만 더했고 이 셋은 손대지 않았다).
- 다른 언어 특성 글 넷의 「관련 자료 — 같은 컬렉션」: Python 편.

### 확인하지 못한 것

- 3.15 의 JIT 와 GIL 없는 빌드의 수치는 공식 문서의 값이고 이 PC 에서 재지 않았다.
- §9 의 "기다림이 대부분인 서비스에서는 인터프리터의 속도가 총 지연에서 차지하는 몫이 작다"는 §3 · §5 에서 끌어낸 추론이고 재지 않았다.
- NumPy 가 순수 Python 반복문보다 몇 배 빠른지는 재지 않았다. 글에는 NumPy 문서의 "C 에 가까운 속도"만 적었다("몇십 배를 되찾는다"는 문장은 근거가 없어 지웠다).
- 기동 시간 15ms 를 사람이 느끼는지는 근거를 찾지 않아 그 문장을 지웠다.
- 여러 성질을 "사람의 시간이 더 비싸다"는 한 판단으로 묶은 것은 이 글의 해석이다(출처는 1996년 글의 속도 대목까지만 뒷받침한다).
- §8 의 2 → 3 전환이 오래 걸린 까닭을 동적 타입과 이은 문장은 이 글의 해석이다(출처는 날짜만 준다).
- `languages/ts/언어-특성` 을 쓰는 다른 가지도 `languages/README.md` 의 같은 표에 줄을 더할 수 있다 — 병합할 때 그 표에서 충돌이 날 수 있다.

### 출처 대조

글이 링크한 출처를 모두 새로 받아 사실 95개(절마다 13 · 10 · 18 · 9 · 14 · 11 · 8 · 12 — §1 ~ §8, 실험 값 포함)를 대조하고 §2 · §3 · §4 · §6 · §7 의 실험을 다시 돌렸다. 고친 곳은 24곳이다(같은 잘못을 표 · 핵심 문장 · 용어 풀이에서 함께 고친 것과 근거를 덧댄 것 포함). 출처보다 더 말한 것이 많았다 — ABC 의 "가장 큰 문제"(출처는 "가장 큰 문제 가운데 하나"), 확장 가능하게 만든 까닭(출처는 Amoeba 전용이 어리석다는 판단), "처음부터" 속도를 팔았다(근거는 1996년 글), Data model 장의 첫머리를 참조서 전체의 첫 문장이라 한 것, 버그 수정 두 해(3.13 부터이고 그 앞은 18개월), "Python 코드는 코어 하나"(인터프리터마다 하나이고 3.14 에 `concurrent.interpreters` 가 들어왔다), "해마다 따라 올리는 언어". 다시 돌린 값은 반복문 2.81 · 2.55 · C 0.043 · Go 0.041초, 합 1.46 · 0.57초, 기동 C 1.5 · Go 2.2 · Python 13.4 · `-S` 11.8ms 로 방향이 같다. 기동의 Go 값은 글의 3.5ms 와 달라 배수가 흔들린다고 글에 적었다. 남은 약한 곳: NumPy · JIT · GIL 없는 빌드는 돌리지 않았고, 한 판단으로 묶는 해석과 §9 의 배치는 출처가 아니라 이 글의 주장이다.
