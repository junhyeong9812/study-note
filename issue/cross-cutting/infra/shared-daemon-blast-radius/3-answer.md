# issue/infra/shared-daemon-blast-radius — 정답

## 정답
<!-- 질문 1:1 대응 -->

1. **캐시가 맞아도 데몬 안의 빌드 엔진은 매번 요청을 풀고 그래프를 다시 푼다.**\
`compose build`는 레이어가 캐시에 맞아도 빌드 요청을 데몬에 보내고, 데몬 안의 BuildKit이 빌드 그래프를 풀고 캐시를 확인하는 코드 경로를 매번 밟는다.\
이 측정은 실행마다(부하 앞에서) 그리고 조건을 바꿔 서비스를 다시 띄울 때마다 지었다 — 이틀 동안 수백 번이다.\
결과가 같다는 것은 산출물의 이야기이고, 그 산출물을 만드는 코드가 드문 경쟁 결함을 가지고 있으면 반복 횟수만큼 그 결함을 맞을 기회가 생긴다.

2. **복구할 수 없는 런타임 오류라 프로세스가 끝난다.**\
Go 런타임은 맵을 도는 중에 다른 고루틴이 같은 맵에 쓰는 것을 검출하면 panic이 아니라 `fatal error`로 프로세스를 끝낸다 — `recover`로 잡을 수 없다(일반 지식).\
이 사례의 데몬(Docker 29.6.1)은 그 문장으로 여섯 번 끝났고, 스택은 데몬 안의 BuildKit 빌드 그래프 처리(`solver.(*subBuilder).EachValue` ← `llbsolver.loadProxyNetwork`)였다.\
여섯 번 모두 실행 기록과 맞춰 보면 부하 중이 아니라 이미지 짓기 단계였다.
   > **fatal error (Go)** — 런타임이 내부 불변식 위반(맵 동시 접근 등)을 검출해 즉시 프로세스를 끝내는 오류. panic과 달리 되돌릴 수 없다.

3. **데몬이 컨테이너의 부모 관리자이기 때문이다.**\
이 서버의 데몬이 죽자 그 데몬이 돌리던 컨테이너가 모두 멈췄다 — 측정 작업의 컨테이너(DB 포함)도, 같은 서버의 다른 프로젝트 컨테이너 넷도.\
측정 작업은 "다른 프로젝트의 자원을 건드리지 않는다"를 지키려고 Docker 명령을 모두 자기 프로젝트 이름으로 한정했지만, 데몬 자체는 공유 자원이었다 — 명령의 범위를 좁혀도 데몬의 수명은 나눠 갖지 못한다.\
(데몬이 내려가도 컨테이너를 살려 두는 Docker의 `live-restore` 설정이 있다 — 일반 지식이고, 이 서버에 켜져 있었는지와 이 경우에 효과가 있었을지는 확인하지 않았다.)

4. **확인하지 못했다.**\
재시작 정책 `unless-stopped`는 데몬이 다시 뜰 때 "사용자가 멈춘 것이 아닌" 컨테이너를 다시 띄우는 정책이다(일반 지식). 그런데 넷 모두 첫 번째 죽음 뒤 30시간 동안 내려가 있었다.\
까닭을 가르려면 데몬이 다시 뜰 때의 데몬 기록(컨테이너 복원 시도와 실패 사유), 각 컨테이너의 상태 기록(종료 코드·멈춘 주체), 그 컨테이너들이 기대는 다른 자원(네트워크·볼륨·의존 컨테이너)을 봐야 하는데 이 사례에서는 보지 않았다.\
사용자의 지시로 넷을 손으로 다시 띄웠고(`docker start`, 설정·이미지는 건드리지 않음) 넷 모두 실행 상태가 됐다(앞단 프록시 하나의 헬스 응답 200까지 확인).

5. **측정 도구가 잡은 것은 측정의 유효성이고, 환경의 피해는 다른 질문이다.**\
데몬이 죽은 실행은 부하 전에 실패로 끝나 다시 쟀고, 데몬이 부하 구간과 겹쳐 죽은 실행은 찾지 못했다 — 그래서 값은 유효했다.\
그러나 같은 사건이 이웃 컨테이너를 30시간 멈추게 했고, 측정 도구는 그것을 볼 자리가 없었다(자기 실행만 본다).\
경계는 결과가 아니라 상태로 지킨다 — 공유 서버에서 일하면 시작·끝에 다른 작업의 컨테이너 상태를 기록해 견주고, 공유 데몬의 결함을 건드릴 수 있는 일(짓기)은 횟수를 줄인다.\
이 사례의 처방: 조건은 환경 변수로만 바뀌므로 이미지를 한 번만 짓고 실행마다 다시 짓지 않는다. 그 변경과 사용자 확인 전에는 그 서버에서 다시 재지 않기로 했다(데몬을 또 죽여 이웃을 다시 멈추게 할 수 있다).

