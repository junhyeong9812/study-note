# reliability/56-configuration-change-safety — 설정 변경의 안전: 검증·단계적 반영·되돌리기, 전역 즉시 반영의 위험 — 정리 (힌트)

## 해결하는 문제

[software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md)는 설정을 코드와 나누는 법을 다루고, 장애 5에서 "설정 변경도 새 릴리스로 만들고 되돌릴 수 있게 한다"를 한 줄로 적는다. [23-deployment-strategies](../23-deployment-strategies/2-summary.md)는 코드를 조금씩 내보내고 되돌리는 법을, [24-feature-flag-lifecycle](../24-feature-flag-lifecycle/2-summary.md)는 실행 중 바뀌는 설정 가운데 플래그의 수명을 다룬다.\
이 노트는 그 사이의 빈자리를 채운다. 설정 값 하나를 바꾸는 일이 운영 중인 서버 전체에 닿기까지 어떤 길을 지나고, 그 길의 어디에서 검증하고 멈추고 되돌리는가. 여기서 정한 반영 절차는 [26-incident-response-and-postmortem](../26-incident-response-and-postmortem/2-summary.md)의 완화(되돌리기)와 [51-cells-stamps-and-blast-radius](../51-cells-stamps-and-blast-radius/2-summary.md)의 피해 범위 줄이기로 이어지고, [53-reliability-incidents](../53-reliability-incidents/2-summary.md)의 CrowdStrike 사건을 읽는 틀이 된다.

```text
 코드를 바꿀 때                                   설정을 바꿀 때 (절차가 없으면)
 리뷰 → 빌드 → 테스트 → 카나리 → 단계 배포          값 하나 수정 → 저장
 문제가 보이면 그 단계에서 멈춘다                   → 몇 초 뒤 전 서버가 새 값으로 돈다
 피해: 카나리가 받은 몫                            피해: 전부, 같은 시각에
```

- *설정 변경(configuration push)*: 실행 파일은 그대로 두고 그 동작을 정하는 값·규칙·데이터를 바꿔 내보내는 일. 플래그 값, 라우팅·방화벽 규칙, 한도 값, 탐지 규칙 파일이 여기에 든다.
- *전역 즉시 반영*: 변경이 단계 없이 모든 대상에 한꺼번에 닿는 반영 방식.
- *직전 정상본(last-known-good)*: 받는 쪽이 마지막으로 검사에 통과시켜 쓰고 있던 설정. 새 설정이 검사에 떨어지면 돌아갈 자리다.

설정 변경이 사고의 큰 몫을 차지한다는 집계가 둘 있다.

- Google: 2010~2017년 포스트모템의 장애 방아쇠 상위 여덟 가운데 바이너리 배포가 37%, 설정 배포가 31%다(The Site Reliability Workbook 부록 C, 표 C-1).
- Facebook: 석 달 동안의 큰 사고를 손으로 분류했더니 16%가 설정 관리와 관련됐다(Tang 외, SOSP 2015, 6.4절).

쉬운 예: 건물의 배전반이다. 벽을 새로 세우는 공사(코드 배포)는 허가와 단계가 있지만, 배전반의 스위치(설정)는 한 번 내리면 건물 전체가 바로 꺼진다. 스위치가 쉬워서 위험하다.\
똑같은 구조다.\
실무 예: 전 서버가 구독하는 설정 저장소의 값 하나를 고치면 몇 초 안에 모든 인스턴스가 새 값을 읽는다. 그 값이 코드의 한도를 넘거나 코드가 한 번도 가 보지 않은 경로를 켜면, 카나리도 단계도 없이 전체가 같은 순간에 실패한다.

## 동작·원리

### 1. 설정 변경이 코드 변경보다 위험해지는 까닭

설정은 코드와 같은 힘을 갖는데 지나는 길이 짧다. The Site Reliability Workbook 14장은 차이를 이렇게 적는다. 코드로 기능을 바꾸는 일은 작은 변경·코드 리뷰·테스트를 거치는 길고 품이 드는 과정인데, 설정 옵션 하나는 기능을 크게 바꿀 수 있고(나쁜 방화벽 규칙 하나가 자기 시스템에서 자신을 잠가 버린다), 설정은 흔히 테스트되지 않거나 테스트할 수 없는 환경에 산다.

| | 코드 변경 | 설정 변경(절차가 없을 때) |
|---|---|---|
| 바꾸는 데 드는 시간 | 빌드와 단계 배포를 다 거쳐야 한다 | 저장하면 몇 초 안에 닿는다(3절의 14.5초, Cloudflare의 "within seconds") |
| 거치는 검사 | 리뷰·테스트·카나리 | 없거나 문법 검사뿐 |
| 닿는 범위 | 단계마다 일부 | 구독하는 전부 |
| 급할 때 | 느려서 못 쓴다 | 빨라서 사고 대응에 쓴다 |

- 표의 마지막 줄이 맞바꿈이다. 설정이 빠른 것은 장점이다. Workbook 14장은 설정을 "시스템 동작을 바꾸는 사람-컴퓨터 인터페이스"로 풀고, SRE가 배포·성능 조정·사고 대응에서 이것을 쓴다고 적는다. 사고 중에 킬 스위치를 내리는 길과 사고를 내는 길이 같은 길이다.
- Cloudflare는 2025년의 두 장애 뒤에 낸 글(2025-12-19)에서 같은 틈을 적었다. 소프트웨어 판은 여러 게이트를 지나 일부 트래픽부터 나가고 이상이 보이면 사람 손 없이 되돌려지는데, 설정 변경에는 그 방법을 쓰지 않았고 값이 즉시 바뀌었다. 같은 글은 설정을 몇 초 만에 전역에 반영하는 능력이 "쓸모는 많지만 꼭 필요한 경우는 드물다"고 적는다.

### 2. 안전한 반영의 세 성질

Workbook 14장 "Safe Configuration Change Application"은 설정 변경이 안전하려면 세 성질이 있어야 한다고 적는다.

```text
 ① 단계적으로 내보낼 수 있다      전부 아니면 전무(all-or-nothing)를 피한다
 ② 되돌릴 수 있다                위험하다고 드러나면 이전 설정으로
 ③ 조종을 잃지 않는다            운영자가 손을 쓸 수 없게 되는 변경이면 자동으로 되돌린다(적어도 진행을 멈춘다)
```

