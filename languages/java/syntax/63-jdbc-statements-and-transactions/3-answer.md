# java/syntax/63 — JDBC 문장과 트랜잭션: 연결·`PreparedStatement`·`ResultSet`·자동 커밋과 `rollback` — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. jar 가 있으면 첫 URL 만 연결되고 `autoCommit=true`, jar 가 없으면 둘 다 `08001 No suitable driver` — 드라이버는 클래스패스에서 찾는다

**출력**

```text
(ㄱ) java -cp h2-2.6.260.jar Main.java
jdbc:h2:mem:shop -> 연결됨, autoCommit=true
jdbc:acme://db.example/shop -> 08001 No suitable driver found for jdbc:acme://db.example/shop

(ㄴ) java Main.java
jdbc:h2:mem:shop -> 08001 No suitable driver found for jdbc:h2:mem:shop
jdbc:acme://db.example/shop -> 08001 No suitable driver found for jdbc:acme://db.example/shop
```

**왜 그런가**

- ★ **새 연결은 자동 커밋이다.** 아무것도 바꾸지 않은 연결의 `getAutoCommit()` 은 `true` 다.
- ★ **`DriverManager` 가 클래스패스의 jar 에서 드라이버를 찾아 올린다.** 초기화할 때 서비스 제공자 방식으로 `java.sql.Driver` 의 구현을 찾는다. jar 안의 `META-INF/services/java.sql.Driver` 에 적힌 `org.h2.Driver` 가 그렇게 등록된다. 그래서 소스에 드라이버의 이름이 없어도 된다.
- **`getConnection` 은 등록된 드라이버 가운데 그 URL 을 받는 것을 고른다.** `jdbc:` 다음 조각이 `h2` 인 URL 은 H2 가 받았고, `acme` 를 받는 드라이버는 없었다.
- ★ **(ㄴ)은 `ClassNotFoundException` 이 아니라 `SQLException` 이다.** 소스가 드라이버의 클래스를 이름으로 부르지 않으니 「클래스를 못 찾았다」가 날 자리가 없다. 등록된 드라이버가 하나도 없어서 어떤 URL 이든 받아 줄 것이 없었다.
- **메시지로는 가를 수 없다.** (ㄴ)의 두 줄은 URL 만 다르고 꼴이 같다. 「jar 가 클래스패스에 있는가」와 「URL 의 앞 조각이 맞는가」를 따로 확인해야 한다.

### 2. `a=3 b=2 c=0 d=true e=false`, `f` 는 `SQLException`, `g=600` — 맞는 행이 없는 `UPDATE` 는 0 을 돌려줄 뿐이다

**출력**

```text
a=3 b=2 c=0 d=true e=false
f: SQLException
g=600
```

**왜 그런가**

- ★ **`executeUpdate` 는 바뀐 행 수를 돌려준다.** 셋을 넣어 `a=3`, 값이 1000 보다 작은 `pen`(500)과 `cap`(800) 둘이 바뀌어 `b=2` 다.
- ★ **`c=0` 이고 예외는 없다.** id 가 99 인 행이 없어서 바뀐 행이 0 이다. SQL 로는 잘못된 것이 없는 문장이다.
- **`execute` 의 `boolean` 은 첫 결과의 종류다.** `SELECT` 는 `ResultSet` 이라 `d=true`, `DELETE` 는 바뀐 행 수라 `e=false` 다. `e` 는 실패를 뜻하지 않는다 — 행 하나가 지워졌다.
- ★ **`f` 는 `SQLException` 이다.** `executeQuery` 는 `ResultSet` 하나를 돌려주기로 한 메서드인데 `UPDATE` 는 `ResultSet` 을 만들지 않는다. 문서가 이 경우를 던지는 조건으로 적는다.
- **`g=600` 이다.** `b` 에서 100 이 올라 600 이 된 뒤, `f` 의 `UPDATE` 는 이 드라이버에서 적용되지 않았다(이 드라이버의 관찰).
- **없는 상품을 알아채려면 `c` 를 본다.** 반환값이 0 이면 코드가 「그런 상품이 없다」로 다뤄야 한다. 예외를 기다리면 영영 오지 않는다.

### 3. `lee` 는 둘 다 1행, `o'brien` 은 이어 붙임만 `SQLException`, 셋째 입력은 3행 대 0행 — 자리표의 값은 값으로만 읽힌다