6. **서버 쪽의 시스템 기록을 본다.**\
클라이언트가 본 것은 `failed to receive status: rpc error: code = Unavailable desc = error reading from server: EOF`·`connection reset by peer` — 연결 상대가 사라졌다는 것까지다.\
처음에는 이것을 "빌드 연결 오류"로 적고 넘어갔고, 다른 실패(컨테이너가 이미 멈춰 있던 실행 등)는 원인 모름으로 남았다.\
데몬이 도는 서버의 시스템 기록에서 데몬의 종료·재시작 시각과 종료 문장을 찾아 실패 시각과 맞추자, 원인 모름이던 넷이 모두 설명됐다.\
클라이언트 오류 문장은 "연결이 끊겼다"만 말한다 — 끊은 쪽이 왜 사라졌는지는 그쪽 기록에만 있다.

## 문제 구조 (추상화 코드)

### 변형 A — 실행마다 짓기
① 문제 코드
```bash
run_once() {
  docker compose -p "$PROJECT" build service-a service-b service-c   # 실행마다 — 이미지는 매번 같다
  docker compose -p "$PROJECT" up -d
  run_load
}
for cond in "${CONDITIONS[@]}"; do for r in 0 1 2 3; do run_once "$cond" "$r"; done; done   # 수백 번
```
② 고친 코드(계획 — 이 사례에서는 아직 적용 전)
```bash
build_once() {
  docker compose -p "$PROJECT" build service-a service-b service-c
  docker image inspect --format '{{.Id}}' "${IMAGES[@]}" > image-ids.txt   # 한 번 지은 이미지의 ID를 고정
}
run_once() {
  verify_image_ids image-ids.txt          # 실행마다 같은 이미지인지 확인만 한다
  docker compose -p "$PROJECT" up -d --no-build
  run_load
}
```
무엇이 깨졌나: 공유 데몬의 결함 있는 코드 경로를 불필요하게 수백 번 밟았다.

### 변형 B — 클라이언트 오류 문장만으로 원인을 적음
① 문제 코드
```bash
build > build.log 2>&1 || fail "image build failed"     # 기록: "error reading from server: EOF"
# 실패 분류: "빌드 연결 오류" · "원인 모름"
```
② 고친 코드
```bash
build > build.log 2>&1 || {
  journalctl -u docker --since "$started" --until now > daemon-log.txt   # 데몬 쪽 기록을 함께 남긴다
  fail "image build failed (daemon log attached)"
}
# 분류: 실패 시각 ↔ 데몬 종료 시각 · 종료 문장으로 원인을 가린다
```
무엇이 깨졌나: 끊긴 쪽(클라이언트)의 기록만 보고 끊은 쪽(데몬)의 기록을 보지 않았다.

### 변형 C — 경계를 명령 범위로만 지킴
```bash
# 지킨 것: 모든 Docker 명령에 -p "$PROJECT" (다른 프로젝트의 컨테이너를 지우거나 멈추는 명령 없음)
# 못 지킨 것: 데몬 자체는 공유 — 데몬이 죽으면 이름과 상관없이 모든 컨테이너가 멈춘다
snapshot_others() { docker ps -a --format '{{.Names}} {{.State}}' | grep -v "^$PROJECT" ; }
snapshot_others > others-before.txt; run_campaign; snapshot_others > others-after.txt
diff others-before.txt others-after.txt && echo "이웃 상태 같음" || alert "이웃 컨테이너 상태가 바뀌었다"
```
무엇이 깨졌나: "건드리지 않는다"를 내 명령의 범위로만 정의해, 공유 프로세스를 통한 간접 피해를 볼 자리가 없었다.

## 관련 카드
- [deploy-artifact-scope](../deploy-artifact-scope/) — 공유 디스크를 한 작업의 사본이 고갈시키는 같은 꼴의 공유 자원 피해.
- [client-api-version-floor](../client-api-version-floor/) — 빌드 밖의 Docker 데몬이 테스트의 결과를 바꾼 다른 사례.

