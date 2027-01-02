# database/63-embedded-databases — 질문

## 질문

1. (왜) SQLite 문서는 SQLite가 클라이언트/서버 DB와 겨루지 않고 `fopen()`과 겨룬다고 적는다. 직접 만든 파일 형식과 따로 띄운 DB 서버 사이에서 임베디드 DB가 메우는 자리는 무엇인가? DB 엔진이 애플리케이션 프로세스 안에서 돌아서 얻는 것 셋과 잃는 것 둘을 적어라. 서버 프로세스가 없으면 같은 파일을 여는 여러 프로세스의 차례는 무엇으로 정하나? 그리고 이 뜻의 "서버리스"는 클라우드 서비스가 말하는 "서버리스 DB"와 어떻게 다른가?
2. (예측) SQLite의 기본 모드(`journal_mode=DELETE`)인 DB 파일 하나를 연결 셋(A · B · C)이 연다. 테이블 `t`에는 행이 하나 있다. 잠겨 있으면 기다리지 않고 바로 오류를 받게 해 두었다(`busy_timeout = 0`). 아래를 위에서부터 차례로 실행한다.

   ```text
   ①  A   BEGIN;  SELECT count(*) FROM t;      -- 트랜잭션을 연 채 둔다
   ②  B   BEGIN IMMEDIATE;
   ③  C   BEGIN IMMEDIATE;
   ④  B   INSERT INTO t(v) VALUES ('new');
   ⑤  C   SELECT count(*) FROM t;
   ⑥  B   COMMIT;
   ⑦  C   SELECT count(*) FROM t;
   ⑧  A   INSERT INTO t(v) VALUES ('mine');
   ⑨  A   COMMIT;
   ⑩  B   COMMIT;
   ```

   ③ · ⑤ · ⑥ · ⑦ · ⑧ · ⑩은 각각 성공하나 실패하나? 성공하면 무엇이 나오나? 줄마다 그때 A · B가 DB 파일에 어떤 잠금을 잡고 있는지로 까닭을 설명하라. ⑤와 ⑦은 같은 문장인데 결과가 다르다면 그 사이에 무엇이 바뀌었나?
3. (예측) `PRAGMA journal_mode=WAL`로 바꾼 DB 파일 하나를 연결 셋(A · B · C)이 연다. 테이블 `t`에는 행이 하나 있다. 잠겨 있으면 기다리지 않고 바로 오류를 받게 해 두었다(`busy_timeout = 0`). 아래를 위에서부터 차례로 실행한다.

   ```text
   ①  A   BEGIN;  SELECT count(*) FROM t;      -- 트랜잭션을 연 채 둔다
   ②  B   BEGIN IMMEDIATE;
   ③  B   INSERT INTO t(v) VALUES ('new');
   ④  B   COMMIT;
   ⑤  C   SELECT count(*) FROM t;
   ⑥  A   SELECT count(*) FROM t;
   ⑦  A   INSERT INTO t(v) VALUES ('mine');
   ⑧  A   COMMIT;
   ⑨  A   INSERT INTO t(v) VALUES ('mine');
   ```

   ④는 A가 읽기 트랜잭션을 연 채인데 성공하나? ⑤와 ⑥은 각각 몇을 돌려주나? ⑦은 어떻게 되고, 오류라면 그 이름은 무엇이며 SQLite가 여기서 쓰기를 허락하지 않는 까닭은 무엇인가? ⑨는 되나? 이 모드에서 B의 변경은 커밋할 때 어느 파일에 들어가고, A는 페이지를 어디서 읽기에 ⑥의 값을 보나?
4. (왜) 롤백 저널 모드의 SQLite는 DB 파일에 다섯 가지 잠금 상태를 둔다.

   ```text
   UNLOCKED ──▶ SHARED ──▶ RESERVED ──▶ PENDING ──▶ EXCLUSIVE
   ```

   RESERVED와 PENDING은 둘 다 "쓰려는 쪽"의 상태인데, 다른 프로세스가 새로 읽기를 시작할 수 있는지에서 어떻게 갈리나? PENDING이 없이 SHARED · RESERVED · EXCLUSIVE만 있다면 읽는 프로세스가 끊이지 않는 DB에서 쓰는 쪽에게 무슨 일이 생기나? 이 모드에서 커밋이 "됐다"가 되는 순간은 어떤 동작인가? 쓰던 프로세스가 그 전에 죽으면 서버가 없는데 누가, 언제 되돌리나?
5. (예측) WAL 모드의 DB에 한 연결이 500바이트짜리 행을 한 건씩 커밋한다(페이지 4,096바이트 · 자동 체크포인트는 기본값). 읽는 연결이 없을 때 6,000건을 커밋하는 동안 `-wal` 파일의 크기는 이랬다.

   ```text
   after  2000 commits  wal =   4120032 bytes (1000 frames)
   after  4000 commits  wal =   4120032 bytes (1000 frames)
   after  6000 commits  wal =   4120032 bytes (1000 frames)
   ```

   이번에는 다른 연결이 `BEGIN; SELECT count(*) FROM ev;`를 하고 트랜잭션을 닫지 않은 채, 같은 6,000건을 커밋한다. `-wal` 파일의 크기는 어떻게 될 것 같은가? 위에서 크기가 그대로였던 까닭과 이번에 달라지는 까닭을 체크포인트가 하는 일로 설명하라. `PRAGMA wal_checkpoint(PASSIVE)`는 값 셋을 돌려준다. 둘째와 셋째 값은 각각 무엇이고, 6,000건 뒤에 이 둘은 어떤 관계로 나오겠는가? 그때 `PRAGMA wal_checkpoint(TRUNCATE)`는 되나? 이 상태가 오래 가면 디스크 말고 무엇이 나빠지나?
