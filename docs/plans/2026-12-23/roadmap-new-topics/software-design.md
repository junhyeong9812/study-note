# 로드맵의 새 주제 — software-design

새로 쓴 주제마다 한 절씩 적는다(범위 · 이미 있어 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것).

## 57-architecture-views-and-diagrams — 아키텍처 뷰와 그림

### 범위

- 그림 한 장에 전부를 담을 때의 문제(상자와 화살표의 뜻이 정해지지 않는다 · 추상화 수준이 섞인다)와, 뷰가 이해관계자의 관심사에 답하도록 정해진다는 것(ISO/IEC/IEEE 42010의 네 낱말).
- Kruchten의 4+1 뷰(뷰마다의 요소 · 이해관계자 · 관심사, 시나리오가 "+1"인 까닭, 줄여 쓰기).
- C4의 추상화 넷(소프트웨어 시스템 · 컨테이너 · 컴포넌트 · 코드)과 경계(컨테이너는 Docker가 아니다 · 컴포넌트는 따로 배포되지 않는다 · JAR과 패키지), 그림 넷의 범위 · 독자 · 권장 여부 · 낡는 속도.
- 구조 그림과 동작 그림(UML 2.5.1 부록 A의 두 갈래 · 시퀀스와 커뮤니케이션 다이어그램), C4의 보조 그림(동적 · 배포 · 시스템 랜드스케이프), 동작 그림을 몇 장 그리나(C4 · arc42).
- 표기 규칙(제목 · 범례 · 요소의 종류와 기술 · 한 방향 라벨 달린 선), 그림 그리기와 모델 쓰기(모델 하나에서 뷰 여러 장 · 암시된 관계 · 동적 뷰는 정적 관계의 인스턴스).
- 장애 여섯: 수준이 섞인 한 장 · 컨테이너를 Docker로 읽기 · 구조 그림만 있어 순서를 모름 · 그림과 코드의 불일치 · 그림마다 이름이 다름 · 라벨 없는 양쪽 화살표.
- 파일: 정리 글 · 질문 9 · 정답 9 · 단계 학습(절 10 · 새 질문 없음 · 통합 2) · `metadata.md`.
- 읽는 자리: 47(ADR) 뒤, 48(설정과 12-factor) 앞. 폴더 번호는 57이고 영역 목록의 줄에 읽는 자리를 적었다(커리큘럼 정본 12절의 47 줄 아래에 줄을 더하고 README는 생성기로 다시 만들었다 — 생성기는 표에서 이 줄을 그 소절의 끝, 49 아래에 놓는다).

### 이미 있어 뺀 것과 가리킨 글

- C4는 `software-design/40`에 "컴포넌트"의 정의를 가리키는 한 낱말로만 나온다 — 그 정의를 다시 풀지 않고 40의 "by component" 배치가 이 정의를 쓴다고 이었다.
- 의존 규칙을 빌드에서 지키게 하는 것(ArchUnit · jdeps로 본 의존 그래프)은 `software-design/41` — 가리키기만 했다. 이 글의 실험 B는 규칙의 강제가 아니라 그림과 코드의 대조다.
- ADR의 형식과 저장소에 두는 까닭은 `software-design/47` — 그림의 변경을 ADR과 같은 커밋에 넣는다는 한 줄만 썼다.
- 상태 기계 그림(Harel statechart · UML 상태 기계의 표기)은 `domain-modeling/11`, 데이터 흐름 다이어그램과 신뢰 경계는 `security/02`, 문서를 코드처럼 다루기와 신선도는 `engineering-practice/11`, 발송 대기 행(outbox)은 `distributed/16` — 모두 한 줄로 가리켰다.
- 낱말 검색(C4 · 4+1 · arc42 · 시퀀스 다이어그램 · UML · Structurizr · PlantUML · Mermaid): `cs/`에서 이 범위를 다루는 글은 없었고(`software-design/40`의 한 낱말, `domain-modeling/11`의 UML 상태 기계 표기, `quality-standards`의 arc42 사이트 링크뿐), `languages/` · `playground/`에서 걸린 것은 다른 뜻(수식 · 타입 이름)이었다.

