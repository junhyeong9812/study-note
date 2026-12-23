# 로드맵의 새 주제 — shell 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 01-command-lookup-path-and-builtins — 명령 찾기 · PATH · 내장 명령 (2026-12-23)

### 범위

- 단순 명령의 이름으로 셸이 무엇을 실행하는가: 이름의 다섯 종류(`type` · `command -v`), 찾는 차례(함수 → 내장 명령 → PATH · 표준의 특수 내장 명령과 intrinsic 유틸리티), `cd` 가 내장이어야 하는 까닭, PATH 의 차례와 슬래시 규칙 · 126 / 127, 찾은 자리의 기억(`hash`), PATH 의 빈 항목.
- 문법(언어) 쪽만 맡았다. 찾은 파일을 실행하는 일(fork · exec)은 `cs/os/05` 를 가리켰다. 종료 상태 전체 · 인용과 확장 · 매개변수 확장 · `#!` 줄은 뒤 주제의 몫이라 한 줄씩만 두었다.
- 갈래의 첫 주제라 `languages/shell/syntax/README.md` 를 함께 만들었다(주제 목록에는 쓰인 01번 줄만 — 뒤 주제는 쓰는 워커가 줄을 더한다).
- 파일: `1-question.md`(9문항) · `2-summary.md`(419줄) · `3-answer.md` · `4-study.md`(절 8개 + 새 질문 하나 + 통합) · `metadata.md`.

### 꼴에서 정한 것

