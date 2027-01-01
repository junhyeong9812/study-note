# software-design/57-architecture-views-and-diagrams — 아키텍처 뷰와 그림: 누구에게 어느 수준을 보이나 — 정리 (힌트)

## 해결하는 문제

이 글은 [37](../37-architecture-styles/2-summary.md)이 고른 스타일과 [47](../47-architecture-decision-records/2-summary.md)이 남긴 결정 다음 자리에 놓인다.
ADR(Architecture Decision Record)은 "왜 그렇게 정했나"를 글로 남긴다. 그런데 그 결정들이 쌓여 만들어진 **지금의 구조**는 ADR 어디에도 한눈에 보이지 않는다.
이 글은 그 구조를 누구에게 어느 수준으로 보일지를 다루고, 그림을 코드와 맞춰 두는 일은 [40](../40-codebase-structure/2-summary.md) · [41](../41-architecture-fitness-rules/2-summary.md)의 경계 강제로 넘어간다.

구조를 설명해 달라고 하면 흔히 그림 한 장이 나온다. 그 한 장에 전부를 담으려다 아무에게도 읽히지 않는다.

```text
 ┌────────┐      ┌─────────┐      ┌────────┐
 │  Web   │─────▶│ Service │◀────▶│   DB   │        ? 상자는 프로세스인가, 소스 폴더인가, 서버인가
 └────────┘      └────┬────┘      └────────┘        ? 화살표는 호출인가, 데이터 흐름인가, 컴파일 의존인가
                      │                             ? 양쪽 화살표는 누가 먼저 부르나
                 ┌────▼────┐                        ? "Service" 안에는 무엇이 있나
                 │ 비즈니스 │                        ? 이 그림은 기획자용인가, 운영자용인가
                 │  로직   │
                 └─────────┘
```

- Kruchten(1995)은 이런 그림을 두고 묻는다. "Are the boxes representing running programs? Or chunks of source code? Or physical computers? Or merely logical groupings of functionality?" 화살표도 컴파일 의존인지 제어 흐름인지 데이터 흐름인지 알 수 없고, 보통은 "a bit of everything"이라고 적는다.
- C4 모델의 소개 글은 즉석 그림의 흔한 문제를 든다. 표기가 설명되지 않는다 · 요소의 뜻이 모호하다 · 관계에 라벨이 없다 · "business logic" 같은 일반어를 쓴다 · 기술 선택이 빠진다 · **추상화 수준이 섞인다**.
- 그림이 여러 장이 되면 문제가 더해진다고 같은 글이 적는다. 그림마다 표기와 이름이 다르고, 어느 순서로 읽는지와 한 그림에서 다음 그림으로 어떻게 넘어가는지가 보이지 않는다.

쉬운 예: 건물 하나를 설명하는 도면은 한 장이 아니다. 대지 배치도는 길과 이웃 건물을, 평면도는 방의 배치를, 배관도는 물이 흐르는 길을 보인다. 구청 담당자 · 입주자 · 배관공이 각자 다른 장을 본다.\
똑같은 구조다: 독자마다 묻는 것이 다르고, 한 장은 한 가지 물음에만 답한다.\
실무 예: 새로 온 개발자는 "어떤 앱과 DB가 있나"를, 운영자는 "어느 서버에 몇 개 떠 있나"를, 장애를 보는 사람은 "주문 한 건이 어떤 순서로 지나가나"를 묻는다. 세 물음은 그림 세 장이다.

## 동작·원리

### 1. 뷰는 누군가의 관심사에 답한다

```text
 이해관계자(stakeholder) ──갖는다──▶ 관심사(concern)
                                        ▲
                                        │ 다룬다(frame)
                              뷰포인트(viewpoint)   그리는 규칙: 어떤 요소 · 어떤 표기 · 어떻게 읽나
                                        │ 규칙을 정한다(govern)
                                        ▼
                                   뷰(view)         그 규칙으로 이 시스템을 그린 결과물
```

- 이 낱말들은 ISO/IEC/IEEE 42010(아키텍처 기술 표준)의 개념 모델에서 온다. 아래 정의는 표준의 공개 해설 사이트(iso-architecture.org)의 2011년판 설명을 옮긴 것이다.
  - *이해관계자*: 시스템에 관심사를 가진 개인 · 집단 · 조직. 예로 사용자 · 소유자 · 설계자 · 유지보수자 · 감사자를 든다.
  - *관심사*: 시스템에 대한 어떤 관심이든. 예로 목적 · 기능 · 구조 · 동작 · 비용 · 안전을 든다.
  - *뷰포인트*: 한 종류의 뷰를 만들고 · 해석하고 · 쓰고 · 분석하는 규약의 묶음.
  - *뷰*: 하나 이상의 이해관계자의 관점에서, 특정 관심사를 다루도록, 그 뷰포인트의 규약으로 시스템의 아키텍처를 표현한 것.
    - 흔한 오해: 뷰와 그림 한 장은 같은 말이 아니다. 뷰는 하나 이상의 아키텍처 모델로 이루어지고, 한 뷰 안에서 표기를 여럿 쓸 수도 있다.
- 같은 사이트는 표준의 아키텍처 정의를 이렇게 인용한다. "fundamental concepts or properties of a system in its environment embodied in its elements, relationships, and in the principles of its design and evolution". 글로 적히지 않아도 아키텍처는 있고, 그것을 적은 산출물이 아키텍처 기술(architecture description)이다.
- 2022년 2판은 낱말을 조금 바꿨다(기술의 대상을 System of Interest에서 Entity of Interest로, 뷰를 이루는 Architecture Model을 View Component로). 뷰가 관심사에 답한다는 뼈대는 같다.
- 쓰임: 그림을 그리기 전에 "누가 무엇을 물어서 이 그림을 보나"를 먼저 정한다. 답이 둘이면 그림도 둘이다.

### 2. 4+1 뷰 — 한 장으로 안 되는 까닭

Kruchten의 "4+1" 뷰 모델(IEEE Software 12(6), 1995)은 아키텍처를 동시에 놓이는 여러 뷰로 적자고 제안한다. 뷰마다 요소와 독자가 다르다(아래 표는 논문 끝의 요약 표에서 옮겼다).

| 뷰 | 요소(components) | 이해관계자 | 관심사 |
|---|---|---|---|
| 논리(logical) | 클래스 | 최종 사용자 | 기능 |
| 프로세스(process) | 태스크 | 시스템 설계자 · 통합 담당 | 성능 · 가용성 · 장애 허용 · 무결성 |
| 개발(development) | 모듈 · 서브시스템 | 개발자 · 관리자 | 조직 · 재사용 · 이식성 · 제품군(line-of-product) |
| 물리(physical) | 노드 | 시스템 설계자 | 확장성 · 성능 · 가용성 |
| 시나리오(+1) | 단계 · 스크립트 | 최종 사용자 · 개발자 | 이해하기 쉬움 |

