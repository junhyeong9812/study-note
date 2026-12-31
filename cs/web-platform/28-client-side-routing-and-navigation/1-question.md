# web-platform/28-client-side-routing-and-navigation — 질문

## 질문

1. (왜) 링크를 눌러 새 문서를 받을 때 브라우저가 말없이 해 주던 일 가운데, 문서를 바꾸지 않는 화면 전환에서는 앱이 직접 해야 하는 것을 넷 이상 적어라. HTML 표준은 `pushState`로 하는 문서 안의 이동을 "내비게이션"으로 보는가? 그 답이 왜 이 일들이 빠지는 까닭이 되나?
2. (예측) 앱의 첫 화면(`/`)을 새 탭에서 연 뒤 콘솔에서 아래 코드를 차례로 실행했다. ① 넷째 줄까지 실행한 뒤 `history.length`는 처음보다 얼마나 늘었고, `popstate`는 몇 번 났고, 서버는 요청을 몇 번 받았나? ② 마지막 줄 뒤에 리스너가 받는 `event.state`와 주소는 무엇인가?

   ```js
   addEventListener('popstate', (event) => console.log(event.state, location.pathname));
   history.pushState({ n: 1 }, '', '/list');
   history.pushState({ n: 2 }, '', '/detail');
   history.replaceState({ n: 3 }, '', '/detail?tab=3');
   history.back();
   ```
3. (왜) `pushState`의 성질 때문에 라우터는 화면을 다시 그리는 길을 두 군데에 둔다. 두 길은 각각 무엇이고 왜 하나로 안 되나? 링크의 `click`을 가로챌 때 브라우저에 그대로 맡겨야 하는 클릭을 셋 이상 적고, 맡기지 않으면 무슨 일이 생기는지 말하라.
4. (장애 진단) 앱 안에서 메뉴로 들어가면 잘 열리는 `/orders/42` 화면이, 그 주소를 복사해 새 탭에 붙이면 404다. 개발 서버에서는 문제가 없었다. 원인과 서버 쪽 대처를 말하고, 그 대처를 넣은 뒤 새로 생기는 문제 두 가지와 각각의 처리를 적어라.
5. (예측) 200줄짜리 목록을 `scrollY` 1500까지 내린 뒤 상세 화면으로 가고(`pushState`), 상세를 300까지 내린 뒤 뒤로 갔다. 목록과 상세는 높이가 같다. 다음 세 라우터에서 "상세로 간 직후"와 "뒤로 간 뒤"의 `scrollY`를 예측하고 까닭을 적어라. (가) 스크롤을 건드리지 않고 `popstate` 핸들러 안에서 곧바로 그린다 (나) 새 화면으로 갈 때 `scrollTo(0, 0)`을 하고 곧바로 그린다 (다) (나)와 같되 `popstate`에서 "불러오는 중"을 먼저 그리고 300ms 뒤에 내용을 채운다. (다)를 고치려면 무엇을 바꾸나?
6. (경계) `/old`로 오면 `/new`로 보내는 리다이렉트를 라우터가 아래처럼 구현했다. 사용자가 `/list`에서 `/old`로 가는 링크를 누른 뒤, 스크립트로 `history.back()`을 두 번 부르면(한 번이 끝난 뒤 다음 것을 부른다) 주소가 어떻게 되나? 한 줄을 어떻게 고치면 되고, 고친 뒤에는 어떻게 되나? `pushState`와 `replaceState`를 고르는 기준을 한 문장으로 적어라.

   ```js
   function onRouteEnter(path) {            // 앱이 옮길 때와 popstate 때 모두 불린다
     if (path === '/old') history.pushState(null, '', '/new');
   }
   ```
7. (맞바꿈) 보고서 화면의 코드는 그 화면에 처음 갈 때 동적 `import()`로 받는다. 배포가 그 파일을 서버에서 지운 뒤, 옛 탭의 사용자가 보고서 메뉴를 눌렀다. 아래 두 라우터에서 주소창과 화면은 각각 어떻게 되나? 어느 순서가 낫고 그 순서가 치르는 것은 무엇인가? 실패한 뒤에는 무엇을 하나?

   ```js
   async function navigateA(path) {
     history.pushState(null, '', path);
     view.innerHTML = await loadRoute(path);   // 그 화면의 코드를 import() 로 받아 그릴 내용을 만든다
   }
   async function navigateB(path) {
     const html = await loadRoute(path);
     history.pushState(null, '', path);
     view.innerHTML = html;
   }
   ```
8. (연결) SPA에서 `/` → `/list` → `/detail`로 간 사용자가 외부 문서로 나갔다가 뒤로 가기를 눌렀다. 이 한 번의 뒤로 가기는 브라우저의 사정에 따라 두 가지 가운데 하나가 된다. 각각에서 서버 요청 · `load` 이벤트 · 메모리에만 둔 상태(장바구니)가 어떻게 되는지 견주고, 둘을 가르는 법을 적어라. 여기서 한 번 더 뒤로 가면 무엇이 일어나나? 앱은 이 경우들에 각각 무엇을 갖춰야 하나?
9. (왜) Navigation API는 `click` 위임과 `popstate`로 짠 라우터의 어떤 불편을 줄이나? `intercept()`가 끝난 뒤 포커스와 스크롤에 일어나는 기본 동작은 무엇인가? 이 API에만 기대기 어려운 까닭(지원 범위 · MDN이 적은 한계)을 적어라.
10. (적용) 키보드로 링크에 포커스를 두고 Enter를 눌러 화면을 바꿨다. 눌린 링크는 새 화면에 없다. 아무 처리도 하지 않은 라우터에서 전환 직후 `document.activeElement`는 무엇이고, 그것이 키보드 · 스크린리더 사용자에게 뜻하는 바는? 포커스를 어디로 옮기는 것이 좋다고 조사됐고, 화면을 크게 확대해 쓰는 사용자에게는 어떤 문제가 드러났나?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
