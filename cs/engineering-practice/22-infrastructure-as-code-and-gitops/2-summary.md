# engineering-practice/22-infrastructure-as-code-and-gitops — 코드형 인프라와 GitOps: 선언 · 상태 파일과 드리프트 · plan → apply · 저장소를 정본으로 끌어다 맞추기 — 정리 (힌트)

## 해결하는 문제

[06 CI/CD](../06-ci-cd-pipelines/2-summary.md)는 애플리케이션의 변경이 운영까지 가는 길을 자동화했고, [08 컨테이너 이미지](../08-container-image-optimization/2-summary.md)는 그 길에 실리는 산출물을 다뤘다. 그런데 그 산출물이 올라갈 **자리**(서버 · 네트워크 · DNS · 프록시 설정)는 여전히 누군가 손으로 만든 것일 수 있다. 이 주제는 그 자리를 코드로 적고 검토해 반영하는 법을 다룬다. [software-design/48](../../software-design/48-configuration-and-12factor/2-summary.md)이 "설정 드리프트"라고 부른 문제를 인프라 전체로 넓힌 것이다. 선언형과 조정 루프의 정의는 [reliability/54](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md)가 클러스터 안쪽에서 이미 세웠으므로 여기서는 다시 정의하지 않고, 클러스터 밖의 도구(상태 파일을 가진 도구)와 저장소를 정본으로 삼는 운영 방식에 쓴다. 반영을 단계로 나눠 안전하게 하는 법은 [reliability/56](../../reliability/56-configuration-change-safety/2-summary.md)으로 넘어간다.

```text
  손으로 만든 인프라
  콘솔 클릭 · SSH 로 들어가 편집 ──> 지금 상태를 아는 곳은 그 서버뿐
        │                           왜 이렇게 됐는지 기록이 없다 · 똑같이 다시 만들 수 없다
        └ 서버마다 조금씩 달라진다

  코드로 적은 인프라
  정의 파일 ──> 검토(PR) ──> 계획(무엇이 바뀌나) ──> 반영 ──> 실제 인프라
     ▲                                                          │
     └────────── 실제가 파일과 달라졌는지 견준다 ◀───────────────┘
```

- *코드형 인프라(Infrastructure as Code, IaC)*: 서버와 네트워크 같은 인프라를 소스 코드로 정의하고 그 코드를 다른 소프트웨어처럼 다루는 접근. 버전 관리에 두어 변경을 감사할 수 있게 하고, 테스트와 지속적 전달의 규율을 적용한다(Martin Fowler, "InfrastructureAsCode", 2016-03-01).
- *눈송이 서버(snowflake server)*: 명령 실행 · 화면 조작 · 파일 편집이 쌓여 세상에 하나뿐인 구성이 된 서버. Fowler 는 첫째 문제로 다시 만들기 어렵다는 것을, 더 큰 문제로 바꾸기 어렵다는 것을 든다 — 어느 설정이 중요한지 알 수 없게 된다("SnowflakeServer", 2012-07-10).
- *드리프트(drift)*: 시스템의 실제 상태가 원하는 상태에서 멀어졌거나 멀어지는 중인 것(OpenGitOps 용어집 v1.0.0).

쉬운 예: 학교의 비품 관리다.
- 비품 **목록**에는 "3반 교실에 책상 30개"라고 적혀 있다(원하는 것).
- 비품 **대장**에는 책상마다 붙인 번호표가 적혀 있다(어느 책상이 우리 것인가).
- **교실**에는 실제 책상이 있다.
- 누가 대장에 적지 않고 책상을 옆 반으로 옮기면 목록 · 대장 · 교실이 서로 달라진다. 대장을 잃어버리면 교실에 책상이 30개 있어도 "우리 책상은 0개"가 되어 30개를 새로 주문한다.

똑같은 구조다.\
목록이 설정 파일, 대장이 상태 파일, 교실이 실제 인프라다. 이 셋을 견줘서 바꿀 것을 계산하는 것이 이 주제의 중심이다.

실무 예:
- 급해서 서버에 들어가 프록시 설정을 고쳤다. 다음 배포 뒤 그 값이 사라졌다(실험 B3 · 장애 1).
- 속성 하나를 바꿨는데 계획에 "지우고 다시 만든다"가 나왔다(장애 3).
- 홈랩 서버를 새로 깔아야 하는데 무엇을 설치했는지 기억나지 않는다(적용 1).

## 동작·원리

### 1. 명령과 선언 — 스크립트에서 원하는 상태까지

인프라를 파일로 적는 방법은 세 가지로 나눠 볼 수 있다. Fowler 의 첫 실천 "Use Definition Files"는 셸 스크립트 · Ansible 플레이북 · Chef 레시피 · Puppet 매니페스트를 모두 정의 파일로 꼽는다. 그 안에서 적는 것이 **절차**인지 **결과**인지가 갈린다.

| 적는 것 | 예 | 두 번 실행하면 | 실제와 다를 때 |
|---|---|---|---|
| 절차(명령) | 셸 스크립트 — "사용자를 만든다, 파일에 한 줄 덧붙인다" | 같은 명령이 또 실행된다. 멱등하게 쓰는 것은 작성자의 일이다 | 모른다 |
| 자원마다의 원하는 값 | Ansible 모듈 — "이 파일의 소유자는 root" | 이미 그 값이면 바꾸지 않는다 | 실행할 때 그 값으로 맞춘다 |
| 전체의 원하는 상태 | OpenTofu · Terraform 설정 | 바꿀 것이 없다고 보고한다 | 계획에 차이가 나온다 |

- 둘째 줄의 근거는 Ansible 용어집이다. *Resource Model* 항목: 모듈은 자원 단위로 일하고, `/etc/motd` 의 소유자가 `root` 가 아닐 때만 `root` 로 바꾼다. 자원 모델은 멱등해서 필요할 때만 변경 명령이 실행되고, 실제 상태가 어떻든 원하는 상태로 되돌린다 — 거기에 이르는 법을 사람이 말하지 않는다.
  - *멱등(idempotent)*: 한 번 한 결과와 사이에 다른 일 없이 되풀이한 결과가 똑같은 연산(같은 용어집). 요청 처리에서의 멱등은 [reliability/13](../../reliability/13-idempotency/2-summary.md)이 다룬다.
- 셋째 줄의 근거는 OpenTofu 소개 문서다. 설정 파일은 선언적이어서 인프라의 **끝 상태**를 적고, 자원을 만드는 단계별 지시를 쓸 필요가 없다. 도구가 자원 그래프를 만들어 의존 관계를 따지고 서로 의존하지 않는 자원은 병렬로 다룬다.
- "선언적"을 한 줄로 푼 문장: 설정이 지시의 묶음이 아니라 사실의 묶음으로 보장된다 — "redis 서버 열 대를 띄우고 됐는지 알려 달라"가 아니라 "redis 서버가 열 대 있다"(Weaveworks, "GitOps - Operations by Pull Request", 2017-08-07). 선언으로 적으면 지우는 일도 선언이 된다. 파일에서 블록을 지우는 것이 "없어야 한다"는 뜻이다(실험 D). 절차로 적었을 때는 지우는 스크립트를 따로 써야 한다.
- 이 글은 OpenTofu 1.13 의 문서와 실행으로 확인했다. OpenTofu 는 Terraform 의 오픈소스 후계로 나온 도구이고([13 도입 판단](../13-build-vs-buy-and-adoption/2-summary.md)의 연표), 상태를 다루는 문서는 Terraform 것과 도구 이름만 빼고 거의 같은 문장이다(Terraform v1.17 문서 "Purpose of Terraform State"와 직접 견줬다).

