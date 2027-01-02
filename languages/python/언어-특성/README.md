# languages — Python: 사람의 시간을 사고 기계의 시간을 판다 (정리)

Python의 논리는 하나다 — **결정을 실행하는 순간까지 미루고, 그 값을 기계의 시간으로 낸다.** 이름에 타입을 적지 않는 것, 소스를 그대로 돌리는 것, 숫자 하나까지 객체인 것, 느린 자리를 C로 넘기는 것은 따로 떨어진 성질이 아니라 "쓰고 고치는 사람의 시간이 실행 시간보다 비싸다"는 한 판단에서 나온 결과다. 그 판단이 이기는 자리가 "한 번 돌리고 버리거나, 무거운 계산은 이미 C로 짠 라이브러리가 하는 일"이고, 지는 자리가 "순수 Python 코드로 코어를 여러 개 태워야 하는 일"과 "밀리초 안에 떠야 하는 작은 프로그램"이다.

이 글이 메우는 자리는 이렇다. [`syntax/`](../syntax/README.md)의 53편은 Python으로 **어떻게 쓰는가**를 기능 하나씩 다루고, [변천사](../../../history/python/README.md)는 그 기능이 **언제 · 어떤 논쟁 끝에** 들어왔는가를 다룬다. 이 글은 그 둘 사이에서 **지금 이 언어를 고르면 무엇을 얻고 무엇을 내는가**를 묻는다. 여기서 본 손익은 [cs/language 21 — 언어 고르기](../../../cs/language/21-language-choice-tradeoffs/2-summary.md)의 비교 축으로 이어진다.

인용은 docs.python.org 공식 문서(3.15.3 판) · PEP(Python Enhancement Proposal, Python 개선 제안) · python.org 의 원저자 글 기준이고, 2026-12-31 에 원문을 열어 확인했다.

---

## 한눈에 — 쉽게 말하면

Python은 **말로 주문하면 그 자리에서 만들어 주는 주방**이다.

```text
주문 즉시 조리 (Python)                 미리 찍어 둔 완제품 (C · Go · Rust)
+---------------------------+          +---------------------------+
| 주문서에 재료 규격을 안 적는다 |          | 규격을 먼저 적고 검사받는다   |
| 주문할 때마다 확인하며 만든다  |          | 공장에서 한 번 찍어 낸다      |
| 메뉴를 그 자리에서 바꾼다     |          | 바꾸려면 다시 찍는다          |
+---------------------------+          +---------------------------+
  → 첫 접시가 빨리 나온다                 → 같은 접시 만 개가 빨리 나온다
  → 접시마다 확인하는 값이 붙는다          → 잘못된 규격은 공장 문을 못 나간다
```

**언어도 똑같은 구조다.** 타입을 적지 않으니 짧게 쓰고 바로 돌려 본다. 대신 더하기 하나를 할 때마다 실행기가 "이 둘은 무엇인가"를 확인하고, 틀린 타입은 그 줄이 실제로 돌 때에야 드러난다.

쉽게 말하면, Python의 장점과 청구서는 **"미룬다"는 한 결정의 양면**이다.

---

## 이 문서가 답하려는 질문

개념 정리다(질문 글 없음). 아홉 가지를 절마다 답한다.

```text
왜 생겼나            C 와 셸 사이의 빈자리 (§1)
타입은 언제 보나      실행하는 그 줄에서 (§2)
왜 느린가            연산마다 확인한다 (§3)
메모리는 왜 많이 쓰나  숫자 하나도 객체다 (§4)
코어는 왜 하나만 쓰나  참조 카운트와 전역 잠금 (§5)
그런데 왜 계산에 쓰나  무거운 일은 C 가 한다 (§6)
배포는 왜 번거롭나    실행기를 함께 보내야 한다 (§7)
판은 얼마나 자주 바뀌나 해마다 한 판 · 다섯 해 지원 (§8)
그래서 어디에         층마다 다른 답 (§9)
```

---

## 전체 흐름 — 미룬 결정이 청구서가 되는 차례

```text
출발점: 사람의 시간이 실행 시간보다 비싸다 (C 와 셸 사이의 빈자리)
        ↓
언어의 선택      이름에 타입이 없다 · 소스를 바로 돌린다 · 모든 값이 객체다
        ↓
실행기의 선택    바이트코드 해석 · 참조 카운트 · 전역 잠금(GIL)
        ↓
청구서          연산마다 확인(속도) · 값마다 머리(메모리) · 코어 하나 · 기동과 배포
        ↓
갚는 길         무거운 반복을 C 확장으로 넘긴다 (NumPy 류) — 언어가 둘이 된다
        ↓
이기는 자리:  자동화 · 데이터 분석 · 기계 학습의 지휘 · 기다림이 대부분인 서비스
지는 자리:    순수 Python 의 CPU 병렬 · 작게 떠서 상주하는 데몬 · 타입으로 막아야 하는 코어
```

---

## 1. 출발점 — C 와 셸 사이의 빈자리