- 프로세스 뷰는 동시성과 분산을 다룬다. 논문은 이 뷰가 "어느 제어 스레드에서 객체의 연산이 실제로 실행되는가"를 보인다고 적는다. 개발 뷰는 개발 환경에서의 모듈 구성을, 물리 뷰는 소프트웨어를 노드에 올리는 대응을 다룬다.
- 시나리오는 나머지 네 뷰와 내용이 겹친다("This view is redundant with the other ones (hence the “+1”)"). 그래도 두는 까닭을 논문은 둘로 적는다. 설계 중에 아키텍처 요소를 찾아내는 동력이 되고, 설계 뒤에는 검증과 예시가 된다.
- 다섯을 다 그릴 필요는 없다고도 적는다. 프로세서가 하나면 물리 뷰를, 프로세스가 하나면 프로세스 뷰를 뺄 수 있다. 시나리오는 어느 경우에나 쓸모가 있다고 한다.
- 뷰들은 서로 독립이 아니다("not fully orthogonal or independent"). 한 뷰의 요소는 다른 뷰의 요소와 이어진다. 그래서 뷰 사이의 이름과 대응이 어긋나지 않게 해야 한다(7절).

### 3. C4의 추상화 넷 — 상자의 종류를 먼저 고정한다

C4 모델(Simon Brown)은 그림보다 **추상화를 먼저** 정한다("abstraction-first"). 상자의 종류가 넷으로 고정돼 있으면 "이 상자는 무엇인가"라는 물음이 사라진다.

```text
 사람(person) ──쓴다──▶ 소프트웨어 시스템(software system)     한 팀이 만들고 책임지고 안을 볼 수 있는 것
                          └─ 컨테이너(container) 1개 이상      떠 있어야 시스템이 도는 앱이나 데이터 저장소
                               └─ 컴포넌트(component) 1개 이상  잘 정의된 인터페이스 뒤에 묶인 관련 기능
                                    └─ 코드(code) 1개 이상      클래스 · 인터페이스 · 함수 …
```

- *소프트웨어 시스템*: 가장 높은 수준. 사용자에게 가치를 주는 것. C4 문서는 이 낱말이 넷 가운데 정의하기 가장 어렵다고 적고, 한 팀이 만들고 · 소유하고 · 책임지고 · 내부 구현을 볼 수 있는 것으로 생각해 보라고 한다. 제품 도메인 · 바운디드 컨텍스트 · 기능 팀은 보통 소프트웨어 시스템이 아니라고 적는다.
- *컨테이너*: 애플리케이션이나 데이터 저장소. 전체 시스템이 돌려면 **실행 중이어야 하는 것**이다. 예: 서버 쪽 웹 앱 · 브라우저에서 도는 단일 페이지 앱 · 모바일 앱 · 배치 프로세스 · 서버리스 함수 · DB 스키마 · S3 버킷.
  - 흔한 오해: Docker 컨테이너가 아니다. C4 문서의 컨테이너 쪽 첫 문장이 "Not Docker!"다. 실행 방식을 암시하지 않는 이름을 고른 것이고, "a runtime boundary around some code that is being executed or some data that is being stored"라고 적는다.
  - JAR · DLL · 모듈은 보통 컨테이너가 아니다. 그것들은 앱 안의 코드를 정리하는 단위이고, 컨테이너는 실행 단위다. 패키지 · 폴더 · JAR은 보통 컴포넌트도 아니라고 적는다(한 대 한으로 맞을 수는 있다). C4가 보이려는 것은 실행 단위와 그 안에서 기능이 나뉜 모양이지 코드를 담는 조직 단위가 아니다.
  - 서버에서 HTML을 주로 만들어 내려 주는 웹 앱은 컨테이너 하나다. 서버가 상당한 양의 JavaScript(단일 페이지 앱)를 내려 주면 둘로 본다. 두 프로세스 공간이 원격 통신으로 이야기한다는 것이 드러나기 때문이다.
- *컴포넌트*: 잘 정의된 인터페이스 뒤에 캡슐화된 관련 기능의 묶음. **따로 배포되는 단위가 아니다** — 배포 단위는 컨테이너이고, 한 컨테이너 안의 컴포넌트는 같은 프로세스 공간에서 돈다. [40](../40-codebase-structure/2-summary.md)의 "by component" 배치가 쓰는 컴포넌트가 이 정의다.
- *코드*: 컴포넌트를 이루는 언어의 기본 단위(클래스 · 인터페이스 · 함수 등).
- 낱말은 바꿔 써도 된다고 C4 문서는 적는다(함수형 언어에서는 모듈 · 함수). 수준을 더 늘리는 것은 "고급 기동"이라 하고, 늘린 수준을 정확히 정의할 각오가 있을 때만 하라고 한다. 정의 없이 늘리면 즉석 그림으로 돌아간다는 것이 까닭이다.

### 4. C4의 그림 넷 — 수준마다 범위 · 독자 · 권장 여부

지도를 확대하듯 한 수준씩 들어간다. 아래 표는 C4 문서의 그림별 쪽에서 범위 · 독자 · 권장 여부를 옮긴 것이다.

| 수준 | 그림 | 범위 | 주된 요소 | 독자 | 권장 |
|---|---|---|---|---|---|
| 1 | 시스템 컨텍스트 | 소프트웨어 시스템 하나 | 그 시스템 + 곧바로 이어진 사람 · 다른 시스템 | 기술 · 비기술, 팀 안팎 모두 | 예 |
| 2 | 컨테이너 | 소프트웨어 시스템 하나 | 그 안의 컨테이너 | 팀 안팎의 기술자(개발 · 운영 · 지원) | 예 |
| 3 | 컴포넌트 | 컨테이너 하나 | 그 안의 컴포넌트 | 아키텍트 · 개발자 | 아니오(값이 있을 때만) |
| 4 | 코드 | 컴포넌트 하나 | 클래스 · 인터페이스 · 테이블 등 | 아키텍트 · 개발자 | 아니오 |

