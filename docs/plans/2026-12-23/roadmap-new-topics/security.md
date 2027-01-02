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

## 33-file-path-and-upload-attacks — 파일 경로와 업로드 공격 (2026-12-31)

### 범위

사용자가 준 이름(파일 경로 · 압축 파일 안의 항목 이름 · 파일의 형식 · 돌아갈 주소)을 파일 시스템이나 브라우저가 위치와 동작으로 해석하는 네 자리. 자리마다 다뤘다: 경로 조작(상대 · 절대 경로, 지우는 필터가 안 되는 까닭, 합치고 정규화한 결과를 조각 단위로 검사), 심볼릭 링크와 검사 뒤의 틈(`toRealPath` · TOCTOU · `openat2`의 `RESOLVE_BENEATH` · Go `os.Root`), zip slip(라이브러리마다의 기본값 · 링크 항목 · 압축 폭탄과 푼 뒤의 크기), 업로드 검증(파일 이름 · 확장자 허용 목록 · 부분의 `Content-Type` · 시그니처와 디코드 · 다시 인코드 · 크기 · 저장 위치), 내용 추측(MIME Sniffing 표준의 차례 · `nosniff` · `Content-Disposition: attachment` · 다른 출처), 오픈 리다이렉트(브라우저의 URL 해석과 문자열 검사의 차이 · 사이트 안의 경로만 받는 검사 · 키로 바꾸기).

