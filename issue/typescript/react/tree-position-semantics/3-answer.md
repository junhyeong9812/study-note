# issue/typescript/react/tree-position-semantics — 정답

태그: `test-reliability`

## 정답
<!-- 질문 1:1 대응 -->

1. **리마운트.** React는 재조정(reconciliation) 때 **요소 타입·트리상 위치·key**가 같으면 같은 인스턴스로 보고 상태를 유지한다.\
조건부 래퍼를 넣고 빼면 위쪽 패널의 부모가 바뀌어 트리 위치가 달라지므로, React는 기존 인스턴스를 언마운트하고 새로 마운트한다.\
화면상으로는 "계속 보이던" 패널이지만 컴포넌트 상태(입력 중 텍스트)는 새 인스턴스와 함께 초기값으로 돌아갔다.
   > **재조정(reconciliation)** — 새 렌더 결과를 이전 트리와 비교해 어떤 인스턴스를 유지·교체할지 정하는 React의 비교 과정.

2. **상시 래퍼 vs 상태 승격.** 래퍼를 항상 렌더하고 자식에 고정 key를 주면, 토글 전후 위쪽 패널의 위치·key가 같아 **identity가 보존**된다.\
하지만 두 자식이 **각자 다른 부모(패널 슬롯) 아래로** 자리를 맞바꾸는 스왑은 각 컴포넌트의 부모 경로 자체가 바뀌므로 key가 있어도 양쪽 다 리마운트된다 — key는 같은 부모 아래 형제 사이에서만 identity를 맞춰 준다(같은 부모 아래 keyed 형제의 순서 교환이라면 보존된다). 이건 구조의 귀결이다.\
위치와 무관하게 상태를 지키려면 로컬 상태를 부모나 스토어로 **승격**해야 한다(근본 해법).

3. **Context의 공급 범위.** Context 값은 **트리상 조상 프로바이더**에서만 공급된다.\
사이드바가 "논리적으로 같은 영역"이어도 메인 영역 프로바이더의 하위가 아닌 다른 가지에서 렌더되면 값을 받을 수 없다.\
프로바이더 밖 호출을 throw하게 한 것은 **설계**다 — 조용히 기본값으로 폴백하면 잘못된 값으로 동작하는 결함이 숨는다. 고친 방법은 사이드바 가지에도 프로바이더를 배선하는 것이었다.

4. **포털 이벤트 버블.** 포털은 **DOM 위치만** body로 옮긴다.\
React 합성 이벤트는 DOM이 아니라 **React 컴포넌트 트리**를 따라 전파되므로, 모달을 렌더한 패널이 React 조상인 한 모달 안의 키 이벤트는 그 패널의 `onKeyDown`까지 올라간다.
   > **합성 이벤트(synthetic event)** — React가 루트에서 네이티브 이벤트를 받아 자기 컴포넌트 트리 기준으로 다시 전파하는 이벤트 객체.

5. **transform과 구조적 해소.** CSS `transform`이 있는 조상은 `position: fixed` 자손의 **containing block**이 되어, 전체 화면 백드롭이 그 패널 안에 갇힐 수 있다. 팝아웃 창은 문서가 따로이기도 하다 — 그래서 포털을 썼다.\
구조적 해소: 열림 상태를 버튼 인스턴스가 아니라 **모듈 레벨 소유권**(창당 하나)으로 올리고, 창 루트의 레이어 컴포넌트가 모달을 렌더한다.\
그러면 모달의 React 조상에 그 패널이 없어 버블할 경로 자체가 사라진다. `stopPropagation`은 그 위의 백스톱으로만 둔다(`preventDefault`는 하지 않아 입력 동작 불변).
   > **containing block** — 요소의 위치·크기 계산 기준이 되는 상자. `fixed`는 보통 뷰포트지만 `transform`(및 `filter`·`perspective`·containment 등) 조상이 있으면 그 조상이 된다.