- 시스템 컨텍스트 다이어그램은 시스템을 가운데 상자 하나로 두고 사용자와 이웃 시스템을 둘러 그린다. 기술 · 프로토콜 같은 세부는 중요하지 않다고 적는다. 비기술자에게 보일 수 있는 그림이다.
- 컨테이너 다이어그램은 책임이 어떻게 나뉘었는지 · 주요 기술 선택 · 컨테이너끼리 어떻게 통신하는지를 보인다.
- 넷을 다 그릴 필요는 없다. C4 문서는 "the system context and container diagrams are sufficient for most software development teams"라고 적는다. 컴포넌트 다이어그램은 오래 둘 문서라면 자동 생성을 고려하라고 하고, 코드 다이어그램은 IDE가 필요할 때 만들어 주므로 오래 둘 문서로는 권하지 않는다(가장 중요하거나 복잡한 컴포넌트는 예외로 둔다).
- **수준마다 바뀌는 속도가 다르다**(C4 문서의 FAQ). 시스템 컨텍스트는 아주 천천히, 컨테이너도 (마이크로서비스나 서버리스를 많이 쓰지 않으면) 비교적 천천히 바뀐다. 컴포넌트는 활발히 개발 중이면 자주 바뀌고, 코드 다이어그램은 아주 빨리 낡는다. 손으로 유지할 그림을 위쪽 두 수준으로 잡는 까닭이 여기에 있다.
- C4 문서는 수준이 설계 과정이나 담당을 뜻하지 않는다고 적는다(분석가가 컨텍스트, 아키텍트가 컨테이너를 그린다는 식의 쓰임은 의도한 것이 아니다). 시스템을 여러 수준에서 **기술하는** 방법일 뿐이다.

### 5. 구조 그림이 말하지 못하는 것 — 동작과 배포

4절의 넷은 모두 **정적 구조**다. C4 문서 스스로 "the core set of static structure diagrams"라고 부른다.

```text
 구조 그림이 답하는 것                 구조 그림에 없는 것                    그것을 보이는 그림
 ─────────────────────               ───────────────────────────           ───────────────────────────
 무엇이 있나 · 무엇이 무엇을 아나        어떤 순서로 부르나                     동적 다이어그램 · 시퀀스 다이어그램
                                     동기인가, 나중에 따로 도는가             〃 (화살표만으로는 모자라 설명을 적는다)
                                     어느 서버에 몇 개 떠 있나                배포 다이어그램
                                     한 객체가 어떤 상태를 거치나             상태 기계 그림
```

- UML 2.5.1 부록 A는 그림을 두 갈래로 나눈다.
  - *구조 다이어그램*: "the static structure of the objects in a system"을 보인다. 시간과 무관한 요소를 그린다("irrespective of time"). 클래스 · 패키지 · 컴포넌트 · 프로파일 · 복합 구조 · 객체 · 배포 다이어그램이 여기에 든다.
  - *동작 다이어그램*: "the dynamic behavior of the objects in a system"을 보인다. 시스템의 동작은 시간에 따른 변화의 연속으로 기술된다고 적는다. 유스케이스 · 액티비티 · 상태 기계 · 상호작용 다이어그램이 여기에 든다.
  - 같은 부록은 이 분류가 엄격한 경계는 아니라고 덧붙인다. 구조와 동작 요소를 한 그림에 섞는 것을 막지 않는다.
- *시퀀스 다이어그램*: 상호작용 다이어그램 가운데 가장 흔한 것. 참여자(lifeline) 사이에 주고받는 메시지의 **순서**에 초점을 둔다(UML 17.8절). 위에서 아래로 시간이 흐른다.
- *커뮤니케이션 다이어그램*: 참여자의 배치는 자유롭고 메시지의 순서는 **번호**로 준다(UML 17.9절). 구조 위에 순서를 얹은 꼴이다.
- C4는 보조 그림 셋을 더 둔다.
  - *동적 다이어그램*: 정적 모델의 요소들이 실행 중에 어떻게 협력해 기능 하나를 이루는지. UML 커뮤니케이션 다이어그램에 바탕을 두고, 시퀀스 꼴로 그려도 된다. 두 꼴은 같은 정보를 다르게 보일 뿐이라고 적는다. 권장 여부는 "아니오 — 아껴서". 흥미롭거나 되풀이되는 패턴, 복잡한 상호작용에만 쓴다.
  - *배포 다이어그램*: 소프트웨어 시스템이나 컨테이너의 **인스턴스**가 특정 배포 환경(운영 · 스테이징 · 개발)의 어느 기반에 올라가는지. 배포 노드는 겹칠 수 있다(서버 안의 DB 서버). 권장 여부는 "예".
  - *시스템 랜드스케이프 다이어그램*: 한 시스템에 초점을 두지 않은 시스템 컨텍스트 다이어그램. 조직 안의 시스템들의 지도다.
- 컨테이너 다이어그램은 클러스터링 · 로드 밸런서 · 복제 · 장애 조치를 거의 말하지 않는다. 환경마다 다를 것이기 때문이고, 그런 정보는 환경마다 하나씩 그리는 배포 다이어그램에 담으라고 C4 문서는 적는다.
- C4가 다루지 않는 것은 다른 그림으로 보탠다. C4 문서는 초점이 정적 구조라고 밝히고 업무 흐름 · 상태 기계 · 도메인 모델 · 데이터 모델은 UML · ER 다이어그램 등으로 보태라고 한다. 상태 기계는 [domain-modeling/11](../../domain-modeling/11-state-machines-in-domain/2-summary.md), 신뢰 경계를 그리는 데이터 흐름 다이어그램은 [security/02](../../security/02-threat-modeling/2-summary.md)가 다룬다.
- 동작 그림을 몇 장 그릴지에 대해 arc42(아키텍처 문서 템플릿)의 런타임 뷰는 같은 쪽으로 말한다. 시나리오를 고르는 기준은 아키텍처에 얼마나 의미가 있느냐이고, 많이 적는 것보다 대표적인 몇 개를 고르라고 한다. 후보로 중요한 유스케이스 · 바깥 인터페이스에서의 상호작용 · 기동과 정지 · 오류와 예외 시나리오를 든다.

### 6. 표기 — 그림이 혼자 읽히게

C4는 표기를 정하지 않는다("notation independent"). 대신 어떤 표기든 지킬 것을 권한다. 기준은 "그림이 설명 없이 (거의) 혼자 읽히는가"다.

