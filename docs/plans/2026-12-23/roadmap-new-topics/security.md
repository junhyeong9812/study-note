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

## 31-security-misconfiguration-and-hardening — 보안 설정 오류와 하드닝 (2026-12-31)

### 범위

코드가 아니라 설정이 연 길. 설정 오류가 생기는 네 자리(바뀌지 않은 기본값 · 남아 있는 기능 · 새는 정보 · 빠진 지시)를 세우고 자리마다 다뤘다: 기본 계정과 기본 비밀번호(없애는 세 방법의 맞바꿈), 열린 관리 포트(듣는 주소 · Redis protected mode · Docker 데몬의 TCP 소켓), 디버그 엔드포인트(Spring Boot Actuator의 접근 · 노출 · 값 가리기 세 층 · Go `net/http/pprof` · Django `DEBUG` · devtools), 자세한 에러(응답과 로그의 나눔 · 버전 배너), 보안 헤더(HSTS의 운영 결정과 preload · `frame-ancestors`와 `X-Frame-Options` · `nosniff`), 하드닝 베이스라인(NIST SP 800-123 · CIS Benchmarks의 Level 1 · 2 · 자동 점검).

파일: `1-question.md`(10문 — 질문이 쓰는 코드 · 설정 · 출력은 질문마다 몸 안에 넣음) · `2-summary.md`(455줄) · `3-answer.md` · `4-study.md`(절 12 · 새 질문 1 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.5절에 한 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `24 → 31 → 32 → 25`로 넣었다(31과 32가 둘 다 "25 앞"이라, 일반 편인 31을 컨테이너 편인 32 앞에 뒀다).

### 이미 있어 뺀 것과 가리킨 글

- HSTS의 정의와 브라우저 동작(스킴 교체 · 오류 때 연결 종료 · 우회 없음) — `cs/network/49-what-happens-when-url`에 있다. 다시 정의하지 않고 표와 6절 들머리에서 가리켰다. 이 글은 설정을 정할 때의 결정(`max-age` · `includeSubDomains` · preload · 평문 응답에서의 무효)만 썼다.
- CSP의 스크립트 · 자원 지시어 — `cs/security/19-xss-and-csp`. 이 글은 `frame-ancestors`만 썼다(cs 아래에서 `frame-ancestors` · 클릭재킹으로 찾은 결과 0건).
- 쿠키 속성(`Secure` · `HttpOnly` · `SameSite`)과 CORS 설정 — `cs/security/11` · `20` · `21`. A02의 CWE 목록에 들어 있지만 표에서 가리키기만 했다.
- SSH 서버 설정 굳히기 — `cs/network/54-ssh-protocol-and-tunnels`의 적용 3절. 3절 끝에서 가리켰다.
- 컨테이너의 실행 설정 · Docker 소켓이 호스트 root와 같은 까닭 — `cs/security/32-container-and-sandbox-isolation`. Docker 데몬의 TCP 포트는 "열린 관리 포트"의 예로만 쓰고 까닭은 32로 넘겼다.
- OWASP Top 10의 목록과 A02의 요약 — `cs/engineering-practice/15-security-standards`(목록)와 `cs/engineering/development-standards/security-standards`(A02 한 절의 점검 질문)에 있다. 겹치는 것은 정의 한 줄과 시나리오 인용이고, 그 글들은 원리 · 실험 · 헤더 · 베이스라인을 다루지 않아 그대로 썼다.
- 설정 변경을 안전하게 내보내기 · 설정과 환경의 나눔 — `cs/reliability/56-configuration-change-safety` · `cs/software-design/48-configuration-and-12factor`. 7절 끝에서 가리켰다.
- `playground/python/python-web/13-cors-csrf`가 보안 헤더를 Django · Flask 설정으로 한 절 다룬다(이름과 한 줄 뜻). 정리 글 수준의 겹침은 아니어서 그대로 썼고 가리키지는 않았다(cs에서 playground로 가는 링크의 관례가 이 영역에 없다).
- 로그에 남기는 쪽의 규칙 — `cs/security/26-security-logging-and-audit`. 5절에서 가리켰다.

### 연 출처(2026-12-31에 받음)

- OWASP — Top 10:2025 A02 페이지(정의 · 조건 · 예방 · 시나리오 넷 · 수치 표 · CWE 16개) · 2025 소개 글(5위에서 2위로) · API Security Top 10 2023 API8(저장소 원문) · Cheat Sheet Series 저장소의 HTTP Headers · Error Handling 원문
- CWE — CWE-1392 · CWE-489 · CWE-209의 Description
- NIST SP 800-123 PDF(2008-07) — 4.2 · 4.2.1 · 4.2.2절 · 용어집의 Hardening
- CIS Benchmarks FAQ(합의 과정 · Level 1 · Level 2 · 무료 PDF)
- RFC 6797(6.1.1 · 6.1.2 · 7.1 · 7.2 · 8.1 · 11.2 · 12.3 · 14.4 · 14.6절) · hstspreload.org(제출 조건 · 계속 지킬 조건 · opt-in 권고) · RFC 7034 · CSP Level 3(W3C Working Draft 2026-12-08, 6.4.2 · 6.4.2.2절) · Fetch 표준 3.6절
- spring-projects/spring-boot `v4.2.1` 태그 — `actuator/endpoints.adoc` · `actuator/monitoring.adoc` · how-to `actuator.adoc` · `webserver.adoc` · `web/servlet.adoc` · `using/devtools.adoc` · `ErrorProperties.java` · autoconfigure의 `spring-devtools.properties`. 릴리스 목록은 GitHub API로 확인(2026-12-18의 v4.2.1이 가장 새 것)
- spring-projects/spring-security `main` — `features/exploits/headers.adoc` · `servlet/exploits/headers.adoc`
- Redis 문서 저장소의 security 글 · redis 저장소 `redis.conf`(unstable) · docker/docs의 `daemon/remote-access.md` · `security/protect-access.md` · Elasticsearch 8.0 release highlights
- golang/go `go1.27.1` — `net/http/pprof/pprof.go` · `net/http/server.go`
- django/django `main` — `docs/ref/settings.txt`(`DEBUG`) · `docs/howto/deployment/checklist.txt`
- nginx.org — `ngx_http_headers_module`(`add_header` · `add_header_inherit`) · `ngx_http_core_module`(`server_tokens`) · `ngx_http_autoindex_module`(받기만 함) · 내려받기 페이지(1.28 계열이 있는지)
- 열지 못한 것: CISA의 기본 비밀번호 권고와 Mirai 경보(HTTP 403) — 글에 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · Gradle 9.9.4 · Go 1.27.1 · curl 8.5.0, 권한 없는 사용자, 2026-12-31(한국 시각 23시 55분 ~ 58분).

- 돌림: Spring Boot 4.2.1(webmvc + actuator) 앱 — 기본값(`health`만 · `/actuator/env` 404 · 오류 응답에 메시지와 트레이스 없음), `exposure.include=*`(값 `******`), `show-values=always`(가짜 값이 그대로 · `heapdump` 404), `spring.web.error.include-message` · `include-stacktrace=always`(메시지와 48줄 트레이스), 관리 포트를 `127.0.0.1`로 나눈 실행의 `ss -ltn`.
- 돌림: Spring Boot 4.2.1 + Spring Security 7.2.1 앱 — 평문 요청의 기본 헤더 여섯, HSTS 없음, `X-Forwarded-Proto: https`만으로는 없음, `server.request.header.forwarded.strategy=web-server`(옛 이름 `server.forward-headers-strategy=native`로도 같은 결과) 뒤에는 있음. 생성된 비밀번호가 세 번의 실행에서 서로 달랐다(값은 적지 않았다).
- 돌림: Go `net/http/pprof` — import만으로 `/debug/pprof/cmdline`에서 실행 인자가 읽힘, 듣는 주소에 따른 `ss -ltn` 표시.
- 돌림: 베이스라인 점검 셸 스크립트를 두 앱에 돌린 결과와 종료 코드.
- 실험 출력의 순서: 정리 글의 Actuator 블록에서 (2)의 값(`******`)은 관리 포트를 나눈 실행에서, 링크 목록과 `heapdump` 404는 (3)의 실행에서 본 것이다. 글에 그렇게 적었다.
- 돌림(출처 대조 때 더함): nginx 1.28.3 · 1.30.9를 소스에서 빌드해 평문 포트로 — `add_header` 상속 · `always` · `add_header_inherit merge`.
- 돌리지 못함: nginx의 TLS 설정. Redis · Docker 데몬 · Django · Elasticsearch도 문서만 봤다. 브라우저에서의 HSTS 기억 · 프레임 차단 · `nosniff` 차단은 돌리지 않았다(표준의 문장이 근거다).

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/security/01-security-principles/2-summary.md` — `## 관련 주제·근거`의 후속 목록에 `[31-security-misconfiguration-and-hardening](../31-security-misconfiguration-and-hardening/2-summary.md) — fail-safe 기본값을 배포된 서버의 설정에 적용` 한 줄.
- `cs/security/02-threat-modeling/2-summary.md` — 관련 주제에 한 줄(밖에 드러난 포트 · 엔드포인트를 세는 운영 편).
- `cs/security/25-supply-chain-security/2-summary.md` — "후속·연결"에 한 줄(버전이 드러나면 알려진 취약점과 맞춰 본다 — 5절).
- `cs/security/32-container-and-sandbox-isolation/2-summary.md` — 관련 주제의 "연결"에 이 글로 오는 한 줄(32의 기록이 미리 적어 둔 자리).
- `cs/security/19-xss-and-csp/2-summary.md` — CSP 지시어를 다루는 절이나 관련 주제에 `frame-ancestors`는 31의 6절이라는 한 줄.
- `cs/network/49-what-happens-when-url/2-summary.md` — HSTS 용어 풀이 아래나 관련 주제에 한 줄(`includeSubDomains` · preload를 켤 때의 결정은 31의 6절).
- `cs/network/54-ssh-protocol-and-tunnels/2-summary.md` — "서버 설정 굳히기" 절이나 관련 주제에 한 줄(SSH 밖의 관리 포트와 베이스라인).
- `cs/engineering-practice/15-security-standards/2-summary.md` — Top 10:2025 목록의 A02 자리나 관련 주제에 한 줄.
- `cs/reliability/56-configuration-change-safety/2-summary.md` — 관련 주제에 한 줄(설정의 보안 베이스라인 점검).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "보안 헤더가 일부 경로에서만 빠짐" · "프록시 뒤에서 HSTS 없음" 두 증상을 이 글의 장애 3 · 5로 잇는 줄(역색인의 표를 고치는 일이라 링크 한 줄보다 크다 — 그 영역의 검증 작업이 정한다).

### 확인하지 못한 것

- nginx에서 앱과 프록시의 헤더가 두 벌이 되는 것과 `proxy_hide_header`는 OWASP Cheat Sheet의 문장이 근거이고 실행해 보지 않았다. 질문 8의 "nginx 1.28"은 `add_header_inherit`(1.29.3)가 없는 버전이라는 뜻으로 골랐다(내려받기 페이지에 1.28 계열이 있는 것만 확인).
- `server.forward-headers-strategy`가 4.2.1에서 옛 이름으로 남아 있는지(폐기 예정인지)는 문서에서 찾지 않았다. 글에는 문서에 있는 이름 `server.request.header.forwarded.strategy`만 적었다.
- 전달 헤더를 믿는 프록시의 기본 범위(`server.tomcat.remoteip.internal-proxies`의 기본값)는 문서의 부록을 열지 않았다. 실험에서는 루프백에서 보낸 `X-Forwarded-Proto`가 받아들여졌다는 것까지만 봤다.
- "값이 가려져도 `mappings` · `beans` · `configprops`가 읽힌다"는 로그의 `Exposing 12 endpoints`와 (3)의 링크 목록에서 읽은 것이었고, 출처 대조 때 (2)와 같은 설정에서 세 경로가 200인 것을 확인했다.
- Redis 문서의 "기본 설정(모든 인터페이스에서 듣는다)"과 `redis.conf`의 `bind 127.0.0.1 -::1`은 서로 다른 것을 가리킨다(설정 파일 없이 띄운 경우와 예시 설정 파일). 글에는 둘을 갈라 적었고 Redis를 직접 띄워 보지는 않았다.
- CIS Benchmarks의 개별 권고 항목은 열지 않았다(FAQ의 프로필 설명만). NIST SP 800-123은 2008-07 판이고 그 뒤의 개정 여부는 확인하지 않았다.
- OWASP A02의 수치(100% · 3.00% · 719,084건)는 2026-12-31에 받은 페이지의 값이다.
- "(해석)"에 해당하는 것: 네 자리로 묶은 분류, "안전한 상태를 골라서 켜야 하는 구조가 뿌리"라는 문장, 기본 자격 증명을 없애는 세 방법의 표, 적용 1의 닫는 차례는 출처의 문장이 아니라 쓴 쪽의 정리다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 95개(영문 인용 27개 · 수치 · 기본값 · 판 번호 · 실험 출력)를 출처를 새로 받아 대조했다. Spring Boot 두 앱 · Go `pprof` · 점검 스크립트의 실험은 같은 환경에서 다시 빌드해 돌려 출력이 같았고, nginx는 1.28.3 · 1.30.9를 소스에서 빌드해 상속 · `always` · `merge`를 확인했다. 고친 것 열하나: ① "환경 변수가 다른 값을 넣어도 운영 프로필이 이긴다"는 틀렸다 — 환경 변수가 프로필 파일보다 우선한다(Spring Boot 문서 · 실험). ② "세 층을 차례로 풀었다"는 실험과 달랐다 — 설정값은 노출과 값 가리기, 힙 덤프는 접근과 노출의 두 층이다(절 제목 · 장애 2 · 실무 예도 고치고 힙 덤프가 열리는 실행을 더함). ③ 이미지로 올린 파일이 스크립트로 실행되는 것을 `nosniff`가 막는다는 말 — Fetch 표준은 `image/*` 등을 이 헤더 없이도 스크립트로는 막는다. ④ Elasticsearch 8.0을 "값을 정하게 강제"의 예로 든 것 — 비밀번호를 만들어 보여 주는 쪽이다. ⑤ 전부에서 듣는 표시에 `[::]`가 빠져 있었다(정리 글 · N1의 요소). ⑥ preload의 리디렉션 조건에 "80번 포트를 열고 있다면"이 빠져 있었다. ⑦ HSTS가 없을 때의 위험을 "첫 요청"이라고만 적어 처음 한 번은 HSTS로도 보호되지 않는다는 말과 어긋났다. ⑧ 02가 정의한 "공격 표면"을 "공격 면"으로 달리 부른 것. ⑨ 열아홉 줄 스크립트를 "스무 줄 남짓"이라 한 것. ⑩ 실험 목록에서 줄바꿈이 사라져 붙은 문장 둘. ⑪ nginx를 돌리지 않았다는 말을 확인한 범위에 맞춤. 남은 약한 곳: 브라우저의 동작(HSTS 기억 · 프레임 차단 · `nosniff`)과 Redis · Docker 데몬 · Django · Elasticsearch는 문서만 봤고, 네 자리의 분류 · 세 방법의 맞바꿈 표 · 닫는 차례 · Level 2를 한꺼번에 켜지 않는 까닭의 뒷부분(무엇이 깨뜨렸는지 가르기 어렵다)은 출처가 아니라 글의 정리다.