- 정리 글 · 정답 글의 절 골격은 `languages/go/syntax` 를 따랐다(세 층 · 이 판 · 동작 방식 `(N)` · 문법 · 어디서 틀리나 · 구현 대 보장 · 실행 환경). 세 층의 이름은 「POSIX 보장 / 구현(셸) / 이 PC의 관찰」로 두었다.
- **질문 글은 go 갈래의 `### N.` 머리 꼴이 아니라 `## 질문` 아래 번호 한 줄 꼴(`1. (유형) …`)로 썼다.** 단계 학습의 검사(`study_errors`)와 사이트의 퀴즈가 질문 번호를 이 꼴의 줄에서 읽기 때문이다 — go 꼴로 쓰면 `Q<번호>` 가 하나도 잡히지 않는다. 갈래 README 에 이 규칙을 적었다.
- 분량은 이 작업의 기준(정리 글 300 ~ 450줄)을 따랐다. go 갈래의 정리 글(700줄대)보다 짧다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 `command -v` · 내장 명령 · builtin · `hash -r` · `$PATH` · `execvp` · `ENOEXEC` 를 찾았다. 명령 찾기를 설명한 글은 없었다.
- `cs/os/05-fork-exec-wait` 가 "`execvp` 는 PATH 를 따라 찾는 libc 기능"을 한 줄로 적는다. 다시 설명하지 않고 가리켰고, 셸은 그 길이 아니라 스스로 찾은 뒤 `execve` 를 한 번 부른다는 것만 이 PC의 `strace` 로 보였다.
- `issue/shell/exit-status-semantics` 는 명령을 여럿 이은 줄의 종료 상태를 다룬다(126 · 127 은 없다). 126 · 127 은 이 글에 두 줄로 두고 03번 주제로 넘겼다.
- `cs/engineering-practice/08` 의 `executable file not found in $PATH` 는 컨테이너 런타임의 문구라 겹치지 않는다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(The Open Group Base Specifications Issue 8) XCU 2장 Shell Command Language — 2.9.1.4 Command Search and Execution(1a ~ 1e · 기억하기 · 127) · 2.9.1.6(126 · ENOEXEC) · 2.8.2 Exit Status · 2.15 Special Built-In Utilities(15개 · 두 가지 차이) · 2.3.1 Alias Substitution. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- 같은 표준 XCU 1장 — 1.6 Built-In Utilities · 1.7 Intrinsic Utilities(16개). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap01.html>
- 같은 표준 XBD 8.3 — `PATH`(앞에서부터 · 길이 0인 항목). <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html>
- 유틸리티 `command`(`-v` 의 출력 꼴 · 종료 상태 · 별칭) · `hash`(`-r` · 내장이어야 하는 까닭 · 변경 기록) · `type`(XSI · unspecified format) · 유틸리티 색인(`which` 가 없음 — `which.html` 은 404). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/command.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/hash.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/type.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/idx/utilities.html>
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — 3.7.2 Command Search and Execution · Bash POSIX Mode 의 세 줄(특수 내장 명령이 함수보다 먼저 · 함수 이름 제한 · 기억한 명령이 없어지면 다시 찾기) · `checkhash`. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man bash`(GNU Bash 5.2 · 2022 September 19) — COMMAND EXECUTION · `PATH` · `hash` · `type` · `command` · `builtin` · `enable` · `checkhash`. 돌린 판(5.2.21)의 문장은 여기서 확인했다.
- 이 PC의 `man dash`(0.5.12) — Search and Execution · Path Search.
- 받아 두었으나 글의 근거로 쓰지 않은 것: POSIX `exec` 함수 쪽.

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · 리눅스 7.0.0 · `LC_ALL=C`. 스크립트마다 bash · dash · `bash --posix` 세 가지로 돌렸다.
- 돌린 것: 이름의 종류(`e1`) · 함수 / 내장 / 파일의 차례(`e2`) · 특수 내장 명령 이름의 함수(`e3`) · PATH 의 차례와 권한 · 126 / 127(`e4`) · `hash` 의 기억과 `hash -r` · 지워진 자리(`e5`) · PATH 대입(`e5b`) · `cd` 와 자식(`e6`) · 빈 항목(`e7`) · `type -a` · `enable -n`(`e8`) · `getconf PATH` · `command -p`(`e9`) · PATH 가 틀려도 도는 내장(`e10`) · `strace` 로 본 찾기(`newfstatat` 세 번) · `env -i` 의 기본 PATH · `type` 의 `hashed` 표시 · 단계 학습의 바꾼 질문에 적은 답 셋(`exit` 함수 · 함수에 대한 `command -v` · 맨 뒤 빈 항목).
- 출력에서 바꾼 것은 작업 폴더의 절대 경로를 `/work` 로 적은 것 하나다.
- 돌리지 않은 것: `command_not_found_handle`(매뉴얼의 문장만) · cron 에서의 PATH(이 PC의 cron 을 건드리지 않았다 — `env -i` 로 "환경에 PATH 가 없을 때"만 보았다) · zsh · ksh · busybox sh.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/os/05-fork-exec-wait/2-summary.md` 의 "`execvp` · `execlp` 는 PATH 를 따라 파일을 찾는 libc 기능이다" 줄 아래 또는 「관련 주제·근거」 — "셸이 이름으로 무엇을 실행할지 고르는 차례는 `languages/shell/syntax/01-command-lookup-path-and-builtins`".
- `issue/shell/README.md` 의 카드 목록 위 — "바탕 주제: `languages/shell/syntax/`".
- `languages/README.md` 의 「축 ② 문법·API」 대상 언어 줄 — 셸 갈래(`shell/syntax/`)를 더한다(지금은 "대상 언어 11개"로 적혀 있다).

### 확인하지 못한 것