**출력**

```text
lee | 이어 붙임: 1행 | 자리표: 1행
o'brien | 이어 붙임: SQLException | 자리표: 1행
x' OR '1'='1 | 이어 붙임: 3행 | 자리표: 0행
(가) SQLException
(나) 1행
(다) 2행
```

**왜 그런가**

- ★ **이어 붙인 셋째 문장은 `SELECT id FROM member WHERE name = 'x' OR '1'='1'` 이다.** 입력의 따옴표가 문자열을 닫고 뒤쪽이 조건이 됐다. `'1'='1'` 이 늘 참이라 세 행이 모두 나온다.
- **`o'brien` 은 이어 붙이면 `… name = 'o'brien'` 이 되어 문법 오류다.** 정상 입력이 실패한다.
- ★ **자리표 쪽은 입력 전체가 이름 하나다.** `x' OR '1'='1` 이라는 이름의 회원이 없어서 0행이고, `o'brien` 은 그 이름의 한 행을 찾는다.
- **(가)는 `SQLException` 이다.** 자리표가 둘인데 첫째만 채웠다. 채우지 않은 자리가 있으면 실행에서 던진다.
- **(나)는 id 가 1 보다 크고 이름이 `lee` 가 아닌 행 — `o'brien` 하나다.**
- ★ **(다)는 2행이다.** 첫째 자리만 0 으로 다시 넣었고 둘째 자리에는 앞에서 넣은 `lee` 가 그대로 쓰였다. id 가 0 보다 크고 `lee` 가 아닌 `kim` 과 `o'brien` 이다. 넣은 값은 다음 실행에도 남는다.
- **테이블 이름은 자리표로 넣지 못한다.** 자리표는 값의 자리에만 온다. 바깥에서 받은 이름은 코드에 적어 둔 허용 목록과 견줘 목록에 있는 것만 문장에 넣는다.

### 4. `sum=500 free=2`, `boxed=null prim=0 wasNull=true`, (다)는 `SQLException`, (라) `false`, (마) `true` 와 0 — `getInt` 는 `NULL` 을 0 으로 돌려준다

**출력**

```text
(가) sum=500 free=2
(나) boxed=null prim=0 wasNull=true
(다) SQLException
(라) next=false
(마) next=true max=0
```

**왜 그런가**

- ★ **(가)는 `ink` 를 무료로 잘못 셌다.** `ink` 의 값은 `NULL` 인데 `getInt` 가 0 을 돌려줬다. 진짜 0 인 `cap` 과 함께 `free=2` 가 됐다. 합은 500 + 0 + 0 이다.
- ★ **(나)에서 가르는 두 길이 보인다.** `getObject("price", Integer.class)` 는 `null` 을 돌려주고, `getInt` 는 0 을 돌려준 뒤 `wasNull()` 이 `true` 다. `wasNull()` 은 바로 앞에 읽은 열에 대한 답이다.
- ★ **(다)는 `next()` 를 부르지 않았다.** 커서가 첫 행의 앞에 있어 읽을 행이 없다. 행이 있는 조회인데도 던진다.
- **(라)는 행이 없어 `next()` 가 `false` 다.** 예외는 없다.
- ★ **(마)는 `next()` 가 `true` 다.** 집계 함수는 맞는 행이 없어도 결과 한 행을 준다. 그 값은 `NULL` 이고 `getInt` 로 0 이 됐다. 「가장 비싼 값이 0」이 아니라 「값이 없다」라서 이 0 도 `wasNull()` 로 확인해야 한다.
- **고친 반복문** — 둘 가운데 하나로 바꾸면 `sum=500 free=1` 이 찍혔다.

```java
Integer price = rs.getObject("price", Integer.class);
if (price == null) continue;        // 또는: int price = rs.getInt("price"); if (rs.wasNull()) continue;
if (price == 0) free++;
sum += price;
```

### 5. (가)는 곧바로 `SQLException`, (나)는 `red` 와 그 선수 둘을 찍은 뒤 `SQLException` — 문장을 닫거나 다시 실행하면 앞의 결과가 닫힌다

**출력**

```text
(가) SQLException
(나) red
(나)   kim
(나)   lee
(나) SQLException
```

