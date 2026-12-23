# shell/syntax/07 — 엄격 모드(set -euo pipefail) — 질문

## 질문

<!-- 질문 하나 = 번호 하나 = 한 줄. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) 옵션을 하나도 켜지 않은 스크립트에서 `cd 없는폴더` 뒤의 줄 · `echo "[$taget/]"`(`target` 의 오타) · `false | true` 뒤의 `$?` 는 각각 어떻게 되나? 같은 줄 앞에 `set -e` · `set -u` · `set -o pipefail` 을 하나씩 켜면 각각 무엇이 달라지나? `pipefail` 만 켠 셸은 `false | true` 에서 끝나는가, 끝나지 않는다면 끝내는 것은 어느 옵션의 몫인가?
2. (왜) ★ `set -e` 를 켠 스크립트에 `if false; then :; fi` · `while false; do :; done` · `false || echo A` · `false && echo B` · `! true` · `false | true` · `true && false` 를 이 차례로 한 줄씩 적고 줄마다 뒤에 `echo` 를 두었다. 셸은 몇 번째 줄에서 끝나는가? `false && echo B` 는 줄의 종료 상태가 1 인데 왜 지나가고 `true && false` 는 왜 끝나는가? 표준이 이 자리들에서 `-e` 를 무시하게 한 까닭을 "종료 상태를 누가 쓰는가"로 말하라.
3. (예측) ★ `set -e` 아래에서 `start() { false; echo "돈다"; }` 를 `start || echo "실패"` 로 부르면 무엇이 찍히고 `실패` 는 찍히는가? `if start; then echo 성공; fi` 는? 몸통 첫 줄에 `set -e` 를 다시 적은 함수를 `again && echo ok` 로 부르면? 같은 `start` 를 조건 없이 한 줄로 부르면 어떻게 되나? 표준은 함수 안의 `set -e` 에 대해 무엇이라고 적는가?
4. (경계) `set -e` 아래의 네 줄 `echo "[$(false)]"` · 함수 안의 `local v=$(false)` · `out=$(false; echo 뒤)` · `y=$(false)` 가운데 셸을 끝내는 줄은 bash(기본 모드)에서 어느 것이고 dash 에서 어느 것인가? 셋째 줄에서 두 셸이 갈리는 까닭은 무엇이고, bash 를 dash 처럼 돌게 하는 옵션은 무엇인가? `local v=$(cmd)` 의 실패가 드러나게 하려면 어떻게 적나?
5. (예측) `set -o pipefail` 뒤에 `false | true` · `( exit 3 ) | ( exit 5 ) | true` · `( exit 3 ) | true | true` · `true | true` 의 `$?` 는 각각 얼마인가? `printf 'ok\n' | grep ERROR | wc -l` 은 무엇을 찍고 `$?` 는 얼마인가? `yes | head -n 1` 의 `$?` 는 얼마이고 왜 그런가? 같은 스크립트를 이 PC의 `sh`(dash 0.5.12)로 돌리면 어떻게 되고, 그 까닭을 표준의 판으로 말하라.
6. (경계) `set -u` 를 켜고 인자 없이 돌린 스크립트에서 ① 빈 값을 가진 `$empty` ② `"$@"` 와 `$*` ③ `${missing:-기본}` 과 `${missing-}` ④ `$1` ⑤ 오타 `$nmae` 가운데 스크립트(또는 그 줄을 돌린 서브셸)를 끝내는 것은 어느 것인가? `$@` 가 빠진 까닭은 무엇인가? `-u` 로 끝나는 것은 `-e` 가 꺼져 있어도 일어나는가? 인자가 없는지 검사하는 `[ -z "$1" ]` 은 `-u` 아래에서 어떻게 되고 어떻게 고치나?
7. (왜) ★ `ERROR` 가 없는 파일에 `set -e` 아래에서 `n=$(grep -c ERROR log)` 를 하면 어떻게 되고 왜 그런가? 고치는 두 꼴은 무엇이고 둘이 `-e` 를 피하는 원리는 무엇인가? `note() { [ -n "${V-}" ] && echo 자세히; }` 를 `V` 없이 부르면 스크립트가 끝나는데, 같은 줄 `[ -n "${V-}" ] && echo 자세히` 를 함수 밖에 적으면 지나가는 까닭은 무엇인가? `cmd; rc=$?` 는 `-e` 아래에서 왜 쓸 수 없고 어떻게 적나?
8. (연결) `set -eu` 를 켠 스크립트가 괄호 서브셸에서 `$-` 를 찍으면 `e` 와 `u` 가 들어 있는가? `false` 한 줄과 `echo` 한 줄이 든 `child.sh` 를 그 스크립트가 `sh child.sh` 로 부르면 `child.sh` 는 `false` 에서 끝나는가? `sh -e child.sh` 로 부르면 `child.sh` 와 부른 스크립트는 각각 어떻게 되나? 첫 줄이 `#!/bin/bash -e` 인 파일을 `./파일` 로 돌릴 때와 `bash 파일` 로 돌릴 때는 왜 다른가?
9. (경계) 다음 다섯을 「POSIX 보장」 / 「구현(셸)」 / 「이 PC의 관찰」로 나눠라 — ① `if` 의 조건에서 실패한 명령은 `set -e` 가 켜져 있어도 셸을 끝내지 않는다 ② bash 의 기본 모드에서는 `set -e` 아래에서 `out=$(false; echo 뒤)` 다음 줄이 돈다 ③ dash 0.5.12 가 `set -o pipefail` 을 `Illegal option` 으로 거절한다 ④ `"$@"` 는 인자가 없어도 `set -u` 에 걸리지 않는다 ⑤ 첫 줄이 `#!/usr/bin/env bash -e` 인 파일이 `'bash -e': No such file or directory` 로 끝난다.

## 실행 환경

★ **이 주제의 예측은 「이 줄에서 셸이 끝나는가」다.** 줄마다 "이 명령의 종료 상태를 누가 묻고 있는가 · 이 줄의 종료 상태는 누구의 것인가"를 먼저 정하고 답한다.

정리 글의 출력은 bash 5.2.21 과 dash 0.5.12(Ubuntu 24.04)에서 `LC_ALL=C` 로 돌린 것이다. 셸을 밝히지 않은 질문은 bash · dash 에서 같은 답이다. `pipefail` 을 켜는 대목(1번 · 5번)만 bash 의 답이다. 스크립트 안의 `sh` 는 dash 다.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
