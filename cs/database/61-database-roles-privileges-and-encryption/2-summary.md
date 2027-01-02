# database/61-database-roles-privileges-and-encryption — DB의 역할 · 권한 · 암호화: 누가 접속해 무엇까지 할 수 있나 — 정리 (힌트)

## 해결하는 문제

서비스를 처음 띄울 때 계정 하나로 다 한다. 테이블을 만든 그 계정으로 앱도 접속한다.

```text
  앱 서버 ──(migrator 계정 · 평문 TCP)──> DB
              │
              ├ 테이블을 만든 계정 = 소유자     -> DROP · TRUNCATE · ALTER 가 다 된다
              ├ SQL 주입 한 번, 지워진 WHERE 한 줄 -> 그 힘이 그대로 쓰인다
              ├ 행 수준 보안 정책을 걸어도       -> 소유자는 정책을 받지 않는다
              └ 중간 장비에서 바이트를 보면      -> 쿼리와 결과가 글자로 보인다
```

- 앱이 하는 일은 행을 읽고 쓰는 것뿐인데, 접속한 계정은 테이블을 없앨 수도 있다. 하는 일과 가진 힘이 어긋나 있다. 사고 뒤에 "어느 계정이 무엇을 했나"를 물어도 계정이 하나라 답이 없다.

쉬운 예: 건물 관리인의 만능 열쇠를 배달 기사에게도 복사해 준다. 기사는 1층 우편함만 열면 되는데 열쇠는 기계실도 연다. 열쇠를 잃어버리면 건물 전체가 열린다.

똑같은 구조다.\
DB는 "누구인가"를 **역할(role)**로, "무엇을 해도 되나"를 **권한(privilege)**으로 적는다. 접속한 역할이 가진 권한만큼만 문장이 실행된다. 여기에 두 가지를 더한다. 선 위의 바이트와 디스크의 바이트를 남이 읽지 못하게 하는 **암호화**, 누가 무엇을 했는지 남기는 **감사**다.

실무 예:
- 배포 뒤 새 테이블에서만 `permission denied for table`이 난다. 읽기 전용이라고 만든 분석 계정이 전화번호 열까지 읽는다.
- 주민번호 열을 암호화했는데 서버 로그에 평문과 키가 함께 남아 있다.

이 주제의 자리: [security/01번](../../security/01-security-principles/2-summary.md)이 최소 권한을 원칙으로 세웠고, [02번](../02-keys-and-constraints/2-summary.md)이 테이블과 제약을 만들었다. 이 글은 그 원칙을 DB의 역할과 `GRANT`로 옮긴다. 뒤 주제 [43번](../43-row-level-security/2-summary.md)은 "앱은 소유자가 아닌 역할로 접속한다"를 전제로 행 단위의 정책을 다룬다. 그 전제를 만드는 법이 이 글이다.

> 제품 한정: 이 글의 문법과 기본값은 **PostgreSQL 19**(2026-11-19 릴리스)의 것이다. 다른 제품은 낱말과 기본값이 다르다. 그쪽 문서는 열지 못해 적지 않았다.

## 동작·원리

### 1. 접속에서 쿼리까지 — 차례로 지나는 문

```text
  클라이언트
     │  ① pg_hba.conf      이 주소 · 이 역할 · 이 DB 의 접속을 받나, 무엇으로 인증하나
     │  ② 인증             비밀번호(SCRAM) · 인증서 …
     │  ③ DB 의 CONNECT    이 역할이 이 데이터베이스에 붙어도 되나
     ▼
  세션(역할 하나로 열린다)
     │  ④ 스키마의 USAGE   이 스키마 안의 이름을 찾아도 되나
     │  ⑤ 객체의 권한      이 테이블에 SELECT · INSERT … 를 해도 되나
     │  ⑥ 행 수준 보안     (켜져 있으면) 이 행을 봐도 되나            -> 43번
     ▼
  문장 실행

  옆에서 도는 것: 선 위의 암호화(TLS) · 디스크의 암호화 · 감사 로그
```

- 문은 **차례로** 지난다. 앞문에서 막히면 뒷문의 설정은 보지 않는다. 그래서 에러 글이 어느 문에서 막혔는지를 알려 준다(아래 실험).
- ①은 파일 설정이고 ③ ~ ⑥은 SQL로 준다. `CONNECT`는 접속할 때 `pg_hba.conf`의 제한에 **더해** 검사된다(5.9 Privileges).
  - *TLS*: Transport Layer Security. 연결의 바이트를 암호화하고 상대를 인증서로 확인하는 프로토콜이다. PostgreSQL 문서는 옛 이름 SSL을 같은 뜻으로 쓴다(18.9).

### 2. 역할 — 사용자와 그룹이 한 가지다

```text
  CREATE ROLE shop_read NOLOGIN;      -- 그룹으로 쓰는 역할(접속하지 못한다)
  CREATE ROLE analyst   LOGIN ...;    -- 사람이나 앱이 접속하는 역할
  GRANT shop_read TO analyst;         -- 소속: analyst 는 shop_read 의 구성원

  역할의 속성(권한이 아니다):  LOGIN · SUPERUSER · CREATEDB · CREATEROLE · REPLICATION · BYPASSRLS
```

- *역할(role)*: 접속의 주체이자 권한을 받는 이름. `LOGIN` 속성이 있는 역할이 흔히 말하는 "DB 사용자"다. `CREATE USER`는 `LOGIN`이 기본으로 붙는 `CREATE ROLE`이다(21.2).
  - 흔한 오해: 역할은 데이터베이스마다 따로 있다 — 아니다. 역할은 클러스터 전체에 하나씩이다(21.1). 테이블과 스키마는 데이터베이스마다 따로다.
- *슈퍼유저*: 로그인할 권리만 빼고 권한 검사를 건너뛰는 속성. 문서는 "dangerous privilege"라 부르고 대부분의 일을 슈퍼유저가 아닌 역할로 하라고 적는다(21.2).
- *소속(membership)*: `GRANT 그룹 TO 구성원`. 구성원이 그룹의 권한을 쓰는 길은 둘이다(21.3).
  - `INHERIT` 선택지로 받은 소속: 접속하자마자 그룹의 권한이 자기 것처럼 쓰인다. 역할의 기본값이다.
  - `SET` 선택지로 받은 소속: `SET ROLE 그룹`으로 잠깐 그 역할이 된다. 그동안 만든 객체의 소유자는 그룹이다.
- 속성은 권한처럼 물려받지 않는다. `CREATEDB`를 가진 그룹의 구성원은 `SET ROLE`을 해야 그 속성을 쓴다(21.3).

### 3. 소유자와 권한 — 서로 다른 두 가지 힘