6. **DOM 판정 vs React 전파.** 팝오버는 포털이라 DOM상 트리거 밖에 있으므로, `trigger.contains(t)`는 팝오버 안 클릭을 "바깥"으로 판정해 **팝오버 안을 누르는 순간(항목 선택 전에) 닫는다**.\
중첩 포털의 경우 부모 메뉴의 React `onClick`은 **호출된다**(React 트리로 버블). 반면 `closest('[data-keep-menu]')`는 DOM을 거슬러 올라가므로 body 끝에 있는 하위 팝오버에서 원래 래퍼를 **찾지 못한다**.\
그래서 첫 클릭에 부모 메뉴가 닫히고 선택이 사라졌다. 판정에 팝오버 자신(`popRef`)을 넣고, 닫기 조건을 `popRef.current?.contains(t)` 가드로 바꿔 해결했다.

7. **버그를 계약으로 고정한 테스트.** 새 테스트는 단일 포털·일반 버튼 픽스처만 보고 "항목을 누르면 메뉴는 닫힌다"를 단언했다 — 중첩 포털에서 닫히면 안 되는 경우를 모른 채, 결함을 일으키는 동작을 **정답으로** 못박은 것이다.\
그래서 전체 스위트가 green인데도 결함이 들어왔다. 고친 뒤에는 그 테스트를 지우고 중첩 포털 시나리오 테스트를 새로 썼다.\
이빨 확인 = **가드를 제거하면 그 테스트만 정확히 실패하는지** 본다. 키 이벤트 테스트도 대조군(모달 밖 키는 조상이 받는다)을 함께 둬야 "아무것도 전파되지 않아서 통과"하는 무효 테스트를 막는다.

## 문제 구조 (추상화 코드)

### 변형 A — 조건부 래퍼로 트리 위치가 바뀜 (인스턴스 동일성)
① 문제 코드
```tsx
return split
  ? <PanelGroup><Panel><Top /></Panel><Panel><Bottom /></Panel></PanelGroup>
  : <Top />;                           // 토글 시 Top의 부모·위치가 바뀜 → 리마운트 → 입력 소실
```
② 고친 코드
```tsx
<PanelGroup>                           // 상시 렌더
  <Panel id="top"><Head key="top-head" /><Body key="top-body" /></Panel>
  {split && <Panel id="bottom">...</Panel>}
</PanelGroup>
// 서로 다른 Panel 슬롯 사이의 스왑은 key 가 있어도 양쪽 리마운트 → 근본 해법은 상태 승격
```
무엇이 깨졌나: 화면 연속성과 트리 위치 연속성을 같은 것으로 가정했다.

### 변형 B — 프로바이더 밖 가지에서 Context 사용
① 문제 코드
```tsx
<Layout>
  <Panel id="main"><ScopeProvider id="primary">{mainArea}</ScopeProvider></Panel>
  <Panel id="sidebar">{sidebar /* 여기서 useScope() → throw */}</Panel>
</Layout>
```
② 고친 코드
```tsx
<Panel id="sidebar">
  <ScopeProvider id="primary" project={activeProject}>{sidebar}</ScopeProvider>
</Panel>

function useScope() {
  const v = useContext(ScopeCtx);
  if (!v) throw new Error("useScope outside ScopeProvider");   // 무음 폴백 대신 즉시 노출
  return v;
}
```
무엇이 깨졌나: "모든 대상이 프로바이더 안에서 렌더된다"는 가정이 트리의 다른 가지에서 틀렸다(착수 스모크에서 발견).

### 변형 C — 포털 모달의 키 이벤트가 React 조상으로 버블
① 문제 코드
```tsx
function Panel() {
  const [open, setOpen] = useState(false);
  return <div onKeyDown={movePaneOnCtrlArrow}>            // React 조상
    <button onClick={() => setOpen(true)} />
    {open && createPortal(<Modal />, document.body)}      // DOM은 body, React 부모는 Panel
  </div>;
}
```
② 고친 코드
```ts
let openState = false; let triggerEl: HTMLElement | null = null;   // 모듈(창) 소유
export function openSettings(from: HTMLElement | null) { triggerEl = from; openState = true; emit(); }

export function SettingsLayer() {                                   // 창 루트에 하나
  const open = useSyncExternalStore(subscribe, isOpen, isOpen);
  useEffect(() => {
    if (!open) return;
    const back = triggerEl;
    containerRef.current?.focus();
    return () => { if (back && back.isConnected) back.focus(); };  // 포커스 복원 가드
  }, [open]);
  // 포털 루트: role="dialog" aria-modal, onKeyDown/onKeyUp → stopPropagation (백스톱, preventDefault 없음)
}
// 버튼은 상태를 들지 않는다: onClick={(e) => openSettings(e.currentTarget)}
```
무엇이 깨졌나: 포털이 DOM 위치를 옮겨도 React 조상 관계는 그대로라 조상 핸들러가 모달 입력을 가로챘다.