Python은 언어 연구가 아니라 **운영 작업의 불편**에서 나왔다. 만든 이 Guido van Rossum이 공식 FAQ에 직접 적었다 — 분산 운영체제 Amoeba 팀에서 "C 프로그램이나 본 셸 스크립트를 쓰는 것보다 나은 시스템 관리 수단이 필요했다." 그래서 "ABC 같은 문법에 Amoeba 시스템 호출에 닿을 수 있는 스크립트 언어"를 떠올렸고, 1989년 크리스마스 휴가에 만들기 시작해 1991년 2월에 공개했다([General Python FAQ](https://docs.python.org/3/faq/general.html#why-was-python-created-in-the-first-place)).

이 글에서 뒤의 절들을 묶는 대목이 둘 있다.

- **ABC에서 온 것과 ABC에 없던 것.** 들여쓰기로 묶는 문법과 수준 높은 자료형은 ABC에서 왔다. FAQ는 확장할 수 없다는 점을 ABC의 "가장 큰 문제 가운데 하나"로 꼽는다. Python은 달랐다 — Amoeba 전용 언어를 쓰는 것은 어리석다고 보고 "일반적으로 확장할 수 있는" 언어로 정했다(같은 FAQ). §6의 C 확장이 뒤늦게 붙은 우회로가 아니라 출발 조건이라는 뜻이다.
- **속도는 일찍부터 판 쪽이다.** 1996년에 쓴 글에서 Guido는 "Python이 가장 빨리 도는 스크립트 언어가 아님을 기꺼이 인정한다"고 적고(바로 뒤에 "그래도 꽤 좋은 2위권"이라고 덧붙인다), 이어서 "프로그램이 평생 도는 시간을 다 더해도 그것을 쓰고 디버그하는 데 드는 프로그래머의 시간에 견주면 흔히 무시할 만하다"고 까닭을 댔다([Foreword for "Programming Python" (1st ed.)](https://www.python.org/doc/essays/foreword/)).

가독성도 같은 판단에서 나온다. FAQ는 들여쓰기 문법의 이득을 "파서가 읽는 묶음과 사람이 읽는 묶음이 어긋날 수 없다"로 설명한다([Design and History FAQ](https://docs.python.org/3/faq/design.html#why-does-python-use-indentation-for-grouping-of-statements)). 표어 모음인 PEP 20은 "가독성은 중요하다"와 "분명한 방법이 하나 — 되도록 하나만 — 있어야 한다"를 적는다([PEP 20](https://peps.python.org/pep-0020/)). 탄생 무렵의 이야기는 [변천사 01편](../../../history/python/01-탄생-Python2/post.md)에 있다.

---

## 2. 동적 타입 — 타입은 이름이 아니라 값에 붙는다

Python에서 타입을 가진 것은 값(객체)이고 이름은 그 값을 가리키기만 한다([syntax 01](../syntax/01-object-and-name-binding/2-summary.md)). 그래서 함수는 "무엇이 들어오는가"가 아니라 "들어온 것이 이 연산을 할 줄 아는가"만 묻는다. 공식 용어집의 정의가 이것이다 — 덕 타이핑은 "객체의 타입을 보고 맞는 인터페이스인지 판단하지 않고, 메서드나 속성을 그냥 불러 쓰는 방식"이다([Glossary: duck-typing](https://docs.python.org/3/glossary.html#term-duck-typing)).

얻는 것은 분명하다. 선언이 없으니 코드가 짧고, 같은 함수가 여러 타입에 그대로 쓰인다. FAQ는 "Python 20줄은 C 20줄보다 훨씬 많은 일을 한다"고 적으며 까닭으로 선언이 없는 것과 수준 높은 자료형을 든다([Design and History FAQ](https://docs.python.org/3/faq/design.html#why-does-python-use-indentation-for-grouping-of-statements)).

내는 것은 **틀린 타입이 드러나는 때**다. 타입 힌트를 적어도 실행기는 검사하지 않는다.

```python
def total(price: int, qty: int) -> int:
    return price * qty

print(repr(total(3, 4)))
print(repr(total("3", 4)))
print(repr(total("3", "4")))
```

```text
[측정] CPython 3.12.3
12
'3333'
TypeError: can't multiply sequence by non-int of type 'str'
```

`[측정]` 둘째 줄이 이 절의 요점이다. `price` 에 문자열 `"3"` 이 들어갔는데 오류가 나지 않고 `'3333'` 이 나왔다 — 문자열에 정수를 곱하는 연산이 Python에 있기 때문이다. 셋째 호출은 할 수 없는 연산이라 그 줄이 돌 때 `TypeError` 가 났다. 같은 실수가 한 번은 **오류로**, 한 번은 **조용히 틀린 값으로** 나온다.

이것은 빠진 기능이 아니라 정한 것이다. 용어집은 타입 힌트가 "선택 사항이고 Python이 강제하지 않으며, 정적 타입 검사기에 쓸모가 있다"고 적는다([Glossary: type hint](https://docs.python.org/3/glossary.html#term-type-hint)). 타입 힌트를 들인 PEP 484는 "Python은 동적 타입 언어로 남을 것이며, 저자들은 관례로라도 타입 힌트를 의무로 만들 뜻이 전혀 없다"고 못박았다([PEP 484](https://peps.python.org/pep-0484/#non-goals)).

그래서 방어선이 컴파일러가 아니라 **바깥 도구와 테스트**에 선다. 힌트를 읽어 실행 전에 알려 주는 것은 따로 돌리는 정적 타입 검사기이고, FAQ는 인터페이스 명세가 주는 이득의 많은 부분을 "알맞은 테스트 규율"로 얻을 수 있다고 답하면서 한 줄을 덧붙인다 — "물론 Python은 당신이 게으르게 굴어 테스트를 아예 쓰지 않는 것도 허락한다"([Design and History FAQ](https://docs.python.org/3/faq/design.html#how-do-you-specify-and-enforce-an-interface-spec-in-python)). 검사를 **건너뛸 수 있다**는 것이 정적 타입 언어와의 차이다. 힌트가 실행 중에 무엇인지는 [syntax 40](../syntax/40-type-hints-at-runtime/2-summary.md), 덕 타이핑에 이름을 붙이는 법은 [syntax 35](../syntax/35-abc-and-protocol/2-summary.md)에 있다.

---

## 3. 실행 모형 — 연산마다 "이것은 무엇인가"를 확인한다

용어집은 Python을 "컴파일 언어와 달리 인터프리터 언어"라 부르고 손익을 한 문장에 담는다 — 인터프리터 언어는 "개발과 디버그의 한 바퀴가 대체로 더 짧지만, 프로그램은 대체로 더 느리게 돈다"([Glossary: interpreted](https://docs.python.org/3/glossary.html#term-interpreted)). 정확히는 소스가 먼저 바이트코드로 번역되고, 실행기(CPython)가 그 바이트코드를 하나씩 해석한다([Glossary: bytecode](https://docs.python.org/3/glossary.html#term-bytecode)).

느린 까닭은 §2와 같은 뿌리다. 타입이 값에 붙어 있으니 `a + b` 를 미리 "정수 덧셈"으로 번역할 수 없다.

```python
def add(a, b):
    return a + b
```

```text
[측정] CPython 3.12.3 · dis.dis(add) — 맨 앞의 RESUME 줄은 뺐다
  4           2 LOAD_FAST                0 (a)
              4 LOAD_FAST                1 (b)
              6 BINARY_OP                0 (+)
             10 RETURN_VALUE
add(1, 2) → 3    add("a", "b") → ab    add([1], [2]) → [1, 2]
```

`[측정]` 바이트코드에는 `BINARY_OP` 한 줄뿐이고, 정수 · 문자열 · 리스트 가운데 어느 덧셈인지는 그 명령이 돌 때마다 두 값의 타입을 보고 정한다. 이 확인이 반복문 안에서 수천만 번 되풀이된다.

```text
[측정] (i * i) % 7 을 0 부터 5천만 번 더한다 — 세 번 가운데 가장 빠른 값
Python 3.12.3  for 문           2.744 s
Python 3.12.3  sum(생성기 식)    2.555 s
C   (gcc 13.3 -O2)             0.042 s
Go  1.27.1                     0.050 s
```

`[측정]` 이 반복문에서 Python은 C · Go보다 **50 ~ 65배** 느렸다. 정수 계산만 도는 반복문은 Python에 특히 불리한 꼴이라, 이 배수를 "Python 프로그램은 C보다 60배 느리다"로 읽으면 안 된다. 읽을 것은 방향이다 — **순수 Python으로 도는 촘촘한 반복문이 비용이 모이는 자리다.**

실행기는 이 값을 줄여 왔다. 3.11은 자주 도는 바이트코드를 그때 들어온 타입에 맞춘 명령으로 바꿔 끼우는 **특화 적응 인터프리터**를 넣었고([PEP 659](https://peps.python.org/pep-0659/)), 릴리스 노트는 "3.10보다 10 ~ 60% 빠르고 표준 벤치마크에서 평균 1.25배"라고 적었다([What's New In Python 3.11](https://docs.python.org/3/whatsnew/3.11.html)). 실행 중에 기계어를 만드는 JIT(just-in-time, 실행 중 컴파일) 컴파일러는 3.13에 실험 기능으로 들어왔다. 3.15의 릴리스 노트는 x86-64 리눅스에서 JIT가 표준 인터프리터보다 기하 평균 7 ~ 8% 빠르다고 보고하면서도 이름은 여전히 "실험적 JIT 컴파일러"이고, 벤치마크에 따라 약 15% 느려지는 것부터 100% 넘게 빨라지는 것까지 있다고 적는다([What's New In Python 3.15](https://docs.python.org/3/whatsnew/3.15.html#upgraded-experimental-jit-compiler)). 설계를 적은 PEP 744는 2026-12-31 에도 초안(Draft)이다([PEP 744](https://peps.python.org/pep-0744/)). 평균으로 얻는 것은 몇십 퍼센트이고, 위 표의 몇십 배가 아니다. 3.11의 특화한 명령도 입력이 예상한 타입일 때만 빠르고, 아니면 일반 연산으로 돌아간다([PEP 659](https://peps.python.org/pep-0659/#specialization)) — 확인을 없앤 것이 아니라 싸게 만든 것이다. 해석과 JIT의 일반 원리는 [cs/language 01](../../../cs/language/01-compile-interpret-jit/2-summary.md) · [23](../../../cs/language/23-jit-tiered-compilation-and-warmup/2-summary.md)에 있다.

---

## 4. 객체 모형 — 숫자 하나도 머리를 달고 다닌다

언어 참조서 「Data model」 장의 첫머리가 이 절의 전부다 — "객체는 Python이 데이터를 추상화한 것이다. Python 프로그램의 모든 데이터는 객체나 객체 사이의 관계로 나타낸다." 그리고 "모든 객체는 정체성 · 타입 · 값을 가진다"([Data model](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types)). 정수 `1` 도 예외가 아니다.

```text
[측정] CPython 3.12.3 · 64비트 리눅스
sys.getsizeof(1)        28 바이트
sys.getsizeof(2**100)   40 바이트
sys.getsizeof(1.0)      24 바이트
2**100 + 1              1267650600228229401496703205377

정수 100만 개를 담는다 (tracemalloc 으로 잰 증가분 ÷ 개수)
list                    40.4 바이트 / 개
array.array("q")         8.2 바이트 / 개
```

`[측정]` C의 64비트 정수는 8바이트인데 Python의 정수 객체는 28바이트다. 리스트에 담으면 하나에 40바이트 남짓이 든다 — 리스트가 값이 아니라 객체를 가리키는 참조를 담고, 객체는 저마다 따로 놓이기 때문이다. 같은 수를 기계 정수로 나란히 담는 `array` 는 다섯 배 적게 쓴다.

이 값으로 사는 것도 같은 표에 있다. `2**100 + 1` 이 넘치지 않고 정확히 나온다 — 정수가 고정 폭이 아니라 필요한 만큼 자란다. 정수가 조용히 감기는 사고([cs/language 21](../../../cs/language/21-language-choice-tradeoffs/2-summary.md)의 「장애 시나리오」)가 Python의 정수에서는 나지 않는다. 그리고 함수 · 클래스 · 모듈까지 모두 같은 객체라서 실행 중에 들여다보고 바꿔 끼울 수 있다 — 테스트의 가짜 객체, 데코레이터, 대화형 탐색이 여기서 나온다.

속도와도 이어진다. 리스트의 수 하나를 읽으려면 참조를 따라가 객체를 찾고 그 머리에서 타입을 읽어야 한다. §3의 "연산마다 확인"과 이 절의 "값마다 머리"는 함께 온다.

---

## 5. 참조 카운트와 GIL — 단순한 구현의 값

CPython은 객체마다 자신을 가리키는 참조의 수를 세고, 0이 되는 순간 지운다. 순환 참조는 주기적으로 도는 검출기가 따로 거둔다([Design and History FAQ](https://docs.python.org/3/faq/design.html#how-does-python-manage-memory)). 추적 GC를 쓰지 않은 까닭으로 FAQ가 드는 것은 성능이 아니라 **이식성과 끼워 넣기**다 — 추적 GC는 C 표준의 기능이 아니고, Python을 다른 응용 프로그램 안에 끼워 넣을 때 그 프로그램의 `malloc()` · `free()` 와 부딪칠 수 있다([같은 FAQ](https://docs.python.org/3/faq/design.html#why-doesn-t-cpython-use-a-more-traditional-garbage-collection-scheme)). 다른 프로그램과 섞여 쓰인다는 조건이 메모리 관리의 선택에까지 닿은 셈이다.

얻는 것은 **지우는 때를 미리 알 수 있다**는 점이다. 순환에 묶이지 않은 객체는 마지막 참조가 사라지는 순간 지워진다 — FAQ의 예로는 반복문에서 `f = open(file)` 을 되풀이하면 새로 대입할 때마다 앞의 파일이 닫힌다. 다만 FAQ는 여기에 기대지 말라고 한다 — 다른 구현(Jython · PyPy 등)은 다른 방식을 쓸 수 있으므로 `with` 문으로 명시해 닫아야 한다.

내는 것은 **코어 하나**다. 참조를 잡고 놓을 때마다 카운트를 고쳐야 하는데, 그 셈은 여러 스레드가 동시에 해도 안전하게 만들어져 있지 않다 — PEP 703은 GIL을 걷어 내려면 참조 카운트 구현을 스레드에 안전하게 바꿔야 한다고 적는다([PEP 703](https://peps.python.org/pep-0703/#reference-counting)). CPython의 답이 전역 인터프리터 잠금(GIL, global interpreter lock)이다 — "한 번에 한 스레드만 Python 바이트코드를 실행하게 보장하는 장치"이고, 용어집은 손익을 그대로 적는다 — 객체 모형을 동시 접근에 대해 암묵적으로 안전하게 만들어 구현이 단순해지는 대신 "여러 프로세서가 주는 병렬성의 많은 부분을 잃는다"([Glossary: global interpreter lock](https://docs.python.org/3/glossary.html#term-global-interpreter-lock)).

잠금은 인터프리터마다 하나다. 3.12부터는 한 프로세스 안의 여러 인터프리터가 나란히 돌 수 있을 만큼 서로 떨어졌고, 3.14가 그것을 Python 코드에서 쓰는 `concurrent.interpreters` 모듈을 넣었다([What's New In Python 3.14](https://docs.python.org/3/whatsnew/3.14.html#whatsnew314-multiple-interpreters)). 다만 프로세스를 나눌 때처럼 기본으로는 아무것도 공유하지 않는다.

이 잠금을 아예 걷어 내는 일도 진행 중이다. GIL 없는 빌드(free-threaded)는 3.13에서 실험 기능으로 들어와 3.14에서 "공식 지원되지만 여전히 선택 사항"이 됐다([PEP 779](https://peps.python.org/pep-0779/) · [What's New In Python 3.14](https://docs.python.org/3/whatsnew/3.14.html)). 기본 빌드가 되는 것은 그다음 단계(Phase III)이고, PEP 779는 그 결정을 내리기에는 비용과 이득의 그림이 아직 모자란다고 적는다. 값도 붙는다 — 공식 안내는 이 빌드의 단일 스레드 성능 손해를 pyperformance 평균으로 "macOS aarch64 에서 약 1%, x86-64 리눅스에서 8%"로 적는다([Python support for free threading](https://docs.python.org/3/howto/free-threading-python.html#single-threaded-performance)). **병렬성을 얻으려면 단일 스레드 속도를 조금 낸다** — 잠금이 처음부터 사고 있던 것이 무엇이었는지를 거꾸로 보여 주는 숫자다.

GIL이 무엇을 막고 무엇을 막지 않는지, 작업마다 스레드 · 프로세스 · `asyncio` 가운데 무엇을 고르는지는 다시 쓰지 않는다 — [syntax 53](../syntax/53-gil-and-choosing-concurrency/2-summary.md)과 [cs/language 15](../../../cs/language/15-gil-and-runtime-constraints/2-summary.md)가 실험과 함께 다룬다.

---

## 6. 접착 언어 — 무거운 일은 C 가 한다

§3 ~ §5의 청구서를 보면 Python이 데이터 분석과 기계 학습의 표준 언어가 됐다는 사실([변천사 05편](../../../history/python/05-데이터-ML-생태계/post.md))이 이상해 보인다. 답은 §1의 출발 조건에 있다. 공식 문서는 C · C++ 로 쓴 확장 모듈이 "Python 코드가 하는 일을 할 수 있을 뿐 아니라 네이티브 라이브러리와 상호작용하거나 인터프리터의 부담을 피해 더 나은 성능을 낼 수 있다"고 소개하고([Extending and Embedding the Python Interpreter](https://docs.python.org/3/extending/index.html)), C API 문서는 확장 모듈을 쓰는 것이 이 API의 "아마도 가장 흔한 쓰임"이라고 적는다([Python/C API — Introduction](https://docs.python.org/3/c-api/intro.html)).

NumPy 문서가 이 구조를 정직하게 설명한다. 수백만 개의 수를 Python 반복문으로 곱하면 "Python에서 반복하는 비효율의 값을 치른다." C로 쓰면 "Python 코드를 해석하고 Python 객체를 다루는 부담을 모두 덜지만, Python으로 짜서 얻던 이득을 잃는다." NumPy의 `c = a * b` 는 원소마다의 연산을 "미리 컴파일된 C 코드가 실행"해 둘을 다 갖는다([What is NumPy?](https://numpy.org/doc/stable/user/whatisnumpy.html)). 이 PC에는 NumPy가 없어 이 부분은 **돌리지 않았다**. 표준 라이브러리만으로 같은 방향을 볼 수 있다.

```text
[측정] 0 부터 5천만까지 더한다 — CPython 3.12.3 · 세 번 가운데 가장 빠른 값
for 문으로 total += i       1.388 s   (반복이 바이트코드에서 돈다)
sum(range(count))           0.538 s   (반복이 C 로 짠 sum 안에서 돈다)
```

`[측정]` 반복을 C 쪽으로 넘기는 것만으로 2.6배 빨라졌다. 그런데 §3의 C 반복문만큼 빨라지지는 않았다 — `sum` 은 C로 돌지만 더하는 값 하나하나는 여전히 Python 정수 객체(§4)다. NumPy 문서가 `c = a * b` 를 "C에 가까운 속도"라고 적을 수 있는 것은 반복을 넘기는 데서 그치지 않고 **값까지 객체 모형 밖(같은 크기의 기계 수를 나란히 둔 배열)으로 내보내기** 때문이다.

그래서 Python이 이 분야에서 하는 일은 계산이 아니라 **지휘**다. 무엇을 어떤 차례로 계산할지는 Python으로 적고, 계산은 C · C++ · Fortran 으로 짠 라이브러리가 한다. NumPy 문서는 그런 기계어 루틴을 부르기가 비교적 쉽다는 것을 Python이 과학 · 공학 계산에 좋은 언어인 큰 까닭으로 꼽는다([Using Python as glue](https://numpy.org/doc/stable/user/c-info.python-as-glue.html)). 청구서는 셋이다.

- **언어가 둘이 된다.** 빠르게 만들려면 결국 누군가 C를 써야 한다. 기계 학습 연구 조직의 한 엔지니어는 GIL 때문에 "Python 코드베이스의 큰 부분을 C++ 로 옮기게 되고, 그러면 연구자들이 코드에 다가가기 어려워진다"고 증언했다([PEP 703 — Motivation](https://peps.python.org/pep-0703/#motivation)).
- **코드의 꼴이 바뀐다.** 이득은 반복이 통째로 C 쪽에서 돌 때 나온다. 그래서 원소를 하나씩 다루는 반복문 대신 배열을 통째로 넘기는 꼴로 쓰게 된다 — NumPy 문서는 이것을 벡터화, 곧 "코드에서 명시적인 반복 · 인덱싱이 사라지는 것"이라 부른다(같은 문서).
- **배포가 플랫폼에 묶인다.** 확장 모듈은 기계어라 운영체제 · 아키텍처마다 따로 빌드한 것이 있어야 한다. 미리 빌드한 패키지(wheel)의 파일 이름에 `linux_x86_64` 같은 플랫폼 꼬리표가 붙는 까닭이다([Platform compatibility tags](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/)).

---

## 7. 기동과 배포 — 실행기를 함께 보내야 한다

Python 프로그램은 기계어 파일이 아니라 소스(와 바이트코드)다. 돌리려면 그 자리에 **맞는 판의 인터프리터와 의존 패키지**가 있어야 한다. Go의 "바이너리 하나를 복사하면 끝"([Go 언어 특성](../../go/언어-특성/README.md) §4)과 반대쪽이다.

기동에도 값이 붙는다. 인터프리터가 뜨면서 자기 자신을 초기화하고 표준 모듈을 읽어 들인다.

```text
[측정] "hello" 한 줄을 찍는 프로세스 — 50번 띄운 벽시계 평균
C   (gcc -O2)               1.2 ms
Go  1.27.1 (정적 바이너리)    3.5 ms
python3 hello.py           14.6 ms
python3 -S hello.py        11.8 ms   (site 모듈을 읽지 않는다)
```

`[측정]` 이 측정에서 아무것도 import 하지 않은 Python은 Go의 네 배, C의 열두 배쯤이다(몇 ms 짜리 값이라 다시 재면 배수가 크게 흔들린다). 절대값은 작아서 한 번 띄우는 데는 문제가 되지 않는다. 문제는 곱해질 때다. 셸 반복문 안에서 수천 번 불리는 작은 도구, 요청마다 새로 뜨는 함수에서는 이 값이 호출 수만큼 쌓이고, 실제 프로그램은 import 하는 패키지만큼 더 오래 걸린다. 어느 import 가 느린지는 `python3 -X importtime` 이 보여 준다([Command line and environment](https://docs.python.org/3/using/cmdline.html#cmdoption-X)). 한 번 떠서 오래 도는 서버에서는 같은 수치가 의미가 없다. 다른 언어와 나란히 잰 기동 시간은 [cs/language 21](../../../cs/language/21-language-choice-tradeoffs/2-summary.md)의 「실험 2」에 있다.

배포는 "프로젝트마다 다른 판의 패키지를 어떻게 따로 두는가"라는 문제를 낳았고, 가상 환경 · `pyproject.toml` · 잠금 파일이 그 답으로 쌓였다. 그 경위는 [변천사 04편](../../../history/python/04-패키징-생태계/post.md)이 다룬다. 이 글에서 볼 것은 까닭이다 — **실행기와 의존성을 실행하는 자리에서 조립하는 언어라서, 조립을 되풀이할 수 있게 만드는 도구가 언어 밖에 한 층 더 필요하다.**

---

## 8. 호환성과 판 — 해마다 한 판, 다섯 해 지원

Python은 해마다 10월에 새 기능 판을 낸다. 한 판은 다섯 해 동안 지원된다 — 처음 두 해는 버그 수정, 이어서 세 해는 보안 수정만([PEP 602](https://peps.python.org/pep-0602/)). 버그 수정이 두 해인 것은 3.13부터이고 그 앞의 판은 18개월이었다([Status of Python versions](https://devguide.python.org/versions/)). 2026-12-31 기준으로 3.15(2026-10-09 공개)와 3.14가 버그 수정 단계, 3.13 · 3.12 · 3.11 이 보안 수정 단계이고, 3.10은 2026년 10월에 지원이 끝났다([Status of Python versions](https://devguide.python.org/versions/)).

깨는 변경에는 규칙이 있다. 호환성 정책은 폐기 절차를 거치지 않고는 이웃한 두 판 사이에서 API의 동작을 호환되지 않게 바꿀 수 없다고 정하고, 해마다 판이 나오므로 폐기 예고 기간은 "적어도 두 해"여야 하며 다섯 해를 기다리는 쪽을 권한다. 위험하게 망가진 기능 같은 극단의 경우에는 운영 위원회(Steering Council)가 예외를 둘 수 있다([PEP 387](https://peps.python.org/pep-0387/)).

이 신중함에는 내력이 있다. Python 2를 3으로 바꾸는 일은 호환을 깨는 전환이었고, 2008년에 "2015년에 Python 2를 끝낸다"고 알렸으나 많은 사용자가 옮기지 않아 2014년에 기한을 2020년으로 늘렸다. 지원은 2020년 1월 1일에 끝났다([Sunsetting Python 2](https://www.python.org/doc/sunset-python-2/)). 동적 언어에서 호환을 깨면 무엇이 깨졌는지를 **돌려 봐야 안다**(§2) — 컴파일러가 고칠 곳을 나열해 주지 않는다. 끝낸다고 알린 때부터 실제로 끝낼 때까지 열두 해가 걸린 전환을 읽을 때 이 성질을 함께 본다. 전환의 자세한 이야기는 [변천사 02편](../../../history/python/02-Python3-전환/post.md)에 있다.

운영에서의 뜻은 하나다 — **Python의 판은 한 번 골라 영영 고정할 수 없다.** 해마다 올리지는 않더라도, 쓰는 판이 나온 지 다섯 해가 되기 전에 다음 판으로 옮겨야 보안 수정이 이어진다.

---

## 9. 정리 — 어디에 서고 어디에 서지 않나

앞의 여덟 절을 한 표로 모으면 이렇다.

| 결정 | 사는 것 | 내는 것 | 갚는 길 |
|---|---|---|---|
| 이름에 타입이 없다 (§2) | 짧은 코드 · 같은 함수를 여러 타입에 | 틀린 타입이 실행할 때에야, 때로는 조용히 | 타입 검사기 · 테스트 (건너뛸 수 있다) |
| 바이트코드를 해석한다 (§3) | 고치고 바로 돌린다 | 촘촘한 반복문이 수십 배 느리다 | 특화 인터프리터 · 실험적 JIT · C 확장 |
| 모든 값이 객체다 (§4) | 넘치지 않는 정수 · 실행 중 들여다보기 | 값마다 수십 바이트 · 흩어진 메모리 | `array` · NumPy 류의 배열 |
| 참조 카운트 + GIL (§5) | 단순한 구현 · 지우는 때를 안다 | 인터프리터 하나의 Python 코드는 코어 하나 | 프로세스 · 여러 인터프리터 · GIL 을 놓는 확장 · GIL 없는 빌드 |
| C 로 확장한다 (§6) | 기존 C · Fortran 자산을 그대로 | 언어가 둘 · 플랫폼마다 빌드 | 미리 빌드한 패키지 |
| 실행기가 따로 있다 (§7) | 소스가 곧 배포물 | 기동 시간 · 환경 조립 | 가상 환경 · 잠금 파일 · 컨테이너 |

**서는 자리.**

- **한 번 쓰고 자주 고치는 코드** — 운영 자동화, 데이터 정리, 실험. 쓰는 시간이 도는 시간보다 길다(§1의 출발 조건 그대로다).
- **무거운 계산을 라이브러리가 하는 일** — 데이터 분석과 기계 학습. Python은 지휘만 하고 계산은 C 쪽에서 돈다(§6).
- **기다림이 대부분인 서비스** — 병목이 데이터베이스와 네트워크에 있으면 인터프리터의 속도와 GIL이 총 지연에서 차지하는 몫이 작다.

**서지 않는 자리.**

- **순수 Python 코드로 CPU를 여러 코어에 태워야 하는 일.** 기본 빌드에서는 인터프리터 하나가 코어 하나이고(§5), 프로세스로 나누면 데이터를 주고받는 값이 붙는다.
- **작게 떠서 가볍게 상주하거나 자주 새로 뜨는 프로그램.** 인터프리터와 의존성을 함께 보내야 하고 기동마다 값을 낸다(§7) — [Go](../../go/언어-특성/README.md)가 이기는 자리다.
- **잘못된 상태를 실행 전에 막아야 하는 코어.** 타입 검사가 선택이고 언어 밖에 있다(§2). 돈의 불변식을 컴파일러가 거부하게 만들려면 [Kotlin](../../kotlin/언어-특성/README.md) · [Rust](../../rust/언어-특성/README.md) 쪽의 도구가 필요하다.

결론은 "Python이 느리니 쓰지 말라"가 아니다. **같은 시스템 안에서도 층마다 답이 다르다** — 모델을 학습시키고 데이터를 옮기는 층에는 Python이 서고, 그 결과를 받아 돈을 움직이는 층에는 다른 언어가 서는 배치가 이상하지 않다. 물을 것은 그 층에서 비싼 것이 **사람의 시간인가 기계의 시간인가**, 그리고 틀렸을 때 **실행 전에 알아야 하는가**다.

---

## 핵심 문장

- **Python의 장점과 청구서는 "결정을 실행하는 순간까지 미룬다"는 한 결정의 양면이다.**
- **속도는 잃은 것이 아니라 일찍부터 알고 판 것이다** — 사람의 시간이 실행 시간보다 비싸다는 판단이 출발점이다.
- **타입 힌트는 실행기가 강제하지 않는다** — 틀린 타입은 그 줄이 돌 때 드러나고, 연산이 우연히 성립하면 조용히 틀린 값이 된다.
- **느린 까닭과 메모리를 많이 쓰는 까닭은 같다** — 타입이 값에 붙어 있어 연산마다 확인하고 값마다 머리를 단다.
- **GIL은 단순한 구현을 사고 여러 코어를 판 것이다** — 걷어 낸 빌드가 단일 스레드에서 몇 퍼센트 느린 것이 그 값을 거꾸로 보여 준다.
- **Python이 계산에 쓰이는 것은 계산을 하지 않기 때문이다** — 지휘는 Python이, 반복은 C가 한다.
- **물을 것은 그 층에서 비싼 것이 사람의 시간인가 기계의 시간인가다.**

---

## 관련 자료

- 같은 묶음: [Go](../../go/언어-특성/README.md)(배포와 기동의 반대 극) · [Java · JVM](../../java/언어-특성/README.md)("미룬다"의 다른 꼴 — 미루되 JIT로 되찾는다) · [Kotlin](../../kotlin/언어-특성/README.md)(컴파일러가 거부하게 만드는 쪽) · [Rust](../../rust/언어-특성/README.md)(사람의 시간으로 내는 반대 극) · [C · C++ · C#](../../c-cpp-csharp.md)(Python이 계산을 넘기는 상대).
- 이 언어로 쓰는 법: [`syntax/`](../syntax/README.md) — 이름과 객체(01) · 타입 힌트(40) · GIL과 동시성 고르기(53). 기초 문법 노트는 [`basics/`](../basics/README.md).
- 원리: [cs/language 15 — GIL 같은 런타임 제약](../../../cs/language/15-gil-and-runtime-constraints/2-summary.md) · [21 — 언어 고르기](../../../cs/language/21-language-choice-tradeoffs/2-summary.md).
- 언제 그렇게 됐나: [Python 변천사](../../../history/python/README.md).
- 통독 권장: [General Python FAQ](https://docs.python.org/3/faq/general.html)(왜 만들었나) → [Design and History FAQ](https://docs.python.org/3/faq/design.html)(왜 그 설계인가) → [PEP 703](https://peps.python.org/pep-0703/)의 Motivation(GIL의 값을 쓰는 사람의 말로) → [What is NumPy?](https://numpy.org/doc/stable/user/whatisnumpy.html)(접착의 구조).
- 실습: §2의 `total("3", 4)` 를 직접 돌린 뒤 같은 파일에 타입 검사기를 돌려 본다 — 실행기는 통과시키고 검사기는 막는 같은 줄을 보면 방어선이 어디에 서 있는지가 오 분 만에 잡힌다.

---

## 용어 풀이

- **CPython** — python.org 가 배포하는 표준 구현. 이 글의 "실행기"는 모두 CPython이다. PyPy 같은 다른 구현은 메모리 관리와 속도가 다르다.
- **동적 타입(Dynamic Typing)** — 타입이 이름이 아니라 값에 붙고, 맞는지는 연산을 실행할 때 확인하는 방식.
- **덕 타이핑(Duck Typing)** — 객체의 타입을 묻지 않고 필요한 메서드 · 속성을 그냥 불러 쓰는 방식.
- **타입 힌트(Type Hint)** — 기대하는 타입을 적는 주석. 실행기는 강제하지 않고 따로 돌리는 검사기가 읽는다.
- **바이트코드(Bytecode)** — 소스를 번역한 중간 표현. CPython이 하나씩 해석한다. 판마다 달라질 수 있다.
- **특화 적응 인터프리터** — 자주 도는 바이트코드를 그때 들어온 타입에 맞춘 명령으로 바꿔 끼우는 3.11의 인터프리터.
- **JIT(Just-In-Time) 컴파일러** — 실행 중에 기계어를 만들어 쓰는 컴파일러. CPython에서는 3.13부터 실험 기능이다.
- **참조 카운트(Reference Counting)** — 객체마다 자신을 가리키는 참조의 수를 세어 0이 되면 지우는 방식.
- **GIL(Global Interpreter Lock)** — 인터프리터 하나에서 한 번에 한 스레드만 Python 바이트코드를 실행하게 하는 CPython의 잠금.
- **free-threaded 빌드** — GIL 없이 여러 스레드가 동시에 바이트코드를 실행하는 CPython 빌드. 3.14부터 공식 지원, 기본 빌드는 아니다.
- **확장 모듈(Extension Module)** — C · C++ 로 짜서 Python에서 import 하는 모듈. 기계어라 플랫폼마다 빌드가 따로 있다.

---

## 실행 환경

`[측정]`이라 표시한 수치는 이 글을 쓰면서 직접 잰 값이다. 환경: CPython 3.12.3 · gcc 13.3.0 · Go 1.27.1 · Linux 7.0.0 x86-64 · Intel Core i7-13700HX(24 논리 코어).

- 측정은 한 자리에서 한 번씩 했고 같은 PC에서 다른 작업이 함께 돌고 있었다. 배수의 크기(몇 배인가 몇십 배인가)로만 읽고 끝자리는 믿지 않는다.
- 이 PC의 Python은 3.12다. 3.13 이후의 것(JIT · GIL 없는 빌드 · 3.15의 수치)은 돌리지 않았고 공식 문서의 서술을 인용했다.
- NumPy는 설치돼 있지 않아 §6의 NumPy 쪽은 돌리지 않았다.

## 출처

이 글은 다른 언어 특성 노트(Go · Java · Kotlin · Rust)와 달리 옮겨 온 원고가 없다. 같은 절 골격을 따라 2026-12-31 에 새로 썼다(초안 · claude-fable-5-2 · 사람의 확인 전).

사실 문장은 본문에 링크한 1차 출처(docs.python.org 3.15.3 판 문서 · PEP · python.org 의 글 · NumPy 공식 문서)를 2026-12-31 에 열어 확인한 것이고, 인용문은 그 영어 원문을 옮긴 것이다. 「한눈에」의 비유와 「전체 흐름」 · §9의 표, 그리고 여러 성질을 "결정을 미룬다"와 "사람의 시간이 더 비싸다"라는 한 판단으로 묶은 것은 이 글의 해석이다.