```text
  객체를 만든 역할 = 소유자(owner)
    ├ 타고난 힘: 고치기(ALTER) · 없애기(DROP) · 권한 주고 거두기   <- GRANT 로 줄 수 없다
    └ 보통의 권한: SELECT · INSERT …                              <- 스스로 거둘 수도 있다

  그 밖의 역할
    └ GRANT 로 받은 권한만.  PUBLIC = "모든 역할"을 뜻하는 이름
```

- *소유자*: 객체를 만든 문장을 실행한 역할. 처음에는 소유자(와 슈퍼유저)만 그 객체로 무엇이든 할 수 있다(5.9).
- 객체를 고치거나 없앨 권리는 소유자에게 타고난 것이라 `GRANT`로 주거나 `REVOKE`로 거둘 수 없다(5.9). 그래서 **앱이 소유자로 접속하면 `DROP TABLE`을 막을 방법이 권한에는 없다.** 실험에서 소유자가 자기에게 `REVOKE ALL`을 한 뒤 `SELECT`는 `permission denied for table`이었지만, 자기에게 다시 `GRANT`하는 것과 `DROP TABLE`은 그대로 됐다. 소유자는 권한을 다시 줄 힘을 잃지 않는다(5.9).
  - 이 힘이 다른 역할에 닿는 길은 따로 있다. 소유 역할의 **구성원**은 그 힘을 물려받고(5.9), 테이블은 **스키마의 소유자**도 없앨 수 있다(DROP TABLE 문서). 실험에서도 둘 다 됐다. 앱 역할을 소유 역할의 구성원으로 넣으면 나눈 뜻이 없어진다.
- 권한의 종류는 객체마다 다르다(5.9, 표 5.1).

| 객체 | 줄 수 있는 권한 | ACL의 글자 |
|---|---|---|
| 테이블 | `SELECT` · `INSERT` · `UPDATE` · `DELETE` · `TRUNCATE` · `REFERENCES` · `TRIGGER` · `MAINTAIN` | `r a w d D x t m` |
| 테이블의 열 | `SELECT` · `INSERT` · `UPDATE` · `REFERENCES` | `r a w x` |
| 시퀀스 | `SELECT` · `UPDATE` · `USAGE` | `r w U` |
| 스키마 | `USAGE` · `CREATE` | `U C` |
| 데이터베이스 | `CREATE` · `TEMPORARY` · `CONNECT` | `C T c` |
| 함수 · 프로시저 | `EXECUTE` | `X` |

- *ACL*: access control list. 객체마다 붙는 "누가 무엇을 누구에게서 받았나"의 목록이다. `\dp`가 `받은 역할=권한 글자/준 역할` 꼴로 보인다. `shop_app=arwd/migrator`는 "shop_app이 넣기 · 읽기 · 고치기 · 지우기를 migrator에게서 받았다"이다. 받은 역할 자리가 비면 `PUBLIC`이다(5.9).
- `PUBLIC`이 처음부터 갖는 권한이 있다. 데이터베이스의 `CONNECT`와 `TEMPORARY`, 함수의 `EXECUTE`, 언어와 타입의 `USAGE`다. 테이블 · 열 · 시퀀스와 새로 만든 스키마에는 없다(5.9). 처음부터 있는 `public` 스키마에는 `PUBLIC`의 `USAGE`가 있다(5.11.4).
- `public` 스키마에 객체를 만드는 권한은 15판부터 `PUBLIC`에게 없다. 14판 이하에서 올린 데이터베이스에는 남아 있어 `REVOKE CREATE ON SCHEMA public FROM PUBLIC`으로 거둔다(5.11.4 · 5.11.6, 15.0 릴리스 노트).
- `UPDATE` · `DELETE`가 `WHERE`에서 열을 읽으면 `SELECT` 권한도 필요하다(5.9).

### 실험: 아무것도 주지 않은 역할이 테이블에 닿기까지

`migrator`가 데이터베이스 `shop`의 소유자이고 스키마 `shop`과 테이블을 만들었다. `shop_app`은 방금 만든 역할이다. 권한을 하나씩 주며 같은 조회를 되풀이했다. `orders.id`는 `GENERATED ALWAYS AS IDENTITY`, `legacy.id`는 `serial`이다.

(실험, PostgreSQL 19.0 PGDG 꾸러미 · Ubuntu 24.04 x86_64 · 유닉스 소켓, 2026-12-31 — 원출력에서 줄을 골라 실었다. `--` 뒤는 그 줄을 실행한 역할이다)

```text
SELECT count(*) FROM shop.orders;                                -- shop_app, 준 것 없음
ERROR:  permission denied for schema shop
GRANT USAGE ON SCHEMA shop TO shop_app;                          -- migrator
SELECT count(*) FROM shop.orders;                                -- shop_app
ERROR:  permission denied for table orders
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA shop TO shop_app;   -- migrator
SELECT count(*) FROM shop.orders;                                -- shop_app
     3
INSERT INTO shop.orders (customer, amount) VALUES ('choi', 400); -- shop_app, 성공
INSERT INTO shop.legacy (note) VALUES ('first');                 -- shop_app
ERROR:  permission denied for sequence legacy_id_seq
GRANT USAGE ON ALL SEQUENCES IN SCHEMA shop TO shop_app;         -- migrator, 그 뒤 위 INSERT 성공
TRUNCATE shop.orders;                                            -- shop_app
ERROR:  permission denied for table orders
DROP TABLE shop.orders;                                          -- shop_app
ERROR:  must be owner of table orders
CREATE TABLE public.scratch (x int);                             -- shop_app
ERROR:  permission denied for schema public
```

- 에러 글의 낱말이 막힌 문을 말한다. `for schema`는 ④, `for table` · `for sequence`는 ⑤, `must be owner`는 권한으로 풀 수 없는 소유자의 힘이다.
- 테이블 권한은 그 테이블이 쓰는 시퀀스로 번지지 않는다(GRANT 문서의 Notes). `serial` 열은 걸렸고 identity 열은 걸리지 않았다.

### 4. 나중에 만든 테이블 — 기본 권한

- *기본 권한(default privileges)*: "앞으로 이 역할이 만드는 객체에 처음부터 붙일 권한"의 설정. `ALTER DEFAULT PRIVILEGES`로 정하고 이미 있는 객체에는 닿지 않는다.
- 이 설정은 **만드는 역할**에 붙는다. 객체를 만드는 순간의 현재 역할의 설정만 적용되고, 그 역할이 속한 그룹의 설정은 물려받지 않는다(ALTER DEFAULT PRIVILEGES 문서).
- 스키마를 지정한 설정은 전역 설정에 **더해질** 뿐이다. 전역으로 주어진 권한을 스키마 단위로 빼지는 못한다(같은 문서).

(실험, 위와 같은 환경, 2026-12-31 — 원출력에서 줄을 골라 실었다)