- bash 의 기본 모드가 표준과 다른 두 자리(함수가 특수 내장 명령을 가림 · 기억한 자리가 없어져도 다시 찾지 않음)는 5.2.21 에서 본 것이다. 웹 매뉴얼(5.3)의 POSIX 모드 목록에 같은 문장이 있어 5.3 도 같다고 읽었지만 5.3 을 돌려 보지는 않았다.
- "PATH 에 권한 없는 파일만 있을 때 dash 는 127" 은 실행 결과다. dash 의 매뉴얼이나 소스에서 그 까닭을 확인하지 않았고, 글에는 "표준의 읽기가 갈린다"로만 적었다.
- 질문 글의 꼴(번호 한 줄)은 지금의 검사기와 퀴즈가 읽는 꼴에 맞춘 것이다. 언어 주제를 퀴즈가 받게 하는 일이 다른 꼴을 정하면 다시 맞춰야 한다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재는 따로 대조했다. 검사기를 이 폴더에 직접 걸면 `cs/` 전용 규칙(7절 골격 · 제목의 경로)에서만 걸린다 — go 갈래의 기존 주제와 같다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실 문장 86개를 대조했다. POSIX.1-2024 의 XCU 1.6 · 1.7 · 2.8.2 · 2.9.1.4 · 2.9.1.6 · 2.15 · XBD 8.3 · `command` · `hash` · `type` · 유틸리티 색인과 Bash Reference Manual(5.3)은 원문을 새로 받았고, 이 PC의 `man bash` · `man dash` 를 다시 읽었다. 실험 `e1` ~ `e10` · `strace` · `env -i` · `type` 의 `hashed` · 바꾼 질문의 답 둘(함수에 대한 `command -v` · `exit` 함수)을 bash · dash · `bash --posix` 로 다시 돌려 글의 출력과 같음을 보았다. 고친 것은 넷이다. (1) `command -v` 의 출력 꼴 — 표준은 "내장 명령은 이름"이 아니라 PATH 찾기와 무관한 내장 명령 · 특수 내장 명령 · 함수 · 예약어를 이름으로, PATH 찾기에 묶인 보통 내장 명령은 절대 경로로 쓰라고 한다(정리 글 (1)절 · 정답 8번). (2) "셸 상태와 무관한 내장 명령" 목록에서 `kill` 을 뺐다 — 표준이 intrinsic 으로 정한 이름이고 작업 번호(`%1`)를 다룬다. (3) 정답 7번의 "`/usr/bin` 에 없는 이름" 을 "`/usr/bin` · `/bin` 에 없는 이름" 으로. (4) 소스 `e1` · `e2` · `e3` 의 첫 줄 주석이 빠져 오류 문구의 줄 번호(`line 3` · `line 2`)와 맞지 않아 주석을 되살렸다. 남은 약한 곳 — 권한 없는 파일만 있을 때 dash 가 127 을 내는 까닭과 "표준의 읽기가 갈린다"는 풀이는 실행 결과에 기댄 해석이다. `PATH=… name` 의 앞붙임 대입이 그 이름의 찾기에 쓰이는지는 표준이 따로 적지 않아 대조하지 않았다. 글 검사 넷 가운데 `scripts/sync/tests` 의 한 시험(`연결이 안 되면 열 번 뒤 실패`)이 이 작업 트리에서 실패했는데, 이 브랜치는 `scripts/` 를 바꾸지 않았다.

## 02-quoting-and-expansion-order — 인용과 확장의 차례 (2026-12-23)

### 범위