### 2. 세 가지를 견준다 — 설정 · 상태 · 실제

```text
        설정 파일 (원하는 것)                    resource "local_file" "proxy_conf" { … }
            │
            │ ② 견준다
            ▼
        상태 파일 (도구가 아는 것)               주소 local_file.proxy_conf ↔ 실제 객체의 ID · 속성 값
            ▲
            │ ① 실제를 읽어 상태를 새로 고친다(refresh)
            │
        실제 인프라 (지금 있는 것)               API 로만 볼 수 있다
```

- *상태(state)*: 도구가 관리하는 인프라에 대해 저장해 두는 정보. 기본값은 작업 폴더의 `terraform.tfstate` 파일이다. 상태의 첫째 목적은 원격 시스템의 객체와 설정에 선언한 자원 인스턴스 사이의 **묶음(binding)**을 저장하는 것이다(OpenTofu 문서 "State").
- 상태가 왜 필요한가를 문서 "Purpose of OpenTofu State"는 세 가지로 든다.
  - **실제와의 대응**: 설정의 `aws_instance.foo` 가 실제의 인스턴스 `i-abcd1234` 라는 것을 알아야 한다. 초기 시제품은 상태 파일 없이 태그로 이 대응을 찾았는데, 태그를 지원하지 않는 자원과 클라우드가 있어 그만뒀다.
  - **메타데이터**: 설정에서 자원을 지우면 설정에는 더는 의존 관계가 없다. 그래서 가장 최근의 의존 관계를 상태에 남겨 두고, 지우는 차례를 거기서 정한다.
  - **성능**: 모든 자원의 속성 값을 상태에 캐시한다. 큰 인프라에서는 자원마다 API 를 부르면 왕복이 수백 밀리초씩 들고 호출 수 제한에도 걸린다.
- 도구는 설정의 자원 인스턴스 하나와 원격 객체 하나가 **일대일**이라고 기대한다. 도구가 객체를 만들고 그 ID 를 상태에 적을 때는 이것이 지켜진다. 밖에서 만든 객체를 들여오거나(`import`) 묶음만 지울 때(`state rm`)는 사람이 지켜야 한다(문서 "State").
- 견주는 차례는 문서 "Command: plan"에 있다. 계획을 만들 때 도구는 ① 이미 있는 원격 객체의 현재 상태를 읽어 상태를 최신으로 만들고 ② 지금의 설정을 그 상태와 견줘 차이를 적고 ③ 적용하면 원격 객체가 설정과 같아질 변경 동작들을 내놓는다.

| 서로 다른 곳 | 도구가 보는 것 | 계획 |
|---|---|---|
| 설정에만 있다 | 상태에 묶음이 없다 | 만든다(실험 A1) |
| 설정에서 지웠다 | 상태에는 묶음이 남아 있다 | 지운다(실험 D) |
| 실제를 밖에서 바꿨다 | 새로 고친 상태가 설정과 다르다 | 설정의 값으로 되돌린다(실험 B) |
| 상태를 잃었다 | 묶음이 하나도 없다 | 전부 만든다 — 실제에 이미 있어도(실험 C1) |

- 상태 파일은 JSON 이지만 손으로 고치지 말라고 문서는 적는다. 고칠 일이 있으면 `tofu state` 명령을 쓴다.

### 3. plan → apply — 바꾸기 전에 바뀔 것을 본다

```text
  설정을 고친다 ──> plan ──────────────> 사람이 읽는다 ──────> apply
                    │ "2 to add,                              │ 계획의 동작을 실행하고
                    │  0 to change,                           │ 상태에 새 묶음을 적는다
                    │  1 to destroy"                          │
                    └ 실제는 건드리지 않는다                    └ 실제가 바뀐다
```

- OpenTofu 소개 문서는 핵심 작업 흐름을 Write · Plan · Apply 세 단계로 적는다. `plan` 은 제안한 변경을 실행하지 않는다. 적용하거나 팀에 검토를 올리기 전에, 제안된 변경이 기대와 같은지 확인하는 데 쓴다(문서 "Command: plan").
- 계획은 두 가지다(같은 문서).
  - *추측 계획(speculative plan)*: `-out` 없이 만든 계획. 효과를 설명할 뿐 적용할 뜻이 없다. 코드 리뷰에 올리기 전에 변경의 효과를 확인하는 데 쓴다.
  - *저장한 계획(saved plan)*: `-out=FILE` 로 파일에 쓴 계획. 뒤에 `apply` 에 그 파일을 넘기면 그 계획대로 실행한다. 이 두 단계 흐름은 주로 자동화에서 쓰라고 적혀 있다.
- 추측 계획과 실제 반영 사이에는 틈이 있다. 문서의 경고: 그 사이 대상 시스템에 생긴 다른 변경 때문에 최종 효과가 앞서 본 추측 계획과 달라질 수 있으니, 적용하기 전에 최종 계획을 다시 확인하라.
- 저장한 계획을 넘기면 `apply` 는 확인을 묻지 않는다. 계획 파일을 넘긴 것을 승인으로 보기 때문이다(문서 "Command: apply"). 계획을 만든 뒤 다른 작업이 상태를 바꿨다면 그 계획은 거절된다(실험 E).
- 계획을 바꾸는 선택지(문서 "Command: plan")

| 선택지 | 하는 일 | 주의 |
|---|---|---|
| `-refresh-only` | 밖에서 바뀐 것에 맞춰 상태만 고치는 계획을 만든다 | 실제는 건드리지 않는다. 사고 대응 중에 손으로 바꾼 것을 기록에 맞출 때 쓴다 |
| `-refresh=false` | 실제를 읽는 단계를 건너뛴다 | 밖에서 바뀐 것을 무시하므로 계획이 불완전하거나 틀릴 수 있다 |
| `-target=ADDRESS` | 일부 자원만 본다 | 실수에서 회복할 때 같은 예외 상황에만 쓰라고 적혀 있다. 큰 설정은 여러 개의 작은 설정으로 나누는 쪽을 권한다 |
| `-detailed-exitcode` | 종료 코드를 0(차이 없음) · 1(오류) · 2(차이 있음)로 나눈다 | 드리프트 검사를 기계가 읽게 한다(적용 3) |

- 계획에서 먼저 읽을 줄은 지우는 줄과 바꿔 치우는 줄이다. 원격 API 의 제약으로 제자리에서 고칠 수 없는 인자를 바꾸면, 기본 동작은 있는 객체를 **지운 뒤** 새 객체를 만드는 것이다. `create_before_destroy` 는 새 객체를 먼저 만들게 차례를 바꾼다(문서 "Resource Behavior").
- `prevent_destroy = true` 는 그 자원을 지우게 되는 계획을 오류로 거절한다. 다시 만들기 비싼 객체(데이터베이스 인스턴스 등)에 쓴다. 다만 `resource` 블록을 통째로 지우면 이 설정도 함께 사라져 막지 못한다(같은 문서).