```text
CREATE TABLE shop.coupons (code text PRIMARY KEY);               -- migrator
SELECT count(*) FROM shop.coupons;                               -- shop_app
ERROR:  permission denied for table coupons
ALTER DEFAULT PRIVILEGES IN SCHEMA shop
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO shop_app;    -- migrator
CREATE TABLE shop.refunds (id bigint PRIMARY KEY, order_id bigint);   -- migrator
SELECT count(*) FROM shop.refunds;                               -- shop_app
     0
SELECT count(*) FROM shop.coupons;                               -- shop_app, 설정 전에 만든 테이블
ERROR:  permission denied for table coupons
CREATE TABLE shop.hotfix (id int);                               -- postgres(슈퍼유저)
SELECT count(*) FROM shop.hotfix;                                -- shop_app
ERROR:  permission denied for table hotfix
```

- `\ddp`는 설정을 `migrator | shop | table | shop_app=arwd/migrator`로 보였다. 첫 칸이 "누가 만들 때"다.
- 같은 스키마인데도 슈퍼유저가 손으로 만든 `hotfix`에는 권한이 붙지 않았다. 급한 수정을 다른 계정으로 하면 이 꼴이 된다.

### 5. 그룹 역할 · 열 권한 · 정의자 권한 함수

- 읽기 전용 권한은 사람마다 주지 않고 그룹 역할에 준 뒤 사람을 그룹에 넣는다. 사람이 바뀌어도 권한 문장은 그대로다(21.3).
- 열에만 준 `SELECT`는 그 열만 읽게 한다. 거꾸로 테이블 전체에 준 뒤 한 열을 거두는 것은 듣지 않는다. 테이블 단위의 권한은 열 단위의 조작에 영향받지 않는다(GRANT 문서의 Notes).
- *정의자 권한 함수(`SECURITY DEFINER`)*: 부른 역할이 아니라 **함수 소유자**의 권한으로 도는 함수. 테이블은 못 읽게 두고 정해진 계산 하나만 열어 줄 때 쓴다. 기본은 부른 쪽의 권한(`SECURITY INVOKER`)이다(CREATE FUNCTION).
  - 함수의 `EXECUTE`는 `PUBLIC`에게 기본으로 있다. 정의자 권한 함수를 만들면 `PUBLIC`에게서 거두고 필요한 역할에만 준다.
  - 문서는 이런 함수에 `search_path`를 고정하고 임시 스키마 `pg_temp`를 맨 뒤에 두라고 적는다. 믿지 못할 사용자가 같은 이름의 객체를 앞선 스키마에 만들어 함수가 그것을 쓰게 하는 일을 막는다(CREATE FUNCTION, "Writing SECURITY DEFINER Functions Safely").

(실험, 위와 같은 환경, 2026-12-31 — `shop_read`에 `orders`의 `id` · `amount` 열만 주었다. `analyst`는 상속하는 구성원, `intern`은 `WITH INHERIT FALSE`로 넣은 구성원이다. 원출력에서 줄을 골라 실었다)

```text
SELECT id, amount FROM shop.orders ORDER BY id;                  -- analyst, 4행
SELECT sum(amount) FROM shop.orders WHERE customer = 'kim';      -- analyst
ERROR:  permission denied for table orders
SELECT id, amount FROM shop.orders ORDER BY id;                  -- intern
ERROR:  permission denied for schema shop
SET ROLE shop_read;                                              -- intern, 그 뒤 count(*) = 4
GRANT SELECT ON shop.orders TO shop_read;                        -- migrator
REVOKE SELECT (customer) ON shop.orders FROM shop_read;          -- migrator
SELECT customer FROM shop.orders WHERE id = 1;                   -- analyst
 kim
SELECT shop.order_total();                                       -- guest(테이블 권한 없음), 정의자 권한 함수
        1000
REVOKE EXECUTE ON FUNCTION shop.order_total() FROM PUBLIC;       -- migrator
SELECT shop.order_total();                                       -- guest
ERROR:  permission denied for function order_total
```

- `WHERE`에만 쓴 열도 읽는 것이다. 권한 없는 열로 걸러 내는 조회는 막혔다.
- 열 하나를 거둔 뒤에도 `customer`가 읽혔다. 열을 가리려면 테이블 권한을 주지 않고 열 권한만 준다.

### 6. 접속 인증 — pg_hba.conf와 SCRAM

```text
  # 종류     DB     역할                주소               방법
  local      all    all                                    scram-sha-256
  hostssl    shop   shop_app,+shop_read 127.0.0.1/32       scram-sha-256
  (맞는 줄이 없으면 거절)
```

- *`pg_hba.conf`*: 접속 종류 · 주소 · 데이터베이스 · 역할의 조합마다 인증 방법을 적는 파일. hba는 host-based authentication이다.
- 위에서부터 읽어 **처음 맞는 줄 하나**만 쓴다. 그 줄의 인증이 실패해도 다음 줄로 넘어가지 않는다. 맞는 줄이 없으면 거절이다(20.1). 파일은 서버가 뜰 때와 다시 읽으라는 신호를 받을 때 읽힌다 — 고친 뒤 `pg_ctl reload`나 `pg_reload_conf()`를 한다. Windows에서는 고친 것이 다음 새 접속부터 바로 쓰인다(20.1).
- `host`는 암호화 여부를 가리지 않는 TCP, `hostssl`은 TLS로 맺은 TCP만, `local`은 유닉스 소켓이다. 역할 칸의 `+이름`은 그 역할의 구성원 전부다(20.1).
- `trust`는 붙을 수 있는 누구에게나 원하는 역할로의 로그인을 비밀번호 없이 허락한다(20.1). 원격 주소에 쓰면 인증이 없는 것과 같다.
- *SCRAM*: Salted Challenge Response Authentication Mechanism(RFC 5802, SHA-256판은 RFC 7677). 비밀번호를 선에 싣지 않고 서로 가진 것을 증명하는 방식이다.
  - 방법을 고르는 쪽은 서버다. libpq는 기본으로 서버가 요구하는 어떤 인증 방법이든 받아들인다(연결 매개변수 `require_auth`). 그래서 가짜 서버가 평문 비밀번호를 요구하면 클라이언트는 비밀번호를 그대로 보낸다(아래 7절의 실험). `require_auth=scram-sha-256`이면 접속이 실패한다.
  - 서버는 비밀번호가 아니라 `SCRAM-SHA-256$<반복 횟수>:<솔트>$<StoredKey>:<ServerKey>`를 `pg_authid`에 둔다(카탈로그 문서). 실험에서 `SCRAM-SHA-256$4096:`으로 시작했다. 4096은 `scram_iterations`의 기본값이다.
  - 솔트와 반복으로 키를 늘리는 원리는 [security/08번](../../security/08-password-storage-and-kdf/2-summary.md)이 다룬다. RFC 5802는 그 함수 `Hi()`가 "essentially, PBKDF2"라고 적는다.
  - `md5` 방식은 쓰지 않을 예정으로 표시돼 있고, 19판은 MD5 비밀번호로 인증에 성공하면 경고를 낸다(20.5, 19.0 릴리스 노트).