### 변형 D — 포털 팝오버의 바깥클릭 판정이 DOM 기준 (중첩 포털 포함)
① 문제 코드
```tsx
// 바깥클릭
if (!triggerRef.current?.contains(t)) close();            // 포털 팝오버 안 클릭도 "바깥"

// 부모 메뉴: React onClick은 중첩 포털 클릭까지 받는다
<div data-keep-menu onClick={(e) => {
  if (!(e.target as Element).closest("[data-keep-menu]")) closeMenu();   // 포털 DOM에선 못 찾음
}}>
```
```ts
test("항목을 누르면 메뉴는 닫힌다", ...);                 // 단일 포털 픽스처 — 결함 동작을 계약으로 고정
```
② 고친 코드
```tsx
if (!triggerRef.current?.contains(t) && !popRef.current?.contains(t)) close();   // 자신 포함

<div onClick={(e) => {
  if (popRef.current?.contains(e.target as Node)) return;  // 중첩 포털 클릭 제외
  closeMenu();
}}>
```
```ts
// 결함을 고정하던 테스트 제거
test("중첩 포털 팝오버 클릭은 부모 메뉴를 닫지 않는다", ...); // 포털이 React 트리로 버블한다는 근거 주석
// 이빨 확인: popRef 가드를 제거하면 이 테스트만 실패
```
무엇이 깨졌나: DOM 트리 기반 판정(`contains`·`closest`)과 React 트리 기반 이벤트 전파가 포털 경계에서 어긋났고, 테스트는 한쪽 픽스처로 그 불일치를 정답으로 굳혔다.\
같은 구조: 같은 사건이 회고 기록에서 "틀린 동작을 지키는 테스트" 사례로 다시 정리됨(좁은 화면 접힘 메뉴의 옵션 선택 소실).

## 검증 기록
- 2026-09-24: 사건 기록 대조·추상화(Claude 초안)

## 방안 비교 — 포털 안 클릭의 "안쪽" 판정: DOM 영역을 나열하나, 논리 트리를 거슬러 오르나

변형 D의 고친 코드는 "DOM 판정에 알려진 포털 영역(`popRef`)을 더한다"는 방안이다.\
같은 원리(**"안쪽인가"는 관계 질문인데 DOM 위치로 답하면 포털 경계에서 틀린다**)에 다른 방안이 쓰인 사례: 대화상자 안에서 연 메뉴(포털 — DOM은 body 끝)의 항목을 누르자 대화상자가 "바깥 클릭"으로 닫혔다(메뉴도 대화상자의 논리 자식이라 함께 사라짐).

```
DOM 트리 (물리)                     논리 트리 (관계)
body                               card
├ portal ─ overlay ─ dialog         └ portal ─ overlay ─ dialog
│            └ [메뉴 열기]                         └ [메뉴 열기]
└ portal ─ menu                                         └ menu (portal)
             └ [메뉴 항목] ← 클릭                           └ [메뉴 항목] ← 클릭
dialog.contains(항목) = false → "바깥" ✗     항목 → … → dialog 도달 → "안쪽" ✓
```

### 방안 1 — DOM 판정 + 알려진 포털 영역 나열 (변형 D)
```js
if (!dialogEl.contains(t) && !popEl?.contains(t)) close();   // 포털이 하나 늘 때마다 영역을 더 나열
```