### 실험: OpenTofu 로 설정 · 상태 · 실제를 하나씩 바꿔 본다

구성: "실제 인프라"를 `live/` 폴더의 파일 둘로 둔다. `hashicorp/local` 프로바이더의 `local_file` 자원이 파일 하나를 관리한다. 상태는 기본값인 작업 폴더의 `terraform.tfstate` 다.

```hcl
resource "local_file" "proxy_conf" {
  filename        = "${path.module}/live/proxy.conf"
  content         = "worker_connections 1024;\n"
  file_permission = "0644"
}
```

`local_file.app_env` 도 같은 꼴이다(`live/app.env`, 내용은 `LOG_LEVEL=info`).

(실험, OpenTofu 1.13.14 · hashicorp/local 2.9.1 · Linux, 2026-12-31 — 두 번 돌려 출력이 같았다. 출력은 계획의 요약 줄만 추렸다)

```text
== A1 처음: 상태가 비어 있다
  # local_file.app_env will be created
  # local_file.proxy_conf will be created
Plan: 2 to add, 0 to change, 0 to destroy.
Apply complete! Resources: 2 added, 0 changed, 0 destroyed.
== A2 바꾼 것 없이 다시 plan
No changes. Your infrastructure matches the configuration.
plan 종료 코드: 0
== B1 실제를 손으로 고침: proxy.conf 의 1024 → 4096
  # local_file.proxy_conf will be created
Plan: 1 to add, 0 to change, 0 to destroy.
plan 종료 코드: 2
== B2 같은 상황을 -refresh-only 로
Note: Objects have changed outside of OpenTofu
OpenTofu detected the following changes made outside of OpenTofu since the
  # local_file.proxy_conf has been deleted
== B3 apply — 손으로 고친 값은?
Apply complete! Resources: 1 added, 0 changed, 0 destroyed.
worker_connections 1024;
== C1 상태 파일을 잃음 (실제 파일 둘은 그대로 있다)
app.env proxy.conf 
  # local_file.app_env will be created
  # local_file.proxy_conf will be created
Plan: 2 to add, 0 to change, 0 to destroy.
== C2 상태 파일을 되찾음
No changes. Your infrastructure matches the configuration.
== D 설정에서 app_env 블록을 지움
  # local_file.app_env will be destroyed
  # (because local_file.app_env is not in configuration)
Plan: 0 to add, 0 to change, 1 to destroy.
== E 저장한 계획이 낡음
-- 갑: LOG_LEVEL 을 debug 로 바꾸고 plan -out=tfplan
  # local_file.app_env must be replaced
Plan: 1 to add, 0 to change, 1 to destroy.
Saved the plan to: tfplan
-- 을: 그 사이 worker_connections 를 2048 로 바꿔 apply
Apply complete! Resources: 1 added, 0 changed, 1 destroyed.
-- 갑: 저장해 둔 tfplan 을 apply
Error: Saved plan is stale
The given plan file can no longer be applied because the state was changed by
apply 종료 코드: 1
LOG_LEVEL=info
worker_connections 2048;
== F 두 apply 가 동시에 (첫 apply 는 5초 걸리는 자원을 만든다)
Error: Error acquiring the state lock
Error message: resource temporarily unavailable
Lock Info:
  Operation: OperationTypeApply
둘째 apply 종료 코드: 1
첫째 apply 종료 코드: 0
Apply complete! Resources: 1 added, 0 changed, 0 destroyed.
```

- **A**: 처음에는 상태가 비어 있어 둘 다 만든다. 바꾼 것 없이 다시 계획하면 "No changes"이고 `-detailed-exitcode` 의 종료 코드는 0 이다.
- **B**: 실제 파일을 손으로 고치자 계획에 차이가 나왔다(종료 코드 2). `apply` 뒤 파일은 설정의 값 `1024` 로 돌아갔다. 손으로 고친 `4096` 은 어디에도 남지 않았다.
  - B1 이 "고친다"가 아니라 "만든다"로 나온 것은 이 프로바이더의 사정이다. `local_file` 은 파일 내용의 SHA-1 이 상태에 적힌 값과 다르면 그 자원을 상태에서 빼 버린다(`terraform-provider-local` v2.9.1 `resource_local_file.go` 의 `Read`). 그래서 B2 도 "has been deleted"로 읽는다. 문서 "Resource Behavior"는 인자가 바뀐 자원을 제자리에서 고치는 동작(update in-place)을 따로 적는다. 이 실험의 자원에서는 그 동작을 보지 못했다.
- **C**: 상태 파일을 치우자 실제 파일이 둘 다 그대로 있는데도 "2 to add"가 나왔다. 도구는 실제를 뒤져서 자기 것을 찾지 않는다. 묶음이 없으면 없는 것이다. 여기서는 같은 경로에 덮어쓰고 끝나지만, 이름이 겹쳐도 되는 원격 객체라면 두 벌이 된다(장애 2).
- **D**: 블록을 지우는 것이 삭제 요청이다. 계획이 까닭도 적어 준다(`not in configuration`).
- **E**: 갑이 계획을 저장한 뒤 을이 다른 변경을 적용하자, 갑의 저장한 계획은 "Saved plan is stale"로 거절됐다. `app.env` 는 `info` 그대로다. 검토한 계획과 다른 것이 적용되는 일을 도구가 막는다.
  - 속성 하나를 바꿨는데 "must be replaced"(1 to add, 1 to destroy)가 나온 점도 본다. 이 자원은 제자리에서 고칠 수 없다. 파일이라 문제가 없지만 데이터베이스였다면 지워졌다 다시 만들어진다(장애 3).
- **F**: 첫 `apply` 가 도는 동안 둘째 `apply` 는 잠금을 얻지 못해 종료 코드 1 로 끝났다. 첫째는 정상으로 끝났다(4절). 끝난 뒤 상태 파일을 열어 보니 `content` 속성에 파일 내용이 글자 그대로 들어 있었다(4절의 비밀값 문제).

### 4. 상태 파일을 여럿이 쓴다 — 원격 상태 · 잠금 · 비밀값

