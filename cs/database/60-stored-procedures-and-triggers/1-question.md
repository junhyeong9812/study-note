# database/60-stored-procedures-and-triggers — 질문

## 질문

1. (왜) 같은 이체를 두 가지 방법으로 PostgreSQL에 보내 한 건의 평균 지연을 쟀다. (가)는 앱이 문장 여섯 개를 차례로 보내고, (나)는 같은 일을 하는 프로시저를 한 번 부른다.

   ```text
   (가)  BEGIN; → SELECT … FOR UPDATE; → UPDATE …; → UPDATE …; → INSERT …; → END;
   (나)  CALL transfer(:a, :b, 10);

   조건                                          (가)                 (나)
   같은 기기 · 커밋마다 디스크 flush              2.99 ~ 3.31 ms       2.86 ~ 2.89 ms
   같은 기기 · 커밋의 flush 를 기다리지 않음       0.162 ~ 0.165 ms     0.049 ~ 0.052 ms
   왕복을 늦추는 중계기를 사이에 둠 · 커밋 flush   18.6 ~ 19.2 ms       5.39 ~ 5.70 ms
   ```

   첫째 줄에서는 둘이 거의 같고 셋째 줄에서는 세 배 넘게 벌어지는 까닭을 "한 건의 지연을 이루는 것"으로 나눠 설명하라. 프로시저로 옮겨서 얻는 것이 큰 경우와 거의 없는 경우를 하나씩 들어라. PostgreSQL 문서가 드는 "서버 안에 로직을 둘 때 줄어드는 것" 셋은 무엇인가?
2. (예측) PostgreSQL 19에서 `item`에 세 행(id 1 · 2 · 3)이 있고 트리거 넷을 아래처럼 붙였다.

   ```sql
   CREATE FUNCTION trace() RETURNS trigger LANGUAGE plpgsql AS $$
   BEGIN
     RAISE NOTICE '% (id=%)', TG_NAME,
       CASE WHEN TG_LEVEL = 'ROW' THEN NEW.id::text ELSE '-' END;
     RETURN NEW;
   END;
   $$;
   CREATE TRIGGER t1 BEFORE UPDATE ON item FOR EACH STATEMENT EXECUTE FUNCTION trace();
   CREATE TRIGGER t2 BEFORE UPDATE ON item FOR EACH ROW       EXECUTE FUNCTION trace();
   CREATE TRIGGER t3 AFTER  UPDATE ON item FOR EACH ROW       EXECUTE FUNCTION trace();
   CREATE TRIGGER t4 AFTER  UPDATE ON item FOR EACH STATEMENT EXECUTE FUNCTION trace();

   UPDATE item SET price = price + 1 WHERE id <= 2;     -- (가)
   UPDATE item SET price = price + 1 WHERE id = 999;    -- (나)
   ```

   (가)에서 찍히는 `NOTICE` 줄을 차례대로 적어라(트리거 이름과 id). `t2`와 `t3`은 행마다 번갈아 실행되나? (나)에서는 어느 트리거가 실행되나? `FOR EACH …`를 적지 않고 만든 트리거는 어느 쪽으로 만들어지나?
3. (예측) `member`는 빈 테이블이다. 아래 트리거를 붙이고, 함수의 `-- (끝)` 줄만 세 가지로 바꿔 가며 같은 `INSERT`를 한 번씩 보낸다.

   ```sql
   CREATE TABLE member (id int PRIMARY KEY, email text NOT NULL, updated_at timestamptz);
   CREATE FUNCTION touch() RETURNS trigger LANGUAGE plpgsql AS $$
   BEGIN
     NEW.updated_at := now();
     -- (끝)
   END;
   $$;
   CREATE TRIGGER member_touch BEFORE INSERT OR UPDATE ON member
     FOR EACH ROW EXECUTE FUNCTION touch();

   INSERT INTO member (id, email) VALUES (1, 'kim@example.com');
   ```

   `-- (끝)` 자리가 (가) `RETURN NEW;` (나) `RETURN NULL;` (다) 아무것도 없음일 때 `INSERT`의 결과를 각각 말하라. 셋 가운데 운영에서 가장 늦게 발견될 것은 어느 것이고 왜인가? 같은 함수를 `AFTER INSERT` 행 트리거에 붙였다면 (나)의 결과는 어떻게 달라지나? 행을 거절하려는 뜻이었다면 어떻게 써야 하나?