### 방안 2 — 클릭된 요소의 논리 노드에서 parent를 따라 올라가 묻기
① 문제 코드
```js
document.addEventListener('pointerdown', (e) => {
  if (!dialog.el.contains(e.target)) dialog.close('outside');   // 포털 메뉴 항목 = DOM상 바깥
}, true);
```
② 고친 코드
```js
const elToNode = new WeakMap();                // 노드를 만들 때 자기 루트 DOM을 등록

function nodeFor(el) {                         // 물리 → 논리로 건너가기: 출발 노드를 정할 때만 DOM을 탄다
  for (let cur = el; cur; cur = cur.parentNode) {
    const node = elToNode.get(cur);
    if (node) return node;
  }
  return null;                                 // 어느 노드에도 속하지 않음 → 바깥
}

function isUnder(node, ancestor) {             // 그다음은 논리 트리만 (포털 노드의 parent = 연 쪽)
  for (let n = node; n; n = n.parent) if (n === ancestor) return true;
  return false;
}

document.addEventListener('pointerdown', (e) => {
  const top = layers.at(-1);
  if (!top) return;
  if (isUnder(nodeFor(e.target), top.dialog)) return;   // 포털 중첩 깊이와 무관
  top.close('outside');
}, true);
```
무엇이 깨졌나: "이 클릭이 대화상자에 속하나"라는 관계 질문을 물리 포함(`contains`)으로 답했다.\
테스트: 같은 요소에 대해 "DOM `contains`는 false"와 "닫히지 않음"을 함께 단언 — 판정을 `contains`로 되돌리면 실패함을 변이 점검으로 확인.

### 반례 — 같은 대화상자의 Tab 가두기는 DOM에 묻는 게 맞다
Tab의 다음 요소는 브라우저가 **DOM 순서**로 고른다 — 위치·순서 질문이므로 포커스 후보는 대화상자의 DOM 서브트리에서 모은다.\
대가(알려진 상한): 논리 자손이지만 DOM이 다른 포털(메뉴 항목)은 Tab 순환에 들어가지 않는다 — 메뉴 항목에서 Tab하면 "밖"으로 보고 첫 요소로 돌린다.\
확장 경로: 논리 자손 포털의 DOM까지 모아 순서 규칙(어느 요소 다음에 끼울지)을 정의하거나, 메뉴가 열리면 포커스를 메뉴로 옮기고 메뉴가 자기 키보드를 처리한다.

| 질문 | 성격 | 묻는 트리 |
|------|------|-----------|
| 이 클릭이 대화상자에 속하나 · 이벤트를 누가 받나 · Context는 어디서 오나 | 관계 | 논리 |
| 어디 그려지나 · 무엇에 잘리나 · Tab이 다음에 어디로 가나 | 위치·순서 | DOM |

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. DOM + 포털 영역 나열 | 포털이 적고 미리 알려져 있다 | 영역 ref 배선 | 새 (중첩) 포털을 나열에서 빠뜨리면 같은 결함 재발 | 논리 트리를 직접 조회할 수단이 없는 앱 코드 |
| 2. 논리 트리 역주행 | 요소→논리 노드 매핑과 parent 포인터가 있다 | 등록 레지스트리 · 클릭마다 깊이만큼 순회 | 등록되지 않은 DOM(외부 위젯이 body에 직접 붙인 요소)은 바깥으로 판정 | 포털 계층을 직접 소유한 라이브러리·프레임워크 계층 |

**결론**: 논리 트리를 조회할 수 있으면 관계 판정은 그 트리에서 하는 쪽(2)이 중첩 깊이에 상관없이 성립한다 — 나열(1)은 포털이 늘 때마다 같은 결함이 되살아날 자리를 만든다.\
논리 트리가 손에 없으면(1)이 현실적이지만, 그때는 중첩 포털 시나리오 테스트가 나열 누락을 잡는 유일한 장치다.\
어느 쪽이든 질문마다 "관계인가, 위치인가"를 먼저 갈라 묻는 트리를 정한다 — Tab 순서처럼 브라우저가 DOM으로 정하는 것은 DOM에 묻는다.