- 상태가 작업 폴더의 파일이면 혼자 쓸 때는 괜찮다. 팀에서는 사람마다 최신 상태를 갖고 있어야 하고 동시에 실행하지 않아야 하므로 복잡해진다. *원격 상태(remote state)*는 상태를 원격 저장소에 두어 팀이 같은 상태를 쓰게 한다(문서 "Remote State").
- *상태 잠금(state locking)*: 백엔드가 지원하면, 상태를 쓸 수 있는 연산마다 도구가 자동으로 상태를 잠근다. 잠금을 얻지 못하면 진행하지 않는다. 잠금을 지원하지 않는 백엔드도 있다(문서 "State Locking"). 실험 F 의 로컬 백엔드는 운영체제의 API 로 상태를 잠근다(문서 "Backend Type: local").
- `force-unlock` 은 잠금 풀기가 실패했을 때 손으로 푸는 명령이다. 다른 사람이 잠금을 가진 채로 풀면 쓰는 쪽이 둘이 될 수 있다. 문서는 자동으로 풀리지 않은 **자기** 잠금에만 쓰라고 적는다. 실수를 막으려고 잠금 ID 를 요구한다(장애 5).
- 상태에는 자원의 ID 와 **모든 속성**이 들어간다. 데이터베이스 같은 자원이면 초기 비밀번호가 들어갈 수 있다. 로컬 상태는 평문 JSON 파일이다(문서 "Sensitive Data in State"). OpenTofu 에는 상태와 계획 파일을 암호화하는 설정이 따로 있고, 켜야 적용된다(문서 "State and Plan Encryption").
  - 문서의 권고: 민감한 데이터를 이 도구로 관리한다면 **상태 자체를 민감한 데이터로 다룬다.** 원격 상태를 쓰면 로컬 디스크에 상태를 남기지 않고, 백엔드에 따라 저장 시 암호화를 켤 수 있다.
  - 저장한 계획 파일도 같다. 설정 전체와 계획한 값이 들어 있고, 터미널 출력에서 가려진 민감한 값도 계획 암호화를 켜지 않으면 평문으로 저장될 수 있다(문서 "Command: plan"의 `-out`).
  - 그래서 설정 파일은 저장소에 올리고 상태 파일과 계획 파일은 올리지 않는다. 비밀값을 코드 밖에 두는 법은 [security/09](../../security/09-randomness-and-key-management/2-summary.md)의 시크릿 관리 절에 있다.

### 5. GitOps — 저장소를 정본으로 두고 끌어다 맞춘다

3절까지의 도구는 누군가 `apply` 를 실행할 때만 실제를 본다. 실행과 실행 사이에 생긴 드리프트는 다음 실행까지 남는다. GitOps 는 이 틈을 "계속 돌아가는 에이전트"로 메우는 운영 방식이다.

- 이름은 Weaveworks 의 2017년 글에서 왔다. 글은 자기들의 방식을 다섯 줄로 적는다: 프로비저닝과 배포가 선언적이다 · 시스템 상태 전체가 버전 관리 아래 있다 · 운영 변경은 풀 리퀘스트로 한다 · diff 도구가 벌어진 것을 알리고 sync 도구가 수렴시킨다 · 롤백과 감사 로그도 Git 이 준다.
- 뒤에 CNCF 의 GitOps 워킹 그룹이 도구와 무관한 정의를 냈다. OpenGitOps "GitOps Principles" v1.0.0(2021-10-08 릴리스)은 원하는 상태가 갖출 것을 넷으로 적는다.

| 원칙 | 원문의 요지 |
|---|---|
| Declarative | 원하는 상태를 선언적으로 표현한다 |
| Versioned and Immutable | 원하는 상태를 불변성 · 버전 관리를 강제하고 전체 이력을 남기는 방식으로 저장한다 |
| Pulled Automatically | 소프트웨어 에이전트가 원하는 상태의 선언을 출처에서 자동으로 **끌어온다** |
| Continuously Reconciled | 소프트웨어 에이전트가 실제 상태를 계속 관찰하고 원하는 상태를 적용하려 한다 |

- 용어집이 덧붙이는 것(같은 판)
  - *상태 저장소(state store)*: 원하는 상태 선언의 불변 버전을 저장하는 시스템. Git 이 대표 예이고 이름도 거기서 왔지만, 기준(접근 제어 · 감사)을 채우면 다른 시스템도 된다. 3절의 "상태 파일"과는 다른 말이다 — 이쪽은 원하는 상태를 담는다. "Continuous"는 조정이 계속 일어난다는 뜻이지 즉시 일어난다는 뜻이 아니다.
  - 조정이 일어나는 때가 전통적인 CI/CD 와 다르다. CI/CD 의 자동화는 미리 정한 트리거가 일으키고, GitOps 의 조정은 **벌어짐이 있을 때** 일어난다. 벌어짐은 실제가 뜻하지 않게 드리프트해서도, 원하는 상태의 새 버전이 뜻해서 들어와서도 생긴다.

```text
  밀어 넣기(push)                                  끌어다 맞추기(pull)
  커밋 ──> 파이프라인 ──(자격 증명)──> 실제         커밋 ──> 저장소 ◀──(주기적으로 읽음)── 에이전트 ──> 실제
           커밋이 있을 때만 돈다                                                    ▲             │
           실제를 다시 보지 않는다                                                   └── 실제를 관찰 ◀┘
```

- 끌어다 맞추는 에이전트의 두 예(문서로만 확인했다)
  - **Argo CD**(v3.6.7 문서): 애플리케이션 컨트롤러가 실행 중인 상태(live state)를 저장소가 말하는 목표 상태(target state)와 계속 견줘 `OutOfSync` 를 찾아내고, 설정에 따라 바로잡는다. 저장소는 기본으로 3분마다 확인한다(120초 + 최대 60초의 지터). 자동 동기화를 켜도 두 가지는 기본으로 꺼져 있다 — 저장소에서 사라진 자원을 지우는 것(`prune`)과, 클러스터에서 직접 바꾼 것을 되돌리는 것(`selfHeal`).
  - **Flux**(문서 "Core Concepts" · Kustomization 명세): `Kustomization` 의 조정은 `.spec.interval` 마다 돈다. `kubectl edit/patch/delete` 로 클러스터에 가한 변경은 곧 되돌려진다 — 조정을 멈추거나(`.spec.suspend`) 변경을 Git 에 올려야 한다. `.spec.prune` 은 켜고 끄기를 꼭 적어야 하는 칸이다.
- 자동 동기화의 이점으로 Argo CD 문서가 드는 것: CI/CD 파이프라인이 배포하려고 Argo CD API 서버에 직접 접근할 필요가 없어진다. 파이프라인은 매니페스트의 변경을 저장소에 커밋하고 push 할 뿐이다.
- 되돌리기도 커밋이다. Argo CD 는 자동 동기화가 켜진 애플리케이션에 롤백 명령을 쓸 수 없다고 적는다. 저장소가 정본이면 "이전 상태로"는 저장소에서 `git revert` 하는 것이다(실험의 틱 7).
- 3절의 도구와 견주면: `plan` → `apply` 도 조정 한 번이다. 다만 사람이나 파이프라인이 실행할 때만 돌고, 무엇이 자기 것인지를 상태 파일로 안다. 클러스터 안의 에이전트는 계속 돌고, 클러스터의 API 가 실제 상태를 바로 답한다. 조정 루프가 레벨 방식으로 도는 까닭은 [reliability/54](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md)의 동작·원리 2 · 3절에 있다.

### 실험: 밀어 넣기와 끌어다 맞추기 — 손으로 고친 값이 얼마나 남나

구성: 실제 git 저장소를 정본으로 둔다. 원하는 상태는 저장소의 `desired/` 아래 파일, 실제 상태는 `live/` 폴더의 파일이다. 여덟 틱 동안 같은 일이 일어난다 — 커밋 `c1`, 서버에서 손으로 고침(틱 3), 커밋 `c2`, `c2` 를 되돌리는 커밋, 파일을 지우는 커밋. 네 방식으로 돌린다.

