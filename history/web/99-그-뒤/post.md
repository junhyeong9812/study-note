# 웹 플랫폼 — 그 뒤 (2026-12-22 기준)

> 이 편은 2026-09-20 에 처음 썼고 2026-12-10 · 2026-12-22 에 이어 썼다.\
> 2026-12-22 에 이은 자리는 **「2026-12-10 뒤」** 라고 표시했다 — 그 표시가 없는 문장은 2026-12-10 판 그대로다.\
> 이어 쓴 자리는 소제목·표의 열·문단 머리에 **「2026-09-20 뒤」** 라고 표시했다. 표시가 없는 문장은 2026-09-20 판 그대로이고, 그 뒤 사실이 바뀐 문장과 기준일·간격을 말하는 문장만 고쳤다.\
> 2026-09-20 판의 문장이 그날 이미 틀렸거나 낡았던 것은 지우지 않고 **「정정(2026-12-10)」** 이라고 적어 바로 옆에 고쳤다.\
> 2026-12-10 에 이어 쓴 문장 가운데 그날 읽은 상태 데이터가 그 뒤 고쳐져 그날 이미 틀린 것이 된 문장도, 지우지 않고 같은 **「정정(2026-12-10)」** 표시로 바로 옆에 고쳤다(2026-12-11 에 다시 열어 확인했다).\
> 2026-09-20 판의 문장은 틀리지 않았지만 그날 이미 있던 사실을 빠뜨린 곳은 **「보충(2026-12-10)」** 이라고 적어 더했다.

## 원본이 멈춘 자리

원본 6편에서 **날짜가 붙은 마지막 사건**은 05편의 이 줄이다.

> **2023년 5월 2일 Chrome 113에 WebGPU가 정식 탑재**됐다.
> — `~/project/web-history/05-웹플랫폼-API.md` 3절

그 외 편들의 마지막 지점도 같은 무렵이다.

| 편 | 원문이 다루는 마지막 사건 |
|----|--------------------------|
| 02 HTTP 진화 | HTTP/3 RFC 9114·HTTP 재정리 RFC 9110~9113 (2022) |
| 03 HTML·CSS 진화 | 컨테이너 쿼리가 "주요 브라우저 전반으로" 퍼짐(2023) · WCAG 2.2(2023) |
| 04 브라우저 엔진 | Chromium 기반 새 Edge 정식 출시(2020-01-15) · 그 뒤로는 "Blink 독점 우려"라는 *상태* 서술 |
| 05 웹 플랫폼 API | **WebGPU Chrome 113 탑재(2023-05-02)** |
| 06 웹 아키텍처 | 엣지·서버 컴포넌트·아일랜드를 "진자의 현재 위치(2020~)"로 서술 — 본문에 *"2024년의 서버 렌더"* 라는 표현이 있어 집필 시점이 2024년 무렵으로 보인다 |

그래서 이 문서가 메우는 간격은 **2023년 중반 ~ 2026년 12월 10일, 약 3년 반**이다(첫 판은 2026-09-20 까지를 다뤘고, 갈래마다 「2026-09-20 뒤」 소제목이 그 뒤를 이어 쓴 부분이다).\
간격이 넓어 사건이 많으므로, 아래를 **네 갈래**로 나눠 적었다.

> **이 문서를 읽기 전에 알아 둘 상태 표현 하나.**\
> 아래에서 반복해 쓰는 **Baseline** 은 "쓸 수 있다/없다"의 두 값이 아니라 **두 단계**다.\
> 둘을 섞어 읽으면 "이제 써도 된다"의 뜻이 완전히 달라지므로, 먼저 정의부터 붙인다.

> **Baseline newly available(새로 사용 가능)** — Baseline 대상 브라우저들의 **최신 안정 버전 전부**에서 동작하는 상태.\
> MDN의 표현: *"work in at least the latest stable version of each of the Baseline browsers, but may not work with older browsers and devices."*

> **Baseline widely available(널리 사용 가능)** — Baseline 대상 브라우저 각각에서 **2.5년 이상** 연속으로 지원돼 온 상태.\
> MDN의 표현: *"have a consistent history of support in each of the Baseline browsers for at least 2.5 years."*\
> 대상 브라우저는 Safari(iOS·macOS) · Chrome(Android·데스크톱) · Edge(데스크톱) · Firefox(Android·데스크톱)다.

즉 **newly available ≠ 안심하고 써도 된다**. 둘 사이에는 정의상 2.5년의 간격이 있다.

## 그 뒤 무슨 일이 있었나

### 갈래 ① — 브라우저 엔진: "Blink 독점"이라는 상태에 무슨 일이 있었나

원본 04편은 **"주류 엔진은 Blink·WebKit·Gecko 셋뿐"** 이라는 상태에서 끝나고, 그 독점을 걱정하는 서술로 닫는다.\
그 뒤 이 구도를 흔든 사건은 **기술이 아니라 규제와 소송**이었다.

#### iOS에서 WebKit 강제가 (EU 한정으로) 풀렸다 — 2024-03

- **2024년 1월 25일**, Apple이 EU **디지털 시장법(DMA)** 대응 변경을 발표했다.
- 발표문의 표현: *"New frameworks and APIs for alternative browser engines — enabling developers to use browser engines, other than WebKit, for browser apps and apps with in-app browsing experiences."*
- 같은 발표에 **브라우저 선택 화면**도 있다 — *"a new choice screen that will surface when users first open Safari in iOS 17.4 or later. That screen will prompt EU users to choose a default browser from a list of options."*
- 적용 시점: **iOS 17.4 이상**, EU 사용자 대상으로 **2024년 3월**부터.
- 같은 발표문에서 Apple은 비-WebKit 엔진이 *"may negatively affect the user experience, including impacts to system performance and battery life"* 라고도 적었다.

> **범위를 정확히 읽을 것.**\
> 이것은 **EU 안에서, iOS 17.4 이상에서** 열린 것이다.\
> 전 세계 iOS의 정책 변경이 아니다.\
> 그리고 "다른 엔진을 쓸 수 있게 하는 API가 생겼다"는 것과 "**실제로 다른 엔진을 쓰는 iOS 브라우저가 나왔다**"는 서로 다른 사건이다.\
> 후자가 어디까지 진행됐는지는 1차 출처로 확인하지 못해 적지 않는다.

원본 04편이 20여 년 전 사건으로 다룬 **US v. Microsoft**(브라우저 끼워팔기 반독점 소송)와 같은 종류의 일이, 이번에는 규제법(DMA)의 형태로 반복된 셈이다.

#### Chrome은 Google에 남았다 — 2025-09

- **2025년 9월 2일**, 미국 법무부(DOJ)가 *United States v. Google* 검색 반독점 소송의 **구제 조치(remedies) 판결**에 대한 보도자료를 냈다.
- 법원이 명령한 것(보도자료의 표현):
  - *"Google will be barred from entering or maintaining exclusive contracts relating to the distribution of Google Search, Chrome, Google Assistant, and the Gemini app."*
  - 일부 경쟁자에게 **검색 색인·사용자 상호작용 데이터**를 제공할 것.
  - 일부 경쟁자에게 **검색·검색 텍스트 광고 신디케이션** 서비스를 제공할 것.
- **Chrome 매각(divestiture)은 명령되지 않았다.**\
  단 이것은 **보도자료가 말한 것이 아니다** — 보도자료는 매각을 아예 언급하지 않는다.\
  근거는 같은 날짜의 **판결문(Memorandum Opinion)** 이다 — *"Google will not be required to divest Chrome; nor will the court include a contingent divestiture of the Android operating system in the final judgment."*

> 원본 04편의 "Blink 독점 우려" 절과 이어 읽을 자리다.\
> 이 판결은 **엔진 구도를 직접 바꾸지 않았다** — Chrome은 Google의 것이고, Blink도 그대로다.\
> 바뀐 것은 **배포 계약의 독점성**이다.\
> "기본 브라우저·기본 검색 자리를 돈으로 잠글 수 있는가"가 쟁점이었다.

#### 독립 엔진 쪽: 두 개의 시도

| 프로젝트 | 무엇 | 2026-09-20 기준 상태 | 2026-09-20 뒤 — 2026-12-10 기준 상태 |
|----------|------|---------------------|-------------------------------------|
| **Servo** | *"a web browser rendering engine written in Rust, with WebGL and WebGPU support, and adaptable to desktop, mobile, and embedded applications"* | **Linux Foundation Europe** 아래 오픈 거버넌스로 운영, 기술 운영위원회(TSC)가 관리. 활발히 개발 중(월간 개발 보고 게시). | 월간 보고가 이어진다 — 블로그의 가장 최근 글은 2026-11-25 의 *"October in Servo: video captions and inert content"*. |
| **Ladybird** | *"a new browser engine built from scratch. Not a fork. No user monetization."* | 501(c)(3) 비영리 **Ladybird Browser Initiative**가 운영 — 사이트 표기 *"Backed by a 501(c)(3) non-profit"*. 상태 표기 — **"Status: In active development"** · **"Target: Alpha 2026 (Linux & macOS)"** | **알파가 나왔다(2026-11-23)** — 아래 소절. 사이트 첫 화면의 표기는 *"Alpha available now for macOS and Linux."* |

> **여기서 넘겨짚지 말 것.**\
> (2026-09-20 판) Ladybird 사이트가 스스로 적은 상태는 **"알파를 2026년에 목표로 한다"** 까지다 — 정식 브라우저가 나왔다는 뜻이 아니다.\
> Servo 역시 *렌더링 엔진*이고, 그것을 쓰는 상용 브라우저가 주류에 들어갔다는 근거는 확인하지 못했다.\
> 즉 원본 04편의 "주류 엔진 셋" 구도가 2026년 9월 현재 바뀌었다는 것은 **1차 출처로 확인하지 못했다.**\
> 2026-09-20 뒤 — 2026-12-10 에도 이 판단은 그대로다. Ladybird 가 알파를 냈지만, 알파는 아래 발표문과 사이트의 자주 묻는 질문이 말하듯 일상용 브라우저가 아니다.

#### 2026-09-20 뒤 — Ladybird가 알파를 냈다 (2026-11-23)

- **2026년 11월 23일**, Andreas Kling 이 Ladybird 블로그에 알파를 알렸다 — *"Ladybird is now in alpha. You can download it for macOS and Linux."*
- 같은 글이 엔진을 이렇게 적는다 — *"The engine is our own, built from the ground up, and not a fork."*
- 알파의 범위도 같은 글이 직접 적는다 — *"This is an alpha, so some websites won’t work, and it will crash sometimes."* 그리고 보안에 대해서는 *"we make no promises about security today."*
- 배포 방식: *"The alpha is a rolling channel, and we’ll be pushing out automatic updates regularly."*
- 사이트의 자주 묻는 질문은 *"It isn't ready to replace your everyday browser yet"* 라고 적는다.