- ①의 까닭: 조금씩 내보내면 문제를 알아채고, 100% 장애가 되기 전에 멈출 수 있다. 같은 장은 Kubernetes가 소프트웨어든 설정이든 파드를 한꺼번에 바꾸지 않고 롤링 업데이트를 쓰는 것을 예로 든다.
- ②의 까닭: 되돌리기는 임시 수정보다 장애를 빨리 줄인다. 임시 수정이 상황을 낫게 한다는 확신은 본래 더 낮다(같은 장).
- ②의 조건: 설정이 **밀폐(hermetic)** 여야 한다.
  - *밀폐된 설정*: 그 판 하나만 있으면 동작이 정해지는 설정. 판 밖의 바뀔 수 있는 자원을 가리키지 않는다.
  - 같은 장의 예: 버전 관리에 든 설정이 네트워크 파일 시스템의 데이터를 가리키면 밀폐가 아니다. 설정의 판을 되돌려도 가리키던 데이터는 되돌아가지 않는다.
- ③의 예(같은 장): 데스크톱에서 화면 해상도를 바꾸면 카운트다운이 뜨고, 확인하지 않으면 원래대로 돌아간다. 잘못된 설정이 되돌리는 화면 자체를 못 보게 만들 수 있어서다. 방화벽 규칙으로 자신을 막아 버리는 것이 같은 종류다.
- 같은 장은 이 원칙이 설정에만 해당하지 않고, 바이너리 교체나 새 데이터 세트 반영에도 그대로 적용된다고 맺는다.

### 3. 변경이 지나는 길 — 게이트 넷

```text
 사람·자동화가 고친다
   │
   ▼ ① 정적 검증      문법 → 스키마 → 의미(불변식)             반영 전에, 기계가
   ▼ ② 리뷰와 판 기록  누가·무엇을·언제. 판마다 ID               되돌릴 대상이 생긴다
   ▼ ③ 단계적 반영     소수 → 관찰(bake) → 판정 → 넓힘           운영에서, 일부만
   ▼ ④ 받는 쪽 검사    읽은 설정을 다시 검사, 떨어지면 직전 정상본   마지막 방어
 운영 전체
```

- *bake*: 한 단계에 반영한 뒤 다음 단계로 넘어가기 전에 지켜보는 시간. 이 노트는 단계마다의 관찰 시간을 이렇게 부른다(AWS AppConfig의 bake time은 100% 반영 뒤의 감시 시간이다 — 적용 3절).
- Facebook의 Configerator가 이 길의 실례다(Tang 외, SOSP 2015, 3.3절). 설정 오류를 막는 수단으로 다섯을 든다. 불변식을 지키는 validator, 설정 프로그램과 생성된 JSON 양쪽의 코드 리뷰, 수동 테스트, 자동 통합 테스트, 자동 카나리 테스트.
  - validator는 컴파일러가 그 타입의 설정마다 자동으로 부른다(3.1절). 논문의 예에서는 스케줄러 팀이 스키마와 validator를 함께 내놓아, 다른 팀이 쓴 설정이 스케줄러를 깨지 않게 한다.
  - 카나리는 설정마다 딸린 canary spec이 정한다. 예: 1단계는 서버 20대, 2단계는 수천 대짜리 클러스터 하나. 단계마다 대상 서버·건강 지표·통과 조건을 적는다. 조건의 예는 "새 설정을 쓰는 서버의 클릭률이 옛 설정을 쓰는 서버보다 x% 넘게 낮지 않다"이다. 같은 시각의 대조군과 견주는 까닭은 [23](../23-deployment-strategies/2-summary.md) 6절.
  - 값: 자동 카나리 테스트에 약 10분이 든다. 논문은 새 설정에서 애플리케이션이 건강한지 믿을 만하게 정하려면 이 시간이 필요하다고 적는다. 그 뒤 커밋에서 전 서버 도달까지의 베이스라인은 약 14.5초다(6.3절).