(실험, 위와 같은 환경 · 루프백 TCP, 2026-12-31) `analyst`를 `reject`하는 줄을 모두를 받는 줄 **앞에** 두면 `FATAL:  pg_hba.conf rejects connection for host "127.0.0.1", user "analyst", database "shop", no encryption`이었고, 두 줄의 차례만 바꾸면 접속됐다. `hostssl` 줄만 두고 `sslmode=disable`로 붙으면 `FATAL:  no pg_hba.conf entry for host "127.0.0.1", user "shop_app", database "shop", no encryption`이었다.

### 7. 접속 암호화 — TLS와 sslmode

- 서버가 `ssl = on`이어도 암호화를 쓸지는 기본으로 **클라이언트의 선택**이다(18.9.1). 강제하려면 서버는 `hostssl` 줄만 두고, 클라이언트는 `sslmode`를 올린다.
- 암호화와 "상대가 진짜 서버인가"는 다른 문제다. `sslmode`의 값이 어디까지 지키는지는 아래와 같다(libpq 32.19.3, 표 32.1).

| `sslmode` | 엿보기를 막나 | 중간자를 막나 | 하는 일 |
|---|---|---|---|
| `disable` | 아니오 | 아니오 | 암호화하지 않는다 |
| `allow` · `prefer` | 그럴 수도 | 아니오 | 되면 암호화한다. `prefer`가 기본값이다 |
| `require` | 예 | 아니오 | 암호화하되 서버의 인증서를 확인하지 않는다. 다만 루트 CA 파일이 있으면 `verify-ca`처럼 확인한다 |
| `verify-ca` | 예 | CA의 정책에 달림 | 인증서가 믿는 CA의 것인지 확인한다 |
| `verify-full` | 예 | 예 | 거기에 더해 인증서의 이름이 접속한 호스트 이름과 같은지 확인한다 |

- *중간자(MITM)*: 클라이언트와 서버 사이에서 서버인 척하며 바이트를 읽고 넘기는 제3자.
- `require`의 그 예외는 옛 판과의 호환 때문에 있고, 문서는 기대지 말라고 적는다(32.19.1). 확인이 필요하면 `verify-ca`나 `verify-full`을 적는다. 아래에서 `require`라고 하면 루트 CA 파일이 없는 경우다.
- 문서는 기본값 `prefer`가 "보안의 관점에서는 말이 되지 않는다"고 적는다. 옛 판과의 호환 때문에 남은 기본값이다(32.19.3).
- 핸드셰이크와 인증서 사슬의 원리는 [network/29번](../../network/29-tls-handshake/2-summary.md), 인증서의 발급과 교체는 [network/32번](../../network/32-mtls-and-cert-operations/2-summary.md)이 다룬다.

### 실험: 중계기에서 본 바이트와 인증서 확인

클라이언트와 서버 사이에 바이트를 그대로 넘기며 파일에 적는 TCP 중계기(Python 3.12)를 두고 같은 조회 `SELECT customer, amount FROM shop.orders WHERE customer = 'park'`를 보냈다. 적힌 파일에서 낱말이 든 줄 수를 `grep -a -c`로 셌다.

(실험, PostgreSQL 19.0 · OpenSSL 3.0.13 · 루프백, 2026-12-31 — 서버 인증서는 직접 만든 CA로 서명했고 이름은 `db.example.test`다)

```text
                    sslmode=disable (1051 바이트)   sslmode=require (3166 바이트)
shop_app            2                               0
SELECT customer     1                               0
park                1                               0
app-pw-1(비밀번호)  0                               0

sslmode=require   -> t|TLSv1.3|TLS_AES_256_GCM_SHA384        (pg_stat_ssl 의 ssl · version · cipher)
sslmode=verify-full sslrootcert=ca.crt host=127.0.0.1
  -> server certificate for "db.example.test" (and 1 other name) does not match host name "127.0.0.1"
sslmode=verify-full sslrootcert=ca.crt host=db.example.test hostaddr=127.0.0.1   -> 접속됨
sslmode=verify-ca  sslrootcert=(다른 CA)                     -> SSL error: certificate verify failed
```

- 평문 연결에서는 역할 이름 · 쿼리 · 결과가 글자로 보였다. 비밀번호는 평문 연결에서도 보이지 않았다. 서버가 SCRAM을 요구했고 SCRAM은 비밀번호를 싣지 않기 때문이다. 그래서 "비밀번호가 안전하다"와 "데이터가 안전하다"는 다른 말이다.
- `require`는 인증서가 누구 것인지 묻지 않고 붙었다. 이름이 다른 서버를 걸러 낸 것은 `verify-full`뿐이었다.
- 다른 CA의 인증서를 내밀고 평문 비밀번호를 요구하는 가짜 서버(Python)를 띄우면, `require`로 붙은 `psql`은 비밀번호 `app-pw-1`과 이어지는 `INSERT` 문장을 그대로 넘겼다. `verify-full`은 `certificate verify failed`로, `require_auth=scram-sha-256`은 `server requested a cleartext password`로 끊겼다.

### 8. 저장 암호화 — 어느 층에서 잠그면 누구를 막나

```text
  층                         평문을 보는 곳                    막는 위협
  ① 디스크 · 파일시스템       OS 위 전부(DB · 백업 도구 · root)  디스크나 서버를 통째로 훔쳐 감
  ② 열 단위(pgcrypto)        DB 서버의 메모리 · 선 · 로그       데이터 파일 · WAL · 덤프만 손에 넣음
  ③ 클라이언트(앱)에서        앱뿐                              DB 서버의 관리자 · 서버 침입
```

- PostgreSQL 문서(18.8)의 암호화 선택지에서 저장된 데이터에 대한 것은 위 셋이다. ①은 DB 밖의 기능(Linux의 dm-crypt + LUKS 등)으로 한다.
- 층은 서로를 대신하지 않는다. 선의 암호화는 디스크의 파일을 지키지 않고, 디스크의 암호화는 권한이 넘치는 계정의 조회를 막지 않는다.
- ①은 파일시스템이 올라와 있는 동안의 공격을 막지 못한다. 올라와 있으면 OS가 평문으로 보여 주기 때문이다(18.8).
- ②는 복호화하는 잠깐 동안 평문과 키가 서버에 있다. 서버를 완전히 쥔 사람은 그때 가로챌 수 있다(18.8). pgcrypto 문서는 함수가 서버 안에서 돌므로 데이터와 비밀번호가 클라이언트와의 사이를 평문으로 오간다고 적고, 로컬 접속이나 TLS와 관리자에 대한 신뢰를 조건으로 든다(F.26.8.3).
- ③은 서버 관리자를 믿을 수 없을 때의 길이다(18.8). 대신 DB는 그 열을 원래 값의 뜻대로 걸러 내거나 정렬하거나 인덱스로 찾지 못한다 — 서버가 보는 것은 뜻 모를 바이트이기 때문이다. 암호화할 때마다 결과가 달라지는 방식이면 같은 값끼리의 비교도 안 된다(`pgp_sym_encrypt`로 같은 글자를 두 번 암호화해 견주면 거짓이었다).
- 읽기 계정으로 새는 열은 암호화보다 먼저 열 권한으로 가린다(5절). 암호화는 권한을 지나친 뒤의 방어다.
- 키를 어디에 두고 어떻게 바꾸는가는 [security/09번](../../security/09-randomness-and-key-management/2-summary.md)(봉투 암호화)이, 어느 열이 암호화의 대상인가는 [security/27번](../../security/27-pii-classification-masking-retention/2-summary.md)이 다룬다.

