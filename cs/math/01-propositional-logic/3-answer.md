# math/01-propositional-logic — 정답

## 정답

### 1. "같은 뜻"을 판정하는 법

- 사람은 괄호와 부정이 겹친 식을 자주 잘못 편다. 틀려도 예외가 나지 않고 경계 몇 경우에서만 결과가 달라져, 리뷰·소수 테스트로는 놓친다.
- 두 식 F, G가 동치라는 것은 변수의 어떤 조합에서도 값이 같다는 뜻이다(MCS 3.2.1). 변수 n개의 조합 2^n개를 전부 대입해 비교하면 확실히 판정된다.
- 비용은 2^n이다. 변수 30개면 10억 줄이 넘는다(MCS 3.4.2). 실무 권한 조건은 변수가 몇 개라 전수가 싸다.

### 2. 잘못 옮긴 거부 조건

| member | verified | 원래 `!(m&&v)` | 바꾼 `!m&&!v` |
|---|---|---|---|
| F | F | 거부 | 거부 |
| F | T | 거부 | **허용** |
| T | F | 거부 | **허용** |
| T | T | 허용 | 허용 |

- 실험(`Logic.java`) 출력과 같다. "한 조건만 만족한" 두 조합에서 거부해야 할 사용자를 허용한다.
- 올바른 드모르간 판은 `!m || !v`다.

### 3. 중첩 부정 펼치기

- `!(a && (b || c))` = `!a || !(b || c)` = `!a || (!b && !c)`.
  - 바깥 AND의 부정 → OR, 안쪽 OR의 부정 → AND로 두 번 바뀐다.
- `!a || !b || !c`와는 8조합 중 2조합에서 다르다. 실험의 첫 반례는 `[a,b,c] = [true, false, true]`다.
  - 원래 식: `b || c`가 참이라 `a && ...`가 참 → 부정은 거짓.
  - 틀린 식: `!b`가 참 → 참.
  - 나머지 반례는 `[true, true, false]`(같은 이유).

### 4. 조건문의 부정

- `A → B` = `NOT A OR B`이므로, 부정은 `A AND NOT B`다. 실험에서 두 식은 8조합 모두 같았다.
- `NOT A → NOT B`(이, inverse)는 부정이 아니다. 실험에서 `!(a -> b)`와 8조합 중 4조합(c와 무관하므로 (a, b) 4조합 중 2조합)에서 달랐다.
  - `NOT A → NOT B`는 역 `B → A`의 대우이므로 역과 동치다. 원래 규칙과는 다른 규칙이다(MCS 3.3.1).
- 규칙을 깨는 입력: 전제가 참이고 결론이 거짓인 것. "프리미엄 고객인데 할인되지 않은 주문".

### 5. 단락 평가

실험 출력(OpenJDK 21.0.12):

```text
u != null && u.admin()   -> false
u.admin() && u != null   -> NullPointerException
u != null &  u.admin()   -> NullPointerException
```

- JLS 21 §15.23: `&&`는 왼쪽 값이 참일 때만 오른쪽을 평가한다. 첫 식은 `u != null`이 거짓이라 `u.admin()`을 부르지 않는다.
- 둘째 식은 `u.admin()`을 먼저 평가해 NPE가 난다.
- 셋째 식의 boolean `&`(§15.22.2)는 단락하지 않아 양쪽을 다 평가한다.
- 진리값만 보면 AND는 교환 가능하다. 그러나 오른쪽 식이 예외를 낼 수 있으면 평가 순서가 프로그램 의미의 일부가 된다.

### 6. 빈 목록의 `allMatch`

- 값은 `true`다. `Stream.allMatch` Javadoc: 스트림이 비면 `true`를 돌려주고 술어를 평가하지 않는다("vacuously satisfied"). 실험에서도 `required=[]`일 때 `true`였다.
- 사고: "필요 역할을 전부 가졌나"를 `required.stream().allMatch(has::contains)`로 쓰고, 설정 누락으로 `required`가 비면 누구나 통과한다.
- 막는 법: 빈 목록을 먼저 거부하거나(설정 로딩 시 기동 실패), 빈 목록의 의미를 정책으로 정해 코드에 적는다.

### 7. SQL 3치 논리

- 빠진 행은 `status`가 NULL인 행이다. `NULL = 'BANNED'`와 그 NOT이 둘 다 UNKNOWN이고, WHERE는 TRUE인 행만 남긴다.
- 실험(SQLite 3.45.1): `status='BANNED' OR NOT(...)`이 `[1, 2, 4]`로 3번 행(status NULL)을 놓쳤다. 2치 논리의 배중률(P OR NOT P는 참)이 깨졌다.
- 드모르간은 성립했다: `NOT(status='ACTIVE' AND verified=1)`과 `status<>'ACTIVE' OR verified<>1`이 둘 다 `[1]`. 다만 둘 다 NULL이 낀 3·4번 행을 거부 대상에서 빠뜨렸다. `... IS NOT TRUE`는 `[1, 3, 4]`로 UNKNOWN까지 거부 쪽에 넣는다.

### 8. 동치 판정 = SAT

- F와 G가 동치 ⇔ `F IFF G`가 타당 ⇔ `F XOR G`(= NOT(F IFF G))가 충족 불가능(MCS 3.3.2 — 타당성과 충족 가능성의 관계).
- SAT는 다항 시간 알고리즘이 알려져 있지 않다(MCS 3.5, [algorithm/40](../../algorithm/40-complexity-p-np/2-summary.md)). 그러나 실무 조건식은 변수가 몇 개라 2^n 전수가 몇 줄이다.
- 한계: 변수가 수십 개(복잡한 정책 엔진)거나 조건이 숫자 범위·문자열을 포함하면 전수가 불가능하다. 그때는 SAT 풀이 도구(숫자·문자열 조건까지 다루는 확장이 SMT 솔버다)나 속성 기반 테스트를 쓴다.

### 9. 비로그인 500

- 가드 순서가 바뀌었을 가능성이 크다. `u != null && u.isAdmin()`이 `u.isAdmin() && u != null`로 바뀌었거나 `&&`가 `&`로 바뀌었다. 비로그인이면 `u`가 null이다.
- `<parameter1>`: 무엇이 null인지 알려 주는 NPE 메시지(Helpful NullPointerExceptions, JEP 358)는 지역 변수·매개변수 이름을 클래스 파일의 디버그 정보에서 얻는다. 실험에서 `javac -g`로 컴파일하면 `"u" is null`, `-g` 없이 컴파일하면 `"<parameter1>" is null`이었다.
- 대처: 가드를 앞으로 되돌리고, null 사용자 케이스를 테스트에 넣는다.