- 그림: 종류와 범위를 말하는 **제목**이 있다(예: "System Context diagram for My Software System"). 표기를 설명하는 **범례**가 있다. 약어는 풀거나 범례에 적는다.
- 요소: **종류**(Person · Software System · Container · Component)를 적는다. 한눈에 책임이 보이게 짧은 **설명**을 단다. 컨테이너와 컴포넌트에는 **기술**을 적는다.
- 관계: 선 하나는 **한 방향** 관계 하나다. 선마다 **라벨**이 있고 라벨은 화살표의 방향과 맞는다. "Uses" 같은 한 낱말은 피한다. 컨테이너 사이의 관계(보통 프로세스 간 통신)에는 **프로토콜**을 적는다.
- 화살표가 의존인지 데이터 흐름인지는 고르는 것이다(C4 FAQ). 어느 쪽이든 라벨이 화살표 방향과 맞아야 한다. "customer update events"보다 "sends customer update events to"가 낫다고 적는다. UML로 그려도 범례는 둔다. 독자 모두가 그 표기를 아는 것은 아니기 때문이다.

### 7. 그림을 그리는가, 모델을 쓰는가

그림 도구로 그리면 그림마다 상자를 따로 그린다. "API 서버"가 그림 네 장에 나오면 이름을 바꿀 때 네 곳을 고쳐야 하고, 한 곳을 빠뜨리면 2절의 "뷰 사이의 대응"이 깨진다.

```text
 그림을 그린다(diagramming)                    모델을 쓴다(modelling)
 ┌────────┐ ┌────────┐ ┌────────┐            ┌──────────────────────────┐
 │ 그림 1  │ │ 그림 2  │ │ 그림 3  │            │ 모델: 요소 · 관계(한 벌)    │
 │ 상자 A  │ │ 상자 A' │ │ 상자 A''│            └─────┬──────┬──────┬──────┘
 └────────┘ └────────┘ └────────┘                  ▼      ▼      ▼
  상자 A 가 세 벌 — 따로 고친다                   뷰 1   뷰 2   뷰 3   (모델에서 골라 낸 부분)
```

- UML 부록 A도 같은 나눔을 적는다. UML 모델은 요소로 이루어지고, 다이어그램은 그 모델의 **일부를 그린 것**이다.
- C4 문서는 도구를 고를 때의 물음에 "Diagramming or modelling?"을 넣고, 큰 시스템에서는 서비스마다 초점을 둔 그림을 여러 장 뽑는 일이 그림 도구로는 어렵고 모델 도구로는 쉽다고 적는다. 아키텍처 모델을 "여러 방식으로 그릴 수 있는 자료 구조"로 보라고 한다.
- Structurizr DSL은 이 방식의 텍스트 도구다(C4 문서의 도구 목록에 모델링 도구로 올라 있다). `model` 블록에 요소와 관계를 한 번 쓰고 `views` 블록에서 어떤 뷰를 뽑을지 적는다.
  - *암시된 관계(implied relationship)*: 하위 요소의 관계에서 상위 요소의 관계를 끌어올린 것. DSL 문서는 이것이 기본으로 켜져 있다고 적는다. 사람이 컨테이너를 쓴다고 적으면 사람이 그 소프트웨어 시스템을 쓴다는 관계가 만들어진다. 같은 두 요소 사이에는 **먼저 적은 것 하나만** 끌어올린다. 둘째 관계까지 위 수준에 보이려면 그 수준에 따로 적어야 한다.
  - 동적 뷰는 정적 모델에 정의된 관계의 **인스턴스**를 보인다(DSL 문서의 dynamic view 절). 그 자리에서 설명을 바꿔 적을 수 있다.

### 실험 A: 모델 하나에서 뷰 다섯 장

쇼핑몰 시스템을 Structurizr DSL로 한 번 쓰고 다섯 뷰를 Mermaid 글로 내보냈다. 모델 부분의 줄기는 아래와 같다(설명 · 기술 · 배포 환경 블록은 줄였다).

```text
workspace "쇼핑몰" {
    model {
        customer = person "고객"
        pg   = softwareSystem "결제 대행사"
        mail = softwareSystem "메일 발송 서비스"
        shop = softwareSystem "쇼핑몰" {
            spa = container "웹 앱" "주문 화면" "TypeScript, React"
            api = container "API 서버" "주문을 받고 결제를 요청한다" "Java, Spring Boot" {
                orderController = component "OrderController"
                orderService    = component "OrderService"
                paymentGateway  = component "PaymentGateway"
                orderRepository = component "OrderRepository"
            }
            db     = container "주문 DB" "주문과 발송 대기 행" "PostgreSQL"
            worker = container "알림 작업자" "발송 대기 행을 읽어 메일을 보낸다" "Java"
        }
        customer -> spa "주문한다" "HTTPS"
        spa -> orderController "주문 API를 부른다" "JSON/HTTPS"
        orderController -> orderService "주문 생성을 맡긴다"
        orderService -> paymentGateway "결제를 요청한다"
        orderService -> orderRepository "주문을 저장한다"
        paymentGateway -> pg "승인을 요청한다" "JSON/HTTPS"
        orderRepository -> db "읽고 쓴다" "JDBC"
        worker -> db "발송 대기 행을 읽는다" "JDBC"
        worker -> mail "메일 발송을 요청한다" "HTTPS"
    }
    views { … 뷰 다섯: systemContext shop · container shop · component api · dynamic shop · deployment shop prod … }
}
```

관계는 아홉 줄을 적었고, 그 가운데 여섯 줄은 가장 낮은 수준(컴포넌트)의 요소에 걸어 적었다. 내보낸 Mermaid 글에서 상자와 화살표만 뽑으면 아래와 같다(HTML 꾸밈과 `style` 줄은 뽑는 스크립트가 뺐다).

(실험, Structurizr 라이브러리 `structurizr-dsl` · `structurizr-export` 6.2.4, JDK 21.0.5 temurin, 2026-12-31 — 결정적. 파서가 찍은 수: `elements=21 relationships=18 views=5`)