### 실험: 데이터 파일 · WAL · 덤프 · 로그에서 평문 찾기

`cards.pan`에는 평문 글자를, `cards_enc.pan`에는 `pgp_sym_encrypt(값, 키)`의 결과를 넣었다. `CHECKPOINT` 뒤 서버의 파일에서 원래 글자가 든 줄 수를 `grep -a -c`로 셌다. 디스크 암호화는 쓰지 않았다.

(실험, PostgreSQL 19.0 · pgcrypto · `log_statement = 'mod'`, 2026-12-31)

```text
                         평문 열의 값    암호화한 열의 원래 값
데이터 파일(base/…)       1              0
WAL(pg_wal/…)            1              0
pg_dump 의 출력           1              0
서버 로그                 -              1   (키도 1)

LOG:  statement: INSERT INTO shop.cards_enc VALUES (1, 'kim', public.pgp_sym_encrypt('PAN-5555-0000-BBBB', 'demo-key-not-secret'));
```

- 평문 열의 값은 데이터 파일뿐 아니라 WAL과 덤프에도 그대로 있었다. 디스크를 잠그더라도 백업 파일은 다른 곳에 놓이므로 따로 잠가야 한다. 백업은 [20번](../20-backup-and-pitr/2-summary.md), WAL은 [19번](../19-wal-and-logging/2-summary.md)이 다룬다.
- 틀린 키로 복호화하면 `ERROR:  Wrong key or corrupt data`였다. 키 없이 그 열을 조회한 계정이 얻는 것은 뜻 모를 바이트뿐이다. 그리고 열을 암호화하자 원래 값이 세 곳에서 사라졌지만 **문장 로그에 평문과 키가 함께** 남았다. 문서도 문장 로그가 민감한 값을 드러낼 수 있다고 적는다(19.8, `log_statement`).
- `log_statement`를 꺼도 길이 남는다. 에러로 끝난 문장은 기본으로 로그에 적힌다(`log_min_error_statement`의 기본값 `error`). `log_statement = 'none'`에서 기본 키가 겹치는 `INSERT`를 보내자 `STATEMENT:` 줄에 평문과 키가 남았고, 성공한 `INSERT`는 남지 않았다. 오래 걸린 문장을 적는 `log_min_duration_statement`도 문장의 글자를 남긴다(19.8).

### 9. 감사 — 누가 무엇을 했나

- 서버가 기본으로 남길 수 있는 것은 접속(`log_connections`) · 끊김(`log_disconnections`) · 문장(`log_statement`: `none` · `ddl` · `mod` · `all`)이다. `log_statement`의 기본값은 `none`이다(19.8).
- 문장 로그는 "사용자가 보낸 글"을 남긴다. 그 문장이 안에서 **무엇을 건드렸는지**는 남기지 않는다. pgAudit 확장은 문장의 종류(READ · WRITE · ROLE · DDL …)를 가르고, 안에서 실행된 문장을 따로 적으며, DDL의 줄에는 객체의 이름도 적는다(pgAudit README). 세션 감사의 `SELECT` · DML 줄에는 기본으로 객체 이름이 비어 있고 `pgaudit.log_relation`을 켜야 테이블마다 줄이 생긴다.
  - *세션 감사*: 종류로 고른다(`pgaudit.log = 'role, ddl'`).
  - *객체 감사*: 테이블로 고른다. 감사용 역할(`pgaudit.role`)에 권한을 준 테이블과 명령만 남는다. 대상은 `SELECT` · `INSERT` · `UPDATE` · `DELETE`뿐이고 `TRUNCATE`는 들지 않는다. 권한 체계를 "무엇을 적을까"의 표로 다시 쓰는 셈이다.
- 한계 둘을 README가 밝힌다. 슈퍼유저는 pgAudit으로 믿을 만하게 감사할 수 없다 — 감사 설정을 바꿀 수 있는 역할이기 때문이다. (설정의 `SET` 권한을 `GRANT SET ON PARAMETER`로 받은 역할도 바꿀 수 있다. 앱 역할에 주지 않는다.) 그리고 기록은 트랜잭션과 묶이지 않아 커밋된 일의 줄이 없을 수도, 되돌려진 일의 줄이 있을 수도 있다(Caveats).
- 업무 사건의 감사 기록(누가 환불을 승인했나)을 어디에 어떻게 남기는가는 [reliability/18번](../../reliability/18-logs-traces-audit-roles/2-summary.md)과 [security/26번](../../security/26-security-logging-and-audit/2-summary.md)이 다룬다. 여기는 DB 계정의 행동까지다.

### 실험: 문장 로그와 pgAudit

`log_statement = 'ddl'`과 `pgaudit.log = 'role, ddl'`을 함께 켜고, `auditor` 역할에 `cards`의 `SELECT` · `UPDATE`를 주어 객체 감사를 걸었다.

(실험, PostgreSQL 19.0 · pgAudit 19.0 · `log_line_prefix = '%m [%p] %u@%d '`, 2026-12-31 — 줄 머리의 시각과 프로세스 번호는 떼고 줄을 골라 실었다)

```text
migrator 가 보낸 것:  DO $$ BEGIN EXECUTE 'CREATE TABLE shop.imp' || 'ortant (id int)'; END $$;
migrator@shop LOG:  AUDIT: SESSION,1,1,DDL,CREATE TABLE,TABLE,shop.important,CREATE TABLE shop.important (id int),<not logged>
migrator@shop LOG:  statement: GRANT SELECT ON shop.cards TO shop_read;
migrator@shop LOG:  AUDIT: SESSION,2,1,ROLE,GRANT,TABLE,,GRANT SELECT ON shop.cards TO shop_read,<not logged>
shop_app@shop LOG:  AUDIT: OBJECT,1,1,WRITE,UPDATE,TABLE,shop.cards,UPDATE shop.cards SET holder = 'kim2' WHERE id = 1,<not logged>
analyst@shop LOG:  AUDIT: OBJECT,1,1,READ,SELECT,TABLE,shop.cards,SELECT holder FROM shop.cards WHERE id = 1,<not logged>
shop_app@shop ERROR:  permission denied to set parameter "pgaudit.log"
shop_app@shop FATAL:  password authentication failed for user "shop_app"
```