- 친 낱말이 명령 이름과 인자가 되기까지: 인용 세 가지(백슬래시 · 작은따옴표 · 큰따옴표)와 `$'…'`, 확장의 차례(중괄호 → 물결표 · 변수 · 명령 치환 · 산술 → 낱말 나누기 → 경로 이름 확장 → 인용 지우기), 낱말 나누기의 대상과 빈 결과, `IFS`, 맞는 것이 없는 패턴, 값 속의 따옴표, `"$@"` 와 `"$*"`, 나누지 않는 자리(대입 · `case`).
- 제안의 "확장의 일곱 단계"는 bash 매뉴얼의 "seven kinds of expansion"(중괄호 · 물결표 · 매개변수 · 명령 치환 · 산술 · 낱말 나누기 · 경로 이름)으로 읽었다. 표준의 차례는 네 단계이고 중괄호 확장은 표준이 허락만 한다 — 글에 두 층을 나눠 적었다.
- `${var:-기본}` 꼴과 배열은 05번, `[[ … ]]` 안의 규칙은 03번, 프로세스 치환과 heredoc 은 이 글에서 다루지 않았다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 새 질문 하나 + 통합) · `metadata.md`. 꼴은 01번 주제와 갈래 README 의 규칙을 따랐다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 word splitting · 낱말 나누기 · `IFS` · 중괄호 확장 · 글로브 · pathname expansion 을 찾았다. 규칙을 차례로 설명한 글은 없었다(`cs/reliability/44` 의 `while IFS= read -r` 은 쓰임 한 줄이다).
- `issue/shell/quoting-expansion-layers` 가 사고 사례로 같은 영역을 다룬다 — 중첩 인용과 `bash -c`, dotenv 를 `source`, 인용 없는 변수의 나누기(변형 C), `*` 가 0글자에 맞는 것, heredoc 의 조기 종료, 명령 치환이 끝 줄바꿈을 지우는 것. 이 글은 규칙만 쓰고 사례는 카드를 가리켰다. heredoc · dotenv · `*` 의 0글자 · 끝 줄바꿈으로 출력의 꼴을 검사하는 법은 다시 쓰지 않았다. `bash -c` 로 셸을 두 번 지나는 경우는 「더 들어가면」에 실행 결과 한 줄만 두었다.
- 01번 주제가 정의한 세 층 · `PATH` · 내장 명령은 다시 정의하지 않고 가리켰다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.1 의 처리 차례 · 2.2 Quoting(2.2.1 ~ 2.2.4) · 2.5.2 Special Parameters(`@` · `*`) · 2.5.3 Shell Variables(`IFS`) · 2.6 Word Expansions(차례 · 중괄호 꼴의 허락) · 2.6.1 Tilde · 2.6.3 Command Substitution · 2.6.5 Field Splitting · 2.6.6 · 2.6.7 Quote Removal · 2.9.1.1(대입의 확장) · 2.9.4.3(`case`) · 2.14.2 · 2.14.3(파일 이름 패턴). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- POSIX.1-2017(Issue 7 · 2018 edition) XCU 2.2 — 인용이 셋이던 문장("the escape character, single-quotes, and double-quotes")과 dollar-single-quotes 가 없음을 확인. <https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html>
- Bash Reference Manual(Edition 5.3) — 3.5 Shell Expansions(차례) · Bash POSIX Mode 의 물결표 줄. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — QUOTING("three quoting mechanisms" · 큰따옴표 안의 백슬래시) · EXPANSION("seven kinds") · Word Splitting · Pathname Expansion(`nullglob` · `failglob`) · Quote Removal · SIMPLE COMMAND EXPANSION.
- 이 PC의 `man dash`(0.5.12) — Quoting(세 가지 · `$'…'` 의 설명이 없음).
- 받으려 했으나 열지 못한 것: POSIX.1-2024 의 XRAT(근거 권) 셸 장 — 추측한 주소가 404 였다. 글의 근거로 쓰지 않았다.

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · `LC_ALL=C`. 스크립트마다 빈 폴더를 새로 만들고 bash · dash · `bash --posix` 로 돌렸다(`e9` 는 bash · dash, `e10` 은 bash 만).
- 돌린 것: 인용 세 가지(`e1`) · `$'…'`(`e1b`) · 확장의 차례(`e2`) · 낱말 나누기와 빈 결과(`e3`) · `IFS`(`e3b`) · 경로 이름 확장(`e4`) · 값 속의 따옴표(`e5`) · `"$@"` · `"$*"`(`e6`) · 대입 · `case`(`e7`) · 명령 치환(`e8`) · 빈 변수와 `[`(`e9`) · `nullglob` · `failglob`(`e10`) · 대입의 물결표(`e11`) · `bash -c` 의 두 층(`e12`) · `eval`(`e13`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`cd $d` · `find -name *.txt` 가 받는 인자 · `{1..$count}` · `--user=$name` · `/a::/b` · `rm *.tmp` · `"$@"` 와 `$*` 로 넘기기 · `h=*.txt`).
- 정리 글과 정답 글의 소스 · 출력은 스크립트 파일과 실행 결과를 기계로 끼워 넣었다(손으로 옮겨 적지 않았다).
- 돌리지 않은 것: zsh · ksh · busybox sh · bash 5.3 · dash 의 더 새 판(`$'…'` 를 읽는 판이 있는지 확인하지 않았다) · `LC_ALL=C` 가 아닌 로캘에서의 파일 이름 차례.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `issue/shell/quoting-expansion-layers/2-summary.md` 의 「핵심 문장」 아래 — "규칙의 차례와 층: `languages/shell/syntax/02-quoting-and-expansion-order`".
- `issue/shell/quoting-expansion-layers/3-answer.md` 의 3번 답(word-split) 아래 풀이 줄 — 같은 주제로.
- `languages/shell/syntax/01-command-lookup-path-and-builtins/2-summary.md` 의 들머리 "02번 주제(인용과 확장의 차례)" 에 폴더 링크(지금은 목록만 가리킨다).

