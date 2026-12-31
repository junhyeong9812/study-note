# database/61-database-roles-privileges-and-encryption — 질문

## 질문

1. (왜) 앱이 테이블을 만든 계정 `migrator`로 PostgreSQL에 접속한다. 주입된 SQL로 테이블이 지워질까 걱정되어 관리자가 아래를 실행했다.

   ```sql
   REVOKE ALL ON shop.orders FROM migrator;
   ```

   이 뒤에 `migrator`가 `SELECT`를 하면 어떻게 되나? `DROP TABLE shop.orders`는 막히나? 그렇게 되는 까닭을 "객체를 만든 역할이 갖는 두 가지 힘"으로 설명하라. 테이블이 지워지는 일을 막으려면 무엇을 바꿔야 하나? 이 테이블에 행 수준 보안 정책을 걸어 두었다면 이 계정으로 접속한 앱에는 무슨 일이 생기나?
2. (예측) PostgreSQL 19에서 `migrator`가 데이터베이스의 소유자이고 스키마 `shop`과 두 테이블을 만들었다. `shop_app`은 방금 만든, 아무것도 받지 않은 로그인 역할이다. 아래를 위에서부터 실행한다(`--` 뒤는 그 줄을 실행하는 역할이다).

   ```sql
   -- migrator 가 미리 만든 것
   CREATE TABLE shop.orders (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                             customer text NOT NULL, amount int NOT NULL);
   CREATE TABLE shop.legacy (id serial PRIMARY KEY, note text);

   SELECT count(*) FROM shop.orders;                                -- (가) shop_app
   GRANT USAGE ON SCHEMA shop TO shop_app;                          -- migrator
   SELECT count(*) FROM shop.orders;                                -- (나) shop_app
   GRANT SELECT, INSERT, UPDATE, DELETE
     ON ALL TABLES IN SCHEMA shop TO shop_app;                      -- migrator
   INSERT INTO shop.orders (customer, amount) VALUES ('choi', 400); -- (다) shop_app
   INSERT INTO shop.legacy (note) VALUES ('first');                 -- (라) shop_app
   TRUNCATE shop.orders;                                            -- (마) shop_app
   DROP TABLE shop.orders;                                          -- (바) shop_app
   CREATE TABLE public.scratch (x int);                             -- (사) shop_app
   ```

   (가) ~ (사)가 각각 성공하는지, 실패하면 에러 글이 어떤 종류의 객체(스키마 · 테이블 · 시퀀스)를 가리키거나 무엇을 요구하는지 말하라. (라)를 되게 하려면 무엇을 더 주어야 하나? (마)와 (바)는 둘 다 실패한다면 실패의 성격이 어떻게 다른가?
3. (예측) `migrator`가 스키마 `shop`의 소유자이고 `shop_app`은 스키마의 `USAGE`만 받았다. 아래를 위에서부터 실행한다.

   ```sql
   CREATE TABLE shop.coupons (code text PRIMARY KEY);                    -- migrator
   ALTER DEFAULT PRIVILEGES IN SCHEMA shop
     GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO shop_app;         -- migrator
   CREATE TABLE shop.refunds (id bigint PRIMARY KEY, order_id bigint);   -- migrator
   CREATE TABLE shop.hotfix (id int);                                    -- postgres(슈퍼유저)

   SELECT count(*) FROM shop.coupons;                                    -- (가) shop_app
   SELECT count(*) FROM shop.refunds;                                    -- (나) shop_app
   SELECT count(*) FROM shop.hotfix;                                     -- (다) shop_app
   ```

   (가) · (나) · (다) 가운데 성공하는 것은 어느 것인가? 셋의 결과가 갈리는 까닭을 이 설정이 "무엇에, 누구에게" 붙는지로 설명하라. 실패하는 것을 지금 되게 하는 문장과, 앞으로 같은 일이 생기지 않게 하는 운영 규칙을 하나씩 적어라.
4. (경계) 분석용 그룹 역할 `shop_read`에 주문 테이블의 일부 열만 보이게 하려 한다. `analyst`는 `shop_read`의 권한을 상속하는 구성원이다.

   ```sql
   -- shop.orders (id, customer, amount)
   GRANT SELECT (id, amount) ON shop.orders TO shop_read;

   SELECT id, amount FROM shop.orders ORDER BY id;                  -- (가) analyst
   SELECT sum(amount) FROM shop.orders WHERE customer = 'kim';      -- (나) analyst
   ```

   (가)와 (나)는 각각 되나? (나)의 결과에는 `customer`의 값이 나오지 않는데도 그렇게 되는 까닭은 무엇인가? 다른 관리자는 반대의 차례로 했다.

   ```sql
   GRANT  SELECT            ON shop.orders TO shop_read;
   REVOKE SELECT (customer) ON shop.orders FROM shop_read;
   ```

   이 뒤에 `analyst`의 `SELECT customer FROM shop.orders`는 어떻게 되나? 왜 그런가? 테이블은 읽지 못하게 둔 채 "주문 금액의 합"만 알려 주고 싶다면 어떤 기능을 쓰고, 그것을 만들 때 챙길 것 둘은 무엇인가?