4. (예측) `product`의 가격이 바뀌면 `price_audit`에 한 줄을 넣는 트리거가 있다. `price_audit`은 비어 있고 `product`에는 (1, 100) · (2, 200) 두 행이 있다.

   ```sql
   CREATE TABLE product (id int PRIMARY KEY, price int NOT NULL CHECK (price > 0));
   CREATE FUNCTION audit_price() RETURNS trigger LANGUAGE plpgsql AS $$
   BEGIN
     INSERT INTO price_audit (product_id, old_price, new_price)
     VALUES (OLD.id, OLD.price, NEW.price);
     RETURN NULL;
   END;
   $$;
   CREATE TRIGGER product_audit AFTER UPDATE OF price ON product
     FOR EACH ROW WHEN (OLD.price IS DISTINCT FROM NEW.price)
     EXECUTE FUNCTION audit_price();

   UPDATE product SET price = 110 WHERE id = 1;            -- (가)
   UPDATE product SET price = price WHERE id = 2;          -- (나)
   BEGIN;
   UPDATE product SET price = 120 WHERE id = 1;            -- (다)
   ROLLBACK;
   ALTER TABLE price_audit ADD CONSTRAINT no_big CHECK (new_price < 1000);
   UPDATE product SET price = 5000 WHERE id = 1;           -- (라)
   ```

   (가) ~ (라)가 끝난 뒤 `price_audit`의 행 수와 1번 상품의 가격을 말하라. (나)에서 `WHEN` 절이 없었다면 어떻게 되나? (라)의 에러 글에서 "이 실패가 트리거에서 났다"는 것을 알려 주는 부분은 무엇인가? 이 결과들이 보여 주는 트리거의 값 하나와 비용 하나를 말하라.
5. (경계) `job`에 id 1 ~ 10의 행이 있고 모두 `done = false`다. 아래 프로시저를 만들었다.

   ```sql
   CREATE PROCEDURE mark_done(batch int) LANGUAGE plpgsql AS $$
   DECLARE
     n int := 0;
     r record;
   BEGIN
     FOR r IN SELECT id FROM job WHERE NOT done ORDER BY id LOOP
       IF r.id = 8 THEN
         RAISE EXCEPTION 'job % is broken', r.id;
       END IF;
       UPDATE job SET done = true WHERE id = r.id;
       n := n + 1;
       IF n % batch = 0 THEN
         COMMIT;
       END IF;
     END LOOP;
   END;
   $$;

   CALL mark_done(3);                    -- (가) 자동 커밋 상태에서
   BEGIN; CALL mark_done(3); ROLLBACK;   -- (나) 모든 행을 false 로 되돌린 뒤에
   ```

   (가)가 오류로 끝난 뒤 `done = true`인 행은 몇 개인가? 왜 그 수인가? (나)는 어떻게 되나? 같은 `COMMIT`을 함수 안에 쓰거나 `SECURITY DEFINER` 프로시저 안에 쓰면 어떻게 되나? 이런 프로시저를 쓸 때 호출하는 쪽과 프로시저를 쓰는 쪽이 각각 지킬 것을 하나씩 말하라.
6. (왜) 재고 테이블 `stock`(20만 행)의 수량이 바뀔 때마다 감사 테이블에 옛 값과 새 값을 남기려 한다. 두 가지 설계가 있다.

   ```sql
   -- 설계 1
   CREATE TRIGGER stock_audit_r AFTER UPDATE ON stock
     FOR EACH ROW EXECUTE FUNCTION stock_audit_row();     -- 함수 안: INSERT … VALUES (OLD.id, OLD.qty, NEW.qty)

   -- 설계 2
   CREATE TRIGGER stock_audit_s AFTER UPDATE ON stock
     REFERENCING OLD TABLE AS old_rows NEW TABLE AS new_rows
     FOR EACH STATEMENT EXECUTE FUNCTION stock_audit_stmt();   -- 함수 안: INSERT … SELECT … FROM old_rows JOIN new_rows USING (id)
   ```

   `UPDATE stock SET qty = qty + 1`(전체 행) 한 번에 두 설계의 함수는 각각 몇 번 불리나? `old_rows` · `new_rows`는 무엇인가? 감사를 `BEFORE`가 아니라 `AFTER` 트리거로 하는 까닭은 무엇인가? 20만 행 가운데 실제로 값이 달라지는 행이 몇 개뿐인 문장이 잦다면 설계 1에 무엇을 더하면 되고, 그것이 왜 비용을 줄이나? 이 문장이 느릴 때 트리거가 쓴 시간을 어디서 보나?