- push: 커밋이 있을 때만 실행되고, 그 커밋이 바꾼 파일만 서버에 반영한다(커밋이 지운 파일은 서버에서도 지운다). 실제를 읽지 않는다.
- pull: 틱마다 저장소를 `fetch` 하고 아래 함수로 견준다. `self_heal` 과 `prune` 은 Argo CD 의 같은 이름 설정을 본뜬 것이다.

```python
def reconcile(desired, live_dir, self_heal, prune, last_synced, revision):
    """원하는 상태(desired)와 실제(live_dir)를 견줘 차이를 메운다. 한 일을 글로 돌려준다."""
    live = read_tree(live_dir)
    differing = [name for name in desired if live.get(name) != desired[name]]
    extra = [name for name in live if name not in desired]
    if not differing and not (extra and prune):
        note = "Synced" if not extra else "OutOfSync(남은 것: " + ",".join(extra) + ") — prune 꺼짐"
        return note, revision
    new_revision = revision != last_synced
    if not new_revision and not self_heal:
        return "OutOfSync(" + ",".join(differing + extra) + ") — 알리기만 함", last_synced
    actions = []
    for name in differing:
        with open(os.path.join(live_dir, name), "w") as handle:
            handle.write(desired[name])
        actions.append("씀 " + name)
    if prune:
        for name in extra:
            os.remove(os.path.join(live_dir, name))
            actions.append("지움 " + name)
    elif extra:
        actions.append("남김 " + ",".join(extra))
    return "맞춤: " + " · ".join(actions), revision
```

(실험, Python 3.12.3 · git 2.43.0 · Linux, 2026-12-31 — 두 번 돌려 출력이 같았다. "달랐던 틱"은 틱이 끝난 때에 센다)

```text
--- push
틱1 커밋 c1: proxy=1024, app=info | 배포: 씀 app.env · 씀 proxy.conf | 실제: app=info proxy=1024
틱2 (아무 일 없음) | (실행 없음) | 실제: app=info proxy=1024
틱3 서버에서 손으로 proxy=4096 | (실행 없음) | 실제: app=info proxy=4096  ← 저장소와 다름
틱4 (아무 일 없음) | (실행 없음) | 실제: app=info proxy=4096  ← 저장소와 다름
틱5 (아무 일 없음) | (실행 없음) | 실제: app=info proxy=4096  ← 저장소와 다름
틱6 커밋 c2: app=debug | 배포: 씀 app.env | 실제: app=debug proxy=4096  ← 저장소와 다름
틱7 커밋 c3: c2 를 revert | 배포: 씀 app.env | 실제: app=info proxy=4096  ← 저장소와 다름
틱8 커밋 c4: app.env 를 지움 | 배포: 지움 app.env | 실제: proxy=4096  ← 저장소와 다름
저장소와 실제가 달랐던 틱: 6 / 8 · 저장소 이력: c1 → c2 → Revert "c2" → c4
--- pull (selfHeal=False, prune=False)
틱1 커밋 c1: proxy=1024, app=info | 맞춤: 씀 app.env · 씀 proxy.conf | 실제: app=info proxy=1024
틱2 (아무 일 없음) | Synced | 실제: app=info proxy=1024
틱3 서버에서 손으로 proxy=4096 | OutOfSync(proxy.conf) — 알리기만 함 | 실제: app=info proxy=4096  ← 저장소와 다름
틱4 (아무 일 없음) | OutOfSync(proxy.conf) — 알리기만 함 | 실제: app=info proxy=4096  ← 저장소와 다름
틱5 (아무 일 없음) | OutOfSync(proxy.conf) — 알리기만 함 | 실제: app=info proxy=4096  ← 저장소와 다름
틱6 커밋 c2: app=debug | 맞춤: 씀 app.env · 씀 proxy.conf | 실제: app=debug proxy=1024
틱7 커밋 c3: c2 를 revert | 맞춤: 씀 app.env | 실제: app=info proxy=1024
틱8 커밋 c4: app.env 를 지움 | OutOfSync(남은 것: app.env) — prune 꺼짐 | 실제: app=info proxy=1024  ← 저장소와 다름
저장소와 실제가 달랐던 틱: 4 / 8 · 저장소 이력: c1 → c2 → Revert "c2" → c4
--- pull (selfHeal=True, prune=False) — 틱 3 · 8 만 보임
틱3 서버에서 손으로 proxy=4096 | 맞춤: 씀 proxy.conf | 실제: app=info proxy=1024
틱8 커밋 c4: app.env 를 지움 | OutOfSync(남은 것: app.env) — prune 꺼짐 | 실제: app=info proxy=1024  ← 저장소와 다름
저장소와 실제가 달랐던 틱: 1 / 8 · 저장소 이력: c1 → c2 → Revert "c2" → c4
--- pull (selfHeal=True, prune=True) — 틱 3 · 8 만 보임
틱3 서버에서 손으로 proxy=4096 | 맞춤: 씀 proxy.conf | 실제: app=info proxy=1024
틱8 커밋 c4: app.env 를 지움 | 맞춤: 지움 app.env | 실제: proxy=1024
저장소와 실제가 달랐던 틱: 0 / 8 · 저장소 이력: c1 → c2 → Revert "c2" → c4
```

- push 는 손으로 고친 `4096` 을 끝까지 몰랐다. 그 뒤의 배포 세 번이 모두 성공으로 끝났는데도 서버는 저장소와 달랐다(8틱 가운데 6틱). 알려 주는 것도 없다.
- pull 은 설정에 따라 갈린다. `selfHeal` 이 꺼져 있으면 드리프트를 **알리기만** 하고, 다음 커밋이 들어올 때(틱 6) 함께 되돌린다. 켜져 있으면 그 틱에 되돌린다.
- `prune` 이 꺼져 있으면 저장소에서 지운 파일이 서버에 남는다(틱 8). 저장소만 보고 "지웠다"고 믿으면 틀린다.
- 네 방식 모두 저장소의 이력은 같다. 되돌리기(`c3`)는 이력을 지우지 않고 커밋 하나를 더한다. 무엇을 언제 바꿨고 되돌렸는지가 남는다. 이 실험은 틱으로 센 모형이고, 실제 도구의 주기와 동작은 위 문서의 값을 따른다.

## 쓰이는 자료구조·알고리즘

- **의존 그래프와 위상 정렬** — 자원 사이의 참조가 간선이다. 도구는 이 그래프로 만드는 차례를 정하고 서로 의존하지 않는 자원을 병렬로 다룬다(OpenTofu 소개 문서). 지울 때는 상태에 남긴 의존 관계로 차례를 정한다. 그래프는 [data-structure/08](../../data-structure/08-graph/2-summary.md), 작업 DAG 의 위상 정렬 실험은 [06 CI/CD](../06-ci-cd-pipelines/2-summary.md)에 있다.
- **키로 묶은 두 집합의 차** — 설정의 주소 집합과 상태의 주소 집합을 견줘 "한쪽에만 있는 것"과 "값이 다른 것"을 뽑는다. 환경 둘의 설정을 같은 방식으로 견주는 스크립트가 [software-design/48](../../software-design/48-configuration-and-12factor/2-summary.md)의 적용 3절에 있다.
- **읽은 뒤 바뀌었으면 거절** — 저장한 계획이 낡으면 거절하는 동작(실험 E)은 낙관적 잠금과 같은 생각이다([database/52](../../database/52-offline-concurrency-patterns/2-summary.md)). 상태 잠금(실험 F)은 비관적 잠금 쪽이고, 잠금을 가진 프로세스가 죽었을 때의 문제는 [distributed/12](../../distributed/12-coordination-and-fencing/2-summary.md)가 다룬다.
- **조정 루프(레벨 방식)** — 에이전트는 "무엇이 바뀌었나"가 아니라 "지금 다른가"를 본다. [reliability/54](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md).
- **불변 이력** — 커밋은 내용의 해시로 이름 붙고 고쳐 쓰이지 않는다. 원칙 2 의 "Versioned and Immutable"을 Git 이 채우는 까닭이다([03 git 내부](../03-version-control-and-git-internals/2-summary.md)).

