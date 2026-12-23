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

## 03-exit-status-and-conditionals — 종료 상태와 조건 (2026-12-23)

### 범위

- 명령이 남기는 종료 상태와 그것으로 길을 고르는 문법: 0 ~ 255 와 `$?`(바로 앞 명령의 것 · 8비트 · 셸이 만드는 126 / 127 / 128 보다 큰 값), 누구의 것이 남는가(파이프라인의 맨 오른쪽 · `!` · 명령 이름 없는 대입과 명령 치환 · `local` / `export` 가 가리는 것), `&&` · `||`(같은 우선순위 · 왼쪽부터 · `A && B || C` 는 `if` 가 아님), `if` · `while` 의 조건 자리(명령 목록 · 실행된 가지가 없으면 0), `[` / `test`(명령 · 인자 수의 규칙 · 글자 비교와 수 비교 · 인용 없는 `<` `>` 는 리디렉션), `[[ … ]]`(나누지 않음 · 오른쪽이 패턴 · `=~` · `-eq` 는 산술식 · 표준 밖), `(( … ))`(값이 0 이 아니면 종료 상태 0).
- `pipefail` 과 `set -e` 는 07번, 파이프와 리디렉션 자체는 04번, 이식성 전반은 10번의 몫이라 한 줄씩만 두고 넘겼다. `case` 는 02번 주제가 낱말 규칙을 적었고 이 글에서는 다루지 않았다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음 — 절 하나에 질문 하나가 맞아떨어졌다) · `metadata.md`. 꼴은 01 · 02번 주제와 갈래 README 의 규칙을 따랐다. 갈래 README 의 목록에 03번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 종료 상태 · 종료 코드 · exit status · `[[ ` · `128 +` · `WEXITSTATUS` · `PIPESTATUS` · `local` 을 찾았다. `&&` / `||` 의 우선순위, `[` 의 인자 수 규칙, `[[` 와 `[` 의 차이를 설명한 글은 없었다.
- `cs/os/05-fork-exec-wait` 가 종료 코드의 하위 8비트와 "128 + N 은 셸의 관례"를, `cs/os/06-signals` 가 128 + N 과 표준의 "128 보다 큰 값"을 적는다. 커널 쪽 까닭은 다시 쓰지 않고 가리켰고, 이 글에는 셸에서 본 값(44 · 143)과 `kill -l` 만 두었다.
- `issue/shell/exit-status-semantics` 가 사고 사례로 같은 영역을 다룬다(`| tail` 뒤의 `$?` · 그룹과 순차 명령 · `grep` 0건 · `$((09))` · 훅의 종료 코드 계약 · `PIPESTATUS`). 이 글은 규칙만 쓰고 사례는 카드를 가리켰다. `PIPESTATUS` · `iconv` · `head` 의 절단은 다시 쓰지 않았다.
- `issue/shell/errexit-ignored-in-condition`(조건 자리에서 `set -e` 가 꺼짐)은 07번 주제에 붙는 카드라 「관련 자료」에 한 줄로만 가리켰다.
- 01번 주제의 126 · 127, 02번 주제의 "빈 결과는 인자 0개"와 `[ $x = yes ]` 의 오류는 다시 설명하지 않고 절 번호로 가리켰다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.4 Reserved Words(`!` · `[[` 의 "unspecified") · 2.5.2(`?`) · 2.8.2 Exit Status for Commands · 2.9.1.3(명령 이름 없는 명령의 종료 상태) · 2.9.2 Pipelines(종료 상태의 표 · `!`) · 2.9.3 Lists(우선순위 · 예 두 줄 · AND / OR 목록) · 2.9.4.1(`((` 의 허락) · 2.9.4.4 ~ 2.9.4.6(`if` · `while` · `until`) · 2.9.5(함수의 종료 상태) · 특수 내장 명령 `exit` · `return`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- 같은 표준의 유틸리티 `test`(프라이머리 목록 · 인자 수의 알고리즘 · 종료 상태 · `-a` / `-o` / 괄호를 뺀 APPLICATION USAGE · `[[` 를 넣지 않은 RATIONALE) · `false`(1 ~ 125) · `true` · `kill`(`-l exit_status`). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/test.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/false.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/true.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/kill.html>
- POSIX.1-2017(Issue 7 · 2018 edition)의 `test` — `-a` · `-o` · 괄호가 `OB XSI` 표시로 남아 있던 것을 확인. <https://pubs.opengroup.org/onlinepubs/9699919799/utilities/test.html>
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — 절 번호(3.2.5.2 · 3.7.5 · 6.4)와 `[[` · 128+N 의 문장이 5.3 에도 있음을 확인. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — EXIT STATUS · `[[ expression ]]` · `((expression))` · CONDITIONAL EXPRESSIONS(`arg1 OP arg2`) · ARITHMETIC EVALUATION(없는 변수는 0) · `test` / `[` 내장 명령 · `local`. 돌린 판의 문장은 여기서 인용했다.
- 이 PC의 `man dash`(0.5.12) — `test` / `[`(`-a` · `-o` 가 적혀 있고 `[[` · `==` 는 없음).
- 받아 두었으나 글의 근거로 쓰지 않은 것: POSIX 의 `sh` · `wait` · XCU 1장 · XRAT 의 한 장.

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · `LC_ALL=C`. 스크립트마다 빈 폴더를 새로 만들고 돌렸다.
- bash · dash · `bash --posix` 셋으로 돌린 것: 종료 상태와 `$?`(`e1`) · 누구의 것이 남나(`e2`) · `&&` / `||`(`e3`) · `if`(`e4`) · `[` 의 인자 수(`e5`) · 비교와 리디렉션(`e7`) · `-a` / `-o`(`e10`).
- bash · dash 둘로 돌린 것: `/usr/bin/[`(`e6`) · `[[`(`e8` · `e8b`) · `((`(`e9`) · `==`(`e11`) · `set -e` 와 `(( i++ ))`(`e12`) · `readonly` 와 권한 없는 폴더(`e13`) · 단계 학습의 바꾼 질문에 적은 답(`v-variants` · `v2`). bash 문법뿐인 `v-bash`(패턴 · `=~` · `[[ 08 -eq 8 ]]` · `(( n -= 5 ))`)는 bash 로만 돌렸다.
- 정리 글과 정답 글의 소스 · 출력은 스크립트 파일과 실행 결과를 기계로 끼워 넣었다(손으로 옮겨 적지 않았다). 시그널 실험은 출력에 pid 가 섞이지 않는 SIGTERM 하나만 실었다(SIGKILL 은 137 을 보았으나 bash 의 알림 줄에 pid 가 들어가 뺐다).
- 돌리지 않은 것: zsh · ksh · busybox sh · bash 5.3 · `LC_ALL=C` 가 아닌 로캘에서의 `<` / `>` 글자 차례 · `[[ =~ ]]` 의 정규식 문법 오류(종료 상태 2 — 매뉴얼의 문장도 글에 싣지 않았다).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `issue/shell/exit-status-semantics/2-summary.md` 의 「핵심 문장」 아래 — "규칙 자체(`$?` · `&&` / `||` · `[` 와 `[[`): `languages/shell/syntax/03-exit-status-and-conditionals`".
- `cs/os/06-signals/2-summary.md` 의 「종료 코드 128+N」 절 끝 — "셸에서 이 수로 길을 고르는 문법은 `languages/shell/syntax/03-exit-status-and-conditionals`".
- `cs/os/05-fork-exec-wait/2-summary.md` 의 "bash는 시그널로 죽은 명령을 128 + 시그널 번호로 보여 준다" 줄 아래 — 같은 주제로.
- `languages/shell/syntax/02-quoting-and-expansion-order/2-summary.md` 의 (8)절 끝 "`[[ … ]]` 안의 규칙은 03번 주제가 다룬다" 와 「어디서 틀리나」 2번 — 03번 폴더로 가는 링크(지금은 글자로만 가리킨다).
- `languages/shell/syntax/01-command-lookup-path-and-builtins/2-summary.md` 의 (5)절 "종료 상태 전체는 03번 주제가 다루고" — 03번 폴더로 가는 링크.

### 확인하지 못한 것

- `exit 300` 이 44 로 보인 것은 실행 결과다(`sh -c` 의 `sh` 는 이 PC에서 dash). 표준은 255 보다 큰 값의 결과를 대부분 정하지 않는다고 읽었고(`exit`: 256 과, 시그널 종료 상태에 맞지 않는 256 초과는 "unspecified"), 글에는 "0 ~ 255 만 쓴다"로 적었다.
- `[ 9 < 10 ]`(리디렉션 실패)의 종료 상태가 bash 1 · dash 2 로 갈린 까닭은 매뉴얼에서 찾지 않았다. 실행 결과로만 적었다.
- `[ "!" -a "" ]` 가 bash 1 · dash 2 인 것, `[ abc == abc ]` 가 dash 에서 오류인 것은 이 PC의 두 판에서 본 것이다. dash 의 더 새 판은 확인하지 않았다.
- `local` 이 명령 치환의 종료 상태를 가리는 것은 bash 매뉴얼의 `local` 반환 값 문장과 실행 결과에 기댄다. dash 의 매뉴얼에서 같은 문장을 찾지는 않았다. POSIX.1-2024 의 본문에서 `local` 은 "결과를 정하지 않는 명령 이름" 목록에만 나온다고 읽었다(2.9.1.4 의 목록 — 글에는 "표준의 유틸리티가 아니다"로만 적었다).
- bash 5.3 은 돌리지 않았다. 웹 매뉴얼(5.3)에서 확인한 것은 `[[` 의 나누지 않음 · 128+N · `arg1 OP arg2` 문장이 남아 있다는 것까지다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용과 받은 원문의 글자 대조(매뉴얼의 줄 나눔 붙임표 한 곳은 눈으로 확인)는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 250줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · `test` · `false` · `true` · `kill`, Issue 7 의 `test`, Bash Reference Manual(5.3)은 원문을 새로 받았고 이 PC의 `man bash` · `man dash` 를 다시 읽었다. 정리 글의 영문 인용 스물하나는 원문과 글자가 같았다. 글에 실린 스크립트(`e1` ~ `e5` · `e7` ~ `e9` · `e8b`)를 글에서 뽑아 다시 돌려 출력이 같음을 보았고, 소스를 싣지 않은 `e6` · `e10` ~ `e13` · `v-*` 는 같은 내용의 명령을 새로 써서 확인했다. C 와 Java 에서 `&&` 가 먼저 묶이는 것은 C11 초안(N1570)과 Java 언어 명세(SE 21) 15장의 문법에서 확인해 「확인하지 못한 것」에서 뺐다. 정리 글에서 고친 것은 여덟이다. (1) 종료 상태를 0 ~ 255 로만 적은 데에, 표준이 시그널로 끝난 명령에는 255 보다 큰 값도 허락한다는 것을 더했다. (2) "셸이 스스로 만드는 값이 셋"을 표준이 적은 셋으로 좁혔다(리디렉션 실패의 값도 셸이 만든다). (3) `test` 의 인자 둘 · 셋에도 "그 밖은 정하지 않음"이 있는데 빠져 있어 더하고, 인자가 하나 준 꼴의 오류를 표준이 아니라 두 셸의 동작으로 적었다. (4) "빈칸이 든 값이면 오류가 된다"에 반례(`x='= b'` 면 `[ -n $x ]` 가 오류 없이 1)를 더했다. (5) dash 가 `[[` 에서 늘 127 인 듯한 문장을 좁혔다(정규식의 괄호가 있으면 문법 오류로 2). (6) `[[` 를 넣지 않은 까닭에서 빠진 하나를 더했다. (7) `-o` 를 나누는 꼴은 `||` 임을 더했다. (8) `((` 는 표준이 산술로 읽는 것을 허락한다고 표를 바로잡았다. 바꾼 질문 4번이 묻는 `until` 의 종료 상태가 정리 글에 없어 한 문장 더했고, 정답 1번의 "표준이 뜻을 정한 범위" 한 문장도 고쳤다. 단계 학습에서는 셋째 칸이 남긴 걸음을 미리 주던 둘째 칸 힌트 넷(Q4 · Q6 · Q8 · Q9)과 절의 결론을 주던 (3)절의 읽기 전 질문을 고쳤다. 남은 약한 곳 — `local` 이 dash 에서 종료 상태를 가리는 것과 리디렉션 실패의 1 · 2 는 실행 결과에 기댄다. bash 5.3 과 다른 셸은 돌리지 않았다.

## 04-pipes-redirection-and-file-descriptors — 파이프 · 리디렉션 · 파일 기술자 (2026-12-23)

### 범위