```text
== 1-context.mmd — System Context View: 쇼핑몰
  상자  고객 [Person]
  상자  결제 대행사 [Software System]
  상자  메일 발송 서비스 [Software System]
  상자  쇼핑몰 [Software System]
  화살표 고객 -> 쇼핑몰 : 주문한다 [HTTPS]
  화살표 쇼핑몰 -> 결제 대행사 : 승인을 요청한다 [JSON/HTTPS]
  화살표 쇼핑몰 -> 메일 발송 서비스 : 메일 발송을 요청한다 [HTTPS]
  (상자 4 · 화살표 3)
== 2-container.mmd — Container View: 쇼핑몰
  경계  쇼핑몰
  상자  고객 [Person]
  상자  결제 대행사 [Software System]
  상자  메일 발송 서비스 [Software System]
  상자  주문 DB [Container: PostgreSQL]
  상자  알림 작업자 [Container: Java]
  상자  웹 앱 [Container: TypeScript, React]
  상자  API 서버 [Container: Java, Spring Boot]
  화살표 고객 -> 웹 앱 : 주문한다 [HTTPS]
  화살표 웹 앱 -> API 서버 : 주문 API를 부른다 [JSON/HTTPS]
  화살표 API 서버 -> 결제 대행사 : 승인을 요청한다 [JSON/HTTPS]
  화살표 API 서버 -> 주문 DB : 읽고 쓴다 [JDBC]
  화살표 알림 작업자 -> 주문 DB : 발송 대기 행을 읽는다 [JDBC]
  화살표 알림 작업자 -> 메일 발송 서비스 : 메일 발송을 요청한다 [HTTPS]
  (상자 7 · 화살표 6)
== 3-component.mmd — Component View: 쇼핑몰 - API 서버
  경계  쇼핑몰
  경계  API 서버
  상자  결제 대행사 [Software System]
  상자  OrderRepository [Component: Spring Data JPA]
  상자  OrderController [Component: Spring MVC]
  상자  OrderService [Component: Java]
  상자  PaymentGateway [Component: Java, HTTP 클라이언트]
  상자  주문 DB [Container: PostgreSQL]
  상자  웹 앱 [Container: TypeScript, React]
  화살표 웹 앱 -> OrderController : 주문 API를 부른다 [JSON/HTTPS]
  화살표 OrderController -> OrderService : 주문 생성을 맡긴다
  화살표 OrderService -> PaymentGateway : 결제를 요청한다
  화살표 OrderService -> OrderRepository : 주문을 저장한다
  화살표 PaymentGateway -> 결제 대행사 : 승인을 요청한다 [JSON/HTTPS]
  화살표 OrderRepository -> 주문 DB : 읽고 쓴다 [JDBC]
  (상자 7 · 화살표 6)
== 5-deployment.mmd — Deployment View: 쇼핑몰 - 운영
  경계  고객의 브라우저
  경계  앱 서버
  경계  작업 서버
  경계  DB 서버
  경계  PostgreSQL
  상자  웹 앱 [Container: TypeScript, React]
  상자  API 서버 [Container: Java, Spring Boot]
  상자  알림 작업자 [Container: Java]
  상자  주문 DB [Container: PostgreSQL]
  화살표 웹 앱 -> API 서버 : 주문 API를 부른다 [JSON/HTTPS]
  화살표 API 서버 -> 주문 DB : 읽고 쓴다 [JDBC]
  화살표 알림 작업자 -> 주문 DB : 발송 대기 행을 읽는다 [JDBC]
  (상자 4 · 화살표 3)
```

- 관찰 1 — **위 수준의 화살표는 적지 않았는데 생겼다.** "쇼핑몰 → 결제 대행사"와 "API 서버 → 결제 대행사"는 DSL에 없다. `paymentGateway -> pg` 한 줄에서 끌어올려진 암시된 관계다. 적은 관계는 9개인데 모델의 관계는 18개다. 더해진 9개 가운데 6개가 암시된 관계이고, 3개는 배포 환경 블록의 컨테이너 인스턴스 사이에 생긴 관계다. 화살표를 가장 낮은 수준에 한 번 적으면 위 수준의 화살표를 따로 맞춰 적지 않아도 된다. 다만 라벨까지 다 올라오지는 않는다. `orderService -> pg "정산 내역을 받는다"`를 한 줄 더하고 내보내도 컨텍스트 뷰의 "쇼핑몰 → 결제 대행사"는 "승인을 요청한다" 하나뿐이었다.
- 관찰 2 — 수준이 내려갈수록 상자가 바뀐다. 컨텍스트에서 상자 하나였던 "쇼핑몰"이 컨테이너 뷰에서는 경계가 되고 그 안에 컨테이너 넷이 나온다. 컴포넌트 뷰에서는 "API 서버"가 경계가 된다. 한 뷰 안의 상자는 (이웃을 빼면) 같은 수준이다.
- 관찰 3 — 배포 뷰의 상자는 컨테이너 뷰와 같은 넷이지만 경계가 다르다. 컨테이너 뷰의 경계는 "쇼핑몰"(소유)이고 배포 뷰의 경계는 서버와 DB 서버(놓인 자리)다. 바깥 시스템과 사람은 빠졌다.
- 관찰 4 — **이름은 한 곳만 고치면 된다.** DSL의 `"API 서버"`를 `"주문 API"`로 한 줄 바꿔 다시 내보내니, 그 이름이 나오던 네 뷰(컨테이너 · 컴포넌트 · 동적 · 배포)에서 옛 이름이 0줄이 됐다.

동적 뷰는 같은 모델의 관계에 순서를 매긴다. 기본으로는 컨테이너 뷰와 같은 상자 일곱에 화살표 라벨이 `1. 주문 버튼을 누른다` … `6. 주문 확인 메일 발송 요청`처럼 번호를 달고 나온다(커뮤니케이션 꼴). 뷰의 속성 `mermaid.sequenceDiagram`을 켜면 같은 여섯 단계가 아래의 시퀀스 꼴로 나온다(`structurizr-export`의 `MermaidDiagramExporter`).

```text
sequenceDiagram

  participant 1 as 고객<br />[Person]
  participant 5 as 웹 앱<br />[Container: TypeScript, React]
  participant 6 as API 서버<br />[Container: Java, Spring Boot]
  participant 2 as 결제 대행사<br />[Software System]
  participant 11 as 주문 DB<br />[Container: PostgreSQL]
  participant 12 as 알림 작업자<br />[Container: Java]
  participant 3 as 메일 발송 서비스<br />[Software System]

  1->>5: 주문 버튼을 누른다<br />[HTTPS]
  5->>6: POST /orders<br />[JSON/HTTPS]
  6->>2: 카드 승인 요청<br />[JSON/HTTPS]
  6->>11: 주문과 발송 대기 행을 한 트랜잭션으로 저장<br />[JDBC]
  12->>11: 발송 대기 행을 읽는다<br />[JDBC]
  12->>3: 주문 확인 메일 발송 요청<br />[HTTPS]
```

- 관찰 5 — 컨테이너 뷰의 화살표 여섯과 동적 뷰의 화살표 여섯은 **같은 관계**다. 컨테이너 뷰에서는 "API 서버 → 결제 대행사"와 "API 서버 → 주문 DB" 가운데 어느 것이 먼저인지 알 수 없다. 동적 뷰가 셋째 · 넷째 단계로 그 차례를 준다. 메일 발송(다섯째 · 여섯째 단계)을 시작하는 쪽이 API 서버가 아니라 알림 작업자라는 것도 이 뷰에서 읽힌다. 다만 넷째와 다섯째 단계 사이에 시간이 벌어질 수 있다는 것(주문 응답 뒤에 따로 돈다)은 화살표만으로는 드러나지 않아 설명을 적어야 한다.
- 관찰 6 — **정적 모델에 없는 관계는 동적 뷰에 쓸 수 없다.** 넷째 단계를 `spa -> db "주문을 바로 저장"`으로 바꾸자 파서가 멈췄다.