6. (예측) 100바이트짜리 행 1,000건을 SQLite에 넣으면서 디스크에 sync하는 시스템 콜(`fsync` · `fdatasync`)의 호출 수를 셌다. 조합은 넷이다.

   ```text
   (가)  journal_mode=DELETE · synchronous=FULL     한 건마다 커밋(1,000번)
   (나)  journal_mode=WAL    · synchronous=FULL     한 건마다 커밋(1,000번)
   (다)  journal_mode=WAL    · synchronous=NORMAL   한 건마다 커밋(1,000번)
   (라)  journal_mode=DELETE · synchronous=FULL     1,000건을 한 트랜잭션으로
   ```

   넷을 호출 수가 많은 차례로 세우고 대략의 수를 어림하라((가)는 커밋 한 번에 몇 번쯤일까 — 저널 모드가 커밋할 때 sync해야 하는 것을 꼽아 보라). (가)가 13.5초쯤 걸렸다면 (라)는 얼마쯤이겠는가? (다)는 무엇을 내주고 그 수를 얻었나 — 애플리케이션 프로세스만 죽는 경우와 전원이 나가는 경우를 나눠 답하라.
7. (예측) 재고 4,000개를 스레드 8개가 500번씩 가져간다. 스레드마다 연결이 하나이고, 연결은 WAL 모드에 `busy_timeout`이 5초다. 가져가는 함수는 이렇다.

   ```python
   def take_one(conn, item_id, begin):
       conn.execute(begin)
       try:
           (qty,) = conn.execute("SELECT qty FROM stock WHERE id = ?", (item_id,)).fetchone()
           if qty <= 0:
               conn.execute("ROLLBACK")
               return False
           conn.execute("UPDATE stock SET qty = ? WHERE id = ?", (qty - 1, item_id))
           conn.execute("COMMIT")
           return True
       except BaseException:
           if conn.in_transaction:
               conn.execute("ROLLBACK")
           raise
   ```

   `begin`을 `"BEGIN"`으로 준 실행과 `"BEGIN IMMEDIATE"`로 준 실행에서, 4,000번의 호출 가운데 몇 번쯤이 성공하고 끝난 뒤의 재고는 어떻게 될 것 같은가? 실패하는 호출이 있다면 5초를 기다린 뒤에 실패하나? 어느 쪽에서든 "두 스레드가 같은 수를 읽고 각자 1을 줄여 써서 한 개가 사라지는" 일이 생기나? 그렇게 되는 까닭을 두 여는 법이 잠금을 잡는 때로 설명하라.
8. (장애 진단) 한 대짜리 서비스가 SQLite를 WAL 모드로 쓴다. 밤마다 `cp app.db /backup/app.db`로 백업한다. 복원 연습을 했더니 이렇다.

   ```text
   돌고 있는 DB         :  주문 300행    파일 = app.db 8,192바이트 · app.db-wal 1,248,392바이트 · app.db-shm 32,768바이트
   복원한 /backup/app.db :  주문   0행    PRAGMA integrity_check -> ok
   ```

   300행은 어디에 있었나? 오류도 없고 `integrity_check`도 `ok`인데 행이 없는 까닭은 무엇인가? `app.db-wal`까지 함께 복사하면 언제는 맞고 언제는 틀리나? SQLite 문서가 드는, 돌고 있는 DB를 안전하게 복사하는 길을 둘 이상 적어라. 이 백업 절차에 무엇을 더했어야 이 일을 사고 전에 알았겠는가?
9. (경계) 세 팀이 SQLite를 쓰려 한다. 각각 충분한가, 서버 DB로 가야 하나? SQLite 문서의 점검표가 묻는 세 가지 가운데 어느 것에 걸리는지(또는 걸리지 않는지)로 답하라.

   ```text
   (가)  사내 관리 도구. 웹 서버 한 대가 같은 기계의 디스크에 DB 파일을 둔다. 사용자는 브라우저로 접속한다. 쓰기는 분에 몇 건.
   (나)  웹 서버를 두 대로 늘린다. 두 서버가 네트워크 파일 시스템의 DB 파일 하나를 함께 연다.
   (다)  수집 서버 한 대. 스레드 수십 개가 쉬지 않고 저마다 긴 트랜잭션으로 쓴다. 쓰기를 줄 세우면 요청이 밀린다.
   ```

   (가)에서 "사용자가 네트워크 건너에 있다"는 것이 걸림돌이 아닌 까닭은 무엇인가? (나)는 WAL 모드와 롤백 저널 모드에서 각각 무엇이 문제인가? (다)에서 WAL 모드로 바꾸면 풀리는 것과 풀리지 않는 것은 무엇인가?
10. (연결) PostgreSQL의 WAL과 SQLite의 WAL 모드는 둘 다 "변경을 DB 파일에 바로 쓰지 않고 따로 된 로그에 먼저 덧붙인다". 로그에 들어가는 것이 무엇인지에서 둘은 어떻게 다른가? SQLite에서 읽는 쪽이 "한 시점의 DB"를 보는 방법은 무엇이고, 그 방법 때문에 프로세스들이 함께 봐야 하는 것은 무엇이며, 그것이 "같은 기계여야 한다"는 제약으로 이어지는 까닭은 무엇인가? 오래 열어 둔 읽기 트랜잭션은 SQLite의 WAL 모드에서 무엇을 막고, 그것은 서버 DB의 MVCC에서 긴 트랜잭션이 일으키는 문제와 어떤 점에서 같은 꼴인가?