7. (장애 진단) 게시판의 댓글 등록이 인기 글에서만 느리고 가끔 실패한다. 앱 코드는 `INSERT` 한 줄이고 한 요청의 트랜잭션은 그 뒤에 다른 일을 더 한다. 실패한 요청의 에러는 아래와 같다.

   ```text
   INSERT INTO comment (thread_id, body) VALUES (1, '…');
   ERROR:  canceling statement due to lock timeout
   CONTEXT:  waiting for ShareLock on transaction 654464
   while updating tuple (0,1) in relation "thread"
   SQL statement "UPDATE thread SET comment_count = comment_count + 1 WHERE id = NEW.thread_id"
   PL/pgSQL function bump_count() line 3 at SQL statement
   ```

   앱이 보낸 것은 `comment`의 `INSERT`인데 에러는 왜 `thread`를 말하나? 에러 글의 어느 줄이 그것을 알려 주나? 인기 글에서만 느린 까닭과, 이 대기가 "그 뒤에 다른 일을 더 하는" 트랜잭션에서 더 길어지는 까닭을 말하라. 한 트랜잭션이 두 글에 댓글을 넣는 일이 있다면 어떤 실패가 더 생길 수 있나? 당장 할 일과 구조로 고치는 길을 적어라.
8. (경계) `post`에 행이 바뀔 때마다 `post_log`에 한 줄을 적는 트리거가 있다. 두 테이블 모두 비어 있다. 아래를 위에서부터 실행한다(`--` 뒤는 실행하는 역할이다).

   ```sql
   CREATE TRIGGER post_log_t AFTER INSERT OR UPDATE OR DELETE ON post
     FOR EACH ROW EXECUTE FUNCTION log_post();      -- 함수: post_log 에 (TG_OP, id) 한 줄

   INSERT INTO post VALUES (1, 'a'), (2, 'b');                     -- (가) 소유자
   COPY post FROM stdin;        -- 두 행(id 3 · 4)을 넣는다         -- (나) 소유자
   DELETE FROM post WHERE id = 4;                                  -- (다) 소유자
   TRUNCATE post;                                                  -- (라) 소유자
   SET session_replication_role = replica;                         --      슈퍼유저
   INSERT INTO post VALUES (10, 'x');                              -- (마) 슈퍼유저
   RESET session_replication_role;
   ALTER TABLE post DISABLE TRIGGER post_log_t;                    --      소유자
   INSERT INTO post VALUES (11, 'y');                              -- (바) 소유자
   ```

   (가) ~ (바)가 각각 `post_log`에 몇 줄을 더하는지 말하라. 끝난 뒤 `post`와 `post_log`의 행 수는? `session_replication_role`의 이 동작은 어떤 기능을 위해 있고, 그 기능에서 트리거를 기본으로 실행하지 않는 까닭은 무엇인가? 권한을 받은 것이 `SELECT` · `INSERT` · `UPDATE` · `DELETE`뿐인 앱 역할이 (마)와 (바) 앞의 설정 두 줄을 실행하면 어떻게 되나?
9. (장애 진단) 이관 배포에서 `coupon.percent` 열의 이름을 `pct`로 바꿨다. 배포는 성공했고 앱의 SQL은 모두 새 이름으로 고쳤다. 사흘 뒤 특정 쿠폰을 쓴 주문만 아래 에러로 실패하기 시작했다.

   ```text
   ERROR:  column "percent" does not exist
   QUERY:  SELECT percent                FROM coupon WHERE code = p_code
   CONTEXT:  PL/pgSQL function discount(text,integer) line 5 at SQL statement
   ```

   옛 이름을 쓰는 것은 누구인가? `ALTER TABLE … RENAME COLUMN`은 왜 막히지 않았나? 함수가 잘못된 SQL을 품고 있어도 만들어지고, 한동안 멀쩡할 수 있는 까닭은 무엇인가? 같은 종류의 실패가 "그 테이블을 건드리지도 않는 문장"에서 나는 경우를 하나 들어라. 당장 할 일과, 다음 이관에서 이 일을 미리 찾는 방법을 적어라.
10. (연결) 주문 서비스에 요구사항 넷이 있다. 주문 테이블에 쓰는 프로그램은 웹 앱 · 정산 배치 · 운영자 콘솔 셋이다.

    ```text
    (가) 주문 금액은 0보다 커야 한다
    (나) 주문의 상태가 바뀌면 누가 언제 바꿨는지 이력 테이블에 남아야 한다. 어느 프로그램이 바꾸든 빠지면 안 된다
    (다) 결제 승인 한 건은 조회 둘과 갱신 셋으로 이뤄지고, 앱과 DB 는 서로 다른 가용 영역에 있다
    (라) 주문이 확정되면 고객에게 메일을 보낸다
    ```

    각각을 선언 제약 · 트리거 · 프로시저 · 앱 코드 가운데 어디에 두겠는가? 까닭을 "빠뜨릴 수 없음" · "왕복" · "같은 트랜잭션" · "되돌릴 수 있음"의 낱말로 설명하라. (나)를 고른 자리에 두면 치르는 것 둘과, (다)를 고른 자리에 두면 치르는 것 둘을 말하라. (라)를 (나)와 같은 자리에 두면 안 되는 까닭은 무엇이고 대신 어떻게 하나?
