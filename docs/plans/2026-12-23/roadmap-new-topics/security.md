# 로드맵의 새 주제 — security 기록

새로 쓴 주제마다 범위 · 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것을 적는다.

## 32-container-and-sandbox-isolation — 컨테이너와 샌드박스 격리 (2026-12-23)

### 범위

컨테이너는 보안 경계인가. 나가는 길 네 갈래(커널의 시스템 콜 · 런타임 · 넘겨받은 것 · 이미지 안의 내용)를 세우고, 갈래마다의 장치를 다뤘다: user namespace와 rootful · `userns-remap` · rootless, capability 기본 목록과 `--privileged`, no_new_privs, seccomp 프로필, 읽기 전용 루트와 가린 경로, 샌드박스 런타임(gVisor · Kata · Firecracker), 이미지 검사, 탈출의 꼴(Docker 소켓 · privileged · runc 취약점).

파일: `1-question.md`(10문) · `2-summary.md` · `3-answer.md` · `4-study.md`(절 10 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.5절에 한 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `24 → 32 → 25`로 넣었다.

### 이미 있어 뺀 것과 가리킨 글

- namespace · cgroup · overlayfs · PID 1의 설명 — `cs/os/28-containers-namespaces-cgroups`에 있다. 다시 정의하지 않고 들머리와 관련 주제에서 가리켰다. cgroup 한도는 "굳힌 실행의 꼴"에서 옵션 이름만 썼다.
- 최소 베이스 이미지(slim · distroless · alpine)와 셸 없는 이미지의 디버깅 — `cs/engineering-practice/08-container-image-optimization`에 있다. 8절 끝에서 가리키기만 했다.
- SBOM · 서명 · 업데이트 운영 — `cs/security/25-supply-chain-security`에 있다. 이미지 검사는 "목록을 맞춰 보는 방식과 그 한계"까지만 쓰고 나머지는 가리켰다.
- capability의 정의와 집합(permitted · effective · bounding) · uid · 권한 비트 — 선수 주제 `os/40-users-permissions-and-capabilities`의 몫이다. 이 작업 트리에는 아직 없어 링크하지 못하고 글자로만 적었다. 여기서는 "root 권한을 쪼갠 조각"이라는 한 줄과 런타임이 남기는 목록만 썼다.
- seccomp는 `cs/os/01` · `cs/os/02`에 낱말로만 나온다(권한 검사의 한 층 · 사용자 알림의 재시작 예외). 겹치는 설명이 없어 그대로 썼다.
- `languages/` · `playground/` · `history/`에서 rootless · user namespace · seccomp · gVisor로 찾은 결과: 정리 글 수준의 설명은 없었다.

### 연 출처(2026-12-23에 받음)

- man7.org — user_namespaces(7)(안과 밖의 권한 · capability의 범위 · 매핑 · overflow ID · 줄 수 한도) · seccomp(2)(필터의 상속 · no_new_privs 요구 · `EACCES`) · capabilities(7)(받기만 함 — 글에는 인용하지 않음) · PR_SET_NO_NEW_PRIVS(2const) · proc_pid_status(5)(`Uid` · `NoNewPrivs` · `Seccomp` 칸의 뜻)
- 리눅스 커널 저장소 `Documentation/userspace-api/no_new_privs.rst` · `seccomp_filter.rst`
- docker/docs 저장소의 원문 — Engine security · seccomp · userns-remap · rootless(index · tips · troubleshoot) · linux-postinstall. docker/cli 저장소 `container_run.md`(`--privileged` · `--read-only` · `no-new-privileges`)
- moby 저장소 `daemon/pkg/oci/caps/defaults.go`(기본 capability 14개) · moby/profiles `seccomp/default.json`(묶음별 이름 수를 직접 셈)
- opencontainers/runtime-spec `config.md` · `config-linux.md`
- kubernetes/website 원문 — Pod Security Standards · User Namespaces · Security Context · RuntimeClass · feature gate `UserNamespacesSupport` · `dl.k8s.io/release/stable.txt`(v1.38.0)
- gVisor README · `g3doc/architecture_guide/security.md`("relatively expensive"의 출처) · `platforms.md` · `performance.md` · Kata Containers README · Firecracker `docs/design.md` · bubblewrap README
- NVD API — CVE-2019-5736 · CVE-2024-21626 · CVE-2022-0185 · CVE-2022-0492(글에는 쓰지 않음) · CVE-2026-31431. GitHub API — runc 보안 권고 목록(GHSA-xr7r-f8xq-vfvv · GHSA-9493-h29p-rfm2 등)
- NIST SP 800-190 PDF(2.2 · 3.4.1 · 3.4.3 · 3.5.2절)
- Ubuntu 24.04 릴리스 노트(discourse 원문) · Ubuntu 블로그(23.10의 user namespace 제한) · 이 PC에 깔린 AppArmor 프로필 `unprivileged_userns`(글에는 인용하지 않음)
- Trivy README · `docs/guide/scanner/vulnerability.md`

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · gcc 13.3.0 · util-linux 2.39.3, 권한 없는 사용자.

- 돌림(AppArmor 프로필 없는 프로세스 — `aa-exec -p unconfined`로 바꿔서): `unshare -U`에서 `id`가 65534(nobody) · 빈 `uid_map`, `unshare -Ur`의 `EPERM`과 `kernel.apparmor_restrict_unprivileged_userns = 1`.
- 돌림(프로필이 붙은 셸 그대로): `unshare -Ur --uts`에서 uid 0 · `uid_map`이 `0 1000 1` · `CapEff: 000001ffffffffff` · namespace 안의 hostname 바꾸기 성공(호스트의 이름은 그대로임을 확인). 새 UTS namespace 없이 hostname 바꾸기와 `date -s`는 거절.
- 실험을 돌린 셸의 AppArmor 라벨에 따라 결과가 갈린다. 처음에는 한쪽 결과(`EPERM`)만 실려 있었고 "namespace 안의 `CapEff`가 0"을 제한의 증거로 읽었는데, 그것은 uid가 0이 아닌 채 `execve`하면 capability를 잃는 보통의 동작(user_namespaces(7))이라 증거가 못 된다 — 그 풀이를 빼고 두 라벨의 결과를 나란히 실었다.
- 돌림: `setpriv --no-new-privs`로 setuid-root 프로그램(`passwd`)의 `Uid` 줄이 `1000 0 0 0`에서 `1000 1000 1000 1000`으로 바뀜.
- 돌림: C로 건 seccomp BPF 필터 — no_new_privs 없이는 `EACCES`, 필터 뒤 `unshare`가 `EPERM`, `execve` 뒤에도 `Seccomp: 2`.
- 돌리지 못함: Docker · 쿠버네티스 · gVisor · Trivy의 명령(Docker를 쓰지 않는 조건 · 도구 없음). 글에는 "돌리지 않았다"고 밝히고 문서의 뜻만 옮겼다.
- 돌리지 않음: bubblewrap으로 읽기 전용 루트를 짓는 실험(도구가 깔려 있지 않다).

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/os/28-containers-namespaces-cgroups/2-summary.md` — `## 관련 주제·근거`의 "연결" 목록에 `[security/32-container-and-sandbox-isolation](../../security/32-container-and-sandbox-isolation/2-summary.md) — 같은 장치를 격리(보안)의 관점에서` 한 줄. 본문 1절의 namespace 표에서 User 줄을 읽은 독자가 넘어올 자리다.
- `cs/security/25-supply-chain-security/2-summary.md` — `## 관련 주제·근거`의 "후속·연결"에 `[32-container-and-sandbox-isolation](../32-container-and-sandbox-isolation/2-summary.md) — 이미지 검사의 한계와 실행할 때의 격리` 한 줄.
- `cs/engineering-practice/08-container-image-optimization/2-summary.md` — `## 관련 주제·근거`의 연결 목록에 이 주제로 가는 한 줄(최소 베이스를 고른 뒤의 실행 설정).
- `cs/os/35-virtualization-hypervisor/2-summary.md` — 관련 주제에 한 줄(경량 VM을 컨테이너 런타임으로 쓰는 쪽).
- `cs/security/01-security-principles/2-summary.md` — 후속 목록에 한 줄(최소 권한 · 심층 방어의 운영 예).
- 새 주제 `os/40-users-permissions-and-capabilities`와 `security/31-security-misconfiguration-and-hardening`이 쓰이면: 이 글의 `### 3.` 첫 문단과 `## 관련 주제·근거`의 "선행"에서 글자로만 적은 `os/40`을 링크로 바꾸고, 31의 관련 주제에 이 글로 오는 한 줄을 넣는다.

### 확인하지 못한 것

- gVisor · 경량 VM의 오버헤드 수치 — 문서의 정성적 서술만 옮겼다. 재지 않았다.
- CVE-2026-31431의 내용 — NVD의 설명이 커널 커밋 메시지뿐이라, "AF_ALG 때문에 Docker 기본 프로필에 더해졌다"는 Docker 문서의 표만 근거로 썼다.
- Ubuntu 블로그가 인용한 "44%의 익스플로잇이 권한 없는 user namespace를 썼다"는 Google 보고 — 원문을 열지 못해 글에 쓰지 않았다.
- `default.json`의 "조건 없이 허용 359개"는 2026-12-23에 받은 판을 직접 센 값이다. 판이 바뀌면 달라진다. Docker 문서의 "around 44 system calls out of 300+"와 같은 기준의 수는 아니다(문서의 수는 막는 쪽).
- 쿠버네티스 · Docker의 옵션이 실제로 내는 동작은 문서 근거이고 이 PC에서 실행해 보지 않았다.
- NIST SP 800-190은 2017-09 판이다. 그 뒤의 개정 여부는 확인하지 않았다.
- Ubuntu의 제한이 어떻게 걸리는지(프로필 없는 프로세스가 user namespace를 만들면 `unprivileged_userns` 프로필로 옮겨지고 그 프로필이 capability를 거부한다)는 이 PC의 `/etc/apparmor.d/unprivileged_userns`와 커널 감사 로그에서 봤다. 글에는 릴리스 노트의 문장만 근거로 쓰고 이 기제는 적지 않았다.
- 프로필이 붙은 프로세스에서 매핑이 된 것은 그 프로필(complain 모드)의 동작이다. 프로필마다 다를 수 있어 글에서는 "프로필이 붙은 셸에서는 됐다"는 관찰까지만 적었다.
- "(해석)" 표시 둘(정리 글의 읽기 전용 루트의 효과 · 정답 7의 "우리 팀 서비스에는 굳힌 runc로 충분하다"는 판단)은 출처의 문장이 아니라 쓴 쪽의 풀이다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 70개(영문 인용 24개 · 판 번호와 날짜 · 수치 · 기본값 · CVE 설명과 수정판 · 실험 출력)를 출처를 새로 받아 대조했다(man7.org · 커널 문서 · moby · moby/profiles `default.json`(조건 없이 허용 359 · `CAP_SYS_ADMIN` 조건 26 · `CAP_SYS_MODULE` 조건 3을 다시 셈) · docker/docs · docker/cli · kubernetes/website · `dl.k8s.io` · gVisor · Kata · Firecracker · bubblewrap · Trivy · OCI runtime-spec · NVD API · runc 보안 권고(GitHub API) · NIST SP 800-190 PDF · Ubuntu 릴리스 노트와 블로그). 실험 셋(user namespace · `setpriv --no-new-privs` · C seccomp 필터)은 같은 환경에서 다시 돌려 출력이 같았다. 고친 것 셋: ① 1024 아래 포트를 capability 없이 여는 `bind`는 `EPERM`이 아니라 `EACCES`(Permission denied)를 낸다(bind(2) · 이 PC에서 확인) — 장애 4의 오류 분류 · 정답 10 · 바꾼 질문 Q10을 바로잡고 bind(2)를 근거에 더함. ② `--device`를 "Docker CLI 문서의 권고"로 묶은 문장 — 문서의 경고가 권하는 것은 `--cap-add`뿐이라 둘을 갈라 적음. ③ `date -s` 실험 출력에서 빠졌던 마지막 줄(실패 뒤에도 찍는 시각)을 채우고 뜻을 한 줄 덧붙임. 남은 약한 곳: "`AF_ALG`는 CVE-2026-31431 때문에 더해졌다"는 Docker 문서 표의 서술(막는 까닭)에서 "더해졌다"를 읽어 낸 것이다. Docker가 컨테이너의 network namespace에서 낮은 포트 제한(`net.ipv4.ip_unprivileged_port_start`)을 바꾸는지는 확인하지 않았다 — 바꾼다면 컨테이너 안에서는 포트 오류가 나지 않을 수 있다.
