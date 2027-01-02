# language/32-static-analysis-and-dataflow — 질문

## 질문

1. (왜) 린터에 규칙 넷을 넣으려 한다 — (가) `==` 대신 `===`를 쓰게 한다 (나) 선언하고 한 번도 읽지 않는 변수를 찾는다 (다) `return` 뒤에 있어 실행될 수 없는 문장을 찾는다 (라) 어떤 길에서는 대입되지 않은 채 읽히는 변수를 찾는다. 규칙마다 분석기가 프로그램의 어떤 표현을 보아야 판정할 수 있는가? (라)를 (가) ~ (다)가 보는 표현만으로는 판정할 수 없는 까닭은 무엇인가? 분석이 "어느 표현을 보는가"를 알면 그 분석에 대해 무엇을 미리 알 수 있는가?

2. (예측) 아래 파일에 `eval`을 금지하는 린트 규칙을 켠다. 이 규칙은 AST를 걸으며 `eval`이라는 이름이 불리거나 참조되는 자리를 찾는다. 1 ~ 4번 가운데 어느 줄에 경고가 나고 어느 줄에 나지 않겠는가? 나지 않는 줄을 잡으려면 규칙이 무엇을 더 알아야 하는가? 그리고 `price({ total: 100 }, null)`은 무엇을 돌려주겠는가? 변수의 선언과 참조만 보는 규칙이 이 함수에서 아무 말도 하지 않는 까닭은 무엇인가?

   ```javascript
   function run(code) {
     eval(code);                    // 1
     var again = eval;              // 2
     again(code);                   // 3
     global['ev' + 'al'](code);     // 4
   }

   function price(order, coupon) {
     var rate;
     if (coupon) {
       rate = coupon.rate;
     }
     return order.total * rate;
   }
   ```

3. (예측) 참조 `conn`이 null일 수 있는지를 따지는 분석이 있다. 추상 값은 넷이다 — `UNREACHED`(아직 닿은 길이 없다) · `NULL` · `NONNULL` · `MAYBE`(모른다). 길이 만나는 지점에서는 두 값을 합친다: `UNREACHED`는 상대 값을 그대로 두고, 같은 값끼리는 그 값, 서로 다른 `NULL`과 `NONNULL`은 `MAYBE`가 된다. 분석은 값이 바뀐 노드의 다음 노드만 다시 계산하는 일을 바뀌는 것이 없을 때까지 되풀이한다. 아래 프로그램에서 `use(conn)`에 들어오는 값은 처음 계산될 때 무엇이고 마지막에는 무엇인가? 한 번만 지나가고 멈추는 분석은 어떤 실행을 빠뜨린 셈인가? 이 되풀이가 끝난다고 말할 수 있는 까닭은 무엇인가?

   ```java
   conn = null;
   while (tries > 0) {
       if (ok()) {
           conn = open();
       }
       tries = tries - 1;
   }
   use(conn);
   ```

4. (왜) 분석 둘을 만든다. (가) "이 변수는 읽히기 전에 대입돼 있는가"를 확인해, 아니면 컴파일을 거절한다. (나) "이 대입의 값이 뒤에서 읽힐 수 있는가"를 확인해, 아니면 그 대입을 지운다. 둘은 각각 프로그램을 앞으로 따라가는가 뒤로 따라가는가? 길이 만나는 곳에서 사실의 집합을 합집합으로 합치는가 교집합으로 합치는가? (가)에서 합치는 법을 반대로 고르면 어떤 프로그램이 잘못 통과하는가? "건전하다"는 말이 결함이 없음을 보이려는 검증 도구와 자동 테스트 도구에서 서로 반대쪽을 가리키게 되는 까닭은 무엇인가?

5. (예측) 프로그램 둘과 분석기 셋이 있다. 추상 값은 `NULL` · `NONNULL` · `MAYBE`이고, `use(conn)`에 들어오는 값이 `NULL`이나 `MAYBE`면 경고한다. 분석기 A는 길이 만날 때 값이 다르면 `MAYBE`로 합친다. 분석기 B는 둘 중 하나라도 `NONNULL`이면 `NONNULL`로 합친다. 분석기 C는 A와 같은 합치기를 쓰되 `flag`가 참인 길과 거짓인 길을 따로 분석한 뒤 결과를 모은다. 여섯 칸(프로그램 둘 × 분석기 셋)마다 경고가 나는지 예측하고, 그 가운데 헛경고와 놓친 결함을 짚어라. C가 치르는 값은 무엇이고, 나누는 조건이 늘면 어떻게 되는가?

   ```java
   // retry
   conn = null;
   while (tries > 0) {
       if (ok()) conn = open();
       tries = tries - 1;
   }
   use(conn);

   // flagged
   conn = null;
   if (flag) conn = open();
   log();
   if (flag) use(conn);
   ```

