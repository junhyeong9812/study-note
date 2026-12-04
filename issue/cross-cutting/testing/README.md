# testing — 초록불의 증거력

테스트와 측정이 결함 유무를 제대로 말해 주는지에 관한 패턴이다.\
공통 원리: **초록불은 그 테스트가 실패할 수 있었을 때만 증거다** — 환경이 실행 환경을 재현하고, 격리돼 있고, 도구 기본값을 이해하고 있어야 한다.

## 공통 원리

```
  코드 결함 있음 ──▶ 테스트 ──▶ 초록?
                       │
                       ├─ 무단언·약한 단언·수집 누락  → 위장 초록
                       ├─ 검증 환경 ≠ 실행 환경       → 무관한 결과
                       ├─ 공유 상태·시드·스케줄링     → 비결정
                       └─ 도구 기본값 오해            → 검사 안 됨
                                  ▼
            "통과" ≠ "검증" — 실패 재현부터 확인
```

## 패턴 카드

- [green-masking](green-masking/) — 초록불은 테스트가 실패할 수 있었을 때만 증거다 — 무단언·약한 단언·수집 누락·캐시된 결과·표현 못 하는 픽스처·버그를 고정한 기대값은 결함을 통과시키므로 뮤테이션·대조군으로 이빨을 확인한다.
- [performance-measurement-validity](performance-measurement-validity/) — 측정값이 유효하려면 생존자 편향·JIT 워밍업·수렴 전 캐시·생성기 자체의 자원 한계·데이터 부재를 배제해야 한다.
- [property-test-cost-budget](property-test-cost-budget/) — 무작위·속성 테스트 비용은 케이스 × 단계 × 단계당 검사(+ 실패 뒤 축소)의 곱이고 구조 크기는 매개변수가 정한다 — 비싼 극단값은 결정적 단위 테스트로 옮기고 무거운 스모크는 release로, 축소는 실패할 때만 지불하는 비용임을 안다.
- [reconcile-across-vantage-points](reconcile-across-vantage-points/) — 같은 자리에서 센 두 수는 그 자리에 닿지 않은 것을 함께 빠뜨려 대조가 조용히 맞는다 — 서버가 받은 일과 처리 코드가 본 일은 다르고(실행기 큐에서 취소된 호출은 처리 코드에 닿지 않는다), 넣은 장애가 일어났는지는 넣은 쪽의 셈으로 확인되지 않으므로, 선의 양 끝(보낸 쪽과 받은 쪽, 일을 한 쪽과 결과를 본 쪽)의 수를 견주고 같은 자리 대조를 남기면 그 자리의 빠짐 경로를 런타임 소스로 확인해 한계로 적는다.
- [test-isolation-and-determinism](test-isolation-and-determinism/) — 테스트 결과가 코드가 아니라 환경(공유 상태 디렉토리·재사용 컨테이너·시드 상수·스레드 스케줄링)에 좌우되지 않게 격리하고 happens-before를 보장한다.
- [test-tool-default-semantics](test-tool-default-semantics/) — 테스트 도구의 기본 의미(비선점 타임아웃·중첩 클래스 섀도잉·mock 패치 경로·호이스팅·lifespan 미실행·로거 비활성화)는 직관과 달라 테스트가 소실·무한 대기·무효화된다.
- [verification-environment-parity](verification-environment-parity/) — 검증 환경(헤드리스 모드·jsdom·H2·standalone MockMvc·빌드 스테이지·curl)이 실행 환경을 재현하지 않으면 테스트는 결함 유무와 무관한 결과를 낸다 — 실제 경로·실 DB로 검증한다.

> 이 폴더의 메타 태그: `silent-failure`(1) · `resource-bounding`(1) · `test-reliability`(6) — 태그별 전체 목록은 [issue 태그 역인덱스](../../README.md#태그-역인덱스).
