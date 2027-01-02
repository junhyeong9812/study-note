# web-platform/30-frontend-error-tracking-and-source-maps — 질문

## 질문

1. (왜) 서버에서 난 오류는 로그 파일을 열면 소스의 줄 번호가 붙은 스택이 있다. 사용자 브라우저에서 난 오류를 같은 수준으로 읽으려면 서버에서는 풀 필요가 없던 문제 넷을 풀어야 한다. 넷을 적고, 각각이 서버에서는 왜 문제가 아니었는지 한 줄씩 적어라.
2. (예측) 페이지의 첫 스크립트로 아래 수집기를 실었다. 이어지는 네 경우를 각각 새 페이지에서 돌리면 A · B · C 가운데 어느 줄이 찍히는가(아무것도 안 찍히는 경우도 있다)? B가 받는 이벤트에는 A가 받는 이벤트에 있는 정보 가운데 무엇이 없나?

   ```js
   addEventListener('error', (event) => console.log('A', event.message));
   addEventListener('error', (event) => { if (event.target !== window) console.log('B', event.target.tagName); }, true);
   addEventListener('unhandledrejection', (event) => console.log('C', String(event.reason)));
   ```

   ```html
   <!-- 가 --> <script>setTimeout(() => { null.x; }, 0);</script>
   <!-- 나 --> <script>(async () => { throw new Error('async 안'); })();</script>
   <!-- 다 --> <img src="/no-such.png">
   <!-- 라 --> <script>try { null.x; } catch (error) { }</script>
   ```
3. (경계) 페이지(`https://shop.example`)가 아래처럼 다른 출처의 스크립트를 싣고, 그 스크립트 안에서 `TypeError`가 던져졌다. ① `window`의 `error` 리스너가 받는 `message` · `filename` · `lineno` · `error`의 값은 무엇인가? 브라우저는 왜 그렇게 하나? ② 온전한 값을 받으려면 어디 어디를 바꿔야 하나? ③ 그 가운데 HTML 쪽만 바꾸면 무슨 일이 생기나? ④ 같은 스크립트에서 오류 대신 잡지 않은 Promise 거부가 났다면 `unhandledrejection` 리스너는 무엇을 받나?

   ```html
   <script src="https://cdn.example/widget.js"></script>
   ```
4. (왜) 축소한 번들 `app.min.js`의 끝에 `//# sourceMappingURL=app.min.js.map` 주석이 있고 맵 파일도 같은 서버에 공개돼 있다. 그런데 수집기가 보낸 `error.stack`은 아래와 같다. 맵이 공개돼 있는데 왜 이 문자열은 원본의 파일과 줄이 아닌가? 그러면 원본 위치로 되돌리는 일은 누가 하나? 같은 오류를 Firefox가 보내면 이 문자열의 꼴이 어떻게 다르고, 그것이 받는 쪽에 무슨 일을 더 시키나?

   ```text
   TypeError: Cannot read properties of undefined (reading 'code')
       at n (https://shop.example/assets/app.min.js:1:32)
       at c (https://shop.example/assets/app.min.js:1:136)
   ```
5. (예측) 소스맵의 `mappings`를 base64 VLQ에서 정수로 푼 결과가 아래와 같다(`;`는 그대로 두었다). 조각의 칸은 차례로 생성 열 · `sources` 번호 · 원본 줄 · 원본 열 · `names` 번호다. 세 조각이 가리키는 (생성 줄, 생성 열) → (`sources` 번호, 원본 줄, 원본 열)을 각각 0부터 세는 값으로 적어라. 값을 왜 이런 식으로 적는지, 생성 열만 다르게 다루는 까닭이 무엇인지도 적어라. 스택의 위치가 생성 줄 0 · 열 20이라면 어느 조각을 고르나?

   ```text
   [6, 0, 1, 7] , [9, 0, 0, 9, 0] ; [4, 1, -1, 2]
   ```
6. (맞바꿈) 팀이 운영 빌드의 소스맵을 어떻게 둘지 정하려 한다. 아래 맵 파일을 보고 답하라. ① 이 맵을 번들과 함께 웹서버에 그대로 올리면 무엇이 공개되나? ② 번들 끝의 `sourceMappingURL` 주석만 지우고 맵 파일은 그대로 올리면 숨겨지나? ③ 스택은 되돌리되 원본은 내보내지 않는 길 둘을 들고, 각각이 치르는 것을 적어라. ④ 어느 길을 골라도 여전히 공개인 것은 무엇인가?

   ```json
   {
     "version": 3,
     "sources": ["../src/price.js", "../src/cart.js"],
     "sourcesContent": ["// 내부 규칙: 쿠폰 VIP2026 은 30% 할인이다\nexport function applyCoupon(total, coupon) { ... }", "..."],
     "names": ["applyCoupon", "total", "coupon", "checkout"],
     "mappings": "MACO,SAASA,EAAYC,..."
   }
   ```
7. (장애 진단) 어제 v2를 배포했다. 번들의 파일 이름은 배포마다 `app.min.js`로 같다. 오늘 들어온 오류의 메시지와, 에러 서비스가 되돌려 보여 준 맨 위 프레임은 아래와 같다. 무엇이 이상한가? 가장 그럴듯한 원인은 무엇이고, 왜 에러 서비스는 경고 없이 이 줄을 보여 줬나? 다시 생기지 않게 하는 방법을 셋 적어라.

   ```text
   TypeError: Cannot read properties of undefined (reading 'code')
       at src/price.js:4:10

   src/price.js
   3 |   if (coupon.code === 'VIP2026') return Math.round(total * 0.7);
   4 |   return total;
   5 | }
   ```
8. (경계) 배포 파이프라인이 아래 차례로 돈다. ① 이 차례에서 사용자가 겪는 오류의 보고에 무슨 일이 생기나? 4번 단계가 끝난 뒤에는 저절로 고쳐지나? ② 차례를 어떻게 바꾸고, 올리기가 실패하면 어떻게 해야 하나? ③ 정리 단계가 "지난 릴리스의 맵은 새 릴리스가 나가면 지운다"로 돼 있다면 누구의 오류가 읽을 수 없게 되나?

   ```text
   1. 빌드(번들과 맵을 만든다)
   2. 번들을 웹서버에 올린다(이때부터 사용자가 새 번들을 받는다)
   3. 스모크 테스트
   4. 맵을 에러 서비스에 올린다
   ```
9. (적용) 아래는 누군가 급히 넣은 오류 수집 코드다. 이 코드가 놓치는 오류의 종류, 스스로 오류를 내는 경우, 서버와 사용자에게 부담을 주는 경우, 받은 쪽이 스택을 되돌릴 때 모자란 정보, 새어 나갈 수 있는 개인정보를 찾아 각각 어떻게 고칠지 적어라(다섯 가지 이상).

   ```js
   window.onerror = (message, source, lineno, colno, error) => {
     fetch('/collect', {
       method: 'POST',
       body: JSON.stringify({ message, source, lineno, colno, stack: error.stack, url: location.href }),
     });
   };
   ```
10. (연결) 타이머 안의 버그 하나가 한 탭에서 같은 예외를 1초에 수십 번 낸다. ① 수집기가 이것을 브라우저에서 줄이는 방법을 셋 적어라. ② 에러 서비스는 같은 오류를 스택으로 묶는다. 소스맵이 붙지 않은 축소한 스택으로 묶으면 배포할 때마다 무슨 일이 생기나? ③ 수집기가 페이지 주소를 `location.pathname`으로만 실어 보냈는데도 보고에 `?token=abc`가 들어 있었다. 어디에 들어 있었고 왜 그런가?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