- 2026-11-04: 사건 기록 대조·추상화(Claude 초안)

## 정정

- 2026-11-04 — 위 「방안 비교 — 포털 안 클릭의 "안쪽" 판정」의 "대가(알려진 상한): 논리 자손이지만 DOM이 다른 포털(메뉴 항목)은 Tab 순환에 들어가지 않는다"는 같은 사례에서 **해소**됐다. 해소 방법은 Tab 순환에 포털 요소를 끼워 넣는 것이 아니다. 메뉴가 열리면 **포커스를 메뉴 안으로 옮기고 메뉴가 화살표·ESC·Tab을 직접 처리**하게 했다. 대화상자와 메뉴를 **같은 오버레이 스택**에 쌓아 맨 위 하나만 키·바깥 클릭에 반응하게 했다. 메뉴에서 Tab을 누르면 메뉴는 닫히고 포커스를 메뉴 버튼으로 옮긴다. 그 뒤 같은 키를 아래 오버레이(대화상자)의 Tab 가두기에 넘긴다.

```js
function onKeyDown(e) {                 // document 캡처 리스너 하나
  let top = layers[layers.length - 1];
  while (top) {
    const passOn = top.onKey(e);        // 메뉴의 Tab → 자신을 닫고 true("아래로 넘겨라")
    const next = layers[layers.length - 1];
    if (!passOn || next === top) return;
    top = next;                         // 대화상자가 같은 Tab을 이어서 처리(가장자리면 처음으로)
  }
}
```


## 방안 비교 — 프로바이더가 없는 다른 창: 배선할까, 없음을 받아들일까

변형 B 의 고친 코드는 "프로바이더 밖 호출은 throw 로 드러내고, 빠진 가지에 프로바이더를 배선한다"였다.\
같은 원리(**Context 는 트리상 조상 프로바이더에서만 온다**)에서, throw 가 결함을 드러내는 대신 **창 하나를 통째로 내린** 사례.\
앱에는 주 창과, 탭을 끌어내 만든 분리 창이 있다. 분리 창은 자기 React 루트를 따로 그리고, 그 루트에는 "작업 영역" 프로바이더가 없다 — 분리 창에는 작업 영역이 없기 때문이다.\
한 패널(세션 탭)에 새 기능을 붙이며 그 패널이 부르는 훅이 `useWorkspaceId()` 를 무조건 부르게 됐다. 이 훅은 프로바이더 밖이면 throw 한다.\
세션 탭은 분리 창으로 옮겨 갈 수 있는 패널이다. 옮기면 렌더마다 throw → 그 창에는 에러 경계가 없어 **창의 렌더 트리 전체가 언마운트**됐다(빈 창). 되던 분리 창이 죽는 회귀였다.\
각 기능 단위의 리뷰를 모두 통과한 뒤, 전체 변경을 한 번에 읽는 마지막 확인에서 발견했다 — 훅을 붙인 기능과 패널을 다른 창으로 옮기는 기능이 서로 다른 작업이었다.

```text
주 창 루트                                   분리 창 루트
└ WorkspaceProvider(id)                      └ DockLayout            ← 프로바이더 없음 (작업 영역이 없다)
   └ DockLayout                                 └ SessionPanel  ──드래그로 옮겨 옴──
      └ SessionPanel                               └ useReviewAction()
         └ useReviewAction()                          └ useWorkspaceId()  → throw
            └ useWorkspaceId() ✓                         → 에러 경계 없음 → 창 전체 언마운트
```

### 방안 1 — 빠진 가지에 프로바이더를 배선한다 (변형 B)
```tsx
<Panel id="sidebar"><ScopeProvider id="primary">{sidebar}</ScopeProvider></Panel>
```
"논리적으로 같은 영역"인데 배선만 빠졌을 때 맞다. 분리 창에는 공급할 작업 영역 자체가 없으므로 이 방안은 거짓 값을 지어내게 된다.