```text
com.structurizr.dsl.StructurizrDslParserException: A relationship between 웹 앱 and 주문 DB does not exist in model at line 62 of …/shop-bad.dsl: spa -> db "주문을 바로 저장"
```

  동작 그림이 구조 그림에 없는 길을 그리는 불일치가 쓰는 시점에 잡힌다. 손으로 그린 시퀀스 다이어그램에는 이런 검사가 없다. 방향까지 막지는 않는다. 모델에 `spa -> api`만 있어도 동적 뷰의 `api -> spa "응답"`은 받아들여졌다(있는 관계를 거꾸로 지나는 응답).
- 하지 않은 것: 내보낸 Mermaid 글을 Mermaid 렌더러로 그려 보지는 않았다(글이 만들어지는 것까지만 봤다).

### 실험 B: 그림과 코드의 불일치를 기계로 잡기

모델이 서로 어긋나지 않아도 **코드와** 어긋날 수 있다. 실험 A의 모델(내보낸 `workspace.json`)에서 컴포넌트 사이의 화살표를 꺼내고, 같은 컴포넌트를 패키지 넷으로 만든 작은 Java 앱의 패키지 의존(`jdeps -verbose:package`)과 견줬다. v1은 모델대로 짠 코드다. v2는 두 곳을 바꿨다. 조회가 저장소를 곧바로 읽고(`OrderController`가 `OrderRepository`를 쓴다), 결제 승인 호출이 `OrderService`에서 빠졌다.

(실험, JDK 21.0.5 temurin의 `javac` · `jdeps`, Python 3.12.3, 2026-12-31 — 결정적)

```text
### v1
모델의 화살표 3 · 코드의 의존 3 · 둘 다에 있는 것 3
exit=0
### v2
모델의 화살표 3 · 코드의 의존 3 · 둘 다에 있는 것 2
  코드에만 있다: shop.web -> shop.persistence
  그림에만 있다: shop.order -> shop.payment
exit=1
```

- 화살표의 **수**는 두 판 모두 3으로 같다. 수만 세면 불일치가 보이지 않고, 집합을 견줘야 보인다.
- "코드에만 있다"는 그림이 숨긴 의존이다([40](../40-codebase-structure/2-summary.md)의 서비스 계층 우회와 같은 꼴). "그림에만 있다"는 그림이 약속했는데 코드에 없는 길이다. 그림을 믿고 "결제는 주문 서비스가 부른다"고 장애를 좇으면 헛짚는다.
- 이 검사는 컴포넌트와 패키지의 대응을 사람이 적어 준 것에 기댄다(스크립트의 표 넉 줄). C4 문서도 컴포넌트가 패키지 · JAR과 한 대 한으로 맞는다는 보장은 없다고 적는다. 대응이 깔끔한 코드베이스에서만 쓸 수 있는 검사다.

## 쓰이는 자료구조·알고리즘

- **트리(포함 계층)** — 소프트웨어 시스템 ⊃ 컨테이너 ⊃ 컴포넌트 ⊃ 코드. "확대"는 트리에서 한 노드를 골라 그 자식을 펼치는 일이다.
- **방향 그래프(관계)** — 요소가 정점, 관계가 라벨 달린 방향 간선이다([data-structure/08-graph](../../data-structure/08-graph/2-summary.md)). 뷰는 이 그래프에서 정점과 간선을 골라 낸 **부분 그래프**다.
- **간선 끌어올리기** — 암시된 관계는 간선 (a, b)에서 a의 조상과 b의 조상을 잇는 간선을 만든다. 두 요소 사이에 이미 관계가 있으면 더 만들지 않는다. 실험 A에서는 적은 관계 9개에서 6개가 더 생겼다(나머지 3개는 배포 인스턴스 사이의 관계).
- **순서 있는 간선 열** — 동적 뷰는 같은 간선들에 번호를 매긴 열이다. 구조(집합)에 순서를 더한 것이다.
- **집합의 차** — 실험 B의 검사는 (모델의 간선 집합) − (코드의 간선 집합)과 그 반대를 구한다. 크기가 같아도 차는 비지 않을 수 있다.

## 적용 — 풀어나가는 법

### 1. 순서

1. **독자와 물음을 적는다.** "새로 온 개발자 — 어떤 앱과 저장소가 있고 어떻게 통신하나"처럼. 이것이 그림의 제목이 된다.
2. **시스템 컨텍스트부터 그린다.** 상자 하나와 이웃. 기술 이름은 넣지 않는다.
3. **컨테이너 다이어그램을 그린다.** 컨테이너마다 기술, 화살표마다 라벨과 프로토콜.
4. **거기서 멈출지 정한다.** 컴포넌트 다이어그램은 값이 있을 때만 그리고, 그린다면 자동 생성이나 불일치 검사(실험 B)를 함께 둔다. 코드 다이어그램은 IDE에 맡긴다.
5. **구조로 답이 안 되는 물음에만 동작 그림을 더한다.** 순서가 중요한 흐름, 나중에 따로 도는 단계가 끼는 흐름, 실패했을 때의 길. 대표 시나리오 몇 개면 된다.
6. **환경마다 배포 다이어그램을 둔다.** 인스턴스 수 · 로드 밸런서 · 복제는 여기에만 적는다.
7. **그림을 저장소에 두고 코드와 같은 PR로 바꾼다.** 구조를 바꾼 결정의 ADR([47](../47-architecture-decision-records/2-summary.md))과 그림의 변경이 같은 커밋에 들어가면, 결정(왜)과 그 결과(지금의 구조)가 함께 남는다.

### 2. 물음으로 그림을 고른다

| 누가 | 무엇을 묻나 | 그림 |
|---|---|---|
| 기획 · 사업 · 새로 온 사람 | 이 시스템은 누가 쓰고 무엇과 이어지나 | 시스템 컨텍스트 |
| 개발자 · 운영자 | 어떤 앱과 저장소가 있고 어떻게 통신하나 | 컨테이너 |
| 그 앱을 고치는 개발자 | 이 앱 안은 어떻게 나뉘나 | 컴포넌트(값이 있을 때) |
| 장애를 보는 사람 · 리뷰어 | 이 기능은 어떤 순서로 지나가나 | 동적 · 시퀀스 |
| 운영자 · 인프라 담당 | 어디에 몇 개 떠 있나 | 배포(환경마다) |
| 여러 시스템을 맡은 사람 | 우리 조직의 시스템들은 어떻게 이어지나 | 시스템 랜드스케이프 |