### 확인하지 못한 것

- "변수의 값에 든 `$HOME` 은 다시 확장되지 않는다"의 표준 문장은 명령 치환에 대한 것(2.6.3)만 찾아 인용했다. 매개변수 확장에 대한 같은 문장은 찾지 못했고 글에는 "이 PC의 세 셸에서 같았다"로 적었다.
- dash 가 `$'…'` 를 읽지 않는 것은 0.5.12 에서 본 것이다. 그 뒤 판은 확인하지 않았다.
- 표준의 나누기 알고리즘 가운데 로캘에 따른 빈칸 글자 · 여러 바이트 글자의 다룸은 글에 싣지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용과 받은 원문의 글자 대조(매뉴얼의 줄 나눔 붙임표 한 곳은 눈으로 확인)는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 204줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 와 Issue 7 의 XCU 2장 · Bash Reference Manual(5.3)은 원문을 새로 받았고 이 PC의 `man bash` · `man dash` 를 다시 읽었다. 영문 인용은 모두 원문과 글자가 같았다. 글에 실린 스크립트를 글에서 뽑아 적힌 셸마다 다시 돌려 출력이 같음을 보았고, 소스를 싣지 않은 `e8` · `e11` ~ `e13` 과 바꾼 질문의 답은 같은 내용의 명령을 새로 써서 확인했다. 정리 글에서 고친 것은 일곱이다. (1) 백슬래시의 예외(줄바꿈)가 인용에서 잘려 있어 더했다. (2) "빈 값은 인자 0개"를 빈 결과뿐인 낱말로 좁혔다(`x$e` 는 남는다 — 정답 4번 · 단계 학습도). (3) "인자 여럿을 문자열 변수에 담아 넘길 수 없다"를 빈칸이 든 인자로 좁혔다(`ls -l` 은 된다). (4) 낱말의 수가 "달라지지 않음"이라던 표의 줄을 나누기까지로 좁혔다. (5) `args` 가 찍지 않은 출력도 있어 그 설명을 고쳤다. (6) `"$@"` 말고 bash 의 `"${name[@]}"` 도 예외임을 더했다. (7) 돌린 셸(`e9` · `e10`)과 `LC_ALL=C` 의 범위를 실제에 맞췄다. 단계 학습에서는 셋째 칸이 남긴 걸음을 둘째 칸이 미리 주던 힌트 넷(Q1 · Q2 · Q6 · Q9)과 `find` 가 받는 인자에서 빠진 `.` 을 고쳤다. 남은 약한 곳 — 매개변수 확장의 결과를 다시 확장하지 않는다는 문장은 실행 결과에 기댄다. `e8` · `e11` ~ `e13` 은 글에 소스가 없어 읽는 사람이 그대로 다시 돌릴 수 없다.