**왜 그런가**

- ★ **`findAll` 이 반환하는 순간 `ResultSet` 은 이미 닫혀 있다.** `return` 의 값을 만든 뒤 `try` 의 머리에 적은 `Statement` 가 닫히고, 문장이 닫히면 그 결과도 닫힌다. 받은 쪽의 첫 `rs.next()` 가 던진다.
- ★ **(나)는 안쪽 조회가 바깥 결과를 닫는다.** `Statement` 하나가 가질 수 있는 열린 결과는 하나다. 같은 `st` 로 선수를 조회하는 순간 `teams` 가 닫힌다. `red` 의 선수 둘은 새 결과에서 읽혔고, 바깥 반복으로 돌아온 `teams.next()` 가 던졌다. `blue` 는 찍히지 않는다.
- **(가)는 행을 옮겨 담아 반환한다.** `ResultSet` 도 `try` 의 머리에 적고, 반복문에서 `List<String>` 에 이름을 담아 그 목록을 돌려준다. 이렇게 고치자 `[red, blue]` 가 나왔다.
- **(나)는 문장을 둘 쓴다.** 바깥 조회용 `Statement` 와 안쪽 조회용 `PreparedStatement`(`WHERE team_id = ?`)를 따로 만들자 `red` · `kim` · `lee` · `blue` · `park` 이 모두 찍혔다. 팀의 id 를 문자열로 이어 붙이던 것도 자리표로 바뀐다.

### 6. (가)는 ① · ③ 모두 `A=700 B=1000`, (나)는 ① · ③ 모두 `A=1000 B=1000` — 갈린 것은 `setAutoCommit(false)` 한 줄이다

**출력**

```text
(가) ① b 가 본 값: A=700 B=1000
(가) ② SQLException
(가) ③ b 가 본 값: A=700 B=1000
(나) ① b 가 본 값: A=1000 B=1000
(나) ② SQLException
(나) ③ b 가 본 값: A=1000 B=1000
```

**왜 그런가**

- ★ **(가)는 자동 커밋이다.** 첫 `UPDATE` 가 끝나자마자 커밋되어 ①에서 다른 연결이 이미 700 을 본다.
- ★ **(가)의 `rollback()` 은 아무것도 되돌리지 못한다.** 되돌릴 수 있는 것은 아직 커밋하지 않은 변경인데, 첫 문장은 이미 커밋됐다. ③에도 A=700 이 남았다. A 에서 빠진 300 은 어디에도 더해지지 않았다.
- ★ **(나)는 커밋 전이라 ①에서 `b` 에 보이지 않는다.** 둘째 문장이 실패해 `catch` 의 `rollback()` 이 첫 문장을 되돌렸고 ③도 1000 이다.
- **차이를 만든 줄은 `a.setAutoCommit(false)` 다.** 이 줄이 없으면 문장 하나가 트랜잭션 하나다.
- ★ **예외 없는 `rollback()` 은 「되돌렸다」의 증거가 아니다.** 문서는 자동 커밋에서 `rollback()` 을 부르는 것을 오류로 적지만 이 드라이버는 던지지 않고 그냥 돌아왔다. 되돌려졌는지는 데이터로 확인한다.

### 7. (가)는 컴파일되지 않고, (나) · (라)는 1000 / 1000, (다)는 B 만 6000, (마)는 B 만 1010 — `rollback` 은 안쪽 `catch` 에서 부른다

**출력**

```text
A.java:14: error: cannot find symbol
            con.rollback();
            ^
  symbol:   variable con

(나) SQLException 23513 | A=1000 B=1000
  이체 실패: 23513
(다) 정상 반환 | A=1000 B=6000
(라) SQLException 23513 | A=1000 B=1000
(마) 정상 반환 | A=1000 B=1010
```

**왜 그런가**