- 명령이 도는 동안 글을 주고받는 통로를 셸의 문법으로 바꾸는 법: 리디렉션은 인자가 아님 · 번호 0 / 1 / 2 와 번호를 붙여 쓰는 규칙, 여는 꼴(`>` · `>>` · `<`)과 "파일이 명령보다 먼저 열린다"(`sort f > f`), `n>&m` 과 왼쪽부터의 차례(`> f 2>&1` 대 `2>&1 > f`), 한 번 열어 베끼기와 두 번 열기(`> f 2> f`) · `&>`, 파이프(1번만 잇는다 · 리디렉션보다 먼저 놓인다 · 명령마다 서브셸), here-document(끝 낱말의 인용 · `<<-`)와 here-string, 복합 명령의 리디렉션과 `exec`(3번 이상의 통로 · 되돌리기), 프로세스 치환.
- 서브셸 자체는 06번, `pipefail` 은 07번, 이식성 전반은 10번의 몫이라 한 줄씩만 두고 넘겼다. `PIPESTATUS` 는 실행 결과 두 줄만 두었다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합 · 새 질문 없음) · `metadata.md`. 꼴은 01 ~ 03번 주제와 갈래 README 의 규칙을 따랐다. 갈래 README 의 목록에 04번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 `2>&1` · 리디렉션 · `dup2` · heredoc · 프로세스 치환 · `SIGPIPE` · `PIPESTATUS` · `PIPE_BUF` · `O_APPEND` · 열린 파일 을 찾았다. 리디렉션의 차례나 파이프와 리디렉션의 앞뒤를 설명한 글은 없었다(다른 언어 폴더에서 걸린 것은 그 언어의 입출력 API 다).
- `cs/os/21-files-and-descriptors` 가 파일 기술자 표 · 열린 파일 기록 · `dup` 이 위치를 함께 쓰는 것 · 따로 연 두 번호의 덮어쓰기 · `O_APPEND` 를 다룬다. 이 글은 그 까닭을 다시 쓰지 않고 셸에서 본 결과(`> f 2> f` 의 깨진 파일)만 두고 가리켰다.
- `cs/os/05-fork-exec-wait`(자식이 번호 표를 물려받음 · `dup2` 로 표준 출력을 파일로) · `cs/os/30-ipc`(파이프의 용량 · EOF · SIGPIPE · `PIPE_BUF`) · `cs/os/06-signals`(SIGPIPE 와 141)가 커널 쪽을 다룬다. 파이프의 용량 · 막힘 · 원자성은 쓰지 않았다.
- `issue/shell/closed-pipe-sigpipe`(읽는 쪽이 끝난 파이프) · `issue/shell/quoting-expansion-layers`(here-document 의 조기 종료) · `issue/shell/argument-size-limit`(리디렉션이 만든 빈 파일이 실패를 가림) · `issue/shell/exit-status-semantics`(`| tail` 뒤의 `$?` · `PIPESTATUS`)가 사고 사례다. 규칙만 쓰고 카드를 가리켰다.
- 03번 주제의 "파이프라인의 종료 상태는 맨 오른쪽"과 "`[ 10 > 9 ]` 는 파일을 만든다", 02번 주제의 낱말 나누기는 다시 설명하지 않고 가리켰다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.7 Redirection(꼴 · 인자에서 빠짐 · 번호와 빈칸 · 0 ~ 9 · `{location}` 꼴의 허락 · 낱말의 확장 · 차례) · 2.7.1 ~ 2.7.7(여는 꼴 · noclobber · here-document · 복제와 닫기 · `<>`) · 2.8.1 Consequences of Shell Errors(리디렉션 오류의 표) · 2.9.1.1 · 2.9.1.3(명령 이름 없는 명령의 리디렉션) · 2.9.2 Pipelines(파이프가 리디렉션보다 먼저 · `pipefail` 이 든 종료 상태 표) · 2.9.4 Compound Commands · 2.13 Shell Execution Environment(파이프라인의 서브셸) · 특수 내장 명령 `exec`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- 같은 표준의 유틸리티 `sort`(`-o` 가 입력 파일과 같아도 됨). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sort.html>
- POSIX.1-2017(Issue 7 · 2018 edition) XCU 2장 — `pipefail` 이라는 낱말이 없음을 확인. <https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html>
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — 절 번호(3.2.3 · 3.5.6 · 3.6)와 프로세스 치환 · `|&` 의 문장이 5.3 에도 있음을 확인. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — Pipelines(`|&` · 서브셸 · `lastpipe`) · REDIRECTION(자리 · 차례 · `ls > dirlist 2>&1` 의 예 · `&>` · here-document · here-string · 복제 · `{varname}`) · Process Substitution · `PIPESTATUS`. 돌린 판의 문장은 여기서 인용했다.
- 이 PC의 `man dash`(0.5.12) — Redirections(연산자 목록에 `&>` · `<<<` 가 없음) · Pipelines.
- 이 PC의 `man ssh` — `-n`.
- 받아 두었으나 글의 근거로 쓰지 않은 것: POSIX 의 `sh` 유틸리티 쪽. `exec.html` · `set.html` 은 2장으로 넘기는 짧은 쪽이라 2장 본문을 읽었다.

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · `LC_ALL=C`. 스크립트마다 빈 폴더를 새로 만들고, 표준 출력과 표준 오류를 함께 받고, 표준 입력은 `/dev/null` 로 두고 돌렸다.
- bash · dash · `bash --posix` 셋으로 돌린 것: 인자와 번호(`e1`) · 여는 꼴(`e2`) · 못 여는 리디렉션 · `set -C` · 인용 없는 파일 이름(`e2b`) · `2>&1` 의 차례(`e3`) · 두 번 열기(`e4` · `e4b`) · `&>`(`e5`) · 파이프(`e6`) · here-document(`e7`) · 복합 명령과 `exec`(`e8` · `e8b`) · `2>1` 과 표준 입력을 먹는 반복문(`e10`) · 단계 학습의 바꾼 질문에 적은 답과 맞바꾸기 · 특수 내장 명령의 리디렉션 오류(`v-variants`).
- bash 문법이라 bash(와 일부는 `bash --posix`)로 돌리고 dash 에서는 문법 오류만 확인한 것: `|&` · `PIPESTATUS` · `lastpipe`(`e6b`) · here-string(`e7b`) · 프로세스 치환(`e9` · `v2-bash`) · `{fd}` · `>&` · `&>>` · `pipefail`(`v-bash`).
- 정리 글과 정답 글의 소스 · 출력은 스크립트 파일과 실행 결과를 기계로 끼워 넣었다(손으로 옮겨 적지 않았다). 파이프 실험(`e6` · `e6b`)은 화면과 `sed` 의 줄 차례가 흔들릴 수 있어 여덟 번 되풀이해 같은 출력임을 보았다.
- 글을 다 쓴 뒤 스크립트 전부를 처음부터 다시 돌렸다. 정리 글과 정답 글을 스크립트에서 일곱 번 다시 만들어 글자가 같음을 보았고, 이름만 적은 실험 열은 세 셸로 다시 돌려 글에 적은 값(종료 상태 · 파일의 내용 · 오류 문구)과 견줬다.
- 돌리지 않은 것: zsh · ksh · busybox sh · bash 5.3 · 터미널에 직접 붙여 돌린 경우(출력은 전부 파일로 받았다) · `sudo cmd > 파일` 의 권한(sudo 를 쓰지 않았다 — 글에도 싣지 않았다) · `>(목록)` 꼴 · 파이프의 용량과 막힘.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `cs/os/21-files-and-descriptors/2-summary.md` 의 "`dup()`과 `fork()`는 같은 OFD를 가리키는 fd를 만든다" 줄 아래 또는 관련 주제 자리 — "셸에서 이 차이가 드러나는 문법(`> f 2>&1` 과 `> f 2> f`)은 `languages/shell/syntax/04-pipes-redirection-and-file-descriptors`".
- `cs/os/30-ipc/2-summary.md` 의 파이프 규칙 (2) 아래(`yes | head -1`) — "파이프와 리디렉션의 문법 · `2>&1 |` 의 차례는 같은 주제".
- `cs/os/05-fork-exec-wait/2-summary.md` 의 `dup2(fd, STDOUT_FILENO)` 예 아래 — 같은 주제로.
- `issue/shell/closed-pipe-sigpipe/2-summary.md` · `issue/shell/exit-status-semantics/2-summary.md` 의 「핵심 문장」 아래 — "규칙 자체(리디렉션의 차례 · 파이프)는 같은 주제".
- `languages/shell/syntax/03-exit-status-and-conditionals/2-summary.md` 의 들머리 "이 수가 파이프와 만나는 자리는 04번 주제로" 와 (6)절의 "인용 없는 `<` · `>` 는 리디렉션이다" — 04번 폴더로 가는 링크(지금은 목록만 가리킨다).

### 확인하지 못한 것

- 리디렉션이 실패한 보통 명령의 종료 상태를 표준이 어떻게 정하는지는 읽은 절(2.7 · 2.8.1 · 2.8.2 · 2.9.1.3 · `exec`)에서 수를 하나로 정한 문장을 찾지 못했다는 데까지다. 글에는 "bash 1 · dash 2 — 구현"으로 적었다.
- "표준의 리디렉션에 `&>` 가 없다"는 2.7 의 연산자와 받은 2장 본문에 그 글자가 없음을 확인한 것이다. `|&` · `<<<` · `<(…)` 는 "표준에 없다"고 적었는데, 2장에서 그 문법을 정의한 절이 없다는 뜻이고 "결과를 정하지 않는다"는 문장이 따로 있는지는 찾지 않았다.
- `> two.txt 2> two.txt` 의 깨진 결과(`BBB` 가 앞 네 바이트를 덮음)는 이 실험의 쓰는 차례와 크기에서 본 것이다. 덮이는 자리는 쓰는 차례에 달렸다.
- 두 번 열되 둘 다 `>>` 면 깨지지 않는다는 것은 이 PC의 로컬 파일 시스템에서 본 것이고 까닭은 `cs/os/21` 의 `O_APPEND` 설명에 기댔다.
- `/dev/fd/63` · `62` 와 `{fd}` 의 10 은 bash 5.2.21 에서 본 값이다. bash 5.3 은 돌리지 않았다.
- `bash --posix` 가 프로세스 치환과 `&>` 를 읽은 것은 5.2.21 에서 본 것이다. 매뉴얼의 POSIX 모드 목록에서 관련 문장을 찾지는 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용 서른하나와 받은 원문의 글자 대조(매뉴얼의 줄 나눔 붙임표는 이어 붙여 대조)는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 280줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · `sort`, Issue 7 의 XCU 2장, Bash Reference Manual(5.3)은 원문을 새로 받았고 이 PC의 `man bash` · `man dash` · `man ssh` 를 다시 읽었다. 정리 글과 정답 글의 영문 인용 서른은 원문과 글자가 같았다. 글에 실린 스크립트 아홉(`e1` ~ `e9`)은 글에서 뽑아 bash · dash · `bash --posix` 로 다시 돌려 출력이 같음을 보았고, 이름만 적은 실험과 바꾼 질문의 답은 같은 내용의 명령을 새로 써서 확인했다. 정리 글에서 고친 것은 다섯이다. (1) `exec > log.txt 2>&1` 을 되돌리는 꼴이 1번만 되돌려 표준 오류가 계속 파일로 갔다 — 1번과 2번을 둘 다 남겨 두고 되돌리는 꼴로 바꾸고 세 셸로 돌려 보았다. (2) here-document 의 큰따옴표가 특별하지 않다는 문장에 표준이 함께 적은 예외(`$(…)` · 역따옴표 · `${…}` 의 안)가 빠져 더했다. (3) "읽는 쪽이 먼저 끝나면 쓰는 쪽은 SIGPIPE 로 끝난다"를 계속 쓸 때로 좁혔다(`echo a | true` 가 0 으로 끝날 수 있다). (4) 반복문의 남은 줄을 다 가져가는 것은 표준 입력을 끝까지 읽는 명령으로 좁혔다(한 줄만 읽는 `read` 는 한 줄만 가져간다). (5) 표준 오류를 "늘" `2>` 로 돌린다는 문장에 bash 의 `&>` 를 예외로 적었다. 단계 학습에서는 셋째 칸이 남긴 걸음을 미리 주던 둘째 칸 힌트 셋(Q3 · Q7 · Q9)을 고쳤다. 질문과 정답은 고치지 않았다. 남은 약한 곳 — 리디렉션 실패의 1 · 2 와 `/dev/fd/63` 은 실행 결과에 기댄다. bash 5.3 과 다른 셸은 돌리지 않았다.

## 05-variables-arrays-and-parameter-expansion — 변수 · 배열 · 매개변수 확장 (2026-12-23)

### 범위

