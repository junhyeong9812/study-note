# history/database/99-그-뒤 — 정답

## 정답

### 1. 베타에 있던 기능이 정식판에 없다

- 2026-09-24 의 Beta 4 안내문은 "Changes Since Beta 3" 목록에 "Revert SQL/PGQ (property graph query) support." 와 "Revert online enabling and disabling of data checksums." 를 적었다 — 두 기능은 19 에 들어가지 않았다.
- PostgreSQL 19 는 2026-11-19 에 정식 출시됐고, 2026-12-10 기준 그 정식판에 SQL/PGQ 와 온라인 체크섬 전환은 없다 — 계획의 두 기능을 19 로는 쓸 수 없다.
- 되돌린 까닭으로 안내문은 이렇게 적었다 — "the community chose to remove some features from the PostgreSQL 19 release so they can be potentially be included in a later major release after more time working through the community development and review process".
- 안내문은 이것들이 "a later major release" 에 들어갈 수도 있다("potentially")고만 적었다 — 20 에 들어간다는 약속이 아니다.
- 근거: 「PostgreSQL 19 — 2026-09-20 에는 베타였다 (2026-05 ~ 08)」

### 2. EA 표기가 사라진 것과 GA · 트랙은 다른 일

- 2026-12-10 에 26.10.0 의 노트를 같은 URL 로 다시 여니 제목이 "Changes in MySQL 26.10.0 (2026-10-20)" 로 바뀌어 있었고, 본문에도 26.10 노트 색인에도 "Early Access" 라는 문자열이 없다.
- 그러나 노트는 26.10.0 을 "General Availability" 라고도, Innovation 이라고도 부르지 않는다 — 확실한 것은 「EA 표기가 사라지고 날짜가 2026-10-20 이 됐다」까지다. 그러니 "GA 다"는 노트의 말이 아니다.
- 26.10 판 매뉴얼의 "MySQL Releases: Innovation and LTS" 절은 26.10 을 어느 트랙으로도 분류하지 않고 이렇게 적는다 — "A calendar version does not determine whether a release is an Innovation or LTS release. Release maturity remains an explicit property of each release." 그러니 번호로 트랙을 알 수는 없다.
- 근거: 「MySQL — 버전 번호 체계가 바뀌었다 (2026-07-28), 그리고 26.10 EA 까지 (09-18)」

### 3. 서버 역할은 더해진 선택지 — 대가는 파일 호환

- 2.0.0 발표문의 「DuckDB as a Server」 절은 "DuckDB has been an in-process database since day one." 로 시작해, 2.0.0 이 Quack 프로토콜을 다듬고 `CONNECT` 문을 더했다고 적는다.
- in-process 모델을 버린다는 문장은 미리보기에도 발표문에도 없다 — 이 편은 서버 역할을 더해진 선택지로 읽는 것이 원문에 맞다고 적는다.
- 대가는 발표문이 직접 적었다 — "DuckDB versions before 2.0 cannot read database files created by DuckDB 2.0." 2.0 은 기존 파일을 읽고 쓸 수 있지만, 2.0 이 만든 파일은 옛 버전이 못 읽는다.
- 근거: 「DuckDB — v2.0 가 예고되고 알파까지 왔다 (2026-08-17 · 09-02) — 2026-09-20 에는 출시 전」

### 4. 코드가 아니라 Go 의 신뢰 저장소

- 권고(S-26102609, 2026-10-26)의 요약문은 이렇게 적는다 — "A critical, industry-wide eMudhra Certificate Authority compromise affects some CockroachDB deployments via Go’s TLS trust store; not a CockroachDB code vulnerability."
- CockroachDB 가 영향을 받은 경로는 자기 코드가 아니라 Go 런타임이다 — Go 가 그 중간 인증서를 신뢰했다(권고 본문: 2026-10-20 에 eMudhra 중간 CA 개인키 여덟 개가 유출되어 누구든 아무 호스트 이름의 신뢰되는 인증서를 낼 수 있게 됐다).
- 대응: Go 프로젝트가 1.27.3 · 1.26.10 에서 고쳤고, CockroachDB 는 지원하는 모든 릴리스 브랜치와 일부 옛 브랜치의 Go 툴체인을 올렸다고 권고가 적었다("across all supported (and some legacy) release branches"). v26.4.0 의 릴리스 노트도 첫머리에 "CockroachDB v26.4.0 is built with Go 1.26.10 and is not affected by the eMudhra certificate authority compromise." 라고 적었다.
- 근거: 「분산 SQL — CockroachDB v26.3 (2026-08-19) · YugabyteDB v2026.1 (2026-06-29)」

### 5. 보안이 아니라 정합성

- 이 편은 11월 18일의 셋을 보안 취약점이 아니라 데이터 정합성 문제라고 적는다.
- 요약문: -1 은 amd64 가 아닌 플랫폼에서 기본 블록 압축(MinLZ)이 드물게 블록 체크섬으로도 안 잡히는 손상된 출력을 낼 수 있다는 것, -2 는 경합 중 savepoint 로 되돌린 뒤 재시작한 트랜잭션이 "can commit successfully while silently losing some of its writes", -3 은 의도(intent) 정리 배치가 범위 경계를 넘을 때 커밋된 트랜잭션의 쓰기 일부가 사라질 수 있다는 것이다 — -1 · -2 는 요약문이 직접 "silently" 라고 적었다.
- -2 · -3 은 커밋된 트랜잭션의 쓰기 일부가 사라지는 경우로, 이 편은 이것을 06편이 다룬 원자성(트랜잭션은 전부 되거나 전부 안 된다)과 닿는 사례로 적어 둔다.
- 근거: 「분산 SQL — CockroachDB v26.3 (2026-08-19) · YugabyteDB v2026.1 (2026-06-29)」

