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

## 54-log-slog-structured-logging — `log/slog` 구조 로그 (2026-12-31)

### 범위

- 로그 한 줄이 `Logger` → `Record` → `Handler` 로 가는 길과 내장 핸들러 셋(기본 · `TextHandler` · `JSONHandler`)의 출력, 값의 종류마다의 표기와 줄바꿈이 든 메시지, 키-값 인자의 짝(`!BADKEY`)과 `go vet` 의 검사, 레벨(정수 · 최소 레벨 · `LevelVar` · 꺼진 줄에서도 계산되는 인자와 `LogValuer`), `With` 와 `WithGroup`(새 로거 · 그룹에 들어가는 범위 · 겹친 키), context 와 래퍼 핸들러(`Handle` 만 다시 쓴 꼴이 `With` 뒤에 사라지는 것), 출력을 바꾸는 자리(`LogValuer` 가 불리는 범위 · `ReplaceAttr` · `AddSource` 와 감싼 도우미), 기본 로거와 `log` 패키지의 다리(`SetDefault` · `SetLogLoggerLevel` · `NewLogLogger` · 먼저 꺼내 둔 로거), 로그를 남기는 함수의 시험(`bytes.Buffer` · `DiscardHandler` · `testing/slogtest` 가 보는 범위).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(450줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 절의 골격 · 제목의 꼴 · 질문 수 · 별표의 쓰임은 같은 브랜치의 53번을 따랐다. 「세 층」 표의 넷째 줄은 53번의 「드라이버」 자리에 「핸들러」를 두었다.
- 「이 판」 「실행마다 달라지는 항목」 같은 절 이름은 이 갈래의 기존 글이 쓰는 이름 그대로 두었다.
- 영역 목록(`languages/go/syntax/README.md`)에 54번 줄을 더했다. 선행 칸은 작업 목록대로 34 · 49 다(34 는 context 의 값, 49 는 하위 시험과 병렬 시험에 실제로 기댄다). 같은 글의 「버전 기준」 표는 `log/slog` 를 1.21 의 줄에서 38번 주제에 붙여 두었다 — 목록의 줄만 더하는 것이 이 작업의 범위라 고치지 않았다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` · `issue/` · `opensource/` 에서 `slog` · `구조 로그` · `구조화 로그` · `structured log` 를 찾았다. `log/slog` 를 주제로 다룬 글은 없었다(걸린 것은 `syslog` · `translog` 같은 다른 낱말과, `go vet` 분석기 목록의 한 줄 · 다른 도구의 소스에 나온 `slog.Debug` 한 줄이다).
- `cs/reliability/15-logging` 이 구조 로그를 쓰는 까닭 · 상관 ID · 레벨 · 샘플링 · 비동기 쓰기를 언어와 상관없이 다룬다(예는 Java 의 SLF4J · Logback). 다시 쓰지 않고 가리켰다. 「메시지는 고정하고 바뀌는 값은 필드로」는 그 글 2절을 가리키는 한 문장만 두었다.
- `cs/software-design/17-error-messages-and-log-level-policy` 가 레벨의 정책과 로그 주입(실험 C)을 다룬다. 로그 주입이라는 문제는 가리키기만 하고, 이 편은 내장 핸들러 셋이 줄바꿈을 어떻게 적는지만 돌렸다.
- `cs/reliability/17`(분산 추적) · `55`(로그를 모으고 쌓는 쪽) · `cs/security/26`(보안 로그와 감사)은 관련 자료와 경계에서 가리켰다.
- `languages/go/syntax/34` (4)절이 context 의 값과 키의 타입을, `18` 이 임베딩의 승격을, `45` 가 `encoding/json` 의 수 · 겹친 키(v1 은 뒤의 것 · v2 는 에러)를 정의한다. 다시 정의하지 않고 가리켰다. 겹친 키는 `slog` 가 낸 줄을 두 판으로 읽은 결과만 실었다.
- 핸들러를 처음부터 쓰는 법 · `MultiHandler` · 속도와 할당은 범위를 좁혀 「더 들어가면」에 한 줄씩만 두었다.

### 연 출처

기준일 2026-12-31 에 받은 것이다.

- `go doc -all log/slog` 와 `go doc testing/slogtest`(툴체인 1.27.1) — 패키지 문서 전체(레벨 · 그룹 · context · `Attr` 과 `Value` · `LogValuer` · 감싼 출력 메서드 · `Record` 다루기 · 성능의 절), `Handler` 인터페이스의 규칙, `HandlerOptions`, `Logger.Log` 의 인자 규칙, `SetDefault` · `SetLogLoggerLevel` · `NewLogLogger` · `DiscardHandler` · `LevelVar` · `slogtest.Run`.
- 같은 판의 소스 `src/log/slog/` — `record.go`(`badKey` 와 `argsToAttr`) · `logger.go`(`SetDefault` 가 `log` 의 출력과 플래그를 바꾸는 것 · `handlerWriter.Write` 가 `Enabled` 가 거짓이면 쓰지 않는 것 · `Logger.With`) · `handler.go`(`defaultHandler` 가 줄을 `log` 에 넘기는 것 · `Enabled` 가 다리의 레벨을 보는 것 · `HandlerOptions`) · `json_handler.go` 와 `text_handler.go` 의 `Handle` 문서(값의 표기 · 따옴표) · `level.go`(레벨의 수와 `String`) · `value.go`(`Resolve`).
- `go tool vet help slog` — 분석기가 보는 두 가지.
- 툴체인의 `api/go1.N.txt` — 패키지 1.21 · `SetLogLoggerLevel` 1.22 · `DiscardHandler` 1.24 · `GroupAttrs` 1.25 · `NewMultiHandler` 1.26.
- Go 릴리스 노트 1.21(새 패키지 `log/slog` · `testing/slogtest`) · 1.22(`vet` 의 새 경고 · `SetLogLoggerLevel` · `slogtest.Run`) · 1.24 · 1.25 · 1.26 의 `log/slog` 절, 1.23 · 1.27 은 받아서 `log/slog` 절이 없음을 확인했다. <https://go.dev/doc/go1.21> 등
- Go 블로그 "Structured Logging with slog"(2023-08-22) — 표준 라이브러리에 넣은 까닭과 레벨이 정수라는 설명. <https://go.dev/blog/slog>
- 공식 핸들러 안내서 "A Guide to Writing slog Handlers" — "Handlers are free to reorder or de-duplicate the attributes". <https://github.com/golang/example/blob/master/slog-handler-guide/README.md>
- Go 릴리스 기록 — 최신 판 `go1.27.5`(`go.dev/VERSION`)와 1.27.1 ~ 1.27.5 의 고친 패키지 목록(`log/slog` 없음). 1.27.5 태그의 `src/log/slog` 열 파일을 받아 1.27.1 과 견줬다(같음). <https://go.dev/doc/devel/release>
- 툴체인의 Go 명세(`doc/go_spec.html`) 「Calls」 — 인자가 호출 전에 계산된다는 문장.

### 돌린 실험과 돌리지 못한 것

- 환경: `go1.27.1 linux/amd64`. 새 의존성은 없다(표준 라이브러리만).
- 돌린 것: `t54path`(같은 호출의 세 핸들러 · 값의 종류 일곱 · 줄바꿈이 든 값과 메시지) · `t54args`(인자의 짝 일곱 꼴과 `go vet`) · `t54level`(레벨의 수 · 옵션 `nil` · `LevelVar` · 꺼진 줄의 인자 세 꼴) · `t54with`(`With` · `Group` · `WithGroup` · 겹친 키) · `t54dup`(겹친 키의 줄을 `encoding/json` 과 `encoding/json/v2` 로 읽기) · `t54ctx`(내장 핸들러 · `Handle` 만 다시 쓴 래퍼 · 네 메서드 래퍼 · 취소된 context) · `t54redact`(`LogValuer` 의 여덟 꼴 · `ReplaceAttr` 의 호출 · `AddSource` 와 감싼 도우미) · `t54bridge`(`SetDefault` 전후의 `log.Printf` · `SetLogLoggerLevel` 셋 · `NewLogLogger`) · `t54early`(패키지 변수로 먼저 꺼낸 로거) · 시험 패키지 `t54test`(버퍼로 받는 시험 · `DiscardHandler` · `slogtest.Run` 을 두 래퍼에 · `With` 뒤에도 요청 번호가 붙는지 보는 시험) · 질문의 꼴대로 쓴 `t54q`(1 · 2 · 9번) · `t54q8`(8번과 키 이름으로 가리는 `ReplaceAttr`) · `t54q10`(10번을 HTTP 없이 줄인 꼴) · 단계 학습의 바꾼 질문 Q3 의 컴파일 에러.
- 되풀이: 프로그램 아홉은 스물다섯 번씩 돌려 출력이 같았다(`t54path` 는 시각이 든 세 줄을 빼고 견줬다). 시험 패키지는 여섯 번 돌려 결과가 같았다(`TestRequestIDSurvivesWith/Embedded` 의 실패는 글이 보이려는 것이다).
- 출력에서 바꾼 것: 시각 칸은 `ReplaceAttr` 로 뺐고 `log` 의 시각은 플래그로 껐다. `AddSource` 의 경로는 파일 이름만 남겼다. 절마다 필요한 줄만 골라 실었고 시험 출력은 하위 시험의 `PASS` 줄을 빼고 시각을 `…` 로 줄였다.
- 글에 싣지 않은 것: 시각이 든 실제 출력 줄(시각의 꼴은 패키지 문서의 예로 보였다) · 할당 수 재기(`testing.AllocsPerRun` 으로 네 꼴이 모두 0 이 나와 견줄 것이 없어 실험에서 뺐다).
- 돌리지 않은 것: 여러 고루틴이 함께 쓰는 로거의 줄 섞임 · 속도 · `MultiHandler` · `GroupAttrs` · 남이 쓴 핸들러 · 로그 수집기가 겹친 키를 읽는 법 · 정리 글 「문법 — 형태」의 조각 · 질문 10번의 조각 그대로(HTTP 서버)와 고친 꼴 전체 · 최신 판 1.27.5(이 PC 의 툴체인은 1.27.1).

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/go/syntax/34-context-cancellation-deadlines-and-values/2-summary.md` 「관련 자료」 — "context 의 값이 로그 줄에 실리는 자리(그리고 저절로는 실리지 않는 것)는 `../54-log-slog-structured-logging/` (5)절".
- `languages/go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/2-summary.md` 「관련 자료」 — "로그를 남기는 함수의 시험과 `testing/slogtest` 는 54번 (7)절".
- `languages/go/syntax/46-net-http-server-servemux-patterns-handler-and-middleware/2-summary.md` 의 미들웨어 로그 절이나 「관련 자료」 — "요청마다의 로거와 `Server.ErrorLog` 에 주는 `slog.NewLogLogger` 는 54번".
- `languages/go/syntax/53-database-sql-pool-tx-and-context/2-summary.md` 맨 끝의 선행 줄 위나 「관련 자료」 — "다음 편 54번(`log/slog`)".
- `cs/reliability/15-logging/2-summary.md` 2절(구조화 로그)의 Spring Boot 줄 뒤나 「관련 주제·근거」 — "Go 의 표준 구조 로그 `log/slog` 에서의 같은 이야기(인자의 짝 · 겹친 키 · context)는 `languages/go/syntax/54-log-slog-structured-logging`".
- `cs/software-design/17-error-messages-and-log-level-policy/2-summary.md` 실험 C(로그 주입)의 "JSON 같은 구조화 로그는 인코더가 개행을 이스케이프하므로" 옆 — "Go 의 `slog` 는 기본 핸들러가 메시지의 줄바꿈을 그대로 낸다 — `languages/go/syntax/54-…` (1)절".
- `languages/go/syntax/README.md` 「버전 기준」 표의 1.21 줄(`log/slog` 의 주제 칸이 38) — `log/slog` 는 54번으로 썼다고 고친다.

### 확인하지 못한 것

- 겹친 키를 그대로 내는 것 · 기본 핸들러가 메시지의 줄바꿈을 그대로 내는 것 · 먼저 꺼낸 기본 로거가 `SetDefault` 뒤에 `log` 의 다리로 가는 것 · 다리의 레벨이 낮으면 줄이 사라지는 것은 1.27.1 의 소스와 관찰이다. 문서가 약속한 것은 "기본 핸들러는 줄을 `log` 패키지에 넘긴다" · "`SetDefault` 뒤 `log` 의 출력은 `SetLogLoggerLevel` 의 레벨로 그 핸들러에 간다"까지다.
- 내장 핸들러가 레코드 하나를 잠금 안에서 한 번에 쓴다는 것은 문서의 문장으로만 적었고 여러 고루틴으로 돌려 보지 않았다.
- `go test` 가 스스로 돌리는 `vet` 검사에 `slog` 분석기가 드는지는 확인하지 않았고 글에도 적지 않았다. 글의 진단은 `go vet` 을 직접 돌린 것이다.
- `LogAttrs` 가 더 빠르다는 것은 문서의 말로만 적었다(할당 수는 이 PC 의 작은 실험에서 차이가 보이지 않았다).
- 로그 수집기가 겹친 키 · 나노초 정수 · `!BADKEY` 를 어떻게 다루는지는 어느 수집기로도 확인하지 않았다.
- `languages/` 는 검사기 `check_notes.py --all` 이 보지 않는다. 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 이름 없는 울타리 0 · 상대 링크의 실재 · 정답 글로 가는 링크 0 · 출력 블록의 줄이 돌린 출력에 있는지는 따로 대조했다. `check_question_form.py --all` 은 이 폴더를 본다(PASS).

### 출처 대조

정리 글의 사실 문장과 표의 줄 약 200개를 `go doc`(1.27.1) · 같은 판의 소스 · 툴체인의 `api/go1.N.txt` · `go tool vet help slog` · 새로 받은 릴리스 노트 일곱 · 릴리스 기록 · 블로그 · 핸들러 안내서로 대조했고, 영문 인용은 글자가 같았다. 1.27.1 과 1.27.5 의 `log/slog` 소스 열 파일도 새로 받아 견주니 같았다. 프로그램 아홉과 질문 꼴의 셋 · 시험 패키지를 다시 돌려 출력 블록이 같았고(그 가운데 여덟과 `t54q` 는 스물다섯 번씩), 반례를 찾는 프로그램 셋을 더 썼다. 사실을 바로잡은 것은 셋이다 — ① `TextHandler` 가 구조체를 `fmt.Sprint` 의 글자로 적는다는 것(문서의 말은 그렇지만 이 판의 소스는 `%+v` 이고, 글의 출력도 칸 이름이 붙은 `%+v` 의 꼴이다. 정리 글 두 곳 · 정답 1 · 8) ② `LogValue` 가 줄을 적을 때만 불린다는 것(`With` 에 넘기면 내장 핸들러 셋 모두 그 자리에서 부른다. 정리 글 · 정답 4 · 단계 학습 Q4) ③ `ReplaceAttr` 가 줄마다 속성 수만큼 불린다는 것(`With` 로 붙인 속성은 `With` 때 한 번만 거친다). 그 밖에 질문 4 의 이끄는 문장이 (가)가 찍히지 않음을 미리 말하던 것, 단계 학습 Q5 의 힌트가 다른 질문을 가리키던 것, Q6 의 힌트가 답을 말하던 것을 고쳤고, 정답 10 에 `http.ListenAndServe` 의 에러를 버리는 것을 더했다(포트가 찬 자리에서 돌려 종료 코드 0 을 봤다). 남은 약한 곳은 질문 10 의 고친 꼴 전체를 돌리지 않은 것, 줄바꿈 · 겹친 키 · 다리의 동작이 문서의 약속이 아니라 이 판의 관찰이라는 것이다.

## 55-fuzzing-and-coverage — 퍼징과 커버리지 (2026-12-31)

### 범위

- 퍼즈 테스트의 꼴과 규칙(`FuzzXxx` · `f.Add` · `f.Fuzz` · 인자의 타입 · 규칙을 어겼을 때 누가 알리나), `-fuzz` 없는 `go test` 가 돌리는 것(시드만 · 하위 테스트의 이름), `-fuzz` 를 켠 실행(패키지 하나의 퍼즈 테스트 하나 · `-fuzztime` 과 `-timeout` · 로그 줄), 실패 입력과 두 말뭉치(`testdata/fuzz` 의 파일 꼴 · 빌드 캐시의 `fuzz` 폴더 · `go clean -fuzzcache`), 워커가 프로세스라는 것에서 나오는 것(준비 코드의 횟수 · 다시 나오지 않는 실패 · `t.Skip`), `go test -cover` 가 세는 것(문장 · 프로파일의 줄 · 모드 셋 · 조건식 안의 갈림 · 1.27.1 의 문장 수 결함), 패키지의 경계(`./...` 의 줄 · `-coverpkg` · `go build -cover` 와 `GOCOVERDIR` · 퍼징이 닿은 곳을 보는 법).
- 파일: `1-question.md`(10문항 — 소스는 질문마다 그 몸 안에) · `2-summary.md`(453줄) · `3-answer.md` · `4-study.md`(절 7개 + 통합 · 새 질문 없음) · `metadata.md`.

### 꼴에서 정한 것

- 절의 골격 · 제목의 꼴 · 질문 수 · 별표의 쓰임은 같은 브랜치의 53 · 54번을 따랐다. 「세 층」 표는 셋으로 두고 둘째 줄의 이름을 「표준 라이브러리와 `go` 명령의 계약」으로 넓혔다(이 주제의 규칙 절반이 `go help testflag` 에 있다).
- 낱말은 `cs/testing/22` 를 따랐다 — 퍼징 · 말뭉치 · 시드 · 타깃 · 오라클. 「테스트」는 그 글과 영역 목록의 표기를 따랐다(54번은 「시험」이라고 썼다).
- 영역 목록(`languages/go/syntax/README.md`)에 55번 줄을 더했다. 분류는 「관용구」(52번 도구와 같은 자리), 선행 칸은 작업 목록대로 34 · 49 다 — 이 편이 실제로 기대는 것은 49(하위 테스트 · `-run`)이고 34 는 이 묶음(53 ~ 55)을 읽는 자리를 나타낸다.

### 이미 있어 뺀 것과 가리킨 글

- 쓰기 전에 `languages/` · `cs/` · `playground/` 에서 `퍼징` · `fuzz` · `coverprofile` · `GOCOVERDIR` 을 찾았다. Go 의 퍼징 · 커버리지 명령을 주제로 다룬 글은 `languages/` 에 없었다(49번 맨 끝의 「퍼징은 이 묶음 밖」 한 줄뿐).
- `cs/testing/22-fuzzing-and-sanitizers`(이 작업의 다른 브랜치에서 쓰여 `origin/main` 에 있다)가 커버리지 유도 · 말뭉치 · 오라클 · 타깃이 갖출 것을 다루고, Go 퍼징으로 「같은 엔진, 오라클만 바꾸기」 실험(패닉만 보는 타깃과 왕복 성질을 건 타깃 · 실패 입력이 회귀 테스트로 도는 것)과 멈춘 타깃이 60초에야 실패로 나오는 것을 이미 돌렸다. 그래서 이 편은 **범위를 좁혔다** — 오라클과 타깃을 짜는 법은 쓰지 않고 가리켰고, 멈춘 타깃의 시한도 그 글의 결과를 가리키는 한 문장만 두었다. 이 편이 새로 돌린 것은 Go 도구의 규칙 쪽이다(시드의 타입 · 시드 없는 테스트 · `-fuzz` 가 맞아야 하는 수 · 말뭉치 파일의 꼴과 두 자리 · 워커 프로세스).
- `cs/testing/16-coverage-and-its-limits` 가 라인 · 분기 · 조건 커버리지의 뜻과 한계를 JaCoCo 로 다룬다. 수치의 뜻과 목표 수치의 논의는 쓰지 않고 가리켰다. 이 편은 Go 가 문장을 센다는 것과 그 결과(`||` · `&&` 안의 갈림이 보이지 않음)만 돌렸다. 조건을 바꿔도 통과하는 것은 한 번 보이고 `cs/testing/15`(변이 테스트)를 가리켰다.
- `cs/testing/14`(속성 기반 테스트)는 타깃에 넣을 성질의 정본으로 가리켰다. `cs/testing/23`(CI 에서 무엇을 언제 돌리나)은 경계에서 가리켰다.
- `languages/go/syntax/49`(하위 테스트 · `-run`) · `50`(`-benchtime` 의 `Nx`) · `52`(`go vet`) · `10`(UTF-8)이 정의한 낱말은 다시 정의하지 않고 가리켰다.

### 연 출처

기준일 2026-12-31 에 받은 것이다.

- `go doc -all testing`(1.27.1) — 「Fuzzing」 절 · 「Skipping」 절의 `t.Skip` 예 · `F` · `F.Add` · `F.Fuzz` 의 문서(허용 타입 · 타깃 안에서 쓸 수 있는 메서드 · 인자를 고치지 말 것).
- `go help testflag` · `go help test` · `go help cache` · `go help clean` · `go help build` — `-fuzz` · `-fuzztime` · `-fuzzminimizetime` · `-parallel` · `-cover` · `-covermode` · `-coverpkg` · `-coverprofile` · `-timeout` · `-list` 의 설명, 퍼즈 캐시와 `-fuzzcache`.
- `go tool cover -help` · `go tool covdata`(하위 명령의 목록).
- 공식 문서 "Go Fuzzing" — 규칙 · 두 실행 방식 · 로그 줄의 뜻 · 실패 입력 · 말뭉치 파일의 꼴 · 용어. <https://go.dev/doc/security/fuzz/> · 튜토리얼 <https://go.dev/doc/tutorial/fuzz>(받아서 명령의 꼴만 견줬다)
- 공식 문서 "Coverage profiling support for integration tests" — `go build -cover` · `GOCOVERDIR` · `covdata` · 패닉이면 데이터를 잃는다는 FAQ. <https://go.dev/doc/build-cover>
- Go 블로그 "The cover story"(2013-12-02) — 소스를 고쳐 계측한다는 것 · 모드 셋 · `f() && g()` 를 따로 계측하지 않는다는 것. <https://go.dev/blog/cover> · "Code coverage for Go integration tests"(2023-03-08) <https://go.dev/blog/integration-test-coverage>
- 릴리스 노트 1.2(커버리지) · 1.18(퍼징 · 캐시에 크기 제한이 없다는 것) · 1.20(`go build -cover` · `runtime/coverage`) · 1.22(테스트 없는 패키지의 0.0%) · 1.24(`tests` 분석기와 `go test` 의 `vet`) · 1.27(`cover` 절에는 응답 파일 한 줄뿐). 1.19 · 1.21 · 1.23 · 1.25 · 1.26 은 받아서 퍼징 · 커버리지의 변경이 적혀 있지 않음을 확인했다.
- 릴리스 기록 — 최신 판 `go1.27.5`(`go.dev/VERSION`)와 1.27.2 의 「the cover tool」 버그 수정. <https://go.dev/doc/devel/release> · "Go Toolchains" <https://go.dev/doc/toolchain>(`go` · `toolchain` 줄과 `GOTOOLCHAIN`)
- 같은 판의 소스 — `src/testing/fuzz.go`(`seed#N` 이름 · 타깃 안에서 `*F` 메서드를 부를 때의 패닉 문구) · `src/internal/fuzz/encoding.go`(`go test fuzz v1`) · `src/cmd/go/internal/test/test.go`(`-fuzz` 와 함께 못 쓰는 플래그 · 퍼징에 시한을 걸지 않는다는 주석 · 계측에서 빼는 패키지) · `src/cmd/cover/cover.go`(`codeRanges` · `mergeRangesWithinStatements`).
- `golang/go` 저장소(`gh api`) — `go1.27.0` · `go1.27.2` · `go1.27.5` 태그의 `src/cmd/cover/cover.go` 의 블롭 해시(1.27.0 = 1.27.1, 1.27.2 = 1.27.5), `go1.27.5` 태그의 `src/internal/fuzz` · `src/testing` · `src/cmd/covdata` · `src/internal/coverage/cfile` 의 해시를 이 툴체인과 견줌(`cmd/cover/cover.go` · `testing/testing.go` 와 그 테스트 파일만 다름), 커밋 `cba008453e`(2026-02-13, 주석 줄을 덩이에서 빼기)와 `ce0ff94df1`(2026-10-01, 나눈 덩이의 문장 수)의 메시지, `go1.26.0` 의 `cover.go`(`codeRanges` 없음).
- 툴체인의 Go 명세(`doc/go_spec.html`) 「Logical operators」.

### 돌린 실험과 돌리지 못한 것

- 환경: `go1.27.1 linux/amd64`, 논리 코어 24. 빌드 캐시는 실험용 폴더로 따로 두었다. 새 의존성은 없다. (6)절의 둘째 판과 재확인에는 `GOTOOLCHAIN=go1.27.5` 로 받은 툴체인을 썼고 끝난 뒤 지웠다.
- 돌린 것: `t55clip`(시드만 도는 실행 · 퍼징으로 찾은 두 결함과 그 사이의 `go test` · 다시 켠 퍼징 · 고친 뒤의 하위 테스트 넷 · 캐시의 파일과 `go clean -fuzzcache` · `-fuzztime` 의 횟수 꼴 · `-parallel=1` · `-timeout` 과 함께 · `-run='FuzzClip/seed#1'`) · `t55rules`(틀린 시드 타입 · 받지 못하는 타입 · 시드 없는 테스트 · `-fuzz` 가 둘에 맞을 때 · 패키지 여럿 · `-coverprofile` 과 `-cpuprofile` · `-cover` 와 함께) · `t55setup`(준비 코드의 횟수와 PID · 손으로 쓴 말뭉치 파일 넷 · `t.Skip`) · `t55state`(패키지 변수에 기댄 타깃) · `t55cover`(두 경우의 테스트와 프로파일 · 모드 셋 · 100% 와 잘못 고친 조건 · `./...` · `-coverpkg` · `go build -cover` 의 실행 넷과 `covdata percent` · `textfmt` · 시드만의 커버리지와 캐시의 입력을 옮긴 뒤) · `t55gap`(빈 줄과 주석으로 갈린 덩이 — 두 판) · `t55q10`(질문 10번의 스크립트).
- 되풀이: 결함 둘을 캐시를 비우고 다섯 번씩 퍼징했다(열 번 모두 실패를 찾음 · 남긴 입력은 매번 다름). `-fuzz` 에 `-cover` 를 붙인 실행은 다섯 번 모두 87.5% 였다. 커버리지와 오류 문구는 1.27.5 로 다시 돌려 같았다.
- 출력에서 바꾼 것: 스택 추적과 임시 경로 · 빈 줄을 뺐고, `covcounters` 파일 이름의 해시와 PID 는 글에 싣지 않았다. 절마다 필요한 줄만 골랐다.
- 돌리지 않은 것: 2분 남짓을 넘는 퍼징 · 결함을 고친 뒤의 10번 스크립트(③) · `-fuzzminimizetime` 의 값 바꾸기 · `file2fuzz` · `runtime/coverage` · `covdata merge` · `-race` 와 함께 하는 퍼징 · `amd64` 밖의 플랫폼 · 1.27.0 · 정리 글 「문법 — 형태」의 조각.

### 넣을 링크

기존 글은 고치지 않았다. 아래는 그 영역의 검증 브랜치가 병합된 뒤 넣으면 좋은 한 줄이다.

- `languages/go/syntax/49-testing-table-driven-t-run-cleanup-and-parallel/2-summary.md` 맨 끝의 「퍼징(`FuzzXxx`·`f.Add`)은 같은 `testing` 패키지지만 이 묶음 밖이다」 줄 — "→ `../55-fuzzing-and-coverage/`".
- `languages/go/syntax/50-benchmarks-testing-b-and-reading-profiles/2-summary.md` 「관련 자료」 — "`-fuzztime` 의 `Nx` 와 커버리지 프로파일은 55번".
- `languages/go/syntax/52-tools-gofmt-vet-build-tags-embed-and-escape-analysis/2-summary.md` 의 `go vet` 절이나 「관련 자료」 — "`go test` 가 돌리는 `vet` 이 퍼즈 테스트의 시드 타입을 잡는 예는 55번 (1)절".
- `languages/go/syntax/54-log-slog-structured-logging/2-summary.md` 맨 끝의 선행 줄 위 — "다음 편 55번(퍼징과 커버리지)".
- `cs/testing/22-fuzzing-and-sanitizers/2-summary.md` 의 「실험: 같은 엔진, 오라클만 바꾸기 — Go 퍼징」 아래나 「관련 주제·근거」 — "Go 에서 퍼징을 켜는 규칙(시드만 도는 평소의 `go test` · 패키지 하나의 타깃 하나 · 두 말뭉치의 자리)은 `languages/go/syntax/55-fuzzing-and-coverage`".
- `cs/testing/16-coverage-and-its-limits/2-summary.md` 의 「도구·필터 차이로 수치가 흔들림」 장애 시나리오나 「관련 주제·근거」 — "Go 의 `-cover` 는 문장을 세고, 같은 소스가 툴체인의 판(1.27.1 과 1.27.5)에 따라 다른 수치를 낸 예가 `languages/go/syntax/55-fuzzing-and-coverage` (6)절".
- `languages/go/syntax/README.md` 「뺀 것과 이유」 표에는 퍼징이 없다 — 고칠 것 없음.

### 확인하지 못한 것

- **이 브랜치에는 `cs/testing/22` 와 `cs/testing/23` 폴더가 없다**(브랜치가 그 글들이 병합되기 전의 `main` 에서 갈라졌다). 이 편과 영역 목록의 줄이 그 두 폴더로 가는 링크는 `origin/main` 에는 있는 자리이고, 이 브랜치 안에서는 닿지 않는다. `main` 과 합쳐지면 닿는다. 그 밖의 상대 링크는 모두 실재한다.
- `-fuzz` 에 `-cover` 를 붙였을 때 찍히는 `coverage: 87.5%` 가 어느 프로세스의 무엇을 센 것인지는 문서에서 찾지 못했다. 글에는 본 수와 「찾지 못했다」를 함께 적었다.
- 워커가 프로세스라는 것은 `-parallel` 의 설명(「subprocesses」)과 PID 다섯 개의 관찰이다. 지휘하는 프로세스가 준비 코드를 돈다는 것은 줄 수(워커 넷 + 하나)로 미루어 적었다.
- 타깃 한 번의 시한(문서의 1초와 이 판의 60초)은 이 편에서 돌리지 않았고 `cs/testing/22` 의 결과를 가리켰다.
- `-timeout` 이 퍼징을 끊지 않는다는 것은 `-fuzztime=4s -timeout=1s` 와 `-fuzztime=3s -timeout=1s`, `-fuzztime` 없이 `-timeout=2s`(2분 남짓 뒤 손으로 끊음)의 세 실행과 소스의 주석이다. 문서의 문장으로는 찾지 못했다.
- 1.27.1 의 문장 수 결함은 1.27.1 과 1.27.5 두 판으로만 돌렸다. 1.27.0 은 `cover.go` 의 해시가 1.27.1 과 같다는 것까지만 확인했고 돌리지 않았다. 1.27.2 ~ 1.27.4 도 해시(1.27.2 = 1.27.5)로만 확인했다.
- 캐시의 `fuzz` 폴더를 CI 에서 보존하는 방법은 어느 CI 로도 돌려 보지 않았다.
- `languages/` 는 검사기 `check_notes.py --all` 이 보지 않는다(PASS 수는 901 그대로). 번호 일치(질문 10 = 정답 10) · 단계 학습의 꼴(검사기의 `study_errors` 를 직접 불러 오류 0 — 절 이름이 정리 글의 제목과 같은지도 이 함수가 본다) · 언어 이름 없는 울타리 0 · 상대 링크(위의 둘 말고 실재) · 정답 글로 가는 링크 0 · 영문 인용의 글자(받은 원문에서 찾음)는 따로 대조했다. `check_question_form.py --all` 은 이 폴더를 본다(PASS).

### 출처 대조

정리 글의 사실 문장과 표의 줄 약 170개를 새로 받은 공식 문서 셋(Go Fuzzing · 통합 테스트 커버리지 · Go Toolchains) · 블로그 둘 · 릴리스 노트 여섯 · 릴리스 기록 · `go doc testing` 과 `go help`(1.27.1) · 같은 판의 소스 · `golang/go` 의 커밋 둘로 대조했고, 영문 인용은 글자가 같았다. `cover.go` 가 1.27.0 = 1.27.1, 1.27.2 = 1.27.5 이고 `internal/fuzz` · `testing/fuzz.go` · `cmd/covdata` 가 1.27.1 과 1.27.5 에서 같은 것도 해시로 다시 봤다. 패키지 여섯과 10번의 스크립트를 다시 돌려, 커버리지의 수치와 프로파일 · 오류 문구 · 준비 코드의 줄 수는 글과 같았고 퍼징이 남긴 입력은 글의 말대로 달랐다. 사실을 바로잡은 것은 넷이다 — ① 타깃의 인자가 구조체면 `go test` 가 실행 중에 패닉이라는 것(기본의 `go test` 는 시드 타입의 어긋남과 똑같이 `vet` 에서 빌드 실패이고, 패닉은 `-vet=off` 일 때다. 1.27.5 도 같다. 정리 글 (1) · 금지 사례 표 · 정답 2 · 단계 학습 Q2) ② 타깃 안에서는 `*testing.T` 의 메서드만 쓴다는 것(문서는 `F.Failed` 와 `F.Name` 을 예외로 둔다) ③ `-coverpkg` 를 주면 수치가 오른다는 것(바로 앞의 예가 100% 에서 42.1% 로 내려간다) ④ 정답 1 의 「세 입력」(서로 다른 입력은 둘이다). 질문 3 의 (라)와 `go test -list` 를 새로 돌려 결과를 넣었다. 그 밖에 단계 학습 Q10 의 힌트가 증상과 줄을 짝지어 답을 말하던 것, 질문 글의 「실행 환경」이 3번과 10번의 답을 말하던 것, 단계 학습 Q8 의 바꾼 질문에 조각의 수가 없어 답이 하나로 정해지지 않던 것을 고쳤다. 남은 약한 곳은 `-fuzz` 에 `-cover` 를 붙인 수의 뜻을 모르는 것, 10번의 고친 꼴 전체를 돌리지 않은 것, `-timeout` 이 퍼징을 끊지 않는 것이 문서의 약속이 아니라 이 판의 관찰과 소스라는 것이다.