- 글자를 이어 붙여 만든 `CREATE TABLE`은 `log_statement = 'ddl'`의 줄에 없었다(바깥 문장 `DO`가 DDL이 아니다). pgAudit의 줄에는 만들어진 테이블의 이름이 있었다.
- `shop_app`의 `orders` 조회는 어디에도 남지 않았고 `cards`에 닿은 문장만 남았다. 앱 역할이 감사를 끄려는 `SET`은 거절됐다.
- 줄의 `shop_app`은 **DB 계정**이다. 앱의 사용자 천 명이 이 계정 하나로 들어오면 이 로그는 그들을 가르지 못한다.

## 쓰이는 자료구조·알고리즘

- **ACL = 객체마다 붙은 (받은 역할, 권한 비트, 준 역할)의 목록** — 권한 검사는 "이 역할이나 이 역할이 속한 역할이 그 비트를 가졌나"를 목록에서 찾는 일이다. 접근 제어 목록과 역할 기반 모델의 자리는 [security/15번](../../security/15-access-control-models/2-summary.md).
- **역할의 소속 = 방향 그래프의 도달 가능성** — 구성원에서 그룹으로 가는 간선을 따라 닿는 역할의 권한을 쓴다. `INHERIT`가 꺼진 간선에서 상속의 사슬이 끊기고, 고리는 만들 수 없다(21.3). [data-structure/08번](../../data-structure/08-graph/2-summary.md).
- **`pg_hba.conf` = 처음 맞는 규칙의 선형 탐색** — 방화벽 규칙과 같은 꼴이라 줄의 차례가 뜻을 바꾼다.
- **SCRAM의 저장값 = 솔트를 넣고 반복한 해시** — 저장값을 훔쳐도 그것만으로는 클라이언트인 척할 수 없게 설계됐다(RFC 5802 1절). [security/08번](../../security/08-password-storage-and-kdf/2-summary.md) · [security/05번](../../security/05-mac-and-hmac/2-summary.md).

## 적용 — 풀어나가는 법

### 1. 역할을 셋으로 나눈다 — 소유자 · 앱 · 읽기 전용

쉬운 예: 건물에는 공사 업체의 열쇠, 입주자의 열쇠, 견학 온 사람의 출입증이 따로 있다. 같은 구조로 DB의 계정을 나눈다.

```sql
-- 슈퍼유저로 한 번
CREATE ROLE migrator  LOGIN PASSWORD '…';      -- 소유자: 배포할 때만 접속한다
CREATE ROLE shop_app  LOGIN PASSWORD '…';      -- 앱: 행을 읽고 쓴다
CREATE ROLE shop_read NOLOGIN;                 -- 읽기 전용 그룹: 사람을 여기에 넣는다
CREATE DATABASE shop OWNER migrator;
REVOKE CONNECT ON DATABASE shop FROM PUBLIC;
GRANT  CONNECT ON DATABASE shop TO shop_app, shop_read;

-- migrator 로
CREATE SCHEMA shop;
GRANT USAGE ON SCHEMA shop TO shop_app, shop_read;
ALTER DEFAULT PRIVILEGES IN SCHEMA shop
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO shop_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA shop GRANT USAGE  ON SEQUENCES TO shop_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA shop GRANT SELECT ON TABLES    TO shop_read;
```

- 기본 권한을 테이블보다 **먼저** 건다. 그러면 이관 스크립트마다 `GRANT`를 적지 않아도 된다. 이미 있는 테이블에는 `GRANT … ON ALL TABLES IN SCHEMA`를 한 번 더 한다.
- 테이블을 만드는 일은 `migrator`로만 한다. 다른 역할이 만든 테이블에는 이 기본 권한이 붙지 않는다(실험).
- 위 설정은 읽기 전용 그룹에 새 테이블의 **모든 열**을 연다. 가릴 열이 있는 테이블은 만들 때 `REVOKE SELECT ON … FROM shop_read`를 하고 `GRANT SELECT (열, …)`로 다시 준다(5절).
- 앱 역할에는 `TRUNCATE` · `REFERENCES` · `TRIGGER`를 주지 않는다. 문서는 뒤의 둘을 줄 때 크게 조심하라고 적는다. 남이 만든 트리거와 외래 키가 다른 역할의 권한으로 함수를 돌리게 되기 때문이다(5.9).

### 2. 권한을 거꾸로 읽는다 — 진단 조회

증상(`permission denied`)에서 시작해 어느 문인지 에러 글로 가른 뒤 아래로 확인한다.

```sql
-- 힘이 큰 역할: 슈퍼유저 · 역할을 만드는 역할 · 행 수준 보안을 건너뛰는 역할
SELECT rolname, rolsuper, rolcreaterole, rolbypassrls FROM pg_roles WHERE rolname !~ '^pg_';
-- 테이블의 소유자(앱 역할이 여기 나오면 안 된다)
SELECT c.relname, pg_get_userbyid(c.relowner) AS owner
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
 WHERE n.nspname = 'shop' AND c.relkind = 'r';
-- 역할마다 테이블에 받은 권한(지금 역할이 주거나 받은 것만 보이므로 관리자로 돌린다. PUBLIC 은 빠진다)
SELECT grantee, table_name, string_agg(privilege_type, ',' ORDER BY privilege_type)
  FROM information_schema.role_table_grants WHERE table_schema = 'shop' GROUP BY 1, 2;
-- 한 역할이 한 객체에 그 일을 할 수 있나(상속하는 소속으로 받은 것까지 계산한다)
SELECT has_table_privilege('shop_app', 'shop.orders', 'TRUNCATE');
```

- `psql`에서는 `\dp`(객체의 ACL) · `\ddp`(기본 권한) · `\du`(역할과 속성) · `\dn+`(스키마)가 같은 것을 보인다. 소속은 `pg_auth_members`에 있다.
- 실험에서 둘째 조회가 슈퍼유저가 만든 `hotfix`의 소유자를 `postgres`로 보였다. 권한이 빠진 테이블은 소유자부터 본다.
- 역할을 없앨 때는 `REASSIGN OWNED BY 옛역할 TO 새역할` → `DROP OWNED BY 옛역할` → `DROP ROLE`의 차례로, 앞의 둘은 데이터베이스마다 돌린다(21.4). 실험에서 권한이 남은 `shop_app`의 `DROP ROLE`은 `role "shop_app" cannot be dropped because some objects depend on it`과 남은 권한 여덟 줄을 보였고 `DROP OWNED BY` 뒤에 지워졌다. `DROP OWNED`는 그 역할이 가진 객체도 지우므로 넘기기가 먼저다.