6. (경계) 아래 셋은 분석이 "모른다"나 "틀렸다"고 답하지만 실제 실행에는 문제가 없는 경우다. (가)는 타입 분석이 `x + 87`을 거절한다. (나)는 부호 분석이 `x`와 `y`를 둘 다 "부호를 모른다"고 한다. (다)는 `z`의 값을 정하지 못한다. 셋은 각각 분석이 무엇을 구별하지 않아서 생기는가? (나)에서 분석이 따라간, 실제로는 일어날 수 없는 길은 어떤 길인가? (다)에서 실행 중에 만들어지는 메모리 칸이 끝없이 많다는 문제를 분석은 어떻게 줄이는가? 이런 구별을 하나 살릴 때마다 무엇이 드는가?

   ```text
   /* (가) */  x = alloc 17;  x = 42;  return x + 87;

   /* (나) */  f(z) { return z * 42; }
               main() { x = f(0);  y = f(87);  return x + y; }

   /* (다) */  *x = 42;  *y = -87;  z = *x;
   ```

7. (장애 진단) 아래 파일을 개발자 PC에서는 `gcc -O0 -Wall`로, CI에서는 `gcc -O2 -Wall -Werror`로 빌드한다. PC에서는 경고가 하나도 없는데 CI는 실패한다. CI가 오류로 삼은 것은 어느 함수의 무엇이겠는가? PC에서 조용했던 까닭을 이 경고의 분석이 어디에 구현돼 있는지로 설명하라. `correlated`와 같은 꼴의 메서드를 Java로 쓰면 `javac`는 어떻게 하며, 그 까닭은 무엇인가? 실행 경로를 하나씩 따라가는 분석기(`gcc -fanalyzer` 류)는 두 함수에 각각 어떻게 답하겠는가? 이 팀이 `-Werror`를 어떻게 다루면 좋겠는가?

   ```c
   #include <stdio.h>
   int compute(int key);

   int correlated(int flag, int key) {
       int value;
       if (flag) value = compute(key);
       puts("work");
       if (flag) return value;
       return 0;
   }

   int real_bug(int key) {
       int value;
       if (key > 0) value = compute(key);
       return value;
   }
   ```

8. (왜) 완벽한 분석기는 없으므로 분석마다 어느 쪽으로 틀릴지를 고른다. 아래 넷은 각각 "틀린 사실을 말하지 않는다 · 결함을 놓치지 않는다" 쪽과 "놓치기도 한다" 쪽 가운데 어디를 골랐고 까닭은 무엇인가 — (가) 컴파일러 최적화가 쓰는 분석 (나) Java의 확정 대입 검사 (다) `gcc -fanalyzer`나 `go vet` 같은 결함 찾기 도구 (라) TypeScript의 타입 검사. 프로그램 전체를 보는 분석 도구가 리플렉션이나 `eval`을 만났을 때 흔히 하는 선택은 무엇이고, 그것을 건전하게 다루지 않는 까닭은 무엇인가? 그런 분석을 가리키는 낱말과, 그 낱말을 만든 사람들이 도구에 요구한 것은 무엇인가?

9. (예측) 아래 파일을 `tsc --strict`로 검사하면 오류가 몇 개 나겠는가? 만들어진 JS에서 `greet(current)`와 `first([])`를 부르면 각각 어떻게 되겠는가? `greet`에서 검사기는 `logout()`에 대해 무엇을 가정했는가? 반대로 가정하면(호출마다 좁힌 것을 버리면) 어떤 코드가 곤란해지는가? `first`의 줄을 오류로 만드는 컴파일러 옵션이 있다는 사실은 이 타입 검사기의 건전함에 대해 무엇을 말해 주는가?

   ```typescript
   type Session = { user: string | null };
   const current: Session = { user: 'kim' };
   function logout(): void { current.user = null; }

   function greet(session: Session): string {
     if (session.user !== null) {
       logout();
       return session.user.toUpperCase();
     }
     return 'guest';
   }

   function first(names: string[]): string {
     return names[0].toUpperCase();
   }
   ```

10. (연결) 한 분기에 사고 셋이 났고 셋 다 "분석 도구는 통과"였다. (가) C 서비스에서 버퍼를 `release()`가 해제한 뒤 부른 쪽이 한 번 더 해제했다. `release()`는 다른 소스 파일에 있었고 분석기는 파일마다 따로 돌았다. (나) 미사용 코드 검사가 "부르는 곳 없음"이라 한 Java 클래스를 지웠더니 운영에서 `ClassNotFoundException`이 났다. 그 클래스는 설정 파일의 이름으로 불렸다. (다) `tsc --strict`를 통과한 코드에서 null 검사 바로 뒤에 `TypeError`가 났다. 검사와 사용 사이에 함수 호출이 있었다. 사고마다 도구가 보지 않은 것이 무엇인지를 분석의 범위 · 뺀 기능 · 고른 근사 가운데 하나로 짚고, 사고마다 대처를 하나씩 들어라. 이 셋을 겪은 팀이 "경고 0건"이라는 보고를 받으면 확인할 것의 목록을 만들어라. (다)의 코드를 검사기의 가정이 사실이 되게 고치려면 어떻게 쓰는가?