5. (왜) 읽기 전용 권한을 가진 그룹 역할을 만들고 사람을 두 가지 방법으로 넣었다.

   ```sql
   CREATE ROLE shop_read NOLOGIN;
   GRANT shop_read TO analyst;
   GRANT shop_read TO intern WITH INHERIT FALSE;
   ```

   접속한 직후 `shop_read`가 읽을 수 있는 테이블을 `analyst`와 `intern`은 각각 읽을 수 있나? 못 읽는 쪽은 무엇을 해야 읽게 되고, 그 상태에서 테이블을 만들면 소유자는 누구인가? `shop_read`에 `CREATEDB` 속성을 주면 `analyst`는 접속하자마자 데이터베이스를 만들 수 있나? 권한을 사람마다 직접 주지 않고 그룹 역할에 주는 까닭은 무엇인가? 사람이 떠나 그 역할을 지우려 할 때 `DROP ROLE`이 거절되는 경우와 그때의 차례를 말하라.
6. (장애 진단) 운영 서버의 `pg_hba.conf`가 아래와 같다. 서버는 `ssl = on`이고 세 역할의 비밀번호는 맞게 입력한다.

   ```text
   # 종류     DB     역할                  주소              방법
   local      all    all                                     scram-sha-256
   host       all    all                   198.51.100.0/24   scram-sha-256
   host       all    analyst               198.51.100.0/24   reject
   hostssl    shop   shop_app,+shop_read   203.0.113.0/24    scram-sha-256
   ```

   (가) 관리자는 셋째 줄로 `analyst`의 접속을 막았다고 믿는다. `analyst`가 198.51.100.0/24의 한 주소에서 접속하면 어떻게 되나? 왜 그런가? 어떻게 고치나? (나) `shop_app`이 203.0.113.0/24의 한 주소에서 암호화 없이 접속하면 어떻게 되고, 에러 글은 무엇이 없다고 말하나? (다) `shop_read`의 구성원인 `analyst`가 203.0.113.0/24에서 TLS로 데이터베이스 `shop`에 접속하면? 같은 조건으로 데이터베이스 `postgres`에 접속하면? (라) 파일을 고쳐 저장했는데도 동작이 그대로라면 무엇을 빠뜨렸나?
7. (경계) 클라이언트와 PostgreSQL 서버 사이의 장비가 지나가는 바이트를 전부 적는다. 서버의 인증은 `scram-sha-256`이고, 클라이언트는 아래 조회를 `sslmode`만 바꿔 가며 보낸다.

   ```sql
   SELECT customer, amount FROM shop.orders WHERE customer = 'park';
   ```

   `sslmode=disable`일 때 적힌 바이트에서 글자로 읽히는 것과 읽히지 않는 것을 역할 이름 · 조회문 · 결과 · 비밀번호로 나눠 말하라. `sslmode=require`이면 어떻게 달라지나? 주소 조작으로 클라이언트가 공격자의 서버에 붙게 됐을 때 `require`와 `verify-full`은 각각 어떻게 되나(`require`로 붙는 클라이언트에는 루트 CA 파일이 없다)? 서버에 `ssl = on`만 켜 두면 평문 접속이 없어지나? 없애려면 서버와 클라이언트에서 각각 무엇을 하나?
8. (연결) 카드 번호 열을 지키려고 세 가지 방법을 견준다. (1) 서버의 디스크를 통째로 암호화한다 (2) 그 열을 DB 서버의 함수로 암호화해 넣는다 (3) 앱에서 암호화한 바이트를 넣는다. 아래 네 경우에 카드 번호가 지켜지는지를 방법마다 말하라.

   ```text
   (가) 꺼진 서버의 디스크를 도둑맞았다
   (나) 공격자가 pg_dump 로 만든 백업 파일 하나를 손에 넣었다
   (다) 공격자가 켜져 있는 DB 서버에 관리자 권한으로 들어왔다
   (라) 읽기 전용 DB 계정의 비밀번호가 새서 그 계정으로 SELECT 를 한다
   ```

   (3)이 가장 많이 막는다면 왜 늘 (3)을 쓰지 않나? (라)에 암호화보다 먼저 쓸 수단은 무엇인가?
9. (장애 진단) 주민번호 열을 아래처럼 넣도록 바꾼 뒤 데이터 파일과 백업 파일에서는 원래 값이 검색되지 않는 것을 확인했다. 한 달 뒤 로그 수집 시스템에서 주민번호가 검색됐다.

   ```sql
   INSERT INTO shop.members (id, rrn)
   VALUES (1, pgp_sym_encrypt('900101-1234567', 'k-2026-prod'));
   ```

   원래 값은 어느 설정 때문에 어디에 남았나? 주민번호 말고 함께 샌 것은 무엇이고 그것이 왜 더 큰 문제인가? 이 방식에서 평문이 놓이는 자리를 선 · 서버의 메모리 · 디스크로 나눠 말하라. 당장 할 일과, 같은 일이 생기지 않게 하는 구조를 적어라.
10. (연결) 감사 담당자가 "지난달에 누가 `important`라는 테이블을 만들었나"와 "누가 카드 테이블을 읽었나"를 묻는다. 서버에는 `log_statement = 'ddl'`만 켜져 있었고, 테이블은 아래 문장으로 만들어졌다.

   ```sql
   DO $$ BEGIN EXECUTE 'CREATE TABLE shop.imp' || 'ortant (id int)'; END $$;
   ```

   두 물음에 이 로그로 답할 수 있나? 못 한다면 각각 왜인가? pgAudit을 썼다면 두 물음에 어떤 줄이 남고, 카드 테이블만 골라 남기려면 무엇을 쓰나? 그렇게 남긴 줄에서 "누가"는 무엇의 이름인가? 앱의 사용자 천 명이 DB 계정 하나로 들어온다면 무엇이 모자란가? 이 로그를 믿을 수 없게 만드는 계정은 어떤 계정이고, 이 로그와 트랜잭션의 관계에서 조심할 점은 무엇인가?