- ★ **(가)는 `catch` 에서 `con` 을 찾지 못한다.** `try` 의 머리에 선언한 변수는 그 `try` 의 몸에서만 보인다. 보인다 해도 `catch` 가 돌 때는 연결이 이미 닫힌 뒤다. (라)처럼 연결을 연 `try` 의 **안쪽에** `try` 를 하나 더 두고 그 `catch` 에서 부른다.
- **(나)는 이 실행에서 되돌려졌다.** 그러나 문서는 끝내지 않은 트랜잭션을 둔 채 `close()` 한 결과를 「implementation-defined」라고 적는다. 정해 두지 않았다. 1000 / 1000 은 H2 의 관찰이고, 이 결과에 기대어 `rollback()` 을 빼면 안 된다.
- ★ **(다)는 B 에 더한 5000 만 커밋했다.** 예외를 잡아 찍기만 하고 넘어가, 뒤의 `con.commit()` 이 성공한 첫 문장을 확정했다. A 는 줄지 않았는데 B 가 늘었다 — 돈이 생겼다. 메서드는 정상으로 반환해 부른 쪽은 실패를 모른다.
- **뒤 문장을 거부하는 DB 였다면 (다)의 결과는 달랐다.** 그런 DB 는 실패한 트랜잭션의 `commit` 을 되돌림으로 끝낸다. 같은 코드가 DB 에 따라 반쪽을 남기거나 남기지 않는다는 뜻이라, 어느 DB 에서든 잡은 자리에서 `rollback()` 을 부르는 것이 맞다.
- **(라)가 관용구다.** `commit()` 은 안쪽 `try` 의 끝에, `rollback()` 은 그 `catch` 에 있고 예외를 다시 던진다.
- ★ **(마)의 `rollback(sp)` 는 세이브포인트 뒤의 변경만 되돌린다.** 세이브포인트 앞의 「B 에 10 더하기」는 남고, 뒤의 「B 에 5000 더하기」는 사라졌다. 트랜잭션은 열린 채라 이어진 `commit()` 이 10 만 확정했다.

### 8. (1) `X 23` · (2) `X 23` · (3) `Y 42` · (4) `W 22` · (5) `성공` — 앞 두 글자와 하위 클래스가 갈래를 말한다

**출력**

```text
(1) X 23505
(2) X 23502
(3) Y 42S02
(4) W 22001
(5) 성공
```

**왜 그런가**

- ★ **(1)과 (2)는 같은 `catch` 로 들어간다.** `UNIQUE` 중복과 `NOT NULL` 위반은 둘 다 무결성 제약 위반(앞 두 글자 `23`)이고 `SQLIntegrityConstraintViolationException` 이다. 둘을 가르려면 `SQLState` 의 다섯 글자나 오류 코드를 봐야 하는데, 뒤 세 글자와 오류 코드는 DB 마다 달라 드라이버를 바꾸면 그대로가 아니다. 하위 클래스를 던지지 않는 드라이버(PostgreSQL 의 pgjdbc)라면 둘 다 `W` 로 들어간다 — 그때도 앞 두 글자 `23` 은 볼 수 있다.
- **(3)은 없는 테이블이라 `42`(문법 오류 또는 접근 규칙 위반) — `SQLSyntaxErrorException` 이다.**
- **(4)는 `W` 다.** 열보다 긴 값은 데이터 예외(`22`) — `SQLDataException` 이고, 이 클래스를 받는 `catch` 가 없어 맨 아래의 `SQLException` 이 받았다.
- **(5)는 성공이다.** 맞는 행이 없는 `UPDATE` 는 예외가 아니다(반환값 0).
- ★ **(1) ~ (4)는 다시 보내도 같은 예외다.** 넷 모두 `SQLNonTransientException` 의 하위다 — 원인을 고치지 않으면 다시 해도 실패하는 갈래다. `Z` 의 `SQLTransientException` 은 다시 하면 될 수도 있는 오류(시간 초과 · 교착으로 되돌려진 트랜잭션)를 위한 자리이고, 재시도는 거기에만 둔다.
- **`catch (SQLException e)` 를 맨 위로 옮기면 컴파일되지 않는다.** 상위 타입이 먼저 다 받아 아래의 `catch` 에 닿을 수 없다 — `exception SQLIntegrityConstraintViolationException has already been caught`.

### 9. (가) `id=1` · (나) `키 없음`, (다)는 `[1, -3, 1]` 에 `cap` · `nib` 이 남고, (라)는 같은 배열인데 하나도 남지 않는다

**출력**

```text
(가) id=1
(나) 키 없음
(다) addBatch 뒤: pen ink
(다) 실패 [1, -3, 1]
(다) 끝: pen ink cap nib
(라) addBatch 뒤: pen ink cap nib
(라) 실패 [1, -3, 1]
(라) 끝: pen ink cap nib
```