- AWS는 설정을 코드와 같은 장치로 내보낸다고 적는다(Builders' Library "Automating safe, hands-off deployments"). 실행 중 바뀔 수 있는 설정 값(API 속도 한도 상향·피처 플래그)은 전용 설정 파이프라인으로 자동 배포하고, 운영에서 문제를 일으키면(예: 설정 파일을 파싱하지 못함) 자동으로 되돌린다.

### 4. 검증이 잡는 것과 못 잡는 것 — 결함의 세 종류

Facebook 논문은 설정 관련 사고를 셋으로 나눴다(6.4절).

| 종류 | 비율 | 예(논문) | 주로 잡는 게이트 |
|---|---|---|---|
| I. 흔한 설정 오류 | 42% | 오타, 범위를 벗어난 값, 틀린 클러스터를 가리킴 | ① 정적 검증 · ② 리뷰 |
| II. 미묘한 설정 오류 | 36% | 부하에서만·장애 중에만 드러남, 나비 효과 | ③ 단계적 반영(충분한 규모와 시간) |
| III. 올바른 설정이 코드 버그를 드러냄 | 22% | 설정은 맞는데 새 코드 경로가 켜져 경합 버그 발생 | ③ 단계적 반영 · ④ 받는 쪽 |

- "주로 잡는 게이트" 열은 논문의 문장(I은 더 꼼꼼한 리뷰가 도움 된다 · II는 미리 내다보기 어렵다 · III의 원인은 설정이 아니라 코드에 있다 · 세 종류 모두 더 나은 카나리가 도움 된다)을 3절의 길에 놓은 해석이다.
- 논문의 세 사례가 게이트마다의 한계를 보인다.
  - 스키마와 코드의 판 불일치: 엔지니어가 클라이언트 코드와 설정 스키마를 함께 고쳤는데 코드가 릴리스에서 빠졌다. 닷새 뒤 새 스키마의 설정을 커밋했다. 카나리가 서버 20대에만 반영하고 나머지와 에러 로그를 견줘 로그 폭증을 잡았고, 반영을 중단해 장애를 막았다.
  - 카나리를 사람이 덮어씀: 카나리가 인스턴스 크래시로 변경을 거절했다. 엔지니어는 오탐이라 보고 거절을 덮어써 반영했고 크래시가 늘었다. 설정은 옳았지만 새 코드 경로의 경합 버그를 건드렸다(III형).
  - 규모에서만 보이는 부하: 모바일 요청을 드문 코드 경로로 보내는 설정 오류가 뒤쪽 저장소에 부하를 몰았다. 카나리는 적은 수의 서버에서만 돌아 잡지 못했고, 전체에 반영된 뒤에야 지연이 드러났다. 그 뒤 수천 대짜리 클러스터 단계를 더했다.
- 기계가 만든 설정도 입력이다. Cloudflare의 2025-11-18 장애에서 문제의 파일은 사람이 쓴 것이 아니라 5분마다 질의로 생성되는 파일이었다(장애 1). 후속 조치의 첫 줄이 "Cloudflare가 생성한 설정 파일의 수용을 사용자가 만든 입력과 같은 방식으로 단단하게 한다"이다.

### 5. 받는 쪽의 방어 — 검사하고, 통째로 바꾸고, 직전 정상본을 남긴다

①~③을 다 지나도 나쁜 설정은 도착한다. 마지막 방어는 설정을 읽는 프로세스에 있다.

```text
 새 설정 도착 ─▶ 따로 읽어 들인다 ─▶ 검사(형식·한도·범위)
                                      │ 통과            │ 실패
                                      ▼                 ▼
                              참조 하나를 교체       버린다 + 거절 수를 지표로
                              (요청은 옛것 아니면      직전 정상본으로 계속 돈다
                               새것만 본다)
```

- nginx가 이 꼴이다. HUP 신호를 받으면 master 프로세스가 먼저 문법이 맞는지 검사하고 새 설정을 적용해 본다(로그 파일과 새 listen 소켓 열기). 실패하면 변경을 되돌리고 옛 설정으로 계속 일한다. 성공하면 새 worker를 띄우고 옛 worker에게 우아하게 끝내라고 알린다(nginx 문서 "Controlling nginx").
- Kubernetes는 볼륨으로 넣은 설정 파일을 통째로 바꾼다. `AtomicWriter`는 새 내용을 시각이 붙은 새 디렉터리에 다 쓴 뒤, 그 디렉터리를 가리키는 임시 심볼릭 링크 `..data_tmp`를 만들어 `..data`로 `rename`한다. 소스 주석은 "rename is atomic"이라고 적는다(`pkg/volume/util/atomic_writer.go`). 여러 파일이 한 번에 같은 판으로 바뀐다.
  - `rename`의 원자성과 크래시 때의 조건은 [os/24-fsync-and-durability](../../os/24-fsync-and-durability/2-summary.md).
- 설정 시스템이 죽어도 받는 쪽은 돈다. Configerator의 프록시는 받은 설정을 디스크 캐시에 두고, 프록시가 죽으면 애플리케이션이 캐시를 직접 읽는다. 논문은 설정이 캐시에 있는 한(오래됐더라도) 저장소·분배 계층·프록시가 전부 죽어도 애플리케이션이 설정을 읽을 수 있다고 적는다(3.4절).
- 검사에 떨어졌을 때 무엇을 할지는 미리 정한다. Cloudflare는 계획에서 설정 파일이 깨졌거나 범위를 벗어나면(예: 특징 수 상한 초과) 요청을 버리지 않고, 오류를 기록한 뒤 알려진 정상 상태로 돌아가거나 점수 없이 트래픽을 통과시키겠다고 적었다(2025-12-05 글). 서비스에 따라 고객이 fail-open과 fail-closed를 고르게 할 수 있다는 말도 함께 있다.
  - fail-open은 판정을 못 하면 통과시키는 동작, fail-closed는 막는 동작이다. 정의와, 보안 통제에서는 fail-closed가 기본인 까닭은 [security/01-security-principles](../../security/01-security-principles/2-summary.md).
  - 직전 정상본으로 계속 도는 것은 둘 사이의 셋째 길이다. 판정을 포기하지도 서비스를 멈추지도 않고, 한 판 전의 규칙으로 판정한다.

### 6. 실험: 반영 방식 × 결함의 종류

3~5절의 선택이 낳는 결과를 세어 보는 모형을 Python으로 돌렸다. 실제 설정 시스템을 돌린 것이 아니다. 시간은 가상 시간(1틱 = 1초)이다.

- 대상: 인스턴스 1000대. 반영·되돌리기 명령이 닿는 데 5초, 실패가 시작된 뒤 건강 판정이 알아채는 데 60초.
- 반영 방식 셋: 전역 즉시 / 1% → 10% → 50% → 100% 단계에 bake 30초 / 같은 단계에 bake 300초. 실패를 알아채면 멈추고 되돌린다.
- 결함 셋: (가) 받자마자 실패한다(코드의 한도를 넘는 값) · (나) 새 설정으로 120초 돈 뒤에 실패한다 · (다) 새 설정이 전체의 30%를 넘어야 실패한다(공유 백엔드 과부하).
- "받는 쪽 검사"는 5절의 방어다. 형식·한도로 알 수 있는 (가)만 걸러 내고 직전 정상본으로 계속 돈다.

```python
if rollback_at is None and done_at is None and t >= next_at:     # 다음 단계로 넓힌다
    stage += 1
    if stage == len(stages): done_at = t
    else:
        upto = int(FLEET * stages[stage])
        for i in range(upto):
            if got[i] is None: got[i] = t + PROPAGATE
        next_at = t + PROPAGATE + bake
```

(실험, Python 3.12.7 · Linux 7.0, 2026-12-23 — 세 번 돌려 출력이 같았다)

```text
환경: 인스턴스 1000대, 단계 1% -> 10% -> 50% -> 100%, 알아채기 60초, 전파 5초, 실패가 보이면 멈추고 되돌린다
결함 없음        | 전역 즉시      | 가장 많이 실패    0대 | 실패 대·초     0 |  35초에 반영 끝
결함 없음        | 단계 · bake  30초 | 가장 많이 실패    0대 | 실패 대·초     0 | 140초에 반영 끝
결함 없음        | 단계 · bake 300초 | 가장 많이 실패    0대 | 실패 대·초     0 | 1220초에 반영 끝
가 한도 초과      | 전역 즉시      | 가장 많이 실패 1000대 | 실패 대·초 65000 |  65초에 되돌림(전체 반영 뒤)
가 한도 초과      | 단계 · bake  30초 | 가장 많이 실패  100대 | 실패 대·초  3350 |  65초에 되돌림(반영 도중)
가 한도 초과      | 단계 · bake 300초 | 가장 많이 실패   10대 | 실패 대·초   650 |  65초에 되돌림(반영 도중)
가 + 받는 쪽 검사  | 전역 즉시      | 가장 많이 실패    0대 | 실패 대·초     0 |  35초에 반영 끝(거절 1000대)
가 + 받는 쪽 검사  | 단계 · bake  30초 | 가장 많이 실패    0대 | 실패 대·초     0 | 140초에 반영 끝(거절 1000대)
가 + 받는 쪽 검사  | 단계 · bake 300초 | 가장 많이 실패    0대 | 실패 대·초     0 | 1220초에 반영 끝(거절 1000대)
나 늦게 드러남    | 전역 즉시      | 가장 많이 실패 1000대 | 실패 대·초 65000 | 185초에 되돌림(전체 반영 뒤)
나 늦게 드러남    | 단계 · bake  30초 | 가장 많이 실패  100대 | 실패 대·초  3350 | 185초에 되돌림(전체 반영 뒤)
나 늦게 드러남    | 단계 · bake 300초 | 가장 많이 실패   10대 | 실패 대·초   650 | 185초에 되돌림(반영 도중)
다 규모에서만     | 전역 즉시      | 가장 많이 실패 1000대 | 실패 대·초 65000 |  65초에 되돌림(전체 반영 뒤)
다 규모에서만     | 단계 · bake  30초 | 가장 많이 실패 1000대 | 실패 대·초 47500 | 135초에 되돌림(반영 도중)
다 규모에서만     | 단계 · bake 300초 | 가장 많이 실패  500대 | 실패 대·초 32500 | 675초에 되돌림(반영 도중)
```

- *실패 대·초*: 실패한 인스턴스 수를 초마다 더한 값. 1000대가 65초 실패하면 65000이다.
- 단계의 값은 시간이다. 결함이 없을 때 반영이 끝나는 시각이 35초 → 140초 → 1220초로 는다.
- (가): 전역 즉시는 1000대가 65초 실패했다. bake 30초 단계는 100대에서 멈췄고, bake 300초 단계는 10대에서 멈췄다. bake(30초)가 알아채는 시간(60초)보다 짧으면 판정이 나오기 전에 다음 단계로 넘어간다.
- (가) + 받는 쪽 검사: 어느 방식이든 실패 0이다. 다만 "반영 끝"이라고 나왔는데 1000대 모두가 새 설정을 거절했다. 반영 시스템이 "보냈다"만 세면 이 상태를 성공으로 본다(장애 5).
- (나): bake 30초 단계는 140초에 "문제 없음"으로 전체 반영을 끝냈고, 결함은 그 뒤에 드러났다. 그래도 100대에서 그친 것은 먼저 받은 인스턴스가 먼저 실패해, 뒤에 받은 인스턴스가 실패하기 전에 되돌렸기 때문이다. bake 300초 단계는 첫 단계의 10대에서 잡았다.
- (다): 1%·10% 단계는 아무것도 보지 못했다. bake 300초 단계는 50%에서 멈춰 500대, bake 30초 단계는 알아채기 전에 100%로 넘어가 1000대가 실패했다. 작은 카나리가 통과했다는 것은 규모에서만 드러나는 결함에 대해 아무것도 말해 주지 않는다(4절의 셋째 사례).

### 7. 실험: 읽는 중에 바뀌는 설정 파일

설정 파일(약 170KB의 JSON)을 2000번 바꿔 쓰는 동안 다른 스레드가 쉬지 않고 읽게 했다. 실제 파일과 실제 스레드로 돌렸다. 쓰는 방법은 둘이다. 같은 파일을 열어 덮어쓰기, 옆에 다 쓴 뒤 `os.replace`(rename)로 이름 바꾸기.

(실험, Python 3.12.7 · Linux 7.0 · ext4, 2026-12-23 — 세 번 돌린 범위)

```text
덮어쓰기       | 읽기  5392번 | 온전  1165 | 빈 파일 3404 | 잘린 JSON  809 | 판이 섞임  14
쓰고 이름 바꾸기 | 읽기  5398번 | 온전  5398 | 빈 파일    0 | 잘린 JSON    0 | 판이 섞임   0
```

- 위는 첫 실행의 출력이다. 세 번의 범위: 덮어쓰기에서 읽기 4858\~5473번 가운데 온전 1042\~1254 · 빈 파일 2719\~3555 · 잘린 JSON 809\~881 · 판이 섞임 4\~14. 이름 바꾸기는 세 번 모두 온전하지 않은 읽기가 0이었다.
- 수는 기계의 부하에 따라 달라진다. 같은 날 같은 코드를 따로 세 번 더 돌렸을 때 덮어쓰기는 읽기 4328\~5132번 가운데 온전 1303\~1360 · 빈 파일 2041\~2804 · 잘린 JSON 932\~975 · 판이 섞임 2\~5로 위의 범위를 벗어났다. 세 가지 깨진 모습이 모두 나오고 이름 바꾸기에서는 하나도 나오지 않는다는 것은 여섯 번 모두 같았다.
- 덮어쓰기에서 읽는 쪽은 세 가지 깨진 모습을 봤다. 빈 파일(여는 순간 길이가 0이 된다), 중간에서 끊긴 JSON, 그리고 **문법은 맞는데 앞쪽은 이전 판이고 뒤쪽은 다음 판인 파일**이다. 마지막 것은 파서가 잡지 못한다. 읽기가 두 번의 쓰기에 걸쳤고 두 판의 길이가 같았을 때 나온다.
- 받는 쪽이 "파싱에 실패하면 기본값으로 뜬다"로 짜여 있으면 앞의 두 경우가 곧 기본값으로 도는 인스턴스다. 기본값의 위험은 [24](../24-feature-flag-lifecycle/2-summary.md) 3절.
- 그래서 설정 파일은 통째로 바꾸고(5절의 AtomicWriter), 내용에 판 번호나 체크섬을 넣어 읽는 쪽이 한 판인지 확인한다.

### 8. 설정이 실제로 적용되는 때 — 재시작이 있어야 하는 설정, 실행 중 바뀌는 설정

"설정을 바꿨다"와 "프로세스가 새 설정으로 돈다"는 다른 사건이다. Kubernetes의 ConfigMap이 그 차이를 잘 보인다(Kubernetes 문서 "ConfigMaps").

| 넣는 방법 | ConfigMap을 고치면 |
|---|---|
| 환경 변수 | 자동으로 갱신되지 않는다. 파드를 다시 시작해야 한다 |
| 볼륨으로 마운트한 파일 | 결국 갱신된다. 지연은 kubelet 동기화 주기 + 캐시 전파 지연까지 |
| `subPath`로 마운트한 파일 | 갱신을 받지 않는다 |
| `immutable: true` | 내용을 고칠 수 없다. 지우고 새로 만든다(v1.21 stable) |

- 볼륨 파일이 바뀌어도 프로세스가 다시 읽지 않으면 동작은 그대로다. 파일을 다시 읽는 것은 애플리케이션의 일이다.
- 두 방식은 안전과 속도를 맞바꾼다.
  - 재시작이 있어야 하는 설정: 파드 템플릿이 바뀌어야 롤아웃이 일어난다. Helm 문서는 ConfigMap만 바뀌고 Deployment의 spec이 그대로면 애플리케이션이 옛 설정으로 계속 돌아 배포가 불일치 상태가 된다고 적고, 설정 파일의 `sha256sum`을 파드 템플릿의 annotation에 넣는 방법을 든다. 이렇게 하면 설정 변경이 롤링 업데이트가 되고, 23의 단계·probe·되돌리기를 그대로 쓴다. 대신 반영이 느리다.
  - 실행 중 바뀌는 설정: 재시작 없이 빠르게 닿는다. 대신 배포의 게이트를 지나지 않으므로 3절의 게이트를 설정의 길에 따로 만들어야 한다.
- `immutable` ConfigMap은 이름에 판을 넣어 새로 만들고 파드 템플릿이 새 이름을 가리키게 하는 방식과 짝이다. 문서는 장점으로 "애플리케이션 장애를 낼 수 있는 실수(또는 원치 않는) 갱신에서 지켜 준다"를 든다. 되돌리기는 이전 이름을 다시 가리키는 것이 된다(2절의 밀폐).

## 쓰이는 자료구조·알고리즘

- **참조 하나의 원자적 교체(copy-on-write)** — 새 설정을 옆에 다 만든 뒤 가리키는 참조만 바꾼다. 읽는 쪽은 옛것 아니면 새것만 본다. 메모리에서는 `AtomicReference`(적용 2절 — 가시성 보장은 [language/13-language-memory-model](../../language/13-language-memory-model/2-summary.md)), 파일에서는 `rename`([os/24-fsync-and-durability](../../os/24-fsync-and-durability/2-summary.md)), 바뀌지 않는 구조 일반은 [data-structure/26-persistent](../../data-structure/26-persistent/2-summary.md).
- **판 번호(단조 증가)** — 설정마다 판 ID를 붙여, 인스턴스가 지금 도는 판을 지표로 내보내고 되돌릴 대상을 가리킨다. 순서가 뒤바뀐 갱신을 버리는 데도 쓴다.
- **기하급수 단계** — 1% → 10% → 100%처럼 단계마다 몇 배씩 넓힌다. AWS AppConfig의 Exponential 방식은 `G*(2^N)`이다(G는 단계 비율, 2%로 두면 2% → 4% → 8% …).
- **결정적 해시 버킷** — "전체의 1%"를 매번 같은 대상으로 고르는 법. [24](../24-feature-flag-lifecycle/2-summary.md) 2절.

## 적용 — 풀어나가는 법

### 1. 순서

1. **설정의 종류를 가른다.** 재시작해야 적용되는 것은 배포의 길에 태운다(동작·원리 8절). 실행 중 바뀌는 것은 아래 2~6을 설정의 길에 만든다.
2. **반영 전에 기계가 검사한다.** 문법 → 스키마 → 의미(범위·단위·가리키는 대상이 있는가). Workbook 14장은 가능한 잘못된 설정마다 "커밋하는 순간에 막을 수 있었나"를 물으라고 적는다. 예로 드는 것은 오타로 없는 디렉터리를 가리킨 설정, 단위를 착각해 가진 것의 천 배의 RAM을 요구한 설정이다.
3. **판을 남긴다.** 누가·무엇을·언제 바꿨는지와, 그 판이 실제로 적용됐는지를 따로 기록한다. 같은 장은 새 판을 커밋한 것이 곧 적용을 뜻하지는 않는다고 적는다. 설정마다 주인이 있어야 한다.
4. **단계적으로 반영한다.** 단계마다 판정 지표와 bake를 정한다(3절). 전역 즉시는 고르는 것이지 기본값이 아니다.
5. **받는 쪽이 다시 검사한다.** 통과한 것만 통째로 교체하고, 떨어지면 직전 정상본으로 돌며 거절 수를 지표로 낸다(2절).
6. **되돌리기를 연습한다.** 이전 판을 다시 반영하는 데 걸리는 시간을 잰다. 되돌린 뒤에도 남는 상태(크래시한 프로세스, 밀린 재시도)의 복구 절차를 런북에 둔다([44-runbooks-and-operational-readiness](../44-runbooks-and-operational-readiness/2-summary.md)).

### 2. 코드 — 검사하고 통째로 바꾸는 설정 보관함 (Java)

```java
record RateLimitConfig(int version, int requestsPerSecond, List<String> rules) {}

static final int MAX_RULES = 200;                       // 코드가 미리 잡아 둔 자리의 수
private final AtomicReference<RateLimitConfig> current; // 요청 스레드는 여기서만 읽는다
private int rejected = 0;

static RateLimitConfig validate(RateLimitConfig candidate) {
    if (candidate.requestsPerSecond() <= 0) throw new IllegalArgumentException("requestsPerSecond <= 0");
    if (candidate.rules().size() > MAX_RULES) throw new IllegalArgumentException("rules " + candidate.rules().size() + " > " + MAX_RULES);
    return candidate;
}

/** 새 설정을 다 만들고 검사한 뒤에만 바꾼다. 실패하면 직전 정상본이 그대로 남는다. */
boolean offer(RateLimitConfig candidate) {
    try {
        current.set(validate(candidate));               // 한 번의 참조 교체 — 반쯤 바뀐 상태가 없다
        return true;
    } catch (IllegalArgumentException e) {
        rejected++;                                     // 지표로 내보낼 값: 거절 수와 지금 도는 판
        System.out.println("거절: version=" + candidate.version() + " 까닭=" + e.getMessage()
                + " | 계속 쓰는 판=" + current.get().version() + " | 거절 누계=" + rejected);
        return false;
    }
}
```

판 2(규칙 3개), 판 3(규칙 260개), 판 4(초당 요청 수 0)를 차례로 넣었다.

(실험, JDK 21.0.5 temurin, 2026-12-23)

```text
반영: true | 도는 판=2
거절: version=3 까닭=rules 260 > 200 | 계속 쓰는 판=2 | 거절 누계=1
거절: version=4 까닭=requestsPerSecond <= 0 | 계속 쓰는 판=2 | 거절 누계=2
끝: 도는 판=2 rps=150
```

- 한도(`MAX_RULES`)를 넘는 설정에 예외로 죽지 않고, 거절하고 판 2로 계속 돈다. 장애 1의 사건은 이 자리에서 프로세스가 죽은 경우다.
- 검사는 형식과 한도까지만 본다. 값이 옳은지(초당 150이 맞는 한도인가)는 여기서 알 수 없다. 그것은 단계적 반영이 본다.
- "도는 판"과 "거절 누계"는 로그가 아니라 지표로 내보낸다. 반영 시스템이 인스턴스마다의 판을 모아야 "전부 새 판으로 돈다"를 말할 수 있다.

### 3. 단계와 bake 정하기

AWS AppConfig의 미리 정의된 전략이 출발점으로 삼을 만한 수치를 준다(AppConfig 사용자 안내서).

| 전략 | 반영 | 100% 뒤 감시(bake time) | 문서의 평 |
|---|---|---|---|
| `AppConfig.Linear20PercentEvery6Minutes` | 6분마다 20%씩, 30분 | 30분 | 운영 배포에 권장 |
| `AppConfig.Canary10Percent20Minutes` | 10% 성장 계수로 기하급수, 20분 | 10분 | 운영 배포에 권장 |
| `AppConfig.AllAtOnce` | 즉시 전부 | 10분 | Quick |
| `AppConfig.Linear50PercentEvery30Seconds` | 30초마다 50%씩, 1분 | 1분 | 테스트·시연용으로만 |

- AppConfig는 bake time 동안 CloudWatch 알람이 울리면 배포를 되돌린다. 반영 전 검사로는 JSON Schema와 Lambda 함수 validator를 둔다. 문서는 validator가 설정 데이터가 "문법적으로도 의미적으로도 옳은지" 확인한다고 적는다.
- 단계의 관찰 시간은 두 시간의 합보다 길게 잡는다: 결함이 드러나는 데 걸리는 시간 + 판정이 알아채는 데 걸리는 시간. 실험 6절에서 bake 30초는 알아채는 시간 60초보다 짧아 (가)를 10%까지, (다)를 100%까지 내보냈다.
- 단계의 크기에는 "규모에서만 보이는 결함이 보일 만큼 큰 단계"가 하나 있어야 한다(4절 셋째 사례, 실험 (다)). 그 단계는 전체보다 작아야 의미가 있다. 셀이 있으면 셀 하나가 그 단계다([51](../51-cells-stamps-and-blast-radius/2-summary.md)).

### 4. 긴급 경로 — 빠른 길을 따로 두되 이름을 붙인다

- 사고 중에는 느린 단계가 해가 된다. 킬 스위치를 내리는 데 20분을 기다릴 수는 없다. 그래서 빠른 길이 따로 있어야 한다.
- 빠른 길이 평소 길이 되면 안 된다. Cloudflare의 2025-12-05 장애에서 첫 변경(버퍼 크기 상향)은 단계적 배포 시스템으로 나가고 있었다. 둘째 변경(내부 테스트 도구 끄기)은 단계가 없는 전역 설정 시스템으로 나갔고, 그것이 장애를 냈다. 2019년의 WAF 규칙 사건도 "빠른 위협 대응"을 이유로 규칙이 단계 배포 밖에 있었다([engineering-practice/20-practice-incidents](../../engineering-practice/20-practice-incidents/2-summary.md)).
- 정할 것: 긴급 경로를 쓸 수 있는 조건, 쓴 기록이 남는 곳, 긴급 경로에서도 남기는 게이트(①의 기계 검증과 ④의 받는 쪽 검사는 시간이 거의 들지 않는다).
- 킬 스위치 자체도 변경이다. 12-05 장애는 킬 스위치를 한 번도 적용해 본 적 없는 종류의 규칙에 적용하면서 났다. 킬 스위치를 주기적으로 실제로 눌러 봐야 하는 까닭은 [24](../24-feature-flag-lifecycle/2-summary.md) 1절.
- 설정 시스템이 자기 자신에 기대면 되돌릴 수 없다(2절 ③). 되돌리는 도구의 로그인·권한이 지금 바꾸는 설정에 기대는지 확인한다. Cloudflare의 계획에는 break glass 절차를 고치고 순환 의존을 없애는 항목이 있다.

### 5. 진단 — 지금 어느 판이 돌고 있나

```bash
# nginx: 반영 전에 검사만 (문법을 검사하고 설정이 가리키는 파일을 열어 본다)
nginx -t
# Kubernetes: 설정을 바꾼 뒤 파드를 차례로 다시 띄우고 진행을 본다
kubectl rollout restart deployment/<이름>
kubectl rollout status deployment/<이름>
# 볼륨으로 넣은 ConfigMap: 파드 안에서 지금 보이는 판 (..data 가 가리키는 디렉터리)
kubectl exec <파드> -- ls -l /etc/config/..data
# 인스턴스마다 도는 판의 분포 (지표 이름은 예시) — 값이 둘 이상이면 반영 중이거나 일부가 거절했다
#   count by (config_version) (app_config_version_info)
#   sum(rate(app_config_rejected_total[5m]))
```

- `nginx -t`의 설명은 nginx 문서 "Command-line parameters", `kubectl rollout restart`는 kubectl 참조 문서의 것이다. 이 명령들은 돌려 보지 않았다(nginx와 Kubernetes 클러스터를 쓰지 않았다).
- 장애 때 먼저 볼 것은 "최근에 바뀐 설정"이다. 무관해 보이는 대상들이 같은 시각에 함께 실패하면 공통 원인을 의심한다([01-fault-error-failure-availability](../01-fault-error-failure-availability/2-summary.md) 장애 시나리오).

## 장애 시나리오와 대처

### 1. 전역에 즉시 반영된 설정 하나로 전체가 같은 시각에 실패한다

- 현상: 서로 무관한 서비스·지역이 같은 분에 함께 5xx를 낸다. 코드 배포는 없었다.
- 보이는 형태: 실험 6절 (가)의 전역 즉시 — 1000대가 동시에 실패. 실제 사건 둘:
  - Cloudflare 2025-11-18: 데이터베이스 권한 변경으로 Bot Management의 feature file에 중복 행이 들어가 파일이 커졌고, 그 파일이 전 네트워크로 전파됐다. 프록시의 특징 수 한도는 200(평소 약 60개 사용)이었고, 한도를 넘자 코드가 panic했다. 11:20 UTC에 시작해 14:30에 핵심 트래픽이 대체로 돌아왔고 17:06에 전부 정상이 됐다.
  - Google Cloud 2025-06-12: 빈 필드가 든 정책 변경이 지역 Spanner 테이블에 들어갔고 몇 초 만에 전역으로 복제됐다. Service Control이 그 정책을 읽다 널 포인터로 크래시 루프에 들어갔다. 이 코드 경로는 지역별 롤아웃을 거쳤지만 그때는 실행된 적이 없었고, 피처 플래그로 보호되지도 않았다.
- 원인: 설정·데이터의 길에 단계가 없다. 코드는 단계적으로 나갔어도 그 코드를 깨우는 데이터는 한 번에 퍼졌다.
- 대처: 설정과 전역 복제 데이터도 단계적으로 반영하고 검증할 시간을 둔다(Google의 조치: 전역 복제 데이터는 점진적으로 전파하고 검증·탐지할 시간을 충분히 둔다). 받는 쪽은 한도 초과에 죽지 않고 직전 정상본으로 돈다(적용 2절). 피해 범위를 셀로 나눈다([51](../51-cells-stamps-and-blast-radius/2-summary.md)).

### 2. 카나리는 통과했는데 전체에 반영하자 터진다

- 현상: 1%·10% 단계는 깨끗했다. 50%나 100%에서 지연이 치솟는다.
- 보이는 형태: 실험 6절 (다) — bake 30초 단계에서 1000대 실패. Facebook의 사례: 적은 서버의 카나리는 부하 문제를 만들지 못했고 전체 반영 뒤에야 지연이 드러났다.
- 원인: 결함이 인스턴스 하나의 성질이 아니라 전체의 합(공유 백엔드의 부하)에서 나온다. 또는 bake가 드러나는 시간보다 짧다(실험 (나)).
- 대처: 규모를 볼 수 있는 단계(클러스터·셀 하나)를 넣는다. bake를 드러나는 시간 + 알아채는 시간보다 길게 잡는다. 판정 지표에 뒤쪽 의존성의 부하·지연을 넣는다. 카나리가 거절한 것을 사람이 덮어쓸 때는 까닭을 기록하게 한다(4절 둘째 사례).

### 3. 설정을 되돌렸는데 복구되지 않는다

- 현상: 나쁜 설정을 이전 판으로 되돌렸다. 에러가 줄지 않거나 일부 지역만 돌아온다.
- 보이는 형태: Google Cloud 2025-06-12에서 우회 스위치(red-button)의 롤아웃은 사고 시작 뒤 40분 안에 끝났다. 그런데 큰 지역(us-central-1)에서는 다시 뜨는 Service Control 작업들이 기대는 Spanner 테이블로 몰려 과부하를 냈고, 완전한 복구까지 최대 약 2시간 40분이 걸렸다. Service Control에는 무작위 지수 백오프가 없었다. 복구하는 동안 작업 생성 속도를 제한하고 트래픽을 다중 지역 데이터베이스로 돌렸다.
- 원인: 되돌리기는 설정을 되돌릴 뿐, 그 설정이 만든 상태(크래시 루프·한꺼번에 다시 뜨는 프로세스·디스크에 쓰인 파일)를 되돌리지 않는다. 설정이 밀폐가 아니면 가리키던 바깥 자원도 그대로다(동작·원리 2절).
- 대처: 재시작과 재연결에 지터 있는 백오프를 둔다([06-retry-backoff-jitter](../06-retry-backoff-jitter/2-summary.md)). 되돌린 뒤의 복구 절차(다시 뜨는 속도 제한·트래픽 우회)를 런북에 따로 둔다. 되돌리기가 닿지 않는 변경의 판정은 [23](../23-deployment-strategies/2-summary.md) 5절, 부팅 전에 읽히는 파일이라 되돌려도 호스트가 돌아오지 않은 경우는 [53](../53-reliability-incidents/2-summary.md) 사건 4.

### 4. 설정을 바꿨는데 일부 인스턴스만 새 값으로 돈다

- 현상: 한도를 올렸는데 요청의 일부는 여전히 옛 한도로 거절된다. 다시 뜬 파드만 새 값이다.
- 보이는 형태: 인스턴스마다의 판 지표에 값이 둘 나온다. ConfigMap은 새 값인데 프로세스의 환경 변수는 옛 값이다.
- 원인: 환경 변수와 `subPath` 마운트는 ConfigMap 갱신을 받지 않는다. 볼륨 파일은 갱신됐지만 프로세스가 다시 읽지 않는다. 파드 템플릿이 그대로라 롤아웃이 일어나지 않았다(동작·원리 8절).
- 대처: 설정의 체크섬을 파드 템플릿에 넣어 설정 변경이 롤아웃이 되게 한다. 또는 판을 이름에 넣은 `immutable` ConfigMap을 쓴다. 도는 판을 지표로 내보내 반영이 끝났는지를 "보냈다"가 아니라 "돈다"로 확인한다.

### 5. "반영 완료"인데 아무도 새 설정을 쓰지 않는다

- 현상: 급히 한도를 올리는 설정을 반영했고 도구는 성공이라고 한다. 동작은 그대로다.
- 보이는 형태: 실험 6절 "(가) + 받는 쪽 검사" — 반영 끝, 거절 1000대, 실패 0. 인스턴스 로그에만 거절 줄이 있다.
- 원인: 받는 쪽의 검사가 새 설정을 거절하고 직전 정상본으로 돌았다. 방어는 제대로 움직였는데 그 사실이 반영하는 쪽에 돌아가지 않았다. 실패를 조용하게 만든 것이다.
- 대처: 거절 수와 도는 판을 지표로 내고 경보를 건다([43-alerting-and-on-call](../43-alerting-and-on-call/2-summary.md)). 반영의 성공 조건을 "대상의 N%가 새 판으로 돈다"로 둔다. 직전 정상본으로 도는 시간이 길어지면 그것도 경보다. 오래된 설정으로 도는 것은 안전하지만 정상은 아니다.

### 6. 설정과 코드의 판이 맞지 않는다

- 현상: 새 필드를 쓰는 설정을 반영하자 일부 서버가 파싱 오류를 낸다. 그 서버들은 아직 옛 코드다.
- 보이는 형태: 에러가 특정 판의 바이너리에서만 난다. Facebook의 사례: 코드가 릴리스에서 빠진 줄 모르고 닷새 뒤 새 스키마의 설정을 커밋했다(동작·원리 4절).
- 원인: 논문의 문장으로, 보통 새 클라이언트 코드는 옛 설정 스키마를 읽을 수 있지만 옛 코드는 새 스키마를 읽지 못한다. 코드와 설정이 서로 다른 길로 나가므로 같은 시각에 닿지 않는다.
- 대처: 순서를 지킨다. 새 스키마를 읽는 코드를 먼저 다 내보내고, 전 서버의 판을 확인한 뒤 새 스키마의 설정을 반영한다(확장 → 전환의 순서는 [23](../23-deployment-strategies/2-summary.md) 3절, 호환 규칙은 [api-design/07-versioning-and-compatibility](../../api-design/07-versioning-and-compatibility/2-summary.md)). 지울 때는 반대다([24](../24-feature-flag-lifecycle/2-summary.md) 장애 5). 설정에 "이 판 이상의 코드가 읽는다"를 적어 반영 도구가 검사하게 한다.

## 핵심 문장

- 설정 변경은 코드 변경과 같은 힘을 갖는다. Google의 집계에서 장애 방아쇠의 37%가 바이너리 배포, 31%가 설정 배포였다.
- 안전한 반영의 성질은 셋이다. 단계적으로 내보낼 수 있고, 되돌릴 수 있고, 운영자가 조종을 잃게 되는 변경이면 자동으로 되돌아간다(Workbook 14장).
- 게이트는 넷이고 잡는 것이 다르다. 정적 검증과 리뷰는 흔한 오류를, 단계적 반영은 부하에서 드러나는 오류와 코드 버그를, 받는 쪽 검사는 그래도 도착한 나쁜 설정을 맡는다.
- 단계는 시간을 내고 피해 범위를 산다. 실험에서 같은 결함이 전역 즉시에서는 1000대, bake 300초 단계에서는 10대였고, 반영이 끝나는 시각은 35초에서 1220초가 됐다.
- bake는 결함이 드러나는 시간과 알아채는 시간의 합보다 길어야 하고, 규모에서만 보이는 결함은 작은 카나리로는 보이지 않는다(실험 (다): 1%·10%는 통과, 50%에서 드러남).
- 받는 쪽은 검사한 것만 통째로 바꾸고 떨어지면 직전 정상본으로 돈다. 거절은 지표로 내보내지 않으면 조용한 실패가 된다(실험: 반영 끝, 거절 1000대).

## 관련 주제·근거

- 선행
  - [software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md) — 설정의 정의, 빌드·릴리스·실행, 기동 시 검증
  - [23-deployment-strategies](../23-deployment-strategies/2-summary.md) — 롤링·카나리·되돌리기, 카나리 판정
- 후속·연결
  - [24-feature-flag-lifecycle](../24-feature-flag-lifecycle/2-summary.md) — 플래그의 유형·기본값·제거 순서
  - [26-incident-response-and-postmortem](../26-incident-response-and-postmortem/2-summary.md) — 완화로서의 되돌리기
  - [44-runbooks-and-operational-readiness](../44-runbooks-and-operational-readiness/2-summary.md) — 되돌린 뒤의 복구 절차
  - [50-sidecar-ambassador-and-service-mesh](../50-sidecar-ambassador-and-service-mesh/2-summary.md) — 메시 설정 오류가 전 서비스 장애가 되는 경우(장애 4)
  - [51-cells-stamps-and-blast-radius](../51-cells-stamps-and-blast-radius/2-summary.md) — 셀 단위로 반영하기
  - [53-reliability-incidents](../53-reliability-incidents/2-summary.md) — CrowdStrike 채널 파일 291 · [engineering-practice/20-practice-incidents](../../engineering-practice/20-practice-incidents/2-summary.md) — Knight Capital, Cloudflare WAF(2019)
  - [engineering-practice/06-ci-cd-pipelines](../../engineering-practice/06-ci-cd-pipelines/2-summary.md) — 파이프라인 일반 · [testing/19-testing-in-production](../../testing/19-testing-in-production/2-summary.md) — 운영에서의 검증
  - [security/01-security-principles](../../security/01-security-principles/2-summary.md) — fail-open과 fail-closed
- 문서·논문·사고 보고서 (모두 2026-12-23 열람)
  - Google, The Site Reliability Workbook 14장 "Configuration Design and Best Practices"(Safe Configuration Change Application · Semantic validation · Ownership and Change Tracking) <https://sre.google/workbook/configuration-design/> · 부록 C "Results of Postmortem Analysis"(표 C-1) <https://sre.google/workbook/postmortem-analysis/>
  - Tang 외, "Holistic Configuration Management at Facebook", SOSP 2015 — 3.3절(오류 방지)·3.4절(분배와 디스크 캐시)·6.3절(지연)·6.4절(설정 오류의 분류와 사례) <https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/008-tang.pdf>
  - Cloudflare, "Cloudflare outage on November 18, 2025" <https://blog.cloudflare.com/18-november-2025-outage/> · "Cloudflare outage on December 5, 2025" <https://blog.cloudflare.com/5-december-2025-outage/> · "Code Orange: Fail Small"(2025-12-19) <https://blog.cloudflare.com/fail-small-resilience-plan/>
  - Google Cloud, 사고 보고서 2025-06-12(Service Control) <https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW>
  - AWS AppConfig 사용자 안내서 — "Working with deployment strategies" · "Using predefined deployment strategies" · "Understanding validators" <https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-deployment-strategy.html>
  - AWS Builders' Library, "Automating safe, hands-off deployments" <https://aws.amazon.com/builders-library/automating-safe-hands-off-deployments/>
  - Kubernetes 문서 "ConfigMaps"(Mounted ConfigMaps are updated automatically · Immutable ConfigMaps) <https://kubernetes.io/docs/concepts/configuration/configmap/> · kubernetes 저장소 `pkg/volume/util/atomic_writer.go`(Write의 주석) <https://github.com/kubernetes/kubernetes/blob/master/pkg/volume/util/atomic_writer.go> · kubectl 참조 "kubectl rollout restart"
  - Helm 문서 "Chart Development Tips and Tricks" — Automatically Roll Deployments <https://helm.sh/docs/howto/charts_tips_and_tricks/>
  - nginx 문서 "Controlling nginx"(Changing Configuration) <https://nginx.org/en/docs/control.html> · "Command-line parameters" <https://nginx.org/en/docs/switches.html>
- 실험 목록
  - 반영 방식 × 결함(동작·원리 6절): 인스턴스 1000대 모형 — 전역 즉시 / 단계 bake 30초 / 단계 bake 300초 × 결함 (가)(나)(다) × 받는 쪽 검사. Python 3.12.7, Linux 7.0, 가상 시간.
  - 읽는 중에 바뀌는 설정 파일(동작·원리 7절): 덮어쓰기와 쓰고 이름 바꾸기를 2000번씩, 읽는 스레드 하나. Python 3.12.7, Linux 7.0, ext4, 세 번 실행.
  - 설정 보관함(적용 2절): 검사 → 참조 교체 → 거절 때 직전 정상본 유지. JDK 21.0.5 temurin.
  - 돌리지 않은 것: nginx · Kubernetes · Helm · AWS AppConfig 자체(동작과 수치는 문서에서 옮겼다).
