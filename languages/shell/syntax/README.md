# 셸 — 문법 주제 목록

## 이 언어에서 무엇을 자르는 축

셸은 명령 줄을 읽어 다른 프로그램을 실행하는 언어다. 문법 규칙의 수는 적고, **같은 줄이 셸마다 · 모드마다 다르게 도는 자리**가 많다.
그래서 이 목록은 세 축으로 자른다.

1. **줄이 명령이 되기까지** — 이름으로 무엇을 찾는가, 낱말이 어떻게 나뉘고 바뀌는가.
2. **명령이 남기는 것** — 종료 상태 · 파일 기술자 · 환경. 스크립트의 흐름은 전부 이 셋으로 이어진다.
3. **표준과 구현의 틈** — POSIX `sh` 가 정한 것과 bash · dash 가 하는 것. 층을 밝히지 않은 사실은 쓰지 않는다.

여기는 **문법(언어)** 만 다룬다. 셸이 커널에 시키는 일(fork · exec · 파이프 · 시그널)은 [`cs/os`](../../../cs/os/) 쪽이고,
셸에서 겪은 사고 카드는 [`issue/shell`](../../../issue/shell/) 에 있다.

## 주제 목록

주제는 쓰인 차례로 줄이 더해진다.

| # | 주제 | 분류 | 무엇을 인출하게 되나 | 선행 | 기존 주제 | 우선 |
|---|------|------|----------------------|------|-----------|------|
| 01 | [명령 찾기 · PATH · 내장 명령](01-command-lookup-path-and-builtins/) | 문법 | 같은 이름이 함수 · 내장 명령 · 파일에 다 있을 때 무엇이 실행되는지 차례로 설명하고, PATH 를 고쳤는데 옛 것이 도는 까닭(`hash`)을 진단할 수 있다 | — | [`../../../cs/os/05-fork-exec-wait/`](../../../cs/os/05-fork-exec-wait/) — 찾은 파일을 실행하는 쪽(fork · exec)은 거기, 여기는 무엇을 실행할지 고르는 데까지 | S |
| 02 | [인용과 확장의 차례](02-quoting-and-expansion-order/) | 문법 | 낱말 하나가 인자가 되기까지의 차례(중괄호 → 물결표 · 변수 · 명령 치환 · 산술 → 낱말 나누기 → 경로 이름 확장 → 인용 지우기)를 적고, `$f` 와 `"$f"` 의 인자 수가 다른 까닭과 값 속의 `~` · 따옴표가 글자로 남는 까닭을 설명할 수 있다 | 01 | [`../../../issue/shell/quoting-expansion-layers/`](../../../issue/shell/quoting-expansion-layers/) — 이 규칙에서 난 사고(중첩 인용 · dotenv · heredoc)는 거기, 여기는 규칙 자체 | S |
| 03 | [종료 상태와 조건](03-exit-status-and-conditionals/) | 문법 | 명령이 남기는 종료 상태가 `$?` 에 누구의 것으로 남는지(파이프라인 · 대입 · `local`)를 말하고, `A && B \|\| C` 가 `if` 와 다른 까닭과 `[ -n $x ]` 가 빈 값에 참인 까닭을 `[` 의 인자 수로 설명하며, `[` · `[[` · `((` 가운데 어느 것이 표준이고 `sh` 에서 도는지 가를 수 있다 | 01 · 02 | [`../../../issue/shell/exit-status-semantics/`](../../../issue/shell/exit-status-semantics/) — 종료 상태가 사라지거나 다르게 읽힌 사고는 거기, 여기는 규칙 자체. 종료 상태가 8비트이고 128 + N 이 셸의 관례인 까닭은 [`../../../cs/os/05-fork-exec-wait/`](../../../cs/os/05-fork-exec-wait/) | S |
| 04 | [파이프 · 리디렉션 · 파일 기술자](04-pipes-redirection-and-file-descriptors/) | 문법 | `cmd > f 2>&1` 과 `cmd 2>&1 > f` 가 다른 까닭을 "왼쪽부터 하나씩 · 그때 1번이 가리키던 곳을 베낀다"로 설명하고, `sort f > f` 가 파일을 비우는 까닭과 `cmd 2>&1 \| …` 가 오류까지 보내는 까닭(파이프가 리디렉션보다 먼저)을 말하며, `&>` · `\|&` · `<<<` · `<(…)` 가운데 어느 것이 `sh` 에서 돌지 않는지 가를 수 있다 | 02 · 03 | [`../../../cs/os/21-files-and-descriptors/`](../../../cs/os/21-files-and-descriptors/) — 파일 기술자 표 · 열린 파일 기록 · 복제가 위치를 함께 쓰는 까닭은 거기, 여기는 셸의 문법. 파이프의 커널 쪽과 SIGPIPE 는 [`../../../cs/os/30-ipc/`](../../../cs/os/30-ipc/), 닫힌 파이프의 사고는 [`../../../issue/shell/closed-pipe-sigpipe/`](../../../issue/shell/closed-pipe-sigpipe/) | S |
| 05 | [변수 · 배열 · 매개변수 확장](05-variables-arrays-and-parameter-expansion/) | 문법 | 변수의 세 상태(없음 · 빈 값 · 값 있음)를 가려 `${x:-w}` 와 `${x-w}` 의 차이를 콜론으로 설명하고, `${p##*/}` · `${f%.*}` 가 무엇을 떼는지를 "앞 · 뒤, 짧게 · 길게"로 말하며, 문자열에 담은 인자 목록이 깨지는 자리를 배열과 `"${arr[@]}"` 로 고치고, 기본값 · 떼기까지가 표준이고 부분 문자열 · 바꾸기 · 배열은 bash 임을 구분할 수 있다 | 02 | [`../02-quoting-and-expansion-order/`](../02-quoting-and-expansion-order/) — 꺼낸 값이 나뉘는 규칙과 `"$@"` 는 거기, 여기는 값을 넣고 고쳐 꺼내는 문법. 변수가 함수와 자식 프로세스에서 보이는 범위(`local` · `export`)는 06번 | S |
| 06 | [함수 · 서브셸 · 범위](06-functions-subshells-and-scope/) | 문법 | 줄마다 "지금의 셸 · 서브셸 · 자식 프로세스" 가운데 어디서 도는지를 가려, 함수 안의 대입과 `cd` 가 남는 까닭과 `( )` · `$( )` · 파이프 뒤 · `&` 에서 바꾼 것이 사라지는 까닭을 말하고, `local` 이 부른 차례로 보이는 동적 범위이며 표준에 없음을 밝히고, 서브셸에는 보이는 변수가 `sh -c` 에는 `export` 해야 보이는 까닭과 설정 파일을 실행하지 않고 `.` 으로 읽는 까닭을 설명할 수 있다 | 04 · 05 | [`../../../cs/os/05-fork-exec-wait/`](../../../cs/os/05-fork-exec-wait/) — 자식 프로세스를 만들고 환경을 건네는 커널 쪽은 거기, 여기는 무엇이 건네지고 무엇이 남는지의 문법. 파이프 뒤의 `while` 은 [`04-pipes-redirection-and-file-descriptors/`](04-pipes-redirection-and-file-descriptors/), 서브셸의 `trap` 과 `&` 로 띄운 작업은 08번 | S |
| 07 | [엄격 모드(set -euo pipefail)](07-strict-mode-errexit-pipefail-nounset/) | 문법 | `set -e` 를 켰는데도 실패한 명령 뒤의 줄이 도는 자리(`if` · `while` 의 조건, `&&` · `\|\|` 의 마지막이 아닌 명령, `!`, 그 자리에서 부른 함수의 몸통 전체)를 "종료 상태를 누가 묻고 있는가"로 설명하고, `local v=$(cmd)` 와 인자 속의 치환이 실패를 가리는 까닭과 bash 기본 모드가 치환 안에서 `-e` 를 끄는 것을 말하며, `pipefail` 이 바꾸는 수(0 이 아닌 맨 오른쪽)와 이 옵션이 POSIX.1-2024 에 새로 들어와 `sh` 에 따라 거절됨을 밝히고, `set -u` 가 없는 변수만 잡고 `$@` 는 빼는 것 · `grep` 의 1 처럼 실패가 아닌 수를 `if` 나 `\|\| true` 로 받는 것을 구분할 수 있다 | 03 · 04 · 05 · 06 | [`../../../issue/shell/errexit-ignored-in-condition/`](../../../issue/shell/errexit-ignored-in-condition/) — 조건 자리에서 부른 함수가 실패를 성공으로 바꾼 사고와 고친 꼴은 거기, 여기는 규칙 자체. 종료 상태가 약속된 프로그램에서 `-e` 가 약속 밖의 수를 내는 사고는 [`../../../issue/shell/exit-status-semantics/`](../../../issue/shell/exit-status-semantics/), 닫힌 파이프의 141 은 [`../../../issue/shell/closed-pipe-sigpipe/`](../../../issue/shell/closed-pipe-sigpipe/). 끝나는 길의 뒷정리(`trap … EXIT`)는 08번 | S |
| 08 | [시그널 · trap · 뒷정리](08-signals-trap-and-cleanup/) | 문법 | 스크립트가 끝나는 길(끝줄 · `exit` · `set -e` · 시그널)마다 `trap … EXIT` 가 도는지를 가려, 시그널로 끝날 때 bash 는 돌고 dash 는 돌지 않는 까닭(표준의 "may occur")과 `trap 'exit 143' TERM` 으로 같게 만드는 법을 말하고, `exit` 없는 시그널 트랩 뒤에 스크립트가 계속 도는 것 · 트랩이 앞에서 도는 명령이 끝난 뒤에 돌고 `wait` 중에는 곧바로 도는 것을 예측하며, `&` 줄과 인자 없는 `wait` 가 0 이라 `wait PID` 로 하나씩 받아야 하는 까닭과, 서브셸 · 자식 프로세스에 명령을 건 트랩은 가지 않고 무시만 가는 것 · 스크립트가 끝나도 띄운 작업이 남는 것을 설명할 수 있다 | 03 · 06 · 07 | [`../../../cs/os/06-signals/`](../../../cs/os/06-signals/) — 시그널의 전달 · 처리 방식 셋 · fork · exec 때 남는 것은 거기, 여기는 셸의 문법(`trap` · `wait` · `kill`). `trap '' PIPE` 를 서브셸 안에만 건 사고는 [`../../../issue/shell/closed-pipe-sigpipe/`](../../../issue/shell/closed-pipe-sigpipe/), `mktemp -d` 사본과 그것을 지우는 뒷정리의 경로 가드는 [`../../../issue/shell/script-modified-while-running/`](../../../issue/shell/script-modified-while-running/). `sh` 와 bash 의 차이를 미리 잡는 검사는 10번 | S |
| 09 | [글 도구(grep · sed · awk · xargs)](09-text-tools-grep-sed-awk-xargs/) | 문법 | `grep 'a+'` 와 `grep -E 'a+'` 가 다른 줄을 고르는 까닭을 정규식의 두 문법(BRE · ERE)으로 설명하고 `\+` 가 구현에 달렸음을 밝히며, `sed` 가 모든 줄을 찍고 `s` 가 첫 번째만 바꾸는 것 · `sed -i` 가 새 파일로 바꿔 놓아 링크가 끊기고 표준에 없다는 것을 말하고, awk 의 기본 구분자가 빈칸의 덩어리인 것과 셸의 값을 `-v` 로 건네는 까닭을 설명하며, `xargs` 가 입력을 빈칸 · 줄바꿈에서 자르고 따옴표를 읽어 이름이 깨지는 자리를 `-print0` 과 `-0` 으로 고치고, 인자의 한계가 exec 에 있어 `xargs` 가 명령을 여러 번 돌리는 것과 그 때문에 `wc -l` 의 `total` 이 나뉘는 것 · 빈 입력에도 한 번 도는 것(`-r`)을 예측할 수 있다 | 02 · 03 · 04 · 07 | [`../../../issue/shell/argument-size-limit/`](../../../issue/shell/argument-size-limit/) — 자라는 데이터를 인자 하나로 넘기다 한계에 걸린 사고와 고친 꼴은 거기, 여기는 도구의 규칙과 `xargs` 가 나눠 돌리는 것. 인자를 받아 프로그램을 실행하는 커널 쪽은 [`../../../cs/os/05-fork-exec-wait/`](../../../cs/os/05-fork-exec-wait/), `grep` 의 종료 상태 1 을 받는 법은 [`07-strict-mode-errexit-pipefail-nounset/`](07-strict-mode-errexit-pipefail-nounset/). 표준에 없는 옵션을 미리 잡는 검사는 10번 | S |

## 이 갈래의 파일 꼴

- 주제 폴더는 `NN-<주제>/` 이고 `1-question.md` · `2-summary.md` · `3-answer.md` · `4-study.md` · `metadata.md` 를 둔다. 정리 글의 절 골격은 [`../../go/syntax/`](../../go/syntax/) 의 것을 따른다(세 층 · 이 판 · 동작 방식 · 문법 · 어디서 틀리나 · 구현 대 보장 …).
- 질문 글은 `## 질문` 아래 **번호 한 줄에 질문 하나**(`1. (유형) …`)로 적는다. 단계 학습(`4-study.md`)이 질문을 `Q<번호>` 로 가리키는데, 그 번호를 이 꼴의 줄에서 읽기 때문이다. 정답 글은 `### N. …` 머리로 번호를 맞춘다.
- 출력은 실제로 돌려 받은 것만 싣고, 셸의 이름과 판을 「이 판」 절에 적는다.