- arc42 템플릿을 쓰는 팀이면 C4 문서가 적은 대응을 따른다. Context and Scope → 시스템 컨텍스트, Building Block View 1 · 2 · 3수준 → 컨테이너 · 컴포넌트 · 코드. 런타임 뷰(6절)와 배포 뷰(7절)는 동적 · 배포 다이어그램의 자리다.

### 3. 글로 쓴 그림 (Mermaid 시퀀스)

그림을 글로 쓰면 diff와 리뷰가 된다. Mermaid의 시퀀스 다이어그램은 `->>`가 실선 화살표, `-->>`가 점선 화살표, `-)`가 끝이 열린 화살표(문서의 표기로 async)이고 참여자는 처음 나온 차례로 놓인다(Mermaid 13.0.0 문서). 아래는 실험 A의 흐름에 응답과 "따로 돈다"는 설명을 손으로 더한 것이다(렌더러로 그려 보지는 않았다).

```text
sequenceDiagram
  고객->>웹앱: 주문 버튼을 누른다
  웹앱->>API서버: POST /orders
  API서버->>결제대행사: 카드 승인 요청
  결제대행사-->>API서버: 승인 결과
  API서버->>주문DB: 주문 + 발송 대기 행 (한 트랜잭션)
  API서버-->>웹앱: 201 Created
  Note over 주문DB: 여기부터는 알림 작업자가 나중에 따로 돈다
```

- 화살표 모양으로 응답(점선)과 요청(실선)을 가른다. 주문과 발송 대기 행을 한 트랜잭션에 넣는 까닭은 [distributed/16-outbox-and-dual-write](../../distributed/16-outbox-and-dual-write/2-summary.md)가 다룬다.

### 4. 그림을 받았을 때의 점검

C4 문서의 점검표에서 추린 물음이다. "아니오"가 나오면 그림을 고친다.

- 제목이 있는가. 그림의 종류와 범위를 알 수 있는가. 범례가 있는가.
- 요소마다 이름이 있는가. 요소의 종류(추상화 수준)를 알 수 있는가. 무엇을 하는지 알 수 있는가. 기술 선택을 알 수 있는가.
- 화살표마다 의도를 말하는 라벨이 있는가. 라벨이 화살표 방향과 맞는가. 통신 기술을 알 수 있는가.
- 색 · 모양 · 테두리 · 선 모양 · 화살촉의 뜻을 알 수 있는가.

## 장애 시나리오와 대처

### 1. 수준이 섞인 한 장 — 상자가 무엇인지 모른다

- 현상: 그림 한 장에 서버 · 앱 · 클래스 · 테이블 · 팀 이름이 같은 모양의 상자로 놓여 있다.
- 보이는 형태: 회의에서 "이 상자는 서비스예요, 모듈이에요?"가 되풀이된다. 같은 그림을 보고 개발자와 운영자가 다른 결론을 낸다.
- 원인: 상자의 종류를 정하지 않았다(3절). 한 장이 여러 독자의 물음에 답하려 했다(1절).
- 대처: 요소마다 종류를 적는다. 한 장의 상자는 한 수준으로 맞추고 독자가 다르면 장을 나눈다.

### 2. 컨테이너를 Docker 컨테이너로 읽는다

- 현상: 컨테이너 다이어그램에 파드 수 · 로드 밸런서 · 레플리카가 들어간다. 거꾸로 "우리는 Docker를 안 써서 컨테이너 다이어그램이 필요 없다"는 말이 나온다.
- 보이는 형태: 환경마다 그림이 달라져 어느 것이 맞는지 모른다. 스테이징 그림으로 운영 장애를 본다.
- 원인: C4의 컨테이너(실행 단위 — 앱이나 데이터 저장소)와 배포 기반을 섞었다.
- 대처: 컨테이너 다이어그램에는 실행 단위와 통신만 둔다. 인스턴스 수와 기반은 환경마다 배포 다이어그램으로 뺀다(5절). 팀에서 낱말이 계속 걸리면 "애플리케이션 · 저장소"처럼 바꿔 부른다(C4 문서도 낱말을 바꿔도 된다고 적는다).

### 3. 구조 그림만 있어 순서를 모른다

- 현상: 결제는 됐는데 주문 확인 메일이 오지 않았다. 컨테이너 다이어그램에는 API 서버 · 알림 작업자 · 주문 DB · 메일 발송 서비스가 모두 있다.
- 보이는 형태: 그림을 보고도 "메일은 누가 언제 보내나", "결제와 저장 가운데 무엇이 먼저인가"를 코드에서 다시 찾는다. 사람마다 다른 길을 짐작해 엉뚱한 서비스의 로그를 본다.
- 원인: 구조 그림에는 순서와 "나중에 따로 돈다"가 없다(실험 A 관찰 5).
- 대처: 장애 때 되풀이해 묻는 흐름 몇 개만 동적 · 시퀀스 다이어그램으로 남긴다. 따로 도는 자리와 실패했을 때의 길을 설명으로 적는다.

### 4. 그림이 코드와 어긋난다

- 현상: 그림은 "컨트롤러 → 서비스 → 저장소"인데 코드에는 컨트롤러가 저장소를 곧바로 읽는 길이 있다.
- 보이는 형태: 그림의 수정일이 코드 변경보다 한참 오래됐다. 새로 온 사람이 그림대로 이해했다가 리뷰에서 지적받는다. 실험 B의 "코드에만 있다" · "그림에만 있다".
- 원인: 그림과 코드가 다른 곳에서 따로 바뀐다. 빨리 바뀌는 수준(컴포넌트 · 코드)을 손으로 그렸다(4절).
- 대처: 손으로 유지하는 그림은 천천히 바뀌는 위 두 수준으로 줄인다. 컴포넌트 수준은 코드에서 만들어 내거나 CI에서 견준다(실험 B). 의존 규칙 자체를 지키게 하려면 [41](../41-architecture-fitness-rules/2-summary.md)의 아키텍처 규칙 테스트를 쓴다.

### 5. 같은 것이 그림마다 이름이 다르다