## 적용 — 풀어나가는 법

### 1. 순서 — 손으로 만든 것을 코드로 옮긴다

1. **범위를 작게 잡는다.** 한 번에 전부 옮기지 않는다. 다시 만들 일이 잦거나 여러 벌이 필요한 것부터 정의 파일로 적는다. Fowler 의 실천 "Small changes rather than batches": 갱신이 클수록 오류가 들어 있기 쉽고 찾기 어렵다.
2. **이미 있는 것은 들여온다.** 지우고 다시 만들지 않는다. 설정에 `resource` 블록을 쓰고 `import` 블록으로 실제 객체의 ID 를 그 주소에 묶는다. `import` 블록은 계획 단계에서 미리 볼 수 있다(OpenTofu 문서 "Import").
3. **`plan` 이 "No changes"가 될 때까지 설정을 맞춘다.** 들여온 뒤의 계획에 차이가 나오면 설정이 실제와 다르게 적힌 것이다. 이 상태에서 `apply` 하면 실제가 바뀐다.
4. **상태를 둘 곳을 정한다.** 혼자면 로컬 파일로 시작할 수 있다. 여럿이 쓰거나 자동화에서 돌리면 잠금을 지원하는 원격 백엔드에 둔다. 어느 쪽이든 상태를 백업한다(장애 2).
5. **그다음부터 손으로 고치지 않는다.** Fowler: 누구도 서버에 들어가 그 자리에서 고쳐서는 안 된다(정의를 개발하는 동안만 예외로 둔다). 손으로 고쳤다면 5절의 뒤처리를 한다.

### 2. 파이프라인에 물린다 — PR 에서 plan, 병합 뒤 apply

아래는 흐름의 예시다(돌리지 않았다). 명령과 선택지는 3절의 문서에 있는 것이다.

```bash
# PR 이 열리면: 추측 계획을 만들어 리뷰에 붙인다
tofu plan -no-color -input=false

# 병합되면: 최종 계획을 파일로 만들고, 사람이 읽고, 그 파일을 적용한다
tofu plan -input=false -out=tfplan
tofu show -no-color tfplan          # 저장한 계획을 읽는다
tofu apply -input=false tfplan      # 계획 파일을 넘긴 것이 승인이다
```

- 리뷰어가 보는 것은 코드의 diff 와 계획 둘 다다. 코드 한 줄의 변경이 "replace"를 부를 수 있기 때문이다(실험 E). 코드 리뷰의 기준은 [05](../05-code-review/2-summary.md)에 있다.
- PR 의 추측 계획과 병합 뒤의 최종 계획은 다를 수 있다(3절의 경고). 그래서 적용 직전의 계획을 다시 읽고, 읽은 그 파일을 적용한다. `-auto-approve` 를 쓴다면, 문서는 누구도 이 작업 흐름 밖에서 인프라를 바꾸지 못하게 해 두기를 권한다.
- `tfplan` 은 민감한 값을 담을 수 있다(4절). 파이프라인의 산출물로 남길 때 접근을 제한한다.

### 3. 드리프트를 찾는다 — 정해진 시각의 plan

상태 파일을 가진 도구는 스스로 돌지 않는다. 정해진 시각에 계획만 만들어 종료 코드를 본다(예시 — 돌리지 않았다. 타이머는 [os/45](../../os/45-linux-service-management/2-summary.md)).

```bash
tofu plan -input=false -detailed-exitcode -no-color > plan.txt
case $? in
  0) ;;                                   # 차이 없음
  2) echo "드리프트: plan.txt 를 보라" ;;  # 차이 있음 → 알린다
  *) echo "plan 실패" ;;                   # 오류도 알린다 — 조용히 넘기지 않는다
esac
```

- 차이가 나오면 둘 가운데 하나를 고른다. 실제가 틀렸으면 `apply` 로 되돌린다. 실제가 맞으면(급히 바꾼 것이 옳았다) 설정을 그 값으로 고친다. 고르지 않고 두면 다음 `apply` 가 되돌린다.
- 일부러 다른 주인에게 맡긴 속성은 견줌에서 뺀다. `ignore_changes` 는 다른 프로세스가 고치는 속성을 계획에서 무시하게 한다(문서 "Resource Behavior"). Argo CD 의 `ignoreDifferences` 도 견줌에서 필드를 뺀다 — 문서의 예가 Deployment 의 `/spec/replicas` 다. 다만 기본으로는 `OutOfSync` 인지 가리는 데에만 쓰이고, 동기화할 때는 저장소의 값이 그대로 적용된다. 동기화에서도 빼려면 `RespectIgnoreDifferences=true` 를 켠다(문서 "Sync Options"). 한 필드에 주인을 하나로 두는 까닭과 실험은 [reliability/54](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md)의 적용 3절에 있다.

### 4. 쿠버네티스 없는 서버에서 — 작게 끌어다 맞추기

- GitOps 의 네 원칙은 쿠버네티스를 요구하지 않는다. 용어집은 상태 저장소로 Git 을 대표 예로 들 뿐이다.
- Docker Compose 는 선언에 맞춰 수렴하는 명령을 갖고 있다. `docker compose up` 은 서비스의 컨테이너가 이미 있고 그 뒤에 설정이나 이미지가 바뀌었으면, 컨테이너를 멈추고 다시 만들어 변경을 반영한다(마운트한 볼륨은 유지). Compose 파일에서 사라진 서비스의 컨테이너는 `--remove-orphans` 를 줘야 지운다(Compose 문서 "docker compose up").
- 그래서 서버의 타이머가 "저장소를 `git pull` 하고 `docker compose up --detach` 를 실행"하면 원칙 3(끌어온다)과 4(계속 맞춘다)의 작은 꼴이 된다. 이 구성은 돌려 보지 않았다. 설정이 바뀌지 않은 컨테이너를 손으로 건드린 것까지 이 명령이 되돌리는지는 확인하지 못했다 [?]. 동기화가 실패했을 때 알리는 길도 따로 만들어야 한다.
- 서버에 접속할 자격 증명을 파이프라인에 두지 않아도 된다는 점은 그대로다. 서버가 저장소를 읽을 권한만 있으면 된다.

### 5. 급할 때 손으로 고쳤다면 — 뒤처리