## 검증 기록
- 2026-12-04: 사건 기록·결과 문서 대조·추상화. 데몬의 종료 시각·문장은 그 서버의 시스템 기록에서 읽은 것이다. `unless-stopped`인데 다시 뜨지 않은 까닭, 데몬 안 경쟁 결함의 근본 원인, `live-restore` 설정 여부는 확인하지 못했다. 이미지를 한 번만 짓는 변경은 아직 적용 전이다.

## 방안 비교 — 프로젝트 이름(`-p`)은 이름을 고정한 볼륨을 나누지 않는다

같은 원리(변형 C — "건드리지 않는다"를 내 명령의 범위로만 지킴)가 데몬이 아니라 **이름을 고정한 볼륨**에서 나타난 사례다.\
compose 파일의 볼륨 하나가 프로젝트 이름이 앞에 붙지 않게 이름을 고정해 두었다 — 운영에서 데이터가 사는 자리다.

```yaml
services:
  store:
    volumes:
      - store-data:/data
volumes:
  scratch-data:                 # 이름 없음 → <프로젝트>_scratch-data
  store-data:
    name: store-data            # 이름 고정 → 어느 프로젝트에서 띄워도 store-data
```

### 사건

개발 기계에서 곁 서비스 하나를 바꾸고 스모크를 돌리려고, 같은 compose 파일을 **다른 프로젝트 이름**으로 띄웠다(`docker compose -p smoke-x up`).\
지시는 "컨테이너 이름이 기존 것과 겹치지 않게" 뿐이었고, 이름을 고정한 볼륨은 짚지 않았다.\
스모크가 끝나고 `docker compose -p smoke-x down -v` 로 정리하자 이 기계의 볼륨 `store-data` 가 지워졌다.\
운영 서버와는 상관없는 개발 기계였다. 그 볼륨이 스모크 **전부터** 있었는지는 확정하지 못했다 — 이 기계에 그 compose 의 컨테이너가 없었고, 이름이 고정되지 않은 다른 볼륨(`<프로젝트>_…`)도 없었으므로 스모크가 새로 만든 것일 가능성이 높다고 보았다(추정).

### 동작 확인 — 고정 이름 볼륨과 두 프로젝트

사건 뒤 Docker 29.1.3 · Compose 2.40.3 에서 빈 볼륨 하나로 따로 재 보았다(이름은 바꿈).

```text
[경우 1] A 가 만든 store-data 를 B 가 띄움
  $ docker compose -p B up -d
  level=warning msg="volume \"store-data\" already exists but was created for project \"A\" (expected \"B\"). Use `external: true` to use an existing volume"
  $ docker compose -p B exec -T box cat /data/marker
  from-a                                   ← B 의 컨테이너가 A 의 데이터를 그대로 마운트했다(쓸 수도 있다)
  $ docker compose -p B down -v            → 볼륨 남음(라벨의 프로젝트가 A)

[경우 2] 볼륨이 없을 때 B 가 띄움
  $ docker compose -p B up -d              → B 의 라벨로 store-data 를 새로 만든다
  $ docker compose -p B down -v
   Volume store-data  Removing
   Volume store-data  Removed              ← 지워진다

[경우 3] B 가 만든 뒤 A(진짜 프로젝트)가 띄우고 down -v
  → 볼륨 남음 — 진짜 프로젝트가 그 이름을 B 의 것으로 본다
```

그러니 `-p` 는 이름 없는 자원에만 경계를 준다.\
이름을 고정한 볼륨은 ① 이미 있으면 **경고 한 줄과 함께 남의 데이터를 공유**하고(스모크가 운영 데이터 자리에 쓸 수 있다), ② 없으면 **그 이름을 먼저 차지**하며, 정리(`down -v`)는 차지한 쪽의 라벨을 따른다.\
사건에서 볼륨이 지워진 것은 경우 2 와 맞는다 — 위 추정과 같은 쪽이다. 경우 1 이었다면 지워지지는 않았겠지만 스모크가 남의 데이터에 썼을 것이다.
> **compose 프로젝트 라벨** — compose 가 만든 컨테이너 · 네트워크 · 볼륨에 붙이는 `com.docker.compose.project` 라벨. `down` 이 무엇을 지울지 고를 때 이 라벨을 본다(이 판에서 확인).