- 현상: 컨텍스트 그림에는 "주문 시스템", 컨테이너 그림에는 "Order API", 시퀀스 그림에는 "백엔드"다.
- 보이는 형태: 그림 사이를 오갈 때마다 "이게 그건가요?"를 묻는다. 이름을 바꾼 뒤 일부 그림에만 옛 이름이 남는다.
- 원인: 그림마다 상자를 따로 그렸다(7절).
- 대처: 요소를 한 곳에 정의하고 뷰를 뽑는다(실험 A 관찰 4). 그림 도구를 계속 쓴다면 이름을 바꾸는 PR에서 모든 그림을 함께 고치는 것을 리뷰 항목으로 둔다.

### 6. 라벨 없는 선과 양쪽 화살표

- 현상: 상자 사이의 선에 글이 없고 화살촉이 양쪽에 있다.
- 보이는 형태: "누가 누구를 부르나"를 두고 해석이 갈린다. 한 사람은 의존으로, 다른 사람은 데이터 흐름으로 읽어 방향을 반대로 이해한다.
- 원인: 화살표가 무엇을 뜻하는지(의존 · 데이터 흐름) 정하지 않았고, 관계 둘을 선 하나에 합쳤다.
- 대처: 선 하나에 한 방향 관계 하나. 라벨은 방향과 맞는 동사구로 쓰고 컨테이너 사이에는 프로토콜을 적는다(6절). 화살표의 뜻은 범례에 적는다.

## 핵심 문장

- 그림 한 장은 한 독자의 한 물음에 답한다. 뷰는 이해관계자의 관심사를 다루도록 정한 규칙(뷰포인트)으로 그린 것이다.
- C4는 상자의 종류를 소프트웨어 시스템 · 컨테이너 · 컴포넌트 · 코드 넷으로 고정한다. 컨테이너는 Docker가 아니라 실행 단위(앱이나 데이터 저장소)이고, 컴포넌트는 따로 배포되지 않는다.
- 수준이 낮을수록 빨리 낡는다. 대부분의 팀에는 시스템 컨텍스트와 컨테이너 다이어그램이면 충분하고, 컴포넌트와 코드 수준은 값이 있을 때만, 되도록 자동으로 만든다.
- C4의 구조 그림 넷은 순서 · 동시성 · 인스턴스 수를 말하지 못한다. 그것이 물음일 때만 동적 다이어그램과 배포 다이어그램을 더한다.
- 요소를 한 번 정의하고 뷰를 뽑으면 그림끼리 이름과 화살표가 따로 놀지 않는다. 그림과 코드의 불일치는 따로 견줘야 잡힌다.

## 관련 주제·근거

- 선행
  - [37-architecture-styles](../37-architecture-styles/2-summary.md) — 그림이 보일 구조의 모양
  - [47-architecture-decision-records](../47-architecture-decision-records/2-summary.md) — 구조를 그렇게 정한 까닭의 기록
- 연결
  - [40-codebase-structure](../40-codebase-structure/2-summary.md) — 컴포넌트를 패키지와 가시성으로 만든다
  - [41-architecture-fitness-rules](../41-architecture-fitness-rules/2-summary.md) — 의존 규칙을 빌드에서 지킨다
  - [46-quality-attributes-and-tradeoffs](../46-quality-attributes-and-tradeoffs/2-summary.md) — 뷰마다 다루는 관심사(성능 · 가용성)의 어휘
  - [engineering-practice/11-documentation-practices](../../engineering-practice/11-documentation-practices/2-summary.md) — 문서를 코드처럼 다루기와 신선도
  - [domain-modeling/11-state-machines-in-domain](../../domain-modeling/11-state-machines-in-domain/2-summary.md) · [security/02-threat-modeling](../../security/02-threat-modeling/2-summary.md) — C4가 다루지 않는 상태 기계와 데이터 흐름 다이어그램
- 글·문서
  - Simon Brown, C4 model 공식 사이트 — Introduction · Abstractions(Software system · Container · Component · Code · FAQ) · Diagrams(System context · Container · Component · Code · Dynamic · Deployment · System landscape · Notation · Checklist · FAQ) · FAQ · Tooling <https://c4model.com/>
  - Philippe Kruchten, "Architectural Blueprints — The '4+1' View Model of Software Architecture", IEEE Software 12(6), 1995-11, pp. 42–50 <https://www.cs.ubc.ca/~gregor/teaching/papers/4+1view-architecture.pdf>
  - ISO/IEC/IEEE 42010 공개 해설 사이트, "A Conceptual Model of Architecture Description"(2011년판의 정의와 2022년 2판의 바뀐 점) <http://www.iso-architecture.org/ieee-1471/cm/> — 표준 본문(유료)은 열지 못했다
  - OMG, Unified Modeling Language 2.5.1(formal/2017-12-05) 부록 A "Diagrams" · 부록 B 그림 B.8 · B.12 · 17.8 · 17.9절 <https://www.omg.org/spec/UML/2.5.1/PDF>
  - arc42 문서 3절(Context and Scope) · 5절(Building Block View) · 6절(Runtime View) · 7절(Deployment View) <https://docs.arc42.org/>
  - Structurizr DSL 문서 — Language reference(dynamic view · `!impliedRelationships`) · Cookbook "Implied relationships" <https://docs.structurizr.com/dsl> · 소스 `structurizr-export/…/mermaid/MermaidDiagramExporter.java`(`mermaid.sequenceDiagram` 속성) · 라이브러리 6.2.4(2026-10-26, `changelog-library.md`) <https://github.com/structurizr/structurizr>
  - Mermaid 13.0.0(2026-12-16) 문서 "Sequence diagrams" — 저장소 태그 `mermaid@13.0.0`의 `packages/docs/syntax/sequenceDiagram.md` <https://github.com/mermaid-js/mermaid>
  - ACM/IEEE-CS/AAAI CS2023, Software Engineering 지식 영역 SE-Design — "Structural and behavioral models of software designs" <https://csed.acm.org/wp-content/uploads/2023/09/SE-Version-Gamma.pdf>
- 실험 목록
  - 실험 A — Structurizr DSL로 쓴 모델 하나에서 뷰 다섯(컨텍스트 · 컨테이너 · 컴포넌트 · 동적 · 배포)을 Mermaid로 내보내기, 이름 바꾸기, 같은 두 요소 사이의 둘째 관계와 암시된 관계, 정적 모델에 없는 관계와 거꾸로 가는 응답을 동적 뷰에 쓰기, 시퀀스 꼴 내보내기 — `structurizr-dsl` · `structurizr-export` 6.2.4, JDK 21.0.5 temurin
  - 실험 B — 모델의 컴포넌트 화살표와 `jdeps -verbose:package`의 패키지 의존을 견주기(v1 일치 · v2 불일치 둘) — JDK 21.0.5 temurin, Python 3.12.3