- 사고 중에는 손으로 고치는 것이 맞을 때가 있다([reliability/26](../../reliability/26-incident-response-and-postmortem/2-summary.md)의 완화 먼저). 문서도 그 경우를 적는다 — `-refresh-only` 는 "사고에 대응하는 동안" 평소 흐름 밖에서 일부러 바꾼 것에 기록을 맞출 때 쓸모가 있다.
- 손으로 바꾼 것을 되돌리는 에이전트가 도는 곳에서는 먼저 조정을 멈춘다(Flux 의 `suspend`). 멈추지 않으면 고친 것이 곧 되돌려진다. 끝나면 같은 변경을 코드에 옮기고, `plan` 이 "No changes"인지 확인한 뒤 조정을 다시 켠다. 옮기지 않은 손 수정은 다음 반영 때 사라진다(장애 1).

## 장애 시나리오와 대처

### 1. 손으로 고친 값이 다음 반영에 사라진다

- **현상**: 장애 중에 서버에서 직접 고친 설정이 며칠 뒤 원래 값으로 돌아가 같은 장애가 다시 난다.
- **보이는 형태**: 다른 변경을 `apply` 했는데 관계없는 자원에도 변경이 실행됐다. 실험 B3 — `4096` 으로 고친 파일이 `1024` 로 돌아갔다. 손으로 바꾼 것을 되돌리는 에이전트가 도는 곳에서는 다음 커밋을 기다리지 않고 돌아간다(실험의 `selfHeal=True` 틱 3).
- **원인**: 고친 곳이 실제 상태이고 원하는 상태(설정 파일 · 저장소)는 그대로다. 도구는 설정대로 되돌린 것이다.
- **대처**: 손으로 고친 뒤에는 코드에 옮긴다(적용 5). 다른 변경을 올릴 때 계획에 내가 고치지 않은 자원이 보이면 멈추고 그 차이의 주인을 찾는다.

### 2. 상태를 잃거나 두 벌이 됐다 — 전부 다시 만들려 한다

- **현상**: `plan` 이 이미 있는 자원 전부를 "만든다"고 한다.
- **보이는 형태**: `Plan: N to add, 0 to change, 0 to destroy` 에서 N 이 자원 전체 수다(실험 C1). 그대로 적용하면 이름 충돌 오류가 나거나, 이름이 겹쳐도 되는 자원은 두 벌이 생겨 비용이 는다.
- **원인**: 상태 파일을 지웠거나, 다른 PC 에서 상태 없이 실행했거나, 상태를 둘 곳이 바뀌었다. 묶음이 없으면 도구는 실제에 있는 것을 자기 것으로 알지 못한다.
- **대처**: 적용하지 않는다. 백업에서 상태를 되찾는다 — `state pull` · `state push` 는 백엔드의 상태 파일을 통째로 읽고 쓴다(문서 "Recovering from State Disasters"). 백업이 없으면 자원마다 `import` 로 다시 묶는다. 상태를 원격에 두고 버전을 남기면 이 일이 드물어진다.

### 3. 계획을 읽지 않고 적용했다 — 고치는 줄 알았는데 지우고 다시 만든다

- **현상**: 속성 하나를 바꾸는 변경을 적용했더니 자원이 지워졌다 새로 생겼다. 데이터가 든 자원이면 데이터가 사라진다.
- **보이는 형태**: 계획에 `must be replaced` 와 `1 to add, 0 to change, 1 to destroy` 가 있었다(실험 E 의 갑). 지운 뒤 만드는 차례라 그 사이 서비스가 끊긴다.
- **원인**: 그 인자는 원격 API 가 제자리에서 고치게 해 주지 않는다. 기본 동작이 지운 뒤 다시 만들기다.
- **대처**: 계획의 요약 줄에서 `destroy` 수부터 읽는다. 다시 만들 수 없는 자원에는 `prevent_destroy` 를 둔다. 끊김이 문제면 `create_before_destroy` 를 검토한다(이름이 겹칠 수 없는 자원에는 못 쓸 수 있다 — 같은 문서). 파이프라인에서 `destroy` 가 0 이 아닌 계획은 따로 승인받게 한다.

### 4. 검토한 계획과 다른 것이 적용된다

- **현상**: PR 에서 본 계획은 변경 하나였는데 병합 뒤 적용에서 다른 자원도 바뀌었다.
- **보이는 형태**: PR 의 계획과 적용 로그의 `Plan:` 줄이 다르다. 저장한 계획을 썼다면 `Error: Saved plan is stale` 로 멈춘다(실험 E).
- **원인**: 추측 계획을 만든 뒤에 다른 변경이 먼저 적용됐거나 실제가 밖에서 바뀌었다. 추측 계획은 그 순간의 사진이다.
- **대처**: 적용 직전에 계획을 다시 만들어 읽고 그 파일을 적용한다(적용 2). 낡았다는 오류는 고장이 아니다 — 다시 계획한다. 같은 설정에 대한 적용은 하나씩 차례로 돌게 한다.

### 5. 잠금이 남아 아무도 적용하지 못한다 — 또는 잠금을 억지로 풀어 둘이 쓴다

- **현상**: 모든 실행이 `Error acquiring the state lock` 으로 끝난다(실험 F 의 오류).
- **보이는 형태**: 오류에 잠금 정보(누가 · 어떤 연산)가 찍힌다. 그 실행은 이미 죽어 있다.
- **원인**: `apply` 하던 프로세스가 잠금을 풀기 전에 죽었다. 문서의 예는 실행하던 VM 이 통째로 사라진 경우다.
- **대처**: 잠금을 건 프로세스가 정말 끝났는지 먼저 확인한다. 문서: 그 프로세스에 무슨 일이 있었는지 완전히 확신하기 전에는 `force-unlock` 을 실행하지 말라. 살아 있는 실행의 잠금을 풀면 둘이 동시에 상태를 써서 상태가 깨질 수 있다. 푼 뒤에는 `plan` 으로 상태와 실제를 견준다.

### 6. "전부 없어졌다"로 읽고 전부 지우거나 잊는다

- **현상**: 자격 증명이나 출처가 잘못됐을 뿐인데 도구가 관리하던 것을 한꺼번에 지우거나 상태에서 뺀다.
- **보이는 형태**: 실제를 "없다"로 잘못 읽으면 `-refresh-only` 계획에 관리하던 자원 전부가 `has been deleted` 로 나오고, 보통 계획은 전부 다시 만든다고 한다(실험 B1 · B2 와 같은 꼴). 설정이 비어 보이면 거꾸로 전부 삭제로 나온다(실험 D 와 같은 꼴). 에이전트 쪽에서는 저장소 경로를 잘못 가리키자 자원이 사라지기 시작한다.
- **원인**: "읽지 못했다"와 "없다"를 구분하지 못했다. `tofu refresh` 가 더는 권장되지 않는 까닭이 이것이다 — 프로바이더의 자격 증명이 잘못 설정되면 관리하던 객체가 모두 지워졌다고 오해해, 확인 없이 상태에서 전부 빼 버릴 수 있다(문서 "Command: refresh").
- **대처**: 상태를 고치는 일도 계획을 보고 한다(`apply -refresh-only` 는 확인을 묻는다). Argo CD 는 같은 실수를 막는 장치를 기본으로 켜 둔다 — 자동 `prune` 은 목표 자원이 하나도 없을 때 애플리케이션이 비게 되는 것을 막고, 풀려면 `allowEmpty` 를 따로 켜야 한다. 삭제가 한꺼번에 많이 나오는 계획은 사람이 멈추게 한다.