### 연 출처(원문을 받아 대조한 것 — 모두 2026-12-31)

- C4 model 공식 사이트(Simon Brown) — 첫 쪽 · Introduction · Abstractions(Software system · Container · Component · Code · Microservices · FAQ) · Diagrams(System context · Container · Component · Code · Dynamic · Deployment · System landscape · Notation · Checklist · FAQ) · FAQ · History · Tooling. 추상화의 정의, 그림마다의 Scope · Primary elements · Intended audience · Recommended, 표기 권고, 낡는 속도, arc42와의 대응을 봤다. <https://c4model.com/>
- Philippe Kruchten, "Architectural Blueprints — The '4+1' View Model of Software Architecture", IEEE Software 12(6), 1995 — 들머리의 물음, 다섯 뷰의 설명, "+1"의 문장, Tailoring, 끝의 요약 표. <https://www.cs.ubc.ca/~gregor/teaching/papers/4+1view-architecture.pdf>
- ISO/IEC/IEEE 42010 공개 해설 사이트 "A Conceptual Model of Architecture Description" — 2011년판의 Stakeholder · Concern · Architecture Viewpoint · Architecture View 정의와 아키텍처 정의의 인용, 2022년 2판의 바뀐 점. <http://www.iso-architecture.org/ieee-1471/cm/>
- OMG UML 2.5.1(formal/2017-12-05) — 부록 A(모델과 다이어그램 · 구조와 동작 다이어그램의 정의 · 분류가 엄격하지 않다는 NOTE), 부록 B 그림 B.8 · B.12(갈래마다의 다이어그램 종류), 17.8 · 17.9절(시퀀스 · 커뮤니케이션 다이어그램). <https://www.omg.org/spec/UML/2.5.1/PDF>
- arc42 문서 3 · 5 · 6 · 7절 — 런타임 뷰의 시나리오 고르는 기준과 후보. <https://docs.arc42.org/>
- Structurizr DSL 문서 — Language reference의 dynamic view 절 · `!impliedRelationships`, Cookbook "Implied relationships". 저장소 `structurizr/structurizr`의 `changelog-library.md`(6.2.4 — 2026-10-26)와 태그 `v2026.10.26`의 `MermaidDiagramExporter.java`(`mermaid.sequenceDiagram` 속성). <https://docs.structurizr.com/dsl> · <https://github.com/structurizr/structurizr>
- Mermaid 저장소 태그 `mermaid@13.0.0`(2026-12-16 — 릴리스 API로 확인)의 `packages/docs/syntax/sequenceDiagram.md` · `c4.md` — 화살표 표기와 참여자의 차례. <https://github.com/mermaid-js/mermaid>
- CS2023 Software Engineering 지식 영역(Gamma 판) SE-Design — "Structural and behavioral models of software designs"가 있음을 봤다. <https://csed.acm.org/wp-content/uploads/2023/09/SE-Version-Gamma.pdf>

### 돌린 실험과 돌리지 못한 것