**왜 그런가**

- ★ **(가)와 (나)의 차이는 `Statement.RETURN_GENERATED_KEYS` 다.** (가)는 키를 달라고 해서 만든 문장이라 `getGeneratedKeys()` 에 키가 담긴다. (나)는 달라고 하지 않아 이 드라이버에서는 빈 결과라 `next()` 가 `false` 다. 행은 둘 다 들어갔다.
- **`addBatch()` 는 쌓기만 한다.** 그래서 「addBatch 뒤」 줄에 `cap` 이 없다. `executeBatch()` 가 보낸다.
- ★ **(다)는 「실패」 줄이다.** 가운데의 `pen` 이 중복이라 `BatchUpdateException` 이 났다. 배열은 쌓은 차례대로의 결과 — 첫째 1행, 둘째 실패(-3), 셋째 1행이다. 이 드라이버는 실패한 뒤에도 계속 실행했고, 자동 커밋이라 `cap` 과 `nib` 이 남았다.
- ★ **(라)는 배열이 같아도 남은 것이 없다.** `box` 와 `bag` 은 실행됐지만 자동 커밋을 꺼 둬서 커밋 전이었고, `con.rollback()` 이 둘을 되돌렸다.
- **그 말은 틀렸다.** 묶어 보내기는 왕복을 줄일 뿐이다. 가운데가 실패했을 때 나머지를 계속할지는 드라이버가 정하고, 「전부 아니면 전무」는 트랜잭션으로 감싸야 얻는다.

### 10. 완료 · 실패 · 「재고 부족」 · 실패 · 실패 — 둘째 호출이 재고만 줄이고, 셋째는 `NULL` 을 0 으로 읽고, 넷째는 따옴표에서 깨진다

**출력**

```text
placeOrder(pen, 3)
  주문 완료
  item: pen=47 ink=null kid's cap=5 | orders: penx3
placeOrder(pen, 20)
  주문 실패: 23513
  item: pen=27 ink=null kid's cap=5 | orders: penx3
placeOrder(ink, 1)
  재고 부족: 0
  item: pen=27 ink=null kid's cap=5 | orders: penx3
placeOrder(kid's cap, 1)
  주문 실패: 42000
  item: pen=27 ink=null kid's cap=5 | orders: penx3
placeOrder(nib, 1)
  주문 실패: 02000
  item: pen=27 ink=null kid's cap=5 | orders: penx3
```

**왜 그런가**

- ★ **둘째 호출은 재고 20 을 줄이고 주문은 남기지 못했다.** 연결이 자동 커밋이라 재고를 줄인 `UPDATE` 가 곧바로 커밋됐고, 이어진 `INSERT` 가 `qty <= 10` 제약에 걸렸다. `pen` 은 27 인데 `orders` 에는 3개짜리 하나뿐이다. `catch` 에 `con.rollback()` 만 더해도 고쳐지지 않는다 — 되돌릴 것이 이미 커밋됐다(그렇게 고쳐 돌린 실험에서 재고가 줄어든 채였다). `setAutoCommit(false)` 가 먼저다.
- ★ **셋째 호출의 「재고 부족: 0」은 사실과 다르다.** `ink` 의 재고는 0 이 아니라 `NULL` 이다. `getInt` 가 `NULL` 을 0 으로 돌려줬다.
- **넷째 호출은 상품이 있는데 실패했다.** 이름의 따옴표가 이어 붙인 문장의 문자열을 닫아 문법 오류(`42`)가 났다. 같은 자리로 조건을 바꾸는 입력도 들어온다.
- **다섯째 호출은 `rs.next()` 의 `false` 를 버렸다.** 없는 상품은 `getInt` 가 「읽을 행이 없다」로 던지고서야 드러났고, 그것도 다른 실패와 같은 「주문 실패」로 찍혔다.
- **`Statement` 와 `ResultSet` 을 닫지 않는다.** 호출마다 하나씩 남는다.
- **고친 메서드** — 자리표 · `try` 의 머리 · 자동 커밋 끄기 · 안쪽의 `rollback` · `next()` 와 `NULL` 과 바뀐 행 수의 확인을 넣었다.