> 2026-09-20 판이 옮긴 상태 표기 *"Target: Alpha 2026 (Linux & macOS)"* 가 **그 해 안에, 적은 두 플랫폼으로** 이뤄진 것이다.\
> 그러나 "새 독립 엔진으로 만든 브라우저를 **내려받을 수 있게 됐다**"와 "주류 엔진이 넷이 됐다"는 다른 말이다 — 후자를 말할 1차 근거는 없다.

#### 2026-09-20 뒤 — Chrome과 Firefox의 릴리스가 2주 간격이 됐다

2026-09-20 판이 담지 못한 변화가 하나 있다 — 두 브라우저가 **9월 초부터** 정식 버전을 2주마다 내기 시작했다.\
그래서 이 판이 잇는 2026-09-20 ~ 12-10 사이에 두 브라우저가 각각 정식 버전을 여섯 번씩 냈다.

- **Chrome**: Chrome for Developers 블로그(2026-09-08)는 Chrome 153 을 새 주기의 첫 릴리스로 적는다 — 같은 글의 이유 하나는 *"shorter release cycles make managing security fixes significantly simpler."*\
  2주 주기를 감당하기 어려운 조직에는 Extended Stable 채널이 남는다 — 같은 글의 표현으로 그 채널은 *"available for customers who cannot accommodate a two-week release cycle."*
- **Firefox**: Mozilla 지원(SUMO) 블로그(2026-08-19)의 표현 — *"Firefox is moving to a two-week release cycle"*, *"The first release on the new cadence is Firefox 155 on September 1, 2026"*.

| 날짜 | Chrome (데스크톱 정식) | Firefox (정식) |
|------|------------------------|----------------|
| 2026-09-22 | **154** | — |
| 2026-09-29 | — | **157** |
| 2026-10-06 | **155** | — |
| 2026-10-13 | — | **158** |
| 2026-10-20 | **156** | — |
| 2026-10-27 | — | **159** |
| 2026-11-03 | **157** | — |
| 2026-11-10 | — | **160** |
| 2026-11-17 | **158** | — |
| 2026-11-24 | — | **161** |
| 2026-12-08 | **159** | **162** |

(Chrome 날짜는 Chrome Releases 블로그의 "Stable Channel Update for Desktop" 글의 날짜, Firefox 날짜는 각 릴리스 노트의 *"first offered to Release channel users on …"* 날짜다.)

이 사이 **평소와 다른 릴리스**가 두 번 있었다.

- **Chrome 157.0.8103.50 (2026-11-09)** — Chrome Releases 블로그의 같은 날 글이 *"Google is aware that an exploit for CVE-2026-125350 exists in the wild."* 라고 적는다. 같은 글의 항목은 *"High CVE-2026-125350: Use after free in XML."* 이다.\
  2026-09-20 ~ 12-10 사이 Chrome Releases 블로그의 글 169개(모든 채널 · 그중 데스크톱 정식 업데이트 16개) 가운데 "in the wild" 를 적은 것은 이 글 하나였다(블로그 피드를 그 기간으로 모두 받아 이 구절로 찾았다).
- **Firefox 158.0.1 · ESR 153.5.1 · ESR 115.43.1 (2026-10-20)**, **Firefox for Android 158.0.2 (2026-10-21)** — 인증서 차단 목록을 담은 비정기 릴리스다. 바로 아래 소절.

#### 2026-09-20 뒤 — 브라우저의 HTTPS 쪽: 평문 HTTP 를 묻기 시작했고, 깨진 인증 기관을 막았다

원본 02편은 SSL→TLS 를, 원본 04편은 브라우저를 다룬다. 이 기간에 둘이 만나는 사건이 두 개 있었다.

**(1) Chrome 154 가 HTTP 접속 전에 묻는 것을 기본으로 켰다 (2026-09-22).**\
Chrome 154 릴리스 노트의 표현 — *"Chrome prompts users by default when they connect to a site over an insecure (`http`) connection."*\
같은 문단은 관리자가 `HttpsOnlyMode` 기업 정책으로 이 기본값을 바꿀 수 있다고 적는다.\
ChromeStatus 항목은 이 기능의 정식 적용을 데스크톱 154 · Android 155 로 적는다.

**(2) eMudhra 의 중간 인증서 개인키 유출 (2026-10).**\
사고 전체(키가 왜 계산 가능했는지, 각 루트 프로그램의 조치 일지)는 [network/99 그 뒤](../network/99-그-뒤.md) 11절이 다룬다. 여기에는 **브라우저 벤더가 자기 이름으로 적은 조치**만 옮긴다.

- **Chrome** — Google 의 Chrome Security 글(2026-10-20, 2026-11-04 갱신)은 보고를 *"On Saturday, October 17, 2026, at 18:05 UTC"* 에 받았다고 적고, 같은 날 19:45 UTC 에 *"landed a CRLSet update blocking the Subject Public Key Info (SPKI) hashes of the affected intermediate CAs."*\
  CRLSet 을 받지 않는 Chrome Root Store 사용처를 위해 루트도 뺐다 — *"we have also removed emSign ECC Root CA - G3 (the root certificate that signed the compromised CA certificates) from the Chrome Root Store."*\
  수는 원문대로 적으면 이렇다 — 보고된 키 유출은 *"eight eMudhra subordinate Certification Authority (CA) certificates"* 이고, 피해 범위를 말하는 문장만 *"these six intermediate CAs"* 라고 쓴다. 그 문장은 이 여섯으로 이어지는 TLS 인증서가 차단 전에 CT 에 기록된 것이 없어서 *"no fraudulent certificates issued by these CAs could have been used against CT-enforcing clients."* 라고 적는다. 여섯이 여덟 가운데 어느 것인지는 이 글에 설명이 없다(network 11절이 옮긴 Mozilla 의 사고 기록은 8개 가운데 6개가 TLS용, 2개가 코드 서명용이라고 적는다).
- **Chrome, 2026-11-04 갱신** — 같은 글 머리의 *"Update (November 4, 2026)"* 은 다른 eMudhra 루트로 조치를 넓혔다. **emSign Root CA - G1** 으로 이어지는 TLS 서버 인증서 가운데 가장 이른 SCT 가 2026-11-16 23:59:59 UTC 뒤인 것은 *"will no longer be trusted by default in Chrome 153 and higher."* 그 시각 이전의 SCT 를 가진 인증서는 *"will be unaffected by this change."*
- **Firefox** — Firefox 158.0.1 릴리스 노트(2026-10-20) — *"Mozilla blocked compromised eMudhra intermediate certificates via OneCRL on October 17th. The blocks were distributed to clients via Remote Settings the same day."*\
  그 릴리스가 따로 나온 이유도 같은 문단에 있다 — *"ensuring clients will block the compromised certificates even if RemoteSettings is disabled by policy or otherwise unavailable in the user's network environment."*\
  보안 권고 MFSA 2026-111(Firefox 158.0.1) · 2026-112(ESR 153.5.1) · 2026-113(ESR 115.43.1) · 2026-116(Firefox for Android 158.0.2)이 같은 항목을 **CVE-2026-113470**(영향도 high)으로 적는다.

> **두 브라우저가 쓴 수단은 같은 모양이다** — 평소에는 브라우저가 따로 받아 오는 **차단 목록**(Chrome 의 CRLSet, Firefox 의 OneCRL)으로 막고, 그 길이 막힌 곳까지 닿도록 **루트를 빼거나(Chrome)**, **차단 목록을 브라우저 본체에 넣은 릴리스를 내는(Firefox)** 것.

#### 점유율 수치를 싣지 않은 이유

원본 04편은 "Blink 계열이 시장의 70% 이상"이라는 수치를 쓴다.\
이 문서는 **2026년 시점의 갱신 수치를 싣지 않았다.**\
브라우저 점유율은 **누가·언제·무엇을 표본으로 쟀는지**에 따라 값이 크게 달라지는데(페이지뷰 기준인지 기기 기준인지, 어느 지역인지, 봇을 걸렀는지), 측정 조건까지 함께 확인할 수 있는 1차 수치를 확보하지 못했기 때문이다.

### 갈래 ② — HTML·CSS 명세: "언제부터 써도 되나"를 말하는 방법이 생겼다

원본 03편은 기능이 **"주요 브라우저 전반으로 퍼져 실무 사용이 가능해졌다"** 같은 표현으로 채택 시점을 적는다.\
그 판정을 **공용 이름**으로 부르는 장치가 원본이 멈춘 뒤 자리를 잡았다 — **Baseline** 과 **Interop** 이다.

#### Interop — 네 벤더가 매년 합의해 같은 목표를 고치는 프로젝트

- **Interop 2026** 은 2026년 2월 12일에 발표됐고, **Apple·Google·Igalia·Microsoft·Mozilla** 가 함께 운영한다.
- 규모: WebKit 발표문 기준 **20개 focus area**(신규 15개 + Interop 2025에서 이어진 5개). web.dev 발표문은 같은 목록을 항목별로 나열한다.
- 판정 방식(WebKit 발표문의 표현): 각 기능은 *"judged on whether or not it fully aligns with its official web standard"* 이고, 측정은 **Web Platform Tests** — *"automated tests that check whether browsers conform to web standards"* 로 한다.

> **점수를 읽을 때의 조건.**\
> Interop 점수는 **"표준 테스트를 몇 % 통과했나"** 이지, 사용자 점유율도 성능도 아니다.\
> 예컨대 발표문은 뷰 전환에 대해 Safari가 *"99.2%"*, **전체 상호운용 점수는 90.8%** 라고 적는다 — 한 브라우저의 통과율과 전체 점수는 다른 값이다.

> 원본 04편이 다룬 **Acid2(2005)·Acid3(2008)** 의 후예에 해당하는 장치다.\
> 다만 Acid 테스트가 *외부에서 벤더를 압박하는* 시험이었다면, Interop은 **벤더들이 스스로 목표를 골라 합의하고 그 통과율을 공개**한다는 점이 다르다.

#### 그 사이 실제로 선을 넘은 것들

아래 날짜는 **웹 기능 상태 데이터(webstatus.dev / MDN)** 가 기록한 값이다.\
"Baseline 대상 브라우저 전부에서 동작하기 시작한 날(newly)"과 "그 상태가 2.5년 이어져 안정으로 분류된 날(widely)"을 나눠 적었다.

