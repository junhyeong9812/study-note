# 데이터베이스 — 그 뒤 (2026-12-22 기준)

> 이 편은 2026-09-20 에 처음 썼고 2026-12-10 · 2026-12-22 에 이어 썼다.\
> 2026-12-22 에 이은 자리는 **「2026-12-10 뒤」** 라고 표시했다 — 그 표시가 없는 문장은 2026-12-10 판 그대로다.\
> 이어 쓴 자리는 소제목·표의 행·문단 머리에 **「2026-09-20 뒤」** 라고 표시했다. 표시가 없는 문장은 2026-09-20 판 그대로이고, 그 뒤 사실이 바뀐 문장만 고쳤다.\
> 「**정정(2026-12-10)**」은 2026-12-10 에 이미 틀렸거나 낡은 문장을 고친 자리, 「**보충(2026-12-10)**」은 틀리지 않았지만 빠뜨린 사실을 더한 자리다. 인용문의 글자만 출처에 맞춘 곳(뜻이 같은 띄어쓰기·'v' 같은 글자)은 따로 표시하지 않았다.

---

## 원본이 멈춘 자리

원본 6편은 **연표가 아니라 계보**로 쓰여 있다 — 관계형 → 오픈소스 → NoSQL → NewSQL → 특화 DB → 개념사.\
그래서 "어느 버전까지 다뤘다"로 자르기 어렵다.\
대신 **원문이 서술의 현재로 삼은 시점**을 기준으로 잡으면 이렇다.

| 원문의 마지막 언급 | 어디 |
|---|---|
| 2025년 5월 — Databricks 가 Neon 을 인수해 Lakebase 의 기반으로 삼음 | 05편 서버리스 |
| 2025년 9월 — PlanetScale 이 Neki 기반 Postgres 제품 추가 | 05편 서버리스 |
| "2026년 현재" — 벡터 DB 가 전용 엔진 / 기존 DB 확장 두 진영으로 갈림 | 05편 벡터 |
| 인용한 가장 늦은 출처: 2026-05-10 | 05편 출처 절 |
| 원본 repo 의 마지막 커밋: 2026-06-28 | git log |

**정리하면 원본은 「2026년 상반기의 풍경」에서 멈춰 있다.**\
제품별 릴리스 번호(PostgreSQL 18, MySQL 9.x 같은)는 원문이 거의 다루지 않는다 — 원본의 관심은 버전이 아니라 계보였기 때문이다.\
그래서 이 문서는 "**그 계보의 각 갈래가 2026-05-10 ~ 09-20 에 어디까지 갔나**"를 적는다.\
2026-09-20 뒤 — 2026-12-10 판은 같은 갈래들이 **2026-09-20 \~ 12-10** 에 간 길을 이어 적는다.

### 무엇을 조사했고 무엇을 조사하지 않았나

부정("큰 사건이 없었다")을 적으려면 **어디를 봤는지**부터 밝혀야 한다.

- **창 전체를 훑은 것**(릴리스 색인·뉴스 색인을 열어 창 안 항목을 전수로 셌다) — PostgreSQL · MySQL · DuckDB · CockroachDB · TiDB · YugabyteDB · pgvector · MongoDB · Valkey.
- **조사하지 않은 것** — 원본이 이름을 댄 나머지(Oracle·SQL Server·SQLite·Cassandra·Redis 본체·Elasticsearch·Neo4j·ClickHouse·Snowflake·BigQuery·Aurora·Neon·PlanetScale·Databricks 등). **이 문서는 그것들에 대해 아무 말도 하지 않는다** — 「조용했다」도 아니다.

⚠️ 위 목록은 **1차 출처(프로젝트 릴리스 색인·공식 블로그)** 만 센 것이다.\
메일링 리스트·커밋 로그·이슈 트래커는 보지 않았다.

2026-09-20 뒤 — 2026-12-10 에는 **같은 아홉 제품만** 다시 훑었다(범위를 넓히지 않았다).\
이번에는 새 기능 릴리스만이 아니라 **유지보수 릴리스와 보안 권고**도 셌다 — PostgreSQL 뉴스 색인, MySQL 두 라인의 릴리스 노트 색인, CockroachDB 권고 색인, Valkey 의 GitHub 릴리스 목록, MongoDB 9.0 릴리스 노트의 패치 절이다.\
조사하지 않은 제품 목록은 위 그대로다.

---

## 그 뒤 무슨 일이 있었나

### PostgreSQL 19 — 2026-09-20 에는 베타였다 (2026-05 ~ 08)

원본 05편은 그래프 DB 를 다루며 **GQL 이 2024년 ISO 표준이 됐다**고 적었다.\
그 표준의 사촌뻘인 **SQL/PGQ** 가 2026-09-20 에는 PostgreSQL 19 베타에 들어 있었다.\
2026-09-20 뒤 — **2026-09-24 의 Beta 4 에서 되돌려져(revert) 정식판에는 없다**(아래 「2026-09-20 뒤」 절).

> **SQL/PGQ (SQL Property Graph Queries)** — 관계형 테이블을 속성 그래프처럼 보이게 정의해 두고, SQL 표준 문법으로 그래프 질의를 던지는 기능.\
> 예 — PostgreSQL 19 Beta 1 안내문의 표현 그대로: "letting users execute property graph queries using SQL standard syntax".

**PostgreSQL 19 는 2026-09-20 현재 정식 출시가 아니다.**\
베타다.\
아래는 **공식 뉴스 색인을 열어 창 안(05-10 ~ 09-20) 항목을 전수로 옮긴 것**이다 — 이 넷이 전부다.

| 날짜 | 사건 |
|---|---|
| 2026-05-14 | 18.4 · 17.10 · 16.14 · 15.18 · 14.23 정기 패치 |
| 2026-06-04 | PostgreSQL 19 **Beta 1** |
| 2026-07-16 | PostgreSQL 19 **Beta 2** |
| 2026-08-13 | **Beta 3** — 같은 날 18.6 · 17.11 · 16.15 · 15.19 · 14.24 정기 패치 동시 배포 |

Beta 1 안내문이 밝힌 주요 변화는 이렇다(모두 안내문의 서술 범위 안에서만 적는다).

- **SQL/PGQ** — 위 설명. (2026-09-20 뒤 — Beta 4 에서 되돌려짐)
- **`REPACK` 명령** 신설. `CONCURRENTLY` 옵션을 붙이면 "less operational overhead" 로 테이블을 재구축한다.
- **데이터 체크섬을 온라인으로 켜고 끄기** — 클러스터 재시작이나 재초기화 없이. (2026-09-20 뒤 — Beta 4 에서 되돌려짐)
- **JIT 컴파일이 기본 비활성화**로 바뀜.
- **`default_toast_compression` 기본값이 lz4** 로 — 안내문 표현으로 "better default compression and decompression performance".
- **비동기 I/O** — 18에서 들어온 비동기 I/O 위에서, `io_method=worker` 가 `io_min_workers`·`io_max_workers` 설정에 따라 워커 수를 자동 조절한다.

⚠️ 안내문은 정식 출시를 "September/October 2026" 무렵으로 **예상**한다고만 적었다 — 확정 날짜가 아니다.\
Beta 3 안내문은 정식 일정을 아예 언급하지 않았다.

같은 8월 패치에서 밝혀진 운영상의 기한 하나:\
**PostgreSQL 14 는 2026-11-12 에 수정 제공이 끝난다**(안내문이 직접 권고한 사항이다). 「보충(2026-12-10)」 그날(2026-11-12) 14.25 가 마지막 릴리스로 나왔다(아래 「2026-09-20 뒤」 절).