### 방안 2 — "밖일 수 있는" 호출처에는 null 을 돌려주는 변형 훅, 없으면 그 기능의 진입점을 내지 않는다 (이 사례에서 적용)
① 문제 코드
```ts
function useReviewAction(project: string | null) {
  const workspaceId = useWorkspaceId();                 // 프로바이더 밖이면 throw
  const request = useStore((s) => s.requestReview);
  return useMemo(
    () => (project ? (t: Target) => request(review(project, t), workspaceId) : undefined),
    [project, workspaceId, request],
  );
}
```
② 고친 코드
```ts
/** 이 작업 영역의 id, 작업 영역 밖(분리 창)이면 null — 창 사이를 오가는 패널이 쓴다. */
export function useWorkspaceIdOrNull(): WorkspaceId | null {
  return useContext(WorkspaceContext)?.workspaceId ?? null;
}

function useReviewAction(project: string | null) {
  const workspaceId = useWorkspaceIdOrNull();
  const request = useStore((s) => s.requestReview);
  return useMemo(
    () => (project && workspaceId ? (t: Target) => request(review(project, t), workspaceId) : undefined),
    [project, workspaceId, request],                    // undefined → 패널이 그 버튼을 그리지 않는다
  );
}
```
throw 하는 원래 훅은 그대로 둔다 — 작업 영역 안에서만 그려지는 컴포넌트에게는 여전히 "밖에서 불렀다"는 결함을 시끄럽게 알려 준다.\
테스트: 이 경로를 지키는 테스트를 두고, 훅을 throw 하는 원래 훅으로 되돌리면 그 테스트가 실패함을 확인했다.\
범위 확인: 분리 창에서 그려질 수 있는 패널들의 import 를 재귀로 따라가, 작업 영역 훅을 부르는 곳이 이 한 곳뿐임을 셌다.

### 방안 3 — 창 루트마다 에러 경계를 둔다 (일반 원리 — 이 사례에서 적용하지 않음)
```tsx
root.render(<ErrorBoundary fallback={<WindowCrashed />}><DockLayout /></ErrorBoundary>);
```
한 패널의 렌더 예외가 창 전체를 내리는 것을 막는다. 다만 예외의 원인(밖에서 부른 훅)은 그대로이므로 방안 1·2 를 대신하지 않고, 그 위의 백스톱이다.

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 프로바이더 배선 | 그 가지에도 공급할 진짜 값이 있다 | 배선 한 곳 | 값이 없는 곳에 배선하면 거짓 값(기본 id)으로 조용히 오동작 | 같은 영역인데 배선만 빠진 가지 |
| 2. null 변형 훅 + 진입점 숨김 | "없음"일 때 할 일이 정해져 있다(기능을 내지 않는다) | 호출처마다 null 처리 | 안에 있어야 할 컴포넌트가 변형 훅을 쓰면 배선 누락이 조용해진다 | 창·루트 사이를 오가는 패널 |
| 3. 창 루트 에러 경계 | 패널 단위로 실패를 보여 줄 화면이 있다 | 경계 컴포넌트 · 복구 UI | 원인이 남아 같은 패널이 계속 실패 | 모든 창의 최후 방어선 |

**결론**: throw 하는 훅은 "반드시 안에 있다"는 컴포넌트에게 맞고, 컴포넌트가 **밖에도 있을 수 있게 된 순간**(다른 창·다른 루트로 옮겨 갈 수 있게 된 순간) 그 호출처는 없음을 정상 상태로 받아야 한다.\
그때 거짓 값을 지어내 배선하지 말고(1의 실패 모드), null 을 받아 그 기능의 진입점을 내지 않는다 — 죽는 것보다, 할 수 없는 기능을 보이지 않는 쪽이 정직하다.\
훅을 둘로 두면 "어느 컴포넌트가 밖에 있을 수 있나"가 호출처에 드러난다. 창 루트의 에러 경계(3)는 그 판단을 놓친 다음 결함을 창 하나가 아니라 패널 하나로 줄이는 백스톱이다.\
검증 기록: 2026-12-19 사건 기록·수정 전후 코드 대조·추상화(Claude 초안) — 에러 경계가 없었다는 것은 기록의 확인이고, 방안 3 은 일반 원리다.