파일: `1-question.md`(10문 — 질문이 쓰는 코드 · 폴더 구조 · 요청은 질문마다 몸 안에 넣음) · `2-summary.md`(452줄) · `3-answer.md` · `4-study.md`(절 11 · 새 질문 1 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.4절(웹/앱 공격)의 24 아래에 한 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `22 → 33 → 23`으로 넣었다(읽는 자리: 22 뒤).

### 이미 있어 뺀 것과 가리킨 글

- multipart의 꼴 · 흘려 받기 · 프록시의 본문 한도와 413 · presigned URL — `cs/network/42-large-file-upload-patterns`에 있다. 다시 쓰지 않고 들머리 · 5절 · 관련 주제에서 가리켰다. 이 글은 받은 파일을 믿어도 되는지만 다뤘다.
- `X-Content-Type-Options: nosniff`가 스크립트 · 스타일 응답을 막는 규칙(Fetch 3.6절) — `cs/security/31-security-misconfiguration-and-hardening`의 6절에 있다. 한 줄로 쓰고 가리켰다. 이 글은 문서로 열 때의 추측(MIME Sniffing 표준의 차례)과 내려줄 때 서버가 할 일을 썼다.
- `redirect_uri`의 정확 일치와 열린 리다이렉터를 거친 코드 탈취 — `cs/security/14-oauth2-and-oidc`(장애 1). 서버가 따라가는 리다이렉트 — `cs/security/22-ssrf`(4절). 둘 다 7절에서 가리키기만 했다.
- 압축 폭탄 — `cs/security/28-dos-and-abuse`가 "작은 zip이 풀면 수 GB" 한 줄로 든다. 겹치는 설명이 없어 4절에서 상한을 세는 법까지 쓰고 그 글을 가리켰다.
- 심볼릭 링크 · 하드 링크의 정의 — `cs/os/21-files-and-descriptors`. 검사와 사용 사이의 경쟁 일반 — `cs/os/15-race-conditions`. 다시 정의하지 않고 가리켰다.
- 경로 정규화의 구현(조각을 쌓고 `..`에서 꺼낸다) — `cs/data-structure/33-filesystem`. 그 글이 "업로드 경로 검사의 첫 방어선"이라고 한 줄 적어 둔 것을 이 글이 이어받았다.
- 브라우저 쪽의 `accept` 속성과 부분의 `Content-Type`을 믿지 말라는 것 — `languages/html/syntax/31-file-upload`("어디서 틀리나" 1 · 2). 5절에서 가리켰다.
- XXE · 이미지 처리기에 넣는 입력 — `cs/security/23-deserialization-and-parser-attacks`. 위협 목록에서 가리키기만 했다.
- `cs/security/13-jwks-and-key-rotation`은 `kid`를 파일 경로로 쓰면 경로 조작의 통로가 된다고 낱말로만 적는다. 겹침이 아니다.
- 경로 조작의 Rust 예제 — `playground/rust/rust-testing-security/14-input-sanitization`의 (4)절. 금지 패턴(`..` · 절대 경로 · 널 바이트)을 거절하고 문자열 접두로 견주며 정규화하지 않는다. 이 글은 합치고 정규화한 결과를 조각 단위로 견주는 까닭을 다루므로 겹침은 정의 한 줄뿐이다. 관련 주제에서 가리켰다. 그 밖에 `playground/` · `history/`에 zip slip · 오픈 리다이렉트 · 내용 추측의 설명은 찾지 못했다.

### 연 출처(2026-12-31에 받음)

- CWE — CWE-22 · CWE-59 · CWE-434 · CWE-601 · CWE-409(Description · Extended Description · Potential Mitigations의 해당 문장)
- OWASP — Top 10:2025 A01 · A06 페이지의 CWE 목록 · Cheat Sheet Series 저장소의 Path Traversal Prevention · File Upload · Unvalidated Redirects and Forwards 원문 · 커뮤니티 글 Path Traversal · Unrestricted File Upload(받기만 함)
- Snyk `zip-slip-vulnerability` 저장소의 README(공개일 · 형식 목록 · 취약한 코드의 꼴)
- RFC 3986(4.2 · 5.2.4 · 6.2.2.3절) · RFC 9110(8.3 · 10.2.2절) · RFC 7578(4.2절) · RFC 6266(4.2 · 4.3절)
- WHATWG MIME Sniffing(Last Updated 2026-12-21 — 1 · 5 · 7 · 7.1절) · Fetch(3.6절) · URL(Last Updated 2026-12-08 — 4.4절의 relative state · relative slash state · special authority ignore slashes state, 탭과 줄바꿈 제거)
- man7.org openat2(2) — `RESOLVE_BENEATH` · `RESOLVE_IN_ROOT` · `EXDEV` · `EAGAIN` · HISTORY
- Go — pkg.go.dev의 `os`(`Root`) · `path/filepath`(`IsLocal`) · `archive/zip`(`ErrInsecurePath`) · 블로그 "Traversal-resistant file APIs"
- Python 문서 3.12의 `zipfile`(`extract`의 주의 · Decompression pitfalls) · `tarfile`(추출 필터 · `data` 필터) · 3.14의 `tarfile`(기본값이 `data`)
- JDK 21 API 문서 `java.nio.file.Path`(`resolve` · `normalize` · `startsWith` · `toRealPath`) · `java.util.zip.ZipEntry`
- Spring Framework javadoc `MultipartFile` · spring-projects/spring-boot `v4.2.1`의 `MultipartProperties.java`
- Apache HTTP Server 2.4 취약점 목록(CVE-2021-41773 · CVE-2021-42013)
- dotnet/AspNetCore.Docs의 `preventing-open-redirects.md`

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · Go 1.27.1 · Python 3.12.3 · Node.js 18.19.1 · Google Chrome 159.0.8154.58(headless) · UnZip 6.00, 권한 없는 사용자, 2026-12-31.

- 돌림(경로): 검사 없는 `base.resolve(name)` 읽기(`../`와 링크로 밖의 파일이 읽힘), 문자열 · `Path.startsWith` · `toRealPath` 세 검사에 입력 여섯, Go `os.OpenRoot`와 `filepath.IsLocal`에 입력 다섯, 적용 2의 `resolveInside`.
- 돌림(압축): `readme.txt` · `../../evil.txt`를 담은 zip · tar를 Java(검사 없음 · 있음) · Python `zipfile.extractall` · `tarfile.extractall`(필터 없음 · `filter='data'`) · `unzip` · Go `zip.OpenReader`(기본값 · `GODEBUG=zipinsecurepath=0`)로 처리. 0으로 채운 1GiB 항목의 zip 크기와 10MiB 상한에서 멈추는 읽기. 적용 3의 `unzip`(정상 · 벗어나는 항목 · 64MiB 항목 · 항목 150개).
- 돌림(업로드): `.gif` 파일 넷에 `Files.probeContentType` · `URLConnection.guessContentTypeFromStream` · `ImageIO.read` · PNG로 다시 쓰기. 적용 4의 `store`에 같은 파일과 `../../` 이름 · `.gif.html` · 3MiB 입력 · 30000×30000 PNG(874,852바이트, 힙 512MB).
- 돌림(내용 추측): Python `http.server`로 같은 바이트를 헤더 일곱 가지로 내려주고 headless Chrome의 `--dump-dom`으로 스크립트가 제목을 바꿨는지 확인.
- 돌림(리다이렉트): Node의 WHATWG `URL`과 `java.net.URI`로 입력을 풀어 봄. `next`가 `/`로 시작하면 그대로 `Location`에 싣는 로컬 서버와 엄격한 검사를 넣은 서버를 Chrome으로 열어 도착한 서버를 확인. 적용 5의 `safeNext`.
- 정리 글의 출력 블록 가운데 압축 · 내용 추측 · 리다이렉트는 실행 결과를 줄이거나 표로 옮긴 것이고 글에 그렇게 적었다. 작업 폴더의 경로는 `<W>`로 바꿨다.
- 돌리지 못함: `openat2`를 직접 부르는 코드, Apache httpd의 CVE 재현, PHP 같은 웹 서버의 스크립트 실행과 `.htaccess`, Windows의 경로(`\` 구분자 · 드라이브 · 예약 이름), Spring의 multipart 한도, ASP.NET의 `LocalRedirect`, Python 3.14의 `tarfile` 기본값(문서만 봤다).

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/security/18-injection/2-summary.md` — `## 관련 주제·근거`의 후속에 `[33-file-path-and-upload-attacks](../33-file-path-and-upload-attacks/2-summary.md) — 입력이 파일 경로 · 주소로 해석되는 자리` 한 줄.
- `cs/security/22-ssrf/2-summary.md` — "4. 리다이렉트" 절이나 관련 주제에 한 줄(브라우저를 다른 호스트로 보내는 오픈 리다이렉트는 33의 7절).
- `cs/security/14-oauth2-and-oidc/2-summary.md` — 장애 1("등록 경로 아래의 열린 리다이렉터")이나 관련 주제에 한 줄.
- `cs/security/23-deserialization-and-parser-attacks/2-summary.md` — 장애 3(XML 업로드)이나 관련 주제에 한 줄(올라온 파일의 검증 · 저장 위치는 33의 5절).
- `cs/security/28-dos-and-abuse/2-summary.md` — "압축 폭탄" 줄 옆이나 관련 주제에 한 줄(푼 뒤의 크기를 세는 법은 33의 4절).
- `cs/security/31-security-misconfiguration-and-hardening/2-summary.md` — `nosniff` 문단이나 관련 주제에 한 줄(문서로 열 때의 추측과 사용자 파일을 내려줄 때의 헤더는 33의 6절).
- `cs/security/19-xss-and-csp/2-summary.md` — 저장형 XSS를 다루는 자리나 관련 주제에 한 줄(올린 파일이 HTML로 내려가는 길).
- `cs/network/42-large-file-upload-patterns/2-summary.md` — 관련 주제에 한 줄(받은 파일의 검증 · 저장 위치 · 내려줄 때의 헤더).
- `cs/data-structure/33-filesystem/2-summary.md` — "웹 서버의 정적 파일 서빙·업로드 경로 검사" 줄에 이 글로 가는 링크.
- `cs/os/21-files-and-descriptors/2-summary.md` — 심볼릭 링크 절이나 관련 주제에 한 줄(링크를 따라가 기준 폴더를 벗어나는 공격과 `openat2` · `os.Root`).
- `languages/html/syntax/31-file-upload/2-summary.md` — "어디서 틀리나" 2번이나 관련 자료에 한 줄(서버 쪽 검증).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "`?name=..%2f`의 200 응답" · "`next=//…`의 302" 같은 증상을 이 글의 장애 1 · 5로 잇는 줄(표를 고치는 일이라 링크 한 줄보다 크다 — 그 영역의 검증 작업이 정한다).

### 확인하지 못한 것

- `X-Content-Type-Options: nosniff`가 문서로 여는 응답의 추측을 끄는 것은 Chrome 159의 실행으로만 봤다. MIME Sniffing 표준은 no-sniff 플래그를 언제 세울지를 브라우저에 맡기고, 이 헤더와 그 플래그를 잇는 HTML 표준의 문장은 열지 않았다. 다른 브라우저는 돌리지 않았다.
- `os.path.join` · `Path.Combine` · `path.resolve`가 절대 경로에서 기준 폴더를 버린다는 것은 OWASP Cheat Sheet의 문장이 근거이고 각 문서를 따로 열지 않았다(Java의 `Path.resolve`만 JDK 문서와 실험으로 확인).
- 웹 서버가 올라온 파일을 스크립트로 실행하는 것(`.php` · 이중 확장자 · `.htaccess`)은 CWE-434와 OWASP Cheat Sheet의 문장이 근거이고 실행해 보지 않았다. 질문 7의 `shell.pHp`가 실제로 실행되는지는 웹 서버의 설정에 달려 있다 — 정답은 "금지 목록을 통과한다"까지만 단정한다.
- Windows의 경로 규칙(`\` 구분자 · 드라이브 문자 · 예약 이름 · NTFS 스트림)은 Cheat Sheet에 있지만 글에는 `\` 구분자만 한 줄로 썼다.
- Spring Boot의 multipart 기본값(1MB · 10MB)은 `v4.2.1` 태그의 소스에서 읽은 값이고 앱을 띄워 413을 보지는 않았다.
- pkg.go.dev의 `archive/zip` 문서가 어느 판의 것인지는 따로 확인하지 않았다. 기본값에서 오류가 없다는 것은 go1.27.1의 실행으로 봤다.
- Python 3.12 문서는 `data` 필터의 동작이 3.12.11 · 3.12.15 등에서 바뀌었다고 적는다. 실험의 3.12.3은 그 앞의 판이다. 글의 실험은 `../../` 이름의 거절만 쓰고 그 뒤의 변경에 기대지 않는다.
- Apache의 두 CVE는 공지의 문장만 옮겼다(정규화 변경의 결함 · 불완전한 수정 · 판 번호와 날짜).
- 적용 5의 `safeNext` 규칙(`/`로 시작 · `//`로 시작하지 않음 · `\`와 제어 문자 없음)은 URL 표준의 문장과 실험의 입력 여섯에서 세운 것이다. 브라우저가 다른 호스트로 읽는 꼴을 전부 막는다는 증명은 아니다 — 글은 프레임워크의 도우미가 있으면 그것을 쓰라고 함께 적었다.
- "(해석)"에 해당하는 것: 네 자리로 묶은 분류와 "검사는 글자를 보고 해석하는 쪽은 결과로 움직인다"는 뿌리, 방어의 네 차례, 업로드 위협을 처리하는 쪽으로 나눈 셋, "위험한 응답 둘"이라는 정리는 출처의 문장이 아니라 쓴 쪽의 정리다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 100개(영문 인용 · 판 번호와 날짜 · 수치 · 기본값 · 실험 출력)를 CWE · OWASP · RFC · WHATWG · JDK · Go · Python · Spring · Apache · man7 · Snyk · ASP.NET의 원문을 새로 받아 대조했다. 인용은 원문과 글자가 같았다. 경로 · 압축 · 업로드 · 내용 추측 · 리다이렉트의 실험과 적용 2 ~ 5의 코드를 같은 환경에서 다시 만들어 돌렸고 판정이 모두 같았다(1GiB zip은 항목 이름의 길이가 달라 1,043,754바이트로 20바이트 작았고, 예제 GIF는 2바이트 작은 것을 썼다). 고친 것 일곱: ① 적용 4의 `store`는 바이트만 세어, 상한보다 작은 874,852바이트의 30000×30000 PNG가 디코드에서 힙 512MB를 넘겼다 — 픽셀 수의 상한이 빠졌다는 것과 넣는 법을 더함. ② `filter='data'`만 명시하면 된다고 읽히던 문장 — Cheat Sheet는 2025년 6월의 `tarfile` 수정 전 판에서 필터를 지나칠 수 있다고 적으므로 판의 조건을 더함. ③ 적용 5의 주석 "나머지 다섯 입력" — 표의 입력은 일곱이고 `/%2f%2f…`도 그대로 나오므로 바로잡음. ④ Cheat Sheet의 위협을 셋이라 한 문장 — 문서는 피싱 · 불법 콘텐츠도 들므로 다루는 범위의 것이라고 좁힘. ⑤ 기존 파일 덮어쓰기를 "자원을 채운다"에 넣은 것. ⑥ 질문 6의 `Content-Length: 412`가 보인 본문(183바이트)과 달랐던 것. ⑦ `playground/`에 설명이 없다는 기록 — Rust 14에 경로 조작 절이 있어 기록을 고치고 가리킴. 남은 약한 곳: 픽셀 수를 미리 읽는 코드는 싣지 않고 방법만 적었다. 브라우저의 동작은 Chrome 159로만 봤고, 웹 서버의 스크립트 실행 · `openat2`의 직접 호출 · Windows의 경로는 문서만 근거다. 네 자리의 분류와 방어의 네 차례는 출처가 아니라 글의 정리다.

## 34-property-level-authorization-and-mass-assignment — 필드 수준 인가와 대량 할당 (2026-12-31)

### 범위

객체 수준 인가를 통과한 요청의 안쪽. 판정의 세 층(기능 · 객체 · 필드)을 세우고 필드 층의 두 실패를 다뤘다: 과다 노출(직렬화기가 객체가 가진 것을 전부 내보낸다 · 민감함은 보는 사람에 따라 달라진다), 대량 할당(바인더가 이름이 맞는 것을 전부 채운다 · 고쳐지면 안 되는 속성의 세 갈래 · GitHub 2012 · Rails strong parameters), 공통된 뿌리(경계를 넘는 필드를 객체의 모양이 정한다 · 차단 목록과 허용 목록), 요청 모델 · 응답 모델 나누기(Spring의 Model Design · 모델이 대신하지 못하는 객체 수준 인가와 값의 검증), 필드마다의 읽기 · 쓰기 규칙(모델을 따로 두기와 규칙표의 맞바꿈 · 무시와 거절 · JSON Schema `readOnly` · GraphQL · CVE-2022-22965와 22968).

파일: `1-question.md`(10문 — 질문이 쓰는 코드 · 본문 · 로그는 질문마다 몸 안에 넣음) · `2-summary.md`(408줄) · `3-answer.md` · `4-study.md`(절 11 · 새 질문 1 · 통합 2) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.3절(인증·인가)의 17 아래에 한 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `15 → 34 → 16`으로 넣었다.

metadata의 초안 날짜는 맡은 대로 2026-12-31로 적었다. 출처를 받고 실험을 돌린 때는 한국 시각으로 자정을 넘긴 2027-01-01 00시대라, 글의 실험 표시와 "받음" 날짜는 2027-01-01로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 요청 · 도메인 · 영속 · 응답 모델의 정의, 엔티티를 그대로 직렬화했을 때의 지연 로딩 예외 · 무한 재귀 · 비밀번호 해시 노출 실험, 매핑 코드가 필드 추가 때 깨지는 문제 — `cs/software-design/43-data-across-boundaries`에 있다. 다시 정의하지 않고 2절 끝 · 5절 · 관련 주제에서 가리켰다. 이 글은 "보는 사람에 따라 달라지는 필드"와 쓰기 쪽(43에는 없다)을 썼다.
- 기능 수준 · 객체 수준 인가, 권한 행렬, PEP · PDP, IDOR, 소유 조건을 조회에 넣기, 음성 테스트 — `cs/security/15-access-control-models`. BOLA · BFLA는 다시 정의하지 않았고 그림에서 15번으로 가리켰다.
- 관대한 읽기(Tolerant Reader)와 Jackson의 모르는 필드 실험(클라이언트 쪽) — `cs/api-design/07-versioning-and-compatibility`. 6절에서 방향의 차이만 적고 가리켰다.
- 민감한 정보의 분류 — `cs/security/27-pii-classification-masking-retention`. 적용 1에서 가리켰다.
- GraphQL의 실행 모델 — `cs/api-design/17-graphql`(필드 수준 인가는 다루지 않는다). 6절에서 한 문단만 쓰고 가리켰다.
- 허용 목록으로 정렬 · 필터 필드를 좁히기 — `cs/api-design/12-filtering-sorting-search`에 있다(SQL 식별자의 허용 목록). 같은 원칙이지만 대상이 달라 가리키지 않았다.
- `cs/` · `languages/` · `playground/` · `history/`에서 mass assignment · 대량 할당 · 과다 노출 · BOPLA · over-posting · strong parameters · `setAllowedFields`로 찾은 결과: 정리 글 수준의 설명은 없었다.

### 연 출처(2027-01-01에 받음)

- OWASP API Security 저장소 원문 — 2023 API3(정의 · 평가 표 · 시나리오 셋 · 예방 · 참조 CWE) · 2023 릴리스 노트 · 2019 API3 · 2019 API6
- OWASP Cheat Sheet Series 저장소 원문 — Mass Assignment(정의 · 다른 이름 · GitHub 사례 · 해법) · Authorization("Deny by Default")
- CWE-915(Description · Alternate Terms · Potential Mitigations) · CWE-213(Description) · OWASP Top 10:2025 A01 · A08의 CWE 목록(A06은 받기만 함)
- GitHub 블로그 "Public Key Security Vulnerability and Mitigation"(본문과 `datePublished`)
- rails/rails `main` — `guides/source/action_controller_overview.md`("Securing Submitted Parameters") · `4_0_release_notes.md`
- spring-projects/spring-framework `v7.1.1` — `web-data-binding-model-design.adoc` · `mvc-data-binding.adoc` · `DataBinder.java`(주석과 `isAllowed`) · `modelattrib-method-args.adoc` · `ann-methods/jackson.adoc`, `main`의 `core/validation/data-binding.adoc`
- Spring 블로그 "Spring Framework RCE, Early Announcement"(2022-03-31) · NVD API — CVE-2022-22965(설명 · CVSS · CISA 등재일) · CVE-2022-22968(설명). spring.io의 두 CVE 페이지는 받았으나 본문이 스크립트로 그려져 읽지 못했다
- FasterXML/jackson-databind `3.1` 가지의 `DeserializationFeature.java` · `MapperFeature.java`, `2.21` 가지의 `DeserializationFeature.java` · jackson-annotations `2.x`의 `JsonProperty.java` · `JsonView.java` · FasterXML/jackson의 `MIGRATING_TO_JACKSON_3.md`
- spring-projects/spring-boot `v4.2.1` — `features/json.adoc`(Jackson 3이 기본) · how-to `spring-mvc.adoc`(받기만 함)
- JSON Schema Validation 2020-12 9.4절 · OpenAPI Specification 3.1.1 원문 · RFC 7396 1절
- graphql/graphql.github.io `source` 가지의 `src/content/learn/authorization.mdx` · dotnet/AspNetCore.Docs `first-web-api.md`("Prevent over-posting")

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · jackson-databind 3.1.9와 2.21.9 · jackson-annotations 2.21 · spring-context 7.1.1(로컬 Gradle 캐시의 jar), 2027-01-01.

- 돌림: 계정 객체를 엔티티 그대로 · `@JsonView` 세 단계 · 보는 사람마다의 응답 모델로 내보냄. 표시 없는 필드가 Jackson 3.1.9에서는 빠지고 2.21.9에서는 `Public` 뷰에 실림.
- 돌림: 같은 본문을 `readerForUpdating`으로 엔티티에 덮어씀 · 요청 모델(레코드)로 읽음 · `FAIL_ON_UNKNOWN_PROPERTIES`를 켬 · Jackson 2.21.9의 기본값. `@JsonProperty(access = READ_ONLY)`를 붙인 필드와 잊은 필드.
- 돌림: Spring `DataBinder`를 직접 불러 기본 · `setDisallowedFields` · `setAllowedFields` · `setDeclarativeBinding` · 생성자 바인딩(`construct`).
- 돌림: 적용 2의 필드 규칙표(읽기 셋 · 쓰기 다섯) · 적용 4의 응답 키 비교.
- 돌림: 단계 학습의 바꾼 질문 Q2 · Q3 · Q4의 답(같은 환경에서 조건을 바꿔).
- 돌리지 못함: Spring MVC 컨트롤러를 거친 바인딩(`@ModelAttribute` · `@RequestBody` · `@InitBinder`) — 웹 서버를 띄우지 않고 `DataBinder`와 매퍼만 직접 불렀다. 적용 3의 컨트롤러 코드와 적용 5의 `grep`은 "돌리지 않았다"고 글에 밝혔다. Rails · ASP.NET Core · GraphQL 서버 · CVE-2022-22965의 재현도 돌리지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/security/15-access-control-models/2-summary.md` — `### 6. 객체 수준 vs 기능 수준, 수평 vs 수직`의 끝이나 `## 관련 주제·근거`의 "선행·후속"에 `[34-property-level-authorization-and-mass-assignment](../34-property-level-authorization-and-mass-assignment/2-summary.md) — 객체를 통과한 뒤의 필드 수준 인가(API3)` 한 줄. 이 글이 이어받는 자리다.
- `cs/software-design/43-data-across-boundaries/2-summary.md` — 장애 2 "민감 필드 노출"의 대처 끝이나 `## 관련 주제·근거`에 이 글로 가는 한 줄(응답 모델이 허용 목록이 되는 까닭 · 쓰기 쪽의 대량 할당).
- `cs/api-design/07-versioning-and-compatibility/2-summary.md` — `### 3. 관대한 읽기`의 끝이나 관련 주제에 한 줄(서버가 받는 입력에서는 모르는 필드를 거절하는 선택 — 방향이 다르다).
- `cs/security/27-pii-classification-masking-retention/2-summary.md` — 관련 주제에 한 줄(분류한 필드를 API 응답에서 보는 사람마다 거르기).
- `cs/api-design/17-graphql/2-summary.md` — 보안 · 방어를 다루는 절이나 관련 주제에 한 줄(필드마다의 인가).
- `cs/api-design/21-api-documentation-openapi/2-summary.md` — 관련 주제에 한 줄(`readOnly` · `writeOnly`는 주석이고 서버가 따로 집행한다).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "관리자 작업 기록 없이 역할이 바뀜" · "화면에 없는 필드가 응답에 있음" 두 증상을 이 글의 장애 1 · 2로 잇는 줄(표를 고치는 일이라 링크 한 줄보다 크다 — 그 영역의 검증 작업이 정한다).
- `cs/security/16-identifiers-and-enumeration/2-summary.md` — 관련 주제에 한 줄(읽는 차례로 이 글이 바로 앞이다).

### 확인하지 못한 것

- Spring MVC가 웹 요청에서 실제로 내는 동작(깊이 5를 넘는 경로의 400 · `@InitBinder`의 적용 범위)은 문서 근거이고 돌리지 않았다. 실험은 `DataBinder`를 직접 부른 것이라, 웹 바인딩 전용 기본값(깊이 5)은 실험에 반영되지 않는다.
- CVE-2022-22965에서 바인딩이 닿은 경로(`class.module.classLoader…`)는 공지에 적혀 있지 않아 글에 쓰지 않았다. 글은 공지가 임시 조치로 준 차단 패턴(`class.*` 등)까지만 적었다. spring.io의 CVE 페이지 본문은 읽지 못해 NVD의 설명을 썼다.
- CWE-915의 사례 목록에 있는 CVE-2012-2055("Source version control product allows modification of trusted key using mass assignment")가 GitHub의 2012년 사건인지는 확인하지 않아 글에 쓰지 않았다.
- GitHub 공지의 날짜는 페이지의 `datePublished`(2012-03-05T04:31Z)를 태평양 시각으로 읽어 2012-03-04로 적었다.
- Rails의 지금 동작(`ForbiddenAttributesError`)은 `main` 가지의 가이드가 근거이고 실행해 보지 않았다. "Rails 4.0에서 기본을 뒤집었다"는 4.0 릴리스 노트의 두 줄(Rails 3의 보호는 폐기 · strong parameters)에서 읽은 것이다.
- OpenAPI 3.0의 `readOnly` 동작은 3.1.1이 "다르다"고만 적어 글에 쓰지 않았다.
- Spring Boot 4.2.1이 자동 구성한 `JsonMapper`에서 `FAIL_ON_UNKNOWN_PROPERTIES`가 꺼져 있는지는 직접 띄워 확인하지 않았다. "Jackson 3이 기본"(문서)과 "Jackson 3.0의 기본값은 꺼짐"(소스 주석 · 실험)을 이은 것이다.
- "(해석)"에 해당하는 것: 판정의 세 층 그림, "주고받는 모양을 객체가 정한다"는 뿌리의 정리, 차단 목록 · 허용 목록이 틀리는 방향, 6절의 두 방법의 맞바꿈 표, 무시와 거절의 득실, "값이 같으면 받아 준다"는 절충, 적용의 순서와 규칙표 코드는 출처의 문장이 아니라 쓴 쪽의 정리다. API3:2023의 탐지 난이도 Easy를 "공격자 쪽 이야기"로 읽은 것도 2019 · 2023 두 문서를 견준 풀이다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 90개(영문 인용 · 판 번호와 날짜 · 기본값 · CVE 설명과 점수 · 실험 출력)를 OWASP · CWE · GitHub 블로그 · Rails · Spring Framework · Spring Boot · Jackson · ASP.NET Core · graphql.org · JSON Schema · OpenAPI · RFC 7396 · NVD의 원문을 새로 받아 대조했다. 인용은 원문과 글자가 같았고, 실험 전부를 같은 환경에서 다시 빌드해 돌린 출력도 같았다. 고친 것 열셋: ① 등급을 요청 헤더에서 읽는 것을 "그 자체가 대량 할당"이라 한 것 — 글이 든 CWE-915의 정의와 다르다. 요청자가 등급을 스스로 정하게 되는 것으로 바로잡음(정리 글 · 정답 8 · Q8의 요소). ② 질문 3이 "㉡과 ㉢은 남는 결과가 같다"고 했으나 정답과 실험에서는 `displayName`이 다르다. ③ 질문 6이 주문의 요청 모델을 회원 수정에 함께 쓰자고 해 앞뒤가 맞지 않던 것 — 주문의 할인율로 바꾸고 정답 · 요소 · 힌트를 맞춤. ④ "필드마다 붙이는 표시는 차단 목록이다" — Jackson 3의 `@JsonView`는 표시가 허용 목록이 되므로(같은 글의 관찰 3) "막을 필드에만 붙이는 표시"로 좁힘. ⑤ "잊어도 테스트는 통과한다" — 적용 4의 테스트는 실패하므로 조건을 더함. ⑥ 응답의 키를 되돌려 보내 본 결과를 고칠 수 있는 필드의 "실제 목록"이라 한 것 — 응답에 나오지 않는 속성은 빠진다. ⑦ 본문이 없는 접근 로그에서 필드를 실어 보낸 요청을 찾으라 한 것 — 감사 로그와 시각을 맞춰 보는 것으로 바꿈(장애 1 · 정답 9 · Q9의 요소). ⑧ CVE-2022-22968로 "한 번 더 뚫렸다"고 한 것을 NVD의 설명(첫 글자의 대소문자를 둘 다 적어야 막힌다)에 맞춤. ⑨ `disallowedFields`를 공지의 유일한 임시 조치처럼 적은 것 — Tomcat 올리기 · Java 8로 내리기도 있다. ⑩ API3:2023의 탐지 난이도를 "공격자 쪽 이야기"라고 단정한 것을 문서가 적은 말과 풀이로 가름. ⑪ 장애 3의 Jackson 2 기본값을 `ObjectMapper`를 직접 만든 경우로 좁힘 — Spring Boot는 `DEFAULT_VIEW_INCLUSION`을 끈다(4.2.1의 Jackson 2 호환 설정). ⑫ 진단의 `grep`은 받는 자리만 찾는데 주석이 "돌려주는 자리"까지 적은 것. ⑬ 질문 글에 "복습 기록" 절이 빠져 있던 것. 더 확인한 것: Spring Boot 4.2.1의 `JacksonAutoConfiguration` 소스에는 `FAIL_ON_UNKNOWN_PROPERTIES`를 켜는 자리가 없다(띄워 보지는 않음). GitHub 공지의 날짜는 페이지에도 2012년 3월 4일로 적혀 있다. OpenAPI 3.1.1은 값이 바뀌지 않은 `readOnly` 필드를 PUT에서 무시하는 것이 이로운 예를 들어, 6절과 장애 5의 절충을 일부 뒷받침한다. 남은 약한 곳: Spring MVC를 거친 바인딩 · Rails · ASP.NET Core · GraphQL은 문서만 근거이고, 세 층의 그림 · 두 방법의 맞바꿈 표 · 무시와 거절의 득실은 출처가 아니라 글의 정리다.

## 35-post-quantum-and-crypto-agility — 양자 내성 암호와 암호 민첩성 (2026-12-31)

### 범위

07번(전방 비밀성) 다음 물음 — 키가 새는 것이 아니라 공개키 암호가 기대는 문제가 풀리는 경우. 무엇이 깨지고(공개키 키 합의 · 서명) 무엇이 남는지(대칭 암호 · 해시), "지금 모으고 나중에 푼다"와 X + Y > Z, 키 합의가 서명보다 급한 까닭, 표준이 된 알고리즘(ML-KEM · ML-DSA · SLH-DSA, 예비로 고른 HQC), KEM의 세 동작과 DH와의 차이, 혼합 키 교환(`X25519MLKEM768` — 이어 붙이기 · 크기 · 왜 둘을 함께 쓰나 · 값), 암호 민첩성의 부품 넷(식별자 · 무결성 있는 협상 · 구현의 분리 · 측정과 정책)과 그 값, 전환의 차례(넓히기 → 바꾸기 → 세기 → 끊기).

작업 목록의 비고대로 `network/58-tls-post-quantum-and-ech` 제안을 이 한 편에 합쳤다. TLS에서 혼합 그룹이 협상되는 모습과 ClientHello가 커져 생기는 일은 이 글의 5절 · 핸드셰이크 실험 · 장애 1에 썼다. ECH는 쓰지 않았다(이 글의 범위 밖 — `network/29`에 절로 더하는 안은 기존 글의 수정이라 이 작업이 아니다).

파일: `1-question.md`(10문 — 질문이 쓰는 표 · 설정 · 관찰은 질문마다 몸 안에 넣음) · `2-summary.md`(441줄) · `3-answer.md` · `4-study.md`(절 9 · 새 질문 1 · 통합 2) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.2절(암호 기초)의 09 아래에 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 권장 학습 순서의 줄에는 07 뒤에 35를 넣었다.

metadata의 초안 날짜는 맡은 대로 2026-12-31로 적었다. 출처를 받고 실험을 돌린 때는 한국 시각 2027-01-01 새벽이라, 글의 실험 표시와 "받음" 날짜는 2027-01-01로 적었다.

### 이미 있어 뺀 것과 가리킨 글

- 공개키 암호가 기대는 세 문제(소인수분해 · 이산 로그 · 타원곡선 이산 로그)와 보안 강도 표 — `cs/security/06-public-key-and-signatures`의 2절. 다시 정의하지 않고 가리켰다.
- DH · ECDHE · 전방 비밀성 · 정적 RSA 키 전송 · "record now, decrypt later" — `cs/security/07-key-exchange-forward-secrecy`. 이 글은 "전방 비밀성이 막지 못하는 것"에서 시작한다.
- TLS 1.3의 `key_share` · `HelloRetryRequest` · 키 스케줄 — `cs/network/29-tls-handshake`. 그림을 다시 그리지 않고 실험의 관찰에서 가리켰다.
- OpenSSH의 `mlkem768x25519-sha256` 기본값 — `cs/network/54-ssh-protocol-and-tunnels`에 이미 있다(판 번호와 근거 포함). 표의 한 줄에서 가리키기만 했다.
- 메시지가 알고리즘을 고르게 둔 사고(`alg: none` · HS256/RS256 혼동) — `cs/security/12-tokens-and-jwt`의 4절 · `06`의 적용 2. 6절에서 한 문단으로 가리켰다.
- 받는 쪽 먼저 넓히는 회전의 차례 — `cs/security/13-jwks-and-key-rotation`. 키 수명과 봉투 암호화 — `cs/security/09-randomness-and-key-management`. 읽기 한 번은 메시지 하나가 아니다 — `cs/network/24-application-protocol-framing`.
- RFC 10024 · RFC 10073이 나왔다는 사실의 기록 — `history/network/99-그-뒤`의 4절 · 10절(변천사 글). 그쪽은 "무엇이 언제 나왔나"이고 이 글은 원리와 운영이라 겹치는 것은 RFC 10024의 이름과 "혼합"의 뜻 한 줄이다. 변천사 글은 가리키지 않았다(cs 글에서 history로 가는 링크의 관례가 없다).
- `cs/` · `languages/` · `playground/` · `history/`에서 양자 · post-quantum · ML-KEM · Kyber · mlkem · FIPS 203 · 민첩 · agility로 찾은 결과: 위의 둘(`network/54` · `history/network/99`) 말고는 정리 글 수준의 설명이 없었다.

### 연 출처(2027-01-01에 받음)

- NIST FIPS 203 · 204 · 205 PDF(표지의 날짜 · 초록 · 매개변수와 크기의 표 · FIPS 203 §3의 KEM 설명 · FIPS 204의 보안 범주)
- NIST 보도 자료 둘(2024-08-13 세 표준 · 2025-03-11 HQC) · 사업 페이지 "Post-Quantum Cryptography"
- NIST IR 8547 확정판(2026-10-27 — PDF 전문에서 §1 · §2.1 · §3 · §3.2 · §4 · 표 1 · 표 5 · §4.1.3)과 2024년 초안(받기만 함) · 발행 페이지 둘
- NIST CSWP 39(2025-12-19판은 철회 표지가 붙어 있어 2026-06-29에 고친 `upd1`을 받아 정의 · §2.1 · §4 · §5 · 부록 C를 읽음)
- RFC 7696 · RFC 9794 · RFC 9954 · RFC 10024 · RFC 9846(§2 · §4.1.1의 `HelloRetryRequest` 문장) 원문. RFC 10073 · RFC 9881 · RFC 8446은 받았으나 글에 쓰지 않았다
- IANA "TLS Supported Groups" CSV(4588 `X25519MLKEM768`의 Recommended 칸 · 513 `MLKEM768`의 근거 문서)
- Go 1.24 · 1.27 릴리스 노트 · 이 PC의 Go 1.27.1 소스(`crypto/tls`의 `defaults.go` · `handshake_client.go` · `common.go`의 문서 주석 · `api/go1.24.txt` · `go1.25.txt` · `go1.26.txt`)
- openssl/openssl `openssl-3.5` 가지의 `NEWS.md` · `CHANGES.md`
- JEP 496 · 497 · 510 · 527
- tldr.fail · ePrint 2022/975(초록) · ePrint 2015/1075(초록) · OpenSSH 릴리스 노트(받기만 함 — 글은 `network/54`를 가리킨다)
- 받지 못한 것: NSA CNSA 2.0 문서(403) · FIPS 206 초안 페이지(404). 둘 다 글에 쓰지 않았다

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 25.0.1 temurin · Go 1.27.1 · OpenSSL 3.0.13, 2027-01-01.

- 돌림(JDK 25.0.1): X25519 · ML-KEM-512/768/1024의 공개값 · 암호문 · 공유 비밀의 크기와 캡슐화 · 역캡슐화의 일치, Ed25519 · ML-DSA-44/65/87 · RSA-2048의 공개키와 서명의 크기. 표준의 표와 같았다. ML-KEM-768과 X25519의 공유 비밀을 이어 붙여 HKDF-SHA256에 넣기(16진수는 돌릴 때마다 다르다).
- 돌림(Go 1.27.1 `crypto/tls`, 루프백 · 자체 서명): 그룹 설정 여섯 조합의 ClientHello 크기 · 협상된 그룹 · `HelloRetryRequest`. 세 번 돌려 ClientHello 크기와 그룹은 같았고 "받은 것"만 1 ~ 3바이트 달랐다(ECDSA 서명의 길이).
- 돌림(같은 프로그램): ClientHello를 1460바이트씩 나눠 쓰게 하고 `read()`를 한 번만 부르는 서버를 직접 짜서 붙인 흉내. 실제 네트워크에서 세그먼트가 나뉘는 것을 본 것이 아니다 — 글에 "흉내"라고 밝혔다.
- 돌림(JDK 25.0.1): 식별자와 정책으로 Ed25519에서 ML-DSA-65로 옮기는 네 단계, 옛 식별자의 개인키를 가진 쪽의 위조(그 키로 직접 서명해 흉내), 모르는 식별자.
- 돌림: Go 1.27.1 기본 서버에 OpenSSL 3.0.13 `s_client`와 Go 기본 클라이언트를 붙여 그룹 견주기. OpenSSL 3.0.13의 `list -kem-algorithms`와 `-groups X25519MLKEM768`의 거절.
- 돌림: 단계 학습의 바꾼 질문 Q5의 답(서버가 `X25519MLKEM768` 만일 때의 두 경우).
- 돌리지 못함: JDK 27의 TLS 혼합 그룹(이 PC에 JDK 27이 없다 — 적용 4의 코드는 JEP 527의 설명을 따른 예이고 글에 "돌리지 않았다"고 밝혔다) · OpenSSL 3.5 · SLH-DSA(JDK 25에 없다) · ML-DSA 인증서로 하는 TLS · 실제 제품의 큰 ClientHello 버그 · 양자 알고리즘.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/security/07-key-exchange-forward-secrecy/2-summary.md` — `## 관련 주제·근거`의 "후속·연결"에 `[35-post-quantum-and-crypto-agility](../35-post-quantum-and-crypto-agility/2-summary.md) — 전방 비밀성이 막지 못하는 것(문제 자체가 풀리는 경우) · 혼합 키 교환` 한 줄. 이 글이 이어받는 자리다. 해결하는 문제의 "record now, decrypt later" 줄 끝에 넣어도 된다.
- `cs/security/06-public-key-and-signatures/2-summary.md` — `### 2. 어려운 문제`의 끝이나 관련 주제에 한 줄(세 문제가 한꺼번에 풀리는 경우와 격자 · 해시에 기댄 서명).
- `cs/network/29-tls-handshake/2-summary.md` — "추측이 틀리면 — HelloRetryRequest" 대목의 끝이나 관련 주제에 한 줄(혼합 그룹의 key share · 커진 ClientHello). 작업 목록의 비고가 말한 "29에 절로 더한다"는 안은 링크 한 줄보다 크다 — 그 영역의 검증 작업이 정한다.
- `cs/network/54-ssh-protocol-and-tunnels/2-summary.md` — `mlkem768x25519-sha256`을 설명하는 줄(2절 "OpenSSH의 기본값")의 끝에 한 줄(왜 둘을 함께 쓰나).
- `cs/security/09-randomness-and-key-management/2-summary.md` — 관련 주제에 한 줄(키의 회전과 알고리즘의 전환은 같은 차례를 따른다 · 암호문에 알고리즘 식별자).
- `cs/security/12-tokens-and-jwt/2-summary.md` — `### 4. 알고리즘 혼동`의 끝이나 관련 주제에 한 줄(식별자를 싣는 것과 그대로 믿는 것의 차이).
- `cs/security/13-jwks-and-key-rotation/2-summary.md` — 관련 주제에 한 줄(받는 쪽 먼저 넓히는 차례가 알고리즘 전환에도 쓰인다).
- `cs/network/24-application-protocol-framing/2-summary.md` — 관련 주제에 한 줄(큰 ClientHello를 읽기 한 번으로 받으려던 서버의 예).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "런타임을 올린 뒤 특정 상대에만 TLS 핸드셰이크 타임아웃"을 이 글의 장애 1로 잇는 줄(표를 고치는 일이라 링크 한 줄보다 크다).

### 확인하지 못한 것

- FALCON을 바탕으로 한 FIPS 206(FN-DSA)의 초안이 나왔는지 · 어느 단계인지. NIST 사업 페이지의 "표준화가 진행 중"까지만 글에 적었다. HQC 초안 표준의 상태도 2025-03 보도 자료의 계획("2027년 확정 예정")만 적었다.
- 브라우저와 공개 인증 기관의 실제 보급 상태(어느 브라우저가 혼합 그룹을 기본으로 내놓는지 · ML-DSA 인증서가 발급되는지)는 1차 출처로 확인하지 않아 글에 쓰지 않았다. tldr.fail의 보급 표는 글자만 뽑아서는 칸을 가를 수 없어 쓰지 않았다.
- TLS에서 혼합이 아닌 ML-KEM만의 그룹(`MLKEM768` 등 — IANA 등록부에 `RFC-ietf-tls-mlkem-10`이 근거로 적혀 있다)이 RFC로 나왔는지는 확인하지 않아 글에 쓰지 않았다.
- IR 8547 확정판이 근거로 드는 미국의 행정 명령과 OMB 각서의 번호 · 기한은 그 문서에 적힌 것만 읽었고 원문을 열지 않았다. 글에는 "2030년 뒤 폐기 예정 · 2035년 뒤 금지"만 적었다.
- 큰 ClientHello가 실제로 패킷 둘로 나뉘는지는 경로의 MTU와 다른 확장의 크기에 달려 있다. 실험은 Go 1.27.1의 ClientHello가 1485바이트라는 것과, 1460바이트에서 끊어 썼을 때 읽기 한 번에 다 오지 않는다는 것까지다. 실제 서버 제품의 버그는 tldr.fail의 설명이 근거다.
- 장애 5(커진 서명이 칼럼 · 헤더 · 버퍼에 들어가지 않는다)는 잰 크기에서 끌어낸 것이고 실제 사고의 출처는 없다. 장애 2 · 3 · 4도 실험의 결과를 운영 상황으로 옮긴 것이다.
- OpenSSL 3.5의 기본 key share와 JDK 27의 기본 그룹 목록은 문서(NEWS · CHANGES · JEP 527)가 근거이고 돌려 보지 않았다.
- "(해석)"에 해당하는 것: MLWE를 "오차를 섞은 연립 일차방정식"으로 푼 설명, KEM과 정적 RSA 키 전송의 견줌, 민첩성의 부품을 넷으로 묶은 것과 맞바꿈 표, "받는 동안에는 가장 약한 알고리즘이 전체의 보안 수준"이라는 정리, 전환의 차례(넓히기 → 바꾸기 → 세기 → 끊기)와 적용 1의 순서는 출처의 문장이 아니라 쓴 쪽의 정리다. RFC 7696과 CSWP 39가 각 부품의 근거다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 100개(영문 인용 · 크기 · 날짜와 판 번호 · 기본값 · 실험 출력)를 FIPS 203 · 204 · 205, IR 8547, CSWP 39 upd1, NIST 보도 자료와 사업 페이지, RFC 7696 · 9794 · 9954 · 10024, IANA CSV, Go · OpenSSL · JEP 문서, tldr.fail, ePrint 초록을 새로 받아 대조했다. 영문 인용은 원문과 글자가 같았다. 실험 전부를 같은 환경에서 다시 돌렸고, 크기 · 협상된 그룹 · 통과와 거절이 글과 같았다. 고친 것 열넷: ① "CSWP 39 §5의 첫 활동이 목록 만들기" — 첫 활동은 거버넌스에 넣기이고 목록은 그다음이다. ② `setNamedGroups`를 2020 · 2021년에 박아 두었다고 한 것 — 이 메서드는 JDK 20(2023년 3월)부터 있어 2023년으로 바꿈(정리 글 · 질문 10 · 정답 10). ③ 2030 · 2035년 일정을 "연방 기관을 향한 일정"이라고만 한 것 — IR 8547은 가장 민감한 연방 시스템에 더 이른 기한(키 합의 2030년 말 · 서명 2031년 말)을 함께 적는다. ④ 보안 범주를 "적어도 그만큼 어렵다"로 맞추고 범주 2의 뜻을 더함. ⑤ KEM의 전방 비밀성에 키 쌍을 다시 쓰지 않을 때라는 조건을 더함(RFC 9954 §2). ⑥ SLH-DSA의 크기가 FIPS 205의 열두 묶음 기준임을 밝힘. ⑦ 이어 붙인 비밀의 실험을 "둘 다 알아야 풀린다는 확인"이라 한 것을 출력이 보인 만큼으로 줄임. ⑧ 검증 횟수 0을 끊어도 되는 증거처럼 적은 것 — 저장된 옛 서명은 따로 세야 한다(정리 글 · 정답 7). ⑨ 정답 10의 "480만 건이 한꺼번에 끊긴다" — 한 달의 합계이고, 막히는 것은 새 핸드셰이크다. ⑩ OpenSSL 3.5의 `s_client`는 `Server Temp Key` 대신 다른 줄을 찍는다는 것을 더함(소스만 읽음). ⑪ 핸드셰이크에서 받은 바이트의 흔들림을 "1 ~ 3바이트"라 한 것 — 다시 돌리니 4바이트까지 벌어졌다. ⑫ 핵심 문장에서 전방 비밀성이 장기 키의 "유출을 막는다"고 한 것, 양자 컴퓨터가 공개키 암호 전부를 푸는 것처럼 읽히던 것. ⑬ 06번의 표에서 "한 칸 내려가는 일"이라 한 것 — P-384의 줄은 그 표에 없다. ⑭ 크기 실험에서 이름만 바꿔 돌린 것은 서명 넷이다. 남은 약한 곳: JDK 27 · OpenSSL 3.5의 동작은 문서와 소스만 근거이고, 장애 2 ~ 5는 실제 사고가 아니라 실험에서 옮긴 상황이며, 부품을 넷으로 묶은 것과 전환의 차례는 글의 정리다. 크기 실험 출력의 RSA 모듈러스 256B와 이어 붙이기의 마지막 `같은가=true`는 프로그램이 잰 값이 아니라 적어 둔 글자다(두 키의 16진수가 같은 것은 출력에서 보인다).

## 36-federation-sso-and-workload-identity — 연합 · SSO · 워크로드 신원 (2026-12-31)

### 범위

14번(앱 하나와 인가 서버 하나의 OIDC 흐름)과 `network/32`(클라이언트 인증서 · SAN의 신원) 사이의 빈자리 — 신원을 확인하는 곳과 쓰는 곳이 다른 조직 · 다른 시스템일 때. 연합의 세 걸음(미리 맞추기 · 서명한 주장 · 받는 쪽의 검사)을 틀로 두고 SAML 2.0(웹 브라우저 SSO 프로파일 · 바인딩 · SP의 처리 규칙 · 요청받지 않은 응답 · 서명 포장), SAML과 OIDC의 견줌, SP 세션과 로그아웃, 워크로드 신원(고정 키 · 플랫폼이 주는 짧은 토큰 · mTLS, 쿠버네티스의 서비스 계정 토큰, 다른 플랫폼과의 연합), SPIFFE(ID · SVID · Workload API · 번들 · 연합), 제로 트러스트(SP 800-207의 정의 · PDP/PEP · 암묵적 신뢰 구역 · 원칙 2 · 3 · 4 · 6)를 썼다.

파일: `1-question.md`(10문 — 질문이 쓰는 코드 · 규칙 · 관찰 · 표는 질문마다 몸 안에 넣음) · `2-summary.md`(456줄) · `3-answer.md` · `4-study.md`(절 11 · 새 질문 2 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.3절(인증·인가)의 34 아래에 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 권장 학습 순서의 줄에는 14 뒤에 36을 넣었다.

metadata의 초안 날짜는 맡은 대로 2026-12-31로 적었다. 출처를 받고 실험을 돌린 때는 한국 시각 2027-01-01 새벽이라, 글의 실험 표시와 "받음" 날짜는 2027-01-01로 적었다(SPIRE 출력의 시각은 UTC라 2026-12-31 16시대로 찍혀 있다).

### 이미 있어 뺀 것과 가리킨 글

- OAuth 2.0의 역할 · 인가 코드 + PKCE · ID 토큰의 검증 규칙 · `(iss, sub)` · `state` — `cs/security/14-oauth2-and-oidc`. 다시 설명하지 않고 SAML과 견주는 자리에서 가리켰다.
- CI 파이프라인의 OIDC 토큰, 클레임 검증 행렬, `sub` 문자열 대조의 함정, `jti` — `cs/foundations/security/oidc.md`(4 ~ 7절). 워크로드 연합의 "받는 쪽 조건"은 한 문단으로 쓰고 그 글을 가리켰다.
- mTLS의 흐름, X.509-SVID의 꼴(SAN의 URI 하나 · `cA=false` · EKU), "그 CA면 누구든 통과"의 문제, 인증 뒤의 인가 — `cs/network/32-mtls-and-cert-operations`의 2절. SVID의 X.509 쪽은 한 줄로 가리키고 실험의 관찰에서 그 꼴과 같음을 적었다.
- 토큰 교환(RFC 8693) · 위임과 대리 행사 · `act` 클레임 · RFC 8707 — `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity`의 4절. RFC 8693은 이름과 하는 일 한 줄만 적고 가리켰다.
- JWT의 검증과 `alg` 혼동 — `cs/security/12-tokens-and-jwt`. JWKS와 키 회전의 차례 — `cs/security/13-jwks-and-key-rotation`. 세션 쿠키 — `11`. 토큰의 폐기 — `17`.
- XML의 DTD · 외부 엔티티(XXE) — `cs/security/23-deserialization-and-parser-attacks`(SAML을 XML 진입점의 예로 들고 있다). 한 줄로 가리켰다.
- 서비스 메시(사이드카가 mTLS를 맺어 주는 것)의 구조 — `cs/reliability/50-sidecar-ambassador-and-service-mesh`. 메시 안의 신원 발급은 쓰지 않고 후속으로 가리켰다.
- `cs/` · `languages/` · `playground/`에서 SAML · SPIFFE · 제로 트러스트 · zero trust · 워크로드 신원 · workload identity · federation · 연합 · 8693 · 서비스 계정으로 찾은 결과: 위의 글들 말고는 낱말 수준(`security/23`의 SAML 세 줄 · `ai-engineering/22`의 "제로 트러스트" 한 줄 · `os/40`의 운영체제 서비스 계정)이었다. `web-platform/22`와 `data-engineering/15`의 "federation"은 모듈 연합과 데이터 메시라 다른 뜻이다.

### 연 출처(2027-01-01에 받음)

- OASIS SAML V2.0 PDF 넷 — Profiles(§4.1 전체 · §4.4 목차) · Core(§5.4 · §8.3.7 · 조건과 진술의 목차) · Bindings(§3.4 · §3.5) · Metadata(`validUntil` · `cacheDuration`). Security Considerations와 Technical Overview(연합 신원의 설명)는 받아 읽었으나 글에 직접 쓰지 않았다
- Somorovsky 외 USENIX Security 2012 논문 PDF(초록 · 1절 · 7절의 모형과 대책)
- GitHub Security Lab의 ruby-saml 글(CVE 번호 · 두 파서 · 조건 · 고친 판)
- OpenID Connect Back-Channel Logout 1.0(errata set 1) · OpenID Connect Core 1.0(§8의 pairwise) · RP-Initiated Logout 1.0(받기만 함)
- NIST SP 800-63C-4(연합의 정의 · 쌍별 가명 식별자) · NIST SP 800-207 PDF(초록 · §2 · §2.1 · §3 · §5.2 · §5.3 · §5.7)
- MITRE ATT&CK T1606.002(위조 SAML 토큰 — 설명 · 완화 · 탐지)
- Kubernetes 문서의 원본 마크다운 넷(`service-accounts-admin` · `service-accounts` · `configure-service-account` · `projected-volumes`)
- RFC 7523 · RFC 8693 원문. RFC 7521 · 7522 · 8705 · 9068은 받았으나 글에 쓰지 않았다
- Google Cloud "Workload Identity Federation" · AWS STS `AssumeRoleWithWebIdentity` · AWS EKS의 IRSA 페이지(받기만 함) · GitHub 문서 `openid-connect.md`
- SPIFFE 명세 아홉(`spiffe/spiffe` main의 SPIFFE · SPIFFE-ID · X509-SVID · JWT-SVID · WIT-SVID · Workload API · Workload Endpoint · Trust Domain and Bundle · Federation) · SPIRE Concepts 페이지 · SPIRE 1.17.0의 `spire_server.md` · `spire_agent.md` · `plugin_agent_workloadattestor_unix.md` · 릴리스 정보(`gh api`)
- IETF Datatracker API로 본 WIMSE 작업반 문서 목록 · `draft-ietf-wimse-arch-09`
- Ward · Beyer "BeyondCorp" ;login: 2014-12 PDF
- 받지 못한 것: CISA AA21-008A(접근 거부) · NSA의 2020-12 권고 PDF(접근 거부) · CyberArk의 Golden SAML 글과 Microsoft의 2020-12 안내(본문이 내려오지 않음). 넷 다 글에 쓰지 않았고, 서명 키 유출의 근거는 MITRE ATT&CK으로 삼았다

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · SPIRE 1.17.0(linux-amd64-musl 릴리스 바이너리, 체크섬 대조) · OpenSSL 3.0.13, 2027-01-01.

- 돌림(JDK 21.0.5 `javax.xml.crypto.dsig`): 어서션에 RSA-SHA256 enveloped 서명을 건 SAML 응답을 만들고, 정상 · 서명 포장 · 서명 제거 · 서명된 요소 변조 · 다른 SP용 · 기한 지남 · 다른 요청 · 재전송 여덟 입력을 느슨한 SP와 엄격한 SP에 넣기. 직접 짠 모형이다(실제 IdP · SAML 라이브러리가 아니다).
- 돌림(SPIRE 1.17.0): 서버 하나 · 에이전트 하나(조인 토큰), 신뢰 도메인 `prod.example`, `unix:path` 셀렉터의 등록 항목 셋. 같은 바이너리의 세 복사본으로 X.509-SVID 받기와 거절, 인증서의 SAN · 키 용도, JWT-SVID 받기와 `aud` 둘로 검증, 수명 60초 인증서의 15초 간격 여섯 번 받기(글에는 0 · 30 · 60초의 줄만 실었다). 서버와 에이전트는 끝낸 뒤 내렸다.
- 돌림(JDK 21.0.5): ES256 서명의 JWT 꼴 토큰을 직접 만들어, 번들을 신뢰 도메인마다 두는 검증자와 합친 검증자 견주기, 대상이 둘인 토큰의 재사용, 기한. 모형이다(토큰의 안쪽은 JSON이 아니라 `k=v` 꼴).
- 돌림(JDK 21.0.5): 서비스 여섯과 호출 정책 다섯 줄에서 한 곳이 뚫렸을 때 닿는 자원 수의 셈. 정의에서 따라 나오는 값이고 글에 그렇게 밝혔다. 글에는 출력의 앞 네 줄만 실었다.
- 돌리지 못함: 실제 IdP와 SAML 라이브러리(서명 포장이 실제 제품에서 통하는지는 논문과 GitHub의 글이 근거다) · 쿠버네티스의 토큰 교체와 401(문서가 근거다) · 클라우드의 연합 교환 · 두 SPIRE 서버 사이의 번들 연합 · X.509-SVID로 맺는 mTLS · 로그아웃 규약. Docker와 클러스터를 쓰지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/security/14-oauth2-and-oidc/2-summary.md` — `## 관련 주제·근거`의 "후속·연결"에 `[36-federation-sso-and-workload-identity](../36-federation-sso-and-workload-identity/2-summary.md) — IdP가 다른 조직일 때(SAML과 견주기 · SSO 세션) · 사람이 아닌 호출자의 신원` 한 줄. 이 글이 이어받는 자리다.
- `cs/network/32-mtls-and-cert-operations/2-summary.md` — `### 2. 신원은 어디서 꺼내나`의 SPIFFE 줄 끝이나 관련 주제에 한 줄(SVID를 누가 어떻게 내주는가 · 신뢰 도메인과 번들).
- `cs/foundations/security/oidc.md` — "관련 자료"에 한 줄(워크로드 연합의 전체 그림 · 다른 워크로드 신원과의 견줌). 원고 형식의 글이라 넣을 자리는 그 글의 검증 작업이 정한다.
- `cs/ai-engineering/32-agent-sandboxing-permissions-and-identity/2-summary.md` — 4절 "누구의 권한으로"의 끝이나 관련 주제에 한 줄(에이전트 자신의 신원을 무엇으로 주는가 — 워크로드 신원).
- `cs/security/13-jwks-and-key-rotation/2-summary.md` — 관련 주제에 한 줄(같은 차례가 SAML 메타데이터의 서명 인증서와 SPIFFE 번들에도 쓰인다).
- `cs/security/23-deserialization-and-parser-attacks/2-summary.md` — SAML을 XML 진입점으로 드는 줄(해결하는 문제 · 장애 대처)의 끝에 한 줄(SAML에서는 파서 공격 말고 서명 포장도 본다).
- `cs/security/15-access-control-models/2-summary.md` — 관련 주제에 한 줄(판정의 입력이 되는 신원이 어디서 오는가 · 제로 트러스트의 PDP/PEP).
- `cs/reliability/50-sidecar-ambassador-and-service-mesh/2-summary.md` — `### 2. 서비스 메시`나 관련 주제에 한 줄(메시가 워크로드에 주는 신원의 꼴).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "SSO 로그인이 한꺼번에 서명 검증 실패" · "시작 1시간 뒤부터 401"을 이 글의 장애 2 · 4로 잇는 줄(표를 고치는 일이라 링크 한 줄보다 크다).

### 확인하지 못한 것

- SAML이 지금 얼마나 쓰이는지 · 어느 제품이 무엇을 지원하는지는 1차 출처로 확인하지 않아 글에 쓰지 않았다.
- 글의 SAML 절 번호와 MUST · SHOULD는 2005-03-15의 OS 판 기준이다. 정오표(Errata 05, 2012-05-01)는 Profiles §4.1에 닿는 항목(E26의 서명과 여러 어서션 · 요청받지 않은 응답의 CSRF)만 읽었고 나머지 항목은 대조하지 않았다.
- 서명 포장의 변형 가운데 실험이 돌린 것은 하나(위조 어서션을 앞에 끼움)뿐이다. 엄격한 SP가 다른 변형을 전부 막는다고 볼 수 없고 글에도 그렇게 적었다.
- ruby-saml은 GitHub 권고 목록으로 1.18.0 아래의 인증 우회가 더 있었고(CVE-2025-66567 · 66568) 1.18.0 이상에는 인증 우회 권고가 없음을 보았다(1.18.1은 서비스 거부를 고친 판). 다른 SAML 라이브러리의 같은 종류 취약점은 찾아보지 않았다.
- JWT-SVID의 서명 알고리즘이 `ES384`로 나온 까닭(서버의 키 종류 기본값)은 문서에서 확인하지 않았다 — 출력만 실었다.
- 쿠버네티스 문서는 `main` 가지의 원본을 읽었다. 어느 판부터 그 동작인지(바운드 토큰 볼륨이 기본이 된 판 · 옛 Secret 토큰의 정리가 시작된 판)는 글에 적지 않았다.
- Google Cloud · AWS · GitHub의 문서는 2027-01-01에 받은 것이다. Google 문서의 "속성 조건"과 AWS의 기본 1시간 · 최소 900초 말고의 세부(역할 신뢰 정책의 문법 · IRSA의 구성)는 글에 쓰지 않았다. GitHub 문서는 2026-07-15 뒤에 만든 저장소의 `sub` 기본 형식이 바뀌었다고 적는데, 글과 단계 학습의 `repo:our-org/…` 예는 그 문서가 "previous format"이라 부르는 옛 형식이다.
- SP 800-63C-4의 발행일은 문서 안의 참고 문헌 표기("2025")까지만 확인했다.
- WIMSE 문서들은 Datatracker의 목록(이름 · 판 · 날짜 · 표준 단계 없음)과 `arch-09`를 받은 것까지다. 내용은 읽지 않았고 글에는 "인터넷 초안이고 RFC가 아니다"만 적었다. SPIFFE의 WIT-SVID 명세도 문서 유형의 이름만 적었다.
- 장애 2(인증서 교체로 SSO 전면 실패) · 4(토큰을 한 번만 읽음) · 5(주체 조건 누락) · 6(SP 세션이 남음)은 명세와 문서의 동작에서 끌어낸 것이고 실제 사고의 출처는 없다. 장애 3은 MITRE ATT&CK의 기술 설명이 근거이고 개별 사건의 1차 보고서는 열지 못했다.
- "(해석)"에 해당하는 것: 연합을 세 걸음으로 묶은 표, 요청받지 않은 응답을 14번의 `state` 없는 콜백에 견준 것, "로그아웃 규약이 없는 SP가 많다", 워크로드 자격 증명 셋의 견줌 표, X.509-SVID와 JWT-SVID의 맞바꿈 문장, "연합은 상대가 자기 이름에 대해 하는 말을 믿는 것"이라는 정리, 제로 트러스트의 원칙과 앞 절들을 잇는 문단, 적용 1의 순서는 출처의 문장이 아니라 쓴 쪽의 정리다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 110개(명세의 요구 수준 · 절 번호 · 기본값 · 날짜와 판 번호 · 인용 · 실험 출력)를 SAML 2.0 문서 넷과 정오표, Somorovsky 외 논문, GitHub Security Lab의 글, OIDC Back-Channel Logout · Core, SP 800-63C-4 · 800-207, MITRE ATT&CK, 쿠버네티스 문서, RFC 7523 · 8693, Google Cloud · AWS · GitHub 문서, SPIFFE 명세와 SPIRE 문서, IETF Datatracker, BeyondCorp 글을 새로 받아 대조했다. 실험 넷을 모두 다시 돌렸다. JDK 모형 셋은 출력이 글자까지 같았고, SPIRE 1.17.0은 신원의 발급과 거절 · `aud` 검증 · JWT 수명 300초 · 30초쯤마다의 교체가 같았다(키 ID · 일련번호 · 시각만 다름). 고친 것 열셋: ① "세션은 셋 이상" — SP가 하나면 둘이다. ② BeyondCorp가 특권 사내망을 이미 없앤 것처럼 적은 것 — 2014년의 글은 옮겨 가는 중이라고 적는다. ③ `insecure_bootstrap`이 시험용이라는 근거를 설정 파일의 주석이라 한 것 — 그 말은 에이전트 문서에 있다. ④ 고정 API 키의 대상을 "없다(어디서든 통한다)"라 한 것 — 그 키를 받는 곳에서만 통한다(정리 글 · 정답 6 · 단계 학습). ⑤ Back-Channel Logout에서 세션을 `sid`로만 찾는 것처럼 적은 것 — `sub`로도 찾는다(정리 글 · 정답 5 · 단계 학습). ⑥ 쌍별 가명 식별자 — RP의 묶음에 하나를 주는 것도 허용된다. ⑦ POST 바인딩의 서명 — 정오표는 응답에 건 서명도 받는다(정리 글 · 정답 3). ⑧ 서명 인증서를 두 번 바꾸라는 것은 AD FS를 두고 한 말이다. ⑨ 서명 키가 샜을 때 "SP가 할 수 있는 검사는 전부 통과"라 한 것을 이 글이 든 검사로 줄임. ⑩ 쿠버네티스 토큰 — 24시간 조건, 공개키로만 검증하는 쪽은 파드가 지워진 것을 모른다는 것, 저절로 붙는 토큰의 기한이 1년까지 늘어나는 기본 설정을 더함. ⑪ 엄격한 SP가 "막은 것은 여덟 가지"라 한 것 — 여덟 입력 가운데 하나는 정상 응답이다. 어서션이 여럿인 응답도 프로파일은 허용한다는 것을 더함. ⑫ 정답 6의 "누가 복사해 갔는지 알 길이 없다"를 뺌. ⑬ 단계 학습 N1의 바꾼 질문에 `sub`의 꼴을 밝힘. 이 밖에 `unix:path`를 켜는 설정, SPIRE의 기본 교체 시점, 요청받지 않은 응답의 CSRF 위험을 출처와 함께 더했다. 남은 약한 곳: 장애 2 · 4 · 5 · 6은 실제 사고가 아니라 명세와 문서의 동작에서 끌어낸 상황이고, 서명 포장은 변형 하나만 모형으로 돌렸으며, 쿠버네티스 · 클라우드 연합 · 로그아웃 규약은 문서만 근거다.

## 37-security-incident-response-and-forensics — 보안 사고 대응과 포렌식 (2026-12-31)

### 범위

침해를 알았을 때의 차례. 장애 대응과 달라지는 네 가지(반대편의 사람 · 증거 · 자격 증명 · 바깥의 기한)를 세우고 넷을 다뤘다: 격리(수단 넷의 맞바꿈 · 미룰 때와 바로 끊을 때 · 끄지 않고 떼기), 증거 보존(휘발성 순서 · 수집 먼저 · 그 시스템의 도구를 믿지 않기 · 접근 시각 · 사본과 해시 · 관리 연속성), 키 회전(뚫린 곳에서 닿는 것 전부 · 이미 내준 세션 · 공격자가 심은 것 · 끊고 없애고 바꾸는 차례), 알림 의무(통지의 뜻 · GDPR 33조 · 34조를 예로 한 기한과 기산점 · 나눠 내기 · 기록). 끝에 근절과 복구(다시 짓기 · 골든 이미지와 백업 · 증거의 보존 기간)를 한 절로 뒀다.

파일: `1-question.md`(10문 — 질문이 쓰는 기록 · 표 · 명령은 질문마다 몸 안에 넣음) · `2-summary.md`(418줄) · `3-answer.md` · `4-study.md`(절 10 · 새 질문 1 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 8.5절에 한 줄을 더하고 생성기로 `cs/security/README.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `28 → 37 → 29`로 넣었다.

### 이미 있어 뺀 것과 가리킨 글

- 사고 지휘 · 역할 · 사고 문서 · 인수인계 · 포스트모템 — `cs/reliability/26-incident-response-and-postmortem`에 있다. 다시 정의하지 않고 1절 들머리와 7절 끝에서 가리켰다. 그 글은 SRE 14장의 "preserve the evidence"를 한 줄로만 다루고(적용 2의 6번), 격리 · 관리 연속성 · 회전 · 통지는 다루지 않는다.
- 유출된 키 하나를 바꾸는 순서 — `cs/security/09-randomness-and-key-management`의 적용 4에 다섯 줄로 있다. 5절 끝에서 가리키고, 이 글은 범위(닿는 것 전부)와 차례(발판 · 지속 수단 · 회전)를 썼다.
- 키를 바꾸는 절차 자체와 이미 내준 토큰 · 세션의 폐기 — `13-jwks-and-key-rotation` · `17-refresh-token-rotation-and-revocation` · `11-sessions-and-cookie-security`. 5절에서 가리키기만 했다.
- 한국 개인정보 보호법의 유출 통지 · 신고(72시간)와 2026-09-11 시행의 유출 가능성 통지 — `cs/engineering-practice/17-legal-standards`가 조문과 함께 다룬다. 6절은 GDPR을 예로 쓰고 한국 조문은 그 글을 가리켰다.
- 감사 로그의 해시 체인과 고정점 — `26-security-logging-and-audit` · `reliability/18-logs-traces-audit-roles`. 해시 목록을 증거와 다른 곳에 두는 까닭을 그 글의 고정점에 이었다.
- 사건 뒤의 다섯 걸음 요약 — `30-security-incidents`의 적용 3. 겹치는 것은 그 다섯 줄이고, 7절 끝에서 가리켰다.
- 포렌식의 법 절차와 증거 규칙(증거 능력 · 압수 절차) — 주제의 줄(`notes`)대로 넣지 않았다. RFC 3227 §2.4의 다섯 요건도 옮기지 않고 "이 글의 범위가 아니다" 한 줄만 뒀다.
- `languages/` · `playground/` · `history/`에서 포렌식 · 침해 대응 · chain of custody · 휘발성으로 찾은 결과: 해당하는 글이 없었다(`software-design/53-code-forensics-hotspots`는 코드 이력 분석으로 다른 주제다).

### 연 출처(2027-01-01에 받음 — 한국 시각 02시쯤)

- NIST SP 800-61r3 PDF(2025-04 — 2판을 대체한다는 표기 · §2.1 · 표 1 · 표 3의 RS.AN-07 · RS.AN-08 · RS.CO · RS.MI · RS.MI-01 · RS.MI-02 · RC)
- NIST SP 800-61r2 PDF(2012-08 — §3.3.1 · §3.3.2 · §3.3.4 · §3.4.3)
- NIST SP 800-86 PDF(2006-08 — §3 · §3.1.2 · §4.2 · §4.2.2 · §4.2.3 · §5.2.1 · §5.2.1.3 · §5.2.2 · 용어집)
- RFC 3227(BCP 55, 2002-02) 전문
- Building Secure and Reliable Systems 17장 · 18장(공개 사이트의 HTML) — OpSec의 정의와 실수 목록 · 포렌식의 정의 · "there’s a human on the other side" · 쫓아내는 때 · 다시 설치 · 골든 이미지와 백업 · 자격 증명 회전과 우선순위
- GDPR 원문(EUR-Lex의 HTML — 4조 12호 · 33조 · 34조 · 전문 85항) · EDPB Guidelines 9/2022 2.0판 PDF(31 · 34 · 35항)
- AWS IAM User Guide "Revoke IAM role temporary security credentials" · GitHub 문서 저장소의 `removing-sensitive-data-from-a-repository.md`
- MITRE ATT&CK T1098 · T1070(둘 다 Last Modified 2026-05-12)
- man7.org — `proc_pid_exe(5)` · `proc_pid_fd(5)` · `mount(8)`(`relatime`)
- 열지 못한 것: CISA의 연방 사고 대응 플레이북 PDF(HTTP 403) — 글에 쓰지 않았다. 책의 판권 면(저자 이름 · 발행 연도)은 공개 사이트에서 찾지 못해 책 이름과 출판사만 적었다.

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · ext4(`rw,relatime`) · coreutils 9.4 · JDK 21.0.5 temurin, 권한 없는 사용자, 2027-01-01(한국 시각 02시 05분 ~ 15분).

- 돌림(셸): `/bin/sleep`의 사본을 띄운 뒤 실행 파일과 열어 둔 파일을 지우고 `/proc/PID/exe` · `/proc/PID/fd/3`으로 읽기, 해시가 지우기 전과 같음, 프로세스를 죽인 뒤 길이 사라짐.
- 돌림(셸): `dd iflag=noatime`과 `cat`의 접근 시각, `cp`와 `cp -p`의 수정 시각, 모은 직후의 `sha256sum` 목록으로 한 글자 바뀐 사본 찾기(크기와 수정 시각은 그대로).
- 돌림(Java): 자산 여섯 · 자격 증명 여섯의 그래프에서 너비 우선으로 닿는 것 모으기, 대응 차례 여섯 가지에서 끝에 남는 접근. 모형이고 실제 시스템이 아니다 — 글에 그렇게 적었다.
- 돌림(Java): `java.time`으로 세 시각에서 72시간 세기.
- 돌림(바꾼 질문의 확인): 같은 폴더 안에서 이름을 바꾼 실행 파일의 `/proc/PID/exe`는 `(deleted)` 없이 새 이름을 가리킨다 · 접근 시각이 수정 시각보다 이른 파일은 `cat` 한 번에 접근 시각이 바뀐다.
- 돌리지 못함: 메모리 전체 덤프(권한 필요) · 디스크 이미지와 쓰기 방지 장치 · 클라우드의 격리 · 스냅숏 · AWS의 세션 무효화 · 실제 악성 코드. 정리 글의 실험 목록에 "돌리지 않은 것"으로 적었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/reliability/26-incident-response-and-postmortem/2-summary.md` — `## 관련 주제·근거`의 연결 목록에 `[security/37-security-incident-response-and-forensics](../../security/37-security-incident-response-and-forensics/2-summary.md) — 원인이 고장이 아니라 침해일 때 달라지는 것(증거 · 자격 증명 · 통지)` 한 줄. 적용 2의 6번("preserve the evidence")을 읽은 독자가 넘어올 자리다.
- `cs/security/26-security-logging-and-audit/2-summary.md` — `## 관련 주제·근거`의 후속에 `[37-security-incident-response-and-forensics](../37-security-incident-response-and-forensics/2-summary.md) — 남겨 둔 기록을 사고 때 쓰는 법` 한 줄.
- `cs/security/09-randomness-and-key-management/2-summary.md` — 적용 4 "유출 대응 순서" 아래나 관련 주제에 한 줄(키 하나가 아니라 서버가 뚫렸을 때의 회전 범위와 차례는 37의 5절).
- `cs/security/30-security-incidents/2-summary.md` — 적용 3 "사고가 났을 때 순서" 아래나 관련 주제에 한 줄.
- `cs/security/13-jwks-and-key-rotation/2-summary.md` · `17-refresh-token-rotation-and-revocation/2-summary.md` — 관련 주제에 한 줄씩(계획된 회전이 아니라 침해 뒤의 회전).
- `cs/engineering-practice/17-legal-standards/2-summary.md` — 장애 5(유출 가능성 통지 누락)나 관련 주제에 한 줄(기산점을 사건 기록에 남기는 법 · GDPR의 꼴).
- `cs/security/27-pii-classification-masking-retention/2-summary.md` — 보존과 파기 절이나 관련 주제에 한 줄(증거로 둔 디스크 이미지의 보존 기한).
- `cs/reliability/46-disaster-recovery/2-summary.md` — 관련 주제에 한 줄(침해 뒤의 복구에서는 백업이 침입보다 앞선 것인지부터 본다).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "키를 바꿨는데 같은 접근이 다시 보임" · "새로 지은 서버에 같은 계정이 있음"을 이 글의 장애 2 · 6으로 잇는 줄(표를 고치는 일이라 링크 한 줄보다 크다 — 그 영역의 검증 작업이 정한다).

### 확인하지 못한 것

- GDPR의 72시간을 세는 규칙의 세부(EDPB 지침의 각주가 가리키는 Regulation 1182/71 — 시간 단위 기간의 시작과 공휴일 처리)는 열지 않았다. 실험과 질문 9는 이어지는 72시간으로 셌고 글에 그렇게 적었다.
- 한국의 정보통신망법에 따른 침해사고 신고(개인정보 유출과 별개의 신고)는 조문을 열지 못해 글에 쓰지 않았다. 한국 쪽은 `engineering-practice/17`이 다룬 개인정보 보호법만 가리켰다.
- SP 800-86(2006)의 다이제스트 권고는 MD5 · SHA-1이다. "지금은 SHA-256을 쓴다"는 04번이 다룬 충돌에서 끌어낸 쓴 쪽의 풀이이고 최신 NIST 문서로 확인하지 않았다.
- SP 800-61r2는 3판이 대체한 문서다. 네 단계의 이름 · §3.3.1의 격리 기준 · §3.4.3의 보존 기간은 2판에서 옮겼고, 3판에 같은 문장이 있는 것은 격리를 미루는 전략의 경고(RS.MI)와 복구의 일 목록(RC)까지만 확인했다.
- Building Secure and Reliable Systems의 저자 이름과 발행 연도는 받은 HTML에서 확인하지 못했다.
- AWS의 세션 무효화는 문서의 문장만 봤다. 질문 8의 "10:15에 발급된 세션에는 걸리지 않는다"는 문서의 "그 시각 뒤에 역할을 맡은 쪽에는 걸리지 않는다"에서 끌어낸 것이고 실행해 보지 않았다(문서는 정책이 누른 시각에서 약 30초 뒤까지를 덮는다고도 적는다 — 글에는 쓰지 않았다).
- "(해석)" 표시가 붙은 것: 격리의 두 물음(지금 피해가 늘고 있는가 · 끊으려는 길이 전부인가), "끄지 않고 떼기"를 기본으로 고르는 것, SHA-256, 키가 함께 나갔으면 암호화 예외가 성립하지 않는다는 풀이. 표시 없이 쓴 쪽의 정리인 것: 장애와 침해를 견준 표 둘, 격리 수단 넷의 맞바꿈 표, "끊고 → 없애고 → 바꾼다"의 한 줄(근거는 책의 문장들과 모형 실험), 적용 1의 아홉 걸음.
- 장애 4의 "사고를 선언하는 순간 자동 삭제를 멈춘다(보존 잠금)"와 장애 1의 "오토스케일링 그룹에서 떼어 내 살려 둔다"는 출처의 문장이 아니라 원리에서 끌어낸 대처다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 100개(절 번호 · 날짜 · 권고의 세기 · 인용 · 조문 · 실험 출력)를 NIST SP 800-61r3 · 800-61r2 · 800-86, RFC 3227, Building Secure and Reliable Systems 17장 · 18장, GDPR 33조 · 34조, EDPB Guidelines 9/2022, AWS · GitHub 문서, MITRE ATT&CK, man7.org를 새로 받아 대조했다. 실험 넷과 바꾼 질문의 확인을 다시 돌렸고, 접근 · 복사 시각만 다르고 출력이 같았다. 적용 2의 수집 명령 묶음도 권한 없는 사용자로 한 번 돌려 오류 없이 끝나는 것을 봤다. 고친 것 열: ① 3판의 "정식 증거 수집을 하지 않을 수도 있다"를 "하지는 않는다"로 적은 것. ② 복구에 몇 주나 몇 달이 걸린다는 말에 원문의 "흔히"를 더함. ③ T1098의 예에 계정을 새로 만드는 일을 넣은 것 — 이 기법은 이미 손에 넣은 계정을 고치는 것이다. ④ RFC 3227의 인용 글자("deadman switches"). ⑤ 격리를 미루는 일에서 2판의 더 센 말(샌드박스가 아닌 지켜보기는 쓰지 말 것 · 책임)이 빠졌던 것(정리 글 · 정답 2). ⑥ "두 문서가 서로 다른 말을 하는 것은 아니다"를 뺌 — 무게가 다르다. ⑦ 떼면 연결 목록을 잃을 수 있다는 4절의 말과 "떼고 나서 모은다"가 부딪치던 것 — 바로 끊을 때가 아니면 연결과 세션의 목록을 먼저 뜬다고 밝힘(3절의 표와 글 · 적용 1). ⑧ 회전 모형의 한계 — 공격자가 `orders-db`를 읽지 않게 두어 A와 B의 남은 접근이 적게 잡힌다. ⑨ GDPR 표의 기준일과, 기한을 96시간으로 바꾸자는 Digital Omnibus 제안이 아직 법이 아니라는 것. ⑩ 장애 4가 가리킨 "자동 삭제를 멈춘다"가 적용 1의 순서에 없던 것. 이 밖에 `open(2)`를 근거에 더했다. 남은 약한 곳: 장애 여섯은 실제 사고가 아니라 원리에서 끌어낸 상황이고, 회전의 차례는 모형 하나와 책의 문장이 근거이며, 72시간을 세는 세부 규칙과 클라우드의 세션 무효화는 확인하거나 돌리지 않았다.

## 38-secrets-delivery-and-rotation — 비밀값의 전달과 회전 (2026-12-31)

초안 2026-12-31 · `cs/security/38-secrets-delivery-and-rotation/` · 읽는 자리: 09 뒤(목록의 자리는 8.5 공급망·운영)

### 범위

- 비밀값이 지나는 자리와 자리마다 읽을 수 있는 쪽(표)
- 전달의 세 길: 환경 변수(자식에게 번짐 · 프로세스 밖에서 읽힘 · 통째로 찍힘 · 띄울 때 굳음), 파일(쿠버네티스 Secret 볼륨과 그 경고 셋 · kubelet의 원자적 교체 · systemd 자격 증명 · Compose secrets), 비밀 저장소(받는 꼴 셋 · 첫 비밀값의 문제 · 동적 비밀값과 lease · 저장소가 기동 경로에 들어오는 맞바꿈)
- 끊김 없는 회전: 더하고 → 옮기고 → 뺀다, 두 값을 겹치는 회전과 값 하나만 받는 곳의 회전(OWASP 2.4.1), AWS Secrets Manager의 걸음 넷 · 표시 셋 · 전략 둘, 옛 값의 마지막 사용
- CI의 비밀값: GitHub Actions를 예로 — 포크의 풀 리퀘스트, `pull_request_target`, 남의 액션, 로그 마스킹의 한계, 환경과 승인, OIDC
- 유출 검사: 커밋 전 · 푸시 때 · 이력 전체, 꼴 · 이름과 엔트로피 · 빼는 목록, 놓치는 쪽과 잘못 잡는 쪽

### 이미 있어 뺀 것과 가리킨 글

- 비밀값을 코드 밖에 두는 원칙, git 이력에 남는 키(실험), 유출 대응 순서 다섯 줄, 회전 절차가 없을 때의 장애 — `cs/security/09-randomness-and-key-management`의 6절 · 적용 3 · 적용 4 · 장애 1 · 2. 다시 쓰지 않고 들머리 · 1절의 표 · 7절 끝 · 적용 1에서 가리켰다. 이 글은 그 뒤의 "어떤 길로 건네나 · 어떻게 끊김 없이 바꾸나"만 썼다.
- 이미지 레이어에 남는 비밀값과 `docker inspect`로 보이는 환경 변수(실험 B), 12-factor의 설정 분리 — `cs/software-design/48-configuration-and-12factor`의 2절 · 4절. 1절의 표와 2절에서 가리켰다. 12-factor는 환경 변수를 고르는 까닭 한 문단만 옮겼다.
- 환경이 `execve`로 넘어가는 사본이라는 것, `/proc/<pid>/environ`이 처음 환경이라는 것(실험) — `cs/os/41-shell-pipes-and-process-environment`. 정의는 다시 하지 않고 2절에서 가리켰다. 이 글의 실험 1은 같은 성질을 "회전된 값을 누가 보는가"로 다시 쟀다(겹치는 것은 `/proc/self/environ` 한 줄).
- 침해 뒤의 회전 범위(닿는 것 전부)와 차례(끊고 → 없애고 → 바꾼다) — `cs/security/37-security-incident-response-and-forensics`의 5절. 적용 3의 런북에서 "침해가 의심될 때는 기다림이 없다" 한 줄로 가리켰다.
- 워크로드 신원(서비스 계정 토큰 · 워크로드 연합 · SPIFFE) — `cs/security/36-federation-sso-and-workload-identity`. 4절의 "첫 비밀값의 문제"와 6절의 OIDC에서 가리키기만 했다.
- 서명 키의 겹치는 회전(JWKS) · refresh 토큰 회전 — `13-jwks-and-key-rotation` · `17-refresh-token-rotation-and-revocation`. 5절에서 같은 구조라고 한 줄.
- 액션의 SHA 고정 · 의존성 — `25-supply-chain-security`. 시크릿 스캔이 자동 검사의 한 칸이라는 것 — `engineering-practice/15-security-standards`. 파이프라인의 단계 — `engineering-practice/06-ci-cd-pipelines`(비밀값은 다루지 않는다).
- 원자적 이름 바꾸기와 크래시 일관성 — `os/21` · `os/23`. 실험 2는 읽는 쪽이 보는 중간 상태만 쟀다.
- `languages/` · `playground/`에서 secret · 시크릿 · 비밀값 · gitleaks로 찾은 결과: `playground/python/python-security/04-secrets-module`은 파이썬의 `secrets` 모듈(난수)이고, `playground/python/python-patterns/11-config-management`는 설정 객체의 꼴이다. 전달 · 회전 · CI · 유출 검사를 다룬 글은 없었다.

### 연 출처(2027-01-01에 받음 — 한국 시각 02시쯤)

- The Twelve-Factor App III. Config(공식 저장소의 `content/en/config.md`)
- systemd 저장소의 `docs/CREDENTIALS.md`(환경 변수의 문제 · 특징 1 ~ 9 · 유닛 설정 다섯 · `$CREDENTIALS_DIRECTORY`)
- Kubernetes 웹사이트 저장소의 `concepts/configuration/secret.md` · `concepts/security/secrets-good-practices.md` · `tasks/inject-data-application/distribute-credentials-secure.md` · `concepts/configuration/configmap.md`(마지막 것은 글에 쓰지 않았다)
- Kubernetes 소스 `pkg/volume/util/atomic_writer.go`(`master` — `Write`의 주석과 상수 `..data` · `..data_tmp`)
- Docker 문서 저장소의 `compose/how-tos/use-secrets.md`
- man7.org — `proc_pid_environ(5)`(man-pages 6.20) · `rename(2)`
- OWASP Cheat Sheet Series 저장소의 `Secrets_Management_Cheat_Sheet.md` · `CI_CD_Security_Cheat_Sheet.md`
- AWS Secrets Manager User Guide — "Lambda rotation functions" · "Lambda function rotation strategies" · "What's in a Secrets Manager secret?"(HTML)
- HashiCorp 문서 저장소의 Vault v2.x `secrets/databases/index.mdx` · `concepts/lease.mdx`(v1.21.x의 같은 글도 받아 인용한 대목이 같은 것을 봤다)
- GitHub 문서 저장소 — Actions의 `concepts/security/secrets.md` · `reference/security/secrets.md` · `reference/security/secure-use.md` · `concepts/security/openid-connect.md` · `reference/workflows-and-actions/events-that-trigger-workflows.md` · `workflow-commands.md` · 재사용 조각 `forked-secrets.md` · `pull_request_forked_repos_link.md`, code-security의 `concepts/secret-security/push-protection.md` · `secret-scanning.md`
- (대조 때 더함) GitHub 문서 `reference/security/securely-using-pull_request_target.md` · 재사용 조각 `private-repository-forks-options.md` · GitHub Changelog 2026-06-18 · 2026-11-02 · 2026-12-02, `actions/checkout`의 릴리스 목록과 `v4` 태그의 `unsafe-pr-checkout-helper.ts`
- gitleaks 저장소의 README(`master`)와 `v8.30.1` 태그의 `config/gitleaks.toml`(규칙 222개 · `aws-access-token` · `generic-api-key`의 정규식 · 엔트로피 · 허용 목록 · stopwords), 릴리스 `v8.30.1`의 리눅스 실행 파일
- PostgreSQL 소스 `src/backend/libpq/auth.c`(장애 1의 오류 글 `password authentication failed for user`)

### 돌린 실험과 돌리지 못한 것

환경: Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · ext4 · JDK 21.0.5 temurin · bash 5.2.21 · git 2.43.0 · gitleaks 8.30.1, 권한 없는 사용자, 2027-01-01(한국 시각 02시 ~ 03시).

- 돌림(Java + 셸): 같은 값을 환경 변수와 `0400` 파일로 건넨 프로세스가, 바깥에서 값을 바꾼 뒤 각각 무엇을 보는가. 자식 · 손자의 환경에 번지는가.
- 돌림(Java): 16KB 파일을 2,000번 바꾸는 동안 읽는 쪽이 보는 것 — 제자리 덮어쓰기와 `ATOMIC_MOVE`. 쓴 쪽 다섯 번과 대조 때 다섯 번, 열 번의 범위로 적었다.
- 돌림(Java, 대조 때 더함): 짝이 맞아야 하는 두 파일을 5,000번 바꾸는 동안 읽는 쪽이 보는 짝 — 따로 `rename` · 링크 하나를 `rename`하고 이름으로 두 번 읽기 · 폴더를 먼저 확정하고 읽기. 다섯 번 돌렸다.
- 돌림(Java): 회전 모형 아홉 가지(인스턴스 넷 · 5틱마다 다시 읽기 · 60틱). 모형이고 실제 DB가 아니다 — 글에 그렇게 적었다.
- 돌림(gitleaks): 일회용 저장소의 작업 폴더 검사와 이력 검사, 디코딩 끔, 허용 표시 무시, baseline. 값은 고정한 글의 SHA-256에서 뽑은 가짜이고 출력은 `--redact`로 마스킹했다.
- 돌림(적용 2의 `ReloadingSecret`): 회전 뒤 첫 요청이 두 번째 시도에서 성공하고, 파일이 그대로인 실패는 한 번만 시도한다.
- 돌림(풀이와 바꾼 질문의 확인): `backup`의 한 글자를 바꾼 값과 이름을 `build.key`로 바꾼 값은 스캐너가 찾는다(④가 stopwords에, ⑤가 키워드에 걸린 것의 확인). 겹침 3틱(23틱에 옛 값을 뺌)은 실패 0. 한 번에 바꾸는 방법에서 한 번만 읽는 인스턴스는 40번 실패.
- 돌리지 못함: 쿠버네티스의 Secret 볼륨과 갱신 지연 · `subPath` · systemd의 `LoadCredential=`(권한 필요) · Vault · AWS Secrets Manager의 회전 함수 · GitHub Actions의 워크플로(포크 · `pull_request_target` · 마스킹 · OIDC)와 푸시 보호 · 실제 DB의 비밀번호 회전과 연결 풀. 정리 글의 실험 목록에 "돌리지 않은 것"으로 적었고, 적용 4의 워크플로에도 "돌리지 않음"을 적었다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/security/09-randomness-and-key-management/2-summary.md` — 6절 끝이나 적용 3 "시크릿 주입" 아래에 `[38-secrets-delivery-and-rotation](../38-secrets-delivery-and-rotation/2-summary.md) — 어떤 길로 건네고 어떻게 끊김 없이 바꾸는가` 한 줄. 장애 2(회전 절차 부재)의 대처에서도 넘어올 수 있다.
- `cs/software-design/48-configuration-and-12factor/2-summary.md` — 실험 B의 관찰 3("환경 변수도 만능은 아니다") 아래나 `## 관련 주제·근거`에 한 줄(환경 변수 · 파일 · 비밀 저장소의 견줌은 security/38).
- `cs/security/37-security-incident-response-and-forensics/2-summary.md` — 5절 끝이나 관련 주제에 한 줄(평소의 겹치는 회전은 38의 5절).
- `cs/security/36-federation-sso-and-workload-identity/2-summary.md` — "키를 파일이나 환경 변수에 넣어 준다"를 적은 워크로드 신원 절 들머리나 관련 주제에 한 줄.
- `cs/os/41-shell-pipes-and-process-environment/2-summary.md` — "환경은 숨겨지는 자리가 아니다" 줄 뒤나 관련 주제에 한 줄.
- `cs/os/45-linux-service-management/2-summary.md` — 관련 주제에 한 줄(서비스에 비밀값을 건네는 `LoadCredential=`).
- `cs/engineering-practice/06-ci-cd-pipelines/2-summary.md` · `cs/engineering-practice/15-security-standards/2-summary.md` — 관련 주제에 한 줄씩(파이프라인의 비밀값 · 시크릿 스캔이 찾는 것과 놓치는 것).
- `cs/security/25-supply-chain-security/2-summary.md` — 관련 주제에 한 줄(침해된 액션이 닿는 비밀값).
- `cs/security/13-jwks-and-key-rotation/2-summary.md` — 관련 주제에 한 줄(서명 키가 아닌 공유 비밀값의 겹치는 회전).
- `cs/database/21-connection-pooling/2-summary.md` — 관련 주제에 한 줄(비밀번호 회전과 연결의 최대 수명).
- `cs/security/29-security-symptom-index/2-summary.md` — 역색인에 "회전 뒤 일부 인스턴스만 인증 실패" · "CI 로그에 비밀값"을 이 글의 장애 1 · 4로 잇는 줄(표를 고치는 일이라 링크 한 줄보다 크다 — 그 영역의 검증 작업이 정한다).

### 확인하지 못한 것

- Docker 문서의 인용("can also be printed in logs …")은 저장소의 마크다운에서 옮겼다. 같은 쪽이 끼워 넣는 조각 `compose/secrets.md`는 열지 않았다.
- gitleaks의 `--max-decode-depth` 기본값이 README(`master`)는 0, 8.30.1 실행 파일의 도움말은 5로 서로 다르다. 글에는 둘을 함께 적었고 어느 판에서 바뀌었는지는 확인하지 않았다.
- GitHub 문서는 `main` 브랜치의 마크다운이라 Liquid 조건(`ifversion`)이 섞여 있다. `pull_request_target`이 도는 맥락은 GitHub.com 쪽 문장("default branch of the base repository")을 옮겼다. GHES 3.20 미만은 "base of the pull request"라고 적혀 있고 글에는 쓰지 않았다. 작업 흐름 잠금 파일(workflow lockfile)이 SHA 고정보다 앞선다는 새 문장도 조건부라 쓰지 않았다.
- 쿠버네티스의 `subPath` 볼륨이 컨테이너 재시작 뒤 새 값을 받는지는 문서에서 찾지 못해 쓰지 않았다(바꾼 질문에서도 뺐다).
- Vault의 "TTL 기본 1시간 · 최대 24시간"은 문서의 역할 설정 화면 설명에서 옮겼고 Vault를 돌려 보지 않았다.
- AWS의 alternating users에서 "옛 계정의 겹침 구간이 다음 회전까지"는 문서의 "회전 뒤에 두 계정의 자격 증명이 모두 유효하다"와 회전 차례의 예에서 끌어낸 풀이다. 실험의 H · I와 질문 7은 그 풀이 위의 모형이다.
- 장애 1의 MySQL 쪽 오류 글은 확인하지 못해 뺐다. PostgreSQL의 오류 글은 소스에서 봤고 실제 DB로 재현하지는 않았다.
- "(해석)" 표시가 붙은 것: 환경 변수가 받아들일 만한 경우, 옛 값을 마지막 사용을 보고 뺀다는 것, 수명을 저장소의 복구 시간보다 넉넉히 잡는다는 것. 표시 없이 쓴 쪽의 정리인 것: 1절의 자리 표, 4절의 세 길 견줌 표, 5절의 그림, 7절의 "꼴 · 이름과 무작위성 · 빼는 목록" 세 갈래, 적용 3의 런북.
- 장애 여섯은 실제 사고가 아니라 원리와 실험에서 끌어낸 상황이다. 16진수 값의 엔트로피 상한 4비트는 직접 계산이다.
- `actions/checkout`의 거부와 공개 저장소의 `pull_request_target` 기본 차단은 문서 · 공지 · 소스에서 읽었고 워크플로를 돌려 보지는 않았다.
- 서명한 JWT의 마스킹은 GitHub 문서 둘의 말이 다르다("Secure use reference"는 따로 등록하라고, "Secrets reference"의 자동 마스킹 목록에는 JWT가 있다). 글에서 JWT의 예를 뺐다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 130개를 Twelve-Factor, systemd, Kubernetes 문서와 소스, Docker, man7.org, OWASP, AWS, Vault, GitHub, gitleaks 8.30.1, PostgreSQL 소스를 새로 받아 대조했다. 전달 · 회전 모형 · 스캐너 · `ReloadingSecret`의 실험은 다시 돌려 출력이 같았고, 파일 덮어쓰기 실험은 다섯 번 더 돌려 일부 수가 적힌 범위를 벗어나 열 번의 범위로 넓혔다. 고친 것 열둘: ① `pull_request_target`의 2026년 기본값이 빠졌던 것 — `actions/checkout`의 거부(v7은 6월 18일, v2 ~ v6은 7월 20일)와 공개 저장소의 기본 차단(12월 2일). 질문 8의 워크플로는 지금은 그대로 돌지 않아 2026년 5월의 일로 옮기고 정답에 참고를 붙였다. ② "폴더째 바꾸면 어긋난 짝까지 막는다"는 단정 — 읽는 쪽이 두 파일을 여는 사이에 링크가 바뀌면 어긋나는 것을 실험으로 보고 고쳤다(정리 글 · 정답 4 · 단계 학습). ③ `ReloadingSecret`이 여러 스레드에서 다른 스레드의 갱신을 "값이 그대로"로 잘못 보던 것. ④ 파일 덮어쓰기 실험의 범위. ⑤ 동적 비밀값의 수명 — 받는 쪽에서도 폐기돼야 한다는 OWASP 2.7의 조건. ⑥ 비공개 저장소는 포크에 비밀값을 보내도록 바꿀 수 있다는 예외. ⑦ 체크아웃만으로 코드가 도는 것처럼 적은 것. ⑧ 파일 읽기는 "기록되지 않는다"를 "기본으로는"으로. ⑨ 커밋 전 훅의 명령(`gitleaks dir` → 스테이징한 변경만 보는 `gitleaks git --pre-commit --staged`). ⑩ JWT의 마스킹 예를 뺌. ⑪ 질문 9의 엔트로피 조건을 "넘는다"로(소스의 비교와 같게). ⑫ 단계 학습의 조사 오타. 남은 약한 곳: 쿠버네티스 · Vault · AWS · GitHub Actions는 문서로만 봤고, 회전 실험은 모형이며, 장애 여섯은 실제 사고가 아니라 끌어낸 상황이다.