- 돌렸다 — 실험 A: Structurizr DSL로 쓴 쇼핑몰 모델에서 뷰 다섯을 Mermaid 글로 내보내기(`structurizr-dsl` · `structurizr-export` 6.2.4를 Maven Central에서 받아 JDK 21.0.5로). 이름 한 줄 바꾸기, 정적 모델에 없는 관계를 동적 뷰에 쓰기(파서 오류), 시퀀스 꼴로 내보내기까지. 글의 상자 · 화살표 줄은 내보낸 글에서 스크립트로 뽑은 것이고 돌린 출력과 줄마다 대조했다. 질문 4 · 5의 DSL과 단계 학습의 바꾼 질문(Q4의 화살표 둘)도 같은 도구로 돌려 확인했다.
- 돌렸다 — 실험 B: 모델(`workspace.json`)의 컴포넌트 화살표와 작은 Java 앱 두 판의 `jdeps -verbose:package` 출력을 Python 3.12.3으로 견주기.
- 돌리지 않았다 — Mermaid 렌더러(내보낸 글과 적용 3절의 손으로 쓴 시퀀스 글을 그림으로 그려 보지 않았다 — 브라우저가 필요하다). Structurizr의 화면 도구 · PlantUML도 돌리지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/software-design/47-architecture-decision-records/2-summary.md` "관련 주제·근거"의 원본·연결 — 결정의 결과로 생긴 구조를 보이는 그림: `[57-architecture-views-and-diagrams](../57-architecture-views-and-diagrams/2-summary.md)`.
- `cs/software-design/40-codebase-structure/2-summary.md` 동작·원리 1절의 "(C4 모델의 정의)" 자리나 "관련 주제·근거" — C4의 추상화 넷과 컴포넌트의 경계.
- `cs/software-design/37-architecture-styles/2-summary.md` "관련 주제·근거"의 후속 — 고른 스타일을 누구에게 어느 수준으로 보이나.
- `cs/software-design/41-architecture-fitness-rules/2-summary.md` "관련 주제·근거" — 그림과 코드의 대조(규칙 강제와의 차이).
- `cs/engineering-practice/11-documentation-practices/2-summary.md` "관련 주제·근거" — 아키텍처 그림을 저장소에 글로 두기.

### 확인하지 못한 것

- ISO/IEC/IEEE 42010 본문(유료)은 열지 못했다. 정의와 인용은 공개 해설 사이트의 것이고, 그 사이트의 문장이 표준 본문과 글자까지 같은지는 대조하지 않았다.
- UML 2.5.1의 그림 A.5(분류 그림)는 글로 뽑히지 않아, 갈래마다의 다이어그램 종류는 부록 B의 그림 B.8 · B.12에서 뽑힌 클래스 이름으로 적었다.
- Structurizr의 암시된 관계가 "상위 요소 쪽으로만" 만들어진다는 것은 Cookbook의 설명과 실험(질문 5의 모델에서 웹 앱 → 주문 DB가 생기지 않음)으로 본 것이고, 전략 클래스의 소스는 읽지 않았다.
- Mermaid 글은 그려 보지 않았다. 적용 3절의 시퀀스 글에서 한글 이름을 참여자 이름으로 그대로 쓴 것이 13.0.0에서 그려지는지는 확인하지 않았다.
- 실험 B의 대조는 컴포넌트와 패키지를 손으로 맞춘 작은 예다. Structurizr의 컴포넌트 찾기 모듈(`structurizr-component`)로 코드에서 컴포넌트를 만들어 내는 길은 돌리지 않았다.
- CS2023 문서에서는 해당 항목의 제목만 확인했다(풀이 글은 없다).

### 출처 대조

"해결하는 문제"부터 실험 B까지의 문장 · 표의 줄 189개(마침표와 표의 줄로 기계로 센 수)를 새로 받은 원문과 다시 돌린 실험에 대조했다(c4model.com 20쪽 · Kruchten 논문 · 42010 해설 사이트 · UML 2.5.1 부록 A · B와 17.8 · 17.9절 · arc42 · Structurizr DSL 문서 · Mermaid 13.0.0 문서 · CS2023). 실험 A · B는 다시 돌려 같은 출력을 얻었다. 고친 것은 아홉 가지다. 관계 18개를 모두 암시된 관계로 읽히게 적은 것(적은 것 9 + 암시된 것 6 + 배포 인스턴스 사이 3), "위 수준의 그림이 어긋날 수 없다"는 단정(문서와 실험 모두 같은 두 요소 사이에는 먼저 적은 관계 하나만 끌어올린다), 모델에 없는 관계를 쓸 수 없다는 설명에 빠진 예외(거꾸로 가는 응답은 받아들인다), 뷰가 그림 · 표 · 글을 담는다는 근거 없는 문장, 4+1 요약 표에서 빠진 관심사 둘, 코드 다이어그램 권고의 예외, 배포 다이어그램의 대상, 비동기가 "순서 번호가 끊기는 자리"로 보인다는 말(실험의 동적 뷰에서는 번호가 이어진다), 순서와 인스턴스 수를 말하지 못하는 것을 모든 구조 그림으로 넓힌 문장(UML은 배포 다이어그램도 구조 쪽에 둔다). 남은 약한 곳은 위 "확인하지 못한 것" 그대로다(42010 본문 · Mermaid 렌더링).