### 방안 1 — 같은 compose 파일을 다른 `-p` 로 올리고 내린다 (문제 코드)
```sh
docker compose -p smoke-x up -d store side-job        # 고정 이름 볼륨은 나뉘지 않는다
run_smoke
docker compose -p smoke-x down -v                     # 그 이름을 이 프로젝트가 만들었으면 지운다
```

### 방안 2 — compose 를 쓰지 않고 접미사 이름으로 따로 띄운다 (이 사례 뒤의 규칙)
```sh
suffix="check-$$"
docker network create "net-$suffix"
docker run -d --name "store-$suffix" --network "net-$suffix" --network-alias store -v "store-$suffix:/data" store-image
docker run -d --name "side-job-$suffix" --network "net-$suffix" side-job-image
run_smoke
docker rm -f -v "store-$suffix" "side-job-$suffix"   # 자기가 만든 이름만 지운다
docker volume rm "store-$suffix"; docker network rm "net-$suffix"
```
그 저장소의 기존 확인 스크립트가 이미 이 방식(접미사 붙은 컨테이너 · 볼륨, 끝에서 남은 것 0 확인)이었고, 사건 뒤 스모크는 `compose up` · `down -v` 없이 이 방식만 쓰기로 했다.

### 방안 3 — 스모크용 덮어쓰기 파일로 볼륨 이름을 바꾼다 (일반 원리 — 이 사례에서 쓰지 않음)
```yaml
# compose.smoke.yml
volumes:
  store-data:
    name: smoke-x-store-data
```
```sh
docker compose -p smoke-x -f compose.yml -f compose.smoke.yml up -d
```
덮어쓰기 파일을 빠뜨리고 부르면 방안 1 로 돌아간다.

### 방안 4 — 시작 · 끝에 이웃 자원의 목록을 견준다 (위 변형 C 의 방식 — 탐지 층)
```sh
docker volume ls --format '{{.Name}}' | sort > volumes-before.txt
run_smoke_and_cleanup
docker volume ls --format '{{.Name}}' | sort > volumes-after.txt
comm -23 volumes-before.txt volumes-after.txt     # 시작 때 있었는데 사라진 볼륨 — 0 이어야 한다
```

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 다른 `-p` 로 up/down -v | compose 파일의 모든 자원 이름에 프로젝트가 붙는다 | 없음 | 고정 이름 볼륨을 공유하거나 차지했다가 지운다 — 경고 한 줄 말고는 알림이 없다 | 고정 이름 자원이 없는 파일 |
| 2. 접미사 이름의 `docker run` | 스모크에 필요한 서비스가 적다 | 띄우는 명령을 따로 적는다 | compose 파일과 설정이 어긋날 수 있다(스모크가 보는 것이 실제 구성과 다름) | 서비스 한두 개의 스모크 · 공유 기계 |
| 3. 덮어쓰기 파일로 이름 바꾸기 | 부를 때마다 덮어쓰기를 잊지 않는다 | 파일 하나 | 빠뜨리면 1 과 같다 | 전체 구성을 그대로 띄워야 하는 스모크 |
| 4. 이웃 목록 대조 | 시작 · 끝에 목록을 뜬다 | 몇 줄 | 막지는 못한다 — 사라진 뒤에 안다 | 1~3 과 함께 두는 두 번째 층 |

**결론**: 프로젝트 이름은 **이름을 compose 가 지을 때만** 경계가 된다 — 이름을 고정한 자원은 프로젝트 밖의 전역 이름이라, 다른 프로젝트 이름으로 띄워도 같은 자원을 가리킨다.\
공유 기계의 스모크는 고정 이름 자원이 있는 파일을 그대로 올리지 않는다(방안 2, 전체 구성이 필요하면 3). 어느 쪽이든 끝에서 이웃 자원의 목록을 견주어(4) "건드리지 않았다"를 상태로 확인한다.\
브리핑에 "무엇과 겹치지 말라"를 적을 때 컨테이너 이름만이 아니라 볼륨 · 네트워크의 **고정 이름**도 적어야 한다 — 이 사례의 빈틈은 거기였다.

검증 기록(이 절): 2026-12-21 — 사건 기록(지워진 볼륨 · 다른 볼륨 0 · 추정)과 compose 파일 대조·추상화. 세 경우는 이 날 Docker 29.1.3 · Compose 2.40.3 에서 빈 볼륨으로 직접 잰 것이다(다른 판에서는 다를 수 있다). 방안 3 의 코드는 쓰지 않은 예시다.