## 핵심 문장

- 코드형 인프라는 설정 · 상태 · 실제 셋을 견준다 — 상태는 "설정의 이 주소가 실제의 이 객체다"라는 묶음이고, 잃으면 도구는 이미 있는 것을 전부 다시 만들려 한다.
- `plan` 은 바꾸기 전에 바뀔 것을 보여 준다 — 먼저 읽을 것은 지우는 줄과 바꿔 치우는 줄이고, 적용할 것은 방금 읽은 그 계획이다.
- 손으로 고친 것은 원하는 상태에 없으므로 다음 반영이 되돌린다 — 급해서 고쳤다면 코드에 옮겨야 고친 것이다.
- 상태 파일과 계획 파일에는 속성 값이 그대로 들어간다 — 설정은 저장소에, 상태는 잠금과 접근 제어가 있는 곳에 둔다.
- GitOps 는 원하는 상태를 선언하고, 버전을 남기고, 에이전트가 끌어와, 계속 맞추는 것이다 — 밀어 넣는 파이프라인은 커밋과 커밋 사이의 드리프트를 보지 못한다.
- 자동으로 되돌리기(`selfHeal`)와 자동으로 지우기(`prune`)는 기본으로 꺼져 있는 도구가 있다 — 저장소만 보고 실제가 같다고 믿지 않는다.

## 관련 주제·근거

- 선행
  - [06-ci-cd-pipelines](../06-ci-cd-pipelines/2-summary.md) — 파이프라인 · 배포에서 사람 손을 빼기. 읽는 자리의 앞 주제는 [08-container-image-optimization](../08-container-image-optimization/2-summary.md)
  - [software-design/48-configuration-and-12factor](../../software-design/48-configuration-and-12factor/2-summary.md) — 설정과 코드의 분리 · 환경 사이 드리프트
- 후속·연결
  - [reliability/54-container-orchestration-and-reconciliation](../../reliability/54-container-orchestration-and-reconciliation/2-summary.md) — 선언형 · 조정 루프 · 레벨 방식 · 한 필드에 주인 하나
  - [reliability/56-configuration-change-safety](../../reliability/56-configuration-change-safety/2-summary.md) — 변경을 단계로 나눠 반영하고 되돌리기
  - [reliability/46-disaster-recovery](../../reliability/46-disaster-recovery/2-summary.md) · [reliability/13-idempotency](../../reliability/13-idempotency/2-summary.md) · [reliability/26-incident-response-and-postmortem](../../reliability/26-incident-response-and-postmortem/2-summary.md) — DR 리전의 드리프트 · 멱등 · 완화가 먼저인 경우
  - [03-version-control-and-git-internals](../03-version-control-and-git-internals/2-summary.md) · [05-code-review](../05-code-review/2-summary.md) — 불변 이력 · 계획을 함께 리뷰하기
  - [13-build-vs-buy-and-adoption](../13-build-vs-buy-and-adoption/2-summary.md) — Terraform 의 라이선스 변경과 OpenTofu
  - [security/09-randomness-and-key-management](../../security/09-randomness-and-key-management/2-summary.md) · [os/45-linux-service-management](../../os/45-linux-service-management/2-summary.md) — 시크릿을 코드 밖에 · 타이머
  - [database/52-offline-concurrency-patterns](../../database/52-offline-concurrency-patterns/2-summary.md) · [distributed/12-coordination-and-fencing](../../distributed/12-coordination-and-fencing/2-summary.md) — 낙관적 잠금 · 잠금을 가진 쪽이 죽을 때
- 문서(모두 2026-12-31 에 원문을 받아 확인)
  - Martin Fowler, "InfrastructureAsCode"(2016-03-01) — 정의와 실천 여섯 <https://martinfowler.com/bliki/InfrastructureAsCode.html> · "SnowflakeServer"(2012-07-10) <https://martinfowler.com/bliki/SnowflakeServer.html>
  - OpenTofu 문서 v1.13.14(저장소 `opentofu/opentofu` 의 `website/docs`) — "What is OpenTofu?" · "State" · "Purpose of OpenTofu State" · "Remote State" · "State Locking" · "Sensitive Data in State" · "State and Plan Encryption" · "Recovering from State Disasters" · "Command: plan" · "Command: apply" · "Command: refresh" · "Resource Behavior"(lifecycle) · "Import" · "Backend Type: local" <https://opentofu.org/docs/>
  - Terraform 문서 "Purpose of Terraform State"(v1.14 · v1.17) — OpenTofu 문서와 줄 단위로 견줌. "Command: plan"(v1.14)은 추측 계획 · `-refresh-only` · `-detailed-exitcode` 가 있는 것만 봤다 <https://developer.hashicorp.com/terraform/language/state/purpose>
  - `terraform-provider-local` v2.9.1 `internal/provider/resource_local_file.go` — 내용의 SHA-1 이 다르면 상태에서 뺀다 <https://github.com/hashicorp/terraform-provider-local>
  - Ansible 문서 용어집 "Idempotency" · "Resource Model" <https://docs.ansible.com/ansible/latest/reference_appendices/glossary.html>
  - OpenGitOps "GitOps Principles" · "Glossary" v1.0.0(2021-10-08) <https://github.com/open-gitops/documents/releases/tag/v1.0.0>
  - Weaveworks, "GitOps - Operations by Pull Request"(2017-08-07) — 원래 주소가 닫혀 웹 아카이브의 사본으로 읽었다 <https://web.archive.org/web/2018/https://www.weave.works/blog/gitops-operations-by-pull-request>
  - Argo CD 문서 v3.6.7 — "Automated Sync Policy" · "Core Concepts" · "Architectural Overview" · "Diffing Customization" · "Sync Options" · FAQ(저장소 확인 주기) <https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/>
  - Flux 문서 "Core Concepts"(2026-12-31 의 `main`) · kustomize-controller "Kustomization" 명세 <https://fluxcd.io/flux/concepts/>
  - Docker Compose 문서 "docker compose up"(저장소 `docker/compose` 의 `docs/reference`) <https://docs.docker.com/reference/cli/docker/compose/up/>
- 실험 목록
  - OpenTofu 1.13.14 · hashicorp/local 2.9.1 · Linux, 2026-12-31 — A: 빈 상태에서 만들기와 "No changes" · B: 실제를 손으로 고침(종료 코드 2, `-refresh-only`, 적용 뒤 값) · C: 상태 파일을 잃음과 되찾음 · D: 블록을 지움 · E: 저장한 계획이 낡음 · F: 동시에 두 `apply`(잠금)
  - Python 3.12.3 · git 2.43.0 · Linux, 2026-12-31 — 밀어 넣기와 끌어다 맞추기 네 방식을 여덟 틱 동안(모형)
  - 돌리지 않은 것: Terraform · Argo CD · Flux · Ansible · Docker Compose(문서의 설명을 옮겼다). 적용 2 · 3절의 명령 묶음은 예시다. 클라우드 자원 · 원격 백엔드 · `import` · `force-unlock` 은 문서로만 확인했다