## 장애 시나리오와 대처

### 1. 앱이 소유자 역할로 접속한다

- **현상**: 행 수준 보안 정책을 걸었는데 운영에서 전체 행이 보인다. 또는 주입된 SQL 한 줄로 테이블이 사라졌다.
- **보이는 형태**: 에러가 없다. 실험에서 정책이 걸린 `orders`를 소유자 `migrator`는 4행, `shop_app`은 0행(설정 뒤 1행)으로 봤다. 앱 역할의 `DROP TABLE`은 `must be owner of table orders`였다.
- **원인**: 소유자는 보통 행 수준 보안을 받지 않고(5.10), 객체를 없앨 권리는 소유자에게서 거둘 수 없다(5.9).
- **대처**
  - 긴급: 앱의 접속 계정을 소유자가 아닌 역할로 바꾼다. 필요한 권한은 진단 조회로 확인해 준다.
  - 근본: 소유자 역할은 배포 때만 쓰고 비밀번호를 앱 설정에 두지 않는다. 배포 뒤 점검에 "앱 역할이 소유한 테이블이 0개"를 넣는다. 정책 쪽의 방어(`FORCE ROW LEVEL SECURITY`)는 [43번](../43-row-level-security/2-summary.md).

### 2. 배포 뒤 새 테이블에서만 permission denied

- **현상**: 새 기능의 API만 500이다. 옛 테이블을 쓰는 API는 멀쩡하다.
- **보이는 형태**: `ERROR: permission denied for table coupons`(SQLSTATE 42501). `\dp`에서 그 테이블의 권한 칸이 비어 있다.
- **원인**: `GRANT … ON ALL TABLES`는 그때 있던 테이블에만 닿는다. 기본 권한을 걸지 않았거나, 걸어 둔 역할이 아닌 다른 역할이 테이블을 만들었다.
- **대처**
  - 긴급: 소유자로 그 테이블에 `GRANT`한다.
  - 근본: `ALTER DEFAULT PRIVILEGES`를 걸고(`\ddp`로 확인), 테이블은 그 역할로만 만든다. 배포 뒤 점검에 "앱 역할의 권한이 없는 테이블"의 조회를 넣는다.
  - 조회는 되는데 `INSERT`만 `permission denied for sequence legacy_id_seq`이면 시퀀스다. 테이블 권한은 시퀀스로 번지지 않고(GRANT 문서) `serial` 열의 기본값 `nextval`은 시퀀스의 `USAGE`나 `UPDATE`가 있어야 한다(5.9). 시퀀스에도 `GRANT`와 기본 권한을 건다.

### 3. 암호화를 켰다고 믿었는데 평문이거나 가짜 서버다

- **현상**: 보안 점검에서 DB 구간의 패킷에 쿼리가 글자로 보인다. 또는 주소가 바뀐 틈에 앱이 다른 서버에 붙어 데이터를 보냈다.
- **보이는 형태**: 에러가 없다. `SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()`가 `f`다(실험의 평문 연결). 실험의 중계기에서 평문 연결은 역할 이름과 쿼리와 결과가 다 읽혔다.
- **원인**: 서버의 `ssl = on`은 강제가 아니다. `host` 줄은 평문도 받고, 클라이언트의 기본값 `prefer`는 암호화가 안 되면 평문으로 붙는다. `require`는 루트 CA 파일이 없으면 인증서를 확인하지 않는다(libpq의 `sslmode` 설명 · 32.19.3).
- **대처**
  - 서버: `host` 줄을 `hostssl`로 바꾼다. 평문은 `no pg_hba.conf entry … no encryption`으로 거절된다.
  - 클라이언트: `sslmode=verify-full`과 CA 인증서(`sslrootcert`)를 준다. 서버만 바꾸면 엿보기는 막아도 가짜 서버는 걸러지지 않는다 — 두 쪽이 한 벌이다. 이름이 다르면 `server certificate for … does not match host name`으로 막힌다.

### 4. 암호화한 열의 평문과 키가 로그에 있다

- **현상**: 열을 암호화해 저장했는데 로그 수집 시스템에서 원래 값이 검색된다.
- **보이는 형태**: 실험의 서버 로그 한 줄에 `pgp_sym_encrypt('원래 값', '키')`가 그대로 있었다. 데이터 파일 · WAL · 덤프에는 없었다.
- **원인**: 서버에서 암호화하면 평문과 키가 문장의 글자로 서버에 온다. 문장 로그는 그 문장을 적는다(19.8).
- **대처**
  - 긴급: 그 키를 바꾸고 로그의 보존 범위에서 해당 줄을 지우거나 접근을 막는다.
  - 근본: 앱에서 암호화해 바이트로 넣는다. 서버에서 해야 하면 그 문장이 문장 로그와 감사 로그에 남지 않게 설정을 가른다. 에러로 끝난 문장이 적히는 길(`log_min_error_statement`)도 함께 본다. 로그에 비밀이 남는 문제 전반은 [security/26번](../../security/26-security-logging-and-audit/2-summary.md).

## 핵심 문장

- 접속은 `pg_hba.conf` → 인증 → `CONNECT` → 스키마의 `USAGE` → 객체의 권한의 차례로 문을 지나고, 에러 글이 막힌 문을 말한다.
- 소유자의 힘(고치기 · 없애기 · 권한 주기)은 권한으로 거둘 수 없다. 그래서 앱은 소유자가 아닌 역할로 접속한다.
- `GRANT … ON ALL TABLES`는 지금 있는 것에만, 기본 권한은 그 역할이 앞으로 만드는 것에만 닿는다. 테이블 권한은 시퀀스로도 열 단위의 거둠으로도 번지지 않는다.
- 선의 암호화는 `sslmode`가 정한다. `require`는 엿보기만 막고, 서버가 진짜인지는 `verify-full`이 확인한다.
- 저장 암호화는 층마다 막는 상대가 다르다. 디스크는 도난을, 열은 파일과 덤프를, 앱에서의 암호화는 서버 관리자를 막고 그만큼 DB가 할 수 있는 일이 준다.
- 감사 로그가 적는 이름은 DB 계정이다. 계정을 나눠야 로그가 주체를 가르고, 슈퍼유저는 그 로그로 묶이지 않는다.

## 관련 주제·근거

- 선행
  - [security/01-security-principles](../../security/01-security-principles/2-summary.md) — 최소 권한 · fail-safe 기본값
  - [02-keys-and-constraints](../02-keys-and-constraints/2-summary.md) — 테이블 · 제약 · 시퀀스를 쓰는 열
- 후속
  - [43-row-level-security](../43-row-level-security/2-summary.md) — 소유자가 아닌 역할을 전제로 한 행 단위 정책
  - [26-schema-migration](../26-schema-migration/2-summary.md) — 소유자 역할로 돌리는 이관
