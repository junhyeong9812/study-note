# security/32-container-and-sandbox-isolation — 질문

## 질문

1. (왜) 컨테이너를 VM과 같은 세기의 보안 경계로 볼 수 없는 까닭은 무엇인가? 컨테이너 안의 코드가 밖으로 나가는 길 네 갈래를 들고, 각 갈래를 막는 수단이 서로 왜 다른지 설명하라.
2. (경계) rootful · `userns-remap` · rootless 세 꼴에서 데몬은 누구로 돌고 컨테이너의 uid 0은 호스트에서 누구인가? 이미지의 `USER`로 root가 아닌 사용자로 돌리는 것과 user namespace는 무엇이 다른 층인가?
3. (예측) 권한 없는 사용자가 `unshare -U`로 매핑을 쓰지 않은 user namespace에 들어가 `id`를 치면 무엇이 나오나? Ubuntu 24.04의 AppArmor 프로필 없는 프로세스에서 `unshare -Ur`가 실패한 까닭은 무엇이고, 그 제한은 user namespace의 어떤 맞바꿈을 보여 주나?
4. (경계) Docker의 기본 capability 목록이 거부 목록이 아니라 허용 목록인 것은 왜 중요한가? `--privileged`는 capability 말고 무엇을 더 푸는가?
5. (예측) no_new_privs를 켠 프로세스가 setuid-root 프로그램을 실행하면 그 프로그램의 `Uid` 줄은 어떻게 되나? 이 비트가 막지 못하는 것은 무엇인가?
6. (왜) capability를 이미 덜어 냈는데 seccomp 프로필을 또 두는 까닭은? 권한 없는 프로세스가 필터를 걸려면 no_new_privs가 먼저 켜져 있어야 하는 까닭은?
7. (연결) gVisor와 Kata · Firecracker는 runc와 견주어 호스트 커널에 닿는 것을 어떻게 바꾸나? 그 대가는 무엇이고, 어떤 워크로드에 그 대가를 낼 만한가?
8. (경계) 이미지 검사가 HIGH · CRITICAL 0건이라고 할 때 그 결과가 말해 주는 것과 말해 주지 않는 것을 갈라라.
9. (장애 진단) 기본 설정(capability 기본값 · seccomp 기본 프로필)으로 돌던 CI 러너 컨테이너가 침해된 뒤 호스트의 파일이 바뀌었다. 컨테이너 설정에서 `-v /var/run/docker.sock:/var/run/docker.sock`을 찾았다. 굳힌 설정이 왜 소용없었고, 무엇을 바꿔야 하나?
10. (장애 진단) 읽기 전용 루트 · capability 전부 빼기 · root가 아닌 사용자를 한꺼번에 켠 배포부터 앱이 뜨지 않는다. 로그에 `Read-only file system`, `Operation not permitted`, `Permission denied`가 섞여 있다. 문구마다 어느 층을 의심하고 어떻게 풀겠는가? 하지 말아야 할 해결은 무엇인가?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