### 6. minor 라도 되돌리기는 어려울 수 있고, 수치에는 조건이 붙는다

- 발표문은 9.2 를 "a minor release" 라고 부르면서도, 새 기능을 켠 뒤에는 옛 버전으로 내려가기 어려울 수 있다고 적었다 — lz4 · zstd 로 압축한 AOF 베이스는 그것을 읽을 수 있는 버전이 필요하다.
- 52% 는 잰 조건과 함께 읽어야 한다 — "In the PR's benchmark of 3 million keys of about 315 bytes each, LZ4 cut replication bandwidth by 52% with less than 1% throughput overhead."
- 52% 는 프로젝트 PR 의 벤치마크(키 300만 개 · 키당 약 315바이트 · LZ4)에서 잰 값이다 — 이 편은 이 수치를 잰 조건과 함께 옮기고 "프로젝트 PR 의 측정이다"라고 적었다(9.1 의 수치에는 "다른 조건의 비교치로 쓰면 안 된다"고 적었다). 우리 클러스터에서도 52% 가 준다는 근거는 발표문에 없다.
- 근거: 「키값 — Valkey 9.1 (2026-05-19)」

### 7. 1.0 은 선언이 아니라 기본값의 변경과 함께 왔다

- pgvector 1.0.0 은 2026-12-08 에 나왔다 — 그러나 「안정판이 됐다」는 선언문과 함께 나오지 않았다. CHANGELOG 와 README 의 업그레이드 안내가 전부이고, 1.0 이라는 번호의 의미를 설명한 문장은 이 편이 찾지 못했다.
- 1.0.0 의 CHANGELOG 는 기본값을 바꾸는 항목으로 시작한다 — "Enabled iterative index scans by default for HNSW" · "Changed default probes to `sqrt(lists)` for IVFFlat".
- README 의 1.0 업그레이드 안내는 반복 인덱스 스캔이 기본으로 켜지면서 거리 조건(`WHERE embedding <-> ... < 5`)이 있는 질의가 "a performance regression" 을 겪을 수 있다고 적고, materialized CTE 로 고쳐 쓰거나 `hnsw.iterative_scan = off` 로 끄라고 안내한다.
- 근거: 「조용했던 갈래 — 벡터·문서, 그리고 9.1 이후의 Valkey」

### 8. 한쪽 진영의 소식만으로는

- DuckDB 2.0.0(2026-10-21)이 유사도 검색용 `NEAREST` 조인을 실제로 출시했다 — "NEAREST joins turn top-k similarity search into a join clause, handy for vector and embedding workloads".
- 원본 05편이 「확장(bolt-on)」 진영 표에 올린 pgvector 는 1.0.0(2026-12-08)이 됐다.
- 이 편은 `NEAREST` 조인을 두고 "전용 엔진이 밀렸다"는 근거가 아니라 범용 엔진이 기능을 하나 더 얹었다는 사실이 전부라고 적는다(2026-08-17 미리보기 때 적은 문장이고, 출시 뒤에도 결론은 적지 않는다).
- 결론을 적지 않는 까닭: 이 편이 훑은 것은 아홉 제품(PostgreSQL · MySQL · DuckDB · CockroachDB · TiDB · YugabyteDB · pgvector · MongoDB · Valkey)뿐이고 전용 엔진 쪽 제품은 조사하지 않았으므로, 한쪽 진영의 소식만으로 논쟁의 향방을 말할 수 없다.
- 근거: 「② "벡터 검색은 독립 카테고리로 남을까, 모든 DB 의 기능으로 흡수될까"」 · 「DuckDB — v2.0 가 예고되고 알파까지 왔다 (2026-08-17 · 09-02) — 2026-09-20 에는 출시 전」 · 「조용했던 갈래 — 벡터·문서, 그리고 9.1 이후의 Valkey」 · 「무엇을 조사했고 무엇을 조사하지 않았나」

### 9. 예상은 예상으로 — 하나는 늦었고 하나는 맞았다

- 2026-09-20 판은 PostgreSQL 19 를 「베타」로 두고, 일정은 Beta 1 안내문이 "September/October 2026" 무렵으로 예상한 것이라고만 적었다.
- 결과: 19 는 그 예상보다 늦은 2026-11-19 에 정식 출시됐다(RC 1 안내문이 정식 출시 예정일을 2026-11-19 로 밝혔다).
- 2026-09-20 판은 DuckDB v2.0 을 「미출시」로 두고, 미리보기의 "coming this fall" 과 알파 글의 "ready for release in October" 를 둘 다 예정이라고 적었다 — 10월도 블로그가 말한 목표이지 확정 날짜가 아니었다.
- 결과: 2.0.0 LTS 는 알파 글의 「10월」 목표대로 2026-10-21 에 나왔다. 같은 9월 판에 예상으로 적힌 PostgreSQL 19 는 예상보다 늦었다 — 같은 꼴의 일정이 하나는 맞고 하나는 어긋났으니, 9월에 둘 다 확정으로 적지 않은 것이 뒷받침된다.
- 근거: 「아직 안 끝난 것」 · 「2026-09-20 뒤 — 위 표의 결과 (2026-12-10)」 · 「PostgreSQL 19 — 2026-09-20 에는 베타였다 (2026-05 ~ 08)」 · 「DuckDB — v2.0 가 예고되고 알파까지 왔다 (2026-08-17 · 09-02) — 2026-09-20 에는 출시 전」