| 기능 | Baseline 상태 (2026-09-20 기준) | newly 진입 | widely 진입 | 2026-09-20 뒤 — 2026-12-10 기준 |
|------|-------------------------------|-----------|-----------|--------------------------------|
| 컨테이너 쿼리 | **widely** | 2023-02-14 | 2025-08-14 | 그대로 |
| `subgrid` | **widely** | 2023-09-15 | 2026-03-15 | 그대로 |
| `:has()` | **widely** | 2023-12-19 | 2026-06-19 | 그대로 |
| CSS 중첩(nesting) | **widely** | 2023-12-11 | 2026-06-11 | 그대로 |
| `popover` 속성 | **newly** (Baseline 2024) | 2024-04 | 아직 | **두 출처가 갈린다** — MDN 페이지는 **widely**(newly 2024-04-16 · widely 2026-10-16), webstatus.dev 는 **newly**(newly 2025-01-27 — iOS Safari 18.3 을 마지막 합류로 셈). 아래 읽는 법 참고 |
| `@scope` | **newly** (Baseline 2026) | 2026-03 | 아직 | 그대로(webstatus.dev 의 newly 날짜는 2026-03-24, Safari 26.4) |
| 뷰 전환(View Transitions) | **newly** | 2025-10-14 | 아직 | 그대로. 단 **문서 간(cross-document) 뷰 전환**은 따로 **limited**(Firefox 구현 기록 없음). 「정정(2026-12-10)」 문서 간 뷰 전환도 **newly(2026-12-08)** 다 — 데이터는 Firefox 162(2026-12-08)를 마지막 합류로 센다(2026-12-10 에 읽은 값은 limited 였고, 데이터가 그 뒤 고쳐졌다 — 표 아래 괄호). (출처: [webstatus.dev — cross-document-view-transitions](https://api.webstatus.dev/v1/features/cross-document-view-transitions), 1차) |
| 앵커 포지셔닝 | **limited** | 아직 | 아직 | 여전히 **limited** — 아래 읽는 법 참고. 「정정(2026-12-10)」 **newly(2026-12-08)** — 데이터는 Firefox 162(2026-12-08)를 마지막 합류로 센다(2026-12-10 에 읽은 값은 limited 였고, 데이터가 그 뒤 고쳐졌다 — 표 아래 괄호). (출처: [webstatus.dev — anchor-positioning](https://api.webstatus.dev/v1/features/anchor-positioning), 1차) |
| 스크롤 연동 애니메이션 | **limited** | 아직 | 아직 | **newly(2026-10-27)** — Firefox 159 가 마지막으로 합류 |
| *(2026-12-10 에 더한 줄)* Navigation API | — | — | — | **newly(2026-01-13)** — Safari 26.2(2025-12-12) · Firefox 147(2026-01-13). 2026-09-20 판은 이 줄을 「아직 안 끝난 것」에만 두었다 |
| *(〃)* 컨테이너 **스타일** 쿼리 | — | — | — | **newly(2026-05-19)** — Firefox 151 이 마지막으로 합류 |
| *(〃)* Wasm JSPI | — | — | — | **newly(2026-09-14)** — Safari 27 이 마지막으로 합류 |
| *(〃)* 스코프 있는 커스텀 엘리먼트 레지스트리 | — | — | — | **newly(2026-10-27)** — Firefox 159 가 마지막으로 합류 |
| *(〃)* 미디어 요소 의사 클래스(Media element pseudo-classes) | — | — | — | **newly(2026-11-19)** — Chrome 158(2026-11-17) · Edge 158(2026-11-19) |
| *(〃)* CSS Typed OM | — | — | — | **newly(2026-11-24)** — Firefox 161 이 마지막으로 합류 |

(2026-12-10 열은 webstatus.dev API 의 각 기능 항목을 그날 다시 열어 읽은 값이다. 2026-09-20 ~ 12-10 사이에 newly 가 된 기능을 API 의 `baseline_date:2026-09-21..2026-12-10` 질의로 찾으면 6개가 나오고, 그중 이 편의 줄기에 닿는 넷(스크롤 연동 애니메이션 · 스코프 있는 레지스트리 · 미디어 의사 클래스 · CSS Typed OM)을 표에 넣었다. 나머지 둘은 *Numeric factory functions*(2026-11-24) 와 WebGL 확장 *EXT_texture_norm16*(2026-10-27) 이다.)\
(「정정(2026-12-10)」 같은 질의가 2026-12-11 에는 **12개**를 낸다. 웹 기능 데이터 패키지 web-features 는 3.49.0(2026-12-03 게시)까지 이 기간의 newly 를 위의 6개로 적었고, 3.50.0(2026-12-10T17:47Z 게시)에서 2026-12-08 을 newly 날짜로 하는 여섯을 더했다 — `anchor-positioning` · `cross-document-view-transitions`(둘 다 위 표) · `background-clip-border-area` · `blocking-render` · `import-maps-multiple` · `link-rel-expect`. 그래서 2026-12-10 에 읽은 6개는 그날 데이터 그대로였지만, 지금의 데이터로 세면 그 기간은 2026-12-08 에 이미 12개다. (출처: [webstatus.dev — `baseline_date:2026-09-21..2026-12-10` 질의](https://api.webstatus.dev/v1/features?q=baseline_date:2026-09-21..2026-12-10), 1차 · [npm 레지스트리 — web-features](https://registry.npmjs.org/web-features)의 3.49.0 · 3.50.0 판과 게시 시각, 1차))\
(같은 기간 **widely** 가 된 기능은 webstatus.dev 의 `baseline_status:widely` 질의 결과 660건을 widely 날짜로 걸러 보면 10건이다 — `paint-order`(2026-09-22) · `align-content` 의 블록 레이아웃 지원 · `Intl.Segmenter` · `transform-box`(셋 다 2026-10-16) · `AbortSignal.timeout()`(2026-10-18) · `light-dark()` · `text-wrap: balance`(둘 다 2026-11-13) · `zoom`(2026-11-14) · `round()`/`mod()`/`rem()` · `:state()`(둘 다 2026-11-17). 모두 newly 가 2024-03 ~ 2024-05 였던 것들이다 — newly 에서 2.5년이 지나 widely 가 되는 규칙 그대로다. 위 `popover` 의 MDN widely 날짜 2026-10-16 도 같은 날 widely 가 된 셋과 날짜가 같다.)

읽는 법을 하나씩 붙이면 이렇다.

- **컨테이너 쿼리** — 원본 03편이 *"2023년에 주요 브라우저 전반으로 퍼져 실무 사용이 가능해졌다"* 고 적은 그 기능이다.\
  데이터상 **Baseline newly가 2023-02-14**(Firefox 110이 마지막으로 합류)이고, **widely로 분류된 것은 2025-08-14** 이다.\
  원문의 서술은 **newly 시점**을 가리킨 것이었다.
- **뷰 전환** — 구현은 Chrome 111(2023-03-07)이 먼저였지만, **Firefox 144(2025-10-14)** 가 붙으면서 비로소 Baseline newly가 됐다.\
  Chrome 구현과 Baseline 진입 사이에 **2년 7개월**이 있었다.
- **앵커 포지셔닝 · 스크롤 연동 애니메이션** — 둘 다 **아직 limited** 다.\
  스크롤 연동 애니메이션은 Chrome 115(2023-07)·Safari 26(2025-09)에 들어갔지만 Baseline 대상 브라우저 전부를 채우지 못했다.
- **2026-09-20 뒤 — 스크롤 연동 애니메이션** — **Firefox 159(2026-10-27)** 릴리스 노트가 *"Firefox now supports scroll-driven animations"* 라고 적고, `animation-timeline` · `scroll-timeline` · `view-timeline` · `animation-range` 속성과 `ScrollTimeline` · `ViewTimeline` 인터페이스를 든다. 그날로 Baseline newly 가 됐다.\
  Chrome 115(2023-07-18) 구현과 newly 사이가 **3년 3개월**이다 — 뷰 전환의 2년 7개월보다 길다.
- **2026-09-20 뒤 — 앵커 포지셔닝** — 여전히 **limited** 지만, 두 1차 출처가 어긋난다.\
  Firefox 147 릴리스 노트(2026-01-13)는 *"Support for CSS anchor positioning was added, enabling tethering elements."* 라고 적는데, webstatus.dev 의 `anchor-positioning` 항목에는 2026-12-10 에도 Firefox 구현 기록이 없다.\
  같은 항목의 Chrome 날짜는 **Chrome 157(2026-11-03)** 로 적혀 있다 — Chrome 157 의 ChromeStatus 항목 하나는 CSS 작업 그룹이 `anchors-valid` → `anchor-valid` 처럼 이름을 바꾸기로 해서 *"to maintain baseline status for anchor positioning, Chrome needs to ship the new names."* 라고 적는다.\
  즉 이 기능의 경계가 명세 쪽에서 아직 움직이고 있다. 데이터가 Firefox 를 왜 빼는지는 이 문서가 확인하지 못했다.\
  「정정(2026-12-10)」 2026-12-10 에 읽은 데이터는 그랬지만, 데이터는 그 뒤 고쳐져 이 항목에 Firefox 162(2026-12-08)를 기록하고 **newly(2026-12-08)** 로 적는다 — 2026-12-10 에는 앵커 포지셔닝이 이미 limited 가 아니었던 셈이다. 두 출처의 어긋남은 남는다 — 릴리스 노트는 147(2026-01-13)에 지원을 적고 데이터는 162 를 세며, 162 릴리스 노트에는 앵커 포지셔닝을 적은 줄이 없다. 데이터가 왜 147 이 아니라 162 를 세는지는 이 문서가 확인하지 못했다. (출처: [webstatus.dev — anchor-positioning](https://api.webstatus.dev/v1/features/anchor-positioning), 1차 · [Firefox 162.0 릴리스 노트](https://www.firefox.com/en-US/firefox/162.0/releasenotes/), 1차)
- **2026-09-20 뒤 — `popover`** — 2026-09-20 판은 MDN 페이지의 "Baseline 2024 / newly" 를 옮겼다.\
  2026-12-10 에 MDN 페이지는 **widely**(widely 날짜 2026-10-16 · newly 날짜 2024-04-16)로 바뀌었다. 반면 webstatus.dev 는 iOS Safari 18.3(2025-01-27)을 마지막 합류로 셈해 **newly(2025-01-27)** 로 적는다 — MDN 페이지 데이터 안에서도 같은 기능의 web-features 쪽 값은 newly 2025-01-27 이다.\
  어느 쪽 기준으로 읽느냐에 따라 "이제 widely" 와 "아직 newly" 가 갈린다 — 이 문서는 둘을 다 적고 고르지 않는다.

> **"Chrome에 들어갔다"를 "쓸 수 있다"로 읽지 말 것.**\
> 위 표에서 한 기능이 Chrome에 들어간 날과 Baseline newly가 된 날은 대부분 다르고, 뷰 전환처럼 2년 넘게 벌어지기도 한다.\
> 원본 04편이 걱정한 *"Chrome에서만 도는 웹"* 과 정확히 같은 문제이고, Baseline은 그 차이를 **이름 붙여 드러내려고** 만들어진 장치다.

#### 2026-09-20 뒤 — Interop 2026 의 진행, 그리고 Interop 2027 은 아직 발표 전

- **Interop 2026 의 점수.** Interop 프로젝트의 대시보드 데이터 파일(`interop-2026-stable-v2.csv`, 정식 버전 브라우저 기준)에는 focus area 마다 0~1000 의 값이 날짜별로 적혀 있다.\
  그중 브라우저 이름 대신 `interop` 이 붙은 열의 값을 2026-09-20 행과 2026-12-09 행(파일의 마지막 행)에서 옮기면 이렇다.

| focus area | 2026-09-20 | 2026-12-09 | 그 사이 있었던 일(위 표) |
|------------|-----------|-----------|--------------------------|
| scroll-driven-animations | 92 | 962 | Firefox 159 구현 |
| scoped-custom-element-registries | 19 | 928 | Firefox 159 구현 |
| media-pseudo-classes | 0 | 920 | Chrome 158 구현 |
| jspi-for-wasm | 666 | 1000 | — (newly 2026-09-14 는 이 기간 앞) |
| view-transitions | 784 | 977 | — · 「정정(2026-12-10)」 위 표의 정정대로 데이터는 문서 간 뷰 전환에 Firefox 162(2026-12-08)를 이 기간 안의 합류로 센다 — 이 focus area 가 문서 간 쪽을 담는지와 2026-12-09 값이 그것을 반영했는지는 확인하지 못했다 |
| anchor-positioning | 971 | 994 | — · 「정정(2026-12-10)」 위 표의 정정대로 데이터는 Firefox 162(2026-12-08)를 이 기간 안의 합류로 센다 — 2026-12-09 값이 그것을 반영했는지는 확인하지 못했다 |
| indexeddb | 39 | 39 | 그대로 |
| attr | 136 | 135 | 거의 그대로 |

> 이 값은 **데이터 파일의 숫자를 그대로 옮긴 것**이고, 대시보드 화면이 보여 주는 백분율 · 전체 점수와 같은 계산인지는 화면을 그려 보지 못해 확인하지 못했다. 그래서 여기서는 전체 점수를 적지 않는다.\
> 그리고 이 값은 2026-09-20 판 머리의 주의 그대로 **테스트 통과의 정도**다 — "쓸 수 있다"와 같은 말이 아니다.

- **Interop 2027.** 2026-12-10 기준 **아직 발표되지 않았다** — 그날 연 Interop 저장소의 첫 README 는 여전히 *"Please see the Interop 2026 Dashboard"* 로 Interop 2026 을 지금의 회차로 가리킨다. 같은 저장소의 `2027/README.md` 는 제안 접수가 *"ended on September 23rd, 2026"* 이라고 적는다.\
  남은 일정은 저장소 안의 두 문서가 다르게 적는다 — `2027/README.md` 는 제안 선정을 *"Before December 17th 2026"*, 범위 공개를 *"the first half of February, 2027"* 로, `2027/selection-process.md` 는 선정을 *"Before December 10th 2026"*, 범위 공개를 *"February 4th, 2027"*(대시보드 공개는 2027-02-11)로 적는다.

#### 2026-09-20 뒤 — 이 기간의 W3C 권고는 이 편의 줄기 밖이다

W3C 기술 보고서 목록(TR)을 "Standards" 상태로 걸러 318건을 모두 훑으면, 2026-09-20 ~ 12-10 날짜가 붙은 것은 둘이다 — *Securing Verifiable Credentials using JOSE and COSE*(2026-10-13)와 *Payment Method Identifiers*(2026-11-18).\
W3C 뉴스 피드의 같은 기간 글에도 HTML · CSS · 브라우저 API 쪽 권고 발표는 없었다(새로 나온 것은 *Filter Effects Module Level 2* · *Pointer-driven Animations Module Level 1* · *Animation Triggers* 같은 **첫 공개 작업 초안**과, *SVG 2* 의 갱신된 후보 권고다).\
둘 다 이 편이 따라가는 줄기(브라우저 엔진 · HTML/CSS · 플랫폼 API)가 아니어서 더 다루지 않는다.

### 갈래 ③ — 웹 플랫폼 API: WebGPU가 3년 걸려 다른 엔진에 닿았다

#### WebGPU — 원본이 "정식 탑재"라고 적고 멈춘 자리의 그 뒤

원본 05편은 *"2023년 5월 2일 Chrome 113에 WebGPU가 정식 탑재됐다"* 로 끝난다.\
나머지 두 엔진이 따라온 것은 그로부터 2년 뒤다.

| 엔진 | 언제 | 출처의 표현 |
|------|------|------------|
| Gecko (Firefox 141) | **2025-07-22** | *"Enabled the WebGPU API (spec; MDN) on Windows."* — **Windows 한정** |
| WebKit (Safari 26.0) | **2025-09-15** | *"WebKit for Safari 26.0 adds support for WebGPU."* |

- 2026-09-20 기준 웹 기능 상태 데이터의 WebGPU Baseline 분류는 여전히 **limited** 다.
- WebKit 발표문은 WebGPU가 WebGL과 달리 **컴퓨트 셰이더**를 더한다고 적는다 — *"it adds compute shaders, which allow general purpose computations on the GPU, something not previously possible with WebGL."* 원본 05편이 적은 설명과 같은 내용이다.

> **"이제 모든 브라우저에서 WebGPU를 쓴다"로 읽으면 안 된다.**\
> Firefox 쪽 1차 출처가 스스로 **"on Windows"** 라고 범위를 적고 있고, Baseline 분류도 limited 다.\
> 「정정(2026-12-10)」 — 이 문장은 2026-09-20 에 이미 낡아 있었다. **Firefox 147(2026-01-13)** 릴리스 노트가 *"WebGPU support is now enabled for devices with Apple Silicon processors on all supported macOS versions."* 라고 적는다. 그래서 2026-09-20 의 Firefox 범위는 "Windows 한정"이 아니라 **Windows + Apple Silicon macOS** 였다(Firefox 148 은 *"Service worker support for WebGPU has been added"* 라고 적는다). "모든 브라우저에서 쓴다"로 읽으면 안 된다는 결론은 그대로다 — Baseline 분류가 여전히 limited 이기 때문이다.

#### 2026-09-20 뒤 — WebGPU 는 여전히 limited

- 2026-12-10 에 webstatus.dev 의 `webgpu` 항목은 여전히 **limited** 이고, Firefox 구현 기록이 없다.
- 2026-09-20 ~ 12-10 사이 Firefox 정식 릴리스 157 ~ 162 의 릴리스 노트에는 WebGPU 를 새 플랫폼으로 넓혔다는 줄이 없다(여섯 노트에서 "WebGPU" 를 찾았다).
- Chrome 쪽에서 이 기간 WebGPU 항목은 셰이더 기능 단위다 — ChromeStatus 의 Chrome 156 *"WebGPU: WGSL Fragment Depth"*, Chrome 157 *"WebGPU: atomic-vec2u-min-max"*.

#### WebAssembly 3.0 — 가비지 컬렉션과 64비트가 들어왔다 (2025-09-17)

원본 05편의 WebAssembly는 *"거의 네이티브 속도"* 와 **2017년 4개 브라우저 합의**까지를 다룬다.

- **2025년 9월 17일**, WebAssembly 측이 **Wasm 3.0** 을 발표했다 — *"Today, we are happy to announce the release of Wasm 3.0 as the new “live” standard."*
- 발표문이 이름을 든 주요 변경:
  - **64비트 주소 공간** — *"Memories and tables can now be declared to use `i64` as their address type instead of just `i32`."*
  - **가비지 컬렉션** — *"Wasm also adds support for a new (and separate) form of storage that is automatically managed by the Wasm runtime via a garbage collector."*
  - **타입 있는 참조**, **꼬리 호출(tail calls)**, **네이티브 예외 처리**, **다중 메모리**, **완화된 벡터 명령**, **결정론적 프로파일**.

> **GC가 들어온 것이 왜 큰가.**\
> 원본 05편은 WebAssembly를 "C/C++·Rust 같은 네이티브 코드를 브라우저로"라고 설명한다.\
> 그 언어들은 **자기 메모리를 직접 관리**해서 Wasm에 얹기 쉬웠다.\
> Wasm 자체에 GC가 생겼다 — 출처의 표현은 *"automatically managed by the Wasm runtime via a garbage collector"* 다.\
> 그 효과를 발표문은 이렇게 적는다 — *"With these new features, Wasm has much better support for compiling high-level programming languages."*\
> 그리고 실제로 그 길을 탄 언어들을 이름으로 든다 — *"we have seen various new languages popping up to target Wasm, such as Java, OCaml, Scala, Kotlin, Scheme, or Dart, all of which use the new GC feature."*

#### 2026-09-20 뒤 — WebAssembly: 이 기간에 공식 발표는 없었고, JSPI 가 Baseline 에 들었다

- webassembly.org 의 뉴스 목록에서 가장 최근 글은 2026-01-21 의 *"The States of WebAssembly"* 다 — 2026-09-20 ~ 12-10 사이 글은 없다.
- 2026-09-20 판이 「아직 안 끝난 것」에 둔 **JSPI**(JavaScript Promise Integration)는 **Safari 27.0** 이 합류하면서 webstatus.dev 에서 **newly(2026-09-14)** 가 됐다. WebKit 블로그의 Safari 27.0 글(2026-09-17)의 표현 — *"Safari 27.0 adds support for WebAssembly JavaScript Promise Integration (JSPI)."*\
  같은 글은 JSPI 를 이렇게 설명한다 — *"JSPI lets synchronous-looking WebAssembly code suspend and wait for JavaScript Promises"*.\
  날짜가 2026-09-20 보다 앞이지만 2026-09-20 판이 담지 못했으므로 여기 적는다.

#### 서드파티 쿠키 — 폐지 계획이 철회됐고, Privacy Sandbox 대부분이 정리됐다

원본에는 이 줄기가 없다.\
그러나 05편이 다루는 **브라우저 저장소·권한 모델**의 연장선이고, 원래 예고됐던 방향이 뒤집힌 항목이라 적는다.

- **2025년 4월 22일**, Google Privacy Sandbox 담당 부사장 Anthony Chavez가 Chrome의 서드파티 쿠키에 대해 *"maintain our current approach to offering users third-party cookie choice in Chrome"* 라고 밝혔다 — **별도의 선택 프롬프트를 도입하지 않는다**는 결정이다.
- **2025년 10월 17일**, 같은 저자가 Privacy Sandbox 기술들의 정리를 발표했다.
  - **유지**: CHIPS · FedCM · Private State Tokens · (웹 표준 협업을 통한) 어트리뷰션 표준.
  - **중단**: Attribution Reporting API · IP Protection · On-Device Personalization · Private Aggregation · Shared Storage · Protected Audience · Protected App Signals · Related Website Sets · SelectURL · SDK Runtime · **Topics**.

> **"쿠키가 사라진다"는 오래된 예고가 어떻게 됐는지가 이 항목의 요점이다.**\
> 2026년 9월 기준, Chrome에서 **서드파티 쿠키는 기본으로 막히지 않았고**, 그것을 대신하려던 API들 상당수가 **중단**됐다.\
> 다만 이것은 **Chrome의 정책**이다 — 다른 브라우저의 서드파티 쿠키 정책은 이 출처가 말하는 범위 밖이다.

#### 2026-09-20 뒤 — 중단된 API 의 뒷정리가 Chrome 에서 이어졌다

- ChromeStatus 의 Chrome 156(정식 2026-10-20) 목록은 **"Remove FencedFrame element and window.fence APIs"** 를 *Deprecated* 칸에 둔다.
- 같은 항목이 이유를 적는다 — fenced frame 은 `runAdAuction` 과 `selectURL` 이 돌려준 값으로만 이동(navigate)할 수 있는데, 그 API 들이 (Protected Audience · Shared Storage 쪽 결정에 따라) *"being deprecated and removed in M152"* 이므로 fenced frame 도 더는 쓰일 길이 없다는 것이다.
- 단계도 같은 항목에 있다 — M156 에서 fenced frame 요소와 `window.fence` API 를 아무 일도 하지 않는 빈 껍데기(stub)로 바꾸고, M157 부터 요소 자체를 단계적으로 빼는 계획이다.
- 같은 줄기의 다른 쪽 — Chrome 157(정식 2026-11-03)의 ChromeStatus 항목 *"Global Privacy Control in Chrome"* 은 사용자가 켜면 Chrome 이 요청에 `Sec-GPC: 1` 헤더를 붙이고 스크립트에 `navigator.globalPrivacyControl = true` 를 보여 준다고 적는다. 설정의 목적은 *"send an opt-out request to websites regarding the use of their data."* 이고, 명세 링크는 W3C 의 GPC(`w3.org/TR/gpc`)다. 쿠키를 막는 기능이 아니라 **거부 의사를 알리는 신호**다.
- 2025-10-17 발표가 "중단"으로 적은 Protected Audience · Shared Storage · SelectURL 이 **실제 코드에서 빠지는 과정**이 이것이다. 2026-12-10 기준 Privacy Sandbox 블로그에 새 정책 발표가 있었는지는 확인하지 못했다(블로그 목록 페이지가 글 목록을 보여 주지 않았다).

### 갈래 ④ — 렌더링·아키텍처: 진자의 "현재 위치"가 어디로 갔나

원본 06편은 엣지·서버 컴포넌트·아일랜드를 **"진자의 현재 위치(2020~)"** 로 적고, *"오늘의 정답은 한 점이 아니라 페이지·조각마다 렌더링 모드를 고르는 능력 그 자체"* 라고 닫는다.

#### 서버 컴포넌트가 정식이 됐다 (2024-12-05)

- **React 19** 가 2024년 12월 5일 안정 버전으로 공개됐다.
- 발표문의 표현: *"React 19 includes all of the React Server Components features included from the Canary channel."*
- 다만 같은 글이 단서를 단다 — *"the underlying APIs used to implement a React Server Components bundler or framework do not follow semver and may break between minors in React 19.x."*

> **"정식"의 범위를 정확히.**\
> 애플리케이션이 쓰는 **서버 컴포넌트 기능**은 안정이지만, **그것을 구현하는 번들러·프레임워크용 하위 API는 semver를 따르지 않는다**고 출처가 직접 적는다.\
> 이 구분을 뭉개면 "RSC는 이제 다 안정됐다"가 된다.

#### 페이지 사이의 전환이 브라우저 기능이 됐다

원본 06편이 SPA를 택하는 이유로 든 것 중 하나가 **"페이지 전환이 매끄럽다"** 였다.\
그 이유의 일부가 브라우저 표준으로 들어왔다.

- **뷰 전환 API**를 MDN은 이렇게 적는다 — *"This includes animating between DOM states in a single-page app (SPA), and animating the navigation between documents in a multi-page app (MPA)."*
- 문서 간 전환은 `@view-transition` CSS at-rule로 문서를 **opt-in** 시키고, `PageRevealEvent`·`PageSwapEvent` 로 전환을 다룬다.
- Baseline 상태: **newly available(2025-10-14~)**.
- 2026-09-20 뒤 — 2026-12-10 에도 newly 다. 다만 webstatus.dev 는 **문서 간 뷰 전환**(`cross-document-view-transitions`)을 따로 세고, 그쪽은 **limited** 다 — Chrome 126(2024-06-11) · Safari 18.2(2024-12-11) 구현만 있고 Firefox 기록이 없다. 원본 06편의 "페이지 전환" 이유에 닿는 것은 바로 이 문서 간 쪽이다.\
  「정정(2026-12-10)」 2026-12-10 에 읽은 데이터는 그랬지만, 데이터는 그 뒤 고쳐져 이 항목에 Firefox 162(2026-12-08)를 기록하고 **newly(2026-12-08)** 로 적는다 — 2026-12-10 에는 문서 간 뷰 전환도 이미 limited 가 아니었던 셈이다. Firefox 162 릴리스 노트에는 이 기능을 적은 줄이 없다 — 여기 적은 것은 데이터가 162 를 센다는 것까지다. (출처: [webstatus.dev — cross-document-view-transitions](https://api.webstatus.dev/v1/features/cross-document-view-transitions), 1차 · [Firefox 162.0 릴리스 노트](https://www.firefox.com/en-US/firefox/162.0/releasenotes/), 1차)
- 그리고 뷰 전환은 **Interop 2026의 focus area로 계속 올라 있다** — WebKit 발표문은 그 이유를 수치로 적는다: *"While Safari finished Interop 2025 with a score of 99.2% for view transitions, the overall interoperability score is at 90.8%"*.

> 이것은 **"SPA가 필요 없어졌다"는 뜻이 아니다.**\
> 전환 애니메이션이라는 **한 가지 이유**가 MPA에서도 가능해졌다는 것까지가 출처가 말하는 범위다.

#### 미리 읽어 두기(prerender)는 아직 한쪽 엔진에만 있다

- **Speculation Rules**(`<script type="speculationrules">` 로 다음에 갈 페이지를 미리 가져오거나 렌더해 두는 기능)는 Chrome/Edge 109(2023-01)에 들어갔다.
- 2026-09-20 기준 Baseline 분류는 **limited** 이고, 데이터에 Firefox·Safari 구현 기록이 없다.
- 2026-09-20 뒤 — 2026-12-10 에도 그대로다(webstatus.dev `speculation-rules`: limited, Chrome·Edge 109 만). Chrome 안에서는 기능이 넓어졌다 — Chrome 159(2026-12-08)의 ChromeStatus 항목 *"Prerendering cross-origin iframes"* 는 최상위 문서의 응답 헤더 `Supports-Loading-Mode: prerender-cross-origin-frames` 로 opt-in 하면 미리 렌더할 때 다른 출처의 iframe 까지 함께 렌더한다고 적는다. 기본 동작은 그대로 *"navigational prerendering delays the loading of all cross-origin iframes until the referring page activates the prerendered page."*

> 프레임워크 쪽 변화(번들러·메타프레임워크)는 이 저장소의 **`js` 주제**가 다루는 범위여서 여기서는 다루지 않는다.

### 2026-12-10 뒤 — 2026-12-22 까지: Safari 27.3 이 Baseline 을 한꺼번에 움직였다

여기부터가 2026-12-22 판에서 이은 부분이다.\
열이틀 사이에 이 편의 갈래 넷에 닿은 일은 대부분 **Safari 27.3 하나**에서 나왔다. Chrome 과 Firefox 는 새 정식 메이저를 내지 않았다.

#### 2026-12-10 뒤 — Safari 27.3 (2026-12-14): 하루에 Baseline newly 24건

WebKit 블로그의 「WebKit Features for Safari 27.3」(2026-12-14)은 첫 문단에서 이 판의 규모를 "90 new features and 435 bug fixes in all" 이라 적는다.\
webstatus.dev 에서 `baseline_date:2026-12-11..2026-12-22` 로 물으면 **24건이 나오고, 24건 모두 newly 날짜가 2026-12-14** 다 — 그날 Safari 27.3 이 마지막으로 합류한 기능들이다(항목을 열어 Safari 27.3 의 구현 날짜를 직접 본 것은 `wasm-memory64` · `wasm-multi-memory` · `wasm-simd-relaxed` · `attr` · `popover-hint` · `gpc` · `temporal` 일곱이다).

그중 이 편의 줄기에 닿는 것만 옮긴다.

- **갈래 ③ · WebAssembly 3.0 의 기능** — `wasm-memory64`(64비트 주소 공간) · `wasm-multi-memory`(다중 메모리) · `wasm-simd-relaxed`(완화된 벡터 명령)가 newly(2026-12-14)가 됐다. 셋 다 위 「WebAssembly 3.0」 절의 발표문이 이름을 든 변경이다. WebKit 글의 표현은 "Safari 27.3 adds support for relaxed SIMD instructions and Memory64 in WebAssembly." 이고, Memory64 에는 대가를 함께 적는다 — "comes at a performance cost relative to 32-bit memories".
- **갈래 ② · Interop 2026 의 focus area** — `attr`(CSS `attr()`)이 newly(2026-12-14)가 됐다. 위 Interop 표에서 2026-12-09 값이 135 였던 그 focus area 다 — 데이터는 Firefox 155 · Chrome 133 · Safari 27.3 을 구현 날짜로 적는다.
- **갈래 ③ · 쿠키 뒷정리의 줄기** — `gpc`(Global Privacy Control)가 newly(2026-12-14)다. WebKit 글은 "Safari 27.3 adds an advanced user setting to enable Global Privacy Control." 이라 적는다. ⚠️ 위 「중단된 API 의 뒷정리」 절은 ChromeStatus 를 따라 GPC 를 Chrome 157 항목으로 적었는데, webstatus.dev 의 `gpc` 항목은 Chrome 의 구현을 159(2026-12-08)로 적는다 — 두 1차 출처의 버전이 다르고, 이 문서는 맞추는 설명을 찾지 못했다.
- `popover-hint`(`popover="hint"`)와 `dialog-closedby` 도 같은 날 newly 다 — 위 「popover」 줄의 이웃 기능이다.

⚠️ **WebGPU 는 그대로 limited 다.** Safari 27.3 글은 WebGPU 에 subgroups 지원 등을 더하고 Web Inspector 의 Canvas 탭을 개선했다고 적지만("WebGPU adds support for subgroups"), webstatus.dev 의 `webgpu` 항목은 그대로 limited 다. Speculation Rules 도 그대로 limited 다(webstatus.dev, 2026-12-22).

#### 2026-12-10 뒤 — Chrome · Firefox 는 수정판만, 독립 엔진 쪽은 Servo 0.9.0

- **Chrome** — chromiumdash 일정표가 Chrome 160 의 정식일을 **2027-01-05** 로 적는다 — 159(2026-12-08) 다음 메이저는 이 열이틀에 없다. Chrome Releases 블로그의 2026-12-10 \~ 12-22 글(데스크톱 정식 업데이트 12-15 · 12-17 포함)에 "in the wild" 를 적은 글은 없다.
- **Firefox** — 162 의 수정판 162.0.1(2026-12-15) · 162.0.2(2026-12-21)만 나왔다(Mozilla 의 product-details 데이터). 두 노트의 「Fixed」 항목은 시작 지연 · 화면 공유 · 오른쪽에서 왼쪽으로 쓰는 글자 같은 버그 수정이고, 162.0.1 은 "Various security fixes." 한 줄도 적는다.
- **Servo** — 0.9.0 이 2026-12-11 에 나왔다. 글은 "Servo 0.9.0 is out, with 585 commits since 0.8.0!" 로 시작하고, `popover` 속성 지원을 첫 항목으로 든다. Ladybird 는 2026-12-10 뒤 새 글이 없다(뉴스 목록의 맨 위가 2026-11-30 의 「This Month in Ladybird - November 2026」이고, 그 앞이 2026-11-23 의 알파 글이다).

#### 2026-12-10 뒤 — Interop 2027: 선정 기한은 지났지만 발표는 아직이다

`2027/README.md` 가 제안 선정을 "Before December 17th 2026" 로 적었던 그 기한이 지났다.\
그러나 2026-12-22 에 연 Interop 저장소의 첫 README 는 여전히 Interop 2026 을 "the current iteration" 으로 가리키고, 저장소에는 2026-12-09 뒤의 커밋이 없다.\
**선정 결과는 이 문서가 연 곳에서 확인하지 못했다** — 범위 공개는 저장소 문서대로 2027-02 예정이다.

## 원문이 「예정」·「현재 상태」라고 한 것은 어떻게 됐나

원본 6편은 미래를 예고하기보다 **"지금 이런 상태다"** 로 닫는 편이다.\
그 상태 서술이 3년 뒤 어떻게 됐는지를 확인된 것만 적는다.

| 원문의 서술 | 어디 | 그 뒤 | 2026-09-20 뒤 — 2026-12-10 까지 |
|------------|------|-------|-------------------------------|
| 컨테이너 쿼리가 *"2023년에 주요 브라우저 전반으로 퍼져 실무 사용이 가능해졌다"* | 03편 2.8 | 데이터상 그 시점은 **Baseline newly(2023-02-14)** 였고, **widely 분류는 2025-08-14** 에 붙었다. 원문의 판정 자체는 맞았고, 그 뒤 "오래 안정된 기능"으로 한 단계 더 올라갔다. | 바뀐 것 없음. |
| *"오늘날 주류 엔진은 Blink·WebKit·Gecko 셋뿐"*, *"Gecko(Mozilla)의 생존이 웹 생태계 다양성의 마지막 보루"* | 04편 | **셋뿐이라는 상태가 2026-09 기준 바뀌었다는 것은 1차 출처로 확인하지 못했다.** 다만 (가) EU에서 iOS의 WebKit 강제가 풀렸고(2024-03), (나) 미 법원이 Chrome 매각은 명령하지 않되 독점 배포 계약을 금지했으며(2025-09-02), (다) 새 독립 엔진 시도(Servo·Ladybird)가 진행 중이다 — **Ladybird는 2026년 알파를 목표로 한다고 스스로 적는다.** | 여전히 **바뀌었다는 1차 근거는 없다.** (다)의 Ladybird 는 **2026-11-23 알파**를 냈다(macOS · Linux) — 알파는 스스로 일상용이 아니라고 적는다. (가)(나)는 다시 찾아보지 않았다. |
| *"2023년 5월 2일 Chrome 113에 WebGPU가 정식 탑재됐다 … 즉 브라우저가 GPU 컴퓨팅 플랫폼이 된 것이다"* | 05편 3절 | 나머지 두 엔진은 **2년 뒤**에 왔다 — Firefox 141(2025-07-22, **Windows 한정**), Safari 26.0(2025-09-15). Baseline 분류는 2026-09 기준 여전히 **limited**. | 「정정(2026-12-10)」 — Firefox 는 147(2026-01-13)에서 Apple Silicon macOS 로 넓혔으므로 2026-09 의 범위는 "Windows 한정"이 아니었다. 2026-12-10 에도 Baseline 은 **limited**. |
| *"오늘의 정답은 한 점이 아니라 페이지·조각마다 렌더링 모드를 고르는 능력 그 자체"* | 06편 8절 | 그 방향의 대표 구현인 **React Server Components가 React 19(2024-12-05)에서 안정**이 됐다. 단, 그것을 구현하는 **프레임워크용 하위 API는 semver를 따르지 않는다**고 같은 발표문이 단서를 단다. | 다시 찾아보지 않았다(React 의 그 뒤는 `js` 주제가 다룬다). |
| *"IE6에서만 도는 웹"이 "Chrome에서만 도는 웹"으로 재현될 수 있다* | 04편 | 이 문제를 **측정 가능한 형태로 드러내는 장치**가 자리 잡았다 — Baseline(기능별 지원 단계 표기)과 Interop(벤더 합의 목표 + Web Platform Tests 통과율 공개). 문제가 풀렸다는 뜻은 아니다. | 두 장치가 계속 돈다 — Chrome 에 먼저 들어간 지 3년이 넘은 스크롤 연동 애니메이션이 Firefox 159(2026-10-27)로 Baseline newly 가 됐고, Interop 2027 은 선정 중이다(공개는 2027-02 예정). |

## 아직 안 끝난 것

2026-09-20 기준으로 **진행 중**인 것들이다.\
"됐다"로 읽지 않도록 상태를 그대로 옮긴다.\
오른쪽 열은 2026-12-10 에 다시 연 상태다(Baseline 은 webstatus.dev).

| 항목 | 상태 (2026-09-20 기준) | 2026-09-20 뒤 — 상태 (2026-12-10 기준) |
|------|------|------|
| 앵커 포지셔닝 (CSS anchor positioning) | Baseline **limited** · Interop 2026에서 2025로부터 이어지는 focus area | 여전히 **limited** · Firefox 147 이 지원을 적었지만 데이터에는 Firefox 기록이 없다(갈래 ②). 「정정(2026-12-10)」 **newly(2026-12-08)** — 데이터는 Firefox 162 를 마지막 합류로 센다(릴리스 노트는 147 에 지원을 적었다 — 갈래 ②). (출처: [webstatus.dev — anchor-positioning](https://api.webstatus.dev/v1/features/anchor-positioning), 1차) |
| 스크롤 연동 애니메이션 | Baseline **limited** · Interop 2026 focus area | **newly(2026-10-27)** — Firefox 159 |
| 뷰 전환(View Transitions) | Baseline **newly**(2025-10-14) · 그럼에도 **Interop 2026 focus area로 계속** (WebKit 발표문 기준 2025년 전체 상호운용 점수 90.8%) | 그대로 newly · 문서 간 뷰 전환은 **limited**. 「정정(2026-12-10)」 문서 간 뷰 전환도 **newly(2026-12-08)** — 데이터는 Firefox 162 를 마지막 합류로 센다(갈래 ④). (출처: [webstatus.dev — cross-document-view-transitions](https://api.webstatus.dev/v1/features/cross-document-view-transitions), 1차) |
| 컨테이너 **스타일** 쿼리 | Interop 2026 focus area (크기 쿼리와 달리 아직 목표 단계) | 「정정(2026-12-10)」 — "아직 목표 단계"는 2026-09-20 에 이미 맞지 않았다. **Firefox 151(2026-05-19)** 릴리스 노트가 *"Firefox now supports container style queries"* 라고 적고, 데이터상 그날 **newly** 가 됐다. Interop 2026 focus area 인 것은 맞다 |
| Speculation Rules (prerender/prefetch) | Baseline **limited** · 구현 기록이 Chrome·Edge 109(2023-01)뿐 | 그대로 |
| 스코프 있는 커스텀 엘리먼트 레지스트리 | Interop 2026 focus area | **newly(2026-10-27)** — Firefox 159 |
| Wasm용 JSPI (JavaScript Promise Integration) | Interop 2026 focus area | 「보충(2026-12-10)」 — 데이터상 **2026-09-14 부터 newly**(Safari 27.0). 2026-09-20 판은 이 상태를 담지 못했다 |
| Navigation API | Interop 2026 focus area (2025 통과율 **92.3%** 로 이어짐) | 「보충(2026-12-10)」 — 데이터상 **2026-01-13 부터 newly**(Firefox 147)였다. 2026-09-20 판은 Baseline 상태를 적지 않았다 |
| Ladybird 엔진 | *"Status: In active development"* · *"Target: Alpha 2026 (Linux & macOS)"* — **정식 출시 아님** | **알파(2026-11-23)** · macOS · Linux — 여전히 **정식 출시 아님** |
| *(2026-12-10 에 더한 줄)* Interop 2027 | — | 제안 접수 끝(2026-09-23) · 선정 중 · 범위 공개는 2027-02 예정(날짜는 저장소 문서마다 다름 — 갈래 ②) |

> Interop focus area에 있다는 것은 "**올해 벤더들이 고치기로 합의한 목록에 있다**"는 뜻이지, "표준이 됐다"도 "쓸 수 있다"도 아니다.

2026-12-10 뒤 — 위 표를 2026-12-22 에 다시 보았다.\
앵커 포지셔닝 · 스크롤 연동 애니메이션 · 뷰 전환(문서 간 포함) · 스코프 있는 레지스트리 · JSPI 는 newly 그대로이고, **Speculation Rules 는 그대로 limited** 다.\
**Ladybird** 는 여전히 알파다.\
**Interop 2027** 은 선정 기한(12-17)이 지났지만 발표 전이다(위 「Interop 2027: 선정 기한은 지났지만 발표는 아직이다」).

이 문서는 **2026-12-22** 에서 멈춘다. 다음 갱신은 이 표의 오른쪽 열과 「출처」 절의 「다시 찾아보지 않은 것」 표에서 시작한다 — 가까운 것으로는 Interop 2027 범위 공개(2027-02 예정)가 있다.

## 용어 풀이

> **Baseline** — 어떤 웹 기능이 주요 브라우저에서 얼마나 자리를 잡았는지를 **newly available / widely available** 두 단계로 표기하는 상태 표시.\
> 예: `popover` 속성은 2024-04에 **newly**가 됐고, 2026-09 기준 아직 **widely**는 아니다.\
> (2026-09-20 뒤 — 2026-12-10 에 MDN 페이지는 widely(2026-10-16)로, webstatus.dev 는 newly(2025-01-27)로 적는다. 갈래 ②.)

> **Baseline 대상 브라우저(Baseline browser set)** — 이 판정의 기준이 되는 브라우저 목록.\
> 예: Safari(iOS·macOS) · Chrome(Android·데스크톱) · Edge(데스크톱) · Firefox(Android·데스크톱).

> **Interop** — Apple·Google·Igalia·Microsoft·Mozilla가 해마다 focus area를 합의해 고치고, **Web Platform Tests** 통과율을 공개하는 프로젝트.\
> 예: Interop 2026은 2026-02-12 발표, focus area 20개(신규 15 + 2025 이월 5).

> **Web Platform Tests (WPT)** — 브라우저가 명세대로 동작하는지 검사하는 공개 자동화 테스트 모음.\
> 예: Interop 점수는 이 테스트의 통과율이다 — 사용자 수나 성능이 아니다.

> **뷰 전환(View Transitions)** — 화면 상태가 바뀔 때 브라우저가 전·후 스냅샷 사이의 애니메이션을 만들어 주는 API.\
> 예: 같은 문서 안(SPA)뿐 아니라 `@view-transition`으로 opt-in 한 **문서 간 이동(MPA)** 도 다룬다.

> **앵커 포지셔닝(anchor positioning)** — 어떤 요소를 다른 요소(앵커)에 상대적으로 배치하는 CSS 레이아웃 기능.\
> 예: Safari 26.0이 `position-area`·`anchor()` 를 지원한다고 적는다.\
> 2026-09 기준 Baseline은 limited(2026-12-10 에도 limited).\
> 「정정(2026-12-10)」 2026-12-10 에는 이미 **newly(2026-12-08)** 였다 — 데이터가 Firefox 162 를 마지막 합류로 센다(갈래 ②). (출처: [webstatus.dev — anchor-positioning](https://api.webstatus.dev/v1/features/anchor-positioning), 1차)

> **Speculation Rules** — 사용자가 다음에 갈 가능성이 큰 페이지를 미리 가져오거나(prefetch) 미리 렌더(prerender)하도록 브라우저에 알려 주는 규칙.\
> 예: `<script type="speculationrules">` 로 선언한다.\
> 2026-09 기준 Chrome·Edge 구현만 기록돼 있다(2026-12-10 에도 같다).

> **BrowserEngineKit** — iOS에서 **WebKit 아닌 브라우저 엔진**으로 화면을 그리는 브라우저를 만들기 위한 Apple 프레임워크.\
> Apple 개발자 문서의 한 줄 설명: *"Create a browser that renders content using an alternative browser engine."*\
> 예: 같은 문서가 도입 버전을 **iOS 17.4 · iPadOS 18.0** 으로 적는다.\
> (2024-01-25 Apple 뉴스룸 발표문에는 이 이름이 나오지 않는다 — 거기 쓰인 말은 *"New frameworks and APIs for alternative browser engines"* 다.)

> **DMA(Digital Markets Act)** — EU의 디지털 시장 규제법.\
> 예: Apple이 2024-01-25 발표한 iOS·Safari·App Store 변경(대체 브라우저 엔진, 브라우저 선택 화면)이 이 법에 대응한 것이다.

> **Privacy Sandbox** — 서드파티 쿠키를 대체할 광고·측정 기술을 Chrome에서 표준화하려던 Google의 프로젝트.\
> 예: 2025-10-17 발표로 Topics·Protected Audience 등 다수가 **중단**되고 CHIPS·FedCM·Private State Tokens 등이 **유지**로 정리됐다.

> **2주 릴리스 주기 / Extended Stable** *(2026-12-10 에 더함)* — 브라우저가 정식 버전을 2주마다 내는 방식. Chrome 은 153(2026-09-08), Firefox 는 155(2026-09-01)부터다.\
> 예: Chrome 의 Extended Stable 채널은 2주 주기를 따라가기 어려운 조직을 위한 채널로, 기능 업데이트를 8주마다 받는다(Chrome 블로그의 예: Chrome 156, 160).

> **CRLSet · OneCRL** *(2026-12-10 에 더함)* — 브라우저가 버전 업데이트와 따로 받아 오는 **인증서 차단 목록**(Firefox 158.0.1 노트의 표현으로 OneCRL 은 *"distributed to clients via Remote Settings"*). CRLSet 은 Chrome, OneCRL 은 Firefox 의 것이다.\
> 예: 2026-10-17 eMudhra 사고 때 두 브라우저가 같은 날 이 목록으로 문제의 중간 인증서를 막았다.

> **JSPI (JavaScript Promise Integration)** *(2026-12-10 에 더함)* — 동기 코드처럼 쓰인 WebAssembly 가 JavaScript 의 Promise 를 기다리며 멈췄다가 이어 가게 하는 기능.\
> 예: 동기 입출력을 기대하는 C · C++ · Rust 코드를 콜백 구조로 다시 쓰지 않고 웹으로 옮길 수 있다(WebKit 의 Safari 27.0 글의 설명). 2026-09-14 Baseline newly.

> **스코프 있는 커스텀 엘리먼트 레지스트리(scoped custom element registries)** *(2026-12-10 에 더함)* — `window.customElements` 하나뿐이던 커스텀 엘리먼트 등록부를 따로 만들 수 있게 하는 기능.\
> 예: Firefox 159 릴리스 노트의 설명으로, 이름이 같은 커스텀 엘리먼트가 한 페이지에 함께 있을 수 있다. 2026-10-27 Baseline newly.

> **알파(alpha)** *(2026-12-10 에 더함)* — 기능이 다 갖춰지지 않았고 버그가 있다는 것을 알고 내놓는 초기 배포판.\
> 예: Ladybird 알파(2026-11-23)는 스스로 *"some websites won’t work"* 라고 적는다.

## 출처

이 문서는 **재서술이 아니라 새로 쓴 것**이다.\
앞의 여섯 편은 `~/project/web-history/`를 정본으로 두고 옮긴 것이지만, 이 편에는 대조할 원본이 없다.\
그래서 문장마다 원문 대신 **출처**를 근거로 둔다 — 출처로 확인하지 못한 것은 적지 않았다.\
기준일은 **2026-12-22**이고(첫 판 2026-09-20, 둘째 판 2026-12-10), 다루는 범위는 **원본이 멈춘 2023년 이후**다.

아래 「2026-09-20 판」 목록은 모두 2026-09-20에 직접 열어 본문 주장과 대조했다.\
맨 아래 「2026-09-20 뒤」 목록은 2026-12-10 에 직접 열었다(열람일 2026-12-10).\
그 목록 끝의 「2026-12-11 에 다시 연 것」만은 2026-12-11 에 열었다 — 2026-12-10 판의 「정정」을 받치려고 더한 출처다.

### 1차 출처 — 표준·명세·상태 데이터

- [Baseline / Compatibility — MDN Web Docs Glossary](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility) · newly / widely 정의와 대상 브라우저 목록
- [`:has()` — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/:has) · Baseline 배너
- [`popover` global attribute — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover) · Baseline 2024 / newly available, 2024-04
- [`@scope` — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/@scope) · Baseline 2026 / newly available, 2026-03
- [View Transition API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) · SPA·MPA 전환, `@view-transition`·`PageRevealEvent`·`PageSwapEvent`
- [webstatus.dev Web Platform Status API](https://api.webstatus.dev/v1/features/container-queries) — 기능별 Baseline 상태·브라우저 구현 날짜\
  (같은 API의 `has` · `nesting` · `subgrid` · `view-transitions` · `anchor-positioning` · `scroll-driven-animations` · `speculation-rules` · `webgpu` 항목을 각각 확인했다)
- [Wasm 3.0 Completed — WebAssembly.org](https://webassembly.org/news/2025-09-17-wasm-3.0/) · 2025-09-17, Andreas Rossberg

### 1차 출처 — 브라우저 벤더·프로젝트 발표

- [Interop 2026: Continuing to improve the web for developers — web.dev](https://web.dev/blog/interop-2026) · 2026-02-12
- [Announcing Interop 2026 — WebKit Blog](https://webkit.org/blog/17818/announcing-interop-2026/) · 2026-02-12
- [WebKit Features in Safari 26.0 — WebKit Blog](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/) · 2025-09-15
- [Firefox 141.0 Release Notes — Mozilla](https://www.firefox.com/en-US/firefox/141.0/releasenotes/) · 2025-07-22
- [Apple announces changes to iOS, Safari, and the App Store in the European Union — Apple Newsroom](https://www.apple.com/newsroom/2024/01/apple-announces-changes-to-ios-safari-and-the-app-store-in-the-european-union/) · 2024-01-25
- [BrowserEngineKit — Apple Developer Documentation](https://developer.apple.com/documentation/browserenginekit) · 프레임워크 설명과 도입 버전(iOS 17.4 · iPadOS 18.0)
- [Next steps for Privacy Sandbox and tracking protections in Chrome — Privacy Sandbox Blog](https://privacysandbox.google.com/blog/privacy-sandbox-next-steps) · 2025-04-22, Anthony Chavez
- [Update on Plans for Privacy Sandbox Technologies — Privacy Sandbox Blog](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies) · 2025-10-17, Anthony Chavez
- [React v19 — react.dev Blog](https://react.dev/blog/2024/12/05/react-19) · 2024-12-05
- [Servo — 공식 사이트](https://servo.org/) · 엔진 소개와 거버넌스(Linux Foundation Europe)
- [Ladybird — 공식 사이트](https://ladybird.org/) · 상태 표기 "Target: Alpha 2026"

### 1차 출처 — 정부·법원

- [Department of Justice Wins Significant Remedies Against Google — 미국 법무부 보도자료](https://www.justice.gov/opa/pr/department-justice-wins-significant-remedies-against-google) · 2025-09-02
- [Memorandum Opinion — *United States v. Google LLC*, No. 20-cv-3010 (APM), D.D.C.](https://ecf.dcd.uscourts.gov/cgi-bin/show_public_doc?2020cv3010-1436) · 2025-09-02 · Chrome·Android 매각을 명령하지 않는다고 적은 자리

### 1차 출처 — 2026-09-20 뒤 (열람일 2026-12-10)

**브라우저 릴리스 · 릴리스 주기**

- [Fresher features, faster fixes: The two-week release cycle is here — Chrome for Developers](https://developer.chrome.com/blog/chrome-two-week-start) · 2026-09-08 · Chrome 153 부터 2주 주기, Extended Stable
- [Firefox new release cadence and what to expect — Mozilla Support Blog](https://blog.mozilla.org/sumo/2026/08/19/firefox-new-release-cadence-and-what-to-expect/) · 2026-08-19 · Firefox 155(2026-09-01)부터 2주 주기
- [Chrome milestone schedule — chromiumdash](https://chromiumdash.appspot.com/fetch_milestone_schedule?mstone=152&n=8) · Chrome 152 ~ 159 정식 날짜
- [Chrome 154 release notes — Chrome for Developers](https://developer.chrome.com/release-notes/154) · Stable 2026-09-22 · "Ask before HTTP on by default"
- [Chrome Platform Status — 마일스톤별 기능 목록 API](https://chromestatus.com/api/v0/features?milestone=157) · Chrome 154 ~ 159 를 `milestone=<번호>` 로 각각 읽었다 · 개별 항목: [Ask-before-HTTP](https://chromestatus.com/feature/5143933628841984) · [anchor-visible / anchor-valid](https://chromestatus.com/feature/5136123851571200) · [Remove FencedFrame](https://chromestatus.com/feature/6366274495053824) · [Prerendering cross-origin iframes](https://chromestatus.com/feature/5112398709129216) · [Global Privacy Control in Chrome](https://chromestatus.com/feature/6471593202155520)
- [Chrome Releases 블로그 — Stable Channel Update for Desktop](https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop_018223192.html) · 2026-11-09 · 157.0.8103.50, CVE-2026-125350 "exists in the wild" (같은 블로그의 2026-09-20 ~ 12-10 글 169개를 피드로 받아 확인)
- Firefox 릴리스 노트 — [157.0](https://www.firefox.com/en-US/firefox/157.0/releasenotes/) (2026-09-29) · [158.0](https://www.firefox.com/en-US/firefox/158.0/releasenotes/) (2026-10-13) · [158.0.1](https://www.firefox.com/en-US/firefox/158.0.1/releasenotes/) (2026-10-20, eMudhra OneCRL) · [159.0](https://www.firefox.com/en-US/firefox/159.0/releasenotes/) (2026-10-27, 스크롤 연동 애니메이션 · 스코프 있는 레지스트리) · [160.0](https://www.firefox.com/en-US/firefox/160.0/releasenotes/) (2026-11-10) · [161.0](https://www.firefox.com/en-US/firefox/161.0/releasenotes/) (2026-11-24, CSS Typed OM) · [162.0](https://www.firefox.com/en-US/firefox/162.0/releasenotes/) (2026-12-08)
- 2026-09-20 판을 정정하느라 연 Firefox 릴리스 노트 — [147.0](https://www.firefox.com/en-US/firefox/147.0/releasenotes/) (2026-01-13, WebGPU Apple Silicon macOS · CSS 앵커 포지셔닝) · [148.0](https://www.firefox.com/en-US/firefox/148.0/releasenotes/) (2026-02-24, 서비스 워커의 WebGPU) · [151.0](https://www.firefox.com/en-US/firefox/151.0/releasenotes/) (2026-05-19, 컨테이너 스타일 쿼리)
- Mozilla 보안 권고 — [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/) (Firefox 158.0.1) · [2026-112](https://www.mozilla.org/en-US/security/advisories/mfsa2026-112/) (ESR 153.5.1) · [2026-113](https://www.mozilla.org/en-US/security/advisories/mfsa2026-113/) (ESR 115.43.1) · [2026-116](https://www.mozilla.org/en-US/security/advisories/mfsa2026-116/) (Firefox for Android 158.0.2) · 모두 CVE-2026-113470
- [WebKit Features for Safari 27.0 — WebKit Blog](https://webkit.org/blog/18325/webkit-features-for-safari-27-0/) · 2026-09-17 · JSPI
- [WebKit Features for Safari 27.1](https://webkit.org/blog/18486/webkit-features-for-safari-27-1/) · 2026-10-23 · [WebKit Features for Safari 27.2](https://webkit.org/blog/18515/webkit-features-for-safari-27-2/) · 2026-10-26 — 이 편의 줄기에 닿는 변경은 없어 본문에 쓰지 않았다

**인증서 사고(브라우저 벤더의 글만)**

- [Protecting Chrome and Android Users from Compromised eMudhra Intermediate CA Certificates — Google (Chrome Security)](https://blog.google/security/protecting-chrome-and-android-users-from-compromised-emudhra-intermediate-ca-certificates/) · 2026-10-20, 2026-11-04 갱신

**상태 데이터 · Interop · 표준**

- [webstatus.dev Web Platform Status API](https://api.webstatus.dev/v1/features/scroll-driven-animations) · 2026-12-10 에 `container-queries` · `has` · `nesting` · `subgrid` · `popover` · `scope` · `view-transitions` · `cross-document-view-transitions` · `anchor-positioning` · `scroll-driven-animations` · `speculation-rules` · `webgpu` · `navigation` · `container-style-queries` · `wasm-jspi` · `scoped-custom-element-registries` · `media-pseudos` · `css-typed-om` · `numeric-factory-functions` 를 다시 열었고, `baseline_date:2026-09-21..2026-12-10` 질의로 기간 안 newly 6건을 찾았다(「정정(2026-12-10)」 2026-12-11 에 다시 열면 12건이다 — 갈래 ②의 표 아래 괄호). 또 [`baseline_status:widely` 질의](https://api.webstatus.dev/v1/features?q=baseline_status:widely) 660건을 widely 날짜로 걸러 기간 안 widely 10건을 찾았다
- [`popover` global attribute — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover) · 2026-12-10 의 Baseline 표기(widely, 2026-10-16)
- [Interop 2026 대시보드 데이터 — `interop-2026-stable-v2.csv`](https://raw.githubusercontent.com/web-platform-tests/results-analysis/gh-pages/data/interop-2026/interop-2026-stable-v2.csv) · 2026-09-20 행과 2026-12-09 행
- [Interop 2027 README](https://github.com/web-platform-tests/interop/blob/main/2027/README.md) · [Interop 2027 selection process](https://github.com/web-platform-tests/interop/blob/main/2027/selection-process.md) — 일정(두 문서가 다르게 적는다)
- [W3C Standards and drafts — "Standards" 상태로 거른 목록](https://www.w3.org/TR/?filter-tr-name=&status%5B%5D=standard) · 318건 · [W3C News](https://www.w3.org/news/)
- [WebAssembly News](https://webassembly.org/news/) · 가장 최근 글 2026-01-21

**독립 엔진**

- [Ladybird is now in alpha — Ladybird](https://ladybird.org/posts/alpha) · 2026-11-23, Andreas Kling · [Ladybird 공식 사이트](https://ladybird.org/) 첫 화면 · 자주 묻는 질문
- [Servo Blog](https://servo.org/blog/) · 가장 최근 글 2026-11-25 "October in Servo"

**2026-12-11 에 다시 연 것 — 2026-12-10 판의 「정정」을 받치려고**

- [webstatus.dev — cross-document-view-transitions](https://api.webstatus.dev/v1/features/cross-document-view-transitions) · newly(2026-12-08), Firefox 162(2026-12-08)
- [webstatus.dev — anchor-positioning](https://api.webstatus.dev/v1/features/anchor-positioning) · newly(2026-12-08), Firefox 162(2026-12-08)
- [webstatus.dev — `baseline_date:2026-09-21..2026-12-10` 질의](https://api.webstatus.dev/v1/features?q=baseline_date:2026-09-21..2026-12-10) · 12건(2026-12-08 newly 여섯 포함)
- [npm 레지스트리 — web-features](https://registry.npmjs.org/web-features) · 3.49.0(2026-12-03T15:56Z 게시)의 `data.json` 은 기간 안 newly 6건, 3.50.0(2026-12-10T17:47Z 게시)은 12건
- [Firefox 162.0 릴리스 노트](https://www.firefox.com/en-US/firefox/162.0/releasenotes/) · 2026-12-08 — 뷰 전환 · 앵커 포지셔닝을 적은 줄이 없다

### 1차 출처 — 2026-12-10 뒤 (열람일 2026-12-22)

- [WebKit Features for Safari 27.3 — WebKit Blog](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/) · 2026-12-14 · "90 new features and 435 bug fixes" · WebAssembly · GPC · Web Inspector 의 WebGPU
- [webstatus.dev — `baseline_date:2026-12-11..2026-12-22` 질의](https://api.webstatus.dev/v1/features?q=baseline_date:2026-12-11..2026-12-22) · 24건, 모두 2026-12-14 · 개별 항목 `wasm-memory64` · `wasm-multi-memory` · `wasm-simd-relaxed` · `attr` · `popover-hint` · `gpc` · `temporal` 의 브라우저 구현 날짜 · `webgpu` · `speculation-rules` · `cross-document-view-transitions` · `anchor-positioning` 의 상태
- [Chrome milestone schedule — chromiumdash](https://chromiumdash.appspot.com/fetch_milestone_schedule?mstone=159&n=3) · Chrome 160 정식 2027-01-05
- [Chrome Releases 블로그 피드](https://chromereleases.googleblog.com/feeds/posts/default) · 2026-12-10 \~ 12-22 글 — "in the wild" 0건
- [Mozilla product-details — firefox_history_stability_releases](https://product-details.mozilla.org/1.0/firefox_history_stability_releases.json) · 162.0.1(2026-12-15) · 162.0.2(2026-12-21) · Firefox 릴리스 노트 [162.0.1](https://www.firefox.com/en-US/firefox/162.0.1/releasenotes/) · [162.0.2](https://www.firefox.com/en-US/firefox/162.0.2/releasenotes/)
- [Servo 0.9.0 (or November in Servo) — Servo Blog](https://servo.org/blog/2026/12/11/servo-0.9.0-release/) · 2026-12-11
- [Ladybird 공식 사이트](https://ladybird.org/) · 글 목록
- [web-platform-tests/interop 저장소](https://github.com/web-platform-tests/interop) · 첫 README · 커밋 목록(2026-12-09 뒤 0건)

### 2026-09-20 뒤 — 다시 찾아보지 않은 것 · 찾지 못한 것

| 무엇 | 어디를 어떻게 열었나 | 결과 |
|------|----------------------|------|
| Privacy Sandbox 의 새 정책 발표 | [privacysandbox.google.com/blog](https://privacysandbox.google.com/blog) 목록 페이지 | 페이지가 글 목록을 보여 주지 않아 **확인하지 못함** — 본문은 ChromeStatus 의 Chrome 156 항목만 썼다 |
| W3C 권고 중 이 편의 줄기(HTML · CSS · 브라우저 API) | W3C TR 목록을 "Standards" 로 걸러 318건 전부에서 2026-09/10/11/12 날짜 검색 · W3C 뉴스 피드의 2026-09-20 ~ 12-10 글 | 기간 안 날짜는 2건(검증 가능 자격증명 · 결제 수단 식별자) — 줄기 밖 |
| WebGPU 의 Firefox 새 플랫폼 | Firefox 157 ~ 162 릴리스 노트에서 "WebGPU" 검색 | 없음 |
| Wasm 공식 발표 | webassembly.org/news 목록 | 2026-01-21 뒤로 글 없음 |
| Chrome 의 실제 공격 취약점 | Chrome Releases 블로그 피드(2026-09-20 ~ 12-10, 169개 글)에서 "in the wild" 검색 | 1건(2026-11-09) |
| EU DMA · iOS 대체 엔진, 미 법원 판결의 그 뒤, React | — | 이번 갱신에서 **다시 찾아보지 않았다**. 해당 문장은 2026-09-20 판 그대로다 |
| 이 기간 Chrome 정식 기능 가운데 *JPEG XL decoding support (image/jxl) in blink*(155) · *HTML-in-canvas*(157) | ChromeStatus 마일스톤 목록(`milestone=155` · `157`) | 목록에서 이름만 보았다 — 이 편이 따라가는 줄기(엔진 구도 · Baseline/Interop · WebGPU/Wasm · 쿠키 · 렌더링 전략) 밖으로 판단해 **다시 찾아보지 않았다** |
| Interop 2026 의 전체 점수 | 대시보드 화면 | 화면을 그려 보지 못해 **확인하지 못함** — 데이터 파일의 focus area 값만 옮겼다 |

### 2차 출처

없음.\
본문의 사실 주장은 모두 위의 1차 출처에서 확인했다.\
(검색 결과·뉴스 요약은 1차 출처를 찾아가는 길잡이로만 썼고, 본문 근거로 쓰지 않았다.)

## 이어서 읽기

- [04 브라우저 엔진](04-브라우저-엔진.md) — 갈래 ①이 이어지는 자리
- [03 HTML·CSS 진화](03-HTML-CSS-진화.md) — 갈래 ②가 이어지는 자리
- [05 웹 플랫폼 API](05-웹플랫폼-API.md) — 갈래 ③이 이어지는 자리
- [06 웹 아키텍처 진화](06-웹아키텍처-진화.md) — 갈래 ④가 이어지는 자리
- [network/99 그 뒤](../network/99-그-뒤.md) — 같은 기간의 HTTP·TLS·QUIC 쪽 변화