출처 — [PostgreSQL 19 Beta 1 Released! (postgresql.org, 2026-06-04)](https://www.postgresql.org/about/news/postgresql-19-beta-1-released-3313/) · [PostgreSQL 18.6 … and 19 Beta 3 Released! (postgresql.org, 2026-08-13)](https://www.postgresql.org/about/news/postgresql-186-1711-1615-1519-1424-and-19-beta-3-released-3365/) · [PostgreSQL 18.4, 17.10, 16.14, 15.18, and 14.23 Released! (postgresql.org, 2026-05-14)](https://www.postgresql.org/about/news/postgresql-184-1710-1614-1518-and-1423-released-3297/) · 색인: [News Archive (postgresql.org)](https://www.postgresql.org/about/newsarchive/pgsql/)

#### 2026-09-20 뒤 — Beta 4 에서 기능을 덜어 내고, 2026-11-19 에 정식 출시

**PostgreSQL 19 는 2026-11-19 에 정식 출시됐다.**\
Beta 1 안내문이 예상한 "September/October 2026" 보다 늦었다.\
같은 뉴스 색인에서 2026-09-20 \~ 12-10 의 항목을 전수로 옮기면 이 넷이다.

| 날짜 | 사건 |
|---|---|
| 2026-09-24 | PostgreSQL 19 **Beta 4** — 기능 몇 개를 되돌림(아래) |
| 2026-10-15 | **RC 1** — 정식 출시 예정일을 2026-11-19 로 밝힘 |
| 2026-11-12 | 18.7 · 17.12 · 16.16 · 15.20 · 14.25 정기 패치 + **RC 2** — 보안 취약점 52건 수정, **14 의 마지막 릴리스** |
| **2026-11-19** | **PostgreSQL 19 정식 출시** |

Beta 4 안내문은 되돌린 이유를 이렇게 적었다 — "the community chose to remove some features from the PostgreSQL 19 release so they can be potentially be included in a later major release after more time working through the community development and review process".\
안내문의 "Changes Since Beta 3" 목록에서 원본·이 문서와 닿는 항목은 이 둘이다.

- "Revert SQL/PGQ (property graph query) support." — 위 SQL/PGQ 는 **19 에 들어가지 않았다.**
- "Revert online enabling and disabling of data checksums." — Beta 1 이 꼽은 온라인 체크섬 전환도 빠졌다.

같은 목록은 `FOR PORTION OF` 절의 temporal update/delete, `ALTER TABLE ... MERGE PARTITIONS`·`SPLIT PARTITIONS` 도 되돌렸다고 적는다.\
⚠️ 안내문은 이것들을 "a later major release" 에 **들어갈 수도 있다**("potentially")고만 적었다 — 20 에 들어간다는 약속이 아니다.

Beta 4 안내문은 정식 출시가 "may also occur in October" 라고 적었지만, RC 1 안내문은 정식 출시 예정일을 **2026-11-19** 로 적었다.\
RC 1 안내문이 RC 2 를 따로 두는 이유로 든 것은 이것이다 — 11월 12일 정기 패치에 "a large number of fixes" 가 들어가므로 그 수정을 정식 출시 전에 19 에도 넣기로 했고, 그래서 RC 2 를 그 패치와 같은 날 낸다.

정식 출시 안내문이 앞에 내세운 것은 이렇다(안내문의 서술 범위 안에서만 적는다).

- **`REPACK`** — "REPACK replaces the VACUUM FULL and CLUSTER commands, both of which remain available for compatibility." `REPACK (CONCURRENTLY)` 는 읽기·쓰기를 막지 않고 테이블을 재구축한다.
- **`pg_plan_advice` 확장** — 실행 계획의 선택을 고정하거나 "plan advice" 라는 작은 언어로 다른 계획을 시험해 볼 수 있다.
- **`WAIT FOR LSN`** — 스탠바이에서 "read-your-writes" 일관성을 얻는 명령(아래 용어 블록).
- **`INSERT ... ON CONFLICT DO SELECT`** — 충돌한 기존 행을 `RETURNING` 으로 돌려받아 "get or create" 를 한 번에 한다.
- **논리 복제 초기화** — 첫 논리 복제 슬롯을 만들면 실효 WAL 레벨을 자동으로 logical 로 올려, 이를 위해 서버를 재시작하지 않아도 된다.
- Beta 1 이 꼽은 **JIT 기본 비활성화**·**TOAST 기본 압축 lz4**·`io_min_workers`/`io_max_workers` 는 정식 안내문에도 그대로 있다. 다만 정식 안내문은 lz4 에 조건을 단다 — "When PostgreSQL is built with LZ4 support, the default TOAST compression method is now lz4".

> **WAIT FOR LSN** — 스탠바이(읽기 전용 복제본)의 세션이, 복제본이 주 서버의 WAL 을 특정 위치(LSN)까지 재생할 때까지 기다린 뒤 질의를 실행하게 하는 명령.\
> 예 — 안내문 표현: "so the application can read data it just wrote on the primary" — 06편이 다룬 복제 지연 때문에 방금 쓴 값이 안 보이는 문제를 응용이 직접 기다려 피하는 것이다.

11월 12일 패치의 규모는 안내문 첫 문단에 있다.\
안내문은 "This release fixes 52 security vulnerabilities and over 140 bugs" 라고 적었고, 그 목록에는 CVSS 8.8 짜리 임의 코드 실행 항목이 여럿 있다.\
GIN 인덱스·`pg_trgm` GiST 인덱스 손상 같은 수정이 들어 있어, 업데이트 뒤 **재색인(reindex)** 이 필요할 수 있다고 안내문의 "Updating" 절이 따로 적었다.

같은 안내문이 **14 의 수정 제공 종료**를 확인했다 — "This is the final release of PostgreSQL 14." (2026-09-20 판이 적은 기한 2026-11-12 그대로다.)

출처 — [PostgreSQL 19 Beta 4 Released! (postgresql.org, 2026-09-24)](https://www.postgresql.org/about/news/postgresql-19-beta-4-released-3386/) · [PostgreSQL 19 RC 1 Released! (postgresql.org, 2026-10-15)](https://www.postgresql.org/about/news/postgresql-19-rc-1-released-3409/) · [PostgreSQL 18.7, 17.12, 16.16, 15.20, 14.25, and 19 RC 2 Released! (postgresql.org, 2026-11-12)](https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-1425-and-19-rc-2-released-3442/) · [PostgreSQL 19 Released! (postgresql.org, 2026-11-19)](https://www.postgresql.org/about/news/postgresql-19-released-3449/)

### MySQL — 버전 번호 체계가 바뀌었다 (2026-07-28), 그리고 26.10 EA 까지 (09-18)

원본 02편은 MySQL 을 "2000년 GPL 전환으로 LAMP 의 M 이 된" 자리까지 다루고, 버전으로는 8.0 매뉴얼만 인용한다.\
그 사이 MySQL 의 **번호 매기는 방식 자체**가 바뀌었다.

| 이전 | 이후 |
|---|---|
| 8.0 → 8.4 → 9.0 … 9.7 (순차 번호) | **26.7 …** (연·월 기반) |

공식 매뉴얼의 표현 그대로다.

> **캘린더 버저닝 (calendar versioning, YY.M.P)** — 버전 번호에 출시 **연도와 달**을 그대로 쓰는 방식.\
> 예 — MySQL 매뉴얼: "MySQL 26.7 represents the July 2026 release, and MySQL 27.7 represents the July 2027 release."

- **MySQL 9.7 이 순차 번호를 쓰는 마지막 라인**이다 — 매뉴얼 표현으로 "the final release line using the previous sequential versioning model".
- **MySQL 26.7.0 이 첫 캘린더 버전 릴리스**이고, 릴리스 노트가 직접 그렇게 적었다: "MySQL 26.7.0 is the first such calendar-version release."
- 출시일은 **2026-07-28**.

⚠️ 번호 체계가 바뀐 것이지 **트랙이 늘어난 게 아니다.**\
매뉴얼은 여전히 두 트랙만 둔다 — **LTS**(Oracle Lifetime Support Policy 에 따라 premier 5년 + extended 3년, "There are no removals within an LTS release")와 **Innovation**("supported until the next Innovation release").\
그럼 `26.7` 은 어느 쪽인가 — **릴리스 노트는 26.7.0 을 Innovation 이라고 직접 부르지 않는다.**\
노트가 적은 것은 이것뿐이다: "9.7.0" is the previous LTS version for MySQL 26.7.0.\
**확실한 것은 「26.7.0 은 LTS 가 아니고, 그 직전 LTS 가 9.7.0 이다」까지다.**\
⚠️ 트랙이 둘뿐이니 남는 쪽은 Innovation 이라는 **소거 추론은 가능하지만, 그건 출처의 문장이 아니라 이 문서의 추론이다.**

26.7.0 의 눈에 띄는 기능 하나는 복제 쪽이다.

> **CSA (Change Stream Applier)** — 다중 스레드 복제에서 복제본(replica) 쪽 SQL 적용기(applier)를 새로 구현한 것.\
> 예 — 릴리스 노트 표현: "an opt-in, per-channel alternative to the Multi-Threaded Applier (MTA)" — 기존 MTA 를 **대체한 게 아니라 채널별로 켜는 선택지**다.

릴리스 노트가 밝힌 CSA 의 성격은 이렇다 — 채널마다 applier 를 따로 설정하고, 채널당 워커 스레드를 1~1,024 개로 두며, **트랜잭션 적용과 커밋 순서 결정을 분리**한다("When a worker cannot yet commit, it can apply another dependency-ready transaction instead of waiting idle").

**릴리스 노트 색인을 열어 창 안(05-10 ~ 09-20) 항목을 전수로 세면 여섯이다.**

| 날짜 | 릴리스 | 성격(노트 표기) |
|---|---|---|
| 2026-06-16 | 9.7.1 | 순차 번호 라인(LTS)의 패치 |
| 2026-07-28 | **26.7.0** | **첫 캘린더 버전 릴리스** |
| 2026-07-28 | 9.7.2 | 같은 날 나온 9.7 라인 패치 |
| 2026-08-18 | 26.7.1 | "This release is a Critical Security Patch Update for the MySQL Server docker image, only." |
| 2026-08-18 | 9.7.3 | 같은 날 나온 9.7 라인 패치 |
| **2026-09-18** | **26.10.0** | 노트 제목의 표기 그대로 **"(Early Access Release)"** |

⚠️ **26.10.0 은 2026-09-20 판 기준일의 이틀 전**이었다.\
번호가 캘린더 규칙("26.10" = 2026년 10월분)을 그대로 따른다는 것은 확인되지만, **노트가 스스로 Early Access 라고 적었으므로 「정식 출시」로 읽으면 안 된다.**\
정식 GA 날짜는 2026-09-20 의 조사에서 **확인하지 못했다.**\
2026-09-20 뒤 — 결과는 아래 절에 있다.

출처 — [Changes in MySQL 26.7.0 (2026-07-28) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.7/en/news-26-7-0.html) · [Changes in MySQL 26.7.1 (2026-08-18) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.7/en/news-26-7-1.html) · [Changes in MySQL 26.10.0 (2026-09-18, Early Access) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0.html) · [MySQL Releases: Innovation and LTS (MySQL 9.7 Reference Manual)](https://dev.mysql.com/doc/refman/9.7/en/mysql-releases.html) · 색인: [MySQL 26.7 Release Notes](https://dev.mysql.com/doc/relnotes/mysql/26.7/en/) · [MySQL 9.7 Release Notes](https://dev.mysql.com/doc/relnotes/mysql/9.7/en/)

#### 2026-09-20 뒤 — 26.10.0 (2026-10-20), 네 자리 버전, 11-24 의 보안 패치

**2026-12-10 에 26.10.0 의 노트를 같은 URL 로 다시 여니 제목이 "Changes in MySQL 26.10.0 (2026-10-20)" 로 바뀌어 있었다.**\
본문에도 26.10 노트 색인에도 "Early Access" 라는 문자열이 없다.\
⚠️ 다만 노트는 26.10.0 을 "General Availability" 라고도, Innovation 이라고도 **부르지 않는다** — 확실한 것은 「EA 표기가 사라지고 날짜가 2026-10-20 이 됐다」까지다.\
26.10 판 레퍼런스 매뉴얼의 "MySQL Releases: Innovation and LTS" 절도 **26.10 을 어느 트랙으로도 분류하지 않는다.** 대신 이렇게 적는다 — "A calendar version does not determine whether a release is an Innovation or LTS release. Release maturity remains an explicit property of each release."\
같은 절은 "As of 26.10, MySQL Innovation and LTS releases use calendar versioning in the YY.M.P.U format" 이라고 적고, 예로 "26.10.0.1 identifies its first update" 를 든다.

두 라인의 릴리스 노트 색인에서 2026-09-20 \~ 12-10 의 항목을 전수로 세면 넷이다.

| 날짜 | 릴리스 | 성격(노트 표기) |
|---|---|---|
| 2026-10-20 | **26.10.0** | 위 설명 — 2026-09-18 판의 EA 표기가 사라짐 |
| 2026-10-20 | 9.7.4 | 같은 날 나온 9.7 라인 패치 |
| 2026-11-24 | **26.10.0.1** | "This release is a Critical Security Patch Update." |
| 2026-11-24 | **9.7.4.1** | 같은 문장 |

11월의 두 릴리스는 **번호가 네 자리**다.\
그 꼴은 한 달 앞의 26.10.0·9.7.4 노트가 "Important Change" 로 알린 것이다 — "MySQL Server now supports a four-part release identity in the form MAJOR.MINOR.PATCH.UPDATE".

> **네 자리 릴리스 번호 (MAJOR.MINOR.PATCH.UPDATE)** — 기존 세 자리 뒤에 「갱신(UPDATE)」 자리를 하나 더 붙인 번호. 비어 있으면 0 으로 친다.\
> 예 — 2026-11-24 의 Critical Security Patch Update 는 9.7.4 다음 번호로 9.7.4.1 을, 26.10.0 다음 번호로 26.10.0.1 을 썼다. 노트는 기존 `VERSION()` 등은 "retain three-part compatibility semantics" 라고 적었고, 네 자리 전체는 새 함수 `VERSION_WITH_UPDATE()` 로 읽는다.

⚠️ 11월 두 노트는 자세한 내용을 "Oracle Critical Security Patch Update Advisory - November 2026" 으로 넘긴다.\
그 Oracle 권고를 열어 보면 날짜가 둘이다 — 권고의 Modification History 는 "2026-November-17" 에 "Rev 1. Initial Release", "2026-December-4" 에 Rev 2 를 적고, MySQL 두 노트의 날짜는 2026-11-24 다.\
권고는 이 꼴을 "Critical Security Patch Updates complement Oracle’s existing quarterly cumulative Critical Patch Updates (CPUs)." 라고 설명한다 — 분기마다 내는 정기 CPU 와 따로 내는 보안 패치다.\
MySQL 쪽 위험 표의 첫 문장은 "This Critical Security Patch Update contains 10 new security patches for Oracle MySQL. 3 of these vulnerabilities may be remotely exploitable without authentication" 이다.\
⚠️ 이 10건은 MySQL Server 만의 수가 아니다 — 표의 행을 세면 MySQL Server 가 영향 받는 행(Server·Cluster 공통)이 7건이고, 나머지는 Shell·Workbench·Cluster 단독이 1건씩이다(직접 센 값).\
Server 의 영향 버전은 "MySQL Server, versions 8.4.0-8.4.13, 9.7.0-9.7.4, 26.10" 으로 적혀 있다. 권고 원문에 `emudhra` 는 0회다.

출처 — [Changes in MySQL 26.10.0 (2026-10-20) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0.html) · [Changes in MySQL 26.10.0.1 (2026-11-24) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0-1.html) · [Changes in MySQL 9.7.4 (2026-10-20) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/9.7/en/news-9-7-4.html) · [Changes in MySQL 9.7.4.1 (2026-11-24) (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/9.7/en/news-9-7-4-1.html) · 색인: [MySQL 26.10 Release Notes](https://dev.mysql.com/doc/relnotes/mysql/26.10/en/) · [MySQL 9.7 Release Notes](https://dev.mysql.com/doc/relnotes/mysql/9.7/en/)

---

### DuckDB — v2.0 가 예고되고 알파까지 왔다 (2026-08-17 · 09-02) — 2026-09-20 에는 출시 전

원본 05편은 DuckDB 를 "SQLite 가 OLTP 에서 한 일을 OLAP 에서 하는 in-process 엔진"으로 소개한다.\
그 정체성 자체가 흔들릴 수 있는 예고가 **2026-08-17** 에 나왔다 — 공식 블로그의 **v2.0 미리보기** 글이다.

⚠️ **v2.0 은 2026-09-20 현재 출시되지 않았다.**\
8월 미리보기의 표현은 "DuckDB 2.0 is coming this fall" — **가을 예정**이다.\
그 뒤 **2026-09-02 에 알파가 공개**되면서 일정이 한 칸 좁혀졌다 — "getting DuckDB 2.0 ready for release in **October**" 이고, `v2.0-cyanoptera` 브랜치를 떼어 **기능 동결(feature freeze)** 에 들어갔다고 적었다.\
2026-09-20 에는 **여전히 「예정」이었다** — 10월도 블로그가 말한 목표이지 확정 날짜가 아니었다(결과는 아래 「2026-09-20 뒤」 절).

미리보기가 꼽은 머리기사 기능 중 원본의 서술과 직접 부딪히는 것은 첫 번째다.

> **DuckDB as a Server** — DuckDB 프로세스가 자기 데이터베이스를 **네트워크 너머로 제공**하고, 다른 DuckDB 가 거기에 붙는(attach) 방식.\
> 예 — 블로그 표현: "Any DuckDB process can serve its databases over the network, and any other DuckDB can attach to it" — Quack 프로토콜과 새 `CONNECT` 문을 쓴다.

⚠️ **오해 주의** — "DuckDB 가 서버 DB 가 된다"로 읽으면 과하다.\
블로그가 말한 것은 *어떤 DuckDB 프로세스든 서버 역할을 **할 수 있다***는 것이지, in-process 모델을 버린다는 서술은 없다.\
원본이 적은 "프로세스 안에 임베드되는 분석 엔진"이라는 정체성이 폐기됐다는 근거는 이 글에 없다.

나머지 머리기사(블로그가 나열한 순서대로):

| 기능 | 블로그가 적은 내용 |
|---|---|
| **VARIANT 타입** | "A VARIANT column can store differently-shaped data in every row" — 구조 자동 감지·압축 |
| **트리거** | BEFORE/AFTER, FOR EACH ROW/STATEMENT 지원 |
| **SQL 방언 추가** | 유사도 검색용 NEAREST 조인, CTE 안의 DML, 중첩 스키마 등 |
| **비동기 I/O** | "The I/O layer now scales independently from the query processing layer" |
| **질의 속도** | 재귀 CTE 약 40배 빨라짐, row-group 가지치기 확대 |
| **스토리지 포맷 v2.0** | 컬럼 메타데이터 지연 로딩, 기본 압축 DICT_FSST, 손상 검증 강화 |

그 앞의 실제 출시분은 전부 패치 계열이다.\
공식 뉴스 색인에서 **창 안(05-10 ~ 09-20) 의 릴리스 발표를 전수로 세면 셋**이다.

| 날짜 | 릴리스 | 블로그가 적은 성격 |
|---|---|---|
| 2026-05-20 | **1.5.3** | "updates in DuckDB itself are limited bugfixes" — 대신 동봉 확장이 늘었다(Quack 클라이언트-서버 프로토콜이 core 확장으로) |
| 2026-06-17 | **1.5.4 (Variegata)** · **1.4.5 LTS (Andium)** | 같은 날 함께 배포 |
| 2026-07-22 | **1.5.5** | "bugfixes and performance improvements" — 1.5 라인의 여섯 번째 패치 |

**메이저는 하나도 없었다** — 창 안의 v2.0 관련 발표는 미리보기(08-17)와 알파(09-02) 둘 다 **출시가 아니다.**

그리고 프로젝트 바깥 소식 하나가 같은 창에 있다.\
**2026-08-26 — DuckLabs 가 AWS 에 합류한다고 발표했다**("DuckLabs will join Amazon Web Services (AWS), which is expected to be effective in early September").\
「보충(2026-12-10)」 합류가 9월 초에 실제로 효력을 냈는지는 이 문서가 연 두 글(08-26 의 합류 발표 · 12-01 의 DuckDB Scales 발표)에 적혀 있지 않다.\
⚠️ 블로그는 **라이선스·거버넌스·로드맵은 그대로**라고 못박았다 — "DuckDB, DuckLake, Quack, and all the other extensions will remain free and open source software under the MIT license under the stewardship of the non-profit DuckDB Foundation".\
원본 05편이 Neon·Databricks 인수를 적어 둔 것과 같은 종류의 사건이므로 적어 둔다 — **다만 이 발표만으로 무엇이 바뀐다고 쓸 근거는 없다.**

출처 — [A Preview of DuckDB v2.0 (duckdb.org, 2026-08-17)](https://duckdb.org/2026/08/17/duckdb-20-highlights) · [Try DuckDB v2.0-alpha (duckdb.org, 2026-09-02)](https://duckdb.org/2026/09/02/try-duckdb-20-alpha)(「보충(2026-12-10)」 같은 주소를 2026-12-10 에 여니 제목이 "Try DuckDB v2.0-dev" 였다) · [DuckDB 1.5.3: Not an Ordinary Patch Release (duckdb.org, 2026-05-20)](https://duckdb.org/2026/05/20/announcing-duckdb-153) · [Announcing DuckDB 1.5.4 (Variegata) (duckdb.org, 2026-06-17)](https://duckdb.org/2026/06/17/announcing-duckdb-154) · [Announcing DuckDB 1.5.5 (duckdb.org, 2026-07-22)](https://duckdb.org/2026/07/22/announcing-duckdb-155) · [DuckLabs to Join AWS, Projects to Remain Open Source (duckdb.org, 2026-08-26)](https://duckdb.org/2026/08/26/ducklabs-to-join-aws) · 색인: [DuckDB News (duckdb.org)](https://duckdb.org/news/)

#### 2026-09-20 뒤 — 2.0.0 LTS 출시 (2026-10-21), 첫 패치 2.0.1 (11-20)

**DuckDB 2.0.0 은 2026-10-21 에 나왔다** — 알파 글이 말한 「10월」 목표 그대로다.\
이름은 "Cinnamon Teal", 그리고 **LTS** 다 — 발표문 표현으로 "DuckDB 2.0 is a long-term support (LTS) release with support until at least October 2027".

위 ⚠️ 「오해 주의」에 대한 답도 발표문에 있다.\
「DuckDB as a Server」 절은 "DuckDB has been an in-process database since day one." 로 시작해, 2.0.0 이 Quack 프로토콜을 다듬고 `CONNECT` 문을 더했다고 적는다.\
in-process 모델을 버린다는 문장은 발표문에도 없다 — **서버 역할은 더해진 선택지**로 읽는 것이 원문에 맞다.

미리보기가 꼽은 머리기사는 출시판 발표문에도 그대로 나온다 — Quack·비동기 I/O·VARIANT·트리거, 그리고 SQL 방언 절의 `NEAREST` 조인("NEAREST joins turn top-k similarity search into a join clause, handy for vector and embedding workloads").\
미리보기에 없던 것으로는 **에이전트 모드**가 있다 — CLI 가 코딩 에이전트에게 실행되고 있음을 알아채면, 표를 짧은 Markdown 으로 찍고 오류를 JSON 으로 알리는 등 출력을 바꾼다.

⚠️ 대가도 발표문이 직접 적었다 — "DuckDB versions before 2.0 cannot read database files created by DuckDB 2.0."\
2.0 은 기존 파일을 읽고 쓸 수 있지만, 2.0 이 만든 파일은 옛 버전이 못 읽는다.\
발표문은 중요한 워크로드라면 11월의 첫 패치를 기다리라고도 권했다.

지원 기간도 바뀌었다(발표문 그대로).

- **1.4 LTS** — "still supported until November 17, 2026" — 2026-12-10 현재 이 날짜가 지났다.
- **1.5** — 원래 LTS 가 아니었지만 지원을 **2027년 3월**까지 늘려 "effectively also turning it into an LTS release".

뉴스 색인에서 2026-09-20 \~ 12-10 의 **릴리스 발표를 전수로 세면 셋**이다.

| 날짜 | 릴리스 | 발표문이 적은 성격 |
|---|---|---|
| 2026-09-28 | **1.5.6** | "bugfixes, performance improvements, and security patches" |
| 2026-10-21 | **2.0.0 LTS** | 위 설명 |
| 2026-11-20 | **2.0.1 LTS** | "the first patch release in the 2.0 LTS (Cyanoptera) line" — 버그·성능·보안 수정, 그리고 NVIDIA GPU 에서 질의를 돌리는 새 코어 확장 Sirius |

⚠️ 위 셋은 **DuckDB 자체의 버전 릴리스**만 센 것이다. 블로그가 「Release」 로 분류한 글은 같은 창에 여섯이다 — 위 셋과 "Gems of DuckDB 2.0.0"(10-26, 2.0.0 의 후속 글), "DuckDB Scales and DuckDB in Amazon Athena"(12-01), "Third-Party Extension Repositories for DuckDB"(12-08).

「정정(2026-12-10)」 그중 줄기에 닿는 것은 **2026-12-01 의 DuckDB Scales** 다 — 위 DuckLabs-AWS 합류 발표(08-26) 뒤 AWS re:Invent 에서 나온 발표다.\
원본 05편은 DuckDB 가 「분석 = 무거운 분산 클러스터」라는 가정을 깨고 로컬·임베디드 분석을 열었다고 적었는데, 이 발표는 DuckDB 를 수평으로 늘리는(scale out) 확장이다 — 둘을 나란히 적어 둘 뿐, 05편의 서술을 뒤집는다는 문장은 발표문에 없다.\
발표문은 DuckLabs 가 AWS re:Invent 에서 낸 "several announcements" 가운데 둘을 이렇게 적었다.

- "DuckDB Scales: a DuckDB extension that allows DuckDB to scale out horizontally for workloads beyond 100 TB. DuckDB Scales is initially available in Amazon Athena, with an open-source release planned for H1 2027."
- "Amazon Athena powered by DuckDB: DuckDB is now available as a managed service in Amazon Athena. The service is currently in Preview, with the GA release planned for 2027."

⚠️ DuckDB Scales 는 **2026-12-10 현재 오픈소스로 나오지 않았다** — 처음에는 Athena 안에서만 쓸 수 있고, 오픈소스판은 "H1 2027" 계획이다.\
발표문은 1분짜리 짧은 글이라 동작 방식은 적지 않았다 — 세부는 ducklabs.com 의 글로 넘기는데, 이 문서는 그 글을 열지 않았다.

2.0.1 에는 **동작이 바뀌는 수정**이 들었다 — 발표문은 이 수정들이 "the previous behavior was incorrect or a security risk" 였기 때문에 다음 메이저를 기다리지 않았다고 적었다.\
예를 들어 호스트·버킷 범위로 묶은 `SECRET` 이 이름의 앞부분만 같은 다른 호스트·버킷에도 맞아 엉뚱한 곳으로 갈 수 있었고, 2.0.1 은 이를 엄격하게 고쳤다.\
2.0.0 이 바꾼 `UPDATE ... FROM`·`MERGE` 의 동작(여러 원본 행이 한 대상 행에 맞을 때)은 성능 저하 때문에 2.0.1 에서 1.x 동작으로 되돌렸고, 두 가지를 함께 잡는 수정은 "We expect a fix that keeps both correctness and performance in DuckDB 2.1." 이라고 적었다.

출처 — [Announcing DuckDB 2.0.0 LTS “Cinnamon Teal” (duckdb.org, 2026-10-21)](https://duckdb.org/2026/10/21/announcing-duckdb-200.html) · [Announcing DuckDB 2.0.1 LTS (duckdb.org, 2026-11-20)](https://duckdb.org/2026/11/20/announcing-duckdb-201.html) · [Announcing DuckDB 1.5.6 (duckdb.org, 2026-09-28)](https://duckdb.org/2026/09/28/announcing-duckdb-156.html) · [DuckDB Scales and DuckDB in Amazon Athena (duckdb.org, 2026-12-01)](https://duckdb.org/2026/12/01/duckdb-scales.html) · 색인: [DuckDB News (duckdb.org)](https://duckdb.org/news/)

---

### 분산 SQL — CockroachDB v26.3 (2026-08-19) · YugabyteDB v2026.1 (2026-06-29)

원본 04편은 CockroachDB·TiDB·YugabyteDB **셋**을 "Spanner 를 특수 하드웨어 없이 오픈소스로" 라는 계보로 묶는다.\
셋을 각각 릴리스 색인으로 확인했다 — **창 안의 새 메이저는 둘**(CockroachDB v26.3 · YugabyteDB v2026.1)이고, **TiDB 만 패치뿐**이다.

| 제품 | 창 안(2026-05-10 ~ 09-20)에서 확인한 것 | 연 곳 |
|---|---|---|
| **CockroachDB** | **v26.3** — Innovation, GA **2026-08-19** | 릴리스 색인의 "Supported releases" 표(직전 메이저 v26.2 는 2026-04-27 로 창 밖) |
| **YugabyteDB** | **v2026.1 STS** — 최초 빌드 **2026-06-29**, 이후 패치 2026.1.0.1(07-22)·2026.1.1.0(08-13)·2026.1.1.1(08-18)·2026.1.1.2(09-10) | 릴리스 색인 표 + v2026.1 시리즈 릴리스 노트 |
| **TiDB** | **새 메이저 없음** — 창 안은 패치 두 건(**v8.5.7** 2026-07-09 · **v8.5.8** 2026-08-27)뿐 | GitHub releases 목록 |

CockroachDB 는 분기마다 메이저를 내되 두 종류를 번갈아 낸다 — 문서 표현으로 **Regular**("extended support windows for long-term stability")와 **Innovation**("shorter support windows but include all of the latest features").

> **Innovation 릴리스** — 지원 기간이 짧은 대신 최신 기능을 먼저 담는 계열. CockroachDB 문서는 이것을 **건너뛸 수 있는(optional)** 릴리스라고 적는다.\
> 예 — v26.3 문서: "can be skipped for CockroachDB Advanced and self-hosted clusters".

v26.3 에서 원본의 서술과 이어지는 항목은 두 가지다.

- **슈퍼 리전별 생존 목표(Survival Goal)가 정식(GA)이 됨** — 슈퍼 리전마다 "its own survival goal and zone configuration, independent of the database default". 04편이 다룬 "지리 분산에서 몇 개까지 죽어도 사는가"를 리전 단위로 따로 정하는 것이다.
- **PostgreSQL 18 호환** — 클라이언트에 PostgreSQL 18 로 보고하고 `pg_catalog` 스키마를 맞춘다. PostgreSQL 18 의 `pg_dump` 로 CockroachDB 스키마를 뽑을 수 있게 됐다.

그 밖에 DOMAIN 타입 지원(GA), 저장 프로시저 안의 DDL·DCL(GA), 그리고 AI 도구가 붙는 **CockroachDB MCP Server**(GA)가 들어갔다.\
⚠️ 같은 절의 「저장 프로시저 안의 **임시 테이블**」은 GA 가 아니라 **Preview** 다 — 문서의 Availability 칸 표기를 그대로 따른다.

**YugabyteDB v2026.1 (STS)** 은 2026-06-29 빌드가 최초다.\
릴리스 노트가 Highlights 로 꼽은 것 중 04편의 서술(PostgreSQL 호환 분산 SQL)과 곧장 이어지는 둘만 옮긴다.

- **즉시 복제(Instant database cloning) — GA** — "Clones are point-in-time copies created in seconds regardless of database size" — 생성 시점엔 원본과 스토리지를 공유하고 쓰기가 들어올 때만 갈라진다.
- **YSQL 테이블 상속 — GA** — `CREATE TABLE` 의 PostgreSQL `INHERITS` 절 지원. 04편이 말한 "PostgreSQL 호환"을 한 칸 더 넓힌 항목이다.

⚠️ **STS(표준 기간 지원) 계열이다** — 릴리스 색인이 적은 유지보수 종료는 2027-06-29, EOL 은 2027-12-29 다.\
LTS 는 여전히 v2025.2(2025-12-11)다.

**TiDB 는 v8.5 계열 이후의 새 메이저가 창 안에 없다.**\
GitHub releases 목록을 열어 센 결과, 창 안의 TiDB 릴리스는 **v8.5.7(2026-07-09)·v8.5.8(2026-08-27) 패치 두 건**뿐이다(v7.5.8 도 2026-09-17 에 나왔지만 이는 구 계열 패치다).\
목록에서 가장 늦은 메이저는 **v8.5.0(2024-12-19)**, `v9.0.0-beta.1` 은 **2025-03-31** 로 창 밖이다.\
PingCAP 문서도 v8.5 이후 버전명·시기를 "공개 로드맵에 확정되는 대로 게시한다"고만 적고 있다.

출처 — [What's New in v26.3 (docs.cockroachlabs.com, 2026-08-19)](https://docs.cockroachlabs.com/docs/releases/v26.3) · [CockroachDB Releases (docs.cockroachlabs.com)](https://docs.cockroachlabs.com/docs/releases) · [YugabyteDB releases (docs.yugabyte.com)](https://docs.yugabyte.com/preview/releases/ybdb-releases/) · [v2026.1 series (STS) 릴리스 노트 (docs.yugabyte.com)](https://docs.yugabyte.com/preview/releases/ybdb-releases/v2026.1/) · [TiDB Releases (github.com/pingcap/tidb)](https://github.com/pingcap/tidb/releases) · [TiDB Release Support Policy (pingcap.com)](https://www.pingcap.com/tidb-release-support-policy/)

#### 2026-09-20 뒤 — CockroachDB v26.4 (2026-10-26)와 권고들, YugabyteDB·TiDB 는 새 메이저 없음

같은 세 색인을 2026-12-10 에 다시 열었다 — **창(09-20 \~ 12-10) 안의 새 메이저는 CockroachDB v26.4 하나**다.

| 제품 | 2026-09-20 \~ 12-10 에서 확인한 것 | 연 곳 |
|---|---|---|
| **CockroachDB** | **v26.4** — Regular(색인 표의 Support Type 칸은 "GA +", "+" 는 나중에 LTS 로 승격된다는 표시), 최초 릴리스 **2026-10-26** · v26.2 가 v26.2.7 부터 **LTS 로 승격**(2026-09-23) | 릴리스 색인의 "Supported CockroachDB versions" 표 · "Regular" 는 v26.4 문서 |
| **YugabyteDB** | **새 시리즈 없음** — 색인의 시리즈 표가 2026-09-20 과 같다(v2026.1 STS · v2025.2 LTS …). v2026.1 은 패치 2026.1.2.0(09-22)·2026.1.3.0(11-05)·2026.1.3.1(11-24)·2026.1.3.2(12-01) | 릴리스 색인 + v2026.1 시리즈 노트 |
| **TiDB** | **릴리스 0건** — GitHub releases 목록에서 가장 늦은 것이 v7.5.8(2026-09-17)이다. 다만 저장소 태그에는 `v26.9.0`(tag 날짜 2026-12-02)·`v26.3.x`(가장 늦은 v26.3.29 = 2026-12-07)가 있다 — 릴리스 노트가 없어 무엇의 태그인지는 확인하지 못했다. v8.5 이후 버전명은 지원 정책 페이지가 여전히 "will be published on our public roadmap as they are finalized" 라고만 적는다 | GitHub releases 목록 · 지원 정책 페이지 |

**CockroachDB v26.4** 는 문서 첫 줄에서 자기를 "a required Regular release" 라고 부른다.\
04편의 줄기와 이어지는 것은 업그레이드 쪽이다 — v26.4 부터 해마다 `.4` 에서 다음 해 `.4` 로 **중간 릴리스를 건너뛰고** 바로 올릴 수 있다("Upgrade major releases once a year with .4-to-.4 skip-level upgrades", GA).\
그 밖에 문(statement) 단위 트리거와 `REFERENCING` 절(전이 테이블), LDAP/AD·OIDC/JWT 기반 사용자 관리의 GA 가 들어갔다.\
⚠️ 「Breaking changes」 절이 길다 — 행 수준 보안(RLS)을 우회할 수 있던 보안 문제를 고치느라 `LEAKPROOF` 지정에 admin 이 필요해졌고, 외부 저장소에 닿는 여러 문장에 새 권한 검사가 기본으로 켜졌다.

같은 창에 CockroachDB 의 **권고(Technical Advisories) 색인**에는 다섯이 올라왔다.

| 날짜 | 권고 | 요지(색인의 요약 문장) |
|---|---|---|
| 2026-10-06 | S-26100614 | 권한 상승과 SSRF 두 취약점 |
| **2026-10-26** | **S-26102609** | "A critical, industry-wide eMudhra Certificate Authority compromise affects some CockroachDB deployments via Go’s TLS trust store; not a CockroachDB code vulnerability." |
| 2026-11-18 | C20261118-1 | amd64 가 아닌 플랫폼에서 기본 블록 압축(MinLZ)이 드물게 블록 체크섬으로도 안 잡히는 손상된 출력을 낼 수 있음 |
| 2026-11-18 | C20261118-2 | 경합 중 savepoint 로 되돌린 뒤 재시작한 트랜잭션이 "can commit successfully while silently losing some of its writes" |
| 2026-11-18 | C20261118-3 | 의도(intent) 정리 배치가 범위 경계를 넘을 때 커밋된 트랜잭션의 쓰기 일부가 사라질 수 있음 |

**eMudhra 건은 이 갈래에 닿았다.**\
권고 본문은 이렇게 적는다 — "On October 20, 2026, eight eMudhra intermediate Certificate Authority private keys were compromised, enabling anyone to issue a trusted certificate for any hostname."\
CockroachDB 가 영향을 받은 경로는 자기 코드가 아니라 Go 런타임이다 — Go 가 그 중간 인증서를 신뢰했다. 「정정(2026-12-10)」 Go 프로젝트가 1.27.3·1.26.10 에서 고쳤고, CockroachDB 는 지원하는 모든 릴리스 브랜치와 일부 옛 브랜치의 Go 툴체인을 올렸다고 권고가 적었다("across all supported (and some legacy) release branches").\
v26.4.0 의 릴리스 노트도 첫머리에 "CockroachDB v26.4.0 is built with Go 1.26.10 and is not affected by the eMudhra certificate authority compromise." 라고 적었다.

⚠️ 11월 18일의 셋은 보안 취약점이 아니라 **데이터 정합성 문제**다 — -1·-2 는 요약문이 직접 "silently" 라고 적었고, -2·-3 은 커밋된 트랜잭션의 쓰기 일부가 사라지는 경우다.\
06편이 다룬 원자성(트랜잭션은 전부 되거나 전부 안 된다)과 닿는 사례로 적어 둔다 — 영향 받는 버전은 권고마다 다르므로 색인을 본다.

출처 — [CockroachDB Releases (docs.cockroachlabs.com)](https://docs.cockroachlabs.com/docs/releases) · [What's New in v26.4 (docs.cockroachlabs.com, 2026-10-26)](https://docs.cockroachlabs.com/docs/releases/v26.4) · [Technical Advisories 색인 (docs.cockroachlabs.com)](https://docs.cockroachlabs.com/docs/advisories) · [Technical Advisory S-26102609 (docs.cockroachlabs.com, 2026-10-26)](https://docs.cockroachlabs.com/docs/advisories/s26102609) · [YugabyteDB releases (docs.yugabyte.com)](https://docs.yugabyte.com/preview/releases/ybdb-releases/) · [v2026.1 series 릴리스 노트 (docs.yugabyte.com)](https://docs.yugabyte.com/preview/releases/ybdb-releases/v2026.1/) · [TiDB Releases (github.com/pingcap/tidb)](https://github.com/pingcap/tidb/releases) · [TiDB Release Support Policy (pingcap.com)](https://www.pingcap.com/tidb-release-support-policy/)

---

### 키값 — Valkey 9.1 (2026-05-19)

원본 05편은 **Redis 를 두 군데에서** 언급한다 — 기존 강자들이 벡터 검색을 흡수한 사례로 한 번(검색 절), 벡터 「확장(bolt-on)」 진영 표에서 한 번.\
그 갈래에서 창이 열리자마자 나온 것이 **Valkey 9.1.0** 이다(2026-05-19 — 창 시작 05-10 의 아흐레 뒤, **창 안이다**).

발표문이 머리기사로 꼽은 것 중 셋만 옮긴다.

- **데이터베이스 단위 ACL** — 전에는 ACL 규칙이 명령과 키만 가렸고 **어느 데이터베이스든 똑같이** 적용됐다. 9.1 부터 `ACL SETUSER ... db=0,1` 처럼 권한을 특정 DB 로 좁힐 수 있다.
- **Lua 를 모듈로 분리** — 스크립팅 엔진을 코어에서 떼어 냈다. 발표문의 이유는 보안 표면 축소와 "gives operators the option to disable Lua entirely if it is not required".
- **TLS 인증서 만료일을 `INFO` 로 노출** — 만료된 인증서로 인한 장애를 미리 잡으라는 것.

수치 하나는 **잰 조건과 함께** 옮긴다 — 발표문은 단일 서버 처리량을 **초당 210만 요청**이라 적으면서 조건을 같이 밝혔다: "using 512-byte payloads, 9 IO threads, and a pipeline depth of 10 commands".\
⚠️ 「정정(2026-12-10)」 이것은 **프로젝트가 잰 값**이다 — 발표문은 전체 결과를 프로젝트의 "Valkey Performance Dashboards" 에서 볼 수 있다고 적었다. 다른 조건의 비교치로 쓰면 안 된다.

출처 — [Valkey 9.1 delivers improvements in security, performance, and more (valkey.io, 2026-05-19)](https://valkey.io/blog/valkey-9-1-delivers-improvements-in-security-performance-and-more/)

#### 2026-09-20 뒤 — Valkey 9.2 (2026-11-18/19)와 보안 릴리스 세 번

**Valkey 9.2.0 이 나왔다.**\
날짜는 출처마다 하루 어긋난다 — GitHub 릴리스 노트 본문은 "Released Wed 18 November 2026", 같은 릴리스의 GitHub 게시 시각은 2026-11-19 08:45 UTC, 블로그 발표문은 2026-11-19 이다.

발표문이 앞에 내세운 것 중 셋만 옮긴다.

- **fork 없는 스냅샷·전체 동기화** — RDB 스냅샷과 복제본 전체 동기화를 fork 대신 백그라운드 스레드에서 한다. 발표문은 이것이 쓰기가 많을 때 fork 의 copy-on-write 메모리 부담을 피한다고 적었다. 켜려면 키마다 4바이트가 더 들고 시작할 때 설정해야 한다(opt-in).
- **복제 트래픽 압축** — 새 `repl-compression` 설정. 수치는 **잰 조건과 함께** 옮긴다 — "In the PR's benchmark of 3 million keys of about 315 bytes each, LZ4 cut replication bandwidth by 52% with less than 1% throughput overhead." 프로젝트 PR 의 측정이다.
- **ACL 역할(role)** — 이름 붙인 ACL 규칙 묶음을 한 번 정의해 여러 사용자에게 붙인다. 9.1 의 데이터베이스 단위 ACL(위)에 이은 ACL 쪽 변화다.

> **fork 없는(forkless) 스냅샷** — 메모리 내용을 디스크에 떠 둘 때 프로세스를 복제(fork)하지 않고 백그라운드 스레드로 하는 방식.\
> 예 — 발표문의 예대로 설정 파일에 켜 두면 `BGSAVE` 가 fork 없이 돌고, `INFO persistence` 에 "rdb_last_bgsave_type:forkless" 가 찍힌다.

⚠️ 발표문은 9.2 를 "a minor release" 라고 부르면서도, 새 기능을 켠 뒤에는 **옛 버전으로 내려가기 어려울 수 있다**고 적었다 — lz4·zstd 로 압축한 AOF 베이스는 그것을 읽을 수 있는 버전이 필요하다.

**보안 릴리스는 세 번** 있었다.\
GitHub 릴리스 목록을 열어 2026-09-20 \~ 12-10 의 태그를 날짜로 걸렀다 — 세 번 모두 7.2 · 8.0 · 8.1 · 9.0 · 9.1 라인(12월에는 9.2 도)에 같은 날 패치가 나왔고, 노트마다 "Upgrade urgency SECURITY" 라고 적었다.

| 날짜(노트 본문) | 대표 릴리스 | 노트의 보안 항목 |
|---|---|---|
| 2026-10-26 | 9.1.3 (7.2.15 · 8.0.12 · 8.1.11 · 9.0.7) | GHSA-f4q9-j22m-xqq9 — 클러스터 Pub/Sub 메시지 구성의 힙 버퍼 오버플로 |
| 2026-11-18 | 9.1.4 (7.2.16 · 8.0.13 · 8.1.12 · 9.0.8) | CVE-2026-130822 — 클라이언트 축출(eviction)의 use-after-free |
| 2026-12-09 | 9.2.2 · 9.1.5 (7.2.17 · 8.0.14 · 8.1.13 · 9.0.9) | CVE 8건 — Sentinel 이 주 서버 비밀번호를 흘리는 것 포함 |

그 사이 9.2.1(11-25)은 "Upgrade urgency MODERATE" 인 버그 수정판이다.\
⚠️ eMudhra 인증서 사고는 위 노트들에서 **찾지 못했다**(`emudhra` 0회).

출처 — [Valkey 9.2 offers forkless snapshots, compressed replication, ACL roles, and more (valkey.io, 2026-11-19)](https://valkey.io/blog/valkey-9.2-release/) · [Valkey 9.2.0 릴리스 (github.com/valkey-io/valkey)](https://github.com/valkey-io/valkey/releases/tag/9.2.0) · [9.1.3](https://github.com/valkey-io/valkey/releases/tag/9.1.3) · [9.1.4](https://github.com/valkey-io/valkey/releases/tag/9.1.4) · [9.2.1](https://github.com/valkey-io/valkey/releases/tag/9.2.1) · [9.2.2](https://github.com/valkey-io/valkey/releases/tag/9.2.2) · 색인: [Valkey Releases (github.com)](https://github.com/valkey-io/valkey/releases) · [Valkey Blog (valkey.io)](https://valkey.io/blog/)

---

### 조용했던 갈래 — 벡터·문서, 그리고 9.1 이후의 Valkey

원본이 "2026년 현재의 최전선"이라 부른 갈래들은, 2026-05-10 \~ 09-20 의 창에서 **메이저 사건이 없었다.**\
2026-09-20 뒤 — **그 뒤에는 셋 다 조용하지 않았다**(pgvector 1.0 · MongoDB 9.0 · Valkey 9.2 — 아래 「2026-09-20 뒤」 절과 위 Valkey 절).\
없었다는 것도 사실이므로 적어 둔다 — 「그 뒤」 문서가 빠지기 쉬운 함정이 *뭔가 늘 일어났다고 쓰는 것*이다.\
⚠️ 다만 **부정의 근거는 「마지막 사건」이 아니라 「색인」이어야 한다** — 아래 표의 셋째 칸은 전부 색인을 열어 창 안 항목을 **전수로 센** 결과다. 「보충(2026-12-10)」 Valkey 행만은 블로그 색인을 센 것이라, 같은 창의 GitHub 릴리스는 표 뒤 ⚠️ 를 본다.

| 갈래 | 원본이 멈춘 자리 | 2026-05-10 ~ 09-20 에 색인에서 센 것 |
|---|---|---|
| **pgvector** | "2026년 가장 널리 배포된 벡터 솔루션 중 하나" | CHANGELOG 상 창 안 릴리스 **넷** — 0.8.3(06-17) · 0.8.4(06-30) · **0.8.5(07-08, "Reduced memory usage for small tables for IVFFlat index builds")** · 0.8.6(07-29). **넷 다 버그 수정이거나 메모리 사용량 축소이고, 새 기능 항목은 하나도 없다** |
| **MongoDB** | Atlas Vector Search·Search Node | 릴리스 노트 색인의 Current Stable Release 는 여전히 **8.3-series**(그 아래는 8.0·7.0). 8.4·9.0 항목 없음. 「보충(2026-12-10)」 이 두 문장은 2026-09-20 에 센 것이다 — 2026-12-10 에는 9.0-series 다(아래 「2026-09-20 뒤」 절). 8.3 릴리스 노트가 날짜와 함께 적은 창 안 항목은 **패치뿐** — 8.3.2(05-12) · 8.3.3(06-09) · 8.3.4(06-11) · 8.3.7(07-22) · 8.3.8(08-11) · 8.3.9(09-08) · 8.3.11(09-11) |
| **Valkey** (9.1 이후) | 위 절의 9.1 | 블로그 색인 전체(65건)를 열어 날짜로 걸렀다 — **9.1 발표(05-19) 이후 09-17 까지 게시물 14건 중 릴리스 발표는 0건**이다. `Announcements` 유형 자체가 한 건도 없다 |

⚠️ 2026-09-20 뒤에 알게 된 것 — **Valkey 행은 블로그만 센 결과다.**\
2026-12-10 에 GitHub 릴리스 목록을 열어 보니 같은 창에 9.1.1(노트 본문 날짜 2026-07-21)·9.1.2(2026-08-31)가 있었고 둘 다 "Upgrade urgency SECURITY" 였으며, 9.2.0-rc1(2026-09-16)도 있었다.\
그러니 그 창의 Valkey 는 「블로그에 릴리스 발표가 없었다」이지 「릴리스가 없었다」가 아니다.

출처 — [pgvector CHANGELOG (github.com)](https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md) · [Release Notes 색인 (mongodb.com)](https://www.mongodb.com/docs/manual/release-notes/) · [Release Notes for MongoDB 8.3 (mongodb.com)](https://www.mongodb.com/docs/manual/release-notes/8.3/) · [Valkey Blog 색인 (valkey.io)](https://valkey.io/blog/) · [Valkey Releases (github.com)](https://github.com/valkey-io/valkey/releases)

#### 2026-09-20 뒤 — pgvector 1.0.0 (2026-12-08), MongoDB 9.0 (2026-09-28)

**pgvector 가 1.0.0 이 됐다 — 2026-12-08, 2026-12-10 판 기준일의 이틀 전이다.**\
그 앞에는 0.8.7(2026-10-01)이 있었다 — "Fixed buffer overflow with IVFFlat index build" 와 `avg` 오류 수정 둘뿐인 수정판이다.

1.0.0 의 CHANGELOG 는 기본값을 바꾸는 항목으로 시작한다.

- "Enabled iterative index scans by default for HNSW"
- "Changed default probes to `sqrt(lists)` for IVFFlat"
- "Added asynchronous I/O for indexes" — README 의 1.0 업그레이드 안내는 이를 위해 `effective_io_concurrency` 를 하드웨어에 맞게 설정하라고 적었다.
- "Dropped support for Postgres 13 and 14"

> **반복 인덱스 스캔 (iterative index scan)** — 근사 인덱스(HNSW 등)는 인덱스를 훑은 *뒤에* 필터를 적용하므로 결과가 모자랄 수 있는데, 그때 인덱스를 더 훑어 결과를 채우는 방식(0.8.0 부터 있었고 1.0 에서 HNSW 의 기본이 됐다 — v0.8.7 README 의 설명).\
> 예 — README 의 1.0 업그레이드 안내는 이것이 기본으로 켜지면서 거리 조건(`WHERE embedding <-> ... < 5`)이 있는 질의가 "a performance regression" 을 겪을 수 있다고 적고, materialized CTE 로 고쳐 쓰거나 `hnsw.iterative_scan = off` 로 끄라고 안내한다.

⚠️ 1.0 은 「안정판이 됐다」는 선언문과 함께 나오지 않았다 — CHANGELOG 와 README 의 업그레이드 안내가 전부이고, 1.0 이라는 번호의 의미를 설명한 문장은 **찾지 못했다.**

**MongoDB 의 Current Stable Release 가 9.0-series 가 됐다.**\
9.0 릴리스 노트의 첫 판은 **9.0.0 - Sept 28, 2026** 이고, 같은 날짜로 9.0.1·9.0.2 가 함께 적혀 있다.\
9.0.0 의 변경 중 원본·이 문서와 닿는 것만 옮긴다.

- **질의 하나의 메모리 상한** — "Starting in MongoDB 9.0, MongoDB limits the total amount of memory that a single query operation can use." 기본은 1GB 와 서버 메모리의 20% 중 큰 값이고, 넘으면 실패한다. 노트는 "In earlier versions, an operation could use an unbounded amount of memory." 라고 덧붙였다.
- **서버 쪽 JavaScript 의 부활** — 8.0 에서 deprecated 됐던 `$accumulator`·`$function`·`$where` 를 WebAssembly 기반 JavaScript 엔진으로 다시 켰다("are no longer deprecated").
- **시계열 컬렉션의 저장 방식** — "Time series collections are no longer writable non-materialized views." 단일 네임스페이스에 버킷으로 압축해 저장한다.
- **Queryable Encryption 의 접두·접미·부분 문자열 질의 GA**.

⚠️ 노트의 「Known Issues」 표에는 2026-12-10 에도 상태가 "Open" 이나 "Fix targeted for a future 9.0 patch release." 인 항목이 있다 — 예를 들어 FCV 9.0 에서 `listIndexes` 가 단순 콜레이션 인덱스에 `collation: { locale: "simple" }` 을 적으므로, Mongoose 의 `syncIndexes()` 가 바뀌지 않은 인덱스를 지웠다 다시 만들 수 있다.

9.0 의 패치 절은 보안 수정이 많다.\
노트가 "contains a fix for"·"contains fixes for" 로 나열한 CVE 를 세면 9.0.1 이 1건, 9.0.4(10-13)가 5건, 9.0.7(11-10)이 25건, **9.0.9(12-08)가 36건**이다(직접 센 값).\
⚠️ eMudhra 인증서 사고는 9.0 노트에서 **찾지 못했다**(`emudhra` 0회).

출처 — [pgvector CHANGELOG (github.com)](https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md) · [pgvector README — Upgrade Notes 1.0 (github.com)](https://github.com/pgvector/pgvector#10) · [Release Notes 색인 (mongodb.com)](https://www.mongodb.com/docs/manual/release-notes/) · [Release Notes for MongoDB 9.0 (mongodb.com)](https://www.mongodb.com/docs/manual/release-notes/9.0/)

### 2026-12-10 뒤 — 2026-12-22 까지: 아홉 제품을 다시 훑었다

2026-12-22 에 **같은 아홉 제품**의 같은 색인을 다시 열어 2026-12-10 뒤의 항목을 날짜로 걸렀다(범위를 넓히지 않았다).\
열이틀 동안 **새 메이저 정식판은 없었다.** 눈에 띄는 것은 MySQL 의 다음 Early Access 와 PostgreSQL 의 마이너 릴리스 일정 변경 발표이고, 나머지는 패치이거나 항목이 없다.

**MySQL — 27.1.0 Early Access (2026-12-11).**\
26.10 릴리스 노트 색인의 맨 위 항목이 "Changes in MySQL 27.1.0 (2026-12-11 (Early Access Release))" 다 — 9월의 26.10.0 처럼 **Early Access 로 먼저 나온 판**이다.\
⚠️ 정식 판이 아니다. 노트에 "Innovation" · "LTS" · "General Availability" 라는 글자가 없어, 이 판이 어느 트랙인지와 언제 EA 표기가 빠질지는 적지 않는다.\
⚠️ 이 노트와 색인은 curl 로는 "Technical Difficulties" 페이지만 와서 WebFetch 로 읽었다 — 요약 모델이 옮겨 준 제목 문자열이라, 글자 대조의 강도가 curl 사본보다 한 단계 낮다(26.10 판 매뉴얼 P16f 와 같은 처지).\
9.7 라인의 색인에는 9.7.4.1(2026-11-24) 뒤의 항목이 없다.

나머지 여덟은 이렇다.

| 제품 | 2026-12-10 \~ 12-22 에서 확인한 것 | 연 곳 |
|---|---|---|
| **PostgreSQL** | 새 릴리스 0건. 발표 하나 — "Changes to the PostgreSQL Minor Release Schedule"(2026-12-11): 2027-02 부터 마이너 업데이트를 짝수 달 둘째 목요일에 낸다("the second Thursday of even numbered months"), 2027년 첫 날짜는 2027-02-11 | 뉴스 색인 · 발표 본문 |
| **DuckDB** | 버전 릴리스 0건. 「Release」 분류 글은 하나 — "The dux Local User Interface for DuckDB (Preview)"(12-16), 요약 첫 문장 "We're previewing dux, a new native DuckDB app for macOS and Windows." | 뉴스 색인 · 글 본문 |
| **CockroachDB** | 권고 색인에 새 항목 0건(맨 위가 여전히 2026-11-18 의 C20261118-1). 「Upcoming」 표의 v27.1 은 그대로 Innovation · "2027 Q1" | 권고 색인 · 릴리스 색인 |
| **YugabyteDB** | 새 시리즈 없음. v2026.1 의 패치 v2026.1.3.3(12-16) | 릴리스 색인 + v2026.1 시리즈 노트 |
| **TiDB** | GitHub 릴리스 0건 — 가장 늦은 것이 여전히 v7.5.8(2026-09-17) | GitHub releases |
| **Valkey** | 릴리스 0건 — 가장 늦은 태그가 2026-12-09 의 보안 릴리스들(9.2.2 등) | GitHub releases |
| **pgvector** | 릴리스 0건 — CHANGELOG 맨 위가 "1.0.1 (unreleased)" | CHANGELOG |
| **MongoDB** | 9.0.10(Dec 16, 2026) — "Issues fixed" 다섯 줄. 9.0.9 와 달리 CVE 항목이 없다(`CVE` 0회) | 9.0 릴리스 노트 |

출처 — [Changes to the PostgreSQL Minor Release Schedule (postgresql.org, 2026-12-11)](https://www.postgresql.org/about/news/changes-to-the-postgresql-minor-release-schedule-3482/) · [MySQL 26.10 Release Notes 색인 (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.10/en/) · [Changes in MySQL 27.1.0 (dev.mysql.com)](https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-27-1-0.html) · [MySQL 9.7 Release Notes 색인](https://dev.mysql.com/doc/relnotes/mysql/9.7/en/) · [The dux Local User Interface for DuckDB (Preview) (duckdb.org, 2026-12-16)](https://duckdb.org/2026/12/16/dux-preview.html) · [Release Notes for MongoDB 9.0 (mongodb.com)](https://www.mongodb.com/docs/manual/release-notes/9.0/) · 그 밖의 색인은 앞 절들의 출처와 같다

---

## 원문이 「예정」이라 한 것은 어떻게 됐나

### ① "2030년 140억 달러" — 확인하지 못했다

원본 05편은 벡터 DB 시장을 두고 "**2025년 약 43억 달러로 추정되며 2030년 140억 달러로의 성장이 전망된다**"고 적었다.

이건 **전망이지 사실이 아니다.**\
그래서 그 뒤 실측치가 나왔는지 확인해 봤다.

**확인하지 못했다.**\
**1차 출처(프로젝트·벤더의 발표)에 해당하는 실측치를 찾지 못했다.**\
이 문서의 규칙(수치는 1차 출처의 값만, 잰 조건과 함께)에 걸리므로 **숫자를 옮기지 않는다.**

⚠️ 원본의 그 문장을 "2030년에 140억 달러가 된다"로 읽으면 안 된다.\
원본도 "전망된다"고 썼다.

### ② "벡터 검색은 독립 카테고리로 남을까, 모든 DB 의 기능으로 흡수될까"

원본 05편이 **열어놓은 논쟁**이다.\
「보충(2026-12-10)」 처음 판의 넉 달 반(2026-05-10 \~ 09-20)으로는 결판나지 않는다 — 결론을 적지 않는다.

다만 이 창 안에서 **흡수 쪽 데이터포인트 하나**는 확인됐다.\
「정정(2026-12-10)」 DuckDB v2.0 미리보기가 **유사도 검색용 `NEAREST` 조인**을 SQL 방언 추가 항목으로 올렸다(2026-08-17 — 2026-09-20 에는 미출시였다).\
"전용 엔진이 밀렸다"는 근거는 아니다 — 범용 엔진이 기능을 하나 더 얹었다는 사실이 전부다.

2026-09-20 뒤 — 그 `NEAREST` 조인은 **2.0.0(2026-10-21)으로 실제로 출시됐다.**\
원본 05편이 「확장(bolt-on)」 진영 표에 올린 pgvector 는 **1.0.0(2026-12-08)** 이 됐다(위 「2026-09-20 뒤」 절).\
여전히 결론은 적지 않는다 — 전용 엔진 쪽 제품은 이 문서가 조사하지 않았으므로, 한쪽 진영의 소식만으로 논쟁의 향방을 말할 수 없다.

### ③ HTAP → zero-ETL·레이크하우스

원본이 "2025년 무렵 무게추가 옮겨갔다"고 적은 대목이다.\
이 창(05-10 ~ 09-20)에서 이 판단을 뒤집거나 굳히는 **1차 발표를 확인하지 못했다** — 위 「무엇을 조사했고 무엇을 조사하지 않았나」에 적은 아홉 제품의 릴리스·뉴스 색인 범위에서 그렇다.\
2026-09-20 뒤 — 09-20 \~ 12-10 에는 이 대목에 닿는 발표가 하나 있었다 — **DuckDB Scales**(2026-12-01, 처음에는 Amazon Athena 안에서, 오픈소스판은 "H1 2027" 계획 — 위 DuckDB 절).\
분석 엔진을 관리형 서비스 안에서 100 TB 넘게 수평 확장한다는 발표이지만, 이것이 원본의 판단을 뒤집는지 굳히는지는 **이 문서가 적지 않는다** — 발표문에 HTAP·zero-ETL 에 대한 문장이 없다.

---

## 아직 안 끝난 것

「출시됐다」로 읽히면 안 되는 것들을 따로 모은다.

| 항목 | 2026-09-20 현재 상태 | 출처가 말한 일정 |
|---|---|---|
| **PostgreSQL 19** | **베타** (Beta 3, 2026-08-13) | Beta 1 안내문이 "September/October 2026" 무렵으로 **예상** |
| **DuckDB v2.0** | **미출시** — 미리보기(08-17)와 **알파**(09-02)까지 | 미리보기는 "coming this fall", 알파 글은 "ready for release in **October**" — 둘 다 **예정**이다 |
| **MySQL 26.10 의 정식 출시** | **Early Access** 까지 나옴 (26.10.0, 2026-09-18) | 노트 제목이 "(Early Access Release)" 라고만 적었다 — GA 날짜는 **확인하지 못했다** |
| **TiDB v8.5 이후 메이저** | 버전명·시기 **미공개** | "공개 로드맵에 확정되는 대로" |

기한이 정해진 것 하나 — **PostgreSQL 14 는 2026-11-12 에 수정 제공이 끝난다.**

### 2026-09-20 뒤 — 위 표의 결과 (2026-12-10)

위 표의 넷과 그 아래 기한 하나(PostgreSQL 14)가 2026-12-10 에 어떻게 됐는지를 같은 순서로 적는다.

| 항목 | 결과 | 출처 |
|---|---|---|
| **PostgreSQL 19** | **나왔다** — 2026-11-19 정식 출시. 단 SQL/PGQ·온라인 체크섬 전환은 Beta 4(09-24)에서 되돌려져 빠졌다 | 19 정식 출시·Beta 4 안내문 |
| **DuckDB v2.0** | **나왔다** — 2.0.0 LTS, 2026-10-21 (알파 글의 「10월」 목표 그대로) | 2.0.0 발표문 |
| **MySQL 26.10** | **바뀌었다** — 같은 노트의 날짜가 2026-10-20 이 되고 EA 표기가 사라졌다. 노트는 GA 라고 부르지 않는다 | 26.10.0 노트 |
| **TiDB v8.5 이후 메이저** | **아직이다** — 창 안 GitHub 릴리스 0건(노트 없는 `v26.x` 태그는 있다 — 성격 미확인), 지원 정책 페이지 문구 그대로 | GitHub releases · 지원 정책 |
| **PostgreSQL 14 수정 종료** | **끝났다** — 14.25 (2026-11-12)가 마지막 릴리스 | 11-12 패치 안내문 |

2026-12-10 에 새로 「예정」인 것은 이렇다 — 출처가 스스로 예정·계획이라고 적은 것만 옮긴다.

| 항목 | 2026-12-10 현재 상태 | 출처가 말한 일정 |
|---|---|---|
| **CockroachDB v27.1** | 미출시 | 릴리스 색인의 「Upcoming」 표가 Innovation, "2027 Q1" — 표 위 문장이 "proposed plans that are subject to change" 라고 적었다 |
| **DuckDB 2.1** | 미출시 | 2.0.1 발표문이 `UPDATE ... FROM`·`MERGE` 의 정확성과 성능을 함께 잡는 수정을 2.1 에서 "expect" 한다고 적었다 — 날짜는 없다 |
| **DuckDB 1.5 지원 종료** | 지원 중 | 2.0.0 발표문이 "until March 2027" |
| **DuckDB Scales 오픈소스판** | 미공개 — Amazon Athena 안에서만 | 2026-12-01 발표문이 "an open-source release planned for H1 2027" |
| **Amazon Athena powered by DuckDB 의 GA** | Preview | 같은 발표문이 "the GA release planned for 2027" |

2026-12-10 뒤 — 위 다섯을 2026-12-22 에 다시 보아도 **모두 그대로 미출시 · 예정**이다.\
CockroachDB 의 「Upcoming」 표는 v27.1 을 여전히 "2027 Q1" 로 적고, DuckDB 뉴스 색인에는 2.1 · Scales 오픈소스판의 발표가 없다.\
대신 새 「예정」이 하나 생겼다 — **MySQL 27.1** 은 2026-12-11 에 Early Access 로만 나와 있다(위 「2026-12-10 뒤 — 2026-12-22 까지」 절).

---

## 용어 풀이

이 문서에서 처음 나온 용어만 모았다(정의는 각각 첫 등장 자리에 있다).

| 용어 | 한 줄 |
|---|---|
| **SQL/PGQ** | 관계형 테이블을 속성 그래프로 정의해 SQL 표준 문법으로 그래프 질의를 던지는 기능 (PostgreSQL 19 베타에 있었으나 Beta 4 에서 되돌려져 19 정식판에는 없다) |
| **캘린더 버저닝 (YY.M.P)** | 버전 번호에 출시 연·월을 그대로 쓰는 방식 (MySQL 26.7 부터) |
| **CSA (Change Stream Applier)** | MySQL 복제본 쪽 SQL 적용기의 새 구현 — 기존 MTA 를 대체하지 않는 채널별 선택지 |
| **Innovation 릴리스** | 지원 기간이 짧은 대신 최신 기능을 먼저 담는 계열 (MySQL·CockroachDB 가 각각 이 이름을 쓴다 — 다만 MySQL 26.7.0 릴리스 노트는 자신을 그렇게 부르지 않는다) |
| **DuckDB as a Server** | DuckDB 프로세스가 네트워크로 DB 를 제공하고 다른 DuckDB 가 붙는 방식 (2026-09-20 에는 v2.0 예정이었고, 2.0.0 이 2026-10-21 에 나왔다 — in-process 모델을 버린 것은 아니다) |
| **WAIT FOR LSN** | 스탠바이의 세션이, 복제본이 주 서버의 WAL 을 특정 위치까지 재생할 때까지 기다린 뒤 질의하게 하는 명령 — 방금 쓴 값을 복제본에서 읽기 위해 (PostgreSQL 19) |
| **네 자리 릴리스 번호 (MAJOR.MINOR.PATCH.UPDATE)** | 세 자리 뒤에 갱신 자리를 붙인 MySQL 의 번호 꼴 — 2026-11-24 의 보안 패치 9.7.4.1·26.10.0.1 이 이 꼴이다. 기존 `VERSION()` 은 세 자리 그대로 |
| **Regular 릴리스** | CockroachDB 의 두 계열 중 지원 기간이 긴 쪽 — v26.4 문서는 자기를 "a required Regular release" 라 부르고, 릴리스 색인은 해마다 `.4` 릴리스가 나중에 LTS 로 승격된다고 적는다 |
| **기술 권고 (Technical Advisory)** | CockroachDB 가 보안·안정성 문제를 알리는 문서 — 2026-10-26 의 eMudhra 건과 2026-11-18 의 데이터 정합성 건이 여기에 올랐다 |
| **fork 없는(forkless) 스냅샷** | 스냅샷·전체 동기화를 프로세스 fork 대신 백그라운드 스레드로 하는 방식 — 시작 때 켜야 하는 opt-in (Valkey 9.2) |
| **반복 인덱스 스캔 (iterative index scan)** | 근사 인덱스가 필터 뒤 결과가 모자랄 때 인덱스를 더 훑어 채우는 방식 — pgvector 1.0 에서 HNSW 의 기본이 됐고, 거리 조건 질의는 느려질 수 있다 |

---

## 출처

이 문서는 **재서술이 아니라 새로 쓴 것**이다.\
앞의 01~06편은 `~/project/database-history/` 원본을 정본으로 두고 옮긴 것이지만, 이 편은 원본이 없다.\
그래서 「원문과 같은가」 대신 「**출처가 있는가**」로 검증한다 — 출처 없는 문장은 쓰지 않았다.

**이 문서의 조사 창**: **2026-05-10 \~ 2026-09-20**(처음 판), 이어서 **2026-09-20 \~ 2026-12-10**(2026-12-10 판), 다시 **2026-12-10 \~ 2026-12-22**(2026-12-22 판).\
시작을 날짜 하나로 못박는다 — **2026-05-10 은 원본이 인용한 가장 늦은 출처의 날짜**이고, 그 뒤를 원본이 모른다는 것이 확실한 첫 시점이다.\
원본 repo 의 마지막 커밋은 2026-06-28 이지만 **커밋일을 창의 시작으로 쓰지 않는다** — 커밋일과 「원본이 아는 마지막 날」은 다르고, 두 기준을 섞으면 같은 사건이 창 안과 밖을 오간다.\
**처음 판 본문의 포함·제외는 전부 05-10 기준이다.**\
**이 문서의 기준일**: 2026-12-22 (처음 판 2026-09-20, 둘째 판 2026-12-10).\
2026-09-20 판이 메운 간격은 **약 4개월 반**이었고, 2026-12-10 판이 이은 창은 **81일**(12-10 과 09-20 의 날짜 차이, 직접 센 값 — 양끝을 넣어 세면 82일)이다.\
2026-12-22 판이 이은 창은 **12일**(12-22 와 12-10 의 날짜 차이, 직접 센 값)이고, 12-10 당일 날짜의 항목은 아홉 제품의 색인에서 찾지 못했다 — 셋을 합쳐 이 문서는 2026-05-10 부터 2026-12-22 까지를 다룬다.\
2026-09-20 뒤의 창은 09-20 을 **포함한** 날짜부터 센다 — 경계에 걸린 항목은 없었다(09-20 당일 날짜의 릴리스·발표는 찾지 못했다).

**1차 출처** — 프로젝트 공식 릴리스 노트·공식 블로그·공식 문서

| # | 제목 | 발행일 | URL |
|---|---|---|---|
| P1 | PostgreSQL 19 Beta 1 Released! | 2026-06-04 | https://www.postgresql.org/about/news/postgresql-19-beta-1-released-3313/ |
| P1b | PostgreSQL 19 Beta 2 Released! | 2026-07-16 | https://www.postgresql.org/about/news/postgresql-19-beta-2-released-3350/ |
| P2 | PostgreSQL 18.6, 17.11, 16.15, 15.19, 14.24 and 19 Beta 3 Released! | 2026-08-13 | https://www.postgresql.org/about/news/postgresql-186-1711-1615-1519-1424-and-19-beta-3-released-3365/ |
| P2b | PostgreSQL 18.4, 17.10, 16.14, 15.18, and 14.23 Released! | 2026-05-14 | https://www.postgresql.org/about/news/postgresql-184-1710-1614-1518-and-1423-released-3297/ |
| P3 | Changes in MySQL 26.7.0 (MySQL 26.7 Release Notes) | 2026-07-28 | https://dev.mysql.com/doc/relnotes/mysql/26.7/en/news-26-7-0.html |
| P3b | Changes in MySQL 26.7.1 (docker image 전용 보안 패치) | 2026-08-18 | https://dev.mysql.com/doc/relnotes/mysql/26.7/en/news-26-7-1.html |
| P3c | Changes in MySQL 26.10.0 (Early Access Release) | 2026-09-18 | https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0.html |
| P4 | MySQL Releases: Innovation and LTS (MySQL 9.7 Reference Manual) | (문서, 날짜 미표기) | https://dev.mysql.com/doc/refman/9.7/en/mysql-releases.html |
| P5 | A Preview of DuckDB v2.0 | 2026-08-17 | https://duckdb.org/2026/08/17/duckdb-20-highlights |
| P5b | Try DuckDB v2.0-alpha (10월 출시 목표·기능 동결) — 「보충(2026-12-10)」 2026-12-10 에 연 제목은 "Try DuckDB v2.0-dev" | 2026-09-02 | https://duckdb.org/2026/09/02/try-duckdb-20-alpha |
| P5c | DuckLabs to Join AWS, Projects to Remain Open Source | 2026-08-26 | https://duckdb.org/2026/08/26/ducklabs-to-join-aws |
| P6 | Announcing DuckDB 1.5.4 (Variegata) | 2026-06-17 | https://duckdb.org/2026/06/17/announcing-duckdb-154 |
| P6b | DuckDB 1.5.3: Not an Ordinary Patch Release | 2026-05-20 | https://duckdb.org/2026/05/20/announcing-duckdb-153 |
| P6c | Announcing DuckDB 1.5.5 | 2026-07-22 | https://duckdb.org/2026/07/22/announcing-duckdb-155 |
| P7 | pgvector CHANGELOG (창 안 0.8.3~0.8.6) | 0.8.6 = 2026-07-29 | https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md |
| P8 | MongoDB Release Notes 색인 (Current Stable Release = 8.3-series) | (문서, 날짜 미표기) | https://www.mongodb.com/docs/manual/release-notes/ |
| P8b | Release Notes for MongoDB 8.3 (패치별 날짜) | (문서, 패치별 날짜 표기) | https://www.mongodb.com/docs/manual/release-notes/8.3/ |
| P9 | Valkey 9.1 delivers improvements in security, performance, and more | 2026-05-19 | https://valkey.io/blog/valkey-9-1-delivers-improvements-in-security-performance-and-more/ |
| P10 | What's New in v26.3 (CockroachDB) | 2026-08-19 | https://docs.cockroachlabs.com/docs/releases/v26.3 |
| P11 | CockroachDB Releases (릴리스 종류·GA 일자 색인) | (문서) | https://docs.cockroachlabs.com/docs/releases |
| P12 | TiDB Release Support Policy | (문서) | https://www.pingcap.com/tidb-release-support-policy/ |
| P13 | YugabyteDB releases (시리즈별 출시일·지원 기한 색인) | (문서) | https://docs.yugabyte.com/preview/releases/ybdb-releases/ |
| P14 | v2026.1 series (STS) 릴리스 노트 (빌드별 날짜·Highlights) | 최초 빌드 2026-06-29 | https://docs.yugabyte.com/preview/releases/ybdb-releases/v2026.1/ |

2026-09-20 뒤 — 2026-12-10 판에서 더한 1차 출처(열람일 모두 2026-12-10).\
⚠️ 위 P3c 는 같은 URL 이 2026-12-10 에는 "Changes in MySQL 26.10.0 (2026-10-20)" 로 바뀌어 있다(Early Access 표기 없음) — 위 표의 제목·날짜는 2026-09-20 에 본 값이다.

| # | 제목 | 발행일 | URL |
|---|---|---|---|
| P15 | PostgreSQL 19 Beta 4 Released! | 2026-09-24 | https://www.postgresql.org/about/news/postgresql-19-beta-4-released-3386/ |
| P15b | PostgreSQL 19 RC 1 Released! | 2026-10-15 | https://www.postgresql.org/about/news/postgresql-19-rc-1-released-3409/ |
| P15c | PostgreSQL 18.7, 17.12, 16.16, 15.20, 14.25, and 19 RC 2 Released! | 2026-11-12 | https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-1425-and-19-rc-2-released-3442/ |
| P15d | PostgreSQL 19 Released! | 2026-11-19 | https://www.postgresql.org/about/news/postgresql-19-released-3449/ |
| P16 | Changes in MySQL 26.10.0 | 2026-10-20 | https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0.html |
| P16b | Changes in MySQL 26.10.0.1 (Critical Security Patch Update) | 2026-11-24 | https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0-1.html |
| P16c | Changes in MySQL 9.7.4 | 2026-10-20 | https://dev.mysql.com/doc/relnotes/mysql/9.7/en/news-9-7-4.html |
| P16d | Changes in MySQL 9.7.4.1 (Critical Security Patch Update) | 2026-11-24 | https://dev.mysql.com/doc/relnotes/mysql/9.7/en/news-9-7-4-1.html |
| P16e | Oracle Critical Security Patch Update Advisory - November 2026 (Oracle MySQL Risk Matrix) | Rev 1 2026-11-17 · Rev 2 2026-12-04 | https://www.oracle.com/security-alerts/cspunov2026.html |
| P16f | MySQL Releases: Innovation and LTS (MySQL 26.10 Reference Manual) — WebFetch 로 읽음 | (문서, 날짜 미표기) | https://dev.mysql.com/doc/refman/26.10/en/mysql-releases.html |
| P17 | Announcing DuckDB 2.0.0 LTS “Cinnamon Teal” | 2026-10-21 | https://duckdb.org/2026/10/21/announcing-duckdb-200.html |
| P17b | Announcing DuckDB 2.0.1 LTS | 2026-11-20 | https://duckdb.org/2026/11/20/announcing-duckdb-201.html |
| P17c | Announcing DuckDB 1.5.6 | 2026-09-28 | https://duckdb.org/2026/09/28/announcing-duckdb-156.html |
| P17d | DuckDB Scales and DuckDB in Amazon Athena | 2026-12-01 | https://duckdb.org/2026/12/01/duckdb-scales.html |
| P18 | What's New in v26.4 (CockroachDB) | 2026-10-26 | https://docs.cockroachlabs.com/docs/releases/v26.4 |
| P18b | Technical Advisories 색인 (CockroachDB) | (색인, 항목별 날짜) | https://docs.cockroachlabs.com/docs/advisories |
| P18c | Technical Advisory S-26102609 (eMudhra) | 2026-10-26 | https://docs.cockroachlabs.com/docs/advisories/s26102609 |
| P19 | Valkey 9.2 offers forkless snapshots, compressed replication, ACL roles, and more | 2026-11-19 | https://valkey.io/blog/valkey-9.2-release/ |
| P19b | Valkey GitHub 릴리스 노트 (9.1.3 · 9.1.4 · 9.2.0 · 9.2.1 · 9.2.2 · 9.1.5 · 7.2.15\~17 · 8.0.12\~14 · 8.1.11\~13 · 9.0.7\~9) | 노트 본문 날짜 | https://github.com/valkey-io/valkey/releases |
| P20 | pgvector CHANGELOG (0.8.7 · 1.0.0) | 1.0.0 = 2026-12-08 | https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md |
| P20b | pgvector README — Upgrade Notes 1.0 · v0.8.7 README 의 Iterative Index Scans | (문서) | https://github.com/pgvector/pgvector#10 · https://github.com/pgvector/pgvector/tree/v0.8.7#iterative-index-scans |
| P21 | Release Notes for MongoDB 9.0 | 9.0.0 = 2026-09-28 | https://www.mongodb.com/docs/manual/release-notes/9.0/ |

2026-12-10 뒤 — 2026-12-22 판에서 더한 1차 출처(열람일 모두 2026-12-22).

| # | 제목 | 발행일 | URL |
|---|---|---|---|
| P22 | Changes in MySQL 27.1.0 (Early Access Release) — WebFetch 로 읽음 | 2026-12-11 | https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-27-1-0.html |
| P23 | The dux Local User Interface for DuckDB (Preview) | 2026-12-16 | https://duckdb.org/2026/12/16/dux-preview.html |
| P24 | Release Notes for MongoDB 9.0 (다시 열람 — 9.0.10) | 9.0.10 = 2026-12-16 | https://www.mongodb.com/docs/manual/release-notes/9.0/ |
| P25 | v2026.1 series 릴리스 노트 (다시 열람 — v2026.1.3.3) | v2026.1.3.3 = 2026-12-16 | https://docs.yugabyte.com/preview/releases/ybdb-releases/v2026.1/ |
| P26 | Changes to the PostgreSQL Minor Release Schedule | 2026-12-11 | https://www.postgresql.org/about/news/changes-to-the-postgresql-minor-release-schedule-3482/ |

**색인 출처** — 「없었다」를 세기 위해 연 목록 페이지들

| # | 무엇을 세려고 열었나 | URL |
|---|---|---|
| X1 | PostgreSQL 창 안 발표 전수 (4건) | https://www.postgresql.org/about/newsarchive/pgsql/ |
| X2 | DuckDB 창 안 릴리스 전수 (1.5.3·1.5.4/1.4.5·1.5.5) | https://duckdb.org/news/ |
| X3 | Valkey 9.1 이후 릴리스 발표 0건 (게시물 14건) | https://valkey.io/blog/ |
| X4 | TiDB 창 안 릴리스 (v8.5.7·v8.5.8 패치뿐, 최신 메이저는 v8.5.0/2024-12-19) | https://github.com/pingcap/tidb/releases |
| X5 | MySQL 창 안 릴리스 전수 (26.7.0·26.7.1·26.10.0) | https://dev.mysql.com/doc/relnotes/mysql/26.7/en/ |
| X6 | MySQL 9.7 라인 창 안 패치 (9.7.1·9.7.2·9.7.3) | https://dev.mysql.com/doc/relnotes/mysql/9.7/en/ |
| X7 | 2026-09-20 뒤 — PostgreSQL 09-20 \~ 12-10 발표 전수 (4건) | https://www.postgresql.org/about/newsarchive/pgsql/ |
| X8 | 2026-09-20 뒤 — MySQL 26.10 라인 (26.10.0 · 26.10.0.1) | https://dev.mysql.com/doc/relnotes/mysql/26.10/en/ |
| X9 | 2026-09-20 뒤 — DuckDB 버전 릴리스 (1.5.6 · 2.0.0 · 2.0.1) · 「Release」 분류 글 여섯(글마다 열어 분류 표기를 읽음) | https://duckdb.org/news/ |
| X10 | 2026-09-20 뒤 — CockroachDB 메이저·LTS 승격·예정 (v26.4 · v26.2 LTS · v27.1 예정) | https://docs.cockroachlabs.com/docs/releases |
| X11 | 2026-09-20 뒤 — YugabyteDB 시리즈 표 (새 시리즈 없음) | https://docs.yugabyte.com/preview/releases/ybdb-releases/ |
| X12 | 2026-09-20 뒤 — TiDB 릴리스 (0건) | https://github.com/pingcap/tidb/releases |
| X13 | 2026-09-20 뒤 — Valkey 릴리스 태그·날짜 (2026-09-20 판의 창도 다시 봄) | https://github.com/valkey-io/valkey/releases |
| X14 | 2026-09-20 뒤 — MongoDB Current Stable Release (9.0-series) | https://www.mongodb.com/docs/manual/release-notes/ |
| X15 | 2026-12-10 뒤 — 같은 아홉 제품의 색인을 다시 연 것: PostgreSQL 뉴스(발표 1건 — P26) · MySQL 26.10 · 9.7 노트 색인(WebFetch) · DuckDB 뉴스 · CockroachDB 릴리스 · 권고 색인 · YugabyteDB 색인 · TiDB · Valkey GitHub releases · pgvector CHANGELOG · MongoDB 색인 | X1 · X8 · X6 · X9 · X10 · P18b · X11 · X12 · X13 · P20 · X14 의 URL |

**2차 출처** — 길잡이로만 썼고, 본문 사실은 전부 위 1차에서 확인했다.\
이 문서 본문에는 2차 출처에만 근거한 문장이 **없다.**

**부정 주장의 근거 — 어디를 열어 무엇을 셌는지**

| 부정 주장 | 연 곳 | 방법과 결과 |
|---|---|---|
| pgvector 에 새 기능 항목이 없었다 | P7 | CHANGELOG 를 날짜로 걸러 창 안 네 판(0.8.3~0.8.6)의 항목을 전수로 읽었다 — 전부 수정·메모리 항목 |
| MongoDB 에 8.4·9.0 이 없었다 | P8 · P8b | 색인의 Current Stable Release 가 8.3-series 이고 그 아래는 8.0·7.0 뿐. 8.3 노트의 창 안 항목은 패치 7건 |
| Valkey 에 9.1 이후 릴리스 발표가 없었다 | X3 | 색인 게시물 65건 전부의 날짜·유형을 읽어 05-19 이후 14건을 추렸다 — `Announcements` 유형 0건 |
| TiDB 에 새 메이저가 없었다 | X4 | releases 목록의 태그·발행일을 훑었다 — 창 안은 v8.5.7·v8.5.8 패치뿐 |
| DuckDB 에 메이저가 없었다 | X2 | 뉴스 색인의 창 안 릴리스 발표 세 건을 각각 열어 확인했다 |
| MySQL 창 안 릴리스가 여섯뿐이다 | X5 · X6 | 두 라인(26.x·9.7)의 릴리스 노트 색인에서 제목의 날짜를 읽어 창으로 걸렀다 |
| CockroachDB 창 안 메이저가 v26.3 뿐이다 | P11 | "Supported releases" 표의 GA 날짜 — 직전 v26.2 는 2026-04-27 로 창 밖 |

⚠️ 위 확인은 **요약이 아니라 페이지 원문을 받아 날짜·문자열을 직접 세는 방식**으로 했다.

2026-09-20 뒤(2026-12-10)의 부정 주장은 아래에서 왔다.\
위 표의 「MongoDB 에 8.4·9.0 이 없었다」는 2026-09-20 에는 맞았고 2026-12-10 에는 **더 이상 맞지 않는다**(9.0.0 = 2026-09-28).\
「Valkey 에 9.1 이후 릴리스 발표가 없었다」는 블로그에 대해서만 맞다 — GitHub 릴리스는 있었다(본문 「조용했던 갈래」의 ⚠️).

| 부정 주장 | 연 곳 | 방법과 결과 |
|---|---|---|
| TiDB 에 09-20 \~ 12-10 릴리스가 없었다 | X12 | GitHub API 로 releases 목록의 태그·발행일을 받았다 — 가장 늦은 것이 v7.5.8(2026-09-17). 「릴리스」 는 GitHub Releases 기준이다 — 태그 목록에는 `v26.9.0`(2026-12-02)·`v26.3.29`(2026-12-07) 등 32개의 `v26` 태그가 있으나 노트가 없다 |
| YugabyteDB 에 새 시리즈가 없었다 | X11 | 시리즈 표의 행을 셌다 — v2026.1 STS 가 가장 새 시리즈 |
| CockroachDB 의 창 안 메이저가 v26.4 뿐이다 | X10 | "Supported CockroachDB versions" 표의 "Initial Release" 날짜 — v26.3 은 2026-08-19 로 창 밖 |
| MySQL 26.10.0 노트에 "Early Access" 가 없다 | P16 · X8 | 노트 본문과 색인 HTML 에서 `early access` **0회** |
| MySQL 26.10.0 노트가 GA·Innovation 이라 부르지 않는다 | P16 | 본문에서 `General Availability`·`Innovation` **0회** |
| pgvector 1.0 의 의미를 설명한 문장을 찾지 못했다 | P20 · P20b | CHANGELOG 의 1.0.0 항목과 README 전체를 읽었다. GitHub releases 는 비어 있다(API 결과 0건). 블로그·메일링 리스트는 보지 않았다 |
| DuckDB 2.0 미리보기에 에이전트 모드가 없었다 | P5 | 미리보기 원문에서 `agent` **0회** |
| eMudhra 건이 Valkey·MongoDB·MySQL·PostgreSQL·DuckDB 의 위 출처에 없다 | P15\~P21 | 받은 원문 전부(Oracle 권고 P16e 포함)에서 `emudhra` 를 찾았다 — CockroachDB 출처(P18·P18b·P18c)에서만 나왔다 |
| MySQL 매뉴얼이 26.10 을 Innovation·LTS 어느 쪽으로도 분류하지 않는다 | P16f | 26.10 판 절에서 "26.10"·"26.7" 이 든 문장을 전부 받아 읽었다 — 트랙을 지정한 문장이 없다 |

**열지 못한 문서**

- 처음에 열리지 않았던 두 문서는 같은 날 다시 열었다 — **Oracle CSPU 권고(2026-11)** 는 브라우저 UA 의 curl 로 받았고(P16e), **MySQL 레퍼런스 매뉴얼의 "MySQL Releases: Innovation and LTS"(26.10 판)** 는 curl 로는 여전히 "Technical Difficulties" 페이지만 와서 WebFetch 로 읽었다(P16f — 요약 모델이 옮겨 준 원문 문장으로 읽었으므로 글자 대조의 강도가 curl 사본보다 한 단계 낮다). 9.7 판 매뉴얼은 다시 열지 않았다.
- DuckDB Scales 의 자세한 내용을 담았다는 ducklabs.com 의 글과 보도자료는 열지 않았다.
- PostgreSQL 19 의 전체 릴리스 노트(`docs/19/release-19.html`)는 열지 않았다 — 본문은 안내문의 서술 범위만 옮겼다.

**참고 — 원본 repo**: `~/project/database-history/` (마지막 커밋 2026-06-28).\
읽기만 했다 — 창의 시작(2026-05-10)은 05편 출처 절의 가장 늦은 인용 날짜에서 가져왔다.