- 연결
  - [security/15-access-control-models](../../security/15-access-control-models/2-summary.md) · [security/08-password-storage-and-kdf](../../security/08-password-storage-and-kdf/2-summary.md) · [security/09-randomness-and-key-management](../../security/09-randomness-and-key-management/2-summary.md)
  - [security/26-security-logging-and-audit](../../security/26-security-logging-and-audit/2-summary.md) · [security/27-pii-classification-masking-retention](../../security/27-pii-classification-masking-retention/2-summary.md) · [reliability/18-logs-traces-audit-roles](../../reliability/18-logs-traces-audit-roles/2-summary.md) · [network/29-tls-handshake](../../network/29-tls-handshake/2-summary.md) · [network/32-mtls-and-cert-operations](../../network/32-mtls-and-cert-operations/2-summary.md)
  - [19-wal-and-logging](../19-wal-and-logging/2-summary.md) · [20-backup-and-pitr](../20-backup-and-pitr/2-summary.md) · [21-connection-pooling](../21-connection-pooling/2-summary.md)
- PostgreSQL 19 문서(2026-12-31에 열어 확인)
  - 21장 Database Roles — 21.1(역할은 클러스터 전체) · 21.2(속성 · 슈퍼유저) · 21.3(소속 · `INHERIT` · `SET`) · 21.4(역할 없애기) · 21.5(미리 만든 역할) <https://www.postgresql.org/docs/19/user-manag.html>
  - 5.9 Privileges — 소유자의 타고난 권리, 권한의 종류와 표 5.1 · 5.2, `PUBLIC`의 기본 권한, `\dp` 읽는 법 <https://www.postgresql.org/docs/19/ddl-priv.html>
  - 5.10 Row Security Policies(소유자와 `BYPASSRLS`) <https://www.postgresql.org/docs/19/ddl-rowsecurity.html> · 5.11 Schemas(5.11.4 · 5.11.6 `public` 스키마) <https://www.postgresql.org/docs/19/ddl-schemas.html>
  - GRANT(Notes: 열 권한 · 시퀀스) <https://www.postgresql.org/docs/19/sql-grant.html> · ALTER DEFAULT PRIVILEGES <https://www.postgresql.org/docs/19/sql-alterdefaultprivileges.html> · CREATE FUNCTION(`SECURITY DEFINER`) <https://www.postgresql.org/docs/19/sql-createfunction.html> · DROP TABLE(없앨 수 있는 역할) <https://www.postgresql.org/docs/19/sql-droptable.html> · `role_table_grants` <https://www.postgresql.org/docs/19/infoschema-role-table-grants.html>
  - 20.1 The pg_hba.conf File <https://www.postgresql.org/docs/19/auth-pg-hba-conf.html> · 20.5 Password Authentication <https://www.postgresql.org/docs/19/auth-password.html> · `pg_authid` <https://www.postgresql.org/docs/19/catalog-pg-authid.html>
  - 18.8 Encryption Options <https://www.postgresql.org/docs/19/encryption-options.html> · 18.9 Secure TCP/IP Connections with SSL <https://www.postgresql.org/docs/19/ssl-tcp.html> · libpq 32.19 SSL Support(표 32.1) <https://www.postgresql.org/docs/19/libpq-ssl.html> · 연결 매개변수 `sslmode` · `require_auth` <https://www.postgresql.org/docs/19/libpq-connect.html>
  - 19.8 Error Reporting and Logging(`log_statement` · `log_connections` · `log_min_error_statement`) <https://www.postgresql.org/docs/19/runtime-config-logging.html> · 19.3(`password_encryption` · `scram_iterations`) <https://www.postgresql.org/docs/19/runtime-config-connection.html> · F.26 pgcrypto(F.26.8.3) <https://www.postgresql.org/docs/19/pgcrypto.html>
  - 릴리스 노트 15.0(`public` 스키마의 `CREATE`를 `PUBLIC`에게서 뺌) <https://www.postgresql.org/docs/release/15.0/> · 19.0(MD5 인증 성공 때의 경고) <https://www.postgresql.org/docs/19/release-19.html>
- 그 밖의 1차 출처(2026-12-31에 열어 확인)
  - pgAudit README(저장소 `pgaudit/pgaudit`의 기본 가지) — Why pgAudit · Settings · Object Audit Logging · Format · Caveats <https://github.com/pgaudit/pgaudit>
  - RFC 5802 "Salted Challenge Response Authentication Mechanism (SCRAM)" 1절 · 2.2절 <https://www.rfc-editor.org/rfc/rfc5802> · RFC 7677(SCRAM-SHA-256) <https://www.rfc-editor.org/rfc/rfc7677>
- 실험(PostgreSQL 19.0 PGDG 꾸러미 `19.0-2.pgdg24.04+1` · pgAudit 19.0 · OpenSSL 3.0.13 · Ubuntu 24.04 x86_64 · 사용자 권한으로 띄운 임시 클러스터 · 유닉스 소켓과 루프백, 2026-12-31. 출력 블록은 원출력에서 줄을 골라 실었다)
  - 권한: 권한 없는 역할이 스키마 → 테이블 → 시퀀스의 차례로 막히는 것, 앱 역할의 `TRUNCATE` · `DROP` · `CREATE` 거절, 기본 권한(설정 전 · 후에 만든 테이블과 다른 역할이 만든 테이블 · `\ddp`), 소유자가 자기 권한을 거둔 뒤 다시 주기, 그룹 역할과 `INHERIT FALSE`, 열 권한과 열 단위 `REVOKE`, 정의자 권한 함수와 `PUBLIC`의 `EXECUTE`, `CONNECT` 거두기, 카탈로그 조회, `DROP ROLE`과 `DROP OWNED`, 행 수준 보안이 걸린 테이블을 소유자와 앱 역할로 조회
  - 접속: `pg_hba.conf` 규칙의 차례, `hostssl`, 저장된 비밀번호의 머리 글자, `sslmode` 다섯 경우, TCP 중계기에 적힌 바이트
  - 저장과 감사: 평문 열과 pgcrypto 열의 값을 데이터 파일 · WAL · `pg_dump` · 서버 로그에서 찾기, `log_statement = 'ddl'`과 pgAudit의 세션 · 객체 감사
  - 경계: 소유 역할의 구성원과 스키마 소유자의 `DROP TABLE`, `GRANT SET ON PARAMETER`를 받은 역할의 감사 설정 바꾸기, 가짜 서버가 받은 비밀번호와 문장, 루트 CA 파일을 준 `require`, 에러로 끝난 문장의 로그, 적용 1의 SQL 전체
  - 돌리지 않은 것: 디스크 · 파일시스템 암호화(관리자 권한이 필요하다), 클라이언트 인증서 인증, 다른 호스트 사이의 실제 중간자, 다른 DB 제품에서의 같은 실험