- 변수에 값을 넣고 고쳐 꺼내는 문법: 대입의 꼴과 세 상태(없음 · 빈 값 · 값 있음) · `readonly` 대입 뒤의 진행 · `${name}` 의 이름 끝 · 기본값 네 꼴과 콜론 · 길이와 앞뒤 떼기(`#` · `##` · `%` · `%%`) · bash 가 더한 꼴(부분 문자열 · 바꾸기 · 대소문자) · bash 의 배열(번호 · 연관 · 구멍) · 배열 없는 `sh` 에서의 위치 매개변수 목록.
- 파일: `1-question.md`(9문항) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 README 의 주제 목록에 05번 줄을 더했다.
- 06 · 07번 주제는 아직 쓰이지 않았다(이 글은 "06번 주제 · 07번 주제"라고 글로만 가리키고 링크는 걸지 않았다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 `${…:-` · `${…%` · `declare -a` · `declare -A` · `mapfile` · 매개변수 확장 · 연관 배열 · `[@]}` 를 찾았다. 셸 갈래 밖에서 걸린 글은 다른 언어의 `${` (JS · Rust)이거나 명령 예 한 줄이었고, 이 문법을 설명한 글은 없었다.
- 같은 갈래 02번이 이미 다룬 것은 다시 쓰지 않고 가리켰다: 꺼낸 값의 낱말 나누기 · 대입의 오른쪽을 나누지 않는 규칙 · `"$@"` 와 `"$*"` · 값 속의 따옴표가 글자로 남는 까닭(02번 (6)절의 `opt` 예를 받아 배열로 푸는 데까지만 썼다).
- 01번이 쓴 `PATH="${X:+$X:}$PATH"` 는 (3)절에서 한 줄로 받았다.
- `local` · `export` · 명령 앞 대입의 범위는 06번, `set -u` 는 07번, `sh` 와 bash 가운데 무엇을 고를지는 10번의 몫이라 한 줄씩만 두었다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.5 Parameters and Variables(set · null · unset) · 2.5.1 Positional Parameters(`${10}` · 함수에서의 바뀜) · 2.5.3 Shell Variables · 2.6.2 Parameter Expansion(가장 긴 이름 · 네 꼴과 콜론의 표 · word 를 필요할 때만 확장 · 길이 · 떼기 넷 · 패턴의 인용) · 2.8.1 Consequences of Shell Errors(변수 대입 오류) · 2.9.1.1 · 2.9.1.2 Variable Assignments · 2.15 의 `export`(배열을 확장으로 말한 APPLICATION USAGE) · `readonly` · `unset`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- 같은 표준 XBD 3.216 Name. <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — PARAMETERS(대입 · `+=`) · Arrays · Parameter Expansion(부분 문자열 · 바꾸기 · 대소문자 · `${!name}` · `@Q`) · ARITHMETIC EVALUATION(없는 변수는 0) · BUGS(배열은 export 되지 않는다). 글의 bash 인용은 모두 여기서 글자 대조했다.
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — Bash POSIX Mode 의 변수 대입 오류 줄. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man dash`(0.5.12) — Parameter Expansion(표준의 꼴만 있고 배열이 없음).
- 받아 두었으나 글의 근거로 쓰지 않은 것: POSIX `read` · `unset` 유틸리티 쪽 · POSIX.1-2017 의 2장.

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · `LC_ALL=C`. 스크립트마다 bash · dash · `bash --posix` 세 가지로 돌렸다.
- 돌린 것: 대입과 세 상태(`e1`) · `readonly`(`e1b`) · 이름의 끝(`e2`) · 기본값 네 꼴(`e3`) · 앞뒤 떼기(`e4`) · 길이와 로캘(`e4b`) · bash 의 꼴(`e5`) · 배열(`e6`) · 구멍과 연관 배열(`e7`) · 위치 매개변수 목록(`e8` · `e8b`) · 틀리는 자리(`v-pitfalls`) · `mapfile` · 간접 확장 · `@Q` · export 한 배열 · `+=`(`v-more`) · 명령 앞의 대입(`v-prefix`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`v-study` · `v-study-bash`).
- 글의 출력은 틀 파일의 자리표를 실행 결과로 채워 만들었다(손으로 옮기지 않았다). 예외는 정답 3번의 dash 출력 두 줄이다 — 같은 실행의 마지막 두 줄을 옮겨 적었다.
- 돌리지 않은 것: bash 5.2 밖의 판(5.3 · 4.x · macOS 의 3.2) · zsh · ksh · busybox sh · `set -u` 아래의 빈 배열 · `nameref`(`declare -n`).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/shell/syntax/02-quoting-and-expansion-order/2-summary.md` (6)절의 "bash 의 배열(05번 주제)" 과 들머리의 "05번 주제로" — 글자만 있고 링크가 없다. `../05-variables-arrays-and-parameter-expansion/2-summary.md` 로 건다.
- `languages/shell/syntax/01-command-lookup-path-and-builtins/2-summary.md` 의 "이 꼴은 05번 주제의 매개변수 확장" — 같은 링크.
- `issue/shell/quoting-expansion-layers/2-summary.md` 의 "인자는 인라인/배열" 방안 줄 — 배열로 인자를 넘기는 문법은 이 주제 (6)절.

### 확인하지 못한 것

- 연관 배열과 `${x^^}` 가 bash 의 어느 판에서 들어왔는지는 적지 않았다. bash 의 NEWS 를 받으려 했으나 저장소 주소가 다른 곳으로 넘겨져 원문을 열지 못했다.
- "연관 배열의 열쇠가 나오는 차례를 매뉴얼이 정하지 않는다"는 `man bash` 의 Arrays 절에서 그런 문장을 찾지 못했다는 뜻이다. 소스는 보지 않았다.
- dash 가 UTF-8 로캘에서도 `${#k}` 에 6 을 낸 것은 실행 결과다. 매뉴얼에서 까닭을 확인하지 않았다.
- `readonly` 대입 뒤에 bash 기본 모드가 계속 도는 것은 5.2.21 에서 본 것이다. 웹 매뉴얼(5.3)의 POSIX 모드 목록에 "대입 뒤에 명령 이름이 없으면 끝난다"는 줄이 있어 5.3 의 기본 모드도 같다고 읽었지만 5.3 을 돌려 보지는 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용 열아홉과 받은 원문의 글자 대조(매뉴얼의 줄 나눔 붙임표는 이어 붙여 대조)는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 230줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · XBD 3장, Bash Reference Manual(5.3)은 원문을 새로 받았고 이 PC의 `man bash` · `man dash` 를 다시 읽었다. 정리 글의 영문 인용은 원문과 글자가 같았다(패턴 표기법의 인용 하나는 줄임표로 이은 것을 둘로 나눴다). 글에 실린 스크립트 열(`e1` ~ `e8` · `e1b` · `e8b`)은 글에서 뽑아 적힌 셸마다 다시 돌려 출력이 같음을 보았고, 이름만 적은 실험과 바꾼 질문의 답은 같은 내용의 명령을 새로 써서 확인했다. 정리 글에서 고친 것은 여덟이다. (1) dash 가 bash 의 꼴에서 "스크립트 전체를" 끝내고 첫 `echo` 도 돌지 않는다는 풀이가 틀렸다 — 그 꼴이 든 줄에서 끝나고 앞줄은 이미 돈다(실험의 첫 `echo` 에 그 꼴이 들어 있었을 뿐이다). 질문 5번 · 정답 5번 · 단계 학습 Q5 도 함께 고쳤다. (2) 명령 앞에 붙은 대입이 남지 않는다는 규칙을 특수 내장 명령도 함수도 아닌 명령으로 좁혔다(`g=hi :` 는 dash 와 `bash --posix` 에서 남는다 — 정답 1번 · 단계 학습 Q1 도). (3) `#` · `%` 의 패턴이 "경로 이름 확장의 패턴"이라던 것을 같은 표기법으로 고치고, 여기서는 `*` 가 `/` 에도 맞는다는 차이를 더했다(표의 줄 · 정답 4번도). (4) 없음과 빈 값을 구분하는 길이 (3)절의 꼴"만"이라던 것을 풀었다(bash 의 `[ -v ]` 도 있다). (5) 변수를 바꾸는 것이 `:=` 하나뿐이라던 문장에 콜론 없는 `=` 를 더했다. (6) 연관 배열의 열쇠가 "아무 문자열"이라던 것에서 빈 글을 뺐다. (7) `local` · `readonly` 의 `-A` 를 더했다. (8) `${#k}` 의 6 이 바이트 수와 같다는 것을 더했다(질문 9번의 힌트가 묻는데 글에 없었다). 단계 학습에서는 셋째 칸이 남긴 걸음이나 답을 미리 주던 둘째 칸 힌트 둘(Q7 · Q9)과 결론을 주던 (7)절의 읽기 전 질문을 고쳤다. 남은 약한 곳 — `:?` 의 종료 상태 1 · 2 와 dash 의 글자 세기, 빈 열쇠의 오류는 실행 결과에 기댄다. bash 5.3 과 다른 셸은 돌리지 않았다.

## 06-functions-subshells-and-scope — 함수 · 서브셸 · 범위 (2026-12-23)

### 범위

- 줄이 도는 세 자리(지금의 셸 · 서브셸 · 자식 프로세스)의 문법: 함수의 정의와 위치 매개변수 · 종료 상태 · 함수가 지금의 셸에서 돌아 변수가 전역인 것 · `local` 과 동적 범위 · `( )` 와 `{ }` · 서브셸이 생기는 네 자리(괄호 · 명령 치환 · 파이프라인 · `&`)와 `$$` · `export` 속성과 자식 프로세스가 받는 것 · 실행과 `.` 의 차이 · 함수가 값을 돌려주는 세 길(종료 상태 · 출력 · 변수).
- 파일: `1-question.md`(9문항) · `2-summary.md`(421줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 README 의 주제 목록에 06번 줄을 더했다.
- 07 · 08번 주제는 아직 쓰이지 않았다(이 글은 "07번 주제 · 08번 주제"라고 글로만 가리키고 링크는 걸지 않았다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 서브셸 · subshell · `local` · `export` · `BASHPID` · `lastpipe` 를 찾았다. 셸 갈래 밖에서 서브셸을 설명한 글은 없었다(`issue/shell` 의 카드와 `issue/cross-cutting` 의 정답 두 편이 낱말만 쓴다).
- 같은 갈래가 이미 다룬 것은 다시 쓰지 않고 가리켰다: 파이프 뒤의 `while` 에서 변수가 사라지는 실험과 표준의 허락(04번 (5)절 — 여기서는 `read` 한 줄과 `lastpipe` 만) · `{ …; } > 파일`(04번 (7)절) · 명령 앞의 대입이 그 명령에만 가는 것과 함수마다의 위치 매개변수(05번 (1) · (8)절) · `local x=$(cmd)` 가 종료 상태를 가리는 것(03번 (2)절) · 함수가 내장 명령과 파일을 가리는 찾는 차례(01번 — 이 글에 다시 적지 않았다).
- 프로세스를 만들고 환경을 건네는 커널 쪽은 `cs/os/05-fork-exec-wait` 를 가리켰다.
- 함수와 서브셸 안에서의 `set -e` 는 07번, 서브셸의 `trap` 과 `&` 로 띄운 작업을 기다리는 일은 08번의 몫이라 한 줄씩만 두었다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.5.2 Special Parameters(서브셸의 `$`) · 2.5.3 Shell Variables(환경에서 온 변수의 export 표시) · 2.9.1.2 Variable Assignments(함수 앞의 대입에서 정하지 않은 셋) · 2.9.1.4 Command Search and Execution(1b 의 이름 표에 `local` · `source`) · 2.9.4.1 Grouping Commands · 2.9.5 Function Definition Command · 2.13 Shell Execution Environment(환경의 목록 · 유틸리티가 받는 것 · 서브셸) · 2.15 의 `dot` · `exit` · `export` · `return` · `set -a`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- 같은 표준 XBD 8.1 Environment Variable Definition. <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap08.html>
- 같은 표준 XRAT C.2.9.5(함수가 지금의 환경에서 돌게 된 까닭 · 지역 변수가 초안에서 빠진 까닭). <https://pubs.opengroup.org/onlinepubs/9799919799/xrat/V4_xcu_chap01.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — Shell Function Definitions · FUNCTIONS(지금의 셸에서 돈다 · 동적 범위) · COMMAND EXECUTION ENVIRONMENT · ENVIRONMENT · `local` · `export` · `.`/`source` · `BASHPID` · `BASH_SUBSHELL` · `lastpipe`. 글의 bash 인용은 모두 여기서 글자 대조했다.
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — 절 번호(3.3 · 3.7.3 · 3.7.4)를 확인하는 데만 썼다. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man dash`(0.5.12) — Functions(`local` 이 바깥의 값을 물려받는다 · 동적 범위).

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · `LC_ALL=C`. 스크립트마다 bash · dash · `bash --posix` 세 가지로 돌렸다. 스크립트 안의 `sh` 는 dash 다.
- 돌린 것: 함수의 인자와 종료 상태(`e1`) · 지금의 셸에서 도는 함수(`e2`) · `local`(`e3`) · `( )` 와 `{ }`(`e4`) · 서브셸이 생기는 자리(`e5`) · `$$` · `BASHPID` · `BASH_SUBSHELL` · `lastpipe`(`e5b`) · 치환 안의 `exit`(`e5c`) · `export`(`e6`) · 실행과 `.`(`e7`) · 값을 돌려주는 길(`e8`) · 함수 앞의 대입(`v-prefix`) · 틀리는 자리(`v-pitfalls`) · `function` 예약어 · `export -f` · `export -n` · `set -a` · `env -i` · `declare -g` · 함수 안의 `declare` · `local` 뒤의 `unset`(`v-more`) · 정의 전에 부르기 · dot 스크립트의 `return` · 나중에 붙인 `export` · 괄호 몸통 함수 · 불린 함수의 대입 · `python3` 이 받는 환경(`v-more2`) · `source`(`v-source`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`v-study`).
- 글의 출력은 틀 파일의 자리표를 실행 결과로 채워 만들었다(손으로 옮기지 않았다).
- 돌리지 않은 것: bash 5.2 밖의 판(5.3 · 4.x · macOS 의 3.2) · zsh · ksh(함수가 따로의 범위를 갖는 `function` 꼴) · busybox sh · bash 의 `localvar_inherit` · `local -` · `FUNCNEST` · 대화형 셸(작업 제어가 켜진 곳에서의 `lastpipe`).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/shell/syntax/04-pipes-redirection-and-file-descriptors/2-summary.md` (5)절 끝의 "서브셸은 06번 주제가 다룬다" · 들머리의 "06번 주제로" · 용어 풀이의 "(06번 주제)" — 글자만 있고 링크가 없다. `../06-functions-subshells-and-scope/2-summary.md` 로 건다.
- `languages/shell/syntax/05-variables-arrays-and-parameter-expansion/2-summary.md` 들머리의 "(`local` · `export`)는 06번 주제로" 와 (8)절 끝의 "— 06번 주제" — 같은 링크.
- `languages/shell/syntax/03-exit-status-and-conditionals/2-summary.md` (2)절의 `local z=$(false)` 풀이 — `local` 자체는 이 주제 (3)절.
- `cs/os/05-fork-exec-wait/2-summary.md` 의 "작업 디렉터리·환경 변수·권한을 바꾼다" 줄 아래 또는 관련 자료 — "셸에서 무엇이 환경으로 건네지는가(`export`)와 서브셸은 `languages/shell/syntax/06-functions-subshells-and-scope`".
- `issue/shell/quoting-expansion-layers/2-summary.md` 의 dotenv 를 `source` 하는 대목 — 실행과 `.` 의 차이는 이 주제 (7)절.

### 확인하지 못한 것

- `return 300` 의 44 와 300 · 함수 밖의 `local` 뒤에 bash 가 계속 도는 것은 실행 결과에만 기댄다. 매뉴얼에서 그 수와 진행을 적은 문장은 찾지 않았다(44 가 300 을 256 으로 나눈 나머지와 같다는 풀이는 글에 적지 않았다).
- 웹의 Bash Reference Manual 은 5.3 이다. 5.3 에서 `local` · `lastpipe` · 함수 앞 대입의 동작이 5.2 와 같은지는 돌려 보지 않았다.
- "서브셸이 프로세스인가"는 글에서 판정하지 않았다. 표준은 서브셸 환경이라고만 적고 bash 매뉴얼은 "A subshell is a copy of the shell process" 라고 적는다 — 커널 쪽은 `cs/os/05` 로 넘겼다.
- ksh 의 `function 이름 { }` 꼴이 정적 범위에 가까운 지역 변수를 갖는다는 것은 XRAT 의 "other than the KornShell" 한 구절로만 보았고 글에 적지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용 스물넷과 받은 원문의 글자 대조(매뉴얼의 줄 나눔 붙임표는 이어 붙여 대조)는 따로 대조했다.
- 갈래 README 의 05번 줄에 있는 링크 `../02-quoting-and-expansion-order/` 는 README 의 자리에서 보면 한 단계 위를 가리켜 닿지 않는다(06번 줄은 `04-…/` 꼴로 적었다). 앞선 줄이라 고치지 않았다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 200줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · XBD 8장 · XRAT C.2 와 Bash Reference Manual(5.3)은 원문을 새로 받았고 이 PC의 `man bash` · `man dash` 를 다시 읽었다. 영문 인용은 모두 원문과 글자가 같았다. 글에 실린 스크립트 여덟(`e1` ~ `e8`)은 글에서 뽑아 적힌 셸마다 다시 돌려 출력이 같음을 보았고, 이름만 적은 실험과 바꾼 질문의 답은 거의 모두 같은 내용의 명령을 새로 써서 확인했다. 고친 것은 여덟이다. (1) 함수 앞의 대입이 남지 않는 것을 "이 PC의 관찰"로 둔 것이 틀렸다 — bash 와 dash 의 매뉴얼이 적은 동작이라 이 글의 정의로는 구현이다. 질문 9번의 ⑤ 를 정말로 관찰인 것(`sh` 가 dash 다)으로 바꾸고 정답 · 단계 학습 Q9 의 힌트와 요소도 맞췄다. (2) 파일을 읽어 들이는 길이 `.` "하나"라던 문장을 풀었다(`eval` 로도 변수와 함수가 남는다). (3) 슬래시 없는 `.` 에 bash 가 지금 폴더도 찾는다는 예외를 더했다. (4) 명령 앞의 대입이 그 명령에만 간다는 규칙을 외부 명령으로 좁혔다(특수 내장 명령 앞의 것은 남는다). (5) 서브셸이 아닌 나머지가 전부 지금의 셸에서 돈다는 풀이에 표준의 "따로 적은 것을 빼고"를 더했다. (6) 함수 안의 이름이 "전부" 전역이라던 것을 `local` 이 없을 때로 좁혔다. (7) 서브셸이 베끼지 않는 것이 `trap` "만"이라던 낱말을 뺐다(대화형이라는 상태도 이어지지 않는다). (8) 함수가 "받는 것"을 "인자를 받는 자리"로 좁혔다. 남은 약한 곳 — `return 300` 의 44 · 300 은 실행 결과에 기댄다. bash 5.3 과 다른 셸은 돌리지 않았다.

## 07-strict-mode-errexit-pipefail-nounset — 엄격 모드(set -euo pipefail) (2026-12-23)

### 범위

- `set -euo pipefail` 이 잡는 것과 못 잡는 것: 세 옵션이 하나씩 하는 일 · `set -e` 가 무시되는 자리(`if` · `while` 의 조건, `&&` · `||` 의 마지막이 아닌 명령, `!`, 파이프라인의 판정, 무시된 실패로 끝난 복합 명령) · 조건 자리에서 부른 함수의 몸통 전체에서 꺼지는 것 · 명령 치환(인자 속 · `local` · 대입만 있는 줄 · bash 기본 모드가 치환 안에서 `-e` 를 끄는 것) · `pipefail` 의 뜻과 표준에 들어온 판 · `set -u` 가 잡는 것과 빼는 것 · 0 이 아닌 수가 실패가 아닌 명령(`grep` · `diff` · `[ ] &&` 로 끝난 함수 · `cmd; rc=$?`) · 옵션이 서브셸과 새 프로세스에 닿는 범위.
- 파일: `1-question.md`(9문항) · `2-summary.md`(441줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 README 의 주제 목록에 07번 줄을 더했다.
- 08 · 10번 주제는 아직 쓰이지 않았다(글에서 "08번 주제 · 10번 주제"라고 글로만 가리키고 링크는 걸지 않았다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 `set -e` · errexit · pipefail · nounset · `set -u` 를 찾았다. 규칙을 설명한 주제 글은 없었고, `issue/shell` 의 카드 둘과 `cs/os/06` · `cs/os/30` · `cs/database/20` 이 낱말을 한 줄씩 쓴다.
- `issue/shell/errexit-ignored-in-condition` 이 조건 자리에서 부른 함수의 사고(해시 계산 함수 · `mapfile`)와 고친 꼴을 깊게 다룬다. 이 글 (3)절은 규칙과 표준 · 매뉴얼의 문장, 작은 실험만 두고 사고와 고친 꼴은 카드를 가리켰다.
- `issue/shell/exit-status-semantics` 의 "`-e` 가 약속 밖의 종료 코드를 낸다"는 「언제 쓰고 언제 안 쓰나」의 한 줄로 가리켰다. `issue/shell/closed-pipe-sigpipe` 와 `cs/os/30-ipc` 는 141 의 까닭으로 가리켰다.
- 같은 갈래가 이미 다룬 것은 다시 쓰지 않고 가리켰다: 파이프라인 · 대입 · `local` 뒤의 `$?` 와 `(( i++ ))` 의 종료 상태(03번 (2) · (8)절) · `PIPESTATUS` 와 닫힌 파이프(04번 (5)절) · 변수의 세 상태와 기본값 확장(05번 (1) · (3)절) · 서브셸이 베끼는 환경과 새 프로세스가 받는 것(06번 (4) · (6)절).
- `trap … EXIT` 는 08번의 몫이라 들머리의 한 줄만 두었다. bash 의 `ERR` 트랩은 「더 들어가면」에 한 문단만 두었다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.15 의 `set`(`-e` 의 세 예외와 두 예 · `-u` · `-o pipefail` · `-o` 의 출력 꼴 · APPLICATION USAGE 의 "avoid relying on set -e within functions" · RATIONALE 의 `$@` 예외 까닭 · CHANGE HISTORY 의 Defect 559 · 789) · 2.8.1 Consequences of Shell Errors(확장 오류 · 특수 내장 명령의 오류 · 서브셸에서의 처리) · 2.9.2 Pipelines(`pipefail` 의 종료 상태 표) · 2.5.2 의 `$-` · `exit`(인자 없을 때의 종료 상태). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- POSIX.1-2017(Issue 7 · 2018 Edition) XCU 2장 — `pipefail` 이라는 낱말이 없음을 확인했다. <https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html>
- POSIX.1-2024 유틸리티 `grep` · `diff` 의 EXIT STATUS. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/grep.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/diff.html>
- POSIX.1-2024 XRAT C.2 — 파이프라인의 종료 상태를 맨 오른쪽 것으로 둔 까닭과 Defect 789 를 확인했다(글에는 인용하지 않았다). <https://pubs.opengroup.org/onlinepubs/9799919799/xrat/V4_xcu_chap01.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — `set` 의 `-e` · `-u` · `-E` · `pipefail` · `shopt` 의 `inherit_errexit` · COMMAND EXECUTION ENVIRONMENT(치환의 서브셸에서 `-e` 를 끈다) · `trap` 의 `ERR`. 글의 bash 인용은 모두 여기서 글자 대조했다.
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — 절 번호(4.3.1 · 4.3.2 · 3.7.3)와 같은 문장이 5.3 에도 있는지를 보았다. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man dash`(0.5.12) — `-e errexit`("any untested command fails") · `-u nounset`.
- dash 공식 저장소의 `src/dash.1` — `v0.5.12` 태그에는 `pipefail` 이 없고 `v0.5.13` 태그에는 있음. <https://git.kernel.org/pub/scm/utils/dash/dash.git/tree/src/dash.1?h=v0.5.13>
- 이 PC의 `man 2 execve` — Interpreter scripts(`#!interpreter [optional-arg]`).

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · Ubuntu 24.04.5 LTS · GNU grep 3.11 · `LC_ALL=C`. 스크립트마다 bash · dash · `bash --posix` 세 가지로 돌렸다. 스크립트 안의 `sh` 는 dash 다.
- 돌린 것: 세 옵션(`e1`) · `-e` 가 무시되는 자리(`e2`) · 조건 자리의 함수(`e3`) · 명령 치환(`e4`) · `pipefail`(`e5`) · `-u`(`e6`) · 실패가 아닌 0 아닌 수(`e7`) · 옵션이 닿는 곳(`e8`) · 무시된 실패로 끝난 복합 명령 · `cmd; rc=$?` · `export` / `readonly` 와 치환 · `-u` 와 산술 확장 · 인자 검사 · `set +e` · 실패한 명령의 수로 끝남(`v-more`) · `ERR` 트랩과 `-E` · `inherit_errexit` · `pipefail` 과 `-e` · `-u` 와 배열 · `(( i++ ))` · `set -o` · `bash -c` 에서 `-u` 의 127(`v-bash`) · 첫 줄의 옵션 · `env -S` · `SHELLOPTS`(`v-shebang`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`v-study` · `v-study-bash`).
- 글의 출력은 틀 파일의 자리표를 실행 결과로 채워 만들었다(손으로 옮기지 않았다).
- 돌리지 않은 것: bash 5.3 · dash 0.5.13(매뉴얼만) · zsh · ksh · busybox sh · macOS 의 bash 3.2 · bash 4.3 이전의 `-u` 와 빈 배열 · 대화형 셸에서의 `-e` · `-u`.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/shell/syntax/03-exit-status-and-conditionals/2-summary.md` 들머리의 "`set -e` · `pipefail` 은 07번 주제로" · (2)절의 "`pipefail` 은 07번 주제가 다룬다" · (8)절의 "(`e12-errexit.sh` — 07번 주제)" — 글자만 있고 링크가 없다. `../07-strict-mode-errexit-pipefail-nounset/2-summary.md` 로 건다.
- `languages/shell/syntax/04-pipes-redirection-and-file-descriptors/2-summary.md` 들머리와 「더 들어가면」의 "07번 주제가 다룬다" — 같은 링크.
- `languages/shell/syntax/05-variables-arrays-and-parameter-expansion/2-summary.md` 들머리의 "`set -u` 는 07번 주제로" · `06-functions-subshells-and-scope/2-summary.md` 들머리의 "`set -e` 가 … 07번 주제로" — 같은 링크.
- `issue/shell/errexit-ignored-in-condition/2-summary.md` 의 핵심 문장 위 또는 관련 자리 — "규칙 자체(무시되는 자리 · 표준의 문장)는 `languages/shell/syntax/07-strict-mode-errexit-pipefail-nounset` (2) · (3)절".
- `issue/shell/exit-status-semantics/2-summary.md` 의 errexit 줄 — 같은 주제 (2) · (7)절.
- `cs/os/06-signals/2-summary.md` 와 `cs/os/30-ipc/2-summary.md` 의 "`set -o pipefail` 이면 141" 줄 — 같은 주제 (5)절.
- `cs/database/20-backup-and-pitr/2-summary.md` 의 "스크립트는 `set -e` 로 쓰고" 줄 — 같은 주제(`-e` 가 무시되는 자리).

### 확인하지 못한 것

- dash 0.5.13 이 `pipefail` 을 받는다는 것은 저장소의 매뉴얼로만 보았다. 그 판을 돌려 보지 않았고, 나온 날짜도 글에 적지 않았다.
- bash 5.3 에서 치환 안의 `-e` · `-u` 의 종료 상태 · `ERR` 트랩이 5.2 와 같은지는 돌려 보지 않았다(웹 매뉴얼의 문장은 같은 뜻이었다. 5.3 의 `-e` 문장에는 "(subject to the state of the pipefail shell option)" 이 더해져 있다).
- `-u` 로 끝날 때의 수(bash 스크립트 1 · `bash -c` 127 · dash 2)와 `cd` 실패의 수(bash 1 · dash 2), dash 가 산술 확장 안의 없는 변수를 지나가는 것은 실행 결과에만 기댄다. 매뉴얼에서 그 수를 적은 문장은 찾지 않았다.
- "엄격 모드"라는 이름이 어디서 왔는지는 1차 출처를 열지 않아 글에 적지 않았다(표준과 매뉴얼에 없는 관례의 이름이라고만 적었다).
- `#!/usr/bin/env bash -e` 의 127 은 이 PC의 관찰이다. 다른 커널 · 다른 `env` 에서는 확인하지 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용 스물둘과 받은 원문의 글자 대조(매뉴얼의 줄 나눔 붙임표는 이어 붙여 대조)는 따로 대조했다.
- `scripts/sync/tests` 의 `test_실제_요청_연결이_안_되면_열_번_뒤_실패한다` 가 한 번 실패했다. 이 주제의 변경을 치운 상태에서도 실패했고 다시 돌린 세 번은 통과했다 — 이 글과 무관하게 가끔 실패하는 테스트로 보인다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 230줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · `grep` · `diff`, Issue 7 의 XCU 2장, Bash Reference Manual(5.3), dash 저장소의 매뉴얼 둘(`v0.5.12` · `v0.5.13`)은 원문을 새로 받았고 이 PC의 `man bash` · `man dash` · `man 2 execve` 를 다시 읽었다. 영문 인용은 모두 원문과 글자가 같았다. 글에 실린 스크립트 여덟(`e1` ~ `e8`)은 글에서 뽑아 적힌 셸마다 다시 돌려 출력이 같음을 보았고, `v-more` · `v-bash` · `v-shebang` 과 바꾼 질문의 답은 쓴 워커의 스크립트를 다시 돌려 글의 서술과 같음을 보았다. 정리 글에서 고친 것은 여덟이다. (1) `e2` 의 여섯 줄이 모두 "실패한 명령을 품었고 표준이 무시하라고 한 자리"라던 것을 1 ~ 5번 줄로 좁혔다(`! true` 에는 실패한 명령이 없고, `false | true` 는 파이프라인 전체가 0 이라 지나간다). (2) `pipefail` 이 멀쩡한 줄을 실패로 만드는 자리가 "둘"이라던 단정을 풀었다. (3) 141 이 나는 파이프를 쓰는 쪽이 계속 쓸 때로 좁혔다. (4) 새 프로세스가 옵션을 받지 않는다는 규칙에 `SHELLOPTS` 의 예외를 이었다. (5) 켜는 길이 "둘"이라던 문장을 풀었다. (6) `pipefail` 을 `set -o pipefail` 로"만" 켠다던 것을 고쳤다(`bash -o pipefail` 도 된다). (7) `ERR` 트랩이 "실패마다" 돈다던 것을 `-e` 가 끝냈을 실패로 좁혔다. (8) 치환 안의 `-e` 를 끄는 bash 의 동작이 표준의 예와 다르다는 것을 표에 더했다. 질문은 9번의 ② · ③ 에 셸을 밝히고(밝히지 않으면 두 셸의 답이 같다는 「실행 환경」의 문장과 어긋났다) `pipefail` 대목이 bash 의 답임을 적었다. 정답은 2번의 제목과 실행 검증 표의 한 줄을, 단계 학습은 셋째 칸이 남긴 걸음을 미리 주던 Q9 의 둘째 칸 힌트를 고쳤다. 남은 약한 곳 — `-u` 의 1 · 127 · 2 와 dash 의 산술 확장은 실행 결과에 기댄다. `v-*` 는 글에 소스가 없어 읽는 사람이 그대로 다시 돌릴 수 없다. bash 5.3 과 dash 0.5.13 은 돌리지 않았다.

## 08-signals-trap-and-cleanup — 시그널 · trap · 뒷정리 (2026-12-23)

### 범위

- 스크립트가 끝나는 길마다 뒷정리가 도는가: `trap` 을 걸고 · 보고 · 푸는 문법(조건의 이름 · 빈 글과 `-` · 따옴표와 펼치는 때) · EXIT 트랩(끝줄 · `exit` · `set -e` · 트랩 안의 `$?` 와 `exit` · 두 번 걸기 · `exec`) · 시그널로 끝날 때 EXIT 트랩이 도는가(bash 와 dash 의 차이 · `trap 'exit 143' TERM` · `exit` 없는 시그널 트랩 · SIGKILL) · `mktemp` 와 EXIT 트랩으로 임시 폴더 치우기 · 트랩이 도는 때(앞에서 도는 명령이 끝난 뒤 · `wait` 중에는 곧바로) · `&` 와 `$!` · `wait`(PID 를 준 것과 인자 없는 것 · 다시 기다리기) · 트랩이 서브셸 · 자식 프로세스 · `&` 로 띄운 것에 닿는 범위 · 스크립트가 끝난 뒤 남는 작업과 `& wait` 꼴.
- 문법(언어) 쪽만 맡았다. 시그널의 전달 · 처리 방식 · fork · exec 때 남는 것은 `cs/os/06` 을 가리켰다. 세션 · 프로세스 그룹 · 터미널의 SIGHUP 은 쓰지 않았다(`cs/os` 쪽 — 「더 들어가면」의 `nohup` 한 문단만).
- 파일: `1-question.md`(9문항) · `2-summary.md`(448줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 README 의 주제 목록에 08번 줄을 더했다.
- 10번 주제는 아직 쓰이지 않았다(글에서 "10번 주제"라고 글로만 가리키고 링크는 걸지 않았다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 `trap` · `mktemp` · `wait` 와 `$!` · `nohup` · `disown` · EXIT 트랩을 찾았다. `trap` 의 규칙을 설명한 주제 글은 없었다(`cs/` 에서 걸린 `trap` 은 CPU 의 트랩이다).
- `cs/os/06-signals` 가 시그널의 일생 · 세 가지 처리 방식 · 128 + N · fork · exec 때 남는 것(핸들러는 되돌리고 무시는 유지) · SIGKILL 을 다룬다. 다시 설명하지 않고 가리켰다. 이 글 (7)절은 그 사실이 셸의 `trap` 에서 어떻게 보이는지만 실험으로 보였다.
- `issue/shell/closed-pipe-sigpipe` 가 `trap '' PIPE` 를 서브셸 안에만 거는 까닭을 사고로 다룬다. (7)절에서 한 줄로 가리켰고 SIGPIPE 는 다루지 않았다.
- `issue/shell/script-modified-while-running` 이 `mktemp -d` 사본과 EXIT 트랩의 뒷정리(경로 가드)를 쓴다. 「관련 자료」에서 가리켰다.
- 같은 갈래가 이미 다룬 것은 다시 쓰지 않고 가리켰다: 시그널로 끝난 명령의 종료 상태와 `kill -l`(03번 (1)절) · 서브셸이 생기는 자리와 서브셸의 `$$`(06번 (5)절) · `set -e` 가 무시되는 자리와 bash 의 `ERR` 트랩(07번 (2)절 · 「더 들어가면」) · 인용과 펼치는 때(02번).
- `cs/os/28-containers-namespaces-cgroups` 의 "PID 1 이 셸이면 SIGTERM 이 앱에 닿지 않는다"는 이 글에 쓰지 않았다(분량 때문에 「관련 자료」에서도 뺐다 — 아래 넣을 링크).

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 — 2.15 의 `trap`(DESCRIPTION 전체 · RATIONALE · CHANGE HISTORY 의 Defect 621 · 1211 · 1212) · `exit`(EXIT 트랩이 도는 때 · 트랩 안의 `exit`) · 2.12 Signals and Error Handling(트랩이 미뤄지는 규칙 · `wait` 가 곧바로 돌아오는 규칙 · `&` 로 띄운 명령의 SIGINT · SIGQUIT 무시) · 2.9.3.1 Asynchronous AND-OR Lists(서브셸에서 돈다 · 종료 상태 0 · 끝날 때 기다리지 않는다 · 표준 입력) · 2.13(서브셸의 환경에 드는 것) · 2.8.2(시그널로 끝난 명령의 종료 상태) · `set` 의 `-m`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- POSIX.1-2024 유틸리티 `wait`(인자 없는 `wait` 의 0 · 모르는 PID 의 127 · 기다린 PID 를 목록에서 지운다 · EXIT STATUS) · `kill`(`-s` 가 기본 꼴이고 `-이름` · `-번호` 는 XSI · 이름 `0`) · `nohup`(SIGHUP 을 무시로 둔다) · `jobs`(받기만 하고 글에 쓰지 않았다). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/wait.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/kill.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/nohup.html>
- POSIX.1-2024 유틸리티 목록 — `mktemp` 가 없음을 확인했다(`utilities/mktemp.html` 은 404). <https://pubs.opengroup.org/onlinepubs/9799919799/idx/utilities.html>
- POSIX.1-2017(Issue 7 · 2018 Edition) XCU 2장 — `trap` 에 "terminates normally" 문장과 `-p` 가 없음을 확인했다. <https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html>
- 이 PC의 `man bash`(GNU Bash 5.2) — SIGNALS 절(트랩이 미뤄지는 것 · `wait` · Ctrl+C 가 프로세스 그룹에 가는 것) · `trap` · `wait`(`-n` · `-p`) · `disown` · `kill`. 글의 bash 인용은 여기서 글자 대조했다.
- Bash Reference Manual(Edition 5.3 · 2025-05-18) — 절 번호(3.7.6 · 4.1 · 7.2)와 같은 문장이 5.3 에도 있는지를 보았다. <https://www.gnu.org/software/bash/manual/bash.html>
- 이 PC의 `man dash`(0.5.12)의 `trap` · `wait`, `man mktemp`(GNU coreutils 9.4), `man 7 signal`(SIGKILL · SIGSTOP 은 잡을 수 없다 · SIGUSR1 = 10 · SIGHUP 의 설명).

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21(1)-release · dash 0.5.12-6ubuntu5 · GNU coreutils 9.4 · Ubuntu 24.04.5 LTS · `LC_ALL=C`. 스크립트마다 bash · dash · `bash --posix` 세 가지로 돌렸다. 시그널을 받을 셸을 따로 띄우는 스크립트에는 돌린 셸의 이름을 `SH` 변수로 건넸다.
- 돌린 것: 걸고 · 보고 · 푼다(`e1`) · EXIT 트랩의 여섯 길(`e2`) · 시그널과 EXIT(`e3`) · 임시 폴더(`e4`) · 트랩이 도는 때(`e5`) · `&` 와 `wait`(`e6`) · 트랩이 가는 곳(`e7`) · 띄운 작업(`e8`) · 따옴표와 펼치는 때 · 조건의 이름(`SIGTERM` · `term` · `15` · 없는 이름 · `KILL`) · `trap -p` · 서브셸과 `$( )` 의 `trap` 목록 · 치환 안과 함수 안의 EXIT · `set -u` 로 끝날 때의 EXIT · 트랩을 풀고 다시 보내기(파이썬 `subprocess` 로 wait 상태 확인) · 같은 함수를 EXIT · INT · TERM 에 걺 · `nohup` · 없는 PID 와 `wait p1 p2` · 서브셸 안의 `wait` · 앞에서 돌던 명령이 남는 것 · SIGKILL(`v-more`) · `wait -n` · `-p` · `disown` · `BASH_COMMAND`(`v-bash`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`v-study`).
- 글의 출력은 틀 파일의 자리표를 실행 결과로 채워 만들었다(손으로 옮기지 않았다). "같은 출력"이라고 적은 자리는 채우는 스크립트가 셸끼리의 출력을 견줘 확인했다.
- 셸이 표준 오류에 찍는 `Terminated` · `Killed` 줄은 PID 가 들어 있어 스크립트의 `exec 2>/dev/null` 로 버렸다(`e3` · `e4` · `e7` · `e8`).
- 돌리지 않은 것: bash 5.3 · dash 0.5.13 · zsh · ksh · busybox sh · 터미널의 Ctrl+C(프로세스 그룹에 가는 SIGINT) · 터미널이 끊길 때의 SIGHUP · 대화형 셸의 작업 제어(`jobs` · `fg` · `bg`) · macOS.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/shell/syntax/06-functions-subshells-and-scope/2-summary.md` 들머리의 "서브셸에서 `trap` 이 처음 값으로 돌아가는 것과 `&` 로 띄운 작업을 기다리는 일은 08번 주제로" — 글자만 있고 링크가 없다. `../08-signals-trap-and-cleanup/2-summary.md` 로 건다.
- `languages/shell/syntax/07-strict-mode-errexit-pipefail-nounset/2-summary.md` 들머리의 "`trap … EXIT` 는 08번 주제로" — 같은 링크.
- `languages/shell/syntax/03-exit-status-and-conditionals/2-summary.md` (1)절의 시그널로 끝난 명령(143) 대목 — "시그널에 명령을 거는 `trap` 은 08번 주제".
- `languages/shell/syntax/README.md` 의 06 · 07번 줄 끝의 "08번" — 같은 링크(목록의 다른 줄은 기존 줄이라 고치지 않았다).
- `cs/os/06-signals/2-summary.md` 의 「관련 주제·근거」 — "셸에서 시그널에 명령을 거는 문법(`trap`)과 시그널로 끝날 때의 뒷정리는 `languages/shell/syntax/08-signals-trap-and-cleanup`".
- `cs/os/28-containers-namespaces-cgroups/2-summary.md` 의 「PID 1을 제대로 세운다」 — "진입 스크립트가 `exec` 로 앱에 넘기면 그 스크립트의 EXIT 트랩은 돌지 않는다 — `languages/shell/syntax/08` (2)절".
- `issue/shell/closed-pipe-sigpipe/2-summary.md` 의 "무시 상태는 자식 명령에도 이어진다" 줄 — 같은 주제 (7)절.
- `issue/shell/script-modified-while-running/2-summary.md` 의 "정리" 줄 — 같은 주제 (4)절(임시 폴더와 EXIT 트랩).

### 확인하지 못한 것

- 시그널로 끝날 때 EXIT 트랩을 bash 는 돌리고 dash 는 돌리지 않는다는 것은 실행 결과다. 두 셸의 매뉴얼에서 이 동작을 적은 문장은 찾지 못했다(bash 의 `exit` 설명은 `exit` 로 끝날 때만 적는다). dash 0.5.13 과 bash 5.3 에서 같은지는 돌려 보지 않았다.
- 이미 기다린 PID 를 다시 `wait` 한 결과(bash 기본 · dash 는 앞의 수 · `bash --posix` 는 127)도 실행 결과에만 기댄다.
- `mktemp` 가 POSIX 에 없다는 것은 POSIX.1-2024 의 유틸리티 목록과 404 로 확인했다. 다른 시스템(BSD · busybox)의 `mktemp` 가 같은 기본 이름 · 권한인지는 보지 않았다.
- 터미널의 Ctrl+C 가 셸과 앞에서 도는 명령에 함께 간다는 것은 bash 매뉴얼의 문장만 인용했다. 돌려 보지 않았다.
- 띄우자마자(0.2초를 기다리지 않고) 시그널을 보내면 결과가 흔들렸다 — bash 에서 `&` 로 띄운 `sleep` 이 SIGINT 에 130 으로 끝나고 부모의 EXIT 트랩이 한 번 더 찍힌 실행이 있었다. 띄운 쪽이 아직 시그널 처리를 바꾸기 전이었던 것으로 보이나 확인하지 않았고 글에 쓰지 않았다. 글의 스크립트는 `sleep 0.2` 뒤에 보낸다.
- "몇 초"는 `date +%s` 의 차라 초의 경계에서 1 이 다를 수 있다. 세 셸 · 여러 번의 실행에서 같은 값이 나왔다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 영문 인용 스물아홉과 받은 원문의 글자 대조(매뉴얼의 줄 나눔은 이어 붙여 대조)는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 240줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · `wait` · `kill` · `nohup` · 유틸리티 목록과 Issue 7 의 XCU 2장, Bash Reference Manual(5.3), GNU Coreutils 설명서의 `mktemp` 는 원문을 새로 받았고 이 PC의 `man bash` · `man dash` · `man mktemp` · `man 7 signal` 을 다시 읽었다. 영문 인용은 모두 원문과 글자가 같았다. 글에 실린 스크립트 여덟(`e1` ~ `e8`)은 글에서 뽑아 세 셸로 다시 돌려 적힌 출력과 같음을 보았고, `v-more` · `v-bash` 와 바꾼 질문의 답은 쓴 워커의 스크립트를 다시 돌려 글의 서술과 같음을 보았다(`v-more` 의 남은 `sleep 31` 을 찾는 줄만 PID 로 찾게 바꿔 돌렸다). 고친 것은 다섯이다. (1) "트랩은 종료 상태를 바꾸지 않고, 바꾸는 것은 `exit` 다"라던 단정을 풀었다 — `set -e` 를 켠 셸에서는 트랩 안의 실패가 종료 상태를 바꾼다(`exit 3` 이 1 이 됐다). (2) 인자 없는 `wait` 가 "언제나" 0 이라던 것을 전부 끝났을 때로 좁혔다(트랩이 걸린 시그널에 끊기면 138 이었다). (3) 따라간 무시를 받은 쪽이 되돌릴 수 없다던 것을 무시된 채 시작한 비대화형 셸로 좁혔다(무시를 건 셸의 서브셸에서는 다시 건 트랩이 돌았다). 바깥의 `trap '' TERM` 이 "모든 스크립트"를 막는다던 것도 함께 좁혔다. (4) 트랩 없는 스크립트가 그 자리에서 끝난다는 것을 SIGTERM 으로 좁혔다(셸에만 SIGINT 를 보내자 bash 는 앞에서 돌던 `sleep` 이 끝난 뒤 다음 줄로 갔다). (5) `mktemp -u` 가 안전하지 않은 까닭에 Coreutils 설명서의 근거를 달고 「확인하지 못한 것」에서 뺐다. 정답 글은 2번과 7번의 제목과 풀이, 실행 검증 표를, 단계 학습은 Q2 의 요소 하나를 같은 내용으로 맞췄다. 남은 약한 곳 — 시그널로 끝날 때의 EXIT 트랩과 `set -e` 아래 트랩 안의 실패는 실행 결과에 기댄다. `v-*` 는 글에 소스가 없어 읽는 사람이 그대로 다시 돌릴 수 없다. bash 5.3 과 dash 0.5.13, 터미널의 Ctrl+C 는 돌리지 않았다.

## 09-text-tools-grep-sed-awk-xargs — 글 도구(grep · sed · awk · xargs) (2026-12-23)

### 범위

- 글을 줄 단위로 고르고 · 고치고 · 셈한 뒤 그 결과를 다른 명령의 인자로 넘길 때 깨지는 자리: `grep`(고르는 단위 · `-c` 와 `-o` · 종료 상태 셋 · 표준의 옵션과 GNU 의 옵션) · 정규식의 두 문법(BRE · ERE · `-F` · `\+` 가 구현에 달린 것 · `\d`) · `sed`(줄마다 찍는 것 · `s` 와 `g` · 주소 · `-n` 과 `p` · `-E` · `&` 와 구분자) · `sed -i`(임시 파일과 이름 바꾸기 · 하드 링크와 심볼릭 링크 · GNU 와 FreeBSD 의 꼴) · `awk`(패턴과 동작 · 필드와 기본 구분자 · 없던 변수 · `-v` · 수 비교와 글 비교) · `xargs`(자르는 규칙 · 따옴표 · `-0` · `-I` · 빈 입력과 `-r` · 종료 상태) · 인자의 한계(`ARG_MAX` · exec · 포인터 · 인자 하나의 한계 · 나눠 돌리기와 `wc -l` 의 `total`) · `grep -l | xargs sed -i` 파이프라인.
- 문법(도구의 규칙) 쪽만 맡았다. 인자를 받아 프로그램을 실행하는 커널 쪽은 `cs/os/05` 를 가리켰고, 리눅스가 한계를 셈하는 법은 (7)절에서 근거 세 줄(execve(2) · `fs/exec.c` 의 주석 · 표준의 "implementation-defined")만 적었다.
- 제목은 목록의 "글 도구 — grep · sed · awk · xargs" 를 "글 도구(grep · sed · awk · xargs)" 로 적었다(07번의 괄호 꼴 — 제목 안에 ` — ` 가 하나 더 들어가지 않게).
- 파일: `1-question.md`(9문항) · `2-summary.md`(448줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 README 의 주제 목록에 09번 줄을 더했다.
- 10번 주제는 아직 쓰이지 않았다(글에서 "10번 주제"라고 글로만 가리키고 링크는 걸지 않았다).

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 `xargs` · `awk` · `sed` · `ARG_MAX` · `Argument list too long` · `print0` · BRE · ERE · 정규 표현식을 찾았다. 네 도구의 규칙을 설명한 주제 글은 없었다. `cs/software-design` · `cs/domain-modeling` 의 정리 글이 `grep -rl … | xargs …` 를 점검 명령으로 쓰고 있을 뿐이다.
- `issue/shell/argument-size-limit` 가 인자 하나의 한계(128KB)와 `ARG_MAX` 를 사고로 다룬다(데이터는 파일 · 표준 입력으로). (7)절 끝에서 한 줄로 가리켰고, 그 카드의 고친 꼴(`--slurpfile` 등)은 다시 쓰지 않았다. 이 글은 카드에 없는 것(한계가 exec 에 있어 내장 명령은 걸리지 않는 것 · 포인터도 세는 것 · `xargs` 가 나눠 돌리는 것과 그 부작용)을 실험으로 보였다.
- 같은 갈래가 이미 다룬 것은 다시 쓰지 않고 가리켰다: `grep` 의 종료 상태 1 을 `if` · `|| true` 로 받는 법과 `pipefail`(07번 (5) · (7)절) · `f > f` 가 파일을 비우는 것(04번 (2)절) · 따옴표 없는 `*` 가 펼쳐지는 것(02번) · 내장 명령(01번).
- `playground/rust/rust-practical/04-regex-rust` 와 `languages/js/syntax` 의 정규식 주제는 그 언어의 정규식(Perl 꼴)을 다룬다. POSIX 의 BRE · ERE 는 다루지 않아 겹치지 않는다. 가리키지 않았다.
- `cut` · `sort` · `uniq` · `tr` · `head` · `tail` 은 범위 밖으로 두었다(`cut` 은 awk 의 구분자와 견주는 한 줄에만 썼다).

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU `grep`(SYNOPSIS · DESCRIPTION · OPTIONS · EXIT STATUS · CHANGE HISTORY) · `sed`(SYNOPSIS · `-E` · `-n` · 패턴 공간의 순환 · 주소 · `s` 의 구분자와 `&` · 플래그 `g` · `n` · CHANGE HISTORY 의 Defect 528) · `awk`(`-F` · `-v` · 대입 피연산자 · `pattern { action }` · FS 의 규칙 · 초기화되지 않은 값 · 비교 규칙 · `for (variable in array)` · `ENVIRON`) · `xargs`(전문 — 자르는 규칙 · `-0` · `-I` · `-n` · `-r` · `-s` · EXIT STATUS · APPLICATION USAGE · CHANGE HISTORY 의 Defect 243) · `find`(`-exec … {} +` · `-print0` · CHANGE HISTORY). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/grep.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sed.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/awk.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/xargs.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/find.html>
- POSIX.1-2024 XBD 9장 Regular Expressions(9.3.2 의 `\?` · `\+` · `\|` 와 "undefined" · 9.3.5 의 범위 식 · 9.4.2 · 9.4.6 의 `+` · `?`) · 3.146 Filename · `<limits.h>`(`ARG_MAX` · `_POSIX_ARG_MAX` 4096 · `LINE_MAX`) · XSH `exec`(`ARG_MAX` 에 무엇을 세는가는 구현 정의 · `E2BIG`). <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap09.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/limits.h.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/functions/exec.html>
- POSIX.1-2017(Issue 7 · 2018 Edition) `xargs` · `sed` · `find` — `-0` · `-r` · `-E` 가 SYNOPSIS 에 없고 `-print0` 이 RATIONALE 에서 "not adopted" 로만 나옴을 확인했다. <https://pubs.opengroup.org/onlinepubs/9699919799/utilities/xargs.html>
- 이 PC의 `man grep`(GNU grep 3.11 — `-o` · `-r` · `-Z` · `-P` · Basic vs Extended · EXIT STATUS) · `man sed`(GNU sed 4.9 — `-i` · `-E, -r` · `--follow-symlinks`) · `man xargs`(GNU findutils 4.9.0 — `-0` · `-I` · `-n` · `-P` · `-r` · `-s` 의 기본 128KiB · EXIT STATUS) · `man 2 execve`(Limits on size of arguments and environment · `E2BIG`). 글의 GNU 인용은 여기서 글자 대조했다. `man find` · `man mawk` · `man getconf` · `man 7 regex` 는 받기만 하고 인용하지 않았다.
- GNU sed 설명서(웹 · 4.10) — `-i` 가 임시 파일을 만들고 이름을 바꾼다는 문장과 "This option implies -s". <https://www.gnu.org/software/sed/manual/sed.html>
- GNU grep 설명서(웹 · 3.12) — 판 번호와 `-o` · 종료 상태의 문장이 3.11 의 `man` 과 같은 뜻인지를 보았다. <https://www.gnu.org/software/grep/manual/grep.html>
- FreeBSD sed(1)(FreeBSD 15.2 · 2025-06-14) — SYNOPSIS 의 `[-i extension]` 과 `-I` 의 "If a zero-length extension is given, no backup will be saved". <https://man.freebsd.org/cgi/man.cgi?query=sed&sektion=1>
- 리눅스 커널 v7.0 `fs/exec.c` 의 `bprm_stack_limits()` — 스택 한도의 1/4 · 포인터를 세는 주석. <https://github.com/torvalds/linux/blob/v7.0/fs/exec.c>(원문은 raw 주소로 받았다)
- GNU findutils 설명서(웹)는 한 쪽짜리 주소가 404 였고 목차 쪽만 받았다. 인용하지 않았다.

### 돌린 실험과 돌리지 못한 것

- 환경: GNU grep 3.11 · GNU sed 4.9 · mawk 1.3.4 20240123 · GNU findutils 4.9.0 · BusyBox 1.36.1 · bash 5.2.21 · dash 0.5.12 · Ubuntu 24.04.5 LTS. 환경 변수를 비우고(`env -i`) `PATH=/usr/bin:/bin` · `LC_ALL=C` · `HOME` · `SH` 만 준 채 스크립트마다 bash 와 dash 로 돌렸다.
- 돌린 것: 고르기(`e1`) · 두 문법(`e2`) · `sed`(`e3`) · `sed -i`(`e4`) · `awk`(`e5`) · `xargs`(`e6`) · 인자의 한계와 나눠 돌리기(`e7`) · 파이프라인(`e8`) · BusyBox 의 `grep 'a\+'` · `xargs` 빈 입력 · `sed -i` · `awk` · `xargs -0` · `sed -E` / `\d` 와 `-P` / 따옴표 없는 패턴 / 로캘과 `.` / `sed` 의 여러 파일 · 번호 플래그 · 주소 범위 · `&` / awk 에 끼운 값 · `-v` 의 백슬래시 · `ENVIRON` / `xargs -n` · `-P` · `-L` · `-d` · 255 · 127 · 돌린 명령의 표준 입력 / 인자 하나의 한계(131071 · 131072) · `/bin/echo $(seq 1 N)` 이 되는 가장 큰 N 찾기 · 큰 환경 변수 · `for` · `--show-limits` / `xargs -s` / `--follow-symlinks` · `-i.bak` · 권한 / 빈 입력의 `xargs wc -l` · `xargs rm` / `find -exec`(`v-more`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`v-study`).
- 글의 출력은 틀 파일의 자리표를 실행 결과로 채워 만들었다(손으로 옮기지 않았다). "dash 도 같은 출력"이라고 적은 자리는 채우는 스크립트가 두 셸의 출력을 견줘 확인했다.
- 이 작업 환경의 대화형 셸에는 `grep` · `find` 를 다른 프로그램으로 바꿔 부르는 함수가 걸려 있었다. 실험은 `env -i` 와 `PATH=/usr/bin:/bin` 으로 띄운 새 셸에서 돌려 배포판의 GNU grep · GNU find 가 돌았음을 `--version` 으로 확인했다.
- 돌리지 않은 것: gawk(설치되어 있지 않다) · BSD · macOS 의 `sed` 와 `xargs` · busybox 의 나머지 동작 · GNU grep 3.12 · GNU sed 4.10 · 다른 스택 한도에서의 `/bin/echo` 경계(`getconf ARG_MAX` 가 두 배가 되는 것만 보았다) · 4KiB 가 아닌 쪽 크기의 커널.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/shell/syntax/04-pipes-redirection-and-file-descriptors/2-summary.md` 의 「어디서 틀리나」 `sort f > f` · `grep -v x f > f` 대목 — "`sed -i` 가 이 문제를 어떻게 피하는가(새 파일로 바꿔 놓는다)는 09번 (4)절". `../09-text-tools-grep-sed-awk-xargs/2-summary.md` 로 건다.
- `languages/shell/syntax/07-strict-mode-errexit-pipefail-nounset/2-summary.md` (7)절의 `grep` 의 1 대목 — "`grep` 의 종료 상태 셋과 `xargs` 의 123 은 09번 (1) · (6)절".
- `languages/shell/syntax/03-exit-status-and-conditionals/2-summary.md` 「용어 풀이」의 "확장 정규식" 줄 — "BRE 와 ERE 의 차이는 09번 (2)절".
- `languages/shell/syntax/02-quoting-and-expansion-order/2-summary.md` 의 경로 이름 확장 대목 — "따옴표 없는 `grep` 패턴이 펼쳐지는 예는 09번 (2)절".
- `languages/shell/syntax/01-command-lookup-path-and-builtins/2-summary.md` 의 내장 명령 대목 — "내장 명령은 exec 를 거치지 않아 인자의 한계에 걸리지 않는다 — 09번 (7)절".
- `issue/shell/argument-size-limit/2-summary.md` 의 「핵심 문장」 첫 줄 — "한계가 exec 에 있다는 것과 `xargs` 가 나눠 돌리는 것은 `languages/shell/syntax/09-text-tools-grep-sed-awk-xargs` (7)절".
- `cs/os/05-fork-exec-wait/2-summary.md` 의 exec 대목 — "exec 에 건네는 인자와 환경의 크기 한계(`ARG_MAX` · `E2BIG`)를 셸에서 만나는 자리는 `languages/shell/syntax/09` (7)절".
- `cs/software-design/20-oop-fundamentals` · `cs/domain-modeling/02 · 04 · 07` 등의 점검 명령(`grep -rl … | xargs …`) — 링크보다는 Fable 검증 작업에서 "빈칸 든 경로 · 맞는 파일이 없을 때"를 볼 자리다(09번 (8)절이 근거).

### 확인하지 못한 것

- 리눅스가 포인터를 센다는 것은 커널 v7.0 의 `fs/exec.c` 주석과 실행 결과(글자의 합 + 8 × 인자 수가 2096820 일 때까지 됐다)로 보았다. 이 PC의 커널은 배포판의 7.0.0-44 이고, 받은 소스는 상류의 v7.0 태그다 — 배포판이 이 함수를 고쳤는지는 보지 않았다. 경계의 정확한 수는 환경 변수의 크기에 따라 달라져 글에 싣지 않았다.
- GNU xargs 가 명령을 돌린 횟수(16 · 4)와 마지막 `total`(114)은 실행 결과다. 버퍼 128KiB 는 매뉴얼의 문장이고, 그 버퍼에서 16 · 4 가 나오는 셈은 따로 맞춰 보지 않았다. `find -exec … {} +` 가 4번 돌린 까닭(GNU find 의 묶음 크기)은 매뉴얼에서 찾지 않았다 — 표준의 "aggregated into sets" 와 실행 결과만 적었다.
- BRE 의 `\+` 를 BusyBox 가 ERE 의 뜻으로 읽는 것 · BusyBox 의 `sed -i` 가 하드 링크를 옛 내용에 남기는 것 · 빈 입력에 한 번 도는 것은 실행 결과에만 기댄다(BusyBox 의 문서는 열지 않았다).
- FreeBSD 의 `sed -i ''` 는 매뉴얼의 SYNOPSIS 와 `-I` 의 문장으로만 적었다. 돌려 보지 않았다. macOS 의 `sed` 는 출처를 열지 않아 글에 적지 않았다.
- GNU grep 이 `\d` 를 숫자로 읽지 않는다는 것은 3.11 의 실행 결과다(경고 없이 맞는 줄이 없었다). 다른 판에서 경고를 내거나 다르게 읽는지는 보지 않았다.
- `cut -d' '` 가 빈칸 하나하나를 구분자로 센다는 것은 실행 결과만 적었다(POSIX 의 `cut` 은 열지 않았다).
- `sed -i` 로 바뀐 파일을 열어 둔 프로세스가 옛 내용을 본다는 것(단계 학습의 바꾼 질문 Q4)은 셸의 `exec 3< f` 로 한 번 본 것이다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 큰따옴표로 적은 영문 인용 마흔과 받은 원문의 글자 대조(줄 나눔은 이어 붙여 대조)는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 280줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 `grep` · `sed` · `awk` · `xargs` · `find` · XBD 9장 · 3장 · `<limits.h>` · `exec`, Issue 7 의 `sed` · `xargs` · `find`, GNU sed 설명서(4.10) · GNU grep 설명서(3.12) · FreeBSD sed(1) · 커널 v7.0 의 `fs/exec.c` 는 원문을 새로 받았고 이 PC의 `man grep` · `man sed` · `man xargs` · `man 2 execve` 를 다시 읽었다. 영문 인용은 모두 원문과 글자가 같았다. 글에 실린 스크립트 여덟(`e1` ~ `e8`)은 글에서 뽑아 bash 와 dash 로 다시 돌려 적힌 출력과 같음을 보았고, `v-more` 와 바꾼 질문의 답은 쓴 워커의 스크립트를 다시 돌려 글의 서술과 같음을 보았다. 고친 사실은 여덟이다. (1) `sed … > f.tmp && mv f.tmp f` 에서 일어나는 일이 `-i` 와 "같다"던 것을 풀었다 — 권한은 이어지지 않는다(755 가 644 가 됐다). (2) awk 의 필드끼리는 수로 비교한다던 것을 수 꼴의 필드로 좁혔다(`10 9x` 는 글로 비교했다). (3) 리눅스의 한계가 스택 한도의 1/4 이라던 것에 위 6MiB · 아래 128KiB 의 끝을 더했다(스택 한도 256KB 와 64MB 로 돌려 확인). (4) `-I{}` 가 줄 앞의 빈칸을 버리고 따옴표는 여전히 읽는다는 것을 더했다. (5) `xargs` 가 멈추는 것이 255 일 때뿐인 듯 적은 정답의 문장에 시그널과 실행하지 못한 때를 더했다. (6) 보통 글자 앞의 백슬래시가 "undefined" 라는 문장에 따로 정한 예외가 있음을 적었다. (7) `find … -exec grep … {} +` 는 찾은 파일이 하나뿐이면 `grep -r` 과 달리 파일 이름을 붙이지 않음을 적었다. (8) `find … -exec sed … {} +` 를 "표준으로만" 적은 꼴이라던 것을 고르고 넘기는 자리로 좁혔다(`-i` 는 표준에 없다). 단계 학습은 바꾼 질문 셋(Q3 · Q7 · Q8)이 원래 질문에 없는 지식(`s` 의 번호 플래그 · 스택 한도 · `pipefail`)을 물어 같은 요소를 묻는 것으로 바꾸고 답을 돌려 확인했다. 남은 약한 곳 — BusyBox 의 동작과 `cut` 의 구분자는 실행 결과에만 기댄다. FreeBSD 의 `sed -i ''` 는 매뉴얼만 읽었다. `v-more` 는 글에 소스가 없어 읽는 사람이 그대로 다시 돌릴 수 없다. gawk · BSD 의 도구는 돌리지 않았다.

## 10-posix-sh-vs-bash-and-shellcheck — POSIX sh 와 Bash · shellcheck (2026-12-23)

### 범위

- 이식성과 정적 검사: 스크립트를 누가 읽는가(첫 줄의 `#!` · `sh 파일` · `. 파일` · 첫 줄 없는 파일) · `sh` 로 불린 bash 와 POSIX 모드(확장은 꺼지지 않는다) · 같은 줄을 bash · dash · BusyBox 의 `sh` 에 주었을 때 틀리는 세 꼴(그 줄만 실패 · 거기서 끝남 · 0 으로 다른 답) · `echo` 와 `printf` · shellcheck(출력 읽는 법 · 등급 넷 · 종료 상태) · 셸을 정하는 차례와 `sh` 가 표준의 `sh` 라는 것(`pipefail` 로 본 "표준에 있다 ≠ 내 `sh` 가 받는다") · 경고를 끄는 범위(지시문 · `-S` · `.shellcheckrc` · 선택 검사) · 검사가 보지 못하는 것(문자열 속의 코드 · 도구의 옵션 · 값)과 `sh -n` · 대상 셸에서 돌려 보기.
- 문법(언어) 쪽만 맡았다. 첫 줄을 읽어 프로그램을 고르는 커널 쪽은 execve(2) 의 두 문장만 적고 `cs/os/05` 를 가리켰다.
- 이 갈래의 마지막 주제다. 들머리에 "뒤로 넘기는 것은 없다"고 적었다.
- 파일: `1-question.md`(9문항) · `2-summary.md`(449줄) · `3-answer.md` · `4-study.md`(절 8개 + 통합) · `metadata.md`. 갈래 README 의 주제 목록에 10번 줄을 더했다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `cs/` · `languages/` · `playground/` · `issue/` 에서 shellcheck · bashism · `/bin/sh` · dash · POSIX 모드 · 셔뱅을 찾았다. 이식성이나 정적 검사를 설명한 주제 글은 없었다. `languages/ts/syntax` 의 몇 편이 스크립트 예에 `# shellcheck disable=SC2086` 주석을 쓰고 있을 뿐이고, `cs/os/28` · `cs/reliability/14` 는 `/bin/sh -c` 를 컨테이너의 PID 1 문제로 다룬다(겹치지 않는다).
- 범위의 큰 부분은 같은 갈래의 01 ~ 09번이 이미 다뤘다 — 문법 하나하나가 `sh` 에서 어떻게 되는가(`[[` 03번 · `&>` · `<<<` 04번 · 배열 · `${x/…}` 05번 · `local` 06번 · `pipefail` 07번 · EXIT 트랩 08번 · `sed -i` 와 `grep` 의 옵션 09번)와 POSIX 모드에서 바뀌는 자리(01번 (3)절 · 07번 (4)절 · 08번 (6)절). 이 글은 그것들을 다시 설명하지 않고 한 표((3)절)에 모아 가리켰고, 앞 주제에 없는 것 — 누가 읽는가 · POSIX 모드가 확장을 끄지 않는다는 것 · 틀리는 꼴의 분류 · `echo` · shellcheck — 으로 범위를 좁혔다.
- `#!/usr/bin/env bash -e` 가 인자를 하나로 넘기는 것은 07번의 「더 들어가면」에 있어 다시 쓰지 않았다.
- `checkbashisms` 는 이 PC에 없어 다루지 않았다(데비안 정책 문서의 문장에 이름으로만 나온다). ksh · zsh · macOS 의 `sh` 도 범위 밖으로 두었다.

### 연 출처

모두 2026-12-23 에 원문을 받아 읽었다.

- POSIX.1-2024(Issue 8) XCU 2장 Shell Command Language — 2.1(첫 줄이 `#!` 이면 "unspecified") · 2.2.4 Dollar-Single-Quotes(이 판에 들어와 있음) · 2.4 Reserved Words(`[[` · `function` 등이 예약어로 읽힐 때 "unspecified") · 2.9.1.4 Command Search and Execution(결과가 정해지지 않은 이름의 표에 `local` · `source` · `ENOEXEC` 일 때 셸로 읽는 것) · 2.9.2 의 `pipefail`. <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- POSIX.1-2024 XCU `sh`(APPLICATION USAGE 의 `sh -n` · `sh` 의 경로를 가정하지 말라는 문장) · `echo`(OPERANDS · APPLICATION USAGE · RATIONALE). <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sh.html> · <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/echo.html>
- POSIX.1-2024 XSH `exec`(RATIONALE 의 셸 스크립트 실행) · XCU `printf` · `command` · XCU 1장 — 받아 읽었고 인용하지 않았다.
- 이 PC의 `man bash`(5.2 — INVOCATION 의 "invoked as sh" · `--posix` · COMMAND EXECUTION 의 실행 파일 꼴이 아닌 파일 · `echo` 와 `xpg_echo`) · `man dash`(0.5.12 — DESCRIPTION · `echo [-n] args...`) · `man 2 execve`(Interpreter scripts). 글의 인용은 여기서 글자 대조했다(줄 나눔과 붙임표는 이어 붙여 대조).
- Bash 설명서(웹 · Edition 5.3) 6.11.2 Bash POSIX Mode — "in areas where the Bash default differs". 이 PC의 bash 는 5.2 다. <https://www.gnu.org/software/bash/manual/bash.html>
- Debian Policy Manual 4.7.4.1 의 10.4 Scripts — `/bin/sh` 에 기대도 되는 것(POSIX.1-2017 + `echo -n` · `test -a/-o` · `local` · `kill -s` · `trap` 의 숫자)과 `checkbashisms` · `posh` · "use /bin/bash". <https://www.debian.org/doc/debian-policy/ch-files.html>
- shellcheck: 공식 저장소의 릴리스 목록(`gh api` — 가장 새 것이 v0.12.0, 2026-12-03 게시) · v0.12.0 태그의 `shellcheck.1.md`(전문 — 옵션 · FORMATS · DIRECTIVES · RC FILES · RETURN VALUES) · `CHANGELOG.md`(v0.12.0 의 SC3040 · SC3003) · `README.md` · 위키의 SC2148 · SC2155 · SC2164 · SC3010 · SC3037 · SC3040 · SC3043 · SC2310 · SC2312 · Directive · Ignore · Optional. <https://github.com/koalaman/shellcheck> · <https://www.shellcheck.net/wiki/>
- 인용한 shellcheck(1) 의 문장은 원문의 마크다운 표시(`*sh*` · 백틱)를 뺀 글자로 대조했다.
- 열지 못한 것: Ubuntu 위키의 DashAsBinSh(404) · Alpine 위키(403). 그래서 "어느 배포판의 `sh` 가 무엇이다"는 이 PC에서 본 것(`/bin/sh` → dash)만 적었다. 위키의 SC2086 쪽은 받은 날 본문이 비어 있었다(인용하지 않았고, 그 번호의 설명은 도구가 찍은 문구만 썼다).

### 돌린 실험과 돌리지 못한 것

- 환경: bash 5.2.21 · dash 0.5.12(`/bin/sh`) · BusyBox 1.36.1 · shellcheck 0.12.0 · Ubuntu 24.04.5 LTS. 환경 변수를 비우고(`env -i`) `PATH` · `LC_ALL=C` · `HOME` 만 준 채 스크립트마다 bash 와 dash 로 돌렸다.
- shellcheck 는 이 PC에 깔려 있지 않아, 공식 저장소의 v0.12.0 릴리스에 딸린 리눅스 x86_64 실행 파일(압축 파일의 sha256 `28827970d4166f58329182a0593f506ea54b40e34f18414ff43392baff9dc754`)을 저장소 밖 임시 자리에 받아 PATH 앞에 두고 썼다. sudo 와 Docker 는 쓰지 않았다.
- 돌린 것: 누가 읽는가(`e1`) · POSIX 모드(`e2`) · 세 셸(`e3`) · `echo`(`e4`) · 첫 검사(`e5`) · 셸 정하기(`e6`) · 끄기(`e7`) · 한계(`e8`) · BusyBox 의 `[[` 패턴과 `-s busybox` / 구문 오류 앞의 줄 / 선택 검사의 수와 SC2310 / 종료 상태 2 · 3 · 4 / `-f diff` · `json1` · 등급 이름 / `-x` / `sh` 로 불린 bash 의 `echo` · `xpg_echo` / `command -v sh` · `getconf PATH` / `-s dash` 와 `local` / 확장자 / `$'…'` / `env` 로 부른 첫 줄 없는 파일 / `dash -n` 과 배열 / 첫 명령 앞의 지시문 / SC2155 / `--norc` / `SHELLCHECK_OPTS`(`v-more`) · 단계 학습의 바꾼 질문에 적은 답 여덟(`v-study`).
- 글의 출력은 틀 파일의 자리표를 실행 결과로 채워 만들었다(손으로 옮기지 않았다). "dash 도 같은 출력"과 "다른 줄만"은 채우는 스크립트가 두 셸의 출력을 견줘 만들었다.
- shellcheck 에 넣는 본보기 스크립트는 영문만 썼다. `LC_ALL=C` 에서 한글이 든 줄을 찍게 하니 이 실행 파일이 `commitBuffer: invalid argument` 로 끝났기 때문이다(매뉴얼은 C 로캘에서 UTF-8 로 낸다고 적는다 — 어긋남. 글에는 싣지 않았다).
- 돌리지 않은 것: `checkbashisms` · `posh` · ksh · zsh(이 PC에 없다) · macOS 와 BSD 의 `sh` · 0.5.12 보다 새 dash · bash 가 `/bin/sh` 인 배포판(bash 로 가는 링크를 임시 폴더에 만들어 대신 보았다) · 다른 판의 shellcheck · 병합 전 검사에 실제로 건 것.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 넣으면 좋은 한 줄이다.

- `languages/shell/syntax/03-exit-status-and-conditionals/2-summary.md` 「어디서 틀리나」 4번의 "(10번 주제)" — `../10-posix-sh-vs-bash-and-shellcheck/2-summary.md` 로 건다((3)절 — dash 에서 `[[` 가 127 로 실패하고 조건 자리에서 0 으로 끝나는 것).
- `languages/shell/syntax/04-pipes-redirection-and-file-descriptors/2-summary.md` 「어디서 틀리나」 4번의 "(10번 주제)" — 같은 글의 (3)절(`&>` 가 0 으로 다른 답을 내는 꼴).
- `languages/shell/syntax/07-strict-mode-errexit-pipefail-nounset/2-summary.md` 들머리의 "정적 검사는 10번 주제로" 와 (5)절의 `pipefail` 대목 — (6)절(검사는 통과하고 `sh` 는 거절한 것) · (7)절(SC2310 선택 검사).
- `languages/shell/syntax/08-signals-trap-and-cleanup/2-summary.md` · `09-text-tools-grep-sed-awk-xargs/2-summary.md` 들머리의 "10번 주제로 넘어간다" — 이 글로 건다. 09번의 것은 "표준에 없는 옵션을 미리 잡는 정적 검사"라고 적혀 있는데, 이 글 (8)절의 결론은 **shellcheck 가 도구의 옵션(`grep -P` · `sed -i ''`)은 잡지 못했다**는 것이다 — 링크를 넣을 때 그 문장을 함께 봐야 한다(Fable 검증 작업의 몫).
- `languages/shell/syntax/01-command-lookup-path-and-builtins/2-summary.md` 「용어 풀이」의 POSIX 모드 줄 — "이 모드가 확장 문법을 끄지 않는다는 것은 10번 (2)절".
- `languages/shell/syntax/02-quoting-and-expansion-order/2-summary.md` 의 `$'…'` 대목 — "표준(2024)에는 있고 dash 0.5.12 에는 없는 것을 검사가 통과시키는 예는 10번 (6)절".
- `cs/os/05-fork-exec-wait/2-summary.md` 의 exec 대목 — "첫 줄의 `#!` 와 `sh 파일` 로 읽는 셸이 달라지는 것은 `languages/shell/syntax/10` (1)절".
- `languages/ts/syntax/35 · 36 · 41 · 43 · 44` 의 `# shellcheck disable=SC2086` 주석 — 링크보다는 그 지시문의 범위(다음 명령 하나)를 설명하는 자리로 이 글 (7)절을 가리킬 수 있다.
- `languages/README.md` 에는 `shell` 갈래의 줄이 아직 없다(이 주제의 일이 아니라 적어만 둔다).

### 확인하지 못한 것

- shellcheck v0.12.0 의 동작(번호 · 등급 · `sh` 에서 `pipefail` 과 `$'…'` 를 경고하지 않는 것)은 그 판의 실행 결과와 변경 기록에 기댄다. 다른 판은 돌리지 않았다. "3000번대가 이식성 경고"라는 것은 매뉴얼과 위키가 `disable=SC3000-SC4000` 을 "compatibility warnings" 를 끄는 꼴로 적은 것과 실행 결과로 보았고, 번호의 대역을 정의한 문서는 찾지 않았다.
- `-s dash` 가 `set -o pipefail` 을 경고하지 않는 까닭은 shellcheck 의 소스에서 확인하지 않았다. dash 의 소스에 이 옵션과 `$'…'` 가 0.5.13 에는 있고 0.5.12 에는 없다는 것만 두 태그의 파일로 보았다(0.5.13 은 돌리지 않았다).
- shellcheck 가 외부 도구의 옵션을 보지 못한다는 것은 `grep -P` 와 `sed -i ''` 두 줄의 실행 결과다. 0.12.0 의 변경 기록에는 도구의 옵션을 보는 검사(`cp -r` 의 SC2336)가 하나 있으므로 "하나도 보지 않는다"고는 적지 않았다.
- BusyBox 1.36.1 의 `[[ ab == a* ]]` 가 패턴으로 맞춘다는 것 · BusyBox 의 `sh` 가 받는 문법의 목록은 실행 결과에만 기댄다(BusyBox 의 문서는 열지 않았다). shellcheck 의 SC2330 과 어긋난 까닭도 보지 않았다.
- 첫 줄 없는 파일을 dash 와 `env` 가 "bash 가 아닌 셸"로 읽었다는 데까지만 보았다. 대조 때 이 PC에서 `/proc/$$/exe` 로 보니 둘 다 `/usr/bin/dash` 였다(글에는 싣지 않았다).
- bash 가 `/bin/sh` 인 시스템은 임시 폴더의 링크(`sh` → bash)로 흉내 냈다. 실제 그런 배포판에서 돌린 것이 아니다.
- 데비안 정책 문서는 `/bin/sh` 에 기대도 되는 것을 POSIX.1-2017 로 적는다(글은 POSIX.1-2024 를 기준으로 썼다). 인용은 정책 문서의 글자 그대로이고, 원문의 각주 번호는 인용에서 뺐다.
- 가지가 하나도 돌지 않은 `if` 의 종료 상태가 0 이라는 것(정답 1)은 실행 결과와 03번 주제에 기댄다. 이 글에서 표준의 그 문장을 다시 인용하지는 않았다.
- `languages/` 는 검사기의 `--all` 이 보지 않는다. 번호 일치(질문 9 = 정답 9) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다 · `material_errors` 는 09번과 똑같이 제목의 경로 꼴 넷만 걸렸다) · 언어 태그 없는 울타리 0 · 상대 링크의 실재 · 큰따옴표로 적은 영문 인용 서른 남짓과 받은 원문의 글자 대조는 따로 대조했다.

### 출처 대조

다른 워커가 2026-12-23 에 정리 글 · 정답 글 · 단계 학습의 사실을 불릿과 표의 줄로 세어 약 230줄(글끼리 되풀이된 것 포함) 대조했다. POSIX.1-2024 의 XCU 2장 · `sh` · `echo`, Bash 설명서(5.3), Debian Policy Manual 4.7.4.1, shellcheck v0.12.0 의 `shellcheck.1.md` · 변경 기록 · 위키 다섯 쪽, dash 의 소스(0.5.12 · 0.5.13)는 원문을 새로 받았고 이 PC의 `man bash` · `man dash` · `man 2 execve` 를 다시 읽었다. 영문 인용은 원문이나 도구가 찍은 글과 같았다. shellcheck 실행 파일도 릴리스에서 다시 받아(sha256 이 위와 같다) 글에 실린 스크립트 여덟(`e1` ~ `e8`)을 글에서 뽑아 bash 와 dash 로 돌려 적힌 출력과 같음을 보았고, `v-more` 와 `v-study` 는 쓴 워커의 스크립트를 다시 돌려 같음을 보았다. 고친 사실은 여덟이다. (1) 세 셸의 표에 든 문법을 표준이 모두 열어 둔 자리로 적은 것을 갈랐다 — `[[` · `local` · `source` 만 그렇고, 배열과 `<<<` 는 표준의 구문 오류이며, `&>` 와 `{1..3}` 은 dash 가 표준대로다. (2) 셸을 모르면 "셸에 달린 조언을 하지 않는다"던 것을 고쳤다(bash 의 산술 경고 `SC2079` 가 나왔다). (3) `.shellcheckrc` 를 찾는 자리에 홈과 `$XDG_CONFIG_HOME` 을 더했다. (4) `-P` 가 "GNU grep 에만" 있다던 것을 GNU 의 확장으로 좁혔다. (5) shellcheck 가 도구의 옵션을 보지 못한다던 것에 `cp -r` 의 `SC2336` 을 적었다. (6) 따옴표 없는 변수를 "통째로" 경고한다던 것을 좁혔다(`x=1; echo $x` 는 조용했다). (7) `echo` 에 XSI 의 규칙을 더했다. (8) `#!` 첫 줄을 주석으로 넘기는 것을 POSIX 층에 둔 표의 칸을 구현으로 고쳤다. 추론으로 적었던 dash 의 판 차이는 소스로 확인한 문장으로 바꿨다. 단계 학습은 답을 그대로 말하던 힌트 셋(Q6 · Q7 · Q8)을 고쳤다. 남은 약한 곳 — BusyBox 의 동작은 1.36.1 의 실행 결과에만 기댄다. dash 0.5.13 은 돌리지 않았다. `v-more` 는 글에 소스가 없어 읽는 사람이 그대로 다시 돌릴 수 없다.
