# 로드맵의 새 주제 — languages-go 기록

새 주제를 쓸 때마다 절을 하나씩 덧붙인다. 기존 글은 고치지 않고, 넣을 링크는 여기에만 적는다.

## 53-database-sql-pool-tx-and-context — `database/sql` 의 풀 · 트랜잭션 · context (2026-12-31)

### 범위

- `sql.DB` 가 연결을 언제 여는가(`Open` 과 `Ping`), 연결이 풀로 돌아오는 때(`Rows` 를 다루는 법 일곱 가지 · 상한에서의 대기), 풀의 설정 넷과 `DBStats`, 트랜잭션이 연결 하나만 쓴다는 것과 `tx` 를 연 채 부르는 `db`, `defer tx.Rollback()` 의 꼴과 `ErrTxDone` · 끝내지 않은 트랜잭션, context 가 미치는 세 자리(풀 대기 · 실행 중인 문장 · `BeginTx` 의 context), 끊긴 연결(`SetConnMaxLifetime` · `ErrBadConn` 재시도와 트랜잭션 안에서 다시 하지 않는 것).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(395줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 절의 골격과 제목의 꼴(`# go/syntax/53 — …`)은 이 갈래의 기존 주제(34 · 47)를 따랐다. 분량은 이 작업의 기준(정리 글 300 ~ 450줄)을 따라 기존 주제(700 ~ 1300줄)보다 짧다. 별표는 핵심 줄에만 두었다.
- 질문 글은 `## 질문` 아래 번호 한 줄 꼴(`1. (유형) …`)로 썼고 환경과 경계의 말은 `## 실행 환경` 절에 두었다(질문의 몸에 붙지 않게).
- 이 갈래의 첫 단계 학습(`4-study.md`)이다. 꼴은 `cs/os/28` 과 `languages/c/syntax/58` 을 따랐다.
- 영역 목록(`languages/go/syntax/README.md`)에 53번 줄을 더했다. 같은 글의 「뺀 것과 이유」 표는 아직 `database/sql` 을 "필요해지는 시점에 별도 주제로"라고 적는다 — 목록의 줄만 더하는 것이 이 작업의 범위라 고치지 않았다.
- 목록의 선행 칸은 34 하나로 적었다. 작업 목록이 함께 적은 49(`testing`)는 글의 선행 줄에만 두었다 — 이 편의 내용이 49번에 기대는 데는 없다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` · `issue/` · `project/` 에서 `database/sql` · `sql.DB` · `BeginTx` · `SetMaxOpenConns` · `ConnMaxLifetime` 을 찾았다. 이 패키지를 주제로 다룬 글은 없었다.
- `cs/database/21-connection-pooling` 이 풀의 크기 · 수명 규칙 · 풀 교착을 언어와 상관없이 다룬다(예는 HikariCP 와 node-postgres). 크기를 정하는 법과 수명 값의 계산은 다시 쓰지 않고 가리켰다. 이 편은 같은 현상이 `database/sql` 의 API 에서 어떤 꼴로 나오는지만 실험으로 적었다.
- `cs/database/24-transaction-boundaries-in-app-code` 가 트랜잭션 경계(프록시 · 전파 · 롤백 규칙)를, `cs/database/13` · `14` 가 트랜잭션과 격리 수준의 뜻을 다룬다. 가리키기만 했다.
- `cs/ops-patterns/deadline-propagation` 3절이 취소가 DB 서버에 전해지는 길을 다루고 이 패키지 문서의 문장("Drivers that do not support context cancellation …")을 이미 인용한다. 서버 쪽 이야기는 그 글을 정본으로 가리키고, 이 편은 클라이언트 쪽에서 그 문장이 실제로 어떻게 보이는지만 돌렸다.
- `languages/go/syntax/34`(context)와 `47`(HTTP 클라이언트의 연결 재사용)이 정의한 낱말 — 취소의 전파 · `DeadlineExceeded` · `WithoutCancel` · 연결을 풀로 돌려준다는 것 — 은 다시 정의하지 않고 가리켰다.
- `languages/go/syntax/45` 가 `sql.NullInt64` 의 JSON 동작을 다룬다. `NULL` 과 `Scan` 은 이 편의 범위에서 빼고 「더 들어가면」에서 가리켰다.
- 준비된 문장 · SQL 주입(`cs/security/18-injection`) · `Scanner`/`Valuer` 는 범위(풀 · 트랜잭션 · context) 밖이라 한 줄씩만 두었다.

### 연 출처

기준일 2026-12-31 에 받은 것이다.

- Go 공식 문서 Accessing relational databases 묶음 — Opening a database handle(핸들이 풀을 대표한다 · `Ping` · 자원 해제) · Managing connections(설정 넷의 설명 · "similar to acquiring a lock or semaphore" · 유휴 2 · 전용 연결) · Executing transactions(`Commit` 실패 때 결과를 버리라는 문장 · `BEGIN`/`COMMIT` 을 직접 쓰지 말라는 것 · `tx` 안의 `db` 호출 · `defer tx.Rollback()` 예) · Canceling in-progress operations · Querying for data(`defer rows.Close()` 의 문단) · 묶음의 들머리 · change-data · prepared-statements · sql-injection(뒤의 셋은 받아 두고 근거로 쓰지 않았다). <https://go.dev/doc/database/>
- `go doc database/sql` 과 `go doc database/sql/driver`(툴체인 1.27.1) — `Open` · `DB` · 설정 넷 · `DBStats` · `BeginTx` · `Tx` · `ErrTxDone` · `ErrNoRows` · `Rows.Close` · `Row.Scan` · `DB.Conn` · `driver.ErrBadConn` · `SessionResetter` · `Validator` · `QueryerContext`.
- 같은 판의 소스 `src/database/sql/sql.go` · `ctxutil.go` — `defaultMaxIdleConns` · `maxBadConnRetries` 와 `retry` · `conn` 의 풀 대기 · `Tx.awaitDone` 과 `keepConnOnRollback` · `Tx.Commit` 의 두 갈래 · `Rows.awaitDone` · `Row.Scan` 의 `defer r.rows.Close()` · `ctxDriverStmtQuery`.
- 툴체인의 `api/go1.N.txt` — 메서드와 `DBStats` 의 칸이 들어온 판(1.1 · 1.2 · 1.5 · 1.6 · 1.8 · 1.9 · 1.10 · 1.11 · 1.15 · 1.22).
- Go 릴리스 기록 — 최신 판 `go1.27.5`(`go.dev/VERSION`)와 1.27.1 ~ 1.27.5 의 고친 패키지 목록. <https://go.dev/doc/devel/release>

### 돌린 실험과 돌리지 못한 것

- 환경: `go1.27.1 linux/amd64`. 진짜 DB 와 드라이버 없이 `database/sql/driver` 를 구현한 가짜 드라이버(`fake` 패키지 — 연 수 · 닫은 수 · 커밋 수 · 롤백 수를 센다)를 `sql.OpenDB` 로 끼웠다. 새 의존성은 없다.
- 돌린 것: `t53pool`(Open 과 Ping · 결과를 다루는 법 일곱 × 쿼리 5번 · 상한 2 에서의 대기) · `t53idle`(동시 8 × 5판을 설정 다섯으로) · `t53tx`(`tx` 와 `db` 의 연결 번호와 보이는 값 · 커밋 뒤의 연산 · 끝내지 않은 트랜잭션 셋 · 상한 1 의 교착) · `t53ctx`(드라이버 둘의 타임아웃 · `BeginTx` 의 context 취소를 `SessionResetter` 유무로 · 문장에만 준 타임아웃) · `t53bad`(수명 · 끊긴 연결의 재시도 · 트랜잭션 안의 끊긴 연결) · `t53late`(늦게 돌아온 `Rows` 를 20번씩 세 차례) · 단계 학습의 바꾼 질문 Q2 · Q3 · Q4 의 답.
- 되풀이: `t53late` 를 뺀 여섯 프로그램은 스물다섯 번씩 돌려 출력이 같았다. `go vet` 은 조용했다.
- 출력에서 바꾼 것: 표 꼴의 블록은 탭을 공백으로 바꿔 열을 맞췄다. (6)절의 둘째 `Resetter` 덩이는 달라진 한 줄만 실었다.
- 실행마다 달랐던 것: context 를 보지 않는 드라이버가 1초 뒤에 돌려준 `Rows` 를 읽은 결과. `t53late` 의 60번 가운데 59번이 행 하나 · 에러 없음, 1번이 행 0 · `context deadline exceeded` 였다. 행을 읽고 나서 `rows.Err()` 를 보는 다른 꼴의 프로그램으로는 30번 가운데 5번이 행 하나 · `context deadline exceeded` 였다. 글에는 60번의 수만 적고 출력 블록에는 넣지 않았다.
- 돌리지 않은 것: 진짜 DB 와 진짜 드라이버(Docker 를 쓰지 않는 조건) · `SetConnMaxIdleTime` · `db.Conn` · 준비된 문장 · 격리 수준을 준 `BeginTx` · 정리 글 「문법 — 형태」의 조각 · 질문 10번의 핸들러 조각과 고친 꼴 · 최신 판 1.27.5(이 PC 의 툴체인은 1.27.1).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/go/syntax/47-net-http-client-reuse-timeouts-and-closing-body/2-summary.md` 「관련 자료」 — "같은 구조(읽고 닫아야 연결이 풀로 돌아온다)가 DB 접근에도 있다 — `../53-database-sql-pool-tx-and-context/`".
- `languages/go/syntax/34-context-cancellation-deadlines-and-values/2-summary.md` 「관련 자료」 — "취소가 DB 호출에 미치는 세 자리는 53번".
- `cs/ops-patterns/deadline-propagation/2-summary.md` 3절의 `database/sql` 문장("Drivers that do not support context cancellation …") 옆 — "클라이언트 쪽에서 이 문장이 어떻게 보이는지는 `languages/go/syntax/53-database-sql-pool-tx-and-context` (6)절".
- `cs/database/21-connection-pooling/2-summary.md` 「적용」의 언어별 설정 절들(Java · TS) 뒤나 「관련 주제·근거」 — "Go 의 `database/sql` 에서의 같은 설정과 기본값(상한 없음 · 유휴 2)은 `languages/go/syntax/53-…`".
- `languages/go/syntax/README.md` 「뺀 것과 이유」 표의 `crypto/*`·`database/sql`·`text/template` 줄 — `database/sql` 은 53번으로 썼다고 고친다.

### 확인하지 못한 것

- 이 편의 수치는 가짜 드라이버로 본 패키지의 동작이다. 진짜 드라이버(pgx · go-sql-driver/mysql 등)가 취소를 서버에 어떻게 전하는지, 문장이 실패한 트랜잭션을 이어 쓸 수 있는지, `ErrBadConn` 을 언제 돌려주는지는 확인하지 않았고 글에도 "드라이버마다 다르다"로만 적었다.
- 취소된 트랜잭션의 연결을 닫는 것(`SessionResetter` 와 `Validator` 가 둘 다 있어야 남긴다)과 취소 뒤 `Commit` 이 `ErrTxDone` 으로 오는 것은 1.27.1 의 소스와 관찰이다. 문서가 약속한 것은 "롤백한다 · `Commit` 이 에러를 돌려준다"까지다.
- 유휴 연결을 뒤에서 닫는 고루틴(`connectionCleaner`)이 언제 도는지는 캐지 않았다. 수명 실험은 닫힌 수(`MaxLifetimeClosed=1`)만 봤다.
- `languages/` 는 검사기 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 이름 없는 울타리 0 · 상대 링크의 실재 · 정답 글로 가는 링크 0 은 따로 대조했다. `check_question_form.py --all` 은 이 폴더를 본다(PASS).

### 출처 대조

정리 글의 사실 문장과 표의 줄 약 220개를 `go doc`(1.27.1) · 같은 판의 소스 · `api/go1.N.txt` · 새로 받은 Go 공식 문서 다섯 쪽과 릴리스 기록으로 대조했고, 인용은 모두 글자가 같았다. 프로그램 일곱을 다시 지어 돌려 출력 블록이 모두 같았고(결정적인 다섯은 스물다섯 번씩), 가짜 드라이버로 시험 하나를 더 했다. 고친 것은 정리 글 여섯 곳과 질문 · 정답 · 단계 학습의 세 곳이다 — ① `defer cancel()` 뒤 돌려준 `Rows` 를 "읽지 못한다"고 단정한 것(곧바로 읽으면 2000번 가운데 1999번이 읽혔다) ② 끝내지 않은 트랜잭션을 패키지가 롤백하지 않는다는 말에 취소되는 context 의 예외가 빠진 것(취소하니 `InUse` 3 이 0 이 됐다. 질문 6의 조건에도 `context.Background()` 를 적었다) ③ 핵심 문장 2의 같은 예외 ④ 늦게 돌아온 `Rows` 의 결과에 셋째 꼴(행 하나를 읽고도 에러)이 있는 것 ⑤ 끊긴 연결의 재시도에서 둘째 시도가 새 연결을 연 까닭 ⑥ 47번을 "읽거나 닫아야"로 옮긴 것 ⑦ 정답 10이 행이 없는 404 갈래도 연결이 샌다고 한 것(첫 `Next` 가 `false` 면 저절로 닫힌다) ⑧ 정답 10에서 `db` 로 읽은 값과 `INSERT` 실패 뒤의 커밋을 DB 와 상관없이 단정한 것. 1.27.1 과 1.27.5 의 `sql.go` · `ctxutil.go` · `convert.go` · `driver/driver.go` · `driver/types.go` 를 받아 견주니 같아서, 그 항목을 "확인하지 못한 것"에서 뺐다. 남은 약한 곳은 진짜 DB 와 드라이버를 돌리지 않은 것, 질문 10의 핸들러가 읽어서 푼 조각이라는 것이다.