```java
static void placeOrder(Connection con, String item, int qty) throws SQLException {
    boolean before = con.getAutoCommit();
    long orderId;
    con.setAutoCommit(false);
    try (PreparedStatement find = con.prepareStatement("SELECT stock FROM item WHERE name = ?");
         PreparedStatement take = con.prepareStatement("UPDATE item SET stock = stock - ? WHERE name = ? AND stock >= ?");
         PreparedStatement add = con.prepareStatement("INSERT INTO orders (item, qty) VALUES (?, ?)", Statement.RETURN_GENERATED_KEYS)) {
        find.setString(1, item);
        try (ResultSet rs = find.executeQuery()) {
            if (!rs.next()) throw new SQLException("없는 상품: " + item, "02000");
            Integer stock = rs.getObject(1, Integer.class);
            if (stock == null) throw new SQLException("재고가 정해지지 않은 상품: " + item, "22004");
        }
        take.setInt(1, qty); take.setString(2, item); take.setInt(3, qty);
        if (take.executeUpdate() != 1) throw new SQLException("재고 부족: " + item, "23000");
        add.setString(1, item); add.setInt(2, qty);
        add.executeUpdate();
        try (ResultSet keys = add.getGeneratedKeys()) {
            keys.next();
            orderId = keys.getLong(1);
        }
        con.commit();
        System.out.println("  주문 완료: 주문 번호 " + orderId);        // 커밋한 뒤에 알린다
    } catch (SQLException | RuntimeException e) {
        con.rollback();
        throw e;
    } finally {
        con.setAutoCommit(before);
    }
}
```

```text
placeOrder(pen, 3)          주문 완료: 주문 번호 1          item: pen=47 ink=null kid's cap=5 | orders: penx3
placeOrder(pen, 20)         주문 실패: 23513 …              item: pen=47 ink=null kid's cap=5 | orders: penx3
placeOrder(ink, 1)          주문 실패: 22004 재고가 정해지지 않은 상품: ink
placeOrder(kid's cap, 1)    주문 완료: 주문 번호 3          item: pen=47 ink=null kid's cap=4 | orders: penx3 kid's capx1
placeOrder(nib, 1)          주문 실패: 02000 없는 상품: nib
```

- ★ **고친 쪽에서는 실패한 둘째 호출 뒤에도 재고가 47 이다.** `rollback()` 이 재고의 `UPDATE` 를 되돌렸다. 여기서는 `con` 이 매개변수라 `try` 의 머리에 적은 문장들이 닫힌 뒤의 `catch` 에서도 보이고 아직 열려 있다.
- **재고의 확인을 `UPDATE` 의 조건(`stock >= ?`)으로 옮겼다.** 읽은 값으로 견준 뒤 줄이면 그 사이에 다른 연결이 끼어든다(조건부 `UPDATE` — `cs/database/18-app-level-concurrency-patterns` 1절). 바뀐 행 수가 1 이 아니면 부족이다.
- **주문 번호가 1 다음에 3 이다.** 되돌려진 둘째 호출의 `INSERT` 가 번호 하나를 썼다(이 DB 의 관찰).

## 실행 환경

이 파일의 출력은 모두 Temurin **JDK 21.0.5** · **H2 2.6.260**(메모리 DB)으로 질문 글의 소스를 그대로 돌려 받은 것이다(`java -cp h2-2.6.260.jar Main.java`).
7번의 컴파일 오류는 (가)의 메서드만 든 파일을 `javac` 로 컴파일한 것이고 오류의 끝 두 줄(`location` · 오류 수)을 뺐다. 10번의 고친 메서드는 같은 `main` 으로 돌렸고, 그 출력은 호출마다의 세 줄을 한 줄로 모으면서 같은 상태 줄과 긴 메시지의 뒤쪽을 줄였다.
4번과 5번의 「고치자 이렇게 나왔다」는 고친 소스를 따로 돌려 본 것이다.
`SQLState` 의 뒤 세 글자 · 메시지의 글자 · 2번의 `g` · 6번에서 `rollback()` 이 던지지 않은 것 · 7번의 (나) · 8번에서 하위 클래스로 던져진 것 · 9번의 (나) · 9번에서 묶음이 실패 뒤에도 계속된 것은 **이 드라이버의 관찰**이다.
